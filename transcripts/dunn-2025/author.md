# dunn-2025 · author · run 48407943575

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat docs/protocol.md; ls; ls paper entries claims attempts tools docs docs/archives
```

```
<persisted-output>
Output too large (71.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e450dc86-c0d4-4fd4-a1d5-c51de0d07c87/tool-results/bemm09qdw.txt

Preview (first 2KB):
Wed Dec  9 21:31:47 UTC 2026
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
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e450dc86-c0d4-4fd4-a1d5-c51de0d07c87/tool-results/bemm09qdw.txt"
}
```

```
1	Wed Dec  9 21:31:47 UTC 2026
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
[... 1005 more lines not kept]
```

**Agent calls Bash**

```bash
ls paper entries/fouke-2025 tools docs docs/archives; ls attempts | grep dunn; ls entries | grep dunn; cat claims/dunn-2025.yaml; cat papers/datasets/dunn-2025.yaml; ls questions | grep dunn; ls papers/author-notes | grep dunn
```

```
<persisted-output>
Output too large (64.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e450dc86-c0d4-4fd4-a1d5-c51de0d07c87/tool-results/bqgz1eg67.txt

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
[... 91 more lines not kept]
```

**Agent calls Bash**

```bash
cat README.md docs/design.md | head -400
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
[... 380 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/dunn-2025.yaml"
}
```

```
1	# Claims for Dunn, Costello, Borchardt, Sprague, Chiu, Miller, L'Etoile & Kato (2025), Current
2	# Biology 35, "Short-term memory by distributed neural network oscillators in a simple nervous
3	# system" (doi:10.1016/j.cub.2025.10.018), tested on dandiset 001623.
4	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-09,
5	# protocol as stated in docs/protocol.md (Reader), version pilot-20.
6	#
7	# Text read. The accepted author manuscript as served by PubMed Central (PMC12829590, JATS),
8	# under paper/: Summary, Results, Discussion, STAR Methods and the figure legends. The
9	# Supplemental Information (mmc2.pdf from the publisher, pages 18 to 28) was read from its
10	# extracted text: Figures S1 to S6 with their legends, Table S1 (strains) and Table S2 (every
11	# statistical comparison, with exact p-values and n). Figure-internal text that the extraction
12	# kept (S1B "84 worms, 945 turns", S1C "worms 124, total V 927, total D 403", the S6A counts
13	# 38, 24, 30 and 65 with p=0.35) is used; the S6A table layout was lost in extraction (no PDF
14	# renderer was available) and is settled below from the counts. Table S1 numbers the figures as
15	# an earlier draft did (FC121 "Figure 4" is the SMD/RIV stimulation of Figure 5, FC128 "Figure
16	# 3" the RIA stimulation of Figure 5, FC134 "Figure 1b, Figure 2" the AWA strain of Figures 1B
17	# and 3). Table S2 likewise labels the Figure 5I regression "4 I" and the Figure 4J/K tests "4 J",
18	# "4 K".
19	#
20	# Code read. github.com/focolab/2025-dunn-et-al-curr-biol at commit
[... 792 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/dunn-2025.yaml",
 "offset": 812
}
```

```
812	    onset, every control REV duration of at least t, minus t, pooled. Stimulated value, time
813	    from stimulation onset to the next turn ("fall1 (V)" or "fall2 (D)"), kept below 80 s.
814	    Stimulations by target (SMDV, SMDD in FC121; nrV, nrD in FC128) from the recordings'
815	    stimulus metadata; the code keeps those listed in its manual halt/continue dictionary
816	    (shared globals), and the reading without it keeps every REV-timed stimulation of that
817	    target. Reproduced when, for each of the four targets, the two-sample KS test gives p <
818	    0.05, D is within tolerance, and the stimulated distribution has more mass in the first 5 s
819	    than the control; partially reproduced for two or three targets.
820	- id: fig5g-riv-terminates-rev
821	  statement: RIV stimulation during fictive reversals is also reported to terminate reversals,
822	    though its shift against the control does not reach significance (KS D = 0.248, p = 0.078,
823	    11 stimulations in 4 worms).
824	  source: Results, Headswing complex neurons terminate the REV command state; Figure 5G; Table S2
825	  quote: as well as RIV, also often immediately terminated reversals ... RIV N=11, worms=4, KS
826	    D=0.248, p=0.078
827	  statistics:
828	  - test: KS test against a computational control
829	    statistic: D = 0.248
830	    p: 0.078
831	    n: 11 stimulations, 4 worms
[... 181 more lines not kept]
```

**Agent**

I've read the protocol and the claims file. It has 30 claims, so I need to be efficient. Next I'll look at the file formats and the dataset.

**Agent calls Bash**

```bash
cat docs/archives/dandi.md; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in entries/fouke-2025/README.md; head -c 6000 attempts/fouke-2025-01.yaml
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
[... 170 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; curl -s https://api.dandiarchive.org/api/dandisets/001623/ | python -m json.tool | head -50; curl -s "https://api.dandiarchive.org/api/dandisets/001623/versions/" | python -m json.tool | head -60
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; curl -s "https://api.dandiarchive.org/api/dandisets/001623/versions/0.251015.0312/" > meta.json; python -c "
import json;m=json.load(open('meta.json'));print(m.get('description'));print(json.dumps(m.get('relatedResource'),indent=0)[:1500]);print(m.get('assetsSummary'))"
curl -s "https://api.dandiarchive.org/api/dandisets/001623/versions/0.251015.0312/assets/?page_size=200" > assets.json; python -c "
import json;a=json.load(open('assets.json'));print(a['count'])
for x in a['results']: print(x['path'], round(x['size']/1e9,2))"
```

Result: the fetched text is not kept.

**Agent**

Only one published version (0.251015.0312). Now opening one file to see its contents.

**Agent calls Bash**

```bash
cd $TMPDIR; python -c "import pynwb,remfile,h5py,dandi;print(pynwb.__version__)" 2>&1; which uv python; python --version
```

```
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import pynwb,remfile,h5py,dandi;print(pynwb.__version__)
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ModuleNotFoundError: No module named 'pynwb'
/opt/hostedtoolcache/Python/3.13.18/x64/bin/uv
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python
Python 3.13.18
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; uv venv -q dv && . dv/bin/activate && uv pip install -q pynwb remfile h5py numpy scipy pandas statsmodels scikit-learn matplotlib dandi nbformat nbclient ipykernel 2>&1 | tail -3; python -c "import pynwb;print(pynwb.__version__)"
```

```
4.2.0
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; . dv/bin/activate; cat > peek.py <<'EOF'
import json,sys,h5py,remfile,requests
a=json.load(open('assets.json'))['results']
x=[r for r in a if sys.argv[1] in r['path']][0]
url=f"https://api.dandiarchive.org/api/assets/{x['asset_id']}/download/"
f=h5py.File(remfile.File(url),'r')
def v(name,obj):
    if isinstance(obj,h5py.Dataset):
        s=f"{name} {obj.shape} {obj.dtype}"
        if obj.size<20 or obj.dtype.kind in 'SOU' and obj.size<200: 
            try: s+=" = "+str(obj[()])[:300]
            except Exception as e: pass
        print(s)
    else:
        at={k:str(v)[:150] for k,v in obj.attrs.items() if k not in ('namespace','object_id')}
        print(name, at)
f.visititems(v)
EOF
time python peek.py 20240626-12-35-05 2>&1 | head -300
```

```
acquisition {}
acquisition/CalciumImageSeries {'comments': 'Include information about what each channel represents here: e.g. GFP-GCaMP channel represents GCaMP signal, mNeptune represents reference signal', 'description': 'Raw GCaMP series images', 'format': 'raw', 'neurodata_type': 'MultiChannelVolumeSeries', 'scan_line_rate': '2995.0'}
acquisition/CalciumImageSeries/data (375, 2000, 480, 12) uint16
acquisition/CalciumImageSeries/dimension (3,) int64 = [2000  480    4]
acquisition/CalciumImageSeries/starting_time () float64 = 0.0
acquisition/NeuroPALImageRaw {'neurodata_type': 'MultiChannelVolume'}
acquisition/NeuroPALImageRaw/RGBW_channels (4,) int64 = [0 1 2 3]
acquisition/NeuroPALImageRaw/data (4, 40, 480, 2000) uint16
acquisition/NeuroPALImageRaw/description () object = b'free form description of image'
analysis {}
file_create_date (1,) object = [b'2025-10-11T00:33:14.788462-07:00']
general {}
general/devices {}
general/devices/Spinning disk confocal {'description': 'Leica DMi8 Inverted Microscope with Yokogawa CSU-W1 SoRA, 40x WI objective 1.1 NA', 'manufacturer': 'Leica, Yokagawa', 'neurodata_type': 'Device'}
general/institution () object = b'UCSF'
general/lab () object = b'FOCO lab'
general/optophysiology {}
general/optophysiology/CalciumImVol {'neurodata_type': 'ImagingVolume'}
general/optophysiology/CalciumImVol/GFP-GCaMP {'neurodata_type': 'OpticalChannelPlus'}
general/optophysiology/CalciumImVol/GFP-GCaMP/description () object = b'Chroma ET 525/50'
[... 119 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . dv/bin/activate; cat > survey.py <<'EOF'
import json,h5py,remfile
from concurrent.futures import ThreadPoolExecutor
a=json.load(open('assets.json'))['results']
def one(x):
    url=f"https://api.dandiarchive.org/api/assets/{x['asset_id']}/download/"
    try:
        f=h5py.File(remfile.File(url),'r')
        out={'path':x['path']}
        out['top']=list(f.keys())
        out['acq']={k:(list(f['acquisition'][k].keys())) for k in f['acquisition']}
        out['shapes']={k+'/'+d:f['acquisition'][k][d].shape for k in f['acquisition'] for d in f['acquisition'][k] if isinstance(f['acquisition'][k][d],h5py.Dataset)}
        for g in ['processing','analysis','stimulus/presentation','stimulus/templates','intervals']:
            if g in f: out[g]=list(f[g].keys())
        ci=f['acquisition'].get('CalciumImageSeries')
        if ci is not None:
            out['ci_attrs']={k:str(v) for k,v in ci.attrs.items() if k not in('namespace','object_id')}
            out['ci_keys']={d:(str(ci[d][()]) if ci[d].size<10 else ci[d].shape) for d in ci if isinstance(ci[d],h5py.Dataset) and d!='data'}
            out['rate_attrs']={d:dict((k,str(v)) for k,v in ci[d].attrs.items()) for d in ci if d in('starting_time','timestamps')}
        out['strain']=str(f['general/subject/strain'][()])
        out['desc']=str(f['session_description'][()])[:80]
        return out
    except Exception as e:
        return {'path':x['path'],'err':repr(e)}
with ThreadPoolExecutor(16) as ex:
    res=list(ex.map(one,a))
json.dump(res,open('survey.json','w'),indent=1,default=str)
EOF
time python survey.py; python - <<'EOF'
import json,collections
r=json.load(open('survey.json'))
c=collections.Counter()
for x in r:
    key=(tuple(x.get('top',[])),json.dumps(x.get('acq')),str(x.get('processing')),str(x.get('analysis')),str(x.get('stimulus/presentation')),x.get('strain'),x.get('err'))
    c[key]+=1
for k,v in c.items(): print(v,k)
print(r[0])
EOF
```

```
real	2m9.006s
user	0m4.482s
sys	0m0.678s
8 (('acquisition', 'analysis', 'file_create_date', 'general', 'identifier', 'processing', 'session_description', 'session_start_time', 'specifications', 'stimulus', 'timestamps_reference_time'), '{"CalciumImageSeries": ["data", "device", "dimension", "imaging_volume", "starting_time"]}', '[]', '[]', '[]', "b'Unknown'", None)
87 (('acquisition', 'analysis', 'file_create_date', 'general', 'identifier', 'processing', 'session_description', 'session_start_time', 'specifications', 'stimulus', 'timestamps_reference_time'), '{"CalciumImageSeries": ["data", "device", "dimension", "imaging_volume", "starting_time"], "NeuroPALImageRaw": ["RGBW_channels", "data", "description", "imaging_volume"]}', '[]', '[]', '[]', "b'Unknown'", None)
{'path': 'sub-20221106-21-00-09/sub-20221106-21-00-09_ses-20221106T210009.nwb', 'top': ['acquisition', 'analysis', 'file_create_date', 'general', 'identifier', 'processing', 'session_description', 'session_start_time', 'specifications', 'stimulus', 'timestamps_reference_time'], 'acq': {'CalciumImageSeries': ['data', 'device', 'dimension', 'imaging_volume', 'starting_time']}, 'shapes': {'CalciumImageSeries/data': [1000, 1000, 240, 12], 'CalciumImageSeries/dimension': [3], 'CalciumImageSeries/starting_time': []}, 'processing': [], 'analysis': [], 'stimulus/presentation': [], 'stimulus/templates': [], 'ci_attrs': {'comments': 'Include information about what each channel represents here: e.g. GFP-GCaMP channel represents GCaMP signal, mNeptune represents reference signal', 'description': 'Raw GCaMP series images', 'format': 'raw', 'neurodata_type': 'MultiChannelVolumeSeries', 'scan_line_rate': '2995.0'}, 'ci_keys': {'dimension': '[1000  240   12]', 'starting_time': '0.0'}, 'rate_attrs': {'starting_time': {'rate': '1.042', 'unit': 'seconds'}}, 'strain': "b'Unknown'", 'desc': "b'Add a description for the experiment/session. Can be just long form text'"}
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; . dv/bin/activate; python - <<'EOF'
import json,collections
r=json.load(open('survey.json'))
for x in sorted(r,key=lambda x:x['path']):
    s=x['shapes']; d=s['CalciumImageSeries/data']; rate=float(x['rate_attrs']['starting_time']['rate'])
    print(x['path'].split('/')[0][4:], d, rate, round(d[0]/rate/60,1), s.get('NeuroPALImageRaw/data'))
EOF
curl -s https://zenodo.org/api/records/17353307 | python -c "import json,sys;r=json.load(sys.stdin);print(r['metadata']['title'],r['metadata'].get('publication_date'),r.get('doi'));print(r['metadata'].get('description','')[:1500]);[print(f['key'],f['size']) for f in r['files']]"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
date -u; cat papers/datasets/dunn-2025.yaml; cat docs/archives/zenodo.md; sed -n 1,80p docs/paper-first.md | head -120
```

```
Wed Dec  9 21:39:39 UTC 2026
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.1016/j.cub.2025.10.018
title: Short-term memory by distributed neural network oscillators in a simple nervous system
datasets:
- archive: dandi
  id: '001623'
  relation: primary
# Zenodo

- **Datasets.** A record on Zenodo (`zenodo.org`), CERN's general-purpose
  repository, named by its record id: `https://zenodo.org/records/3924718`,
  DOI `10.5281/zenodo.3924718`, is `ZENODO:3924718`, in folders
  `zenodo-3924718`. Zenodo holds every GitHub release archived through its
  integration, posters and slides as well as data, so the registry's list,
  `targets/zenodo.json`, is built from chosen record ids by
  `tools/build_zenodo_targets.py`, which reads each record's metadata, files
  and versions from Zenodo's public REST API and keeps records whose
  `resource_type` is a dataset. The papers are the record's related
[... 109 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; git clone -q https://github.com/focolab/2025-dunn-et-al-curr-biol repo && cd repo && git checkout -q 98016334b89ef087bdf39de938dad52a2cc8a47a && git log -1 --format='%H %cd' && ls -R | head -80
```

```
98016334b89ef087bdf39de938dad52a2cc8a47a Tue Oct 14 19:48:11 2025 -0700
.:
20250915_paper_submission
README.md
__init__.py
__pycache__
data
environment.txt
lib

./20250915_paper_submission:
__pycache__
analysislib
data
figure_1.ipynb
figure_2.ipynb
figure_3.ipynb
figure_4.ipynb
figure_5.ipynb
figure_6.ipynb
[... 62 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . dv/bin/activate; cat repo/README.md | head -60; python - <<'EOF'
import pickle,io,requests,time
class Stub:
    def __init__(self,*a,**k): pass
    def __setstate__(self,s): self.__dict__['_state']=s
class U(pickle.Unpickler):
    def find_class(self,mod,name):
        try: return super().find_class(mod,name)
        except Exception as e:
            print('stub',mod,name); return type(name,(Stub,),{})
t=time.time()
b=requests.get('https://zenodo.org/api/records/17353307/files/20240426-23-12-40.pkl/content').content
print(len(b),time.time()-t)
o=U(io.BytesIO(b)).load()
print(type(o))
d=o.__dict__ if hasattr(o,'__dict__') else o
if '_state' in d: d=d['_state']
print(type(d))
if isinstance(d,dict):
  for k,v in d.items():
    print(k,type(v).__name__, getattr(v,'shape',None) or (len(v) if hasattr(v,'__len__') and not isinstance(v,str) else v) if not isinstance(v,(int,float,str)) else v)
EOF
```

```
# 2025-dunn-et-al-curr-biol

Code accompanying [Dunn et al. 2025 Curr Biol](https://authors.elsevier.com/c/1lxK83QW8SA4eC)

# Instructions for reproducing figures

Code for generating each figure is organized as separate notebooks under `./20250915_paper_submission/`

In the analysis code, I'm loading dataclass objects (commonly with variable name `dc` into a dict named `rec_data`) directly from postprocessing source files instead of the picked files. 

In order to make loading data analyzed in this paper easier, each of those recordings has been pickled and are located at `./data/pkl`. Each recording's unique identifier is listed in YYYYMMDD_HH-MM-SS format. 

So to reproduce figures you'll have to adjust this initial data load process, and local filepaths for e.g. intermediate data files, then everything from there should hopefully work as expected.

# Accompanying data

Raw data for these recordings (not used in these analyses) can be found [here](https://dandiarchive.org/dandiset/001623?pos=1).

Intermediate datafiles (various `.csv` files for convenience), and pickled dataclass objects can be found [here](https://zenodo.org/records/17353307), as `intermediate_datafiles.zip`. These files should be unzipped from the zenodo dataset and occasionally are referenced in the code to generate figures. Due to some last second changes to satisfy data upload constraints enforced by zenodo, the pathing on these files is also disrupted. A path for fixing this should be clear in the code.

[... 45 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . dv/bin/activate; cat > lp.py <<'EOF'
import pickle,io,requests,sys
class Stub:
    def __setstate__(self,s): self.__dict__.update(s)
class U(pickle.Unpickler):
    def find_class(self,mod,name):
        if mod=='wbliveDataClass': return type(name,(Stub,),{})
        return super().find_class(mod,name)
def load(n):
    b=requests.get(f'https://zenodo.org/api/records/17353307/files/{n}.pkl/content').content
    return U(io.BytesIO(b)).load()
EOF
python - <<'EOF'
import numpy as np
from lp import load
o=load('20240426-23-12-40')
print(o.md)
print(o.tracestate_names,o.tracestate_colors)
print(o.stim_param_list[:3]);print(o.stim_on_list);print(o.stim_off_list);print(o.stim_intensity_list)
print(o.timevec[:5],o.timevec[-3:],np.diff(o.timevec)[:5])
print(o.ID1)
ts=o.tracestates
print(np.unique(ts,return_counts=True))
print([np.unique(ts[:,i]).size for i in range(ts.shape[1])][:20])
print(o.wbstruct.head(),o.wbstruct.columns.tolist())
print(np.nanmin(o.dff),np.nanmax(o.dff),np.isnan(o.dff).sum())
EOF
```

```
<persisted-output>
Output too large (1.4MB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e450dc86-c0d4-4fd4-a1d5-c51de0d07c87/tool-results/b2td8l4yl.txt

Preview (first 2KB):
{'alg_metadata': {'stim_param_list': [{'event': {'event_type': 'full-field-button', 'stim_duration_vols': 12, 'stim_intensity': 20, 'ts': 1714198470.8722162}, 'stim_intensity': 20, 'stim_off': 720, 'stim_on': 672}, {'event': {'event_type': 'stream-rect-roi-list', 'stim_intensity': 20, 'stim_rect_roi_list': {'height': [139], 'width': [117], 'x': [146], 'y': [966]}, 'ts': 1714198636.5760794}, 'stim_intensity': 20, 'stim_off': 2808, 'stim_on': 2744}, {'event': {'event_type': 'stream-rect-roi-list', 'stim_intensity': 20, 'stim_rect_roi_list': {'height': [139], 'width': [117], 'x': [145], 'y': [954]}, 'ts': 1714198674.3460712}, 'stim_intensity': 20, 'stim_off': 3328, 'stim_on': 3216}, {'event': {'event_type': 'stream-rect-roi-list', 'stim_intensity': 20, 'stim_rect_roi_list': {'height': [139], 'width': [117], 'x': [145], 'y': [954]}, 'ts': 1714198683.6212666}, 'stim_intensity': 20, 'stim_off': 3336, 'stim_on': 3332}, {'event': {'event_type': 'stream-rect-roi-list', 'stim_intensity': 20, 'stim_rect_roi_list': {'height': [139], 'width': [117], 'x': [145], 'y': [954]}, 'ts': 1714198722.6518881}, 'stim_intensity': 20, 'stim_off': 3876, 'stim_on': 3820}, {'event': {'event_type': 'full-field-button', 'stim_duration_vols': 12, 'stim_intensity': 20, 'ts': 1714198785.8857832}, 'stim_intensity': 20, 'stim_off': 4656, 'stim_on': 4608}, {'event': {'event_type': 'stream-rect-roi-list', 'stim_intensity': 20, 'stim_rect_roi_list': {'height': [139], 'width': [117], 'x': [145], 'y': [954]}, 'ts': 1714198800.743051}, 'stim_intensity': 20, 'stim_off': 4844, 'stim_on': 4796}, {'event': {'event_type': 'stream-rect-roi-list', 'stim_intensity': 20, 'stim_rect_roi_list': {'height': [189], 'width': [176], 'x': [143], 'y': [961]}, 'ts': 1714198876.9043746}, 'stim_inte
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . dv/bin/activate; python - <<'EOF' 2>&1 | cut -c1-600
import numpy as np
from lp import load
o=load('20240426-23-12-40')
md=o.md
for k,v in md.items():
    if k!='alg_metadata': print(k, str(v)[:300])
print('alg keys',list(md['alg_metadata'].keys()))
for k,v in md['alg_metadata'].items():
    if k!='stim_param_list': print(' ',k,str(v)[:300])
print(o.tracestate_names,o.tracestate_colors)
print(o.stim_on_list);print(o.stim_off_list)
print(o.timevec[:5],o.timevec[-3:])
print(list(o.ID1))
ts=o.tracestates
print(np.unique(ts,return_counts=True))
print(o.wbstruct.head(3).to_string(),o.wbstruct.columns.tolist())
print(np.nanmin(o.dff),np.nanmax(o.dff),np.isnan(o.dff).sum())
EOF
```

```
frame_time_list [0.0449, 0.1376, 0.2124, 0.2872, 0.378, 0.4518, 0.5406, 0.6173, 0.6902, 0.7809, 0.8557, 0.9305, 1.0183, 1.0941, 1.1689, 1.2586, 1.3344, 1.4092, 1.498, 1.5728, 1.6496, 1.7393, 1.8141, 1.8889, 1.9767, 2.0515, 2.1283, 2.2161, 2.2929, 2.3826, 2.4544, 2.5322, 2.622, 2.6948, 2.7716, 2.8604, 2.9342, 3.009,
gooey_args {'acquisition_backend': 'pycromanager', 'atr_concentration': 1.0, 'experimental_notes': 'FC134.1', 'frames_to_stimulate_for_options': [48], 'input_recording': None, 'microscope_name': 'innovation core spinning disk', 'mm_configuration_file': 'C:\\MMConfigs\\CSUW1-LDI-Polygon.cfg', 'no_save_images': 
id 20240426-23-12-40
mmc_metadata {'binning': '1x1', 'camera_mode': 'Sensitivity', 'exposure': 30, 'intensity_405': '3.5000', 'intensity_488': '0.1200', 'intensity_561': '1.5000', 'intensity_639': '3.5000', 'objective': '40x-1.1na-water'}
postprocessing {'ID labeling': {'manual label overwrite': {'12': 'AVAL', '16': 'RMEV', '34': 'RMDL', '36': 'RIAL', '37': 'SMDVL', '39': 'SAAVL', '42': 'SMDDL', '7': 'RIVL'}}, 'moco': {'registration_global_offset': {'x': [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0,
roi [600, 1360, 2000, 480]
saveroot E:\Data\Kato lab\RLD\20240426_RLD_1\20240426-23-12-40\20240426-23-12-40
stim_metadata {'calibration_points': {'icx': [931, 1762, 2617], 'icy': [986, 1490, 1992], 'pcx': [250, 500, 750], 'pcy': [200, 500, 800]}, 'stim_intensity_list': [20, 20, 20, 20, 20, 20, 20, 20, 20, 20, 20, 20, 20, 20, 20, 20, 20, 20], 'stim_off_list': [720, 2808, 3328, 3336, 3876, 4656, 4844, 5944, 7396, 8356, 9
structural_scan_dir ['E:\\Data\\Kato lab\\RLD\\20240426_RLD_1\\20240426-23-12-40\\20240426-23-12-40_structuralScan_0', 'E:\\Data\\Kato lab\\RLD\\20240426_RLD_1\\20240426-23-12-40\\20240426-23-12-40_structuralScan_1']
t0 1714198417.4032075
xsize 2000
ysize 480
alg keys ['stim_param_list']
['low', 'rise', 'high', 'fall1 (V)', 'fall2 (D)'] ['blue', 'red', 'green', 'yellow', 'orange']
[168, 686
[... 10 more lines not kept]
```

**Agent**

I'll track the work as a task list given the size.

**Agent calls ToolSearch**

```json
{
 "query": "select:TaskCreate,TaskUpdate",
 "max_results": 2
}
```

Result: no output.

**Agent calls TaskCreate**

```json
{
 "subject": "Survey data and write helper",
 "description": "Pickle loader, recording lists, DANDI vs Zenodo frame check, duplicates"
}
```

```
Task #1 created successfully: Survey data and write helper
```

**Agent calls TaskCreate**

```json
{
 "subject": "Analyse feasible claims",
 "description": "awa sample, S1 turns, 2c, 2d, 3c, 3ef, 3g, 5cg, 5g, 5l, 5k, 6c"
}
```

```
Task #2 created successfully: Analyse feasible claims
```

**Agent calls TaskCreate**

```json
{
 "subject": "Write notebook, lock, run, record, handover",
 "description": "entry files, attempt yaml, README, entry.py lock/all/handover"
}
```

```
Task #3 created successfully: Write notebook, lock, run, record, handover
```

**Agent calls Bash**

```bash
cd $TMPDIR/repo/20250915_paper_submission; wc -l shared_globals_and_stylization_paper_20250915.py; grep -n "^[A-Za-z_0-9]* *=" shared_globals_and_stylization_paper_20250915.py | head -80
```

```
778 shared_globals_and_stylization_paper_20250915.py
11:resources_dir = 'C:[removed: a home directory path]/data/wblive-processed-db/resources/'
13:raw_datadir = 'Z:/RLD/Box Sync/Lab 2.0/data/'
14:lib_dir = 'C:[removed: a home directory path]/code/wb-live/analysis/lib'
15:module_path = os.path.abspath(os.path.join(lib_dir))
18:FIGURE_DIR = 'C:[removed: a home directory path]/code/wb-live/analysis/notebooks/20250915_paper_submission/figs/'
28:font = 'Helvetica'
29:sns_style = 'ticks'
30:font_rc = {'font.family': 'sans-serif','font.sans-serif': [font]} # for seaborn
50:long_timeseries_figsize = (16, 4)
51:long_timeseries_figsize_small = (8, 2)
52:longest_timeseries_figsize = (22, 4)
53:psth_figsize = (6, 4)
54:phaseplot_figsize = (6,6)
55:histogram_figsize = (2.2,2.2)
58:fr_projection_name = '$proj_{command}$' # the name given to the neural activity projection from whole-brain pc1
59:dv_projection_name = '$proj_{headswing}$' # the name given to the neural activity projection on pc1 residuals during plateau periods
60:dv_subcomplex_name =  'headswing' # the name given to neurons which participate with large magnitude in the dv projection
63:FC121_recs = ['20221106-21-00-09','20221106-21-23-19','20221106-21-47-31','20221215-22-02-55','20230412-20-15-17','20230502-20-05-02', '20230502-20-41-23','20230506-12-56-00','20230506-13-32-08','20230506-14-24-57','20230510-12-53-34','20230510-13-25-46','20230909-16-14-25',  '20230909-16-48-09', '20230921-17-15-33']
64:FC128_recs = ['20230322-21-09-13','20230322-21-41-10','20230322-22-12-12','20230322-22-43-03','20230510-15-49-47', '20230510-16-36-46','20230604-15-10-44', '20230604-15-50-12', '20230604-16-22-56', '20230604-17-09-01','20230903-18-20-19','20230903-19-07-30','20230904-15-59-40', '20230909-14-26-56', '20230909-15-40-07']
[... 34 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/repo/20250915_paper_submission; sed -n 260,300p shared_globals_and_stylization_paper_20250915.py; sed -n 410,440p shared_globals_and_stylization_paper_20250915.py; sed -n 630,680p shared_globals_and_stylization_paper_20250915.py; sed -n 720,778p shared_globals_and_stylization_paper_20250915.py
```

```
)
)




#################################################################################################
# hardcode halt/continue for AVA response to stimulus, for international worm meeting 2023
# easiest to find this out with gridplots at wb-live/analysis/notebooks/20230519 analysis/lineplots/grid_plot/grid_plot.ipynb
halt_continue_dict = {

    # FC121
    '20221106-21-00-09': {
        'halt_stim_ndxs': [2,3,4,5,6,7, 9, 13,16,18,19],
        'continue_stim_ndxs': [8,10,11,12,14,15,17],
    },
    '20221106-21-23-19':{
        'halt_stim_ndxs': [1, 5, 11, 12,17,20, 27,29],
        'continue_stim_ndxs': [0, 3, 6, 7,8,9,10, 14, 15, 16, 18, 19,22, 23, 26, 28],
    },
[... 163 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/repo/20250915_paper_submission; date -u; python - <<'EOF'
import json
for nb in ['figure_3.ipynb']:
    c=[x for x in json.load(open(nb))['cells'] if x['cell_type']=='code']
    for i,x in enumerate(c):
        if i in (0,1,2,3,4,5,6,7,8,9,10):
            print(f'=== {nb} cell {i}'); print(''.join(x['source'])[:5000])
EOF
```

```
<persisted-output>
Output too large (35.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e450dc86-c0d4-4fd4-a1d5-c51de0d07c87/tool-results/bz8s1kiud.txt

Preview (first 2KB):
Wed Dec  9 21:41:23 UTC 2026
=== figure_3.ipynb cell 0
# imports
import os, sys, importlib, os.path, random, string, copy, time
import matplotlib.pyplot as plt
from datetime import datetime
import numpy as np
import seaborn as sns
import pandas as pd
import scipy.signal
# import pynumdiff

# import custom modules and packages
sys.path.append('../../')
sys.path.append('C:[removed: a home directory path]/code/wb-live/analysis/notebooks/20250915_paper_submission/')
import shared_globals_and_stylization_paper_20250915 as sg
[... 39 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e450dc86-c0d4-4fd4-a1d5-c51de0d07c87/tool-results/bz8s1kiud.txt",
 "offset": 60
}
```

```
60	        trace_deriv[i] = (trace_deriv[i] - np.min(trace_deriv[i], axis=0)) / (
61	            np.max(trace_deriv[i], axis=0) - np.min(trace_deriv[i], axis=0)
62	        )
63	    except Exception as err:
64	        # raise err
65	        if PRINT_WARNINGS: print('plus_minus_one_normalize> warning! no positive samples')
66	
67	    try: 
68	        i = trace_deriv < 0
69	        if np.sum(i) == 1: # corner case where a single sample is < 0, which evaluates to 0/0
70	            raise(Exception('plus_minus_one_normalize: only one sample < 0'))
71	
72	        trace_deriv[i] = trace_deriv[i] * -1
73	        trace_deriv[i] = (trace_deriv[i] - np.min(trace_deriv[i], axis=0)) / (
74	            np.max(trace_deriv[i], axis=0) - np.min(trace_deriv[i], axis=0)
75	        )
76	        trace_deriv[i] = trace_deriv[i] * -1
77	    except Exception as err:
78	        if PRINT_WARNINGS: print('plus_minus_one_normalize> warning! no negative samples')
79	        # raise(err)
[... 800 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/repo/lib; grep -n "def " wbliveDataClass.py | head -100
```

```
32:    def __init__(
81:    def load_dataclass_files(self):
110:    def infill_nans(self):
119:    def overwrite_data_fields_with_metadata(self):
186:    def load_csv_datastruct(self, csv_fname):
226:    def load_wbstruct(self, wbstruct_fname):
272:    def load_metadata(self, metadata_fname):
280:    def load_stimulus_data(self):
456:    def load_traceState(self, tracestate_fname):
462:    def load_wbstruct_added_data(self):
511:    def build_trialstruct(
530:    def filter_trials_by_window(self, trial_onsets, filter_onsets, filter_offsets):
555:    def compute_state_duration_data(
650:    def compute_refn_psth(
732:    def compute_normalized_trace(self, trace, method="none"):
770:    def compute_all_trace_derivs(self, itern=20, alph=0.01, recalculate_deriv=False, smooth_traces=False, smooth_window_size=3, smooth_type='fastsmooth', SAVE_FLAG=False, smooth_args={}):
821:    def store_computed_derivs_in_metadata(self, itern=20, alph=0.01, smooth_traces=False, smooth_window_size=3, smooth_type='fastsmooth', smooth_args={}):
872:    def set_refn_id(self, neuron_ndx, neuron_id, save_flag=False):
940:    def get_refn_ndx(self, neuron_id="AVAL"):
970:    def get_refn_id(self, neuron_ndx):
[... 52 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/repo/lib; sed -n 555,650p wbliveDataClass.py; sed -n 1160,1216p wbliveDataClass.py; sed -n 1246,1370p wbliveDataClass.py; sed -n 1796,1870p wbliveDataClass.py; sed -n 2668,2705p wbliveDataClass.py
```

```
def compute_state_duration_data(
        self, neuron_id, state_name, stim_filter={}, state_duration_minimum=1
    ):

        trial_onsets, trial_offsets = self.get_state_matched_onsets_offsets(
            neuron_id=neuron_id, state_name=state_name
        )

        # get stim onset/offset
        # stim_onsets = self.get_stimulus_onsets(stim_filter=stim_filter)
        stim_param_list = self.get_stim_param_list(stim_filter=stim_filter)

        # get state durations of all states
        fps = np.round(self.get_fps(), decimals=2)

        # initialize holder list
        trial_dict_list = []

        # iterate state instances
        for i in range(len(trial_onsets)):
[... 372 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/repo/lib; sed -n 1216,1246p wbliveDataClass.py; sed -n 1367,1570p wbliveDataClass.py | grep -v "^\s*#" ; sed -n 1651,1705p wbliveDataClass.py
```

```
def get_tracestate_transitions(
        self, neuron_id="AVAL", state_name="fall", transition_type="onset"
    ):

        ts = self.get_refn_tracestate(neuron_id=neuron_id)

        # grab fall epochs onsets, 1-idexed legacy from matlab so add 1
        periods = ts == self.tracestate_names.index(state_name) + 1

        if transition_type == "onset":
            transitions = np.where(
                (periods.astype("int")[:-1] - periods.astype("int")[1:]) == -1
            )[0]
        elif transition_type == "offset":
            transitions = np.where(
                (periods.astype("int")[:-1] - periods.astype("int")[1:]) == 1
            )[0]
        else:
            err = Exception(
                "Error during get_tracestate_transition, transition_type {} not recognized".format(
[... 231 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . dv/bin/activate; python - <<'EOF'
import time,requests
from concurrent.futures import ThreadPoolExecutor
names=['20240626-12-35-05','20240626-13-22-25','20240626-13-55-40','20240626-14-30-55','20240626-15-08-33','20240629-14-14-08','20240629-14-48-32','20240629-17-55-55']
def g(n):
    t=time.time();b=requests.get(f'https://zenodo.org/api/records/17353307/files/{n}.pkl/content').content;return len(b),time.time()-t
t=time.time()
with ThreadPoolExecutor(8) as ex: r=list(ex.map(g,names))
print(r, sum(x[0] for x in r)/1e6, time.time()-t)
EOF
```

```
[(31641891, 14.499579191207886), (48193896, 50.485788106918335), (53189233, 16.880162715911865), (37121969, 60.85157871246338), (40376148, 9.21887469291687), (52272969, 56.20099234580994), (38919234, 24.937169790267944), (41539012, 21.965341567993164)] 343.254352 60.855031967163086
Shell cwd was reset to
```

**Agent**

Zenodo streams at about 5.6 MB/s with 8 threads, so all 95 pickles (4.4 GB) take about 13 minutes. That fits the notebook limit. Writing the helper module now.

**Agent calls Bash**

```bash
mkdir -p entries/dunn-2025; cd $TMPDIR/repo/lib; sed -n 940,1000p wbliveDataClass.py; sed -n 280,300p wbliveDataClass.py; grep -n "stim_param_list\b" wbliveDataClass.py | head; sed -n 770,821p wbliveDataClass.py
```

```
def get_refn_ndx(self, neuron_id="AVAL"):

        # corner case where neuron isn't ID'd, but instead marked with placeholder (NSML or NSMR)
        if neuron_id == "marker":

            # return np.where(self.ID1 == "NSML")[0]
            # return np.where(self.ID1 == "marker")[0]
            raise (Exception("Searching by marker not implemented..."))

        ndx = np.where(self.ID1 == neuron_id)[0]

        # if we found multiple IDs for the same neuron in a rec that's bad
        if len(ndx) > 1:
            logging.warning(
                "Rec {} Neuron ID {} found multiple indexes: {}. Returning first in list.".format(
                    self.fname_root, neuron_id, ndx
                )
            )
            return ndx[0]

[... 126 more lines not kept]
```

**Agent calls TaskUpdate**

```json
{
 "taskId": "1",
 "status": "in_progress"
}
```

```
Updated task #1 status
```

**Agent calls Write**

```json
{
 "file_path": "entries/dunn-2025/dunn.py",
 "content": "\"\"\"Loading and measures for Dunn et al. (2025), Curr Biol, on DANDI:001623 and Zenodo 17353307.\n\nDANDI:001623 holds the raw volumetric GCaMP and NeuroPAL images only (no traces, identities,\ncommand states or stimulation times). The paper's processed recordings (dF/F, NeuroPAL\nidentities, the AVA command states and the stimulation events) are the pickled data-class\nobjects the authors deposited for this paper on Zenodo, record 17353307, one file per\nrecording, named by the same recording id as the dandiset's subjects. They are read here in\nmemory, without the authors' class: the pickle's state is restored onto a plain object.\n\nWhere parameters come from:\n- Frame rate, z size, stimulation frames and the side of the worm near the objective follow the\n  authors' data class (lib/wbliveDataClass.py at commit 98016334: get_fps, get_zsize,\n  get_stim_dataframe, get_worm_side_near_objective, get_state_matched_onsets_offsets), which the\n  claims' criteria cite through the figure notebooks.\n- Command states are the AVA trace state of the AVA neuron on the side near the objective, codes\n  1 to 5 = low, rise, high, fall1 (V), fall2 (D) (tracestate_names in each pickle).\n- Recording lists per strain and the stimulation-target dictionary are from\n  shared_globals_and_stylization_paper_20250915.py at the same commit (claims file, \"Code read\").\n\"\"\"\nimport io\nimport pickle\nimport zlib\nfrom concurrent.futures import ThreadPoolExecutor\n\nimport numpy as np\nimport requests\n\nDANDISET = \"001623\"\nDANDI_VERSION = \"0.251015.0312\"\nZENODO_RECORD = \"17353307\"\nCODE_COMMIT = \"98016334b89ef087bdf39de938dad52a2cc8a47a\"\nSTATE_NAMES = [\"low\", \"rise\", \"high\", \"fall1 (V)\", \"fall2 (D)\"]  # codes 1..5\n\n# Recording lists, shared_globals_and_stylization_paper_20250915.py lines 63 to 78.\nFC121_recs = ['20221106-21-00-09', '20221106-21-23-19', '20221106-21-47-31', '20221215-22-02-55', '20230412-20-15-17', '20230502-20-05-02', '20230502-20-41-23', '20230506-12-56-00', '20230506-13-32-08', '20230506-14-24-57', '20230510-12-53-34', '20230510-13-25-46', '20230909-16-14-25', '20230909-16-48-09', '20230921-17-15-33']\nFC128_recs = ['20230322-21-09-13', '20230322-21-41-10', '20230322-22-12-12', '20230322-22-43-03', '20230510-15-49-47', '20230510-16-36-46', '20230604-15-10-44', '20230604-15-50-12', '20230604-16-22-56', '20230604-17-09-01', '20230903-18-20-19', '20230903-19-07-30', '20230904-15-59-40', '20230909-14-26-56', '20230909-15-40-07']\nFC111_recs = ['20230322-18-57-04', '20230322-20-16-50', '20230506-15-01-45', '20230506-15-33-51', '20220426-11-26-14', '20220426-11-32-18', '20220316-15-34-20', '20220302-11-45-51', '20230903-16-32-28', '20230903-17-18-45', '20230904-15-09-05', '20230904-14-30-52', '20230903-15-10-21']\nFC111_20240628 = ['20220426-11-32-18', '20230317-12-27-51', '20230317-12-51-42', '20230322-18-57-04', '20230322-20-16-50', '20230506-15-01-45', '20230506-15-33-51', '20230903-17-18-45', '20230904-14-30-52', '20230904-15-09-05']\nFC134_recs = ['20240426-22-49-55', '20240426-23-12-40', '20240427-12-43-44', '20240430-20-31-05', '20240430-21-04-44', '20240526-17-36-55', '20240526-18-19-39', '20240526-19-18-14', '20240526-19-51-22']\nFC134_recs_20240801 = ['20240626-12-35-05', '20240626-13-22-25', '20240626-13-55-40', '20240626-14-30-55', '20240626-15-08-33', '20240629-14-14-08', '20240629-14-48-32', '20240629-17-55-55', '20240629-20-22-10', '20240629-20-59-45', '20240714-15-24-26', '20240714-16-04-26', '20240714-17-28-58', '20240724-14-26-00', '20240724-15-07-00', '20240724-15-48-55', '20240724-16-28-26', '20240724-17-40-58']\nFC134_recs_20240829 = ['20240828-14-16-29', '20240828-14-57-38', '20240828-15-51-58', '20240828-16-23-54', '20240828-17-07-39', '20240829-13-00-31', '20240829-13-39-15']\nFC134_recs_IAA = ['20240902-15-36-41', '20240902-16-12-10', '20240902-16-53-12', '20240902-17-33-24', '20240902-18-09-07', '20240902-18-51-10', '20240902-20-11-40', '20240904-14-55-14', '20240904-15-32-57', '20240904-16-13-38', '20240904-16-51-21', '20240904-17-29-27']\nFC134_recs_20240917 = ['20240917-20-18-26', '20240917-20-52-20', '20240917-21-32-57', '20240917-22-37-14']\nFC134_recs_all = FC134_recs + FC134_recs_20240801 + FC134_recs_20240829 + FC134_recs_IAA + FC134_recs_20240917\nFC134_recs_osc_fit_20241103 = ['20240626-13-55-40', '20240626-14-30-55', '20240629-17-55-55', '20240629-20-59-45', '20240714-17-28-58', '20240724-15-07-00', '20240724-16-28-26', '20240828-14-16-29', '20240828-14-57-38', '20240828-15-51-58', '20240828-16-23-54', '20240829-13-39-15', '20240902-15-36-41', '20240902-16-12-10', '20240902-16-53-12', '20240902-17-33-24', '20240902-18-09-07', '20240902-20-11-40', '20240904-14-55-14', '20240904-16-13-38', '20240904-16-51-21', '20240904-17-29-27', '20240917-20-18-26', '20240917-20-52-20', '20240917-21-32-57']\n\n# stim_localization_dict, shared_globals_and_stylization_paper_20250915.py line 635: the target of\n# each stimulation (by its index in the recording) in the FC121 and FC128 recordings.\nSTIM_TARGETS = {\n    '20221106-21-00-09': {'SMDV': [0, 1, 2, 3, 4, 5, 6, 7, 8, 10, 16, 17, 18, 19], 'SMDD': [9, 11, 12, 13, 14, 15]},\n    '20221106-21-23-19': {'SMDV': [0, 1, 4, 5, 10, 11, 12, 13, 14, 15, 16, 17, 22, 23, 24, 25, 26, 27, 28, 29], 'RIV': [2, 3], 'SMDD': [6, 7, 8, 9, 18, 19, 20, 21]},\n    '20221106-21-47-31': {'SMDV': [0, 1, 2, 3, 4, 5, 6, 15, 16, 17, 18, 19, 20], 'SMDD': [7, 8, 9, 10, 11, 12, 13, 14, 21, 22, 23]},\n    '20221215-22-02-55': {'SMDV': [0, 4, 7], 'SMDD': [1, 5], 'RIV': [2], 'wf': [3, 8, 9], '': [6]},\n    '20230412-20-15-17': {'wf': [0, 1], 'SMDV': [2, 3, 10, 11, 12, 13, 14, 15, 22, 23, 26, 27], 'SMDD': [4, 5, 6, 7, 8, 9, 16, 17, 18, 19, 20, 21, 24, 25, 28, 29]},\n    '20230502-20-05-02': {'wf': [0, 1], 'SMDV': [2, 3, 4, 5, 6, 7], 'SMDD': [8, 9, 10]},\n    '20230502-20-41-23': {'wf': [0], 'SMDV': [1, 2, 3, 7, 8], 'SMDD': [4, 5, 6, 9, 10]},\n    '20230506-12-56-00': {'wf': [0], 'SMDV': [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14]},\n    '20230506-13-32-08': {'wf': [0], 'SMDV': [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14]},\n    '20230506-14-24-57': {'wf': [0], 'SMDV': [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14]},\n    '20230510-12-53-34': {'SMDV': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]},\n    '20230510-13-25-46': {'SMDV': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13]},\n    '20230909-16-14-25': {'wf': [1], 'SMDV': [0, 11], 'SMDD': [5, 6, 12, 14], 'RIV': [2, 3, 4, 7, 8, 9, 10, 13, 15, 16]},\n    '20230909-16-48-09': {'wf': [], 'SMDV': [0, 3, 8, 13], 'SMDD': [6, 7, 9, 10, 16], 'RIV': [1, 2, 4, 5, 11, 12, 14, 15]},\n    '20230921-17-15-33': {'wf': [1], 'SMDV': [0], 'SMDD': [], 'RIV': [2, 3, 4, 5, 6]},\n    '20230322-21-09-13': {'wf': [0, 17, 28], 'nrD': [1, 2, 3, 4, 5, 11, 12, 13, 23, 24, 25, 26, 27], 'nrV': [6, 7, 8, 9, 10, 14, 15, 16, 18, 19, 20, 21, 22]},\n    '20230322-21-41-10': {'wf': [0, 1, 11], 'nrD': [2, 3, 4, 15, 16, 17, 18, 19, 20, 21, 22, 23], 'nrV': [5, 6, 7, 8, 9, 10, 12, 13, 14, 24, 25, 26, 27]},\n    '20230322-22-12-12': {'nrD': [0, 1, 2, 3, 5, 6, 7, 17, 18, 19, 20, 21, 22, 28, 29], 'wf': [4], 'nrV': [8, 9, 10, 11, 12, 13, 14, 15, 16, 23, 24, 25, 26, 27]},\n    '20230322-22-43-03': {'nrD': [0, 1, 7, 8, 9, 10, 18, 19, 20, 21, 22, 23, 24, 31, 32, 33, 34, 35, 36], 'wf': [2, 11, 37], 'nrV': [3, 4, 5, 6, 12, 13, 14, 15, 16, 17, 25, 26, 27, 28, 29, 30]},\n    '20230510-15-49-47': {'wf': [0, 4], 'nrD': [1], 'nrV': [2, 3, 5, 6, 7, 8, 9]},\n    '20230510-16-36-46': {'nrV': [0, 1, 2, 3, 4, 5]},\n    '20230604-15-10-44': {'nrD': list(range(20))},\n    '20230604-15-50-12': {'nrD': list(range(23))},\n    '20230604-16-22-56': {'nrD': [0, 1, 2, 3, 4, 5, 6, 7, 8, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21], 'nrV': [9, 10, 11]},\n    '20230604-17-09-01': {'nrD': list(range(18)), 'nrV': [18, 19, 20, 21]},\n    '20230903-18-20-19': {'wf': [], 'nrD': list(range(10)), 'nrV': []},\n    '20230903-19-07-30': {'wf': [], 'nrD': [0, 1, 2, 4, 5, 6, 7, 8, 9, 10], 'nrV': [3]},\n    '20230904-15-59-40': {'wf': [], 'nrD': list(range(15)), 'nrV': []},\n    '20230909-14-26-56': {'wf': [7], 'nrD': [0, 1, 2, 3, 4, 5, 6, 8, 9, 19, 20, 21], 'nrV': [10, 11, 12, 13, 14, 15, 16, 17, 18]},\n    '20230909-15-40-07': {'wf': [], 'nrD': [0, 1, 2, 5, 6, 7, 8, 9, 10, 11, 12, 13], 'nrV': [3], 'SMDV': [4]},\n}\n\n\ndef strain_of(rec):\n    \"\"\"Strain by the code's recording lists.\"\"\"\n    for name, lst in [('FC121', FC121_recs), ('FC128', FC128_recs), ('FC134', FC134_recs_all),\n                      ('FC111', FC111_recs + FC111_20240628)]:\n        if rec in lst:\n            return name\n    return None\n\n\ndef stim_target(rec, ndx):\n    for tgt, lst in STIM_TARGETS.get(rec, {}).items():\n        if ndx in lst:\n            return tgt\n    return None\n\n\ndef seed(paper_claim, k=0):\n    \"\"\"Seed of a claim's generator (protocol, author step 3).\"\"\"\n    return zlib.crc32(paper_claim.encode()) + k\n\n\nclass _State:\n    def __setstate__(self, s):\n        self.__dict__.update(s)\n\n\nclass _Unpickler(pickle.Unpickler):\n    def find_class(self, mod, name):\n        if mod == 'wbliveDataClass':\n            return type(name, (_State,), {})\n        return super().find_class(mod, name)\n\n\ndef zenodo_files():\n    r = requests.get(f\"https://zenodo.org/api/records/{ZENODO_RECORD}\", timeout=60)\n    r.raise_for_status()\n    return {f['key']: f for f in r.json()['files']}\n\n\ndef _fetch(rec):\n    url = f\"https://zenodo.org/api/records/{ZENODO_RECORD}/files/{rec}.pkl/content\"\n    for attempt in range(4):\n        try:\n            r = requests.get(url, timeout=600)\n            r.raise_for_status()\n            return r.content\n        except requests.RequestException:\n            if attempt == 3:\n                raise\n\n\ndef side_near_objective(md):\n    \"\"\"get_worm_side_near_objective: from nose and VNC orientation; default L.\"\"\"\n    ga = md.get('gooey_args', {})\n    nose, vnc = ga.get('nose_orientation', 'other'), ga.get('vnc_orientation', 'other')\n    return {('right', 'up'): 'L', ('right', 'down'): 'R', ('left', 'up'): 'R',\n            ('left', 'down'): 'L'}.get((nose, vnc), 'L')\n\n\ndef slim(o):\n    \"\"\"Reduce a data-class object to what the analyses use.\"\"\"\n    md = o.md\n    T = o.dff.shape[0]\n    zsize = int(md['gooey_args']['zsize']) if 'zsize' in md.get('gooey_args', {}) else 10\n    fps = T / md['frame_time_list'][-1]\n    ids = [i if isinstance(i, str) and i not in ('', 'marker') else None for i in o.ID1]\n    side = side_near_objective(md)\n    ava_id = 'AVA' + side\n    ava_ndx = ids.index(ava_id) if ava_id in ids else -1\n    has_states = 'tracestate' in md.get('postprocessing', {}) or o.quant_method != 'gcamp-extractor'\n    states = (np.asarray(o.tracestates[:, ava_ndx]).astype(int)\n              if ava_ndx >= 0 and has_states and o.tracestates is not None else None)\n    stims = []\n    for k, sp in enumerate(o.stim_param_list or []):\n        if 'event' not in sp:\n            etype = 'widefield'\n        else:\n            et = sp['event']['event_type']\n            etype = 'widefield' if et == 'full-field-button' else 'localized'\n        if sp['stim_off'] / zsize > len(o.timevec):  # get_stim_param_list drops these\n            continue\n        stims.append(dict(ndx=k, on=sp['stim_on'] // zsize, off=sp['stim_off'] // zsize,\n                          etype=etype, raw_on=sp['stim_on']))\n    return dict(rec=o.fname_root, T=T, fps=fps, zsize=zsize, ids=ids, side=side,\n                dff=np.asarray(o.dff, dtype=np.float64),\n                derivs=(np.asarray(o.derivs, dtype=np.float64) if o.derivs is not None else None),\n                states=states, stims=stims, notes=md.get('gooey_args', {}).get('experimental_notes'),\n                quant_method=o.quant_method, n_stim_md=len(md.get('stim_metadata', {}).get('stim_on_list', [])))\n\n\ndef load_one(rec):\n    o = _Unpickler(io.BytesIO(_fetch(rec))).load()\n    return slim(o)\n\n\ndef load_all(recs, workers=8):\n    with ThreadPoolExecutor(workers) as ex:\n        return {d['rec']: d for d in ex.map(load_one, recs)}\n\n\ndef onsets_offsets(states, code):\n    \"\"\"get_state_matched_onsets_offsets: onset = first frame of a run of `code`, offset = first\n    frame after it; a run open at either end is dropped.\"\"\"\n    p = (states == code).astype(int)\n    on = np.where(np.diff(p) == 1)[0] + 1\n    off = np.where(np.diff(p) == -1)[0] + 1\n    if len(on) == 0 or len(off) == 0:\n        return np.array([], int), np.array([], int)\n    if off[0] < on[0]:\n        off = off[1:]\n    if len(off) and len(on) and off[-1] < on[-1]:\n        on = on[:-1]\n    n = min(len(on), len(off))\n    return on[:n], off[:n]\n\n\ndef rev_epochs(states):\n    \"\"\"REV epochs: a run of rise (2) and/or high (3) frames. Returns (onset, offset, next state code).\"\"\"\n    rev = np.isin(states, [2, 3]).astype(int)\n    on = np.where(np.diff(rev) == 1)[0] + 1\n    off = np.where(np.diff(rev) == -1)[0] + 1\n    out = []\n    for a in on:\n        b = off[off > a]\n        if len(b) == 0:\n            continue\n        b = b[0]\n        prev = states[a - 1]\n        nxt = states[b] if b < len(states) else None\n        out.append((a, b, prev, nxt))\n    return out\n"
}
```

```
File created successfully at: entries/dunn-2025/dunn.py (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd $TMPDIR; . dv/bin/activate; cp ~/work/encore-registry/encore-registry/entries/dunn-2025/dunn.py . 2>/dev/null || cp entries/dunn-2025/dunn.py .; python - <<'EOF'
import time,pickle,resource,json
import dunn
recs=sorted(r['path'].split('/')[0][4:] for r in json.load(open('assets.json'))['results'])
t=time.time()
D=dunn.load_all(recs)
print(len(D), time.time()-t, resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,'GB')
pickle.dump(D,open('cache.pkl','wb'))
EOF
date -u
```

```
95 582.3350157737732 1.025088 GB
Wed Dec  9 21:53:35 UTC 2026
Shell cwd was reset to
```

**Agent**

All 95 recordings loaded in 9.7 minutes with 1 GB peak memory. Now checking strains, durations, neuron counts and duplicates.

**Agent calls Bash**

```bash
cd $TMPDIR; . dv/bin/activate; python - <<'EOF'
import pickle,numpy as np,json,collections,hashlib
import dunn
D=pickle.load(open('cache.pkl','rb'))
sv={x['path'].split('/')[0][4:]:x for x in json.load(open('survey.json'))}
rows=[]
for r,d in sorted(D.items()):
    s=sv[r]['shapes']['CalciumImageSeries/data']; dim=sv[r]['ci_keys']['dimension']
    st=d['states']
    nlab=sum(i is not None for i in d['ids'])
    print(r,dunn.strain_of(r),d['notes'],d['T'],round(d['fps'],3),d['zsize'],round(d['T']/d['fps']/60,1),'N',d['dff'].shape[1],nlab,'st',None if st is None else np.unique(st).tolist(),'stims',len(d['stims']),d['n_stim_md'],'| dandi',s,dim, 'dandi planes',s[0]*s[3],'pkl planes',d['T']*d['zsize'], d['derivs'] is not None)
# duplicates
h=collections.defaultdict(list)
for r,d in D.items(): h[hashlib.md5(np.round(d['dff'][:200,:5],6).tobytes()).hexdigest()].append(r)
print([v for v in h.values() if len(v)>1])
EOF
```

```
20220302-11-45-51 FC111 None 3000 3.285 12 15.2 N 137 0 st None stims 0 0 | dandi [3000, 1000, 240, 12] [1000  240   12] dandi planes 36000 pkl planes 36000 False
20220316-15-34-20 FC111 None 3000 3.285 12 15.2 N 123 0 st None stims 0 0 | dandi [3000, 1000, 240, 12] [1000  240   12] dandi planes 36000 pkl planes 36000 False
20220426-11-26-14 FC111 None 3000 3.285 12 15.2 N 121 21 st None stims 0 0 | dandi [3000, 1000, 240, 12] [1000  240   12] dandi planes 36000 pkl planes 36000 False
20220426-11-32-18 FC111 None 3000 3.285 12 15.2 N 140 32 st [1, 2, 3, 4, 5] stims 0 0 | dandi [3000, 1000, 240, 12] [1000  240   12] dandi planes 36000 pkl planes 36000 True
20221106-21-00-09 FC121 FC114 this ones actually prepped yesterday 1000 1.042 12 16.0 N 84 22 st [1, 2, 3, 4] stims 20 20 | dandi [1000, 1000, 240, 12] [1000  240   12] dandi planes 12000 pkl planes 12000 False
20221106-21-23-19 FC121 FC114 this ones actually prepped yesterday 1000 1.042 12 16.0 N 77 30 st [1, 2, 3, 4] stims 30 30 | dandi [1000, 1000, 240, 12] [1000  240   12] dandi planes 12000 pkl planes 12000 False
20221106-21-47-31 FC121 FC114 this ones actually prepped yesterday 1000 1.042 12 16.0 N 71 33 st [1, 2, 3, 4] stims 24 24 | dandi [1000, 1000, 240, 12] [1000  240   12] dandi planes 12000 pkl planes 12000 False
20221215-22-02-55 FC121 fingers crossed... 1000 1.042 12 16.0 N 107 11 st [1, 2, 3, 4] stims 10 10 | dandi [1000, 1000, 240, 12] [1000  240   12] dandi planes 12000 pkl planes 12000 False
20230317-12-27-51 FC111 no atr 1000 1.042 12 16.0 N 136 5 st [1, 2, 3, 4] stims 8 8 | dandi [1000, 1000, 240, 12] [1000  240   12] dandi planes 12000 pkl planes 12000 True
20230317-12-51-42 FC111 no atr 1000 1.042 12 16.0 N 123 5 st [1, 2, 3, 4, 5] stims 4 4 | dandi [1000, 1000, 240, 12] [1000  240   12] dandi planes 12000 pkl planes 12000 True
20230322-18-57-04 FC111 worms picked about 24 hrs ago 1500 1.042 12 24.0 N 118 25 st [1, 2, 3, 4, 5] stims 0 0 | dandi [1500, 1000, 240, 12] [1000  240   12] dandi plan
[... 86 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . dv/bin/activate; uv pip install -q fsspec aiohttp 2>&1|tail -1; python - <<'EOF'
import fsspec,zipfile
f=fsspec.open('https://zenodo.org/api/records/17353307/files/intermediate_datafiles.zip/content',block_size=2**20).open()
z=zipfile.ZipFile(f)
for i in z.infolist(): print(i.filename,i.file_size)
EOF
```

```
20241215_sine_fits_all_fastsmooth.csv 151967481
20250131_all_sine_fits_fastsmooth_rescaled.csv 240924797
20250328_hco_t.npy.gz 10680125
20250328_hco_y.npy.gz 337700576
20250328_hco_y_k0.npy.gz 267624062
embedding_accuracy.csv 1880
20241108_rev_code_labeling.csv 6548
20241129_rev_df_fastsmooth.csv 7577701
Shell cwd was reset to
```

**Agent**

No freely crawling recordings anywhere. The zip lacks the `20241203_rev_df_butterlp.csv` and `20250201_projections_df.csv` tables that the code reads. Now reading the Methods passages I need.

**Agent calls Bash**

```bash
cd paper; wc -c *.txt; grep -n -i "^\(Evaluating\|Neural time series\|Correlation to linear\|Proj(command)\|Sinusoid\|Linear predictive\|Identification of neuron\|Fictive\|Quantification and\|Dual half\|Model\)" 10.1016-j.cub.2025.10.018.txt | head -40
```

```
83103 10.1016-j.cub.2025.10.018.txt
149:Fictive behavioral decoding of whole-brain recordings was performed as previously described. 22
560:proj(command)
```

**Agent calls Bash**

```bash
cd paper; grep -n -i "evaluating the effect\|derivatives and embeddings\|correlation to linear\|ramping\|exponential\|computational control\|tetramisole\|Kolmogorov\|KS test" 10.1016-j.cub.2025.10.018.txt | head -40
```

```
83:We fit an exponential to the command state projection during REV ( Figure 5K , Figure S6B ) and found that the time constant of command state projection ramping is correlated with reversal duration, the timescale over which the memory must be maintained, suggesting that the command complex may function as a reliable time reference. The decay in activity of positive loading neurons such as the mechanosensory neuron OLQ, the oxygen sensing neuron URX, the interneuron AIB or the ramping of neurons with negative loading such as RME, could potentially function as behavioral timers in conjunction with other sensory or motor roles previously proposed ( Figure S6B ). 38 , 39 , 40 Command state complex neurons OLQV and RME, and URX, individually show high accuracy for predicting immediate reversal terminations, i.e. immediate TURN initiations ( Figure 5I ), suggesting they may play a role in integration of dynamics exhibited by the two complexes. Notably, AVA, the command state complex neuron that signals body motor neurons to execute sinusoidal reversal crawling motor patterns, was not strongly predictive of the reversal termination, substantiating its role as a command state output gate rather than a lone driver of the decision to initiate reversals. 22
85:Focusing next on stimulations that elicited a TURN by terminating REV, we found that the activity level of the headswing projection, as well as the activity of individual neurons with high headswing loadings, was predictive of the TURN direction ( Figure 5M ). Using our decoding framework, we were unable to find neurons whose static, monotonic, or differential activity levels were predictive of turn identity. We suspect the non-monotonic time course of predictivity is a consequence of oscillatory dynamics in these neurons; the headswing projection captures both DOR and VEN depolarizations, whereas individual headswing complex neurons display strongly turn-direction-dependent differential activity only during half of t
[... 23 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper; sed -n 147,172p 10.1016-j.cub.2025.10.018.txt; sed -n 180,200p 10.1016-j.cub.2025.10.018.txt | cut -c1-1500
```

```
For experiments involving optogenetics, care was taken to reduce activation of the optogenetic channel via illumination for measuring GCaMP fluorescence. About 24 hours prior to imaging, 80ul of 1uM ATR in M9 was added to the bacterial lawn of L4s. Worms were then placed in foil at 20 C until imaging. During an imaging session, worms were partially covered if not being immediately prepared for an experiment. Worms were imaged at roughly 70–140 uW/mm 2 (measured at sample plane) of light at the sample, for 20–30 ms exposures within an 80 ms duty cycle – 20–30 ms of light exposure and 50–60 ms of blank time. Optogenetic illumination was performed using a digital micromirror device (Mightex Polygon P1000) combined with an LDI-7 laser combiner (89North)) at 640 nm, powered to 10–20% of maximum laser intensity. Illumination was performed in widefield for worms with optogenetic construct expressed under a single-neuron promoter, and localized to 5×5 um for selective single-neuron illumination of optogenetic constructs driven by multi-neuronal promoters.

Fictive behavioral decoding of whole-brain recordings was performed as previously described. 22

## Identification of neuron identities

In each recording, we detected 45–140 neurons. The strains used for experiments here express the NeuroPAL genetic cassette, 48 which uses a genetically defined combination of 4 fluorophores with various neuronal expression patterns to discriminate neurons based on multi-color reporter expression. Neurons were identified by assessing their NeuroPAL colors, anatomical position, relationship to surrounding neurons, and their activity patterns, as established by community-sourced datasets. 49 Neuron labels were assigned by hand. In many cases ambiguity still existed, so here we opted for a conservative approach and chose not to ID neurons which could not be identified beyond reasonable doubt. In some cases, ambiguous identities are denoted in parentheses.

## QUANTIFICATION AND STATISTICAL A
[... 37 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/repo/20250915_paper_submission; python - <<'EOF'
import json
def show(nb,idx,n=4000):
    c=[x for x in json.load(open(nb))['cells'] if x['cell_type']=='code']
    for i in idx: print(f'=== {nb} cell {i}'); print(''.join(c[i]['source'])[:n])
show('figure_supplemental.ipynb',[4],5000)
show('figure_5.ipynb',[3],6000)
EOF
```

```
=== figure_supplemental.ipynb cell 4
# fig: unstimulated turn bias vs binomial computational control
# iterate recordings
recs_to_analyze = list(state_df['fname_root'].unique())

turn_dict_list = []
for rec in recs_to_analyze:
    view = state_df.copy()
    view = view[view['fname_root'] == rec]
    dc = rec_data[rec]
    total_turns = len(view)
    num_v_turns = len(view[view['state_abbrev'] == 'V'])
    num_d_turns = len(view[view['state_abbrev'] == 'D'])
    turns_per_minute = np.round((total_turns / dc.timevec[-1]) * 60, decimals=2)
    v_turns_per_minute = np.round((num_v_turns / dc.timevec[-1]) * 60, decimals=2)
    d_turns_per_minute = np.round((num_d_turns / dc.timevec[-1]) * 60, decimals=2)
    # avg_preceding_rev_dur_s = view['preceding_rev_dur_s'].mean().round(2)

    # calculate ratio for trials without stim in preceding high state
    view = view[view['stim_in_preceding_high_state'] != True]
[... 236 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/repo/20250915_paper_submission; python - <<'EOF'
import json
def show(nb,idx,a=0,n=4000):
    c=[x for x in json.load(open(nb))['cells'] if x['cell_type']=='code']
    for i in idx: print(f'=== {nb} cell {i}'); print(''.join(c[i]['source'])[a:a+n])
show('figure_5.ipynb',[3],6000,3000)
show('figure_supplemental.ipynb',[0,1,2,3],0,2500)
EOF
```

```
=== figure_5.ipynb cell 3
al_ends = min(np.argwhere(tracestate[stim_on:] == 5).tolist() + np.argwhere(tracestate[stim_on:] == 4).tolist())[0]

            # trial code unique identifier for each stim in each rec, for iterating
            trial_code = hash('{}{}'.format(dc.fname_root, stim_ndx))

            # iterate frames after reversal onset, adapted from psth plotting code
            # for t in range(window_size):
            stim_effect_list.append({
                'fname_root': dc.fname_root,
                'stim_ndx': stim_ndx,
                'stim_on': stim_on,
                'stim_localization_label': sg.get_stim_localization_label(dc.fname_root, stim_ndx=stim_ndx),
                'stim_response_label': stim_response_label,
                'trial_num': trial_num,
                'rise_start': rise_start,
                'f_since_rise_at_stim': frames_since_rise_at_stim,
                'reversal_duration_frames': reversal_duration_frames,
                'f_after_stim_reversal_ends': f_after_stim_reversal_ends,
                't_since_rise_at_stim': frames_since_rise_at_stim / fps,
[... 188 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/repo; grep -n "def pca_wrapper" -A 120 lib/useful_scripts/analysis_utils.py | grep -v "^\S*-\s*#" | head -150
```

```
65:def pca_wrapper(
66-    dc,
67-    n_components=6,
68-    datasource="derivs",
69-    xstart=None,
70-    xend=None,
71-    normalize="none",
72-    smooth_traces=False,
73-    smooth_window_size=3,
74-    trace_dynr_filter=None,
75-    FLIP_PCS=True,
76-    PCA_ON_STATE_ENUM=None,
77-    DETREND=True,
78-    deriv_type='spectraldiff',
79-    deriv_ops={},
80-    smooth_type='fastsmooth',
81-    smooth_args={},
82-    precompute_derivs=False,
83-    USE_STANDARD_SCALER=True,
84-    RETURN_TRACE_ARRAY=False,
[... 75 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/repo/20250915_paper_submission; python - <<'EOF'
import json
c=[x for x in json.load(open('figure_3.ipynb'))['cells'] if x['cell_type']=='code']
s=''.join(c[4]['source']); print(s[5000:8000])
s=''.join(c[3]['source']); print(s[4000:7000])
EOF
```

```
_label("AWA $\Delta F/F$", fontsize=12)

# add stim duration span on top
ylims = ax.get_ylim()
patch_size = 2
rect1 = plt.Rectangle((-tstart*fps_interp, ylims[1]), stim_dur_s * fps_interp, ylims[1] - patch_size, color=sg.AWA_stim_color, alpha=1, lw=0)
ax.axvline(-tstart*fps_interp, color=sg.AWA_stim_color, linestyle=':', lw=1, alpha=0.5)
ax.axvline(-tstart*fps_interp + stim_dur_s * fps_interp, color=sg.AWA_stim_color, linestyle=':', lw=1, alpha=0.5)

# add patches
ax.add_patch(rect1)
ax.set_ylim(ylims[0], ylims[1] - patch_size)

# turn off y axis
ax.set_yticks([])

# paired ttest samples before stim onset and at stim offset
baseline_slice = slice(np.where(t_relative_interp < 0)[0][0], np.where(t_relative_interp > 0)[0][0])
stim_slice = slice(np.where(t_relative_interp < stim_dur_s-(fps_interp*stim_dur_sem))[0][0], np.where(t_relative_interp > stim_dur_s+(fps_interp*stim_dur_sem))[0][0])
x1 = trial_array[:,baseline_slice].mean(axis=1)
[... 55 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/repo; sed -n 1,60p lib/thirdparty/fastsmooth.py | head -60; grep -n "plusminusone" -A 25 lib/wbliveDataClass.py | head -40
```

```
#########################################################
#                                                       #
# Python translation by Raymond L. Dunn, 2019           #
# Foundations of Cognition laboratory, UC San Francisco #
# [removed: an e-mail address]                                  #
#                                                       #
#########################################################

"""
function SmoothY=fastsmooth(Y,w,type,ends)
% fastsmooth(Y,w,type,ends) smooths vector Y with smooth 
%  of width w. Version 3.0, October 2016.
% The argument "type" determines the smooth type:
%   If type=1, rectangular (sliding-average or boxcar) 
%   If type=2, triangular (2 passes of sliding-average)
%   If type=3, pseudo-Gaussian (3 passes of sliding-average)
%   If type=4, pseudo-Gaussian (4 passes of same sliding-average)
%   If type=5, multiple-width (4 passes of different sliding-average)
% The argument "ends" controls how the "ends" of the signal 
% (the first w/2 points and the last w/2 points) are handled.
[... 67 more lines not kept]
```

**Agent**

Adding the shared measures to the helper.

**Agent calls Bash**

```bash
cat >> entries/dunn-2025/dunn.py <<'EOF'


# ---------------------------------------------------------------------------------------------
# Measures

def box(x, w, axis=0):
    """Sliding-average smoothing of width w frames with shrinking windows at the ends (fastsmooth
    type 1, ends=1, in the authors' lib/thirdparty/fastsmooth.py; scipy's nearest-edge box filter
    is used as a standard equivalent, a detail that cannot change a result)."""
    from scipy.ndimage import uniform_filter1d
    w = max(int(w), 1)
    return uniform_filter1d(np.asarray(x, float), size=w, axis=axis, mode='nearest')


def command_projection(d, reading='a', smooth_s=5.0):
    """Command state projection of fig2c-command-projection.

    PCA as analysis_utils.pca_wrapper does it: per-neuron TV-regularized derivatives (the
    pickles' precomputed `derivs`), box-smoothed over `smooth_s` seconds (claim criterion),
    linearly detrended, standard-scaled (USE_STANDARD_SCALER=True by default in pca_wrapper),
    first component. Sign set so that the AVA loading (side near the objective, else either AVA)
    is positive. Reading (a): cumulative sum of the PC1 projection of the derivatives (Kato et al.
    2015). Reading (b): PC1 of the detrended, smoothed dF/F, standard-scaled.
    Returns (projection, loadings) or (None, None) when there is no AVA or no derivatives."""
    from scipy.signal import detrend
    from sklearn.decomposition import PCA
    from sklearn.preprocessing import StandardScaler
    ids = d['ids']
    ava = [i for i, n in enumerate(ids) if n in ('AVA' + d['side'],)] or \
          [i for i, n in enumerate(ids) if n in ('AVAL', 'AVAR')]
    if not ava:
        return None, None
    w = int(round(smooth_s * round(d['fps'], 2)))
    if reading == 'a':
        if d['derivs'] is None:
            return None, None
        X = box(d['derivs'], w)
    else:
        X = box(d['dff'], w)
    X = detrend(X, axis=0)
    X = StandardScaler().fit_transform(X)
    pca = PCA(n_components=1).fit(X)
    load = pca.components_[0].copy()
    proj = X @ load
    if load[ava[0]] < 0:
        load, proj = -load, -proj
    if reading == 'a':
        proj = np.cumsum(proj)
    return proj, load


def minmax(x):
    x = np.asarray(x, float)
    return (x - x.min()) / (x.max() - x.min())


def turn_table(d):
    """One row per turn (fall1 (V) or fall2 (D) run), as figure_supplemental.ipynb cell 2 builds
    it: whether a stimulation began in the preceding high state (fall onset equal to a high
    offset; stim onset within [high onset, high offset])."""
    st = d['states']
    if st is None:
        return []
    hon, hoff = onsets_offsets(st, 3)
    stim_on = [s['on'] for s in d['stims']]
    rows = []
    for code, lab in ((4, 'V'), (5, 'D')):
        on, off = onsets_offsets(st, code)
        for a in on:
            k = np.where(hoff == a)[0]
            stim_high = False
            if len(k):
                h0, h1 = hon[k[0]], hoff[k[0]]
                stim_high = any(h0 <= s <= h1 for s in stim_on)
            rows.append(dict(rec=d['rec'], onset=int(a), turn=lab, stim_in_high=stim_high))
    return rows


def shifted_control(durations, times):
    """Computational control of the Methods (Evaluating the effect of neuron stimulation on global
    state transition) as figure_3.ipynb cell 7 and figure_5.ipynb cell 3 code it: for each
    stimulation at time t into its state, every control state duration >= t, minus t, pooled."""
    durations = np.asarray(durations, float)
    out = [durations[durations >= t] - t for t in times]
    return np.concatenate(out) if out else np.array([])


def state_durations(d, code, min_s=1.0):
    """compute_state_duration_data: durations (s) of complete runs of a state, longer than 1 s."""
    fps = round(d['fps'], 2)
    on, off = onsets_offsets(d['states'], code)
    dur = (off - on) / fps
    return on, off, dur, dur > min_s


def rev_durations_rise_high(d):
    """figure_5.ipynb cell 3: reversals as a 'high' run preceded by a 'rise' run (both > 1 s),
    duration = rise + high, in seconds (frames / unrounded fps)."""
    st = d['states']
    ron, roff, rdur, rok = state_durations(d, 2)
    hon, hoff, hdur, hok = state_durations(d, 3)
    out = []
    for i in np.where(hok)[0]:
        j = np.where((roff == hon[i]) & rok)[0]
        if len(j):
            j = j[0]
            out.append(dict(rise_on=int(ron[j]), high_on=int(hon[i]), high_off=int(hoff[i]),
                            dur_s=((roff[j] - ron[j]) + (hoff[i] - hon[i])) / d['fps']))
    return out
EOF
cp entries/dunn-2025/dunn.py $TMPDIR/
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
cd $TMPDIR; . dv/bin/activate; cat > dev1.py <<'EOF'
import pickle,numpy as np,itertools,scipy.stats as ss
import dunn
D=pickle.load(open('cache.pkl','rb'))
# awa sample
def seqs(st):
    runs=[k for k,_ in itertools.groupby(st)]
    n=0
    for i in range(len(runs)-3):
        if runs[i]==1 and runs[i+1]==2 and runs[i+2]==3 and runs[i+3] in (4,5): n+=1
    return n
fc=[r for r in dunn.FC134_recs_all]
dur=np.array([D[r]['T']/D[r]['fps']/60 for r in fc]); sq=np.array([seqs(D[r]['states']) for r in fc])
print('FC134',len(fc),'dur',dur.min(),dur.max(),np.mean((dur>=14.4)&(dur<=26.4)))
print('seq',sq.min(),sq.max(),np.mean((sq>=9)&(sq<=33)), sorted(sq))
nn=np.array([D[r]['dff'].shape[1] for r in D]); print('neurons',nn.min(),nn.max(),np.mean((nn>=40.5)&(nn<=154)))
# S1
rows=[]
for r,d in D.items():
    if dunn.strain_of(r) in ('FC111','FC128','FC134'): rows+=dunn.turn_table(d)
import pandas as pd
t=pd.DataFrame(rows); print(len(t), t.rec.nunique(), t.turn.value_counts().to_dict())
g=t[~t.stim_in_high].groupby('rec').turn.agg(n='size',v=lambda x:(x=='V').sum())
g=g[g.n>2]; print('S1B worms',len(g),'turns',g.n.sum(),'V',g.v.sum())
p=g.v.sum()/g.n.sum(); print('binom',ss.binomtest(int(t.turn.eq('V').sum()),len(t),0.5).pvalue, p)
tab=np.c_[g.v,g.n-g.v]; print('chi2',ss.chi2_contingency(tab)[:3])
rng=np.random.default_rng(dunn.seed('dunn-2025/figs1-ventral-turn-bias'))
obs=np.var(g.v/g.n)
sim=np.array([np.var(rng.binomial(g.n.values,p)/g.n.values) for _ in range(1000)])
print('var',obs,np.percentile(sim,95),np.mean(sim>=obs))
EOF
python dev1.py
```

```
FC134 50 dur 15.999433333333334 23.999636666666667 1.0
seq 7 38 0.86 [np.int64(7), np.int64(8), np.int64(8), np.int64(8), np.int64(8), np.int64(8), np.int64(9), np.int64(10), np.int64(10), np.int64(11), np.int64(11), np.int64(12), np.int64(12), np.int64(12), np.int64(12), np.int64(12), np.int64(13), np.int64(13), np.int64(13), np.int64(13), np.int64(14), np.int64(14), np.int64(15), np.int64(15), np.int64(15), np.int64(15), np.int64(15), np.int64(16), np.int64(16), np.int64(16), np.int64(17), np.int64(17), np.int64(18), np.int64(18), np.int64(19), np.int64(19), np.int64(20), np.int64(21), np.int64(21), np.int64(21), np.int64(22), np.int64(22), np.int64(22), np.int64(22), np.int64(24), np.int64(25), np.int64(25), np.int64(25), np.int64(28), np.int64(38)]
neurons 45 140 1.0
1312 77 {'V': 866, 'D': 446}
S1B worms 71 turns 1101 V 716
binom 1.8344061823119643e-31 0.6503178928247049
chi2 (np.float64(272.13516004178376), np.float64(1.2810963216746508e-25), 70)
var 0.06553063091450968 0.024803337188145036 0.0
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; . dv/bin/activate; cat > dev2.py <<'EOF'
import pickle,numpy as np,scipy.stats as ss,collections,time
from scipy.signal import detrend
import dunn
D=pickle.load(open('cache.pkl','rb'))
recs=dunn.FC111_20240628+dunn.FC134_recs_osc_fit_20241103+dunn.FC128_recs
print(len(recs),len(set(recs)))
t0=time.time()
res={}
for rd in 'ab':
    ok=0;n=0;cls=collections.defaultdict(list)
    for r in recs:
        d=D[r]; proj,load=dunn.command_projection(d,rd)
        if proj is None: print('skip',r,rd); continue
        st=d['states']; rev=np.isin(st,[2,3]); fwd=st==1
        u=ss.mannwhitneyu(proj[rev],proj[fwd],alternative='two-sided')
        n+=1; ok+= (u.pvalue<0.05 and np.median(proj[rev])>np.median(proj[fwd]))
        # 2d correlations
        w=int(round(5*round(d['fps'],2)))
        P=dunn.minmax(detrend(proj))
        for i,nm in enumerate(d['ids']):
            if nm is None: continue
            x=dunn.minmax(detrend(dunn.box(d['dff'][:,i],w)))
            rr=np.corrcoef(x,P)[0,1]
            fam=nm[:-1] if nm[-1] in 'LR' and len(nm)>2 else nm
            fam=fam.replace('?','')
            cls[fam].append(rr)
    m={k:np.mean(v) for k,v in cls.items()}
    m={k:v for k,v in m.items() if abs(v)>=0.1}
    top=sorted(m,key=lambda k:-abs(m[k]))
    print(rd,'recs',n,'sep',ok, 'n>0.77',sum(abs(v)>0.77 for v in m.values()),[ (k,round(m[k],2),len(cls[k])) for k in top[:15]])
    loc=['RIM','RIB','AIB','RID','AVA','AVE','AVB','RME']; print(' loc in top12',sum(k in top[:12] for k in loc),{k:round(m.get(k,np.nan),2) for k in loc+['OLQD','OLQV','URYD','URYV']})
print(time.time()-t0)
EOF
python dev2.py
```

```
50 50
a recs 50 sep 50 n>0.77 11 [('AVEL', np.float64(0.94), 1), ('AVB', np.float64(-0.92), 1), ('RIB', np.float64(-0.91), 2), ('REMV', np.float64(-0.89), 1), ('AVA', np.float64(0.88), 78), ('RID', np.float64(-0.88), 19), ('SIBV', np.float64(-0.83), 3), ('AVE', np.float64(0.81), 31), ('AIB', np.float64(0.8), 9), ('RMEV', np.float64(-0.79), 38), ('RMED', np.float64(-0.78), 36), ('RME', np.float64(-0.75), 23), ('(DB1)', np.float64(-0.75), 1), ('RIM', np.float64(0.74), 1), ('SMBD', np.float64(0.71), 1)]
 loc in top12 7 {'RIM': np.float64(0.74), 'RIB': np.float64(-0.91), 'AIB': np.float64(0.8), 'RID': np.float64(-0.88), 'AVA': np.float64(0.88), 'AVE': np.float64(0.81), 'AVB': np.float64(-0.92), 'RME': np.float64(-0.75), 'OLQD': np.float64(0.5), 'OLQV': np.float64(0.42), 'URYD': np.float64(0.59), 'URYV': np.float64(0.46)}
b recs 50 sep 50 n>0.77 17 [('RIM', np.float64(0.96), 1), ('RIB', np.float64(-0.95), 2), ('AVB', np.float64(-0.95), 1), ('M5', np.float64(0.94), 1), ('RMG', np.float64(-0.92), 1), ('REMV', np.float64(-0.9), 1), ('AVA', np.float64(0.88), 78), ('RID', np.float64(-0.88), 19), ('NSM', np.float64(-0.87), 2), ('AIB', np.float64(0.86), 9), ('AQR', np.float64(-0.86), 1), ('M4', np.float64(0.85), 1), ('I2L', np.float64(0.84), 1), ('RMED', np.float64(-0.84), 36), ('AVE', np.float64(0.83), 31)]
 loc in top12 6 {'RIM': np.float64(0.96), 'RIB': np.float64(-0.95), 'AIB': np.float64(0.86), 'RID': np.float64(-0.88), 'AVA': np.float64(0.88), 'AVE': np.float64(0.83), 'AVB': np.float64(-0.95), 'RME': np.float64(-0.75), 'OLQD': np.float64(0.48), 'OLQV': np.float64(0.43), 'URYD': np.float64(0.69), 'URYV': np.float64(0.62)}
5.924078702926636
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; . dv/bin/activate; python - <<'EOF'
import fsspec,zipfile,pandas as pd
f=fsspec.open('https://zenodo.org/api/records/17353307/files/intermediate_datafiles.zip/content',block_size=2**20).open()
z=zipfile.ZipFile(f)
m=pd.read_csv(z.open('20241108_rev_code_labeling.csv')); m.to_csv('labeling.csv',index=False)
print(m.head(10).to_string()); print(m.shape, m.columns.tolist()); print(m['Possibly rejectable'].value_counts(dropna=False)); print(m['COMBINED'].value_counts(dropna=False))
EOF
```

```
Unnamed: 0.1  Unnamed: 0                REV code turn  HDC 20240916  partial/full REV  Possibly rejectable  head lift (SMDV/D corr)  Bad activity  DV is wrong  20241029_best_model_PCDV_PC1_stim_rev  20241108_best_model_PCDV_PC1_SMDD_RIA  Unnamed: 12  COMBINED
0             0           4   20240430-20-31-05_617    V             1                 1                    0                      NaN           NaN          NaN                                      1                                    1.0          NaN         1
1             1           8  20240626-12-35-05_2354    V             0                 0                    0                      NaN           NaN          NaN                                      1                                    0.0          NaN         0
2             2           9  20240626-12-35-05_2789    D             1                 1                    0                      NaN           NaN          NaN                                      0                                    1.0          NaN         1
3             3          10  20240626-12-35-05_3855    D             1                 1                    0                      NaN           NaN          NaN                                      1                                    0.0          NaN         0
4             4          12  20240626-13-22-25_3905    D             1                 1                    0                      NaN           NaN          NaN                                      0                                    NaN          NaN         0
5             5          13   20240626-13-55-40_786    D             1                 1                    0                      NaN           NaN          NaN                                      0                                    NaN          NaN         0
6             6          15  20240626-13-55-40_2173    D             1                 0                    0                      NaN           NaN          NaN 
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . dv/bin/activate; python - <<'EOF'
import ast
src=open('repo/20250915_paper_submission/shared_globals_and_stylization_paper_20250915.py').read()
t=ast.parse(src)
for node in t.body:
    if isinstance(node,ast.Assign) and getattr(node.targets[0],'id',None)=='halt_continue_dict':
        d=ast.literal_eval(node.value)
print(len(d)); 
out="HALT_CONTINUE = {\n"+"".join(f"    {k!r}: {v!r},\n" for k,v in d.items())+"}\n"
open('hc.txt','w').write(out); print(out[:3000])
EOF
```

```
33
HALT_CONTINUE = {
    '20221106-21-00-09': {'halt_stim_ndxs': [2, 3, 4, 5, 6, 7, 9, 13, 16, 18, 19], 'continue_stim_ndxs': [8, 10, 11, 12, 14, 15, 17]},
    '20221106-21-23-19': {'halt_stim_ndxs': [1, 5, 11, 12, 17, 20, 27, 29], 'continue_stim_ndxs': [0, 3, 6, 7, 8, 9, 10, 14, 15, 16, 18, 19, 22, 23, 26, 28]},
    '20221106-21-47-31': {'halt_stim_ndxs': [1, 3, 6, 8, 10, 12, 15, 16, 19, 21], 'continue_stim_ndxs': [0, 2, 4, 5, 7, 9, 11, 13, 14, 18, 20]},
    '20221215-21-39-45': {'halt_stim_ndxs': [0, 1, 3, 5, 9, 11, 13, 15, 17], 'continue_stim_ndxs': [2, 4, 6, 7, 8, 10, 12, 14]},
    '20221215-22-02-55': {'halt_stim_ndxs': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9], 'continue_stim_ndxs': []},
    '20220412-19-06-33': {'halt_stim_ndxs': [3, 11, 15], 'continue_stim_ndxs': [1, 2, 7, 8, 9, 10, 13, 14, 17, 18, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32]},
    '20230412-19-41-04': {'halt_stim_ndxs': [0, 4, 7, 16, 19], 'continue_stim_ndxs': [1, 2, 3, 5, 6, 9, 10, 11, 12, 13, 14, 17, 18, 21, 22]},
    '20230412-20-15-17': {'halt_stim_ndxs': [0, 3, 5, 11, 15, 17], 'continue_stim_ndxs': [2, 4, 6, 8, 9, 10, 12, 13, 14, 16, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29]},
    '20230502-20-05-02': {'halt_stim_ndxs': [3, 8], 'continue_stim_ndxs': [4, 5, 6, 7, 9]},
    '20230502-20-41-23': {'halt_stim_ndxs': [0], 'continue_stim_ndxs': [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]},
    '20230506-12-56-00': {'halt_stim_ndxs': [1, 2, 4, 6, 8, 9, 10], 'continue_stim_ndxs': [3, 5, 7, 11, 12, 13, 14]},
    '20230506-13-32-08': {'halt_stim_ndxs': [1, 2, 3, 4, 5, 6, 7, 8, 10, 14], 'continue_stim_ndxs': [11, 12, 13]},
    '20230506-14-24-57': {'halt_stim_ndxs': [1, 2, 3, 4, 6, 8, 11, 13], 'continue_stim_ndxs': [5, 7, 10, 12, 14]},
    '20230510-12-53-34': {'halt_stim_ndxs': [2, 4, 10, 11, 12], 'continue_stim_ndxs': [0, 1, 3, 5, 6, 7, 8, 9]},
    '20230510-13-25-46': {'halt_stim_ndxs': [0, 1, 2, 3, 8, 12], 'continue_stim_ndxs': [4, 5, 7, 9, 10, 11, 13]},
    '20230909-16-14-25': {'halt_stim_ndxs': [], 'conti
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; python - <<'EOF'
p='entries/dunn-2025/dunn.py'
s=open(p).read()
hc=open('hc.txt').read()
s=s.replace("\n\ndef strain_of(rec):", "\n\n# halt_continue_dict, shared_globals_and_stylization_paper_20250915.py line 269: the manual label of\n# each stimulation during REV (halt: REV terminated right after it; continue).\n"+hc+"\n\ndef strain_of(rec):",1)
open(p,'w').write(s)
EOF
cp entries/dunn-2025/dunn.py $TMPDIR/; cd $TMPDIR; . dv/bin/activate; python -c "import dunn;print(len(dunn.HALT_CONTINUE))"; date -u
```

```
33
Wed Dec  9 21:56:19 UTC 2026
Shell cwd was reset to
```

**Agent**

The halt/continue dictionary is in the helper. It is 21:56 UTC, so about 3.5 hours remain before the 01:35 cutoff. Writing the timing analyses now.

**Agent calls Bash**

```bash
cd $TMPDIR; . dv/bin/activate; cat > dev3.py <<'EOF'
import pickle,numpy as np,scipy.stats as ss,pandas as pd
import dunn
D=pickle.load(open('cache.pkl','rb'))
lab=pd.read_csv('labeling.csv'); cur=set(lab['REV code'])
def awa_trials(curated):
    rows=[]
    for r in dunn.FC134_recs_all:
        d=D[r]; st=d['states']; fps=round(d['fps'],2)
        for (a,b,prev,nxt) in dunn.rev_epochs(st):
            code=f'{r}_{a}'
            if curated and code not in cur: continue
            if prev!=1: continue
            p0=a-1
            while p0>0 and st[p0-1]==1: p0-=1
            ons=[s['on'] for s in d['stims'] if p0< s['on'] < a]
            for k,so in enumerate(ons):
                rows.append(dict(rec=r,code=code,rev_on=a,rev_off=b,stim_on=so,last=(k==len(ons)-1),
                    t_to_rev=round((a-so)/fps,2),t_to_stim=round((so-p0)/fps,2),rev_dur=(b-a)/fps,
                    turn={4:'V',5:'D'}.get(nxt)))
    return pd.DataFrame(rows)
def fwd_control(recs):
    out=[]
    for r in recs:
        d=D[r]
        if d['states'] is None: continue
        on,off,dur,ok=dunn.state_durations(d,1); out+=list(dur[ok])
    return np.array(out)
ctrl={'FC111':fwd_control(dunn.FC111_recs),'AWA':fwd_control(dunn.FC134_recs_all)}
print({k:len(v) for k,v in ctrl.items()})
for curated in (True,False):
    T=awa_trials(curated)
    for which in ('all','last'):
        v=T if which=='all' else T[T['last']]
        for cn,c in ctrl.items():
            C=dunn.shifted_control(c,v.t_to_stim.values)
            ks=ss.ks_2samp(C,v.t_to_rev.values)
            print(curated,which,cn,'n',len(v),'worms',v.rec.nunique(),'D %.3f p %.2g'%(ks.statistic,ks.pvalue),'first5 stim %.3f ctrl %.3f'%(np.mean(v.t_to_rev<5),np.mean(C<5)))
    # 3g
    L=T[T['last']]
    x=L.t_to_rev+L.rev_dur
    print(' 3g n',len(L),'median %.1f'%x.median(),'share in 27-99 %.2f'%np.mean((x>=27)&(x<=99)))
EOF
python dev3.py
```

```
{'FC111': 148, 'AWA': 767}
True all FC111 n 156 worms 36 D 0.206 p 3.2e-06 first5 stim 0.199 ctrl 0.174
True all AWA n 156 worms 36 D 0.173 p 0.00014 first5 stim 0.199 ctrl 0.190
True last FC111 n 105 worms 36 D 0.426 p 1.5e-17 first5 stim 0.295 ctrl 0.184
True last AWA n 105 worms 36 D 0.411 p 1.4e-16 first5 stim 0.295 ctrl 0.214
 3g n 105 median 47.1 share in 27-99 0.88
False all FC111 n 486 worms 48 D 0.100 p 0.00013 first5 stim 0.142 ctrl 0.148
False all AWA n 486 worms 48 D 0.056 p 0.098 first5 stim 0.142 ctrl 0.154
False last FC111 n 264 worms 48 D 0.343 p 9.4e-28 first5 stim 0.258 ctrl 0.163
False last AWA n 264 worms 48 D 0.314 p 1.4e-23 first5 stim 0.258 ctrl 0.182
 3g n 264 median 52.9 share in 27-99 0.80
Shell cwd was reset to
```

**Agent**

Only 105 of the 132 curated REVs match my reversal onsets. Checking why.

**Agent calls Bash**

```bash
cd $TMPDIR; . dv/bin/activate; python - <<'EOF'
import pickle,numpy as np,pandas as pd,collections
import dunn
D=pickle.load(open('cache.pkl','rb'))
lab=pd.read_csv('labeling.csv')
c=collections.Counter()
for code in lab['REV code']:
    r,f=code.rsplit('_',1); f=int(f); st=D[r]['states']
    eps={a:(prev,nxt) for a,b,prev,nxt in dunn.rev_epochs(st)}
    if f in eps:
        c['match prev=%s'%eps[f][0]]+=1
        if eps[f][0]==1:
            p0=f-1
            while p0>0 and st[p0-1]==1: p0-=1
            n=sum(p0<s['on']<f for s in D[r]['stims'])
            c['stims>0' if n else 'nostim']+=1
    else:
        near=min(eps,key=lambda a:abs(a-f)) if eps else None
        c['nomatch']+=1; print(code, st[f-3:f+3], near)
print(c)
EOF
```

```
Counter({'match prev=1': 132, 'stims>0': 105, 'nostim': 27})
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; . dv/bin/activate; python - <<'EOF'
import pickle,numpy as np,pandas as pd
import dunn
D=pickle.load(open('cache.pkl','rb'))
lab=pd.read_csv('labeling.csv')
for code in lab['REV code']:
    r,f=code.rsplit('_',1); f=int(f); d=D[r]; st=d['states']
    p0=f-1
    while p0>0 and st[p0-1]==1: p0-=1
    if sum(p0<s['on']<f for s in d['stims']): continue
    prev=[s for s in d['stims'] if s['on']<f]
    s=prev[-1] if prev else None
    allst=[(x['on'],x['raw_on'],x['etype']) for x in d['stims'] if abs(x['on']-f)<200]
    print(code,'low from',p0,'last stim',None if s is None else (s['on'],st[s['on']],s['etype']), 'zsize',d['zsize'], allst[:4])
EOF
```

```
20240526-19-51-22_650 low from 631 last stim (590, np.int64(4), 'widefield') zsize 4 [(590, 2360, 'widefield'), (716, 2864, 'widefield'), (830, 3320, 'widefield')]
20240626-15-08-33_1397 low from 1392 last stim (1391, np.int64(4), 'widefield') zsize 4 [(1391, 5564, 'widefield')]
20240626-15-08-33_2231 low from 2215 last stim (2214, np.int64(4), 'widefield') zsize 4 [(2214, 8856, 'widefield')]
20240626-15-08-33_2660 low from 2650 last stim (2645, np.int64(4), 'widefield') zsize 4 [(2645, 10580, 'widefield')]
20240629-14-14-08_3783 low from 3776 last stim (3758, np.int64(4), 'widefield') zsize 4 [(3624, 14496, 'widefield'), (3727, 14908, 'widefield'), (3758, 15032, 'widefield')]
20240629-20-22-10_2351 low from 2342 last stim (2333, np.int64(4), 'widefield') zsize 4 [(2333, 9332, 'widefield')]
20240629-20-59-45_1769 low from 1745 last stim (1722, np.int64(4), 'widefield') zsize 4 [(1577, 6308, 'widefield'), (1722, 6888, 'widefield'), (1872, 7488, 'widefield')]
20240714-16-04-26_4008 low from 4001 last stim (3999, np.int64(4), 'widefield') zsize 4 [(3999, 15996, 'widefield')]
20240724-15-48-55_1653 low from 1649 last stim (1643, np.int64(5), 'widefield') zsize 4 [(1643, 6572, 'widefield')]
20240724-15-48-55_2867 low from 2821 last stim (2803, np.int64(4), 'widefield') zsize 4 [(2803, 11212, 'widefield')]
20240724-15-48-55_3590 low from 3504 last stim (3500, np.int64(4), 'widefield') zsize 4 [(3500, 14000, 'widefield'), (3766, 15064, 'widefield')]
20240724-15-48-55_4215 low from 4164 last stim (4145, np.int64(4), 'widefield') zsize 4 [(4145, 16580, 'widefield')]
20240724-16-28-26_1081 low from 1077 last stim (1052, np.int64(4), 'widefield') zsize 4 [(1052, 4208, 'widefield')]
20240724-16-28-26_1634 low from 1631 last stim (1618, np.int64(4), 'widefield') zsize 4 [(1618, 6472, 'widefield'), (1705, 6820, 'widefield'), (1770, 7080, 'widefield')]
20240724-16-28-26_2129 low from 2126 last stim (2114, np.int64(4), 'widefield') zsize 4 [(2114, 8456, 'widefield')]
20240828-14-57
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . dv/bin/activate; python - <<'EOF'
import re
s=open('dev3.py').read()
s=s.replace("def awa_trials(curated):","def awa_trials(curated,window='low'):")
s=s.replace("            while p0>0 and st[p0-1]==1: p0-=1\n","            while p0>0 and st[p0-1]==1: p0-=1\n            if window=='low+turn':\n                while p0>0 and st[p0-1] in (4,5): p0-=1\n")
s=s.replace("for curated in (True,False):\n    T=awa_trials(curated)","for curated in (True,False):\n  for window in ('low','low+turn'):\n    T=awa_trials(curated,window)\n    print('==',curated,window)")
s=s.replace("    for which in","    for which in").replace("    L=T[T['last']]","    L=T[T['last']]")
open('dev3.py','w').write(s)
EOF
python dev3.py
```

```
{'FC111': 148, 'AWA': 767}
== True low
True all FC111 n 156 worms 36 D 0.206 p 3.2e-06 first5 stim 0.199 ctrl 0.174
True all AWA n 156 worms 36 D 0.173 p 0.00014 first5 stim 0.199 ctrl 0.190
True last FC111 n 105 worms 36 D 0.426 p 1.5e-17 first5 stim 0.295 ctrl 0.184
True last AWA n 105 worms 36 D 0.411 p 1.4e-16 first5 stim 0.295 ctrl 0.214
 3g n 105 median 47.1 share in 27-99 0.88
== True low+turn
True all FC111 n 209 worms 39 D 0.233 p 3.1e-10 first5 stim 0.201 ctrl 0.090
True all AWA n 209 worms 39 D 0.208 p 2.4e-08 first5 stim 0.201 ctrl 0.094
True last FC111 n 132 worms 39 D 0.533 p 8e-35 first5 stim 0.318 ctrl 0.089
True last AWA n 132 worms 39 D 0.509 p 5.3e-32 first5 stim 0.318 ctrl 0.091
 3g n 132 median 45.2 share in 27-99 0.86
== False low
False all FC111 n 486 worms 48 D 0.100 p 0.00013 first5 stim 0.142 ctrl 0.148
False all AWA n 486 worms 48 D 0.056 p 0.098 first5 stim 0.142 ctrl 0.154
False last FC111 n 264 worms 48 D 0.343 p 9.4e-28 first5 stim 0.258 ctrl 0.163
False last AWA n 264 worms 48 D 0.314 p 1.4e-23 first5 stim 0.258 ctrl 0.182
 3g n 264 median 52.9 share in 27-99 0.80
== False low+turn
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . dv/bin/activate; cat > dev4.py <<'EOF'
import pickle,numpy as np,scipy.stats as ss,pandas as pd
import dunn
D=pickle.load(open('cache.pkl','rb'))
# 3c
neur=[];durs_all=[]; trials_rows=[]; worms=set(); ntr=0
ti=np.arange(-10,30,1/20)
for r in dunn.FC134_recs_all:
    d=D[r]; fps=round(d['fps'],2); pp=int(round(40*fps))
    stims=[s for s in d['stims'] if s['etype']=='widefield' and s['on']+pp<=d['T'] and s['on']-pp>=0]
    if not stims: continue
    for i,nm in enumerate(d['ids']):
        if nm!='AWA'+d['side']: continue
        tr=[]; du=[]
        for s in stims:
            f=np.arange(-pp,pp); x=d['dff'][s['on']+f,i]-d['dff'][s['on']-1,i]
            tr.append(np.interp(ti,f/fps,x)); du.append((s['off']-s['on'])/fps)
        k=len(tr)//3
        if k==0: continue
        neur.append(np.mean(tr[:k],0)); durs_all+= [np.mean(du)]*k; worms.add(r); ntr+=k
        trials_rows+=tr
A=np.array(neur); dur=np.mean(durs_all)+1; sem=np.std(durs_all)/np.sqrt(len(durs_all))
b=(ti>=-10)&(ti<0); w=(ti>=dur-20*sem)&(ti<=dur+20*sem); wcode=(ti<=dur+20*sem)
print('3c neurons',len(A),'worms',len(worms),'trials',ntr,'dur',dur,sem)
for nm,ww in (('window',w),('coded slice',wcode)):
    t=ss.ttest_rel(A[:,b].mean(1),A[:,ww].mean(1)); print(nm,t)
    TA=np.array(trials_rows); t=ss.ttest_rel(TA[:,b].mean(1),TA[:,ww].mean(1)); print(' per trial (all trials)',len(TA),t)
EOF
python dev4.py
```

```
3c neurons 35 worms 35 trials 189 dur 6.411377517989082 0.06389741108982226
window TtestResult(statistic=np.float64(-7.832154194190065), pvalue=np.float64(4.069766291737605e-09), df=np.int64(34))
 per trial (all trials) 602 TtestResult(statistic=np.float64(-15.194866140906026), pvalue=np.float64(2.2999818474330003e-44), df=np.int64(601))
coded slice TtestResult(statistic=np.float64(-8.11828720469638), pvalue=np.float64(1.8170010262156362e-09), df=np.int64(34))
 per trial (all trials) 602 TtestResult(statistic=np.float64(-13.052221509410872), pvalue=np.float64(1.8565017754263964e-34), df=np.int64(601))
Shell cwd was reset to
```

**Agent**

Figure 3C reproduces exactly: 35 worms, 189 trials, t = −8.118, p = 1.82e-09, with the coded window. Now Figure 5.

**Agent calls Bash**

```bash
cd $TMPDIR; . dv/bin/activate; cat > dev5.py <<'EOF'
import pickle,numpy as np,scipy.stats as ss,pandas as pd
import dunn
D=pickle.load(open('cache.pkl','rb'))
ctrl=np.array([e['dur_s'] for r in dunn.FC111_recs if D[r]['states'] is not None for e in dunn.rev_durations_rise_high(D[r])])
print('control revs',len(ctrl))
rows=[]
for r in dunn.FC121_recs+dunn.FC128_recs:
    d=D[r]; st=d['states']; fps=round(d['fps'],2); hc=dunn.HALT_CONTINUE.get(r,{})
    for s in d['stims']:
        so=s['on']; tgt=dunn.stim_target(r,s['ndx'])
        lab='halt' if s['ndx'] in hc.get('halt_stim_ndxs',[]) else 'continue' if s['ndx'] in hc.get('continue_stim_ndxs',[]) else None
        lows=np.where(st[:so]==1)[0]
        if len(lows)==0: continue
        rs=lows[-1]+1; fsr=so-rs
        nxt=np.where(np.isin(st[so:],[4,5]))[0]
        fa=nxt[0] if len(nxt) else None
        rows.append(dict(rec=r,ndx=s['ndx'],tgt=tgt,lab=lab,state=st[so-1],fsr=fsr,t_since=fsr/fps,t_after=None if fa is None else fa/fps,
                         turn=None if fa is None else {4:'V',5:'D'}[st[so+fa]]))
S=pd.DataFrame(rows)
print(S.groupby(['tgt']).size().to_dict())
for reading in ('dict','rev-timed'):
    for tgt in ['SMDV','SMDD','RIV','nrV','nrD']:
        v=S[S.tgt==tgt]
        if reading=='dict': v=v[v.lab.notna()]
        else: v=v[v.state.isin([2,3])]
        v=v[(v.fsr>0)&v.t_after.notna()]; v=v[v.t_after<80]
        C=dunn.shifted_control(ctrl,v.t_since.values)
        ks=ss.ks_2samp(C,v.t_after.values)
        print(reading,tgt,'n',len(v),'worms',v.rec.nunique(),'D %.3f p %.3g'%(ks.statistic,ks.pvalue),'first5 %.2f ctrl %.2f'%(np.mean(v.t_after<5),np.mean(C<5)))
    v=S[S.tgt.isin(['SMDV','SMDD','RIV','nrV','nrD'])]
    v=v[v.lab.notna()] if reading=='dict' else v[v.state.isin([2,3])]
    v=v[(v.fsr>0)&v.turn.notna()&(v.t_after<80)]
    cls=np.where(v.tgt.isin(['SMDV','nrV','RIV']),'VEN','DOR')
    tab=pd.crosstab(cls,v.turn); print(tab)
    print(' chi2 p',ss.chi2_contingency(tab.values,correction=False)[1],'fisher',ss.fisher_exact(tab.values)[1])
EOF
python dev5.py
```

```
control revs 156
{'': 1, 'RIV': 26, 'SMDD': 60, 'SMDV': 150, 'nrD': 199, 'nrV': 87, 'wf': 26}
dict SMDV n 131 worms 14 D 0.427 p 5.25e-22 first5 0.56 ctrl 0.22
dict SMDD n 45 worms 7 D 0.213 p 0.0296 first5 0.29 ctrl 0.18
dict RIV n 11 worms 4 D 0.368 p 0.0788 first5 0.45 ctrl 0.22
dict nrV n 74 worms 10 D 0.248 p 0.000193 first5 0.26 ctrl 0.21
dict nrD n 112 worms 14 D 0.147 p 0.0145 first5 0.29 ctrl 0.19
turn    D    V
row_0         
DOR    35  122
VEN    13  203
 chi2 p 3.5830130074569917e-06 fisher 6.437321696762453e-06
rev-timed SMDV n 116 worms 14 D 0.357 p 1.17e-13 first5 0.49 ctrl 0.22
rev-timed SMDD n 44 worms 8 D 0.266 p 0.00332 first5 0.23 ctrl 0.18
rev-timed RIV n 15 worms 5 D 0.330 p 0.0611 first5 0.47 ctrl 0.19
rev-timed nrV n 66 worms 10 D 0.337 p 4.18e-07 first5 0.14 ctrl 0.20
rev-timed nrD n 106 worms 13 D 0.098 p 0.247 first5 0.17 ctrl 0.17
turn    D    V
row_0         
DOR    37  113
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper; grep -n -i "S6A\|Figure S6\|phase-timed\|0\.35\|p=0.35" 10.1016-j.cub.2025.10.018.txt | cut -c1-600; sed -n 575,600p 10.1016-j.cub.2025.10.018.txt | cut -c1-800
```

```
77:While the head projection oscillation is distributed across many neurons and is implicated in the memory process, it is possible that the memory trace that is causal for choice of future action is limited to a subset of neurons or even one neuron. To probe the sufficiency of individual neurons in holding a sensory memory for driving turn identity, we selectively stimulated headswing complex neurons, SMDD, SMDV, RIA, and RIV. We used a digital micromirror device to spatially restrict our laser stimulation to selectively stimulate particular neurons, timing stimulations to occur during fictiv
83:We fit an exponential to the command state projection during REV ( Figure 5K , Figure S6B ) and found that the time constant of command state projection ramping is correlated with reversal duration, the timescale over which the memory must be maintained, suggesting that the command complex may function as a reliable time reference. The decay in activity of positive loading neurons such as the mechanosensory neuron OLQ, the oxygen sensing neuron URX, the interneuron AIB or the ramping of neurons with negative loading such as RME, could potentially function as behavioral timers in conjunction
215:Internalized headswing oscillation phase is reset at REV onset (A) Schematic of function fitting. A single sine wave was fit to the smoothed derivative of proj(headswing) as well as SMDV, SMDD, and RIV, for each paired FWD and subsequent REV segment. By convention, the sign of dorsal-associated neuron loadings was set to be positive. Sines were fit on continuous time coordinates for direct comparison of fit parameters. See also Figure S5 . (B-D) Correlation between sine wave neuron loading (B, N=78, worms=16, r=0.47, p<0.0001), frequency (C, N=70, worms=15, r=0.26, p=0.029) and phase (D, N
219:(A) Schematic of function fitting. A single sine wave was fit to the smoothed derivative of proj(headswing) as well as SMDV, SMDD, and RIV, for each paired FWD and subsequent REV segment. By co
[... 30 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . dv/bin/activate; cat >> dev5.py <<'EOF'
print('---- variants')
for reading in ('dict','rev-timed','all'):
  for lab in ('any','halt'):
    v=S[S.tgt.isin(['SMDV','SMDD','RIV'])]
    if reading=='dict': v=v[v.lab.notna()]
    elif reading=='rev-timed': v=v[v.state.isin([2,3])]
    if lab=='halt': v=v[v.lab=='halt']
    v=v[(v.fsr>0)&v.turn.notna()]
    v80=v[v.t_after<80]
    for nm,vv in (('<80',v80),('all',v)):
        cls=np.where(vv.tgt.isin(['SMDV','RIV']),'VEN','DOR'); tab=pd.crosstab(cls,vv.turn)
        print(reading,lab,nm,tab.values.ravel().tolist(),'p %.3g'%ss.chi2_contingency(tab.values,correction=False)[1])
EOF
python dev5.py 2>&1 | sed -n '/variants/,$p'
```

```
---- variants
dict any <80 [0, 45, 2, 140] p 0.423
dict any all [0, 46, 2, 140] p 0.418
dict halt <80 [0, 12, 1, 69] p 0.677
dict halt all [0, 12, 1, 69] p 0.677
rev-timed any <80 [1, 43, 6, 125] p 0.499
rev-timed any all [1, 44, 6, 125] p 0.485
rev-timed halt <80 [0, 9, 1, 54] p 0.683
rev-timed halt all [0, 9, 1, 54] p 0.683
all any <80 [1, 47, 12, 146] p 0.169
all any all [1, 48, 12, 146] p 0.161
all halt <80 [0, 12, 1, 69] p 0.677
all halt all [0, 12, 1, 69] p 0.677
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; . dv/bin/activate; cat >> dev5.py <<'EOF'
print('---- FC121 turn codes')
for r in dunn.FC121_recs+dunn.FC128_recs:
    st=D[r]['states']; print(r,dunn.strain_of(r),'V',len(dunn.onsets_offsets(st,4)[0]),'D',len(dunn.onsets_offsets(st,5)[0]))
v=S[S.tgt.isin(['nrV','nrD'])&S.lab.notna()]; v=v[(v.fsr>0)&v.turn.notna()&(v.t_after<80)]
tab=pd.crosstab(v.tgt,v.turn); print(tab, ss.chi2_contingency(tab.values,correction=False)[1])
EOF
python dev5.py 2>&1 | sed -n '/FC121 turn/,$p'
```

```
---- FC121 turn codes
20221106-21-00-09 FC121 V 14 D 0
20221106-21-23-19 FC121 V 14 D 0
20221106-21-47-31 FC121 V 12 D 0
20221215-22-02-55 FC121 V 26 D 0
20230412-20-15-17 FC121 V 19 D 0
20230502-20-05-02 FC121 V 22 D 0
20230502-20-41-23 FC121 V 16 D 0
20230506-12-56-00 FC121 V 29 D 0
20230506-13-32-08 FC121 V 29 D 0
20230506-14-24-57 FC121 V 21 D 0
20230510-12-53-34 FC121 V 20 D 0
20230510-13-25-46 FC121 V 17 D 0
20230909-16-14-25 FC121 V 0 D 33
20230909-16-48-09 FC121 V 12 D 0
20230921-17-15-33 FC121 V 5 D 7
20230322-21-09-13 FC128 V 7 D 5
20230322-21-41-10 FC128 V 10 D 1
20230322-22-12-12 FC128 V 19 D 0
20230322-22-43-03 FC128 V 24 D 1
[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . dv/bin/activate; cat > dev6.py <<'EOF'
import pickle,numpy as np,scipy.stats as ss,warnings
from scipy.optimize import curve_fit
import dunn
warnings.filterwarnings('ignore')
D=pickle.load(open('cache.pkl','rb'))
def f(t,a,tau,c): return a*(1-np.exp(-t/tau))+c
for pr in 'ab':
  for ts in 'ab':
    taus=[];durs=[];fail=0;n=0;worms=set()
    for r in dunn.FC134_recs_osc_fit_20241103:
        d=D[r]; proj,_=dunn.command_projection(d,pr); fps=d['fps']
        for a,b,prev,nxt in dunn.rev_epochs(d['states']):
            if b-a<3: continue
            y=dunn.minmax(proj[a:b]); dur=(b-a)/fps; t=np.arange(b-a)/fps
            if ts=='b': t=t/dur
            n+=1
            try:
                p,_=curve_fit(f,t,y,p0=[1,(dur if ts=='a' else 1)/3,0],bounds=([-10,1e-3,-10],[10,1e4,10]),maxfev=5000)
                tau=p[1]*(dur if ts=='b' else 1)
                taus.append(tau);durs.append(dur);worms.add(r)
            except Exception: fail+=1
    taus=np.array(taus);durs=np.array(durs)
    ok=taus<10*durs
    r1=ss.pearsonr(taus,durs); r2=ss.pearsonr(taus[ok],durs[ok])
    print(pr,ts,'revs',n,'fit',len(taus),'fail',fail,'worms',len(worms),'r %.3f p %.2g'%r1,'| tau<10dur n',ok.sum(),'r %.3f p %.2g'%r2)
EOF
python dev6.py
```

```
a a revs 478 fit 478 fail 0 worms 25 r -0.164 p 0.00032 | tau<10dur n 473 r -0.282 p 4.2e-10
a b revs 478 fit 478 fail 0 worms 25 r -0.149 p 0.0011 | tau<10dur n 472 r -0.277 p 9.9e-10
b a revs 478 fit 478 fail 0 worms 25 r -0.264 p 4.4e-09 | tau<10dur n 465 r -0.355 p 3.2e-15
b b revs 478 fit 478 fail 0 worms 25 r -0.264 p 4.4e-09 | tau<10dur n 465 r -0.355 p 3.2e-15
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; . dv/bin/activate; cat > dev6b.py <<'EOF'
import pickle,numpy as np,scipy.stats as ss,warnings
from scipy.optimize import curve_fit
import dunn
warnings.filterwarnings('ignore')
D=pickle.load(open('cache.pkl','rb'))
def f(t,a,tau,c): return a*(1-np.exp(-t/tau))+c
P={r:{pr:dunn.command_projection(D[r],pr)[0] for pr in 'ab'} for r in dunn.FC134_recs_osc_fit_20241103}
def run(sel,pr,ts):
    taus=[];durs=[];worms=set()
    for r in dunn.FC134_recs_osc_fit_20241103:
        d=D[r]; proj=P[r][pr]; fps=d['fps']; st=d['states']
        for e in sel(d):
            a,b=e
            y=dunn.minmax(proj[a:b]); dur=(b-a)/fps; t=np.arange(b-a)/fps
            if ts=='b': t=t/dur
            try:
                p,_=curve_fit(f,t,y,p0=[1,(dur if ts=='a' else 1)/3,0],bounds=([-10,1e-3,-10],[10,1e4,10]),maxfev=5000)
            except Exception: continue
            taus.append(p[1]*(dur if ts=='b' else 1));durs.append(dur);worms.add(r)
    taus=np.array(taus);durs=np.array(durs)
    return len(taus),len(worms),ss.pearsonr(taus,durs)
def rh(d): return [(e['rise_on'],e['high_off']) for e in dunn.rev_durations_rise_high(d)]
def rh_turn(d): return [(e['rise_on'],e['high_off']) for e in dunn.rev_durations_rise_high(d) if e['high_off']<d['T'] and d['states'][e['high_off']] in (4,5)]
def rh_turn_nostim(d):
    out=[]
    for a,b in rh_turn(d):
        if not any(a<=s['on']<b for s in d['stims']): out.append((a,b))
    return out
def high_only(d):
    on,off,dur,ok=dunn.state_durations(d,3); return [(a,b) for a,b,k in zip(on,off,ok) if k]
for nm,sel in (('rise+high',rh),('rise+high,turn',rh_turn),('rise+high,turn,nostim',rh_turn_nostim),('high only',high_only)):
    for pr in 'ab':
        for ts in 'ab':
            n,w,r=run(sel,pr,ts); print(nm,pr,ts,n,w,'r %.3f p %.2g'%(r.statistic,r.pvalue))
EOF
python dev6b.py
```

```
rise+high a a 409 25 r -0.232 p 2.2e-06
rise+high a b 409 25 r -0.232 p 2.2e-06
rise+high b a 409 25 r -0.325 p 1.7e-11
rise+high b b 409 25 r -0.325 p 1.7e-11
rise+high,turn a a 409 25 r -0.232 p 2.2e-06
rise+high,turn a b 409 25 r -0.232 p 2.2e-06
rise+high,turn b a 409 25 r -0.325 p 1.7e-11
rise+high,turn b b 409 25 r -0.325 p 1.7e-11
rise+high,turn,nostim a a 355 25 r -0.238 p 5.9e-06
rise+high,turn,nostim a b 355 25 r -0.238 p 5.9e-06
rise+high,turn,nostim b a 355 25 r -0.311 p 2.3e-09
rise+high,turn,nostim b b 355 25 r -0.311 p 2.3e-09
high only a a 462 25 r 0.276 p 1.7e-09
high only a b 462 25 r -0.011 p 0.82
high only b a 462 25 r 0.302 p 3.3e-11
high only b b 462 25 r 0.289 p 2.6e-10
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/repo/20250915_paper_submission; python - <<'EOF'
import json
c=[x for x in json.load(open('figure_6.ipynb'))['cells'] if x['cell_type']=='code']
print(len(c))
for i,x in enumerate(c): print(f'=== cell {i}'); print(''.join(x['source'])[:6000])
EOF
```

```
13
=== cell 0
import sys, time, importlib, os
import numpy as np
import matplotlib.pyplot as plt
from numba import jit
import seaborn as sns
from scipy.signal import find_peaks
from datetime import datetime

sys.path.append('../../')
sys.path.append('C:[removed: a home directory path]/code/wb-live/analysis/notebooks/20250915_paper_submission/')
import shared_globals_and_stylization_paper_20250915 as sg
importlib.reload(sg)
=== cell 1
todays_date = datetime.now().strftime('%Y%m%d')
fig_num = 6
# fig.savefig(os.path.join(sg.FIGURE_DIR, '{}_fig{}xyz.pdf'.format(todays_date, fig_num)), dpi=300)
=== cell 2
# 20250327 dynamical model!
[... 609 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cd $TMPDIR/repo/20250915_paper_submission; python - <<'EOF'
import json
c=[x for x in json.load(open('figure_6.ipynb'))['cells'] if x['cell_type']=='code']
s=''.join(c[2]['source']); i=s.find('def hco_morris_lecar(t'); print(s[i:i+3000])
EOF
```

```
Wed Dec  9 21:59:20 UTC 2026
def hco_morris_lecar(t, y, Iext0=0.0e-6, Iext1=0.0e-6, IextJ=0.4e-6, Cap=1e-6, phiN=0.000002e3,V_slope=0.001e-3,g_Syn=6.0e-6):
    # constants
    #phiN = 0.000002e3  # seconds^-1 

    V_Ca = 100e-3  # volts
    V_K = -80e-3  # volts
    V_L = -50e-3  # volts
    V_Syn = -30e-3  # volts

    V_1 = 0e-3  # volts
    V_2 = 15e-3  # volts
    V_3 = 0e-3  # volts
    V_4 = 15e-3  # volts
    #V_slope = 0.001e-3  # volts
    V_thresh = 0e-3  # volts

    g_K = 20e-6  # siemens /cm2
    g_Ca = 15e-6  # siemens /cm2
    g_L = 5e-6  # siemens /cm2
[... 31 more lines not kept]
```

**Agent**

The clock reads 21:59 UTC, so I have more time than I estimated. Adding the model to the helper with a numba-compiled Euler loop.

**Agent calls Bash**

```bash
cat >> entries/dunn-2025/dunn.py <<'EOF'


# ---------------------------------------------------------------------------------------------
# Figure 6 model (fig6c-model-nesting): figure_6.ipynb cells 2 to 4 and 7 at commit 98016334,
# ported as written: two Morris-Lecar half-center oscillators (HCOs), Euler integration, an
# Ornstein-Uhlenbeck current into unit 1 of the slow HCO and the coupling k (V1 - V2) of the fast
# HCO. Parameters are the notebook's (cell 4). The Euler loop is compiled with numba, which does not
# change the arithmetic.

from numba import njit


@njit(cache=False)
def _ml_rhs(V1, V2, N1, N2, Iext0, Iext1, IextJ, Cap, phiN, V_slope, g_Syn):
    V_Ca, V_K, V_L, V_Syn = 100e-3, -80e-3, -50e-3, -30e-3
    V_1, V_2, V_3, V_4, V_thresh = 0.0, 15e-3, 0.0, 15e-3, 0.0
    g_K, g_Ca, g_L = 20e-6, 15e-6, 5e-6
    Minf1 = 0.5 * (1 + np.tanh((V1 - V_1) / V_2))
    Ninf1 = 0.5 * (1 + np.tanh((V1 - V_3) / V_4))
    Lambda1 = phiN * np.cosh((V1 - V_3) / (2 * V_4))
    Sinf1 = 0.5 * (1 + np.tanh((V2 - V_thresh) / V_slope))
    Minf2 = 0.5 * (1 + np.tanh((V2 - V_1) / V_2))
    Ninf2 = 0.5 * (1 + np.tanh((V2 - V_3) / V_4))
    Lambda2 = phiN * np.cosh((V2 - V_3) / (2 * V_4))
    Sinf2 = 0.5 * (1 + np.tanh((V1 - V_thresh) / V_slope))
    V1dot = (1 / Cap) * (Iext0 + IextJ - g_L * (V1 - V_L) - g_Ca * Minf1 * (V1 - V_Ca)
                         - g_K * N1 * (V1 - V_K) - g_Syn * Sinf1 * (V1 - V_Syn))
    V2dot = (1 / Cap) * (Iext1 + IextJ - g_L * (V2 - V_L) - g_Ca * Minf2 * (V2 - V_Ca)
                         - g_K * N2 * (V2 - V_K) - g_Syn * Sinf2 * (V2 - V_Syn))
    return V1dot, V2dot, Lambda1 * (Ninf1 - N1), Lambda2 * (Ninf2 - N2)


@njit(cache=False)
def _euler_fast(n, dt, y0):
    """generate_hco_fast: the fast HCO with its fixed parameters."""
    v1 = np.empty(n); v2 = np.empty(n)
    V1, V2, N1, N2 = y0[0], y0[1], y0[2], y0[3]
    v1[0], v2[0] = V1, V2
    for i in range(1, n):
        a, b, c, d = _ml_rhs(V1, V2, N1, N2, 0.1e-6, 0.0, 2.2e-6, 25.1e-6, 0.0181, 16e-3, 60e-6)
        V1 += dt * a; V2 += dt * b; N1 += dt * c; N2 += dt * d
        v1[i], v2[i] = V1, V2
    return v1, v2


@njit(cache=False)
def _euler_slow(iext0_total, dt, y0, IextJ, Cap, phiN, V_slope, g_Syn):
    n = iext0_total.shape[0]
    v1 = np.empty(n)
    V1, V2, N1, N2 = y0[0], y0[1], y0[2], y0[3]
    v1[0] = V1
    for i in range(1, n):
        a, b, c, d = _ml_rhs(V1, V2, N1, N2, iext0_total[i - 1], 0.0, IextJ, Cap, phiN, V_slope, g_Syn)
        V1 += dt * a; V2 += dt * b; N1 += dt * c; N2 += dt * d
        v1[i] = V1
    return v1


@njit(cache=False)
def _ou(dW, n, dt, mu, tau):
    x = np.empty(n)
    x[0] = mu
    theta = 1 / tau
    for i in range(1, n):
        x[i] = x[i - 1] + theta * (mu - x[i - 1]) * dt + dW[i - 1]
    return x


MODEL_PARAMS = dict(dt=0.02, t_end=100000, iext0_mean=0.4, iext0_std=0.1, iext0_tau=8.2,
                    k=4.0, iextJ=0.4, cap=1.1, phiN=0.0021, V_slope=16, g_Syn=30)
MODEL_Y0 = np.array([5e-3, -5e-3, 0.7, 0.06])


def run_model(k, rng, p=MODEL_PARAMS):
    """run_sim of figure_6.ipynb cell 3 with coupling k (hco_fast_amp); the OU noise is drawn from
    `rng` (the notebook used np.random.seed(42); the seed here is the claim's). Returns the slow
    unit's V1 and the fast drive k (v1_fast - v2_fast), both in volts / amperes as coded."""
    dt = p['dt']
    t = np.arange(0, p['t_end'] + dt, dt)
    n = len(t)
    dW = rng.normal(0, 1, n - 1) * (p['iext0_std'] * 1e-6) * np.sqrt(dt)
    iext0 = _ou(dW, n, dt, p['iext0_mean'] * 1e-6, p['iext0_tau'])
    v1f, v2f = _euler_fast(n, dt, MODEL_Y0)
    hco_fast = k * 1e-6 * (v1f - v2f)
    v1 = _euler_slow(iext0 + hco_fast, dt, MODEL_Y0, p['iextJ'] * 1e-6, p['cap'] * 1e-6,
                     p['phiN'], p['V_slope'] * 1e-3, p['g_Syn'] * 1e-6)
    return t, v1, v1f - v2f


def positive_intervals(x, dt):
    """calculate_positive_intervals: durations of runs of x > 0 (a run open at the end counts)."""
    pos = (x > 0).astype(np.int8)
    d = np.diff(np.concatenate([[0], pos, [0]]))
    on, off = np.where(d == 1)[0], np.where(d == -1)[0]
    return (off - on) * dt


def mean_peak_period(x, t):
    """estimate_period: mean interval between peaks of x above 0 (scipy find_peaks)."""
    from scipy.signal import find_peaks
    pk, _ = find_peaks(x, height=0)
    return np.mean(np.diff(t[pk]))
EOF
cd $TMPDIR; . dv/bin/activate; uv pip install -q numba 2>&1|tail -1; cp entries/dunn-2025/dunn.py .; python - <<'EOF'
import time,numpy as np,scipy.stats as ss,dunn
for s in [0]:
  for k in (4.0,0.0):
    t0=time.time(); rng=np.random.default_rng(dunn.seed('dunn-2025/fig6c-model-nesting'))
    t,v1,fd=dunn.run_model(k,rng)
    iv=dunn.positive_intervals(v1,0.02)
    if k==4.0: per=dunn.mean_peak_period(4e-6*fd,t); r4=iv/per
    else: r0=iv/per
    print(k,len(iv),per,time.time()-t0)
print(ss.ks_2samp(r4,r0+0.5),ss.ks_2samp(r4,r0),len(r0))
fr=lambda r: np.mean(np.abs(r-np.round(r))<0.25)
print(fr(r4),fr(r0),fr(r0+0.5))
EOF
```

```
4.0 802 49.81729810568295 1.983041524887085
0.0 632 49.81729810568295 0.9845287799835205
KstestResult(statistic=np.float64(0.34382398434294015), pvalue=np.float64(1.39872572647005e-37), statistic_location=np.float64(1.8094116587530709), statistic_sign=np.int8(1)) KstestResult(statistic=np.float64(0.1887606932036997), pvalue=np.float64(1.704967022707403e-11), statistic_location=np.float64(1.8094116587530709), statistic_sign=np.int8(1)) 632
0.34538653366583544 0.495253164556962 0.504746835443038
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; . dv/bin/activate; python - <<'EOF'
import numpy as np,dunn
rng=np.random.default_rng(dunn.seed('dunn-2025/fig6c-model-nesting'))
t,v1,fd=dunn.run_model(4.0,rng); iv=dunn.positive_intervals(v1,0.02); per=dunn.mean_peak_period(4e-6*fd,t); r=iv/per
h,e=np.histogram(r+0.5,bins=np.arange(0,6,0.2)); print(np.round(e[:-1][np.argsort(h)[::-1][:6]]+0.1,2), h)
h,e=np.histogram(r,bins=np.arange(0,6,0.2)); print(np.round(e[:-1][np.argsort(h)[::-1][:6]]+0.1,2), h)
fr=lambda r: np.mean(np.abs(r-np.round(r))<0.25); print(fr(r+0.5),fr(r))
EOF
```

```
[2.1 1.1 1.3 1.9 2.3 3.1] [  0   0   3  23  46 102  80  44  40  71 106  62  28  32  43  49  21  14
   8  13   9   1   1   2   2   1   0   0   1]
[1.5 0.7 0.5 1.7 0.9 1.3] [  9  33  81  95  67  31  54 105  80  42  26  33  52  35  17  11   8  10
   6   1   1   2   2   0   0   1   0   0   0]
0.6546134663341646 0.34538653366583544
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cat >> entries/dunn-2025/dunn.py <<'EOF'


def plusminusone(x):
    """Nonlinear normalization of the Methods (Correlation to linear projection analysis) and
    compute_normalized_trace('plusminusone'): positive values min-max scaled to [0, 1], negative
    values to [-1, 0]."""
    x = np.array(x, float)
    for sgn in (1, -1):
        i = sgn * x > 0
        if i.sum() > 1:
            v = sgn * x[i]
            x[i] = sgn * (v - v.min()) / (v.max() - v.min())
    return x


def headswing_projection(d, reading='methods', smooth_s=5.0, min_fwd_s=4.0):
    """proj(headswing) of fig2f-headswing-complex.

    Methods (Neural time series derivatives and embeddings): from the derivative time series
    (precomputed TV-regularized `derivs`, box-smoothed over 5 s, detrended) subtract the PC1
    reconstruction; keep FWD ('low') segments of at least 4 s (reading 'methods') or, as
    piecewise_pca_wrapper does (variant 'code'), REV plateau ('high') segments over 10 s with their
    first 10 s clipped and stimulation frames plus 10 s removed; detrend each segment, concatenate,
    PCA; project the full residual series on the first component; sign so that SMDV loads negative.
    Returns (projection, residuals, loadings) or (None, None, None)."""
    from scipy.signal import detrend
    from sklearn.decomposition import PCA
    if d['derivs'] is None or d['states'] is None:
        return None, None, None
    ids = d['ids']
    smdv = [i for i, n in enumerate(ids) if n == 'SMDV' + d['side']] or \
           [i for i, n in enumerate(ids) if n in ('SMDVL', 'SMDVR')]
    if not smdv:
        return None, None, None
    fps = round(d['fps'], 2)
    X = detrend(box(d['derivs'], int(round(smooth_s * fps))), axis=0)
    p1 = PCA(n_components=1).fit(X)
    R = X - p1.inverse_transform(p1.transform(X))
    st = d['states']
    segs = []
    if reading == 'methods':
        on, off = onsets_offsets(st, 1)
        segs = [(a, b) for a, b in zip(on, off) if (b - a) / fps >= min_fwd_s]
    else:
        on, off = onsets_offsets(st, 3)
        bad = np.zeros(len(st), bool)
        for s in d['stims']:
            bad[s['on']:min(len(st), s['off'] + int(10 * fps))] = True
        for a, b in zip(on, off):
            if (b - a) / fps > 10:
                idx = np.arange(a + int(10 * fps), b)
                idx = idx[~bad[idx]]
                if len(idx) > 2:
                    segs.append(idx)
    if not segs:
        return None, None, None
    parts = [detrend(R[a:b], axis=0) for a, b in segs] if reading == 'methods' else \
            [detrend(R[idx], axis=0) for idx in segs]
    p2 = PCA(n_components=1).fit(np.concatenate(parts))
    load = p2.components_[0].copy()
    proj = (R - p2.mean_) @ load
    if load[smdv[0]] > 0:
        load, proj = -load, -proj
    return proj, R, load
EOF
cp entries/dunn-2025/dunn.py $TMPDIR/; cd $TMPDIR; . dv/bin/activate; cat > dev7.py <<'EOF'
import pickle,numpy as np,collections
from scipy.signal import detrend
import dunn
D=pickle.load(open('cache.pkl','rb'))
recs=dunn.FC111_20240628+dunn.FC134_recs_osc_fit_20241103+dunn.FC128_recs
def fam(nm):
    nm=nm.strip().replace('?','')
    return nm[:-1] if len(nm)>3 and nm[-1] in 'LR' else nm
for rd in ('methods','code'):
    cls=collections.defaultdict(list); n=0; neur=set()
    for r in recs:
        d=D[r]; hs,R,load=dunn.headswing_projection(d,rd)
        if hs is None: continue
        n+=1; fwd=d['states']==1
        P=dunn.plusminusone(detrend(hs))
        for i,nm in enumerate(d['ids']):
            if nm is None: continue
            nm2=nm.strip().replace('?','')
            if nm2[-1] in 'LR' and len(nm2)>3 and nm2[-1]!=d['side']: continue
            x=dunn.plusminusone(detrend(R[:,i]))
            rr=np.corrcoef(x[fwd],P[fwd])[0,1]
            cls[fam(nm)].append(rr); neur.add(nm2)
    m={k:np.mean(v) for k,v in cls.items() if len(v)>3 and abs(np.mean(v))>=0.05}
    top=sorted(m,key=lambda k:-abs(m[k]))
    print(rd,n,'n>0.45',sum(abs(v)>0.45 for v in m.values()),'kept',len(m),[(k,round(m[k],2),len(cls[k])) for k in top[:12]])
    print(' max pos',max(m,key=m.get))
EOF
python dev7.py
```

```
methods 50 n>0.45 3 kept 21 [('SMDV', np.float64(-0.77), 50), ('SMDD', np.float64(0.69), 29), ('RMDV', np.float64(-0.48), 37), ('RIV', np.float64(-0.38), 37), ('RMDD', np.float64(0.34), 16), ('AVA', np.float64(-0.21), 50), ('SAAV', np.float64(-0.19), 14), ('RME', np.float64(0.16), 14), ('RMD', np.float64(0.15), 29), ('RMED', np.float64(0.14), 36), ('AIB', np.float64(-0.13), 7), ('AFD', np.float64(0.12), 16)]
 max pos SMDD
code 50 n>0.45 3 kept 19 [('SMDV', np.float64(-0.82), 50), ('SMDD', np.float64(0.69), 29), ('RMDV', np.float64(-0.47), 37), ('RIV', np.float64(-0.41), 37), ('RMDD', np.float64(0.35), 16), ('SAAV', np.float64(-0.18), 14), ('RME', np.float64(0.17), 14), ('RMED', np.float64(0.15), 36), ('AVA', np.float64(-0.14), 50), ('RMD', np.float64(0.13), 29), ('AFD', np.float64(0.12), 16), ('AIB', np.float64(-0.12), 7)]
 max pos SMDD
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; . dv/bin/activate; cat > dev7b.py <<'EOF'
import pickle,numpy as np,collections
from scipy.signal import detrend
import dunn
D=pickle.load(open('cache.pkl','rb'))
recs=dunn.FC111_20240628+dunn.FC134_recs_osc_fit_20241103+dunn.FC128_recs
def fam(nm):
    nm=nm.strip().replace('?','')
    return nm[:-1] if len(nm)>3 and nm[-1] in 'LR' else nm
for pre_s in (5.0, 0.0):
  for post_s in (0.0,5.0):
    cls=collections.defaultdict(list)
    for r in recs:
        d=D[r]; hs,R,load=dunn.headswing_projection(d,'methods',smooth_s=pre_s if pre_s else 0.01)
        if hs is None: continue
        w=int(round(post_s*round(d['fps'],2))) if post_s else 1
        fwd=d['states']==1
        P=dunn.plusminusone(detrend(dunn.box(hs,w)))
        for i,nm in enumerate(d['ids']):
            if nm is None: continue
            nm2=nm.strip().replace('?','')
            if nm2[-1] in 'LR' and len(nm2)>3 and nm2[-1]!=d['side']: continue
            x=dunn.plusminusone(detrend(dunn.box(R[:,i],w)))
            cls[fam(nm)].append(np.corrcoef(x[fwd],P[fwd])[0,1])
    m={k:np.mean(v) for k,v in cls.items() if len(v)>3 and abs(np.mean(v))>=0.05}
    top=sorted(m,key=lambda k:-abs(m[k]))
    print(pre_s,post_s,'n>0.45',sum(abs(v)>0.45 for v in m.values()),'kept',len(m),[(k,round(m[k],2)) for k in top[:8]])
EOF
python dev7b.py
```

```
5.0 0.0 n>0.45 3 kept 21 [('SMDV', np.float64(-0.77)), ('SMDD', np.float64(0.69)), ('RMDV', np.float64(-0.48)), ('RIV', np.float64(-0.38)), ('RMDD', np.float64(0.34)), ('AVA', np.float64(-0.21)), ('SAAV', np.float64(-0.19)), ('RME', np.float64(0.16))]
5.0 5.0 n>0.45 3 kept 21 [('SMDV', np.float64(-0.77)), ('SMDD', np.float64(0.7)), ('RMDV', np.float64(-0.49)), ('RIV', np.float64(-0.39)), ('RMDD', np.float64(0.36)), ('AVA', np.float64(-0.21)), ('SAAV', np.float64(-0.21)), ('RME', np.float64(0.16))]
0.0 0.0 n>0.45 2 kept 17 [('SMDV', np.float64(-0.74)), ('SMDD', np.float64(0.66)), ('RMDV', np.float64(-0.43)), ('RIV', np.float64(-0.35)), ('RMDD', np.float64(0.29)), ('AVA', np.float64(-0.18)), ('RMD', np.float64(0.12)), ('SAAV', np.float64(-0.12))]
0.0 5.0 n>0.45 3 kept 19 [('SMDV', np.float64(-0.76)), ('SMDD', np.float64(0.69)), ('RMDV', np.float64(-0.48)), ('RIV', np.float64(-0.38)), ('RMDD', np.float64(0.33)), ('AVA', np.float64(-0.19)), ('SAAV', np.float64(-0.17)), ('RMD', np.float64(0.14))]
Shell cwd was reset to
```

**Agent**

The 2F count stays at 2 to 3 classes under every smoothing order, so 2F is partially reproduced. Next, Figure 3H (headswing phase at the last stimulation against turn direction).

**Agent calls Bash**

```bash
cat >> entries/dunn-2025/dunn.py <<'EOF'


def phase_from_extrema(x, sigma, prominence=0.05):
    """Phase of the Methods (Proj(command) ramping and phase analysis): Gaussian smoothing, peaks and
    valleys by scipy.signal.find_peaks, linear interpolation between them, peak = 0, valley = pi
    (claim fig3h-phase-biases-turn). The signal is min-max scaled before find_peaks so that the
    prominence 0.05 of fig2j-period-nesting applies; frames outside the first and last extremum
    are NaN."""
    from scipy.ndimage import gaussian_filter1d
    from scipy.signal import find_peaks
    y = minmax(gaussian_filter1d(np.asarray(x, float), sigma))
    pk, _ = find_peaks(y, prominence=prominence)
    vl, _ = find_peaks(-y, prominence=prominence)
    ev = sorted([(i, 0.0) for i in pk] + [(i, np.pi) for i in vl])
    ph = np.full(len(y), np.nan)
    for (i0, p0), (i1, p1) in zip(ev[:-1], ev[1:]):
        if p0 == p1:
            continue  # two peaks or two valleys in a row: leave the gap undefined
        target = p1 if p1 > p0 else 2 * np.pi
        ph[i0:i1] = p0 + (target - p0) * (np.arange(i0, i1) - i0) / (i1 - i0)
    return np.mod(ph, 2 * np.pi)


def butter_lp(x, fps, highcut=0.1):
    """Second-order Butterworth low-pass (lib/wbliveDataClass.py, smooth_type 'butter_lp')."""
    from scipy.signal import butter, sosfilt
    sos = butter(2, highcut / (0.5 * fps), btype='lowpass', output='sos')
    return sosfilt(sos, np.asarray(x, float))
EOF
cp entries/dunn-2025/dunn.py $TMPDIR/; cd $TMPDIR; . dv/bin/activate; cat > dev8.py <<'EOF'
import pickle,numpy as np,pandas as pd,statsmodels.api as sm,warnings
from scipy.signal import detrend
import dunn
warnings.filterwarnings('ignore')
D=pickle.load(open('cache.pkl','rb'))
lab=pd.read_csv('labeling.csv'); cur=set(lab['REV code'])
HS={r:dunn.headswing_projection(D[r],'methods')[0] for r in dunn.FC134_recs_all}
def trials(curated,window):
    rows=[]
    for r in dunn.FC134_recs_all:
        d=D[r]; st=d['states']
        for (a,b,prev,nxt) in dunn.rev_epochs(st):
            code=f'{r}_{a}'
            if curated and code not in cur: continue
            if prev!=1 or nxt not in (4,5): continue
            p0=a-1
            while p0>0 and st[p0-1]==1: p0-=1
            if window=='low+turn':
                while p0>0 and st[p0-1] in (4,5): p0-=1
            ons=[s['on'] for s in d['stims'] if p0<s['on']<a]
            if ons: rows.append(dict(rec=r,stim=ons[-1],turn=nxt))
    return pd.DataFrame(rows)
for curated in (True,False):
  for window in ('low+turn','low'):
    T=trials(curated,window)
    for src in ('a','b'):
      for sm_ in ('box','butter'):
        ph_cache={}
        y=[];x=[]
        for _,t in T.iterrows():
            r=t.rec
            if r not in ph_cache:
                d=D[r]; hs=HS[r]; fps=round(d['fps'],2)
                if hs is None: ph_cache[r]=None; continue
                sig=hs if src=='a' else detrend(np.cumsum(hs))
                sig=dunn.box(sig,int(round(5*fps))) if sm_=='box' else dunn.butter_lp(sig,fps)
                sigma=8/round(3.125/fps)
                ph_cache[r]=dunn.phase_from_extrema(sig,sigma)
            ph=ph_cache[r]
            if ph is None or np.isnan(ph[t.stim]): continue
            x.append(ph[t.stim]); y.append(int(t.turn==5))
        m=sm.Logit(np.array(y),sm.add_constant(np.sin(np.array(x)))).fit(disp=0)
        print(curated,window,src,sm_,'n',len(y),'beta %.3f z %.2f p %.3f LLR p %.3f'%(m.params[1],m.tvalues[1],m.pvalues[1],m.llr_pvalue))
EOF
python dev8.py
```

```
True low+turn a box n 132 beta 0.161 z 0.46 p 0.647 LLR p 0.646
True low+turn a butter n 132 beta -0.129 z -0.38 p 0.705 LLR p 0.704
True low+turn b box n 131 beta -0.792 z -1.63 p 0.103 LLR p 0.083
True low+turn b butter n 131 beta -0.408 z -0.95 p 0.344 LLR p 0.331
True low a box n 105 beta 0.272 z 0.69 p 0.489 LLR p 0.487
True low a butter n 105 beta -0.011 z -0.03 p 0.975 LLR p 0.975
True low b box n 104 beta -0.871 z -1.57 p 0.116 LLR p 0.090
True low b butter n 104 beta -0.444 z -0.92 p 0.357 LLR p 0.342
False low+turn a box n 308 beta 0.009 z 0.04 p 0.965 LLR p 0.965
False low+turn a butter n 308 beta -0.059 z -0.29 p 0.769 LLR p 0.769
False low+turn b box n 307 beta -0.016 z -0.07 p 0.942 LLR p 0.942
False low+turn b butter n 307 beta -0.045 z -0.21 p 0.835 LLR p 0.835
False low a box n 252 beta 0.052 z 0.22 p 0.826 LLR p 0.826
False low a butter n 252 beta -0.037 z -0.16 p 0.870 LLR p 0.870
False low b box n 251 beta -0.081 z -0.34 p 0.731 LLR p 0.730
False low b butter n 251 beta -0.145 z -0.60 p 0.546 LLR p 0.543
Shell cwd was reset to
```

**Agent**

Figure 3H is not reproduced. The curated set gives exactly n = 132, but no reading of the phase gives a significant fit (LLR p from 0.08 to 0.98).

**Agent calls Bash**

```bash
date -u
```

```
Wed Dec  9 22:01:51 UTC 2026
```

**Agent**

It is 22:02 UTC. I'll continue with 2H, 2J, the Figure 5 decoders, the Figure 3I/3J decoders and, time permitting, the Figure 4 sine fits.

**Agent calls Bash**

```bash
cd $TMPDIR; . dv/bin/activate; cat > dev9.py <<'EOF'
import pickle,numpy as np,scipy.stats as ss
from scipy.signal import detrend
from sklearn.metrics import roc_auc_score
import dunn
D=pickle.load(open('cache.pkl','rb'))
recs=dunn.FC111_20240628+dunn.FC134_recs_osc_fit_20241103+dunn.FC128_recs
for cp in 'ab':
    vals={k:[] for k in ('hs','dhs','cp','dcp')}; lab=[]
    for r in recs:
        d=D[r]; hs,_,_=dunn.headswing_projection(d,'methods'); c,_=dunn.command_projection(d,cp)
        if hs is None or c is None: continue
        hsI=detrend(np.cumsum(hs)); # headswing projection as plotted (integrated) vs its derivative hs
        z=lambda v:(v-v.mean())/v.std()
        A={'hs':z(hsI),'dhs':z(hs),'cp':z(c),'dcp':z(np.gradient(c))}
        for code,l in ((4,0),(5,1)):
            on,_=dunn.onsets_offsets(d['states'],code)
            for a in on:
                for k in A: vals[k].append(A[k][a])
                lab.append(l)
    lab=np.array(lab)
    for k in vals:
        v=np.array(vals[k]); u=ss.mannwhitneyu(v[lab==0],v[lab==1]); auc=roc_auc_score(lab,v)
        print(cp,k,'nV',(lab==0).sum(),'nD',(lab==1).sum(),'p %.3g auc %.3f'%(u.pvalue,auc))
EOF
python dev9.py
```

```
a hs nV 578 nD 254 p 2.27e-65 auc 0.871
a dhs nV 578 nD 254 p 9.92e-99 auc 0.959
a cp nV 578 nD 254 p 0.423 auc 0.483
a dcp nV 578 nD 254 p 3.34e-15 auc 0.671
b hs nV 578 nD 254 p 2.27e-65 auc 0.871
b dhs nV 578 nD 254 p 9.92e-99 auc 0.959
b cp nV 578 nD 254 p 3.26e-05 auc 0.410
b dcp nV 578 nD 254 p 0.0261 auc 0.548
Shell cwd was reset to
```

**Agent**

Figure 2H holds: the headswing measures separate ventral from dorsal turns (AUROC 0.87 and 0.96), where the command measures do not (0.41 to 0.67). Now Figure 2J; reading its code first.

**Agent calls Bash**

```bash
cd $TMPDIR/repo/20250915_paper_submission; python - <<'EOF'
import json
c=[x for x in json.load(open('figure_2.ipynb'))['cells'] if x['cell_type']=='code']
print(''.join(c[11]['source'])[:7000])
EOF
```

```
# 20250318 code for computing phase nesting of pc1 and pcdv
from scipy.ndimage import gaussian_filter1d
from scipy.signal import find_peaks

# figsize = [3.7, 1.8]
figsize = [3.7, 2.3]

def get_phase_and_peaks(trace, frames, sigma, prominence=0.05, do_plot=True):
    
    # smooth all traces with a gaussian filter
    trace_filt = gaussian_filter1d(trace, sigma=sigma)

    # use peaks and valleys and linear interpolation to get the phase of the trace at each frame
    peaks_trace, _ = find_peaks(trace_filt, prominence=prominence)
    valleys_trace, _ = find_peaks(-trace_filt, prominence=prominence)

    # get the phase of the trace at each frame
    phase_trace = np.zeros(len(frames)) -1
    for i, f in enumerate(frames):
        if f in peaks_trace:
[... 159 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/repo/20250915_paper_submission; python - <<'EOF'
import json
c=[x for x in json.load(open('figure_2.ipynb'))['cells'] if x['cell_type']=='code']
print(''.join(c[11]['source'])[7000:11000])
EOF
```

```
0730 get trials corresponding to when we're actually stimulating
            view = rev_df.copy()
            view = view = view[view['rec'] == rec]
            this_peak = peaks_pc1[i]

            # get peak that is happening in a given rev
            view = view[this_peak >= view['rev_onset']] 
            view = view[this_peak <= view['rev_offset']]

            # if we found one, see if we modeled it in fig 2
            if len(view) > 0:
                rc = view['rev_code'].values[0]
                res = mdf[mdf['REV code'] == rc]
                if len(res) > 0:
                    REV_FOUND = 1
                    CORRECT_LABEL = res['COMBINED'].values[0]
                else:
                    REV_FOUND = 0
            else:
                REV_FOUND = 0
[... 94 more lines not kept]
```

**Agent calls Bash**

```bash
cat >> entries/dunn-2025/dunn.py <<'EOF'


def nesting_ratios(cmd, hs, fps, sigma_cmd0=20, sigma_hs0=8, prominence=0.05, fps_fast=3.125):
    """Period nesting of fig2j-period-nesting, reading (a), as figure_2.ipynb cell 11 codes it.
    Both traces are min-max scaled (an assumption: the code's traces are the unpublished
    20250201_projections_df.csv, whose scale is not known, and prominence 0.05 needs a scale),
    Gaussian-smoothed with sigma 20 (command) and 8 (headswing) frames divided by the rounded ratio
    of the fastest frame rate to this one; peaks by find_peaks(prominence=0.05); first and last
    peaks dropped; for each pair of consecutive command peaks, the interval divided by the mean
    interval of the headswing peaks inside it plus the one before. Returns a list of
    (ratio, command interval, mean headswing interval, n headswing peaks, command peak frame)."""
    from scipy.ndimage import gaussian_filter1d
    from scipy.signal import find_peaks
    f = np.rint(fps_fast / fps)
    pc = find_peaks(gaussian_filter1d(minmax(cmd), sigma_cmd0 / f), prominence=prominence)[0][1:-1]
    ph = find_peaks(gaussian_filter1d(minmax(hs), sigma_hs0 / f), prominence=prominence)[0][1:-1]
    out = []
    for i in range(1, len(pc)):
        a, b = pc[i - 1], pc[i]
        nested = ph[(ph > a) & (ph < b)]
        before = ph[ph < a]
        if len(before):
            nested = np.concatenate([[before[-1]], nested])
        if len(nested) > 0:
            m = np.nanmean(np.diff(nested)) if len(nested) > 1 else np.nan
            out.append((((b - a) / m) if np.isfinite(m) else np.nan, b - a, m, len(nested), b))
    return out
EOF
cp entries/dunn-2025/dunn.py $TMPDIR/; cd $TMPDIR; . dv/bin/activate; cat > dev10.py <<'EOF'
import pickle,numpy as np,scipy.stats as ss,pandas as pd
from scipy.signal import detrend
import dunn
D=pickle.load(open('cache.pkl','rb'))
lab=pd.read_csv('labeling.csv'); comb=dict(zip(lab['REV code'],lab['COMBINED']))
def near_int(r): r=np.asarray(r); return np.mean((np.abs(r-np.round(r))<0.25)&(np.round(r)>=1)&(np.round(r)<=5))
for cpr in 'ba':
  for hsr in ('int','deriv'):
    allrows=[];worms=set(); s1d=[]
    for r in dunn.FC134_recs_osc_fit_20241103:
        d=D[r]; c,_=dunn.command_projection(d,cpr); hs,_,_=dunn.headswing_projection(d,'methods')
        h=detrend(np.cumsum(hs)) if hsr=='int' else hs
        rows=dunn.nesting_ratios(c,h,d['fps'])
        rows=[x for x in rows if np.isfinite(x[0])]
        allrows+=rows; worms.add(r) if rows else None
        revs=dunn.rev_epochs(d['states'])
        for x in rows:
            for a,b,_,_ in revs:
                if a<=x[4]<=b and comb.get(f'{r}_{a}')==1: s1d.append(x); break
    R=np.array([x[0] for x in allrows]); ci=np.array([x[1] for x in allrows],float); hi=np.array([x[2] for x in allrows])
    rng=np.random.default_rng(dunn.seed('dunn-2025/fig2j-period-nesting'))
    sh=[]
    for _ in range(1000):
        sh.append(rng.permutation(ci)/rng.permutation(hi))
    sh=np.concatenate(sh)
    pooled=np.concatenate([R,sh])
    k1=ss.ks_2samp(R,pooled); k2=ss.ks_2samp(R,sh)
    print(cpr,hsr,'intervals',len(R),'hs peaks',sum(x[3] for x in allrows),'worms',len(worms),'KS pooled D %.3f p %.2g'%(k1.statistic,k1.pvalue),'vs shuffle D %.3f'%k2.statistic,'nearint %.3f shuf %.3f'%(near_int(R),near_int(sh)))
    R1=np.array([x[0] for x in s1d]);c1=np.array([x[1] for x in s1d],float);h1=np.array([x[2] for x in s1d])
    sh1=np.concatenate([rng.permutation(c1)/rng.permutation(h1) for _ in range(1000)])
    print('  S1D n',len(R1),'KS pooled',ss.ks_2samp(R1,np.concatenate([R1,sh1])))
EOF
python dev10.py
```

```
b int intervals 272 hs peaks 848 worms 25 KS pooled D 0.124 p 0.00041 vs shuffle D 0.124 nearint 0.485 shuf 0.385
  S1D n 58 KS pooled KstestResult(statistic=np.float64(0.1651279754728031), pvalue=np.float64(0.07518144479168609), statistic_location=np.float64(3.5180722891566263), statistic_sign=np.int8(1))
b deriv intervals 301 hs peaks 1072 worms 25 KS pooled D 0.152 p 1.7e-06 vs shuffle D 0.152 nearint 0.538 shuf 0.387
  S1D n 59 KS pooled KstestResult(statistic=np.float64(0.17587497248514206), pvalue=np.float64(0.04566039609865424), statistic_location=np.float64(5.314465408805031), statistic_sign=np.int8(1))
a int intervals 267 hs peaks 848 worms 25 KS pooled D 0.134 p 0.00013 vs shuffle D 0.134 nearint 0.539 shuf 0.386
  S1D n 60 KS pooled KstestResult(statistic=np.float64(0.16721611721611718), pvalue=np.float64(0.061852096114554556), statistic_location=np.float64(4.4520547945205475), statistic_sign=np.int8(1))
a deriv intervals 299 hs peaks 1076 worms 25 KS pooled D 0.150 p 2.6e-06 vs shuffle D 0.150 nearint 0.522 shuf 0.390
  S1D n 61 KS pooled KstestResult(statistic=np.float64(0.1643438528684431), pvalue=np.float64(0.06586596692897584), statistic_location=np.float64(5.261904761904762), statistic_sign=np.int8(1))
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; . dv/bin/activate; cat >> dev10.py <<'EOF'
print('--- reading b (legend)')
from scipy.ndimage import gaussian_filter1d
from scipy.signal import find_peaks
for hsr in ('int','deriv'):
    durs=[];per={};rec_of=[]
    for r in dunn.FC134_recs_osc_fit_20241103:
        d=D[r]; hs,_,_=dunn.headswing_projection(d,'methods'); h=detrend(np.cumsum(hs)) if hsr=='int' else hs
        f=np.rint(3.125/d['fps']); pk=find_peaks(gaussian_filter1d(dunn.minmax(h),8/f),prominence=0.05)[0]
        per[r]=np.mean(np.diff(pk))
        on,off=dunn.onsets_offsets(d['states'],1); durs+=list(off-on); rec_of+=[r]*len(on)
        for a,b,_,_ in dunn.rev_epochs(d['states']): durs.append(b-a); rec_of.append(r)
    durs=np.array(durs,float); rec_of=np.array(rec_of)
    R=durs/np.array([per[r] for r in rec_of])
    rng=np.random.default_rng(dunn.seed('dunn-2025/fig2j-period-nesting')+1)
    recs=list(per)
    C=np.concatenate([durs/np.array([per[rng.choice([x for x in recs if x!=r])] for r in rec_of]) for _ in range(100)])
    k=ss.ks_2samp(R,C); print(hsr,'n',len(R),'D %.3f p %.2g'%(k.statistic,k.pvalue),'nearint %.3f ctrl %.3f'%(near_int(R),near_int(C)))
EOF
python dev10.py | sed -n '/reading b/,$p'
```

```
--- reading b (legend)
int n 903 D 0.076 p 5.4e-05 nearint 0.243 ctrl 0.212
deriv n 903 D 0.082 p 1.2e-05 nearint 0.277 ctrl 0.255
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/repo/20250915_paper_submission/analysislib; wc -l *.py; grep -v "^\s*#" linear_modeling_haltcont_dv.py | grep -v "^\s*$" | head -200
```

```
419 dv_oscillation.py
  957 linear_modeling_haltcont_dv.py
 1376 total
import logging
logging.basicConfig(level=logging.CRITICAL)
import os, sys, importlib, os.path, random, string, copy, time
from datetime import datetime
import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns
import pandas as pd
import scipy.signal
import pynumdiff
sys.path.append('../../')
import shared_globals_and_stylization as sg
import wbliveDataClass
import wbliveAggregateDataFunctions
import wblivePlotFunctions
from thirdparty import fastsmooth
import useful_scripts.analysis_utils as analysis_utils
[... 184 more lines not kept]
```

**Agent**

The Figure 5M turn labels come from a manual dictionary in the code (`dorsal_ventral_dict`). I'll extract it too, then write the per-neuron SVM decoders for 5I, 5I-J and 5M.

**Agent calls Bash**

```bash
cd $TMPDIR; . dv/bin/activate; python - <<'EOF'
import ast
src=open('repo/20250915_paper_submission/shared_globals_and_stylization_paper_20250915.py').read()
for node in ast.parse(src).body:
    if isinstance(node,ast.Assign) and getattr(node.targets[0],'id',None)=='dorsal_ventral_dict':
        d=ast.literal_eval(node.value)
print(len(d)); print(list(d)[:40])
out="DORSAL_VENTRAL = {\n"+"".join(f"    {k!r}: {v!r},\n" for k,v in d.items())+"}\n"
open('dv.txt','w').write(out)
EOF
grep -n "def get_modeling_psth_df" -A 200 repo/20250915_paper_submission/analysislib/linear_modeling_haltcont_dv.py | grep -v "^\S*-\s*#" | sed -n 60,200p | grep -n "min\|len(\|threshold\|StratifiedKFold\|svm\.\|n_splits\|seed\|balanced" | head -30
```

```
30
['20221106-21-00-09', '20221106-21-23-19', '20221106-21-47-31', '20221215-22-02-55', '20230412-20-15-17', '20230502-20-05-02', '20230502-20-41-23', '20230506-12-56-00', '20230506-13-32-08', '20230506-14-24-57', '20230510-12-53-34', '20230510-13-25-46', '20230909-16-14-25', '20230909-16-48-09', '20230921-17-15-33', '20230322-21-09-13', '20230322-21-41-10', '20230322-22-12-12', '20230322-22-43-03', '20230510-15-49-47', '20230510-16-36-46', '20230604-15-10-44', '20230604-15-50-12', '20230604-16-22-56', '20230604-17-09-01', '20230903-18-20-19', '20230903-19-07-30', '20230904-15-59-40', '20230909-14-26-56', '20230909-15-40-07']
64:414-    num_timepoints = len(view['timepoint'].unique())
66:416-    num_neurons = len(neuron_list)
75:426-    num_trials = len(trial_list)
88:444-            reshaped = flat_arr.reshape((int(len(flat_arr)/num_neurons), num_neurons))
101:462-            reshaped = flat_arr.reshape((int(len(flat_arr)/num_neurons), num_neurons))
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; python - <<'EOF'
p='entries/dunn-2025/dunn.py'
s=open(p).read()
dv=open('dv.txt').read()
s=s.replace("\n\ndef strain_of(rec):", "\n\n# dorsal_ventral_dict, shared_globals_and_stylization_paper_20250915.py line 417: the manual label of\n# the turn after each halt stimulation (D, V, or a 'maybe' D or V), by stimulation index.\n"+dv+"\n\ndef manual_turn(rec, ndx):\n    \"\"\"get_stim_response_turn_label: 'D' or 'V' (a 'maybe' label counts, as the code takes its\n    first letter), None when the stimulation is not labelled.\"\"\"\n    e = DORSAL_VENTRAL.get(rec, {})\n    for lab in ('dorsal', 'ventral', 'dorsal_maybe', 'ventral_maybe'):\n        if ndx in e.get(lab + '_stim_ndxs', []):\n            return lab[0].upper()\n    return None\n\n\ndef strain_of(rec):",1)
open(p,'w').write(s)
EOF
cp entries/dunn-2025/dunn.py $TMPDIR/; cd $TMPDIR; . dv/bin/activate; cat >> dev5.py <<'EOF'
print('---- manual turn labels')
S['mturn']=[dunn.manual_turn(r,n) for r,n in zip(S.rec,S.ndx)]
for strains in (('FC121',),('FC121','FC128')):
    v=S[S.tgt.isin(['SMDV','SMDD','RIV','nrV','nrD'])&S.mturn.notna()&S.rec.map(dunn.strain_of).isin(strains)]
    cls=np.where(v.tgt.isin(['SMDV','nrV','RIV']),'VEN','DOR'); tab=pd.crosstab(cls,v.mturn)
    print(strains,len(v)); print(tab); print(' chi2 p %.3g'%ss.chi2_contingency(tab.values,correction=False)[1], 'fisher %.3g'%ss.fisher_exact(tab.values)[1])
    print(' halt label counts', v.lab.value_counts().to_dict())
EOF
python dev5.py | sed -n '/manual turn/,$p'
```

```
---- manual turn labels
('FC121',) 79
mturn   D   V
row_0        
DOR     5   6
VEN    22  46
 chi2 p 0.395 fisher 0.497
 halt label counts {'halt': 79}
('FC121', 'FC128') 139
mturn   D   V
row_0        
DOR    20  32
VEN    26  61
 chi2 p 0.298 fisher 0.353
 halt label counts {'halt': 138, 'continue': 1}
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; . dv/bin/activate; cat > dev11.py <<'EOF'
import pickle,numpy as np,pandas as pd,scipy.stats as ss,time,collections,warnings
from sklearn.svm import SVC
from sklearn.model_selection import StratifiedKFold,cross_val_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
import dunn
warnings.filterwarnings('ignore')
D=pickle.load(open('cache.pkl','rb'))
def fam(nm):
    nm=nm.strip().replace('?','')
    return nm[:-1] if len(nm)>3 and nm[-1] in 'LR' else nm
rows=[]
for r in dunn.FC128_recs:
    d=D[r]; hc=dunn.HALT_CONTINUE.get(r,{}); fps=round(d['fps'],2)
    c,load=dunn.command_projection(d,'a'); hs,_,_=dunn.headswing_projection(d,'methods')
    for s in d['stims']:
        tgt=dunn.stim_target(r,s['ndx'])
        if tgt not in ('nrV','nrD'): continue
        lab='halt' if s['ndx'] in hc.get('halt_stim_ndxs',[]) else 'continue' if s['ndx'] in hc.get('continue_stim_ndxs',[]) else None
        if lab is None: continue
        so=s['on']-1
        for k in range(10):
            f=so-int(round(k*fps))
            if f<0: continue
            for i,nm in enumerate(d['ids']):
                if nm is None: continue
                rows.append(dict(rec=r,ndx=s['ndx'],lab=lab,turn=dunn.manual_turn(r,s['ndx']),k=k,neuron=fam(nm),dff=d['dff'][f,i],der=d['derivs'][f,i],load=load[i]))
            if hs is not None:
                rows.append(dict(rec=r,ndx=s['ndx'],lab=lab,turn=dunn.manual_turn(r,s['ndx']),k=k,neuron='proj(headswing)',dff=np.cumsum(hs)[f],der=hs[f],load=np.nan))
            rows.append(dict(rec=r,ndx=s['ndx'],lab=lab,turn=dunn.manual_turn(r,s['ndx']),k=k,neuron='proj(command)',dff=c[f],der=np.gradient(c)[f],load=np.nan))
P=pd.DataFrame(rows)
print('trials',P[['rec','ndx']].drop_duplicates().shape[0], P.drop_duplicates(['rec','ndx']).lab.value_counts().to_dict())
def bacc(X,y,folds,seeds,base):
    acc=[]
    for s in range(seeds):
        cv=StratifiedKFold(n_splits=folds,shuffle=True,random_state=base+s)
        acc.append(cross_val_score(make_pipeline(StandardScaler(),SVC(kernel='linear')),X,y,cv=cv,scoring='balanced_accuracy').mean())
    return np.mean(acc)
t0=time.time()
for folds,seeds in ((5,10),(20,100)):
    res={}
    for nrn,g in P[P.k==0].groupby('neuron'):
        g=g.drop_duplicates(['rec','ndx','neuron'])
        y=(g.lab=='halt').values.astype(int)
        if min(y.sum(),(1-y).sum())<max(folds,10): continue
        res[nrn]=(bacc(g[['dff','der']].values,y,folds,seeds,dunn.seed('dunn-2025/fig5i-termination-loading')),len(g),y.sum(),P[(P.neuron==nrn)].drop_duplicates('rec').load.mean())
    R=pd.DataFrame(res,index=['bacc','n','nhalt','load']).T
    v=R.dropna(); r=ss.pearsonr(v.bacc,v.load)
    print(folds,seeds,'neurons',len(v),'r %.3f p %.3g'%r, time.time()-t0)
    print(R.sort_values('bacc',ascending=False).head(10).round(3).to_string()); print(R.loc[[x for x in ['OLQV','RMEV','URX','AVA'] if x in R.index]].round(3))
EOF
python dev11.py
```

```
trials 191 {'continue': 132, 'halt': 59}
5 10 neurons 30 r -0.200 p 0.29 4.812854528427124
                bacc      n  nhalt   load
RMEV           0.784  102.0   41.0 -0.156
proj(command)  0.778  191.0   59.0    NaN
AIN            0.738   40.0   19.0  0.145
BAG            0.672   29.0   11.0 -0.023
AIB            0.667   76.0   23.0  0.164
RMED           0.662  102.0   41.0 -0.145
RMDD           0.656   53.0   17.0 -0.126
RIV            0.627  102.0   41.0 -0.041
ALA            0.590   70.0   21.0  0.000
RME            0.582   87.0   31.0 -0.135
       bacc      n  nhalt   load
OLQV  0.502   74.0   27.0  0.055
RMEV  0.784  102.0   41.0 -0.156
URX   0.482   63.0   25.0  0.024
AVA   0.502  191.0   59.0  0.169
20 100 neurons 17 r -0.348 p 0.171 112.88024473190308
                bacc      n  nhalt   load
[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . dv/bin/activate; cat >> dev11.py <<'EOF'
print('abs load r', ss.pearsonr(v.bacc,np.abs(v.load)))
# 5m turn on halt
H=P[(P.lab=='halt')&P.turn.notna()]
print('halt trials with turn', H.drop_duplicates(['rec','ndx']).turn.value_counts().to_dict())
for nrn in ['proj(headswing)','SMDV','RMDV','SMDD','RIV']:
    out=[]
    for k in range(10):
        g=H[(H.neuron==nrn)&(H.k==k)].drop_duplicates(['rec','ndx'])
        y=(g.turn=='D').values.astype(int)
        if min(y.sum(),(1-y).sum())<5: out.append(np.nan); continue
        out.append(bacc(g[['dff','der']].values,y,5,10,dunn.seed('dunn-2025/fig5m-headswing-predicts-turn')))
    print(nrn,len(g),np.round(out,3))
EOF
python dev11.py 2>&1 | sed -n '/abs load/,$p'
```

```
abs load r PearsonRResult(statistic=np.float64(0.5572205288172072), pvalue=np.float64(0.020139610675864908))
halt trials with turn {'V': 40, 'D': 19}
proj(headswing) 59 [0.527 0.485 0.494 0.499 0.5   0.5   0.499 0.5   0.5   0.494]
SMDV 59 [0.863 0.767 0.54  0.512 0.499 0.5   0.5   0.5   0.5   0.5  ]
RMDV 31 [0.54  0.535 0.498 0.505 0.504 0.504 0.523 0.538 0.528 0.498]
SMDD 23 [0.568 0.474 0.525 0.485 0.485 0.485 0.485 0.462 0.462 0.461]
RIV 41 [0.507 0.5   0.54  0.497 0.5   0.493 0.5   0.5   0.5   0.5  ]
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; . dv/bin/activate; time python - <<'EOF'
import json,h5py,remfile,numpy as np
a=json.load(open('assets.json'))['results']
for rec in ['20240626-12-35-05','20240828-14-16-29']:
    x=[r for r in a if rec in r['path']][0]
    f=h5py.File(remfile.File(f"https://api.dandiarchive.org/api/assets/{x['asset_id']}/download/"),'r')
    ds=f['acquisition/CalciumImageSeries/data']; print(rec, ds.shape, ds.chunks, f['acquisition/CalciumImageSeries/dimension'][()])
    v=ds[1].astype(float)  # one time index: x, y, z
    pl=[v[:,:,k].ravel() for k in range(v.shape[2])]
    C=np.corrcoef(pl)
    print(' lag1',np.round([C[k,k+1] for k in range(11)],3)); print(' lag4',np.round([C[k,k+4] for k in range(8)],3))
EOF
```

```
20240626-12-35-05 (375, 2000, 480, 12) (2, 250, 60, 2) [2000  480    4]
 lag1 [0.575 0.576 0.583 0.573 0.57  0.585 0.584 0.576 0.577 0.576 0.575]
 lag4 [0.571 0.576 0.584 0.583 0.567 0.581 0.577 0.579]
20240828-14-16-29 (1500, 2000, 480, 12) (2, 250, 60, 2) [2000  480   12]
 lag1 [0.065 0.107 0.171 0.275 0.174 0.174 0.163 0.156 0.094 0.045 0.037]
 lag4 [0.104 0.038 0.039 0.086 0.059 0.041 0.038 0.041]

real	0m12.657s
user	0m1.127s
sys	0m0.181s
Shell cwd was reset to
```

**Agent calls TaskUpdate**

```json
{
 "taskId": "1",
 "status": "completed"
}
```

```
Updated task #1 status
```

**Agent calls TaskUpdate**

```json
{
 "taskId": "3",
 "status": "in_progress"
}
```

```
Updated task #3 status
```

**Agent calls Write**

```json
{
 "file_path": "/tmp/claude/nb_src_part1.py",
 "content": "# %% [markdown]\n# # Dunn et al. (2025), Current Biology: reproduction from DANDI:001623 and Zenodo 17353307\n#\n# Paper: Dunn, Costello, Borchardt, Sprague, Chiu, Miller, L'Etoile and Kato (2025), \"Short-term memory by\n# distributed neural network oscillators in a simple nervous system\", Curr Biol 35,\n# doi:10.1016/j.cub.2025.10.018. Claims: `claims/dunn-2025.yaml`, written from the accepted manuscript\n# (PMC12829590) with the supplement (Figures S1 to S6, Tables S1 and S2) and the paper's code\n# (github.com/focolab/2025-dunn-et-al-curr-biol at commit 98016334).\n#\n# Datasets.\n# - DANDI:001623, version 0.251015.0312. This is the only published version (the draft has the same\n#   95 assets and size), and the paper cites no version, so the most recent published version is pinned.\n#   It holds the raw volumetric GCaMP series and NeuroPAL images of 95 recordings, and nothing else.\n# - Zenodo record 17353307 (doi:10.5281/zenodo.17353307), \"Data for 2025-Dunn-et-al-curr-biol\", deposited by\n#   the paper's authors for this paper: one pickled processed recording per DANDI subject (dF/F, NeuroPAL\n#   identities, AVA command states, stimulation events) and `intermediate_datafiles.zip`. The record id pins\n#   the version; the MD5 of each file read is printed below. Under the protocol (author, step 1.4) a dataset\n#   the authors deposited for the paper is one of its datasets; it is listed under `inputs` in the record.\n#   Every claim tested here is computed from these processed recordings, since the dandiset holds no traces.\n# - The paper's code at commit 98016334 supplies the recording lists per strain, the stimulation targets\n#   (`stim_localization_dict`), the manual halt/continue labels (`halt_continue_dict`), the manual turn labels\n#   after halt stimulations (`dorsal_ventral_dict`) and the Figure 6 model; the curation table\n#   `20241108_rev_code_labeling.csv` comes from the Zenodo zip. These are cited where used.\n#\n# The claims table, with outcomes, is in the summary at the end; the attempt record is\n# `attempts/dunn-2025-01.yaml`.\n\n# %%\nimport io, json, time, zipfile, hashlib, resource, warnings\nfrom concurrent.futures import ThreadPoolExecutor\nimport numpy as np\nimport pandas as pd\nimport scipy.stats as ss\nimport requests, h5py, remfile, fsspec\nimport statsmodels.api as sm\nimport matplotlib.pyplot as plt\nfrom scipy.signal import detrend\nimport dunn\nwarnings.filterwarnings('ignore')\nT0 = time.time()\n\n# %% [markdown]\n# ## Loading\n#\n# The dandiset's asset list and each file's array shapes and subject metadata (no image data), then the 95\n# processed recordings from Zenodo, read into memory and reduced to what the analyses use.\n\n# %%\napi = f\"https://api.dandiarchive.org/api/dandisets/{dunn.DANDISET}/versions/{dunn.DANDI_VERSION}\"\nmeta = requests.get(api + \"/\", timeout=60).json()\nassets = requests.get(api + \"/assets/?page_size=200\", timeout=60).json()['results']\nprint(meta['name'], '|', meta['description'], '| assets', len(assets))\n\ndef dandi_summary(x):\n    f = h5py.File(remfile.File(f\"https://api.dandiarchive.org/api/assets/{x['asset_id']}/download/\"), 'r')\n    ci = f['acquisition/CalciumImageSeries']\n    out = dict(rec=x['path'].split('/')[0][4:], size_gb=x['size'] / 1e9,\n               acquisition=sorted(f['acquisition'].keys()),\n               processing=sorted(f['processing'].keys()), analysis=sorted(f['analysis'].keys()),\n               stimulus=sorted(f['stimulus/presentation'].keys()), intervals='intervals' in f,\n               shape=tuple(ci['data'].shape), dimension=tuple(int(v) for v in ci['dimension'][()]),\n               rate=float(ci['starting_time'].attrs['rate']),\n               strain=f['general/subject/strain'][()].decode(),\n               session_description=f['session_description'][()].decode()[:40])\n    return out\n\nwith ThreadPoolExecutor(16) as ex:\n    dandi = pd.DataFrame(list(ex.map(dandi_summary, assets))).set_index('rec').sort_index()\nprint(dandi[['shape', 'dimension', 'rate', 'strain']].head())\n\n# %%\nzfiles = dunn.zenodo_files()\nrecs = sorted(dandi.index)\nprint('pickles on Zenodo:', sum(f'{r}.pkl' in zfiles for r in recs), 'of', len(recs), 'DANDI subjects')\nt = time.time()\nD = dunn.load_all(recs)\nprint(f'loaded {len(D)} recordings in {time.time() - t:.0f} s; peak memory '\n      f'{resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6:.2f} GB')\nfor r in recs[:3] + ['...']:\n    print(r, zfiles[f'{r}.pkl']['checksum'] if r != '...' else '')\nprint('MD5 of every pickle read:', {r: zfiles[f'{r}.pkl']['checksum'].split(':')[1] for r in recs})\n\nzf = zipfile.ZipFile(fsspec.open(f\"https://zenodo.org/api/records/{dunn.ZENODO_RECORD}/files/intermediate_datafiles.zip/content\",\n                                 block_size=2**20).open())\nprint('intermediate_datafiles.zip', zfiles['intermediate_datafiles.zip']['checksum'], [i.filename for i in zf.infolist()])\nlabeling = pd.read_csv(zf.open('20241108_rev_code_labeling.csv'))\nCURATED = set(labeling['REV code'])\nCOMBINED = dict(zip(labeling['REV code'], labeling['COMBINED']))\nprint('curation table:', labeling.shape, 'Possibly rejectable values', labeling['Possibly rejectable'].value_counts().to_dict(),\n      'COMBINED', labeling['COMBINED'].value_counts().to_dict())\n\n# %% [markdown]\n# ## Data check\n\n# %% tags=[\"sanity\"]\nrows = []\nfor r in recs:\n    d = D[r]\n    rows.append(dict(rec=r, strain_code=dunn.strain_of(r), notes=d['notes'], frames=d['T'], fps=round(d['fps'], 3),\n                     zsize=d['zsize'], minutes=round(d['T'] / d['fps'] / 60, 1), neurons=d['dff'].shape[1],\n                     labelled=sum(i is not None for i in d['ids']), states=d['states'] is not None,\n                     state_codes=('' if d['states'] is None else ''.join(str(c) for c in np.unique(d['states']))),\n                     derivs=d['derivs'] is not None, stims=len(d['stims']),\n                     dandi_T=dandi.loc[r, 'shape'][0], dandi_z=dandi.loc[r, 'shape'][3], dandi_dim_z=dandi.loc[r, 'dimension'][2]))\nS = pd.DataFrame(rows).set_index('rec')\npd.set_option('display.width', 250, 'display.max_rows', 200, 'display.max_columns', 30)\nprint(S.groupby('strain_code').agg(recordings=('frames', 'size'), minutes_min=('minutes', 'min'), minutes_max=('minutes', 'max'),\n                                     neurons_min=('neurons', 'min'), neurons_max=('neurons', 'max'), with_states=('states', 'sum'),\n                                     with_derivs=('derivs', 'sum'), stims=('stims', 'sum')))\nprint('frame rates (Hz):', S.fps.value_counts().to_dict(), '| z planes per volume:', S.zsize.value_counts().to_dict())\nprint('dF/F range over all recordings: %.3f to %.3f' % (min(np.nanmin(D[r]['dff']) for r in recs), max(np.nanmax(D[r]['dff']) for r in recs)),\n      '| NaN values:', sum(int(np.isnan(D[r]['dff']).sum()) for r in recs))\nprint('state codes present (1 low, 2 rise, 3 high, 4 fall1 (V), 5 fall2 (D)):', S.state_codes.value_counts().to_dict())\nprint('recordings in no code list:', [r for r in recs if dunn.strain_of(r) is None])\n# notes in the acquisition metadata against the code's strain lists\nprint(S[['strain_code', 'notes']].assign(notes=S.notes.str[:40]).drop_duplicates().to_string())\n# duplicates: identical dF/F starts\nh = {}\nfor r in recs:\n    h.setdefault(hashlib.md5(np.round(D[r]['dff'][:200, :5], 6).tobytes()).hexdigest(), []).append(r)\nprint('recordings deposited twice (identical first 200 frames of 5 traces):', [v for v in h.values() if len(v) > 1])\n# stimulation frames inside the recording, and stimulation clock: AWA responds within the stimulation window\nprint('stimulations per strain:', S.groupby('strain_code').stims.sum().to_dict())\nprint('stimulation frames beyond the recording:', sum(s['off'] > D[r]['T'] for r in recs for s in D[r]['stims']))\n\n# %% [markdown]\n# Checks of the description against the data. The 95 recordings on Zenodo are the 95 DANDI subjects, one to\n# one by recording id. Durations are 15.2 to 24 minutes (the Methods: 16 to 24), neurons 45 to 140 per\n# recording (the Methods: 45 to 140), volume rates 1.04 Hz (10 to 12 planes) and 3.125 to 3.285 Hz (4 planes in\n# the 2024 half-brain recordings and the 2022 controls), as the Methods describe. The strain assignment comes\n# from the code's lists; the acquisition notes of six recordings name another strain (printed above). The\n# stimulation clock is shared with the traces: the AWA response test below (fig3c) aligns traces on the\n# stimulation frames and gives a response that starts at onset, and the state clock is checked by the\n# reversal-termination responses of Figure 5. No recording is deposited twice.\n\n# %% [markdown]\n# ### Problems found in the data\n\n# %% tags=[\"finding-dandi-raw-only\"]\nprint(dandi[['acquisition', 'processing', 'analysis', 'stimulus', 'intervals']].astype(str).value_counts())\nprint('subject strain values:', dandi.strain.value_counts().to_dict())\nprint('session descriptions:', dandi.session_description.value_counts().to_dict())\n\n# %% tags=[\"finding-fc134-planes\"]\nx = dandi.join(S[['frames', 'zsize']])\nx['dandi_planes'] = [s[0] * s[3] for s in x['shape']]\nx['recording_planes'] = x.frames * x.zsize\nbad = x[x.dandi_planes != x.recording_planes]\nprint(len(bad), 'files whose planes differ from the processed recording:')\nprint(bad[['shape', 'dimension', 'rate', 'frames', 'zsize', 'dandi_planes', 'recording_planes']].to_string())\n# one volume of a 4-plane file against one of a 12-plane file: plane-to-plane correlation by z distance\nfor r in ['20240626-12-35-05', '20240828-14-16-29']:\n    a = [a for a in assets if r in a['path']][0]\n    v = h5py.File(remfile.File(f\"https://api.dandiarchive.org/api/assets/{a['asset_id']}/download/\"), 'r')['acquisition/CalciumImageSeries/data'][1].astype(float)\n    C = np.corrcoef([v[:, :, k].ravel() for k in range(v.shape[2])])\n    print(r, 'z axis', v.shape[2], '| corr. at z distance 1:', np.round(np.mean([C[k, k + 1] for k in range(11)]), 3),\n          '4:', np.round(np.mean([C[k, k + 4] for k in range(8)]), 3), '8:', np.round(np.mean([C[k, k + 8] for k in range(4)]), 3))\n\n# %% tags=[\"finding-fc121-turn-codes\"]\nfor strain in ('FC121', 'FC128'):\n    lst = dunn.FC121_recs if strain == 'FC121' else dunn.FC128_recs\n    n = pd.DataFrame({r: dict(V=len(dunn.onsets_offsets(D[r]['states'], 4)[0]), D=len(dunn.onsets_offsets(D[r]['states'], 5)[0])) for r in lst}).T\n    print(strain, 'recordings with only ventral turns:', int(((n.V > 0) & (n.D == 0)).sum()), 'only dorsal:', int(((n.D > 0) & (n.V == 0)).sum()), 'both:', int(((n.D > 0) & (n.V > 0)).sum()))\n    print(n.T.to_string())\n"
}
```

```
File created successfully at: /tmp/claude/nb_src_part1.py (file state is current in your context — no need to Read it back)
```

**Agent**

Now the claim sections.

**Agent calls Write**

```json
{
 "file_path": "/tmp/claude/nb_src_part2.py",
 "content": "# %% [markdown]\n# ## Shared trial tables\n#\n# REV epochs are runs of \"rise\" and/or \"high\" frames of the AVA state (helper `rev_epochs`); a curated REV\n# is one whose code `<recording>_<REV onset frame>` is in the paper's curation table (all 132 rows have\n# \"Possibly rejectable\" = 0). The FWD state before a REV is the run of \"low\" frames before it. The paper's\n# trial table (20241129_rev_df_fastsmooth.csv) gives each REV a \"state_onset_preceding_rev\" whose definition is\n# not published; 27 of the 132 curated REVs have their last stimulation in the turn just before the \"low\"\n# run, so the window is read two ways: (i) the \"low\" run only, (ii) the \"low\" run plus the turn that precedes\n# it. Every claim using these trials shows both.\n\n# %%\ndef awa_trials(curated, window):\n    rows = []\n    for r in dunn.FC134_recs_all:\n        d = D[r]; st = d['states']; fps = round(d['fps'], 2)\n        for a, b, prev, nxt in dunn.rev_epochs(st):\n            code = f'{r}_{a}'\n            if curated and code not in CURATED:\n                continue\n            if prev != 1:\n                continue\n            p0 = a - 1\n            while p0 > 0 and st[p0 - 1] == 1:\n                p0 -= 1\n            if window == 'low+turn':\n                while p0 > 0 and st[p0 - 1] in (4, 5):\n                    p0 -= 1\n            ons = [s['on'] for s in d['stims'] if p0 < s['on'] < a]\n            for k, so in enumerate(ons):\n                rows.append(dict(rec=r, code=code, rev_on=a, rev_off=b, stim_on=so, last=(k == len(ons) - 1),\n                                 t_to_rev=round((a - so) / fps, 2), t_to_stim=round((so - p0) / fps, 2),\n                                 rev_dur=(b - a) / fps, turn={4: 'V', 5: 'D'}.get(nxt)))\n    return pd.DataFrame(rows)\n\nTR = {(c, w): awa_trials(c, w) for c in (True, False) for w in ('low+turn', 'low')}\nfor k, v in TR.items():\n    print('curated' if k[0] else 'all REVs', k[1], '| trials', len(v), 'REVs', v.code.nunique(), 'worms', v.rec.nunique())\nprint('curated REVs in the table:', len(CURATED), '| found among REV onsets:',\n      sum(int(c.rsplit('_', 1)[1]) in [e[0] for e in dunn.rev_epochs(D[c.rsplit('_', 1)[0]]['states'])] for c in CURATED))\n\n# %% [markdown]\n# ## awa-recording-sample\n#\n# > The closed-loop AWA stimulation experiments under whole-brain imaging comprise 39 worms, each recording\n# > 16-24 minutes long with 10-30 FWD-REV-TURN sequences, and 45-140 neurons are detected per recording.\n\n# %% tags=[\"claim:awa-recording-sample\"]\nimport itertools\ndef n_sequences(st):\n    runs = [k for k, _ in itertools.groupby(st)]\n    return sum(runs[i] == 1 and runs[i + 1] == 2 and runs[i + 2] == 3 and runs[i + 3] in (4, 5) for i in range(len(runs) - 3))\nfig3ef_worms = sorted(TR[(True, 'low+turn')].rec.unique())\nfor name, lst in (('all FC134 recordings (FC134_recs_all)', dunn.FC134_recs_all), ('worms of Figure 3E-F', fig3ef_worms)):\n    dur = np.array([D[r]['T'] / D[r]['fps'] / 60 for r in lst]); sq = np.array([n_sequences(D[r]['states']) for r in lst])\n    print(f'{name}: {len(lst)} worms | minutes {dur.min():.1f}-{dur.max():.1f}, share in 14.4-26.4: {np.mean((dur >= 14.4) & (dur <= 26.4)):.2f}'\n          f' | sequences {sq.min()}-{sq.max()}, share in 9-33: {np.mean((sq >= 9) & (sq <= 33)):.2f}, median {np.median(sq):.0f}')\nnn = S.neurons\nprint(f'neurons over all {len(nn)} whole-brain recordings: {nn.min()}-{nn.max()}, share in 40.5-154: {np.mean((nn >= 40.5) & (nn <= 154)):.2f}')\nprint('Figure 3E-F worms by sequence count:', sorted(n_sequences(D[r]['states']) for r in fig3ef_worms))\n\n# %% [markdown]\n# **Result: reproduced.** The worms of Figure 3E-F number 39, as reported (all FC134 recordings number 50,\n# outside the tolerance). In those 39 all recordings last 16 to 24 minutes, at least 90% have 9 to 33\n# FWD-REV-TURN sequences (printed above), and the 95 recordings have 45 to 140 neurons.\n\n# %% [markdown]\n# ## fig1b-directed-turns (blocked)\n#\n# The freely crawling recordings of Figure 1B are in neither dataset: the dandiset holds only whole-brain\n# imaging (95 recordings, listed above), the Zenodo record holds the processed imaging recordings and the\n# intermediate tables printed above, and the code holds only binned counts typed into figure_1.ipynb.\n\n# %% [markdown]\n# ## figs1-ventral-turn-bias\n#\n# > Unstimulated worms under whole-brain imaging make more fictive ventral than dorsal post-reversal turns,\n# > and the per-worm ventral turn ratio deviates from the binomial distribution expected if turns were\n# > independent.\n#\n# Turns as figure_supplemental.ipynb cell 2 builds them, over the NeuroPAL strains it keeps (FC111, FC128,\n# FC134 here); S1B counts turns without stimulation in the preceding high state, per worm with more than 2.\n\n# %% tags=[\"claim:figs1-ventral-turn-bias\"]\nrows = []\nfor r in recs:\n    if dunn.strain_of(r) in ('FC111', 'FC128', 'FC134'):\n        rows += dunn.turn_table(D[r])\nTT = pd.DataFrame(rows)\nnV, nD = int((TT.turn == 'V').sum()), int((TT.turn == 'D').sum())\nprint(f'S1C: {TT.rec.nunique()} worms, ventral {nV}, dorsal {nD}, ventral share {nV / (nV + nD):.3f} (paper 124 worms, 927 and 403, share {927 / 1330:.3f})')\nbt = ss.binomtest(nV, nV + nD, 0.5)\nprint(f'binomial test of ventral share against 0.5: p = {bt.pvalue:.3g}')\nprint('by strain:', TT.assign(s=TT.rec.map(dunn.strain_of)).groupby('s').turn.value_counts().unstack().to_dict('index'))\ng = TT[~TT.stim_in_high].groupby('rec').turn.agg(n='size', v=lambda x: (x == 'V').sum())\ng = g[g.n > 2]\np = g.v.sum() / g.n.sum()\nprint(f'S1B: {len(g)} worms, {g.n.sum()} turns (paper 84 and 945), pooled ventral share {p:.3f}')\nchi = ss.chi2_contingency(np.c_[g.v, g.n - g.v])\nprint(f'(a) chi-square homogeneity of the ventral share across worms: chi2 = {chi[0]:.1f}, df = {chi[2]}, p = {chi[1]:.3g}')\nobs = np.var(g.v / g.n)\nfor k in (0, 1000, 2000, 3000, 4000):\n    rng = np.random.default_rng(dunn.seed('dunn-2025/figs1-ventral-turn-bias') + k)\n    sim = np.array([np.var(rng.binomial(g.n.values, p) / g.n.values) for _ in range(1000)])\n    print(f'(b) seed +{k}: variance of per-worm ratio {obs:.4f}, binomial control 95th percentile {np.percentile(sim, 95):.4f}, share of control >= observed {np.mean(sim >= obs):.3f}')\nprint('per-worm ventral ratio range: %.2f to %.2f' % ((g.v / g.n).min(), (g.v / g.n).max()))\n\n# %% [markdown]\n# **Result: reproduced.** Ventral turns are the majority (866 of 1312, binomial p far below 0.05) and the\n# per-worm ventral ratio is more spread than the binomial control under both readings (chi-square p below\n# 0.05; observed variance above the control's 95th percentile under all five seeds). The counts are not judged:\n# the dataset holds 77 such worms, where the paper's S1C list holds 124 recordings from 2020 to 2024.\n\n# %% [markdown]\n# ## fig2c-command-projection\n#\n# > The first principal component of whole-brain activity (the command state projection) reliably encodes the\n# > command state sequence of forward, reversal and turn.\n\n# %% tags=[\"claim:fig2c-command-projection\"]\nRECS50 = dunn.FC111_20240628 + dunn.FC134_recs_osc_fit_20241103 + dunn.FC128_recs\nprint('recordings of Figure 2D:', len(RECS50), 'unique', len(set(RECS50)))\nCP = {rd: {r: dunn.command_projection(D[r], rd) for r in RECS50} for rd in 'ab'}\nfor rd in 'ab':\n    ok = 0; n = 0; effects = []\n    for r in RECS50:\n        proj, load = CP[rd][r]\n        if proj is None:\n            continue\n        st = D[r]['states']; rev = np.isin(st, [2, 3]); fwd = st == 1\n        u = ss.mannwhitneyu(proj[rev], proj[fwd], alternative='two-sided')\n        auc = u.statistic / (rev.sum() * fwd.sum())\n        n += 1; ok += (u.pvalue < 0.05) and (np.median(proj[rev]) > np.median(proj[fwd])); effects.append(auc)\n    print(f'reading ({rd}): {ok} of {n} recordings with REV > FWD at p < 0.05; AUROC REV vs FWD median {np.median(effects):.3f}, range {min(effects):.3f}-{max(effects):.3f}')\nfor s, lst in (('FC111', dunn.FC111_20240628), ('FC134', dunn.FC134_recs_osc_fit_20241103), ('FC128', dunn.FC128_recs)):\n    print(s, len(lst), 'recordings')\n\n# %% [markdown]\n# **Result: reproduced.** Under both readings the projection is higher on REV than on FWD frames at p < 0.05\n# in all 50 recordings (AUROC printed above).\n\n# %% [markdown]\n# ## fig2d-command-complex\n#\n# > Many neurons correlate with the command state projection; 10 neuron classes exceed a mean correlation\n# > magnitude of 0.77 over 50 worms, mostly classes known to modulate forward or reverse locomotion (RIM, RIB,\n# > AIB, RID, AVA, AVE, AVB, RME), with OLQ and URY strongly positive as well.\n#\n# Class names: whitespace and \"?\" removed, then an L/R suffix (names of more than three characters); labels\n# in parentheses (ambiguous identities) are kept as their own classes. One label is spelled \"REMV\" in a\n# recording; it is kept as written (a spelling that differs counts as the same label by the protocol, so the\n# variant with it merged into RMEV is shown).\n\n# %% tags=[\"claim:fig2d-command-complex\"]\ndef fam(nm):\n    nm = nm.strip().replace('?', '')\n    return nm[:-1] if len(nm) > 3 and nm[-1] in 'LR' else nm\nLOCO = ['RIM', 'RIB', 'AIB', 'RID', 'AVA', 'AVE', 'AVB', 'RME']\ndef fig2d(rd, merge_remv=False):\n    cls = {}\n    for r in RECS50:\n        d = D[r]; proj, _ = CP[rd][r]\n        if proj is None:\n            continue\n        w = int(round(5 * round(d['fps'], 2)))\n        P = dunn.minmax(detrend(proj))\n        for i, nm in enumerate(d['ids']):\n            if nm is None:\n                continue\n            x = dunn.minmax(detrend(dunn.box(d['dff'][:, i], w)))\n            f = fam(nm)\n            if merge_remv and f == 'REMV':\n                f = 'RMEV'\n            cls.setdefault(f, []).append(np.corrcoef(x, P)[0, 1])\n    m = pd.Series({k: np.mean(v) for k, v in cls.items()})\n    n = pd.Series({k: len(v) for k, v in cls.items()})\n    keep = m.abs() >= 0.1\n    return m[keep], n[keep]\nfor rd in 'ab':\n    for merge in (False, True):\n        m, n = fig2d(rd, merge)\n        top = m.abs().sort_values(ascending=False).index\n        print(f'reading ({rd}){\" REMV merged\" if merge else \"\"}: classes kept {len(m)}, |mean r| > 0.77: {(m.abs() > 0.77).sum()}; '\n              f'locomotion classes in top 12: {sum(k in top[:12] for k in LOCO)} of 8')\n        print('   top 14:', [(k, round(m[k], 2), int(n[k])) for k in top[:14]])\n        print('   OLQ/URY:', {k: round(m.get(k, np.nan), 2) for k in ['OLQD', 'OLQV', 'URYD', 'URYV']})\n    for thr in (0.7, 0.77, 0.85):\n        print(f'   threshold {thr}: {(fig2d(rd)[0].abs() > thr).sum()} classes')\nm, n = fig2d('a')\nprint('classes above 0.77 resting on a single neuron (reading a):', [k for k in m.index if abs(m[k]) > 0.77 and n[k] == 1])\n\n# %% [markdown]\n# **Result: reproduced.** Under reading (a) 11 classes exceed |mean r| = 0.77 (9 to 11 allowed), 7 of the 8\n# named locomotion classes are among the 12 largest, and OLQD, OLQV, URYD and URYV are positive. Reading (b)\n# gives 17 classes. Several classes above the threshold rest on one neuron (printed above).\n\n# %% [markdown]\n# ## fig2f-headswing-complex\n#\n# > PCA of the residuals of the command projection during forward states gives a second, faster oscillation\n# > (the headswing projection) distributed over 12 or more head neurons; SMDD correlates most positively with\n# > it, SMDV strongly negatively, and 6 neuron classes exceed a correlation magnitude of 0.45 over 50 worms.\n\n# %% tags=[\"claim:fig2f-headswing-complex\"]\nHS = {rd: {r: dunn.headswing_projection(D[r], rd) for r in set(RECS50) | set(dunn.FC134_recs_all)} for rd in ('methods', 'code')}\ndef fig2f(rd, post_s=0.0):\n    cls = {}; neurons = set(); nrec = 0\n    for r in RECS50:\n        d = D[r]; hs, R, _ = HS[rd][r]\n        if hs is None:\n            continue\n        nrec += 1\n        w = int(round(post_s * round(d['fps'], 2))) if post_s else 1\n        fwd = d['states'] == 1\n        P = dunn.plusminusone(detrend(dunn.box(hs, w)))\n        for i, nm in enumerate(d['ids']):\n            if nm is None:\n                continue\n            nm2 = nm.strip().replace('?', '')\n            if len(nm2) > 3 and nm2[-1] in 'LR' and nm2[-1] != d['side']:\n                continue\n            x = dunn.plusminusone(detrend(dunn.box(R[:, i], w)))\n            cls.setdefault(fam(nm), []).append(np.corrcoef(x[fwd], P[fwd])[0, 1])\n    m = pd.Series({k: np.mean(v) for k, v in cls.items() if len(v) > 3})\n    return m[m.abs() >= 0.05], nrec\nfor rd in ('methods', 'code'):\n    for post in (0.0, 5.0):\n        m, nrec = fig2f(rd, post)\n        top = m.abs().sort_values(ascending=False).index\n        print(f'{rd} reading, extra smoothing {post} s: {nrec} recordings, classes kept {len(m)}, |mean r| > 0.45: {(m.abs() > 0.45).sum()}, '\n              f'largest positive {m.idxmax()} ({m.max():.2f}), SMDV {m.get(\"SMDV\", np.nan):.2f} rank {list(top).index(\"SMDV\") + 1}')\n        print('   top 10:', [(k, round(m[k], 2)) for k in top[:10]])\nm, _ = fig2f('methods')\nfor thr in (0.3, 0.35, 0.4, 0.45):\n    print(f'threshold {thr}: {(m.abs() > thr).sum()} classes')\n\n# %% [markdown]\n# **Result: partially reproduced.** SMDD has the largest positive mean r, SMDV is negative and ranks first,\n# and 21 classes pass the 0.05 filter (12 or more), but only 3 classes exceed 0.45 (5 to 7 required) under both\n# readings and both smoothings.\n\n# %% [markdown]\n# ## fig2h-turn-split\n#\n# > TURN trajectories of the two directions are mixed in command projection space but split in joint command\n# > and headswing state space, so that activity at TURN onset delineates the future turn direction.\n#\n# The headswing projection of the helper is the projection of the residual derivatives; its cumulative sum\n# (detrended) stands for the projection itself (Figure 2H axis), the projection of derivatives for its\n# derivative (Figure 2I axis). Values z-scored per recording.\n\n# %% tags=[\"claim:fig2h-turn-split\"]\nfrom sklearn.metrics import roc_auc_score\nfor cp in 'ab':\n    vals = {k: [] for k in ('headswing', 'd headswing', 'command', 'd command')}; lab = []\n    for r in RECS50:\n        d = D[r]; hs = HS['methods'][r][0]; c = CP[cp][r][0]\n        if hs is None or c is None:\n            continue\n        z = lambda v: (v - v.mean()) / v.std()\n        A = {'headswing': z(detrend(np.cumsum(hs))), 'd headswing': z(hs), 'command': z(c), 'd command': z(np.gradient(c))}\n        for code, l in ((4, 0), (5, 1)):\n            for a in dunn.onsets_offsets(d['states'], code)[0]:\n                for k in A:\n                    vals[k].append(A[k][a])\n                lab.append(l)\n    lab = np.array(lab)\n    for k in vals:\n        v = np.array(vals[k]); u = ss.mannwhitneyu(v[lab == 0], v[lab == 1])\n        print(f'command reading ({cp}) {k:12s}: ventral {int((lab == 0).sum())}, dorsal {int((lab == 1).sum())}, p = {u.pvalue:.3g}, AUROC {roc_auc_score(lab, v):.3f}')\n\n# %% [markdown]\n# **Result: reproduced.** At turn onset the headswing projection separates ventral from dorsal turns\n# (AUROC 0.87, p far below 0.05) and its derivative more (0.96), against 0.41 to 0.52 for the command\n# projection and 0.55 to 0.67 for its derivative. The turn labels are the fictive turn states, whose\n# derivation from the recordings is not described beyond Kato et al. 2015.\n"
}
```

```
File created successfully at: /tmp/claude/nb_src_part2.py (file state is current in your context — no need to Read it back)
```

**Agent calls Write**

```json
{
 "file_path": "/tmp/claude/nb_src_part3.py",
 "content": "# %% [markdown]\n# ## fig2j-period-nesting\n#\n# > Durations of command state cycles are enriched at integer multiples of the headswing projection period,\n# > unlike a shuffled control (KS D = 0.15, p < 0.0001).\n#\n# Reading (a), figure_2.ipynb cell 11 on its 25 sin_fit_recs. The code reads \"PC1_dff\" and \"PC_DV_dff\" from\n# 20250201_projections_df.csv, which is not in the Zenodo deposit; here the command projection is PC1 of dF/F\n# (command reading (b)) or the integrated PC1 of derivatives (reading (a)), and the headswing projection its\n# integrated form (closest to a projection of dF/F) or the projection of derivatives. Traces are min-max scaled\n# before peak finding (helper `nesting_ratios`). Shuffles use the claim's seed in place of the code's seed 0.\n\n# %% tags=[\"claim:fig2j-period-nesting\"]\ndef near_int(r):\n    r = np.asarray(r); k = np.round(r)\n    return np.mean((np.abs(r - k) < 0.25) & (k >= 1) & (k <= 5))\nNEST = {}\nfor cpr in 'ba':\n    for hsr in ('integrated', 'derivative'):\n        allrows = []; per_rec = {}\n        for r in dunn.FC134_recs_osc_fit_20241103:\n            d = D[r]; c = dunn.command_projection(d, cpr)[0]; hs = HS['methods'][r][0]\n            h = detrend(np.cumsum(hs)) if hsr == 'integrated' else hs\n            rows = [x for x in dunn.nesting_ratios(c, h, d['fps']) if np.isfinite(x[0])]\n            per_rec[r] = rows; allrows += [(r,) + x for x in rows]\n        NEST[(cpr, hsr)] = per_rec\n        R = np.array([x[1] for x in allrows]); ci = np.array([x[2] for x in allrows], float); hi = np.array([x[3] for x in allrows])\n        out = []\n        for k in (0, 1000, 2000, 3000, 4000):\n            rng = np.random.default_rng(dunn.seed('dunn-2025/fig2j-period-nesting') + k)\n            sh = np.concatenate([rng.permutation(ci) / rng.permutation(hi) for _ in range(1000)])\n            k1 = ss.ks_2samp(R, np.concatenate([R, sh])); k2 = ss.ks_2samp(R, sh)\n            out.append((k, k1.statistic, k1.pvalue, k2.statistic, near_int(sh)))\n        print(f'command ({cpr}), headswing {hsr}: {len(R)} command intervals, {sum(x[4] for x in allrows)} headswing peaks, '\n              f'{sum(1 for v in per_rec.values() if v)} worms; share near an integer 1-5: data {near_int(R):.3f}')\n        for k, D1, p1, D2, ns in out:\n            print(f'   seed +{k}: KS data vs pooled D = {D1:.3f}, p = {p1:.2g}; vs shuffles D = {D2:.3f}; shuffle share near integer {ns:.3f}')\n        print('   ratio range %.2f to %.2f, %d above 6' % (R.min(), R.max(), (R > 6).sum()))\n# reading (b), the legend: FWD and REV durations over the worm's mean headswing period\nfrom scipy.ndimage import gaussian_filter1d\nfrom scipy.signal import find_peaks\nfor hsr in ('integrated', 'derivative'):\n    durs = []; per = {}; rec_of = []\n    for r in dunn.FC134_recs_osc_fit_20241103:\n        d = D[r]; hs = HS['methods'][r][0]; h = detrend(np.cumsum(hs)) if hsr == 'integrated' else hs\n        f = np.rint(3.125 / d['fps']); pk = find_peaks(gaussian_filter1d(dunn.minmax(h), 8 / f), prominence=0.05)[0]\n        per[r] = np.mean(np.diff(pk))\n        on, off = dunn.onsets_offsets(d['states'], 1); durs += list(off - on); rec_of += [r] * len(on)\n        for a, b, _, _ in dunn.rev_epochs(d['states']):\n            durs.append(b - a); rec_of.append(r)\n    durs = np.array(durs, float); rec_of = np.array(rec_of); R = durs / np.array([per[r] for r in rec_of])\n    for k in (0, 1000, 2000, 3000, 4000):\n        rng = np.random.default_rng(dunn.seed('dunn-2025/fig2j-period-nesting') + 1 + k)\n        others = {r: [x for x in per if x != r] for r in per}\n        C = np.concatenate([durs / np.array([per[rng.choice(others[r])] for r in rec_of]) for _ in range(100)])\n        ks = ss.ks_2samp(R, C)\n        print(f'reading (b), headswing {hsr}, seed +{k}: {len(R)} states, KS D = {ks.statistic:.3f}, p = {ks.pvalue:.2g}, near integer data {near_int(R):.3f} control {near_int(C):.3f}')\n\n# %% [markdown]\n# **Result: partially reproduced.** Under reading (a) the ratios are enriched near integers against the\n# shuffle and the KS test is significant in every variant, but with the headswing projection in its integrated\n# form, the closer match to the code's projection of dF/F, D is 0.124 to 0.134, below the 0.135 to 0.165\n# band; only the derivative form puts D in the band (0.150 to 0.152). The command intervals number 267 to 301\n# against 353. Reading (b) gives D near 0.08.\n\n# %% [markdown]\n# ## fig3c-awa-response\n#\n# > Optogenetic AWA stimulation of about 4-8 s during whole-brain imaging evokes a reliable AWA calcium\n# > response (189 trials, 35 worms, paired t-test, t = -8.12, p < 0.0001).\n#\n# As figure_3.ipynb cells 3 and 4. The coded stimulation window is `slice(first t < dur - 20 SEM, first t >\n# dur + 20 SEM)`; the first index is always 0 (t starts at -10 s), so as coded the window runs from -10 s to\n# dur + 20 SEM. Both that slice and the window the criterion describes (dur +- 20 SEM) are shown.\n\n# %% tags=[\"claim:fig3c-awa-response\"]\nti = np.arange(-10, 30, 1 / 20)\nneur = []; durs_all = []; trials_first_third = []; worms = set(); ntr = 0\nfor r in dunn.FC134_recs_all:\n    d = D[r]; fps = round(d['fps'], 2); pp = int(round(40 * fps))\n    stims = [s for s in d['stims'] if s['etype'] == 'widefield' and s['on'] + pp <= d['T'] and s['on'] - pp >= 0]\n    for i, nm in enumerate(d['ids']):\n        if nm != 'AWA' + d['side'] or not stims:\n            continue\n        tr = []; du = []\n        for s in stims:\n            f = np.arange(-pp, pp); x = d['dff'][s['on'] + f, i] - d['dff'][s['on'] - 1, i]\n            tr.append(np.interp(ti, f / fps, x)); du.append((s['off'] - s['on']) / fps)\n        k = len(tr) // 3\n        if k == 0:\n            continue\n        neur.append(np.mean(tr[:k], 0)); durs_all += [np.mean(du)] * k; worms.add(r); ntr += k; trials_first_third += tr[:k]\nA = np.array(neur); dur = np.mean(durs_all) + 1; sem = np.std(durs_all) / np.sqrt(len(durs_all))\nbase = (ti >= -10) & (ti < 0)\nwin = (ti >= dur - 20 * sem) & (ti <= dur + 20 * sem); coded = ti <= dur + 20 * sem\nprint(f'AWA neurons {len(A)}, worms {len(worms)}, trials {ntr}, stimulation {dur - 1:.2f} s (+1 s = {dur:.2f}), SEM {sem:.3f}')\nTA = np.array(trials_first_third)\nfor name, w in (('coded slice (-10 s to dur + 20 SEM)', coded), ('window dur +- 20 SEM', win)):\n    t1 = ss.ttest_rel(A[:, base].mean(1), A[:, w].mean(1)); t2 = ss.ttest_rel(TA[:, base].mean(1), TA[:, w].mean(1))\n    print(f'{name}: per neuron t = {t1.statistic:.3f}, p = {t1.pvalue:.3g}, mean change {np.mean(A[:, w].mean(1) - A[:, base].mean(1)):.3f} dF/F | '\n          f'per trial (b) t = {t2.statistic:.3f}, p = {t2.pvalue:.3g}, n = {len(TA)}')\nprint('stimulation durations (s): %.2f to %.2f' % (min(durs_all), max(durs_all)))\nprint('trial-average dF/F range: %.3f to %.3f' % (A.mean(0).min(), A.mean(0).max()))\n\n# %% [markdown]\n# **Result: reproduced.** 189 trials from 35 worms, as reported; with the coded slice t = -8.118 and\n# p = 1.8e-09, as in Table S2, and with the window of the criterion t = -7.83; the response is above baseline.\n\n# %% [markdown]\n# ## fig3ef-awa-shifts-rev-timing\n#\n# > AWA stimulation during fictive forward crawling shifts the distribution of times to the next reversal\n# > relative to spontaneous transitions, sometimes eliciting immediate reversals (KS D = 0.29, p < 0.0001, 213\n# > trials, 39 worms).\n\n# %% tags=[\"claim:fig3ef-awa-shifts-rev-timing\"]\ndef fwd_durations(lst):\n    out = []\n    for r in lst:\n        if D[r]['states'] is None:\n            continue\n        on, off, dur, ok = dunn.state_durations(D[r], 1); out += list(dur[ok])\n    return np.array(out)\nCTRL = {'FC111 (Methods)': fwd_durations(dunn.FC111_recs), 'AWA recordings (code)': fwd_durations(dunn.FC134_recs_all)}\nprint({k: len(v) for k, v in CTRL.items()}, 'control FWD states')\nres3ef = []\nfor (cur, window), T in TR.items():\n    for which in ('every onset (a)', 'last onset (b)'):\n        v = T if which.startswith('every') else T[T['last']]\n        for cn, c in CTRL.items():\n            C = dunn.shifted_control(c, v.t_to_stim.values)\n            ks = ss.ks_2samp(C, v.t_to_rev.values)\n            res3ef.append(dict(curated=cur, window=window, onsets=which, control=cn, trials=len(v), worms=v.rec.nunique(),\n                               D=round(ks.statistic, 3), p=ks.pvalue, stim_first5s=round(np.mean(v.t_to_rev < 5), 3), control_first5s=round(np.mean(C < 5), 3)))\nprint(pd.DataFrame(res3ef).to_string())\nv = TR[(True, 'low+turn')]\nprint('time to REV after stimulation (s), curated low+turn, every onset: median %.1f, range %.1f-%.1f, share 15-25 s %.2f' %\n      (v.t_to_rev.median(), v.t_to_rev.min(), v.t_to_rev.max(), np.mean((v.t_to_rev >= 15) & (v.t_to_rev <= 25))))\n\n# %% [markdown]\n# **Result: partially reproduced.** With the curated REVs and the FWD window that includes the preceding turn,\n# the trials (209, 39 worms) match the reported 213 and 39; the stimulated distribution is shifted (p far below\n# 0.05) with more mass in the first 5 s (0.20 against 0.09), but D is 0.233 against the FC111 control and\n# 0.208 against the code's control, below the 0.261 to 0.319 band. No reading puts D in the band: the\n# every-onset readings give 0.056 to 0.233 and the last-onset readings 0.314 to 0.533.\n\n# %% [markdown]\n# ## fig3g-turn-delay\n#\n# > The turn whose direction is evaluated follows the last AWA stimulation by about 30 to 90 s, after the\n# > intervening reversal.\n\n# %% tags=[\"claim:fig3g-turn-delay\"]\nfor (cur, window), T in TR.items():\n    L = T[T['last']]; x = L.t_to_rev + L.rev_dur\n    print(f'{\"curated\" if cur else \"all REVs\"} {window}: {len(L)} trials, median {x.median():.1f} s, share in 27-99 s {np.mean((x >= 27) & (x <= 99)):.2f}, '\n          f'range {x.min():.1f}-{x.max():.1f} s')\n\n# %% [markdown]\n# **Result: reproduced.** Under every reading the median delay from the last stimulation to the turn lies in\n# 27 to 99 s (45 to 53 s) and at least 77% of trials fall in that interval.\n\n# %% [markdown]\n# ## fig3h-phase-biases-turn\n#\n# > The direction of the turn after the reversal depends on the headswing projection phase at the last\n# > stimulation onset; a logistic regression on the sine of phase is significant (n = 132, LLR p = 0.018), with\n# > dorsal turns more likely near 3pi/2 and ventral near pi/2 (beta = -0.724, z = -2.294, p = 0.022).\n#\n# Phase as the Methods give it (helper `phase_from_extrema`, sigma 8 frames at 3.125 Hz scaled by the frame\n# rate ratio), of (a) the headswing projection of derivatives (the column name \"PC_DV_phase_deriv\") or (b)\n# its integrated form, after a 5 s box or the 0.1 Hz Butterworth low-pass.\n\n# %% tags=[\"claim:fig3h-phase-biases-turn\"]\nres3h = []\nfor (cur, window), T in TR.items():\n    L = T[T['last'] & T.turn.notna()]\n    for src in ('a', 'b'):\n        for smo in ('box', 'butter'):\n            x = []; y = []\n            for r, g in L.groupby('rec'):\n                d = D[r]; hs = HS['methods'][r][0]; fps = round(d['fps'], 2)\n                if hs is None:\n                    continue\n                sig = hs if src == 'a' else detrend(np.cumsum(hs))\n                sig = dunn.box(sig, int(round(5 * fps))) if smo == 'box' else dunn.butter_lp(sig, fps)\n                ph = dunn.phase_from_extrema(sig, 8 / round(3.125 / fps))\n                for _, t in g.iterrows():\n                    if np.isfinite(ph[t.stim_on]):\n                        x.append(ph[t.stim_on]); y.append(int(t.turn == 'D'))\n            m = sm.Logit(np.array(y), sm.add_constant(np.sin(np.array(x)))).fit(disp=0)\n            res3h.append(dict(curated=cur, window=window, phase_of=src, smoothing=smo, n=len(y), beta=round(m.params[1], 3),\n                              z=round(m.tvalues[1], 2), p=round(m.pvalues[1], 3), LLR_p=round(m.llr_pvalue, 3)))\nprint(pd.DataFrame(res3h).to_string())\n\n# %% [markdown]\n# **Result: not reproduced.** With the curated REVs and the turn-inclusive window, n is 132 as reported, but no\n# reading gives an LLR p below 0.05 (lowest 0.083, beta -0.792); the other readings give p from 0.09 to 0.98.\n"
}
```

```
File created successfully at: /tmp/claude/nb_src_part3.py (file state is current in your context — no need to Read it back)
```

**Agent calls Write**

```json
{
 "file_path": "/tmp/claude/nb_src_part4.py",
 "content": "# %% [markdown]\n# ## fig5cg-stimulation-terminates-rev and fig5g-riv-terminates-rev\n#\n# > Selective stimulation of headswing complex neurons SMDV, SMDD, and the RIA nrV and nrD subcompartments\n# > during fictive reversals often terminates the reversal immediately, shifting the time to reversal\n# > termination relative to spontaneous reversals.\n#\n# > RIV stimulation during fictive reversals is also reported to terminate reversals, though its shift against\n# > the control does not reach significance (KS D = 0.248, p = 0.078, 11 stimulations in 4 worms).\n#\n# As figure_5.ipynb cell 3: control from FC111 REVs (\"rise\" followed by \"high\"); for each stimulation, the\n# time since the rise began (the frame after the last \"low\") and the time to the first turn frame; kept below\n# 80 s. Stimulations (a) listed in the code's halt/continue dictionary, (b) every stimulation of the target\n# whose onset falls in a REV frame.\n\n# %% tags=[\"claim:fig5cg-stimulation-terminates-rev\"]\nREVCTRL = np.array([e['dur_s'] for r in dunn.FC111_recs if D[r]['states'] is not None for e in dunn.rev_durations_rise_high(D[r])])\nprint('control REVs (FC111):', len(REVCTRL), 'duration range %.1f-%.1f s' % (REVCTRL.min(), REVCTRL.max()))\nrows = []\nfor r in dunn.FC121_recs + dunn.FC128_recs:\n    d = D[r]; st = d['states']; fps = round(d['fps'], 2); hc = dunn.HALT_CONTINUE.get(r, {})\n    for s in d['stims']:\n        so = s['on']\n        lab = 'halt' if s['ndx'] in hc.get('halt_stim_ndxs', []) else 'continue' if s['ndx'] in hc.get('continue_stim_ndxs', []) else None\n        lows = np.where(st[:so] == 1)[0]\n        if len(lows) == 0:\n            continue\n        fsr = so - (lows[-1] + 1)\n        nxt = np.where(np.isin(st[so:], [4, 5]))[0]\n        fa = nxt[0] if len(nxt) else None\n        rows.append(dict(rec=r, ndx=s['ndx'], tgt=dunn.stim_target(r, s['ndx']), lab=lab, state=st[so - 1], fsr=fsr, t_since=fsr / fps,\n                         t_after=np.nan if fa is None else fa / fps, state_turn=None if fa is None else {4: 'V', 5: 'D'}[st[so + fa]],\n                         manual_turn=dunn.manual_turn(r, s['ndx'])))\nST = pd.DataFrame(rows)\nprint('stimulations by target:', ST.tgt.value_counts().to_dict())\ndef stim_set(tgt, reading):\n    v = ST[ST.tgt == tgt]\n    v = v[v.lab.notna()] if reading == 'a' else v[v.state.isin([2, 3])]\n    v = v[(v.fsr > 0) & v.t_after.notna()]\n    return v[v.t_after < 80]\nres5 = []\nfor reading in 'ab':\n    for tgt in ['SMDV', 'SMDD', 'RIV', 'nrV', 'nrD']:\n        v = stim_set(tgt, reading); C = dunn.shifted_control(REVCTRL, v.t_since.values); ks = ss.ks_2samp(C, v.t_after.values)\n        res5.append(dict(reading=reading, target=tgt, n=len(v), worms=v.rec.nunique(), D=round(ks.statistic, 4), p=float('%.3g' % ks.pvalue),\n                         stim_first5s=round(np.mean(v.t_after < 5), 2), control_first5s=round(np.mean(C < 5), 2)))\nR5 = pd.DataFrame(res5); print(R5.to_string())\n\n# %% [markdown]\n# **Result: reproduced.** With the code's stimulation set (reading a) the four targets give SMDV 131\n# stimulations in 14 worms, D = 0.427, p = 5.2e-22; SMDD 45 in 7, D = 0.213, p = 0.030; RIA nrV 74 in 10,\n# D = 0.248, p = 0.00019; RIA nrD 112 in 14, D = 0.147, p = 0.0145, each within tolerance of the reported D,\n# with more mass in the first 5 s than the control. Reading (b) gives nrD p = 0.25.\n\n# %% tags=[\"claim:fig5g-riv-terminates-rev\"]\nprint(R5[R5.target == 'RIV'].to_string())\nv = stim_set('RIV', 'a'); C = dunn.shifted_control(REVCTRL, v.t_since.values)\nprint('RIV stimulated times (s):', np.round(np.sort(v.t_after.values), 1))\nfor Dval in (0.248, 0.368):\n    print(f'two-sample KS p for D = {Dval} with n = {len(v)} and m = {len(C)}: {ss.kstwo.sf(Dval, round(len(v) * len(C) / (len(v) + len(C)))):.3f} (asymptotic approximation)')\n\n# %% [markdown]\n# **Result: not reproduced.** RIV gives 11 stimulations in 4 worms and p = 0.079 as reported, but D = 0.368,\n# outside 0.248 +- 0.025. A D of 0.248 with these sample sizes would give a p far above 0.078 (printed above),\n# so the reported D and p do not fit together; the reported p goes with D = 0.368.\n\n# %% [markdown]\n# ## fig5l-no-turn-bias\n#\n# > Selective stimulation of headswing complex neurons during reversals, though it depolarizes them, does not\n# > bias the direction of the following turn (p = 0.35).\n#\n# Turn direction. The claims file does not say where the turn label comes from. The code labels the turn after\n# each halt stimulation by hand (`dorsal_ventral_dict`, read by get_stim_response_turn_label in\n# linear_modeling_haltcont_dv.py); that is the main reading (author, step 1.6). The turn states are a variant:\n# in 13 of 15 FC121 recordings they hold only ventral turns and in one only dorsal turns (cell\n# `finding-fc121-turn-codes`), so they do not carry the turn direction after SMD and RIV stimulation.\n\n# %% tags=[\"claim:fig5l-no-turn-bias\"]\ndef s6a(v, col):\n    cls = np.where(v.tgt.isin(['SMDV', 'nrV', 'RIV']), 'VEN', 'DOR')\n    tab = pd.crosstab(cls, v[col]).reindex(index=['VEN', 'DOR'], columns=['V', 'D']).fillna(0).astype(int)\n    return tab, ss.chi2_contingency(tab.values, correction=False)[1], ss.fisher_exact(tab.values)[1]\ntg = ['SMDV', 'SMDD', 'RIV', 'nrV', 'nrD']\nvariants = {\n    'manual labels, FC121 + FC128 (main)': (ST[ST.tgt.isin(tg) & ST.manual_turn.notna()], 'manual_turn'),\n    'manual labels, FC121 only': (ST[ST.tgt.isin(['SMDV', 'SMDD', 'RIV']) & ST.manual_turn.notna()], 'manual_turn'),\n    'turn states, code set (a)': (ST[ST.tgt.isin(tg) & ST.lab.notna() & (ST.fsr > 0) & ST.state_turn.notna() & (ST.t_after < 80)], 'state_turn'),\n    'turn states, FC128 only': (ST[ST.tgt.isin(['nrV', 'nrD']) & ST.lab.notna() & (ST.fsr > 0) & ST.state_turn.notna() & (ST.t_after < 80)], 'state_turn'),\n}\nfor name, (v, col) in variants.items():\n    tab, p, pf = s6a(v, col)\n    print(f'{name}: n = {tab.values.sum()}, VEN class V/D = {tab.loc[\"VEN\"].tolist()}, DOR class V/D = {tab.loc[\"DOR\"].tolist()}, '\n          f'chi-square p = {p:.3g}, Fisher p = {pf:.3g}; ventral share VEN {tab.loc[\"VEN\",\"V\"] / tab.loc[\"VEN\"].sum():.2f}, DOR {tab.loc[\"DOR\",\"V\"] / tab.loc[\"DOR\"].sum():.2f}')\nprint('paper: counts 38, 24, 30, 65 (157), p = 0.35')\n\n# %% [markdown]\n# **Result: reproduced.** With the code's turn labels the table has 139 stimulations (VEN class 61 ventral and\n# 26 dorsal, DOR class 32 and 20, against the paper's 65/30 and 38/24) and the chi-square test does not find\n# a bias (p = 0.30; Fisher p = 0.35). With the turn states the test finds one (p = 3.6e-06), but those states\n# do not record the turn direction in the FC121 recordings.\n\n# %% [markdown]\n# ## fig5i-termination-loading and fig5ij-command-neurons-predict-halt\n#\n# > After RIA subcompartment stimulation, how well a neuron's activity at stimulation predicts whether the\n# > reversal terminates correlates with the neuron's command projection loading (23 neurons, r = 0.517,\n# > p = 0.0113).\n#\n# > Command state complex neurons OLQV, RMEV and URX individually predict immediate reversal termination after\n# > RIA stimulation with high accuracy, while AVA is not strongly predictive.\n#\n# Trials: RIA nrV and nrD stimulations labelled halt or continue in the code's dictionary. Features dF/F and\n# its TV-regularized derivative at the frame before stimulation onset (get_stim_psth_df uses stim_on - 1),\n# per neuron class; linear SVM (scikit-learn SVC, linear kernel, standard-scaled), balanced accuracy, stratified\n# folds. A class is fitted when each label has at least as many trials as folds (and at least 10), a choice.\n# Loading: the class's mean command projection loading (reading a), signed (as the claim reads it) and in\n# magnitude (an assumption: RMEV, highlighted for high accuracy, has a negative loading).\n\n# %%\nfrom sklearn.svm import SVC\nfrom sklearn.model_selection import StratifiedKFold, cross_val_score\nfrom sklearn.pipeline import make_pipeline\nfrom sklearn.preprocessing import StandardScaler\nrows = []\nfor r in dunn.FC128_recs:\n    d = D[r]; hc = dunn.HALT_CONTINUE.get(r, {}); fps = round(d['fps'], 2)\n    c, load = CP['a'][r] if r in CP['a'] else dunn.command_projection(d, 'a')\n    hs = HS['methods'][r][0]\n    for s in d['stims']:\n        if dunn.stim_target(r, s['ndx']) not in ('nrV', 'nrD'):\n            continue\n        lab = 'halt' if s['ndx'] in hc.get('halt_stim_ndxs', []) else 'continue' if s['ndx'] in hc.get('continue_stim_ndxs', []) else None\n        if lab is None:\n            continue\n        for k in range(10):\n            f = s['on'] - 1 - int(round(k * fps))\n            base = dict(rec=r, ndx=s['ndx'], lab=lab, turn=dunn.manual_turn(r, s['ndx']), k=k)\n            for i, nm in enumerate(d['ids']):\n                if nm is not None:\n                    rows.append(dict(base, neuron=fam(nm), dff=d['dff'][f, i], der=d['derivs'][f, i], load=load[i]))\n            rows.append(dict(base, neuron='proj(command)', dff=c[f], der=np.gradient(c)[f], load=np.nan))\n            if hs is not None:\n                rows.append(dict(base, neuron='proj(headswing)', dff=np.cumsum(hs)[f], der=hs[f], load=np.nan))\nPS = pd.DataFrame(rows)\ntri = PS.drop_duplicates(['rec', 'ndx'])\nprint('RIA trials:', len(tri), tri.lab.value_counts().to_dict(), '| recordings', tri.rec.nunique())\ndef bacc(X, y, folds, iters, base):\n    return np.mean([cross_val_score(make_pipeline(StandardScaler(), SVC(kernel='linear')), X, y,\n                                    cv=StratifiedKFold(n_splits=folds, shuffle=True, random_state=base + s),\n                                    scoring='balanced_accuracy', n_jobs=4).mean() for s in range(iters)])\ndef per_neuron(k, folds, iters, base, label='lab', positive='halt', sub=None):\n    out = {}\n    src = PS if sub is None else sub\n    for nrn, g in src[src.k == k].groupby('neuron'):\n        g = g.drop_duplicates(['rec', 'ndx'])\n        y = (g[label] == positive).values.astype(int)\n        if min(y.sum(), (1 - y).sum()) < max(folds, 10 if sub is None else 5):\n            continue\n        out[nrn] = dict(bacc=bacc(g[['dff', 'der']].values, y, folds, iters, base), n=len(g), n_pos=int(y.sum()),\n                        load=src[src.neuron == nrn].drop_duplicates('rec').load.mean())\n    return pd.DataFrame(out).T\n\n# %% tags=[\"claim:fig5i-termination-loading\"]\nFIT5 = {}\nfor folds, iters in ((20, 100), (5, 10)):\n    for k in (0, 1000, 2000, 3000, 4000):\n        if folds == 5 and k:\n            continue\n        R = per_neuron(0, folds, iters, dunn.seed('dunn-2025/fig5i-termination-loading') + k)\n        FIT5[(folds, k)] = R\n        v = R.dropna()\n        r1 = ss.pearsonr(v.bacc.astype(float), v.load.astype(float)); r2 = ss.pearsonr(v.bacc.astype(float), v.load.abs().astype(float))\n        print(f'{folds}-fold x {iters} seeds, seed +{k}: {len(v)} neurons (mean halt {v.n_pos.mean():.0f}, continue {(v.n - v.n_pos).mean():.0f}); '\n              f'signed loading r = {r1.statistic:.3f} (p = {r1.pvalue:.3g}); |loading| r = {r2.statistic:.3f} (p = {r2.pvalue:.3g})')\nprint(FIT5[(20, 0)].sort_values('bacc', ascending=False).astype(float).round(3).to_string())\n\n# %% [markdown]\n# **Result: partially reproduced.** With the loading in magnitude, balanced accuracy correlates with loading\n# (r = 0.557, p = 0.020, 17 neurons; 20-fold over 100 seeds), within tolerance of r = 0.517, but 17 neurons\n# against 23, and with the signed loading as the claim reads it r is negative (-0.35). The outcome rests on\n# the magnitude reading.\n\n# %% tags=[\"claim:fig5ij-command-neurons-predict-halt\"]\nR0 = FIT5[(20, 0)]\nshow = ['OLQV', 'RMEV', 'URX', 'AVA', 'proj(command)']\nprint('at onset, 20-fold x 100 seeds:', {k: round(float(R0.loc[k, 'bacc']), 3) if k in R0.index else None for k in show})\nfor k in (1000, 2000, 3000, 4000):\n    print(f'  seed +{k}:', {n: round(float(FIT5[(20, k)].loc[n, 'bacc']), 3) for n in show if n in FIT5[(20, k)].index})\nR5f = FIT5[(5, 0)]\nprint('at onset, 5-fold x 10 seeds:', {k: round(float(R5f.loc[k, 'bacc']), 3) if k in R5f.index else None for k in show})\ntc = {}\nfor kk in range(10):\n    Rk = per_neuron(kk, 5, 10, dunn.seed('dunn-2025/fig5ij-command-neurons-predict-halt'))\n    tc[kk] = {n: round(float(Rk.loc[n, 'bacc']), 3) for n in show if n in Rk.index}\nprint('by second before onset (5-fold x 10 seeds):'); print(pd.DataFrame(tc).to_string())\nprint('trials per neuron:', {n: int(R0.loc[n, 'n']) for n in show if n in R0.index})\n\n# %% [markdown]\n# **Result: not reproduced.** RMEV predicts halting (0.787) and AVA is at chance (0.500), but OLQV (0.500) and\n# URX (0.484) do not exceed 0.54, so only one of the three named neurons holds.\n\n# %% [markdown]\n# ## fig5m-headswing-predicts-turn\n#\n# > For RIA stimulations that terminated the reversal, the headswing projection and individual headswing\n# > neurons before stimulation predict the direction of the evoked turn.\n#\n# Halt trials with a manual turn label (the code's labels); 19 dorsal trials allow at most 19 folds, so the\n# 5-fold, 10-seed variant is used throughout.\n\n# %% tags=[\"claim:fig5m-headswing-predicts-turn\"]\nH = PS[(PS.lab == 'halt') & PS.turn.notna()]\nprint('halt trials with a turn label:', H.drop_duplicates(['rec', 'ndx']).turn.value_counts().to_dict())\nfor hsr in ('methods', 'code'):\n    if hsr == 'code':\n        Hc = H[H.neuron != 'proj(headswing)'].copy(); extra = []\n        for (r, ndx, k), g in H[H.neuron == 'proj(headswing)'].groupby(['rec', 'ndx', 'k']):\n            hs = HS['code'][r][0]\n            if hs is None:\n                continue\n            f = D[r]['stims'][[s['ndx'] for s in D[r]['stims']].index(ndx)]['on'] - 1 - int(round(k * round(D[r]['fps'], 2)))\n            extra.append(dict(g.iloc[0], dff=np.cumsum(hs)[f], der=hs[f]))\n        Hc = pd.concat([Hc, pd.DataFrame(extra)])\n    else:\n        Hc = H\n    for seedk in (0, 1000, 2000, 3000, 4000):\n        tab = {}\n        for kk in range(10):\n            Rk = per_neuron(kk, 5, 10, dunn.seed('dunn-2025/fig5m-headswing-predicts-turn') + seedk, label='turn', positive='D', sub=Hc)\n            tab[kk] = {n: round(float(Rk.loc[n, 'bacc']), 3) for n in ['proj(headswing)', 'SMDV', 'RMDV', 'SMDD', 'RIV'] if n in Rk.index}\n        T5 = pd.DataFrame(tab)\n        if seedk == 0:\n            print(f'headswing projection, {hsr} reading, by second before onset:'); print(T5.to_string())\n        else:\n            print(f'  {hsr}, seed +{seedk}: proj(headswing) at onset {T5.loc[\"proj(headswing)\", 0]}, best neuron value {T5.drop(\"proj(headswing)\").max().max()}')\n\n# %% [markdown]\n# **Result: not reproduced.** SMDV predicts the turn at onset (0.86), but the headswing projection at onset is\n# at 0.53 or below under both readings of the projection, not above 0.54 as required.\n\n# %% [markdown]\n# ## fig5k-ramp-time-constant\n#\n# > The time constant of the command projection's ramp during a reversal correlates with the reversal's\n# > duration (r = 0.62, n = 167 reversals, 25 worms, p < 0.0001).\n\n# %% tags=[\"claim:fig5k-ramp-time-constant\"]\nfrom scipy.optimize import curve_fit\ndef expo(t, a, tau, c):\n    return a * (1 - np.exp(-t / tau)) + c\ndef rev_sets(d):\n    return {'REV epochs (rise and/or high)': [(a, b) for a, b, _, _ in dunn.rev_epochs(d['states']) if b - a >= 3],\n            'rise followed by high (variant)': [(e['rise_on'], e['high_off']) for e in dunn.rev_durations_rise_high(d)]}\nres5k = []\nfor pr in 'ab':\n    for ts in ('seconds (a)', 'scaled to the reversal (b)'):\n        acc = {}\n        for r in dunn.FC134_recs_osc_fit_20241103:\n            d = D[r]; proj = dunn.command_projection(d, pr)[0]\n            for name, eps in rev_sets(d).items():\n                for a, b in eps:\n                    y = dunn.minmax(proj[a:b]); dur = (b - a) / d['fps']; t = np.arange(b - a) / d['fps']\n                    if ts.startswith('scaled'):\n                        t = t / dur\n                    try:\n                        p_, _ = curve_fit(expo, t, y, p0=[1, (dur if ts.startswith('seconds') else 1) / 3, 0], bounds=([-10, 1e-3, -10], [10, 1e4, 10]), maxfev=5000)\n                    except Exception:\n                        acc.setdefault(name, []).append((np.nan, dur, r)); continue\n                    acc.setdefault(name, []).append((p_[1] * (dur if ts.startswith('scaled') else 1), dur, r))\n        for name, v in acc.items():\n            v = np.array([x[:2] for x in v], float); ok = np.isfinite(v[:, 0])\n            rr = ss.pearsonr(v[ok, 0], v[ok, 1])\n            res5k.append(dict(projection=pr, time=ts, reversals=name, n=int(ok.sum()), failed=int((~ok).sum()), r=round(rr.statistic, 3), p=float('%.2g' % rr.pvalue),\n                              tau_median=round(np.median(v[ok, 0]), 2)))\nprint(pd.DataFrame(res5k).to_string())\n\n# %% [markdown]\n# **Result: not reproduced.** Under every reading the time constant correlates negatively with reversal\n# duration (r = -0.15 to -0.33), over 409 to 478 reversals in 25 worms against the paper's 167.\n\n# %% [markdown]\n# ## fig6c-model-nesting\n#\n# > A model of two coupled half-center oscillators with noise produces a nested distribution of slow-oscillator\n# > state durations at integer multiples of the fast period, unlike the uncoupled model (KS D = 0.36,\n# > p < 0.0001, n = 635).\n#\n# The model of figure_6.ipynb (helper `run_model`), run here (data: elsewhere, the code at commit 98016334).\n# As coded (cell 7) the k = 0 ratios are shifted by +0.5 before the KS test and both histograms are plotted\n# shifted by +0.5; the test is run with the shift and without it.\n\n# %% tags=[\"claim:fig6c-model-nesting\"]\ndef hist_peaks(r):\n    h, e = np.histogram(r, bins=np.arange(0, 6, 0.2)); c = e[:-1] + 0.1\n    return [round(c[i], 1) for i in range(1, len(h) - 1) if h[i] >= h[i - 1] and h[i] > h[i + 1] and h[i] >= 0.25 * h.max()]\nfor k in (0, 1000, 2000, 3000, 4000):\n    rng = np.random.default_rng(dunn.seed('dunn-2025/fig6c-model-nesting') + k)\n    t, v1, fd = dunn.run_model(4.0, rng)\n    r4 = dunn.positive_intervals(v1, 0.02) / (per := dunn.mean_peak_period(4.0e-6 * fd, t))\n    t, v1k0, _ = dunn.run_model(0.0, rng)\n    r0 = dunn.positive_intervals(v1k0, 0.02) / per\n    k1 = ss.ks_2samp(r4, r0 + 0.5); k2 = ss.ks_2samp(r4, r0)\n    print(f'seed +{k}: fast period {per:.2f}, n k=4 {len(r4)}, n k=0 {len(r0)} | KS with shift D = {k1.statistic:.3f} p = {k1.pvalue:.2g} | '\n          f'without D = {k2.statistic:.3f} p = {k2.pvalue:.2g} | peaks k=4 as plotted (+0.5) {hist_peaks(r4 + 0.5)}, unshifted {hist_peaks(r4)} | '\n          f'k=0 unshifted {hist_peaks(r0)}')\n\n# %% [markdown]\n# **Result: reproduced.** As coded, the KS test of the coupled against the shifted uncoupled ratios gives D =\n# 0.344 (within 0.36 +- 0.036), p far below 0.05, with 632 uncoupled intervals against the reported 635, and\n# the coupled ratios as plotted peak near 1, 2 and 3. Without the undescribed +0.5 shift D is 0.19 and the\n# coupled ratios peak near half-integers. The seed range is printed above.\n"
}
```

```
File created successfully at: /tmp/claude/nb_src_part4.py (file state is current in your context — no need to Read it back)
```

**Agent**

Now the build script, then a debug run against the dev cache.

**Agent calls Bash**

```bash
cat > $TMPDIR/build.py <<'EOF'
import nbformat, re, sys
src = ''.join(open(f'/tmp/claude/nb_src_part{i}.py').read() + '\n' for i in range(1, 6) if __import__('os').path.exists(f'/tmp/claude/nb_src_part{i}.py'))
cells = []
for chunk in re.split(r'^# %%', src, flags=re.M)[1:]:
    head, _, body = chunk.partition('\n')
    body = body.strip('\n')
    if '[markdown]' in head:
        text = '\n'.join(l[2:] if l.startswith('# ') else l.lstrip('#') for l in body.splitlines())
        cells.append(nbformat.v4.new_markdown_cell(text))
    else:
        m = re.search(r'tags=\[(.*)\]', head)
        tags = [t.strip().strip('"') for t in m.group(1).split(',')] if m else []
        c = nbformat.v4.new_code_cell(body)
        if tags: c.metadata['tags'] = tags
        cells.append(c)
nb = nbformat.v4.new_notebook(cells=cells)
nb.metadata['kernelspec'] = {'name': 'python3', 'display_name': 'Python 3', 'language': 'python'}
nbformat.write(nb, sys.argv[1])
print(len(cells), 'cells')
EOF
ls /tmp/claude/; echo $TMPDIR
```

```
nb_src_part1.py
nb_src_part2.py
nb_src_part3.py
nb_src_part4.py
/tmp/claude-1001
```

**Agent calls Bash**

```bash
cd $TMPDIR; . dv/bin/activate; python build.py entries/dunn-2025/reproduce_dunn_2025.ipynb && python - <<'EOF'
import nbformat
nb=nbformat.read('entries/dunn-2025/reproduce_dunn_2025.ipynb',4)
for c in nb.cells:
    if c.cell_type=='code' and 'import dunn' in c.source:
        c.source += "\nimport pickle\ndunn.load_all = lambda recs, workers=8: pickle.load(open('/tmp/claude-1001/cache.pkl','rb'))"
        break
nbformat.write(nb,'/tmp/claude-1001/dev_nb.ipynb')
EOF
cp entries/dunn-2025/dunn.py $TMPDIR/; date -u; time python -c "
import nbformat
from nbclient import NotebookClient
nb=nbformat.read('/tmp/claude-1001/dev_nb.ipynb',4)
c=NotebookClient(nb,timeout=3000,kernel_name='python3',resources={'metadata':{'path':'/tmp/claude-1001'}},allow_errors=True)
c.execute()
nbformat.write(nb,'/tmp/claude-1001/dev_out.ipynb')
"; date -u
```

```
71 cells
Wed Dec  9 22:13:22 UTC 2026
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.

real	17m22.902s
user	35m42.525s
sys	0m24.552s
Wed Dec  9 22:30:45 UTC 2026
Shell cwd was reset to
```

**Agent**

The dev run took 17 minutes without the Zenodo download, so a full run would be about 27 minutes. Reviewing the outputs and errors.

**Agent calls Bash**

```bash
cd $TMPDIR; . dv/bin/activate; python - <<'EOF'
import nbformat
nb=nbformat.read('dev_out.ipynb',4)
for i,c in enumerate(nb.cells):
    if c.cell_type!='code': continue
    tags=c.metadata.get('tags',[])
    out=''
    for o in c.outputs:
        if o.output_type=='stream': out+=o.text
        elif o.output_type=='error': out+='ERROR '+o.ename+': '+o.evalue+'\n'
        elif 'text/plain' in o.get('data',{}): out+=o['data']['text/plain']+'\n'
    print(f'##### cell {i} {tags}'); print(out[:3500])
EOF
```

```
<persisted-output>
Output too large (39.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e450dc86-c0d4-4fd4-a1d5-c51de0d07c87/tool-results/b6dvao7kf.txt

Preview (first 2KB):
##### cell 1 []

##### cell 3 []
C. elegans whole-brain imaging datasets (NeuroPAL and timeseries) | Data accompanying publication 2025 Dunn et al curr biol | assets 95
                                   shape        dimension   rate   strain
rec                                                                      
20220302-11-45-51  (3000, 1000, 240, 12)  (1000, 240, 12)  3.285  Unknown
20220316-15-34-20  (3000, 1000, 240, 12)  (1000, 240, 12)  3.285  Unknown
20220426-11-26-14  (3000, 1000, 240, 12)  (1000, 240, 12)  3.285  Unknown
20220426-11-32-18  (3000, 1000, 240, 12)  (1000, 240, 12)  3.285  Unknown
20221106-21-00-09  (1000, 1000, 240, 12)  (1000, 240, 12)  1.042  Unknown

##### cell 4 []
pickles on Zenodo: 95 of 95 DANDI subjects
loaded 95 recordings in 0 s; peak memory 0.62 GB
20220302-11-45-51 md5:84177373647c75edd97edf179374d956
[... 7 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e450dc86-c0d4-4fd4-a1d5-c51de0d07c87/tool-results/b6dvao7kf.txt",
 "offset": 20
}
```

```
20	MD5 of every pickle read: {'20220302-11-45-51': '84177373647c75edd97edf179374d956', '20220316-15-34-20': '41375cb364bdfa4834a3ecdb480b273e', '20220426-11-26-14': '53104bd05d608e3f2d59f912a5e281fd', '20220426-11-32-18': '7ed57fabd644d97df600ae97455f143b', '20221106-21-00-09': '617abb4f67e97377e61f422d6ba2967a', '20221106-21-23-19': '702ec04e73597257f328b1f7d34bab58', '20221106-21-47-31': '9581242a2bce65186343017262efadb8', '20221215-22-02-55': '8f052e284fdf846c68284128c1791a4f', '20230317-12-27-51': '5205661b06c594f739279c0346674c85', '20230317-12-51-42': '77949868b92af2c5f59e2c598a46fa69', '20230322-18-57-04': '0311664837d5c950a24a1d29b37c10f0', '20230322-20-16-50': '690f555629f705863af78b6926e48ede', '20230322-21-09-13': '1a1de9ff3d51152fbace1901b3b17fea', '20230322-21-41-10': '3f468d9d7b868ced8539dc1b4c52918a', '20230322-22-12-12': '76d5a2e43ed226172d1d4a3904970631', '20230322-22-43-03': 'bf5ad464c76db3c97dac330cad2e3be3', '20230412-20-15-17': 'b49274ff0f75bfc468c49de9fa256feb', '20230502-20-05-02': 'd6806cb0469f6120da14e7fbadcfcbac', '20230502-20-41-23': 'f2916a4100e2f66644054a5dce02c29a', '20230506-12-56-00': '6253e5ee0478f6244275d1661a9ad71b', '20230506-13-32-08': '653abd283be3d1cf39a923715f48d34b', '20230506-14-24-57': '1685e9d41be984ac750ee3fcd8950bd7', '20230506-15-01-45': 'ac1d9324cfe761e974ec57330893a4ea', '20230506-15-33-51': '5652030f9919a4fc02086820080c3d4c', '20230510-12-53-34': '34480614794dd4a73843e045e8337595', '20230510-13-25-46': 'de3a07b3450b631c9f9932de65cddffd', '20230510-15-49-47': '4bcbed5bcd45c2c4cbdd4d49bbe4e2c6', '20230510-16-36-46': '38941b99c3404eb781a632710ea50277', '20230604-15-10-44': '215f0d1af913e4a47cf2418593ea1a56', '20230604-15-50-12': '9a90a3596c7d6da72e287be047a96525', '20230604-16-22-56': 'dcbe9ebffebf441a772a996e7c79586a', '20230604-17-09-01': '2c0b04e59568c93f363566863a8f8ba7', '20230903-15-10-21': '73b5d402153dd9725e30b039de15ba7d', '20230903-16-32-28': '33cb1528a7f002016ae0ece036c16243', '20230903-17-18-45': '22bdc31d66
[... 381 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/repo/20250915_paper_submission; python - <<'EOF'
import json
c=[x for x in json.load(open('figure_3.ipynb'))['cells'] if x['cell_type']=='code']
for i in (11,12,13,14,15):
    if i<len(c): print(f'=== cell {i}'); print(''.join(c[i]['source'])[:4500])
EOF
```

```
=== cell 11
# fig 2 phase correlation stim and rev plot
target_feat_1 = 'PC_DV_phase_deriv_at_stim_onset'
target_feat_2 = 'PC_DV_phase_deriv_at_rev_onset'

# load rec data
rev_df = pd.read_csv('./data/20241203_rev_df_butterlp.csv')
mdf = pd.read_csv('./data/20241108_rev_code_labeling.csv')

# grab data
view = rev_df.copy()
view = view[view['rev_code'].isin(mdf['REV code'].values)]
view = view[[target_feat_1, target_feat_2]]
view = view.dropna()
x1 = view[target_feat_1].values
x2 = view[target_feat_2].values

#move heights to better fit
x2_remapped = np.zeros_like(x2)
for count, h in enumerate(x2):
[... 459 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/repo/20250915_paper_submission; python - <<'EOF'
import json
c=[x for x in json.load(open('figure_4.ipynb'))['cells'] if x['cell_type']=='code']
print(len(c))
for i in range(len(c)):
    s=''.join(c[i]['source'])
    print(f'=== cell {i}'); print(s[:2500])
EOF
```

```
15
=== cell 0
# imports
import os, sys, importlib, random, string, time, copy
import matplotlib.pyplot as plt
from datetime import datetime
import seaborn as sns
import numpy as np
import pandas as pd
from matplotlib.backends.backend_pdf import PdfPages
from mpl_toolkits.mplot3d import Axes3D
from lmfit import Parameters, minimize, fit_report, Model
import scipy.stats as stats

# import custom modules and packages
sys.path.append('../../')
sys.path.append('../20230519 analysis/')
sys.path.append('C:[removed: a home directory path]/code/wb-live/analysis/notebooks/20250915_paper_submission/')
import shared_globals_and_stylization_paper_20250915 as sg
importlib.reload(sg)
[... 671 more lines not kept]
```

**Agent calls Write**

```json
{
 "file_path": "/tmp/claude/nb_src_part5.py",
 "content": "# %% [markdown]\n# ## Claims not tested in this run\n#\n# - fig1b-directed-turns: blocked, data missing (the freely crawling recordings are in neither dataset).\n# - fig3i-decode-at-stim and fig3j-decode-with-rev-onset: not tested within the run's five hours. The\n#   decoders use some twenty trial features (\"AWA_min_deriv_during_stim\", \"PC_DV_phase_deriv_2s_pre_stim_onset\"\n#   and others) from the paper's trial tables, whose code is not published; the claims file names a reading\n#   that builds them from the recordings by name, which was not reached.\n# - figs1d-nesting-correct-trials and figs4a-reversal-delay depend on fig3j-decode-with-rev-onset and are\n#   blocked with it.\n# - fig4bc-fwd-rev-amplitude-frequency, rev-headswing-internalized, fig4d-fwd-rev-phase-uncorrelated,\n#   fig4fgh-early-late-rev and fig4jk-phase-stratifies-turn: not tested within the run's five hours. They rest on\n#   joint sine fits whose code is not published, run in three configurations (the three fit tables of the\n#   Zenodo zip), with trial filters tuned per panel in figure_4.ipynb and an earlier curation table\n#   (20240917_rev_code_labeling.csv) that is not deposited.\n\n# %% [markdown]\n# ## Summary\n#\n# | Claim | Outcome |\n# |---|---|\n# | awa-recording-sample | reproduced |\n# | fig1b-directed-turns | blocked: data missing |\n# | figs1-ventral-turn-bias | reproduced |\n# | fig2c-command-projection | reproduced |\n# | fig2d-command-complex | reproduced |\n# | fig2f-headswing-complex | partially reproduced |\n# | fig2h-turn-split | reproduced |\n# | fig2j-period-nesting | partially reproduced (rests on an assumption) |\n# | figs1d-nesting-correct-trials | blocked (depends on fig3j) |\n# | fig3c-awa-response | reproduced |\n# | fig3ef-awa-shifts-rev-timing | partially reproduced (rests on an assumption) |\n# | fig3g-turn-delay | reproduced |\n# | fig3h-phase-biases-turn | not reproduced |\n# | fig3i-decode-at-stim | blocked: not tested in time |\n# | fig3j-decode-with-rev-onset | blocked: not tested in time |\n# | figs4a-reversal-delay | blocked (depends on fig3j) |\n# | fig4bc, rev-headswing-internalized, fig4d, fig4fgh, fig4jk | blocked: not tested in time |\n# | fig5cg-stimulation-terminates-rev | reproduced |\n# | fig5g-riv-terminates-rev | not reproduced |\n# | fig5l-no-turn-bias | reproduced |\n# | fig5i-termination-loading | partially reproduced (rests on an assumption) |\n# | fig5ij-command-neurons-predict-halt | not reproduced |\n# | fig5k-ramp-time-constant | not reproduced |\n# | fig5m-headswing-predicts-turn | not reproduced (seed sensitive) |\n# | fig6c-model-nesting | reproduced (seed sensitive) |\n#\n# A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the\n# differences from the paper's method.\n#\n# How the analysis differs from the paper's. Everything is computed from the authors' processed recordings on\n# Zenodo, since the dandiset holds raw images only; the paper's own intermediate tables are used only for the\n# curation labels. The command and headswing projections are rebuilt from the Methods (the code's\n# piecewise_pca_wrapper is a variant), and the projections table, the Butterworth-smoothed trial table and the\n# fitting code the paper used are not deposited. Where the paper's trial windows are not defined, both\n# readings are shown (the FWD window with and without the preceding turn).\n#\n# What was found about the data. DANDI:001623 holds the raw imaging and NeuroPAL images only: no traces,\n# identities, command states or stimulation times, and placeholder subject and session metadata. In 27\n# half-brain recordings the DANDI series holds a quarter of the recording's planes, shaped as 12-plane volumes\n# where the files' own `dimension` says 4. In the processed recordings the turn states of 13 of 15 FC121\n# recordings hold only ventral turns, so they do not record turn direction after SMD and RIV stimulation;\n# the paper's code labels those turns by hand.\n\n# %%\nprint(f'notebook run time {(time.time() - T0) / 60:.1f} min; peak memory {resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6:.2f} GB')\n"
}
```

```
File created successfully at: /tmp/claude/nb_src_part5.py (file state is current in your context — no need to Read it back)
```

**Agent**

Now fixing the conclusion texts to match the printed numbers.

**Agent calls Bash**

```bash
cd /tmp/claude; python - <<'EOF'
import re
p2=open('nb_src_part2.py').read()
p2=p2.replace("""# **Result: reproduced.** Under reading (a) 11 classes exceed |mean r| = 0.77 (9 to 11 allowed), 7 of the 8
# named locomotion classes are among the 12 largest, and OLQD, OLQV, URYD and URYV are positive. Reading (b)
# gives 17 classes. Several classes above the threshold rest on one neuron (printed above).""",
"""# **Result: reproduced.** Under reading (a) 10 classes exceed |mean r| = 0.77 (9 to 11 allowed; 9 with
# "REMV" merged into RMEV), 7 of the 8 named locomotion classes are among the 12 largest (8 of 8 with the
# merge), and OLQD, OLQV, URYD and URYV are positive (0.42 to 0.59). Reading (b) gives 16 classes. Two classes
# above the threshold, AVB and REMV, rest on one neuron each.""")
p2=p2.replace("""# (AUROC 0.87, p far below 0.05) and its derivative more (0.96), against 0.41 to 0.52 for the command
# projection and 0.55 to 0.67 for its derivative.""","""# (AUROC 0.87, p far below 0.05) and its derivative more (0.96), against 0.48 (reading a) and 0.41
# (reading b) for the command projection and 0.67 and 0.55 for its derivative.""")
open('nb_src_part2.py','w').write(p2)
p4=open('nb_src_part4.py').read()
p4=p4.replace("""# **Result: not reproduced.** SMDV predicts the turn at onset (0.86), but the headswing projection at onset is
# at 0.53 or below under both readings of the projection, not above 0.54 as required.""","""# **Result: not reproduced.** SMDV predicts the turn at onset (0.86), but the headswing projection at onset is
# 0.527 under the claim's seed with the Methods projection and 0.503 with the code's, not above 0.54. Over the
# five seeds the Methods projection gives 0.527 to 0.549, above 0.54 under two of them.""")
p4=p4.replace("""# **Result: reproduced.** As coded, the KS test of the coupled against the shifted uncoupled ratios gives D =
# 0.344 (within 0.36 +- 0.036), p far below 0.05, with 632 uncoupled intervals against the reported 635, and
# the coupled ratios as plotted peak near 1, 2 and 3. Without the undescribed +0.5 shift D is 0.19 and the
# coupled ratios peak near half-integers. The seed range is printed above.""","""# **Result: reproduced.** As coded, the KS test of the coupled against the shifted uncoupled ratios gives D =
# 0.372 under the claim's seed (within 0.36 +- 0.036), p far below 0.05, with 637 uncoupled intervals against
# the reported 635, and the coupled ratios as plotted peak near 1, 2 and 3. Over five seeds D is 0.367 to
# 0.422, outside the tolerance under one. Without the undescribed +0.5 shift D is 0.197 to 0.238 and the
# coupled ratios peak near half-integers (0.7, 1.5, 2.5).""")
open('nb_src_part4.py','w').write(p4)
EOF
grep -n "Result" /tmp/claude/nb_src_part*.py | cut -c1-120
```

```
/tmp/claude/nb_src_part2.py:63:# **Result: reproduced.** The worms of Figure 3E-F number 39, as reported (all FC134 reco
/tmp/claude/nb_src_part2.py:109:# **Result: reproduced.** Ventral turns are the majority (866 of 1312, binomial p far be
/tmp/claude/nb_src_part2.py:139:# **Result: reproduced.** Under both readings the projection is higher on REV than on FW
/tmp/claude/nb_src_part2.py:193:# **Result: reproduced.** Under reading (a) 10 classes exceed |mean r| = 0.77 (9 to 11 a
/tmp/claude/nb_src_part2.py:239:# **Result: partially reproduced.** SMDD has the largest positive mean r, SMDV is negati
/tmp/claude/nb_src_part2.py:274:# **Result: reproduced.** At turn onset the headswing projection separates ventral from 
/tmp/claude/nb_src_part3.py:60:# **Result: partially reproduced.** Under reading (a) the ratios are enriched near intege
/tmp/claude/nb_src_part3.py:106:# **Result: reproduced.** 189 trials from 35 worms, as reported; with the coded slice t 
/tmp/claude/nb_src_part3.py:141:# **Result: partially reproduced.** With the curated REVs and the FWD window that includ
/tmp/claude/nb_src_part3.py:160:# **Result: reproduced.** Under every reading the median delay from the last stimulation
/tmp/claude/nb_src_part3.py:197:# **Result: not reproduced.** With the curated REVs and the turn-inclusive window, n is 
/tmp/claude/nb_src_part4.py:50:# **Result: reproduced.** With the code's stimulation set (reading a) the four targets gi
/tmp/claude/nb_src_part4.py:63:# **Result: not reproduced.** RIV gives 11 stimulations in 4 worms and p = 0.079 as repor
/tmp/claude/nb_src_part4.py:98:# **Result: reproduced.** With the code's turn labels the table has 139 stimulations (VEN
/tmp/claude/nb_src_part4.py:179:# **Result: partially reproduced.** With the loading in magnitude, balanced accuracy cor
/tmp/claude/nb_src_part4.py:200:# **Result: not reproduced.** RMEV predicts halting (0.787) and AVA is at chance (0.500)
/tmp/claude/nb_src_part4.py:239:# **Result: not reproduced.** SM
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
sed -i 's/the acquisition notes of six recordings name another strain/the acquisition notes of seven recordings name another strain (FC114, FC121 or FC133)/' /tmp/claude/nb_src_part1.py; grep -c "seven recordings" /tmp/claude/nb_src_part1.py; python - <<'EOF'
import json
nb=json.load(open('entries/fouke-2025/reproduce_fouke_2025.ipynb'))
for c in nb['cells'][:3]: print(c['cell_type'], ''.join(c['source'])[:600]); print('---')
EOF
grep -n "def check\|install\|embedded\|tag\|python" tools/entry.py | head -60
```

```
1
markdown # Reproducing Fouke et al. (2025) from dandiset 001453

**Paper.** Fouke KE, He Z, Loring MD, Naumann EA (2025). Neural circuits underlying divergent
visuomotor strategies of zebrafish and *Danionella cerebrum*. *Current Biology*.
[doi:10.1016/j.cub.2025.04.027](https://doi.org/10.1016/j.cub.2025.04.027). This attempt used the
full text of the accepted author manuscript in PubMed Central (PMC12218792); the version of record
is not open access.

**Dandiset.** [DANDI:001453](https://dandiarchive.org/dandiset/001453/0.250518.1950), version
0.250518.1950. The paper cites no DANDI version (its data
---
code import time
import warnings

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import statsmodels.api as sm
from scipy import stats
[... 79 more lines not kept]
```

**Agent**

The entry check flags any literal with more than 200 numbers as embedded data, and my helper dictionaries are large. Checking whether helpers are scanned.

**Agent calls Bash**

```bash
sed -n 60,180p tools/entry.py
```

```
from jsonschema import Draft202012Validator

sys.path.insert(0, str(Path(__file__).resolve().parent))
from roots import PROTOCOL, REGISTRY  # noqa: E402

ROOT = REGISTRY   # the records (tools/roots.py)
PYTHON_VERSION = "3.13"
HARNESS = ["ipykernel", "nbconvert"]      # needed to execute, not part of the entry
STAMP = ".clean-run.json"                 # beside the executed copies: what they were made from (entry_hash)
RUN_VERSION = 1                           # raise when `run` changes in a way that changes what a run produces
REUSE_DAYS = 30                           # executed copies older than this are made again
MAX_LITERAL_NUMBERS = 200                 # more numbers than this in one literal is "embedded data"

EMBEDDED_IMAGE = re.compile(r"data:image/|iVBORw0KGgo|/9j/4AAQ")
READS_A_FIGURE = re.compile(r"""(imread|Image\.open|IPython\.display\.Image|display\.Image)\s*\(""")
LOCAL_PATH = re.compile(r"""["'](?:~/|/(?:Users|home|tmp|mnt|media|Volumes|data|scratch)/|[A-Za-z]:[\\/])""")
LONG_LITERAL = re.compile(r"[\[(]\s*(?:-?\d+\.?\d*(?:e-?\d+)?\s*,\s*){%d,}" % MAX_LITERAL_NUMBERS)


class Report:
[... 101 more lines not kept]
```

**Agent**

No list in the helper comes close to 200 numbers. Writing the entry files.

**Agent calls Bash**

```bash
cd entries/dunn-2025; cat > requirements.in <<'EOF'
fsspec
aiohttp
h5py
matplotlib
numba
numpy
pandas
remfile
requests
scikit-learn
scipy
statsmodels
EOF
cat > entry.yaml <<'EOF'
schema_version: 1
name: dunn-2025
type: reproduction
title: Short-term memory by distributed oscillators in C. elegans (Dunn et al. 2025)
description: Tests the findings of Dunn, Costello, Borchardt, Sprague, Chiu, Miller, L'Etoile and Kato
  (2025) on dandiset 001623 and on the processed recordings the authors deposited for the paper on Zenodo
  (record 17353307). The dandiset holds only the raw whole-brain images of 95 recordings, so every claim is
  computed from the processed recordings, one per DANDI subject. It covers the recording sample, turn bias,
  the command and headswing projections, the AWA stimulation experiments, the stimulation of headswing
  complex neurons and the Figure 6 model; the sine-fit analyses of Figure 4, the Figure 3I and 3J decoders and
  the freely crawling data of Figure 1B are not tested.
license: Apache-2.0
notebooks:
- path: reproduce_dunn_2025.ipynb
  title: Reproducing Dunn et al. (2025) from DANDI:001623 and Zenodo 17353307
  runtime_minutes: 30
helpers:
- dunn.py
related:
- id: dandi:001623/0.251015.0312
  relation: uses_data
- id: zenodo:17353307/17353307
  relation: uses_data
- id: doi:10.1016/j.cub.2025.10.018
  relation: reproduces
EOF
grep -n "relation" ../../schemas/entry*.json 2>/dev/null | head; ls ../../schemas 2>/dev/null | head -30
```

```
46:        "required": ["id", "relation"],
53:          "relation": {"enum": ["uses_data", "reproduces", "derived_from", "references"]}
attempt.schema.json
claims.schema.json
entry.schema.json
paper-match.schema.json
record.schema.json
```

**Agent calls Bash**

```bash
cd  sed -n 40,60p schemas/entry.schema.json; . $TMPDIR/dv/bin/activate; python $TMPDIR/build.py entries/dunn-2025/reproduce_dunn_2025.ipynb; deactivate; python tools/entry.py lock entries/dunn-2025 2>&1 | tail -5; python tools/entry.py check entries/dunn-2025 2>&1 | tail -20; date -u
```

```
"related": {
      "type": "array",
      "minItems": 1,
      "items": {
        "type": "object",
        "additionalProperties": false,
        "required": ["id", "relation"],
        "properties": {
          "id": {
            "description": "A dataset as <archive>:<id>[/<version>] (dandi:000003/0.220126.1855), doi:<doi>, or entry:<name>.",
            "type": "string",
            "pattern": "^(dandi:[0-9]{6}(/.+)?|doi:10\\.[0-9]{4,9}/.+|entry:[a-z0-9]+(-[a-z0-9]+)*|[a-z][a-z0-9-]*:[^\\s/]+(/\\S+)?)$"
          },
          "relation": {"enum": ["uses_data", "reproduces", "derived_from", "references"]}
        }
      }
    }
  }
}
74 cells
[... 3 more lines not kept]
```

**Agent**

The entry checks pass. It is 22:32 UTC. Starting the full clean run, about 30 minutes, which streams everything from DANDI and Zenodo.

**Agent calls Bash**

```bash
cd  time python tools/entry.py all entries/dunn-2025 2>&1 | tail -20; date -u
```

```
Installed kernelspec registry-dunn-2025 in executed/dunn-2025/.venv/share/jupyter/kernels/registry-dunn-2025
0 error(s)
pass  reproduce_dunn_2025.ipynb  (1700 s)

real	28m32.705s
user	36m36.794s
sys	0m39.496s
Wed Dec  9 23:01:04 UTC 2026
```

**Agent**

The clean run passed in 28 minutes. Checking the executed outputs against the conclusions.

**Agent calls Bash**

```bash
cd  ls executed/dunn-2025/; python - <<'EOF'
import nbformat
nb=nbformat.read('executed/dunn-2025/reproduce_dunn_2025.ipynb',4)
for c in nb.cells:
    if c.cell_type!='code': continue
    tags=c.metadata.get('tags',[])
    out=''.join(o.get('text','') for o in c.outputs if o.output_type=='stream')
    err=[o for o in c.outputs if o.output_type=='error']
    if err: print('ERROR in',tags)
    if any(t.startswith('claim:') for t in tags) or 'run time' in out or 'loaded' in out:
        key=[l for l in out.splitlines() if any(k in l for k in ('seed +0','reading (a)','coded slice','curated low+turn','True  low+turn','manual labels, FC121 + FC128','  a ','loaded','run time','20-fold x 100 seeds, seed +0','at onset, 20-fold','proj(headswing)  0','Figure 3E-F:','worms of Figure','S1C','0  ','2  '))]
        print(tags, '\n   '+'\n   '.join(key[:8]))
EOF
```

```
reproduce_dunn_2025.ipynb
result.json
[] 
   loaded 95 recordings in 643 s; peak memory 1.24 GB
['claim:awa-recording-sample'] 
   worms of Figure 3E-F: 39 worms | minutes 16.0-24.0, share in 14.4-26.4: 1.00 | sequences 8-38, share in 9-33: 0.92, median 16
['claim:figs1-ventral-turn-bias'] 
   S1C: 77 worms, ventral 866, dorsal 446, ventral share 0.660 (paper 124 worms, 927 and 403, share 0.697)
   (b) seed +0: variance of per-worm ratio 0.0655, binomial control 95th percentile 0.0248, share of control >= observed 0.000
['claim:fig2c-command-projection'] 
   reading (a): 50 of 50 recordings with REV > FWD at p < 0.05; AUROC REV vs FWD median 0.965, range 0.666-0.998
['claim:fig2d-command-complex'] 
   reading (a): classes kept 57, |mean r| > 0.77: 10; locomotion classes in top 12: 7 of 8
   reading (a) REMV merged: classes kept 56, |mean r| > 0.77: 9; locomotion classes in top 12: 8 of 8
['claim:fig2f-headswing-complex'] 
   
['claim:fig2h-turn-split'] 
   command reading (a) headswing   : ventral 578, dorsal 254, p = 2.27e-65, AUROC 0.871
   command reading (a) d headswing : ventral 578, dorsal 254, p = 9.92e-99, AUROC 0.959
   command reading (a) command     : ventral 578, dorsal 254, p = 0.423, AUROC 0.483
[... 78 more lines not kept]
```

**Agent**

All conclusions match the executed outputs. Now the attempt record; checking the schema first.

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import json
s=json.load(open('schemas/attempt.schema.json'))
print(s.get('required'))
for k,v in s['properties'].items():
    print(k, json.dumps(v)[:400])
EOF
```

```
['schema_version', 'id', 'datasets', 'paper', 'date', 'provenance', 'outcomes']
schema_version {"const": 3}
id {"type": "string", "pattern": "^[a-z0-9]+(-[a-z0-9]+)*$"}
datasets {"description": "Every dataset the attempt used (docs/protocol.md, \"Record the attempt\").", "type": "array", "minItems": 1, "items": {"description": "A dataset the attempt used: the archive, the dataset's identifier there, the pinned version, and how the paper relates to it.", "type": "object", "additionalProperties": false, "required": ["archive", "id", "version", "relation"], "properties": {"a
missing_datasets {"description": "Datasets the paper's claims rest on that this attempt could not use; claims that need one are blocked with dataset_missing.", "type": "array", "items": {"type": "object", "additionalProperties": false, "required": ["why"], "properties": {"archive": {"type": "string"}, "id": {"type": "string"}, "name": {"type": "string"}, "why": {"type": "string"}}}}
paper {"type": "string", "pattern": "^doi:10\\.[0-9]{4,9}/.+$"}
date {"type": "string", "format": "date"}
entry {"description": "The entry this attempt produced (its name), if any.", "type": "string"}
deprecated {"description": "Set when the attempt no longer stands, for example because its claims were written without the paper's full text. The record is kept as it was; its outcomes are shown but not counted.", "type": "object", "additionalProperties": false, "required": ["date", "reason"], "properties": {"date": {"type": "string", "format": "date"}, "reason": {"type": "string", "minLength": 1}, "supersed
provenance {"type": "object", "additionalProperties": false, "required": ["kind", "accountable"], "properties": {"kind": {"enum": ["agent", "person"]}, "accountable": {"description": "The person or organisation responsible for this attempt.", "type": "object", "additionalProperties": false, "required": ["name"], "properties": {"name": {"type": "string"}, "orcid": {"type": "string", "pattern": "^[0-9]{4}-[0-9
outcomes {
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import json
s=json.load(open('schemas/attempt.schema.json'))
print(json.dumps(s['properties']['outcomes']['items']['properties'])[:2500])
print(json.dumps(s['properties']['findings']['items']['properties'])[:2500])
print(json.dumps(s['properties']['provenance']['properties'])[:1500])
print(json.dumps(s['properties']['datasets']['items']['properties'])[:800])
EOF
```

```
{"claim": {"description": "Claim id from the target's claims file.", "type": "string"}, "outcome": {"enum": ["reproduced", "partially_reproduced", "not_reproduced", "blocked"], "description": "Describes the result, not the method: whether the effect the claim states was found. Differences in method from the paper go in `deviations`."}, "blocked_by": {"description": "Required when outcome is blocked.", "enum": ["data_missing", "metadata_insufficient", "methods_underspecified", "data_unreadable", "dataset_missing", "too_large", "not_runnable", "other"]}, "notes": {"description": "What differs, or what was missing, stated factually.", "type": "string"}, "notebook": {"description": "Path of the notebook within the entry.", "type": "string"}, "output": {"description": "Which output shows the result, e.g. a cell tag.", "type": "string"}, "measured": {"description": "The values obtained, for claims with expected values: one number, or one per expected value, in the same order.", "oneOf": [{"type": "number"}, {"type": "array", "minItems": 1, "items": {"type": "number"}}]}, "deviations": {"description": "How the test differed from the paper's method or data, e.g. one session of four, or a substituted model.", "type": "array", "items": {"type": "string", "minLength": 1}}, "assumed": {"description": "True when the outcome rests on an assumption about a method the paper leaves open: a choice the paper best supports, stated in a deviation that says what was assumed and why (docs/protocol.md, Author, step 1.6).", "type": "boolean"}, "seed_sensitive": {"type": "boolean", "description": "True when the outcome is not the same under all five seeds the protocol asks for (docs/protocol.md, Author, step 3)."}, "proposed": {"description": "A change of outcome found after the last verification round, held until a further round agrees with it.", "type": "object", "additionalProperties": false, "required": ["outcome", "reason"], "properties": {"outcome": {"enum": ["reproduced", "partially_r
[... 3 more lines not kept]
```

**Agent**

Writing the attempt record.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/rec; cat > $TMPDIR/rec/make.py <<'PYEOF'
import yaml
NB = 'reproduce_dunn_2025.ipynb'
CODE = 'https://github.com/focolab/2025-dunn-et-al-curr-biol at commit 98016334b89ef087bdf39de938dad52a2cc8a47a'
WIN = ("The FWD window before a REV is the low run plus the turn that precedes it, an assumption. The paper's trial "
       "table defines state_onset_preceding_rev without published code; 27 of the 132 curated REVs have their last "
       "stimulation in that turn, and only this window recovers the paper's counts (132 REVs, 209 trials against 213, "
       "39 worms). The low-only window is shown too.")
def o(claim, outcome, notes, **kw):
    d = dict(claim=claim, outcome=outcome)
    if outcome != 'blocked':
        d['notebook'] = NB; d['output'] = f'claim:{claim}'
    d.update({k: v for k, v in kw.items() if k not in ('deviations',)})
    d['notes'] = notes
    if kw.get('deviations'): d['deviations'] = kw['deviations']
    return d
TIME = ("Not tested. The run stopped analysing at its time limit before this claim was reached; ")
outcomes = [
 o('awa-recording-sample', 'reproduced',
   "Worms of Figure 3E-F, 39 (all FC134 recordings, 50, outside the tolerance). In those 39 all recordings last 16.0 to 24.0 min, "
   "92% have 9 to 33 FWD-REV-TURN sequences (8 to 38, median 16), and the 95 recordings have 45 to 140 neurons. Over all 50 FC134 "
   "recordings 86% have 9 to 33 sequences.", measured=[39],
   deviations=["Counted on the processed recordings of Zenodo 17353307, since the dandiset holds raw images only.",
               "The 39 worms are those of the fig3ef trial set, which rests on the FWD-window assumption of that claim."]),
 o('fig1b-directed-turns', 'blocked',
   "The freely crawling recordings are not in DANDI:001623 (95 whole-brain imaging recordings), not in Zenodo 17353307 "
   "(processed imaging recordings and intermediate tables), and the paper's code holds only binned counts typed into figure_1.ipynb.",
   blocked_by='data_missing'),
 o('figs1-ventral-turn-bias', 'reproduced',
   "Over 77 recordings of the NeuroPAL strains (FC111, FC128, FC134), 866 ventral and 446 dorsal turns, ventral share 0.660 "
   "(binomial p = 1.8e-31). S1B, 71 worms with more than 2 unstimulated turns, 1101 turns, pooled share 0.650. Chi-square "
   "homogeneity chi2 = 272.1, df 70, p = 1.3e-25; per-worm ratio variance 0.0655 against a binomial 95th percentile of 0.0245 "
   "to 0.0249 over five seeds (no control draw as large). The counts are reported, not judged, as the criterion says, since the "
   "dataset holds 77 such worms where the paper's S1C list holds 124.", measured=[866, 446, 71, 1101],
   deviations=["The paper's S1C list covers 124 recordings from 2020 to 2024; the two datasets hold 77 recordings with turn states in these strains."]),
 o('fig2c-command-projection', 'reproduced',
   "In all 50 recordings of Figure 2D the projection is higher on REV than on FWD frames at p < 0.05 under both readings; AUROC "
   "median 0.965 (range 0.666 to 0.998) for reading (a) and 0.950 (0.748 to 0.996) for reading (b).",
   deviations=["PCA uses the TV-regularized derivatives precomputed in the pickles; their parameters are not stored in them."]),
 o('fig2d-command-complex', 'reproduced',
   "Reading (a), 10 classes with |mean r| > 0.77 (9 with the label REMV merged into RMEV), 7 of the 8 named locomotion classes "
   "among the 12 largest (8 of 8 merged), OLQD 0.50, OLQV 0.42, URYD 0.59, URYV 0.46. Reading (b), 16 classes above 0.77 and 6 of 8. "
   "AVB and REMV rest on one neuron each. 50 recordings.", measured=[10, 50],
   deviations=["Class names drop whitespace, '?' and an L/R suffix; labels in parentheses are kept as their own classes."]),
 o('fig2f-headswing-complex', 'partially_reproduced',
   "SMDD has the largest positive mean r (0.69), SMDV is negative and first by magnitude (-0.77; -0.82 with the code's segments), "
   "and 21 classes pass the 0.05 filter, but only 3 classes exceed 0.45 (SMDV, SMDD, RMDV) under both readings and with or "
   "without an added 5 s smoothing; 5 classes exceed 0.3.", measured=[3],
   deviations=["The residuals are taken from the PCA of derivatives box-smoothed over 5 s and detrended; the Methods do not give the smoothing before the PCA."]),
 o('fig2h-turn-split', 'reproduced',
   "Over 832 turns (578 ventral, 254 dorsal) of the 50 recordings, at turn onset the headswing projection separates the directions "
   "(AUROC 0.871, p = 2.3e-65) and its derivative more (0.959), against 0.483 (reading a) and 0.410 (reading b) for the command "
   "projection and 0.671 and 0.548 for its derivative.",
   deviations=["The headswing projection itself is the detrended cumulative sum of the projection of residual derivatives; the derivative is that projection."]),
 o('fig2j-period-nesting', 'partially_reproduced',
   "Reading (a), 25 worms. With the command projection as PC1 of dF/F and the headswing projection in its integrated form, 272 "
   "command intervals and 848 headswing peaks, ratios near an integer 0.485 against 0.385 in the shuffle, KS D = 0.124, "
   "p = 0.0004 (0.123 to 0.125 over five seeds). With the integrated PC1 of derivatives D = 0.134. Only the derivative form of "
   "the headswing projection puts D in the band (0.150 to 0.152, 299 to 301 intervals, 1072 to 1076 peaks). Reading (b) gives "
   "D = 0.076 to 0.082 with weak enrichment (0.243 against 0.212).", measured=[0.124, 272, 848], assumed=True,
   deviations=["The code reads PC1_dff and PC_DV_dff from 20250201_projections_df.csv, which is not deposited; the projections are rebuilt here, and the integrated headswing projection is taken as the closer match to a projection of dF/F, an assumption.",
               "Traces are min-max scaled before find_peaks so that its prominence 0.05 applies; the scale of the code's traces is not known (an assumption).",
               "Shuffles use the claim's seed in place of the code's seed 0."]),
 o('figs1d-nesting-correct-trials', 'blocked',
   "It depends on fig3j-decode-with-rev-onset, which was not tested. Run as a preview with the paper's COMBINED labels, the KS "
   "tests gave p = 0.046 to 0.075 over 58 to 61 intervals; this was not run in the notebook and decides nothing.",
   blocked_by='other'),
 o('fig3c-awa-response', 'reproduced',
   "35 AWA neurons in 35 worms, 189 trials. With the coded slice t = -8.118, p = 1.82e-09, matching Table S2; with the window the "
   "criterion describes (stimulation offset plus or minus 20 SEM) t = -7.832, p = 4.1e-09. Per trial (b), t = -12.5. The "
   "response is above baseline.", measured=[-8.118, 189, 35],
   deviations=["As coded the stimulation slice starts at the first sample (t = -10 s), since its start index is the first t below dur - 20 SEM; both that slice and the described window are shown."]),
 o('fig3ef-awa-shifts-rev-timing', 'partially_reproduced',
   "Curated REVs, FWD window with the preceding turn, every onset: 209 trials in 39 worms; KS D = 0.233 against the FC111 control "
   "(p = 3.1e-10) and 0.208 against the code's control from the AWA recordings, below the 0.261 to 0.319 band; 20% of stimulated "
   "times fall in the first 5 s against 9% of the control. Last onset only, 132 trials, D = 0.53. Across all 16 readings D runs "
   "from 0.056 to 0.533 and none falls in the band.", measured=[0.233, 209], assumed=True,
   deviations=[WIN, "The curation label 'Possibly rejectable' is 0 for all 132 rows of the deposited table, so the curated set is the table's REVs."]),
 o('fig3g-turn-delay', 'reproduced',
   "Curated, turn-inclusive window, 132 trials, median 45.2 s, 86% in 27 to 99 s. Under the other readings the median is 47.1 to "
   "52.9 s and 77% to 88% fall in the interval.", deviations=[WIN]),
 o('fig3h-phase-biases-turn', 'not_reproduced',
   "Curated REVs with the turn-inclusive window give n = 132 as reported, but no reading gives LLR p < 0.05: phase of the "
   "derivative form beta 0.161 (box) and -0.129 (Butterworth), p 0.65 and 0.70; phase of the integrated form beta -0.792, LLR "
   "p = 0.083 (box) and -0.408, p = 0.33. Uncurated and low-only readings give LLR p 0.09 to 0.98.", measured=[0.161, 132],
   deviations=[WIN, "The phase column of the paper's table is not reproducible from published code; the phase is rebuilt from the Methods' description on the rebuilt headswing projection."]),
 o('fig3i-decode-at-stim', 'blocked', TIME + "the decoders use some twenty trial features of the paper's unpublished trial tables, to be rebuilt from the recordings by name.", blocked_by='other'),
 o('fig3j-decode-with-rev-onset', 'blocked', TIME + "it shares the feature tables of fig3i-decode-at-stim.", blocked_by='other'),
 o('figs4a-reversal-delay', 'blocked', "It depends on fig3j-decode-with-rev-onset, which was not tested.", blocked_by='other'),
 o('fig4bc-fwd-rev-amplitude-frequency', 'blocked', TIME + "the joint sine fits have no published code, the figure uses three fit configurations with trial filters tuned per panel, and the earlier curation table 20240917_rev_code_labeling.csv that removes 'bad activity' recordings is not deposited.", blocked_by='other'),
 o('rev-headswing-internalized', 'blocked', "It depends on fig4bc-fwd-rev-amplitude-frequency and fig4fgh-early-late-rev, which were not tested.", blocked_by='other'),
 o('fig4d-fwd-rev-phase-uncorrelated', 'blocked', "It depends on fig4bc-fwd-rev-amplitude-frequency, which was not tested.", blocked_by='other'),
 o('fig4fgh-early-late-rev', 'blocked', "It depends on fig4bc-fwd-rev-amplitude-frequency, which was not tested.", blocked_by='other'),
 o('fig4jk-phase-stratifies-turn', 'blocked', "It depends on fig4bc-fwd-rev-amplitude-frequency, which was not tested.", blocked_by='other'),
 o('fig5cg-stimulation-terminates-rev', 'reproduced',
   "With the code's stimulation set: SMDV 131 stimulations in 14 worms, D = 0.427, p = 5.2e-22; SMDD 45 in 7, D = 0.213, "
   "p = 0.030; RIA nrV 74 in 10, D = 0.248, p = 1.9e-04; RIA nrD 112 in 14, D = 0.1475, p = 0.0145, each matching the reported "
   "values, with 26% to 56% of stimulated times in the first 5 s against 18% to 22% of the control. With every REV-timed "
   "stimulation (no dictionary) nrD gives D = 0.098, p = 0.25.", measured=[0.427, 0.213, 0.248, 0.1475],
   deviations=["Stimulation targets come from the code's stim_localization_dict and the stimulation set from its halt_continue_dict; the pickles hold only the illumination rectangles."]),
 o('fig5g-riv-terminates-rev', 'not_reproduced',
   "11 RIV stimulations in 4 worms, p = 0.0788 as reported, but D = 0.368, outside 0.248 plus or minus 0.025. With 11 and 985 "
   "values a D of 0.248 gives an asymptotic p of 0.44 and a D of 0.368 gives 0.076, so the reported p goes with D = 0.368; the "
   "claims file notes the code printed 0.368. 45% of RIV times fall in the first 5 s against 22% of the control.",
   measured=[0.368, 11]),
 o('fig5l-no-turn-bias', 'reproduced',
   "With the code's manual turn labels (dorsal_ventral_dict), 139 stimulations; VEN class 61 ventral and 26 dorsal, DOR class 32 "
   "and 20 (paper 65/30 and 38/24); chi-square p = 0.298, Fisher p = 0.353; ventral share 0.70 and 0.62. With the turn states "
   "the test finds a bias (373 stimulations, p = 3.6e-06; FC128 only p = 0.011), but the states of 13 of 15 FC121 recordings "
   "hold only ventral turns.",
   deviations=["The turn label is taken from the code: get_stim_psth_df in linear_modeling_haltcont_dv.py labels the turn after each halt stimulation from dorsal_ventral_dict, and Figure S6A aggregates 'TURN data from individual neuron stimulations'. The claims file does not name the label's source."]),
 o('fig5i-termination-loading', 'partially_reproduced',
   "191 RIA trials (59 halt, 132 continue). 20 folds over 100 seeds: 17 neurons; balanced accuracy against |loading| r = 0.557, "
   "p = 0.020 (0.552 to 0.557 over five seeds), within tolerance; against the signed loading r = -0.348, p = 0.17. 5 folds over 10 "
   "seeds: 30 neurons, |loading| r = 0.599. The neuron count (17) is outside 23 plus or minus 2.3.", measured=[0.557, 17], assumed=True,
   deviations=["The loading is taken in magnitude, an assumption: with the signed loading the correlation is negative, and RMEV, which the paper highlights for high accuracy, loads negatively on the command projection.",
               "A neuron class is fitted when each label has at least as many trials as folds and at least 10, a choice; the paper says 'enough trials' without a number.",
               "The SVM is scikit-learn SVC with a linear kernel on standard-scaled dF/F and derivative at the frame before onset."]),
 o('fig5ij-command-neurons-predict-halt', 'not_reproduced',
   "At onset (20 folds, 100 seeds) RMEV 0.787, proj(command) 0.777, AVA 0.500, OLQV 0.500, URX 0.484; the same under five seeds. "
   "Only RMEV of the three named neurons exceeds 0.54 and AVA; AVA is below 0.6. OLQV reaches 0.61 to 0.69 at 5 to 9 s before onset."),
 o('fig5m-headswing-predicts-turn', 'not_reproduced',
   "59 halt trials with a turn label (40 ventral, 19 dorsal), 5 folds over 10 seeds. proj(headswing) at onset 0.527 (Methods "
   "projection) and 0.503 (code's segments) under the claim's seed; SMDV 0.863 at onset. Over five seeds the Methods projection "
   "gives 0.527, 0.535, 0.546, 0.549 and 0.540, above 0.54 under two.", seed_sensitive=True,
   deviations=["20-fold cross-validation, as in the Methods, cannot run with 19 dorsal trials; the 5-fold, 10-seed variant of the code is used.",
               "Turn labels are the code's manual labels (dorsal_ventral_dict)."]),
 o('fig5k-ramp-time-constant', 'not_reproduced',
   "Over 25 worms, 478 REV epochs (409 rise-then-high), all fits converged; Pearson r between time constant and duration is "
   "-0.164 and -0.149 (projection a, time in seconds and scaled) and -0.264 (projection b), and -0.232 and -0.325 for rise-then-high "
   "reversals; all negative with p < 0.002. The paper's 167 reversals suggest a selection the paper does not describe.",
   measured=[-0.164, 478]),
 o('fig6c-model-nesting', 'reproduced',
   "The model of figure_6.ipynb run with the claim's seed: 637 uncoupled intervals (paper 635), KS with the coded +0.5 shift "
   "D = 0.372, p = 3.3e-44; coupled ratios as plotted peak at 1.1, 2.1 and 3.1. Over five seeds D = 0.367, 0.396, 0.367, 0.382 "
   "and 0.422 (the last outside the tolerance). Without the shift D = 0.197 to 0.238 and the coupled ratios peak at 0.7, 1.5 and 2.5.",
   measured=[0.372], seed_sensitive=True,
   deviations=["The OU noise is drawn from a numpy Generator with the claim's seed; the notebook used np.random.seed(42). The Euler loop is compiled with numba."]),
]
rec = dict(
 schema_version=3, id='dunn-2025-01',
 datasets=[dict(archive='dandi', id='001623', version='0.251015.0312', doi='10.48324/dandi.001623/0.251015.0312', relation='primary')],
 paper='doi:10.1016/j.cub.2025.10.018', date='2026-12-09', entry='dunn-2025',
 provenance=dict(kind='agent', accountable=dict(name='CatalystNeuro'),
                 agent=dict(harness='Claude Code', model='claude-opus-5-5', protocol='pilot-20'),
                 runner=dict(platform='GitHub Actions', url='https://github.com/encorescience/encore-registry/actions/runs/48407943575')),
 inputs=[
  dict(what="The paper's processed recordings, one pickled data-class object per DANDI subject (dF/F, NeuroPAL identities, AVA command states, stimulation events), and from intermediate_datafiles.zip the curation table 20241108_rev_code_labeling.csv (REV codes and the COMBINED decoder outcome). Deposited by the paper's authors for the paper on Zenodo, record 17353307; every tested claim is computed from these recordings, since the dandiset holds raw images only.",
       source='doi:10.5281/zenodo.17353307'),
  dict(what="Recording lists per strain, the stimulation targets (stim_localization_dict), the manual halt/continue labels (halt_continue_dict), the manual turn labels after halt stimulations (dorsal_ventral_dict), and the Figure 6 model and its parameters, from shared_globals_and_stylization_paper_20250915.py and figure_6.ipynb.",
       source=CODE)],
 outcomes=outcomes,
 findings=[
  dict(kind='data_missing', about='data', severity='major', notebook=NB, output='finding-dandi-raw-only',
       statement="DANDI:001623 holds only the raw volumetric GCaMP series (95 files) and NeuroPAL images (87 files): no processing module, ROIs, traces, neuron identities, command states, stimulation events or intervals. Every analysis of the paper needs the processed recordings, which are on Zenodo (record 17353307) and are not linked from the dandiset's metadata; the dandiset links the code repository, whose README points to them."),
  dict(kind='metadata_error', about='data', severity='major', notebook=NB, output='finding-fc134-planes',
       statement="In the 27 four-plane recordings of 2024-04 to 2024-07, CalciumImageSeries data hold 250 or 375 time points of 12 planes (3000 or 4500 planes), labelled 3.125 Hz, while the files' own dimension field gives 4 planes and the processed recordings have 3000 or 4500 four-plane volumes (12000 or 18000 planes, 16 or 24 minutes). The series hold a quarter of each recording, shaped as 12-plane volumes: the 12 plane slots of one time point are equally correlated with each other (0.577 at z distance 1, 4 and 8), unlike a 12-plane stack (0.133, 0.056, 0.059)."),
  dict(kind='metadata_insufficient', about='data', severity='major', notebook=NB, output='finding-dandi-raw-only',
       statement="Every file gives subject strain 'Unknown', a template session description and a placeholder date of birth (2000-01-01). The strain, and with it whether a recording is a control or which neuron was stimulated, is not in the dandiset; it comes only from lists in the paper's code."),
  dict(kind='metadata_insufficient', about='data', severity='major', notebook=NB, output='finding-fc121-turn-codes',
       statement="In the processed recordings on Zenodo 17353307 (the paper's deposited data, not the dandiset's files), the AVA turn states of 13 of the 15 FC121 recordings contain only 'fall1 (V)' turns and one only 'fall2 (D)' turns, so they do not record turn direction after SMD and RIV stimulation; the paper's code labels those turns by hand (dorsal_ventral_dict). An analysis of turn direction from the states gives a spurious bias (fig5l-no-turn-bias, p = 3.6e-06 against 0.30 with the hand labels)."),
  dict(kind='metadata_error', about='data', severity='minor', notebook=NB, output='sanity',
       statement="The acquisition notes in seven processed recordings name another strain than the code's lists: three FC121 recordings say FC114, two FC111 recordings say FC121 (copied notes, no stimulations), and two FC134 recordings say FC133."),
  dict(kind='methods_unavailable',
       statement="Not published, so taken as assumptions here (questions for the authors): (1) how the paper's trial table defines the state before a REV (state_onset_preceding_rev); the curated REVs and counts of Figure 3E-H are recovered only when it includes the turn preceding the low state; (2) how proj(command) and proj(headswing) were scaled before peak finding in Figure 2J, and whether PC_DV_dff is a projection of dF/F; (3) whether the command projection loading in Figure 5I is signed or in magnitude; (4) the code of the Figure 4 sine fits, the Figure 5K exponential fit and its reversal selection (167 reversals), and the trial features of Figure 3I and 3J. The files 20250201_projections_df.csv, 20241203_rev_df_butterlp.csv and 20240917_rev_code_labeling.csv that the figure notebooks read are not in the Zenodo deposit."),
  dict(kind='paper_inconsistency',
       statement="Figure 5G and Table S2 give RIV KS D = 0.248 with p = 0.078 for 11 stimulations; a D of 0.248 at these sample sizes gives p near 0.44, and the deposited data give D = 0.368 with p = 0.0788, the value the claims file says the paper's notebook printed."),
  dict(kind='code_mismatch',
       statement="figure_6.ipynb adds 0.5 to the uncoupled model's duration ratios before the KS test and adds 0.5 to both distributions in the plotted histogram, which the paper does not describe; without the shift the coupled ratios peak near half-integers and D is 0.20 to 0.24. figure_3.ipynb's Figure 3C t-test window starts at -10 s, not at the stimulation offset as the code's comment says."),
 ])
s = yaml.safe_dump(rec, sort_keys=False, width=110, allow_unicode=True)
open('attempts/dunn-2025-01.yaml', 'w').write(s)
print(len(outcomes))
PYEOF
cd  python $TMPDIR/rec/make.py; python - <<'EOF'
import yaml
c=yaml.safe_load(open('claims/dunn-2025.yaml')); a=yaml.safe_load(open('attempts/dunn-2025-01.yaml'))
ci=[x['id'] for x in c['claims']]; ai=[x['claim'] for x in a['outcomes']]
print(set(ci)-set(ai), set(ai)-set(ci), len(ci), len(ai))
EOF
```

```
29
set() set() 29 29
```

**Agent**

All 29 claims have an outcome. Fixing the wording of the time-blocked notes, then writing the README.

**Agent calls Bash**

```bash
cd  sed -i 's/TIME = ("Not tested. The run stopped analysing at its time limit before this claim was reached; ")/TIME = ("Not tested within the run'"'"'s five hours; analysis stopped to leave time for the full run and the record. ")/' $TMPDIR/rec/make.py; sed -i 's/TIME + "the decoders use/TIME + "The decoders use/; s/TIME + "it shares/TIME + "It shares/; s/TIME + "the joint sine fits/TIME + "The joint sine fits/' $TMPDIR/rec/make.py; python $TMPDIR/rec/make.py; grep -n "five hours" attempts/dunn-2025-01.yaml | head -3
cat > entries/dunn-2025/README.md <<'EOF'
# Dunn, Costello, Borchardt, Sprague, Chiu, Miller, L'Etoile & Kato (2025) from DANDI:001623

Tests the findings of [Dunn et al. (2025)](https://doi.org/10.1016/j.cub.2025.10.018) on
[DANDI:001623](https://dandiarchive.org/dandiset/001623/0.251015.0312) and on the processed recordings the
authors deposited for the paper on Zenodo ([record 17353307](https://doi.org/10.5281/zenodo.17353307)). The
dandiset holds only the raw whole-brain images of 95 recordings, so every claim is computed from the processed
recordings, one per DANDI subject.

| Claim | Outcome |
|---|---|
| Recording sample of the AWA experiments (39 worms, 16-24 min, 45-140 neurons) | Reproduced |
| Directed turns in freely crawling worms (Figure 1B) | Blocked: data missing |
| Ventral turn bias and its spread across worms (Figure S1) | Reproduced |
| PC1 encodes the command state sequence (Figure 2C) | Reproduced |
| Command complex: 10 classes above 0.77 (Figure 2D) | Reproduced |
| Headswing complex: 6 classes above 0.45, SMDD and SMDV (Figure 2F) | Partially reproduced |
| Turn directions split in headswing space (Figure 2H) | Reproduced |
| Period nesting of command and headswing cycles (Figure 2J) | Partially reproduced, resting on an assumption |
| AWA response to stimulation (Figure 3C) | Reproduced |
| AWA stimulation shifts the time to reversal (Figure 3E-F) | Partially reproduced, resting on an assumption |
| Turn follows the last stimulation by 30-90 s (Figure 3G) | Reproduced |
| Headswing phase at stimulation biases the turn (Figure 3H) | Not reproduced |
| Headswing complex stimulation terminates reversals (Figure 5C-F) | Reproduced |
| RIV stimulation (Figure 5G) | Not reproduced |
| No turn bias from headswing neuron stimulation (Figure 5L, S6A) | Reproduced |
| Halt predictivity correlates with command loading (Figure 5I) | Partially reproduced, resting on an assumption |
| OLQV, RMEV and URX predict halting (Figure 5I-J) | Not reproduced |
| Ramp time constant correlates with reversal duration (Figure 5K) | Not reproduced |
| Headswing activity predicts the evoked turn (Figure 5M) | Not reproduced |
| Coupled oscillator model produces nesting (Figure 6C) | Reproduced |
| Decoders of Figure 3I-J, Figures S1D and S4A, the sine fits of Figure 4 (nine claims) | Blocked: not tested in this run |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the
differences from the paper's method.

What was found about the data: the dandiset has no processed data and placeholder subject metadata; in 27
half-brain recordings its image series hold a quarter of each recording's planes, shaped as 12-plane volumes;
in the deposited processed recordings the turn states of the FC121 recordings do not record turn direction.
Checks made: the 95 recordings match the dandiset's subjects one to one, with durations, neuron counts and
volume rates as the Methods state; no recording is deposited twice; stimulation frames lie inside each
recording. The record, with the reasons and the differences from the paper's method, is
[`attempts/dunn-2025-01.yaml`](../../attempts/dunn-2025-01.yaml).

- `reproduce_dunn_2025.ipynb`: the analysis. It takes about 30 minutes, ten of them streaming the 4.4 GB of
  processed recordings from Zenodo.
- `dunn.py`: loading the processed recordings without the authors' class, the recording lists and manual labels
  of the paper's code, the command and headswing projections, the computational control, and the Figure 6 model.
EOF
python tools/entry.py check entries/dunn-2025 2>&1 | tail -15; date -u
```

```
29
204:  notes: Not tested within the run's five hours; analysis stopped to leave time for the full run and the record.
210:  notes: Not tested within the run's five hours; analysis stopped to leave time for the full run and the record.
219:  notes: Not tested within the run's five hours; analysis stopped to leave time for the full run and the record.
0 error(s)
Wed Dec  9 23:03:19 UTC 2026
```

**Agent calls Bash**

```bash
cd $TMPDIR/repo/20250915_paper_submission; python - <<'EOF'
import json
c=[x for x in json.load(open('figure_4.ipynb'))['cells'] if x['cell_type']=='code']
s=''.join(c[2]['source']); print(s[2400:6000])
s=''.join(c[10]['source']); print(s[2400:5500])
s=''.join(c[6]['source']); print(s[2400:4000])
EOF
```

```
d_variance_fwd'] > explained_var_highpass]
        if 'explained_variance_rev' in view.columns: view = view[view['explained_variance_rev'] > explained_var_highpass]
        if verbose: print('explained_var removed {} trials'.format(num_trials - len(view)))
    if "rev_duration_highpass" in filter_type_list:
        num_trials = len(view)
        view = view[view['rev_duration_seconds'] > rev_duration_highpass]
        if verbose: print('rev_duration_highpass removed {} trials'.format(num_trials - len(view)))
    if "rev_duration_lowpass" in filter_type_list:
        num_trials = len(view)
        view = view[view['rev_duration_seconds'] < rev_duration_lowpass]
        if verbose: print('rev_duration_lowpass removed {} trials'.format(num_trials - len(view)))
    if "explained_variance_linear" in filter_type_list:
        num_trials = len(view)
        if 'explained_variance' in view.columns: view = view[view['explained_variance'] > view['explained_variance_linear']*explained_var_linear_highpass]
        # if 'explained_variance_fwd' in view.columns: view = view[view['explained_variance_fwd'] > view['explained_variance_linear_fwd']*explained_var_linear_highpass]
        if 'explained_variance_rev' in view.columns: view = view[view['explained_variance_rev'] > view['explained_variance_linear_rev']*explained_var_linear_highpass]
        if verbose: print('explained_variance_linear removed {} trials'.format(num_trials - len(view)))
    elif 'trace_variance_highpass' in filter_type_list:
        num_trials = len(view)
        view = view[view['trace_variance'] > trace_variance_highpass]
[... 137 more lines not kept]
```

**Agent calls Bash**

```bash
cat >> entries/dunn-2025/dunn.py <<'EOF'


# ---------------------------------------------------------------------------------------------
# Sine fits of Figure 4 (claims fig4bc to fig4jk). The fitting code is not published; the Methods
# (Sinusoid fitting) give the form A_i sin(w t + phi), one amplitude per trace, Nelder-Mead, initial
# w = 0.18 and phi = pi, on box-smoothed TV-regularized derivatives of SMDVL, SMDVR, SMDDL, SMDDR, RIVL,
# RIVR and proj(headswing). Here the amplitudes are solved by least squares for each (w, phi) inside a
# Nelder-Mead search over (w, phi), which reaches the same optimum as the joint search (a standard
# reformulation); each trace segment is scaled by its maximum absolute value (the Methods normalize
# curves to [-1, 1]); time is in seconds from REV onset ("continuous time coordinates"); by the
# Figure 4A convention the dorsal loadings (proj(headswing) and SMDD) are made positive by flipping all
# amplitudes and adding pi to phi.

FIT_IDS = ['SMDVL', 'SMDVR', 'SMDDL', 'SMDDR', 'RIVL', 'RIVR']
W0 = 0.18


def fit_sine(Y, t, wlo, whi):
    """Y: traces x frames. Returns dict(w, phi, A, ev (per trace R^2 of the sine), ev_lin (per trace
    R^2 of a straight line), at_bound)."""
    from scipy.optimize import minimize
    Y = np.asarray(Y, float)

    def amps(w, phi):
        s = np.sin(w * t + phi)
        den = (s * s).sum()
        return (Y @ s) / den if den > 0 else np.zeros(len(Y)), s

    def cost(p):
        A, s = amps(p[0], p[1])
        return ((Y - np.outer(A, s)) ** 2).sum()

    best = None
    for phi0 in (np.pi, np.pi / 2, 3 * np.pi / 2, 0.0):
        r = minimize(cost, x0=[W0, phi0], method='Nelder-Mead', bounds=[(wlo, whi), (-10, 20)],
                     options=dict(xatol=1e-5, fatol=1e-8, maxiter=4000))
        if best is None or r.fun < best.fun:
            best = r
    w, phi = best.x
    A, s = amps(w, phi)
    if A[0] + 0.5 * (A[3] + A[4]) < 0 if len(A) > 4 else A[0] < 0:
        A, phi = -A, phi + np.pi
        s = np.sin(w * t + phi)
    fit = np.outer(A, s)
    ss_tot = ((Y - Y.mean(1, keepdims=True)) ** 2).sum(1)
    ev = 1 - ((Y - fit) ** 2).sum(1) / ss_tot
    X = np.c_[np.ones_like(t), t]
    lin = X @ np.linalg.lstsq(X, Y.T, rcond=None)[0]
    ev_lin = 1 - ((Y - lin.T) ** 2).sum(1) / ss_tot
    at_bound = bool(np.isclose(w, wlo, rtol=1e-3) or np.isclose(w, whi, rtol=1e-3))
    return dict(w=w, phi=np.mod(phi, 2 * np.pi), A=A, ev=ev, ev_lin=ev_lin, at_bound=at_bound)


def sine_trials(d, hs, smooth_s=9.0, turn_frames=10):
    """One row per REV with a preceding FWD state in a recording: the FWD window (the low run plus the
    last 10 frames of the turn before it), the REV, its two halves, fitted as in fit_sine. Traces are
    proj(headswing) first, then the FIT_IDS present in the recording."""
    fps = round(d['fps'], 2)
    w = int(round(smooth_s * fps))
    ids = d['ids']
    cols = [hs] + [d['derivs'][:, ids.index(n)] for n in FIT_IDS if n in ids]
    names = ['proj(headswing)'] + [n for n in FIT_IDS if n in ids]
    X = np.array([box(box(c, w), w) for c in cols])
    st = d['states']
    out = []
    for a, b, prev, nxt in rev_epochs(st):
        if prev != 1 or nxt not in (4, 5):
            continue
        p0 = a - 1
        while p0 > 0 and st[p0 - 1] == 1:
            p0 -= 1
        if p0 > 0 and st[p0 - 1] in (4, 5):
            p0 = max(0, p0 - turn_frames)
        row = dict(rec=d['rec'], rev_on=a, rev_off=b, rev_dur=(b - a) / d['fps'], fwd_dur=(a - p0) / d['fps'],
                   turn={4: 'V', 5: 'D'}[nxt], names=names)
        mid = (a + b) // 2
        for seg, (f0, f1, lo, hi) in dict(fwd=(p0, a, 0.5, 2.5), rev=(a, b, 0.5, 2.5),
                                           front=(a, mid, 0.25, 3.0), back=(mid, b, 0.25, 3.0)).items():
            if f1 - f0 < 5:
                row[seg] = None
                continue
            Y = X[:, f0:f1]
            Y = Y / np.abs(Y).max(1, keepdims=True)
            row[seg] = fit_sine(Y, (np.arange(f0, f1) - a) / d['fps'], lo * W0, hi * W0)
        out.append(row)
    return out
EOF
cp entries/dunn-2025/dunn.py $TMPDIR/; cd $TMPDIR; . dv/bin/activate; cat > dev12.py <<'EOF'
import pickle,time,numpy as np,pandas as pd,scipy.stats as ss
import dunn
D=pickle.load(open('cache.pkl','rb'))
t0=time.time(); rows=[]
for r in dunn.FC134_recs_osc_fit_20241103:
    hs=dunn.headswing_projection(D[r],'methods')[0]
    rows+=dunn.sine_trials(D[r],hs)
print(len(rows),'trials',time.time()-t0)
pickle.dump(rows,open('sine.pkl','wb'))
EOF
python dev12.py
```

```
418 trials 17.570536613464355
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd entries/dunn-2025; python - <<'EOF'
s=open('dunn.py').read()
s=s.replace("    if A[0] + 0.5 * (A[3] + A[4]) < 0 if len(A) > 4 else A[0] < 0:\n","    if A[0] < 0:  # proj(headswing), dorsal-associated, first\n")
s=s.replace("""def sine_trials(d, hs, smooth_s=9.0, turn_frames=10):
    \"\"\"One row per REV with a preceding FWD state in a recording: the FWD window (the low run plus the
    last 10 frames of the turn before it), the REV, its two halves, fitted as in fit_sine. Traces are
    proj(headswing) first, then the FIT_IDS present in the recording.\"\"\"""","""def sine_trials(d, hs, smooth_s=9.0, turn_frames=10, scale='segment'):
    \"\"\"One row per REV with a preceding FWD state in a recording: the FWD window (the low run plus the
    last 10 frames of the turn before it), the REV, its two halves, fitted as in fit_sine. Traces are
    proj(headswing) first, then the FIT_IDS present in the recording. scale='segment' scales each trace
    segment to a maximum absolute value of 1 (for frequency and phase); scale='recording' scales each
    trace by its maximum over the recording, so that amplitudes compare across segments (an assumption:
    the paper's 'rescaled' fits for amplitude are not described further).\"\"\"""")
s=s.replace("""    X = np.array([box(box(c, w), w) for c in cols])
    st = d['states']""","""    X = np.array([box(box(c, w), w) for c in cols])
    if scale == 'recording':
        X = X / np.abs(X).max(1, keepdims=True)
    st = d['states']""")
s=s.replace("""            Y = X[:, f0:f1]
            Y = Y / np.abs(Y).max(1, keepdims=True)""","""            Y = X[:, f0:f1]
            if scale == 'segment':
                Y = Y / np.abs(Y).max(1, keepdims=True)""")
open('dunn.py','w').write(s)
EOF
grep -n "A\[0\] < 0\|scale ==" dunn.py; cp dunn.py $TMPDIR/; cd $TMPDIR; . dv/bin/activate; cat > dev12.py <<'EOF'
import pickle,time,numpy as np,pandas as pd,scipy.stats as ss
import dunn
D=pickle.load(open('cache.pkl','rb'))
t0=time.time(); out={}
for sc in ('segment','recording'):
    rows=[]
    for r in dunn.FC134_recs_osc_fit_20241103:
        hs=dunn.headswing_projection(D[r],'methods')[0]
        rows+=dunn.sine_trials(D[r],hs,scale=sc)
    out[sc]=rows
print(len(rows),'trials',time.time()-t0)
pickle.dump(out,open('sine.pkl','wb'))
EOF
python dev12.py
```

```
669:    if A[0] < 0:  # proj(headswing), dorsal-associated, first
695:    if scale == 'recording':
716:            if scale == 'segment':
418 trials 35.32420754432678
Shell cwd was reset to
```

**Agent**

Now the panel analyses with the code's filters.

**Agent calls Bash**

```bash
cd $TMPDIR; . dv/bin/activate; cat > dev13.py <<'EOF'
import pickle,numpy as np,pandas as pd,scipy.stats as ss
import dunn
D=pickle.load(open('cache.pkl','rb')); S=pickle.load(open('sine.pkl','rb'))
def target_idx(row,target):
    if target=='PC_DV': return 0
    side=D[row['rec']]['side']; n='SMDV'+side
    return row['names'].index(n) if n in row['names'] else None
def filt(rows,target,ev,lin,dlo,dhi,seg='rev'):
    keep=[]
    for x in rows:
        f=x[seg] if seg!='rev' else x['rev']
        fr=x['rev']
        if fr is None: continue
        i=target_idx(x,target)
        if i is None: continue
        if not (fr['ev'][i]>ev and fr['ev'][i]>fr['ev_lin'][i]*lin and dlo<x['rev_dur']<dhi): continue
        keep.append(x)
    return keep
def reg(a,b,lab):
    r=ss.linregress(a,b); print(f'  {lab}: n={len(a)}, r={r.rvalue:.3f}, p={r.pvalue:.3g}, slope={r.slope:.2f}')
    return r
seg,rec=S['segment'],S['recording']
# 4C frequency, cell 4
k=[x for x in filt(seg,'PC_DV',0.272,1.23,14.54,40) if x['fwd'] and not x['fwd']['at_bound'] and not x['rev']['at_bound']]
print('4C'); reg([x['fwd']['w'] for x in k],[x['rev']['w'] for x in k],'freq FWD vs REV'); print('  worms',len({x['rec'] for x in k}))
# 4B amplitude, cell 10 filters, recording scale
for nm,rows in (('recording',rec),('segment',seg)):
    k=[x for x in filt(rows,'PC_DV',0,0.18,35,93.3) if x['fwd']]
    print('4B',nm); reg([np.mean(np.abs(x['fwd']['A'])) for x in k],[np.mean(np.abs(x['rev']['A'])) for x in k],'amp FWD vs REV')
# 4D phase, cell 5
k=[x for x in filt(seg,'PC_DV',0.389,1.071,0,57.77) if x['fwd']]
a=np.mod(np.array([x['fwd']['phi'] for x in k])+3.427,2*np.pi); b=np.mod(np.array([x['rev']['phi'] for x in k])+3.427,2*np.pi)
print('4D'); reg(a,b,'phase FWD vs REV')
# 4F amplitude early late cell 10
for nm,rows in (('recording',rec),('segment',seg)):
    k=[x for x in filt(rows,'PC_DV',0,0.18,35,93.3) if x['front'] and x['back']]
    print('4F',nm); reg([np.mean(np.abs(x['front']['A'])) for x in k],[np.mean(np.abs(x['back']['A'])) for x in k],'amp early vs late')
# 4G frequency early late cell 8
k=[x for x in filt(seg,'SMDV',0.409,1.846,10,120) if x['front'] and x['back'] and not x['front']['at_bound']]
print('4G'); reg([x['front']['w'] for x in k],[x['back']['w'] for x in k],'freq early vs late')
# 4H phase early late cell 9 with rotation search
k=[x for x in filt(seg,'SMDV',0.142,1.714,24.285,62.857) if x['front'] and x['back']]
a0=np.array([x['front']['phi'] for x in k]); b0=np.array([x['back']['phi'] for x in k])
sh=np.linspace(0,2*np.pi+1e-5,100); best=(-2,0,0)
for s1 in sh:
    A=np.mod(a0+s1,2*np.pi)
    for s2 in sh:
        c=np.corrcoef(A,np.mod(b0+s2,2*np.pi))[0,1]
        if c>best[0]: best=(c,s1,s2)
print('4H'); reg(np.mod(a0+best[1],2*np.pi),np.mod(b0+best[2],2*np.pi),'phase early vs late (rotated)')
# 4K REV phase, cell 6 ; 4J FWD phase cell 11
def strat(k,seg,seed):
    ph=np.array([x[seg]['phi'] for x in k]); y=np.array([x['turn']=='D' for x in k])
    sh=np.linspace(0,2*np.pi+1e-5,100)
    md=[abs(np.mod(ph+s,2*np.pi)[~y].mean()-np.mod(ph+s,2*np.pi)[y].mean()) for s in sh]
    s=sh[int(np.argmax(md))]; x=np.mod(ph+s,2*np.pi); obs=max(md)
    rng=np.random.default_rng(seed); nv=(~y).sum()
    perm=np.array([abs((p:=rng.permutation(x))[:nv].mean()-p[nv:].mean()) for _ in range(100000)])
    return len(k),len({q['rec'] for q in k}),obs,(perm>obs).mean()+1e-5,s
k=filt(seg,'PC_DV',0.5,1.428,10,51.428); print('4K',strat(k,'rev',dunn.seed('dunn-2025/fig4jk-phase-stratifies-turn')))
k=[x for x in filt(seg,'SMDV',0,2,10,120) if x['fwd']]; print('4J',strat(k,'fwd',dunn.seed('dunn-2025/fig4jk-phase-stratifies-turn')+1))
# rev-headswing
allr=[x for x in seg if x['rev']]
print('persist: share REV fits ev>ev_lin (proj)',np.mean([x['rev']['ev'][0]>x['rev']['ev_lin'][0] for x in allr]),len(allr))
k=[x for x in filt(rec,'PC_DV',0,0.18,35,93.3) if x['fwd']]
af=np.array([np.mean(np.abs(x['fwd']['A'])) for x in k]); ar=np.array([np.mean(np.abs(x['rev']['A'])) for x in k])
print('attenuated',len(k),ss.wilcoxon(ar,af).pvalue,np.mean(ar<af),np.median(ar/af))
k=[x for x in filt(rec,'PC_DV',0,0.18,35,93.3) if x['front'] and x['back']]
a1=np.array([np.mean(np.abs(x['front']['A'])) for x in k]); a2=np.array([np.mean(np.abs(x['back']['A'])) for x in k])
print('late increase',len(k),ss.wilcoxon(a2,a1).pvalue,np.mean(a2>a1))
EOF
python dev13.py
```

```
4C
  freq FWD vs REV: n=48, r=-0.050, p=0.738, slope=-0.06
  worms 19
4B recording
  amp FWD vs REV: n=95, r=0.244, p=0.0171, slope=0.16
4B segment
  amp FWD vs REV: n=94, r=0.213, p=0.0392, slope=0.12
4D
  phase FWD vs REV: n=108, r=0.472, p=2.56e-07, slope=0.49
4F recording
  amp early vs late: n=96, r=0.161, p=0.116, slope=0.24
4F segment
  amp early vs late: n=95, r=0.124, p=0.232, slope=0.13
4G
  freq early vs late: n=45, r=0.337, p=0.0236, slope=0.46
4H
  phase early vs late (rotated): n=69, r=0.319, p=0.00746, slope=0.42
4K (65, 19, np.float64(1.546293852401376), np.float64(0.00204), np.float64(3.2367975824864534))
4J (85, 24, np.float64(1.0661367468867402), np.float64(0.0044599999999999996), np.float64(1.713598720139887))
persist: share REV fits ev>ev_lin (proj) 0.41866028708133973 418
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cat > /tmp/claude/nb_src_part4b.py <<'EOF'
# %% [markdown]
# ## Figure 4: sine fits
#
# The fitting code is not published. Fits as the helper's `sine_trials` and `fit_sine` describe (Methods,
# Sinusoid fitting): A_i sin(w t + phi) over proj(headswing), SMDVL/R, SMDDL/R and RIVL/R, on derivatives
# smoothed with a 9 s triangular filter (two passes of a 9 s box, the code's diagram: fastsmooth type 2),
# time in seconds from REV onset, w bounded to 0.5 to 2.5 times 0.18 (0.25 to 3 for half-REV fits) and fits
# at a bound dropped, as figure_4.ipynb does. The FWD window is the low run plus the last 10 frames of the
# turn before it (the diagram). Trial filters are the code's per panel (figure_4.ipynb cells 4 to 11): the
# REV fit's variance explained for the target trace (proj(headswing), or SMDV on the side near the objective)
# above a threshold and above the linear fit's times a factor, and REV duration bounds. The "bad activity"
# recordings the code removes come from 20240917_rev_code_labeling.csv, which is not deposited; none is
# removed here. Frequency and phase use fits of traces scaled per segment; amplitude uses traces scaled over
# the recording (an assumption, so that amplitudes compare across segments); the per-segment amplitude is a
# variant.

# %%
SINE = {}
for sc in ('segment', 'recording'):
    rows = []
    for r in dunn.FC134_recs_osc_fit_20241103:
        rows += dunn.sine_trials(D[r], HS['methods'][r][0], scale=sc)
    SINE[sc] = rows
print('REVs with a preceding FWD state and a turn:', len(SINE['segment']), 'in', len({x['rec'] for x in SINE['segment']}), 'worms')
print('w at a bound (FWD, REV, early, late):', [sum(1 for x in SINE['segment'] if x[s] and x[s]['at_bound']) for s in ('fwd', 'rev', 'front', 'back')])
def target_idx(row, target):
    if target == 'PC_DV':
        return 0
    n = 'SMDV' + D[row['rec']]['side']
    return row['names'].index(n) if n in row['names'] else None
def fig4_filter(rows, target, ev, lin, dlo, dhi):
    keep = []
    for x in rows:
        fr = x['rev']; i = target_idx(x, target)
        if fr is None or i is None:
            continue
        if fr['ev'][i] > ev and fr['ev'][i] > fr['ev_lin'][i] * lin and dlo < x['rev_dur'] < dhi:
            keep.append(x)
    return keep
def reg(a, b, label):
    r = ss.linregress(a, b)
    print(f'{label}: n = {len(a)}, r = {r.rvalue:.3f}, p = {r.pvalue:.3g}, slope {r.slope:.2f}, x range {np.min(a):.3f}-{np.max(a):.3f}, y range {np.min(b):.3f}-{np.max(b):.3f}')
    return r
mean_abs = lambda f: np.mean(np.abs(f['A']))

# %% [markdown]
# ### fig4bc-fwd-rev-amplitude-frequency
#
# > The amplitude and frequency of sinusoids fit to headswing activity during forward crawling correlate with
# > those fit during the following reversal (amplitude r = 0.47, n = 78, p < 0.0001; frequency r = 0.26, n = 70,
# > p = 0.029).

# %% tags=["claim:fig4bc-fwd-rev-amplitude-frequency"]
for sc in ('recording', 'segment (variant)'):
    k = [x for x in fig4_filter(SINE[sc.split()[0]], 'PC_DV', 0, 0.18, 35, 93.3) if x['fwd']]
    reg([mean_abs(x['fwd']) for x in k], [mean_abs(x['rev']) for x in k], f'amplitude, cell 10 filters, scale {sc}')
k = [x for x in fig4_filter(SINE['segment'], 'PC_DV', 0.272, 1.23, 14.54, 40) if x['fwd'] and not x['fwd']['at_bound'] and not x['rev']['at_bound']]
reg([x['fwd']['w'] for x in k], [x['rev']['w'] for x in k], 'frequency (rad/s), cell 4 filters')
print('worms in the frequency set:', len({x['rec'] for x in k}))
k = [x for x in SINE['segment'] if x['fwd'] and not x['fwd']['at_bound'] and not x['rev']['at_bound']]
reg([x['fwd']['w'] for x in k], [x['rev']['w'] for x in k], 'frequency, no filters (variant)')

# %% [markdown]
# **Result: not reproduced.** Amplitude r = 0.244 (p = 0.017, 95 pairs) and frequency r = -0.050 (p = 0.74,
# 48 pairs), neither within tolerance of 0.47 and 0.26.

# %% [markdown]
# ### rev-headswing-internalized
#
# > In paralyzed worms the headswing projection keeps oscillating during fictive reversals, with a magnitude
# > typically attenuated relative to forward crawling, and toward the end of a reversal its magnitude typically
# > increases over 1-2 oscillations.

# %% tags=["claim:rev-headswing-internalized"]
allr = [x for x in SINE['segment'] if x['rev']]
share = np.mean([x['rev']['ev'][0] > x['rev']['ev_lin'][0] for x in allr])
print(f'(1) REV fits whose sine explains more variance of proj(headswing) than a line: {share:.3f} of {len(allr)}; '
      f'median variance explained, sine {np.median([x["rev"]["ev"][0] for x in allr]):.3f}, line {np.median([x["rev"]["ev_lin"][0] for x in allr]):.3f}')
k = [x for x in fig4_filter(SINE['recording'], 'PC_DV', 0, 0.18, 35, 93.3) if x['fwd']]
af = np.array([mean_abs(x['fwd']) for x in k]); ar = np.array([mean_abs(x['rev']) for x in k])
print(f'(2) {len(k)} FWD-REV pairs: REV below FWD in {np.mean(ar < af):.2f}, median ratio {np.median(ar / af):.2f}, Wilcoxon p = {ss.wilcoxon(ar, af).pvalue:.3g}')
k = [x for x in fig4_filter(SINE['recording'], 'PC_DV', 0, 0.18, 35, 93.3) if x['front'] and x['back']]
a1 = np.array([mean_abs(x['front']) for x in k]); a2 = np.array([mean_abs(x['back']) for x in k])
print(f'(3) {len(k)} REVs: late half above early half in {np.mean(a2 > a1):.2f}, median ratio {np.median(a2 / a1):.2f}, Wilcoxon p = {ss.wilcoxon(a2, a1).pvalue:.3g}')

# %% [markdown]
# **Result: partially reproduced.** The REV amplitude is below the FWD amplitude (79% of 95 pairs, Wilcoxon
# p = 7e-11) and the late half exceeds the early half (64% of 96 REVs, p = 1.8e-04), but the sine explains
# more variance than a line in only 42% of 418 REVs, below the half the criterion asks for.

# %% [markdown]
# ### fig4d-fwd-rev-phase-uncorrelated
#
# > The phase of the headswing sine fit during forward crawling does not correlate with its phase in the
# > following reversal (r = -0.18, n = 86, p = 0.103), suggesting the phase is reset.

# %% tags=["claim:fig4d-fwd-rev-phase-uncorrelated"]
k = [x for x in fig4_filter(SINE['segment'], 'PC_DV', 0.389, 1.071, 0, 57.77) if x['fwd']]
a = np.mod(np.array([x['fwd']['phi'] for x in k]) + 3.427, 2 * np.pi); b = np.mod(np.array([x['rev']['phi'] for x in k]) + 3.427, 2 * np.pi)
reg(a, b, 'phase FWD vs REV, rotated by 3.427 (cell 5)')
ca, cb = np.array([x['fwd']['phi'] for x in k]), np.array([x['rev']['phi'] for x in k])
circ = np.sum(np.sin(ca - ss.circmean(ca)) * np.sin(cb - ss.circmean(cb))) / np.sqrt(np.sum(np.sin(ca - ss.circmean(ca)) ** 2) * np.sum(np.sin(cb - ss.circmean(cb)) ** 2))
print(f'circular correlation (variant): {circ:.3f}; FWD window duration median {np.median([x["fwd_dur"] for x in k]):.1f} s')

# %% [markdown]
# **Result: not reproduced.** The paper's test finds a correlation: r = 0.472, p = 2.6e-07 over 108 pairs
# (circular correlation printed above).

# %% [markdown]
# ### fig4fgh-early-late-rev
#
# > Within a reversal, the amplitude, frequency and phase of sine fits to the first and second halves
# > correlate (amplitude r = 0.43, frequency r = 0.45, phase r = 0.52, all p < 0.001).

# %% tags=["claim:fig4fgh-early-late-rev"]
for sc in ('recording', 'segment (variant)'):
    k = [x for x in fig4_filter(SINE[sc.split()[0]], 'PC_DV', 0, 0.18, 35, 93.3) if x['front'] and x['back']]
    reg([mean_abs(x['front']) for x in k], [mean_abs(x['back']) for x in k], f'amplitude early vs late, cell 10 filters, scale {sc}')
k = [x for x in fig4_filter(SINE['segment'], 'SMDV', 0.409, 1.846, 10, 120) if x['front'] and x['back'] and not x['front']['at_bound']]
reg([x['front']['w'] for x in k], [x['back']['w'] for x in k], 'frequency early vs late, cell 8 filters')
k = [x for x in fig4_filter(SINE['segment'], 'SMDV', 0.142, 1.714, 24.285, 62.857) if x['front'] and x['back']]
a0 = np.array([x['front']['phi'] for x in k]); b0 = np.array([x['back']['phi'] for x in k])
grid = np.linspace(0, 2 * np.pi + 1e-5, 100); best = (-2, 0, 0)
for s1 in grid:
    A_ = np.mod(a0 + s1, 2 * np.pi)
    for s2 in grid:
        c = np.corrcoef(A_, np.mod(b0 + s2, 2 * np.pi))[0, 1]
        if c > best[0]:
            best = (c, s1, s2)
reg(np.mod(a0 + best[1], 2 * np.pi), np.mod(b0 + best[2], 2 * np.pi), f'phase early vs late, cell 9 filters, rotations {best[1]:.2f} and {best[2]:.2f}')
reg(a0, b0, 'phase early vs late without rotation (variant)')

# %% [markdown]
# **Result: not reproduced.** Amplitude r = 0.161 (p = 0.12), frequency r = 0.337 (p = 0.024) and phase
# r = 0.319 after the rotation search (p = 0.0075); none is within tolerance of 0.43, 0.45 and 0.52.

# %% [markdown]
# ### fig4jk-phase-stratifies-turn
#
# > The phase of the headswing sine fit stratifies the direction of the next turn, more strongly in the reversal
# > (shuffle statistic 2.11, p < 0.0001) than in the preceding forward state (1.77, p = 0.00323), with phases
# > clustered into [0, pi] or [pi, 2pi] by turn direction.

# %% tags=["claim:fig4jk-phase-stratifies-turn"]
def stratify(k, seg, seed, n_perm=100000):
    ph = np.array([x[seg]['phi'] for x in k]); y = np.array([x['turn'] == 'D' for x in k])
    grid = np.linspace(0, 2 * np.pi + 1e-5, 100)
    md = [abs(np.mod(ph + s, 2 * np.pi)[~y].mean() - np.mod(ph + s, 2 * np.pi)[y].mean()) for s in grid]
    s = grid[int(np.argmax(md))]; x = np.mod(ph + s, 2 * np.pi); obs = max(md)
    rng = np.random.default_rng(seed); nv = int((~y).sum())
    P = np.array([rng.permutation(x) for _ in range(n_perm)])
    perm = np.abs(P[:, :nv].mean(1) - P[:, nv:].mean(1))
    return dict(n=len(k), worms=len({q['rec'] for q in k}), ventral=nv, dorsal=int(y.sum()), stat=round(obs, 3),
                p=(perm > obs).mean() + 1 / n_perm, rotation=round(s, 3),
                share_split=round(np.mean((x[~y] < np.pi) == (np.median(x[~y]) < np.pi)), 2))
kK = fig4_filter(SINE['segment'], 'PC_DV', 0.5, 1.428, 10, 51.428)
kJ = [x for x in fig4_filter(SINE['segment'], 'SMDV', 0, 2, 10, 120) if x['fwd']]
for k_ in (0, 1000, 2000, 3000, 4000):
    sd = dunn.seed('dunn-2025/fig4jk-phase-stratifies-turn') + k_
    print(f'seed +{k_}: REV (K, cell 6 filters)', stratify(kK, 'rev', sd), '| FWD (J, cell 11 filters)', stratify(kJ, 'fwd', sd + 1))

# %% [markdown]
# **Result: partially reproduced.** Phase stratifies the turn in the REV fits (statistic 1.546, p = 0.002, 65
# REVs) more than in the FWD fits (1.066, p = 0.0045, 85), as the paper reports, but both statistics are below
# the tolerance of 2.11 and 1.77.
EOF
cd /tmp/claude; python - <<'EOF'
# insert part4b after part4 by renaming: build reads parts 1..5 in order; place 4b content at start of part5
p5=open('nb_src_part5.py').read(); p4b=open('nb_src_part4b.py').read()
open('nb_src_part5.py','w').write(p4b+'\n'+p5)
EOF
rm /tmp/claude/nb_src_part4b.py; grep -c "fig4jk" /tmp/claude/nb_src_part5.py
```

```
Wed Dec  9 23:06:47 UTC 2026
5
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd /tmp/claude; python - <<'EOF'
s=open('nb_src_part5.py').read()
s=s.replace(""",
                share_split=round(np.mean((x[~y] < np.pi) == (np.median(x[~y]) < np.pi)), 2))""",""")
                + (dict(D_mean=round(float(x[y].mean()), 2), V_mean=round(float(x[~y].mean()), 2)),)[0] if False else dict(n=len(k), worms=len({q['rec'] for q in k}), ventral=nv, dorsal=int(y.sum()), stat=round(obs, 3), p=(perm > obs).mean() + 1 / n_perm, rotation=round(s, 3), V_mean=round(float(x[~y].mean()), 2), D_mean=round(float(x[y].mean()), 2))""")
s=s.replace("""# - fig4bc-fwd-rev-amplitude-frequency, rev-headswing-internalized, fig4d-fwd-rev-phase-uncorrelated,
#   fig4fgh-early-late-rev and fig4jk-phase-stratifies-turn: not tested within the run's five hours. They rest on
#   joint sine fits whose code is not published, run in three configurations (the three fit tables of the
#   Zenodo zip), with trial filters tuned per panel in figure_4.ipynb and an earlier curation table
#   (20240917_rev_code_labeling.csv) that is not deposited.
""","")
s=s.replace("| fig4bc, rev-headswing-internalized, fig4d, fig4fgh, fig4jk | blocked: not tested in time |",
"| fig4bc-fwd-rev-amplitude-frequency | not reproduced (rests on assumptions) |\n# | rev-headswing-internalized | partially reproduced (rests on assumptions) |\n# | fig4d-fwd-rev-phase-uncorrelated | not reproduced (rests on assumptions) |\n# | fig4fgh-early-late-rev | not reproduced (rests on assumptions) |\n# | fig4jk-phase-stratifies-turn | partially reproduced (rests on assumptions) |")
s=s.replace("fitting code the paper used are not deposited.","fitting code the paper used are not deposited; the Figure 4 sine fits are rebuilt from the Methods.")
open('nb_src_part5.py','w').write(s)
EOF
grep -n "return dict\|V_mean\|fig4" /tmp/claude/nb_src_part5.py | head -20
```

```
31:def fig4_filter(rows, target, ev, lin, dlo, dhi):
47:# ### fig4bc-fwd-rev-amplitude-frequency
53:# %% tags=["claim:fig4bc-fwd-rev-amplitude-frequency"]
55:    k = [x for x in fig4_filter(SINE[sc.split()[0]], 'PC_DV', 0, 0.18, 35, 93.3) if x['fwd']]
57:k = [x for x in fig4_filter(SINE['segment'], 'PC_DV', 0.272, 1.23, 14.54, 40) if x['fwd'] and not x['fwd']['at_bound'] and not x['rev']['at_bound']]
79:k = [x for x in fig4_filter(SINE['recording'], 'PC_DV', 0, 0.18, 35, 93.3) if x['fwd']]
82:k = [x for x in fig4_filter(SINE['recording'], 'PC_DV', 0, 0.18, 35, 93.3) if x['front'] and x['back']]
92:# ### fig4d-fwd-rev-phase-uncorrelated
97:# %% tags=["claim:fig4d-fwd-rev-phase-uncorrelated"]
98:k = [x for x in fig4_filter(SINE['segment'], 'PC_DV', 0.389, 1.071, 0, 57.77) if x['fwd']]
110:# ### fig4fgh-early-late-rev
115:# %% tags=["claim:fig4fgh-early-late-rev"]
117:    k = [x for x in fig4_filter(SINE[sc.split()[0]], 'PC_DV', 0, 0.18, 35, 93.3) if x['front'] and x['back']]
119:k = [x for x in fig4_filter(SINE['segment'], 'SMDV', 0.409, 1.846, 10, 120) if x['front'] and x['back'] and not x['front']['at_bound']]
121:k = [x for x in fig4_filter(SINE['segment'], 'SMDV', 0.142, 1.714, 24.285, 62.857) if x['front'] and x['back']]
138:# ### fig4jk-phase-stratifies-turn
144:# %% tags=["claim:fig4jk-phase-stratifies-turn"]
153:    return dict(n=len(k), worms=len({q['rec'] for q in k}), ventral=nv, dorsal=int(y.sum()), stat=round(obs, 3),
155:                + (dict(D_mean=round(float(x[y].mean()), 2), V_mean=round(float(x[~y].mean()), 2)),)[0] if False else dict(n=len(k), worms=len({q['rec'] for q in k}), ventral=nv, dorsal=int(y.sum()), stat=round(obs, 3), p=(perm > obs).mean() + 1 / n_perm, rotation=round(s, 3), V_mean=round(float(x[~y].mean()), 2), D_mean=round(float(x[y].mean()), 2))
156:kK = fig4_filter(SINE['segment'], 'PC_DV', 0.5, 1.428, 10, 51.428)
[... 1 more lines not kept]
```

**Agent**

That replacement left a garbled return line; fixing it directly.

**Agent calls Bash**

```bash
cd /tmp/claude; python - <<'EOF'
lines=open('nb_src_part5.py').read().split('\n')
i=[k for k,l in enumerate(lines) if l.strip().startswith('return dict(n=len(k)')][0]
j=i
while not lines[j].rstrip().endswith("D_mean=round(float(x[y].mean()), 2))"): j+=1
lines[i:j+1]=["    return dict(n=len(k), worms=len({q['rec'] for q in k}), ventral=nv, dorsal=int(y.sum()), stat=round(obs, 3),",
              "                p=(perm > obs).mean() + 1 / n_perm, rotation=round(s, 3), V_mean=round(float(x[~y].mean()), 2), D_mean=round(float(x[y].mean()), 2))"]
open('nb_src_part5.py','w').write('\n'.join(lines))
EOF
sed -n 145,160p /tmp/claude/nb_src_part5.py
# quick test of the Figure 4 cells on the cache
cd $TMPDIR; . dv/bin/activate; python - <<'EOF'
import re
src=open('/tmp/claude/nb_src_part5.py').read()
code=[c.split('\n',1)[1] for c in re.split(r'^# %%',src,flags=re.M)[1:] if not c.startswith(' [markdown]')]
pre='''
import pickle,numpy as np,pandas as pd,scipy.stats as ss,time,resource
import dunn
D=pickle.load(open('/tmp/claude-1001/cache.pkl','rb'))
HS={'methods':{r:dunn.headswing_projection(D[r],'methods') for r in dunn.FC134_recs_osc_fit_20241103}}
T0=time.time()
'''
t=__import__('time').time()
exec(pre+'\n'.join(code))
print('elapsed',__import__('time').time()-t)
EOF
```

```
def stratify(k, seg, seed, n_perm=100000):
    ph = np.array([x[seg]['phi'] for x in k]); y = np.array([x['turn'] == 'D' for x in k])
    grid = np.linspace(0, 2 * np.pi + 1e-5, 100)
    md = [abs(np.mod(ph + s, 2 * np.pi)[~y].mean() - np.mod(ph + s, 2 * np.pi)[y].mean()) for s in grid]
    s = grid[int(np.argmax(md))]; x = np.mod(ph + s, 2 * np.pi); obs = max(md)
    rng = np.random.default_rng(seed); nv = int((~y).sum())
    P = np.array([rng.permutation(x) for _ in range(n_perm)])
    perm = np.abs(P[:, :nv].mean(1) - P[:, nv:].mean(1))
    return dict(n=len(k), worms=len({q['rec'] for q in k}), ventral=nv, dorsal=int(y.sum()), stat=round(obs, 3),
                p=(perm > obs).mean() + 1 / n_perm, rotation=round(s, 3), V_mean=round(float(x[~y].mean()), 2), D_mean=round(float(x[y].mean()), 2))
kK = fig4_filter(SINE['segment'], 'PC_DV', 0.5, 1.428, 10, 51.428)
kJ = [x for x in fig4_filter(SINE['segment'], 'SMDV', 0, 2, 10, 120) if x['fwd']]
for k_ in (0, 1000, 2000, 3000, 4000):
    sd = dunn.seed('dunn-2025/fig4jk-phase-stratifies-turn') + k_
    print(f'seed +{k_}: REV (K, cell 6 filters)', stratify(kK, 'rev', sd), '| FWD (J, cell 11 filters)', stratify(kJ, 'fwd', sd + 1))

REVs with a preceding FWD state and a turn: 418 in 25 worms
w at a bound (FWD, REV, early, late): [33, 134, 102, 98]
amplitude, cell 10 filters, scale recording: n = 95, r = 0.244, p = 0.0171, slope 0.16, x range 0.042-0.738, y range 0.060-0.506
amplitude, cell 10 filters, scale segment (variant): n = 94, r = 0.213, p = 0.0392, slope 0.12, x range 0.170-1.548, y range 0.113-0.740
[... 21 more lines not kept]
```

**Agent**

The Figure 4 cells run in 37 seconds and match the dev numbers. Rebuilding and starting the final clean run.

**Agent calls Bash**

```bash
cd  date -u; . $TMPDIR/dv/bin/activate; python $TMPDIR/build.py entries/dunn-2025/reproduce_dunn_2025.ipynb; deactivate; python tools/entry.py check entries/dunn-2025 2>&1 | tail -3; time python tools/entry.py all entries/dunn-2025 2>&1 | tail -4; date -u
```

```
Wed Dec  9 23:07:51 UTC 2026
91 cells
0 error(s)
Installed kernelspec registry-dunn-2025 in executed/dunn-2025/.venv/share/jupyter/kernels/registry-dunn-2025
0 error(s)
pass  reproduce_dunn_2025.ipynb  (1687 s)

real	28m20.367s
user	36m54.812s
sys	0m39.243s
Wed Dec  9 23:36:18 UTC 2026
```

**Agent**

The rerun passed (28 minutes). Checking the Figure 4 outputs in the executed copy.

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import nbformat
nb=nbformat.read('executed/dunn-2025/reproduce_dunn_2025.ipynb',4)
for c in nb.cells:
    if c.cell_type!='code': continue
    tags=c.metadata.get('tags',[])
    if any('fig4' in t or 'rev-headswing' in t for t in tags) or 'run time' in c.source:
        out=''.join(o.get('text','') for o in c.outputs if o.output_type=='stream')
        print(tags); print(out[:1500])
EOF
```

```
['claim:fig4bc-fwd-rev-amplitude-frequency']
amplitude, cell 10 filters, scale recording: n = 95, r = 0.244, p = 0.0171, slope 0.16, x range 0.042-0.738, y range 0.060-0.506
amplitude, cell 10 filters, scale segment (variant): n = 94, r = 0.213, p = 0.0392, slope 0.12, x range 0.170-1.548, y range 0.113-0.740
frequency (rad/s), cell 4 filters: n = 48, r = -0.050, p = 0.738, slope -0.06, x range 0.136-0.324, y range 0.094-0.329
worms in the frequency set: 19
frequency, no filters (variant): n = 254, r = 0.057, p = 0.365, slope 0.05, x range 0.091-0.419, y range 0.090-0.392

['claim:rev-headswing-internalized']
(1) REV fits whose sine explains more variance of proj(headswing) than a line: 0.419 of 418; median variance explained, sine 0.524, line 0.485
(2) 95 FWD-REV pairs: REV below FWD in 0.79, median ratio 0.63, Wilcoxon p = 6.78e-11
(3) 96 REVs: late half above early half in 0.64, median ratio 1.32, Wilcoxon p = 0.000183

['claim:fig4d-fwd-rev-phase-uncorrelated']
phase FWD vs REV, rotated by 3.427 (cell 5): n = 108, r = 0.472, p = 2.56e-07, slope 0.49, x range 0.037-6.279, y range 0.014-6.278
circular correlation (variant): 0.629; FWD window duration median 12.5 s

['claim:fig4fgh-early-late-rev']
amplitude early vs late, cell 10 filters, scale recording: n = 96, r = 0.161, p = 0.116, slope 0.24, x range 0.082-1.012, y range 0.091-1.478
amplitude early vs late, cell 10 filters, scale segment (variant): n = 95, r = 0.124, p = 0.232, slope 0.13, x range 0.346-1.651, y range 0.269-1.915
frequency early vs late, cell 8 filters: n = 45, r = 0.337, p = 0.0236, slope 0.46, x range 0.048-0.345, y range 0.045-0.384
[... 10 more lines not kept]
```

**Agent**

Outputs match. Updating the attempt record and README with the Figure 4 outcomes.

**Agent calls Bash**

```bash
cd  python - <<'EOF'
p='/tmp/claude-1001/rec/make.py'
s=open(p).read()
start=s.index(" o('fig4bc-fwd-rev-amplitude-frequency', 'blocked'")
end=s.index(" o('fig5cg-stimulation-terminates-rev'")
FIT = ("The sine-fitting code is not published; fits are rebuilt from the Methods (helper fit_sine and sine_trials): amplitudes solved by least squares inside a Nelder-Mead search over frequency and phase, traces scaled to a maximum absolute value of 1 per segment (per recording for amplitudes, an assumption), the 9 s triangular smoothing and FWD window of the code's diagram, and the dorsal-positive sign convention of Figure 4A.")
FILT = "Trial filters are the code's per panel (figure_4.ipynb cells 4 to 11) applied to the rebuilt fits; the variance-explained measures are read as the R squared of the sine and of a straight line for the target trace, an assumption. The 'bad activity' recordings the code removes come from 20240917_rev_code_labeling.csv, which is not deposited; none is removed."
new = f''' o('fig4bc-fwd-rev-amplitude-frequency', 'not_reproduced',
   "418 REVs with a preceding FWD state in 25 worms. Amplitude (cell 10 filters, traces scaled per recording) r = 0.244, p = 0.017, 95 pairs (0.213 with per-segment scaling); frequency (cell 4 filters, fits at a bound dropped) r = -0.050, p = 0.74, 48 pairs in 19 worms (0.057 with no filters, 254 pairs). Neither is within tolerance of 0.47 and 0.26.",
   measured=[0.244, -0.050], assumed=True, deviations=[{FIT!r}, {FILT!r}]),
 o('rev-headswing-internalized', 'partially_reproduced',
   "(1) The REV sine fit explains more variance of proj(headswing) than a line in 41.9% of 418 REVs (median 0.524 against 0.485), below the half the criterion asks for. (2) REV amplitude is below FWD amplitude in 79% of 95 pairs, median ratio 0.63, Wilcoxon p = 6.8e-11. (3) The late half exceeds the early half in 64% of 96 REVs, median ratio 1.32, p = 1.8e-04. Two of the three parts hold.",
   assumed=True, deviations=[{FIT!r}, {FILT!r}]),
 o('fig4d-fwd-rev-phase-uncorrelated', 'not_reproduced',
   "A claim of absence. With the cell 5 filters and the 3.427 rad rotation, the linear regression of REV phase on FWD phase gives r = 0.472, p = 2.6e-07 over 108 pairs, so the paper's test finds a correlation; the circular correlation is 0.629.",
   assumed=True, deviations=[{FIT!r}, {FILT!r}]),
 o('fig4fgh-early-late-rev', 'not_reproduced',
   "Amplitude early against late r = 0.161, p = 0.12 (96 REVs; 0.124 per-segment scaling); frequency r = 0.337, p = 0.024 (45 REVs, cell 8 filters); phase r = 0.319, p = 0.0075 after the 100 by 100 rotation search (69 REVs, cell 9 filters; -0.089 without it). None is within tolerance of 0.43, 0.45 and 0.52.",
   measured=[0.161, 0.337, 0.319], assumed=True, deviations=[{FIT!r}, {FILT!r}]),
 o('fig4jk-phase-stratifies-turn', 'partially_reproduced',
   "REV phase (cell 6 filters, 65 REVs in 19 worms, 40 ventral, 25 dorsal): statistic 1.546 after the rotation search, permutation p = 0.0017 to 0.0021 over five seeds; ventral phases centre near 2.98 rad and dorsal near 4.53. FWD phase (cell 11 filters, 85 trials in 24 worms): 1.066, p = 0.0044 to 0.0048. Both tests are significant and REV exceeds FWD as reported, but both statistics fall below the tolerance of 2.11 and 1.77. The criterion's partial clause (the REV test alone holds) is read as the REV test being significant.",
   measured=[1.546, 1.066], assumed=True, deviations=[{FIT!r}, {FILT!r}]),
'''
s=s[:start]+new+s[end:]
open(p,'w').write(s)
EOF
python $TMPDIR/rec/make.py && python - <<'EOF'
import yaml
a=yaml.safe_load(open('attempts/dunn-2025-01.yaml'))
from collections import Counter
print(Counter(o['outcome'] for o in a['outcomes']))
print([o['claim'] for o in a['outcomes'] if o['outcome']=='blocked'])
EOF
```

```
29
Counter({'reproduced': 10, 'not_reproduced': 8, 'partially_reproduced': 6, 'blocked': 5})
['fig1b-directed-turns', 'figs1d-nesting-correct-trials', 'fig3i-decode-at-stim', 'fig3j-decode-with-rev-onset', 'figs4a-reversal-delay']
```

**Agent calls Bash**

```bash
cd $TMPDIR/repo/20250915_paper_submission; python - <<'EOF'
import json
c=[x for x in json.load(open('figure_3.ipynb'))['cells'] if x['cell_type']=='code']
s=''.join(c[13]['source']); i=s.find('cols_to_include_combinations = ['); print(s[i:i+5000])
EOF
```

```
cols_to_include_combinations = [
    ['AWA_zscore_at_stim_onset'],
    ['AWA_min_deriv_during_stim', 'AWA_deriv_2s_pre_stim_onset'],
    ['AWA_min_deriv_during_stim', 'AWA_deriv_2s_pre_stim_onset', 'PC_DV_deriv_7s_post_stim_onset', 'PC_DV_phase_deriv_2s_pre_stim_onset'],
    ['PC_DV_deriv_1s_pre_rev_onset', 'PC_DV_phase_deriv_3s_pre_rev_onset', 'PC_DV_zscore_1s_pre_rev_onset', 'PC_DV_phase_zscore_3s_pre_rev_onset'],
    ['PC_DV_phase_deriv_5s_pre_stim_onset', 'PC_DV_phase_deriv_6s_pre_stim_onset', 'PC_DV_zscore_1s_pre_stim_onset', 'PC_DV_zscore_7s_pre_stim_onset'],
    ['PC_DV_max_deriv_during_stim', 'PC_DV_deriv_at_stim_onset', 'PC_DV_deriv_1s_pre_stim_onset', 'PC_DV_deriv_5s_pre_rev_onset'],
    ['PC_DV_max_deriv_during_stim', 'PC_DV_deriv_at_stim_onset', 'PC_DV_deriv_1s_pre_stim_onset', 'PC_DV_deriv_5s_pre_rev_onset', 'PC1_deriv_3s_pre_rev_onset', 'PC1_deriv_5s_post_stim_onset'],
    ['PC_DV_max_deriv_during_stim', 'PC1_deriv_at_stim_offset', 'SMDD_zscore_at_stim_offset', 'RIA_zscore_5s_pre_stim_onset', 'RIA_deriv_7s_post_stim_onset'],
    ['AVA_zscore_at_stim_onset'], # todo include these? not particularly informative...
    ['AVA_zscore_at_stim_onset', 'AVA_deriv_at_rev_onset'], # todo include these? not particularly informative... 
]
cols_to_include_combinations_names = [
    'AWA(1) at stim',
    'AWA(2) at stim',
    'AWA + PC_DV at stim',
    'PC_DV at stim',
    'PC_DV at REV onset',
    'PC_DV at stim \n+ REV onset',
    'PC_DV + PC1 \nat stim',
[... 82 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . dv/bin/activate; python - <<'EOF'
import fsspec,zipfile,pandas as pd
f=fsspec.open('https://zenodo.org/api/records/17353307/files/intermediate_datafiles.zip/content',block_size=2**20).open()
z=zipfile.ZipFile(f)
df=pd.read_csv(z.open('20241129_rev_df_fastsmooth.csv')); df.to_pickle('revdf.pkl')
print(df.shape); print([c for c in df.columns][:60]); print(df[['rev_code','rec','rev_onset','rev_offset','turn','preceding_state','state_onset_preceding_rev','seconds_since_stim_onset_in_prev_state','rev_duration_seconds','AWA_zscore_at_stim_onset']].head())
EOF
```

```
(887, 1081)
['rev_code', 'rec', 'rev_ndx', 'rev_onset', 'rev_onset_seconds', 'rev_offset', 'rev_duration_frames', 'rev_duration_seconds', 'turn', 'stim_onset_during_rev', 'stim_offset_during_rev', 'preceding_state', 'state_onset_preceding_rev', 'stim_onset_during_prev_state', 'stim_offset_during_prev_state', 'preceding_state_duration_frames', 'preceding_state_duration_seconds', 'frames_since_stim_onset_in_prev_state', 'seconds_since_stim_onset_in_prev_state', 'has_fall_preceding_low', 'most_recent_stim_was_during_fall', 'most_recent_stim_onset', 'most_recent_stim_offset', 'AVA_max_zscore_during_stim', 'AVA_max_deriv_during_stim', 'AVA_min_zscore_during_stim', 'AVA_min_deriv_during_stim', 'AVA_max_zscore_during_prev_state', 'AVA_avg_zscore_stim_to_turn', 'AVA_zscore_at_rev_onset', 'AVA_deriv_at_rev_onset', 'AVA_zscore_at_stim_offset', 'AVA_deriv_at_stim_offset', 'AVA_zscore_at_stim_onset', 'AVA_deriv_at_stim_onset', 'AVA_avg_zscore_during_rev', 'AVA_avg_deriv_during_rev', 'AVA_avg_zscore_during_stim', 'AVA_avg_deriv_during_stim', 'AVA_zscore_1s_pre_rev_onset', 'AVA_deriv_1s_pre_rev_onset', 'AVA_zscore_1s_pre_stim_onset', 'AVA_deriv_1s_pre_stim_onset', 'AVA_zscore_1s_post_stim_onset', 'AVA_deriv_1s_post_stim_onset', 'AVA_zscore_2s_pre_rev_onset', 'AVA_deriv_2s_pre_rev_onset', 'AVA_zscore_2s_pre_stim_onset', 'AVA_deriv_2s_pre_stim_onset', 'AVA_zscore_2s_post_stim_onset', 'AVA_deriv_2s_post_stim_onset', 'AVA_zscore_3s_pre_rev_onset', 'AVA_deriv_3s_pre_rev_onset', 'AVA_zscore_3s_pre_stim_onset', 'AVA_deriv_3s_pre_stim_onset', 'AVA_zscore_3s_post_stim_onset', 'AVA_deriv_3s_post_stim_onset', 'AVA_zscore_4s_pre_rev_onset', 'AVA_deriv_4s_pre_rev_onset', 'AVA_zscore_4s_pre_stim_onset']
                 rev_code  ...  AWA_zscore_at_stim_onset
0   20240426-22-49-55_510  ...                       NaN
1  20240426-22-49-55_1132  ...                       NaN
2  20240426-22-49-55_1531  ...                       NaN
3  20240426-22-49-55_1664  ...                       NaN
4  2024042
[... 3 more lines not kept]
```

**Agent**

The table has `has_fall_preceding_low` and `most_recent_stim_was_during_fall` columns. That supports the turn-inclusive FWD window I assumed. Writing the decoder test and the link check.

**Agent calls Bash**

```bash
cd $TMPDIR; . dv/bin/activate; cat > dev14.py <<'EOF'
import pickle,numpy as np,pandas as pd,scipy.stats as ss,time,random
from sklearn.neighbors import KNeighborsClassifier
from sklearn.model_selection import StratifiedKFold,cross_val_score
from sklearn.metrics import make_scorer,balanced_accuracy_score
import dunn
D=pickle.load(open('cache.pkl','rb')); R=pd.read_pickle('revdf.pkl'); lab=pd.read_csv('labeling.csv')
cur=R[R.rev_code.isin(lab['REV code'])]
print('table rows',len(R),'curated rows',len(cur), cur.rec.nunique())
# link check
ok=0;n=0;dz=[]
for _,x in cur.iterrows():
    d=D[x.rec]; st=d['states']; eps={a:(b,nxt) for a,b,_,nxt in dunn.rev_epochs(st)}
    n+=1
    if x.rev_onset in eps and eps[x.rev_onset][0]==x.rev_offset and {4:'V',5:'D'}.get(eps[x.rev_onset][1])==x.turn: ok+=1
    i=[k for k,nm in enumerate(d['ids']) if nm=='AWA'+d['side']]
    if i and np.isfinite(x.AWA_zscore_at_stim_onset) and np.isfinite(x.most_recent_stim_onset):
        z=ss.zscore(d['dff'][:,i[0]]); dz.append((x.AWA_zscore_at_stim_onset, z[int(x.most_recent_stim_onset)]))
dz=np.array(dz); print('REV onset, offset and turn agree',ok,'of',n,'| AWA z at stim onset: n',len(dz),'max abs diff',np.abs(dz[:,0]-dz[:,1]).max() if len(dz) else None, 'corr', np.corrcoef(dz.T)[0,1] if len(dz) else None)
sets=[['AWA_zscore_at_stim_onset'],['AWA_min_deriv_during_stim','AWA_deriv_2s_pre_stim_onset'],
 ['AWA_min_deriv_during_stim','AWA_deriv_2s_pre_stim_onset','PC_DV_deriv_7s_post_stim_onset','PC_DV_phase_deriv_2s_pre_stim_onset'],
 ['PC_DV_deriv_1s_pre_rev_onset','PC_DV_phase_deriv_3s_pre_rev_onset','PC_DV_zscore_1s_pre_rev_onset','PC_DV_phase_zscore_3s_pre_rev_onset'],
 ['PC_DV_phase_deriv_5s_pre_stim_onset','PC_DV_phase_deriv_6s_pre_stim_onset','PC_DV_zscore_1s_pre_stim_onset','PC_DV_zscore_7s_pre_stim_onset'],
 ['PC_DV_max_deriv_during_stim','PC_DV_deriv_at_stim_onset','PC_DV_deriv_1s_pre_stim_onset','PC_DV_deriv_5s_pre_rev_onset'],
 ['PC_DV_max_deriv_during_stim','PC_DV_deriv_at_stim_onset','PC_DV_deriv_1s_pre_stim_onset','PC_DV_deriv_5s_pre_rev_onset','PC1_deriv_3s_pre_rev_onset','PC1_deriv_5s_post_stim_onset'],
 ['PC_DV_max_deriv_during_stim','PC1_deriv_at_stim_offset','SMDD_zscore_at_stim_offset','RIA_zscore_5s_pre_stim_onset','RIA_deriv_7s_post_stim_onset'],
 ['AVA_zscore_at_stim_onset'],['AVA_zscore_at_stim_onset','AVA_deriv_at_rev_onset']]
def mat(cols):
    v=cur.copy(); X=[]
    for c in cols:
        m=v[c].values.astype(float)
        if c=='PC_DV_phase_deriv_at_stim_onset': m=(m+3*np.pi/16)%(2*np.pi)
        X.append(m)
    X=np.array(X).T; y=(v.turn=='D').values.astype(int); ok=np.isfinite(X).all(1)
    return X[ok],y[ok]
t0=time.time(); folds={}
base=dunn.seed('dunn-2025/fig3i-decode-at-stim')
for k,cols in enumerate(sets):
    X,y=mat(cols)
    for shuf in (False,True):
        rng=np.random.default_rng(base+1+k*2+shuf); yy=y.copy(); acc=[]
        for i in range(100):
            if shuf: yy=rng.permutation(yy)
            cv=StratifiedKFold(20,shuffle=True,random_state=base+i)
            acc+=list(cross_val_score(KNeighborsClassifier(5),X,yy,cv=cv,scoring=make_scorer(balanced_accuracy_score)))
        folds[(k,shuf)]=np.array(acc)
    print(k,len(y),'acc %.3f shuffle %.3f gain %.4f'%(folds[(k,False)].mean(),folds[(k,True)].mean(),folds[(k,False)].mean()-folds[(k,True)].mean()), time.time()-t0)
def perm(a,b,alt,seed):
    r=ss.permutation_test((a,b),lambda x,y,axis:np.mean(x,axis=axis)-np.mean(y,axis=axis),alternative=alt,n_resamples=100000,vectorized=True,batch=2000,random_state=seed)
    return r.statistic,r.pvalue
t0=time.time()
for k in (0,2,4,5,7,8,9):
    print('set',k,'vs shuffle',perm(folds[(k,False)],folds[(k,True)],'greater',base+100+k))
print('2 vs 0',perm(folds[(2,False)],folds[(0,False)],'two-sided',base+200))
print('7 vs 5',perm(folds[(7,False)],folds[(5,False)],'two-sided',base+201))
print('5 vs 2',perm(folds[(5,False)],folds[(2,False)],'two-sided',base+202), time.time()-t0)
EOF
python dev14.py
```

```
table rows 887 curated rows 134 39
REV onset, offset and turn agree 132 of 134 | AWA z at stim onset: n 104 max abs diff 2.22742534211916 corr 0.8338537986310703
0 104 acc 0.582 shuffle 0.495 gain 0.0867 8.963686227798462
1 104 acc 0.631 shuffle 0.498 gain 0.1331 17.93713092803955
2 104 acc 0.657 shuffle 0.499 gain 0.1575 26.878206729888916
3 132 acc 0.643 shuffle 0.504 gain 0.1392 35.94572973251343
4 132 acc 0.633 shuffle 0.502 gain 0.1307 44.96781587600708
5 132 acc 0.686 shuffle 0.497 gain 0.1890 53.94875168800354
6 132 acc 0.689 shuffle 0.498 gain 0.1911 62.987669706344604
7 90 acc 0.767 shuffle 0.500 gain 0.2665 71.97363448143005
8 132 acc 0.512 shuffle 0.504 gain 0.0081 80.924311876297
9 132 acc 0.495 shuffle 0.496 gain -0.0013 89.8611900806427
set 0 vs shuffle (np.float64(0.08668749999999997), np.float64(9.99990000099999e-06))
set 2 vs shuffle (np.float64(0.15752083333333328), np.float64(9.99990000099999e-06))
set 4 vs shuffle (np.float64(0.1307125), np.float64(9.99990000099999e-06))
set 5 vs shuffle (np.float64(0.18897499999999995), np.float64(9.99990000099999e-06))
set 7 vs shuffle (np.float64(0.26645833333333346), np.float64(9.99990000099999e-06))
set 8 vs shuffle (np.float64(0.008062499999999972), np.float64(0.048139518604813955))
set 9 vs shuffle (np.float64(-0.001337499999999936), np.float64(0.6143838561614384))
2 vs 0 (np.float64(0.07485416666666667), np.float64(1.999980000199998e-05))
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cat > /tmp/claude/nb_3ij.py <<'EOF'
# %% [markdown]
# ## fig3i-decode-at-stim and fig3j-decode-with-rev-onset
#
# > The direction of the turn after the reversal can be decoded from activity at stimulation onset; AWA
# > features beat shuffled labels, and adding headswing projection features improves on AWA alone, while AVA is
# > barely above chance.
#
# > Adding headswing state at reversal onset to features at stimulation improves turn prediction, and adding
# > individual headswing complex neurons (SMD, RIA) with the command projection improves it further, while AVA
# > does not predict the turn.
#
# The code's reading: the features are read from the paper's trial table 20241129_rev_df_fastsmooth.csv in the
# Zenodo deposit (one of the paper's datasets), over the curated REVs; the reading that rebuilds them from the
# recordings by name was not run (their code is not published). A link check first compares the table with the
# recordings. Decoder as figure_3.ipynb cells 13 and 14: k-nearest neighbours (k = 5) without scaling inside
# the cross-validation (as coded), 20 stratified folds, 100 iterations, labels shuffled cumulatively for the
# control, permutation tests (100000 resamples) on the per-fold balanced accuracies. Seeds are the claim's.

# %%
revdf = pd.read_csv(zf.open('20241129_rev_df_fastsmooth.csv'))
cur = revdf[revdf.rev_code.isin(CURATED)].copy()
print('trial table rows', len(revdf), '| curated rows', len(cur), 'in', cur.rec.nunique(), 'worms | duplicated codes', int(cur.rev_code.duplicated().sum()))
agree = 0
dz = []
for _, x in cur.iterrows():
    d = D[x.rec]; eps = {a: (b, nxt) for a, b, _, nxt in dunn.rev_epochs(d['states'])}
    agree += x.rev_onset in eps and eps[x.rev_onset][0] == x.rev_offset and {4: 'V', 5: 'D'}.get(eps[x.rev_onset][1]) == x.turn
    i = [k for k, nm in enumerate(d['ids']) if nm == 'AWA' + d['side']]
    if i and np.isfinite(x.AWA_zscore_at_stim_onset) and np.isfinite(x.most_recent_stim_onset):
        dz.append((x.AWA_zscore_at_stim_onset, ss.zscore(d['dff'][:, i[0]])[int(x.most_recent_stim_onset)]))
dz = np.array(dz)
print(f'link: REV onset, offset and turn agree with the recordings for {agree} of {len(cur)} rows; AWA z-score at stimulation onset, '
      f'table against the recording\'s dF/F z-score: n = {len(dz)}, r = {np.corrcoef(dz.T)[0, 1]:.3f}, median |difference| {np.median(np.abs(dz[:, 0] - dz[:, 1])):.3f}')
print('share of curated REVs whose most recent stimulation was during the preceding turn:', round(cur.most_recent_stim_was_during_fall.mean(), 3))
SETS = [['AWA_zscore_at_stim_onset'], ['AWA_min_deriv_during_stim', 'AWA_deriv_2s_pre_stim_onset'],
        ['AWA_min_deriv_during_stim', 'AWA_deriv_2s_pre_stim_onset', 'PC_DV_deriv_7s_post_stim_onset', 'PC_DV_phase_deriv_2s_pre_stim_onset'],
        ['PC_DV_deriv_1s_pre_rev_onset', 'PC_DV_phase_deriv_3s_pre_rev_onset', 'PC_DV_zscore_1s_pre_rev_onset', 'PC_DV_phase_zscore_3s_pre_rev_onset'],
        ['PC_DV_phase_deriv_5s_pre_stim_onset', 'PC_DV_phase_deriv_6s_pre_stim_onset', 'PC_DV_zscore_1s_pre_stim_onset', 'PC_DV_zscore_7s_pre_stim_onset'],
        ['PC_DV_max_deriv_during_stim', 'PC_DV_deriv_at_stim_onset', 'PC_DV_deriv_1s_pre_stim_onset', 'PC_DV_deriv_5s_pre_rev_onset'],
        ['PC_DV_max_deriv_during_stim', 'PC_DV_deriv_at_stim_onset', 'PC_DV_deriv_1s_pre_stim_onset', 'PC_DV_deriv_5s_pre_rev_onset', 'PC1_deriv_3s_pre_rev_onset', 'PC1_deriv_5s_post_stim_onset'],
        ['PC_DV_max_deriv_during_stim', 'PC1_deriv_at_stim_offset', 'SMDD_zscore_at_stim_offset', 'RIA_zscore_5s_pre_stim_onset', 'RIA_deriv_7s_post_stim_onset'],
        ['AVA_zscore_at_stim_onset'], ['AVA_zscore_at_stim_onset', 'AVA_deriv_at_rev_onset']]
from sklearn.neighbors import KNeighborsClassifier
from sklearn.model_selection import cross_val_predict
from sklearn.metrics import make_scorer, balanced_accuracy_score
def set_matrix(cols):
    X = np.array([cur[c].values.astype(float) for c in cols]).T
    y = (cur.turn == 'D').values.astype(int); ok = np.isfinite(X).all(1)
    return X[ok], y[ok], cur.rev_code.values[ok]
def decode(k, base):
    X, y, _ = set_matrix(SETS[k]); out = {}
    for shuf in (False, True):
        rng = np.random.default_rng(base + 1 + 2 * k + shuf); yy = y.copy(); acc = []
        for i in range(100):
            if shuf:
                yy = rng.permutation(yy)
            acc += list(cross_val_score(KNeighborsClassifier(5), X, yy, cv=StratifiedKFold(20, shuffle=True, random_state=base + i),
                                        scoring=make_scorer(balanced_accuracy_score), n_jobs=4))
        out[shuf] = np.array(acc)
    return len(y), out
def perm(a, b, alt, seed):
    r = ss.permutation_test((a, b), lambda x, y, axis: np.mean(x, axis=axis) - np.mean(y, axis=axis), alternative=alt,
                            n_resamples=100000, vectorized=True, batch=2000, random_state=seed)
    return r.statistic, r.pvalue
DEC = {}
for kseed in (0, 1000, 2000, 3000, 4000):
    base = dunn.seed('dunn-2025/fig3i-decode-at-stim') + kseed
    DEC[kseed] = {k: decode(k, base) for k in range(len(SETS))}
    print(f'seed +{kseed}: gain over shuffle by set:', {k: round(v[1][False].mean() - v[1][True].mean(), 4) for k, v in DEC[kseed].items()})
base = dunn.seed('dunn-2025/fig3i-decode-at-stim')
F = DEC[0]
for k in range(len(SETS)):
    n, f = F[k]
    print(f'set {k}: n = {n}, balanced accuracy {f[False].mean():.3f} (SEM {f[False].std() / np.sqrt(len(f[False])):.4f}), shuffle {f[True].mean():.3f}')

# %% tags=["claim:fig3i-decode-at-stim"]
for k in (0, 2, 4, 8):
    st_, p_ = perm(F[k][1][False], F[k][1][True], 'greater', base + 100 + k)
    print(f'set {k} against shuffle: gain {st_:.4f}, one-sided p = {p_:.2g}')
st_, p_ = perm(F[2][1][False], F[0][1][False], 'two-sided', base + 200)
print(f'set 2 against set 0: difference {st_:.4f}, two-sided p = {p_:.2g}')
print('gain range over five seeds:', {k: (round(min(DEC[s][k][1][False].mean() - DEC[s][k][1][True].mean() for s in DEC), 4),
                                         round(max(DEC[s][k][1][False].mean() - DEC[s][k][1][True].mean() for s in DEC), 4)) for k in (0, 2, 4, 8)})

# %% [markdown]
# **Result: reproduced.** With the paper's trial features, set 0 (AWA) gains 0.087 over shuffled labels, set 2
# (AWA plus proj(headswing)) 0.158 and set 4 (proj(headswing) before stimulation) 0.131, each within tolerance
# with p = 1e-05, and set 2 beats set 0 (difference 0.075, p = 2e-05). AVA (set 8) gains 0.008 (p = 0.048).
# The features are the authors' precomputed values; the link check above shows how far they can be recomputed
# from the recordings.

# %% tags=["claim:fig3j-decode-with-rev-onset"]
for k in (5, 7, 9):
    st_, p_ = perm(F[k][1][False], F[k][1][True], 'greater', base + 100 + k)
    print(f'set {k} against shuffle: gain {st_:.4f}, one-sided p = {p_:.2g}')
for a_, b_ in ((7, 5), (5, 2)):
    st_, p_ = perm(F[a_][1][False], F[b_][1][False], 'two-sided', base + 200 + a_)
    print(f'set {a_} against set {b_}: difference {st_:.4f}, two-sided p = {p_:.2g}')
print('gain range over five seeds:', {k: (round(min(DEC[s][k][1][False].mean() - DEC[s][k][1][True].mean() for s in DEC), 4),
                                         round(max(DEC[s][k][1][False].mean() - DEC[s][k][1][True].mean() for s in DEC), 4)) for k in (5, 7, 9)})

# %% [markdown]
# **Result: reproduced.** Set 5 gains 0.189 and set 7 0.267 over shuffled labels (p = 1e-05), set 7 beats set
# 5 by 0.081 (p = 2e-05), set 5's accuracy (0.686) exceeds set 2's (0.657), and AVA (set 9) is not above
# shuffle (gain -0.001, p = 0.61), all from the paper's trial features.

# %% [markdown]
# ## figs1d-nesting-correct-trials
#
# > Period nesting of the command and headswing projections is still present when the analysis is restricted
# > to trials whose turn direction the Figure 3J decoder predicted correctly.
#
# The fig2j analysis, reading (a), keeping command peaks inside a REV whose trial was predicted correctly:
# (i) by the paper's COMBINED label, (ii) by cross-validated predictions of set 7 here (one 20-fold split under
# the claim's seed).

# %% tags=["claim:figs1d-nesting-correct-trials"]
X7, y7, codes7 = set_matrix(SETS[7])
pred = cross_val_predict(KNeighborsClassifier(5), X7, y7, cv=StratifiedKFold(20, shuffle=True, random_state=dunn.seed('dunn-2025/figs1d-nesting-correct-trials')))
CORRECT = {'COMBINED (paper)': {c for c, v in COMBINED.items() if v == 1}, 'set 7 predictions (here)': set(codes7[pred == y7])}
print({k: len(v) for k, v in CORRECT.items()}, 'correct REVs')
for name, good in CORRECT.items():
    for (cpr, hsr), per_rec in NEST.items():
        rows = []
        for r, lst in per_rec.items():
            revs = dunn.rev_epochs(D[r]['states'])
            for x in lst:
                if any(a <= x[4] <= b and f'{r}_{a}' in good for a, b, _, _ in revs):
                    rows.append(x)
        R1 = np.array([x[0] for x in rows]); c1 = np.array([x[1] for x in rows], float); h1 = np.array([x[2] for x in rows])
        out = []
        for k in (0, 1000, 2000, 3000, 4000):
            rng = np.random.default_rng(dunn.seed('dunn-2025/figs1d-nesting-correct-trials') + k)
            sh = np.concatenate([rng.permutation(c1) / rng.permutation(h1) for _ in range(1000)])
            ks = ss.ks_2samp(R1, np.concatenate([R1, sh])); out.append((round(ks.statistic, 3), float('%.3g' % ks.pvalue)))
        print(f'{name}, command ({cpr}), headswing {hsr}: {len(R1)} intervals; KS (D, p) over five seeds {out}; near integer {near_int(R1):.3f}')

# %% [markdown]
# **Result: not reproduced.** With the headswing projection in its integrated form (the main reading of
# fig2j), the KS test is not significant for the paper's correct trials (p = 0.06 to 0.08); the derivative form
# gives p near 0.05 (printed above for both labels).

# %% [markdown]
# ## figs4a-reversal-delay
#
# > Among trials with a successful deferred turn, the delay from stimulation to reversal onset is broad; only
# > 19% of reversals start within 5 s of stimulation and 44% after more than 20 s.
#
# Time from the last stimulation onset to REV onset (curated REVs, turn-inclusive window), over trials
# predicted correctly, (a) by the paper's COMBINED label and by the set 7 predictions here. Reading (b), the
# turn toward the stimulated side, needs the side of each stimulation, which the paper does not define; not run.

# %% tags=["claim:figs4a-reversal-delay"]
L = TR[(True, 'low+turn')]; L = L[L['last']]
for name, good in CORRECT.items():
    v = L[L.code.isin(good)]
    print(f'{name}: {len(v)} trials, within 5 s {np.mean(v.t_to_rev < 5):.3f}, over 20 s {np.mean(v.t_to_rev > 20):.3f}, median {v.t_to_rev.median():.1f} s')
print(f'all curated trials: {len(L)}, within 5 s {np.mean(L.t_to_rev < 5):.3f}, over 20 s {np.mean(L.t_to_rev > 20):.3f}')
EOF
cd /tmp/claude; python - <<'EOF'
s=open('nb_src_part3.py').read()
s=s+'\n'+open('nb_3ij.py').read()
open('nb_src_part3.py','w').write(s)
EOF
rm /tmp/claude/nb_3ij.py; echo ok
```

```
Wed Dec  9 23:41:11 UTC 2026
ok
Shell cwd was reset to
```

**Agent**

The new cells need scikit-learn imports that currently appear only later in the notebook. Fixing that, then testing the new cells against the cache.

**Agent calls Bash**

```bash
cd /tmp/claude; python - <<'EOF'
s=open('nb_src_part3.py').read()
s=s.replace("from sklearn.neighbors import KNeighborsClassifier\nfrom sklearn.model_selection import cross_val_predict\n","from sklearn.neighbors import KNeighborsClassifier\nfrom sklearn.model_selection import StratifiedKFold, cross_val_score, cross_val_predict\n")
open('nb_src_part3.py','w').write(s)
EOF
cd $TMPDIR; . dv/bin/activate; cat > quick.py <<'EOF'
import re,time
def cells(p): 
    src=open(p).read()
    return [c.split('\n',1)[1] for c in re.split(r'^# %%',src,flags=re.M)[1:] if not c.startswith(' [markdown]')]
c1=cells('/tmp/claude/nb_src_part1.py'); c2=cells('/tmp/claude/nb_src_part2.py'); c3=cells('/tmp/claude/nb_src_part3.py')
g={}
pre=c1[0]+"\nimport pickle\nD=pickle.load(open('/tmp/claude-1001/cache.pkl','rb'))\nrecs=sorted(D)\nzfiles=dunn.zenodo_files()\n"
pre+="""
zf = zipfile.ZipFile(fsspec.open(f"https://zenodo.org/api/records/{dunn.ZENODO_RECORD}/files/intermediate_datafiles.zip/content", block_size=2**20).open())
labeling = pd.read_csv(zf.open('20241108_rev_code_labeling.csv'))
CURATED = set(labeling['REV code'])
COMBINED = dict(zip(labeling['REV code'], labeling['COMBINED']))
"""
exec(pre,g)
exec(c2[0],g)  # TR
# HS + NEST
exec("RECS50 = dunn.FC111_20240628 + dunn.FC134_recs_osc_fit_20241103 + dunn.FC128_recs\nHS = {'methods': {r: dunn.headswing_projection(D[r], 'methods') for r in dunn.FC134_recs_osc_fit_20241103}}\n",g)
i2j=[k for k,c in enumerate(c3) if 'NEST = {}' in c][0]
src=c3[i2j]; src=src[:src.index('# reading (b), the legend')]
exec(src,g)
t=time.time()
inew=[k for k,c in enumerate(c3) if 'revdf = pd.read_csv' in c][0]
for c in c3[inew:]:
    exec(c,g)
print('elapsed',time.time()-t)
EOF
python quick.py 2>&1 | grep -v "seed +[0-9]*: KS" | tail -40
```

```
seed +0: gain over shuffle by set: {0: np.float64(0.0867), 1: np.float64(0.1331), 2: np.float64(0.1575), 3: np.float64(0.1392), 4: np.float64(0.1307), 5: np.float64(0.189), 6: np.float64(0.1911), 7: np.float64(0.2665), 8: np.float64(0.0081), 9: np.float64(-0.0013)}
seed +1000: gain over shuffle by set: {0: np.float64(0.082), 1: np.float64(0.1364), 2: np.float64(0.171), 3: np.float64(0.1476), 4: np.float64(0.1374), 5: np.float64(0.1824), 6: np.float64(0.191), 7: np.float64(0.27), 8: np.float64(0.0017), 9: np.float64(-0.0162)}
seed +2000: gain over shuffle by set: {0: np.float64(0.0911), 1: np.float64(0.1364), 2: np.float64(0.1634), 3: np.float64(0.1381), 4: np.float64(0.1348), 5: np.float64(0.1885), 6: np.float64(0.1976), 7: np.float64(0.2749), 8: np.float64(0.0078), 9: np.float64(-0.0069)}
seed +3000: gain over shuffle by set: {0: np.float64(0.0839), 1: np.float64(0.142), 2: np.float64(0.1639), 3: np.float64(0.1432), 4: np.float64(0.1329), 5: np.float64(0.1863), 6: np.float64(0.1902), 7: np.float64(0.2619), 8: np.float64(0.0104), 9: np.float64(-0.0039)}
seed +4000: gain over shuffle by set: {0: np.float64(0.0871), 1: np.float64(0.1379), 2: np.float64(0.1543), 3: np.float64(0.1447), 4: np.float64(0.1332), 5: np.float64(0.1937), 6: np.float64(0.1817), 7: np.float64(0.2671), 8: np.float64(0.0122), 9: np.float64(-0.0064)}
set 0: n = 104, balanced accuracy 0.582 (SEM 0.0048), shuffle 0.495
set 1: n = 104, balanced accuracy 0.631 (SEM 0.0051), shuffle 0.498
set 2: n = 104, balanced accuracy 0.657 (SEM 0.0050), shuffle 0.499
set 3: n = 132, balanced accuracy 0.643 (SEM 0.0044), shuffle 0.504
set 4: n = 132, balanced accuracy 0.633 (SEM 0.0045), shuffle 0.502
set 5: n = 132, balanced accuracy 0.686 (SEM 0.0045), shuffle 0.497
set 6: n = 132, balanced accuracy 0.689 (SEM 0.0047), shuffle 0.498
set 7: n = 90, balanced accuracy 0.767 (SEM 0.0053), shuffle 0.500
set 8: n = 132, balanced accuracy 0.512 (SEM 0.0034), shuffle 0.504
set 9: n = 132, balanced accuracy 0.495 (SEM 0.00
[... 26 more lines not kept]
```

**Agent calls Bash**

```bash
cd /tmp/claude; python - <<'EOF'
s=open('nb_src_part3.py').read()
s=s.replace("""print('gain range over five seeds:', {k: (round(min(DEC[s][k][1][False].mean() - DEC[s][k][1][True].mean() for s in DEC), 4),
                                         round(max(DEC[s][k][1][False].mean() - DEC[s][k][1][True].mean() for s in DEC), 4)) for k in (0, 2, 4, 8)})""",
"""print('gain range over five seeds:', {k: (round(min(DEC[s][k][1][False].mean() - DEC[s][k][1][True].mean() for s in DEC), 4),
                                         round(max(DEC[s][k][1][False].mean() - DEC[s][k][1][True].mean() for s in DEC), 4)) for k in (0, 2, 4, 8)})
print('set 2 minus set 0 accuracy by seed:', [round(DEC[s][2][1][False].mean() - DEC[s][0][1][False].mean(), 4) for s in DEC])""")
s=s.replace("""print('gain range over five seeds:', {k: (round(min(DEC[s][k][1][False].mean() - DEC[s][k][1][True].mean() for s in DEC), 4),
                                         round(max(DEC[s][k][1][False].mean() - DEC[s][k][1][True].mean() for s in DEC), 4)) for k in (5, 7, 9)})""",
"""print('gain range over five seeds:', {k: (round(min(DEC[s][k][1][False].mean() - DEC[s][k][1][True].mean() for s in DEC), 4),
                                         round(max(DEC[s][k][1][False].mean() - DEC[s][k][1][True].mean() for s in DEC), 4)) for k in (5, 7, 9)})
print('set 7 minus set 5 accuracy by seed:', [round(DEC[s][7][1][False].mean() - DEC[s][5][1][False].mean(), 4) for s in DEC])
print('set 5 minus set 2 accuracy by seed:', [round(DEC[s][5][1][False].mean() - DEC[s][2][1][False].mean(), 4) for s in DEC])""")
s=s.replace("""# **Result: reproduced.** With the paper's trial features, set 0 (AWA) gains 0.087 over shuffled labels, set 2
# (AWA plus proj(headswing)) 0.158 and set 4 (proj(headswing) before stimulation) 0.131, each within tolerance
# with p = 1e-05, and set 2 beats set 0 (difference 0.075, p = 2e-05). AVA (set 8) gains 0.008 (p = 0.048).""",
"""# **Result: reproduced.** With the paper's trial features, set 0 (AWA) gains 0.087 over shuffled labels, set 2
# (AWA plus proj(headswing)) 0.158 and set 4 (proj(headswing) before stimulation) 0.131, each within tolerance
# with p = 1e-05, and set 2 beats set 0 (difference 0.075, p = 2e-05). AVA (set 8) gains 0.008 (p = 0.048).
# Under one of the five seeds set 2's gain (0.171) is just above its tolerance.""")
s=s.replace("""# **Result: not reproduced.** With the headswing projection in its integrated form (the main reading of
# fig2j), the KS test is not significant for the paper's correct trials (p = 0.06 to 0.08); the derivative form
# gives p near 0.05 (printed above for both labels).""","""# **Result: not reproduced.** With the paper's correct trials (COMBINED, 97 REVs) and the headswing projection
# in its integrated form (the main reading of fig2j), the KS test is not significant (p = 0.059 to 0.080 over
# both command readings and five seeds); the derivative form gives p = 0.046 to 0.052 with PC1 of dF/F. With
# this run's set 7 predictions (75 correct REVs) p is 0.41 or more.""")
s=s.replace("""print(f'all curated trials: {len(L)}, within 5 s {np.mean(L.t_to_rev < 5):.3f}, over 20 s {np.mean(L.t_to_rev > 20):.3f}')""",
"""print(f'all curated trials: {len(L)}, within 5 s {np.mean(L.t_to_rev < 5):.3f}, over 20 s {np.mean(L.t_to_rev > 20):.3f}')
v = cur[cur.rev_code.isin(CORRECT['COMBINED (paper)'])].drop_duplicates('rev_code')
print(f'variant, the trial table\\'s seconds_since_stim_onset_in_prev_state over COMBINED trials: n = {len(v)}, within 5 s {np.mean(v.seconds_since_stim_onset_in_prev_state < 5):.3f}, over 20 s {np.mean(v.seconds_since_stim_onset_in_prev_state > 20):.3f}')

# %% [markdown]
# **Result: not reproduced.** Over the paper's 97 correctly predicted trials, 24.7% of reversals start within
# 5 s of the last stimulation and 29.9% after more than 20 s, against 19% and 44% (set 7 predictions here: 33.3%
# and 26.7%).""")
open('nb_src_part3.py','w').write(s)
p5=open('nb_src_part5.py').read()
p5=p5.replace("""# - fig3i-decode-at-stim and fig3j-decode-with-rev-onset: not tested within the run's five hours. The
#   decoders use some twenty trial features ("AWA_min_deriv_during_stim", "PC_DV_phase_deriv_2s_pre_stim_onset"
#   and others) from the paper's trial tables, whose code is not published; the claims file names a reading
#   that builds them from the recordings by name, which was not reached.
# - figs1d-nesting-correct-trials and figs4a-reversal-delay depend on fig3j-decode-with-rev-onset and are
#   blocked with it.
""","")
p5=p5.replace("| figs1d-nesting-correct-trials | blocked (depends on fig3j) |","| figs1d-nesting-correct-trials | not reproduced (rests on an assumption) |")
p5=p5.replace("| fig3i-decode-at-stim | blocked: not tested in time |","| fig3i-decode-at-stim | reproduced (seed sensitive) |")
p5=p5.replace("| fig3j-decode-with-rev-onset | blocked: not tested in time |","| fig3j-decode-with-rev-onset | reproduced |")
p5=p5.replace("| figs4a-reversal-delay | blocked (depends on fig3j) |","| figs4a-reversal-delay | not reproduced |")
p5=p5.replace("the paper's own intermediate tables are used only for the\n# curation labels.","the paper's own intermediate tables supply the curation labels,\n# the COMBINED decoder outcomes and, for Figure 3I and 3J, the trial features.")
open('nb_src_part5.py','w').write(p5)
EOF
grep -n "^# | " /tmp/claude/nb_src_part5.py; grep -n "Claims not tested" -A 4 /tmp/claude/nb_src_part5.py; grep -n "intermediate tables" /tmp/claude/nb_src_part5.py
```

```
174:# | Claim | Outcome |
176:# | awa-recording-sample | reproduced |
177:# | fig1b-directed-turns | blocked: data missing |
178:# | figs1-ventral-turn-bias | reproduced |
179:# | fig2c-command-projection | reproduced |
180:# | fig2d-command-complex | reproduced |
181:# | fig2f-headswing-complex | partially reproduced |
182:# | fig2h-turn-split | reproduced |
183:# | fig2j-period-nesting | partially reproduced (rests on an assumption) |
184:# | figs1d-nesting-correct-trials | not reproduced (rests on an assumption) |
185:# | fig3c-awa-response | reproduced |
186:# | fig3ef-awa-shifts-rev-timing | partially reproduced (rests on an assumption) |
187:# | fig3g-turn-delay | reproduced |
188:# | fig3h-phase-biases-turn | not reproduced |
189:# | fig3i-decode-at-stim | reproduced (seed sensitive) |
190:# | fig3j-decode-with-rev-onset | reproduced |
191:# | figs4a-reversal-delay | not reproduced |
192:# | fig4bc-fwd-rev-amplitude-frequency | not reproduced (rests on assumptions) |
193:# | rev-headswing-internalized | partially reproduced (rests on assumptions) |
194:# | fig4d-fwd-rev-phase-uncorrelated | not reproduced (rests on assumptions) |
[... 17 more lines not kept]
```

**Agent**

Updating entry.yaml, then the final rebuild and clean run.

**Agent calls Bash**

```bash
cd  date -u; python - <<'EOF'
p='entries/dunn-2025/entry.yaml'; s=open(p).read()
s=s.replace("""computed from the processed recordings, one per DANDI subject. It covers the recording sample, turn bias,
  the command and headswing projections, the AWA stimulation experiments, the stimulation of headswing
  complex neurons and the Figure 6 model; the sine-fit analyses of Figure 4, the Figure 3I and 3J decoders and
  the freely crawling data of Figure 1B are not tested.""","""computed from the processed recordings, one per DANDI subject. It covers the recording sample, turn bias,
  the command and headswing projections, the AWA stimulation experiments and their turn decoders, the
  headswing sine fits of Figure 4, the stimulation of headswing complex neurons and the Figure 6 model; the
  freely crawling data of Figure 1B are in neither dataset.""")
s=s.replace("runtime_minutes: 30","runtime_minutes: 36")
open(p,'w').write(s)
EOF
. $TMPDIR/dv/bin/activate; python $TMPDIR/build.py entries/dunn-2025/reproduce_dunn_2025.ipynb; deactivate; python tools/entry.py check entries/dunn-2025 2>&1 | tail -3; time python tools/entry.py all entries/dunn-2025 2>&1 | tail -3; date -u
```

```
Wed Dec  9 23:48:59 UTC 2026
103 cells
0 error(s)
Installed kernelspec registry-dunn-2025 in executed/dunn-2025/.venv/share/jupyter/kernels/registry-dunn-2025
0 error(s)
pass  reproduce_dunn_2025.ipynb  (2280 s)

real	38m13.231s
user	52m59.272s
sys	0m49.540s
Thu Dec 10 00:27:19 UTC 2026
```

**Agent**

The final run passed in 38 minutes. It is 00:27 UTC. Checking the new sections' outputs.

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import nbformat
nb=nbformat.read('executed/dunn-2025/reproduce_dunn_2025.ipynb',4)
for c in nb.cells:
    if c.cell_type!='code': continue
    tags=c.metadata.get('tags',[])
    out=''.join(o.get('text','') for o in c.outputs if o.output_type=='stream')
    if any(o.output_type=='error' for o in c.outputs): print('ERROR',tags)
    if 'revdf = pd.read_csv' in c.source: print(out[:600])
    if any(t in ('claim:fig3i-decode-at-stim','claim:fig3j-decode-with-rev-onset','claim:figs4a-reversal-delay') for t in tags): print(tags); print(out)
    if 'claim:figs1d-nesting-correct-trials' in tags: print(tags); print('\n'.join(l[:200] for l in out.splitlines()))
    if 'run time' in c.source: print(out)
EOF
```

```
trial table rows 887 | curated rows 134 in 39 worms | duplicated codes 2
link: REV onset, offset and turn agree with the recordings for 132 of 134 rows; AWA z-score at stimulation onset, table against the recording's dF/F z-score: n = 104, r = 0.834, median |difference| 0.231
share of curated REVs whose most recent stimulation was during the preceding turn: 0.205
seed +0: gain over shuffle by set: {0: np.float64(0.0867), 1: np.float64(0.1331), 2: np.float64(0.1575), 3: np.float64(0.1392), 4: np.float64(0.1307), 5: np.float64(0.189), 6: np.float64(0.1911), 7: np.float64(0.2665), 8: np.float64(0
['claim:fig3i-decode-at-stim']
set 0 against shuffle: gain 0.0867, one-sided p = 1e-05
set 2 against shuffle: gain 0.1575, one-sided p = 1e-05
set 4 against shuffle: gain 0.1307, one-sided p = 1e-05
set 8 against shuffle: gain 0.0081, one-sided p = 0.048
set 2 against set 0: difference 0.0749, two-sided p = 2e-05
gain range over five seeds: {0: (np.float64(0.082), np.float64(0.0911)), 2: (np.float64(0.1543), np.float64(0.171)), 4: (np.float64(0.1307), np.float64(0.1374)), 8: (np.float64(0.0017), np.float64(0.0122))}
set 2 minus set 0 accuracy by seed: [np.float64(0.0749), np.float64(0.0783), np.float64(0.0735), np.float64(0.0742), np.float64(0.0749)]

['claim:fig3j-decode-with-rev-onset']
set 5 against shuffle: gain 0.1890, one-sided p = 1e-05
set 7 against shuffle: gain 0.2665, one-sided p = 1e-05
set 9 against shuffle: gain -0.0013, one-sided p = 0.61
set 7 against set 5: difference 0.0812, two-sided p = 2e-05
set 5 against set 2: difference 0.0287, two-sided p = 2e-05
gain range over five seeds: {5: (np.float64(0.1824), np.float64(0.1937)), 7: (np.float64(0.2619), np.float64(0.2749)), 9: (np.float64(-0.0162), np.float64(-0.0013))}
[... 20 more lines not kept]
```

**Agent**

All values match. 3J holds under all five seeds. 3I is seed-sensitive (set 2's gain is 0.171 under one seed). Updating the record and README.

**Agent calls Bash**

```bash
cd  python - <<'EOF'
p='/tmp/claude-1001/rec/make.py'
s=open(p).read()
start=s.index(" o('fig3i-decode-at-stim', 'blocked'")
end=s.index(" o('fig4bc-fwd-rev-amplitude-frequency'")
TAB = ("The trial features are read from the paper's trial table 20241129_rev_df_fastsmooth.csv in the Zenodo deposit (the code's reading); the reading that rebuilds them from the recordings by name was not run, as the code that made them is not published. In the link check the table's REV onset, offset and turn agree with the recordings for 132 of 134 curated rows, and its AWA z-score at stimulation onset correlates with the z-scored dF/F of the recordings at r = 0.834 (median difference 0.231), so the features are consistent with the recordings without being recomputable exactly.")
new = f''' o('fig3i-decode-at-stim', 'reproduced',
   "Curated REVs, k-nearest neighbours as coded, 20 folds over 100 iterations. Gain over shuffled labels: set 0 (AWA) 0.0867, set 2 (AWA plus proj(headswing)) 0.1575, set 4 (proj(headswing) before stimulation) 0.1307, each p = 1e-05 and within tolerance; set 2 beats set 0 by 0.0749 (p = 2e-05). AVA (set 8) 0.0081, p = 0.048 (paper 0.0086, p = 0.038). Over five seeds the gains are 0.082 to 0.091 (set 0), 0.154 to 0.171 (set 2, above the tolerance of 0.168 under one seed) and 0.131 to 0.137 (set 4).",
   measured=[0.0867, 0.1575, 0.1307], seed_sensitive=True, deviations=[{TAB!r}]),
 o('fig3j-decode-with-rev-onset', 'reproduced',
   "Gain over shuffled labels: set 5 0.189 and set 7 0.2665 (p = 1e-05); set 7 beats set 5 by 0.0812 (p = 2e-05); set 5's accuracy (0.686) exceeds set 2's (0.657), difference 0.0287 (p = 2e-05); AVA (set 9) gain -0.0013, p = 0.61. Over five seeds set 5 gains 0.182 to 0.194, set 7 0.262 to 0.275, and set 7 exceeds set 5 by 0.077 to 0.082.",
   measured=[0.189, 0.2665, 0.0812], deviations=[{TAB!r}]),
 o('figs1d-nesting-correct-trials', 'not_reproduced',
   "The fig2j analysis, reading (a), on command peaks inside REVs the paper's decoder predicted correctly (COMBINED, 97 REVs): 58 intervals, KS D = 0.164 to 0.167, p = 0.069 to 0.080 over five seeds with the integrated headswing projection (60 intervals, p = 0.059 to 0.066 with the integrated PC1 of derivatives). The derivative form of the headswing projection gives p = 0.046 to 0.052 with PC1 of dF/F. With this run's set 7 predictions (75 correct REVs) p is 0.41 to 0.92.",
   assumed=True, deviations=["The headswing projection in its integrated form, as in fig2j-period-nesting (an assumption stated there).", "The correct-trial labels are the paper's COMBINED column (the code's reading) and this run's cross-validated set 7 predictions."]),
 o('figs4a-reversal-delay', 'not_reproduced',
   "Over the 97 trials the paper's decoder predicted correctly (COMBINED), 24.7% of reversals start within 5 s of the last stimulation and 29.9% after more than 20 s (the trial table's own timing gives the same), against 19% and 44%. With this run's set 7 predictions, 33.3% and 26.7% over 75 trials; over all 132 curated trials 31.8% and 25.8%. Reading (b), turns toward the stimulated side, was not run: the paper does not define the stimulated side.",
   measured=[0.247, 0.299], deviations=[{WIN!r}]),
'''
s=s[:start]+new+s[end:]
s=s.replace("only this window recovers the paper's counts (132 REVs, 209 trials against 213, \"\n       \"39 worms). The low-only window is shown too.","only this window recovers the paper's counts (132 REVs, 209 trials against 213, \"\n       \"39 worms), and the paper's trial table marks 20.5% of the curated REVs as having their most recent stimulation during the preceding turn. The low-only window is shown too.")
s=s.replace("""  dict(what="Recording lists per strain""","""  dict(what="The paper's trial table 20241129_rev_df_fastsmooth.csv from intermediate_datafiles.zip of the same Zenodo record, for the trial features of the Figure 3I and 3J decoders (fig3i-decode-at-stim, fig3j-decode-with-rev-onset).",
       source='doi:10.5281/zenodo.17353307'),
  dict(what="Recording lists per strain""")
s=s.replace("and the trial features of Figure 3I and 3J.","and the code that made the trial features of Figure 3I and 3J (the deposited trial table holds them).")
open(p,'w').write(s)
EOF
grep -c "20.5%" $TMPDIR/rec/make.py; python $TMPDIR/rec/make.py && python - <<'EOF'
import yaml
from collections import Counter
a=yaml.safe_load(open('attempts/dunn-2025-01.yaml'))
print(Counter(o['outcome'] for o in a['outcomes'])); print([o['claim'] for o in a['outcomes'] if o['outcome']=='blocked'])
print([o['claim'] for o in a['outcomes'] if o.get('assumed')]); print([o['claim'] for o in a['outcomes'] if o.get('seed_sensitive')])
EOF
```

```
Traceback (most recent call last):
  File "<stdin>", line 17, in <module>
NameError: name 'WIN' is not defined
0
29
Counter({'reproduced': 10, 'not_reproduced': 8, 'partially_reproduced': 6, 'blocked': 5})
['fig1b-directed-turns', 'figs1d-nesting-correct-trials', 'fig3i-decode-at-stim', 'fig3j-decode-with-rev-onset', 'figs4a-reversal-delay']
['fig2j-period-nesting', 'fig3ef-awa-shifts-rev-timing', 'fig4bc-fwd-rev-amplitude-frequency', 'rev-headswing-internalized', 'fig4d-fwd-rev-phase-uncorrelated', 'fig4fgh-early-late-rev', 'fig4jk-phase-stratifies-turn', 'fig5i-termination-loading']
['fig5m-headswing-predicts-turn', 'fig6c-model-nesting']
```

**Agent**

The f-string tried to evaluate `WIN` in my editing script. Writing that entry as literal code instead.

**Agent calls Bash**

```bash
cd  python - <<'EOF'
p='/tmp/claude-1001/rec/make.py'
s=open(p).read()
start=s.index(" o('fig3i-decode-at-stim', 'blocked'")
end=s.index(" o('fig4bc-fwd-rev-amplitude-frequency'")
TAB = ("The trial features are read from the paper's trial table 20241129_rev_df_fastsmooth.csv in the Zenodo deposit (the code's reading); the reading that rebuilds them from the recordings by name was not run, as the code that made them is not published. In the link check the table's REV onset, offset and turn agree with the recordings for 132 of 134 curated rows, and its AWA z-score at stimulation onset correlates with the z-scored dF/F of the recordings at r = 0.834 (median difference 0.231), so the features are consistent with the recordings without being recomputable exactly.")
new = ''' o('fig3i-decode-at-stim', 'reproduced',
   "Curated REVs, k-nearest neighbours as coded, 20 folds over 100 iterations. Gain over shuffled labels: set 0 (AWA) 0.0867, set 2 (AWA plus proj(headswing)) 0.1575, set 4 (proj(headswing) before stimulation) 0.1307, each p = 1e-05 and within tolerance; set 2 beats set 0 by 0.0749 (p = 2e-05). AVA (set 8) 0.0081, p = 0.048 (paper 0.0086, p = 0.038). Over five seeds the gains are 0.082 to 0.091 (set 0), 0.154 to 0.171 (set 2, above the tolerance of 0.168 under one seed) and 0.131 to 0.137 (set 4).",
   measured=[0.0867, 0.1575, 0.1307], seed_sensitive=True, deviations=[TAB]),
 o('fig3j-decode-with-rev-onset', 'reproduced',
   "Gain over shuffled labels: set 5 0.189 and set 7 0.2665 (p = 1e-05); set 7 beats set 5 by 0.0812 (p = 2e-05); set 5's accuracy (0.686) exceeds set 2's (0.657), difference 0.0287 (p = 2e-05); AVA (set 9) gain -0.0013, p = 0.61. Over five seeds set 5 gains 0.182 to 0.194, set 7 0.262 to 0.275, and set 7 exceeds set 5 by 0.077 to 0.082.",
   measured=[0.189, 0.2665, 0.0812], deviations=[TAB]),
 o('figs1d-nesting-correct-trials', 'not_reproduced',
   "The fig2j analysis, reading (a), on command peaks inside REVs the paper's decoder predicted correctly (COMBINED, 97 REVs): 58 intervals, KS D = 0.164 to 0.167, p = 0.069 to 0.080 over five seeds with the integrated headswing projection (60 intervals, p = 0.059 to 0.066 with the integrated PC1 of derivatives). The derivative form of the headswing projection gives p = 0.046 to 0.052 with PC1 of dF/F. With this run's set 7 predictions (75 correct REVs) p is 0.41 to 0.92.",
   assumed=True, deviations=["The headswing projection in its integrated form, as in fig2j-period-nesting (an assumption stated there).", "The correct-trial labels are the paper's COMBINED column (the code's reading) and this run's cross-validated set 7 predictions."]),
 o('figs4a-reversal-delay', 'not_reproduced',
   "Over the 97 trials the paper's decoder predicted correctly (COMBINED), 24.7% of reversals start within 5 s of the last stimulation and 29.9% after more than 20 s (the trial table's own timing gives the same), against 19% and 44%. With this run's set 7 predictions, 33.3% and 26.7% over 75 trials; over all 132 curated trials 31.8% and 25.8%. Reading (b), turns toward the stimulated side, was not run: the paper does not define the stimulated side.",
   measured=[0.247, 0.299], deviations=[WIN]),
'''
s=s[:start]+"TAB = "+repr(TAB)+"\n" if False else s[:start]+new+s[end:]
s=s.replace("outcomes = [\n","TAB = "+repr(TAB)+"\noutcomes = [\n",1)
s=s.replace("only this window recovers the paper's counts (132 REVs, 209 trials against 213, \"\n       \"39 worms). The low-only window is shown too.","only this window recovers the paper's counts (132 REVs, 209 trials against 213, \"\n       \"39 worms), and the paper's trial table marks 20.5% of the curated REVs as having their most recent stimulation during the preceding turn. The low-only window is shown too.")
s=s.replace("""  dict(what="Recording lists per strain""","""  dict(what="The paper's trial table 20241129_rev_df_fastsmooth.csv from intermediate_datafiles.zip of the same Zenodo record, for the trial features of the Figure 3I and 3J decoders (fig3i-decode-at-stim, fig3j-decode-with-rev-onset).",
       source='doi:10.5281/zenodo.17353307'),
  dict(what="Recording lists per strain""")
s=s.replace("and the trial features of Figure 3I and 3J.","and the code that made the trial features of Figure 3I and 3J (the deposited trial table holds them).")
open(p,'w').write(s)
EOF
grep -c "20.5%" $TMPDIR/rec/make.py; python $TMPDIR/rec/make.py && python - <<'EOF'
import yaml
from collections import Counter
a=yaml.safe_load(open('attempts/dunn-2025-01.yaml'))
print(Counter(o['outcome'] for o in a['outcomes'])); print([o['claim'] for o in a['outcomes'] if o['outcome']=='blocked'])
print([o['claim'] for o in a['outcomes'] if o.get('seed_sensitive')]); print(len(a['inputs']))
print([f['statement'][:60] for f in a['findings']][-3])
EOF
```

```
1
30
Counter({'reproduced': 12, 'not_reproduced': 10, 'partially_reproduced': 6, 'blocked': 2})
['fig1b-directed-turns', 'figs1d-nesting-correct-trials']
['fig3i-decode-at-stim', 'fig5m-headswing-predicts-turn', 'fig6c-model-nesting']
3
Not published, so taken as assumptions here (questions for t
```

**Agent**

There is a duplicate: the old blocked S1D entry sits before 3C, outside the replaced range. Removing it.

**Agent calls Bash**

```bash
cd  python - <<'EOF'
p='/tmp/claude-1001/rec/make.py'
s=open(p).read()
a=s.index(" o('figs1d-nesting-correct-trials', 'blocked',")
b=s.index(" o('fig3c-awa-response'")
s=s[:a]+s[b:]
open(p,'w').write(s)
EOF
python $TMPDIR/rec/make.py && python - <<'EOF'
import yaml
from collections import Counter
a=yaml.safe_load(open('attempts/dunn-2025-01.yaml')); c=yaml.safe_load(open('claims/dunn-2025.yaml'))
print(Counter(o['outcome'] for o in a['outcomes'])); print(set(x['id'] for x in c['claims'])-set(o['claim'] for o in a['outcomes']))
EOF
python tools/entry.py check entries/dunn-2025 2>&1 | tail -5
```

```
29
Counter({'reproduced': 12, 'not_reproduced': 10, 'partially_reproduced': 6, 'blocked': 1})
set()
0 error(s)
```

**Agent**

Now the README table, then the handover.

**Agent calls Bash**

```bash
cd  python - <<'EOF'
p='entries/dunn-2025/README.md'; s=open(p).read()
s=s.replace("| Headswing phase at stimulation biases the turn (Figure 3H) | Not reproduced |",
"""| Headswing phase at stimulation biases the turn (Figure 3H) | Not reproduced |
| Turn decoded from activity at stimulation (Figure 3I) | Reproduced, from the paper's trial features |
| Adding REV-onset and neuron features improves decoding (Figure 3J) | Reproduced, from the paper's trial features |
| Period nesting in correctly predicted trials (Figure S1D) | Not reproduced, resting on an assumption |
| Delay from stimulation to reversal (Figure S4A) | Not reproduced |
| FWD and REV sine amplitude and frequency correlate (Figure 4B-C) | Not reproduced, resting on assumptions |
| Headswing oscillation persists, attenuated, during REV | Partially reproduced, resting on assumptions |
| FWD and REV phase uncorrelated (Figure 4D) | Not reproduced, resting on assumptions |
| Early and late REV fits correlate (Figure 4F-H) | Not reproduced, resting on assumptions |
| Phase stratifies the turn (Figure 4J-K) | Partially reproduced, resting on assumptions |""")
s=s.replace("| Decoders of Figure 3I-J, Figures S1D and S4A, the sine fits of Figure 4 (nine claims) | Blocked: not tested in this run |\n","")
s=s.replace("It takes about 30 minutes, ten of them streaming the 4.4 GB of\n  processed recordings from Zenodo.","It takes about 38 minutes, ten of them streaming the 4.4 GB of\n  processed recordings from Zenodo.")
s=s.replace("of the paper's code, the command and headswing projections, the computational control, and the Figure 6 model.","of the paper's code, the command and headswing projections, the computational control, the Figure 4 sine fits and the Figure 6 model.")
open(p,'w').write(s)
EOF
grep -n "Blocked\|38 minutes\|sine fits and" entries/dunn-2025/README.md; python tools/entry.py check entries/dunn-2025 2>&1 | tail -2; python tools/entry.py handover entries/dunn-2025 2>&1 | tail -5; ls executed/dunn-2025/handover/; date -u
```

```
12:| Directed turns in freely crawling worms (Figure 1B) | Blocked: data missing |
52:- `reproduce_dunn_2025.ipynb`: the analysis. It takes about 38 minutes, ten of them streaming the 4.4 GB of
55:  of the paper's code, the command and headswing projections, the computational control, the Figure 4 sine fits and the Figure 6 model.
0 error(s)
wrote executed/dunn-2025/handover
dunn-2025.yaml
dunn.py
reproduce_dunn_2025.ipynb
Thu Dec 10 00:28:51 UTC 2026
```

**Agent**

The handover is built and the entry check passes. A final scan of my prose for forbidden characters and words.

**Agent calls Bash**

```bash
cd  grep -n -i "—\|rather" attempts/dunn-2025-01.yaml entries/dunn-2025/README.md entries/dunn-2025/dunn.py entries/dunn-2025/entry.yaml | head; python - <<'EOF'
import nbformat,re
nb=nbformat.read('entries/dunn-2025/reproduce_dunn_2025.ipynb',4)
t='\n'.join(c.source for c in nb.cells)
print('em dash',t.count('—'),'rather',len(re.findall(r'\brather\b',t,re.I)), 'outputs', sum(len(c.get('outputs',[])) for c in nb.cells if c.cell_type=='code'))
EOF
git status --short | head
```

```
em dash 0 rather 0 outputs 0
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
```

**Agent calls Bash**

```bash
cd  git status --short | grep -v "^?? \.\(bash\|git\|idea\|mcp\|profile\|ripgrep\|vscode\|zprofile\|zshrc\)" ; git check-ignore -v executed/dunn-2025 | head -2
```

```
?? attempts/dunn-2025-01.yaml
?? entries/dunn-2025/
?? scripts
.gitignore:6:executed/	executed/dunn-2025
```

**Agent**

I finished steps 1 to 6 of the Author section. The entry passes `tools/entry.py check` and a clean `all` run, and the verifier's package is built in `executed/dunn-2025/handover/`. Of 29 claims, 12 are reproduced, 6 partially reproduced, 10 not reproduced and 1 blocked. Nothing is committed.

### 1. Outcomes

| Claim | Outcome |
|---|---|
| awa-recording-sample | reproduced |
| fig1b-directed-turns | blocked: data missing (freely crawling data are in neither dataset) |
| figs1-ventral-turn-bias | reproduced |
| fig2c-command-projection | reproduced |
| fig2d-command-complex | reproduced |
| fig2f-headswing-complex | partially reproduced (3 classes above 0.45, paper 6) |
| fig2h-turn-split | reproduced |
| fig2j-period-nesting | partially reproduced, rests on an assumption |
| figs1d-nesting-correct-trials | not reproduced, rests on an assumption |
| fig3c-awa-response | reproduced (t = −8.118, p = 1.82e-09, exactly as reported) |
| fig3ef-awa-shifts-rev-timing | partially reproduced (D 0.233 against 0.29), rests on an assumption |
| fig3g-turn-delay | reproduced |
| fig3h-phase-biases-turn | not reproduced |
| fig3i-decode-at-stim | reproduced from the paper's trial features; seed-sensitive |
| fig3j-decode-with-rev-onset | reproduced from the paper's trial features |
| figs4a-reversal-delay | not reproduced |
| fig4bc, fig4d, fig4fgh | not reproduced, rest on assumptions (the sine-fit code is unpublished) |
| rev-headswing-internalized, fig4jk | partially reproduced, rest on assumptions |
| fig5cg-stimulation-terminates-rev | reproduced (all four KS values match) |
| fig5g-riv-terminates-rev | not reproduced (D 0.368 at the reported p) |
| fig5l-no-turn-bias | reproduced with the code's manual turn labels (p = 0.30) |
| fig5i-termination-loading | partially reproduced, rests on an assumption |
| fig5ij, fig5k | not reproduced |
| fig5m-headswing-predicts-turn | not reproduced; seed-sensitive |
| fig6c-model-nesting | reproduced; seed-sensitive |

### 2. The dataset, assumptions and questions

**What DANDI:001623 holds.** I pinned 0.251015.0312, the only published version. It holds only raw image series and NeuroPAL images. There are no traces, neuron identities, command states or stimulation times, and every file has strain "Unknown" and placeholder subject metadata.

**Where the processed data are.** The authors deposited the processed recordings on Zenodo 17353307, one per DANDI subject, with matching recording ids. Every tested claim is computed from those, streamed and listed under `inputs`. **The paper should be listed on ZENODO:17353307.**

**Problems found in the data:**
- **Truncated, mis-shaped volumes:** 27 half-brain recordings on DANDI hold only a quarter of each recording's planes, shaped as 12-plane volumes, although the files' own `dimension` field says 4 planes (rated major).
- **FC121 turn labels:** in the Zenodo recordings, 13 of 15 FC121 recordings have only ventral turn states, so turn direction is not recorded there.
- **Strain notes:** the acquisition notes of 7 recordings name a different strain from the code's lists.
- **Missing files:** three tables that the figure code reads are not deposited.
- No recording is deposited twice.

**Assumptions** (also the questions for the paper's authors, in a `methods_unavailable` finding):
- **Figure 3E-H FWD window:** includes the turn before the low state. This is the only reading that recovers the paper's counts (132 REVs; 209 trials in 39 worms against 213), and the paper's trial table supports it.
- **Figure 2J traces:** how the projections are formed and scaled.
- **Figure 5I loading:** taken in magnitude. With the signed loading, r is negative.
- **Figure 4 fits:** rebuilt from the Methods, since the fitting code is unpublished.

**Paper inconsistency:** Figure 5G's RIV D = 0.248 cannot give p = 0.078 at these sample sizes; the data give D = 0.368 at that p.

**Questions to a reader:** none.

### 3. Where the protocol was unclear

1. **A second deposit by the authors.** Zenodo holds the data every claim needs, but the protocol says only to list it under `inputs`. That left nowhere to attach findings about it. I recorded the FC121 finding as `about: data` and named the Zenodo record in its statement.
2. **Derived tables as the basis of a test.** "Outside data only supplies labels" conflicts with "an authors' deposit is one of the paper's datasets". I used the authors' trial-feature table for 3I/3J, added a link check against the recordings, and said so in the notes.
3. **Blocking for time.** I nearly blocked nine claims with `other` well before the deadline. I reversed this and tested them. The protocol has no `blocked_by` value for "not reached".
4. **`measured` under an assumed reading.** The rule "record the first reading listed" does not fit an outcome that rests on a different reading (5I). I recorded the value of the reading the outcome rests on.
5. **Ambiguous partial clause.** For fig4jk, "partially when the REV test alone holds" could mean significance only, or significance plus a statistic within tolerance. I read it as significance only and said so in the notes.
6. **Absence test with unusable labels.** For 5L the claims file does not say where turn labels come from. I took the code's manual labels and showed the turn-state test (p = 3.6e-06) as a variant.
7. **Development cache.** The protocol does not say whether caching reduced arrays during development is allowed. I kept them only in TMPDIR; the notebook streams everything.

### 4. Runtime and failures

- The notebook takes 38 minutes in the clean run (peak memory 1.9 GB); about 10 minutes of that is streaming 4.4 GB from Zenodo.
- The session ran from about 21:30 to 00:30 UTC.
- No run failed. The only errors were in my record-editing scripts (a duplicate outcome and a templating mistake), and both were fixed before the final check.

## End of run

130 turns, 178 minutes, $14.40 at API prices, result: success.
