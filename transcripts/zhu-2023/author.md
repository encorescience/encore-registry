# zhu-2023 · author · run 48663633157

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; ls docs entries claims attempts paper tools; wc -l docs/*.md README.md
```

```
Thu Dec 10 22:43:09 UTC 2026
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
[... 1355 more lines not kept]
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
cat claims/zhu-2023.yaml; ls entries/zhu-2023 questions | grep zhu; cat papers/datasets/zhu-2023.yaml; ls papers/author-notes | grep zhu
```

```
<persisted-output>
Output too large (67.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e6a08e1e-0b5a-490c-8be8-7b847b4e00c0/tool-results/bsohwqnil.txt

Preview (first 2KB):
# Claims for Zhu, Hasanbegović, Liu, Gao & Li (2023), Nature Neuroscience, "Activity map of a
# cortico-cerebellar loop underlying motor planning", doi:10.1038/s41593-023-01453-x, on dandiset
# 000572.
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-09,
# protocol pilot-20 as stated in docs/protocol.md (Reader, steps 1 to 4).
#
# Text read. The version of record, as the open access JATS text from Europe PMC (PMC10620095):
# main text, Methods, the legends of Figures 1 to 8 and of Extended Data Figures 1 to 10. The
# Supplementary information is a Reporting Summary only; the Source Data files (Excel, at the
# article page) were not read. No PDF was available, so no figure was opened and no number below
# is read from a figure; values shown only in figures are named as such.
#
# Code read. None. The Code availability statement says "Custom codes are available from the
# corresponding authors upon request." Every method detail below is from the Methods or the
# figure legends, and details they leave open are named in the criteria.
#
[... 11 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/zhu-2023.yaml"
}
```

```
1	# Claims for Zhu, Hasanbegović, Liu, Gao & Li (2023), Nature Neuroscience, "Activity map of a
2	# cortico-cerebellar loop underlying motor planning", doi:10.1038/s41593-023-01453-x, on dandiset
3	# 000572.
4	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-09,
5	# protocol pilot-20 as stated in docs/protocol.md (Reader, steps 1 to 4).
6	#
7	# Text read. The version of record, as the open access JATS text from Europe PMC (PMC10620095):
8	# main text, Methods, the legends of Figures 1 to 8 and of Extended Data Figures 1 to 10. The
9	# Supplementary information is a Reporting Summary only; the Source Data files (Excel, at the
10	# article page) were not read. No PDF was available, so no figure was opened and no number below
11	# is read from a figure; values shown only in figures are named as such.
12	#
13	# Code read. None. The Code availability statement says "Custom codes are available from the
14	# corresponding authors upon request." Every method detail below is from the Methods or the
15	# figure legends, and details they leave open are named in the criteria.
16	#
17	# Data the paper used, as it reports them. 66 mice (older than P60, both sexes). Electrophysiology:
18	# 41 L7-cre x Ai32 mice (ChR2 in Purkinje cells), 64-channel Cambridge NeuroTech H2 probes (2
19	# shanks, 25 um spacing), Intan at 20 kHz; cerebellar recordings in the left hemisphere, 1,366
20	# single units from 36 mice, 271 sessions, 542 penetrations, unit positions in Allen CCFv3 from
[... 815 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/zhu-2023.yaml",
 "offset": 835
}
```

```
835	  - about: four spot groups, DN-defined
836	    test: Kruskal-Wallis one-way ANOVA
837	    statistic: H(3) = 10.81
838	    p: 0.0128
839	    n: 3 conjunction, 4 input-dominant, 5 no-connectivity and 4 outside spots
840	  - about: input-dominant against no-connectivity
841	    test: post hoc Mann-Whitney U test
842	    p: 0.032
843	  - about: input-dominant against outside
844	    test: post hoc Mann-Whitney U test
845	    p: 0.029
846	  depends_on:
847	  - fig4d-conjunction-strongest
848	  criterion: As fig4d-conjunction-strongest, with spots grouped by DN-defined connectivity as in
849	    Extended Data Fig. 8f (shown only in the figure). Reproduced when the Kruskal-Wallis P < 0.05,
850	    the group with the most negative mean change is the DN input-dominant group (not the DN
851	    conjunction group), and the two post hoc tests have P < 0.05.
852	- id: fig5c-cerebellar-selectivity-abolished
853	  statement: A transient perturbation of Purkinje cells in conjunction regions early in the delay
854	    persistently abolishes delay selectivity of the recorded cerebellar neurons (88 neurons).
[... 239 more lines not kept]
```

**Agent**

Claims file read: about 40 claims. Next I'll read the example entry format and survey the dandiset.

**Agent calls Bash**

```bash
ls -la entries/fouke-2025 entries/zhu-2023; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in; head -c 6000 attempts/fouke-2025-01.yaml; cat docs/archives/dandi.md
```

```
ls: cannot access 'entries/zhu-2023': No such file or directory
entries/fouke-2025:
total 140
drwxr-xr-x   2 runner runner  4096 Dec 10 22:34 .
drwxr-xr-x 399 runner runner 20480 Dec 10 22:43 ..
-rw-r--r--   1 runner runner  2144 Dec 10 22:34 README.md
-rw-r--r--   1 runner runner   907 Dec 10 22:34 entry.yaml
-rw-r--r--   1 runner runner 16218 Dec 10 22:34 omr.py
-rw-r--r--   1 runner runner 79403 Dec 10 22:34 reproduce_fouke_2025.ipynb
-rw-r--r--   1 runner runner    61 Dec 10 22:34 requirements.in
-rw-r--r--   1 runner runner  5989 Dec 10 22:34 requirements.lock.txt
schema_version: 1
name: fouke-2025
type: reproduction
title: Optomotor swimming of zebrafish and Danionella cerebrum (Fouke et al. 2025)
description: Tests the freely swimming findings of Fouke, He, Loring and Naumann (2025) on dandiset
  001453, which holds the tracking data of 25 zebrafish and 12 Danionella cerebrum larvae during the
  optomotor protocol. It compares swimming speed, turning and angular acceleration between species
  and stimuli, the response to monocular stimuli, and how steady the swimming is. The imaging and
  head-fixed tail tracking of the paper's Figures 2 to 4 are not in the dandiset.
[... 146 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; curl -s https://api.dandiarchive.org/api/dandisets/000572/ | python -m json.tool | head -40; curl -s "https://api.dandiarchive.org/api/dandisets/000572/versions/" | python -m json.tool | head -60
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; curl -s "https://api.dandiarchive.org/api/dandisets/000572/versions/0.230826.0140/" > meta.json; python -c "
import json;m=json.load(open('meta.json'));print(m.get('description'));print(m.get('relatedResource'));print(m.get('assetsSummary'))"
python - <<'E'
import json,urllib.request
url="https://api.dandiarchive.org/api/dandisets/000572/versions/0.230826.0140/assets/?page_size=1000"
d=json.load(urllib.request.urlopen(url))
json.dump(d['results'],open('assets.json','w'))
print(d['count'])
import collections
subs=collections.Counter(a['path'].split('/')[0] for a in d['results'])
print(len(subs));print(subs)
for a in d['results'][:15]: print(a['path'],a['size']//1e6)
sz=[a['size'] for a in d['results']];print(min(sz)/1e6,max(sz)/1e9)
E
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; python -c "import h5py,remfile,pynwb,numpy,scipy,pandas;print('ok')" 2>&1; which uv python; python --version; ls ~/.cache 2>/dev/null; sed -n 1,80p tools/entry.py | head -80
```

```
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import h5py,remfile,pynwb,numpy,scipy,pandas;print('ok')
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ModuleNotFoundError: No module named 'h5py'
/opt/hostedtoolcache/Python/3.13.18/x64/bin/uv
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python
Python 3.13.18
"""Lock, check and run one entry. This is the whole local workflow for a deposit.

    python tools/entry.py lock  entries/<name>   # pin the environment
    python tools/entry.py check entries/<name>   # validate metadata and conventions
    python tools/entry.py check entries/*/       # the same for every entry, in one process
    python tools/entry.py run   entries/<name>   # execute every notebook from a clean environment
    python tools/entry.py all   entries/<name>   # check, then run
    python tools/entry.py handover entries/<name> # the verifier's package, from the executed copies

`lock` compiles the entry's requirements.in (direct dependencies only) into
requirements.lock.txt with every version pinned.

[... 70 more lines not kept]
```

**Agent**

Set up a dev venv and open one file.

**Agent calls Bash**

```bash
cd $TMPDIR && uv venv -q dev -p 3.13 && uv pip install -q -p dev/bin/python h5py remfile pynwb numpy scipy pandas matplotlib scikit-learn statsmodels 2>&1 | tail -2; dev/bin/python -c "import pynwb;print(pynwb.__version__)"
```

```
4.2.0
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && cat > peek.py <<'E'
import json,sys,time,h5py,remfile
assets=json.load(open('assets.json'))
a=[x for x in assets if x['path']==sys.argv[1]][0] if len(sys.argv)>1 else assets[0]
url=f"https://api.dandiarchive.org/api/assets/{a['asset_id']}/download/"
import urllib.request
t=time.time()
f=h5py.File(remfile.File(url),'r')
def show(name,obj):
    if isinstance(obj,h5py.Dataset): print(name,obj.shape,obj.dtype, dict((k,v) for k,v in obj.attrs.items() if k in('unit','description','conversion','rate')))
    else:
        at={k:v for k,v in obj.attrs.items() if k in ('neurodata_type','description','colnames')}
        print(name+'/',at)
