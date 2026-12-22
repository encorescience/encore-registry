# bellet-2021 · author · run 50974845428

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; ls paper entries tools docs claims attempts; wc docs/*.md README.md docs/archives/*; cat docs/protocol.md
```

**Agent calls Bash**

```bash
cat README.md docs/design.md docs/archives/ebrains.md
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
[... 468 more lines not kept]
```

```
<persisted-output>
Output too large (78.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/a16fc4d6-1fbf-49d4-81bc-2e673b432332/tool-results/b7uw3u36t.txt

Preview (first 2KB):
Tue Dec 22 04:53:58 UTC 2026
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
[... 96 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/bellet-2021.yaml
```

```
<persisted-output>
Output too large (67.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/a16fc4d6-1fbf-49d4-81bc-2e673b432332/tool-results/blf4z5oa1.txt

Preview (first 2KB):
# Claims for Bellet et al. (2024), Cell Reports 43, 113952, first posted as bioRxiv 2021.10.04.463064,
# "Spontaneously emerging internal models of visual sequences combine abstract and event-specific
# information in the prefrontal cortex".
# Written by an agent (model claude-opus-5-6, Claude Code, runner GitHub Actions), 2026-12-22,
# protocol as stated in docs/protocol.md (Reader).
#
# Text read: paper/10.1101-2021.10.04.463064.txt. Its header calls it a preprint, but the PDF is the
# version of record (Cell Reports 43, 113952, March 26, 2024), with STAR Methods, and the supplement
# (Figures S1 to S6, Tables S1 to S4). The second supplement PDF repeats the article and the
# supplement. Figures 3, 4, 5, 6, S3, S4, S5 and S6 were looked at in the PDF.
#
# Code read: github.com/mebellet/PFCSequenceModels, tag v1.2 (commit a799d3e), which Zenodo record
# 10665315 (the paper's key resources table) archives. One notebook per figure (preprocessing,
# Figure 2, Figure 2_supplement, Figure 3, Figure 3_supplement, Figure 3-supplement2, Figure 4,
# Figure 5, Figure 6). It has no code for the eye movements (Figure S5A,B), the incomplete trials
# (Figure S3), the cross-condition decoder (Figure S4E,F), the local-axis decoding of global
[... 12 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "limit": 420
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
[... 400 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/bellet-2021.yaml",
 "allow_large": true
}
```

```
1	# Claims for Bellet et al. (2024), Cell Reports 43, 113952, first posted as bioRxiv 2021.10.04.463064,
2	# "Spontaneously emerging internal models of visual sequences combine abstract and event-specific
3	# information in the prefrontal cortex".
4	# Written by an agent (model claude-opus-5-6, Claude Code, runner GitHub Actions), 2026-12-22,
5	# protocol as stated in docs/protocol.md (Reader).
6	#
7	# Text read: paper/10.1101-2021.10.04.463064.txt. Its header calls it a preprint, but the PDF is the
8	# version of record (Cell Reports 43, 113952, March 26, 2024), with STAR Methods, and the supplement
9	# (Figures S1 to S6, Tables S1 to S4). The second supplement PDF repeats the article and the
10	# supplement. Figures 3, 4, 5, 6, S3, S4, S5 and S6 were looked at in the PDF.
11	#
12	# Code read: github.com/mebellet/PFCSequenceModels, tag v1.2 (commit a799d3e), which Zenodo record
13	# 10665315 (the paper's key resources table) archives. One notebook per figure (preprocessing,
14	# Figure 2, Figure 2_supplement, Figure 3, Figure 3_supplement, Figure 3-supplement2, Figure 4,
15	# Figure 5, Figure 6). It has no code for the eye movements (Figure S5A,B), the incomplete trials
16	# (Figure S3), the cross-condition decoder (Figure S4E,F), the local-axis decoding of global
17	# deviance (Figure S4G,H), spike sorting, or the MUA channel tests of Tables S3 and S4.
18	# The notebooks keep some printed outputs, for monkey A only.
19	#
20	# Data the paper used.
[... 1059 more lines not kept]
```

**Agent calls Bash**

```bash
wc -l docs/protocol.md; ls paper entries/fouke-2025 questions docs docs/archives; wc paper/*; nproc; free -g; df -h . | tail -1
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 420
}
```

```
420	  the notes. The outcome is the one under the claim's own seed: the criterion
421	  is applied as it is written. When the five do not all give that outcome,
422	  set `seed_sensitive: true` on the outcome (step 5).
423	- **Put loading and reusable measures in a helper module**, so later notebooks
424	  on the dataset can import it. Say in its docstring where a parameter comes
425	  from: the claim's criterion (which cites the paper or its code), the
426	  passage of the paper it was taken from (author, step 1.6), an assumption
427	  (say what and why), or a standard choice for a detail that cannot change a
428	  result (say so).
429	- **Keep it fast.** Reduce the data to what the analysis needs as it loads.
430	  Aim for under ten minutes, and keep every notebook under sixty in your own
431	  run. The verifier's re-run and the pull request's checks allow eighty, as a
432	  download from the archive can be slower there; that margin is not for
433	  using. If the analysis
434	  runs many small model fits, limit linear-algebra threads to one.
435	- **Keep it within memory.** The runner has 16 GB of memory and 4 CPUs, shared
436	  with the agent itself. Read a large file as a stream (decompress and iterate
437	  over it, or read the slices needed), not whole into memory; hold one large
438	  file's contents at a time; and run in parallel only as many as fit. A run
439	  that exhausts the memory ends the whole job, with nothing saved: on
[... 381 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/fouke-2025-01.yaml entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in entries/fouke-2025/README.md; cat papers/datasets/bellet-2021.yaml; ls papers/author-notes | grep bellet; git status --short | head; cat docs/archives/figshare.md
```

```
<persisted-output>
Output too large (41.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/a16fc4d6-1fbf-49d4-81bc-2e673b432332/tool-results/b3szimc3g.txt

Preview (first 2KB):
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
[... 29 more lines not kept]
```

**Agent calls Bash**

```bash
K=c1f8fad9-0ea8-4a15-aace-e1c11c418f10; curl -s "https://data-proxy.ebrains.eu/api/v1/public/datasets/$K?limit=500" | python3 -c "
import json,sys
d=json.load(sys.stdin)
for o in d['objects']: print(o['name'],o['bytes'])"; curl -s "https://search.kg.ebrains.eu/api/groups/public/documents/$K" | head -c 9000; echo; curl -s https://api.figshare.com/v2/articles/24311767 | head -c 5000;echo; curl -s https://api.figshare.com/v2/articles/24311929 | head -c 5000
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
date -u; cd entries/fouke-2025; cat entry.yaml requirements.in README.md | cut -c1-600; cat ../../papers/datasets/bellet-2021.yaml; ls ../../papers/author-notes | grep bellet; tail -60 ../../attempts/fouke-2025-01.yaml; ls ../../schemas; cat ../../questions/README.md | head -40
```

```
Tue Dec 22 04:54:43 UTC 2026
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
related:
- id: dandi:001453/0.250518.1950
  relation: uses_data
[... 130 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "STAR+METHODS\|METHOD DETAILS\|QUANTIFICATION\|Data preprocessing\|Random permutation test\|Table S[1-4]\|Figure S[1-6]" paper/*.txt | cut -c1-160 | head -60; mkdir -p $TMPDIR/code && cd $TMPDIR/code && curl -sL https://api.github.com/repos/mebellet/PFCSequenceModels/tarball/v1.2 | tar xz && ls -la */
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/d; cd $TMPDIR/d; K=c1f8fad9-0ea8-4a15-aace-e1c11c418f10; time curl -sL https://data-proxy.ebrains.eu/api/v1/public/datasets/$K/data-descriptor_e1c11c418f10.pdf -o dd.pdf; pdftotext -layout dd.pdf - | head -150; curl -s -m 40 "https://search.kg.ebrains.eu/api/groups/public/documents/$K" | head -c 6000; which uv python3; python3 --version; curl -s https://api.datacite.org/dois/10.25493/CJ9N-6CZ | head -c 6000
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd paper; grep -n "METHOD DETAILS\|STAR\b.*METHODS\|QUANTIFICATION\|preprocessing\|ermutation test\|Table S[1-4]\|Figure S[1-6]\|eye" *.txt | cut -c1-170 | head -120; wc -l *.txt
```

```
251:more active sites in monkey A. Figure S2 shows that the channels that carried most information about the sequences (see later
262:recording sessions, and values at p < 0.01 were regarded as significant (see Table S1 for statistics). We found that on average
270:for statistics see Table S1). Local deviants and stimulus identity
333:see Figure S1 for methods). A random permutation test with cluster-based correction for multiple comparisons was used to
336:per recording and condition, see Table S2.
351:the visual sequence was aborted, suggesting that it actually responded to ‘‘last item’’ (Figure S3). These findings indicate that
394:stimulus A and local deviance. Statistics are listed in Table S1. In this table,
461:Importantly, the generation of eye movements, found to be a
464:removal of trials in which the monkeys made an eye movement
828:transition vs. single repeats (XY vs. XX, dashed gray). All conditions could be decoded above chance level with p < 0.01 (random permutation test). Horizontal bars
954:that conveyed local deviance responses was also activated for
1021:STAR+METHODS
1038:d METHOD DETAILS
1042:B Data preprocessing
1044:d QUANTIFICATION AND STATISTICAL ANALYSIS
1052:B Random permutation test
1053:B Analysis of eye movements
1059:lab, Abhilash Dwarakanath for his help with the data preprocessing pipeline,
1189:33. Meyer, T., and Olson, C.R. (2011). Statistical learning of visual transitions in
1398:STAR+METHODS
[... 83 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/*/ && python3 - <<'E'
import json
for f in ["README.md","preprocessing.ipynb","Figure 3.ipynb","Figure 2.ipynb"]:
    print("#########",f)
    if f.endswith("md"): print(open(f).read()); continue
    for i,c in enumerate(json.load(open(f))["cells"]):
        print(f"--- [{i}] {c['cell_type']}"); print("".join(c["source"])[:7000])
        for o in c.get("outputs",[]):
            t="".join(o.get("text",[])) or "".join(o.get("data",{}).get("text/plain",[]))
            if t: print(">>>",t[:500])
E
```

```
<persisted-output>
Output too large (86.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/a16fc4d6-1fbf-49d4-81bc-2e673b432332/tool-results/b508yvpvz.txt

Preview (first 2KB):
######### README.md
# PFCSequenceModels
Code used in Bellet et al. (link will be added here)

There is one jupyter notebook per main figure.

Supplementary analyses are contained in the supplementary notebooks.

Download the data on figshare (see the manuscript for the DOI) and edit the file path in the scripts accordingly.

First run the code in preprocessing.ipynb and then the figure scripts one after the other. Scripts in later notebooks are based on the output of previous notebooks.

######### preprocessing.ipynb
--- [0] code
# imports
import numpy as np
[... 43 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && uv venv -q --python 3.13 v && . v/bin/activate && uv pip install -q numpy pandas scipy scikit-learn statsmodels matplotlib fsspec aiohttp requests pypdf nbformat jsonschema pyyaml && python -c "
import pypdf,sys
print('\n'.join(p.extract_text() for p in pypdf.PdfReader('$TMPDIR/d/dd.pdf').pages))"
```

```
Title: ‘vlPFC and PPC recordings during no-report local-global task’ | version: 1
1
DATA DESCRIPTOR
TITLE
Ventrolateralprefrontalcortexandposteriorparietalcortexmultielectrodearrayrecordingsduringlocal-
global no-report task
AUTHORS
Marie E Bellet1, Marion Gay1, and Theofanis I Panagiotaropoulos1
AFFILIATIONS
1. CognitiveNeuroimagingUnit,INSERM,CEA,UniversiteParis-Saclay,NeuroSpincenter,Gif/Yvette,
France
CORRESPONDING AUTHOR(S):
Theofanis Panagiotaropoulos – [removed: an e-mail address]
SUMMARY
This dataset features multiunit activity (MUA) recordings from two adult male macaque monkeys,
captured via Utah arrays implanted in specific brain regions: the ventrolateral prefrontal cortex (vlPFC,
area 45a) and the parietal cortex (PPC, areas 7a/7b). The recordings were made as the monkeys engaged
in a visual task, where they were required to maintain their gaze on a central fixation point while a
sequence of images was displayed. These images were presented within a 2x2 local-global design.
The primary aim of collecting this data was to investigate how the vlPFC encodes sequences and their
[... 78 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1101-2021.10.04.463064.txt",
 "offset": 1486,
 "limit": 255
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/code/*/ && python3 - <<'E'
import json
for f in ["preprocessing.ipynb","Figure 3.ipynb"]:
    print("#########",f)
    for i,c in enumerate(json.load(open(f))["cells"]):
        if c['cell_type']!='code': continue
        print(f"--- [{i}]"); print("".join(l for l in c["source"] if l.strip() and not l.strip().startswith(('plt.','ax','fig')))[:9000])
        for o in c.get("outputs",[]):
            t="".join(o.get("text",[]))
            if t: print(">>>",t[:300])
E
```

```
<persisted-output>
Output too large (35.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/a16fc4d6-1fbf-49d4-81bc-2e673b432332/tool-results/b77t7advh.txt

Preview (first 2KB):
######### preprocessing.ipynb
--- [0]
# imports
import numpy as np
from matplotlib import pyplot as plt
from scipy import signal
import pandas as pd
from glob import glob as glob
import os
from neo import io
import seaborn as sb
import matplotlib as mpl
mpl.rcParams['pdf.fonttype'] = 42
mpl.rcParams['ps.fonttype'] = 42
# functions for PSTH
from scipy.signal import gaussian
[... 41 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/w; cat > $TMPDIR/w/rp.py <<'E'
import io,pickle,fsspec,time,importlib
B="https://data-proxy.ebrains.eu/api/v1/public/datasets/c1f8fad9-0ea8-4a15-aace-e1c11c418f10/"
class U(pickle.Unpickler):
    seen=set()
    def find_class(self,m,n):
        U.seen.add((m,n))
        if m.split('.')[0] in('pandas','numpy') : return super().find_class(m,n)
        if (m,n) in {('builtins','slice'),('__builtin__','slice')}: return slice
        raise pickle.UnpicklingError(f"{m}.{n}")
def get(name):
    t=time.time()
    with fsspec.open(B+name,'rb',block_size=2**24) as f: b=f.read()
    print(name,len(b),time.time()-t,flush=True); return b
E
cd $TMPDIR/w; . ../v/bin/activate; for m in A11 H07; do timeout 300 python -I - $m <<'E' & 
import sys,os; sys.path.insert(0,os.environ['TMPDIR']+'/w')
import rp,io,pickletools
m=sys.argv[1]; b=rp.get(m+'_stims_spikes_dataframe_SU_classical.pkl')
try:
    d=rp.U(io.BytesIO(b)).load(); print(type(d),d.shape); print(d.dtypes); print(d.head(5).to_string()[:3000]); 
    for c in d.columns:
        try: print(c,d[c].nunique(), d[c].unique()[:12])
        except TypeError: print(c,'obj',type(d[c].iloc[0]))
except Exception as e: print(repr(e))
print(rp.U.seen)
E
done; wait
```

```
H07_stims_spikes_dataframe_SU_classical.pkl 27692917 3.429565191268921
A11_stims_spikes_dataframe_SU_classical.pkl 87981896 4.251845598220825
<class 'pandas.DataFrame'> (35106, 13)
PFC_SU        object
Channel       object
TrialID      float64
ItemID       float64
StimID       float64
StimName      object
StimOn       float64
blockID      float64
blockType    float64
date          object
StimDur      float64
ISIDur       float64
RewardOn     float64
dtype: object
       PFC_SU Channel  TrialID  ItemID  StimID StimName  StimOn  blockID  blockType      date  StimDur  ISIDur   RewardOn
0   [[1.201]]    [94]      0.0     0.0     0.0    chair  10.829      0.0        1.0  20191120    300.0   300.0        NaN
1   [[0.601]]    [94]      0.0     1.0     0.0    chair  11.429      0.0        1.0  20191120    300.0   300.0        NaN
[... 57 more lines not kept]
```

**Agent**

The single-unit files load safely and quickly (3 to 4 s). H07's single-unit file covers 9 dates, against 10 sessions in the paper. Next: the MUA structure, plus the analysis code for each figure.

**Agent calls Bash**

```bash
cd $TMPDIR/w; . ../v/bin/activate; timeout 600 python -I - <<'E'
import sys,os; sys.path.insert(0,os.environ['TMPDIR']+'/w')
import rp,io,time,resource
import numpy as np
b=rp.get('H07_stims_spikes_dataframe.pkl'); t=time.time()
d=rp.U(io.BytesIO(b)).load(); del b
print(time.time()-t, resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,'GB'); print(d.shape); print(d.dtypes); print(rp.U.seen)
r=d.iloc[3]
for c in d.columns:
    v=r[c]; print(c,type(v), (len(v) if hasattr(v,'__len__') else v), (type(v[0]), str(v[0])[:200]) if hasattr(v,'__len__') and len(v) and not isinstance(v,str) else v)
s=[c for c in d.columns if not hasattr(r[c],'__len__') or isinstance(r[c],str)]
print(d[s].head(12).to_string())
for c in s: print(c,d[c].nunique(dropna=False),d[c].unique()[:10])
print(d.groupby(['date','blockID']).agg(bt=('blockType','unique'),n=('TrialID','nunique'),st=('StimName','unique')).to_string())
E
```

**Agent calls Bash**

```bash
T=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/a16fc4d6-1fbf-49d4-81bc-2e673b432332/tool-results/b77t7advh.txt; sed -n 38,420p $T | cut -c1-260 | head -c 29000
```

**Agent calls Bash**

```bash
T=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/a16fc4d6-1fbf-49d4-81bc-2e673b432332/tool-results/b77t7advh.txt; sed -n 38,900p $T | cut -c1-260 | tail -c +29000
```

```
H07_stims_spikes_dataframe.pkl 426316201 10.627697944641113
20.109222173690796 5.584524 GB
(39649, 15)
PFC_MU        object
PPC_MU        object
PFC_SU        object
PPC_SU        object
TrialID      float64
ItemID       float64
StimID       float64
StimName      object
StimOn       float64
blockID      float64
blockType    float64
date          object
StimDur      float64
ISIDur       float64
RewardOn     float64
dtype: object
{('pandas.core.indexes.base', '_new_Index'), ('numpy', 'dtype'), ('pandas.core.indexes.range', 'RangeIndex'), ('numpy.core.numeric', '_frombuffer'), ('pandas.core.frame', 'DataFrame'), ('pandas.core.indexes.base', 'Index'), ('pandas.core.internals.managers', 'BlockManager'), ('numpy', 'ndarray'), ('numpy.core.multiarray', '_reconstruct'), ('pandas._libs.internals', '_unpickle_block'), ('numpy.core.multiarray', 'scalar')}
[... 87 more lines not kept]
```

```
return ga
--- [2]
# parameters
animal_id = 'A11' # A11, H07
exp = 'classical' # 'wang or classical
out_path = '/Volumes/Bellet/Local_Global/processedData/%s/'%animal_id # path to the data
# load preprocessed data
df = pd.read_pickle(os.path.join(out_path,'%s_stims_spikes_dataframe.pkl'%(animal_id)))
--- [3]
# extract basic variables
dates = np.unique(df.date)
ndates = len(dates)
nitems = np.max(df.ItemID)
stimID = np.unique(df.StimID)
nstim = len(stimID)
print(list(df.keys()))
print('Recording dates:',dates)
>>> ['PFC_MU', 'PPC_MU', 'PFC_SU', 'PPC_SU', 'TrialID', 'ItemID', 'StimID', 'StimName', 'StimOn', 'blockID', 'blockType', 'date', 'StimDur', 'ISIDur', 'RewardOn']
Recording dates: ['20200226' '20200228' '20200305' '20200306' '20200311' '20200312']

[... 363 more lines not kept]
```

```
,:,perm] = getAUROC(Global[Include==1][ind].astype(float),Proj[sess,glob_ax,ind,:][randind,:])
# LOCAL
if gen_mat == True:
    AUC_loc = np.zeros((nsess,nsess,3,nbins,nbins))
else:
    AUC_loc = np.zeros((nsess,nsess,3,nbins))
RandAUC_loc = np.zeros((nsess,nsess,3,nbins,nperm))
for sess in range(nsess):
    print('Local, session %s'%(sess+1))
    for sess2 in range(nsess):
        for v in range(3): # overall or per condition
            if v==0:
                ind = Session[Include==1]==sess2
            else: # local standards or deviants
                ind = (Session[Include==1]==sess2) & (Blocktype[Include==1]==abs(v-2))
            if gen_mat == True:
                for b_test in range(nbins):
                    AUC_loc[sess,sess2,v,:,b_test] = getAUROC(Local[Include==1][ind].astype(float),Proj[sess,loc_ax,ind,:,b_test])
            else:
                AUC_loc[sess,sess2,v,:] = getAUROC(Local[Include==1][ind].astype(float),Proj[sess,loc_ax,ind,:])
[... 120 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/load1.py <<'E'
import sys,os; sys.path.insert(0,os.environ['TMPDIR']+'/w')
import rp,io,time,resource,pickle
import numpy as np
class U2(rp.U):
    def find_class(self,m,n):
        if n=='_frombuffer':
            f=super().find_class(m,n)
            def g(buf,dt,shape,order,*a):
                if len(shape)==1 and dt==np.float64: return bytes(buf)
                return f(buf,dt,shape,order,*a)
            return g
        return super().find_class(m,n)
m=sys.argv[1]
b=rp.get(m+'_stims_spikes_dataframe.pkl'); t=time.time()
d=U2(io.BytesIO(b)).load(); del b
print(m,'unpickle',time.time()-t, resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,'GB',d.shape,flush=True); print(list(d.columns))
from collections import Counter
print('types',Counter(type(x).__name__ for r in d.PFC_MU.iloc[::500] for x in r), 'lens',Counter(map(len,d.PFC_MU)),Counter(map(len,d.PPC_MU)),Counter(map(len,d.PFC_SU)))
def flat(col):
    n=[];parts=[]
    for r in d[col]:
        for x in r:
            x=x if isinstance(x,bytes) else np.asarray(x,float).ravel().tobytes()
            n.append(len(x)//8); parts.append(x)
    return np.array(n,np.int32),np.frombuffer(b''.join(parts),np.float64).astype(np.float32)
n,s=flat('PFC_MU'); print('spikes',s.size,s.min(),s.max(),time.time()-t,flush=True)
meta=d.drop(columns=[c for c in d.columns if c.endswith(('MU','SU'))])
meta.to_pickle(f"{os.environ['TMPDIR']}/w/{m}_meta.pkl")
np.savez(f"{os.environ['TMPDIR']}/w/{m}_mu.npz",n=n,s=s)
off=np.r_[0,np.cumsum(n)]
nch=n.size//len(d)
rowt=np.repeat(np.arange(n.size)//nch,n)
mn=np.full(len(d),9.);mx=np.full(len(d),-9.);np.minimum.at(mn,rowt,s);np.maximum.at(mx,rowt,s)
nxt=meta.groupby(['date','TrialID']).ItemID.transform('max')
for it in range(4):
    for last in (0,1):
        k=(meta.ItemID==it)&((nxt==it)==bool(last)); 
        if k.sum(): print('item',it,'last' if last else 'not last',k.sum(),'min/max pct',np.percentile(mn[k],[0,5,50]).round(3),np.percentile(mx[k],[50,95,100]).round(3))
print('peak',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,time.time()-t)
E
cd $TMPDIR/w; . ../v/bin/activate; for m in H07 A11; do timeout 600 python -I load1.py $m; done; date -u
```

**Agent calls Bash**

```bash
T=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/a16fc4d6-1fbf-49d4-81bc-2e673b432332/tool-results/b77t7advh.txt; sed -n 38,900p $T | cut -c1-260 | tail -c +19000 | head -c 28000 | grep -n "" | sed -n '/balance_data(Xtrain/,$p' | head -230
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/*/ && python3 - <<'E'
import json
for f in ["Figure 4.ipynb","Figure 5.ipynb"]:
    print("#########",f)
    for i,c in enumerate(json.load(open(f))["cells"]):
        if c['cell_type']!='code' or i<2: continue
        print(f"--- [{i}]"); print("".join(l for l in c["source"] if l.strip() and not l.strip().startswith(('plt.','ax','fig','#','sb.')))[:6500])
        for o in c.get("outputs",[]):
            t="".join(o.get("text",[]))
            if t: print(">>>",t[:300])
E
```

```
H07_stims_spikes_dataframe.pkl 426316201 12.753228425979614
H07 unpickle 5.7933831214904785 2.776992 GB (39649, 15)
['PFC_MU', 'PPC_MU', 'PFC_SU', 'PPC_SU', 'TrialID', 'ItemID', 'StimID', 'StimName', 'StimOn', 'blockID', 'blockType', 'date', 'StimDur', 'ISIDur', 'RewardOn']
types Counter({'bytes': 7680}) lens Counter({96: 39649}) Counter({96: 39649}) Counter({0: 39649})
spikes 19151035 -0.4 1.6 6.634237766265869
item 0 not last 10083 min/max pct [-0.4   -0.4   -0.396] [1.597 1.6   1.6  ]
item 0 last 491 min/max pct [-0.4   -0.4   -0.397] [1.597 1.6   1.6  ]
item 1 not last 9727 min/max pct [-0.4   -0.4   -0.397] [1.597 1.6   1.6  ]
item 1 last 356 min/max pct [-0.4   -0.4   -0.398] [1.597 1.6   1.6  ]
item 2 not last 9265 min/max pct [-0.4   -0.4   -0.397] [1.596 1.6   1.6  ]
item 2 last 461 min/max pct [-0.4   -0.4   -0.397] [1.597 1.6   1.6  ]
item 3 last 9266 min/max pct [-0.4   -0.4   -0.397] [1.597 1.6   1.6  ]
peak 2.776992 9.059843063354492
A11_stims_spikes_dataframe.pkl 1291379612 37.51187300682068
A11 unpickle 6.636080265045166 5.280224 GB (30534, 15)
['PFC_MU', 'PPC_MU', 'PFC_SU', 'PPC_SU', 'TrialID', 'ItemID', 'StimID', 'StimName', 'StimOn', 'blockID', 'blockType', 'date', 'StimDur', 'ISIDur', 'RewardOn']
types Counter({'bytes': 5952}) lens Counter({96: 30534}) Counter({96: 30534}) Counter({0: 30534})
spikes 77427600 -0.4 1.6 7.825512409210205
item 0 not last 8138 min/max pct [-0.4   -0.4   -0.399] [1.599 1.6   1.6  ]
item 0 last 1735 min/max pct [-0.4   -0.4   -0.399] [1.599 1.6   1.6  ]
[... 8 more lines not kept]
```

```
(Bash completed with no output)
```

```
######### Figure 4.ipynb
--- [2]
animal_id = 'A11' # A11, H07
exp = 'classical' # 'wang or classical
out_path = '/Volumes/Bellet/Local_Global/processedData/%s/'%animal_id # path to the data
df = pd.read_pickle(os.path.join(out_path,'%s_stims_spikes_dataframe.pkl'%(animal_id)))
dates = np.unique(df.date)
ndates = len(dates)
nitems = np.max(df.ItemID)
stimID = np.unique(df.StimID)
nstim = len(stimID)
print(list(df.keys()))
print('Recording dates:',dates)
soa = 600
Local = []
Global = []
BlockID = []
Blocktype = []
Block = [] # which block
Include = []
[... 458 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/nb.py <<'E'
import json,sys
f=sys.argv[1]; lo=int(sys.argv[2]); hi=int(sys.argv[3])
for i,c in enumerate(json.load(open(f))["cells"]):
    if c['cell_type']!='code' or not lo<=i<=hi: continue
    print(f"--- [{i}]"); print("".join(l for l in c["source"] if l.strip() and not l.strip().startswith(('plt.','ax','fig','sb.','np.ones(2)*ymin'))))
    for o in c.get("outputs",[]):
        t="".join(o.get("text",[]))
        if t: print(">>>",t[:900])
E
cd $TMPDIR/code/*/; python3 $TMPDIR/w/nb.py "Figure 3.ipynb" 0 0 | sed -n '/def balance_data/,$p'; python3 $TMPDIR/w/nb.py "Figure 3.ipynb" 3 13
```

```
def balance_data(Xtrain, train_ind,include_stim):
    '''balance classes in data'''
    N = []
    if include_stim:
        for i,v1 in enumerate(np.unique(Xtrain)):
            for j,v2 in enumerate(np.unique(Xtrain)):
                for l,v3 in enumerate(np.unique(Xtrain)):
                # count trials of condition
                    n = sum((Xtrain[:,0]==v1) & (Xtrain[:,1]==v2) & (Xtrain[:,3]==v3))
                    N.append(n)
        nmin = np.min(N)
        # subsample
        keep_ind = []
        for i,v1 in enumerate(np.unique(Xtrain)):
            for j,v2 in enumerate(np.unique(Xtrain)):
                for l,v3 in enumerate(np.unique(Xtrain)):
                    # count trials of condition
                    condind = np.where((Xtrain[:,0]==v1) & (Xtrain[:,1]==v2) & (Xtrain[:,3]==v3))[0] #balance local, global, stimulus
                    keep_ind.extend(condind[np.random.permutation(len(condind))[:nmin]])
    else:
[... 353 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/*/; python3 $TMPDIR/w/nb.py "Figure 3_supplement.ipynb" 0 99 | sed -n '/--- \[[2-9]/,$p'; echo =======; python3 $TMPDIR/w/nb.py "Figure 2.ipynb" 0 99 | grep -v "^import\|^from" | head -c 22000
```

```
<persisted-output>
Output too large (29.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/a16fc4d6-1fbf-49d4-81bc-2e673b432332/tool-results/bxeee4znn.txt

Preview (first 2KB):
--- [2]
# parameters
animal_id = 'A11' # A11, H07
exp = 'classical' # 'wang or classical
out_path = '/Volumes/Bellet/PhD/Local_Global/processedData/%s/'%animal_id # path to the data
# load preprocessed data
df = pd.read_pickle(os.path.join(out_path,'%s_stims_spikes_dataframe.pkl'%(animal_id)))
# extract basic variables
dates = np.unique(df.date)
ndates = len(dates)
nitems = np.max(df.ItemID)
stimID = np.unique(df.StimID)
nstim = len(stimID)
print(list(df.keys()))
print('Recording dates:',dates)
soa = 600
[... 38 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/*/; python3 $TMPDIR/w/nb.py "Figure 6.ipynb" 0 99 | head -c 29000
```

```
--- [1]
# imports and functions
import numpy as np
from matplotlib import pyplot as plt
from scipy import signal
import pandas as pd
import scipy.io as sio
#from scipy.signal import savgol_filter
from scipy.signal import butter, lfilter
#from sklearn import mixture#
from glob import glob as glob
import os
import scipy.io as io
from scipy.ndimage import gaussian_filter1d
from skimage.measure import label
import seaborn as sb
import h5py
from scipy.signal import gaussian
from scipy.ndimage import filters
from sklearn.metrics import roc_auc_score
[... 765 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . ../v/bin/activate; timeout 100 python -I - <<'E'
import fsspec,zipfile,time
t=time.time()
f=fsspec.open("https://ndownloader.figshare.com/files/42690244",'rb',block_size=2**20).open()
print(f.size)
z=zipfile.ZipFile(f)
for i in z.infolist(): print(i.filename,i.file_size,i.compress_size,i.compress_type)
print(time.time()-t)
E
```

```
7346178500
20201124/ 0 0 0
__MACOSX/._20201124 212 135 8
20201124/PFCSpikes.mat 3478370289 3476825991 8
__MACOSX/20201124/._PFCSpikes.mat 212 135 8
20201124/._PFCSpikes.mat 4096 222 8
20201124/analogData.mat 56664303 54452505 8
__MACOSX/20201124/._analogData.mat 212 135 8
20201124/._analogData.mat 4096 222 8
20201124/Log_StimSettings_20201124T111145.mat 477503 302095 8
__MACOSX/20201124/._Log_StimSettings_20201124T111145.mat 212 135 8
20201124/._Log_StimSettings_20201124T111145.mat 4096 227 8
20201124/Log_StimSettings_20201124T111917.mat 711938 704583 8
__MACOSX/20201124/._Log_StimSettings_20201124T111917.mat 212 135 8
20201124/._Log_StimSettings_20201124T111917.mat 4096 227 8
20201124/Log_StimSettings_20201124T112256.mat 546732 487752 8
__MACOSX/20201124/._Log_StimSettings_20201124T112256.mat 212 135 8
20201124/._Log_StimSettings_20201124T112256.mat 4096 227 8
20201124/Log_StimSettings_20201124T113521.mat 645853 638543 8
__MACOSX/20201124/._Log_StimSettings_20201124T113521.mat 212 135 8
[... 41 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/*/; python3 $TMPDIR/w/nb.py "Figure 3_supplement.ipynb" 3 99; echo =======; python3 $TMPDIR/w/nb.py "Figure 2.ipynb" 0 99 > $TMPDIR/w/f2.txt; grep -n -- '^--- ' $TMPDIR/w/f2.txt | tr '\n' ' '; grep -n "anova\|multipletests\|ttest" $TMPDIR/w/f2.txt | head -40
```

```
--- [4]
# load PSTH
MUA = []
sess = 0
for d,date in enumerate(dates):
    # get conditions
    last_item = np.where((df.ItemID==3) & (df.date==date) )[0]#& ((df.StimDur+df.ISIDur)==soa))[0]
    Ntrials = len(last_item)
    if Ntrials>0:
        print('Day:',date)
        # whole sequence
        Rb = np.load(os.path.join(out_path,'Rb_seq_%s.npy'%date))
        ntr,nch,nbins = Rb.shape
        MUA.append(Rb)
        sess += 1
del Rb
MUA = np.concatenate(MUA)
time_bins = np.load(os.path.join(out_path,'time_bins_seq_%s.npy'%dates[0])) # time vector
binsize = np.round(np.mean(np.diff(time_bins)),3)
time_bins = time_bins + binsize
[... 152 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/*/; python3 $TMPDIR/w/nb.py "Figure 3-supplement2.ipynb" 3 99 | head -c 14000; python3 $TMPDIR/w/nb.py "Figure 2_supplement.ipynb" 3 99 | head -c 5000
```

```
--- [4]
include_stim = True
# what time period of sequence is considered:
which_period = 'last' # can be 'seq' or 'last' (only after last stim onset)
# load PSTH
MUA = []
sess = 0
for d,date in enumerate(dates):
    # get conditions
    last_item = np.where((df.ItemID==3) & (df.date==date) )[0]#& ((df.StimDur+df.ISIDur)==soa))[0]
    Ntrials = len(last_item)
    if Ntrials>0:
        print('Day:',date)
        # PSTH
        Rb = np.load(os.path.join(out_path,'Rb_last_gauss_%s.npy'%date))
        time_bins = np.load(os.path.join(out_path,'time_bins_gauss_%s.npy'%date))
        ntr,nch,nbins = Rb.shape
        # centre each channel
        Rc = Rb.copy()
        for ch in range(nch):
[... 422 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper; sed -n 3779,3870p *.txt; sed -n 1925,2010p *.txt; sed -n 3575,3625p *.txt; sed -n 4540,4570p *.txt
```

```
Table S2. N trials per recording session and trial type. N represents number of completed 
trials in each recording session. Trial types are denoted by the current trial (before the |) and the 
block type (after the |). For regression analysis, the total N was divided into 10 folds and folds 
were balanced so that the trial number was the same for all trial types. 

=== page 11 ===
Recording Channel N xx Mean xx SD xx N xy Mean xy SD xy
T
P
0 1
1
383
4.44
2.52
352
6.49
4.28
-7.97
p<0.01
1 1
[... 240 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 3603,3775p paper/*.txt | paste -sd' ' ; sed -n 40,330p $TMPDIR/w/f2.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/w; . ../v/bin/activate; python -I - <<'E'
import pandas as pd,numpy as np,os
for m in ['A11','H07']:
    d=pd.read_pickle(f"{os.environ['TMPDIR']}/w/{m}_meta.pkl")
    d['i']=np.arange(len(d)); print('####',m,len(d), 'index ok',(d.index==np.arange(len(d))).all())
    l=np.where(d.ItemID==3)[0]
    prev=d.ItemID.values
    ok=(prev[l-1]==2)&(prev[l-2]==1)&(prev[l-3]==0); same=(d.TrialID.values[l-3]==d.TrialID.values[l])
    print('last',len(l),'contiguous',ok.sum(),'same trial',same.sum())
    bad=l[~(ok&same)]; 
    for b in bad[:3]: print(d.iloc[b-4:b+2].to_string())
    on=d.StimOn.values; print('onset gaps',np.percentile(on[l]-on[l-3],[0,1,50,99,100]))
    x=d.iloc[l].copy(); x['prevst']=d.StimID.values[l-1]; x['loc']=(x.StimID!=x.prevst).astype(int)
    x['f3same']=(d.StimID.values[l-1]==d.StimID.values[l-3])
    print('first three equal',x.f3same.mean())
    x['seq']=np.where(x.loc==0,np.where(x.StimID==0,'aa','bb'),np.where(x.StimID==1,'aB','bA')) if False else None
    s=[('aa' if (p==0 and q==0) else 'bb' if (p==1 and q==1) else 'aB' if q==1 else 'bA') for p,q in zip(x.prevst,x.StimID)]; x['seq']=s
    x['bt']=x.blockType.map({0:'aa',1:'aB',2:'bb',3:'bA'})
    print(x.groupby('date').size().to_dict())
    print(pd.crosstab(x.date,[x.bt,x.seq]).to_string())
    # first 50, blockID vs blockType
    g=x.groupby(['date','blockID'],sort=False)
    print('blocks',g.agg(n=('seq','size'),bt=('bt','unique'),first=('seq','first'),nhabrare=('seq',lambda s:(s[:50]!=s.iloc[0]).sum()),t0=('StimOn','min'),t1=('StimOn','max')).to_string())
    # duplicates
    print('dup trial ids',d.duplicated(['date','TrialID','ItemID']).sum(),'dup StimOn',d.duplicated(['date','StimOn']).sum(), 'mono',d.groupby('date').StimOn.apply(lambda s:(np.diff(s)<0).sum()).to_dict())
    print('reward frac of last',d.RewardOn.values[l][~np.isnan(d.RewardOn.values[l])].size/len(l), 'last incomplete',{k:int(v) for k,v in d.groupby(['date','TrialID']).ItemID.max().value_counts().items()})
E
sed -n 5205,5218p ../../../dev/null 2>/dev/null; grep -n "Animal H07" -A130 paper/*.txt | sed 's/^[0-9]*-//' | head -132 | paste -sd' '; date -u
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
mkdir -p entries/bellet-2021; cat > entries/bellet-2021/localglobal.py <<'E'
"""Loading and measures for Bellet et al. (2024) on EBRAINS CJ9N-6CZ (visual local-global paradigm).

Where each parameter comes from is said where it is used. "Methods" is the STAR Methods of the paper
(Cell Reports 43, 113952), "code" is github.com/mebellet/PFCSequenceModels at tag v1.2, M1 to M5,
O1 to O6 and V1 to V6 are the numbered items in the header of claims/bellet-2021.yaml.

Time is in seconds from the onset of the first item; the last item starts at 1.8 s. A bin is named
by its end, as in the code's figures (M1).
"""
import io
import pickle
import zlib

import fsspec
import numpy as np
import pandas as pd
from scipy.ndimage import convolve1d, label
from scipy.stats import rankdata
from sklearn.linear_model import LogisticRegression

KG_ID = "c1f8fad9-0ea8-4a15-aace-e1c11c418f10"  # EBRAINS CJ9N-6CZ, v1
BASE = f"https://data-proxy.ebrains.eu/api/v1/public/datasets/{KG_ID}/"
BLOCKS = {0: "aa", 1: "aB", 2: "bb", 3: "bA"}  # blockType codes (code, Figure 3.ipynb)
SOA = 0.6  # Methods, Sequence paradigm
LAST = 3 * SOA
NHAB = 50  # Methods, Sequence paradigm: 50 habituation trials open a block
FINE = 0.005  # width of the counts kept in memory; every bin used is a multiple of it
T0, T1 = -0.4, LAST + 1.6  # the rows hold spikes from -0.4 to 1.6 s around each item
NPERM = 100  # Methods, Random permutation test


def seed_of(claim, extra=0):
    return zlib.crc32(f"bellet-2021/{claim}".encode()) + extra


SEED_STEPS = (0, 1000, 2000, 3000, 4000)  # the claim's own seed, then four more (protocol, step 3)


# ---------------------------------------------------------------- loading
class _Unpickler(pickle.Unpickler):
    """Reads only pandas and numpy objects, and keeps 1-D float arrays as bytes to save memory."""

    def find_class(self, module, name):
        if name == "_frombuffer":
            full = super().find_class(module, name)

            def frombuffer(buf, dtype, shape, order, *a):
                if len(shape) == 1 and dtype == np.float64:
                    return bytes(buf)
                return full(buf, dtype, shape, order, *a)

            return frombuffer
        if module.split(".")[0] in ("pandas", "numpy") or (module, name) == ("builtins", "slice"):
            return super().find_class(module, name)
        raise pickle.UnpicklingError(f"not allowed: {module}.{name}")


def read_table(name):
    with fsspec.open(BASE + name, "rb", block_size=2**24) as f:
        raw = f.read()
    return _Unpickler(io.BytesIO(raw)).load()


def flatten(column):
    """Spike times of a column of per-channel lists: counts per (row, channel) and all times."""
    n, parts = [], []
    for row in column:
        for x in row:
            x = x if isinstance(x, bytes) else np.asarray(x, float).ravel().tobytes()
            n.append(len(x) // 8)
            parts.append(x)
    return np.array(n, np.int64), np.frombuffer(b"".join(parts), np.float64).astype(np.float32)


def bin_trials(first, last, has, n, s, nch):
    """Counts in 5 ms bins, trials x channels x time from T0 to T1.

    first: row of item 0. last: number of the last item shown (0 to 3). has: rows of items 0 to 3,
    -1 where the table lacks the row. Each item fills the time from its onset to the next (the first
    also the time before it, the last up to 1.6 s after it), as in preprocessing.ipynb. Where an
    item's row is missing, the row before it, whose spikes reach 1.6 s, fills its time.
    """
    nb = int(round((T1 - T0) / FINE))
    out = np.zeros((len(first), nch, nb), np.uint8)
    off = np.r_[0, np.cumsum(n)]
    for tr in range(len(first)):
        i = 0
        while i <= last[tr]:
            j = i + 1
            while j <= last[tr] and has[tr, j] < 0:
                j += 1
            lo = T0 if i == 0 else 0.0
            hi = 1.6 if j > last[tr] else (j - i) * SOA
            r = has[tr, i]
            a, b = off[r * nch], off[(r + 1) * nch]
            t = s[a:b]
            ch = np.repeat(np.arange(nch), n[r * nch:(r + 1) * nch])
            k = np.floor(t.astype(float) / FINE + 1e-4)
            keep = (k >= round(lo / FINE)) & (k < round(hi / FINE))
            idx = k[keep].astype(int) + int(round((i * SOA - T0) / FINE))
            np.add.at(out[tr], (ch[keep], idx), 1)
            i = j
    return out


class Monkey:
    """All sessions of one monkey: trial table, spike counts, and the aborted trials."""

    def __init__(self, name, keep_ppc_summary=True):
        self.name = name
        d = read_table(f"{name}_stims_spikes_dataframe.pkl")
        self.columns = list(d.columns)
        meta = d.drop(columns=[c for c in d.columns if c.endswith(("MU", "SU"))])
        self.rows = meta
        self.nch = len(d.PFC_MU.iloc[0])
        date = meta.date.astype(str).to_numpy()
        if keep_ppc_summary:
            cnt = np.array([[len(x) // 8 if isinstance(x, bytes) else np.size(x) for x in r]
                            for r in d.PPC_MU])
            self.ppc_counts = pd.DataFrame(cnt).groupby(date).sum()
        n, s = flatten(d.PFC_MU)
        del d
        self.spike_range = (float(s.min()), float(s.max()), len(s))
        self.pfc_counts = pd.DataFrame(n.reshape(-1, self.nch)).groupby(date).sum()
        self.trials, self.aborted = trial_table(meta)
        for tab, attr in ((self.trials, "counts"), (self.aborted, "aborted_counts")):
            has = tab[["r0", "r1", "r2", "r3"]].to_numpy()
            setattr(self, attr, bin_trials(tab.r0.to_numpy(), tab.last_item.to_numpy(), has, n, s, self.nch))
        self.dates = sorted(set(date))


def trial_table(meta):
    """One row per trial. Definitions of local, block and global deviance as in Figure 3.ipynb."""
    m = meta.reset_index(drop=True)
    m["row"] = np.arange(len(m))
    piv = m.pivot(index=["date", "TrialID"], columns="ItemID", values="row")
    piv.columns = [f"r{int(c)}" for c in piv.columns]
    piv = piv.fillna(-1).astype(int).reset_index()
    rows = piv[["r0", "r1", "r2", "r3"]].to_numpy()
    piv["last_item"] = 3 - (rows[:, ::-1] >= 0).argmax(1)
    last_row = rows[np.arange(len(piv)), piv.last_item]
    for c in ("blockID", "blockType", "StimID", "StimOn", "RewardOn"):
        piv[c] = m[c].to_numpy()[last_row]
    piv["first_stim"] = m.StimID.to_numpy()[rows[:, 0]].astype(int)
    piv["date"] = piv.date.astype(str)
    piv = piv.sort_values(["date", "TrialID"]).reset_index(drop=True)
    piv["sess"] = pd.factorize(piv.date, sort=True)[0]
    piv["prev_completed"] = (piv.last_item.shift(1) == 3) & (piv.sess.shift(1) == piv.sess)
    done = piv[(piv.last_item == 3) & (piv.r0 >= 0)].copy().reset_index(drop=True)
    done["StimID"] = done.StimID.astype(int)
    done["local"] = (done.StimID != done.first_stim).astype(int)
    g = done.groupby(["sess", "blockID"])
    done["block"] = g.local.transform("first")  # 0 xx, 1 xY: the first habituation trial of the block
    done["order"] = g.cumcount()
    done["test"] = done.order >= NHAB
    done["glob"] = (done.local != done.block).astype(int)
    done["seq"] = [("aa", "bb")[f] if loc == 0 else ("aB", "bA")[f]
                   for f, loc in zip(done.first_stim, done.local)]
    done["frequent"] = done.blockType.map(BLOCKS)
    return done, piv[(piv.last_item < 3) & (piv.r0 >= 0)].copy().reset_index(drop=True)


# ---------------------------------------------------------------- rates
def rates_gauss(counts):
    """M1: 25 ms bins from -0.3 s, Gaussian of 50 ms SD, 4 SD cut at each edge. Returns rates in
    spikes/s and the bin ends (-0.075 to 3.2 s)."""
    a = int(round((-0.3 - T0) / FINE))
    c = counts[:, :, a:]
    nb = c.shape[2] // 5
    r = c[:, :, :nb * 5].reshape(c.shape[0], c.shape[1], nb, 5).sum(-1, dtype=np.float32) / 0.025
    x = np.arange(-8, 9)
    k = np.exp(-0.5 * (x / 2.0) ** 2)
    r = convolve1d(r, k / k.sum(), axis=2)[:, :, 8:-8]
    return r, np.round(-0.3 + 0.025 * (np.arange(nb)[8:-8] + 1), 4)


def rates_moving(counts):
    """Rates in a 50 ms window moved in steps of 10 ms (Methods, Data preprocessing, for Figure S5),
    from 0.1 s before to 1.4 s after the last onset. Named by the end of the window."""
    c = np.concatenate((np.zeros(counts.shape[:2] + (1,), np.uint16), np.cumsum(counts, 2, dtype=np.uint16)), 2)
    start = np.arange(round((LAST - 0.1 - T0) / FINE), round((LAST + 1.4 - T0) / FINE) - 9, 2)
    r = (c[:, :, start + 10] - c[:, :, start]).astype(np.float32) / 0.05
    return r, np.round(T0 + FINE * (start + 10), 4)


def mean_rate(counts, lo, hi):
    a, b = int(round((lo - T0) / FINE)), int(round((hi - T0) / FINE))
    return counts[:, :, a:b].sum(2, dtype=np.float32) / (hi - lo)


def zscore(r, sess, ref=None):
    """M2: each channel over all completed trials and bins of its session (of ref, when given)."""
    ref = r if ref is None else ref
    out = np.empty_like(r, dtype=np.float32)
    for k in np.unique(sess):
        i = sess == k
        mu = ref[i].mean((0, 2), dtype=np.float64)[None, :, None]
        sd = ref[i].std((0, 2), dtype=np.float64)[None, :, None] + 1e-5
        out[i] = (r[i] - mu) / sd
    return out


# ---------------------------------------------------------------- regression and projection
def sign(x):
    return np.where(np.asarray(x) > 0, 1.0, -1.0)


def folds_of(ntr, rng, k=10):
    """M4: ten shuffled folds; the last takes the remainder (code)."""
    p = rng.permutation(ntr)
    m = ntr // k
    return [p[m * i:] if i == k - 1 else p[m * i:m * (i + 1)] for i in range(k)]


def balance(cells, idx, rng):
    """Equal numbers of trials per cell among idx."""
    c = cells[idx]
    u, n = np.unique(c, return_counts=True)
    return np.concatenate([rng.permutation(idx[c == v])[:n.min()] for v in u])


def fit_axes(Y, X, cells, rng, k=10):
    """OLS of Y (trials x channels x bins) on X plus a constant, for each fold's balanced training
    trials (M3, M4). Returns coefficients (folds x variables x channels x bins) and the test folds."""
    n = len(Y)
    folds = folds_of(n, rng, k)
    Xc = np.column_stack((X, np.ones(n)))
    flat = Y.reshape(n, -1)
    coefs = []
    for te in folds:
        tr = balance(cells, np.setdiff1d(np.arange(n), te), rng)
        coefs.append((np.linalg.pinv(Xc[tr]) @ flat[tr])[:-1].reshape(X.shape[1], *Y.shape[1:]))
    return np.array(coefs, np.float32), folds


def unit(c, axis):
    return c / np.linalg.norm(c, axis=axis, keepdims=True)


def project_same_bin(Y, axes, folds):
    """Held-out projection of each bin on the unit axis of the same bin (Eq 4). axes: folds x
    channels x bins."""
    a = unit(axes, 1)
    out = np.empty((len(Y), Y.shape[2]), np.float32)
    for f, te in enumerate(folds):
        out[te] = np.einsum("tcb,cb->tb", Y[te], a[f])
    return out


def project_fixed(Y, axes, folds):
    """Held-out projection of every bin on one unit axis (Eq 3). axes: folds x channels."""
    a = unit(axes, 1)
    out = np.empty((len(Y), Y.shape[2]), np.float32)
    for f, te in enumerate(folds):
        out[te] = np.einsum("tcb,c->tb", Y[te], a[f])
    return out


# ---------------------------------------------------------------- decoding and tests
def auroc(y, x, rng=None, nperm=NPERM):
    """AUROC of y (trials, or trials x bins) for each bin of x, and with nperm shuffles of the trials."""
    x = np.asarray(x)
    r = rankdata(x, axis=0)
    y = np.asarray(y, float)
    y2 = y[:, None] if y.ndim == 1 else y
    n1 = y2.sum(0)
    n0 = len(y2) - n1
    norm = lambda s: (s - n1 * (n1 + 1) / 2) / (n1 * n0)
    auc = norm((r * y2).sum(0))
    if rng is None:
        return auc
    perms = np.array([rng.permutation(len(y2)) for _ in range(nperm)])
    if y.ndim == 1:
        sur = norm(y[perms] @ r)
    else:
        sur = np.array([norm((r[p] * y2).sum(0)) for p in perms])
    return auc, sur


def clusters(t, thr):
    lab, k = label(np.abs(t) > thr)
    return [(lab == i + 1, np.abs(t)[lab == i + 1].sum()) for i in range(k)]


def cluster_test(true, sur, thr=3.0):
    """M5. true: bins. sur: surrogates x bins. Returns the p value of each bin's cluster (nan outside
    clusters) and t."""
    t = (true - sur.mean(0)) / sur.std(0)
    n = len(sur)
    big = np.zeros(n)
    tot, tot2 = sur.sum(0), (sur ** 2).sum(0)
    for i in range(n):
        m = (tot - sur[i]) / (n - 1)
        sd = np.sqrt(np.maximum((tot2 - sur[i] ** 2) / (n - 1) - m ** 2, 1e-12))
        big[i] = max([s for _, s in clusters((sur[i] - m) / sd, thr)], default=0.0)
    p = np.full(len(true), np.nan)
    for k, s in clusters(t, thr):
        p[k] = np.mean(big >= s)
    return p, t


class Curve:
    """A session-average AUROC with its cluster test."""

    def __init__(self, time, per_session, surrogates, thr=3.0, alpha=0.05):
        self.time = np.asarray(time)
        self.sessions = np.asarray(per_session)
        self.auc = self.sessions.mean(0)
        self.sur = np.asarray(surrogates).mean(0)
        self.p, self.t = cluster_test(self.auc, self.sur, thr)
        self.sig = np.nan_to_num(self.p, nan=1.0) < alpha
        self.above = self.sig & (self.auc > 0.5)

    def spans(self, lo=-9, hi=9, below=False):
        """Significant stretches above 0.5 (or below it) whose bins end in (lo, hi]."""
        m = self.sig & (self.auc < 0.5) if below else self.above
        m = m & (self.time > lo + 1e-6) & (self.time <= hi + 1e-6)
        lab, k = label(m)
        return [(float(self.time[lab == i + 1][0]), float(self.time[lab == i + 1][-1])) for i in range(k)]

    def peak(self, lo=-9, hi=9):
        m = (self.time > lo + 1e-6) & (self.time <= hi + 1e-6)
        i = np.flatnonzero(m)[np.argmax(self.auc[m])]
        return float(self.auc[i]), float(self.time[i])


def fmt(spans):
    return ", ".join(f"{a:.3f} to {b:.3f}" for a, b in spans) or "none"


# ---------------------------------------------------------------- prepared data of one monkey
class Prepared:
    """Normalised rates of the test trials, with the design variables."""

    def __init__(self, mk):
        self.name, self.mk = mk.name, mk
        t = mk.trials
        r, self.time = rates_gauss(mk.counts)
        self.after = self.time > LAST - 0.1 + 1e-6  # -0.075 to 1.4 s from the last onset
        sess = t.sess.to_numpy()
        self.seq_all = zscore(r, sess)  # whole sequence, all completed trials
        self.last_all = zscore(r[:, :, self.after], sess)  # after the last onset, own normalisation (code)
        self.seq_by_last = None
        self.raw = r
        self.t_last = np.round(self.time[self.after] - LAST, 4)
        self.k = t.test.to_numpy()
        self.trials = t[self.k].reset_index(drop=True)
        self.nsess = int(sess.max()) + 1
        self.seq, self.last = self.seq_all[self.k], self.last_all[self.k]
        q = self.trials
        self.sess = q.sess.to_numpy()
        self.local, self.glob, self.block = (q[c].to_numpy() for c in ("local", "glob", "block"))
        self.first, self.final = q.first_stim.to_numpy(), q.StimID.to_numpy()
        self.types = (self.first * 4 + self.local * 2 + self.glob).astype(int)  # the 8 trial types of Table S2
        w = (self.time > 1e-6) & (self.time <= LAST + 1e-6)
        self.first3 = self.seq[:, :, w].mean(2)

    def cells(self, balance_by, before):
        """8 trial types (Table S2 legend; main), or the 4 cells of the code (V2)."""
        if balance_by == 8:
            return self.types
        return self.block * 2 + self.first if before else self.local * 2 + self.glob

    def axes_before(self, rng, balance_by=8):
        """Eq 2: context and stimulus from the rate averaged over 0 to 1.8 s, per session."""
        out = []
        for s in range(self.nsess):
            i = self.sess == s
            X = np.column_stack((sign(self.block[i]), sign(self.first[i])))
            c, f = fit_axes(self.first3[i][:, :, None], X, self.cells(balance_by, True)[i], rng)
            out.append((c[..., 0], f))
        return out

    def axes_after(self, rng, balance_by=8, Y=None, interactions=False):
        """Eq 1: local, global and stimulus per bin after the last onset, per session. With
        interactions, also local x global, stimulus x local, stimulus x global; the products are of
        the 0 and 1 variables, 0 then recoded to -1 (Figure 3-supplement2.ipynb)."""
        Y = self.last if Y is None else Y
        out = []
        for s in range(self.nsess):
            i = self.sess == s
            v = [self.local[i], self.glob[i], self.final[i]]
            if interactions:
                v += [v[0] * v[1], v[2] * v[0], v[2] * v[1]]
            out.append(fit_axes(Y[i], np.column_stack([sign(x) for x in v]),
                                self.cells(balance_by, False)[i], rng))
        return out

    def held_out(self, axes, var, Y, fixed):
        """Held-out projections of the test trials of all sessions."""
        out = np.empty((len(Y), Y.shape[2]), np.float32)
        for s, (c, f) in enumerate(axes):
            i = self.sess == s
            out[i] = (project_fixed if fixed else project_same_bin)(Y[i], c[:, var], f)
        return out

    def curve(self, proj, y, rng, keep=None, time=None, thr=3.0, alpha=0.05):
        keep = np.ones(len(proj), bool) if keep is None else keep
        a, b = zip(*[auroc(y[keep & (self.sess == s)], proj[keep & (self.sess == s)], rng)
                     for s in range(self.nsess)])
        return Curve(self.t_last if time is None else time, a, b, thr, alpha)

    def session_mean(self, proj, mask):
        """Mean projection of the trials in mask, per session, then averaged."""
        return np.mean([proj[mask & (self.sess == s)].mean(0) for s in range(self.nsess)], 0)
E
cat > $TMPDIR/w/t1.py <<'E'
import sys,os,time,pickle,resource
os.environ['OMP_NUM_THREADS']='1'
sys.path.insert(0,'entries/bellet-2021')
import localglobal as lg, numpy as np
name=sys.argv[1]; t=time.time()
mk=lg.Monkey(name); print(name,'load',time.time()-t,mk.counts.shape,mk.aborted_counts.shape,mk.counts.max(),flush=True)
pickle.dump(mk,open(f"{os.environ['TMPDIR']}/w/{name}.mk",'wb'),protocol=5)
P=lg.Prepared(mk); print('prep',time.time()-t, resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,flush=True)
print('PPC spikes per date',mk.ppc_counts.sum(1).to_dict()); print('PFC',mk.pfc_counts.sum(1).to_dict())
for bal in (8,4):
    r=np.random.default_rng(1); t=time.time()
    B=P.axes_before(r,bal); A=P.axes_after(r,bal); print('fit',time.time()-t)
    c=P.curve(P.held_out(B,0,P.seq,True),P.block,r,time=P.time); print(bal,'context',lg.fmt(c.spans()),c.peak(0,1.8))
    y=np.where(P.time[None]>1.8+1e-6,P.final[:,None],P.first[:,None])
    pr=P.held_out(B,1,P.seq,True); c=P.curve(pr,y,r,time=P.time); print('stim',lg.fmt(c.spans()),[c.peak(k*.6,k*.6+.6) for k in range(4)])
    for nm,v,lab in (('local',0,P.local),('glob',1,P.glob),('stim',2,P.final)):
        c=P.curve(P.held_out(A,v,P.last,False),lab,r); print(nm,lg.fmt(c.spans()),c.peak(0,1.4),time.time()-t,flush=True)
E
. $TMPDIR/v/bin/activate; (timeout 900 python $TMPDIR/w/t1.py H07 & timeout 900 python $TMPDIR/w/t1.py A11; wait); date -u
```

```
H07 load 22.94887375831604 (9266, 96, 760) (1308, 96, 760) 5
prep 30.083438634872437 4.928924
/tmp/claude-1001/w/t1.py:9: Pandas4Warning: Starting with pandas version 4.0 all arguments of sum will be keyword-only.
  print('PPC spikes per date',mk.ppc_counts.sum(1).to_dict()); print('PFC',mk.pfc_counts.sum(1).to_dict())
PPC spikes per date {np.str_('20191120'): 4066605, np.str_('20191122'): 3970643, np.str_('20191127'): 2585151, np.str_('20191128'): 2068017, np.str_('20191129'): 2360048, np.str_('20200624'): 0, np.str_('20200625'): 0, np.str_('20200626'): 0, np.str_('20200701'): 0, np.str_('20200702'): 0}
PFC {np.str_('20191120'): 1750973, np.str_('20191122'): 1626247, np.str_('20191127'): 2080027, np.str_('20191128'): 1719722, np.str_('20191129'): 1471087, np.str_('20200624'): 2776180, np.str_('20200625'): 2630464, np.str_('20200626'): 2331856, np.str_('20200701'): 1350970, np.str_('20200702'): 1413509}
fit 0.3194854259490967
8 context -0.075 to 3.200 (0.6971286390614923, 0.375)
stim -0.075 to 1.800, 1.850 to 2.625 [(0.9271677947326304, 0.2), (0.93137838323168, 0.775), (0.9274229680755652, 1.375), (0.8647724710918891, 2.0)]
local 0.025 to 1.400 (0.9266342087443051, 0.175) 1.0181357860565186
glob 0.100 to 1.400 (0.646194773906679, 0.525) 1.1315176486968994
stim 0.025 to 1.400 (0.9485506141525111, 0.2) 1.2445714473724365
fit 0.3315548896789551
4 context -0.075 to 3.200 (0.7083558316978122, 0.375)
stim -0.075 to 1.800, 1.850 to 2.650 [(0.9296588939481424, 0.2), (0.9353312625341594, 0.775), (0.9325177384104603, 1.375), (0.8670572892850149, 2.0)]
local 0.025 to 1.400 (0.9254042038401075, 0.175) 1.039360523223877
glob 0.100 to 1.400 (0.6475618799891554, 0.525) 1.1535096168518066
stim 0.025 to 1.400 (0.9493960318810023, 0.2) 1.2672569751739502
A11 load 41.85842251777649 (5735, 96, 760) (4138, 96, 760) 6
prep 46.315876960754395 5.7929
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
cat > entries/bellet-2021/claims_mua.py <<'E'
"""One function per claim on the multi-unit data. Each takes the two prepared monkeys and a seed and
returns (outcome, lines to print, measured values). The criteria are those of claims/bellet-2021.yaml;
the outcome is computed by its rule, so that it can be computed again under other seeds."""
import numpy as np
from scipy import stats
from scipy.stats import linregress, ttest_ind, ttest_rel
from sklearn.linear_model import LogisticRegression
from statsmodels.stats.multitest import multipletests

import localglobal as lg
from localglobal import LAST, SOA, Curve, auroc, fmt, sign

R, P, N = "reproduced", "partially_reproduced", "not_reproduced"
CORR = {"BH": "fdr_bh", "Holm-Sidak": "hs"}  # O1: the Methods cite the first, the code runs the second


def correct(p, how):
    return multipletests(p, method=CORR[how])[1]


def verdict(full, part):
    return R if full else P if part else N


def show(name, c, lo=-9, hi=9):
    a, t = c.peak(max(lo, 0), hi)
    s = c.sessions[:, np.argmin(abs(c.time - t))]
    return (f"  {name}: significant above 0.5 {fmt(c.spans(lo, hi))} s; peak {a:.3f} at {t:.3f} s "
            f"(sessions {s.min():.2f} to {s.max():.2f})")


# ---------------------------------------------------------------- single channels
def channel_tests(m, how, trials):
    """tables3-s4: responsive channels, then the context test. trials: 'test' or 'all' (O2)."""
    t = m.mk.trials
    keep = m.k if trials == "test" else np.ones(len(t), bool)
    pre, post, f3 = (lg.mean_rate(m.mk.counts, a, b) for a, b in ((-0.3, 0), (LAST, LAST + 0.3), (0, LAST)))
    sess, block, stim = (t[c].to_numpy() for c in ("sess", "block", "first_stim"))
    ns, nc = m.nsess, m.mk.nch
    p1, T, p2 = np.ones((ns, nc)), np.zeros((ns, nc)), np.ones((ns, nc))
    diff = np.zeros((ns, nc, 2))
    means = np.zeros((ns, nc, 2))
    for s in range(ns):
        i = (sess == s) & keep
        with np.errstate(all="ignore"):
            p1[s] = np.nan_to_num(ttest_rel(pre[i], post[i], axis=0).pvalue, nan=1.0)
            r = ttest_ind(f3[i & (block == 0)], f3[i & (block == 1)], axis=0)
        T[s], p2[s] = np.nan_to_num(r.statistic), np.nan_to_num(r.pvalue, nan=1.0)
        for b in (0, 1):
            means[s, :, b] = f3[i & (block == b)].mean(0)
            diff[s, :, b] = f3[i & (block == 1) & (stim == b)].mean(0) - f3[i & (block == 0) & (stim == b)].mean(0)
    resp = correct(p1.ravel(), how).reshape(ns, nc) < 0.01
    pc = np.ones((ns, nc))
    pc[resp] = correct(p2[resp], how)
    return dict(resp=resp, sig=resp & (pc < 0.01), T=T, diff=diff, means=means)


def context_channels(ms, seed=None):
    exp = {"A11": (64, 12, 8, 4), "H07": (22, 6, 3, 3)}
    tol = {"A11": (6.4, 1.2, 1, 1), "H07": (2.2, 1, 1, 1)}
    lines, best, vals = [], [], {}
    for how in CORR:
        for tr in ("all", "test"):
            ok, both, v = [], [], []
            for m in ms:
                r = channel_tests(m, how, tr)
                got = [x.sum(1).mean() for x in (r["resp"], r["sig"], r["sig"] & (r["T"] < 0), r["sig"] & (r["T"] > 0))]
                ok += [abs(g - e) <= u + 1e-9 for g, e, u in zip(got, exp[m.name], tol[m.name])]
                both.append(min(got[2:]) > 0)
                v += got
                lines.append(f"  {how:10s} {tr:4s} trials, {m.name}: responsive {got[0]:.1f}, context {got[1]:.1f}, "
                             f"lower in xx {got[2]:.1f}, higher in xx {got[3]:.1f} per session")
            lines.append(f"    {sum(ok)} of 8 within tolerance")
            best.append(verdict(all(ok), all(both)))
            vals[how, tr] = v
    return (R if R in best else P if P in best else N), lines, vals


def example_channels(ms, seed=None):
    """figs4ab: named channels, numbered from 0 or 1, under each reading of O1 and O2."""
    want = {"A11": {54: "xY", 18: "xx"}, "H07": {45: "xY", 18: "xx"}}
    lines, best = [], []
    for how in CORR:
        for tr in ("test", "all"):
            res = {m.name: channel_tests(m, how, tr) for m in ms}
            for base in (0, 1):
                n, txt = 0, []
                for name, chans in want.items():
                    r = res[name]
                    for ch, d in chans.items():
                        c, sg = ch - base, 1 if d == "xY" else -1
                        good = r["sig"][:, c] & (sg * -r["T"][:, c] > 0) & (sg * r["diff"][:, c] > 0).all(1)
                        n += good.any()
                        k = np.flatnonzero(good)
                        txt.append(f"{name} ch {ch} ({d}): {len(k)} sessions" +
                                   (f", xx {r['means'][k[0], c, 0]:.1f} xY {r['means'][k[0], c, 1]:.1f} sp/s, T {r['T'][k[0], c]:.1f}" if len(k) else ""))
                lines.append(f"  {how}, {tr} trials, from {base}: {n} of 4. " + "; ".join(txt))
                best.append(verdict(n == 4, n >= 2))
    return (R if R in best else P if P in best else N), lines, None


# ---------------------------------------------------------------- axes before the last onset
def stimulus(ms, seed, bal=8, thr=3.0, std_only=False):
    lines, full, part, vals = [], [], [], []
    for m in ms:
        rng = np.random.default_rng(seed)
        pr = m.held_out(m.axes_before(rng, bal), 1, m.seq, True)
        y = np.where(m.time[None] > LAST + 1e-6, m.final[:, None], m.first[:, None])
        keep = {"all": np.ones(len(y), bool), "standards": m.glob == 0, "xx|xx": (m.glob == 0) & (m.local == 0)}
        c = m.curve(pr, y, rng, keep["all" if not std_only else std_only], m.time, thr)
        pk = [c.peak(k * SOA, (k + 1) * SOA) for k in range(4)]
        inn = [c.above[(m.time > k * SOA + 1e-6) & (m.time <= k * SOA + 0.3 + 1e-6)] for k in range(4)]
        full.append(all(i.all() for i in inn) and all(round(a, 1) >= 0.9 for a, _ in pk))
        part.append(all(i.any() for i in inn))
        lines.append(show(m.name, c))
        lines.append("    peak per item " + ", ".join(f"{a:.3f} at {t - k * SOA:.3f} s" for k, (a, t) in enumerate(pk)) +
                     "; significant bins of 12 in each stimulus period " + ", ".join(str(i.sum()) for i in inn))
        vals += [a for a, _ in pk]
        if not std_only:
            x = m.curve(pr, y, rng, m.local == 1, m.time, thr)
            a, t = x.peak(LAST, 2.4)
            lines.append(f"    last item on xY trials alone: significant above 0.5 {fmt(x.spans(LAST, 9))} s, peak {a:.3f} at {t - LAST:.3f} s after it")
    return verdict(all(full), all(part)), lines, vals


def context(ms, seed, bal=8, thr=3.0, std_only=False):
    lines, pre, dur, vals = [], [], [], []
    for m in ms:
        rng = np.random.default_rng(seed)
        pr = m.held_out(m.axes_before(rng, bal), 0, m.seq, True)
        c = m.curve(pr, m.block, rng, m.glob == 0 if std_only else None, m.time, thr)
        b, d = m.time <= 1e-6, (m.time > 1e-6) & (m.time <= LAST + 1e-6)
        pre.append(c.above[b].all())
        dur.append(c.above[d].all())
        lines.append(show(m.name, c))
        lines.append(f"    before onset {c.above[b].sum()} of {b.sum()} bins significant, AUROC {c.auc[b].min():.3f} to {c.auc[b].max():.3f}; "
                     f"0 to 1.8 s {c.above[d].sum()} of {d.sum()} bins, AUROC {c.auc[d].min():.3f} to {c.auc[d].max():.3f}")
        vals += [c.auc[b].mean(), c.auc[d].mean()]
    return verdict(all(pre) and all(dur), all(dur) or any(p and q for p, q in zip(pre, dur))), lines, vals


# ---------------------------------------------------------------- axes after the last onset
def local_dev(ms, seed, bal=8, thr=3.0):
    lines, sig, hi, tm, vals = [], [], [], [], []
    for m in ms:
        rng = np.random.default_rng(seed)
        c = m.curve(m.held_out(m.axes_after(rng, bal), 0, m.last, False), m.local, rng, thr=thr)
        a, t = c.peak(0, 1.4)
        sig.append(bool(c.spans(0)))
        hi.append(a >= 0.9)
        tm.append(abs(t - 0.2) <= 0.06 + 1e-9)
        lines.append(show(m.name, c))
        vals.append(t)
    fails = (not all(hi)) + (not all(tm))
    return verdict(all(sig) and fails == 0, all(sig) and fails == 1), lines, vals


def types_at(m, pr):
    """Session-average trajectory of each trial type, (local, global)."""
    return {(l, g): m.session_mean(pr, (m.local == l) & (m.glob == g)) for l in (0, 1) for g in (0, 1)}


NAMES = {(0, 0): "xx|xx", (0, 1): "xx|xY", (1, 0): "xY|xY", (1, 1): "xY|xx"}


def unpredicted(ms, seed):
    lines, ok, vals = [], [], []
    for m in ms:
        rng = np.random.default_rng(seed)
        pr = m.held_out(m.axes_after(rng), 0, m.last, False)
        t = m.curve(pr, m.local, rng).peak(0, 1.4)[1]
        c = m.curve(pr, m.glob, rng, m.local == 1)
        tr = {k: v[np.argmin(abs(m.t_last - t))] for k, v in types_at(m, pr).items()}
        order = min(tr[1, 0], tr[1, 1]) > max(tr[0, 0], tr[0, 1])
        ok.append(bool(c.spans(0)) and order)
        lines += [show(m.name + " rare against frequent xY", c),
                  f"    projection at the peak of local decoding ({t:.3f} s): " + ", ".join(f"{NAMES[k]} {v:.2f}" for k, v in tr.items())]
        vals.append(c.peak(0, 1.4)[0])
    return verdict(all(ok), any(ok)), lines, vals


def global_dev(ms, seed, bal=8, thr=3.0):
    lines, sig, late, tm, vals = [], [], [], [], []
    for m in ms:
        rng = np.random.default_rng(seed)
        ax = m.axes_after(rng, bal)
        tl = m.curve(m.held_out(ax, 0, m.last, False), m.local, rng).peak(0, 1.4)[1]
        c = m.curve(m.held_out(ax, 1, m.last, False), m.glob, rng, thr=thr)
        a, t = c.peak(0, 1.4)
        near = c.time[(c.auc >= a - 0.01)]
        sig.append(bool(c.spans(0)))
        late.append(t > tl)
        tm.append(abs(t - 0.5) <= 0.06 + 1e-9)
        lines += [show(m.name, c), f"    within 0.01 of the peak from {near.min():.3f} to {near.max():.3f} s; local peak at {tl:.3f} s"]
        vals.append(t)
    each = [a and b and c for a, b, c in zip(sig, late, tm)]
    return verdict(all(each), (all(sig) and all(late)) or any(each)), lines, vals


def biphasic(ms, seed):
    lines, first, second, vals = [], [], {"a": [], "b": []}, []
    for m in ms:
        rng = np.random.default_rng(seed)
        pr = m.held_out(m.axes_after(rng), 1, m.last, False)
        tp = m.curve(pr, m.glob, rng).peak(0, 1.4)[1]
        end = 0.3 if m.name == "A11" else 0.2
        tr = types_at(m, pr)
        win = lambda lo, hi: {k: float(v[(m.t_last > lo + 1e-6) & (m.t_last <= hi + 1e-6)].mean()) for k, v in tr.items()}
        w1 = win(0, end)
        first.append(w1[1, 1] > w1[1, 0] > max(0, w1[0, 0], w1[0, 1]))
        lines.append(f"  {m.name} 0 to {end} s: " + ", ".join(f"{NAMES[k]} {v:+.2f}" for k, v in w1.items()) + f"; first phase holds: {first[-1]}")
        for rd, (lo, hi) in {"a": (tp - 0.1, tp + 0.1), "b": (end, 1.4)}.items():
            w = win(lo, hi)
            second[rd].append(min(w[0, 1], w[1, 1]) > max(w[0, 0], w[1, 0]))
            opp = min(w[0, 1], w[1, 1]) > 0 > max(w[0, 0], w[1, 0])
            lines.append(f"    second phase ({rd}) {lo:.3f} to {hi:.3f} s: " + ", ".join(f"{NAMES[k]} {v:+.2f}" for k, v in w.items()) +
                         f"; both rare above both frequent: {second[rd][-1]}; opposite signs: {opp}")
        vals += [w1[1, 1], w1[1, 0]]
    outs = [verdict(all(first) and all(s), all(first) or all(s) or any(a and b for a, b in zip(first, s))) for s in second.values()]
    return (R if R in outs else P if P in outs else N), lines, vals


def by_sequence(ms, seed):
    lines, sig, early, vals = [], [], [], []
    for m in ms:
        rng = np.random.default_rng(seed)
        pr = m.held_out(m.axes_after(rng), 1, m.last, False)
        st = {}
        for l, nm in ((1, "xY"), (0, "xx")):
            c = m.curve(pr, m.glob, rng, m.local == l)
            sp = c.spans(0)
            st[l] = sp[0][0] if sp else None
            lines.append(show(f"{m.name} rare against frequent {nm}", c))
            b = c.time <= 1e-6
            lines.append(f"    AUROC before the last onset {c.auc[b].min():.3f} to {c.auc[b].max():.3f}, significant below 0.5 {fmt(c.spans(below=True))} s")
        sig.append(st[0] is not None and st[1] is not None)
        early.append(sig[-1] and st[1] < st[0])
        lines.append(f"    first significant bin after the onset: xY {st[1]}, xx {st[0]}")
        vals += [st[1], st[0]]
    return verdict(all(sig) and all(early), all(sig)), lines, vals


def cross_condition(ms, seed):
    lines, outs, vals = [], [], []
    for balanced in (True, False):
        ok = []
        for m in ms:
            rng = np.random.default_rng(seed)
            tr = np.flatnonzero(m.local == 0)
            if balanced:
                tr = lg.balance(m.glob, tr, rng)
            te = m.local == 1
            pr = np.zeros((len(m.last), m.last.shape[2]))
            for b in range(m.last.shape[2]):
                f = LogisticRegression(fit_intercept=False, max_iter=1000).fit(m.last[tr, :, b], m.glob[tr])
                pr[te, b] = m.last[te, :, b] @ f.coef_[0]
            c = m.curve(pr, m.glob, rng, te)
            sp = c.spans(0)
            hit = any(a <= 0.5 + 1e-6 and b >= 0.3 - 1e-6 for a, b in sp)
            ok.append(hit)
            w = (c.time > 0.3 + 1e-6) & (c.time <= 0.5 + 1e-6)
            lines += [show(f"({'a' if balanced else 'b'}) {m.name}, {len(tr)} training trials", c),
                      f"    AUROC 0.3 to 0.5 s {c.auc[w].min():.3f} to {c.auc[w].max():.3f}; significant below 0.5 {fmt(c.spans(below=True))} s; overlaps 0.3 to 0.5 s: {hit}"]
            vals.append(c.peak(0.3, 0.5)[0])
        outs.append(ok)
    each = [a and b for a, b in zip(*outs)]
    return verdict(all(each), any(each)), lines, vals


def local_axis_no_global(ms, seed):
    lines, bad, vals = [], [], []
    for m in ms:
        rng = np.random.default_rng(seed)
        ax = m.axes_after(rng)
        c = m.curve(m.held_out(ax, 0, m.last, False), m.glob, rng, m.local == 0)
        g = m.curve(m.held_out(ax, 1, m.last, False), m.glob, rng, m.local == 0)
        end = 0.3 if m.name == "A11" else 0.2
        begins = [s for s in c.spans() if s[0] > end + 1e-6]
        bad.append(bool(begins))
        w = c.time > end + 1e-6
        lines += [f"  {m.name} rare against frequent xx on the local axis: significant above 0.5 {fmt(c.spans())} s, below 0.5 {fmt(c.spans(below=True))} s",
                  f"    from {end} s: AUROC {c.auc[w].min():.3f} to {c.auc[w].max():.3f}; clusters above 0.5 that begin there: {fmt(begins)}; "
                  f"global axis for reference {g.auc[w].min():.3f} to {g.auc[w].max():.3f}"]
        vals.append(c.auc[w].max())
    return (N if any(bad) else R), lines, vals


def informative(ms, seed):
    """figs2: rank of the named channels by absolute coefficient on the unit axes."""
    want = {"A11": {"global": 10, "local": 11, "stimulus": 33}, "H07": {"global": 54, "local": 19, "stimulus": 54}}
    rank, top = {}, {}
    for m in ms:
        rng = np.random.default_rng(seed)
        ax = m.axes_after(rng)
        co = np.array([lg.unit(c, 2) for c, _ in ax])  # sessions, folds, variables, channels, bins
        for v, (nm, y) in enumerate((("local", m.local), ("global", m.glob), ("stimulus", m.final))):
            b = np.argmin(abs(m.t_last - m.curve(m.held_out(ax, v, m.last, False), y, rng).peak(0, 1.4)[1]))
            w = m.t_last > 1e-6
            for rd, x in (("a", np.abs(co[:, :, v, :, b])), ("b", np.abs(co[:, :, v][..., w]).mean(-1))):
                r = x.mean((0, 1))
                order = np.argsort(-r)
                top[m.name, nm, rd] = order[:3]
                for base in (0, 1):
                    rank[m.name, nm, rd, base] = int(np.flatnonzero(order == want[m.name][nm] - base)[0]) + 1
    lines, best = [], []
    for rd in "ab":
        for base in (0, 1):
            rk = {(n, v): rank[n, v, rd, base] for n in want for v in want[n]}
            k = sum(x == 1 for x in rk.values())
            best.append(verdict(k == 6, k >= 3))
            lines.append(f"  ({rd}), numbered from {base}: {k} of 6 first. Ranks of the named channels: " +
                         ", ".join(f"{n} {v} {want[n][v]}: {x}" for (n, v), x in rk.items()))
    lines += [f"    top three ({rd}) {n} {v} (from 0): {list(map(int, x))}" for (n, v, rd), x in top.items()]
    return (R if R in best else P if P in best else N), lines, None


# ---------------------------------------------------------------- interactions (Figure S5C,D)
def moving(m):
    """Normalised rates of Figure S5 for the test trials (Methods: 50 ms window, 10 ms steps)."""
    r, t = lg.rates_moving(m.mk.counts)
    return lg.zscore(r, m.mk.trials.sess.to_numpy())[m.k], np.round(t - LAST, 4)


def interactions(ms, seed, Ys, thr=3.0):
    main, inter = {}, {}
    for m in ms:
        Y, t = Ys[m.name]
        for withint in (False, True):
            rng = np.random.default_rng(seed)
            ax = m.axes_after(rng, Y=Y, interactions=withint)
            ys = [("local", m.local), ("global", m.glob), ("stimulus", m.final)]
            if withint:
                ys += [("local x global", m.local * m.glob), ("stimulus x local", m.final * m.local), ("stimulus x global", m.final * m.glob)]
            for v, (nm, y) in enumerate(ys):
                c = m.curve(m.held_out(ax, v, Y, False), y, rng, time=t, thr=thr)
                (inter if v > 2 else main)[(m.name, nm, withint) if v < 3 else (m.name, nm)] = c
    return main, inter


def main_effects(ms, seed, Ys, thr=3.0):
    main, _ = interactions(ms, seed, Ys, thr)
    lines, sig, close, vals = [], [], [], []
    for (n, v, w), c in main.items():
        if not w:
            continue
        a, b = c.peak(0, 1.4)[0], main[n, v, False].peak(0, 1.4)[0]
        sig.append(bool(c.spans(0)))
        close.append(abs(a - b) <= 0.1 * b)
        vals.append(a)
        lines += [show(f"{n} {v}, with interactions", c), f"    peak without interactions {b:.3f}, difference {100 * (a - b) / b:+.1f}%"]
    return verdict(all(sig) and all(close), all(sig)), lines, vals


def inter_decoded(ms, seed, Ys, thr=3.0):
    _, inter = interactions(ms, seed, Ys, thr)
    k = [bool(c.spans(0)) for c in inter.values()]
    return verdict(all(k), sum(k) >= 3), [show(f"{n} {v}", c) for (n, v), c in inter.items()], [c.peak(0, 1.4)[0] for c in inter.values()]


# ---------------------------------------------------------------- context over trials (Figure 4)
def after_any(ms, seed):
    lines, ok, some, vals = [], [], [], []
    for m in ms:
        rng = np.random.default_rng(seed)
        pr = m.held_out(m.axes_before(rng), 0, m.seq, True)
        t = m.mk.trials
        prev = t.shift(1)
        good = (t.prev_completed & (prev.blockID == t.blockID) & (prev.sess == t.sess) & prev.test.eq(True)).to_numpy()[m.k]
        pl = prev.local.to_numpy()[m.k]
        res = []
        for l, nm in ((0, "xx"), (1, "xY")):
            keep = good & (pl == l)
            c = m.curve(pr, m.block, rng, keep, m.time)
            w = (c.time > 1e-6) & (c.time <= LAST + 1e-6)
            res.append(c.above[w].mean())
            n = [(keep & (m.block == b)).sum() for b in (0, 1)]
            lines += [f"  {m.name} after {nm}: {n[0]} trials in xx and {n[1]} in xY blocks; {c.above[w].sum()} of {w.sum()} bins of 0 to 1.8 s significant, AUROC {c.auc[w].min():.3f} to {c.auc[w].max():.3f}"]
            vals.append(c.auc[w].mean())
        ok.append(min(res) > 0.5)
        some.append(min(res) > 0)
    return verdict(all(ok), any(ok) or any(some)), lines, vals


def around_deviant(m, seed, isolated=False):
    """Projection on the context axis, 0 to 1.8 s, for the test trials from 3 before to 5 after each
    global deviant of the same session and block type (Figure 4.ipynb). Rows: deviants."""
    rng = np.random.default_rng(seed)
    pr = m.held_out(m.axes_before(rng), 0, m.seq, True)
    x = pr[:, (m.time > 1e-6) & (m.time <= LAST + 1e-6)].mean(1)
    n = len(x)
    c = np.flatnonzero(m.glob == 1)
    c = c[(c >= 3) & (c + 5 < n)]
    c = c[(m.sess[c - 3] == m.sess[c + 5]) & (m.block[c - 3] == m.block[c + 5])]
    if isolated:
        c = c[[m.glob[i - 3:i + 6].sum() == 1 for i in c]]
    return {b: np.array([x[c[m.block[c] == b] + k] for k in range(-3, 6)]).T for b in (0, 1)}


def weakened(ms, seed, shift=1, isolated=False):
    """Paired t test of a later trial against the deviant's own. Weaker: towards the other context."""
    lines, sig, vals = [], [], []
    for m in ms:
        d = around_deviant(m, seed, isolated)
        for b, nm in ((0, "xx"), (1, "xY")):
            r = d[b]
            t = ttest_rel(r[:, 3 + shift], r[:, 3])
            diff = (r[:, 3 + shift] - r[:, 3]).mean()
            weaker = diff > 0 if b == 0 else diff < 0
            sig.append(weaker and t.pvalue < 0.05)
            lines.append(f"  {m.name} {nm} blocks, trial {shift} minus trial 0: {diff:+.3f} (trial 0 {r[:, 3].mean():+.3f}, n {len(r)}), t {t.statistic:+.2f}, p {t.pvalue:.2g}, weaker and p < 0.05: {sig[-1]}")
            vals.append(diff)
    return sig, lines, vals


def fig4_weakened(ms, seed, isolated=False):
    sig, lines, vals = weakened(ms, seed, 1, isolated)
    return verdict(all(sig), sum(sig) >= 2), lines, vals


def fig4_restored(ms, seed, isolated=False):
    s2, l2, _ = weakened(ms, seed, 2, isolated)
    s3, l3, vals = weakened(ms, seed, 3, isolated)
    return (N if any(s3) else R), l3 + l2, vals


def habituation(ms, seed):
    lines, outs, vals = [], [], {}
    exp = {"A11": (0.0069, 0.0015), "H07": (0.0031, 0.0007)}
    w = None
    for scaled in (False, True):
        pos, near = [], []
        for m in ms:
            rng = np.random.default_rng(seed)
            ax = m.axes_before(rng)
            t = m.mk.trials
            w = (m.time > 1e-6) & (m.time <= 1.6 + 1e-6)
            d = []
            for s, (c, _) in enumerate(ax):
                a = c[:, 0]
                a = (lg.unit(a, 1) if scaled else a).mean(0)
                bl = [np.flatnonzero((t.sess == s) & (t.blockType == b))[:lg.NHAB] for b in range(4)]
                p = [m.seq_all[i][:, :, w].mean(2) @ a for i in bl]
                d.append((p[1] + p[3]) / 2 - (p[0] + p[2]) / 2)
            r = linregress(np.arange(lg.NHAB), np.mean(d, 0))
            z = r.slope / r.stderr
            pv = 2 * stats.norm.sf(abs(z))
            pos.append(r.slope > 0 and pv < 0.05)
            near.append(abs(r.slope - exp[m.name][0]) <= exp[m.name][1])
            each = [linregress(np.arange(lg.NHAB), x).slope for x in d]
            lines.append(f"  ({'b, unit length' if scaled else 'a, unscaled'}) {m.name}: slope {r.slope:.4f} per trial, 95% interval +-{1.96 * r.stderr:.4f}, Z {z:.2f}, p {pv:.2g}; positive in {sum(x > 0 for x in each)} of {len(each)} sessions; paper {exp[m.name][0]}")
            vals.setdefault(scaled, []).append(r.slope)
        outs.append(verdict(all(pos) and all(near), all(pos)))
    return (R if R in outs else P if P in outs else N), lines, vals[False]


def deviance_axis(m, seed, half=0.1):
    """Held-out projections of the test trials, whole sequence, on the global axis averaged within
    half s of the peak of global decoding, rates normalised by the period after the last onset."""
    rng = np.random.default_rng(seed)
    ax = m.axes_after(rng)
    tp = m.curve(m.held_out(ax, 1, m.last, False), m.glob, rng).peak(0, 1.4)[1]
    near = abs(m.t_last - tp) <= half + 1e-6
    if m.seq_by_last is None:
        m.seq_by_last = lg.zscore(m.raw, m.mk.trials.sess.to_numpy(), m.raw[:, :, m.after])[m.k]
    pr = np.empty((len(m.seq), m.seq.shape[2]), np.float32)
    for s, (c, f) in enumerate(ax):
        i = m.sess == s
        pr[i] = lg.project_fixed(m.seq_by_last[i], c[:, 1][:, :, near].mean(2), f)
    after_std = np.r_[False, (m.glob[:-1] == 0) & (m.sess[1:] == m.sess[:-1])]
    return pr, tp, after_std, rng


def context_on_deviance(ms, seed, half=0.1, alpha=0.05):
    lines, ok, vals = [], [], []
    for m in ms:
        pr, tp, keep, rng = deviance_axis(m, seed, half)
        w = (m.time > 1e-6) & (m.time <= LAST + 1e-6)
        a, s = auroc(m.block[keep], pr[keep], rng)
        pooled = Curve(m.time[w], a[None, w], s[None][:, :, w], alpha=alpha)
        a, s = zip(*[auroc(m.block[keep & (m.sess == k)], pr[keep & (m.sess == k)], rng) for k in range(m.nsess)])
        av = Curve(m.time[w], np.array(a)[:, w], np.array(s)[:, :, w], alpha=alpha)
        hit = []
        for nm, c in (("(a) pooled", pooled), ("(b) session average", av)):
            hit.append(bool(c.spans()))
            lines.append(f"  {m.name} {nm}: significant above 0.5 {fmt(c.spans())} s ({c.above.sum()} of {len(c.time)} bins), AUROC {c.auc.min():.3f} to {c.auc.max():.3f}, mean {c.auc.mean():.3f}")
            vals.append(c.auc.mean())
        ok.append(all(hit))
    return verdict(all(ok), any(ok)), lines, vals


def rare_xx_extra(ms, seed, half=0.1):
    lines, ok, vals = [], [], []
    for m in ms:
        pr, tp, keep, _ = deviance_axis(m, seed, half)
        pk = abs(m.time - LAST - tp) <= 0.1 + 1e-6
        w = (m.time > 1e-6) & (m.time <= LAST + 1e-6)
        x = pr[keep & (m.local == 0) & (m.glob == 1)]
        y = pr[keep & (m.local == 1) & (m.glob == 0)]
        late, own, other = x[:, pk].mean(), x[:, w].mean(), y[:, pk].mean()
        ok.append(late > own and late > other)
        lines.append(f"  {m.name}: xx|xY within 0.1 s of the peak ({tp:.3f} s) {late:+.3f}, its own mean over 0 to 1.8 s {own:+.3f}, xY|xY at the peak {other:+.3f} (n {len(x)} and {len(y)})")
        vals += [late - own, late - other]
    return verdict(all(ok), any(ok)), lines, vals


# ---------------------------------------------------------------- across sessions (Figure 5)
def across(ms, seed, var, bal=8, std_only=False):
    lines, ok, vals = [], [], []
    for m in ms:
        rng = np.random.default_rng(seed)
        names = m.mk.rows.groupby(m.mk.rows.date.astype(str)).StimName.agg(lambda s: tuple(sorted(set(s))))
        pair = [names[d] for d in m.mk.dates]
        if var == "context":
            ax, Y, y, v, time = m.axes_before(rng, bal), m.seq, m.block, 0, m.time
        else:
            v = 0 if var == "local" else 1
            ax, Y, y, time = m.axes_after(rng, bal), m.last, m.local if var == "local" else m.glob, m.t_last
        keep = m.glob == 0 if std_only else np.ones(len(y), bool)
        res = {}
        for tr in range(m.nsess):
            a = lg.unit(ax[tr][0][0, v], 0)
            for te in range(m.nsess):
                if te != tr:
                    i = keep & (m.sess == te)
                    pr = np.einsum("tcb,c->tb", Y[i], a) if var == "context" else np.einsum("tcb,cb->tb", Y[i], a)
                    res[tr, te] = auroc(y[i], pr, rng)
        for same in (False, True):
            A, S = [], []
            for te in range(m.nsess):
                tr = [k for k in range(m.nsess) if k != te and (pair[k] == pair[te]) == same]
                if tr:
                    A.append(np.mean([res[k, te][0] for k in tr], 0))
                    S.append(np.mean([res[k, te][1] for k in tr], 0))
            c = Curve(time, A, S)
            lo, hi = (0, LAST) if var == "context" else (0, 9)
            if not same:
                ok.append(bool(c.spans(lo, hi)))
                vals.append(c.peak(lo, hi)[0])
            lines.append(show(f"{m.name}, {'same' if same else 'different'} pair ({len(A)} test sessions)", c, lo, hi))
    return verdict(all(ok), any(ok)), lines, vals
E
cat > $TMPDIR/w/ld.py <<'E'
import sys,os,time,pickle
sys.path.insert(0,'entries/bellet-2021')
import localglobal as lg, numpy as np
import claims_mua as C
def ms():
    return [lg.Prepared(pickle.load(open(f"{os.environ['TMPDIR']}/w/{n}.mk",'rb'))) for n in ('A11','H07')]
def go(ms,cid,f,**k):
    t=time.time(); o,l,v=f(ms,lg.seed_of(cid),**k); print('##',cid,k and {a:b for a,b in k.items() if a!='Ys'},o,round(time.time()-t,1),'s'); print('\n'.join(l),flush=True)
E
cat > $TMPDIR/w/a.py <<'E'
from ld import *
M=ms()
go(M,'tables3-s4-context-channels',C.context_channels); go(M,'figs4ab-example-channels',C.example_channels)
go(M,'fig3af-stimulus-identity',C.stimulus)
for k in (dict(thr=4.),dict(bal=4),dict(std_only='standards'),dict(std_only='xx|xx')): go(M,'fig3af-stimulus-identity',C.stimulus,**k)
go(M,'fig3ch-global-context',C.context); go(M,'fig3ch-global-context',C.context,std_only=True)
go(M,'figs2-informative-channels',C.informative)
for c,v in (('context','context'),('local-deviance','local'),('global-deviance','global')): go(M,'fig5-generalization-'+c,C.across,var=v)
E
cat > $TMPDIR/w/b.py <<'E'
from ld import *
M=ms()
for c,f in (('fig3di-local-deviance',C.local_dev),('figs4gh-unpredicted-local-deviants',C.unpredicted),('fig3ej-global-deviance',C.global_dev),('fig3ej-biphasic',C.biphasic),('figs4cd-global-deviance-by-sequence',C.by_sequence),('figs4gh-local-axis-no-global',C.local_axis_no_global),('figs4ef-cross-condition',C.cross_condition),('fig4a-d-context-after-any-trial',C.after_any),('fig4ef-context-weakened',C.fig4_weakened),('fig4ef-context-restored',C.fig4_restored),('fig4gh-habituation-slope',C.habituation),('fig4ij-context-on-deviance-axis',C.context_on_deviance),('fig4ij-rare-xx-extra-deviation',C.rare_xx_extra)): go(M,c,f)
Y={m.name:C.moving(m) for m in M}
go(M,'figs5cd-interactions-main-effects',C.main_effects,Ys=Y); go(M,'figs5cd-interactions-decoded',C.inter_decoded,Ys=Y)
E
cd $TMPDIR/w; export OMP_NUM_THREADS=1 PYTHONWARNINGS=ignore; (python a.py > a.out 2>&1 & python b.py > b.out 2>&1; wait); cat a.out b.out; date -u
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/w/a.py", line 1, in <module>
    from ld import *
  File "/tmp/claude-1001/w/ld.py", line 3, in <module>
    import localglobal as lg, numpy as np
  File "entries/bellet-2021/localglobal.py", line 14, in <module>
    import fsspec
ModuleNotFoundError: No module named 'fsspec'
Traceback (most recent call last):
  File "/tmp/claude-1001/w/b.py", line 1, in <module>
    from ld import *
  File "/tmp/claude-1001/w/ld.py", line 3, in <module>
    import localglobal as lg, numpy as np
  File "entries/bellet-2021/localglobal.py", line 14, in <module>
    import fsspec
ModuleNotFoundError: No module named 'fsspec'
Tue Dec 22 05:03:22 UTC 2026
Shell cwd was reset to
```

**Agent**

The virtual environment wasn't active in that shell. Re-running with it.

**Agent calls Bash**

```bash
cd $TMPDIR/w; . ../v/bin/activate; export OMP_NUM_THREADS=1 PYTHONWARNINGS=ignore; (python a.py > a.out 2>&1 & python b.py > b.out 2>&1; wait); cat a.out; date -u
```

**Agent calls Bash**

```bash
cat $TMPDIR/w/b.out
```

```
## tables3-s4-context-channels {} reproduced 2.4 s
  BH         all  trials, A11: responsive 74.0, context 32.2, lower in xx 19.7, higher in xx 12.5 per session
  BH         all  trials, H07: responsive 28.9, context 13.5, lower in xx 7.7, higher in xx 5.8 per session
    0 of 8 within tolerance
  BH         test trials, A11: responsive 71.0, context 26.0, lower in xx 16.2, higher in xx 9.8 per session
  BH         test trials, H07: responsive 27.5, context 11.4, lower in xx 6.4, higher in xx 5.0 per session
    0 of 8 within tolerance
  Holm-Sidak all  trials, A11: responsive 63.3, context 17.0, lower in xx 10.2, higher in xx 6.8 per session
  Holm-Sidak all  trials, H07: responsive 23.5, context 8.3, lower in xx 4.9, higher in xx 3.4 per session
    3 of 8 within tolerance
  Holm-Sidak test trials, A11: responsive 59.0, context 12.0, lower in xx 7.2, higher in xx 4.8 per session
  Holm-Sidak test trials, H07: responsive 21.8, context 6.9, lower in xx 3.5, higher in xx 3.4 per session
    8 of 8 within tolerance
## figs4ab-example-channels {} reproduced 2.5 s
  BH, test trials, from 0: 4 of 4. A11 ch 54 (xY): 1 sessions, xx 9.2 xY 11.2 sp/s, T -8.3; A11 ch 18 (xx): 2 sessions, xx 30.5 xY 21.9 sp/s, T 17.3; H07 ch 45 (xY): 1 sessions, xx 3.7 xY 7.2 sp/s, T -11.7; H07 ch 18 (xx): 2 sessions, xx 2.2 xY 1.7 sp/s, T 5.1
  BH, test trials, from 1: 2 of 4. A11 ch 54 (xY): 2 sessions, xx 16.1 xY 18.7 sp/s, T -5.9; A11 ch 18 (xx): 1 sessions, xx 41.5 xY 38.9 sp/s, T 3.6; H07 ch 45 (xY): 0 sessions; H07 ch 18 (xx): 0 sessions
  BH, all trials, from 0: 4 of 4. A11 ch 54 (xY): 1 sessions, xx 9.0 xY 10.9 sp/s, T -8.8; A11 ch 18 (xx): 2 sessions, xx 30.1 xY 21.7 sp/s, T 19.4; H07 ch 45 (xY): 2 sessions, xx 3.7 xY 7.5 sp/s, T -14.5; H07 ch 18 (xx): 3 sessions, xx 2.2 xY 1.6 sp/s, T 6.8
  BH, all trials, from 1: 2 of 4. A11 ch 54 (xY): 1 sessions, xx 16.8 xY 19.0 sp/s, T -6.3; A11 ch 18 (xx): 1 sessions, xx 41.5 xY 38.9 sp/s, T 3.9; H07 ch 45 (xY): 0 sessions; H07 ch 18 (xx): 0 se
[... 79 more lines not kept]
```

```
## fig3di-local-deviance {} reproduced 0.7 s
  A11: significant above 0.5 0.000 to 1.400 s; peak 0.992 at 0.200 s (sessions 0.99 to 1.00)
  H07: significant above 0.5 0.025 to 1.400 s; peak 0.921 at 0.175 s (sessions 0.85 to 0.96)
## figs4gh-unpredicted-local-deviants {} reproduced 0.7 s
  A11 rare against frequent xY: significant above 0.5 0.050 to 1.400 s; peak 0.726 at 0.175 s (sessions 0.62 to 0.81)
    projection at the peak of local decoding (0.200 s): xx|xx -0.67, xx|xY -0.72, xY|xY 5.26, xY|xx 7.15
  H07 rare against frequent xY: significant above 0.5 0.075 to 0.750, 0.925 to 1.075, 1.325 to 1.400 s; peak 0.592 at 0.175 s (sessions 0.46 to 0.73)
    projection at the peak of local decoding (0.175 s): xx|xx -0.17, xx|xY 0.07, xY|xY 2.58, xY|xx 3.11
## fig3ej-global-deviance {} reproduced 0.8 s
  A11: significant above 0.5 0.050 to 1.400 s; peak 0.712 at 0.550 s (sessions 0.60 to 0.80)
    within 0.01 of the peak from 0.525 to 0.575 s; local peak at 0.200 s
  H07: significant above 0.5 0.100 to 1.400 s; peak 0.651 at 0.475 s (sessions 0.55 to 0.77)
    within 0.01 of the peak from 0.450 to 0.525 s; local peak at 0.175 s
## fig3ej-biphasic {} reproduced 0.7 s
  A11 0 to 0.3 s: xx|xx -0.15, xx|xY +0.15, xY|xY +1.47, xY|xx +2.87; first phase holds: True
    second phase (a) 0.450 to 0.650 s: xx|xx +0.35, xx|xY +1.30, xY|xY +0.02, xY|xx +1.35; both rare above both frequent: True; opposite signs: False
    second phase (b) 0.300 to 1.400 s: xx|xx -0.04, xx|xY +0.46, xY|xY -0.22, xY|xx +0.53; both rare above both frequent: True; opposite signs: True
  H07 0 to 0.2 s: xx|xx -0.13, xx|xY -0.04, xY|xY +0.13, xY|xx +0.66; first phase holds: True
    second phase (a) 0.425 to 0.625 s: xx|xx -0.28, xx|xY +0.17, xY|xY -0.28, xY|xx +0.39; both rare above both frequent: True; opposite signs: True
    second phase (b) 0.200 to 1.400 s: xx|xx -0.21, xx|xY +0.10, xY|xY -0.19, xY|xx +0.24; both rare above both frequent: True; opposite signs: True
[... 77 more lines not kept]
```

**Agent calls Bash**

```bash
cat > entries/bellet-2021/control.py <<'E'
"""Loading and decoders for the control experiment of Bellet et al. (2024), Figshare 24311929 v1.

Follows "Decoding of deviance or change in control data" of the Methods and Figure 6.ipynb of
github.com/mebellet/PFCSequenceModels at tag v1.2 ("code" below).
"""
import io
import re
import struct
import zipfile
import zlib
from concurrent.futures import ThreadPoolExecutor

import fsspec
import h5py
import numpy as np
import pandas as pd
import scipy.io as sio
from joblib import Parallel, delayed
from sklearn.linear_model import LogisticRegression

URL = "https://ndownloader.figshare.com/files/42690244"  # control.zip of 10.6084/m9.figshare.24311929.v1
START = np.round(np.arange(-0.1, 0.55 - 1e-9, 0.01), 2)  # 50 ms windows every 10 ms (Methods; range from code)
TIME = np.round(START + 0.05, 2)  # a window is named by its end
SOA = 0.6


class _Memory(io.RawIOBase):
    """A file over a buffer, without copying it."""

    def __init__(self, buf):
        self.buf, self.pos = memoryview(buf), 0

    def readable(self):
        return True

    def seekable(self):
        return True

    def tell(self):
        return self.pos

    def seek(self, off, whence=0):
        self.pos = off + (0, self.pos, len(self.buf))[whence]
        return self.pos

    def readinto(self, b):
        n = min(len(b), len(self.buf) - self.pos)
        b[:n] = self.buf[self.pos:self.pos + n]
        self.pos += n
        return n


def _range(a, b):
    for attempt in range(4):
        try:
            with fsspec.open(URL, "rb", block_size=0, headers={"Range": f"bytes={a}-{b - 1}"}) as f:
                x = f.read()
            if len(x) == b - a:
                return x
        except Exception:
            if attempt == 3:
                raise
    raise IOError("short read")


def member(info, threads=6, step=2**25):
    """One file of the archive, read as a stream of ranges and decompressed into memory."""
    h = _range(info.header_offset, info.header_offset + 30)
    a = info.header_offset + 30 + sum(struct.unpack("<HH", h[26:30]))
    b = a + info.compress_size
    out, n, d = np.empty(info.file_size, np.uint8), 0, zlib.decompressobj(-15)
    crc = 0
    starts = list(range(a, b, step))
    with ThreadPoolExecutor(threads) as ex:
        for i in range(0, len(starts), threads):
            for raw in ex.map(lambda s: _range(s, min(s + step, b)), starts[i:i + threads]):
                x = d.decompress(raw)
                out[n:n + len(x)] = np.frombuffer(x, np.uint8)
                n += len(x)
                crc = zlib.crc32(x, crc)
    if n != info.file_size or crc != info.CRC:
        raise IOError(f"{info.filename}: {n} of {info.file_size} bytes, or a wrong checksum")
    return _Memory(out)


def load():
    """Stimulus table and spike rates (stimuli x channels x windows) of both sessions."""
    with fsspec.open(URL, "rb", block_size=2**20) as f:
        files = {i.filename: i for i in zipfile.ZipFile(f).infolist() if not re.search(r"(^|/)\._|__MACOSX", i.filename)}
    tables, rates, notes = [], [], []
    for date in sorted({k.split("/")[0] for k in files}):
        rows, trial = [], 0
        for name in sorted(k for k in files if k.startswith(f"{date}/Log_StimSettings")):
            log = sio.loadmat(member(files[name]))["Log"][0, 0]["Trial"]
            for times, ids in zip(log["Stim_times"][0], log["Stim_IDs"][0]):
                for j in range(len(times[0]) if len(times) else 0):
                    rows.append((date, trial, j, str(ids[0][j][0])))
                trial += 1  # every trial has its own number, also across log files
        t = pd.DataFrame(rows, columns=["date", "trial", "item", "image"])
        with h5py.File(member(files[f"{date}/analogData.mat"]), "r") as f:
            photo = f[f["analog"]["data"][3][0]][0, :]  # photodiode, 2 kHz (code)
        on = np.flatnonzero(np.diff((photo > 8 * np.median(photo) / 0.6745).astype(int)) == 1) + 1
        notes.append(f"{date}: {len(t)} stimuli in the logs, {len(on)} photodiode pulses")
        if len(on) != len(t):
            raise ValueError(notes[-1])
        t["onset"] = on / 2000
        with h5py.File(member(files[f"{date}/PFCSpikes.mat"]), "r") as f:
            sp = f["spikesPFC"]
            r = np.zeros((len(t), sp.shape[0], len(START)), np.float32)
            for ch in range(sp.shape[0]):
                g = f[sp[ch, 0]]
                s = np.sort(g["times"][:, 0][g["waveforms"][14, :] < 0]) / 30000  # code: negative at sample 14
                for b, a in enumerate(START):
                    r[:, ch, b] = (np.searchsorted(s, t.onset + a + 0.05) - np.searchsorted(s, t.onset + a)) / 0.05
        tables.append(t)
        rates.append(r)
    t = pd.concat(tables, ignore_index=True)
    t["soa"] = np.r_[0, np.diff(t.onset)]
    t["stim"] = pd.factorize(t.image, sort=True)[0]
    t["alt"] = np.r_[1, (np.diff(t.stim) != 0).astype(int)]
    t.loc[t.item == 0, "alt"] = 1
    a = t.alt.to_numpy()
    last = np.flatnonzero(t["item"] == 3)
    t["repeats"] = -1  # of the last three items: 3 XXXX, 2 XXXY, 1 XYYZ, 0 WXYZ
    t.loc[last, "repeats"] = [3 - a[i - 2:i + 1].sum() for i in last]
    return t, np.concatenate(rates), notes


def normalise(r):
    return (r - r.mean((0, 2), keepdims=True, dtype=np.float64)) / (r.std((0, 2), keepdims=True, dtype=np.float64) + 1e-5)


def _fold(Z, train, y, test, intercept):
    prob, coef = np.empty((len(test), Z.shape[2])), np.empty((Z.shape[1], Z.shape[2]))
    for b in range(Z.shape[2]):
        m = LogisticRegression(fit_intercept=intercept, max_iter=1000).fit(Z[train, :, b], y)
        prob[:, b] = m.predict_proba(Z[test, :, b])[:, 1]
        coef[:, b] = m.coef_[0]
    return prob, coef


def decoder(t, Z, pool, y, rng, intercept, n_jobs=4):
    """Leaves out one image of the training pool at a time (all its presentations), balances the two
    classes among the rest, and applies the classifier to the left-out image. Images outside the
    pool are predicted by the first classifier (code). Returns probabilities, coefficients, folds."""
    stim = t.stim.to_numpy()
    images = np.unique(stim[pool])
    other = np.flatnonzero(~np.isin(stim, images))
    jobs = []
    for k, im in enumerate(images):
        i = np.flatnonzero(pool & (stim != im))
        c = [i[y[i] == v] for v in (0, 1)]
        n = min(map(len, c))
        tr = np.concatenate([rng.permutation(x)[:n] for x in c])
        te = np.flatnonzero(stim == im)
        jobs.append((tr, np.r_[te, other] if k == 0 else te))
    res = Parallel(n_jobs=n_jobs)(delayed(_fold)(Z, tr, y[tr], te, intercept) for tr, te in jobs)
    P = np.empty((len(t), Z.shape[2]))
    for (_, te), (p, _) in zip(jobs, res):
        P[te] = p
    return P, np.array([c for _, c in res]), len(jobs[0][0])
E
cat > $TMPDIR/w/c0.py <<'E'
import sys,os,time,resource
sys.path.insert(0,'entries/bellet-2021')
import control as c, numpy as np
t0=time.time(); t,r,n=c.load(); print(n,time.time()-t0,resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
t.to_pickle('ctl.pkl'); np.save('ctl.npy',r)
print(t.head(8).to_string()); print(len(t),t.image.nunique()); print(t.groupby('date').repeats.value_counts().unstack()); print(np.round(t.soa[t['item']==3],2).value_counts().head(12)); print(r.mean(), r.max())
E
. $TMPDIR/v/bin/activate; uv pip install -q h5py joblib; cd $TMPDIR/w; export OMP_NUM_THREADS=1 PYTHONWARNINGS=ignore; (timeout 900 python c0.py > c0.out 2>&1 &
cat > v.py <<'E'
from ld import *
M=ms()
E0=lg.Prepared.axes_before; E1=lg.Prepared.axes_after
lg.Prepared.axes_before=lambda s,r,b=8:E0(s,r,4); lg.Prepared.axes_after=lambda s,r,b=8,**k:E1(s,r,4,**k)
go(M,'fig4gh-habituation-slope',C.habituation); go(M,'fig4ef-context-weakened',C.fig4_weakened)
go(M,'figs5cd-interactions-main-effects',C.main_effects,Ys={m.name:(m.last,m.t_last) for m in M})
lg.Prepared.axes_after=E1
go(M,'figs5cd-interactions-main-effects',C.main_effects,Ys={m.name:(m.last,m.t_last) for m in M})
E
python v.py; wait); cat c0.out; date -u
```

```
## fig4gh-habituation-slope {} partially_reproduced 0.2 s
  (a, unscaled) A11: slope 0.0133 per trial, 95% interval +-0.0030, Z 8.84, p 9.3e-19; positive in 6 of 6 sessions; paper 0.0069
  (a, unscaled) H07: slope 0.0063 per trial, 95% interval +-0.0014, Z 8.76, p 2e-18; positive in 9 of 10 sessions; paper 0.0031
  (b, unit length) A11: slope 0.0231 per trial, 95% interval +-0.0050, Z 9.08, p 1e-19; positive in 6 of 6 sessions; paper 0.0069
  (b, unit length) H07: slope 0.0120 per trial, 95% interval +-0.0027, Z 8.79, p 1.5e-18; positive in 9 of 10 sessions; paper 0.0031
## fig4ef-context-weakened {} reproduced 0.3 s
  A11 xx blocks, trial 1 minus trial 0: +0.103 (trial 0 -0.499, n 395), t +2.81, p 0.0052, weaker and p < 0.05: True
  A11 xY blocks, trial 1 minus trial 0: -0.180 (trial 0 +0.438, n 423), t -4.75, p 2.9e-06, weaker and p < 0.05: True
  H07 xx blocks, trial 1 minus trial 0: +0.205 (trial 0 -0.359, n 631), t +8.41, p 2.6e-16, weaker and p < 0.05: True
  H07 xY blocks, trial 1 minus trial 0: -0.092 (trial 0 +0.357, n 689), t -4.33, p 1.7e-05, weaker and p < 0.05: True
## figs5cd-interactions-main-effects {} partially_reproduced 2.6 s
  A11 local, with interactions: significant above 0.5 -0.075 to 1.400 s; peak 0.982 at 0.175 s (sessions 0.96 to 0.99)
    peak without interactions 0.993, difference -1.1%
  A11 global, with interactions: significant above 0.5 0.100 to 1.000 s; peak 0.644 at 0.600 s (sessions 0.52 to 0.72)
    peak without interactions 0.706, difference -8.8%
  A11 stimulus, with interactions: significant above 0.5 0.050 to 1.300, 1.350 to 1.400 s; peak 0.878 at 0.225 s (sessions 0.83 to 0.97)
    peak without interactions 0.960, difference -8.6%
  H07 local, with interactions: significant above 0.5 -0.075 to 1.400 s; peak 0.850 at 0.150 s (sessions 0.74 to 0.92)
    peak without interactions 0.925, difference -8.1%
  H07 global, with interactions: significant above 0.5 0.175 to 0.925, 1.025 to 1.400 s; peak 0.573 at 0.275 s (sessions 0.46 t
[... 42 more lines not kept]
```

**Agent calls Bash**

```bash
cat > entries/bellet-2021/claims_more.py <<'E'
"""Claims on the serial position decoder, the participation ratio and the isolated neurons, with the
criteria of claims/bellet-2021.yaml. Same form as claims_mua.py."""
import numpy as np
import pandas as pd
from joblib import Parallel, delayed
from scipy.stats import f as fdist
from scipy.stats import ttest_rel
from sklearn.linear_model import LogisticRegression

import localglobal as lg
from claims_mua import CORR, N, P, R, channel_tests, correct, verdict
from localglobal import LAST, SOA, sign


# ---------------------------------------------------------------- serial position
def _fit_position(X4):
    """X4: trials x channels x 4 items. Multinomial, L2 with C = 1, no intercept (O6)."""
    n = len(X4)
    return LogisticRegression(fit_intercept=False, max_iter=1000).fit(
        np.moveaxis(X4, 2, 1).reshape(n * 4, -1), np.tile(np.arange(4), n)).coef_


def _softmax(s):
    s = s - s.max(-1, keepdims=True)
    e = np.exp(s)
    return e / e.sum(-1, keepdims=True)


def position_decoder(m, seed, n_jobs=4, all_trials=False, long_window=False):
    """Held-out probability of each position (trials x bins x 4) and the coefficients per session and
    fold. Features: mean activity 100 to 400 ms after each onset (Methods); long_window takes 575 ms
    and all_trials adds habituation, as the code does (V4)."""
    rng = np.random.default_rng(seed)
    Y = m.seq_all if all_trials else m.seq
    t = m.mk.trials if all_trials else m.trials
    sess, local = t.sess.to_numpy(), t.local.to_numpy()
    dur = 0.575 if long_window else 0.3
    F = np.stack([Y[:, :, (m.time > k * SOA + 0.1 + 1e-6) & (m.time <= k * SOA + 0.1 + dur + 1e-6)].mean(2) for k in range(4)], 2)
    jobs = []
    for s in range(m.nsess):
        idx = np.flatnonzero(sess == s)
        for te in lg.folds_of(len(idx), rng):
            tr = np.setdiff1d(np.arange(len(idx)), te)
            jobs.append((s, idx[te], idx[tr][local[idx[tr]] == 0]))
    co = Parallel(n_jobs=n_jobs)(delayed(_fit_position)(F[tr]) for _, _, tr in jobs)
    prob = np.empty((len(Y), Y.shape[2], 4), np.float32)
    for (_, te, _), c in zip(jobs, co):
        prob[te] = _softmax(np.einsum("tcb,kc->tbk", Y[te], c))
    return prob, np.array(co).reshape(m.nsess, 10, 4, -1), sess, local, F


def _session_mean(prob, sess, mask, ns):
    return np.array([prob[mask & (sess == s)].mean(0) for s in range(ns)])


def position(ms, seed, dec=None, **kw):
    lines, above, ends, vals = [], [], [], []
    for m in ms:
        prob, _, sess, local, _ = dec[m.name] if dec else position_decoder(m, seed, **kw)
        for l, nm in ((0, "xx"), (1, "xY")):
            a = _session_mean(prob, sess, local == l, m.nsess)
            v = [a[:, (m.time > k * SOA + 0.1 + 1e-6) & (m.time <= k * SOA + 0.4 + 1e-6), k].mean(1) for k in range(4)]
            w = [x.mean() for x in v]
            lines.append(f"  {m.name} {nm} trials: probability of the shown position, items 1 to 4: " +
                         ", ".join(f"{x.mean():.3f} ({x.min():.2f} to {x.max():.2f})" for x in v))
            if l == 0:
                above.append(min(w) > 0.25)
                ends.append((min(w[0], w[3]) > max(w[1], w[2]), min(w[0], w[3]) > 0.25))
                vals += w
    return verdict(all(above) and all(e[0] for e in ends), any(above) or all(e[1] for e in ends)), lines, vals


def reactivation(ms, seed, dec=None, **kw):
    lines, vals, res = [], [], {"a": [], "b": []}
    for m in ms:
        prob, _, sess, local, _ = dec[m.name] if dec else position_decoder(m, seed, **kw)
        for rd, (lo, hi) in {"a": (0, 0.3), "b": (0.1, 0.4)}.items():
            w = (m.time > LAST + lo + 1e-6) & (m.time <= LAST + hi + 1e-6)
            y, x = (_session_mean(prob, sess, local == l, m.nsess)[:, w, 0].mean(1) for l in (1, 0))
            t = ttest_rel(y, x)
            res[rd].append((y - x).mean() > 0)
            vals.append((y - x).mean())
            lines.append(f"  {m.name} ({rd}) {lo * 1000:.0f} to {hi * 1000:.0f} ms: probability of position 1 {y.mean():.3f} on xY, {x.mean():.3f} on xx, "
                         f"difference {(y - x).mean():+.3f}, positive in {(y > x).sum()} of {m.nsess} sessions, t {t.statistic:.2f}, p {t.pvalue:.2g}")
    return verdict(any(all(v) for v in res.values()), any(any(v) for v in res.values())), lines, vals


def aborted_rates(m):
    """Rates of the aborted trials, normalised by the completed trials of their session."""
    if not hasattr(m, "_ab"):
        r, _ = lg.rates_gauss(m.mk.aborted_counts)
        s, sa = m.mk.trials.sess.to_numpy(), m.mk.aborted.sess.to_numpy()
        for k in range(m.nsess):
            q = m.raw[s == k]
            r[sa == k] = (r[sa == k] - q.mean((0, 2), dtype=np.float64)[:, None]) / (q.std((0, 2), dtype=np.float64)[:, None] + 1e-5)
        m._ab = r
    return m._ab


def incomplete(ms, seed, dec=None, **kw):
    lines, vals, hits = [], [], {"a": [], "b": []}
    for m in ms:
        prob, co, sess, local, _ = dec[m.name] if dec else position_decoder(m, seed, **kw)
        ab, tab = aborted_rates(m), m.mk.aborted
        sa, li = tab.sess.to_numpy(), tab.last_item.to_numpy()
        pa = np.empty((len(ab), ab.shape[2], 4), np.float32)
        for k in range(m.nsess):  # mean over the ten fold decoders
            pa[sa == k] = np.mean([_softmax(np.einsum("tcb,kc->tbk", ab[sa == k], c)) for c in co[k]], 0)
        full = _session_mean(prob, sess, local == 0, m.nsess)
        for rd, (lo, hi) in {"a": (0, 0.6), "b": (0.3, 0.9)}.items():
            row, txt = [], []
            for stop in range(3):
                w = (m.time > stop * SOA + lo + 1e-6) & (m.time <= stop * SOA + hi + 1e-6)
                ss = [k for k in range(m.nsess) if ((sa == k) & (li == stop)).any()]
                x = np.array([pa[(sa == k) & (li == stop)][:, w, 3].mean() for k in ss])
                y = full[ss][:, w, 3].mean(1)
                row.append(x.mean() > y.mean())
                vals.append(x.mean() - y.mean())
                txt.append(f"item {stop + 1} (n {(li == stop).sum()}) {x.mean():.3f} against {y.mean():.3f}, higher in {(x > y).sum()} of {len(ss)} sessions")
            hits[rd].append(row)
            lines.append(f"  {m.name} ({rd}) {lo * 1000:.0f} to {hi * 1000:.0f} ms after the last shown onset, probability of position 4, aborted against completed: " + "; ".join(txt))
    full = any(all(all(r) for r in v) for v in hits.values())
    part = any(any(all(r) for r in v) or all(any(r) for r in v) for v in hits.values())
    return verdict(full, part), lines, vals


# ---------------------------------------------------------------- participation ratio
PR_PAPER = {"A11": [73, 72, 72, 74, 74, 72, 74, 72], "H07": [74, 73, 69, 69, 70, 70, 67, 66]}
SUBSPACES = ["stimulus", "context", "local", "global", "item 1", "item 2", "item 3", "item 4"]


def _pr_b(M):
    v = M.var(0, ddof=1)
    return 100 * v.sum() ** 2 / (v ** 2).sum() / M.shape[1]


def _pr_a_session(m, s, bl, bg, F, seed):
    """Coefficients of all subspaces on one balanced sample of the test trials of a session, and on
    100 permutations of its trials. Channels x 8, permutations x channels x 8."""
    rng = np.random.default_rng(seed)
    i = np.flatnonzero(m.sess == s)
    i = lg.balance(m.types, i, rng)
    xx = i[m.local[i] == 0]

    def ols(X, Y):
        return (np.linalg.pinv(np.column_stack((X, np.ones(len(X))))) @ Y)[:-1]

    def coefs(p, q):
        pre = ols(np.column_stack((sign(m.first[p]), sign(m.block[p]))), m.first3[i])
        X = np.column_stack((sign(m.local[p]), sign(m.glob[p]), sign(m.final[p])))
        loc, glo = ols(X, m.last[i, :, bl])[0], ols(X, m.last[i, :, bg])[1]
        n = len(xx)
        it = LogisticRegression(fit_intercept=False, max_iter=1000).fit(np.moveaxis(F[xx], 2, 1).reshape(4 * n, -1), q).coef_
        return np.vstack((pre, loc, glo, it)).T

    y = np.tile(np.arange(4), len(xx))
    return coefs(i, y), np.array([coefs(rng.permutation(i), rng.permutation(y)) for _ in range(100)])


def participation(ms, seed, dec, reading_a=True, n_jobs=4):
    lines, outs, vals = [], [], {}
    for how in CORR:  # responsive sites under each reading of O1, test trials
        B, A = {}, {}
        for m in ms:
            resp = channel_tests(m, how, "test")["resp"]
            rng = np.random.default_rng(seed)
            pre, post = m.axes_before(rng), m.axes_after(rng)
            co = dec[m.name][1]
            c = [m.curve(m.held_out(post, v, m.last, False), y, rng) for v, y in ((0, m.local), (1, m.glob))]
            b, codeglob, a = [], [], []
            w = m.t_last > 1e-6
            bins = [[int(np.argmax(np.where(w, x.sessions[s], 0))) for x in c] for s in range(m.nsess)]
            for s in range(m.nsess):
                k = resp[s]
                M = [pre[s][0][:, 1], pre[s][0][:, 0], post[s][0][:, 0, :, bins[s][0]], post[s][0][:, 1, :, bins[s][1]]] + [co[s][:, j] for j in range(4)]
                b.append([_pr_b(x[:, k]) for x in M])
                codeglob.append(_pr_b(post[s][0][:, 1, :, bins[s][0]][:, k]))
            B[m.name] = np.mean(b, 0)
            lines.append(f"  (b) {how}, {m.name}: " + ", ".join(f"{n} {x:.0f} [{e}]" for n, x, e in zip(SUBSPACES, B[m.name], PR_PAPER[m.name])) +
                         f"; global at the local peak bin, as the code: {np.mean(codeglob):.0f}")
            if reading_a:
                F = dec[m.name][4]
                res = Parallel(n_jobs=n_jobs, backend="threading")(delayed(_pr_a_session)(m, s, *bins[s], F, seed + 1 + s) for s in range(m.nsess))
                for s, (t, q) in enumerate(res):
                    p = (np.abs(q) > np.abs(t)).mean(0)[resp[s]]
                    a.append(100 * (correct(p.ravel(), how).reshape(p.shape) < 0.05).mean(0))
                A[m.name] = np.mean(a, 0)
                lines.append(f"  (a) {how}, {m.name}: " + ", ".join(f"{n} {x:.0f} [{e}]" for n, x, e in zip(SUBSPACES, A[m.name], PR_PAPER[m.name])))
        for rd, V in (("a", A), ("b", B)):
            if V:
                got = np.concatenate([V["A11"], V["H07"]])
                exp = np.array(PR_PAPER["A11"] + PR_PAPER["H07"])
                k = int((np.abs(got - exp) <= 0.1 * exp).sum())
                outs.append(verdict(k == 16, k >= 8))
                lines.append(f"    ({rd}) {how}: {k} of 16 within 10%")
                vals[rd, how] = got
    return (R if R in outs else P if P in outs else N), lines, vals


# ---------------------------------------------------------------- isolated neurons
EFFECTS = ["stimulus", "local", "global", "local x global", "stimulus x local", "stimulus x global"]


def load_units(name="A11"):
    """Mean rates of the isolated neurons of every completed trial, per session."""
    d = lg.read_table(f"{name}_stims_spikes_dataframe_SU_classical.pkl")
    t, _ = lg.trial_table(d.drop(columns=["PFC_SU", "Channel"]))
    out = []
    for s, g in t.groupby("sess"):
        def rate(rows, lo, hi):
            x = [[np.frombuffer(u) if isinstance(u, bytes) else np.asarray(u, float).ravel() for u in d.PFC_SU.iloc[r]] for r in rows]
            return np.array([[((u >= lo) & (u < hi)).sum() / (hi - lo) for u in r] for r in x])
        out.append(dict(date=g.date.iloc[0], trials=g.reset_index(drop=True), pre=rate(g.r0, -0.3, 0), post=rate(g.r3, 0, 0.3),
                        resp=rate(g.r3, 0, 1.0), channels=list(d.Channel.iloc[g.r3.iloc[0]])))
    return out


def anova2(Y, st, lo, gl):
    """Type II ANOVA of each column of Y with the three pairwise interactions: p values, neurons x 6
    in the order of EFFECTS. An effect is adjusted for every term that does not contain it."""
    v = [sign(st), sign(lo), sign(gl)]
    T = dict(s=v[0], l=v[1], g=v[2], lg=v[1] * v[2], sl=v[0] * v[1], sg=v[0] * v[2])

    def rss(names):
        X = np.column_stack([np.ones(len(Y))] + [T[k] for k in names])
        return ((Y - X @ (np.linalg.pinv(X) @ Y)) ** 2).sum(0)

    full = rss(["s", "l", "g", "lg", "sl", "sg"])
    df = len(Y) - 7
    pairs = [(["l", "g", "lg"], "s"), (["s", "g", "sg"], "l"), (["s", "l", "sl"], "g"),
             (["s", "l", "g", "sl", "sg"], "lg"), (["s", "l", "g", "lg", "sg"], "sl"), (["s", "l", "g", "lg", "sl"], "sg")]
    F = np.array([(rss(a) - rss(a + [b])) / (full / df) for a, b in pairs]).T
    return fdist.sf(F, 1, df)


def selectivity(units, seed, k=100):
    """P values per reading of O1, with subsampling (Methods) and on all test trials (the values the
    code's Figure 2D is drawn from), and the shares per session."""
    out = {}
    for how in CORR:
        rng = np.random.default_rng(seed)
        keep, Y, D = [], [], []
        for u in units:
            i = correct(ttest_rel(u["pre"], u["post"], axis=0).pvalue, how) < 0.05
            t = u["trials"]
            q = t.test.to_numpy()
            keep.append(i)
            Y.append(u["resp"][q][:, i])
            D.append([t[c].to_numpy()[q] for c in ("StimID", "local", "glob")])
        ps = np.zeros((sum(map(sum, keep)), 6))
        for _ in range(k):
            pv = []
            for y, d in zip(Y, D):
                dev, std = np.flatnonzero(d[2] == 1), np.flatnonzero(d[2] == 0)
                i = np.r_[dev, rng.permutation(std)[:len(dev)]]
                pv.append(anova2(y[i], *[x[i] for x in d]))
            pv = np.vstack(pv)
            ps += correct(np.nan_to_num(pv, nan=1.0).ravel(), how).reshape(pv.shape) / k
        al = np.vstack([anova2(y, *d) for y, d in zip(Y, D)])
        al = correct(np.nan_to_num(al, nan=1.0).ravel(), how).reshape(al.shape)
        who = np.repeat(np.arange(len(units)), [i.sum() for i in keep])
        for nm, q in (("subsampled", ps), ("all test trials", al)):
            g = q < 0.01
            inter, nmain = g[:, 3:].any(1), g[:, :3].sum(1)
            share = lambda x: 100 * np.mean([x[who == s].mean() for s in np.unique(who)])
            out[how, nm] = dict(n=[int(i.sum()) for i in keep],
                                types=[share(inter), share(~inter & (nmain > 1)), share(~inter & (nmain == 1)), share(~inter & (nmain == 0))],
                                parts=[share(g[:, 4]), share(g[:, 3]), share(g[:, 5])] + [share(~inter & (nmain == 1) & g[:, j]) for j in range(3)])
    return out


def types(units, seed):
    exp, tol = np.array([28, 4, 33, 35]), np.array([2.8, 1.5, 3.3, 3.5])
    lines, outs, v = [], [], {}
    for (how, nm), r in selectivity(units, seed).items():
        k = int((np.abs(np.array(r["types"]) - exp) <= tol).sum())
        lines.append(f"  {how}, {nm}: {sum(r['n'])} neurons ({r['n']} per session); non-linear mixed {r['types'][0]:.1f}, linear mixed {r['types'][1]:.1f}, "
                     f"classical {r['types'][2]:.1f}, not selective {r['types'][3]:.1f}%; {k} of 4 within tolerance" + ("" if nm == "subsampled" else " (variant)"))
        if nm == "subsampled":
            outs.append(verdict(k == 4, k >= 2))
        v[how, nm] = r["types"]
    return (R if R in outs else P if P in outs else N), lines, v


def variables(units, seed):
    exp, tol = np.array([27, 8, 3, 13, 19, 2]), np.array([2.7, 1.5, 1.5, 1.5, 1.9, 1.5])
    names = ["stimulus x local", "local x global", "stimulus x global", "stimulus alone", "local alone", "global alone"]
    lines, outs, v = [], [], {}
    for (how, nm), r in selectivity(units, seed).items():
        x = np.array(r["parts"])
        a, b = x[0] > max(x[1], x[2]), min(x[3], x[4]) > x[5]
        out = [n for n, g, e, t in zip(names, x, exp, tol) if abs(g - e) > t]
        lines.append(f"  {how}, {nm}: " + ", ".join(f"{n} {g:.1f} [{e}]" for n, g, e in zip(names, x, exp)) +
                     f"%; interactions ordered: {a}; classical ordered: {b}; outside tolerance: {', '.join(out) or 'none'}" + ("" if nm == "subsampled" else " (variant)"))
        if nm == "subsampled":
            outs.append(verdict(a and b, a or b))
        v[how, nm] = r["parts"]
    return (R if R in outs else P if P in outs else N), lines, v
E
cat > $TMPDIR/w/c.py <<'E'
from ld import *
import claims_more as Q
M=ms()
for cid,f in (('fig3bg-serial-position',Q.position),('fig3bg-first-item-reactivation',Q.reactivation),('figs3-last-item-incomplete-trials',Q.incomplete)): go(M,cid,f,n_jobs=2)
go(M,'fig3bg-serial-position',Q.position,all_trials=True,long_window=True,n_jobs=2)
s=lg.seed_of('participation-ratio'); D={m.name:Q.position_decoder(m,s,2) for m in M}
go(M,'participation-ratio',Q.participation,dec=D,reading_a=False)
t=time.time(); m=M[0]; Q._pr_a_session(m,0,10,20,D['A11'][4],1); print('pr_a one session',time.time()-t)
E
cat > $TMPDIR/w/d.py <<'E'
from ld import *
import claims_more as Q, pandas as pd
t=time.time(); u=Q.load_units(); print(time.time()-t,[(x['date'],x['resp'].shape,x['trials'].test.sum(),x['channels']) for x in u])
pickle.dump(u,open('su.pkl','wb'))
import statsmodels.api as sm; from statsmodels.formula.api import ols
x=u[0]; q=x['trials'][x['trials'].test]; y=x['resp'][x['trials'].test.to_numpy()]
d=pd.DataFrame(dict(r=y[:,2],S=q.StimID,L=q.local,G=q.glob)); a=sm.stats.anova_lm(ols('r~C(S)+C(L)+C(G)+C(L):C(G)+C(S):C(L)+C(S):C(G)',d).fit(),typ=2); print(a['PR(>F)'].values[:6]); print(Q.anova2(y,q.StimID.to_numpy(),q.local.to_numpy(),q['glob'].to_numpy())[2])
go(u,'fig2d-selectivity-types',Q.types); go(u,'fig2-selectivity-variables',Q.variables)
E
cat > $TMPDIR/w/e.py <<'E'
import sys,time; sys.path.insert(0,'entries/bellet-2021')
import control as c, numpy as np, pandas as pd
t=pd.read_pickle('ctl.pkl'); Z=c.normalise(np.load('ctl.npy')).astype(np.float32)
s1=np.round(t.soa,1)==.6; pool=((t['item']==3)&s1&t.repeats.isin([2,3])).to_numpy(); print('pool',pool.sum(),t.stim[pool].nunique(), t.stim[((t['item']==3)&s1).to_numpy()].nunique())
a=t.alt.to_numpy(); prev=np.r_[1,a[:-1]]; pool2=(((t['item']==1)|((t['item']==2)&(prev==1)))&s1).to_numpy(); print('pool2',pool2.sum(),t.stim[pool2].nunique())
rng=np.random.default_rng(0)
for nm,p,ic in (('dev',pool,False),('chg',pool2,True)):
    i=np.flatnonzero(p); k=[i[a[i]==v] for v in (0,1)]; n=min(map(len,k)); tr=np.concatenate([rng.permutation(x)[:n] for x in k]); q=time.time(); c._fold(Z,tr,a[tr],np.arange(10),ic); print(nm,len(tr),'one fold s',time.time()-q)
E
. $TMPDIR/v/bin/activate; cd $TMPDIR/w; export OMP_NUM_THREADS=1 PYTHONWARNINGS=ignore; (python c.py >cc.out 2>&1 & python d.py >d.out 2>&1 & timeout 300 python e.py >e.out 2>&1; wait); cat d.out e.out cc.out; date -u
```

```
<persisted-output>
Output too large (55.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/a16fc4d6-1fbf-49d4-81bc-2e673b432332/tool-results/b49n4ov5t.txt

Preview (first 2KB):
7.22953462600708 [(np.str_('20200226'), (935, 13), np.int64(735), [np.int64(10), np.int64(11), np.int64(23), np.int64(24), np.int64(30), np.int64(30), np.int64(52), np.int64(55), np.int64(56), np.int64(57), np.int64(58), np.int64(64), np.int64(72)]), (np.str_('20200228'), (1129, 12), np.int64(929), [np.int64(11), np.int64(20), np.int64(23), np.int64(24), np.int64(24), np.int64(54), np.int64(55), np.int64(56), np.int64(57), np.int64(72), np.int64(75), np.int64(77)]), (np.str_('20200305'), (897, 12), np.int64(697), [np.int64(11), np.int64(12), np.int64(13), np.int64(20), np.int64(23), np.int64(55), np.int64(58), np.int64(59), np.int64(61), np.int64(64), np.int64(72), np.int64(86)]), (np.str_('20200306'), (900, 13), np.int64(700), [np.int64(9), np.int64(11), np.int64(12), np.int64(13), np.int64(17), np.int64(17), np.int64(20), np.int64(23), np.int64(38), np.int64(55), np.int64(57), np.int64(58), np.int64(59)]), (np.str_('20200311'), (848, 14), np.int64(648), [np.int64(11), np.int64(11), np.int64(12), np.int64(13), np.int64(17), np.int64(17), np.int64(20), np.int64(23), np.int64(24), np.int64(56), np.int64(56), np.int64(57), np.int64(58), np.int64(58)]), (np.str_('20200312'), (1026, 15), np.int64(776), [np.int64(11), np.int64(11), np.int64(13), np.int64(13), np.int64(17), np.int64(17), np.int64(20), np.int64(23), np.int64(24), np.int64(56), np.int64(57), np.int64(58), np.int64(61), np.int64(61), np.int64(64)])]
Traceback (most recent call last):
  File "/tmp/claude-1001/v/lib/python3.13/site-packages/patsy/compat.py", line 40, in call_and_wrap_exc
    return f(*args, **kwargs)
  File "/tmp/claude-1001/v/lib/python3.13/site-packages/patsy/eval.py", line 179, in eval
    return eval(code, {}, VarLookupDict([inner_namespace] + self._namespaces
[... 9 more lines not kept]
```

**Agent**

A name clash in my dev script (`C` is both my module and patsy's category function); fixing that. Checking the other two outputs.

**Agent calls Bash**

```bash
cd $TMPDIR/w; . ../v/bin/activate; export OMP_NUM_THREADS=1 PYTHONWARNINGS=ignore; sed -i '2a del globals()["C"]' d.py; sed -i 's/u=Q.load_units()/u=pickle.load(open("su.pkl","rb")) if os.path.exists("su.pkl") else Q.load_units()/' d.py; python d.py 2>&1 | cut -c1-900 | grep -v "np.str_"; cat e.out; cut -c1-1500 cc.out | grep -v "^  File\|^    "| tail -60
```

```
[0.00188683 0.12408214 0.62553803 0.09109694 0.12835964 0.29444095]
[0.00188683 0.12408214 0.62553803 0.09109694 0.12835964 0.29444095]
## fig2d-selectivity-types {} partially_reproduced 1.4 s
  BH, subsampled: 70 neurons ([11, 11, 10, 12, 13, 13] per session); non-linear mixed 52.5, linear mixed 10.4, classical 28.6, not selective 8.5%; 0 of 4 within tolerance
  BH, all test trials: 70 neurons ([11, 11, 10, 12, 13, 13] per session); non-linear mixed 83.1, linear mixed 12.7, classical 4.2, not selective 0.0%; 0 of 4 within tolerance (variant)
  Holm-Sidak, subsampled: 70 neurons ([11, 11, 10, 12, 13, 13] per session); non-linear mixed 25.3, linear mixed 5.6, classical 36.8, not selective 32.4%; 2 of 4 within tolerance
  Holm-Sidak, all test trials: 70 neurons ([11, 11, 10, 12, 13, 13] per session); non-linear mixed 62.0, linear mixed 19.4, classical 14.1, not selective 4.4%; 0 of 4 within tolerance (variant)
## fig2-selectivity-variables {} reproduced 1.4 s
  BH, subsampled: stimulus x local 42.4 [27], local x global 11.8 [8], stimulus x global 12.0 [3], stimulus alone 13.9 [13], local alone 13.3 [19], global alone 1.5 [2]%; interactions ordered: True; classical ordered: True; outside tolerance: stimulus x local, local x global, stimulus x global, local alone
  BH, all test trials: stimulus x local 74.9 [27], local x global 25.6 [8], stimulus x global 31.9 [3], stimulus alone 2.8 [13], local alone 0.0 [19], global alone 1.4 [2]%; interactions ordered: True; classical ordered: False; outside tolerance: stimulus x local, local x global, stimulus x global, stimulus alone, local alone (variant)
  Holm-Sidak, subsampled: stimulus x local 25.1 [27], local x global 4.7 [8], stimulus x global 3.2 [3], stimulus alone 16.3 [13], local alone 17.5 [19], global alone 1.5 [2]%; interactions ordered: True; classical ordered: True; outside tolerance: local x global, stimulus alone
  Holm-Sidak, all test trials: stimulus x local 53.4 [27], local x global 11.8 [8], stimulus x global 
[... 65 more lines not kept]
```

**Agent**

My ANOVA matches statsmodels to all printed digits. The control decoders cost about 45 to 55 s per seed, so 5 seeds take about 8 minutes, well within limits. Viewing the position results.

**Agent calls Bash**

```bash
cd $TMPDIR/w; grep -E "^##|^  (A11|H07|\(|  )|within" cc.out | grep -v "^    [a-z^]" | cut -c1-700; grep -m3 -i "error\|warn" cc.out; date -u
```

```
<persisted-output>
Output too large (50.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/a16fc4d6-1fbf-49d4-81bc-2e673b432332/tool-results/bwhxr6qwv.txt

Preview (first 2KB):
## fig3bg-serial-position {'n_jobs': 2} reproduced 4.6 s
  A11 xx trials: probability of the shown position, items 1 to 4: 0.697 (0.64 to 0.76), 0.407 (0.37 to 0.44), 0.344 (0.30 to 0.37), 0.514 (0.47 to 0.54)
  A11 xY trials: probability of the shown position, items 1 to 4: 0.701 (0.66 to 0.74), 0.392 (0.35 to 0.43), 0.333 (0.30 to 0.36), 0.369 (0.24 to 0.51)
  H07 xx trials: probability of the shown position, items 1 to 4: 0.642 (0.60 to 0.67), 0.319 (0.28 to 0.35), 0.299 (0.26 to 0.36), 0.428 (0.27 to 0.53)
  H07 xY trials: probability of the shown position, items 1 to 4: 0.665 (0.64 to 0.70), 0.320 (0.27 to 0.35), 0.295 (0.25 to 0.35), 0.358 (0.13 to 0.59)
## fig3bg-first-item-reactivation {'n_jobs': 2} reproduced 3.8 s
  A11 (a) 0 to 300 ms: probability of position 1 0.390 on xY, 0.096 on xx, difference +0.295, positive in 6 of 6 sessions, t 6.32, p 0.0015
  A11 (b) 100 to 400 ms: probability of position 1 0.422 on xY, 0.083 on xx, difference +0.339, positive in 6 of 6 sessions, t 6.83, p 0.001
  H07 (a) 0 to 300 ms: probability of position 1 0.349 on xY, 0.121 on xx, difference +0.227, positive in 10 of 10 sessions, t 9.90, p 3.9e-06
  H07 (b) 100 to 400 ms: probability of position 1 0.413 on xY, 0.173 on xx, difference +0.240, positive in 10 of 10 sessions, t 8.58, p 1.3e-05
## figs3-last-item-incomplete-trials {'n_jobs': 2} reproduced 8.5 s
  A11 (a) 0 to 600 ms after the last shown onset, probability of position 4, aborted against completed: item 1 (n 1735) 0.188 against 0.079, higher in 6 of 6 sessions; item 2 (n 1346) 0.266 against 0.158, higher in 6 of 6 sessions; item 3 (n 1057) 0.379 against 0.280, higher in 6 of 6 sessions
  A11 (b) 300 to 900 ms after the last shown onset, probability of position 4, aborted against compl
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/f.py <<'E'
from ld import *
import pandas as pd
n=sys.argv[1]
mk=pickle.load(open(f"{n}.mk",'rb'))
s=mk.trials.sess.to_numpy()
for k in np.unique(s):
    c=mk.counts[s==k]; x=c.transpose(1,0,2).reshape(96,-1).astype(np.float32); act=x.std(1)>0
    r=np.corrcoef(x[act]); np.fill_diagonal(r,0); i=np.flatnonzero(act)
    top=np.sort(r[np.triu_indices(len(r),1)])[::-1]; a,b=np.unravel_index(r.argmax(),r.shape)
    tot=x.sum(0); print(n,mk.dates[k],'silent ch',list(np.flatnonzero(~act)),'corr max',top[:4].round(3),(i[a],i[b]),'n>0.3',(top>.3).sum(),'rate',round(float(x.mean()/.005),1),'maxsync',int((x>0).sum(0).max()))
d=mk.trials; row=mk.rows
print('reward delay',np.nanpercentile(d.RewardOn-d.StimOn,[0,1,50,99,100]).round(3),'nan',d.RewardOn.isna().mean())
if n=='H07' or 1:
    df=lg.read_table(f"{n}_stims_spikes_dataframe.pkl"); 
    import hashlib
    for dt in mk.dates:
        g=np.flatnonzero((row.date.astype(str)==dt).to_numpy()&(row.ItemID==0).to_numpy())[:400]
        P=[df.PPC_MU.iloc[i] for i in g]; F=[df.PFC_MU.iloc[i] for i in g]
        f=lambda R:[np.concatenate([np.frombuffer(r[c]) if isinstance(r[c],bytes) else np.asarray(r[c]).ravel() for r in R]) for c in range(96)]
        p,q=f(P),f(F); h=lambda a:{hashlib.md5(z.tobytes()).hexdigest() for z in a if len(z)}
        al=np.concatenate(p); alq=np.concatenate(q)
        rt=lambda z,a,b:((z>=a)&(z<b)).sum()/(b-a)/len(g)/96
        print(dt,'PPC spikes',len(al),'active ch',sum(len(z)>0 for z in p),'shared trains with PFC',len(h(p)&h(q)),'PPC rate pre/post',[round(rt(al,a,b),1) for a,b in((-.3,0),(.05,.2),(.2,.35))],'PFC',[round(rt(alq,a,b),1) for a,b in((-.3,0),(.05,.2),(.2,.35))])
E
cd $TMPDIR/w; . ../v/bin/activate; export PYTHONWARNINGS=ignore OMP_NUM_THREADS=1; python f.py H07 >fh.out 2>&1 & cd $TMPDIR/w; . ../v/bin/activate; PYTHONWARNINGS=ignore python f.py A11 >fa.out 2>&1; wait; cat fh.out fa.out; grep -c . cc.out; sort cc.out | cut -c1-120| uniq -c | sort -rn | head -5; date -u
```

```
H07 20191120 silent ch [] corr max [0.597 0.461 0.419 0.309] (np.int64(18), np.int64(53)) n>0.3 4 rate 2.5 maxsync 24
H07 20191122 silent ch [] corr max [0.514 0.424 0.423 0.344] (np.int64(18), np.int64(53)) n>0.3 5 rate 2.1 maxsync 18
H07 20191127 silent ch [] corr max [0.515 0.314 0.312 0.296] (np.int64(18), np.int64(53)) n>0.3 3 rate 2.3 maxsync 10
H07 20191128 silent ch [] corr max [0.836 0.805 0.676 0.665] (np.int64(79), np.int64(80)) n>0.3 19 rate 2.4 maxsync 17
H07 20191129 silent ch [] corr max [0.819 0.817 0.792 0.605] (np.int64(20), np.int64(24)) n>0.3 12 rate 2.0 maxsync 16
H07 20200624 silent ch [] corr max [0.832 0.567 0.535 0.534] (np.int64(22), np.int64(24)) n>0.3 10 rate 3.4 maxsync 23
H07 20200625 silent ch [] corr max [0.819 0.74  0.722 0.428] (np.int64(57), np.int64(94)) n>0.3 4 rate 3.8 maxsync 15
H07 20200626 silent ch [] corr max [0.931 0.503 0.473 0.381] (np.int64(22), np.int64(24)) n>0.3 6 rate 2.9 maxsync 20
H07 20200701 silent ch [] corr max [0.27  0.26  0.25  0.227] (np.int64(18), np.int64(53)) n>0.3 0 rate 1.8 maxsync 21
H07 20200702 silent ch [] corr max [0.486 0.415 0.276 0.251] (np.int64(10), np.int64(12)) n>0.3 2 rate 1.8 maxsync 36
reward delay [0.346 0.359 0.39  0.587 0.593] nan 0.13781567019210014
20191120 PPC spikes 441046 active ch 96 shared trains with PFC 0 PPC rate pre/post [np.float64(5.6), np.float64(5.6), np.float64(5.7)] PFC [np.float64(2.5), np.float64(2.9), np.float64(2.9)]
20191122 PPC spikes 383607 active ch 96 shared trains with PFC 0 PPC rate pre/post [np.float64(4.8), np.float64(4.8), np.float64(5.0)] PFC [np.float64(2.1), np.float64(2.6), np.float64(2.1)]
20191127 PPC spikes 229818 active ch 96 shared trains with PFC 0 PPC rate pre/post [np.float64(2.9), np.float64(2.9), np.float64(3.0)] PFC [np.float64(2.2), np.float64(2.3), np.float64(2.3)]
20191128 PPC spikes 212367 active ch 96 shared trains with PFC 0 PPC rate pre/post [np.float64(2.6), np.float64(2.7), np.float64(2.8)] PFC [np.float64(2.5), np.float64(3.3), n
[... 27 more lines not kept]
```

**Agent calls Skill**

```json
{
 "skill": "dataviz"
}
```

```
Launching skill: dataviz
```

## Prompt

Base directory for this skill: /tmp/claude-1001/bundled-skills/2.1.354/8f0b4d259af5d745fa3f67c526105fe5/dataviz

# Data Visualization

A chart is **read by people and executed by you**. This skill turns "make it look
good" into a procedure with checks, so the result is right by construction rather
than by taste.

**The method here is design-system-agnostic.** Nothing in the procedure, the form
heuristic, the six checks, or the mark specs is specific to one product. A design
system supplies a small set of *parameters* (its ramps, a categorical order, a
diverging pair, a status palette, a texture, its surfaces, its filter components);
the method consumes them unchanged. A **validated default palette** is the
reference instance, fully specified in `references/palette.md`. To target your
brand, read that file's structure and substitute its values - touch nothing else.

> The single most important habit: **the color part is computable, so compute it.**
> Never eyeball whether a palette is colorblind-safe - run `scripts/validate_palette.js`.

## The procedure - do these in order

Color comes LAST. Most bad charts pick colors first. In a `show_widget` widget, the chart
module of its `read_me` wins: no validator or table view there.

1. **Pick the form.** What is the data's job - magnitude, identity, polarity, a
   single headline, change-over-time? The job picks the chart type, and sometimes
   the answer is *not a chart* (a stat tile or hero number). -> `references/choosing-a-form.md`
2. **Assign color by the job it does.** Categorical (identity), sequential
   (magnitude), diverging (polarity), or status (state) - each has one rule.
   Assign categorical hues in fixed order, never cycled. -> `references/color-formula.md`
3. **VALIDATE the palette - run the script, don't reason about Delta E.**
   `node scripts/validate_palette.js "<hex,hex,...>" --mode light` (relative to
   this skill's base directory - or load it as `<script type="module">` in the
   chart's own page, where it reads
   `data-palette` off `<body>` and logs a `console.table` report). It returns
   pass/fail on the lightness band, chroma floor, adjacent-pair CVD separation,
   the normal-vision floor, and contrast. Fix anything that FAILs before continuing. Re-run for
   `--mode dark --surface <its surface>`; a static image needs only the run for its own
   background. The
   default slots, in order from the first, are already validated on the default surfaces (at
   most three for scatter, bubble, map or small multiples): `references/palette.md` has the
   results and the relief rule.
4. **Apply mark specs & spacers.** Thin marks, 4px rounded data-ends anchored to
   the baseline, 2px lines, >=8px markers, a 2px surface gap between fills (stacked
   segments and adjacent bars alike) and a 2px surface ring on overlapping marks,
   selective direct labels. -> `references/marks-and-anatomy.md`
5. **Add the hover layer - by default.** An HTML/SVG chart *is* interactive; ship
   a crosshair+tooltip on line/area and a per-mark hover tooltip on bar/dot/cell.
   Only a bare stat tile with no plot, or a static image (PNG, PDF, print), skips it.
   Hit targets bigger than the mark; filters in one row above the charts. -> `references/interaction.md`
6. **Final accessibility pass.** For >= 2 series a legend is present and <= 4
   are also direct-labeled (no legend for one series, or for lines or areas all named
   at ends that sit well apart), so identity is never color-alone; a table view exists; dark mode is **selected** - its own
   steps from the same ramps, validated against the dark surface, not an automatic
   flip; texture is available for the CVD/print/forced-colors case. In a static image,
   the axis and direct labels stand in for the table view, and one mode is enough.
   One exception to direct name labels: the tall segmented bar (*Figures* in `references/marks-and-anatomy.md`).
7. **Render it and look at it.** The validator checks color, not layout - open or
   screenshot the output and eyeball it for label collisions, geometry, and overflow
   before calling it done.

Then check the result against **`references/anti-patterns.md`** - it is the catalog
of what goes wrong. If your chart matches an entry, it's wrong.

## Non-negotiables (true in every design system)

- **Assign categorical hues in fixed order, never cycled.** A 9th series is never a
  generated hue - it folds into "Other," small multiples, or composite encoding.
- **One axis.** Never a dual-axis chart (two y-scales). Two measures of different
  scale -> two charts, small multiples, or indexed to a common base. *(This is the
  #1 chart mistake - see anti-patterns.)*
- **Color follows the entity, never its rank.** A filter that changes the series
  count must not repaint the survivors.
- **Sequential = one hue, light->dark. Diverging = two hues + a neutral gray
  midpoint.** Never a rainbow; never a hue at the diverging midpoint.
- **Run the validator before shipping any categorical palette** that step 3 doesn't call
  validated. CVD Delta E >= 8 is the
  target (OKLab ×100); 6-8 is a floor that is legal ONLY with secondary encoding. A
  normal-vision floor below 15 is a hard FAIL - full-color readers can't tell the
  pair apart; re-step it on the adjacent pairlist (secondary encoding does not excuse
  this one); under `--pairs all` cut series or facet instead - see check 4. A contrast WARN
  obligates visible labels or a table view - it is not dismissable.
- **Thin marks; a legend for >= 2 series (none for one, or for lines or areas all named
  at well-apart ends), with selective direct labels (never a number on every point);
  recessive grid/axes.**
  One exception, legend kept: the tall segmented bar (*Figures* in `references/marks-and-anatomy.md`).
- **Text wears text tokens, never the series color** - values, labels, and legends
  stay in the system's text inks; a colored mark beside them carries identity.
- **Status colors are reserved** (good/warning/serious/critical) and never reused
  for "series 4"; they ship with an icon + label, never color alone.
- **Plot the data you have.** Summary numbers (mean, SD, n, r, a few known points)
  support a summary form; if you simulate points, bins or gaps to fit them, the
  figure itself says "simulated" - a note in chat or a comment does not travel with it.

## Plugging in a design system

The method is invariant; only these parameters change per system. The reference
instance - every value filled in - is `references/palette.md`.

| Parameter | What the system provides |
|---|---|
| **Ramps** | the hue scales (named steps) the palette draws from |
| **Categorical theme** | the fixed hue order (a named theme); default + alternates |
| **Sequential hue** | the default single hue for magnitude |
| **Diverging pair** | two warm/cool poles + a neutral midpoint |
| **Status palette** | good / warning / serious / critical - steps distinct from categorical, except that dark-mode good is the series green |
| **Texture fill** | one directional hand-drawn fill, used at 45° / 135° |
| **Surfaces** | light & dark chart-surface colors (the validator needs these) |
| **Filter controls** | date-range & dimension controls (behavioral spec in `interaction.md`) |

To onboard a new system: fill those rows, feed its ramps to the validator, and let
it snap each slot to the nearest passing step. Structure and rules stay as written.

## Reference files

| File | What it answers |
|------|-----------------|
| `references/choosing-a-form.md` | Which chart type / is it even a chart? |
| `references/color-formula.md` | The four jobs, the six checks, snap-to-passing |
| `references/marks-and-anatomy.md` | Mark specs, spacers, labels, figures, hero number |
| `references/interaction.md` | Tooltips & hover, filters & time ranges |
| `references/components.md` | The pieces a chart is made of - build each in plain HTML |
| `references/anti-patterns.md` | **What goes wrong - check every chart against this** |
| `references/palette.md` | **The reference palette instance** - every parameter, filled in; swap for your brand's |
| `scripts/validate_palette.js` | Runnable six-checks validator (run it; don't eyeball) |

**Agent calls Bash**

```bash
cd entries/bellet-2021; python3 - <<'E'
s=open('control.py').read()
s=s.replace('''def decoder(t, Z, pool, y, rng, intercept, n_jobs=4):
    """Leaves out one image of the training pool at a time (all its presentations), balances the two
    classes among the rest, and applies the classifier to the left-out image. Images outside the
    pool are predicted by the first classifier (code). Returns probabilities, coefficients, folds."""
    stim = t.stim.to_numpy()
    images = np.unique(stim[pool])
''','''def decoder(t, Z, pool, y, rng, intercept, images, n_jobs=4):
    """Leaves out one of images at a time (all its presentations), balances the two classes among the
    rest of the training pool, and applies the classifier to the left-out image. All other images are
    predicted by the first classifier (code). Returns probabilities, coefficients, training size."""
    stim = t.stim.to_numpy()
''')
s+='''

# ---------------------------------------------------------------- the two decoders
def masks(t):
    """Trials of each kind. Training uses intervals that round to 0.6 s at one decimal and the
    contrasts at the last item those that do at two decimals (code)."""
    a, item, rep = t.alt.to_numpy(), t["item"].to_numpy(), t.repeats.to_numpy()
    s1, s2 = np.round(t.soa.to_numpy(), 1) == SOA, np.round(t.soa.to_numpy(), 2) == SOA
    prev = np.r_[1, a[:-1]]
    return dict(last=(item == 3) & s1, dev_pool=(item == 3) & s1 & np.isin(rep, (2, 3)),
                chg_pool=((item == 1) | ((item == 2) & (prev == 1))) & s1,
                **{n: (item == 3) & s2 & (rep == k) for n, k in (("XXXX", 3), ("XXXY", 2), ("XYYZ", 1), ("WXYZ", 0))})


def deviance_decoder(t, Z, seed):
    """XXXY against XXXX at the last item, no intercept (O6 and code)."""
    k = masks(t)
    return decoder(t, Z, k["dev_pool"], t.alt.to_numpy(), np.random.default_rng(seed), False, np.unique(t.stim[k["last"]]))


def change_decoder(t, Z, seed):
    """Change against repeat at the second item, and at the third after a change; with intercept (code)."""
    k = masks(t)
    return decoder(t, Z, k["chg_pool"], t.alt.to_numpy(), np.random.default_rng(seed), True, np.unique(t.stim[k["chg_pool"]]))


def contrast(P, pos, neg, rng, thr=3.0, alpha=0.01):
    i = np.flatnonzero(pos | neg)
    a, s = auroc(pos[i].astype(float), P[i], rng)
    return Curve(TIME, a[None], s[None], thr, alpha)


def line(name, c, n=None):
    a, x = c.peak(0, 0.6)
    return f"  {name}: significant above 0.5 {fmt(c.spans(0))} s, below 0.5 {fmt(c.spans(0, below=True))} s; peak {a:.3f} at {x:.2f} s" + (f" (n {n[0]} and {n[1]})" if n else "")


def three_contrasts(t, P, seed, thr=3.0):
    k, a, rng = masks(t), t.alt.to_numpy(), np.random.default_rng(seed)
    pairs = {"XXXY against XXXX": (k["XXXY"], k["XXXX"]), "WXYZ against XXXX": (k["WXYZ"], k["XXXX"]),
             "XY against XX": (k["chg_pool"] & (a == 1), k["chg_pool"] & (a == 0))}
    c = {n: contrast(P, p, q, rng, thr) for n, (p, q) in pairs.items()}
    hit = [bool(x.spans(0)) for x in c.values()]
    return (R if all(hit) else PART if any(hit) else N), [line(n, x, [int(q.sum()) for q in pairs[n]]) for n, x in c.items()], [x.peak(0, 0.6)[0] for x in c.values()]


def against_new(t, P, seed, thr=3.0):
    k = masks(t)
    c = contrast(P, k["XXXY"], k["WXYZ"], np.random.default_rng(seed), thr)
    return (R if c.spans(0) else N), [line("XXXY against WXYZ", c, (int(k["XXXY"].sum()), int(k["WXYZ"].sum())))], [c.peak(0, 0.6)[0]], c


def change_claim(t, P, seed, thr=3.0):
    o, l, v = three_contrasts(t, P, seed, thr)
    o2, l2, v2, _ = against_new(t, P, seed + 1, thr)
    dev = "none" not in l[0].split(" s,")[0]
    return (R if dev and o2 == R else PART if dev else N), l + l2, v + v2


def declines(t, P):
    """Response to each position of WXYZ trials, 0 to 0.6 s from its onset."""
    last = np.flatnonzero(masks(t)["WXYZ"])
    w = (START >= -1e-9) & (TIME <= 0.6 + 1e-9)
    lines, out, vals = [], [], []
    x = np.stack([P[last - 3 + j][:, w] for j in range(4)], 1)  # trials x positions x windows
    for rd, v in (("(a) mean", x.mean((0, 2))), ("(b) peak", x.mean(0).max(1))):
        above, falls = (v > 0.5).all(), (np.diff(v) < 0).all()
        out.append(R if above and falls else PART if above and v[3] < v[0] else N)
        lines.append(f"  {rd} probability at positions 1 to 4: " + ", ".join(f"{q:.3f}" for q in v) + f"; all above 0.5: {above}; falls at every step: {falls} (n {len(last)})")
        vals += list(v)
    return (R if R in out else PART if PART in out else N), lines, vals, x


def diverse(t, rates, coef, curve):
    """Five lowest and five highest channels on the axis: rate to XXXY against XXXX."""
    b = np.flatnonzero(curve.above & (curve.time > 0))[:13]
    if not len(b):
        return N, ["  no significant bins to average over"], []
    order, k = np.argsort(coef[:, :, b].mean((0, 2))), masks(t)
    x, y = (rates[k[n]][:, :, b].mean(2) for n in ("XXXY", "XXXX"))
    lines, ok, d = [f"  bins {curve.time[b[0]]:.2f} to {curve.time[b[-1]]:.2f} s ({len(b)})"], [], []
    for nm, ch, sg in (("lowest", order[:5], -1), ("highest", order[::-1][:5], 1)):
        r = ttest_ind(x[:, ch], y[:, ch])
        hit = (sg * r.statistic > 0) & (r.pvalue < 0.01)
        ok.append(hit.any())
        d += list((x[:, ch] - y[:, ch]).mean(0))
        lines += [f"  {nm}: channel {c} (from 0) XXXY {x[:, c].mean():.1f}, XXXX {y[:, c].mean():.1f} spikes/s, t {s:+.2f}, p {p:.2g}" for c, s, p in zip(ch, r.statistic, r.pvalue)]
    r = ttest_ind(x, y)
    lines.append(f"  all {x.shape[1]} channels at p < 0.01: {((r.pvalue < 0.01) & (r.statistic > 0)).sum()} fire more and {((r.pvalue < 0.01) & (r.statistic < 0)).sum()} less to XXXY")
    return (R if all(ok) else N), lines, d
'''
s=s.replace('''from joblib import Parallel, delayed
from sklearn''','''from joblib import Parallel, delayed
from scipy.stats import ttest_ind
from sklearn''').replace('''LogisticRegression

URL''','''LogisticRegression

from localglobal import Curve, auroc, fmt

R, PART, N = "reproduced", "partially_reproduced", "not_reproduced"
URL''')
open('control.py','w').write(s)
s=open('claims_mua.py').read()
a=s.index('def informative('); b=s.index('# ---------------------------------------------------------------- interactions (Figure S5C,D)')
s=s[:a]+'''def informative(ms, seed):
    """figs2: rank of the named channels by absolute coefficient. The criterion's readings (a), the
    peak bin of the variable, and (b), 0 to 1.4 s, on unit axes after the last onset. Its words leave
    open whether the absolute value is taken before averaging over folds and sessions or after; both
    are run. The stimulus axis from before the last onset, which has no bins, is a variant."""
    want = {"A11": {"global": 10, "local": 11, "stimulus": 33}, "H07": {"global": 54, "local": 19, "stimulus": 54}}
    score, pre = {}, {}
    for m in ms:
        rng = np.random.default_rng(seed)
        ax = m.axes_after(rng)
        co = np.array([lg.unit(c, 2) for c, _ in ax])  # sessions, folds, variables, channels, bins
        w = m.t_last > 1e-6
        for v, (nm, y) in enumerate((("local", m.local), ("global", m.glob), ("stimulus", m.final))):
            b = np.argmin(abs(m.t_last - m.curve(m.held_out(ax, v, m.last, False), y, rng).peak(0, 1.4)[1]))
            for rd, x in (("a", co[:, :, v][..., [b]]), ("b", co[:, :, v][..., w])):
                score[m.name, nm, rd, "abs first"] = np.abs(x).mean((0, 1, 3))
                score[m.name, nm, rd, "mean first"] = np.abs(x.mean((0, 1))).mean(1)
        c = np.array([lg.unit(c[:, 1], 1) for c, _ in m.axes_before(rng)])
        pre[m.name] = {"abs first": np.abs(c).mean((0, 1)), "mean first": np.abs(c.mean((0, 1)))}
    place = lambda x, ch: int((x > x[ch]).sum()) + 1
    lines, best = [], []
    for rd in "ab":
        for how in ("abs first", "mean first"):
            for base in (0, 1):
                rk = {(n, v): place(score[n, v, rd, how], want[n][v] - base) for n in want for v in want[n]}
                k = sum(x == 1 for x in rk.values())
                best.append(verdict(k == 6, k >= 3))
                lines.append(f"  ({rd}) {how}, numbered from {base}: {k} of 6 first; ranks " + ", ".join(f"{n} {v} {want[n][v]}: {x}" for (n, v), x in rk.items()))
    for how in ("abs first", "mean first"):
        lines.append(f"  variant, stimulus axis from before the last onset, {how}, from 0: " + ", ".join(f"{n} {want[n]['stimulus']}: rank {place(pre[n][how], want[n]['stimulus'])}, top {np.argsort(-pre[n][how])[:3].tolist()}" for n in want))
    return (R if R in best else P if P in best else N), lines, None


'''+s[b:]
open('claims_mua.py','w').write(s)
E
cat > $TMPDIR/w/g.py <<'E'
from ld import *
del globals()['C']
import control as c, pandas as pd
t=pd.read_pickle('ctl.pkl'); r=np.load('ctl.npy'); Z=c.normalise(r).astype(np.float32)
q=time.time(); P,co,n=c.deviance_decoder(t,Z,lg.seed_of('fig6b-deviance-decoder')); print('dev',n,co.shape,time.time()-q,flush=True)
for thr in (3.,1.96):
    o,l,v=c.three_contrasts(t,P,1,thr); print('6b',thr,o,*l,sep='\n'); o,l,v,cu=c.against_new(t,P,lg.seed_of('fig6c-deviance-not-adaptation'),thr); print('6c',o,*l,sep='\n')
    o,l,v=c.diverse(t,r,co,cu); print('6d',o,*l,sep='\n')
o,l,v,x=c.declines(t,P); print('6a',o,*l,sep='\n',flush=True)
q=time.time(); P2,co2,n=c.change_decoder(t,Z,lg.seed_of('figs6-change-decoder')); print('chg',n,co2.shape,time.time()-q)
o,l,v=c.change_claim(t,P2,lg.seed_of('figs6-change-decoder')); print('s6',o,*l,sep='\n')
E
cat > $TMPDIR/w/h.py <<'E'
from ld import *
M=ms(); go(M,'figs2-informative-channels',C.informative)
E
cd $TMPDIR/w; . ../v/bin/activate; export OMP_NUM_THREADS=1 PYTHONWARNINGS=ignore; python h.py; python g.py; date -u
```

```
## figs2-informative-channels {} not_reproduced 1.1 s
  (a) abs first, numbered from 0: 2 of 6 first; ranks A11 global 10: 3, A11 local 11: 1, A11 stimulus 33: 15, H07 global 54: 5, H07 local 19: 1, H07 stimulus 54: 2
  (a) abs first, numbered from 1: 0 of 6 first; ranks A11 global 10: 26, A11 local 11: 2, A11 stimulus 33: 37, H07 global 54: 9, H07 local 19: 21, H07 stimulus 54: 16
  (a) mean first, numbered from 0: 2 of 6 first; ranks A11 global 10: 3, A11 local 11: 1, A11 stimulus 33: 2, H07 global 54: 6, H07 local 19: 1, H07 stimulus 54: 3
  (a) mean first, numbered from 1: 0 of 6 first; ranks A11 global 10: 72, A11 local 11: 2, A11 stimulus 33: 32, H07 global 54: 8, H07 local 19: 32, H07 stimulus 54: 10
  (b) abs first, numbered from 0: 1 of 6 first; ranks A11 global 10: 3, A11 local 11: 4, A11 stimulus 33: 45, H07 global 54: 1, H07 local 19: 8, H07 stimulus 54: 6
  (b) abs first, numbered from 1: 0 of 6 first; ranks A11 global 10: 38, A11 local 11: 12, A11 stimulus 33: 37, H07 global 54: 17, H07 local 19: 27, H07 stimulus 54: 25
  (b) mean first, numbered from 0: 0 of 6 first; ranks A11 global 10: 4, A11 local 11: 6, A11 stimulus 33: 17, H07 global 54: 4, H07 local 19: 3, H07 stimulus 54: 3
  (b) mean first, numbered from 1: 0 of 6 first; ranks A11 global 10: 47, A11 local 11: 23, A11 stimulus 33: 51, H07 global 54: 21, H07 local 19: 37, H07 stimulus 54: 15
  variant, stimulus axis from before the last onset, abs first, from 0: A11 33: rank 36, top [63, 70, 16], H07 54: rank 2, top [22, 54, 21]
  variant, stimulus axis from before the last onset, mean first, from 0: A11 33: rank 70, top [70, 63, 12], H07 54: rank 5, top [68, 21, 83]
dev 860 (757, 96, 65) 79.31721234321594
6b
3.0
reproduced
  XXXY against XXXX: significant above 0.5 0.110 to 0.560 s, below 0.5 none s; peak 0.751 at 0.26 s (n 431 and 431)
  WXYZ against XXXX: significant above 0.5 0.110 to 0.530 s, below 0.5 none s; peak 0.684 at 0.24 s (n 418 and 431)
  XY against XX: significant above 0.5 0.060
[... 53 more lines not kept]
```

**Agent**

Every control claim holds under its own seed. Now I'll check the notebook conventions and tool rules, then build both notebooks.

**Agent calls Bash**

```bash
python3 - <<'E'
import json
n=json.load(open('entries/fouke-2025/reproduce_fouke_2025.ipynb'))
print(n['metadata'])
for c in n['cells'][:7]+n['cells'][-2:]: print('=====',c['cell_type'],c['metadata'],'\n',''.join(c['source'])[:1800])
E
wc -l tools/entry.py; grep -n "def \|errors.append\|fail(" tools/entry.py | cut -c1-200 | head -120
```

```
{'kernelspec': {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'}}
===== markdown {} 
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

[... 185 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,75p /tmp/claude-1001/bundled-skills/2.1.354/8f0b4d259af5d745fa3f67c526105fe5/dataviz/references/palette.md; python3 -c "
import json;d=json.load(open('schemas/attempt.schema.json'));print(json.dumps(d,indent=0)[:16000])"; cat questions/bakker-2025.yaml | head -30; sed -n 1,40p entries/fouke-2025/entry.yaml | head -5; grep -l "archive: ebrains" attempts/*.yaml | head -2
```

````
# Reference palette

This is the **reference instance** of the data-viz method: every parameter the
method needs, filled in with a validated default palette. The rest of the skill
is system-agnostic - **to target your brand, substitute this file's values** and
re-run the validator. Nothing else changes.

## How to use these values

Everything below is plain hex. In an HTML chart, **define the slots you use as
CSS custom properties in a local `<style>` block** at the top of the file, then
reference them by role throughout - so the light/dark values swap in one place,
and the chart body is written against roles rather than raw hex:

```css
.viz-root {
  color-scheme: light;
  --surface-1:      #ffffff;   /* chart surface */
  --text-primary:   #191919;
  --text-secondary: #666666;
[... 816 more lines not kept]
````

**Agent**

Both notebooks can now be written. Each claim cell runs the claim's own seed and then four more. I'm developing against cached counts, and the final run will stream everything from the archive.

**Agent calls Bash**

```bash
cat >> entries/bellet-2021/claims_mua.py <<'E'


# ---------------------------------------------------------------- running a claim
def report(claim, f, data, title="", seeds=lg.SEED_STEPS, **kw):
    """Runs f under the claim's own seed and prints its lines, then its outcome under the other four
    seeds with the range of every measured value over the five. Pass seeds=(0,) when nothing is drawn,
    or for a variant."""
    base = lg.seed_of(claim)
    res = [f(data, base + k, **kw) for k in seeds]
    print(f"{claim}{' | ' + title if title else ''} | seed {base}: {res[0][0]}")
    print("\n".join(res[0][1]))
    if len(seeds) > 1:
        print("Outcome under the five seeds:", ", ".join(r[0] for r in res))
        print_range([r[2] for r in res])
    print()
    return res


def print_range(vals):
    if vals[0] is None:
        return
    if isinstance(vals[0], dict):
        for k in vals[0]:
            print(f"  {k}:", end="")
            print_range([v[k] for v in vals])
        return
    v = np.array(vals, float)
    print("  range of the measured values over the seeds:", "; ".join(f"{a:.4g} to {b:.4g}" for a, b in zip(v.min(0), v.max(0))))
E
cat > entries/bellet-2021/requirements.in <<'E'
aiohttp
fsspec
h5py
joblib
matplotlib
numpy
pandas
requests
scikit-learn
scipy
statsmodels
E
cat > $TMPDIR/w/cells_main.py <<'E'
cells=[]
def md(s,k=None): cells.append(('md',s.strip('\n'),k))
def code(s,*tags): cells.append(('code',s.strip('\n'),list(tags)))
import yaml
CL={c['id']:c for c in yaml.safe_load(open('claims/bellet-2021.yaml'))['claims']}
def claim(cid,src,extra=''):
    md(f"### {cid}\n\n> {CL[cid]['statement']}\n\n*{CL[cid]['source']}.* {extra}".strip())
    code(src,f"claim:{cid}")
    md(f"@@{cid}@@")
md("@@HEADER@@")
code('''
import os
os.environ["OMP_NUM_THREADS"] = "1"  # many small fits
import time
import warnings

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

import claims_more as more
import claims_mua as mua
import localglobal as lg
from claims_mua import report

warnings.filterwarnings("ignore")
started = time.time()
raw = {n: lg.Monkey(n) for n in ("A11", "H07")}  # A11 is monkey A, H07 monkey H (Tables S2 to S4)
ms = [lg.Prepared(m) for m in raw.values()]
units = more.load_units("A11")
print(f"loaded in {time.time() - started:.0f} s from {lg.BASE}")
''')
md('''## Data check

Every completed trial (all four items shown) enters the table `trials`; the others are `aborted`.
Local deviance is a last item that differs from the first; the block's type is that of its first
trial, and a trial is a global deviant when its type differs from its block's (Figure 3.ipynb).''')
code('''
for n, mk in raw.items():
    t, r = mk.trials, mk.rows
    print(f"{n}: {len(mk.dates)} sessions, {len(r)} items, {len(t)} completed and {len(mk.aborted)} aborted trials, {mk.nch} channels, columns {mk.columns}")
    lo, hi, k = mk.spike_range
    print(f"  spike times {lo:.3f} to {hi:.3f} around each item onset ({k} entries; one spike is in the rows of several items)")
    print(f"  mean rate {mk.counts.mean() / lg.FINE:.1f} spikes/s per channel, per session {[round(float(mk.counts[t.sess == s].mean() / lg.FINE), 1) for s in range(len(mk.dates))]}; most spikes in one 5 ms bin {mk.counts.max()}")
    row = np.where(t.r3 >= 0, t.r3, 0)
    soa = (r.StimOn.to_numpy()[t.r3] - r.StimOn.to_numpy()[t.r0]) / 3
    print(f"  onset interval (last minus first onset, over 3): median {np.median(soa):.4f} s, 1st to 99th percentile {np.percentile(soa, 1):.4f} to {np.percentile(soa, 99):.4f}, largest {soa.max():.4f}")
    d = (t.RewardOn - t.StimOn).dropna()
    print(f"  reward {d.median():.3f} s after the last onset (range {d.min():.3f} to {d.max():.3f}), given on {len(d) / len(t):.0%} of completed trials; Methods: 100 ms after the offset, so 0.4 s")
    print(f"  the first 50 completed trials of every block hold no rare sequence: {bool((t[~t.test].glob == 0).all())}; share of rare sequences among the others {t[t.test].glob.mean():.3f} (Methods: 0.20)")
    print(f"  image pairs: {r.groupby(r.date.astype(str)).StimName.agg(lambda s: '/'.join(sorted(set(s)))).to_dict()}")
''',"sanity")
code('''
# Clock: a response locked to the trial table in every session. Local deviance cannot be known before
# the last item, so its decoding must be at chance until the onset and rise after it.
for m in ms:
    rng = np.random.default_rng(lg.seed_of("clock"))
    c = m.curve(m.held_out(m.axes_after(rng), 0, m.last, False), m.local, rng)
    b, a = c.time <= 0, (c.time > 0.1) & (c.time <= 0.3)
    for s, d in enumerate(m.mk.dates):
        half = c.time[np.argmax(c.sessions[s] > 0.5 + (c.sessions[s][a].max() - 0.5) / 2)]
        print(f"{m.name} {d}: AUROC of local deviance {c.sessions[s][b].mean():.3f} before the last onset, peak {c.sessions[s][a].max():.3f} between 0.1 and 0.3 s, half of it reached at {half:.3f} s")
''',"sanity")
md('''All sessions share the clock of the trial table: decoding of local deviance leaves chance only
after the last onset, at the same latency everywhere. The problems found in the files follow, one cell each.''')
code('''
# Eye position: Figure S5A,B needs horizontal and vertical eye position for every trial.
for n, mk in raw.items():
    print(n, "columns:", mk.columns, "| any eye signal:", any("eye" in c.lower() or "gaze" in c.lower() for c in mk.columns))
print("isolated neurons, columns:", list(lg.read_table("H07_stims_spikes_dataframe_SU_classical.pkl").columns))
''',"finding-no-eye-position")
code('''
# Parietal cortex (PPC_MU): spikes per session next to those of prefrontal cortex.
for n, mk in raw.items():
    x = pd.DataFrame({"PFC_MU spikes": mk.pfc_counts.sum(axis=1), "PPC_MU spikes": mk.ppc_counts.sum(axis=1), "PPC channels with spikes": (mk.ppc_counts > 0).sum(axis=1)})
    print(n, x.to_string(), sep="\\n")
''',"finding-ppc-empty-sessions")
code('''
# Channels that share spikes. Share of the 5 ms bins with a spike on the quieter channel in which the
# other channel also has one, against the share expected from its rate, for pairs correlated above 0.5.
for n, mk in raw.items():
    for s, d in enumerate(mk.dates):
        x = mk.counts[(mk.trials.sess == s).to_numpy()].transpose(1, 0, 2).reshape(mk.nch, -1) > 0
        r = np.corrcoef(x.astype(np.float32))
        i, j = np.where(np.triu(r, 1) > 0.5)
        pairs = []
        for a, b in zip(i, j):
            q, o = (a, b) if x[a].sum() < x[b].sum() else (b, a)
            pairs.append(f"{a}/{b} {x[q][x[o]].sum() / x[q].sum():.0%} (chance {x[o].mean():.0%})")
        print(f"{n} {d}: {len(pairs)} pairs of {mk.nch * (mk.nch - 1) // 2}, channels from 0:", ", ".join(pairs) or "none")
''',"finding-shared-spikes")
code('''
# Completed trials whose table lacks the row of an item.
for n, mk in raw.items():
    t = mk.trials
    print(n, "completed trials with a missing item row:", int((t[["r1", "r2"]] < 0).any(axis=1).sum()), "of", len(t))
    print(t.loc[(t[["r1", "r2"]] < 0).any(axis=1), ["date", "TrialID", "r0", "r1", "r2", "r3"]].to_string(index=False))
''',"finding-missing-item-rows")
code('''
# Units and time zero. Data descriptor: spike times "in ms", and "the time zero point was set to 1000
# milliseconds before the onset of the first stimulus". The values are in seconds from each item's onset:
for n, mk in raw.items():
    print(n, "spike times from", round(mk.spike_range[0], 3), "to", round(mk.spike_range[1], 3), "; next item", round(float(np.median(np.diff(mk.rows.StimOn[:4]))), 3), "later on the StimOn clock; StimDur", mk.rows.StimDur.unique())
''',"finding-time-units")
code('''
# blockType is a code from 0 to 3 without a legend; the frequent sequence of each code, from the data.
for n, mk in raw.items():
    print(n, mk.trials[~mk.trials.test].groupby("blockType").seq.unique().map(list).to_dict())
''',"finding-block-codes")
code('''
# Isolated neurons: sessions present, against the multi-unit table.
for n, mk in raw.items():
    d = lg.read_table(f"{n}_stims_spikes_dataframe_SU_classical.pkl")
    k = d.groupby(d.date.astype(str)).Channel.agg(lambda c: len(c.iloc[0]))
    print(n, "neurons per session:", k.to_dict(), "| sessions without isolated neurons:", sorted(set(mk.dates) - set(k.index)))
''',"finding-single-unit-sessions")
md("## Link to the paper")
claim("tables2-trial-counts",'''
# Table S2, session totals, in date order
S2 = {"A11": [735, 929, 697, 700, 648, 776], "H07": [657, 697, 817, 692, 723, 740, 638, 731, 754, 817]}
order = [(b, s) for b in ("aa", "aB", "bb", "bA") for s in ({"aa": ("aa", "aB"), "aB": ("aa", "aB"), "bb": ("bb", "bA"), "bA": ("bb", "bA")}[b])]
exact = {"with habituation": 0, "without habituation": 0}
for n, mk in raw.items():
    t = mk.trials
    for nm, q in (("with habituation", t), ("without habituation", t[t.test])):
        x = pd.crosstab(q.date, [q.seq + "|" + q.frequent])
        x["total"] = x.sum(axis=1)
        x["Table S2"] = S2[n]
        exact[nm] += int((x.total == x["Table S2"]).sum())
        print(n, nm, x.to_string(), sep="\\n")
print("Session totals equal to Table S2, of 16:", exact)
''',"The criterion counts habituation trials; the count without them is shown as a variant.")
md("## Isolated neurons (Figure 2)\n\nNo test of the notebook uses the neurons of monkey H, as in the paper.")
claim("fig2d-selectivity-types",'r = report("fig2d-selectivity-types", more.types, units)')
claim("fig2-selectivity-variables",'r = report("fig2-selectivity-variables", more.variables, units)')
md("## Population axes before the last onset")
claim("fig3af-stimulus-identity",'''
r = report("fig3af-stimulus-identity", mua.stimulus, ms)
for nm, kw in {"variant V1, cluster threshold 4": dict(thr=4.0), "variant V2, balanced over 4 cells": dict(bal=4),
               "variant V3, global standards": dict(std_only="standards"), "variant V3, xx|xx trials": dict(std_only="xx|xx")}.items():
    report("fig3af-stimulus-identity", mua.stimulus, ms, nm, (0,), **kw)
''')
claim("fig3ch-global-context",'''
r = report("fig3ch-global-context", mua.context, ms)
for nm, kw in {"variant V1, cluster threshold 4": dict(thr=4.0), "variant V2, balanced over 4 cells": dict(bal=4), "variant V3, global standards": dict(std_only=True)}.items():
    report("fig3ch-global-context", mua.context, ms, nm, (0,), **kw)
''')
claim("tables3-s4-context-channels",'''r = report("tables3-s4-context-channels", mua.context_channels, ms, seeds=(0,))
x = mua.channel_tests(ms[0], "Holm-Sidak", "test")
print("Table S3, first row (session 1, channel 1): xx 4.44, xY 6.49 spikes/s, T -7.97. Here:", x["means"][0, 0].round(2), x["T"][0, 0].round(2))''')
claim("figs4ab-example-channels",'r = report("figs4ab-example-channels", mua.example_channels, ms, seeds=(0,))')
md("## Serial position (Figure 3B,G, S3)")
claim("fig3bg-serial-position",'''
r = report("fig3bg-serial-position", more.position, ms)
report("fig3bg-serial-position", more.position, ms, "variant V4, all trials and 575 ms per item", (0,), all_trials=True, long_window=True);
''',"Chance is 0.25.")
claim("fig3bg-first-item-reactivation",'r = report("fig3bg-first-item-reactivation", more.reactivation, ms)')
claim("figs3-last-item-incomplete-trials",'r = report("figs3-last-item-incomplete-trials", more.incomplete, ms)',
 "The aborted trials are read by the mean of the ten fold decoders. Completed trials are held-out xx test trials.")
md("## Deviance after the last onset (Figure 3D,E,I,J, S4)")
claim("fig3di-local-deviance",'''
r = report("fig3di-local-deviance", mua.local_dev, ms)
report("fig3di-local-deviance", mua.local_dev, ms, "variant V1, cluster threshold 4", (0,), thr=4.0)
report("fig3di-local-deviance", mua.local_dev, ms, "variant V2, balanced over 4 cells", (0,), bal=4);
''')
claim("figs4gh-unpredicted-local-deviants",'r = report("figs4gh-unpredicted-local-deviants", mua.unpredicted, ms)')
claim("fig3ej-global-deviance",'''
r = report("fig3ej-global-deviance", mua.global_dev, ms)
report("fig3ej-global-deviance", mua.global_dev, ms, "variant V1, cluster threshold 4", (0,), thr=4.0)
report("fig3ej-global-deviance", mua.global_dev, ms, "variant V2, balanced over 4 cells", (0,), bal=4);
''')
code('''
# Figure: session-average AUROC of the four variables, as Figure 3A to J. One line per monkey.
INK, MUTED, COL = "#191919", "#666666", {"A11": "#257de0", "H07": "#f47230"}
plt.rcParams.update({"font.size": 9, "axes.spines.top": False, "axes.spines.right": False, "axes.edgecolor": MUTED, "text.color": INK, "axes.labelcolor": INK, "xtick.color": MUTED, "ytick.color": MUTED})
fig, ax = plt.subplots(1, 4, figsize=(13, 3.2), sharey=True, constrained_layout=True)
for m in ms:
    rng = np.random.default_rng(lg.seed_of("fig3ch-global-context"))
    b, a = m.axes_before(rng), m.axes_after(rng)
    y = np.where(m.time[None] > 1.8 + 1e-6, m.final[:, None], m.first[:, None])
    cs = [m.curve(m.held_out(b, 1, m.seq, True), y, rng, time=m.time), m.curve(m.held_out(b, 0, m.seq, True), m.block, rng, time=m.time),
          m.curve(m.held_out(a, 0, m.last, False), m.local, rng), m.curve(m.held_out(a, 1, m.last, False), m.glob, rng)]
    for k, c in enumerate(cs):
        ax[k].plot(c.time, c.auc, color=COL[m.name], lw=2, label="monkey A" if m.name == "A11" else "monkey H")
        ax[k].plot(c.time, np.where(c.above, 0.43 - 0.02 * (m.name == "H07"), np.nan), color=COL[m.name], lw=3)
        print(f"{m.name} panel {k + 1}: AUROC {c.auc.min():.3f} to {c.auc.max():.3f}")
for k, (nm, on) in enumerate((("Stimulus identity", (0, .6, 1.2, 1.8)), ("Global context", (0, .6, 1.2, 1.8)), ("Local deviance", (0,)), ("Global deviance", (0,)))):
    for o in on:
        ax[k].axvspan(o, o + 0.3, color="#000000", alpha=0.05, lw=0)
    ax[k].axhline(0.5, color=MUTED, lw=0.8, ls=":")
    ax[k].set(title=nm, xlabel="time from first onset (s)" if k < 2 else "time from last onset (s)", ylim=(0.38, 1.02))
ax[0].set_ylabel("AUROC (bars: significant above 0.5)")
ax[0].legend(frameon=False, loc="lower right", bbox_to_anchor=(1, 0.18))
plt.show()
''')
claim("fig3ej-biphasic",'r = report("fig3ej-biphasic", mua.biphasic, ms)')
claim("figs4cd-global-deviance-by-sequence",'r = report("figs4cd-global-deviance-by-sequence", mua.by_sequence, ms)')
claim("figs4ef-cross-condition",'r = report("figs4ef-cross-condition", mua.cross_condition, ms)')
claim("figs4gh-local-axis-no-global",'r = report("figs4gh-local-axis-no-global", mua.local_axis_no_global, ms)')
claim("figs2-informative-channels",'r = report("figs2-informative-channels", mua.informative, ms)')
md("## Participation ratio and interactions")
claim("participation-ratio",'''
# Values are percent, the paper's in brackets. The decoder of the four positions is trained as above.
def pr(ms, seed, **kw):
    return more.participation(ms, seed, {m.name: more.position_decoder(m, seed) for m in ms}, **kw)
r = report("participation-ratio", pr, ms)
''')
claim("figs5cd-interactions-main-effects",'''
Ys = {m.name: mua.moving(m) for m in ms}
r = report("figs5cd-interactions-main-effects", mua.main_effects, ms, Ys=Ys)
old = {m.name: (m.last, m.t_last) for m in ms}
report("figs5cd-interactions-main-effects", mua.main_effects, ms, "variant V6, rates of Figure 3", (0,), Ys=old)
report("figs5cd-interactions-main-effects", mua.main_effects, ms, "variant V1, cluster threshold 4", (0,), Ys=Ys, thr=4.0);
''')
claim("figs5cd-interactions-decoded",'''
r = report("figs5cd-interactions-decoded", mua.inter_decoded, ms, Ys=Ys)
report("figs5cd-interactions-decoded", mua.inter_decoded, ms, "variants V6 and V1", (0,), Ys=old, thr=4.0);
''')
md("## Context over trials (Figure 4)")
claim("fig4a-d-context-after-any-trial",'r = report("fig4a-d-context-after-any-trial", mua.after_any, ms)')
claim("fig4ef-context-weakened",'''
r = report("fig4ef-context-weakened", mua.fig4_weakened, ms)
report("fig4ef-context-weakened", mua.fig4_weakened, ms, "variant, no other deviant from 3 before to 5 after", (0,), isolated=True);
''')
claim("fig4ef-context-restored",'''
r = report("fig4ef-context-restored", mua.fig4_restored, ms)
report("fig4ef-context-restored", mua.fig4_restored, ms, "variant, no other deviant from 3 before to 5 after", (0,), isolated=True);
''')
claim("fig4gh-habituation-slope",'r = report("fig4gh-habituation-slope", mua.habituation, ms)')
code('''
# Variant V2 of the slopes: training trials balanced over context by stimulus, as in the code.
def habituation4(ms, seed):
    keep = lg.Prepared.axes_before
    lg.Prepared.axes_before = lambda self, rng, balance_by=4: keep(self, rng, 4)
    try:
        return mua.habituation(ms, seed)
    finally:
        lg.Prepared.axes_before = keep
report("fig4gh-habituation-slope", habituation4, ms, "variant V2, balanced over 4 cells", (0,))
print("Paper: Z = 8.87 (monkey A) and 8.65 (monkey H)")
''')
claim("fig4ij-context-on-deviance-axis",'''
r = report("fig4ij-context-on-deviance-axis", mua.context_on_deviance, ms)
report("fig4ij-context-on-deviance-axis", mua.context_on_deviance, ms, "variant V5, 125 ms either side, p <= 0.01", (0,), half=0.125, alpha=0.0101);
''')
claim("fig4ij-rare-xx-extra-deviation",'r = report("fig4ij-rare-xx-extra-deviation", mua.rare_xx_extra, ms)')
md("## Across sessions (Figure 5)")
claim("fig5-generalization-context",'''
r = report("fig5-generalization-context", mua.across, ms, var="context")
report("fig5-generalization-context", mua.across, ms, "variant V3, global standards", (0,), var="context", std_only=True);
''')
for v,n in (("local","local-deviance"),("global","global-deviance")):
    claim("fig5-generalization-"+n,f'''
r = report("fig5-generalization-{n}", mua.across, ms, var="{v}")
report("fig5-generalization-{n}", mua.across, ms, "variant V2, balanced over 4 cells", (0,), var="{v}", bal=4);
''')
code('''print(f"notebook time {(time.time() - started) / 60:.1f} min")''')
md("@@SUMMARY@@")
E
cat > $TMPDIR/w/cells_ctl.py <<'E'
exec(open(__file__.replace('cells_ctl','cells_main')).read().split('md("@@HEADER@@")')[0])
md("@@CTLHEADER@@")
code('''
import os
os.environ["OMP_NUM_THREADS"] = "1"  # many small fits, run in four processes
import time
import warnings

import matplotlib.pyplot as plt
import numpy as np

import control as ctl
import localglobal as lg
from claims_mua import print_range

warnings.filterwarnings("ignore")
started = time.time()
stimuli, rates, notes = ctl.load()
Z = ctl.normalise(rates).astype(np.float32)
print(f"loaded in {time.time() - started:.0f} s from {ctl.URL}")
''')
code('''
print("\\n".join(notes))
t, k = stimuli, ctl.masks(stimuli)
print(f"{len(t)} stimuli, {t.image.nunique()} images (the paper's notebook prints 8895 and 948), {rates.shape[1]} channels")
print("Chunks per session and type:", t[t["item"] == 3].assign(kind=t.repeats.map({3: "XXXX", 2: "XXXY", 1: "XYYZ", 0: "WXYZ"})).groupby(["date", "kind"]).size().unstack().to_dict("index"))
print("Onset interval of the last item (s), rounded:", t.soa[t["item"] == 3].round(1).value_counts().to_dict(), "; analysed: 0.6")
print("Images at the last item with that interval (paper: 757):", t.stim[k["last"]].nunique(), "; at the positions of the change decoder (code: 567):", t.stim[k["chg_pool"]].nunique())
print(f"rates {rates.min():.0f} to {rates.max():.0f} spikes/s, mean per channel {rates.mean((0, 2)).min():.1f} to {rates.mean((0, 2)).max():.1f}")
r = rates.mean(1)
print("mean rate over channels before 0 s and from 0.1 to 0.3 s, per session:", {d: (round(float(r[(t.date == d)][:, ctl.TIME <= 0].mean()), 2), round(float(r[(t.date == d)][:, (ctl.TIME > 0.1) & (ctl.TIME <= 0.3)].mean()), 2)) for d in t.date.unique()})
''',"sanity")
md('''The deviance decoder is fitted once per seed, under the seeds of `fig6b-deviance-decoder` (the seed
sets which trials are left out to balance the classes); the claims that depend on it use these fits,
and shuffle labels under their own seeds.''')
code('''
s0 = lg.seed_of("fig6b-deviance-decoder")
fits = []
for step in lg.SEED_STEPS:
    a = time.time()
    fits.append(ctl.deviance_decoder(stimuli, Z, s0 + step))
    print(f"seed {s0 + step}: {len(fits[-1][1])} classifiers per window, {fits[-1][2]} training trials in the first, {time.time() - a:.0f} s")
def show(claim, res):
    print(f"{claim} | {res[0][0]}")
    print("\\n".join(res[0][1]))
    print("Outcome under the five seeds:", ", ".join(x[0] for x in res))
    print_range([x[2] for x in res])
''')
claim("fig6b-deviance-decoder",'''
show("fig6b-deviance-decoder", [ctl.three_contrasts(stimuli, f[0], s0 + 1 + s) for f, s in zip(fits, lg.SEED_STEPS)])
print("\\nvariant V1, cluster threshold 1.96:", *ctl.three_contrasts(stimuli, fits[0][0], s0 + 1, 1.96)[:1], *ctl.three_contrasts(stimuli, fits[0][0], s0 + 1, 1.96)[1], sep="\\n")
''')
claim("fig6c-deviance-not-adaptation",'''
s1 = lg.seed_of("fig6c-deviance-not-adaptation")
new = [ctl.against_new(stimuli, f[0], s1 + s) for f, s in zip(fits, lg.SEED_STEPS)]
show("fig6c-deviance-not-adaptation", new)
print("\\nvariant V1, cluster threshold 1.96:", *ctl.against_new(stimuli, fits[0][0], s1, 1.96)[1], sep="\\n")
''')
claim("fig6a-change-response-declines",'show("fig6a-change-response-declines", [ctl.declines(stimuli, f[0]) for f in fits])')
code('''
# Figure: the three contrasts of Figure 6B with that of 6C, and the response at each position of WXYZ.
COL, MUTED = ["#257de0", "#f47230", "#00b894", "#f2a600"], "#666666"
plt.rcParams.update({"font.size": 9, "axes.spines.top": False, "axes.spines.right": False, "axes.edgecolor": MUTED, "xtick.color": MUTED, "ytick.color": MUTED})
fig, ax = plt.subplots(1, 2, figsize=(10, 3.4), constrained_layout=True)
a = stimuli.alt.to_numpy()
pairs = {"XXXY against XXXX": ("XXXY", "XXXX"), "WXYZ against XXXX": ("WXYZ", "XXXX"), "XXXY against WXYZ": ("XXXY", "WXYZ")}
for c, (nm, (p, q)) in zip(COL, pairs.items()):
    x = ctl.contrast(fits[0][0], k[p], k[q], np.random.default_rng(s1))
    ax[0].plot(x.time, x.auc, color=c, lw=2, label=nm)
    print(f"{nm}: AUROC {x.auc.min():.3f} to {x.auc.max():.3f}")
x = ctl.declines(stimuli, fits[0][0])[3].mean(0)
for j in range(4):
    ax[1].plot(ctl.TIME[(ctl.START >= -1e-9)], x[j], color=COL[j], lw=2, label=f"item {j + 1}")
print(f"right panel: probability {x.min():.3f} to {x.max():.3f}")
ax[0].set(xlabel="time from the last onset (s)", ylabel="AUROC")
ax[1].set(xlabel="time from the item's onset (s)", ylabel="probability of a deviant", title="WXYZ chunks")
for z in ax:
    z.axhline(0.5, color=MUTED, lw=0.8, ls=":")
    z.legend(frameon=False)
plt.show()
''')
claim("fig6d-diverse-mua",'show("fig6d-diverse-mua", [ctl.diverse(stimuli, rates, f[1], x[3]) for f, x in zip(fits, new)])')
claim("figs6-change-decoder",'''
s2 = lg.seed_of("figs6-change-decoder")
res = []
for step in lg.SEED_STEPS:
    a = time.time()
    P, _, n = ctl.change_decoder(stimuli, Z, s2 + step)
    res.append(ctl.change_claim(stimuli, P, s2 + 1 + step))
    print(f"seed {s2 + step}: {n} training trials in the first classifier, {time.time() - a:.0f} s")
show("figs6-change-decoder", res)
''')
code('''print(f"notebook time {(time.time() - started) / 60:.1f} min")''')
md("@@CTLSUMMARY@@")
E
cat > $TMPDIR/w/dev.py <<'E'
import sys,os,pickle,time,traceback
sys.path.insert(0,'entries/bellet-2021')
import matplotlib; matplotlib.use('Agg')
W=os.environ['TMPDIR']+'/w/'
g={'__file__':W+sys.argv[1]}; exec(open(W+sys.argv[1]).read(),g)
import localglobal as lg, claims_more as more, control as ctl, pandas as pd, numpy as np
lg.Monkey=lambda n: pickle.load(open(W+n+'.mk','rb'))
more.load_units=lambda n: pickle.load(open(W+'su.pkl','rb'))
ctl.load=lambda: (pd.read_pickle(W+'ctl.pkl'),np.load(W+'ctl.npy'),['cached'])
import matplotlib.pyplot as plt
n=[0]
def sv(): plt.savefig(W+sys.argv[1]+f'{n[0]}.png',dpi=80); n[0]+=1; plt.close()
plt.show=sv
ns={'__name__':'__nb__'}
for k,s,tags in g['cells']:
    if k!='code': continue
    t=time.time(); print('\n#### CELL',tags)
    try: exec(s,ns)
    except Exception: traceback.print_exc(file=sys.stdout)
    print(f'[{time.time()-t:.0f}s]',flush=True)
E
cd $TMPDIR/w; . ../v/bin/activate; export OMP_NUM_THREADS=1 PYTHONWARNINGS=ignore
python - <<'E'
import pickle,os,sys
sys.path.insert(0,'entries/bellet-2021')
import localglobal
for n in('A11','H07'):
    m=pickle.load(open(n+'.mk','rb')); print(n,m.columns[:3],m.trials.shape)
E
(time python dev.py cells_main.py) > main.out 2>&1; grep -n "Traceback\|Error\|^real" main.out; grep -A1 "Outcome under\|^\[" main.out | grep "Outcome\|^\[[0-9]\{2,\}" ; date -u
```

```
A11 ['PFC_MU', 'PPC_MU', 'PFC_SU'] (5735, 22)
H07 ['PFC_MU', 'PPC_MU', 'PFC_SU'] (9266, 22)
3:Traceback (most recent call last):
11:_pickle.UnpicklingError: NEWOBJ class argument must be a type, not function
15:Traceback (most recent call last):
20:NameError: name 'raw' is not defined
24:Traceback (most recent call last):
29:NameError: name 'ms' is not defined. Did you mean: 'os'?
33:Traceback (most recent call last):
38:NameError: name 'raw' is not defined
42:Traceback (most recent call last):
47:NameError: name 'raw' is not defined
51:Traceback (most recent call last):
56:NameError: name 'raw' is not defined
60:Traceback (most recent call last):
65:NameError: name 'raw' is not defined
69:Traceback (most recent call last):
74:NameError: name 'raw' is not defined
78:Traceback (most recent call last):
83:NameError: name 'raw' is not defined
[... 69 more lines not kept]
```

**Agent**

My dev harness replaced the class before unpickling. Load first, then patch; both notebooks can run side by side.

**Agent calls Bash**

```bash
cd $TMPDIR/w; . ../v/bin/activate; export OMP_NUM_THREADS=1 PYTHONWARNINGS=ignore
python - <<'E'
s=open('dev.py').read()
s=s.replace("lg.Monkey=lambda n: pickle.load(open(W+n+'.mk','rb'))","_mk={n:pickle.load(open(W+n+'.mk','rb')) for n in ('A11','H07')} if 'main' in sys.argv[1] else {}\nlg.Monkey=lambda n: _mk[n]")
open('dev.py','w').write(s)
E
(python dev.py cells_ctl.py > ctl.out 2>&1 & (time python dev.py cells_main.py) > main.out 2>&1; grep -n "Traceback\|Error\|^real" main.out; grep "| seed.*: \|Outcome under\|^\[[0-9]\{2,\}" main.out | cut -c1-230; date -u; wait); grep -n "Traceback\|Error" ctl.out; date -u
```

```
716:real	16m7.396s
[20s]
[14s]
[10s]
fig2d-selectivity-types | seed 2173835558: partially_reproduced
Outcome under the five seeds: partially_reproduced, partially_reproduced, partially_reproduced, partially_reproduced, partially_reproduced
[20s]
fig2-selectivity-variables | seed 757933438: reproduced
Outcome under the five seeds: reproduced, reproduced, reproduced, reproduced, reproduced
[19s]
fig3af-stimulus-identity | seed 271914244: partially_reproduced
Outcome under the five seeds: partially_reproduced, partially_reproduced, partially_reproduced, partially_reproduced, partially_reproduced
fig3af-stimulus-identity | variant V1, cluster threshold 4 | seed 271914244: partially_reproduced
fig3af-stimulus-identity | variant V2, balanced over 4 cells | seed 271914244: partially_reproduced
fig3af-stimulus-identity | variant V3, global standards | seed 271914244: partially_reproduced
fig3af-stimulus-identity | variant V3, xx|xx trials | seed 271914244: reproduced
[15s]
fig3ch-global-context | seed 2821118585: reproduced
Outcome under the five seeds: reproduced, reproduced, reproduced, reproduced, reproduced
fig3ch-global-context | variant V1, cluster threshold 4 | seed 2821118585: reproduced
[... 80 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
p='entries/bellet-2021/claims_more.py'; s=open(p).read()
a=s.index('def participation('); b=s.index('# ---------------------------------------------------------------- isolated neurons')
s=s[:a]+'''def participation(ms, seed, dec, reading_a=True, n_jobs=4):
    fits = {}
    for m in ms:
        rng = np.random.default_rng(seed)
        pre, post = m.axes_before(rng), m.axes_after(rng)
        c = [m.curve(m.held_out(post, v, m.last, False), y, rng) for v, y in ((0, m.local), (1, m.glob))]
        w = m.t_last > 1e-6
        bins = [[int(np.argmax(np.where(w, x.sessions[s], 0))) for x in c] for s in range(m.nsess)]
        pv = None
        if reading_a:
            res = Parallel(n_jobs=n_jobs)(delayed(_pr_a_session)(*_pr_a_data(m, s, dec[m.name][4]), *bins[s], seed + 1 + s) for s in range(m.nsess))
            pv = [(np.abs(q) > np.abs(t)).mean(0) for t, q in res]
        fits[m.name] = pre, post, bins, pv
    lines, outs, vals = [], [], {}
    for how in CORR:  # responsive sites under each reading of O1, test trials
        B, A = {}, {}
        for m in ms:
            resp = channel_tests(m, how, "test")["resp"]
            pre, post, bins, pv = fits[m.name]
            co, b, codeglob = dec[m.name][1], [], []
            for s in range(m.nsess):
                k = resp[s]
                M = [pre[s][0][:, 1], pre[s][0][:, 0], post[s][0][:, 0, :, bins[s][0]], post[s][0][:, 1, :, bins[s][1]]] + [co[s][:, j] for j in range(4)]
                b.append([_pr_b(x[:, k]) for x in M])
                codeglob.append(_pr_b(post[s][0][:, 1, :, bins[s][0]][:, k]))
            B[m.name] = np.mean(b, 0)
            lines.append(f"  (b) {how}, {m.name}: " + ", ".join(f"{n} {x:.0f} [{e}]" for n, x, e in zip(SUBSPACES, B[m.name], PR_PAPER[m.name])) +
                         f"; global at the local peak bin, as the code: {np.mean(codeglob):.0f}")
            if reading_a:
                A[m.name] = np.mean([100 * (correct(p[k].ravel(), how).reshape(-1, 8) < 0.05).mean(0) for p, k in zip(pv, resp)], 0)
                lines.append(f"  (a) {how}, {m.name}: " + ", ".join(f"{n} {x:.0f} [{e}]" for n, x, e in zip(SUBSPACES, A[m.name], PR_PAPER[m.name])))
        for rd, V in (("a", A), ("b", B)):
            if V:
                got = np.concatenate([V["A11"], V["H07"]])
                exp = np.array(PR_PAPER["A11"] + PR_PAPER["H07"])
                k = int((np.abs(got - exp) <= 0.1 * exp).sum())
                outs.append(verdict(k == 16, k >= 8))
                lines.append(f"    ({rd}) {how}: {k} of 16 within 10%")
                vals[rd, how] = got
    return (R if R in outs else P if P in outs else N), lines, vals


'''+s[b:]
a=s.index('def _pr_a_session('); b=s.index('def participation(')
s=s[:a]+'''def _pr_a_data(m, s, F):
    """The arrays one session's permutations need, so that a worker process gets no more."""
    i = m.sess == s
    return m.first[i], m.block[i], m.local[i], m.glob[i], m.final[i], m.types[i], m.first3[i], m.last[i], F[i]


def _pr_a_session(first, block, local, glob, final, types, first3, last, F, bl, bg, seed):
    """Coefficients of all subspaces on one balanced sample of the test trials of a session, and on
    100 permutations of its trials. Channels x 8, permutations x channels x 8."""
    rng = np.random.default_rng(seed)
    i = lg.balance(types, np.arange(len(types)), rng)
    xx = i[local[i] == 0]
    n = len(xx)
    items = np.moveaxis(F[xx], 2, 1).reshape(4 * n, -1)

    def ols(X, Y):
        return (np.linalg.pinv(np.column_stack((X, np.ones(len(X))))) @ Y)[:-1]

    def coefs(p, q):
        pre = ols(np.column_stack((sign(first[p]), sign(block[p]))), first3[i])
        X = np.column_stack((sign(local[p]), sign(glob[p]), sign(final[p])))
        loc, glo = ols(X, last[i, :, bl])[0], ols(X, last[i, :, bg])[1]
        it = LogisticRegression(fit_intercept=False, max_iter=1000).fit(items, q).coef_
        return np.vstack((pre, loc, glo, it)).T

    y = np.tile(np.arange(4), n)
    return coefs(i, y), np.array([coefs(rng.permutation(i), rng.permutation(y)) for _ in range(100)])


'''+s[b:]
open(p,'w').write(s)
E
sed -n 1,330p $TMPDIR/w/main.out | cut -c1-620
```

```
#### CELL []
loaded in 20 s from https://data-proxy.ebrains.eu/api/v1/public/datasets/c1f8fad9-0ea8-4a15-aace-e1c11c418f10/
[20s]

#### CELL ['sanity']
A11: 6 sessions, 30534 items, 5735 completed and 4138 aborted trials, 96 channels, columns ['PFC_MU', 'PPC_MU', 'PFC_SU', 'PPC_SU', 'TrialID', 'ItemID', 'StimID', 'StimName', 'StimOn', 'blockID', 'blockType', 'date', 'StimDur', 'ISIDur', 'RewardOn']
  spike times -0.400 to 1.600 around each item onset (77427600 entries; one spike is in the rows of several items)
  mean rate 13.3 spikes/s per channel, per session [12.8, 13.9, 14.4, 12.6, 13.4, 12.7]; most spikes in one 5 ms bin 6
  onset interval (last minus first onset, over 3): median 0.6000 s, 1st to 99th percentile 0.6000 to 0.6057, largest 0.6057
  reward 0.378 s after the last onset (range 0.346 to 0.403), given on 85% of completed trials; Methods: 100 ms after the offset, so 0.4 s
  the first 50 completed trials of every block hold no rare sequence: True; share of rare sequences among the others 0.187 (Methods: 0.20)
  image pairs: {np.str_('20200226'): 'chair/teapot', np.str_('20200228'): 'bush/fish', np.str_('20200305'): 'blue/orange', np.str_('20200306'): 'chair/teapot', np.str_('20200311'): 'bird/bulldozer', np.str_('20200312'): 'bush/fish'}
H07: 10 sessions, 39649 items, 9266 completed and 1308 aborted trials, 96 channels, columns ['PFC_MU', 'PPC_MU', 'PFC_SU', 'PPC_SU', 'TrialID', 'ItemID', 'StimID', 'StimName', 'StimOn', 'blockID', 'blockType', 'date', 'StimDur', 'ISIDur', 'RewardOn']
  spike times -0.400 to 1.600 around each item onset (19151035 entries; one spike is in the rows of several items)
  mean rate 2.5 spikes/s per channel, per session [2.5, 2.1, 2.3, 2.4, 2.0, 3.4, 3.8, 2.9, 1.8, 1.8]; most spikes in one 5 ms bin 5
  onset interval (last minus first onset, over 3): median 0.6000 s, 1st to 99th percentile 0.6000 to 0.6057, largest 0.6112
  reward 0.390 s after the last onset (range 0.346 to 0.593), given on 86% of completed trials; Methods: 10
[... 312 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 331,720p $TMPDIR/w/main.out | cut -c1-640
```

```
<persisted-output>
Output too large (31.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/a16fc4d6-1fbf-49d4-81bc-2e673b432332/tool-results/bv8f4bqi4.txt

Preview (first 2KB):
  H07 (b) 300 to 900 ms after the last shown onset, probability of position 4, aborted against completed: item 1 (n 491) 0.161 against 0.169, higher in 4 of 10 sessions; item 2 (n 356) 0.174 against 0.185, higher in 4 of 10 sessions; item 3 (n 461) 0.248 against 0.313, higher in 1 of 10 sessions
Outcome under the five seeds: reproduced, reproduced, reproduced, reproduced, reproduced
  range of the measured values over the seeds: 0.1081 to 0.1089; 0.1081 to 0.1095; 0.09806 to 0.09957; 0.07686 to 0.07737; 0.04685 to 0.04728; -0.02133 to -0.02041; 0.0343 to 0.03532; 0.04168 to 0.04264; 0.1019 to 0.1034; -0.009366 to -0.008545; -0.01097 to -0.01034; -0.06455 to -0.06351

[53s]

#### CELL ['claim:fig3di-local-deviance']
fig3di-local-deviance | seed 524162927: reproduced
  A11: significant above 0.5 0.000 to 1.400 s; peak 0.992 at 0.200 s (sessions 0.99 to 1.00)
  H07: significant above 0.5 0.025 to 1.400 s; peak 0.921 at 0.175 s (sessions 0.85 to 0.96)
Outcome under the five seeds: reproduced, reproduced, reproduced, reproduced, reproduced
  range of the measured values over the seeds: 0.2 to 0.2; 0.175 to 0.175

fig3di-local-deviance | variant V1, cluster threshold 4 | seed 524162927: reproduced
  A11: significant above 0.5 0.000 to 1.400 s; peak 0.992 at 0.200 s (sessions 0.99 to 1.00)
  H07: significant above 0.5 0.025 to 1.400 s; peak 0.921 at 0.175 s (sessions 0.85 to 0.96)
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
cat $TMPDIR/w/ctl.out
```

```
#### CELL []
loaded in 1 s from https://ndownloader.figshare.com/files/42690244
[1s]

#### CELL ['sanity']
cached
8895 stimuli, 948 images (the paper's notebook prints 8895 and 948), 96 channels
Chunks per session and type: {'20201124': {'WXYZ': 242, 'XXXX': 260, 'XXXY': 250, 'XYYZ': 251}, '20201125': {'WXYZ': 261, 'XXXX': 260, 'XXXY': 271, 'XYYZ': 261}}
Onset interval of the last item (s), rounded: {0.6: 1706, 0.5: 211, 0.4: 139} ; analysed: 0.6
Images at the last item with that interval (paper: 757): 757 ; at the positions of the change decoder (code: 567): 567
rates 0 to 460 spikes/s, mean per channel 0.2 to 84.3
mean rate over channels before 0 s and from 0.1 to 0.3 s, per session: {'20201124': (20.58, 21.09), '20201125': (20.08, 20.28)}
[0s]

#### CELL []
seed 2915281107: 757 classifiers per window, 860 training trials in the first, 99 s
seed 2915282107: 757 classifiers per window, 860 training trials in the first, 112 s
seed 2915283107: 757 classifiers per window, 860 training trials in the first, 104 s
seed 2915284107: 757 classifiers per window, 860 training trials in the first, 109 s
seed 2915285107: 757 classifiers per window, 860 training trials in the first, 108 s
[... 78 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/cells_main.py0.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/cells_ctl.py0.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/t3.py <<'E'
from ld import *
from scipy.stats import ttest_ind
mk=pickle.load(open('A11.mk','rb')); t=mk.trials; k=(t.sess==0).to_numpy(); tst=k&t.test.to_numpy(); b=t.block.to_numpy()
rows={1:(4.44,6.49,-7.97),5:(24.64,26.68,-4.47),10:(20.11,17.55,7.77),11:(11.79,15.59,-10.51),12:(30.18,28.14,4.4),15:(1.22,.7,7.23)}
c=mk.counts[tst]; bb=b[tst]
W={'0-1.8':[(0,1.8)],'stim':[(0,.3),(.6,.9),(1.2,1.5)],'-.025':[(-.025,1.775)],'0-1.5':[(0,1.5)],'0-1.6':[(0,1.6)],'0.1-1.9':[(.1,1.9)],'0-2.1':[(0,2.1)],'stim+.1':[(.1,.4),(.7,1.0),(1.3,1.6)],'0-1.775':[(0,1.775)]}
for n,w in W.items():
    r=np.mean([lg.mean_rate(c,*x) for x in w],0)
    for off in (0,1):
        print(n,off,[(round(float(r[bb==0,ch-off].mean()),2),round(float(r[bb==1,ch-off].mean()),2),round(float(ttest_ind(r[bb==0,ch-off],r[bb==1,ch-off]).statistic),2)) for ch in rows])
print('paper',list(rows.values()))
E
cd $TMPDIR/w; . ../v/bin/activate; python t3.py; grep -n "" /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/a16fc4d6-1fbf-49d4-81bc-2e673b432332/tool-results/bv8f4bqi4.txt | sed -n '28,125p' | cut -d: -f2- | cut -c1-560
```

**Agent calls Bash**

```bash
sed -n '126,400p' /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/a16fc4d6-1fbf-49d4-81bc-2e673b432332/tool-results/bv8f4bqi4.txt | cut -c1-430
```

```
0-1.8 0 [(2.01, 2.15, -1.35), (1.47, 1.7, -2.86), (11.77, 15.3, -10.08), (30.29, 27.79, 5.63), (19.91, 23.63, -8.64), (24.14, 25.45, -2.95)]
0-1.8 1 [(4.14, 6.29, -8.7), (25.11, 27.05, -4.47), (19.97, 17.82, 6.79), (11.77, 15.3, -10.08), (30.29, 27.79, 5.63), (1.21, 0.67, 7.97)]
stim 0 [(2.43, 2.5, -0.49), (1.8, 2.05, -2.07), (12.81, 17.18, -10.3), (31.82, 28.8, 5.68), (22.64, 26.22, -6.86), (27.51, 29.39, -3.17)]
stim 1 [(4.31, 4.74, -1.96), (24.73, 26.91, -4.3), (20.59, 16.55, 9.99), (12.81, 17.18, -10.3), (31.82, 28.8, 5.68), (1.3, 0.78, 5.78)]
-.025 0 [(1.99, 2.15, -1.49), (1.51, 1.74, -2.67), (11.81, 15.31, -10.03), (30.24, 27.76, 5.61), (19.99, 23.76, -8.75), (24.11, 25.45, -3.03)]
-.025 1 [(4.13, 6.25, -8.61), (25.04, 26.84, -4.15), (20.01, 17.8, 7.01), (11.81, 15.31, -10.03), (30.24, 27.76, 5.61), (1.2, 0.68, 7.77)]
0-1.5 0 [(1.96, 2.13, -1.52), (1.57, 1.79, -2.34), (11.68, 15.53, -10.6), (30.34, 28.32, 4.32), (20.81, 24.27, -7.52), (25.17, 26.6, -2.86)]
0-1.5 1 [(4.44, 6.55, -8.13), (24.8, 26.92, -4.59), (20.09, 17.61, 7.47), (11.68, 15.53, -10.6), (30.34, 28.32, 4.32), (1.21, 0.7, 7.2)]
0-1.6 0 [(2.0, 2.17, -1.54), (1.53, 1.76, -2.57), (11.55, 15.21, -10.33), (30.31, 28.23, 4.5), (20.61, 24.23, -7.99), (24.74, 26.11, -2.85)]
0-1.6 1 [(4.41, 6.52, -8.23), (25.08, 26.93, -4.09), (20.14, 17.8, 7.11), (11.55, 15.21, -10.33), (30.31, 28.23, 4.5), (1.23, 0.69, 7.46)]
0.1-1.9 0 [(2.05, 2.23, -1.75), (1.33, 1.65, -4.0), (11.6, 15.38, -10.64), (30.17, 28.04, 4.73), (19.7, 23.44, -8.47), (24.19, 25.97, -3.91)]
0.1-1.9 1 [(4.17, 6.43, -9.13), (25.13, 27.47, -5.26), (20.27, 18.1, 6.67), (11.6, 15.38, -10.64), (30.17, 28.04, 4.73), (1.26, 0.7, 8.07)]
0-2.1 0 [(2.35, 2.23, 1.06), (1.55, 2.07, -6.24), (12.01, 15.26, -9.9), (30.9, 31.37, -1.04), (20.05, 24.1, -9.65), (25.03, 28.67, -7.3)]
0-2.1 1 [(4.35, 6.2, -8.25), (25.31, 27.31, -4.83), (20.58, 18.57, 6.58), (12.01, 15.26, -9.9), (30.9, 31.37, -1.04), (1.35, 0.83, 7.51)]
stim+.1 0 [(2.43, 2.71, -1.76), (1.5, 1.77, -2.5
[... 103 more lines not kept]
```

```
figs2-informative-channels | seed 1560177540: not_reproduced
  (a) abs first, numbered from 0: 2 of 6 first; ranks A11 global 10: 3, A11 local 11: 1, A11 stimulus 33: 15, H07 global 54: 5, H07 local 19: 1, H07 stimulus 54: 2
  (a) abs first, numbered from 1: 0 of 6 first; ranks A11 global 10: 26, A11 local 11: 2, A11 stimulus 33: 37, H07 global 54: 9, H07 local 19: 21, H07 stimulus 54: 16
  (a) mean first, numbered from 0: 2 of 6 first; ranks A11 global 10: 3, A11 local 11: 1, A11 stimulus 33: 2, H07 global 54: 6, H07 local 19: 1, H07 stimulus 54: 3
  (a) mean first, numbered from 1: 0 of 6 first; ranks A11 global 10: 72, A11 local 11: 2, A11 stimulus 33: 32, H07 global 54: 8, H07 local 19: 32, H07 stimulus 54: 10
  (b) abs first, numbered from 0: 1 of 6 first; ranks A11 global 10: 3, A11 local 11: 4, A11 stimulus 33: 45, H07 global 54: 1, H07 local 19: 8, H07 stimulus 54: 6
  (b) abs first, numbered from 1: 0 of 6 first; ranks A11 global 10: 38, A11 local 11: 12, A11 stimulus 33: 37, H07 global 54: 17, H07 local 19: 27, H07 stimulus 54: 25
  (b) mean first, numbered from 0: 0 of 6 first; ranks A11 global 10: 4, A11 local 11: 6, A11 stimulus 33: 17, H07 global 54: 4, H07 local 19: 3, H07 stimulus 54: 3
  (b) mean first, numbered from 1: 0 of 6 first; ranks A11 global 10: 47, A11 local 11: 23, A11 stimulus 33: 51, H07 global 54: 21, H07 local 19: 37, H07 stimulus 54: 15
  variant, stimulus axis from before the last onset, abs first, from 0: A11 33: rank 36, top [63, 70, 16], H07 54: rank 2, top [22, 54, 21]
  variant, stimulus axis from before the last onset, mean first, from 0: A11 33: rank 70, top [70, 63, 12], H07 54: rank 5, top [68, 21, 83]
Outcome under the five seeds: not_reproduced, not_reproduced, not_reproduced, not_reproduced, not_reproduced

[9s]

#### CELL ['claim:participation-ratio']
participation-ratio | seed 1196181273: partially_reproduced
  (b) BH, A11: stimulus 74 [73], context 71 [72], local 73 [72], global 74 [74], item 1 74 [74], item 2 70 [72]
[... 245 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/text.py <<'E'
R,P,N="reproduced","partially_reproduced","not_reproduced"
A="A failure to reproduce here may be a failure of this attempt, not of the paper: see the\nreasoning and the differences from the paper's method."
# claim: (outcome, conclusion, dict of record fields)
T={}
def c(i,o,t,**k): T[i]=(o,t,k)
CITE_O1="Correction for multiple comparisons, both readings of O1 run: Benjamini-Hochberg, which the Methods cite, and Holm-Sidak, the default of the call in the code."
c("tables2-trial-counts",N,"With habituation trials included, as the criterion says, none of the 16 session totals equals Table S2; each is 200 trials higher (250 in the last session of monkey A, which has a fifth block). Without the first 50 trials of each block, all 16 totals match exactly. All 6 and 10 sessions are there. The mismatch comes from the criterion's reading of the table, which is asked of a reader in `questions/bellet-2021.yaml`.",
 deviations=["Table S2 is read by the criterion as including habituation trials. The count without them, which matches the table exactly, is shown as a variant and the reading is asked of a reader."])
c("fig2d-selectivity-types",P,"With the Holm-Sidak correction 25.3% of 70 responsive neurons are non-linear mixed, 5.6% linear mixed, 36.8% classical and 32.4% not selective, against 28, 4, 33 and 35%: two of four are within tolerance. With Benjamini-Hochberg none is (52.5, 10.4, 28.6 and 8.5%). The outcome is the same under all five seeds.",
 measured=[25.3,5.6,36.8,32.4],deviations=[CITE_O1,"70 neurons pass the responsiveness test here; the paper's code prints 67 and Table S1 lists 66.","The code draws Figure 2D from the ANOVA on all test trials, not on the subsamples the Methods describe. That is shown as a variant (none of four within tolerance)."])
c("fig2-selectivity-variables",R,"Under Holm-Sidak the stimulus by local interaction is the most frequent (25.1%, against 4.7% local by global and 3.2% stimulus by global), and neurons selective for the stimulus alone (16.3%) or local deviance alone (17.5%) outnumber those for global deviance alone (1.5%). Local by global (paper 8%) and stimulus alone (paper 13%) are outside their tolerance. The order also holds under Benjamini-Hochberg, and under all five seeds.",
 measured=[25.1,4.7,3.2,16.3,17.5,1.5],deviations=[CITE_O1])
c("fig3af-stimulus-identity",P,"Identity is decoded for every item in both monkeys, with peaks of 0.955 to 0.970 (monkey A) and 0.926 to 0.930 (monkey H) for items 1 to 3. For the last item the peak is 0.830 and 0.866, and on xY trials alone, where the image changes, 0.716 and 0.822. So the last item is decoded above chance but, in monkey A, below 0.9. The first one or two bins after the last onset are not above chance, because the label switches there before the response does. On xx|xx trials alone, the ones the code plots, the peaks are 0.896 to 0.951 for all items and the criterion would be met. The outcome is the same under all five seeds.",
 deviations=["AUROC over all test trials, as the Methods say; the code's restriction to global standards, and its plotted xx|xx trials, are variants (V3), of which the last meets the criterion.","Variants V1 (threshold 4) and V2 (4 cells) give the same outcome."])
c("fig3ch-global-context",R,"Context is decoded in all 4 bins before the sequence (AUROC 0.643 to 0.648 in monkey A, 0.623 to 0.628 in monkey H) and in all 72 bins of the first three items (up to 0.757 and 0.695). Variants V1 to V3 and all five seeds agree. The bins just before the onset hold some later activity through the 50 ms smoothing. The surrogates shuffle trials, so they do not remove slow drifts between blocks, which the design confounds with context.",
 deviations=["The code tests context on global standards only (V3), shown as a variant."])
c("tables3-s4-context-channels",R,"With Holm-Sidak correction and test trials, all eight counts are within tolerance: 59.0 responsive channels per session in monkey A and 21.8 in monkey H, 12.0 and 6.9 of them sensitive to context, 7.2 and 3.5 firing less in xx blocks and 4.8 and 3.4 more. With all trials three of eight are, and with Benjamini-Hochberg none is.",
 measured=[59.0,21.8,12.0,6.9,7.2,4.8,3.5,3.4],deviations=[CITE_O1+" Only the second matches the paper.","Trials, both readings of O2 run. Only test trials match, and the N of Table S3 (383 and 352 in session 1) are those of the test trials."])
c("figs4ab-example-channels",R,"Numbered from 0, each of the four channels is significant in the stated direction in at least one session, with the same sign for both stimuli: channel 54 (monkey A) 9.2 spikes/s in xx and 11.2 in xY blocks, channel 45 (monkey H) 3.7 and 7.2, channel 18 30.5 and 21.9 (monkey A) and 2.2 and 1.7 (monkey H). Numbered from 1, at most two are.",
 deviations=["Channel numbers read from 0 and from 1 (O4), under each reading of O1 and O2. Three of the four combinations meet the criterion when counted from 0."])
c("fig3bg-serial-position",R,"On xx trials the probability of the shown position is 0.697, 0.407, 0.344 and 0.514 for items 1 to 4 in monkey A and 0.642, 0.319, 0.299 and 0.428 in monkey H: all above 0.25, with the first and last highest. All five seeds agree. With the code's longer window and all trials (V4), item 4 of monkey A falls to 0.240 and the outcome would be partial.",
 deviations=["Test trials and the 300 ms window of the Methods; the code's 575 ms window with habituation trials is variant V4, which would give a partial outcome."])
c("fig3bg-first-item-reactivation",R,"After the last onset the probability of position 1 is higher on xY than on xx trials by 0.295 (monkey A) and 0.227 (monkey H) over 0 to 300 ms, and by 0.339 and 0.240 over 100 to 400 ms, in all 16 sessions and under all five seeds.",
 deviations=["Both windows the criterion names were run and agree."])
c("figs3-last-item-incomplete-trials",R,"Over 0 to 600 ms after the last shown onset, the probability of position 4 is higher on aborted than on completed trials for all three stop positions in both monkeys (monkey A 0.188 against 0.079, 0.266 against 0.158, 0.379 against 0.280; monkey H 0.153 against 0.117, 0.215 against 0.173, 0.327 against 0.224). Over 300 to 900 ms this holds only for stops after items 1 and 2 in monkey A, since that window reaches the fourth item of completed trials after a stop at item 3. All five seeds agree.",
 deviations=["Both windows the criterion names were run; only 0 to 600 ms meets it in full.","Aborted trials are read by the mean of the ten fold decoders, and compared with held-out completed xx trials. Neither is stated in the paper."])
c("fig3di-local-deviance",R,"Local deviance is decoded with a peak AUROC of 0.992 at 0.200 s in monkey A and 0.921 at 0.175 s in monkey H, significant from the first bins after the onset to 1.4 s. The peak times are the same under all five seeds, and variants V1 and V2 agree.",measured=[0.2,0.175],deviations=["Variants V1 (threshold 4) and V2 (4 cells) of the code give the same outcome."])
c("figs4gh-unpredicted-local-deviants",R,"On the local axis, rare xY trials are told from frequent ones with a peak AUROC of 0.726 in monkey A and 0.592 in monkey H, both significant. At the peak of local decoding the projection of xY|xx exceeds that of xY|xY (7.15 and 5.26; 3.11 and 2.58), and both exceed the xx types (-0.72 to 0.07). All five seeds agree.")
c("fig3ej-global-deviance",R,"Global deviance is decoded above chance with a peak AUROC of 0.712 at 0.550 s in monkey A and 0.651 at 0.475 s in monkey H, later than the local peaks at 0.200 and 0.175 s. The maximum is broad (within 0.01 from 0.525 to 0.575 s and from 0.450 to 0.525 s). Under two of the other four seeds the peak of monkey A falls at 0.575 s, just outside the tolerance, and the outcome would be partial.",
 measured=[0.55,0.475],seed_sensitive=True,deviations=["Variants V1 (threshold 4) and V2 (4 cells) of the code give the same outcome."])
c("fig3ej-biphasic",R,"In the first phase only local deviants are clearly positive on the global axis, more so when unpredicted (xY|xx 2.87 and xY|xY 1.47 in monkey A, 0.66 and 0.13 in monkey H; xx types -0.15 to 0.15). Later both rare types lie above both frequent types, under both readings of the second phase. The signs are opposite in every case but reading (a) of monkey A, where the frequent types are slightly positive (0.35 and 0.02). All five seeds agree.",
 deviations=["Both readings of the second phase that the criterion names were run and agree."])
c("figs4cd-global-deviance-by-sequence",R,"Rare trials are told from frequent ones both among xY trials (peak AUROC 0.798 and 0.692) and among xx trials (0.699 and 0.633). The first significant bin after the onset is earlier for xY: 0.050 against 0.100 s in monkey A, 0.100 against 0.175 s in monkey H. Under one of the other four seeds the order in monkey A does not hold and the outcome would be partial.",seed_sensitive=True)
c("figs4ef-cross-condition",P,"In monkey H the decoder trained on xx trials generalizes to xY trials under both readings (significant within 0.150 to 0.700 s). In monkey A it does so later: with all trials from 0.500 to 0.675 s, which touches the 300 to 500 ms period, and with balanced classes only from 0.550 to 0.650 s, which does not. The peaks are low (0.564 to 0.583). Two of the other four seeds bring the balanced cluster of monkey A into the period and give a full reproduction.",seed_sensitive=True,
 deviations=["Class balance in training is not in the paper and its code for this decoder is not published. Both readings of the criterion were run; monkey A meets it under one only."],
 extra="Question for the authors: were the frequent xx trials subsampled to the number of rare ones when this decoder was trained? The Methods (Cross-condition decoding of global deviance) say only that the sessions were pooled.")
c("figs4gh-local-axis-no-global",R,"No cluster above 0.5 begins in the late period on the local axis: AUROC of rare against frequent xx trials is 0.316 to 0.468 from 0.3 s in monkey A, and 0.449 to 0.587 from 0.2 s in monkey H, whose only positive cluster begins at 0.125 s. Monkey A is significantly below 0.5 from 0.450 to 1.350 s, as the legend reports. On the global axis the same trials reach 0.676 and 0.624. All five seeds agree.")
c("figs2-informative-channels",N,"At most two of the six named channels rank first, under any reading: the two for local deviance (11 in monkey A, 19 in monkey H), counted from 0 at the peak bin. Channel 10 is third for global deviance and channel 54 is second or third for the stimulus and fifth or sixth for global deviance. Channel 33 ranks from 2 to 45 for the stimulus. All five seeds agree.",
 deviations=["The absolute value is taken before averaging over folds and sessions, or after; the criterion leaves this open and both are run.","The stimulus axis is that of the regression after the last onset, which has bins; the axis from before it is a variant."],
 extra="Question for the authors: how was the most informative channel of each variable chosen (which axis and bin, and averaged how over sessions)? The legend of Figure S2 says only \"the most informative channels of the decoding procedure\".")
c("participation-ratio",P,"With the code's measure (b), 12 of 16 values are within 10% of the paper's: all eight of monkey A (70 to 74%) and the four regression subspaces of monkey H (67 to 72%). The item positions of monkey H are lower (54 to 59%, against 66 to 70%). With the measure the Methods describe (a), none is: the share of significant sites is 11 to 56% in monkey A and 12 to 52% in monkey H. All five seeds agree on the outcome.",
 measured=[74,72,71,70,73,67,74,70,74,59,70,55,72,54,72,58],
 deviations=["Both readings of O3 were run. The values given are those of (b), the code's; under (a), the Methods' definition, no value is within tolerance.","For (a) the coefficients come from one balanced sample of the test trials per session, not from ten folds.","The code takes the global axis at the peak bin of local decoding; its own peak is used here and the code's choice is shown."])
c("figs5cd-interactions-main-effects",P,"With interactions in the regression the three main effects stay significant in both monkeys, but decoding of the stimulus drops by 12.8% (0.913 to 0.797, monkey A) and 11.3% (0.895 to 0.794, monkey H), more than the 10% the criterion allows. Local and global deviance drop by 2.1 to 9.2%. With the rates of Figure 3 (V6) the stimulus stays within 10% and global deviance of monkey H does not (-12.8%). All five seeds agree.",
 deviations=["Rates of the 50 ms moving window that the Methods give for Figure S5; the code's rates (V6) and threshold (V1) are variants with the same outcome."])
c("figs5cd-interactions-decoded",R,"All three interactions are decoded above chance in both monkeys: local by global (peak AUROC 0.888 and 0.636), stimulus by local (0.862 and 0.845) and stimulus by global (0.627 and 0.658). Some are significant before the last onset, which fits the paper's remark on the block structure. All five seeds and variants V1 and V6 agree.")
c("fig4a-d-context-after-any-trial",R,"Context is decoded in all 72 bins of 0 to 1.8 s in both monkeys, on trials after xx (AUROC 0.632 to 0.749 in monkey A, 0.638 to 0.688 in monkey H) and after xY (0.624 to 0.745 and 0.581 to 0.662). All five seeds agree.")
c("fig4ef-context-weakened",R,"On the trial after a global deviant the projection on the context axis moves towards the other context in all four cases: +0.085 (p = 0.023) in xx and -0.157 (p = 0.00023) in xY blocks of monkey A, +0.180 (p = 7e-14) and -0.079 (p = 0.00023) in monkey H. One of the other four seeds leaves one case above 0.05 and would be partial. When only deviants with no other deviant nearby are kept (69 to 119 per case), one of four cases is significant.",seed_sensitive=True,
 deviations=["As in the code, other global deviants may lie among the trials from 3 before to 5 after. Leaving those out is a variant with a fifth or less of the events, in which only one case is significant."])
c("fig4ef-context-restored",R,"Three trials after the deviant the signal is not significantly weaker than on the deviant's own trial in any of the four cases (differences towards the other context at most 0.010, smallest p 0.082 and in the other direction). Two trials after, one case is still weaker (monkey H, xx blocks, +0.060, p = 0.0076). All five seeds agree. Among deviants with no other deviant nearby, that case is still weaker at trial 3 (+0.136, p = 0.016).",
 deviations=["As in the code, other global deviants may lie among the trials. Leaving those out is a variant, in which one case is still weaker at trial 3."])
c("fig4gh-habituation-slope",P,"The separation of xY and xx blocks grows over habituation in both monkeys (Z = 8.15 and 9.60), but the slopes are about twice the paper's: 0.0127 and 0.0064 per trial with unscaled axes, against 0.0069 and 0.0031, and larger with unit axes. With training balanced as in the code the Z values are 8.84 and 8.76, close to the paper's 8.87 and 8.65, so the difference looks like a constant scale factor near 2. The outcome is the same under all five seeds.",
 measured=[0.0127,0.0064],deviations=["Both readings of the axis scale were run; neither gives slopes within the paper's interval."],
 extra="Question for the authors: what scale do the published slopes have? With the published code's steps the slopes come out at 0.0133 and 0.0063, about twice the printed 0.0069 and 0.0031, with nearly the same Z.")
c("fig4ij-context-on-deviance-axis",R,"During the first three items the global deviance axis separates xY from xx blocks with a mean AUROC of 0.569 (monkey A) and 0.558 to 0.562 (monkey H), significant in 67 to 70 of 72 bins, whether trials are pooled or sessions averaged. All five seeds and variant V5 agree.",
 deviations=["Trials pooled over sessions, and AUROCs averaged over sessions, were both run and agree."])
c("fig4ij-rare-xx-extra-deviation",R,"Around the peak of global decoding, rare xx trials lie further along the axis than over their own first three items (1.259 against 0.002 in monkey A, 0.214 against 0.187 in monkey H) and than xY|xY trials (0.064 and -0.344). The first difference is small in monkey H (0.027 to 0.073 over the five seeds). All five seeds agree.")
c("fig5-generalization-context",R,"Context axes from one session decode context in sessions with another image pair during the first three items, in both monkeys, but weakly: peak AUROC 0.566 in monkey A and 0.521 in monkey H (0.592 and 0.533 for the same pair). All five seeds and variant V3 agree.",deviations=["The code tests global standards only (V3), a variant with the same outcome."])
c("fig5-generalization-local-deviance",R,"Local axes from one session decode local deviance in sessions with another image pair with a peak AUROC of 0.979 in monkey A and 0.867 in monkey H (0.974 and 0.894 for the same pair), significant to 1.4 s. All five seeds and variant V2 agree.")
c("fig5-generalization-global-deviance",R,"Global axes from one session decode global deviance in sessions with another image pair with a peak AUROC of 0.605 in monkey A and 0.545 in monkey H (0.614 and 0.567 for the same pair), significant in both. All five seeds and variant V2 agree.")
CT="The trial counter restarts correctly at each log file; in the code the last trial of a file and the first of the next share a number."
c("fig6b-deviance-decoder",R,"For images left out of training, the deviance decoder tells XXXY from XXXX (peak AUROC 0.751), WXYZ from XXXX (0.684) and a change from a repeat at earlier items (0.667), each with a significant cluster at p < 0.01. All five seeds and variant V1 agree.",ctl=1,deviations=[CT])
c("fig6c-deviance-not-adaptation",R,"The decoder's output is higher for XXXY than for WXYZ, with a peak AUROC of 0.613 and significant clusters from 0.120 to 0.540 s (431 and 418 chunks). All five seeds and variant V1 agree.",ctl=1,deviations=["The classifiers are those of fig6b-deviance-decoder, under its seeds; the label shuffles use this claim's seeds."])
c("fig6a-change-response-declines",R,"In WXYZ chunks the peak probability of a deviant is above 0.5 at all four positions and falls at each step: 0.650, 0.585, 0.568 and 0.551 (418 chunks). The mean over 0 to 600 ms is also above 0.5 everywhere but does not fall from the third item (0.516) to the fourth (0.523). All five seeds agree.",ctl=1,deviations=["Both readings of the response were run; the criterion is met by the peak, (b), and not by the mean, (a).","The classifiers are those of fig6b-deviance-decoder, under its seeds."])
c("fig6d-diverse-mua",R,"Of the five channels lowest on the deviance axis, three fire significantly less to XXXY than to XXXX (channel 23: 16.0 against 21.8 spikes/s, p = 2.6e-07), and all five highest fire more (channel 21: 7.7 against 4.4, p = 1.4e-08). Over all 96 channels 22 fire more and 3 less at p < 0.01. All five seeds agree.",ctl=1,deviations=["The classifiers are those of fig6b-deviance-decoder, under its seeds."])
c("figs6-change-decoder",R,"A decoder trained on change against repeat at the second and third items tells XXXY from XXXX (peak AUROC 0.783) and gives a higher response to XXXY than to WXYZ (0.604, significant from 0.190 to 0.300 s). All five seeds agree.",ctl=1,deviations=[CT])
BL={i:"" for i in ("figs5ab-eye-velocity-local","figs5ab-eye-velocity-global","figs5ab-deviance-without-eye-movements")}
E
cat > $TMPDIR/w/build.py <<'E'
import os,sys,textwrap,yaml,json
W=os.environ['TMPDIR']+'/w/'; ROOT=''; ENT=ROOT+'entries/bellet-2021/'
exec(open(W+'text.py').read())
import nbformat as nf
claims=[x['id'] for x in yaml.safe_load(open(ROOT+'claims/bellet-2021.yaml'))['claims']]
assert set(claims)==set(T)|set(BL), set(claims)^(set(T)|set(BL))
nice={R:'reproduced',P:'partially reproduced',N:'not reproduced'}
wrap=lambda s:textwrap.fill(s,100,break_long_words=False,break_on_hyphens=False)
def table(final,only=None):
    out=['| Claim | Data | '+('Outcome' if final else 'Status')+' |','|---|---|---|']
    for i in claims:
        if only is not None and (i in T and bool(T[i][2].get('ctl')))!=only: continue
        d='elsewhere (Figshare)' if i in T and T[i][2].get('ctl') else 'dataset'
        s=(nice[T[i][0]] if final else 'tested') if i in T else 'blocked: data missing'
        out.append(f'| {i} | {d} | {s} |')
    return '\n'.join(out)
PAPER='''**Paper.** Bellet ME, Gay M, Bellet J, Jarraya B, Dehaene S, van Kerkoerle T, Panagiotaropoulos TI
(2024). Spontaneously emerging internal models of visual sequences combine abstract and
event-specific information in the prefrontal cortex. *Cell Reports* 43, 113952. First posted as
[bioRxiv 2021.10.04.463064](https://doi.org/10.1101/2021.10.04.463064). The claims file was written
from the version of record with its supplement, and the paper's code
(github.com/mebellet/PFCSequenceModels, tag v1.2).'''
SEEDS='''Each claim's random numbers start from the seed `crc32("bellet-2021/<claim>")`; every result that
draws random numbers is computed again under that seed plus 1000, 2000, 3000 and 4000.'''
H=f'''# Reproducing Bellet et al. (2024) from EBRAINS CJ9N-6CZ

{PAPER}

**Dataset.** [EBRAINS CJ9N-6CZ](https://doi.org/10.25493/CJ9N-6CZ), version v1, read from the EBRAINS
data proxy. It is the only published version. The paper itself cites a Figshare deposit
(10.6084/m9.figshare.24311767.v1), whose four data files have the same names and sizes in bytes.

**What it holds.** Multi-unit spike times of 96 prefrontal channels around every stimulus of the
local-global experiment, in all 6 sessions of monkey A (A11) and 10 of monkey H (H07), with isolated
neurons in separate files. It has no eye position, so three claims are blocked. The control
experiment (Figure 6) is on Figshare and is tested in `control_experiment.ipynb`.

{SEEDS}

{table(False)}'''
CH=f'''# The control experiment of Bellet et al. (2024): deviance or adaptation (Figures 6 and S6)

{PAPER}

**Data.** These claims do not rest on EBRAINS CJ9N-6CZ. The paper deposited the control experiment (two sessions of
monkey A) at Figshare, [10.6084/m9.figshare.24311929.v1](https://doi.org/10.6084/m9.figshare.24311929.v1),
the version the paper cites and the only one. It is one archive of 7.3 GB; each file in it is
streamed into memory and checked against its checksum, and only spike times are kept.

{SEEDS}

{table(False,True)}'''
DIFF='''**How the analysis differs from the paper's.** Methods come from the claims file, which takes them
from the paper. Where the Methods and the published code differ, the Methods give the result and the
code's choice is a variant (V1 to V6 in the claims file). The correction for multiple comparisons
was run as Benjamini-Hochberg (Methods) and Holm-Sidak (code); the paper's channel counts are matched only by the
second. No code is published for the aborted trials and the cross-condition decoder.'''
S=f'''## Summary

{A}

{table(True)}

{DIFF}

**What was found about the dataset.**

- It holds all sessions of the paper, and the trial counts of Table S2 exactly, once the 50 habituation
  trials of each block are left out.
- It has no eye position, which Figure S5A,B needs.
- Parietal channels are empty in 1 of 6 sessions of monkey A and 5 of 10 of monkey H.
- In 9 sessions, 1 to 8 pairs of prefrontal channels share more than half of their spikes, although the data
  descriptor says simultaneous events were removed.
- Five completed trials lack the row of one item, one session of monkey H has no isolated neurons,
  `blockType` has no legend, and the descriptor gives a time unit and zero that are not those of the files.

**Seeds.** The outcomes of fig3ej-global-deviance, figs4cd-global-deviance-by-sequence,
figs4ef-cross-condition and fig4ef-context-weakened are not the same under all five seeds.'''
CS=f'''## Summary

{A}

{table(True,True)}

The counts of stimuli (8895), images (948) and left-out images (757 and 567) are those the paper's
notebook prints. The paper's code gives the first trial of a log file the number of the last trial of the file before;
here every trial has its own number. All outcomes are the same under the five seeds.'''
def build(src,out,sub):
    g={'__file__':W+src}; exec(open(W+src).read(),g)
    nb=nf.v4.new_notebook(metadata={'kernelspec':{'display_name':'Python 3','language':'python','name':'python3'}})
    for k,s,tags in g['cells']:
        if k=='md':
            if s.startswith('@@'):
                key=s.strip('@'); s=sub.get(key) or wrap(f"**Result: {nice[T[key][0]]}.** {T[key][1]}")
            nb.cells.append(nf.v4.new_markdown_cell(s))
        else: nb.cells.append(nf.v4.new_code_cell(s,metadata={'tags':tags} if tags else {}))
    for i,x in enumerate(nb.cells): x['id']=f'cell-{i:03d}'
    nf.write(nb,ENT+out)
build('cells_main.py','reproduce_bellet_2021.ipynb',{'HEADER':H,'SUMMARY':S})
build('cells_ctl.py','control_experiment.ipynb',{'CTLHEADER':CH,'CTLSUMMARY':CS})
Y=lambda o,f:open(f,'w').write(yaml.safe_dump(o,sort_keys=False,width=100,allow_unicode=True))
TM=json.load(open(W+'times.json')) if os.path.exists(W+'times.json') else [16,25]
Y(dict(schema_version=1,name='bellet-2021',type='reproduction',title='Prefrontal codes for visual sequences in the local-global paradigm (Bellet et al. 2024)',
 description="Tests the findings of Bellet et al. (2024) on EBRAINS CJ9N-6CZ, multi-unit recordings from the prefrontal cortex of two macaques viewing sequences of images. It decodes image identity, serial position, sequence context and local and global deviance from population axes, tests how they generalize across sessions and change over trials, and tests the control experiment on its Figshare deposit.",
 license='Apache-2.0',notebooks=[dict(path='reproduce_bellet_2021.ipynb',title='Reproducing Bellet et al. (2024) from EBRAINS CJ9N-6CZ',runtime_minutes=TM[0]),dict(path='control_experiment.ipynb',title='The control experiment: deviance or adaptation (Figures 6 and S6)',runtime_minutes=TM[1])],
 helpers=['localglobal.py','claims_mua.py','claims_more.py','control.py'],
 related=[dict(id='ebrains:cj9n-6cz/v1',relation='uses_data'),dict(id='doi:10.6084/m9.figshare.24311929.v1',relation='uses_data'),dict(id='doi:10.1101/2021.10.04.463064',relation='reproduces')]) | ({'python':yaml.safe_load(open(ENT+'entry.yaml')).get('python')} if os.path.exists(ENT+'entry.yaml') and yaml.safe_load(open(ENT+'entry.yaml')).get('python') else {}),ENT+'entry.yaml')
open(ENT+'README.md','w').write(f'''# Bellet et al. (2024) from EBRAINS CJ9N-6CZ

Tests the findings of [Bellet et al. (2024)](https://doi.org/10.1101/2021.10.04.463064) on
[EBRAINS CJ9N-6CZ](https://doi.org/10.25493/CJ9N-6CZ) v1, multi-unit recordings from the ventrolateral
prefrontal cortex of two macaques in the visual local-global paradigm, and on the control experiment the
paper deposited at [Figshare](https://doi.org/10.6084/m9.figshare.24311929.v1).

{table(True)}

{A}

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/bellet-2021-01.yaml`](../../attempts/bellet-2021-01.yaml).

Checks made on the data: sessions, trials, blocks and image pairs against the paper, the first 50
trials of each block, onset intervals, reward times, the range of the spike times, copies between
channels, and the clock of every session (decoding of local deviance is at chance before the last
onset and rises after it). The problems found are in the cells tagged `finding-` of the first notebook.

- `reproduce_bellet_2021.ipynb`: all claims on the EBRAINS dataset, about {TM[0]} minutes.
- `control_experiment.ipynb`: Figures 6 and S6, about {TM[1]} minutes. It streams 7.3 GB and holds up to
  about 4.5 GB in memory.
- `localglobal.py`: loading, rates, population axes, AUROC and the cluster test. Other notebooks on this dataset
  can import it.
- `claims_mua.py`, `claims_more.py`: one function per claim. `control.py`: the control experiment.
''')
main,ctl='reproduce_bellet_2021.ipynb','control_experiment.ipynb'
out=[]
for i in claims:
    if i in BL:
        out.append(dict(claim=i,outcome='blocked',blocked_by='data_missing',notebook=main,output='finding-no-eye-position',notes="The test needs horizontal and vertical eye position on every trial. No table of the dataset has an eye signal (all columns are printed), and the Figshare deposit the paper cites holds the same four files. The archive of the control experiment has no local-global sessions."+(" The neural part of the claim cannot be tested without the trials to remove." if 'without' in i else ""))); continue
    o,t,k=T[i]; d=dict(claim=i,outcome=o,notebook=ctl if k.get('ctl') else main,output='claim:'+i)
    if 'measured' in k: d['measured']=k['measured']
    d['notes']=t+(' '+k['extra'] if 'extra' in k else '')
    if k.get('seed_sensitive'): d['seed_sensitive']=True
    if k.get('deviations'): d['deviations']=k['deviations']
    out.append(d)
SR=json.load(open(W+'ranges.json')) if os.path.exists(W+'ranges.json') else {}
for d in out:
    if d['claim'] in SR: d['notes']+=' '+SR[d['claim']]
def F(kind,st,sev=None,cell=None,about=None):
    d=dict(kind=kind,statement=st)
    if about: d['about']=about
    if sev: d['severity']=sev
    if cell: d.update(notebook=main,output=cell)
    return d
fi=[F('data_missing',"The dataset has no eye position. The paper's analysis of eye velocity and of deviance responses without eye movements (Figure S5A,B) needs it for every trial, and three claims are blocked. The columns of all tables are spikes, stimulus, block and reward variables.",'major','finding-no-eye-position'),
F('data_missing',"The parietal column PPC_MU has no spikes on any channel in session 20200306 of A11 and in the five sessions of 2020 of H07 (20200624, 20200625, 20200626, 20200701, 20200702). The files do not say so; the arrays are there and empty. The dataset's description says that parietal and prefrontal data of A11 were recorded together and that the parietal data of H07 come from separate sessions, while in the file the five 2019 sessions of H07 hold both. The paper does not use these data.",'major','finding-ppc-empty-sessions'),
F('other',"In 9 of 16 sessions, 1 to 8 pairs of prefrontal channels share most of their spikes, for example channels 22 and 24 (counted from 0) of H07 on 20200626, where 93% of the 5 ms bins with a spike on one also have one on the other (6% expected by chance), and channels 10 and 12 of A11 on 20200311 (90%, 7% expected). The data descriptor says that simultaneous events across channels were excluded. Channels in these pairs are not independent, which matters for correlations and for counts of channels.",'major','finding-shared-spikes','data'),
F('metadata_error',"The data descriptor says that spike times are in ms and that time zero is 1000 ms before the first stimulus. In the files they are in seconds, from -0.4 to 1.6, from the onset of the item of each row. The same spike therefore appears in the rows of several items, which is not said either.",'minor','finding-time-units'),
F('metadata_insufficient',"The columns of the tables are not described. blockType is a code from 0 to 3 without a legend; the data show that it names the frequent sequence of the block (0 aa, 1 aB, 2 bb, 3 bA), in agreement with the paper's code.",'minor','finding-block-codes'),
F('format_error',"Four completed trials of A11 and one of H07 lack the row of their second or third item, so taking the four rows before the last item, as the paper's code does, mixes in an item of another trial.",'minor','finding-missing-item-rows'),
F('data_missing',"The table of isolated neurons of H07 has 9 of the 10 sessions; 20191127 is missing, and no note says whether no neuron was isolated.",'minor','finding-single-unit-sessions'),
F('selection_undocumented',"Table S2 gives the number of \"completed trials in each recording session\". Its totals equal, in all 16 sessions, the completed trials without the 50 habituation trials of each block. The table does not say that these are left out.",about='paper'),
F('code_mismatch',"The Methods say that p values were corrected by false discovery rate (Benjamini and Hochberg). The code calls the statsmodels function multipletests with its default, Holm-Sidak. The channel counts of the paper (64 and 22 responsive, 12 and 6 sensitive to context) are matched here by Holm-Sidak and not by Benjamini-Hochberg, which gives 71.0 and 27.5 responsive and 26.0 and 11.4 sensitive channels. Question for the authors: was Holm-Sidak used for all reported counts?"),
F('code_mismatch',"The Methods define the participation ratio as the fraction of sites with a significant coefficient against 100 permutations. The code computes a ratio of variances over the training folds. The reported values (66 to 74%) are near those of the code's measure (12 of 16 within 10%); the Methods' measure gives 11 to 56% and matches none."),
F('methods_unavailable',"The scale of the habituation slopes (0.0069 and 0.0031 per trial) could not be recovered. The steps of the published code give 0.0133 and 0.0063 with nearly the paper's Z values (8.84 and 8.76, against 8.87 and 8.65). Question for the authors: were the projections or the difference between blocks divided by 2, or scaled in another way?"),
F('methods_unavailable',"The Methods do not say whether the classes were balanced when the cross-condition decoder of global deviance was trained, and its code is not published. In monkey A the period in which it generalizes depends on it. Question for the authors: were frequent xx trials subsampled to the number of rare ones?"),
F('methods_unavailable',"The legend of Figure S2 names the most informative channels per variable without saying how they were chosen. Question for the authors: which axis, time bin and average over sessions gave channels 10, 11 and 33 in monkey A and 19 and 54 in monkey H?"),
F('paper_inconsistency',"The Random permutation test section says that AUROCs were averaged over 7 sessions in monkey A. Table S2, the Sequence paradigm section, the code and the dataset have 6.")]
Y(dict(schema_version=3,id='bellet-2021-01',datasets=[dict(archive='ebrains',id='cj9n-6cz',version='v1',doi='10.25493/CJ9N-6CZ',relation='primary')],paper='doi:10.1101/2021.10.04.463064',date='2026-12-22',entry='bellet-2021',
 provenance=dict(kind='agent',accountable=dict(name='CatalystNeuro'),agent=dict(harness='Claude Code',model='claude-opus-5-6',protocol='pilot-20'),runner=dict(platform='GitHub Actions',url='https://github.com/encorescience/encore-registry/actions/runs/50974845428')),
 inputs=[dict(what="Recordings of the control experiment (two sessions of monkey A), which the paper deposited apart from the local-global data. Used by the claims on Figures 6 and S6 only.",source='https://doi.org/10.6084/m9.figshare.24311929.v1')],outcomes=out,findings=fi),ROOT+'attempts/bellet-2021-01.yaml')
open(ROOT+'questions/bellet-2021.yaml','w').write('''# Questions from attempt bellet-2021-01 (author, 2026-12-22) about the claims file
# claims/bellet-2021.yaml. The attempt applied the criterion as written.
'''+yaml.safe_dump(dict(dataset='ebrains:cj9n-6cz',paper='doi:10.1101/2021.10.04.463064',questions=[dict(claim='tables2-trial-counts',asked='2026-12-22',
 question="The criterion counts habituation trials, because the counts of frequent trials in Table S2 exceed the 120 that a block has after habituation. Blocks can be longer than 200 completed trials, so the counts do not show that habituation is included. Should the criterion compare the table with the completed trials after the first 50 of each block? The header's O2 rests on the same reading, that the N of Tables S3 and S4 add up to totals with habituation included.",
 passage="Table S2 legend, \"N represents number of completed trials in each recording session. ... For regression analysis, the total N was divided into 10 folds and folds were balanced so that the trial number was the same for all trial types.\" The regression uses test trials only (Results, vlPFC ensembles form a rich representation of visual sequences, paragraph 1).",
 why="With habituation none of the 16 session totals matches and the claim is not reproduced. Without it all 16 match exactly and the claim would be reproduced.")]),sort_keys=False,width=100))
E
cd $TMPDIR/w; python3 - <<'E'
s=open('cells_main.py').read()
s=s.replace('''"; next item", round(float(np.median(np.diff(mk.rows.StimOn[:4]))), 3), "later on the StimOn clock; StimDur", mk.rows.StimDur.unique())''','''"; interval between items on the StimOn clock", round(float(np.median((mk.rows.StimOn.to_numpy()[mk.trials.r3] - mk.rows.StimOn.to_numpy()[mk.trials.r0]) / 3)), 3), "; StimDur", mk.rows.StimDur.unique())''')
s=s.replace('ax[0].legend(frameon=False, loc="lower right", bbox_to_anchor=(1, 0.18))','ax[1].legend(frameon=False, loc="upper right")')
s=s.replace("print(f\"  image pairs: {r.groupby(r.date.astype(str))","print(f\"  image pairs: {r.groupby(r.date.astype(str))")
open('cells_main.py','w').write(s)
E
. ../v/bin/activate; python build.py; cd  python tools/entry.py lock entries/bellet-2021 2>&1 | tail -5; python tools/entry.py check entries/bellet-2021 2>&1 | tail -30; python tools/entry.py --help | tail -25; sed -n 633,690p tools/entry.py
```

```
wrote bellet-2021/requirements.lock.txt (Python 3.13, with hashes)
error: entries/bellet-2021/reproduce_bellet_2021.ipynb: neither the notebook nor a helper names dataset cj9n-6cz
error: entries/bellet-2021/control_experiment.ipynb: neither the notebook nor a helper names dataset cj9n-6cz
2 error(s)
markdown cell that begins "**Result:" and everything from the "## Summary"
heading on), the helper modules and the claims files, in
executed/<name>/handover/. Run the entry first.

Requires `uv` on PATH, and `pyyaml`, `jsonschema` and `nbformat` to run this
script itself. The entry's own dependencies come only from its lock file.

positional arguments:
  {lock,check,run,all,handover,upgrade-python,hash}
  entry                 the entry directory, e.g.
                        entries/000582-sargolini-2006; `check` takes several

options:
  -h, --help            show this help message and exit
  --output-dir OUTPUT_DIR
                        where executed notebooks go
[... 66 more lines not kept]
```

**Message**

This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.


Summary:
## 1. Primary Request and Intent
The user (verbatim essentials) asked me to be **the author of a reproduction attempt in the reproduction registry** (repo in cwd ` branch `attempt/bellet-2021`). "Follow docs/protocol.md exactly; it is the whole method." Look at newest entry fouke-2025 for file formats, "but do not read docs/pilot-notes.md or other attempts".
- Target: paper doi:10.1101/2021.10.04.463064 (Bellet et al.), dataset **EBRAINS:CJ9N-6CZ** (kg id `c1f8fad9-0ea8-4a15-aace-e1c11c418f10`), claims file `claims/bellet-2021.yaml` (written and checked by readers). "The claims file decides what is tested: do not change a claim's statement, expected values or criterion. Take a method detail it lacks from the paper, citing the passage (protocol, 'Author', step 1.6)." Read files anonymously via the data proxy, streaming with fsspec into memory; "do not download them to disk". Use a pinned published version of each dataset and record in the notebook header why it was chosen.
- "Do steps 1 to 5 of the Author section of the protocol, then run `python tools/entry.py handover entries/<name>` (step 6). Do not verify your own work. Lock, check and run the entry with `python tools/entry.py lock|all entries/<name>`; `uv` is installed. **Do not commit or push: the workflow commits your changes.**"
- Provenance: kind agent; accountable name "CatalystNeuro"; harness "Claude Code"; model "claude-opus-5-6"; protocol: version in docs/protocol.md (**pilot-20**); runner platform "GitHub Actions", url "https://github.com/encorescience/encore-registry/actions/runs/50974845428". Date 2026-12-22.
- "Write prose plainly: no em dashes, never the word "rather", no bold except the "**Result: ...**" openers the protocol requires. YAML plain scalars must not contain ": " (colon space). If something in the protocol is ambiguous or does not fit this dataset, make a reasonable choice and record it; but never choose a claim's method silently" (take from paper with citation; where open, step 1.6: run every reading, adopt best-supported as stated assumption or block, and record the question for the paper's authors). "Ask a reader only when you believe the claims file misreads the paper."
- Final message = report with: (1) outcome per claim in a table; (2) what was found about the dataset; assumptions made and questions for the paper's authors; questions asked a reader; (3) every point where the protocol was unclear, wrong or missing something, numbered, each with what I did; (4) runtime and anything that failed. Be concise.
- "Run every command in the foreground and wait for it to finish: the run ends when you stop, and anything still running is lost. Before a command that may take long, time it on a subset and estimate the whole."
- Time: run started 04:48 UTC, **stopped at 09:48 UTC**; "work not recorded by then is lost. Check the clock with `date -u` between steps. **At 09:03 UTC stop analysing and finish**": record untested claims as blocked (`too_large` where computation stopped it), write the record, run the checks.

Constraints from system turns, still in force: standing instruction (repeated several times) to make slow commands finish sooner, still run every check, split slow commands into independent parts run at the same time in one tool call, measuring scripts about a minute unless longer is needed, not overload the computer or damage the project or make results less reliable, look at contents before deleting something I did not create and ask first if it holds anything unmentioned, still ask for authorization when normally needed. Also: use they/them for people whose pronouns are unstated; user/project details are private and never go to outside services; sandboxed Bash (use `$TMPDIR` = /tmp/claude-1001, not /tmp directly; do not disable the sandbox unless a sandbox failure is evident; do not stage or delete sandbox placeholder files); untrusted data: keep out of script dirs, restricted unpickling (done). Give the user brief progress updates.

## 2. Key Technical Concepts
Multi-unit spike data (96 Utah channels, vlPFC), local-global paradigm; OLS population axes with 10-fold CV, balanced over 8 trial types (main; Table S2 legend) or 4 cells (V2, code); AUROC with 100-label-shuffle cluster test (|t|>3); multinomial/logistic regression (L2 C=1, no intercept); type II ANOVA; Holm-Sidak vs BH (O1); participation ratio; seeds `zlib.crc32(b"bellet-2021/<claim id>")` plus 1000/2000/3000/4000; restricted unpickler; ranged streaming of a zip on Figshare; entry.py lock/check/run/handover.

## 3. Files and Code Sections
Created by me in `entries/bellet-2021/` (nothing pre-existing in the repo has been modified; nothing deleted):
- `localglobal.py`: restricted unpickler loader `Monkey(name)`, `trial_table`, `bin_trials` (5 ms counts), `rates_gauss` (M1), `rates_moving` (S5 rates), `mean_rate`, `zscore`, `fit_axes`, `project_*`, `auroc`, `cluster_test`, `Curve`, `Prepared` (`axes_before`, `axes_after`, `held_out`, `curve`, `session_mean`), `seed_of`, `SEED_STEPS`.
- `claims_mua.py`: one function per MUA claim returning (outcome, lines, values), plus `report(claim, f, data, title, seeds, **kw)` and `print_range`.
- `claims_more.py`: position decoder, reactivation, incomplete trials, `participation` (JUST refactored to compute permutations once and to pass small arrays via `_pr_a_data`/`_pr_a_session(first, block, ..., F, bl, bg, seed)`; **the refactored version has NOT been run yet**; numbers should be unchanged), single-unit `load_units`, `anova2`, `types`, `variables`.
- `control.py`: Figshare control loader `load()`, decoders (`deviance_decoder`, `change_decoder`), claim functions (`three_contrasts`, `against_new`, `change_claim`, `declines`, `diverse`), uses `images` argument in `decoder`.
- `requirements.in`: aiohttp, fsspec, h5py, joblib, matplotlib, numpy, pandas, requests, scikit-learn, scipy, statsmodels.

Development files in `$TMPDIR/w` (=/tmp/claude-1001/w; venv `$TMPDIR/v`, activate it in each shell; set OMP_NUM_THREADS=1): `cells_main.py` and `cells_ctl.py` define notebook cells as a list `cells` of ('md'|'code', source, tags) with markdown placeholders `@@<claim id>@@` (conclusion after each claim cell), `@@HEADER@@`, `@@SUMMARY@@`, `@@CTLHEADER@@`, `@@CTLSUMMARY@@`; `dev.py <cells file>` runs the code cells on cached data (`A11.mk`, `H07.mk`, `su.pkl`, `ctl.pkl`, `ctl.npy`); outputs in `main.out`, `ctl.out`; figures `cells_main.py0.png`, `cells_ctl.py0.png`. Claim cells are tagged `claim:<id>`, finding cells `finding-no-eye-position`, `finding-ppc-empty-sessions`, `finding-shared-spikes`, `finding-missing-item-rows`, `finding-time-units`, `finding-block-codes`, `finding-single-unit-sessions`; data check cells tagged `sanity`. The paper's code was fetched to `$TMPDIR/code/*/`.

Format notes: `entry.yaml` needs schema_version 1, name, type reproduction, title, description, license Apache-2.0, notebooks (path, title, runtime_minutes), helpers list, related (id `ebrains:cj9n-6cz/v1` relation uses_data, plus Figshare control data; `doi:10.1101/2021.10.04.463064` relation reproduces). Attempt record `attempts/bellet-2021-01.yaml`: schema_version 3, id, datasets [archive ebrains, id as in papers/datasets/bellet-2021.yaml `cj9n-6cz`, version v1, doi 10.25493/CJ9N-6CZ, relation primary], paper, date, entry, provenance (kind, accountable, agent{harness, model, protocol}, runner{platform,url}), inputs [{what, source}], outcomes [{claim, outcome, blocked_by, notebook, output, measured (numbers in order of expected), deviations, assumed, seed_sensitive, notes}], findings [{kind, about, severity, statement, notebook, output}]. Blocked outcomes need blocked_by and notes; assumed needs deviations. `questions/bellet-2021.yaml`: header comment, `dataset: ebrains:...`, `paper:`, `questions:` list with claim, asked, question, passage, why. README.md of the entry has a claims table and, because some outcomes are not/partially reproduced, README and notebook summary must carry: "A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method."

## 4. Errors and fixes
- venv not active (fsspec missing): activate it. - `C` name clash with patsy in dev script: deleted from globals. - dev harness patched `lg.Monkey` before unpickling: load first, then patch. - KG search API times out (504): use DataCite metadata instead (version "v1" in the title, issued 2024-02-13; descriptor says "first version").
- `finding-time-units` cell prints a misleading "next item 4.067" for A11 (uses the first rows, trial incomplete): must be replaced by the median onset interval of completed trials (0.6 s).
- Main figure legend overlaps the curves in panel 1: move it (e.g. to the upper right of the Global context panel).

## 5. Problem Solving: checks run and results
Outcomes under each claim's own seed (dev run 05:18 to 05:38 UTC on cached data streamed from the archives; not yet through entry.py):

| Claim | Outcome | Key numbers (five-seed notes) |
|---|---|---|
| tables2-trial-counts | not_reproduced by criterion as written (0/16 totals match with habituation) | without the 50 habituation trials per block, all 16 session totals match exactly and trial types match too (only the first cells spot-compared against the table) → **question for a reader**: Table S2 excludes habituation (e.g. 935 vs 735) |
| fig2d-selectivity-types | partially_reproduced | Holm-Sidak subsampled 25.3/5.6/36.8/32.4% (2 of 4 in tolerance), 70 neurons (11,11,10,12,13,13); BH 52.5/10.4/28.6/8.5 (0 of 4); same in 5 seeds |
| fig2-selectivity-variables | reproduced | HS: stim x local 25.1, local x global 4.7, stim x global 3.2, stim 16.3, local 17.5, global 1.5; order holds under both; outside tolerance: local x global, stimulus alone |
| figs2-informative-channels | not_reproduced | at most 2 of 6 first (A11 local 11, H07 local 19, peak bin, from 0); other named ranks 2 to 45 from 0; all seeds |
| fig3af-stimulus-identity | partially_reproduced | item peaks A 0.955,0.968,0.970,0.830; H 0.926,0.930,0.929,0.866; last period 10/12 and 11/12 bins; xY alone peaks 0.716 and 0.822; variant xx\|xx alone would be reproduced |
| fig3bg-serial-position | reproduced | A 0.697,0.407,0.344,0.514; H 0.642,0.319,0.299,0.428 (chance 0.25); V4 variant partial |
| fig3bg-first-item-reactivation | reproduced | (a) +0.295 (6/6), +0.227 (10/10); (b) +0.339, +0.240 |
| figs3-last-item-incomplete-trials | reproduced | reading (a) all six higher (A .188/.079,.266/.158,.379/.280; H .153/.117,.215/.173,.327/.224); (b) fails for item 3 in A and all in H |
| fig3ch-global-context | reproduced | pre-onset AUROC A 0.643-0.648, H 0.623-0.628; 72/72 bins; block decoding could include slow drift (label shuffles ignore it) |
| tables3-s4-context-channels | reproduced | Holm-Sidak + test trials 8 of 8: A 59.0,12.0,7.2,4.8; H 21.8,6.9,3.5,3.4; HS all trials 3 of 8; BH 0 of 8 |
| figs4ab-example-channels | reproduced | 4 of 4 numbered from 0 (HS test trials, BH both) |
| fig3di-local-deviance | reproduced | peaks 0.992 at 0.200 s, 0.921 at 0.175 s |
| figs4gh-unpredicted-local-deviants | reproduced | peaks 0.726, 0.592; A 5.26 vs 7.15, H 2.58 vs 3.11 |
| fig3ej-global-deviance | reproduced, **seed_sensitive** (R,P,R,P,R) | 0.712 at 0.550 s, 0.651 at 0.475 s; peak times over seeds A 0.525-0.575, H 0.475-0.525 |
| fig3ej-biphasic | reproduced | all seeds; opposite signs hold in reading (b) both, (a) H only |
| figs4cd-global-deviance-by-sequence | reproduced, **seed_sensitive** (R,R,P,R,R) | first sig. bin xY/xx: A 0.050/0.100, H 0.100/0.175 |
| figs4ef-cross-condition | partially_reproduced, **seed_sensitive** (P,R,P,R,P) | A balanced (a) cluster 0.550-0.650 misses 0.3-0.5; (b) 0.500-0.675; H both overlap |
| figs4gh-local-axis-no-global | reproduced | no late cluster above 0.5; max A 0.468, H 0.587; H early cluster 0.125-0.325 |
| figs5ab-eye-velocity-local, figs5ab-eye-velocity-global, figs5ab-deviance-without-eye-movements | blocked data_missing | no eye position in any file; Figshare 24311767 lists the same four file names and sizes |
| participation-ratio | partially_reproduced | (b) 12 of 16 within 10% (A 74-75,71,73-74,73-74,72-74,70,71-72,71-72; H 72-74,70-71,67-68,70-71, items 55-61 below paper's 66-70); (a) 0 of 16 |
| figs5cd-interactions-main-effects | partially_reproduced | all significant; stimulus peaks drop 12.8% (A) and 11.3% (H), others 2.1-9.2%; V6 variant H global -12.8% |
| figs5cd-interactions-decoded | reproduced | all six significant, peaks A .888,.862,.627; H .636,.845,.658 |
| fig4a-d-context-after-any-trial | reproduced | 72/72 bins everywhere; AUROC 0.581 to 0.749 |
| fig4ef-context-weakened | reproduced, **seed_sensitive** (R,P,R,R,R) | p 0.023, 0.00023, 7.2e-14, 0.00023; diffs +0.085,-0.157,+0.180,-0.079; variant with isolated deviants (n 69-119) only H07 xx significant |
| fig4ef-context-restored | reproduced | trial 3 none weaker; trial 2 H07 xx still weaker p 0.0076; isolated variant H07 xx trial 3 p 0.016 |
| fig4gh-habituation-slope | partially_reproduced | (a) 0.0127 and 0.0064 (paper 0.0069, 0.0031), Z 8.15 and 9.60; V2 Z 8.84 and 8.76 vs paper 8.87 and 8.65, slopes about 2x: constant scale factor of unknown origin |
| fig4ij-context-on-deviance-axis | reproduced | pooled/average mean AUROC A .569/.569, H .558/.562 |
| fig4ij-rare-xx-extra-deviation | reproduced | A +1.259 vs own +0.002 and xY\|xY +0.064; H +0.214 vs +0.187 and -0.344 (H margin small, 0.027-0.073 over seeds) |
| fig5-generalization-context / local / global | reproduced (all) | different-pair peaks: context .566/.521; local .979/.867; global .605/.545 |
| fig6b-deviance-decoder | reproduced | .751,.684,.667 |
| fig6c-deviance-not-adaptation | reproduced | .613, clusters .12-.38,.45-.47,.51-.54 |
| figs6-change-decoder | reproduced | .783,.695,.665,.604 |
| fig6a-change-response-declines | reproduced | peak reading .650,.585,.568,.551 falls every step; mean reading .556,.532,.516,.523 does not |
| fig6d-diverse-mua | reproduced | lowest ch 23,54,18 fire less p<.001; highest five fire more; 22 more / 3 less of 96 |

Control claims are `data: elsewhere` (Figshare 10.6084/m9.figshare.24311929.v1, control.zip 7.35 GB); all five same outcome in five seeds.

Other checks: my `anova2` matches statsmodels to all digits (pass); control load: 8895 stimuli, 948 images, 757 and 567 images, photodiode counts equal log counts 4337 and 4558 (pass; load 245 s, peak 4.5 GB); Monkey load 23 s (H07), 42 s (A11), peak about 5.8 GB; clock check: local deviance at chance before the last onset, half-rise 0.05-0.10 s in all 16 sessions (pass); reward median 0.378/0.390 s after last onset (Methods 0.4); no PFC/PPC shared trains in first 400 trials per session; no silent PFC channels; first 50 trials per block all frequent. Table S3 value check: with channel numbered from 1 and a window of 0 to 1.5 s the means and T nearly match (e.g. 4.44/6.55 T -8.13 vs paper 4.44/6.49 T -7.97; the claims' 0 to 1.8 s gives 4.14/6.29 T -8.70), so the paper probably averaged onset of item 1 to offset of item 3; show 0 to 1.5 s as a variant in the tables3-s4 section and note it (criterion 0 to 1.8 s stays).

Findings to record (data): no eye position (data_missing, major); PPC_MU empty in A11 20200306 and H07's five 2020 sessions, and H07 PPC in same sessions though the descriptor says separate sessions (data_missing, major); channel pairs sharing spikes (A11 20200311 10/12 90%; H07 e.g. 18/53, 22/24 93%, 57/94 89%, in 8 of 10 sessions) though descriptor says simultaneous events were excluded (major); 5 completed trials lacking an item row (4 A11, 1 H07; format/metadata, minor); descriptor says ms and time zero 1000 ms before first stimulus, values are seconds from each item onset -0.4 to 1.6 (metadata_error, minor); blockType codes 0-3 undocumented = aa,aB,bb,bA (metadata_insufficient, minor); H07 single units lack session 20191127 (minor); fifth block of 57 trials in A11 20200312 undocumented (minor; no own cell yet); descriptor's band 500-6000 Hz FIR vs paper 600-3000 Hz Butterworth (minor). Findings (paper): code uses Holm-Sidak where Methods cite FDR and data support Holm-Sidak (code_mismatch); 6 vs 7 sessions for monkey A (paper_inconsistency); slope scale factor about 2 (methods_unavailable, question to authors); class balance in the cross-condition decoder (methods_unavailable); definition of "most informative" channel (methods_unavailable); participation ratio Methods definition gives far lower values than the code's (code_mismatch); figure channel numbering from 0 vs tables from 1; Figure 6 code reuses the trial number across log files (code_mismatch, minor; I number trials uniquely).

Code/design notes for deviations: 8-type balance main; global SOA rules of the control from code (0.6 rounded to 1 decimal for training, 2 for tests); aborted trials read by mean of ten fold decoders; missing item row filled from previous row; for claims resting on a choice consider `assumed: true` (e.g. figs4ef needs both readings so partial by its criterion).

## 6. All user messages
- One task message (the full request summarised in section 1, with verbatim constraints), accompanied by context reminders (git status; attribution lines for commits/PRs, not needed since no commits are to be made).
- The text of the dataviz skill was loaded after I invoked it (not a user request). Its default colours in use: `#257de0`, `#f47230`, `#00b894`, `#f2a600`.
- The present request for a text-only summary: "Respond with TEXT ONLY. Do NOT call any tools."

## 7. Pending Tasks
1. Edit `cells_main.py`: fix the finding-time-units cell and the legend; add the 0 to 1.5 s Table S3 variant; optionally a fifth-block finding cell; optionally let `channel_tests` take the window.
2. Re-run the refactored `participation` once and confirm its numbers match (12 of 16 etc.).
3. Write the markdown for all placeholders (headers with version choice: v1, the only version found; claims table with tested/blocked, blocked eye claims; "**Result: ...**" conclusions backed by printed numbers; summaries with the failure sentence, deviations, dataset findings), then a builder that writes `reproduce_bellet_2021.ipynb` and `control_experiment.ipynb` (kernelspec python3, tags in metadata, no outputs).
4. Write entry.yaml, README.md; `python tools/entry.py lock entries/bellet-2021`, then `all` (estimate: main about 13 to 17 min, control about 20 to 24 min); read executed copies in `executed/bellet-2021/` and confirm conclusions match the numbers.
5. Write `attempts/bellet-2021-01.yaml` and `questions/bellet-2021.yaml` (Table S2 question); re-run `check`.
6. `python tools/entry.py handover entries/bellet-2021`; final report. Do not commit or push.

## 8. Current Work
I had just run both dev notebooks end to end (no tracebacks), refactored `participation` in `claims_more.py`, viewed both figures, read all outputs, and tested the Table S3 window. Last clock reading 05:38 UTC, with a few short commands after it; well before the 09:03 cut-off.

## 9. Optional Next Step
Apply the small cell fixes, re-run the participation cell, then write the conclusions and build the notebooks. My last stated aim was: "Two things to settle. The first row of Table S3 (4.44 / 6.49) is close to mine but not equal, which may mean 'averaged over the first three stimuli' means the 300 ms stimulus periods. I'll test that against several rows, and read the remaining outputs." (Settled: stimulus periods alone do not match; 0 to 1.5 s is the closest window.) This continues the user's "Do steps 1 to 5 of the Author section of the protocol, then run `python tools/entry.py handover entries/<name>` (step 6)."

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/a16fc4d6-1fbf-49d4-81bc-2e673b432332.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.

**Agent calls Bash**

```bash
date -u; grep -n "names dataset" -B25 tools/entry.py | head -60; grep -n -i "cj9n" entries/bellet-2021/*.py | head; cd $TMPDIR/w; grep -n "tables3\|channel_tests" cells_main.py; grep -n "def channel_tests" -A45 entries/bellet-2021/claims_mua.py
```

```
Tue Dec 22 05:42:05 UTC 2026
219-    # Datasets are related as <archive>:<id>/<version> (docs/archives/<archive>.md); papers as doi:, entries as entry:.
220-    used = [r["id"].split(":", 1)[1].partition("/")
221-            for r in entry.get("related", []) if not r["id"].startswith(("doi:", "entry:"))]
222-    archives = {r["id"].split(":", 1)[1].partition("/")[0]: r["id"].split(":", 1)[0]
223-                for r in entry.get("related", []) if not r["id"].startswith(("doi:", "entry:"))}
224-    dandisets = [d for d, _, _ in used]
225-    versions = {d: v for d, _, v in used}
226-    if entry.get("type") in ("orientation", "reproduction"):
227-        if not dandisets:
228-            report.error(rel / "entry.yaml", "an orientation or reproduction entry must relate to a dataset")
229-        for d, v in versions.items():
230-            if not v:
231-                report.error(rel / "entry.yaml", f"pin the version of dataset {d}, as {archives[d]}:{d}/<version>")
232-    helper_code = "\n".join((entry_dir / h).read_text() for h in helpers if (entry_dir / h).is_file())
233-
234-    for name in [n for n in listed if n in present]:
235-        path = entry_dir / name
236-        nb = nbformat.read(path, as_version=4)
237-        if any(c.cell_type == "code" and (c.get("outputs") or c.get("execution_count")) for c in nb.cells):
[... 58 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n "def mean_rate" -A14 entries/bellet-2021/localglobal.py; grep -n "def tables3\|def context_channels" -A45 entries/bellet-2021/claims_mua.py | head -90; nproc; free -g | head -2; ls -la entries/bellet-2021; cat .gitignore
```

```
186:def mean_rate(counts, lo, hi):
187-    a, b = int(round((lo - T0) / FINE)), int(round((hi - T0) / FINE))
188-    return counts[:, :, a:b].sum(2, dtype=np.float32) / (hi - lo)
189-
190-
191-def zscore(r, sess, ref=None):
192-    """M2: each channel over all completed trials and bins of its session (of ref, when given)."""
193-    ref = r if ref is None else ref
194-    out = np.empty_like(r, dtype=np.float32)
195-    for k in np.unique(sess):
196-        i = sess == k
197-        mu = ref[i].mean((0, 2), dtype=np.float64)[None, :, None]
198-        sd = ref[i].std((0, 2), dtype=np.float64)[None, :, None] + 1e-5
199-        out[i] = (r[i] - mu) / sd
200-    return out
58:def context_channels(ms, seed=None):
59-    exp = {"A11": (64, 12, 8, 4), "H07": (22, 6, 3, 3)}
60-    tol = {"A11": (6.4, 1.2, 1, 1), "H07": (2.2, 1, 1, 1)}
61-    lines, best, vals = [], [], {}
62-    for how in CORR:
[... 105 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import os
p='entries/bellet-2021/localglobal.py'; s=open(p).read()
s=s.replace('KG_ID = ','DATASET = "ebrains:cj9n-6cz/v1"\nKG_ID = ',1); open(p,'w').write(s)
p='entries/bellet-2021/claims_mua.py'; s=open(p).read()
s=s.replace('def channel_tests(m, how, trials):','def channel_tests(m, how, trials, end=LAST):',1)
s=s.replace('(LAST, LAST + 0.3), (0, LAST)))','(LAST, LAST + 0.3), (0, end)))',1); open(p,'w').write(s)
E
cat $TMPDIR/w/dev.py; sed -n 140,165p $TMPDIR/w/cells_main.py; grep -n "participation" $TMPDIR/w/cells_main.py; grep -n -i "block" $TMPDIR/w/cells_main.py | head -30; grep -n "def report" -A25 entries/bellet-2021/claims_mua.py
```

```
import sys,os,pickle,time,traceback
sys.path.insert(0,'entries/bellet-2021')
import matplotlib; matplotlib.use('Agg')
W=os.environ['TMPDIR']+'/w/'
g={'__file__':W+sys.argv[1]}; exec(open(W+sys.argv[1]).read(),g)
import localglobal as lg, claims_more as more, control as ctl, pandas as pd, numpy as np
_mk={n:pickle.load(open(W+n+'.mk','rb')) for n in ('A11','H07')} if 'main' in sys.argv[1] else {}
lg.Monkey=lambda n: _mk[n]
more.load_units=lambda n: pickle.load(open(W+'su.pkl','rb'))
ctl.load=lambda: (pd.read_pickle(W+'ctl.pkl'),np.load(W+'ctl.npy'),['cached'])
import matplotlib.pyplot as plt
n=[0]
def sv(): plt.savefig(W+sys.argv[1]+f'{n[0]}.png',dpi=80); n[0]+=1; plt.close()
plt.show=sv
ns={'__name__':'__nb__'}
for k,s,tags in g['cells']:
    if k!='code': continue
    t=time.time(); print('\n#### CELL',tags)
    try: exec(s,ns)
    except Exception: traceback.print_exc(file=sys.stdout)
[... 62 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . ../v/bin/activate; export OMP_NUM_THREADS=1
python - <<'E'
s=open('cells_main.py').read()
a='''x = mua.channel_tests(ms[0], "Holm-Sidak", "test")
print("Table S3, first row (session 1, channel 1): xx 4.44, xY 6.49 spikes/s, T -7.97. Here:", x["means"][0, 0].round(2), x["T"][0, 0].round(2))'''
assert a in s
s=s.replace(a,'''print("Table S3, first row (monkey A, session 1, channel 1): xx 4.44, xY 6.49 spikes/s, T -7.97. Here:")
for end in (1.8, 1.5):
    x = mua.channel_tests(ms[0], "Holm-Sidak", "test", end)
    print(f"  mean rate over 0 to {end} s:", x["means"][0, 0].round(2), "T", x["T"][0, 0].round(2), "; context channels per session", [round(float(mua.channel_tests(m, "Holm-Sidak", "test", end)["sig"].sum(1).mean()), 1) for m in ms])''')
open('cells_main.py','w').write(s)
t=open('dev.py').read().replace("    if k!='code': continue","    if k!='code' or (len(sys.argv)>2 and tags and str(tags[0]).startswith('claim:') and not any(a in tags[0] for a in sys.argv[2:])): continue")
open('dev.py','w').write(t)
E
time python -I -c "1"; time python dev.py cells_main.py tables3 participation > p.out 2>&1; grep -v "^$" p.out | cut -c1-900
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; grep -A45 "participation-ratio |" main.out | cut -c1-700 | head -60; date -u
```

```
real	0m0.013s
user	0m0.010s
sys	0m0.003s

real	1m42.573s
user	3m10.169s
sys	0m7.529s
#### CELL []
loaded in 11 s from https://data-proxy.ebrains.eu/api/v1/public/datasets/c1f8fad9-0ea8-4a15-aace-e1c11c418f10/
[11s]
#### CELL ['sanity']
A11: 6 sessions, 30534 items, 5735 completed and 4138 aborted trials, 96 channels, columns ['PFC_MU', 'PPC_MU', 'PFC_SU', 'PPC_SU', 'TrialID', 'ItemID', 'StimID', 'StimName', 'StimOn', 'blockID', 'blockType', 'date', 'StimDur', 'ISIDur', 'RewardOn']
  spike times -0.400 to 1.600 around each item onset (77427600 entries; one spike is in the rows of several items)
  mean rate 13.3 spikes/s per channel, per session [12.8, 13.9, 14.4, 12.6, 13.4, 12.7]; most spikes in one 5 ms bin 6
  onset interval (last minus first onset, over 3): median 0.6000 s, 1st to 99th percentile 0.6000 to 0.6057, largest 0.6057
  reward 0.378 s after the last onset (range 0.346 to 0.403), given on 85% of completed trials; Methods: 100 ms after the offset, so 0.4 s
  the first 50 completed trials of every block hold no rare sequence: True; share of rare sequences among the others 0.187 (Methods: 0.20)
  image pairs: {np.str_('20200226'): 'chair/teapot', np.str_('20200228'): 'bush/fish', np.str_('20200305'): 'blue/orange', np.str_('20200306'): 'chair/teapot', np.str_('20200311'): 'bird/bulldozer', np.str_('20200312'): 'bush/fish'}
H07: 10 sessions, 39649 items, 9266 completed and 1308 aborted trials, 96 channels, columns ['PFC_MU', 'PPC_MU', 'PFC_SU', 'PPC_SU', 'TrialID', 'ItemID', 'StimID', 'StimName', 'StimOn', 'blockID', 'blockType', 'date', 'StimDur', 'ISIDur', 'RewardOn']
  spike times -0.400 to 1.600 around each item onset (19151035 entries; one spike is in the rows of several items)
[... 152 more lines not kept]
```

```
participation-ratio | seed 1196181273: partially_reproduced
  (b) BH, A11: stimulus 74 [73], context 71 [72], local 73 [72], global 74 [74], item 1 74 [74], item 2 70 [72], item 3 72 [74], item 4 72 [72]; global at the local peak bin, as the code: 71
  (a) BH, A11: stimulus 51 [73], context 22 [72], local 56 [72], global 11 [74], item 1 33 [74], item 2 13 [72], item 3 12 [74], item 4 24 [72]
  (b) BH, H07: stimulus 72 [74], context 70 [73], local 67 [69], global 70 [69], item 1 59 [70], item 2 55 [70], item 3 54 [67], item 4 58 [66]; global at the local peak bin, as the code: 68
  (a) BH, H07: stimulus 52 [74], context 28 [73], local 43 [69], global 12 [69], item 1 31 [70], item 2 20 [70], item 3 17 [67], item 4 19 [66]
    (a) BH: 0 of 16 within 10%
    (b) BH: 12 of 16 within 10%
  (b) Holm-Sidak, A11: stimulus 75 [73], context 71 [72], local 74 [72], global 73 [74], item 1 72 [74], item 2 70 [72], item 3 71 [74], item 4 71 [72]; global at the local peak bin, as the code: 70
  (a) Holm-Sidak, A11: stimulus 51 [73], context 18 [72], local 55 [72], global 10 [74], item 1 26 [74], item 2 8 [72], item 3 7 [74], item 4 19 [72]
  (b) Holm-Sidak, H07: stimulus 74 [74], context 71 [73], local 68 [69], global 71 [69], item 1 60 [70], item 2 61 [70], item 3 55 [67], item 4 59 [66]; global at the local peak bin, as the code: 72
  (a) Holm-Sidak, H07: stimulus 53 [74], context 22 [73], local 42 [69], global 8 [69], item 1 28 [70], item 2 15 [70], item 3 14 [67], item 4 18 [66]
    (a) Holm-Sidak: 0 of 16 within 10%
    (b) Holm-Sidak: 12 of 16 within 10%
Outcome under the five seeds: partially_reproduced, partially_reproduced, partially_reproduced, partially_reproduced, partially_reproduced
  ('a', 'BH'):  range of the measured values over the seeds: 50.36 to 52.81; 22.36 to 24.55; 54.87 to 56.47; 9.514 to 11.82; 32.75 to 34.8; 12.52 to 15.94; 9.7 to 12.27; 21.22 to 25.59; 51.56 to 57.33; 21.71 to 27.75; 40.92 to 43.66; 11.79 to 14.35; 30.54 to 35.37; 15.29 to 20.04; 11.35 to
[... 33 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n "def entry_hash" -A28 tools/entry.py; grep -n "max-minutes\|\"--timeout\"" tools/entry.py; cat tools/protocol.sh | head -5; cd $TMPDIR/w; grep -n "n_jobs\|Parallel" entries/bellet-2021/*.py | head -20; grep "^\[[0-9]*s\]" main.out | tr -d '[]s' | sort -n | tail -12 | tr '\n' ' '; grep "^\[[0-9]*s\]" ctl.out | tr '\n' ' '
```

```
601:def entry_hash(entry_dir: Path) -> str:
602-    """A hash of everything a run of the entry's notebooks reads from the repository: every file of the entry (its
603-    notebooks, helpers, lock and entry.yaml, which names the Python and the dataset versions), the packages `run`
604-    adds, and RUN_VERSION. Two runs from the same hash execute the same code on the same data versions."""
605-    import hashlib
606-    h = hashlib.sha256(f"run {RUN_VERSION}; harness {' '.join(HARNESS)}; python {python_of(entry_dir)}\n".encode())
607-    for path in sorted(p for p in entry_dir.rglob("*") if p.is_file()):
608-        rel = path.relative_to(entry_dir)
609-        if any(part in ("__pycache__", ".ipynb_checkpoints", ".venv") or part.endswith(".pyc") for part in rel.parts):
610-            continue
611-        h.update(f"{rel.as_posix()}\0{file_hash(path)}\n".encode())
612-    return h.hexdigest()
613-
614-
615-def reusable(entry_dir: Path, output_dir: Path, max_minutes: float) -> dict | None:
616-    """The stamp of executed copies that a run now would only make again: made from this hash, each copy still as
617-    the run left it, each within the time limit asked for now, and not older than REUSE_DAYS. Else None."""
618-    try:
619-        stamp = json.loads((output_dir / STAMP).read_text())
620-        entry = yaml.safe_load((entry_dir / "entry.yaml").read_text())
[... 27 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; grep -v "^$" main.out | sed -n '/claim:tables2/,/claim:tables3/p' | cut -c1-420
```

```
#### CELL ['claim:tables2-trial-counts']
A11
with habituation
col_0     aB|aB  aB|aa  aa|aB  aa|aa  bA|bA  bA|bb  bb|bA  bb|bb  total  Table S2
date                                                                             
20200226    188     28     22    212    208     38     34    205    935       735
20200228    199     34     52    200    325     44     53    222   1129       929
20200305    189     32     41    176    183     27     27    222    897       697
20200306    186     39     38    202    187     35     33    180    900       700
20200311    181     26     30    190    172     34     36    179    848       648
20200312    248     35     26    195    234     30     45    213   1026       776
A11
without habituation
col_0     aB|aB  aB|aa  aa|aB  aa|aa  bA|bA  bA|bb  bb|bA  bb|bb  total  Table S2
date                                                                             
20200226    138     28     22    162    158     38     34    155    735       735
20200228    149     34     52    150    275     44     53    172    929       929
20200305    139     32     41    126    133     27     27    172    697       697
20200306    136     39     38    152    137     35     33    130    700       700
20200311    131     26     30    140    122     34     36    129    648       648
[... 116 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; grep -v "^$" main.out | sed -n '/claim:figs4ab/,/claim:participation/p' | cut -c1-420
```

```
#### CELL ['claim:figs4ab-example-channels']
figs4ab-example-channels | seed 153122649: reproduced
  BH, test trials, from 0: 4 of 4. A11 ch 54 (xY): 1 sessions, xx 9.2 xY 11.2 sp/s, T -8.3; A11 ch 18 (xx): 2 sessions, xx 30.5 xY 21.9 sp/s, T 17.3; H07 ch 45 (xY): 1 sessions, xx 3.7 xY 7.2 sp/s, T -11.7; H07 ch 18 (xx): 2 sessions, xx 2.2 xY 1.7 sp/s, T 5.1
  BH, test trials, from 1: 2 of 4. A11 ch 54 (xY): 2 sessions, xx 16.1 xY 18.7 sp/s, T -5.9; A11 ch 18 (xx): 1 sessions, xx 41.5 xY 38.9 sp/s, T 3.6; H07 ch 45 (xY): 0 sessions; H07 ch 18 (xx): 0 sessions
  BH, all trials, from 0: 4 of 4. A11 ch 54 (xY): 1 sessions, xx 9.0 xY 10.9 sp/s, T -8.8; A11 ch 18 (xx): 2 sessions, xx 30.1 xY 21.7 sp/s, T 19.4; H07 ch 45 (xY): 2 sessions, xx 3.7 xY 7.5 sp/s, T -14.5; H07 ch 18 (xx): 3 sessions, xx 2.2 xY 1.6 sp/s, T 6.8
  BH, all trials, from 1: 2 of 4. A11 ch 54 (xY): 1 sessions, xx 16.8 xY 19.0 sp/s, T -6.3; A11 ch 18 (xx): 1 sessions, xx 41.5 xY 38.9 sp/s, T 3.9; H07 ch 45 (xY): 0 sessions; H07 ch 18 (xx): 0 sessions
  Holm-Sidak, test trials, from 0: 4 of 4. A11 ch 54 (xY): 1 sessions, xx 9.2 xY 11.2 sp/s, T -8.3; A11 ch 18 (xx): 2 sessions, xx 30.5 xY 21.9 sp/s, T 17.3; H07 ch 45 (xY): 1 sessions, xx 3.7 xY 7.2 sp/s, T -11.7; H07 ch 18 (xx): 2 sessions, xx 2.2 xY 1.7 sp/s, T 5.1
  Holm-Sidak, test trials, from 1: 0 of 4. A11 ch 54 (xY): 0 sessions; A11 ch 18 (xx): 0 sessions; H07 ch 45 (xY): 0 sessions; H07 ch 18 (xx): 0 sessions
  Holm-Sidak, all trials, from 0: 3 of 4. A11 ch 54 (xY): 1 sessions, xx 9.0 xY 10.9 sp/s, T -8.8; A11 ch 18 (xx): 0 sessions; H07 ch 45 (xY): 2 sessions, xx 3.7 xY 7.5 sp/s, T -14.5; H07 ch 18 (xx): 3 sessions, xx 2.2 xY 1.6 sp/s, T 6.8
  Holm-Sidak, all trials, from 1: 1 of 4. A11 ch 54 (xY): 1 sessions, xx 16.8 xY 19.0 sp/s, T -6.3; A11 ch 18 (xx): 0 sessions; H07 ch 45 (xY): 0 sessions; H07 ch 18 (xx): 0 sessions
[5s]
#### CELL ['claim:fig3bg-serial-position']
fig3bg-serial-position | seed 321120507: reproduced
  A11 xx trials: probabilit
[... 144 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; grep -v "^$" main.out | sed -n '/claim:figs5cd-interactions-decoded/,$p' | cut -c1-420; echo =====CTL; grep -v "^$" ctl.out | cut -c1-420
```

```
#### CELL ['claim:figs5cd-interactions-decoded']
figs5cd-interactions-decoded | seed 532380361: reproduced
  A11 local x global: significant above 0.5 -0.050 to 0.000, 0.110 to 1.280, 1.320 to 1.400 s; peak 0.888 at 0.150 s (sessions 0.83 to 0.95)
  A11 stimulus x local: significant above 0.5 -0.050 to 1.400 s; peak 0.862 at 0.230 s (sessions 0.75 to 0.98)
  A11 stimulus x global: significant above 0.5 -0.050 to -0.020, 0.010 to 0.030, 0.110 to 0.430, 0.450 to 0.750, 0.770 to 0.920, 0.950 to 0.980, 1.000 to 1.020, 1.080 to 1.200, 1.220 to 1.290, 1.330 to 1.400 s; peak 0.627 at 0.310 s (sessions 0.57 to 0.69)
  H07 local x global: significant above 0.5 -0.030 to 0.310, 0.330 to 1.090, 1.120 to 1.400 s; peak 0.636 at 0.150 s (sessions 0.54 to 0.79)
  H07 stimulus x local: significant above 0.5 -0.050 to 1.400 s; peak 0.845 at 0.240 s (sessions 0.71 to 0.95)
  H07 stimulus x global: significant above 0.5 -0.050 to 1.400 s; peak 0.658 at 0.260 s (sessions 0.55 to 0.77)
Outcome under the five seeds: reproduced, reproduced, reproduced, reproduced, reproduced
  range of the measured values over the seeds: 0.8787 to 0.8878; 0.8614 to 0.867; 0.6191 to 0.6339; 0.631 to 0.6486; 0.8371 to 0.8448; 0.6525 to 0.6725
figs5cd-interactions-decoded | variants V6 and V1 | seed 532380361: reproduced
  A11 local x global: significant above 0.5 -0.075 to 1.400 s; peak 0.916 at 0.175 s (sessions 0.84 to 0.97)
  A11 stimulus x local: significant above 0.5 -0.075 to 1.400 s; peak 0.920 at 0.250 s (sessions 0.83 to 0.99)
  A11 stimulus x global: significant above 0.5 -0.075 to 1.400 s; peak 0.685 at 0.275 s (sessions 0.57 to 0.82)
  H07 local x global: significant above 0.5 -0.075 to 1.400 s; peak 0.675 at 0.150 s (sessions 0.54 to 0.85)
  H07 stimulus x local: significant above 0.5 -0.075 to 1.400 s; peak 0.907 at 0.250 s (sessions 0.78 to 0.99)
  H07 stimulus x global: significant above 0.5 -0.075 to 1.400 s; peak 0.727 at 0.300 s (sessions 0.57 to 0.88)
[70s]
#### CELL ['claim:fig4a-d-cont
[... 219 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import yaml
d=yaml.safe_load(open('claims/bellet-2021.yaml'))
for c in d['claims']:
    if c['id'] in('fig3af-stimulus-identity','figs2-informative-channels','figs4ef-cross-condition','tables2-trial-counts','fig3bg-first-item-reactivation','fig4ef-context-weakened','fig4gh-habituation-slope','participation-ratio','fig3ej-global-deviance','figs5cd-interactions-main-effects'): print(yaml.safe_dump(c,sort_keys=False,width=200))
E
grep -n "assumed" docs/protocol.md | cut -c1-600; cat questions/README.md 2>/dev/null | head -40; sed -n 60,75p $TMPDIR/w/cells_main.py; grep -n "^claim(\|^md(\|^code(" $TMPDIR/w/cells_main.py | cut -c1-140 | head -60
```

```
id: tables2-trial-counts
kind: link
statement: The dataset holds the recordings of Table S2, with the same number of completed trials per session, sequence and block type in both monkeys.
source: Table S2
quote: N trials per recording session and trial type. N represents number of completed trials in each recording session.
criterion: Completed trials (all four items shown) are counted per session for the 8 trial types of Table S2 (current sequence, block sequence), habituation included, since the counts of frequent trials
  exceed the 120 a block has after habituation. Sessions are matched in date order. Reproduced when all sessions of the table (6 of A11, 10 of H07) are present and every total N matches exactly; partially
  reproduced when at least half of the session totals match exactly; not reproduced otherwise. Counts by trial type are shown for every session.

id: figs2-informative-channels
statement: The channels most informative for the decoders were, in monkey A, 10 for global deviance, 11 for local deviance and 33 for the stimulus, and in monkey H, 19 for local deviance and 54 for both
  global deviance and the stimulus.
source: Figure S2 legend
quote: In monkey A, channels 10, 11 and 33 are the most informative for global, local and stimulus, repectively. In Monkey H, channel 19 is the most informative for local and 54 is the most informative
  both for global and stimulus.
criterion: The paper does not define "most informative" beyond "in the most informative channels of the decoding procedure (see Fig. 3)". Axes as in M1 to M4. Readings are (a) the channel with the largest
  absolute coefficient, averaged over folds and sessions, at the bin of maximum decoding performance of that variable (the bin the Participation ratio section uses); (b) as (a), averaged over all bins from
  0 to 1.4 s after the last onset. Each with channel numbers from 0 or from 1 (O4). Reproduced when under one combination all six assignments hold; partially reproduced when at lea
[... 294 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 300,350p docs/protocol.md; python3 - <<'E'
import yaml
d=yaml.safe_load(open('claims/bellet-2021.yaml'))
for c in d['claims']:
    if c['id'] in('figs3-last-item-incomplete-trials','fig5-generalization-context'): print(c['criterion'])
E
```

```
- `metadata_insufficient`: the data are there but cannot be interpreted or
     linked, for lack of a description, label, identifier or mapping.
   - `methods_underspecified`: neither the paper nor its code fixes the
     procedure well enough to repeat it, and no choice has a defensible basis
     (step 6; see also chance levels, under "Record the attempt").
   - `data_unreadable` and `too_large`.
   - `dataset_missing`: the claim rests on one of the paper's datasets that
     this attempt could not use; the record lists it under
     `missing_datasets`.
   - `not_runnable`: the paper's method cannot be run here, because its
     software cannot be installed in a locked environment or it cannot run
     within the time limit. Say what was tried. For an outside input that is
     public but slow to fetch, use this only when the notebook itself shows
     the fetch does not fit the limit; otherwise test the claim.
   - `other`: say what, for example too few units under the claim's own rule.

   A claim that depends on a blocked claim is blocked for the same reason.

6. Take from the paper what the claims file does not say. When a claim needs
   a method detail the claims file does not give (which trials, which subset,
[... 33 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; python3 - <<'E'
s=open('text.py').read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r("So the last item is decoded above chance but, in monkey A, below 0.9. The first one or two bins after the last onset are not above chance, because the label switches there before the response does.","So the last item is decoded above chance, but with a peak that rounds to 0.8 in monkey A, below the 0.9 the criterion asks. Decoding is also not above chance in the first one or two bins after the last onset, where the label has switched and the response has not.")
r("All five seeds and variants V1 and V6 agree.\")\nc(\"fig4a","All five seeds, and the variant with V1 and V6, agree.\")\nc(\"fig4a")
r(" Some are significant before the last onset, which fits the paper's remark on the block structure."," Some bins are significant before the last onset, where the block already predicts part of each product.")
r("Channel 10 is third for global deviance and channel 54 is second or third for the stimulus and fifth or sixth for global deviance. Channel 33 ranks from 2 to 45 for the stimulus.","Counted from 0, channel 10 ranks third or fourth for global deviance, channel 54 first to sixth for global deviance and second to sixth for the stimulus, and channel 33 second to 45th for the stimulus. Counted from 1, no named channel is first.")
r("The peaks are low (0.564 to 0.583).","The peaks are low (0.564 to 0.583), and in monkey A the AUROC is below 0.5 in other periods, late ones included.")
r("With all trials three of eight are, and with Benjamini-Hochberg none is.\"","With all trials three of eight are, and with Benjamini-Hochberg none is. The first row of Table S3 is matched more closely with rates over 0 to 1.5 s (4.44 and 6.55 spikes/s, paper 4.44 and 6.49) than over the 0 to 1.8 s of the criterion (4.14 and 6.29); with that window 11.2 and 6.6 channels are sensitive to context.\"")
r("The dataset's description says that parietal","The data descriptor says that parietal")
open('text.py','w').write(s)
E
grep -n "simultaneous\|PPC\|parietal" -i $TMPDIR/w/cells_main.py | head; grep -n "'finding-shared\|finding-shared" -B8 cells_main.py | cut -c1-300
```

```
Traceback (most recent call last):
  File "<stdin>", line 11, in <module>
  File "<stdin>", line 4, in r
AssertionError: (0, "The dataset's description says that parietal")
73:# Parietal cortex (PPC_MU): spikes per session next to those of prefrontal cortex.
75:    x = pd.DataFrame({"PFC_MU spikes": mk.pfc_counts.sum(axis=1), "PPC_MU spikes": mk.ppc_counts.sum(axis=1), "PPC channels with spikes": (mk.ppc_counts > 0).sum(axis=1)})
77:''',"finding-ppc-empty-sessions")
83-        x = mk.counts[(mk.trials.sess == s).to_numpy()].transpose(1, 0, 2).reshape(mk.nch, -1) > 0
84-        r = np.corrcoef(x.astype(np.float32))
85-        i, j = np.where(np.triu(r, 1) > 0.5)
86-        pairs = []
87-        for a, b in zip(i, j):
88-            q, o = (a, b) if x[a].sum() < x[b].sum() else (b, a)
89-            pairs.append(f"{a}/{b} {x[q][x[o]].sum() / x[q].sum():.0%} (chance {x[o].mean():.0%})")
90-        print(f"{n} {d}: {len(pairs)} pairs of {mk.nch * (mk.nch - 1) // 2}, channels from 0:", ", ".join(pairs) or "none")
91:''',"finding-shared-spikes")
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; python3 - <<'E'
def edit(f,prs):
    s=open(f).read()
    for a,b in prs:
        assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
    open(f,'w').write(s)
edit('text.py',[("So the last item is decoded above chance but, in monkey A, below 0.9. The first one or two bins after the last onset are not above chance, because the label switches there before the response does.","So the last item is decoded above chance, but with a peak that rounds to 0.8 in monkey A, below the 0.9 the criterion asks. Decoding is also not above chance in the first one or two bins after the last onset, where the label has switched and the response has not."),
("All five seeds and variants V1 and V6 agree.","All five seeds, and the variant with V1 and V6, agree."),
(" Some are significant before the last onset, which fits the paper's remark on the block structure."," Some bins are significant before the last onset, where the block already predicts part of each product."),
("Channel 10 is third for global deviance and channel 54 is second or third for the stimulus and fifth or sixth for global deviance. Channel 33 ranks from 2 to 45 for the stimulus.","Counted from 0, channel 10 ranks third or fourth for global deviance, channel 54 first to sixth for global deviance and second to sixth for the stimulus, and channel 33 second to 45th for the stimulus. Counted from 1, no named channel is first."),
("The peaks are low (0.564 to 0.583).","The peaks are low (0.564 to 0.583), and in monkey A the AUROC is below 0.5 in other periods, late ones included."),
("With all trials three of eight are, and with Benjamini-Hochberg none is.\"","With all trials three of eight are, and with Benjamini-Hochberg none is. The first row of Table S3 is matched more closely with rates over 0 to 1.5 s (4.44 and 6.55 spikes/s, paper 4.44 and 6.49) than over the 0 to 1.8 s of the criterion (4.14 and 6.29); with that window 11.2 and 6.6 channels are sensitive to context.\"")])
edit('build.py',[("The dataset's description says that parietal","The data descriptor says that parietal"),
("In 9 of 16 sessions, 1 to 8 pairs of prefrontal channels share most of their spikes, for example channels 22 and 24 (counted from 0) of H07 on 20200626, where 93% of the 5 ms bins with a spike on one also have one on the other (6% expected by chance), and","In 9 of 16 sessions, 1 to 8 pairs of prefrontal channels have spike counts in 5 ms bins that correlate above 0.5. Examples are channels 22 and 24 (counted from 0) of H07 on 20200626, where 93% of the bins with a spike on the less active channel also have one on the other (6% expected by chance), and"),
("1 to 8 pairs of prefrontal channels share more than half of their spikes, although the data\n  descriptor says simultaneous events were removed","1 to 8 pairs of prefrontal channels share most of their spikes, although the data\n  descriptor says simultaneous events were removed"),
("else [16,25]","else [13,25]")])
E
. ../v/bin/activate; python build.py && cd  && (python tools/entry.py check entries/bellet-2021 | tail; grep -nE "—|–|rather|@@" entries/bellet-2021/* attempts/bellet-2021-01.yaml questions/bellet-2021.yaml | grep -v lock | cut -c1-200)
python - <<'E'
import nbformat
nb=nbformat.read('entries/bellet-2021/reproduce_bellet_2021.ipynb',4)
print(nb.cells[0].source[:1500]); print([ (i,c.source[:400]) for i,c in enumerate(nb.cells) if c.cell_type=='markdown' and not c.source.startswith('**Result')][1:])
print(nb.cells[-1].source)
E
```

```
0 error(s)
grep: entries/bellet-2021/__pycache__: Is a directory
# Reproducing Bellet et al. (2024) from EBRAINS CJ9N-6CZ

**Paper.** Bellet ME, Gay M, Bellet J, Jarraya B, Dehaene S, van Kerkoerle T, Panagiotaropoulos TI
(2024). Spontaneously emerging internal models of visual sequences combine abstract and
event-specific information in the prefrontal cortex. *Cell Reports* 43, 113952. First posted as
[bioRxiv 2021.10.04.463064](https://doi.org/10.1101/2021.10.04.463064). The claims file was written
from the version of record with its supplement, and the paper's code
(github.com/mebellet/PFCSequenceModels, tag v1.2).

**Dataset.** [EBRAINS CJ9N-6CZ](https://doi.org/10.25493/CJ9N-6CZ), version v1, read from the EBRAINS
data proxy. It is the only published version. The paper itself cites a Figshare deposit
(10.6084/m9.figshare.24311767.v1), whose four data files have the same names and sizes in bytes.

**What it holds.** Multi-unit spike times of 96 prefrontal channels around every stimulus of the
local-global experiment, in all 6 sessions of monkey A (A11) and 10 of monkey H (H07), with isolated
neurons in separate files. It has no eye position, so three claims are blocked. The control
experiment (Figure 6) is on Figshare and is tested in `control_experiment.ipynb`.

[... 74 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; grep -lriE "abort|incomplete|n_items *==|cross.?condition" code/*/ | head; grep -rhoiE ".{80}(incomplete|aborted|cross.?condition).{80}" code/*/ | head -8 | cut -c1-250
cd w; python3 - <<'E'
s=open('cells_main.py').read(); a="after the last onset, at the same latency everywhere."; assert a in s
open('cells_main.py','w').write(s.replace(a,"after the last onset, and reaches half its peak after 0.05 to 0.10 s everywhere."))
b=open('build.py').read(); a="It is the only published version. "; assert a in b
open('build.py','w').write(b.replace(a,"It is the only version found (its record is titled v1 and no other is registered), and so the one\npinned. "))
E
. ../v/bin/activate; python build.py; cd  grep -n python entries/bellet-2021/entry.yaml; python tools/entry.py check entries/bellet-2021; date -u; time python tools/entry.py all entries/bellet-2021; date -u
```

```
code/mebellet-PFCSequenceModels-a799d3e/Figure 2_supplement.ipynb
29:python: '3.13'
0 error(s)
Tue Dec 22 05:45:20 UTC 2026
Installed kernelspec registry-bellet-2021 in executed/bellet-2021/.venv/share/jupyter/kernels/registry-bellet-2021
0 error(s)
pass  reproduce_bellet_2021.ipynb  (452 s)
pass  control_experiment.ipynb  (1097 s)

real	26m3.596s
user	67m13.485s
sys	1m48.585s
Tue Dec 22 06:11:24 UTC 2026
```

**Agent calls Bash**

```bash
cd  . $TMPDIR/v/bin/activate; python - <<'E'
import nbformat,os,re,base64
W=os.environ['TMPDIR']+'/w/'
for f,d in (('reproduce_bellet_2021','main.out'),('control_experiment','ctl.out')):
    dev=set(l.rstrip() for l in open(W+d))|set(l.rstrip() for l in open(W+'p.out'))
    nb=nbformat.read(f'executed/bellet-2021/{f}.ipynb',4); n=0
    for i,c in enumerate(nb.cells):
        if c.cell_type!='code': continue
        for o in c.outputs:
            t=o.get('text') or o.get('data',{}).get('text/plain','')
            if o.output_type=='stream' and o.name=='stderr': print('STDERR',i,t[:300])
            for l in t.split('\n'):
                n+=1
                if l.rstrip() and l.rstrip() not in dev: print(i,l[:230])
            if 'image/png' in o.get('data',{}): open(W+f'{f}_{i}.png','wb').write(base64.b64decode(o.data['image/png'])); print('fig',i)
    print(f,n,'lines')
E
python - <<'E'
import json,glob,os
for f in glob.glob(os.environ['TMPDIR']+'/code/*/*2_supp*.ipynb'):
    for c in json.load(open(f))['cells']:
        s=''.join(c['source'])
        import re
        for m in re.finditer(r'(?i)abort|incomplete|n_items *==|cross.?condition',s): print(s[max(0,m.start()-150):m.end()+150].replace('\n',' | ')); print('--')
E
grep -n "executed\|hash" tools/entry.py | sed -n '/def handover/,$p' | head; awk '/^def handover/,/^def main/' tools/entry.py | head -80; grep -n "runtime_minutes" docs/protocol.md tools/entry.py | cut -c1-300
```

```
1 loaded in 87 s from https://data-proxy.ebrains.eu/api/v1/public/datasets/c1f8fad9-0ea8-4a15-aace-e1c11c418f10/
57 <Figure size 1300x320 with 4 Axes>
fig 57
113 notebook time 7.4 min
reproduce_bellet_2021 675 lines
1 loaded in 201 s from https://ndownloader.figshare.com/files/42690244
2 20201124: 4337 stimuli in the logs, 4337 photodiode pulses
2 20201125: 4558 stimuli in the logs, 4558 photodiode pulses
4 seed 2915281107: 757 classifiers per window, 860 training trials in the first, 75 s
4 seed 2915282107: 757 classifiers per window, 860 training trials in the first, 73 s
4 seed 2915283107: 757 classifiers per window, 860 training trials in the first, 73 s
4 seed 2915284107: 757 classifiers per window, 860 training trials in the first, 73 s
4 seed 2915285107: 757 classifiers per window, 860 training trials in the first, 73 s
14 <Figure size 1000x340 with 2 Axes>
fig 14
19 seed 1923156835: 2740 training trials in the first classifier, 104 s
19 seed 1923157835: 2740 training trials in the first classifier, 104 s
19 seed 1923158835: 2740 training trials in the first classifier, 104 s
19 seed 1923159835: 2740 training trials in the first classifier, 104 s
19 seed 1923160835: 2740 training trials in the first classifier, 106 s
[... 30 more lines not kept]
```

**Agent**

Every line printed by the locked run matches the dev run, apart from the timings. Next I'll check the figures.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/reproduce_bellet_2021_57.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/control_experiment_14.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd  sed -n 351,420p docs/protocol.md; python3 - <<'E'
import yaml
a=yaml.safe_load(open('attempts/bellet-2021-01.yaml'))
for o in a['outcomes']:
    print(o['claim'],o['outcome'],len(o['notes']),o.get('deviations') and len(o['deviations']),o.get('seed_sensitive',''))
E
sed -n 505,560p docs/protocol.md; grep -n "habituation" paper/10.1101-2021.10.04.463064.txt | head -20
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  . $TMPDIR/v/bin/activate; export OMP_NUM_THREADS=1
python - <<'E'
import os
p='entries/bellet-2021/claims_mua.py'; s=open(p).read()
a='''        print_range([r[2] for r in res])
'''
assert s.count(a)==1
s=s.replace(a,a+'''        if len({r[0] for r in res}) > 1:
            print("  measured values under each seed:", "; ".join(", ".join(f"{x:.4g}" for x in r[2]) for r in res))
''')
open(p,'w').write(s)
E
grep -n "legend\|ylim" $TMPDIR/w/cells_ctl.py
cd $TMPDIR/w; python dev.py cells_main.py fig3ej-global figs4cd figs4ef fig4ef-context-weakened > q.out 2>&1; grep -A40 "claim:" q.out | grep -E "seed [0-9]|Outcome|range|measured|Trace|Error"
cd - >/dev/null; sed -n 560,640p docs/protocol.md; python - <<'E'
import json
s=json.load(open('schemas/attempt.schema.json')); d=s.get('$defs') or s.get('definitions') or {}
f=s['properties']['findings']; print(json.dumps(f)[:3000])
E
sed -n '/^findings/,$p' attempts/fouke-2025-01.yaml | head -40
```

```
79:    z.legend(frameon=False)
fig3ej-global-deviance | seed 1474425035: reproduced
Outcome under the five seeds: reproduced, partially_reproduced, reproduced, partially_reproduced, reproduced
  range of the measured values over the seeds: 0.525 to 0.575; 0.475 to 0.525
  measured values under each seed: 0.55, 0.475; 0.575, 0.475; 0.55, 0.5; 0.575, 0.525; 0.525, 0.525
fig3ej-global-deviance | variant V1, cluster threshold 4 | seed 1474425035: reproduced
fig3ej-global-deviance | variant V2, balanced over 4 cells | seed 1474425035: reproduced
figs4cd-global-deviance-by-sequence | seed 1509515483: reproduced
Outcome under the five seeds: reproduced, reproduced, partially_reproduced, reproduced, reproduced
  range of the measured values over the seeds: 0.025 to 0.075; 0.025 to 0.1; 0.075 to 0.1; 0.15 to 0.175
  measured values under each seed: 0.05, 0.1, 0.1, 0.175; 0.05, 0.075, 0.075, 0.175; 0.075, 0.025, 0.075, 0.15; 0.05, 0.1, 0.075, 0.15; 0.025, 0.05, 0.1, 0.175
figs4ef-cross-condition | seed 4137990796: partially_reproduced
Outcome under the five seeds: partially_reproduced, reproduced, partially_reproduced, reproduced, partially_reproduced
  range of the measured values over the seeds: 0.5203 to 0.5668; 0.5577 to 0.5826; 0.5583 to 0.5583; 0.5802 to 0.5802
  measured values under each seed: 0.5362, 0.5577, 0.5583, 0.5802; 0.5668, 0.5756, 0.5583, 0.5802; 0.5377, 0.5722, 0.5583, 0.5802; 0.5632, 0.5706, 0.5583, 0.5802; 0.5203, 0.5826, 0.5583, 0.5802
fig4ef-context-weakened | seed 514554721: reproduced
Outcome under the five seeds: reproduced, partially_reproduced, reproduced, reproduced, reproduced
  range of the measured values over the seeds: 0.06721 to 0.1042; -0.1999 to -0.1446; 0.1675 to 0.1805; -0.09021 to -0.06896
  measured values under each seed: 0.08501, -0.1567, 0.1805, -0.07857; 0.06721, -0.1753, 0.1766, -0.06896; 0.08269, -0.1567, 0.1705, -0.08035; 0.08658, -0.1446, 0.1747, -0.09021; 0.1042, -0.1999, 0.1675, -0.08475
fig4ef-context-weakened | variant, no 
[... 123 more lines not kept]
```

**Agent calls Bash**

```bash
cd  . $TMPDIR/v/bin/activate; grep -n -i "butterworth\|600.\{0,6\}3000" paper/*.txt | head -5; sed -n 66,90p $TMPDIR/w/cells_ctl.py
python - <<'E'
import os
W=os.environ['TMPDIR']+'/w/'
s=open(W+'text.py').read()
s+='''
S5=" Over the five seeds, "
RNG={
"fig2d-selectivity-types":"the Holm-Sidak shares range from 25.3 to 26.8, 4.1 to 5.6, 35.2 to 38.3 and 32.4%.",
"fig2-selectivity-variables":"the Holm-Sidak shares range, in the order of the expected values, from 23.6 to 25.1, 4.7, 3.2, 16.3, 17.5 to 19.0 and 1.5%.",
"fig3af-stimulus-identity":"the peaks per item range from 0.955 to 0.956, 0.966 to 0.968, 0.970 and 0.826 to 0.831 in monkey A and from 0.926 to 0.927, 0.930 to 0.931, 0.926 to 0.929 and 0.862 to 0.866 in monkey H.",
"fig3ch-global-context":"the mean AUROC before the sequence ranges from 0.641 to 0.647 and 0.625 to 0.631, and over the first three items from 0.716 to 0.720 and 0.675 to 0.678.",
"fig3bg-serial-position":"the four probabilities vary by at most 0.004.",
"fig3bg-first-item-reactivation":"the differences vary by at most 0.004.",
"figs3-last-item-incomplete-trials":"the differences over 0 to 600 ms range from 0.098 to 0.110 in monkey A and 0.034 to 0.103 in monkey H.",
"fig3di-local-deviance":"the peak times are 0.200 and 0.175 s throughout.",
"figs4gh-unpredicted-local-deviants":"the peaks range from 0.725 to 0.729 and 0.592 to 0.596.",
"fig3ej-global-deviance":"the peak times are 0.550, 0.575, 0.550, 0.575 and 0.525 s in monkey A and 0.475, 0.475, 0.500, 0.525 and 0.525 s in monkey H, and the outcomes are reproduced, partial, reproduced, partial and reproduced.",
"fig3ej-biphasic":"the first-phase projections of xY|xx and xY|xY range from 2.87 to 2.97 and 1.47 to 1.52 in monkey A and from 0.57 to 0.66 and 0.11 to 0.15 in monkey H.",
"figs4cd-global-deviance-by-sequence":"the first significant bins for xY and xx are 0.050 and 0.100, 0.050 and 0.075, 0.075 and 0.025, 0.050 and 0.100, 0.025 and 0.050 s in monkey A, and 0.100 and 0.175, 0.075 and 0.175, 0.075 and 0.150, 0.075 and 0.150, 0.100 and 0.175 s in monkey H; the third seed gives the partial outcome.",
"figs4ef-cross-condition":"the largest AUROC from 0.3 to 0.5 s with balanced classes is 0.536, 0.567, 0.538, 0.563 and 0.520 in monkey A and 0.558, 0.576, 0.572, 0.571 and 0.583 in monkey H (with all trials 0.558 and 0.580 throughout); the second and fourth give the full reproduction.",
"figs4gh-local-axis-no-global":"the largest late AUROC ranges from 0.458 to 0.468 and 0.583 to 0.594.",
"participation-ratio":"the values of (b) range from 67.2 to 76.3% in monkey A, and in monkey H from 65.9 to 76.5% for the regression subspaces and 51.7 to 65.5% for the item positions.",
"figs5cd-interactions-main-effects":"the peaks with interactions range from 0.965 to 0.967 (local), 0.613 to 0.627 (global) and 0.797 to 0.804 (stimulus) in monkey A and from 0.832 to 0.839, 0.550 to 0.559 and 0.794 to 0.804 in monkey H.",
"figs5cd-interactions-decoded":"the peaks range from 0.879 to 0.888, 0.861 to 0.867 and 0.619 to 0.634 in monkey A and from 0.631 to 0.649, 0.837 to 0.845 and 0.653 to 0.673 in monkey H.",
"fig4a-d-context-after-any-trial":"the mean AUROC after xx and after xY ranges from 0.702 to 0.716 and 0.702 to 0.713 in monkey A and from 0.656 to 0.660 and 0.634 to 0.645 in monkey H.",
"fig4ef-context-weakened":"the four differences are +0.085, -0.157, +0.180, -0.079; +0.067, -0.175, +0.177, -0.069; +0.083, -0.157, +0.171, -0.080; +0.087, -0.145, +0.175, -0.090; and +0.104, -0.200, +0.168, -0.085; the second seed gives the partial outcome.",
"fig4ef-context-restored":"the differences at trial 3 range from -0.082 to -0.030, -0.017 to +0.047, +0.011 to +0.016 and 0.000 to +0.016.",
"fig4gh-habituation-slope":"the unscaled slopes range from 0.0124 to 0.0130 and 0.0063 to 0.0067.",
"fig4ij-context-on-deviance-axis":"the mean AUROC ranges from 0.562 to 0.576 in monkey A and 0.554 to 0.581 in monkey H.",
"fig4ij-rare-xx-extra-deviation":"the two differences range from 1.12 to 1.37 and 0.92 to 1.24 in monkey A and from 0.027 to 0.073 and 0.48 to 0.56 in monkey H.",
"fig5-generalization-context":"the different-pair peaks range from 0.566 to 0.579 and 0.521 to 0.531.",
"fig5-generalization-local-deviance":"the different-pair peaks range from 0.979 to 0.979 and 0.859 to 0.868.",
"fig5-generalization-global-deviance":"the different-pair peaks range from 0.605 to 0.629 and 0.541 to 0.551.",
"fig6b-deviance-decoder":"the three peaks range from 0.750 to 0.751, 0.683 to 0.685 and 0.667.",
"fig6c-deviance-not-adaptation":"the peak ranges from 0.612 to 0.613.",
"fig6a-change-response-declines":"the peak responses range from 0.650, 0.584 to 0.585, 0.568 to 0.569 and 0.550 to 0.551.",
"fig6d-diverse-mua":"the t values of the five lowest channels range from -5.79 to -1.59 and those of the five highest from 2.93 to 7.80.",
"figs6-change-decoder":"the four peaks range from 0.782 to 0.783, 0.694 to 0.695, 0.664 to 0.665 and 0.603 to 0.604."}
RNG["fig5-generalization-local-deviance"]=RNG["fig5-generalization-local-deviance"].replace("range from 0.979 to 0.979 and","are 0.979 in monkey A and range from").replace("0.868.","0.868 in monkey H.")
RNG["fig6a-change-response-declines"]="the peak responses vary by at most 0.002."
'''
open(W+'text.py','w').write(s)
b=open(W+'build.py').read()
i=b.index("SR=json.load"); j=b.index("def F(kind")
b=b[:i]+'''for d in out:
    if d['claim'] in RNG: d['notes']+=S5+RNG[d['claim']]
'''+b[j:]
def r(a,c):
    global b
    assert b.count(a)==1,a; b=b.replace(a,c)
r("else [13,25]","else [8,18]")
r("which matters for correlations and for counts of channels.\"","which matters for correlations and for counts of channels. The files do not show whether the cause is crosstalk, a shared reference or a copied signal.\"")
r("about='paper'),\nF('code_mismatch',\"The Methods say that p","about='paper'),\nF('metadata_error',\"The data descriptor says that multi-unit activity was filtered from 500 to 6000 Hz with an FIR filter. The paper's Methods give 600 to 3000 Hz with a Butterworth filter. The files hold no filter setting that would settle it.\",'minor'),\nF('code_mismatch',\"The Methods say that p")
open(W+'build.py','w').write(b)
c=open(W+'cells_ctl.py').read(); a="    z.legend(frameon=False)"; assert a in c
c=c.replace(a,"    z.legend(frameon=False)\n    z.set_ylim(top=z.get_ylim()[1] + 0.05)"); open(W+'cells_ctl.py','w').write(c)
E
python $TMPDIR/w/build.py; python tools/entry.py check entries/bellet-2021; git status --short; date -u
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  . $TMPDIR/v/bin/activate; sed -n 1546p paper/*.txt; time python tools/entry.py all entries/bellet-2021; date -u
```

**Agent calls Bash**

```bash
cd  cat questions/bellet-2021.yaml; sed -n '/^findings/,$p' attempts/bellet-2021-01.yaml; sed -n 640,700p docs/protocol.md; grep -n -i "7 sessions\|seven sessions" paper/*.txt | head; ls questions attempts | grep -v bellet | head -5
```

Result: not kept, because it reads the paper's text.

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  . $TMPDIR/v/bin/activate; grep -n -iE "(7|seven).{0,25}(session|monkey)|average.{0,60}session|sessions? \(" paper/*.txt | head -20
python - <<'E'
import nbformat,os,base64,re
W=os.environ['TMPDIR']+'/w/'
for f,d in (('reproduce_bellet_2021','main.out'),('control_experiment','ctl.out')):
    dev=set(l.rstrip() for n in (d,'p.out','q.out') for l in open(W+n))
    nb=nbformat.read(f'executed/bellet-2021/{f}.ipynb',4)
    for i,c in enumerate(nb.cells):
        for o in c.get('outputs',[]):
            for l in (o.get('text') or '').split('\n'):
                if l.strip() and l.rstrip() not in dev: print(i,l[:120])
            if 'image/png' in o.get('data',{}): open(W+f'{f}_{i}.png','wb').write(base64.b64decode(o.data['image/png']))
E
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/control_experiment_14.png"
}
```

Result: not kept, because it reads the paper's text.

Result: no output.

**Agent calls Bash**

```bash
cd  . $TMPDIR/v/bin/activate; python tools/entry.py check entries/bellet-2021; python tools/entry.py run entries/bellet-2021; python tools/entry.py handover entries/bellet-2021; ls executed/bellet-2021/handover; grep -c "Result:" executed/bellet-2021/handover/*.ipynb; grep -cE "—|–|\brather\b" attempts/bellet-2021-01.yaml questions/bellet-2021.yaml entries/bellet-2021/{README.md,entry.yaml,*.ipynb,*.py}; git status --short attempts entries questions; git diff --stat; date -u
```

```
0 error(s)
pass  reproduce_bellet_2021.ipynb  (449 s, reused)
pass  control_experiment.ipynb  (1091 s, reused)
reused the executed copies of 2026-12-22 06:39 UTC: nothing the run reads has changed since (hash 5787b824cb13). Nothing was executed and no environment was built; --fresh runs it again.
wrote executed/bellet-2021/handover
bellet-2021.yaml
claims_more.py
claims_mua.py
control.py
control_experiment.ipynb
localglobal.py
reproduce_bellet_2021.ipynb
executed/bellet-2021/handover/control_experiment.ipynb:0
executed/bellet-2021/handover/reproduce_bellet_2021.ipynb:0
attempts/bellet-2021-01.yaml:0
questions/bellet-2021.yaml:0
entries/bellet-2021/README.md:0
entries/bellet-2021/entry.yaml:0
entries/bellet-2021/control_experiment.ipynb:0
entries/bellet-2021/reproduce_bellet_2021.ipynb:0
[... 8 more lines not kept]
```

**Agent**

The attempt on Bellet et al. is finished through step 6. Of 38 claims, 26 are reproduced, 7 partially reproduced, 2 not reproduced and 3 blocked. Both notebooks pass in the locked environment, `check` reports 0 errors, and the handover is written. I committed nothing and did not verify my own work.

## 1. Outcomes

Claims marked † change outcome under some of the five seeds.

| Claim | Outcome | Main result |
|---|---|---|
| tables2-trial-counts | not reproduced | 0 of 16 totals match with habituation trials, 16 of 16 without (asked of a reader) |
| fig2d-selectivity-types | partial | 2 of 4 shares in tolerance |
| fig2-selectivity-variables | reproduced | order holds; 2 of 6 values outside tolerance |
| figs2-informative-channels | not reproduced | at most 2 of 6 named channels rank first |
| fig3af-stimulus-identity | partial | peaks at least 0.93 for items 1 to 3; last item 0.83 and 0.87 |
| fig3bg-serial-position | reproduced | all positions above 0.25, first and last highest |
| fig3bg-first-item-reactivation | reproduced | +0.295 and +0.227 |
| figs3-last-item-incomplete-trials | reproduced | under one of two windows |
| fig3ch-global-context | reproduced | 0.62 to 0.65 before onset |
| tables3-s4-context-channels | reproduced | 8 of 8 counts, with Holm-Sidak and test trials |
| figs4ab-example-channels | reproduced | 4 of 4, channels counted from 0 |
| fig3di-local-deviance | reproduced | 0.992 at 0.200 s, 0.921 at 0.175 s |
| figs4gh-unpredicted-local-deviants | reproduced | 0.726 and 0.592 |
| fig3ej-global-deviance † | reproduced | 0.712 at 0.550 s, 0.651 at 0.475 s |
| fig3ej-biphasic | reproduced | both readings |
| figs4cd-global-deviance-by-sequence † | reproduced | xY is earlier in both monkeys |
| figs4ef-cross-condition † | partial | monkey H under both readings, monkey A under one |
| figs4gh-local-axis-no-global | reproduced | no late cluster above 0.5 |
| figs5ab-eye-velocity-local, figs5ab-eye-velocity-global, figs5ab-deviance-without-eye-movements | blocked (`data_missing`) | no eye position in the dataset |
| participation-ratio | partial | 12 of 16 with the code's measure, 0 of 16 with the Methods' |
| figs5cd-interactions-main-effects | partial | all significant; stimulus peaks drop 12.8% and 11.3% |
| figs5cd-interactions-decoded | reproduced | all six significant |
| fig4a-d-context-after-any-trial | reproduced | 72 of 72 bins in every case |
| fig4ef-context-weakened † | reproduced | all four cases, p at most 0.023 |
| fig4ef-context-restored | reproduced | no case weaker by trial 3 |
| fig4gh-habituation-slope | partial | slopes 0.0127 and 0.0064, about twice the paper's |
| fig4ij-context-on-deviance-axis | reproduced | mean AUROC 0.569 and 0.558 |
| fig4ij-rare-xx-extra-deviation | reproduced | small margin in monkey H |
| fig5-generalization-context, fig5-generalization-local-deviance, fig5-generalization-global-deviance | reproduced | context is weak: 0.566 and 0.521 |
| fig6b-deviance-decoder, fig6c-deviance-not-adaptation, fig6a-change-response-declines, fig6d-diverse-mua, figs6-change-decoder | reproduced | tested on the paper's Figshare control data |

Two reproduced claims weaken in a variant that keeps only deviants with no other deviant nearby. There, fig4ef-context-weakened holds in 1 of 4 cases, and in fig4ef-context-restored one case is still weaker at trial 3.

## 2. Dataset, assumptions and questions

**Dataset (v1, the only version found)**
- **Coverage:** all 16 sessions are there, and all share the clock of the trial table.
- **Major problems:**
  - There is no eye position.
  - Parietal channels are empty in 6 sessions.
  - In 9 sessions, 1 to 8 pairs of prefrontal channels share most of their spikes, although the data descriptor says such events were removed.
- **Minor problems:**
  - The descriptor gives the wrong time unit and time zero, and its filter settings differ from the paper's.
  - `blockType` has no legend.
  - Five completed trials lack an item row.
  - One session of monkey H has no isolated neurons.

**Assumptions**
- No outcome is marked `assumed`. Where the criterion names several readings, I ran them all and applied its rule.
- Aborted trials are read by the mean of the ten fold decoders, which the paper does not state. It is recorded as a deviation.

**Questions for the paper's authors**
1. Was Holm-Sidak used for all reported counts, where the Methods cite false discovery rate?
2. What scale do the habituation slopes have?
3. Were classes balanced when the cross-condition decoder was trained?
4. How were the "most informative" channels of Figure S2 chosen?

**Question for a reader**
- Should Table S2 be compared with trial counts that leave out habituation? If so, that claim would be reproduced.

## 3. Points where the protocol was unclear or did not fit

1. **Criterion resting on a misreading (Table S2):** I kept the outcome as written, showed the other count as a variant and asked a reader.
2. **Severity of the shared spikes:** the "critical" example of one train holding another unit's spikes could apply. The files do not show the cause, so I rated it major.
3. **Seeds for claims that share a decoder:** the protocol gives one seed per claim. Three Figure 6 claims reuse the classifiers of fig6b-deviance-decoder, under its seeds, and this is recorded as a deviation.
4. **Control data outside the dataset:** I listed the Figshare deposit as an input and a related dataset, and tested it in its own notebook.
5. **Run hash covers the README and `entry.yaml`:** the true `runtime_minutes` is known only after a run, and entering it forces another. I ran the entry twice.
6. **Findings from documents alone:** the filter mismatch has no data to show in a cell, so I recorded it as minor without one.

## 4. Runtime and failures

- The final run took 26 minutes: 7.5 for the main notebook and 18 for the control notebook. It finished at 06:39 UTC.
- No notebook failed, and no claim was blocked for computation.
- The EBRAINS search service timed out, so I took the version from the DOI record.

The record is `attempts/bellet-2021-01.yaml`, the entry is `entries/bellet-2021/`, and the reader's question is in `questions/bellet-2021.yaml`.

## End of run

84 turns, 107 minutes, $8.07 at API prices, result: success.
