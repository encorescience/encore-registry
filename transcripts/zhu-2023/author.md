# zhu-2023 · author · run 48232144930

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat docs/protocol.md; ls; ls entries claims attempts paper
```

```
<persisted-output>
Output too large (70.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/bcd8248b-70ab-42a0-92ec-449e085cd4a0/tool-results/bnyig4qv1.txt

Preview (first 2KB):
Wed Dec  9 05:04:57 UTC 2026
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
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/bcd8248b-70ab-42a0-92ec-449e085cd4a0/tool-results/bnyig4qv1.txt"
}
```

```
1	Wed Dec  9 05:04:57 UTC 2026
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
[... 982 more lines not kept]
```

**Agent calls Bash**

```bash
ls paper entries/fouke-2025 papers/datasets/zhu-2023.yaml; cat papers/datasets/zhu-2023.yaml; cat claims/zhu-2023.yaml; ls questions | grep zhu; ls attempts | grep zhu
```

```
<persisted-output>
Output too large (67.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/bcd8248b-70ab-42a0-92ec-449e085cd4a0/tool-results/biplae23t.txt

Preview (first 2KB):
papers/datasets/zhu-2023.yaml

entries/fouke-2025:
README.md
entry.yaml
omr.py
reproduce_fouke_2025.ipynb
requirements.in
requirements.lock.txt

paper:
10.1038-s41593-023-01453-x.txt
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.1038/s41593-023-01453-x
title: Activity map of a cortico-cerebellar loop underlying motor planning
[... 26 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/bcd8248b-70ab-42a0-92ec-449e085cd4a0/tool-results/biplae23t.txt"
}
```

```
1	papers/datasets/zhu-2023.yaml
2	
3	entries/fouke-2025:
4	README.md
5	entry.yaml
6	omr.py
7	reproduce_fouke_2025.ipynb
8	requirements.in
9	requirements.lock.txt
10	
11	paper:
12	10.1038-s41593-023-01453-x.txt
13	# The datasets this paper is tested on (docs/paper-first.md).
14	schema_version: 1
15	paper: doi:10.1038/s41593-023-01453-x
16	title: Activity map of a cortico-cerebellar loop underlying motor planning
17	datasets:
18	- archive: dandi
19	  id: '000572'
20	  relation: primary
[... 825 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/bcd8248b-70ab-42a0-92ec-449e085cd4a0/tool-results/biplae23t.txt",
 "offset": 846
}
```

```
846	    in 'lick right' trials; partially reproduced when one conjunction spot meets this.
847	- id: ed8f-dentate-misaligned
848	  statement: The regions whose delay-epoch photostimulation affects performance do not match ALM
849	    input-output connectivity through the dentate nucleus.
850	  source: Results, Conjunction regions are required for motor planning of directional licking,
851	    paragraph 4; Extended Data Figure 8f
852	  quote: Finally, the cerebellar regions affecting task performance were misaligned with its ALM
853	    input–output connectivity via the dentate nucleus
854	  statistics:
855	  - about: four spot groups, DN-defined
856	    test: Kruskal-Wallis one-way ANOVA
857	    statistic: H(3) = 10.81
858	    p: 0.0128
859	    n: 3 conjunction, 4 input-dominant, 5 no-connectivity and 4 outside spots
860	  - about: input-dominant against no-connectivity
861	    test: post hoc Mann-Whitney U test
862	    p: 0.032
863	  - about: input-dominant against outside
864	    test: post hoc Mann-Whitney U test
865	    p: 0.029
[... 251 more lines not kept]
```

**Agent**

Read the protocol and the claims file (39 claims). Next I'm looking at the archive docs, the example entry, and the dataset.

**Agent calls Bash**

```bash
cat docs/archives/dandi.md; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in; cat entries/fouke-2025/README.md; cat attempts/fouke-2025-01.yaml | head -150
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
[... 209 more lines not kept]
```

**Agent calls Bash**

```bash
curl -s https://api.dandiarchive.org/api/dandisets/000572/ | python -m json.tool | head -40; curl -s "https://api.dandiarchive.org/api/dandisets/000572/versions/" | python -m json.tool | head -60
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; curl -s "https://api.dandiarchive.org/api/dandisets/000572/versions/0.230826.0140/" > meta.json; python -c "
import json;m=json.load(open('meta.json'));print(m.get('description'));print(m.get('relatedResource'));print(m.get('assetsSummary'))"
python - <<'EOF'
import requests,json
url="https://api.dandiarchive.org/api/dandisets/000572/versions/0.230826.0140/assets/?page_size=1000"
r=requests.get(url).json()
print(r['count'])
json.dump(r['results'],open('assets.json','w'))
for a in r['results']: print(a['path'], round(a['size']/1e9,2))
EOF
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR && uv venv -q env && . env/bin/activate && uv pip install -q pynwb remfile h5py numpy scipy pandas requests matplotlib scikit-learn statsmodels jupyter nbformat 2>&1 | tail -2; python -c "import pynwb;print(pynwb.__version__)"
```

```
4.2.0
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . env/bin/activate && python - <<'EOF'
import requests,json,collections
url="https://api.dandiarchive.org/api/dandisets/000572/versions/0.230826.0140/assets/?page_size=1000"
r=requests.get(url).json()
print(r['count'], r['next'])
json.dump(r['results'],open('assets.json','w'))
subs=collections.Counter(a['path'].split('/')[0] for a in r['results'])
print(len(subs)); print(subs)
for a in r['results'][:15]: print(a['path'], round(a['size']/1e9,2))
import numpy as np
s=np.array([a['size'] for a in r['results']])/1e9; print(s.min(), np.median(s), s.max())
EOF
```

```
289 None
37
Counter({'sub-BAYLORZJP01': 25, 'sub-BAYLORNL45Z': 17, 'sub-BAYLORNL58Z': 17, 'sub-BAYLORNL54Z': 15, 'sub-BAYLORNL59Z': 15, 'sub-BAYLORNL46Z': 14, 'sub-BAYLORNL28': 12, 'sub-BAYLORNL49Z': 11, 'sub-BAYLORNL29': 10, 'sub-BAYLORNL30': 10, 'sub-BAYLORNL56Z': 10, 'sub-BAYLORNL27': 9, 'sub-BAYLORNL33Z': 9, 'sub-BAYLORNL23': 8, 'sub-BAYLORNL25': 8, 'sub-BAYLORNL35Z': 8, 'sub-BAYLORNL47Z': 7, 'sub-BAYLORZJA01': 6, 'sub-BAYLORZJA02': 6, 'sub-BAYLORZJA05': 6, 'sub-BAYLORZJA06': 6, 'sub-BAYLORZJA07': 6, 'sub-BAYLORZJA08': 6, 'sub-BAYLORZJC04': 6, 'sub-BAYLORNL24': 5, 'sub-BAYLORNL53Z': 5, 'sub-BAYLORZJA04': 5, 'sub-BAYLORZJC01': 5, 'sub-BAYLORNL57Z': 4, 'sub-BAYLORZJA03': 4, 'sub-BAYLORZJC02': 4, 'sub-BAYLORZJC05': 3, 'sub-BAYLORNL39Z': 2, 'sub-BAYLORZJA09': 2, 'sub-BAYLORNL50Z': 1, 'sub-BAYLORNL60Z': 1, 'sub-BAYLORNL61Z': 1})
sub-BAYLORNL23/sub-BAYLORNL23_ses-20190225_ecephys+ogen.nwb 0.85
sub-BAYLORNL23/sub-BAYLORNL23_ses-20190226_ecephys+ogen.nwb 0.68
sub-BAYLORNL23/sub-BAYLORNL23_ses-20190228_ecephys+ogen.nwb 0.9
sub-BAYLORNL23/sub-BAYLORNL23_ses-20190301_ecephys+ogen.nwb 0.85
sub-BAYLORNL23/sub-BAYLORNL23_ses-20190318_ecephys+ogen.nwb 0.97
sub-BAYLORNL23/sub-BAYLORNL23_ses-20190319_ecephys+ogen.nwb 0.68
sub-BAYLORNL23/sub-BAYLORNL23_ses-20190320_ecephys+ogen.nwb 0.7
sub-BAYLORNL23/sub-BAYLORNL23_ses-20190321_ecephys+ogen.nwb 0.84
sub-BAYLORNL24/sub-BAYLORNL24_ses-20190131_ecephys+ogen.nwb 1.04
sub-BAYLORNL24/sub-BAYLORNL24_ses-20190130_ecephys+ogen.nwb 0.73
sub-BAYLORNL24/sub-BAYLORNL24_ses-20190201_ecephys+ogen.nwb 0.45
sub-BAYLORNL24/sub-BAYLORNL24_ses-20190205_ecephys+ogen.nwb 1.05
sub-BAYLORNL24/sub-BAYLORNL24_ses-20190206_ecephys+ogen.nwb 0.76
sub-BAYLORNL25/sub-BAYLORNL25_ses-20190130_ecephys+ogen.nwb 1.17
sub-BAYLORNL25/sub-BAYLORNL25_ses-20190131_ecephys+ogen.nwb 0.78
0.390684824 1.084969224 2.681856028
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . env/bin/activate && cat > open1.py <<'EOF'
import json,sys,remfile,h5py,pynwb,time,requests
assets=json.load(open('assets.json'))
p=sys.argv[1]
a=[x for x in assets if x['path']==p][0]
url=f"https://api.dandiarchive.org/api/assets/{a['asset_id']}/download/"
t=time.time()
f=remfile.File(url); h=h5py.File(f,'r')
io=pynwb.NWBHDF5IO(file=h,load_namespaces=True); nwb=io.read()
print(nwb)
print('desc',nwb.session_description, nwb.experiment_description)
print(nwb.subject)
print('acq',list(nwb.acquisition)); print('proc',{k:list(v.data_interfaces) for k,v in nwb.processing.items()})
print('stim',list(nwb.stimulus)); print('intervals',list(nwb.intervals))
print('devices',list(nwb.devices)); print('ogen',list(nwb.ogen_sites))
print('egroups',{k:(v.description,v.location) for k,v in nwb.electrode_groups.items()})
tr=nwb.trials
print(tr.colnames); 
for c in tr.colnames: print(c, tr[c].description, tr[c].data[:5])
print(len(tr))
u=nwb.units; print(u.colnames, len(u))
for c in u.colnames:
  try: print(c, u[c].description)
  except Exception as e: print(c,e)
el=nwb.electrodes; print(el.colnames, len(el)); print(el.to_dataframe().head(3).T)
print(time.time()-t)
EOF
python open1.py sub-BAYLORNL23/sub-BAYLORNL23_ses-20190225_ecephys+ogen.nwb 2>&1 | head -150
```

```
/tmp/claude-1001/env/lib/python3.13/site-packages/hdmf/container.py:620: UserWarning: DynamicTableRegion values [52 52 52 ... 52 52 52] are out of bounds for <class 'pynwb.ecephys.ElectrodesTable'> 'electrodes'.
  warn(error_msg)
root pynwb.file.NWBFile at 0x138549497152576
Fields:
  analysis: {
    unit10SS <class 'pynwb.ecephys.SpikeEventSeries'>,
    unit11SS <class 'pynwb.ecephys.SpikeEventSeries'>,
    unit12CS <class 'pynwb.ecephys.SpikeEventSeries'>,
    unit12SS <class 'pynwb.ecephys.SpikeEventSeries'>,
    unit1SS <class 'pynwb.ecephys.SpikeEventSeries'>,
    unit2SS <class 'pynwb.ecephys.SpikeEventSeries'>,
    unit3SS <class 'pynwb.ecephys.SpikeEventSeries'>,
    unit4SS <class 'pynwb.ecephys.SpikeEventSeries'>,
    unit5SS <class 'pynwb.ecephys.SpikeEventSeries'>,
    unit6SS <class 'pynwb.ecephys.SpikeEventSeries'>,
    unit7SS <class 'pynwb.ecephys.SpikeEventSeries'>,
    unit8SS <class 'pynwb.ecephys.SpikeEventSeries'>,
    unit9SS <class 'pynwb.ecephys.SpikeEventSeries'>
  }
  data_collection: extracellularDataType: sorted spike times, spike waveform snipets, spike band voltage traces
[... 129 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . env/bin/activate && cat > h5list.py <<'EOF'
import json,sys,remfile,h5py
assets=json.load(open('assets.json'))
p=sys.argv[1]
a=[x for x in assets if x['path']==p][0]
url=f"https://api.dandiarchive.org/api/assets/{a['asset_id']}/download/"
h=h5py.File(remfile.File(url),'r')
def v(name,o):
    if isinstance(o,h5py.Dataset):
        if name.startswith('analysis/') and not name.startswith('analysis/unit1SS') and not name.startswith('analysis/unit12CS'): return
        print(name,o.shape,o.dtype, dict((k,str(v)[:80]) for k,v in o.attrs.items() if k not in('namespace','object_id')))
h.visititems(v)
EOF
python h5list.py sub-BAYLORNL23/sub-BAYLORNL23_ses-20190225_ecephys+ogen.nwb 2>&1 | grep -v "^general/devices"
```

```
analysis/unit12CS/control (1,) uint64 {}
analysis/unit12CS/control_description (1,) object {}
analysis/unit12CS/data (4897,) float64 {'conversion': '1.0', 'offset': '0.0', 'resolution': '-1.0', 'unit': 'volts'}
analysis/unit12CS/electrodes (4897,) int64 {'description': 'Electrodes involved with these spike events', 'neurodata_type': 'DynamicTableRegion', 'table': '<HDF5 object reference>'}
analysis/unit12CS/timestamps (4897,) float64 {'interval': '1', 'unit': 'second'}
analysis/unit1SS/control (1,) uint64 {}
analysis/unit1SS/control_description (1,) object {}
analysis/unit1SS/data (36355,) float64 {'conversion': '1.0', 'offset': '0.0', 'resolution': '-1.0', 'unit': 'volts'}
analysis/unit1SS/electrodes (36355,) int64 {'description': 'Electrodes involved with these spike events', 'neurodata_type': 'DynamicTableRegion', 'table': '<HDF5 object reference>'}
analysis/unit1SS/timestamps (36355,) float64 {'interval': '1', 'unit': 'second'}
file_create_date (1,) object {}
general/data_collection () object {}
general/experiment_description () object {}
general/experimenter (1,) object {}
general/extracellular_ephys/electrodes/filtering (52,) object {'description': 'description of hardware filtering', 'neurodata_type': 'VectorData'}
general/extracellular_ephys/electrodes/group (52,) object {'description': 'a reference to the ElectrodeGroup this electrode is a part of', 'neurodata_type': 'VectorData'}
general/extracellular_ephys/electrodes/group_name (52,) object {'description': 'the name of the ElectrodeGroup this electrode is a part of', 'neurodata_type': 'VectorData'}
general/extracellular_ephys/electrodes/id (52,) int64 {'neurodata_type': 'ElementIdentifiers'}
general/extracellular_ephys/electrodes/imp (52,) float64 {'description': 'the impedance of the channel', 'neurodata_type': 'VectorData'}
general/extracellular_ephys/electrodes/location (52,) object {'description': 'the location of channel within the subject e.g. brain region', 'neurodata_type': 'VectorData'}
[... 74 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . env/bin/activate && cat > survey.py <<'EOF'
import json,remfile,h5py,numpy as np,pickle,time
from concurrent.futures import ThreadPoolExecutor
assets=json.load(open('assets.json'))
def s(x):
    x=x[()]
    return x.decode() if isinstance(x,bytes) else x
def one(a):
    url=f"https://api.dandiarchive.org/api/assets/{a['asset_id']}/download/"
    for k in range(3):
      try:
        h=h5py.File(remfile.File(url),'r')
        r={'path':a['path'],'size':a['size']}
        g=h['general']
        r['subject']=s(g['subject/subject_id']); r['genotype']=s(g['subject/genotype']); r['sex']=s(g['subject/sex'])
        r['exp']=s(g['experiment_description']); r['dc']=s(g['data_collection']) if 'data_collection' in g else None
        r['egroups']={k:(v.attrs.get('description'),v.attrs.get('location')) for k,v in g['extracellular_ephys'].items() if k!='electrodes'}
        e=g['extracellular_ephys/electrodes']
        r['el_xyz']=np.unique(np.c_[e['x'][:],e['y'][:],e['z'][:]],axis=0)
        r['el_loc']=list(set(v.decode() if isinstance(v,bytes) else v for v in e['location'][:]))
        r['el_n']=len(e['id'])
        r['el_groupname']=list(set(v.decode() if isinstance(v,bytes) else v for v in e['group_name'][:]))
        r['ogen']={k:(s(v['description']),s(v['location'])) for k,v in g['optogenetics'].items()} if 'optogenetics' in g else {}
        t=h['intervals/trials']
        r['trials']={c:t[c][:] for c in t.keys() if c not in ('timeseries','timeseries_index')}
        r['pst_desc']=t['PhotostimulationType'].attrs['description']
        u=h['units']
        r['units_cols']=list(u.keys())
        r['spk_idx']=u['spike_times_index'][:] if 'spike_times_index' in u else None
        r['unit_ids']=u['id'][:]
        an=h['analysis'] if 'analysis' in h else {}
        r['analysis']={k:an[k]['data'].shape for k in an.keys()}
        r['stim']=list(h['stimulus/presentation'].keys()) if 'stimulus/presentation' in h else []
        r['acq']=list(h['acquisition'].keys()) if 'acquisition' in h else []
        r['proc']=list(h['processing'].keys()) if 'processing' in h else []
        return r
      except Exception as ex:
        err=repr(ex); time.sleep(2)
    return {'path':a['path'],'error':err}
t=time.time()
with ThreadPoolExecutor(12) as ex: res=list(ex.map(one,assets))
pickle.dump(res,open('survey.pkl','wb'))
print(time.time()-t, sum('error' in r for r in res))
EOF
python survey.py
```

```
586.2131536006927 0
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . env/bin/activate && python - <<'EOF'
import pickle,collections,numpy as np
res=pickle.load(open('survey.pkl','rb'))
print(collections.Counter(r['genotype'] for r in res))
print(collections.Counter(r['exp'] for r in res))
print(collections.Counter(str(r['dc']) for r in res).most_common(10))
print(collections.Counter(tuple(r['el_loc']) for r in res))
print(collections.Counter(len(r['egroups']) for r in res))
print(collections.Counter(tuple(sorted(r['units_cols'])) for r in res))
print(collections.Counter(tuple(r['stim']) for r in res), collections.Counter(tuple(r['acq']) for r in res),collections.Counter(tuple(r['proc']) for r in res))
print(collections.Counter(str(r['ogen']) for r in res).most_common(10))
print(collections.Counter(r['pst_desc'][:200] for r in res))
EOF
```

```
Counter({'animalStrain: 006207, 0212569\nanimalGeneModification: Tg(Pcp2-cre)1Amc, Rosa-CAG-LSL-ChR2(H134R)-EYFP-WPRE\nanimalGeneCopy: [1], [1]\nanimalGeneticBackground: unidentified': 247, 'animalStrain: 4367070, 0212569\nanimalGeneModification: Tg(Sim1-cre)KJ18Gsat, Rosa-CAG-LSL-ChR2(H134R)-EYFP-WPRE\nanimalGeneCopy: [1], [1]\nanimalGeneticBackground: unidentified': 25, 'animalStrain: 006207, 0212569\nanimalGeneModification: Tg(Pcp2-cre)1Amc, Rosa-CAG-LSL-ChR2(H134R)-EYFP-WPRE\nanimalGeneCopy: [0], [1]\nanimalGeneticBackground: unidentified': 17})
Counter({'experimentType: behavior, extracellular, photostim\nreferenceAtlas: Allen Reference Atlas\ntask_keyword: detection, discrimination, lick Left lick Right, delay, somatosensory, motor, response, reward': 183, 'experimentType: behavior, extracellular\nreferenceAtlas: Allen Reference Atlas\ntask_keyword: detection, discrimination, lick Left lick Right, delay, somatosensory, motor, response, reward': 81, 'experimentType: passive, extracellular, photostim\nreferenceAtlas: Allen Reference Atlas\ntask_keyword: detection, discrimination, lick Left lick Right, delay, somatosensory, motor, response, reward': 25})
[('extracellularDataType: sorted spike times, spike waveform snipets, spike band voltage traces\ncellType: Identified PC, others\nidentificationMethod: SS and CS spike waveforms and cross-correlogram, spike waveforms\namplifierRolloff: \nspikeSorting: manual:matclust\nADunit: 14 bits', 289)]
Counter({('Left cerebellar cortex',): 289})
Counter({1: 289})
Counter({('id', 'spike_times', 'spike_times_index', 'trials', 'trials_index'): 289})
Counter({('aom_input_trace', 'laser_power'): 289}) Counter({(): 289}) Counter({(): 289})
[("{'photostim': ('stimulationMethod: Galvo scanning\\nphotostimCoordinates: -2.5        -2.5\\nidentificationMethod: stereotaxic coordinate from lambda', 'left Cb')}", 54), ("{'photostim': ('stimulationMethod: Galvo scanning\\nphotostimCoordinates: -2        -0.5\\nidentificationMethod: stereo
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . env/bin/activate && python - <<'EOF'
import pickle,collections,numpy as np,re
res=pickle.load(open('survey.pkl','rb'))
nu=0; sub=collections.defaultdict(int)
for r in res:
    r['sim1']='Sim1' in r['genotype']; r['nocre']='[0], [1]' in r['genotype']
    an=r['analysis']; names=list(an)
    r['nSS']=sum(n.endswith('SS') for n in names); r['nCS']=sum(n.endswith('CS') for n in names); r['nother']=len(names)-r['nSS']-r['nCS']
    r['nu']=len(r['unit_ids'])
print('sample analysis names', [list(r['analysis'])[:5] for r in res[::60]])
for grp,f in [('pcp2',lambda r: not r['sim1'] and not r['nocre']),('nocre',lambda r:r['nocre']),('sim1',lambda r:r['sim1'])]:
    rr=[r for r in res if f(r)]
    print(grp,len(rr),'subjects',len(set(r['subject'] for r in rr)),'units',sum(r['nu'] for r in rr),'analysis series',sum(len(r['analysis']) for r in rr),'SS',sum(r['nSS'] for r in rr),'CS',sum(r['nCS'] for r in rr),'other',sum(r['nother'] for r in rr))
    print(' subjects', sorted(set(r['subject'] for r in rr)))
    print(' exp',collections.Counter(r['exp'].split('\n')[0] for r in rr))
# do units rows equal analysis series?
print(collections.Counter(r['nu']-len(r['analysis']) for r in res))
# penetrations
print(collections.Counter(len(r['el_xyz']) for r in res))
print(collections.Counter(str(r['egroups'])[:300].count('penetrationN') for r in res))
pen=collections.Counter(re.search(r'penetrationN: (\S+)',list(r['egroups'].values())[0][0]).group(1) for r in res); print(pen)
print(list(res[5]['egroups'].values())[0][0])
EOF
```

```
sample analysis names [['unit10SS', 'unit11SS', 'unit12CS', 'unit12SS', 'unit1SS'], ['unit1SS', 'unit2SS', 'unit3SS'], ['unit1SS', 'unit2SS', 'unit3SS'], ['unit1SS', 'unit2SS', 'unit3SS', 'unit4SS'], ['unit1SS', 'unit2SS', 'unit3CS', 'unit3SS', 'unit4CS']]
pcp2 247 subjects 35 units 1593 analysis series 1593 SS 1365 CS 228 other 0
 subjects ['BAYLORNL23', 'BAYLORNL24', 'BAYLORNL25', 'BAYLORNL27', 'BAYLORNL28', 'BAYLORNL29', 'BAYLORNL30', 'BAYLORNL33Z', 'BAYLORNL35Z', 'BAYLORNL39Z', 'BAYLORNL45Z', 'BAYLORNL46Z', 'BAYLORNL47Z', 'BAYLORNL49Z', 'BAYLORNL50Z', 'BAYLORNL53Z', 'BAYLORNL54Z', 'BAYLORNL56Z', 'BAYLORNL57Z', 'BAYLORNL59Z', 'BAYLORNL60Z', 'BAYLORNL61Z', 'BAYLORZJA01', 'BAYLORZJA02', 'BAYLORZJA03', 'BAYLORZJA04', 'BAYLORZJA05', 'BAYLORZJA06', 'BAYLORZJA07', 'BAYLORZJA08', 'BAYLORZJA09', 'BAYLORZJC01', 'BAYLORZJC02', 'BAYLORZJC04', 'BAYLORZJC05']
 exp Counter({'experimentType: behavior, extracellular, photostim': 183, 'experimentType: behavior, extracellular': 64})
nocre 17 subjects 1 units 108 analysis series 108 SS 86 CS 22 other 0
 subjects ['BAYLORNL58Z']
 exp Counter({'experimentType: behavior, extracellular': 17})
sim1 25 subjects 1 units 265 analysis series 265 SS 265 CS 0 other 0
 subjects ['BAYLORZJP01']
 exp Counter({'experimentType: passive, extracellular, photostim': 25})
Counter({0: 289})
Counter({1: 289})
Counter({1: 289})
Counter({'1': 35, '3': 32, '2': 31, '4': 31, '5': 27, '6': 24, '7': 17, '8': 15, '9': 14, '10': 13, '11': 11, '12': 9, '13': 6, '15': 6, '14': 5, '16': 3, '17': 3, '18': 2, '22': 1, '21': 1, '23': 1, '20': 1, '19': 1})
recordingCoordinates: -2.5             -3           1500
recordingMarker: stereotaxic coordinate from lambda
recordingType: acute
penetrationN: 6
groundCoordinates: [1 -1  1]
referenceCoordinates: []
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . env/bin/activate && python - <<'EOF'
import pickle,collections,numpy as np,re
res=pickle.load(open('survey.pkl','rb'))
tot=collections.Counter(); mism=0
for r in res:
    names=list(r['analysis'])
    nums=collections.defaultdict(set)
    for n in names:
        m=re.match(r'unit(\d+)(SS|CS)$',n); nums[int(m.group(1))].add(m.group(2))
    g='sim1' if 'Sim1' in r['genotype'] else ('nocre' if '[0], [1]' in r['genotype'] else 'pcp2')
    tot[(g,'units')]+=len(nums); tot[(g,'PC')]+=sum(v=={'SS','CS'} for v in nums.values()); tot[(g,'CSonly')]+=sum(v=={'CS'} for v in nums.values())
    tot[(g,'sessions')]+=1
    cnt=np.diff(np.r_[0,r['spk_idx']])
    # order of units rows vs analysis
    lens=[r['analysis'][n][0] for n in names]
    if sorted(cnt)!=sorted(lens): mism+=1
    tot[(g,'pen')]+=0
print(tot, 'count mismatch',mism)
r=res[0]; print(np.diff(np.r_[0,r['spk_idx']]), {n:r['analysis'][n][0] for n in r['analysis']}, r['unit_ids'])
pens=set()
for r in res:
    if 'Sim1' in r['genotype']: continue
    d=list(r['egroups'].values())[0][0]
    pens.add((r['subject'],re.search(r'penetrationN: (\S+)',d).group(1)))
print('distinct subject-penetrations',len(pens))
xy=set()
for r in res:
    if 'Sim1' in r['genotype']: continue
    xy.add((r['subject'],tuple(r['el_xyz'][0])))
print('distinct subject-coords',len(xy))
EOF
```

```
Counter({('pcp2', 'units'): 1365, ('sim1', 'units'): 265, ('pcp2', 'sessions'): 247, ('pcp2', 'PC'): 228, ('nocre', 'units'): 86, ('sim1', 'sessions'): 25, ('nocre', 'PC'): 22, ('nocre', 'sessions'): 17, ('pcp2', 'CSonly'): 0, ('pcp2', 'pen'): 0, ('nocre', 'CSonly'): 0, ('nocre', 'pen'): 0, ('sim1', 'PC'): 0, ('sim1', 'CSonly'): 0, ('sim1', 'pen'): 0}) count mismatch 0
[ 36355  27863   3572   6499   1775   8112   5247  23527  23875  33019
   1205   4897 345401] {'unit10SS': 33019, 'unit11SS': 1205, 'unit12CS': 4897, 'unit12SS': 345401, 'unit1SS': 36355, 'unit2SS': 27863, 'unit3SS': 3572, 'unit4SS': 6499, 'unit5SS': 1775, 'unit6SS': 8112, 'unit7SS': 5247, 'unit8SS': 23527, 'unit9SS': 23875} [ 1  2  3  4  5  6  7  8  9 10 11 12 13]
distinct subject-penetrations 264
distinct subject-coords 247
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd paper && wc -c *.txt; grep -n -i -E "pole movement|time zero|photostimulation trials|10–20%|Fig. 5|epoch onset|early lick|reaction time|42 sessions|four spots|Silhouette|downsampl|102|z-score|matclust|Purkinje cell spike sorting|penetration" 10.1038-s41593-023-01453-x.txt | cut -c1-400 | head -80
```

```
174084 10.1038-s41593-023-01453-x.txt
51:Single pontine neurons send divergent projections to cerebellar cortex. a . Two-colored anterograde tracer injections in the medial and lateral ALM to map ALM-recipient pons. Left, registered coronal section showing a medial (cyan) and lateral (magenta) ALM injection site in CCF. Scale bar, 1 mm. Right, labeling in the basal pontine nuclei. Inset, zoom in of pontine labeling. White shows overla
55:a . Two-colored anterograde tracer injections in the medial and lateral ALM to map ALM-recipient pons. Left, registered coronal section showing a medial (cyan) and lateral (magenta) ALM injection site in CCF. Scale bar, 1 mm. Right, labeling in the basal pontine nuclei. Inset, zoom in of pontine labeling. White shows overlap between medial and lateral ALM projection zones. Scale bar, 1 mm. b . 
77:We surveyed activity across the cerebellar cortex using silicon probe recordings during a delayed response task. Mice discriminated object location during a sample epoch and reported choice using directional licking (‘lick left’ or ‘lick right’). A delay epoch separated sensory stimulus and motor response, and mice had to use short-term memory to produce the correct licking response (Fig. 2a ).
79:An activity map of cerebellar cortex during motor planning of directional licking. a , Delayed response task. The mouse reported the location of a pole by directional licking after a delay epoch. b , Silicon probe recording in cerebellar cortex and registration of an example unit. Left, recordings are performed in L7-cre mice crossed with Ai32 mice. The probe was painted with fluorescent dye. M
83:a , Delayed response task. The mouse reported the location of a pole by directional licking after a delay epoch. b , Silicon probe recording in cerebellar cortex and registration of an example unit. Left, recordings are performed in L7-cre mice crossed with Ai32 mice. The probe was painted with fluorescent dye. Middle, linear arrangement of 32 recording
[... 27 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '263,283p;341,392p' 10.1038-s41593-023-01453-x.txt
```

```
## Behavior

The behavioral task and training have been described previously 64 , 65 . The stimulus was a metal pin (0.9 mm in diameter), presented at one of two possible positions (Fig. 2a ). The two pole positions were 5 mm apart along the anterior–posterior axis. The posterior pole position was 5 mm from the whisker pad. A two-spout lickport (4.5 mm between spouts) was used to deliver water rewards and record licks. Behavioral data were acquired using commercial hardware and software (Bpod, Sanworks). At the start of each trial, the vertical pole was moved into reach of the whiskers (0.2 s travel time) where it remained for 1 s, after which it was retracted (retraction time 0.2 s). The sample epoch was defined as the time between the pole movement onset to 0.1 s after the pole retraction onset (1.3 s; Fig. 2a ). Mice touched the object at both pole positions, typically with a different set of whiskers. The delay epoch (1.3 s) followed the sample epoch. An auditory ‘go’ cue indicated the end of the delay epoch (pure tone, 3.4 kHz, 0.1 s). Licking early during the trial was punished by a loud alarm sound (0.05 s) and a brief timeout (1–1.2 s). Licking the correct lickport after the ‘go’ cue led to a liquid reward (2–4 μl). Licking the incorrect lickport triggered a timeout (2–6 s). Trials in which mice did not lick within a 1.5-s window after the ‘go’ cue (‘ignore’) were rare and typically occurred at the end of a session. Reaction time was from the ‘go’ cue onset to the first lickport contact.

## Photostimulation

## Cerebellar photostimulation

Light from a 473-nm laser (UltraLasers, MBL-FN-473-300mW) was controlled by an acousto-optical modulator (AOM; Quanta Tech, MTS110-A3-VIS), and focused onto the skull or brain surface (beam diameter: 400 µm at 4σ). The photostimulus had a near sinusoidal temporal profile (40 Hz) with a linear attenuation in intensity over the last 100 ms (duration: 0.4 s + 0.1 s ramp). The power values reported are the average powers. To 
[... 63 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . env/bin/activate && python - <<'EOF'
import pickle,collections,numpy as np,pandas as pd
res=pickle.load(open('survey.pkl','rb'))
pd.set_option('display.width',250); pd.set_option('display.max_columns',30)
for i in [0,100]:
    r=res[i]; t=r['trials']; print(r['path'], r['exp'].split('\n')[0])
    df=pd.DataFrame({k:(v if v.ndim==1 else list(map(tuple,v))) for k,v in t.items()})
    print(df.head(8)); print(df.describe().T)
    print('PST',collections.Counter(t['PhotostimulationType']), 'Stim',collections.Counter(t['StimTrials']),'Good',collections.Counter(t['GoodTrials']))
    out=t['HitR'].astype(int)+t['HitL']+t['ErrR']+t['ErrL']+t['NoLickR']+t['NoLickL']; print('outcome flags per trial',collections.Counter(out), 'early&hit',np.sum(t['LickEarly']&(t['HitR']|t['HitL'])))
# global
allp=collections.Counter(); 
for r in res: allp.update(r['trials']['PhotostimulationType'].tolist())
print(allp)
print(collections.Counter(np.isnan(r['trials']['CueTime'][:,0]).mean().round(2) for r in res))
EOF
```

```
sub-BAYLORNL23/sub-BAYLORNL23_ses-20190225_ecephys+ogen.nwb experimentType: behavior, extracellular, photostim
         CueTime   ErrL   ErrR  GoodTrials   HitL   HitR  LickEarly  NoLickL  NoLickR  PhotostimulationType  PoleInTime  PoleOutTime  StimTrials  id  start_time   stop_time
0  (nan, 3.9896)  False  False       False  False  False      False    False    False                   0.0         NaN          NaN       False   1    2006.751  2011.75095
1  (nan, 5.0864)  False  False       False  False  False      False    False    False                   0.0         NaN          NaN       False   2    2016.330  2021.32995
2  (nan, 3.4677)  False  False       False  False  False      False    False    False                   0.0         NaN          NaN       False   3    2026.730  2031.72995
3  (nan, 3.8951)  False  False       False  False  False      False    False    False                   0.0         NaN          NaN       False   4    2035.497  2040.49695
4    (nan, 3.17)  False  False       False  False  False      False    False    False                   0.0         NaN          NaN       False   5    2051.286  2056.28595
5    (nan, 3.17)  False  False       False  False  False      False    False    False                   0.0         NaN          NaN       False   6    2066.244  2071.24395
6    (nan, 3.17)  False  False       False  False  False      False    False    False                   0.0         NaN          NaN       False   7    2081.371  2086.37095
7  (nan, 5.6407)  False  False       False  False  False      False    False    False                   0.0         NaN          NaN       False   8    2089.955  2094.95495
                      count         mean         std         min         25%         50%         75%         max
PhotostimulationType  258.0     0.158915    0.366307     0.00000     0.00000     0.00000     0.00000     1.00000
PoleInTime            141.0     0.570000    0.000000     0.57000     0.57000     0.57000     0.57000     0
[... 28 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . env/bin/activate && cat > insp.py <<'EOF'
import json,remfile,h5py,numpy as np,pickle,time
assets=json.load(open('assets.json')); res=pickle.load(open('survey.pkl','rb'))
r=res[0]; a=[x for x in assets if x['path']==r['path']][0]
h=h5py.File(remfile.File(f"https://api.dandiarchive.org/api/assets/{a['asset_id']}/download/"),'r')
lp=h['stimulus/presentation/laser_power']; ts=lp['timestamps']
print(ts[:5], ts[-3:], ts.shape, (ts[-1]-ts[0])/(ts.shape[0]-1))
print(h['stimulus/presentation/laser_power'].attrs.get('description'), h['stimulus/presentation/aom_input_trace'].attrs.get('description'))
print(dict(h['stimulus/presentation/laser_power'].attrs))
t=r['trials']; st=t['start_time']
idx=np.where(t['PhotostimulationType']==1)[0][:4]
for i in idx:
    # assume per-trial blocks of 100000 samples?
    j=np.searchsorted(ts[:],st[i]) if False else None
TS=ts[:]
d=np.diff(TS); print('dt unique', np.unique(np.round(d,6))[:10], 'n jumps', (d>0.01).sum())
for i in idx:
    j0=np.searchsorted(TS,st[i]); j1=np.searchsorted(TS,st[i]+5)
    p=lp['data'][j0:j1]; tt=TS[j0:j1]-st[i]
    on=tt[p>0.05]
    print(i, j0,j1, p.max(), p[p>0].mean() if (p>0).any() else 0, on.min() if len(on) else None, on.max() if len(on) else None, t['PoleOutTime'][i])
u=h['units']; sp=u['spike_times'][:]; tr=u['trials'][:]; print(sp[:5], tr[:5], sp.min(), sp.max(), st.min(), r['trials']['stop_time'].max())
EOF
python insp.py
```

```
[2006.751   2006.75105 2006.7511  2006.75115 2006.7512 ] [5096.35185 5096.3519  5096.35195] (25800000,) 0.00011975197944775115
laser power delivered to tissue (mW) voltage input to AOM
{'comments': 'no comments', 'description': 'laser power delivered to tissue (mW)', 'namespace': 'core', 'neurodata_type': 'OptogeneticSeries', 'object_id': 'cef2460c-c8b4-4bf4-8a4c-6df60bc1cb78'}
dt unique [5.00000e-05 3.45605e+00 3.47305e+00 3.48605e+00 3.49005e+00 3.50805e+00
 3.51105e+00 3.51205e+00 3.52305e+00 3.52605e+00] n jumps 257
42 4200000 4300000 nan 0.07236607383779574 0.5790000000001783 0.9839499999998225 1.87
43 4300000 4400000 nan 0.07237614826179982 0.5794999999998254 0.9844499999999243 1.87
45 4500000 4600000 nan 0.07236734855240982 0.5792999999998756 0.9842499999999745 1.87
47 4700000 4800000 nan 0.07237009716355675 0.5795000000002801 0.9844499999999243 1.87
[2025.72976671 2026.28983487 2026.45891471 2026.61841402 2027.4711887 ] [3. 3. 3. 3. 3.] 2025.717167954445 5107.102787734985 2006.751 5096.35195
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . env/bin/activate && python - <<'EOF'
import pickle,collections,numpy as np
res=pickle.load(open('survey.pkl','rb'))
C=collections.Counter()
for r in res:
    if 'Sim1' in r['genotype']: continue
    t=r['trials']; n=len(t['start_time'])
    flags=t['HitR'].astype(int)+t['HitL']+t['ErrR']+t['ErrL']+t['NoLickR']+t['NoLickL']
    C['trials']+=n; C['noflag']+=(flags==0).sum(); C['multiflag']+=(flags>1).sum()
    C['nan_polein']+=np.isnan(t['PoleInTime']).sum(); C['noflag&nanpole']+=((flags==0)&np.isnan(t['PoleInTime'])).sum()
    C['good']+=t['GoodTrials'].sum(); C['good&noflag']+=(t['GoodTrials']&(flags==0)).sum()
    c0,c1=t['CueTime'][:,0],t['CueTime'][:,1]; ok=~np.isnan(c0)
    C['cue_eq']+=(np.abs(c0-c1)<1e-6)[ok].sum(); C['cue_ok']+=ok.sum()
    C['cue0_vs_poleout+1.3']+=(np.abs(c0-t['PoleOutTime']-1.3)<0.01)[ok].sum()
    C['cue1_vs_poleout+1.3']+=(np.abs(c1-t['PoleOutTime']-1.3)<0.01).sum()
    C['poleout_ne_1.87']+=(np.abs(t['PoleOutTime']-1.87)>0.01).sum()-np.isnan(t['PoleOutTime']).sum()
    C['stim_ne_pst']+=(t['StimTrials']!=(t['PhotostimulationType']==1)).sum()
    C['pst_nan']+=np.isnan(t['PhotostimulationType']).sum()
    C['early']+=t['LickEarly'].sum(); C['early_good_flag']+=(t['LickEarly']&(flags==1)).sum()
    C['dur']+=0
print(C)
d=collections.Counter(np.round(r['trials']['stop_time']-r['trials']['start_time'],2).tolist().__iter__().__next__() for r in res); print(d)
EOF
```

```
Counter({'trials': 91901, 'cue_eq': np.int64(88051), 'cue_ok': np.int64(88051), 'good': np.int64(83981), 'cue0_vs_poleout+1.3': np.int64(78740), 'cue1_vs_poleout+1.3': np.int64(78740), 'noflag': np.int64(9704), 'early': np.int64(7214), 'early_good_flag': np.int64(7214), 'nan_polein': np.int64(3850), 'noflag&nanpole': np.int64(3850), 'good&noflag': np.int64(2173), 'poleout_ne_1.87': np.int64(400), 'pst_nan': np.int64(268), 'multiflag': np.int64(0), 'stim_ne_pst': np.int64(0), 'dur': 0})
Counter({5.0: 288, nan: 1})
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . env/bin/activate && python - <<'EOF'
import pickle,collections,numpy as np
res=pickle.load(open('survey.pkl','rb'))
D=[];S=[];E=[]
for r in res:
    if 'Sim1' in r['genotype']: continue
    t=r['trials']; d=t['CueTime'][:,1]-t['PoleOutTime']; hit=t['HitR']|t['HitL']
    D+=list(np.round(d[hit&t['GoodTrials']],2)); S+=list(np.round((t['PoleOutTime']-t['PoleInTime'])[hit],2))
print(collections.Counter(D).most_common(12)); print(collections.Counter(S).most_common(6))
# sim1 trials
r=[r for r in res if 'Sim1' in r['genotype']][0]; t=r['trials']
print({k:(v[:6] if v.ndim==1 else v[:3]) for k,v in t.items()}); print(collections.Counter(t['PhotostimulationType']), len(t['start_time']))
print(list(r['egroups'].values()), r['ogen'])
EOF
```

```
[(np.float64(1.3), 55062), (np.float64(2.55), 1314), (np.float64(1.2), 1125), (np.float64(2.73), 65), (np.float64(2.71), 63), (np.float64(2.72), 56), (np.float64(2.7), 53), (np.float64(2.69), 49), (np.float64(2.68), 44), (np.float64(2.74), 41), (np.float64(2.62), 37), (np.float64(2.6), 35)]
[(np.float64(1.3), 58435), (np.float64(0.12), 78), (np.float64(0.2), 66), (np.float64(0.11), 65), (np.float64(0.14), 64), (np.float64(0.33), 63)]
{'CueTime': array([[ nan, 1.77],
       [1.77, 1.77],
       [1.77, 1.77]]), 'ErrL': array([False, False, False, False, False, False]), 'ErrR': array([False, False, False, False, False, False]), 'GoodTrials': array([False, False, False, False, False, False]), 'HitL': array([False, False, False, False, False, False]), 'HitR': array([False, False, False, False, False, False]), 'LickEarly': array([False, False, False, False, False, False]), 'NoLickL': array([False, False, False, False, False, False]), 'NoLickR': array([False, False, False, False, False, False]), 'PhotostimulationType': array([1., 0., 1., 0., 0., 1.]), 'PoleInTime': array([ nan, 0.57, 0.57, 0.57, 0.57, 0.57]), 'PoleOutTime': array([ nan, 1.87, 1.87, 1.87, 1.87, 1.87]), 'StimTrials': array([ True, False,  True, False, False,  True]), 'id': array([1, 2, 3, 4, 5, 6]), 'start_time': array([23.6824, 32.6186, 41.5408, 50.4458, 59.3513, 68.2803]), 'stop_time': array([28.68235, 37.61855, 46.54075, 55.44575, 64.35125, 73.28025])}
Counter({np.float64(1.0): 79, np.float64(0.0): 43}) 122
[('recordingCoordinates: -2.3            -2           827\nrecordingMarker: stereotaxic coordinate from lambda\nrecordingType: acute\npenetrationN: 1\ngroundCoordinates: [1 -1  1]\nreferenceCoordinates: []', 'Left cerebellar cortex')] {'photostim': ('stimulationMethod: Galvo scanning\nphotostimCoordinates: [2.5         1.5]\nidentificationMethod: stereotaxic coordinate from bregma', 'right ALM')}
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . env/bin/activate && python - <<'EOF'
import json,remfile,h5py,numpy as np,pickle,time
assets=json.load(open('assets.json')); res=pickle.load(open('survey.pkl','rb'))
r=res[0]; a=[x for x in assets if x['path']==r['path']][0]
h=h5py.File(remfile.File(f"https://api.dandiarchive.org/api/assets/{a['asset_id']}/download/"),'r')
d=h['stimulus/presentation/laser_power/data']; print(d.chunks, d.compression)
print(h['units/spike_times'].chunks, h['analysis/unit1SS/data'].chunks)
t=time.time(); x=d[4200000+11000:4200000+12000]; print(time.time()-t, np.nanmax(x), np.isnan(x).sum())
a2=h['stimulus/presentation/aom_input_trace/data']; print(np.nanmax(a2[4200000+11000:4200000+20000]))
# power stats across stim trials
t=time.time()
for i in [42,43,45]:
    x=d[i*100000:(i+1)*100000]; 
    print(i, np.isnan(x).sum(), np.nanmax(x), np.nanmean(x[(np.arange(100000)>=11600)&(np.arange(100000)<19600)]))
print(time.time()-t)
EOF
```

```
None None
None None
0.14829754829406738 0.13594916912570426 822
1.385498046875
42 96901 0.13648350088002295 0.07518133980030034
43 96901 0.13675166495754892 0.07535161438190476
45 96901 0.13675166495754892 0.07528548586571707
0.4473879337310791
Shell cwd was reset to
```

**Agent calls Bash**

```bash
sed -n '173,181p' paper/10.1038-s41593-023-01453-x.txt | cut -c1-2500
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
date -u; mkdir -p entries/zhu-2023; ls tools; python tools/entry.py --help 2>&1 | head -20; grep -n "python" entries/fouke-2025/entry.yaml; head -c 1500 entries/fouke-2025/omr.py
```

```
Wed Dec  9 05:18:44 UTC 2026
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
build_openneuro_targets.py
build_osf_targets.py
build_physionet_targets.py
build_reuse_targets.py
build_site.py
build_sparc_targets.py
build_targets.py
[... 77 more lines not kept]
```

**Agent calls Write**

```json
{
 "file_path": "entries/zhu-2023/cbmap.py",
 "content": "\"\"\"Loading and measures for the cerebellar recordings of dandiset 000572.\n\nZhu, Hasanbegovic, Liu, Gao & Li (2023), Nature Neuroscience, doi:10.1038/s41593-023-01453-x.\n\nEach NWB file holds one session of one mouse: a trial table (outcome flags HitR, HitL, ErrR,\nErrL, NoLickR, NoLickL, LickEarly; GoodTrials; PhotostimulationType; PoleInTime, PoleOutTime and\nCueTime relative to the trial start), a units table with spike times only, one SpikeEventSeries\nper unit in `analysis` whose name gives the unit number and its kind (`unit12SS`, `unit12CS`),\nthe laser power trace (one block of 100,000 samples at 20 kHz per trial), and the recording and\nphotostimulation coordinates (stereotaxic, from lambda) in the electrode group and the\noptogenetic site descriptions. Files are streamed from the archive at the pinned version;\nnothing is written to disk. Only the trial table, the spike times and, for photostimulation\ntrials, short slices of the laser trace are read.\n\nWhere the parameters come from:\n\n- Epochs. Time zero is pole movement onset (PoleInTime); the sample epoch is 1.3 s and the\n  delay epoch 1.3 s, ending at the go cue (Methods, Behavior: \"The sample epoch was defined as\n  the time between the pole movement onset to 0.1 s after the pole retraction onset (1.3 s\n  ...) The delay epoch (1.3 s) followed the sample epoch.\"). The baseline is the 500 ms before\n  the sample epoch (Methods, Ramping activity). The response epoch is 1.3 s (reading W a) or\n  1.5 s (reading W b) from the go cue (claims file, opening comment W).\n- Trials whose sample or delay epoch in the file is not 1.3 s (within 50 ms) are left out of\n  the neural analyses, so that every epoch has the paper's length. This is a choice made here;\n  the notebook reports how many trials it drops.\n- Trial types. 'lick right' trials are HitR, ErrR and NoLickR, 'lick left' trials HitL, ErrL\n  and NoLickL; correct trials are HitR and HitL. The files describe these columns only by\n  their names; the reading follows the names (an assumption the notebook states).\n- Trials used. GoodTrials true and PhotostimulationType 0 (control). Early lick trials are\n  left out (reading E a) or kept when the trial is a hit (reading E b) (claims file, E).\n- Selectivity. Two-tailed t-test on epoch spike counts between 'lick right' and 'lick left'\n  correct trials, P < 0.01; preference from 15 + 15 randomly drawn correct trials, selectivity\n  as preferred minus non-preferred rate on the remaining correct trials (Methods, Selectivity;\n  claims file, opening comment). The test uses all correct trials (reading T a) or the\n  remaining trials (reading T b).\n- Spike counts are binned at 10 ms from 0.5 s before pole onset to 4.1 s after it (baseline to\n  the end of a 1.5 s response epoch). The bin width is a standard choice that cannot change a\n  result, as every window used is a whole number of bins.\n\"\"\"\n\nimport json\nimport re\nimport urllib.request\nfrom concurrent.futures import ThreadPoolExecutor\n\nimport h5py\nimport numpy as np\nimport pandas as pd\nimport remfile\n\nDANDISET = \"000572\"\nVERSION = \"0.230826.0140\"\nAPI = \"https://api.dandiarchive.org/api\"\n\nBIN = 0.01\nT0 = -0.5          # first bin edge, relative to pole onset\nT1 = 4.1           # last bin edge (go cue at 2.6 s plus 1.5 s)\nNBIN = int(round((T1 - T0) / BIN))\nSAMPLE = (0.0, 1.3)\nDELAY = (1.3, 2.6)\nBASELINE = (-0.5, 0.0)\nLATE_DELAY = (2.1, 2.6)\nRESPONSE = {\"W1.3\": (2.6, 3.9), \"W1.5\": (2.6, 4.1)}\nLASER_FS = 20000\nLASER_BLOCK = 100000\n\n\ndef bins(window):\n    \"\"\"Bin indices [i0, i1) of a window in seconds from pole onset.\"\"\"\n    return int(round((window[0] - T0) / BIN)), int(round((window[1] - T0) / BIN))\n\n\ndef list_assets():\n    \"\"\"All assets of the pinned version, with their paths, sizes and ids.\"\"\"\n    url = f\"{API}/dandisets/{DANDISET}/versions/{VERSION}/assets/?page_size=1000\"\n    out = []\n    while url:\n        with urllib.request.urlopen(url) as r:\n            page = json.load(r)\n        out += page[\"results\"]\n        url = page[\"next\"]\n    return out\n\n\ndef version_metadata():\n    with urllib.request.urlopen(f\"{API}/dandisets/{DANDISET}/versions/{VERSION}/\") as r:\n        return json.load(r)\n\n\ndef _open(asset_id):\n    return h5py.File(remfile.File(f\"{API}/assets/{asset_id}/download/\"), \"r\")\n\n\ndef _s(x):\n    x = x[()]\n    return x.decode() if isinstance(x, bytes) else x\n\n\ndef _coords(text, key):\n    m = re.search(key + r\":\\s*\\[?\\s*([-\\d.]+)\\s+([-\\d.]+)\", text)\n    return (float(m.group(1)), float(m.group(2))) if m else (np.nan, np.nan)\n\n\ndef read_metadata(asset):\n    \"\"\"Session metadata and trial table, without spikes.\"\"\"\n    h = _open(asset[\"asset_id\"])\n    g = h[\"general\"]\n    eg = [v for k, v in g[\"extracellular_ephys\"].items() if k != \"electrodes\"][0]\n    egd = eg.attrs[\"description\"]\n    og = g[\"optogenetics/photostim\"]\n    ogd = _s(og[\"description\"])\n    t = h[\"intervals/trials\"]\n    trials = pd.DataFrame({c: t[c][:] for c in t.keys()\n                           if c not in (\"timeseries\", \"timeseries_index\", \"CueTime\")})\n    cue = t[\"CueTime\"][:]\n    trials[\"CueTime0\"], trials[\"CueTime1\"] = cue[:, 0], cue[:, 1]\n    an = list(h[\"analysis\"].keys())\n    meta = dict(\n        path=asset[\"path\"], asset_id=asset[\"asset_id\"],\n        subject=_s(g[\"subject/subject_id\"]), genotype=_s(g[\"subject/genotype\"]),\n        sex=_s(g[\"subject/sex\"]), session=_s(g[\"session_id\"]),\n        experiment=_s(g[\"experiment_description\"]).split(\"\\n\")[0],\n        rec_ap_ml=_coords(egd, \"recordingCoordinates\"),\n        rec_depth=float(re.search(r\"recordingCoordinates:\\s*\\S+\\s+\\S+\\s+([-\\d.]+)\", egd).group(1)),\n        penetration=int(re.search(r\"penetrationN:\\s*(\\d+)\", egd).group(1)),\n        rec_location=eg.attrs[\"location\"],\n        stim_location=_s(og[\"location\"]), stim_ap_ml=_coords(ogd, \"photostimCoordinates\"),\n        n_units_rows=len(h[\"units/id\"]), analysis_names=an,\n    )\n    h.close()\n    return meta, trials\n\n\ndef unit_kinds(h):\n    \"\"\"Match each units-table row to its SpikeEventSeries by spike count.\n\n    The units table has no column saying which unit or spike kind (SS or CS) a row is; the\n    analysis series names say it. Rows are matched to series by their spike counts, and the\n    match must be one to one.\"\"\"\n    idx = h[\"units/spike_times_index\"][:]\n    counts = np.diff(np.r_[0, idx])\n    series = {k: h[f\"analysis/{k}/data\"].shape[0] for k in h[\"analysis\"].keys()}\n    rows = []\n    for c in counts:\n        names = [k for k, n in series.items() if n == c]\n        if len(names) != 1:\n            raise ValueError(f\"spike count {c} matches {names}\")\n        m = re.match(r\"unit(\\d+)(SS|CS)$\", names[0])\n        rows.append((int(m.group(1)), m.group(2)))\n        del series[names[0]]\n    return idx, rows\n\n\ndef epoch_ok(trials, tol=0.05):\n    \"\"\"Trials with the paper's 1.3 s sample and 1.3 s delay epochs.\"\"\"\n    s = trials.PoleOutTime - trials.PoleInTime\n    d = trials.CueTime1 - trials.PoleOutTime\n    return ((s - 1.3).abs() < tol) & ((d - 1.3).abs() < tol)\n\n\ndef trial_labels(trials):\n    tr = trials\n    right = tr.HitR | tr.ErrR | tr.NoLickR\n    left = tr.HitL | tr.ErrL | tr.NoLickL\n    lab = pd.DataFrame(index=tr.index)\n    lab[\"type\"] = np.where(right, \"R\", np.where(left, \"L\", \"\"))\n    lab[\"hit\"] = tr.HitR | tr.HitL\n    lab[\"err\"] = tr.ErrR | tr.ErrL\n    lab[\"nolick\"] = tr.NoLickR | tr.NoLickL\n    lab[\"early\"] = tr.LickEarly.astype(bool)\n    lab[\"good\"] = tr.GoodTrials.astype(bool)\n    lab[\"stim\"] = tr.PhotostimulationType == 1\n    lab[\"control\"] = tr.PhotostimulationType == 0\n    lab[\"epoch_ok\"] = epoch_ok(tr)\n    return lab\n\n\ndef stim_epoch(h, trials, lab):\n    \"\"\"For photostimulation trials, the epoch the laser was on, from the laser power trace.\n\n    The mean power over 0.1 to 0.4 s after sample onset and after delay onset is read from the\n    trial's block of the trace; the epoch with power above 10% of the larger is the stimulated\n    one. Returns the epoch per trial ('sample', 'delay', 'none', or '' for control trials) and\n    the mean power in the stimulated window.\"\"\"\n    d = h[\"stimulus/presentation/laser_power/data\"]\n    n = d.shape[0]\n    ep = np.array([\"\"] * len(trials), dtype=object)\n    pw = np.full(len(trials), np.nan)\n    for i in np.where(lab.stim.values)[0]:\n        out = []\n        for t0 in (trials.PoleInTime.iloc[i], trials.PoleOutTime.iloc[i]):\n            if not np.isfinite(t0):\n                out.append(np.nan)\n                continue\n            a = i * LASER_BLOCK + int((t0 + 0.1) * LASER_FS)\n            b = a + int(0.3 * LASER_FS)\n            if b > n:\n                out.append(np.nan)\n                continue\n            x = d[a:b]\n            out.append(np.nanmean(np.nan_to_num(x, nan=0.0)))\n        s, dl = out\n        m = np.nanmax([s, dl, 0])\n        if not m > 0:\n            ep[i] = \"none\"\n        elif s > 0.1 * m and not dl > 0.1 * m:\n            ep[i], pw[i] = \"sample\", s\n        elif dl > 0.1 * m and not s > 0.1 * m:\n            ep[i], pw[i] = \"delay\", dl\n        else:\n            ep[i] = \"both\"\n    return ep, pw\n\n\ndef load_session(asset, with_laser=False):\n    \"\"\"Trial table, labels and binned spike counts of every unit of one session.\n\n    counts has shape (units, trials, NBIN), uint8, 10 ms bins from 0.5 s before pole onset;\n    trials without a pole onset time get no spikes. units lists (unit number, 'SS' or 'CS').\"\"\"\n    meta, trials = read_metadata(asset)\n    lab = trial_labels(trials)\n    h = _open(asset[\"asset_id\"])\n    idx, kinds = unit_kinds(h)\n    st = h[\"units/spike_times\"][:]\n    if with_laser and lab.stim.any():\n        lab[\"stim_epoch\"], lab[\"stim_power\"] = stim_epoch(h, trials, lab)\n    h.close()\n    pole = (trials.start_time + trials.PoleInTime).values\n    ok = np.isfinite(pole)\n    counts = np.zeros((len(kinds), len(trials), NBIN), dtype=np.uint8)\n    starts = np.r_[0, idx[:-1]]\n    order = np.argsort(np.where(ok, pole, np.inf))\n    pole_sorted = pole[order]\n    for u, (a, b) in enumerate(zip(starts, idx)):\n        s = st[a:b]\n        # nearest preceding pole onset; a spike belongs to it if within [T0, T1)\n        j = np.searchsorted(pole_sorted, s - T0, side=\"right\") - 1\n        valid = j >= 0\n        j, s = j[valid], s[valid]\n        rel = s - pole_sorted[j]\n        keep = (rel >= T0) & (rel < T1) & np.isfinite(rel)\n        tri = order[j[keep]]\n        bi = ((rel[keep] - T0) / BIN).astype(int)\n        np.add.at(counts[u], (tri, np.minimum(bi, NBIN - 1)), 1)\n    return dict(meta=meta, trials=trials, lab=lab, units=kinds, counts=counts)\n\n\ndef load_sessions(assets, with_laser=False, workers=8):\n    \"\"\"Load many sessions in parallel threads (network bound).\"\"\"\n    def one(a):\n        for k in range(3):\n            try:\n                return load_session(a, with_laser)\n            except OSError:\n                if k == 2:\n                    raise\n    with ThreadPoolExecutor(workers) as ex:\n        return list(ex.map(one, assets))\n\n\ndef epoch_rate(counts, window):\n    \"\"\"Spike rate (Hz) per unit and trial in a window.\"\"\"\n    i0, i1 = bins(window)\n    return counts[..., i0:i1].sum(-1) / (window[1] - window[0])\n\n\ndef correct_mask(lab, early=\"E_a\"):\n    m = lab.hit & lab.good & lab.control & lab.epoch_ok\n    if early == \"E_a\":\n        m &= ~lab.early\n    return m.values\n\n\ndef selectivity_table(rates, typ, mask, rng, test=\"T_a\", n_pref=15, alpha=0.01):\n    \"\"\"Per unit: significance and selectivity in one epoch.\n\n    rates: (units, trials) epoch rates; typ: array of 'R'/'L'; mask: trials used (correct).\n    The preference is set on n_pref + n_pref randomly drawn trials; selectivity is preferred\n    minus non-preferred on the rest. A unit with fewer than n_pref + 1 trials of a type has no\n    selectivity value (nan) and, under reading T b, no test.\"\"\"\n    from scipy import stats\n    R = np.where(mask & (typ == \"R\"))[0]\n    L = np.where(mask & (typ == \"L\"))[0]\n    nu = rates.shape[0]\n    out = dict(p=np.full(nu, np.nan), pref=np.zeros(nu), sel=np.full(nu, np.nan))\n    if len(R) <= n_pref or len(L) <= n_pref:\n        if test == \"T_a\" and len(R) >= 2 and len(L) >= 2:\n            out[\"p\"] = stats.ttest_ind(rates[:, R], rates[:, L], axis=1).pvalue\n        return out, (R, L, None, None)\n    pr = rng.choice(R, n_pref, replace=False)\n    pl = rng.choice(L, n_pref, replace=False)\n    rr, rl = np.setdiff1d(R, pr), np.setdiff1d(L, pl)\n    pref = np.sign(rates[:, pr].mean(1) - rates[:, pl].mean(1))\n    pref[pref == 0] = 1\n    out[\"pref\"] = pref\n    out[\"sel\"] = pref * (rates[:, rr].mean(1) - rates[:, rl].mean(1))\n    if test == \"T_a\":\n        out[\"p\"] = stats.ttest_ind(rates[:, R], rates[:, L], axis=1).pvalue\n    else:\n        out[\"p\"] = stats.ttest_ind(rates[:, rr], rates[:, rl], axis=1).pvalue\n    return out, (R, L, (pr, pl), (rr, rl))\n\n\ndef smooth(x, width_bins, axis=-1):\n    \"\"\"Causal-free boxcar average over width_bins bins (the 200 ms window of Fig. 2e).\"\"\"\n    k = np.ones(width_bins) / width_bins\n    return np.apply_along_axis(lambda v: np.convolve(v, k, mode=\"same\"), axis, x)\n"
}
```

```
File created successfully at: entries/zhu-2023/cbmap.py (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd $TMPDIR && . env/bin/activate && cp entries/zhu-2023/cbmap.py . && python - <<'EOF'
import time,resource,numpy as np,cbmap
assets=cbmap.list_assets()
a=[x for x in assets if 'NL23_ses-20190225' in x['path'] or 'NL46Z_ses-20200919' in x['path']]
t=time.time(); S=cbmap.load_sessions(a,with_laser=True); print(time.time()-t, resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
for s in S:
    lab=s['lab']; print(s['meta']['path'], s['counts'].shape, s['units'], s['counts'].sum())
    if 'stim_epoch' in lab: print(lab.stim_epoch.value_counts(), lab.stim_power.describe())
    m=cbmap.correct_mask(lab); r=cbmap.epoch_rate(s['counts'],cbmap.RESPONSE['W1.3'])
    o,_=cbmap.selectivity_table(r,lab.type.values,m,np.random.default_rng(0)); print((o['p']<0.01).sum(), np.round(o['sel'],1))
EOF
```

```
15.089592456817627 0.147348
sub-BAYLORNL23/sub-BAYLORNL23_ses-20190225_ecephys+ogen.nwb (13, 258, 460) [(1, 'SS'), (2, 'SS'), (3, 'SS'), (4, 'SS'), (5, 'SS'), (6, 'SS'), (7, 'SS'), (8, 'SS'), (9, 'SS'), (10, 'SS'), (11, 'SS'), (12, 'CS'), (12, 'SS')] 114438
stim_epoch
          217
sample     25
delay      10
none        6
Name: count, dtype: int64 count    35.000000
mean      0.026742
std       0.000020
min       0.026730
25%       0.026733
50%       0.026736
75%       0.026739
max       0.026847
Name: stim_power, dtype: float64
3 [ 0.4  0.3 -0.3  4.1  1.1  0.5  1.   1.4 -1.7 13.2 -0.   0.3 11.7]
sub-BAYLORNL46Z/sub-BAYLORNL46Z_ses-20200919_ecephys+ogen.nwb (12, 291, 460) [(1, 'CS'), (1, 'SS'), (2, 'SS'), (3, 'SS'), (4, 'CS'), (4, 'SS'), (5, 'SS'), (6, 'CS'), (6, 'SS'), (7, 'SS'), (8, 'SS'), (9, 'SS')] 293946
1 [ 0.2 -0.7  2.2  0.4  0.4 -1.6 -1.8  0.  -0.1 -1.7 -0.9 -4.9]
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . env/bin/activate && python - <<'EOF'
import pickle,collections,re,numpy as np
res=pickle.load(open('survey.pkl','rb'))
C=collections.Counter()
for r in res:
    if 'Sim1' in r['genotype']: continue
    eg=list(r['egroups'].values())[0][0]; og=r['ogen']['photostim'][0]
    rc=tuple(map(float,re.search(r'recordingCoordinates:\s*(\S+)\s+(\S+)',eg).groups()))
    sc=re.search(r'photostimCoordinates:\s*\[?\s*(\S+)\s+([^\]\s]+)',og).groups()
    stim=(r['trials']['PhotostimulationType']==1).sum()
    C[(r['exp'].split(': ')[1].split('\n')[0], rc, tuple(map(float,sc)), stim>0)]+=1
for k,v in sorted(C.items(), key=lambda x:-x[1])[:60]: print(v,k)
EOF
```

```
46 ('behavior, extracellular, photostim', (-2.5, -2.5), (-2.5, -2.5), np.True_)
27 ('behavior, extracellular', (-2.0, -0.5), (-2.0, -0.5), np.False_)
25 ('behavior, extracellular, photostim', (-2.5, -3.0), (-2.5, -3.0), np.True_)
21 ('behavior, extracellular, photostim', (-3.0, -0.5), (-3.0, -0.5), np.True_)
18 ('behavior, extracellular, photostim', (-2.0, -2.0), (-2.0, -2.0), np.True_)
18 ('behavior, extracellular', (-4.1, -0.5), (-4.1, -0.5), np.False_)
13 ('behavior, extracellular, photostim', (-3.0, -3.5), (-3.0, -3.5), np.True_)
13 ('behavior, extracellular', (-3.0, -3.5), (-3.0, -3.5), np.False_)
10 ('behavior, extracellular, photostim', (-2.0, -0.5), (-2.0, -0.5), np.True_)
8 ('behavior, extracellular, photostim', (-4.1, -0.5), (-4.1, -0.5), np.True_)
8 ('behavior, extracellular, photostim', (-2.5, -2.5), (-2.5, -2.5), np.False_)
6 ('behavior, extracellular, photostim', (-2.0, -2.0), (-2.0, -2.0), np.False_)
6 ('behavior, extracellular', (-2.5, -3.0), (-2.5, -3.0), np.False_)
6 ('behavior, extracellular', (-2.5, -3.0), (-2.5, -3.0), np.True_)
5 ('behavior, extracellular, photostim', (-3.0, -3.5), (-3.0, -3.5), np.False_)
5 ('behavior, extracellular, photostim', (-2.0, -0.5), (-2.0, -0.5), np.False_)
4 ('behavior, extracellular, photostim', (-3.0, -0.5), (-3.0, -0.5), np.False_)
4 ('behavior, extracellular, photostim', (-2.5, -3.0), (-2.5, -3.0), np.False_)
4 ('behavior, extracellular', (-4.1, -0.5), (-4.1, -0.5), np.True_)
4 ('behavior, extracellular, photostim', (-4.1, -0.5), (-4.1, -0.5), np.False_)
[... 8 more lines not kept]
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "entries/zhu-2023/cbmap.py",
 "old_string": "def smooth(x, width_bins, axis=-1):\n    \"\"\"Causal-free boxcar average over width_bins bins (the 200 ms window of Fig. 2e).\"\"\"\n    k = np.ones(width_bins) / width_bins\n    return np.apply_along_axis(lambda v: np.convolve(v, k, mode=\"same\"), axis, x)",
 "new_string": "def smooth(x, width_bins, axis=-1):\n    \"\"\"Centred boxcar average over width_bins bins (the 200 ms window of Fig. 2e).\"\"\"\n    k = np.ones(width_bins) / width_bins\n    return np.apply_along_axis(lambda v: np.convolve(v, k, mode=\"same\"), axis, x)\n\n\nEPOCHS = (\"sample\", \"delay\", \"response\")\n\n\ndef epoch_windows(W=\"W1.3\"):\n    return {\"sample\": SAMPLE, \"delay\": DELAY, \"response\": RESPONSE[W]}\n\n\ndef unit_selectivity(S, rng, test=\"T_a\", early=\"E_a\", W=\"W1.3\", kind=\"SS\", timecourse=False):\n    \"\"\"Selectivity of every unit of one kind (SS rows: all single units; CS rows: complex\n    spikes) in each epoch, on correct control trials.\n\n    Sessions are taken in the order given and epochs in the order sample, delay, response, so\n    that the draws of rng are fixed. Returns a DataFrame with one row per unit (session index,\n    unit number, p, pref and sel per epoch, trial counts) and, with timecourse, an array\n    (units, epochs, NBIN) of the selectivity time course (Hz, 200 ms boxcar), computed on the\n    trials not used to set the preference, with the preference of that epoch.\"\"\"\n    rows, tcs = [], []\n    win = epoch_windows(W)\n    for si, s in enumerate(S):\n        lab = s[\"lab\"]\n        typ = lab.type.values\n        mask = correct_mask(lab, early)\n        uidx = [i for i, k in enumerate(s[\"units\"]) if k[1] == kind]\n        if not uidx:\n            continue\n        c = s[\"counts\"][uidx]\n        res = {}\n        for ep in EPOCHS:\n            rates = epoch_rate(c, win[ep])\n            res[ep] = selectivity_table(rates, typ, mask, rng, test)\n        for j, u in enumerate(uidx):\n            row = dict(session=si, unit=s[\"units\"][u][0], row=u,\n                       nR=len(res[\"delay\"][1][0]), nL=len(res[\"delay\"][1][1]))\n            for ep in EPOCHS:\n                o = res[ep][0]\n                row[f\"p_{ep}\"], row[f\"pref_{ep}\"], row[f\"sel_{ep}\"] = o[\"p\"][j], o[\"pref\"][j], o[\"sel\"][j]\n            rows.append(row)\n        if timecourse:\n            tc = np.full((len(uidx), len(EPOCHS), NBIN), np.nan, dtype=np.float32)\n            for e, ep in enumerate(EPOCHS):\n                o, (R, L, split, rest) = res[ep]\n                if rest is None:\n                    continue\n                rr, rl = rest\n                fr = c.astype(np.float32) / BIN\n                d = fr[:, rr].mean(1) - fr[:, rl].mean(1)\n                tc[:, e] = smooth(d * o[\"pref\"][:, None], 20)\n            tcs.append(tc)\n    df = pd.DataFrame(rows)\n    return (df, np.concatenate(tcs)) if timecourse else df"
}
```

```
The file entries/zhu-2023/cbmap.py has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd $TMPDIR && . env/bin/activate && uv pip install -q jupytext && cp entries/zhu-2023/cbmap.py . && python - <<'EOF'
import time,resource,numpy as np,cbmap,pickle
assets=sorted(cbmap.list_assets(),key=lambda a:a['path'])
res=pickle.load(open('survey.pkl','rb')); beh={r['path'] for r in res if 'Sim1' not in r['genotype']}
a=[x for x in assets if x['path'] in beh][:16]
t=time.time(); S=cbmap.load_sessions(a,with_laser=True); print('load',time.time()-t, resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
t=time.time(); df,tc=cbmap.unit_selectivity(S,np.random.default_rng(1),timecourse=True); print('sel',time.time()-t, tc.shape)
print(len(df), [(df[f'p_{e}']<0.01).sum() for e in cbmap.EPOCHS])
EOF
```

```
load 128.86592555046082 0.451844
sel 0.4397439956665039 (159, 3, 460)
159 [np.int64(2), np.int64(6), np.int64(32)]
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . env/bin/activate && python - <<'EOF'
import time,numpy as np,cbmap,pickle,cProfile,pstats
assets=sorted(cbmap.list_assets(),key=lambda a:a['path'])
a=assets[3]; print(a['path'])
t=time.time(); m,tr=cbmap.read_metadata(a); print('meta',time.time()-t)
t=time.time(); s=cbmap.load_session(a,with_laser=False); print('nolaser',time.time()-t)
t=time.time(); s=cbmap.load_session(a,with_laser=True); print('laser',time.time()-t, s['lab'].stim.sum())
EOF
```

```
sub-BAYLORNL23/sub-BAYLORNL23_ses-20190301_ecephys+ogen.nwb
meta 1.7086422443389893
nolaser 3.8090806007385254
laser 4.678736209869385 0
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd entries/zhu-2023 && python - <<'EOF'
import re
s=open('cbmap.py').read()
s=s.replace("from concurrent.futures import ThreadPoolExecutor","from concurrent.futures import ProcessPoolExecutor")
s=s.replace('''def load_sessions(assets, with_laser=False, workers=8):
    """Load many sessions in parallel threads (network bound)."""
    def one(a):
        for k in range(3):
            try:
                return load_session(a, with_laser)
            except OSError:
                if k == 2:
                    raise
    with ThreadPoolExecutor(workers) as ex:
        return list(ex.map(one, assets))''','''def _load_retry(args):
    a, with_laser = args
    for k in range(3):
        try:
            return load_session(a, with_laser)
        except OSError:
            if k == 2:
                raise


def load_sessions(assets, with_laser=False, workers=8):
    """Load many sessions in parallel processes (h5py serialises threads; the work is network
    bound, so more processes than CPUs help)."""
    with ProcessPoolExecutor(workers) as ex:
        return list(ex.map(_load_retry, [(a, with_laser) for a in assets]))''')
open('cbmap.py','w').write(s)
EOF
cd $TMPDIR && . env/bin/activate && cp entries/zhu-2023/cbmap.py . && python - <<'EOF'
import time,resource,numpy as np,cbmap,pickle
assets=sorted(cbmap.list_assets(),key=lambda a:a['path'])
res=pickle.load(open('survey.pkl','rb')); beh={r['path'] for r in res if 'Sim1' not in r['genotype']}
a=[x for x in assets if x['path'] in beh][:16]
t=time.time(); S=cbmap.load_sessions(a,with_laser=True,workers=8); print('load',time.time()-t, resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6, resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss/1e6)
EOF
```

```
load 22.365052461624146 0.132032 0.158672
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . env/bin/activate && python - <<'EOF'
import time,resource,numpy as np,cbmap,pickle
assets=sorted(cbmap.list_assets(),key=lambda a:a['path'])
res=pickle.load(open('survey.pkl','rb')); beh={r['path'] for r in res if 'Sim1' not in r['genotype']}
a=[x for x in assets if x['path'] in beh]
t=time.time(); S=cbmap.load_sessions(a,with_laser=True,workers=8); print('load',len(S),time.time()-t, resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6, resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss/1e6)
pickle.dump(S,open('S.pkl','wb'),protocol=5)
EOF
ls -la $TMPDIR/S.pkl; date -u
```

```
load 264 365.2049238681793 0.39368 0.35744
-rw-r--r-- 1 runner runner 283482379 Dec  9 05:30 /tmp/claude-1001/S.pkl
Wed Dec  9 05:30:05 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . env/bin/activate && cat > dev1.py <<'EOF'
import numpy as np,cbmap,pickle,pandas as pd,zlib,collections,itertools,time
S=pickle.load(open('S.pkl','rb'))
nocre=np.array(['[0], [1]' in s['meta']['genotype'] for s in S])
print('units SS', sum(sum(k=='SS' for _,k in s['units']) for s in S), 'excluding NL58Z', sum(sum(k=='SS' for _,k in s['units']) for s,n in zip(S,nocre) if not n))
lab=pd.concat([s['lab'] for s in S]); print('trials',len(lab),'epoch_ok',lab.epoch_ok.sum(), 'hit',lab.hit.sum(),'hit&good&ctrl',(lab.hit&lab.good&lab.control).sum(),'..&epoch_ok',(lab.hit&lab.good&lab.control&lab.epoch_ok).sum())
seed=zlib.crc32(b"zhu-2023/fig2e-selective-counts")
t=time.time()
for W,T,E in itertools.product(['W1.3','W1.5'],['T_a','T_b'],['E_a','E_b']):
    df=cbmap.unit_selectivity(S,np.random.default_rng(seed),T,E,W)
    df['nocre']=nocre[df.session]
    c=[(df[f'p_{e}']<0.01).sum() for e in cbmap.EPOCHS]; c2=[((df[f'p_{e}']<0.01)&~df.nocre).sum() for e in cbmap.EPOCHS]
    print(W,T,E,c,c2, 'no p',df.p_delay.isna().sum())
print(time.time()-t)
EOF
python dev1.py
```

```
units SS 1451 excluding NL58Z 1365
trials 91901 epoch_ok 78266 hit 61464 hit&good&ctrl 53826 ..&epoch_ok 48179
W1.3 T_a E_a [np.int64(25), np.int64(96), np.int64(265)] [np.int64(25), np.int64(94), np.int64(247)] no p 76
W1.3 T_a E_b [np.int64(25), np.int64(94), np.int64(265)] [np.int64(25), np.int64(92), np.int64(247)] no p 76
W1.3 T_b E_a [np.int64(24), np.int64(82), np.int64(226)] [np.int64(23), np.int64(80), np.int64(212)] no p 109
W1.3 T_b E_b [np.int64(25), np.int64(81), np.int64(224)] [np.int64(24), np.int64(80), np.int64(209)] no p 109
W1.5 T_a E_a [np.int64(25), np.int64(96), np.int64(257)] [np.int64(25), np.int64(94), np.int64(242)] no p 76
W1.5 T_a E_b [np.int64(25), np.int64(94), np.int64(255)] [np.int64(25), np.int64(92), np.int64(240)] no p 76
W1.5 T_b E_a [np.int64(24), np.int64(82), np.int64(230)] [np.int64(23), np.int64(80), np.int64(215)] no p 109
W1.5 T_b E_b [np.int64(25), np.int64(81), np.int64(226)] [np.int64(24), np.int64(80), np.int64(211)] no p 109
5.179652452468872
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . env/bin/activate && cat > dev2.py <<'EOF'
import numpy as np,cbmap,pickle,pandas as pd,collections
S=pickle.load(open('S.pkl','rb'))
# per unit: fraction of trials with any spike in window
fr=[];nop=[]
for si,s in enumerate(S):
    c=s['counts']; any_=(c.sum(-1)>0)
    for u,(n,k) in enumerate(s['units']):
        if k!='SS': continue
        tr=np.where(any_[u])[0]
        fr.append((si,n,any_[u].mean(), (tr.max()-tr.min()+1)/len(any_[u]) if len(tr) else 0, len(tr)))
fr=pd.DataFrame(fr,columns=['s','u','frac_trials','span','ntr'])
print(fr.describe())
print((fr.frac_trials<0.5).sum(), (fr.span<0.5).sum(), (fr.ntr==0).sum())
# population PSTH aligned to pole onset: mean over units of rate z
P=np.zeros(cbmap.NBIN); n=0
for s in S:
    m=cbmap.correct_mask(s['lab'])
    if m.sum()==0: continue
    P+=s['counts'][:, m].mean(1).sum(0)/cbmap.BIN; n+=len(s['units'])
P/=n; print(np.round(P[::20],1))
EOF
python dev2.py
```

```
s            u  frac_trials         span          ntr
count  1451.000000  1451.000000  1451.000000  1451.000000  1451.000000
mean    117.311509     4.358374     0.617403     0.626251   210.356995
std      78.061131     3.277472     0.297166     0.297917   110.028777
min       0.000000     1.000000     0.000000     0.000000     0.000000
25%      48.000000     2.000000     0.359913     0.366488   123.000000
50%     107.000000     4.000000     0.649038     0.663690   211.000000
75%     184.000000     6.000000     0.898161     0.910740   289.500000
max     263.000000    22.000000     0.997361     0.997361   669.000000
543 531 9
[29.3 29.6 29.7 30.9 30.5 30.  29.9 29.7 29.8 30.2 30.5 30.  29.9 30.3
 30.1 30.1 31.  30.2 29.4 29.2 29.6 29.5 29.5]
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . env/bin/activate && python - <<'EOF'
import numpy as np,cbmap,h5py
assets=sorted(cbmap.list_assets(),key=lambda a:a['path'])
a=assets[40]; print(a['path'])
h=cbmap._open(a['asset_id'])
idx=h['units/spike_times_index'][:]; st=h['units/spike_times'][:]; tr=h['units/trials'][:]
T=h['intervals/trials']; s0=T['start_time'][:]; s1=T['stop_time'][:]; ids=T['id'][:]
starts=np.r_[0,idx[:-1]]
for u,(a0,b0) in enumerate(zip(starts,idx)):
    s=st[a0:b0]; t=tr[a0:b0]
    j=np.searchsorted(s0,s,side='right')-1
    inside=(j>=0)&(s<s1[np.maximum(j,0)])
    tt=np.unique(t)
    print(u, len(s), 'inside trial windows %.3f'%inside.mean(), 'trial ids',tt.min(),tt.max(),len(tt), 'match id', np.mean(ids[j[inside]]==t[inside]) if inside.any() else None, 'ntrials',len(s0))
EOF
```

```
sub-BAYLORNL28/sub-BAYLORNL28_ses-20190611_ecephys+ogen.nwb
0 36514 inside trial windows 0.355 trial ids 320.0 368.0 49 match id 1.0 ntrials 368
1 15214 inside trial windows 0.436 trial ids 3.0 42.0 40 match id 1.0 ntrials 368
2 342850 inside trial windows 0.443 trial ids 38.0 368.0 331 match id 1.0 ntrials 368
3 2832 inside trial windows 0.439 trial ids 50.0 368.0 315 match id 1.0 ntrials 368
4 43585 inside trial windows 0.464 trial ids 3.0 70.0 68 match id 1.0 ntrials 368
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd entries/zhu-2023 && python - <<'EOF'
s=open('cbmap.py').read()
s=s.replace('''    idx, kinds = unit_kinds(h)
    st = h["units/spike_times"][:]
''','''    idx, kinds = unit_kinds(h)
    st = h["units/spike_times"][:]
    spike_trial = h["units/trials"][:]
''')
s=s.replace('''    starts = np.r_[0, idx[:-1]]
    order''','''    starts = np.r_[0, idx[:-1]]
    # tenure: the trials from the first to the last trial id that the units table gives
    # for the unit's spikes
    ids = trials.id.values
    tenure = np.zeros((len(kinds), len(trials)), dtype=bool)
    for u, (a, b) in enumerate(zip(starts, idx)):
        t = spike_trial[a:b]
        t = t[np.isfinite(t)]
        if len(t):
            tenure[u] = (ids >= t.min()) & (ids <= t.max())
    order''')
s=s.replace('''    return dict(meta=meta, trials=trials, lab=lab, units=kinds, counts=counts)''','''    return dict(meta=meta, trials=trials, lab=lab, units=kinds, counts=counts, tenure=tenure)''')
s=s.replace('''    trials without a pole onset time get no spikes. units lists (unit number, 'SS' or 'CS')."""''','''    trials without a pole onset time get no spikes. units lists (unit number, 'SS' or 'CS').
    tenure (units, trials) marks the trials from the first to the last trial id that the
    units table's `trials` column gives for the unit's spikes: the trials over which the unit
    was recorded (an assumption; the files do not say so, and the paper does not say how a
    unit's trials were chosen)."""''')
open('cbmap.py','w').write(s)
EOF
grep -n "tenure" cbmap.py | head
```

```
220:    tenure (units, trials) marks the trials from the first to the last trial id that the
237:    # tenure: the trials from the first to the last trial id that the units table gives
240:    tenure = np.zeros((len(kinds), len(trials)), dtype=bool)
245:            tenure[u] = (ids >= t.min()) & (ids <= t.max())
259:    return dict(meta=meta, trials=trials, lab=lab, units=kinds, counts=counts, tenure=tenure)
```

**Agent**

Now rewrite `unit_selectivity` to loop per unit with its tenure.

**Agent calls Read**

```json
{
 "file_path": "entries/zhu-2023/cbmap.py",
 "offset": 290
}
```

```
290	
291	
292	def selectivity_table(rates, typ, mask, rng, test="T_a", n_pref=15, alpha=0.01):
293	    """Per unit: significance and selectivity in one epoch.
294	
295	    rates: (units, trials) epoch rates; typ: array of 'R'/'L'; mask: trials used (correct).
296	    The preference is set on n_pref + n_pref randomly drawn trials; selectivity is preferred
297	    minus non-preferred on the rest. A unit with fewer than n_pref + 1 trials of a type has no
298	    selectivity value (nan) and, under reading T b, no test."""
299	    from scipy import stats
300	    R = np.where(mask & (typ == "R"))[0]
301	    L = np.where(mask & (typ == "L"))[0]
302	    nu = rates.shape[0]
303	    out = dict(p=np.full(nu, np.nan), pref=np.zeros(nu), sel=np.full(nu, np.nan))
304	    if len(R) <= n_pref or len(L) <= n_pref:
305	        if test == "T_a" and len(R) >= 2 and len(L) >= 2:
306	            out["p"] = stats.ttest_ind(rates[:, R], rates[:, L], axis=1).pvalue
307	        return out, (R, L, None, None)
308	    pr = rng.choice(R, n_pref, replace=False)
309	    pl = rng.choice(L, n_pref, replace=False)
[... 69 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'EOF'
s=open('cbmap.py').read()
i=s.index('def unit_selectivity(')
s=s[:i]+'''def unit_selectivity(S, rng, test="T_a", early="E_a", W="W1.3", kind="SS", timecourse=False,
                     use_tenure=True):
    """Selectivity of every unit of one kind (SS rows: all single units; CS rows: complex
    spikes) in each epoch, on correct control trials within the unit's tenure (use_tenure) or
    on all trials of the session.

    Sessions, units and epochs (sample, delay, response) are taken in order, so that the draws
    of rng are fixed. Returns a DataFrame with one row per unit (session index, row in the
    units table, unit number, p, pref and sel per epoch, correct trials of each type), the
    trial split of each unit and epoch, and, with timecourse, an array (units, epochs, NBIN)
    of the selectivity time course (Hz, 200 ms boxcar) on the trials not used to set the
    preference, with the preference of that epoch."""
    rows, splits, tcs = [], [], []
    win = epoch_windows(W)
    for si, s in enumerate(S):
        lab = s["lab"]
        typ = lab.type.values
        base = correct_mask(lab, early)
        for u, (num, k) in enumerate(s["units"]):
            if k != kind:
                continue
            mask = base & s["tenure"][u] if use_tenure else base
            c = s["counts"][u:u + 1]
            row = dict(session=si, row=u, unit=num, nR=int((mask & (typ == "R")).sum()),
                       nL=int((mask & (typ == "L")).sum()))
            sp = {}
            tc = np.full((len(EPOCHS), NBIN), np.nan, dtype=np.float32)
            for e, ep in enumerate(EPOCHS):
                o, parts = selectivity_table(epoch_rate(c, win[ep]), typ, mask, rng, test)
                row[f"p_{ep}"], row[f"pref_{ep}"], row[f"sel_{ep}"] = o["p"][0], o["pref"][0], o["sel"][0]
                sp[ep] = parts
                if timecourse and parts[3] is not None:
                    rr, rl = parts[3]
                    d = (c[0, rr].mean(0) - c[0, rl].mean(0)) / BIN
                    tc[e] = smooth(d * o["pref"][0], 20)
            rows.append(row)
            splits.append(sp)
            tcs.append(tc)
    df = pd.DataFrame(rows)
    if timecourse:
        return df, splits, np.stack(tcs)
    return df, splits
'''
open('cbmap.py','w').write(s)
EOF
cd $TMPDIR && . env/bin/activate && cp entries/zhu-2023/cbmap.py . && python - <<'EOF'
import time,numpy as np,cbmap,pickle
assets=sorted(cbmap.list_assets(),key=lambda a:a['path'])
res=pickle.load(open('survey.pkl','rb')); beh={r['path'] for r in res if 'Sim1' not in r['genotype']}
a=[x for x in assets if x['path'] in beh]
t=time.time(); S=cbmap.load_sessions(a,with_laser=True,workers=8); print('load',len(S),time.time()-t)
pickle.dump(S,open('S.pkl','wb'),protocol=5)
EOF
date -u
```

```
load 264 373.81761622428894
Wed Dec  9 05:37:25 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . env/bin/activate && cat > dev1.py <<'EOF'
import numpy as np,cbmap,pickle,pandas as pd,zlib,itertools,time
S=pickle.load(open('S.pkl','rb'))
nocre=np.array(['[0], [1]' in s['meta']['genotype'] for s in S])
seed=zlib.crc32(b"zhu-2023/fig2e-selective-counts")
t=time.time()
for ten in [True,False]:
  for W,T,E in itertools.product(['W1.3','W1.5'],['T_a','T_b'],['E_a','E_b']):
    df,_=cbmap.unit_selectivity(S,np.random.default_rng(seed),T,E,W,use_tenure=ten)
    df['nocre']=nocre[df.session]
    c=[(df[f'p_{e}']<0.01).sum() for e in cbmap.EPOCHS]; c2=[((df[f'p_{e}']<0.01)&~df.nocre).sum() for e in cbmap.EPOCHS]
    print(ten,W,T,E,c,c2, 'no p',df.p_delay.isna().sum(), 'no sel', df.sel_delay.isna().sum())
print(time.time()-t)
EOF
python dev1.py
```

```
/tmp/claude-1001/env/lib/python3.13/site-packages/scipy/stats/_axis_nan_policy.py:644: RuntimeWarning: Precision loss occurred in moment calculation due to catastrophic cancellation. This occurs when the data are nearly identical. Results may be unreliable.
  res = hypotest_fun_out(*samples, axis=axis, **kwds)
/tmp/claude-1001/env/lib/python3.13/site-packages/scipy/stats/_axis_nan_policy.py:644: RuntimeWarning: Precision loss occurred in moment calculation due to catastrophic cancellation. This occurs when the data are nearly identical. Results may be unreliable.
  res = hypotest_fun_out(*samples, axis=axis, **kwds)
/tmp/claude-1001/env/lib/python3.13/site-packages/scipy/stats/_axis_nan_policy.py:644: RuntimeWarning: Precision loss occurred in moment calculation due to catastrophic cancellation. This occurs when the data are nearly identical. Results may be unreliable.
  res = hypotest_fun_out(*samples, axis=axis, **kwds)
/tmp/claude-1001/env/lib/python3.13/site-packages/scipy/stats/_axis_nan_policy.py:644: RuntimeWarning: Precision loss occurred in moment calculation due to catastrophic cancellation. This occurs when the data are nearly identical. Results may be unreliable.
  res = hypotest_fun_out(*samples, axis=axis, **kwds)
/tmp/claude-1001/env/lib/python3.13/site-packages/scipy/stats/_axis_nan_policy.py:644: RuntimeWarning: Precision loss occurred in moment calculation due to catastrophic cancellation. This occurs when the data are nearly identical. Results may be unreliable.
  res = hypotest_fun_out(*samples, axis=axis, **kwds)
/tmp/claude-1001/env/lib/python3.13/site-packages/scipy/stats/_axis_nan_policy.py:644: RuntimeWarning: Precision loss occurred in moment calculation due to catastrophic cancellation. This occurs when the data are nearly identical. Results may be unreliable.
  res = hypotest_fun_out(*samples, axis=axis, **kwds)
/tmp/claude-1001/env/lib/python3.13/site-packages/scipy/stats/_stats_py.py:6395: RuntimeWarning: invalid value encountered in di
[... 85 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . env/bin/activate && cat > dev3.py <<'EOF'
import numpy as np,cbmap,pickle,pandas as pd,zlib,warnings
warnings.filterwarnings('ignore')
S=pickle.load(open('S.pkl','rb'))
# laser power
P=[]
for si,s in enumerate(S):
    l=s['lab']
    if 'stim_epoch' in l: P.append((si,l.stim_epoch.value_counts().to_dict(), np.nanmedian(l.stim_power)))
print(len(P)); print(P[:5])
allep=pd.concat([s['lab'].stim_epoch for s in S if 'stim_epoch' in s['lab']]).value_counts(); print(allep)
pw=np.concatenate([s['lab'].stim_power.dropna().values for s in S if 'stim_power' in s['lab']]); print(np.percentile(pw,[0,5,50,95,100]))
EOF
python dev3.py
```

```
161
[(0, {'': 217, 'sample': 25, 'delay': 10, 'none': 6}, np.float64(0.02673561572546246)), (1, {'': 166, 'sample': 20, 'delay': 18, 'none': 3}, np.float64(0.026704177547750493)), (2, {'': 256, 'delay': 9, 'sample': 8}, np.float64(0.02679511027561287)), (8, {'': 182, 'sample': 19, 'delay': 19, 'none': 3}, np.float64(0.028961147692830445)), (9, {'': 260, 'sample': 24, 'delay': 22, 'none': 4}, np.float64(0.0286308314010138))]
stim_epoch
          44740
none       4279
sample     3642
delay      3502
both         47
Name: count, dtype: int64
[0.0092828  0.02692498 0.38651866 0.56993658 2.221407  ]
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd entries/zhu-2023 && python - <<'EOF'
s=open('cbmap.py').read()
s=s.replace('''            x = d[a:b]
            out.append(np.nanmean(np.nan_to_num(x, nan=0.0)))
        s, dl = out''','''            x = d[a:b]
            out.append((np.nanmean(np.nan_to_num(x, nan=0.0)),
                        np.nanmean(x) if np.isfinite(x).any() else np.nan))
        if len(out) < 2 or not all(isinstance(o, tuple) for o in out):
            ep[i] = "none"
            continue
        (s, s_nn), (dl, dl_nn) = out''')
s=s.replace('''            ep[i], pw[i] = "sample", s
        elif dl > 0.1 * m and not s > 0.1 * m:
            ep[i], pw[i] = "delay", dl''','''            ep[i], pw[i] = "sample", s_nn
        elif dl > 0.1 * m and not s > 0.1 * m:
            ep[i], pw[i] = "delay", dl_nn''')
s=s.replace('''    one. Returns the epoch per trial ('sample', 'delay', 'none', or '' for control trials) and
    the mean power in the stimulated window."""''','''    one (NaN samples count as 0 here). Returns the epoch per trial ('sample', 'delay', 'both',
    'none', or '' for control trials) and the mean power over the non-NaN samples of the
    stimulated window."""''')
open('cbmap.py','w').write(s)
EOF
sed -n '/^def stim_epoch/,/^def load_session/p' cbmap.py
```

```
def stim_epoch(h, trials, lab):
    """For photostimulation trials, the epoch the laser was on, from the laser power trace.

    The mean power over 0.1 to 0.4 s after sample onset and after delay onset is read from the
    trial's block of the trace; the epoch with power above 10% of the larger is the stimulated
    one (NaN samples count as 0 here). Returns the epoch per trial ('sample', 'delay', 'both',
    'none', or '' for control trials) and the mean power over the non-NaN samples of the
    stimulated window."""
    d = h["stimulus/presentation/laser_power/data"]
    n = d.shape[0]
    ep = np.array([""] * len(trials), dtype=object)
    pw = np.full(len(trials), np.nan)
    for i in np.where(lab.stim.values)[0]:
        out = []
        for t0 in (trials.PoleInTime.iloc[i], trials.PoleOutTime.iloc[i]):
            if not np.isfinite(t0):
                out.append(np.nan)
                continue
            a = i * LASER_BLOCK + int((t0 + 0.1) * LASER_FS)
            b = a + int(0.3 * LASER_FS)
[... 23 more lines not kept]
```

**Agent calls Write**

```json
{
 "file_path": "entries/zhu-2023/nb.py",
 "content": "# %% [markdown]\n# # Reproducing Zhu et al. (2023) from dandiset 000572\n#\n# Paper: Zhu, Hasanbegović, Liu, Gao & Li (2023), \"Activity map of a cortico-cerebellar loop\n# underlying motor planning\", Nature Neuroscience, doi:10.1038/s41593-023-01453-x.\n#\n# Dataset: [DANDI:000572](https://dandiarchive.org/dandiset/000572/0.230826.0140), version\n# 0.230826.0140 (doi:10.48324/dandi.000572/0.230826.0140). The paper cites no version. This is\n# the only published version, and the draft has the same 289 assets and was last modified at\n# the time of publishing (2023-08-26), so it is also the most recent.\n#\n# Claims: `claims/zhu-2023.yaml`, written from the version of record (Europe PMC open access\n# text, main text, Methods and Extended Data legends).\n#\n# The dandiset holds the cerebellar silicon probe recordings during the delayed response task\n# (264 sessions, 36 mice), with photostimulation of Purkinje cells in part of them, and the\n# cerebellar recordings during ALM photostimulation in one Sim1-cre mouse (25 sessions). It\n# holds no anatomy, no ALM recordings, no behaviour-only optogenetic mapping sessions, no video,\n# no lick times and no unit positions in the CCF or lobule labels.\n#\n# | Claim | Tested here |\n# |---|---|\n# | methods-recording-yield | tested |\n# | methods-expert-performance | tested |\n# | methods-anatomy-counts | blocked, data missing (anatomy) |\n# | fig1e-alm-input-divergent, ed1h-contralateral-stronger, ed1eg-cre-control-similar, fig1h-output-purkinje, ed3ab-vm-projecting-caudal-fn, ed3fj-dentate-distinct, fig3b-input-output-misaligned | blocked, data missing (anatomy) |\n# | ed2-mouselight-divergent | blocked, data missing (ALM-recipient pons from the paper's tracing) |\n# | ed2ei-functional-alm-input | blocked, metadata insufficient (no unit regions; one of two mice) |\n# | fig2e-selective-counts | tested |\n# | ed4c-preference-counts | tested, except the intermingling part (no unit positions) |\n# | fig2e-selectivity-dynamics | tested, except part 3 (no unit positions) |\n# | fig2e-response-collapse | tested, except the lobule part (no unit positions) |\n# | ed4fg-ramping | tested |\n# | ed5-movement-not-explaining | blocked, data missing (video) |\n# | ed6a-fraction-conjunction, fig3c-selectivity-conjunction, fig3e-medial-vs-lateral, ed7d-dentate-no-localization | blocked, metadata insufficient (no unit positions) |\n# | ed6g-voxel-product | blocked, data missing (anatomy; no unit positions) |\n# | fig4a-mapping-counts, fig4c-sample-little-effect, fig4c-delay-spots, fig4c-response-left-bias, ed8cd-reaction-ignore, fig4d-conjunction-strongest, ed8e-side-by-side, ed8f-dentate-misaligned | blocked, data missing (behaviour-only mapping sessions) |\n# | fig5c-cerebellar-selectivity-abolished | tested |\n# | fig6b-alm-activity-changes, fig6c-alm-selectivity-conjunction, fig6c-both-alm-hemispheres | blocked, data missing (ALM recordings) |\n# | methods-purkinje-count | tested, except the region counts (no unit positions) |\n# | fig7b-ss-selectivity, fig7b-cs-no-selectivity | blocked, metadata insufficient (no unit regions); all Purkinje cells shown as a variant |\n# | ed9b-few-cs-selective | tested |\n# | fig7c-six-cs-types | tested |\n# | fig7c-cs-correct-error-same | tested |\n# | fig7d-cs-types-not-localized | blocked, metadata insufficient (no unit regions) |\n\n# %%\nimport collections\nimport itertools\nimport re\nimport resource\nimport time\nimport warnings\nimport zlib\n\nimport numpy as np\nimport pandas as pd\nfrom scipy import stats\nfrom sklearn.cluster import KMeans\nfrom sklearn.decomposition import PCA\nfrom sklearn.metrics import silhouette_score\n\nimport cbmap\n\nwarnings.filterwarnings(\"ignore\", category=RuntimeWarning)\npd.set_option(\"display.width\", 200)\npd.set_option(\"display.max_columns\", 40)\nT_START = time.time()\n\n\ndef rng_for(claim, k=0):\n    \"\"\"The claim's generator (protocol, step 3); k = 0..4 gives the seed plus 0, 1000, ..., 4000.\"\"\"\n    return np.random.default_rng(zlib.crc32(f\"zhu-2023/{claim}\".encode()) + 1000 * k)\n\n\ndef within(x, v, tol):\n    return abs(x - v) <= tol\n\n# %% [markdown]\n# ## Loading\n#\n# Every asset of the pinned version is listed. The 264 behaviour sessions are streamed with\n# their trial tables, spike times (binned at 10 ms around each trial) and, for photostimulation\n# trials, slices of the laser trace. The 25 sessions of the Sim1-cre mouse are read for their\n# metadata only, as every claim on them is blocked.\n\n# %%\nassets = sorted(cbmap.list_assets(), key=lambda a: a[\"path\"])\nvmeta = cbmap.version_metadata()\nprint(len(assets), \"assets;\", round(sum(a[\"size\"] for a in assets) / 1e9, 1), \"GB\")\nprint(vmeta[\"description\"][:300])\nprint(\"subjects:\", vmeta[\"assetsSummary\"][\"numberOfSubjects\"])\n\nmeta_sim1 = []\nfrom concurrent.futures import ProcessPoolExecutor\nwith ProcessPoolExecutor(8) as ex:\n    first = list(ex.map(cbmap.read_metadata, assets))\nall_meta = pd.DataFrame([m for m, _ in first])\nall_meta[\"n_trials\"] = [len(t) for _, t in first]\nall_meta[\"sim1\"] = all_meta.genotype.str.contains(\"Sim1\")\nall_meta[\"n_stim_trials\"] = [int((t.PhotostimulationType == 1).sum()) for _, t in first]\nbeh_assets = [a for a, s1 in zip(assets, all_meta.sim1) if not s1]\nt = time.time()\nS = cbmap.load_sessions(beh_assets, with_laser=True, workers=8)\nprint(f\"loaded {len(S)} behaviour sessions in {time.time() - t:.0f} s\")\nunits = pd.DataFrame([dict(session=si, subject=s[\"meta\"][\"subject\"], unit=n, kind=k)\n                      for si, s in enumerate(S) for n, k in s[\"units\"]])\nunits[\"nocre\"] = units.subject.map({s[\"meta\"][\"subject\"]: \"[0], [1]\" in s[\"meta\"][\"genotype\"] for s in S})\npc = units.groupby([\"session\", \"unit\"]).kind.apply(lambda k: set(k) == {\"SS\", \"CS\"})\n\n# %% [markdown]\n# ## Data check\n\n# %% tags=[\"sanity\"]\nprint(\"== sessions and subjects ==\")\nprint(all_meta.groupby([\"sim1\", \"experiment\"]).agg(sessions=(\"path\", \"size\"), subjects=(\"subject\", \"nunique\")))\nprint(\"genotypes:\")\nfor g, n in all_meta.genotype.str.replace(\"\\n\", \" | \").value_counts().items():\n    print(f\"  {n:4d}  {g}\")\nprint(\"\\n== units (rows of the units tables, behaviour sessions) ==\")\nprint(units.groupby([\"nocre\", \"kind\"]).size())\nprint(\"distinct units (SS rows):\", (units.kind == \"SS\").sum(), \"; with CS also (Purkinje cells):\", int(pc.sum()),\n      \"; CS without SS:\", int(units.groupby([\"session\", \"unit\"]).kind.apply(lambda k: set(k) == {\"CS\"}).sum()))\nper_subject = units[units.kind == \"SS\"].groupby(\"subject\").size()\nprint(\"SS units per subject: min\", per_subject.min(), \"median\", per_subject.median(), \"max\", per_subject.max())\nprint(\"\\n== recording sites ==\")\nbeh = all_meta[~all_meta.sim1]\nprint(\"recording location strings:\", beh.rec_location.unique())\nprint(\"recording AP, ML from lambda (mm) = photostimulation site in every session:\",\n      bool((beh.rec_ap_ml == beh.stim_ap_ml).all()))\nprint(beh.rec_ap_ml.value_counts())\nprint(\"depth (um): min\", beh.rec_depth.min(), \"max\", beh.rec_depth.max())\nprint(\"\\n== trials ==\")\nlab = pd.concat([s[\"lab\"].assign(session=si) for si, s in enumerate(S)], ignore_index=True)\ntr = pd.concat([s[\"trials\"] for s in S], ignore_index=True)\nprint(\"trials\", len(lab), \"; good\", int(lab.good.sum()), \"; control\", int(lab.control.sum()),\n      \"; photostim\", int(lab.stim.sum()), \"; type NaN\", int((~lab.control & ~lab.stim).sum()))\nprint(\"outcomes:\", {k: int(lab[k].sum()) for k in [\"hit\", \"err\", \"nolick\", \"early\"]},\n      \"; trials with no outcome flag:\", int((~lab.hit & ~lab.err & ~lab.nolick).sum()))\nprint(\"instructed type:\", lab.type.value_counts().to_dict())\nsamp = (tr.PoleOutTime - tr.PoleInTime).round(2)\ndly = (tr.CueTime1 - tr.PoleOutTime).round(2)\nprint(\"PoleInTime values (s from trial start):\", tr.PoleInTime.round(3).value_counts(dropna=False).head(4).to_dict())\nprint(\"sample epoch length (s):\", samp.value_counts(dropna=False).head(5).to_dict())\nprint(\"delay epoch length (s):\", dly.value_counts(dropna=False).head(6).to_dict())\nprint(\"CueTime columns equal where both set:\", bool(np.allclose(tr.CueTime0.dropna(), tr.CueTime1[tr.CueTime0.notna()])),\n      \"; CueTime first column NaN in\", int(tr.CueTime0.isna().sum()), \"trials\")\nprint(\"trials with the paper's 1.3 s sample and delay:\", int(lab.epoch_ok.sum()), \"of\", len(lab),\n      f\"({lab.epoch_ok.mean():.1%}); correct control good trials kept:\",\n      int((lab.hit & lab.good & lab.control & lab.epoch_ok).sum()), \"of\", int((lab.hit & lab.good & lab.control).sum()))\nprint(\"trial length (stop - start, s):\", (tr.stop_time - tr.start_time).round(3).value_counts().head(3).to_dict())\nprint(\"\\n== photostimulation (laser trace) ==\")\nep = lab.stim_epoch[lab.stim]\nprint(\"epoch of photostimulation trials, from the laser trace:\", ep.value_counts().to_dict())\npw = lab.stim_power[lab.stim & lab.stim_epoch.isin([\"sample\", \"delay\"])]\nprint(\"mean laser power in the stimulated window (file units, mW): 5th, 50th, 95th percentile\",\n      np.round(np.nanpercentile(pw, [5, 50, 95]), 3))\nprint(\"\\n== unit tenure (trials from the first to the last trial id of a unit's spikes) ==\")\nten = np.concatenate([s[\"tenure\"].mean(1) for s in S])\nprint(\"fraction of the session's trials in a unit's tenure: quartiles\", np.round(np.percentile(ten, [25, 50, 75]), 2),\n      \"; units with no spikes in any trial:\", int(sum((s[\"counts\"].sum((1, 2)) == 0).sum() for s in S)))\nprint(\"\\n== duplicates ==\")\nsig = collections.Counter()\nfor si, s in enumerate(S):\n    for u in range(len(s[\"units\"])):\n        sig[hash(s[\"counts\"][u].tobytes())] += 1\nprint(\"unit rows with a binned spike train identical to another row:\", sum(v for v in sig.values() if v > 1))\nstarts = collections.Counter((s[\"meta\"][\"subject\"], round(float(s[\"trials\"].start_time.iloc[0]), 3), len(s[\"trials\"])) for s in S)\nprint(\"sessions sharing subject, first trial start and trial count with another:\", sum(v for v in starts.values() if v > 1))\nprint(\"\\n== Sim1-cre sessions (ALM photostimulation, passive) ==\")\ns1 = all_meta[all_meta.sim1]\nprint(s1.subject.unique(), len(s1), \"sessions;\", int(s1.n_units_rows.sum()), \"unit rows;\",\n      sum(sum(n.endswith(\"SS\") for n in a) for a in s1.analysis_names), \"SS,\",\n      sum(sum(n.endswith(\"CS\") for n in a) for a in s1.analysis_names), \"CS; photostim site\", s1.stim_location.unique())\n\n# %% [markdown]\n# **Clock check.** Spike times and the trial table share a clock if trial-type selectivity\n# appears in the response epoch with the true trial labels and disappears when each trial is\n# given the label of the next trial. The count of response-selective units (t-test, P < 0.01,\n# correct trials) is compared, per session, with the labels shifted by one trial.\n\n# %% tags=[\"sanity\"]\ntrue_n, shift_n = [], []\nfor s in S:\n    lab_s = s[\"lab\"]\n    m = cbmap.correct_mask(lab_s)\n    typ = lab_s.type.values\n    r = cbmap.epoch_rate(s[\"counts\"], cbmap.RESPONSE[\"W1.3\"])\n    for u in range(len(s[\"units\"])):\n        mm = m & s[\"tenure\"][u]\n        for lst, tt in ((true_n, typ), (shift_n, np.roll(typ, 1))):\n            a, b = r[u, mm & (tt == \"R\")], r[u, mm & (tt == \"L\")]\n            lst.append(stats.ttest_ind(a, b).pvalue < 0.01 if len(a) > 1 and len(b) > 1 else False)\ntrue_n, shift_n = np.array(true_n), np.array(shift_n)\nprint(f\"response-selective unit rows: true labels {true_n.sum()} of {len(true_n)} ({true_n.mean():.1%}); \"\n      f\"labels shifted by one trial {shift_n.sum()} ({shift_n.mean():.1%}); nominal false positive rate 1%\")\nper_sess = pd.DataFrame(dict(session=np.repeat(np.arange(len(S)), [len(s[\"units\"]) for s in S]), t=true_n, sh=shift_n)).groupby(\"session\").sum()\nprint(\"sessions with no response-selective unit under true labels:\", int((per_sess.t == 0).sum()), \"of\", len(S))\n\n# %% [markdown]\n# ### Problems in the data\n#\n# Each cell below shows one problem, loading only what it needs.\n\n# %% tags=[\"finding-no-unit-position\"]\n# The units table holds spike times and trial ids only; the electrodes table gives one\n# location string and the probe's entry coordinates for every channel; nothing places a unit\n# in the CCF or in a lobule.\nimport h5py, remfile\na0 = beh_assets[0]\nh = h5py.File(remfile.File(f\"{cbmap.API}/assets/{a0['asset_id']}/download/\"), \"r\")\nprint(a0[\"path\"])\nprint(\"units columns:\", list(h[\"units\"].keys()))\ne = h[\"general/extracellular_ephys/electrodes\"]\nprint(\"electrode columns:\", list(e.keys()))\nprint(\"distinct (x, y, z):\", np.unique(np.c_[e[\"x\"][:], e[\"y\"][:], e[\"z\"][:]], axis=0).tolist(),\n      \"; distinct locations:\", set(v.decode() for v in e[\"location\"][:]))\nprint(\"across all 289 files, distinct location strings:\", sorted(all_meta.rec_location.unique()))\n\n# %% tags=[\"finding-event-electrodes-out-of-range\"]\n# The SpikeEventSeries point at an electrode row past the end of the electrodes table.\nn_el = len(e[\"id\"])\nfor k in list(h[\"analysis\"].keys())[:4]:\n    ref = h[f\"analysis/{k}/electrodes\"][:5]\n    print(k, \"electrode rows referenced:\", np.unique(ref), \"; electrodes table rows:\", n_el)\nh.close()\n\n# %% tags=[\"finding-unit-tenure\"]\n# A unit is recorded over part of the session only, which the units table does not state; it\n# can be read from the per-spike `trials` column. Counting all trials of the session changes\n# the number of selective units (see fig2e-selective-counts).\nprint(\"units whose spikes span less than half of the session's trials:\",\n      int((ten < 0.5).sum()), \"of\", len(ten))\ns0 = S[40]\nprint(s0[\"meta\"][\"path\"], \"trials:\", len(s0[\"trials\"]))\nfor u, (n, k) in enumerate(s0[\"units\"]):\n    tid = s0[\"trials\"].id.values[s0[\"tenure\"][u]]\n    print(f\"  unit{n}{k}: trial ids {tid.min()} to {tid.max()}\")\n\n# %% tags=[\"finding-photostim-labels\"]\n# PhotostimulationType is described as ALM photoinhibition (800 ms from delay onset); the\n# files are cerebellar photostimulation, and the laser trace shows which epoch was\n# stimulated, which the trial table does not say.\nprint(first[0][1].shape, \"trials in\", assets[0][\"path\"])\nh = h5py.File(remfile.File(f\"{cbmap.API}/assets/{assets[0]['asset_id']}/download/\"), \"r\")\nprint(\"PhotostimulationType description:\", h[\"intervals/trials/PhotostimulationType\"].attrs[\"description\"][:260])\nprint(\"values in all files:\", pd.Series(np.concatenate([t.PhotostimulationType.values for _, t in first])).value_counts(dropna=False).to_dict())\npt = h[\"intervals/trials/PhotostimulationType\"][:]\nfor i in np.where(pt == 1)[0][:3]:\n    x = h[\"stimulus/presentation/laser_power/data\"][i * cbmap.LASER_BLOCK:(i + 1) * cbmap.LASER_BLOCK]\n    on = np.where(np.nan_to_num(x) > 0.01)[0] / cbmap.LASER_FS\n    print(f\"trial {i}: laser on from {on.min():.3f} to {on.max():.3f} s after trial start; \"\n          f\"pole in at {h['intervals/trials/PoleInTime'][i]:.2f}, delay onset at {h['intervals/trials/PoleOutTime'][i]:.2f}; \"\n          f\"peak {np.nanmax(x):.3f} {h['stimulus/presentation/laser_power/data'].attrs['unit']}\")\nprint(\"experiment_description against trials with photostimulation (sessions):\")\nprint(pd.crosstab(all_meta.experiment, all_meta.n_stim_trials > 0))\n\n# %% tags=[\"finding-laser-power\"]\n# The laser power trace is in mW by its unit, but in stimulated windows its mean is far below\n# the 0.8 to 1.2 mW the Methods give for photostimulation during cerebellar recordings, and\n# most of each trial's block is NaN.\nprint(\"mean power in the stimulated window per session (median over its trials), quantiles:\",\n      np.round(np.nanpercentile([np.nanmedian(s[\"lab\"].stim_power) for s in S if \"stim_power\" in s[\"lab\"] and s[\"lab\"].stim_power.notna().any()], [0, 25, 50, 75, 100]), 3))\nx = h[\"stimulus/presentation/laser_power/data\"][int(np.where(pt == 1)[0][0]) * cbmap.LASER_BLOCK:][:cbmap.LASER_BLOCK]\nprint(\"NaN samples in one stimulated trial's block:\", int(np.isnan(x).sum()), \"of\", len(x))\nh.close()\n\n# %% tags=[\"finding-counts\"]\n# Counts in the dandiset against the paper.\nprint(\"behaviour sessions:\", len(S), \"(paper 271); mice:\", units.subject.nunique(), \"(paper 36)\")\nprint(\"single units (SS rows):\", int((units.kind == \"SS\").sum()), \"(paper 1,366); Purkinje cells:\", int(pc.sum()), \"(paper 244)\")\nprint(\"without BAYLORNL58Z, whose genotype lists 0 copies of Pcp2-cre:\",\n      int(((units.kind == \"SS\") & ~units.nocre).sum()), \"units,\", int(pc[~units.groupby(['session', 'unit']).nocre.first()].sum()), \"Purkinje cells\")\nprint(\"Sim1-cre mice:\", s1.subject.nunique(), \"(paper 2); their units:\", int(s1.n_units_rows.sum()), \"(paper 393 = 202 + 113 + 78)\")\n\n# %% [markdown]\n# ## methods-recording-yield\n#\n# > The cerebellar activity map holds 1,366 single units from 36 mice, recorded in 271 sessions\n# > over 542 penetrations, all in the left hemisphere.\n#\n# Units are the SS rows (a Purkinje cell's SS and CS rows are one unit; no CS row lacks an SS\n# row). Penetrations: (a) the `penetrationN` of each session's electrode group, per mouse;\n# (b) two per session, one per shank of the two-shank probe (the paper's 542 is twice its 271\n# sessions; Methods, Electrophysiology, \"64-channel ... H2 probes (2 shanks)\" in the claims\n# file's opening comment).\n\n# %% tags=[\"claim:methods-recording-yield\"]\nn_units = int((units.kind == \"SS\").sum())\nn_mice = units.subject.nunique()\nn_sess = len(S)\npen_a = beh.groupby(\"subject\").penetration.nunique().sum()\npen_a2 = len(set(zip(beh.subject, beh.penetration)))\npen_b = 2 * n_sess\nprint(f\"units {n_units} (1366 +/- 136.6: {within(n_units, 1366, 136.6)})\")\nprint(f\"mice {n_mice} (36 +/- 3.6: {within(n_mice, 36, 3.6)})\")\nprint(f\"sessions {n_sess} (271 +/- 27.1: {within(n_sess, 271, 27.1)})\")\nprint(f\"penetrations (a) distinct penetrationN per mouse {pen_a2} ({within(pen_a2, 542, 54.2)}); (b) shanks {pen_b} ({within(pen_b, 542, 54.2)})\")\nprint(\"ALM units in the dandiset: 0; Sim1-cre units (counted apart):\", int(s1.n_units_rows.sum()))\nprint(\"hemisphere: location strings\", beh.rec_location.unique(), \"; ML coordinates\", sorted({m for _, m in beh.rec_ap_ml}))\nprint(\"per mouse (sessions, units):\")\nprint(units[units.kind == \"SS\"].groupby(\"subject\").agg(sessions=(\"session\", \"nunique\"), units=(\"unit\", \"size\")).T.to_string())\n\n# %% [markdown]\n# **Result: ...** filled in below after the run.\n\n# %% [markdown]\n# ## methods-expert-performance\n#\n# > Mice recorded during behaviour were expert, with a performance of 78.55% ± 6.83%.\n#\n# Correct among hits and errors, without early licks and ignores (Methods, Performance\n# calculation), control trials, GoodTrials only (the files say to discard the others for\n# analyses); all trials as a variant. Readings (a) pooled per mouse, (b) mean of session values.\n\n# %% tags=[\"claim:methods-expert-performance\"]\ndef perf_table(goodonly):\n    rows = []\n    for si, s in enumerate(S):\n        l = s[\"lab\"]\n        m = l.control & ~l.early & (l.hit | l.err)\n        if goodonly:\n            m &= l.good\n        rows.append(dict(subject=s[\"meta\"][\"subject\"], hits=int((m & l.hit).sum()), n=int(m.sum())))\n    d = pd.DataFrame(rows)\n    d = d[d.n > 0]\n    a = d.groupby(\"subject\").apply(lambda x: x.hits.sum() / x.n.sum()) * 100\n    b = d.assign(p=d.hits / d.n).groupby(\"subject\").p.mean() * 100\n    return a, b, d\nfor goodonly in (True, False):\n    a, b, d = perf_table(goodonly)\n    print(f\"GoodTrials only={goodonly}: sessions {len(d)}, mice {len(a)}\")\n    print(f\"  (a) pooled per mouse: mean {a.mean():.2f} sd {a.std():.2f} (min {a.min():.1f}, max {a.max():.1f}); within 78.55 +/- 6.83: {within(a.mean(), 78.55, 6.83)}\")\n    print(f\"  (b) mean of sessions: mean {b.mean():.2f} sd {b.std():.2f}; within: {within(b.mean(), 78.55, 6.83)}\")\nperf_a = perf_table(True)[0]\n\n# %% [markdown]\n# **Result: ...**\n\n# %% [markdown]\n# ## fig2e-selective-counts\n#\n# > Few neurons are trial-type selective during the sample epoch (42 of 1,366), more during the\n# > delay (134) and many during the response epoch (402).\n#\n# Readings of the claims file: W (response epoch 1.3 or 1.5 s), T (test on all correct trials\n# or on the trials left after the 15 + 15), E (early lick trials out or in). Two readings of\n# the data are added here, as the files leave them open: the trials of a unit are (tenure)\n# those from its first to its last trial id in the units table, or (all) every trial of the\n# session; and the units are all 1,451 or the 1,365 without BAYLORNL58Z. Under T b the count\n# depends on the random split, so it is given under the claim's five seeds.\n\n# %% tags=[\"claim:fig2e-selective-counts\"]\nCLAIM = \"fig2e-selective-counts\"\nEXP = {\"sample\": (42, 4.2), \"delay\": (134, 13.4), \"response\": (402, 40.2)}\nrows = []\nfor ten_, W, T, E in itertools.product([True, False], [\"W1.3\", \"W1.5\"], [\"T_a\", \"T_b\"], [\"E_a\", \"E_b\"]):\n    seeds = range(5) if T == \"T_b\" else range(1)\n    for k in seeds:\n        df, _ = cbmap.unit_selectivity(S, rng_for(CLAIM, k), T, E, W, use_tenure=ten_)\n        nc = units.groupby(\"session\").nocre.first().values[df.session]\n        for pop, m in ((\"all\", np.ones(len(df), bool)), (\"no NL58Z\", ~nc)):\n            c = {ep: int(((df[f\"p_{ep}\"] < 0.01) & m).sum()) for ep in cbmap.EPOCHS}\n            rows.append(dict(trials=\"tenure\" if ten_ else \"all\", W=W, T=T, E=E, seed=k, units=pop, n=int(m.sum()), **c,\n                             within=all(within(c[e], *EXP[e]) for e in EXP),\n                             order=c[\"sample\"] < c[\"delay\"] < c[\"response\"]))\nsel_counts = pd.DataFrame(rows)\nprint(sel_counts.to_string())\nmain = sel_counts[(sel_counts.trials == \"tenure\") & (sel_counts.W == \"W1.3\") & (sel_counts.T == \"T_a\") & (sel_counts.E == \"E_a\") & (sel_counts.units == \"all\")].iloc[0]\nprint(\"\\nmain reading (tenure, W 1.3 s, T a, E a, all units):\", main[[\"sample\", \"delay\", \"response\"]].to_dict())\nprint(\"readings with all three counts within tolerance:\", int(sel_counts.within.sum()), \"of\", len(sel_counts))\nprint(sel_counts[sel_counts.within][[\"trials\", \"W\", \"T\", \"E\", \"seed\", \"units\", \"sample\", \"delay\", \"response\"]].to_string())\nprint(\"T b, tenure, all units: range over five seeds of (sample, delay, response):\")\nprint(sel_counts[(sel_counts[\"T\"] == \"T_b\") & (sel_counts.trials == \"tenure\") & (sel_counts.units == \"all\")].groupby([\"W\", \"E\"])[[\"sample\", \"delay\", \"response\"]].agg([\"min\", \"max\"]))\nprint(\"dropped: units without a test (fewer than 2 correct trials of a type) under tenure, T a:\",\n      int(cbmap.unit_selectivity(S, rng_for(CLAIM), \"T_a\", \"E_a\", \"W1.3\")[0].p_delay.isna().sum()))\nprint(\"per mouse (main reading): units and delay-selective units\")\ndf_main, splits_main = cbmap.unit_selectivity(S, rng_for(CLAIM), \"T_a\", \"E_a\", \"W1.3\")\ndf_main[\"subject\"] = [S[i][\"meta\"][\"subject\"] for i in df_main.session]\nprint(df_main.groupby(\"subject\").agg(units=(\"unit\", \"size\"), sample=(\"p_sample\", lambda p: (p < 0.01).sum()),\n      delay=(\"p_delay\", lambda p: (p < 0.01).sum()), response=(\"p_response\", lambda p: (p < 0.01).sum())).T.to_string())\n\n# %% [markdown]\n# **Result: ...**\n\n# %% [markdown]\n# ## ed4c-preference-counts\n#\n# > Among neurons selective in any epoch, 248 prefer 'lick right' and 289 prefer 'lick left',\n# > and neurons of the two preferences are spatially intermingled.\n#\n# Selective units and readings as in the matching reading of fig2e-selective-counts (tenure,\n# T a, E a, W 1.3 s, all units; W 1.5 s shown too). Preference from the 15 + 15 split, under\n# the claim's seed. A unit selective in several epochs is counted by (a) its first selective\n# epoch or (b) its epoch of largest selectivity. The intermingling across regions cannot be\n# tested: no unit has a position.\n\n# %% tags=[\"claim:ed4c-preference-counts\"]\nCLAIM = \"ed4c-preference-counts\"\nout = []\nfor W in (\"W1.3\", \"W1.5\"):\n    for k in range(5):\n        df, _ = cbmap.unit_selectivity(S, rng_for(CLAIM, k), \"T_a\", \"E_a\", W)\n        sig = np.c_[[df[f\"p_{e}\"] < 0.01 for e in cbmap.EPOCHS]].T\n        prefs = np.c_[[df[f\"pref_{e}\"] for e in cbmap.EPOCHS]].T\n        sels = np.c_[[df[f\"sel_{e}\"] for e in cbmap.EPOCHS]].T\n        anys = sig.any(1)\n        first_ep = np.argmax(sig, 1)\n        big = np.argmax(np.where(sig, np.abs(np.nan_to_num(sels)), -1), 1)\n        for name, epi in ((\"a first\", first_ep), (\"b largest\", big)):\n            p = prefs[np.arange(len(df)), epi][anys]\n            out.append(dict(W=W, seed=k, reading=name, selective=int(anys.sum()), right=int((p > 0).sum()),\n                            left=int((p < 0).sum()), no_pref=int((p == 0).sum())))\npref_counts = pd.DataFrame(out)\npref_counts[\"within\"] = [within(r.right, 248, 24.8) and within(r.left, 289, 28.9) for r in pref_counts.itertuples()]\nprint(pref_counts.to_string())\n\n# %% [markdown]\n# **Result: ...**\n\n# %% [markdown]\n# ## fig2e-selectivity-dynamics\n#\n# > Sample-epoch selectivity emerges during the stimulus and fades in the delay; delay\n# > selectivity ramps up through the delay to a maximum just before the response, and\n# > delay-selective neurons cluster in hotspots in Crus 1/2, simplex and lobule VII.\n#\n# Population selectivity (mean over neurons, 200 ms boxcar) on the trials not used to set the\n# preference, with the preference of the neuron's own epoch. Part (3) needs unit positions and\n# is not tested.\n\n# %% tags=[\"claim:fig2e-selectivity-dynamics\"]\nCLAIM = \"fig2e-selectivity-dynamics\"\ntax = cbmap.T0 + cbmap.BIN * (np.arange(cbmap.NBIN) + 0.5)\n\n\ndef dyn(k, W=\"W1.3\"):\n    df, _, tc = cbmap.unit_selectivity(S, rng_for(CLAIM, k), \"T_a\", \"E_a\", W, timecourse=True)\n    res = {}\n    ms = (df.p_sample < 0.01).values & np.isfinite(tc[:, 0, 0])\n    md = (df.p_delay < 0.01).values & np.isfinite(tc[:, 1, 0])\n    ps = np.nanmean(tc[ms, 0], 0)\n    pd_ = np.nanmean(tc[md, 1], 0)\n    in_s = (tax >= 0) & (tax < 1.3)\n    in_d = (tax >= 1.3) & (tax < 2.6)\n    late = (tax >= 2.1) & (tax < 2.6)\n    early = (tax >= 1.3) & (tax < 1.8)\n    res.update(n_sample=int(ms.sum()), n_delay=int(md.sum()),\n               s_peak=ps[in_s].max(), s_late=ps[late].mean(), d_early=pd_[early].mean(),\n               d_late=pd_[late].mean(), d_peak_t=tax[in_d][np.argmax(pd_[in_d])])\n    res[\"part1\"] = res[\"s_late\"] < res[\"s_peak\"] / 2\n    res[\"part2\"] = res[\"d_late\"] > res[\"d_early\"] and res[\"d_peak_t\"] >= 2.3\n    return res, ps, pd_\ndyn_rows = []\nfor k in range(5):\n    r, ps, pd_ = dyn(k)\n    dyn_rows.append(dict(seed=k, **r))\n    if k == 0:\n        ps0, pd0 = ps, pd_\nprint(pd.DataFrame(dyn_rows).round(3).to_string())\nprint(\"population selectivity (Hz) every 200 ms from -0.5 s, sample-selective:\", np.round(ps0[::20], 2))\nprint(\"delay-selective:\", np.round(pd0[::20], 2))\nprint(\"ranges: sample-selective\", np.round([np.nanmin(ps0), np.nanmax(ps0)], 2), \"; delay-selective\", np.round([np.nanmin(pd0), np.nanmax(pd0)], 2))\n\n# %% [markdown]\n# **Result: ...**\n\n# %% [markdown]\n# ## fig2e-response-collapse\n#\n# > Preparatory activity collapses at the response epoch; many delay-selective neurons invert\n# > their trial-type preference, others become selective only in the response, and response\n# > selectivity is widespread across the cerebellar cortex.\n#\n# For delay-selective neurons, the selectivity with the delay-epoch preference averaged over the\n# response epoch against its mean over the last 500 ms of the delay, on the trials not used to\n# set the delay preference; among neurons selective in both, the number whose response-epoch\n# preference is opposite. The lobule part needs unit positions and is not tested; the number of\n# recording sites with response-selective units is shown in its place.\n\n# %% tags=[\"claim:fig2e-response-collapse\"]\nCLAIM = \"fig2e-response-collapse\"\ncol = []\nfor W in (\"W1.3\", \"W1.5\"):\n    for k in range(5):\n        df, sp, tc = cbmap.unit_selectivity(S, rng_for(CLAIM, k), \"T_a\", \"E_a\", W, timecourse=True)\n        r0, r1 = cbmap.RESPONSE[W]\n        md = (df.p_delay < 0.01).values & np.isfinite(tc[:, 1, 0])\n        resp = np.nanmean(tc[md, 1][:, (tax >= r0) & (tax < r1)], 1)\n        late = np.nanmean(tc[md, 1][:, (tax >= 2.1) & (tax < 2.6)], 1)\n        both = (df.p_delay < 0.01) & (df.p_response < 0.01) & (df.pref_delay != 0) & (df.pref_response != 0)\n        inv = both & (df.pref_delay != df.pref_response)\n        only_resp = (df.p_response < 0.01) & (df.p_delay >= 0.01) & (df.p_sample >= 0.01)\n        col.append(dict(W=W, seed=k, n_delay=int(md.sum()), late_delay=late.mean(), response=resp.mean(),\n                        both=int(both.sum()), inverted=int(inv.sum()), frac_inv=inv.sum() / max(both.sum(), 1),\n                        response_only=int(only_resp.sum())))\n        if k == 0 and W == \"W1.3\":\n            sites = pd.Series([S[i][\"meta\"][\"rec_ap_ml\"] for i in df.session])\n            rs = (df.p_response < 0.01).values\n            print(\"recording sites (AP, ML) with response-selective units:\", sites[rs].nunique(), \"of\", sites.nunique())\n            print(\"per site: response-selective / units\")\n            print(pd.DataFrame(dict(site=sites, rs=rs)).groupby(\"site\").rs.agg([\"sum\", \"size\"]).T.to_string())\ncol = pd.DataFrame(col)\nprint(col.round(3).to_string())\n\n# %% [markdown]\n# **Result: ...**\n\n# %% [markdown]\n# ## ed4fg-ramping\n#\n# > Most delay-selective neurons show ramping activity, and most ramping neurons ramp up.\n#\n# Delay activity = delay-epoch rate minus baseline rate (500 ms before the sample), per trial\n# type, correct control trials in the unit's tenure. Test readings (a) Mann-Whitney U of delay\n# rates against baseline rates, (b) Wilcoxon signed-rank of the per-trial differences; P < 0.05\n# in one trial type. Up or down by the last 500 ms of the delay against baseline in the trial\n# type with the larger mean change. Populations (a) delay-selective, (b) units selective in any\n# epoch (with a preference).\n\n# %% tags=[\"claim:ed4fg-ramping\"]\nCLAIM = \"ed4fg-ramping\"\nram = []\nfor k in range(5):\n    df, sp = cbmap.unit_selectivity(S, rng_for(CLAIM, k), \"T_a\", \"E_a\", \"W1.3\")\n    res = []\n    for row in df.itertuples():\n        s = S[row.session]\n        m = cbmap.correct_mask(s[\"lab\"]) & s[\"tenure\"][row.row]\n        c = s[\"counts\"][row.row:row.row + 1]\n        dl = cbmap.epoch_rate(c, cbmap.DELAY)[0]\n        bl = cbmap.epoch_rate(c, cbmap.BASELINE)[0]\n        lt = cbmap.epoch_rate(c, cbmap.LATE_DELAY)[0]\n        typ = s[\"lab\"].type.values\n        out_ = {}\n        for test in (\"a\", \"b\"):\n            sig, chg = False, []\n            for t_ in \"RL\":\n                mm = m & (typ == t_)\n                if mm.sum() < 3:\n                    chg.append(0)\n                    continue\n                d = dl[mm] - bl[mm]\n                if np.all(d == 0):\n                    p = 1.0\n                elif test == \"a\":\n                    p = stats.mannwhitneyu(dl[mm], bl[mm]).pvalue\n                else:\n                    p = stats.wilcoxon(d).pvalue\n                sig |= p < 0.05\n                chg.append(d.mean())\n            j = int(np.argmax(np.abs(chg)))\n            mm = m & (typ == \"RL\"[j])\n            up = lt[mm].mean() > bl[mm].mean() if mm.any() else False\n            out_[test] = (sig, up)\n        res.append(out_)\n    for test in (\"a\", \"b\"):\n        ramp = np.array([r[test][0] for r in res])\n        up = np.array([r[test][1] for r in res])\n        for pop, m in ((\"a delay-selective\", (df.p_delay < 0.01).values),\n                       (\"b any-epoch selective with preference\", ((df[[\"p_sample\", \"p_delay\", \"p_response\"]] < 0.01).any(axis=1) & (df.pref_delay != 0)).values)):\n            ram.append(dict(seed=k, test=test, population=pop, n=int(m.sum()), ramping=int((ramp & m).sum()),\n                            frac_ramp=(ramp & m).sum() / m.sum(), ramp_up=int((ramp & up & m).sum()),\n                            frac_up=(ramp & up & m).sum() / max((ramp & m).sum(), 1)))\nram = pd.DataFrame(ram)\nprint(ram.round(3).to_string())\n\n# %% [markdown]\n# **Result: ...**\n\n# %% [markdown]\n# ## fig5c-cerebellar-selectivity-abolished\n#\n# > A transient perturbation of Purkinje cells in conjunction regions early in the delay\n# > persistently abolishes delay selectivity of the recorded cerebellar neurons (88 neurons).\n#\n# Photostimulation trials are assigned to the sample or the delay epoch from the laser trace.\n# The files give no region per unit; the recording site is the photostimulation site\n# (`rec_ap_ml` equals `stim_ap_ml`). Sessions are read two ways: (a) all sessions with delay\n# photostimulation; (b) those at the one recording site the Methods name as a conjunction\n# region, lobule VII at posterior 4.1 mm and lateral 0.5 mm (Methods, Cerebellar\n# photostimulation, paragraph 4). Neurons: delay-selective, inclusion tested (a) on control\n# correct trials, (b) on all trials (control and photostimulation, correct and error) by\n# instructed type; more than 3 trials of each type in control and in delay photostimulation,\n# correct and error trials pooled (Methods, Selectivity, paragraph 2). Preference (a) from\n# 15 + 15 control correct trials, selectivity on the remaining control trials; (b) from all\n# control trials, selectivity on them too. Late delay is 1.8 to 2.6 s.\n\n# %% tags=[\"claim:fig5c-cerebellar-selectivity-abolished\"]\nCLAIM = \"fig5c-cerebellar-selectivity-abolished\"\n\n\ndef fig5(rng, sess_reading, incl, pref_reading):\n    rows = []\n    for si, s in enumerate(S):\n        l = s[\"lab\"]\n        if \"stim_epoch\" not in l or not (l.stim_epoch == \"delay\").any():\n            continue\n        if sess_reading == \"b\" and s[\"meta\"][\"rec_ap_ml\"] != (-4.1, -0.5):\n            continue\n        typ = l.type.values\n        base = l.good & (l.hit | l.err) & l.epoch_ok & ~l.early\n        ctrl = (base & l.control).values\n        dst = (base & (l.stim_epoch == \"delay\")).values\n        for u, (n, k) in enumerate(s[\"units\"]):\n            if k != \"SS\":\n                continue\n            tn = s[\"tenure\"][u]\n            c = s[\"counts\"][u]\n            dr = c[:, 180:310].sum(1) / 1.3\n            if incl == \"a\":\n                mR, mL = ctrl & tn & l.hit.values & (typ == \"R\"), ctrl & tn & l.hit.values & (typ == \"L\")\n            else:\n                mR, mL = (ctrl | dst) & tn & (typ == \"R\"), (ctrl | dst) & tn & (typ == \"L\")\n            if mR.sum() < 2 or mL.sum() < 2 or stats.ttest_ind(dr[mR], dr[mL]).pvalue >= 0.01:\n                continue\n            cR, cL = ctrl & tn & (typ == \"R\"), ctrl & tn & (typ == \"L\")\n            sR, sL = dst & tn & (typ == \"R\"), dst & tn & (typ == \"L\")\n            if min(cR.sum(), cL.sum(), sR.sum(), sL.sum()) <= 3:\n                continue\n            fr = c.astype(float) / cbmap.BIN\n            if pref_reading == \"a\":\n                hR, hL = np.where(cR & l.hit.values)[0], np.where(cL & l.hit.values)[0]\n                if len(hR) <= 15 or len(hL) <= 15:\n                    continue\n                pr, pl = rng.choice(hR, 15, replace=False), rng.choice(hL, 15, replace=False)\n                pref = 1 if dr[pr].mean() >= dr[pl].mean() else -1\n                cR2, cL2 = cR.copy(), cL.copy()\n                cR2[pr] = False\n                cL2[pl] = False\n            else:\n                pref = 1 if dr[cR].mean() >= dr[cL].mean() else -1\n                cR2, cL2 = cR, cL\n            sc = pref * (fr[cR2].mean(0) - fr[cL2].mean(0))\n            ss = pref * (fr[sR].mean(0) - fr[sL].mean(0))\n            rows.append(dict(session=si, unit=n, site=s[\"meta\"][\"rec_ap_ml\"], subject=s[\"meta\"][\"subject\"],\n                             ctrl_late=sc[230:310].mean(), stim_late=ss[230:310].mean(),\n                             tc_ctrl=cbmap.smooth(sc, 20), tc_stim=cbmap.smooth(ss, 20)))\n    return pd.DataFrame(rows)\n\n\nf5 = []\nf5_main = None\nfor sr, inc, prf in itertools.product(\"ab\", \"ab\", \"ab\"):\n    for k in (range(5) if prf == \"a\" else range(1)):\n        d = fig5(rng_for(CLAIM, k), sr, inc, prf)\n        if len(d) < 2:\n            f5.append(dict(sessions=sr, inclusion=inc, preference=prf, seed=k, n=len(d)))\n            continue\n        t0 = stats.ttest_1samp(d.stim_late, 0)\n        tp = stats.ttest_rel(d.stim_late, d.ctrl_late)\n        ok = ((t0.pvalue >= 0.05 or d.stim_late.mean() <= 0) or d.stim_late.mean() < d.ctrl_late.mean() / 4) and tp.pvalue < 0.05 and d.stim_late.mean() < d.ctrl_late.mean()\n        f5.append(dict(sessions=sr, inclusion=inc, preference=prf, seed=k, n=len(d), mice=d.subject.nunique(),\n                       ctrl=d.ctrl_late.mean(), stim=d.stim_late.mean(), ratio=d.stim_late.mean() / d.ctrl_late.mean(),\n                       p_stim_vs0=t0.pvalue, p_paired=tp.pvalue, criterion=ok))\n        if (sr, inc, prf, k) == (\"a\", \"a\", \"a\", 0):\n            f5_main = d\nf5 = pd.DataFrame(f5)\nprint(f5.round(4).to_string())\nprint(\"\\nmain reading (all delay-photostimulation sessions, inclusion a, preference a, claim seed), per site:\")\nprint(f5_main.groupby(\"site\").agg(n=(\"unit\", \"size\"), ctrl=(\"ctrl_late\", \"mean\"), stim=(\"stim_late\", \"mean\")).round(2))\nprint(\"per mouse:\")\nprint(f5_main.groupby(\"subject\").agg(n=(\"unit\", \"size\"), ctrl=(\"ctrl_late\", \"mean\"), stim=(\"stim_late\", \"mean\")).round(2).T.to_string())\ntcc, tcs = np.mean(np.stack(f5_main.tc_ctrl), 0), np.mean(np.stack(f5_main.tc_stim), 0)\nprint(\"population selectivity every 200 ms from -0.5 s, control:\", np.round(tcc[::20], 2))\nprint(\"delay photostimulation:\", np.round(tcs[::20], 2))\nprint(\"photostimulation power in these sessions (file values, mW), median:\",\n      round(float(np.nanmedian(np.concatenate([S[i][\"lab\"].stim_power[S[i][\"lab\"].stim_epoch == \"delay\"].values for i in f5_main.session.unique()]))), 3))\n\n# %% [markdown]\n# **Result: ...**\n\n# %% [markdown]\n# ## methods-purkinje-count\n#\n# > 244 of the 1,366 cerebellar units are identified Purkinje cells (SS and CS from one cell),\n# > 103 in conjunction, 74 in input-dominant and 67 in output-dominant regions.\n\n# %% tags=[\"claim:methods-purkinje-count\"]\nn_pc = int(pc.sum())\npc_nocre = int(pc[units.groupby([\"session\", \"unit\"]).nocre.first()].sum())\nprint(f\"Purkinje cells (units with SS and CS rows): {n_pc} (244 +/- 24.4: {within(n_pc, 244, 24.4)}); \"\n      f\"without BAYLORNL58Z {n_pc - pc_nocre} ({within(n_pc - pc_nocre, 244, 24.4)})\")\nprint(\"per mouse:\", pc.groupby(units.groupby([\"session\", \"unit\"]).subject.first()).sum().to_dict())\nprint(\"region counts: not testable, no unit has a position or a lobule label\")\n\n# %% [markdown]\n# **Result: ...**\n\n# %% [markdown]\n# ## ed9b-few-cs-selective\n#\n# > Few Purkinje cells show significant trial-type selectivity in CS activity.\n#\n# All Purkinje cells; per epoch, the fraction with a significant t-test (P < 0.01) on CS and on\n# SS spike counts, correct control trials within the tenure of each row (reading T a, E a,\n# W 1.3 s; W 1.5 s shown).\n\n# %% tags=[\"claim:ed9b-few-cs-selective\"]\nCLAIM = \"ed9b-few-cs-selective\"\nkey = units.set_index([\"session\", \"unit\"]).index\nfor W in (\"W1.3\", \"W1.5\"):\n    dss, _ = cbmap.unit_selectivity(S, rng_for(CLAIM), \"T_a\", \"E_a\", W, kind=\"SS\")\n    dcs, _ = cbmap.unit_selectivity(S, rng_for(CLAIM), \"T_a\", \"E_a\", W, kind=\"CS\")\n    pcs = set(pc[pc].index)\n    dss = dss[[(a, b) in pcs for a, b in zip(dss.session, dss.unit)]]\n    print(f\"{W}: Purkinje cells {len(dcs)} (CS rows), {len(dss)} (SS rows)\")\n    for ep in cbmap.EPOCHS:\n        fc = (dcs[f\"p_{ep}\"] < 0.01).mean()\n        fs = (dss[f\"p_{ep}\"] < 0.01).mean()\n        print(f\"  {ep}: CS {int((dcs[f'p_{ep}'] < 0.01).sum())} ({fc:.1%}), SS {int((dss[f'p_{ep}'] < 0.01).sum())} ({fs:.1%}); CS untested {int(dcs[f'p_{ep}'].isna().sum())}\")\nprint(\"CS rate (Hz) over correct control trials in tenure: quartiles\",\n      np.round(np.percentile([S[a][\"counts\"][r][cbmap.correct_mask(S[a][\"lab\"]) & S[a][\"tenure\"][r]].sum(1).mean() / 4.6\n                              for a, r in zip(dcs.session, dcs.row)], [25, 50, 75]), 2))\n\n# %% [markdown]\n# **Result: ...**\n\n# %% [markdown]\n# ## fig7c-six-cs-types\n#\n# > Clustering CS activity profiles gives six Purkinje cell response types.\n#\n# CS PSTH in correct control trials (both types pooled, tenure), z-scored against the 500 ms\n# before the sample epoch (mean and s.d. over baseline bins of the trial-averaged PSTH, 200 ms\n# bins), span -0.5 s to the end of the response epoch (3.9 s, W 1.3 s). Readings: (a) 200 ms\n# bins, linearly interpolated to 102 points; (b) the 10 ms PSTH smoothed with a 200 ms boxcar,\n# sampled at 102 evenly spaced times. PCA, top six scores, k-means (k-means++, 50 restarts,\n# claim seed) for k = 2..20, Euclidean silhouette. Cells with zero baseline variance cannot be\n# z-scored and are dropped (reported).\n\n# %% tags=[\"claim:fig7c-six-cs-types\"]\nCLAIM = \"fig7c-six-cs-types\"\ncs_rows = [(si, u) for si, s in enumerate(S) for u, (n, k) in enumerate(s[\"units\"]) if k == \"CS\"]\nspan = (tax < 3.9)\n\n\ndef cs_psth(si, u, mask_fn):\n    s = S[si]\n    m = mask_fn(s[\"lab\"]) & s[\"tenure\"][u]\n    if m.sum() == 0:\n        return None\n    return s[\"counts\"][u][m].mean(0) / cbmap.BIN\n\n\ndef zprof(p, reading):\n    if reading == \"a\":\n        b = p[:440].reshape(22, 20).mean(1)\n        base = b[:2.5 > 0][:0] if False else None\n        bb = p[:50]\n        bins200 = p[:440].reshape(22, 20).mean(1)\n        mu, sd = bins200[:2].mean(), np.r_[p[:40].reshape(2, 20).mean(1), p[30:50].mean()].std()\n        x = np.interp(np.linspace(0, 21, 102), np.arange(22), bins200)\n    else:\n        sm = cbmap.smooth(p, 20)[:440]\n        mu, sd = sm[:50].mean(), sm[:50].std()\n        x = np.interp(np.linspace(0, 439, 102), np.arange(440), sm)\n    return (x - mu) / sd if sd > 0 else None\n\n\ndef correct_only(l):\n    return (l.hit & l.good & l.control & l.epoch_ok & ~l.early).values\n\n\ndef error_only(l):\n    return (l.err & l.good & l.control & l.epoch_ok & ~l.early).values\n\n\nps_c = {r: cs_psth(*r, correct_only) for r in cs_rows}\nsil_rows, labels_main = [], {}\nfor reading in (\"a\", \"b\"):\n    keep = [r for r in cs_rows if ps_c[r] is not None and zprof(ps_c[r], reading) is not None]\n    X = np.stack([zprof(ps_c[r], reading) for r in keep])\n    Z = PCA(6).fit_transform(X)\n    for k in range(5):\n        sil = {}\n        for nk in range(2, 21):\n            km = KMeans(nk, n_init=50, random_state=int(rng_for(CLAIM, k).integers(2**31))).fit(Z)\n            sil[nk] = silhouette_score(Z, km.labels_)\n            if k == 0 and nk == 6:\n                labels_main[reading] = (keep, km.labels_, X)\n        best = max(sil, key=sil.get)\n        sil_rows.append(dict(reading=reading, seed=k, cells=len(keep), dropped=len(cs_rows) - len(keep), best_k=best,\n                             sil_best=sil[best], sil_6=sil[6], gap_6=sil[best] - sil[6]))\n        if k == 0:\n            print(f\"reading {reading}: silhouette by k:\", {kk: round(v, 3) for kk, v in sil.items()})\nsil_rows = pd.DataFrame(sil_rows)\nprint(sil_rows.round(4).to_string())\n\n# %% [markdown]\n# **Result: ...**\n\n# %% [markdown]\n# ## fig7c-cs-correct-error-same\n#\n# > No CS response type differs between correct and error trials.\n#\n# Six types from fig7c-six-cs-types (reading a, claim seed of that claim). Per cell, mean\n# z-scored CS rate in each epoch (sample, delay, response 1.3 s) in correct minus error trials\n# (control, tenure, same baseline as for correct trials); two-tailed t-test against 0 across the\n# cells of a type with at least one error trial; Bonferroni over 6 types x 3 epochs.\n\n# %% tags=[\"claim:fig7c-cs-correct-error-same\"]\nce = []\nfor reading in (\"a\", \"b\"):\n    keep, lab6, X = labels_main[reading]\n    for ci, r in enumerate(keep):\n        pe = cs_psth(*r, error_only)\n        pc_ = ps_c[r]\n        if pe is None:\n            continue\n        mu, sd = pc_[:50].mean(), cbmap.smooth(pc_, 20)[:50].std() if reading == \"b\" else np.r_[pc_[:40].reshape(2, 20).mean(1), pc_[30:50].mean()].std()\n        if not sd > 0:\n            continue\n        row = dict(reading=reading, cell=ci, type=int(lab6[ci]))\n        for ep, (a, b) in cbmap.epoch_windows(\"W1.3\").items():\n            i0, i1 = cbmap.bins((a, b))\n            row[ep] = ((pc_[i0:i1] - mu) / sd).mean() - ((pe[i0:i1] - mu) / sd).mean()\n        ce.append(row)\nce = pd.DataFrame(ce)\nfor reading in (\"a\", \"b\"):\n    d = ce[ce.reading == reading]\n    print(f\"reading {reading}: cells with error trials {len(d)} of {len(labels_main[reading][0])}\")\n    tab = []\n    for t_ in range(6):\n        for ep in cbmap.EPOCHS:\n            x = d[d.type == t_][ep]\n            p = stats.ttest_1samp(x, 0).pvalue if len(x) > 1 else np.nan\n            tab.append(dict(type=t_, epoch=ep, n=len(x), mean_diff=x.mean(), p=p, p_bonf=min(p * 18, 1) if np.isfinite(p) else np.nan))\n    tab = pd.DataFrame(tab)\n    print(tab.round(4).to_string())\n    print(\"type and epoch pairs with Bonferroni P < 0.05:\", tab[tab.p_bonf < 0.05][[\"type\", \"epoch\"]].values.tolist())\n\n# %% [markdown]\n# **Result: ...**\n\n# %% [markdown]\n# ## Variants for blocked claims\n#\n# These do not decide an outcome. fig7b-ss-selectivity and fig7b-cs-no-selectivity need the\n# conjunction-region Purkinje cells; here all Purkinje cells with significant SS delay\n# selectivity are used. ed6a-fraction-conjunction needs unit regions; here the fraction of\n# delay-selective units is compared between the two recording sites the Methods name (lobule\n# VII, a conjunction region, at posterior 4.1 mm and lateral 0.5 mm; lobules IV and V, an\n# output-dominant region, at posterior 2 mm and lateral 0.5 mm).\n\n# %% tags=[\"variant:fig7b-all-purkinje\"]\nCLAIM = \"fig7b-ss-selectivity\"\ndss, sp_ss = cbmap.unit_selectivity(S, rng_for(CLAIM), \"T_a\", \"E_a\", \"W1.3\", kind=\"SS\")\nv = []\nfor i, row in enumerate(dss.itertuples()):\n    if (row.session, row.unit) not in set(pc[pc].index) or not row.p_delay < 0.01 or row.pref_delay == 0:\n        continue\n    s = S[row.session]\n    l = s[\"lab\"]\n    cs_u = [u for u, (n, k) in enumerate(s[\"units\"]) if n == row.unit and k == \"CS\"][0]\n    R, L, split, rest = sp_ss[i][\"delay\"]\n    if rest is None:\n        continue\n    typ = l.type.values\n    err = (l.err & l.good & l.control & l.epoch_ok & ~l.early).values & s[\"tenure\"][row.row]\n    eR, eL = err & (typ == \"R\"), err & (typ == \"L\")\n    d = {}\n    for kind_, u in ((\"SS\", row.row), (\"CS\", cs_u)):\n        r = cbmap.epoch_rate(s[\"counts\"][u:u + 1], cbmap.DELAY)[0]\n        d[f\"{kind_}_correct\"] = row.pref_delay * (r[rest[0]].mean() - r[rest[1]].mean())\n        d[f\"{kind_}_error\"] = row.pref_delay * (r[eR].mean() - r[eL].mean()) if eR.any() and eL.any() else np.nan\n    v.append(dict(nerrR=int(eR.sum()), nerrL=int(eL.sum()), **d))\nv = pd.DataFrame(v)\nprint(\"Purkinje cells with significant SS delay selectivity:\", len(v))\nfor minerr in (1, 4):\n    d = v[(v.nerrR >= minerr) & (v.nerrL >= minerr)]\n    print(f\"at least {minerr} error trial(s) of each type: n = {len(d)}\")\n    for c in [\"SS_correct\", \"SS_error\", \"CS_correct\", \"CS_error\"]:\n        x = d[c].dropna()\n        print(f\"  {c}: mean {x.mean():.2f} Hz, t-test against 0 P = {stats.ttest_1samp(x, 0).pvalue:.4f} (n {len(x)})\")\n\n# %% tags=[\"variant:ed6a-sites\"]\nd = df_main.assign(site=[S[i][\"meta\"][\"rec_ap_ml\"] for i in df_main.session], sel=df_main.p_delay < 0.01)\nfor site, name in (((-4.1, -0.5), \"lobule VII (conjunction)\"), ((-2.0, -0.5), \"lobules IV/V (output-dominant)\")):\n    x = d[d.site == site]\n    print(f\"{name}: {int(x.sel.sum())} of {len(x)} delay-selective ({x.sel.mean():.1%})\")\nx, y = d[d.site == (-4.1, -0.5)].sel, d[d.site == (-2.0, -0.5)].sel\nprint(\"chi-squared (Yates) on the two sites:\", stats.chi2_contingency([[x.sum(), len(x) - x.sum()], [y.sum(), len(y) - y.sum()]])[:2])\n\n# %% [markdown]\n# ## Summary\n#\n# Filled in after the run.\n\n# %%\nprint(f\"run time {(time.time() - T_START) / 60:.1f} min; peak memory {resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6:.2f} GB (this process)\")\n"
}
```

```
File created successfully at: entries/zhu-2023/nb.py (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
python - <<'EOF'
s=open('nb.py').read()
old_start=s.index('def zprof(p, reading):'); old_end=s.index('def correct_only(l):')
s=s[:old_start]+'''def zprof(p, reading):
    """z-scored profile at 102 points; mean and s.d. from the 200 ms smoothed PSTH over the
    500 ms baseline."""
    sm = cbmap.smooth(p, 20)
    mu, sd = sm[:50].mean(), sm[:50].std()
    if not sd > 0:
        return None
    if reading == "a":
        b200 = p[:440].reshape(22, 20).mean(1)
        x = np.interp(np.linspace(0, 21, 102), np.arange(22), b200)
    else:
        x = np.interp(np.linspace(0, 439, 102), np.arange(440), sm[:440])
    return (x - mu) / sd


'''+s[old_end:]
s=s.replace('''        mu, sd = pc_[:50].mean(), cbmap.smooth(pc_, 20)[:50].std() if reading == "b" else np.r_[pc_[:40].reshape(2, 20).mean(1), pc_[30:50].mean()].std()''','''        sm = cbmap.smooth(pc_, 20)
        mu, sd = sm[:50].mean(), sm[:50].std()''')
s=s.replace('''# before the sample epoch (mean and s.d. over baseline bins of the trial-averaged PSTH, 200 ms
# bins), span''','''# before the sample epoch (mean and s.d. over the baseline of the trial-averaged PSTH smoothed
# with a 200 ms boxcar), span''')
open('nb.py','w').write(s)
EOF
cd $TMPDIR && . env/bin/activate && cp entries/zhu-2023/cbmap.py . && python - <<'EOF'
s=open('entries/zhu-2023/nb.py').read()
s=s.replace('S = cbmap.load_sessions(beh_assets, with_laser=True, workers=8)','import pickle; S = pickle.load(open("S.pkl","rb"))')
open('dev_nb.py','w').write(s)
EOF
time python dev_nb.py > dev_out.txt 2>&1; tail -5 dev_out.txt
```

```
real	5m6.637s
user	4m14.245s
sys	0m2.640s
  CS_error: mean 0.18 Hz, t-test against 0 P = 0.0167 (n 25)
lobule VII (conjunction): 16 of 175 delay-selective (9.1%)
lobules IV/V (output-dominant): 15 of 228 delay-selective (6.6%)
chi-squared (Yates) on the two sites: (np.float64(0.5910750835421895), np.float64(0.4420036914554961))
run time 5.1 min; peak memory 1.06 GB (this process)
Shell cwd was reset to
```

**Agent**

Ran end to end on the cached data in 5 minutes. Reading the outputs.

**Agent calls Bash**

```bash
cd $TMPDIR && head -c 20000 dev_out.txt
```

```
289 assets; 311.8 GB
Data from "Activity map of a cortico-cerebellar loop underlying motor planning" Jia Zhu, Hana Hasanbegovic, Liu D. Liu, Zhenyu Gao, Nuo Li. Nat Neurosci 2023

An activity map of the cerebellar cortex during a delayed response task in which mice used short-term memory to plan directional licking.

Su
subjects: 37
loaded 264 behaviour sessions in 0 s
== sessions and subjects ==
                                                          sessions  subjects
sim1  experiment                                                            
False experimentType: behavior, extracellular                   81         6
      experimentType: behavior, extracellular, photostim       183        30
True  experimentType: passive, extracellular, photostim         25         1
genotypes:
   247  animalStrain: 006207, 0212569 | animalGeneModification: Tg(Pcp2-cre)1Amc, Rosa-CAG-LSL-ChR2(H134R)-EYFP-WPRE | animalGeneCopy: [1], [1] | animalGeneticBackground: unidentified
    25  animalStrain: 4367070, 0212569 | animalGeneModification: Tg(Sim1-cre)KJ18Gsat, Rosa-CAG-LSL-ChR2(H134R)-EYFP-WPRE | animalGeneCopy: [1], [1] | animalGeneticBackground: unidentified
    17  animalStrain: 006207, 0212569 | animalGeneModification: Tg(Pcp2-cre)1Amc, Rosa-CAG-LSL-ChR2(H134R)-EYFP-WPRE | animalGeneCopy: [0], [1] | animalGeneticBackground: unidentified

== units (rows of the units tables, behaviour sessions) ==
[... 232 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && python - <<'EOF'
s=open('dev_out.txt').read()
i=s.index('ed4c') if 'ed4c' in s else s.index('   W  seed')
print(s[s.index('delay              5'):][:200])
j=s.index('    W  seed reading')
print(s[j:])
EOF
```

```
Exit code 1
delay              5           4           6           3           4          34           3            0            1            0           13            9            3            5            0    
Traceback (most recent call last):
  File "<stdin>", line 4, in <module>
ValueError: substring not found
```

**Agent calls Bash**

```bash
cd $TMPDIR && awk '/^response  /{f=1} f' dev_out.txt | head -c 14000
```

```
response          17          12          31          10          29          37          15            0           14            2           18           24            3            8            1            5           23           12           10           36           20            1            1            2            8            2            8            3            5            6            2            0            4            5            8            6
       W  seed    reading  selective  right  left  no_pref  within
0   W1.3     0    a first        459    209   225       25   False
1   W1.3     0  b largest        459    196   238       25   False
2   W1.3     1    a first        459    213   221       25   False
3   W1.3     1  b largest        459    199   235       25   False
4   W1.3     2    a first        459    212   222       25   False
5   W1.3     2  b largest        459    202   232       25   False
6   W1.3     3    a first        459    213   221       25   False
7   W1.3     3  b largest        459    202   232       25   False
8   W1.3     4    a first        459    211   223       25   False
9   W1.3     4  b largest        459    199   235       25   False
10  W1.5     0    a first        448    197   226       25   False
11  W1.5     0  b largest        448    186   237       25   False
12  W1.5     1    a first        448    205   218       25   False
13  W1.5     1  b largest        448    195   228       25   False
14  W1.5     2    a first        448    200   223       25   False
15  W1.5     2  b largest        448    191   232       25   False
16  W1.5     3    a first        448    203   220       25   False
17  W1.5     3  b largest        448    192   231       25   False
[... 142 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && awk '/^15      5    sample/{f=1} f' dev_out.txt | head -60; date -u
```

```
Wed Dec  9 05:47:56 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && grep -n "reading a: cells with error" dev_out.txt; sed -n "$(grep -n 'reading a: cells with error' dev_out.txt | cut -d: -f1),\$p" dev_out.txt | tail -n +18 | head -50
```

```
394:reading a: cells with error trials 241 of 243
15     5    sample  100    -0.0533  0.6275  1.0000
16     5     delay  100    -0.0235  0.8240  1.0000
17     5  response  100    -0.2795  0.0242  0.4364
type and epoch pairs with Bonferroni P < 0.05: [[0, 'response']]
reading b: cells with error trials 241 of 243
    type     epoch    n  mean_diff       p  p_bonf
0      0    sample  105     0.0449  0.6503  1.0000
1      0     delay  105    -0.0137  0.8925  1.0000
2      0  response  105    -0.2948  0.0113  0.2043
3      1    sample    1     0.6281     NaN     NaN
4      1     delay    1     2.9002     NaN     NaN
5      1  response    1    56.5082     NaN     NaN
6      2    sample   50     0.1675  0.4836  1.0000
7      2     delay   50    -0.2440  0.3126  1.0000
8      2  response   50     0.7582  0.0013  0.0235
9      3    sample   44    -0.0724  0.6825  1.0000
10     3     delay   44    -0.2069  0.2190  1.0000
11     3  response   44    -0.5189  0.0130  0.2348
12     4    sample   13     0.9109  0.1670  1.0000
[... 22 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . env/bin/activate && cat > dev4.py <<'EOF'
import numpy as np,cbmap,pickle,pandas as pd,warnings
from sklearn.cluster import KMeans; from sklearn.decomposition import PCA; from sklearn.metrics import silhouette_score
warnings.filterwarnings('ignore')
S=pickle.load(open('S.pkl','rb'))
# none trials
lab=pd.concat([s['lab'] for s in S]); tr=pd.concat([s['trials'] for s in S])
none=(lab.stim_epoch=='none').values
print('none trials: PoleIn NaN', np.isnan(tr.PoleInTime.values[none]).sum(), 'of', none.sum(), 'good',lab.good.values[none].sum(), 'hit', lab.hit.values[none].sum(), 'epoch_ok', lab.epoch_ok.values[none].sum())
# per session fraction none
print(pd.Series([ (s['lab'].stim_epoch=='none').sum() for s in S if 'stim_epoch' in s['lab']]).describe())
# clustering with sd across trials
tax=cbmap.T0+cbmap.BIN*(np.arange(cbmap.NBIN)+0.5)
X=[];keep=[]
for si,s in enumerate(S):
    l=s['lab']; m0=(l.hit&l.good&l.control&l.epoch_ok&~l.early).values
    for u,(n,k) in enumerate(s['units']):
        if k!='CS': continue
        m=m0&s['tenure'][u]
        if m.sum()<2: continue
        c=s['counts'][u][m]/cbmap.BIN
        base=c[:,:50].mean(1); mu,sd=base.mean(),base.std()
        if not sd>0: continue
        p=c.mean(0); b200=p[:440].reshape(22,20).mean(1)
        X.append((np.interp(np.linspace(0,21,102),np.arange(22),b200)-mu)/sd); keep.append((si,u))
X=np.array(X); print(X.shape, np.abs(X).max())
Z=PCA(6).fit_transform(X)
for nk in range(2,21):
    km=KMeans(nk,n_init=50,random_state=0).fit(Z); print(nk, round(silhouette_score(Z,km.labels_),3), np.bincount(km.labels_) if nk==6 else '')
EOF
python dev4.py
```

```
none trials: PoleIn NaN 222 of 4279 good 3208 hit 2386 epoch_ok 3368
count    161.000000
mean      26.577640
std       53.143984
min        0.000000
25%        2.000000
50%        5.000000
75%       28.000000
max      342.000000
dtype: float64
(242, 102) 9.31001481131234
2 0.896 
3 0.266 
4 0.255 
5 0.206 
6 0.189 [ 10  62  38   1  24 107]
7 0.192 
8 0.194 
9 0.19 
10 0.189 
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . env/bin/activate && python - <<'EOF'
import numpy as np,cbmap,pickle
S=pickle.load(open('S.pkl','rb'))
cand=[s for s in S if 'stim_epoch' in s['lab'] and (s['lab'].stim_epoch=='none').sum()>100]
s=cand[0]; print(s['meta']['path'], (s['lab'].stim_epoch=='none').sum(), s['lab'].stim.sum(), len(s['lab']))
h=cbmap._open(s['meta']['asset_id']); d=h['stimulus/presentation/laser_power/data']; print(d.shape, len(s['trials'])*100000)
idx=np.where(s['lab'].stim_epoch=='none')[0][:4]
for i in idx:
    x=d[i*100000:(i+1)*100000]; fin=np.isfinite(x)
    on=np.where(np.nan_to_num(x)>0.005)[0]/20000
    print(i, 'finite',fin.sum(), 'max',np.nanmax(x) if fin.any() else None, 'on', (on.min(),on.max()) if len(on) else None, s['trials'].PoleInTime.iloc[i], s['trials'].CueTime1.iloc[i])
a=h['stimulus/presentation/aom_input_trace/data']
for i in idx[:2]:
    x=a[i*100000:(i+1)*100000]; on=np.where(np.nan_to_num(x)>0.05)[0]/20000; print('aom', np.nanmax(x), (on.min(),on.max()) if len(on) else None)
EOF
```

```
sub-BAYLORNL56Z/sub-BAYLORNL56Z_ses-20201126_ecephys+ogen.nwb 191 191 494
(49400000,) 49400000
0 finite 0 max None on None nan 6.841
1 finite 0 max None on None 0.57 6.1643
2 finite 0 max None on None 0.57 3.6515
3 finite 0 max None on None 0.57 3.17
aom 0.947265625 (np.float64(0.0), np.float64(4.99995))
aom 0.947265625 (np.float64(0.0), np.float64(4.99995))
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd entries/zhu-2023 && python - <<'EOF'
s=open('nb.py').read()
rep=[
('main = sel_counts[(sel_counts.trials == "tenure") & (sel_counts.W == "W1.3") & (sel_counts.T == "T_a") & (sel_counts.E == "E_a") & (sel_counts.units == "all")].iloc[0]',
 'main = sel_counts[(sel_counts.trials == "tenure") & (sel_counts.W == "W1.3") & (sel_counts["T"] == "T_a") & (sel_counts.E == "E_a") & (sel_counts.units == "all")].iloc[0]'),
('''    for u in range(len(s["units"])):
        sig[hash(s["counts"][u].tobytes())] += 1
print("unit rows with a binned spike train identical to another row:", sum(v for v in sig.values() if v > 1))''',
'''    for u in range(len(s["units"])):
        if s["counts"][u].any():
            sig[hash(s["counts"][u].tobytes())] += 1
print("unit rows with spikes whose binned spike train is identical to another row's:", sum(v for v in sig.values() if v > 1))'''),
('''      np.round(np.percentile([S[a]["counts"]''','''      np.round(np.nanpercentile([S[a]["counts"]'''),
('''print("experiment_description against trials with photostimulation (sessions):")''','''none_s = pd.Series({s["meta"]["path"]: int((s["lab"].stim_epoch == "none").sum()) for s in S if "stim_epoch" in s["lab"]})
print("photostimulation trials whose laser trace shows no light in the sample or delay window:", int(none_s.sum()),
      "of", int(lab.stim.sum()), "; sessions with any:", int((none_s > 0).sum()), "; the most:", none_s.sort_values().tail(3).to_dict())
p56 = none_s.sort_values().index[-1]
a56 = [a for a in beh_assets if a["path"] == p56][0]
h56 = h5py.File(remfile.File(f"{cbmap.API}/assets/{a56['asset_id']}/download/"), "r")
i56 = int(np.where(h56["intervals/trials/PhotostimulationType"][:] == 1)[0][0])
x = h56["stimulus/presentation/laser_power/data"][i56 * cbmap.LASER_BLOCK:(i56 + 1) * cbmap.LASER_BLOCK]
y = h56["stimulus/presentation/aom_input_trace/data"][i56 * cbmap.LASER_BLOCK:(i56 + 1) * cbmap.LASER_BLOCK]
print(f"{p56}, photostimulation trial {i56}: laser_power finite samples {int(np.isfinite(x).sum())} of {len(x)}; "
      f"aom_input_trace min {np.nanmin(y):.3f} max {np.nanmax(y):.3f} V")
h56.close()
print("experiment_description against trials with photostimulation (sessions):")'''),
]
for a,b in rep:
    assert a in s, a[:60]
    s=s.replace(a,b)
# ed9b variants
s=s.replace('''print("CS rate (Hz) over correct control trials in tenure: quartiles",''','''for name, kw in (("E b", dict(early="E_b")), ("all session trials", dict(use_tenure=False))):
    dcs2, _ = cbmap.unit_selectivity(S, rng_for(CLAIM), "T_a", W="W1.3", kind="CS", **kw)
    print(f"variant {name}: delay CS selective {int((dcs2.p_delay < 0.01).sum())} of {len(dcs2)} ({(dcs2.p_delay < 0.01).mean():.1%})")
print("CS rate (Hz) over correct control trials in tenure: quartiles",''')
open('nb.py','w').write(s)
EOF
grep -n "def zprof" -A 16 nb.py | head -5
```

```
762:def zprof(p, reading):
763-    """z-scored profile at 102 points; mean and s.d. from the 200 ms smoothed PSTH over the
764-    500 ms baseline."""
765-    sm = cbmap.smooth(p, 20)
766-    mu, sd = sm[:50].mean(), sm[:50].std()
```

**Agent**

Now rewriting the fig7c sections with the second z-score reading and an outlier variant.

**Agent calls Bash**

```bash
python - <<'EOF'
s=open('nb.py').read()
a=s.index('# %% [markdown]\n# ## fig7c-six-cs-types')
b=s.index('# %% [markdown]\n# ## Variants for blocked claims')
new='''# %% [markdown]
# ## fig7c-six-cs-types
#
# > Clustering CS activity profiles gives six Purkinje cell response types.
#
# CS PSTH in correct control trials (both types pooled, tenure), span -0.5 s to the end of the
# response epoch (3.9 s, W 1.3 s). Readings of the claims file: (a) 200 ms bins, linearly
# interpolated to 102 points; (b) the 10 ms PSTH smoothed with a 200 ms boxcar, sampled at 102
# evenly spaced times. The Methods say the PSTHs were "z-scored ... relative to the baseline
# spike rate before the sample epoch" without saying which spread divides; two readings are
# run: (time) the s.d. over the 500 ms baseline of the trial-averaged PSTH smoothed with a 200
# ms boxcar; (trials) the s.d. across trials of the baseline rate. PCA, top six scores, k-means
# (k-means++, 50 restarts, claim seed) for k = 2..20, Euclidean silhouette. Cells whose
# baseline spread is zero cannot be z-scored and are dropped (reported).

# %% tags=["claim:fig7c-six-cs-types"]
CLAIM = "fig7c-six-cs-types"
cs_rows = [(si, u) for si, s in enumerate(S) for u, (n, k) in enumerate(s["units"]) if k == "CS"]


def correct_only(l):
    return (l.hit & l.good & l.control & l.epoch_ok & ~l.early).values


def error_only(l):
    return (l.err & l.good & l.control & l.epoch_ok & ~l.early).values


def cs_trials(si, u, mask_fn):
    s = S[si]
    m = mask_fn(s["lab"]) & s["tenure"][u]
    return s["counts"][u][m] / cbmap.BIN if m.sum() else None


def zbase(c, zsd):
    """Baseline mean and spread of a cell's correct trials (c: trials x bins, Hz)."""
    p = c.mean(0)
    if zsd == "time":
        sm = cbmap.smooth(p, 20)
        return sm[:50].mean(), sm[:50].std()
    b = c[:, :50].mean(1)
    return b.mean(), b.std()


def zprof(c, reading, mu, sd):
    p = c.mean(0)
    if reading == "a":
        x = np.interp(np.linspace(0, 21, 102), np.arange(22), p[:440].reshape(22, 20).mean(1))
    else:
        x = np.interp(np.linspace(0, 439, 102), np.arange(440), cbmap.smooth(p, 20)[:440])
    return (x - mu) / sd


tr_c = {r: cs_trials(*r, correct_only) for r in cs_rows}
sil_rows, clusters = [], {}
for zsd, reading in itertools.product(("time", "trials"), ("a", "b")):
    keep, X = [], []
    for r in cs_rows:
        if tr_c[r] is None or len(tr_c[r]) < 2:
            continue
        mu, sd = zbase(tr_c[r], zsd)
        if sd > 0:
            keep.append(r)
            X.append(zprof(tr_c[r], reading, mu, sd))
    X = np.stack(X)
    Z = PCA(6).fit_transform(X)
    for k in range(5):
        sil = {}
        for nk in range(2, 21):
            km = KMeans(nk, n_init=50, random_state=int(rng_for(CLAIM, k).integers(2**31))).fit(Z)
            sil[nk] = silhouette_score(Z, km.labels_)
            if k == 0 and nk == 6:
                clusters[(zsd, reading)] = (keep, km.labels_)
            if k == 0 and nk == 2:
                small = np.bincount(km.labels_).min()
        best = max(sil, key=sil.get)
        sil_rows.append(dict(zscore=zsd, reading=reading, seed=k, cells=len(keep), dropped=len(cs_rows) - len(keep),
                             best_k=best, sil_best=sil[best], sil_6=sil[6], gap_6=sil[best] - sil[6],
                             best_k_from3=max((kk for kk in sil if kk >= 3), key=sil.get)))
        if k == 0:
            print(f"z {zsd}, reading {reading}: smallest cluster at k = 2 has {small} cell(s); max |z| {np.abs(X).max():.1f}; "
                  "silhouette by k:", {kk: round(v, 3) for kk, v in sil.items()})
            print("  cluster sizes at k = 6:", np.bincount(clusters[(zsd, reading)][1]).tolist())
sil_rows = pd.DataFrame(sil_rows)
print(sil_rows.round(4).to_string())

# %% [markdown]
# **Result: ...**

# %% [markdown]
# ## fig7c-cs-correct-error-same
#
# > No CS response type differs between correct and error trials.
#
# Six types from fig7c-six-cs-types (k = 6, its claim seed) under each of its readings. Per
# cell, mean z-scored CS rate in each epoch (sample, delay, response 1.3 s) in correct minus
# error trials (control, tenure, the baseline of the correct trials); two-tailed t-test against
# 0 across the cells of a type with at least one error trial; Bonferroni over 6 types x 3
# epochs.

# %% tags=["claim:fig7c-cs-correct-error-same"]
ce_summary = []
for (zsd, reading), (keep, lab6) in clusters.items():
    rows = []
    for ci, r in enumerate(keep):
        ce_ = cs_trials(*r, error_only)
        if ce_ is None:
            continue
        mu, sd = zbase(tr_c[r], zsd)
        row = dict(type=int(lab6[ci]))
        for ep, (a, b) in cbmap.epoch_windows("W1.3").items():
            i0, i1 = cbmap.bins((a, b))
            row[ep] = ((tr_c[r].mean(0)[i0:i1] - mu) / sd).mean() - ((ce_.mean(0)[i0:i1] - mu) / sd).mean()
        rows.append(row)
    d = pd.DataFrame(rows)
    tab = []
    for t_ in range(6):
        for ep in cbmap.EPOCHS:
            x = d[d.type == t_][ep]
            p = stats.ttest_1samp(x, 0).pvalue if len(x) > 1 else np.nan
            tab.append(dict(type=t_, epoch=ep, n=len(x), mean_diff=x.mean(), p=p, p_bonf=min(p * 18, 1) if np.isfinite(p) else np.nan))
    tab = pd.DataFrame(tab)
    sig = tab[tab.p_bonf < 0.05]
    print(f"z {zsd}, reading {reading}: cells with error trials {len(d)} of {len(keep)}")
    print(tab.round(4).to_string())
    print("  type and epoch pairs with Bonferroni P < 0.05:", sig[["type", "epoch"]].values.tolist(),
          "; types of one cell (no test):", tab[tab.n == 1].type.unique().tolist())
    ce_summary.append(dict(zscore=zsd, reading=reading, n_sig=len(sig), outside_response=int((sig.epoch != "response").sum())))
print(pd.DataFrame(ce_summary).to_string())

# %% [markdown]
# **Result: ...**

'''
s=s[:a]+new+s[b:]
open('nb.py','w').write(s)
EOF
cd $TMPDIR && . env/bin/activate && cp entries/zhu-2023/cbmap.py . && python - <<'EOF'
s=open('entries/zhu-2023/nb.py').read()
s=s.replace('S = cbmap.load_sessions(beh_assets, with_laser=True, workers=8)','import pickle; S = pickle.load(open("S.pkl","rb"))')
open('dev_nb.py','w').write(s)
EOF
time python dev_nb.py > dev_out.txt 2>&1; grep -n -A40 "^z time, reading a" dev_out.txt | head -80
```

```
real	5m10.847s
user	4m22.022s
sys	0m2.815s
385:z time, reading a: smallest cluster at k = 2 has 1 cell(s); max |z| 116.3; silhouette by k: {2: 0.951, 3: 0.292, 4: 0.209, 5: 0.192, 6: 0.207, 7: 0.195, 8: 0.183, 9: 0.193, 10: 0.16, 11: 0.168, 12: 0.171, 13: 0.165, 14: 0.16, 15: 0.161, 16: 0.163, 17: 0.156, 18: 0.152, 19: 0.148, 20: 0.145}
386-  cluster sizes at k = 6: [35, 1, 101, 56, 36, 13]
387-z time, reading b: smallest cluster at k = 2 has 1 cell(s); max |z| 124.7; silhouette by k: {2: 0.95, 3: 0.284, 4: 0.192, 5: 0.187, 6: 0.202, 7: 0.177, 8: 0.174, 9: 0.172, 10: 0.173, 11: 0.181, 12: 0.166, 13: 0.156, 14: 0.175, 15: 0.142, 16: 0.157, 17: 0.141, 18: 0.157, 19: 0.139, 20: 0.147}
388-  cluster sizes at k = 6: [106, 1, 13, 28, 44, 50]
389-z trials, reading a: smallest cluster at k = 2 has 1 cell(s); max |z| 9.3; silhouette by k: {2: 0.896, 3: 0.266, 4: 0.255, 5: 0.211, 6: 0.189, 7: 0.196, 8: 0.195, 9: 0.193, 10: 0.185, 11: 0.188, 12: 0.185, 13: 0.181, 14: 0.16, 15: 0.167, 16: 0.16, 17: 0.161, 18: 0.172, 19: 0.163, 20: 0.16}
390-  cluster sizes at k = 6: [107, 24, 1, 10, 62, 38]
391-z trials, reading b: smallest cluster at k = 2 has 1 cell(s); max |z| 10.0; silhouette by k: {2: 0.892, 3: 0.253, 4: 0.222, 5: 0.2, 6: 0.199, 7: 0.199, 8: 0.166, 9: 0.176, 10: 0.169, 11: 0.17, 12: 0.176, 13: 0.155, 14: 0.155, 15: 0.178, 16: 0.16, 17: 0.157, 18: 0.158, 19: 0.169, 20: 0.146}
392-  cluster sizes at k = 6: [33, 1, 97, 60, 37, 14]
393-    zscore reading  seed  cells  dropped  best_k  sil_best   sil_6   gap_6  best_k_from3
394-0     time       a     0    242        8       2    0.9509  0.2065  0.7444             3
395-1     time       a     1    242        8       2    0.9509  0.2084  0.7425             3
396-2     time       a     2    242        8       2    0.9509  0.2089  0.7420             3
397-3     time       a     3    242        8       2    0.9509  0.2071  0.7438             3
398-4     time       a     4    242        8       2    0.9509  0.2232  0.7277            
[... 57 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && grep -A6 "zscore reading  n_sig" dev_out.txt; grep -B2 -A12 "ed9b\|variant E b" dev_out.txt | grep -i "variant\|delay:" ; grep -n "photostimulation trials whose laser" -A2 dev_out.txt; grep -n "identical" dev_out.txt; date -u
```

```
zscore reading  n_sig  outside_response
0    time       a      1                 0
1    time       b      1                 0
2  trials       a      1                 0
3  trials       b      2                 0
Purkinje cells with significant SS delay selectivity: 31
at least 1 error trial(s) of each type: n = 30
  delay: CS 15 (6.0%), SS 31 (12.4%); CS untested 8
variant E b: delay CS selective 14 of 250 (5.6%)
variant all session trials: delay CS selective 13 of 250 (5.2%)
103:photostimulation trials whose laser trace shows no light in the sample or delay window: 4279 of 11470 ; sessions with any: 150 ; the most: {'sub-BAYLORZJA03/sub-BAYLORZJA03_ses-20210909_ecephys+ogen.nwb': 254, 'sub-BAYLORZJC04/sub-BAYLORZJC04_ses-20211212_obj-1k6h5lk_ecephys+ogen.nwb': 311, 'sub-BAYLORZJC02/sub-BAYLORZJC02_ses-20211123_ecephys+ogen.nwb': 342}
104-sub-BAYLORZJC02/sub-BAYLORZJC02_ses-20211123_ecephys+ogen.nwb, photostimulation trial 0: laser_power finite samples 0 of 100000; aom_input_trace min 0.940 max 0.948 V
105-experiment_description against trials with photostimulation (sessions):
68:unit rows with spikes whose binned spike train is identical to another row's: 0
Wed Dec  9 05:54:13 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
ls schemas; python - <<'EOF'
import json,glob
for f in glob.glob('schemas/*attempt*'):
    s=json.load(open(f)); print(f); 
    def walk(d,p=''):
        if isinstance(d,dict):
            if 'properties' in d:
                for k,v in d['properties'].items():
                    print(p+k, v.get('enum','') if isinstance(v,dict) else '', (v.get('type','') if isinstance(v,dict) else ''))
                    walk(v,p+'  ')
            for k in ('items','additionalProperties'):
                if k in d and isinstance(d[k],dict): walk(d[k],p)
            for k in ('$defs','definitions'):
                if k in d:
                    for kk,vv in d[k].items(): print(p+'DEF '+kk); walk(vv,p+'  ')
    walk(s)
EOF
```

```
attempt.schema.json
claims.schema.json
entry.schema.json
paper-match.schema.json
record.schema.json
schemas/attempt.schema.json
schema_version  
id  string
datasets  array
  archive  string
  id  string
  version  string
  modified  string
  doi  string
  relation ['primary', 'reuses'] 
missing_datasets  array
  archive  string
  id  string
  name  string
  why  string
[... 96 more lines not kept]
```

**Agent calls Bash**

```bash
mv nb.py $TMPDIR/nb.py 2>/dev/null || mv entries/zhu-2023/nb.py $TMPDIR/nb.py; cd $TMPDIR && python - <<'EOF'
s=open('nb.py').read()
s=s.replace("# **Result: ...** filled in below after the run.","# **Result: ...**")
R=[
"""**Result: reproduced, under the reading that counts each shank of the two-shank probe as a penetration.** The dandiset holds 1,451 single units (1,366 ± 136.6) from 36 mice (36) in 264 sessions (271 ± 27.1), all labelled left cerebellar cortex at negative (left) ML coordinates. Each session's electrode group records one penetration, 264 in all, outside 542 ± 54.2; two shanks per insertion give 528, within it. Without BAYLORNL58Z, whose genotype lists no Pcp2-cre copy, there are 1,365 units from 35 mice. The 265 units of the Sim1-cre mouse are counted apart; there are no ALM units.""",
"""**Result: reproduced.** With GoodTrials only, the mean over 36 mice is 76.91% (s.d. 7.74) with trials pooled per mouse and 76.55% (s.d. 7.54) as the mean of session values, both within 78.55 ± 6.83; with all trials 76.86% and 76.50%.""",
"""**Result: reproduced under one combination of readings, resting on the assumption that a unit's trials are its tenure.** With each unit's trials limited to those from its first to its last trial id, the test on all correct trials (T a), early licks out (E a), a 1.3 s response epoch and all 1,451 units give 40, 127 and 388 selective units, all within tolerance (42, 134, 402); E b gives 40, 125, 387 and W 1.5 s gives 40, 127, 376. Over all trials of each session the same test gives 25, 96 and 265, and no combination is within tolerance. Under T b the counts are lower (tenure, all units: 26 to 33, 94 to 103 and 274 to 297 over the five seeds). Without BAYLORNL58Z the response count is 352, outside tolerance. The order sample < delay < response holds under every reading.""",
"""**Result: not reproduced.** Under the reading that matches fig2e-selective-counts, 459 units are selective in at least one epoch (the paper's two counts sum to 537), and 25 of them have no preference (fewer than 16 correct trials of a type). Under the claim's seed and W 1.3 s, 209 prefer 'lick right' and 225 'lick left' by their first selective epoch (a), and 196 and 238 by their largest selectivity (b). Over five seeds and both W, the right counts are 186 to 213 and the left 218 to 238, below the tolerance ranges (223.2 to 272.8 and 260.1 to 317.9). More units prefer 'lick left' in every reading, as in the paper. The intermingling across regions could not be tested.""",
"""**Result: partially reproduced; parts 1 and 2 hold under the claim's seed, and part 3 could not be tested.** Part 1: the 37 sample-selective neurons peak at 5.77 Hz in the sample epoch, and their mean over the last 500 ms of the delay is 2.23 Hz, below half the peak. Part 2: the 122 delay-selective neurons with a selectivity value rise from 5.21 Hz in the first 500 ms of the delay to 8.13 Hz in the last 500 ms, peaking at 2.405 s, within the last 300 ms. Under the other four seeds the rise holds (4.46 to 5.20 against 7.23 to 8.24 Hz), but the peak falls at 2.185 to 2.295 s, just before the last 300 ms, so part 2 depends on the seed.""",
"""**Result: partially reproduced; the testable parts hold, and the lobule part could not be tested.** For the 122 delay-selective neurons, selectivity with the delay preference falls from 7.64 Hz in the last 500 ms of the delay to 1.15 Hz over the response epoch (W 1.5 s: 1.02 Hz). Of the 64 neurons selective in both epochs, 30 (47%) invert their preference (29 to 33 over seeds and W). 314 neurons are selective in the response epoch only. Response-selective units are found at 9 of the 10 recording sites; the site without any holds 9 units.""",
"""**Result: reproduced.** Of 127 delay-selective neurons, 106 (83.5%) ramp under test reading a and 112 (88.2%) under b, and 64 of 106 (60.4%) and 67 of 112 (59.8%) of the ramping neurons ramp up. Among the 434 neurons selective in any epoch with a delay preference, 271 (62.4%) and 328 (75.6%) ramp, 62.4% and 60.1% of them up. The values are the same under all five seeds.""",
"""**Result: not reproduced.** Under the main reading (all sessions with delay photostimulation, inclusion and preference a, claim seed), 68 neurons from 14 mice meet the inclusion (88 ± 8.8 expected). Their late-delay selectivity is 5.41 Hz in control trials and 2.93 Hz in delay photostimulation trials (ratio 0.54). That is still above 0 (P = 0.041) and not significantly below control (paired P = 0.056). Under no combination of the session, inclusion and preference readings does the criterion hold (paired P 0.019 to 0.90). At the lobule VII site, the only recording site the Methods name as a conjunction region, 6 neurons (inclusion a) fall from 5.19 to -1.36 Hz (paired P = 0.10), and 2 under inclusion b.""",
"""**Result: partially reproduced; the total holds, and the region counts could not be tested.** 250 units have both SS and CS (244 ± 24.4), 228 without BAYLORNL58Z (also within).""",
"""**Result: not reproduced.** In the delay epoch, 15 of 250 Purkinje cells (6.0%) have significant CS selectivity, above the 5% bound of the criterion; 31 (12.4%) have significant SS selectivity. In the sample epoch the CS fraction is 0.8% and in the response epoch 14.0%. The variants give 5.6% (early licks kept) and 5.2% (all trials of the session), also above 5%.""",
"""**Result: not reproduced.** Under all four readings (two profiles by two z-scores) and all five seeds, the largest silhouette is at k = 2 (0.89 to 0.95), where one cell forms a cluster on its own. Among k of 3 or more, k = 3 has the largest silhouette. Six clusters score 0.19 to 0.22.""",
"""**Result: reproduced.** With six types forced (k = 6), under each of the four readings one or two type and epoch pairs differ between correct and error trials after Bonferroni correction, all in the response epoch, which the criterion does not count against the claim. No type differs in the sample or delay epoch. Under every reading one type holds a single cell and cannot be tested. The six types are not the best clustering here (fig7c-six-cs-types).""",
]
parts=s.split("# **Result: ...**")
assert len(parts)==len(R)+1, len(parts)
out=parts[0]
for r,p in zip(R,parts[1:]):
    out+="# "+r+p
s=out
summary='''# %% [markdown]
# ## Summary
#
# | Claim | Outcome |
# |---|---|
# | methods-recording-yield | reproduced (penetrations counted per shank) |
# | methods-expert-performance | reproduced |
# | fig2e-selective-counts | reproduced, resting on the unit tenure assumption |
# | ed4c-preference-counts | not reproduced |
# | fig2e-selectivity-dynamics | partially reproduced (part 3 not testable; seed sensitive) |
# | fig2e-response-collapse | partially reproduced (lobule part not testable) |
# | ed4fg-ramping | reproduced |
# | fig5c-cerebellar-selectivity-abolished | not reproduced |
# | methods-purkinje-count | partially reproduced (region counts not testable) |
# | ed9b-few-cs-selective | not reproduced |
# | fig7c-six-cs-types | not reproduced |
# | fig7c-cs-correct-error-same | reproduced |
# | 7 anatomy claims, methods-anatomy-counts, ed2-mouselight-divergent, ed5-movement-not-explaining, ed6g-voxel-product, 8 behavioural mapping claims, 3 ALM claims | blocked, data missing |
# | ed2ei-functional-alm-input, ed6a-fraction-conjunction, fig3c-selectivity-conjunction, fig3e-medial-vs-lateral, ed7d-dentate-no-localization, fig7b-ss-selectivity, fig7b-cs-no-selectivity, fig7d-cs-types-not-localized | blocked, metadata insufficient |
#
# A failure to reproduce here may be a failure of this attempt, not of the paper: see the
# reasoning and the differences from the paper's method.
#
# How the analysis differs from the paper's. Units carry no position, so nothing is grouped by
# region. Each unit is analysed over its tenure, the trials from its first to its last trial id
# in the units table; the paper does not say how a unit's trials were chosen, and over all
# trials the counts of selective units fall well below the paper's. Trials whose sample or delay
# epoch in the file is not 1.3 s are left out. The epoch of each photostimulation trial is read
# from the laser trace. Recording sessions are taken as the paper's Figure 5 sessions by their
# photostimulation, with the site named in the Methods as a second reading.
#
# What was found about the dataset. It holds the behaviour sessions with cerebellar recordings
# and the passive Sim1-cre sessions of one of the paper's two mice; it holds no anatomy, ALM
# recordings, behaviour-only mapping, video or lick times. No unit has a CCF position or a
# lobule; the electrode table repeats the probe's entry coordinates. Cell type (SS or CS) is
# only in the names of the waveform series, whose electrode references point past the end of
# the electrode table. The trials over which a unit was recorded are only implicit in the
# per-spike trial ids. The PhotostimulationType description is that of an ALM photoinhibition
# experiment, the trial table does not say which epoch was stimulated, the laser trace is all
# NaN in some sessions with photostimulation trials, and its power values are far below the
# Methods' powers. experiment_description disagrees with the trial tables on whether a session
# has photostimulation in 50 sessions.

# %%'''
s=s.replace('''# %% [markdown]
# ## Summary
#
# Filled in after the run.

# %%''',summary)
open('nb.py','w').write(s)
EOF
grep -c "Result:" $TMPDIR/nb.py; date -u
```

```
12
Wed Dec  9 05:55:09 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . env/bin/activate && jupytext --to ipynb nb.py -o entries/zhu-2023/reproduce_zhu_2023.ipynb >/dev/null && cd entries/zhu-2023 && python -c "
import json;nb=json.load(open('reproduce_zhu_2023.ipynb'));print(len(nb['cells']));print([c['metadata'].get('tags') for c in nb['cells'] if c['metadata'].get('tags')])
print(nb['metadata'])"
cat > requirements.in <<'EOF'
h5py
numpy
pandas
remfile
scikit-learn
scipy
EOF
cat > entry.yaml <<'EOF'
schema_version: 1
name: zhu-2023
type: reproduction
title: Cerebellar activity map during motor planning (Zhu et al. 2023)
description: Tests the findings of Zhu, Hasanbegovic, Liu, Gao and Li (2023) on dandiset 000572, which
  holds the cerebellar silicon probe recordings of 36 mice during a delayed response task, with
  photostimulation of Purkinje cells in part of the sessions, and the recordings of one Sim1-cre
  mouse during ALM photostimulation. It counts units, sessions and Purkinje cells, measures
  performance, trial-type selectivity in each epoch and its time course, ramping, the effect of
  photostimulation on delay selectivity, and the complex spike selectivity and response types of
  Purkinje cells. The anatomy, ALM recordings, behavioural optogenetic mapping and video of the
  paper are not in the dandiset, and its units carry no position.
license: Apache-2.0
notebooks:
- path: reproduce_zhu_2023.ipynb
  title: Reproducing Zhu et al. (2023) from dandiset 000572
  runtime_minutes: 15
helpers:
- cbmap.py
related:
- id: dandi:000572/0.230826.0140
  relation: uses_data
- id: doi:10.1038/s41593-023-01453-x
  relation: reproduces
EOF
python tools/entry.py lock . 2>&1 | tail -3; cat entry.yaml | grep python
```

```
56
[['sanity'], ['sanity'], ['finding-no-unit-position'], ['finding-event-electrodes-out-of-range'], ['finding-unit-tenure'], ['finding-photostim-labels'], ['finding-laser-power'], ['finding-counts'], ['claim:methods-recording-yield'], ['claim:methods-expert-performance'], ['claim:fig2e-selective-counts'], ['claim:ed4c-preference-counts'], ['claim:fig2e-selectivity-dynamics'], ['claim:fig2e-response-collapse'], ['claim:ed4fg-ramping'], ['claim:fig5c-cerebellar-selectivity-abolished'], ['claim:methods-purkinje-count'], ['claim:ed9b-few-cs-selective'], ['claim:fig7c-six-cs-types'], ['claim:fig7c-cs-correct-error-same'], ['variant:fig7b-all-purkinje'], ['variant:ed6a-sites']]
{'jupytext': {'cell_metadata_filter': 'tags,-all', 'main_language': 'python', 'notebook_metadata_filter': '-all'}}
wrote zhu-2023/requirements.lock.txt (Python 3.13, with hashes)
python: "3.13"
```

**Agent calls Bash**

```bash
cd  && python -c "
import json;nb=json.load(open('entries/fouke-2025/reproduce_fouke_2025.ipynb'));print(nb['metadata'], nb['nbformat'], nb['nbformat_minor'])
nb2=json.load(open('entries/zhu-2023/reproduce_zhu_2023.ipynb'));nb2['metadata']=nb['metadata'];json.dump(nb2,open('entries/zhu-2023/reproduce_zhu_2023.ipynb','w'),indent=1)
"; python tools/entry.py check entries/zhu-2023 2>&1 | tail -20
```

```
{'kernelspec': {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'}} 4 5
0 error(s)
```

**Agent**

The entry passes `check`. Running the full streamed notebook from a clean environment now (estimated 15 minutes).

**Agent calls Bash**

```bash
date -u && time python tools/entry.py run entries/zhu-2023 2>&1 | tail -15; date -u
```

```
Wed Dec  9 05:55:37 UTC 2026
Installed kernelspec registry-zhu-2023 in executed/zhu-2023/.venv/share/jupyter/kernels/registry-zhu-2023
pass  reproduce_zhu_2023.ipynb  (689 s)

real	11m31.170s
user	5m29.980s
sys	0m26.228s
Wed Dec  9 06:07:08 UTC 2026
```

**Agent calls Bash**

```bash
ls executed/zhu-2023/ && python - > $TMPDIR/exec_out.txt <<'EOF'
import json
nb=json.load(open('executed/zhu-2023/reproduce_zhu_2023.ipynb'))
for c in nb['cells']:
    if c['cell_type']!='code': continue
    print('=== TAGS', c['metadata'].get('tags'))
    for o in c.get('outputs',[]):
        if 'text' in o: print(''.join(o['text']))
        elif 'data' in o and 'text/plain' in o['data']: print(''.join(o['data']['text/plain']))
EOF
diff <(grep -v "loaded 264\|run time" $TMPDIR/exec_out.txt | grep -v "^===" ) <(grep -v "loaded 264\|run time" $TMPDIR/dev_out.txt) | head -60
```

```
reproduce_zhu_2023.ipynb
result.json
8,9d7
< 
< 
63c61
< mean laser power in the stimulated window (file units, mW): 5th, 50th, 95th percentile [0.076 0.776 1.096]
---
> mean laser power in the stimulated window (file units, mW): 5th, 50th, 95th percentile [0.027 0.387 0.57 ]
69d66
< 
79d75
< 
82d77
< 
84d78
< 
86d79
< 
90d82
[... 42 more lines not kept]
```

**Agent calls Bash**

```bash
diff <(grep -v "loaded 264\|run time" $TMPDIR/exec_out.txt | grep -v "^===" | grep -v "^$") <(grep -v "loaded 264\|run time" $TMPDIR/dev_out.txt | grep -v "^$"); grep -n "photostimulation power in these" $TMPDIR/exec_out.txt
```

```
55c55
< mean laser power in the stimulated window (file units, mW): 5th, 50th, 95th percentile [0.076 0.776 1.096]
---
> mean laser power in the stimulated window (file units, mW): 5th, 50th, 95th percentile [0.027 0.387 0.57 ]
101c101
< mean power in the stimulated window per session (median over its trials), quantiles: [0.034 0.077 0.776 0.777 1.125]
---
> mean power in the stimulated window per session (median over its trials), quantiles: [0.009 0.028 0.386 0.387 0.585]
358c358
< photostimulation power in these sessions (file values, mW), median: 0.079
---
> photostimulation power in these sessions (file values, mW), median: 0.029
417:photostimulation power in these sessions (file values, mW), median: 0.079
```

**Agent calls Bash**

```bash
cd $TMPDIR && python - <<'EOF'
s=open('nb.py').read()
a=s.index('# %% tags=["finding-laser-power"]'); b=s.index('# %% tags=["finding-counts"]')
s=s[:a]+'''# %% tags=["finding-laser-power"]
# The laser power trace is in mW by its unit. Its mean over the stimulated window (non-NaN
# samples) is near 0.78 mW in some sessions, as in the Methods (0.8 to 1.2 mW), and near a tenth
# of that in others; most of each trial's block is NaN.
ps = pd.DataFrame([dict(subject=s["meta"]["subject"], session=s["meta"]["session"],
                        power=np.nanmedian(s["lab"].stim_power))
                   for s in S if "stim_power" in s["lab"] and s["lab"].stim_power.notna().any()])
low = ps.power < 0.3
print("sessions with a measured power:", len(ps), "; below 0.3 mW:", int(low.sum()), "; above:", int((~low).sum()))
print(f"median power, low group {ps.power[low].median():.4f} mW, high group {ps.power[~low].median():.4f} mW, "
      f"ratio {ps.power[~low].median() / ps.power[low].median():.2f}")
print("range, low group", np.round([ps.power[low].min(), ps.power[low].max()], 3), "; high group", np.round([ps.power[~low].min(), ps.power[~low].max()], 3))
print("subjects with low and with high sessions:", sorted(set(ps.subject[low]) & set(ps.subject[~low])))
print("session dates, low group", ps.session[low].min(), "to", ps.session[low].max(), "; high group", ps.session[~low].min(), "to", ps.session[~low].max())
x = h["stimulus/presentation/laser_power/data"][int(np.where(pt == 1)[0][0]) * cbmap.LASER_BLOCK:][:cbmap.LASER_BLOCK]
print("NaN samples in one stimulated trial's block:", int(np.isnan(x).sum()), "of", len(x))
h.close()

'''+s[b:]
s=s.replace("NaN in some sessions with photostimulation trials, and its power values are far below the\n# Methods' powers.","NaN in some sessions with photostimulation trials, and its power values in part of the\n# sessions are a tenth of those in the others and of the Methods' powers.")
open('nb.py','w').write(s)
EOF
grep -n "tenth of those" nb.py | head; . env/bin/activate && python - <<'EOF'
# quick dev check of the new cell on cached S (power values from older run differ, only check it executes)
EOF
cd $TMPDIR && python - <<'EOF'
import pickle,numpy as np,pandas as pd
EOF
```

```
965:# sessions are a tenth of those in the others and of the Methods' powers. experiment_description disagrees with the trial tables on whether a session
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && python - <<'EOF'
s=open('nb.py').read()
s=s.replace("""# NaN in some sessions with photostimulation trials, and its power values in part of the
# sessions are a tenth of those in the others and of the Methods' powers. experiment_description disagrees with the trial tables on whether a session
# has photostimulation in 50 sessions.""","""# NaN in some sessions with photostimulation trials, and its power values in part of the
# sessions are a tenth of those in the others and of the Methods' powers.
# experiment_description disagrees with the trial tables on whether a session has
# photostimulation in 50 sessions.""")
open('nb.py','w').write(s)
EOF
grep -n "photostimulation in 50" -B3 nb.py
```

```
964-# NaN in some sessions with photostimulation trials, and its power values in part of the
965-# sessions are a tenth of those in the others and of the Methods' powers.
966-# experiment_description disagrees with the trial tables on whether a session has
967:# photostimulation in 50 sessions.
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . env/bin/activate && jupytext --to ipynb nb.py -o entries/zhu-2023/reproduce_zhu_2023.ipynb >/dev/null && cd  && python -c "
import json;nb=json.load(open('entries/zhu-2023/reproduce_zhu_2023.ipynb'));nb['metadata']={'kernelspec': {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'}};json.dump(nb,open('entries/zhu-2023/reproduce_zhu_2023.ipynb','w'),indent=1)" && date -u && python tools/entry.py run entries/zhu-2023 2>&1 | tail -3; date -u
```

```
Wed Dec  9 06:07:42 UTC 2026
Installed kernelspec registry-zhu-2023 in executed/zhu-2023/.venv/share/jupyter/kernels/registry-zhu-2023
pass  reproduce_zhu_2023.ipynb  (707 s)
Wed Dec  9 06:19:34 UTC 2026
```

**Agent calls Bash**

```bash
python - <<'EOF'
import json
nb=json.load(open('executed/zhu-2023/reproduce_zhu_2023.ipynb'))
for c in nb['cells']:
    t=c['metadata'].get('tags',[])
    if c['cell_type']=='code' and any(x in t for x in ['finding-laser-power','finding-photostim-labels']):
        for o in c.get('outputs',[]): print(''.join(o.get('text','')))
    if c['cell_type']=='code' and not t and 'run time' in ''.join(c['source']):
        for o in c.get('outputs',[]): print(''.join(o.get('text','')))
EOF
```

```
(258, 17) trials in sub-BAYLORNL23/sub-BAYLORNL23_ses-20190225_ecephys+ogen.nwb

PhotostimulationType description: "0"--non-stimulation trials;
"1"--photoinhibition of left ALM; One light spot (diameter 1 mm); Early Delay (start from the onset of delay epoch); 800ms (200ms ramp);
"2"--photoinhibition of right ALM; One light spot (diameter 1 mm); Early Delay (start from the
values in all files: {0.0: 81200, 1.0: 13758, nan: 268}

trial 42: laser on from 0.577 to 1.009 s after trial start; pole in at 0.57, delay onset at 1.87; peak 0.136 mW
trial 43: laser on from 0.578 to 1.010 s after trial start; pole in at 0.57, delay onset at 1.87; peak 0.137 mW

trial 45: laser on from 0.578 to 1.010 s after trial start; pole in at 0.57, delay onset at 1.87; peak 0.137 mW
photostimulation trials whose laser trace shows no light in the sample or delay window: 4279 of 11470 ; sessions with any: 150 ; the most: {'sub-BAYLORZJA03/sub-BAYLORZJA03_ses-20210909_ecephys+ogen.nwb': 254, 'sub-BAYLORZJC04/sub-BAYLORZJC04_ses-20211212_obj-1k6h5lk_ecephys+ogen.nwb': 311, 'sub-BAYLORZJC02/sub-BAYLORZJC02_ses-20211123_ecephys+ogen.nwb': 342}

sub-BAYLORZJC02/sub-BAYLORZJC02_ses-20211123_ecephys+ogen.nwb, photostimulation trial 0: laser_power finite samples 0 of 100000; aom_input_trace min 0.940 max 0.948 V
experiment_description against trials with photostimulation (sessions):
n_stim_trials                                       False  True 
experiment                                                      
experimentType: behavior, extracellular                67     14
experimentType: behavior, extracellular, photostim     36    147
experimentType: passive, extracellular, photostim       0     25
[... 10 more lines not kept]
```

**Agent calls Write**

```json
{
 "file_path": "entries/zhu-2023/README.md",
 "content": "# Zhu, Hasanbegović, Liu, Gao & Li (2023) from dandiset 000572\n\nTests the findings of [Zhu et al. (2023)](https://doi.org/10.1038/s41593-023-01453-x) that can be\ntested on [DANDI:000572](https://dandiarchive.org/dandiset/000572/0.230826.0140), which holds the\ncerebellar silicon probe recordings of 36 mice during the delayed response task (264 sessions,\n1,451 units, 250 of them Purkinje cells with simple and complex spikes), with photostimulation of\nPurkinje cells in part of the sessions, and 25 sessions of one Sim1-cre mouse during ALM\nphotostimulation. The anatomy, the ALM recordings, the behaviour-only optogenetic mapping, the\nvideo and the lick times are not in it, and no unit has a position, so every claim that groups\nunits by region is blocked.\n\n| Claim | Outcome |\n|---|---|\n| Units, mice, sessions and penetrations of the activity map | Reproduced (penetrations counted per shank) |\n| Expert performance, 78.55% ± 6.83% | Reproduced |\n| Selective units in the sample, delay and response epochs (42, 134, 402) | Reproduced, resting on an assumption |\n| 248 'lick right' and 289 'lick left' preferring units | Not reproduced |\n| Sample selectivity fades, delay selectivity ramps up | Partially reproduced |\n| Preparatory activity collapses in the response epoch | Partially reproduced |\n| Most delay-selective units ramp, most of them up | Reproduced |\n| Photostimulation abolishes cerebellar delay selectivity (Fig. 5c) | Not reproduced |\n| 244 identified Purkinje cells | Partially reproduced |\n| Few Purkinje cells have selective complex spikes | Not reproduced |\n| Six complex spike response types | Not reproduced |\n| No response type differs between correct and error trials | Reproduced |\n| Anatomy, MouseLight, video, behavioural mapping and ALM recordings (22 claims) | Blocked: data missing |\n| Claims that group units by region (8 claims) | Blocked: metadata insufficient |\n\nA failure to reproduce here may be a failure of this attempt, not of the paper: see the\nreasoning and the differences from the paper's method.\n\nUnits are recorded over part of a session only, which the files show only through the trial id\nof each spike. The analysis uses each unit's trials from its first to its last trial id; over all\ntrials of the session, the counts of selective units are well below the paper's. The checks made\nin the notebook: counts of subjects, sessions, units, trials and outcomes; the epoch lengths in\nthe trial table; the epoch of each photostimulation trial, from the laser trace; the match of\neach units-table row to its waveform series; duplicate recordings (none found); and the clock\nshared by spikes and trials (response-epoch selectivity in 24.9% of unit rows with the true trial\nlabels, 3.1% with labels shifted by one trial). The problems found are listed in the attempt\nrecord, [`attempts/zhu-2023-01.yaml`](../../attempts/zhu-2023-01.yaml), with the reasons and the\ndifferences from the paper's method.\n\n- `reproduce_zhu_2023.ipynb`: the analysis. It takes about twelve minutes, most of it streaming\n  the files.\n- `cbmap.py`: loading the sessions, the epoch of each photostimulation trial, the unit tenure,\n  and the selectivity measures of the Methods. Other notebooks on this dandiset can import it.\n"
}
```

```
File created successfully at: entries/zhu-2023/README.md (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
grep -c "^- id:" claims/zhu-2023.yaml; grep "^- id:" claims/zhu-2023.yaml | tr '\n' ' '
```

```
42
- id: methods-recording-yield - id: methods-expert-performance - id: methods-anatomy-counts - id: fig1e-alm-input-divergent - id: ed1h-contralateral-stronger - id: ed1eg-cre-control-similar - id: ed2-mouselight-divergent - id: ed2ei-functional-alm-input - id: fig1h-output-purkinje - id: ed3ab-vm-projecting-caudal-fn - id: ed3fj-dentate-distinct - id: fig3b-input-output-misaligned - id: fig2e-selective-counts - id: ed4c-preference-counts - id: fig2e-selectivity-dynamics - id: fig2e-response-collapse - id: ed4fg-ramping - id: ed5-movement-not-explaining - id: ed6a-fraction-conjunction - id: fig3c-selectivity-conjunction - id: fig3e-medial-vs-lateral - id: ed6g-voxel-product - id: ed7d-dentate-no-localization - id: fig4a-mapping-counts - id: fig4c-sample-little-effect - id: fig4c-delay-spots - id: fig4c-response-left-bias - id: ed8cd-reaction-ignore - id: fig4d-conjunction-strongest - id: ed8e-side-by-side - id: ed8f-dentate-misaligned - id: fig5c-cerebellar-selectivity-abolished - id: fig6b-alm-activity-changes - id: fig6c-alm-selectivity-conjunction - id: fig6c-both-alm-hemispheres - id: methods-purkinje-count - id: fig7b-ss-selectivity - id: fig7b-cs-no-selectivity - id: ed9b-few-cs-selective - id: fig7c-six-cs-types - id: fig7c-cs-correct-error-same - id: fig7d-cs-types-not-localized
```

**Agent calls Bash**

```bash
cat > $TMPDIR/mkattempt.py <<'PYEOF'
import yaml
NB = "reproduce_zhu_2023.ipynb"
def blocked(claim, by, notes, deviations=None):
    d = dict(claim=claim, outcome="blocked", blocked_by=by, notes=notes)
    if deviations: d["deviations"] = deviations
    return d
ANAT = ("The dandiset holds only extracellular recordings (289 NWB files, each with a trial table, "
        "units, waveform series and the laser trace; asset summary approaches electrophysiological and "
        "optogenetic). It holds no histology, tracing, annotated mossy fiber terminals or labeled "
        "Purkinje cells. The paper names no other archive for them; its Source Data files are figure "
        "values, not the annotated cells.")
MAP = ("The behaviour-only optogenetic mapping sessions (4 x 4 grid, posterior vermis spot, four-spot "
       "sessions) are not in the dandiset. Every one of its 289 files is a recording session with one "
       "photostimulation site, the recording craniotomy (rec_ap_ml equals stim_ap_ml in all 264 "
       "behaviour sessions; sanity cell), and no file holds the grid experiments' 60% photostimulation "
       "trials at 16 sites.")
ALM = ("The dandiset holds no ALM recordings. All 289 files record from 'Left cerebellar cortex' (the "
       "only electrode location string), and the ALM photostimulation files (Sim1-cre) record the "
       "cerebellum.")
POS = ("No unit has a position. The units table holds spike times and per-spike trial ids only, the "
       "electrodes table repeats the probe's entry coordinates (AP, ML from lambda, depth) and the "
       "location 'Left cerebellar cortex' for every channel, and nothing gives a CCF position or a "
       "lobule (finding-no-unit-position). The ten recording sites cannot be assigned to sub-lobules "
       "by the Methods' CCF thresholds without the unit positions.")
out = []
out.append(dict(claim="methods-recording-yield", outcome="reproduced", assumed=True, notebook=NB,
    output="claim:methods-recording-yield", measured=[1451, 36, 264, 528],
    notes=("1,451 single units (SS rows; no CS row lacks an SS row) from 36 mice in 264 sessions, all "
           "within tolerance. Each session's electrode group gives one penetration (penetrationN), 264 in "
           "all, outside 542 +/- 54.2; counting the two shanks of each probe insertion gives 528, within "
           "it. All units are in the left cerebellar cortex (one location string; ML coordinates -0.5 to "
           "-3.5 mm). Without BAYLORNL58Z (86 units) there are 1,365 units from 35 mice. The Sim1-cre "
           "mouse's 265 units are counted apart; the dandiset holds no ALM units."),
    deviations=["Penetrations are counted as two per session, one per shank of the two-shank H2 probe. The "
                "files record one penetration per session; the paper's 542 is exactly twice its 271 "
                "sessions, which this reading follows. It is an assumption.",
                "264 sessions where the paper has 271; 1,451 units where it has 1,366."]))
out.append(dict(claim="methods-expert-performance", outcome="reproduced", notebook=NB,
    output="claim:methods-expert-performance", measured=76.91,
    notes=("Control trials, GoodTrials only, without early licks and ignores, 36 mice and 262 sessions with "
           "such trials. Reading (a), trials pooled per mouse, 76.91% (s.d. 7.74, range 59.1 to 93.4); "
           "reading (b), mean of session values, 76.55% (s.d. 7.54). With all trials, 76.86% and 76.50%."),
    deviations=["GoodTrials only, as the column's description asks ('discard for analyses'); all trials shown "
                "as a variant, with the same outcome."]))
for c in ["methods-anatomy-counts", "fig1e-alm-input-divergent", "ed1h-contralateral-stronger",
          "ed1eg-cre-control-similar"]:
    n = ANAT
    if c == "methods-anatomy-counts":
        n += (" The count of units registered to the last template section also needs unit CCF positions, "
              "which the files lack.")
    out.append(blocked(c, "data_missing", n))
out.append(blocked("ed2-mouselight-divergent", "data_missing",
    "The MouseLight reconstructions are public, but ALM-recipient pons comes from the paper's two-colour "
    "ALM injections (Extended Data Fig. 2a), which are not in the dandiset and not deposited elsewhere "
    "as far as the paper says. " + ANAT))
out.append(blocked("ed2ei-functional-alm-input", "metadata_insufficient",
    "The Sim1-cre recordings are in the dandiset for one of the paper's two mice (BAYLORZJP01, 25 "
    "sessions, 265 units, where the paper has 393 neurons from 2 mice). " + POS + " The test compares "
    "conjunction, input-dominant and output-dominant regions, so it cannot be run. The second mouse is "
    "missing too (finding-counts)."))
for c in ["fig1h-output-purkinje", "ed3ab-vm-projecting-caudal-fn", "ed3fj-dentate-distinct",
          "fig3b-input-output-misaligned"]:
    out.append(blocked(c, "data_missing", ANAT))
out.append(dict(claim="fig2e-selective-counts", outcome="reproduced", assumed=True, notebook=NB,
    output="claim:fig2e-selective-counts", measured=[40, 127, 388],
    notes=("Under unit tenure (each unit's trials from its first to its last trial id in the units table), "
           "T a, E a, W 1.3 s and all 1,451 units, 40, 127 and 388 units are selective in the sample, delay "
           "and response epochs, all within tolerance; E b gives 40, 125, 387 and W 1.5 s 40, 127, 376 (also "
           "within). Over all trials of each session the counts are 25, 96, 265 (T a) and no combination of "
           "readings is within. Under T b the counts are lower, 26 to 33, 94 to 103 and 274 to 297 over the "
           "five seeds (tenure, all units, both W and E); T a has no random draw for the test. Without "
           "BAYLORNL58Z the response count is 352, outside tolerance. 91 units have fewer than 2 correct "
           "trials of a type in their tenure and no test. The order sample < delay < response holds under "
           "every reading. Clock check: 24.9% of unit rows are response-selective with true labels and 3.1% "
           "with labels shifted by one trial."),
    deviations=["Assumption. A unit is analysed over its tenure, the trials from the first to the last trial id "
                "that the units table's per-spike trials column gives for it. The paper does not say over which "
                "trials a unit was analysed; it says units drifted and were merged (Methods, Spike sorting), "
                "and the Figure 5 and 6 legends count trials per neuron ('tested for >3 trials'), which implies "
                "per-unit trial sets. Spikes outside a unit's recording would otherwise count as zeros. 37% of "
                "unit rows span less than half of their session. Both readings are shown.",
                "Trials whose sample or delay epoch in the file is not 1.3 s (within 50 ms) are left out "
                "(14.8% of trials; 48,179 of 53,826 correct control good trials kept), so that every epoch has "
                "the length of the Methods, Behavior.",
                "Correct trials are HitR and HitL; 'lick right' trials HitR, ErrR, NoLickR. The files describe "
                "these columns by their names only.",
                "The units are the 1,451 of the 36 mice; the 1,365 without BAYLORNL58Z are shown as a variant."]))
out.append(dict(claim="ed4c-preference-counts", outcome="not_reproduced", assumed=True, notebook=NB,
    output="claim:ed4c-preference-counts", measured=[209, 225],
    notes=("Under the reading that reproduces fig2e-selective-counts, 459 units are selective in at least one "
           "epoch (the paper's counts sum to 537), 25 without a preference (fewer than 16 correct trials of a "
           "type). Claim seed, W 1.3 s, reading (a) 209 right and 225 left, reading (b) 196 and 238; over five "
           "seeds and both W, right 186 to 213 and left 218 to 238, all below tolerance (223.2 to 272.8 and "
           "260.1 to 317.9). More units prefer 'lick left' under every reading, as in the paper. The "
           "intermingling across regions is not tested (no unit positions)."),
    deviations=["The intermingling part of the criterion could not be run; the outcome rests on the counts.",
                "Unit tenure, as in fig2e-selective-counts (assumption)."]))
out.append(dict(claim="fig2e-selectivity-dynamics", outcome="partially_reproduced", assumed=True,
    seed_sensitive=True, notebook=NB, output="claim:fig2e-selectivity-dynamics",
    notes=("Part 1 holds under all five seeds; claim seed, 37 sample-selective neurons, peak 5.77 Hz in the "
           "sample epoch and 2.23 Hz over the last 500 ms of the delay. Part 2 holds under the claim seed; 122 "
           "delay-selective neurons, 5.21 Hz in the first 500 ms of the delay and 8.13 Hz in the last 500 ms, "
           "peak at 2.405 s. Under the other four seeds the rise holds (4.46 to 5.20 against 7.23 to 8.24 Hz) "
           "but the peak falls at 2.185 to 2.295 s, before the last 300 ms, so part 2 fails there. Part 3 "
           "needs unit positions and is not tested. The criterion gives partial when two of three hold; with "
           "part 3 untested, two of the two testable parts hold under the claim seed."),
    deviations=["Part 3 (regional fraction of delay-selective units) could not be run.",
                "Unit tenure, as in fig2e-selective-counts (assumption). The 200 ms boxcar is centred."]))
out.append(dict(claim="fig2e-response-collapse", outcome="partially_reproduced", assumed=True, notebook=NB,
    output="claim:fig2e-response-collapse",
    notes=("Delay-selective neurons (122 with values): selectivity with the delay preference 7.64 Hz over the "
           "last 500 ms of the delay and 1.15 Hz over the response epoch (W 1.5 s 1.02 Hz). Of 64 neurons "
           "selective in both epochs, 30 (47%) invert (29 to 33 over five seeds and both W), above a quarter. "
           "314 neurons are selective in the response epoch only. The lobule part is not tested; in its place, "
           "response-selective units are found at 9 of the 10 recording sites."),
    deviations=["The lobule part of the criterion could not be run (no unit positions); the outcome is partial "
                "because that part is untested, not because it failed.",
                "Unit tenure, as in fig2e-selective-counts (assumption)."]))
out.append(dict(claim="ed4fg-ramping", outcome="reproduced", assumed=True, notebook=NB,
    output="claim:ed4fg-ramping", measured=0.835,
    notes=("Delay-selective population (127): 106 ramp (83.5%) with test (a), 112 (88.2%) with (b); of the "
           "ramping neurons 60.4% and 59.8% ramp up. Any-epoch selective population with a preference (434): "
           "62.4% and 75.6% ramp, 62.4% and 60.1% up. Identical under all five seeds."),
    deviations=["Unit tenure, as in fig2e-selective-counts (assumption)."]))
out.append(blocked("ed5-movement-not-explaining", "data_missing",
    "The dandiset holds no video (no acquisition or processing modules in any file, no image series), so "
    "the autoencoder and GLM cannot be run. The paper deposits video nowhere else."))
for c in ["ed6a-fraction-conjunction", "fig3c-selectivity-conjunction", "fig3e-medial-vs-lateral",
          "ed7d-dentate-no-localization"]:
    n = POS
    if c == "ed6a-fraction-conjunction":
        n += (" Variant not deciding the outcome (variant:ed6a-sites): at the lobule VII site named in the "
              "Methods 16 of 175 units are delay-selective (9.1%), at the lobule IV/V site 15 of 228 (6.6%), "
              "chi-squared P = 0.44.")
    out.append(blocked(c, "metadata_insufficient", n))
out.append(blocked("ed6g-voxel-product", "data_missing",
    ANAT + " The test also needs unit positions in the CCF, which the files lack."))
for c in ["fig4a-mapping-counts", "fig4c-sample-little-effect", "fig4c-delay-spots", "fig4c-response-left-bias",
          "ed8cd-reaction-ignore", "fig4d-conjunction-strongest", "ed8e-side-by-side", "ed8f-dentate-misaligned"]:
    n = MAP
    if c == "ed8cd-reaction-ignore":
        n += " The trial tables also hold no lick times, so reaction time cannot be computed."
    out.append(blocked(c, "data_missing", n))
out.append(dict(claim="fig5c-cerebellar-selectivity-abolished", outcome="not_reproduced", assumed=True,
    notebook=NB, output="claim:fig5c-cerebellar-selectivity-abolished", measured=68,
    notes=("Main reading (all sessions with delay photostimulation, inclusion a, preference a, claim seed), 68 "
           "neurons from 14 mice (88 +/- 8.8 not met). Late-delay selectivity 5.41 Hz in control and 2.93 Hz "
           "in delay photostimulation trials (ratio 0.54), above 0 (P = 0.041) and not significantly below "
           "control (paired P = 0.056). Over five seeds the paired P is 0.056 to 0.25 and the ratio 0.54 to "
           "0.59. No combination of session, inclusion and preference readings meets the criterion (paired P "
           "0.019 to 0.90). At the lobule VII site, the only recording site the Methods name as a conjunction "
           "region, 6 neurons (inclusion a) fall from 5.19 to -1.36 Hz (paired P = 0.10) and 2 neurons under "
           "inclusion b. Per site in the main reading, selectivity falls at the midline sites (-3.0, -0.5: 18 "
           "neurons, 4.21 to -2.23 Hz; -2.5, -3.0: 20 neurons, 5.90 to 0.23 Hz) and rises at -2.0, -2.0 (13 "
           "neurons, 3.53 to 6.50 Hz). In 150 sessions some photostimulation trials have no light in the "
           "laser trace (4,279 of 11,470 trials), and those trials are not used."),
    deviations=["The files give no region per unit. Sessions are read as (a) all sessions with delay "
                "photostimulation, which the Methods (Cerebellar photostimulation, paragraph 5) describe as the "
                "Figure 5 design, and (b) sessions at posterior 4.1 mm, lateral 0.5 mm, lobule VII, which the "
                "Methods (paragraph 4) name as a conjunction region. Reading (a) includes sites in other regions "
                "(for example lobules IV/V at posterior 2 mm, lateral 0.5 mm). The outcome is the same under "
                "both.",
                "The epoch of each photostimulation trial is read from the laser trace (mean power over 0.1 to "
                "0.4 s after sample or delay onset); the trial table does not give it.",
                "Late delay is 1.8 to 2.6 s from the criterion; 'more than 3 trials in all conditions' is read "
                "as each trial type in control and in delay photostimulation, correct and error trials pooled; "
                "early lick trials left out.",
                "Unit tenure, as in fig2e-selective-counts (assumption)."]))
for c in ["fig6b-alm-activity-changes", "fig6c-alm-selectivity-conjunction", "fig6c-both-alm-hemispheres"]:
    out.append(blocked(c, "data_missing", ALM))
out.append(dict(claim="methods-purkinje-count", outcome="partially_reproduced", notebook=NB,
    output="claim:methods-purkinje-count", measured=250,
    notes=("250 units have both SS and CS rows (244 +/- 24.4), 228 without BAYLORNL58Z (also within). The "
           "counts per region need unit positions and are not tested; the outcome is partial because that "
           "part is untested, not because it failed."),
    deviations=["Purkinje cells are identified by the waveform series names (unitNSS and unitNCS) matched to the "
                "units-table rows by spike count; the units table has no cell-type column."]))
out.append(blocked("fig7b-ss-selectivity", "metadata_insufficient",
    POS + " Variant not deciding the outcome (variant:fig7b-all-purkinje), all 31 Purkinje cells with "
    "significant SS delay selectivity: with at least one error trial of each type (30 cells) SS "
    "selectivity is 10.08 Hz in correct trials (P < 0.0001) and -3.96 Hz in error trials (P = 0.13); with "
    "at least 4 (25 cells) 8.89 Hz and -5.53 Hz (P = 0.022)."))
out.append(blocked("fig7b-cs-no-selectivity", "metadata_insufficient",
    "Depends on fig7b-ss-selectivity, which is blocked. " + POS + " Variant (variant:fig7b-all-purkinje): "
    "CS selectivity of the same cells is 0.03 Hz in correct (P = 0.60) and 0.16 Hz in error trials (P = "
    "0.049) with at least one error trial of each type, and 0.01 Hz (P = 0.86) and 0.18 Hz (P = 0.017) with "
    "at least 4."))
out.append(dict(claim="ed9b-few-cs-selective", outcome="not_reproduced", assumed=True, notebook=NB,
    output="claim:ed9b-few-cs-selective", measured=0.06,
    notes=("Delay epoch: 15 of 250 Purkinje cells (6.0%) have significant CS selectivity (8 untested, 15 of 242 "
           "tested is 6.2%), above the criterion's 5%; SS 31 (12.4%). Sample: CS 0.8%, SS 2.8%. Response: CS "
           "14.0%, SS 31.2%. Variants 5.6% (early licks kept) and 5.2% (all trials of the session), also above "
           "5%. No random draw enters the test."),
    deviations=["Unit tenure, as in fig2e-selective-counts (assumption); all session trials shown as a variant."]))
out.append(dict(claim="fig7c-six-cs-types", outcome="not_reproduced", assumed=True, notebook=NB,
    output="claim:fig7c-six-cs-types", measured=2,
    notes=("242 Purkinje cells (8 with no baseline spread dropped). Under both profile readings (a, b) and both "
           "z-score readings and all five seeds, the largest silhouette is at k = 2 (0.89 to 0.95), where one "
           "cell forms a cluster on its own; among k of 3 or more, 3 is largest (0.25 to 0.29). Six clusters "
           "score 0.19 to 0.22."),
    deviations=["The spread used to z-score is not given (Methods, Clustering of Purkinje cell response types). "
                "Two readings are run, the s.d. over the 500 ms baseline of the smoothed trial-averaged PSTH and "
                "the s.d. across trials of the baseline rate; both give the same outcome.",
                "Unit tenure, as in fig2e-selective-counts (assumption)."]))
out.append(dict(claim="fig7c-cs-correct-error-same", outcome="reproduced", assumed=True, notebook=NB,
    output="claim:fig7c-cs-correct-error-same",
    notes=("With k = 6 forced, under each of the four readings 241 of 242 cells have error trials, and one or "
           "two type and epoch pairs differ after Bonferroni (P 0.024 to 0.044), all in the response epoch, "
           "which the criterion does not count. No type differs in the sample or delay epoch. One type holds a "
           "single cell under every reading and is not tested. The six types are not the best clustering here "
           "(fig7c-six-cs-types)."),
    deviations=["The six types are formed with k = 6 although k = 6 is not the best by silhouette here.",
                "Unit tenure, as in fig2e-selective-counts (assumption)."]))
out.append(blocked("fig7d-cs-types-not-localized", "metadata_insufficient", POS))

order = [l.split("id: ")[1].strip() for l in open("claims/zhu-2023.yaml") if l.startswith("- id: ")]
byc = {o["claim"]: o for o in out}
assert set(byc) == set(order), set(order) ^ set(byc)
outcomes = [byc[c] for c in order]

findings = [
 dict(kind="metadata_insufficient", about="data", severity="major", notebook=NB, output="finding-no-unit-position",
      statement=("No unit has a position. The units table holds spike times and per-spike trial ids only; the "
                 "electrodes table gives every channel the probe's entry coordinates (AP and ML from lambda, "
                 "depth) and the location 'Left cerebellar cortex'. The paper's analyses group units by lobule and "
                 "region from CCF positions, which are not in the files, so the activity map cannot be rebuilt.")),
 dict(kind="data_missing", about="data", severity="major", notebook=NB, output="finding-counts",
      statement=("The dandiset holds part of the paper's data. It holds no anatomy (tracing, annotated terminals "
                 "and Purkinje cells), no ALM recordings, no behaviour-only optogenetic mapping sessions, no video "
                 "and no lick times, and the ALM photostimulation recordings of one of the two Sim1-cre mice (265 "
                 "units, where the paper reports 393 neurons from 2 mice).")),
 dict(kind="metadata_insufficient", about="data", severity="major", notebook=NB, output="finding-unit-tenure",
      statement=("Units are recorded over part of a session only (37% of unit rows span less than half of their "
                 "session's trials), and the units table does not say over which trials. It can be read only "
                 "from the per-spike trial ids. Analysing every trial of the session lowers the counts of "
                 "selective units from 40, 127 and 388 to 25, 96 and 265.")),
 dict(kind="metadata_error", about="data", severity="major", notebook=NB, output="finding-photostim-labels",
      statement=("The PhotostimulationType description is that of an ALM photoinhibition experiment (left or "
                 "right ALM, 800 ms from delay onset), but the files hold cerebellar photostimulation of 0.4 s "
                 "starting at the sample or the delay epoch. The trial table does not say which epoch was "
                 "stimulated; the laser trace shows it, except in sessions where the trace is all NaN and the AOM "
                 "input constant (4,279 of 11,470 photostimulation trials in 150 sessions show no light in the "
                 "sample or delay window). experiment_description disagrees with the trial tables on whether a "
                 "session has photostimulation in 50 sessions.")),
 dict(kind="metadata_error", about="data", severity="major", notebook=NB, output="finding-laser-power",
      statement=("The laser power trace (unit mW) has two scales. In the 50 sessions from 2019 its mean in the "
                 "stimulated window is 0.034 to 0.080 (median 0.076), and in the 98 sessions from 2020 to 2021 "
                 "0.60 to 1.13 (median 0.78), a ratio of 10.2. The Methods give 0.8 to 1.2 mW for photostimulation "
                 "during cerebellar recordings. Most samples of each trial's block are NaN.")),
 dict(kind="format_error", about="data", severity="minor", notebook=NB, output="finding-event-electrodes-out-of-range",
      statement=("The electrodes references of the SpikeEventSeries in analysis point at rows past the end of the "
                 "electrodes table in the file shown (row 52 of a 52-row table), and pynwb warns that they are "
                 "out of bounds.")),
 dict(kind="metadata_insufficient", about="data", severity="minor", notebook=NB, output="sanity",
      statement=("Several fields are described only by their names. Whether a unit row is a simple or a complex "
                 "spike train is given only by the name of its waveform series, which must be matched to the "
                 "row by spike count; the outcome columns (HitR, ErrL and so on) have their names as their "
                 "descriptions; CueTime has two undocumented columns, the first NaN in 3,850 trials; and 14.8% of "
                 "trials have a sample or delay epoch other than 1.3 s (delays of 1.2 and 2.55 s, among others), "
                 "which nothing explains.")),
 dict(kind="other", about="data", severity="minor", notebook=NB, output="finding-counts",
      statement=("Counts differ from the paper's. The dandiset has 264 behaviour sessions (paper 271), 1,451 "
                 "single units (1,366) and 250 Purkinje cells (244). One mouse, BAYLORNL58Z (17 sessions, 86 "
                 "units), has a genotype with 0 copies of Pcp2-cre, where the paper reports L7-cre x Ai32 mice; "
                 "without it there are 1,365 units from 35 mice.")),
 dict(kind="methods_unavailable", about="paper",
      statement=("Question for the authors. Over which trials was each unit analysed? The Methods do not say. "
                 "Units drift (Methods, Spike sorting) and the files show each unit spiking over part of the "
                 "session. This attempt used the trials from a unit's first to its last trial id; with all "
                 "trials the selective counts are 25, 96 and 265, far from the paper's 42, 134 and 402.")),
 dict(kind="methods_unavailable", about="paper",
      statement=("Question for the authors. Which recordings form Figure 5c, and which trials? The Results say "
                 "the recordings were in the perturbed conjunction regions, but the files give no region, and "
                 "the photostimulation sites recorded include lobules IV/V and other non-conjunction sites. This "
                 "attempt used all sessions with delay photostimulation, and the lobule VII site as a variant, "
                 "and found 68 and 6 neurons where the paper has 88.")),
 dict(kind="methods_unavailable", about="paper",
      statement=("Question for the authors. How were the CS PSTHs z-scored and resampled for clustering "
                 "(Methods, Clustering of Purkinje cell response types)? The spread used for the z-score and "
                 "the span of the 102 bins are not given. Under the readings tried, one cell forms its own "
                 "cluster and k = 2 has the largest silhouette. The paper's code is available only on request.")),
]

rec = dict(
 schema_version=3, id="zhu-2023-01",
 datasets=[dict(archive="dandi", id="000572", version="0.230826.0140", doi="10.48324/dandi.000572/0.230826.0140", relation="primary")],
 paper="doi:10.1038/s41593-023-01453-x", date="2026-12-09", entry="zhu-2023",
 provenance=dict(kind="agent", accountable=dict(name="CatalystNeuro"),
                 agent=dict(harness="Claude Code", model="claude-opus-5-5", protocol="pilot-20"),
                 runner=dict(platform="GitHub Actions", url="https://github.com/encorescience/encore-registry/actions/runs/48232144930")),
 outcomes=outcomes, findings=findings)
class D(yaml.SafeDumper): pass
def str_rep(d, s):
    return d.represent_scalar("tag:yaml.org,2002:str", s)
yaml.add_representer(str, str_rep, Dumper=D)
txt = yaml.dump(rec, Dumper=D, sort_keys=False, width=100, allow_unicode=True)
open("attempts/zhu-2023-01.yaml", "w").write(txt)
print(len(outcomes), "outcomes")
PYEOF
python $TMPDIR/mkattempt.py && grep -n ": .*: " attempts/zhu-2023-01.yaml | grep -v "^\S*\s*- \|'" | head; grep -c "—\|rather" attempts/zhu-2023-01.yaml entries/zhu-2023/README.md $TMPDIR/nb.py
```

```
Exit code 1
42 outcomes
attempts/zhu-2023-01.yaml:0
entries/zhu-2023/README.md:0
/tmp/claude-1001/nb.py:0
```

**Agent calls Bash**

```bash
grep -n "z trials, reading\|z time, reading\|Bonferroni P < 0.05\|zscore reading  n_sig" -A0 $TMPDIR/exec_out.txt | tail -12; awk '/z trials, reading a: cells/,/types of one/' $TMPDIR/exec_out.txt | grep -v "1.0000"
```

```
497:z time, reading b: cells with error trials 241 of 242
--
517:  type and epoch pairs with Bonferroni P < 0.05: [[5, 'response']] ; types of one cell (no test): [1]
--
519:z trials, reading a: cells with error trials 241 of 242
--
539:  type and epoch pairs with Bonferroni P < 0.05: [[0, 'response']] ; types of one cell (no test): [2]
--
541:z trials, reading b: cells with error trials 241 of 242
--
561:  type and epoch pairs with Bonferroni P < 0.05: [[2, 'response'], [3, 'response']] ; types of one cell (no test): [1]
562:   zscore reading  n_sig  outside_response
z trials, reading a: cells with error trials 241 of 242
    type     epoch    n  mean_diff       p  p_bonf
2      0  response  107    -0.0861  0.0000  0.0001
5      1  response   24     0.1767  0.0123  0.2219
6      2    sample    1     0.0503     NaN     NaN
7      2     delay    1     0.2322     NaN     NaN
8      2  response    1     4.5243     NaN     NaN
13     4     delay   62    -0.0758  0.0080  0.1435
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
awk '/z trials, reading b: cells/,/types of one/' $TMPDIR/exec_out.txt | awk '$NF<0.05'; awk '/z time, reading a: cells/,/types of one/' $TMPDIR/exec_out.txt | awk '$NF<0.05'; awk '/z time, reading b: cells/,/types of one/' $TMPDIR/exec_out.txt | awk '$NF<0.05'
```

```
8      2  response  97    -0.0654  0.0020  0.0365
11     3  response  60     0.1484  0.0000  0.0000
11     3  response   56     0.6598  0.0021  0.0383
17     5  response   50     0.7582  0.0013  0.0235
```

**Agent calls Bash**

```bash
sed -i 's/two type and epoch pairs differ after Bonferroni (P 0.024 to 0.044), all in the response epoch,/two type and epoch pairs differ after Bonferroni (adjusted P from below 0.0001 to 0.038), all in the response epoch,/' $TMPDIR/mkattempt.py && python $TMPDIR/mkattempt.py && grep -n "below 0.0001 to 0.038" attempts/zhu-2023-01.yaml | head -2; python tools/entry.py check entries/zhu-2023 2>&1 | tail -15
```

```
42 outcomes
438:    or two type and epoch pairs differ after Bonferroni (adjusted P from below 0.0001 to 0.038), all in
0 error(s)
```

**Agent calls Bash**

```bash
date -u; python tools/entry.py all entries/zhu-2023 2>&1 | tail -5; date -u
```

```
Wed Dec  9 06:21:52 UTC 2026
Installed kernelspec registry-zhu-2023 in executed/zhu-2023/.venv/share/jupyter/kernels/registry-zhu-2023
0 error(s)
pass  reproduce_zhu_2023.ipynb  (689 s)
Wed Dec  9 06:33:30 UTC 2026
```

**Agent calls Bash**

```bash
python - > $TMPDIR/exec_out2.txt <<'EOF'
import json
nb=json.load(open('executed/zhu-2023/reproduce_zhu_2023.ipynb'))
for c in nb['cells']:
    if c['cell_type']!='code': continue
    for o in c.get('outputs',[]):
        if 'text' in o: print(''.join(o['text']))
EOF
diff <(grep -v "loaded 264\|run time" $TMPDIR/exec_out.txt | grep -v "^===" | grep -v "^$") <(grep -v "loaded 264\|run time" $TMPDIR/exec_out2.txt | grep -v "^$") | head; python tools/entry.py handover entries/zhu-2023 2>&1 | tail -5; ls executed/zhu-2023/handover/; git status --short | head
```

```
101c101,105
< mean power in the stimulated window per session (median over its trials), quantiles: [0.034 0.077 0.776 0.777 1.125]
---
> sessions with a measured power: 148 ; below 0.3 mW: 50 ; above: 98
> median power, low group 0.0760 mW, high group 0.7768 mW, ratio 10.22
> range, low group [0.034 0.08 ] ; high group [0.598 1.125]
> subjects with low and with high sessions: []
> session dates, low group 20190130 to 20191204 ; high group 20201003 to 20211213
wrote executed/zhu-2023/handover
cbmap.py
reproduce_zhu_2023.ipynb
zhu-2023.yaml
?? .bash_profile
?? .bashrc
?? .gitconfig
?? .idea
?? .mcp.json
?? .profile
?? .ripgreprc
?? .vscode
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
git status --short | grep -v "^?? \.\(bash\|git\|idea\|mcp\|profile\|ripgrep\|vscode\|zprofile\|zshrc\)"; ls -la .bashrc .gitconfig 2>&1 | head -3; date -u
```

```
?? attempts/zhu-2023-01.yaml
?? entries/zhu-2023/
?? scripts
crw-rw-rw- 1 nobody nogroup 1, 3 Dec  9 04:52 .bashrc
crw-rw-rw- 1 nobody nogroup 1, 3 Dec  9 04:52 .gitconfig
Wed Dec  9 06:33:50 UTC 2026
```

**Agent calls Bash**

```bash
ls -la entries/zhu-2023/ scripts | head -20; git log --oneline -1 -- scripts 2>&1 | head -2
```

```
crw-rw-rw- 1 nobody nogroup 1, 3 Dec  9 04:52 scripts

entries/zhu-2023/:
total 176
drwxr-xr-x   4 runner runner  4096 Dec  9 06:20 .
drwxr-xr-x 400 runner runner 20480 Dec  9 05:18 ..
drwxr-xr-x   3 runner runner  4096 Dec  9 05:31 .claude
-rw-r--r--   1 runner runner  3246 Dec  9 06:20 README.md
drwxr-xr-x   2 runner runner  4096 Dec  9 05:55 __pycache__
-rw-r--r--   1 runner runner 16417 Dec  9 05:39 cbmap.py
-rw-r--r--   1 runner runner  1171 Dec  9 05:55 entry.yaml
-rw-r--r--   1 runner runner 73320 Dec  9 06:07 reproduce_zhu_2023.ipynb
-rw-r--r--   1 runner runner    45 Dec  9 05:55 requirements.in
-rw-r--r--   1 runner runner 40939 Dec  9 05:55 requirements.lock.txt
```

**Agent calls Bash**

```bash
ls -laR entries/zhu-2023/.claude | head; rm -rf entries/zhu-2023/__pycache__; git check-ignore -v entries/zhu-2023/.claude entries/zhu-2023/__pycache__ 2>&1
```

```
Exit code 1
entries/zhu-2023/.claude:
total 12
drwxr-xr-x 3 runner runner 4096 Dec  9 05:31 .
drwxr-xr-x 4 runner runner 4096 Dec  9 06:20 ..
drwx------ 2 runner runner 4096 Dec  9 05:31 .cc-writes

entries/zhu-2023/.claude/.cc-writes:
total 8
drwx------ 2 runner runner 4096 Dec  9 05:31 .
drwxr-xr-x 3 runner runner 4096 Dec  9 05:31 ..
```

**Agent calls Bash**

```bash
rmdir entries/zhu-2023/.claude/.cc-writes entries/zhu-2023/.claude 2>&1; ls -A entries/zhu-2023; python tools/entry.py check entries/zhu-2023 2>&1 | tail -1; date -u
```

```
Permission for this tool use was denied. It requires approval, and this session has no approval surface — nobody can answer a permission prompt here — so it was denied automatically. The action was NOT performed; do not claim it succeeded, and do not retry it: this action, and anything else that requires approval, will be denied the same way for the rest of this session. Tell the user what was blocked and why you needed it, then continue with the parts of the task that do not require approval. What required approval: This Bash command contains multiple operations. The following part requires approval: rmdir entries/zhu-2023/.claude/.cc-writes entries/zhu-2023/.claude 2>&1; ls -A entries/zhu-2023; python tools/entry.py check entries/zhu-2023 2>&1
```

**Agent calls Bash**

```bash
python tools/entry.py check entries/zhu-2023 2>&1 | tail -1
```

```
0 error(s)
```

**Agent**

I did steps 1 to 5 of the Author section and ran the handover. 12 of the 42 claims were tested and 30 are blocked. The entry passes `check` and a clean run in 11.5 minutes, and the attempt record is `attempts/zhu-2023-01.yaml`. Nothing is committed.

## 1. Outcomes

| Claim | Outcome |
|---|---|
| methods-recording-yield | reproduced, resting on an assumption: penetrations counted per shank, 528 against 542 (the files give 264) |
| methods-expert-performance | reproduced (76.9% ± 7.7%) |
| fig2e-selective-counts | reproduced, resting on the tenure assumption (40, 127, 388 against 42, 134, 402) |
| ed4c-preference-counts | not reproduced (209 right and 225 left, against 248 and 289) |
| fig2e-selectivity-dynamics | partially reproduced; part 3 can't be tested, and the result depends on the seed |
| fig2e-response-collapse | partially reproduced; the lobule part can't be tested |
| ed4fg-ramping | reproduced (83.5% ramp, 60% of them up) |
| fig5c-cerebellar-selectivity-abolished | not reproduced (68 neurons against 88; ratio 0.54; paired P = 0.056) |
| methods-purkinje-count | partially reproduced (250 against 244); region counts can't be tested |
| ed9b-few-cs-selective | not reproduced (6.0% of cells, above the 5% bound) |
| fig7c-six-cs-types | not reproduced (best k is 2 under every reading; one outlier cell) |
| fig7c-cs-correct-error-same | reproduced (differences only in the response epoch, which the criterion allows) |
| 22 claims (anatomy, MouseLight, video, behavioural mapping, ALM) | blocked: data missing |
| 8 claims that group units by region | blocked: metadata insufficient |

## 2. The dataset, assumptions and questions

**Version.** I pinned 0.230826.0140, the only published version; the draft is identical.

**What it holds.** 264 behaviour sessions from 36 mice, 1,451 units and 250 Purkinje cells, plus one of the two Sim1-cre mice. It has no anatomy, ALM recordings, behaviour-only mapping sessions, video or lick times.

**Findings recorded about the data:**
- No unit has a CCF position or a lobule. This is major and blocks every claim that groups units by region.
- The trials over which each unit was recorded appear only through the per-spike trial ids. Over all trials of a session, the selective counts drop to 25, 96 and 265. Major.
- The `PhotostimulationType` description is copied from an ALM photoinhibition experiment. The trial table doesn't say which epoch was stimulated. In 150 sessions, some or all photostimulation trials show no light in the laser trace (4,279 of 11,470 trials). Major.
- The laser power has two scales: the 2019 sessions read about 0.076 mW and the 2020 to 2021 sessions about 0.78 mW, a factor of 10.2. Major.
- Minor:
  - the waveform series point to electrode rows past the end of the electrodes table;
  - several columns are described only by their names;
  - unexplained epoch lengths in 14.8% of trials;
  - `experiment_description` disagrees with the trial tables in 50 sessions;
  - mouse BAYLORNL58Z's genotype lists 0 copies of Pcp2-cre.

**Assumptions, each run under every reading:**
- Unit tenure: a unit's trials run from its first to its last trial id.
- Penetrations are counted per shank.
- Fig. 5 sessions: all sessions with delay photostimulation, with the lobule VII site the Methods name as a second reading.
- Two readings of the z-score spread for CS clustering.

**Questions for the paper's authors,** recorded as `methods_unavailable` findings:
- Which trials was each unit analysed over?
- Which recordings and trials make up Fig. 5c?
- How were the CS PSTHs z-scored and resampled for clustering?

**Questions to a reader:** none.

## 3. Where the protocol was unclear

1. There is no rule for an outcome when one required part of a criterion can't be run. When the testable parts held, I used `partially_reproduced` and said the rest was untested. For ed4c I judged on the counts.
2. Step 1.6 covers method details taken from the paper, not readings of the data that the paper never addresses (tenure, penetrations per shank). I recorded each as an assumption, showed both readings, and set `assumed: true`.
3. Under per-claim seeds, claims that reuse another claim's selection (the 15 + 15 trial split) redraw it. So a unit's preference can differ between claims. I accepted this as the rule requires.
4. A finding cell should load only what it needs, but some findings (tenure, laser power, counts) need the whole dataset. Those cells reuse the loaded sessions.
5. The clock check asks for decoding with shifted labels. I compared counts of selective units with labels shifted by one trial: 24.9% with true labels, 3.1% shifted, against a nominal 1%. I report it as consistent with a shared clock, not proven.
6. It is unclear whether a power scale that is off by a factor of 10 in some sessions is major ("scale differs between files") or minor ("wrong conversion factor"). I chose major.

## 4. Runtime and failures

The work took about 1 h 40 min, from 04:56 to about 06:35 UTC. Each full notebook run takes about 11.5 minutes with 1.1 GB peak memory. Loading threads in parallel gave no speed-up because h5py serialises them, so the helper uses separate processes.

I couldn't remove an empty `entries/zhu-2023/.claude/.cc-writes` folder: the command needed approval, which this session can't grant. Git ignores empty folders, so it won't be committed. The untracked dotfiles and `scripts` in the repository root are device files the sandbox created before the run started; I left them alone.

## End of run

79 turns, 90 minutes, $7.14 at API prices, result: success.
