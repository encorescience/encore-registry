# majumder-2026 · author · run 52227982841

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; ls paper docs entries claims attempts tools; wc docs/*.md README.md claims/majumder-2026.yaml paper/*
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
 "file_path": "claims/majumder-2026.yaml"
}
```

Result: not kept, because it reads the paper's text.

```
1	# Claims for Majumder et al. (2026), "Complementary roles of cell-type-specific plasticity in shaping
2	# neocortical dynamics for learning action timing", Nature Communications,
3	# doi:10.1038/s41467-026-74869-1, tested on DANDI:001848.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-28,
5	# protocol as stated in docs/protocol.md.
6	#
7	# Text read. The version of record, open access, as served by Europe PMC (PMC13473605, JATS
8	# flattened): main text, figure legends, Methods, Data and Code availability; and its Supplementary
9	# Information (41467_2026_74869_MOESM1_ESM.pdf, 40 pages, extracted into the same text file) with
10	# Supplementary Figures 1 to 14 and Supplementary Tables 1 to 3. Pages 8, 17, 19 and 22 to 25 of the
11	# supplement's PDF were rendered to read values printed inside Supplementary Figures 4, 9, 10, 12, 13
12	# and 14; a value taken that way is said to be printed in the panel. The PDF of the main article was
13	# not supplied, so p-values printed only inside main-figure panels (Fig. 3n to 3p left, 5g, 5i to
14	# 5k, 6b to 6d) were not read and are named where they are missing. The Reporting Summary, the Peer
15	# Review file and the Source Data file were not supplied.
16	#
17	# Code read. https://github.com/inagaki-lab/Majumder_et_al at commit b9a84be5 (2026-07-05; the paper
18	# also cites Zenodo doi:10.5281/zenodo.20314082). It holds two MATLAB files only.
19	# Two_attarctors_model.m is the two-attractor model of Fig. 4e to 4h. plotNWBdata.m is an example that
20	# plots one unit of one NWB file of the dandiset. It holds no code for the regression, the modes, the
[... 1564 more lines not kept]
```

**Agent calls Bash**

```bash
cat README.md | head -159; cat docs/archives/dandi.md; ls entries/fouke-2025 questions | head -40; ls papers/ papers/author-notes 2>/dev/null; cat papers/datasets/majumder-2026.yaml; ls questions | grep maj
```

```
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

## Reading the outcomes

An outcome says what one attempt could recover from the data in a dandiset,
[... 214 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in entries/fouke-2025/README.md; cat attempts/fouke-2025-01.yaml; ls -la entries/fouke-2025
```

```
<persisted-output>
Output too large (39.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/23faec79-e2be-477d-aa50-021e554b1628/tool-results/be08ppn7m.txt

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

**Agent calls Bash**

```bash
python - <<'E'
import json,glob
for f in glob.glob('entries/fouke-2025/*.ipynb'):
    n=json.load(open(f)); print(f,n['metadata'],len(n['cells']))
    for c in n['cells'][:14]:
        print('-----',c['cell_type'],c['metadata']); print(''.join(c['source'])[:1800])
    print("=======LAST"); print(''.join(n['cells'][-1]['source']))
E
grep -n "def \|TIMEOUT\|timeout" tools/entry.py | head -80; nproc; free -g; ls ~/work/_temp 2>/dev/null | head
```

```
entries/fouke-2025/reproduce_fouke_2025.ipynb {'kernelspec': {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'}} 59
----- markdown {}
# Reproducing Fouke et al. (2025) from dandiset 001453

**Paper.** Fouke KE, He Z, Loring MD, Naumann EA (2025). Neural circuits underlying divergent
visuomotor strategies of zebrafish and *Danionella cerebrum*. *Current Biology*.
[doi:10.1016/j.cub.2025.04.027](https://doi.org/10.1016/j.cub.2025.04.027). This attempt used the
full text of the accepted author manuscript in PubMed Central (PMC12218792); the version of record
is not open access.

**Dandiset.** [DANDI:001453](https://dandiarchive.org/dandiset/001453/0.250518.1950), version
0.250518.1950. The paper cites no DANDI version (its data statement points to a GitLab repository
that holds code only). This is the only published version. The draft holds the same 37 files
(same blobs and sizes); it differs only in metadata added later (authors, keywords, and a
`relatedResource` link to the paper), none of which the analysis uses.

**What the dandiset holds.** Freely swimming tracking of 25 zebrafish (ZF) and 12 *D. cerebrum*
(DC) larvae during the optomotor protocol of Figure 1 and Figure S1. The two-photon imaging and the
head-fixed tail tracking of Figures 2 to 4 are not in it.

[... 354 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,2480p paper/10.1038-s41467-026-74869-1.txt | grep -n -i "^.*Methods\b\|Data availability\|Code availability" | cut -c1-200 | head -40
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 71,185p paper/10.1038-s41467-026-74869-1.txt; sed -n 307,425p paper/10.1038-s41467-026-74869-1.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/l.py <<'E'
import requests,json
b="https://api.dandiarchive.org/api/dandisets/001848/"
print(json.dumps([ (v['version'],v['created'],v['asset_count'],v['size'],v['status']) for v in requests.get(b+"versions/").json()['results']],indent=0))
for v in requests.get(b+"versions/").json()['results']:
    m=requests.get(b+f"versions/{v['version']}/").json()
    print(v['version'], m.get('name'), m.get('description'), json.dumps(m.get('assetsSummary'))[:1500], m.get('relatedResource'), m.get('doi'))
    a=[];u=b+f"versions/{v['version']}/assets/?page_size=1000"
    while u:
        r=requests.get(u).json(); a+=r['results']; u=r['next']
    json.dump(a,open(f"{__import__('os').environ['TMPDIR']}/assets_{v['version']}.json",'w'))
    print(len(a)); print("\n".join(f"{x['path']} {x['size']/1e6:.0f}" for x in a[:400]))
E
python $TMPDIR/l.py; which uv; uv --version; python -V; python -c "import h5py,remfile,pynwb"; date -u
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/l.py", line 1, in <module>
    import requests,json
ModuleNotFoundError: No module named 'requests'
/opt/hostedtoolcache/Python/3.13.18/x64/bin/uv
uv 0.14.0 (x86_64-unknown-linux-gnu)
Python 3.13.18
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import h5py,remfile,pynwb
ModuleNotFoundError: No module named 'h5py'
Mon Dec 28 05:07:34 UTC 2026
```

**Agent calls Bash**

```bash
cd $TMPDIR && uv venv -q --python 3.13 v && uv pip install -q --python v/bin/python requests h5py remfile numpy scipy pandas matplotlib pynwb numba joblib 2>&1 | tail -3; v/bin/python l.py; echo $TMPDIR
```

**Agent calls Bash**

```bash
cd  sed -n 307,425p paper/10.1038-s41467-026-74869-1.txt | cut -c1-9000 | head -c 29000
```

**Agent calls Bash**

```bash
cd  sed -n 97,141p paper/10.1038-s41467-026-74869-1.txt | head -c 29000
```

**Agent calls Bash**

```bash
cd  sed -n 143,185p paper/10.1038-s41467-026-74869-1.txt | head -c 26000
```

```
[
[
"draft",
"2026-05-20T02:52:04.248493Z",
199,
8062018674,
"Published"
],
[
"0.260705.1606",
"2026-07-05T16:06:28.066506Z",
199,
8062018674,
"Valid"
]
]
draft Complementary Roles of Cell-Type-Specific Plasticity in Shaping Neocortical Dynamics for Learning Action Timing Data collected for/analyzed in Majumder et al (2026). See https://github.com/inagaki-lab/Majumder_et_al for an example code to plot the data. {"species": [{"name": "Mus musculus - House mouse", "schemaKey": "SpeciesType", "identifier": "http://purl.obolibrary.org/obo/NCBITaxon_10090"}], "approach": [{"name": "electrophysiological approach", "schemaKey": "ApproachType"}], "schemaKey": "AssetsSummary", "dataStandard": [{"name": "Neurodata Without Borders (NWB)", "schemaKey": "StandardsType", "identifier": "RRID:SCR_015242"}], "numberOfBytes": 8062018674, "numberOfFiles": 199, "numberOfSubjects": 46, "variableMeasured": ["ElectrodeGroup", "Units"], "measurementTechnique": [{"name": "surgical technique", "schemaKey": "MeasurementTechniqueType"}, {"name": "spike sorting technique", "schemaKey": "MeasurementTechniqueType"}]} [] None
199
sub-MI91/sub-MI91_ses-MI91-03032022-ALM_ecephys+ogen.nwb 54
sub-SM115/sub-SM115_ses-SM115-20220727-ALM_ecephys+ogen.nwb 23
[... 400 more lines not kept]
```

Result: not kept, because it reads the paper's text.

Result: not kept, because it reads the paper's text.

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/o.py <<'E'
import h5py,remfile,json,sys,time,os
A=json.load(open(os.environ['TMPDIR']+'/assets_0.260705.1606.json'))
import requests
def op(a):
    m=f"https://api.dandiarchive.org/api/assets/{a['asset_id']}/download/"
    u=requests.head(m,allow_redirects=True).url
    return h5py.File(remfile.File(u),'r')
if __name__=='__main__':
    a=[x for x in A if sys.argv[1] in x['path']][0]
    t=time.time(); f=op(a); print(a['path'])
    def v(n,o):
        if isinstance(o,h5py.Dataset):
            print(n,o.shape,o.dtype,o.chunks,o.compression, {k:(x if not hasattr(x,'shape') or x.size<5 else '..') for k,x in o.attrs.items() if k in('description','unit','colnames','conversion')}, (o[()] if o.shape==() else o[:4]) if o.dtype!=object or o.size<2000 else '')
        else: print(n,'/', {k:x for k,x in o.attrs.items() if k in('description','colnames','neurodata_type')})
    f.visititems(v); print(time.time()-t)
E
$TMPDIR/v/bin/python $TMPDIR/o.py SM216-20230108
```

**Agent calls Bash**

```bash
cd  sed -n 425,1010p paper/10.1038-s41467-026-74869-1.txt | grep -v '^$' | head -c 29000
```

```
<persisted-output>
Output too large (110.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/23faec79-e2be-477d-aa50-021e554b1628/tool-results/bn1sce2lk.txt

Preview (first 2KB):
sub-SM216/sub-SM216_ses-SM216-20230108-ALM_ecephys+ogen.nwb
acquisition / {}
analysis / {}
file_create_date (1,) object (1,) None {} [b'2026-07-04T19:55:28.588872-04:00']
general / {}
general/devices / {}
general/devices/637 nm laser (Coherent) or 595 nm LED (Thorlabs) / {'neurodata_type': 'Device'}
general/devices/H2 Probe / {'neurodata_type': 'Device'}
general/experiment_description () object None None {} b'PTupper_paAIP2'
general/experimenter (1,) object None None {} [b'Shouvik Majumder']
general/extracellular_ephys / {}
general/extracellular_ephys/H2 Probe / {'description': 'extracellular recording', 'neurodata_type': 'ElectrodeGroup'}
general/extracellular_ephys/electrodes / {'colnames': array(['x', 'y', 'z', 'imp', 'location', 'filtering', 'group',
       'group_name', 'unit_name', 'spike_width', 'ontology', 'cell_type'],
      dtype=object), 'description': 'Esimated location of units; Note it is not the location of channel', 'neurodata_type': 'DynamicTable'}
general/extracellular_ephys/electrodes/cell_type (66,) object None None {'description': 'Putative cell types'} [b'Regular spiking' b'Regular spiking' b'Regular spiking' b'Fast siking']
[... 8 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR; for i in 1 2 3 4 5 6 7 8; do for e in xlsx zip pdf; do curl -s -o /dev/null -m 30 -w "$i $e %{http_code} %{size_download} %{content_type}\n" -r 0-100 "https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-026-74869-1/MediaObjects/41467_2026_74869_MOESM${i}_ESM.$e"; done; done
mkdir -p code; for f in Two_attarctors_model.m plotNWBdata.m; do curl -s -m 30 -o code/$f https://raw.githubusercontent.com/inagaki-lab/Majumder_et_al/b9a84be5/$f; done; wc code/*; cat code/*
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; mkdir -p dl; curl -s -m 60 -o /dev/null -w "epmc %{http_code} %{size_download} %{content_type}\n" "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13473605/supplementaryFiles"
curl -s -m 60 "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13473605/supplementaryFiles" | head -c 400 | xxd | head -5
curl -sI -m 30 "https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-026-74869-1/MediaObjects/41467_2026_74869_MOESM4_ESM.xlsx" | head
curl -s -m 30 -L -o art.html -w "%{http_code} %{size_download}\n" https://www.nature.com/articles/s41467-026-74869-1; grep -o 'MOESM[0-9]*_ESM[^"]*' art.html | sort | uniq -c
curl -s -m 30 -L -o pmc.html -w "%{http_code} %{size_download}\n" https://pmc.ncbi.nlm.nih.gov/articles/PMC13473605/; grep -o '[^"]*MOESM[0-9]*_ESM[^"]*' pmc.html | sort | uniq -c
curl -s -m 30 "https://www.ncbi.nlm.nih.gov/pmc/utils/oa/oa.fcgi?id=PMC13473605"
```

**Agent calls Bash**

```bash
cd  $TMPDIR/v/bin/python - <<'E'
import sys,os; sys.path.insert(0,os.environ['TMPDIR'])
import o,h5py,numpy as np
f=o.op([x for x in o.A if 'SM216-20230108' in x['path']][0])
def v(n,ob):
    if n.startswith('analysis'): 
        return
    if isinstance(ob,h5py.Dataset):
        s=ob[()] if ob.shape==() else ob[:3]
        print(n,ob.shape,ob.dtype,str(ob.attrs.get('description',''))[:300],'|',str(s)[:200])
    elif 'description' in ob.attrs: print(n,'/',ob.attrs['description'],ob.attrs.get('colnames'))
f.visititems(v)
print(list(f['analysis'].items())[:3])
E
```

**Agent calls Bash**

```bash
cd  sed -n 1010,2480p paper/10.1038-s41467-026-74869-1.txt | grep -v '^\s*$' | head -c 28000; sed -n 193,302p paper/10.1038-s41467-026-74869-1.txt | grep -n -i "delay train\|electrophys\|opto-tag\|probe\|no-cue\|answer" | cut -c1-2500
```

Result: the fetched text is not kept.

```
file_create_date (1,) object  | [b'2026-07-04T19:55:28.588872-04:00']
general/experiment_description () object  | b'PTupper_paAIP2'
general/experimenter (1,) object  | [b'Shouvik Majumder']
general/extracellular_ephys/H2 Probe / extracellular recording None
general/extracellular_ephys/electrodes / Esimated location of units; Note it is not the location of channel ['x' 'y' 'z' 'imp' 'location' 'filtering' 'group' 'group_name' 'unit_name'
 'spike_width' 'ontology' 'cell_type']
general/extracellular_ephys/electrodes/cell_type (66,) object Putative cell types | [b'Regular spiking' b'Regular spiking' b'Regular spiking']
general/extracellular_ephys/electrodes/filtering (66,) object Description of hardware filtering. | [b'Sampled at 25 kHz' b'Sampled at 25 kHz' b'Sampled at 25 kHz']
general/extracellular_ephys/electrodes/group (66,) object Reference to the ElectrodeGroup this electrode is a part of. | [<HDF5 object reference> <HDF5 object reference> <HDF5 object reference>]
general/extracellular_ephys/electrodes/group_name (66,) object Name of the ElectrodeGroup this electrode is a part of. | [b'H2 Probe' b'H2 Probe' b'H2 Probe']
general/extracellular_ephys/electrodes/id (66,) int64  | [0 1 2]
general/extracellular_ephys/electrodes/imp (66,) float64 Impedance of the channel. | [0. 0. 0.]
general/extracellular_ephys/electrodes/location (66,) object Esimated location of units. Note it is not the location of channel | [b'ALM' b'ALM' b'ALM']
general/extracellular_ephys/electrodes/ontology (66,) object Ontology in Allen CCF | [b'MOs' b'MOs' b'MOs']
general/extracellular_ephys/electrodes/spike_width (66,) float64 Spike width (ms) | [0.84 0.72 0.88]
general/extracellular_ephys/electrodes/unit_name (66,) float64 Name of the unit | [1. 2. 3.]
general/extracellular_ephys/electrodes/x (66,) float64 estimated x coordinate of the unit in the brain (Anterior from Bregma; mm). | [2.5 2.5 2.5]
general/extracellular_ephys/electrodes/y (66,) float64 estimated y coordinate of the unit in the
[... 62 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR; cat > survey.py <<'E'
import o,h5py,numpy as np,pickle,os,re
from concurrent.futures import ThreadPoolExecutor,ProcessPoolExecutor
def dec(x):
    x=x[()]
    if isinstance(x,np.ndarray): x=x.ravel()[0]
    return x.decode() if isinstance(x,bytes) else x
def one(a):
    try:
        f=o.op(a); r=dict(path=a['path'],size=a['size'])
        for k in ['general/experiment_description','general/stimulus','general/session_id','general/subject/subject_id','general/subject/sex','general/subject/strain','general/subject/date_of_birth','general/subject/genotype','general/virus','general/surgery','general/notes','session_start_time','session_description']:
            if k in f: r[k.split('/')[-1]]=dec(f[k])
        r['ogen']={k:{kk:dec(f['general/optogenetics'][k][kk]) for kk in f['general/optogenetics'][k] if kk!='device'} for k in f.get('general/optogenetics',{})}
        r['top']=[k for k in f]; r['gen']=[k for k in f['general']]
        r['other']={k:list(f[k]) for k in ('acquisition','analysis','processing','stimulus/presentation') if k in f}
        t=f['intervals/trials']; r['trials']={k:t[k][()] for k in t}
        e=f['general/extracellular_ephys/electrodes']; r['el']={k:e[k][()] for k in e if k!='group'}
        u=f['units']; r['ucols']=list(u); r['idx']=u['spike_times_index'][()]; r['uid']=u['id'][()]
        r['nsp']=u['spike_times'].shape[0]; r['ch']=(u['spike_times'].chunks,u['spike_times'].compression)
        return r
    except Exception as ex: return dict(path=a['path'],err=repr(ex))
if __name__=='__main__':
    import time; t=time.time()
    with ProcessPoolExecutor(12) as p: R=list(p.map(one,o.A))
    pickle.dump(R,open('survey.pkl','wb')); print(time.time()-t,[ (r['path'],r['err']) for r in R if 'err' in r])
E
v/bin/python survey.py & 
(timeout 55 curl -s -o dl/epmc.bin -w "epmc %{http_code} %{size_download} %{content_type}\n" "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13473605/supplementaryFiles?includeInlineImage=false") &
(timeout 30 curl -sL -o dl/z.json -w "zen %{http_code}\n" https://zenodo.org/api/records/20314082; head -c 1500 dl/z.json) &
grep -o '<title>[^<]*' pmc.html
wait; date -u
```

Result: the fetched text is not kept.

**Agent**

The metadata survey of all 199 files took 42 s. Next I'm mapping files to the paper's groups and days.

**Agent calls Bash**

```bash
cd $TMPDIR; cat > s2.py <<'E'
import pickle,pandas as pd,numpy as np
R=pickle.load(open('survey.pkl','rb'))
rows=[]
for r in R:
    t=r['trials'];cue=~t['NoCue'].astype(bool)
    e=r['el']; sw=e['spike_width']
    n=len(t['id'])
    fl=t['FirstLick']
    og=list(r['ogen'].values())
    rows.append(dict(sub=r['subject_id'],ses=r['session_id'],date=r['session_start_time'][:10],desc=r.get('experiment_description'),stim=r.get('stimulus'),og=(og[0]['description'][:50] if og else None),lam=og[0]['excitation_lambda'] if og else None,nu=len(r['idx']),pyr=(sw>.5).sum(),fs=(sw<.35).sum(),nt=n,nocue=(~cue).sum(),d0=t['DelayDuration'][0],dmax=np.nanmax(t['DelayDuration']),stimtr=t['StimTrials'].sum(),pst=str(np.unique(t['PhotostimulationType'][~np.isnan(t['PhotostimulationType'])])),good=np.nansum(t['GoodTrials']),nolick=t['NoLick'].sum(),nanfl=np.isnan(fl).sum(),med=np.nanmedian(fl[cue]) if (~np.isnan(fl[cue])).any() else np.nan,ct='/'.join(f"{k.decode()}:{v}" for k,v in zip(*np.unique(e['cell_type'],return_counts=True)))))
d=pd.DataFrame(rows).sort_values(['desc','sub','date'])
pd.set_option('display.width',330,'display.max_columns',50,'display.max_rows',300,'display.max_colwidth',60)
print(d.drop(columns=['ses','stim','og','lam']).to_string())
print(d.groupby(['desc','stim','og','lam'],dropna=False).agg(files=('sub','size'),mice=('sub','nunique'),nu=('nu','sum'),pyr=('pyr','sum'),fs=('fs','sum')).to_string())
print(set(tuple(r['trials']) for r in R),set(tuple(r['el']) for r in R),set(tuple(r['ucols']) for r in R),set(str(r['other']) for r in R),set(tuple(r['gen']) for r in R), set(str(r['ch']) for r in R))
d.to_pickle('d.pkl')
E
v/bin/python s2.py
```

```
<persisted-output>
Output too large (36.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/23faec79-e2be-477d-aa50-021e554b1628/tool-results/b564f9zxy.txt

Preview (first 2KB):
       sub        date                 desc   nu  pyr  fs    nt  nocue    d0  dmax  stimtr      pst    good  nolick  nanfl      med                                           ct
76   SM241  2023-03-17            IT_paAIP2   63   58   4   300     34  0.10  0.10       0     [0.]   300.0     103    135  0.33740    Fast siking:4/Others:1/Regular spiking:58
75   SM241  2023-03-18            IT_paAIP2   54   45   7   312     41  0.10  0.10       0     [0.]   312.0       0     16  0.12990    Fast siking:7/Others:2/Regular spiking:45
77   SM241  2023-03-19            IT_paAIP2   43   35   8  1001     44  0.10  0.40       0     [0.]  1001.0       6     45  0.21230             Fast siking:8/Regular spiking:35
78   SM241  2023-03-20            IT_paAIP2   33   31   1  1005     55  0.30  0.30       0     [0.]  1005.0       1     50  0.23400    Fast siking:1/Others:1/Regular spiking:31
79   SM241  2023-03-21            IT_paAIP2   38   32   6  1000     50  0.20  0.80       0     [0.]  1000.0     114    160  0.44185             Fast siking:6/Regular spiking:32
80   SM251  2023-03-26            IT_paAIP2   34   27   7   221     27  0.10  0.10       0     [0.]   221.0      11     16  0.16760             Fast siking:7/Regular spiking:27
81   SM251  2023-03-27            IT_paAIP2   10    8   1   824     37  0.10  0.50       0     [0.]   824.0      70     94  0.23160     Fast siking:1/Others:1/Regular spiking:8
83   SM251  2023-03-28            IT_paAIP2   33   28   5   920     45  0.40  0.50       0     [0.]   920.0      23     50  0.28715             Fast siking:5/Regular spiking:28
82   SM251  2023-03-29            IT_paAIP2   37   36   0  1001     48  0.40  0.80       0     [0.]  1001.0      98    140  0.42400                  Others:1/Regular spiking
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat >> s2.py <<'E'
E
v/bin/python - <<'E'
import pandas as pd
d=pd.read_pickle('d.pkl')
pd.set_option('display.width',250,'display.max_columns',50,'display.max_rows',300,'display.max_colwidth',55)
print(d.groupby(['desc','stim','og','lam'],dropna=False).agg(files=('sub','size'),mice=('sub','nunique'),nu=('nu','sum'),pyr=('pyr','sum'),fs=('fs','sum')).to_string())
x=d.drop(columns=['ses','stim','og','lam','ct','pst','stimtr','nanfl','good']); x['desc']=x.desc.str[:14]
print(x.iloc[:105].to_string(index=False))
E
```

```
files  mice    nu   pyr   fs
desc                stim                        og                                                 lam                                
IT_paAIP2           paAIP2 manipulations in ALM AAV and Tlx-cre to express paAIP2 in IT cells in A 637.0     41    10  1489  1322  121
PTlower_paAIP2      paAIP2 manipulations in ALM AAV to express paAIP2 in PTlower cells in ALM, cle 637.0     28     7  1620  1436  141
PTupper_paAIP2      paAIP2 manipulations in ALM AAV to express paAIP2 in PTupper cells in ALM, cle 637.0     24     6  1269  1087  134
WT during learning  paAIP2 manipulations in ALM NA                                                 637.0     39    10  1850  1636  161
WT fixed delay 0.75 paAIP2 manipulations in ALM NA                                                 637.0     29     4  1820  1624  143
WT fixed delay 1    paAIP2 manipulations in ALM NA                                                 637.0      3     1    43    41    2
WT fixed delay 1.5  paAIP2 manipulations in ALM NA                                                 637.0     35     8  1523  1336  126
  sub       date           desc  nu  pyr  fs   nt  nocue  d0  dmax  nolick     med
SM241 2023-03-17      IT_paAIP2  63   58   4  300     34 0.1   0.1     103 0.33740
SM241 2023-03-18      IT_paAIP2  54   45   7  312     41 0.1   0.1       0 0.12990
SM241 2023-03-19      IT_paAIP2  43   35   8 1001     44 0.1   0.4       6 0.21230
SM241 2023-03-20      IT_paAIP2  33   31   1 1005     55 0.3   0.3       1 0.23400
SM241 2023-03-21      IT_paAIP2  38   32   6 1000     50 0.2   0.8     114 0.44185
SM251 2023-03-26      IT_paAIP2  34   27   7  221     27 0.1   0.1      11 0.16760
SM251 2023-03-27      IT_paAIP2  10    8   1  824     37 0.1   0.5      70 0.23160
SM251 2023-03-28      IT_paAIP2  33   28   5  920     45 0.4   0.5      23 0.28715
SM251 2023-03-29      IT_paAIP2  37   36   0 1001     48 0.4   0.8      98 0.42400
SM252 2023-04-05      IT_paAIP2  60   54   4  301     39 0.1 
[... 96 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; v/bin/python - <<'E'
import pandas as pd
d=pd.read_pickle('d.pkl')
pd.set_option('display.width',250,'display.max_columns',50,'display.max_rows',300,'display.max_colwidth',55)
x=d.drop(columns=['ses','stim','og','lam','ct','pst','stimtr','nanfl','good']); x['desc']=x.desc.str[:14]
print(x.iloc[105:].to_string(index=False))
print((d.good!=d.nt).sum(), d.stimtr.sum(), d.pst.unique())
E
tail -8 /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/23faec79-e2be-477d-aa50-021e554b1628/tool-results/b564f9zxy.txt | cut -c1-2500
grep -n -i "opto-tagging" -A 14 paper/10.1038-s41467-026-74869-1.txt | sed -n 1,400p | grep -n "criteria\|Poisson\|latency\|correlation" | cut -c1-900 | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR; cat > s3.py <<'E'
import pickle,numpy as np
R=pickle.load(open('survey.pkl','rb'))
for r in R:
    t=r['trials']; s=t['StimTrials'].astype(bool)
    if s.any():
        w=np.where(s)[0]; fl=t['FirstLick']; cue=~t['NoCue'].astype(bool)
        print(r['session_id'],len(s),s.sum(),w[0],w[-1],'types',np.unique(t['PhotostimulationType'][s],return_counts=True), 'nocue in stim',(~cue&s).sum(), 'med',np.nanmedian(fl[cue&~s]),np.nanmedian(fl[cue&s]), 'consec',(np.diff(w)==1).mean().round(2), r['ogen'])
for sid in ['SM216_20230108','SM241_20230317','ZY166_20230505']:
    r=[x for x in R if x['session_id'].startswith(sid)][0]; t=r['trials']
    print(sid,{k:t[k][:6] for k in t}); nl=t['NoLick'].astype(bool); nc=t['NoCue'].astype(bool)
    fl=t['FirstLick']
    print(' FL range cue',np.nanpercentile(fl[~nc],[0,1,50,99,100]),'nocue',np.nanpercentile(fl[nc],[0,1,50,99,100]) if (~np.isnan(fl[nc])).any() else None,'nan&cue',(np.isnan(fl)&~nc).sum(),'nolick&cue',(nl&~nc).sum(),'nolick&nocue',(nl&nc).sum(),'both nan nolick',(np.isnan(fl)&nl).sum(), 'cueon',np.nanpercentile(t['CueOnset'],[0,50,100]),'cueon nocue',np.unique(t['CueOnset'][nc])[:4])
    # rewarded consistency
    rw=t['Rewarded'].astype(bool); print(' rewarded min fl-delay',np.nanmin((fl-t['DelayDuration'])[rw]),' unrew&lick max',np.nanmax((fl-t['DelayDuration'])[t['Unrewarded'].astype(bool)]),rw.sum(),t['Unrewarded'].sum(),nl.sum(),nc.sum(), len(nl), np.diff(t['ActualTrialOnsetTime']).min(),t['ActualTrialOnsetTime'][-1])
# global checks
C=dict(ids=0,startstep=0,cueon=set(),nan_not_nolick=0,neg=0,rw=0)
for r in R:
    t=r['trials']; nc=t['NoCue'].astype(bool); fl=t['FirstLick']
    C['ids']+= not np.array_equal(t['id'],np.arange(1,len(nc)+1)); C['startstep']+= not np.allclose(np.diff(t['start_time']),20)
    C['cueon']|=set(np.round(np.nanpercentile(t['CueOnset'][~nc],[0,50,100]),3)); C['neg']+=(fl<=0).sum()
    C['nan_not_nolick']+=(np.isnan(fl)&~nc&~t['NoLick'].astype(bool)).sum(); C['rw']+=((fl<t['DelayDuration'])&t['Rewarded'].astype(bool)).sum()
    if not t['GoodTrials'].all(): print('bad',r['session_id'],(t['GoodTrials']==0).sum())
    if np.isnan(t['CueOnset'][~nc]).any(): print('nan cue',r['session_id'],np.isnan(t['CueOnset'][~nc]).sum(),len(nc))
    if not (np.diff(t['ActualTrialOnsetTime'])>0).all(): print('nonmono',r['session_id'],(np.diff(t['ActualTrialOnsetTime'])<=0).sum())
print(C)
lam={}
for r in R:
    a=r['el']; 
    m=(a['spike_width']>.5); rs=np.array([c==b'Regular spiking' for c in a['cell_type']]); lam['mism']=lam.get('mism',0)+(m!=rs).sum()
    fs=(a['spike_width']<.35); lam['fsm']=lam.get('fsm',0)+(fs!=np.array([c==b'Fast siking' for c in a['cell_type']])).sum()
    lam['nan']=lam.get('nan',0)+np.isnan(a['spike_width']).sum(); lam['uid']=lam.get('uid',0)+(not np.array_equal(a['unit_name'],r['uid']))
print(lam)
E
v/bin/python s3.py
```

```
Exit code 1
ZY152_20230406_ALM 686 162 40 683 types (array([1.]), array([162])) nocue in stim 15 med 1.3175000000000003 1.3508000000000002 consec 0.0 {'photostim': {'description': 'NA', 'excitation_lambda': np.float64(637.0), 'location': 'NA'}}
ZY152_20230405_ALM 433 100 4 430 types (array([1.]), array([100])) nocue in stim 7 med 1.2512499999999998 1.4331000000000003 consec 0.0 {'photostim': {'description': 'NA', 'excitation_lambda': np.float64(637.0), 'location': 'NA'}}
ZY152_20230407_ALM 689 157 27 680 types (array([1.]), array([157])) nocue in stim 10 med 1.2383999999999986 1.3057999999999998 consec 0.0 {'photostim': {'description': 'NA', 'excitation_lambda': np.float64(637.0), 'location': 'NA'}}
ZY152_20230408_ALM 614 137 11 612 types (array([1.]), array([137])) nocue in stim 17 med 1.3025000000000002 1.3496000000000006 consec 0.0 {'photostim': {'description': 'NA', 'excitation_lambda': np.float64(637.0), 'location': 'NA'}}
ZY154_20230419_ALM 596 123 31 594 types (array([1.]), array([123])) nocue in stim 14 med 1.4335000000000004 1.5241999999999998 consec 0.0 {'photostim': {'description': 'NA', 'excitation_lambda': np.float64(637.0), 'location': 'NA'}}
ZY154_20230420_ALM 625 152 10 624 types (array([1.]), array([152])) nocue in stim 20 med 1.3167 1.42475 consec 0.0 {'photostim': {'description': 'NA', 'excitation_lambda': np.float64(637.0), 'location': 'NA'}}
ZY154_20230422_ALM 580 121 26 579 types (array([1.]), array([121])) nocue in stim 10 med 1.5107500000000007 1.572 consec 0.0 {'photostim': {'description': 'NA', 'excitation_lambda': np.float64(637.0), 'location': 'NA'}}
ZY154_20230421_ALM 614 140 37 612 types (array([1.]), array([140])) nocue in stim 14 med 1.4210999999999998 1.5465499999999999 consec 0.0 {'photostim': {'description': 'NA', 'excitation_lambda': np.float64(637.0), 'location': 'NA'}}
ZY155_20230420_ALM 676 152 47 672 types (array([1.]), array([152])) nocue in stim 14 med 1.4321000000000006 1.6222999999999999 consec 0.0 {'photostim': {'descript
[... 33 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; v/bin/python - <<'E'
import o,numpy as np,time
for s in ['SM216-20230108','ZY166-20230505']:
    t0=time.time();f=o.op([x for x in o.A if s in x['path']][0]);u=f['units'];st=u['spike_times'][()];tr=u['trialsID'][()];ix=u['spike_times_index'][()];print(time.time()-t0)
    t=f['intervals/trials'];start=dict(zip(t['id'][()],t['start_time'][()]));cue=t['CueOnset'][()];nt=len(cue)
    rel=st-t['start_time'][()][tr.astype(int)-1]
    print('rel range',rel.min(),rel.max(),np.histogram(rel,np.arange(-8,14)))
    print('sorted within unit',all((np.diff(st[a:b])>=0).all() for a,b in zip(np.r_[0,ix[:-1]],ix)))
    ao=t['ActualTrialOnsetTime'][()]
    a,b=0,int(ix[0]); absT=np.sort(ao[tr[a:b].astype(int)-1]+rel[a:b]); d=np.diff(absT); print('dup spikes frac',(d<1e-6).mean(), 'ISI<2ms',((d>1e-6)&(d<.002)).mean())
    # MUA around cue and light
    r2=rel-cue[tr.astype(int)-1]; nc=t['NoCue'][()].astype(bool)
    h=np.histogram(r2[~nc[tr.astype(int)-1]],np.arange(-.3,.61,.05))[0]; print('MUA cue',h)
    h=np.histogram(rel[nc[tr.astype(int)-1]],np.arange(-.3,.91,.05))[0]; print('MUA nocue by start',h, cue[nc][:3])
    trs=[(np.unique(tr[a:b]).min(),np.unique(tr[a:b]).max(),nt) for a,b in zip(np.r_[0,ix[:-1]].astype(int),ix.astype(int))]; print(trs[:12])
E
```

```
1.5876727104187012
rel range -7.0 6.999960000000101 (array([     0, 164791, 166055, 163762, 168961, 172779, 138823, 131903,
       281380, 160326, 133595, 165144, 169857, 160605, 166544,      0,
            0,      0,      0,      0,      0]), array([-8, -7, -6, -5, -4, -3, -2, -1,  0,  1,  2,  3,  4,  5,  6,  7,  8,
        9, 10, 11, 12, 13]))
sorted within unit True
dup spikes frac 1.852469341632396e-05 ISI<2ms 0.022803897595494796
MUA cue [ 6286  6382  6361  6454  6448  6421  8622 19047 18614 18072 17840 18133
 19219 18212 17100 15755 14758 14882]
MUA nocue by start [246 301 291 316 279 292 268 290 297 305 355 305 281 289 288 252 298 299
 321 347 286 290 286 294] [0.22 0.22 0.22]
[(np.float64(2.0), np.float64(944.0), 945), (np.float64(2.0), np.float64(944.0), 945), (np.float64(2.0), np.float64(944.0), 945), (np.float64(2.0), np.float64(944.0), 945), (np.float64(2.0), np.float64(944.0), 945), (np.float64(2.0), np.float64(944.0), 945), (np.float64(2.0), np.float64(944.0), 945), (np.float64(2.0), np.float64(944.0), 945), (np.float64(2.0), np.float64(944.0), 945), (np.float64(2.0), np.float64(944.0), 945), (np.float64(5.0), np.float64(941.0), 945), (np.float64(2.0), np.float64(944.0), 945)]
1.8045272827148438
rel range -6.999979294219884 6.999979294219884 (array([     0, 299864, 306465, 315076, 307695, 291456, 287370, 287066,
       330070, 354461, 287679, 296337, 294626, 301385, 312139,      0,
            0,      0,      0,      0,      0]), array([-8, -7, -6, -5, -4, -3, -2, -1,  0,  1,  2,  3,  4,  5,  6,  7,  8,
        9, 10, 11, 12, 13]))
sorted within unit True
dup spikes frac 3.8964075122736836e-05 ISI<2ms 0.022027690469387226
MUA cue [13385 13281 13010 13340 13239 13192 13801 16387 16447 16942 16535 16047
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; sed -i 's/^    rw=t\[.Rewarded.*$//' s3.py; v/bin/python s3.py | grep -v "consec" | tail -12
v/bin/python - <<'E'
import pickle,pandas as pd,itertools,numpy as np
R=pickle.load(open('survey.pkl','rb'));d=pd.read_pickle('d.pkl')
s={r['subject_id']:(r.get('strain'),r.get('genotype'),r.get('sex'),r.get('experiment_description')) for r in R}
print(pd.Series(s).value_counts())
print({k:v[0] for k,v in s.items() if k.startswith('ZY') or 'WT' in v[3]})
z=d[d['sub'].str.startswith('ZY')].groupby('sub').agg(n=('nu','size'),nu=('nu','sum'),pyr=('pyr','sum'));print(z)
for c in itertools.combinations(z.index,4):
    q=z.loc[list(c)].sum()
    if q.n==20 or abs(q.nu-716)<30: print(c,q.tolist())
E
v/bin/python - <<'E'
import os; os.chdir('/tmp/claude-1001')
import sys; sys.path.insert(0,'.')
import o,numpy as np
for s in ['ZY93-20220304','ZY152-20230405','ZY64-20210608','ZY65-20210522']:
    f=o.op([x for x in o.A if s in x['path']][0]);u=f['units'];st=u['spike_times'][()];tr=u['trialsID'][()].astype(int)-1
    t=f['intervals/trials'];rel=st-t['start_time'][()][tr]-t['CueOnset'][()][tr];S=t['StimTrials'][()].astype(bool);nc=t['NoCue'][()].astype(bool)
    e=np.arange(-1.6,2.1,.2)
    for m,l in [(S&~nc,'stim'),(~S&~nc,'ctl')]: print(s,l,(np.histogram(rel[m[tr]],e)[0]/m.sum()/.2).round(0))
E
```

```
nan cue ZY154_20230420_ALM 4 625
nan cue ZY154_20230422_ALM 2 580
nan cue ZY154_20230421_ALM 2 614
nan cue ZY155_20230421_ALM 4 764
nan cue ZY155_20230422_ALM 8 778
bad ZY62_20210508_ALM 18
nan cue ZY62_20210508_ALM 18 385
nan cue ZY93_20220303_ALM 4 465
nan cue ZY93_20220305_ALM 5 547
nan cue ZY93_20220304_ALM 6 439
{'ids': 0, 'startstep': 0, 'cueon': {np.float64(0.22), np.float64(0.25)}, 'nan_not_nolick': np.int64(89), 'neg': np.int64(0), 'rw': np.int64(0)}
{'mism': np.int64(0), 'fsm': np.int64(0), 'nan': np.int64(0), 'uid': 0}
(C57Bl/6J, None, M, WT during learning)          8
(Tlx_PL56-Cre, None, M, IT_paAIP2)               6
(C57Bl/6J, None, F, PTupper_paAIP2)              5
(C57Bl/6J, None, F, PTlower_paAIP2)              4
(Tlx_PL56-Cre, None, F, IT_paAIP2)               4
(C57Bl/6J, None, M, PTlower_paAIP2)              3
(Vgat-ChR2-EYFP, None, F, WT fixed delay 1.5)    3
(Vgat-ChR2-EYFP, None, M, WT fixed delay 1.5)    3
[... 63 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n "Behavioral analysis" -A 8 paper/10.1038-s41467-026-74869-1.txt | cut -c1-3500; sed -n '/=== page 22/,/=== page 27/p' paper/*.txt | grep -v '^\s*$' | cut -c1-600; sed -n 77,95p paper/*.txt | cut -c1-6000 | tail -n +3
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR; v/bin/python - <<'E'
import pickle,numpy as np,pandas as pd
R=pickle.load(open('survey.pkl','rb'));d=pd.read_pickle('d.pkl').set_index('ses')
from collections import defaultdict
day={}
g=defaultdict(list)
for r in R: g[r['subject_id']].append(r)
rows=[]
for s,L in g.items():
    L.sort(key=lambda r:r['session_start_time'])
    if 'fixed' in L[0]['experiment_description']: 
        if s=='ZY93': print([np.unique(r['trials']['DelayDuration'],return_counts=True) for r in L])
        continue
    cueonly=[np.nanmax(r['trials']['DelayDuration'])<=.1001 for r in L]; k=sum(cueonly)
    for i,r in enumerate(L):
        t=r['trials'];fl=t['FirstLick'];c=~t['NoCue'].astype(bool)
        n=[int((c&(fl>=a)&(fl<a+.15)).sum()) for a in np.arange(.15,1.3,.15)]
        rows.append(dict(grp=r['experiment_description'][:12],sub=s,day=i-k+1,pyr=(r['el']['spike_width']>.5).sum(),nu=len(r['uid']),bins=n,nol=int((c&t['NoLick'].astype(bool)).sum()),nocuelick=int((~c&~np.isnan(fl)).sum()),mincount=0))
x=pd.DataFrame(rows);x.to_pickle('days.pkl')
print(x.pivot_table(index='grp',columns='day',values=['pyr','nu'],aggfunc='sum')); print(x.groupby(['grp','day'])['sub'].nunique().unstack())
for th in (10,11,15,20,30):
  for nb in (3,4,5):
    ok=x[(x.day.between(1,3))].copy(); m=ok.bins.map(lambda b:min(b[:nb])>=th)
    print(th,nb,'nolick10',ok[m&(ok.nol>=10)].groupby('grp').pyr.sum().to_dict(),'nolick any',ok[m].groupby('grp').pyr.sum().to_dict())
E
```

```
[(array([1. , 1.5]), array([414,  51])), (array([1.]), array([439])), (array([1.]), array([547]))]
                nu                       ...                            
day             -1      0      1      2  ...      0      1      2      3
grp                                      ...                            
IT_paAIP2     63.0  375.0  347.0  369.0  ...  329.0  304.0  329.0  302.0
PTlower_paAI   NaN  486.0  438.0  304.0  ...  427.0  396.0  270.0  343.0
PTupper_paAI   NaN  300.0  284.0  336.0  ...  239.0  251.0  296.0  301.0
WT during le   NaN  384.0  460.0  496.0  ...  334.0  417.0  433.0  452.0

[4 rows x 10 columns]
day            -1     0     1     2     3
grp                                      
IT_paAIP2     1.0  10.0  10.0  10.0  10.0
PTlower_paAI  NaN   7.0   7.0   7.0   7.0
PTupper_paAI  NaN   6.0   6.0   6.0   6.0
WT during le  NaN   9.0  10.0  10.0  10.0
10 3 nolick10 {'IT_paAIP2': 835, 'PTlower_paAI': 353, 'PTupper_paAI': 418, 'WT during le': 968} nolick any {'IT_paAIP2': 935, 'PTlower_paAI': 631, 'PTupper_paAI': 750, 'WT during le': 1256}
10 4 nolick10 {'IT_paAIP2': 828, 'PTlower_paAI': 353, 'PTupper_paAI': 418, 'WT during le': 834} nolick any {'IT_paAIP2': 897, 'PTlower_paAI': 402, 'PTupper_paAI': 517, 'WT during le': 1024}
10 5 nolick10 {'IT_paAIP2': 653, 'PTlower_paAI': 179, 'PTupper_paAI': 260, 'WT during le': 720} nolick any {'IT_paAIP2': 687, 'PTlower_paAI': 179, 'PTupper_paAI': 260, 'WT during le': 720}
11 3 nolick10 {'IT_paAIP2': 835, 'PTlower_paAI': 353, 'PTupper_paAI': 418, 'WT during le': 952} nolick any {'IT_paAIP2': 935, 'PTlower_paAI': 631, 'PTupper_paAI': 750, 'WT during le': 1240}
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
cd  mkdir -p entries/majumder-2026; cat > entries/majumder-2026/alm.py <<'E'
"""Loading and reusable measures for DANDI:001848 (Majumder et al. 2026).

Where parameters come from. "M1".."M13" and "O1".."O11" are the shared methods and open details
listed at the head of claims/majumder-2026.yaml, which cite the paper. Details taken from the paper
here, or chosen, are marked at the function that uses them:

- [paper]      a passage of the paper (Methods unless said otherwise)
- [code]       plotNWBdata.m or Two_attarctors_model.m, inagaki-lab/Majumder_et_al at b9a84be5
- [assumption] a choice the paper leaves open and that could change a result
- [standard]   a choice that cannot change a result

Time is in seconds from the cue. The files hold spikes per trial, -7 to 7 s around the trial start,
on a made-up clock with one trial every 20 s (stated in plotNWBdata.m); spike time minus start_time
minus CueOnset is the time from the cue, and FirstLick is already measured from the cue.
"""
import multiprocessing as mp
import os
import time
import zlib
from concurrent.futures import ProcessPoolExecutor

import h5py
import numpy as np
import pandas as pd
import remfile
import requests
from scipy import stats

DANDISET = "001848"
VERSION = "0.260705.1606"
API = "https://api.dandiarchive.org/api"
PAPER = "majumder-2026"
BINS = np.round(np.arange(0.15, 1.36, 0.15), 2)           # lick-time bin edges, M3
CENTERS = np.round((BINS[:-1] + BINS[1:]) / 2, 3)         # bin position in line fits, O11 (bin centre)
NOLICK = len(CENTERS)                                      # index of the no-lick trial type
SPLIT = {"PTupper_paAIP2": "PTupper", "PTlower_paAIP2": "PTlower", "IT_paAIP2": "IT",
         "WT during learning": "control", "WT fixed delay 0.75": "expert", "WT fixed delay 1": "expert",
         "WT fixed delay 1.5": "expert 1.5 s"}
WORKERS = 4


def seed(claim, k=0):
    """Seed k (0 = the claim's own, 1..4 = the four more) of a claim, as the protocol sets it."""
    return zlib.crc32(f"{PAPER}/{claim}".encode()) + 1000 * k


def seeds(claim, extra=0):
    return [seed(claim, k) + extra for k in range(5)]


# ---------------------------------------------------------------- loading

def _get(url, **kw):
    for attempt in range(6):
        try:
            r = requests.get(url, timeout=60, **kw)
            r.raise_for_status()
            return r
        except requests.RequestException:
            if attempt == 5:
                raise
            time.sleep(2 ** attempt)


def assets():
    url, out = f"{API}/dandisets/{DANDISET}/versions/{VERSION}/assets/?page_size=200", []
    while url:
        page = _get(url).json()
        out += page["results"]
        url = page["next"]
    return sorted(out, key=lambda a: a["path"])


def open_nwb(asset):
    r = _get(f"{API}/assets/{asset['asset_id']}/download/", stream=True)
    url = r.url
    r.close()
    return h5py.File(remfile.File(url), "r")


def _text(x):
    x = x[()]
    if isinstance(x, np.ndarray):
        x = x.ravel()[0]
    return x.decode() if isinstance(x, bytes) else x


def load_session(asset, tries=4):
    """One file: metadata, trial table, unit table and, for the groups the paper analyses, the spikes
    from -1.05 s before the cue. Spikes of the 1.5 s expert files are not read (no claim uses them)."""
    for attempt in range(tries):
        try:
            return _load_session(asset)
        except OSError:
            if attempt == tries - 1:
                raise
            time.sleep(2 ** attempt)


def _load_session(asset):
    f = open_nwb(asset)
    g = f["general"]
    ogen = g["optogenetics/photostim"]
    s = dict(path=asset["path"], session=_text(g["session_id"]), animal=_text(g["subject/subject_id"]),
             strain=_text(g["subject/strain"]), sex=_text(g["subject/sex"]),
             group=SPLIT[_text(g["experiment_description"])], label=_text(g["experiment_description"]),
             stimulus=_text(g["stimulus"]), ogen=_text(ogen["description"]), wavelength=float(ogen["excitation_lambda"][()]),
             date=_text(f["session_start_time"])[:10], sections=[k for k in ("acquisition", "analysis", "processing",
             "stimulus/presentation") if k in f and len(f[k])])
    t = f["intervals/trials"]
    tr = {k: t[k][()] for k in t}
    s["trial_columns"] = list(tr)
    s["unit_columns"] = [k for k in f["units"]]
    e = f["general/extracellular_ephys/electrodes"]
    s["width"], s["cell_type"] = e["spike_width"][()], np.array([c.decode() for c in e["cell_type"][()]])
    s["n_units"] = len(s["width"])
    s["nocue"], s["nolick"] = tr["NoCue"].astype(bool), tr["NoLick"].astype(bool)
    s["stim"], s["good"] = tr["StimTrials"].astype(bool), tr["GoodTrials"] == 1
    s["fl"], s["delay"], s["cue_on"] = tr["FirstLick"], tr["DelayDuration"], tr["CueOnset"]
    s["rewarded"], s["actual"], s["start"] = tr["Rewarded"].astype(bool), tr["ActualTrialOnsetTime"], tr["start_time"]
    n = len(s["fl"])
    s["n_trials"] = n
    if s["group"] == "expert 1.5 s":
        return s
    u = f["units"]
    st, tid, index = u["spike_times"][()], u["trialsID"][()].astype(int) - 1, u["spike_times_index"][()].astype(int)
    unit = np.repeat(np.arange(s["n_units"]), np.diff(np.r_[0, index]))
    s["row"] = np.arange(s["n_units"])
    lo = np.full(s["n_units"], n)
    hi = np.full(s["n_units"], -1)
    ok = (s["good"] & ~np.isnan(s["cue_on"]))[tid]
    np.minimum.at(lo, unit[ok], tid[ok])
    np.maximum.at(hi, unit[ok], tid[ok])
    s["lo"], s["hi"] = lo, hi                               # first and last good trial with a spike [code], M3
    s["rate"] = np.bincount(unit, minlength=s["n_units"]) / (14.0 * np.maximum(hi - lo + 1, 1))
    s["fingerprint"] = [hash(np.round(st[a:a + 300], 4).tobytes()) for a in np.r_[0, index[:-1]]]
    rel = st - s["start"][tid] - s["cue_on"][tid]
    keep = (rel >= -1.05) & (rel < np.where(s["nocue"][tid], 3.4, 2.2))
    s["u"], s["tr"], s["t"] = unit[keep].astype(np.uint8), tid[keep].astype(np.uint16), rel[keep].astype(np.float32)
    s["mua_raw"] = [np.histogram(rel[m[tid]], np.arange(-0.2, 0.301, 0.02))[0] / max(m.sum(), 1) / 0.02
                    for m in (~s["nocue"] & ~s["stim"], s["nocue"] & ~s["stim"], ~s["nocue"] & s["stim"])]
    return s


def load_all(workers=8):
    with ProcessPoolExecutor(workers, mp_context=mp.get_context("fork")) as pool:
        S = list(pool.map(load_session, assets(), chunksize=1))
    set_days(S)
    return S


def set_days(S):
    """Training day of each session, M2. A cue-association session keeps the delay at 0.1 s
    throughout; day 0 is the last of them and the later sessions are days 1, 2, ..."""
    by = {}
    for s in S:
        by.setdefault(s["animal"], []).append(s)
    for L in by.values():
        L.sort(key=lambda s: s["date"])
        cue_only = sum(np.nanmax(s["delay"]) < 0.11 for s in L)
        for i, s in enumerate(L):
            s["day"] = -9 if s["group"].startswith("expert") else i - cue_only + 1
            s["stage"] = ("expert" if s["group"] == "expert" else "expert 1.5 s" if s["group"] == "expert 1.5 s"
                          else {0: "day 0", 1: "days 1-2", 2: "days 1-2", 3: "day 3"}.get(s["day"], "other"))


# ---------------------------------------------------------------- features per cell and trial

def count(s, t0, t1):
    """Spikes per unit and trial with t0 <= t < t1; t0 and t1 are scalars or one value per trial."""
    a = t0 if np.isscalar(t0) else np.asarray(t0)[s["tr"]]
    b = t1 if np.isscalar(t1) else np.asarray(t1)[s["tr"]]
    m = (s["t"] >= a) & (s["t"] < b)
    n = s["n_units"] * s["n_trials"]
    return np.bincount(s["u"][m].astype(np.int64) * s["n_trials"] + s["tr"][m], minlength=n).reshape(s["n_units"], s["n_trials"])


def features(s):
    """Rates per unit and trial (spikes/s). M5: base1, task. M6: r02 (100 ms causal boxcar at 0.2 s,
    so 0.1 to 0.2 s), base05. M7: cue. Pre-lick rate 0 to 0.1 s before the lick, which is also the
    100 ms boxcar at the lick."""
    fl = np.where(np.isnan(s["fl"]), 0.0, s["fl"])
    end = np.maximum(fl, 0.051)
    s["base1"] = count(s, -1.0, 0.0).astype(np.float32)
    s["base05"] = (count(s, -0.5, 0.0) / 0.5).astype(np.float32)
    s["cue"] = (count(s, 0.05, 0.2) / 0.15).astype(np.float32)
    s["r02"] = (count(s, 0.1, 0.2) / 0.1).astype(np.float32)
    s["task"] = (count(s, 0.05, end) / (end - 0.05)).astype(np.float32)
    s["pre"] = (count(s, fl - 0.1, fl) / 0.1).astype(np.float32)
    # Warped 0.1 to 0.2 s window of the time-scaled spikes, M-warp [paper, "To temporally warp"]
    k = np.maximum(fl - 0.1, 0.001) / 0.9                    # real seconds per warped second after 0.1 s
    s["w02"] = (count(s, 0.1, 0.1 + 0.1 * k) / 0.1).astype(np.float32)
    s["warp_k"] = k
    n = np.arange(s["n_trials"])
    inrange = (n >= s["lo"][:, None]) & (n <= s["hi"][:, None])
    # Light trials (StimTrials; only mouse ZY93 among the loaded files) are left out [assumption]
    s["valid"] = inrange & s["good"] & ~np.isnan(s["cue_on"]) & ~s["stim"]
    s["cuelick"] = ~s["nocue"] & ~np.isnan(s["fl"]) & ~s["nolick"]
    ty = np.full(s["n_trials"], -1)
    for b in range(len(CENTERS)):
        ty[s["cuelick"] & (s["fl"] >= BINS[b]) & (s["fl"] < BINS[b + 1])] = b
    ty[~s["nocue"] & s["nolick"]] = NOLICK
    s["type"] = ty
    s["trial01"] = n / max(s["n_trials"] - 1, 1)              # first to last trial scaled 0 to 1, M7
    return s


def cell_table(S):
    """One row per unit of the loaded sessions, in the order of S. pyr and fs by spike width, M1."""
    rows = []
    for i, s in enumerate(S):
        rows.append(pd.DataFrame(dict(s=i, u=np.arange(s["n_units"]), group=s["group"], stage=s["stage"], day=s["day"],
                    animal=s["animal"], session=s["session"], width=s["width"], rate=s["rate"],
                    n_valid=(s["valid"] & s["cuelick"]).sum(1))))
    c = pd.concat(rows, ignore_index=True)
    c["pyr"], c["fs"] = c.width > 0.5, c.width < 0.35
    return c


_S = None


def pmap(fn, args, S=None, workers=WORKERS):
    """Run fn(*a) for each a in args in forked workers that share the loaded sessions."""
    global _S
    if S is not None:
        _S = S
    args = list(args)
    if len(args) == 1:
        return [fn(*args[0])]
    with ProcessPoolExecutor(workers, mp_context=mp.get_context("fork")) as pool:
        return list(pool.map(_star, [(fn, a) for a in args]))


def _star(x):
    return x[0](*x[1])


# ---------------------------------------------------------------- task modulation, random trial draws

def signed_rank(d):
    """Two-sided signed-rank p per row (NaN = no trial), normal approximation with zeros dropped and
    the variance taken from the ranks, which corrects for ties. Also the sign (rank sum up or down)."""
    a = np.abs(d)
    a[np.isnan(d)] = np.inf
    r = stats.rankdata(a, axis=1)
    zero = (d == 0).sum(1, keepdims=True)
    r = np.where(np.isfinite(a) & (a > 0), r - zero, 0.0)
    w = np.where(d > 0, r, 0).sum(1)
    mean, sd = r.sum(1) / 2, np.sqrt((r ** 2).sum(1) / 4)
    z = np.where(sd > 0, (np.abs(w - mean) - 0.5) / np.where(sd > 0, sd, 1), 0)
    return 2 * stats.norm.sf(np.maximum(z, 0)), np.sign(w - mean)


def pick(rng, allowed, k):
    """k random columns per row among the allowed ones (fewer where there are fewer), as a mask."""
    key = np.where(allowed, rng.random(allowed.shape), np.inf)
    k = min(k, key.shape[1])
    idx = np.argpartition(key, k - 1, axis=1)[:, :k]
    out = np.zeros(allowed.shape, bool)
    np.put_along_axis(out, idx, True, axis=1)
    return out & allowed


def modulation(s, rng):
    """M5: 100 random cue trials with a lick, task against baseline. +1, -1 or 0 per unit."""
    sel = pick(rng, s["valid"] & s["cuelick"] & (s["fl"] > 0.051), 100)
    p, sign = signed_rank(np.where(sel, s["task"] - s["base1"], np.nan).astype(float))
    return np.where(p < 0.05, sign, 0)


FEATS = ("r02", "base05", "pre", "w02")


def _draw(seed_, nper):
    """M4 for one seed: per unit and trial type, the mean of each rate over 10 random trials
    (NaN where there are fewer than 10), and the M5 class. nper=None takes all trials, at least 30 [code]."""
    out, mod = [], []
    for i, s in enumerate(_S):
        rng = np.random.default_rng([seed_, i])
        mod.append(modulation(s, rng))
        x = np.full((s["n_units"], NOLICK + 1, len(FEATS) + 1), np.nan, np.float32)
        for b in range(NOLICK + 1):
            allowed = s["valid"] & (s["type"] == b)
            enough = allowed.sum(1) >= (nper or 30)
            if not enough.any():
                continue
            sel = pick(rng, allowed, nper) if nper else allowed
            n = np.maximum(sel.sum(1), 1)
            for j, k in enumerate(FEATS):
                x[enough, b, j] = ((s[k] * sel).sum(1) / n)[enough]
            # warped rate corrected for the time scale: spikes per real second
            x[enough, b, -1] = (((s["w02"] / s["warp_k"]) * sel).sum(1) / n)[enough]
        out.append(x)
    return np.concatenate(out), np.concatenate(mod)


def draws(S, seed_list, nper=10):
    return pmap(_draw, [(sd, nper) for sd in seed_list], S)


# ---------------------------------------------------------------- hierarchical bootstrap

def boot_weights(rng, animal, session, n=1000):
    """M8: how often each cell is drawn in each of n iterations, when animals, then sessions of each
    drawn animal, then cells of each drawn session are drawn with replacement. A multinomial count
    over c draws of an animal equals c separate draws, so the counts are made level by level."""
    animal, session = np.asarray(animal), np.asarray(session)
    W = np.zeros((n, len(animal)), np.float32)
    A = pd.unique(animal)
    ca = rng.multinomial(len(A), np.full(len(A), 1 / len(A)), size=n)
    for j, a in enumerate(A):
        ses = pd.unique(session[animal == a])
        cs = rng.multinomial(ca[:, j] * len(ses), np.full(len(ses), 1 / len(ses)))
        for q, x in enumerate(ses):
            idx = np.flatnonzero((animal == a) & (session == x))
            W[:, idx] = rng.multinomial(cs[:, q] * len(idx), np.full(len(idx), 1 / len(idx)))
    return W


def wmean(W, x):
    """Weighted mean of x (cells, or cells by columns) per iteration, leaving NaN cells out."""
    ok = np.isfinite(x)
    den = W @ ok.astype(np.float32)
    return (W @ np.where(ok, x, 0).astype(np.float32)) / np.where(den > 0, den, np.nan)


def wmad(W, x):
    """Median absolute deviation from the median per iteration."""
    def wmedian(v, w):
        o = np.argsort(v)
        c = np.cumsum(w[o])
        return v[o][np.searchsorted(c, c[-1] / 2)]
    out = np.empty(len(W))
    for i, w in enumerate(W):
        m = wmedian(x, w)
        out[i] = wmedian(np.abs(x - m), w)
    return out


def mad(x):
    return np.median(np.abs(x - np.median(x)))


def p_two(diff):
    """Two-sided bootstrap p: twice the smaller tail, at least 2/n (M8)."""
    d = diff[np.isfinite(diff)]
    return min(1.0, max(2 * min((d <= 0).mean(), (d >= 0).mean()), 2 / len(d)))


def ci(x, level=95):
    return np.nanpercentile(x, [(100 - level) / 2, 100 - (100 - level) / 2])


def line(y, x=CENTERS):
    """Least-squares slope and intercept over the last axis, leaving NaN out."""
    ok = np.isfinite(y)
    n = ok.sum(-1)
    y0 = np.where(ok, y, 0)
    sx, sy = (ok * x).sum(-1), y0.sum(-1)
    slope = (n * (y0 * x).sum(-1) - sx * sy) / (n * (ok * x * x).sum(-1) - sx ** 2)
    return slope, (sy - slope * sx) / n


def shown_bins(x):
    """Trial types present in more than two thirds of the cells (Fig. 3b-f legend)."""
    return np.isfinite(x).mean(0) > 2 / 3


# ---------------------------------------------------------------- regression, M7

def ols_cv(y, m, lt, tr, rng, folds=20):
    """Per unit: coefficients of y on lick time and trial number over the trials in mask m, and the
    one-sided p that dropping each regressor worsens the held-out RMSE over 20 random folds,
    paired across folds (O2 a) and two-sample (O2 b)."""
    U, T = m.shape
    X = np.stack([np.ones(T), lt, tr], 1)
    full = _fit(np.einsum("ut,ti,tj->uij", m, X, X), np.einsum("ut,ut,ti->ui", m, y, X))
    bias = (y * m).sum(1) / m.sum(1)                          # value at the mean of both regressors
    if rng is None:
        return dict(bias=bias, lick=full[:, 1], trial=full[:, 2])
    order = np.argsort(np.where(m, rng.random((U, T)), np.inf), axis=1)
    fold = np.empty((U, T), int)
    np.put_along_axis(fold, order, np.broadcast_to(np.arange(T) % folds, (U, T)).copy(), axis=1)
    fold[~m] = -1
    XX = np.einsum("ut,ti,tj->uij", m, X, X)
    Xy = np.einsum("ut,ut,ti->ui", m, y, X)
    rm = np.empty((3, U, folds))
    for k in range(folds):
        h = (fold == k)
        A = XX - np.einsum("ut,ti,tj->uij", h, X, X)
        b = Xy - np.einsum("ut,ut,ti->ui", h, y, X)
        for q, cols in enumerate(([0, 1, 2], [0, 2], [0, 1])):
            beta = _fit(A[:, cols][:, :, cols], b[:, cols])
            e = (y - beta @ X[:, cols].T) ** 2
            rm[q, :, k] = np.sqrt((e * h).sum(1) / np.maximum(h.sum(1), 1))
    out = dict(bias=bias, lick=full[:, 1], trial=full[:, 2])
    for q, name in ((1, "lick"), (2, "trial")):
        d = rm[q] - rm[0]
        out["p_" + name] = stats.t.sf(d.mean(1) / (d.std(1, ddof=1) / np.sqrt(folds)), folds - 1)
        v = (rm[q].var(1, ddof=1) + rm[0].var(1, ddof=1)) / folds
        out["p2_" + name] = stats.t.sf(d.mean(1) / np.sqrt(v), 2 * folds - 2)
    return out


def _fit(A, b):
    return np.linalg.solve(A + 1e-9 * np.eye(A.shape[-1]), b[..., None])[..., 0]


MIN_REG_TRIALS = 60   # [standard] three trials per fold; the cells dropped are counted in the notebook


def _regress(seed_, response, shuffle, cv):
    parts = []
    for i, s in enumerate(_S):
        rng = np.random.default_rng([seed_, i])
        m = s["valid"] & s["cuelick"] & (s["fl"] >= 0.1) & (s["fl"] <= 2.0)
        y = {"cue": s["cue"] - s["base1"], "baseline": s["base1"], "prelick": s["pre"] - s["base1"]}[response].astype(float)
        lt = np.where(np.isnan(s["fl"]), 0, s["fl"])
        ok = m.sum(1) >= MIN_REG_TRIALS
        res = {k: np.full(s["n_units"], np.nan) for k in ("bias", "lick", "trial", "cv") + (("p_lick", "p_trial", "p2_lick", "p2_trial") if cv else ())}
        if ok.any():
            yy, mm = y[ok], m[ok]
            if shuffle:                                       # trial order of the responses shuffled within the cell
                yy = yy.copy()
                for q in range(len(yy)):
                    idx = np.flatnonzero(mm[q])
                    yy[q, idx] = yy[q, rng.permutation(idx)]
            r = ols_cv(yy, mm.astype(float) if not cv else mm, lt, s["trial01"], rng if cv else None)
            for k, v in r.items():
                res[k][ok] = v
            mean = (yy * mm).sum(1) / mm.sum(1)
            sd = np.sqrt((((yy - mean[:, None]) * mm) ** 2).sum(1) / (mm.sum(1) - 1))
            res["cv"][ok] = sd / np.where(mean == 0, np.nan, mean)
        parts.append(pd.DataFrame(res))
    return pd.concat(parts, ignore_index=True)


def regressions(S, seed_list, response="cue", shuffle=False, cv=True):
    return pmap(_regress, [(sd, response, shuffle, cv) for sd in seed_list], S)


def _mod_only(seed_):
    return np.concatenate([modulation(s, np.random.default_rng([seed_, i])) for i, s in enumerate(_S)])


def modulations(S, seed_list):
    return pmap(_mod_only, [(sd,) for sd in seed_list], S)


def wasserstein_perm(rng, x, g, unit, n=2000):
    """M9: area between the CDFs of x in groups g (0/1) and its p when the group labels of the units
    (animals, or animal by stage sets) are permuted."""
    names = pd.unique(unit)
    lab = np.array([g[unit == a][0] for a in names])
    code = pd.Categorical(unit, categories=names).codes
    o = np.argsort(x)
    xs, cs = x[o], code[o]
    dx = np.diff(xs)
    M = np.zeros((len(xs), len(names)), np.float32)
    M[np.arange(len(xs)), cs] = 1
    C = np.cumsum(M, 0)[:-1]                                  # counts per unit up to each value
    size = M.sum(0)

    def dist(L):                                              # L: permutations by units, 0/1
        f1 = C @ L.T / (size @ L.T)
        f0 = C @ (1 - L).T / (size @ (1 - L).T)
        return (np.abs(f1 - f0) * dx[:, None]).sum(0)
    obs = dist(lab[None].astype(np.float32))[0]
    P = np.array([rng.permutation(lab) for _ in range(n)], np.float32)
    null = np.concatenate([dist(P[i:i + 200]) for i in range(0, n, 200)])
    return obs, max((null >= obs - 1e-9).mean(), 1 / n), null


# ---------------------------------------------------------------- PSTHs

STEP = 0.01   # [standard] 10 ms grid; the paper's example code uses 1 ms


def psth(s, sel, align, grid, box=0.1, warp=None):
    """Mean rate per unit at the grid times from the trials in sel (units by trials), with a causal
    boxcar. align is the time taken as 0 in each trial. warp='raw' or 'rate' scales the spike times
    after 0.1 s to a lick at 1 s [paper]; 'raw' counts spikes per scaled second, 'rate' per real second."""
    nb = int(round(box / STEP))
    lo = grid[0] - box
    n = len(grid) + nb - 1
    m = sel[s["u"], s["tr"]]
    u, tr, t = s["u"][m], s["tr"][m], s["t"][m].astype(float) - np.broadcast_to(align, s["n_trials"])[s["tr"][m]]
    w = None
    if warp:
        k = s["warp_k"][tr]
        late = t > 0.1
        t = np.where(late, 0.1 + (t - 0.1) / k, t)
        w = np.where(late, 1 / k, 1.0) if warp == "rate" else None
    b = np.floor((t - lo) / STEP + 1e-6).astype(int)
    ok = (b >= 0) & (b < n)
    h = np.bincount(u[ok].astype(np.int64) * n + b[ok], weights=None if w is None else w[ok], minlength=s["n_units"] * n).reshape(-1, n)
    c = np.cumsum(np.c_[np.zeros(len(h)), h], 1)
    return ((c[:, nb:] - c[:, :-nb]) / np.maximum(sel.sum(1), 1)[:, None] / box).astype(np.float32)


def grid(a, b):
    return np.round(np.arange(round((b - a) / STEP) + 1) * STEP + a, 3)


def _psth_all(i, seed_, bins, a, b, box, warp, align):
    s = _S[i]
    rng = np.random.default_rng([seed_, i])
    g = grid(a, b)
    out = np.full((s["n_units"], len(bins), len(g)), np.nan, np.float32)
    for j, q in enumerate(bins):
        allowed = s["valid"] & (s["type"] == q)
        ok = allowed.sum(1) >= 10
        if ok.any():
            al = np.where(np.isnan(s["fl"]), 0, s["fl"]) if align == "lick" else 0.0
            out[ok, j] = psth(s, pick(rng, allowed, 10), al, g, box, warp)[ok]
    return out


def psths(S, seed_, bins, a, b, box=0.1, warp=None, align="cue", which=None):
    """M4 PSTHs, units by lick bins by time, of the sessions in which (indices), concatenated."""
    which = range(len(S)) if which is None else which
    return np.concatenate(pmap(_psth_all, [(i, seed_, tuple(bins), a, b, box, warp, align) for i in which], S))


# ---------------------------------------------------------------- modes, M10 and M11

MBINS = (0, 1, 2, 3)                 # 0.15 to 0.75 s
MTYPES = MBINS + (NOLICK,)
CGRID = grid(-0.5, 0.75)             # from the cue
LGRID = grid(-0.6, 0.0)              # from the lick


def mode_session(s, rng):
    """One session: held-out PSTHs (10 random trials per type) and, from the other trials, the
    lick-time coefficient and the mean cue response of each cell. Cells need 10 trials of every type
    (O6) and enough others for the regression. The random order of trials is shared by the session's
    cells, so that they use the same trials except where a cell was lost early or found late."""
    U, T = s["n_units"], s["n_trials"]
    key = rng.random(T)
    held = np.zeros((len(MTYPES), U, T), bool)
    n = np.zeros((len(MTYPES), U), int)
    for j, q in enumerate(MTYPES):
        allowed = s["valid"] & (s["type"] == q)
        n[j] = allowed.sum(1)
        o = np.argsort(np.where(allowed, key, np.inf), axis=1)[:, :10]
        np.put_along_axis(held[j], o, True, axis=1)
        held[j] &= allowed
    train = s["valid"] & s["cuelick"] & (s["fl"] >= 0.1) & (s["fl"] <= 2.0) & ~held.any(0)
    unc = s["valid"] & s["nocue"] & ~np.isnan(s["fl"]) & (s["fl"] > 0.0)
    ok = (n >= 10).all(0) & (train.sum(1) >= 20) & (unc.sum(1) >= 1)
    if not ok.any():
        return None
    lt = np.where(np.isnan(s["fl"]), 0, s["fl"])
    y = (s["cue"] - s["base1"]).astype(float)
    r = ols_cv(y[ok], train[ok].astype(float), lt, s["trial01"], None)
    cue = np.stack([psth(s, held[j], 0.0, CGRID)[ok] for j in range(len(MTYPES))], 1)
    lick = np.stack([psth(s, held[j], lt, LGRID)[ok] for j in range(len(MBINS))] + [psth(s, unc, lt, LGRID)[ok]], 1)
    base_unc = ((s["base05"] * unc).sum(1) / np.maximum(unc.sum(1), 1))[ok]
    base = np.stack([((s["base05"] * held[j]).sum(1) / 10)[ok] for j in range(len(MTYPES))] + [base_unc], 1)
    return dict(u=np.flatnonzero(ok), beta=r["lick"], sr=r["bias"], cue=cue, lick=lick, base=base, n_unc=unc.sum(1)[ok])


def _modes(seed_, which):
    out = []
    for i in which:
        m = mode_session(_S[i], np.random.default_rng([seed_, i]))
        if m is not None:
            m["s"] = np.full(len(m["u"]), i)
            out.append(m)
    keys = out[0].keys()
    return {k: np.concatenate([m[k] for m in out]) for k in keys}


def modes(S, seed_list, which):
    return pmap(_modes, [(sd, tuple(which)) for sd in seed_list], S)


def projector(W, beta, sr):
    """Per iteration, a function that projects cells-by-x data on the predictive and invariant modes
    built from the drawn cells (Gram-Schmidt)."""
    bb, sb, ss = W @ beta ** 2, W @ (beta * sr), W @ sr ** 2
    nv = np.sqrt(np.maximum(ss - sb ** 2 / bb, 1e-12))

    def f(R):
        a = W @ (beta[:, None] * R)
        b = W @ (sr[:, None] * R)
        return a / np.sqrt(bb)[:, None], (b - (sb / bb)[:, None] * a) / nv[:, None]
    return f


def project(m, W, sessions=True):
    """Normalised projections (M10) per iteration. sessions=True: projected and scaled in each session,
    then averaged over the drawn sessions, as the Methods' normalisation paragraph says. False: all
    drawn cells pooled into one pseudo-population and scaled once (Fig. 4a legend, "pooled").
    Returns pred, inv: iterations by types by CGRID; pred_l, inv_l: iterations by bins (and uncued) by LGRID."""
    nC, nL = m["cue"].shape, m["lick"].shape
    i15 = np.argmin(np.abs(CGRID - 0.15))
    cue = (m["cue"] - m["base"][:, :len(MTYPES), None]).reshape(len(W[0]), -1).astype(np.float64)
    lb = np.c_[m["base"][:, :len(MBINS)], m["base"][:, -1]]
    lick = (m["lick"] - lb[:, :, None]).reshape(len(W[0]), -1).astype(np.float64)

    def one(idx):
        f = projector(W[:, idx].astype(np.float64), m["beta"][idx], m["sr"][idx])
        pc, vc = (x.reshape(-1, *nC[1:]) for x in f(cue[idx]))
        pl, vl = (x.reshape(-1, *nL[1:]) for x in f(lick[idx]))
        kp, kv = pl[:, 0, -1][:, None, None], vc[:, 0, i15][:, None, None]
        return pc / kp, vc / kv, pl / kp, vl / kv
    if not sessions:
        return one(np.arange(len(m["s"])))
    tot, den = None, 0
    for q in np.unique(m["s"]):
        idx = np.flatnonzero(m["s"] == q)
        w = W[:, idx].sum(1)
        k = np.round(w / len(idx))                             # times the session was drawn
        with np.errstate(all="ignore"):
            r = one(idx)
        r = [np.where((k > 0)[:, None, None], x, 0) * k[:, None, None] for x in r]
        tot = r if tot is None else [a + b for a, b in zip(tot, r)]
        den = den + k
    return [x / den[:, None, None] for x in tot]


def explained(m, W, idx=None):
    """Activity explained by each mode (O7), pooled cells. Returns a dict of iterations by 2 (predictive,
    invariant) for (a) the mean over time from cue to lick and over the lick bins of the ratio, (b) the
    ratio of the sums, each for rates (i) as they are and (ii) minus baseline; and for (c), at 0.5 s
    before the lick in the 0.60 to 0.75 s bin and in uncued licks."""
    out = {}
    f = projector(W.astype(np.float64), m["beta"], m["sr"])
    lb = np.c_[m["base"][:, :len(MBINS)], m["base"][:, -1]]
    for name, bc, bl in (("i", 0, 0), ("ii", m["base"][:, :len(MTYPES), None], lb[:, :, None])):
        R = (m["cue"] - bc)[:, :len(MBINS)].astype(np.float64)
        use = np.array([(CGRID > 0) & (CGRID <= CENTERS[b]) for b in MBINS])   # cue to the bin centre
        flat = R[:, use]
        p, v = f(flat)
        tot = W.astype(np.float64) @ flat ** 2
        bin_of = np.repeat(np.arange(len(MBINS)), use.sum(1))
        ra = [np.mean([(x ** 2 / tot)[:, bin_of == b].mean(1) for b in range(len(MBINS))], 0) for x in (p, v)]
        out["a", name] = 100 * np.stack(ra, 1)
        out["b", name] = 100 * np.stack([(x ** 2).sum(1) / tot.sum(1) for x in (p, v)], 1)
        k = np.argmin(np.abs(LGRID + 0.5))
        L = (m["lick"] - bl)[:, :, k].astype(np.float64)
        p, v = f(L)
        tot = W.astype(np.float64) @ L ** 2
        out["c", name] = 100 * np.stack([p[:, 3] ** 2 / tot[:, 3], v[:, 3] ** 2 / tot[:, 3]], 1)
        out["uncued", name] = 100 * np.stack([p[:, 4] ** 2 / tot[:, 4], v[:, 4] ** 2 / tot[:, 4]], 1)
    return out


def angle_amplitude(P):
    """M11 from the output of project: per iteration and lick bin, the angle from the 0.2 s state to the
    lick state of uncued licks (positive towards the invariant axis [code]) and the length."""
    pc, vc, pl, vl = P
    k0, k2 = np.argmin(np.abs(CGRID)), np.argmin(np.abs(CGRID - 0.2))
    bx, by = vc[:, :, k0].mean(1), pc[:, :, k0].mean(1)        # mean state at the cue over cue trial types
    ux, uy = vc[:, :len(MBINS), k2] - bx[:, None], pc[:, :len(MBINS), k2] - by[:, None]
    lx, ly = (vl[:, -1, -1] - bx)[:, None], (pl[:, -1, -1] - by)[:, None]
    return np.arctan2(ux * ly - uy * lx, ux * lx + uy * ly), np.hypot(ux, uy)


# ---------------------------------------------------------------- PCA, M12

def pca_measures(Z, animal, rng, n=1000, ncell=500, frac=(0.8, 0.9)):
    """Z: cells by time, already Z-scored per cell. Each iteration draws animals, then cells of each
    drawn animal, with replacement, and keeps 500 of them at random. Returns PC1 variance (%), PCs
    for 90%, participation ratio, per iteration."""
    names = pd.unique(animal)
    idx = {a: np.flatnonzero(animal == a) for a in names}
    out = np.empty((n, 3))
    for i in range(n):
        pool = np.concatenate([rng.choice(idx[a], len(idx[a])) for a in rng.choice(names, len(names))])
        c = rng.choice(pool, ncell, replace=len(pool) < ncell)
        X = Z[c]
        X = X - X.mean(0)                                     # cells are the observations, times the variables
        ev = np.maximum(np.linalg.eigvalsh(X.T @ X)[::-1], 0)
        f = ev / ev.sum()
        out[i] = 100 * f[0], np.searchsorted(np.cumsum(f), 0.9) + 1, ev.sum() ** 2 / (ev ** 2).sum()
    return out


# ---------------------------------------------------------------- behaviour, M13

def engaged_lick_times(s, last=100):
    """M13: the last 100 cue trials between the first run of 5 cue trials with licks and 20 trials
    before the last run of 3 no-response trials; median lick time without no-response trials."""
    c = np.flatnonzero(~s["nocue"] & ~np.isnan(s["cue_on"]))
    nr = s["nolick"][c]
    run5 = [i for i in range(len(c) - 4) if not nr[i:i + 5].any()]
    run3 = [i for i in range(len(c) - 2) if nr[i:i + 3].all()]
    a = run5[0] if run5 else 0
    b = len(c) if not run3 or run3[-1] - 20 <= a else run3[-1] - 20
    k = c[a:b][-last:]
    return float(np.nanmedian(s["fl"][k])), float(nr[a:b][-last:].mean()), len(k), not run3 or run3[-1] - 20 > a


def boot_mean_diff(rng, a, b, n=10000):
    """Two-sided bootstrap of the difference of means over mice (Supplementary Table 3)."""
    d = rng.choice(a, (n, len(a))).mean(1) - rng.choice(b, (n, len(b))).mean(1)
    return min(1.0, max(2 * min((d <= 0).mean(), (d >= 0).mean()), 2 / n))


# ---------------------------------------------------------------- two-attractor model

def model_field():
    """Vector field of Two_attarctors_model.m, line by line [code]."""
    ys, yt = 1.5, 15.0
    a1, a2 = ys / 5, yt / 5
    ax = np.linspace(0.1, 8, 40)
    x, y = np.meshgrid(ax, ax)
    e1, e2 = np.exp(-((x - a1) ** 2 + (y - a1) ** 2)), np.exp(-((x - a2) ** 2 + (y - a2) ** 2))
    vx = -(x - a1) * e1 - (x - a2) * e2
    vy = -0.5 * (y - a1) * e1 - 0.5 * (y - a2) * e2
    vx = vx * np.linspace(0, 2, 40)[:, None]
    norm = np.sqrt(vx ** 2 + vy ** 2) + 1e-6
    return vx / norm * 30, vy / norm * 10


def model_run(field, amp, ang, dt=0.001, steps=3000, onset=0.5, dur=0.2):
    """Euler simulation of vf_simulation [code], several inputs at once. Grid indices are 1-based there.
    Returns time from the cue, x (invariant axis) and y (predictive axis)."""
    U, V = field
    amp, ang = np.broadcast_arrays(np.atleast_1d(amp).astype(float), np.atleast_1d(ang).astype(float))
    x, y = np.full((steps, len(amp)), 1.5), np.full((steps, len(amp)), 1.5)

    def interp(F, xp, xq, yp, yq, xi, yi):
        lo = (xq - xi) * F[yp - 1, xp - 1] + (xi - xp) * F[yp - 1, xq - 1]
        hi = (xq - xi) * F[yq - 1, xp - 1] + (xi - xp) * F[yq - 1, xq - 1]
        return (yq - yi) * lo + (yi - yp) * hi
    for t in range(2, steps + 1):
        xi, yi = x[t - 2], y[t - 2]
        xq, yq = np.ceil(xi).astype(int), np.ceil(yi).astype(int)
        xp, yp = np.maximum(xq - 1, 1), np.maximum(yq - 1, 1)
        on = onset / dt <= t <= onset / dt + dur / dt
        x[t - 1] = np.maximum(xi + (interp(U, xp, xq, yp, yq, xi, yi) + on * amp * np.cos(ang)) * dt, 1)
        y[t - 1] = np.maximum(yi + (interp(V, xp, xq, yp, yq, xi, yi) + on * amp * np.sin(ang)) * dt, 1)
    return np.arange(1, steps + 1) * dt - onset, x, y


def model_measures(t, x, y):
    """Lick time (y first above 99% of the lick state), and angle and amplitude at 0.2 s [code]."""
    lt = np.array([t[np.flatnonzero(c > 14.85)[0]] if (c > 14.85).any() else np.nan for c in y.T])
    k = np.flatnonzero(t >= 0.2 - 1e-9)[0]
    ux, uy = (x[k] - 1.5) / 13.5, (y[k] - 1.5) / 13.5
    return lt, np.arctan2(ux - uy, ux + uy), np.hypot(ux, uy)
E
cat > $TMPDIR/load.py <<'E'
import sys,time,pickle,resource,os
sys.path.insert(0,'entries/majumder-2026')
import alm,numpy as np
t=time.time(); S=alm.load_all(); print('load',time.time()-t)
for s in S:
    if 'u' in s: alm.features(s)
print('feat',time.time()-t, resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6, sum(len(s['u']) for s in S if 'u' in s)/1e6)
pickle.dump(S,open(os.environ['TMPDIR']+'/S.pkl','wb'),protocol=5)
c=alm.cell_table([s for s in S if 'u' in s])
for thr in (0,.1):
    q=c[c.rate>=thr]; print(thr); print(q[q.pyr].groupby(['group','day']).size().unstack()); print(q.groupby(['group','day']).size().unstack())
print(c.rate.describe(percentiles=[.01,.05,.5]))
E
OPENBLAS_NUM_THREADS=1 v=1 $TMPDIR/v/bin/python $TMPDIR/load.py; date -u
```

```
load 30.42762017250061
feat 32.34912133216858 1.074344 106.147527
0
day          -9    -1      0      1      2      3
group                                            
IT          NaN  58.0  329.0  304.0  329.0  302.0
PTlower     NaN   NaN  427.0  396.0  270.0  343.0
PTupper     NaN   NaN  239.0  251.0  296.0  301.0
control     NaN   NaN  334.0  417.0  433.0  452.0
expert   1665.0   NaN    NaN    NaN    NaN    NaN
day          -9    -1      0      1      2      3
group                                            
IT          NaN  63.0  375.0  347.0  369.0  335.0
PTlower     NaN   NaN  486.0  438.0  304.0  392.0
PTupper     NaN   NaN  300.0  284.0  336.0  349.0
control     NaN   NaN  384.0  460.0  496.0  510.0
expert   1863.0   NaN    NaN    NaN    NaN    NaN
0.1
day          -9    -1      0      1      2      3
group                                            
[... 22 more lines not kept]
```

**Agent**

Loading takes 30 s. Applying the paper's 0.1 spikes/s rule, PTupper and PTlower cell counts nearly match (833 vs 826, 996 vs 986). IT does not (934 vs 741). Next are the first analyses, with timing.

**Agent calls Bash**

```bash
cd $TMPDIR; cat > pre.py <<'E'
import sys,time,pickle,os
os.environ.setdefault('OPENBLAS_NUM_THREADS','1')
sys.path.insert(0,'entries/majumder-2026')
import alm,numpy as np,pandas as pd,itertools
from scipy import stats
pd.set_option('display.width',220,'display.max_columns',40,'display.max_rows',200)
A=pickle.load(open('/tmp/claude-1001/S.pkl','rb'))
S=[s for s in A if 'u' in s and s['stage']!='other']
C=alm.cell_table(S); keep=(C.rate>=.1)
T0=time.time()
def tick(m=''): print(f'[{time.time()-T0:.1f}s] {m}',flush=True)
E
cat > a1.py <<'E'
from pre import *
it=C[(C.group=='IT')&C.pyr&C.day.between(1,3)&keep].groupby(['animal','day']).size().unstack(); print(it.T)
for k in range(5,11):
    for c in itertools.combinations(it.index,k):
        v=it.loc[list(c)].sum()
        if (abs(v-[235,270,236])<=8).all(): print(c,v.tolist())
print('expert no ZY93',(C.pyr&keep&(C.group=='expert')&(C.animal!='ZY93')).sum(),(keep&(C.group=='expert')&(C.animal!='ZY93')).sum())
sd=alm.seeds('fig3i-slope-days12'); D=alm.draws(S,sd); tick('draws x5')
for x,mod in D[:3]:
    p=C.pyr&keep
    print(pd.crosstab([C.group[p],C.stage[p]],mod[p],normalize='index').round(3).T.to_string())
    for g,st in [('control','day 0'),('control','days 1-2'),('control','day 3'),('expert','expert')]:
        m=(p&(C.group==g)&(C.stage==st)&(mod>0)).values
        r=x[m][:,:,0]-x[m][:,:,1]; sh=alm.shown_bins(r); gm=np.where(sh,np.nanmean(r,0),np.nan)
        s,i=alm.line(gm[:8]); print(g,st,m.sum(),gm.round(2),'slope %.2f int %.2f nolick frac %.2f nl resp %.2f'%(s,i,np.isfinite(r[:,8]).mean(),np.nanmean(r[:,8])))
tick()
E
v/bin/python a1.py
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > a2.py <<'E'
from pre import *
R=alm.regressions(S,[1,2]); tick('reg x2')
N=alm.regressions(S,[1,2],shuffle=True); tick('shuf')
p=(C.pyr&keep).values
for r,l in ((R[0],'data'),(R[1],'data2'),(N[0],'shuf'),(N[1],'shuf2')):
    q=pd.concat([C[['group','stage']],r],axis=1)[p&r.bias.notna().values]
    print(l,q.groupby(['group','stage']).agg(n=('bias','size'),bias=('bias','mean'),madl=('lick',alm.mad),madt=('trial',alm.mad),pl=('p_lick',lambda v:(v<.05).mean()),pt=('p_trial',lambda v:(v<.05).mean()),p2l=('p2_lick',lambda v:(v<.05).mean()),p2t=('p2_trial',lambda v:(v<.05).mean())).round(3).to_string())
print('dropped',(p&R[0].bias.isna().values).sum())
E
v/bin/python a2.py
```

```
animal  SM241  SM251  SM252  SM261  SM413  SM414  SM415  SM536  SM537  SM538
day                                                                         
1          35      8     68     26     12     44     29     47     27      7
2          31     28     59     31      6     23     36     48     47     20
3          32     36     66     21     13     28     21     43     34      8
('SM241', 'SM251', 'SM261', 'SM413', 'SM414', 'SM415', 'SM536', 'SM537', 'SM538') [235, 270, 236]
expert no ZY93 1624 1820
[1.4s] draws x5
/tmp/claude-1001/a1.py:14: RuntimeWarning: Mean of empty slice
  r=x[m][:,:,0]-x[m][:,:,1]; sh=alm.shown_bins(r); gm=np.where(sh,np.nanmean(r,0),np.nan)
/tmp/claude-1001/a1.py:14: RuntimeWarning: Mean of empty slice
  r=x[m][:,:,0]-x[m][:,:,1]; sh=alm.shown_bins(r); gm=np.where(sh,np.nanmean(r,0),np.nan)
/tmp/claude-1001/a1.py:14: RuntimeWarning: Mean of empty slice
  r=x[m][:,:,0]-x[m][:,:,1]; sh=alm.shown_bins(r); gm=np.where(sh,np.nanmean(r,0),np.nan)
group     IT                 PTlower                 PTupper                 control                 expert
stage  day 0  day 3 days 1-2   day 0  day 3 days 1-2   day 0  day 3 days 1-2   day 0  day 3 days 1-2 expert
col_0                                                                                                      
-1.0   0.462  0.368    0.410   0.443  0.424    0.493   0.389  0.479    0.468   0.392  0.455    0.457  0.416
 0.0   0.249  0.262    0.277   0.225  0.300    0.217   0.310  0.253    0.281   0.278  0.264    0.209  0.289
 1.0   0.289  0.371    0.313   0.333  0.276    0.290   0.301  0.267    0.251   0.329  0.282    0.335  0.294
[... 26 more lines not kept]
```

```
[5.4s] reg x2
[11.0s] shuf
data                      n   bias   madl   madt     pl     pt    p2l    p2t
group   stage                                                          
IT      day 0      328  2.641  5.507  1.747  0.040  0.122  0.003  0.015
        day 3      302  2.078  0.943  1.266  0.126  0.225  0.013  0.026
        days 1-2   632  1.860  1.390  1.251  0.111  0.245  0.003  0.028
PTlower day 0      427  2.269  4.904  1.683  0.059  0.192  0.005  0.026
        day 3      337  3.327  2.103  1.087  0.116  0.288  0.015  0.039
        days 1-2   659  2.609  2.258  1.266  0.137  0.308  0.005  0.021
PTupper day 0      239  4.157  5.734  1.855  0.067  0.113  0.004  0.017
        day 3      292  1.531  1.737  0.805  0.134  0.223  0.010  0.034
        days 1-2   541  1.802  1.790  0.991  0.168  0.248  0.024  0.033
control day 0      333  2.898  4.835  2.013  0.039  0.183  0.000  0.024
        day 3      451  2.471  1.094  1.310  0.120  0.213  0.009  0.022
        days 1-2   842  2.542  1.734  1.211  0.147  0.251  0.018  0.039
expert  expert    1665  0.988  1.214  0.837  0.046  0.106  0.002  0.005
data2                      n   bias   madl   madt     pl     pt    p2l    p2t
group   stage                                                          
IT      day 0      328  2.641  5.507  1.747  0.070  0.131  0.003  0.015
[... 44 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; uv pip install -q --python v/bin/python pymupdf; v/bin/python - <<'E'
import fitz
d=fitz.open('paper/10.1038-s41467-026-74869-1.supp-41467_2026_74869_MOESM1_ESM.pdf')
for p in (17,23,24,25): d[p-1].get_pixmap(dpi=110).save(f'p{p}.png')
E
grep -o "l Proportion of cells significantly encoding.\{0,1800\}" paper/*.txt | head -1
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p17.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p24.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p23.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p25.png"
}
```

Result: not kept, because it reads the paper's text.

Result: no output.

Result: no output.

Result: no output.

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR; python3 - <<'E'
p='entries/majumder-2026/alm.py'
s=open(p).read()
s=s.replace('''        X = Z[c]
        X = X - X.mean(0)                                     # cells are the observations, times the variables
''','''        X = Z[c]                                              # times are the observations; each cell has mean 0
''')
open(p,'w').write(s)
E
cat > a3.py <<'E'
from pre import *
grp={}
for g in ('control','PTupper','PTlower','IT'):
    grp[g]=[i for i,s in enumerate(S) if s['group']==g and s['day'] in (1,2,3)]
which=[i for g in grp.values() for i in g]
M=alm.modes(S,[11,12],which); tick('modes')
off=np.r_[0,np.cumsum([s['n_units'] for s in S])]
mod=alm.modulations(S,[11])[0]
for mi,m in enumerate(M):
  row=off[m['s']]+m['u']; ok=(C.pyr&keep).values[row]
  for g in grp:
    a=ok&np.isin(m['s'],grp[g]); 
    for nm,b in (('all',a),('mod',a&(mod[row]!=0))):
        q={k:v[b] for k,v in m.items()}; an=C.animal.values[row][b]
        rng=np.random.default_rng(5); W=alm.boot_weights(rng,an,q['s'],1000); W1=np.ones((1,b.sum()),np.float32)
        P=alm.project(q,W); Pp=alm.project(q,W,False); E=alm.explained(q,W)
        print(mi,g,nm,'cells',b.sum(),'sess',len(set(q['s'])),'mice',len(set(an)))
        i2=np.argmin(abs(alm.CGRID-.2))
        for l,p in (('S',P),('P',Pp)):
            ang,amp=alm.angle_amplitude(p)
            sa,sm=alm.line(ang,alm.CENTERS[:4])[0],alm.line(amp,alm.CENTERS[:4])[0]
            print('  ',l,'pred@.2',np.nanmedian(p[0][:,:,i2],0).round(2),'pred@lick',np.nanmedian(p[2][:,:,-1],0).round(2),'inv@.2',np.nanmedian(p[1][:,:,i2],0).round(2),'inv@lick',np.nanmedian(p[3][:,:,-1],0).round(2),'ang',np.nanmedian(ang,0).round(2),'p %.3f'%(sa<=0).mean(),'amp',np.nanmedian(amp,0).round(2),'p %.3f'%(sm>=0).mean())
        print('   expl',{k:(v.mean(0).round(1).tolist(),round(v.sum(1).mean(),1)) for k,v in E.items()})
  tick()
E
v/bin/python a3.py
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > a4.py <<'E'
from pre import *
grp={g:[i for i,s in enumerate(S) if s['group']==g and s['day'] in (1,2,3)] for g in ('control','PTupper','PTlower','IT')}
mod=alm.modulations(S,[11])[0]; off=np.r_[0,np.cumsum([s['n_units'] for s in S])]
for b in (1,2,3):
  end=alm.CENTERS[b]+.1
  for g in grp:
    X=alm.psths(S,3,[b],-.1,end,box=.05,which=grp[g])[:,0]
    rows=np.concatenate([np.arange(off[i],off[i+1]) for i in grp[g]])
    base=(C.pyr&keep).values[rows]&np.isfinite(X[:,0])
    for nm,m in (('all',base),('mod',base&(mod[rows]!=0))):
        Z=X[m]; sd=Z.std(1); m2=sd>0; Z=((Z-Z.mean(1,keepdims=True))[m2]/sd[m2][:,None]).astype(float)
        r=alm.pca_measures(Z,C.animal.values[rows][m][m2],np.random.default_rng(1),n=300)
        print(b,g,nm,len(Z),len(set(C.animal.values[rows][m][m2])),r.mean(0).round(2),np.percentile(r,[2.5,97.5],0).round(1).tolist())
  tick()
E
v/bin/python a4.py
```

```
[1.9s] modes
entries/majumder-2026/alm.py:361: RuntimeWarning: invalid value encountered in divide
  slope = (n * (y0 * x).sum(-1) - sx * sy) / (n * (ok * x * x).sum(-1) - sx ** 2)
0 control all cells 775 sess 20 mice 10
   S pred@.2 [0.94 0.79 0.54 0.41 0.15] pred@lick [1.   0.9  0.85 0.85 0.49] inv@.2 [0.7  0.95 0.94 0.96 0.66] inv@lick [0.55 0.55 0.43 0.41 0.2 ] ang [0.24 0.47 0.64 0.76] p 0.081 amp [1.18 1.26 1.1  1.08] p 0.320
   P pred@.2 [0.98 0.79 0.49 0.4  0.24] pred@lick [1.   0.98 0.9  0.83 0.53] inv@.2 [0.72 0.86 0.88 0.86 0.61] inv@lick [0.59 0.64 0.59 0.55 0.22] ang [0.25 0.44 0.67 0.75] p 0.000 amp [1.22 1.17 1.01 0.95] p 0.040
   expl {('a', 'i'): ([30.2, 37.7], np.float64(67.9)), ('b', 'i'): ([34.6, 40.0], np.float64(74.6)), ('c', 'i'): ([20.6, 57.2], np.float64(77.8)), ('uncued', 'i'): ([9.8, 23.9], np.float64(33.8)), ('a', 'ii'): ([33.6, 37.3], np.float64(70.9)), ('b', 'ii'): ([40.4, 40.7], np.float64(81.1)), ('c', 'ii'): ([20.0, 68.2], np.float64(88.2)), ('uncued', 'ii'): ([1.2, 6.2], np.float64(7.4))}
0 control mod cells 608 sess 20 mice 10
   S pred@.2 [0.95 0.83 0.56 0.42 0.17] pred@lick [1.   0.9  0.81 0.84 0.49] inv@.2 [0.71 0.92 0.91 0.93 0.64] inv@lick [0.55 0.56 0.41 0.41 0.19] ang [0.24 0.45 0.63 0.76] p 0.074 amp [1.19 1.27 1.09 1.06] p 0.286
   P pred@.2 [0.98 0.79 0.49 0.41 0.24] pred@lick [1.   0.98 0.9  0.83 0.53] inv@.2 [0.72 0.87 0.89 0.86 0.61] inv@lick [0.58 0.64 0.59 0.56 0.22] ang [0.25 0.44 0.68 0.75] p 0.000 amp [1.22 1.18 1.01 0.95] p 0.045
   expl {('a', 'i'): ([31.3, 38.6], np.float64(69.9)), ('b', 'i'): ([35.8, 40.7], np.float64(76.6)), ('c', 'i'): ([21.3, 58.5], np.float64(79.8)), ('uncued', 'i'): ([11.4, 26.0], np.float64(37.4)), ('a', 'ii'): ([34.4, 37.4], np.float64(71.7)), ('b', 'ii'): ([41.3, 40.6], np.float64(81.9)), ('c', 'ii'): ([20.6, 68.5], np.float64(89.1)), ('uncued', 'ii'): ([1.4, 6.5], np.float64(7.9))}
0 PTupper all cells 399 sess 9 mice 4
   S pred@.2 [0.97 0.78 0.49 0.41 0.23] pred@lick [1.   0.98 1.02 
[... 57 more lines not kept]
```

```
1 control all 1196 10 [26.73 15.4   8.89] [[23.3, 15.0, 7.7], [30.1, 16.0, 10.2]]
1 control mod 937 10 [31.02 14.65  7.42] [[28.0, 14.0, 6.6], [33.9, 15.0, 8.4]]
1 PTupper all 786 6 [25.18 15.57  9.66] [[20.3, 15.0, 7.9], [30.1, 16.0, 11.6]]
1 PTupper mod 560 6 [29.85 14.54  7.9 ] [[24.3, 14.0, 6.4], [34.9, 15.0, 9.7]]
1 PTlower all 938 7 [26.1  15.04  9.14] [[22.5, 14.0, 7.9], [29.8, 16.0, 10.6]]
1 PTlower mod 708 7 [29.78 14.42  7.85] [[26.2, 14.0, 6.6], [34.3, 15.0, 9.0]]
1 IT all 891 10 [21.79 15.7  10.81] [[18.8, 15.0, 9.5], [24.7, 16.0, 12.2]]
1 IT mod 648 10 [25.74 15.15  9.26] [[22.0, 14.0, 8.1], [28.9, 16.0, 10.7]]
[1.4s] 
2 control all 1222 10 [23.24 18.94 10.74] [[20.5, 18.0, 9.2], [26.4, 20.0, 12.1]]
2 control mod 949 10 [26.54 18.14  9.26] [[23.8, 17.0, 8.0], [29.8, 19.0, 10.6]]
2 PTupper all 701 5 [21.58 19.22 11.99] [[15.1, 18.0, 8.9], [28.2, 20.0, 15.2]]
2 PTupper mod 495 5 [25.88 17.98  9.85] [[21.2, 17.0, 7.9], [30.9, 19.0, 11.9]]
2 PTlower all 595 7 [21.34 18.88 11.83] [[17.8, 17.0, 9.8], [25.4, 20.0, 13.9]]
2 PTlower mod 432 7 [26.19 17.53  9.48] [[22.0, 16.0, 7.9], [30.4, 19.0, 11.3]]
2 IT all 904 10 [18.94 19.63 13.36] [[15.8, 19.0, 11.6], [22.0, 20.0, 15.1]]
2 IT mod 654 10 [22.84 18.78 11.21] [[19.0, 18.0, 9.6], [25.9, 20.0, 13.2]]
[2.7s] 
3 control all 999 10 [21.56 22.35 12.29] [[19.0, 21.0, 10.7], [24.5, 23.0, 14.0]]
3 control mod 776 10 [25.23 21.46 10.33] [[22.5, 20.0, 9.0], [28.1, 22.0, 11.8]]
[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; date -u
(timeout 25 curl -s "https://pmc-oa-opendata.s3.amazonaws.com/?list-type=2&prefix=PMC13473605&max-keys=50" | head -c 3000; echo) &
(timeout 25 curl -s -o /dev/null -w "springer %{http_code}\n" "https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-026-74869-1/MediaObjects/41467_2026_74869_MOESM4_ESM.xlsx") &
(timeout 25 curl -s -o /dev/null -w "nature %{http_code}\n" https://www.nature.com/articles/s41467-026-74869-1) &
(timeout 50 curl -s -o dl/epmc.bin -w "epmc %{http_code} %{size_download}\n" "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13473605/supplementaryFiles"; ls -la dl) &
wait
v/bin/python - <<'E'
import pymupdf
d=pymupdf.open('paper/10.1038-s41467-026-74869-1.supp-41467_2026_74869_MOESM1_ESM.pdf')
p=d[24]; r=p.rect; p.get_pixmap(dpi=260,clip=pymupdf.Rect(r.width*.15,r.height*.33,r.width*.8,r.height*.57)).save('p25z.png')
E
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p25z.png"
}
```

Result: the fetched text is not kept.

Result: no output.

**Agent**

The PMC Open Access bucket, which is the official distribution, does hold the paper's supplementary files. The behavioural claims may be testable after all.

**Agent calls Bash**

```bash
cd $TMPDIR; B=https://pmc-oa-opendata.s3.amazonaws.com; curl -s -m 25 "$B/?list-type=2&prefix=PMC13473605" | grep -o '<Key>[^<]*</Key>\|<ETag>[^<]*\|<Size>[^<]*' | tail -26
uv pip install -q --python v/bin/python openpyxl pyxlsb
mkdir -p dl/sd; for i in 4 5 6; do for e in xlsx zip xls; do curl -s -m 60 -f -o dl/sd/M$i.$e "$B/PMC13473605.1/41467_2026_74869_MOESM${i}_ESM.$e" && ls -la dl/sd/M$i.$e; done; done
curl -s -m 20 -f "$B/PMC13473605.1/PMC13473605.1.json" | head -c 1500
```

```
<ETag>&quot;b9b033999451cd861b2b6c06976eda2b&quot;
<Size>177703
<Key>PMC13473605.1/41467_2026_74869_MOESM1_ESM.pdf</Key>
<ETag>&quot;41d838416a93e95b50b30d19be267f95-2&quot;
<Size>15771690
<Key>PMC13473605.1/41467_2026_74869_MOESM2_ESM.pdf</Key>
<ETag>&quot;4a75c5f6dc900de6c1bc67dc122836c7&quot;
<Size>92175
<Key>PMC13473605.1/41467_2026_74869_MOESM3_ESM.pdf</Key>
<ETag>&quot;a68599ceac0bb43ce2adb066f42f2b1b-3&quot;
<Size>23072872
<Key>PMC13473605.1/41467_2026_74869_MOESM4_ESM.xlsx</Key>
<ETag>&quot;23478b817d6d56d54771f0e0ff1b6473&quot;
<Size>97026
<Key>PMC13473605.1/PMC13473605.1.json</Key>
<ETag>&quot;1158e2df5d3ba79ae565dae719e931b0&quot;
<Size>1836
<Key>PMC13473605.1/PMC13473605.1.pdf</Key>
<ETag>&quot;301be5fe4db7c2ffe3cf207a62e4f9c4&quot;
<Size>3930294
[... 9 more lines not kept]
```

**Agent**

Got the Source Data workbook (97 KB, version-pinned at PMC). Now to see what it holds.

**Agent calls Bash**

```bash
cd $TMPDIR; v/bin/python -I - <<'E'
import openpyxl
w=openpyxl.load_workbook('dl/sd/M4.xlsx',data_only=True)
for s in w:
    print('##',s.title,s.dimensions)
    rows=list(s.iter_rows(values_only=True))
    n=0
    for i,r in enumerate(rows):
        v=[(round(x,3) if isinstance(x,float) else x) for x in r[:22]]
        while v and v[-1] is None: v.pop()
        if v and (n<14): print(i+1,v); n+=1
E
```

```
## Fig. 1c A1:K33
1 ['Day0', 'Day1', 'Day2', 'Day3', 'Genotype / Condition']
2 [0.351, 0.556, 0.899, 0.843, 'Control, Light Off']
3 [0.106, 0.231, 0.336, 0.417, 'Control, Light Off']
4 [0.139, 0.371, 0.468, 0.702, 'Control, Light Off']
5 [0.135, 0.497, 0.556, 1.182, 'Control, Light Off']
6 [0.244, 0.745, 0.521, 0.503, 'Control, Light Off']
7 [0.174, 0.217, 0.392, 0.305, 'Control, Light Off']
8 [0.191, 0.448, 0.394, 0.604, 'Control, Light On']
9 [0.118, 0.16, 0.552, 0.867, 'Control, Light On']
10 [0.179, 0.489, 0.742, 1.154, 'Control, Light On']
11 [0.119, 0.406, 0.67, 1.051, 'Control, Light On']
12 [0.129, 0.386, 0.709, 1.325, 'Control, Light On']
13 [0.354, 0.197, 0.406, 0.547, 'Control, Light On']
14 [0.155, 0.403, 0.905, 2.065, 'Control, Light On']
## Fig.1d A1:DA18
1 ['Animal', 'Light Condition', 'TrialType']
2 [None, None, None, 'Time axis (s)', 0, 0.05, 0.1, 0.15, 0.2, 0.25, 0.3, 0.35, 0.4, 0.45, 0.5, 0.55, 0.6, 0.65, 0.7, 0.75, 0.8, 0.85]
3 ['SM77', 'Light on', 'Cue', None, 0.039, 0.256, 0.308, 0.297, 0.072, 0.007, 0.006, 0.004, 0.003, 0, 0, 0, 0, 0.001, 0.001, 0.001, 0, 0]
4 ['SM77', 'Light on', 'NoCue', None, 0.05, 0.042, 0.042, 0.042, 0.05, 0.033, 0.025, 0, 0.008, 0.025, 0.033, 0.033, 0.017, 0.017, 0.008, 0.033, 0.05, 0.05]
[... 208 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; v/bin/python -I - <<'E'
import openpyxl,collections
w=openpyxl.load_workbook('dl/sd/M4.xlsx',data_only=True)
print(w.sheetnames)
for s in w:
    rows=list(s.iter_rows(values_only=True)); head=rows[0]
    lab=collections.Counter()
    for r in rows[1:]:
        lab[tuple(x for x in r if isinstance(x,str) and len(x)<60)]+=1
    print('##',s.title,len(rows),dict(list(lab.items())[:22]))
    for i,r in enumerate(rows):
        for x in r:
            if isinstance(x,str) and len(x)>=60: print('  NOTE',i+1,x[:300])
def show(t,a,b):
    for i,r in enumerate(w[t].iter_rows(min_row=a,max_row=b,values_only=True),a):
        v=[(round(x,4) if isinstance(x,float) else x) for x in r[:14]]
        if any(x is not None for x in v): print(i,v)
show('SupFig. 13a',1,34); show('Fig. 1e',14,45); show('Fig. 1e',925,936); show('SupFig. 1k',1,18); show('Fig. 1c',14,33); show('Fig.1d',14,18); show('SupFig. 1j',300,313)
E
```

```
['Fig. 1c', 'Fig.1d', 'Fig. 1e', 'Fig. 1f', 'Fig. 2c', 'Fig. 2g', 'Fig. 2h', 'Fig. 2j', 'Fig3-6', 'SupFig. 1g', 'SupFig. 1h', 'SupFig. 1i', 'SupFig. 1j', 'SupFig. 1k', 'SupFig. 1l', 'SupFig. 13a']
## Fig. 1c 33 {('Control, Light Off',): 6, ('Control, Light On',): 7, ('ALM bulk, Light Off',): 7, ('ALM bulk, Light On',): 6, ('M1 bulk, Light On',): 4, (): 2}
  NOTE 33 If mice reached a 1.8 s delay before 6 days of the delay training, the training was stopped, and the lick timing on the last behavior session was duplicated for analysis
## Fig.1d 18 {('Time axis (s)',): 1, ('SM77', 'Light on', 'Cue'): 1, ('SM77', 'Light on', 'NoCue'): 1, ('SM78', 'Light on', 'Cue'): 1, ('SM78', 'Light on', 'NoCue'): 1, ('SM79', 'Light off', 'Cue'): 1, ('SM79', 'Light off', 'NoCue'): 1, ('SM80', 'Light on', 'Cue'): 1, ('SM80', 'Light on', 'NoCue'): 1, ('SM81', 'Light off', 'Cue'): 1, ('SM81', 'Light off', 'NoCue'): 1, ('SM82', 'Light off', 'Cue'): 1, ('SM82', 'Light off', 'NoCue'): 1, ('SM84', 'Light off', 'Cue'): 1, ('SM84', 'Light off', 'NoCue'): 1, ('SM88', 'Light off', 'Cue'): 1, ('SM88', 'Light off', 'NoCue'): 1}
## Fig. 1e 936 {('PAAIP2',): 20, ('WT',): 915}
## Fig. 1f 14 {('WT',): 6, ('cKO',): 6, (): 1}
  NOTE 14 If mice reached a 1.8 s delay before 6 days of the delay training, the training was stopped, and the lick timing on the last behavior session was duplicated for analysis
## Fig. 2c 113 {('Control, Light Off',): 6, ('Control, Light On',): 7, ('ALM bulk, Light Off',): 7, ('ALM bulk, Light On',): 6, ('PT all, Light Off',): 5, ('PT all, Light On',): 4, ('PTupper, Light Off',): 6, ('PTupper, Light On',): 10, ('PTlower, Light Off',): 6, ('PTlower, Light On',): 6, ('L2/3 IT, Light Off',): 6, ('L2/3 IT, Light On',): 6, ('L5 IT, Light Off',): 8, ('L5 IT, Light On',): 10, ('CT, Light Off',): 6, ('CT, Light On',): 7, (): 6}
  NOTE 113 If mice reached a 1.8 s delay before 6 days of the delay training, the training was stopped, and the lick timing on the last behavior session was dupli
[... 150 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > a5.py <<'E'
from pre import *
rows=[]
for s in S:
    if s['group']!='expert' and s['day'] in (0,1,2,3):
        m,nr,k,_=alm.engaged_lick_times(s); rows.append((s['group'],s['animal'],s['day'],m,k))
b=pd.DataFrame(rows,columns=['g','a','day','m','k']); print(b.pivot_table(index=['g','a'],columns='day',values='m').round(4)); print(b.k.describe())
print((C.pyr&keep&(C.group=='IT')&(C.animal!='SM252')&C.day.between(1,3)).sum())
E
v/bin/python a5.py
```

```
day                 0       1       2       3
g       a                                    
IT      SM241  0.1246  0.2977  0.2590  0.6915
        SM251  0.1617  0.2775  0.4087  0.6067
        SM252  0.1225  0.4716  0.7101  0.3952
        SM261  0.1362  0.4671  0.2528  0.6211
        SM413  0.1446  0.4753  0.8564  1.0483
        SM414  0.1488  0.3964  0.4488  0.5328
        SM415  0.2074  0.5257  0.4603  1.2196
        SM536  0.3212  0.3742  0.5405  0.4912
        SM537  0.1238  0.5478  0.5226  0.7652
        SM538  0.3709  0.4160  0.4502  0.5107
PTlower SM179  0.1517  0.2499  0.2283  0.1951
        SM187  0.1869  0.3532  0.2255  0.5356
        SM192  0.1950  0.3367  0.2615  0.2510
        SM228  0.1364  0.2974  0.4273  0.7028
        SM258  0.3082  0.2212  0.2132  0.2338
        SM259  0.1993  0.2628  0.1921  0.2083
        SM260  0.1359  0.1852  0.3125  0.1571
PTupper SM166  0.1371  0.2481  0.2800  0.2909
[... 26 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat >> entries/majumder-2026/alm.py <<'E'


# ---------------------------------------------------------------- outside inputs

SOURCE_DATA = "https://pmc-oa-opendata.s3.amazonaws.com/PMC13473605.1/41467_2026_74869_MOESM4_ESM.xlsx"
SOURCE_MD5 = "23478b817d6d56d54771f0e0ff1b6473"


def source_data():
    """The paper's Source Data workbook, streamed from the PMC Open Access bucket (article version 1)
    and checked against its MD5. One data frame per sheet."""
    import hashlib
    import io
    raw = _get(SOURCE_DATA).content
    if hashlib.md5(raw).hexdigest() != SOURCE_MD5:
        raise ValueError("the Source Data file is not the pinned one")
    return pd.read_excel(io.BytesIO(raw), sheet_name=None)


def by_group(sheet, days, label=None):
    """Mice by days per group of a Source Data sheet."""
    label = label or [c for c in sheet.columns if str(c).startswith("Genotype")][0]
    d = sheet[sheet[label].notna() & sheet[days[0]].notna()]
    return {k: v[days].astype(float).to_numpy() for k, v in d.groupby(label, sort=False)}
E
cat > $TMPDIR/a6.py <<'E'
from pre import *
SD=alm.source_data(); tick('sd')
D4=['Day0','Day1','Day2','Day3']; D7=[f'Day{i}' for i in range(7)]
def cmp(G,a,b,rng): return [alm.boot_mean_diff(rng,G[a][:,i],G[b][:,i]) for i in range(G[a].shape[1])]
g=alm.by_group(SD['Fig. 2c'],D4); r=np.random.default_rng(0)
print({k:v.shape for k,v in g.items()})
for k in ['Control','ALM bulk','PT all','PTupper','PTlower','L2/3 IT','L5 IT','CT']:
    a,b=k+', Light Off',k+', Light On'; print(k,np.round(cmp(g,a,b,r),4),(g[b].mean(0)-g[a].mean(0)).round(2))
c=alm.by_group(SD['Fig. 1c'],D4); m='M1 bulk, Light On'
for k in ('Control, Light Off','Control, Light On','ALM bulk, Light On'): print('M1 v',k,np.round(cmp(c,k,m,r),4))
f=alm.by_group(SD['Fig. 1f'],D4); print('1f',np.round(cmp(f,'WT','cKO',r),4))
h=alm.by_group(SD['Fig. 2g'],D7); print('2g',np.round(cmp(h,'PTupper Control','PTupper CRISPR',r),4),np.round(cmp(h,'IT Control','IT CRISPR',r),4))
q=alm.by_group(SD['Fig. 2h'],D7)
for t in ('PT upper','IT','CT'): print('2h',t,np.round(cmp(q,t+', Light Off',t+', Light On',r),4),np.round(cmp(q,t+', Unconjugated control',t+', Light On',r),4))
j=alm.by_group(SD['Fig. 2j'],D7); K=list(j); print([(x,len(j[x])) for x in K]); 
print('PT-ctl',np.round(cmp(j,K[1],K[2],r),4),'IT-ctl',np.round(cmp(j,K[1],K[0],r),4),'PT-IT',np.round(cmp(j,K[2],K[0],r),4))
x=alm.by_group(SD['SupFig. 1g'],D4)
for k in ['Control','ALM bulk','PT all','PTupper','PTlower','L2/3 IT','L5 IT','CT']: print('CV',k,np.round(cmp(x,k+', Light Off',k+', Light On',r),4))
k=alm.by_group(SD['SupFig. 1k'],D4,'Light Condition'); L=list(k); print('1k',np.round(cmp(k,L[0],L[1],r),4))
s=SD['SupFig. 1j']; 
for n,v in s.groupby('Group'): 
    p=np.polyfit(v.Mean.astype(float),v.Std.astype(float),1); print(n,len(v),p)
d6={'2g':np.r_[h['PTupper Control'][:,6],h['IT Control'][:,6]],'2h off':np.concatenate([q[t+', Light Off'][:,6] for t in('PT upper','IT','CT')]),'2h unc':np.concatenate([q[t+', Unconjugated control'][:,6] for t in('PT upper','IT','CT')]),'2j':j[K[1]][:,6]}
for n in range(1,5):
    for cc in itertools.combinations(d6,n):
        v=np.concatenate([d6[z] for z in cc]); print(cc,len(v),v.mean().round(3),(v.std(ddof=1)/len(v)**.5).round(3))
e=SD['Fig. 1e'].iloc[:,:3]; pa=e[e.Group=='PAAIP2']; dd=(pa.PostMedianLicktime-pa.PreMedianLicktime).astype(float).values; print(e.columns.tolist(),dd.mean(),np.median(dd),alm.p_two(r.choice(dd,(10000,20)).mean(1)),stats.wilcoxon(dd).pvalue, alm.p_two(np.median(r.choice(dd,(10000,20)),1)))
F=alm.model_field()
sa=np.pi/4; amps=220-22.5*np.arange(6); t,X,Y=alm.model_run(F,amps,sa-np.pi*.1-np.pi*.01*np.arange(6)); print(*[np.round(z,3) for z in alm.model_measures(t,X,Y)],Y[-1])
t,X,Y=alm.model_run(F,150-22.5*np.arange(4),sa); print(*[np.round(z,3) for z in alm.model_measures(t,X,Y)],Y[-1])
A=np.arange(20,400,.5)
for an in (0,.075,.15):
    t,X,Y=alm.model_run(F,A,sa-np.pi*an); lt,_,_=alm.model_measures(t,X,Y); print(an,np.nanmax(lt),A[np.nanargmax(lt)],A[np.isfinite(lt)].min(), 'nan above thr',np.isnan(lt[A>A[np.isfinite(lt)].min()]).sum())
tick()
E
$TMPDIR/v/bin/python $TMPDIR/a6.py
```

```
Exit code 1
[0.3s] sd
{'Control, Light Off': (6, 4), 'Control, Light On': (7, 4), 'ALM bulk, Light Off': (7, 4), 'ALM bulk, Light On': (6, 4), 'PT all, Light Off': (5, 4), 'PT all, Light On': (4, 4), 'PTupper, Light Off': (6, 4), 'PTupper, Light On': (10, 4), 'PTlower, Light Off': (6, 4), 'PTlower, Light On': (6, 4), 'L2/3 IT, Light Off': (6, 4), 'L2/3 IT, Light On': (6, 4), 'L5 IT, Light Off': (8, 4), 'L5 IT, Light On': (10, 4), 'CT, Light Off': (6, 4), 'CT, Light On': (7, 4)}
Control [0.7718 0.367  0.3248 0.0396] [-0.01 -0.08  0.1   0.43]
ALM bulk [8.888e-01 3.018e-01 2.000e-04 2.000e-04] [-0.   -0.06 -0.4  -0.73]
PT all [2.758e-01 2.094e-01 6.400e-03 2.000e-04] [ 0.05 -0.08 -0.24 -0.67]
PTupper [5.860e-01 5.498e-01 1.700e-02 2.000e-04] [ 0.02 -0.05 -0.34 -0.67]
PTlower [8.716e-01 3.300e-02 3.800e-03 2.000e-04] [-0.01 -0.18 -0.44 -0.95]
L2/3 IT [0.0736 0.2984 0.2876 0.9408] [0.02 0.08 0.12 0.02]
L5 IT [0.812  0.2682 0.6604 0.855 ] [0.   0.05 0.05 0.03]
CT [0.6312 0.035  0.2588 0.0576] [0.01 0.14 0.11 0.32]
M1 v Control, Light Off [0.317  0.5384 0.349  0.4528]
M1 v Control, Light On [0.442  0.793  0.7882 0.1638]
M1 v ALM bulk, Light On [9.812e-01 9.040e-02 2.000e-04 2.000e-04]
1f [0.8518 0.0388 0.0036 0.0084]
2g [2.902e-01 4.778e-01 1.166e-01 4.000e-04 2.160e-02 9.000e-03 2.000e-04] [0.4954 0.1754 0.6688 0.5064 0.0462 0.102  0.4252]
2h PT upper [2.488e-01 3.058e-01 2.000e-04 7.000e-03 6.000e-04 6.000e-04 2.000e-04] [4.776e-01 3.400e-03 2.000e-04 2.000e-04 2.000e-04 2.000e-04 2.000e-04]
2h IT [0.0712 0.1282 0.1202 0.4636 0.8744 0.6668 0.4962] [0.7392 0.545  0.1782 0.36   0.6172 0.9788 0.7236]
2h CT [0.289  0.0214 0.9762 0.3946 0.3064 0.3892 0.8744] [0.5232 0.4668 0.6828 0.8736 0.9584 0.4994 0.9334]
[('IT PlexinD1-CreER;CamKIIa fl/fl', 7), ('Control (CaMKIIα fl/fl)', 11), ('PT Fezf2-CreER;CamKIIa fl/fl', 7)]
[... 42 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
p='entries/majumder-2026/alm.py'
s=open(p).read()
s=s.replace('def model_run(field, amp, ang, dt=0.001, steps=3000, onset=0.5, dur=0.2):','def model_run(field, amp, ang, ramp=True, dt=0.001, steps=3000, onset=0.5, dur=0.2):')
s=s.replace('''    Returns time from the cue, x (invariant axis) and y (predictive axis)."""
    U, V = field
''','''    ramp=True: the input is full for the first 40 ms and then falls linearly to 0 at 200 ms, as the code
    has it (common_range = 0.2 is used there as a fraction of the 200 ms). ramp=False: constant for 200 ms,
    as the Methods say ("The amplitude was constant and lasted for 200 ms").
    Returns time from the cue, x (invariant axis) and y (predictive axis)."""
    U, V = field
''')
s=s.replace('''        xq, yq = np.ceil(xi).astype(int), np.ceil(yi).astype(int)
''','''        xq, yq = np.minimum(np.ceil(xi), 40).astype(int), np.minimum(np.ceil(yi), 40).astype(int)
''')
s=s.replace('''        on = onset / dt <= t <= onset / dt + dur / dt
''','''        on = float(onset / dt <= t <= onset / dt + dur / dt)
        if ramp and on:
            on = 1 - max(t - (onset / dt + dur / dt * dur), 0) / (dur / dt * (1 - dur))
''')
open(p,'w').write(s)
E
cat > $TMPDIR/a7.py <<'E'
from pre import *
F=alm.model_field(); sa=np.pi/4
for ramp in (True,False):
    t,X,Y=alm.model_run(F,220-22.5*np.arange(6),sa-np.pi*.1-np.pi*.01*np.arange(6),ramp); print(ramp,*[np.round(z,3) for z in alm.model_measures(t,X,Y)],Y[-1].round(2),X.max(0).round(1))
    t,X,Y=alm.model_run(F,150-22.5*np.arange(4),sa,ramp); print(' ang0',*[np.round(z,3) for z in alm.model_measures(t,X,Y)],Y[-1].round(2))
    A=np.arange(20,300,.5)
    for an in (0,.075,.15):
        t,X,Y=alm.model_run(F,A,sa-np.pi*an,ramp); lt,_,_=alm.model_measures(t,X,Y); thr=A[np.isfinite(lt)].min(); print(an,np.nanmax(lt),A[np.nanargmax(lt)],thr,'nan above',np.isnan(lt[A>thr]).sum(), X.max(), lt[np.isin(A,[100,150,200,250])])
s=alm.source_data()['SupFig. 1j']; r=np.random.default_rng(0)
for n,v in s.groupby('Group'):
    m,sd=v.Mean.astype(float).values,v.Std.astype(float).values
    i=r.integers(0,len(m),(2000,len(m))); b=np.array([np.polyfit(m[k],sd[k],1)[0] for k in i]); print(n,np.polyfit(m,sd,1),b.mean(),np.percentile(b,[5,50,95]),'thru0',(m*sd).sum()/(m*m).sum(),'theil',stats.theilslopes(sd,m)[:2],'inv',1/np.polyfit(sd,m,1)[0])
v=s[s.Group=='Expert']; print(v.sort_values('Mean').to_string())
E
$TMPDIR/v/bin/python $TMPDIR/a7.py
```

```
True [0.449 0.557 0.682 0.837 1.026   nan] [0.228 0.257 0.293 0.333 0.365 0.444] [1.762 1.6   1.447 1.268 1.01  0.645] [15.4  15.4  15.4  15.4  15.4   1.52] [22.1 20.5 18.9 16.9 15.5 10.2]
 ang0 [0.242 0.505 0.84    nan] [ 0.031  0.048  0.004 -0.047] [1.418 1.193 0.831 0.535] [15.4  15.4  15.4   1.52]
0 0.9040000000000001 103.5 103.5 nan above 0 24.242859137269665 [  nan 0.242 0.109 0.08 ]
0.075 0.9730000000000001 111.0 111.0 nan above 0 28.41656590596373 [  nan 0.572 0.309 0.119]
0.15 1.1540000000000001 122.5 122.5 nan above 0 31.981509556380505 [  nan 0.957 0.807 0.784]
False [0.131 0.154 0.186 0.674 0.764 0.915] [0.274 0.296 0.324 0.352 0.383 0.418] [3.07  2.712 2.388 2.073 1.76  1.423] [21.79 15.4  15.4  15.4  15.4  15.4 ] [37.6 33.8 30.4 26.9 23.4 19.4]
 ang0 [0.127 0.15  0.184 0.5  ] [-0.022 -0.011  0.012  0.022] [2.137 1.836 1.547 1.174] [15.4 15.4 15.4 15.4]
0 0.954 63.5 63.5 nan above 0 42.70223108530176 [0.193 0.127 0.095 0.075]
0.075 1.034 68.5 68.5 nan above 0 50.63479784097316 [0.542 0.167 0.125 0.1  ]
0.15 2.234 203.0 76.5 nan above 7 56.98530807448209 [0.964 0.815 1.394 0.167]
During Learning [0.491632  0.0185858] 0.4936746788383009 [0.43366896 0.49215213 0.55526506] thru0 0.5089884454237813 theil (np.float64(0.4905831598945195), np.float64(-0.02150641694909705)) inv 0.7412241659653005
Expert [ 1.90614188 -0.84082175] 1.9126430018763692 [1.56044658 1.92139191 2.2306091 ] thru0 0.844540545126722 theil (np.float64(2.106575527589582), np.float64(-0.9926360636765303)) inv 2.99443643950702
paAIP2 [ 0.54218267 -0.03128283] 0.5443367630162175 [0.45479985 0.54150264 0.64457697] thru0 0.42882417509673365 theil (np.float64(0.5007765376150417), np.float64(-0.024973918763564168)) inv 0.8010112857387057
         Mean       Std   Group
202  0.497219  0.117081  Expert
174  0.547800  0.387795  Expert
175  0.554612  0.414417  Expert
160  0.562513  0.205603  Expert
162  0.605926  0.160639  Expert
201  0.615400  0.377003  Expert
[... 52 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/nb; cat > $TMPDIR/nb/part1.py <<'E'
cells=[]
def md(s,tags=None): cells.append(('markdown',s.strip('\n'),tags or []))
def code(s,*tags): cells.append(('code',s.strip('\n'),list(tags)))

md("""@@HEADER@@""")

code('''
import os
for v in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[v] = "1"
import time
import warnings

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

import alm

warnings.filterwarnings("ignore", category=RuntimeWarning)
pd.set_option("display.width", 230, "display.max_columns", 40, "display.max_rows", 220)
COL = {"day 0": "#777777", "days 1-2": "#0072B2", "day 3": "#56B4E9", "expert": "#000000",
       "control": "#000000", "PTupper": "#009E73", "PTlower": "#CC79A7", "IT": "#0072B2"}
started = time.time()
everything = alm.load_all()
S = [s for s in everything if s["group"] != "expert 1.5 s" and s["stage"] != "other"]
for s in S:
    alm.features(s)
C = alm.cell_table(S)
OFFSET = np.r_[0, np.cumsum([s["n_units"] for s in S])]
RATE_OK = (C.rate >= 0.1).to_numpy()                       # M1
PYR = C.pyr.to_numpy() & RATE_OK
FSU = C.fs.to_numpy() & RATE_OK
ANIMAL, SESSION = C.animal.to_numpy(), C.session.to_numpy()
print(f"{len(everything)} files listed and read from DANDI:{alm.DANDISET}/{alm.VERSION}, {len(S)} analysed, in {time.time() - started:.0f} s")
''')

md("""
## Data check

What the files hold, by group, and the checks of the metadata against the values.
""")
code('''
files = pd.DataFrame([dict(label=s["label"], mouse=s["animal"], units=s["n_units"], pyramidal=(s["width"] > 0.5).sum(),
        fast_spiking=(s["width"] < 0.35).sum(), trials=s["n_trials"], delay_min=np.nanmin(s["delay"]), delay_max=np.nanmax(s["delay"]),
        light_trials=int(s["stim"].sum()), strain=s["strain"]) for s in everything])
print(files.groupby("label").agg(files=("mouse", "size"), mice=("mouse", "nunique"), units=("units", "sum"), pyramidal=("pyramidal", "sum"),
      fast_spiking=("fast_spiking", "sum"), trials=("trials", "sum"), delay_min=("delay_min", "min"), delay_max=("delay_max", "max"),
      light_trials=("light_trials", "sum")).to_string())
print("\\nMice in the dataset:", files.mouse.nunique())
print("\\nSessions per training day (day 0 = last session with the delay fixed at 0.1 s):")
tr = [s for s in everything if not s["group"].startswith("expert")]
print(pd.crosstab([s["group"] for s in tr], [s["day"] for s in tr]).to_string())
print("Control mice without a day 0 file:", sorted({s["animal"] for s in tr if s["group"] == "control"} - {s["animal"] for s in tr if s["day"] == 0}))
print("Session left out (cue association before day 0):", [s["session"] for s in everything if s["stage"] == "other"])
print("\\nCells passing the 0.1 spikes/s rule, pyramidal (width > 0.5 ms):")
print(C[PYR].groupby(["group", "day"]).size().unstack().fillna(0).astype(int).to_string())
print("Units below 0.1 spikes/s in the analysed files:", int((~RATE_OK).sum()), "of", len(C))
print("\\nTrial columns:", everything[0]["trial_columns"], "\\nUnit columns:", everything[0]["unit_columns"],
      "\\nNon-empty data groups besides units and trials:", sorted({x for s in everything for x in s["sections"]}) or "none")
''', 'sanity')
code('''
# Trial table against its own definitions, and ranges of every variable used.
q = {"trials": 0, "cue trials with a lick": 0, "cue trials flagged NoLick": 0, "no-cue trials": 0, "cue trials with neither a lick time nor the NoLick flag": 0,
     "trials without a cue onset": 0, "trials not flagged GoodTrials": 0, "rewarded trials with a lick before the delay": 0, "light trials": 0}
lick = []
for s in S:
    c = ~s["nocue"]
    q["trials"] += s["n_trials"]; q["cue trials with a lick"] += int((c & s["cuelick"]).sum()); q["cue trials flagged NoLick"] += int((c & s["nolick"]).sum())
    q["no-cue trials"] += int(s["nocue"].sum()); q["cue trials with neither a lick time nor the NoLick flag"] += int((c & np.isnan(s["fl"]) & ~s["nolick"]).sum())
    q["trials without a cue onset"] += int(np.isnan(s["cue_on"]).sum()); q["trials not flagged GoodTrials"] += int((~s["good"]).sum())
    q["rewarded trials with a lick before the delay"] += int((s["rewarded"] & (s["fl"] < s["delay"])).sum()); q["light trials"] += int(s["stim"].sum())
    lick.append(s["fl"][s["cuelick"]])
print(pd.Series(q).to_string())
lick = np.concatenate(lick)
print("First lick after the cue (s), percentiles 0, 1, 50, 99, 100:", np.percentile(lick, [0, 1, 50, 99, 100]).round(3))
print("Cue onset after start_time (s):", np.unique(np.round(np.concatenate([s["cue_on"][~np.isnan(s["cue_on"])] for s in S]), 3)))
print("Spacing of start_time (s):", np.unique(np.concatenate([np.diff(s["start"]) for s in S]).round(3)), "(a made-up clock; ActualTrialOnsetTime holds the real one)")
print("Spike width (ms):", C.width.min().round(2), "to", C.width.max().round(2), "; cell_type label agrees with the width rule in",
      f"{np.mean(np.concatenate([(s['cell_type'] == 'Regular spiking') == (s['width'] > 0.5) for s in S])):.3f} of units")
print("Mean rate per unit (spikes/s), percentiles 0, 5, 50, 95, 100:", np.percentile(C.rate, [0, 5, 50, 95, 100]).round(2))

# Clock: multi-unit rate around the cue in cue and in no-cue trials (20 ms bins, all analysed sessions).
raw = np.array([s["mua_raw"][:2] for s in S])
edges = np.arange(-0.2, 0.301, 0.02)
base = raw[:, :, :10].mean(2, keepdims=True)
z = (raw / base).mean(0)
print("\\nMulti-unit rate relative to baseline, by time from cue_onset (bin start, s):")
print(pd.DataFrame(z.T, index=edges[:-1].round(2), columns=["cue trials", "no-cue trials"]).round(2).T.to_string())
up = (raw / base)[:, 0, 13:16].mean(1)
print("Sessions whose rate at 0.06 to 0.12 s after the cue exceeds baseline by 10%:", int((up > 1.1).sum()), "of", len(S), "; lowest:", up.min().round(2))
''', 'sanity')
code('''
# Recordings or units deposited twice: identical first lick times, or identical first 300 spike times.
seen, pairs = {}, []
for s in everything:
    key = np.round(np.nan_to_num(s["fl"][:100]), 4).tobytes()
    if key in seen: pairs.append((seen[key], s["session"]))
    seen[key] = s["session"]
finger = pd.Series([f for s in S for f in s["fingerprint"]])
print("Pairs of sessions with the same first 100 lick times:", pairs or "none")
print("Units sharing their first 300 spike times with another unit:", int(finger.duplicated(keep=False).sum()), "of", len(finger))

# Are these the paper's recordings, on the days worked out above? The Source Data sheet of Supplementary Fig. 13a
# gives the median lick time per mouse and day without mouse names; each deposited mouse is matched to its nearest row.
SD = alm.source_data()
D4 = ["Day0", "Day1", "Day2", "Day3"]
paper_rows = alm.by_group(SD["SupFig. 13a"], D4)
B = pd.DataFrame([dict(group=s["group"], animal=s["animal"], day=s["day"], lick=alm.engaged_lick_times(s)[0], n=alm.engaged_lick_times(s)[2],
                       window=alm.engaged_lick_times(s)[3]) for s in S if s["group"] != "expert"])
rows = []
for (g, a), d in B.groupby(["group", "animal"]):
    v = d.set_index("day").lick.reindex(range(4)).to_numpy()
    dist = np.nanmedian(np.abs(paper_rows[g] - v), axis=1)
    rows.append([g, a, int(np.argmin(dist)), *np.abs(paper_rows[g][np.argmin(dist)] - v)])
match = pd.DataFrame(rows, columns=["group", "mouse", "row", "day0", "day1", "day2", "day3"])
print("\\nAbsolute difference (s) between the median lick time here (M13) and the nearest row of the paper's sheet:")
print(match.round(3).to_string(index=False))
print("Rows matched once each, per group:", {g: bool(d.row.is_unique) for g, d in match.groupby("group")}, "; median difference over sessions (s):", np.nanmedian(match[D4_ := ["day0", "day1", "day2", "day3"]]).round(4))
''', 'sanity')
md("""@@SANITY@@""")

code('''
# Finding: which of the paper's recordings are in the files.
have = pd.DataFrame([dict(label=s["label"], mouse=s["animal"], day=s["day"]) for s in everything])
print(have.groupby("label").mouse.nunique().to_string())
wt = have[have.label == "WT during learning"]
print("Control mice in training:", wt.mouse.nunique(), "(paper 30); training days present:", sorted(int(d) for d in wt.day.unique()), "(paper 0 to 6)")
print("Descriptions of virus or light in the files:", sorted({s["ogen"] for s in everything}))
print("Unit and electrode labels of cell class:", sorted({c for s in everything for c in np.unique(s["cell_type"])}), "(no opto-tag)")
''', 'finding-recordings-missing')
code('''
# Finding: light trials in mice labelled "WT", with nothing that says what the light did.
rows = []
for s in everything:
    if s["stim"].any():
        rows.append(dict(session=s["session"], label=s["label"], strain=s["strain"], light_trials=int(s["stim"].sum()), trials=s["n_trials"],
                         ogen_description=s["ogen"], location_of_light="NA"))
print(pd.DataFrame(rows).groupby(["label", "strain", "ogen_description"]).agg(sessions=("session", "size"), light_trials=("light_trials", "sum"), trials=("trials", "sum")).to_string())
for s in S:
    if s["stim"].any():
        c, _, l = s["mua_raw"]
        print(s["session"], s["strain"], f"multi-unit rate (spikes/s) 0 to 0.2 s after the cue: {c[10:20].mean():.0f} without light, {l[10:20].mean():.0f} with light; before the cue {c[:10].mean():.0f} and {l[:10].mean():.0f}")
''', 'finding-light-trials')
code('''
# Finding: the counts the paper prints are met only when one IT mouse and one expert mouse are left out.
d13 = C.day.between(1, 3).to_numpy()
for group, days, left_out in (("IT", d13, "SM252"), ("expert", np.ones(len(C), bool), "ZY93")):
    m = PYR & (C.group == group).to_numpy() & days
    print(group, "pyramidal cells:", int(m.sum()), "from", len(set(ANIMAL[m])), "mice; without", left_out + ":", int((m & (ANIMAL != left_out)).sum()),
          "; per day:", C[m & (ANIMAL != left_out)].groupby("day").size().tolist())
print("Paper: IT 741 (235, 270, 236 on days 1, 2, 3) from 10 mice; expert 1623 from 5 mice")
''', 'finding-counts')

md("""
## Shared measures

The functions below only arrange calls to the helper module for the claims' sections. Every claim draws
its own random trials, folds and bootstrap samples from its own seed (`alm.seeds`), and repeats them
under four more seeds. Tables show one row per seed, the claim's own first.
""")
code('''
STAGES = ["day 0", "days 1-2", "day 3", "expert"]
GROUPS = ["control", "PTupper", "PTlower", "IT"]
CT = alm.CENTERS


def stage_mask(stage, cells=PYR):
    g = "expert" if stage == "expert" else "control"
    return cells & (C.group == g).to_numpy() & (C.stage == stage).to_numpy()


def group_mask(group, days=(1, 2, 3), cells=PYR):
    return cells & (C.group == group).to_numpy() & C.day.isin(days).to_numpy()


def weights(sd, mask, k=0, n=1000):
    return alm.boot_weights(np.random.default_rng(sd + k), ANIMAL[mask], SESSION[mask], n)


def tuning(x, mask, sd, k=0, feat=0, base=1):
    """M6: grand average of (rate - baseline) per lick bin over the cells in mask, line fit, bootstrap."""
    r = (x[mask][:, :, feat] - x[mask][:, :, base]).astype(float)
    shown = alm.shown_bins(r)[:-1]
    point = np.where(shown, np.nanmean(r[:, :-1], 0), np.nan)
    W = weights(sd, mask, k)
    B = np.where(shown, alm.wmean(W, r[:, :-1]), np.nan)
    slope, icpt = alm.line(point)
    bs, bi = alm.line(B)
    has = np.isfinite(r[:, -1]).mean()
    nolick, bn = np.nanmean(r[:, -1]) if has else np.nan, alm.wmean(W, r[:, -1])
    return dict(n=int(mask.sum()), r=r, shown=shown, point=point, B=B, slope=slope, icpt=icpt, bs=bs, bi=bi, nolick=nolick, bn=bn, has=has, W=W)


def kw(v, group, unit_levels):
    """Kruskal-Wallis p over the groups with cells, session means and animal means as the unit (O4)."""
    d = pd.DataFrame(dict(v=np.asarray(v, float), g=group, s=unit_levels[0], a=unit_levels[1])).dropna()
    out = [stats.kruskal(*[x.v for _, x in d.groupby("g")]).pvalue if d.v.nunique() > 2 else np.nan]
    for u in ("s", "a"):
        m = d.groupby(["g", u]).v.mean().reset_index()
        out.append(stats.kruskal(*[x.v for _, x in m.groupby("g")]).pvalue)
    return dict(zip(("cells", "sessions", "animals"), out))


def against_day0(v, sd, cells, stat=alm.wmean, stages=STAGES):
    """Statistic per stage, and the two-sided bootstrap p of each later stage against day 0 (M8)."""
    est = {}
    for k, st in enumerate(stages):
        m = stage_mask(st, cells) & np.isfinite(v)
        W = weights(sd, m, k)
        one = np.ones((1, m.sum()), np.float32)
        est[st] = (stat(one, v[m])[0], stat(W, v[m]), int(m.sum()))
    p = {st: alm.p_two(est[st][1] - est[stages[0]][1]) for st in stages[1:]}
    return est, p


def show(rows, digits=3):
    print(pd.DataFrame(rows).round(digits).to_string(index=False))
''')

# ---------------------------------------------------------------- recording counts
md("""@@Q:recording-counts@@""")
code('''
n_group = {"control mice in training": group_mask("control", (0, 1, 2, 3)), "expert": PYR & (C.group == "expert").to_numpy(),
           "PTupper paAIP2": group_mask("PTupper"), "PTlower paAIP2": group_mask("PTlower"), "IT paAIP2": group_mask("IT")}
paper_n = {"control mice in training": (8251, 30), "expert": (1623, 5), "PTupper paAIP2": (826, 6), "PTlower paAIP2": (986, 7), "IT paAIP2": (741, 10)}
rows = []
for k, m in n_group.items():
    mice = len(set(ANIMAL[m]))
    rows.append(dict(group=k, cells=int(m.sum()), paper=paper_n[k][0], within_10pct=abs(m.sum() - paper_n[k][0]) <= 0.1 * paper_n[k][0],
                     mice=mice, paper_mice=paper_n[k][1], mice_ok=abs(mice - paper_n[k][1]) <= 0.1 * paper_n[k][1], cells_without_the_rate_rule=int((C.pyr & (C.index.isin(C.index[m]) | (~RATE_OK & C.group.isin(C.group[m].unique()) & C.stage.isin(C.stage[m].unique())))).sum())))
show(rows)
print("\\nPer day, here and in Supplementary Table 3:")
per = C[PYR].groupby(["group", "day"]).size()
for g, t in (("control", [2000, 1204, 1363, 1366]), ("PTupper", [247, 290, 289]), ("PTlower", [388, 266, 332]), ("IT", [235, 270, 236])):
    first = 0 if g == "control" else 1
    print(f"  {g:8s} days {first} to 3:", [int(per[g, d]) for d in range(first, 4)], " paper", t)
print("Control days 4 to 6 (paper 771, 836, 711): no files")
''', 'claim:recording-counts')
md("""@@R:recording-counts@@""")

# ---------------------------------------------------------------- task modulated
md("""@@Q:figs9a-task-modulated-stable@@""")
code('''
cid = "figs9a-task-modulated-stable"
rows = []
for sd, mod in zip(alm.seeds(cid), alm.modulations(S, alm.seeds(cid))):
    v = (mod != 0).astype(float)
    est, p = against_day0(v, sd, PYR)
    in_stage = np.any([stage_mask(st) for st in STAGES], 0)
    k = {n: kw(np.where(in_stage, x, np.nan), C.stage, (SESSION, ANIMAL)) for n, x in (("all", v), ("positive", (mod > 0) * 1.0), ("negative", (mod < 0) * 1.0))}
    rows.append({**{f"{st}": est[st][0] for st in STAGES}, **{f"p {st}": p[st] for st in STAGES[1:]}, "KW cells": k["all"]["cells"], "KW sessions": k["all"]["sessions"],
                 "KW animals": k["all"]["animals"], "KW pos (ses)": k["positive"]["sessions"], "KW neg (ses)": k["negative"]["sessions"],
                 "no stage differs": all(x >= 0.05 / 4 for x in p.values())})
    if sd == alm.seed(cid):
        ci_ = {st: alm.ci(est[st][1]).round(3).tolist() for st in STAGES}
        by_mouse = pd.Series(v[PYR]).groupby([C.stage[PYR].to_numpy(), ANIMAL[PYR]]).mean()
show(rows)
print("95% intervals, claim's seed:", ci_)
print("Paper, Supplementary Table 3: day 0", round(1529 / 2000, 3), "; days 1-2", round((902 + 1019) / (1204 + 1363), 3), "; day 3", round(979 / 1366, 3), "; expert", round(1149 / 1623, 3))
print("Range over mice:", {st: (round(by_mouse[st].min(), 2), round(by_mouse[st].max(), 2)) for st in STAGES})
''', 'claim:figs9a-task-modulated-stable')
md("""@@R:figs9a-task-modulated-stable@@""")

# ---------------------------------------------------------------- Fig 3c-j
md("""@@Q:fig3ce-cue-response-predicts-lick@@""")
code('''
def fig3ce(cid, cells, test=("days 1-2", "day 3")):
    rows, first = [], None
    for sd, (x, mod) in zip(alm.seeds(cid), alm.draws(S, alm.seeds(cid))):
        T = {st: tuning(x, stage_mask(st, cells) & (mod > 0), sd, k) for k, st in enumerate(STAGES)}
        row = {}
        for st in test:
            t = T[st]
            row[f"{st}: n"], row[f"{st}: slope"] = t["n"], t["slope"]
            row[f"{st}: slope CI"] = str(alm.ci(t["bs"]).round(1).tolist())
            row[f"{st}: lowest bin"], row[f"{st}: no lick"] = np.nanmin(t["point"]), t["nolick"]
            row[f"{st}: holds"] = bool(t["slope"] < 0 and t["nolick"] < np.nanmin(t["point"]))
        rows.append(row)
        first = first or (T, x, mod)
    show(rows, 2)
    return first


T3, X3, MOD3 = fig3ce("fig3ce-cue-response-predicts-lick", PYR)
print("\\nCue response (spikes/s) per lick bin (centres", CT.tolist(), ") and in no-lick trials; claim's seed; nan = present in no more than 2/3 of the cells")
for st in STAGES:
    t = T3[st]
    print(f"  {st:9s} n={t['n']:4d}", t["point"].round(2).tolist(), f"no lick {t['nolick']:.2f} (in {100 * t['has']:.0f}% of cells); share of bootstraps with no-lick below every bin {np.nanmean(t['bn'] < np.nanmin(t['B'], 1)):.3f}")
print("\\nBy mouse, days 1-2 and day 3: slope over the bins above")
m = np.isin(C.stage, ["days 1-2", "day 3"]) & PYR & (MOD3 > 0) & (C.group == "control").to_numpy()
r = X3[:, :, 0] - X3[:, :, 1]
by = {a: alm.line(np.where(T3["days 1-2"]["shown"], np.nanmean(r[m & (ANIMAL == a)][:, :-1], 0), np.nan))[0].round(1) for a in sorted(set(ANIMAL[m]))}
print(" ", by)
''', 'claim:fig3ce-cue-response-predicts-lick')
code('''
fig, ax = plt.subplots(1, 4, figsize=(14, 3.4), sharey=True)
shades = plt.cm.viridis(np.linspace(0, 0.9, len(CT)))
g = alm.grid(-0.2, 1.0)
hi, lo = -np.inf, np.inf
for a, st in zip(ax, STAGES):
    idx = sorted(set(C.s[stage_mask(st)]))
    rowsel = np.concatenate([np.arange(OFFSET[i], OFFSET[i + 1]) for i in idx])
    h = alm.psths(S, alm.seed("fig3ce-cue-response-predicts-lick"), range(alm.NOLICK + 1), -0.2, 1.0, which=idx)
    k = (stage_mask(st) & (MOD3 > 0))[rowsel]
    for b in range(alm.NOLICK + 1):
        if np.isfinite(h[k][:, b, 0]).mean() > 2 / 3:
            y = np.nanmean(h[k][:, b], 0)
            u = g <= (CT[b] if b < alm.NOLICK else 1.0)
            a.plot(g[u], y[u], color=shades[b] if b < alm.NOLICK else "#A0522D", lw=1.8, label=f"{CT[b]:.3f} s" if b < alm.NOLICK else "no lick")
            hi, lo = max(hi, y[u].max()), min(lo, y[u].min())
    a.axvline(0, color="0.7", ls=":"); a.set_title(f"{st}, {int(k.sum())} cells"); a.set_xlabel("time from cue (s)")
ax[0].set_ylabel("rate (spikes/s)"); ax[1].legend(title="lick time", fontsize=7)
plt.tight_layout(); plt.show()
print(f"Grand average PSTHs of positively modulated pyramidal cells up to the lick (bin centre); all plotted values between {lo:.1f} and {hi:.1f} spikes/s, none outside the axes")
''')
md("""@@R:fig3ce-cue-response-predicts-lick@@""")

md("""@@Q:fig3i-slope-days12@@""")
code('''
cid = "fig3i-slope-days12"
rows = []
allx, allmod = alm.draws(S, [alm.seed(cid)], nper=None)[0]         # variant: all trials, at least 30 per bin [code]
for sd, (x, mod) in zip(alm.seeds(cid), alm.draws(S, alm.seeds(cid))):
    m = stage_mask("days 1-2") & (mod > 0)
    t = tuning(x, m, sd)
    v = tuning(allx, m, sd)
    r = t["r"][:, :-1]
    half = np.where(np.isfinite(r).mean(0) > 1 / 2, np.nanmean(r, 0), np.nan)
    rows.append(dict(cells=t["n"], bins=int(t["shown"].sum()), boot_mean=t["bs"].mean(), boot_sem=t["bs"].std(), point=t["slope"], ci=str(alm.ci(t["bs"]).round(1).tolist()),
                     within=abs(t["bs"].mean() + 11.4) <= 1.7, all_trials=v["slope"], bins_in_half_of_cells=alm.line(half)[0]))
show(rows, 2)
print("Expected -11.4 +- 1.7 spikes/s per s, that is -13.1 to -9.7. Boot mean is the measured value.")
# O11 variant: the mean lick time of the trials in each bin in place of the bin centre.
lt = np.array([np.mean(np.concatenate([s["fl"][s["type"] == b] for s in S if s["stage"] == "days 1-2" and s["group"] == "control"])) for b in range(len(CT))])
print("Mean lick time per bin:", lt.round(3).tolist(), "; slope against it, last seed:", alm.line(t["point"], lt)[0].round(2))
print("By day, last seed:", {d: alm.line(np.where(t["shown"], np.nanmean((x[:, :, 0] - x[:, :, 1])[group_mask("control", (d,)) & (mod > 0)][:, :-1], 0), np.nan))[0].round(1) for d in (1, 2)})
''', 'claim:fig3i-slope-days12')
md("""@@R:fig3i-slope-days12@@""")

md("""@@Q:fig3i-slope-flattens@@

@@Q:fig3h-intercept-falls@@

@@Q:fig3f-expert-cue-response@@

The three claims rest on the same fits, each under its own seeds. Control sessions of days 4 to 6 are not in the dataset,
so the comparison of days 1-2 with days 5-6 cannot be made; day 3 stands for the paper's days 3-4.
""")
code('''
def fits(cid):
    out = []
    for sd, (x, mod) in zip(alm.seeds(cid), alm.draws(S, alm.seeds(cid))):
        out.append({st: tuning(x, stage_mask(st) & (mod > 0), sd, k) for k, st in enumerate(STAGES)})
        out[-1]["no ZY93"] = tuning(x, stage_mask("expert") & (mod > 0) & (ANIMAL != "ZY93"), sd, 3)
    return out


rows = []
for T in fits("fig3i-slope-flattens"):
    ref = T["days 1-2"]
    rows.append({"days 1-2": ref["slope"], "day 3": T["day 3"]["slope"], "expert": T["expert"]["slope"], "p day 3": alm.p_two(T["day 3"]["bs"] - ref["bs"]), "p expert": alm.p_two(T["expert"]["bs"] - ref["bs"]),
                 "expert flatter": abs(T["expert"]["slope"]) < abs(ref["slope"]), "expert passes 0.05/3": alm.p_two(T["expert"]["bs"] - ref["bs"]) < 0.05 / 3 and abs(T["expert"]["slope"]) < abs(ref["slope"]),
                 "expert, no ZY93": T["no ZY93"]["slope"], "p, no ZY93": alm.p_two(T["no ZY93"]["bs"] - ref["bs"]),
                 "expert, bins of days 1-2": alm.line(np.where(ref["shown"], T["expert"]["point"], np.nan))[0],
                 "p, bins of days 1-2": alm.p_two(alm.line(np.where(ref["shown"], T["expert"]["B"], np.nan))[0] - ref["bs"]),
                 "CI days 1-2": str(alm.ci(ref["bs"]).round(1).tolist()), "CI expert": str(alm.ci(T["expert"]["bs"]).round(1).tolist())})
print("Slope of the cue response on lick time (spikes/s per s), against days 1-2:")
show(rows)
''', 'claim:fig3i-slope-flattens')
code('''
rows = []
for T in fits("fig3h-intercept-falls"):
    ref = T["days 1-2"]
    rows.append({"days 1-2": ref["icpt"], "day 3": T["day 3"]["icpt"], "expert": T["expert"]["icpt"], "p day 3": alm.p_two(T["day 3"]["bi"] - ref["bi"]), "p expert": alm.p_two(T["expert"]["bi"] - ref["bi"]),
                 "expert passes 0.05/3": alm.p_two(T["expert"]["bi"] - ref["bi"]) < 0.05 / 3 and T["expert"]["icpt"] < ref["icpt"],
                 "expert, no ZY93": T["no ZY93"]["icpt"], "p, no ZY93": alm.p_two(T["no ZY93"]["bi"] - ref["bi"]),
                 "CI days 1-2": str(alm.ci(ref["bi"]).round(1).tolist()), "CI expert": str(alm.ci(T["expert"]["bi"]).round(1).tolist())})
print("Intercept (spikes/s at a lick time of 0), against days 1-2:")
show(rows)
''', 'claim:fig3h-intercept-falls')
code('''
rows = []
for T in fits("fig3f-expert-cue-response"):
    ref = T["days 1-2"]
    p = alm.p_two(T["expert"]["bi"] - ref["bi"])
    sl = {st: T[st]["slope"] for st in STAGES if T[st]["shown"].sum() > 1}
    tr = {k: v for k, v in sl.items() if k != "day 0"}
    rows.append({**{f"slope {k}": v for k, v in sl.items()}, "day 0 bins": int(T["day 0"]["shown"].sum()), "intercept days 1-2": ref["icpt"], "intercept expert": T["expert"]["icpt"], "p intercept": p,
                 "expert closest to 0 of days 1-2, day 3, expert": min(tr, key=lambda k: abs(tr[k])) == "expert", "expert slope CI": str(alm.ci(T["expert"]["bs"]).round(1).tolist())})
show(rows)
fig, ax = plt.subplots(figsize=(5.2, 3.6))
for st in STAGES:
    t = T3[st]
    ok = t["shown"]
    ax.errorbar(CT[ok], t["point"][ok], t["B"][:, ok].std(0), fmt="o", color=COL[st], label=st)
    ax.plot([0, CT[ok].max()], [t["icpt"], t["icpt"] + t["slope"] * CT[ok].max()], color=COL[st], lw=1.5)
ax.set_xlabel("lick time (s)"); ax.set_ylabel("cue response at 0.2 s (spikes/s)"); ax.legend(); plt.tight_layout(); plt.show()
print("Mean and bootstrap SEM, first seed of fig3ce; values from", np.nanmin([np.nanmin(T3[s]["point"]) for s in STAGES]).round(1), "to", np.nanmax([np.nanmax(T3[s]["point"]) for s in STAGES]).round(1), "spikes/s, none outside the axes")
''', 'claim:fig3f-expert-cue-response')
md("""@@R:fig3i-slope-flattens@@

@@R:fig3h-intercept-falls@@

@@R:fig3f-expert-cue-response@@""")

md("""@@Q:figs10c-prelick-invariant@@""")
code('''
cid = "figs10c-prelick-invariant"
rows = []
for sd, (x, mod) in zip(alm.seeds(cid), alm.draws(S, alm.seeds(cid))):
    T = {st: tuning(x, stage_mask(st) & (mod > 0), sd, k, feat=2) for k, st in enumerate(STAGES)}
    r = x[:, :-1, 2] - x[:, :-1, 1]
    units = {"session": [], "animal": []}
    for st in STAGES:
        m = stage_mask(st) & (mod > 0)
        for name, lab in (("session", SESSION), ("animal", ANIMAL)):
            for u in pd.unique(lab[m]):
                q = r[m & (lab == u)]
                ok = np.isfinite(q).mean(0) > 2 / 3
                if ok.sum() >= 2:
                    units[name].append((st, alm.line(np.where(ok, np.nanmean(q, 0), np.nan))[1]))
    p = {}
    for name, L in units.items():
        d = pd.DataFrame(L, columns=["stage", "icpt"])
        p[name] = stats.kruskal(*[g.icpt for _, g in d.groupby("stage")]).pvalue
        p[name + "_n"] = len(d)
    ps = {st: alm.p_two(T[st]["bs"] - T["days 1-2"]["bs"]) for st in ("day 3", "expert")}
    rows.append({"KW intercept, sessions": p["session"], "n ses": p["session_n"], "KW intercept, animals": p["animal"], "n an": p["animal_n"], **{f"slope {st}": T[st]["slope"] for st in STAGES},
                 "p slope day 3": ps["day 3"], "p slope expert": ps["expert"], "CI days 1-2": str(alm.ci(T["days 1-2"]["bs"]).round(1).tolist()), "CI day 3": str(alm.ci(T["day 3"]["bs"]).round(1).tolist()),
                 "CI expert": str(alm.ci(T["expert"]["bs"]).round(1).tolist()), "holds": p["session"] > 0.05 and p["animal"] > 0.05 and ps["day 3"] >= 0.05 / 3})
show(rows)
print("Pre-lick rate minus baseline per lick bin, last seed:", {st: T[st]["point"][T[st]["shown"]].round(1).tolist() for st in STAGES})
print("Population intercepts, last seed:", {st: round(float(T[st]["icpt"]), 1) for st in STAGES})
''', 'claim:figs10c-prelick-invariant')
md("""@@R:figs10c-prelick-invariant@@""")

md("""@@Q:fig3f-expert-temporal-scaling@@""")
code('''
cid = "fig3f-expert-temporal-scaling"
gw = alm.grid(-0.2, 1.0)
above = np.arange(len(CT)) >= 1                              # lick bins from 0.30 s
D = alm.draws(S, alm.seeds(cid))
rows, keep_fig = [], {}
for sd, (x, mod) in zip(alm.seeds(cid), D):
    row = {}
    for k, st in enumerate(("days 1-2", "expert")):
        m = stage_mask(st) & (mod > 0)
        for name, feat in (("raw", 3), ("rate", 4)):
            t = tuning(x, m, sd, k, feat=feat)
            use = t["shown"] & above
            row[f"slope {name} {st}"] = alm.line(np.where(use, t["point"], np.nan))[0]
            b = alm.ci(alm.line(np.where(use, t["B"], np.nan))[0])
            row[f"CI {name} {st}"] = str(b.round(1).tolist())
            row[f"b {name} {st}"] = bool(b[0] <= 0 <= b[1])
        idx = sorted(set(C.s[m]))
        rowsel = np.concatenate([np.arange(OFFSET[i], OFFSET[i + 1]) for i in idx])
        W = weights(sd, m, k)
        for name in ("raw", "rate"):
            h = alm.psths(S, sd, range(len(CT)), -0.2, 1.0, warp=name, which=idx)[m[rowsel]]
            bins = [b for b in range(len(CT)) if above[b] and np.isfinite(h[:, b, 0]).mean() > 2 / 3]
            mean = np.array([np.nanmean(h[:, b], 0) for b in bins])
            sem = np.array([alm.wmean(W, h[:, b]).std(0) for b in bins])
            u = (gw > 0) & (gw <= 1.0)
            overlap = ((mean - sem).max(0) <= (mean + sem).min(0))[u].mean()
            row[f"overlap {name} {st}"] = overlap
            row[f"n bins {st}"] = len(bins)
            keep_fig.setdefault((name, st), (bins, mean, sem))
    for name in ("raw", "rate"):
        row[f"(a) {name}"] = row[f"overlap {name} expert"] > 0.5 and not row[f"overlap {name} days 1-2"] > 0.5
        row[f"(b) {name}"] = row[f"b {name} expert"] and not row[f"b {name} days 1-2"]
    rows.append(row)
R = pd.DataFrame(rows)
print("Share of the scaled cue-to-lick interval in which the SEM bands of all bins above 0.3 s overlap:")
print(R[[c for c in R if "overlap" in c or "n bins" in c]].round(2).to_string(index=False))
print("\\nSlope of the scaled cue response at 0.2 s on lick time, bins above 0.3 s, with 95% intervals:")
print(R[[c for c in R if c.startswith(("slope", "CI"))]].round(2).to_string(index=False))
print("\\nReading met (experts yes, days 1-2 no). raw: spikes per scaled second; rate: spikes per real second")
print(R[["(a) raw", "(a) rate", "(b) raw", "(b) rate"]].to_string(index=False))
fig, ax = plt.subplots(1, 4, figsize=(14, 3.2), sharey=True)
for a, ((name, st), (bins, mean, sem)) in zip(ax, keep_fig.items()):
    for b, y, e in zip(bins, mean, sem):
        a.plot(gw, y, color=shades[b], label=f"{CT[b]:.3f} s"); a.fill_between(gw, y - e, y + e, color=shades[b], alpha=0.25, lw=0)
    a.set_title(f"{st}, {name}"); a.set_xlabel("scaled time (lick at 1)")
ax[0].set_ylabel("rate (spikes/s)"); ax[-1].legend(fontsize=7); plt.tight_layout(); plt.show()
print("Plotted means from", min(v[1].min() for v in keep_fig.values()).round(1), "to", max(v[1].max() for v in keep_fig.values()).round(1), "spikes/s; none outside the axes")
''', 'claim:fig3f-expert-temporal-scaling')
md("""@@R:fig3f-expert-temporal-scaling@@""")
E
echo ok; date -u
```

```
ok
Mon Dec 28 05:23:53 UTC 2026
```

**Agent calls Bash**

```bash
cat > $TMPDIR/nb/part2.py <<'E'
md("""
## Regression of the cue response (Fig. 3k to 3p, Supplementary Fig. 9)

M7 by `alm.ols_cv`. Two chance rates are shown with the encoding proportions: the nominal level of the test
(0.05, the paper's dashed line) and the proportion found by the same procedure after the trial order of the
responses is shuffled within each cell.
""")
code('''
def encoding(cid, name, response="cue", cells=PYR):
    """Proportion of cells encoding a regressor per stage, against day 0, under the readings of O2 and O3."""
    out = {}
    for sd, R, mod in zip(alm.seeds(cid), alm.regressions(S, alm.seeds(cid), response), alm.modulations(S, alm.seeds(cid))):
        for o3, cc in (("all cells", cells), ("task-modulated", cells & (mod != 0))):
            cc = cc & R.bias.notna().to_numpy()
            for o2, col in (("paired", "p_"), ("two-sample", "p2_")):
                v = (R[col + name] < 0.05).to_numpy(float)
                est, p = against_day0(v, sd, cc)
                inst = np.any([stage_mask(st, cc) for st in STAGES], 0)
                k = kw(np.where(inst, v, np.nan), C.stage, (SESSION, ANIMAL))
                out.setdefault((o3, o2), []).append({**{st: est[st][0] for st in STAGES}, **{f"p {st}": p[st] for st in STAGES[1:]},
                        **{f"KW {u}": k[u] for u in k}, "_ci": {st: alm.ci(est[st][1]).round(3).tolist() for st in STAGES}, "_n": {st: est[st][2] for st in STAGES}})
    return out


def show_encoding(E):
    for key, rows in E.items():
        print("--", *key, "; cells per stage", rows[0]["_n"], "; 95% intervals, claim's seed", rows[0]["_ci"])
        show([{k: v for k, v in r.items() if not k.startswith("_")} for r in rows])
''')
md("""@@Q:fig3l-lick-time-encoding@@""")
code('''
cid = "fig3l-lick-time-encoding"
E3l = encoding(cid, "lick")
show_encoding(E3l)
print("\\nOutcome of the criterion per reading and seed (reproduced: days 1-2 above day 0 at p < 0.0125 and expert not different; partial: order only):")
for key, rows in E3l.items():
    res = []
    for r in rows:
        order = r["days 1-2"] > r["day 0"] and r["expert"] < r["days 1-2"]
        full = order and r["p days 1-2"] < 0.05 / 4 and r["p expert"] >= 0.05 / 4
        res.append("reproduced" if full else "partial" if order else "not")
    print(" ", *key, res, "; ratio of days 1-2 to day 0:", [round(r["days 1-2"] / r["day 0"], 2) if r["day 0"] else np.nan for r in rows])
N = alm.regressions(S, [alm.seed(cid) + 1], shuffle=True)[0]
ok = np.any([stage_mask(st) for st in STAGES], 0) & N.bias.notna().to_numpy()
print("Shuffled trials: proportion below 0.05, paired", round((N.p_lick[ok] < 0.05).mean(), 4), ", two-sample", round((N.p2_lick[ok] < 0.05).mean(), 4))
R0 = alm.regressions(S, [alm.seed(cid)])[0]
print("Pyramidal cells without a regression (fewer than 60 trials):", int((PYR & R0.bias.isna().to_numpy()).sum()), "of", int(PYR.sum()))
by = pd.Series((R0.p_lick < 0.05).to_numpy(float)[ok]).groupby([C.stage[ok].to_numpy(), ANIMAL[ok]]).mean().unstack(0)[STAGES]
print("By mouse (all cells, paired):"); print(by.round(2).to_string())
''', 'claim:fig3l-lick-time-encoding')
md("""@@R:fig3l-lick-time-encoding@@""")

md("""@@Q:fig3m-trial-encoding-stable@@""")
code('''
E3m = encoding("fig3m-trial-encoding-stable", "trial")
show_encoding(E3m)
print("\\nPer reading and seed, no difference found (Kruskal-Wallis over sessions p > 0.05 and no stage below 0.0125 against day 0):")
for key, rows in E3m.items():
    print(" ", *key, [bool(r["KW sessions"] > 0.05 and min(r[f"p {st}"] for st in STAGES[1:]) >= 0.05 / 4) for r in rows],
          "; KW sessions alone", [bool(r["KW sessions"] > 0.05) for r in rows], "; bootstrap alone", [bool(min(r[f"p {st}"] for st in STAGES[1:]) >= 0.05 / 4) for r in rows])
''', 'claim:fig3m-trial-encoding-stable')
md("""@@R:fig3m-trial-encoding-stable@@""")

md("""@@Q:fig3n-bias-decays@@""")
code('''
COEF = alm.regressions(S, [0], cv=False)[0]                       # coefficients use all trials and no random draw
HAS = COEF.bias.notna().to_numpy()


def coef_rows(cid, v, stat):
    rows = []
    for sd, mod in zip(alm.seeds(cid), alm.modulations(S, alm.seeds(cid))):
        cc = PYR & HAS & (mod != 0)
        est, p = against_day0(v, sd, cc, stat)
        inst = np.any([stage_mask(st, cc) for st in STAGES], 0)
        rows.append({**{st: est[st][0] for st in STAGES}, **{f"p {st}": p[st] for st in STAGES[1:]}, "_cc": cc, "_kw": kw(np.where(inst, v, np.nan), C.stage, (SESSION, ANIMAL)),
                     "_ci": {st: alm.ci(est[st][1]).round(2).tolist() for st in STAGES}, "_n": {st: est[st][2] for st in STAGES}, "_est": est})
    return rows


def pub(rows):
    show([{k: v for k, v in r.items() if not k.startswith("_")} for r in rows])
    print("cells", rows[0]["_n"], "; 95% intervals", rows[0]["_ci"], "; Kruskal-Wallis", {k: float(f"{v:.2g}") for k, v in rows[0]["_kw"].items()}, "(claim's seed)")


def stage_wasserstein(v, cc, a, b, sd):
    """M9 between two stages, permuting animal-by-stage sets (O5 a) and swapping within animals (O5 b)."""
    ma, mb = stage_mask(a, cc), stage_mask(b, cc)
    m = ma | mb
    unit = np.char.add(ANIMAL[m].astype(str), np.where(mb[m], "b", "a"))
    obs, pa, _ = alm.wasserstein_perm(np.random.default_rng(sd), v[m], mb[m].astype(int), unit)
    both = sorted(set(ANIMAL[ma]) & set(ANIMAL[mb]))
    if not both:
        return obs, pa, np.nan
    q = m & np.isin(ANIMAL, both)
    rng, null = np.random.default_rng(sd + 1), []
    xa = {x: (v[q & ma & (ANIMAL == x)], v[q & mb & (ANIMAL == x)]) for x in both}
    d = lambda s: stats.wasserstein_distance(np.concatenate([xa[x][s[i]] for i, x in enumerate(both)]), np.concatenate([xa[x][1 - s[i]] for i, x in enumerate(both)]))
    o = d(np.zeros(len(both), int))
    null = np.array([d(rng.integers(0, 2, len(both))) for _ in range(1000)])
    return obs, pa, max((null >= o - 1e-9).mean(), 1 / 1000)


rows = coef_rows("fig3n-bias-decays", COEF.bias.to_numpy(), alm.wmean)
print("Mean bias (spikes/s) over task-modulated cells, against day 0:")
pub(rows)
print("Expert lower at 0.05/4:", [bool(r["expert"] < r["day 0"] and r["p expert"] < 0.05 / 4) for r in rows])
print("Wasserstein, day 0 against each stage (distance, p permuting animal-by-stage sets, p swapping within animals):")
for st in STAGES[1:]:
    print("  ", st, np.round(stage_wasserstein(COEF.bias.to_numpy(), rows[0]["_cc"], "day 0", st, alm.seed("fig3n-bias-decays")), 4))
cc = rows[0]["_cc"] & (ANIMAL != "ZY93")
est, p = against_day0(COEF.bias.to_numpy(), alm.seed("fig3n-bias-decays"), cc)
print("Without ZY93: expert", est["expert"][0].round(2), "p", p["expert"])
print("By mouse:"); print(pd.Series(COEF.bias.to_numpy()[rows[0]["_cc"]]).groupby([C.stage[rows[0]["_cc"]].to_numpy(), ANIMAL[rows[0]["_cc"]]]).mean().unstack(0)[["day 0", "days 1-2", "day 3", "expert"]].round(1).to_string())
''', 'claim:fig3n-bias-decays')
md("""@@R:fig3n-bias-decays@@""")

md("""@@Q:fig3o-lick-time-coefficient-shrinks@@""")
code('''
cid = "fig3o-lick-time-coefficient-shrinks"
BL = COEF.lick.to_numpy()
rows = coef_rows(cid, BL, alm.wmad)
print("MAD of the lick-time coefficient (spikes/s per s) over task-modulated cells, against day 0:")
pub(rows)
for r in rows:
    r["p13"] = alm.p_two(r["_est"]["day 3"][1] - r["_est"]["days 1-2"][1])
print("Lower than day 0 at 0.05/4 in every stage held:", [bool(all(r[st] < r["day 0"] and r[f"p {st}"] < 0.05 / 4 for st in STAGES[1:])) for r in rows])
print("Falls from days 1-2 to day 3:", [bool(r["day 3"] < r["days 1-2"]) for r in rows], "; bootstrap p of that fall", [r["p13"] for r in rows])
print("Wasserstein days 1-2 against day 3 (distance, p sets, p within animals):", np.round(stage_wasserstein(BL, rows[0]["_cc"], "days 1-2", "day 3", alm.seed(cid)), 4), "; days 5-6 are not in the dataset")
print("By mouse:"); print(pd.Series(BL[rows[0]["_cc"]]).groupby([C.stage[rows[0]["_cc"]].to_numpy(), ANIMAL[rows[0]["_cc"]]]).apply(lambda v: alm.mad(v.to_numpy())).unstack(0)[STAGES].round(2).to_string())
fig, ax = plt.subplots(1, 2, figsize=(9, 3.4))
for st in STAGES:
    v = np.sort(BL[stage_mask(st, rows[0]["_cc"])])
    ax[0].plot(v, np.arange(1, len(v) + 1) / len(v), color=COL[st], label=st)
ax[0].set_xlim(-30, 30); ax[0].set_xlabel("lick-time coefficient (spikes/s per s)"); ax[0].set_ylabel("cumulative share of cells"); ax[0].legend(fontsize=8)
for i, st in enumerate(STAGES):
    lo_, hi_ = alm.ci(rows[0]["_est"][st][1])
    ax[1].bar(i, rows[0][st], color=COL[st]); ax[1].plot([i, i], [lo_, hi_], color="0.4")
ax[1].set_xticks(range(4), STAGES); ax[1].set_ylabel("MAD (spikes/s per s)")
plt.tight_layout(); plt.show()
allv = BL[np.any([stage_mask(st, rows[0]["_cc"]) for st in STAGES], 0)]
print("Coefficients range from", allv.min().round(1), "to", allv.max().round(1), ";", int((np.abs(allv) > 30).sum()), "of", len(allv), "cells fall outside the left panel")
''', 'claim:fig3o-lick-time-coefficient-shrinks')
md("""@@R:fig3o-lick-time-coefficient-shrinks@@""")

md("""@@Q:fig3o-shuffle-control@@""")
code('''
cid = "fig3o-shuffle-control"
rows = []
training = lambda cc: stage_mask("days 1-2", cc) | stage_mask("day 3", cc)
for sd, N, mod in zip(alm.seeds(cid), alm.regressions(S, alm.seeds(cid), shuffle=True, cv=False), alm.modulations(S, alm.seeds(cid))):
    row = {}
    cc = PYR & HAS & (mod != 0)
    for lab, m in (("training", training(cc)), *((st, stage_mask(st, cc)) for st in ("days 1-2", "day 3"))):
        W = weights(sd, m)
        for name in ("lick", "trial"):
            a, b = COEF[name].to_numpy()[m], N[name].to_numpy()[m]
            row[f"{lab}: {name}"], row[f"{lab}: {name} shuffled"] = alm.mad(a), alm.mad(b)
            row[f"{lab}: p {name}"] = alm.p_two(alm.wmad(W, a) - alm.wmad(W, b))
    rows.append(row)
R = pd.DataFrame(rows)
print("MAD of the coefficients of data and shuffle; p from the paired hierarchical bootstrap")
for lab in ("training", "days 1-2", "day 3"):
    print(R[[c for c in R if c.startswith(lab + ":")]].round(3).to_string(index=False))
''', 'claim:fig3o-shuffle-control')
md("""@@R:fig3o-shuffle-control@@""")

md("""@@Q:fig3p-trial-coefficient-expert@@""")
code('''
cid = "fig3p-trial-coefficient-expert"
BT = COEF.trial.to_numpy()
ra = coef_rows(cid, BT, alm.wmad)
print("(a) MAD of the trial-number coefficient (spikes/s from first to last trial):"); pub(ra)
rb = coef_rows(cid, np.abs(BT), alm.wmean)
print("(b) mean absolute value:"); pub(rb)
for n, r_ in (("(a)", ra), ("(b)", rb)):
    print(n, "expert below day 0 at 0.05/4:", [bool(r["expert"] < r["day 0"] and r["p expert"] < 0.05 / 4) for r in r_])
''', 'claim:fig3p-trial-coefficient-expert')
md("""@@R:fig3p-trial-coefficient-expert@@""")

md("""@@Q:figs9e-cv-stable@@""")
code('''
cid = "figs9e-cv-stable"
cv = COEF.cv.to_numpy()
rows = []
wmed = lambda W, v: np.array([np.sort(v)[np.searchsorted(np.cumsum(w[np.argsort(v)]), w.sum() / 2)] for w in np.atleast_2d(W)])
for sd, mod in zip(alm.seeds(cid), alm.modulations(S, alm.seeds(cid))):
    for o3, cc in (("task-modulated", PYR & HAS & (mod != 0) & np.isfinite(cv)), ("all cells", PYR & HAS & np.isfinite(cv))):
        for form, v in (("sd/mean", cv), ("sd/|mean|", np.abs(cv))):
            inst = np.any([stage_mask(st, cc) for st in STAGES], 0)
            k = kw(np.where(inst, v, np.nan), C.stage, (SESSION, ANIMAL))
            est, p = against_day0(v, sd, cc, alm.wmean)
            em, pm = against_day0(v, sd, cc, wmed)
            rows.append({"cells": o3, "CV": form, **{f"KW {u}": k[u] for u in k}, **{f"median {st}": em[st][0] for st in STAGES}, "smallest p, means": min(p.values()), "smallest p, medians": min(pm.values()), "mean day 0": est["day 0"][0], "mean expert": est["expert"][0]})
R = pd.DataFrame(rows).sort_values(["cells", "CV"], ascending=[False, True], kind="stable")
print(R.round(3).to_string(index=False))
print("Task-modulated cells with a negative mean cue response:", round(float((cv[PYR & HAS & (mod != 0)] < 0).mean()), 3))
''', 'claim:figs9e-cv-stable')
md("""@@R:figs9e-cv-stable@@""")

md("""@@Q:figs9-baseline-prelick@@""")
code('''
cid = "figs9-baseline-prelick"
SB = {}
for response in ("baseline", "prelick"):
    print("==", response)
    rows = []
    for sd, R, mod in zip(alm.seeds(cid), alm.regressions(S, alm.seeds(cid), response), alm.modulations(S, alm.seeds(cid))):
        for o3, cc in (("all cells", PYR & R.bias.notna().to_numpy()), ("task-modulated", PYR & R.bias.notna().to_numpy() & (mod != 0))):
            inst = np.any([stage_mask(st, cc) for st in STAGES], 0)
            k = kw(np.where(inst, R.bias, np.nan), C.stage, (SESSION, ANIMAL))
            row = {"cells": o3, **{f"level {st}": R.bias.to_numpy()[stage_mask(st, cc)].mean() for st in STAGES}, **{f"KW {u}": k[u] for u in k}}
            for name in ("lick", "trial"):
                v = (R["p_" + name] < 0.05).to_numpy(float)
                est, _ = against_day0(v, sd, cc)
                row.update({f"{name} {st}": est[st][0] for st in STAGES})
                row[f"{name} lowest bound"] = max(alm.ci(est[st][1])[0] for st in STAGES) if name == "lick" else min(alm.ci(est[st][1])[0] for st in STAGES)
                row["lick CI " if name == "lick" else "trial CI "] = {st: alm.ci(est[st][1]).round(3).tolist() for st in STAGES}
            rows.append(row)
    SB[response] = pd.DataFrame(rows).sort_values("cells", kind="stable")
    d = SB[response]
    print(d[[c for c in d if c.startswith(("cells", "level", "KW"))]].round(3).to_string(index=False))
    print(d[["cells"] + [f"{n} {st}" for n in ("lick", "trial") for st in STAGES] + ["lick lowest bound", "trial lowest bound"]].rename(columns={"lick lowest bound": "highest lower bound, lick", "trial lowest bound": "lowest lower bound, trial"}).round(3).to_string(index=False))
    print("95% intervals, claim's seed, all cells: lick", rows[0]["lick CI "], "trial", rows[0]["trial CI "])
''', 'claim:figs9-baseline-prelick')
md("""@@R:figs9-baseline-prelick@@""")

md("""@@Q:figs10d-population-correlation@@""")
code('''
cid = "figs10d-population-correlation"
idx = [i for i, s in enumerate(S) if s["group"] == "control" and s["day"] in (1, 2, 3)]
rowsel = np.concatenate([np.arange(OFFSET[i], OFFSET[i + 1]) for i in idx])
g = alm.grid(-0.5, 1.0)
rows = []
for sd in alm.seeds(cid):
    h = alm.psths(S, sd, (1, 2, 3, 4, 5), -0.5, 1.0, which=idx)[PYR[rowsel]]
    row = {}
    for j, other in ((0, 1), (2, 3), (3, 4), (4, 5)):
        ok = np.isfinite(h[:, 1, 0]) & np.isfinite(h[:, j, 0])
        a, b = h[ok, 1], h[ok, j]
        za = (a - a.mean(0)) / a.std(0); zb = (b - b.mean(0)) / b.std(0)
        r = za.T @ zb / ok.sum()
        pa, pb = (g > 0) & (g <= CT[2]), (g > 0) & (g <= CT[other])
        pre = g <= 0
        post = r[np.ix_(pa, pb)].mean()
        cross = np.r_[r[np.ix_(pa, pre)].ravel(), r[np.ix_(pre, pb)].ravel()].mean()
        lab = f"{alm.BINS[other]:.2f}-{alm.BINS[other + 1]:.2f} s"
        row.update({f"{lab}: n": int(ok.sum()), f"{lab}: after-after": post, f"{lab}: lowest": r[np.ix_(pa, pb)].min(), f"{lab}: after-before": cross})
    row["holds"] = all(row[k.replace("after-after", "after-after")] > row[k.replace("after-after", "after-before")] for k in row if "after-after" in k)
    rows.append(row)
R = pd.DataFrame(rows)
print("Correlation across cells of the 0.45-0.60 s trial type with each other type: mean over times after the cue and before the lick,\\nits lowest value, and the mean between those times and times before the cue")
print(R.round(3).T.to_string(header=[f"seed {i}" for i in range(5)]))
''', 'claim:figs10d-population-correlation')
md("""@@R:figs10d-population-correlation@@""")
E
cat > $TMPDIR/nb/part3.py <<'E'
md("""
## Population modes (Figs. 4 and 6, Supplementary Figs. 12 and 13)

M10 and M11 by `alm.modes`, `alm.project`, `alm.explained` and `alm.angle_amplitude`. Two things the paper leaves
open are run throughout.

- **Cells (O6).** (a) All pyramidal cells, or (b) task-modulated ones, with at least 10 trials in each of the four lick
  bins and in no-lick trials. The next cell compares the counts with those the paper prints and picks the nearer reading.
- **Scaling.** The criterion (M10) has the projections scaled to 1 within each session and then averaged over sessions,
  as the Methods say; this is the main result ("per session"). The legends of Figs. 4a and 6g say that the neurons of the
  three days "were pooled"; projecting all cells as one pseudo-population and scaling once is shown as a variant ("pooled").
""")
code('''
DAYS13 = {g: [i for i, s in enumerate(S) if s["group"] == g and s["day"] in (1, 2, 3)] for g in GROUPS}


def mode_runs(cid, groups=GROUPS, k_sessions=None):
    """Per seed: {(group, reading): (mode data, weights)} for the cells of days 1 to 3."""
    which = [i for g in groups for i in DAYS13[g]]
    sds = alm.seeds(cid)
    for sd, m, mod in zip(sds, alm.modes(S, sds, which), alm.modulations(S, sds)):
        row = OFFSET[m["s"]] + m["u"]
        out = {}
        for j, g in enumerate(groups):
            for reading, ok in (("a", PYR[row]), ("b", PYR[row] & (mod[row] != 0))):
                k = ok & np.isin(m["s"], DAYS13[g])
                q = {n: v[k] for n, v in m.items()}
                W = alm.boot_weights(np.random.default_rng(sd + j), ANIMAL[row][k], q["s"], 1000)
                out[g, reading] = (q, W, ANIMAL[row][k])
        yield out


printed = {"control": 2135, "PTupper": 384, "PTlower": 253, "IT": 510}
counts = {}
for out in mode_runs("fig4a-predictive-mode"):
    for (g, r), (q, W, an) in out.items():
        counts.setdefault((r, g), []).append(len(an))
        if (g, r) == ("IT", "a") or (g, r) == ("IT", "b"):
            counts.setdefault((r, "IT without SM252"), []).append(int((an != "SM252").sum()))
        mice = counts.setdefault(("mice", g), []); mice.append(len(set(an)))
print("Cells that can enter the modes, by reading (five seeds); printed in the paper:", printed)
for (r, g), v in counts.items():
    print(f"  {'(' + r + ')' if r != 'mice' else 'mice'} {g:18s} {v}")
gap = {r: sum(abs(np.mean(counts[r, g]) - printed[g]) for g in ("PTupper", "PTlower", "IT")) for r in "ab"}
gap2 = {r: abs(np.mean(counts[r, "PTupper"]) - 384) + abs(np.mean(counts[r, "PTlower"]) - 253) + abs(np.mean(counts[r, "IT without SM252"]) - 510) for r in "ab"}
print("Summed difference from the printed counts of the three manipulation groups:", {k: round(v) for k, v in gap.items()}, "; with IT without SM252:", {k: round(v) for k, v in gap2.items()})
MAIN = min(gap, key=gap.get)
print("Nearer reading, used as the main one: (" + MAIN + ")")
print("Uncued licks per cell (median):", int(np.median(q["n_unc"])))


def lick_bin_table(P):
    k2 = np.argmin(np.abs(alm.CGRID - 0.2))
    return {"pred 0.2 s": P[0][:, :, k2], "pred lick": P[2][:, :4, -1], "inv 0.2 s": P[1][:, :, k2], "inv lick": P[3][:, :4, -1]}


ONES = lambda q: np.ones((1, len(q["s"])), np.float32)
BC = CT[:4]
''')
md("""@@Q:fig4a-predictive-mode@@

@@Q:fig4b-invariant-mode@@""")
code('''
rows, FIG4 = [], None
for out in mode_runs("fig4a-predictive-mode", ["control"]):
    for r in "ab":
        q, W, an = out["control", r]
        for scale, ses in (("per session", True), ("pooled", False)):
            t, b = lick_bin_table(alm.project(q, ONES(q), ses)), lick_bin_table(alm.project(q, W, ses))
            x, l = t["pred 0.2 s"][0], t["pred lick"][0]
            s = alm.line(b["pred 0.2 s"][:, :4], BC)[0]
            one = (s < 0).mean()
            c = [one >= 0.95, np.ptp(l) < np.ptp(x[:4]), x[4] < x[:4].min()]
            rows.append({"cells": f"({r}) {len(an)}", "scaling": scale, "0.2 s by bin": str(x[:4].round(2).tolist()), "no lick": x[4], "at lick by bin": str(l.round(2).tolist()), "slope<0 share": one,
                         "spread 0.2 s": np.ptp(x[:4]), "spread lick": np.ptp(l), "(1)": c[0], "(2)": c[1], "(3)": c[2], "outcome": "reproduced" if all(c) else "partial" if c[0] and any(c[1:]) else "not"})
            if FIG4 is None and r == MAIN: FIG4 = (alm.project(q, ONES(q), True), alm.project(q, W, True), len(an))
R = pd.DataFrame(rows).sort_values(["cells", "scaling"], kind="stable")
print("Predictive mode, control mice, days 1 to 3 (projection in units of the earliest bin at the lick); (1) to (3) are the parts of the criterion:")
print(R.assign(k=R.cells.str[:3]).sort_values(["k", "scaling"], ascending=[MAIN == "a", False], kind="stable").drop(columns="k").round(3).to_string(index=False))
''', 'claim:fig4a-predictive-mode')
code('''
rows = []
for out in mode_runs("fig4b-invariant-mode", ["control"]):
    for r in "ab":
        q, W, an = out["control", r]
        for scale, ses in (("per session", True), ("pooled", False)):
            P1, P = alm.project(q, ONES(q), ses), alm.project(q, W, ses)
            t = lick_bin_table(P1)
            pr, iv = np.ptp(t["pred 0.2 s"][0, :4]), np.ptp(t["inv 0.2 s"][0, :4])
            early = (alm.CGRID > 0) & (alm.CGRID <= 0.3)
            ok2, cells_ = True, {}
            for b in (2, 3):
                peak, end = P[1][:, b][:, early].max(1), P[3][:, b, -1]
                c1, c2 = alm.ci(end - peak), alm.ci(end)
                ok2 &= bool(c1[1] < 0 and c2[0] > 0)
                cells_[f"lick, bin {BC[b]}"] = str(c2.round(2).tolist()); cells_[f"lick - peak, bin {BC[b]}"] = str(c1.round(2).tolist())
            rows.append({"cells": f"({r}) {len(an)}", "scaling": scale, "inv 0.2 s by bin": str(t["inv 0.2 s"][0, :4].round(2).tolist()), "range inv": iv, "range pred": pr, "(1)": iv < pr, **cells_, "(2)": ok2,
                         "outcome": "reproduced" if iv < pr and ok2 else "partial" if iv < pr or ok2 else "not"})
R = pd.DataFrame(rows)
print("Invariant mode, control mice, days 1 to 3 (units of the earliest bin at 0.15 s):")
print(R.assign(k=R.cells.str[:3]).sort_values(["k", "scaling"], ascending=[MAIN == "a", False], kind="stable").drop(columns="k").round(3).to_string(index=False))
fig, ax = plt.subplots(1, 2, figsize=(9, 3.4))
P1, P, n = FIG4
ext = []
for a, j, title in ((ax[0], 0, "predictive mode"), (ax[1], 1, "invariant mode")):
    for b in range(5):
        u = alm.CGRID <= (BC[b] if b < 4 else 0.75)
        y, e = P1[j][0, b][u], np.nanstd(np.clip(P[j][:, b][:, u], *np.nanpercentile(P[j][:, b][:, u], [1, 99])), 0)
        col = shades[b] if b < 4 else "#A0522D"
        a.plot(alm.CGRID[u], y, color=col, label=f"{BC[b]:.3f} s" if b < 4 else "no lick"); a.fill_between(alm.CGRID[u], y - e, y + e, color=col, alpha=0.2, lw=0)
        ext += [y.min(), y.max()]
    a.set_title(f"{title}, {n} cells"); a.set_xlabel("time from cue (s)")
ax[0].set_ylabel("projection (a.u.)"); ax[0].legend(fontsize=7); plt.tight_layout(); plt.show()
print(f"Scaled per session; lines from {min(ext):.2f} to {max(ext):.2f}, none outside the axes; bands are the bootstrap SD of the central 98% of iterations")
''', 'claim:fig4b-invariant-mode')
md("""@@R:fig4a-predictive-mode@@

@@R:fig4b-invariant-mode@@""")

md("""@@Q:figs12-two-modes-variance@@""")
code('''
cid = "figs12-two-modes-variance"
rows = []
for k, out in enumerate(mode_runs(cid, ["control"])):
    for r in "ab":
        q, W, an = out["control", r]
        E, E1 = alm.explained(q, W), alm.explained(q, ONES(q))
        for w in "abc":
            for f in ("i", "ii"):
                tot = E[w, f].sum(1)
                rows.append(dict(seed=k, cells=f"({r})", window=f"({w})", rates=f"({f})", predictive=E[w, f][:, 0].mean(), invariant=E[w, f][:, 1].mean(), both=tot.mean(), ci=str(alm.ci(tot).round(1).tolist()),
                                 without_bootstrap=E1[w, f].sum(), within=abs(tot.mean() - 55.1) <= 7.6))
R = pd.DataFrame(rows)
print("Share of the summed squared activity (%) on the two modes, control, days 1 to 3, claim's seed:")
print(R[R.seed == 0].drop(columns="seed").round(1).to_string(index=False))
print("\\nMean over iterations, range over the five seeds:")
print(R.groupby(["cells", "window", "rates"]).both.agg(["min", "max"]).round(1).T.to_string())
print("Expected 55.1 +- 7.6, that is 47.5 to 62.7; readings within it:", int(R[R.seed == 0].within.sum()), "of", int((R.seed == 0).sum()))
''', 'claim:figs12-two-modes-variance')
md("""@@R:figs12-two-modes-variance@@""")

md("""@@Q:figs13de-uncued-licks@@""")
code('''
rows = []
for k, out in enumerate(mode_runs("figs13de-uncued-licks", ["control"])):
    for r in "ab":
        q, W, an = out["control", r]
        E = alm.explained(q, W)
        for f in ("i", "ii"):
            c, u = E["c", f], E["uncued", f]
            rows.append(dict(seed=k, cells=f"({r}) {len(an)}", rates=f"({f})", pred_cued=np.median(c[:, 0]), pred_uncued=np.median(u[:, 0]), p_pred=max((c[:, 0] <= u[:, 0]).mean(), 1e-3),
                             inv_cued=np.median(c[:, 1]), inv_uncued=np.median(u[:, 1]), p_inv=max((c[:, 1] <= u[:, 1]).mean(), 1e-3)))
R = pd.DataFrame(rows)
R["both"] = (R.p_pred < 0.05) & (R.p_inv < 0.05)
print("Share of activity (%) on each mode 0.5 s before the lick, medians over iterations; one-sided p (cued not larger):")
print(R.sort_values(["rates", "seed"], kind="stable").round(3).to_string(index=False))
print("Paper's panels: predictive about 28 cued and 10 uncued, invariant about 27 and 10 (read from the plots of Supplementary Fig. 13d and 13e)")
''', 'claim:figs13de-uncued-licks')
md("""@@R:figs13de-uncued-licks@@""")

md("""@@Q:fig4d-angle-amplitude@@""")
code('''
def angles(cid, groups):
    rows = []
    for k, out in enumerate(mode_runs(cid, groups)):
        for (g, r), (q, W, an) in out.items():
            n_in = pd.Series(q["s"]).map(pd.Series(q["s"]).value_counts()).to_numpy()
            for scale, ses, keep in (("per session", True, np.ones(len(an), bool)), ("per session, 10+ cells", True, n_in >= 10), ("pooled", False, np.ones(len(an), bool))):
                qq = {n: v[keep] for n, v in q.items()}
                WW = W if keep.all() else alm.boot_weights(np.random.default_rng(alm.seed(cid, k) + 50), an[keep], qq["s"], 1000)
                a1, l1 = alm.angle_amplitude(alm.project(qq, ONES(qq), ses))
                a, l = alm.angle_amplitude(alm.project(qq, WW, ses))
                sa, sl = alm.line(a, BC)[0], alm.line(l, BC)[0]
                sa, sl = sa[np.isfinite(sa)], sl[np.isfinite(sl)]
                rows.append(dict(group=g, cells=f"({r})", n=int(keep.sum()), mice=len(set(an[keep])), sessions=len(set(qq["s"])), scaling=scale, seed=k, angle=str(a1[0].round(2).tolist()), amplitude=str(l1[0].round(2).tolist()),
                                 slope_angle=np.median(sa), p_angle=max((sa <= 0).mean(), 1e-3), slope_amp=np.median(sl), p_amp=max((sl >= 0).mean(), 1e-3)))
    R = pd.DataFrame(rows)
    return R.sort_values(["group", "cells", "scaling", "seed"], ascending=[True, MAIN == "a", True, True], kind="stable")


R4d = angles("fig4d-angle-amplitude", ["control"])
print("Angle (rad) from the 0.2 s state to the lick state and amplitude, by lick bin", BC.tolist(), "; slopes are bootstrap medians, p the share of iterations with the wrong sign:")
print(R4d.drop(columns=["group"]).round(3).to_string(index=False))
''', 'claim:fig4d-angle-amplitude')
md("""@@R:fig4d-angle-amplitude@@""")

md("""@@Q:fig6e-predictive-mode-preserved@@

@@Q:fig6f-invariant-mode-reduced@@""")
code('''
def mode_shares(cid, which_mode):
    rows = []
    for k, out in enumerate(mode_runs(cid)):
        E = {key: alm.explained(q, W) for key, (q, W, an) in out.items()}
        q, W, an = out["IT", MAIN]
        s9 = an != "SM252"
        q9 = {n: v[s9] for n, v in q.items()}
        E["IT without SM252", MAIN] = alm.explained(q9, alm.boot_weights(np.random.default_rng(alm.seed(cid, k) + 9), an[s9], q9["s"], 1000))
        for r in "ab":
            for w in "abc":
                for f in ("i", "ii"):
                    c = E["control", r][w, f][:, which_mode]
                    row = dict(seed=k, cells=f"({r})", window=f"({w})", rates=f"({f})", control=c.mean())
                    for g in GROUPS[1:] + (["IT without SM252"] if r == MAIN else []):
                        v = E[g, r][w, f][:, which_mode]
                        row[g], row["p " + g] = v.mean(), alm.p_two(v - c)
                    rows.append(row)
    return pd.DataFrame(rows)


def show_shares(R, test):
    main = R[(R.cells == f"({MAIN})") & (R.window == "(a)") & (R.rates == "(i)")]
    print("Main reading, cells (" + MAIN + "), window (a), rates (i); one row per seed:"); print(main.round(3).to_string(index=False))
    print("Other readings, claim's seed:"); print(R[(R.seed == 0)].drop(main.index[0]).drop(columns="seed").round(3).to_string(index=False))
    print("Criterion met per reading (seeds out of 5):")
    print(R.assign(met=R.apply(test, axis=1)).groupby(["cells", "window", "rates"]).met.sum().to_string())


A3 = 0.05 / 3
R6e = mode_shares("fig6e-predictive-mode-preserved", 0)
print("Activity explained by the predictive mode (%), days 1 to 3, two-sided p against control; level 0.0167")
show_shares(R6e, lambda r: all(r["p " + g] >= A3 for g in GROUPS[1:]))
''', 'claim:fig6e-predictive-mode-preserved')
code('''
R6f = mode_shares("fig6f-invariant-mode-reduced", 1)
print("Activity explained by the invariant mode (%), days 1 to 3, two-sided p against control; level 0.0167")
show_shares(R6f, lambda r: r["PTupper"] < r["control"] and r["p PTupper"] < A3 and r["p PTlower"] >= A3 and r["p IT"] >= A3)
print("PTupper lower than control (any p), rows:", int((R6f.PTupper < R6f.control).sum()), "of", len(R6f))
q, W, an = next(iter(mode_runs("fig6f-invariant-mode-reduced")))["PTupper", MAIN]
print("PTupper cells by mouse:", pd.Series(an).value_counts().to_dict())
for a in sorted(set(an)):
    k = an != a
    qq = {n: v[k] for n, v in q.items()}
    print(f"  without {a}: invariant share {alm.explained(qq, ONES(qq))['a', 'i'][0, 1]:.1f}% ({int(k.sum())} cells)")
main = R6f[(R6f.cells == f"({MAIN})") & (R6f.window == "(a)") & (R6f.rates == "(i)") & (R6f.seed == 0)].iloc[0]
pm = R6e[(R6e.cells == f"({MAIN})") & (R6e.window == "(a)") & (R6e.rates == "(i)") & (R6e.seed == 0)].iloc[0]
fig, ax = plt.subplots(1, 2, figsize=(8, 3.2), sharey=True)
for a, r, t in ((ax[0], pm, "predictive mode"), (ax[1], main, "invariant mode")):
    a.bar(range(4), [r[g] for g in GROUPS], color=[COL[g] for g in GROUPS]); a.set_xticks(range(4), GROUPS); a.set_title(t)
ax[0].set_ylabel("activity explained (%)"); plt.tight_layout(); plt.show()
print("Bars: means over bootstrap iterations of the main reading, claim's seed, from", round(min(min(pm[g], main[g]) for g in GROUPS), 1), "to", round(max(max(pm[g], main[g]) for g in GROUPS), 1), "%")
''', 'claim:fig6f-invariant-mode-reduced')
md("""@@R:fig6e-predictive-mode-preserved@@

@@R:fig6f-invariant-mode-reduced@@""")

md("""@@Q:fig6h-ptupper-angle-flat@@

@@Q:figs13g-ptlower-it-angle@@""")
code('''
R6h = angles("fig6h-ptupper-angle-flat", ["control", "PTupper"])
print("Slope of the angle on lick time; the claim needs p >= 0.05 for PTupper and p < 0.05 for control:")
print(R6h.drop(columns=["amplitude", "slope_amp", "p_amp"]).round(3).to_string(index=False))
''', 'claim:fig6h-ptupper-angle-flat')
code('''
R13g = angles("figs13g-ptlower-it-angle", ["PTlower", "IT"])
print("Slope of the angle on lick time; the claim needs p < 0.05 and a rising angle in both:")
print(R13g.drop(columns=["amplitude", "slope_amp", "p_amp"]).round(3).to_string(index=False))
''', 'claim:figs13g-ptlower-it-angle')
md("""@@R:fig6h-ptupper-angle-flat@@

@@R:figs13g-ptlower-it-angle@@""")

md("""
## Manipulations (Fig. 6, Supplementary Figs. 9, 13a and 14)
""")
md("""@@Q:figs13a-behaviour-in-recordings@@""")
code('''
cid = "figs13a-behaviour-in-recordings"
Bt = B.pivot_table(index=["group", "animal"], columns="day", values="lick")
print("Mean over mice of the median first lick time (s), M13; mice per day:")
print(pd.concat([Bt.groupby("group").mean().round(3), Bt.groupby("group").count().add_prefix("n day ")], axis=1).loc[GROUPS].to_string())
rows = []
for sd in alm.seeds(cid):
    rng = np.random.default_rng(sd)
    rows.append({f"{g} day {d}": alm.boot_mean_diff(rng, Bt.loc["control"][d].dropna().to_numpy(), Bt.loc[g][d].dropna().to_numpy()) for g in GROUPS[1:] for d in range(4)})
print("\\nTwo-sided bootstrap p against control, one row per seed; level 0.05/12 = 0.0042:")
show(rows, 4)
rng = np.random.default_rng(alm.seed(cid) + 1)
print("The same test on the paper's own values (Source Data, Supplementary Fig. 13a):", {f"{g} day {d}": round(alm.boot_mean_diff(rng, paper_rows["Control"][:, d] if "Control" in paper_rows else paper_rows["control"][:, d], paper_rows[g][:, d]), 4) for g in GROUPS[1:] for d in (2, 3)})
print("Sessions whose engaged window (M13) was shorter than 100 cue trials:", int((B.n < 100).sum()), "; sessions where the end rule left no window and the session end was used:", int((~B.window).sum()))
''', 'claim:figs13a-behaviour-in-recordings')
md("""@@R:figs13a-behaviour-in-recordings@@""")

md("""@@Q:figs9r-proportions-unchanged@@""")
code('''
cid = "figs9r-proportions-unchanged"
rows = []
for sd, R, mod in zip(alm.seeds(cid), alm.regressions(S, alm.seeds(cid)), alm.modulations(S, alm.seeds(cid))):
    day3 = np.any([group_mask(g, (3,)) for g in GROUPS], 0)
    tm = day3 & HAS & (mod != 0)
    ms = {"task-modulated": ((mod != 0) * 1.0, day3, "sessions"), "lick-time cells": ((R.p_lick < 0.05).to_numpy(float), day3 & HAS, "sessions"),
          "trial cells": ((R.p_trial < 0.05).to_numpy(float), day3 & HAS, "sessions"), "cue response": (COEF.bias.to_numpy(), tm, "cells"), "CV": (COEF.cv.to_numpy(), tm, "cells"),
          "CV, |mean|": (np.abs(COEF.cv.to_numpy()), tm, "cells"), "lick-time cells, modulated only": ((R.p_lick < 0.05).to_numpy(float), tm, "sessions"), "cue response, all cells": (COEF.bias.to_numpy(), day3 & HAS, "cells")}
    for name, (v, m, main) in ms.items():
        k = kw(np.where(m, v, np.nan), C.group, (SESSION, ANIMAL))
        stat = np.median if name.startswith("CV") else np.mean
        rows.append({"measure": name, **{g: stat(v[m & (C.group == g).to_numpy()]) for g in GROUPS}, **{f"KW {u}": k[u] for u in k}, "main unit": main, "main p > 0.05": k[main] > 0.05})
R9 = pd.DataFrame(rows).sort_values("measure", kind="stable", key=lambda s: s.map({n: i for i, n in enumerate(ms)}))
print("Day 3, control and the three manipulations; five seeds per measure (medians for the CV):")
print(R9.round(3).to_string(index=False))
print("Cells per group:", {g: int(group_mask(g, (3,)).sum()) for g in GROUPS})
''', 'claim:figs9r-proportions-unchanged')
md("""@@R:figs9r-proportions-unchanged@@""")

md("""@@Q:fig6c-ptlower-lick-time-coefficient@@

@@Q:fig6d-trial-coefficient-similar@@""")
code('''
def against_control(cid, v, stat=alm.mad):
    rows = []
    for sd, mod in zip(alm.seeds(cid), alm.modulations(S, alm.seeds(cid))):
        cc = PYR & HAS & (mod != 0)
        row = {"control": stat(v[group_mask("control", (3,), cc)])}
        for g in GROUPS[1:] + ["IT no SM252"]:
            a, b = group_mask("control", (3,), cc), group_mask(g[:2] if g.startswith("IT") else g, (3,), cc)
            if g == "IT no SM252": b &= ANIMAL != "SM252"
            m = a | b
            d, p, _ = alm.wasserstein_perm(np.random.default_rng(sd), v[m], b[m].astype(int), ANIMAL[m])
            row.update({g: stat(v[b]), f"dist {g}": d, f"p {g}": p})
        rows.append(row)
    return pd.DataFrame(rows), cc


R6c, cc = against_control("fig6c-ptlower-lick-time-coefficient", BL)
print("MAD of the lick-time coefficient (spikes/s per s) on day 3, Wasserstein distance from control and p over animal labels; level 0.0167:")
print(R6c.round(3).to_string(index=False))
print("By mouse:", {g: {a: round(alm.mad(BL[group_mask(g, (3,), cc) & (ANIMAL == a)]), 2) for a in sorted(set(ANIMAL[group_mask(g, (3,), cc)]))} for g in ("control", "PTlower")})
print("Slowest mice: median lick time on day 3 by mouse, control", Bt.loc["control"][3].round(2).to_dict(), "PTlower", Bt.loc["PTlower"][3].round(2).to_dict())
''', 'claim:fig6c-ptlower-lick-time-coefficient')
code('''
R6d, _ = against_control("fig6d-trial-coefficient-similar", BT)
print("MAD of the trial-number coefficient on day 3, distance from control and p; level 0.0167:")
print(R6d.round(3).to_string(index=False))
''', 'claim:fig6d-trial-coefficient-similar')
md("""@@R:fig6c-ptlower-lick-time-coefficient@@

@@R:fig6d-trial-coefficient-similar@@""")

md("""@@Q:fig6i-it-dimensionality@@""")
code('''
cid = "fig6i-it-dimensionality"


def one_pca(Z, an, sd):
    return alm.pca_measures(Z, an, np.random.default_rng(sd))


jobs, tags = [], []
mods = alm.modulations(S, alm.seeds(cid))
for b in (1, 2):
    for k, sd in enumerate(alm.seeds(cid)):
        for j, g in enumerate(GROUPS):
            sel_ = np.concatenate([np.arange(OFFSET[i], OFFSET[i + 1]) for i in DAYS13[g]])
            X = alm.psths(S, sd, [b], -0.1, CT[b] + 0.1, box=0.05, which=DAYS13[g])[:, 0]
            for r, m in (("a", PYR[sel_]), ("b", PYR[sel_] & (mods[k][sel_] != 0))):
                m = m & np.isfinite(X[:, 0])
                m[m] = X[m].std(1) > 0
                Z = X[m].astype(float)
                Z = (Z - Z.mean(1, keepdims=True)) / Z.std(1, keepdims=True)
                jobs.append((Z, ANIMAL[sel_][m], sd + 10 * j)); tags.append((b, r, k, g))
                if g == "IT":
                    q = ANIMAL[sel_][m] != "SM252"
                    jobs.append((Z[q], ANIMAL[sel_][m][q], sd + 40)); tags.append((b, r, k, "IT no SM252"))
RES = dict(zip(tags, alm.pmap(one_pca, jobs)))
SIZE = {t: (len(j[0]), len(set(j[1]))) for t, j in zip(tags, jobs)}
rows = []
for b in (1, 2):
    for r in "ab":
        for k in range(5):
            row = dict(bin=f"{alm.BINS[b]:.2f}-{alm.BINS[b + 1]:.2f}", cells=f"({r})", seed=k)
            for q, name in enumerate(("PC1 %", "PCs 90%", "part. ratio")):
                for g in GROUPS: row[f"{name} {g}"] = RES[b, r, k, g][:, q].mean()
                for g in GROUPS[:3]: row[f"p {name} {g}"] = alm.p_two(RES[b, r, k, "IT"][:, q] - RES[b, r, k, g][:, q])
                row[f"p {name} control, no SM252"] = alm.p_two(RES[b, r, k, "IT no SM252"][:, q] - RES[b, r, k, "control"][:, q])
            rows.append(row)
R6i = pd.DataFrame(rows)
print("Cells and mice, claim's seed:", {t[:2] + (t[3],): v for t, v in SIZE.items() if t[2] == 0})
for name in ("PC1 %", "PCs 90%", "part. ratio"):
    print(f"\\n{name}: means over iterations and two-sided p of IT against each group (level 0.0167)")
    print(R6i[["bin", "cells", "seed"] + [c for c in R6i if name in c]].round(3).to_string(index=False))
# How far this rests on the unit resampled: cells only, animals kept
rng = np.random.default_rng(alm.seed(cid) + 1)
one = {g: jobs[tags.index((1, "a", 0, g))] for g in GROUPS}
fix = {g: alm.pca_measures(Z, np.zeros(len(Z)), rng, 500) for g, (Z, an, _) in one.items()}
print("\\nVariant, cells resampled without resampling animals, 0.30-0.45 s, cells (a): PC1 %", {g: round(v[:, 0].mean(), 1) for g, v in fix.items()}, "p of IT", {g: alm.p_two(fix["IT"][:, 0] - fix[g][:, 0]) for g in GROUPS[:3]},
      "; PCs for 90%", {g: round(v[:, 1].mean(), 2) for g, v in fix.items()}, "p", {g: alm.p_two(fix["IT"][:, 1] - fix[g][:, 1]) for g in GROUPS[:3]})
''', 'claim:fig6i-it-dimensionality')
md("""@@R:fig6i-it-dimensionality@@""")

md("""@@Q:figs14-fast-spiking-similar@@""")
code('''
TF, XF, MODF = fig3ce("figs14-fast-spiking-similar", FSU)
print("Cue response per lick bin and in no-lick trials, claim's seed:")
for st in STAGES:
    t = TF[st]
    print(f"  {st:9s} n={t['n']:3d}", t["point"].round(1).tolist(), f"no lick {t['nolick']:.1f} (in {100 * t['has']:.0f}% of cells)")
''', 'claim:figs14-fast-spiking-similar')
md("""@@R:figs14-fast-spiking-similar@@""")
E
cat > $TMPDIR/nb/part4.py <<'E'
md("""
## Behaviour (Figs. 1 and 2), on the paper's Source Data

These claims are `data: elsewhere`: they use the per-mouse values of the paper's Source Data workbook, not the
dataset. The workbook holds the median lick time (and CV) per mouse and day already computed by the authors, so M13's
trial selection cannot be repeated; the comparison between groups is.
""")
code('''
D7 = [f"Day{i}" for i in range(7)]


def compare(G, pairs, cid, days):
    """Two-sided bootstrap of the difference of means over mice, 10000 iterations (Supplementary Table 3), five seeds."""
    rows = []
    for k, sd in enumerate(alm.seeds(cid)):
        rng = np.random.default_rng(sd)
        for name, a, b in pairs:
            rows.append({"comparison": name, "n": f"{len(G[a])}, {len(G[b])}", "seed": k, **{f"p {d}": alm.boot_mean_diff(rng, G[a][:, i], G[b][:, i]) for i, d in enumerate(days)},
                         **({f"diff {d}": G[b][:, i].mean() - G[a][:, i].mean() for i, d in enumerate(days)} if k == 0 else {})})
    R = pd.DataFrame(rows)
    p = R[["comparison", "n", "seed"] + [f"p {d}" for d in days]].sort_values(["comparison", "seed"], kind="stable")
    print(p.round(4).to_string(index=False))
    print("Difference of means (second minus first group, s):")
    print(R[R.seed == 0][["comparison"] + [f"diff {d}" for d in days]].round(3).to_string(index=False))
    return R


G1c, G2c = alm.by_group(SD["Fig. 1c"], D4), alm.by_group(SD["Fig. 2c"], D4)
G2g, G2h, G2j = (alm.by_group(SD[x], D7) for x in ("Fig. 2g", "Fig. 2h", "Fig. 2j"))
G1f, G1g = alm.by_group(SD["Fig. 1f"], D4), alm.by_group(SD["SupFig. 1g"], D4)
G1k = alm.by_group(SD["SupFig. 1k"], D4, "Light Condition")
''')
md("""@@Q:fig1b-delay-learning@@""")
code('''
kinds = {"Fig. 2g controls": [G2g["PTupper Control"], G2g["IT Control"]], "Fig. 2h light off": [G2h[t + ", Light Off"] for t in ("PT upper", "IT", "CT")],
         "Fig. 2h unconjugated SN, light on": [G2h[t + ", Unconjugated control"] for t in ("PT upper", "IT", "CT")], "Fig. 2j controls": [G2j["Control (CaMKIIα fl/fl)"]]}
v = {k: np.concatenate([x[:, 6] for x in L]) for k, L in kinds.items()}
desc = lambda a: f"n = {len(a)}, day 6 mean {a.mean():.3f} s, SEM {a.std(ddof=1) / np.sqrt(len(a)):.3f}, within 1.36 +- 0.11: {abs(a.mean() - 1.36) <= 0.11}"
for k, a in v.items(): print(f"{k:36s}", desc(a))
ks = list(v)
a = np.concatenate([v[ks[0]], v[ks[1]], v[ks[3]]])
print("\\n(a) every mouse without a manipulation, six days: ", desc(a))
print("    the same with the unconjugated SN controls:    ", desc(np.concatenate(list(v.values()))))
print("    the two Fig. 2h control kinds, 34 mice:         ", desc(np.concatenate([v[ks[1]], v[ks[2]]])))
print("(b) none of these mice was recorded, so (b) is the same mice")
allm = np.concatenate([x for k in (ks[0], ks[1], ks[3]) for x in kinds[k]])
print("Mean lick time by day, (a):", allm.mean(0).round(2).tolist())
''', 'claim:fig1b-delay-learning')
md("""@@R:fig1b-delay-learning@@""")
md("""@@Q:fig1c-alm-paaip2-blocks-learning@@

@@Q:fig1c-light-alone-no-effect@@

@@Q:fig1c-m1-no-block@@""")
code('''
r = compare(G1c, [("ALM paAIP2, light off, on", "ALM bulk, Light Off", "ALM bulk, Light On")], "fig1c-alm-paaip2-blocks-learning", D4)
print("Level 0.0125. Paper: 0.4956, 0.6526, < 0.0002, < 0.0002 (n = 6, 6; the workbook has 7 light-off mice)")
''', 'claim:fig1c-alm-paaip2-blocks-learning')
code('''
r = compare(G1c, [("no paAIP2, light off, on", "Control, Light Off", "Control, Light On")], "fig1c-light-alone-no-effect", D4)
print("Level 0.0125. Paper: 0.7710, 0.3610, 0.3246, 0.0424")
''', 'claim:fig1c-light-alone-no-effect')
code('''
m1 = "M1 bulk, Light On"
r = compare(G1c, [("(a) control light off, M1 on", "Control, Light Off", m1), ("(b) control light on, M1 on", "Control, Light On", m1), ("(c) ALM light on, M1 on", "ALM bulk, Light On", m1)], "fig1c-m1-no-block", D4)
print("Level 0.0125")
''', 'claim:fig1c-m1-no-block')
md("""@@R:fig1c-alm-paaip2-blocks-learning@@

@@R:fig1c-light-alone-no-effect@@

@@R:fig1c-m1-no-block@@""")
md("""@@Q:figs1k-after-reward-light@@

@@Q:figs1gi-variability-unchanged@@

@@Q:figs1j-weber@@""")
code('''
r = compare(G1k, [("light off, light after reward", "paAIP2 no Light", "paAIP2 Light on (only after reward)")], "figs1k-after-reward-light", D4)
print("Level 0.0125")
''', 'claim:figs1k-after-reward-light')
code('''
TYPES = ["Control", "ALM bulk", "PT all", "PTupper", "PTlower", "L2/3 IT", "L5 IT", "CT"]
r = compare(G1g, [(t, t + ", Light Off", t + ", Light On") for t in TYPES], "figs1gi-variability-unchanged", D4)
pc = r[[f"p {d}" for d in D4]]
print("Smallest p over groups and days, per seed:", pc.groupby(r.seed).min().min(axis=1).tolist(), "; level 0.0125")
tr_ = SD["SupFig. 1i"]
print("\\nTrials per session (sheet SupFig. 1i), medians, light off against on:")
dcol = [c for c in tr_.columns if str(c).startswith("Day")]
Gt = alm.by_group(tr_, dcol)
rng = np.random.default_rng(alm.seed("figs1gi-variability-unchanged") + 1)
for t in TYPES:
    a, b = Gt[t + ", Light Off"], Gt[t + ", Light On"]
    d = np.median(rng.choice(a, (10000, len(a))), 1) - np.median(rng.choice(b, (10000, len(b))), 1)
    print(f"  {t:9s}", {c: round(alm.p_two(d[:, i]), 4) for i, c in enumerate(dcol)})
''', 'claim:figs1gi-variability-unchanged')
code('''
w = SD["SupFig. 1j"].dropna(subset=["Mean", "Std"])
want = {"During Learning": (0.49, 0.07), "paAIP2": (0.53, 0.11), "Expert": (1.0, 0.35)}
for name, (e, tol) in want.items():
    d = w[w.Group == name]
    x, y = d.Mean.to_numpy(float), d.Std.to_numpy(float)
    est, out = np.polyfit(x, y, 1)[0], []
    for sd in alm.seeds("figs1j-weber"):
        i = np.random.default_rng(sd).integers(0, len(x), (2000, len(x)))
        bs = alm.line(y[i], x[i])[0]
        out.append((bs.mean().round(3), *np.percentile(bs, [5, 95]).round(2)))
    print(f"{name:16s} n = {len(x)} blocks, least-squares slope {est:.3f}; bootstrap mean, 5%, 95% per seed {[tuple(float(z) for z in o) for o in out]}; expected {e} +- {tol}: {abs(est - e) <= tol}")
    print(" " * 16, f"line through the origin: {(x * y).sum() / (x * x).sum():.3f}; mean lick times {x.min():.2f} to {x.max():.2f} s")
''', 'claim:figs1j-weber')
md("""@@R:figs1k-after-reward-light@@

@@R:figs1gi-variability-unchanged@@

@@R:figs1j-weber@@""")
md("""@@Q:fig1d-cue-association@@

@@Q:fig1e-expert-execution@@

@@Q:fig1f-camk2a-cko@@""")
code('''
h = SD["Fig.1d"]
taxis = h.iloc[0, 4:].astype(float).to_numpy()
cue = h[h.TrialType == "Cue"]
dens = cue.iloc[:, 4:].astype(float).to_numpy()
ok = np.isfinite(taxis) & np.isfinite(dens).all(0)
taxis, dens = taxis[ok], dens[:, ok]
step = np.median(np.diff(taxis))
cum = np.cumsum(dens, 1) / dens.sum(1, keepdims=True)
print("Bins of the lick-time histograms:", taxis.min(), "to", taxis.max(), "s in steps of", step.round(3), "; sums per mouse", dens.sum(1).round(2).tolist())
med = np.array([np.interp(0.5, c, taxis) for c in cum]); mean = (dens * taxis).sum(1) / dens.sum(1)
on = cue["Light Condition"].eq("Light on").to_numpy()
print(pd.DataFrame(dict(mouse=cue.Animal.to_numpy(), light=cue["Light Condition"].to_numpy(), median=med.round(3), mean=mean.round(3))).to_string(index=False))
for n, v_ in (("(a) median", med), ("(b) mean", mean)):
    print(n, "rank sum, normal approximation p =", stats.ranksums(v_[on], v_[~on]).pvalue.round(4), "; exact p =", stats.mannwhitneyu(v_[on], v_[~on], method="exact").pvalue.round(4))
print("Paper: p = 0.571, 3 light-on and 5 light-off mice")
''', 'claim:fig1d-cue-association')
code('''
e = SD["Fig. 1e"]
pa = e[e.Group == "PAAIP2"]
d = (pa.PostMedianLicktime - pa.PreMedianLicktime).to_numpy(float)
wt = e[e.Group == "WT"]
dw = (wt.PostMedianLicktime - wt.PreMedianLicktime).dropna().to_numpy(float)
print(len(d), "sessions; post minus pre: mean", d.mean().round(4), "median", np.median(d).round(4), "s; sorted:", np.sort(d).round(3).tolist())
print("Light-off reference (random onsets):", len(dw), "values, mean", dw.mean().round(4), "SD", dw.std().round(3))
for k, sd in enumerate(alm.seeds("fig1e-expert-execution")):
    bs = np.random.default_rng(sd).choice(d, (10000, len(d)))
    ref = np.random.default_rng(sd + 1).choice(dw, (10000, len(d)))
    print(f"seed {k}: two-sided bootstrap over sessions, mean p = {alm.p_two(bs.mean(1)):.4f}, median p = {alm.p_two(np.median(bs, 1)):.4f}; against the light-off reference, mean p = {alm.p_two(bs.mean(1) - ref.mean(1)):.4f}, median p = {alm.p_two(np.median(bs, 1) - np.median(ref, 1)):.4f}")
print("Two-sided signed-rank p =", stats.wilcoxon(d).pvalue.round(4), "(Supplementary Fig. 3k prints 0.48 for the recorded sessions); without the two largest changes, mean", np.sort(d)[2:].mean().round(4))
print("Paper: bootstrap p = 0.117. The workbook does not name the mice, so reading (b), mice then sessions, cannot be run")
''', 'claim:fig1e-expert-execution')
code('''
r = compare(G1f, [("control, knockout", "WT", "cKO")], "fig1f-camk2a-cko", D4)
print("Level 0.0125. Paper: 0.8570, 0.0440, 0.0028, 0.0062")
''', 'claim:fig1f-camk2a-cko')
md("""@@R:fig1d-cue-association@@

@@R:fig1e-expert-execution@@

@@R:fig1f-camk2a-cko@@""")
md("""@@Q:fig2c-pt-required@@

@@Q:fig2c-it-ct-not-required@@""")
code('''
r = compare(G2c, [(t, t + ", Light Off", t + ", Light On") for t in ("PT all", "PTupper", "PTlower")], "fig2c-pt-required", D4)
print("Level 0.0125. Paper, day 3: < 0.0002 in all three; day 2: 0.0048, 0.0126, 0.0022")
''', 'claim:fig2c-pt-required')
code('''
r = compare(G2c, [(t, t + ", Light Off", t + ", Light On") for t in ("L2/3 IT", "L5 IT", "CT")], "fig2c-it-ct-not-required", D4)
print("Level 0.0125. Paper, day 3: 0.9398, 0.8474, 0.0608")
''', 'claim:fig2c-it-ct-not-required')
md("""@@R:fig2c-pt-required@@

@@R:fig2c-it-ct-not-required@@""")
md("""@@Q:fig2g-crispr-ko@@

@@Q:fig2h-cofilin-ptupper@@

@@Q:fig2h-cofilin-it-ct@@""")
code('''
r = compare(G2g, [("PTupper control, knockout", "PTupper Control", "PTupper CRISPR"), ("IT control, knockout", "IT Control", "IT CRISPR")], "fig2g-crispr-ko", D7)
print("Level 0.05/7 = 0.0071. Paper: PTupper day 0 0.2756, day 3 0.0004, day 6 < 0.0002; IT day 6 0.4296")
''', 'claim:fig2g-crispr-ko')
code('''
r = compare(G2h, [("PTupper light off, on", "PT upper, Light Off", "PT upper, Light On"), ("PTupper unconjugated, Cofilin-SN", "PT upper, Unconjugated control", "PT upper, Light On")], "fig2h-cofilin-ptupper", D7)
print("Level 0.05/14 = 0.0036. Paper, day 6: < 0.0002 in both")
''', 'claim:fig2h-cofilin-ptupper')
code('''
r = compare(G2h, [(f"{t} {n}", f"{t}, {a}", f"{t}, Light On") for t in ("IT", "CT") for n, a in (("light off, on", "Light Off"), ("unconjugated, Cofilin-SN", "Unconjugated control"))], "fig2h-cofilin-it-ct", D7)
print("Smallest p per seed:", r[[f"p {d}" for d in D7]].groupby(r.seed).min().min(axis=1).tolist(), "; level 0.0036")
''', 'claim:fig2h-cofilin-it-ct')
md("""@@R:fig2g-crispr-ko@@

@@R:fig2h-cofilin-ptupper@@

@@R:fig2h-cofilin-it-ct@@""")
md("""@@Q:fig2j-pt-cortexwide-cko@@

@@Q:fig2j-it-cortexwide-cko@@""")
code('''
ctl, pt, it = "Control (CaMKIIα fl/fl)", "PT Fezf2-CreER;CamKIIa fl/fl", "IT PlexinD1-CreER;CamKIIa fl/fl"
r = compare(G2j, [("control, PT knockout", ctl, pt), ("IT knockout, PT knockout", it, pt)], "fig2j-pt-cortexwide-cko", D7)
print("Level 0.05/21 = 0.0024. Table 3, PT against control, days 0 to 6: 0.5179 0.5764 0.8357 0.0015 0.8125 0.0012 0.0001; PT against IT: 0.7238 0.749 0.5235 0.0058 0.0004 0.0018 0.0006")
''', 'claim:fig2j-pt-cortexwide-cko')
code('''
r = compare(G2j, [("control, IT knockout", ctl, it)], "fig2j-it-cortexwide-cko", D7)
print("Level 0.0024. Table 3, IT against control, days 0 to 6: 0.4367 0.8565 0.1603 0.0545 0.0063 0.9681 0.004")
''', 'claim:fig2j-it-cortexwide-cko')
md("""@@R:fig2j-pt-cortexwide-cko@@

@@R:fig2j-it-cortexwide-cko@@""")

md("""
## The two-attractor model (Fig. 4e to 4h, Supplementary Fig. 13h)

A port of `Two_attarctors_model.m` (`alm.model_field`, `alm.model_run`). The code and the Methods differ on the cue input:
the Methods say its amplitude "was constant and lasted for 200 ms", while the code holds it for 40 ms and then ramps it to 0
at 200 ms. The claims' criteria take the code's parameters, so the code's input is the main result and the constant one a variant.
""")
md("""@@Q:fig4eh-two-attractor-model@@""")
code('''
F = alm.model_field()
diag = np.pi / 4
amps, turns = 220 - 22.5 * np.arange(6), 0.1 * np.pi + 0.01 * np.pi * np.arange(6)
for name, ramp in (("code's input (40 ms, then a ramp to 0)", True), ("constant for 200 ms", False)):
    t, x, y = alm.model_run(F, amps, diag - turns, ramp)
    lt, ang, amp = alm.model_measures(t, x, y)
    print(name)
    print(pd.DataFrame({"input amplitude": amps, "input angle (pi)": turns / np.pi, "lick time (s)": lt, "angle at 0.2 s (rad)": ang, "amplitude at 0.2 s": amp, "final y": y[-1]}).round(3).to_string(index=False))
    k = np.isfinite(lt)
    print("  lick time rises as amplitude falls:", bool((np.diff(lt[k]) > 0).all() and (np.diff(amp) < 0).all()), "; angle grows:", bool((np.diff(ang) > 0).all()), "; weakest input returns to baseline:", bool(not k[-1] and abs(y[-1, -1] - 1.5) < 0.1), "\\n")
    if ramp: keep_model = (t, x, y, lt)
fig, ax = plt.subplots(1, 2, figsize=(9, 3.2))
t, x, y, lt = keep_model
for i in range(6):
    ax[0].plot(t, y[:, i], color=shades[i]); ax[1].plot(x[:, i], y[:, i], color=shades[i])
ax[0].set_xlim(-0.2, 1.5); ax[0].set_xlabel("time from cue (s)"); ax[0].set_ylabel("predictive axis"); ax[1].set_xlabel("invariant axis"); ax[1].set_ylabel("predictive axis")
plt.tight_layout(); plt.show()
print("Axis ranges: x", x.min().round(1), "to", x.max().round(1), ", y", y.min().round(1), "to", y.max().round(1), "; the left panel ends at 1.5 s of the 2.5 s after the cue")
''', 'claim:fig4eh-two-attractor-model')
md("""@@R:fig4eh-two-attractor-model@@""")
md("""@@Q:figs13h-model-angle-limits-lick-time@@""")
code('''
A = np.arange(20, 300, 0.5)
for name, ramp in (("code's input", True), ("constant for 200 ms", False)):
    out = []
    for turn in (0, 0.075, 0.15):
        t, x, y = alm.model_run(F, A, diag - turn * np.pi, ramp)
        lt = alm.model_measures(t, x, y)[0]
        thr = A[np.isfinite(lt)].min()
        out.append(dict(angle_pi=turn, weakest_input_with_a_lick=thr, lick_time_there=lt[A == thr][0], longest_lick_time=np.nanmax(lt), at_amplitude=A[np.nanargmax(lt)], strongest_input_lick_time=lt[-1]))
    d = pd.DataFrame(out)
    print(name); print(d.round(3).to_string(index=False)); print("  rises with angle:", bool((np.diff(d.longest_lick_time) > 0).all()), "\\n")
print("Amplitudes 20 to 299.5 in steps of 0.5; the path stays on the code's grid (40) in the code's version")
''', 'claim:figs13h-model-angle-limits-lick-time')
md("""@@R:figs13h-model-angle-limits-lick-time@@""")
md("""@@SUMMARY@@""")
E
cat > $TMPDIR/nb/build.py <<'E'
import sys,re,yaml,nbformat as nf,os
d=os.path.dirname(os.path.abspath(__file__)); root='
ns={}
for p in ('part1','part2','part3','part4'): exec(open(f'{d}/{p}.py').read(),ns)
claims={c['id']:c for c in yaml.safe_load(open(f'{root}/claims/majumder-2026.yaml'))['claims']}
T={}
if os.path.exists(f'{d}/text.py'): exec(open(f'{d}/text.py').read(),T)
R=T.get('R',{}); X=T.get('X',{})
def sub(s):
    def q(m):
        c=claims[m[1]]; return f"### {m[1]}\n\n> {c['statement']}\n>\n> {c['source']}"
    s=re.sub(r'@@Q:([\w-]+)@@',q,s)
    s=re.sub(r'@@R:([\w-]+)@@',lambda m:R.get(m[1],'**Result: pending.**'),s)
    return re.sub(r'@@(\w+)@@',lambda m:X.get(m[1],m[1]),s)
nb=nf.v4.new_notebook(); nb.metadata['kernelspec']={'display_name':'Python 3','language':'python','name':'python3'}
for i,(k,s,t) in enumerate(ns['cells']):
    c=(nf.v4.new_markdown_cell(sub(s)) if k=='markdown' else nf.v4.new_code_cell(s)); c['id']=f'c{i:03d}'
    if t: c.metadata['tags']=t
    nb.cells.append(c)
nf.write(nb,f'{root}/entries/majumder-2026/reproduce_majumder_2026.ipynb'); print(len(nb.cells))
E
cd $TMPDIR; uv pip install -q --python v/bin/python nbformat nbconvert ipykernel pyyaml openpyxl
v/bin/python nb/build.py; cd entries/majumder-2026; time timeout 3000 $TMPDIR/v/bin/python -m nbconvert --to notebook --execute --allow-errors --ExecutePreprocessor.timeout=1500 --output-dir $TMPDIR/out reproduce_majumder_2026.ipynb 2>&1 | tail -3; date -u; git -C ../.. status --short | head
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dump.py <<'E'
import nbformat,sys
n=nbformat.read(sys.argv[1],4); want=sys.argv[2:] 
for c in n.cells:
    if c.cell_type!='code': continue
    tg=','.join(c.metadata.get('tags',[])) or c.source[:40].replace('\n',' ')
    o=''
    for x in c.outputs:
        if x.output_type=='stream' and x.name=='stdout': o+=x.text
        if x.output_type=='error': o+='ERROR '+x.ename+': '+x.evalue+'\n'+''.join(l for l in x.traceback[-3:])[-700:]
    if want and not any(w in tg for w in want): continue
    if want or 'ERROR' in o: print('#####',tg); print(o)
E
cd $TMPDIR; echo ERRORS; v/bin/python dump.py out/reproduce_majumder_2026.ipynb; v/bin/python dump.py out/reproduce_majumder_2026.ipynb sanity finding recording-counts figs9a fig3ce import
```

```
146
[NbConvertApp] Converting notebook reproduce_majumder_2026.ipynb to notebook
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
[NbConvertApp] Writing 992460 bytes to /tmp/claude-1001/out/reproduce_majumder_2026.ipynb

real	4m16.097s
user	8m25.962s
sys	1m3.586s
Mon Dec 28 05:31:18 UTC 2026
 M tools/backfill_summaries.py
 M tools/build_site.py
 M tools/runner/chain.sh
 M tools/runner/describe.py
 M tools/runner/run_requests.py
 M tools/site_assets/app.css
 M tools/site_assets/list.js
?? .bash_profile
?? .bashrc
?? .gitconfig
```

```
ERRORS
##### sanity
Pairs of sessions with the same first 100 lick times: none
Units sharing their first 300 spike times with another unit: 0 of 8028
ERROR KeyError: 'control'
33m"group"[39m, [33m"animal"[39m]):
[32m     20[39m     v = d.set_index([33m"day"[39m).lick.reindex(range([32m4[39m)).to_numpy()
[32m---> [39m[32m21[39m     dist = np.nanmedian(np.abs(paper_rows[g] - v), axis=[32m1[39m)
[32m     22[39m     rows.append([g, a, int(np.argmin(dist)), *np.abs(paper_rows[g][np.argmin(dist)] - v)])
[32m     23[39m match = pd.DataFrame(rows, columns=[[33m"group"[39m, [33m"mouse"[39m, [33m"row"[39m, [33m"day0"[39m, [33m"day1"[39m, [33m"day2"[39m, [33m"day3"[39m])
[32m     24[39m print([33m"\nAbsolute difference (s) between the median lick time here (M13) and the nearest row of the paper's sheet:"[39m)
[31mKeyError[39m: 'control'
##### import os for v in ("OPENBLAS_NUM_THREAD
199 files listed and read from DANDI:001848/0.260705.1606, 163 analysed, in 33 s

##### sanity
                     files  mice  units  pyramidal  fast_spiking  trials  delay_min  delay_max  light_trials
label                                                                                                       
IT_paAIP2               41    10   1489       1322           121   30534       0.10       1.30             0
PTlower_paAIP2          28     7   1620       1436           141   20840       0.10       0.90             0
[... 135 more lines not kept]
```

## Prompt

This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.


Summary:
## 1. Primary Request and Intent

The user (one message, plus system context) asked me to be the **author of a reproduction attempt** in the reproduction registry checked out at ` (branch `attempt/majumder-2026`). Key instructions (verbatim where it matters):

- "Follow docs/protocol.md exactly; it is the whole method... do not read docs/pilot-notes.md or other attempts: part of the point is to test whether the protocol alone is enough." (Only the newest entry, fouke-2025, may be looked at for formats.)
- Target: paper doi:10.1038/s41467-026-74869-1 (Majumder et al. 2026) on DANDI:001848. Claims in `claims/majumder-2026.yaml`: "do not change a claim's statement, expected values or criterion. Take a method detail it lacks from the paper, citing the passage (protocol, "Author", step 1.6)."
- "Use the DANDI API (docs/archives/dandi.md) and stream the NWB files; do not download them to disk. Use a pinned published version of each dataset and record in the notebook header why you chose it."
- "Do steps 1 to 5 of the Author section of the protocol, then run `python tools/entry.py handover entries/<name>` (step 6). Do not verify your own work. Lock, check and run the entry with `python tools/entry.py lock|all entries/<name>`; `uv` is installed. Do not commit or push: the workflow commits your changes."
- Provenance: kind agent; accountable name "CatalystNeuro"; harness "Claude Code"; model "claude-opus-5-6"; protocol: version in docs/protocol.md = `pilot-20`; runner: platform "GitHub Actions", url "https://github.com/encorescience/encore-registry/actions/runs/52227982841". Date 2026-12-28.
- "Write prose plainly: no em dashes, never the word "rather", no bold except the "**Result: ...**" openers the protocol requires. YAML plain scalars must not contain ": " (colon space). If something in the protocol is ambiguous or does not fit this dataset, make a reasonable choice and record it; but never choose a claim's method silently: when the claims file does not give it, take it from the paper and cite the passage; where the paper leaves it open, follow step 1.6 (run every reading, adopt the best-supported choice as a stated assumption or block the claim when no choice is defensible, and record the question for the paper's authors). Ask a reader only when you believe the claims file misreads the paper."
- Final message = concise report with: "(1) the outcome per claim in a table; (2) what was found about the dataset; the assumptions you made and the questions for the paper's authors, if any; the questions you asked a reader, if any; (3) every point where the protocol was unclear, wrong, or missing something, numbered, each with what you did; (4) the runtime and anything that failed."
- "Run every command in the foreground and wait for it to finish: the run ends when you stop, and anything still running is lost. Before a command that may take long, time it on a subset and estimate the whole."
- Time: run started 04:59 UTC, is stopped at 09:59 UTC. "Check the clock with `date -u` between steps. At 09:14 UTC stop analysing and finish": record untested claims as blocked (`too_large` where computation stopped it), write the record, run the entry's checks. (Last clock check: 05:23:53 UTC.)

Org/system constraints that still apply: no em dashes, never "rather"; avoid "genuinely", "delve", "actually", "worth noting", "That said"; no emoji; no "it's not X, it's Y"; no aphorisms; do not invent data; use they/them for people; do not commit/push; do not include user/project details in requests to outside services; sandbox by default, `$TMPDIR`=/tmp/claude-1001 for temp files; do not stage/commit/delete sandbox placeholder files; run Python that reads downloaded untrusted files with `-I` where practical; no fetching the registry's website; do not circumvent bot walls (PMC page showed reCAPTCHA; left alone). System reminders asked to keep commands short (about a minute), split slow ones in parallel, still run every check, not overload the machine, and give the user brief progress updates. Text outside tools is shown to the user.

## 2. Key Technical Concepts

- Dataset DANDI:001848, only one published version `0.260705.1606` (DOI 10.48324/dandi.001848/0.260705.1606; 199 files, 46 mice, 8.06 GB; draft has the same 199 assets/size). Paper cites only the ID, so pin this version.
- NWB layout: `units` (spike_times, trialsID, id), `intervals/trials` (CueOnset, DelayDuration, FirstLick, NoCue, NoLick, GoodTrials, StimTrials, PhotostimulationType, Rewarded, Unrewarded, ActualTrialOnsetTime, start_time, stop_time, id), electrodes table (spike_width, cell_type "Regular spiking"/"Fast siking"/"Others"...). No acquisition/processing. Spikes stored per trial −7..7 s on a made-up clock (trial every 20 s); time from cue = spike − start_time − CueOnset (0.22 or 0.25); FirstLick is already from the cue (rewarded lick − delay ≥ 0).
- Protocol rules: seeds `zlib.crc32(b"majumder-2026/<claim id>")` plus +1000..+4000; outcome = own seed; `seed_sensitive`; tags `sanity`, `claim:<id>`, `finding-<short-name>`; conclusions "**Result: ...**"; findings with kind/about/severity/notebook/output; `assumed: true`; summary/README must carry the "A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method." sentence when any outcome is not/partially reproduced; notebook under 10 minutes ideally, below 60 max; notebooks committed without outputs.
- Methods M1 to M13, open details O1 to O11 are at the head of the claims file.

## 3. Files and Code Sections

- `entries/majumder-2026/alm.py` (CREATED by me; the helper module, about 800 lines): constants; `seed(claim,k)`, `seeds(claim)`; `assets()`, `open_nwb`, `load_session`, `load_all(workers=8)`, `set_days` (day 0 = last session with delay fixed 0.1; stages "day 0","days 1-2","day 3","expert","expert 1.5 s","other"); `count`, `features` (base1, base05, cue, r02, task, pre, w02, warp_k, valid, cuelick, type, trial01; light trials excluded as an assumption); `cell_table`; `pmap` (fork pool, 4 workers); `signed_rank`, `pick`, `modulation`, `_draw`/`draws(S, seeds, nper=10|None)` (returns [(x units×9 types×5 feats [r02,base05,pre,w02 raw,w02 rate], mod)]); `modulations`; `boot_weights`, `wmean`, `wmad`, `mad`, `p_two`, `ci`, `line`, `shown_bins`; `ols_cv`, `regressions(S, seeds, response="cue"|"baseline"|"prelick", shuffle, cv)` (DataFrames with bias, lick, trial, cv, p_lick, p_trial [paired], p2_* [two-sample]); `MIN_REG_TRIALS=60`; `wasserstein_perm(rng,x,g,unit,n)`; `grid`, `psth`, `psths(S, seed, bins, a, b, box, warp, align, which)`; modes: `mode_session`, `modes(S, seeds, which)`, `projector`, `project(m, W, sessions=True|False)`, `explained(m, W)` (keys ("a"|"b"|"c"|"uncued","i"|"ii")), `angle_amplitude(P)`; `pca_measures(Z, animal, rng, n, ncell)` (times as observations, no cross-cell centring; returns PC1 %, PCs for 90%, participation ratio); `engaged_lick_times(s)` → (median, no-response rate, n, window ok); `boot_mean_diff(rng,a,b,n=10000)`; model: `model_field()`, `model_run(field, amp, ang, ramp=True)`, `model_measures(t,x,y)`; outside inputs: `SOURCE_DATA` (https://pmc-oa-opendata.s3.amazonaws.com/PMC13473605.1/41467_2026_74869_MOESM4_ESM.xlsx, MD5 23478b817d6d56d54771f0e0ff1b6473), `source_data()` (dict of DataFrames; needs openpyxl), `by_group(sheet, days, label=None)`.
- `$TMPDIR/nb/part1.py` (CREATED, just written, NOT yet run): notebook builder with `cells`, `md()`, `code(s,*tags)`; placeholders `@@HEADER@@`, `@@SANITY@@`, `@@Q:<claim>@@` (to become quoted claim text), `@@R:<claim>@@` (to become Result text). Contains setup, 3 sanity cells, finding cells (`finding-recordings-missing`, `finding-light-trials`, `finding-counts`), shared functions (stage_mask, group_mask, weights, tuning, kw, against_day0, show), and claim sections: recording-counts, figs9a, fig3ce, fig3i-slope-days12, fig3i-slope-flattens, fig3h-intercept-falls, fig3f-expert-cue-response, figs10c-prelick-invariant, fig3f-expert-temporal-scaling. Needs review: a stray walrus `match[D4_ := [...]]` in the sanity cell; possible cramped recording-counts line; day 0 control "stage other" handling.
- Scratch in `$TMPDIR` (/tmp/claude-1001): `v/` venv (requests h5py remfile numpy scipy pandas matplotlib pynwb numba joblib pymupdf openpyxl pyxlsb), `S.pkl` (reduced features of all sessions, dev cache only; made BEFORE later alm.py edits but features unchanged), `pre.py` (loads S.pkl, gives S, C, keep, tick), `a1..a7.py` exploration, `survey.pkl`, `d.pkl`, `days.pkl`, `code/*.m` (authors' MATLAB), `dl/sd/M4.xlsx`, page PNGs.
- Read: docs/protocol.md, README.md, docs/archives/dandi.md, claims/majumder-2026.yaml, papers/datasets/majumder-2026.yaml, paper text, fouke-2025 entry (header/entry.yaml/requirements.in/README partly shown; the attempt file `attempts/fouke-2025-01.yaml` output was truncated and must be re-read for the record format). docs/design.md was not read.
- fouke `entry.yaml` format: schema_version: 1; name; type: reproduction; title; description; license: Apache-2.0; notebooks: [{path, title, runtime_minutes}]; helpers: [..]; related: [{id: dandi:001848/0.260705.1606, relation: uses_data},{id: doi:..., relation: reproduces}]. `requirements.in` lists plain packages (e.g. h5py, matplotlib, numpy, pandas, remfile, requests, scipy, openpyxl for this entry). lock adds `python`.
- Pre-existing modified/untracked files in git status (tools/*.py, app.css, list.js, tools/api_schemas/) are not mine; I did not touch them. No file I did not create was changed.

## 4. Errors and fixes

- System python lacked requests/h5py → made a uv venv in $TMPDIR.
- s3.py crashed on an empty nanmax → removed the line, reran fine.
- PCA first centred across cells (wrong) → fixed so times are the observations.
- Model port: missed that code's `common_range`=0.2 makes the cue input ramp down after 40 ms → added `ramp` option; index error at grid edge → clipped to 40.
- Springer/nature.com returned 503, Europe PMC supplementary endpoint timed out → used the official PMC Open Access S3 bucket, which holds the Source Data (MOESM4).
- No user corrections; system reminders only about slow commands and progress updates.

## 5. Problem Solving: checks run and what they showed

**Dataset content**
- Files: control "WT during learning" 39 files, 10 mice (paper 30), days 0 to 3 only (MI91 has no day 0 file); PTupper 24 files/6 mice; PTlower 28/7; IT 41/10 (SM241 has an extra cue session before day 0, excluded); expert "fixed delay 0.75" 29/4 mice (SM316 to SM319), "fixed delay 1" 3/1 (ZY93; its 20220303 session has 51 trials at 1.5 s); "fixed delay 1.5" 35 files/8 mice (labelled WT; ZY152,154,155,62,64,65 Vgat-ChR2-EYFP, ZY164,166 C57; not used by any claim). All "stimulus" fields say "paAIP2 manipulations in ALM" even for WT; wavelength 637 for all; ogen description "NA" for WT.
- Missing: days 4 to 6, 20 opto-tagging mice and any opto-tag label/light-pulse times/waveforms, videography, paAIP2 expert mice (4 mice, 20 sessions, light times), session-level paAIP2 light times.
- Light trials: 4229 StimTrials, interleaved (~25%), in ZY62/64/65/93/152/154/155; suppress activity right after the cue in ZY93 (labelled C57Bl/6J), ZY152, ZY64; undocumented. Cue onset NaN in a few ZY trials (e.g. ZY93 4/6/5); 18 GoodTrials=0 in ZY62_20210508; 89 cue trials with NaN FirstLick and no NoLick flag across the dataset. cell_type label agrees with the width rule everywhere; trial ids and start_time spacing consistent; spikes sorted; MUA rises ~50 ms after cue in cue trials, not in no-cue trials.
- Loading all files (8 processes) 30 s, features 2 s, 1.1 GB main process.
- Counts with ≥0.1 spikes/s, pyramidal: control 334/415/428/451 (days 0 to 3); PTupper 249/292/292=833 (paper 247/290/289=826); PTlower 392/267/337=996 (paper 388/266/332=986); IT 303/329/302=934 (paper 741; without SM252 exactly 235/270/236=741); expert 1665 (paper 1623; without ZY93 1624; all units 1820 vs 1819).
- Per-mouse median lick times (M13) match rows of Source Data SupFig. 13a (many to ~1 ms; some differ through the engaged-window rule), confirming mice and days; the sheet includes SM252 and MI91's day 0 (0.1457).

**Exploratory results (to be recomputed in the notebook under claim seeds)**
- Task-modulated proportion: control day 0 ~0.72, days 1-2 ~0.79, day 3 ~0.72, expert ~0.71.
- Cue response tuning (seeds of fig3i-slope-days12): days 1-2 slopes −8.8, −9.35, −8.3 (paper −11.4±1.7, range −13.1 to −9.7), day 3 ~−8.4, expert ~−5.1; intercepts ~13, ~15, ~7.9; no-lick response below all bins on days 1-2 and day 3; day 0 has only 2 bins.
- Regression: lick-encoding proportions control day 0 0.039/0.045, days 1-2 0.147/0.152, day 3 0.12, expert 0.046; trial-encoding 0.18, 0.25, 0.21, 0.105; MAD lick 4.8, 1.73, 1.09, 1.21; MAD trial 2.0, 1.21, 1.31, 0.84; bias 2.9, 2.54, 2.47, 0.99. Shuffles give ~0.0 to 0.5% false positives for the paired test, ~0 for two-sample (O2 b gives ~1 to 2% encoders in data). The paper's "chance 0.05" is nominal alpha; its Supp. Fig. 9h/9l day 0 bars near 0 and 9p/9q (0.14, 0.20 for control) match mine, so procedure agrees; do not block, but record it. Day-3 MADs: PTlower 2.10, PTupper 1.74, IT 0.94, control 1.09. 3 cells dropped for <60 trials.
- Modes (days 1 to 3, cells needing ≥10 trials in each of 4 bins and no-lick): cells (a) all / (b) task-modulated: control 775/608, PTupper 399/248 (paper 384), PTlower 338/237 (253), IT 792/572 (510). Reading (b) nearer overall (total abs diff 214 vs 382), so (b) better supported per O6; also print with SM252 left out. Per-session scaling (S, the M10 criterion wording): control angle slope p 0.07 to 0.095, amplitude p ~0.3; pooled scaling (P, Fig. 4a legend "pooled"): angle p 0.000, amplitude p 0.008 to 0.045. PTupper angle S p 0.11 to 0.32, P 0.007 to 0.09; PTlower S 0.015 to 0.055, P 0.000 to 0.002; IT S 0.035 to 0.12, P 0.000 to 0.014. Plan: S is main because the criterion fixes it, P shown as variant, dependence stated, question to authors; also a min-cells-per-session sensitivity for fig4d.
- Activity explained (a)(i): control 30+38=68% (outside 55.1±7.6; "over half" holds → likely partially_reproduced); all 12 readings above 62.7. Invariant mode: PTupper ~15% vs control ~38%, PTlower ~38%, IT 27 to 33%; predictive 30/33 to 42/28/26 to 36. Paper's panels show raw rates (i) (pre-cue value ~0.2). Uncued vs cued at −0.5 s: cued larger for both modes.
- PCA bin 0.3 to 0.45 s (all cells): PC1 control 26.7, PTupper 25.2, PTlower 26.1, IT 21.8; PCs for 90% 15.4/15.6/15.0/15.7. Paper prints ~9.7 vs 10.6 PCs for "90%", yet its own cumulative curve reaches only ~0.65 to 0.7 at 10 PCs (paper_inconsistency; ~70% threshold would fit; show PCs for 70% as variant).
- Source Data behaviour: Fig. 1c, 2c, 1f, 2g, 2h p-values nearly equal Supplementary Table 3 (e.g. ALM days 2,3 p 0.0002; control day 3 0.04; PTupper/PTlower/PT day 3 0.0002; IT L2/3, L5, CT none <0.0125; 1f days 2,3 0.0036, 0.0084, day 0 0.85; 2g PTupper day 6 0.0002, day 0 0.29, IT none <0.05/7; 2h PTupper day 6 both 0.0002, IT/CT no day passes). M1 light on vs control off/on: no day passes; vs ALM on: longer on days 2,3 (0.0002). ALM light-off sheet has 7 rows (Table says 6); ALM day 0 p 0.89 vs table 0.4956; ALM CV day 0 p 0.030 vs table 0.109 (still >0.0125). CV: no group/day passes 0.0125. After-reward (SupFig 1k) days 2,3 p 0.0002. Fig. 2j sheet: PT vs control days 2 to 6 all 0.0002, IT vs control no day passes (day 6 p 0.155); Table 3's values (e.g. day 2 0.8357, day 4 0.8125, IT day 6 0.004) do not follow from the sheet (paper_inconsistency). Weber slopes: learning 0.4916 (CI 0.434 to 0.555, ok), paAIP2 0.542 (0.455 to 0.645, ok), expert 1.91 (1.56 to 2.23; paper 1.00±0.35, fails). Fig. 1e: 20 paAIP2 sessions, mean change −0.043 s, bootstrap of mean p 0.033, of median p 0.18, signed-rank 0.12 (paper 0.117); no mouse ids so reading (b) impossible; 915 "WT" rows with random light onsets. Fig. 1d sheet: smoothed lick-time histograms per mouse (50 ms bins) from which medians/means must be derived, 3 light-on, 5 light-off. Fig. 1b has no sheet; pooling all day-6 mice without manipulation (2g controls+2h light-off+2j control) = 41 mice mean 1.343±0.108; light-off 2h + unconjugated SN = 34 mice mean 1.308±0.104 (both within 1.36±0.11). Sheets present: 1c,1d,1e,1f,2c,2g,2h,2j,SupFig 1g,1h,1i,1j,1k,1l,13a; none for 2e, Supp. 3, 4, 6.
- Model (code's ramped input): lick times 0.449,0.557,0.682,0.837,1.026, none; angles 0.228→0.444, amplitudes 1.762→0.645, weakest returns to baseline (reproduced). Constant input (Methods): all six lick, incl. weakest at 0.915 (code_mismatch finding). Fig. S13h sweep with ramp: max lick time 0.904, 0.973, 1.154 s for angles 0, 0.075π, 0.15π (reproduced); constant input 0.954, 1.034, 2.234.

## 6. All user messages

- The single task message described in section 1 (author a reproduction attempt; full instructions quoted there). System reminders embedded: attribution lines for commits (not applicable, no commits), git status, reminders about slow commands, progress updates and task tools.
- The latest message is this summary request (text only, no tools).

## 7. Pending Tasks

1. Finish the notebook builder (part 2) and generate `entries/majumder-2026/reproduce_majumder_2026.ipynb` (no outputs, kernelspec python3, tags in cell metadata).
2. Remaining claim sections to write: fig3l-lick-time-encoding, fig3m-trial-encoding-stable, fig3n-bias-decays, fig3o-lick-time-coefficient-shrinks, fig3o-shuffle-control, fig3p-trial-coefficient-expert, figs9e-cv-stable, figs9-baseline-prelick, figs10d-population-correlation, fig4a, fig4b, figs12-two-modes-variance, figs13de-uncued-licks, fig4d-angle-amplitude, figs13a-behaviour-in-recordings, figs9r-proportions-unchanged, fig6c, fig6d, fig6e, fig6f, fig6h, figs13g, fig6i, figs14-fast-spiking-similar, fig4eh, figs13h, and the Source Data claims fig1b, fig1c-alm, fig1c-light-alone, fig1c-m1, figs1k, figs1gi, figs1j, fig1d, fig1e, fig1f, fig2c-pt, fig2c-it-ct, fig2g, fig2h-ptupper, fig2h-it-ct, fig2j-pt, fig2j-it. Then summary cell.
3. Blocked claims (13): figs1f-withholding-movement, figs3-expert-spiking-unperturbed, fig2e-sltp-blocked (not in the Source Data file), figs6-manipulated-counts, figs3-4-excitability-spines, fig3j-max-lick-time-grows (needs days 5-6), figs10i-motion-energy, fig5-tagged-counts, fig5g, fig5h, fig5i, fig5jk, figs12a: all data_missing.
4. Outcome rules decided: claims whose criterion names days 5-6 are at most partially_reproduced when the available half passes; absence claims are judged on available stages with a deviation; IT main = all 10 mice (variant without SM252), expert main = 5 mice with light trials excluded (variant without ZY93); temporal scaling "raw" vs "rate" is an extra reading.
5. Findings to record: recordings missing (data_missing, major); light trials undocumented (metadata_insufficient/major, ZY93 strain); counts match only without SM252/ZY93 (selection_undocumented or paper_inconsistency); wrong/uninformative stimulus and ogen fields for WT, 470 nm paAIP2 light not recorded (637 given); made-up trial clock undocumented; NaN lick/cue trials (minor); paper: Table 3 Fig. 2j vs sheet, expert Weber slope, PCs-for-90% vs cumulative curve, model input ramp code_mismatch, ALM n 6 vs 7, methods_unavailable questions (O6 cell rule, per-session vs pooled scaling, O7 window, warped-rate scaling, KW unit, light trials, chance level). Also inconsistencies listed at the claims file head.
6. Write `entries/majumder-2026/{entry.yaml, requirements.in, README.md}` and `attempts/majumder-2026-01.yaml` (check schemas/ and fouke-2025-01.yaml for format; inputs: PMC Source Data v1 with MD5, GitHub inagaki-lab/Majumder_et_al at b9a84be5 / Zenodo 10.5281/zenodo.20314082). No reader questions so far; possibly mention that the claims' `where` for fig2e and fig1b names a file that lacks them, and that the workbook is at PMC.
7. `python tools/entry.py lock entries/majumder-2026`, `... all ...`, check conclusions against `executed/majumder-2026/`, then `... handover ...`. (tools need pyyaml, jsonschema, nbformat in the system python; check they are available.)
8. Final report as specified.

## 8. Current Work

I had just written `$TMPDIR/nb/part1.py` (cells up to fig3f-expert-temporal-scaling); the command printed "ok" at 05:23:53 UTC. Nothing in it has been executed. No notebook, entry.yaml, requirements, README or attempt record exists yet; only `entries/majumder-2026/alm.py` is in the repository.

## 9. Optional Next Step

Write part 2 of the builder with the remaining claim sections, test the code cells against `S.pkl`/venv in pieces, then fill in the Result text from the printed numbers and generate the notebook. This follows directly from my last statement: "Now writing the full notebook.", under the user's instruction "Do steps 1 to 5 of the Author section of the protocol, then run `python tools/entry.py handover entries/<name>` (step 6)."

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/23faec79-e2be-477d-aa50-021e554b1628.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.

**Agent**

The whole notebook runs in about 4 minutes with one cell failing, a key name in the behaviour check. I'll look at that and at the remaining numbers.

**Agent calls Bash**

```bash
cd $TMPDIR; grep -n "paper_rows" -B3 -A12 nb/part1.py | head -60; grep -n "D4_ :=" nb/part1.py; v/bin/python - <<'E'
import sys; sys.path.insert(0,'entries/majumder-2026')
import alm
d=alm.source_data()['SupFig. 13a']; print(d.columns.tolist()); print(d.iloc[:,:2].drop_duplicates().to_string())
E
```

**Agent calls Bash**

```bash
cd $TMPDIR; v/bin/python dump.py out/reproduce_majumder_2026.ipynb fig3i fig3h fig3f figs10c fig3l fig3m fig3n fig3o
```

**Agent calls Bash**

```bash
cd $TMPDIR; v/bin/python dump.py out/reproduce_majumder_2026.ipynb fig3p figs9e figs9-base figs10d fig4a fig4b figs12 figs13de fig4d
```

```
106-# gives the median lick time per mouse and day without mouse names; each deposited mouse is matched to its nearest row.
107-SD = alm.source_data()
108-D4 = ["Day0", "Day1", "Day2", "Day3"]
109:paper_rows = alm.by_group(SD["SupFig. 13a"], D4)
110-B = pd.DataFrame([dict(group=s["group"], animal=s["animal"], day=s["day"], lick=alm.engaged_lick_times(s)[0], n=alm.engaged_lick_times(s)[2],
111-                       window=alm.engaged_lick_times(s)[3]) for s in S if s["group"] != "expert"])
112-rows = []
113-for (g, a), d in B.groupby(["group", "animal"]):
114-    v = d.set_index("day").lick.reindex(range(4)).to_numpy()
115:    dist = np.nanmedian(np.abs(paper_rows[g] - v), axis=1)
116:    rows.append([g, a, int(np.argmin(dist)), *np.abs(paper_rows[g][np.argmin(dist)] - v)])
117-match = pd.DataFrame(rows, columns=["group", "mouse", "row", "day0", "day1", "day2", "day3"])
118-print("\\nAbsolute difference (s) between the median lick time here (M13) and the nearest row of the paper's sheet:")
119-print(match.round(3).to_string(index=False))
120-print("Rows matched once each, per group:", {g: bool(d.row.is_unique) for g, d in match.groupby("group")}, "; median difference over sessions (s):", np.nanmedian(match[D4_ := ["day0", "day1", "day2", "day3"]]).round(4))
121-''', 'sanity')
122-md("""@@SANITY@@""")
123-
124-code('''
125-# Finding: which of the paper's recordings are in the files.
[... 40 more lines not kept]
```

```
##### claim:fig3i-slope-days12
 cells  bins  boot_mean  boot_sem  point            ci  within  all_trials  bins_in_half_of_cells
   282     4      -8.62      2.59  -8.78 [-13.7, -3.6]   False       -6.87                  -7.48
   277     4      -9.23      2.83  -9.35 [-14.6, -3.7]   False       -6.48                  -8.13
   280     4      -8.26      2.76  -8.28 [-13.5, -2.6]   False       -6.14                  -7.76
   278     4      -8.60      2.94  -8.53 [-14.7, -3.2]   False       -6.87                  -7.35
   279     4      -8.53      2.69  -8.59 [-13.8, -3.5]   False       -6.67                  -7.74
Expected -11.4 +- 1.7 spikes/s per s, that is -13.1 to -9.7. Boot mean is the measured value.
Mean lick time per bin: [0.217, 0.363, 0.513, 0.671, 0.819, 0.968, 1.114, 1.258] ; slope against it, last seed: -8.58
By day, last seed: {1: np.float64(-7.0), 2: np.float64(-9.8)}

##### claim:fig3i-slope-flattens
Slope of the cue response on lick time (spikes/s per s), against days 1-2:
 days 1-2   day 3  expert  p day 3  p expert  expert flatter  expert passes 0.05/3  expert, no ZY93  p, no ZY93  expert, bins of days 1-2  p, bins of days 1-2   CI days 1-2    CI expert
   -8.956  -9.250  -4.959    0.926     0.326            True                 False           -5.005       0.304                    -6.213                0.630 [-14.9, -3.5] [-9.3, -0.0]
   -9.331  -8.280  -5.507    0.740     0.290            True                 False           -5.612       0.290                    -6.240                0.576 [-14.4, -4.2] [-9.9, -0.3]
  -10.231  -9.030  -5.014    0.736     0.166            True                 False           -5.119       0.170                    -5.859                0.372 [-16.7, -4.4]  [-9.4, 0.4]
   -9.594  -8.264  -4.899    0.654     0.184            True                 False           -5.079       0.220                    -6.420                0.546 [-14.5, -4.1]  [-9.2, 0.0]
   -9.689 -10.347  -4.934    0.896     0.178            True        
[... 277 more lines not kept]
```

```
##### claim:fig3p-trial-coefficient-expert
(a) MAD of the trial-number coefficient (spikes/s from first to last trial):
 day 0  days 1-2  day 3  expert  p days 1-2  p day 3  p expert
 2.259     1.419  1.442   0.955       0.084    0.092     0.002
 2.229     1.419  1.498   0.918       0.042    0.052     0.002
 2.156     1.328  1.428   0.931       0.060    0.090     0.002
 2.216     1.435  1.496   0.931       0.096    0.096     0.004
 2.258     1.362  1.467   0.937       0.030    0.090     0.002
cells {'day 0': 242, 'days 1-2': 659, 'day 3': 329, 'expert': 1182} ; 95% intervals {'day 0': [1.54, 3.34], 'days 1-2': [1.03, 1.93], 'day 3': [1.05, 2.0], 'expert': [0.77, 1.27]} ; Kruskal-Wallis {'cells': 0.0033, 'sessions': 0.031, 'animals': 0.043} (claim's seed)
(b) mean absolute value:
 day 0  days 1-2  day 3  expert  p days 1-2  p day 3  p expert
 4.154     4.078  3.750   1.982       0.876    0.626     0.002
 4.379     4.094  3.757   1.983       0.726    0.426     0.002
 4.262     4.042  3.803   1.976       0.730    0.572     0.004
 4.203     4.094  3.742   1.962       0.886    0.566     0.002
 4.149     4.068  3.822   1.989       0.882    0.668     0.002
cells {'day 0': 242, 'days 1-2': 659, 'day 3': 329, 'expert': 1182} ; 95% intervals {'day 0': [3.16, 5.24], 'days 1-2': [3.08, 5.13], 'day 3': [2.63, 5.14], 'expert': [1.48, 2.67]} ; Kruskal-Wallis {'cells': 5e-22, 'sessions': 1.5e-05, 'animals': 0.11} (claim's seed)
(a) expert below day 0 at 0.05/4: [True, True, True, True, True]
(b) expert below day 0 at 0.05/4: [True, True, True, True, True]

[... 229 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; v/bin/python dump.py out/reproduce_majumder_2026.ipynb fig6 figs13g figs9r figs14 figs13a | cut -c1-420
```

```
<persisted-output>
Output too large (43KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/23faec79-e2be-477d-aa50-021e554b1628/tool-results/b114r1yi7.txt

Preview (first 2KB):
##### claim:fig6e-predictive-mode-preserved
Activity explained by the predictive mode (%), days 1 to 3, two-sided p against control; level 0.0167
Main reading, cells (b), window (a), rates (i); one row per seed:
 seed cells window rates  control  PTupper  p PTupper  PTlower  p PTlower     IT  p IT  IT without SM252  p IT without SM252
    0   (b)    (a)   (i)   31.712   42.668      0.552   32.157      0.944 32.410 0.996            34.462               0.856
    1   (b)    (a)   (i)   30.993   41.677      0.580   31.758      0.932 34.048 0.828            36.137               0.746
    2   (b)    (a)   (i)   30.709   42.241      0.528   32.793      0.864 36.202 0.732            40.311               0.538
    3   (b)    (a)   (i)   32.094   42.717      0.578   29.715      0.890 35.637 0.828            39.477               0.654
    4   (b)    (a)   (i)   31.470   43.401      0.534   31.418      0.992 35.223 0.800            38.701               0.648
Other readings, claim's seed:
cells window rates  control  PTupper  p PTupper  PTlower  p PTlower     IT  p IT  IT without SM252  p IT without SM252
  (a)    (a)   (i)   30.314   34.772      0.816   29.105      0.942 25.546 0.706               NaN                 NaN
  (a)    (a)  (ii)   33.086   46.982      0.458   33.795      0.928 31.296 0.848               NaN                 NaN
  (a)    (b)   (i)   34.696   43.587      0.746   33.661      0.956 28.772 0.702               NaN                 NaN
  (a)    (b)  (ii)   39.861   60.522      0.412   41.490      0.902 39.002 0.938               NaN                 NaN
  (a)    (c)   (i)   20.872   23.611      0.958   24.193      0.836 21.753 0.986               NaN                 NaN
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; v/bin/python dump.py out/reproduce_majumder_2026.ipynb fig1b fig1c figs1 fig1d fig1e fig1f fig2 fig4eh figs13h | cut -c1-330
```

```
<persisted-output>
Output too large (42KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/23faec79-e2be-477d-aa50-021e554b1628/tool-results/byumwwin8.txt

Preview (first 2KB):
##### claim:figs10c-prelick-invariant
 KW intercept, sessions  n ses  KW intercept, animals  n an  slope day 0  slope days 1-2  slope day 3  slope expert  p slope day 3  p slope expert CI days 1-2    CI day 3   CI expert  holds
                  0.760     69                  0.748    32       -2.893          -2.822       -3.082         5.936          0.864           0.002 [-6.5, 0.7] [-8.0, 1.6]  [3.2, 9.5]   True
                  0.663     69                  0.814    32       -2.557          -1.965       -4.275         5.795          0.480           0.006 [-6.4, 2.1] [-9.0, 1.2]  [2.8, 9.6]   True
                  0.893     69                  0.838    32       -8.413          -3.572       -3.330         5.848          0.926           0.004 [-7.4, 0.5] [-8.1, 1.2]  [2.5, 9.7]   True
                  0.752     69                  0.818    32       -6.821          -1.829       -3.416         6.037          0.554           0.004 [-5.8, 2.3] [-7.9, 0.9] [2.8, 10.2]   True
                  0.752     69                  0.845    32       -5.702          -1.901       -3.707         6.145          0.624           0.006 [-6.5, 2.3] [-8.3, 0.9] [3.0, 10.3]   True
Pre-lick rate minus baseline per lick bin, last seed: {'day 0': [10.9, 10.0], 'days 1-2': [10.6, 10.7, 9.7, 10.0], 'day 3': [14.0, 12.3, 11.5, 12.0, 10.7, 11.0], 'expert': [7.8, 11.4, 12.9, 13.7, 13.6, 12.8]}
Population intercepts, last seed: {'day 0': 12.2, 'days 1-2': 11.1, 'day 3': 14.1, 'expert': 8.4}

##### claim:figs10d-population-correlation
Correlation across cells of the 0.45-0.60 s trial type with each other type: mean over times after the cue and before the lick,
its lowest value, and the mean between those times and times before the cue
                          seed 0 se
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; T=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/23faec79-e2be-477d-aa50-021e554b1628/tool-results; sed -n '20,300p' $T/b114r1yi7.txt | cut -c1-330 | head -c 24000; grep -n "def kw" -A14 nb/part1.py
```

```
(b)    (b)  (ii)   40.827   67.559      0.246   43.990      0.848 43.511 0.890            47.620               0.666
  (b)    (c)   (i)   21.694   33.175      0.646   27.456      0.744 29.088 0.650            29.977               0.650
  (b)    (c)  (ii)   19.340   42.790      0.384   32.859      0.456 31.271 0.458            32.426               0.474
Criterion met per reading (seeds out of 5):
cells  window  rates
(a)    (a)     (i)      5
               (ii)     5
       (b)     (i)      5
               (ii)     5
       (c)     (i)      5
               (ii)     5
(b)    (a)     (i)      5
               (ii)     5
       (b)     (i)      5
               (ii)     5
       (c)     (i)      5
               (ii)     5

##### claim:fig6f-invariant-mode-reduced
Activity explained by the invariant mode (%), days 1 to 3, two-sided p against control; level 0.0167
[... 238 more lines not kept]
```

**Agent calls Bash**

```bash
T=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/23faec79-e2be-477d-aa50-021e554b1628/tool-results; tail -c 19500 $T/b114r1yi7.txt | cut -c1-330
```

```
902    4.620  2.867     0.021        0.436       0.436     cells          False
                   cue response    3.389    1.935    4.615  2.938     0.055        0.479       0.479     cells           True
                             CV   -1.508   -1.383   -1.336 -1.121     0.408        0.776       0.776     cells           True
                             CV   -1.496   -1.390   -1.396 -0.967     0.352        0.892       0.892     cells           True
                             CV   -1.359   -1.392   -1.324 -0.952     0.596        0.725       0.725     cells           True
                             CV   -1.568   -1.546   -1.476 -0.852     0.105        0.680       0.680     cells           True
                             CV   -1.463   -1.387   -1.336 -0.852     0.357        0.911       0.911     cells           True
                     CV, |mean|    2.342    2.448    2.258  2.802     0.049        0.332       0.332     cells          False
                     CV, |mean|    2.255    2.459    2.374  2.571     0.515        0.520       0.520     cells           True
                     CV, |mean|    2.361    2.514    2.392  2.842     0.082        0.182       0.182     cells           True
                     CV, |mean|    2.354    2.466    2.370  2.754     0.207        0.607       0.607     cells           True
                     CV, |mean|    2.345    2.460    2.370  2.673     0.446        0.288       0.288     cells           True
lick-time cells, modulated only    0.158    0.187    0.170  0.149       NaN        0.668       0.668  sessions           True
lick-time cells, modulated only    0.140    0.165    0.161  0.146       NaN        0.796       0.796  sessions           True
lick-time cells, modulated only    0.138    0.156    0.156  0.137       NaN        0.785       0.785  sessions           True
lick-time cells, modulated only    0.133    0.172    0.149  0.143       NaN        0.797       0.797  sessions           True
lick-time cells, modulated onl
[... 113 more lines not kept]
```

**Agent calls Bash**

```bash
T=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/23faec79-e2be-477d-aa50-021e554b1628/tool-results; grep -n "^#####" $T/byumwwin8.txt; awk '/claim:fig1b/{p=1} p' $T/byumwwin8.txt | cut -c1-260 | head -c 27000
```

```
1:##### claim:figs10c-prelick-invariant
11:##### claim:figs10d-population-correlation
33:##### claim:figs12-two-modes-variance
57:##### claim:figs13de-uncued-licks
82:##### claim:figs13g-ptlower-it-angle
146:##### claim:figs13a-behaviour-in-recordings
165:##### claim:figs14-fast-spiking-similar
178:##### claim:fig1b-delay-learning
190:##### claim:fig1c-alm-paaip2-blocks-learning
202:##### claim:fig1c-light-alone-no-effect
214:##### claim:fig1c-m1-no-block
238:##### claim:figs1k-after-reward-light
250:##### claim:figs1gi-variability-unchanged
314:##### claim:figs1j-weber
322:##### claim:fig1d-cue-association
337:##### claim:fig1e-expert-execution
348:##### claim:fig1f-camk2a-cko
360:##### claim:fig2c-pt-required
384:##### claim:fig2c-it-ct-not-required
408:##### claim:fig2g-crispr-ko
[... 371 more lines not kept]
```

**Agent calls Bash**

```bash
cd  wc claims/majumder-2026.yaml; python3 - <<'E'
import re
s=open('claims/majumder-2026.yaml').read()
i=s.find('claims:\n'); print(s[i:i+48000])
E
```

```
<persisted-output>
Output too large (46.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/23faec79-e2be-477d-aa50-021e554b1628/tool-results/bg2scud1z.txt

Preview (first 2KB):
 1583 14752 94696 claims/majumder-2026.yaml
claims:
- id: fig1b-delay-learning
  statement: Mice learn to delay their first lick over delay training; the lick time reaches 1.36 s
    (SEM 0.11) in six days (34 mice).
  source: Results, CaMKII activity in ALM is necessary to learn new lick timing, paragraph 1; Fig. 1b;
    Supplementary Fig. 1
  quote: mice learned to delay lick timing within and across sessions (Fig. 1b and Supplementary Fig.
    1 ; lick time reached 1.36 ± 0.11 s, mean ± SEM, in 6 days of delay training, n = 34 mice)
  data: elsewhere
  where: Source Data file of the paper, Nature Communications, doi:10.1038/s41467-026-74869-1 (source
    data for Figs. 1 and 2 and the behavioural data; the paper gives no archive accession for them)
  expected:
  - quantity: mean lick time on day 6 of delay training
    value: 1.36
    tolerance: 0.11
[... 16 more lines not kept]
```

**Agent**

Everything except that one cell works. Before writing results, I'll re-read each criterion and the open details against these numbers.

**Agent calls Bash**

```bash
cd  date -u; cat > $TMPDIR/cr.py <<'E'
import yaml,sys
d=yaml.safe_load(open('claims/majumder-2026.yaml'))
C=d['claims']; a,b=int(sys.argv[1]),int(sys.argv[2])
for c in C[a:b]:
    print('##',c['id'],'|',c.get('data','dataset'),'|',c['statement']); 
    if c.get('expected'): print('  EXP',c['expected'])
    print('  CRIT',c['criterion'])
E
$TMPDIR/v/bin/python $TMPDIR/cr.py 0 26
```

```
Exit code 1
Mon Dec 28 05:32:50 UTC 2026
## fig1b-delay-learning | elsewhere | Mice learn to delay their first lick over delay training; the lick time reaches 1.36 s (SEM 0.11) in six days (34 mice).
  EXP [{'quantity': 'mean lick time on day 6 of delay training', 'value': 1.36, 'tolerance': 0.11, 'unit': 's'}]
  CRIT Per mouse, the median first lick time of day 6 as in M13; the mean over mice. The tolerance is the paper's SEM. Which mice form the 34 is not said (open). Readings are (a) every mouse without a manipulation that was trained for six days; (b) only those trained without recording.
## figs1f-withholding-movement | dataset | The delay in lick time is mainly explained by withholding of the tongue and jaw movement after the cue, with orofacial kinematics changing little.
  CRIT From DeepLabCut traces, jaw onset is the first time after the cue the normalised trajectory passes 0.15 and tongue onset the first detection of the tongue (Methods, Videography analysis). First against last 100 trials of a session (Supplementary Fig. 1b-f legend). Reproduced when the change in tongue protrusion onset accounts for more than half of the change in lick time in control mice (n = 7). The paper prints no test for the kinematics, and the same legend says the time from jaw movement onset to lick also changed during learning; that time is reported.
## fig1c-alm-paaip2-blocks-learning | elsewhere | Blue light on ALM during delay training blocks learning in mice expressing paAIP2 in ALM; their median lick times are shorter than those of light-off mice on days 2 and 3.
  CRIT Per day, light on against light off by M13, alpha 0.05/4 (Supplementary Table 3). Reproduced when the light-on mean is lower with p < 0.0125 on days 2 and 3 and day 0 does not differ. Partially reproduced when only one of days 2 and 3 passes.
## fig1c-light-alone-no-effect | elsewhere | In mice without paAIP2, blue light on ALM does not alter learning.
  CRIT Absence, judged on the paper's test (M13, alpha 0
[... 28 more lines not kept]
```

**Agent calls Bash**

```bash
cd  $TMPDIR/v/bin/python $TMPDIR/cr.py 26 48
```

```
## fig3i-slope-flattens | dataset | The slope of cue response against lick time moves toward zero with training, differing from days 1-2 by days 5-6 and in experts.
  CRIT Slopes by M6, compared with days 1-2 by M8 at 0.05/3. Reproduced when the slope is closer to zero at that level for both days 5-6 and expert; partially reproduced when for one.
## fig3h-intercept-falls | dataset | The predicted cue response at zero lick time (Y-intercept) falls over training.
  CRIT Intercepts by M6, compared with days 1-2 by M8 at 0.05/3. Reproduced when the intercept is lower at that level for both days 5-6 and expert; partially reproduced when for one.
## fig3j-max-lick-time-grows | dataset | The maximum possible lick time, where the regression line meets the no-lick cue response, grows from days 1-2 to days 5-6.
  CRIT Maximum possible lick time by M6, days 1-2 against 5-6 by M8 at 0.05/2. Reproduced when it is longer on days 5-6 at that level. Experts are left out, as in the paper, for too few no-lick trials.
## figs10c-prelick-invariant | dataset | Spike rate at lick onset does not depend on lick time in training and its intercept does not change across days.
  CRIT Rate at lick onset minus mean rate 0 to 0.5 s before the cue (Methods), fitted against lick time as in M6. Absence, judged on the paper's tests. Reproduced when the intercept does not differ across stages (Kruskal-Wallis p > 0.05) and the slope of days 3-4 and 5-6 does not differ from days 1-2 by M8 at 0.05/3. The unit of the Kruskal-Wallis test on a population intercept is open; (a) intercepts fitted per session, (b) per animal. The expert slope is reported. The paper prints no test of a training-stage slope against zero, so each slope is reported with its M8 95% interval and does not decide.
## fig3f-expert-cue-response | dataset | In expert mice cue responses are weaker than during delay training and hardly depend on lick time.
  CRIT By M6. Reproduced when the expert intercept is lower than on days 1-2 (M8, 0
[... 35 more lines not kept]
```

**Agent calls Bash**

```bash
cd  $TMPDIR/v/bin/python $TMPDIR/cr.py 48 90
```

```
## figs13h-model-angle-limits-lick-time | elsewhere | In the model, turning the cue input away from the lick state lengthens the maximum possible lick time.
  CRIT The model of Fig. 4 with input angles 0, 0.075 pi and 0.15 pi from the lick direction (printed in Supplementary Fig. 13h) and the input amplitude varied; lick time at 99% of the lick state. The longest lick time before the input fails to cross the saddle is read for each angle. Reproduced when it rises with the angle. The repository's script holds angle 0 with four amplitudes and one series in which angle (0.1 to 0.15 pi) and amplitude change together, not an amplitude sweep at each angle, so the sweep is set from the figure; the amplitude step is a standard choice, fine enough to find the threshold.
## fig5-tagged-counts | dataset | Opto-tagging finds 149 putative PTupper neurons among 2,988 cells of 12 mice and 108 putative PTlower neurons among 2,460 cells of 8 mice.
  EXP [{'quantity': 'tagged PTupper neurons', 'value': 149, 'tolerance': 14.9}, {'quantity': 'cells recorded in PTupper mice', 'value': 2988, 'tolerance': 298.8}, {'quantity': 'tagged PTlower neurons', 'value': 108, 'tolerance': 10.8}, {'quantity': 'cells recorded in PTlower mice', 'value': 2460, 'tolerance': 246}]
  CRIT Tagging criteria from the Methods, light-evoked rate in the 5 ms after pulse onset with Poisson probability <= 0.0001 given the 1 s before, median first-spike latency < 10 ms, and waveform correlation > 0.85 between evoked and preceding spikes. They need the light-pulse times and waveforms; if the dataset holds only labels, the labels are counted and that is said. The recorded cells are read as putative pyramidal units, since the 5,191 untagged, 149 and 108 tagged neurons of the Fig. 5 legend sum to 2,988 + 2,460 and the Results call the untagged ones putative pyramidal.
## fig5g-pt-more-modulated | dataset | A larger proportion of both PTupper and PTlower neurons than of untagged neurons is task-modulated.
  CRIT M5 on 5
[... 28 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
s=open('claims/majumder-2026.yaml').read(); i=s.find('\nclaims:\n'); print(len(s[:i])); print(s[:i][:29000])
E
```

```
12895
# Claims for Majumder et al. (2026), "Complementary roles of cell-type-specific plasticity in shaping
# neocortical dynamics for learning action timing", Nature Communications,
# doi:10.1038/s41467-026-74869-1, tested on DANDI:001848.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-28,
# protocol as stated in docs/protocol.md.
#
# Text read. The version of record, open access, as served by Europe PMC (PMC13473605, JATS
# flattened): main text, figure legends, Methods, Data and Code availability; and its Supplementary
# Information (41467_2026_74869_MOESM1_ESM.pdf, 40 pages, extracted into the same text file) with
# Supplementary Figures 1 to 14 and Supplementary Tables 1 to 3. Pages 8, 17, 19 and 22 to 25 of the
# supplement's PDF were rendered to read values printed inside Supplementary Figures 4, 9, 10, 12, 13
# and 14; a value taken that way is said to be printed in the panel. The PDF of the main article was
# not supplied, so p-values printed only inside main-figure panels (Fig. 3n to 3p left, 5g, 5i to
# 5k, 6b to 6d) were not read and are named where they are missing. The Reporting Summary, the Peer
# Review file and the Source Data file were not supplied.
#
# Code read. https://github.com/inagaki-lab/Majumder_et_al at commit b9a84be5 (2026-07-05; the paper
# also cites Zenodo doi:10.5281/zenodo.20314082). It holds two MATLAB files only.
# Two_attarctors_model.m is the two-attractor model of Fig. 4e to 4h. plotNWBdata.m is an example that
[... 132 more lines not kept]
```

**Agent calls Bash**

```bash
cd  wc -c docs/protocol.md attempts/fouke-2025-01.yaml; head -c 26000 docs/protocol.md
```

```
50016 docs/protocol.md
36420 attempts/fouke-2025-01.yaml
86436 total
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
- The **author** tests the claims on the dataset. It reads the paper to
  understand the claims, but the claims file binds it: it cannot change a
[... 400 more lines not kept]
```

**Agent calls Bash**

```bash
cd  tail -c +26001 docs/protocol.md | head -c 28000
```

```
)
  is computed under the claim's seed and under four more: the seed plus 1000,
  2000, 3000 and 4000. Give the range of the measured value over the five in
  the notes. The outcome is the one under the claim's own seed: the criterion
  is applied as it is written. When the five do not all give that outcome,
  set `seed_sensitive: true` on the outcome (step 5).
- **Put loading and reusable measures in a helper module**, so later notebooks
  on the dataset can import it. Say in its docstring where a parameter comes
  from: the claim's criterion (which cites the paper or its code), the
  passage of the paper it was taken from (author, step 1.6), an assumption
  (say what and why), or a standard choice for a detail that cannot change a
  result (say so).
- **Keep it fast.** Reduce the data to what the analysis needs as it loads.
  Aim for under ten minutes, and keep every notebook under sixty in your own
  run. The verifier's re-run and the pull request's checks allow eighty, as a
  download from the archive can be slower there; that margin is not for
  using. If the analysis
  runs many small model fits, limit linear-algebra threads to one.
- **Keep it within memory.** The runner has 16 GB of memory and 4 CPUs, shared
  with the agent itself. Read a large file as a stream (decompress and iterate
[... 383 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -i "s/c\['criterion'\]/c.get('criterion')/" $TMPDIR/cr.py; $TMPDIR/v/bin/python $TMPDIR/cr.py 15 26; ls schemas; python3 -c "import yaml,jsonschema,nbformat;print('ok')"
```

```
## fig2e-sltp-blocked | elsewhere | Glutamate uncaging enlarges spines of both PT and IT neurons persistently, and blue light on paAIP2 blocks this structural LTP in both.
  CRIT Spine volume change 15 to 20 min after uncaging (sustained phase, Supplementary Fig. 4c legend), by a two-sided bootstrap of the mean. Reproduced when, in both cell types and at p < 0.05 after Bonferroni, (1) it is larger in stimulated than in adjacent spines without light (Supplementary Fig. 4c) and (2) it is lower with light on than off (Supplementary Fig. 4f). Partially reproduced when this holds in one cell type. The number of comparisons is not printed; 2, one per cell type, is the reading used.
## fig2g-crispr-ko | elsewhere | CRISPR/Cas9 knockout of CaMKII-alpha in PTupper neurons blocks delay learning, with no effect on cue association; knockout in IT neurons does not affect learning.
  CRIT Knockout against control per day by M13, alpha 0.05/7 (Supplementary Table 3). Reproduced when PTupper knockout is lower at that level on day 6 and does not differ on day 0, and no IT day passes. Partially reproduced when only the PTupper or only the IT part holds.
## fig2h-cofilin-ptupper | elsewhere | Light inactivation of Cofilin in PTupper neurons blocks learning, against both no light and light on unconjugated SuperNova.
  CRIT Per day by M13, alpha 0.05/14 (Supplementary Table 3). Reproduced when Cofilin-SN light on is lower than both comparison groups at that level on day 6 (Fig. 2h marks a day only when both comparisons pass).
## fig2h-cofilin-it-ct | elsewhere | Inactivating Cofilin in IT or CT neurons does not affect learning.
  CRIT Absence, judged on the paper's test (M13, alpha 0.05/14, Supplementary Table 3). Reproduced when no day passes for both comparisons in either cell type, the rule Fig. 2h uses for its star; any single comparison that passes is reported.
## fig2j-pt-cortexwide-cko | elsewhere | Knocking out CaMKII-alpha in PT neurons across the neocortex prevents mice from i
[... 21 more lines not kept]
```

**Agent calls Bash**

```bash
cd  head -c 9000 attempts/fouke-2025-01.yaml; echo; echo -----; grep -n "^[a-z_]*:" attempts/fouke-2025-01.yaml; awk '/^findings:/{p=1} p' attempts/fouke-2025-01.yaml | head -c 5000; awk '/^inputs:/{p=1} /^provenance:/{p=1} p' attempts/fouke-2025-01.yaml | head -c 3000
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
[... 274 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat schemas/attempt*.json | head -c 16000; cat entries/fouke-2025/entry.yaml entries/fouke-2025/README.md
```

```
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
  ],
  "properties": {
    "schema_version": {
      "const": 3
    },
    "id": {
[... 550 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 1,140p $TMPDIR/nb/part1.py
```

```
cells=[]
def md(s,tags=None): cells.append(('markdown',s.strip('\n'),tags or []))
def code(s,*tags): cells.append(('code',s.strip('\n'),list(tags)))

md("""@@HEADER@@""")

code('''
import os
for v in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[v] = "1"
import time
import warnings

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

import alm

[... 121 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 140,460p $TMPDIR/nb/part1.py
```

```
print(pd.DataFrame(rows).groupby(["label", "strain", "ogen_description"]).agg(sessions=("session", "size"), light_trials=("light_trials", "sum"), trials=("trials", "sum")).to_string())
for s in S:
    if s["stim"].any():
        c, _, l = s["mua_raw"]
        print(s["session"], s["strain"], f"multi-unit rate (spikes/s) 0 to 0.2 s after the cue: {c[10:20].mean():.0f} without light, {l[10:20].mean():.0f} with light; before the cue {c[:10].mean():.0f} and {l[:10].mean():.0f}")
''', 'finding-light-trials')
code('''
# Finding: the counts the paper prints are met only when one IT mouse and one expert mouse are left out.
d13 = C.day.between(1, 3).to_numpy()
for group, days, left_out in (("IT", d13, "SM252"), ("expert", np.ones(len(C), bool), "ZY93")):
    m = PYR & (C.group == group).to_numpy() & days
    print(group, "pyramidal cells:", int(m.sum()), "from", len(set(ANIMAL[m])), "mice; without", left_out + ":", int((m & (ANIMAL != left_out)).sum()),
          "; per day:", C[m & (ANIMAL != left_out)].groupby("day").size().tolist())
print("Paper: IT 741 (235, 270, 236 on days 1, 2, 3) from 10 mice; expert 1623 from 5 mice")
''', 'finding-counts')

md("""
## Shared measures

The functions below only arrange calls to the helper module for the claims' sections. Every claim draws
[... 301 more lines not kept]
```

**Agent**

Next I'm settling three open details against the paper: the statistic behind Fig. 1e, the sign of the CV in Supplementary Fig. 9e, and how scaling was done.

**Agent calls Bash**

```bash
cd paper; date -u; F=10.1038-s41467-026-74869-1.txt; grep -n -i -o ".\{200\}0\.117.\{200\}" $F | head; echo ---; grep -n -i -o ".\{160\}coefficient of variation.\{250\}" $F | head -8; echo ---; grep -n -i -o ".\{250\}scaled by.\{250\}" $F | head -5; echo ---; grep -n -i -o ".\{200\}pooled.\{200\}" $F | head -8; echo; grep -n -i -o ".\{200\}1 - 0\.1.\{100\}\|.\{300\}warp.\{300\}" $F | head -5; ls $TMPDIR/*.png $TMPDIR/*/*.png | head -40
```

```
Mon Dec 28 05:34:06 UTC 2026
29:xpert animals. Comparing the lick time within a session (100 trials before and after the onset of blue light). Thick lines, mean ± SEM. Thin lines, individual sessions ( n = 4 mice, 20 sessions). p = 0.117 (bootstrap). f Knocking out CaMKIIα expression in ALM. Thick lines, mean ± SEM. Thin lines, individual mice ( n = 6 mice per condition). * p < 0.05 (two-sided bootstrap followed by Bonferroni correct
31:xpert animals. Comparing the lick time within a session (100 trials before and after the onset of blue light). Thick lines, mean ± SEM. Thin lines, individual sessions ( n = 4 mice, 20 sessions). p = 0.117 (bootstrap). f Knocking out CaMKIIα expression in ALM. Thick lines, mean ± SEM. Thin lines, individual mice ( n = 6 mice per condition). * p < 0.05 (two-sided bootstrap followed by Bonferroni correct
35:xpert animals. Comparing the lick time within a session (100 trials before and after the onset of blue light). Thick lines, mean ± SEM. Thin lines, individual sessions ( n = 4 mice, 20 sessions). p = 0.117 (bootstrap). f Knocking out CaMKIIα expression in ALM. Thick lines, mean ± SEM. Thin lines, individual mice ( n = 6 mice per condition). * p < 0.05 (two-sided bootstrap followed by Bonferroni correct
---
39:hroughout the session is not required to impair learning. Notably, during the light-on conditions, mice continued licking after the cue without a change in the coefficient of variation (CV) of lick time or the total number of trials performed compared to control (Fig. 1c and Supplementary Fig. 1g–j ; timing behavior across species is known to follow Weber’s law 74 , whereby the standard deviation of timing behavior scales with the
295:ning across conditions (Figs. 1 , 2 , 6 , Supplementary Fig. 1 and 13 ), we used the last 100 cue trials in each session to compute the median first lick time, coefficient of variation (standard deviation divided by the mean) of the first lick time, and no response rate. To calculate lick time, ‘n
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; sed -n 455,560p nb/part1.py; cat > e1.py <<'E'
import re
s=open('paper/10.1038-s41467-026-74869-1.txt').read()
for k in ('Fig. 1e','1e ','Mode 1','temporal scaling','Temporal scaling','100 trials before','without a cue'):
    for m in list(re.finditer(re.escape(k),s))[:5]: print('>>',k,'|',s[max(0,m.start()-250):m.end()+450].replace('\n',' ')); print()
E
v/bin/python e1.py | cut -c1-900
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p17.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd  grep -n "def psths" -A60 entries/majumder-2026/alm.py | head -110; grep -n "^def \|^[A-Z_]* = " entries/majumder-2026/alm.py; sed -n 1,75p entries/majumder-2026/alm.py; ls paper
```

```
520:def psths(S, seed_, bins, a, b, box=0.1, warp=None, align="cue", which=None):
521-    """M4 PSTHs, units by lick bins by time, of the sessions in which (indices), concatenated."""
522-    which = range(len(S)) if which is None else which
523-    return np.concatenate(pmap(_psth_all, [(i, seed_, tuple(bins), a, b, box, warp, align) for i in which], S))
524-
525-
526-# ---------------------------------------------------------------- modes, M10 and M11
527-
528-MBINS = (0, 1, 2, 3)                 # 0.15 to 0.75 s
529-MTYPES = MBINS + (NOLICK,)
530-CGRID = grid(-0.5, 0.75)             # from the cue
531-LGRID = grid(-0.6, 0.0)              # from the lick
532-
533-
534-def mode_session(s, rng):
535-    """One session: held-out PSTHs (10 random trials per type) and, from the other trials, the
536-    lick-time coefficient and the mean cue response of each cell. Cells need 10 trials of every type
537-    (O6) and enough others for the regression. The random order of trials is shared by the session's
538-    cells, so that they use the same trials except where a cell was lost early or found late."""
539-    U, T = s["n_units"], s["n_trials"]
[... 190 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; v/bin/python - <<'E'
import sys; sys.path.insert(0,'entries/majumder-2026')
import alm,inspect
d=alm.source_data()['SupFig. 13a']; print(d.Genotype.value_counts().to_dict()); print(alm.by_group(d,['Day0']).keys()); print(inspect.getsource(alm.by_group))
E
cat > fix.py <<'E'
import re
p='nb/part1.py'; s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)>=1,(a[:60],s.count(a)); s=s.replace(a,b)
r('pd.set_option("display.width"','np.set_printoptions(legacy="1.25")\npd.set_option("display.width"')
r('np.nanmedian(match[D4_ := ["day0", "day1", "day2", "day3"]]).round(4)','np.nanmedian(match[["day0", "day1", "day2", "day3"]]).round(4)')
r('if d.v.nunique() > 2 else np.nan','if d.v.nunique() > 1 else np.nan')
s=re.sub(r"cells_without_the_rate_rule=int\(.*\n", "cells_without_the_rate_rule=int(raw_n[k].sum())))\n", s)
r('paper_n = {"control mice in training"','''raw = C.pyr.to_numpy()
raw_n = {"control mice in training": group_mask("control", (0, 1, 2, 3), raw), "expert": raw & (C.group == "expert").to_numpy(),
         "PTupper paAIP2": group_mask("PTupper", cells=raw), "PTlower paAIP2": group_mask("PTlower", cells=raw), "IT paAIP2": group_mask("IT", cells=raw)}
paper_n = {"control mice in training"''')
r('''            row[f"n bins {st}"] = len(bins)
''','''            row[f"n bins {st}"] = len(bins)
            pair = [((np.maximum(mean[i] - sem[i], mean[j] - sem[j]) <= np.minimum(mean[i] + sem[i], mean[j] + sem[j]))[u]).mean() for i in range(len(bins)) for j in range(i)]
            row[f"pairs {name} {st}"] = np.mean(pair)
            three = slice(0, 3)
            row[f"first three {name} {st}"] = ((mean - sem)[three].max(0) <= (mean + sem)[three].min(0))[u].mean()
''')
r('''print("\\\\nSlope of the scaled cue response''','''print("\\\\nVariants: mean over pairs of bins; the three bins from 0.30 to 0.75 s that both stages have:")
print(R[[c for c in R if c.startswith(("pairs", "first three"))]].round(2).to_string(index=False))
print("\\\\nSlope of the scaled cue response''')
open(p,'w').write(s)
p='nb/part2.py'; s=open(p).read()
r('.sort_values(["cells", "CV"], ascending=[False, True], kind="stable")','.sort_values(["cells", "CV"], ascending=[False, False], kind="stable")')
r('print("Task-modulated cells with a negative mean','print("Supplementary Fig. 9e plots positive values only, about 1.7 on day 0 and 2.5 in experts, so the panel cannot hold signed ratios (read from the plot)")\nprint("Task-modulated cells with a negative mean')
open(p,'w').write(s)
p='nb/part3.py'; s=open(p).read()
r('rows, FIG4 = [], None\nfor out in','rows, FIG4 = [], None\nfor k, out in enumerate('); r('mode_runs("fig4a-predictive-mode", ["control"]):\n    for r in "ab"','mode_runs("fig4a-predictive-mode", ["control"])):\n    for r in "ab"')
r('rows = []\nfor out in mode_runs("fig4b-invariant-mode", ["control"]):','rows = []\nfor k, out in enumerate(mode_runs("fig4b-invariant-mode", ["control"])):')
r('rows.append({"cells": f"({r}) {len(an)}", "scaling": scale,','rows.append({"cells": f"({r})", "n": len(an), "scaling": scale, "seed": k,')
s=s.replace('R = pd.DataFrame(rows).sort_values(["cells", "scaling"], kind="stable")','R = pd.DataFrame(rows)')
s=s.replace('R.assign(k=R.cells.str[:3]).sort_values(["k", "scaling"], ascending=[MAIN == "a", False], kind="stable").drop(columns="k")','R.sort_values(["cells", "scaling", "seed"], ascending=[MAIN == "a", True, True], kind="stable")')
s=s.replace('for out in mode_runs("fig4a-predictive-mode"):','for out in mode_runs("fig4a-predictive-mode"):')
r('CV, |mean|": (np.abs(COEF.cv.to_numpy()), tm, "cells")','CV, signed": (COEF.cv.to_numpy(), tm, "cells")'); r('"CV": (COEF.cv.to_numpy(), tm, "cells")','"CV": (np.abs(COEF.cv.to_numpy()), tm, "cells")')
r('(medians for the CV):','(medians for the CV, which is the standard deviation over the absolute mean; "signed" divides by the mean):')
open(p,'w').write(s)
p='nb/part4.py'; s=open(p).read()
r('for k, sd in enumerate(alm.seeds("fig1e-expert-execution")):','pre, post = pa.PreMedianLicktime.to_numpy(float), pa.PostMedianLicktime.to_numpy(float)\nfor k, sd in enumerate(alm.seeds("fig1e-expert-execution")):')
r('median p = {alm.p_two(np.median(bs, 1) - np.median(ref, 1)):.4f}")','median p = {alm.p_two(np.median(bs, 1) - np.median(ref, 1)):.4f}; blocks resampled apart, mean p = {alm.boot_mean_diff(np.random.default_rng(sd + 2), pre, post):.4f}")')
s=s.replace('paper_rows["Control"]','paper_rows["Control"]')
open(p,'w').write(s)
E
v/bin/python fix.py && grep -n 'MAIN == "a"' nb/part3.py | head -4 | cut -c1-160
```

```
{'Control': 10, 'IT': 10, 'PTlower': 7, 'PTupper': 6}
dict_keys(['Control', 'PTupper', 'PTlower', 'IT'])
def by_group(sheet, days, label=None):
    """Mice by days per group of a Source Data sheet."""
    label = label or [c for c in sheet.columns if str(c).startswith("Genotype")][0]
    d = sheet[sheet[label].notna() & sheet[days[0]].notna()]
    return {k: v[days].astype(float).to_numpy() for k, v in d.groupby(label, sort=False)}

79:print(R.sort_values(["cells", "scaling", "seed"], ascending=[MAIN == "a", True, True], kind="stable").round(3).to_string(index=False))
101:print(R.sort_values(["cells", "scaling", "seed"], ascending=[MAIN == "a", True, True], kind="stable").round(3).to_string(index=False))
178:    return R.sort_values(["group", "cells", "scaling", "seed"], ascending=[True, MAIN == "a", True, True], kind="stable")
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; v/bin/python - <<'E'
p='nb/part1.py'; s=open(p).read()
s=s.replace('paper_rows = alm.by_group(SD["SupFig. 13a"], D4)','paper_rows = {k.replace("Control", "control"): v for k, v in alm.by_group(SD["SupFig. 13a"], D4).items()}'); open(p,'w').write(s)
p='nb/part3.py'; s=open(p).read()
s=s.replace('paper_rows["Control"][:, d] if "Control" in paper_rows else paper_rows["control"][:, d]','paper_rows["control"][:, d]'); open(p,'w').write(s)
E
v/bin/python nb/build.py; cd entries/majumder-2026; time timeout 3000 $TMPDIR/v/bin/python -m nbconvert --to notebook --execute --allow-errors --ExecutePreprocessor.timeout=1500 --output-dir $TMPDIR/out reproduce_majumder_2026.ipynb 2>&1 | tail -1; cd $TMPDIR; v/bin/python dump.py out/reproduce_majumder_2026.ipynb; v/bin/python dump.py out/reproduce_majumder_2026.ipynb sanity recording fig3f-expert-temp figs9e fig1e | tail -n +75 | cut -c1-300
```

**Agent calls Bash**

```bash
cd $TMPDIR; v/bin/python dump.py out/reproduce_majumder_2026.ipynb fig4a-pred fig4b figs9r figs13a fig6c fig3l | cut -c1-330; v/bin/python - <<'E'
import nbformat,base64
n=nbformat.read('out/reproduce_majumder_2026.ipynb',4); i=0
for c in n.cells:
    for o in c.get('outputs',[]):
        if 'data' in o and 'image/png' in o['data']: open(f'fig{i}.png','wb').write(base64.b64decode(o['data']['image/png'])); i+=1
print(i)
E
```

**Agent calls Bash**

```bash
cd $TMPDIR; v/bin/python -c "
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, glob
fs=sorted(glob.glob('fig[0-9]*.png')); f,a=plt.subplots(len(fs),1,figsize=(13,3.6*len(fs)))
for x,p in zip(a,fs): x.imshow(plt.imread(p)); x.axis('off')
plt.tight_layout(); plt.savefig('all.png',dpi=70)"
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/all.png"
}
```

```
146
[NbConvertApp] Writing 989785 bytes to /tmp/claude-1001/out/reproduce_majumder_2026.ipynb

real	3m59.636s
user	7m40.667s
sys	1m2.539s
##### claim:figs9r-proportions-unchanged
ERROR SyntaxError: invalid syntax. Perhaps you forgot a comma? (3823365360.py, line 14)
  [36mCell[39m[36m [39m[32mIn[40][39m[32m, line 14[39m
[31m    [39m[31mprint("Day 3, control and the three manipulations; five seeds per measure (medians for the CV, which is the standard deviation over the absolute mean; "signed" divides by the mean):")[39m
          ^
[31mSyntaxError[39m[31m:[39m invalid syntax. Perhaps you forgot a comma?

     IT SM538    9 0.051 0.029 0.000 0.018
PTlower SM179    0 0.001 0.008 0.004 0.013
PTlower SM187    1 0.005 0.000 0.097 0.009
PTlower SM192    2 0.004 0.011 0.014 0.003
PTlower SM228    3 0.004 0.005 0.004 0.045
PTlower SM258    4 0.002 0.017 0.023 0.016
PTlower SM259    5 0.000 0.004 0.007 0.002
[... 136 more lines not kept]
```

```
##### claim:fig3l-lick-time-encoding
-- all cells paired ; cells per stage {'day 0': 333, 'days 1-2': 842, 'day 3': 451, 'expert': 1665} ; 95% intervals, claim's seed {'day 0': [0.014, 0.093], 'days 1-2': [0.085, 0.206], 'day 3': [0.05, 0.166], 'expert': [0.013, 0.078]}
 day 0  days 1-2  day 3  expert  p days 1-2  p day 3  p expert  KW cells  KW sessions  KW animals
 0.045     0.135  0.109   0.047       0.008    0.084     0.974       0.0        0.003       0.051
 0.036     0.147  0.100   0.044       0.006    0.038     0.758       0.0        0.000       0.010
 0.042     0.145  0.122   0.046       0.008    0.046     0.800       0.0        0.000       0.023
 0.036     0.146  0.111   0.046       0.002    0.022     0.632       0.0        0.001       0.023
 0.039     0.148  0.106   0.047       0.002    0.032     0.756       0.0        0.000       0.013
-- all cells two-sample ; cells per stage {'day 0': 333, 'days 1-2': 842, 'day 3': 451, 'expert': 1665} ; 95% intervals, claim's seed {'day 0': [0.0, 0.0], 'days 1-2': [0.005, 0.039], 'day 3': [0.0, 0.024], 'expert': [0.0, 0.006]}
 day 0  days 1-2  day 3  expert  p days 1-2  p day 3  p expert  KW cells  KW sessions  KW animals
   0.0     0.020  0.011   0.002       0.004    0.076     0.454       0.0        0.001       0.004
   0.0     0.018  0.011   0.002       0.006    0.168     0.508       0.0        0.003       0.014
   0.0     0.020  0.011   0.002       0.006    0.162     0.450       0.0        0.003       0.012
   0.0     0.019  0.009   0.002       0.004    0.276     0.504       0.0        0.003       0.008
   0.0     0.018  0.009   0.001       0.004    0.176     0.694       0.0        0.001       0.012
-- task-modulated paired ; cells per stage {'day 0': 245, 'days 1-2': 670, 'day 3': 318, 'expert': 1169} ; 95% intervals, claim's seed {'day 0': [0.023, 0.123], 'days 1-2': [0.099, 0.241], 'day 3': [0.078, 0.209], 'expert': [0.015, 0.104]}
 day 0  days 1-2  day 3  expert  p days 1-2  p day 3  p expert  KW cells  KW sessi
[... 126 more lines not kept]
```

```
Shell cwd was reset to
```

Result: no output.

**Agent**

The figures closely match the paper's panels. Before writing the results text, I'll fix the syntax error, match mice one to one, and check what file fields say for the smaller metadata findings.

**Agent calls Bash**

```bash
cd  sed -n 74,168p entries/majumder-2026/alm.py; cat > $TMPDIR/meta.py <<'E'
import sys; sys.path.insert(0,'entries/majumder-2026')
import alm,h5py
from concurrent.futures import ThreadPoolExecutor
A=alm.assets(); seen={}
import re
pick=[a for a in A if any(k in a['path'] for k in ('SM115','ZY93','SM316','SM252','SM179','SM215','ZY152'))]
first={}
for a in pick: first.setdefault(a['path'].split('/')[0],a)
def f(a):
    h=alm.open_nwb(a); o=[a['path']]
    for k in ('session_description','experiment_description','stimulus_notes','general/stimulus','general/experiment_description','general/notes','general/session_id','general/keywords','general/protocol'):
        if k in h: o.append((k,alm._text(h[k][()]) if h[k].shape==() else list(map(alm._text,h[k][()]))))
    g=h.get('general/optogenetics')
    if g:
        for n in g: o.append((n,{k:alm._text(v[()]) if hasattr(v,'shape') else '' for k,v in g[n].items() if hasattr(v,'shape')}))
    t=h['intervals/trials']; 
    if a is first[list(first)[0]]: o.append({k:alm._text(v.attrs.get('description','')) for k,v in t.items()}); o.append(alm._text(t.attrs.get('description','')))
    return o
with ThreadPoolExecutor(7) as ex:
    for o in ex.map(f,first.values()): print(*o,sep='\n  '); print()
E
$TMPDIR/v/bin/python $TMPDIR/meta.py
```

```
Exit code 1
def open_nwb(asset):
    r = _get(f"{API}/assets/{asset['asset_id']}/download/", stream=True)
    url = r.url
    r.close()
    return h5py.File(remfile.File(url), "r")


def _text(x):
    x = x[()]
    if isinstance(x, np.ndarray):
        x = x.ravel()[0]
    return x.decode() if isinstance(x, bytes) else x


def load_session(asset, tries=4):
    """One file: metadata, trial table, unit table and, for the groups the paper analyses, the spikes
    from -1.05 s before the cue. Spikes of the 1.5 s expert files are not read (no claim uses them)."""
    for attempt in range(tries):
        try:
[... 100 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; sed -i "s/alm._text(h\[k\]\[()\]) if h\[k\].shape==() else list(map(alm._text,h\[k\]\[()\]))/alm._text(h[k])/; s/alm._text(v\[()\]) if hasattr(v,'shape') else ''/alm._text(v)/; s/alm._text(v.attrs.get('description',''))/v.attrs.get('description','')/; s/alm._text(t.attrs.get('description',''))/t.attrs.get('description','')/" meta.py; v/bin/python meta.py
```

```
sub-SM115/sub-SM115_ses-SM115-20220727-ALM_ecephys+ogen.nwb
  ('session_description', 'Animal `SM115` on Session `SM115_20220727_ALM`')
  ('general/stimulus', 'paAIP2 manipulations in ALM')
  ('general/experiment_description', 'WT during learning')
  ('general/session_id', 'SM115_20220727_ALM')
  ('general/keywords', 'Premotor cortex')
  ('general/protocol', 'MPFI IACUC')
  ('photostim', {'description': 'NA', 'excitation_lambda': np.float64(637.0), 'location': 'NA'})
  {'ActualTrialOnsetTime': 'Actual Trial onset time (s)', 'CueOnset': 'Cue onset.', 'DelayDuration': 'Delay duration.', 'FirstLick': 'First lick time.', 'GoodTrials': 'Good trials or not.', 'NoCue': 'No cue trials or not.', 'NoLick': 'No lick trials or not.', 'PhotostimulationType': 'Stim type.', 'Rewarded': 'Rewarded trials or not.', 'StimTrials': 'Stim trials or not.', 'Unrewarded': 'Unrewarded trials or not.', 'id': '', 'start_time': 'Start time of epoch, in seconds.', 'stop_time': 'Stop time of epoch, in seconds.'}
  trial data and properties

sub-SM179/sub-SM179_ses-SM179-20221031-ALM_ecephys+ogen.nwb
  ('session_description', 'Animal `SM179` on Session `SM179_20221031_ALM`')
  ('general/stimulus', 'paAIP2 manipulations in ALM')
  ('general/experiment_description', 'PTlower_paAIP2')
  ('general/session_id', 'SM179_20221031_ALM')
  ('general/keywords', 'Premotor cortex')
  ('general/protocol', 'MPFI IACUC')
  ('photostim', {'description': 'AAV to express paAIP2 in PTlower cells in ALM, clear skull', 'excitation_lambda': np.float64(637.0), 'location': 'ALM'})

[... 46 more lines not kept]
```

**Agent**

Now the results text, header and summary, plus cells for the smaller findings. One source file will feed the notebook, the attempt record and the README so they can't drift apart.

**Agent calls Bash**

```bash
cd $TMPDIR; cat > fix2.py <<'E'
p='nb/part3.py'; s=open(p).read()
s=s.replace('absolute mean; "signed" divides by the mean)','absolute mean; signed divides by the mean)'); open(p,'w').write(s)
p='nb/part1.py'; s=open(p).read()
a=s.index('rows = []\nfor (g, a), d in B.groupby'); b=s.index("''', 'sanity')",a)
s=s[:a]+'''rows = []
for g in GROUPS_ := ("IT", "PTlower", "PTupper", "control"):
    pass
'''[:0]+'''rows, unique = [], {}
for g, G in B.groupby("group"):
    V = G.pivot(index="animal", columns="day", values="lick").reindex(columns=range(4))
    cost = np.nanmean(np.abs(V.to_numpy()[:, None] - paper_rows[g][None]), axis=2)
    i, j = linear_sum_assignment(cost)                     # each mouse to one row of the sheet, smallest total difference
    unique[g] = int((cost.argmin(1) == j).sum())
    rows += [[g, V.index[a], int(b), *np.abs(paper_rows[g][b] - V.to_numpy()[a])] for a, b in zip(i, j)]
match = pd.DataFrame(rows, columns=["group", "mouse", "row", "day0", "day1", "day2", "day3"])
print("\\\\nAbsolute difference (s) between the median lick time here (M13) and the paper's sheet, mice matched one to one to its rows:")
print(match.round(3).to_string(index=False))
v = match[["day0", "day1", "day2", "day3"]].to_numpy()
print("Mice whose matched row is also their nearest:", unique, "; rows per group in the sheet:", {g: len(x) for g, x in paper_rows.items()})
print(f"Median difference over sessions {np.nanmedian(v):.4f} s; within 0.02 s in {(v <= 0.02).sum()} of {np.isfinite(v).sum()} sessions")
'''+s[b:]
s=s.replace('from scipy import stats\n','from scipy import stats\nfrom scipy.optimize import linear_sum_assignment\n',1)
new='''code(\'\'\'
# Finding: light fields that do not describe the experiment.
d = pd.DataFrame([dict(label=s["label"], stimulus=s["stimulus"], light_nm=s["wavelength"], light_description=s["ogen"][:45], light_trials=int(s["stim"].sum())) for s in everything])
print(d.groupby(["label", "stimulus", "light_nm", "light_description"]).agg(files=("label", "size"), light_trials=("light_trials", "sum")).to_string())
print("The paper: 470 nm light, 1 s every 5 s, on delay-training days 1 to 3 of the paAIP2 mice; no virus and no light in the control mice")
\'\'\', 'finding-light-fields')
code(\'\'\'
# Finding: the clock of the files is made up, and neither that nor the training day is stated in them.
asset = next(a for a in alm.assets() if "SM115" in a["path"])
with alm.open_nwb(asset) as f:
    t = f["intervals/trials"]
    print(asset["path"]); print("start_time:", t["start_time"][:4], "; ActualTrialOnsetTime:", t["ActualTrialOnsetTime"][:4].round(2))
    for k in ("start_time", "ActualTrialOnsetTime", "CueOnset", "FirstLick", "GoodTrials", "StimTrials"):
        print(f"  {k}: {t[k].attrs['description']!r}")
    print("session_description:", alm._text(f["session_description"]), "; experiment_description:", alm._text(f["general/experiment_description"]))
print("Files whose trials start exactly 20 s apart:", sum(bool(np.allclose(np.diff(s["start"]), 20)) for s in everything), "of", len(everything))
\'\'\', 'finding-made-up-clock')
code(\'\'\'
# Finding: trials with neither a lick time nor the no-lick flag, and trials without a cue onset, in all files.
n1 = {s["session"]: int((~s["nocue"] & np.isnan(s["fl"]) & ~s["nolick"]).sum()) for s in everything}
n2 = {s["session"]: int(np.isnan(s["cue_on"]).sum()) for s in everything}
for name, d in (("cue trials with no lick time and no NoLick flag", n1), ("trials without a cue onset", n2)):
    print(name + ":", sum(d.values()), "in", sum(v > 0 for v in d.values()), "files; most:", dict(sorted(d.items(), key=lambda x: -x[1])[:4]))
\'\'\', 'finding-trial-flags')

md("""
## Shared measures
'''
assert s.count('md("""\n## Shared measures\n')==1
s=s.replace('md("""\n## Shared measures\n',new); open(p,'w').write(s)
E
v/bin/python fix2.py
cat > nb/text.py <<'E'
DAYS="The dataset holds 10 of the paper's 30 control mice in training, on days 0 to 3 only. Day 3 stands for the paper's days 3-4, and days 5-6 could not be tested."
EXPERT="The expert group is all 5 deposited mice. Light trials of mouse ZY93, which the paper does not mention, are left out."
SDATA="The values per mouse and day are the authors' own, from the paper's Source Data file. The trial selection of M13 could not be repeated."
CELLS="The paper gives no rule for the cells that enter the modes (O6). Reading (b), task-modulated cells with at least 10 trials in every lick bin and in no-lick trials, is assumed because its counts are nearer to the paper's (Fig. 6 legend, 384 PTupper, 253 PTlower, 510 IT)."
LICKSTATE="A cell also needs one lick in a no-cue trial, for the lick state, and 20 trials left for the regression (standard choices). 10 of the paper's 30 control mice are in the dataset."
SCALE="Projections are scaled within each session, as the criterion (M10) and the Methods say. The legends of Figs. 4a and 6g say that neurons were pooled, so one scaling for the pooled cells is shown as a variant."
REG="Cells with fewer than 60 trials are left out of the regression (standard choice, 3 of 7051 cells)."
Q=" The question is put to the paper's authors in the findings."
O={}
def c(id,out,notes,dev=(),**k): O[id]=dict(outcome=out,notes=notes,deviations=list(dev),**k)
def b(id,notes): O[id]=dict(outcome="blocked",blocked_by="data_missing",notes=notes)
r,p,n="reproduced","partially_reproduced","not_reproduced"

c("fig1b-delay-learning",r,"Every mouse without a manipulation that trained for six days (41 mice) has a mean day 6 lick time of 1.343 s (SEM 0.108), against 1.36 (0.11). With the unconjugated SuperNova controls it is 1.344 s (57 mice). The 34 light-off and unconjugated controls of Fig. 2h alone give 1.308 s (SEM 0.104). None of these mice was recorded, so readings (a) and (b) are the same mice.",
  ["Fig. 1b has no sheet in the Source Data file. The mice are pooled from the sheets of Fig. 2g, 2h and 2j, and the paper does not say which mice form its 34.",SDATA],measured=1.343)
c("fig1c-alm-paaip2-blocks-learning",r,"Light-on mice lick earlier than light-off mice on day 2 (by 0.397 s) and day 3 (by 0.729 s), p = 0.0002 on both. Day 0 does not differ (p = 0.91) and day 1 does not (p = 0.32).",
  [SDATA,"The workbook has 7 light-off mice where Supplementary Table 3 says 6."])
c("fig1c-light-alone-no-effect",r,"No day passes 0.0125. The p-values for days 0 to 3 are 0.77, 0.36, 0.32 and 0.036, near the paper's 0.77, 0.36, 0.32 and 0.042. On day 3 the light-on mice lick 0.429 s later.",[SDATA])
c("fig1c-m1-no-block",r,"The three readings agree. M1 light-on mice (n = 4) do not differ from control light off (smallest p 0.29) or control light on (smallest p 0.16) on any day, and lick later than ALM light-on mice on days 2 and 3 (p = 0.0002, by 0.537 s on day 3).",
  [SDATA,"The paper gives no test for M1, so the three comparisons the criterion lists are shown together."])
c("figs1k-after-reward-light",r,"Mice with light only after the reward (n = 4) lick earlier than ALM light-off mice (n = 7) on day 3, by 0.742 s (p = 0.0002), and on day 2 (p = 0.0002). Days 0 and 1 do not differ.",[SDATA])
c("figs1gi-variability-unchanged",r,"No group and day passes 0.0125 for the CV of lick time. The smallest p is 0.029, for ALM on day 0. For the number of trials, PTupper on day 2 passes (p = 0.0012), one of the changes Supplementary Table 3 highlights.",[SDATA])
c("figs1j-weber",p,"The slope of the standard deviation on the mean is 0.492 during learning (expected 0.49) and 0.542 for paAIP2 mice (0.53), both within tolerance. The expert slope is 1.906 on the paper's own values, against 1.00 with a tolerance of 0.35. The bootstrap 5 to 95% interval of the expert slope is 1.55 to 2.21.",
  [SDATA,"The points are the authors' block means and standard deviations from the sheet of Supplementary Fig. 1j."],measured=[0.492,0.542,1.906])
c("fig1d-cue-association",r,"Light-on (n = 3) and light-off (n = 5) mice do not differ in the median first lick time in cue trials (rank sum p = 0.30, exact p = 0.39). The mean gives the same p. The paper prints p = 0.571.",
  ["The Source Data sheet holds a lick-time histogram per mouse in 50 ms bins. Medians and means are computed from it, so they differ from the trial values by up to a bin."])
c("fig1e-expert-execution",n,"Over 20 sessions the median lick time falls by 0.044 s on average after light onset. The bootstrap of the mean change gives p = 0.033 (0.031 to 0.036 over the seeds), below 0.05, where the paper prints 0.117. The effect is small and rests on two sessions (changes of -0.48 and -0.25 s). Without them the mean change is -0.008 s. The bootstrap of the median change (p = 0.19), the two blocks resampled apart (p = 0.52), the comparison with the light-off reference (p = 0.25) and the signed-rank test (p = 0.12) find no change.",
  ["The paper says only 'bootstrap'. A bootstrap of the mean within-session change is assumed, since the legend plots the mean and compares lick times 'within a session', and the behavioural tests of Supplementary Table 3 resample means. The outcome depends on this choice."+Q,
   "The workbook does not name the mice, so reading (b), mice and then sessions, could not be run."],assumed=True)
c("fig1f-camk2a-cko",r,"Knockout mice lick earlier than control on day 2 (by 0.352 s, p = 0.004) and day 3 (by 0.440 s, p = 0.006), and day 0 does not differ (p = 0.85).",[SDATA])
c("fig2c-pt-required",r,"On day 3 light-on mice lick earlier than light-off mice in all PT (by 0.672 s), PTupper (0.668 s) and PTlower (0.949 s) neurons, p = 0.0002 in each.",[SDATA])
c("fig2c-it-ct-not-required",r,"No day from 1 to 3 passes 0.0125 in layer 2/3 IT, layer 5 IT or CT neurons. The smallest p is 0.033 (CT, day 1). On day 3 the p-values are 0.93, 0.84 and 0.063.",[SDATA])
c("fig2g-crispr-ko",r,"PTupper knockout mice lick earlier than control on day 6 (by 0.929 s, p = 0.0002) and do not differ on day 0 (p = 0.27). No IT day passes 0.05/7 (smallest p 0.045, day 4).",[SDATA])
c("fig2h-cofilin-ptupper",r,"On day 6 mice with Cofilin-SN and light in PTupper neurons lick earlier than light-off mice (by 0.882 s) and than mice with unconjugated SuperNova (by 1.015 s), p = 0.0002 in both.",[SDATA])
c("fig2h-cofilin-it-ct",r,"No single comparison passes 0.05/14 in IT or CT neurons. The smallest p is 0.017 (CT against light off, day 1).",[SDATA])
c("fig2j-pt-cortexwide-cko",r,"PT knockout mice (n = 7) lick 1.363 s earlier than control (n = 11) on day 6, p = 0.0002. They differ on every day from 2 to 6.",
  [SDATA,"The exclusion of mice by their cue and no-cue lick distributions cannot be repeated from the workbook. Its mice are taken as those kept."])
c("fig2j-it-cortexwide-cko",r,"No day passes 0.05/21. The smallest p is 0.16, on day 6, when IT knockout mice lick 0.518 s later than control. The p-values of Supplementary Table 3 (0.004 on day 6) do not follow from the values in the sheet.",
  [SDATA,"The exclusion of mice by their cue and no-cue lick distributions cannot be repeated from the workbook. Its mice are taken as those kept."])

c("recording-counts",p,"Expert (1665 cells, 5 mice), PTupper (833, 6 mice) and PTlower (996, 7 mice) are within 10% of the paper's counts. Control mice in training are 10 of 30 with 1628 of 8251 cells, and IT mice give 934 cells where the paper has 741. Leaving out IT mouse SM252 gives exactly 741 cells and the paper's three daily counts.",
  ["The files hold sorted units only, so the quality metrics of M1 other than the rate could not be applied again."],measured=[1628,1665,833,996,934,10,5,6,7,10])
c("figs9a-task-modulated-stable",r,"The proportion of task-modulated cells is 0.72 on day 0, 0.79 on days 1-2, 0.72 on day 3 and 0.69 in experts. No stage differs from day 0 (p = 0.19, 0.95 and 0.56). The Kruskal-Wallis test gives p = 0.005 over sessions and 0.15 over animals.",[DAYS,EXPERT])
c("fig3ce-cue-response-predicts-lick",p,"On days 1-2 and on day 3 the cue response falls with lick time (slopes -9.0 and -10.1 spikes/s per s, 95% intervals -14.4 to -3.8 and -14.4 to -5.7), and the response in no-lick trials (5.74 and 5.76 spikes/s) is below that of every lick bin. Both hold under all five seeds. The third stage, days 5-6, is not in the dataset. The slope is negative in each of the 10 mice.",[DAYS])
c("fig3i-slope-days12",p,"The slope on days 1-2 is -8.6 spikes/s per s (bootstrap mean, SEM 2.6), of the same sign as the paper's -11.4 and outside its SEM of 1.7. Over the five seeds it is -9.2 to -8.3. With all trials in place of 10 it is -6.9. The 95% interval, -13.7 to -3.6, includes the paper's value.",
  [DAYS,"The paper's days 1-2 have more mice (30 against 10)."],measured=-8.62)
c("fig3i-slope-flattens",n,"The expert slope (-5.0 spikes/s per s) is closer to zero than that of days 1-2 (-9.0), but not at the claim's level (p = 0.33, 0.17 to 0.33 over the seeds, against 0.0167). The day 3 slope is -9.3 (p = 0.93).",[DAYS,EXPERT])
c("fig3h-intercept-falls",p,"The intercept falls from 13.5 spikes/s on days 1-2 to 7.6 in experts (p = 0.008, level 0.0167). Under the other four seeds p is 0.002, 0.024, 0.012 and 0.030, so three of five pass. Days 5-6 could not be tested. Day 3 does not differ (14.9, p = 0.73).",[DAYS,EXPERT],seed_sensitive=True)
c("fig3f-expert-cue-response",p,"The expert intercept (7.3 spikes/s) is lower than that of days 1-2 (13.4), p = 0.014, and the expert slope (-4.3) is the closest to zero of days 1-2 (-8.7), day 3 (-8.4) and expert. The fourth stage, days 5-6, is missing. Under the other seeds the p-value of the intercept is 0.014, 0.022, 0.038 and 0.022, so two of five pass. The response still falls with lick time in experts (interval -8.8 to 0.3).",
  [DAYS,EXPERT,"The four stages are read as days 1-2, 3-4, 5-6 and expert, those of Fig. 3g to 3i. Day 0 has only two lick bins."],seed_sensitive=True)
c("figs10c-prelick-invariant",r,"The intercept of the pre-lick rate does not differ across stages (Kruskal-Wallis p = 0.76 over sessions and 0.75 over animals), and the slope on day 3 does not differ from days 1-2 (-3.1 against -2.8, p = 0.86). The expert slope is positive (5.9, interval 3.2 to 9.5) and differs from days 1-2 (p = 0.002).",
  [DAYS+" The claim of absence is judged on the stages the dataset has.",EXPERT])
c("fig3f-expert-temporal-scaling",n,"Neither reading separates experts from days 1-2 as the paper does. The error bands of all lick bins above 0.3 s overlap in 8% of the scaled interval in experts and 17% on days 1-2, and the scaled cue response depends on lick time in both (slopes 8.4 and 9.2, intervals without 0). With counts divided by real time, the overlap is 28% and 70%, and the slope is much smaller in experts (-3.0 against -12.5) with an interval that still leaves out 0 (-4.8 to -0.8). Under one other seed that interval includes 0.",
  ["The Methods scale spike times and do not say whether rates are per scaled or per real second. Both are shown, and neither meets the criterion under the claim's seed."+Q,"More than half of the scaled interval is read as 'most' of it.",DAYS,EXPERT])
c("fig3l-lick-time-encoding",r,"The proportion of cells that encode lick time rises from 0.045 on day 0 to 0.135 on days 1-2 (p = 0.008) and is 0.047 in experts (p = 0.97 against day 0). All five seeds agree. The rise is threefold where the paper says nearly doubled. With task-modulated cells only, the paired test gives the same order with p = 0.028 under the claim's seed and p of 0.006 or less under the others.",
  ["All pyramidal cells are assumed (O3 a), as the n of Fig. 5i shows for the same measure. Task-modulated cells with the paired test give a partial result under the claim's seed."+Q,
   "The paired t-test across folds is the main test and the two-sample test a variant (O2). Both reproduce the claim.",
   "The paper draws chance at 0.05. With shuffled trials this procedure marks 0.24% of cells. The paper's own bars go well below 0.05 (Supplementary Fig. 9h and 9l, day 0), so its line is read as the nominal level and not as the rate of a shuffle.",REG,DAYS,EXPERT],assumed=True)
c("fig3m-trial-encoding-stable",n,"The Kruskal-Wallis test over sessions finds a difference in the proportion of cells that encode trial number (p below 0.001, all seeds at 0.001 or less). The proportion is 0.18 on day 0, 0.25 on days 1-2, 0.21 on day 3 and 0.11 in experts. No stage differs from day 0 by the bootstrap (p = 0.18, 0.72 and 0.18), and over animals the Kruskal-Wallis p is 0.07.",
  ["The unit of the Kruskal-Wallis test is open (O4). Sessions are assumed, the main reading of the criterion. With animals as the unit neither test finds a difference under the claim's seed."+Q,REG,DAYS,EXPERT],assumed=True)
c("fig3n-bias-decays",n,"The mean bias is 3.71 spikes/s on day 0, 3.14 on days 1-2, 3.46 on day 3 and 1.30 in experts. The expert value is lower than day 0 with p = 0.016, just above the claim's level of 0.0125. The other seeds give p of 0.020, 0.018, 0.010 and 0.022, so one of five passes. Days 5-6 could not be tested.",[REG,DAYS,EXPERT],seed_sensitive=True)
c("fig3o-lick-time-coefficient-shrinks",p,"The spread (MAD) of the lick-time coefficient is 4.84 on day 0, 2.03 on days 1-2, 1.36 on day 3 and 1.40 in experts. Every later stage is below day 0 (p = 0.002 each). It falls from days 1-2 to day 3 without significance (p = 0.21), and the further fall to days 5-6 could not be tested.",[REG,DAYS,EXPERT])
c("fig3o-shuffle-control",r,"On days 1 to 3 the MAD of the coefficients is larger in the data than after shuffling the trials, 1.80 against 0.76 for lick time and 1.45 against 0.51 for trial number (p = 0.002 each).",[REG,DAYS])
c("fig3p-trial-coefficient-expert",r,"The trial-number coefficient is smaller in experts than on day 0 under both readings, MAD 0.96 against 2.26 and mean absolute value 1.98 against 4.15 spikes/s (p = 0.002 each).",[REG,DAYS,EXPERT])
c("figs9e-cv-stable",n,"With the CV as the standard deviation over the absolute mean, it differs across stages (Kruskal-Wallis p below 0.001 over cells). Its median rises from 1.99 on day 0 to 2.08, 2.25 and 3.72 in experts, who differ from day 0. With the signed mean, the literal reading, the test finds nothing (p = 0.32), but 57% of the task-modulated cells have a negative mean response and so a negative CV. The upward trend agrees with the legend of Supplementary Fig. 9e, which calls it slight.",
  ["The paper does not say how the CV is taken when the mean change of rate is negative. The absolute mean is assumed, since the panel plots only positive values, of about 1.7 to 2.5. Under the signed ratio the claim would be reproduced."+Q,REG,DAYS,EXPERT],assumed=True)
c("figs9-baseline-prelick",p,"The level part and the trial-number part hold. Neither baseline (4.56, 3.58, 3.85 and 3.65 spikes/s) nor pre-lick activity (2.55, 2.62, 2.55 and 3.07) differs across stages over sessions (p = 0.15 and 0.80), and the cells that encode trial number are above 0.05 in every stage. The lick-time part does not hold. On days 1-2 the proportion encoding lick time is 0.112 for baseline (interval 0.060 to 0.175) and 0.119 for pre-lick activity (0.066 to 0.180), above 0.05.",
  ["The unit of the Kruskal-Wallis test is open (O4). Sessions are used. With cells as the unit both levels differ (p = 0.005 and 0.008), which leaves the outcome as it is.",REG,DAYS,EXPERT])
c("figs10d-population-correlation",r,"The mean correlation across cells between times after the cue is 0.78, 0.80, 0.79 and 0.80 for the four pairs of lick bins. Between those times and times before the cue it is 0.48 to 0.50.",["10 of the 30 control mice are in the dataset (1288 of 3018 cells or fewer per pair)."])

c("fig4a-predictive-mode",p,"In control mice the projection at 0.2 s falls with lick time (1.03, 0.83, 0.41, 0.30, slope below 0 in 97% of iterations), and its spread shrinks from 0.73 at 0.2 s to 0.42 at the lick. The no-lick projection (0.33) is not below the latest bin (0.30). The other four seeds give the full pattern twice, and twice a slope share of 0.93, below the 0.95 required. Scaled once for the pooled cells, all three parts hold under every seed.",
  [CELLS+" Reading (a), all pyramidal cells, gives the full pattern under the claim's seed.",SCALE+Q,LICKSTATE],assumed=True,seed_sensitive=True)
c("fig4b-invariant-mode",p,"The projection at 0.2 s varies less across lick bins along the invariant mode (range 0.38) than along the predictive mode (0.53). The second part is not shown, since the 95% interval at the lick includes the baseline for licks at 0.675 s (-0.12 to 0.99) and that of the fall from the peak includes 0 for licks at 0.525 s. Three other seeds give the same result and one fails both parts. Scaled once for the pooled cells, both parts hold under every seed.",
  [CELLS,SCALE+Q,LICKSTATE],assumed=True,seed_sensitive=True)
c("figs12-two-modes-variance",p,"The two modes explain 69.7% of activity (interval 60.4 to 76.7), over half as the paper says but above its 55.1% with a tolerance of 7.6. The five seeds give 69.7 to 70.2. All 12 readings of cells, window and rates are above the range, from 67.4 to 85.8%.",
  ["The window and the rates of the measure are open (O7). All readings were run and none matches.",CELLS,LICKSTATE,"The untagged cells of Supplementary Fig. 12 cannot be told apart, so only the control cells were run."],measured=69.7)
c("figs13de-uncued-licks",r,"At 0.5 s before the lick, cued licks show more activity than uncued ones along the predictive mode (23.4% against 11.7%, p = 0.022) and the invariant mode (55.2% against 25.3%, p = 0.003). All readings agree under the claim's seed. Under one other seed the predictive mode does not pass with rates as they are (p = 0.105). With baseline subtracted, every seed passes.",
  [CELLS,"Rates are used as they are (O7 i), and with baseline subtracted as a variant.",LICKSTATE],seed_sensitive=True)
c("fig4d-angle-amplitude",n,"The state 0.2 s after the cue turns away from the lick state with later licks (slope 1.24 rad/s) and shrinks (slope -0.67 per s), but neither passes 0.05 (p = 0.133 and 0.175). Under the other seeds the angle gives p of 0.109, 0.071, 0.049 and 0.055, so one passes, and the amplitude never does. Scaled once for the pooled cells, both pass under every seed (angle p = 0.001, amplitude p = 0.005 to 0.046).",
  [CELLS,SCALE+" The outcome depends on this choice."+Q,LICKSTATE],assumed=True,seed_sensitive=True)
c("fig4eh-two-attractor-model",r,"The first five inputs give licks at 0.449, 0.557, 0.682, 0.837 and 1.026 s as the input weakens, while the angle at 0.2 s grows from 0.23 to 0.37 rad. The weakest input gives no lick and returns to baseline. With an input held constant for 200 ms, as the Methods word it, every input leads to a lick.",
  ["The code ramps the cue input down after 40 ms, while the Methods say it is constant for 200 ms. The code is followed, since the criterion takes its parameters.","Ported from MATLAB to Python."])
c("figs13h-model-angle-limits-lick-time",r,"The longest lick time rises with the input angle, 0.904 s at 0, 0.973 s at 0.075 pi and 1.154 s at 0.15 pi. With an input held constant for 200 ms it also rises (0.954, 1.034 and 2.234 s).",
  ["Amplitudes from 20 to 299.5 in steps of 0.5 (standard choice).","The code's ramped cue input is used, as for fig4eh-two-attractor-model."])
c("figs13a-behaviour-in-recordings",r,"On day 3 mice with paAIP2 in PTupper (0.312 s) and PTlower (0.326 s) neurons lick earlier than control (0.786 s), p = 0.0002 and 0.0024 against a level of 0.0042. IT mice (0.688 s) do not differ (p = 0.58). All five seeds agree.",
  ["Control mouse MI91 has no day 0 file.","The end of the engaged window follows M13. In one session its rule left no window and the session's end was used."])
c("figs9r-proportions-unchanged",p,"The three proportions do not differ between conditions on day 3 (task-modulated p = 0.99, lick time p = 0.81, trial number p = 0.22, over sessions). Over cells the cue response does (p = 0.036; 3.37 spikes/s in control, 1.99 PTupper, 4.77 PTlower, 2.78 IT), and the CV gives p = 0.049. Two of the other four seeds have all five measures above 0.05. Over sessions the cue response gives p = 0.49.",
  ["The unit of the Kruskal-Wallis test is open (O4). Cells are assumed for the two measures defined per cell, the main reading of the criterion. With sessions as the unit all five measures pass."+Q,"The CV is taken over the absolute mean, as for figs9e-cv-stable. The signed ratio gives p = 0.41.",REG],assumed=True,seed_sensitive=True)
c("fig6c-ptlower-lick-time-coefficient",r,"On day 3 the lick-time coefficient is spread more widely in PTlower mice than in control (MAD 2.72 against 1.35, p = 0.012, level 0.0167). PTupper (p = 0.092) and IT (p = 0.33) do not differ. Under the other seeds PTlower gives p of 0.010, 0.014, 0.022 and 0.018, so two of five fail. PTlower mice that lick early also have few late licks, which widens the coefficient, as on day 0.",[REG],seed_sensitive=True)
c("fig6d-trial-coefficient-similar",r,"No condition differs from control in the trial-number coefficient on day 3 (PTupper p = 0.098, PTlower 0.182, IT 0.558). The smallest p over the seeds is 0.068.",[REG])
c("fig6e-predictive-mode-preserved",r,"The predictive mode explains 31.7% of activity in control, 42.7% in PTupper (p = 0.55), 32.2% in PTlower (p = 0.94) and 32.4% in IT mice (p = 1.00). No condition differs in any of the 12 readings under any seed.",[CELLS,LICKSTATE])
c("fig6f-invariant-mode-reduced",n,"The invariant mode explains 13.0% of activity in PTupper mice against 39.3% in control, but p = 0.022 misses the claim's level of 0.0167, and all five seeds miss it (0.022 to 0.062). PTlower (39.1%, p = 0.95) and IT (28.1%, p = 0.34) do not differ. The direction is that of the paper in every reading and seed, and 10 of the 12 readings pass under the claim's seed.",
  ["The window and the rates of the measure are open (O7). The mean from cue to lick over the lick bins with rates as they are is assumed, the main reading the claims file gives for fig6e and the nearest to the printed 55.1%. Every reading with baseline subtracted passes."+Q,CELLS,LICKSTATE,"4 of the 6 PTupper mice have cells that enter the modes."],assumed=True)
c("fig6h-ptupper-angle-flat",n,"The contrast with control is not found. In PTupper mice the slope of the angle on lick time is 0.83 rad/s with p = 0.050 (0.050 to 0.277 over the seeds), and in control it is 1.50 with p = 0.100, which also does not pass. One other seed gives the paper's pattern. Scaled once for the pooled cells, both groups pass (p = 0.001 under the claim's seed), so the angle rises with lick time in PTupper mice too.",
  [CELLS,SCALE+" Both give the same outcome.",LICKSTATE,"4 PTupper mice and 9 sessions have cells that enter the modes."],seed_sensitive=True)
c("figs13g-ptlower-it-angle",p,"The angle rises with lick time in PTlower mice (slope 0.68 rad/s, p = 0.019). In IT mice it rises without passing (0.49, p = 0.078, 0.056 to 0.176 over the seeds). Scaled once for the pooled cells, both pass (p = 0.001 and 0.003).",[CELLS,SCALE+" The outcome depends on this choice."+Q,LICKSTATE],assumed=True)
c("fig6i-it-dimensionality",n,"IT mice have the lowest variance on the first component (21.8% against 26.3% in control, 25.5% in PTupper and 25.8% in PTlower) and the highest participation ratio (10.8 against 8.9 to 9.5), as in the paper, but not at the claim's level (p = 0.054 against control). The number of components for 90% of the variance does not differ (15.9 against 15.2, p = 0.63). When cells are resampled and animals are kept, the first component differs from every group (p = 0.004).",
  ["The cells are open. All pyramidal cells with 10 trials in the bin, and task-modulated ones, give the same outcome."])
c("figs14-fast-spiking-similar",p,"Fast-spiking cells show the pattern on days 1-2, with a slope of -19.1 spikes/s per s (interval -42.5 to 9.3) and a no-lick response (12.1) below every lick bin. On day 3 the slope is -12.3, but the no-lick response (16.5) is above the latest bin (13.6). Under three other seeds day 3 holds as well. Days 5-6 could not be tested.",
  [DAYS,"70 cells on days 1-2 and 39 on day 3, against the paper's 157 and 172."])

W=" It is not in the dataset, and the paper names no other public source for it."
b("figs1f-withholding-movement","The claim needs the videography tracking of tongue and jaw."+W)
b("figs3-expert-spiking-unperturbed","The claim needs the 4 expert mice with paAIP2 in ALM (20 sessions) and their light times. No file has an expert paAIP2 mouse."+W)
b("fig2e-sltp-blocked","The claim names the paper's Source Data file, which has no sheet for Fig. 2e or Supplementary Fig. 4 (sheets for Figs. 1c to 1f, 2c, 2g, 2h and 2j and Supplementary Figs. 1 and 13a). No other public source is named.")
b("figs6-manipulated-counts","The claim needs the histology counts of paAIP2-expressing cells."+W)
b("figs3-4-excitability-spines","The claim needs the slice recordings and spine imaging. Neither the dataset nor the Source Data file has them.")
b("fig3j-max-lick-time-grows","The claim compares days 1-2 with days 5-6. The control sessions in the dataset end on day 3.")
b("figs10i-motion-energy","The claim needs the motion energy of tongue, jaw and nose from the videography, and sessions of days 5-6. Neither is in the dataset.")
TAG="The claim needs the opto-tagged PTupper and PTlower neurons. The dataset has no label for them, no light-pulse times and no waveforms, and the 20 opto-tagging mice do not appear in it."
for i in ("fig5-tagged-counts","fig5g-pt-more-modulated","fig5h-pt-patterns","fig5i-ptlower-encode-lick-time","fig5jk-modes-in-pt","figs12a-ptlower-low-dimensional"): b(i,TAG)

F=[]
def f(kind,statement,about=None,severity=None,output=None):
    d=dict(kind=kind)
    if about: d["about"]=about
    d["statement"]=statement
    if severity: d["severity"]=severity
    if output: d.update(notebook="reproduce_majumder_2026.ipynb",output=output)
    F.append(d)
f("data_missing","The paper says its electrophysiology is in this dandiset, but a large part is not. 10 of the 30 control mice in training are there, on days 0 to 3 of the paper's 0 to 6. The 20 opto-tagging mice behind Fig. 5 are missing, as are the tag labels and light-pulse times, the 4 expert mice with paAIP2 (20 sessions) and the videography. 12 claims are blocked by this or by other undeposited data.",None,"major","finding-recordings-missing")
f("metadata_insufficient","28 files labelled WT hold 4229 light trials, about a quarter of the trials of those sessions, in mice ZY62, ZY64, ZY65, ZY93, ZY152, ZY154 and ZY155. The light description and location are 'NA', and the paper does not mention light in these mice. In ZY93 (strain given as C57Bl/6J) the light lowers the multi-unit rate just after the cue, for example from 39 to 6 spikes/s in one session. An analysis that takes all trials as control would be wrong for them.",None,"major","finding-light-trials")
f("selection_undocumented","The IT group holds 934 putative pyramidal cells on days 1 to 3 where the paper has 741. Without mouse SM252 the total and the three daily counts equal the paper's exactly. The expert group holds 1665 where the paper has 1623, and 1624 without mouse ZY93. The paper gives 10 IT and 5 expert mice, so it appears to count these mice and not their cells.","data","minor","finding-counts")
f("metadata_error","The light fields do not describe the experiment. All 199 files give the stimulus as 'paAIP2 manipulations in ALM' and light of 637 nm, control mice included. The paper used 470 nm light for paAIP2. The files of paAIP2 mice mark no light trials and do not say when the light was on.",None,"minor","finding-light-fields")
f("metadata_insufficient","The times in the files are on a made-up clock with one trial every 20 s, and spikes are kept from 7 s before to 7 s after a trial's start. The files do not say so; the authors' example code does. The descriptions of the trial columns do not state that FirstLick is measured from the cue. The training day of a session is not given either and has to be worked out from the dates and the delays.",None,"minor","finding-made-up-clock")
f("metadata_insufficient","Some cue trials have neither a lick time nor the no-lick flag, and some trials have no cue onset. The files do not say why.",None,"minor","finding-trial-flags")
f("paper_inconsistency","The p-values of Supplementary Table 3 for Fig. 2j do not follow from the values in the Source Data sheet. For PT knockout against control the table has 0.8357 on day 2 and 0.8125 on day 4, where the sheet gives 0.0002 on both. For IT knockout against control it has 0.004 on day 6, where the sheet gives 0.16. The sheet agrees with the figure's conclusion.")
f("paper_inconsistency","The Source Data of Supplementary Fig. 1j give a slope of 1.91 for the expert mice, where the legend prints 1.00 (tolerance 0.35 from its interval). The other two slopes agree.")
f("paper_inconsistency","Supplementary Fig. 14 counts about 10 components for 90% of the variance, while its cumulative curve reaches about 65 to 70% at 10 components (read from the plot). This attempt needs 15 to 16 for 90%.")
f("paper_inconsistency","The Source Data sheet of Fig. 1c has 7 ALM light-off mice, where Supplementary Table 3 says 6, and gives a day 0 p-value of 0.91 where the table has 0.4956.")
f("code_mismatch","The Methods say the cue input of the two-attractor model is constant for 200 ms. The published code holds it for 40 ms and then ramps it to 0 at 200 ms. With a constant input the weakest input of Fig. 4 also leads to a lick, so the no-lick case of the figure needs the ramp.")
f("methods_unavailable","Question for the authors. Were the projections of Figs. 4 and 6 scaled within each session and then averaged, as the Methods say, or once for the pooled neurons, as the legends of Figs. 4a and 6g suggest? And which cells and sessions entered (2135 control, 384 PTupper, 253 PTlower, 510 IT)? The results for Figs. 4a, 4b and 4d and Supplementary Fig. 13g depend on the scaling. This attempt scaled per session and used task-modulated cells with 10 trials in every lick bin.")
f("methods_unavailable","Question for the authors. How is activity explained by a mode reduced to one number (55.1%, Figs. 5j, 5k, 6e and 6f)? The window, the trials and whether the baseline is subtracted are not given. None of 12 readings gives 55.1% (they give 67 to 86%), and the reduction of the invariant mode in PTupper mice passes in 10 of 12.")
f("methods_unavailable","Question for the authors. What is the unit of the Kruskal-Wallis tests of Fig. 3 and Supplementary Fig. 9, cells, sessions or animals? The results for trial-number encoding and for the cue response on day 3 of the manipulations depend on it.")
f("methods_unavailable","Question for the authors. How is the CV of the cue response taken when the mean change of rate is near zero or negative, as in 57% of task-modulated cells here? The panels plot positive values only. The CV rises with training when the absolute mean is used and does not differ when the sign is kept.")
f("methods_unavailable","Question for the authors. What does the bootstrap of Fig. 1e resample, and which statistic does it test? On the Source Data the mean within-session change gives p = 0.033 and the median 0.19, where the legend prints 0.117.")
f("methods_unavailable","Question for the authors. In the temporally scaled activity of Fig. 3b to 3f, are rates per scaled or per real second? Scaling spike times alone changes the rate with lick time.")
f("methods_unavailable","Question for the authors. Were the encoding proportions of Fig. 3l and 3m taken over all pyramidal cells or over task-modulated cells, and was the t-test across folds paired? The figures draw chance at 0.05, but with shuffled trials the paired test marks 0.24% of cells.")

NAMES={r:"reproduced",p:"partially reproduced",n:"not reproduced"}
R={}
for i,o in O.items():
    if o["outcome"]=="blocked": continue
    t=f"**Result: {NAMES[o['outcome']]}.** "+o["notes"]
    if o.get("assumed"): t+=" The outcome rests on an assumption."
    if o.get("seed_sensitive"): t+=" It is not the same under all five seeds."
    if o.get("assumed"): t+="\n\nAssumed: "+next(d for d in o["deviations"] if "assumed" in d).replace(Q,"")
    R[i]=t
import yaml
CL=[x for x in yaml.safe_load(open('claims/majumder-2026.yaml'))['claims']]
missing=[x['id'] for x in CL if x['id'] not in O]; extra=[i for i in O if i not in {x['id'] for x in CL}]
assert not missing and not extra,(missing,extra)
data=lambda x: "Source Data, code" if x.get("data")=="elsewhere" else "dataset"
status="\n".join(f"| `{x['id']}` | {data(x)} | {'blocked' if O[x['id']]['outcome']=='blocked' else 'tested'} |" for x in CL)
final="\n".join(f"| `{x['id']}` | {data(x)} | {('blocked, '+O[x['id']]['blocked_by'].replace('_',' ')) if O[x['id']]['outcome']=='blocked' else NAMES[O[x['id']]['outcome']]}{', assumed' if O[x['id']].get('assumed') else ''}{', seed sensitive' if O[x['id']].get('seed_sensitive') else ''} |" for x in CL)
from collections import Counter
CNT={k:Counter(O[x['id']]['outcome'] for x in CL if (x.get('data')=='elsewhere')==(k=='elsewhere')) for k in ('dataset','elsewhere')}
SENT="A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method."
bl="\n".join(f"- `{x['id']}`. {O[x['id']]['notes']}" for x in CL if O[x['id']]['outcome']=='blocked')
X={}
X["HEADER"]=f"""# Reproducing Majumder et al. (2026) from DANDI:001848

**Paper.** Majumder et al. (2026), "Complementary roles of cell-type-specific plasticity in shaping neocortical dynamics
for learning action timing", Nature Communications, [doi:10.1038/s41467-026-74869-1](https://doi.org/10.1038/s41467-026-74869-1).

**Dataset.** [DANDI:001848](https://dandiarchive.org/dandiset/001848/0.260705.1606), version 0.260705.1606. The paper cites the
dandiset without a version. This is the only published one, so it is the one pinned. The files are streamed.

**Claims.** `claims/majumder-2026.yaml`, written from the version of record and its Supplementary Information. The labels M1 to M13
(methods) and O1 to O11 (details the paper leaves open) are those at the head of that file.

**Outside data.** The claims on behaviour without recording use the paper's Source Data file, read from the PubMed Central open access
copy of the article (PMC13473605, version 1) and checked against its MD5. The model is a port of the authors' code
(https://github.com/inagaki-lab/Majumder_et_al at commit b9a84be5).

**Groups.** Control mice in training ("WT during learning"), mice with paAIP2 in PTupper, PTlower or IT neurons, and expert mice (fixed
delay of 0.75 or 1 s). The 35 files with a fixed delay of 1.5 s are not used by any claim. Day 0 is the last session with the delay
fixed at 0.1 s, and the sessions after it are days 1, 2 and 3.

| Claim | Data | Status |
|---|---|---|
{status}

Why claims are blocked:

{bl}
""".replace("**Paper.**","Paper:").replace("**Dataset.**","Dataset:").replace("**Claims.**","Claims:").replace("**Outside data.**","Outside data:").replace("**Groups.**","Groups:")
X["SANITY"]="""What the checks show:

- Counts. The files hold 46 mice. 10 control mice cover days 0 to 3 (MI91 has no day 0), and 6 PTupper, 7 PTlower and 10 IT mice have all four days.
  Session SM241_20230317 is an extra cue-association session and is left out.
- Trial table. First lick times are measured from the cue: no rewarded trial has a lick before its delay. The trial flags agree with the lick
  times except in a few trials, which no lick bin or no-lick trial uses.
- Clock. The multi-unit rate rises about 50 ms after the cue in cue trials and stays flat in no-cue trials, so the spikes and the trial
  table share a clock. The rise exceeds 10% in 157 of 163 sessions. In the other 6 the shared clock is not shown session by session.
- Cell class. The label "Regular spiking" agrees with the paper's width rule (above 0.5 ms) in every unit.
- Duplicates. No session or unit was found twice. Units are treated as separate in every session, as in the paper.
- Mice and days. The median lick times match the rows of the paper's Supplementary Fig. 13a sheet closely for most mice, which supports
  the mice and the training days worked out here.

Light trials (333, all in expert mouse ZY93) are left out of every analysis. The paper does not mention them, so this is an assumption;
results without ZY93 are shown where the expert group decides a claim."""
tot=Counter(o['outcome'] for o in O.values())
X["SUMMARY"]=f"""## Summary

| Claim | Data | Outcome |
|---|---|---|
{final}

Of the {len(CL)} claims, {tot[r]} are reproduced, {tot[p]} partially reproduced, {tot[n]} not reproduced and {tot['blocked']} blocked.
{SENT}

How the analysis differs from the paper's:

- The dataset holds 10 of the 30 control mice in training and no control session after day 3. Claims that need days 5-6 are partially
  reproduced at best, or blocked. Tests that compare stages have fewer mice than the paper's.
- The paper leaves some choices open. Where the choice changes an outcome, every reading is shown and the outcome is marked as resting on
  an assumption. The largest effect is that of scaling the mode projections per session or once for the pooled cells.
- Random draws (10 trials per cell and lick bin, folds, bootstrap) move several results across their threshold. These are marked seed sensitive.
- The behavioural claims use the authors' values per mouse and test the comparison, not the measurement.

What was found about the dataset:

- A large part of the paper's recordings is missing (`finding-recordings-missing`).
- 28 files labelled WT hold light trials that nothing describes (`finding-light-trials`).
- The paper's IT and expert cell counts are met when mice SM252 and ZY93 are left out (`finding-counts`).
- The light fields do not describe the experiment, the clock is made up without saying so, and a few trials have incomplete flags
  (`finding-light-fields`, `finding-made-up-clock`, `finding-trial-flags`).
"""
E
v/bin/python nb/build.py && v/bin/python -c "
import sys;g={};exec(open('nb/text.py').read(),g);print(g['tot'],g['CNT'])
import re
t=open('nb/text.py').read();print([w for w in ('—','rather','genuinely','actually','worth noting','That said','delve') if w in t])"; date -u
```

```
149
Counter({'reproduced': 28, 'partially_reproduced': 14, 'blocked': 13, 'not_reproduced': 10}) {'dataset': Counter({'partially_reproduced': 13, 'blocked': 12, 'reproduced': 11, 'not_reproduced': 9}), 'elsewhere': Counter({'reproduced': 17, 'partially_reproduced': 1, 'not_reproduced': 1, 'blocked': 1})}
[]
Mon Dec 28 05:41:51 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd  cat papers/datasets/majumder-2026.yaml; cat > $TMPDIR/nb/record.py <<'E'
import yaml,os
root=' d=os.path.dirname(os.path.abspath(__file__)); g={}
exec(open(f'{d}/text.py').read(),g); O,CL=g['O'],g['CL']
class D(yaml.SafeDumper): pass
D.increase_indent=lambda s,flow=False,indentless=False: yaml.SafeDumper.increase_indent(s,flow,indentless)
D.ignore_aliases=lambda *a: True
NB="reproduce_majumder_2026.ipynb"
outs=[]
for c in CL:
    o=O[c['id']]; e={'claim':c['id'],'outcome':o['outcome']}
    if o['outcome']=='blocked': e.update(blocked_by=o['blocked_by'],notes=o['notes'])
    else:
        e.update(notebook=NB,output='claim:'+c['id'])
        for k in ('assumed','seed_sensitive','measured'):
            if k in o: e[k]=o[k]
        e['notes']=o['notes']
        if o['deviations']: e['deviations']=o['deviations']
    outs.append(e)
rec=dict(schema_version=3,id='majumder-2026-01',datasets=[dict(archive='dandi',id='001848',version='0.260705.1606',doi='10.48324/dandi.001848/0.260705.1606',relation='primary')],
 paper='doi:10.1038/s41467-026-74869-1',date='2026-12-28',entry='majumder-2026',
 provenance=dict(kind='agent',accountable=dict(name='CatalystNeuro'),agent=dict(harness='Claude Code',model='claude-opus-5-6',protocol='pilot-20'),
   runner=dict(platform='GitHub Actions',url='https://github.com/encorescience/encore-registry/actions/runs/52227982841')),
 inputs=[dict(what="The paper's Source Data file (41467_2026_74869_MOESM4_ESM.xlsx, MD5 23478b817d6d56d54771f0e0ff1b6473), with the behavioural values per mouse and day of Figs. 1 and 2 and Supplementary Figs. 1 and 13a. Used for the claims on behaviour without recording, and to check the mice and training days of the dataset.",
   source='doi:10.1038/s41467-026-74869-1, read from the PubMed Central open access copy, https://pmc-oa-opendata.s3.amazonaws.com/PMC13473605.1/41467_2026_74869_MOESM4_ESM.xlsx'),
  dict(what='The two-attractor model (Two_attarctors_model.m), ported to Python, and the trial and unit selection of the example code (plotNWBdata.m).',
   source='https://github.com/inagaki-lab/Majumder_et_al at commit b9a84be5, also cited as doi:10.5281/zenodo.20314082')],
 outcomes=outs,findings=g['F'])
def dump(x,p): open(p,'w').write(yaml.dump(x,Dumper=D,sort_keys=False,allow_unicode=True,width=98))
dump(rec,f'{root}/attempts/majumder-2026-01.yaml')
E=f'{root}/entries/majumder-2026'
old=yaml.safe_load(open(f'{E}/entry.yaml')) if os.path.exists(f'{E}/entry.yaml') else {}
ent=dict(schema_version=1,name='majumder-2026',type='reproduction',title='Cortical dynamics and plasticity in learning when to lick (Majumder et al. 2026)',
 description="Tests the findings of Majumder et al. (2026) on dandiset 001848, which holds silicon-probe recordings of the anterior lateral motor cortex in mice learning to delay a lick. It covers how cue responses change with lick time and training, the lick-time predictive and invariant population modes, and the effect of blocking CaMKII in PTupper, PTlower or IT neurons. The claims on behaviour alone use the paper's Source Data file. The opto-tagging, videography and slice data are not in the dandiset.",
 license='Apache-2.0',notebooks=[dict(path=NB,title='Reproducing Majumder et al. (2026) from dandiset 001848',runtime_minutes=5)],helpers=['alm.py'],
 related=[dict(id='dandi:001848/0.260705.1606',relation='uses_data'),dict(id='doi:10.1038/s41467-026-74869-1',relation='reproduces')])
if 'python' in old: ent['python']=old['python']
dump(ent,f'{E}/entry.yaml')
open(f'{E}/requirements.in','w').write('\n'.join('h5py matplotlib numpy openpyxl pandas remfile requests scipy'.split())+'\n')
nm={k:v[0].upper()+v[1:] for k,v in g['NAMES'].items()}
rows='\n'.join(f"| {c['statement']} | {'Blocked, '+O[c['id']]['blocked_by'].replace('_',' ') if O[c['id']]['outcome']=='blocked' else nm[O[c['id']]['outcome']]} |" for c in CL)
t=g['tot']
open(f'{E}/README.md','w').write(f"""# Majumder et al. (2026) from dandiset 001848

Tests the findings of [Majumder et al. (2026)](https://doi.org/10.1038/s41467-026-74869-1) on
[DANDI:001848](https://dandiarchive.org/dandiset/001848/0.260705.1606), silicon-probe recordings of the anterior
lateral motor cortex in mice that learn to delay a lick after a cue. The dandiset holds 46 mice: 10 control mice
on training days 0 to 3, 23 mice with CaMKII blocked in PTupper, PTlower or IT neurons, and 13 expert mice, of
which 5 are used here. The claims on behaviour without recording use the paper's Source Data file.

Of {len(CL)} claims, {t['reproduced']} are reproduced, {t['partially_reproduced']} partially reproduced, {t['not_reproduced']} not reproduced and {t['blocked']} blocked.

{g['SENT']}

| Claim | Outcome |
|---|---|
{rows}

Checks made on the data: counts by group and day, the trial flags against the lick times, the spike clock against the
cue (cue and no-cue trials), the cell class label against the spike width, duplicated sessions and units, and the
mice and training days against the paper's Source Data.

The attempt record, with the reasons, the assumptions and the differences from the paper's method, is
[`attempts/majumder-2026-01.yaml`](../../attempts/majumder-2026-01.yaml).

- `reproduce_majumder_2026.ipynb`: the analysis. It takes about five minutes.
- `alm.py`: loading the files, cue responses, regressions, population modes, the bootstrap and the two-attractor
  model. Other notebooks on this dandiset can import it.
""")
E
$TMPDIR/v/bin/python $TMPDIR/nb/record.py && python3 tools/entry.py lock entries/majumder-2026 2>&1 | tail -4; (time python3 tools/entry.py all entries/majumder-2026) 2>&1 | tail -30; date -u; ls executed/majumder-2026
```

```
Exit code 2
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.1038/s41467-026-74869-1
title: Complementary roles of cell-type-specific plasticity in shaping neocortical dynamics for learning
  action timing
datasets:
- archive: dandi
  id: 001848
  relation: primary
wrote majumder-2026/requirements.lock.txt (Python 3.13, with hashes)
error: attempts/majumder-2026-01.yaml: claim 'fig2e-sltp-blocked' has its data in another archive (`elsewhere`); test it there, or block it for the reason it cannot be tested, not `data_missing`
1 error(s)

real	0m4.542s
user	0m4.380s
sys	0m0.161s
Mon Dec 28 05:42:17 UTC 2026
ls: cannot access 'executed/majumder-2026': No such file or directory
```

**Agent calls Bash**

```bash
cd  $TMPDIR/v/bin/python - <<'E'
import os
p=os.environ['TMPDIR']+'/nb/text.py'; s=open(p).read()
s=s.replace('''No other public source is named.")
b("figs6''','''No other public source is named. The reason is missing data, but the claims file lists this claim as data elsewhere, for which data_missing is not allowed.")
O["fig2e-sltp-blocked"]["blocked_by"]="other"
b("figs6'''); open(p,'w').write(s)
E
$TMPDIR/v/bin/python $TMPDIR/nb/build.py && $TMPDIR/v/bin/python $TMPDIR/nb/record.py; (time python3 tools/entry.py all entries/majumder-2026) 2>&1 | tail -30; date -u; ls -R executed/majumder-2026 | head; $TMPDIR/v/bin/python $TMPDIR/dump.py executed/majumder-2026/*.ipynb; $TMPDIR/v/bin/python $TMPDIR/dump.py executed/majumder-2026/*.ipynb finding figs9r | cut -c1-260; $TMPDIR/v/bin/python $TMPDIR/dump.py executed/majumder-2026/*.ipynb sanity | tail -48
```

```
149
Installed kernelspec registry-majumder-2026 in executed/majumder-2026/.venv/share/jupyter/kernels/registry-majumder-2026
0 error(s)
pass  reproduce_majumder_2026.ipynb  (262 s)

real	4m29.686s
user	8m31.662s
sys	1m5.348s
Mon Dec 28 05:46:53 UTC 2026
executed/majumder-2026:
reproduce_majumder_2026.ipynb
result.json
##### finding-recordings-missing
label
IT_paAIP2              10
PTlower_paAIP2          7
PTupper_paAIP2          6
WT during learning     10
WT fixed delay 0.75     4
WT fixed delay 1        1
[... 139 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; v/bin/python - <<'E'
import re
s=open('paper/10.1038-s41467-026-74869-1.txt').read()
for k in ('Vgat','hotoinhib','637','ChR2','optogenetic','masking flash'):
    L=list(re.finditer(k,s)); print('##',k,len(L))
    seen=set()
    for m in L:
        t=s[max(0,m.start()-130):m.end()+170].replace('\n',' ')
        if t[100:160] not in seen: seen.add(t[100:160]); print('  -',t)
        if len(seen)>5: break
E
cat > fix3.py <<'E'
p='nb/text.py'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)>=1,a; s=s.replace(a,b)
r("(p below 0.001, all seeds at 0.001 or less)","(p below 0.001, and about 0.001 or less under the other seeds)")
r("and twice a slope share of 0.93, below the 0.95 required","and twice a slope share of 0.93 or less, below the 0.95 required")
r("The response still falls with lick time in experts (interval -8.8 to 0.3).","The 95% interval of the expert slope is -8.8 to 0.3.")
r("PTlower mice that lick early also have few late licks, which widens the coefficient, as on day 0.","Within the PTlower group the spread is largest in mice that lick early (5.63 at a median of 0.20 s) and smallest in the slowest mouse (0.84 at 0.70 s), so the narrow range of lick times may contribute.")
r("and 3.72 in experts, who differ from day 0. With","and 3.72 in experts, and a stage differs from day 0 (smallest p = 0.002). With")
r("but 57% of the task-modulated","but 57.5% of the task-modulated"); r("as in 57% of task-modulated","as in 57.5% of task-modulated")
r("Some cue trials have neither a lick time nor the no-lick flag, and some trials have no cue onset. The files do not say why.","89 cue trials in 14 files have neither a lick time nor the no-lick flag, and 308 trials in 19 files have no cue onset. The files do not say why.")
r("for most mice, which supports","for most sessions (within 0.02 s in 93 of 131), which supports")
r("the mice and the training days worked out here.\n","the mice and the training days worked out here. Control mice SM168, SM240 and MI91 and IT mice SM252, SM413 and SM414 fit less well on some days.\n")
r("Claims that need days 5-6 are partially\n  reproduced at best, or blocked.","Claims of a change by days 5-6 are partially\n  reproduced at best, or blocked, and claims of no change are judged on the stages present.")
open(p,'w').write(s)
p='nb/part1.py'; s=open(p).read()
r('trials=("trials", "sum")).to_string())\nfor s in S:','trials=("trials", "sum")).to_string())\nprint("Mice with light trials:", sorted({s["animal"] for s in everything if s["stim"].any()}))\nfor s in S:')
open(p,'w').write(s)
E
v/bin/python fix3.py
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR; v/bin/python - <<'E'
p='nb/text.py'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
r("and the paper does not mention light in these mice.","and the paper does not mention light in these mice (Supplementary Table 1 lists its Vgat-ChR2-EYFP expert controls as light off).")
r("The paper used 470 nm light for paAIP2.","The paper used 470 nm light for paAIP2 and 637 nm for opto-tagging, which the files do not hold.")
open(p,'w').write(s)
E
cat > numcheck.py <<'E'
import re,sys,nbformat,os
g={}; exec(open(os.environ['TMPDIR']+'/nb/text.py').read(),g)
n=nbformat.read('executed/majumder-2026/reproduce_majumder_2026.ipynb',4); out={}
for c in n.cells:
    for t in c.metadata.get('tags',[]): out[t]=out.get(t,'')+''.join(o.get('text','') for o in c.get('outputs',[]))
num=lambda t:[float(x) for x in re.findall(r'(?<![\w.])-?\d+\.\d+(?:e[-+]?\d+)?|(?<![\w.])-?\d+(?![\w])',t)]
def chk(tag,text):
    have=[abs(x) for x in num(out.get(tag,'').replace('[',' ').replace(',',' '))]
    miss=[]
    for x in re.findall(r'\d+\.\d+',text):
        d=len(x.split('.')[1]); v=float(x)
        if not any(abs(h-v)<=0.5001*10**-d or abs(h*100-v)<=0.5001*10**-d for h in have): miss.append(x)
    return miss
for i,o in g['O'].items():
    if o['outcome']!='blocked':
        m=chk('claim:'+i,o['notes']); 
        if m: print(i,m)
for f in g['F']:
    if 'output' in f: print(f['output'],chk(f['output'],f['statement']))
E
v/bin/python nb/build.py && v/bin/python nb/record.py; cd  (time python3 tools/entry.py all entries/majumder-2026) 2>&1 | tail -6; date -u; $TMPDIR/v/bin/python $TMPDIR/dump.py executed/majumder-2026/*.ipynb; $TMPDIR/v/bin/python $TMPDIR/numcheck.py
```

```
149
0 error(s)
pass  reproduce_majumder_2026.ipynb  (260 s)

real	4m29.566s
user	8m34.492s
sys	1m7.033s
Mon Dec 28 05:52:06 UTC 2026
fig1e-expert-execution ['0.05']
fig3i-slope-flattens ['0.0167']
fig3h-intercept-falls ['0.0167']
fig3n-bias-decays ['0.0125']
figs9e-cv-stable ['0.001']
finding-recordings-missing []
finding-light-trials []
finding-counts []
finding-light-fields []
finding-made-up-clock []
finding-trial-flags []
```

**Agent**

Every number in the text is backed by a printed output; the only values not matched are the thresholds themselves. Now the handover and a last look at the files.

**Agent calls Bash**

```bash
cd  python3 tools/entry.py handover entries/majumder-2026; ls -R executed/majumder-2026/handover | head; python3 tools/entry.py check entries/majumder-2026 2>&1 | tail -3; git status --short entries attempts questions claims executed; grep -nE "—|\brather\b|\bactually\b|genuinely|worth noting" -r entries/majumder-2026/{README.md,alm.py,entry.yaml,reproduce_majumder_2026.ipynb} attempts/majumder-2026-01.yaml | cut -c1-200; python3 -c "
import nbformat
n=nbformat.read('executed/majumder-2026/handover/reproduce_majumder_2026.ipynb',4) if __import__('os').path.exists('executed/majumder-2026/handover/reproduce_majumder_2026.ipynb') else None
print(n and sum('Result' in c.source and c.cell_type=='markdown' for c in n.cells))
m=nbformat.read('entries/majumder-2026/reproduce_majumder_2026.ipynb',4); print(sum(len(c.get('outputs',[])) for c in m.cells),'outputs in committed copy'); print(m.cells[0].source[:1500]); print(m.cells[-1].source[:9000])"; sed -n 1,75p attempts/majumder-2026-01.yaml; date -u
```

```
wrote executed/majumder-2026/handover
executed/majumder-2026/handover:
alm.py
majumder-2026.yaml
reproduce_majumder_2026.ipynb
0 error(s)
?? attempts/majumder-2026-01.yaml
?? entries/majumder-2026/
34
0 outputs in committed copy
# Reproducing Majumder et al. (2026) from DANDI:001848

Paper: Majumder et al. (2026), "Complementary roles of cell-type-specific plasticity in shaping neocortical dynamics
for learning action timing", Nature Communications, [doi:10.1038/s41467-026-74869-1](https://doi.org/10.1038/s41467-026-74869-1).

Dataset: [DANDI:001848](https://dandiarchive.org/dandiset/001848/0.260705.1606), version 0.260705.1606. The paper cites the
dandiset without a version. This is the only published one, so it is the one pinned. The files are streamed.

Claims: `claims/majumder-2026.yaml`, written from the version of record and its Supplementary Information. The labels M1 to M13
(methods) and O1 to O11 (details the paper leaves open) are those at the head of that file.
[... 179 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -i "s/^  id: 001848$/  id: \"001848\"/" attempts/majumder-2026-01.yaml; grep -n '001848"' attempts/majumder-2026-01.yaml; echo "conclusions left in handover:" $(grep -c '\*\*Result: ' executed/majumder-2026/handover/reproduce_majumder_2026.ipynb); grep -c "## Summary" executed/majumder-2026/handover/reproduce_majumder_2026.ipynb; python3 tools/entry.py check entries/majumder-2026; python3 - <<'E'
import yaml
a=yaml.safe_load(open('attempts/majumder-2026-01.yaml')); print(a['datasets'],len(a['outcomes']),len(a['findings']))
E
ls entries/majumder-2026; git status --short entries attempts; date -u
```

```
5:  id: "001848"
conclusions left in handover: 0
0
0 error(s)
[{'archive': 'dandi', 'id': '001848', 'version': '0.260705.1606', 'doi': '10.48324/dandi.001848/0.260705.1606', 'relation': 'primary'}] 65 18
README.md
__pycache__
alm.py
entry.yaml
reproduce_majumder_2026.ipynb
requirements.in
requirements.lock.txt
?? attempts/majumder-2026-01.yaml
?? entries/majumder-2026/
Mon Dec 28 05:52:41 UTC 2026
```

**Agent calls Bash**

```bash
cd  rm -r entries/majumder-2026/__pycache__; git check-ignore executed; git status --short | head -30; date -u
```

```
executed
 M tools/backfill_summaries.py
 M tools/build_site.py
 M tools/runner/chain.sh
 M tools/runner/describe.py
 M tools/runner/run_requests.py
 M tools/site_assets/app.css
 M tools/site_assets/list.js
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
?? attempts/majumder-2026-01.yaml
?? entries/majumder-2026/
[... 3 more lines not kept]
```

**Agent**

The reproduction attempt for Majumder et al. (2026) is finished. Of 65 claims, 28 are reproduced, 14 partially reproduced, 10 not reproduced and 13 blocked. The entry locks, checks and runs cleanly, and the handover for the verifier is built. Nothing is committed.

I did not verify my own work. My files are `entries/majumder-2026/` and `attempts/majumder-2026-01.yaml`. `git status` also shows `tools/` changes that were there before I started, and untracked dotfiles and a `scripts` entry at the repository root that are not part of the entry.

## 1. Outcomes

Markers: **A** means the outcome rests on a stated assumption. **S** means it is not the same under all five seeds.

| Claim | Outcome | Main reason when not fully reproduced |
|---|---|---|
| fig1b-delay-learning | reproduced | |
| fig1c-alm-paaip2-blocks-learning | reproduced | |
| fig1c-light-alone-no-effect | reproduced | |
| fig1c-m1-no-block | reproduced | |
| figs1k-after-reward-light | reproduced | |
| figs1gi-variability-unchanged | reproduced | |
| fig1d-cue-association | reproduced | |
| fig1f-camk2a-cko | reproduced | |
| fig2c-pt-required | reproduced | |
| fig2c-it-ct-not-required | reproduced | |
| fig2g-crispr-ko | reproduced | |
| fig2h-cofilin-ptupper | reproduced | |
| fig2h-cofilin-it-ct | reproduced | |
| fig2j-pt-cortexwide-cko | reproduced | |
| fig2j-it-cortexwide-cko | reproduced | |
| fig4eh-two-attractor-model | reproduced | |
| figs13h-model-angle-limits-lick-time | reproduced | |
| figs9a-task-modulated-stable | reproduced | |
| figs10c-prelick-invariant | reproduced | |
| fig3l-lick-time-encoding | reproduced (A) | |
| fig3o-shuffle-control | reproduced | |
| fig3p-trial-coefficient-expert | reproduced | |
| figs10d-population-correlation | reproduced | |
| figs13de-uncued-licks | reproduced (S) | |
| figs13a-behaviour-in-recordings | reproduced | |
| fig6c-ptlower-lick-time-coefficient | reproduced (S) | |
| fig6d-trial-coefficient-similar | reproduced | |
| fig6e-predictive-mode-preserved | reproduced | |
| figs1j-weber | partially | Expert slope is 1.91, expected 1.00 |
| recording-counts | partially | 10 of 30 control mice are deposited; IT has 934 cells, not 741 |
| fig3ce-cue-response-predicts-lick | partially | Holds on days 1-2 and day 3; days 5-6 are missing |
| fig3i-slope-days12 | partially | Slope is -8.6, expected -11.4 ± 1.7 |
| fig3h-intercept-falls | partially (S) | Expert part passes; days 5-6 are missing |
| fig3f-expert-cue-response | partially (S) | Holds without days 5-6 |
| fig3o-lick-time-coefficient-shrinks | partially | Below day 0 throughout; the later fall is untestable |
| figs9-baseline-prelick | partially | Lick-time encoding is above 0.05 on days 1-2 |
| fig4a-predictive-mode | partially (A, S) | No-lick response is not below the latest lick bin |
| fig4b-invariant-mode | partially (A, S) | Sustained part is not significant |
| figs12-two-modes-variance | partially | 69.7%, expected 55.1 ± 7.6 |
| figs9r-proportions-unchanged | partially (A, S) | Cue response (p = 0.036) and its CV (p = 0.049) differ |
| figs13g-ptlower-it-angle | partially (A) | PTlower passes; IT p = 0.078 |
| figs14-fast-spiking-similar | partially | Holds on days 1-2, not on day 3 |
| fig1e-expert-execution | not (A) | p = 0.033, driven by two sessions |
| fig3i-slope-flattens | not | Expert slope is flatter, p = 0.33 |
| fig3f-expert-temporal-scaling | not | Neither reading separates experts from days 1-2 |
| fig3m-trial-encoding-stable | not (A) | Kruskal-Wallis over sessions, p < 0.001 |
| fig3n-bias-decays | not (S) | p = 0.016 against a level of 0.0125 |
| figs9e-cv-stable | not (A) | CV rises with training |
| fig4d-angle-amplitude | not (A, S) | p = 0.133 and 0.175 |
| fig6f-invariant-mode-reduced | not (A) | 13% against 39%, but p = 0.022 against a level of 0.0167 |
| fig6h-ptupper-angle-flat | not (S) | Control does not pass either (p = 0.100) |
| fig6i-it-dimensionality | not | Right direction, p = 0.054 |
| figs1f, figs3, figs6, figs3-4, fig3j, figs10i, fig5-tagged-counts, fig5g, fig5h, fig5i, fig5jk, figs12a | blocked, data missing | |
| fig2e-sltp-blocked | blocked, other | Not in the file the claim names |

## 2. The dataset, assumptions and questions

**Dataset findings**
- **Missing recordings (major):** 20 of the 30 control mice, all control sessions after day 3, the opto-tagging mice and labels, the expert paAIP2 mice and the videography are not there.
- **Undocumented light trials (major):** 28 files labelled WT hold 4,229 light trials that nothing describes. In mouse ZY93 the light clearly suppresses activity.
- **Counts (minor):** the IT counts equal the paper's exactly only without mouse SM252. The expert count is within one cell only without ZY93.
- **Metadata (minor):** the light fields are wrong or empty, the made-up trial clock is not stated, and some trial flags are incomplete.

**Paper findings**
- The Supplementary Table 3 p-values for Fig. 2j do not follow from the Source Data.
- The expert Weber slope printed in the legend does not follow from the Source Data.
- The published model code ramps the cue input down, while the Methods say it is constant.

**Assumptions and questions for the paper's authors**
1. Were the mode projections scaled per session (Methods) or once for the pooled cells (figure legends), and which cells entered? I scaled per session and used task-modulated cells. Pooled scaling reproduces Figs. 4a, 4b and 4d and Supplementary Fig. 13g.
2. How is "activity explained" reduced to one number? None of my 12 readings gives 55.1%.
3. What is the unit of the Kruskal-Wallis tests? I followed the claims file: sessions for proportions, cells for per-cell measures.
4. How is the CV taken when the mean response is negative? I used the absolute mean, because the panels plot only positive values.
5. What does the bootstrap in Fig. 1e resample? I assumed the mean within-session change.
6. Are the time-scaled rates per scaled second or per real second? Both were run.
7. Do the encoding proportions use all cells, and is the test paired? I assumed all cells, with the paired test as the main one.

I also left out ZY93's light trials. I asked a reader no questions.

## 3. Where the protocol was unclear

1. **Chance level.** The protocol blocks a claim when the attempt's chance rate is far from the paper's. The paper draws 0.05 and my shuffle gives 0.0024. The paper's own bars fall well below 0.05, so I read its line as the nominal level and did not block.
2. **Data elsewhere but absent.** `fig2e` is marked `elsewhere`, but the named file lacks the data, and the checker forbids `data_missing` there. I used `other`.
3. **Absence claims with an open detail.** They are to be judged on the paper's test "as written", which does not help when the test itself is unclear (Fig. 1e, the CV). I treated these as assumptions.
4. **A missing stage.** There is no rule for criteria that name days the dataset lacks. I capped claims of change at partially reproduced, and judged claims of no change on the days present.
5. **Near misses.** "The criterion decides" conflicts with "effect present but weaker" as partially reproduced. I followed the criterion, so `fig3n` and `fig6f` are not reproduced.
6. **Values outside tolerance.** Nothing says whether a right-direction result outside tolerance is partial. I called it partial (`fig3i-slope-days12`, `figs12`).
7. **No main reading named.** `fig6f` lists open readings without a main one. I used the one named for `fig6e`.
8. **Undocumented conditions in the data.** The protocol does not say what to do with them. I excluded the light trials and showed the expert results without ZY93 where they decide a claim.

## 4. Runtime and failures

The notebook runs in about 4.5 minutes, and the work ended at 05:52 UTC, well before the deadline. The publisher's site returned errors and Europe PMC timed out, so I read the Source Data from PubMed Central's open-access copy, checked by MD5. Nothing failed in the final run.

## End of run

90 turns, 46 minutes, $10.52 at API prices, result: success.
