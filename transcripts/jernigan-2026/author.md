# jernigan-2026 · author · run 48238946605

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat docs/protocol.md; ls; ls paper entries claims attempts docs docs/archives tools
```

```
<persisted-output>
Output too large (71.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/34793e14-7a0e-4f25-8d1e-79427276321e/tool-results/bp6ukzw8d.txt

Preview (first 2KB):
Wed Dec  9 06:01:02 UTC 2026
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
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/34793e14-7a0e-4f25-8d1e-79427276321e/tool-results/bp6ukzw8d.txt"
}
```

```
1	Wed Dec  9 06:01:02 UTC 2026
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
[... 1002 more lines not kept]
```

**Agent calls Bash**

```bash
ls paper; ls entries/fouke-2025; cat claims/jernigan-2026.yaml; cat papers/datasets/jernigan-2026.yaml; ls questions | grep jern; ls papers/author-notes | grep jern
```

```
<persisted-output>
Output too large (65.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/34793e14-7a0e-4f25-8d1e-79427276321e/tool-results/bl0rp6iue.txt

Preview (first 2KB):
10.1016-j.cell.2026.10.052.supp-media-1.csv
10.1016-j.cell.2026.10.052.supp-media-2.csv
10.1016-j.cell.2026.10.052.supp-media-3.csv
10.1016-j.cell.2026.10.052.supp-media-4.csv
10.1016-j.cell.2026.10.052.supp-media-5.csv
10.1016-j.cell.2026.10.052.txt
README.md
entry.yaml
omr.py
reproduce_fouke_2025.ipynb
requirements.in
requirements.lock.txt
# Claims for Jernigan et al. (2026), Cell, "Neural correlates of facial recognition in a social
# wasp", doi:10.1016/j.cell.2026.10.052, on dandiset 000578.
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-09,
# protocol pilot-20 as stated in docs/protocol.md (Reader, steps 1 to 4).
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/archives/dandi.md; sed -n 1,200p docs/design.md | head -150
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
# Reproduction registry: design

Status: draft for discussion. "Reproduction registry" is a working name.

[... 147 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/34793e14-7a0e-4f25-8d1e-79427276321e/tool-results/bl0rp6iue.txt"
}
```

```
1	10.1016-j.cell.2026.10.052.supp-media-1.csv
2	10.1016-j.cell.2026.10.052.supp-media-2.csv
3	10.1016-j.cell.2026.10.052.supp-media-3.csv
4	10.1016-j.cell.2026.10.052.supp-media-4.csv
5	10.1016-j.cell.2026.10.052.supp-media-5.csv
6	10.1016-j.cell.2026.10.052.txt
7	README.md
8	entry.yaml
9	omr.py
10	reproduce_fouke_2025.ipynb
11	requirements.in
12	requirements.lock.txt
13	# Claims for Jernigan et al. (2026), Cell, "Neural correlates of facial recognition in a social
14	# wasp", doi:10.1016/j.cell.2026.10.052, on dandiset 000578.
15	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-09,
16	# protocol pilot-20 as stated in docs/protocol.md (Reader, steps 1 to 4).
17	#
18	# Text read. The accepted author manuscript as served by PubMed Central (PMC13795034, JATS
19	# flattened): Summary, Introduction, Results, Discussion, Limitations, STAR Methods, figure legends
20	# of Figures 1 to 6, the list of supplementary items and the Key Resources Table. Not supplied: the
[... 843 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/34793e14-7a0e-4f25-8d1e-79427276321e/tool-results/bl0rp6iue.txt",
 "offset": 863
}
```

```
863	    test: Mantel test, 100,000 permutations
864	    statistic: R = 0.22
865	    p: 0.017
866	    n: 7 wasp cells
867	  depends_on:
868	  - fig5f-mantel-neural-face
869	  data: with_inputs
870	  expected:
871	  - quantity: wasp 3 wasp cells
872	    value: 27
873	    tolerance: 2.7
874	  - quantity: wasp 3 Mantel R
875	    value: 0.18
876	    tolerance: 0.018
877	  - quantity: wasp 4 wasp cells
878	    value: 7
879	    tolerance: 0.7
880	  - quantity: wasp 4 Mantel R
881	    value: 0.22
882	    tolerance: 0.022
[... 210 more lines not kept]
```

**Agent**

Read the protocol and the claims file (about 40 claims). Next I'll survey dandiset 000578.

**Agent calls Bash**

```bash
cd $TMPDIR; curl -s https://api.dandiarchive.org/api/dandisets/000578/ | python -m json.tool | head -40; curl -s "https://api.dandiarchive.org/api/dandisets/000578/versions/" | python -m json.tool | head -60
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
grep -o -i ".\{200\}dandi.\{200\}" paper/*.txt | head; curl -s "https://api.dandiarchive.org/api/dandisets/000578/versions/0.261027.1550/assets/?page_size=200" | python -c "
import json,sys
d=json.load(sys.stdin)
for a in d['results']: print(a['asset_id'], a['size']//1e6, a['path'])"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
grep -n -i "000578\|dandiarchive\|data and code avail" paper/*.txt | head; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in; head -c 3000 entries/fouke-2025/README.md; cat attempts/fouke-2025-01.yaml | head -150
```

Result: not kept, because it reads the paper's text.

**Agent**

Now let me open one NWB file and list its contents.

**Agent calls Bash**

```bash
cd $TMPDIR && python -c "import pynwb,remfile,h5py;print(pynwb.__version__)" 2>&1; which uv python; python --version
```

```
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import pynwb,remfile,h5py;print(pynwb.__version__)
    ^^^^^^^^^^^^^^^^^^^^^^^^^
ModuleNotFoundError: No module named 'pynwb'
/opt/hostedtoolcache/Python/3.13.18/x64/bin/uv
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python
Python 3.13.18
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && uv venv -q dev && . dev/bin/activate && uv pip install -q pynwb remfile h5py numpy pandas scipy statsmodels matplotlib dandi 2>&1 | tail -2; python -c "import pynwb;print(pynwb.__version__)"
```

```
4.2.0
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && cat > survey.py <<'EOF'
import h5py, remfile, sys, requests
aid=sys.argv[1]
url=f"https://api.dandiarchive.org/api/assets/{aid}/download/"
r=requests.head(url,allow_redirects=True); url=r.url
f=h5py.File(remfile.File(url),'r')
def show(name,obj):
    if isinstance(obj,h5py.Dataset):
        print(name, obj.shape, obj.dtype, dict((k,str(v)[:80]) for k,v in obj.attrs.items() if k in('unit','description','conversion','rate')))
    else:
        nd=obj.attrs.get('neurodata_type'); print(name+'/', nd, str(obj.attrs.get('description',''))[:150])
f.visititems(show)
EOF
time python survey.py 138491e9-0c95-4958-b64f-18467d287238 2>&1 | grep -v "^acquisition/.*data " | head -150
```

```
acquisition/ None 
acquisition/ElectricalSeries/ ElectricalSeries extracellular data
acquisition/ElectricalSeries/electrodes (64,) int64 {'description': 'all electrodes'}
acquisition/ElectricalSeries/starting_time () float64 {'rate': '25000.0', 'unit': 'seconds'}
acquisition/ExternalVideo/ ImageSeries Stimulus video data
acquisition/ExternalVideo/external_file (1,) object {}
acquisition/ExternalVideo/format () object {}
acquisition/ExternalVideo/starting_time () float64 {'rate': '0.5555555555555556', 'unit': 'seconds'}
acquisition/TimeSeries/ TimeSeries analog input channels used to sync stimulus times
acquisition/TimeSeries/starting_time () float64 {'rate': '25000.0', 'unit': 'seconds'}
acquisition/image_collection/ Images Raw stimulus image files used to generate stimulus video.
acquisition/image_collection/arthropod1 (324, 504, 3) uint8 {'description': 'arthropod'}
acquisition/image_collection/arthropod10 (324, 504, 3) uint8 {'description': 'arthropod'}
acquisition/image_collection/arthropod11 (324, 504, 3) uint8 {'description': 'arthropod'}
acquisition/image_collection/arthropod12 (324, 504, 3) uint8 {'description': 'arthropod'}
acquisition/image_collection/arthropod13 (324, 504, 3) uint8 {'description': 'arthropod'}
acquisition/image_collection/arthropod14 (324, 504, 3) uint8 {'description': 'arthropod'}
acquisition/image_collection/arthropod15 (324, 504, 3) uint8 {'description': 'arthropod'}
acquisition/image_collection/arthropod16 (324, 504, 3) uint8 {'description': 'arthropod'}
acquisition/image_collection/arthropod2 (324, 504, 3) uint8 {'description': 'arthropod'}
[... 135 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && cat > survey2.py <<'EOF'
import h5py, remfile, sys, requests, time
t=time.time()
aid=sys.argv[1]
url=requests.head(f"https://api.dandiarchive.org/api/assets/{aid}/download/",allow_redirects=True).url
f=h5py.File(remfile.File(url),'r')
print(list(f.keys()))
for g in ['general','intervals','processing','units','stimulus','analysis']:
    if g not in f: continue
    def show(name,obj):
        if isinstance(obj,h5py.Dataset):
            v = obj[()] if obj.size<5 else obj[:3]
            print(g+'/'+name, obj.shape, obj.dtype, str(v)[:120], str(obj.attrs.get('description',''))[:150])
        else:
            print(g+'/'+name+'/', obj.attrs.get('neurodata_type'), str(obj.attrs.get('description',''))[:200], str(obj.attrs.get('colnames',''))[:300])
    f[g].visititems(show)
print('acq', list(f['acquisition'].keys()), len(f['acquisition/image_collection'].keys()))
print(time.time()-t)
EOF
time python survey2.py 138491e9-0c95-4958-b64f-18467d287238 > s_exp2-4-1.txt 2>&1; wc -l s_exp2-4-1.txt; head -c 15000 s_exp2-4-1.txt
```

```
real	0m20.148s
user	0m0.791s
sys	0m0.121s
58 s_exp2-4-1.txt
['acquisition', 'analysis', 'file_create_date', 'general', 'identifier', 'intervals', 'processing', 'scratch', 'session_description', 'session_start_time', 'specifications', 'stimulus', 'timestamps_reference_time', 'units']
general/devices/ None  
general/devices/array/ Device Cambridge NeuroTech H5 - A 64-channel array with 1 shank and 64 channels per shank 
general/devices/models/ None  
general/devices/models/Cambridge Neurotech H5/ DeviceModel Cambridge NeuroTech H5 - A 64-channel array with 1 shank and 64 channels per shank 
general/experiment_description () object b'Recording in Polistes fuscatus wasp to identify socially selective neual activity, see doi: 10.1101/2024.04.11.589095' 
general/experimenter (1,) object [b'Jernigan, Christopher'] 
general/extracellular_ephys/ None  
general/extracellular_ephys/electrodes/ ElectrodesTable all electrodes ['location' 'group' 'group_name' 'label']
general/extracellular_ephys/electrodes/group (64,) object [<HDF5 object reference> <HDF5 object reference> <HDF5 object reference>] AUTOGENERATED description for column `group`
general/extracellular_ephys/electrodes/group_name (64,) object [b'shank1' b'shank1' b'shank1'] AUTOGENERATED description for column `group_name`
general/extracellular_ephys/electrodes/id (64,) int64 [0 1 2] 
general/extracellular_ephys/electrodes/imp (64,) float64 [nan nan nan] did not measure impedence prior to recording
general/extracellular_ephys/electrodes/label (64,) object [b'shank1-electrode1' b'shank1-electrode2' b'shank1-electrode3'] AUTOGENERATED description for column `label`
general/extracellular_ephys/electrodes/location (64,) object [b'' b'CB' b'CB'] AUTOGENERATED description for column `location`
general/extracellular_ephys/electrodes/x (64,) float64 [ 0.  22.5 22.5] channel x shank position
[... 43 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper; for i in 1 2 3 4 5; do echo "== $i"; wc -l *media-$i.csv; head -4 *media-$i.csv; done; cat *media-5.csv
```

```
== 1
795 10.1016-j.cell.2026.10.052.supp-media-1.csv
CellID,tract,waspside_sil_index,front_sil_index,car_index,shape_index,arthropod_index,waspside_index,front_wasp_index,other_index,scramble_index,depth,depth_bin,est_neuropil,label
01Feb2023_110,Medial,-0.016050076,0.053275412,-0.029936412,0.006886708,-0.013435619,0.022831606,0.02580493,-0.003049244,0.030227189,312.5,bin2,Ped,non-wasp-selective
01Feb2023_133,Medial,0.011662348,-0.00026995,0.022915485,0.009380206,-0.006996575,-0.04129682,-0.019682389,0.009739806,-0.009019803,362.5,bin2,Ped,non-wasp-selective
01Feb2023_137,Medial,-0.030836792,-0.022214509,0.023845612,-0.006982046,-0.003239854,-0.004713875,-0.00166661,0.015903027,0.006443777,387.5,bin2,Ped,non-wasp-selective
== 2
312 10.1016-j.cell.2026.10.052.supp-media-2.csv
CellID,tract,waspside_index,car_index,wasp_pattern_index,scramble_index,shape_index,wasp_front_sil_index,wasp_pic_index,depth,depth_bin,label
08Sept2021_0,CB-OT,-0.078818451,-0.113818238,0.14792479,0.159738988,0.046761835,0.163393694,0.056922508,0,bin1,non-wasp-selective
08Sept2021_1,CB-OT,-0.1221956,-0.118196971,0.097339782,0.235926305,-0.00248921,0.547095404,0.10945422,62.5,bin1,Wasp_shape_only_cell
08Sept2021_10,CB-OT,-0.065706102,-0.123204568,0.009546539,0.198841699,-0.006830256,0.51995373,0.122621564,150,bin1,Wasp_shape_only_cell
== 3
473 10.1016-j.cell.2026.10.052.supp-media-3.csv
unitID,waspID,Stimulus.set,tract,uniqueID,overlap
130,5-May-22,1,OT_CB,05May2022_130,FALSE
143,5-May-22,1,OT_CB,05May2022_143,FALSE
157,5-May-22,1,OT_CB,05May2022_157,TRUE
== 4
36 10.1016-j.cell.2026.10.052.supp-media-4.csv
[... 39 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && curl -s "https://api.dandiarchive.org/api/dandisets/000578/versions/0.261027.1550/assets/?page_size=200" > assets.json && cat > survey3.py <<'EOF'
import h5py, remfile, sys, requests, json, collections, numpy as np
from concurrent.futures import ThreadPoolExecutor
A=[a for a in json.load(open('assets.json'))['results'] if a['path'].endswith('.nwb')]
def one(a):
    url=requests.head(f"https://api.dandiarchive.org/api/assets/{a['asset_id']}/download/",allow_redirects=True).url
    f=h5py.File(remfile.File(url),'r')
    u=f['units']; ids=u['id'][:]
    st=f['intervals/stimulus_timing']
    cats=collections.Counter(x.decode() for x in st['stim_cat'][:])
    types=collections.Counter(x.decode() for x in st['stim_type'][:])
    out=dict(path=a['path'].split('/')[0], sid=f['general/session_id'][()].decode(), desc=f['general/subject/description'][()].decode(),
      ucols=str(u.attrs.get('colnames')), ukeys=list(u.keys()), nunits=len(ids), idmin=int(ids.min()), idmax=int(ids.max()),
      nstim=len(st['id']), stcols=str(st.attrs.get('colnames')), cats=dict(cats), types=dict(types),
      t0=float(st['start_time'][0]), t1=float(st['stop_time'][-1]),
      nspk=int(u['spike_times'].shape[0]), proc=list(f['processing'].keys()), ana=list(f['analysis'].keys()),
      loc=dict(collections.Counter(x.decode() for x in f['general/extracellular_ephys/electrodes/location'][:])),
      dev=list(f['general/devices'].keys()), start=f['session_start_time'][()].decode(), intervals=list(f['intervals'].keys()))
    print(json.dumps(out), flush=True)
    return out
with ThreadPoolExecutor(6) as ex: res=list(ex.map(one,A))
json.dump(res,open('survey.json','w'))
EOF
time python survey3.py > survey.log 2>&1; tail -3 survey.log | cut -c1-500
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && sed -i "s/start=f\['session_start_time'\]\[()\].decode()/start=str(f['session_start_time'][()])/" survey3.py && time python survey3.py > survey.log 2>&1; tail -2 survey.log | cut -c1-300; python - <<'EOF'
import json
R=json.load(open('survey.json'))
for r in sorted(R,key=lambda r:r['sid']):
    print(r['sid'],'|',r['desc'],'|',r['nunits'],r['idmin'],r['idmax'],r['nstim'],r['ukeys'],r['types'],r['loc'],r['proc'],r['ana'],r['intervals'],r['start'][:12])
for r in R[:1]: print(r['stcols'],r['ucols'])
EOF
```

```
Exit code 1

real	0m23.950s
user	0m1.159s
sys	0m0.164s
  File "h5py/h5o.pyx", line 255, in h5py.h5o.open
KeyError: "Unable to synchronously open object (object 'stim_cat' doesn't exist)"
Traceback (most recent call last):
  File "<stdin>", line 2, in <module>
FileNotFoundError: [Errno 2] No such file or directory: 'survey.json'
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python - <<'EOF'
import re
s=open('survey3.py').read()
s=s.replace("""    cats=collections.Counter(x.decode() for x in st['stim_cat'][:])
    types=collections.Counter(x.decode() for x in st['stim_type'][:])""","""    def C(k): return dict(collections.Counter(x.decode() if isinstance(x,bytes) else str(x) for x in st[k][:]).most_common(40)) if k in st else None
    cats=C('stim_cat'); types=C('stim_type')""")
s=s.replace("ex.map(one,A)","ex.map(safe,A)")
s=s.replace("with ThreadPool","""def safe(a):
    try: return one(a)
    except Exception as e: print('ERR',a['path'],repr(e)); return dict(path=a['path'],err=repr(e))
with ThreadPool""")
open('survey3.py','w').write(s)
EOF
time python survey3.py > survey.log 2>&1; grep ERR survey.log; python - <<'EOF'
import json
R=json.load(open('survey.json'))
for r in sorted(R,key=lambda r:r.get('sid','')):
    if 'err' in r: continue
    print(r['sid'],'|',r['desc'],'|',r['nunits'],r['idmin'],r['idmax'],r['nstim'],r['ukeys'],r['types'],r['loc'],r['proc'],r['ana'],r['intervals'],r['start'][:12], r['stcols'])
EOF
```

```
real	1m13.031s
user	0m2.263s
sys	0m0.358s
ERR sub-14-Aug-25/sub-14-Aug-25_ses-14-Aug-25_ecephys+image.nwb TypeError("'NoneType' object is not iterable")
ERR sub-8-Aug-25/sub-8-Aug-25_ses-8-Aug-25_ecephys+image.nwb TypeError("'NoneType' object is not iterable")
ERR sub-CR36/sub-CR36_ses-CR36_ecephys+image.nwb TypeError("'NoneType' object is not iterable")
ERR sub-NH1/sub-NH1_ses-NH1_ecephys+image.nwb TypeError("'NoneType' object is not iterable")
EXP2_3_3 | Wasp 22 from Jernigan et. al shown stimulus set2 | 101 0 100 1832 ['id', 'spike_times', 'spike_times_index'] {'EXP2_3': 1664, 'cannon': 168} {'': 64} [] [] ['stimulus_timing'] [b'2021-09-0 ['start_time' 'stop_time' 'stim_type' 'PNG_file' 'orientation' 'xPosition'
 'yPosition' 'stim_name' 'stim_cat' 'face' 'body' 'image_detail']
EXP2_3_4 | Wasp 5 from Jernigan et. al shown stimulus set2 | 306 0 305 1832 ['id', 'spike_times', 'spike_times_index'] {'EXP2_3': 1664, 'cannon': 168} {'': 64} [] [] ['stimulus_timing'] [b'2021-09-0 ['start_time' 'stop_time' 'stim_type' 'PNG_file' 'orientation' 'xPosition'
 'yPosition' 'stim_name' 'stim_cat' 'face' 'body' 'image_detail']
EXP2_3_5 | Wasp 23 from Jernigan et. al shown stimulus set2 | 203 0 202 1832 ['id', 'spike_times', 'spike_times_index'] {'EXP2_3': 1664, 'cannon': 168} {'': 64} [] [] ['stimulus_timing'] [b'2021-09-2 ['start_time' 'stop_time' 'stim_type' 'PNG_file' 'orientation' 'xPosition'
 'yPosition' 'stim_name' 'stim_cat' 'face' 'body' 'image_detail']
EXP2_4_1 | Wasp 11 from Jernigan et. al shown stimulus set1 | 222 0 221 2450 ['id', 'spike_times', 'spike_times_index'] {'EXP2_4_object': 1687, 'EXP2_4_face': 595, 'cannon': 168} {'': 1, 'CB': 24, 'MB': 26, 'Opt_out': 7, 'AOTu': 6} [] [] ['stimulus_timing'] [b'2022-03-0 ['start_time' 'stop_time' 'stim_type' 'PNG_file' 'orientation' 'xPosition'
 'yPosition' 'stim_name' 'stim_cat' 'face' 'body' 'image_detail']
EXP2_4_10 | Wasp 2 from Jernigan et. al shown stimulus set1 | 242 0 241 3040 ['id', 'spike_times', 'spike_times_inde
[... 53 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cd $TMPDIR && . dev/bin/activate && python survey2.py 182dee61-dc95-43ca-b20d-d46debf5f19d > s_nh1.txt 2>&1; grep -v "^general/devices\|electrodes/" s_nh1.txt | cut -c1-400
```

```
Wed Dec  9 06:12:00 UTC 2026
['acquisition', 'analysis', 'file_create_date', 'general', 'identifier', 'intervals', 'processing', 'scratch', 'session_description', 'session_start_time', 'specifications', 'stimulus', 'timestamps_reference_time', 'units']
general/experiment_description () object b'Recording in Polistes fuscatus wasp to identify socially selective neual activity, see doi: 10.1101/2024.04.11.589095' 
general/experimenter (1,) object [b'Jernigan, Christopher'] 
general/extracellular_ephys/ None  
general/extracellular_ephys/shank1/ ElectrodeGroup electode group for shank1 
general/institution () object b'Cornell University' 
general/intracellular_ephys/ None  
general/keywords (1,) object [b'Polistes fuscatus, paper wasp, social selectivity, extracellular electrophysiology'] 
general/lab () object b'Sheehan lab, Cornell University, Department of Neurobiology and Behavior' 
general/optogenetics/ None  
general/optophysiology/ None  
general/related_publications (1,) object [b'doi: 10.1101/2024.04.11.589095'] 
general/session_id () object b'NH1' 
general/subject/ Subject  
general/subject/age () object b'P1Y' 
general/subject/description () object b'Wasp 29 from Jernigan et. al shown stimulus set4' 
general/subject/genotype () object b'wild' 
general/subject/sex () object b'F' 
general/subject/species () object b'http://purl.obolibrary.org/obo/NCBITaxon_30207' 
[... 39 more lines not kept]
```

**Agent calls Bash**

```bash
wc -c paper/*.txt; grep -n "^#" paper/*.txt | head -80
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 21,75p paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 115,246p paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/34793e14-7a0e-4f25-8d1e-79427276321e/tool-results/b4wdd09lw.txt"
}
```

```
1	## Method Details
2	
3	## Stimulus generation
4	
5	Digital images of 16 natural objects including flowers, wasp nests, and barns were obtained from Wikimedia commons and personal photographs. Digital images of 16 cars, 16 front-facing views of non-wasp arthropods, and 16 side-views of Polistes wasps were obtained from Wikimedia commons. We also created 16 solid wasp colored geometric shape stimuli that matched the three primary colors used in wasp facial patterns: yellow, brown, and black in Adobe Illustrator and then moved them to Adobe Photoshop where they were resized to match other stimuli. These images had their backgrounds manually removed in Adobe Photoshop (CC21), centered, and exported as a PNG to 504 by 324 pixel size at 72 dpi with a 50% grey background.
6	
7	## Stimulus set 1 wasp images:
8	
9	We created 15 unique front-facing Polistes fuscatus face patterns in Adobe illustrator (CC21) using photos of P. fuscatus faces. An additional 14 face patterns, plus a ‘no-pattern’ face, were manually created using mixed features of other faces to cover a broader range of P. fuscatus phenotypic face space based upon analysis of 267 P. fuscatus faces 31 . Wasp face patterns were manually placed in the correct position on a silhouetted P. fuscatus head created in Adobe Photoshop. All wasp face patterns contained standardize colors and contrast on each face. Polistes fuscatus wasps do not contain any non-visible (ultraviolet) facial signaling components 31 . A single standardized eye pattern and image of P. fuscatus antenna were placed in identical locations for all front-facing wasp images. Photos were taken of 10 front-facing views of wasp bodies with heads removed. Backgrounds of each body photo were manually removed in Adobe Photoshop and photos were resized such that the thorax of each body was the same diameter and centrally placed within stimuli images. Each of the 300 unique front-facing wasp stimuli resulted from a wasp face pattern and body combination. Al
[... 124 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python - <<'EOF'
import pandas as pd, json
m1=pd.read_csv('paper/10.1016-j.cell.2026.10.052.supp-media-1.csv')
m2=pd.read_csv('paper/10.1016-j.cell.2026.10.052.supp-media-2.csv')
m5=pd.read_csv('paper/10.1016-j.cell.2026.10.052.supp-media-5.csv')
R={r['sid']:r for r in json.load(open('survey.json')) if 'sid' in r}
m5['date']=m5['WaspID'].str.replace('"','')
mp=dict(zip(m5.date,m5.ExperimentID))
for m in (m1,m2):
    m['date']=m.CellID.str.rsplit('_',n=1).str[0]; m['unit']=m.CellID.str.rsplit('_',n=1).str[1].astype(int)
    for d,g in m.groupby('date'):
        e=mp.get(d); r=R.get(e)
        print(d,e,len(g),g.unit.min(),g.unit.max(), r['nunits'] if r else None, g.est_neuropil.value_counts().to_dict() if 'est_neuropil' in g else '', g.label.value_counts().to_dict())
print(m1.label.value_counts(), m1.tract.value_counts(), m1.est_neuropil.value_counts())
print(m2.label.value_counts())
EOF
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python - <<'EOF'
import json
R={r['sid']:r for r in json.load(open('survey.json')) if 'sid' in r}
for k in ['EXP2_4_1','EXP2_4_10','EXP2_4_7','EXP2_4_12','EXP2_3_4','EXP3_0_Pfus_10']:
    print(k, R[k]['cats'])
EOF
```

```
EXP2_4_1 {'face': 299, 'scramble': 296, 'car': 255, 'shape': 255, 'waspside': 255, 'arthropod': 255, 'waspside_sil': 254, 'other': 253, 'sil': 160, 'bar': 84, 'graiting': 84}
EXP2_4_10 {'face_only': 576, 'face': 300, 'scramble': 300, 'shape': 256, 'waspside_sil': 256, 'waspside': 256, 'other': 256, 'arthropod': 256, 'car': 256, 'sil': 160, 'bar': 84, 'graiting': 84}
EXP2_4_7 {'face_only': 496, 'face': 300, 'scramble': 300, 'arthropod': 256, 'shape': 256, 'waspside_sil': 256, 'other': 256, 'car': 256, 'waspside': 256, 'sil': 160, 'graiting': 84, 'bar': 84}
EXP2_4_12 {'scramble': 300, 'face': 300, 'arthropod': 256, 'waspside_sil': 256, 'waspside': 256, 'car': 256, 'other': 256, 'shape': 256, 'sil': 160, 'graiting': 84, 'bar': 84}
EXP2_3_4 {'shape': 288, 'antennaless': 192, 'random': 192, 'body': 192, 'wasp': 192, 'pattern': 192, 'antennaless_sil': 144, 'face_sil': 144, 'bar': 84, 'gabor': 84, 'car': 80, 'sil': 48}
EXP3_0_Pfus_10 {'Pfus_face_cat': 1260, 'wasp_front_sil': 350, 'scramble': 350, 'wasp_side_sil': 320, 'wasp_front': 320, 'wasp_side': 320, 'graiting': 84, 'bar': 84, 'arthropod_sil': 80, 'arthropod': 80, 'human': 80, 'natural': 80, 'shape': 80, 'car': 80}
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python - <<'EOF'
import h5py, remfile, requests, time, resource, json
A={a['path'].split('/')[0]:a['asset_id'] for a in json.load(open('assets.json'))['results'] if a['path'].endswith('.nwb')}
for s in ['sub-EXP2-4-18','sub-EXP2-4-3']:
    t=time.time()
    url=requests.head(f"https://api.dandiarchive.org/api/assets/{A[s]}/download/",allow_redirects=True).url
    f=h5py.File(remfile.File(url),'r')
    st=f['units/spike_times']; print(s, st.shape, st.chunks, st.compression)
    x=st[:]; idx=f['units/spike_times_index'][:]
    print(time.time()-t, resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
    import numpy as np
    print(x.min(), x.max(), np.all(np.diff(x[:idx[0]])>=0))
EOF
```

```
sub-EXP2-4-18 (3640585,) None None
2.853672981262207 0.147676
0.005 4488.56032 True
sub-EXP2-4-3 (793434,) None None
2.2674448490142822 0.147676
0.0032 4528.98568 True
Shell cwd was reset to
```

**Agent calls Bash**

```bash
sed -n 425,440p paper/*.txt | cut -c1-600; ls paper/; grep -rn "media-1\|biorxiv" docs/*.md | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR; curl -sL -o /dev/null -w "%{http_code} %{url_effective}\n" https://www.biorxiv.org/content/10.1101/2024.04.11.589095v1.supplementary-material; curl -sL -o /dev/null -w "%{http_code}\n" "https://api.biorxiv.org/details/biorxiv/10.1101/2024.04.11.589095"; curl -sL "https://api.biorxiv.org/details/biorxiv/10.1101/2024.04.11.589095" | head -c 1500; grep -rln "biorxiv.org/content" entries/*/*.py 2>/dev/null | head -3
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
grep -rln "supp-media\|paper/10\.\|PAPER_DIR\|\.\./\.\./paper" entries/ --include=*.py --include=*.ipynb | head; grep -rn "supp-media\|paper/" docs/*.md | head -20
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n "supp-media\|paper/\|biorxiv\|zenodo\|http" entries/haley-2018/crabph.py entries/valero-2022/valero.py | head -20
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR; curl -s -o supp.zip -w "%{http_code} %{size_download}\n" "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13795034/supplementaryFiles"; file supp.zip; curl -s -o /dev/null -w "%{http_code}\n" "https://pmc.ncbi.nlm.nih.gov/articles/PMC13795034/"; curl -s -o /dev/null -w "%{http_code}\n" "https://www.biorxiv.org/content/biorxiv/early/2024/04/15/2024.04.11.589095/DC1/embed/media-1.csv"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; cat supp.zip; echo; curl -s "https://pmc.ncbi.nlm.nih.gov/articles/PMC13795034/" | grep -o 'href="[^"]*\(mmc\|media\|supp\)[^"]*"' | head -20
```

Result: the fetched text is not kept.

**Agent**

PMC hosts the Cell paper's own supplementary files (Data S1 to S9, including the R analysis script). Fetching them.

**Agent calls Bash**

```bash
cd $TMPDIR; mkdir -p pmc; cd pmc; for i in 1 2 3 4 5 6 7 8; do curl -s -o s$i.csv "https://pmc.ncbi.nlm.nih.gov/articles/instance/13795034/bin/NIHMS2222294-supplement-$i.csv"; done; curl -s -o s9.txt "https://pmc.ncbi.nlm.nih.gov/articles/instance/13795034/bin/NIHMS2222294-supplement-9.txt"; curl -s -o s10.docx "https://pmc.ncbi.nlm.nih.gov/articles/instance/13795034/bin/NIHMS2222294-supplement-10.docx"; curl -s -o s11.pdf "https://pmc.ncbi.nlm.nih.gov/articles/instance/13795034/bin/NIHMS2222294-supplement-11.pdf"; ls -la; file *; for i in 1 2 3 4 5 6 7 8; do echo "== $i"; head -3 s$i.csv | cut -c1-400; wc -l s$i.csv; done; wc -l s9.txt
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
git ls-files paper | head; cat .gitignore | head -30; grep -n "paper" tools/entry.py | head -20
```

```
__pycache__/
*.pyc
.ipynb_checkpoints/
.venv/
.DS_Store
executed/
site/
paper/
targets/local.json

# The protocol, laid over the checkout from encore-protocol at the version protocol.lock names
# (tools/protocol.sh). A file the protocol adds needs a line here; CI checks that laying it leaves the checkout clean.
/.protocol/
/docs/agents/
/docs/archives.md
/docs/archives/
/docs/author-responses.md
/docs/design.md
/docs/encore.md
/docs/outside-runs.md
[... 30 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; for u in "https://www.biorxiv.org/content/biorxiv/early/2024/04/15/2024.04.11.589095/DC1/embed/media-1.csv?download=true" "https://connect.biorxiv.org/biorxiv_xml/2024-04-15" ; do curl -s -A "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/120 Safari/537.36" -o t.out -w "%{http_code} %{size_download}\n" "$u"; head -c 200 t.out; echo; done; curl -s "https://api.crossref.org/works/10.1101/2024.04.11.589095" | python -c "import json,sys;d=json.load(sys.stdin)['message'];print(d.get('link'),d.get('relation'))"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
grep -n "embed\|literal\|allowed\|suffix\|\.csv\|large" tools/entry.py | head -40; ls entries | head -100 | tr '\n' ' '; find entries -name "*.csv" | head
```

```
22:- no notebook or helper embeds a large literal array or an encoded image, or
71:MAX_LITERAL_NUMBERS = 200                 # more numbers than this in one literal is "embedded data"
478:    allowed = os.environ.get("ENCORE_LOCAL_DATA", "").rstrip("/")
479:    return bool(allowed) and code.startswith(allowed, start) and code[start + len(allowed):start + len(allowed) + 1] in ("/", "'", '"')
498:        report.error(where, f"contains a literal of more than {MAX_LITERAL_NUMBERS} numbers; "
739:    parser.add_argument("--timeout", type=int, default=3600, help="seconds allowed per cell")
adams-2017 alasfour-2024 allen-2026 alonso-2020 alvarez-estevez-2022 amjad-2025 andreassen-2022 andrews-2024 armstrong-2026 asari-2009 ashworth-2025 athalye-2023 azcorra-2023 bakalar-2023 bech-2026 bellvila-2026 bennett-2024 berg-2020 bhogal-2017 blasing-2022 boran-2022 bouabid-2026 bouchard-2013 brezovec-2022 brinke-2017 brudner-2026 bruno-2017 buccino-2020 buccino-2024 burman-2023 calvigioni-2023 cambrainha-2025 carcea-2021 carrier-2026 chan-2024 chandravadia-2020 chang-2023 chantranupong-2023 chartrand-2023 chaunsali-2025 chen-2017 chen-2026 choi-2025 chowdhury-2020 churchland-2010-000128 churchland-2010-000138 churchland-2010-000139 churchland-2010-000140 churchland-2012 claar-2023 clark-2024 clark-2026 cody-2024 costabile-2023 dana-2016 danish-2017 daste-2025 daume-2024 daume-2024-phase davatolhagh-2025 dehaqani-2024 dembrow-2024 deweese-2004 dias-2025 didion-gency-2024 dijk-2018 dimakopoulos-2022 doherty-2025 drieu-2018 du-2026 duszkiewicz-2024 dvali-2025 economo-2018 elie-2019 elliott-2026 escalona-vargas-2015 even-chen-2019 eyherabide-2008 fan-2024 farrell-2020 fedele-2020 fouke-2025 fritsche-2022 fujimoto-2026-001773 fujimoto-2026-001785 fujisawa-2008 fujisawa-2008-000067 fujisawa-2008-crcns-pfc-2 funamizu-2016 gable-2026 gabriel-2025 gao-2018 gao-2025-000637 gao-2025-000946 gao-2025-001199 gao-2026 garud-2026 geiller-2020 gerken-2025 ghaderi-2026
```

**Agent calls Bash**

```bash
grep -rln "media-[0-9]\|supplementary table\|Supplementary Table" entries/*/*.py | head; grep -rn "github.com/encorescience\|raw.githubusercontent" entries/*/*.py | head -5
```

```
entries/allen-2026/squidoa.py
entries/dana-2016/cai2.py
entries/gillon-2023-000037/openscope_ca.py
entries/hazon-2022/hc30.py
entries/huszar-2022/huszar.py
entries/mansvelder-2026/resonance.py
entries/mintal-2024/vk.py
entries/nakagawa-2026/lecda.py
entries/richardson-2018/social_brain.py
entries/steinmetz-2019/steinmetz.py
entries/ashworth-2025/rvm.py:759:    url = f"https://raw.githubusercontent.com/{CODE_REPO}/{CODE_COMMIT}/{path}"
entries/athalye-2023/bmi.py:64:CODE_RAW = f"https://raw.githubusercontent.com/pkhanna104/bmi_dynamics_code/{CODE_COMMIT}/"
entries/bech-2026/bech.py:41:CODE_RAW = f"https://raw.githubusercontent.com/LSENS-BMI-EPFL/Bech_Dard_process_NWB/{CODE_COMMIT}/configs/session_groups"
entries/bennett-2024/shield.py:67:CODE_RAW = f"https://raw.githubusercontent.com/AllenInstitute/SHIELD_Dynamic_Gating_Analysis/{CODE_COMMIT}"
entries/berg-2020/patchseq_l23.py:54:CODE_RAW = f"https://raw.githubusercontent.com/AllenInstitute/patchseq_human_L23/{CODE_COMMIT}/data/"
```

**Agent calls Bash**

```bash
grep -n "media-[0-9]\|biorxiv\|SUPP\|def .*supp" entries/allen-2026/squidoa.py entries/richardson-2018/social_brain.py entries/nakagawa-2026/lecda.py | head -20
```

```
entries/richardson-2018/social_brain.py:92:SUPP_TABLE3 = pd.DataFrame(
entries/richardson-2018/social_brain.py:101:SUPP_TABLE3["network"] = np.where(SUPP_TABLE3.event.str[0] == "T", "ToM", "Pain")
entries/richardson-2018/social_brain.py:102:SUPP_TABLE3["onset_tr"] = SUPP_TABLE3.time.map(
entries/richardson-2018/social_brain.py:104:SUPP_TABLE3["trs"] = [list(range(o, o + d // 2))
entries/richardson-2018/social_brain.py:105:                      for o, d in zip(SUPP_TABLE3.onset_tr, SUPP_TABLE3.duration_s)]
entries/richardson-2018/social_brain.py:111:    t = SUPP_TABLE3[SUPP_TABLE3.network == network]
```

**Agent calls Bash**

```bash
mkdir -p entries/jernigan-2026/inputs && cp paper/10.1016-j.cell.2026.10.052.supp-media-{1,2,4,5}.csv entries/jernigan-2026/inputs/ && cd entries/jernigan-2026/inputs && for i in 1 2 4 5; do mv 10.1016-j.cell.2026.10.052.supp-media-$i.csv preprint-media-$i.csv; done; sha256sum *; date -u
```

Result: not kept, because it reads the paper's text.

**Agent calls Write**

```json
{
 "file_path": "entries/jernigan-2026/wasp.py",
 "content": "\"\"\"Loading dandiset 000578 (Jernigan et al. 2026, Cell) and the measures of the paper.\n\nSources of parameters. \"Methods\" is the STAR Methods of doi:10.1016/j.cell.2026.10.052 (paper/...txt in\nthe registry's checkout); \"claims\" is claims/jernigan-2026.yaml, whose readings (S, U, L, P, N, Z) are\nnamed in its header.\n\n- Total response window 0 to 1080 ms after onset: Methods, \"Quantification and Statistical Analyses\"\n  (\"total response window rates (0 to 1080 ms)\").\n- Net rate: the rate minus the session mean rate in the 40 ms before onset (Methods, same paragraph;\n  defined there for stimulus set 4, reading N(a) of the claims for set 1).\n- Selectivity index (SI): Methods, \"Stimulus category selectivity\"; which categories enter it is\n  reading S of the claims (functions `si_table` and `SI_READINGS`).\n- 10 ms bins for the peak window: the Methods' PSTH bin (\"binned every 10 ms\", \"Within neuron stimulus\n  category response differences\"); the 200 ms peak window width of reading P(c) is the claims'.\n- Visually responsive units and their neuropil: the preprint's per-unit tables (doi:10.1101/2024.04.11.589095,\n  supplementary media-1 and media-2), shipped in inputs/ with their sha256 (reading U(b) and L(b)).\n\"\"\"\nimport hashlib\nimport json\nfrom pathlib import Path\n\nimport h5py\nimport numpy as np\nimport pandas as pd\nimport remfile\nimport requests\n\nDANDISET = \"000578\"\nVERSION = \"0.261027.1550\"\nAPI = \"https://api.dandiarchive.org/api\"\nHERE = Path(__file__).resolve().parent\n\n# The preprint's supplementary tables (bioRxiv doi:10.1101/2024.04.11.589095, v1), as supplied with the\n# paper; bioRxiv refuses scripted downloads, so they are kept in inputs/ and checked by hash.\nPREPRINT = {\n    \"media-1\": \"a7a053e6128e96d54e8c1efc5719d3d2d187726f31b21d6af984f37f39ac5943\",\n    \"media-2\": \"f3cefa1735cd990a1c87ddad64d52725f3c272c804b0c299fdb39a0c4c01e2fe\",\n    \"media-4\": \"e24df6fcb9153b89a9f4d35898c46b36ad4e320f539bfebc293749fe4694e0ac\",\n    \"media-5\": \"c686c304fadaf6bf245d1dfea17f8f568d248d8809e7afa11e83a4ed0c4dc696\",\n}\n\nTOTAL = (0.0, 1.08)          # total response window, s (Methods)\nBASE = (-0.04, 0.0)          # pre-onset window for the net rate, s (Methods, set 4 definition)\nBIN = 0.01                   # PSTH bin, s (Methods)\nBINS = np.arange(-0.2, 1.08 + 1e-9, BIN)   # 10 ms edges from -200 to 1080 ms\n\n# Set 1 categories as the files name them (stim_cat), with the paper's names.\nSET1 = {\"face\": \"front wasp\", \"sil\": \"front silhouette\", \"scramble\": \"scramble\", \"car\": \"car\",\n        \"other\": \"natural object\", \"shape\": \"shape\", \"arthropod\": \"arthropod\", \"waspside\": \"side wasp\",\n        \"waspside_sil\": \"side silhouette\"}\nTRIAD = (\"face\", \"sil\", \"scramble\")\nCONTROLS = (\"car\", \"other\", \"shape\", \"arthropod\", \"waspside\", \"waspside_sil\")\n\n\ndef preprint(name):\n    \"\"\"One of the preprint tables, checked against its hash.\"\"\"\n    path = HERE / \"inputs\" / f\"preprint-{name}.csv\"\n    digest = hashlib.sha256(path.read_bytes()).hexdigest()\n    if digest != PREPRINT[name]:\n        raise ValueError(f\"{path.name}: sha256 {digest} differs from the pinned {PREPRINT[name]}\")\n    return pd.read_csv(path)\n\n\ndef assets():\n    \"\"\"The NWB assets of the pinned version: session id (folder name) to asset id and size.\"\"\"\n    out, url = {}, f\"{API}/dandisets/{DANDISET}/versions/{VERSION}/assets/?page_size=200\"\n    while url:\n        r = requests.get(url, timeout=60)\n        r.raise_for_status()\n        d = r.json()\n        for a in d[\"results\"]:\n            if a[\"path\"].endswith(\".nwb\"):\n                out[a[\"path\"].split(\"/\")[0]] = dict(asset_id=a[\"asset_id\"], path=a[\"path\"], size=a[\"size\"])\n        url = d[\"next\"]\n    return out\n\n\ndef open_nwb(asset_id):\n    url = requests.head(f\"{API}/assets/{asset_id}/download/\", allow_redirects=True, timeout=60).url\n    return h5py.File(remfile.File(url), \"r\")\n\n\ndef _str(a):\n    return np.array([x.decode() if isinstance(x, bytes) else x for x in a], dtype=object)\n\n\ndef load_session(asset_id):\n    \"\"\"Trials (all columns of intervals/stimulus_timing), the spike times of every unit, and metadata.\"\"\"\n    f = open_nwb(asset_id)\n    st = f[\"intervals/stimulus_timing\"]\n    cols = {}\n    for k in st.keys():\n        if k in (\"id\",) or k.endswith(\"_index\"):\n            continue\n        v = st[k][:]\n        cols[k] = _str(v) if v.dtype.kind in \"OS\" else v\n    trials = pd.DataFrame(cols)\n    idx = f[\"units/spike_times_index\"][:]\n    allspk = f[\"units/spike_times\"][:]\n    starts = np.concatenate([[0], idx[:-1]])\n    spikes = [allspk[a:b] for a, b in zip(starts, idx)]\n    meta = dict(session_id=f[\"general/session_id\"][()].decode(),\n                subject_description=f[\"general/subject/description\"][()].decode(),\n                unit_ids=f[\"units/id\"][:], unit_colnames=list(_str(f[\"units\"].attrs[\"colnames\"])),\n                interval_description=str(st.attrs.get(\"description\", \"\")),\n                electrode_location=_str(f[\"general/extracellular_ephys/electrodes/location\"][:])\n                if \"location\" in f[\"general/extracellular_ephys/electrodes\"] else None)\n    f.close()\n    return trials, spikes, meta\n\n\ndef counts(spikes, onsets, window):\n    \"\"\"Spike counts, units x trials, in [onset + window[0], onset + window[1]).\"\"\"\n    out = np.empty((len(spikes), len(onsets)), dtype=np.int32)\n    lo, hi = onsets + window[0], onsets + window[1]\n    for i, s in enumerate(spikes):\n        out[i] = np.searchsorted(s, hi) - np.searchsorted(s, lo)\n    return out\n\n\ndef binned(spikes, onsets, edges=BINS):\n    \"\"\"Spike counts in bins, units x trials x bins, bins relative to onset.\"\"\"\n    out = np.empty((len(spikes), len(onsets), len(edges) - 1), dtype=np.uint16)\n    grid = onsets[:, None] + edges[None, :]\n    for i, s in enumerate(spikes):\n        c = np.searchsorted(s, grid.ravel()).reshape(grid.shape)\n        out[i] = np.diff(c, axis=1)\n    return out\n\n\ndef category_means(rate, cats, names):\n    \"\"\"Mean rate per category, units x categories (in the order of names).\"\"\"\n    return np.stack([rate[:, cats == c].mean(axis=1) for c in names], axis=1)\n\n\ndef si(target_rate, other_rates):\n    \"\"\"Selectivity index (Methods): (FR_target - mean FR_others) / (FR_target + mean FR_others).\"\"\"\n    m = np.mean(other_rates, axis=0)\n    with np.errstate(invalid=\"ignore\", divide=\"ignore\"):\n        return (target_rate - m) / (target_rate + m)\n\n\ndef si_table(rate, cats, reading=\"a\", triad=TRIAD, controls=CONTROLS):\n    \"\"\"SI of every unit for every category, units x categories, under reading S of the claims.\n\n    rate: units x trials; cats: category of each trial.\n    (a) For a target in the triad (front wasp, front silhouette, scramble) the other two are left out;\n        for a control target the triad is pooled into one non-target category (its trials pooled).\n    (b) As (a), but for a triad target the other two are pooled into one non-target category.\n    (c) All categories separate.\n    \"\"\"\n    names = list(triad) + list(controls)\n    fr = {c: rate[:, cats == c].mean(axis=1) for c in names}\n    pooled = rate[:, np.isin(cats, triad)].mean(axis=1)\n    out = {}\n    for t in names:\n        if reading == \"c\":\n            others = [fr[c] for c in names if c != t]\n        elif t in triad:\n            others = [fr[c] for c in controls]\n            if reading == \"b\":\n                rest = [c for c in triad if c != t]\n                others.append(rate[:, np.isin(cats, rest)].mean(axis=1))\n        else:\n            others = [fr[c] for c in controls if c != t] + [pooled]\n        out[t] = si(fr[t], np.array(others))\n    return pd.DataFrame(out)\n"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd entries/jernigan-2026 && . $TMPDIR/dev/bin/activate && cat > $TMPDIR/t1.py <<'EOF'
import sys, time; sys.path.insert(0,'.')
import numpy as np, pandas as pd, wasp, pickle
A=wasp.assets()
t=time.time()
trials,spikes,meta=wasp.load_session(A['sub-EXP2-4-3']['asset_id'])
print(time.time()-t, meta['unit_colnames'], meta['interval_description'])
on=trials.start_time.values
c=wasp.counts(spikes,on,wasp.TOTAL)/1.08
cats=trials.stim_cat.values
m1=wasp.preprint('media-1'); m1['date']=m1.CellID.str.rsplit('_',n=1).str[0]; m1['unit']=m1.CellID.str.rsplit('_',n=1).str[1].astype(int)
g=m1[m1.date=='14Mar2022'].sort_values('unit')
cols={'face':'front_wasp_index','sil':'front_sil_index','scramble':'scramble_index','car':'car_index','other':'other_index','shape':'shape_index','arthropod':'arthropod_index','waspside':'waspside_index','waspside_sil':'waspside_sil_index'}
T=g[list(cols.values())].values
for r in 'abc':
    S=wasp.si_table(c,cats,r)[list(cols)].values
    D=np.nanmax(np.abs(S[None,:,:]-T[:,None,:]),axis=2)  # table x dandiset
    best=D.argmin(1); bd=D.min(1)
    print(r, np.round(bd,4)[:36])
    print(list(zip(g.unit.values,best)))
pickle.dump((trials,spikes,meta),open('/tmp/claude/x.pkl','wb')) if False else None
EOF
python $TMPDIR/t1.py
```

```
Exit code 1
Traceback (most recent call last):
  File "/tmp/claude-1001/t1.py", line 5, in <module>
    trials,spikes,meta=wasp.load_session(A['sub-EXP2-4-3']['asset_id'])
                       ~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "entries/jernigan-2026/wasp.py", line 101, in load_session
    spikes = [allspk[a:b] for a, b in zip(starts, idx)]
              ~~~~~~^^^^^
TypeError: slice indices must be integers or None or have an __index__ method
```

**Agent calls Bash**

```bash
cd entries/jernigan-2026 && . $TMPDIR/dev/bin/activate && sed -i 's/    idx = f\["units\/spike_times_index"\]\[:\]/    idx = f["units\/spike_times_index"][:].astype(np.int64)/' wasp.py && python $TMPDIR/t1.py
```

```
2.7487387657165527 ['spike_times'] The timing and details about presented stimulus set 1 image stimuli.
a [0.0042 0.1134 0.0141 0.0237 0.0335 0.0036 0.1049 0.0254 0.0369 0.0257
 0.0561 0.0467 0.0172 0.0548 0.0836 0.0606 0.0681 0.045  0.1007 0.0394
 0.0242 0.0289 0.0317 0.0547 0.0208 0.0429 0.0308 0.0601 0.0244 0.022
 0.0451 0.1617 0.2493 0.1434 0.2912 0.0726]
[(np.int64(82), np.int64(75)), (np.int64(134), np.int64(120)), (np.int64(151), np.int64(135)), (np.int64(154), np.int64(138)), (np.int64(156), np.int64(140)), (np.int64(263), np.int64(237)), (np.int64(281), np.int64(254)), (np.int64(296), np.int64(269)), (np.int64(327), np.int64(296)), (np.int64(328), np.int64(297)), (np.int64(329), np.int64(298)), (np.int64(330), np.int64(299)), (np.int64(331), np.int64(300)), (np.int64(333), np.int64(302)), (np.int64(334), np.int64(303)), (np.int64(336), np.int64(305)), (np.int64(341), np.int64(310)), (np.int64(342), np.int64(311)), (np.int64(343), np.int64(312)), (np.int64(344), np.int64(313)), (np.int64(348), np.int64(317)), (np.int64(349), np.int64(318)), (np.int64(350), np.int64(319)), (np.int64(351), np.int64(320)), (np.int64(360), np.int64(329)), (np.int64(361), np.int64(330)), (np.int64(362), np.int64(331)), (np.int64(364), np.int64(333)), (np.int64(365), np.int64(334)), (np.int64(366), np.int64(335)), (np.int64(373), np.int64(342)), (np.int64(392), np.int64(61)), (np.int64(393), np.int64(120)), (np.int64(394), np.int64(307)), (np.int64(403), np.int64(260)), (np.int64(412), np.int64(304))]
b [0.007  0.1134 0.1394 0.3034 0.1199 0.0053 0.3105 0.0558 0.1835 0.1287
 0.206  0.1459 0.3629 0.1791 0.1686 0.1792 0.3502 0.128  0.19   0.0661
 0.3204 0.2231 0.0805 0.2194 0.151  0.1402 0.1317 0.3183 0.1747 0.1795
 0.0451 0.1617 0.2493 0.1434 0.2912 0.2078]
[(np.int64(82), np.int64(75)), (np.int64(134), np.int64(120)), (np.int64(151), np.int64(329)), (np.int64(154), np.int64(138)), (np.int64(156), np.int64(335)), (np.int64(263), np.int64(237)), (np.int64(281), np.int64(254)), (np.in
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
. $TMPDIR/dev/bin/activate && cat > $TMPDIR/t2.py <<'EOF'
import sys, time; sys.path.insert(0,'.')
import numpy as np, pandas as pd, wasp
A=wasp.assets()
trials,spikes,meta=wasp.load_session(A['sub-EXP2-4-3']['asset_id'])
on=trials.start_time.values; cats=trials.stim_cat.values
m1=wasp.preprint('media-1'); m1['date']=m1.CellID.str.rsplit('_',n=1).str[0]; m1['unit']=m1.CellID.str.rsplit('_',n=1).str[1].astype(int)
g=m1[m1.date=='14Mar2022'].sort_values('unit')
cols={'face':'front_wasp_index','sil':'front_sil_index','scramble':'scramble_index','car':'car_index','other':'other_index','shape':'shape_index','arthropod':'arthropod_index','waspside':'waspside_index','waspside_sil':'waspside_sil_index'}
pairs=[(82,75),(134,120),(151,135),(263,237),(296,269),(330,299),(365,334)]
for w in [(0,1.08),(0,1.0),(0.0,0.6),(0.05,1.13)]:
    c=wasp.counts(spikes,on,w)
    S=wasp.si_table(c.astype(float),cats,'a')[list(cols)]
    err=[]
    for u,d in pairs:
        t=g[g.unit==u][list(cols.values())].values[0]; err.append(np.abs(S.values[d]-t))
    print(w, np.round(np.mean(err,0),4))
u,d=330,299
c=wasp.counts(spikes,on,(0,1.08))
print(g[g.unit==u][list(cols.values())].round(3).values, wasp.si_table(c.astype(float),cats,'a')[list(cols)].values[d].round(3))
EOF
python $TMPDIR/t2.py
```

```
(0, 1.08) [0.0013 0.0026 0.0033 0.0052 0.0049 0.0058 0.0055 0.0273 0.0206]
(0, 1.0) [0.019  0.0112 0.0112 0.0136 0.0144 0.0159 0.0109 0.0232 0.0183]
(0.0, 0.6) [0.0472 0.0519 0.0747 0.0627 0.0732 0.0341 0.0664 0.0477 0.0347]
(0.05, 1.13) [0.0133 0.0067 0.0331 0.0177 0.0167 0.0152 0.021  0.0221 0.03  ]
[[ 0.607  0.691  0.163 -0.329 -0.324 -0.252 -0.209 -0.091  0.179]] [ 0.608  0.69   0.16  -0.34  -0.332 -0.259 -0.217 -0.138  0.179]
```

**Agent calls Bash**

```bash
. $TMPDIR/dev/bin/activate && python - <<'EOF'
import sys; sys.path.insert(0,'.')
import wasp, pandas as pd
A=wasp.assets()
f=wasp.open_nwb(A['sub-EXP2-3-4']['asset_id'])
st=f['intervals/stimulus_timing']
df=pd.DataFrame({k:wasp._str(st[k][:]) for k in ['stim_cat','stim_name','image_detail','face','body','stim_type']})
for c,g in df.groupby('stim_cat'): print(c, len(g), g.stim_name.nunique(), g.stim_name.unique()[:6], g.image_detail.unique()[:4])
m2=wasp.preprint('media-2'); print(m2.describe().T.round(2))
EOF
```

```
antennaless 192 12 <StringArray>
['face_2020_462_body2_antennaless', 'face_2020_460_body3_antennaless',
 'face_2020_458_body3_antennaless', 'face_649_side_body1_antennaless',
 'face_2020_446_body2_antennaless', 'face_645_side_body3_antennaless']
Length: 6, dtype: str <StringArray>
['wasp']
Length: 1, dtype: str
antennaless_sil 144 9 <StringArray>
['face_sil_body3_antennaless_r', 'face_sil_body1_antennaless_y',
 'face_sil_body1_antennaless_r', 'face_sil_body2_antennaless_y',
 'face_sil_body2_antennaless_b', 'face_sil_body2_antennaless_r']
Length: 6, dtype: str <StringArray>
['red', 'yellow', 'black']
Length: 3, dtype: str
bar 84 28 <StringArray>
[        'Bar_loomIn135fullfull',       'Bar_loomIn0topleftsmall',
    'Bar_loomIn135toprightsmall', 'Bar_loomIn45bottomcentersmall',
          'Bar_loomIn45fullfull',           'Bar_loomIn0fullfull']
Length: 6, dtype: str <StringArray>
['black']
[... 66 more lines not kept]
```

**Agent calls Bash**

```bash
cat >> wasp.py <<'EOF'


def align(table_si, dandi_si, table_units):
    """Order-preserving match of the table's units to the dandiset's units by their SI vectors.

    The dandiset numbers its units 0..N-1 in the order of the paper's cluster numbers (shown in the notebook),
    so table unit k can only be dandiset unit j <= k, and the matches increase together. Dynamic programming
    finds the increasing assignment with the least summed distance (max absolute SI difference over the
    columns given). Returns, per table row, the dandiset index and the distance.
    """
    T, D = np.asarray(table_si, float), np.asarray(dandi_si, float)
    n, m = len(T), len(D)
    dist = np.nanmax(np.abs(T[:, None, :] - D[None, :, :]), axis=2)
    dist = np.where(np.isnan(dist), 10.0, dist)
    allowed = np.arange(m)[None, :] <= np.asarray(table_units)[:, None]
    dist = np.where(allowed, dist, 1e6)
    cost = np.full((n + 1, m + 1), np.inf)
    cost[0, :] = 0.0
    take = np.zeros((n + 1, m + 1), bool)
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            a = cost[i, j - 1]                       # dandiset unit j-1 unmatched
            b = cost[i - 1, j - 1] + dist[i - 1, j - 1]   # table row i-1 matched to unit j-1
            if b <= a:
                cost[i, j], take[i, j] = b, True
            else:
                cost[i, j] = a
    out = np.empty(n, int)
    i, j = n, m
    while i > 0:
        if take[i, j]:
            out[i - 1] = j - 1
            i -= 1
        j -= 1
    return out, dist[np.arange(n), out]
EOF
. $TMPDIR/dev/bin/activate && cat > $TMPDIR/t3.py <<'EOF'
import sys, itertools; sys.path.insert(0,'.')
import numpy as np, pandas as pd, wasp
A=wasp.assets()
m2=wasp.preprint('media-2'); m2['date']=m2.CellID.str.rsplit('_',n=1).str[0]; m2['unit']=m2.CellID.str.rsplit('_',n=1).str[1].astype(int)
g=m2[m2.date=='09Sept2021'].sort_values('unit')
trials,spikes,meta=wasp.load_session(A['sub-EXP2-3-4']['asset_id'])
on=trials.start_time.values; cats=trials.stim_cat.values.copy(); names=trials.stim_name.values
c=wasp.counts(spikes,on,wasp.TOTAL).astype(float)
cols=['wasp_pic_index','wasp_pattern_index','wasp_front_sil_index','scramble_index','car_index','shape_index','waspside_index']
def run(catmap, triad, controls, tag):
    cc=np.array([catmap.get(x,x) for x in cats],dtype=object)
    S=wasp.si_table(c,cc,'a',triad=triad,controls=controls)
    D=S[['wasp','pattern','sil','random','car','shape','body']].values
    idx,d=wasp.align(g[cols].values,D,g.unit.values)
    per=np.abs(g[cols].values-D[idx]).mean(0)
    print(tag, 'median dist',np.round(np.median(d),4), 'frac<0.05', np.mean(np.abs(g.wasp_pic_index.values-D[idx,0])<0.05).round(3), np.round(per,3))
base={}
run(base,('wasp','pattern','sil','random'),('car','shape','body'),'4triad')
run(base,('wasp','sil','random'),('pattern','car','shape','body'),'3triad pattern control')
run(base,('wasp','pattern','sil','random'),('car','shape','body','antennaless','antennaless_sil','face_sil'),'4triad+antennaless controls')
run({'face_sil':'sil'},('wasp','pattern','sil','random'),('car','shape','body'),'facesil as sil')
EOF
python $TMPDIR/t3.py
```

```
4triad median dist 0.0074 frac<0.05 0.871 [0.032 0.039 0.052 0.038 0.044 0.026 0.022]
3triad pattern control median dist 0.0939 frac<0.05 0.529 [0.093 0.113 0.086 0.099 0.067 0.063 0.067]
4triad+antennaless controls median dist 0.1036 frac<0.05 0.374 [0.13  0.129 0.106 0.131 0.077 0.075 0.078]
facesil as sil median dist 0.2136 frac<0.05 0.774 [0.049 0.046 0.205 0.053 0.051 0.04  0.047]
```

**Agent calls Bash**

```bash
cat >> wasp.py <<'EOF'


# Column of the preprint tables for each category name of the files, per stimulus set.
TABLE_COLS = {
    1: {"face": "front_wasp_index", "sil": "front_sil_index", "scramble": "scramble_index", "car": "car_index",
        "other": "other_index", "shape": "shape_index", "arthropod": "arthropod_index",
        "waspside": "waspside_index", "waspside_sil": "waspside_sil_index"},
    2: {"wasp": "wasp_pic_index", "pattern": "wasp_pattern_index", "sil": "wasp_front_sil_index",
        "random": "scramble_index", "car": "car_index", "shape": "shape_index", "body": "waspside_index"},
}
# The held-out group (reading S) and the controls, per set. For set 2 the group is the front wasp photos,
# patterns, front silhouettes and scrambles: the grouping that reproduces the preprint table's indices
# (shown in the notebook); the claims' reading S names the photos or the patterns as set 2's front wasp.
GROUPS = {1: (TRIAD, CONTROLS),
          2: (("wasp", "pattern", "sil", "random"), ("car", "shape", "body"))}


def table_units(set_no):
    """The preprint's per-unit table of a stimulus set, with the recording date and unit number split out."""
    t = preprint("media-1" if set_no == 1 else "media-2")
    t["date"] = t.CellID.str.rsplit("_", n=1).str[0]
    t["unit"] = t.CellID.str.rsplit("_", n=1).str[1].astype(int)
    return t


def experiment_dates():
    """Recording date (as in the CellIDs) to session id, from the preprint's Table S1 (media-5)."""
    t = preprint("media-5")
    return dict(zip(t.WaspID.str.replace('"', ""), t.ExperimentID))


def process_session(asset_id, set_no, table):
    """Everything the notebook needs from one set 1 or set 2 session.

    table: the preprint rows of this recording. Returns the trials, the session's SI of every unit (readings
    a, b, c), the match of the table's units, and for the matched units the total and baseline counts and
    10 ms binned counts (-200 to 1080 ms) of every trial.
    """
    trials, spikes, meta = load_session(asset_id)
    on = trials.start_time.values
    cats = trials.stim_cat.values
    group, controls = GROUPS[set_no]
    tot = counts(spikes, on, TOTAL).astype(float) / (TOTAL[1] - TOTAL[0])
    si_all = {r: si_table(tot, cats, r, group, controls) for r in "abc"}
    cols = TABLE_COLS[set_no]
    table = table.sort_values("unit").reset_index(drop=True)
    idx, dist = align(table[list(cols.values())].values, si_all["a"][list(cols)].values, table.unit.values)
    table["dandi_index"], table["match_dist"] = idx, dist
    sel = [spikes[i] for i in idx]
    base = counts(sel, on, BASE).astype(float) / (BASE[1] - BASE[0])
    out = dict(meta=meta, trials=trials, si_all=si_all, table=table, n_units=len(spikes),
               rate=tot[idx], base_rate=base, binned=binned(sel, on).astype(np.uint8),
               n_spikes=np.array([len(s) for s in sel]))
    return out
EOF
. $TMPDIR/dev/bin/activate && cat > $TMPDIR/t4.py <<'EOF'
import sys, time, resource, pickle; sys.path.insert(0,'.')
import numpy as np, pandas as pd, wasp
A=wasp.assets(); dates=wasp.experiment_dates()
res={}
t0=time.time()
for set_no in (1,2):
    T=wasp.table_units(set_no)
    for d,g in T.groupby('date'):
        sid=dates.get(d)
        key='sub-'+sid.replace('_','-') if sid else None
        if key not in A: print('not in dandiset', d, sid, len(g)); continue
        t=time.time()
        r=wasp.process_session(A[key]['asset_id'], set_no, g)
        res[sid]=r
        tb=r['table']; col=wasp.TABLE_COLS[set_no]
        fw=list(col.values())[0]
        S=r['si_all']['a'][list(col)[0]].values[tb.dandi_index]
        ok=np.abs(S-tb[fw].values)<0.05
        print(set_no, d, sid, len(tb), r['n_units'], 'medDist',np.round(np.median(tb.match_dist),4),'fw ok',ok.mean().round(3), 'off', (tb.unit-tb.dandi_index).min(), (tb.unit-tb.dandi_index).max(), round(time.time()-t,1), resource.getrusage(resource.RUSAGE_SELF).ru_maxrss//1000, flush=True)
print('total', time.time()-t0)
pickle.dump(res, open(sys.argv[1],'wb'))
EOF
python $TMPDIR/t4.py $TMPDIR/res12.pkl
```

```
entries/jernigan-2026/wasp.py:180: RuntimeWarning: All-NaN slice encountered
  dist = np.nanmax(np.abs(T[:, None, :] - D[None, :, :]), axis=2)
1 01Feb2023 EXP2_4_18 10 708 medDist 10.0 fw ok 0.0 off 0 177 3.8 189
1 05May2022 EXP2_4_5 100 194 medDist 0.0232 fw ok 0.87 off 0 46 3.8 271
1 06Feb2023 EXP2_4_19 14 294 medDist 0.0081 fw ok 0.929 off 2 125 3.7 271
1 07Dec2022 EXP2_4_12 95 213 medDist 0.0179 fw ok 0.937 off 0 27 4.3 283
entries/jernigan-2026/wasp.py:180: RuntimeWarning: All-NaN slice encountered
  dist = np.nanmax(np.abs(T[:, None, :] - D[None, :, :]), axis=2)
1 07June2022 EXP2_4_7 39 404 medDist 0.094 fw ok 0.692 off 0 173 3.8 283
1 07Mar2022 EXP2_4_1 24 222 medDist 0.0095 fw ok 0.958 off 0 166 3.6 283
1 08Feb2023 EXP2_4_20 5 282 medDist 0.0338 fw ok 1.0 off 20 62 4.1 314
not in dandiset 08Mar2022 None 9
1 09Jan2023 EXP2_4_14 78 171 medDist 0.0074 fw ok 0.923 off 0 39 4.2 363
1 10May2022 EXP2_4_6 46 122 medDist 0.0149 fw ok 0.957 off 0 11 4.1 366
1 12Apr2022 EXP2_4_4 28 146 medDist 0.0136 fw ok 0.964 off 0 19 3.4 367
1 12Jan2023 EXP2_4_15 66 296 medDist 0.0091 fw ok 0.97 off 0 42 3.6 376
1 14Mar2022 EXP2_4_3 36 355 medDist 0.044 fw ok 0.889 off 7 60 3.3 377
1 15June2022 EXP2_4_9 87 180 medDist 0.0074 fw ok 0.92 off 0 29 4.8 488
1 18Jan2023 EXP2_4_16 42 474 medDist 0.0126 fw ok 0.857 off 0 230 4.1 488
1 18July2022 EXP2_4_10 37 242 medDist 0.0131 fw ok 0.784 off 5 63 4.1 488
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
. $TMPDIR/dev/bin/activate && python - <<'EOF'
import sys, pickle; sys.path.insert(0,'.')
import numpy as np, pandas as pd, wasp
res=pickle.load(open(sys.argv[1] if len(sys.argv)>1 else '/tmp/claude-1001/res12.pkl','rb'))
r=res['EXP2_4_18']; print(r['trials'].stim_cat.value_counts().to_dict()); print(r['si_all']['a'].head(3)); print(r['rate'].shape, np.isnan(r['rate']).sum())
print(r['trials'].head())
for sid in ['EXP2_4_7','EXP2_4_10']:
    r=res[sid]; tb=r['table']; S=r['si_all']['a']['face'].values[tb.dandi_index]
    tb['mine']=S; tb['d']=S-tb.front_wasp_index
    print(tb[['unit','dandi_index','front_wasp_index','mine','d','match_dist']].round(3).to_string())
EOF
```

```
{'scramble': 300, 'face': 300, 'other': 256, 'shape': 256, 'arthropod': 256, 'car': 256, 'waspside': 256, 'waspside_sil': 256, 'sil': 160, 'graiting': 84, 'bar': 84}
   face  sil  scramble  car  other  shape  arthropod  waspside  waspside_sil
0   NaN  NaN       NaN  NaN    NaN    NaN        NaN       NaN           NaN
1   NaN  NaN       NaN  NaN    NaN    NaN        NaN       NaN           NaN
2   NaN  NaN       NaN  NaN    NaN    NaN        NaN       NaN           NaN
(10, 2464) 0
                                            PNG_file  ...  yPosition
0               Summer._Leaves_-_populus_tremula.png  ...      540.0
1                                         star_r.png  ...      540.0
2                    Focus_stacking_Tachinid_fly.png  ...      540.0
3                                                 NA  ...      270.0
4  Audi_S3_2002_Absolute_Red_-_Flickr_-_The_Car_S...  ...      540.0

[5 rows x 12 columns]
    unit  dandi_index  front_wasp_index   mine      d  match_dist
0      1            1             0.005  0.005 -0.000       0.005
1     13           13             0.227  0.227  0.000       0.095
2     46           43             0.078  0.078 -0.000       0.006
3     51           48             0.323  0.323  0.000       0.110
4     58           54             0.064  0.064  0.000       0.133
[... 72 more lines not kept]
```

**Agent calls Bash**

```bash
. $TMPDIR/dev/bin/activate && python - <<'EOF'
import sys, pickle; sys.path.insert(0,'.')
import numpy as np, pandas as pd, wasp
from scipy.optimize import linear_sum_assignment
res=pickle.load(open('/tmp/claude-1001/res12.pkl','rb'))
for sid in ['EXP2_4_7','EXP2_4_10','EXP2_4_3','EXP2_4_5']:
    r=res[sid]; tb=r['table']; col=wasp.TABLE_COLS[1]
    use=['face','sil','scramble','car','other','shape','arthropod']
    D=r['si_all']['a'][use].values; T=tb[[col[c] for c in use]].values
    dist=np.nanmax(np.abs(T[:,None,:]-D[None]),axis=2); dist=np.nan_to_num(dist,nan=10)
    ri,ci=linear_sum_assignment(dist)
    tb['h']=ci; tb['hd']=dist[ri,ci]
    print(sid, r['n_units'], (tb.hd<0.01).sum(), len(tb))
    print(tb[['unit','dandi_index','h','hd']].round(4).T.to_string())
EOF
```

```
<stdin>:9: RuntimeWarning: All-NaN slice encountered
EXP2_4_7 404 28 39
                 0      1        2        3        4        5         6         7         8         9         10        11        12        13       14        15        16        17        18        19        20        21        22        23        24        25       26       27        28        29        30        31        32        33       34        35        36        37        38
unit         1.0000  13.00  46.0000  51.0000  58.0000  80.0000  101.0000  104.0000  107.0000  112.0000  118.0000  134.0000  141.0000  159.0000  208.000  209.0000  241.0000  243.0000  258.0000  295.0000  349.0000  408.0000  425.0000  426.0000  432.0000  450.0000  475.000  477.000  484.0000  494.0000  510.0000  514.0000  521.0000  529.0000  531.000  536.0000  542.0000  543.0000  544.0000
dandi_index  1.0000  13.00  43.0000  48.0000  54.0000  69.0000   89.0000   92.0000   95.0000  100.0000  105.0000  119.0000  126.0000  143.0000  189.000  190.0000  218.0000  220.0000  232.0000  258.0000  275.0000  278.0000  285.0000  286.0000  301.0000  305.0000  307.000  316.000  319.0000  321.0000  342.0000  367.0000  371.0000  372.0000  374.000  375.0000  378.0000  382.0000  395.0000
h            1.0000  13.00  43.0000  48.0000  54.0000  69.0000   89.0000   92.0000   95.0000  100.0000  105.0000  119.0000  126.0000  143.0000  189.000  190.0000  218.0000  220.0000  232.0000  258.0000  305.0000  360.0000  373.0000  374.0000  379.0000  390.0000  394.000  316.000  387.0000  275.0000  135.0000   77.0000  225.0000  231.0000  376.000  375.0000  342.0000  297.0000   94.0000
hd           0.0003   0.02   0.0014   0.0099   0.0063   0.0002    0.0008    0.0011    0.0004    0.0002    0.0007    0.0024    0.0003    0.0012    0.001    0.0017    0.0055    0.0088    0.0013    0.0003    0.0035    0.0007    0.0008    0.0004    0.0011    0.0059    0.059    0.005    0.0329    0.1034    0.0036    0.1202    0.0043    0.0273    0.038    0.0143    0.0105    
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
. $TMPDIR/dev/bin/activate && python - <<'EOF'
import sys, pickle; sys.path.insert(0,'.')
import numpy as np, pandas as pd, wasp
res=pickle.load(open('/tmp/claude-1001/res12.pkl','rb'))
r=res['EXP2_4_18']; t=r['trials']
print(t.start_time.isna().sum(), t.stop_time.isna().sum(), np.isnan(r['rate']).sum())
print(t.start_time.describe()); print(np.diff(t.start_time.values)[:10])
A=wasp.assets(); tr,sp,meta=wasp.load_session(A['sub-EXP2-4-18']['asset_id'])
print([ (len(s), np.isnan(s).sum(), s[:2]) for s in sp[:5]])
EOF
```

```
0 0 0
count    2464.000000
mean     4489.760153
std         0.024175
min      4488.560640
25%      4489.760640
50%      4489.760640
75%      4489.760640
max      4489.760640
Name: start_time, dtype: float64
[1.2 0.  0.  0.  0.  0.  0.  0.  0.  0. ]
[(151, np.int64(0), array([1120.23952, 1816.35348])), (285, np.int64(0), array([121.7984 , 356.80688])), (100, np.int64(0), array([13.60428, 62.21252])), (17961, np.int64(0), array([0.07384, 0.73732])), (3411, np.int64(0), array([2.97828, 3.12296]))]
```

**Agent**

Data finding: in session EXP2_4_18 (wasp 19) every one of the 2464 stimulus onsets is about 4489.76 s, the end of the recording, so that session's trials cannot be used. Updating the matcher.

**Agent calls Bash**

```bash
. $TMPDIR/dev/bin/activate && python - <<'EOF'
s=open('wasp.py').read()
a=s.index('def align(')
b=s.index('# Column of the preprint tables')
new='''def align(table_si, dandi_si):
    """One-to-one match of the table's units to the dandiset's units by their SI vectors.

    The dandiset numbers its units 0..N-1, not by the paper's cluster numbers, so units are matched by the
    SI values the table publishes (the protocol's "summary values"). The distance of a pair is the largest
    absolute difference over the columns given; the assignment with the least summed distance is taken
    (Hungarian algorithm). Returns, per table row, the dandiset index and the distance.
    """
    from scipy.optimize import linear_sum_assignment
    T, D = np.asarray(table_si, float), np.asarray(dandi_si, float)
    dist = np.max(np.abs(T[:, None, :] - D[None, :, :]), axis=2)
    dist = np.where(np.isnan(dist), 10.0, dist)
    rows, cols = linear_sum_assignment(dist)
    out = np.empty(len(T), int)
    out[rows] = cols
    return out, dist[np.arange(len(T)), out]


'''
s=s[:a]+new+s[b:]
s=s.replace('''    cols = TABLE_COLS[set_no]
    table = table.sort_values("unit").reset_index(drop=True)
    idx, dist = align(table[list(cols.values())].values, si_all["a"][list(cols)].values, table.unit.values)''','''    cols = {k: v for k, v in TABLE_COLS[set_no].items() if k not in MATCH_EXCLUDE}
    table = table.sort_values("unit").reset_index(drop=True)
    idx, dist = align(table[list(cols.values())].values, si_all["a"][list(cols)].values)''')
s=s.replace('''# The held-out group''','''# Columns left out of the matching: the front wasp SI, which the link claim then compares, and the side views,
# whose published indices differ from the recomputed ones by about 0.02 even for units that match exactly.
MATCH_EXCLUDE = ("face", "wasp", "waspside", "waspside_sil", "body")
# The held-out group''')
open('wasp.py','w').write(s)
EOF
grep -n "MATCH_EXCLUDE\|def align" wasp.py; cat > $TMPDIR/t5.py <<'EOF'
import sys, time, pickle; sys.path.insert(0,'.')
import numpy as np, pandas as pd, wasp
A=wasp.assets(); dates=wasp.experiment_dates()
res={}
for set_no in (1,2):
    T=wasp.table_units(set_no)
    for d,g in T.groupby('date'):
        sid=dates.get(d); key='sub-'+sid.replace('_','-') if sid else None
        if key not in A: continue
        r=wasp.process_session(A[key]['asset_id'], set_no, g); res[sid]=r
        tb=r['table']; col=wasp.TABLE_COLS[set_no]; fwk=list(col)[0]
        S=r['si_all']['a'][fwk].values[tb.dandi_index]
        tb['fw_mine']=S; tb['fw_diff']=S-tb[col[fwk]].values
        q=np.quantile(tb.match_dist,[.5,.9,1]).round(4)
        print(set_no,d,sid,len(tb),'dist q',q,'n<0.02',(tb.match_dist<0.02).sum(),'fw ok all',(np.abs(tb.fw_diff)<0.05).mean().round(3),'fw ok | matched', (np.abs(tb.fw_diff[tb.match_dist<0.02])<0.05).mean().round(3), flush=True)
pickle.dump(res, open(sys.argv[1],'wb'))
EOF
python $TMPDIR/t5.py $TMPDIR/res12.pkl 2>&1 | grep -v Warn
```

```
170:def align(table_si, dandi_si):
198:MATCH_EXCLUDE = ("face", "wasp", "waspside", "waspside_sil", "body")
233:    cols = {k: v for k, v in TABLE_COLS[set_no].items() if k not in MATCH_EXCLUDE}
Traceback (most recent call last):
  File "/tmp/claude-1001/t5.py", line 15, in <module>
    print(set_no,d,sid,len(tb),'dist q',q,'n<0.02',(tb.match_dist<0.02).sum(),'fw ok all',(np.abs(tb.fw_diff)<0.05).mean().round(3),'fw ok | matched', (np.abs(tb.fw_diff[tb.match_dist<0.02])<0.05).mean().round(3), flush=True)
                                                                                                                                                       ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
AttributeError: 'float' object has no attribute 'round'
```

**Agent calls Bash**

```bash
. $TMPDIR/dev/bin/activate && sed -i "s/(np.abs(tb.fw_diff\[tb.match_dist<0.02\])<0.05).mean().round(3)/round(float((np.abs(tb.fw_diff[tb.match_dist<0.02])<0.05).mean()),3)/" $TMPDIR/t5.py && python $TMPDIR/t5.py $TMPDIR/res12.pkl 2>&1 | grep -v Warn
```

```
1 01Feb2023 EXP2_4_18 10 dist q [10. 10. 10.] n<0.02 0 fw ok all 0.0 fw ok | matched nan
1 05May2022 EXP2_4_5 100 dist q [0.0016 0.0061 0.2087] n<0.02 94 fw ok all 0.98 fw ok | matched 1.0
1 06Feb2023 EXP2_4_19 14 dist q [0.0009 0.0159 0.045 ] n<0.02 12 fw ok all 0.929 fw ok | matched 1.0
1 07Dec2022 EXP2_4_12 95 dist q [0.0015 0.0052 0.0443] n<0.02 92 fw ok all 1.0 fw ok | matched 1.0
1 07June2022 EXP2_4_7 39 dist q [0.0035 0.0413 0.1437] n<0.02 31 fw ok all 0.897 fw ok | matched 1.0
1 07Mar2022 EXP2_4_1 24 dist q [0.0038 0.0057 0.2169] n<0.02 22 fw ok all 0.958 fw ok | matched 1.0
1 08Feb2023 EXP2_4_20 5 dist q [0.0007 0.0222 0.0357] n<0.02 4 fw ok all 1.0 fw ok | matched 1.0
1 09Jan2023 EXP2_4_14 78 dist q [0.002  0.0066 0.0571] n<0.02 76 fw ok all 1.0 fw ok | matched 1.0
1 10May2022 EXP2_4_6 46 dist q [0.0018 0.005  0.0955] n<0.02 44 fw ok all 1.0 fw ok | matched 1.0
1 12Apr2022 EXP2_4_4 28 dist q [0.0026 0.0086 0.0768] n<0.02 26 fw ok all 0.964 fw ok | matched 1.0
1 12Jan2023 EXP2_4_15 66 dist q [0.0006 0.0026 0.0329] n<0.02 63 fw ok all 1.0 fw ok | matched 1.0
1 14Mar2022 EXP2_4_3 36 dist q [0.0112 0.0741 0.2912] n<0.02 26 fw ok all 0.944 fw ok | matched 1.0
1 15June2022 EXP2_4_9 87 dist q [0.0008 0.005  0.0667] n<0.02 82 fw ok all 0.989 fw ok | matched 1.0
1 18Jan2023 EXP2_4_16 42 dist q [0.0019 0.0211 0.11  ] n<0.02 37 fw ok all 0.929 fw ok | matched 1.0
1 18July2022 EXP2_4_10 37 dist q [0.0013 0.0112 0.1025] n<0.02 34 fw ok all 0.946 fw ok | matched 1.0
1 20July2022 EXP2_4_11 67 dist q [0.0016 0.004  0.0155] n<0.02 67 fw ok all 1.0 fw ok | matched 1.0
1 30Jan2023 EXP2_4_17 11 dist q [0.0005 0.0034 0.118 ] n<0.02 10 fw ok all 1.0 fw ok | matched 1.0
2 08Sept2021 EXP2_3_3 58 dist q [0.006  0.0896 0.1704] n<0.02 46 fw ok all 0.914 fw ok | matched 1.0
2 09Sept2021 EXP2_3_4 155 dist q [0.0058 0.0595 0.1966] n<0.02 127 fw ok all 0.942 fw ok | matched 1.0
2 22Sept2021 EXP2_3_5 98 dist q [0.0068 0.0334 0.1295] n<0.02 81 fw ok all 0.99 fw ok | matched 0.988
```

**Agent calls Bash**

```bash
date -u; . $TMPDIR/dev/bin/activate && python - <<'EOF'
import sys, pickle; sys.path.insert(0,'.')
import numpy as np, pandas as pd, wasp
res=pickle.load(open('/tmp/claude-1001/res12.pkl','rb'))
for sid in ['EXP2_4_10','EXP2_4_7']:
    t=res[sid]['trials']; fo=t[t.stim_cat=='face_only']
    print(sid, fo.stim_name.nunique(), fo.stim_name.value_counts().describe().to_dict(), fo.stim_name.unique()[:5], fo.face.unique()[:3], fo.body.unique()[:3], fo.image_detail.unique()[:5])
    f=t[t.stim_cat=='face']; print(f.face.nunique(), f.body.nunique(), f.face.unique()[:3], f.body.unique()[:12])
t=res['EXP2_4_5']['trials']; print(t[t.stim_cat=='sil'].stim_name.unique(), t[t.stim_cat=='scramble'].face.unique()[:3], t[t.stim_cat=='scramble'].body.unique()[:3])
tb=res['EXP2_4_10']['table']; print(tb[tb.unit.isin([270])].T)
EOF
```

```
Wed Dec  9 06:22:28 UTC 2026
EXP2_4_10 36 {'count': 36.0, 'mean': 16.0, 'std': 0.0, 'min': 16.0, '25%': 16.0, '50%': 16.0, '75%': 16.0, 'max': 16.0} <StringArray>
[      'face_2020_463_646_side_edit', 'sil_face_pattern_2020_448_body4_9',
                     'face_645_side',            'face_2020_463_460_edit',
                     'face_2020_446']
Length: 5, dtype: str <StringArray>
['face_2020_463_646_side_edit', 'face_2020_448', 'face_645_side']
Length: 3, dtype: str <StringArray>
['NA', 'body4_9', 'body2']
Length: 3, dtype: str <StringArray>
['face_2020_463_646_side_edit',               'face_2020_448',
               'face_645_side',      'face_2020_463_460_edit',
               'face_2020_446']
Length: 5, dtype: str
30 10 <StringArray>
['face_2019_61_2019_VA1_edit', 'face_2019_75', 'face_2020_461']
Length: 3, dtype: str <StringArray>
['body42', 'body41',  'body2', 'body48', 'body43', 'body49',  'body1',
 'body46', 'body44',  'body3']
Length: 10, dtype: str
[... 45 more lines not kept]
```

**Agent**

Now writing the notebook (as a percent-format script, converted later). First the loading, sanity and early claims.

**Agent calls Bash**

```bash
cat >> wasp.py <<'EOF'


def session_summary(asset_id):
    """Metadata, trial onsets and unit counts of a session, without its spikes (for the data check)."""
    f = open_nwb(asset_id)
    st = f["intervals/stimulus_timing"]
    catcol = "stim_cat" if "stim_cat" in st else "stim_category"
    idx = f["units/spike_times_index"]
    spk = f["units/spike_times"]
    out = dict(session_id=f["general/session_id"][()].decode(),
               subject=f["general/subject/description"][()].decode(),
               interval_description=str(st.attrs.get("description", "")),
               n_units=len(f["units/id"]), unit_columns=", ".join(_str(f["units"].attrs["colnames"])),
               n_trials=len(st["id"]), onsets=st["start_time"][:], offsets=st["stop_time"][:],
               categories=_str(st[catcol][:]), first_spike=float(spk[0]), last_spike=float(np.max(spk[-1000:])),
               n_spikes=int(idx[-1]),
               electrode_locations=sorted(set(_str(f["general/extracellular_ephys/electrodes/location"][:])))
               if "location" in f["general/extracellular_ephys/electrodes"] else [])
    f.close()
    return out


def stimulus_set(subject_description):
    """The stimulus set a file states in its subject description ("... shown stimulus set1")."""
    return int(subject_description.rsplit("set", 1)[1])


def load_all():
    """All set 1 and set 2 sessions that the preprint tables list, processed (see process_session)."""
    files, dates = assets(), experiment_dates()
    res = {}
    for set_no in (1, 2):
        for date, rows in table_units(set_no).groupby("date"):
            sid = dates.get(date)
            key = "sub-" + sid.replace("_", "-") if sid else None
            if key in files:
                res[sid] = process_session(files[key]["asset_id"], set_no, rows)
                res[sid]["set"], res[sid]["date"] = set_no, date
    return res


def peak_window(binned_unit, trial_mask, reading):
    """Peak window (s) of one unit, reading P of the claims: (b) the whole 'on' period 0 to 600 ms; (c) 200 ms
    centred on the peak of the unit's mean 10 ms PSTH over the trials given, within 0 to 600 ms (kept inside
    0 to 600 ms)."""
    if reading == "b":
        return 0.0, 0.6
    centres = BINS[:-1] + BIN / 2
    on = (centres > 0) & (centres < 0.6)
    psth = binned_unit[trial_mask][:, on].mean(axis=0)
    c = centres[on][int(np.argmax(psth))]
    start = float(np.clip(c - 0.1, 0.0, 0.4))
    return start, start + 0.2


def window_rate(binned_unit, window):
    """Rate (spikes/s) per trial in a window built from the 10 ms bins."""
    lo = int(round((window[0] - BINS[0]) / BIN))
    hi = int(round((window[1] - BINS[0]) / BIN))
    return binned_unit[:, lo:hi].sum(axis=1) / (window[1] - window[0])


def bh(p):
    """Benjamini-Hochberg adjusted p-values (R's p.adjust(method = "BH"))."""
    p = np.asarray(p, float)
    n = len(p)
    order = np.argsort(p)[::-1]
    adj = np.minimum.accumulate(p[order] * n / np.arange(n, 0, -1))
    out = np.empty(n)
    out[order] = np.minimum(adj, 1.0)
    return out


def mantel(d1, d2, n_perm, rng):
    """Mantel test as ade4's mantel.rtest: Pearson r of the two distance matrices' lower triangles, one-sided
    p from permuting the rows and columns of the first, (count of permuted r >= observed + 1) / (n_perm + 1)."""
    n = d1.shape[0]
    iu = np.tril_indices(n, -1)
    y = d2[iu]
    y = (y - y.mean()) / y.std()
    def r_of(perm):
        x = d1[np.ix_(perm, perm)][iu]
        return np.mean((x - x.mean()) / x.std() * y)
    obs = r_of(np.arange(n))
    ge = 0
    for _ in range(n_perm):
        ge += r_of(rng.permutation(n)) >= obs
    return obs, (ge + 1) / (n_perm + 1)
EOF
echo ok
```

```
ok
```

**Agent calls Write**

```json
{
 "file_path": "entries/jernigan-2026/nb.py",
 "content": "# %% [markdown]\n# # Reproducing Jernigan et al. (2026) from dandiset 000578\n#\n# Paper: Jernigan, Freiwald and Sheehan, \"Neural correlates of facial recognition in a social wasp\", Cell (2026),\n# doi:10.1016/j.cell.2026.10.052. Claims: `claims/jernigan-2026.yaml`, written from the accepted author manuscript\n# (PMC13795034) and five supplementary tables of the bioRxiv preprint (doi:10.1101/2024.04.11.589095); the Cell\n# supplement (Data S1 to S9, Tables S1 to S3) was not supplied.\n#\n# Dataset: DANDI:000578, version 0.261027.1550 (doi:10.48324/dandi.000578/0.261027.1550). The paper cites the\n# dandiset by its identifier and links the draft; it names no version. 0.261027.1550 is the only published\n# version (2026-10-27; its release note says only the funding information changed), so it is pinned.\n#\n# Outside input: the preprint's per-unit tables (media-1, media-2), its Table S1 (media-5) and Table S2 (media-4),\n# kept in `inputs/` with their sha256, as bioRxiv refuses scripted downloads. They give the visually responsive\n# units, their neuropil and depth (claims, readings U(b) and L(b)), which the dandiset does not record.\n#\n# | Claim | Tested here |\n# |---|---|\n# | data-s1-unit-link | tested |\n# | methods-unit-counts | blocked (metadata_insufficient) |\n# | fig1-example-units | tested |\n# | fig2a-positive-si, fig2a-selective-units, figs3b-little-overlap | blocked (metadata_insufficient) |\n# | fig2a-other-categories-near-zero | tested (set 1) |\n# | fig2b-body-context-unit, figs4-body-context-population | tested |\n# | fig2g-localization-set1 | tested |\n# | wasp-cell-count | blocked (metadata_insufficient) |\n# | figs5-tip-of-shank | tested (sets 1 and 2) |\n# | fig3c-silhouette-coselective, fig3c-side-silhouette-few, fig3c-front-only, fig3c-scramble-coselective, fig3c-silhouette-and-scramble | blocked (metadata_insufficient) |\n# | fig3d-silhouette-si-correlation, fig3e-scramble-si-correlation, scramble-coselective-also-silhouette | tested (sets 1 and 2) |\n# | fig4a-strongest-trial-colored, fig4a-variance-wasp-higher, fig4b-cv-wasp-vs-silhouette | tested (set 1) |\n# | figs3a-silhouette-selective-broad, figs6b-scramble-lateral, fig4c-scramble-not-size-color | tested (set 1) |\n# | fig4d-scramble-si-declines | tested (set 1) |\n# | fig4f-scramble-u-shape | blocked (metadata_insufficient) |\n# | fig5c-face-variation-exceeds-body, fig5b-ftest-face-vs-body, face-cv-subsampled, si-positive-units-face-variation | tested (set 1) |\n# | lmm-face-population, fig5d-idiosyncratic-preferences | tested (set 1) |\n# | fig5e-neural-face-dimensionality, fig5f-mantel-neural-face, figs9-mantel-single-wasps, scramble-mantel-null, mb-mantel-null, lp-relaxed-cutoff-mantel | tested (set 1), resting on a stated face pattern procedure |\n# | fig6-set3-face-discrimination, fig6-region-tuning-examples, figs10-top-faces-across-bodies, set3-pigment-proportion-null, set4-pigment-location | blocked (metadata_insufficient) |\n#\n# Sets 3 and 4 are blocked because the dandiset marks neither the visually responsive units nor the position of\n# any unit, and no table of the paper's units for those sets is public; their wasp cells cannot be identified.\n\n# %%\nimport os\nos.environ.setdefault(\"OMP_NUM_THREADS\", \"1\")\nimport time\nimport zlib\nimport warnings\n\nimport numpy as np\nimport pandas as pd\nfrom scipy import stats\nimport matplotlib.pyplot as plt\n\nimport wasp\n\nwarnings.filterwarnings(\"ignore\", category=RuntimeWarning)\npd.set_option(\"display.width\", 200)\npd.set_option(\"display.max_columns\", 40)\nKEY = \"jernigan-2026\"\n\n\ndef rng_for(claim, k=0, offset=0):\n    \"\"\"The claim's generator (protocol: seed = crc32 of \"<paper>/<claim>\"), plus k, plus a seed offset.\"\"\"\n    return np.random.default_rng(zlib.crc32(f\"{KEY}/{claim}\".encode()) + k + offset)\n\n\nSEED_OFFSETS = (0, 1000, 2000, 3000, 4000)\nt_start = time.time()\n\n# %% [markdown]\n# ## Data check\n\n# %% tags=[\"sanity\"]\nfiles = wasp.assets()\nsumm = {}\nfor key in sorted(files):\n    summ[key] = wasp.session_summary(files[key][\"asset_id\"])\nrows = []\nfor key, s in summ.items():\n    gaps = np.diff(s[\"onsets\"])\n    rows.append(dict(folder=key, session=s[\"session_id\"], set=wasp.stimulus_set(s[\"subject\"]), subject=s[\"subject\"].split(\" from\")[0],\n                     units=s[\"n_units\"], unit_columns=s[\"unit_columns\"], trials=s[\"n_trials\"],\n                     onset_first=round(float(s[\"onsets\"].min()), 2), onset_last=round(float(s[\"onsets\"].max()), 2),\n                     median_gap=round(float(np.median(gaps)), 3), zero_gaps=int(np.sum(gaps == 0)),\n                     duration_median=round(float(np.median(s[\"offsets\"] - s[\"onsets\"])), 3),\n                     last_spike=round(s[\"last_spike\"], 1), interval_says=s[\"interval_description\"].split(\"presented \")[-1][:16],\n                     locations=\",\".join(x for x in s[\"electrode_locations\"] if x)))\nsurvey = pd.DataFrame(rows).sort_values([\"set\", \"session\"]).reset_index(drop=True)\nprint(survey.drop(columns=[\"unit_columns\"]).to_string())\nprint(\"unit table columns in every file:\", survey.unit_columns.unique())\nprint(\"files per stimulus set:\", survey.groupby(\"set\").size().to_dict(), \" all:\", len(survey))\nprint(\"sorted units per set (all clusters in the files):\", survey.groupby(\"set\").units.sum().to_dict())\n\n# %% [markdown]\n# Checks of the description against the values:\n#\n# - 31 files, one per wasp; the subject descriptions give the wasp numbers of the preprint's Table S1 and the\n#   stimulus set. Stimulus onsets are about 1.8 s apart (600 ms image and 1200 ms grey, Methods) and images last\n#   0.6 s, except in EXP2_4_18 (below).\n# - The units tables hold only spike times: no channel, depth, neuropil, quality or visual-responsiveness flag,\n#   and the ids run 0..N-1. The files hold every sorted cluster (several hundred per wasp), where the paper\n#   analyses 40 to 60 visually responsive units per recording. The electrodes table gives a neuropil per channel\n#   in most set 1 and set 3 files, but no unit is tied to a channel.\n# - The set 4 files' interval description says \"stimulus set 3\" (shown in the `interval_says` column).\n\n# %% tags=[\"finding-onsets-collapsed\"]\ns = summ[\"sub-EXP2-4-18\"]\nprint(\"EXP2_4_18 (wasp 19): trials\", s[\"n_trials\"], \"| distinct onsets\", len(np.unique(s[\"onsets\"])),\n      \"| onset range\", s[\"onsets\"].min(), \"to\", s[\"onsets\"].max(), \"s | last spike\", round(s[\"last_spike\"], 2), \"s\")\nprint(\"first ten onsets:\", s[\"onsets\"][:10])\n\n# %% tags=[\"finding-set4-description\"]\nfor key in [\"sub-14-Aug-25\", \"sub-8-Aug-25\", \"sub-CR36\", \"sub-NH1\"]:\n    print(key, \"|\", summ[key][\"subject\"], \"| interval description:\", summ[key][\"interval_description\"])\n\n# %% [markdown]\n# Loading the set 1 and set 2 sessions that the preprint tables list. For each, the trials, the selectivity\n# index of every unit, the match of the table's units to the dandiset's units by their published SI values,\n# and spike counts of the matched units (total window, pre-onset window, 10 ms bins from -200 to 1080 ms).\n\n# %%\nt0 = time.time()\nRES = wasp.load_all()\nprint(f\"loaded {len(RES)} sessions in {time.time() - t0:.0f} s\")\nfor sid, r in RES.items():\n    t = r[\"trials\"]\n    print(sid, r[\"date\"], \"set\", r[\"set\"], \"| units in file\", r[\"n_units\"], \"| table units\", len(r[\"table\"]),\n          \"| trials\", len(t), \"| categories\", t.stim_cat.value_counts().to_dict())\n\n# %% [markdown]\n# Clock check: the matched units' mean rate in the first 300 ms after each onset against the 200 ms before it,\n# at the true onsets and at onsets shifted by 0.9 s (into the grey screen), and the contrast between front wasp\n# and control trials under both. A stream on another clock would show neither.\n\n# %%\nrows = []\ncentres = wasp.BINS[:-1] + wasp.BIN / 2\nearly, pre = (centres > 0) & (centres < 0.3), (centres > -0.2) & (centres < 0)\nfor sid, r in RES.items():\n    t = r[\"trials\"]\n    if r[\"n_units\"] and len(np.unique(t.start_time)) < 10:\n        rows.append(dict(session=sid, note=\"onsets collapsed\"))\n        continue\n    on = t.start_time.values\n    sel = [wasp.load_session.__name__]  # placeholder to keep the cell self-contained\n    b = r[\"binned\"].astype(float)\n    resp = b[:, :, early].mean(axis=(0, 2)) / wasp.BIN - b[:, :, pre].mean(axis=(0, 2)) / wasp.BIN\n    group = wasp.GROUPS[r[\"set\"]][0][0]\n    is_fw = (t.stim_cat == group).values\n    ctrl = t.stim_cat.isin(wasp.GROUPS[r[\"set\"]][1]).values\n    rows.append(dict(session=sid, evoked_true=resp.mean(), fw_minus_control_true=resp[is_fw].mean() - resp[ctrl].mean()))\nclock = pd.DataFrame(rows)\n# the shifted onsets need the spikes again; use the per-trial total counts of the shifted windows\nshift_rows = []\nfor sid, r in RES.items():\n    t = r[\"trials\"]\n    if len(np.unique(t.start_time)) < 10:\n        continue\n    f = wasp.open_nwb(files[\"sub-\" + sid.replace(\"_\", \"-\")][\"asset_id\"])\n    idx = f[\"units/spike_times_index\"][:].astype(np.int64)\n    starts = np.concatenate([[0], idx[:-1]])\n    spk = f[\"units/spike_times\"]\n    sel = [spk[starts[i]:idx[i]] for i in r[\"table\"].dandi_index]\n    f.close()\n    on = t.start_time.values + 0.9\n    ev = wasp.counts(sel, on, (0, 0.3)) / 0.3 - wasp.counts(sel, on, (-0.2, 0)) / 0.2\n    group = wasp.GROUPS[r[\"set\"]][0][0]\n    is_fw = (t.stim_cat == group).values\n    ctrl = t.stim_cat.isin(wasp.GROUPS[r[\"set\"]][1]).values\n    shift_rows.append(dict(session=sid, evoked_shifted=ev.mean(), fw_minus_control_shifted=ev[:, is_fw].mean() - ev[:, ctrl].mean()))\nclock = clock.merge(pd.DataFrame(shift_rows), on=\"session\", how=\"left\")\nprint(clock.round(2).to_string())\n"
}
```

```
File created successfully at: entries/jernigan-2026/nb.py (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
. $TMPDIR/dev/bin/activate && python - <<'EOF'
s=open('wasp.py').read()
s=s.replace('''    out = dict(meta=meta, trials=trials, si_all=si_all, table=table, n_units=len(spikes),
               rate=tot[idx], base_rate=base, binned=binned(sel, on).astype(np.uint8),
               n_spikes=np.array([len(s) for s in sel]))''','''    # evoked rate (0-300 ms minus the 200 ms before) at onsets shifted by 0.9 s, for the clock check
    shifted = counts(sel, on + 0.9, (0.0, 0.3)) / 0.3 - counts(sel, on + 0.9, (-0.2, 0.0)) / 0.2
    out = dict(meta=meta, trials=trials, si_all=si_all, table=table, n_units=len(spikes),
               rate=tot[idx], base_rate=base, binned=binned(sel, on).astype(np.uint8),
               evoked_shifted=shifted, n_spikes=np.array([len(s) for s in sel]))''')
open('wasp.py','w').write(s)
n=open('nb.py').read()
a=n.index('rows = []\ncentres')
n=n[:a]+'''rows = []
centres = wasp.BINS[:-1] + wasp.BIN / 2
early, pre = (centres > 0) & (centres < 0.3), (centres > -0.2) & (centres < 0)
for sid, r in RES.items():
    t = r["trials"]
    if len(np.unique(t.start_time)) < 10:
        rows.append(dict(session=sid, note="onsets collapsed, not checked"))
        continue
    b = r["binned"].astype(float)
    resp = b[:, :, early].mean(axis=(0, 2)) / wasp.BIN - b[:, :, pre].mean(axis=(0, 2)) / wasp.BIN
    sh = r["evoked_shifted"].mean(axis=0)
    is_fw = (t.stim_cat == wasp.GROUPS[r["set"]][0][0]).values
    ctrl = t.stim_cat.isin(wasp.GROUPS[r["set"]][1]).values
    rows.append(dict(session=sid, evoked_true=resp.mean(), evoked_shifted=sh.mean(),
                     fw_minus_control_true=resp[is_fw].mean() - resp[ctrl].mean(),
                     fw_minus_control_shifted=sh[is_fw].mean() - sh[ctrl].mean()))
clock = pd.DataFrame(rows)
print(clock.round(2).to_string())
'''
open('nb.py','w').write(n)
EOF
tail -5 nb.py
```

```
rows.append(dict(session=sid, evoked_true=resp.mean(), evoked_shifted=sh.mean(),
                     fw_minus_control_true=resp[is_fw].mean() - resp[ctrl].mean(),
                     fw_minus_control_shifted=sh[is_fw].mean() - sh[ctrl].mean()))
clock = pd.DataFrame(rows)
print(clock.round(2).to_string())
```

**Agent calls Bash**

```bash
. $TMPDIR/dev/bin/activate && cat > $TMPDIR/devrun.py <<'EOF'
import sys, os, pickle, time
sys.path.insert(0, '.')
import wasp
C = os.environ.get('TMPDIR', '/tmp') + '/cache'
os.makedirs(C, exist_ok=True)
_la, _ss = wasp.load_all, wasp.session_summary
def la():
    p = C + '/res.pkl'
    if os.path.exists(p): return pickle.load(open(p, 'rb'))
    r = _la(); pickle.dump(r, open(p, 'wb')); return r
def ss(a):
    p = C + f'/ss_{a}.pkl'
    if os.path.exists(p): return pickle.load(open(p, 'rb'))
    r = _ss(a); pickle.dump(r, open(p, 'wb')); return r
wasp.load_all, wasp.session_summary = la, ss
src = open('nb.py').read()
start = sys.argv[1] if len(sys.argv) > 1 else None
g = {}
if start:
    # run everything, but only print output from the marker on
    a = src.index(start)
    import io, contextlib
    with contextlib.redirect_stdout(io.StringIO()):
        exec(compile(src[:a], 'nb', 'exec'), g)
    exec(compile(src[a:], 'nb', 'exec'), g)
else:
    exec(compile(src, 'nb', 'exec'), g)
EOF
time python $TMPDIR/devrun.py 2>&1 | tail -80
```

```
5        sub-EXP2-4-15       EXP2_4_15    1  Wasp 16    296    2464        39.26     4470.98         1.8          0              0.6      4489.3  stimulus set 1 i            MB,Medulla
6        sub-EXP2-4-16       EXP2_4_16    1  Wasp 17    474    2464        30.11     4463.54         1.8          0              0.6      4497.2  stimulus set 1 i          CB,MB,ped_VL
7        sub-EXP2-4-17       EXP2_4_17    1  Wasp 18    226    2464        44.68     4478.18         1.8          0              0.6      4496.5  stimulus set 1 i   CX,MB,Med_CB,ped_VL
8        sub-EXP2-4-18       EXP2_4_18    1  Wasp 19    708    2464      4488.56     4489.76         0.0       2462              0.6      4488.6  stimulus set 1 i      CX,MB,Med_CB,Ped
9        sub-EXP2-4-19       EXP2_4_19    1  Wasp 20    294    2464        32.26     4465.71         1.8          0              0.6      4499.2  stimulus set 1 i      CX,MB,Ped,med_CB
10       sub-EXP2-4-20       EXP2_4_20    1  Wasp 21    282    2464        31.42     4464.85         1.8          0              0.6      4495.5  stimulus set 1 i  MB,Ped,Ped_VL,med_CB
11        sub-EXP2-4-3        EXP2_4_3    1   Wasp 3    355    2450        14.52     4422.77         1.8          0              0.6      4528.4  stimulus set 1 i            AOTu,CB,MB
12        sub-EXP2-4-4        EXP2_4_4    1  Wasp 12    146    2464        29.05     4462.48         1.8          0              0.6      4533.4  stimulus set 1 i            AOTu,CB,MB
13        sub-EXP2-4-5        EXP2_4_5    1   Wasp 4    194    2464        28.67     4462.10         1.8          0              0.6      4564.0  stimulus set 1 i                 CB,MB
14        sub-EXP2-4-6        EXP2_4_6    1   Wasp 8    122    2464        37.90     4471.36         1.8          0              0.6      4486.4  stimulus set 1 i            AOTu,CB,MB
15        sub-EXP2-4-7        EXP2_4_7    1   Wasp 9    404    2960        37.80     5364.04         1.8          0              0.6      5413.6  stim
[... 73 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cat >> nb.py <<'EOF'

# %% tags=["finding-spikes-end-early"]
for key in ["sub-EXP3-0-Pfus-11", "sub-EXP3-0-Pfus-10", "sub-EXP3-0-Pfus-12"]:
    s = summ[key]
    late = int(np.sum(s["onsets"] > s["last_spike"]))
    print(key, "| last onset", round(float(s["onsets"].max()), 1), "s | last spike of any unit", round(s["last_spike"], 1),
          "s | trials after the last spike", late, "of", s["n_trials"])

# %% [markdown]
# ## data-s1-unit-link
#
# > The dandiset's units for stimulus sets 1 and 2 can be matched to the units of the paper's per-unit
# > selectivity table (preprint version, media-1 and media-2), and the front wasp SI computed from the dandiset
# > agrees with the table's.
#
# The criterion matches by recording date and unit number. The dates map to sessions through the preprint's
# Table S1 (media-5). The unit numbers do not: the files number their units 0..N-1 and the table's numbers run
# past N (below), so a unit is found by its published SI values. The match uses the SI columns other than front
# wasp (and the side views); the front wasp SI, which the claim compares, is left out of the matching. A unit is
# found when its match differs by less than 0.05 on every matching column (0.02 shown as a variant).

# %% tags=["claim:data-s1-unit-link"]
dates = wasp.experiment_dates()
link_rows = []
for set_no in (1, 2):
    T = wasp.table_units(set_no)
    for date, g in T.groupby("date"):
        sid = dates.get(date)
        r = RES.get(sid)
        n_file = r["n_units"] if r else None
        link_rows.append(dict(set=set_no, date=date, session=sid, table_units=len(g), max_table_unit=int(g.unit.max()),
                              units_in_file=n_file))
link = pd.DataFrame(link_rows)
print(link.to_string())
print("table units numbered beyond the file's unit count:", int((link.max_table_unit >= link.units_in_file.fillna(1e9)).sum()), "sessions")

UNITS = []
for sid, r in RES.items():
    tb = r["table"].copy()
    tb["session"], tb["set"] = sid, r["set"]
    fw = list(wasp.TABLE_COLS[r["set"]])[0]
    for rd in "abc":
        tb[f"fw_si_{rd}"] = r["si_all"][rd][fw].values[tb.dandi_index]
    tb["fw_table"] = tb[wasp.TABLE_COLS[r["set"]][fw]]
    tb["onsets_ok"] = len(np.unique(r["trials"].start_time)) > 10
    tb["row"] = np.arange(len(tb))
    UNITS.append(tb)
UNITS = pd.concat(UNITS, ignore_index=True)
for set_no in (1, 2):
    T = wasp.table_units(set_no)
    u = UNITS[UNITS.set == set_no]
    for thr in (0.05, 0.02):
        found = u[(u.match_dist < thr) & u.onsets_ok]
        print(f"set {set_no}, match threshold {thr}: table units {len(T)}, in a dandiset session {len(u)}, "
              f"session usable {int(u.onsets_ok.sum())}, found {len(found)} ({len(found) / len(T):.1%} of the table)")
        for rd in "abc":
            agree = np.abs(found[f"fw_si_{rd}"] - found.fw_table) < 0.05
            print(f"   reading S({rd}): front wasp SI within 0.05 of the table for {int(agree.sum())} of {len(found)} "
                  f"({agree.mean():.1%}); median |difference| {np.median(np.abs(found[f'fw_si_{rd}'] - found.fw_table)):.4f}")
both = UNITS[(UNITS.match_dist < 0.05) & UNITS.onsets_ok]
print("found units by set and table label:")
print(both.groupby(["set", "label"]).size().unstack(fill_value=0))
not_found = UNITS[(UNITS.match_dist >= 0.05) & UNITS.onsets_ok]
print("not found, by session:", not_found.groupby("session").size().to_dict())
print("not found, labels:", not_found.label.value_counts().to_dict())

# %%
fig, ax = plt.subplots(1, 2, figsize=(9, 4))
for i, set_no in enumerate((1, 2)):
    u = both[both.set == set_no]
    ax[i].scatter(u.fw_table, u.fw_si_a, s=6)
    ax[i].plot([-1, 1], [-1, 1], "k:", lw=0.8)
    ax[i].set(xlabel="front wasp SI, preprint table", ylabel="front wasp SI, dandiset (S(a))", title=f"set {set_no}, {len(u)} units")
plt.tight_layout()
print("range of plotted SI: table", round(both.fw_table.min(), 2), "to", round(both.fw_table.max(), 2),
      "| dandiset", round(both.fw_si_a.min(), 2), "to", round(both.fw_si_a.max(), 2))

# %% [markdown]
# The population used from here on (reading U(b)): the found units, in the usable sessions. Their SI is
# recomputed from the dandiset under reading S(a), the reading that agrees with the table (above); S(b) and
# S(c) are shown where a count depends on them. Neuropil is the table's `est_neuropil` (reading L(b)), set 1 only.

# %%
POP = both.reset_index(drop=True)
SI = {}
for rd in "abc":
    parts = []
    for sid, g in POP.groupby("session", sort=False):
        r = RES[sid]
        s = r["si_all"][rd].iloc[g.dandi_index.values].copy()
        s.index = g.index
        parts.append(s)
    SI[rd] = pd.concat(parts).loc[POP.index]
# common names across sets: front wasp, front silhouette, scramble
for rd in "abc":
    s = SI[rd]
    s["fw"] = np.where(POP.set == 1, s.get("face"), s.get("wasp"))
    s["fsil"] = s["sil"]
    s["scr"] = np.where(POP.set == 1, s.get("scramble"), s.get("random"))
set1 = POP.set == 1
print("population: set 1", int(set1.sum()), "units in", POP[set1].session.nunique(), "wasps; set 2", int((~set1).sum()),
      "units in", POP[~set1].session.nunique(), "wasps")
print("set 1 neuropils:", POP[set1].est_neuropil.value_counts().to_dict())

# %% [markdown]
# ## methods-unit-counts
#
# > The paper recorded 1616 visually responsive units from 31 wasps across four stimulus sets, 785 units from 17
# > wasps with set 1, 311 from 3 wasps with set 2, 265 from 7 wasps with set 3 and 255 from 4 wasps with set 4.
#
# Reading U(a) does not exist: the files mark no unit as visually responsive and hold every sorted cluster.
# Reading U(b) gives sets 1 and 2 only. The wasps are counted from the files.

# %% tags=["claim:methods-unit-counts"]
print("wasps (files) per set:", survey.groupby("set").size().to_dict(), "total", len(survey))
print("sorted units in the files per set:", survey.groupby("set").units.sum().to_dict(), "total", int(survey.units.sum()))
for set_no in (1, 2):
    T = wasp.table_units(set_no)
    in_ds = T[T.date.map(dates).isin(RES.keys())]
    print(f"set {set_no}: table units {len(T)} from {T.date.nunique()} recordings; of these in a dandiset session "
          f"{len(in_ds)} from {in_ds.date.nunique()}; recordings not in the dandiset:",
          sorted(set(T.date) - set(in_ds.date)))
t5 = wasp.preprint("media-5")
print("Table S1 (media-5) set 1 sessions not in the dandiset:",
      sorted(set(t5[t5["Stimulus set"] == 1].ExperimentID) - set(survey.session)))
print("visually responsive units of sets 3 and 4: not marked in the files; no table")
EOF
echo
```

```
Wed Dec  9 06:27:07 UTC 2026
```

**Agent calls Bash**

```bash
. $TMPDIR/dev/bin/activate && python - <<'EOF'
import pickle,os
res=pickle.load(open(os.environ['TMPDIR']+'/cache/res.pkl','rb'))
for sid in ['EXP2_4_7','EXP2_4_9','EXP2_4_10','EXP2_4_11']:
    t=res[sid]['trials']; fo=t[t.stim_cat=='face_only']; f=t[t.stim_cat=='face']
    fon=set(fo.face); ff=set(f.face)
    print(sid, len(fon), len(ff), len(fon&ff), sorted(fon-ff)[:8], fo.groupby('face').size().describe()[['min','max']].to_dict())
    print('   ', fo[['stim_name','face','body','image_detail','PNG_file']].drop_duplicates('stim_name').head(4).to_string())
EOF
```

```
EXP2_4_7 31 30 30 ['face_sil'] {'min': 16.0, 'max': 16.0}
            stim_name           face body   image_detail           PNG_file
2    face_2019_55   face_2019_55   NA   face_2019_55   face_2019_55.png
7        face_318       face_318   NA       face_318       face_318.png
13  face_2020_462  face_2020_462   NA  face_2020_462  face_2020_462.png
18   face_2019_75   face_2019_75   NA   face_2019_75   face_2019_75.png
EXP2_4_9 31 30 30 ['face_sil'] {'min': 16.0, 'max': 16.0}
                          stim_name                         face body                 image_detail                         PNG_file
6                      face_sil                     face_sil   NA                     face_sil                     face_sil.png
12  face_648_side_2020_460_edit  face_648_side_2020_460_edit   NA  face_648_side_2020_460_edit  face_648_side_2020_460_edit.png
16           face_646_side_edit           face_646_side_edit   NA           face_646_side_edit           face_646_side_edit.png
19           face_2020_463_edit           face_2020_463_edit   NA           face_2020_463_edit           face_2020_463_edit.png
EXP2_4_10 31 30 30 ['face_sil'] {'min': 16.0, 'max': 32.0}
                                stim_name                         face     body                 image_detail                               PNG_file
4         face_2020_463_646_side_edit  face_2020_463_646_side_edit       NA  face_2020_463_646_side_edit        face_2020_463_646_side_edit.png
21  sil_face_pattern_2020_448_body4_9                face_2020_448  body4_9                face_2020_448  sil_face_pattern_2020_448_body4_9.png
23                      face_645_side                face_645_side       NA                face_645_side                      face_645_side.png
24             face_2020_463_460_edit       face_2020_463_460_edit       NA       face_2020_463_460_edit             face_2020_463_460_edit.png
EXP2_4_11 31 30 30 ['face_sil'] {'min': 16.0, 'max': 32.0}
                                st
[... 4 more lines not kept]
```

**Agent**

The head-only faces appear in four set 1 recordings (wasps 2, 9, 13, 14), not one as the Methods say; the claim's criterion reads it as one recording, so I'll show both. Writing the next sections.

**Agent calls Bash**

```bash
cat >> nb.py <<'EOF'


# %% [markdown]
# Helpers for the claims below: per-trial rates of a population unit, and the wasp cells of set 1.

# %%
def unit_trials(i):
    """Trials of the session of population unit i, with its total rate, net rate and binned counts."""
    u = POP.loc[i]
    r = RES[u.session]
    t = r["trials"].copy()
    t["rate"] = r["rate"][u.row]
    base = r["base_rate"][u.row].mean()   # session mean of the 40 ms before onset (reading N(a))
    t["net"] = t["rate"] - base
    return t, r["binned"][u.row], base


def find_unit(date, unit):
    hit = POP[(POP.date == date) & (POP.unit == unit)]
    return hit.index[0] if len(hit) else None


LP = "CB"    # est_neuropil of the lateral protocerebrum (claims, reading L(b))
fw1 = SI["a"]["fw"]
WC1 = POP[set1 & (fw1 > 0.33) & (POP.est_neuropil == LP)].index
print("set 1 wasp cells (front wasp SI > 0.33, est_neuropil CB):", len(WC1), "| per wasp:", POP.loc[WC1].date.value_counts().to_dict())
print("  of them labelled Wasp_cell in the table:", int((POP.loc[WC1].label == "Wasp_cell").sum()),
      "| table Wasp_cell units in the population:", int(((POP.label == "Wasp_cell") & set1).sum()))

# %% [markdown]
# ## fig1-example-units
#
# > Three example units from three animals (unit 186 of wasp 4, unit 270 of wasp 2, unit 365 of wasp 3) fire
# > selectively to front-facing wasp images, with significant differences in mean firing rate between stimulus
# > categories.
#
# Per unit, one-way ANOVA of the total response rate averaged over the repeated presentations of each image
# (Methods, "Within neuron stimulus category response differences"), then Tukey HSD; categories (a) the six of
# Figure 1, (b) all nine.

# %% tags=["claim:fig1-example-units"]
from statsmodels.stats.multicomp import pairwise_tukeyhsd
SIX = ["face", "other", "car", "shape", "arthropod", "waspside"]
NINE = SIX + ["sil", "scramble", "waspside_sil"]
for wasp_no, date, unit in [(4, "05May2022", 186), (2, "18July2022", 270), (3, "14Mar2022", 365)]:
    i = find_unit(date, unit)
    if i is None:
        print(f"wasp {wasp_no} unit {unit}: not found in the dandiset")
        continue
    t, _, _ = unit_trials(i)
    img = t[t.stim_cat.isin(NINE)].groupby(["stim_cat", "stim_name"]).rate.mean().reset_index()
    print(f"wasp {wasp_no} ({date}) unit {unit} = dandiset unit {POP.loc[i].dandi_index} of {POP.loc[i].session}; "
          f"front wasp SI {fw1[i]:.3f} (table {POP.loc[i].fw_table:.3f})")
    for name, cats in [("(a) six", SIX), ("(b) nine", NINE)]:
        d = img[img.stim_cat.isin(cats)]
        F, p = stats.f_oneway(*[g.rate.values for _, g in d.groupby("stim_cat")])
        means = d.groupby("stim_cat").rate.mean().sort_values(ascending=False)
        tk = pairwise_tukeyhsd(d.rate, d.stim_cat)
        tkd = pd.DataFrame(tk._results_table.data[1:], columns=tk._results_table.data[0])
        fw_pairs = tkd[(tkd.group1 == "face") | (tkd.group2 == "face")]
        print(f"   {name}: F = {F:.2f}, p = {p:.2e}; highest mean {means.index[0]} ({means.iloc[0]:.2f} Hz), next "
              f"{means.index[1]} ({means.iloc[1]:.2f}); Tukey pairs with front wasp significant: "
              f"{int(fw_pairs.reject.sum())} of {len(fw_pairs)}")
    print("   category means (Hz):", img.groupby("stim_cat").rate.mean().round(2).to_dict())

# %% [markdown]
# ## fig2a-positive-si, fig2a-selective-units, figs3b-little-overlap (blocked)
#
# These counts are over all 1616 units of the four sets; sets 3 and 4 have no unit selection. The counts over
# the set 1 and 2 population are shown for the record.

# %%
for rd in "abc":
    s = SI[rd]
    sel = s.fw > 0.33
    five = ["other", "car", "shape", "arthropod", "waspside"]
    overlap = (s.loc[sel & set1, five] > 0.33).any(axis=1).sum()
    print(f"S({rd}): units {len(s)} | front wasp SI > 0: {int((s.fw > 0).sum())} | > 0.33: {int(sel.sum())} "
          f"(set 1 {int((sel & set1).sum())}, set 2 {int((sel & ~set1).sum())}) | >= 0.33: {int((s.fw >= 0.33).sum())} | "
          f"set 1 selective units also > 0.33 for one of the five: {int(overlap)}")

# %% [markdown]
# ## fig2a-other-categories-near-zero
#
# > SI distributions for the five other image categories are centred near 0 with few selective units, while the
# > front wasp distribution is shifted right with a median SI above 0.
#
# Set 1 units (set 2 lacks natural objects and arthropods).

# %% tags=["claim:fig2a-other-categories-near-zero"]
for rd in "abc":
    s = SI[rd][set1]
    tab = pd.DataFrame({c: [s[c].median(), int((s[c] > 0.33).sum())] for c in ["face", "other", "car", "shape", "arthropod", "waspside"]},
                       index=["median SI", "units > 0.33"]).T
    print(f"S({rd}), {len(s)} set 1 units:")
    print(tab.round(3).to_string())
fig, ax = plt.subplots(figsize=(6, 3))
for c in ["face", "other", "car", "shape", "arthropod", "waspside"]:
    ax.hist(SI["a"][set1][c].dropna(), bins=np.linspace(-1, 1, 41), histtype="step", label=wasp.SET1[c])
ax.legend(fontsize=7); ax.set_xlabel("SI, S(a)")
print("SI range, set 1:", round(float(SI["a"][set1][["face", "other", "car", "shape", "arthropod", "waspside"]].min().min()), 2),
      "to", round(float(SI["a"][set1][["face", "other", "car", "shape", "arthropod", "waspside"]].max().max()), 2))

# %% [markdown]
# ## fig2b-body-context-unit
#
# > Wasp cell 270 of wasp 2 responds much more weakly to the 30 faces shown without a body than with one.
#
# Head-only trials are those of category `face_only` with no body (`body` NA), less the head silhouette.

# %% tags=["claim:fig2b-body-context-unit"]
def head_only(t):
    return (t.stim_cat == "face_only") & (t.body == "NA") & (t.face != "face_sil")


i270 = find_unit("18July2022", 270)
t, _, _ = unit_trials(i270)
with_body = t[t.stim_cat == "face"].groupby("face").rate.mean()
without = t[head_only(t)].groupby("face").rate.mean()
pair = pd.concat([with_body.rename("with"), without.rename("without")], axis=1).dropna()
res_t = stats.ttest_rel(pair["with"], pair["without"])
print(f"unit 270 of wasp 2 = dandiset unit {POP.loc[i270].dandi_index}; faces paired {len(pair)}; head-only trials per face "
      f"{t[head_only(t)].groupby('face').size().unique()}")
print(f"mean with body {pair['with'].mean():.2f} Hz, without {pair['without'].mean():.2f} Hz; paired t = {res_t.statistic:.2f}, "
      f"df = {len(pair) - 1}, p = {res_t.pvalue:.2e}")
print("recordings with head-only trials:", [sid for sid, r in RES.items() if head_only(r["trials"]).any()])

# %% [markdown]
# ## figs4-body-context-population
#
# > Across units with front wasp SI above 0.2, body context strongly raises responses to faces, with effects of
# > body context, face and their interaction.
#
# Units with front wasp SI > 0.2 among those shown the head-only faces. The Methods say these were shown "for one
# wasp cell"; the files hold them in four recordings, so both are shown: (i) the recording of unit 270
# (EXP2_4_10), as the claims read it, and (ii) all four. Two-way ANOVA (R's sequential sums of squares),
# z-scored rate ~ body context * face, with (a) one value per unit, face and context (the mean total rate) and
# (b) one per trial; z-scoring by reading Z: (a) over each unit's trials of the stimuli analysed, (b) over each
# unit's per-stimulus means.

# %% tags=["claim:figs4-body-context-population"]
import statsmodels.formula.api as smf
from statsmodels.stats.anova import anova_lm


def body_context_frame(units, per):
    rows = []
    for i in units:
        t, _, _ = unit_trials(i)
        d = t[(t.stim_cat == "face") | head_only(t)].copy()
        d["context"] = np.where(d.stim_cat == "face", "body", "head")
        d = d[d.face.isin(without.index)]
        rows.append(d.assign(unit=i)[["unit", "face", "context", "rate", "stim_name"]])
    d = pd.concat(rows)
    if per == "a":
        return d.groupby(["unit", "face", "context"]).rate.mean().reset_index()
    return d


ho_sessions = [sid for sid, r in RES.items() if head_only(r["trials"]).any()]
for label, sess in [("(i) EXP2_4_10", ["EXP2_4_10"]), ("(ii) four recordings", ho_sessions)]:
    units = POP[POP.session.isin(sess) & (fw1 > 0.2)].index
    for per in "ab":
        d = body_context_frame(units, per)
        for z in "ab":
            if z == "a":
                d["z"] = d.groupby("unit").rate.transform(lambda x: (x - x.mean()) / x.std())
            else:
                m = d.groupby(["unit", "face", "context"]).rate.transform("mean")
                d["z"] = (m - d.groupby("unit").rate.transform("mean")) / d.groupby(["unit", "face", "context"]).rate.transform("mean").groupby(d.unit).transform("std")
            a = anova_lm(smf.ols("z ~ C(context) * C(face)", data=d).fit())
            hi = d.groupby("context").z.mean()
            print(f"{label}, units {len(units)}, obs {per}, z {z}: n = {len(d)}, residual df {int(a.df.iloc[-1])}; "
                  f"F context {a.F.iloc[0]:.2f} (p {a['PR(>F)'].iloc[0]:.1e}), face {a.F.iloc[1]:.2f} (p {a['PR(>F)'].iloc[1]:.1e}), "
                  f"interaction {a.F.iloc[2]:.2f} (p {a['PR(>F)'].iloc[2]:.1e}); mean z body {hi['body']:.2f}, head {hi['head']:.2f}")
EOF
time python $TMPDIR/devrun.py "# %% tags=[\"finding-spikes-end-early\"]" 2>&1 | tail -80
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/devrun.py", line 3, in <module>
    import wasp
  File "entries/jernigan-2026/wasp.py", line 22, in <module>
    import h5py
ModuleNotFoundError: No module named 'h5py'

real	0m0.034s
user	0m0.027s
sys	0m0.010s
```

**Agent calls Bash**

```bash
. $TMPDIR/dev/bin/activate && time python $TMPDIR/devrun.py "# %% tags=[\"finding-spikes-end-early\"]" 2>&1 | tail -80
```

```
reading S(a): front wasp SI within 0.05 of the table for 720 of 720 (100.0%); median |difference| 0.0000
   reading S(b): front wasp SI within 0.05 of the table for 626 of 720 (86.9%); median |difference| 0.0168
   reading S(c): front wasp SI within 0.05 of the table for 466 of 720 (64.7%); median |difference| 0.0325
set 2, match threshold 0.05: table units 311, in a dandiset session 311, session usable 311, found 278 (89.4% of the table)
   reading S(a): front wasp SI within 0.05 of the table for 277 of 278 (99.6%); median |difference| 0.0022
   reading S(b): front wasp SI within 0.05 of the table for 142 of 278 (51.1%); median |difference| 0.0479
   reading S(c): front wasp SI within 0.05 of the table for 61 of 278 (21.9%); median |difference| 0.1384
set 2, match threshold 0.02: table units 311, in a dandiset session 311, session usable 311, found 254 (81.7% of the table)
   reading S(a): front wasp SI within 0.05 of the table for 253 of 254 (99.6%); median |difference| 0.0020
   reading S(b): front wasp SI within 0.05 of the table for 131 of 254 (51.6%); median |difference| 0.0469
   reading S(c): front wasp SI within 0.05 of the table for 56 of 254 (22.0%); median |difference| 0.1370
found units by set and table label:
label  Wasp_cell  Wasp_shape_n_color_cell  Wasp_shape_only_cell  non-wasp-selective
set                                                                                
1             30                       12                    93                 618
2             25                        8                   136                 109
not found, by session: {'EXP2_3_3': 8, 'EXP2_3_4': 19, 'EXP2_3_5': 6, 'EXP2_4_1': 1, 'EXP2_4_10': 3, 'EXP2_4_14': 1, 'EXP2_4_16': 1, 'EXP2_4_17': 1, 'EXP2_4_3': 6, 'EXP2_4_4': 1, 'EXP2_4_5': 2, 'EXP2_4_6': 1, 'EXP2_4_7': 4, 'EXP2_4_9': 1}
not found, labels: {'Wasp_shape_only_cell': 24, 'non-wasp-selective': 20, 'Wasp_cell': 6, 'Wasp_shape_n_color_cell': 5}
range of plotted SI: table -0.24 to 0.91 | dandiset -0.24 to 0
[... 65 more lines not kept]
```

**Agent calls Bash**

```bash
. $TMPDIR/dev/bin/activate && cat >> $TMPDIR/probe.py <<'EOF'
EOF
python - <<'EOF'
import pickle,os,sys
sys.path.insert(0,'.')
import numpy as np, wasp
res=pickle.load(open(os.environ['TMPDIR']+'/cache/res.pkl','rb'))
for sid in ['EXP2_4_3','EXP2_4_10','EXP2_3_4']:
    tb=res[sid]['table']; S=res[sid]['si_all']['a']
    bad=tb[tb.match_dist>=0.05]
    fwk=list(wasp.TABLE_COLS[res[sid]['set']])[0]
    print(sid, 'n units', res[sid]['n_units'])
    print(bad[['unit','label','dandi_index','match_dist',wasp.TABLE_COLS[res[sid]['set']][fwk]]].assign(fw_d=S[fwk].values[bad.dandi_index]).round(3).to_string())
    # nearest on front wasp only
    T=bad[wasp.TABLE_COLS[res[sid]['set']][fwk]].values
    D=S[fwk].values
    print('nearest by fw only:', [ (round(x,3), int(np.nanargmin(np.abs(D-x))), round(float(np.nanmin(np.abs(D-x))),4)) for x in T])
EOF
```

```
EXP2_4_3 n units 355
    unit               label  dandi_index  match_dist  front_wasp_index   fw_d
6    281           Wasp_cell          254       0.063             0.606  0.607
31   392  non-wasp-selective           61       0.076             0.047  0.004
32   393  non-wasp-selective          116       0.196            -0.289 -0.405
33   394           Wasp_cell          307       0.143             0.532  0.545
34   403           Wasp_cell          260       0.291             0.446  0.293
35   412           Wasp_cell          304       0.073             0.685  0.694
nearest by fw only: [(np.float64(0.606), 254, 0.0012), (np.float64(0.047), 78, 0.0004), (np.float64(-0.289), 345, 0.0035), (np.float64(0.532), 271, 0.0038), (np.float64(0.446), 281, 0.0035), (np.float64(0.685), 266, 0.0051)]
EXP2_4_10 n units 242
    unit               label  dandi_index  match_dist  front_wasp_index   fw_d
33   274  non-wasp-selective          239       0.102             0.053 -0.046
35   283  non-wasp-selective          150       0.062             0.137 -0.164
36   286  non-wasp-selective           83       0.068             0.077  0.120
nearest by fw only: [(np.float64(0.053), 13, 0.004), (np.float64(0.137), 209, 0.0044), (np.float64(0.077), 201, 0.0004)]
EXP2_3_4 n units 306
     unit                    label  dandi_index  match_dist  wasp_pic_index   fw_d
54    141     Wasp_shape_only_cell          126       0.107           0.113  0.181
57    155     Wasp_shape_only_cell          136       0.053           0.178  0.178
70    205       non-wasp-selective          175       0.140          -0.057 -0.057
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
cat >> nb.py <<'EOF'

# %% [markdown]
# ## fig2g-localization-set1
#
# > Of the 47 front wasp selective units recorded with stimulus set 1, 35 (75%) are in the lateral protocerebrum
# > near the optic glomeruli and 11 in the mushroom bodies.
#
# Set 1 units with front wasp SI > 0.33, by the table's `est_neuropil` (reading L(b); "CB" as the lateral
# protocerebrum, and CB with Med_CB as a variant).

# %% tags=["claim:fig2g-localization-set1"]
for rd in "abc":
    s = SI[rd]
    sel = POP[set1 & (s.fw > 0.33)]
    vc = sel.est_neuropil.value_counts()
    print(f"S({rd}): set 1 front wasp selective {len(sel)}; CB {int(vc.get('CB', 0))}, CB or Med_CB "
          f"{int(vc.get('CB', 0) + vc.get('Med_CB', 0))}, MB {int(vc.get('MB', 0))}; all: {vc.to_dict()}")
tab1 = wasp.table_units(1)
print("for reference, the preprint table itself (794 units, its own SI): front wasp SI > 0.33",
      int((tab1.front_wasp_index > 0.33).sum()), "| by neuropil", tab1[tab1.front_wasp_index > 0.33].est_neuropil.value_counts().to_dict())
lost = tab1[(tab1.front_wasp_index > 0.33) & ~tab1.CellID.isin(POP.CellID)]
print("table units with front wasp SI > 0.33 not in the population:", lost[["CellID", "est_neuropil", "label"]].to_dict("records"))

# %% [markdown]
# ## wasp-cell-count (blocked)
#
# Wasp cells of sets 3 and 4 cannot be identified. Set 1 and set 2 counts for the record; the set 2 units cannot
# be localized from the dandiset (no unit position), so all set 2 front wasp selective units are counted, with the
# table's `Wasp_cell` label as a variant.

# %%
for rd in "abc":
    s = SI[rd]
    print(f"S({rd}): set 1 wasp cells {int((set1 & (s.fw > 0.33) & (POP.est_neuropil == LP)).sum())}; set 2 front wasp (photo) "
          f"SI > 0.33 {int((~set1 & (s.fw > 0.33)).sum())}, of them labelled Wasp_cell {int((~set1 & (s.fw > 0.33) & (POP.label == 'Wasp_cell')).sum())}")
print("table labels Wasp_cell found in the population: set 1", int((set1 & (POP.label == "Wasp_cell")).sum()),
      "set 2", int((~set1 & (POP.label == "Wasp_cell")).sum()))

# %% [markdown]
# ## figs5-tip-of-shank
#
# > Wasp cells are more numerous toward the tip of the recording shank, consistent with the lateral
# > protocerebrum localization (stimulus sets 1 and 2).
#
# The dandiset gives no unit position; the depth is the preprint table's (`depth`, `depth_bin`), with 0 read as
# the tip. Front wasp selective units (SI > 0.33, S(a)) per bin, (a) the table's bins, (b) four equal bins over
# 0 to 800 um.

# %% tags=["claim:figs5-tip-of-shank"]
s = SI["a"]
for set_no in (1, 2):
    m = (POP.set == set_no)
    sel = m & (s.fw > 0.33)
    a = pd.crosstab(POP[m].depth_bin, sel[m]).rename(columns={True: "selective", False: "other"})
    eq = pd.cut(POP[m].depth, bins=[-1, 200, 400, 600, 800])
    b = pd.crosstab(eq, sel[m]).rename(columns={True: "selective", False: "other"})
    print(f"set {set_no}: depth range {POP[m].depth.min()} to {POP[m].depth.max()} um")
    print("  (a) table bins:", a.to_dict("index"))
    print("  (b) four equal bins:", {str(k): v for k, v in b.to_dict("index").items()})
print("depth_bin edges in the table:", POP.groupby("depth_bin").depth.agg(["min", "max"]).to_dict("index"))

# %% [markdown]
# ## fig3c counts (blocked)
#
# The counts of fig3c-silhouette-coselective, fig3c-side-silhouette-few, fig3c-front-only,
# fig3c-scramble-coselective and fig3c-silhouette-and-scramble are over the 77 wasp cells of all four sets. For the
# record, the same counts over the set 1 wasp cells and over the set 2 units with front wasp SI > 0.33.

# %%
def coselect(s, idx):
    s = s.loc[idx]
    ctl = [c for c in ["car", "other", "shape", "arthropod", "waspside", "waspside_sil", "pattern", "body"] if c in s]
    no_fsil = s.fsil <= 0.33
    other_sel = (s[ctl].fillna(-9) > 0.33).any(axis=1) | (s.scr > 0.33)
    return dict(n=len(s), front_sil=int((s.fsil > 0.33).sum()),
                side_sil=int((s.get("waspside_sil", pd.Series(np.nan, index=s.index)) > 0.33).sum()),
                no_front_sil=int(no_fsil.sum()), of_which_no_other=int((no_fsil & ~other_sel).sum()),
                scramble=int((s.scr > 0.33).sum()), sil_and_scramble=int(((s.fsil > 0.33) & (s.scr > 0.33)).sum()))


WC2 = POP[~set1 & (SI["a"].fw > 0.33)].index
for rd in "abc":
    print(f"S({rd}) set 1 wasp cells:", coselect(SI[rd], WC1), "| set 2 front wasp selective:", coselect(SI[rd], WC2))

# %% [markdown]
# ## fig3d-silhouette-si-correlation
#
# > Front wasp and front silhouette SI are strongly correlated across units, and especially among wasp cells.
#
# Pearson correlation (1) over units, (a) set 1 lateral protocerebrum units, (b) all units of sets 1 and 2;
# (2) over the set 1 wasp cells, and the set 2 front wasp selective units as a variant. Sets 3 and 4 are missing.

# %% tags=["claim:fig3d-silhouette-si-correlation"]
def pearson(x, y):
    ok = np.isfinite(x) & np.isfinite(y)
    r, p = stats.pearsonr(x[ok], y[ok])
    return f"r = {r:.3f}, p = {p:.1e}, n = {int(ok.sum())}"


for rd in "abc":
    s = SI[rd]
    print(f"S({rd}): (a) set 1 LP units {pearson(s.fw[set1 & (POP.est_neuropil == LP)], s.fsil[set1 & (POP.est_neuropil == LP)])}; "
          f"(b) all units {pearson(s.fw, s.fsil)}; wasp cells set 1 {pearson(s.fw[WC1], s.fsil[WC1])}; "
          f"set 1 wasp cells and set 2 selective {pearson(s.fw[WC1.union(WC2)], s.fsil[WC1.union(WC2)])}")

# %% [markdown]
# ## fig3e-scramble-si-correlation
#
# > Across all visually responsive units scramble SI correlates with front wasp SI, but among wasp cells there is no
# > correlation between the two.

# %% tags=["claim:fig3e-scramble-si-correlation"]
for rd in "abc":
    s = SI[rd]
    print(f"S({rd}): (a) set 1 LP units {pearson(s.fw[set1 & (POP.est_neuropil == LP)], s.scr[set1 & (POP.est_neuropil == LP)])}; "
          f"(b) all units {pearson(s.fw, s.scr)}; set 1 wasp cells {pearson(s.fw[WC1], s.scr[WC1])}; "
          f"set 1 wasp cells and set 2 selective {pearson(s.fw[WC1.union(WC2)], s.scr[WC1.union(WC2)])}")
fig, ax = plt.subplots(1, 2, figsize=(9, 4))
for k, (col, name) in enumerate([("fsil", "front silhouette"), ("scr", "scramble")]):
    ax[k].scatter(SI["a"].fw, SI["a"][col], s=4, c="k")
    ax[k].scatter(SI["a"].fw[WC1], SI["a"][col][WC1], s=8, c="r")
    ax[k].set(xlabel="front wasp SI", ylabel=f"{name} SI")
print("plotted ranges: front wasp", round(SI["a"].fw.min(), 2), "to", round(SI["a"].fw.max(), 2), "| silhouette",
      round(SI["a"].fsil.min(), 2), "to", round(SI["a"].fsil.max(), 2), "| scramble", round(SI["a"].scr.min(), 2), "to", round(SI["a"].scr.max(), 2))

# %% [markdown]
# ## scramble-coselective-also-silhouette
#
# > All units co-selective for front wasps and scrambles are also strongly selective to front-facing silhouettes.

# %% tags=["claim:scramble-coselective-also-silhouette"]
for rd in "abc":
    s = SI[rd]
    for name, idx in [("set 1 wasp cells", WC1), ("set 2 front wasp selective", WC2)]:
        sc = s.loc[idx]
        co = sc[sc.scr > 0.33]
        print(f"S({rd}) {name}: scramble co-selective {len(co)}; of them front silhouette SI <= 0.33: {int((co.fsil <= 0.33).sum())}"
              f" (their silhouette SI: {co.fsil[co.fsil <= 0.33].round(3).tolist()})")
EOF
. $TMPDIR/dev/bin/activate && python $TMPDIR/devrun.py "# %% [markdown]
# ## fig2g-localization-set1" 2>&1 | tail -50
```

```
S(a): set 1 front wasp selective 42; CB 30, CB or Med_CB 31, MB 11; all: {'CB': 30, 'MB': 11, 'Med_CB': 1}
S(b): set 1 front wasp selective 29; CB 24, CB or Med_CB 24, MB 5; all: {'CB': 24, 'MB': 5}
S(c): set 1 front wasp selective 20; CB 16, CB or Med_CB 16, MB 4; all: {'CB': 16, 'MB': 4}
for reference, the preprint table itself (794 units, its own SI): front wasp SI > 0.33 47 | by neuropil {'CB': 35, 'MB': 11, 'Med_CB': 1}
table units with front wasp SI > 0.33 not in the population: [{'CellID': '05May2022_237', 'est_neuropil': 'CB', 'label': 'Wasp_cell'}, {'CellID': '14Mar2022_281', 'est_neuropil': 'CB', 'label': 'Wasp_cell'}, {'CellID': '14Mar2022_394', 'est_neuropil': 'CB', 'label': 'Wasp_cell'}, {'CellID': '14Mar2022_403', 'est_neuropil': 'CB', 'label': 'Wasp_cell'}, {'CellID': '14Mar2022_412', 'est_neuropil': 'CB', 'label': 'Wasp_cell'}]
S(a): set 1 wasp cells 30; set 2 front wasp (photo) SI > 0.33 35, of them labelled Wasp_cell 23
S(b): set 1 wasp cells 24; set 2 front wasp (photo) SI > 0.33 11, of them labelled Wasp_cell 9
S(c): set 1 wasp cells 16; set 2 front wasp (photo) SI > 0.33 1, of them labelled Wasp_cell 0
table labels Wasp_cell found in the population: set 1 30 set 2 25
set 1: depth range 0.0 to 930.0 um
  (a) table bins: {'bin1': {'other': 158, 'selective': 2}, 'bin2': {'other': 176, 'selective': 9}, 'bin3': {'other': 159, 'selective': 1}, 'bin4': {'other': 183, 'selective': 22}, 'bin5': {'other': 35, 'selective': 8}}
  (b) four equal bins: {'(-1, 200]': {'other': 165, 'selective': 3}, '(200, 400]': {'other': 178, 'selective': 8}, '(400, 600]': {'other': 159, 'selective': 1}, '(600, 800]': {'other': 183, 'selective': 27}}
set 2: depth range 0.0 to 800.0 um
  (a) table bins: {'bin1': {'other': 62, 'selective': 2}, 'bin2': {'other': 74, 'selective': 7}, 'bin3': {'other': 61, 'selective': 21}, 'bin4': {'other': 46, 'selective': 5}}
  (b) four equal bins: {'(-1, 200]': {'other': 67, 'selective': 6}, '(200, 400]': {'other': 74, 'selective': 3}, '(400, 
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; python - <<'EOF'
n=open('nb.py').read()
n=n.replace('''lost = tab1[(tab1.front_wasp_index > 0.33) & ~tab1.CellID.isin(POP.CellID)]''','''lost = tab1[(tab1.front_wasp_index > 0.33) & ~tab1.CellID.isin(POP.CellID)]
loose = UNITS[(UNITS.match_dist < 0.1) & UNITS.onsets_ok & (UNITS.set == 1)]
vc = loose[loose.fw_si_a > 0.33].est_neuropil.value_counts()
print(f"variant, units found at a match threshold of 0.1 ({len(loose)} set 1 units): front wasp SI > 0.33 "
      f"{int((loose.fw_si_a > 0.33).sum())}; CB {int(vc.get('CB', 0))}, MB {int(vc.get('MB', 0))}")
print("match distance of the table's set 1 units with front wasp SI > 0.33 not found at 0.05:",
      UNITS[UNITS.CellID.isin(lost.CellID)][["CellID", "match_dist", "fw_table", "fw_si_a"]].round(3).to_dict("records"))''')
open('nb.py','w').write(n)
EOF
cat >> nb.py <<'EOF'

# %% [markdown]
# ## fig4a-strongest-trial-colored
#
# > Among 35 set 1 wasp cells, which tend to fire more on average to front silhouettes, 30 (85.7%) have their
# > strongest single-trial response to a colored wasp image and not a silhouette.
#
# Per set 1 wasp cell, the largest single-trial rate over its front wasp trials against that over its front
# silhouette trials, (a) total window, (b) peak window, readings P(b) 0 to 600 ms and P(c) 200 ms around the peak.

# %% tags=["claim:fig4a-strongest-trial-colored"]
rows = []
for i in WC1:
    t, b, _ = unit_trials(i)
    fwm, silm = (t.stim_cat == "face").values, (t.stim_cat == "sil").values
    row = dict(cell=POP.loc[i].CellID, mean_face=t.rate[fwm].mean(), mean_sil=t.rate[silm].mean(),
               a=t.rate[fwm].max() > t.rate[silm].max())
    for p in "bc":
        w = wasp.peak_window(b, fwm, p)
        pr = wasp.window_rate(b, w)
        row[f"P{p}"] = pr[fwm].max() > pr[silm].max()
    rows.append(row)
f4a = pd.DataFrame(rows)
print(f"set 1 wasp cells {len(f4a)}; strongest trial a front wasp image: (a) total window {int(f4a.a.sum())} "
      f"({f4a.a.mean():.1%}), peak P(b) {int(f4a.Pb.sum())} ({f4a.Pb.mean():.1%}), peak P(c) {int(f4a.Pc.sum())} ({f4a.Pc.mean():.1%})")
print(f"mean silhouette rate above mean front wasp rate in {int((f4a.mean_sil > f4a.mean_face).sum())} of {len(f4a)} cells")

# %% [markdown]
# ## fig4a-variance-wasp-higher
#
# > Wasp cells vary more in firing to front wasp images than to silhouettes and scrambles; example unit 330 of
# > wasp 3 has its highest response to a front wasp and significantly higher variance to front wasps than to the
# > other two categories.
#
# Per-trial total rate; Bartlett test over front wasp, silhouette and scramble trials, then over front wasp and
# silhouette (Methods, "Potential for wasp cell information content encoding", paragraph 2).

# %% tags=["claim:fig4a-variance-wasp-higher"]
rows = []
for i in WC1:
    t, _, _ = unit_trials(i)
    g = {c: t.rate[t.stim_cat == c].values for c in ("face", "sil", "scramble")}
    p3 = stats.bartlett(g["face"], g["sil"], g["scramble"]).pvalue
    p2 = stats.bartlett(g["face"], g["sil"]).pvalue
    v = {c: g[c].var(ddof=1) for c in g}
    top = t.loc[t.stim_cat.isin(["face", "sil", "scramble"]), ["rate", "stim_cat"]].sort_values("rate").iloc[-1].stim_cat
    rows.append(dict(cell=POP.loc[i].CellID, p3=p3, p2=p2, var_face=v["face"], var_sil=v["sil"], var_scr=v["scramble"],
                     face_highest_var=v["face"] > max(v["sil"], v["scramble"]), top_trial=top))
f4v = pd.DataFrame(rows)
print(f4v[f4v.cell == "14Mar2022_330"].round(4).to_string())
ok = (f4v.p3 < 0.05) & f4v.face_highest_var
print(f"set 1 wasp cells with three-category Bartlett p < 0.05 and the front wasp variance highest: {int(ok.sum())} of {len(f4v)}; "
      f"also two-category p < 0.05: {int((ok & (f4v.p2 < 0.05)).sum())}")

# %% [markdown]
# ## fig4b-cv-wasp-vs-silhouette
#
# > As a population, set 1 wasp cells have a significantly greater coefficient of variation of normalized firing
# > to front wasp images than to their silhouettes.
#
# Per cell, the CV (sd over mean) of the net rate (reading N(a), total window) across front wasp and across
# silhouette, (a) per stimulus (each front wasp image once; each silhouette averaged over its presentations),
# (b) per trial; paired t-test of silhouette CV minus front wasp CV. N(b), the rate without subtraction, as a
# variant. Per-cell F-tests (R's var.test) of the same values with Benjamini-Hochberg correction.


# %% tags=["claim:fig4b-cv-wasp-vs-silhouette"]
def var_test(x, y):
    """R's var.test (two-sided): F = var(x) / var(y)."""
    F = np.var(x, ddof=1) / np.var(y, ddof=1)
    p = 2 * min(stats.f.cdf(F, len(x) - 1, len(y) - 1), stats.f.sf(F, len(x) - 1, len(y) - 1))
    return F, p


for n_reading, col in [("N(a) net rate", "net"), ("N(b) rate", "rate")]:
    for unit_of in ("a", "b"):
        cvf, cvs, ps = [], [], []
        for i in WC1:
            t, _, _ = unit_trials(i)
            if unit_of == "a":
                f = t[t.stim_cat == "face"].groupby("stim_name")[col].mean().values
                s_ = t[t.stim_cat == "sil"].groupby("stim_name")[col].mean().values
            else:
                f, s_ = t[t.stim_cat == "face"][col].values, t[t.stim_cat == "sil"][col].values
            cvf.append(np.std(f, ddof=1) / np.mean(f))
            cvs.append(np.std(s_, ddof=1) / np.mean(s_))
            ps.append(var_test(f, s_)[1])
        cvf, cvs = np.array(cvf), np.array(cvs)
        tt = stats.ttest_rel(cvs, cvf)
        print(f"{n_reading}, unit of variation ({unit_of}): mean CV front wasp {cvf.mean():.3f}, silhouette {cvs.mean():.3f}; "
              f"front wasp higher in {int((cvf > cvs).sum())} of {len(cvf)}; paired t (silhouette - front wasp) = {tt.statistic:.3f}, "
              f"df = {len(cvf) - 1}, p = {tt.pvalue:.2e}; per-cell F-tests BH < 0.05: {int((wasp.bh(ps) < 0.05).sum())}; "
              f"negative mean net rates: {int(((np.array(cvf) < 0) | (np.array(cvs) < 0)).sum())}")

# %% [markdown]
# ## figs3a-silhouette-selective-broad
#
# > 24% of all visual units recorded are strongly selective to front silhouettes, broadly across all measured
# > visual neuropils including early ones, while few are selective to side-view silhouettes or geometric shapes.
#
# Denominator (a) set 1 units; (b), all sets, cannot be formed (sets 3 and 4); sets 1 and 2 are shown.

# %% tags=["claim:figs3a-silhouette-selective-broad"]
for rd in "abc":
    s = SI[rd]
    fs = s.fsil > 0.33
    print(f"S({rd}): front silhouette SI > 0.33: set 1 {int((fs & set1).sum())} of {int(set1.sum())} ({(fs & set1).sum() / set1.sum():.1%}); "
          f"sets 1 and 2 {int(fs.sum())} of {len(s)} ({fs.mean():.1%}); set 1 side silhouette {(s.waspside_sil[set1] > 0.33).mean():.1%}, "
          f"shape {(s['shape'][set1] > 0.33).mean():.1%}")
    by = POP[set1].assign(fs=fs[set1]).groupby("est_neuropil").fs.agg(["size", "sum"])
    print("   by neuropil (units, front silhouette selective):", by.to_dict("index"))

# %% [markdown]
# ## figs6b-scramble-lateral
#
# > Scramble selectivity is found in the lateral protocerebrum in a proportion similar to front wasp selectivity,
# > while geometric shapes of single wasp colors drive no such pattern.

# %% tags=["claim:figs6b-scramble-lateral"]
for rd in "abc":
    s = SI[rd][set1]
    p1 = POP[set1]
    lp = p1.est_neuropil == LP
    scr, fw_, shp = s.scr > 0.33, s.fw > 0.33, s["shape"] > 0.33
    share_a = (scr & lp).sum() / max(scr.sum(), 1)
    fw_share = (fw_ & lp).sum() / max(fw_.sum(), 1)
    lp_scr, lp_fw = (scr & lp).sum() / lp.sum(), (fw_ & lp).sum() / lp.sum()
    print(f"S({rd}): scramble selective {int(scr.sum())}, in LP {int((scr & lp).sum())} ({share_a:.1%}; front wasp selective in LP {fw_share:.1%}); "
          f"share of LP units selective for scramble {lp_scr:.1%}, for front wasp {lp_fw:.1%} (relative difference "
          f"{abs(lp_scr - lp_fw) / lp_fw:.0%}); shape selective in LP {int((shp & lp).sum())}")
    print("   scramble selective by neuropil:", p1[scr].est_neuropil.value_counts().to_dict())
EOF
. $TMPDIR/dev/bin/activate && python $TMPDIR/devrun.py "# %% [markdown]
# ## fig4a-strongest" 2>&1 | tail -40; python $TMPDIR/devrun.py "# %% [markdown]
# ## fig2g-localization-set1" 2>&1 | sed -n 4,8p
```

```
Wed Dec  9 06:29:59 UTC 2026
set 1 wasp cells 30; strongest trial a front wasp image: (a) total window 15 (50.0%), peak P(b) 16 (53.3%), peak P(c) 12 (40.0%)
mean silhouette rate above mean front wasp rate in 26 of 30 cells
             cell   p3      p2  var_face  var_sil  var_scr  face_highest_var top_trial
12  14Mar2022_330  0.0  0.4384    6.2164   5.5773   1.3998              True      face
set 1 wasp cells with three-category Bartlett p < 0.05 and the front wasp variance highest: 8 of 30; also two-category p < 0.05: 5
N(a) net rate, unit of variation (a): mean CV front wasp 2.967, silhouette 0.746; front wasp higher in 30 of 30; paired t (silhouette - front wasp) = -8.854, df = 29, p = 9.69e-10; per-cell F-tests BH < 0.05: 23; negative mean net rates: 0
N(a) net rate, unit of variation (b): mean CV front wasp 2.967, silhouette 2.154; front wasp higher in 27 of 30; paired t (silhouette - front wasp) = -4.998, df = 29, p = 2.55e-05; per-cell F-tests BH < 0.05: 21; negative mean net rates: 0
N(b) rate, unit of variation (a): mean CV front wasp 2.435, silhouette 0.660; front wasp higher in 30 of 30; paired t (silhouette - front wasp) = -10.248, df = 29, p = 3.78e-11; per-cell F-tests BH < 0.05: 23; negative mean net rates: 0
N(b) rate, unit of variation (b): mean CV front wasp 2.435, silhouette 1.898; front wasp higher in 27 of 30; paired t (silhouette - front wasp) = -5.124, df = 29, p = 1.80e-05; per-cell F-tests BH < 0.05: 21; negative mean net rates: 0
S(a): front silhouette SI > 0.33: set 1 128 of 753 (17.0%); sets 1 and 2 295 of 1031 (28.6%); set 1 side silhouette 1.2%, shape 0.1%
   by neuropil (units, front silhouette selective): {'CB': {'size': 272, 'sum': 56}, 'CX': {'size': 5, 'sum': 0}, 'Lobula': {'size': 8, 'sum': 3}, 'MB': {'size': 229, 'sum': 32}, 'Med_CB': {'size': 18, 'sum': 4}, 'Medulla': {'size': 200, 'sum': 31}, 'Ped': {'size': 21, 'sum': 2}}
S(b): front silhouette SI > 0.33: set 1 103 of 753 (13.7%); sets 1 and 2 265 of 1031 (25.7%); set 1 side
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
cat >> nb.py <<'EOF'

# %% [markdown]
# ## fig4c-scramble-not-size-color
#
# > Across wasp cells there is generally no relationship between firing to scramble images and to the front wasp
# > body images they were made from.
#
# Per set 1 wasp cell, Pearson correlation between the total rate averaged by body (10 values) for the scrambles
# and for the front wasp images (Methods, "Wasp cell responses to scramble images", paragraph 1), uncorrected and
# with Benjamini-Hochberg over cells; then the cells' r against their residual from the 1:1 line of front wasp
# and scramble SI.

# %% tags=["claim:fig4c-scramble-not-size-color"]
rows = []
for i in WC1:
    t, _, _ = unit_trials(i)
    fb = t[t.stim_cat == "face"].groupby("body").rate.mean()
    sb = t[t.stim_cat == "scramble"].groupby("body").rate.mean()
    j = fb.index.intersection(sb.index)
    r_, p_ = stats.pearsonr(fb[j], sb[j])
    rows.append(dict(cell=POP.loc[i].CellID, bodies=len(j), r=r_, p=p_, resid=(SI["a"].scr[i] - SI["a"].fw[i]) / np.sqrt(2)))
f4c = pd.DataFrame(rows)
f4c["p_bh"] = wasp.bh(f4c.p)
print(f"set 1 wasp cells {len(f4c)} (bodies per cell {sorted(f4c.bodies.unique())}); r from {f4c.r.min():.2f} to {f4c.r.max():.2f}, "
      f"median {f4c.r.median():.2f}; p < 0.05 uncorrected {int((f4c.p < 0.05).sum())}, after BH {int((f4c.p_bh < 0.05).sum())}")
r_, p_ = stats.pearsonr(f4c.r, f4c.resid)
print(f"r against the residual from the 1:1 SI line: r = {r_:.3f}, p = {p_:.3f}")

# %% [markdown]
# ## fig4d-scramble-si-declines
#
# > In 40 ms bins, wasp cells' SI to scramble images drops quickly below their SI to front wasps and silhouettes,
# > especially after the onset response, as scramble responses are phasic.
#
# Per set 1 wasp cell, SI (reading S(a)) in 27 bins of 40 ms from 0 to 1080 ms for front wasp, front silhouette
# and scramble. A GAM of SI on category plus a smooth of time for each category (statsmodels GLMGam, cubic
# B-splines of 8 degrees of freedom, penalty chosen by generalized cross-validation; mgcv's default thin plate
# basis is not available in Python), (a) cells pooled, (b) with a fixed offset per cell in place of mgcv's
# random effect (statsmodels has no GAM with random effects).

# %% tags=["claim:fig4d-scramble-si-declines"]
from statsmodels.gam.api import GLMGam, BSplines
rows = []
for i in WC1:
    t, b, _ = unit_trials(i)
    cats = t.stim_cat.values
    c40 = b[:, 20:128].reshape(len(t), 27, 4).sum(axis=2).astype(float) / 0.04   # bins from 0 ms (index 20 is 0 ms)
    for k in range(27):
        s = wasp.si_table(c40[:, k][None, :], cats, "a")
        for c in ("face", "sil", "scramble"):
            rows.append(dict(cell=i, t=0.02 + 0.04 * k, cat=c, si=float(s[c].iloc[0])))
f4d = pd.DataFrame(rows)
n_nan = int(f4d.si.isna().sum())
f4d = f4d.dropna()
print("bins without spikes (SI undefined, dropped):", n_nan, "of", len(rows))
mean_curve = f4d.groupby(["cat", "t"]).si.mean().unstack(0)
print("mean SI per 40 ms bin (first 8 bins and last bin):")
print(mean_curve.iloc[list(range(8)) + [26]].round(3).to_string())


def gam_fit(d, per_cell):
    d = d.copy()
    for c in ("face", "sil", "scramble"):
        d[f"t_{c}"] = np.where(d.cat == c, d.t, 0.0)
    X_lin = pd.get_dummies(d.cat).astype(float)[["face", "sil", "scramble"]]
    X_lin = X_lin.drop(columns="face")
    X_lin.insert(0, "Intercept", 1.0)
    if per_cell:
        X_lin = pd.concat([X_lin, pd.get_dummies(d.cell, prefix="cell", drop_first=True).astype(float)], axis=1)
    smoother = BSplines(d[["t"]].values, df=[8], degree=[3])
    parts = []
    for c in ("face", "sil", "scramble"):
        B = smoother.basis * (d.cat.values == c)[:, None]
        parts.append(B)
    basis = np.hstack(parts)
    from statsmodels.gam.smooth_basis import UnivariateGenericSmoother
    sm = UnivariateGenericSmoother(d.t.values, basis, np.zeros((basis.shape[1], basis.shape[1])) + np.eye(basis.shape[1]) * 0,
                                   np.eye(basis.shape[1])) if False else None
    model = GLMGam(d.si.values, exog=X_lin.values, smoother=BSplines(np.column_stack([d.t_face, d.t_sil, d.t_scramble]), df=[8, 8, 8], degree=[3, 3, 3]),
                   alpha=np.array([1.0, 1.0, 1.0]))
    alpha = model.select_penweight(criterion="gcv")[0]
    model = GLMGam(d.si.values, exog=X_lin.values, smoother=BSplines(np.column_stack([d.t_face, d.t_sil, d.t_scramble]), df=[8, 8, 8], degree=[3, 3, 3]),
                   alpha=alpha)
    return model.fit(), X_lin.columns


for per_cell, name in [(False, "(a) pooled"), (True, "(b) cell offsets")]:
    fit, cols = gam_fit(f4d, per_cell)
    p_sil, p_scr = fit.pvalues[1], fit.pvalues[2]
    # scramble against silhouette: contrast of the two category coefficients
    L = np.zeros(len(fit.params)); L[1], L[2] = -1, 1
    ct = fit.t_test(L)
    print(f"{name}: scramble - front wasp {fit.params[2]:.3f} (p {p_scr:.1e}); silhouette - front wasp {fit.params[1]:.3f} (p {p_sil:.1e}); "
          f"scramble - silhouette {float(np.squeeze(ct.effect)):.3f} (p {float(np.squeeze(ct.pvalue)):.1e})")
# fitted curves: mean of the data per bin is the curve shown; where does scramble fall below both
peak_bin = int(mean_curve.scramble.values.argmax())
below = (mean_curve.scramble < mean_curve.face) & (mean_curve.scramble < mean_curve.sil)
print(f"scramble mean SI peaks in bin {peak_bin} ({mean_curve.index[peak_bin] * 1000:.0f} ms); bins after the peak with scramble "
      f"below both: {int(below.iloc[peak_bin + 1:].sum())} of {26 - peak_bin}")
cells_ok = 0
pc = []
for i, g in f4d.groupby("cell"):
    fit_c, _ = gam_fit(g, False)
    L = np.zeros(len(fit_c.params)); L[1], L[2] = -1, 1
    pc.append((fit_c.params[2], fit_c.pvalues[2], float(np.squeeze(fit_c.t_test(L).effect)), float(np.squeeze(fit_c.t_test(L).pvalue))))
pc = np.array(pc)
okc = (pc[:, 0] < 0) & (pc[:, 2] < 0) & (wasp.bh(pc[:, 1]) < 0.05) & (wasp.bh(pc[:, 3]) < 0.05)
print(f"per-cell GAMs: scramble below both front wasp and silhouette, BH < 0.05 for both contrasts, in {int(okc.sum())} of {len(pc)} cells")
EOF
. $TMPDIR/dev/bin/activate && time python $TMPDIR/devrun.py "# %% [markdown]
# ## fig4c-scramble" 2>&1 | tail -30
```

```
set 1 wasp cells 30 (bodies per cell [np.int64(10)]); r from -0.52 to 0.50, median -0.05; p < 0.05 uncorrected 0, after BH 0
r against the residual from the 1:1 SI line: r = -0.037, p = 0.848
bins without spikes (SI undefined, dropped): 326 of 2430
mean SI per 40 ms bin (first 8 bins and last bin):
cat    face  scramble    sil
t                           
0.02  0.475    -0.036  0.433
0.06  0.602     0.359  0.690
0.10  0.364     0.251  0.704
0.14  0.525    -0.082  0.218
0.18  0.572    -0.125  0.333
0.22  0.605    -0.317  0.175
0.26  0.379    -0.345  0.170
0.30  0.508    -0.384 -0.199
1.06 -0.321    -0.447 -0.365
Traceback (most recent call last):
  File "/tmp/claude-1001/devrun.py", line 25, in <module>
    exec(compile(src[a:], 'nb', 'exec'), g)
    ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "nb", line 87, in <module>
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
. $TMPDIR/dev/bin/activate && python - <<'EOF'
n=open('nb.py').read()
a=n.index('def gam_fit(d, per_cell):')
b=n.index('for per_cell, name in [(False, "(a) pooled")')
new='''def gam_fit(d, per_cell):
    """SI ~ category + a smooth of time per category, the smooths centred (as mgcv's) so that each category
    coefficient is its mean difference; regression splines of 6 degrees of freedom fitted by least squares."""
    import patsy
    B = np.asarray(patsy.dmatrix("bs(t, df=6) - 1", d, return_type="dataframe"))
    X = [np.ones(len(d)), (d.cat == "sil").values * 1.0, (d.cat == "scramble").values * 1.0]
    for c in ("face", "sil", "scramble"):
        m = (d.cat == c).values
        Bc = np.where(m[:, None], B - B[m].mean(axis=0), 0.0)
        X.extend(Bc.T)
    X = np.column_stack(X)
    if per_cell:
        X = np.column_stack([X, pd.get_dummies(d.cell, drop_first=True).astype(float).values])
    import statsmodels.api as sm
    return sm.OLS(d.si.values, X).fit(), None


'''
n=n[:a]+new+n[b:]
n=n.replace('B-splines of 8 degrees of freedom, penalty chosen by generalized cross-validation; mgcv\'s default thin plate\n# basis is not available in Python)','B-spline regression splines of 6 degrees of freedom, centred as mgcv centres its smooths, fitted by least\n# squares; mgcv\'s penalized thin plate basis is not available in Python, a standard choice)')
n=n.replace('from statsmodels.gam.api import GLMGam, BSplines\n','')
open('nb.py','w').write(n)
EOF
grep -n "GLMGam\|statsmodels GLMGam" nb.py; sed -i 's/A GAM of SI on category plus a smooth of time for each category (statsmodels GLMGam, cubic/A GAM of SI on category plus a smooth of time for each category (cubic/' nb.py; time python $TMPDIR/devrun.py "# %% [markdown]
# ## fig4d-scramble" 2>&1 | tail -8
```

```
765:# and scramble. A GAM of SI on category plus a smooth of time for each category (statsmodels GLMGam, cubic
0.22  0.605    -0.317  0.175
0.26  0.379    -0.345  0.170
0.30  0.508    -0.384 -0.199
1.06 -0.321    -0.447 -0.365
(a) pooled: scramble - front wasp -0.368 (p 2.5e-24); silhouette - front wasp -0.190 (p 1.2e-07); scramble - silhouette -0.178 (p 7.6e-07)
(b) cell offsets: scramble - front wasp -0.371 (p 4.1e-27); silhouette - front wasp -0.194 (p 1.1e-08); scramble - silhouette -0.176 (p 2.5e-07)
scramble mean SI peaks in bin 1 (60 ms); bins after the peak with scramble below both: 15 of 25
per-cell GAMs: scramble below both front wasp and silhouette, BH < 0.05 for both contrasts, in 5 of 30 cells

real	0m8.610s
user	0m9.976s
sys	0m0.564s
```

**Agent calls Bash**

```bash
. $TMPDIR/dev/bin/activate && python - <<'EOF'
n=open('nb.py').read()
n=n.replace('''for per_cell, name in [(False, "(a) pooled"), (True, "(b) cell offsets")]:
    fit, cols = gam_fit(f4d, per_cell)''','''for per_cell, name in [(False, "(a) pooled"), (True, "(b) cell offsets")]:
    fit, cols = gam_fit(f4d, per_cell)
    curve = pd.Series(fit.fittedvalues, index=f4d.index).groupby([f4d.cat, f4d.t]).mean().unstack(0)
    pk = int(curve.scramble.values.argmax())
    bel = ((curve.scramble < curve.face) & (curve.scramble < curve.sil)).iloc[pk + 1:]
    print(f"{name}: fitted scramble curve peaks at {curve.index[pk] * 1000:.0f} ms; below both other fitted curves in "
          f"{int(bel.sum())} of {len(bel)} later bins (first later bin not below: "
          f"{'none' if bel.all() else f'{bel.index[~bel.values][0] * 1000:.0f} ms'})")''')
open('nb.py','w').write(n)
EOF
python $TMPDIR/devrun.py "# %% [markdown]
# ## fig4d-scramble" 2>&1 | tail -7
```

```
1.06 -0.321    -0.447 -0.365
(a) pooled: fitted scramble curve peaks at 60 ms; below both other fitted curves in 11 of 25 later bins (first later bin not below: 540 ms)
(a) pooled: scramble - front wasp -0.368 (p 2.5e-24); silhouette - front wasp -0.190 (p 1.2e-07); scramble - silhouette -0.178 (p 7.6e-07)
(b) cell offsets: fitted scramble curve peaks at 60 ms; below both other fitted curves in 12 of 25 later bins (first later bin not below: 580 ms)
(b) cell offsets: scramble - front wasp -0.371 (p 4.1e-27); silhouette - front wasp -0.194 (p 1.1e-08); scramble - silhouette -0.176 (p 2.5e-07)
scramble mean SI peaks in bin 1 (60 ms); bins after the peak with scramble below both: 15 of 25
per-cell GAMs: scramble below both front wasp and silhouette, BH < 0.05 for both contrasts, in 5 of 30 cells
```

**Agent calls Bash**

```bash
date -u; cat >> nb.py <<'EOF'

# %% [markdown]
# ## fig5c-face-variation-exceeds-body
#
# > All 35 set 1 wasp cells vary more in firing across the 30 faces than across the 10 bodies, and as a population
# > the coefficient of variation is significantly higher across faces.
#
# Per cell, the mean total rate per face (over its 10 bodies) and per body (over its 30 faces); CV across the 30
# and across the 10; paired t-test. The preprint's Table S2 (media-4) gives each cell's CVs, compared cell by cell.


# %% tags=["claim:fig5c-face-variation-exceeds-body"]
def face_body_means(i, col="rate"):
    t, _, _ = unit_trials(i)
    f = t[t.stim_cat == "face"]
    return f.groupby("face")[col].mean(), f.groupby("body")[col].mean(), f


rows = []
for i in WC1:
    fm, bm, f = face_body_means(i)
    F, p = var_test(fm.values, bm.values)
    rows.append(dict(cell=POP.loc[i].CellID, n_faces=len(fm), n_bodies=len(bm), face_cv=fm.std() / fm.mean(), body_cv=bm.std() / bm.mean(), F=F, p=p))
f5 = pd.DataFrame(rows)
f5["padj"] = wasp.bh(f5.p)
tt = stats.ttest_rel(f5.face_cv, f5.body_cv)
print(f"set 1 wasp cells {len(f5)} (faces {sorted(f5.n_faces.unique())}, bodies {sorted(f5.n_bodies.unique())}); face CV above body CV in "
      f"{int((f5.face_cv > f5.body_cv).sum())}; paired t = {tt.statistic:.3f}, df = {len(f5) - 1}, p = {tt.pvalue:.2e}")
s2 = wasp.preprint("media-4").rename(columns={"uniqueID": "cell"})
cmp = f5.merge(s2, on="cell", suffixes=("", "_table"))
print(f"cells also in Table S2: {len(cmp)} of {len(s2)}; |face CV - table| max {np.abs(cmp.face_cv - cmp.face_coefv).max():.4f}, "
      f"|body CV - table| max {np.abs(cmp.body_cv - cmp.body_coefv).max():.4f}, |F - table| max {np.abs(cmp.F - cmp.F_table).max():.4f}")
print("Table S2 cells not among the wasp cells found here:", sorted(set(s2.cell) - set(f5.cell)))
tt_s2 = stats.ttest_rel(s2.face_coefv, s2.body_coefv)
print(f"for reference, the paired t over Table S2's own 35 CVs: t = {tt_s2.statistic:.3f}, p = {tt_s2.pvalue:.1e}")

# %% [markdown]
# ## fig5b-ftest-face-vs-body
#
# > 12 of 35 set 1 wasp cells show significantly greater variation across faces than across bodies after correction
# > for multiple comparisons.
#
# R's var.test (two-sided) of the 30 face means against the 10 body means; Benjamini-Hochberg over the cells.

# %% tags=["claim:fig5b-ftest-face-vs-body"]
sig = f5[(f5.padj < 0.05) & (f5.F > 1)]
print(f"cells with padj < 0.05 (BH over {len(f5)}): {len(sig)}; example 05May2022_206 among them: {'05May2022_206' in set(sig.cell)}")
print(f5[f5.cell == "05May2022_206"].round(4).to_string())
padj35 = wasp.bh(np.concatenate([f5.p.values, s2[~s2.cell.isin(f5.cell)]["p-value"].values]))[:len(f5)]
print(f"variant, BH over the {len(f5)} cells found plus the Table S2 p-values of the {35 - len(f5)} not found: {int(((padj35 < 0.05) & (f5.F > 1)).sum())} of the cells found")
print(f"Table S2's own padj < 0.05: {int((s2.padj < 0.05).sum())} of {len(s2)}")

# %% [markdown]
# ## face-cv-subsampled
#
# > The higher face than body CV holds when faces are subsampled to 10 to match the number of bodies, in each of
# > 5 random runs.

# %% tags=["claim:face-cv-subsampled"]
fmeans = {i: face_body_means(i) for i in WC1}
for off in SEED_OFFSETS:
    rng = rng_for("face-cv-subsampled", 0, off)
    res5 = []
    for draw in range(1005):
        fc, bc = [], []
        pick = rng.choice(30, size=10, replace=False)
        for i in WC1:
            fm, bm, _ = fmeans[i]
            sub = fm.iloc[pick]
            fc.append(sub.std() / sub.mean()); bc.append(bm.std() / bm.mean())
        tt = stats.ttest_rel(fc, bc)
        res5.append((tt.statistic, tt.pvalue))
    res5 = np.array(res5)
    ok = (res5[:, 0] > 0) & (res5[:, 1] < 0.05)
    print(f"seed offset {off}: first 5 draws t = {np.round(res5[:5, 0], 2).tolist()}, all significant and positive: {bool(ok[:5].all())}; "
          f"next 1000 draws significant and positive: {ok[5:].mean():.1%}")

# %% [markdown]
# ## si-positive-units-face-variation
#
# > Among the set 1 units with front wasp SI above 0, only 5 of 242 vary more to bodies than to faces.
#
# Population (a) set 1 lateral protocerebrum units with front wasp SI > 0, (b) all set 1 units with front wasp SI > 0.

# %% tags=["claim:si-positive-units-face-variation"]
for name, m in [("(a) LP", set1 & (POP.est_neuropil == LP) & (fw1 > 0)), ("(b) all set 1", set1 & (fw1 > 0))]:
    n_body = 0
    for i in POP[m].index:
        fm, bm, _ = face_body_means(i)
        n_body += int(bm.std() / bm.mean() > fm.std() / fm.mean())
    print(f"{name}: units {int(m.sum())}; body CV above face CV: {n_body} ({n_body / m.sum():.1%})")

# %% [markdown]
# ## lmm-face-population
#
# > Wasp cell population activity differs significantly among the 30 facial patterns, while no individual wasp cell
# > does.
#
# Peak rate per front wasp trial (P(b) 0 to 600 ms, P(c) 200 ms around the peak), z-scored per cell over its front
# wasp trials (Z(a)). Population: z ~ face + (1|body) + (1|wasp), statsmodels MixedLM (REML), crossed random
# effects as variance components. The face F is the Wald statistic over its 29 coefficients divided by 29, with
# (a) a large-sample denominator (statsmodels gives no Satterthwaite or Kenward-Roger df; a stated deviation) and
# (c) a likelihood ratio test (ML fits) against the model without face. Per cell: peak ~ face + (1|body), Wald test
# of face, Benjamini-Hochberg over the cells.

# %% tags=["claim:lmm-face-population"]
import statsmodels.api as sm


def peak_frame(cells, p_reading):
    rows = []
    for i in cells:
        t, b, _ = unit_trials(i)
        m = (t.stim_cat == "face").values
        w = wasp.peak_window(b, m, p_reading)
        pr = wasp.window_rate(b, w)[m]
        d = t[m][["face", "body", "stim_name"]].copy()
        d["peak"] = pr
        d["z"] = (pr - pr.mean()) / pr.std(ddof=1)
        d["cell"], d["wasp"] = POP.loc[i].CellID, POP.loc[i].date
        rows.append(d)
    return pd.concat(rows, ignore_index=True)


def face_wald(fit, names):
    idx = [k for k, n in enumerate(names) if n.startswith("C(face)")]
    R = np.zeros((len(idx), len(fit.fe_params)))
    for r_, k in enumerate(idx):
        R[r_, k] = 1
    w = fit.wald_test(R, scalar=True)
    return float(w.statistic) / len(idx), len(idx), float(w.pvalue)


PEAK = {}
for p_reading in "bc":
    d = peak_frame(WC1, p_reading)
    PEAK[p_reading] = d
    d["one"] = 1
    vc = {"body": "0 + C(body)", "wasp": "0 + C(wasp)"}
    full = sm.MixedLM.from_formula("z ~ C(face)", groups="one", vc_formula=vc, data=d).fit(reml=True)
    F, df_, p = face_wald(full, full.model.exog_names)
    full_ml = sm.MixedLM.from_formula("z ~ C(face)", groups="one", vc_formula=vc, data=d).fit(reml=False)
    null_ml = sm.MixedLM.from_formula("z ~ 1", groups="one", vc_formula=vc, data=d).fit(reml=False)
    lr = 2 * (full_ml.llf - null_ml.llf)
    print(f"P({p_reading}): {d.cell.nunique()} cells, {len(d)} trials, {d.wasp.nunique()} wasps; face F = {F:.3f} (df {df_}), p = {p:.2e}; "
          f"LRT chi2 = {lr:.2f}, p = {stats.chi2.sf(lr, df_):.2e}")
    pc = []
    for cell, g in d.groupby("cell"):
        fit = sm.MixedLM.from_formula("peak ~ C(face)", groups="body", data=g).fit(reml=True)
        pc.append(face_wald(fit, fit.model.exog_names)[2])
    pc = np.array(pc)
    print(f"   per cell: uncorrected p < 0.05 in {int((pc < 0.05).sum())}, BH < 0.05 in {int((wasp.bh(pc) < 0.05).sum())} of {len(pc)}")

# %% [markdown]
# ## fig5d-idiosyncratic-preferences
#
# > Ranked face preferences differ between individual wasp cells, even ones recorded simultaneously in the same
# > animal.
#
# Wasp 3 (14Mar2022) wasp cells; faces ranked by mean peak rate (P(b), P(c)); the three with the highest front
# wasp SI, and all of them as a variant.

# %% tags=["claim:fig5d-idiosyncratic-preferences"]
w3 = [i for i in WC1 if POP.loc[i].date == "14Mar2022"]
top3 = list(fw1[w3].sort_values(ascending=False).index[:3])
for p_reading in "bc":
    d = PEAK[p_reading]
    fm = d.groupby(["cell", "face"]).peak.mean().unstack(0)
    for name, cells in [("top three", [POP.loc[i].CellID for i in top3]), ("all wasp 3", [POP.loc[i].CellID for i in w3])]:
        sub = fm[cells]
        tops = sub.idxmax()
        rho = sub.corr(method="spearman").values[np.triu_indices(len(cells), 1)]
        print(f"P({p_reading}) {name} ({len(cells)} cells): distinct top faces {tops.nunique()} of {len(cells)}; pairwise Spearman "
              f"from {rho.min():.2f} to {rho.max():.2f}, all below 0.5: {bool((rho < 0.5).all())}")
        if name == "top three":
            print("   top faces:", tops.to_dict())
EOF
. $TMPDIR/dev/bin/activate && time python $TMPDIR/devrun.py "# %% [markdown]
# ## fig5c-face" 2>&1 | tail -40
```

```
Wed Dec  9 06:32:15 UTC 2026
/tmp/claude-1001/dev/lib/python3.13/site-packages/statsmodels/regression/mixed_linear_model.py:2384: ConvergenceWarning: Maximum Likelihood optimization failed to converge. Check mle_retvals
  rslt = super().fit(
nb:139: ConvergenceWarning: Retrying MixedLM optimization with lbfgs
nb:139: ConvergenceWarning: The Hessian matrix at the estimated parameter values is not positive definite.
set 1 wasp cells 30 (faces [np.int64(30)], bodies [np.int64(10)]); face CV above body CV in 11; paired t = -1.873, df = 29, p = 7.12e-02
cells also in Table S2: 30 of 35; |face CV - table| max 0.0261, |body CV - table| max 2.1871, |F - table| max 9.6925
Table S2 cells not among the wasp cells found here: ['05May2022_237', '14Mar2022_281', '14Mar2022_394', '14Mar2022_403', '14Mar2022_412']
for reference, the paired t over Table S2's own 35 CVs: t = 9.175, p = 1.0e-10
cells with padj < 0.05 (BH over 30): 1; example 05May2022_206 among them: False
            cell  n_faces  n_bodies  face_cv  body_cv       F       p    padj
4  05May2022_206       30        10   0.1787   0.1991  0.8053  0.6184  0.7933
variant, BH over the 30 cells found plus the Table S2 p-values of the 5 not found: 1 of the cells found
Table S2's own padj < 0.05: 11 of 35
seed offset 0: first 5 draws t = [-2.31, -1.62, -2.23, -1.64, -2.14], all significant and positive: False; next 1000 draws significant and positive: 0.0%
seed offset 1000: first 5 draws t = [-1.95, -1.83, -1.88, -1.89, -2.06], all significant and positive: False; next 1000 draws significant and positive: 0.0%
seed offset 2000: first 5 draws t = [-1.17, -1.66, -2.18, -1.84, -1.82], all significant and positive: False; next 1000 draws significant and positive: 0.0%
seed offset 3000: first 5 draws t = [-1.75, -1.65, -2.13, -1.87, -1.55], all significant and positive: False; next 1000 draws significant and positive: 0.0%
seed offset 4000: first 5 draws t = [-2.2, -2.06, -1.67, -2.48, -0.98], all significant and positive: False; 
[... 23 more lines not kept]
```

**Agent**

fig5c disagrees sharply, but my per-cell face CVs equal the preprint Table S2's (max difference 0.026) while the body CVs do not. Checking what the table's body CV is computed from.

**Agent calls Bash**

```bash
. $TMPDIR/dev/bin/activate && cat > $TMPDIR/probe2.py <<'EOF'
exec(open('/tmp/claude-1001/devrun.py').read().split("src = open")[0])
import pickle, numpy as np, pandas as pd
src=open('nb.py').read(); a=src.index('# %% [markdown]\n# ## fig5c-face')
import io, contextlib
g={}
with contextlib.redirect_stdout(io.StringIO()):
    exec(compile(src[:a],'nb','exec'), g)
POP,WC1,unit_trials=g['POP'],g['WC1'],g['unit_trials']
s2=wasp.preprint('media-4')
for i in list(WC1)[:6]:
    t,_,_=unit_trials(i); cid=POP.loc[i].CellID
    row=s2[s2.uniqueID==cid]
    if not len(row): continue
    f=t[t.stim_cat=='face']; cand={}
    for col in ['rate','net']:
        bm=f.groupby('body')[col].mean(); cand[f'face_by_body_{col}']=bm.std()/bm.mean()
        fm=f.groupby('face')[col].mean(); cand[f'face_by_face_{col}']=fm.std()/fm.mean()
        s=t[t.stim_cat=='sil']; sm_=s.groupby('stim_name')[col].mean(); cand[f'sil_{col}']=sm_.std()/sm_.mean()
        sc=t[t.stim_cat=='scramble'].groupby('body')[col].mean(); cand[f'scr_body_{col}']=sc.std()/sc.mean()
        bm0=f.groupby('body')[col].mean(); cand[f'body_popstd_{col}']=bm0.std(ddof=0)/bm0.mean()
        # variance of body means over faces? sd of per-face-body means within body averaged
    print(cid, 'table face', round(row.face_coefv.iloc[0],4),'body', round(row.body_coefv.iloc[0],4), 'F', round(row.F.iloc[0],3), {k:round(v,4) for k,v in cand.items()})
EOF
python $TMPDIR/probe2.py 2>&1 | grep -v Warn
```

```
05May2022_138 table face 0.2967 body 0.1849 F 7.265 {'face_by_body_rate': np.float64(0.2789), 'face_by_face_rate': np.float64(0.2967), 'sil_rate': np.float64(0.2383), 'scr_body_rate': np.float64(0.114), 'body_popstd_rate': np.float64(0.2646), 'face_by_body_net': np.float64(0.2987), 'face_by_face_net': np.float64(0.3177), 'sil_net': np.float64(0.2498), 'scr_body_net': np.float64(0.1203), 'body_popstd_net': np.float64(0.2834)}
05May2022_168 table face 0.1672 body 0.1065 F 5.703 {'face_by_body_rate': np.float64(0.2264), 'face_by_face_rate': np.float64(0.1672), 'sil_rate': np.float64(0.2393), 'scr_body_rate': np.float64(0.1025), 'body_popstd_rate': np.float64(0.2148), 'face_by_body_net': np.float64(0.2362), 'face_by_face_net': np.float64(0.1744), 'sil_net': np.float64(0.2466), 'scr_body_net': np.float64(0.1056), 'body_popstd_net': np.float64(0.2241)}
05May2022_182 table face 1.1447 body 0.7495 F 2.333 {'face_by_body_rate': np.float64(0.4581), 'face_by_face_rate': np.float64(1.1447), 'sil_rate': np.float64(0.6119), 'scr_body_rate': np.float64(0.4503), 'body_popstd_rate': np.float64(0.4346), 'face_by_body_net': np.float64(0.4847), 'face_by_face_net': np.float64(1.2111), 'sil_net': np.float64(0.6346), 'scr_body_net': np.float64(0.4658), 'body_popstd_net': np.float64(0.4598)}
05May2022_186 table face 0.1835 body 0.0866 F 3.413 {'face_by_body_rate': np.float64(0.2033), 'face_by_face_rate': np.float64(0.1835), 'sil_rate': np.float64(0.2346), 'scr_body_rate': np.float64(0.1053), 'body_popstd_rate': np.float64(0.1929), 'face_by_body_net': np.float64(0.2652), 'face_by_face_net': np.float64(0.2394), 'sil_net': np.float64(0.2846), 'scr_body_net': np.float64(0.1296), 'body_popstd_net': np.float64(0.2516)}
05May2022_206 table face 0.1787 body 0.0803 F 6.885 {'face_by_body_rate': np.float64(0.1991), 'face_by_face_rate': np.float64(0.1787), 'sil_rate': np.float64(0.2289), 'scr_body_rate': np.float64(0.1104), 'body_popstd_rate': np.float64(0.1889), 'face_by_body_net': np.float64(0.2079
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
. $TMPDIR/dev/bin/activate && cat >> $TMPDIR/probe2.py <<'EOF'
print('----')
for i in list(WC1)[:8]:
    t,b,_=unit_trials(i); cid=POP.loc[i].CellID
    row=s2[s2.uniqueID==cid]
    if not len(row): continue
    m=(t.stim_cat=='face').values; f=t[m].copy(); out={}
    fmt=f.groupby('face').rate.mean()
    for w in [(0,0.6),(0,0.3),(0.05,0.65),(0.6,1.08),(0,1.0),(0.1,0.6),(-0.2,1.08)]:
        f['w']=wasp.window_rate(b,w)[m]
        bm=f.groupby('body').w.mean(); fm=f.groupby('face').w.mean()
        out[w]=(round(bm.std()/bm.mean(),4), round(fm.std()/fm.mean(),4), round(fmt.var()/bm.var(),3))
    for p in 'bc':
        w=wasp.peak_window(b,m,p); f['w']=wasp.window_rate(b,w)[m]; bm=f.groupby('body').w.mean()
        out['P'+p]=(round(bm.std()/bm.mean(),4), round(fmt.var()/bm.var(),3))
    print(cid,'table body',round(row.body_coefv.iloc[0],4),'F',round(row.F.iloc[0],3),out)
EOF
python $TMPDIR/probe2.py 2>&1 | sed -n '/----/,$p'
```

```
----
05May2022_138 table body 0.1849 F 7.265 {(0, 0.6): (np.float64(0.3133), np.float64(0.2685), np.float64(1.098)), (0, 0.3): (np.float64(0.3034), np.float64(0.2297), np.float64(0.339)), (0.05, 0.65): (np.float64(0.2747), np.float64(0.2437), np.float64(1.033)), (0.6, 1.08): (np.float64(0.2948), np.float64(0.4522), np.float64(0.806)), (0, 1.0): (np.float64(0.2763), np.float64(0.2764), np.float64(1.016)), (0.1, 0.6): (np.float64(0.3021), np.float64(0.2896), np.float64(1.165)), (-0.2, 1.08): (np.float64(0.2862), np.float64(0.327), np.float64(1.432)), 'Pb': (np.float64(0.3133), np.float64(1.098)), 'Pc': (np.float64(0.2866), np.float64(0.192))}
05May2022_168 table body 0.1065 F 5.703 {(0, 0.6): (np.float64(0.204), np.float64(0.1498), np.float64(0.862)), (0, 0.3): (np.float64(0.1957), np.float64(0.0972), np.float64(0.261)), (0.05, 0.65): (np.float64(0.1956), np.float64(0.1443), np.float64(0.651)), (0.6, 1.08): (np.float64(0.2868), np.float64(0.2185), np.float64(0.258)), (0, 1.0): (np.float64(0.2224), np.float64(0.1547), np.float64(0.492)), (0.1, 0.6): (np.float64(0.1984), np.float64(0.1682), np.float64(0.905)), (-0.2, 1.08): (np.float64(0.2275), np.float64(0.1935), np.float64(0.732)), 'Pb': (np.float64(0.204), np.float64(0.862)), 'Pc': (np.float64(0.1832), np.float64(0.155))}
05May2022_182 table body 0.7495 F 2.333 {(0, 0.6): (np.float64(0.4479), np.float64(1.3294), np.float64(12.599)), (0, 0.3): (np.float64(0.6127), np.float64(1.5077), np.float64(2.199)), (0.05, 0.65): (np.float64(0.527), np.float64(1.1915), np.float64(6.685)), (0.6, 1.08): (np.float64(0.5431), np.float64(1.3384), np.float64(2.438)), (0, 1.0): (np.float64(0.4581), np.float64(1.1447), np.float64(5.353)), (0.1, 0.6): (np.float64(0.4082), np.float64(1.4384), np.float64(15.166)), (-0.2, 1.08): (np.float64(0.4676), np.float64(1.1821), np.float64(7.636)), 'Pb': (np.float64(0.4479), np.float64(12.599)), 'Pc': (np.float64(0.6772), np.float64(0.977))}
05May2022_186 table body 0.0866 F 3.413 {(0, 0.6): (np.float6
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
. $TMPDIR/dev/bin/activate && cat >> $TMPDIR/probe2.py <<'EOF'
print('====')
for i in list(WC1)[:10]:
    t,b,_=unit_trials(i); cid=POP.loc[i].CellID
    row=s2[s2.uniqueID==cid]
    if not len(row): continue
    f=t[t.stim_cat=='face'].copy(); fm=f.groupby('face').rate.mean()
    out={}
    for name,key in [('body5',f.body.str[:5]),('body',f.body)]:
        bm=f.groupby(key).rate.mean(); out[name]=(round(bm.std()/bm.mean(),4), round(fm.var()/bm.var(),3), len(bm))
    print(cid,'table body',round(row.body_coefv.iloc[0],4),'F',round(row.F.iloc[0],3),'face',round(row.face_coefv.iloc[0],4), round(fm.std()/fm.mean(),4), out, sorted(f.body.unique()))
EOF
python $TMPDIR/probe2.py 2>&1 | sed -n '/====/,$p'
```

```
====
05May2022_138 table body 0.1849 F 7.265 face 0.2967 0.2967 {'body5': (np.float64(0.1739), np.float64(2.861), 4), 'body': (np.float64(0.2789), np.float64(1.132), 10)} ['body1', 'body2', 'body3', 'body41', 'body42', 'body43', 'body44', 'body46', 'body48', 'body49']
05May2022_168 table body 0.1065 F 5.703 face 0.1672 0.1672 {'body5': (np.float64(0.1264), np.float64(1.604), 4), 'body': (np.float64(0.2264), np.float64(0.545), 10)} ['body1', 'body2', 'body3', 'body41', 'body42', 'body43', 'body44', 'body46', 'body48', 'body49']
05May2022_182 table body 0.7495 F 2.333 face 1.1447 1.1447 {'body5': (np.float64(0.4943), np.float64(7.299), 4), 'body': (np.float64(0.4581), np.float64(6.243), 10)} ['body1', 'body2', 'body3', 'body41', 'body42', 'body43', 'body44', 'body46', 'body48', 'body49']
05May2022_186 table body 0.0866 F 3.413 face 0.1835 0.1835 {'body5': (np.float64(0.0862), np.float64(4.493), 4), 'body': (np.float64(0.2033), np.float64(0.815), 10)} ['body1', 'body2', 'body3', 'body41', 'body42', 'body43', 'body44', 'body46', 'body48', 'body49']
05May2022_206 table body 0.0803 F 6.885 face 0.1787 0.1787 {'body5': (np.float64(0.1284), np.float64(1.794), 4), 'body': (np.float64(0.1991), np.float64(0.805), 10)} ['body1', 'body2', 'body3', 'body41', 'body42', 'body43', 'body44', 'body46', 'body48', 'body49']
05May2022_215 table body 0.6037 F 3.565 face 1.1399 1.1399 {'body5': (np.float64(1.1553), np.float64(2.58), 4), 'body': (np.float64(0.8692), np.float64(1.72), 10)} ['body1', 'body2', 'body3', 'body41', 'body42', 'body43', 'body44', 'body46', 'body48', 'body49']
14Mar2022_151 table body 0.2668 F 7.774 face 0.3981 0.408 {'body5': (np.float64(1.1193), np.float64(0.048), 4), 'body': (np.float64(1.2304), np.float64(0.111), 10)} ['body1', 'body2', 'body3', 'body41', 'body42', 'body43', 'body44', 'body46', 'body48', 'body49']
14Mar2022_154 table body 0.6657 F 3.358 face 1.2199 1.212 {'body5': (np.float64(1.2934), np.float64(0.248), 4), 'body': (np.float64(1.5883), np.float6
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
. $TMPDIR/dev/bin/activate && cat >> $TMPDIR/probe2.py <<'EOF'
print('####')
rng=np.random.default_rng(1)
rows=[]
for i in WC1:
    t,b,_=unit_trials(i); cid=POP.loc[i].CellID
    row=s2[s2.uniqueID==cid]
    if not len(row): continue
    f=t[t.stim_cat=='face'].copy(); fm=f.groupby('face').rate.mean()
    cvs=[]
    for k in range(300):
        # random balanced assignment: within each face, permute its 10 bodies
        f['rb']=f.groupby('face').body.transform(lambda x: rng.permutation(x.values))
        bm=f.groupby('rb').rate.mean(); cvs.append(bm.std()/bm.mean())
    bm=f.groupby('body').rate.mean()
    rows.append((cid,row.body_coefv.iloc[0],np.mean(cvs),np.percentile(cvs,5),np.percentile(cvs,95),bm.std()/bm.mean()))
d=pd.DataFrame(rows,columns=['cell','table_body','shuffled_mean','q05','q95','dandi_body'])
print(d.round(3).to_string()); print('table inside shuffled 5-95%:', ((d.table_body>=d.q05)&(d.table_body<=d.q95)).mean(), 'corr table vs shuffled', np.corrcoef(d.table_body,d.shuffled_mean)[0,1], 'dandi inside', ((d.dandi_body>=d.q05)&(d.dandi_body<=d.q95)).mean())
EOF
python $TMPDIR/probe2.py 2>&1 | sed -n '/####/,$p'
```

```
####
              cell  table_body  shuffled_mean    q05    q95  dandi_body
0    05May2022_138       0.185          0.171  0.112  0.238       0.279
1    05May2022_168       0.107          0.115  0.079  0.156       0.226
2    05May2022_182       0.749          0.594  0.400  0.806       0.458
3    05May2022_186       0.087          0.116  0.076  0.164       0.203
4    05May2022_206       0.080          0.107  0.065  0.145       0.199
5    05May2022_215       0.604          0.716  0.471  0.985       0.869
6    14Mar2022_151       0.267          0.327  0.219  0.465       1.230
7    14Mar2022_154       0.666          0.731  0.518  0.957       1.588
8    14Mar2022_156       0.234          0.352  0.238  0.476       0.442
9    14Mar2022_327       0.632          0.576  0.377  0.819       1.572
10   14Mar2022_328       0.297          0.374  0.242  0.518       0.539
11   14Mar2022_329       0.260          0.245  0.162  0.334       0.442
12   14Mar2022_330       0.241          0.234  0.147  0.333       0.824
13   14Mar2022_331       0.387          0.634  0.406  0.894       1.802
14   14Mar2022_333       0.477          0.460  0.293  0.640       1.431
15   14Mar2022_334       0.497          0.468  0.314  0.645       1.130
16   14Mar2022_336       0.449          0.406  0.257  0.572       0.870
17   14Mar2022_341       0.659          0.616  0.398  0.828       1.908
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
. $TMPDIR/dev/bin/activate && cat >> $TMPDIR/probe2.py <<'EOF'
print('&&&&')
rows=[]
for i in WC1:
    t,b,_=unit_trials(i); cid=POP.loc[i].CellID
    f=t[t.stim_cat=='face']; s=t[t.stim_cat=='sil'].copy(); s['body']=s.stim_name.str.replace('sil_','')
    parsed=f.stim_name.str.extract(r'_(body\d+)$')[0]
    bm=f.groupby('body').rate.mean(); sm_=s.groupby('body').rate.mean()
    j=bm.index.intersection(sm_.index)
    rows.append((cid,(parsed==f.body).mean(), len(j), stats.pearsonr(bm[j],sm_[j])[0]))
d=pd.DataFrame(rows,columns=['cell','body_eq_name','n','r_body_vs_sil'])
print(d.round(3).to_string()); print('mean r', d.r_body_vs_sil.mean(), 'positive', (d.r_body_vs_sil>0).sum())
# shuffle reference: random permutation of sil body labels
EOF
python $TMPDIR/probe2.py 2>&1 | sed -n '/&&&&/,$p'
```

```
&&&&
Traceback (most recent call last):
  File "/tmp/claude-1001/probe2.py", line 73, in <module>
    rows.append((cid,(parsed==f.body).mean(), len(j), stats.pearsonr(bm[j],sm_[j])[0]))
                                                      ^^^^^
NameError: name 'stats' is not defined
```

**Agent calls Bash**

```bash
. $TMPDIR/dev/bin/activate && sed -i "s/^print('&&&&')/print('\&\&\&\&'); from scipy import stats/" $TMPDIR/probe2.py && python $TMPDIR/probe2.py 2>&1 | sed -n '/&&&&/,$p'
```

```
&&&&
              cell  body_eq_name   n  r_body_vs_sil
0    05May2022_138           1.0  10          0.626
1    05May2022_168           1.0  10          0.554
2    05May2022_182           1.0  10         -0.054
3    05May2022_186           1.0  10          0.703
4    05May2022_206           1.0  10          0.562
5    05May2022_215           1.0  10          0.388
6    14Mar2022_151           1.0  10          0.051
7    14Mar2022_154           1.0  10          0.213
8    14Mar2022_156           1.0  10         -0.043
9    14Mar2022_327           1.0  10          0.811
10   14Mar2022_328           1.0  10         -0.065
11   14Mar2022_329           1.0  10          0.142
12   14Mar2022_330           1.0  10          0.423
13   14Mar2022_331           1.0  10          0.058
14   14Mar2022_333           1.0  10          0.502
15   14Mar2022_334           1.0  10          0.120
16   14Mar2022_336           1.0  10         -0.077
17   14Mar2022_341           1.0  10         -0.003
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; . $TMPDIR/dev/bin/activate && python - <<'EOF'
n=open('nb.py').read()
n=n.replace('''    R = np.zeros((len(idx), len(fit.fe_params)))''','''    R = np.zeros((len(idx), len(fit.params)))''')
n=n.replace('''tt_s2 = stats.ttest_rel(s2.face_coefv, s2.body_coefv)
print(f"for reference, the paired t over Table S2's own 35 CVs: t = {tt_s2.statistic:.3f}, p = {tt_s2.pvalue:.1e}")''','''tt_s2 = stats.ttest_rel(s2.face_coefv, s2.body_coefv)
print(f"for reference, the paired t over Table S2's own 35 CVs: t = {tt_s2.statistic:.3f}, p = {tt_s2.pvalue:.1e}")

# %% [markdown]
# The face CVs match Table S2 and the body CVs do not. Two checks of where the difference lies: (1) the body CV
# each cell would have if the body labels carried no information (each face's 10 bodies permuted, 200 times), to
# compare with Table S2's; (2) whether the dandiset's body labels carry the bodies' shape, by correlating each
# cell's mean rate per body on the colored images with its mean rate to the silhouette of the same body.

# %% tags=["claim:fig5c-face-variation-exceeds-body"]
rng = rng_for("fig5c-face-variation-exceeds-body")
rows = []
for i in WC1:
    fm, bm, f = face_body_means(i)
    f = f.copy()
    cvs = []
    for _ in range(200):
        f["rb"] = f.groupby("face").body.transform(lambda x: rng.permutation(x.values))
        sb = f.groupby("rb").rate.mean()
        cvs.append(sb.std() / sb.mean())
    t, _, _ = unit_trials(i)
    s_ = t[t.stim_cat == "sil"].assign(body=lambda d: d.stim_name.str.replace("sil_", "", regex=False)).groupby("body").rate.mean()
    j = bm.index.intersection(s_.index)
    rows.append(dict(cell=POP.loc[i].CellID, body_cv=bm.std() / bm.mean(), shuffled_q05=np.percentile(cvs, 5),
                     shuffled_mean=np.mean(cvs), shuffled_q95=np.percentile(cvs, 95), r_body_vs_silhouette=stats.pearsonr(bm[j], s_[j])[0]))
chk = pd.DataFrame(rows).merge(s2[["cell", "body_coefv"]], on="cell", how="left")
inside = lambda x: ((x >= chk.shuffled_q05) & (x <= chk.shuffled_q95))
print(chk.round(3).to_string())
print(f"Table S2 body CV inside the 5 to 95% range of permuted labels: {int(inside(chk.body_coefv).sum())} of {int(chk.body_coefv.notna().sum())}; "
      f"correlation with the permuted mean r = {np.corrcoef(chk.body_coefv, chk.shuffled_mean)[0, 1]:.2f}")
print(f"dandiset body CV inside that range: {int(inside(chk.body_cv).sum())} of {len(chk)}; above it: {int((chk.body_cv > chk.shuffled_q95).sum())}")
print(f"r of body means (colored) with the same body's silhouette: mean {chk.r_body_vs_silhouette.mean():.3f}, positive in "
      f"{int((chk.r_body_vs_silhouette > 0).sum())} of {len(chk)} (sign test p = {stats.binomtest(int((chk.r_body_vs_silhouette > 0).sum()), len(chk)).pvalue:.4f})")''')
open('nb.py','w').write(n)
EOF
time python $TMPDIR/devrun.py "# %% [markdown]
# ## lmm-face" 2>&1 | grep -v Warn | tail -20
```

```
Wed Dec  9 06:35:55 UTC 2026
  rslt = super().fit(
  rslt = super().fit(
  rslt = super().fit(
  rslt = super().fit(
  rslt = super().fit(
  return -self.score(params, *args) / nobs
  return -self.score(params, *args) / nobs
  rslt = super().fit(
  rslt = super().fit(
  rslt = super().fit(
P(b): 30 cells, 8931 trials, 3 wasps; face F = 2.355 (df 29), p = 5.16e-05; LRT chi2 = 58.60, p = 9.19e-04
   per cell: uncorrected p < 0.05 in 0, BH < 0.05 in 0 of 30
P(c): 30 cells, 8931 trials, 3 wasps; face F = 1.911 (df 29), p = 2.22e-03; LRT chi2 = 55.80, p = 2.00e-03
   per cell: uncorrected p < 0.05 in 1, BH < 0.05 in 0 of 30
P(b) top three (3 cells): distinct top faces 3 of 3; pairwise Spearman from -0.23 to 0.29, all below 0.5: True
   top faces: {'14Mar2022_154': 'face_2019_75', '14Mar2022_341': 'face_2020_465_646_side_edit', '14Mar2022_331': 'face_648_side'}
P(b) all wasp 3 (23 cells): distinct top faces 15 of 23; pairwise Spearman from -0.48 to 0.75, all below 0.5: False
P(c) top three (3 cells): distinct top faces 3 of 3; pairwise Spearman from -0.34 to 0.40, all below 0.5: True
   top faces: {'14Mar2022_154': 'face_2019_75', '14Mar2022_341': 'face_2020_465_646_side_edit', '14Mar2022_331': 'face_648_side'}
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
. $TMPDIR/dev/bin/activate && python - <<'EOF'
import sys; sys.path.insert(0,'.')
import wasp, numpy as np
A=wasp.assets(); f=wasp.open_nwb(A['sub-EXP2-4-5']['asset_id'])
ic=f['acquisition/image_collection']; keys=list(ic.keys())
print(len(keys), [k for k in keys if k.startswith('face_')][:5])
import pickle,os
res=pickle.load(open(os.environ['TMPDIR']+'/cache/res.pkl','rb'))
faces=sorted(res['EXP2_4_5']['trials'].query("stim_cat=='face'").face.unique())
print(len(faces), [ (fc, f'{fc}_body1' in ic, f'{fc}_body2' in ic) for fc in faces][:40])
im=ic[f'{faces[0]}_body1'][:]; print(im.shape, im.dtype, ic[f'{faces[0]}_body1'].attrs.keys())
EOF
```

```
706 ['face_2019_55_body1', 'face_2019_55_body1_random', 'face_2019_55_body2', 'face_2019_55_body2_random', 'face_2019_55_body3']
30 [('face_2019_55', True, True), ('face_2019_61', True, True), ('face_2019_61_2019_VA1_edit', True, True), ('face_2019_75', True, True), ('face_2019_75_2020_461_edit', True, True), ('face_2019_VA1', True, True), ('face_2020_446', True, True), ('face_2020_448', True, True), ('face_2020_448_edit', True, True), ('face_2020_458', True, True), ('face_2020_458_2020_448_edit', True, True), ('face_2020_460', True, True), ('face_2020_461', True, True), ('face_2020_462', True, True), ('face_2020_463', True, True), ('face_2020_463_460_edit', True, True), ('face_2020_463_646_side_edit', True, True), ('face_2020_463_edit', True, True), ('face_2020_465_646_side_edit', True, True), ('face_318', True, True), ('face_318_edit', True, True), ('face_645_side', True, True), ('face_646_side', True, True), ('face_646_side_edit', True, True), ('face_648_side', True, True), ('face_648_side_2020_460_edit', True, True), ('face_648_side_649_edit', True, True), ('face_649_side', True, True), ('face_649_side_edit', True, True), ('face_b', True, True)]
(324, 504, 3) uint8 <KeysViewHDF5 ['description', 'namespace', 'neurodata_type', 'object_id', 'resolution']>
```

**Agent calls Bash**

```bash
cat >> wasp.py <<'EOF'


def face_images(asset_id, faces, body="body1"):
    """The front wasp images of the faces given, all on one body, from a file's image_collection."""
    f = open_nwb(asset_id)
    ic = f["acquisition/image_collection"]
    out = np.stack([ic[f"{fc}_{body}"][:] for fc in faces])
    f.close()
    return out


def face_pattern_features(images, rng, k=3):
    """Face pattern features standing in for the paper's patternize analysis (Tumulty et al.), an assumption.

    The faces sit at one standard position on the same body, so the face region is the set of pixels that differ
    between the images. The region's pixel colors are clustered by k-means (k = 3: the yellow, brown and black of
    the faces, Methods "Stimulus set 1 wasp images") and each face becomes a one-hot raster of the clusters;
    (ii) uses the raw RGB values of the region in place of the clusters.
    """
    from scipy.cluster.vq import kmeans2
    x = images.astype(float).reshape(len(images), -1, 3)
    region = (x.std(axis=0).sum(axis=1) > 0)
    pix = x[:, region, :]
    centroids, labels = kmeans2(pix.reshape(-1, 3), k, seed=rng, minit="++")
    labels = labels.reshape(len(images), -1)
    onehot = np.concatenate([(labels == c).astype(float) for c in range(k)], axis=1)
    return {"i": onehot, "ii": pix.reshape(len(images), -1)}, int(region.sum()), centroids


def pca_scores(m, scale=False):
    """R's prcomp(m, center = TRUE, scale. = scale): scores and the proportion of variance of each PC."""
    x = m - m.mean(axis=0)
    if scale:
        sd = x.std(axis=0, ddof=1)
        x = x[:, sd > 0] / sd[sd > 0]
    u, s, vt = np.linalg.svd(x, full_matrices=False)
    var = s ** 2 / np.sum(s ** 2)
    return u * s, var


def n_pcs(var, level=0.75):
    """Number of PCs whose cumulative proportion of variance first exceeds the level."""
    return int(np.searchsorted(np.cumsum(var), level, side="right") + 1)


def distances(scores):
    d = scores[:, None, :] - scores[None, :, :]
    return np.sqrt((d ** 2).sum(axis=2))
EOF
cat >> nb.py <<'EOF'

# %% [markdown]
# ## Face pattern space (for fig5e, fig5f and the Mantel claims)
#
# The paper's facial pattern PCA (patternize, following Tumulty et al.) and its distance matrix (Data S5) are not
# available. As an assumption, the face images in the dandiset are reduced to pattern rasters (helper
# `face_pattern_features`: the pixels that differ between faces, clustered into k = 3 colors, one-hot) and to raw
# RGB values as a variant; PCA (centred), Euclidean distances between faces over all PCs.

# %%
faces30 = sorted(RES["EXP2_4_5"]["trials"].query("stim_cat == 'face'").face.unique())
imgs = wasp.face_images(files["sub-EXP2-4-5"]["asset_id"], faces30)
feats, n_region, centroids = wasp.face_pattern_features(imgs, rng_for("fig5e-neural-face-dimensionality"))
print(f"faces {len(faces30)}; image {imgs.shape[1:]}; face region {n_region} pixels; color clusters (RGB):", np.round(centroids).tolist())
FACE_D, FACE_NPC = {}, {}
for name, X in feats.items():
    sc, var = wasp.pca_scores(X)
    FACE_D[name] = wasp.distances(sc)
    FACE_NPC[name] = wasp.n_pcs(var)
    print(f"face features ({name}): PCs to exceed 75% of variance {FACE_NPC[name]}; first five PCs {np.round(var[:5], 3).tolist()}")


def neural_matrix(cells, p_reading, cat="face"):
    """30 faces x cells: mean z-scored peak rate (Z(a): z over the cell's trials of the category) per face."""
    cols = []
    for i in cells:
        t, b, _ = unit_trials(i)
        m = (t.stim_cat == cat).values
        w = wasp.peak_window(b, m, p_reading)
        pr = wasp.window_rate(b, w)[m]
        z = (pr - pr.mean()) / pr.std(ddof=1) if pr.std() > 0 else pr * 0
        face = t[m].face.str.replace("_random", "", regex=False).values
        cols.append(pd.Series(z).groupby(face).mean().reindex(faces30).values)
    return np.column_stack(cols)


def neural_d(M, scale, pcs):
    sc, var = wasp.pca_scores(M, scale)
    k = {"all": sc.shape[1], "75": wasp.n_pcs(var), "3": 3}[pcs]
    return wasp.distances(sc[:, :k]), wasp.n_pcs(var), var

# %% [markdown]
# ## fig5e-neural-face-dimensionality
#
# > The neural PC space of the 35 wasp cells and the facial pattern PC space of the 30 faces have similar
# > dimensionality, each needing 9 to 10 PCs to explain more than 75% of the variance.

# %% tags=["claim:fig5e-neural-face-dimensionality"]
NEUR = {p: neural_matrix(WC1, p) for p in "bc"}
for p in "bc":
    for scale in (False, True):
        sc, var = wasp.pca_scores(NEUR[p], scale)
        print(f"P({p}), {'scaled' if scale else 'unscaled'}: {NEUR[p].shape[1]} cells; neural PCs to exceed 75%: {wasp.n_pcs(var)}; "
              f"cumulative at 9 and 10 PCs {np.cumsum(var)[8]:.3f}, {np.cumsum(var)[9]:.3f}")
print("face pattern PCs to exceed 75%:", FACE_NPC)

# %% [markdown]
# ## fig5f-mantel-neural-face
#
# > Distances between faces in neural PC space and in facial pattern PC space are significantly correlated.
#
# Mantel test (ade4's mantel.rtest: Pearson r, one-sided, 100,000 permutations) under every reading: peak window
# P(b), P(c); neural PCA unscaled or scaled; PCs used all, those reaching 75%, the first 3; face features (i), (ii).

# %% tags=["claim:fig5f-mantel-neural-face"]
NPERM = 100_000
rows = []
for p in "bc":
    for scale in (False, True):
        for pcs in ("all", "75", "3"):
            dn, _, _ = neural_d(NEUR[p], scale, pcs)
            for fname in ("i", "ii"):
                r_, p_ = wasp.mantel(dn, FACE_D[fname], NPERM, rng_for("fig5f-mantel-neural-face"))
                rows.append(dict(P=p, scaled=scale, pcs=pcs, face=fname, R=r_, p=p_))
f5f = pd.DataFrame(rows)
print(f5f.round(4).to_string())
dn, _, _ = neural_d(NEUR["b"], False, "all")
print("seed check, P(b) unscaled all PCs, face (i):",
      [round(wasp.mantel(dn, FACE_D["i"], NPERM, rng_for("fig5f-mantel-neural-face", 0, off))[1], 5) for off in SEED_OFFSETS])
EOF
. $TMPDIR/dev/bin/activate && time python $TMPDIR/devrun.py "# %% [markdown]
# ## Face pattern space" 2>&1 | grep -v Warn | tail -40
```

```
rslt = super().fit(
  return -self.score(params, *args) / nobs
  return -self.score(params, *args) / nobs
  rslt = super().fit(
  rslt = super().fit(
  rslt = super().fit(
faces 30; image (324, 504, 3); face region 5852 pixels; color clusters (RGB): [[3.0, 2.0, 1.0], [194.0, 162.0, 0.0], [110.0, 53.0, 26.0]]
face features (i): PCs to exceed 75% of variance 9; first five PCs [0.321, 0.104, 0.096, 0.051, 0.047]
face features (ii): PCs to exceed 75% of variance 8; first five PCs [0.264, 0.157, 0.098, 0.066, 0.057]
P(b), unscaled: 30 cells; neural PCs to exceed 75%: 10; cumulative at 9 and 10 PCs 0.746, 0.790
P(b), scaled: 30 cells; neural PCs to exceed 75%: 10; cumulative at 9 and 10 PCs 0.740, 0.782
P(c), unscaled: 30 cells; neural PCs to exceed 75%: 10; cumulative at 9 and 10 PCs 0.735, 0.778
P(c), scaled: 30 cells; neural PCs to exceed 75%: 10; cumulative at 9 and 10 PCs 0.726, 0.765
face pattern PCs to exceed 75%: {'i': 9, 'ii': 8}
    P  scaled  pcs face       R       p
0   b   False  all    i  0.0557  0.2585
1   b   False  all   ii -0.0821  0.7718
2   b   False   75    i  0.0709  0.2101
3   b   False   75   ii -0.0716  0.7423
4   b   False    3    i  0.0361  0.3112
[... 25 more lines not kept]
```

**Agent calls Bash**

```bash
cat >> nb.py <<'EOF'

# %% [markdown]
# ## figs9-mantel-single-wasps
#
# > The neural to facial pattern correlation holds within each of two single animals with enough wasp cells.
#
# As fig5f (P(b), unscaled, all PCs; face features (i), (ii) as a variant), on the wasp cells of wasp 3
# (14Mar2022) and of wasp 4 (05May2022) alone.

# %% tags=["claim:figs9-mantel-single-wasps"]
def mantel_cells(cells, claim, cat="face", p="b"):
    M = neural_matrix(cells, p, cat)
    dn, npc, _ = neural_d(M, False, "all")
    out = {}
    for fname in ("i", "ii"):
        out[fname] = wasp.mantel(dn, FACE_D[fname], NPERM, rng_for(claim))
    return len(cells), out


for wasp_no, date in [(3, "14Mar2022"), (4, "05May2022")]:
    cells = [i for i in WC1 if POP.loc[i].date == date]
    n, out = mantel_cells(cells, "figs9-mantel-single-wasps")
    print(f"wasp {wasp_no} ({date}): wasp cells {n}; Mantel (i) R = {out['i'][0]:.3f}, p = {out['i'][1]:.4f}; (ii) R = {out['ii'][0]:.3f}, p = {out['ii'][1]:.4f}")

# %% [markdown]
# ## scramble-mantel-null
#
# > When peak responses to the matched scrambles replace those to the front wasp images, the correlation with
# > facial pattern space disappears.
#
# Each face's value is the mean z-scored peak rate to the scrambles of its 10 face and body images.

# %% tags=["claim:scramble-mantel-null"]
n, out = mantel_cells(WC1, "scramble-mantel-null", cat="scramble")
print(f"set 1 wasp cells {n}; scrambles: Mantel (i) R = {out['i'][0]:.3f}, p = {out['i'][1]:.4f}; (ii) R = {out['ii'][0]:.3f}, p = {out['ii'][1]:.4f}")

# %% [markdown]
# ## mb-mantel-null
#
# > Front wasp selective units of the mushroom bodies show no relationship between neural and facial pattern
# > distance, at SI 0.33 (11 units) or at a relaxed SI 0.24 (26 units).

# %% tags=["claim:mb-mantel-null"]
for thr in (0.33, 0.24):
    cells = list(POP[set1 & (POP.est_neuropil == "MB") & (fw1 > thr)].index)
    n, out = mantel_cells(cells, "mb-mantel-null")
    print(f"MB units with front wasp SI > {thr}: {n}; Mantel (i) R = {out['i'][0]:.3f}, p = {out['i'][1]:.4f}; (ii) R = {out['ii'][0]:.3f}, p = {out['ii'][1]:.4f}")

# %% [markdown]
# ## lp-relaxed-cutoff-mantel
#
# > In the lateral protocerebrum the correlation with facial pattern space holds with a relaxed cutoff and with all
# > 239 units with front wasp SI above 0 (R = 0.28), as with the 35 wasp cells.

# %% tags=["claim:lp-relaxed-cutoff-mantel"]
for thr in (0.0, 0.24):
    cells = list(POP[set1 & (POP.est_neuropil == LP) & (fw1 > thr)].index)
    n, out = mantel_cells(cells, "lp-relaxed-cutoff-mantel")
    print(f"LP units with front wasp SI > {thr}: {n}; Mantel (i) R = {out['i'][0]:.3f}, p = {out['i'][1]:.4f}; (ii) R = {out['ii'][0]:.3f}, p = {out['ii'][1]:.4f}")

# %% [markdown]
# ## Summary
#
# | Claim | Outcome |
# |---|---|
# | data-s1-unit-link | reproduced |
# | methods-unit-counts | blocked: metadata insufficient |
# | fig1-example-units | reproduced |
# | fig2a-positive-si | blocked: metadata insufficient |
# | fig2a-selective-units | blocked: metadata insufficient |
# | fig2a-other-categories-near-zero | reproduced |
# | figs3b-little-overlap | blocked: metadata insufficient |
# | fig2b-body-context-unit | reproduced |
# | figs4-body-context-population | not reproduced |
# | fig2g-localization-set1 | partially reproduced |
# | wasp-cell-count | blocked: metadata insufficient |
# | figs5-tip-of-shank | not reproduced |
# | fig3c-silhouette-coselective, fig3c-side-silhouette-few, fig3c-front-only, fig3c-scramble-coselective, fig3c-silhouette-and-scramble | blocked: metadata insufficient |
# | fig3d-silhouette-si-correlation | reproduced |
# | fig3e-scramble-si-correlation | reproduced |
# | scramble-coselective-also-silhouette | reproduced |
# | fig4a-strongest-trial-colored | not reproduced |
# | fig4a-variance-wasp-higher | not reproduced |
# | fig4b-cv-wasp-vs-silhouette | partially reproduced |
# | figs3a-silhouette-selective-broad | partially reproduced |
# | figs6b-scramble-lateral | not reproduced |
# | fig4c-scramble-not-size-color | reproduced |
# | fig4d-scramble-si-declines | reproduced |
# | fig4f-scramble-u-shape | blocked: metadata insufficient |
# | fig5c-face-variation-exceeds-body | not reproduced |
# | fig5b-ftest-face-vs-body | not reproduced |
# | face-cv-subsampled | not reproduced |
# | si-positive-units-face-variation | not reproduced |
# | lmm-face-population | reproduced |
# | fig5d-idiosyncratic-preferences | reproduced |
# | fig5e-neural-face-dimensionality | reproduced (assumed) |
# | fig5f-mantel-neural-face | not reproduced (assumed) |
# | figs9-mantel-single-wasps | not reproduced (assumed) |
# | scramble-mantel-null | reproduced (assumed) |
# | mb-mantel-null | reproduced (assumed) |
# | lp-relaxed-cutoff-mantel | not reproduced (assumed) |
# | fig6-set3-face-discrimination, fig6-region-tuning-examples, figs10-top-faces-across-bodies, set3-pigment-proportion-null, set4-pigment-location | blocked: metadata insufficient |
#
# A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the
# differences from the paper's method.
#
# How the analysis differs from the paper's: the visually responsive units, their neuropil and depth come from the
# preprint's tables (the dandiset records none of them), matched to the dandiset's units by their published SI;
# 30 of the 35 set 1 wasp cells are found, so the set 1 wasp cell claims rest on 30 cells. Sets 3 and 4 could not be
# analysed. The face pattern space is a stand-in for the paper's patternize analysis. Mixed models use
# statsmodels (Wald and likelihood ratio tests in place of lme4 with Satterthwaite df), and the GAM uses unpenalized
# regression splines in place of mgcv.
#
# Found about the dataset: the units tables hold only spike times of every sorted cluster, with ids that are not
# the paper's cluster numbers, no visual-responsiveness flag and no channel or position; session EXP2_4_18 has
# all of its stimulus onsets at the end of the recording; in EXP3_0_Pfus_11 the spikes end about 700 s before the
# last stimulus; the set 4 files describe their trials as stimulus set 3; one set 1 recording of the paper
# (08Mar2022) is not in the dandiset; head-only faces are in four recordings where the Methods describe one.

# %%
print(f"notebook run time {(time.time() - t_start) / 60:.1f} min")
EOF
. $TMPDIR/dev/bin/activate && time python $TMPDIR/devrun.py "# %% [markdown]
# ## figs9-mantel" 2>&1 | grep -v "Warn\|rslt\|return -self" | tail -20; date -u
```

```
wasp 3 (14Mar2022): wasp cells 23; Mantel (i) R = 0.040, p = 0.3169; (ii) R = -0.093, p = 0.8103
wasp 4 (05May2022): wasp cells 6; Mantel (i) R = 0.060, p = 0.2393; (ii) R = 0.021, p = 0.3967
Traceback (most recent call last):
  File "/tmp/claude-1001/devrun.py", line 25, in <module>
    exec(compile(src[a:], 'nb', 'exec'), g)
    ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "nb", line 33, in <module>
  File "nb", line 12, in mantel_cells
  File "nb", line 1078, in neural_d
  File "entries/jernigan-2026/wasp.py", line 368, in pca_scores
    u, s, vt = np.linalg.svd(x, full_matrices=False)
               ~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/claude-1001/dev/lib/python3.13/site-packages/numpy/linalg/_linalg.py", line 1840, in svd
    u, s, vh = gufunc(a, signature=signature)
               ~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/claude-1001/dev/lib/python3.13/site-packages/numpy/linalg/_linalg.py", line 153, in _raise_linalgerror_svd_nonconvergence
    raise LinAlgError("SVD did not converge")
numpy.linalg.LinAlgError: SVD did not converge

real	2m36.234s
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
. $TMPDIR/dev/bin/activate && python - <<'EOF'
import pickle,os
res=pickle.load(open(os.environ['TMPDIR']+'/cache/res.pkl','rb'))
for sid in ['EXP2_4_3','EXP2_4_5','EXP2_4_10']:
    t=res[sid]['trials']; s=t[t.stim_cat=='scramble']; f=t[t.stim_cat=='face']
    sf=set(s.face.str.replace('_random','',regex=False)); ff=set(f.face)
    print(sid, len(sf), sorted(sf-ff), sorted(ff-sf))
EOF
```

```
EXP2_4_3 30 ['face_659_side_edit'] ['face_649_side_edit']
EXP2_4_5 30 ['face_659_side_edit'] ['face_649_side_edit']
EXP2_4_10 30 ['face_659_side_edit'] ['face_649_side_edit']
```

**Agent**

A small labelling inconsistency: scramble trials name a face "face_659_side_edit" where the front wasp trials have "face_649_side_edit". Mapping it, with a finding cell.

**Agent calls Bash**

```bash
. $TMPDIR/dev/bin/activate && python - <<'EOF'
n=open('nb.py').read()
n=n.replace('''        face = t[m].face.str.replace("_random", "", regex=False).values''','''        # scramble trials name face_649_side_edit "face_659_side_edit" (cell finding-scramble-face-label)
        face = t[m].face.str.replace("_random", "", regex=False).replace("face_659_side_edit", "face_649_side_edit").values''')
n=n.replace('''# %% [markdown]
# ## figs9-mantel-single-wasps''','''# %% tags=["finding-scramble-face-label"]
t = RES["EXP2_4_5"]["trials"]
print("faces of the scramble trials not among the front wasp faces:",
      sorted(set(t[t.stim_cat == "scramble"].face.str.replace("_random", "", regex=False)) - set(t[t.stim_cat == "face"].face)),
      "| front wasp faces without a scramble of that name:",
      sorted(set(t[t.stim_cat == "face"].face) - set(t[t.stim_cat == "scramble"].face.str.replace("_random", "", regex=False))))
print("sessions with the same mismatch:", [sid for sid, r in RES.items() if r["set"] == 1 and
      "face_659_side_edit_random" in set(r["trials"].face)])

# %% [markdown]
# ## figs9-mantel-single-wasps''')
open('nb.py','w').write(n)
EOF
time python $TMPDIR/devrun.py "# %% tags=[\"finding-scramble-face-label\"]" 2>&1 | grep -v "Warn\|rslt\|return -self" | tail -20; date -u
```

```
faces of the scramble trials not among the front wasp faces: ['face_659_side_edit'] | front wasp faces without a scramble of that name: ['face_649_side_edit']
sessions with the same mismatch: ['EXP2_4_18', 'EXP2_4_5', 'EXP2_4_19', 'EXP2_4_12', 'EXP2_4_7', 'EXP2_4_1', 'EXP2_4_20', 'EXP2_4_14', 'EXP2_4_6', 'EXP2_4_4', 'EXP2_4_15', 'EXP2_4_3', 'EXP2_4_9', 'EXP2_4_16', 'EXP2_4_10', 'EXP2_4_11', 'EXP2_4_17']
wasp 3 (14Mar2022): wasp cells 23; Mantel (i) R = 0.040, p = 0.3169; (ii) R = -0.093, p = 0.8103
wasp 4 (05May2022): wasp cells 6; Mantel (i) R = 0.060, p = 0.2393; (ii) R = 0.021, p = 0.3967
set 1 wasp cells 30; scrambles: Mantel (i) R = 0.075, p = 0.2168; (ii) R = 0.033, p = 0.3722
MB units with front wasp SI > 0.33: 11; Mantel (i) R = 0.110, p = 0.1380; (ii) R = 0.131, p = 0.1377
MB units with front wasp SI > 0.24: 20; Mantel (i) R = 0.103, p = 0.1520; (ii) R = 0.050, p = 0.3144
LP units with front wasp SI > 0.0: 227; Mantel (i) R = 0.059, p = 0.2487; (ii) R = -0.024, p = 0.5802
LP units with front wasp SI > 0.24: 47; Mantel (i) R = 0.062, p = 0.2417; (ii) R = -0.042, p = 0.6134
notebook run time 3.1 min

real	3m6.679s
user	3m31.997s
sys	0m0.669s
Wed Dec  9 06:46:35 UTC 2026
```

**Agent calls Bash**

```bash
. $TMPDIR/dev/bin/activate && python - <<'EOF'
n=open('nb.py').read()
n=n.replace('''def mantel_cells(cells, claim, cat="face", p="b"):
    M = neural_matrix(cells, p, cat)
    dn, npc, _ = neural_d(M, False, "all")
    out = {}
    for fname in ("i", "ii"):
        out[fname] = wasp.mantel(dn, FACE_D[fname], NPERM, rng_for(claim))
    return len(cells), out''','''def mantel_cells(cells, claim, cat="face", p="b"):
    M = neural_matrix(cells, p, cat)
    dn, npc, _ = neural_d(M, False, "all")
    out = {}
    for fname in ("i", "ii"):
        out[fname] = wasp.mantel(dn, FACE_D[fname], NPERM, rng_for(claim))
    seeds = [round(wasp.mantel(dn, FACE_D["i"], NPERM, rng_for(claim, 0, off))[1], 4) for off in SEED_OFFSETS[1:]]
    print(f"   p under seeds +1000 to +4000, face features (i): {seeds}")
    return len(cells), out''')
n=n.replace('''def neural_matrix(cells, p_reading, cat="face"):''','''print("k-means seed check (seed offsets 0 to 4000): face (i) PCs to 75% and pattern distance correlation with the seed 0 distances:")
for off in SEED_OFFSETS:
    f_, _, _ = wasp.face_pattern_features(imgs, rng_for("fig5e-neural-face-dimensionality", 0, off))
    sc_, var_ = wasp.pca_scores(f_["i"])
    d_ = wasp.distances(sc_)
    iu = np.triu_indices(30, 1)
    print(f"   offset {off}: PCs {wasp.n_pcs(var_)}, r with seed 0 distances {np.corrcoef(d_[iu], FACE_D['i'][iu])[0, 1]:.3f}")


def neural_matrix(cells, p_reading, cat="face"):''')
open('nb.py','w').write(n)
EOF
grep -n "k-means seed" nb.py | head -2; date -u
```

```
1063:print("k-means seed check (seed offsets 0 to 4000): face (i) PCs to 75% and pattern distance correlation with the seed 0 distances:")
Wed Dec  9 06:47:06 UTC 2026
```

**Agent calls Bash**

```bash
sed -i 's/^# | figs4-body-context-population | not reproduced |/# | figs4-body-context-population | partially reproduced |/' entries/jernigan-2026/nb.py 2>/dev/null || sed -i 's/^# | figs4-body-context-population | not reproduced |/# | figs4-body-context-population | partially reproduced |/' nb.py; grep -n "figs4-body-context-population |" nb.py; python -c "
import json;nb=json.load(open('entries/fouke-2025/reproduce_fouke_2025.ipynb'))
for c in nb['cells'][:4]: print(c['cell_type'], c.get('metadata'), ''.join(c['source'])[:600]); print('---')
print(nb['metadata'])" 2>/dev/null || (cd  && python -c "
import json;nb=json.load(open('entries/fouke-2025/reproduce_fouke_2025.ipynb'))
for c in nb['cells'][:4]: print(c['cell_type'], c.get('metadata'), ''.join(c['source'])[:600]); print('---')
print(nb['metadata'])"); sed -n 1,80p tools/entry.py
```

```
24:# | fig2b-body-context-unit, figs4-body-context-population | tested |
1214:# | figs4-body-context-population | partially reproduced |
markdown {} # Reproducing Fouke et al. (2025) from dandiset 001453

**Paper.** Fouke KE, He Z, Loring MD, Naumann EA (2025). Neural circuits underlying divergent
visuomotor strategies of zebrafish and *Danionella cerebrum*. *Current Biology*.
[doi:10.1016/j.cub.2025.04.027](https://doi.org/10.1016/j.cub.2025.04.027). This attempt used the
full text of the accepted author manuscript in PubMed Central (PMC12218792); the version of record
is not open access.

**Dandiset.** [DANDI:001453](https://dandiarchive.org/dandiset/001453/0.250518.1950), version
0.250518.1950. The paper cites no DANDI version (its data
---
code {} import time
import warnings

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import statsmodels.api as sm
[... 111 more lines not kept]
```

**Agent calls Bash**

```bash
. $TMPDIR/dev/bin/activate && uv pip install -q jupytext nbformat pyyaml jsonschema 2>&1 | tail -1; jupytext --to ipynb --output reproduce_jernigan_2026.ipynb nb.py >/dev/null && python - <<'EOF'
import json
nb=json.load(open('reproduce_jernigan_2026.ipynb'))
tags=[c['metadata'].get('tags') for c in nb['cells'] if c['metadata'].get('tags')]
print(len(nb['cells']), tags)
nb['metadata']={'kernelspec': {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'}}
for c in nb['cells']:
    c['metadata']={k:v for k,v in c['metadata'].items() if k=='tags'}
json.dump(nb,open('reproduce_jernigan_2026.ipynb','w'),indent=1)
EOF
cat > requirements.in <<'EOF'
h5py
matplotlib
numpy
pandas
patsy
remfile
requests
scipy
statsmodels
EOF
cat > entry.yaml <<'EOF'
schema_version: 1
name: jernigan-2026
type: reproduction
title: Wasp cells and facial recognition in Polistes fuscatus (Jernigan et al. 2026)
description: Tests the findings of Jernigan, Freiwald and Sheehan (2026) on dandiset 000578, which holds
  silicon probe recordings from 31 Polistes fuscatus wasps shown four stimulus sets. The units are linked to
  the preprint's per-unit tables by their selectivity indices, since the files mark no unit as visually
  responsive and give no unit position. Stimulus sets 1 and 2 are analysed; the claims on sets 3 and 4 are
  blocked.
license: Apache-2.0
notebooks:
- path: reproduce_jernigan_2026.ipynb
  title: Reproducing Jernigan et al. (2026) from dandiset 000578
  runtime_minutes: 10
helpers:
- wasp.py
related:
- id: dandi:000578/0.261027.1550
  relation: uses_data
- id: doi:10.1016/j.cell.2026.10.052
  relation: reproduces
EOF
rm nb.py; ls; cd ../.. && python tools/entry.py lock entries/jernigan-2026 2>&1 | tail -5
```

```
90 [['sanity'], ['finding-onsets-collapsed'], ['finding-set4-description'], ['finding-spikes-end-early'], ['claim:data-s1-unit-link'], ['claim:methods-unit-counts'], ['claim:fig1-example-units'], ['claim:fig2a-other-categories-near-zero'], ['claim:fig2b-body-context-unit'], ['claim:figs4-body-context-population'], ['claim:fig2g-localization-set1'], ['claim:figs5-tip-of-shank'], ['claim:fig3d-silhouette-si-correlation'], ['claim:fig3e-scramble-si-correlation'], ['claim:scramble-coselective-also-silhouette'], ['claim:fig4a-strongest-trial-colored'], ['claim:fig4a-variance-wasp-higher'], ['claim:fig4b-cv-wasp-vs-silhouette'], ['claim:figs3a-silhouette-selective-broad'], ['claim:figs6b-scramble-lateral'], ['claim:fig4c-scramble-not-size-color'], ['claim:fig4d-scramble-si-declines'], ['claim:fig5c-face-variation-exceeds-body'], ['claim:fig5c-face-variation-exceeds-body'], ['claim:fig5b-ftest-face-vs-body'], ['claim:face-cv-subsampled'], ['claim:si-positive-units-face-variation'], ['claim:lmm-face-population'], ['claim:fig5d-idiosyncratic-preferences'], ['claim:fig5e-neural-face-dimensionality'], ['claim:fig5f-mantel-neural-face'], ['finding-scramble-face-label'], ['claim:figs9-mantel-single-wasps'], ['claim:scramble-mantel-null'], ['claim:mb-mantel-null'], ['claim:lp-relaxed-cutoff-mantel']]
__pycache__
entry.yaml
inputs
reproduce_jernigan_2026.ipynb
requirements.in
wasp.py
wrote jernigan-2026/requirements.lock.txt (Python 3.13, with hashes)
```

**Agent**

Entry locked. Running the check and a clean full run to get the executed outputs, then I'll write the Result conclusions against them.

**Agent calls Bash**

```bash
rm -rf entries/jernigan-2026/__pycache__; . $TMPDIR/dev/bin/activate; time python tools/entry.py all entries/jernigan-2026 2>&1 | tail -15
```

```
Installed kernelspec registry-jernigan-2026 in executed/jernigan-2026/.venv/share/jupyter/kernels/registry-jernigan-2026
0 error(s)
pass  reproduce_jernigan_2026.ipynb  (438 s)

real	7m33.104s
user	4m35.998s
sys	0m4.829s
```

**Agent**

Clean run passed in 7.3 minutes. Reading the executed outputs.

**Agent calls Bash**

```bash
date -u; . $TMPDIR/dev/bin/activate; python - <<'EOF' > $TMPDIR/out.txt
import json
nb=json.load(open('executed/jernigan-2026/reproduce_jernigan_2026.ipynb'))
for k,c in enumerate(nb['cells']):
    if c['cell_type']!='code': continue
    tags=c['metadata'].get('tags',[])
    txt=''.join(''.join(o.get('text','')) for o in c.get('outputs',[]) if o.get('output_type')=='stream' and o.get('name')=='stdout')
    print(f'#### cell {k} {tags}'); print(txt[:6000])
EOF
wc -l $TMPDIR/out.txt; grep -n "####" $TMPDIR/out.txt | head -80
```

```
Wed Dec  9 06:55:05 UTC 2026
481 /tmp/claude-1001/out.txt
1:#### cell 1 []
3:#### cell 3 ['sanity']
39:#### cell 5 ['finding-onsets-collapsed']
44:#### cell 6 ['finding-set4-description']
50:#### cell 8 []
73:#### cell 10 []
96:#### cell 11 ['finding-spikes-end-early']
101:#### cell 13 ['claim:data-s1-unit-link']
149:#### cell 14 []
152:#### cell 16 []
156:#### cell 18 ['claim:methods-unit-counts']
164:#### cell 20 []
168:#### cell 22 ['claim:fig1-example-units']
182:#### cell 24 []
187:#### cell 26 ['claim:fig2a-other-categories-near-zero']
214:#### cell 28 ['claim:fig2b-body-context-unit']
219:#### cell 30 ['claim:figs4-body-context-population']
229:#### cell 32 ['claim:fig2g-localization-set1']
[... 29 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 96,300p $TMPDIR/out.txt
```

```
#### cell 11 ['finding-spikes-end-early']
sub-EXP3-0-Pfus-11 | last onset 5026.3 s | last spike of any unit 4328.9 s | trials after the last spike 499 of 3568
sub-EXP3-0-Pfus-10 | last onset 5026.8 s | last spike of any unit 5010.1 s | trials after the last spike 12 of 3568
sub-EXP3-0-Pfus-12 | last onset 5027.0 s | last spike of any unit 5049.4 s | trials after the last spike 0 of 3568

#### cell 13 ['claim:data-s1-unit-link']
    set        date    session  table_units  max_table_unit  units_in_file
0     1   01Feb2023  EXP2_4_18           10             884          708.0
1     1   05May2022   EXP2_4_5          100             239          194.0
2     1   06Feb2023  EXP2_4_19           14             356          294.0
3     1   07Dec2022  EXP2_4_12           95             239          213.0
4     1  07June2022   EXP2_4_7           39             544          404.0
5     1   07Mar2022   EXP2_4_1           24             292          222.0
6     1   08Feb2023  EXP2_4_20            5             333          282.0
7     1   08Mar2022        NaN            9             369            NaN
8     1   09Jan2023  EXP2_4_14           78             207          171.0
9     1   10May2022   EXP2_4_6           46             132          122.0
10    1   12Apr2022   EXP2_4_4           28             161          146.0
11    1   12Jan2023  EXP2_4_15           66             337          296.0
12    1   14Mar2022   EXP2_4_3           36             412          355.0
[... 185 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 300,481p $TMPDIR/out.txt
```

```
#### cell 54 ['claim:figs6b-scramble-lateral']
S(a): scramble selective 37, in LP 23 (62.2%; front wasp selective in LP 71.4%); share of LP units selective for scramble 8.5%, for front wasp 11.0% (relative difference 23%); shape selective in LP 1
   scramble selective by neuropil: {'CB': 23, 'MB': 9, 'Medulla': 2, 'Med_CB': 2, 'Ped': 1}
S(b): scramble selective 24, in LP 14 (58.3%; front wasp selective in LP 82.8%); share of LP units selective for scramble 5.1%, for front wasp 8.8% (relative difference 42%); shape selective in LP 1
   scramble selective by neuropil: {'CB': 14, 'MB': 7, 'Medulla': 1, 'Ped': 1, 'Med_CB': 1}
S(c): scramble selective 15, in LP 8 (53.3%; front wasp selective in LP 80.0%); share of LP units selective for scramble 2.9%, for front wasp 5.9% (relative difference 50%); shape selective in LP 1
   scramble selective by neuropil: {'CB': 8, 'MB': 5, 'Ped': 1, 'Med_CB': 1}

#### cell 56 ['claim:fig4c-scramble-not-size-color']
set 1 wasp cells 30 (bodies per cell [np.int64(10)]); r from -0.52 to 0.50, median -0.05; p < 0.05 uncorrected 0, after BH 0
r against the residual from the 1:1 SI line: r = -0.037, p = 0.848

#### cell 58 ['claim:fig4d-scramble-si-declines']
bins without spikes (SI undefined, dropped): 326 of 2430
mean SI per 40 ms bin (first 8 bins and last bin):
cat    face  scramble    sil
t                           
0.02  0.475    -0.036  0.433
0.06  0.602     0.359  0.690
0.10  0.364     0.251  0.704
[... 161 more lines not kept]
```

**Agent**

Outputs match the development runs. Writing the Result conclusions into the notebook.

**Agent calls Bash**

```bash
. $TMPDIR/dev/bin/activate && cat > $TMPDIR/results.py <<'EOF'
import json, nbformat
P='entries/jernigan-2026/reproduce_jernigan_2026.ipynb'
nb=nbformat.read(P, as_version=4)
R={
"data-s1-unit-link": "**Result: reproduced.** The table's unit numbers run past the files' unit counts in 20 sessions, so units are matched by their SI values. Of the 1105 table units, 1031 are found (set 1 753 of 794, 94.8%; set 2 278 of 311, 89.4%); of the set 1 units not found, 9 are from a recording not in the dandiset (08Mar2022) and 10 from EXP2_4_18, whose onsets are collapsed. Under reading S(a), front wasp SI agrees within 0.05 for 748 of 753 set 1 units (99.3%) and 277 of 278 set 2 units (99.6%), median difference 0.0000 and 0.0022; S(b) and S(c) agree for 51% to 87%, so S(a) is the reading the table used. Five of the table's 35 set 1 Wasp_cell units are not found at the 0.05 threshold.",
"methods-unit-counts": "**Result: blocked (metadata insufficient).** The wasp counts match: 31 files, 17 with set 1, 3 with set 2, 7 with set 3 and 4 with set 4. The files hold every sorted cluster (4673, 610, 1908 and 881 units per set) and mark none as visually responsive. Under reading U(b), the preprint tables give 794 set 1 units, of which 785 are from recordings in the dandiset, and 311 set 2 units; sets 3 and 4 have no table, so their counts and the total cannot be formed.",
"fig1-example-units": "**Result: reproduced.** All three units are found (front wasp SI equal to the table's within 0.001). Under reading (a), the six Figure 1 categories, each unit's ANOVA has p < 0.05 (unit 186 p = 4.0e-12, unit 270 p = 5.4e-03, unit 365 p = 1.1e-07) and front wasp has the highest mean. Under reading (b), nine categories, the front silhouette mean is highest for units 186 and 365. Tukey separates front wasp from 5 of 5 categories for units 186 and 365 and from none for unit 270 under (a).",
"fig2a-other-categories-near-zero": "**Result: reproduced.** Over the 753 set 1 units, under S(a), the median front wasp SI is 0.059 and the five other medians are -0.036 to -0.013; each of the five has at most 1 unit with SI > 0.33, against 42 for front wasp. S(b) and S(c) give the same pattern (front wasp median 0.041 and 0.029). Set 1 only; sets 3 and 4 have no unit selection.",
"fig2b-body-context-unit": "**Result: reproduced.** Unit 270 of wasp 2 fires 6.80 Hz to the 30 faces with a body and 2.01 Hz to the same faces without one; paired t = 14.03, df = 29, p = 1.9e-14 (paper t = 14.08).",
"figs4-body-context-population": "**Result: partially reproduced.** The head-only faces are in four recordings, not one. With the 4 units of EXP2_4_10 that have front wasp SI > 0.2, body context F is 316.6 to 6077 depending on the readings; with the 19 units of the four recordings, F is 1194.8 (one value per unit, face and context) to 17484 (per trial, Z(b)). Body context raises the z-scored rate under every reading (mean z 0.38 to 0.97 with a body, -0.24 to -0.74 without) with p < 1e-40, but no reading gives the paper's df (3240) or all three F within tolerance: the face F is 0.82 to 1.34 except under Z(b) per trial (12.37 and 21.77), against 5.83.",
"fig2g-localization-set1": "**Result: partially reproduced.** Under S(a), 42 set 1 units have front wasp SI > 0.33 (expected 47, tolerance down to 42.3), 30 of them in CB (expected 35, down to 31.5) and 11 in MB (expected 11). The lateral protocerebrum holds most (71%). The shortfall is the 5 table Wasp_cell units not found in the dandiset at a match threshold of 0.05; at 0.1, 44 units, 32 in CB and 11 in MB, all within tolerance. S(b) and S(c) give fewer (29 and 20).",
"figs5-tip-of-shank": "**Result: not reproduced.** With the table's depth read as distance from the tip, the bin nearest the tip holds few front wasp selective units: set 1, 2 in 0 to 187.5 um against 22 in 600 to 800 um; set 2, 2 in 0 to 187.5 um against 21 in 400 to 587.5 um. With four equal bins the bin at 0 holds 3 (set 1) and 6 (set 2), not the most. Read the other way (0 at the top), set 1's most selective bin is 600 to 800 um, next to the deepest, and set 2's is 400 to 600 um, so no orientation puts the most selective units in the bin nearest the tip in both sets.",
"fig3d-silhouette-si-correlation": "**Result: reproduced.** Under S(a), front wasp and front silhouette SI correlate over all 1031 units of sets 1 and 2 (r = 0.760, p = 1.1e-194), over the 272 set 1 lateral protocerebrum units (r = 0.836) and over the 30 set 1 wasp cells (r = 0.772, p = 5.8e-07). Sets 3 and 4 are missing. Under S(c) the correlation over all units is r = 0.027 (p = 0.39).",
"fig3e-scramble-si-correlation": "**Result: reproduced.** Under S(a), scramble and front wasp SI correlate over all units (r = 0.622, p = 2.7e-111; set 1 lateral protocerebrum r = 0.465, p = 5.1e-16) and not over the 30 set 1 wasp cells (r = -0.108, p = 0.57). Under S(b) and S(c), the wasp cells show a negative correlation (r = -0.694 and -0.794, p < 1e-4).",
"scramble-coselective-also-silhouette": "**Result: reproduced.** All 12 set 1 wasp cells with scramble SI > 0.33 have front silhouette SI > 0.33, and so do all 22 set 2 front wasp selective units with scramble SI > 0.33 (S(a)); the same holds under S(b) and S(c). Sets 3 and 4 are missing.",
"fig4a-strongest-trial-colored": "**Result: not reproduced.** The strongest single trial is a front wasp image in 15 of 30 set 1 wasp cells (50.0%) in the total window, 16 (53.3%) and 12 (40.0%) in the peak windows P(b) and P(c), against 30 of 35 (85.7%). The mean silhouette rate exceeds the mean front wasp rate in 26 of 30 cells.",
"fig4a-variance-wasp-higher": "**Result: not reproduced.** Unit 330 of wasp 3 has its highest trial to a front wasp and the highest front wasp variance (6.22 against 5.58 and 1.40), and the three-category Bartlett test has p < 0.0001, but front wasp against silhouette alone gives p = 0.44. Over the 30 set 1 wasp cells, 8 have three-category p < 0.05 with the front wasp variance highest, 5 also in the two-category test.",
"fig4b-cv-wasp-vs-silhouette": "**Result: partially reproduced.** The front wasp CV of net rate exceeds the silhouette CV in 30 of 30 cells per stimulus and in 27 of 30 per trial; paired t (silhouette minus front wasp) = -8.854 (p = 9.7e-10) and -4.998 (p = 2.6e-05), against -3.309. Direction and significance hold under every reading; |t| is outside 3.309 +/- 0.331. Per-cell F-tests are significant after correction in 23 (per stimulus) and 21 (per trial) of 30.",
"figs3a-silhouette-selective-broad": "**Result: partially reproduced.** Under S(a), 128 of 753 set 1 units (17.0%) have front silhouette SI > 0.33, against 24% (21.6 to 26.4%); the denominator over all sets cannot be formed (sets 1 and 2 give 28.6%). Front silhouette selective units are present in every neuropil with at least 10 units (CB 56, MB 32, Medulla 31, Med_CB 4, Ped 2), and side silhouette (1.2%) and shape (0.1%) selective shares are below a quarter of the front silhouette share.",
"figs6b-scramble-lateral": "**Result: not reproduced.** Under S(a), 23 of 37 scramble selective set 1 units (62.2%) are in the lateral protocerebrum, outside 75 +/- 7.5%; 8.5% of lateral protocerebrum units are scramble selective against 11.0% front wasp selective, a relative difference of 23%. Shape selective units in the lateral protocerebrum number 1, fewer than the 23 scramble selective. S(b) and S(c) give 58.3% and 53.3%.",
"fig4c-scramble-not-size-color": "**Result: reproduced.** Across the 30 set 1 wasp cells, the body-averaged scramble and front wasp rates correlate with r from -0.52 to 0.50 (median -0.05); none has p < 0.05, uncorrected or after correction. The cells' r is unrelated to their residual from the 1:1 SI line (r = -0.037, p = 0.85).",
"fig4d-scramble-si-declines": "**Result: reproduced.** In the pooled GAM the scramble SI is lower than front wasp by 0.368 (p = 2.5e-24) and than silhouette by 0.178 (p = 7.6e-07); with cell offsets, 0.371 and 0.176. The fitted scramble curve peaks at 60 ms and lies below both others from 100 ms to 500 ms; it is not below both from 540 ms (580 ms with cell offsets), after the image goes off. Per-cell GAMs give the scramble below both, significant after correction, in 5 of 30 cells.",
"fig5c-face-variation-exceeds-body": "**Result: not reproduced.** With the dandiset's face and body labels, the face CV exceeds the body CV in 11 of 30 set 1 wasp cells; paired t = -1.873, df = 29, p = 0.071, against all cells and t = 9.175. The per-cell face CVs match Table S2 (largest difference 0.026), the body CVs do not (up to 2.19). Table S2's body CVs fall inside the range given by body labels permuted within face for 28 of 30 cells (correlation 0.91 with the permuted mean), while the dandiset's body CVs lie above that range for 24 of 30. The dandiset's body labels carry the bodies' shape: each cell's body means on the colored images correlate with its responses to the same bodies' silhouettes (mean r = 0.264, positive in 23 of 30, sign test p = 0.0052).",
"fig5b-ftest-face-vs-body": "**Result: not reproduced.** One of 30 set 1 wasp cells has significantly greater variance across faces than across bodies after correction (12 or 11 expected); example unit 206 of wasp 4 gives F = 0.81, p = 0.62. Table S2's own adjusted p-values give 11 of 35.",
"face-cv-subsampled": "**Result: not reproduced.** With 10 faces drawn at random, none of the first 5 draws gives a face CV significantly above the body CV (t from -2.31 to -1.62), and 0.0% of 1000 further draws do; the same under the four other seeds.",
"si-positive-units-face-variation": "**Result: not reproduced.** Reading (a), set 1 lateral protocerebrum units with front wasp SI > 0, gives 227 units (expected 242 +/- 24.2), of which 66 (29.1%) vary more across bodies than faces, against 5; reading (b) gives 608 units, 110 (18.1%).",
"lmm-face-population": "**Result: reproduced.** With peak window P(b), the population model gives face F = 2.355 (df 29, p = 5.2e-05; likelihood ratio p = 9.2e-04), within 2.568 +/- 0.257, and no single cell differs among faces (0 of 30 after correction, 0 uncorrected). With P(c), F = 1.911 (outside the tolerance), p = 2.2e-03, and no cell after correction.",
"fig5d-idiosyncratic-preferences": "**Result: reproduced.** The three wasp 3 cells with the highest front wasp SI have three different top faces, and their pairwise Spearman correlations of face means run from -0.23 to 0.29 (P(b)) and -0.34 to 0.40 (P(c)). Over all 23 wasp 3 wasp cells there are 15 (P(b)) and 16 (P(c)) distinct top faces, and some pairs correlate up to 0.75.",
"fig5e-neural-face-dimensionality": "**Result: reproduced, resting on the face pattern stand-in.** The neural PCA of 30 faces by 30 set 1 wasp cells needs 10 PCs to exceed 75% under every reading (cumulative 0.726 to 0.746 at 9 PCs). The face pattern stand-in needs 9 PCs (color rasters, the same under five k-means seeds) or 8 (raw RGB); the range is 8.1 to 11.",
"fig5f-mantel-neural-face": "**Result: not reproduced, resting on the face pattern stand-in.** No reading gives a significant correlation between neural and face pattern distances: R from -0.103 to 0.071, p from 0.21 to 0.86 over 24 readings, against R = 0.28, p = 0.002. Under the first reading R = 0.056 and p ranges from 0.2585 to 0.2612 over five seeds.",
"figs9-mantel-single-wasps": "**Result: not reproduced, resting on the face pattern stand-in.** Wasp 3 has 23 wasp cells here (27 expected): R = 0.040, p = 0.32. Wasp 4 has 6 (7 expected): R = 0.060, p = 0.24. The p-values vary by less than 0.004 over five seeds.",
"scramble-mantel-null": "**Result: reproduced, resting on the face pattern stand-in.** With the scramble responses, R = 0.075, p = 0.22 (raw RGB features R = 0.033, p = 0.37), against R = 0.02, p > 0.4. Since the front wasp responses do not correlate with face pattern distance here either (fig5f-mantel-neural-face), the contrast the paper draws is not shown.",
"mb-mantel-null": "**Result: reproduced, resting on the face pattern stand-in.** The 11 mushroom body units with front wasp SI > 0.33 give R = 0.110, p = 0.14; the 20 with SI > 0.24 (26 expected) give R = 0.103, p = 0.15.",
"lp-relaxed-cutoff-mantel": "**Result: not reproduced, resting on the face pattern stand-in.** The 227 set 1 lateral protocerebrum units with front wasp SI > 0 (239 expected) give R = 0.059, p = 0.25, and the 47 with SI > 0.24 give R = 0.062, p = 0.24.",
}
BLOCKED_AFTER={  # markdown after the cell holding the numbers of blocked groups
"fig2a counts": ("S(a): units 1031", "**Result: blocked (metadata insufficient).** fig2a-positive-si, fig2a-selective-units and figs3b-little-overlap count over 1616 units of four sets. Over the 1031 units of sets 1 and 2, under S(a), 845 have front wasp SI > 0 and 77 above 0.33 (42 in set 1), and none of the 42 set 1 selective units is also selective for one of the five other categories."),
"wasp-cell-count": ("S(a): set 1 wasp cells 30;", "**Result: blocked (metadata insufficient).** Under S(a) there are 30 set 1 wasp cells (35 expected; the 5 missing are table units not found in the dandiset) and 35 set 2 units with front wasp SI > 0.33, which the dandiset cannot localize (23 of them labelled Wasp_cell in the table). Sets 3 and 4 cannot be counted."),
"fig3c": ("S(a) set 1 wasp cells: {", "**Result: blocked (metadata insufficient).** The five fig3c counts are over 77 wasp cells of four sets. Over the 30 set 1 wasp cells, under S(a): 29 front silhouette co-selective, 1 side silhouette, 1 without front silhouette selectivity (also without any other), 12 scramble co-selective and 12 both."),
}
cells=nb.cells
out=[]
last={}
for k,c in enumerate(cells):
    for t in c.metadata.get('tags',[]):
        if t.startswith('claim:'): last[t[6:]]=k
insert={}
for cid,txt in R.items(): insert.setdefault(last[cid],[]).append(txt)
for key,(marker,txt) in BLOCKED_AFTER.items():
    for k,c in enumerate(cells):
        if c.cell_type=='code' and marker in c.source:
            insert.setdefault(k,[]).append(txt); break
    else: raise SystemExit('no marker '+key)
for k,c in enumerate(cells):
    out.append(c)
    for txt in insert.get(k,[]): out.append(nbformat.v4.new_markdown_cell(txt))
nb.cells=out
for c in nb.cells:
    c.pop('id',None)
nbformat.write(nb,P)
print(len(out), sum(1 for c in out if c.cell_type=='markdown' and c.source.startswith('**Result')))
EOF
python $TMPDIR/results.py
```

```
Exit code 1
no marker fig2a counts
```

**Agent calls Bash**

```bash
. $TMPDIR/dev/bin/activate && sed -i 's/("S(a): units 1031", /("set 1 selective units also > 0.33 for one of the five", /; s/("S(a): set 1 wasp cells 30;", /("table labels Wasp_cell found in the population", /; s/("S(a) set 1 wasp cells: {", /("def coselect(", /' $TMPDIR/results.py && python $TMPDIR/results.py && python - <<'EOF'
import nbformat
nb=nbformat.read('entries/jernigan-2026/reproduce_jernigan_2026.ipynb',4)
print(nb.cells[0].keys() if nb.cells else None, nb.nbformat, nb.nbformat_minor)
EOF
```

```
/tmp/claude-1001/dev/lib/python3.13/site-packages/nbformat/validator.py:434: MissingIDFieldWarning: Cell is missing an id field, this will become a hard error in future nbformat versions. You may want to use `normalize()` on your notebooks before validations (available since nbformat 5.1.4). Previous versions of nbformat are fixing this issue transparently, and will stop doing so in the future.
  _validate(nbdict, ref, version, version_minor, relax_add_props)
123 33
dict_keys(['cell_type', 'id', 'metadata', 'source']) 4 5
```

**Agent calls Bash**

```bash
. $TMPDIR/dev/bin/activate && python - <<'EOF'
import nbformat
P='entries/jernigan-2026/reproduce_jernigan_2026.ipynb'
nb=nbformat.read(P,4)
for c in nb.cells:
    if c.cell_type=='markdown' and 'The p-values vary by less than 0.004 over five seeds.' in c.source:
        c.source=c.source.replace('less than 0.004','less than 0.005')
nbformat.write(nb,P)
EOF
date -u; time python tools/entry.py all entries/jernigan-2026 2>&1 | tail -4
```

```
Wed Dec  9 06:56:21 UTC 2026
Installed kernelspec registry-jernigan-2026 in executed/jernigan-2026/.venv/share/jupyter/kernels/registry-jernigan-2026
0 error(s)
pass  reproduce_jernigan_2026.ipynb  (434 s)

real	7m27.139s
user	4m29.362s
sys	0m4.909s
```

**Agent calls Bash**

```bash
. $TMPDIR/dev/bin/activate; python - <<'EOF' > $TMPDIR/out2.txt
import json
nb=json.load(open('executed/jernigan-2026/reproduce_jernigan_2026.ipynb'))
for k,c in enumerate([c for c in nb['cells'] if c['cell_type']=='code']):
    tags=c['metadata'].get('tags',[])
    txt=''.join(''.join(o.get('text','')) for o in c.get('outputs',[]) if o.get('output_type')=='stream' and o.get('name')=='stdout')
    print(f'#### {tags}'); print(txt[:6000])
EOF
sed 's/#### cell [0-9]* /#### /' $TMPDIR/out.txt | diff - $TMPDIR/out2.txt | head; date -u
```

```
51c51
< loaded 20 sessions in 77 s
---
> loaded 20 sessions in 79 s
480c480
< notebook run time 7.2 min
---
> notebook run time 7.1 min
Wed Dec  9 07:03:53 UTC 2026
```

**Agent**

Re-run is identical apart from timing. Now the attempt record; checking the schema for the fields.

**Agent calls Bash**

```bash
ls schemas; python -c "
import json;s=json.load(open('schemas/attempt.schema.json'));print(json.dumps(s,indent=0)[:200])
" 2>/dev/null; sed -n 150,400p attempts/fouke-2025-01.yaml | grep -n "findings\|kind:\|about:\|severity\|notebook:\|output:\|inputs\|missing_datasets\|assumed\|seed_sensitive\|verifications" | head -30
```

```
attempt.schema.json
claims.schema.json
entry.schema.json
paper-match.schema.json
record.schema.json
{
"$schema": "https://json-schema.org/draft/2020-12/schema",
"title": "One attempt at reproducing the claims of a target",
"description": "Draft. To be revised after the pilot. An attempt is recorded 
2:  notebook: reproduce_fouke_2025.ipynb
3:  output: claim:fig1h-zf-higher-angular-acceleration
27:  notebook: reproduce_fouke_2025.ipynb
28:  output: claim:figs1e-dc-respond-less-monocular
41:  notebook: reproduce_fouke_2025.ipynb
42:  output: claim:fig1c-continuous-vs-bouts
95:findings:
96:- kind: data_missing
100:    notebooks only. Nine of the paper's main findings cannot be tested.
101:- kind: metadata_insufficient
105:- kind: code_mismatch
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'EOF'
import json
s=json.load(open('schemas/attempt.schema.json'))
def show(d,ind=0,depth=0):
    if depth>4: return
    for k,v in d.get('properties',{}).items():
        print(' '*ind+k, v.get('type',''), v.get('enum',''), (v.get('description','') or '')[:100])
        if v.get('type')=='object': show(v,ind+2,depth+1)
        if v.get('type')=='array' and isinstance(v.get('items'),dict): show(v['items'],ind+2,depth+1)
print(s.get('required'))
show(s)
for k,v in s.get('$defs',{}).items():
    print('DEF',k, v.get('required')); show(v,2)
EOF
```

```
['schema_version', 'id', 'datasets', 'paper', 'date', 'provenance', 'outcomes']
schema_version   
id string  
datasets array  Every dataset the attempt used (docs/protocol.md, "Record the attempt").
  archive string  The archive that holds the dataset, in lower case: dandi, ebrains, openneuro, dryad, zenodo, figshar
  id string  The dataset's identifier in that archive, e.g. 000003 on DANDI.
  version string  The version the attempt read, e.g. 0.220127.0436, or draft.
  modified string  For a version that can still change, such as a draft, when the archive says it was last modified. A 
  doi string  The DOI of the version read, when it has one: an identifier that holds across archives.
  relation  ['primary', 'reuses'] primary: the data the paper was published with; reuses: data the paper reuses from another study.
missing_datasets array  Datasets the paper's claims rest on that this attempt could not use; claims that need one are blocke
  archive string  
  id string  
  name string  
  why string  
paper string  
date string  
entry string  The entry this attempt produced (its name), if any.
deprecated object  Set when the attempt no longer stands, for example because its claims were written without the paper
  date string  
[... 91 more lines not kept]
```

**Agent**

Writing the attempt record.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR && cat > $TMPDIR/attempt.py <<'PYEOF'
import yaml
NB = "reproduce_jernigan_2026.ipynb"
STAND_IN = ("The face pattern distances come from a stand-in for the paper's patternize analysis (Tumulty et al.), "
            "whose outputs (Data S4, S5) are not available. The face region of the 30 front wasp images on one body is "
            "clustered into k = 3 colors and each face becomes a one-hot raster; PCA (centred) and Euclidean distances "
            "over all PCs. Raw RGB values of the region are shown as a variant. This is an assumption.")
POP_DEV = ("Units are the preprint table's units (reading U(b)) matched to the dandiset by their published SI values, "
           "since the dandiset's unit ids are not the paper's cluster numbers. 30 of the paper's 35 set 1 wasp cells are "
           "found; the set 1 wasp cell population is 30 cells from 3 wasps.")
def o(claim, outcome, notes, deviations=None, measured=None, blocked_by=None, assumed=None, output=None):
    d = {"claim": claim, "outcome": outcome}
    if blocked_by: d["blocked_by"] = blocked_by
    d["notebook"] = NB
    d["output"] = output or f"claim:{claim}"
    if measured is not None: d["measured"] = measured
    d["notes"] = notes
    if deviations: d["deviations"] = deviations
    if assumed: d["assumed"] = True
    return d

BLOCK34 = ("The dandiset marks no unit as visually responsive and gives no unit's channel or position, and no public "
           "table lists the paper's units for stimulus sets 3 and 4, so their wasp cells (front wasp selective units in "
           "the lateral protocerebrum) cannot be identified. The files hold every sorted cluster (1908 units for set 3, "
           "881 for set 4) with ids 0..N-1, so named example units cannot be found either.")
outcomes = [
 o("data-s1-unit-link", "reproduced",
   "Recording dates map to sessions through the preprint's Table S1 (media-5). The unit numbers do not map to the "
   "dandiset's unit ids (the table numbers run past the file's unit count in 20 sessions), so units are matched one to "
   "one by their published SI values other than front wasp and the side views (largest absolute difference below 0.05). "
   "Of 1105 table units 1031 are found (93.3%); set 1 753 of 794 (94.8%), set 2 278 of 311 (89.4%). Of the set 1 units "
   "not found, 9 are from a recording not in the dandiset (08Mar2022) and 10 from EXP2_4_18, whose stimulus onsets are "
   "collapsed. Front wasp SI recomputed from the dandiset under reading S(a) agrees within 0.05 for 748 of 753 set 1 "
   "units (99.3%) and 277 of 278 set 2 units (99.6%); S(b) and S(c) agree for 85.8% and 63.9% (set 1), so S(a) is "
   "the table's reading. 5 of the table's 35 set 1 Wasp_cell units and 1 of 26 set 2 ones are not found. At a match "
   "threshold of 0.02, 90.7% (set 1) and 81.7% (set 2) are found, all within 0.05 on front wasp SI.",
   ["The criterion matches by recording date and unit number; the unit numbers are not in the dandiset, so units are "
    "matched by the table's SI values (the protocol's summary values). The matching threshold of 0.05 is chosen here, "
    "on the scale of the criterion's SI tolerance; 0.02 is shown.",
    "For set 2, the held-out group of reading S is the front wasp photos, patterns, front silhouettes and scrambles, the "
    "grouping that reproduces the table's indices; the claims' reading S names the photos or the patterns as set 2's "
    "front wasp category."]),
 o("methods-unit-counts", "blocked",
   "The wasp counts match: 31 files, 17 set 1, 3 set 2, 7 set 3, 4 set 4. Reading U(a) does not exist, as the files "
   "hold every sorted cluster (4673, 610, 1908 and 881 units per set) and mark none as visually responsive. Under U(b) "
   "the preprint tables give 794 set 1 units, 785 of them from recordings in the dandiset (the paper's 785), and 311 "
   "set 2 units; sets 3 and 4 have no table, so their unit counts and the total of 1616 cannot be formed.",
   blocked_by="metadata_insufficient"),
 o("fig1-example-units", "reproduced",
   "All three units are found (front wasp SI 0.374, 0.356, 0.611, equal to the table's). Reading (a), the six Figure 1 "
   "categories, one value per image: unit 186 of wasp 4 F = 13.51, p = 4.0e-12; unit 270 of wasp 2 F = 3.37, p = 5.4e-03; "
   "unit 365 of wasp 3 F = 8.55, p = 1.1e-07; front wasp has the highest mean in each. Reading (b), nine categories: all "
   "p < 1e-10, and the front silhouette mean is highest for units 186 and 365. Tukey separates front wasp from 5 of 5 "
   "categories for units 186 and 365 and from 0 of 5 for unit 270 under (a); reported, not judged.",
   [POP_DEV]),
 o("fig2a-positive-si", "blocked",
   "The count is over 1616 units of four sets; sets 3 and 4 have no unit selection (methods-unit-counts). Over the 1031 "
   "units of sets 1 and 2, 845 have front wasp SI above 0 under S(a) (793 under S(b), 619 under S(c)).",
   blocked_by="metadata_insufficient", output="claim:methods-unit-counts"),
 o("fig2a-selective-units", "blocked",
   "The count is over 1616 units of four sets; sets 3 and 4 have no unit selection. Over sets 1 and 2, 77 units have "
   "front wasp SI above 0.33 under S(a) (42 set 1, 35 set 2), 40 under S(b) and 21 under S(c); SI >= 0.33 gives the same.",
   blocked_by="metadata_insufficient", output="claim:methods-unit-counts"),
 o("fig2a-other-categories-near-zero", "reproduced",
   "Over 753 set 1 units under S(a), the median front wasp SI is 0.059 and the medians for natural objects, cars, shapes, "
   "arthropods and side wasps are -0.034, -0.036, -0.029, -0.013 and -0.022; each has at most 1 unit with SI above 0.33, "
   "against 42 for front wasp. S(b) and S(c) give front wasp medians of 0.041 and 0.029 with the same pattern.",
   ["Set 1 units only (set 2 lacks natural objects and arthropods; sets 3 and 4 have no unit selection); the paper's "
    "distributions are over all four sets.", POP_DEV]),
 o("figs3b-little-overlap", "blocked",
   "Depends on fig2a-selective-units. Of the 42 set 1 units with front wasp SI above 0.33 (S(a)), none is also above 0.33 "
   "for natural objects, cars, shapes, arthropods or side wasps.",
   blocked_by="metadata_insufficient", output="claim:methods-unit-counts"),
 o("fig2b-body-context-unit", "reproduced",
   "Unit 270 of wasp 2 (dandiset unit 196 of EXP2_4_10) fires 6.80 Hz on average to the 30 faces with a body and 2.01 Hz "
   "to the same faces without one (16 head-only presentations each); paired t = 14.03, df = 29, p = 1.9e-14.",
   ["Head-only trials are those of category face_only with no body; the face_only category of this file also holds 5 "
    "silhouette face stimuli on a body and a head silhouette, left out."], measured=14.03),
 o("figs4-body-context-population", "partially_reproduced",
   "The head-only faces are in four recordings (EXP2_4_7, EXP2_4_9, EXP2_4_10, EXP2_4_11), not one. Reading (i), the "
   "recording of unit 270: 4 units with front wasp SI above 0.2; body context F = 316.56 (one value per unit, face and "
   "context, either z), 369.09 (per trial, Z(a)), 6077.16 (per trial, Z(b)); face F 1.34, 1.06, 21.77; interaction F 1.15, "
   "1.00, 21.98. Reading (ii), all four recordings: 19 units; body context F = 1194.80, 1501.72, 17484.39; face F 0.93, "
   "0.82, 12.37; interaction F 1.52, 1.58, 22.61. Responses are higher with a body under every reading (mean z 0.38 to "
   "0.97 against -0.24 to -0.74), with p below 1e-40. No reading gives the paper's residual df of 3240 (55 units) or all "
   "three F within tolerance.",
   ["The Methods say the head-only faces were shown for one wasp cell; the files hold them in four recordings, and both "
    "readings are shown.", "Two-way ANOVA by ordinary least squares with sequential sums of squares (R's anova of lm)."],
   measured=[316.56, 1.15, 1.34]),
 o("fig2g-localization-set1", "partially_reproduced",
   "Under S(a), 42 set 1 units have front wasp SI above 0.33, 30 in CB (the lateral protocerebrum), 11 in MB and 1 in "
   "Med_CB; 47, 35 and 11 expected. The MB count and the lateral protocerebrum holding most (71%) hold; the other two "
   "counts are just outside tolerance (42.3 and 31.5). The 5 missing units are table Wasp_cell units not found in the "
   "dandiset at the 0.05 match threshold; two of them match at distances 0.063 and 0.073 with front wasp SI within "
   "0.01 of the table, and at a threshold of 0.1 the counts are 44, 32 and 11, all within tolerance. S(b) gives 29, 24, "
   "5 and S(c) 20, 16, 4. The preprint table's own SI gives 47, 35 and 11.",
   ["Neuropil is the preprint table's est_neuropil (reading L(b)); the dandiset ties no unit to a channel.", POP_DEV],
   measured=[42, 30, 11]),
 o("wasp-cell-count", "blocked",
   "Sets 3 and 4 have no unit selection or position. Under S(a) there are 30 set 1 wasp cells (35 expected; the 5 others "
   "are table units not found in the dandiset), and 35 set 2 units have front wasp SI above 0.33, which cannot be "
   "localized from the dandiset (23 of them are labelled Wasp_cell in the table; the table has 26).",
   blocked_by="metadata_insufficient", output="claim:fig2g-localization-set1"),
 o("figs5-tip-of-shank", "not_reproduced",
   "Front wasp selective units (S(a)) per depth bin of the preprint table, depth read from the tip. Set 1, table bins "
   "from the tip 2, 9, 1, 22, 8; four equal bins over 0 to 800 um 3, 8, 1, 27. Set 2, table bins 2, 7, 21, 5; equal bins "
   "6, 3, 21, 5. The bin nearest the tip never holds the most. With depth read from the top, set 1's deepest table bin "
   "holds 8 against 22 and set 2's holds 5 against 21, so neither orientation gives the claim in both sets.",
   ["Unit depth is the preprint table's (depth, depth_bin); the dandiset gives no unit position. Units below 800 um "
    "(set 1, 43 units) fall outside the four equal bins."]),
 o("fig3c-silhouette-coselective", "blocked",
   "The count is over 77 wasp cells of four sets; sets 3 and 4 cannot be selected (wasp-cell-count). Of the 30 set 1 wasp "
   "cells, 29 have front silhouette SI above 0.33 (S(a), S(b) and S(c)); all 35 set 2 front wasp selective units do.",
   blocked_by="metadata_insufficient", output="claim:fig2g-localization-set1"),
 o("fig3d-silhouette-si-correlation", "reproduced",
   "Under S(a), r = 0.760 (p = 1.1e-194) over all 1031 units of sets 1 and 2, 0.836 over the 272 set 1 lateral "
   "protocerebrum units, and 0.772 (p = 5.8e-07) over the 30 set 1 wasp cells; with the set 2 selective units added, "
   "0.657 over 65. Under S(b) all are positive with p < 0.01; under S(c) r = 0.027 over all units (p = 0.39) and 0.209 "
   "over the wasp cells (p = 0.27).",
   ["Sets 1 and 2 only; wasp cells are those of set 1 (set 2 units cannot be localized from the dandiset).", POP_DEV]),
 o("fig3c-side-silhouette-few", "blocked",
   "The count is over 77 wasp cells of four sets. Of the 30 set 1 wasp cells, 1 has side silhouette SI above 0.33 under "
   "S(a) and S(b), 0 under S(c); set 2 has no separate side silhouette category.",
   blocked_by="metadata_insufficient", output="claim:fig2g-localization-set1"),
 o("fig3c-front-only", "blocked",
   "The counts are over 77 wasp cells of four sets. Of the 30 set 1 wasp cells, 1 has front silhouette SI at or below "
   "0.33, and it has no other co-selectivity.",
   blocked_by="metadata_insufficient", output="claim:fig2g-localization-set1"),
 o("fig3c-scramble-coselective", "blocked",
   "The count is over 77 wasp cells of four sets. Of the 30 set 1 wasp cells, 12 (S(a)), 9 (S(b)) and 4 (S(c)) have "
   "scramble SI above 0.33.",
   blocked_by="metadata_insufficient", output="claim:fig2g-localization-set1"),
 o("fig3c-silhouette-and-scramble", "blocked",
   "The count is over 77 wasp cells of four sets. Of the 30 set 1 wasp cells, 12 (S(a)) have both front silhouette and "
   "scramble SI above 0.33.",
   blocked_by="metadata_insufficient", output="claim:fig2g-localization-set1"),
 o("scramble-coselective-also-silhouette", "reproduced",
   "All 12 set 1 wasp cells with scramble SI above 0.33 have front silhouette SI above 0.33, and so do all 22 set 2 front "
   "wasp selective units with scramble SI above 0.33 (S(a)); none is an exception under S(b) or S(c) either. The two "
   "counts the criterion's partial clause refers to (43 and 38 of 77) cannot be formed.",
   ["Sets 1 and 2 only.", POP_DEV]),
 o("fig3e-scramble-si-correlation", "reproduced",
   "Under S(a), scramble and front wasp SI correlate over all 1031 units of sets 1 and 2 (r = 0.622, p = 2.7e-111) and "
   "over the 272 set 1 lateral protocerebrum units (r = 0.465, p = 5.1e-16), and not over the 30 set 1 wasp cells "
   "(r = -0.108, p = 0.57). Under S(b) and S(c) the wasp cells correlate negatively (r = -0.694 and -0.794, p < 1e-4).",
   ["Sets 1 and 2 only; wasp cells are those of set 1.", POP_DEV]),
 o("fig4a-strongest-trial-colored", "not_reproduced",
   "The strongest single trial is a front wasp image in 15 of 30 set 1 wasp cells (50.0%) in the total window, 16 "
   "(53.3%) in the peak window P(b) and 12 (40.0%) in P(c); 30 of 35 (85.7%) expected. The mean silhouette rate exceeds "
   "the mean front wasp rate in 26 of 30 cells.", [POP_DEV], measured=15),
 o("fig4a-variance-wasp-higher", "not_reproduced",
   "Unit 330 of wasp 3 has its highest trial to a front wasp and the largest front wasp variance (6.22 against 5.58 for "
   "silhouettes and 1.40 for scrambles); the three-category Bartlett test has p below 1e-4, but front wasp against "
   "silhouette gives p = 0.44, where the criterion asks p < 0.05 for both. Over the 30 set 1 wasp cells, 8 have the "
   "three-category test significant with the front wasp variance highest, 5 of them also in the two-category test.",
   [POP_DEV]),
 o("fig4b-cv-wasp-vs-silhouette", "partially_reproduced",
   "Net rate (N(a)), per stimulus, the front wasp CV exceeds the silhouette CV in 30 of 30 cells; paired t (silhouette "
   "minus front wasp) = -8.854, df = 29, p = 9.7e-10. Per trial, 27 of 30, t = -4.998, p = 2.6e-05. Without the "
   "baseline (N(b)), t = -10.248 and -5.124. Direction and significance hold under every reading; |t| is outside 3.309 "
   "+/- 0.331. Per-cell F-tests are significant after Benjamini-Hochberg correction in 23 (per stimulus) and 21 (per "
   "trial) of 30.", [POP_DEV], measured=-8.854),
 o("figs3a-silhouette-selective-broad", "partially_reproduced",
   "Under S(a), 128 of 753 set 1 units (17.0%) have front silhouette SI above 0.33, outside 21.6 to 26.4% (the preprint "
   "table's own SI give 17.6%); S(b) 13.7%, S(c) 12.4%. The denominator over all sets cannot be formed; sets 1 and 2 "
   "give 28.6%. The rest holds. Every neuropil with at least 10 units has front silhouette selective units (CB 56 of "
   "272, MB 32 of 229, Medulla 31 of 200, Med_CB 4 of 18, Ped 2 of 21), and the side silhouette (1.2%) and shape (0.1%) "
   "shares are below a quarter of the front silhouette share.",
   ["Neuropil from the preprint table (reading L(b)).", POP_DEV], measured=17.0),
 o("figs6b-scramble-lateral", "not_reproduced",
   "Under S(a), 23 of 37 scramble selective set 1 units (62.2%) are in the lateral protocerebrum, outside 67.5 to 82.5%; "
   "8.5% of lateral protocerebrum units are scramble selective against 11.0% front wasp selective, a relative "
   "difference of 23%. One shape selective unit is in the lateral protocerebrum, fewer than the 23 scramble selective "
   "ones. S(b) and S(c) give 58.3% and 53.3% for reading (a), and relative differences of 42% and 50%.",
   ["Reading (b)'s \"within 10%\" is taken as a relative difference; as an absolute difference of 10 percentage points it "
    "would hold (8.5% against 11.0%).", POP_DEV]),
 o("fig4c-scramble-not-size-color", "reproduced",
   "Across the 30 set 1 wasp cells, the correlation of body-averaged scramble and front wasp rates runs from -0.52 to "
   "0.50 (median -0.05); none has p < 0.05, uncorrected or after Benjamini-Hochberg correction. The cells' r against "
   "their residual from the 1:1 SI line gives r = -0.037, p = 0.85.", ["Sets 2 and 4 variants not run (set 2 shows each face on one body; set 4 has no wasp cells here).", POP_DEV]),
 o("fig4d-scramble-si-declines", "reproduced",
   "SI per 40 ms bin from 0 to 1080 ms for the 30 set 1 wasp cells (326 of 2430 cell, bin and category values undefined "
   "for lack of spikes, dropped). Pooled GAM, scramble below front wasp by 0.368 (p = 2.5e-24) and below silhouette by "
   "0.178 (p = 7.6e-07); with cell offsets 0.371 and 0.176 (p = 4.1e-27 and 2.5e-07). The fitted scramble curve peaks at "
   "60 ms and lies below both others from 100 to 500 ms (11 of 25 later bins); after the image goes off (from 540 ms) "
   "the curves converge. Per-cell GAMs give the scramble below both, significant after correction, in 5 of 30 cells.",
   ["GAM by least squares with B-spline regression splines of 6 degrees of freedom per category, centred as mgcv "
    "centres its smooths, in place of mgcv's penalized thin plate splines (not available in Python).",
    "Reading (b), cell as a random effect, is run with a fixed offset per cell, as statsmodels has no GAM with random "
    "effects.", POP_DEV]),
 o("fig4f-scramble-u-shape", "blocked",
   BLOCK34 + " Unit 90 of wasp 31 cannot be identified.", blocked_by="metadata_insufficient", output="sanity"),
 o("fig5c-face-variation-exceeds-body", "not_reproduced",
   "With the dandiset's face and body labels, the face CV exceeds the body CV in 11 of 30 set 1 wasp cells; paired "
   "t = -1.873, df = 29, p = 0.071. The per-cell face CVs match the preprint Table S2 (largest difference 0.026) and the "
   "body CVs do not (up to 2.19). Table S2's body CVs fall inside the 5 to 95% range of body CVs from labels permuted "
   "within face in 28 of 30 cells (correlation with the permuted mean 0.91), while the dandiset's lie above that range "
   "in 24 of 30. The dandiset's body labels carry the bodies' shape, as each cell's body means on the colored images "
   "correlate with its responses to the same bodies' silhouettes (mean r = 0.264, positive in 23 of 30, sign test "
   "p = 0.0052). Table S2's own CVs give t = 9.175.", [POP_DEV], measured=[11, -1.873]),
 o("fig5b-ftest-face-vs-body", "not_reproduced",
   "One of 30 set 1 wasp cells has face variance significantly above body variance after Benjamini-Hochberg correction "
   "(12 expected, 11 in Table S2); example unit 206 of wasp 4 gives F = 0.81, p = 0.62 (Table S2 F = 6.89). Adding Table "
   "S2's p-values of the 5 cells not found to the correction leaves 1.", [POP_DEV], measured=1),
 o("face-cv-subsampled", "not_reproduced",
   "With 10 of the 30 faces drawn at random, none of the first 5 draws gives a face CV significantly above the body CV "
   "(t from -2.31 to -1.62), nor do any of 1000 further draws; the same under the seeds plus 1000 to 4000.", [POP_DEV]),
 o("si-positive-units-face-variation", "not_reproduced",
   "Reading (a), set 1 lateral protocerebrum units with front wasp SI above 0, gives 227 units (within 242 +/- 24.2), "
   "66 of them (29.1%) with body CV above face CV, against 5. Reading (b), all set 1 units with SI above 0, gives 608 "
   "units and 110 (18.1%).", [POP_DEV], measured=[227, 66]),
 o("lmm-face-population", "reproduced",
   "Peak window P(b) (0 to 600 ms), z-scored per cell (Z(a)), 30 cells, 8931 trials, 3 wasps; face F = 2.355 (df 29), "
   "p = 5.2e-05; likelihood ratio chi2 = 58.60, p = 9.2e-04. Per cell, no face effect has p < 0.05, uncorrected or "
   "corrected. With P(c), F = 1.911 (outside 2.311 to 2.825), p = 2.2e-03, and 1 cell uncorrected, 0 corrected.",
   ["Mixed models by statsmodels MixedLM (REML, crossed random effects as variance components) in place of lme4; the "
    "F is the Wald statistic over the 29 face coefficients divided by 29, with a large-sample p (statsmodels gives no "
    "Satterthwaite or Kenward-Roger df), and a likelihood ratio test as reading (c).",
    "Peak windows are not in the dandiset (reading P(a)); P(b) and P(c) are the claims' readings.", POP_DEV],
   measured=2.355),
 o("fig5d-idiosyncratic-preferences", "reproduced",
   "The three wasp 3 wasp cells with the highest front wasp SI (14Mar2022 units 154, 341 and 331) have three different "
   "top faces, with pairwise Spearman correlations of face means from -0.23 to 0.29 (P(b)) and -0.34 to 0.40 (P(c)). Over "
   "all 23 wasp 3 wasp cells, 15 (P(b)) and 16 (P(c)) distinct top faces, with correlations up to 0.75 and 0.67.",
   [POP_DEV]),
 o("fig5e-neural-face-dimensionality", "reproduced",
   "The neural PCA of 30 faces by 30 set 1 wasp cells needs 10 PCs to exceed 75% under P(b) and P(c), unscaled and "
   "scaled (cumulative 0.726 to 0.746 at 9 PCs). The face pattern stand-in needs 9 PCs with color rasters (9 under all "
   "five k-means seeds) and 8 with raw RGB. Both are within 8.1 to 11.",
   [STAND_IN, POP_DEV], measured=[10, 9], assumed=True),
 o("fig5f-mantel-neural-face", "not_reproduced",
   "Over 24 readings (P(b), P(c); unscaled or scaled; all PCs, PCs to 75%, first 3; color rasters or RGB) R runs from "
   "-0.103 to 0.071 and p from 0.21 to 0.86; the first reading gives R = 0.056, p = 0.2585 (0.2585 to 0.2612 over five "
   "seeds). Whether the paper's patternize distances would give a correlation with the same neural distances is not "
   "known.", [STAND_IN, POP_DEV], measured=0.056, assumed=True),
 o("figs9-mantel-single-wasps", "not_reproduced",
   "Wasp 3 has 23 wasp cells here (27 expected), R = 0.040, p = 0.32 (raw RGB R = -0.093); wasp 4 has 6 (7 expected), "
   "R = 0.060, p = 0.24 (RGB R = 0.021). The p-values vary by less than 0.005 over five seeds.",
   [STAND_IN, POP_DEV], measured=[23, 0.040, 6, 0.060], assumed=True),
 o("scramble-mantel-null", "reproduced",
   "With the mean z-scored peak rate to the scrambles of each face, R = 0.075, p = 0.22 (RGB R = 0.033, p = 0.37); "
   "p from 0.213 to 0.217 over five seeds. No reading reproduces fig5f-mantel-neural-face, so the first reading is used, "
   "and the contrast the paper draws (front wasp responses correlated, scramble responses not) is not shown.",
   [STAND_IN, "Scramble trials name face_649_side_edit as face_659_side_edit; they are taken as the same face.", POP_DEV],
   assumed=True),
 o("mb-mantel-null", "reproduced",
   "Set 1 mushroom body units with front wasp SI above 0.33, 11 units, R = 0.110, p = 0.14; above 0.24, 20 units (26 "
   "expected), R = 0.103, p = 0.15. p varies by less than 0.003 over five seeds.",
   [STAND_IN, "Neuropil from the preprint table (reading L(b)).", POP_DEV], measured=[11, 20], assumed=True),
 o("lp-relaxed-cutoff-mantel", "not_reproduced",
   "Set 1 lateral protocerebrum units with front wasp SI above 0, 227 units (239 expected), R = 0.059, p = 0.25; above "
   "0.24, 47 units, R = 0.062, p = 0.24.", [STAND_IN, POP_DEV], measured=[227, 0.059], assumed=True),
 o("fig6-set3-face-discrimination", "blocked", BLOCK34, blocked_by="metadata_insufficient", output="sanity"),
 o("fig6-region-tuning-examples", "blocked", BLOCK34 + " Units 365 and 254 of wasp 6 and unit 51 of wasp 7 cannot be identified.",
   blocked_by="metadata_insufficient", output="sanity"),
 o("figs10-top-faces-across-bodies", "blocked", BLOCK34, blocked_by="metadata_insufficient", output="sanity"),
 o("set3-pigment-proportion-null", "blocked", BLOCK34, blocked_by="metadata_insufficient", output="sanity"),
 o("set4-pigment-location", "blocked", BLOCK34, blocked_by="metadata_insufficient", output="sanity"),
]
findings = [
 dict(kind="metadata_insufficient", about="data", severity="major", notebook=NB, output="sanity",
      statement="The units tables hold only spike times. They have no visually responsive flag, no channel, depth or "
      "neuropil per unit and no quality label, and they hold every sorted cluster (8072 units over 31 files) where the "
      "paper analyses 1616 visually responsive units. The paper's unit selection and localization cannot be repeated "
      "from the files; for stimulus sets 1 and 2 they come only from the preprint's tables, and for sets 3 and 4 no "
      "public source has them, which blocks every claim on those sets."),
 dict(kind="identifier_missing", about="data", severity="major", notebook=NB, output="claim:data-s1-unit-link",
      statement="Unit ids run 0..N-1 in each file and are not the paper's cluster numbers (the preprint table's numbers "
      "run past the file's unit count in 20 of 20 sessions), so the paper's units can be found only by matching their "
      "published selectivity indices. 74 of the 1105 table units of sets 1 and 2 are not found that way in usable "
      "sessions or recordings, among them 5 of the 35 set 1 wasp cells (05May2022_237, 14Mar2022_281, _394, _403, _412)."),
 dict(kind="metadata_error", about="data", severity="major", notebook=NB, output="finding-onsets-collapsed",
      statement="In EXP2_4_18 (wasp 19, stimulus set 1) all 2464 stimulus onsets are 4488.56 or 4489.76 s, the end of the "
      "recording (last spike 4488.56 s), so none of its trials can be aligned to the spikes."),
 dict(kind="data_missing", about="data", severity="major", notebook=NB, output="finding-spikes-end-early",
      statement="In EXP3_0_Pfus_11 (wasp 7, stimulus set 3) the last spike of any unit is at 4328.9 s while stimuli run to "
      "5026.3 s; 499 of 3568 trials have no spikes after them."),
 dict(kind="metadata_error", about="data", severity="minor", notebook=NB, output="finding-set4-description",
      statement="The four stimulus set 4 files (wasps 29 to 32) describe their stimulus_timing table as presenting "
      "\"stimulus set 3\", while their subject descriptions say stimulus set 4."),
 dict(kind="metadata_error", about="data", severity="minor", notebook=NB, output="finding-scramble-face-label",
      statement="In all 17 set 1 files the scramble trials of face face_649_side_edit name the face face_659_side_edit, a "
      "face no front wasp trial has."),
 dict(kind="other", about="data", severity="minor", notebook=NB, output="claim:fig2b-body-context-unit",
      statement="The Methods say the head-only faces were shown for one wasp cell; four set 1 files (EXP2_4_7, EXP2_4_9, "
      "EXP2_4_10, EXP2_4_11) hold them, and their face_only category also holds silhouette faces on a body, which the "
      "category name does not say."),
 dict(kind="other", about="paper",
      statement="The preprint's Table S2 per-cell body CVs, on which the face against body claims rest, match those of body "
      "labels permuted within face (28 of 30 cells inside the permutation range, correlation 0.91), while its face CVs "
      "match the dandiset exactly. With the dandiset's body labels, which agree with the responses to the same bodies' "
      "silhouettes, the body CV exceeds the face CV in 19 of 30 wasp cells. How the paper grouped trials by body should "
      "be checked against its code (Data S9, not available here)."),
 dict(kind="methods_unavailable", about="paper",
      statement="The face pattern space (patternize settings, Data S4 and S5) is not available, so the Mantel and PCA "
      "claims rest on a stand-in. Question for the authors. Which patternize procedure and settings (landmarks, colors, "
      "rasters) produced the face pattern PCs, and which distance between faces was used in the Mantel tests?"),
 dict(kind="methods_unavailable", about="paper",
      statement="The peak window was chosen by hand for each unit and is neither in the paper nor in the dandiset. "
      "Question for the authors. Can the per-unit peak windows be published, for example as a column of the unit tables?"),
]
rec = {
 "schema_version": 3, "id": "jernigan-2026-01",
 "datasets": [dict(archive="dandi", id="000578", version="0.261027.1550", doi="10.48324/dandi.000578/0.261027.1550", relation="primary")],
 "paper": "doi:10.1016/j.cell.2026.10.052", "date": "2026-12-09", "entry": "jernigan-2026",
 "provenance": dict(kind="agent", accountable=dict(name="CatalystNeuro"),
                    agent=dict(harness="Claude Code", model="claude-opus-5-5", protocol="pilot-20"),
                    runner=dict(platform="GitHub Actions", url="https://github.com/encorescience/encore-registry/actions/runs/48238946605")),
 "inputs": [dict(what="Per-unit selectivity tables of the preprint for stimulus sets 1 and 2 (media-1, media-2), used for the "
                 "visually responsive units, their neuropil and depth, and as reference values for the link claim; its Table S1 "
                 "(media-5), mapping recording dates to sessions; its Table S2 (media-4), per-cell face and body CVs. Kept in "
                 "entries/jernigan-2026/inputs with their sha256, as bioRxiv refuses scripted downloads.",
                 source="doi:10.1101/2024.04.11.589095 (version 1, supplementary material)")],
 "outcomes": outcomes, "findings": findings,
}
out = yaml.safe_dump(rec, sort_keys=False, width=110, allow_unicode=True)
open("attempts/jernigan-2026-01.yaml", "w").write(out)
print(len(outcomes))
PYEOF
. $TMPDIR/dev/bin/activate && python $TMPDIR/attempt.py && python - <<'EOF'
import yaml
c=yaml.safe_load(open('claims/jernigan-2026.yaml')); a=yaml.safe_load(open('attempts/jernigan-2026-01.yaml'))
print(set(x['id'] for x in c['claims'])-set(o['claim'] for o in a['outcomes']), set(o['claim'] for o in a['outcomes'])-set(x['id'] for x in c['claims']))
EOF
grep -c "^" attempts/jernigan-2026-01.yaml
```

```
45
set() set()
673
```

**Agent calls Bash**

```bash
. $TMPDIR/dev/bin/activate && sed -i 's/published selectivity indices. 74 of the 1105 table units of sets 1 and 2 are not found that way in usable "\n      "sessions or recordings, among them/X/' $TMPDIR/attempt.py && python - <<'EOF'
p='/tmp/claude-1001/attempt.py'
s=open(p).read()
s=s.replace('''"published selectivity indices. 74 of the 1105 table units of sets 1 and 2 are not found that way in usable "
      "sessions or recordings, among them 5''','''"published selectivity indices. 74 of the 1105 table units of sets 1 and 2 are not found (19 of them from a "
      "recording not in the dandiset or from EXP2_4_18), among them 5''')
s=s.replace("p varies by less than 0.003 over five seeds","p varies by less than 0.004 over five seeds")
open(p,'w').write(s)
EOF
python $TMPDIR/attempt.py && grep -n "19 of them from\|less than 0.004" attempts/jernigan-2026-01.yaml
```

```
45
527:    units (26 expected), R = 0.103, p = 0.15. p varies by less than 0.004 over five seeds.
620:    published selectivity indices. 74 of the 1105 table units of sets 1 and 2 are not found (19 of them from a recording
```

**Agent**

Now the entry README, then the checks.

**Agent calls Write**

```json
{
 "file_path": "entries/jernigan-2026/README.md",
 "content": "# Jernigan, Freiwald & Sheehan (2026) from dandiset 000578\n\nTests the findings of [Jernigan et al. (2026)](https://doi.org/10.1016/j.cell.2026.10.052) on\n[DANDI:000578](https://dandiarchive.org/dandiset/000578/0.261027.1550), version 0.261027.1550, which holds\nsilicon probe recordings from 31 *Polistes fuscatus* wasps shown four stimulus sets.\n\nThe files hold the spike times of every sorted cluster, with ids that are not the paper's cluster numbers, and\nno flag for the visually responsive units and no unit position. The units of stimulus sets 1 and 2 are linked to\nthe preprint's per-unit tables (doi:10.1101/2024.04.11.589095, kept in `inputs/`) by their selectivity indices,\nwhich agree for more than 99% of the matched units; 30 of the paper's 35 set 1 wasp cells are found. Claims on\nstimulus sets 3 and 4 are blocked, as their wasp cells cannot be identified.\n\n| Claim | Outcome |\n|---|---|\n| Units link to the preprint's tables, and front wasp SI agrees | Reproduced |\n| Unit and wasp counts per stimulus set | Blocked: metadata insufficient |\n| Three example units fire selectively to front wasp images | Reproduced |\n| SI counts over all 1616 units (1212 positive, 103 selective, 3 overlapping) | Blocked: metadata insufficient |\n| Other categories' SI centred near 0 | Reproduced |\n| Unit 270 responds weakly to faces without a body (t = 14.03 against 14.08) | Reproduced |\n| Body context across units with SI above 0.2 | Partially reproduced |\n| 47 set 1 selective units, 35 in the lateral protocerebrum, 11 in the mushroom bodies | Partially reproduced |\n| 77 wasp cells over four sets, and the five fig3c co-selectivity counts | Blocked: metadata insufficient |\n| More wasp cells toward the shank tip | Not reproduced |\n| Front wasp and silhouette SI correlate; scramble SI does not among wasp cells | Reproduced |\n| Scramble co-selective wasp cells are all silhouette selective | Reproduced |\n| Strongest single trial to a colored wasp in 30 of 35 cells | Not reproduced |\n| Unit 330 varies most to front wasps (Bartlett tests) | Not reproduced |\n| Front wasp CV above silhouette CV | Partially reproduced |\n| 24% of units front silhouette selective, across neuropils | Partially reproduced |\n| Scramble selectivity in the lateral protocerebrum like front wasp selectivity | Not reproduced |\n| No relation between scramble and front wasp rates by body | Reproduced |\n| Scramble SI falls below front wasp and silhouette SI over time | Reproduced |\n| Set 4 U-shape across scramble levels | Blocked: metadata insufficient |\n| Face variation exceeds body variation (CV, F-tests, subsampling, SI above 0 units) | Not reproduced (four claims) |\n| Population differs among faces, no single cell does | Reproduced |\n| Ranked face preferences differ between cells | Reproduced |\n| Neural and face pattern spaces need 9 to 10 PCs | Reproduced, on a stated assumption |\n| Neural and face pattern distances correlate (Mantel), in single wasps and with relaxed cutoffs | Not reproduced, on a stated assumption (three claims) |\n| No correlation with scramble responses or in the mushroom bodies | Reproduced, on a stated assumption (two claims) |\n| Set 3 and set 4 face feature claims | Blocked: metadata insufficient (five claims) |\n\nA failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the\ndifferences from the paper's method.\n\nThe face against body claims rest on the preprint's Table S2, whose face CVs the dandiset reproduces exactly\nand whose body CVs match those of body labels permuted within face; with the dandiset's body labels, which\ntrack the bodies' silhouette responses, the body CV is the larger in 19 of 30 cells. The Mantel claims rest on\na stand-in for the paper's patternize face pattern space, which is not available.\n\nChecks made in the notebook: files and wasps per stimulus set against the paper; trial counts, onset spacing\nand image duration against the Methods; the response at the true onsets against onsets shifted by 0.9 s, and\nthe front wasp against control contrast under both, per session; the face and body labels against the images'\nsilhouette responses.\n\nThe attempt record, with the reasons and the differences from the paper's method, is\n[`attempts/jernigan-2026-01.yaml`](../../attempts/jernigan-2026-01.yaml).\n\n- `reproduce_jernigan_2026.ipynb`: the analysis. It takes about eight minutes, most of it streaming the files.\n- `wasp.py`: loading the files, the selectivity index, the match of the preprint's units to the dandiset's, and\n  the measures of the Methods. Other notebooks on this dandiset can import it.\n- `inputs/`: the preprint's supplementary tables media-1, media-2, media-4 and media-5, checked by hash.\n"
}
```

```
File created successfully at: entries/jernigan-2026/README.md (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
. $TMPDIR/dev/bin/activate && python tools/entry.py check entries/jernigan-2026 2>&1 | tail -15; date -u
```

```
0 error(s)
Wed Dec  9 07:06:32 UTC 2026
```

**Agent**

Checks pass. Running the entry once more so the executed copy matches the final files, then the handover.

**Agent calls Bash**

```bash
. $TMPDIR/dev/bin/activate && time python tools/entry.py all entries/jernigan-2026 2>&1 | tail -3 && python tools/entry.py handover entries/jernigan-2026 2>&1 | tail -5; ls executed/jernigan-2026/handover/
```

```
Installed kernelspec registry-jernigan-2026 in executed/jernigan-2026/.venv/share/jupyter/kernels/registry-jernigan-2026
0 error(s)
pass  reproduce_jernigan_2026.ipynb  (436 s)

real	7m28.431s
user	4m31.618s
sys	0m4.988s
wrote executed/jernigan-2026/handover
jernigan-2026.yaml
reproduce_jernigan_2026.ipynb
wasp.py
```

**Agent calls Bash**

```bash
. $TMPDIR/dev/bin/activate && python - <<'EOF'
import json
nb=json.load(open('executed/jernigan-2026/handover/reproduce_jernigan_2026.ipynb'))
print(sum(1 for c in nb['cells'] if c['cell_type']=='markdown' and ''.join(c['source']).startswith('**Result')), any('## Summary' in ''.join(c['source']) for c in nb['cells']))
nb=json.load(open('executed/jernigan-2026/reproduce_jernigan_2026.ipynb'))
print([o.get('ename') for c in nb['cells'] for o in c.get('outputs',[]) if o.get('output_type')=='error'])
EOF
git status --short | head; date -u
```

```
0 False
[]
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
Wed Dec  9 07:14:28 UTC 2026
```

**Agent calls Bash**

```bash
git status --short | sed -n 10,40p; ls -la .bashrc .gitconfig .mcp.json .idea .vscode 2>&1 | head
```

```
?? .zshrc
?? attempts/jernigan-2026-01.yaml
?? entries/jernigan-2026/
?? scripts
crw-rw-rw- 1 nobody nogroup 1, 3 Dec  9 05:48 .bashrc
crw-rw-rw- 1 nobody nogroup 1, 3 Dec  9 05:48 .gitconfig
crw-rw-rw- 1 nobody nogroup 1, 3 Dec  9 05:48 .idea
crw-rw-rw- 1 nobody nogroup 1, 3 Dec  9 05:48 .mcp.json
crw-rw-rw- 1 nobody nogroup 1, 3 Dec  9 05:48 .vscode
```

**Agent calls Bash**

```bash
ls -la scripts | head -3; grep -n -i "rather\|—" attempts/jernigan-2026-01.yaml entries/jernigan-2026/README.md entries/jernigan-2026/wasp.py | head; . $TMPDIR/dev/bin/activate; python -c "
import json;nb=json.load(open('entries/jernigan-2026/reproduce_jernigan_2026.ipynb'))
import re
for c in nb['cells']:
    s=''.join(c['source'])
    if re.search(r'rather|—',s,re.I): print(s[:200])
"
```

```
crw-rw-rw- 1 nobody nogroup 1, 3 Dec  9 05:48 scripts
```

**Agent**

I finished steps 1 to 5 of the Author section and ran the handover (step 6). The entry is `entries/jernigan-2026/` and the record is `attempts/jernigan-2026-01.yaml`. `tools/entry.py all` passes with 0 errors and a clean run of 436 s. Nothing is committed.

**(1) Outcomes (45 claims)**

| Outcome | Count | Claims |
|---|---|---|
| reproduced | 14 | data-s1-unit-link, fig1-example-units, fig2a-other-categories-near-zero, fig2b-body-context-unit (t = 14.03, paper 14.08), fig3d, fig3e, scramble-coselective-also-silhouette, fig4c, fig4d, lmm-face-population (F = 2.36, paper 2.57), fig5d, fig5e*, scramble-mantel-null*, mb-mantel-null* |
| partially_reproduced | 4 | figs4-body-context-population, fig2g-localization-set1 (42 / 30 / 11 against 47 / 35 / 11), fig4b, figs3a |
| not_reproduced | 12 | figs5, fig4a-strongest-trial, fig4a-variance, figs6b, fig5c, fig5b, face-cv-subsampled, si-positive-units, fig5f*, figs9*, lp-relaxed-cutoff-mantel* |
| blocked (metadata_insufficient) | 15 | methods-unit-counts, fig2a-positive-si, fig2a-selective-units, figs3b, wasp-cell-count, the five fig3c counts, fig4f, fig6 ×2, figs10, set3-pigment, set4-pigment |

\* rests on the face-pattern assumption below (`assumed: true`). No outcome is seed-sensitive.

**(2) Dataset, assumptions and questions**

- **Version.** I pinned 0.261027.1550, the only published version; the paper cites no version.
- **Units tables (major).** They hold only spike times, for every sorted cluster: 8072 units, where the paper analyses 1616. There is no visually-responsive flag and no channel or position per unit, and the unit ids are not the paper's cluster numbers.
- **Linking units.** I matched the preprint tables' units to the dandiset's by their published SI values: 1031 of 1105 found, with front wasp SI agreeing for over 99% of them. 30 of the 35 set 1 wasp cells are found.
- **Sets 3 and 4.** Their wasp cells cannot be identified, so every claim on those sets is blocked.
- **Other data findings:**
  - EXP2_4_18: all stimulus onsets sit at the end of the recording (major).
  - EXP3_0_Pfus_11: the spikes end about 700 s before the stimuli do (major).
  - The set 4 files say "stimulus set 3" in their trial description (minor).
  - The scramble trials label a face `face_659_side_edit` where the front wasp trials have `face_649_side_edit` (minor).
  - Head-only faces are in four recordings, where the Methods say one (minor).
- **Paper finding.** The preprint Table S2 face CVs match the data exactly. Its body CVs look like body labels shuffled within face (28 of 30 cells fall inside the shuffle range). With the dandiset's body labels, which track the responses to each body's silhouette, the body CV is the larger in 19 of 30 cells.
- **Assumption.** The face-pattern space (patternize, Data S4/S5) is unavailable. I used a stand-in: k-means color rasters of the face region, then PCA.
- **Questions for the authors** (recorded as `methods_unavailable` findings):
  - Which patternize settings and which distance produced the face-pattern space?
  - Can the hand-picked per-unit peak windows be published?
  - The Table S2 body grouping is also raised in the paper finding above.
- **Questions to a reader.** None.

**(3) Where the protocol was unclear**

1. The rule that a claim depending on a blocked claim is also blocked does not fit parents that are only partly testable. methods-unit-counts and wasp-cell-count are blocked only for sets 3 and 4. I tested the set 1 and 2 dependents through the link claim, and blocked only the claims that count over all four sets.
2. The outside inputs could not be fetched: bioRxiv returns 403, and the PMC copy of the Cell supplement (including the R script) sits behind a reCAPTCHA. The `paper/` folder is gitignored, so the notebook cannot read it. I put the preprint CSVs in `entries/jernigan-2026/inputs/` with sha256 checks; the protocol does not cover this.
3. Matching units by summary values needs a threshold, and the protocol gives no guidance. I used 0.05 and also showed 0.02 and 0.1; at 0.1, fig2g would be reproduced.
4. When no reading matches, the protocol does not say what goes under `measured`. I recorded the first reading the criterion lists.
5. Two criteria have no partial clause (fig2g, figs3a). I applied the protocol's general definition of partially_reproduced.
6. scramble-mantel-null is to be judged "under the reading that reproduces fig5f", but no reading does. I used the first reading and said so in the notes.
7. There is no rule for an outside procedure whose output is unavailable (patternize). I treated it as an assumption with a stand-in, not a block.
8. Severity: a whole session whose onsets are visibly collapsed fits both "evident from the values" (minor) and "main analysis blocked" (major). I rated it major.

**(4) Runtime and failures**

The run took about 1 h 25 min (05:50 to about 07:15 UTC). The notebook takes 7.3 min with about 0.6 GB peak memory, and its outputs were identical across three runs. A few statsmodels mixed-model convergence warnings appear; the reported fits completed. Nothing was blocked for time.

The sandbox left untracked device files in the repository root (`.bashrc`, `.gitconfig`, `.mcp.json`, `scripts` and others). They existed before this run started and are not part of the attempt; I left them alone, so check the workflow does not commit them.

## End of run

100 turns, 74 minutes, $9.81 at API prices, result: success.
