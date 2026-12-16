# fiorilli-2024 · author · run 49728063082

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat docs/protocol.md; ls; ls entries claims attempts paper
```

```
<persisted-output>
Output too large (73.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b2b928da-dacb-439c-b798-10e180e71ef4/tool-results/bplm83jzp.txt

Preview (first 2KB):
Wed Dec 16 05:46:07 UTC 2026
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
cat README.md | head -150; wc -l docs/design.md; cat docs/archives/ebrains.md; ls docs docs/archives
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
[... 204 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/fiorilli-2024.yaml; ls paper/; ls entries/fouke-2025; cat papers/datasets/fiorilli-2024.yaml; ls questions | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "claims/fiorilli-2024.yaml"
}
```

```
1	# Claims for Fiorilli, Marchesi, Ruikes, Huis in 't Veld, Buckton, Quintero, Reiten, Bjaalie &
2	# Pennartz (2024), "Neural correlates of object identity and reward outcome in the sensory
3	# cortical-hippocampal hierarchy: coding of motivational information in perirhinal cortex",
4	# Cerebral Cortex 34, bhae002, on EBRAINS dataset 10.25493/AM91-2D.
5	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-16,
6	# protocol as stated in docs/protocol.md (pilot-20).
7	#
8	# Text read: the version of record (open access), as served by Europe PMC (PMC10847907, JATS
9	# flattened to paper/10.1093-cercor-bhae002.txt): main text, Materials and methods, figure legends,
10	# and Supplementary Table 1 (unit counts per rat and area, from the PMC open-data files). No PDF
11	# was supplied. The other supplementary files (Supplementary Figures S1 to S5, their legends and
12	# the SI video) were not supplied. No claim rests on them alone; claims that cite Figs. S3 to S5
13	# alongside a main figure are taken from the main figure and the Results text.
14	# The formula of the z-test for proportions (Methods, Statistical significance of proportions of
15	# neurons) is missing from the text (an image in the original); only its symbols are described.
16	#
17	# Code read: none. The paper links no analysis code; it names the tools used (Klusta and Phy for
18	# spike sorting, DeepLabCut for tracking, Statsmodels for the GLM). Every method below is from the
19	# Methods, the Results and the figure legends.
20	#
[... 952 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/fiorilli-2024.yaml",
 "offset": 972
}
```

```
972	  - quantity: S1BF choice cells preferring left
973	    value: 0.557
974	    tolerance: 0.0557
975	  - quantity: V2L choice cells preferring left
976	    value: 0.378
977	    tolerance: 0.0378
978	  - quantity: PER choice cells preferring left
979	    value: 0.622
980	    tolerance: 0.0622
981	  - quantity: HPC choice cells preferring left
982	    value: 0.527
983	    tolerance: 0.0527
984	  criterion: Per cell, a Poisson GLM with choice side, object identity, sensory modality and trial
985	    outcome as predictors, fitted at each time point of NPR-aligned rates; choice cells have a
986	    significant choice coefficient (BH corrected) at any time; the time of maximal choice
987	    coefficient magnitude per cell (Fig. 8d legend; Results, paragraph 3). Open details, with
988	    readings. The window, (a) 8 s before to 5 s after the NPR, the firing-rate window; (b) 3 s
989	    before to 3 s after. The preference, (a) the sign of the coefficient at its peak; (b) the
990	    sign of its mean over significant bins. Reproduced when, under one combination, the median
991	    peak time of PER choice cells is after the NPR, those of S1BF, V2L and HPC are before it, and
[... 196 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; curl -s "https://data-proxy.ebrains.eu/api/v1/public/datasets/d406a98c-ae5c-4fb3-9f0c-4cf4de9b1094?limit=500" -o list.json; python -c "
import json;d=json.load(open('list.json'));print(d.keys());o=d['objects'];print(len(o))
for x in o: print(x['name'],x.get('bytes'))
" | head -100
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; curl -sv "https://data-proxy.ebrains.eu/api/v1/public/datasets/d406a98c-ae5c-4fb3-9f0c-4cf4de9b1094?limit=500" 2>&1 | tail -20
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
grep -n -i -A40 "AM91" targets/ebrains.json | head -120
```

```
7113:   "id": "am91-2d",
7114-   "kg_id": "d406a98c-ae5c-4fb3-9f0c-4cf4de9b1094",
7115-   "name": "Sensory, perirhinal and hippocampal tetrode recordings during visual, tactile and visuotactile discrimination task in the freely moving rat",
7116-   "url": "https://search.kg.ebrains.eu/instances/d406a98c-ae5c-4fb3-9f0c-4cf4de9b1094",
7117:   "doi": "10.25493/AM91-2D",
7118-   "published_version": "v1",
7119-   "latest": true,
7120-   "versions": [
7121:    "10.25493/AM91-2D"
7122-   ],
7123-   "released": "2022-11-09",
7124-   "license": "Creative Commons Attribution Non Commercial Share Alike 4.0 International",
7125-   "description": "We recorded single-unit spiking activity from three different neocortical areas and the hippocampal CA1 regions simultaneously, in rats performing a cross-modal memory recall task: Animals learned to recognize two distinct objects in tactile, visual, and visuo-tactile domain. The aim of the acquired data is to gain insights into cortico-hippocampal interactions involved in fundamental memory recall mechanisms.",
7126-   "data_descriptor": "https://data-proxy.ebrains.eu/api/v1/permalinks/41e4bcfa-f21e-4e6a-bdb7-771d06ceff80",
7127-   "asset_count": 58,
7128-   "size_gb": 33.2493,
7129-   "data_standards": [
7130-    "CSV",
7131-    "Jupyter",
7132-    "Python",
[... 29 more lines not kept]
```

**Agent calls Bash**

```bash
python -c "
import json;d=json.load(open('targets/ebrains.json'))
L=d if isinstance(d,list) else d.get('targets',d)
for t in L:
  if t.get('id')=='am91-2d':
    for f in t['files']: print(f['path'],f['size'])
    print({k:v for k,v in t.items() if k!='files'})
"
```

```
hbp-data-002061/EBRAINS-DataDescriptor_ViTa-V3.pdf 449201
hbp-data-002061/Licence-CC-BY-NC-SA.pdf 143466
hbp-data-002061/code/Io.py 25325
hbp-data-002061/code/README.md.txt 154
hbp-data-002061/code/files_from_neo_09dev/__init__.py 0
hbp-data-002061/code/files_from_neo_09dev/__pycache__/__init__.cpython-37.pyc 164
hbp-data-002061/code/files_from_neo_09dev/__pycache__/basefromrawio.cpython-37.pyc 9012
hbp-data-002061/code/files_from_neo_09dev/__pycache__/nixio_fr.cpython-37.pyc 1369
hbp-data-002061/code/files_from_neo_09dev/basefromrawio.py 14669
hbp-data-002061/code/files_from_neo_09dev/nixio_fr.py 1197
hbp-data-002061/code/load_data.ipynb 5634
hbp-data-002061/code/params.py 112
hbp-data-002061/code/requirements.txt 63
hbp-data-002061/data/neo_rat-14_190130.pkl 83320749
hbp-data-002061/data/neo_rat-14_190131.pkl 386078036
hbp-data-002061/data/neo_rat-14_190202.pkl 193784385
hbp-data-002061/data/neo_rat-14_190202_lfps.nio 942372893
hbp-data-002061/data/neo_rat-14_190204.pkl 175131979
hbp-data-002061/data/neo_rat-14_190204_lfps.nio 1147434525
hbp-data-002061/data/neo_rat-14_190205.pkl 183209888
[... 39 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; B=https://data-proxy.ebrains.eu/api/v1/public/datasets/d406a98c-ae5c-4fb3-9f0c-4cf4de9b1094/hbp-data-002061; for f in data/sessions_df.csv code/README.md.txt code/params.py code/requirements.txt code/load_data.ipynb; do echo "== $f"; curl -sL --max-time 120 "$B/$f"; echo; done
```

```
== data/sessions_df.csv
<html>
<head><title>504 Gateway Time-out</title></head>
<body>
<center><h1>504 Gateway Time-out</h1></center>
<hr><center>nginx/1.28.3</center>
</body>
</html>

== code/README.md.txt
<html>
<head><title>504 Gateway Time-out</title></head>
<body>
<center><h1>504 Gateway Time-out</h1></center>
<hr><center>nginx/1.28.3</center>
</body>
</html>

== code/params.py
<html>
[... 25 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; B=https://data-proxy.ebrains.eu/api/v1/public/datasets/d406a98c-ae5c-4fb3-9f0c-4cf4de9b1094; curl -s -o /dev/null -w "%{http_code} %{time_total}\n" --max-time 120 "$B/hbp-data-002061/data/sessions_df.csv"; curl -s -o /dev/null -w "%{http_code} %{time_total} %{redirect_url}\n" --max-time 120 "https://data-proxy.ebrains.eu/api/v1/public/datasets/d406a98c-ae5c-4fb3-9f0c-4cf4de9b1094?limit=5"; curl -s -o /dev/null -w "%{http_code} %{time_total}\n" --max-time 60 https://data-proxy.ebrains.eu/api/v1/permalinks/41e4bcfa-f21e-4e6a-bdb7-771d06ceff80
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
curl -s -D - -o /dev/null --max-time 60 https://data-proxy.ebrains.eu/api/v1/permalinks/41e4bcfa-f21e-4e6a-bdb7-771d06ceff80 | grep -i location
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
curl -s --max-time 60 -w "\n%{http_code}\n" "https://rgw.cscs.ch/d-d406a98c-ae5c-4fb3-9f0c-4cf4de9b1094/hbp-data-002061/data/sessions_df.csv" | head; curl -s --max-time 60 -w "\n%{http_code}\n" "https://rgw.cscs.ch/d-d406a98c-ae5c-4fb3-9f0c-4cf4de9b1094?list-type=2&max-keys=3" | head -c 600
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
for i in 1 2 3; do date -u +%T; curl -s -o /dev/null -w "%{http_code} %{time_total}\n" --max-time 100 "https://data-proxy.ebrains.eu/api/v1/public/datasets/d406a98c-ae5c-4fb3-9f0c-4cf4de9b1094/hbp-data-002061/data/sessions_df.csv"; curl -s -o /dev/null -w "other ds %{http_code} %{time_total}\n" --max-time 100 "https://data-proxy.ebrains.eu/api/v1/public/datasets/$(python -c "import json;d=json.load(open('targets/ebrains.json'));L=d if isinstance(d,list) else d['targets'];print(L[0]['kg_id'])")?limit=3"; done
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
for u in "https://data-proxy.ebrains.eu/api/v1/buckets/d-d406a98c-ae5c-4fb3-9f0c-4cf4de9b1094?limit=3" "https://data-proxy.ebrains.eu/api/v1/buckets/d-d406a98c-ae5c-4fb3-9f0c-4cf4de9b1094/hbp-data-002061/data/sessions_df.csv" "https://data-proxy.ebrains.eu/api/v1/datasets/d406a98c-ae5c-4fb3-9f0c-4cf4de9b1094?limit=3" "https://data-proxy.ebrains.eu/api/v1/status"; do curl -s -o $TMPDIR/o.txt -w "%{http_code} %{time_total} %{redirect_url}\n" --max-time 70 "$u"; head -c 300 $TMPDIR/o.txt; echo; done
```

```
200 0.661263 
{"objects":[{"hash":"4ce884468632c93628c0bf3fde135f60","last_modified":"2025-01-27T14:28:37","bytes":449201,"name":"hbp-data-002061/EBRAINS-DataDescriptor_ViTa-V3.pdf","content_type":"application/pdf"},{"hash":"368857ff4d0e4b14c745d94db7f7d3ff","last_modified":"2025-01-27T14:28:37","bytes":143466,"n
307 0.459146 https://rgw.cscs.ch/ebrains:d-d406a98c-ae5c-4fb3-9f0c-4cf4de9b1094/hbp-data-002061/data/sessions_df.csv

504 60.441815 
<html>
<head><title>504 Gateway Time-out</title></head>
<body>
<center><h1>504 Gateway Time-out</h1></center>
<hr><center>nginx/1.28.3</center>
</body>
</html>

404 0.480083 
{"status_code":404,"detail":"Not Found"}
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; curl -s "https://data-proxy.ebrains.eu/api/v1/buckets/d-d406a98c-ae5c-4fb3-9f0c-4cf4de9b1094?limit=500" -o list.json; python -c "
import json;o=json.load(open('list.json'))['objects'];print(len(o));print(o[-1])"; B=https://data-proxy.ebrains.eu/api/v1/buckets/d-d406a98c-ae5c-4fb3-9f0c-4cf4de9b1094/hbp-data-002061; for f in data/sessions_df.csv code/README.md.txt code/params.py code/requirements.txt code/load_data.ipynb; do echo "== $f"; curl -sL --max-time 120 "$B/$f"; echo; done; curl -s -o /dev/null -w "%{http_code}\n" "https://rgw.cscs.ch/ebrains:d-d406a98c-ae5c-4fb3-9f0c-4cf4de9b1094/hbp-data-002061/data/sessions_df.csv"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
curl -sL --max-time 120 "https://data-proxy.ebrains.eu/api/v1/buckets/d-d406a98c-ae5c-4fb3-9f0c-4cf4de9b1094/hbp-data-002061/code/Io.py"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
ls entries/fouke-2025; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in; head -c 3000 attempts/fouke-2025-01.yaml; grep -n "python" tools/entry.py | head -20
```

```
README.md
entry.yaml
omr.py
reproduce_fouke_2025.ipynb
requirements.in
requirements.lock.txt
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
[... 91 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 495,620p tools/entry.py | grep -n -i "version\|REGISTRY\|CURRENT" | head; grep -rn "CURRENT_PYTHON\|REGISTRY_PYTHON" tools/*.py | head -5
```

```
10:LOCK_VERSION = re.compile(r"--python-version\s+(\d+\.\d+)")
14:    """The Python version an entry runs on: its entry.yaml's `python`, else the version its lock was compiled for
15:    (entries from before the field), else the registry's default for new entries, PYTHON_VERSION."""
21:        m = LOCK_VERSION.search(lock_file.read_text()[:2000])
24:    return PYTHON_VERSION
27:def set_python(entry_dir: Path, version: str) -> None:
28:    """Write `python: "<version>"` into entry.yaml, replacing the field or adding it after `license`."""
31:    line = f'python: "{version}"'
41:def lock(entry_dir: Path, version: str | None = None) -> int:
42:    """Pin every package, with its hashes, for the entry's Python version, which entry.yaml then records."""
```

**Agent calls Bash**

```bash
grep -n "^PYTHON_VERSION" tools/*.py; date -u
```

```
tools/entry.py:66:PYTHON_VERSION = "3.13"
Wed Dec 16 06:03:27 UTC 2026
```

**Agent calls Bash**

```bash
cd $TMPDIR && uv venv -q -p 3.13 venv && . venv/bin/activate && uv pip install -q neo numpy pandas scipy fsspec aiohttp requests statsmodels scikit-learn matplotlib ipykernel nbformat 2>&1 | tail -3; python -c "import neo,numpy,quantities;print(neo.__version__,numpy.__version__,quantities.__version__)"
```

```
0.14.6 2.5.5 0.17.0
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && cat > probe.py <<'EOF'
import fsspec, pickle, time, io, sys, resource
U="https://data-proxy.ebrains.eu/api/v1/buckets/d-d406a98c-ae5c-4fb3-9f0c-4cf4de9b1094/hbp-data-002061/data/neo_rat-14_190130.pkl"
t=time.time()
with fsspec.open(U,"rb",block_size=2**24) as f: b=f.read()
print(len(b), time.time()-t)
class U2(pickle.Unpickler):
    def find_class(self, mod, name):
        try: return super().find_class(mod, name)
        except Exception as e:
            print("MISSING",mod,name,e); 
            return type(name,(object,),{"__setstate__":lambda s,st: s.__dict__.update(st if isinstance(st,dict) else {'_state':st})})
blk=U2(io.BytesIO(b)).load()
print(type(blk), time.time()-t, resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
pickle.dump(blk, open("blk.pkl","wb"))
EOF
python probe.py 2>&1 | tail -20
```

```
83320749 4.463177680969238
Traceback (most recent call last):
  File "/tmp/claude-1001/probe.py", line 12, in <module>
    blk=U2(io.BytesIO(b)).load()
TypeError: _new_IrregularlySampledSignal() takes from 3 to 13 positional arguments but 14 were given
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && uv venv -q -p 3.13 v8 && . v8/bin/activate && uv pip install -q "neo==0.8.0" "numpy<2" "quantities<0.16" pandas fsspec aiohttp requests 2>&1 | tail -3; python -c "import neo,numpy,quantities;print(neo.__version__,numpy.__version__,quantities.__version__)"
```

```
Exit code 1
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import neo,numpy,quantities;print(neo.__version__,numpy.__version__,quantities.__version__)
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/claude-1001/v8/lib/python3.13/site-packages/neo/__init__.py", line 11, in <module>
    from neo.core import *
  File "/tmp/claude-1001/v8/lib/python3.13/site-packages/neo/core/__init__.py", line 47, in <module>
    from neo.core.spiketrain import SpikeTrain
  File "/tmp/claude-1001/v8/lib/python3.13/site-packages/neo/core/spiketrain.py", line 112, in <module>
    class SpikeTrain(DataObject):
    ...<692 lines>...
            return self.left_sweep + dur
  File "/tmp/claude-1001/v8/lib/python3.13/site-packages/neo/core/spiketrain.py", line 308, in SpikeTrain
    def __init__(self, times, t_stop, units=None, dtype=np.float, copy=True,
                                                        ^^^^^^^^
  File "/tmp/claude-1001/v8/lib/python3.13/site-packages/numpy/__init__.py", line 324, in __getattr__
    raise AttributeError(__former_attrs__[attr])
AttributeError: module 'numpy' has no attribute 'float'.
`np.float` was a deprecated alias for the builtin `float`. To avoid this error in existing code, use `float` by itself. Doing this will not modify any behavior and is safe. If you specifically wanted the numpy scalar type, use `np.float64` here.
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && python - <<'EOF'
import fsspec, pickletools, collections
U="https://data-proxy.ebrains.eu/api/v1/buckets/d-d406a98c-ae5c-4fb3-9f0c-4cf4de9b1094/hbp-data-002061/data/neo_rat-14_190130.pkl"
with fsspec.open(U,"rb",block_size=2**24) as f: b=f.read()
c=collections.Counter(); last=[]
for op,arg,pos in pickletools.genops(b):
    if op.name in ("GLOBAL","STACK_GLOBAL"):
        c[(op.name,arg if arg else tuple(last[-2:]))]+=1
    if op.name in ("SHORT_BINUNICODE","BINUNICODE","UNICODE"):
        last.append(arg); last=last[-2:]
for k,v in c.most_common(): print(v,k)
EOF
```

```
1 ('STACK_GLOBAL', ('neo.core.block', 'Block'))
1 ('STACK_GLOBAL', ('datetime', 'date'))
1 ('STACK_GLOBAL', ('quantities.quantity', '_reconstruct_quantity'))
1 ('STACK_GLOBAL', ('_reconstruct_quantity', 'Quantity'))
1 ('STACK_GLOBAL', ('numpy', 'ndarray'))
1 ('STACK_GLOBAL', ('b', 'dtype'))
1 ('STACK_GLOBAL', ('quantities.dimensionality', 'Dimensionality'))
1 ('STACK_GLOBAL', ('quantities.unitquantity', 'UnitTime'))
1 ('STACK_GLOBAL', ('numpy.core.multiarray', 'scalar'))
1 ('STACK_GLOBAL', ('neo.core.segment', 'Segment'))
1 ('STACK_GLOBAL', ('neo.core.epoch', '_new_epoch'))
1 ('STACK_GLOBAL', ('_new_epoch', 'Epoch'))
1 ('STACK_GLOBAL', ('seconds', '_reconstruct'))
1 ('STACK_GLOBAL', ('copyreg', '_reconstructor'))
1 ('STACK_GLOBAL', ('neo.core.dataobject', 'ArrayDict'))
1 ('STACK_GLOBAL', ('builtins', 'dict'))
1 ('STACK_GLOBAL', ('check_function', '_normalize_array_annotations'))
1 ('STACK_GLOBAL', ('neo.core.event', '_new_event'))
1 ('STACK_GLOBAL', ('_new_event', 'Event'))
1 ('STACK_GLOBAL', ('neo.core.irregularlysampledsignal', '_new_IrregularlySampledSignal'))
[... 7 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && cat > probe2.py <<'EOF'
import fsspec, pickle, io, time, numpy as np, resource
U="https://data-proxy.ebrains.eu/api/v1/buckets/d-d406a98c-ae5c-4fb3-9f0c-4cf4de9b1094/hbp-data-002061/data/neo_rat-14_190130.pkl"
class Obj:
    def __init__(self,*a,**k): self.args=a
    def __setstate__(self, st): self.state=st
class Rec:
    def __init__(self, kind, args): self.kind=kind; self.args=args
    def __setstate__(self, st): self.state=st
def mk(kind): return lambda *a: Rec(kind, a)
class AD(dict):
    def __setstate__(self, st): self.state=st
class Unp(pickle.Unpickler):
    def find_class(self, mod, name):
        if mod.startswith('neo'):
            if name.startswith('_new_'): return mk(name)
            if name=='ArrayDict': return AD
            return type(name,(Obj,),{})
        return super().find_class(mod,name)
t=time.time()
with fsspec.open(U,"rb",block_size=2**24) as f: b=f.read()
blk=Unp(io.BytesIO(b)).load(); del b
print(time.time()-t, resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
print(type(blk).__name__, blk.__dict__.keys())
st=blk.state if hasattr(blk,'state') else None
print(type(st)); 
if isinstance(st,dict): 
    for k,v in st.items(): print(k, type(v), (v if not isinstance(v,(list,dict)) else len(v)))
import pickle as P
globals()['blk']=blk
import code
seg=st['segments'][0]
print(type(seg).__name__, seg.state.keys() if isinstance(seg.state,dict) else seg.state)
EOF
python -i probe2.py <<'EOF' 2>&1 | tail -60
s=seg.state
for k,v in s.items(): print(k, type(v).__name__, len(v) if hasattr(v,'__len__') else v)
ann=st['annotations']
for k,v in ann.items(): print('ANN',k, type(v).__name__, str(v)[:300])
EOF
```

```
5.2372400760650635 0.268204
Block dict_keys(['state'])
<class 'dict'>
annotations <class 'dict'> 15
name <class 'str'> 190130
description <class 'NoneType'> None
file_origin <class 'NoneType'> None
segments <class 'list'> 1
channel_indexes <class 'list'> 32
file_datetime <class 'NoneType'> None
rec_datetime <class 'NoneType'> None
index <class 'NoneType'> None
regionsofinterest <class 'list'> 0
Segment dict_keys(['annotations', 'name', 'description', 'file_origin', 'block', 'analogsignals', 'epochs', 'events', 'irregularlysampledsignals', 'spiketrains', 'imagesequences', 'file_datetime', 'rec_datetime', 'index'])
>>> >>> ...   File "<stdin>", line 2
    ann=st['annotations']
    ^^^
SyntaxError: invalid syntax
>>> ... 
Traceback (most recent call last):
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && cat > explore.py <<'EOF'
exec(open('probe2.py').read().split("print(type(blk)")[0])
st=blk.state; seg=st['segments'][0].state
for k,v in seg.items(): print('SEG',k, type(v).__name__, len(v) if hasattr(v,'__len__') else v)
for k,v in st['annotations'].items(): print('ANN',k, type(v).__name__, str(v)[:600])
for kind in ['events','epochs','irregularlysampledsignals','analogsignals']:
    for r in seg[kind]:
        a=r.args
        print(kind, r.kind, [ (type(x).__name__, getattr(x,'shape',None) if hasattr(x,'shape') else (x if not isinstance(x,(dict,list)) else str(x)[:200])) for x in a[1:]])
sp=seg['spiketrains'][0]
print('SPK', [ (type(x).__name__, getattr(x,'shape',None) if hasattr(x,'shape') else (x if not isinstance(x,(dict,list)) else str(x)[:1500])) for x in sp.args[1:]])
print(len(seg['spiketrains']))
EOF
python explore.py 2>&1 | cut -c1-1500
```

```
<persisted-output>
Output too large (41.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b2b928da-dacb-439c-b798-10e180e71ef4/tool-results/b9oyi8w3a.txt

Preview (first 2KB):
5.1110405921936035 0.227736
SEG annotations dict 0
SEG name NoneType None
SEG description NoneType None
SEG file_origin NoneType None
SEG block NoneType None
SEG analogsignals list 0
SEG epochs list 1
SEG events list 80
SEG irregularlysampledsignals list 4
SEG spiketrains list 5
SEG imagesequences list 0
SEG file_datetime NoneType None
SEG rec_datetime NoneType None
SEG index NoneType None
ANN date date 2021-05-17
[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
cut -c1-700 /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b2b928da-dacb-439c-b798-10e180e71ef4/tool-results/b9oyi8w3a.txt | sed -n 16,200p
```

```
<persisted-output>
Output too large (40.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b2b928da-dacb-439c-b798-10e180e71ef4/tool-results/bwe0h5he3.txt

Preview (first 2KB):
ANN date date 2021-05-17
ANN dataset_version str 4 (goodest units)
ANN sessionpaths dict {'animal_id': 'rat-14', 'neoname': '190130', 'session_id': 'rat-14-190130', 'recordingdate': '2019-01-30', 'preprocess_version': '4 (goodest units)', 'recording_path': 'D:\\hbp-data-002061\\data-raw\\rat-14\\exp-300119\\\\ephys', 'video_path': 'D:\\hbp-data-002061\\data-raw\\rat-14\\exp-300119\\\\video\\', 'behaviour_rawpath': 'D:\\hbp-data-002061\\data-raw\\rat-14\\exp-300119\\\\behaviour\\', 'behaviourfile_raw': 'D:\\hbp-data-002061\\data-raw\\rat-14\\exp-300119\\behaviour\\002061_R_ViTa_rat-14_Behaviour_3001.mat', 'events_file': 'D:\\hbp-data-002061\\data-raw\\rat-14\\exp-300119\\\\ephys\\m
ANN preprocess_version_prepare str 4 (goodest units)
ANN events_of_interest_source dict {'trial_start': {'trigger': 'door', 'state': 'open', 'condition': None, 'description': 'A trial starts when the door opens'}, 'trial_end': {'trigger': 'door', 'state': 'open', 'condition': None, 'description': 'The trial end is the trial start of the next trial'}, 'video_trigger': {'trigger': 'video', 'state': 'onset', 'between': ['trial_start', 'trial_end'], 'which': 'first', 'description': 'The upslope of the video trigger pulse'}, 'visual_start': {'trigger': 'led_2', 'state': 'on', 'between': ['trial_start', 'trial_end'], 'which': 'first', 'description': 'Light onset after trial_start'}, 'v
ANN events_of_interest list ['trial_start', 'trial_end', 'video_trigger', 'visual_start', 'visual_end', 'tactile_start', 'tactile_end', 'left_poke', 'right_poke', 'poke', ['retraction']]
ANN unit_criteria dict {'sq_isiv': [0.1, '<='], 'sq_iso_dist': [10, '>=']}
ANN unit_classification_thresholds dict {'excitatory': {'peak_to_valley': [array(0.4) * ms, '>='], 'waveform_amplitude': [50,
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && python explore.py > ex.txt 2>&1; awk '{print substr($0,1,400)}' ex.txt | sed -n 24,130p
```

```
<persisted-output>
Output too large (31KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b2b928da-dacb-439c-b798-10e180e71ef4/tool-results/bcq17y4fc.txt

Preview (first 2KB):
ANN n_objects int 2
ANN n_blocks int 1
ANN preprocess_version_finish str stopped_keeping_track_of_it
ANN lfpframe dict {'lfp_rat-14-190130_Barrel1_1': {'amplitude_50hz': np.float64(406714.13482803444), 'correlation_coefficient': np.float64(0.6253457780249102), 'variance': np.float64(0.012389593757689), 'deviation': np.float64(283.0369873046875), 'amplitude': np.float64(0.986350953578949), 'channelname': 'CSC_Barrel1_1', 'channel_idx': np.float64(0.0), 'tetrode': 'Barrel1', 'channel': '1', 'LowCut
ANN unit_metanames list ['cluster_id', 'cluster_group', 'group_id', 'tetrode', 'unitid', 'id_in_kwik', 'num_spikes', 'firing_rate', 'presence_ratio', 'isi_violation', 'amplitude_cutoff', 'snr', 'max_drift', 'cumulative_drift', 'isolation_distance', 'l_ratio', 'd_prime', 'nn_hit_rate', 'nn_miss_rate', 'peak_to_valley', 'halfwidth', 'peak_trough_ratio', 'repolarization_slope', 'recovery_slope', 'wav
ANN eventnames list ['trial_start', 'trial_end', 'sample_start', 'sample_end', 'video_trigger', 'visual_start', 'visual_end', 'tactile_start', 'tactile_end', 'left_poke', 'right_poke', 'poke', 'trial_meta', 'retraction', 'touch', 'touch_L', 'touch_R']
ANN trial_metanames list ['modality', 'correct', 'object', 'choice', 'block_nr', 'matfilename', 'has_nosetracking', 'n_frames_nosetracking', 'has_whiskertracking', 'n_frames_whiskertracking']
events _new_event [('ndarray', (1,)), ('ndarray', (1,)), ('Quantity', ()), ('str', "b'Starting Recording'"), ('str', 'D:\\hbp-data-002061\\data-raw\\rat-14\\exp-300119\\\\ephys\\misc\\Events.nev'), ('NoneType', None), ('AD', '{}'), ('dict', "{'id': np.str_('Events'), 'valid': True}"), ('Segment', <__main__.Segment object at 0x778bbed72710>)]
...
</persisted-output>
Shell cwd was reset to
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b2b928da-dacb-439c-b798-10e180e71ef4/tool-results/bcq17y4fc.txt"
}
```

```
1	ANN n_objects int 2
2	ANN n_blocks int 1
3	ANN preprocess_version_finish str stopped_keeping_track_of_it
4	ANN lfpframe dict {'lfp_rat-14-190130_Barrel1_1': {'amplitude_50hz': np.float64(406714.13482803444), 'correlation_coefficient': np.float64(0.6253457780249102), 'variance': np.float64(0.012389593757689), 'deviation': np.float64(283.0369873046875), 'amplitude': np.float64(0.986350953578949), 'channelname': 'CSC_Barrel1_1', 'channel_idx': np.float64(0.0), 'tetrode': 'Barrel1', 'channel': '1', 'LowCut
5	ANN unit_metanames list ['cluster_id', 'cluster_group', 'group_id', 'tetrode', 'unitid', 'id_in_kwik', 'num_spikes', 'firing_rate', 'presence_ratio', 'isi_violation', 'amplitude_cutoff', 'snr', 'max_drift', 'cumulative_drift', 'isolation_distance', 'l_ratio', 'd_prime', 'nn_hit_rate', 'nn_miss_rate', 'peak_to_valley', 'halfwidth', 'peak_trough_ratio', 'repolarization_slope', 'recovery_slope', 'wav
6	ANN eventnames list ['trial_start', 'trial_end', 'sample_start', 'sample_end', 'video_trigger', 'visual_start', 'visual_end', 'tactile_start', 'tactile_end', 'left_poke', 'right_poke', 'poke', 'trial_meta', 'retraction', 'touch', 'touch_L', 'touch_R']
7	ANN trial_metanames list ['modality', 'correct', 'object', 'choice', 'block_nr', 'matfilename', 'has_nosetracking', 'n_frames_nosetracking', 'has_whiskertracking', 'n_frames_whiskertracking']
8	events _new_event [('ndarray', (1,)), ('ndarray', (1,)), ('Quantity', ()), ('str', "b'Starting Recording'"), ('str', 'D:\\hbp-data-002061\\data-raw\\rat-14\\exp-300119\\\\ephys\\misc\\Events.nev'), ('NoneType', None), ('AD', '{}'), ('dict', "{'id': np.str_('Events'), 'valid': True}"), ('Segment', <__main__.Segment object at 0x778bbed72710>)]
9	events _new_event [('ndarray', (1,)), ('ndarray', (1,)), ('Quantity', ()), ('str', "b'Stopping Recording'"), ('str', 'D:\\hbp-data-002061\\data-raw\\rat-14\\exp-300119\\\\ephys\\misc\\Events.nev'), ('NoneType', None), ('AD', '{}'), ('dict', "{'id': np.str_('Events'), 'valid': True}"), ('Seg
[... 86 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && cat > ex2.py <<'EOF'
exec(open('probe2.py').read().split("print(type(blk)")[0])
import numpy as np
st=blk.state; seg=st['segments'][0].state
for sp in seg['spiketrains']:
    a=sp.args
    print({k:(v if np.ndim(v)==0 else ('arr',np.shape(v))) for k,v in a[14].items()})
    print('t_stop',a[2],'units',a[3],'tstart',a[7], 'arr', a[1][:5], 'aa',a[13].keys() if a[13] else None)
ev={r.args[4]:r for r in seg['events']}
tm=ev['trial_meta'].args
print(tm[1][:5], tm[2][:5])
for k,v in tm[7].items(): print(k, v[:12])
for n in ['sample_start','retraction','poke','visual_start','tactile_start','left_poke','right_poke','touch','trial_start']:
    r=ev[n].args; print(n, r[1][:4], r[2][:4], r[3], r[8])
r=ev['touch'].args; print({k:(v[:5] if hasattr(v,'__len__') else v) for k,v in r[8].items()})
print(seg['epochs'][0].args[1][:3])
isig=seg['irregularlysampledsignals'][1].args
print(isig[1][:3], isig[3], {k:(np.shape(v), str(v)[:300]) for k,v in isig[11].items()})
EOF
python ex2.py 2>&1 | cut -c1-2500
```

```
5.218324422836304 0.257936
{'cluster_id': np.int64(9), 'cluster_group': 'good', 'group_id': 0, 'tetrode': 'Visual1', 'unitid': 'uid_1901300000', 'id_in_kwik': np.float64(9.0), 'num_spikes': np.float64(23561.0), 'firing_rate': np.float64(3.1887865585087725), 'presence_ratio': np.float64(1.0), 'isi_violation': np.float64(0.013521356223834807), 'amplitude_cutoff': np.float64(0.0008626053329637394), 'snr': np.float64(4.794815217391305), 'max_drift': np.float64(0.0), 'cumulative_drift': np.float64(0.0), 'isolation_distance': np.float64(10.662645926811082), 'l_ratio': np.float64(1.5473817723838068), 'd_prime': np.float64(0.6774256464957357), 'nn_hit_rate': np.float64(0.3088888888888889), 'nn_miss_rate': np.float64(0.061107173793212066), 'peak_to_valley': np.float64(0.0003203125), 'halfwidth': np.float64(0.0001640625), 'peak_trough_ratio': np.float64(-0.3349519979384746), 'repolarization_slope': np.float64(1070262.0658441198), 'recovery_slope': np.float64(-57373.21476227712), 'waveform_mean': ('arr', (1, 4, 192)), 'waveform_std': ('arr', (4, 192)), 'template': ('arr', (1, 1, 4, 192)), 'area': 'no_data', 'recording_group': 'VIS', 'sq_iso_dist': np.float64(17.691486358642603), 'sq_isiv': np.float64(0.0466873222698527), 'sq_cr': np.float64(0.37651203259623994), 'sq_isigood': np.int64(1), 'good_unit': True, 'excluding_criteria': ('arr', (0,)), 'waveform_amplitude': np.float64(165.13), 'celltype': 'inhibitory', 'tetrode_area': 'VIS', 'is_artefact': False, 'artefact_cause': ''}
t_stop 7388.704 s units 1.0 s tstart 0.0 s arr [0.43896875 1.8103125  3.2845625  3.505875   4.3994375 ] aa None
{'cluster_id': np.int64(23), 'cluster_group': 'good', 'group_id': 0, 'tetrode': 'Visual1', 'unitid': 'uid_1901300001', 'id_in_kwik': np.float64(23.0), 'num_spikes': np.float64(3251.0), 'firing_rate': np.float64(0.439995972230042), 'presence_ratio': np.float64(1.0), 'isi_violation': np.float64(0.0), 'amplitude_cutoff': np.float64(0.09705385038919499), 'snr': np.float64(9.179065217391305), 'max_dr
[... 57 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p entries/fiorilli-2024 && cat > entries/fiorilli-2024/vita.py <<'EOF'
"""Loading and measures for Fiorilli et al. (2024) on EBRAINS dataset 10.25493/AM91-2D (v1).

The dataset holds one pickled neo 0.8 Block per session (``neo_<session>.pkl``). Current neo
cannot unpickle neo 0.8 objects, so :func:`load_session` uses an unpickler that replaces every
neo class with a plain record and keeps the arrays, then reduces the block to what the analyses
use: the spike trains with their annotations, the trial table, the event times, the noise epochs
and the frame times of the whisker tracking. Files are streamed from the archive into memory
(fsspec); nothing is written to disk.

Where each parameter comes from is said where it is defined.
"""
import io
import pickle
import zlib

import fsspec
import numpy as np
import pandas as pd

KG_ID = "d406a98c-ae5c-4fb3-9f0c-4cf4de9b1094"
# The data proxy's /public/datasets/<kg_id> route answered 504 for every dataset during this
# attempt (2026-12-16); its bucket route serves the same objects anonymously (same names and
# ETags as the archive's listing), and is used here.
BASE = f"https://data-proxy.ebrains.eu/api/v1/buckets/d-{KG_ID}/hbp-data-002061"
VERSION = "v1"  # the only published version, DOI 10.25493/AM91-2D

AREAS = ["S1BF", "V2L", "PER", "HPC"]
# Area names in the files (tetrode_area) mapped to the paper's.
AREA_MAP = {"BR": "S1BF", "VIS": "V2L", "PER": "PER", "HPC": "HPC"}


def url(path):
    return f"{BASE}/{path}"


def list_files():
    import json
    import urllib.request
    with urllib.request.urlopen(f"https://data-proxy.ebrains.eu/api/v1/buckets/d-{KG_ID}?limit=500") as r:
        return json.load(r)["objects"]


def sessions():
    return pd.read_csv(url("data/sessions_df.csv"), index_col=0)


class _Obj:
    def __init__(self, *a, **k):
        self.args = a

    def __setstate__(self, st):
        self.state = st


class _Rec:
    def __init__(self, kind, args):
        self.kind = kind
        self.args = args

    def __setstate__(self, st):
        self.state = st


class _AD(dict):
    def __setstate__(self, st):
        self.state = st


class _Unpickler(pickle.Unpickler):
    def find_class(self, mod, name):
        if mod.startswith("neo"):
            if name.startswith("_new_"):
                return lambda *a: _Rec(name, a)
            if name == "ArrayDict":
                return _AD
            return type(name, (_Obj,), {})
        return super().find_class(mod, name)


def _mag(q):
    return np.asarray(getattr(q, "magnitude", q), dtype=float)


def load_session(sid):
    """Stream neo_<sid>.pkl and reduce it to plain arrays and tables.

    Argument order of the neo 0.8 reconstructors: _new_event(cls, times, labels, units, name,
    file_origin, description, array_annotations, annotations, segment); _new_spiketrain(cls,
    signal, t_stop, units, dtype, copy, sampling_rate, t_start, waveforms, left_sweep, name,
    file_origin, description, array_annotations, annotations, ...); _new_epoch(cls, times,
    durations, labels, units, name, ...); _new_IrregularlySampledSignal(cls, times, signal,
    units, time_units, dtype, copy, name, ...)."""
    with fsspec.open(url(f"data/neo_{sid}.pkl"), "rb", block_size=2**24) as f:
        raw = f.read()
    blk = _Unpickler(io.BytesIO(raw)).load()
    del raw
    ann = blk.state["annotations"]
    seg = blk.state["segments"][0].state
    out = {"sid": sid, "rat": sid.split("_")[0], "block_annotations": {
        k: ann[k] for k in ("dataset_version", "unit_criteria", "eventnames", "trial_metanames") if k in ann}}
    # units
    units = []
    for sp in seg["spiketrains"]:
        a = sp.args
        d = {k: v for k, v in a[14].items() if np.ndim(v) == 0}
        d["t_stop"] = float(_mag(a[2]))
        d["t_start"] = float(_mag(a[7]))
        d["spike_units"] = str(getattr(a[3], "dimensionality", a[3]))
        d["spikes"] = np.asarray(a[1], dtype=float) * float(_mag(a[3]))
        units.append(d)
    out["units"] = units
    # events
    ev, raw_ev = {}, []
    for r in seg["events"]:
        a = r.args
        name = a[4]
        ann_e = a[8] or {}
        if ann_e.get("type") in ("meta", "tracker", "align") or name in ("trial_meta", "touch", "touch_L", "touch_R"):
            ev[name] = (np.asarray(a[1], dtype=float) * float(_mag(a[3])), np.asarray(a[2]).astype(str), a[7], a[8])
        else:
            raw_ev.append({"name": name, "times": np.asarray(a[1], dtype=float) * float(_mag(a[3])),
                           **{k: ann_e.get(k) for k in ("hex", "valid", "state", "port")}})
    out["raw_events"] = raw_ev
    tm_t, tm_l, tm_aa, _ = ev["trial_meta"]
    trials = pd.DataFrame({k: np.asarray(v) for k, v in dict(tm_aa).items()
                           if np.ndim(v) == 1 and len(v) == len(tm_l)}, index=tm_l)
    trials["trial_meta_time"] = tm_t
    for name, (t, lab, _, _) in ev.items():
        if name in ("trial_meta", "touch", "touch_L", "touch_R") or name.endswith("_align"):
            continue
        s = pd.Series(t, index=lab)
        s = s[~s.index.duplicated(keep="first")]
        trials[name] = s.reindex(trials.index).to_numpy()
        trials[name + "_n"] = pd.Series(lab).value_counts().reindex(trials.index).fillna(0).to_numpy()
    out["trials"] = trials
    out["touch"] = {n: (ev[n][0], ev[n][1]) for n in ("touch", "touch_L", "touch_R") if n in ev}
    out["touch_desc"] = ev["touch"][2] if "touch" in ev else None
    # noise epochs
    out["noise_epochs"] = None
    for r in seg["epochs"]:
        if r.args[5] == "noise_epochs":
            t = _mag(r.args[1])
            out["noise_epochs"] = np.c_[t, t + _mag(r.args[2])]
    # video frame times of the whisker tracking
    for r in seg["irregularlysampledsignals"]:
        if r.args[7] == "whisker_angles":
            out["frame_times"] = _mag(r.args[1]) * 1.0
            out["frame_trial"] = np.asarray(r.args[12]["trial_id"]).astype(str)
    return out


def seed(paper_claim):
    """The protocol's seed for a claim: zlib.crc32(b"<paper key>/<claim id>")."""
    return zlib.crc32(paper_claim.encode())
EOF
cd $TMPDIR && . venv/bin/activate && cat > survey.py <<'EOF'
import sys, time, pickle, resource
sys.path.insert(0,'entries/fiorilli-2024')
import vita, pandas as pd, numpy as np
S=vita.sessions()
data={}
for sid in S.index:
    t=time.time(); d=vita.load_session(sid); data[sid]=d
    u=pd.DataFrame([{k:v for k,v in x.items() if k!='spikes'} for x in d['units']])
    print(sid, round(time.time()-t,1), len(u), u.tetrode_area.value_counts().to_dict(), u.area.value_counts().to_dict(), 'good',int(u.good_unit.sum()), 'trials',len(d['trials']), d['trials'].modality.value_counts().to_dict(), resource.getrusage(resource.RUSAGE_SELF).ru_maxrss//1000, flush=True)
pickle.dump(data, open('cache.pkl','wb'))
EOF
date -u; python survey.py 2>&1 | tail -30; date -u
```

```
Wed Dec 16 06:09:14 UTC 2026
Traceback (most recent call last):
  File "/tmp/claude-1001/survey.py", line 7, in <module>
    t=time.time(); d=vita.load_session(sid); data[sid]=d
                     ~~~~~~~~~~~~~~~~~^^^^^
  File "entries/fiorilli-2024/vita.py", line 148, in load_session
    out["frame_trial"] = np.asarray(r.args[12]["trial_id"]).astype(str)
                                    ~~~~~~~~~~^^^^^^^^^^^^
TypeError: 'NoneType' object is not subscriptable
Wed Dec 16 06:09:22 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd entries/fiorilli-2024 && sed -i 's/r.args\[12\]\["trial_id"\]/r.args[11]["trial_id"]/' vita.py && cd $TMPDIR && . venv/bin/activate && python survey.py 2>&1 | tail -30; date -u
```

```
rat-14_190130 4.2 5 {'VIS': 5} {'no_data': 3, 'VIS': 2} good 2 trials 107 {'V': 39, 'T': 34, 'M': 24, 'P': 9, 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxx': 1} 270
rat-14_190131 9.1 49 {'PRH': 26, 'BR': 8, 'HPC': 8, 'VIS': 7} {'PRH': 19, 'no_data': 18, 'BR': 5, 'HPC': 4, 'VIS': 3} good 9 trials 112 {'T': 53, 'V': 25, 'M': 22, 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxx': 6, 'P': 6} 889
rat-14_190202 6.6 34 {'BR': 14, 'PRH': 8, 'VIS': 8, 'HPC': 4} {'no_data': 11, 'BR': 11, 'VIS': 6, 'PRH': 4, 'HPC': 2} good 16 trials 110 {'T': 40, 'M': 32, 'V': 28, 'P': 10} 1010
rat-14_190204 5.3 52 {'BR': 26, 'PRH': 17, 'VIS': 6, 'HPC': 3} {'BR': 22, 'no_data': 15, 'PRH': 12, 'VIS': 3} good 19 trials 81 {'T': 27, 'V': 25, 'M': 24, 'P': 3, 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxx': 2} 1093
rat-14_190205 4.4 43 {'PRH': 19, 'BR': 10, 'VIS': 8, 'HPC': 6} {'no_data': 19, 'PRH': 12, 'BR': 7, 'HPC': 3, 'VIS': 2} good 11 trials 85 {'T': 30, 'M': 29, 'V': 21, 'P': 4, 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxx': 1} 1193
rat-14_190206 6.0 40 {'BR': 12, 'PRH': 12, 'VIS': 10, 'HPC': 6} {'no_data': 23, 'BR': 6, 'PRH': 6, 'VIS': 4, 'HPC': 1} good 5 trials 97 {'V': 44, 'T': 27, 'M': 21, 'P': 5} 1239
rat-14_190207 8.4 29 {'HPC': 13, 'PRH': 10, 'VIS': 4, 'BR': 2} {'no_data': 19, 'HPC': 6, 'PRH': 4} good 6 trials 75 {'M': 25, 'T': 22, 'V': 18, 'P': 9, 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxx': 1} 1361
Traceback (most recent call last):
  File "/tmp/claude-1001/survey.py", line 9, in <module>
    print(sid, round(time.time()-t,1), len(u), u.tetrode_area.value_counts().to_dict(), u.area.value_counts().to_dict(), 'good',int(u.good_unit.sum()), 'trials',len(d['trials']), d['trials'].modality.value_counts().to_dict(), resource.getrusage(resource.RUSAGE_SELF).ru_maxrss//1000, flush=True)
                                               ^^^^^^^^^^^^^^
  File "/tmp/claude-1001/venv/lib/python3.13/site-packages/pandas/core/generic.py", line 6434, in __getattr__
    return object.__getattribute__(self, name)
           ~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^
AttributeEr
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && sed -i "s/u.tetrode_area.value_counts().to_dict(), u.area.value_counts().to_dict(), 'good',int(u.good_unit.sum())/(u.tetrode_area.value_counts().to_dict() if 'tetrode_area' in u else list(u.columns)), (u.area.value_counts().to_dict() if 'area' in u else None), 'good',(int(u.good_unit.sum()) if 'good_unit' in u else None)/" survey.py && python survey.py 2>&1 | tail -30; date -u
```

```
rat-14_190130 4.6 5 {'VIS': 5} {'no_data': 3, 'VIS': 2} good 2 trials 107 {'V': 39, 'T': 34, 'M': 24, 'P': 9, 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxx': 1} 269
rat-14_190131 8.4 49 {'PRH': 26, 'BR': 8, 'HPC': 8, 'VIS': 7} {'PRH': 19, 'no_data': 18, 'BR': 5, 'HPC': 4, 'VIS': 3} good 9 trials 112 {'T': 53, 'V': 25, 'M': 22, 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxx': 6, 'P': 6} 941
rat-14_190202 7.3 34 {'BR': 14, 'PRH': 8, 'VIS': 8, 'HPC': 4} {'no_data': 11, 'BR': 11, 'VIS': 6, 'PRH': 4, 'HPC': 2} good 16 trials 110 {'T': 40, 'M': 32, 'V': 28, 'P': 10} 941
rat-14_190204 4.6 52 {'BR': 26, 'PRH': 17, 'VIS': 6, 'HPC': 3} {'BR': 22, 'no_data': 15, 'PRH': 12, 'VIS': 3} good 19 trials 81 {'T': 27, 'V': 25, 'M': 24, 'P': 3, 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxx': 2} 1072
rat-14_190205 4.9 43 {'PRH': 19, 'BR': 10, 'VIS': 8, 'HPC': 6} {'no_data': 19, 'PRH': 12, 'BR': 7, 'HPC': 3, 'VIS': 2} good 11 trials 85 {'T': 30, 'M': 29, 'V': 21, 'P': 4, 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxx': 1} 1188
rat-14_190206 4.6 40 {'BR': 12, 'PRH': 12, 'VIS': 10, 'HPC': 6} {'no_data': 23, 'BR': 6, 'PRH': 6, 'VIS': 4, 'HPC': 1} good 5 trials 97 {'V': 44, 'T': 27, 'M': 21, 'P': 5} 1238
rat-14_190207 6.6 29 {'HPC': 13, 'PRH': 10, 'VIS': 4, 'BR': 2} {'no_data': 19, 'HPC': 6, 'PRH': 4} good 6 trials 75 {'M': 25, 'T': 22, 'V': 18, 'P': 9, 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxx': 1} 1399
rat-16_181012 6.4 86 ['cluster_id', 'cluster_group', 'group_id', 'tetrode', 'unitid', 'id_in_kwik', 'num_spikes', 'firing_rate', 'presence_ratio', 'isi_violation', 'amplitude_cutoff', 'snr', 'max_drift', 'cumulative_drift', 'silhouette_score', 'isolation_distance', 'l_ratio', 'd_prime', 'nn_hit_rate', 'nn_miss_rate', 'peak_to_valley', 'halfwidth', 'peak_trough_ratio', 'repolarization_slope', 'recovery_slope', 'tet_ann', 'area', 'recording_group', 'sq_iso_dist', 'sq_isiv', 'sq_cr', 'sq_isigood', 'good_unit', 'waveform_amplitude', 'celltype', 'is_artefact', 'artefact_cause', 't_stop', 't_start', 'spike_units'] {'BR': 26, 'V2': 18, 'CA1': 13, 'PR': 7, 'CA1 Vent
[... 24 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/fiorilli-2024 && python - <<'EOF'
p='vita.py'; s=open(p).read()
s=s.replace('ev[name] = (np.asarray(a[1], dtype=float) * float(_mag(a[3])), np.asarray(a[2]).astype(str), a[7], a[8])',
 'ev[name] = (np.asarray(a[1], dtype=float) * float(_mag(a[3])), np.asarray(a[2]).astype(str),\n                        dict(a[7] or {}), a[8], a[6])')
s=s.replace('tm_t, tm_l, tm_aa, _ = ev["trial_meta"]','tm_t, tm_l, tm_aa, _, _ = ev["trial_meta"]')
s=s.replace('for name, (t, lab, _, _) in ev.items():','for name, (t, lab, _, _, _) in ev.items():')
s=s.replace('out["touch_desc"] = ev["touch"][2] if "touch" in ev else None','out["touch_desc"] = ev["touch"][4] if "touch" in ev else None')
s=s.replace('for k, v in dict(tm_aa).items()','for k, v in tm_aa.items()')
open(p,'w').write(s)
EOF
grep -n "Table S1\|Supplementary Table" -A30 paper/*.txt | head -60; ls paper
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  ls paper; wc -l paper/*.txt; grep -n -i "table s1\|supplementary table\|Rat 1\|rat-27\|rat 27" paper/*.txt | cut -c1-300
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  sed -n 300,371p paper/10.1093-cercor-bhae002.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && cat > survey.py <<'EOF'
import sys, time, pickle
sys.path.insert(0,'entries/fiorilli-2024')
import vita, pandas as pd, numpy as np
S=vita.sessions()
data={sid: vita.load_session(sid) for sid in S.index}
pickle.dump(data, open('cache.pkl','wb'))
EOF
python survey.py && ls -la cache.pkl && python - <<'EOF'
import pickle, pandas as pd
data=pickle.load(open('cache.pkl','rb'))
rows=[]
for sid,d in data.items():
    for u in d['units']:
        rows.append({k:v for k,v in u.items() if k!='spikes'}|{'sid':sid,'rat':d['rat'],'nsp':len(u['spikes'])})
U=pd.DataFrame(rows)
U['ta']=U.get('tetrode_area').fillna('-')
print(pd.crosstab([U.rat,U.ta],U.area.fillna('-')).to_string())
print(U.groupby(['rat','ta']).tetrode.unique().to_string())
U.drop(columns=[]).to_pickle('units.pkl')
EOF
```

```
-rw-r--r-- 1 runner runner 612888304 Dec 16 06:16 cache.pkl
area           BR  CA1  CA1 Ventral  CA3  DG  HC_DV  HPC  LEC  MTPa  PR  PRH  TEA   V2  VIS  no_data  unkown
rat    ta                                                                                                   
rat-14 BR      51    0            0    0   0      0    0    0     0   0    0    0    0    0       21       0
       HPC      0    0            0    0   0      0   16    0     0   0    0    0    0    0       24       0
       PRH      0    0            0    0   0      0    0    0     0   0   57    0    0    0       35       0
       VIS      0    0            0    0   0      0    0    0     0   0    0    0    0   20       28       0
rat-16 -       77   73           18   73  34      6    0   10     5  83    0    9  108    0        0       0
rat-26 BR       2    0            0    0   0      0    0    0     0   0    0    0    0    0       11       0
       HPC      0    0            0    0   0      0    4    0     0   0    0    0    0    0        6       0
       PRH      0    0            0    0   0      0    0    0     0   0   67    0    0    0       29       0
       VIS      0    0            0    0   0      0    0    0     0   0    0    0    0   40       18       0
rat-27 BR       5    0            0    0   0      0    0    0     0   0    0    0    0    0       10       0
       VIS      0    0            0    0   0      0    0    0     0   0    0    0    0   23        3       0
       unkown   0    0            0    0   0      0    0    0     0   0    0    0    0    0       42     205
rat     ta    
rat-14  BR        [Barrel4, Barrel5, Barrel6, Barrel2, Barrel8, ...
        HPC              [Hpc1, Hpc3, Hpc4, Hpc6, Hpc2, Hpc5, Hpc7]
        PRH       [Peri1, Peri3, Peri4, Peri5, Peri6, Peri7, Per...
        VIS       [Visual1, Visual4, Visual6, Visual7, Visual8, ...
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && python - <<'EOF'
import pandas as pd, re
U=pd.read_pickle('units.pkl')
U['tprefix']=U.tetrode.str.replace(r'\d+$','',regex=True)
print(pd.crosstab([U.rat,U.tprefix],U.ta).to_string())
r16=U[U.rat=='rat-16']; print(pd.crosstab(r16.tprefix,r16.area).to_string())
print(U.columns.tolist())
EOF
```

```
ta                -  BR  HPC  PRH  VIS  unkown
rat    tprefix                                
rat-14 Barrel     0  72    0    0    0       0
       Hpc        0   0   40    0    0       0
       Peri       0   0    0   92    0       0
       Visual     0   0    0    0   48       0
rat-16 Barrel    77   0    0    0    0       0
       Hpc      185   0    0    0    0       0
       Peri     120   0    0    0    0       0
       Visual   114   0    0    0    0       0
rat-26 Barrel     0  13    0    0    0       0
       Hpc        0   0   10    0    0       0
       Peri       0   0    0   96    0       0
       Visual     0   0    0    0   58       0
rat-27 Barrel     0  15    0    0    0       0
       Hipc       0   0    0    0    0      31
       Visual     0   0    0    0   26       0
       per        0   0    0    0    0     129
       peri       0   0    0    0    0      77
       vis        0   0    0    0    0      10
[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && python - <<'EOF'
import pickle, pandas as pd, numpy as np
data=pickle.load(open('cache.pkl','rb'))
d=data['rat-16_181012']; T=d['trials']; print(T.columns.tolist()); print(T.head(3).T.to_string()[:3000])
rows=[]
for sid,d in data.items():
    T=d['trials']; T=T[T.modality.isin(['V','T','M','P'])]
    for m,g in T.groupby('modality'):
        rows.append(dict(sid=sid,m=m,n=len(g),acc=g.correct.astype(float).mean(),vis=g.visual_start.notna().mean(),tac=g.tactile_start.notna().mean(),ss=g.sample_start.notna().mean(),ret=g.retraction.notna().mean(),poke=g.poke.notna().mean(), ntouch=g.get('tactile_start_n',pd.Series(0)).mean()))
R=pd.DataFrame(rows); print(R.groupby('m').mean(numeric_only=True)); 
print(pd.crosstab(T.object, [T.choice, T.correct]))
print(d['raw_events'][:0]); print(sorted(set((e['name'],e['state'],e['valid']) for e in data['rat-16_181012']['raw_events']))) 
EOF
```

```
['modality', 'correct', 'object', 'choice', 'video_n_pre', 'video_n_post', 'videoname', 'block_nr', 'matfilename', 'has_nosetracking', 'n_frames_nosetracking', 'has_whiskertracking', 'n_frames_whiskertracking', 'trial_meta_time', 'trial_start', 'trial_start_n', 'trial_end', 'trial_end_n', 'video_trigger', 'video_trigger_n', 'visual_start', 'visual_start_n', 'visual_end', 'visual_end_n', 'left_poke', 'left_poke_n', 'right_poke', 'right_poke_n', 'poke', 'poke_n', 'tactile_start', 'tactile_start_n', 'tactile_end', 'tactile_end_n', 'retraction', 'retraction_n', 'sample_start', 'sample_start_n']
                          xxxxxxxxxxxxxxxxxxxxxxxxxxxxxx           tid_rat-16_181012_000           tid_rat-16_181012_001
modality                  xxxxxxxxxxxxxxxxxxxxxxxxxxxxxx                               M                               V
correct                                                0                               1                               0
object                                                 0                               1                              -1
choice                    xxxxxxxxxxxxxxxxxxxxxxxxxxxxxx                               R                               R
video_n_pre                                            0                            -442                            -442
video_n_post                                           0                             457                             457
videoname                 xxxxxxxxxxxxxxxxxxxxxxxxxxxxxx                       Acq_A_001                       Acq_A_002
block_nr                                               0                               0                               0
matfilename               xxxxxxxxxxxxxxxxxxxxxxxxxxxxxx  D:\hbp-data-002061\data-raw\ra  D:\hbp-data-002061\data-raw\ra
has_nosetracking                                   False                            True                            True
n_frames_nosetracking                                  0               
[... 27 more lines not kept]
```

**Agent calls Bash**

```bash
cat >> entries/fiorilli-2024/vita.py <<'EOF'


# ---------------------------------------------------------------------------------------------
# Areas and units
# ---------------------------------------------------------------------------------------------

def unit_area(u, rat):
    """The paper's area of a unit, from the files' labels.

    rat-14 and rat-26 carry `tetrode_area` (BR, VIS, PRH, HPC). rat-16 has no `tetrode_area` but an
    `area` per unit (BR, V2, PR, CA1, CA3, DG and areas outside the paper's four: CA1 Ventral,
    HC_DV, LEC, TEA, MTPa, which are left out). rat-27 has `tetrode_area` 'unkown' for most units;
    for those the tetrode name (Barrel, Visual/vis, per/peri, Hipc) is used, an assumption (the
    only label the files hold; see the notebook's finding). HPC is kept only for rat-14 and rat-16:
    the paper recorded HPC "In 2 of these animals" (Results, Behavioral results and multi-area
    electrophysiology, paragraph 2) and Table S1 gives 0 HPC units for two rats.
    Returns (area or None, subregion or None, source of the label)."""
    ta = u.get("tetrode_area")
    ar = u.get("area")
    tet = str(u.get("tetrode", ""))
    sub = None
    if ta in AREA_MAP:
        area, src = AREA_MAP[ta], "tetrode_area"
    elif ta is None and ar is not None:
        m = {"BR": "S1BF", "V2": "V2L", "PR": "PER", "CA1": "HPC", "CA3": "HPC", "DG": "HPC"}
        area, src = m.get(ar), "area"
        if ar in ("CA1", "CA3", "DG"):
            sub = ar
    else:
        low = tet.lower()
        area = ("S1BF" if low.startswith("barrel") else "V2L" if low.startswith(("visual", "vis"))
                else "PER" if low.startswith("per") else "HPC" if low.startswith(("hpc", "hipc")) else None)
        src = "tetrode name"
    if area == "HPC" and rat not in ("rat-14", "rat-16"):
        area = None
    return area, sub, src


def isi_violation_fraction(spikes, refractory=0.0012):
    """Fraction of inter-spike intervals shorter than the 1.2 ms refractory period
    (Methods, Surgical procedures and electrophysiology: "less than 0.5% of spikes in a 1.2 ms
    refractory period")."""
    if len(spikes) < 2:
        return np.nan
    return float(np.mean(np.diff(np.sort(spikes)) < refractory))


# ---------------------------------------------------------------------------------------------
# Firing rates
# ---------------------------------------------------------------------------------------------

DT = 0.01  # 10 ms step of the convolved rate (Methods: "sigma 100 ms, step 10 ms")
SIGMA = 0.1  # alpha kernel sigma (Methods)


def alpha_kernel(sigma=SIGMA, dt=DT):
    """Alpha kernel as defined in elephant (tau = sigma / sqrt(2), k(t) = t/tau^2 exp(-t/tau)),
    centred on its median as elephant's instantaneous_rate does by default. The paper names an
    alpha kernel with sigma 100 ms and step 10 ms (Methods); the centring is elephant's default,
    a standard choice."""
    tau = sigma / np.sqrt(2)
    t = np.arange(0, 10 * tau + dt, dt)
    k = t / tau**2 * np.exp(-t / tau)
    k = k / k.sum()
    med = np.searchsorted(np.cumsum(k), 0.5)
    return k, med


def rates_aligned(spikes, centers, t0, t1, dt=DT, pad=1.0):
    """Convolved firing rate (Hz) of one unit at times centers + [t0, t1) in steps of dt.
    Returns (n_trials, n_bins)."""
    k, med = alpha_kernel(dt=dt)
    nb = int(round((t1 - t0) / dt))
    npad = int(round(pad / dt))
    edges = np.arange(-npad, nb + npad + 1) * dt + t0
    out = np.empty((len(centers), nb))
    for i, c in enumerate(centers):
        lo, hi = np.searchsorted(spikes, [c + edges[0], c + edges[-1]])
        h, _ = np.histogram(spikes[lo:hi] - c, edges)
        r = np.convolve(h, k)[med: med + len(h)] / dt
        out[i] = r[npad: npad + nb]
    return out


def counts_in(spikes, starts, ends):
    """Spike counts in [starts, ends) per trial."""
    return np.searchsorted(spikes, ends) - np.searchsorted(spikes, starts)


def warped_rates(spikes, anchors, med, grid_rel, dt=DT):
    """Linearly time-warped rate. anchors: (n_trials, k) event times per trial (increasing);
    med: (k,) median times of the anchors relative to the first; grid_rel: times on the warped axis
    (relative to the first anchor). Each warped time is mapped to real time piecewise-linearly
    between anchors, and outside them shifted with the nearest anchor (Results, Tactile and visual
    stimulation, paragraph 1; Fig. 2c legend)."""
    lo = grid_rel.min() + min(0, (anchors[:, 0][:, None] - anchors).min()) - 1
    out = np.empty((len(anchors), len(grid_rel)))
    span0 = min(grid_rel.min(), 0) - 0.5
    span1 = max(grid_rel.max(), med[-1]) + 0.5
    for i, a in enumerate(anchors):
        rel = a - a[0]
        real = np.interp(grid_rel, med, rel, left=np.nan, right=np.nan)
        left = grid_rel < med[0]
        right = grid_rel > med[-1]
        real[left] = grid_rel[left] - med[0] + rel[0]
        real[right] = grid_rel[right] - med[-1] + rel[-1]
        t_lo, t_hi = real.min() - 1.0, real.max() + 1.0
        r = rates_aligned(spikes, [a[0]], t_lo, t_hi, dt=dt / 2)[0]
        tt = t_lo + (np.arange(len(r)) + 0.5) * dt / 2
        out[i] = np.interp(real, tt, r)
    return out


# ---------------------------------------------------------------------------------------------
# Statistics
# ---------------------------------------------------------------------------------------------

def ztest_prop(k, n, p0, bonf=1):
    """One-sided z-test of a proportion against p0 with the observed proportion in the standard
    error, as the claims file's header derives from Fig. 10g (Z = 3.285 for 18 of 23 against 0.5);
    p is the upper-tail p times the family size, uncapped, as the paper prints it."""
    from scipy.stats import norm
    p = k / n
    se = np.sqrt(p * (1 - p) / n) if 0 < p < 1 else np.sqrt(max(p0 * (1 - p0), 1e-12) / n)
    z = (p - p0) / se
    return z, norm.sf(z) * bonf


def auroc(x, y):
    """AUROC of x (positives) against y, from ranks (ties averaged)."""
    from scipy.stats import rankdata
    r = rankdata(np.r_[x, y])
    n1, n0 = len(x), len(y)
    return (r[:n1].sum() - n1 * (n1 + 1) / 2) / (n1 * n0)


def auroc_perm(vals, labels, n_perm, rng):
    """AUROC of vals[labels == 1] against vals[labels == 0], and its surrogate distribution from
    n_perm permutations of the labels. vals may be (n,) or (n, k) for k measures sharing labels.
    Returns (auc (k,), surrogates (n_perm, k))."""
    from scipy.stats import rankdata
    v = np.asarray(vals, float)
    if v.ndim == 1:
        v = v[:, None]
    r = rankdata(v, axis=0)
    lab = np.asarray(labels).astype(bool)
    n1, n0 = lab.sum(), (~lab).sum()
    auc = (r[lab].sum(0) - n1 * (n1 + 1) / 2) / (n1 * n0)
    P = np.array([rng.permutation(lab) for _ in range(n_perm)], dtype=float)
    sur = (P @ r - n1 * (n1 + 1) / 2) / (n1 * n0)
    return auc, sur


def poisson_glm_batch(X, Y, n_iter=30, ridge=1e-8):
    """Poisson GLM with log link, fitted by IRLS to every column of Y at once (one fit per time
    point, Methods, Generalized linear model). X: (n, p) with an intercept column; Y: (n, T)
    non-negative. Returns coefficients (T, p), Wald z (T, p) and deviance (T,). Columns with no
    activity get NaN."""
    n, p = X.shape
    T = Y.shape[1]
    ym = Y.mean(0)
    B = np.zeros((T, p))
    B[:, 0] = np.log(np.maximum(ym, 1e-3))
    for _ in range(n_iter):
        eta = np.clip(X @ B.T, -30, 30)
        mu = np.exp(eta)
        z = eta + (Y - mu) / mu
        XtWX = np.einsum("ip,it,iq->tpq", X, mu, X) + ridge * np.eye(p)
        XtWz = np.einsum("ip,it->tp", X, mu * z)
        Bn = np.linalg.solve(XtWX, XtWz[..., None])[..., 0]
        if np.nanmax(np.abs(Bn - B)) < 1e-6:
            B = Bn
            break
        B = Bn
    eta = np.clip(X @ B.T, -30, 30)
    mu = np.exp(eta)
    XtWX = np.einsum("ip,it,iq->tpq", X, mu, X) + ridge * np.eye(p)
    cov = np.linalg.inv(XtWX)
    se = np.sqrt(np.maximum(np.einsum("tpp->tp", cov), 1e-300))
    with np.errstate(divide="ignore", invalid="ignore"):
        dev = 2 * np.sum(np.where(Y > 0, Y * np.log(Y / mu), 0) - (Y - mu), axis=0)
    zw = B / se
    bad = ym <= 0
    B[bad], zw[bad], dev[bad] = np.nan, np.nan, np.nan
    return B, zw, dev


def glm_pvalues(X, Y, col, test="wald"):
    """p values over time of predictor `col`: (a) the Wald z of its coefficient, (b) the
    likelihood-ratio comparison of the full fit with a fit without it (the claims file's two
    readings of "a Z-statistic against a fit without that predictor"). Two-sided.
    Returns (coef (T,), z (T,), p (T,))."""
    from scipy.stats import norm, chi2
    B, zw, dev = poisson_glm_batch(X, Y)
    if test == "wald":
        return B[:, col], zw[:, col], 2 * norm.sf(np.abs(zw[:, col]))
    keep = [j for j in range(X.shape[1]) if j != col]
    _, _, dev0 = poisson_glm_batch(X[:, keep], Y)
    lr = np.maximum(dev0 - dev, 0)
    z = np.sign(B[:, col]) * np.sqrt(lr)
    return B[:, col], z, chi2.sf(lr, 1)


def bh(p, alpha=0.05):
    """Benjamini-Hochberg over a vector of p values (NaN ignored); returns the significant mask."""
    p = np.asarray(p, float)
    ok = ~np.isnan(p)
    out = np.zeros(len(p), bool)
    q = p[ok]
    if len(q) == 0:
        return out
    o = np.argsort(q)
    thr = alpha * np.arange(1, len(q) + 1) / len(q)
    below = q[o] <= thr
    if below.any():
        kmax = np.max(np.nonzero(below)[0])
        sig = np.zeros(len(q), bool)
        sig[o[: kmax + 1]] = True
        out[np.nonzero(ok)[0]] = sig
    return out
EOF
date -u
```

```
Wed Dec 16 06:18:23 UTC 2026
```

**Agent calls Bash**

```bash
cat >> entries/fiorilli-2024/vita.py <<'EOF'


# ---------------------------------------------------------------------------------------------
# Whole dataset
# ---------------------------------------------------------------------------------------------

MODALITY = {"V": "V", "T": "T", "M": "VT", "P": "catch"}  # trial_meta codes; checked in the notebook


def prepare(data):
    """Unit table, spike trains and trial tables from the loaded sessions.

    Single units follow the Methods (Surgical procedures and electrophysiology): fewer than 0.5% of
    ISIs under 1.2 ms, isolation distance above 5 (the files' `isolation_distance`), and a mean
    rate above 0.5 Hz from 8 s before to 5 s after the NPR (`poke`), over the session's trials
    with a poke."""
    rows, spikes = [], []
    trials = {}
    for sid, d in data.items():
        T = d["trials"]
        T = T[~T.index.str.contains("xxx")].copy()
        T["mod"] = T["modality"].map(MODALITY)
        T["correct"] = T["correct"].astype(int)
        T["object"] = T["object"].astype(int)
        T["sid"] = sid
        trials[sid] = T
        pokes = T["poke"].dropna().to_numpy()
        for u in d["units"]:
            sp = np.sort(u["spikes"])
            area, sub, src = unit_area(u, d["rat"])
            c = counts_in(sp, pokes - 8, pokes + 5)
            rate_npr = c.sum() / (13.0 * len(pokes)) if len(pokes) else np.nan
            rows.append(dict(sid=sid, rat=d["rat"], unitid=u.get("unitid"), tetrode=u.get("tetrode"),
                             tetrode_area=u.get("tetrode_area"), area_label=u.get("area"), area=area,
                             subregion=sub, area_source=src, n_spikes=len(sp),
                             isi_viol=isi_violation_fraction(sp), iso=u.get("isolation_distance"),
                             sq_iso=u.get("sq_iso_dist"), rate_npr=rate_npr,
                             good_unit=u.get("good_unit"), cluster_group=u.get("cluster_group"),
                             idx=len(spikes)))
            spikes.append(sp)
    U = pd.DataFrame(rows)
    U["single"] = (U.isi_viol < 0.005) & (U.iso > 5) & (U.rate_npr > 0.5)
    return U, spikes, trials
EOF
cd $TMPDIR && . venv/bin/activate && cat > dev0.py <<'EOF'
import sys, pickle, numpy as np, pandas as pd
sys.path.insert(0,'entries/fiorilli-2024')
import importlib, vita
data=pickle.load(open('cache.pkl','rb'))
U,spikes,trials=vita.prepare(data)
pickle.dump((U,spikes,trials),open('prep.pkl','wb'))
print(pd.crosstab(U.area.fillna('none'),U.single))
print(pd.crosstab([U.rat],[U.area.fillna('none')],values=U.single,aggfunc='sum'))
print(pd.crosstab([U.rat],[U.area.fillna('none')]))
print(U.cluster_group.value_counts())
print(pd.crosstab(U.subregion, U.single))
print((U.isi_viol<0.005).mean(), (U.iso>5).mean(), (U.rate_npr>0.5).mean())
EOF
python dev0.py
```

```
single  False  True 
area                
HPC        96    124
PER       175    302
S1BF       89     88
V2L       121    129
none       27     62
area      HPC    PER  S1BF   V2L  none
rat                                   
rat-14   16.0   64.0  30.0  27.0   NaN
rat-16  108.0   55.0  44.0  49.0  34.0
rat-26    NaN   69.0   3.0  34.0   5.0
rat-27    NaN  114.0  11.0  19.0  23.0
area    HPC  PER  S1BF  V2L  none
rat                              
rat-14   40   92    72   48     0
rat-16  180   83    77  108    48
rat-26    0   96    13   58    10
rat-27    0  206    15   36    31
cluster_group
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && cat > dev1.py <<'EOF'
import sys, pickle, numpy as np, pandas as pd
sys.path.insert(0,'entries/fiorilli-2024')
import vita
from scipy import stats
U,spikes,trials=pickle.load(open('prep.pkl','rb'))
data=pickle.load(open('cache.pkl','rb'))
TT=pd.concat(trials.values())
perf=TT.groupby(['sid','mod']).correct.mean().unstack()
print(perf.round(2)); print(perf.count())
for m in ['V','T','VT','catch']:
    x=perf[m].dropna(); t,p=stats.ttest_1samp(x,0.5); print(m,len(x),x.mean().round(3),'t',round(t,2),'p*4',p*4)
    if m!='catch':
        c=perf['catch'].mean(); t,p=stats.ttest_1samp(x,c); print('  vs catch mean',round(c,3),round(t,2),p*3)
from statsmodels.stats.multicomp import pairwise_tukeyhsd
for groups in [['V','T','VT','catch'],['V','T','VT']]:
    L=perf[groups].melt().dropna()
    F=stats.f_oneway(*[perf[g].dropna() for g in groups]); print(groups,F)
    print(pairwise_tukeyhsd(L.value,L['mod']).summary())
# touches
def touch_epochs(d):
    t,lab=d['touch']['touch']
    o=np.argsort(t); t=t[o]; lab=lab[o]
    new=np.r_[True, np.diff(t)>0.0021]
    return t[new], lab[new]
rows=[]
for sid,d in data.items():
    T=trials[sid]; te,tl=touch_epochs(d)
    for tid,r in T[T['mod'].isin(['T','VT'])].iterrows():
        if np.isnan(r.sample_start) or np.isnan(r.retraction): continue
        n=np.sum((tl==tid)&(te>=r.sample_start)&(te<r.retraction))
        rows.append(dict(sid=sid,mod=r['mod'],n=n,correct=r.correct))
R=pd.DataFrame(rows); print(pd.crosstab(R.n,R['mod']).T)
print(R.groupby(['mod','n']).correct.mean().unstack().round(2))
EOF
python dev1.py
```

```
mod               T     V    VT  catch
sid                                   
rat-14_190130  0.71  0.62  0.88   0.67
rat-14_190131  0.64  0.72  0.95   1.00
rat-14_190202  0.65  0.64  0.72   0.50
rat-14_190204  0.74  0.72  0.83   0.33
rat-14_190205  0.80  0.81  0.76   0.25
rat-14_190206  0.89  0.68  1.00   0.60
rat-14_190207  0.82  0.89  0.84   0.67
rat-16_181012  0.73  0.68  0.78   0.40
rat-16_181013  0.81  0.62  0.81   0.62
rat-16_181015  0.74  0.67  0.82   0.67
rat-16_181016  0.72  0.74  0.85   0.50
rat-16_181021  0.71  0.71  0.81   0.53
rat-16_181022  0.69  0.68  0.85   0.25
rat-16_181023  0.74  0.68  0.80   0.55
rat-16_181024  0.74  0.73  0.97   0.60
rat-16_181025  0.67  0.60  0.87   0.38
rat-16_181029  0.92  0.76  0.86   0.31
rat-26_190625  0.62  0.69  0.75   1.00
[... 54 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && cat > dev2.py <<'EOF'
import sys, pickle, numpy as np, pandas as pd, time
sys.path.insert(0,'entries/fiorilli-2024')
import vita
U,spikes,trials=pickle.load(open('prep.pkl','rb'))
TT=pd.concat(trials.values())
ok=TT[['sample_start','retraction','poke']].notna().all(1)&(TT.sample_start<TT.retraction)&(TT.retraction<TT.poke)
TT=TT[ok]
rel=TT[['sample_start','retraction','poke']].to_numpy(); rel=rel-rel[:,[0]]
med=np.median(rel,0); print('medians ss->ret, ss->npr', med, len(TT))
t0=time.time()
grids={'a':np.arange(med[2]-8, med[2]+5, 0.01)+0.005, 'b':np.arange(0, 8, 0.01)+0.005}
peaks={k:[] for k in grids}
S=U[U.single & U.area.notna()]
for _,u in S.iterrows():
    T=TT[TT.sid==u.sid]; an=T[['sample_start','retraction','poke']].to_numpy()
    for k,g in grids.items():
        r=vita.warped_rates(spikes[u.idx], an, med, g).mean(0)
        peaks[k].append(g[np.argmax(r)])
print(time.time()-t0)
for k,g in grids.items():
    pk=np.array(peaks[k]); L=g[-1]-g[0]+0.01
    ep={'sampling':(0,med[1]),'choice':(med[1],med[2]),'post1s':(med[2],med[2]+1)}
    for e,(a,b) in ep.items():
        p0=(b-a)/L
        for ar in vita.AREAS:
            m=(S.area==ar).to_numpy(); x=pk[m]; kk=((x>=a)&(x<b)).sum(); n=m.sum()
            z,p=vita.ztest_prop(kk,n,p0,4); print(k,e,ar,n,round(kk/n,3),'p0',round(p0,3),'z',round(z,2),'p',round(p,4))
EOF
python dev2.py
```

```
/tmp/claude-1001/dev2.py:6: Pandas4Warning: Starting with pandas version 4.0 all arguments of all will be keyword-only.
  ok=TT[['sample_start','retraction','poke']].notna().all(1)&(TT.sample_start<TT.retraction)&(TT.retraction<TT.poke)
medians ss->ret, ss->npr [0.        0.3198285 1.584    ] 2974
38.58691954612732
a sampling S1BF 88 0.034 p0 0.025 z 0.49 p 1.2475
a sampling V2L 129 0.085 p0 0.025 z 2.47 p 0.0272
a sampling PER 302 0.089 p0 0.025 z 3.95 p 0.0002
a sampling HPC 124 0.097 p0 0.025 z 2.72 p 0.0131
a choice S1BF 88 0.42 p0 0.097 z 6.14 p 0.0
a choice V2L 129 0.457 p0 0.097 z 8.21 p 0.0
a choice PER 302 0.245 p0 0.097 z 5.97 p 0.0
a choice HPC 124 0.137 p0 0.097 z 1.29 p 0.3939
a post1s S1BF 88 0.239 p0 0.077 z 3.56 p 0.0007
a post1s V2L 129 0.163 p0 0.077 z 2.64 p 0.0165
a post1s PER 302 0.192 p0 0.077 z 5.08 p 0.0
a post1s HPC 124 0.081 p0 0.077 z 0.15 p 1.758
b sampling S1BF 88 0.114 p0 0.04 z 2.18 p 0.0589
b sampling V2L 129 0.14 p0 0.04 z 3.26 p 0.0022
b sampling PER 302 0.139 p0 0.04 z 4.98 p 0.0
b sampling HPC 124 0.266 p0 0.04 z 5.7 p 0.0
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && cat > dev3.py <<'EOF'
import sys, pickle, numpy as np, pandas as pd, time
sys.path.insert(0,'entries/fiorilli-2024')
import vita
U,spikes,trials=pickle.load(open('prep.pkl','rb'))
data=pickle.load(open('cache.pkl','rb'))
S=U[U.single & U.area.notna()].copy()
def touch_epochs(d):
    t,lab=d['touch']['touch']; o=np.argsort(t); t=t[o]; lab=lab[o]
    new=np.r_[True, np.diff(t)>0.0021]
    return t, lab, new
t0=time.time()
rng=np.random.default_rng(vita.seed(b"fiorilli-2024/fig3d-light-onset-v2l-hpc".decode()))
rng4=np.random.default_rng(vita.seed("fiorilli-2024/fig4c-touch-s1bf-hpc"))
res=[]
for sid,g in S.groupby('sid'):
    T=trials[sid]; T=T[T['mod'].isin(['V','T','VT'])&T.sample_start.notna()&T.retraction.notna()]
    d=data[sid]; tt,tl,new=touch_epochs(d)
    # touches per trial
    first=[];last=[];nt=[]
    for tid,r in T.iterrows():
        m=(tl==tid)&(tt>=r.sample_start)&(tt<r.retraction)
        e=tt[m & new]; nt.append(len(e)); 
        first.append(tt[m].min() if m.any() else np.nan); last.append(tt[m].max() if m.any() else np.nan)
    T=T.assign(nt=nt,first=first,last=last)
    mod=T['mod'].to_numpy(); ss=T.sample_start.to_numpy(); ret=T.retraction.to_numpy()
    for _,u in g.iterrows():
        sp=spikes[u.idx]; row=dict(idx=u.idx)
        cnt=vita.counts_in(sp,ss,ss+0.2).astype(float)
        cr=vita.rates_aligned(sp,ss,0,0.2).mean(1)
        for rd,v in (('count',cnt),('conv',cr)):
            for a,b in (('V','T'),('VT','T')):
                m=np.isin(mod,[a,b]); auc,sur=vita.auroc_perm(v[m],mod[m]==a,1000,rng)
                row[f'L_{a}>{b}_{rd}']=auc[0]>np.percentile(sur[:,0],95)
                row[f'L_{a}>{b}_{rd}_fp']=np.mean(sur[:,0]>np.percentile(sur[:,0],95))
            m=np.isin(mod,['VT','V']); auc,sur=vita.auroc_perm(v[m],mod[m]=='VT',1000,rng)
            row[f'L_VT~V_{rd}']=-1 if auc[0]<np.percentile(sur[:,0],2.5) else (1 if auc[0]>np.percentile(sur[:,0],97.5) else 0)
        # touch coarse
        keep=(mod=='V')|(T.nt.to_numpy()>=3)
        wa0=np.where(mod=='V',ss,T['first'].to_numpy()); wa1=np.where(mod=='V',ret,T['last'].to_numpy())
        for wn,(w0,w1) in {'a':(wa0,wa1),'b':(ss,ret)}.items():
            dur=np.maximum(w1-w0,0.01)
            rate=vita.counts_in(sp,w0,w1)/dur
            for a,b in (('T','V'),('VT','V')):
                m=np.isin(mod,[a,b])&keep&np.isfinite(w0)
                auc,sur=vita.auroc_perm(rate[m],mod[m]==a,1000,rng4)
                row[f'C_{a}>{b}_{wn}']=auc[0]>np.percentile(sur[:,0],95)
        row['nV']=(mod=='V').sum(); row['nT']=((mod=='T')&keep).sum(); row['nVT']=((mod=='VT')&keep).sum()
        res.append(row)
R=pd.DataFrame(res).set_index('idx'); S=S.join(R,on='idx')
print(time.time()-t0)
S.to_pickle('s3.pkl')
cols=[c for c in R.columns if c.startswith(('L_','C_')) and not c.endswith('_fp')]
print((S.groupby('area')[cols].mean()*100).round(1).T.to_string())
print(S.groupby('area')[[c for c in R.columns if c.endswith('_fp')]].mean().round(3))
EOF
python dev3.py
```

```
35.788498401641846
area           HPC   PER  S1BF   V2L
L_V>T_count   10.5  14.6   6.8  25.6
L_VT>T_count  10.5   7.0   6.8  15.5
L_VT~V_count  19.4  -1.3  13.6  -3.9
L_V>T_conv    12.9  16.6   5.7  27.1
L_VT>T_conv   16.9  10.3   9.1  17.8
L_VT~V_conv   25.8  -1.0  17.0  -6.2
C_T>V_a       37.1  44.4  46.6  31.8
C_VT>V_a      41.1  22.8  45.5  20.2
C_T>V_b       37.9  45.4  47.7  30.2
C_VT>V_b      43.5  27.2  48.9  22.5
      L_V>T_count_fp  L_VT>T_count_fp  L_V>T_conv_fp  L_VT>T_conv_fp
area                                                                
HPC            0.032            0.034          0.044           0.046
PER            0.041            0.040          0.049           0.049
S1BF           0.042            0.044          0.049           0.050
V2L            0.042            0.041          0.050           0.049
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && cat > dev4.py <<'EOF'
import sys, pickle, numpy as np, pandas as pd, time
sys.path.insert(0,'entries/fiorilli-2024')
import vita
U,spikes,trials=pickle.load(open('prep.pkl','rb'))
data=pickle.load(open('cache.pkl','rb'))
S=U[U.single & U.area.notna()].copy()
t0=time.time()
rng=np.random.default_rng(vita.seed("fiorilli-2024/fig4e-touch-onset-s1bf-only"))
res=[]; ons={}
for sid,g in S.groupby('sid'):
    d=data[sid]
    tt=np.sort(np.unique(np.r_[d['touch']['touch_L'][0], d['touch']['touch_R'][0]]))
    ft=np.sort(d['frame_times'])
    # candidate onsets: touch frames whose preceding frame is not a touch
    isT=np.isin(np.round(ft,4), np.round(tt,4))
    cs=np.r_[0,np.cumsum(isT)]
    on=[]
    for i in np.nonzero(isT & np.r_[True, ~isT[:-1]])[0]:
        t=ft[i]
        a,b=np.searchsorted(ft,[t,t+0.05]); c,e=np.searchsorted(ft,[t-0.05,t])
        if b-a<5 or e-c<5: continue
        post=(cs[b]-cs[a])/(b-a); pre=(cs[e]-cs[c])/(e-c)
        if post>=0.6 and pre<=0.3: on.append(t)
    on=np.array(on); ons[sid]=(len(on), isT.mean(), np.isin(np.round(tt,4),np.round(ft,4)).mean())
    if len(on)<30: continue
    for _,u in g.iterrows():
        sp=spikes[u.idx]
        post=vita.counts_in(sp,on,on+0.05); pre=vita.counts_in(sp,on-0.05,on)
        auc=vita.auroc(post,pre)
        sur=[]
        for _ in range(100):
            sw=rng.random(len(on))<0.5
            a=np.where(sw,pre,post); b=np.where(sw,post,pre); sur.append(vita.auroc(a,b))
        lo,hi=np.percentile(sur,[2.5,97.5])
        res.append(dict(idx=u.idx,auc=auc,sig=(auc<lo)|(auc>hi),up=auc>hi))
print(ons)
R=pd.DataFrame(res).set_index('idx'); S2=S.join(R,on='idx',how='inner')
print(time.time()-t0)
print(S2.groupby('area').sig.agg(['mean','sum','count']))
print(S.groupby('area').size())
EOF
python dev4.py
```

```
{'rat-14_190130': (91, np.float64(0.048113207547169815), np.float64(1.0)), 'rat-14_190131': (99, np.float64(0.09237421383647798), np.float64(1.0)), 'rat-14_190202': (58, np.float64(0.08342424242424243), np.float64(1.0)), 'rat-14_190204': (99, np.float64(0.11561181434599156), np.float64(1.0)), 'rat-14_190205': (83, np.float64(0.12573412698412698), np.float64(1.0)), 'rat-14_190206': (61, np.float64(0.0984020618556701), np.float64(1.0)), 'rat-14_190207': (77, np.float64(0.06918918918918919), np.float64(1.0)), 'rat-16_181012': (138, np.float64(0.052580348943985306), np.float64(1.0)), 'rat-16_181013': (184, np.float64(0.08454545454545455), np.float64(1.0)), 'rat-16_181015': (165, np.float64(0.06312368972746331), np.float64(1.0)), 'rat-16_181016': (270, np.float64(0.08565826330532213), np.float64(1.0)), 'rat-16_181021': (262, np.float64(0.06055900621118013), np.float64(1.0)), 'rat-16_181022': (455, np.float64(0.07883177570093458), np.float64(1.0)), 'rat-16_181023': (500, np.float64(0.09099083619702177), np.float64(1.0)), 'rat-16_181024': (351, np.float64(0.10626115166261152), np.float64(1.0)), 'rat-16_181025': (399, np.float64(0.07711805555555555), np.float64(1.0)), 'rat-16_181029': (358, np.float64(0.04807235142118863), np.float64(1.0)), 'rat-26_190625': (211, np.float64(0.19355555555555556), np.float64(1.0)), 'rat-26_190626': (278, np.float64(0.1794720812182741), np.float64(1.0)), 'rat-26_190627': (129, np.float64(0.1675), np.float64(1.0)), 'rat-26_190702': (263, np.float64(0.18181265206812652), np.float64(1.0)), 'rat-27_191128': (48, np.float64(0.0387536231884058), np.float64(1.0)), 'rat-27_191204': (181, np.float64(0.11279861111111111), np.float64(1.0)), 'rat-27_191209': (257, np.float64(0.09666142557651991), np.float64(1.0)), 'rat-27_191210': (227, np.float64(0.08309620596205962), np.float64(1.0))}
10.098642587661743
          mean  sum  count
area                      
HPC   0.056452    7    124
PER   0.076159   23    302
S1BF  0.363636   32     88
V2L   0.100775   
[... 7 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && cat > dev5.py <<'EOF'
import sys, pickle, numpy as np, pandas as pd
sys.path.insert(0,'entries/fiorilli-2024')
import vita
U,spikes,trials=pickle.load(open('prep.pkl','rb'))
data=pickle.load(open('cache.pkl','rb'))
lat=[]
for sid,d in data.items():
    ev={}
    for e in d['raw_events']:
        if e['name'] in ('lick_L','lick_R','poke_L','poke_R') : ev.setdefault((e['name'],e['state'],e['valid']),[]).append(len(e['times']))
    if sid in ('rat-14_190130','rat-27_191210','rat-16_181012'): print(sid, ev)
    L=np.sort(np.concatenate([e['times'] for e in d['raw_events'] if e['name'] in ('lick_L','lick_R') and e['valid'] and e['state']=='broken']))
    T=trials[sid]; T=T[T.poke.notna()]
    for tid,r in T.iterrows():
        i=np.searchsorted(L,r.poke); fl=L[i]-r.poke if i<len(L) else np.nan
        lat.append(dict(sid=sid,correct=r.correct,lat=fl, side=r.choice))
LAT=pd.DataFrame(lat); print(LAT.groupby('correct').lat.describe()); print(LAT.lat.quantile(0.95), LAT.groupby('sid').lat.quantile(0.95).describe())
EOF
python dev5.py
```

```
rat-14_190130 {('lick_R', 'restored', False): [1206], ('poke_R', 'restored', False): [260], ('lick_L', 'restored', False): [1630], ('poke_L', 'restored', False): [177], ('lick_R', 'broken', False): [1207], ('poke_R', 'broken', False): [263], ('lick_L', 'broken', False): [1621], ('poke_L', 'broken', False): [178], ('lick_R', 'restored', True): [1206], ('poke_R', 'restored', True): [260], ('lick_L', 'restored', True): [1631], ('poke_L', 'restored', True): [177], ('lick_R', 'broken', True): [1207], ('poke_R', 'broken', True): [263], ('lick_L', 'broken', True): [1621], ('poke_L', 'broken', True): [178]}
rat-16_181012 {('lick_R', 'restored', False): [1308], ('poke_R', 'restored', False): [100], ('lick_L', 'restored', False): [3711], ('poke_L', 'restored', False): [134], ('lick_R', 'broken', False): [1313], ('poke_R', 'broken', False): [100], ('lick_L', 'broken', False): [3715], ('poke_L', 'broken', False): [133], ('lick_R', 'restored', True): [1308], ('poke_R', 'restored', True): [100], ('lick_L', 'restored', True): [3711], ('poke_L', 'restored', True): [134], ('lick_R', 'broken', True): [1313], ('poke_R', 'broken', True): [100], ('lick_L', 'broken', True): [3715], ('poke_L', 'broken', True): [133]}
rat-27_191210 {('lick_R', 'restored', False): [1952], ('poke_R', 'restored', False): [344], ('lick_L', 'restored', False): [2494], ('poke_L', 'restored', False): [218], ('lick_R', 'broken', False): [1946], ('poke_R', 'broken', False): [347], ('lick_L', 'broken', False): [2485], ('poke_L', 'broken', False): [217], ('lick_R', 'restored', True): [1952], ('poke_R', 'restored', True): [344], ('lick_L', 'restored', True): [2494], ('poke_L', 'restored', True): [218], ('lick_R', 'broken', True): [1946], ('poke_R', 'broken', True): [347], ('lick_L', 'broken', True): [2485], ('poke_L', 'broken', True): [217]}
          count      mean        std  ...       50%       75%         max
correct                               ...                                
0         934.0  4.997532  27.1
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && cat > dev6.py <<'EOF'
import sys, pickle, numpy as np, pandas as pd, time
sys.path.insert(0,'entries/fiorilli-2024')
import vita
U,spikes,trials=pickle.load(open('prep.pkl','rb'))
S=U[U.single & U.area.notna()].copy()
t0=time.time(); res=[]
win=np.arange(-1,2,0.01)  # ss-aligned trace for reading (b) of the BH span
in05=(win>=0)&(win<0.5)
for sid,g in S.groupby('sid'):
    T=trials[sid]; T=T[T.sample_start.notna()]
    for mod in ['V','T']:
        Tm=T[T['mod']==mod]
        X=np.c_[np.ones(len(Tm)), (Tm.object==1).astype(float), (Tm.choice=='R').astype(float)]
        for _,u in g.iterrows():
            Y=vita.rates_aligned(spikes[u.idx], Tm.sample_start.to_numpy(), -1, 2).T  # (T, n) -> need (n,T)
            Y=Y.T
            row=dict(idx=u.idx,mod=mod,n=len(Tm))
            for test in ['wald','lr']:
                coef,z,p=vita.glm_pvalues(X,Y,1,test)
                row[f'{test}_a']=vita.bh(p[in05]).any()
                row[f'{test}_b']=(vita.bh(p)&in05).any()
                if test=='wald':
                    c=coef[in05]; row['sign_peak']=np.sign(c[np.nanargmax(np.abs(c))]) if np.isfinite(c).any() else np.nan
            res.append(row)
print(time.time()-t0)
R=pd.DataFrame(res); S=S[['idx','area','sid','rat']].merge(R,on='idx')
S.to_pickle('s6.pkl')
print((S.groupby(['mod','area'])[['wald_a','wald_b','lr_a','lr_b']].mean()*100).round(1))
EOF
python dev6.py
```

```
33.43267560005188
          wald_a  wald_b  lr_a  lr_b
mod area                            
T   HPC     47.6    54.8  62.1  73.4
    PER     52.3    59.9  63.6  71.9
    S1BF    43.2    52.3  55.7  63.6
    V2L     63.6    66.7  70.5  76.0
V   HPC     43.5    47.6  57.3  62.9
    PER     52.3    59.9  57.9  68.2
    S1BF    50.0    55.7  51.1  61.4
    V2L     60.5    69.8  65.9  75.2
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && sed -i 's/Y=Y.T$/Y=Y.T*SCALE/; s/^t0=time.time(); res=\[\]/SCALE=float(sys.argv[1]); t0=time.time(); res=[]/; s/s6.pkl/s6_%s.pkl"%sys.argv[1]+"/' dev6.py && sed -i "s/S.to_pickle('s6_%s.pkl\"%sys.argv\[1\]+\"')/S.to_pickle('s6_%s.pkl'%sys.argv[1])/" dev6.py && grep -n "pickle(" dev6.py && python dev6.py 0.01
```

```
27:S.to_pickle('s6_%s.pkl'%sys.argv[1])
32.198769330978394
          wald_a  wald_b  lr_a  lr_b
mod area                            
T   HPC      0.0     0.0   0.0   0.0
    PER      0.0     0.0   0.0   0.0
    S1BF     0.0     0.0   0.0   0.0
    V2L      0.0     0.0   0.0   0.0
V   HPC      0.0     0.0   0.0   0.0
    PER      0.0     0.0   0.0   0.0
    S1BF     0.0     0.0   0.0   0.0
    V2L      0.0     0.0   0.0   0.0
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && python dev6.py 0.1; date -u
```

```
32.41031074523926
          wald_a  wald_b  lr_a  lr_b
mod area                            
T   HPC      0.8     0.0   1.6   0.8
    PER      0.7     0.3   1.0   1.0
    S1BF     0.0     0.0   0.0   0.0
    V2L      0.8     0.0   0.8   0.8
V   HPC      0.0     0.0   0.0   0.0
    PER      0.7     0.3   1.0   0.3
    S1BF     0.0     0.0   0.0   0.0
    V2L      0.8     0.8   1.6   0.8
Wed Dec 16 06:23:41 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd  grep -n "^## \|^### " paper/10.1093-cercor-bhae002.txt | head -60
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  sed -n 20,40p paper/10.1093-cercor-bhae002.txt; sed -n 115,123p paper/10.1093-cercor-bhae002.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && cat > dev7.py <<'EOF'
import sys, pickle, numpy as np, pandas as pd, time
sys.path.insert(0,'entries/fiorilli-2024')
import vita
U,spikes,trials=pickle.load(open('prep.pkl','rb'))
S=U[U.single & U.area.notna()].copy()
SCALE=float(sys.argv[1])
tg=np.arange(-8,5,0.01)+0.005
t0=time.time(); out={}
for sid,g in S.groupby('sid'):
    T=trials[sid]; T=T[T['mod'].isin(['V','T','VT'])&T.poke.notna()]
    light=T['mod'].isin(['V','VT']).astype(float); touch=T['mod'].isin(['T','VT']).astype(float)
    ch=(T.choice=='R').astype(float); ob=(T.object==1).astype(float); oc=T.correct.astype(float)
    one=np.ones(len(T))
    X8=np.c_[one,ch,ob,light,touch,oc]       # choice col 1, outcome col 5
    X10a=np.c_[one,oc,light,ob]              # outcome col 1
    X10b=np.c_[one,oc,light,ob,ch]
    for _,u in g.iterrows():
        Y=vita.rates_aligned(spikes[u.idx],T.poke.to_numpy(),-8,5)*SCALE
        r={}
        for nm,X,col in (('ch',X8,1),('oa',X10a,1),('ob',X10b,1)):
            for test in ('wald','lr'):
                c,z,p=vita.glm_pvalues(X,Y,col,test); r[(nm,test)]=(c.astype(np.float32),p.astype(np.float32))
        out[u.idx]=r
print(time.time()-t0)
pickle.dump(out,open(f's7_{SCALE}.pkl','wb'))
EOF
python dev7.py 1.0; date -u
```

```
1260.1603546142578
Wed Dec 16 06:45:17 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd entries/fiorilli-2024 && python - <<'EOF'
p='vita.py'; s=open(p).read()
old=s[s.index('def poisson_glm_batch'):s.index('def glm_pvalues')]
new='''def poisson_glm_batch(X, Y, n_iter=25, ridge=1e-8, tol=1e-6):
    """Poisson GLM with log link, fitted by IRLS to every column of Y at once (one fit per time
    point, Methods, Generalized linear model). X: (n, p) with an intercept column; Y: (n, T)
    non-negative. Returns coefficients (T, p), Wald z (T, p) and deviance (T,). Columns with no
    activity get NaN; columns still moving after n_iter iterations are flagged in the returned
    `converged` attribute of the function (see notebook)."""
    n, p = X.shape
    T = Y.shape[1]
    XX = (X[:, :, None] * X[:, None, :]).reshape(n, p * p)
    ym = Y.mean(0)
    B = np.zeros((T, p))
    B[:, 0] = np.log(np.maximum(ym, 1e-3))
    active = np.ones(T, bool)
    for _ in range(n_iter):
        Ba = B[active]
        eta = np.clip(X @ Ba.T, -30, 30)
        mu = np.exp(eta)
        z = eta + (Y[:, active] - mu) / mu
        XtWX = (XX.T @ mu).T.reshape(-1, p, p) + ridge * np.eye(p)
        XtWz = (X.T @ (mu * z)).T
        Bn = np.linalg.solve(XtWX, XtWz[..., None])[..., 0]
        moved = np.max(np.abs(Bn - Ba), axis=1)
        B[active] = Bn
        idx = np.nonzero(active)[0]
        active[idx[moved < tol]] = False
        if not active.any():
            break
    poisson_glm_batch.converged = ~active
    eta = np.clip(X @ B.T, -30, 30)
    mu = np.exp(eta)
    XtWX = (XX.T @ mu).T.reshape(-1, p, p) + ridge * np.eye(p)
    cov = np.linalg.inv(XtWX)
    se = np.sqrt(np.maximum(np.einsum("tpp->tp", cov), 1e-300))
    with np.errstate(divide="ignore", invalid="ignore"):
        dev = 2 * np.sum(np.where(Y > 0, Y * np.log(np.where(Y > 0, Y, 1) / mu), 0) - (Y - mu), axis=0)
    zw = B / se
    bad = ym <= 0
    B[bad], zw[bad], dev[bad] = np.nan, np.nan, np.nan
    return B, zw, dev


'''
s=s.replace(old,new); open(p,'w').write(s)
EOF
cd $TMPDIR && . venv/bin/activate && python - <<'EOF'
import sys, pickle, numpy as np, time
sys.path.insert(0,'entries/fiorilli-2024')
import vita
rng=np.random.default_rng(0)
n=120; X=np.c_[np.ones(n), rng.integers(0,2,(n,4))]
Y=rng.poisson(np.exp(1+0.3*X[:,[1]]), (n,1300)).astype(float)
t=time.time(); B,z,d=vita.poisson_glm_batch(X,Y); print(time.time()-t, B[:3], vita.poisson_glm_batch.converged.mean())
import statsmodels.api as sm
m=sm.GLM(Y[:,0],X,family=sm.families.Poisson()).fit(); print(m.params, m.tvalues, z[0])
EOF
```

```
0.02623152732849121 [[ 0.94195602  0.25950255 -0.16324543  0.05062466  0.15378835]
 [ 1.01024306  0.11319478 -0.2365835   0.12965082  0.15395299]
 [ 0.93286833  0.17029039  0.04043853  0.12476401  0.13250114]] 1.0
[ 0.94195602  0.25950255 -0.16324543  0.05062466  0.15378835] [ 7.47866091  2.38893613 -1.55588694  0.47372475  1.40288735] [ 7.47865603  2.38893456 -1.55588614  0.47372448  1.40288656]
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && sed -i "s/S=U\[U.single & U.area.notna()\].copy()/S=U[U.single \& U.area.notna()].copy()\nif len(sys.argv)>2: S=S.head(int(sys.argv[2]))/" dev7.py && python dev7.py 1.0 40
```

```
10.09835958480835
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && python dev7.py 1.0 && python dev7.py 0.1; date -u
```

```
188.02561235427856
187.51131677627563
Wed Dec 16 06:52:09 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && cat > dev8.py <<'EOF'
import sys, pickle, numpy as np, pandas as pd
sys.path.insert(0,'entries/fiorilli-2024')
import vita
U,spikes,trials=pickle.load(open('prep.pkl','rb'))
S=U[U.single & U.area.notna()].copy()
tg=np.arange(-8,5,0.01)+0.005
IOP=float(sys.argv[2]) if len(sys.argv)>2 else 0.6
for SC in ['1.0','0.1']:
    out=pickle.load(open(f's7_{SC}.pkl','rb'))
    rows=[]
    for idx,r in out.items():
        row=dict(idx=idx)
        for test in ('wald','lr'):
            for wn,w in (('a',np.ones(len(tg),bool)),('b',(tg>=-3)&(tg<3))):
                c,p=r[('ch',test)]; sig=np.zeros(len(tg),bool); sig[w]=vita.bh(p[w])
                cw=np.where(w,np.abs(c),-1); pk=np.nanargmax(cw)
                row[f'ch_{test}_{wn}']=sig.any(); row[f'chpk_{test}_{wn}']=tg[pk]
                row[f'chL_peak_{test}_{wn}']=c[pk]<0  # choice coded R=1: negative => higher for L
                row[f'chL_mean_{test}_{wn}']=np.nanmean(c[sig])<0 if sig.any() else np.nan
                row[f'ch_post1_{test}_{wn}']=sig[(tg>=0)&(tg<1)].any(); row[f'ch_pre1_{test}_{wn}']=sig[(tg>=-1)&(tg<0)].any()
                row[f'chpk_post1_{test}_{wn}']=sig.any() and 0<=tg[pk]<1; row[f'chpk_pre1_{test}_{wn}']=sig.any() and -1<=tg[pk]<0
            for mdl in ('oa','ob'):
                c,p=r[(mdl,test)]; sig=vita.bh(p)
                row[f'{mdl}_{test}']=sig.any()
                post=tg>=0
                ac=np.abs(c); pk=np.nanargmax(np.where(post,ac,-1))
                row[f'{mdl}pk_{test}']=tg[pk]; row[f'{mdl}neg_{test}']=c[pk]<0
                row[f'{mdl}cum_iop_{test}']=np.nansum(ac[(tg>=0)&(tg<IOP)])
                row[f'{mdl}cum_base_{test}']=np.nansum(ac[(tg>=-IOP)&(tg<0)])
                row[f'{mdl}cum_base2_{test}']=np.nansum(ac[(tg>=-8)&(tg<-3)])*IOP/5
        rows.append(row)
    R=S[['idx','area','sid','rat']].merge(pd.DataFrame(rows),on='idx')
    R.to_pickle(f's8_{SC}.pkl')
    print('SCALE',SC)
    for test in ('wald','lr'):
        for wn in 'ab':
            g=R[R[f'ch_{test}_{wn}']]
            print(test,wn,'choice cells',g.groupby('area').size().to_dict(),'median peak',g.groupby('area')[f'chpk_{test}_{wn}'].median().round(2).to_dict(),
                  'Lpeak',g.groupby('area')[f'chL_peak_{test}_{wn}'].mean().round(3).to_dict())
            P=R[R.area=='PER']; print('   PER post1',P[f'ch_post1_{test}_{wn}'].mean().round(3),'pre1',P[f'ch_pre1_{test}_{wn}'].mean().round(3),'pk post',P[f'chpk_post1_{test}_{wn}'].mean().round(3),P[f'chpk_pre1_{test}_{wn}'].mean().round(3))
        for mdl in ('oa','ob'):
            g=R[R[f'{mdl}_{test}']]
            print(test,mdl,'outcome cells',g.groupby('area').size().to_dict(),'IOPpeak frac (post window 0..5)',g.groupby('area')[f'{mdl}pk_{test}'].apply(lambda x:((x>=0)&(x<IOP)).mean()).round(3).to_dict())
EOF
python dev8.py x 0.6
```

```
SCALE 1.0
wald a choice cells {'HPC': 123, 'PER': 295, 'S1BF': 88, 'V2L': 128} median peak {'HPC': 0.02, 'PER': -0.37, 'S1BF': -0.38, 'V2L': -0.07} Lpeak {'HPC': 0.585, 'PER': 0.458, 'S1BF': 0.614, 'V2L': 0.414}
   PER post1 0.851 pre1 0.877 pk post 0.159 0.195
wald b choice cells {'HPC': 121, 'PER': 289, 'S1BF': 87, 'V2L': 128} median peak {'HPC': 0.1, 'PER': 0.21, 'S1BF': -0.37, 'V2L': 0.08} Lpeak {'HPC': 0.57, 'PER': 0.471, 'S1BF': 0.563, 'V2L': 0.406}
   PER post1 0.848 pre1 0.877 pk post 0.255 0.242
wald oa outcome cells {'HPC': 124, 'PER': 301, 'S1BF': 88, 'V2L': 128} IOPpeak frac (post window 0..5) {'HPC': 0.153, 'PER': 0.106, 'S1BF': 0.0, 'V2L': 0.078}
wald ob outcome cells {'HPC': 122, 'PER': 296, 'S1BF': 88, 'V2L': 128} IOPpeak frac (post window 0..5) {'HPC': 0.164, 'PER': 0.108, 'S1BF': 0.057, 'V2L': 0.094}
lr a choice cells {'HPC': 123, 'PER': 302, 'S1BF': 88, 'V2L': 129} median peak {'HPC': 0.02, 'PER': -0.38, 'S1BF': -0.38, 'V2L': -0.06} Lpeak {'HPC': 0.585, 'PER': 0.457, 'S1BF': 0.614, 'V2L': 0.411}
   PER post1 0.947 pre1 0.954 pk post 0.166 0.195
lr b choice cells {'HPC': 123, 'PER': 298, 'S1BF': 87, 'V2L': 129} median peak {'HPC': 0.1, 'PER': 0.2, 'S1BF': -0.37, 'V2L': 0.07} Lpeak {'HPC': 0.569, 'PER': 0.466, 'S1BF': 0.563, 'V2L': 0.403}
   PER post1 0.937 pre1 0.947 pk post 0.258 0.248
lr oa outcome cells {'HPC': 124, 'PER': 302, 'S1BF': 88, 'V2L': 129} IOPpeak frac (post window 0..5) {'HPC': 0.153, 'PER': 0.106, 'S1BF': 0.0, 'V2L': 0.078}
lr ob outcome cells {'HPC': 124, 'PER': 301, 'S1BF': 88, 'V2L': 129} IOPpeak frac (post window 0..5) {'HPC': 0.169, 'PER': 0.11, 'S1BF': 0.057, 'V2L': 0.093}
SCALE 0.1
wald a choice cells {'HPC': 33, 'PER': 37, 'S1BF': 15, 'V2L': 18} median peak {'HPC': -0.36, 'PER': -0.37, 'S1BF': -0.41, 'V2L': 0.46} Lpeak {'HPC': 0.455, 'PER': 0.432, 'S1BF': 0.467, 'V2L': 0.389}
   PER post1 0.06 pre1 0.099 pk post 0.01 0.066
wald b choice cells {'HPC': 32, 'PER': 41, 'S1BF': 17, 'V2L': 23} median peak {'HPC': -0.36, 'PER': -0
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && cat > dev9.py <<'EOF'
import sys, pickle, numpy as np, pandas as pd, time
sys.path.insert(0,'entries/fiorilli-2024')
import vita
U,spikes,trials=pickle.load(open('prep.pkl','rb'))
S=U[U.single & U.area.notna()].copy()
rng=np.random.default_rng(1)
win=np.arange(-1,2,0.01); in05=(win>=0)&(win<0.5)
res=[]
t0=time.time()
for sid,g in S.groupby('sid'):
    T=trials[sid]; T=T[T.sample_start.notna()]
    for mod in ['V']:
        Tm=T[T['mod']==mod]
        ob=(Tm.object==1).astype(float).to_numpy()
        for _,u in g.iterrows():
            Y0=vita.rates_aligned(spikes[u.idx], Tm.sample_start.to_numpy(), 0, 0.5)
            for sc in (1.0,0.3,0.1,0.01):
                for k in range(2):
                    obp=rng.permutation(ob)
                    X=np.c_[np.ones(len(Tm)), obp, (Tm.choice=='R').astype(float)]
                    c,z,p=vita.glm_pvalues(X,Y0*sc,1,'wald')
                    res.append(dict(sc=sc,area=u.area,sig=vita.bh(p).any()))
R=pd.DataFrame(res); print(time.time()-t0); print(R.groupby(['sc']).sig.mean())
EOF
python dev9.py
```

```
8.621326446533203
sc
0.01    0.000000
0.10    0.000778
0.30    0.040435
1.00    0.454121
Name: sig, dtype: float64
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cat >> entries/fiorilli-2024/vita.py <<'EOF'


def glm_perm_pvalues(X, Y, col, n_shuffle, rng):
    """Reading (c) of the GLM test, from the Methods (Generalized linear model): "Statistical
    significance of a predictor at a given time point was determined with Z-statistics by
    comparing the explained variance against a model fit in which the tested predictor had no
    relation to the firing rates". The explained variance (R2 of fitted against actual rates) of
    the full fit at each time point is compared with its distribution over n_shuffle fits in which
    the tested predictor's trial labels are permuted: Z = (R2 - mean) / sd, one-sided p from the
    normal. n_shuffle is the attempt's choice (the paper gives none).
    Returns (coef (T,), Z (T,), p (T,))."""
    from scipy.stats import norm

    def r2(Xm):
        B, _, _ = poisson_glm_batch(Xm, Y)
        mu = np.exp(np.clip(Xm @ B.T, -30, 30))
        ss = ((Y - Y.mean(0)) ** 2).sum(0)
        with np.errstate(divide="ignore", invalid="ignore"):
            return B, 1 - ((Y - mu) ** 2).sum(0) / ss

    B, r_full = r2(X)
    sur = []
    for _ in range(n_shuffle):
        Xs = X.copy()
        Xs[:, col] = rng.permutation(X[:, col])
        sur.append(r2(Xs)[1])
    sur = np.array(sur)
    with np.errstate(divide="ignore", invalid="ignore"):
        z = (r_full - sur.mean(0)) / sur.std(0, ddof=1)
    p = norm.sf(z)
    p[~np.isfinite(z)] = np.nan
    return B[:, col], z, p
EOF
cd $TMPDIR && . venv/bin/activate && cat > dev10.py <<'EOF'
import sys, pickle, numpy as np, pandas as pd, time
sys.path.insert(0,'entries/fiorilli-2024')
import vita
U,spikes,trials=pickle.load(open('prep.pkl','rb'))
S=U[U.single & U.area.notna()].copy()
rng=np.random.default_rng(1)
res=[]; t0=time.time()
for sid,g in S.groupby('sid'):
    T=trials[sid]; T=T[T.sample_start.notna()]
    for mod in ['V','T']:
        Tm=T[T['mod']==mod]
        ob=(Tm.object==1).astype(float).to_numpy()
        X=np.c_[np.ones(len(Tm)), ob, (Tm.choice=='R').astype(float)]
        for _,u in g.iterrows():
            Y0=vita.rates_aligned(spikes[u.idx], Tm.sample_start.to_numpy(), 0, 0.5)
            c,z,p=vita.glm_perm_pvalues(X,Y0,1,20,rng)
            Xs=X.copy(); Xs[:,1]=rng.permutation(ob)
            c2,z2,p2=vita.glm_perm_pvalues(Xs,Y0,1,20,rng)
            res.append(dict(mod=mod,area=u.area,sig=vita.bh(p).any(),sig_null=vita.bh(p2).any()))
R=pd.DataFrame(res); print(time.time()-t0); print(R.groupby(['mod','area'])[['sig','sig_null']].mean().round(3))
EOF
python dev10.py; date -u
```

```
52.93278193473816
            sig  sig_null
mod area                 
T   HPC   0.387     0.210
    PER   0.295     0.202
    S1BF  0.352     0.261
    V2L   0.318     0.186
V   HPC   0.355     0.194
    PER   0.291     0.272
    S1BF  0.352     0.239
    V2L   0.357     0.256
Wed Dec 16 06:54:12 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cat >> entries/fiorilli-2024/vita.py <<'EOF'


# ---------------------------------------------------------------------------------------------
# Touches and licks
# ---------------------------------------------------------------------------------------------

FRAME_GAP = 0.0021  # touch frames 2 ms apart (500 frames/s, Methods, Apparatus) belong to one epoch


def touch_epochs(d):
    """Onsets of touch epochs (runs of consecutive touch frames, left and right combined) with
    their trial ids. The files' `touch` event holds one time per video frame with a touch."""
    t, lab = d["touch"]["touch"]
    o = np.argsort(t)
    t, lab = t[o], lab[o]
    new = np.r_[True, np.diff(t) > FRAME_GAP]
    return t, lab, new


def touches_per_trial(d, T):
    """Number of touch epochs, first and last touch frame between sample start and retraction."""
    tt, tl, new = touch_epochs(d)
    n, first, last = [], [], []
    for tid, r in T.iterrows():
        m = (tl == tid) & (tt >= r.sample_start) & (tt < r.retraction)
        n.append(int((m & new).sum()))
        first.append(tt[m].min() if m.any() else np.nan)
        last.append(tt[m].max() if m.any() else np.nan)
    return np.array(n), np.array(first), np.array(last)


def touch_onsets(d, post_min=0.6, pre_max=0.3, w=0.05):
    """Touch onsets of Fig. 4d and e (Methods, Light and touch onset modulation indices): onsets
    of left and right whisker touches combined, with at least 60% of video frames in the next
    50 ms showing a touch and at most 30% in the previous 50 ms."""
    tt = np.unique(np.round(np.r_[d["touch"]["touch_L"][0], d["touch"]["touch_R"][0]], 4))
    ft = np.sort(d["frame_times"])
    isT = np.isin(np.round(ft, 4), tt)
    cs = np.r_[0, np.cumsum(isT)]
    on = []
    for i in np.nonzero(isT & np.r_[True, ~isT[:-1]])[0]:
        t = ft[i]
        a, b = np.searchsorted(ft, [t, t + w])
        c, e = np.searchsorted(ft, [t - w, t])
        if b - a < 5 or e - c < 5:  # fewer than 5 tracked frames in a window: no video there
            continue
        if (cs[b] - cs[a]) / (b - a) >= post_min and (cs[e] - cs[c]) / (e - c) <= pre_max:
            on.append(t)
    return np.array(on), float(np.isin(tt, np.round(ft, 4)).mean())


def licks(d):
    """Lick times: onsets of the lick beam break (`lick_L`, `lick_R` with state 'broken'), from
    the channels marked valid. Returns dict side -> times."""
    out = {}
    for e in d["raw_events"]:
        if e["name"] in ("lick_L", "lick_R") and e["valid"] and e["state"] == "broken":
            out[e["name"][-1]] = np.sort(e["times"])
    return out
EOF
echo ok
```

```
ok
```

**Agent calls Bash**

```bash
cd entries/fiorilli-2024 && python - <<'EOF'
p='vita.py'; s=open(p).read()
s=s.replace('''    U["single"] = (U.isi_viol < 0.005) & (U.iso > 5) & (U.rate_npr > 0.5)
    return U, spikes, trials''','''    U["single"] = (U.isi_viol < 0.005) & (U.iso > 5) & (U.rate_npr > 0.5)
    # Variant B of the areas: rat-27's units on tetrodes named per/peri, whose tetrode_area is
    # 'unkown', counted as V2L, as Table S1 suggests (see the notebook's finding).
    U["area_alt"] = U.area.where(~((U.rat == "rat-27") & (U.area_source == "tetrode name") & (U.area == "PER")), "V2L")
    return U, spikes, trials


def load_all(sids=None, verbose=True):
    """Stream every session (about 5.5 GB of pickles, a few minutes) and keep the reduced data."""
    import time
    S = sessions()
    out = {}
    for sid in (sids if sids is not None else S.index):
        t = time.time()
        out[sid] = load_session(sid)
        if verbose:
            print(f"{sid}: {len(out[sid]['units'])} units, {len(out[sid]['trials'])} trials, {time.time() - t:.0f} s")
    return out''')
open(p,'w').write(s)
EOF
python -c "import ast;ast.parse(open('entries/fiorilli-2024/vita.py').read())"; date -u
```

```
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import ast;ast.parse(open('entries/fiorilli-2024/vita.py').read())
                         ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: 'entries/fiorilli-2024/vita.py'
Wed Dec 16 06:54:51 UTC 2026
```

**Agent calls Bash**

```bash
python -c "import ast;ast.parse(open('entries/fiorilli-2024/vita.py').read())" && echo ok; cat > $TMPDIR/py2nb.py <<'EOF'
import sys, re, nbformat
src=open(sys.argv[1]).read()
cells=[]
for block in re.split(r'^# %%', src, flags=re.M)[1:]:
    head, _, body = block.partition('\n')
    head=head.strip(); body=body.rstrip('\n')
    if head.startswith('md'):
        text='\n'.join(l[2:] if l.startswith('# ') else l[1:] if l.startswith('#') else l for l in body.split('\n'))
        cells.append(nbformat.v4.new_markdown_cell(text))
    else:
        c=nbformat.v4.new_code_cell(body)
        tags=re.findall(r'\[([^\]]+)\]', head)
        if tags: c.metadata['tags']=tags[0].split(',')
        cells.append(c)
nb=nbformat.v4.new_notebook(); nb.cells=cells
nb.metadata['kernelspec']={'name':'python3','display_name':'Python 3','language':'python'}
nbformat.write(nb, sys.argv[2])
EOF
echo done
```

```
ok
done
```

**Agent calls Bash**

```bash
cat >> entries/fiorilli-2024/vita.py <<'EOF'


# ---------------------------------------------------------------------------------------------
# Sensory modulation (Methods, Light and touch onset modulation indices)
# ---------------------------------------------------------------------------------------------

def sampling_trials(trials, data, sid):
    """V, T and VT trials of a session with sample start and retraction, with their touches."""
    T = trials[sid]
    T = T[T["mod"].isin(["V", "T", "VT"]) & T.sample_start.notna() & T.retraction.notna()].copy()
    n, first, last = touches_per_trial(data[sid], T)
    T["n_touch"], T["first_touch"], T["last_touch"] = n, first, last
    return T


def modulation(S, spikes, trials, data, measure, contrasts, n_perm, rng, sided="one"):
    """Per unit, AUROC of a trial measure between two trial types, against n_perm permutations of
    the trial-type labels. measure(T, sp) -> (values (n,), keep mask (n,)). contrasts: list of
    (a, b), AUROC of a against b. One-sided: significant when above the 95th percentile of the
    surrogates; two-sided: -1 below the 2.5th, +1 above the 97.5th percentile, else 0.
    Returns a DataFrame indexed like S with one column per contrast, and the surrogate false-positive
    rate per contrast (the fraction of surrogates beyond the bound, averaged over units)."""
    out, fp = {}, {}
    for sid, g in S.groupby("sid"):
        T = sampling_trials(trials, data, sid)
        mod = T["mod"].to_numpy()
        for i, u in g.iterrows():
            v, keep = measure(T, spikes[u.idx])
            for a, b in contrasts:
                m = np.isin(mod, [a, b]) & keep
                key = f"{a}>{b}" if sided == "one" else f"{a}~{b}"
                if (mod[m] == a).sum() < 2 or (mod[m] == b).sum() < 2:
                    out[(i, key)] = np.nan
                    continue
                auc, sur = auroc_perm(v[m], mod[m] == a, n_perm, rng)
                s = sur[:, 0]
                if sided == "one":
                    hi = np.percentile(s, 95)
                    out[(i, key)] = float(auc[0] > hi)
                    fp.setdefault(key, []).append(np.mean(s > hi))
                else:
                    lo, hi = np.percentile(s, [2.5, 97.5])
                    out[(i, key)] = -1.0 if auc[0] < lo else (1.0 if auc[0] > hi else 0.0)
                    fp.setdefault(key, []).append(np.mean((s < lo) | (s > hi)))
    R = pd.Series(out).unstack()
    return R.reindex(S.index), {k: float(np.mean(v)) for k, v in fp.items()}


def light_count(T, sp):
    """Spike count in the 200 ms after the start of sampling (light onset), reading (a)."""
    ss = T.sample_start.to_numpy()
    return counts_in(sp, ss, ss + 0.2).astype(float), np.ones(len(T), bool)


def light_conv(T, sp):
    """Mean convolved rate over the 200 ms after the start of sampling, reading (b)."""
    return rates_aligned(sp, T.sample_start.to_numpy(), 0, 0.2).mean(1), np.ones(len(T), bool)


def touch_window_a(T, sp):
    """Rate from the first to the last touch (Methods), the sampling epoch for V trials; T and VT
    trials with fewer than 3 touches left out (Methods)."""
    mod = T["mod"].to_numpy()
    w0 = np.where(mod == "V", T.sample_start, T.first_touch)
    w1 = np.where(mod == "V", T.retraction, T.last_touch)
    keep = (mod == "V") | (T.n_touch.to_numpy() >= 3)
    dur = np.maximum(w1 - w0, DT)
    keep &= np.isfinite(dur)
    return np.where(keep, counts_in(sp, np.nan_to_num(w0), np.nan_to_num(w1)) / dur, 0.0), keep


def touch_window_b(T, sp):
    """Rate from the start of sampling to retraction (Results, paragraph 4; Fig. 4a and c), T and
    VT trials with fewer than 3 touches left out."""
    mod = T["mod"].to_numpy()
    keep = (mod == "V") | (T.n_touch.to_numpy() >= 3)
    w0, w1 = T.sample_start.to_numpy(), T.retraction.to_numpy()
    return counts_in(sp, w0, w1) / np.maximum(w1 - w0, DT), keep


def touch_onset_modulation(S, spikes, data, n_perm, rng, min_onsets=30):
    """Fig. 4d and e: per unit, AUROC of spike counts in the 50 ms after against the 50 ms before
    each touch onset, against n_perm surrogates that swap the pre and post labels of each touch at
    random; significant outside the two-sided 95% interval. Sessions with at least 30 onsets."""
    rows = {}
    n_on = {}
    for sid, g in S.groupby("sid"):
        on, _ = touch_onsets(data[sid])
        n_on[sid] = len(on)
        if len(on) < min_onsets:
            continue
        for i, u in g.iterrows():
            sp = spikes[u.idx]
            post = counts_in(sp, on, on + 0.05)
            pre = counts_in(sp, on - 0.05, on)
            auc = auroc(post, pre)
            sur = []
            for _ in range(n_perm):
                sw = rng.random(len(on)) < 0.5
                sur.append(auroc(np.where(sw, pre, post), np.where(sw, post, pre)))
            lo, hi = np.percentile(sur, [2.5, 97.5])
            rows[i] = dict(auc=auc, sig=float((auc < lo) or (auc > hi)))
    return pd.DataFrame(rows).T.reindex(S.index), n_on
EOF
python -c "import ast;ast.parse(open('entries/fiorilli-2024/vita.py').read())" && echo ok
```

```
ok
```

**Agent calls Bash**

```bash
cat > $TMPDIR/nb1.py <<'EOF'
# %% md
# # Fiorilli et al. (2024) on EBRAINS dataset 10.25493/AM91-2D
#
# **Paper.** Fiorilli, Marchesi, Ruikes, Huis in 't Veld, Buckton, Quintero, Reiten, Bjaalie & Pennartz (2024), "Neural correlates of object identity and reward outcome in the sensory cortical-hippocampal hierarchy: coding of motivational information in perirhinal cortex", Cerebral Cortex 34, bhae002, doi:10.1093/cercor/bhae002.
#
# **Dataset.** EBRAINS "Sensory, perirhinal and hippocampal tetrode recordings during visual, tactile and visuotactile discrimination task in the freely moving rat", DOI 10.25493/AM91-2D, Knowledge Graph id d406a98c-ae5c-4fb3-9f0c-4cf4de9b1094, version v1. The paper cites this DOI (Data Availability Statement) and v1 is the only published version, so it is pinned. Files are streamed from the EBRAINS data proxy into memory. The proxy's `/public/datasets/<id>` route answered 504 for every request on 2026-12-16; its `/buckets/d-<id>` route serves the same objects anonymously (same names and ETags), and is used.
#
# **Text the claims were written from.** The version of record (PMC10847907), its Methods and figure legends, and Supplementary Table 1; claims file `claims/fiorilli-2024.yaml`.
#
# **Claims.** 36 claims. Tested here: unit-counts, fig1d-above-chance, fig1d-multisensory-better, fig1e-multisensory-regardless-of-touches, fig2d-per-no-sampling-preference, fig2c-sensory-choice-phase, fig2e-per-post-npr-preference, fig3d-light-onset-v2l-hpc, fig3d-light-onset-absent-s1bf-per, fig3e-v2l-touch-suppresses-light, fig4c-touch-s1bf-hpc, fig4c-touch-absent-v2l-per, fig4e-touch-onset-s1bf-only, hpc-subfields-pooled, fig8b-per-no-choice-at-turn, fig8d-choice-peaks-after-npr-in-per, per-choice-cells-around-npr, fig9a-licking-defines-iop, fig10d-per-outcome-earliest, fig10f-per-outcome-in-iop, fig10g-per-omission-majority, fig10h-per-choice-and-outcome-in-iop. Analysed but blocked (the procedure's chance level is far from the paper's): fig5f-v2l-visual-object-cells, fig5f-no-object-cells-other-areas, v2l-object-auroc-control. Blocked without analysis: v2l-object-a-preference (object labels A and B not in the files); the ten population-decoding claims (fig6a, fig6b, fig6c, fig6f, fig6e x2, fig7b, fig7c, per-no-object-multisensory, fig8c), too large for the time limit (estimate below).

# %%
import time, resource, zlib
import numpy as np
import pandas as pd
from scipy import stats
import matplotlib.pyplot as plt
import vita

T0 = time.time()
KEY = "fiorilli-2024"
def seed(cid):
    return zlib.crc32(f"{KEY}/{cid}".encode())
files = pd.DataFrame(vita.list_files())
print(len(files), "files,", round(files.bytes.sum() / 1e9, 2), "GB")
print(files[files.name.str.endswith(".pkl")].shape[0], "session pickles;",
      files[files.name.str.endswith(".nio")].shape[0], "LFP files (not used)")
data = vita.load_all()
U, spikes, trials = vita.prepare(data)
print(f"loaded in {time.time() - T0:.0f} s, peak memory {resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6:.1f} GB")

# %% md
# ## Data check
#
# What the files hold: one neo Block per session with spike trains (annotated with tetrode, area labels and cluster metrics), event channels (raw TTLs, and processed events: trial start and end, light, sample start, retraction, poke, touches per video frame), a `trial_meta` event whose array annotations are the trial table (modality, correct, object, choice), noise epochs and the DeepLabCut tracking. The LFP files are not used.

# %% [sanity]
TT = pd.concat(trials.values())
print("sessions per rat:", TT.groupby("sid").size().groupby(lambda s: s.split("_")[0]).size().to_dict(),
      "total", TT.sid.nunique())
print("\ntrials per session and modality code (trial_meta 'modality'):")
print(pd.crosstab(TT.sid, TT["modality"]).to_string())
print("\nmodality code -> visual_start present, any touch frame labelled with the trial, sample_start present:")
tl_all = {sid: set(d["touch"]["touch"][1]) for sid, d in data.items()}
TT["has_touch"] = [tid in tl_all[s] for tid, s in zip(TT.index, TT.sid)]
print(TT.groupby("modality")[["visual_start", "sample_start"]].agg(lambda x: x.notna().mean()).join(
    TT.groupby("modality").has_touch.mean()).round(3).to_string())
print("\nobject x choice x correct (each object tied to one side):")
print(pd.crosstab(TT.object, [TT.choice, TT.correct]).to_string())
ok = TT[["sample_start", "retraction", "poke"]].notna().all(axis=1)
print("\ntrials with sample start, retraction and poke:", int(ok.sum()), "of", len(TT),
      "; in order:", int(((TT.sample_start < TT.retraction) & (TT.retraction < TT.poke))[ok].sum()))
d_ = TT[ok]
print("durations (s) sample start->retraction, retraction->poke: medians",
      round((d_.retraction - d_.sample_start).median(), 3), round((d_.poke - d_.retraction).median(), 3),
      "ranges", round((d_.retraction - d_.sample_start).min(), 3), round((d_.retraction - d_.sample_start).max(), 3),
      round((d_.poke - d_.retraction).min(), 3), round((d_.poke - d_.retraction).max(), 3))
print("\nunits:", len(U), "; spike times sorted in file:",
      all(np.all(np.diff(d["units"][j]["spikes"]) >= 0) for d in data.values() for j in range(len(d["units"]))),
      "; spike time range (s):", round(min(s.min() for s in spikes if len(s)), 2), round(max(s.max() for s in spikes if len(s)), 1))
print("unit time unit in files:", set(u["spike_units"] for d in data.values() for u in d["units"]))
print("units per rat and area label used (area, from:", U.area_source.unique().tolist(), "):")
print(pd.crosstab([U.rat], U.area.fillna("left out")).to_string())
print("\nisolation distance range", round(U.iso.min(), 1), round(U.iso.max(), 1),
      "; ISI violation fraction range", round(U.isi_viol.min(), 4), round(U.isi_viol.max(), 3),
      "; rate -8..+5 s around NPR (Hz) range", round(U.rate_npr.min(), 2), round(U.rate_npr.max(), 1))
fr = np.array([u.get("firing_rate", np.nan) for d in data.values() for u in d["units"]])
print("files' firing_rate against spikes / recording span: median ratio",
      round(np.nanmedian(fr / (U.n_spikes / np.array([u["t_stop"] - u["t_start"] for d in data.values() for u in d["units"]]))), 3))
# Clock check: a contrast that only holds if spikes and the trial table share a clock.
# V2L units, rate in the 200 ms after sample start, visual against tactile trials; the same 2 s
# earlier (before the trial's sampling) as the control. And licks against the poke time.
S_all = U[U.single & U.area.notna()]
res = []
for sid, g in S_all[S_all.area == "V2L"].groupby("sid"):
    T = trials[sid]; T = T[T["mod"].isin(["V", "T"]) & T.sample_start.notna()]
    for _, u in g.iterrows():
        for sh in (0, -2.0):
            c = vita.counts_in(spikes[u.idx], T.sample_start + sh, T.sample_start + sh + 0.2) / 0.2
            res.append(dict(shift=sh, sid=sid, d=c[T["mod"] == "V"].mean() - c[T["mod"] == "T"].mean()))
res = pd.DataFrame(res)
for sh, g in res.groupby("shift"):
    t, p = stats.ttest_1samp(g.d, 0)
    print(f"V2L rate V - T in 200 ms from sample start {sh:+.0f} s: mean {g.d.mean():.2f} Hz over {len(g)} units, t = {t:.2f}, p = {p:.2g}")
lat = []
for sid, d in data.items():
    L = vita.licks(d); T = trials[sid]; T = T[T.poke.notna()]
    for side in "LR":
        Ts = T[T.choice == side]
        i = np.searchsorted(L[side], Ts.poke.to_numpy())
        ok_ = i < len(L[side])
        lat.extend((L[side][i[ok_]] - Ts.poke.to_numpy()[ok_]).tolist())
lat = np.array(lat)
print(f"first lick on the chosen side after the poke: median {np.median(lat):.3f} s, 5-95% {np.percentile(lat, 5):.3f} to {np.percentile(lat, 95):.2f} s, n = {len(lat)}")
EOF
cd $TMPDIR && . venv/bin/activate && python py2nb.py nb1.py t.ipynb && echo ok
```

```
ok
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cat > $TMPDIR/devrun.py <<'EOF'
import sys, re, pickle, os
sys.path.insert(0,'entries/fiorilli-2024')
os.chdir('entries/fiorilli-2024')
import matplotlib; matplotlib.use('Agg')
code=''
for f in sys.argv[1:]:
    src=open(f).read()
    for block in re.split(r'^# %%', src, flags=re.M)[1:]:
        head,_,body=block.partition('\n')
        if head.strip().startswith('md'): continue
        code+=body+'\n'
code=code.replace('data = vita.load_all()',"data = pickle.load(open('/tmp/claude-1001/cache.pkl','rb'))")
code=code.replace('files = pd.DataFrame(vita.list_files())','files = pd.DataFrame(vita.list_files()) if 0 else pd.DataFrame({"name":["a.pkl"],"bytes":[1]})')
exec(compile('import pickle\n'+code,'nb','exec'),{'__name__':'__main__'})
EOF
cd $TMPDIR && . venv/bin/activate && python devrun.py nb1.py 2>&1 | tail -80
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/devrun.py", line 7, in <module>
    src=open(f).read()
        ~~~~^^^
FileNotFoundError: [Errno 2] No such file or directory: 'nb1.py'
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && sed -i "s|src=open(f).read()|src=open(os.path.join('/tmp/claude-1001',f)).read()|" devrun.py && . venv/bin/activate && python devrun.py nb1.py 2>&1 | tail -80
```

```
1 files, 0.0 GB
1 session pickles; 0 LFP files (not used)
loaded in 1 s, peak memory 1.1 GB
sessions per rat: {'rat-14': 7, 'rat-16': 10, 'rat-26': 4, 'rat-27': 4} total 25

trials per session and modality code (trial_meta 'modality'):
modality        M   P    T   V
sid                           
rat-14_190130  24   9   34  39
rat-14_190131  22   6   53  25
rat-14_190202  32  10   40  28
rat-14_190204  24   3   27  25
rat-14_190205  29   4   30  21
rat-14_190206  21   5   27  44
rat-14_190207  25   9   22  18
rat-16_181012  32   5   37  47
rat-16_181013  31  13   27  72
rat-16_181015  22   6   27  51
rat-16_181016  33  16   39  31
rat-16_181021  53  15   42  51
[... 50 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/nb2.py <<'EOF'
# %% md
# ## Problems found in the data
#
# Each cell below loads only what it needs and prints the values that show the problem.

# %% [finding-sessions]
# The paper reports 27 sessions from 4 rats; the dataset holds 25 (sessions_df.csv and the pickles).
S_df = vita.sessions()
print(len(S_df), "sessions:", S_df.groupby("animal").size().to_dict())

# %% [finding-area-labels]
# Area labels per unit: rat-16 has no `tetrode_area` (only `area`, with subregions and areas outside
# the paper's four); rat-27 has `tetrode_area` 'unkown' for most units, which carry only a tetrode name.
lab = pd.DataFrame([dict(rat=d["rat"], tetrode_area=u.get("tetrode_area", "(missing)"), area=u.get("area", "(missing)"),
                         tetrode=str(u.get("tetrode")).rstrip("0123456789"))
                    for d in data.values() for u in d["units"]])
print(pd.crosstab([lab.rat, lab.tetrode_area], lab.tetrode).to_string())

# %% [finding-unit-counts]
# All units per rat and area in the files against Supplementary Table S1 ("single-units and mixed
# single-units"; rats are numbered 1 to 4 in the table, not named). Areas from the files' labels
# (tetrode_area, or area for rat-16, or the tetrode name for rat-27's 'unkown' units), HPC kept for
# rat-14 and rat-16 only. Neither the per-rat totals nor the areas match one-to-one.
counts = pd.crosstab(U.rat, U.area).reindex(columns=vita.AREAS).fillna(0).astype(int)
counts["total (paper's areas)"] = counts.sum(axis=1)
counts["total (all units)"] = U.groupby("rat").size()
print(counts.to_string())
print("Table S1 (rats 1 to 4): S1BF/V2L/PER/HPC = 72/57/45/78 (252), 85/136/106/229 (556), 16/218/11/0 (245), 30/78/95/0 (203)")

# %% [finding-object-codes]
# trial_meta 'object' takes the values -2, -1, 1, 2; only two objects are described. -2 goes with
# the side of -1 and 2 with the side of 1 in correct trials.
oc = pd.concat([trials[s].assign(sid=s) for s in trials])
print(pd.crosstab(oc.sid, oc.object).loc[lambda x: (x[-2] > 0) | (x[2] > 0)].to_string() if (oc.object.abs() == 2).any() else "none")
print(pd.crosstab(oc.object, [oc.choice, oc.correct]).to_string())

# %% md
# The analyses below take sign(object) as the object (-2 with -1, 2 with 1), as the correct
# choices put them on the same side. Areas are as in the finding above (variant A); variant B counts
# rat-27's 'unkown' units on tetrodes named per/peri as V2L, which brings the area totals close to
# the paper's (unit-counts). Results are given under both.

# %%
for s in trials:
    trials[s]["object"] = np.sign(trials[s]["object"]).astype(int)
S_all = U[U.single & U.area.notna()].copy()
def prop_table(S, col, p0, bonf, areas=vita.AREAS, area_col="area", value=1.0):
    """Proportion of units with S[col] == value per area, one-sided z-test against p0 (observed
    proportion in the SE), p times the Bonferroni family size (uncapped, as the paper prints)."""
    rows = []
    for a in areas:
        x = S.loc[S[area_col] == a, col].dropna()
        k, n = int((x == value).sum()), len(x)
        z, p = vita.ztest_prop(k, n, p0, bonf) if n else (np.nan, np.nan)
        rows.append(dict(area=a, k=k, n=n, pct=round(100 * k / n, 1) if n else np.nan, z=round(z, 2), p=round(p, 4)))
    return pd.DataFrame(rows).set_index("area")

# %% md
# ## unit-counts
#
# > Single units were recorded in 27 sessions from 4 rats, 91 in S1BF, 279 in V2L and 191 in PER, and 179 in HPC from 2 of the rats (CA1 59, CA3 88, DG 32).
#
# Single units by the Methods' criteria, computed from the spikes (ISI violations under 1.2 ms below 0.5%, the files' `isolation_distance` above 5, mean rate above 0.5 Hz from 8 s before to 5 s after the NPR). All curated units: every unit in the files (cluster groups good and mua).

# %% [claim:unit-counts]
exp_single = dict(S1BF=91, V2L=279, PER=191, HPC=179)
exp_all = dict(S1BF=203, V2L=488, PER=257, HPC=307)
print("sessions:", TT.sid.nunique(), "(expected 27)")
print("cluster groups:", U.cluster_group.value_counts().to_dict())
for acol in ("area", "area_alt"):
    print(f"\nareas {'A (files labels)' if acol == 'area' else 'B (rat-27 per/peri tetrodes as V2L)'}:")
    t = pd.DataFrame({"single": U[U.single].groupby(acol).size(), "expected single": pd.Series(exp_single),
                      "all units": U.groupby(acol).size(), "expected all": pd.Series(exp_all)}).reindex(vita.AREAS)
    t["single within 10%"] = (t["single"] - t["expected single"]).abs() <= 0.1 * t["expected single"]
    t["all within 10%"] = (t["all units"] - t["expected all"]).abs() <= 0.1 * t["expected all"]
    print(t.to_string())
print("\nHPC single units by subregion (rat-16 only has subregion labels):", U[U.single].subregion.value_counts().to_dict(),
      "; expected CA1 59, CA3 88, DG 32")
print("single units per rat and area (A):"); print(pd.crosstab(U[U.single].rat, U[U.single].area).to_string())
print("Table S1 single units, rats 1-4: 35/34/40/37, 41/51/76/143, 2/140/3/0, 13/54/72/0")
print("criteria passed: ISI", round((U.isi_viol < 0.005).mean(), 3), "isolation", round((U.iso > 5).mean(), 3),
      "rate", round((U.rate_npr > 0.5).mean(), 3), "; the files' own good_unit flag:", int(U.good_unit.sum()))

# %% md
# **Result: not reproduced.** The dataset holds 25 sessions, not 27. Under the files' area labels only S1BF single units (88) are within 10% of the paper (91); V2L 129, PER 302 and HPC 124 are not, nor are the all-unit counts except S1BF. Counting rat-27's per/peri tetrodes as V2L (variant B) brings V2L to 243 single and 456 all units and PER to 188 single and 271 all, so that PER and the all-unit counts of V2L and PER fall within 10%, but V2L single units and HPC stay outside.

# %% md
# ## fig1d-above-chance
#
# > Rats discriminated the objects above chance in visual, tactile and multisensory trials, but not in catch trials without object information.
#
# Modality codes: M is multisensory (VT), P the catch trials (no light, no sample start), checked in the data check. Per session fraction correct; 1-sample t-test, Bonferroni over 4 types.

# %% [claim:fig1d-above-chance]
perf = TT.assign(correct=TT.correct.astype(int)).groupby(["sid", "mod"]).correct.mean().unstack()[["V", "T", "VT", "catch"]]
print(perf.describe().round(3).to_string())
print("sessions with catch trials:", int(perf["catch"].notna().sum()), "(rat-27 has none)")
for ref_name, ref in (("(a) 0.5", 0.5), ("(b) mean catch", perf["catch"].mean())):
    print("\nreference", ref_name, round(ref, 3))
    for m in (["V", "T", "VT", "catch"] if ref_name.startswith("(a)") else ["V", "T", "VT"]):
        x = perf[m].dropna(); t, p = stats.ttest_1samp(x, ref)
        print(f"  {m}: mean {x.mean():.3f}, n = {len(x)}, T({len(x) - 1}) = {t:.2f}, p x 4 = {min(p * 4, 1):.2g}")
print("\nper rat mean fraction correct:"); print(perf.groupby(lambda s: s.split("_")[0]).mean().round(3).to_string())

# %% md
# **Result: reproduced.** V, T and VT are above 0.5 (T = 14.0, 15.3 and 26.1 over 25 sessions, corrected p < 1e-11) and catch trials are not (mean 0.528, T(20) = 0.61, corrected p > 1). The sessions number 25, not 28 as the paper's 27 degrees of freedom imply, and catch trials exist in 21.

# %% md
# ## fig1d-multisensory-better
#
# > Performance was higher in multisensory than in visual (P = 0.001) and tactile (P = 0.034) trials.

# %% [claim:fig1d-multisensory-better]
from statsmodels.stats.multicomp import pairwise_tukeyhsd
for groups in (["V", "T", "VT", "catch"], ["V", "T", "VT"]):
    L = perf[groups].melt(ignore_index=False).dropna()
    F = stats.f_oneway(*[perf[g].dropna() for g in groups])
    print(groups, f"F = {F.statistic:.2f}, p = {F.pvalue:.2g}")
    print(pairwise_tukeyhsd(L.value, L["mod"]).summary())

# %% md
# **Result: reproduced.** VT is above V and T under both readings (with catch: Tukey p = 0.0008 and 0.0043; without: p < 0.001 for both; F = 28.6 and 23.9).

# %% md
# ## fig1e-multisensory-regardless-of-touches
#
# > Multisensory sampling improved performance over tactile sampling regardless of the number of touches during sampling.
#
# Touch epochs: runs of consecutive touch frames (the files' `touch` event has one time per 2 ms video frame with a touch) between sample start and retraction.

# %% [claim:fig1e-multisensory-regardless-of-touches]
rows = []
for sid in trials:
    T = vita.sampling_trials(trials, data, sid)
    T = T[T["mod"].isin(["T", "VT"])]
    rows.append(pd.DataFrame(dict(sid=sid, mod=T["mod"], n=T.n_touch, correct=T.correct.astype(int))))
R1e = pd.concat(rows)
print("trials per touch count:"); print(pd.crosstab(R1e["mod"], R1e.n).to_string())
shared = sorted(set(R1e[R1e["mod"] == "T"].n) & set(R1e[R1e["mod"] == "VT"].n))
lo_, hi_ = min(shared), max(R1e[R1e["mod"] == "VT"].n.max(), 0)
hi_ = min(R1e[R1e["mod"] == "VT"].n.max(), R1e[R1e["mod"] == "T"].n.max())
grid = np.arange(lo_, hi_ + 1)
fits = {}
for reading in ("a", "b"):
    print(f"\nreading ({reading}) {'trials pooled' if reading == 'a' else 'per session fraction correct per count'}; shared range {lo_} to {hi_} touches")
    for m in ("T", "VT"):
        g = R1e[(R1e["mod"] == m) & R1e.n.between(lo_, hi_)]
        if reading == "a":
            x, y = g.n.to_numpy(float), g.correct.to_numpy(float)
        else:
            a = g.groupby(["sid", "n"]).correct.mean().reset_index(); x, y = a.n.to_numpy(float), a.correct.to_numpy(float)
        lr = stats.linregress(x, y)
        X = np.c_[np.ones_like(x), x]; res_ = y - X @ [lr.intercept, lr.slope]
        s2 = res_ @ res_ / (len(x) - 2); C = s2 * np.linalg.inv(X.T @ X)
        Xg = np.c_[np.ones_like(grid), grid]; yhat = Xg @ [lr.intercept, lr.slope]
        se = np.sqrt(np.einsum("ij,jk,ik->i", Xg, C, Xg)); tq = stats.t.ppf(0.975, len(x) - 2)
        fits[(reading, m)] = (yhat, yhat - tq * se, yhat + tq * se)
        print(f"  {m}: n = {len(x)}, slope {lr.slope:.4f}, intercept {lr.intercept:.3f}, fit at {lo_}: {yhat[0]:.3f}, at {hi_}: {yhat[-1]:.3f}")
    d = fits[(reading, "VT")][0] - fits[(reading, "T")][0]
    print(f"  VT fit minus T fit over {lo_}..{hi_}: min {d.min():.3f}, max {d.max():.3f}; VT above T at every count: {bool((d > 0).all())}")
fig, ax = plt.subplots(figsize=(4, 3))
for m, c in (("T", "C0"), ("VT", "C1")):
    y, l, h = fits[("a", m)]; ax.plot(grid, y, c, label=m); ax.fill_between(grid, l, h, color=c, alpha=0.3)
ax.set_xlabel("touch epochs during sampling"); ax.set_ylabel("fraction correct"); ax.legend(); plt.show()
print("plotted fits range", round(min(min(v[1]) for v in fits.values()), 3), "to", round(max(max(v[2]) for v in fits.values()), 3))
EOF
cd $TMPDIR && . venv/bin/activate && python devrun.py nb1.py nb2.py 2>&1 | sed -n '/finding/,$p' | head -5; python devrun.py nb1.py nb2.py 2>&1 | tail -95
```

```
1       477     0    0  1280
 2        16     0    0    27
sessions: 25 (expected 27)
cluster groups: {'good': 1148, 'mua': 65}

areas A (files labels):
      single  expected single  all units  expected all  single within 10%  all within 10%
S1BF      88               91        177           203               True           False
V2L      129              279        250           488              False           False
PER      302              191        477           257              False           False
HPC      124              179        220           307              False           False

areas B (rat-27 per/peri tetrodes as V2L):
      single  expected single  all units  expected all  single within 10%  all within 10%
S1BF      88               91        177           203               True           False
V2L      243              279        456           488              False            True
PER      188              191        271           257               True            True
HPC      124              179        220           307              False           False

HPC single units by subregion (rat-16 only has subregion labels): {'CA3': 47, 'CA1': 40, 'DG': 21} ; expected CA1 59, CA3 88, DG 32
[... 76 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cat >> $TMPDIR/nb2.py <<'EOF'

# %% md
# **Result: reproduced.** Over 0 to 21 touches, the range shared by both trial types, the multisensory fit lies above the tactile fit at every count under both readings (by 0.09 to 0.19 pooled, 0.11 to 0.18 per session). Above about 12 touches few VT trials remain (fewer than 10 per count).
EOF
cat > $TMPDIR/nb3.py <<'EOF'
# %% md
# ## fig2d-per-no-sampling-preference
#
# > PER cells did not preferentially discharge during object sampling (6.7% of cells peaked then, not above chance).
#
# Per single unit, the rate warped linearly between sample start, retraction and NPR to their median times over all trials (V, T and VT trials with the three events in order), averaged over the unit's trials; the time of its peak. Axis (a): 8 s before to 5 s after the median NPR. Axis (b): from the start of sampling, 8 s long (the axis length the paper's Z values imply for the 1 s after the NPR; claims file). Chance is each epoch's share of the axis.

# %% [claim:fig2d-per-no-sampling-preference]
ok = TT[["sample_start", "retraction", "poke"]].notna().all(axis=1) & (TT.sample_start < TT.retraction) & (TT.retraction < TT.poke) & TT["mod"].isin(["V", "T", "VT"])
TW = TT[ok]
rel = TW[["sample_start", "retraction", "poke"]].to_numpy(); rel = rel - rel[:, [0]]
med = np.median(rel, axis=0)
print("trials", len(TW), "; median retraction and NPR after sample start (s):", med[1:].round(3))
axes_ = {"a": np.arange(med[2] - 8, med[2] + 5, 0.01) + 0.005, "b": np.arange(0, 8, 0.01) + 0.005}
peak = {k: np.full(len(U), np.nan) for k in axes_}
for i, u in S_all.iterrows():
    an = TW[TW.sid == u.sid][["sample_start", "retraction", "poke"]].to_numpy()
    for k, g in axes_.items():
        peak[k][i] = g[np.argmax(vita.warped_rates(spikes[u.idx], an, med, g).mean(0))]
epochs = {"sampling": (0, med[1]), "choice": (med[1], med[2]), "post-NPR 1 s": (med[2], med[2] + 1)}
ep_res = {}
for k, g in axes_.items():
    L_ = g[-1] - g[0] + 0.01
    for e, (a, b) in epochs.items():
        S_all[f"pk_{k}_{e}"] = ((peak[k][S_all.index] >= a) & (peak[k][S_all.index] < b)).astype(float)
        for acol in ("area", "area_alt"):
            ep_res[(k, e, acol)] = prop_table(S_all, f"pk_{k}_{e}", (b - a) / L_, 4, area_col=acol)
def show_ep(e):
    for k in axes_:
        L_ = axes_[k][-1] - axes_[k][0] + 0.01; a, b = epochs[e]
        for acol in ("area", "area_alt"):
            print(f"axis ({k}), {e}, chance {(b - a) / L_:.3f}, areas {'A' if acol == 'area' else 'B'}:")
            print(ep_res[(k, e, acol)].to_string())
show_ep("sampling")
for k in axes_:
    print(f"per rat, PER, axis ({k}):", S_all[S_all.area == "PER"].groupby("rat")[f"pk_{k}_sampling"].agg(["mean", "size"]).round(3).to_dict("index"))

# %% md
# ## fig2c-sensory-choice-phase
#
# > Most cells in S1BF (0.40) and V2L (0.39) discharged most strongly during the choice phase, above chance.

# %% [claim:fig2c-sensory-choice-phase]
show_ep("choice")

# %% md
# ## fig2e-per-post-npr-preference
#
# > PER cells preferentially discharged in the second after the NPR (28.1% of cells), above chance, while S1BF (17.6%), V2L (17.2%) and HPC (11.3%) did not.

# %% [claim:fig2e-per-post-npr-preference]
show_ep("post-NPR 1 s")
fig, ax = plt.subplots(1, 4, figsize=(12, 2.5), sharex=True)
for j, a in enumerate(vita.AREAS):
    ax[j].hist(peak["b"][S_all[S_all.area == a].index], bins=np.arange(0, 8.01, 0.2)); ax[j].set_title(a)
    for m in med: ax[j].axvline(m, color="k", lw=0.5)
    ax[j].axvline(med[2] + 1, color="r", lw=0.5)
ax[0].set_xlabel("peak time on warped axis (b), s from sample start"); plt.show()
print("all peaks inside the plotted axis (0 to 8 s)")
EOF
cd $TMPDIR && . venv/bin/activate && python devrun.py nb1.py nb2.py nb3.py 2>&1 | sed -n '/^trials 29/,$p'
```

```
Wed Dec 16 06:57:18 UTC 2026
trials 2974 ; median retraction and NPR after sample start (s): [0.32  1.584]
axis (a), sampling, chance 0.025, areas A:
       k    n  pct     z       p
area                            
S1BF   3   88  3.4  0.49  1.2475
V2L   11  129  8.5  2.47  0.0272
PER   27  302  8.9  3.95  0.0002
HPC   12  124  9.7  2.72  0.0131
axis (a), sampling, chance 0.025, areas B:
       k    n   pct     z       p
area                             
S1BF   3   88   3.4  0.49  1.2475
V2L   19  243   7.8  3.11  0.0037
PER   19  188  10.1  3.48  0.0010
HPC   12  124   9.7  2.72  0.0131
axis (b), sampling, chance 0.040, areas A:
       k    n   pct     z       p
area                             
S1BF  10   88  11.4  2.18  0.0589
[... 70 more lines not kept]
```

**Agent calls Bash**

```bash
cat >> $TMPDIR/nb3.py <<'EOF'

# %% md
# **Result (fig2d): not reproduced.** PER cells peak during sampling in 8.9% (axis a, chance 0.025, Z = 3.95, corrected p = 0.0002) and 13.9% (axis b, chance 0.040, Z = 4.98) of cells, significantly above chance under both axes and both area variants (10.1% and 15.4% under B). Under axis (a), 8.9% is outside 6.7 ± 0.67; under (b) the S1BF and V2L fractions (11.4%, 14.0%) are near the paper's 11.8 and 11.9 but PER is not. The median sampling epoch is 0.32 s, so no 8 s axis gives the 0.12 chance the paper's Z implies for sampling.
#
# **Result (fig2c): partially reproduced.** S1BF and V2L cells peak in the choice phase above chance under every reading (Z 6.1 to 9.2). The S1BF fraction is within tolerance under axis (a) (0.420) but V2L is above it (0.457, tolerance 0.351 to 0.429); under axis (b) both are above (0.511, 0.512); under areas B with axis (a) V2L is 0.350, just below. No reading puts both within tolerance.
#
# **Result (fig2e): partially reproduced.** PER cells peak in the second after the NPR above chance under every reading (19.2% and 23.2%, Z 4.4 to 5.1), but below 28.1 ± 2.8 (and 29.4 ± 2.9), and S1BF is also above chance (23.9%, 25.0%, corrected p 0.0007 and 0.014), against the paper. V2L is above chance under axis (a) and not under (b); HPC is not under either.
EOF
cat > $TMPDIR/nb4.py <<'EOF'
# %% md
# ## fig3d-light-onset-v2l-hpc
#
# > Significant proportions of V2L and HPC cells responded to light onset during object sampling, both without touch (V > T) and with touch (VT > T).
#
# Per single unit, rate in the 200 ms after sample start (light onset in V and VT trials), (a) spike count or (b) mean convolved rate; AUROC of V against T and VT against T; 1000 permutations of the labels; significant above the one-sided 95% bound. All V, T and VT trials with sample start and retraction. Denominator reading (b), units with trials of all three types in their session, is the same set as (a) here: every session has V, T and VT trials (data check). p0 (a) 0.05, (b) the mean surrogate fraction. Bonferroni (a) 4, (b) 8. The result is computed under the claim's seed and four more.

# %% [claim:fig3d-light-onset-v2l-hpc]
def run_seeds(cid, fn):
    out = {}
    for k in (0, 1000, 2000, 3000, 4000):
        out[k] = fn(np.random.default_rng(seed(cid) + k))
    return out
t0 = time.time()
light = {}
for rd, meas in (("count", vita.light_count), ("conv", vita.light_conv)):
    light[rd] = run_seeds("fig3d-light-onset-v2l-hpc",
                          lambda rng: vita.modulation(S_all, spikes, trials, data, meas, [("V", "T"), ("VT", "T")], 1000, rng))
print(f"{time.time() - t0:.0f} s")
def light_tables(rd, k=0, areas=vita.AREAS, acol="area"):
    R, fp = light[rd][k]
    S = S_all.join(R)
    out = {}
    for c in ("V>T", "VT>T"):
        for p0n, p0 in (("0.05", 0.05), ("surrogate", fp[c])):
            for bonf in (4, 8):
                out[(c, p0n, bonf)] = prop_table(S, c, p0, bonf, areas=areas, area_col=acol)
    return out, fp
for rd in ("count", "conv"):
    tabs, fp = light_tables(rd)
    print(f"\nrate reading: {rd}; surrogate fractions {dict((k, round(v, 3)) for k, v in fp.items())}")
    for c in ("V>T", "VT>T"):
        t = tabs[(c, "0.05", 4)][["k", "n", "pct", "z", "p"]].rename(columns={"p": "p x4"})
        t["p x8"] = tabs[(c, "0.05", 8)]["p"]; t["z (p0 surr)"] = tabs[(c, "surrogate", 4)]["z"]; t["p x8 (p0 surr)"] = tabs[(c, "surrogate", 8)]["p"]
        print(c); print(t.to_string())
    tB, _ = light_tables(rd, acol="area_alt")
    print("areas B, V>T and VT>T (p0 0.05, x4):"); print(pd.concat({c: tB[(c, "0.05", 4)][["pct", "z", "p"]] for c in ("V>T", "VT>T")}, axis=1).to_string())
seed_pct = pd.DataFrame({k: S_all.join(light["count"][k][0]).groupby("area")[["V>T", "VT>T"]].mean().stack() * 100 for k in light["count"]}).round(1)
print("\nseed sensitivity, % significant (count reading), seeds +0..+4000:"); print(seed_pct.to_string())
print("per rat (count, V>T, %):", (S_all.join(light["count"][0][0]).groupby(["area", "rat"])["V>T"].mean() * 100).round(1).to_dict())

# %% md
# ## fig3d-light-onset-absent-s1bf-per
#
# > S1BF and PER cells were not modulated by light onset above chance (S1BF 6.8%, PER 5.9% for VT > T).

# %% [claim:fig3d-light-onset-absent-s1bf-per]
for rd in ("count", "conv"):
    tabs, fp = light_tables(rd, areas=["S1BF", "PER"])
    for c in ("V>T", "VT>T"):
        print(rd, c, "p0 0.05:", tabs[(c, "0.05", 4)][["k", "n", "pct", "z", "p"]].to_dict("index"))
        print(rd, c, "p0 surrogate, x8:", tabs[(c, "surrogate", 8)][["pct", "z", "p"]].to_dict("index"))
    tB, _ = light_tables(rd, areas=["S1BF", "PER"], acol="area_alt")
    print(rd, "areas B VT>T / V>T p0 0.05 x4:", tB[("VT>T", "0.05", 4)][["pct", "p"]].to_dict("index"), tB[("V>T", "0.05", 4)][["pct", "p"]].to_dict("index"))
print("seed sensitivity:"); print(seed_pct.loc[["S1BF", "PER"]].to_string())

# %% md
# ## fig3e-v2l-touch-suppresses-light
#
# > Among light-responsive V2L cells, a significant proportion (10.9%) had light responses suppressed by concurrent touch; enhancement in V2L (4.4%) and suppression (21.1%) or enhancement (10.5%) in HPC were not significant.
#
# Among cells significant for V > T (fig3d, claim seed, each rate reading), AUROC of VT against V in the same window, 1000 permutations, two-sided 95% interval. p0 (a) 0.025 per direction, (b) the surrogate fraction per direction (half the two-sided surrogate fraction). Bonferroni over 4.

# %% [claim:fig3e-v2l-touch-suppresses-light]
e3 = {}
for rd, meas in (("count", vita.light_count), ("conv", vita.light_conv)):
    sel = S_all.join(light[rd][0][0])
    sel = sel[sel["V>T"] == 1]
    e3[rd] = run_seeds("fig3e-v2l-touch-suppresses-light",
                       lambda rng: vita.modulation(sel, spikes, trials, data, meas, [("VT", "V")], 1000, rng, sided="two"))
    for k in e3[rd]:
        R, fp = e3[rd][k]
        S = sel.join(R)
        if k == 0:
            print(f"\nrate reading {rd}: surrogate two-sided fraction {fp['VT~V']:.3f}")
            for p0n, p0 in (("0.025", 0.025), ("surrogate/2", fp["VT~V"] / 2)):
                for direction, val in (("suppressed", -1.0), ("enhanced", 1.0)):
                    print(p0n, direction); print(prop_table(S, "VT~V", p0, 4, areas=["V2L", "HPC"], value=val).to_string())
        print(f"seed +{k}: V2L suppressed {100 * (S[S.area == 'V2L']['VT~V'] == -1).mean():.1f}%, HPC suppressed {100 * (S[S.area == 'HPC']['VT~V'] == -1).mean():.1f}%, V2L enhanced {100 * (S[S.area == 'V2L']['VT~V'] == 1).mean():.1f}%, HPC enhanced {100 * (S[S.area == 'HPC']['VT~V'] == 1).mean():.1f}%")

# %% md
# ## fig4c-touch-s1bf-hpc
#
# > On the coarse time scale of the sampling epoch, significant proportions of S1BF and HPC cells responded to whisker touch, with and without light.
#
# AUROC of T against V and VT against V on the rate in the window, 1000 permutations, one-sided 95% bound; T and VT trials with fewer than 3 touch epochs left out. Window (a) first to last touch (sampling epoch for V trials), (b) sample start to retraction. Bonferroni over 8.

# %% [claim:fig4c-touch-s1bf-hpc]
t0 = time.time()
touch = {}
for wn, meas in (("a", vita.touch_window_a), ("b", vita.touch_window_b)):
    touch[wn] = run_seeds("fig4c-touch-s1bf-hpc",
                          lambda rng: vita.modulation(S_all, spikes, trials, data, meas, [("T", "V"), ("VT", "V")], 1000, rng))
print(f"{time.time() - t0:.0f} s")
def touch_tables(wn, k=0, areas=vita.AREAS, acol="area"):
    R, fp = touch[wn][k]
    S = S_all.join(R)
    return {(c, p0n, b): prop_table(S, c, p0, b, areas=areas, area_col=acol)
            for c in ("T>V", "VT>V") for p0n, p0 in (("0.05", 0.05), ("surrogate", fp[c])) for b in (4, 8)}, fp
for wn in ("a", "b"):
    tabs, fp = touch_tables(wn)
    print(f"\nwindow ({wn}); surrogate fractions {dict((k, round(v, 3)) for k, v in fp.items())}")
    for c in ("T>V", "VT>V"):
        t = tabs[(c, "0.05", 8)][["k", "n", "pct", "z", "p"]].rename(columns={"p": "p x8"})
        t["p x8 (p0 surr)"] = tabs[(c, "surrogate", 8)]["p"]
        print(c); print(t.to_string())
    tB, _ = touch_tables(wn, acol="area_alt")
    print("areas B (p0 0.05, x8):"); print(pd.concat({c: tB[(c, "0.05", 8)][["pct", "z", "p"]] for c in ("T>V", "VT>V")}, axis=1).to_string())
seed_t = pd.DataFrame({k: S_all.join(touch["a"][k][0]).groupby("area")[["T>V", "VT>V"]].mean().stack() * 100 for k in touch["a"]}).round(1)
print("\nseed sensitivity, window (a), %:"); print(seed_t.to_string())
T_ = pd.concat([vita.sampling_trials(trials, data, s).assign(sid=s) for s in trials])
print("\nsampling epoch duration (s) by trial type, median:", T_.groupby("mod").apply(lambda g: (g.retraction - g.sample_start).median()).round(3).to_dict())

# %% md
# ## fig4c-touch-absent-v2l-per
#
# > On the coarse time scale, V2L and PER cells were not modulated by whisker touch above chance.

# %% [claim:fig4c-touch-absent-v2l-per]
for wn in ("a", "b"):
    tabs, _ = touch_tables(wn, areas=["V2L", "PER"])
    for c in ("T>V", "VT>V"):
        print(wn, c, "p0 0.05 x8:", tabs[(c, "0.05", 8)][["k", "n", "pct", "z", "p"]].to_dict("index"))
print(seed_t.loc[["V2L", "PER"]].to_string())

# %% md
# ## fig4e-touch-onset-s1bf-only
#
# > In the 50 ms after individual whisker touches, S1BF cells were modulated above chance (22.2%), but V2L, PER and HPC cells were not.

# %% [claim:fig4e-touch-onset-s1bf-only]
t0 = time.time()
on4 = run_seeds("fig4e-touch-onset-s1bf-only", lambda rng: vita.touch_onset_modulation(S_all, spikes, data, 100, rng))
print(f"{time.time() - t0:.0f} s")
R4, n_on = on4[0]
print("touch onsets per session:", n_on)
print("touch frames of touch_L/touch_R found among the tracked video frames:", round(np.mean([vita.touch_onsets(data[s])[1] for s in list(data)[:3]]), 3), "(first 3 sessions)")
S4 = S_all.join(R4)
print("units in sessions with at least 30 onsets:", int(S4.sig.notna().sum()), "of", len(S4))
for acol in ("area", "area_alt"):
    print("areas", acol); print(prop_table(S4, "sig", 0.05, 4, area_col=acol).to_string())
print("seed sensitivity, %:", {k: (S_all.join(v[0]).groupby("area").sig.mean() * 100).round(1).to_dict() for k, v in on4.items()})
print("direction among significant S1BF units (AUROC > 0.5):", int((S4[(S4.area == "S1BF") & (S4.sig == 1)].auc > 0.5).sum()), "of", int(((S4.area == "S1BF") & (S4.sig == 1)).sum()))

# %% md
# ## hpc-subfields-pooled
#
# > CA1, CA3 and DG did not differ in their proportions of cells responsive to touch or light onset, so HPC cells were pooled.
#
# Only rat-16's units carry subregion labels (rat-14's HPC units are labelled HPC). Two-proportion z-tests (pooled SE) for every pair of subregions on each measure (light V > T and VT > T, count reading; touch T > V and VT > V, window a; touch onset), Bonferroni over all of them.

# %% [claim:hpc-subfields-pooled]
SH = S_all.join(light["count"][0][0]).join(touch["a"][0][0]).join(R4[["sig"]])
SH = SH[SH.subregion.notna()]
print("HPC single units with a subregion label:", SH.subregion.value_counts().to_dict())
tests = []
for c in ("V>T", "VT>T", "T>V", "VT>V", "sig"):
    for a, b in (("CA1", "CA3"), ("CA1", "DG"), ("CA3", "DG")):
        x1, x2 = SH.loc[SH.subregion == a, c].dropna(), SH.loc[SH.subregion == b, c].dropna()
        p1, p2 = x1.mean(), x2.mean(); pp = (x1.sum() + x2.sum()) / (len(x1) + len(x2))
        se = np.sqrt(pp * (1 - pp) * (1 / len(x1) + 1 / len(x2)))
        z = (p1 - p2) / se if se > 0 else 0.0
        tests.append(dict(measure=c, pair=f"{a}-{b}", pct1=round(100 * p1, 1), pct2=round(100 * p2, 1), n1=len(x1), n2=len(x2), z=round(z, 2), p=2 * stats.norm.sf(abs(z))))
tests = pd.DataFrame(tests); tests["p corrected"] = (tests.p * len(tests)).clip(upper=1).round(3)
print(tests.to_string()); print("any corrected p < 0.05:", bool((tests["p corrected"] < 0.05).any()))
EOF
cd $TMPDIR && . venv/bin/activate && time python devrun.py nb1.py nb2.py nb3.py nb4.py 2>&1 | sed -n '/^[0-9]* s$/,$p'
```

```
88 s

rate reading: count; surrogate fractions {'V>T': 0.04, 'VT>T': 0.039}
V>T
       k    n   pct     z    p x4    p x8  z (p0 surr)  p x8 (p0 surr)
area                                                                  
S1BF   6   88   6.8  0.68  0.9972  1.9945         1.07          1.1451
V2L   33  129  25.6  5.36  0.0000  0.0000         5.63          0.0000
PER   43  302  14.2  4.59  0.0000  0.0000         5.12          0.0000
HPC   13  124  10.5  1.99  0.0924  0.1849         2.37          0.0704
VT>T
       k    n   pct     z    p x4    p x8  z (p0 surr)  p x8 (p0 surr)
area                                                                  
S1BF   7   88   8.0  1.02  0.6114  1.2228         1.40          0.6513
V2L   20  129  15.5  3.30  0.0020  0.0039         3.63          0.0011
PER   21  302   7.0  1.33  0.3639  0.7279         2.07          0.1551
HPC   13  124  10.5  1.99  0.0924  0.1849         2.38          0.0687
areas B, V>T and VT>T (p0 0.05, x4):
       V>T                VT>T              
       pct     z       p   pct     z       p
[... 229 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cat > $TMPDIR/nb5.py <<'EOF'
# %% md
# ## fig8b-per-no-choice-at-turn
#
# > PER firing rates were not affected by choice side when rats retracted and turned toward the goal (0 to 1 s from sample start), unlike HPC and the sensory regions.
#
# Per single unit, AUROC of left against right choice trials (V, T and VT trials with a sample start) on the convolved rate at each 10 ms step from 0 to 1 s after sample start; 1000 permutations of the choice labels; significant outside the two-sided 95% interval. Reading (a): the percentage of significant cells at each step against 5% (proportion z-test, Bonferroni over 4 areas). Reading (b): cells significant at any step, against p0 = the mean over cells of the fraction of surrogates significant at any step.

# %% [claim:fig8b-per-no-choice-at-turn]
def choice_auc(rng):
    sig = {}; fpany = {}
    for sid, g in S_all.groupby("sid"):
        T = trials[sid]; T = T[T["mod"].isin(["V", "T", "VT"]) & T.sample_start.notna()]
        left = (T.choice == "L").to_numpy()
        for i, u in g.iterrows():
            Y = vita.rates_aligned(spikes[u.idx], T.sample_start.to_numpy(), 0, 1.0)
            auc, sur = vita.auroc_perm(Y, left, 1000, rng)
            lo, hi = np.percentile(sur, [2.5, 97.5], axis=0)
            sig[i] = (auc < lo) | (auc > hi)
            fpany[i] = np.mean(((sur < lo) | (sur > hi)).any(axis=1))
    return pd.DataFrame(sig).T, pd.Series(fpany)
t0 = time.time()
c8 = run_seeds("fig8b-per-no-choice-at-turn", choice_auc)
print(f"{time.time() - t0:.0f} s")
tt8 = np.arange(0, 1, 0.01)
for k, (SG, FP) in c8.items():
    S8 = S_all.join(SG.any(axis=1).rename("any").astype(float))
    line = []
    for a in vita.AREAS:
        m = (S8.area == a).to_numpy()
        frac = SG.loc[S8.index[m]].mean(0).to_numpy()
        z, p = vita.ztest_prop(frac * m.sum(), m.sum(), 0.05, 4)
        nsig = int((p < 0.05).sum())
        p0b = FP.loc[S8.index[m]].mean()
        zb, pb = vita.ztest_prop(S8.loc[m, "any"].sum(), m.sum(), p0b, 4)
        line.append(f"{a}: max {100 * frac.max():.1f}% at {tt8[frac.argmax()]:.2f} s, steps above 5% (a) {nsig}/100; (b) any-step {100 * S8.loc[m, 'any'].mean():.1f}% vs p0 {100 * p0b:.1f}%, Z {zb:.2f}, p x4 {pb:.3g}")
    print(f"seed +{k}:"); print("\n".join("   " + l for l in line))
SG = c8[0][0]
fig, ax = plt.subplots(figsize=(5, 3))
for a in vita.AREAS:
    ax.plot(tt8, 100 * SG.loc[S_all.index[S_all.area == a]].mean(0).to_numpy(), label=a)
ax.axhline(5, color="k", lw=0.5); ax.set_xlabel("s from sample start"); ax.set_ylabel("% cells choice-significant"); ax.legend(); plt.show()
print("per rat, PER, % significant at any step:", (S_all.join(SG.any(axis=1).rename("any")).query("area == 'PER'").groupby("rat")["any"].mean() * 100).round(1).to_dict())

# %% md
# ## GLM claims
#
# Poisson GLM per unit, fitted at every 10 ms time point of the convolved rate (Methods, Generalized linear model), by IRLS in `vita.poisson_glm_batch` (checked against statsmodels on synthetic data below). The significance test of a predictor is read two ways, as in the claims file: (a) the Wald z of its coefficient, (b) the likelihood-ratio comparison with a fit without it; p values over time corrected by Benjamini-Hochberg per unit. The Methods do not say in what unit the rate enters the Poisson model, and the Poisson test depends on it: the rate in Hz (the convolved rate as computed, assumption) and spikes per 100 ms (rate x 0.1) are both run. First the check against statsmodels, then the chance level of the procedure: the fraction of V2L, S1BF, PER and HPC units with a significant object predictor when the object labels are shuffled.

# %%
import statsmodels.api as sm
rng_chk = np.random.default_rng(seed("fig5f-v2l-visual-object-cells") + 7)
Xc = np.c_[np.ones(120), rng_chk.integers(0, 2, (120, 3))]
Yc = rng_chk.poisson(np.exp(1 + 0.3 * Xc[:, [1]]), (120, 5)).astype(float)
Bc, Zc, _ = vita.poisson_glm_batch(Xc, Yc)
ref = sm.GLM(Yc[:, 0], Xc, family=sm.families.Poisson()).fit()
print("IRLS vs statsmodels, coefficients:", Bc[0].round(5), ref.params.round(5), "; z:", Zc[0].round(4), ref.tvalues.round(4))

# %% md
# ### fig5f-v2l-visual-object-cells
#
# > A significant proportion of V2L cells (9.2%) coded object identity during visual sampling, but not during tactile sampling.
#
# Per modality (V, T trials, correct and incorrect), predictors object (sign of the code) and choice side; rate aligned on sample start; a unit codes object when its object predictor is significant at some time point in the first 0.5 s. BH span (a) the 0.5 s window, (b) the aligned trace from 1 s before to 2 s after sample start (the attempt's extent; the paper gives none).

# %% [claim:fig5f-v2l-visual-object-cells]
t0 = time.time()
tg5 = np.arange(-1, 2, 0.01) + 0.005; in05 = (tg5 >= 0) & (tg5 < 0.5)
rng5 = np.random.default_rng(seed("fig5f-v2l-visual-object-cells"))
rows = []
for sid, g in S_all.groupby("sid"):
    T = trials[sid]; T = T[T.sample_start.notna()]
    for mod in ("V", "T"):
        Tm = T[T["mod"] == mod]
        ob = (Tm.object == 1).astype(float).to_numpy()
        X = np.c_[np.ones(len(Tm)), ob, (Tm.choice == "R").astype(float)]
        Xs = X.copy(); Xs[:, 1] = rng5.permutation(ob)
        for i, u in g.iterrows():
            Y = vita.rates_aligned(spikes[u.idx], Tm.sample_start.to_numpy(), -1, 2)
            row = dict(i=i, mod=mod)
            for sc in (1.0, 0.1):
                for test in ("wald", "lr"):
                    c, z, p = vita.glm_pvalues(X, Y * sc, 1, test)
                    row[(sc, test, "a")] = vita.bh(p[in05]).any()
                    row[(sc, test, "b")] = (vita.bh(p) & in05).any()
                    _, _, ps = vita.glm_pvalues(Xs, Y[:, in05] * sc, 1, test)
                    row[(sc, test, "shuffled")] = vita.bh(ps).any()
            rows.append(row)
G5 = pd.DataFrame(rows).set_index("i").join(S_all[["area", "area_alt", "rat"]])
print(f"{time.time() - t0:.0f} s; units x modalities: {len(G5)}")
cols = [c for c in G5.columns if isinstance(c, tuple)]
tab = (G5.groupby(["mod", "area"])[cols].mean() * 100).round(1)
tab.columns = [f"{'Hz' if c[0] == 1.0 else 'x0.1'} {c[1]} {c[2]}" for c in tab.columns]
print(tab.to_string())
print("\nV2L, visual trials, z-tests against p0 = 0.05 (x4):")
for c in cols:
    if c[2] == "shuffled": continue
    x = G5[(G5["mod"] == "V") & (G5.area == "V2L")][c]
    z, p = vita.ztest_prop(x.sum(), len(x), 0.05, 4)
    print(f"  {c}: {100 * x.mean():.1f}% of {len(x)}, Z = {z:.2f}, p = {p:.3g}")

# %% md
# **Result: blocked (methods_underspecified).** The paper's chance level for this selection, the proportion of significant cells in chance-level distributions, is about 0.05 (the reported Z values fit p0 = 0.05; claims file). With shuffled object labels this procedure finds a significant object predictor in about 45% of units with the rate in Hz and in under 1% with spikes per 100 ms (table above, "shuffled"), so neither is the paper's procedure, and the Methods do not give what would make it so. With the rate in Hz, 53 to 70% of V2L units code object in visual trials; with spikes per 100 ms, 0 to 2%; the paper reports 9.2%.

# %% md
# ### fig5f-no-object-cells-other-areas
#
# > S1BF (5.1%), PER (3.6%) and HPC (3.5%) did not have above-chance proportions of object-coding cells during visual sampling, and no area did during tactile-only sampling.

# %% [claim:fig5f-no-object-cells-other-areas]
print(tab.loc[(slice(None), ["S1BF", "PER", "HPC", "V2L"]), :].to_string())

# %% md
# **Result: blocked (methods_underspecified)**, for the reason given for fig5f-v2l-visual-object-cells: the procedure's chance level is far from the paper's under both rate units. v2l-object-auroc-control depends on that selection and is blocked with it; v2l-object-a-preference is blocked because the files code the objects as -1 and 1 (and -2, 2) and do not say which is object A.

# %% md
# ### NPR-aligned GLMs (fig8d, per-choice-cells-around-npr, fig10d, fig10f, fig10g, fig10h)
#
# Rates from 8 s before to 5 s after the NPR, V, T and VT trials with a poke. Choice model (Fig. 8d legend): choice side (R = 1), object, light (V or VT), touch (T or VT), outcome (correct = 1); the paper's "sensory modality" with three trial types is coded by the two binary variables, an assumption. Outcome model (Results, PER encodes choice and trial outcome, paragraph 1): outcome, photic condition (light), object; reading (a) without, (b) with choice side. Each fitted with both tests and both rate units.

# %%
t0 = time.time()
tg = np.arange(-8, 5, 0.01) + 0.005
GLM = {}
for sid, g in S_all.groupby("sid"):
    T = trials[sid]; T = T[T["mod"].isin(["V", "T", "VT"]) & T.poke.notna()]
    one = np.ones(len(T)); light_ = T["mod"].isin(["V", "VT"]).astype(float).to_numpy()
    touch_ = T["mod"].isin(["T", "VT"]).astype(float).to_numpy(); ch = (T.choice == "R").astype(float).to_numpy()
    ob = (T.object == 1).astype(float).to_numpy(); oc = T.correct.astype(float).to_numpy()
    models = {"choice": (np.c_[one, ch, ob, light_, touch_, oc], 1), "outcome_a": (np.c_[one, oc, light_, ob], 1),
              "outcome_b": (np.c_[one, oc, light_, ob, ch], 1), "choice_in_b": (np.c_[one, oc, light_, ob, ch], 4)}
    for i, u in g.iterrows():
        Y = vita.rates_aligned(spikes[u.idx], T.poke.to_numpy(), -8, 5)
        for sc in (1.0, 0.1):
            for test in ("wald", "lr"):
                for mname, (X, col) in models.items():
                    c, z, p = vita.glm_pvalues(X, Y * sc, col, test)
                    GLM[(i, sc, test, mname)] = (c.astype(np.float32), p.astype(np.float32))
print(f"{time.time() - t0:.0f} s, {len(GLM)} fits of {len(tg)} time points")
VARS = [(sc, test) for sc in (1.0, 0.1) for test in ("wald", "lr")]
def vname(v): return f"{'Hz' if v[0] == 1.0 else 'x0.1'} {v[1]}"

# %% md
# ### fig9a-licking-defines-iop
#
# > Rats began licking after the NPR in rewarded and unrewarded trials alike, and lick rates adapted to reward delivery only after the initial outcome period (IOP), when 95% of trials had a first lick.
#
# Licks: beam-break onsets of the lick sensor at the chosen port (valid channels). IOP: the time after the NPR by which 95% of trials have a first lick, (a) trials pooled, (b) per session (median over sessions shown, each session's own used for its trials). Lick rate in 50 ms bins from 0 to 3 s after the NPR; rewarded (correct) against unrewarded trials, (a) paired t-test of session mean rates per bin, (b) trials pooled, Welch t-test per bin; p < 0.05.

# %% [claim:fig9a-licking-defines-iop]
bins9 = np.arange(0, 3.0001, 0.05)
lk = []
for sid, d in data.items():
    L = vita.licks(d); T = trials[sid]; T = T[T.poke.notna() & T.choice.isin(["L", "R"])]
    for tid, r in T.iterrows():
        x = L[r.choice] - r.poke
        first = x[x > 0].min() if (x > 0).any() else np.nan
        h = np.histogram(x, bins9)[0] / 0.05
        lk.append(dict(sid=sid, correct=r.correct, first=first, **{f"b{j}": v for j, v in enumerate(h)}))
LK = pd.DataFrame(lk); bc = [f"b{j}" for j in range(len(bins9) - 1)]
iop_a = LK["first"].quantile(0.95)
iop_s = LK.groupby("sid")["first"].quantile(0.95)
print(f"trials {len(LK)}, without a lick after the NPR {int(LK['first'].isna().sum())}")
print(f"first-lick latency: median {LK['first'].median():.3f} s; IOP (a) pooled 95th percentile {iop_a:.3f} s; (b) per session median {iop_s.median():.3f} s, range {iop_s.min():.3f} to {iop_s.max():.3f}")
print("first-lick latency by outcome, median:", LK.groupby("correct")["first"].median().round(3).to_dict())
sess = LK.groupby(["sid", "correct"])[bc].mean()
both = sess.unstack("correct").dropna()
pa = np.array([stats.ttest_rel(both[(b, 1)], both[(b, 0)]).pvalue for b in bc])
pb = np.array([stats.ttest_ind(LK.loc[LK.correct == 1, b], LK.loc[LK.correct == 0, b], equal_var=False).pvalue for b in bc])
mid = bins9[:-1] + 0.025
for nm, pv in (("(a) paired, sessions", pa), ("(b) pooled trials", pb)):
    sig = pv < 0.05
    for iop_n, iop in (("IOP (a)", iop_a), ("IOP (b) median", iop_s.median())):
        print(f"{nm}, {iop_n} {iop:.2f} s: significant bins before the IOP end {int(sig[mid < iop].sum())} of {int((mid < iop).sum())} (first at {mid[sig][0] if sig.any() else np.nan:.3f} s); after it {int(sig[mid >= iop].sum())} of {int((mid >= iop).sum())}")
mr = LK.groupby("correct")[bc].mean()
print("mean lick rate (Hz), rewarded / unrewarded, 0-0.3 s:", mr.loc[1, bc[:6]].mean().round(2), mr.loc[0, bc[:6]].mean().round(2),
      "; 1-3 s:", mr.loc[1, bc[20:]].mean().round(2), mr.loc[0, bc[20:]].mean().round(2))
fig, ax = plt.subplots(figsize=(5, 3))
ax.plot(mid, mr.loc[1], label="rewarded"); ax.plot(mid, mr.loc[0], label="unrewarded"); ax.axvline(iop_a, color="k", lw=0.5)
ax.set_xlabel("s from NPR"); ax.set_ylabel("licks/s"); ax.legend(); plt.show()
print("plotted rate range", round(mr.min().min(), 2), "to", round(mr.max().max(), 2))
EOF
cd $TMPDIR && . venv/bin/activate && time python devrun.py nb1.py nb2.py nb5.py 2>&1 | sed -n '/^[0-9]* s$/,$p'
```

```
Wed Dec 16 07:04:29 UTC 2026

real	0m5.749s
user	0m4.808s
sys	0m0.681s
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && python devrun.py nb1.py nb2.py nb5.py 2>&1 | tail -20
```

```
mod                                                                                                                     
T    17  73  87  147  144  136  140  122  96  72  41  30  17  14  13   8   7   5   6   4   1   1   1   1   2   1   1   1
VT   88  40  60   95   94  101   85   66  53  30  14  11   5   6   2   3   0   0   1   0   1   1   0   0   0   0   0   0

reading (a) trials pooled; shared range 0 to 21 touches
  T: n = 1181, slope -0.0034, intercept 0.753, fit at 0: 0.753, at 21: 0.681
  VT: n = 756, slope 0.0011, intercept 0.845, fit at 0: 0.845, at 21: 0.869
  VT fit minus T fit over 0..21: min 0.092, max 0.188; VT above T at every count: True

reading (b) per session fraction correct per count; shared range 0 to 21 touches
  T: n = 293, slope -0.0044, intercept 0.745, fit at 0: 0.745, at 21: 0.653
  VT: n = 226, slope -0.0012, intercept 0.857, fit at 0: 0.857, at 21: 0.832
  VT fit minus T fit over 0..21: min 0.113, max 0.179; VT above T at every count: True
plotted fits range 0.539 to 1.003
Traceback (most recent call last):
  File "/tmp/claude-1001/devrun.py", line 14, in <module>
    exec(compile('import pickle\n'+code,'nb','exec'),{'__name__':'__main__'})
    ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "nb", line 213, in <module>
NameError: name 'run_seeds' is not defined
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && python - <<'EOF'
s4=open('nb4.py').read()
blk='''def run_seeds(cid, fn):
    out = {}
    for k in (0, 1000, 2000, 3000, 4000):
        out[k] = fn(np.random.default_rng(seed(cid) + k))
    return out
'''
assert blk in s4; s4=s4.replace(blk,''); open('nb4.py','w').write(s4)
s2=open('nb2.py').read()
s2=s2.replace("def prop_table(S, col, p0, bonf", blk+"def prop_table(S, col, p0, bonf",1); open('nb2.py','w').write(s2)
EOF
. venv/bin/activate && time python devrun.py nb1.py nb2.py nb5.py 2>&1 | sed -n '/^[0-9]* s$/,$p'
```

```
65 s
Traceback (most recent call last):
  File "/tmp/claude-1001/devrun.py", line 14, in <module>
    exec(compile('import pickle\n'+code,'nb','exec'),{'__name__':'__main__'})
    ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "nb", line 227, in <module>
  File "entries/fiorilli-2024/vita.py", line 279, in ztest_prop
    se = np.sqrt(p * (1 - p) / n) if 0 < p < 1 else np.sqrt(max(p0 * (1 - p0), 1e-12) / n)
                                     ^^^^^^^^^
ValueError: The truth value of an array with more than one element is ambiguous. Use a.any() or a.all()

real	1m11.167s
user	4m22.256s
sys	0m0.729s
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd entries/fiorilli-2024 && python - <<'EOF'
p='vita.py'; s=open(p).read()
old='''    p = k / n
    se = np.sqrt(p * (1 - p) / n) if 0 < p < 1 else np.sqrt(max(p0 * (1 - p0), 1e-12) / n)
    z = (p - p0) / se
    return z, norm.sf(z) * bonf'''
new='''    p = np.asarray(k, float) / n
    inner = (p > 0) & (p < 1)
    # at 0 or 1 the observed-proportion SE is 0; the null SE is used there
    se = np.where(inner, np.sqrt(np.clip(p * (1 - p), 1e-12, None) / n), np.sqrt(p0 * (1 - p0) / n))
    z = (p - p0) / se
    return z, norm.sf(z) * bonf'''
assert old in s; s=s.replace(old,new); open(p,'w').write(s)
EOF
cd $TMPDIR && . venv/bin/activate && time python devrun.py nb1.py nb2.py nb5.py 2>&1 | sed -n '/^[0-9]* s$/,$p'
```

```
65 s
seed +0:
   S1BF: max 53.4% at 0.92 s, steps above 5% (a) 80/100; (b) any-step 80.7% vs p0 44.2%, Z 8.66, p x4 9.35e-18
   V2L: max 35.7% at 0.97 s, steps above 5% (a) 90/100; (b) any-step 79.1% vs p0 41.5%, Z 10.48, p x4 2.19e-25
   PER: max 25.5% at 0.99 s, steps above 5% (a) 93/100; (b) any-step 59.6% vs p0 38.4%, Z 7.52, p x4 1.12e-13
   HPC: max 46.0% at 0.99 s, steps above 5% (a) 72/100; (b) any-step 71.8% vs p0 37.5%, Z 8.47, p x4 4.84e-17
seed +1000:
   S1BF: max 50.0% at 0.92 s, steps above 5% (a) 74/100; (b) any-step 79.5% vs p0 43.9%, Z 8.28, p x4 2.38e-16
   V2L: max 37.2% at 0.97 s, steps above 5% (a) 89/100; (b) any-step 79.8% vs p0 41.6%, Z 10.82, p x4 5.43e-27
   PER: max 26.2% at 0.99 s, steps above 5% (a) 97/100; (b) any-step 59.6% vs p0 38.5%, Z 7.46, p x4 1.71e-13
   HPC: max 46.8% at 0.99 s, steps above 5% (a) 73/100; (b) any-step 71.8% vs p0 37.3%, Z 8.52, p x4 3.17e-17
seed +2000:
   S1BF: max 52.3% at 0.92 s, steps above 5% (a) 79/100; (b) any-step 78.4% vs p0 44.1%, Z 7.83, p x4 9.64e-15
   V2L: max 35.7% at 0.97 s, steps above 5% (a) 87/100; (b) any-step 81.4% vs p0 41.6%, Z 11.63, p x4 6.05e-31
   PER: max 24.8% at 0.80 s, steps above 5% (a) 99/100; (b) any-step 60.3% vs p0 38.5%, Z 7.72, p x4 2.25e-14
   HPC: max 47.6% at 0.99 s, steps above 5% (a) 71/100; (b) any-step 71.0% vs p0 37.3%, Z 8.25, p x4 3.14e-16
seed +3000:
   S1BF: max 52.3% at 0.91 s, steps above 5% (a) 80/100; (b) any-step 81.8% vs p0 44.2%, Z 9.15, p x4 1.13e-19
   V2L: max 35.7% at 0.79 s, steps above 5% (a) 88/100; (b) any-step 82.9% vs p0 41.4%, Z 12.54, p x4 9.35e-36
   PER: max 25.8% at 0.99 s, steps above 5% (a) 96/100; (b) any-step 59.3% vs p0 38.6%, Z 7.30, p x4 5.83e-13
[... 54 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && cat > nb5save.py <<'EOF'
# %%
pickle.dump((GLM, LK, iop_a, iop_s, tg, VARS, bc, bins9), open('/tmp/claude-1001/glm.pkl','wb'))
EOF
cat > nb5load.py <<'EOF'
# %%
GLM, LK, iop_a, iop_s, tg, VARS, bc, bins9 = pickle.load(open('/tmp/claude-1001/glm.pkl','rb'))
def vname(v): return f"{'Hz' if v[0] == 1.0 else 'x0.1'} {v[1]}"
EOF
python - <<'EOF'
# make a GLM-only extract of nb5 to save time: drop fig8b and fig5f cells
import re
s=open('/tmp/claude-1001/nb5.py').read()
parts=re.split(r'(?=^# %%)', s, flags=re.M)
keep=[p for p in parts if ('GLM = {}' in p or 'claim:fig9a' in p)]
open('/tmp/claude-1001/nb5glm.py','w').write(''.join(keep))
EOF
. venv/bin/activate && python devrun.py nb1.py nb2.py nb5glm.py nb5save.py 2>&1 | tail -3; date -u
```

```
(b) pooled trials, IOP (b) median 0.52 s: significant bins before the IOP end 3 of 10 (first at 0.075 s); after it 47 of 50
mean lick rate (Hz), rewarded / unrewarded, 0-0.3 s: 1.9 1.69 ; 1-3 s: 5.73 1.21
plotted rate range 0.11 to 7.19
Wed Dec 16 07:22:42 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cat > $TMPDIR/nb6.py <<'EOF'
# %% md
# ### fig8d-choice-peaks-after-npr-in-per
#
# > The choice side coefficients of PER cells peaked after the NPR, whereas other regions peaked during the preceding locomotion; the fractions of choice cells preferring left were S1BF 0.557, V2L 0.378, PER 0.622, HPC 0.527.
#
# Choice cells: a significant choice coefficient (BH over the window) at some time. Window (a) 8 s before to 5 s after the NPR, (b) 3 s before to 3 s after. Peak: the time of maximal |coefficient| in the window. Preference for left: (a) negative coefficient at the peak (R is coded 1), (b) negative mean over significant time points. Shown for both tests and both rate units.

# %% [claim:fig8d-choice-peaks-after-npr-in-per]
wins = {"a": np.ones(len(tg), bool), "b": (tg >= -3) & (tg < 3)}
exp8 = dict(S1BF=0.557, V2L=0.378, PER=0.622, HPC=0.527)
rows8 = []
for i in S_all.index:
    for v in VARS:
        c, p = GLM[(i, v[0], v[1], "choice")]
        for wn, w in wins.items():
            sig = np.zeros(len(tg), bool); sig[w] = vita.bh(p[w])
            ac = np.where(w, np.abs(c), -1); pk = int(np.nanargmax(ac))
            rows8.append(dict(i=i, var=vname(v), win=wn, sig=sig.any(), peak=tg[pk], left_peak=c[pk] < 0,
                              left_mean=(np.nanmean(c[sig]) < 0) if sig.any() else np.nan,
                              post1=sig[(tg >= 0) & (tg < 1)].any(), pre1=sig[(tg >= -1) & (tg < 0)].any(),
                              pk_post1=sig.any() and 0 <= tg[pk] < 1, pk_pre1=sig.any() and -1 <= tg[pk] < 0))
R8 = pd.DataFrame(rows8).join(S_all[["area", "area_alt", "rat"]], on="i")
for acol in ("area", "area_alt"):
    g = R8[R8.sig].groupby(["var", "win", acol])
    t = pd.DataFrame({"choice cells": g.size(), "of units": R8.groupby(["var", "win", acol]).size(),
                      "median peak (s)": g.peak.median().round(2), "left (peak sign)": g.left_peak.mean().round(3),
                      "left (mean sign)": g.left_mean.mean().round(3)})
    print(f"areas {'A' if acol == 'area' else 'B'}:"); print(t.to_string())
print("expected left fractions:", exp8)
ok8 = {}
for (var, win), g in R8[R8.sig].groupby(["var", "win"]):
    med_ = g.groupby("area").peak.median()
    timing = med_["PER"] > 0 and all(med_[a] < 0 for a in ("S1BF", "V2L", "HPC"))
    for pref in ("left_peak", "left_mean"):
        fr = g.groupby("area")[pref].mean()
        within = all(abs(fr[a] - exp8[a]) <= 0.1 * exp8[a] for a in vita.AREAS)
        ok8[(var, win, pref)] = (timing, within)
print("\n(timing as claimed, fractions within tolerance) per combination:"); print(pd.Series(ok8).to_string())

# %% md
# ### per-choice-cells-around-npr
#
# > 12.2% of PER cells encoded choice side within 1 s after the NPR, against 8.0% in the second before it.
#
# Choice model, BH over window (a). Reading (a): significant at some time point in the window; (b): the peak of the choice coefficient within the window. Denominator: all PER single units.

# %% [claim:per-choice-cells-around-npr]
P8 = R8[(R8.area == "PER") & (R8.win == "a")]
t = P8.groupby("var")[["post1", "pre1", "pk_post1", "pk_pre1"]].mean().mul(100).round(1)
t["n"] = P8.groupby("var").size()
print(t.to_string()); print("expected: 12.2 (tolerance 1.22) after, 8.0 (0.8) before")
PB = R8[(R8.area_alt == "PER") & (R8.win == "a")]
print("areas B:"); print(PB.groupby("var")[["post1", "pre1", "pk_post1", "pk_pre1"]].mean().mul(100).round(1).to_string())

# %% md
# ### fig10d-per-outcome-earliest
#
# > Outcome coefficient magnitudes rose earliest in PER after the NPR; PER outcome magnitudes during the IOP were higher than at a pre-poke baseline.
#
# Outcome cells: significant outcome coefficient (BH over 8 s before to 5 s after the NPR) at some time. Per cell the cumulative sum of |outcome coefficient| from the NPR; IOP from fig9a, (a) pooled 95th percentile, (b) the median of the sessions' 95th percentiles. Baseline (a): a window of the IOP's length ending at the NPR; (b) the GLM baseline epoch, 8 to 3 s before the poke, scaled to the IOP's length. ANOVA groups (a): the four areas' IOP sums and PER's baseline; (b): IOP and baseline of every area. Tukey PER IOP against PER baseline.

# %% [claim:fig10d-per-outcome-earliest]
IOPS = {"a": float(iop_a), "b": float(iop_s.median())}
rows10 = []
for i in S_all.index:
    for v in VARS:
        for mdl in ("outcome_a", "outcome_b"):
            c, p = GLM[(i, v[0], v[1], mdl)]
            sig = vita.bh(p); ac = np.abs(c)
            r = dict(i=i, var=vname(v), model=mdl, sig=sig.any())
            for io, L_ in IOPS.items():
                r[f"iop_{io}"] = np.nansum(ac[(tg >= 0) & (tg < L_)])
                r[f"base_a_{io}"] = np.nansum(ac[(tg >= -L_) & (tg < 0)])
                r[f"base_b_{io}"] = np.nanmean(ac[(tg >= -8) & (tg < -3)]) * L_ / 0.01
                post = tg >= 0; pk = int(np.nanargmax(np.where(post, ac, -1))); pk_all = int(np.nanargmax(ac))
                r[f"pk_post"] = tg[pk]; r["pk_all"] = tg[pk_all]
                inI = (tg >= 0) & (tg < L_)
                r[f"sig_in_iop_{io}"] = (sig & inI).any()
                pki = int(np.nanargmax(np.where(inI, ac, -1)))
                r[f"neg_in_iop_{io}"] = c[pki] < 0
            r["neg_at_peak"] = c[pk] < 0
            t10 = tg[(tg >= 0) & (tg < 1.5)]
            r["onset"] = t10[np.argmax(np.cumsum(ac[(tg >= 0) & (tg < 1.5)]) > 0.5 * np.nansum(ac[(tg >= 0) & (tg < 1.5)]))]
            rows10.append(r)
R10 = pd.DataFrame(rows10).join(S_all[["area", "area_alt", "rat"]], on="i")
from statsmodels.stats.multicomp import pairwise_tukeyhsd
res10d = {}
for (var, mdl), g in R10[R10.sig].groupby(["var", "model"]):
    for io in IOPS:
        means = g.groupby("area")[f"iop_{io}"].mean()
        for bn in ("a", "b"):
            vals = pd.concat([pd.DataFrame(dict(v=g[f"iop_{io}"], grp=g.area + " IOP")),
                              pd.DataFrame(dict(v=g[f"base_{bn}_{io}"], grp=g.area + " base"))])
            vals_a = vals[vals.grp.str.endswith("IOP") | (vals.grp == "PER base")]
            out = []
            for gn, vv in (("a", vals_a), ("b", vals)):
                F = stats.f_oneway(*[x.v for _, x in vv.groupby("grp")])
                tk = pairwise_tukeyhsd(vv.v, vv.grp)
                tkd = pd.DataFrame(tk.summary().data[1:], columns=tk.summary().data[0])
                row = tkd[(tkd.group1 == "PER IOP") & (tkd.group2 == "PER base") | (tkd.group1 == "PER base") & (tkd.group2 == "PER IOP")].iloc[0]
                per_up = g.loc[g.area == "PER", f"iop_{io}"].mean() > g.loc[g.area == "PER", f"base_{bn}_{io}"].mean()
                res10d[(var, mdl, io, bn, gn)] = dict(PER_highest=means.idxmax() == "PER", F=round(F.statistic, 2), pF=F.pvalue,
                                                      tukey_p=float(row["p-adj"]), PER_iop_gt_base=bool(per_up),
                                                      means=" ".join(f"{a} {means.get(a, np.nan):.1f}" for a in vita.AREAS))
T10d = pd.DataFrame(res10d).T
T10d["holds"] = T10d.PER_highest & (T10d.tukey_p < 0.05) & T10d.PER_iop_gt_base
print("IOP (s):", {k: round(v, 3) for k, v in IOPS.items()})
print("outcome cells per area:"); print(R10[R10.sig].groupby(["var", "model", "area"]).size().unstack().to_string())
print(T10d.to_string())
print("\nhalf-rise time of the cumulative |outcome| within 1.5 s of the NPR, median over outcome cells (s):")
print(R10[R10.sig].groupby(["var", "model", "area"]).onset.median().unstack().round(2).to_string())

# %% md
# ### fig10f-per-outcome-in-iop
#
# > Only in PER was the share of outcome-coding cells peaking during the IOP above chance (30.3%); in S1BF (7.9%), V2L (10.9%) and HPC (1.6%) it was not.
#
# Among outcome cells, the share whose peak |outcome coefficient| falls in the IOP; window (a) NPR to 5 s after (chance IOP / 5 s), (b) 8 s before to 5 s after (chance IOP / 13 s). One-sided z-test, judged uncorrected (the printed level), Bonferroni over 4 alongside.

# %% [claim:fig10f-per-outcome-in-iop]
exp10f = dict(S1BF=7.9, V2L=10.9, PER=30.3, HPC=1.6)
res10f = {}
for (var, mdl), g in R10[R10.sig].groupby(["var", "model"]):
    for io, L_ in IOPS.items():
        for wn, (col, W) in {"a": ("pk_post", 5.0), "b": ("pk_all", 13.0)}.items():
            g2 = g.assign(inI=((g[col] >= 0) & (g[col] < L_)).astype(float))
            t = prop_table(g2, "inI", L_ / W, 1)
            t["p x4"] = (t.p * 4).round(4)
            sigs = t.p < 0.05
            within = all(abs(t.loc[a, "pct"] - exp10f[a]) <= 0.1 * exp10f[a] for a in vita.AREAS)
            res10f[(var, mdl, io, wn)] = dict(chance=round(L_ / W, 3), **{f"{a} %": t.loc[a, "pct"] for a in vita.AREAS},
                                              **{f"{a} p": round(t.loc[a, "p"], 4) for a in vita.AREAS},
                                              holds=bool(sigs["PER"] and not sigs[["S1BF", "V2L", "HPC"]].any() and within),
                                              pattern=bool(sigs["PER"] and not sigs[["S1BF", "V2L", "HPC"]].any()))
T10f = pd.DataFrame(res10f).T
print(T10f.to_string())

# %% md
# ### fig10g-per-omission-majority
#
# > During the IOP most outcome-coding PER cells fired more on unrewarded trials (18 error-up cells against 5 correct-up cells).
#
# Selection (a): PER outcome cells whose peak |outcome coefficient| after the NPR falls in the IOP; (b): PER cells with a significant outcome coefficient at some time in the IOP. Sign of the coefficient at its peak in the IOP: negative (correct = 1) is error-up. One-sample z-test of the error-up share against 0.5 (observed proportion in the SE).

# %% [claim:fig10g-per-omission-majority]
res10g = {}
for (var, mdl), g in R10[R10.area == "PER"].groupby(["var", "model"]):
    for io, L_ in IOPS.items():
        for sel in ("a", "b"):
            gg = g[g.sig & (g.pk_post >= 0) & (g.pk_post < L_)] if sel == "a" else g[g[f"sig_in_iop_{io}"]]
            k_err = int(gg[f"neg_in_iop_{io}"].sum()); n = len(gg)
            z, p = vita.ztest_prop(k_err, n, 0.5, 1) if 0 < n else (np.nan, np.nan)
            res10g[(var, mdl, io, sel)] = dict(error_up=k_err, correct_up=n - k_err, z=round(float(z), 2), p=float(p),
                                               holds=bool(n and k_err > n - k_err and p < 0.05 and abs(k_err - 18) <= 1.8 and abs(n - k_err - 5) <= 0.5))
T10g = pd.DataFrame(res10g).T
print(T10g.to_string())

# %% md
# ### fig10h-per-choice-and-outcome-in-iop
#
# > PER encoded trial outcome and choice side simultaneously during the IOP, whereas HPC and sensory regions encoded outcome after rats exited the reward port.
#
# Outcome model with choice (reading b of fig10d): densities (100 ms bins) of the peak times of |choice| and |outcome| coefficients over the cells significant for each, from 8 s before to 5 s after the NPR; the mode of each.

# %% [claim:fig10h-per-choice-and-outcome-in-iop]
hb = np.arange(-8, 5.0001, 0.1)
res10h = {}
for v in VARS:
    modes = {}
    for a in vita.AREAS:
        ids = S_all.index[S_all.area == a]
        for pred, mdl in (("choice", "choice_in_b"), ("outcome", "outcome_b")):
            pk = []
            for i in ids:
                c, p = GLM[(i, v[0], v[1], mdl)]
                if vita.bh(p).any():
                    pk.append(tg[int(np.nanargmax(np.abs(c)))])
            h = np.histogram(pk, hb)[0]
            modes[(a, pred)] = (round(hb[np.argmax(h)] + 0.05, 2), len(pk))
    for io, L_ in IOPS.items():
        per_ok = all(0 <= modes[("PER", pr)][0] < L_ for pr in ("choice", "outcome"))
        oth_ok = all(modes[(a, "outcome")][0] >= L_ for a in ("S1BF", "V2L", "HPC"))
        res10h[(vname(v), io)] = dict(**{f"{a} {pr}": f"{modes[(a, pr)][0]} s (n={modes[(a, pr)][1]})" for a in vita.AREAS for pr in ("choice", "outcome")},
                                      PER_in_IOP=per_ok, others_after=oth_ok, holds=per_ok and oth_ok)
T10h = pd.DataFrame(res10h).T
print("IOP:", IOPS); print(T10h.to_string())
EOF
cd $TMPDIR && . venv/bin/activate && time python devrun.py nb1.py nb2.py nb5load.py nb6.py 2>&1 | sed -n '/^areas A/,$p'
```

```
areas A (files labels):
      single  expected single  all units  expected all  single within 10%  all within 10%
S1BF      88               91        177           203               True           False
V2L      129              279        250           488              False           False
PER      302              191        477           257              False           False
HPC      124              179        220           307              False           False

areas B (rat-27 per/peri tetrodes as V2L):
      single  expected single  all units  expected all  single within 10%  all within 10%
S1BF      88               91        177           203               True           False
V2L      243              279        456           488              False            True
PER      188              191        271           257               True            True
HPC      124              179        220           307              False           False

HPC single units by subregion (rat-16 only has subregion labels): {'CA3': 47, 'CA1': 40, 'DG': 21} ; expected CA1 59, CA3 88, DG 32
single units per rat and area (A):
area    HPC  PER  S1BF  V2L
rat                        
rat-14   16   64    30   27
rat-16  108   55    44   49
[... 343 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cd $TMPDIR && python - <<'EOF'
s=open('nb4.py').read()
old='''print("\\nseed sensitivity, % significant (count reading), seeds +0..+4000:"); print(seed_pct.to_string())'''
new='''print("\\nseed sensitivity, % significant (count reading), seeds +0..+4000:"); print(seed_pct.to_string())
for rd in ("count", "conv"):
    for k in light[rd]:
        tb, _ = light_tables(rd, k=k)
        print(f"{rd} seed +{k}: corrected p (p0 0.05, x4 / x8):", {f"{a} {c}": (round(tb[(c, '0.05', 4)].loc[a, 'p'], 3), round(tb[(c, '0.05', 8)].loc[a, 'p'], 3)) for a in vita.AREAS for c in ("V>T", "VT>T")})'''
assert old in s; s=s.replace(old,new)
old2='''print("seed sensitivity, %:", {k: (S_all.join(v[0]).groupby("area").sig.mean() * 100).round(1).to_dict() for k, v in on4.items()})'''
new2='''for k, v in on4.items():
    tb = prop_table(S_all.join(v[0]), "sig", 0.05, 4)
    print(f"seed +{k}:", {a: (tb.loc[a, "pct"], tb.loc[a, "p"]) for a in vita.AREAS})'''
assert old2 in s; s=s.replace(old2,new2)
open('nb4.py','w').write(s)
EOF
cat > $TMPDIR/nb7.py <<'EOF'
# %% md
# ## Population decoding claims: estimate of the computation
#
# fig6a, fig6b, fig6c, fig6f, fig6e (two claims), fig7b, fig7c, per-no-object-multisensory and fig8c use random forests of 200 trees on pseudo-populations of 100 units, in 300 ms bins advanced by 10 ms, 3 x 3 cross-validation and 100 repetitions, with a shuffled-label distribution for significance (Methods, Population decoding). One fit is timed here on data of the size the method uses, and the total is estimated.

# %% [decoding-estimate]
from sklearn.ensemble import RandomForestClassifier
rng_d = np.random.default_rng(seed("fig6a-v2l-population-visual-object"))
Xd = rng_d.normal(size=(12, 100)); yd = np.repeat([0, 1], 6)
t0 = time.time()
for _ in range(5):
    RandomForestClassifier(n_estimators=200, random_state=0, n_jobs=1).fit(Xd[:8], yd[:8]).predict(Xd[8:])
fit_s = (time.time() - t0) / 5
print(f"one fit and prediction, 200 trees: {fit_s:.3f} s")
# fig6a alone: 4 areas x 2 modalities x 2 choice sides x 200 time steps (2 s) x 9 folds x 100 repetitions,
# and as many again for the shuffled-label distribution (100 shuffles assumed).
n6a = 4 * 2 * 2 * 200 * 9 * 100 * 2
print(f"fig6a: {n6a:,} fits, about {n6a * fit_s / 3600 / 4:.0f} h on 4 cores")
n7b = 4 * 1 * 1400 * 9 * 100 * 2  # cross-modal decoder, NPR-aligned through the 12 s ITI (about 14 s of steps)
print(f"fig7b and fig7c: {n7b:,} fits, about {n7b * fit_s / 3600 / 4:.0f} h on 4 cores")
print(f"time used by this notebook so far: {(time.time() - T0) / 60:.1f} min")

# %% md
# **Result: blocked (too_large)** for the ten decoding claims: each of fig6a and fig7b alone needs hundreds of hours of fits at the measured rate, against a limit of an hour for the notebook. None was run.

# %% md
# ## Summary
#
# | Claim | Outcome |
# |---|---|
# | unit-counts | not reproduced |
# | fig1d-above-chance | reproduced |
# | fig1d-multisensory-better | reproduced |
# | fig1e-multisensory-regardless-of-touches | reproduced |
# | fig2d-per-no-sampling-preference | not reproduced |
# | fig2c-sensory-choice-phase | partially reproduced |
# | fig2e-per-post-npr-preference | partially reproduced |
# | fig3d-light-onset-v2l-hpc | partially reproduced |
# | fig3d-light-onset-absent-s1bf-per | not reproduced |
# | fig3e-v2l-touch-suppresses-light | partially reproduced |
# | fig4c-touch-s1bf-hpc | partially reproduced |
# | fig4c-touch-absent-v2l-per | not reproduced |
# | fig4e-touch-onset-s1bf-only | partially reproduced (seed sensitive) |
# | hpc-subfields-pooled | reproduced |
# | fig5f-v2l-visual-object-cells, fig5f-no-object-cells-other-areas, v2l-object-auroc-control | blocked, methods_underspecified |
# | v2l-object-a-preference | blocked, metadata_insufficient |
# | fig6a, fig6b, fig6c, fig6f, fig6e (2), fig7b, fig7c, per-no-object-multisensory, fig8c | blocked, too_large |
# | fig8b-per-no-choice-at-turn | not reproduced |
# | fig8d-choice-peaks-after-npr-in-per, per-choice-cells-around-npr, fig10d, fig10f, fig10g, fig10h | blocked, methods_underspecified |
# | fig9a-licking-defines-iop | not reproduced (assumed) |
#
# A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.
#
# **How the analysis differs from the paper's.** The dataset holds 25 of the paper's 27 sessions and fewer units than the paper in V2L and HPC; rat-27's units mostly have no area label, and the tetrode names give areas that do not match the paper's per-rat counts (variant B shows the alternative). Single units were selected from the spikes by the Methods' criteria. The GLM's significance test could not be matched to the paper's chance level, so the GLM claims are blocked. The decoding claims were not run.
#
# **What was found about the dataset.** Two sessions fewer than the paper; per-rat and per-area unit counts that do not match Supplementary Table S1; area labels missing for most of rat-27's units and given as a different field for rat-16; object codes -2 and 2 that are not described. The pickles need neo 0.8 to open; current neo cannot read them.
EOF
echo ok
```

```
Wed Dec 16 07:24:35 UTC 2026
ok
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && python - <<'EOF'
def ins(fn, before_marker, text):
    s=open(fn).read()
    assert before_marker in s, (fn, before_marker)
    s=s.replace(before_marker, text+before_marker,1); open(fn,'w').write(s)
def app(fn, text):
    open(fn,'a').write(text)
ins('nb4.py','# %% md\n# ## fig3d-light-onset-absent-s1bf-per','''# %% md
# **Result: partially reproduced.** V2L is significantly above chance for both contrasts under every reading (count: V > T 25.6%, VT > T 15.5%; convolved rate: 28.7%, 17.8%; corrected p at most 0.004). HPC is significant for both under the convolved rate (12.9%, p x8 = 0.035; 16.9%, p x8 = 0.0016) but not under the spike count (10.5% for both, p x4 = 0.092). With the convolved rate, V2L V > T (28.7%) is within 30.9 ± 3.09 and HPC V > T (12.9%) within 13.7 ± 1.37, but V2L VT > T (17.8%, against 34.0 or 31.0) and HPC VT > T (16.9%) are not. No combination of readings puts all four percentages within tolerance.

''')
ins('nb4.py','# %% md\n# ## fig3e-v2l-touch-suppresses-light','''# %% md
# **Result: not reproduced.** S1BF is not above chance under any reading (5.7 to 9.1%, corrected p at least 0.36), but PER is, for V > T under both rate readings (14.2% and 16.2%, Z = 4.6 and 5.3, corrected p < 0.001) and for VT > T under the convolved rate (11.3%, p x4 = 0.0012). PER VT > T by spike count is 7.0% (p x4 = 0.36), near the paper's 5.9 ± 0.59 but outside it.

''')
ins('nb4.py','# %% md\n# ## fig4c-touch-s1bf-hpc','''# %% md
# **Result: partially reproduced.** Among V2L light cells, suppression by touch is significant (count: 11 of 33, 33.3%, Z = 3.76, p x4 = 0.0003; convolved rate: 15 of 37, 40.5%) and enhancement is not (0% and 2.7%); in HPC neither is (suppressed 30.8% of 13, p x4 = 0.054, and 18.8% of 16, p x4 = 0.19; enhanced 0%). The pattern of significance is the paper's; the percentages are not (V2L suppressed 33 to 41% against 10.9 ± 1.09, V2L enhanced 0 to 2.7% against 4.4, HPC enhanced 0% against 10.5).

''')
ins('nb4.py','# %% md\n# ## fig4c-touch-absent-v2l-per','''# %% md
# **Result: partially reproduced.** S1BF and HPC are significantly above chance for T > V and VT > V under both windows (S1BF 46.5 to 48.9%, HPC 37.1 to 43.5%, corrected p < 0.001), but at about twice the paper's percentages (19.3, 18.0, 28.1 and 29.5), and V2L and PER are far above chance too (next claim). Sampling lasts longer in T and VT trials (medians 0.44 and 0.40 s) than in V trials (0.21 s), which the coarse windows confound with touch.

''')
ins('nb4.py','# %% md\n# ## fig4e-touch-onset-s1bf-only','''# %% md
# **Result: not reproduced.** V2L (21.8 to 31.8%) and PER (25.1 to 45.7%) are significantly above chance for both contrasts under both windows (Z 4.5 to 14.2, corrected p < 0.001), under all five seeds.

''')
ins('nb4.py','# %% md\n# ## hpc-subfields-pooled','''# %% md
# **Result: partially reproduced (seed sensitive).** S1BF units are modulated by touch onsets above chance (36.4%, Z = 6.12, corrected p < 0.001) and PER (7.6%, p x4 = 0.17) and HPC (5.6%) are not. V2L is not under the claim's seed (10.1%, p x4 = 0.11) but is under three of the other four seeds (12.4% to 14.0%, see the per-seed lines). The percentages are outside tolerance (S1BF 36.4 against 22.2, V2L 10.1 against 5.0, PER 7.6 against 5.3, HPC 5.6 against 2.7). Half of the significant S1BF units fire less after touch onset (16 of 32 have AUROC above 0.5).

''')
app('nb4.py','''
# %% md
# **Result: reproduced, on rat-16's units only.** No pair of subregions differs after Bonferroni over 15 tests (smallest corrected p 0.33, V > T in CA1 20.0% against CA3 4.3%). rat-14's HPC units have no subregion label.
''')
ins('nb5.py','# %% md\n# ## GLM claims','''# %% md
# **Result: not reproduced.** PER firing differs between left and right choices in the first second after sample start: the percentage of significant PER cells exceeds 5% at 93 of 100 steps (maximum 25.5%), and 59.6% of PER cells are significant at some step against a surrogate rate of 38.4% (Z = 7.5, corrected p < 1e-12), under all five seeds. S1BF, V2L and HPC also exceed chance (72 to 90 steps of 100).

''')
app('nb5.py','''
# %% md
# **Result: not reproduced, resting on the attempt's choice of test** (the paper gives no test for Fig. 9a). First licks come at the same median latency after rewarded and unrewarded pokes (0.305 and 0.314 s), but lick rates already differ before the end of the IOP: from 0.275 s with sessions paired (2 of 10 bins before the per-session IOP of 0.52 s, 27 of 38 before the pooled IOP of 1.92 s) and from 0.075 s with trials pooled. After the IOP they differ in nearly every bin (47 of 50 and 22 of 22). One session's 95th percentile is 1284 s (licks missing at the chosen port in more than 5% of its trials), which is why the pooled IOP is long.
''')
app('nb6.py','''
# %% md
# **Result (fig8d-choice-peaks-after-npr-in-per, per-choice-cells-around-npr, fig10d-per-outcome-earliest, fig10f-per-outcome-in-iop, fig10g-per-omission-majority, fig10h-per-choice-and-outcome-in-iop): blocked (methods_underspecified).** These rest on the same GLM test as fig5f, whose chance level could not be brought near the paper's (about 45% of units significant with shuffled labels with the rate in Hz, under 1% with spikes per 100 ms), so the selection is not the paper's. With the rate in Hz almost every unit is selected (all 302 PER units are choice cells under the likelihood-ratio test). For the record, no combination of readings run satisfies any of these criteria: fig8d's timing and left fractions fail in all 16 combinations; PER choice cells are 84 to 95% (Hz) or 5.6 to 7.9% (per 100 ms) within 1 s after the NPR against 12.2%; PER never has the highest cumulative outcome magnitude in fig10d; fig10f never shows PER alone above chance; fig10g never has the 18 to 5 majority; and fig10h's PER outcome mode never falls in the IOP.
''')
EOF
cat nb1.py nb2.py nb3.py nb4.py nb5.py nb6.py nb7.py > nball.py && . venv/bin/activate && python py2nb.py nball.py entries/fiorilli-2024/reproduce_fiorilli_2024.ipynb && echo built; date -u
```

```
built
Wed Dec 16 07:25:16 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && python devrun.py nb1.py nb7.py 2>&1 | tail -5; cat entries/fouke-2025/README.md | head -60
```

```
first lick on the chosen side after the poke: median 0.307 s, 5-95% 0.132 to 1.92 s, n = 3543
one fit and prediction, 200 trees: 0.237 s
fig6a: 5,760,000 fits, about 95 h on 4 cores
fig7b and fig7c: 10,080,000 fits, about 166 h on 4 cores
time used by this notebook so far: 0.1 min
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
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/fiorilli-2024 && cat > entry.yaml <<'EOF'
schema_version: 1
name: fiorilli-2024
type: reproduction
title: Object identity and reward outcome in the rat sensory cortical-hippocampal hierarchy (Fiorilli et al. 2024)
description: Tests the findings of Fiorilli et al. (2024) on EBRAINS dataset 10.25493/AM91-2D, which holds
  tetrode recordings from S1BF, V2L, PER and HPC of 4 rats in 25 sessions of a visual, tactile and
  visuotactile object discrimination task, with trial tables, whisker touches and licks. It tests the
  behaviour, the unit counts, the task-phase peaks, the light and touch responses and the choice
  coding at the turn; the GLM claims are analysed and blocked, and the population decoding claims are
  blocked as too large.
license: Apache-2.0
notebooks:
- path: reproduce_fiorilli_2024.ipynb
  title: Reproducing Fiorilli et al. (2024) from EBRAINS dataset 10.25493/AM91-2D
  runtime_minutes: 25
helpers:
- vita.py
related:
- id: ebrains:AM91-2D/v1
  relation: uses_data
- id: doi:10.1093/cercor/bhae002
  relation: reproduces
EOF
cat > requirements.in <<'EOF'
aiohttp
fsspec
matplotlib
numpy
pandas
requests
scikit-learn
scipy
statsmodels
EOF
cd  && python tools/entry.py lock entries/fiorilli-2024 2>&1 | tail -5; python tools/entry.py check entries/fiorilli-2024 2>&1 | tail -20
```

```
wrote fiorilli-2024/requirements.lock.txt (Python 3.13, with hashes)
0 error(s)
```

**Agent calls Bash**

```bash
echo quantities >> entries/fiorilli-2024/requirements.in && python tools/entry.py lock entries/fiorilli-2024 2>&1 | tail -2 && date -u && time python tools/entry.py all entries/fiorilli-2024 2>&1 | tail -30; date -u
```

```
wrote fiorilli-2024/requirements.lock.txt (Python 3.13, with hashes)
Wed Dec 16 07:25:46 UTC 2026
Installed kernelspec registry-fiorilli-2024 in executed/fiorilli-2024/.venv/share/jupyter/kernels/registry-fiorilli-2024
0 error(s)
pass  reproduce_fiorilli_2024.ipynb  (1009 s)

real	17m1.733s
user	37m3.623s
sys	0m12.384s
Wed Dec 16 07:42:48 UTC 2026
```

**Agent calls Bash**

```bash
ls executed/fiorilli-2024/; python - <<'EOF' > $TMPDIR/out.txt
import nbformat
nb=nbformat.read('executed/fiorilli-2024/reproduce_fiorilli_2024.ipynb',4)
for c in nb.cells:
    if c.cell_type!='code': continue
    tags=c.metadata.get('tags',[])
    print('=====',tags)
    for o in c.get('outputs',[]):
        if o.get('name')=='stdout': print(o['text'][:6000])
        elif o.output_type=='error': print('ERROR',o.ename,o.evalue)
EOF
grep -n "ERROR\|=====" $TMPDIR/out.txt | head -50; sed -n '/finding-sessions/,/claim:unit-counts/p' $TMPDIR/out.txt
```

```
reproduce_fiorilli_2024.ipynb
result.json
1:===== []
57:===== ['sanity']
126:===== ['finding-sessions']
129:===== ['finding-area-labels']
145:===== ['finding-unit-counts']
154:===== ['finding-object-codes']
167:===== []
168:===== ['claim:unit-counts']
197:===== ['claim:fig1d-above-chance']
228:===== ['claim:fig1d-multisensory-better']
232:====================================================
245:===================================================
253:===== ['claim:fig1e-multisensory-regardless-of-touches']
272:===== ['claim:fig2d-per-no-sampling-preference']
306:===== ['claim:fig2c-sensory-choice-phase']
336:===== ['claim:fig2e-per-post-npr-preference']
368:===== ['claim:fig3d-light-onset-v2l-hpc']
443:===== ['claim:fig3d-light-onset-absent-s1bf-per']
[... 61 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 395,410p $TMPDIR/out.txt; sed -n 597,622p $TMPDIR/out.txt; sed -n 643,672p $TMPDIR/out.txt | cut -c1-200
```

```
rate reading: conv; surrogate fractions {'V>T': 0.048, 'VT>T': 0.049}
V>T
       k    n   pct     z    p x4    p x8  z (p0 surr)  p x8 (p0 surr)
area                                                                  
S1BF   5   88   5.7  0.28  1.5646  3.1293         0.34          2.9394
V2L   37  129  28.7  5.95  0.0000  0.0000         5.99          0.0000
PER   49  302  16.2  5.29  0.0000  0.0000         5.36          0.0000
HPC   16  124  12.9  2.63  0.0173  0.0346         2.68          0.0298
VT>T
       k    n   pct     z    p x4    p x8  z (p0 surr)  p x8 (p0 surr)
area                                                                  
S1BF   8   88   9.1  1.33  0.3638  0.7276         1.38          0.6702
V2L   23  129  17.8  3.81  0.0003  0.0006         3.85          0.0005
PER   34  302  11.3  3.44  0.0012  0.0023         3.52          0.0017
HPC   21  124  16.9  3.54  0.0008  0.0016         3.58          0.0013
areas B, V>T and VT>T (p0 0.05, x4):
===== ['claim:fig4e-touch-onset-s1bf-only']
47 s
touch onsets per session: {'rat-14_190130': 91, 'rat-14_190131': 99, 'rat-14_190202': 58, 'rat-14_190204': 99, 'rat-14_190205': 83, 'rat-14_190206': 61, 'rat-14_190207': 77, 'rat-16_181012': 138, 'rat-16_181013': 184, 'rat-16_181015': 165, 'rat-16_181016': 270, 'rat-16_181021': 262, 'rat-16_181022': 455, 'rat-16_181023': 500, 'rat-16_181024': 351, 'rat-16_181025': 399, 'rat-16_181029': 358, 'rat-26_190625': 211, 'rat-26_190626': 278, 'rat-26_190627': 129, 'rat-26_190702': 263, 'rat-27_191128': 48, 'rat-27_191204': 181, 'rat-27_191209': 257, 'rat-27_191210': 227}
touch frames of touch_L/touch_R found among the tracked video frames: 1.0 (first 3 sessions)
[... 51 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 425,442p $TMPDIR/out.txt | cut -c1-900; sed -n 714,725p $TMPDIR/out.txt
```

```
VT>T   7.0   7.0   6.6   6.6   7.0
S1BF V>T    6.8   6.8   6.8   5.7   5.7
     VT>T   8.0   8.0   6.8   8.0   9.1
V2L  V>T   25.6  24.8  24.8  24.8  24.8
     VT>T  15.5  15.5  15.5  14.7  15.5
count seed +0: corrected p (p0 0.05, x4 / x8): {'S1BF V>T': (np.float64(0.997), np.float64(1.994)), 'S1BF VT>T': (np.float64(0.611), np.float64(1.223)), 'V2L V>T': (np.float64(0.0), np.float64(0.0)), 'V2L VT>T': (np.float64(0.002), np.float64(0.004)), 'PER V>T': (np.float64(0.0), np.float64(0.0)), 'PER VT>T': (np.float64(0.364), np.float64(0.728)), 'HPC V>T': (np.float64(0.092), np.float64(0.185)), 'HPC VT>T': (np.float64(0.092), np.float64(0.185))}
count seed +1000: corrected p (p0 0.05, x4 / x8): {'S1BF V>T': (np.float64(0.997), np.float64(1.994)), 'S1BF VT>T': (np.float64(0.611), np.float64(1.223)), 'V2L V>T': (np.float64(0.0), np.float64(0.0)), 'V2L VT>T': (np.float64(0.002), np.float64(0.004)), 'PER V>T': (np.float64(0.0), np.float64(0.0)), 'PER VT>T': (np.float64(0.364), np.float64(0.728)), 'HPC V>T': (np.float64(0.092), np.float64(0.185)), 'HPC VT>T': (np.float64(0.054), np.float64(0.108))}
count seed +2000: corrected p (p0 0.05, x4 / x8): {'S1BF V>T': (np.float64(0.997), np.float64(1.994)), 'S1BF VT>T': (np.float64(0.997), np.float64(1.994)), 'V2L V>T': (np.float64(0.0), np.float64(0.0)), 'V2L VT>T': (np.float64(0.002), np.float64(0.004)), 'PER V>T': (np.float64(0.0), np.float64(0.0)), 'PER VT>T': (np.float64(0.514), np.float64(1.027)), 'HPC V>T': (np.float64(0.156), np.float64(0.312)), 'HPC VT>T': (np.float64(0.054), np.float64(0.108))}

count seed +3000: corrected p (p0 0.05, x4 / x8): {'S1BF V>T': (np.float64(1.565), np.float64(3.129)), 'S1BF VT>T': (np.float64(0.611), np.float64(1.223)), 'V2L V>T': (np.float64(0.0), np.float64(0.0)), 'V2L VT>T': (np.float64(0.004), np.float64(0.007)), 'PER V>T': (np.float64(0.0), np.float64(0.0)), 'PER VT>T': (np.float64(0.514), np.float64(1.027)), 'HPC V>T': (np.float64(0.156), np.float64(0.312)), 'HPC VT>T': (np.float64(0.054),
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && python - <<'EOF'
s=open('nball.py').read()
old="No combination of readings puts all four percentages within tolerance.\n"
new="No combination of readings puts all four percentages within tolerance. HPC V > T with the convolved rate depends on the seed: corrected p x4 is 0.017, 0.054, 0.017, 0.031 and 0.031 over the five seeds (x8: 0.035 to 0.108); the outcome is the same under all five.\n"
assert old in s; s=s.replace(old,new); open('nball.py','w').write(s)
EOF
. venv/bin/activate && python py2nb.py nball.py entries/fiorilli-2024/reproduce_fiorilli_2024.ipynb && echo ok
```

```
ok
Shell cwd was reset to
```

**Agent calls Bash**

```bash
grep -n "^[a-z_]*:" attempts/fouke-2025-01.yaml; grep -n -A12 "^findings:" attempts/fouke-2025-01.yaml | head -30; grep -n -B2 -A8 "outcome: blocked" attempts/fouke-2025-01.yaml | head -30; ls schemas 2>/dev/null | head
```

```
1:schema_version: 3
2:id: fouke-2025-01
3:datasets:
9:paper: doi:10.1016/j.cub.2025.04.027
10:date: 2026-10-14
11:entry: fouke-2025
12:provenance:
23:inputs:
35:outcomes:
244:findings:
314:verifications:
626:findings_review:
244:findings:
245-- kind: data_missing
246-  statement: The dandiset holds only the freely swimming tracking of Figure 1 and Figure S1. The
247-    two-photon imaging and the head-fixed tail tracking behind Figures 2 to 4 are not in it, and
248-    the GitLab repository the paper names for all behavioural and imaging data holds analysis
249-    notebooks only. Nine of the paper's main findings cannot be tested.
250-- kind: metadata_insufficient
251-  statement: The stimulus codes 0 to 20 have no names or description in the files or the
[... 40 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'EOF'
import json
s=json.load(open('schemas/attempt.schema.json'))
def show(d,ind=0,depth=0):
    if depth>3: return
    for k,v in d.get('properties',{}).items():
        print(' '*ind+k, v.get('type',''), v.get('enum',''), (v.get('description','') or '')[:100])
        if v.get('type')=='object': show(v,ind+2,depth+1)
        if v.get('type')=='array' and isinstance(v.get('items'),dict):
            it=v['items']
            if '$ref' in it: print(' '*(ind+2)+'ref',it['$ref'])
            show(it,ind+2,depth+1)
show(s)
print(list(s.get('$defs',s.get('definitions',{})).keys()))
print(s.get('required'))
EOF
```

```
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
  reason string  
[... 92 more lines not kept]
```

**Agent calls Bash**

```bash
cat papers/datasets/fiorilli-2024.yaml; ls attempts | grep -i ebrains | head; grep -rl "archive: ebrains" attempts | head -2 | xargs -I{} sed -n 1,12p {}
```

```
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.1093/cercor/bhae002
title: 'Neural correlates of object identity and reward outcome in the sensory cortical-hippocampal hierarchy:
  coding of motivational information in perirhinal cortex'
datasets:
- archive: ebrains
  id: am91-2d
  relation: primary
schema_version: 3
id: yang-2019-01
datasets:
- archive: ebrains
  id: 93YQ-6QM
  version: v1
  doi: 10.25493/93YQ-6QM
  relation: primary
paper: doi:10.1093/cercor/bhz324
date: '2026-12-15'
entry: yang-2019
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && python - <<'EOF'
s=open('nball.py').read()
a="**Result: partially reproduced (seed sensitive).** S1BF units"
assert a in s; s=s.replace(a,"**Result: partially reproduced.** S1BF units")
b="(12.4% to 14.0%, see the per-seed lines)."
assert b in s; s=s.replace(b,"(12.4% to 14.0%, corrected p 0.007 to 0.022, see the per-seed lines); with S1BF above chance and the percentages outside tolerance under every seed, the outcome is the same under all five.")
c="| fig4e-touch-onset-s1bf-only | partially reproduced (seed sensitive) |"
assert c in s; s=s.replace(c,"| fig4e-touch-onset-s1bf-only | partially reproduced |")
open('nball.py','w').write(s)
EOF
. venv/bin/activate && python py2nb.py nball.py entries/fiorilli-2024/reproduce_fiorilli_2024.ipynb && echo ok
```

```
ok
Shell cwd was reset to
```

**Agent**

Now the README and the attempt record.

**Agent calls Write**

```json
{
 "file_path": "entries/fiorilli-2024/README.md",
 "content": "# Fiorilli et al. (2024) from EBRAINS dataset 10.25493/AM91-2D\n\nTests the findings of [Fiorilli et al. (2024)](https://doi.org/10.1093/cercor/bhae002) on\n[EBRAINS 10.25493/AM91-2D](https://doi.org/10.25493/AM91-2D) (v1), which holds tetrode\nrecordings from S1BF, V2L, PER and HPC of 4 rats in 25 sessions of a visual, tactile and\nvisuotactile object discrimination task, with trial tables, whisker touches per video frame and\nlick events.\n\n| Claim | Outcome |\n|---|---|\n| unit-counts | Not reproduced |\n| fig1d-above-chance | Reproduced |\n| fig1d-multisensory-better | Reproduced |\n| fig1e-multisensory-regardless-of-touches | Reproduced |\n| fig2d-per-no-sampling-preference | Not reproduced |\n| fig2c-sensory-choice-phase | Partially reproduced |\n| fig2e-per-post-npr-preference | Partially reproduced |\n| fig3d-light-onset-v2l-hpc | Partially reproduced |\n| fig3d-light-onset-absent-s1bf-per | Not reproduced |\n| fig3e-v2l-touch-suppresses-light | Partially reproduced |\n| fig4c-touch-s1bf-hpc | Partially reproduced |\n| fig4c-touch-absent-v2l-per | Not reproduced |\n| fig4e-touch-onset-s1bf-only | Partially reproduced |\n| hpc-subfields-pooled | Reproduced |\n| fig8b-per-no-choice-at-turn | Not reproduced |\n| fig9a-licking-defines-iop | Not reproduced (rests on an assumption) |\n| GLM claims (fig5f two claims, v2l-object-auroc-control, fig8d, per-choice-cells-around-npr, fig10d, fig10f, fig10g, fig10h) | Blocked: methods underspecified |\n| v2l-object-a-preference | Blocked: metadata insufficient |\n| Population decoding (fig6a, fig6b, fig6c, fig6f, fig6e two claims, fig7b, fig7c, per-no-object-multisensory, fig8c) | Blocked: too large |\n\nA failure to reproduce here may be a failure of this attempt, not of the paper: see the\nreasoning and the differences from the paper's method.\n\nThe attempt record, with the reasons and the differences from the paper's method, is\n[`attempts/fiorilli-2024-01.yaml`](../../attempts/fiorilli-2024-01.yaml).\n\n- `reproduce_fiorilli_2024.ipynb`: the analysis. It takes about 17 minutes: 4 to stream the 25\n  session pickles (5.5 GB) and 8 for the GLM fits.\n- `vita.py`: reading the neo 0.8 pickles without neo (current neo cannot unpickle them), the\n  area of each unit, the single-unit criteria, convolved and time-warped rates, AUROC permutation\n  tests, touch onsets, licks, the proportion z-test and a batched Poisson GLM. Other notebooks on\n  this dataset can import it.\n\nChecks made on the data (notebook, cell `sanity`): sessions, trials and modality codes per session;\nthat the modality codes match the light and touch events (M is visuotactile, P the catch trials);\nthat each object goes with one side in correct trials; the order and durations of sample start,\nretraction and poke; that spike times are sorted, in seconds, and agree with the files' own firing\nrates; that touch frames fall on tracked video frames; the clock, by a contrast of V2L rates between\nvisual and tactile trials just after sample start (present) and 2 s before it (absent), and by the\nfirst lick after the poke (median 0.31 s).\n\nProblems found in the data: 25 sessions where the paper has 27; area labels that are missing for\nmost of rat-27's units and given in a different field for rat-16; per-rat and per-area unit counts\nthat do not match the paper's Supplementary Table S1; object codes -2 and 2 that are not described,\nand no names for the objects.\n"
}
```

```
File created successfully at: entries/fiorilli-2024/README.md (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
date -u; time python tools/entry.py all entries/fiorilli-2024 2>&1 | tail -5; date -u
```

```
Wed Dec 16 07:43:49 UTC 2026
Installed kernelspec registry-fiorilli-2024 in executed/fiorilli-2024/.venv/share/jupyter/kernels/registry-fiorilli-2024
0 error(s)
pass  reproduce_fiorilli_2024.ipynb  (1005 s)

real	16m59.397s
user	36m45.767s
sys	0m13.256s
Wed Dec 16 08:00:49 UTC 2026
```

**Agent calls Write**

```json
{
 "file_path": "attempts/fiorilli-2024-01.yaml",
 "content": "schema_version: 3\nid: fiorilli-2024-01\ndatasets:\n- archive: ebrains\n  id: AM91-2D\n  version: v1\n  doi: 10.25493/AM91-2D\n  relation: primary\npaper: doi:10.1093/cercor/bhae002\ndate: '2026-12-16'\nentry: fiorilli-2024\nprovenance:\n  kind: agent\n  accountable:\n    name: CatalystNeuro\n  agent:\n    harness: Claude Code\n    model: claude-opus-5-5\n    protocol: pilot-20\n  runner:\n    platform: GitHub Actions\n    url: https://github.com/encorescience/encore-registry/actions/runs/49728063082\noutcomes:\n- claim: unit-counts\n  outcome: not_reproduced\n  notebook: reproduce_fiorilli_2024.ipynb\n  output: claim:unit-counts\n  measured: [25, 88, 129, 302, 124, 177, 250, 477, 220]\n  notes: The dataset holds 25 sessions (7, 10, 4 and 4 per rat), not 27. Single units by the\n    Methods' criteria, computed from the spikes, are S1BF 88, V2L 129, PER 302 and HPC 124 under the\n    files' area labels; only S1BF is within 10% of the paper. All units are 177, 250, 477 and 220\n    against 203, 488, 257 and 307. Counting rat-27's units on tetrodes named per or peri (area\n    'unkown' in the files) as V2L, which Supplementary Table S1 suggests, gives 243 V2L and 188 PER\n    single units and 456 and 271 units in all, so that PER and the all-unit counts of V2L and PER\n    are within tolerance, while V2L single units and HPC (124 single, CA1 40, CA3 47, DG 21) are\n    not. The files' own good_unit flag marks 317 units.\n  deviations:\n  - Single units were selected from the spikes by the Methods' criteria (ISI violations under\n    1.2 ms below 0.5%, the files' isolation_distance above 5, mean rate above 0.5 Hz from 8 s\n    before to 5 s after the NPR), as the files do not mark the paper's selection.\n  - Areas come from the files' tetrode_area (rat-14, rat-26), area (rat-16, whose CA1 Ventral,\n    HC_DV, LEC, TEA and MTPa units are left out) and, for rat-27's 'unkown' units, the tetrode name.\n    HPC is kept for rat-14 and rat-16 only, as the paper recorded HPC in 2 rats (Results, Behavioral\n    results and multi-area electrophysiology, paragraph 2) and Table S1 gives 0 HPC units for two\n    rats; this leaves out 10 units of rat-26 and 31 of rat-27 on hippocampal tetrodes.\n- claim: fig1d-above-chance\n  outcome: reproduced\n  notebook: reproduce_fiorilli_2024.ipynb\n  output: claim:fig1d-above-chance\n  notes: Per session fraction correct, V 0.718, T 0.734, VT 0.851 and catch 0.528. Against 0.5,\n    T(24) = 14.03, 15.29 and 26.07 (corrected p below 1e-11) for V, T and VT, and T(20) = 0.61 for\n    catch trials (corrected p 1). Against the mean catch performance V, T and VT are also above\n    (T = 12.2 to 24.0). The test has 24 degrees of freedom (25 sessions) where the paper has 27;\n    rat-27's 4 sessions have no catch trials, so catch performance rests on 21 sessions.\n  deviations:\n  - 25 sessions, against 28 values implied by the paper's 27 degrees of freedom.\n- claim: fig1d-multisensory-better\n  outcome: reproduced\n  notebook: reproduce_fiorilli_2024.ipynb\n  output: claim:fig1d-multisensory-better\n  notes: With catch trials among the groups, F = 28.63 (p 3.6e-13), Tukey VT against V p = 0.0008\n    and against T p = 0.0043; without catch trials, F = 23.95 and both p below 0.001. V and T do\n    not differ (p 0.96 and 0.71).\n- claim: fig1e-multisensory-regardless-of-touches\n  outcome: reproduced\n  notebook: reproduce_fiorilli_2024.ipynb\n  output: claim:fig1e-multisensory-regardless-of-touches\n  notes: Touch epochs (runs of consecutive touch frames) between sample start and retraction. Over\n    0 to 21 touches, the range shared by T and VT trials, the VT linear fit lies above the T fit at\n    every count, by 0.092 to 0.188 with trials pooled (1181 T, 756 VT trials) and by 0.113 to 0.179\n    with per-session fractions. Few VT trials have more than 12 touches (under 10 per count).\n- claim: fig2d-per-no-sampling-preference\n  outcome: not_reproduced\n  notebook: reproduce_fiorilli_2024.ipynb\n  output: claim:fig2d-per-no-sampling-preference\n  measured: [0.139, 0.114, 0.14, 0.266]\n  notes: Under axis (b), 8 s from sample start (sampling chance 0.040), PER cells peak during\n    sampling in 13.9% of 302 (Z = 4.98, corrected p below 0.001); under axis (a), 8 s before to 5 s\n    after the NPR (chance 0.025), in 8.9% (Z = 3.95, p = 0.0002). Both are above chance, and the\n    claim of absence fails under both axes and both area variants (10.1% and 15.4% for PER under\n    variant B). S1BF and V2L are 11.4% and 14.0% under (b), near the paper's 11.8 and 11.9; HPC\n    26.6%. The median sampling epoch is 0.32 s, so no 8 s axis gives the 0.12 sampling chance that\n    the paper's Z implies. Measured values are reading (b), in the order PER, S1BF, V2L, HPC.\n  deviations:\n  - Trials are V, T and VT trials with sample start, retraction and poke in that order (2974 of\n    3554); warping to the median times over all of them (Results, Tactile and visual stimulation,\n    paragraph 1; Fig. 2c legend). Times before sample start and after the NPR are shifted with the\n    nearest anchor, a standard choice.\n  - The convolved rate uses an alpha kernel as elephant defines it, centred on its median\n    (elephant's default); the paper names an alpha kernel with sigma 100 ms (Methods, Surgical\n    procedures and electrophysiology) but not its centring, a detail that only shifts rates by a\n    few tens of ms.\n- claim: fig2c-sensory-choice-phase\n  outcome: partially_reproduced\n  notebook: reproduce_fiorilli_2024.ipynb\n  output: claim:fig2c-sensory-choice-phase\n  measured: [0.511, 0.512]\n  notes: S1BF and V2L cells peak in the choice phase above chance under every reading (axis b\n    0.511 and 0.512, chance 0.158, Z = 6.63 and 8.03; axis a 0.420 and 0.457, chance 0.097). Under\n    axis (a) S1BF is within 0.40 plus or minus 0.04 and V2L is above 0.39 plus or minus 0.039;\n    under (b) both are above; under area variant B with axis (a) V2L is 0.350, just below. No\n    reading puts both within tolerance.\n- claim: fig2e-per-post-npr-preference\n  outcome: partially_reproduced\n  notebook: reproduce_fiorilli_2024.ipynb\n  output: claim:fig2e-per-post-npr-preference\n  measured: [0.232, 0.25, 0.178, 0.089]\n  notes: PER cells peak in the second after the NPR above chance (axis b 23.2%, chance 0.125,\n    Z = 4.40; axis a 19.2%, chance 0.077, Z = 5.08), below 28.1 (or 29.4) within 10%. S1BF is also\n    above chance (25.0%, corrected p 0.014; 23.9%, p 0.0007), against the claim. V2L is above\n    chance under axis (a) (16.3%, p 0.017) and not under (b) (17.8%, p 0.23); HPC under neither\n    (8.9%, 8.1%). Measured values are axis (b), in the order PER, S1BF, V2L, HPC.\n- claim: fig3d-light-onset-v2l-hpc\n  outcome: partially_reproduced\n  notebook: reproduce_fiorilli_2024.ipynb\n  output: claim:fig3d-light-onset-v2l-hpc\n  measured: [15.5, 25.6, 10.5, 10.5]\n  notes: V2L is above chance for V > T and VT > T under every reading (spike count 25.6% and\n    15.5%; convolved rate 28.7% and 17.8%; corrected p at most 0.004). HPC is above chance for both\n    with the convolved rate (12.9%, p x8 0.035; 16.9%, p x8 0.0016) and not with the spike count\n    (10.5% for both, p x4 0.092). With the convolved rate V2L V > T (28.7%) and HPC V > T (12.9%)\n    are within tolerance, V2L VT > T (17.8% against 34.0 or 31.0) and HPC VT > T (16.9% against\n    13.7) are not; no combination puts all four within. HPC V > T with the convolved rate depends\n    on the seed (p x4 0.017, 0.054, 0.017, 0.031, 0.031 over the five seeds); the outcome does not.\n    Surrogate false-positive rates are 0.039 to 0.049, so p0 = 0.05 and the surrogate p0 agree.\n    Every session has V, T and VT trials, so the two denominator readings are the same units.\n    Measured values are the spike-count reading, in the order V2L VT > T, V2L V > T, HPC VT > T,\n    HPC V > T.\n- claim: fig3d-light-onset-absent-s1bf-per\n  outcome: not_reproduced\n  notebook: reproduce_fiorilli_2024.ipynb\n  output: claim:fig3d-light-onset-absent-s1bf-per\n  measured: [8.0, 7.0, 6.8, 14.2]\n  notes: S1BF is not above chance under any reading (5.7 to 9.1%, corrected p at least 0.36). PER\n    is above chance for V > T under both rate readings (14.2% and 16.2%, Z = 4.59 and 5.29,\n    corrected p below 0.001) and for VT > T with the convolved rate (11.3%, p x4 0.0012), under\n    all five seeds. PER VT > T by spike count is 7.0% (p x4 0.36). Per rat, PER V > T is 3.1%\n    (rat-14), 12.7% (rat-16), 30.4% (rat-26) and 11.4% (rat-27).\n- claim: fig3e-v2l-touch-suppresses-light\n  outcome: partially_reproduced\n  notebook: reproduce_fiorilli_2024.ipynb\n  output: claim:fig3e-v2l-touch-suppresses-light\n  measured: [33.3, 0.0, 30.8, 0.0]\n  notes: Among V2L light cells, suppression by touch is significant (spike count 11 of 33, 33.3%,\n    Z = 3.76, p x4 0.0003; convolved rate 15 of 37, 40.5%) and enhancement is not (0% and 2.7%).\n    In HPC neither is (suppressed 4 of 13, 30.8%, p x4 0.054; 3 of 16, 18.8%, p x4 0.19; enhanced\n    0%). The pattern of significance holds under all five seeds and both p0 readings; the\n    percentages are not within tolerance (V2L suppressed 33 to 41% against 10.9). Measured values\n    are the spike-count reading.\n- claim: fig4c-touch-s1bf-hpc\n  outcome: partially_reproduced\n  notebook: reproduce_fiorilli_2024.ipynb\n  output: claim:fig4c-touch-s1bf-hpc\n  measured: [46.6, 37.1, 47.7, 41.1]\n  notes: S1BF and HPC are above chance for T > V and VT > V under both windows (S1BF 46.5 to\n    48.9%, HPC 37.1 to 43.5%, corrected p below 0.001, all five seeds), at about twice the paper's\n    19.3, 18.0, 28.1 and 29.5%. Sampling lasts longer in T and VT trials (medians 0.44 and 0.40 s)\n    than in V trials (0.21 s). Measured values are window (a).\n- claim: fig4c-touch-absent-v2l-per\n  outcome: not_reproduced\n  notebook: reproduce_fiorilli_2024.ipynb\n  output: claim:fig4c-touch-absent-v2l-per\n  measured: [31.8, 45.4, 21.8, 25.1]\n  notes: V2L (21.8 to 31.8%) and PER (25.1 to 45.7%) are above chance for both contrasts under\n    both windows (Z 4.5 to 14.2, corrected p below 0.001, all five seeds). Measured values are\n    window (a).\n- claim: fig4e-touch-onset-s1bf-only\n  outcome: partially_reproduced\n  notebook: reproduce_fiorilli_2024.ipynb\n  output: claim:fig4e-touch-onset-s1bf-only\n  measured: [36.4, 10.1, 7.6, 5.6]\n  notes: All 25 sessions have at least 30 touch onsets (48 to 500). S1BF units are modulated above\n    chance (32 of 88, 36.4%, Z = 6.12, corrected p below 0.001; 37.5% under the other four seeds);\n    PER (7.6%, p x4 0.17) and HPC (5.6%) are not. V2L is not under the claim's seed (10.1%, p x4\n    0.11) but is under seeds +1000, +2000 and +3000 (12.4 to 14.0%, p x4 0.007 to 0.022). S1BF is\n    above chance and the percentages outside tolerance under every seed, so the outcome does not\n    change. Half the significant S1BF units fire less after touch onset (16 of 32 with AUROC above\n    0.5).\n- claim: hpc-subfields-pooled\n  outcome: reproduced\n  notebook: reproduce_fiorilli_2024.ipynb\n  output: claim:hpc-subfields-pooled\n  notes: Only rat-16's HPC units carry subregion labels (40 CA1, 47 CA3, 21 DG single units);\n    rat-14's are labelled HPC. No pair of subregions differs on any of the 5 measures after\n    Bonferroni over 15 tests (smallest corrected p 0.33, V > T in CA1 20.0% against CA3 4.3%).\n  deviations:\n  - Tested on rat-16's units only, as rat-14's HPC units have no subregion label.\n- claim: fig5f-v2l-visual-object-cells\n  outcome: blocked\n  blocked_by: methods_underspecified\n  notebook: reproduce_fiorilli_2024.ipynb\n  output: claim:fig5f-v2l-visual-object-cells\n  notes: The analysis ran under both tests of the criterion, both BH spans and two units of the\n    rate. With the rate in Hz, 60.5 to 75.2% of V2L units code object in visual trials; with\n    spikes per 100 ms, 0.8 to 1.6%; the paper reports 9.2%. The paper's chance level for this\n    selection is about 0.05 (its Z values fit p0 = 0.05, claims file). With shuffled object labels\n    this procedure selects about 40 to 60% of units with the rate in Hz and under 1% with spikes per\n    100 ms, so it is not the paper's procedure (protocol, chance levels). The Methods say neither in\n    what unit the rate enters the Poisson model nor how the Z statistic \"comparing the explained\n    variance against a model fit in which the tested predictor had no relation to the firing\n    rates\" is formed, and the Poisson test depends on both. Question for the paper's authors (see\n    findings).\n- claim: v2l-object-a-preference\n  outcome: blocked\n  blocked_by: metadata_insufficient\n  notes: The files code the objects as -1 and 1 (and -2 and 2 in two rat-27 sessions) and do not\n    say which is the paper's object A; the claim needs those labels. It also depends on the\n    selection of fig5f-v2l-visual-object-cells, which is blocked.\n- claim: fig5f-no-object-cells-other-areas\n  outcome: blocked\n  blocked_by: methods_underspecified\n  notebook: reproduce_fiorilli_2024.ipynb\n  output: claim:fig5f-no-object-cells-other-areas\n  notes: Same GLM test as fig5f-v2l-visual-object-cells, blocked for the same reason. With the\n    rate in Hz, 42 to 64% of S1BF, PER and HPC units code object in either modality; with spikes\n    per 100 ms, 0 to 1.6%.\n- claim: v2l-object-auroc-control\n  outcome: blocked\n  blocked_by: methods_underspecified\n  notes: Depends on the object-coding V2L cells of fig5f-v2l-visual-object-cells, which is blocked.\n    Not run.\n- claim: fig6a-v2l-population-visual-object\n  outcome: blocked\n  blocked_by: too_large\n  notebook: reproduce_fiorilli_2024.ipynb\n  output: decoding-estimate\n  notes: One random-forest fit of 200 trees on data of the method's size takes 0.24 s here. This\n    claim alone needs about 5.8 million fits (4 areas, 2 modalities, 2 choice sides, 200 steps,\n    9 folds, 100 repetitions, and as many for 100 shuffles), about 95 h on 4 cores. Not run.\n- claim: fig6b-s1bf-population-tactile-object\n  outcome: blocked\n  blocked_by: too_large\n  notes: The decoder of fig6a-v2l-population-visual-object (about 95 h on 4 cores). Not run.\n- claim: fig6c-per-hpc-no-object-decoding\n  outcome: blocked\n  blocked_by: too_large\n  notes: The decoder of fig6a-v2l-population-visual-object (about 95 h on 4 cores). Not run.\n- claim: fig6f-hpc-amodal-object-after-npr\n  outcome: blocked\n  blocked_by: too_large\n  notes: A trial-type decoder of the same cost per fit as fig6a's, over 4 areas, the NPR-aligned\n    steps and 100 repetitions with shuffles; tens of hours at the measured 0.24 s per fit. Not run.\n- claim: fig6e-modality-decoding\n  outcome: blocked\n  blocked_by: too_large\n  notes: Depends on the trial-type decoder of fig6f-hpc-amodal-object-after-npr, too large. Not\n    run.\n- claim: fig6e-choice-decoding-all-areas\n  outcome: blocked\n  blocked_by: too_large\n  notes: Depends on the trial-type decoder of fig6f-hpc-amodal-object-after-npr, too large. Not\n    run.\n- claim: fig7b-hpc-crossmodal-object\n  outcome: blocked\n  blocked_by: too_large\n  notebook: reproduce_fiorilli_2024.ipynb\n  output: decoding-estimate\n  notes: The cross-modal decoder through the 12 s ITI needs about 10 million fits (4 areas, about\n    1400 steps, 9 folds, 100 repetitions and shuffles), about 166 h on 4 cores. Not run.\n- claim: fig7c-no-crossmodal-object-other-areas\n  outcome: blocked\n  blocked_by: too_large\n  notes: The decoder of fig7b-hpc-crossmodal-object (about 166 h on 4 cores). Not run.\n- claim: per-no-object-multisensory\n  outcome: blocked\n  blocked_by: too_large\n  notes: The within-modality decoder of fig6a-v2l-population-visual-object on VT trials, of the\n    same order of cost. Not run.\n- claim: fig8b-per-no-choice-at-turn\n  outcome: not_reproduced\n  notebook: reproduce_fiorilli_2024.ipynb\n  output: claim:fig8b-per-no-choice-at-turn\n  notes: In the first second after sample start the percentage of choice-significant PER cells\n    exceeds 5% (corrected) at 93 of 100 steps, up to 25.5%, and 59.6% of PER cells are significant\n    at some step against a surrogate rate of 38.4% (Z = 7.52, corrected p 1e-13). The result holds\n    under all five seeds (93 to 99 steps) and in each rat (52.6 to 69.6% of PER cells). S1BF, V2L\n    and HPC also exceed chance (80, 90 and 72 steps).\n- claim: fig8c-per-choice-decoding-after-npr\n  outcome: blocked\n  blocked_by: too_large\n  notes: A random-forest decoder of 200 trees over warped time steps, 4 areas, 2 modalities and\n    100 repetitions with shuffles, of the order of fig6a-v2l-population-visual-object (tens of\n    hours at 0.24 s per fit). Not run.\n- claim: fig8d-choice-peaks-after-npr-in-per\n  outcome: blocked\n  blocked_by: methods_underspecified\n  notebook: reproduce_fiorilli_2024.ipynb\n  output: claim:fig8d-choice-peaks-after-npr-in-per\n  notes: Rests on the GLM test of fig5f-v2l-visual-object-cells, whose chance level is far from\n    the paper's under both rate units, so the choice-cell selection is not the paper's. With the\n    rate in Hz almost every unit is a choice cell (294 to 302 of 302 PER units). None of the 16\n    combinations of test, rate unit, window and preference reading satisfies the criterion; the\n    median peak of PER choice cells is before the NPR under window (a) (-0.37 s) and after under\n    (b) (0.24 s, where V2L and HPC also peak after it), and the PER left fraction is 0.42 to 0.49\n    against 0.622 (rate in Hz).\n- claim: per-choice-cells-around-npr\n  outcome: blocked\n  blocked_by: methods_underspecified\n  notebook: reproduce_fiorilli_2024.ipynb\n  output: claim:per-choice-cells-around-npr\n  notes: Same GLM selection as fig8d-choice-peaks-after-npr-in-per. PER choice cells within 1 s\n    after and before the NPR are 83.8 to 94.7% and 86.1 to 95.0% with the rate in Hz, and 5.6 to\n    7.9% and 8.9 to 12.3% with spikes per 100 ms (reading a); 1.0 to 17.9% and 5.6 to 18.5% by the\n    peak (reading b). None matches 12.2% and 8.0%.\n- claim: fig9a-licking-defines-iop\n  outcome: not_reproduced\n  assumed: true\n  notebook: reproduce_fiorilli_2024.ipynb\n  output: claim:fig9a-licking-defines-iop\n  notes: First licks at the chosen port follow the poke at the same median latency in rewarded and\n    unrewarded trials (0.305 and 0.314 s). The IOP is 1.92 s with trials pooled and 0.52 s as the\n    median of the sessions' 95th percentiles (one session's is 1284 s, as its chosen-port licks are\n    missing in over 5% of trials). Lick rates already differ before the end of the IOP, from\n    0.275 s with sessions paired (2 of 10 bins before 0.52 s, 27 of 38 before 1.92 s) and from\n    0.075 s with trials pooled, and differ in nearly every bin after it (47 of 50, 22 of 22). The\n    outcome rests on the tests the claims file names as the attempt's choice.\n  deviations:\n  - Licks are the beam-break onsets of the lick sensor at the chosen port (lick_L or lick_R,\n    state 'broken', channels marked valid), as the files give no description of the states.\n- claim: fig10d-per-outcome-earliest\n  outcome: blocked\n  blocked_by: methods_underspecified\n  notebook: reproduce_fiorilli_2024.ipynb\n  output: claim:fig10d-per-outcome-earliest\n  notes: Rests on the GLM outcome-cell selection, whose test is blocked under\n    fig5f-v2l-visual-object-cells. In none of the 64 combinations of test, rate unit, model, IOP,\n    baseline and ANOVA groups does PER have the highest cumulative outcome magnitude (HPC is highest\n    in all) with PER's IOP above its baseline in the Tukey test.\n- claim: fig10f-per-outcome-in-iop\n  outcome: blocked\n  blocked_by: methods_underspecified\n  notebook: reproduce_fiorilli_2024.ipynb\n  output: claim:fig10f-per-outcome-in-iop\n  notes: Same GLM selection. In none of the 32 combinations is PER alone above chance; with the\n    rate in Hz, model (a), IOP 1.92 s and window (b), PER is 25.2% (p below 0.001) but S1BF, V2L and\n    HPC are also above chance (23.9, 22.5, 35.5%).\n- claim: fig10g-per-omission-majority\n  outcome: blocked\n  blocked_by: methods_underspecified\n  notebook: reproduce_fiorilli_2024.ipynb\n  output: claim:fig10g-per-omission-majority\n  notes: Same GLM selection. No combination gives a significant error-up majority near 18 to 5;\n    with the rate in Hz correct-up cells are the majority (for example 45 error-up against 76\n    correct-up), with spikes per 100 ms the counts are 0 to 14 against 1 to 6.\n- claim: fig10h-per-choice-and-outcome-in-iop\n  outcome: blocked\n  blocked_by: methods_underspecified\n  notebook: reproduce_fiorilli_2024.ipynb\n  output: claim:fig10h-per-choice-and-outcome-in-iop\n  notes: Same GLM selection. The mode of the PER outcome peak times is 4.45 s after the NPR (rate\n    in Hz) or before the NPR (spikes per 100 ms), never in the IOP; the PER choice mode is 0.15 s\n    (Hz), inside both IOP readings.\nfindings:\n- kind: data_missing\n  about: data\n  severity: major\n  statement: The dataset holds 25 sessions (rat-14 7, rat-16 10, rat-26 4, rat-27 4); the paper\n    reports 27 sessions from the same 4 rats. Which two are missing is not said.\n  notebook: reproduce_fiorilli_2024.ipynb\n  output: finding-sessions\n  versions: [v1]\n- kind: metadata_insufficient\n  about: data\n  severity: major\n  statement: Most of rat-27's units (247 of 288) have tetrode_area 'unkown' and area 'unkown' or\n    'no_data', with only a tetrode name (per, peri, vis, Hipc); rat-16's units have no\n    tetrode_area and give their area in a different field, which includes areas outside the\n    paper's four (CA1 Ventral, HC_DV, LEC, TEA, MTPa). The units' recording areas, which every\n    per-area analysis needs, cannot be read from the files for rat-27, and the tetrode names give\n    counts unlike the paper's (next finding).\n  notebook: reproduce_fiorilli_2024.ipynb\n  output: finding-area-labels\n  versions: [v1]\n- kind: other\n  about: data\n  severity: major\n  statement: Unit counts per rat and area differ from the paper's Supplementary Table S1. Under the\n    files' labels the rats have 252, 496, 177 and 288 units (Table S1 252, 556, 245 and 203 in its\n    rat order, which is not named), and the areas 177 S1BF, 250 V2L, 477 PER and 220 HPC against\n    203, 488, 257 and 307. For rat-14 the totals agree (252) but the areas do not (V2L 48, PER 92,\n    HPC 40 against 57, 45 and 78 for Table S1's rat 1). Counting rat-27's per/peri tetrodes as V2L\n    brings the area totals close to the paper's, which suggests that the tetrode names do not give\n    the areas the paper assigned from histology.\n  notebook: reproduce_fiorilli_2024.ipynb\n  output: finding-unit-counts\n  versions: [v1]\n- kind: metadata_insufficient\n  about: data\n  severity: major\n  statement: The trial table's object column holds -2, -1, 1 and 2 (the values -2 and 2 in 117\n    trials of rat-27's sessions 191128 and 191204), with no description; the paper has two objects,\n    A and B, and the files do not say which code is which object. In correct trials -2 goes with\n    the side of -1 and 2 with that of 1.\n  notebook: reproduce_fiorilli_2024.ipynb\n  output: finding-object-codes\n  versions: [v1]\n- kind: other\n  about: data\n  severity: minor\n  statement: The session files are Python pickles of neo 0.8 objects, which current neo (0.14)\n    cannot unpickle (a reconstructor's signature changed); the dataset's own loader needs Python\n    3.7 and neo 0.8. This attempt read them with an unpickler that replaces the neo classes.\n- kind: methods_unavailable\n  about: paper\n  statement: Question for the paper's authors. In the GLM (Methods, Generalized linear model), in\n    what unit did the convolved rate enter the Poisson regression (spikes per second, or spikes per\n    time bin), and how was the Z statistic that compares \"the explained variance against a model\n    fit in which the tested predictor had no relation to the firing rates\" formed (the Wald z of\n    the coefficient, a likelihood-ratio comparison with the reduced fit, or a comparison with fits\n    on permuted labels)? With the rate in Hz about half the units are significant with shuffled\n    labels, with spikes per 100 ms under 1%, while the reported Z values imply about 5%; this\n    attempt blocked the nine GLM claims on it.\n- kind: methods_unavailable\n  about: paper\n  statement: Question for the paper's authors. What was the extent of the time-warped axis of\n    Fig. 2c to 2e on which chance levels were computed? The median sampling epoch in the data is\n    0.32 s, so the sampling chance of about 0.12 that the reported Z values imply would need an axis\n    of under 3 s, while the 0.125 implied for the 1 s after the NPR needs an 8 s axis.\n"
}
```

```
File created successfully at: attempts/fiorilli-2024-01.yaml (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
python - <<'EOF'
p='attempts/fiorilli-2024-01.yaml'; s=open(p).read()
for a,b in [("(the values -2 and 2 in 117\n    trials of rat-27's sessions 191128 and 191204)","(the values -2 and 2 in 74\n    trials of rat-27's sessions 191128 and 191204)"),
            ("rate in Hz, 42 to 64% of S1BF","rate in Hz, 42 to 73% of S1BF"),
            ("(294 to 302 of 302 PER units)","(288 to 302 of 302 PER units)"),
            ("and the PER left fraction is 0.42 to 0.49","and the PER left fraction is 0.42 to 0.46")]:
    assert a in s, a; s=s.replace(a,b)
open(p,'w').write(s)
import yaml
d=yaml.safe_load(open(p)); print(len(d['outcomes']))
import re
claims=[c['id'] for c in yaml.safe_load(open('claims/fiorilli-2024.yaml'))['claims']]
print(set(claims)-set(o['claim'] for o in d['outcomes']), len(claims))
EOF
python tools/entry.py check entries/fiorilli-2024 2>&1 | tail; ls tools | head -30
```

```
36
set() 36
0 error(s)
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
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
grep -rl "attempt.schema" tools tests 2>/dev/null | head;
```

```
tools/api_schemas/attempt.schema.json
tools/build_site.py
tests/test_build_site.py
tests/test_intake.py
```

**Agent calls Bash**

```bash
grep -n "attempt.schema\|def validate\|jsonschema" tools/build_site.py | head; python - <<'EOF'
import json, yaml, jsonschema
s=json.load(open('schemas/attempt.schema.json'))
d=yaml.safe_load(open('attempts/fiorilli-2024-01.yaml'))
d['date']=str(d['date'])
errs=list(jsonschema.Draft202012Validator(s).iter_errors(d))
print(len(errs)); [print(e.message[:200], list(e.path)) for e in errs[:10]]
EOF
ls tests | head -40
```

```
169:# What a finding is about when its record does not say (schemas/attempt.schema.json, `about`): the paper for these
0
conftest.py
test_build_site.py
test_build_targets.py
test_intake.py
test_notify.py
test_protocol_pin.py
test_publish_site.py
test_readme_row.py
test_replicates.py
test_reuse_targets.py
test_run_requests.py
test_runner.py
```

**Agent calls Bash**

```bash
cd $TMPDIR && grep -n "\*\*" nball.py | grep -v "\*\*Result" ; grep -n -i "rather\|—" nball.py entries/fiorilli-2024/README.md attempts/fiorilli-2024-01.yaml entries/fiorilli-2024/vita.py | head
```

```
4:# **Paper.** Fiorilli, Marchesi, Ruikes, Huis in 't Veld, Buckton, Quintero, Reiten, Bjaalie & Pennartz (2024), "Neural correlates of object identity and reward outcome in the sensory cortical-hippocampal hierarchy: coding of motivational information in perirhinal cortex", Cerebral Cortex 34, bhae002, doi:10.1093/cercor/bhae002.
6:# **Dataset.** EBRAINS "Sensory, perirhinal and hippocampal tetrode recordings during visual, tactile and visuotactile discrimination task in the freely moving rat", DOI 10.25493/AM91-2D, Knowledge Graph id d406a98c-ae5c-4fb3-9f0c-4cf4de9b1094, version v1. The paper cites this DOI (Data Availability Statement) and v1 is the only published version, so it is pinned. Files are streamed from the EBRAINS data proxy into memory. The proxy's `/public/datasets/<id>` route answered 504 for every request on 2026-12-16; its `/buckets/d-<id>` route serves the same objects anonymously (same names and ETags), and is used.
8:# **Text the claims were written from.** The version of record (PMC10847907), its Methods and figure legends, and Supplementary Table 1; claims file `claims/fiorilli-2024.yaml`.
10:# **Claims.** 36 claims. Tested here: unit-counts, fig1d-above-chance, fig1d-multisensory-better, fig1e-multisensory-regardless-of-touches, fig2d-per-no-sampling-preference, fig2c-sensory-choice-phase, fig2e-per-post-npr-preference, fig3d-light-onset-v2l-hpc, fig3d-light-onset-absent-s1bf-per, fig3e-v2l-touch-suppresses-light, fig4c-touch-s1bf-hpc, fig4c-touch-absent-v2l-per, fig4e-touch-onset-s1bf-only, hpc-subfields-pooled, fig8b-per-no-choice-at-turn, fig8d-choice-peaks-after-npr-in-per, per-choice-cells-around-npr, fig9a-licking-defines-iop, fig10d-per-outcome-earliest, fig10f-per-outcome-in-iop, fig10g-per-omission-majority, fig10h-per-choice-and-outcome-in-iop. Analysed but blocked (the procedure's chance level is far from the paper's): fig5f-v2l-visual-object-cells, fig5f-no-object-cells-other-areas, v2l-object-auroc-control. Blocked without analy
[... 7 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && python - <<'EOF'
s=open('nball.py').read()
start=s.index('# **Claims.**'); end=s.index('\n',start)
table='''# Claims (36), as tested here:
#
# | Claims | Status |
# |---|---|
# | unit-counts, fig1d-above-chance, fig1d-multisensory-better, fig1e-multisensory-regardless-of-touches, fig2d-per-no-sampling-preference, fig2c-sensory-choice-phase, fig2e-per-post-npr-preference, fig3d-light-onset-v2l-hpc, fig3d-light-onset-absent-s1bf-per, fig3e-v2l-touch-suppresses-light, fig4c-touch-s1bf-hpc, fig4c-touch-absent-v2l-per, fig4e-touch-onset-s1bf-only, hpc-subfields-pooled, fig8b-per-no-choice-at-turn, fig9a-licking-defines-iop | tested |
# | fig5f-v2l-visual-object-cells, fig5f-no-object-cells-other-areas, fig8d-choice-peaks-after-npr-in-per, per-choice-cells-around-npr, fig10d-per-outcome-earliest, fig10f-per-outcome-in-iop, fig10g-per-omission-majority, fig10h-per-choice-and-outcome-in-iop | analysed, then blocked (methods_underspecified): the GLM test's chance level is far from the paper's |
# | v2l-object-auroc-control | blocked (methods_underspecified), depends on fig5f-v2l-visual-object-cells |
# | v2l-object-a-preference | blocked (metadata_insufficient): object labels A and B not in the files |
# | fig6a, fig6b, fig6c, fig6f, fig6e (modality and choice), fig7b, fig7c, per-no-object-multisensory, fig8c | blocked (too_large), estimate below |'''
s=s[:start]+table+s[end:]
for a,b in [('# **Paper.** ','# Paper. '),('# **Dataset.** ','# Dataset. '),('# **Text the claims were written from.** ','# Text the claims were written from. '),
            ("# **How the analysis differs from the paper's.** ","# How the analysis differs from the paper's. "),('# **What was found about the dataset.** ','# What was found about the dataset. ')]:
    assert a in s, a; s=s.replace(a,b)
open('nball.py','w').write(s)
EOF
grep -n "\*\*[A-Z]" nball.py | grep -v "Result" ; . venv/bin/activate && python py2nb.py nball.py entries/fiorilli-2024/reproduce_fiorilli_2024.ipynb && echo ok
```

```
ok
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && python - <<'EOF'
s=open('nball.py').read()
n=s.count('about 45% of units'); m=s.count('finds a significant object predictor in about 45% of units')
s=s.replace('finds a significant object predictor in about 45% of units','finds a significant object predictor in 40 to 60% of units')
s=s.replace('(about 45% of units significant with shuffled labels','(40 to 60% of units significant with shuffled labels')
open('nball.py','w').write(s); print(n,m, s.count('45%'))
EOF
. venv/bin/activate && python py2nb.py nball.py entries/fiorilli-2024/reproduce_fiorilli_2024.ipynb && cd  && date -u && python tools/entry.py all entries/fiorilli-2024 2>&1 | tail -3; date -u
```

```
2 1 0
Wed Dec 16 08:02:59 UTC 2026
  File "tools/entry.py", line 59, in <module>
    import yaml
ModuleNotFoundError: No module named 'yaml'
Wed Dec 16 08:02:59 UTC 2026
```

**Agent calls Bash**

```bash
date -u && python tools/entry.py all entries/fiorilli-2024 2>&1 | tail -3; date -u
```

```
Wed Dec 16 08:03:01 UTC 2026
Installed kernelspec registry-fiorilli-2024 in executed/fiorilli-2024/.venv/share/jupyter/kernels/registry-fiorilli-2024
0 error(s)
pass  reproduce_fiorilli_2024.ipynb  (1003 s)
Wed Dec 16 08:19:59 UTC 2026
```

**Agent calls Bash**

```bash
python - <<'EOF' > $TMPDIR/out2.txt
import nbformat
nb=nbformat.read('executed/fiorilli-2024/reproduce_fiorilli_2024.ipynb',4)
for c in nb.cells:
    if c.cell_type!='code': continue
    print('=====',c.metadata.get('tags',[]))
    for o in c.get('outputs',[]):
        if o.get('name')=='stdout': print(o['text'])
        elif o.output_type=='error': print('ERROR',o.ename)
EOF
diff <(grep -v " s$\|loaded in\|so far\|one fit and\|fits, about\|^[0-9]* s" $TMPDIR/out.txt | cut -c1-300) <(grep -v " s$\|loaded in\|so far\|one fit and\|fits, about\|^[0-9]* s" $TMPDIR/out2.txt | cut -c1-300) | head -20; grep -c ERROR $TMPDIR/out2.txt; grep "fits, about\|one fit" $TMPDIR/out2.txt; python tools/entry.py handover entries/fiorilli-2024 2>&1 | tail -3; git status --short
```

```
404d403
< 
405a405
> 
756c756,782
<               PER                 18       188            -0.32             0.2
---
>               PER                 18       188            -0.32             0.222              0.5
>               S1BF                15        88            -0.41             0.467              0.6
>               V2L                 33       243             0.00             0.545            0.515
>           b   HPC                 32       124            -0.36             0.531            0.469
>               PER                 22       188            -0.02             0.318            0.545
>               S1BF                17        88            -0.41             0.471            0.588
>               V2L                 40       243            -0.15             0.500            0.475
> expected left fractions: {'S1BF': 0.557, 'V2L': 0.378, 'PER': 0.622, 'HPC': 0.527}
> 
> (timing as claimed, fractions within tolerance) per combination:
> Hz lr      a  left_peak    (False, False)
>               left_mean    (False, False)
>            b  left_peak    (False, False)
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && python - <<'EOF'
s=open('nball.py').read()
a="**Result: blocked (too_large)** for the ten decoding claims: each of fig6a and fig7b alone needs hundreds of hours of fits at the measured rate, against a limit of an hour for the notebook. None was run."
b="**Result: blocked (too_large)** for the ten decoding claims: at the measured rate fig6a alone needs of the order of 100 h on 4 cores and fig7b with fig7c of the order of 170 h, against a limit of an hour for the notebook. None was run."
assert a in s; s=s.replace(a,b); open('nball.py','w').write(s)
EOF
python - <<'EOF'
p='attempts/fiorilli-2024-01.yaml'; s=open(p).read()
for a,b in [("takes 0.24 s here","takes about 0.25 s here"),("about 95 h on 4 cores. Not run.","of the order of 100 h on 4 cores (98 h in the executed run). Not run."),
            ("(about 95 h on 4 cores)","(of the order of 100 h on 4 cores)"),("about 166 h on 4 cores. Not run.","of the order of 170 h on 4 cores (172 h in the executed run). Not run."),
            ("(about 166 h on 4 cores)","(of the order of 170 h on 4 cores)"),("at the measured 0.24 s per fit","at the measured 0.25 s per fit"),("hours at 0.24 s per fit","hours at 0.25 s per fit")]:
    n=s.count(a); assert n, a; s=s.replace(a,b)
open(p,'w').write(s)
EOF
grep -n "0.24\|95 h\|166 h" attempts/fiorilli-2024-01.yaml
```

```
294:    (b) (0.24 s, where V2L and HPC also peak after it), and the PER left fraction is 0.42 to 0.46
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && venv/bin/python py2nb.py nball.py entries/fiorilli-2024/reproduce_fiorilli_2024.ipynb && cd  && date -u && python tools/entry.py all entries/fiorilli-2024 2>&1 | tail -2; date -u
```

```
Wed Dec 16 08:20:48 UTC 2026
0 error(s)
pass  reproduce_fiorilli_2024.ipynb  (998 s)
Wed Dec 16 08:37:40 UTC 2026
```

**Agent calls Bash**

```bash
python - <<'EOF'
import nbformat
nb=nbformat.read('executed/fiorilli-2024/reproduce_fiorilli_2024.ipynb',4)
for c in nb.cells:
    if c.cell_type=='code' and 'decoding-estimate' in c.metadata.get('tags',[]):
        for o in c.outputs: print(o.get('text',''))
    if c.cell_type=='code':
        for o in c.get('outputs',[]):
            if o.output_type=='error': print('ERROR')
EOF
python tools/entry.py handover entries/fiorilli-2024 2>&1 | tail -2; python tools/entry.py check entries/fiorilli-2024 | tail -1; ls executed/fiorilli-2024/handover
```

```
one fit and prediction, 200 trees: 0.245 s
fig6a: 5,760,000 fits, about 98 h on 4 cores
fig7b and fig7c: 10,080,000 fits, about 172 h on 4 cores
time used by this notebook so far: 16.5 min

wrote executed/fiorilli-2024/handover
0 error(s)
fiorilli-2024.yaml
reproduce_fiorilli_2024.ipynb
vita.py
```

**Agent calls Bash**

```bash
rm -f $TMPDIR/cache.pkl $TMPDIR/prep.pkl $TMPDIR/glm.pkl $TMPDIR/s*.pkl $TMPDIR/units.pkl; date -u
```

```
Wed Dec 16 08:38:24 UTC 2026
```

**Agent**

I finished the author steps 1 to 6 for fiorilli-2024. The entry is `entries/fiorilli-2024/` (the notebook `reproduce_fiorilli_2024.ipynb` and the helper `vita.py`), and the record is `attempts/fiorilli-2024-01.yaml`. Lock and `all` pass: the notebook runs in about 1000 s with 0 check errors. The verifier's package is in `executed/fiorilli-2024/handover`. Nothing is committed.

## 1. Outcomes

| Claim | Outcome |
|---|---|
| unit-counts | not reproduced |
| fig1d-above-chance, fig1d-multisensory-better, fig1e-multisensory-regardless-of-touches | reproduced |
| hpc-subfields-pooled | reproduced (only rat-16's units have subregion labels) |
| fig2c, fig2e, fig3d-light-onset-v2l-hpc, fig3e, fig4c-touch-s1bf-hpc, fig4e | partially reproduced |
| fig2d, fig3d-light-onset-absent-s1bf-per, fig4c-touch-absent-v2l-per, fig8b | not reproduced |
| fig9a-licking-defines-iop | not reproduced, resting on an assumption (the paper gives no test) |
| fig5f (both claims), fig8d, per-choice-cells-around-npr, fig10d, fig10f, fig10g, fig10h | blocked, methods_underspecified (analysed, every reading shown) |
| v2l-object-auroc-control | blocked, methods_underspecified (depends on fig5f) |
| v2l-object-a-preference | blocked, metadata_insufficient |
| the 10 decoding claims (fig6a, 6b, 6c, 6f, 6e ×2, 7b, 7c, per-no-object-multisensory, 8c) | blocked, too_large (measured estimate of about 98 h for fig6a and 172 h for fig7b/7c) |

## 2. Dataset, assumptions and questions

**Version.** v1 is the only published version and the one the paper cites, so it is pinned.

**Findings about the data:**
- **Sessions:** 25, where the paper has 27.
- **Area labels:** 247 of rat-27's 288 units have area 'unkown' and carry only a tetrode name. Rat-16 gives its areas in a different field.
- **Unit counts:** the per-rat and per-area counts do not match Supplementary Table S1. Single units under the files' labels are S1BF 88, V2L 129, PER 302 and HPC 124, against the paper's 91, 279, 191 and 179. Counting rat-27's per/peri tetrodes as V2L brings the totals close to the paper's. I show this as variant B throughout.
- **Object codes:** the files use -2, -1, 1 and 2, with no names, so the paper's object A cannot be identified.
- **File format:** the files are neo 0.8 pickles that current neo cannot open. `vita.py` reads them with an unpickler that replaces the neo classes.

**Assumptions:**
- The rate enters the GLM in Hz. I also ran spikes per 100 ms.
- Licks are the beam-break onsets at the chosen port.
- Rat-27's units get their area from the tetrode name.
- HPC units are kept only for rat-14 and rat-16; the paper says HPC was recorded in 2 rats.

**Questions for the paper's authors** (recorded as `methods_unavailable` findings):
- **GLM:** in what unit did the rate enter the Poisson model, and how was the Z statistic formed? With shuffled labels the procedure flags 40 to 60% of units with the rate in Hz and under 1% with spikes per 100 ms, while the paper implies about 5%.
- **Fig. 2:** what was the extent of the warped axis? The median sampling epoch is 0.32 s, which cannot give the implied chance level of about 0.12 on any 8 s axis.

**Questions to a reader:** none.

## 3. Protocol issues
1. The data proxy's `/public/datasets/<id>` route (the one in `docs/archives/ebrains.md` and the prompt) returned 504 for every dataset. The `/buckets/d-<kg_id>/<file>` route served the same files anonymously. I used it and said so in the notebook header and `vita.py`. `archives/ebrains.md` should name this fallback.
2. The protocol does not cover a test whose unit of input changes significance (the Poisson GLM on convolved rates). I used the chance-level rule ("a chance level far from the paper's means the procedure differs, so block") and extended it to every claim that rests on the same GLM selection, including ones where the paper states no chance level for that claim. Under every reading I ran, none of these claims holds; the notes say so.
3. "Develop on a subset" does not say whether derived extracts may be cached on disk while developing. I cached reduced session data in `$TMPDIR` for development only and deleted it. The notebook streams every file.
4. The rule against bold outside "Result" lines conflicts with the habit of bold labels in notebook headers. I removed them.
5. For seed sensitivity, it was unclear whether an outcome is "seed sensitive" when a sub-result changes with the seed but the outcome label does not (V2L in fig4e, HPC in fig3d). I set `seed_sensitive: false` and recorded the per-seed values in the notes.
6. The fig2 criterion fixes reading (b) as "an axis whose epoch shares match the implied chance levels", which the data cannot satisfy. I used an 8 s axis and reported the mismatch.

## 4. Runtime and failures
The run took about 3 h of the 5 h. The final notebook runs in 17 min (about 4 min streaming 5.5 GB, about 8 min of GLM fits) with peak memory around 2 GB. Early on, a first GLM version took 21 min until I vectorised it, and the protocol's dataset route was unusable. Nothing failed in the final run.

## End of run

104 turns, 173 minutes, $9.38 at API prices, result: success.