f.visititems(show)
print('time',time.time()-t)
E
dev/bin/python peek.py 2>&1 | grep -v "^acquisition/.*waveform" | head -150
```

```
acquisition/ {}
analysis/ {}
analysis/unit10SS/ {'description': 'single unit10SS with cell type information and approximate depth', 'neurodata_type': 'SpikeEventSeries'}
analysis/unit10SS/control (1,) uint64 {}
analysis/unit10SS/control_description (1,) object {}
analysis/unit10SS/data (33019,) float64 {'conversion': np.float64(1.0), 'unit': 'volts'}
analysis/unit10SS/electrodes (33019,) int64 {'description': 'Electrodes involved with these spike events'}
analysis/unit10SS/timestamps (33019,) float64 {'unit': 'second'}
analysis/unit11SS/ {'description': 'single unit11SS with cell type information and approximate depth', 'neurodata_type': 'SpikeEventSeries'}
analysis/unit11SS/control (1,) uint64 {}
analysis/unit11SS/control_description (1,) object {}
analysis/unit11SS/data (1205,) float64 {'conversion': np.float64(1.0), 'unit': 'volts'}
analysis/unit11SS/electrodes (1205,) int64 {'description': 'Electrodes involved with these spike events'}
analysis/unit11SS/timestamps (1205,) float64 {'unit': 'second'}
analysis/unit12CS/ {'description': 'single unit12CS with cell type information and approximate depth', 'neurodata_type': 'SpikeEventSeries'}
analysis/unit12CS/control (1,) uint64 {}
analysis/unit12CS/control_description (1,) object {}
analysis/unit12CS/data (4897,) float64 {'conversion': np.float64(1.0), 'unit': 'volts'}
analysis/unit12CS/electrodes (4897,) int64 {'description': 'Electrodes involved with these spike events'}
analysis/unit12CS/timestamps (4897,) float64 {'unit': 'second'}
[... 131 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && cat > peek2.py <<'E'
import json,sys,h5py,remfile
assets=json.load(open('assets.json'))
a=[x for x in assets if x['path']==sys.argv[1]][0] if len(sys.argv)>1 else assets[0]
f=h5py.File(remfile.File(f"https://api.dandiarchive.org/api/assets/{a['asset_id']}/download/"),'r')
print(list(f['acquisition'].keys())[:10], len(f['acquisition']))
for k in list(f['acquisition'].keys())[:2]:
    g=f['acquisition'][k]; print(k,dict(g.attrs)); 
    for kk in g: print(' ',kk,g[kk].shape,dict(g[kk].attrs))
g=f['analysis/unit12CS']; print(dict(g.attrs)); print(g['control'][:], g['control_description'][:]); print(dict(g['data'].attrs))
print(g['electrodes'][:20], g['data'][:10], g['timestamps'][:10])
for k in ['general/experiment_description','general/session_id','general/protocol','general/stimulus','general/surgery','general/data_collection','general/source_script','general/subject/genotype','general/subject/description','general/subject/age','general/subject/sex','general/optogenetics/photostim/description','general/optogenetics/photostim/location','general/related_publications','general/keywords','identifier','session_description','session_start_time']:
    try: print(k,'=',f[k][()])
    except Exception as e: print(k,'ERR',e)
el=f['general/extracellular_ephys/electrodes']
for c in ['x','y','z','imp','location','filtering','group_name']: print(c, el[c][:5])
print(dict(f.attrs))
tr=f['intervals/trials']
import numpy as np
for c in tr.attrs['colnames']:
    if c!='timeseries': print(c, tr[c][:8].tolist())
print(tr['timeseries'][:12])
print(np.unique(tr['PhotostimulationType'][:],return_counts=True))
E
dev/bin/python peek2.py 2>&1 | head -120
```

```
[] 0
{'comments': 'cellType: DefinedPC', 'description': 'single unit12CS with cell type information and approximate depth', 'namespace': 'core', 'neurodata_type': 'SpikeEventSeries', 'object_id': 'eb2bfe3d-1669-4eaa-97f3-ecbfa1639f26'}
[12] [b'Units Table ID']
{'conversion': np.float64(1.0), 'offset': np.float64(0.0), 'resolution': np.float64(-1.0), 'unit': 'volts'}
[48 48 48 48 48 48 48 48 48 48 48 48 48 48 48 48 48 48 48 48] [-0.00037834 -0.00034091 -0.00043192 -0.00036918 -0.00037258 -0.00048498
 -0.00052774 -0.00034381 -0.00037266 -0.00030981] [2025.77311991 2026.49623669 2027.60213147 2029.48153375 2029.85280059
 2030.99365566 2031.11504553 2032.03989122 2033.03032635 2033.06618975]
general/experiment_description = b'experimentType: behavior, extracellular, photostim\nreferenceAtlas: Allen Reference Atlas\ntask_keyword: detection, discrimination, lick Left lick Right, delay, somatosensory, motor, response, reward'
general/session_id = b'20190225'
general/protocol = b'IACUC'
general/stimulus = b'photostim'
general/surgery = b"Mice were prepared for photoinhibition and electrophysiology with a clear-skull cap and a headpost. The scalp and periosteum over the dorsal surface of the skull were removed. A layer of cyanoacrylate adhesive (Krazy glue, Elmer's Products Inc.) was directly applied to the intact skull. A custom made headpost was placed on the skull with its posterior edge aligned with the suture lambda and cemented in place with clear dental acrylic (Lang Dental Jet Repair Acrylic; 1223-clear). A thin layer of clear dental acrylic was applied over the cyanoacrylate adhesive covering the entire exposed skull, followed by a thin layer of clear nail polish (Electron Microscopy Sciences, 72180)."
general/data_collection = b'extracellularDataType: sorted spike times, spike waveform snipets, spike band voltage traces\ncellType: Identified PC, others\nidentificationMethod: SS and CS spike waveforms and cross-correlogram, spike waveforms\namplifierRolloff: \nspike
[... 49 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && cat > peek3.py <<'E'
import json,sys,h5py,remfile,numpy as np
assets=json.load(open('assets.json'))
a=[x for x in assets if x['path']==sys.argv[1]][0] if len(sys.argv)>1 else assets[0]
f=h5py.File(remfile.File(f"https://api.dandiarchive.org/api/assets/{a['asset_id']}/download/"),'r')
print(list(f.keys()))
for k in f.keys(): print(k, list(f[k].keys())[:20] if isinstance(f[k],h5py.Group) else f[k][()])
tr=f['intervals/trials']
ts=tr['timeseries'][:40]
print(set(f[r[2]].name for r in ts))
for g in ['stimulus','stimulus/presentation','stimulus/templates']:
  if g in f:
    for k in f[g]: 
      o=f[g][k]; print(g,k,dict(o.attrs))
      if isinstance(o,h5py.Group):
        for kk in o: print('  ',kk,o[kk].shape,dict(o[kk].attrs))
for k in f['analysis']: 
    print(k, f['analysis'][k].attrs.get('comments'))
print('ids of electrodes', f['general/extracellular_ephys/electrodes/id'][:])
print(np.unique(f['general/extracellular_ephys/electrodes/z'][:]))
E
dev/bin/python peek3.py 2>&1 | head -80
```

```
['acquisition', 'analysis', 'file_create_date', 'general', 'identifier', 'intervals', 'processing', 'scratch', 'session_description', 'session_start_time', 'specifications', 'stimulus', 'timestamps_reference_time', 'units']
acquisition []
analysis ['unit10SS', 'unit11SS', 'unit12CS', 'unit12SS', 'unit1SS', 'unit2SS', 'unit3SS', 'unit4SS', 'unit5SS', 'unit6SS', 'unit7SS', 'unit8SS', 'unit9SS']
file_create_date [b'2023-08-03T16:05:20.052201-05:00']
general ['data_collection', 'devices', 'experiment_description', 'experimenter', 'extracellular_ephys', 'institution', 'intracellular_ephys', 'keywords', 'lab', 'optogenetics', 'optophysiology', 'protocol', 'related_publications', 'session_id', 'source_script', 'stimulus', 'subject', 'surgery']
identifier b'BAYLORNL23_20190225'
intervals ['trials']
processing []
scratch []
session_description b'Animal `BAYLORNL23` on Session `20190225`'
session_start_time b'2019-02-25T10:28:22.000000-06:00'
specifications ['core', 'hdmf-common', 'hdmf-experimental']
stimulus ['presentation', 'templates']
timestamps_reference_time b'2019-02-25T10:28:22.000000-06:00'
units ['id', 'spike_times', 'spike_times_index', 'trials', 'trials_index']
{'/analysis/unit12CS', '/analysis/unit11SS', '/analysis/unit1SS', '/analysis/unit12SS'}
stimulus presentation {}
Traceback (most recent call last):
  File "/tmp/claude-1001/peek3.py", line 15, in <module>
    for kk in o: print('  ',kk,o[kk].shape,dict(o[kk].attrs))
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && cat > peek4.py <<'E'
import json,sys,h5py,remfile,numpy as np
assets=json.load(open('assets.json'))
a=[x for x in assets if x['path']==sys.argv[1]][0] if len(sys.argv)>1 else assets[0]
f=h5py.File(remfile.File(f"https://api.dandiarchive.org/api/assets/{a['asset_id']}/download/"),'r')
u=f['units']; print(dict(u.attrs))
for k in u: print(k,u[k].shape,dict(u[k].attrs))
print(u['id'][:], u['spike_times_index'][:], u['trials_index'][:])
print(u['trials'][:20])
def walk(g,ind=''):
  for k in g:
    o=g[k]
    if isinstance(o,h5py.Group): print(ind+k+'/',{kk:v for kk,v in o.attrs.items() if kk not in('object_id','namespace')}); walk(o,ind+'  ')
    else: print(ind+k,o.shape,o.dtype,{kk:v for kk,v in o.attrs.items() if kk in ('unit','conversion','rate','description')}, o[:5] if o.ndim==1 and o.size>0 and o.dtype!=object else (o[()] if o.ndim==0 else ''))
walk(f['stimulus'])
walk(f['general/devices']); walk(f['general/extracellular_ephys'])
print(f['general/experimenter'][:], f['general/lab'][()], f['general/institution'][()])
E
dev/bin/python peek4.py 2>&1 | head -120
```

```
{'colnames': array(['spike_times', 'trials'], dtype=object), 'description': 'Analysed Spike Events', 'namespace': 'core', 'neurodata_type': 'Units', 'object_id': '7065713d-4d8a-484e-ade1-74379d479a5a'}
id (13,) {'namespace': 'hdmf-common', 'neurodata_type': 'ElementIdentifiers', 'object_id': '97e62c13-3ad4-411c-ba6d-c19cd3806292'}
spike_times (521347,) {'description': 'timestamps of spikes', 'namespace': 'hdmf-common', 'neurodata_type': 'VectorData', 'object_id': 'cf49ecbb-4590-4a33-93c7-9b75ae42b3a6'}
spike_times_index (13,) {'description': 'index into timestamps of spikes', 'namespace': 'hdmf-common', 'neurodata_type': 'VectorIndex', 'object_id': '33cebe4f-0000-441e-a053-5bd465291272', 'target': <HDF5 object reference>}
trials (521347,) {'description': 'A large group of trial IDs for each unit', 'namespace': 'hdmf-common', 'neurodata_type': 'VectorData', 'object_id': 'b603b59b-e265-410f-9beb-a075f23c88b7'}
trials_index (13,) {'description': 'Index into Trials vector data', 'namespace': 'hdmf-common', 'neurodata_type': 'VectorIndex', 'object_id': 'c334ddb7-84af-41af-ba09-ed5bb8a8d3d9', 'target': <HDF5 object reference>}
[ 1  2  3  4  5  6  7  8  9 10 11 12 13] [ 36355  64218  67790  74289  76064  84176  89423 112950 136825 169844
 171049 175946 521347] [ 36355  64218  67790  74289  76064  84176  89423 112950 136825 169844
 171049 175946 521347]
[3. 3. 3. 3. 3. 3. 3. 3. 3. 3. 3. 3. 3. 3. 3. 3. 3. 3. 3. 3.]
presentation/ {}
  aom_input_trace/ {'comments': 'no comments', 'description': 'voltage input to AOM', 'neurodata_type': 'TimeSeries'}
    data (25800000,) float64 {'conversion': np.float64(1.0), 'unit': 'Volts'} [0.01525879 0.01434326 0.01373291 0.01373291 0.01373291]
    timestamps (25800000,) float64 {'unit': 'second'} [2006.751   2006.75105 2006.7511  2006.75115 2006.7512 ]
  laser_power/ {'comments': 'no comments', 'description': 'laser power delivered to tissue (mW)', 'neurodata_type': 'OptogeneticSeries'}
    data (25800000,) float64 {'conversion': np.float
[... 24 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && cat > survey.py <<'E'
import json,sys,h5py,remfile,numpy as np,time
from concurrent.futures import ThreadPoolExecutor
assets=json.load(open('assets.json'))
def s(x):
    x=x[()] if hasattr(x,'shape') else x
    if isinstance(x,np.ndarray): x=[s(v) for v in x.tolist()]
    if isinstance(x,bytes): x=x.decode()
    return x
def one(a):
    for attempt in range(3):
        try:
            f=h5py.File(remfile.File(f"https://api.dandiarchive.org/api/assets/{a['asset_id']}/download/"),'r')
            r=dict(path=a['path'],size=a['size'],asset_id=a['asset_id'])
            r['subject']=s(f['general/subject/subject_id']); r['genotype']=s(f['general/subject/genotype']); r['sex']=s(f['general/subject/sex']); r['age']=s(f['general/subject/age'])
            r['session_id']=s(f['general/session_id']); r['start']=s(f['session_start_time'])
            r['groups']={k:{kk:s(v) for kk,v in f['general/extracellular_ephys'][k].attrs.items() if kk in('description','location')} for k in f['general/extracellular_ephys'] if k!='electrodes'}
            el=f['general/extracellular_ephys/electrodes']
            r['el_loc']=sorted(set(s(el['location']))); r['el_n']=len(el['id'])
            r['el_xyz']=sorted(set(zip(el['x'][:].tolist(),el['y'][:].tolist(),el['z'][:].tolist())))
            r['units']=[(k,s(f['analysis'][k].attrs.get('comments','')),int(f['analysis'][k]['control'][0]),f['analysis'][k]['data'].shape[0]) for k in f['analysis']]
            r['n_units']=len(f['units/id']); r['units_cols']=list(s(f['units'].attrs['colnames']))
            tr=f['intervals/trials']; r['trial_cols']=list(s(tr.attrs['colnames']))
            r['n_trials']=len(tr['id'])
            for c in ['HitR','HitL','ErrR','ErrL','NoLickR','NoLickL','LickEarly','StimTrials','GoodTrials']:
                r[c]=int(tr[c][:].sum())
            pt=tr['PhotostimulationType'][:]
            u,cn=np.unique(np.nan_to_num(pt,nan=-1),return_counts=True); r['ptype']=dict(zip(u.tolist(),cn.tolist()))
            r['ptype_desc']=s(tr['PhotostimulationType'].attrs['description'])
            r['stim_loc']=s(f['general/optogenetics/photostim/location']) if 'photostim' in f['general/optogenetics'] else None
            r['stim_desc']=s(f['general/optogenetics/photostim/description']) if 'photostim' in f['general/optogenetics'] else None
            r['ogen']=list(f['general/optogenetics'].keys())
            r['stim_pres']=list(f['stimulus/presentation'].keys())
            r['acq']=list(f['acquisition'].keys()); r['proc']=list(f['processing'].keys())
            r['exp_desc']=s(f['general/experiment_description']); r['data_coll']=s(f['general/data_collection'])
            return r
        except Exception as e:
            err=repr(e); time.sleep(3)
    return dict(path=a['path'],error=err)
t=time.time()
sub=assets if len(sys.argv)<2 else assets[:int(sys.argv[1])]
with ThreadPoolExecutor(12) as ex: out=list(ex.map(one,sub))
json.dump(out,open('survey.json','w'),default=str)
print(time.time()-t, sum('error' in r for r in out))
E
dev/bin/python survey.py 12
```

```
28.664350748062134 0
Shell cwd was reset to
```

**Agent**

The dandiset holds spike times, trial tables and Purkinje labels, but so far no CCF unit positions. A survey of 12 files took 29 s, so I'm running it on all 289 (about 12 min).

**Agent calls Bash**

```bash
cd $TMPDIR && dev/bin/python survey.py && date -u
```

```
598.324481010437 0
Thu Dec 10 22:55:03 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && dev/bin/python - <<'E'
import json,collections
S=json.load(open('survey.json'))
C=collections.Counter
print(C(r['genotype'].split('\n')[1] for r in S))
print(C(tuple(r['el_loc']) for r in S))
print(C(r['stim_loc'] for r in S))
print(C(r['ptype_desc'][:200] for r in S).most_common(10))
print(C(tuple(r['units_cols']) for r in S), C(tuple(r['trial_cols']) for r in S))
print(C(len(r['groups']) for r in S))
print(C(c for r in S for (_,c,_,_) in r['units']))
print(C(k[-2:] for r in S for (k,_,_,_) in r['units']))
print('units',sum(r['n_units'] for r in S), 'series',sum(len(r['units']) for r in S))
print(C(tuple(r['stim_pres']) for r in S), C(tuple(r['acq']) for r in S))
print(C(r['data_coll'] for r in S))
print(C(r['exp_desc'] for r in S))
E
```

```
Counter({'animalGeneModification: Tg(Pcp2-cre)1Amc, Rosa-CAG-LSL-ChR2(H134R)-EYFP-WPRE': 264, 'animalGeneModification: Tg(Sim1-cre)KJ18Gsat, Rosa-CAG-LSL-ChR2(H134R)-EYFP-WPRE': 25})
Counter({('Left cerebellar cortex',): 289})
Counter({'left Cb': 264, 'right ALM': 25})
[('"0"--non-stimulation trials;\n"1"--photoinhibition of left ALM; One light spot (diameter 1 mm); Early Delay (start from the onset of delay epoch); 800ms (200ms ramp);\n"2"--photoinhibition of right ALM;', 289)]
Counter({('spike_times', 'trials'): 289}) Counter({('HitR', 'HitL', 'ErrR', 'ErrL', 'NoLickR', 'NoLickL', 'LickEarly', 'StimTrials', 'PoleInTime', 'PoleOutTime', 'CueTime', 'GoodTrials', 'PhotostimulationType', 'start_time', 'stop_time'): 289})
Counter({1: 289})
Counter({'cellType: PCSimpleSpikes': 1466, 'cellType: DefinedPC': 500})
Counter({'SS': 1716, 'CS': 250})
units 1966 series 1966
Counter({('aom_input_trace', 'laser_power'): 289}) Counter({(): 289})
Counter({'extracellularDataType: sorted spike times, spike waveform snipets, spike band voltage traces\ncellType: Identified PC, others\nidentificationMethod: SS and CS spike waveforms and cross-correlogram, spike waveforms\namplifierRolloff: \nspikeSorting: manual:matclust\nADunit: 14 bits': 289})
Counter({'experimentType: behavior, extracellular, photostim\nreferenceAtlas: Allen Reference Atlas\ntask_keyword: detection, discrimination, lick Left lick Right, delay, somatosensory, motor, response, reward': 183, 'experimentType: behavior, extracellular\nreferenceAtlas: Allen Reference Atlas\ntask_keyword: detection, discrimination, lick Left lick Right, delay, somatosensory, motor, response, reward': 81, 'experimentType: passive, extracellular, photostim\nreferenceAtlas: Allen Reference Atlas\ntask_keyword: detection, discrimination, lick Left lick Right, delay, somatosensory, motor, response, reward': 25})
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && dev/bin/python - <<'E'
import json,collections,re
S=json.load(open('survey.json'))
C=collections.Counter
for grp in ['Pcp2','Sim1']:
    R=[r for r in S if grp in r['genotype']]
    nums=[]; pcs=0; defs=C()
    for r in R:
        byn=collections.defaultdict(list)
        for k,c,ctrl,n in r['units']:
            m=re.match(r'unit(\d+)(SS|CS)',k); byn[int(m.group(1))].append((m.group(2),c,ctrl))
        nums.append(len(byn))
        for n,v in byn.items():
            kinds=tuple(sorted(x[0] for x in v)); defs[(kinds,tuple(sorted(set(x[1] for x in v))))]+=1
    print(grp,'files',len(R),'subjects',len(set(r['subject'] for r in R)),'sessions(sub,date)',len(set((r['subject'],r['session_id']) for r in R)),'cells',sum(nums))
    print(defs)
    pen=C(); 
    for r in R:
        d=list(r['groups'].values())[0]['description']; pen[re.search(r'penetrationN: *(\S+)',d).group(1)]+=1
    print('penetrationN',pen)
    print('coords',len(set(tuple(map(tuple,r['el_xyz'])) for r in R)))
    print(C(len(r['el_xyz']) for r in R))
r=S[0]; print(r['groups'])
for r in S[:3]: print(r['path'], r['el_xyz'][:3], r['units'][:3])
E
```

```
Pcp2 files 264 subjects 36 sessions(sub,date) 261 cells 1451
Counter({(('SS',), ('cellType: PCSimpleSpikes',)): 1201, (('CS', 'SS'), ('cellType: DefinedPC',)): 250})
penetrationN Counter({'1': 33, '3': 31, '4': 30, '2': 29, '5': 26, '6': 23, '7': 16, '8': 14, '9': 13, '10': 12, '11': 10, '12': 8, '13': 5, '15': 5, '14': 4, '16': 2, '17': 2, '18': 1})
coords 182
Counter({1: 264})
Sim1 files 25 subjects 1 sessions(sub,date) 4 cells 265
Counter({(('SS',), ('cellType: PCSimpleSpikes',)): 265})
penetrationN Counter({'1': 2, '2': 2, '3': 1, '4': 1, '5': 1, '6': 1, '7': 1, '9': 1, '11': 1, '10': 1, '8': 1, '15': 1, '17': 1, '13': 1, '12': 1, '14': 1, '16': 1, '22': 1, '21': 1, '23': 1, '18': 1, '20': 1, '19': 1})
coords 21
Counter({1: 25})
{'Cambridge NeuroTech 64ch H2 probe 2x32 shank1:ch1-32 shank2:ch33-64 (Cambridge NeuroTech)': {'description': 'recordingCoordinates: -3           -0.5           1200\nrecordingMarker: stereotaxic coordinate from lambda\nrecordingType: acute\npenetrationN: 1\ngroundCoordinates: [1 -1  1]\nreferenceCoordinates: []', 'location': 'Left cerebellar cortex'}}
sub-BAYLORNL23/sub-BAYLORNL23_ses-20190225_ecephys+ogen.nwb [[-3.0, -0.5, 1200.0]] [['unit10SS', 'cellType: PCSimpleSpikes', 10, 33019], ['unit11SS', 'cellType: PCSimpleSpikes', 11, 1205], ['unit12CS', 'cellType: DefinedPC', 12, 4897]]
sub-BAYLORNL23/sub-BAYLORNL23_ses-20190226_ecephys+ogen.nwb [[-3.0, -0.5, 1400.0]] [['unit10SS', 'cellType: PCSimpleSpikes', 10, 27433], ['unit11SS', 'cellType: PCSimpleSpikes', 11, 43296], ['unit12SS', 'cellType: PCSimpleSpikes', 12, 3222]]
sub-BAYLORNL23/sub-BAYLORNL23_ses-20190228_ecephys+ogen.nwb [[-3.0, -0.5, 1500.0]] [['unit1SS', 'cellType: PCSimpleSpikes', 1, 94522], ['unit2CS', 'cellType: DefinedPC', 2, 4222], ['unit2SS', 'cellType: DefinedPC', 3, 356792]]
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && dev/bin/python - <<'E'
import json,collections,re
S=json.load(open('survey.json'))
C=collections.Counter
print(S[0]['ptype_desc'])
for grp in ['Pcp2','Sim1']:
    R=[r for r in S if grp in r['genotype']]
    c=C(); 
    for r in R:
        for k,v in r['ptype'].items(): c[k]+=v
    print(grp,c, C(tuple(sorted(r['ptype'])) for r in R))
    print(C(r['stim_desc'] for r in R).most_common(5))
    print(C(r['exp_desc'].split('\n')[0] for r in R))
d=C((r['subject'],r['session_id']) for r in S); print([k for k,v in d.items() if v>1])
for r in S:
    if d[(r['subject'],r['session_id'])]>1: print(r['path'], r['n_trials'], r['groups'], r['n_units'])
tot=lambda k:sum(r[k] for r in S if 'Pcp2' in r['genotype'])
print({k:tot(k) for k in ['n_trials','HitR','HitL','ErrR','ErrL','NoLickR','NoLickL','LickEarly','StimTrials','GoodTrials']})
E
```

```
"0"--non-stimulation trials;
"1"--photoinhibition of left ALM; One light spot (diameter 1 mm); Early Delay (start from the onset of delay epoch); 800ms (200ms ramp);
"2"--photoinhibition of right ALM; One light spot (diameter 1 mm); Early Delay (start from the onset of delay epoch); 800ms (200ms ramp);
"3"--photoinhibition of both left and right ALM; Four light spots for each side; Early Delay (start from the onset of delay epoch); 800ms (200ms ramp);
"NaN and others"--discard (stimulation configuration for other purposes, should not analyze)
Pcp2 Counter({'0.0': 80163, '1.0': 11470, '-1.0': 268}) Counter({('0.0', '1.0'): 154, ('0.0',): 99, ('-1.0', '0.0', '1.0'): 5, ('-1.0', '0.0'): 4, ('1.0',): 2})
[('stimulationMethod: Galvo scanning\nphotostimCoordinates: -2.5        -2.5\nidentificationMethod: stereotaxic coordinate from lambda', 54), ('stimulationMethod: Galvo scanning\nphotostimCoordinates: -2        -0.5\nidentificationMethod: stereotaxic coordinate from lambda', 43), ('stimulationMethod: Galvo scanning\nphotostimCoordinates: -2.5          -3\nidentificationMethod: stereotaxic coordinate from lambda', 41), ('stimulationMethod: Galvo scanning\nphotostimCoordinates: -4.1        -0.5\nidentificationMethod: stereotaxic coordinate from lambda', 34), ('stimulationMethod: Galvo scanning\nphotostimCoordinates: -3        -3.5\nidentificationMethod: stereotaxic coordinate from lambda', 33)]
Counter({'experimentType: behavior, extracellular, photostim': 183, 'experimentType: behavior, extracellular': 81})
Sim1 Counter({'1.0': 2288, '0.0': 1037}) Counter({('0.0', '1.0'): 25})
[('stimulationMethod: Galvo scanning\nphotostimCoordinates: [2.5         1.5]\nidentificationMethod: stereotaxic coordinate from bregma', 25)]
Counter({'experimentType: passive, extracellular, photostim': 25})
[('BAYLORZJA08', '20211212'), ('BAYLORZJC04', '20211211'), ('BAYLORZJC04', '20211212'), ('BAYLORZJP01', '20230120'), ('BAYLORZJP01', '20230121'), ('BAYLORZJP01', '20230122'), ('BAYLORZJP01', 
[... 33 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper && wc -c *.txt; grep -n -i -E "^#|Methods|penetration|session|early lick|GoodTrials|Selectivity|Clustering|Ramping|Photostimulation during|Purkinje cell spike sorting|Spike sorting" 10.1038-s41593-023-01453-x.txt | head -120
```

```
<persisted-output>
Output too large (111.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e6a08e1e-0b5a-490c-8be8-7b847b4e00c0/tool-results/batuhvyn9.txt

Preview (first 2KB):
174084 10.1038-s41593-023-01453-x.txt
9:## Abstract
15:## Main
25:## Results
27:## Divergent and convergent connectivity of cerebellar cortex with the ALM
31:Divergent and convergent connectivity of the ALM with cerebellar cortex. a , ALM cortico-cerebellar loop (left) and possible schemes of connectivity (right). TH, thalamus; DCN, deep cerebellar nuclei; PN, pontine nuclei. Yellow arrows indicate descending cortico-cerebellar pathways. Blue arrows indicate ascending cerebello-cortical pathways. b , Cerebellar cortex from the Allen Reference Brain with lobule annotations. c , Left, anterograde AAV1 transneuronal tracing of ALM inputs to cerebellar cortex. Right, ALM injection site and labeling in the basal pontine nuclei. Fluorescence outside the pons is from labeled axons. Magnified image shows labeled pontine cells. This experiment was repeated on seven mice with similar results. Histology images from one mouse are displayed. Scale bars, 500 µm, 200 µm and 10 µm. d , Left, example image of labeled mossy fibers in the cerebellar cortex from one mouse. Right, magnified image of mossy fiber terminals. Dots indicate annotated mossy fiber terminals. Scale bars, 100 µm and 10 µm. MF, mossy fiber. e , Left, ALM inputs to the cerebellum. Dots show annotated mossy fiber terminals from all injection cases ( n = 7 mice). Color reflects the kernel density estimation of inputs ( Methods ). Mossy fiber annotations are aligned into the Allen Mouse CCF. Right, normalized mossy fiber density in each lobule. Both hemispheres are combined ( Methods ). Mean ± s.e.m. across mice. Circles indicate individual mice. SIM, simplex lobule; PRM, paramedian lobule; COPY, copula pyramidis; PFL, paraflocculus; FL, flocculus. f , Left, retrograde rabies tracing fr
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "^## " 10.1038-s41593-023-01453-x.txt
```

```
9:## Abstract
15:## Main
25:## Results
27:## Divergent and convergent connectivity of cerebellar cortex with the ALM
33:## Divergent and convergent connectivity of the ALM with cerebellar cortex.
43:## Anterograde tracing of ALM inputs to cerebellar cortex.
53:## Single pontine neurons send divergent projections to cerebellar cortex.
63:## Retrograde tracing of Purkinje cells targeting ALM.
73:## An activity map of the cerebellar cortex
81:## An activity map of cerebellar cortex during motor planning of directional licking.
87:## Neuronal selectivity and ramping activity in cerebellar cortex.
99:## Delay epoch selectivity cannot be explained by ongoing movements.
105:## Preparatory activity is enriched in regions with conjunction of ALM input–output connectivity
111:## Preparatory activity is enriched in regions with conjunction of ALM input–output connectivity.
123:## Distribution of preparatory activity coincides with reciprocal connectivity with ALM via FN.
135:## Distribution of preparatory activity does not coincide with reciprocal connectivity with ALM via DN.
143:## Conjunction regions are required for motor planning of directional licking
149:## Regions with conjunction of ALM input–output connectivity contribute to motor planning behavior.
157:## Involvement of cerebellar regions in delayed response task.
171:## Conjunction regions maintain preparatory activity
[... 61 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41593-023-01453-x.txt",
 "offset": 263,
 "limit": 34
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41593-023-01453-x.txt",
 "offset": 343,
 "limit": 68
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41593-023-01453-x.txt",
 "offset": 171,
 "limit": 44
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41593-023-01453-x.txt",
 "offset": 73,
 "limit": 30
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41593-023-01453-x.txt",
 "offset": 485,
 "limit": 8
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR && cat > peek5.py <<'E'
import json,sys,h5py,remfile,numpy as np,time
assets=json.load(open('assets.json'))
a=assets[0]
f=h5py.File(remfile.File(f"https://api.dandiarchive.org/api/assets/{a['asset_id']}/download/"),'r')
for p in ['units/spike_times','units/trials','stimulus/presentation/laser_power/data','stimulus/presentation/laser_power/timestamps','analysis/unit1SS/data']:
    d=f[p]; print(p,d.shape,d.chunks,d.compression)
tr=f['intervals/trials']
pt=tr['PhotostimulationType'][:]; st=tr['start_time'][:]; good=tr['GoodTrials'][:]
pin=tr['PoleInTime'][:]; pout=tr['PoleOutTime'][:]; cue=tr['CueTime'][:]
i=np.where(good)[0][:5]
print(pin[i],pout[i],cue[i], (tr['stop_time'][:]-st)[i])
print('stimtrials==pt1',np.mean(tr['StimTrials'][:]==(pt==1)))
print(np.nanmean(pout-pin), np.nanstd(pout-pin), np.nanmean(cue[:,1]-pout) if True else 0, np.isnan(cue[:,0]).mean())
t=time.time()
ts=f['stimulus/presentation/laser_power/timestamps']; lp=f['stimulus/presentation/laser_power/data']
k=np.where(pt==1)[0][:3]
for j in k:
    i0=np.searchsorted(ts[:2000],0) 
    # assume 20kHz continuous per trial? check
    print(j, st[j])
print('ts head', ts[:3], ts[99990:100010][:3])
print(time.time()-t)
E
dev/bin/python peek5.py
```

```
units/spike_times (521347,) None None
units/trials (521347,) None None
stimulus/presentation/laser_power/data (25800000,) None None
stimulus/presentation/laser_power/timestamps (25800000,) None None
analysis/unit1SS/data (36355,) None None
[nan nan nan nan nan] [nan nan nan nan nan] [[   nan 4.7096]
 [   nan 3.6269]
 [   nan 3.17  ]
 [   nan 3.17  ]
 [   nan 3.17  ]] [4.99995 4.99995 4.99995 4.99995 4.99995]
stimtrials==pt1 1.0
1.3095921985815606 0.09217135296789448 1.4722382978723405 0.45348837209302323
42 2489.906
43 2504.842
45 2529.403
ts head [2006.751   2006.75105 2006.7511 ] [2011.7505  2011.75055 2011.7506 ]
0.281278133392334
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && cat > peek6.py <<'E'
import json,sys,h5py,remfile,numpy as np
assets=json.load(open('assets.json')); S={r['path']:r for r in json.load(open('survey.json'))}
for a in [assets[0],assets[100],assets[200],[x for x in assets if 'ZJP01' in x['path']][3]]:
    f=h5py.File(remfile.File(f"https://api.dandiarchive.org/api/assets/{a['asset_id']}/download/"),'r')
    tr=f['intervals/trials']; g=tr['GoodTrials'][:]
    pin=tr['PoleInTime'][:]; pout=tr['PoleOutTime'][:]; cue=tr['CueTime'][:]; st=tr['start_time'][:]; sp=tr['stop_time'][:]
    print(a['path'], len(g), g.sum())
    print(' pin',np.nanpercentile(pin[g],[0,50,100]),'pout-pin',np.nanpercentile((pout-pin)[g],[0,50,100]),'cue1-pout',np.nanpercentile((cue[:,1]-pout)[g],[0,50,100]),'cue0 nan',np.isnan(cue[g,0]).mean(), 'cue0-pout', np.nanpercentile((cue[:,0]-pout)[g],[0,50,100]) if (~np.isnan(cue[g,0])).any() else '')
    print(' dur',np.unique(np.round(sp-st,3)), 'gaps', np.percentile(st[1:]-sp[:-1],[0,50,100]))
    st_sp=f['units/spike_times'][:]; trl=f['units/trials'][:]
    print(' spikes outside trials frac', np.mean(np.searchsorted(st,st_sp,side='right')-1 != np.searchsorted(sp,st_sp,side='left')), 'trial col range',trl.min(),trl.max(), len(st))
    ok=np.searchsorted(st,st_sp,side='right')-1
    print(' trials col == computed', np.mean(trl==ok+1))
    print(' outcomes good', {c:int(tr[c][:][g].sum()) for c in ['HitR','HitL','ErrR','ErrL','NoLickR','NoLickL','LickEarly']}, 'sum', sum(int(tr[c][:][g].sum()) for c in ['HitR','HitL','ErrR','ErrL','NoLickR','NoLickL']))
    print(' bad outcomes', {c:int(tr[c][:][~g].sum()) for c in ['HitR','HitL','ErrR','ErrL','NoLickR','NoLickL','LickEarly']})
E
dev/bin/python peek6.py
```

```
sub-BAYLORNL23/sub-BAYLORNL23_ses-20190225_ecephys+ogen.nwb 258 228
 pin [0.57 0.57 0.57] pout-pin [1.3    1.3    2.3611] cue1-pout [1.2645 1.3    3.643 ] cue0 nan 0.3991228070175439 cue0-pout [1.2645 1.3    3.643 ]
 dur [5.] gaps [ 3.45605  5.07805 17.27205]
 spikes outside trials frac 0.5872019979015896 trial col range 3.0 258.0 258
 trials col == computed 0.9124882276104015
 outcomes good {'HitR': 35, 'HitL': 47, 'ErrR': 14, 'ErrL': 38, 'NoLickR': 0, 'NoLickL': 3, 'LickEarly': 22} sum 137
 bad outcomes {'HitR': 3, 'HitL': 0, 'ErrR': 0, 'ErrL': 1, 'NoLickR': 0, 'NoLickL': 0, 'LickEarly': 0}
sub-BAYLORNL46Z/sub-BAYLORNL46Z_ses-20200919_ecephys+ogen.nwb 291 261
 pin [0.57 0.57 0.57] pout-pin [0.2294 1.3    1.3   ] cue1-pout [1.3    1.3    4.2271] cue0 nan 0.0 cue0-pout [1.3    1.3    4.2271]
 dur [0. 5.] gaps [ 3.39765  3.87755 92.4182 ]
 spikes outside trials frac 0.4937162839151466 trial col range 3.0 291.0 291
 trials col == computed 0.8902788191656659
 outcomes good {'HitR': 84, 'HitL': 79, 'ErrR': 24, 'ErrL': 62, 'NoLickR': 4, 'NoLickL': 8, 'LickEarly': 7} sum 261
 bad outcomes {'HitR': 0, 'HitL': 0, 'ErrR': 0, 'ErrL': 0, 'NoLickR': 0, 'NoLickL': 0, 'LickEarly': 0}
sub-BAYLORZJA01/sub-BAYLORZJA01_ses-20210812_ecephys+ogen.nwb 269 239
 pin [0.57 0.57 0.57] pout-pin [0.1028 1.3    1.3   ] cue1-pout [1.3    1.3    6.6173] cue0 nan 0.0 cue0-pout [1.3    1.3    6.6173]
 dur [5.] gaps [ 3.41295  4.72645 18.48985]
 spikes outside trials frac 0.45855025179090714 trial col range 3.0 269.0 269
 trials col == computed 0.8997623944960635
 outcomes good {'HitR': 84, 'HitL': 98, 'ErrR': 25, 'ErrL': 22, 'NoLickR': 6, 'NoLickL': 4, 'LickEarly': 38} sum 239
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; mkdir -p entries/zhu-2023
```

```
Thu Dec 10 22:57:22 UTC 2026
```

**Agent calls Write**

```json
{
 "file_path": "entries/zhu-2023/zhu2023.py",
 "content": "\"\"\"Loading and measures for Zhu et al. (2023), Nat Neurosci, on dandiset 000572.\n\nData are streamed from the DANDI archive at a pinned version; nothing is\nwritten to disk. Each NWB file holds one penetration: a units table (spike\ntimes only), SpikeEventSeries in /analysis named unit<k>SS and unit<k>CS whose\n`comments` give the cell type, a trial table, and the laser power trace.\n\nWhere parameters come from:\n- Epochs. The sample epoch runs from PoleInTime to PoleOutTime and the delay\n  epoch from PoleOutTime to the go cue (CueTime), the trial table's own\n  markers; the paper gives 1.3 s each (Methods, Behavior), and the data check\n  shows the markers are 1.3 s apart in the trials used. The response epoch\n  length is open (claims file, reading W): 1.3 s or 1.5 s from the cue.\n- Baseline: the 500 ms before the sample epoch (Methods, Ramping activity).\n- Selectivity test: two-tailed t-test on spike counts, P < 0.01 (Methods,\n  Selectivity). Preference from 15 + 15 correct trials drawn at random,\n  selectivity on the rest (Methods, Selectivity); the random draw is a\n  standard choice (claims file, reading T) and uses the claim's seed.\n- Population time courses: 200 ms averaging window (Fig. 2e legend), here a\n  boxcar over 10 ms bins, a standard choice for the step.\n\"\"\"\n\nfrom __future__ import annotations\n\nimport json\nimport re\nimport urllib.request\nfrom concurrent.futures import ThreadPoolExecutor\n\nimport h5py\nimport numpy as np\nimport pandas as pd\nimport remfile\nimport requests\nfrom scipy import stats\n\nDANDISET = \"000572\"\nVERSION = \"0.230826.0140\"\nAPI = \"https://api.dandiarchive.org/api\"\n\nBIN = 0.01            # s, spike count bins for time courses (standard choice)\nT_BEFORE = 0.57       # s, PoleInTime is 0.57 s after trial start in every file (data check)\nTRIAL_LEN = 5.0       # s, every trial window is 5 s long (data check)\nN_BINS = int(round(TRIAL_LEN / BIN))\n\n\ndef list_assets():\n    \"\"\"All assets of the pinned version, from the DANDI API.\"\"\"\n    url = f\"{API}/dandisets/{DANDISET}/versions/{VERSION}/assets/?page_size=1000\"\n    out = []\n    while url:\n        page = json.load(urllib.request.urlopen(url))\n        out += page[\"results\"]\n        url = page[\"next\"]\n    return out\n\n\ndef asset_url(asset_id):\n    return f\"{API}/assets/{asset_id}/download/\"\n\n\ndef _s(x):\n    x = x[()]\n    if isinstance(x, np.ndarray):\n        x = x.tolist()\n        return [v.decode() if isinstance(v, bytes) else v for v in x]\n    return x.decode() if isinstance(x, bytes) else x\n\n\ndef _coords(text, key):\n    m = re.search(key + r\":\\s*\\[?([-\\d.\\s]+)\", text)\n    return [float(v) for v in m.group(1).split()] if m else None\n\n\ndef _laser_epochs(url, f, trials):\n    \"\"\"Peak laser power (mW) in 30 ms at 0.1 s after the onset of the sample\n    and the delay epoch, for each photostimulation trial.\n\n    The laser trace holds 100,000 samples (5 s at 20 kHz) per trial, in trial\n    order (data check). Only the samples needed are fetched, by byte range.\"\"\"\n    d = f[\"stimulus/presentation/laser_power/data\"]\n    off = d.id.get_offset()\n    per = d.shape[0] // len(trials)\n    fs = per / TRIAL_LEN\n    real = requests.get(url, allow_redirects=False).headers.get(\"Location\", url)\n    sess = requests.Session()\n    out = np.full((len(trials), 2), np.nan)\n    for i in np.where(trials[\"StimTrials\"].values)[0]:\n        for k, col in enumerate([\"PoleInTime\", \"PoleOutTime\"]):\n            t = trials[col].values[i]\n            if not np.isfinite(t):\n                continue\n            a = i * per + int((t + 0.1) * fs)\n            b = a + int(0.03 * fs)\n            r = sess.get(real, headers={\"Range\": f\"bytes={off + 8 * a}-{off + 8 * b - 1}\"})\n            out[i, k] = np.frombuffer(r.content, dtype=\"<f8\").max()\n    return out\n\n\ndef load_session(asset, laser=False):\n    \"\"\"One NWB file: metadata, trial table and spikes of every unit.\n\n    Spikes are kept only inside trial windows, as (trial index, time from\n    trial start). Units are grouped by their number, so unit<k>SS and\n    unit<k>CS are one Purkinje cell.\"\"\"\n    url = asset_url(asset[\"asset_id\"])\n    for attempt in range(4):\n        try:\n            f = h5py.File(remfile.File(url), \"r\")\n            break\n        except Exception:\n            if attempt == 3:\n                raise\n    meta = dict(path=asset[\"path\"], asset_id=asset[\"asset_id\"])\n    meta[\"subject\"] = _s(f[\"general/subject/subject_id\"])\n    meta[\"genotype\"] = _s(f[\"general/subject/genotype\"])\n    meta[\"session\"] = _s(f[\"general/session_id\"])\n    meta[\"experiment\"] = _s(f[\"general/experiment_description\"]).split(\"\\n\")[0]\n    grp = [k for k in f[\"general/extracellular_ephys\"] if k != \"electrodes\"][0]\n    gd = f[\"general/extracellular_ephys\"][grp].attrs[\"description\"]\n    meta[\"rec_xyz\"] = _coords(gd, \"recordingCoordinates\")\n    meta[\"penetration\"] = int(re.search(r\"penetrationN:\\s*(\\d+)\", gd).group(1))\n    meta[\"hemisphere_location\"] = f[\"general/extracellular_ephys\"][grp].attrs[\"location\"]\n    meta[\"stim_xy\"] = _coords(_s(f[\"general/optogenetics/photostim/description\"]), \"photostimCoordinates\")\n    meta[\"stim_location\"] = _s(f[\"general/optogenetics/photostim/location\"])\n\n    tr = f[\"intervals/trials\"]\n    cols = [\"HitR\", \"HitL\", \"ErrR\", \"ErrL\", \"NoLickR\", \"NoLickL\", \"LickEarly\", \"StimTrials\",\n            \"GoodTrials\", \"PoleInTime\", \"PoleOutTime\", \"PhotostimulationType\", \"start_time\", \"stop_time\"]\n    trials = pd.DataFrame({c: tr[c][:] for c in cols})\n    cue = tr[\"CueTime\"][:]\n    trials[\"CueTime\"] = cue[:, 1]\n    trials[\"CueTime0\"] = cue[:, 0]\n    if laser:\n        le = _laser_epochs(url, f, trials)\n        trials[\"laser_sample\"] = le[:, 0]\n        trials[\"laser_delay\"] = le[:, 1]\n\n    start = trials[\"start_time\"].values\n    stop = trials[\"stop_time\"].values\n    units = {}\n    for name in f[\"analysis\"]:\n        m = re.match(r\"unit(\\d+)(SS|CS)$\", name)\n        g = f[\"analysis\"][name]\n        ts = g[\"timestamps\"][:]\n        i = np.searchsorted(start, ts, side=\"right\") - 1\n        ok = (i >= 0) & (ts < stop[np.clip(i, 0, None)])\n        k = int(m.group(1))\n        u = units.setdefault(k, dict(unit=k, label=None))\n        u[m.group(2)] = (i[ok].astype(np.int32), (ts[ok] - start[i[ok]]).astype(np.float32))\n        u[m.group(2) + \"_n_all\"] = len(ts)\n        u[m.group(2) + \"_first\"] = ts[:20].tolist()\n        u[m.group(2) + \"_label\"] = g.attrs.get(\"comments\", \"\")\n    # the units table holds the same spikes (checked on its first unit)\n    meta[\"n_units_table\"] = len(f[\"units/id\"])\n    f.close()\n    return dict(meta=meta, trials=trials, units=[units[k] for k in sorted(units)])\n\n\ndef load_all(assets, laser=False, workers=12):\n    with ThreadPoolExecutor(workers) as ex:\n        return list(ex.map(lambda a: load_session(a, laser=laser), assets))\n\n\n# ---------------------------------------------------------------- measures\n\ndef counts_in(spk, n_trials, t0, t1):\n    \"\"\"Spike counts per trial in [t0, t1) (arrays of per-trial times from trial start).\"\"\"\n    ti, tt = spk\n    t0 = np.broadcast_to(t0, (n_trials,))\n    t1 = np.broadcast_to(t1, (n_trials,))\n    sel = (tt >= t0[ti]) & (tt < t1[ti])\n    return np.bincount(ti[sel], minlength=n_trials).astype(float)\n\n\ndef binned(spk, n_trials, align, t_from, t_to, bin=BIN):\n    \"\"\"Spike counts in bins from t_from to t_to (s) around `align` (per-trial time from trial start).\"\"\"\n    ti, tt = spk\n    rel = tt - align[ti]\n    edges = np.arange(t_from, t_to + bin / 2, bin)\n    keep = (rel >= edges[0]) & (rel < edges[-1]) & np.isfinite(rel)\n    j = ((rel[keep] - t_from) / bin).astype(int)\n    out = np.zeros((n_trials, len(edges) - 1))\n    np.add.at(out, (ti[keep], np.clip(j, 0, len(edges) - 2)), 1)\n    return out, edges\n\n\ndef epoch_bounds(trials, response_len):\n    \"\"\"Per trial (start, end) of baseline, sample, delay and response epochs (s from trial start).\"\"\"\n    pin = trials[\"PoleInTime\"].values\n    pout = trials[\"PoleOutTime\"].values\n    cue = trials[\"CueTime\"].values\n    return {\"baseline\": (pin - 0.5, pin), \"sample\": (pin, pout), \"delay\": (pout, cue),\n            \"response\": (cue, cue + response_len)}\n\n\ndef epoch_rates(spk, trials, response_len):\n    eb = epoch_bounds(trials, response_len)\n    n = len(trials)\n    return {k: counts_in(spk, n, a, b) / (b - a) for k, (a, b) in eb.items()}\n\n\ndef selectivity_test(x_r, x_l, alpha=0.01):\n    \"\"\"Two-tailed t-test on spike counts or rates, P < alpha (Methods, Selectivity).\"\"\"\n    if len(x_r) < 2 or len(x_l) < 2 or (np.var(x_r) == 0 and np.var(x_l) == 0):\n        return np.nan, False\n    p = stats.ttest_ind(x_r, x_l).pvalue\n    return p, bool(p < alpha)\n\n\ndef boxcar(x, width_bins):\n    k = np.ones(width_bins) / width_bins\n    return np.apply_along_axis(lambda v: np.convolve(v, k, mode=\"same\"), -1, x)\n"
}
```

```
File created successfully at: entries/zhu-2023/zhu2023.py (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd $TMPDIR && uv pip install -q -p dev/bin/python requests && cat > t1.py <<'E'
import sys,time,json,resource; sys.path.insert(0,'entries/zhu-2023')
import zhu2023 as z, numpy as np, h5py, remfile
A=z.list_assets(); print(len(A))
t=time.time(); s=z.load_session(A[0],laser=True); print('t',time.time()-t)
tr=s['trials']; print(tr[tr.StimTrials][['PoleInTime','PoleOutTime','laser_sample','laser_delay']].describe())
print(tr[tr.StimTrials][['laser_sample','laser_delay']].round(2).value_counts().head(10))
# units table vs analysis
f=h5py.File(remfile.File(z.asset_url(A[0]['asset_id'])),'r')
st=f['units/spike_times'][:]; idx=f['units/spike_times_index'][:]
first=st[:idx[0]]; print('unit row1 == unit1SS', np.array_equal(first, f['analysis/unit1SS/timestamps'][:]))
print([(u['unit'],u.get('SS_label'),u.get('CS_label')) for u in s['units']])
print(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,'GB')
E
dev/bin/python t1.py
```

```
289
t 7.973228931427002
         PoleInTime  PoleOutTime  laser_sample  laser_delay
count  3.500000e+01        35.00           0.0          0.0
mean   5.700000e-01         1.87           NaN          NaN
std    1.126432e-16         0.00           NaN          NaN
min    5.700000e-01         1.87           NaN          NaN
25%    5.700000e-01         1.87           NaN          NaN
50%    5.700000e-01         1.87           NaN          NaN
75%    5.700000e-01         1.87           NaN          NaN
max    5.700000e-01         1.87           NaN          NaN
Series([], Name: count, dtype: int64)
unit row1 == unit1SS True
[(1, 'cellType: PCSimpleSpikes', None), (2, 'cellType: PCSimpleSpikes', None), (3, 'cellType: PCSimpleSpikes', None), (4, 'cellType: PCSimpleSpikes', None), (5, 'cellType: PCSimpleSpikes', None), (6, 'cellType: PCSimpleSpikes', None), (7, 'cellType: PCSimpleSpikes', None), (8, 'cellType: PCSimpleSpikes', None), (9, 'cellType: PCSimpleSpikes', None), (10, 'cellType: PCSimpleSpikes', None), (11, 'cellType: PCSimpleSpikes', None), (12, 'cellType: DefinedPC', 'cellType: DefinedPC')]
0.180804 GB
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && cat > t2.py <<'E'
import sys; sys.path.insert(0,'entries/zhu-2023')
import zhu2023 as z, numpy as np, h5py, remfile, requests
A=z.list_assets(); url=z.asset_url(A[0]['asset_id'])
r=requests.get(url, allow_redirects=False); print(r.status_code, r.headers.get('Location','')[:120])
f=h5py.File(remfile.File(url),'r'); d=f['stimulus/presentation/laser_power/data']; off=d.id.get_offset(); print(off)
real=r.headers['Location']
rr=requests.get(real,headers={'Range':f'bytes={off}-{off+79}'}); print(rr.status_code,len(rr.content), np.frombuffer(rr.content,'<f8'), d[:10])
pt=f['intervals/trials/StimTrials'][:]; i=np.where(pt)[0][0]
x=d[i*100000:(i+1)*100000]; print(i, x.max(), np.where(x>0.05)[0][[0,-1]]/20000)
E
dev/bin/python t2.py
```

```
302 https://dandiarchive.s3.amazonaws.com/blobs/61d/bda/61dbda6b-a5d2-4156-b900-2aca6516f84c?response-content-disposition=at
425633184
206 80 [0. 0. 0. 0. 0. 0. 0. 0. 0. 0.] [0. 0. 0. 0. 0. 0. 0. 0. 0. 0.]
42 nan [0.579   0.98395]
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd entries/zhu-2023 && sed -i 's/out\[i, k\] = np.frombuffer(r.content, dtype="<f8").max()/v = np.frombuffer(r.content, dtype="<f8")\n            out[i, k] = np.nanmax(v) if np.isfinite(v).any() else np.nan/' zhu2023.py && grep -n "nanmax" -B2 zhu2023.py && cd $TMPDIR && dev/bin/python t1.py 2>&1 | sed -n 1,30p
```

```
95-            r = sess.get(real, headers={"Range": f"bytes={off + 8 * a}-{off + 8 * b - 1}"})
96-            v = np.frombuffer(r.content, dtype="<f8")
97:            out[i, k] = np.nanmax(v) if np.isfinite(v).any() else np.nan
289
t 7.527016639709473
         PoleInTime  PoleOutTime  laser_sample  laser_delay
count  3.500000e+01        35.00     25.000000    10.000000
mean   5.700000e-01         1.87      0.136078     0.136003
std    1.126432e-16         0.00      0.000378     0.000245
min    5.700000e-01         1.87      0.134888     0.135417
25%    5.700000e-01         1.87      0.135949     0.135949
50%    5.700000e-01         1.87      0.135949     0.135949
75%    5.700000e-01         1.87      0.136216     0.136216
max    5.700000e-01         1.87      0.136752     0.136216
Series([], Name: count, dtype: int64)
unit row1 == unit1SS True
[(1, 'cellType: PCSimpleSpikes', None), (2, 'cellType: PCSimpleSpikes', None), (3, 'cellType: PCSimpleSpikes', None), (4, 'cellType: PCSimpleSpikes', None), (5, 'cellType: PCSimpleSpikes', None), (6, 'cellType: PCSimpleSpikes', None), (7, 'cellType: PCSimpleSpikes', None), (8, 'cellType: PCSimpleSpikes', None), (9, 'cellType: PCSimpleSpikes', None), (10, 'cellType: PCSimpleSpikes', None), (11, 'cellType: PCSimpleSpikes', None), (12, 'cellType: DefinedPC', 'cellType: DefinedPC')]
0.175376 GB
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && cat > cache.py <<'E'
import sys,time,pickle,resource; sys.path.insert(0,'entries/zhu-2023')
import zhu2023 as z
A=z.list_assets()
t=time.time(); S=z.load_all(A,laser=True); print('t',time.time()-t)
pickle.dump(S,open('cache.pkl','wb'))
print(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,'GB')
E
dev/bin/python cache.py; date -u
```

```
t 776.1651692390442
1.866016 GB
Thu Dec 10 23:11:38 UTC 2026
Shell cwd was reset to
```

**Agent**

Full dataset loads in 13 min at 1.9 GB peak. Now the data checks: duplicates, counts, trial flags.

**Agent calls Bash**

```bash
cd $TMPDIR && cat > a1.py <<'E'
import pickle,numpy as np,pandas as pd,collections
S=pickle.load(open('cache.pkl','rb'))
# duplicates: first spike times of units
key=collections.defaultdict(list)
for s in S:
    for u in s['units']:
        key[tuple(np.round(u['SS_first'][:10],5))].append((s['meta']['path'],u['unit']))
d=[v for v in key.values() if len(v)>1]
print('dup units',len(d)); 
files=collections.Counter(tuple(sorted(set(p for p,_ in v))) for v in d); print(files)
# trial flags consistency
rows=[]
for s in S:
    t=s['trials']; m=s['meta']
    if 'Pcp2' not in m['genotype']: continue
    outc=t[['HitR','HitL','ErrR','ErrL','NoLickR','NoLickL']].sum(1)
    rows.append(dict(path=m['path'],n=len(t),good=t.GoodTrials.sum(),
       none_good=((outc==0)&t.GoodTrials&~t.LickEarly).sum(), multi=(outc>1).sum(),
       early_and_outcome=((outc>0)&t.LickEarly).sum(), early=t.LickEarly.sum(),
       sample_ne13=(np.abs((t.PoleOutTime-t.PoleInTime)-1.3)>0.01)[t.GoodTrials].sum(),
       delay_ne13=(np.abs((t.CueTime-t.PoleOutTime)-1.3)>0.01)[t.GoodTrials].sum(),
       delay_ne13_noearly=(np.abs((t.CueTime-t.PoleOutTime)-1.3)>0.01)[t.GoodTrials&~t.LickEarly].sum(),
       cue_late=(t.CueTime+1.5>5)[t.GoodTrials].sum(), stim=t.StimTrials.sum(),
       ptype_stim=((t.PhotostimulationType==1)!=t.StimTrials).sum()))
R=pd.DataFrame(rows); print(R.drop(columns='path').sum())
print(R.sort_values('none_good').tail(5)[['path','n','good','none_good','early']])
E
dev/bin/python a1.py
```

```
/tmp/claude-1001/a1.py:16: Pandas4Warning: Starting with pandas version 4.0 all arguments of sum will be keyword-only.
  outc=t[['HitR','HitL','ErrR','ErrL','NoLickR','NoLickL']].sum(1)
dup units 30
Counter({('sub-BAYLORZJP01/sub-BAYLORZJP01_obj-un9m5p_ecephys+ogen.nwb', 'sub-BAYLORZJP01/sub-BAYLORZJP01_ses-20230120_obj-un9m5p_ecephys+ogen.nwb'): 15, ('sub-BAYLORZJP01/sub-BAYLORZJP01_obj-1ngjmxp_ecephys+ogen.nwb', 'sub-BAYLORZJP01/sub-BAYLORZJP01_ses-20230120_obj-1ngjmxp_ecephys+ogen.nwb'): 14, ('sub-BAYLORNL46Z/sub-BAYLORNL46Z_ses-20200930_ecephys+ogen.nwb',): 1})
n                     91901
good                  83981
none_good              2173
multi                     0
early_and_outcome      7214
early                  7214
sample_ne13            3762
delay_ne13             8404
delay_ne13_noearly     1746
cue_late               5829
stim                  11470
ptype_stim                0
dtype: int64
                                                 path  ...  early
77  sub-BAYLORNL35Z/sub-BAYLORNL35Z_ses-20191205_e...  ...      7
21  sub-BAYLORNL27/sub-BAYLORNL27_ses-20190702_ece...  ...     37
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && cat > a2.py <<'E'
import pickle,numpy as np,pandas as pd,collections
S=pickle.load(open('cache.pkl','rb'))
s=[s for s in S if s['meta']['path'].endswith('NL46Z_ses-20200930_ecephys+ogen.nwb')][0]
U=s['units']; 
for i in range(len(U)):
  for j in range(i+1,len(U)):
    if U[i]['SS_first'][:10]==U[j]['SS_first'][:10]: print(U[i]['unit'],U[j]['unit'],U[i]['SS_n_all'],U[j]['SS_n_all'],U[i].get('CS_n_all'),U[j].get('CS_n_all'), U[i]['SS_label'],U[j]['SS_label'])
T=pd.concat([s['trials'].assign(f=s['meta']['path']) for s in S if 'Pcp2' in s['meta']['genotype']])
g=T[T.GoodTrials]
outc=g[['HitR','HitL','ErrR','ErrL','NoLickR','NoLickL']].sum(axis=1)
x=g[(outc==0)&~g.LickEarly]; print(len(x), x.StimTrials.mean(), x.PhotostimulationType.value_counts(dropna=False).to_dict(), x.PoleInTime.isna().mean(), x.CueTime.describe().to_dict())
print(x.f.value_counts().head())
dd=(g.PoleOutTime-g.PoleInTime).round(2); print(dd.value_counts().head(8))
dl=(g.CueTime-g.PoleOutTime).round(2); print(dl[~g.LickEarly].value_counts().head(8)); print(dl[g.LickEarly].describe())
print('cue0 vs cue', (g.CueTime0.isna()).mean(), np.nanmax(np.abs(g.CueTime0-g.CueTime)))
nonr=g[~g.LickEarly & ((g.CueTime-g.PoleOutTime-1.3).abs()>0.01)]; print(nonr.f.value_counts().head(), nonr.StimTrials.mean())
E
dev/bin/python a2.py
```

```
1 2 374845 374085 4138 4193 cellType: DefinedPC cellType: DefinedPC
2173 0.026231017027151405 {0.0: 2116, 1.0: 57} 0.9838932351587667 {'count': 2173.0, 'mean': 3.26795770823746, 'std': 0.3930007608881307, 'min': 3.07, '25%': 3.17, '50%': 3.17, '75%': 3.17, 'max': 7.9758000000000004}
f
sub-BAYLORNL30/sub-BAYLORNL30_ses-20191010_ecephys+ogen.nwb      317
sub-BAYLORNL30/sub-BAYLORNL30_ses-20191002_ecephys+ogen.nwb      187
sub-BAYLORNL28/sub-BAYLORNL28_ses-20190606_ecephys+ogen.nwb      154
sub-BAYLORNL27/sub-BAYLORNL27_ses-20190702_ecephys+ogen.nwb      133
sub-BAYLORNL35Z/sub-BAYLORNL35Z_ses-20191205_ecephys+ogen.nwb    128
Name: count, dtype: int64
1.30    78079
0.12       90
0.11       82
0.20       79
0.14       76
0.33       72
0.22       69
0.37       67
Name: count, dtype: int64
1.3    72912
1.2     1746
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/zhu-2023 && python - <<'E'
p='zhu2023.py'; s=open(p).read()
s=s.replace('''    Spikes are kept only inside trial windows, as (trial index, time from
    trial start).''','''    Each spike is assigned to the trial whose start precedes it, up to the
    next trial's start (at most 30 s), as (trial index, time from trial
    start), so that a response epoch running past the 5 s trial window keeps
    its spikes.''')
s=s.replace('''    start = trials["start_time"].values
    stop = trials["stop_time"].values''','''    start = trials["start_time"].values
    stop = np.minimum(np.append(start[1:], np.inf), start + 30.0)''')
open(p,'w').write(s)
E
grep -n "stop = " zhu2023.py; cd $TMPDIR && dev/bin/python cache.py; date -u
```

```
143:    stop = np.minimum(np.append(start[1:], np.inf), start + 30.0)
t 782.5994417667389
3.174816 GB
Thu Dec 10 23:25:28 UTC 2026
Shell cwd was reset to
```

**Agent**

Cache rebuilt (13 min, 3.2 GB peak). Writing the selectivity analysis now.

**Agent calls Bash**

```bash
cd entries/zhu-2023 && cat >> zhu2023.py <<'E'


# ------------------------------------------------------------ unit tables

def control_mask(trials):
    """Trials used for the activity map: GoodTrials (the file says to discard
    the others) and no photostimulation (PhotostimulationType 0)."""
    return trials["GoodTrials"].values & (trials["PhotostimulationType"].values == 0)


def correct_masks(trials, early):
    """Correct 'lick right' and 'lick left' control trials. `early` is reading E:
    'exclude' drops early lick trials (a), 'include' keeps them (b)."""
    c = control_mask(trials)
    if early == "exclude":
        c = c & ~trials["LickEarly"].values
    return c & trials["HitR"].values, c & trials["HitL"].values


def split_15(rng, idx_r, idx_l, n=15):
    """15 + 15 trials to set preference, the rest to measure selectivity
    (Methods, Selectivity). None when a type has fewer than n + 1 trials."""
    if len(idx_r) <= n or len(idx_l) <= n:
        return None
    pr = rng.permutation(idx_r)
    pl = rng.permutation(idx_l)
    return pr[:n], pl[:n], pr[n:], pl[n:]


def unit_epoch_table(sessions, response_len, early, rng, spikes="SS"):
    """One row per cell of the cerebellar task files: per epoch, the
    two-tailed t-test P on all correct trials (reading T a) and on the trials
    left after the 15 + 15 split (reading T b), the preference from the 15 +
    15 trials, and the selectivity (preferred minus non-preferred rate) on the
    remaining trials."""
    rows = []
    for s in sessions:
        m = s["meta"]
        if "Pcp2" not in m["genotype"]:
            continue
        tr = s["trials"]
        rr, ll = correct_masks(tr, early)
        ir, il = np.where(rr)[0], np.where(ll)[0]
        for u in s["units"]:
            if spikes not in u:
                continue
            rates = epoch_rates(u[spikes], tr, response_len)
            sp = split_15(rng, ir, il)
            row = dict(path=m["path"], subject=m["subject"], session=m["session"],
                       penetration=m["penetration"], unit=u["unit"], is_pc="CS" in u,
                       n_r=len(ir), n_l=len(il))
            for ep in ["sample", "delay", "response"]:
                x = rates[ep]
                row[f"p_all_{ep}"] = selectivity_test(x[ir], x[il])[0]
                if sp is None:
                    row[f"p_rest_{ep}"] = np.nan
                    row[f"pref_{ep}"] = np.nan
                    row[f"sel_{ep}"] = np.nan
                    continue
                pr, pl, rr_, rl_ = sp
                pref = 1.0 if x[pr].mean() >= x[pl].mean() else -1.0
                row[f"p_rest_{ep}"] = selectivity_test(x[rr_], x[rl_])[0]
                row[f"pref_{ep}"] = pref
                row[f"sel_{ep}"] = pref * (x[rr_].mean() - x[rl_].mean())
                row[f"base_{ep}"] = rates["baseline"][np.r_[rr_, rl_]].mean()
            rows.append(row)
    return pd.DataFrame(rows)
E
cd $TMPDIR && cat > a3.py <<'E'
import sys,pickle,zlib,numpy as np,pandas as pd; sys.path.insert(0,'entries/zhu-2023')
import zhu2023 as z
S=pickle.load(open('cache.pkl','rb'))
import time; t=time.time()
for W in [1.3,1.5]:
  for E in ['exclude','include']:
    rng=np.random.default_rng(zlib.crc32(b"zhu-2023/fig2e-selective-counts"))
    U=z.unit_epoch_table(S,W,E,rng)
    out=[]
    for T in ['all','rest']:
        out.append((T,[int((U[f'p_{T}_{ep}']<0.01).sum()) for ep in ['sample','delay','response']]))
    print(W,E,len(U),out, 'units<16',int(U.sel_delay.isna().sum()), time.time()-t)
U.to_pickle('U.pkl')
E
dev/bin/python a3.py
```

```
1.3 exclude 1451 [('all', [27, 101, 271]), ('rest', [27, 85, 226])] units<16 42 10.2994966506958
1.3 include 1451 [('all', [30, 104, 292]), ('rest', [22, 90, 262])] units<16 40 20.662114143371582
1.5 exclude 1451 [('all', [27, 101, 261]), ('rest', [27, 85, 223])] units<16 42 30.91268825531006
1.5 include 1451 [('all', [30, 104, 283]), ('rest', [22, 90, 258])] units<16 40 41.177525758743286
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && cat > a4.py <<'E'
import sys,pickle,zlib,numpy as np,pandas as pd; sys.path.insert(0,'entries/zhu-2023')
import zhu2023 as z
S=[s for s in pickle.load(open('cache.pkl','rb')) if 'Pcp2' in s['meta']['genotype']]
def count(fn, W=1.3, shift=0):
    res=np.zeros(3,int); n=0
    for s in S:
        tr=s['trials']; R,L=fn(tr)
        if shift: 
            lab=np.where(R,1,np.where(L,2,0)); m=(lab>0); lab2=lab.copy(); lab2[m]=np.roll(lab[m],shift); R,L=lab2==1,lab2==2
        ir,il=np.where(R)[0],np.where(L)[0]
        for u in s['units']:
            r=z.epoch_rates(u['SS'],tr,W); n+=1
            for k,ep in enumerate(['sample','delay','response']):
                res[k]+= z.selectivity_test(r[ep][ir],r[ep][il])[1]
    return n,res
base=lambda tr:z.correct_masks(tr,'exclude')
print('main',count(base))
print('shifted labels',count(base,shift=1))
print('no Good filter, ctrl', count(lambda tr:((tr.PhotostimulationType==0)&~tr.LickEarly&tr.HitR).values, ) if False else '')
print('no Good filter',count(lambda tr:(((tr.PhotostimulationType==0)|tr.PhotostimulationType.isna())&~tr.LickEarly&tr.HitR).values*1>0 and (((tr.PhotostimulationType==0)&~tr.LickEarly&tr.HitR).values, ((tr.PhotostimulationType==0)&~tr.LickEarly&tr.HitL).values)))
print('incl stim trials',count(lambda tr:((tr.GoodTrials&~tr.LickEarly&tr.HitR).values,(tr.GoodTrials&~tr.LickEarly&tr.HitL).values)))
print('R/L incl errors by instructed',count(lambda tr:((tr.GoodTrials&(tr.PhotostimulationType==0)&~tr.LickEarly&(tr.HitR|tr.ErrR)).values,(tr.GoodTrials&(tr.PhotostimulationType==0)&~tr.LickEarly&(tr.HitL|tr.ErrL)).values)))
E
dev/bin/python a4.py
```

```
Exit code 1
main (1451, array([ 27, 101, 271]))
shifted labels (1451, array([27, 22, 18]))
no Good filter, ctrl 
Traceback (most recent call last):
  File "/tmp/claude-1001/a4.py", line 20, in <module>
    print('no Good filter',count(lambda tr:(((tr.PhotostimulationType==0)|tr.PhotostimulationType.isna())&~tr.LickEarly&tr.HitR).values*1>0 and (((tr.PhotostimulationType==0)&~tr.LickEarly&tr.HitR).values, ((tr.PhotostimulationType==0)&~tr.LickEarly&tr.HitL).values)))
                           ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/claude-1001/a4.py", line 7, in count
    tr=s['trials']; R,L=fn(tr)
                        ~~^^^^
  File "/tmp/claude-1001/a4.py", line 20, in <lambda>
    print('no Good filter',count(lambda tr:(((tr.PhotostimulationType==0)|tr.PhotostimulationType.isna())&~tr.LickEarly&tr.HitR).values*1>0 and (((tr.PhotostimulationType==0)&~tr.LickEarly&tr.HitR).values, ((tr.PhotostimulationType==0)&~tr.LickEarly&tr.HitL).values)))
                                           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ValueError: The truth value of an array with more than one element is ambiguous. Use a.any() or a.all()
```

**Agent calls Bash**

```bash
cd $TMPDIR && python3 - <<'E'
s=open('a4.py').read().split("print('no Good filter, ctrl'")[0]
s+='''
print('no Good filter',count(lambda tr:(((tr.PhotostimulationType!=1))&~tr.LickEarly&tr.HitR).values,((tr.PhotostimulationType!=1)&~tr.LickEarly&tr.HitL).values)))
print('incl stim trials',count(lambda tr:((tr.GoodTrials&~tr.LickEarly&tr.HitR).values,(tr.GoodTrials&~tr.LickEarly&tr.HitL).values)))
print('instructed incl errors',count(lambda tr:((tr.GoodTrials&(tr.PhotostimulationType==0)&~tr.LickEarly&(tr.HitR|tr.ErrR)).values,(tr.GoodTrials&(tr.PhotostimulationType==0)&~tr.LickEarly&(tr.HitL|tr.ErrL)).values)))
print('W=2.0',count(base,W=2.0))
print('W=1.0',count(base,W=1.0))
'''
open('a4b.py','w').write(s)
E
dev/bin/python a4b.py
```

```
Exit code 1
  File "/tmp/claude-1001/a4b.py", line 20
    print('no Good filter',count(lambda tr:(((tr.PhotostimulationType!=1))&~tr.LickEarly&tr.HitR).values,((tr.PhotostimulationType!=1)&~tr.LickEarly&tr.HitL).values)))
                                                                                                                                                                      ^
SyntaxError: unmatched ')'
```

**Agent calls Bash**

```bash
cd $TMPDIR && sed -i "s/count(lambda tr:(((tr.PhotostimulationType!=1))&~tr.LickEarly&tr.HitR).values,((tr.PhotostimulationType!=1)&~tr.LickEarly&tr.HitL).values)))/count(lambda tr:(((tr.PhotostimulationType!=1)\&~tr.LickEarly\&tr.HitR).values,((tr.PhotostimulationType!=1)\&~tr.LickEarly\&tr.HitL).values)))/" a4b.py && sed -i "/^print('main'/d; /^print('shifted/d" a4b.py && dev/bin/python a4b.py
```

```
no Good filter (1451, array([ 27, 109, 278]))
incl stim trials (1451, array([ 26, 107, 301]))
instructed incl errors (1451, array([ 69, 122, 275]))
W=2.0 (1451, array([ 27, 101, 246]))
W=1.0 (1451, array([ 27, 101, 280]))
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && cat > a5.py <<'E'
import sys,pickle,zlib,numpy as np,pandas as pd; sys.path.insert(0,'entries/zhu-2023')
import zhu2023 as z
from scipy import stats
S=[s for s in pickle.load(open('cache.pkl','rb')) if 'Pcp2' in s['meta']['genotype']]
lags=np.round(np.arange(-1.5,2.01,0.25),2)
tot=np.zeros(len(lags)); rows=[]
for s in S:
    tr=s['trials']; R,L=z.correct_masks(tr,'exclude'); ir,il=np.where(R)[0],np.where(L)[0]
    cue=tr.CueTime.values; c=np.zeros(len(lags))
    for u in s['units']:
        for k,l in enumerate(lags):
            x=z.counts_in(u['SS'],len(tr),cue+l,cue+l+0.25)
            c[k]+=z.selectivity_test(x[ir],x[il])[1]
    tot+=c; rows.append(dict(path=s['meta']['path'],n=len(s['units']),**{str(l):v for l,v in zip(lags,c)}))
print(dict(zip(lags,tot)))
D=pd.DataFrame(rows); D['pre']=D[[str(l) for l in lags if l<-0.2]].sum(axis=1); D['post']=D[[str(l) for l in lags if 0<=l<=1.0]].sum(axis=1)
print(D.sort_values('post').head(15)[['path','n','pre','post']].to_string())
print((D.post==0).sum(), len(D))
E
dev/bin/python a5.py
```

```
{np.float64(-1.5): np.float64(47.0), np.float64(-1.25): np.float64(56.0), np.float64(-1.0): np.float64(48.0), np.float64(-0.75): np.float64(68.0), np.float64(-0.5): np.float64(83.0), np.float64(-0.25): np.float64(89.0), np.float64(0.0): np.float64(264.0), np.float64(0.25): np.float64(318.0), np.float64(0.5): np.float64(255.0), np.float64(0.75): np.float64(232.0), np.float64(1.0): np.float64(186.0), np.float64(1.25): np.float64(153.0), np.float64(1.5): np.float64(138.0), np.float64(1.75): np.float64(127.0), np.float64(2.0): np.float64(115.0)}
                                                              path  n  pre  post
41     sub-BAYLORNL28/sub-BAYLORNL28_ses-20190612_ecephys+ogen.nwb  2  0.0   0.0
38     sub-BAYLORNL28/sub-BAYLORNL28_ses-20190609_ecephys+ogen.nwb  8  0.0   0.0
55     sub-BAYLORNL30/sub-BAYLORNL30_ses-20191009_ecephys+ogen.nwb  6  0.0   0.0
52     sub-BAYLORNL30/sub-BAYLORNL30_ses-20191002_ecephys+ogen.nwb  6  0.0   0.0
60     sub-BAYLORNL30/sub-BAYLORNL30_ses-20191015_ecephys+ogen.nwb  3  0.0   0.0
200  sub-BAYLORZJA01/sub-BAYLORZJA01_ses-20210812_ecephys+ogen.nwb  4  0.0   0.0
202  sub-BAYLORZJA01/sub-BAYLORZJA01_ses-20210821_ecephys+ogen.nwb  1  0.0   0.0
65   sub-BAYLORNL33Z/sub-BAYLORNL33Z_ses-20200203_ecephys+ogen.nwb  2  0.0   0.0
206  sub-BAYLORZJA02/sub-BAYLORZJA02_ses-20211114_ecephys+ogen.nwb  3  0.0   0.0
212  sub-BAYLORZJA03/sub-BAYLORZJA03_ses-20210909_ecephys+ogen.nwb  1  0.0   0.0
174  sub-BAYLORNL58Z/sub-BAYLORNL58Z_ses-20201201_ecephys+ogen.nwb  5  0.0   0.0
170  sub-BAYLORNL58Z/sub-BAYLORNL58Z_ses-20201124_ecephys+ogen.nwb  6  0.0   0.0
75   sub-BAYLORNL35Z/sub-BAYLORNL35Z_ses-20191125_ecephys+ogen.nwb  1  0.0   0.0
76   sub-BAYLORNL35Z/sub-BAYLORNL35Z_ses-20191204_ecephys+ogen.nwb  4  0.0   0.0
227  sub-BAYLORZJA06/sub-BAYLORZJA06_ses-20211001_ecephys+ogen.nwb  4  0.0   0.0
52 264
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && cat > a6.py <<'E'
import sys,pickle,numpy as np,pandas as pd,collections; sys.path.insert(0,'entries/zhu-2023')
S=pickle.load(open('cache.pkl','rb'))
rows=[]
for s in S:
    m=s['meta']; t=s['trials']
    if not t.StimTrials.any(): continue
    st=t[t.StimTrials]
    rows.append(dict(sub=m['subject'],g='Pcp2' in m['genotype'],rec=tuple(m['rec_xyz'][:2]),stim=tuple(m['stim_xy']),n=len(st),
        samp=(st.laser_sample>0.05).sum(),delay=(st.laser_delay>0.05).sum(),both=((st.laser_sample>0.05)&(st.laser_delay>0.05)).sum(),
        none=((st.laser_sample<=0.05)&(st.laser_delay<=0.05)).sum(), pmax=np.nanmax(np.r_[st.laser_sample,st.laser_delay]), frac=len(st)/len(t), units=len(s['units'])))
D=pd.DataFrame(rows); P=D[D.g]
print(P[['n','samp','delay','both','none','units']].sum()); print(P.pmax.describe())
print(P.groupby(['rec','stim']).agg(files=('n','size'),units=('units','sum'),samp=('samp','sum'),delay=('delay','sum')).to_string())
print(P.groupby('sub').size())
print(D[~D.g][['n','samp','delay','none','pmax']].sum(), D[~D.g].pmax.describe())
x=np.concatenate([s['trials'][s['trials'].StimTrials][['laser_sample','laser_delay']].max(axis=1).values for s in S if 'Pcp2' in s['meta']['genotype'] and s['trials'].StimTrials.any()])
print(np.histogram(x[np.isfinite(x)],bins=[0,0.02,0.05,0.1,0.15,0.2,0.3,0.5,1,2,5,50]))
E
dev/bin/python a6.py
```

```
/tmp/claude-1001/a6.py:10: RuntimeWarning: All-NaN slice encountered
  none=((st.laser_sample<=0.05)&(st.laser_delay<=0.05)).sum(), pmax=np.nanmax(np.r_[st.laser_sample,st.laser_delay]), frac=len(st)/len(t), units=len(s['units'])))
n        11470
samp      3606
delay     3455
both        38
none        62
units      886
dtype: int64
count    148.000000
mean       1.245646
std        1.003859
min        0.040451
25%        0.141625
50%        1.731415
75%        1.736020
max        8.614576
Name: pmax, dtype: float64
                           files  units  samp  delay
rec          stim                                   
[... 61 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/zhu-2023 && python - <<'E'
p='zhu2023.py'; s=open(p).read()
s=s.replace('''            rows.append(row)
    return pd.DataFrame(rows)''','''            row["split"] = sp
            row["spk"] = u[spikes]
            row["cs_spk"] = u.get("CS")
            row["trials"] = tr
            rows.append(row)
    return pd.DataFrame(rows)


def selectivity_timecourse(row, t_from=-0.5, t_to=4.1, width=0.2):
    """Selectivity (preferred minus non-preferred rate, Hz) of one unit in 10 ms
    steps aligned to PoleInTime, 200 ms boxcar (Fig. 2e legend), on the
    trials left after the 15 + 15 split, with the preference of `pref`."""
    tr = row["trials"]
    _, _, rr, rl = row["split"]
    b, edges = binned(row["spk"], len(tr), tr["PoleInTime"].values, t_from, t_to)
    r = boxcar(b / BIN, int(round(width / BIN)))
    return edges[:-1] + BIN / 2, r[rr].mean(0) - r[rl].mean(0)''')
open(p,'w').write(s)
E
echo ok
```

```
ok
```

**Agent calls Write**

```json
{
 "file_path": "/tmp/claude-1001/build_nb.py",
 "content": "import nbformat as nbf\nimport sys\n\ncells = []\n\n\ndef md(src, tags=None):\n    c = nbf.v4.new_markdown_cell(src.strip(\"\\n\"))\n    if tags:\n        c.metadata[\"tags\"] = tags\n    cells.append(c)\n\n\ndef code(src, tags=None):\n    c = nbf.v4.new_code_cell(src.strip(\"\\n\"))\n    if tags:\n        c.metadata[\"tags\"] = tags\n    cells.append(c)\n\n\nmd(r\"\"\"\n# Reproducing Zhu et al. (2023) on dandiset 000572\n\n**Paper.** Zhu, Hasanbegović, Liu, Gao and Li (2023), \"Activity map of a cortico-cerebellar loop underlying motor planning\", Nature Neuroscience, doi:10.1038/s41593-023-01453-x.\n\n**Dataset.** DANDI:000572, version `0.230826.0140` (doi:10.48324/dandi.000572/0.230826.0140). This is the version the paper's Data availability statement cites, and the only published version; the draft has the same 289 assets and was last modified when this version was published (2023-08-26). All files are streamed from the archive.\n\n**Claims.** `claims/zhu-2023.yaml`, written from the version of record (open access text, PMC10620095: main text, Methods, figure and Extended Data legends). This is a repeat attempt, made blind to the earlier ones.\n\n**What the dataset holds.** 289 NWB files, one penetration each: 264 files from 36 L7-cre x Ai32 (Pcp2-cre) mice recorded in the left cerebellar cortex during the task, and 25 files from one Sim1_KJ18-cre x Ai32 mouse recorded during ALM photostimulation without a task. Each file holds spike times (no waveforms beyond one amplitude per spike), a Purkinje cell label, the trial table and the laser power trace. It holds no unit positions in the Allen CCF, no anatomy (tracing), no video, no ALM recordings and no behaviour-only optogenetic mapping sessions.\n\n| Claim | Tested here |\n|---|---|\n| methods-recording-yield | tested |\n| methods-expert-performance | tested |\n| fig2e-selective-counts | tested |\n| ed4c-preference-counts | tested (counts; the intermingling by region cannot be) |\n| fig2e-selectivity-dynamics | tested (parts 1 and 2; part 3 needs unit regions) |\n| fig2e-response-collapse | tested (parts 1 and 2; the lobule part needs unit regions) |\n| ed4fg-ramping | tested |\n| fig5c-cerebellar-selectivity-abolished | tested (regions by recording site, an assumption) |\n| methods-purkinje-count | tested (total; the split by region needs unit regions) |\n| ed9b-few-cs-selective | tested |\n| fig7c-six-cs-types | tested |\n| fig7c-cs-correct-error-same | tested |\n| methods-anatomy-counts, fig1e-alm-input-divergent, ed1h-contralateral-stronger, ed1eg-cre-control-similar, fig1h-output-purkinje, ed3ab-vm-projecting-caudal-fn, ed3fj-dentate-distinct, fig3b-input-output-misaligned | blocked: no anatomy in the dataset |\n| ed2-mouselight-divergent | blocked: the ALM-recipient pons is from the paper's anatomy, not in the dataset |\n| ed2ei-functional-alm-input | blocked: no unit regions (and one Sim1 mouse of two) |\n| ed4c intermingling, ed6a-fraction-conjunction, fig3c-selectivity-conjunction, fig3e-medial-vs-lateral, ed6g-voxel-product, ed7d-dentate-no-localization, fig7b-ss-selectivity, fig7b-cs-no-selectivity, fig7d-cs-types-not-localized | blocked: no unit positions or regions in the dataset |\n| ed5-movement-not-explaining | blocked: no video |\n| fig4a-mapping-counts, fig4c-sample-little-effect, fig4c-delay-spots, fig4c-response-left-bias, ed8cd-reaction-ignore, fig4d-conjunction-strongest, ed8e-side-by-side, ed8f-dentate-misaligned | blocked: no behaviour-only mapping sessions |\n| fig6b-alm-activity-changes, fig6c-alm-selectivity-conjunction, fig6c-both-alm-hemispheres | blocked: no ALM recordings |\n\"\"\")\n\ncode(r\"\"\"\nimport zlib, time, resource\nimport numpy as np, pandas as pd\nfrom scipy import stats\nimport matplotlib.pyplot as plt\nimport zhu2023 as z\n\nPAPER = \"zhu-2023\"\ndef seed(claim):\n    return zlib.crc32(f\"{PAPER}/{claim}\".encode())\nSEED_OFFSETS = [0, 1000, 2000, 3000, 4000]\nprint(z.DANDISET, z.VERSION)\n\"\"\")\n\ncode(r\"\"\"\n# Stream every file once: metadata, trial table, spikes, and the laser power\n# at the start of the sample and delay epochs on photostimulation trials.\nt0 = time.time()\nassets = z.list_assets()\nS = z.load_all(assets, laser=True)\nprint(f\"{len(S)} files loaded in {time.time() - t0:.0f} s; peak memory \"\n      f\"{resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6:.1f} GB\")\n\"\"\", tags=[\"load\"])\n\nmd(\"## Data check\")\n\ncode(r\"\"\"\nmeta = pd.DataFrame([s[\"meta\"] for s in S])\nmeta[\"group\"] = np.where(meta.genotype.str.contains(\"Pcp2\"), \"L7-cre x Ai32 (task)\",\n                         np.where(meta.genotype.str.contains(\"Sim1\"), \"Sim1_KJ18-cre x Ai32 (passive)\", \"other\"))\nmeta[\"n_cells\"] = [len(s[\"units\"]) for s in S]\nmeta[\"n_pc\"] = [sum(\"CS\" in u for u in s[\"units\"]) for s in S]\nmeta[\"n_trials\"] = [len(s[\"trials\"]) for s in S]\nmeta[\"n_stim\"] = [int(s[\"trials\"].StimTrials.sum()) for s in S]\nprint(\"files by group, experiment type:\")\nprint(meta.groupby([\"group\", \"experiment\"]).size().to_string())\nprint(\"\\nper group: subjects, files, cells (unit numbers), Purkinje cells (with CS), trials, photostim trials\")\nprint(meta.groupby(\"group\").agg(subjects=(\"subject\", \"nunique\"), files=(\"path\", \"size\"), cells=(\"n_cells\", \"sum\"),\n                                pcs=(\"n_pc\", \"sum\"), trials=(\"n_trials\", \"sum\"), stim=(\"n_stim\", \"sum\")).to_string())\nprint(\"\\nrecording location strings:\", meta.hemisphere_location.unique(), \"| photostim location:\", meta.stim_location.unique())\nT = pd.concat([s[\"trials\"].assign(path=s[\"meta\"][\"path\"]) for s in S if \"Pcp2\" in s[\"meta\"][\"genotype\"]])\ng = T[T.GoodTrials]\nprint(\"\\ntask files, GoodTrials:\", int(T.GoodTrials.sum()), \"of\", len(T))\nprint(\"outcome flags in GoodTrials:\", {c: int(g[c].sum()) for c in [\"HitR\", \"HitL\", \"ErrR\", \"ErrL\", \"NoLickR\", \"NoLickL\", \"LickEarly\"]})\nprint(\"PoleInTime (s from trial start):\", np.unique(g.PoleInTime.dropna().round(3)))\nprint(\"sample epoch PoleOut-PoleIn, s, in GoodTrials without early licks:\",\n      (g.PoleOutTime - g.PoleInTime)[~g.LickEarly].round(2).value_counts().head(3).to_dict())\nprint(\"delay epoch Cue-PoleOut, s, in GoodTrials without early licks:\",\n      (g.CueTime - g.PoleOutTime)[~g.LickEarly].round(2).value_counts().head(3).to_dict())\nprint(\"files whose delay is 1.2 s:\", sorted(set(g[~g.LickEarly & ((g.CueTime - g.PoleOutTime).round(2) == 1.2)].path)))\nprint(\"trial window length, s:\", np.unique((T.stop_time - T.start_time).round(3)))\nprint(\"PhotostimulationType values:\", T.PhotostimulationType.value_counts(dropna=False).to_dict(),\n      \"| equals StimTrials:\", bool(((T.PhotostimulationType == 1) == T.StimTrials).all()))\nspk_rates = []\nfor s in S:\n    if \"Pcp2\" not in s[\"meta\"][\"genotype\"]:\n        continue\n    tr = s[\"trials\"]; dur = (tr.start_time.shift(-1) - tr.start_time).clip(upper=30).fillna(5).sum()\n    for u in s[\"units\"]:\n        spk_rates.append((len(u[\"SS\"][0]) / dur, len(u[\"CS\"][0]) / dur if \"CS\" in u else np.nan))\nspk_rates = np.array(spk_rates)\nprint(\"SS (or single unit) rate over trials, Hz: median %.1f, range %.2f to %.1f\" % (np.median(spk_rates[:, 0]), spk_rates[:, 0].min(), spk_rates[:, 0].max()))\nprint(\"CS rate, Hz: median %.2f, range %.2f to %.2f\" % (np.nanmedian(spk_rates[:, 1]), np.nanmin(spk_rates[:, 1]), np.nanmax(spk_rates[:, 1])))\n\"\"\", tags=[\"sanity\"])\n\nmd(r\"\"\"\nThe trial table's own markers agree with the paper's task: the pole moves in 0.57 s into each 5 s trial window, the sample epoch (PoleInTime to PoleOutTime) and the delay epoch (PoleOutTime to CueTime) are 1.3 s each in trials without early licks, except in the files listed with a 1.2 s delay. Epochs are taken from these markers. Simple spike rates (tens of Hz) and complex spike rates (about 1 Hz) are those of Purkinje cells.\n\n**Clock.** Spike times and trial times are in one clock if trial-type selectivity appears where the task puts it. Below, the number of cells with a significant 'lick right' against 'lick left' difference (t-test, P < 0.01, correct control trials) in 250 ms windows around the go cue, with the true labels and with the labels shifted by one trial.\n\"\"\")\n\ncode(r\"\"\"\nlags = np.round(np.arange(-1.5, 1.51, 0.25), 2)\ntrue_c, shift_c = np.zeros(len(lags), int), np.zeros(len(lags), int)\nper_file = []\nfor s in S:\n    if \"Pcp2\" not in s[\"meta\"][\"genotype\"]:\n        continue\n    tr = s[\"trials\"]; R, L = z.correct_masks(tr, \"exclude\")\n    lab = np.where(R, 1, np.where(L, 2, 0)); m = lab > 0\n    lab2 = lab.copy(); lab2[m] = np.roll(lab[m], 1)\n    cue = tr.CueTime.values; n_post = 0\n    for u in s[\"units\"]:\n        for k, l in enumerate(lags):\n            x = z.counts_in(u[\"SS\"], len(tr), cue + l, cue + l + 0.25)\n            ok = z.selectivity_test(x[lab == 1], x[lab == 2])[1]\n            true_c[k] += ok; shift_c[k] += z.selectivity_test(x[lab2 == 1], x[lab2 == 2])[1]\n            n_post += ok and l >= 0\n    per_file.append((s[\"meta\"][\"path\"], len(s[\"units\"]), n_post))\nprint(pd.DataFrame({\"window start from cue (s)\": lags, \"selective, true labels\": true_c, \"selective, shifted labels\": shift_c}).to_string(index=False))\npf = pd.DataFrame(per_file, columns=[\"path\", \"cells\", \"selective after cue\"])\nprint(f\"\\nfiles with no cell selective after the cue (clock not established by this test): {(pf['selective after cue'] == 0).sum()} of {len(pf)}\")\n\"\"\", tags=[\"sanity\"])\n\nmd(r\"\"\"\nSelectivity jumps at the go cue with the true labels and stays near the false-positive level with shifted labels, so the spike and trial clocks agree at the level of the whole dataset. In the files counted above as having no cell selective after the cue, the test cannot establish the clock.\n\"\"\")\n\nmd(\"### Problems found in the data\")\n\ncode(r\"\"\"\n# Two pairs of files of the Sim1 mouse hold the same recording.\nimport h5py, remfile\ndef open_asset(path):\n    a = [x for x in assets if x[\"path\"] == path][0]\n    return h5py.File(remfile.File(z.asset_url(a[\"asset_id\"])), \"r\")\npairs = [(\"sub-BAYLORZJP01/sub-BAYLORZJP01_obj-1ngjmxp_ecephys+ogen.nwb\", \"sub-BAYLORZJP01/sub-BAYLORZJP01_ses-20230120_obj-1ngjmxp_ecephys+ogen.nwb\"),\n         (\"sub-BAYLORZJP01/sub-BAYLORZJP01_obj-un9m5p_ecephys+ogen.nwb\", \"sub-BAYLORZJP01/sub-BAYLORZJP01_ses-20230120_obj-un9m5p_ecephys+ogen.nwb\")]\nfor a, b in pairs:\n    fa, fb = open_asset(a), open_asset(b)\n    sa, sb = fa[\"units/spike_times\"][:], fb[\"units/spike_times\"][:]\n    ta, tb = fa[\"intervals/trials/start_time\"][:], fb[\"intervals/trials/start_time\"][:]\n    print(a.split(\"/\")[1], \"|\", b.split(\"/\")[1])\n    print(\"   spikes\", len(sa), len(sb), \"identical:\", np.array_equal(sa, sb), \"| trials\", len(ta), len(tb), \"identical:\", np.array_equal(ta, tb),\n          \"| session_id\", fa[\"general/session_id\"][()], fb[\"general/session_id\"][()])\n\"\"\", tags=[\"finding-duplicate-files\"])\n\ncode(r\"\"\"\n# In one file, two Purkinje cell units share almost all their spikes.\nf = open_asset(\"sub-BAYLORNL46Z/sub-BAYLORNL46Z_ses-20200930_ecephys+ogen.nwb\")\nfor kind in [\"SS\", \"CS\"]:\n    a, b = f[f\"analysis/unit1{kind}/timestamps\"][:], f[f\"analysis/unit2{kind}/timestamps\"][:]\n    j = np.clip(np.searchsorted(b, a), 1, len(b) - 1)\n    near = np.minimum(np.abs(b[j] - a), np.abs(b[j - 1] - a)) < 0.0005\n    print(f\"unit1{kind}: {len(a)} spikes, unit2{kind}: {len(b)} spikes; {near.mean():.3f} of unit1{kind} spikes within 0.5 ms of a unit2{kind} spike;\",\n          f[\"analysis/unit1\" + kind].attrs[\"comments\"], \"/\", f[\"analysis/unit2\" + kind].attrs[\"comments\"])\n\"\"\", tags=[\"finding-duplicate-unit\"])\n\ncode(r\"\"\"\n# The PhotostimulationType description is about ALM photoinhibition, in every file,\n# while the photostimulation site is the cerebellum (or ALM excitation in the Sim1 mouse).\nf = open_asset(S[0][\"meta\"][\"path\"])\nprint(f[\"intervals/trials/PhotostimulationType\"].attrs[\"description\"])\nprint(\"photostim site:\", f[\"general/optogenetics/photostim/location\"][()], \"|\", f[\"general/optogenetics/photostim/description\"][()])\nprint(\"files with this description: all\", len(S), \"(checked on load: same text)\")\n\"\"\", tags=[\"finding-photostim-description\"])\n\ncode(r\"\"\"\n# Cells without complex spikes are labelled as Purkinje cell simple spikes.\nlab = pd.Series([(u[\"SS_label\"], \"CS\" in u) for s in S for u in s[\"units\"]]).value_counts()\nprint(lab.to_string())\nprint(\"general/data_collection:\", f[\"general/data_collection\"][()].decode().split(\"\\n\")[1])\n\"\"\", tags=[\"finding-celltype-label\"])\n\ncode(r\"\"\"\n# Laser power: the trace is labelled mW; its peak on photostimulation trials\n# is near 0.14 in some files and near 1.7 in others (task files).\nrows = []\nfor s in S:\n    st = s[\"trials\"][s[\"trials\"].StimTrials]\n    if len(st) == 0:\n        continue\n    pk = st[[\"laser_sample\", \"laser_delay\"]].max(axis=1)\n    rows.append((s[\"meta\"][\"path\"], \"Pcp2\" in s[\"meta\"][\"genotype\"], float(np.nanmedian(pk))))\nlp = pd.DataFrame(rows, columns=[\"path\", \"task\", \"median peak mW\"])\nprint(lp.groupby(\"task\")[\"median peak mW\"].describe().to_string())\nprint(\"task files with median peak below 0.5:\", int((lp.task & (lp[\"median peak mW\"] < 0.5)).sum()),\n      \"| 0.5 or above:\", int((lp.task & (lp[\"median peak mW\"] >= 0.5)).sum()))\nprint(\"paper: average power 0.8 to 1.2 mW for photostimulation during cerebellar recordings (a 40 Hz near-sinusoid peaks near twice its average)\")\n\"\"\", tags=[\"finding-laser-scale\"])\n\ncode(r\"\"\"\n# GoodTrials marks trials as usable that have no outcome and no pole times.\ng = T[T.GoodTrials]\nnone = g[(g[[\"HitR\", \"HitL\", \"ErrR\", \"ErrL\", \"NoLickR\", \"NoLickL\", \"LickEarly\"]].sum(axis=1) == 0)]\nprint(len(none), \"GoodTrials with no outcome flag;\", int(none.PoleInTime.isna().sum()), \"of them have no PoleInTime;\",\n      none.path.nunique(), \"files, most in:\", none.path.value_counts().head(3).to_dict())\n\"\"\", tags=[\"finding-good-no-outcome\"])\n\ncode(r\"\"\"\n# What the dataset lacks for the paper's region analyses: unit positions.\nf = open_asset(S[0][\"meta\"][\"path\"])\nprint(\"units table columns:\", list(f[\"units\"].attrs[\"colnames\"]))\nprint(\"electrodes columns:\", list(f[\"general/extracellular_ephys/electrodes\"].attrs[\"colnames\"]))\nprint(\"electrode x, y, z (all rows):\", sorted(set(zip(f[\"general/extracellular_ephys/electrodes/x\"][:], f[\"general/extracellular_ephys/electrodes/y\"][:], f[\"general/extracellular_ephys/electrodes/z\"][:]))))\nprint(\"electrode group:\", [v.attrs[\"description\"] for k, v in f[\"general/extracellular_ephys\"].items() if k != \"electrodes\"][0].split(\"\\n\")[0])\nprint(\"distinct recording coordinates (posterior, lateral from lambda) in task files:\", meta[meta.group.str.startswith(\"L7\")].rec_xyz.map(lambda v: tuple(v[:2])).nunique())\n\"\"\", tags=[\"finding-no-unit-positions\"])\n\n# ---------------------------------------------------------------- claims\nmd(r\"\"\"\n## methods-recording-yield\n\n> The cerebellar activity map holds 1,366 single units from 36 mice, recorded in 271 sessions over 542 penetrations, all in the left hemisphere.\n\nA cell is a unit number in a file (unit&lt;k&gt;SS and unit&lt;k&gt;CS together). A session is a mouse and a recording date (the file name); a penetration is a file (each file has one `penetrationN`). The paper's 542 is exactly twice its 271 sessions and the probe has two shanks (Methods, Electrophysiology), so a second reading counts each shank of a penetration, two per file.\n\"\"\")\n\ncode(r\"\"\"\ntask = meta[meta.group.str.startswith(\"L7\")]\nsim1 = meta[meta.group.str.startswith(\"Sim1\")]\nn_cells = int(task.n_cells.sum())\nn_mice = task.subject.nunique()\nn_sessions = task.groupby([\"subject\", \"session\"]).ngroups\nn_files = len(task)\nn_pen = task.groupby([\"subject\", \"penetration\", \"session\"]).ngroups\nprint(f\"task cells {n_cells} (expected 1366 +/- 136.6), mice {n_mice} (36 +/- 3.6)\")\nprint(f\"sessions as mouse and date {n_sessions}, as files {n_files} (271 +/- 27.1)\")\nprint(f\"penetrations: (a) files {n_files}, (b) shanks, 2 per file, {2 * n_files} (542 +/- 54.2)\")\nprint(\"hemisphere of every task cell:\", task.hemisphere_location.unique())\nprint(f\"counted apart: Sim1 mouse, {len(sim1)} files, {int(sim1.n_cells.sum())} cells (of which 29 are in two duplicated files, finding-duplicate-files); no ALM units in the dataset\")\nprint(\"cells per mouse:\", task.groupby(\"subject\").n_cells.sum().describe().round(1).to_dict())\n\"\"\", tags=[\"claim:methods-recording-yield\"])\n\nmd(r\"\"\"\n**Result: reproduced, on an assumed reading of \"penetration\".** The task files hold 1,451 cells from 36 mice, within the tolerance of 1,366, and 261 mouse-date sessions in 264 files, within that of 271. Counting each file as one penetration gives 264, half the paper's 542; counting each of the probe's two shanks gives 528, within tolerance. Every cell is in the left cerebellar cortex.\n\"\"\")\n\nmd(r\"\"\"\n## methods-expert-performance\n\n> Mice recorded during behaviour were expert, with a performance of 78.55% ± 6.83% (mean ± s.d. across mice).\n\nControl trials (GoodTrials, no photostimulation), correct over correct plus error, early lick and no-lick trials excluded (Methods, Performance calculation). Readings: (a) trials pooled per mouse; (b) mean of session performances per mouse.\n\"\"\")\n\ncode(r\"\"\"\nrows = []\nfor s in S:\n    m = s[\"meta\"]\n    if \"Pcp2\" not in m[\"genotype\"]:\n        continue\n    tr = s[\"trials\"]\n    c = z.control_mask(tr) & ~tr.LickEarly.values\n    hit = int((c & (tr.HitR | tr.HitL).values).sum()); err = int((c & (tr.ErrR | tr.ErrL).values).sum())\n    rows.append(dict(subject=m[\"subject\"], path=m[\"path\"], hit=hit, err=err))\nP = pd.DataFrame(rows)\npooled = P.groupby(\"subject\")[[\"hit\", \"err\"]].sum().eval(\"hit / (hit + err) * 100\")\nP[\"perf\"] = P.hit / (P.hit + P.err) * 100\nby_sess = P.groupby(\"subject\").perf.mean()\nfor name, v in [(\"(a) pooled per mouse\", pooled), (\"(b) mean of sessions\", by_sess)]:\n    print(f\"{name}: mean {v.mean():.2f}%, s.d. {v.std(ddof=1):.2f}% across {len(v)} mice (expected 78.55 +/- 6.83); range {v.min():.1f} to {v.max():.1f}\")\nprint(\"per mouse (a):\", pooled.round(1).to_dict())\n\"\"\", tags=[\"claim:methods-expert-performance\"])\n\nmd(r\"\"\"\n**Result: reproduced.** See the printed means: both readings are within the reported s.d. of 78.55%.\n\"\"\")\n\nmd(r\"\"\"\n## fig2e-selective-counts\n\n> Few neurons are trial-type selective during the sample epoch (42 of 1,366), more during the delay (134) and many during the response epoch (402).\n\nTwo-tailed t-test on epoch spike rates of correct control trials, P < 0.01 (Methods, Selectivity), over all task cells. Readings: W (response epoch 1.3 or 1.5 s), T (test on all correct trials, or on those left after the 15 + 15 preference trials), E (early lick trials excluded or included). Rates are counts over the epoch's length; in trials without early licks the epochs have a fixed length, so this is the count test.\n\"\"\")\n\ncode(r\"\"\"\nCL = \"fig2e-selective-counts\"\ntables = {}\nres = []\nfor W in [1.3, 1.5]:\n    for E in [\"exclude\", \"include\"]:\n        U = z.unit_epoch_table(S, W, E, np.random.default_rng(seed(CL)))\n        tables[(W, E)] = U\n        for Tr in [\"all\", \"rest\"]:\n            n = [int((U[f\"p_{Tr}_{ep}\"] < 0.01).sum()) for ep in [\"sample\", \"delay\", \"response\"]]\n            res.append(dict(W=W, T=Tr, E=E, sample=n[0], delay=n[1], response=n[2], cells=len(U),\n                            in_tol=all(abs(a - b) <= 0.1 * b for a, b in zip(n, [42, 134, 402]))))\nR2 = pd.DataFrame(res)\nprint(R2.to_string(index=False))\nprint(\"expected 42 +/- 4.2, 134 +/- 13.4, 402 +/- 40.2; cells without 16 correct trials of each type (no T b value):\",\n      int(tables[(1.3, \"exclude\")].sel_delay.isna().sum()))\n# seed dependence of reading T b (W 1.3, E exclude)\nsv = []\nfor off in SEED_OFFSETS:\n    U_ = z.unit_epoch_table(S, 1.3, \"exclude\", np.random.default_rng(seed(CL) + off))\n    sv.append([int((U_[f\"p_rest_{ep}\"] < 0.01).sum()) for ep in [\"sample\", \"delay\", \"response\"]])\nprint(\"T b counts under the five seeds (W 1.3, E exclude):\", sv)\nU0 = tables[(1.3, \"exclude\")]\nsel = U0[U0.p_all_delay < 0.01]\nprint(\"delay-selective cells by mouse (W 1.3, T a, E a):\", sel.subject.value_counts().to_dict())\n\"\"\", tags=[\"claim:fig2e-selective-counts\"])\n\nmd(r\"\"\"\n**Result: partially reproduced.** Under every combination of readings the order sample < delay < response holds, but each count is below the paper's and outside its tolerance (the largest are 30, 104 and 301 against 42, 134 and 402), from 1,451 cells against the paper's 1,366.\n\nA failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.\n\"\"\")\n\nmd(r\"\"\"\n## ed4c-preference-counts\n\n> Among neurons selective in any epoch, 248 prefer 'lick right' and 289 prefer 'lick left', and neurons of the two preferences are spatially intermingled.\n\nPreference is the sign from the 15 + 15 trials of the epoch; a cell selective in several epochs takes (a) the preference of its first selective epoch, (b) that of the epoch with the largest selectivity. Cells are selective under the test of fig2e-selective-counts. The intermingling by region group cannot be tested: the dataset has no unit regions.\n\"\"\")\n\ncode(r\"\"\"\nCL = \"ed4c-preference-counts\"\ndef pref_counts(U, Tr):\n    eps = [\"sample\", \"delay\", \"response\"]\n    sig = np.stack([U[f\"p_{Tr}_{e}\"].values < 0.01 for e in eps], 1)\n    pref = np.stack([U[f\"pref_{e}\"].values for e in eps], 1)\n    selv = np.stack([U[f\"sel_{e}\"].values for e in eps], 1)\n    anyc = sig.any(1) & np.isfinite(pref).all(1)\n    first = pref[np.arange(len(U)), np.argmax(sig, 1)]\n    big = pref[np.arange(len(U)), np.nanargmax(np.where(sig, selv, -np.inf), 1)]\n    return int(sig.any(1).sum()), int(anyc.sum()), [(int((p[anyc] > 0).sum()), int((p[anyc] < 0).sum())) for p in (first, big)]\nout = []\nfor W in [1.3, 1.5]:\n    for E in [\"exclude\", \"include\"]:\n        U = z.unit_epoch_table(S, W, E, np.random.default_rng(seed(CL)))\n        for Tr in [\"all\", \"rest\"]:\n            n_any, n_pref, ((r1, l1), (r2, l2)) = pref_counts(U, Tr)\n            out.append(dict(W=W, T=Tr, E=E, selective_any=n_any, with_pref=n_pref, right_first=r1, left_first=l1, right_largest=r2, left_largest=l2))\nprint(pd.DataFrame(out).to_string(index=False))\nprint(\"expected right 248 +/- 24.8, left 289 +/- 28.9 (537 selective)\")\nsv = []\nfor off in SEED_OFFSETS:\n    U_ = z.unit_epoch_table(S, 1.3, \"exclude\", np.random.default_rng(seed(CL) + off))\n    sv.append(pref_counts(U_, \"all\")[2][0])\nprint(\"reading (a), W 1.3, T a, E a, under the five seeds (right, left):\", sv)\n\"\"\", tags=[\"claim:ed4c-preference-counts\"])\n\nmd(r\"\"\"\n**Result: not reproduced.** Under every reading both preference counts are below the tolerance of 248 and 289, because fewer cells are selective in any epoch than the paper's 537 (see the table). Both preferences are present in similar numbers; the spatial intermingling could not be tested, as the dataset has no unit positions.\n\nA failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.\n\"\"\")\n\nmd(r\"\"\"\n## fig2e-selectivity-dynamics\n\n> Sample-epoch selectivity emerges during the stimulus and fades in the delay; delay selectivity ramps up through the delay to a maximum just before the response, and delay-selective neurons cluster in hotspots in Crus 1/2, simplex and lobule VII.\n\nPopulation selectivity (mean over cells, 200 ms boxcar, aligned to pole onset) of sample-selective and of delay-selective cells, each with preference and selectivity from the 15 + 15 split in its own epoch; correct control trials without early licks (E a), selective under T a. Part (3) needs unit regions and is not tested.\n\"\"\")\n\ncode(r\"\"\"\nCL = \"fig2e-selectivity-dynamics\"\ndef dynamics(U, Tr=\"all\"):\n    out = {}\n    for ep in [\"sample\", \"delay\"]:\n        sub = U[(U[f\"p_{Tr}_{ep}\"] < 0.01) & U.split.notna()]\n        tcs = []\n        for _, r in sub.iterrows():\n            t, d = z.selectivity_timecourse(r)\n            tcs.append(r[f\"pref_{ep}\"] * d)\n        out[ep] = (t, np.array(tcs))\n    return out\ndef parts(out):\n    t, X = out[\"sample\"]; m = X.mean(0)\n    peak_s = m[(t >= 0) & (t < 1.3)].max(); late_s = m[(t >= 2.1) & (t < 2.6)].mean()\n    t, X = out[\"delay\"]; m = X.mean(0)\n    early_d = m[(t >= 1.3) & (t < 1.8)].mean(); late_d = m[(t >= 2.1) & (t < 2.6)].mean()\n    inside = (t >= 1.3) & (t < 2.6); t_peak = t[inside][np.argmax(m[inside])]\n    return dict(n_sample=len(out[\"sample\"][1]), sample_peak=peak_s, sample_late_delay=late_s, part1=late_s < peak_s / 2,\n                n_delay=len(out[\"delay\"][1]), delay_first500=early_d, delay_last500=late_d, delay_peak_time=t_peak,\n                part2=(late_d > early_d) and (t_peak >= 2.3))\nU = z.unit_epoch_table(S, 1.3, \"exclude\", np.random.default_rng(seed(CL)))\ndyn = dynamics(U)\nprint(pd.Series(parts(dyn)).to_string())\nfor Tr in [\"rest\"]:\n    print(f\"\\nvariant T b:\", {k: (round(v, 3) if isinstance(v, float) else v) for k, v in parts(dynamics(U, Tr)).items()})\nprint(\"\\nfive seeds (T a):\")\nfor off in SEED_OFFSETS:\n    p = parts(dynamics(z.unit_epoch_table(S, 1.3, \"exclude\", np.random.default_rng(seed(CL) + off))))\n    print(off, {k: (round(v, 2) if isinstance(v, float) else v) for k, v in p.items()})\nfig, ax = plt.subplots(1, 2, figsize=(9, 3))\nfor a, ep in zip(ax, [\"sample\", \"delay\"]):\n    t, X = dyn[ep]; mu = X.mean(0); se = X.std(0) / np.sqrt(len(X))\n    a.plot(t, mu, \"k\"); a.fill_between(t, mu - se, mu + se, color=\"0.8\")\n    for x in [0, 1.3, 2.6]: a.axvline(x, ls=\"--\", c=\"0.5\")\n    a.set_title(f\"{ep}-selective cells (n={len(X)})\"); a.set_xlabel(\"s from pole onset\"); a.set_ylabel(\"selectivity (Hz)\")\n    print(f\"{ep}: plotted range {mu.min():.2f} to {mu.max():.2f} Hz\")\nplt.tight_layout(); plt.show()\n\"\"\", tags=[\"claim:fig2e-selectivity-dynamics\"])\n\nmd(r\"\"\"\n**Result: partially reproduced.** Parts (1) and (2) hold under the claim's seed (see `part1` and `part2` above): sample selectivity falls below half its sample-epoch peak by the late delay, and delay selectivity is larger in the last 500 ms of the delay than in the first, peaking in its last 300 ms. Part (3), the clustering in Crus 1/2, simplex and lobule VII, could not be tested, as the dataset has no unit positions; under the criterion, two parts of three make the outcome partial.\n\"\"\")\n\nmd(r\"\"\"\n## fig2e-response-collapse\n\n> Preparatory activity collapses at the response epoch; many delay-selective neurons invert their trial-type preference, others become selective only in the response, and response selectivity is widespread across the cerebellar cortex.\n\nDelay-selective cells (T a, E a): selectivity with the delay-epoch preference, averaged over the response epoch (W 1.3 and 1.5), against its mean over the last 500 ms of the delay, on the trials left after the split. Among cells selective in both delay and response, the number whose response preference is opposite. The lobule part cannot be tested.\n\"\"\")\n\ncode(r\"\"\"\nCL = \"fig2e-response-collapse\"\ndef collapse(U, W, Tr=\"all\"):\n    d = U[(U[f\"p_{Tr}_delay\"] < 0.01) & U.split.notna()]\n    late, resp = [], []\n    for _, r in d.iterrows():\n        tr = r[\"trials\"]; _, _, rr, rl = r[\"split\"]\n        a = z.counts_in(r[\"spk\"], len(tr), tr.CueTime.values - 0.5, tr.CueTime.values) / 0.5\n        b = z.counts_in(r[\"spk\"], len(tr), tr.CueTime.values, tr.CueTime.values + W) / W\n        late.append(r.pref_delay * (a[rr].mean() - a[rl].mean())); resp.append(r.pref_delay * (b[rr].mean() - b[rl].mean()))\n    late, resp = np.array(late), np.array(resp)\n    both = d[d[f\"p_{Tr}_response\"] < 0.01]\n    inv = int((both.pref_response != both.pref_delay).sum())\n    only_resp = int(((U[f\"p_{Tr}_response\"] < 0.01) & (U[f\"p_{Tr}_delay\"] >= 0.01) & (U[f\"p_{Tr}_sample\"] >= 0.01)).sum())\n    return dict(n_delay=len(d), late_delay_mean=late.mean(), response_mean=resp.mean(),\n                paired_t_p=stats.ttest_rel(resp, late).pvalue, n_delay_and_response=len(both), inverted=inv,\n                inverted_frac=inv / max(len(both), 1), response_only=only_resp)\nfor W in [1.3, 1.5]:\n    U = z.unit_epoch_table(S, W, \"exclude\", np.random.default_rng(seed(CL)))\n    print(f\"W {W}:\", {k: (round(v, 4) if isinstance(v, float) else v) for k, v in collapse(U, W).items()})\n    print(f\"W {W}, T b:\", {k: (round(v, 4) if isinstance(v, float) else v) for k, v in collapse(U, W, \"rest\").items()})\nprint(\"five seeds, W 1.3:\")\nfor off in SEED_OFFSETS:\n    c = collapse(z.unit_epoch_table(S, 1.3, \"exclude\", np.random.default_rng(seed(CL) + off)), 1.3)\n    print(off, round(c[\"late_delay_mean\"], 2), round(c[\"response_mean\"], 2), c[\"inverted\"], c[\"n_delay_and_response\"])\n\"\"\", tags=[\"claim:fig2e-response-collapse\"])\n\nmd(r\"\"\"\n**Result: partially reproduced.** The two parts that can be tested hold: with delay preference, mean selectivity over the response epoch is below its late-delay value, and more than a quarter of the cells selective in both delay and response invert their preference (see `inverted_frac`); many cells are selective only in the response. Whether response selectivity covers two thirds of the sampled lobules could not be tested, as the dataset has no unit positions.\n\"\"\")\n\nmd(r\"\"\"\n## ed4fg-ramping\n\n> Most delay-selective neurons show ramping activity, and most ramping neurons ramp up.\n\nDelay activity is the delay-epoch rate minus the rate in the 500 ms before the sample epoch, per trial and trial type (Methods, Ramping activity), correct control trials without early licks. A cell ramps when delay activity in one trial type differs from 0 at P < 0.05, by (a) a Mann-Whitney U test of delay against baseline rates, or (b) a Wilcoxon signed-rank test of the per-trial differences. It ramps up when, for the trial type with the larger change, the rate in the last 500 ms of the delay exceeds the baseline. Populations: (a) delay-selective cells, (b) cells selective in any epoch (T a).\n\"\"\")\n\ncode(r\"\"\"\nCL = \"ed4fg-ramping\"\nU = z.unit_epoch_table(S, 1.3, \"exclude\", np.random.default_rng(seed(CL)))\ndef ramp(r, test):\n    tr = r[\"trials\"]; R, L = z.correct_masks(tr, \"exclude\")\n    eb = z.epoch_bounds(tr, 1.3)\n    base = z.counts_in(r[\"spk\"], len(tr), *eb[\"baseline\"]) / 0.5\n    a, b = eb[\"delay\"]; dl = z.counts_in(r[\"spk\"], len(tr), a, b) / (b - a)\n    late = z.counts_in(r[\"spk\"], len(tr), b - 0.5, b) / 0.5\n    sig, change = False, []\n    for msk in (R, L):\n        if msk.sum() < 2:\n            change.append(0); continue\n        if test == \"mwu\":\n            p = stats.mannwhitneyu(dl[msk], base[msk]).pvalue\n        else:\n            dd = dl[msk] - base[msk]\n            p = stats.wilcoxon(dd).pvalue if np.any(dd != 0) else 1.0\n        sig |= p < 0.05\n        change.append((dl[msk] - base[msk]).mean())\n    k = int(np.argmax(np.abs(change))); msk = (R, L)[k]\n    return sig, late[msk].mean() > base[msk].mean()\nout = []\nfor pop, sel in [(\"(a) delay-selective\", U.p_all_delay < 0.01),\n                 (\"(b) selective in any epoch\", (U[[\"p_all_sample\", \"p_all_delay\", \"p_all_response\"]] < 0.01).any(axis=1))]:\n    sub = U[sel]\n    for test in [\"mwu\", \"wilcoxon\"]:\n        rs = np.array([ramp(r, test) for _, r in sub.iterrows()])\n        n_r = int(rs[:, 0].sum()); n_up = int((rs[:, 0] & rs[:, 1]).sum())\n        out.append(dict(population=pop, test=test, n=len(sub), ramping=n_r, frac_ramping=round(n_r / len(sub), 3),\n                        ramp_up=n_up, frac_up_of_ramping=round(n_up / max(n_r, 1), 3)))\nprint(pd.DataFrame(out).to_string(index=False))\n\"\"\", tags=[\"claim:ed4fg-ramping\"])\n\nmd(r\"\"\"\n**Result: reproduced.** In the table, under each population and test, more than half of the cells ramp and more than half of the ramping cells ramp up. The populations come from the test of fig2e-selective-counts, which finds fewer selective cells than the paper.\n\"\"\")\n\nmd(r\"\"\"\n## methods-purkinje-count\n\n> 244 of the 1,366 cerebellar units are identified Purkinje cells (SS and CS from one cell), 103 in conjunction, 74 in input-dominant and 67 in output-dominant regions.\n\nCells with both an SS and a CS series (labelled `DefinedPC`). The split by region cannot be made: the dataset has no unit positions.\n\"\"\")\n\ncode(r\"\"\"\nn_pc = int(task.n_pc.sum())\nprint(f\"Purkinje cells with SS and CS in task files: {n_pc} (expected 244 +/- 24.4); in {int((task.n_pc > 0).sum())} files of {len(task)}, {task[task.n_pc > 0].subject.nunique()} mice\")\nprint(\"of which one pair is the same cell (finding-duplicate-unit): counted once,\", n_pc - 1)\nprint(\"Purkinje cells in the Sim1 files:\", int(sim1.n_pc.sum()))\n\"\"\", tags=[\"claim:methods-purkinje-count\"])\n\nmd(r\"\"\"\n**Result: partially reproduced.** The dataset holds 250 Purkinje cells with both simple and complex spikes (249 counting the duplicated unit once), within the tolerance of 244. Their split into conjunction, input-dominant and output-dominant regions cannot be made, as no unit positions are in the dataset.\n\"\"\")\n\nmd(r\"\"\"\n## ed9b-few-cs-selective\n\n> Few Purkinje cells show significant trial-type selectivity in CS activity.\n\nAll Purkinje cells, per epoch, the fraction with a significant 'lick right' against 'lick left' difference (two-tailed t-test on spike counts, P < 0.01, all correct control trials) in CS and in SS. Variants: W, E.\n\"\"\")\n\ncode(r\"\"\"\npcs = [(s, u) for s in S if \"Pcp2\" in s[\"meta\"][\"genotype\"] for u in s[\"units\"] if \"CS\" in u]\nout = []\nfor W in [1.3, 1.5]:\n    for E in [\"exclude\", \"include\"]:\n        frac = {}\n        for kind in [\"CS\", \"SS\"]:\n            sig = np.zeros(3)\n            for s, u in pcs:\n                tr = s[\"trials\"]; R, L = z.correct_masks(tr, E); r = z.epoch_rates(u[kind], tr, W)\n                for k, ep in enumerate([\"sample\", \"delay\", \"response\"]):\n                    sig[k] += z.selectivity_test(r[ep][R], r[ep][L])[1]\n            for k, ep in enumerate([\"sample\", \"delay\", \"response\"]):\n                frac[f\"{kind} {ep}\"] = round(sig[k] / len(pcs), 4)\n        out.append(dict(W=W, E=E, **frac))\nprint(f\"{len(pcs)} Purkinje cells\"); print(pd.DataFrame(out).to_string(index=False))\n\"\"\", tags=[\"claim:ed9b-few-cs-selective\"])\n\nmd(r\"\"\"\n**Result: reproduced.** The delay-epoch CS fraction is below 5% under every reading (see the table), and in each epoch the CS fraction is below the SS fraction.\n\"\"\")\n\nmd(r\"\"\"\n## fig7c-six-cs-types\n\n> Clustering CS activity profiles gives six Purkinje cell response types.\n\nCS PSTHs in correct control trials without early licks, both trial types pooled, from 0.5 s before pole onset to the end of the response epoch (1.3 s after the cue), z-scored against the baseline (mean and across-trial s.d. of the rate in the 500 ms before pole onset); PCA; k-means (k-means++, 50 starts) on the top six PC scores; silhouette (Euclidean) for 2 to 20 clusters. Readings for the 102 bins: (a) 200 ms bins resampled to 102 points by linear interpolation; (b) 102 equal bins over the span.\n\"\"\")\n\ncode(r\"\"\"\nfrom sklearn.decomposition import PCA\nfrom sklearn.cluster import KMeans\nfrom sklearn.metrics import silhouette_score\nCL = \"fig7c-six-cs-types\"\nSPAN = (-0.5, 3.9)\ndef cs_matrix(reading, trial_sel=\"correct\"):\n    X, keep, dropped = [], [], 0\n    for i, (s, u) in enumerate(pcs):\n        tr = s[\"trials\"]; R, L = z.correct_masks(tr, \"exclude\")\n        c = z.control_mask(tr) & ~tr.LickEarly.values\n        m = (R | L) if trial_sel == \"correct\" else (c & (tr.ErrR | tr.ErrL).values)\n        std_t = m & np.isclose(tr.PoleOutTime - tr.PoleInTime, 1.3) & np.isclose(tr.CueTime - tr.PoleOutTime, 1.3)\n        if std_t.sum() < 1:\n            dropped += 1; continue\n        pin = tr.PoleInTime.values\n        base = z.counts_in(u[\"CS\"], len(tr), pin - 0.5, pin)[std_t] / 0.5\n        mu, sd = base.mean(), base.std(ddof=1) if std_t.sum() > 1 else np.nan\n        if trial_sel == \"correct\":\n            if not np.isfinite(sd) or sd == 0:\n                dropped += 1; continue\n            norm = (mu, sd)\n        else:\n            norm = cs_norm[i]\n        if reading == \"a\":\n            b, e = z.binned(u[\"CS\"], len(tr), pin, SPAN[0], SPAN[1], bin=0.2)\n            ctr = e[:-1] + 0.1; y = b[std_t].mean(0) / 0.2\n            y = np.interp(np.linspace(ctr[0], ctr[-1], 102), ctr, y)\n        else:\n            w = (SPAN[1] - SPAN[0]) / 102\n            b, e = z.binned(u[\"CS\"], len(tr), pin, SPAN[0], SPAN[0] + 102 * w - 1e-9, bin=w)\n            y = b[std_t][:, :102].mean(0) / w\n        if trial_sel == \"correct\":\n            cs_norm[i] = norm\n        X.append((y - norm[0]) / norm[1]); keep.append(i)\n    return np.array(X), keep, dropped\ncs_norm = {}\ndef cluster_scores(X, sd, ks=range(2, 21)):\n    P6 = PCA(6).fit_transform(X)\n    sc = {k: silhouette_score(P6, KMeans(k, n_init=50, random_state=sd).fit_predict(P6)) for k in ks}\n    return P6, sc\nclus = {}\nfor reading in [\"a\", \"b\"]:\n    X, keep, dropped = cs_matrix(reading)\n    P6, sc = cluster_scores(X, seed(CL))\n    best = max(sc, key=sc.get)\n    clus[reading] = (X, keep, P6)\n    print(f\"reading ({reading}): {len(X)} cells x {X.shape[1]} bins, {dropped} dropped (no baseline variance or no standard trials); best k = {best}, \"\n          f\"silhouette at 6 = {sc[6]:.3f}, best = {sc[best]:.3f}\")\n    print(\"   \", {k: round(v, 3) for k, v in sc.items()})\nfor off in SEED_OFFSETS[1:]:\n    sc = cluster_scores(clus[\"a\"][0], seed(CL) + off)[1]\n    print(f\"seed +{off}, reading (a): best k = {max(sc, key=sc.get)}, silhouette at 6 = {sc[6]:.3f}\")\n\"\"\", tags=[\"claim:fig7c-six-cs-types\"])\n\nmd(r\"\"\"\n**Result: not reproduced.** Under neither reading does six clusters give the largest silhouette score, and the score at six is not within 0.02 of the largest (see the printed scores); the largest is at a small number of clusters.\n\nA failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.\n\"\"\")\n\nmd(r\"\"\"\n## fig7c-cs-correct-error-same\n\n> No CS response type differs between correct and error trials.\n\nSix types from k-means with k = 6 on reading (a) of fig7c-six-cs-types (the claim depends on six types; the clustering itself did not prefer six). Per cell, the mean z-scored CS rate in each epoch (sample, delay, response with W 1.3), correct minus error trials (error control trials without early licks, same normalisation); two-tailed t-test against 0 across the cells of a type, Bonferroni over 6 types x 3 epochs.\n\"\"\")\n\ncode(r\"\"\"\nCL = \"fig7c-cs-correct-error-same\"\nXc, keep, P6 = clus[\"a\"]\nlabels = KMeans(6, n_init=50, random_state=seed(CL)).fit_predict(P6)\nXe, keep_e, dropped_e = cs_matrix(\"a\", trial_sel=\"error\")\nlab_e = {i: l for i, l in zip(keep, labels)}\nt_pts = np.linspace(SPAN[0] + 0.1, SPAN[1] - 0.1, 102)\nep_mask = {\"sample\": (t_pts >= 0) & (t_pts < 1.3), \"delay\": (t_pts >= 1.3) & (t_pts < 2.6), \"response\": (t_pts >= 2.6) & (t_pts < 3.9)}\nrowc = {i: x for i, x in zip(keep, Xc)}\nout = []\nfor k in range(6):\n    cells = [i for j, i in enumerate(keep_e) if lab_e.get(i) == k]\n    for ep, m in ep_mask.items():\n        d = np.array([rowc[i][m].mean() - Xe[j][m].mean() for j, i in enumerate(keep_e) if lab_e.get(i) == k])\n        p = stats.ttest_1samp(d, 0).pvalue if len(d) > 1 else np.nan\n        out.append(dict(type=k + 1, epoch=ep, n=len(d), mean_diff=round(d.mean(), 3) if len(d) else np.nan, p=p, p_bonf=min(p * 18, 1) if np.isfinite(p) else np.nan))\nO = pd.DataFrame(out)\nprint(\"cells per type:\", np.bincount(labels).tolist(), \"| cells with error trials:\", len(keep_e), \"| without:\", dropped_e)\nprint(O.to_string(index=False))\nprint(\"type x epoch tests with Bonferroni P < 0.05:\", O[O.p_bonf < 0.05][[\"type\", \"epoch\"]].values.tolist())\nfor off in SEED_OFFSETS[1:]:\n    lb = KMeans(6, n_init=50, random_state=seed(CL) + off).fit_predict(P6); le = {i: l for i, l in zip(keep, lb)}\n    n_sig = 0\n    for k in range(6):\n        for ep, m in ep_mask.items():\n            d = np.array([rowc[i][m].mean() - Xe[j][m].mean() for j, i in enumerate(keep_e) if le.get(i) == k])\n            n_sig += len(d) > 1 and stats.ttest_1samp(d, 0).pvalue * 18 < 0.05\n    print(f\"seed +{off}: significant type x epoch tests: {n_sig}\")\n\"\"\", tags=[\"claim:fig7c-cs-correct-error-same\"])\n\nmd(r\"\"\"\n**Result: see the printed tests.** The outcome is set by the number of type and epoch tests with Bonferroni P < 0.05, printed above.\n\"\"\")\n\nmd(r\"\"\"\n## fig5c-cerebellar-selectivity-abolished\n\n> A transient perturbation of Purkinje cells in conjunction regions early in the delay persistently abolishes delay selectivity of the recorded cerebellar neurons (88 neurons).\n\nIn the task files with photostimulation, the photostimulated spot and the recording site are the same in every file. A trial's photostimulation epoch is read from the laser trace (power above 0.05 at 0.1 s after the sample or delay onset). Selectivity uses correct and error trials by instructed type, GoodTrials, early licks excluded (Methods, Selectivity, paragraph 2). Cells with significant delay selectivity (t-test, P < 0.01) on (a) control trials or (b) all trials, and more than 3 trials of each type in control, sample-stimulation and delay-stimulation conditions. Preference (a) from 15 + 15 control trials, selectivity on the rest of the control trials and on the photostimulation trials; (b) from all control trials, selectivity on all of them. Late delay: 1.8 s to the cue (after the photostimulus).\n\nRegion: the dataset has no unit positions. Readings of which recordings are in conjunction regions, by recording site from lambda (Methods, Electrophysiology, gives the craniotomy coordinates of each lobule): (i) all photostimulation recordings; (ii) sites 2 to 3 mm lateral (simplex, Crus 1 and Crus 2 at or medial to the Methods' medial-lateral split) and the lobule VII site (4.1 mm posterior, 0.5 mm lateral, shared with VIII and IX).\n\"\"\")\n\ncode(r\"\"\"\nCL = \"fig5c-cerebellar-selectivity-abolished\"\ndef fig5(rng, incl, pref_mode, site):\n    rows = []\n    for s in S:\n        m = s[\"meta\"]; tr = s[\"trials\"]\n        if \"Pcp2\" not in m[\"genotype\"] or not tr.StimTrials.any():\n            continue\n        post, lat = -m[\"stim_xy\"][0], -m[\"stim_xy\"][1]\n        if site == \"ii\" and not ((2.0 <= lat <= 3.0) or (post == 4.1 and lat == 0.5)):\n            continue\n        good = tr.GoodTrials.values & ~tr.LickEarly.values\n        Rt = (tr.HitR | tr.ErrR).values & good; Lt = (tr.HitL | tr.ErrL).values & good\n        ctrl = tr.PhotostimulationType.values == 0\n        dstim = tr.StimTrials.values & (tr.laser_delay.values > 0.05)\n        sstim = tr.StimTrials.values & (tr.laser_sample.values > 0.05) & ~dstim\n        cond = {\"control\": ctrl, \"sample\": sstim, \"delay\": dstim}\n        if min((c & Rt).sum() for c in cond.values()) <= 3 or min((c & Lt).sum() for c in cond.values()) <= 3:\n            continue\n        eb = z.epoch_bounds(tr, 1.3)\n        for u in s[\"units\"]:\n            a, b = eb[\"delay\"]; dl = z.counts_in(u[\"SS\"], len(tr), a, b)\n            base_sel = ctrl if incl == \"a\" else (ctrl | sstim | dstim)\n            if not z.selectivity_test(dl[base_sel & Rt], dl[base_sel & Lt])[1]:\n                continue\n            late = z.counts_in(u[\"SS\"], len(tr), tr.PoleInTime.values + 1.8, tr.CueTime.values) / (tr.CueTime.values - tr.PoleInTime.values - 1.8)\n            ir, il = np.where(ctrl & Rt)[0], np.where(ctrl & Lt)[0]\n            if pref_mode == \"a\":\n                sp = z.split_15(rng, ir, il)\n                if sp is None:\n                    continue\n                pr, pl, cr, cl_ = sp\n                pref = 1 if dl[pr].mean() >= dl[pl].mean() else -1\n            else:\n                cr, cl_ = ir, il\n                pref = 1 if dl[ir].mean() >= dl[il].mean() else -1\n            row = dict(path=m[\"path\"], unit=u[\"unit\"], control=pref * (late[cr].mean() - late[cl_].mean()))\n            for k in [\"sample\", \"delay\"]:\n                row[k] = pref * (late[cond[k] & Rt].mean() - late[cond[k] & Lt].mean())\n            rows.append(row)\n    return pd.DataFrame(rows)\ndef judge(D):\n    p0 = stats.ttest_1samp(D.delay, 0).pvalue; pc = stats.ttest_rel(D.delay, D.control).pvalue\n    abolished = (D.delay.mean() <= 0 or p0 >= 0.05) or (D.delay.mean() < 0.25 * D.control.mean())\n    return dict(n=len(D), control=round(D.control.mean(), 2), sample_stim=round(D[\"sample\"].mean(), 2), delay_stim=round(D.delay.mean(), 2),\n                p_delay_vs_0=p0, p_delay_vs_control=pc, ratio=round(D.delay.mean() / D.control.mean(), 3),\n                reproduced=bool(abolished and pc < 0.05 and D.delay.mean() < D.control.mean()))\nout = []\nfor site in [\"i\", \"ii\"]:\n    for incl in [\"a\", \"b\"]:\n        for pm in [\"a\", \"b\"]:\n            D = fig5(np.random.default_rng(seed(CL)), incl, pm, site)\n            out.append(dict(site=site, inclusion=incl, preference=pm, **judge(D)))\nF5 = pd.DataFrame(out); print(F5.to_string(index=False)); print(\"expected n 88 +/- 8.8\")\nprint(\"five seeds, site (i), inclusion (a), preference (a):\")\nfor off in SEED_OFFSETS:\n    print(off, judge(fig5(np.random.default_rng(seed(CL) + off), \"a\", \"a\", \"i\")))\nD = fig5(np.random.default_rng(seed(CL)), \"a\", \"a\", \"i\")\nprint(\"cells by mouse:\", D.path.str.split(\"/\").str[0].value_counts().to_dict())\n\"\"\", tags=[\"claim:fig5c-cerebellar-selectivity-abolished\"])\n\nmd(r\"\"\"\n**Result: see the printed table.** The outcome follows the `reproduced` column under the readings, and the count of cells against 88.\n\"\"\")\n\nmd(r\"\"\"\n## Summary\n\"\"\")\n\nnb = nbf.v4.new_notebook()\nnb.cells = cells\nnb.metadata[\"kernelspec\"] = {\"name\": \"python3\", \"display_name\": \"Python 3\", \"language\": \"python\"}\nnbf.write(nb, sys.argv[1])\n"
}
```

```
File created successfully at: /tmp/claude-1001/build_nb.py (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd $TMPDIR && uv pip install -q -p dev/bin/python nbformat && cat > devrun.py <<'E'
import sys,pickle,nbformat,time,os
os.environ['MPLBACKEND']='Agg'
sys.path.insert(0,'entries/zhu-2023')
nb=nbformat.read(sys.argv[1],4)
only=sys.argv[2:]  # tags to run (plus setup)
g={}
exec(nb.cells[1].source,g)
g['S']=pickle.load(open('cache.pkl','rb')); g['assets']=g['z'].list_assets()
for c in nb.cells[2:]:
    if c.cell_type!='code' or 'load' in c.metadata.get('tags',[]): continue
    tags=c.metadata.get('tags',[])
    if only and not any(t in only for t in tags) and 'always' not in only: continue
    t=time.time(); print('=====',tags)
    exec(c.source,g)
    print('----- %.0fs'%(time.time()-t))
E
dev/bin/python build_nb.py nb.ipynb && dev/bin/python devrun.py nb.ipynb sanity 2>&1 | tail -60
```

```
000572 0.230826.0140
===== ['sanity']
files by group, experiment type:
group                           experiment                                        
L7-cre x Ai32 (task)            experimentType: behavior, extracellular                81
                                experimentType: behavior, extracellular, photostim    183
Sim1_KJ18-cre x Ai32 (passive)  experimentType: passive, extracellular, photostim      25

per group: subjects, files, cells (unit numbers), Purkinje cells (with CS), trials, photostim trials
                                subjects  files  cells  pcs  trials   stim
group                                                                     
L7-cre x Ai32 (task)                  36    264   1451  250   91901  11470
Sim1_KJ18-cre x Ai32 (passive)         1     25    265    0    3325   2288

recording location strings: <StringArray>
['Left cerebellar cortex']
Length: 1, dtype: str | photostim location: <StringArray>
['left Cb', 'right ALM']
Length: 2, dtype: str

[... 31 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && dev/bin/python devrun.py nb.ipynb finding-duplicate-files finding-duplicate-unit finding-photostim-description finding-celltype-label finding-laser-scale finding-good-no-outcome finding-no-unit-positions claim:methods-recording-yield claim:methods-expert-performance claim:methods-purkinje-count 2>&1 | grep -v Warning | tail -70; date -u
```

```
000572 0.230826.0140
===== ['finding-duplicate-files']
sub-BAYLORZJP01_obj-1ngjmxp_ecephys+ogen.nwb | sub-BAYLORZJP01_ses-20230120_obj-1ngjmxp_ecephys+ogen.nwb
   spikes 293938 293938 identical: True | trials 122 122 identical: True | session_id b'20230120' b'20230120'
sub-BAYLORZJP01_obj-un9m5p_ecephys+ogen.nwb | sub-BAYLORZJP01_ses-20230120_obj-un9m5p_ecephys+ogen.nwb
   spikes 317353 317353 identical: True | trials 121 121 identical: True | session_id b'20230120' b'20230120'
----- 6s
===== ['finding-duplicate-unit']
unit1SS: 374845 spikes, unit2SS: 374085 spikes; 0.996 of unit1SS spikes within 0.5 ms of a unit2SS spike; cellType: DefinedPC / cellType: DefinedPC
unit1CS: 4138 spikes, unit2CS: 4193 spikes; 0.980 of unit1CS spikes within 0.5 ms of a unit2CS spike; cellType: DefinedPC / cellType: DefinedPC
----- 2s
===== ['finding-photostim-description']
"0"--non-stimulation trials;
"1"--photoinhibition of left ALM; One light spot (diameter 1 mm); Early Delay (start from the onset of delay epoch); 800ms (200ms ramp);
"2"--photoinhibition of right ALM; One light spot (diameter 1 mm); Early Delay (start from the onset of delay epoch); 800ms (200ms ramp);
"3"--photoinhibition of both left and right ALM; Four light spots for each side; Early Delay (start from the onset of delay epoch); 800ms (200ms ramp);
"NaN and others"--discard (stimulation configuration for other purposes, should not analyze)
photostim site: b'left Cb' | b'stimulationMethod: Galvo scanning\nphotostimCoordinates: -3        -0.5\nidentificationMethod: stereotaxic coordinate from lambda'
files with this description: all 289 (checked on load: same text)
----- 1s
[... 22 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/zhu-2023 && python - <<'E'
p='zhu2023.py'; s=open(p).read()
s=s.replace('''    trials = pd.DataFrame({c: tr[c][:] for c in cols})''','''    trials = pd.DataFrame({c: tr[c][:] for c in cols})
    meta["ptype_description"] = tr["PhotostimulationType"].attrs["description"]''')
open(p,'w').write(s)
E
cd $TMPDIR && python3 - <<'E'
s=open('build_nb.py').read()
s=s.replace('print("files with this description: all", len(S), "(checked on load: same text)")',
 'desc = pd.Series([s["meta"]["ptype_description"] for s in S])\nprint("files whose PhotostimulationType description is this text:", int((desc == desc.iloc[0]).sum()), "of", len(S))')
open('build_nb.py','w').write(s)
s=open('devrun.py').read()
s=s.replace("g['assets']=g['z'].list_assets()","g['assets']=g['z'].list_assets()\nimport json\nsv={r['path']:r['ptype_desc'] for r in json.load(open('survey.json'))}\nfor x in g['S']: x['meta']['ptype_description']=sv[x['meta']['path']]")
open('devrun.py','w').write(s)
E
dev/bin/python build_nb.py nb.ipynb && dev/bin/python devrun.py nb.ipynb sanity finding-photostim-description finding-good-no-outcome finding-no-unit-positions claim:methods-recording-yield claim:methods-expert-performance claim:methods-purkinje-count 2>&1 | grep -v Warning | sed -n '/finding-photostim/,$p' | grep -v "^\"" ; date -u
```

```
===== ['finding-photostim-description']
Traceback (most recent call last):
  File "/tmp/claude-1001/devrun.py", line 17, in <module>
    exec(c.source,g)
    ~~~~^^^^^^^^^^^^
  File "<string>", line 3, in <module>
NameError: name 'open_asset' is not defined
Thu Dec 10 23:34:31 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && python3 - <<'E'
s=open('build_nb.py').read()
s=s.replace('''# Two pairs of files of the Sim1 mouse hold the same recording.
import h5py, remfile
def open_asset(path):
    a = [x for x in assets if x["path"] == path][0]
    return h5py.File(remfile.File(z.asset_url(a["asset_id"])), "r")
''','''# Two pairs of files of the Sim1 mouse hold the same recording.
''')
s=s.replace('''SEED_OFFSETS = [0, 1000, 2000, 3000, 4000]
''','''SEED_OFFSETS = [0, 1000, 2000, 3000, 4000]
import h5py, remfile
def open_asset(path):
    a = [x for x in assets if x["path"] == path][0]
    return h5py.File(remfile.File(z.asset_url(a["asset_id"])), "r")
''')
open('build_nb.py','w').write(s)
E
dev/bin/python build_nb.py nb.ipynb && dev/bin/python devrun.py nb.ipynb sanity finding-photostim-description finding-good-no-outcome finding-no-unit-positions claim:methods-recording-yield claim:methods-expert-performance claim:methods-purkinje-count 2>&1 | grep -v Warning | sed -n '/finding-photostim/,$p' | grep -v "^\"" ; date -u
```

```
===== ['finding-photostim-description']
photostim site: b'left Cb' | b'stimulationMethod: Galvo scanning\nphotostimCoordinates: -3        -0.5\nidentificationMethod: stereotaxic coordinate from lambda'
files whose PhotostimulationType description is this text: 289 of 289
----- 1s
===== ['finding-good-no-outcome']
2173 GoodTrials with no outcome flag; 2138 of them have no PoleInTime; 50 files, most in: {'sub-BAYLORNL30/sub-BAYLORNL30_ses-20191010_ecephys+ogen.nwb': 317, 'sub-BAYLORNL30/sub-BAYLORNL30_ses-20191002_ecephys+ogen.nwb': 187, 'sub-BAYLORNL28/sub-BAYLORNL28_ses-20190606_ecephys+ogen.nwb': 154}
----- 0s
===== ['finding-no-unit-positions']
units table columns: ['spike_times', 'trials']
electrodes columns: ['x', 'y', 'z', 'imp', 'location', 'filtering', 'group', 'group_name']
electrode x, y, z (all rows): [(np.float64(-3.0), np.float64(-0.5), np.float64(1200.0))]
electrode group: recordingCoordinates: -3           -0.5           1200
distinct recording coordinates (posterior, lateral from lambda) in task files: 10
----- 2s
===== ['claim:methods-recording-yield']
task cells 1451 (expected 1366 +/- 136.6), mice 36 (36 +/- 3.6)
sessions as mouse and date 261, as files 264 (271 +/- 27.1)
penetrations: (a) files 264, (b) shanks, 2 per file, 528 (542 +/- 54.2)
hemisphere of every task cell: <StringArray>
['Left cerebellar cortex']
[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && dev/bin/python devrun.py nb.ipynb claim:fig2e-selective-counts claim:ed4c-preference-counts claim:fig2e-selectivity-dynamics claim:fig2e-response-collapse claim:ed4fg-ramping 2>&1 | grep -v Warning | tail -80; date -u
```

```
000572 0.230826.0140
===== ['claim:fig2e-selective-counts']
  W    T       E  sample  delay  response  cells  in_tol
1.3  all exclude      27    101       271   1451   False
1.3 rest exclude      27     85       226   1451   False
1.3  all include      30    104       292   1451   False
1.3 rest include      22     90       262   1451   False
1.5  all exclude      27    101       261   1451   False
1.5 rest exclude      27     85       223   1451   False
1.5  all include      30    104       283   1451   False
1.5 rest include      22     90       258   1451   False
expected 42 +/- 4.2, 134 +/- 13.4, 402 +/- 40.2; cells without 16 correct trials of each type (no T b value): 42
T b counts under the five seeds (W 1.3, E exclude): [[27, 85, 226], [28, 90, 220], [21, 83, 229], [28, 88, 229], [26, 90, 225]]
delay-selective cells by mouse (W 1.3, T a, E a): {'BAYLORNL29': 31, 'BAYLORNL45Z': 10, 'BAYLORNL46Z': 7, 'BAYLORNL25': 5, 'BAYLORNL33Z': 5, 'BAYLORNL57Z': 5, 'BAYLORZJA02': 5, 'BAYLORNL54Z': 4, 'BAYLORNL23': 3, 'BAYLORNL53Z': 3, 'BAYLORNL24': 2, 'BAYLORNL27': 2, 'BAYLORNL28': 2, 'BAYLORNL30': 2, 'BAYLORNL47Z': 2, 'BAYLORNL49Z': 2, 'BAYLORNL58Z': 2, 'BAYLORNL59Z': 2, 'BAYLORZJA07': 2, 'BAYLORNL56Z': 1, 'BAYLORZJA01': 1, 'BAYLORZJA04': 1, 'BAYLORZJA06': 1, 'BAYLORZJA08': 1}
----- 90s
===== ['claim:ed4c-preference-counts']
  W    T       E  selective_any  with_pref  right_first  left_first  right_largest  left_largest
1.3  all exclude            330        325          157         168            146           179
1.3 rest exclude            273        273          121         152            110           163
1.3  all include            348        343          162         181            151           192
[... 51 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && dev/bin/python devrun.py nb.ipynb claim:ed9b-few-cs-selective claim:fig7c-six-cs-types claim:fig7c-cs-correct-error-same claim:fig5c-cerebellar-selectivity-abolished 2>&1 | grep -v Warning | tail -80; date -u
```

```
000572 0.230826.0140
===== ['claim:ed9b-few-cs-selective']
250 Purkinje cells
  W       E  CS sample  CS delay  CS response  SS sample  SS delay  SS response
1.3 exclude      0.004     0.052        0.104      0.024     0.100        0.208
1.3 include      0.004     0.052        0.140      0.020     0.088        0.204
1.5 exclude      0.004     0.052        0.112      0.024     0.100        0.192
1.5 include      0.004     0.052        0.128      0.020     0.088        0.184
----- 9s
===== ['claim:fig7c-six-cs-types']
reading (a): 243 cells x 102 bins, 7 dropped (no baseline variance or no standard trials); best k = 2, silhouette at 6 = 0.194, best = 0.915
    {2: 0.915, 3: 0.274, 4: 0.225, 5: 0.232, 6: 0.194, 7: 0.193, 8: 0.18, 9: 0.177, 10: 0.172, 11: 0.172, 12: 0.166, 13: 0.177, 14: 0.177, 15: 0.167, 16: 0.173, 17: 0.172, 18: 0.173, 19: 0.169, 20: 0.175}
reading (b): 243 cells x 102 bins, 7 dropped (no baseline variance or no standard trials); best k = 2, silhouette at 6 = 0.197, best = 0.898
    {2: 0.898, 3: 0.453, 4: 0.164, 5: 0.182, 6: 0.197, 7: 0.203, 8: 0.207, 9: 0.202, 10: 0.174, 11: 0.214, 12: 0.207, 13: 0.206, 14: 0.178, 15: 0.176, 16: 0.174, 17: 0.182, 18: 0.16, 19: 0.163, 20: 0.155}
seed +1000, reading (a): best k = 2, silhouette at 6 = 0.183
seed +2000, reading (a): best k = 2, silhouette at 6 = 0.189
seed +3000, reading (a): best k = 2, silhouette at 6 = 0.184
seed +4000, reading (a): best k = 2, silhouette at 6 = 0.192
----- 6s
===== ['claim:fig7c-cs-correct-error-same']
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && cat > a7.py <<'E'
import sys,pickle,numpy as np,nbformat,os
os.environ['MPLBACKEND']='Agg'
sys.path.insert(0,'entries/zhu-2023')
nb=nbformat.read('nb.ipynb',4); g={}
exec(nb.cells[1].source,g); g['S']=pickle.load(open('cache.pkl','rb'))
src=[c.source for c in nb.cells if 'claim:fig7c-six-cs-types' in c.metadata.get('tags',[])][0]
src=src.split('clus = {}')[0]
exec(src,g)
g['pcs']=[(s, u) for s in g['S'] if "Pcp2" in s["meta"]["genotype"] for u in s["units"] if "CS" in u]
X,keep,dr=g['cs_matrix']('a')
from sklearn.decomposition import PCA; from sklearn.cluster import KMeans
P6=PCA(6).fit_transform(X); l=KMeans(2,n_init=50,random_state=0).fit_predict(P6); print(np.bincount(l))
print('max |z| per cell percentiles', np.percentile(np.abs(X).max(1),[50,90,99,100]))
o=np.argsort(-np.abs(X).max(1))[:5]; print(np.abs(X).max(1)[o])
for i in o[:3]:
    s,u=g['pcs'][keep[i]]; print(s['meta']['path'], u['unit'], len(u['CS'][0]))
E
dev/bin/python a7.py
```

```
000572 0.230826.0140
[242   1]
max |z| per cell percentiles [0.44522292 1.05548803 1.98243726 8.68324711]
[8.68324711 2.33706816 2.14481656 1.75819918 1.73501966]
sub-BAYLORZJC01/sub-BAYLORZJC01_ses-20211207_ecephys+ogen.nwb 2 448
sub-BAYLORNL46Z/sub-BAYLORNL46Z_ses-20200919_ecephys+ogen.nwb 4 2789
sub-BAYLORNL28/sub-BAYLORNL28_ses-20190612_ecephys+ogen.nwb 1 1524
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && python3 - <<'E'
s=open('build_nb.py').read()
s=s.replace('''        else:
            norm = cs_norm[i]''','''        else:
            if i not in cs_norm:
                dropped += 1; continue
            norm = cs_norm[i]''')
s=s.replace('''    print("   ", {k: round(v, 3) for k, v in sc.items()})
''','''    print("   ", {k: round(v, 3) for k, v in sc.items()})
    lb = KMeans(best, n_init=50, random_state=seed(CL)).fit_predict(P6)
    print("    cluster sizes at the best k:", np.bincount(lb).tolist(), "| largest |z| of any cell:", round(float(np.abs(X).max()), 2),
          "| 99th percentile of the per-cell largest |z|:", round(float(np.percentile(np.abs(X).max(1), 99)), 2))
    # variant, not deciding the outcome: without cells whose largest |z| exceeds 5
    ok = np.abs(X).max(1) <= 5
    sc2 = cluster_scores(X[ok], seed(CL))[1]; b2 = max(sc2, key=sc2.get)
    print(f"    variant without {int((~ok).sum())} cell(s) with |z| > 5: best k = {b2}, silhouette at 6 = {sc2[6]:.3f}, best = {sc2[b2]:.3f}")
    print("   ", {k: round(v, 3) for k, v in sc2.items()})
''')
open('build_nb.py','w').write(s)
E
dev/bin/python build_nb.py nb.ipynb && dev/bin/python devrun.py nb.ipynb claim:fig7c-six-cs-types claim:fig7c-cs-correct-error-same claim:fig5c-cerebellar-selectivity-abolished 2>&1 | grep -v Warning | tail -80; date -u
```

```
000572 0.230826.0140
===== ['claim:fig7c-six-cs-types']
Traceback (most recent call last):
  File "/tmp/claude-1001/devrun.py", line 17, in <module>
    exec(c.source,g)
    ~~~~^^^^^^^^^^^^
  File "<string>", line 45, in <module>
  File "<string>", line 8, in cs_matrix
NameError: name 'pcs' is not defined
Thu Dec 10 23:41:56 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && dev/bin/python devrun.py nb.ipynb claim:ed9b-few-cs-selective claim:fig7c-six-cs-types claim:fig7c-cs-correct-error-same claim:fig5c-cerebellar-selectivity-abolished 2>&1 | grep -v Warning | sed -n '/six-cs/,$p'; date -u
```

```
===== ['claim:fig7c-six-cs-types']
reading (a): 243 cells x 102 bins, 7 dropped (no baseline variance or no standard trials); best k = 2, silhouette at 6 = 0.194, best = 0.915
    {2: 0.915, 3: 0.274, 4: 0.225, 5: 0.232, 6: 0.194, 7: 0.193, 8: 0.18, 9: 0.177, 10: 0.172, 11: 0.172, 12: 0.166, 13: 0.177, 14: 0.177, 15: 0.167, 16: 0.173, 17: 0.172, 18: 0.173, 19: 0.169, 20: 0.175}
    cluster sizes at the best k: [242, 1] | largest |z| of any cell: 8.68 | 99th percentile of the per-cell largest |z|: 1.98
    variant without 1 cell(s) with |z| > 5: best k = 2, silhouette at 6 = 0.203, best = 0.269
    {2: 0.269, 3: 0.225, 4: 0.232, 5: 0.185, 6: 0.203, 7: 0.205, 8: 0.178, 9: 0.175, 10: 0.155, 11: 0.164, 12: 0.18, 13: 0.163, 14: 0.173, 15: 0.17, 16: 0.166, 17: 0.171, 18: 0.166, 19: 0.175, 20: 0.186}
reading (b): 243 cells x 102 bins, 7 dropped (no baseline variance or no standard trials); best k = 2, silhouette at 6 = 0.197, best = 0.898
    {2: 0.898, 3: 0.453, 4: 0.164, 5: 0.182, 6: 0.197, 7: 0.203, 8: 0.207, 9: 0.202, 10: 0.174, 11: 0.214, 12: 0.207, 13: 0.206, 14: 0.178, 15: 0.176, 16: 0.174, 17: 0.182, 18: 0.16, 19: 0.163, 20: 0.155}
    cluster sizes at the best k: [242, 1] | largest |z| of any cell: 13.37 | 99th percentile of the per-cell largest |z|: 6.88
    variant without 13 cell(s) with |z| > 5: best k = 2, silhouette at 6 = 0.210, best = 0.362
    {2: 0.362, 3: 0.186, 4: 0.191, 5: 0.204, 6: 0.21, 7: 0.187, 8: 0.194, 9: 0.205, 10: 0.21, 11: 0.179, 12: 0.155, 13: 0.159, 14: 0.185, 15: 0.163, 16: 0.155, 17: 0.138, 18: 0.15, 19: 0.155, 20: 0.153}
seed +1000, reading (a): best k = 2, silhouette at 6 = 0.183
seed +2000, reading (a): best k = 2, silhouette at 6 = 0.189
seed +3000, reading (a): best k = 2, silhouette at 6 = 0.184
seed +4000, reading (a): best k = 2, silhouette at 6 = 0.192
----- 6s
===== ['claim:fig7c-cs-correct-error-same']
cells per type: [65, 1, 108, 6, 38, 25] | cells with error trials: 243 | without: 7
 type    epoch   n  mean_diff        p   p_
[... 45 more lines not kept]
```

**Agent**

Results on the cache are in. Updating the notebook text with the numbers, then the full streamed run.

**Agent calls Bash**

```bash
cd $TMPDIR && python3 - <<'E'
s=open('build_nb.py').read()
def rep(a,b):
    global s
    assert a in s, a[:60]
    s=s.replace(a,b)
rep('''print("\\nfive seeds (T a):")
for off in SEED_OFFSETS:
    p = parts(dynamics(z.unit_epoch_table(S, 1.3, "exclude", np.random.default_rng(seed(CL) + off))))
    print(off, {k: (round(v, 2) if isinstance(v, float) else v) for k, v in p.items()})''','''for Tr in ["all", "rest"]:
    print(f"\\nfive seeds (T {'a' if Tr == 'all' else 'b'}):")
    for off in SEED_OFFSETS:
        p = parts(dynamics(z.unit_epoch_table(S, 1.3, "exclude", np.random.default_rng(seed(CL) + off)), Tr))
        print(off, {k: (round(float(v), 2) if isinstance(v, (float, np.floating)) else bool(v) if isinstance(v, np.bool_) else v) for k, v in p.items()})''')
rep('''            n_sig += len(d) > 1 and stats.ttest_1samp(d, 0).pvalue * 18 < 0.05
    print(f"seed +{off}: significant type x epoch tests: {n_sig}")''','''            if len(d) > 1 and stats.ttest_1samp(d, 0).pvalue * 18 < 0.05:
                n_sig += 1; print(f"   seed +{off}: type of {len(d)} cells, {ep} epoch, mean difference {d.mean():.3f}, Bonferroni P {stats.ttest_1samp(d, 0).pvalue * 18:.4f}")
    print(f"seed +{off}: significant type x epoch tests: {n_sig}")''')
rep('''**Result: partially reproduced.** Under every combination of readings the order sample < delay < response holds, but each count is below the paper's and outside its tolerance (the largest are 30, 104 and 301 against 42, 134 and 402), from 1,451 cells against the paper's 1,366.''',
'''**Result: partially reproduced.** Under every combination of readings the order sample < delay < response holds, but each count is below the paper's and outside its tolerance (the largest are 30, 104 and 292 against 42, 134 and 402), from 1,451 cells against the paper's 1,366. Under reading T b the counts vary little over the five seeds.''')
rep('''**Result: partially reproduced.** Parts (1) and (2) hold under the claim's seed (see `part1` and `part2` above): sample selectivity falls below half its sample-epoch peak by the late delay, and delay selectivity is larger in the last 500 ms of the delay than in the first, peaking in its last 300 ms. Part (3), the clustering in Crus 1/2, simplex and lobule VII, could not be tested, as the dataset has no unit positions; under the criterion, two parts of three make the outcome partial.''',
'''**Result: partially reproduced, under reading T b.** With cells selected on the trials left after the 15 + 15 split (T b), parts (1) and (2) hold under the claim's seed: sample selectivity falls from a peak of 2.32 Hz to 0.47 Hz in the last 500 ms of the delay, and delay selectivity rises from 3.30 to 4.88 Hz over the delay, peaking at 2.475 s, in the last 300 ms. With cells selected on all correct trials (T a) neither part holds under the claim's seed: the late-delay sample selectivity (3.77 Hz) is above half its peak (6.66 Hz), and the delay peak falls at 2.295 s, 5 ms before the last 300 ms; under the other seeds part (1) holds for T a. Part (3), the clustering in Crus 1/2, simplex and lobule VII, could not be tested, as the dataset has no unit positions; under the criterion, two parts of three make the outcome partial.''')
rep('''**Result: partially reproduced.** The two parts that can be tested hold: with delay preference, mean selectivity over the response epoch is below its late-delay value, and more than a quarter of the cells selective in both delay and response invert their preference (see `inverted_frac`); many cells are selective only in the response.''',
'''**Result: partially reproduced.** The two parts that can be tested hold under every reading and seed shown: with delay preference, mean selectivity of the 101 delay-selective cells falls from 6.20 Hz in the last 500 ms of the delay to 0.51 Hz over the response epoch (W 1.3), and 23 of the 49 cells selective in both delay and response (47%) invert their preference; 217 cells are selective only in the response.''')
rep('''**Result: reproduced.** In the table, under each population and test, more than half of the cells ramp and more than half of the ramping cells ramp up.''',
'''**Result: reproduced.** Under each population and test, more than half of the cells ramp (63% to 88%) and more than half of the ramping cells ramp up (60% to 63%).''')
rep('''**Result: reproduced.** The delay-epoch CS fraction is below 5% under every reading (see the table), and in each epoch the CS fraction is below the SS fraction.''',
'''**Result: not reproduced.** The delay-epoch CS fraction is 0.052 (13 of 250 cells) under every reading, just above the 5% bound of the criterion. It is half the SS fraction (0.088 to 0.100), and in each epoch the CS fraction is below the SS fraction.''')
rep('''**Result: not reproduced.** Under neither reading does six clusters give the largest silhouette score, and the score at six is not within 0.02 of the largest (see the printed scores); the largest is at a small number of clusters.''',
'''**Result: not reproduced.** Under both readings the largest silhouette score is at two clusters (0.915 and 0.898), which split off one cell, against 0.194 and 0.197 at six. Without the cells with |z| above 5 the largest is still at two (0.269 and 0.362, against 0.203 and 0.210 at six). The same holds under all five seeds.''')
rep('''**Result: see the printed tests.** The outcome is set by the number of type and epoch tests with Bonferroni P < 0.05, printed above.''',
'''**Result: reproduced.** Under the claim's seed no type differs between correct and error trials in any epoch after Bonferroni correction (smallest corrected P 0.059, a response-epoch difference). Under two of the other four seeds one test, in the response epoch, falls below 0.05. The six types are those of k-means with six clusters, which the clustering itself did not prefer (fig7c-six-cs-types), and one of them holds a single cell.''')
rep('''**Result: see the printed table.** The outcome follows the `reproduced` column under the readings, and the count of cells against 88.''',
'''**Result: partially reproduced, on an assumed reading of the region.** With all photostimulation recordings (site reading i), cells selected on control trials and preference from the 15 + 15 split, late-delay selectivity after delay photostimulation is 1.94 Hz against 6.23 Hz in control (ratio 0.31), not above 0 (P = 0.055) and lower than control (paired P = 0.004), as the criterion requires; the same holds with the site reading ii (2.25 against 5.98 Hz, P = 0.072 and 0.042). Under the other preference and inclusion readings the effect is weaker. The count of cells is 53 (or 39 to 63 under the other readings), outside the tolerance of 88, so the claim holds only in part. Under one of the five seeds (+2000) the delay-photostimulation selectivity is above 0 (P = 0.020).''')
open('build_nb.py','w').write(s)
E
echo done
```

```
done
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && python3 - <<'E'
s=open('build_nb.py').read()
a='''Under the other preference and inclusion readings the effect is weaker.'''
b='''It also holds with cells selected on all trials (1.04 against 5.24 Hz). With preference set and measured on all control trials (preference b) it does not hold under any site or inclusion reading: the delay-photostimulation selectivity stays above 0 (P at most 0.014) at a third or more of control. With site reading ii and inclusion on all trials it does not hold either (P = 0.59 against control).'''
assert a in s; s=s.replace(a,b)
a='''md(r"""
## Summary
""")'''
b='''md(r"""
## Summary

| Claim | Outcome |
|---|---|
| methods-recording-yield | reproduced (assumed: a penetration is a probe shank) |
| methods-expert-performance | reproduced |
| fig2e-selective-counts | partially reproduced |
| ed4c-preference-counts | not reproduced |
| fig2e-selectivity-dynamics | partially reproduced (reading T b) |
| fig2e-response-collapse | partially reproduced |
| ed4fg-ramping | reproduced |
| methods-purkinje-count | partially reproduced |
| ed9b-few-cs-selective | not reproduced |
| fig7c-six-cs-types | not reproduced |
| fig7c-cs-correct-error-same | reproduced (seed-sensitive) |
| fig5c-cerebellar-selectivity-abolished | partially reproduced (assumed region by recording site; seed-sensitive) |
| methods-anatomy-counts, fig1e-alm-input-divergent, ed1h-contralateral-stronger, ed1eg-cre-control-similar, fig1h-output-purkinje, ed3ab-vm-projecting-caudal-fn, ed3fj-dentate-distinct, fig3b-input-output-misaligned, ed2-mouselight-divergent | blocked, data_missing (anatomy) |
| ed2ei-functional-alm-input, ed6a-fraction-conjunction, fig3c-selectivity-conjunction, fig3e-medial-vs-lateral, ed6g-voxel-product, ed7d-dentate-no-localization, fig7b-ss-selectivity, fig7b-cs-no-selectivity, fig7d-cs-types-not-localized | blocked, data_missing (unit positions) |
| ed5-movement-not-explaining | blocked, data_missing (video) |
| fig4a-mapping-counts, fig4c-sample-little-effect, fig4c-delay-spots, fig4c-response-left-bias, ed8cd-reaction-ignore, fig4d-conjunction-strongest, ed8e-side-by-side, ed8f-dentate-misaligned | blocked, data_missing (mapping sessions) |
| fig6b-alm-activity-changes, fig6c-alm-selectivity-conjunction, fig6c-both-alm-hemispheres | blocked, data_missing (ALM recordings) |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

**How the analysis differs from the paper's.** Epochs come from the trial table's markers (PoleInTime, PoleOutTime, CueTime), and only GoodTrials without photostimulation enter the activity map. The paper's code is not public, so the trial selection, the random 15 + 15 split and the response epoch length are readings, all shown. No analysis can use unit regions, as the dataset holds none; the claims that need them are blocked, and parts of others are untested. For Figure 5 the conjunction regions are approximated by the recording site, an assumption. The CS clustering's normalisation (s.d. of the baseline rate across trials) and resampling are choices the paper leaves open.

**What was found about the dataset.** Two files of the Sim1 mouse are deposited twice under different names (finding-duplicate-files). In one task file two Purkinje cell units share almost all their spikes (finding-duplicate-unit). The PhotostimulationType description in every file describes ALM photoinhibition, which none of these experiments is (finding-photostim-description). Units without complex spikes are labelled `PCSimpleSpikes`, while the paper says their cell type could not be inferred (finding-celltype-label). The laser power trace, labelled mW, peaks near 0.14 in 51 task files and near 1.7 in 97 (finding-laser-scale). 2,173 GoodTrials have no outcome and, nearly all, no pole times (finding-good-no-outcome). The dataset holds no unit positions in the CCF (finding-no-unit-positions), no anatomy, no video, no ALM recordings and no behaviour-only mapping sessions, and one Sim1 mouse where the paper used two. Checks that passed: the spike and trial clocks agree (selectivity rises at the go cue, not with shifted labels), the epochs are 1.3 s as the paper says (1.2 s delay in the files of one mouse), every unit is in the left cerebellar cortex, and Purkinje cell rates are in the expected range.
""")'''
assert a in s; s=s.replace(a,b)
open('build_nb.py','w').write(s)
E
dev/bin/python build_nb.py entries/zhu-2023/reproduce_zhu_2023.ipynb && date -u
```

```
Thu Dec 10 23:43:32 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cat entries/fouke-2025/README.md; ls schemas; grep -n "python\|runtime" entries/fouke-2025/entry.yaml
```

```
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
| Values from representative trials (Figure 1C, E, F) | Blocked: metadata insufficient |
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/zhu-2023 && cat > entry.yaml <<'E'
schema_version: 1
name: zhu-2023
type: reproduction
title: Activity map of a cortico-cerebellar loop underlying motor planning (Zhu et al. 2023)
description: Tests the findings of Zhu, Hasanbegović, Liu, Gao and Li (2023) that can be tested on
  dandiset 000572, which holds cerebellar recordings from 36 mice during a delayed response task
  and from one mouse during ALM photostimulation. It counts the units and Purkinje cells, measures
  performance, trial-type selectivity in each epoch, ramping, the effect of photostimulation on
  delay selectivity, and complex spike selectivity and response types. The dataset holds no unit
  positions, anatomy, video, ALM recordings or behaviour-only mapping sessions, so the claims on
  regions, connectivity and the optogenetic map are blocked.
license: Apache-2.0
notebooks:
- path: reproduce_zhu_2023.ipynb
  title: Reproducing Zhu et al. (2023) from dandiset 000572
  runtime_minutes: 25
helpers:
- zhu2023.py
related:
- id: dandi:000572/0.230826.0140
  relation: uses_data
- id: doi:10.1038/s41593-023-01453-x
  relation: reproduces
E
printf "h5py\nmatplotlib\nnumpy\npandas\nremfile\nrequests\nscikit-learn\nscipy\n" > requirements.in
cd ../.. && python tools/entry.py lock entries/zhu-2023 2>&1 | tail -5 && python tools/entry.py check entries/zhu-2023 2>&1 | tail -20
```

```
wrote zhu-2023/requirements.lock.txt (Python 3.13, with hashes)
0 error(s)
```

**Agent calls Bash**

```bash
date -u && timeout 6000 python tools/entry.py run entries/zhu-2023 2>&1 | tail -15; date -u
```

```
Thu Dec 10 23:43:53 UTC 2026
Installed kernelspec registry-zhu-2023 in executed/zhu-2023/.venv/share/jupyter/kernels/registry-zhu-2023
pass  reproduce_zhu_2023.ipynb  (1252 s)
Fri Dec 11 00:04:50 UTC 2026
```

**Agent calls Bash**

```bash
cd $TMPDIR && dev/bin/python - <<'E'
import nbformat
nb=nbformat.read('executed/zhu-2023/reproduce_zhu_2023.ipynb',4)
for c in nb.cells:
    if c.cell_type!='code': continue
    tags=c.metadata.get('tags',[])
    txt=''.join(o.get('text','') for o in c.get('outputs',[]) if o.get('output_type')=='stream')
    err=[o for o in c.get('outputs',[]) if o.get('output_type')=='error']
    print('=====',tags, 'ERROR' if err else '')
    print(txt[:2500])
E
```

```
===== [] 
000572 0.230826.0140

===== ['load'] 
289 files loaded in 768 s; peak memory 1.9 GB

===== ['sanity'] 
files by group, experiment type:
group                           experiment                                        
L7-cre x Ai32 (task)            experimentType: behavior, extracellular                81
                                experimentType: behavior, extracellular, photostim    183
Sim1_KJ18-cre x Ai32 (passive)  experimentType: passive, extracellular, photostim      25

per group: subjects, files, cells (unit numbers), Purkinje cells (with CS), trials, photostim trials
                                subjects  files  cells  pcs  trials   stim
group                                                                     
L7-cre x Ai32 (task)                  36    264   1451  250   91901  11470
Sim1_KJ18-cre x Ai32 (passive)         1     25    265    0    3325   2288

recording location strings: <StringArray>
[... 244 more lines not kept]
```

**Agent**

The full run passed in 21 min (1,252 s) and matches the dev results. Writing the attempt record now.

**Agent calls Bash**

```bash
sed -n '/^findings/,$p' attempts/fouke-2025-01.yaml | head -60; grep -n "blocked_by" -A3 attempts/fouke-2025-01.yaml | head -12; python -c "
import json;s=json.load(open('schemas/attempt.schema.json'));print(s.get('required'));print(list(s['properties']));
o=s['\$defs'] if '\$defs' in s else s.get('definitions');print(list(o))"
```

```
Exit code 1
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
[... 60 more lines not kept]
```

**Agent calls Bash**

```bash
python -c "
import json;s=json.load(open('schemas/attempt.schema.json'))
o=s['properties']['outcomes']['items'];print(json.dumps(o,indent=0)[:2500])
f=s['properties']['findings']['items'];print(json.dumps(f,indent=0)[:2500])
print(json.dumps(s['properties']['provenance'],indent=0)[:1500])"
```

```
{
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
"not_reproduced",
"blocked"
],
"description": "Describes the result, not the method: whether the effect the claim states was found. Differences in method from the paper go in `deviations`."
[... 234 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && python3 - <<'E'
s=open('build_nb.py').read()
def rep(a,b):
    global s
    assert a in s, a[:70]; s=s.replace(a,b)
rep('def cs_matrix(reading, trial_sel="correct"):','def cs_matrix(reading, trial_sel="correct", norm_mode="trials"):')
rep('''        mu, sd = base.mean(), base.std(ddof=1) if std_t.sum() > 1 else np.nan''','''        mu, sd = base.mean(), base.std(ddof=1) if std_t.sum() > 1 else np.nan
        if norm_mode == "bins":
            bb, _ = z.binned(u["CS"], len(tr), pin, -0.5, 0.0)
            sd = (bb[std_t].mean(0) / z.BIN).std(ddof=1)''')
rep('''            if i not in cs_norm:
                dropped += 1; continue
            norm = cs_norm[i]''','''            if (norm_mode, i) not in cs_norm:
                dropped += 1; continue
            norm = cs_norm[(norm_mode, i)]''')
rep('''        if trial_sel == "correct":
            cs_norm[i] = norm''','''        if trial_sel == "correct":
            cs_norm[(norm_mode, i)] = norm''')
rep('''clus = {}
for reading in ["a", "b"]:
    X, keep, dropped = cs_matrix(reading)''','''clus = {}
for reading, nm in [("a", "trials"), ("b", "trials"), ("a", "bins"), ("b", "bins")]:
    X, keep, dropped = cs_matrix(reading, norm_mode=nm)''')
rep('''    clus[reading] = (X, keep, P6)
    print(f"reading ({reading}):''','''    clus[(reading, nm)] = (X, keep, P6)
    print(f"reading ({reading}), baseline s.d. across {nm}:''')
rep('''    sc = cluster_scores(clus["a"][0], seed(CL) + off)[1]''','''    sc = cluster_scores(clus[("a", "trials")][0], seed(CL) + off)[1]''')
rep('''Xc, keep, P6 = clus["a"]''','''Xc, keep, P6 = clus[("a", "trials")]''')
rep('''z-scored against the baseline (mean and across-trial s.d. of the rate in the 500 ms before pole onset); PCA''','''z-scored against the baseline (the mean rate in the 500 ms before pole onset, and its s.d. either across trials or across the 10 ms bins of the trial-averaged baseline; the Methods do not say which); PCA''')
rep('''**Result: not reproduced.** Under both readings the largest silhouette score is at two clusters (0.915 and 0.898), which split off one cell, against 0.194 and 0.197 at six. Without the cells with |z| above 5 the largest is still at two (0.269 and 0.362, against 0.203 and 0.210 at six). The same holds under all five seeds.''','''**Result: not reproduced.** With the across-trial baseline s.d., under both readings of the bins the largest silhouette score is at two clusters (0.915 and 0.898), which split off one cell, against 0.194 and 0.197 at six; without the cells with |z| above 5 the largest is still at two (0.269 and 0.362, against 0.203 and 0.210 at six), and the same holds under all five seeds. With the s.d. across baseline bins, the best number of clusters and the score at six are printed above; six is not the best there either.''')
open('build_nb.py','w').write(s)
E
dev/bin/python build_nb.py nb.ipynb && dev/bin/python devrun.py nb.ipynb claim:ed9b-few-cs-selective claim:fig7c-six-cs-types claim:fig7c-cs-correct-error-same 2>&1 | grep -v Warning | sed -n '/six-cs/,/correct-error/p'
```

```
===== ['claim:fig7c-six-cs-types']
reading (a), baseline s.d. across trials: 243 cells x 102 bins, 7 dropped (no baseline variance or no standard trials); best k = 2, silhouette at 6 = 0.194, best = 0.915
    {2: 0.915, 3: 0.274, 4: 0.225, 5: 0.232, 6: 0.194, 7: 0.193, 8: 0.18, 9: 0.177, 10: 0.172, 11: 0.172, 12: 0.166, 13: 0.177, 14: 0.177, 15: 0.167, 16: 0.173, 17: 0.172, 18: 0.173, 19: 0.169, 20: 0.175}
    cluster sizes at the best k: [242, 1] | largest |z| of any cell: 8.68 | 99th percentile of the per-cell largest |z|: 1.98
    variant without 1 cell(s) with |z| > 5: best k = 2, silhouette at 6 = 0.203, best = 0.269
    {2: 0.269, 3: 0.225, 4: 0.232, 5: 0.185, 6: 0.203, 7: 0.205, 8: 0.178, 9: 0.175, 10: 0.155, 11: 0.164, 12: 0.18, 13: 0.163, 14: 0.173, 15: 0.17, 16: 0.166, 17: 0.171, 18: 0.166, 19: 0.175, 20: 0.186}
reading (b), baseline s.d. across trials: 243 cells x 102 bins, 7 dropped (no baseline variance or no standard trials); best k = 2, silhouette at 6 = 0.197, best = 0.898
    {2: 0.898, 3: 0.453, 4: 0.164, 5: 0.182, 6: 0.197, 7: 0.203, 8: 0.207, 9: 0.202, 10: 0.174, 11: 0.214, 12: 0.207, 13: 0.206, 14: 0.178, 15: 0.176, 16: 0.174, 17: 0.182, 18: 0.16, 19: 0.163, 20: 0.155}
    cluster sizes at the best k: [242, 1] | largest |z| of any cell: 13.37 | 99th percentile of the per-cell largest |z|: 6.88
    variant without 13 cell(s) with |z| > 5: best k = 2, silhouette at 6 = 0.210, best = 0.362
    {2: 0.362, 3: 0.186, 4: 0.191, 5: 0.204, 6: 0.21, 7: 0.187, 8: 0.194, 9: 0.205, 10: 0.21, 11: 0.179, 12: 0.155, 13: 0.159, 14: 0.185, 15: 0.163, 16: 0.155, 17: 0.138, 18: 0.15, 19: 0.155, 20: 0.153}
reading (a), baseline s.d. across bins: 243 cells x 102 bins, 7 dropped (no baseline variance or no standard trials); best k = 2, silhouette at 6 = 0.214, best = 0.932
    {2: 0.932, 3: 0.269, 4: 0.225, 5: 0.229, 6: 0.214, 7: 0.175, 8: 0.196, 9: 0.202, 10: 0.192, 11: 0.189, 12: 0.164, 13: 0.178, 14: 0.165, 15: 0.17, 16: 0.164, 17: 0.174, 18: 0.165, 19: 0.165, 20: 
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && python3 - <<'E'
s=open('build_nb.py').read()
a='''With the s.d. across baseline bins, the best number of clusters and the score at six are printed above; six is not the best there either.'''
b='''With the s.d. across baseline bins the largest is again at two (0.932 and 0.920, one cell split off) against 0.214 and 0.224 at six; without the cells with |z| above 5 it is at two (0.270) and at five (0.216), against 0.179 and 0.169 at six.'''
assert a in s; s=s.replace(a,b); open('build_nb.py','w').write(s)
E
dev/bin/python build_nb.py entries/zhu-2023/reproduce_zhu_2023.ipynb && date -u && timeout 6000 python tools/entry.py run entries/zhu-2023 2>&1 | tail -3; date -u
```

```
Fri Dec 11 00:05:59 UTC 2026
python: can't open file '/tmp/claude-1001/tools/entry.py': [Errno 2] No such file or directory
Fri Dec 11 00:06:00 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
timeout 6000 python tools/entry.py run entries/zhu-2023 2>&1 | tail -3; date -u
```

```
Installed kernelspec registry-zhu-2023 in executed/zhu-2023/.venv/share/jupyter/kernels/registry-zhu-2023
pass  reproduce_zhu_2023.ipynb  (1284 s)
Fri Dec 11 00:27:31 UTC 2026
```

**Agent calls Bash**

```bash
cd $TMPDIR && dev/bin/python - <<'E'
import nbformat
nb=nbformat.read('executed/zhu-2023/reproduce_zhu_2023.ipynb',4)
for c in nb.cells:
    tags=c.metadata.get('tags',[])
    if c.cell_type=='code' and any(t in tags for t in ['claim:fig7c-six-cs-types','claim:fig7c-cs-correct-error-same','claim:fig5c-cerebellar-selectivity-abolished','load']):
        txt=''.join(o.get('text','') for o in c.get('outputs',[]) if o.get('output_type')=='stream')
        print(tags); print('\n'.join(l for l in txt.split('\n') if 'best k' in l or 'seed' in l or 'Bonferroni' in l or 'loaded' in l or l.startswith('   i ') ))
E
```

```
['load']
289 files loaded in 789 s; peak memory 1.9 GB
['claim:fig7c-six-cs-types']
reading (a), baseline s.d. across trials: 243 cells x 102 bins, 7 dropped (no baseline variance or no standard trials); best k = 2, silhouette at 6 = 0.194, best = 0.915
    cluster sizes at the best k: [242, 1] | largest |z| of any cell: 8.68 | 99th percentile of the per-cell largest |z|: 1.98
    variant without 1 cell(s) with |z| > 5: best k = 2, silhouette at 6 = 0.203, best = 0.269
reading (b), baseline s.d. across trials: 243 cells x 102 bins, 7 dropped (no baseline variance or no standard trials); best k = 2, silhouette at 6 = 0.197, best = 0.898
    cluster sizes at the best k: [242, 1] | largest |z| of any cell: 13.37 | 99th percentile of the per-cell largest |z|: 6.88
    variant without 13 cell(s) with |z| > 5: best k = 2, silhouette at 6 = 0.210, best = 0.362
reading (a), baseline s.d. across bins: 243 cells x 102 bins, 7 dropped (no baseline variance or no standard trials); best k = 2, silhouette at 6 = 0.214, best = 0.932
    cluster sizes at the best k: [242, 1] | largest |z| of any cell: 20.14 | 99th percentile of the per-cell largest |z|: 3.46
    variant without 1 cell(s) with |z| > 5: best k = 2, silhouette at 6 = 0.179, best = 0.270
reading (b), baseline s.d. across bins: 243 cells x 102 bins, 7 dropped (no baseline variance or no standard trials); best k = 2, silhouette at 6 = 0.224, best = 0.920
    cluster sizes at the best k: [242, 1] | largest |z| of any cell: 31.0 | 99th percentile of the per-cell largest |z|: 14.58
    variant without 32 cell(s) with |z| > 5: best k = 5, silhouette at 6 = 0.169, best = 0.216
seed +1000, reading (a): best k = 2, silhouette at 6 = 0.183
seed +2000, reading (a): best k = 2, silhouette at 6 = 0.189
seed +3000, reading (a): best k = 2, silhouette at 6 = 0.184
seed +4000, reading (a): best k = 2, silhouette at 6 = 0.192
['claim:fig7c-cs-correct-error-same']
[... 14 more lines not kept]
```

**Agent**

Rerun passed (21 min), outputs stable. Writing README and the attempt record.

**Agent calls Write**

```json
{
 "file_path": "entries/zhu-2023/README.md",
 "content": "# Zhu, Hasanbegović, Liu, Gao & Li (2023) from dandiset 000572\n\nTests the findings of [Zhu et al. (2023)](https://doi.org/10.1038/s41593-023-01453-x) that can be\ntested on [DANDI:000572](https://dandiarchive.org/dandiset/000572/0.230826.0140), which holds\ncerebellar recordings from 36 L7-cre x Ai32 mice during a delayed response task (264 files) and\nfrom one Sim1_KJ18-cre x Ai32 mouse during ALM photostimulation (25 files). It holds no unit\npositions in the Allen CCF, no anatomy, no video, no ALM recordings and no behaviour-only\noptogenetic mapping sessions, so most of the paper's findings on regions, connectivity and the\noptogenetic map cannot be tested.\n\n| Claim | Outcome |\n|---|---|\n| 1,366 units from 36 mice, 271 sessions, 542 penetrations | Reproduced (assumed: a penetration is a probe shank) |\n| Expert performance, 78.55% ± 6.83% | Reproduced |\n| 42, 134 and 402 selective neurons in sample, delay and response | Partially reproduced |\n| 248 'lick right' and 289 'lick left' preferring neurons | Not reproduced |\n| Sample selectivity fades, delay selectivity ramps up | Partially reproduced |\n| Preparatory activity collapses at the response | Partially reproduced |\n| Most delay-selective neurons ramp, most ramp up | Reproduced |\n| 244 identified Purkinje cells | Partially reproduced |\n| Few Purkinje cells are CS-selective | Not reproduced |\n| Six CS response types | Not reproduced |\n| CS types do not differ between correct and error trials | Reproduced (seed-sensitive) |\n| Perturbing conjunction regions abolishes cerebellar delay selectivity | Partially reproduced (assumed region by recording site) |\n| Anatomy, MouseLight, region analyses, video, optogenetic map, ALM recordings (27 claims) | Blocked: data missing |\n\nA failure to reproduce here may be a failure of this attempt, not of the paper: see the\nreasoning and the differences from the paper's method.\n\nThe attempt record, with the reasons and the differences from the paper's method, is\n[`attempts/zhu-2023-02.yaml`](../../attempts/zhu-2023-02.yaml). Checks made on the data: counts\nby group, subject, file and cell; the epoch lengths from the trial table; the spike and trial\nclocks (selectivity rises at the go cue and not with shifted labels); the location of every unit;\nspike rates; the photostimulation epochs read from the laser trace.\n\n- `reproduce_zhu_2023.ipynb`: the analysis. It takes about 22 minutes, 13 of them streaming the\n  files.\n- `zhu2023.py`: loading the files (spikes per trial, trial table, laser power at the epoch\n  onsets) and the selectivity measures. Other notebooks on this dandiset can import it.\n"
}
```

```
File created successfully at: entries/zhu-2023/README.md (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd entries/zhu-2023 && sed -i 's/ALM recordings (27 claims)/ALM recordings (30 claims)/' README.md && sed -i 's/runtime_minutes: 25/runtime_minutes: 22/' entry.yaml && grep -c "^- id:" ../../claims/zhu-2023.yaml
```

```
42
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR && cat > $TMPDIR/rec.py <<'PYEOF'
import yaml
NB = "reproduce_zhu_2023.ipynb"
def o(claim, outcome, notes, out=None, **kw):
    d = dict(claim=claim, outcome=outcome)
    if outcome != "blocked":
        d["notebook"] = NB; d["output"] = out or f"claim:{claim}"
    d.update(kw); d["notes"] = notes
    return d
POS = ("The dataset holds no unit positions: the units table has only spike times and trials, and "
       "each file gives one stereotaxic craniotomy coordinate and depth (finding-no-unit-positions). "
       "The paper assigns units to lobules and regions from their CCF coordinates (Methods, "
       "Registration of units to CCF), which are not deposited.")
ANAT = ("The dandiset holds electrophysiology only (289 NWB files of spike times, trials and laser "
        "power); none of the anatomical tracing (AAV1, rabies, annotated terminals and cells) is in it, "
        "and the paper names no other archive for it. The Source Data files at the article page hold "
        "per-figure values, not the annotated data.")
MAP = ("The behaviour-only optogenetic mapping sessions (4 x 4 grid, posterior vermis spot, four-spot "
       "design) are not in the dandiset. Every file holds a recording; the 183 task files with "
       "photostimulation stimulate the recording site itself (Figure 5 experiments), with 10 distinct "
       "sites, not the 16-spot grid on 60% of trials.")
outcomes = [
 o("methods-recording-yield", "reproduced",
   "Task files (L7-cre x Ai32), 1,451 cells (unit numbers per file; unit<k>SS and unit<k>CS are one cell) "
   "from 36 mice, 261 mouse-date sessions in 264 files, all in 'Left cerebellar cortex'. Penetrations, "
   "one per file, are 264, half the paper's 542; counting the probe's two shanks gives 528, within "
   "tolerance. The Sim1 mouse (25 files, 265 cells of which 29 are in two duplicated files) is counted "
   "apart; there are no ALM units.",
   measured=[1451, 36, 261, 528], assumed=True,
   deviations=["A penetration is taken to be one shank of the two-shank probe, so each file counts two. The "
               "paper's 542 penetrations are exactly twice its 271 sessions, and the Methods (Electrophysiology) "
               "describe 2-shank H2 probes; counting files gives 264, outside tolerance. This is an assumption "
               "about a definition the paper does not give.",
               "A session is a mouse and recording date (261); there are 264 files, as three dates have two files."]),
 o("methods-expert-performance", "reproduced",
   "Performance over control GoodTrials without early licks or ignores, (a) pooled per mouse 76.91% "
   "± 7.74% (s.d.), (b) mean of sessions 76.55% ± 7.54% across 36 mice; both within 6.83 of 78.55. "
   "Per-mouse range 59.1% to 93.4%.", measured=76.91,
   deviations=["Only trials marked GoodTrials are used, as the files instruct (\"0 for trials in which mice are not "
               "performing, discard for analyses\")."]),
 o("methods-anatomy-counts", "blocked", ANAT + " The 13 units on the last template section need unit CCF positions, also absent.",
   blocked_by="data_missing"),
 o("fig1e-alm-input-divergent", "blocked", ANAT, blocked_by="data_missing"),
 o("ed1h-contralateral-stronger", "blocked", ANAT, blocked_by="data_missing"),
 o("ed1eg-cre-control-similar", "blocked", ANAT, blocked_by="data_missing"),
 o("ed2-mouselight-divergent", "blocked",
   "The criterion needs the ALM-recipient pons from the paper's two-colour ALM injections (Extended Data "
   "Fig. 2a), which the dandiset does not hold; without it the MouseLight neurons cannot be classified. "
   "The MouseLight query was not run.", blocked_by="data_missing"),
 o("ed2ei-functional-alm-input", "blocked",
   "The Sim1_KJ18-cre recordings are in the dandiset, but from one mouse (BAYLORZJP01, 25 files, 23 "
   "penetrations, 265 cells including two duplicated files) where the paper used two mice and 393 "
   "neurons. The test compares conjunction, input-dominant and output-dominant regions, and " + POS[0].lower() + POS[1:],
   blocked_by="data_missing"),
 o("fig1h-output-purkinje", "blocked", ANAT, blocked_by="data_missing"),
 o("ed3ab-vm-projecting-caudal-fn", "blocked", ANAT, blocked_by="data_missing"),
 o("ed3fj-dentate-distinct", "blocked", ANAT, blocked_by="data_missing"),
 o("fig3b-input-output-misaligned", "blocked", ANAT, blocked_by="data_missing"),
 o("fig2e-selective-counts", "partially_reproduced",
   "Selective cells (t-test, P < 0.01, correct control trials) among 1,451: W 1.3, T a, E a gives 27, "
   "101 and 271; over all eight combinations of W, T and E the counts are 22 to 30, 85 to 104 and 223 "
   "to 292, all outside the tolerances of 42, 134 and 402, and the order sample < delay < response "
   "holds in each. Under T b the five seeds give 21 to 28, 83 to 90 and 220 to 229. 42 cells lack 16 "
   "correct trials of a type. 31 of the 101 delay-selective cells are from one mouse (BAYLORNL29). "
   "Variants not in the criterion (shown while preparing, not in the notebook) also stayed below the "
   "paper's counts.",
   measured=[27, 101, 271],
   deviations=["Epochs are taken from the trial table's markers, sample PoleInTime to PoleOutTime, delay to CueTime "
               "(Methods, Behavior, gives 1.3 s each; the files of one mouse, BAYLORNL33Z, have a 1.2 s delay).",
               "Only GoodTrials without photostimulation enter the activity map; the paper does not say whether "
               "photostimulation trials of the Figure 5 sessions were left out, which is the natural reading.",
               "1,451 cells are tested where the paper reports 1,366; the selection of the paper's units from those "
               "deposited is not documented."]),
 o("ed4c-preference-counts", "not_reproduced",
   "Cells selective in any epoch number 264 to 348 across readings, against the paper's 537. Reading (a), "
   "W 1.3, T a, E a gives 157 'lick right' and 168 'lick left'; over all readings 108 to 162 and 143 to "
   "192, all below the tolerances of 248 and 289. Under the five seeds (a) gives 154 to 159 and 166 to 171. "
   "Both preferences are present in similar numbers. The intermingling by region group could not be "
   "tested: " + POS[0].lower() + POS[1:], measured=[157, 168]),
 o("fig2e-selectivity-dynamics", "partially_reproduced",
   "Under reading T b (cells selected on the trials left after the 15 + 15 split), part (1) holds, "
   "sample selectivity 2.32 Hz at its peak against 0.47 Hz in the last 500 ms of the delay, and part "
   "(2) holds, delay selectivity 3.30 Hz in the first 500 ms and 4.88 Hz in the last 500 ms of the delay "
   "with its peak at 2.475 s; both hold under all five seeds. Under T a, with the claim's seed, neither "
   "holds (late-delay sample selectivity 3.77 Hz against a 6.66 Hz peak; delay peak at 2.295 s, 5 ms "
   "before the last 300 ms); under the other four seeds part (1) holds for T a and part (2) holds once. "
   "Part (3), hotspots in Crus 1/2, simplex and lobule VII, could not be tested: " + POS[0].lower() + POS[1:],
   deviations=["Time courses are aligned to pole onset, so the 1.2 s delay of one mouse's files is misaligned by "
               "0.1 s at the cue; the window means use each trial's own markers.",
               "Part (3) is untested for lack of unit positions; the outcome is partial because two of the three "
               "parts hold, as the criterion has it."]),
 o("fig2e-response-collapse", "partially_reproduced",
   "For the 101 delay-selective cells (W 1.3, T a, E a), selectivity with delay preference is 6.20 Hz "
   "in the last 500 ms of the delay and 0.51 Hz over the response epoch (0.44 Hz with W 1.5; paired "
   "t-test P < 1e-4). 23 of 49 cells selective in both delay and response (47%) invert their "
   "preference (24 of 46 under T b); 217 cells are selective only in the response. Under the five seeds "
   "the response value is 0.22 to 1.18 Hz against 5.92 to 7.47 Hz, and 18 to 24 of 49 invert. The part "
   "on lobules could not be tested: " + POS[0].lower() + POS[1:],
   deviations=["The criterion's third part (response-selective cells in two thirds of the sampled lobules) needs unit "
               "positions; the outcome is partial because the testable parts hold and this one could not be "
               "tested."]),
 o("ed4fg-ramping", "reproduced",
   "Delay-selective cells (101): 81 ramp by the Mann-Whitney reading (80%), 89 by the signed-rank reading "
   "(88%); of these 63% and 62% ramp up. Cells selective in any epoch (330): 63% and 77% ramp, 62% and "
   "60% of them up. The populations come from the test of fig2e-selective-counts, which finds fewer "
   "selective cells than the paper."),
 o("ed5-movement-not-explaining", "blocked",
   "No video is in the dandiset (no acquisition data, no ImageSeries, no external files), so the "
   "autoencoder and GLM cannot be run.", blocked_by="data_missing"),
 o("ed6a-fraction-conjunction", "blocked", POS, blocked_by="data_missing"),
 o("fig3c-selectivity-conjunction", "blocked", POS, blocked_by="data_missing"),
 o("fig3e-medial-vs-lateral", "blocked", POS + " The stereotaxic coordinate of a craniotomy does not give the lobule or sub-lobule of a unit at depth.", blocked_by="data_missing"),
 o("ed6g-voxel-product", "blocked", POS + " The anatomy the voxel input and output come from is not in the dataset either.", blocked_by="data_missing"),
 o("ed7d-dentate-no-localization", "blocked", POS, blocked_by="data_missing"),
 o("fig4a-mapping-counts", "blocked", MAP, blocked_by="data_missing"),
 o("fig4c-sample-little-effect", "blocked", MAP, blocked_by="data_missing"),
 o("fig4c-delay-spots", "blocked", MAP, blocked_by="data_missing"),
 o("fig4c-response-left-bias", "blocked", MAP, blocked_by="data_missing"),
 o("ed8cd-reaction-ignore", "blocked", MAP + " The trial table has no lick times, so reaction times could not be measured in any case.", blocked_by="data_missing"),
 o("fig4d-conjunction-strongest", "blocked", MAP, blocked_by="data_missing"),
 o("ed8e-side-by-side", "blocked", MAP, blocked_by="data_missing"),
 o("ed8f-dentate-misaligned", "blocked", MAP, blocked_by="data_missing"),
 o("fig5c-cerebellar-selectivity-abolished", "partially_reproduced",
   "Photostimulation epochs read from the laser trace: 3,606 sample and 3,455 delay trials in the task "
   "files. With all photostimulation recordings (site reading i), cells selected on control trials and "
   "preference from the 15 + 15 split, 53 cells; late-delay selectivity 1.94 Hz after delay "
   "photostimulation against 6.23 Hz in control (ratio 0.31), not above 0 (P = 0.055), lower than "
   "control (paired P = 0.004). With cells selected on all trials, 63 cells, 1.04 against 5.24 Hz "
   "(P = 0.47 and 0.002). With site reading ii (simplex and Crus sites, lobule VII site), 39 cells, 2.25 "
   "against 5.98 Hz (P = 0.072 and 0.042). With the preference set and measured on all control trials "
   "the criterion fails under every site and inclusion reading (delay-photostimulation selectivity "
   "above 0, P at most 0.014, ratio 0.32 to 0.78). The count, 39 to 63, is outside the tolerance of 88. "
   "Under the five seeds (reading i, a, a) the ratio is 0.09 to 0.37 and the P against 0 is 0.020 to "
   "0.66; seed +2000 fails the criterion. 24 of the 53 cells are from one mouse (BAYLORNL29). Sample "
   "photostimulation also lowers late-delay selectivity (4.57 Hz).",
   measured=53, assumed=True, seed_sensitive=True,
   deviations=["Which recordings are in conjunction regions cannot be read from the dataset, which has no unit "
               "positions. Assumed: the photostimulation recordings are those of Figure 5, whose sites the "
               "Results call conjunction regions (Results, Conjunction regions maintain preparatory activity, "
               "paragraph 1). A second reading keeps only sites 2 to 3 mm lateral and the lobule VII site "
               "(Methods, Electrophysiology, craniotomy coordinates); both are shown.",
               "A trial's photostimulation epoch is taken from the laser power 0.1 s after the sample or delay "
               "onset (above 0.05 in the trace's units), as PhotostimulationType only says whether a trial was "
               "stimulated (finding-photostim-description).",
               "Selectivity uses correct and error trials by instructed type, GoodTrials without early licks "
               "(Methods, Selectivity, paragraph 2); late delay from 1.8 s after pole onset to the cue.",
               "The outcome is partial because the effect meets the criterion while the count of cells (53) is "
               "outside the tolerance of 88."]),
 o("fig6b-alm-activity-changes", "blocked", "No ALM recordings are in the dandiset; every file is a cerebellar recording ('Left cerebellar cortex').", blocked_by="data_missing"),
 o("fig6c-alm-selectivity-conjunction", "blocked", "No ALM recordings are in the dandiset; every file is a cerebellar recording.", blocked_by="data_missing"),
 o("fig6c-both-alm-hemispheres", "blocked", "No ALM recordings are in the dandiset; every file is a cerebellar recording.", blocked_by="data_missing"),
 o("methods-purkinje-count", "partially_reproduced",
   "250 cells have both an SS and a CS series (labelled DefinedPC), within the tolerance of 244, in 136 "
   "files from 35 mice; 249 when the duplicated unit (finding-duplicate-unit) is counted once. The "
   "split into conjunction, input-dominant and output-dominant regions (103, 74, 67) could not be "
   "made: " + POS[0].lower() + POS[1:], measured=250),
 o("fig7b-ss-selectivity", "blocked", "The claim is about Purkinje cells in conjunction regions. " + POS, blocked_by="data_missing"),
 o("fig7b-cs-no-selectivity", "blocked", "Depends on fig7b-ss-selectivity, blocked for lack of unit positions.", blocked_by="data_missing"),
 o("ed9b-few-cs-selective", "not_reproduced",
   "Of 250 Purkinje cells, 13 (0.052) are CS-selective in the delay epoch under every reading of W and "
   "E, above the criterion's bound of 5% by half a cell. The SS fraction in the delay is 0.088 to "
   "0.100; CS fractions are 0.004 (sample) and 0.104 to 0.140 (response), each below the SS fraction "
   "of its epoch. No random draw is involved.", measured=0.052),
 o("fig7c-six-cs-types", "not_reproduced",
   "243 of 250 Purkinje cells have a usable baseline (7 dropped). Under both bin readings and both "
   "baseline s.d. readings the largest silhouette is at two clusters (0.898 to 0.932), which split off "
   "one cell, against 0.194 to 0.224 at six. Leaving out cells with |z| above 5 the largest is at two "
   "(three readings) or five (one), against 0.169 to 0.210 at six. The best k is 2 under all five seeds.",
   measured=2, deviations=[
     "The z-score's s.d. is not given (Methods, Clustering of Purkinje cell response types: \"z-scored spike rate "
     "relative to the baseline spike rate before the sample epoch\"); two readings are run, the across-trial s.d. "
     "of the baseline rate and the s.d. across 10 ms bins of the trial-averaged baseline. Neither gives six.",
     "Only correct control trials with the standard 1.3 s epochs are used, so that every PSTH spans the same "
     "task times; span from 0.5 s before pole onset to 1.3 s after the cue (reading W 1.3)."]),
 o("fig7c-cs-correct-error-same", "reproduced",
   "Types from k-means with six clusters on reading (a) (sizes 65, 1, 108, 6, 38, 25). Under the claim's "
   "seed no type and epoch differs between correct and error trials after Bonferroni over 18 tests "
   "(smallest corrected P 0.059, response epoch). Under seeds +3000 and +4000 one response-epoch test "
   "falls below 0.05 (corrected P 0.037 and 0.0027). The clustering itself did not prefer six types "
   "(fig7c-six-cs-types), and the paper's clusters 5 and 6, whose response-epoch differences the "
   "criterion exempts, cannot be matched to these.",
   seed_sensitive=True),
 o("fig7d-cs-types-not-localized", "blocked", POS, blocked_by="data_missing"),
]
findings = [
 dict(kind="metadata_error", severity="critical", notebook=NB, output="finding-duplicate-files",
      statement="Two recordings of the Sim1 mouse BAYLORZJP01 are deposited twice, as sub-BAYLORZJP01_obj-1ngjmxp and "
                "sub-BAYLORZJP01_ses-20230120_obj-1ngjmxp, and as sub-BAYLORZJP01_obj-un9m5p and "
                "sub-BAYLORZJP01_ses-20230120_obj-un9m5p. Each pair has identical spike times (293,938 and 317,353 "
                "spikes) and trial times, and 29 cells are counted twice by anyone who takes every file."),
 dict(kind="metadata_error", severity="critical", notebook=NB, output="finding-duplicate-unit",
      statement="In sub-BAYLORNL46Z_ses-20200930, units 1 and 2 are the same Purkinje cell: 99.6% of unit1SS spikes "
                "(374,845) and 98.0% of unit1CS spikes (4,138) fall within 0.5 ms of a spike of unit2SS and unit2CS. "
                "Both are labelled DefinedPC, so the cell is counted twice."),
 dict(kind="metadata_error", severity="major", notebook=NB, output="finding-photostim-description",
      statement="In all 289 files the description of the PhotostimulationType column describes photoinhibition of "
                "the left, right or both ALM, early delay, 800 ms with a 200 ms ramp. None of these experiments is "
                "ALM photoinhibition: the task files photostimulate Purkinje cells in the left cerebellum for 500 ms "
                "in the sample or the delay epoch, and the Sim1 files excite right ALM. The column holds only 0 and "
                "1, so which epoch was stimulated must be read from the laser trace."),
 dict(kind="metadata_error", severity="major", notebook=NB, output="finding-celltype-label",
      statement="The 1,466 units without complex spikes are labelled cellType PCSimpleSpikes, while the paper says the "
                "cell type of most recorded units could not be inferred (Methods, Spike sorting) and the file's "
                "data_collection says \"Identified PC, others\". Only the 250 DefinedPC units are identified Purkinje "
                "cells."),
 dict(kind="metadata_error", severity="major", notebook=NB, output="finding-laser-scale",
      statement="The laser_power trace is labelled mW, but its peak on photostimulation trials is near 0.14 in 51 task "
                "files and near 1.7 in 97, where the paper gives 0.8 to 1.2 mW average power for all of them. The "
                "scale differs between files and cannot be read off the values."),
 dict(kind="data_missing", severity="major", notebook=NB, output="finding-no-unit-positions",
      statement="No unit has a position in the Allen CCF or a lobule label: the units table holds only spike times "
                "and trials, and each file gives one stereotaxic craniotomy coordinate and a depth for all its "
                "electrodes. Every region analysis of the paper (conjunction, input-dominant and output-dominant "
                "regions; Figures 2e, 3, 7d, Extended Data Figures 2, 5 to 7 and 9) depends on these positions."),
 dict(kind="data_missing", severity="major", notebook=NB, output="sanity",
      statement="The dandiset holds the cerebellar recordings only. The ALM recordings of Figure 6, the behaviour-only "
                "optogenetic mapping sessions of Figure 4 and Extended Data Figure 8, the videos of Extended Data "
                "Figure 5 and the anatomical tracing of Figures 1 and 3 are not in it, and the Sim1 recordings "
                "come from one mouse where the paper reports two."),
 dict(kind="other", about="data", severity="minor", notebook=NB, output="claim:methods-recording-yield",
      statement="The task files hold 1,451 cells in 264 files (261 mouse-date sessions), where the paper reports 1,366 "
                "units in 271 sessions over 542 penetrations. Each file records one penetration (penetrationN), "
                "giving 264, and which deposited units make up the paper's 1,366 is not documented."),
 dict(kind="metadata_error", severity="minor", notebook=NB, output="finding-good-no-outcome",
      statement="2,173 trials marked GoodTrials have no outcome flag (no hit, error, ignore or early lick), and 2,138 "
                "of them have no PoleInTime; they are in 50 files, most in BAYLORNL30 and BAYLORNL28 sessions."),
 dict(kind="other", about="data", severity="minor", notebook=NB, output="sanity",
      statement="In the nine files of BAYLORNL33Z the delay epoch is 1.2 s (cue 1.2 s after PoleOutTime), where the "
                "paper gives 1.3 s; the trial table's CueTime has two columns, undocumented, which agree where both "
                "are set."),
 dict(kind="methods_unavailable",
      statement="How are penetrations counted? The paper reports 542 penetrations for 271 sessions, exactly two per "
                "session, and the dataset has one penetration per file. This attempt assumed that each of the probe's "
                "two shanks counts as a penetration. Could the authors confirm?"),
 dict(kind="methods_unavailable",
      statement="Which recordings and units make up the 88 neurons of Figure 5c, and how were they assigned to "
                "conjunction regions? The dataset has no unit positions, and its photostimulation recordings span 10 "
                "sites, including lobule IV/V and VI sites. This attempt assumed all photostimulation recordings, or "
                "only the simplex, Crus and lobule VII sites, and found 39 to 63 cells. How was the photostimulation "
                "epoch of each trial recorded, given that PhotostimulationType only marks stimulated trials?"),
 dict(kind="methods_unavailable",
      statement="Which units and trials enter the selectivity counts of Figure 2e (42, 134 and 402 of 1,366)? With "
                "the Methods' test on correct trials this attempt finds 22 to 30, 85 to 104 and 223 to 292 of 1,451 "
                "deposited cells, under every reading of the response epoch, the trial split and early licks. Were "
                "photostimulation trials, error trials or a unit selection used differently, and what normalisation "
                "was used for the CS z-scores of Figure 7c?"),
]
rec = dict(
 schema_version=3, id="zhu-2023-02",
 datasets=[dict(archive="dandi", id="000572", version="0.230826.0140", doi="10.48324/dandi.000572/0.230826.0140", relation="primary")],
 paper="doi:10.1038/s41593-023-01453-x", date="2026-12-10", entry="zhu-2023",
 provenance=dict(kind="agent", accountable=dict(name="CatalystNeuro"),
   agent=dict(harness="Claude Code", model="claude-opus-5-5", protocol="pilot-20"),
   runner=dict(platform="GitHub Actions", url="https://github.com/encorescience/encore-registry/actions/runs/48663633157")),
 outcomes=outcomes, findings=findings)
class D(yaml.SafeDumper): pass
def str_rep(d, s):
    return d.represent_scalar("tag:yaml.org,2002:str", s, style='"' if (": " in s or s.startswith(("'", '"')) or "#" in s) else None)
D.add_representer(str, str_rep)
out = yaml.dump(rec, Dumper=D, sort_keys=False, width=100, allow_unicode=True)
open("attempts/zhu-2023-02.yaml", "w").write(out)
print(len(outcomes))
PYEOF
cd  && python $TMPDIR/rec.py && grep -n "datasets\|missing_datasets" papers/datasets/zhu-2023.yaml; python tools/entry.py check entries/zhu-2023 2>&1 | tail -15
```

```
42
1:# The datasets this paper is tested on (docs/paper-first.md).
5:datasets:
0 error(s)
```

**Agent calls Bash**

```bash
cat papers/datasets/zhu-2023.yaml; grep -n -i "rather\|—" attempts/zhu-2023-02.yaml entries/zhu-2023/README.md entries/zhu-2023/zhu2023.py; grep -c "rather\|—" entries/zhu-2023/reproduce_zhu_2023.ipynb; head -30 attempts/zhu-2023-02.yaml
```

```
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.1038/s41593-023-01453-x
title: Activity map of a cortico-cerebellar loop underlying motor planning
datasets:
- archive: dandi
  id: '000572'
  relation: primary
0
schema_version: 3
id: zhu-2023-02
datasets:
- archive: dandi
  id: '000572'
  version: 0.230826.0140
  doi: 10.48324/dandi.000572/0.230826.0140
  relation: primary
paper: doi:10.1038/s41593-023-01453-x
date: '2026-12-10'
entry: zhu-2023
[... 19 more lines not kept]
```

**Agent**

Record written and checks pass. Running the final `all` (entry files changed, so it re-executes).

**Agent calls Bash**

```bash
date -u; timeout 6500 python tools/entry.py all entries/zhu-2023 2>&1 | tail -5; date -u
```

```
Fri Dec 11 00:29:23 UTC 2026
Installed kernelspec registry-zhu-2023 in executed/zhu-2023/.venv/share/jupyter/kernels/registry-zhu-2023
0 error(s)
pass  reproduce_zhu_2023.ipynb  (1274 s)
Fri Dec 11 00:50:50 UTC 2026
```

**Agent calls Bash**

```bash
python tools/entry.py handover entries/zhu-2023 2>&1 | tail -5; ls executed/zhu-2023/handover/; git status --short 2>/dev/null | head; ls entries/zhu-2023
```

```
wrote executed/zhu-2023/handover
reproduce_zhu_2023.ipynb
zhu-2023.yaml
zhu2023.py
README.md
__pycache__
entry.yaml
reproduce_zhu_2023.ipynb
requirements.in
requirements.lock.txt
zhu2023.py
```

**Agent calls Bash**

```bash
rm -rf entries/zhu-2023/__pycache__ && timeout 120 python tools/entry.py run entries/zhu-2023 2>&1 | tail -3
```

```
pass  reproduce_zhu_2023.ipynb  (1274 s, reused)
reused the executed copies of 2026-12-11 00:50 UTC: nothing the run reads has changed since (hash 6c2733ce05bc). Nothing was executed and no environment was built; --fresh runs it again.
```

**Agent**

I finished the attempt on zhu-2023 (DANDI:000572, version 0.230826.0140, the version the paper cites and the only published one). Of the 42 claims, 12 were tested and 30 are blocked because the data are not in the dataset. The entry is at `entries/zhu-2023`, the record is `attempts/zhu-2023-02.yaml`, and the check, the clean run and the handover all passed. I did not look for the earlier attempts and did not come across any of their results.

### 1. Outcome per claim

| Claim | Outcome |
|---|---|
| methods-recording-yield | reproduced; rests on an assumption (each of the probe's two shanks counts as a penetration, giving 528) |
| methods-expert-performance | reproduced (76.9% ± 7.7% against 78.55% ± 6.83%) |
| fig2e-selective-counts | partially reproduced (order holds; 27/101/271 against 42/134/402) |
| ed4c-preference-counts | not reproduced (157 right / 168 left against 248 / 289) |
| fig2e-selectivity-dynamics | partially reproduced (parts 1 and 2 hold under reading T b; part 3 needs unit regions) |
| fig2e-response-collapse | partially reproduced (lobule part untestable) |
| ed4fg-ramping | reproduced |
| methods-purkinje-count | partially reproduced (250 cells; no split by region possible) |
| ed9b-few-cs-selective | not reproduced (13 of 250 = 5.2%, against a 5% bound) |
| fig7c-six-cs-types | not reproduced (best k = 2, one outlier cell; six is never best) |
| fig7c-cs-correct-error-same | reproduced; seed-sensitive (2 of 5 seeds give one significant test) |
| fig5c-cerebellar-selectivity-abolished | partially reproduced; rests on an assumption; seed-sensitive (effect meets the criterion, 53 cells against 88) |
| The other 30 claims (anatomy, MouseLight, unit regions, video, optogenetic map, ALM recordings) | blocked, data_missing |

### 2. Dataset, assumptions and questions

**What the dataset holds.** 264 task files from 36 L7-cre mice (1,451 cells, of which 250 are identified Purkinje cells) and 25 passive files from one Sim1 mouse (the paper used two). It has no CCF positions for units, no anatomy, no video, no ALM recordings and no behaviour-only mapping sessions. The spike and trial clocks agree: selective cells jump from 89 to 264 at the go cue, and stay near the false-positive level with shuffled labels.

**Findings recorded:**
- **Critical:** two Sim1 recordings are deposited twice under different file names (29 cells counted twice).
- **Critical:** in one file, units 1 and 2 are the same Purkinje cell (99.6% of spikes shared).
- **Major:** the PhotostimulationType description in all 289 files describes ALM photoinhibition, which none of these experiments is.
- **Major:** the 1,466 units without complex spikes are labelled `PCSimpleSpikes`, although the paper says their cell type could not be inferred.
- **Major:** the laser power trace is labelled mW but peaks near 0.14 in 51 files and near 1.7 in 97.
- **Major:** no unit positions; the ALM, mapping, video and anatomy data are missing.
- **Minor:** cell, session and penetration counts differ from the paper; 2,173 trials marked GoodTrials have no outcome; one mouse's files have a 1.2 s delay where the paper gives 1.3 s.

**Assumptions:**
- A penetration is one probe shank (the paper's 542 is exactly 2 × 271 sessions).
- For Fig. 5, the photostimulation recordings stand in for the conjunction regions. Two readings were run: all photostimulation sites, or only the simplex, Crus and lobule VII sites.

**Questions for the paper's authors** (recorded as `methods_unavailable` findings):
- How are penetrations counted?
- How were the 88 Fig. 5 neurons selected and assigned to regions, and how was each trial's photostimulation epoch recorded?
- Which units and trials give the Fig. 2e counts, and what normalisation was used for the CS z-scores of Fig. 7c?

**Questions asked of a reader:** none.

### 3. Where the protocol was unclear

1. **Criterion only partly testable.** There is no rule for a criterion with a part the data cannot test (lobules, intermingling). I used `partially_reproduced` when the testable parts held and said so in a deviation.
2. **Missing positions: which block reason.** `data_missing` and `metadata_insufficient` both seemed to fit for unit positions that are absent while the spikes are present. I used `data_missing`.
3. **`measured` for partly testable values.** For a claim with four expected values of which only one is testable (methods-purkinje-count), I recorded a single number.
4. **Severity of a wrong description.** The PhotostimulationType text is wrong, but the laser trace shows the truth, so it is unclear whether it is critical. I rated it major.
5. **Development cache.** To develop on the subset quickly I saved the streamed spikes and trials (not the NWB files) in a temporary directory. Nothing in the entry reads it; the notebook streams everything. You may want to confirm this fits "do not download".
6. **Clean-run stamp.** Removing `__pycache__` after the run did not invalidate the stamp. I confirmed `run` reuses the executed copy.

### 4. Runtime and failures

The notebook takes about 21 min, 13 of them streaming the 289 files, with 1.9 GB peak memory. Nothing failed in the final runs. The session lasted from 22:34 to about 00:52 UTC, well before the 02:49 cut-off.

## End of run

74 turns, 128 minutes, $6.73 at API prices, result: success.
