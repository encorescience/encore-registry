# baden-2016 · author-revise-1 · run 51899502797

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; git log --oneline | head -3; ls -R entries/baden-2016 transcripts/baden-2016 questions paper | head -80; cat transcripts/baden-2016/verifier-1-report.md; wc docs/protocol.md
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f77eda01-75df-48a6-9bf7-3f89356fc0e7/tool-results/b2087lu9b.txt

Preview (first 2KB):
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
[... 19 more lines not kept]
```

```
Sat Dec 26 05:10:50 UTC 2026
657cfd9a Agent run on baden-2016: verifier-1 (success)
entries/baden-2016:
README.md
entry.yaml
reproduce_baden_2016.ipynb
requirements.in
requirements.lock.txt
rgc.py

paper:
10.1038-nature16468.txt

questions:
README.md
adams-2017.yaml
aimon-2019.yaml
allen-2026.yaml
alvarez-estevez-2022.yaml
amjad-2025.yaml
[... 162 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 45,420p docs/protocol.md
```

```
### 1. Get the paper

The workflow puts the paper's full text, and its PDF where there is one, under
`paper/`: the main text, the Methods, and the supplement. Read the text; open
the PDF only to read a figure or a table the text garbles. If the full text is
not there, or lacks the Methods or a supplement the results rest on, stop:
write no claims, and end with a report that names what is missing, so that it
can be supplied. Never write claims from the abstract. Do not copy figures.
Do not look at the dataset's data: its title and description on the archive
are enough to know which paper and which experiments it is meant to hold. A
data descriptor under `paper/` (`<id>.data-description.txt`, the dataset's own
documentation) is a longer description, to be read for that alone; it is not
the paper, and no claim comes from it.

### 2. Read the paper's code

Read the code the paper links to before writing criteria. Say what it holds,
and record the repository and commit read. Where the Methods leave a choice
open and the code settles it, follow the code and say so. Where they disagree,
follow the Methods for the main result and name the code's choice as a
[... 356 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 420,819p docs/protocol.md
```

```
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
  over it, or read the slices needed), not whole into memory; hold one large
  file's contents at a time; and run in parallel only as many as fit. A run
  that exhausts the memory ends the whole job, with nothing saved: on
[... 380 more lines not kept]
```

**Agent calls Bash**

```bash
ls -R entries/baden-2016 transcripts/baden-2016 questions/baden* claims/baden* attempts/baden* 2>&1; grep -rl baden --include=*.y*ml --include=*.md --include=*.json . | head -30; wc entries/baden-2016/*
```

```
ls: cannot access 'questions/baden*': No such file or directory
attempts/baden-2016-01.yaml
claims/baden-2016.yaml

entries/baden-2016:
README.md
entry.yaml
reproduce_baden_2016.ipynb
requirements.in
requirements.lock.txt
rgc.py

transcripts/baden-2016:
author-report.md
author.md
claims-check-report.md
claims-check.md
claims-report.md
claims.md
verifier-1-report.md
[... 23 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/baden-2016-01.yaml | head -c 48000
```

```
<persisted-output>
Output too large (35.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f77eda01-75df-48a6-9bf7-3f89356fc0e7/tool-results/bul30g1kx.txt

Preview (first 2KB):
schema_version: 3
id: baden-2016-01
datasets:
  - archive: dryad
    id: d9v38
    version: '615'
    doi: 10.5061/dryad.d9v38
    relation: primary
paper: doi:10.1038/nature16468
date: '2026-12-26'
entry: baden-2016
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 38 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/baden-2016/README.md entries/baden-2016/entry.yaml entries/baden-2016/rgc.py; ls -R executed/baden-2016 -I .venv | head -40; cat executed/baden-2016/result.json | head -50; cat transcripts/baden-2016/author-report.md
```

```
# Baden et al. (2016) from Dryad d9v38

Tests the findings of [Baden et al. (2016)](https://doi.org/10.1038/nature16468), "The functional diversity of retinal ganglion
cells in the mouse", on [DRYAD:d9v38](https://doi.org/10.5061/dryad.d9v38) (version id 615): calcium responses of 11,210 cells of the
mouse ganglion cell layer, with the paper's clusters, groups, stains and genetic labels.

| Claim | Outcome |
|---|---|
| dataset-size | Reproduced |
| cells-per-field | Reproduced |
| ventral-chromatic-preference | Reproduced, on an assumption |
| immunolabel-counts | Reproduced |
| spikes-predict-calcium | Blocked: data missing |
| cluster-numbers-bic | Not reproduced, on an assumption |
| clustering-consistency | Reproduced, on an assumption |
| joint-clustering-misses-ds-types | Reproduced, on an assumption |
| gad-staining-separates-clusters | Partially reproduced |
| groups-46-rgc-32-dac-14 | Reproduced |
| dac-fraction | Reproduced |
| ds-and-nonds-groups | Partially reproduced |
[... 552 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dump.py <<'E'
import json,sys
nb=json.load(open(sys.argv[1]))
for i,c in enumerate(nb['cells']):
    print(f"\n##### [{i}] {c['cell_type']} {c['metadata'].get('tags',[])} id={c.get('id')}")
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        t=o.get('text') or o.get('data',{}).get('text/plain','')
        print('--> '+''.join(t)[:6000])
E
python3 $TMPDIR/dump.py executed/baden-2016/reproduce_baden_2016.ipynb > $TMPDIR/nb.txt; wc $TMPDIR/nb.txt; sed -n 1,620p $TMPDIR/nb.txt; ls -la /tmp/dryad/d9v38/615
```

```
<persisted-output>
Output too large (40.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f77eda01-75df-48a6-9bf7-3f89356fc0e7/tool-results/b8eumwgvc.txt

Preview (first 2KB):
  1727  18045 118910 /tmp/claude-1001/nb.txt

##### [0] markdown [] id=c000
# Reproducing Baden et al. (2016) from DRYAD:d9v38

**Paper.** Baden T, Berens P, Franke K, Román Rosón M, Bethge M, Euler T (2016). The functional diversity of retinal
ganglion cells in the mouse. *Nature* 529, 345-350. [doi:10.1038/nature16468](https://doi.org/10.1038/nature16468).
The claims file was written from the version of record as flattened from PubMed Central (PMC4724341): main text,
Methods and legends. The Supplementary Information was not available to the reader or to this attempt.

**Dataset.** [doi:10.5061/dryad.d9v38](https://doi.org/10.5061/dryad.d9v38), Dryad version id 615, the only
published version (the API lists one). Two files, checked below against the MD5 digests of Dryad's file list:
`BadenEtAl_RGCs_2016_v1.mat` (2d7cc7e901149e04812a4b049cd6a9f3) and its README, a PDF
(47402f04a1bd9b8f3fff6459327ef35a). Dryad needs a token to download, so the files are read where the registry
stages them (`docs/archives/dryad.md`).

[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -c "
import yaml;d=yaml.safe_load(open('attempts/baden-2016-01.yaml'))
print(yaml.dump({k:d[k] for k in d if k not in('outcomes',)},width=200,sort_keys=False,allow_unicode=True))"
```

**Agent calls Bash**

```bash
python3 -c "
import yaml;d=yaml.safe_load(open('attempts/baden-2016-01.yaml'))
print(yaml.dump(d['outcomes'],width=250,sort_keys=False,allow_unicode=True))"
```

```
schema_version: 3
id: baden-2016-01
datasets:
- archive: dryad
  id: d9v38
  version: '615'
  doi: 10.5061/dryad.d9v38
  relation: primary
paper: doi:10.1038/nature16468
date: '2026-12-26'
entry: baden-2016
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-6
    protocol: pilot-20
  runner:
[... 72 more lines not kept]
```

```
- claim: dataset-size
  outcome: reproduced
  notebook: reproduce_baden_2016.ipynb
  output: claim:dataset-size
  measured:
  - 11210
  - 50
  notes: 11,210 cells and 50 experiment numbers, both as in the paper.
  deviations:
  - An experiment number in cell_id is read as one retina.
- claim: cells-per-field
  outcome: reproduced
  notebook: reproduce_baden_2016.ipynb
  output: claim:cells-per-field
  measured: 65.6
  notes: Mean 65.6 cells over 171 fields, s.d. 34.8. 27 fields have one to three cells deposited; the 144 others have 77.6 +/- 22.7.
- claim: ventral-chromatic-preference
  outcome: reproduced
  notebook: reproduce_baden_2016.ipynb
  output: claim:ventral-chromatic-preference
[... 388 more lines not kept]
```

**Agent calls Bash**

```bash
cp $TMPDIR/nb.txt $TMPDIR/nb1.txt; echo $TMPDIR; python3 -c "
import yaml;d=yaml.safe_load(open('claims/baden-2016.yaml'))
for c in d['claims']:
  if c['id'] in ('cluster-numbers-bic','ventral-chromatic-preference','alpha-mini-independent-mosaics','groups-uniform-in-space','coverage-factor-mean','high-cf-groups-hold-several-types','clustering-consistency','alpha-large-somata','few-groups-prefer-high-frequency','gad-staining-separates-clusters','os-enriched-groups','joint-clustering-misses-ds-types','broad-types-consistent-across-experiments'):
    print(yaml.dump(c,width=200,sort_keys=False,allow_unicode=True))"; ls -la /tmp/dryad/d9v38/615; nproc; free -g|head -2
```

```
/tmp/claude-1001
id: ventral-chromatic-preference
statement: The recorded fields lie in the ventral retina, as shown by the mean chromatic response preference of each field.
source: Results, Reliably recording from all RGC types, paragraph 3; Extended Data Fig. E1e
quote: We performed recordings in the ventral retina, as verified by the mean chromatic response preference 21 , 22 of each imaged field
criterion: The colour index of the Methods (Colour selectivity index), (max(green^2) - max(blue^2)) / (max(green^2) + max(blue^2)) in the 1,280 ms after onset of each flash, averaged over all cells of a
  field (Fig. E1e legend). With this sign, negative values mean a preference for blue. The text does not state which preference marks the ventral retina or give a threshold; a preference for blue is the
  reading, since the paper relies on the known excess of S-opsin there (its references 21 and 22). Reproduced when most fields have a negative mean index. Open is which index the figure averages, the readings
  being (a) the ON index, (b) the OFF index, (c) their mean. The Methods define both ON and OFF indices.

id: cluster-numbers-bic
statement: Mixture of Gaussians clustering of the response features, with the number of clusters chosen by the Bayesian Information Criterion, gives 24 clusters for direction-selective (DS) and 48 for non-DS
  cells.
source: Methods, Clustering, paragraph 1; Extended Data Fig. E2a
quote: This procedure resulted in 24 and 48 clusters for DS and non-DS cells, respectively
expected:
- quantity: optimal number of clusters, DS cells
  value: 24
  tolerance: 2.4
  unit: clusters
[... 195 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "limit": 900,
 "allow_large": true
}
```

```
1	
2	##### [0] markdown [] id=c000
3	# Reproducing Baden et al. (2016) from DRYAD:d9v38
4	
5	**Paper.** Baden T, Berens P, Franke K, Román Rosón M, Bethge M, Euler T (2016). The functional diversity of retinal
6	ganglion cells in the mouse. *Nature* 529, 345-350. [doi:10.1038/nature16468](https://doi.org/10.1038/nature16468).
7	The claims file was written from the version of record as flattened from PubMed Central (PMC4724341): main text,
8	Methods and legends. The Supplementary Information was not available to the reader or to this attempt.
9	
10	**Dataset.** [doi:10.5061/dryad.d9v38](https://doi.org/10.5061/dryad.d9v38), Dryad version id 615, the only
11	published version (the API lists one). Two files, checked below against the MD5 digests of Dryad's file list:
12	`BadenEtAl_RGCs_2016_v1.mat` (2d7cc7e901149e04812a4b049cd6a9f3) and its README, a PDF
13	(47402f04a1bd9b8f3fff6459327ef35a). Dryad needs a token to download, so the files are read where the registry
14	stages them (`docs/archives/dryad.md`).
15	
16	**Code read.** The paper's plotting code (`plotStamp.m`, `plotOverview.m`), as cited in the claims file. Also the
17	authors' later data schema `ret2p-matlab` (GitHub `philippberens/ret2p-matlab`, commit 479d5d9), written for Franke et
18	al. (2017), for two details the paper leaves open; and `spca.m` of the SpaSM toolbox the Methods name, from a copy
19	(GitHub `ZhuTaoer/SpaSM`, commit 88e040d), as the toolbox's own page no longer serves it. No data come from outside
20	the dataset.
[... 880 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "offset": 901,
 "allow_large": true
}
```

```
901	     43       6   342 0.001 0.357   0.270              22             2
902	     47       5   145 0.359 0.457   0.448              11             0
903	     48       5   167 0.002 0.469   0.395              15             2
904	     49       6   200 0.141 0.376   0.353              10             0
905	     50       5   143 0.006 0.524   0.460               9             0
906	retinas with p < 0.05: 16 of 20 ; groups confined to few fields (p < 0.05): 24 of 294
907	
908	--> experiment 17, five seeds, p: [0.009, 0.011, 0.009, 0.008, 0.008]
909	
910	--> (b) nearest cell of the same group, um: measured, null 2.5, 50, 97.5%, p: {'G10': (31.3, [28.6, 34.5, 39.8], 0.861), 'G11': (34.2, [29.6, 33.6, 39.0], 0.393), 'G12': (24.2, [21.4, 23.6, 25.8], 0.279), 'G17': (22.9, [20.4, 22.3, 24.4], 0.294), 'G31': (16.2, [14.2, 15.4, 16.8], 0.075)}
911	
912	
913	##### [59] markdown [] id=c059
914	**Result: blocked, methods underspecified.** The outcome depends on what "uniform" is taken to mean, which the paper does not say. Shares
915	of the groups differ between the fields of a retina more than chance allows in 16 of 20 retinas, among them experiment 17, the one matching the paper's
916	example (p = 0.011, and 0.008 to 0.011 under the other seeds), so a test of alike shares rejects uniformity. The departure is small there: Cramer's V is 0.315 against 0.286 expected by
917	chance, and 1 of its 24 larger groups occupies fewer fields than expected at p < 0.05. Over all 20 retinas 24 of 294 do, where 5% would be about 15. Read as a map,
918	as in the paper, the groups are spread over the patch. Reading (b), regular spacing, is not met by any of the five groups tried (p 0.075 to 0.861).
919	
920	##### [60] markdown [] id=c060
[... 808 more lines not kept]
```

**Agent**

The report raises about 16 points plus some requested outputs. I'll check the paper passages and the data they depend on before editing.

**Agent calls Bash**

```bash
P=paper/10.1038-nature16468.txt
grep -n -i -E "green|soma size distribution|soma size|136|sparse|localis|mosaic|overhang|34\.8|scan area|29%|Fig(ure)? ?E?10|cumulative" $P | cut -c1-1500 | head -60
ls questions/README.md && cat questions/README.md | head -60; cat questions/adams-2017.yaml | head -40; ls executed/baden-2016/ -a; which pdftotext uv
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat entries/baden-2016/requirements.in; grep -rl pypdf entries/*/requirements.in | head; python - <<'E'
try:
    import pypdf;print('sys pypdf')
except Exception as e: print(e)
E
executed/baden-2016/.venv/bin/python -c "import numpy,sklearn;print(numpy.__version__)"; grep -n "def \|argparse\|add_parser" tools/entry.py | head -80
```

```
matplotlib
numpy
pandas
scikit-learn
scipy
entries/arsenault-2019/requirements.in
entries/beest-2019/requirements.in
entries/bianchi-2022/requirements.in
entries/celotto-2020/requirements.in
entries/dana-2016/requirements.in
entries/erb-2018/requirements.in
entries/fayat-2024/requirements.in
entries/kroon-2019/requirements.in
entries/lefebvre-2008/requirements.in
entries/meijer-2020/requirements.in
No module named 'pypdf'
2.5.5
47:import argparse
80:    def __init__(self):
83:    def error(self, where, message: str) -> None:
[... 29 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import re
t=open('paper/10.1038-nature16468.txt').read()
for pat in ["blue and green","Colour select","Color select","soma size distribution","sparse principal","sparse PCA","localis","localiz","alpha-RGCs","mosaic","overhang","34.8","cumulative","a 2 ) of 9","SMI-32 and","generalis","fewer cells|less cells","broad response types","E3e|E 3","uniform across"]:
    for m in re.finditer(pat,t):
        print(f"\n=== {pat} @{m.start()}:", t[max(0,m.start()-500):m.start()+700].replace("\n"," | "))
        if pat in("mosaic","localis","alpha-RGCs") : continue
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/venv && python3 -m venv $TMPDIR/venv && $TMPDIR/venv/bin/pip -q install pypdf 2>&1 | tail -1; $TMPDIR/venv/bin/python -I - <<'E'
import pypdf
for p in pypdf.PdfReader("/tmp/dryad/d9v38/615/README_for_BadenEtAl_RGCs_2016_v1.pdf").pages: print(p.extract_text())
E
```

```
[notice] To update, run: /tmp/claude-1001/venv/bin/python3 -m pip install --upgrade pip
Data from: The functional diversity of retinal ganglion cells in the mouse
Variable name Dim 1 Dim 2 Dim 3 Dim 4 Remarks
cluster_idx #cells Cluster numbers as in Suppl. Data S3; RGCs: 1-39, uncertain: 40-49, ACs: 50-75 
group_idx #cells Group numbers as in Suppl. Data S4; RGCs: 1-28, uncertain: 29-32, ACs: 33-46
sel_idx #cells Indicates whether cells meet the selection criterion for use in clustering
cell_id #cells 7 year / month / day / experiment number / global scan number / scan number / cell number
cell_area #cells ROI area
cell_volume #cells Volume of cell body
cell_dsi #cells Direction selectivity index
cell_osi #cells Orientation selectivity index
cell_dp #cells Direction tuning p-value
cell_op #cells Orientation tuning p-value
cell_ooi #cells ON-OFF-index 
cell_ffi #cells Full-Field-index 
chirp_avg #samples #cells Median of all repeats, scaled to max(abs(x))=1
chirp_byrepeat #samples #repeats #cells Individual repeats, scaled with same scaling factor as chirp_avg
chirp_time #samples Time base for responses
chirp_qi Quality index as defined in paper
chirp_stim #samples Stimulus waveform of chirp
[... 34 more lines not kept]
```

**Agent**

Now the montage axis check, which B4 rests on.

**Agent calls Bash**

```bash
cp -r entries/baden-2016/rgc.py $TMPDIR/rgc.py; cat > $TMPDIR/m.py <<'E'
import sys; sys.path.insert(0,sys.argv[1])
import rgc,numpy as np
d=rgc.load_cells(); r=rgc.load("rois")["rois"]
label,rank,c,px=rgc.roi_table(d,r)
rf=d["rf_gauss_mean"]
print("medians rf by axis",np.nanmedian(rf,0))
for q in (.3,.5,.7,.8):
    h=(d["rf_qi"]>q)&np.isfinite(c[:,0])
    n=0;S=np.zeros((2,2));
    A=[];B=[]
    for f in np.unique(d["field"]):
        m=h&(d["field"]==f)
        if m.sum()<5: continue
        A.append(c[m]-np.median(c[m],0)); B.append(rf[m]-np.median(rf[m],0))
    A=np.vstack(A);B=np.vstack(B)
    from scipy.stats import spearmanr
    print(q,len(A),"spearman rows soma(y,x) cols rf(0,1)\n",np.round([[spearmanr(A[:,i],B[:,j])[0] for j in(0,1)] for i in (0,1)],2))
    ok=np.abs(B).max(1)<150
    print("slope",np.round(np.linalg.lstsq(A[ok],B[ok],rcond=None)[0],2))
E
executed/baden-2016/.venv/bin/python $TMPDIR/m.py entries/baden-2016; git status --short | head
```

```
medians rf by axis [51.28322733 21.22340768]
0.3 4119 spearman rows soma(y,x) cols rf(0,1)
 [[ 0.76 -0.02]
 [ 0.01  0.82]]
slope [[0.88 0.  ]
 [0.03 0.84]]
0.5 2779 spearman rows soma(y,x) cols rf(0,1)
 [[ 0.78 -0.02]
 [ 0.01  0.84]]
slope [[ 0.88 -0.  ]
 [ 0.03  0.83]]
0.7 1359 spearman rows soma(y,x) cols rf(0,1)
 [[0.8  0.  ]
 [0.02 0.85]]
slope [[0.87 0.02]
 [0.03 0.84]]
0.8 489 spearman rows soma(y,x) cols rf(0,1)
 [[0.81 0.07]
 [0.02 0.86]]
slope [[0.84 0.04]
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/m2.py <<'E'
import sys; sys.path.insert(0,sys.argv[1])
import rgc,numpy as np
d=rgc.load_cells(); r=rgc.load("rois")["rois"]
label,rank,c,px=rgc.roi_table(d,r)
rf=d["rf_gauss_mean"]; pos=rgc.montage(d,c); G=d["g"]
h=(d["rf_qi"]>.5)&np.isfinite(c[:,0])
fo={};se=[]
for f in np.unique(d["field"]):
    m=h&(d["field"]==f)
    if m.sum()<5: continue
    o=rf[m]-c[m]; fo[f]=np.median(o,0)
    rng=np.random.default_rng(f); b=[np.median(o[rng.integers(0,len(o),len(o))],0) for _ in range(300)]
    se.append(np.std(b,0))
se=np.array(se);print("placement s.e. um median, 90%",np.median(se),np.percentile(se,90), "fields",len(se))
for f in np.unique(d["field"][d["retina"]==17]): print(f,fo.get(f))
# distances between field centres in same retina
for k in (8,9,24,23,10,12):
    idx=np.where(d["rgc"]&(G==k)&np.isfinite(pos[:,0]))[0]
    same=[];tot=0;close=[]
    for i in idx:
        j=idx[(d["retina"][idx]==d["retina"][i])&(idx!=i)]
        if len(j)==0: continue
        D=np.linalg.norm(pos[j]-pos[i],axis=1); q=D.argmin(); same.append(d["field"][j[q]]==d["field"][i]); 
        if D[q]<12: close.append((d["field"][i],d["field"][j[q]],round(D[q],1)))
    print(k,"nearest in same field",np.mean(same),"close<12:",len(close),"of",len(same),"same-field",sum(a==b for a,b,_ in close),close[:6])
# same-field only test
def nn(lab,k):
    return rgc.nearest(c[P],d["field"][P],lab,k,k)
P=d["rgc"]&np.isfinite(c[:,0]); g=G[P]; f=d["field"][P]; rng=np.random.default_rng(1)
print("P",P.sum())
for k in (8,9,24,23):
    x=nn(g,k); null=[np.median(nn(rgc.permute_within(g,f,rng),k)) for _ in range(200)]
    print(k,len(x),np.median(x),np.percentile(null,[2.5,50,97.5]),(1+np.sum(np.array(null)>=np.median(x)))/201)
E
executed/baden-2016/.venv/bin/python $TMPDIR/m2.py entries/baden-2016; date -u
```

```
placement s.e. um median, 90% 4.7712645090851975 10.660092481691967 fields 132
55 [66.33487687 25.88161348]
56 [ 85.89672567 137.62328432]
57 [ 77.89219663 -84.18545076]
58 [166.54644443  45.72839986]
59 [-39.27700214  29.13800978]
60 [-44.46983681 149.56562755]
61 [-37.75322424 -71.26913026]
62 [192.6628274  155.85338414]
63 [164.10067527 -65.70535944]
8 nearest in same field 0.4925373134328358 close<12: 2 of 67 same-field 0 [(np.int64(96), np.int64(98), np.float64(9.9)), (np.int64(98), np.int64(96), np.float64(9.9))]
9 nearest in same field 0.5573770491803278 close<12: 4 of 61 same-field 2 [(np.int64(59), np.int64(59), np.float64(8.0)), (np.int64(59), np.int64(59), np.float64(8.0)), (np.int64(65), np.int64(67), np.float64(8.2)), (np.int64(67), np.int64(65), np.float64(8.2))]
24 nearest in same field 0.26666666666666666 close<12: 4 of 30 same-field 0 [(np.int64(78), np.int64(79), np.float64(6.2)), (np.int64(79), np.int64(78), np.float64(6.2)), (np.int64(102), np.int64(103), np.float64(5.4)), (np.int64(103), np.int64(102), np.float64(5.4))]
23 nearest in same field 0.57 close<12: 8 of 100 same-field 4 [(np.int64(1), np.int64(3), np.float64(10.8)), (np.int64(3), np.int64(1), np.float64(10.8)), (np.int64(25), np.int64(25), np.float64(9.8)), (np.int64(25), np.int64(25), np.float64(9.8)), (np.int64(53), np.int64(53), np.float64(10.8)), (np.int64(53), np.int64(53), np.float64(10.8))]
10 nearest in same field 0.6214285714285714 close<12: 16 of 140 same-field 12 [(np.int64(1), np.int64(3), np.float64(10.4)), (np.int64(3), np.int64(1), np.float64(10.4)), (np.int64(9), np.int64(9), np.float64(11.0)), (np.int64(9), np.int64(9), np.float64(11.0)), (np.int64(9), np.int64(9), np.float64(11.1)), (np.int64(9), np.int64(9), np.float64(11.1))]
12 nearest in same field 0.6524064171122995 close<12: 55 of 374 same-field 30 [(np.int64(1), np.int64(2), np.float64(9.0)), (np.int64(2), np.int64(6), np.float64(6.7)), (np.int64(4), np.int64(4), np.float64(10.8)), (np.int64(4), np.int64(4), n
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/s.py <<'E'
import sys; sys.path.insert(0,sys.argv[1])
import rgc,numpy as np,time
d=rgc.load_cells(); t=d["chirp_time"]; sel=d["sel"]; G=d["g"][sel]
from scipy import stats
for name,kw in [("c inf",{}),("s inf",dict(per_bin=True)),("c 1",dict(ridge=1.)),("c .01",dict(ridge=.01)),("s 1",dict(per_bin=True,ridge=1.)),("s .01",dict(per_bin=True,ridge=.01))]:
    t0=time.time()
    F,L=rgc.features(d,sel,**kw)
    at=np.array([np.average(t,weights=np.abs(L[:,k])) for k in range(20)])
    span=np.array([np.ptp(t[L[:,k]!=0]) for k in range(20)])
    ins=lambda a,b:[int(((L[(t>=a)&(t<b),k]!=0).sum()==(L[:,k]!=0).sum())) for k in range(20)]
    print(name,round(time.time()-t0),"s; extraction order at 9,12,15,17:",at[[8,11,14,16]].round(1),"time order",np.sort(at)[[8,11,14,16]].round(1),"spread>3:",(span>3).sum(),"entirely in 10-18:",sum(ins(10,18)),"in 20-28:",sum(ins(20,28)))
    print("   extraction-order times",at.round(1), "nonmix sign",sum((L[:,k]>0).any() and (L[:,k]<0).any() for k in range(20)))
E
time executed/baden-2016/.venv/bin/python $TMPDIR/s.py entries/baden-2016
grep -n -i "time bins. The" -A1 paper/*.txt | grep -o "resulting in features which use only.\{0,1500\}"
python3 - <<'E'
t=open('paper/10.1038-nature16468.txt').read()
i=t.find('To accommodate'); 
for p in ["soma size","localis","E2g","fewer cells","less cells"]:
    j=0
    while (j:=t.find(p,j+1))>0: print("==",p,":",t[max(0,j-250):j+300].replace("\n"," "))
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/p.py <<'E'
import sys; sys.path.insert(0,sys.argv[1])
import rgc,numpy as np,time
d=rgc.load_cells(); sel=d["sel"]; F,_=rgc.features(d,sel); ds=d["ds"][sel]; x=F[~ds]
def em2(x,c,rng,max_iter=100,tol=1e-6,reg=1e-5):
    n,dim=x.shape; x2=x*x; xx=np.hstack([x2,x])
    mu,var,w=x[rng.choice(n,c,replace=False)],np.tile(x.var(0,ddof=1)+reg,(c,1)),np.full(c,1/c)
    old=np.inf
    for it in range(max_iter):
        iv=1/var
        lp=xx@np.hstack([-0.5*iv,mu*iv]).T
        lp+=-0.5*((mu*mu*iv).sum(1)+np.log(var).sum(1)+dim*np.log(2*np.pi))+np.log(w)
        top=lp.max(1,keepdims=True); lp-=top; np.exp(lp,out=lp); tot=lp.sum(1)
        ll=(top[:,0]+np.log(tot)).sum()
        if abs(ll-old)<tol*abs(ll): break
        old=ll; lp/=tot[:,None]; nk=lp.sum(0)+1e-300; w=np.maximum(nk/n,1e-300)
        s=lp.T@xx; mu=s[:,dim:]/nk[:,None]; var=np.maximum(s[:,:dim]/nk[:,None]-mu*mu,0)+reg
    return ll,mu,var,w,it
for i in range(3):
    t=time.time(); a=rgc.em(x,58,np.random.default_rng([1,58,i])); t1=time.time(); b=em2(x,58,np.random.default_rng([1,58,i])); t2=time.time()
    print(a[0],b[0],b[4],round(t1-t,2),round(t2-t1,2))
E
executed/baden-2016/.venv/bin/python $TMPDIR/p.py entries/baden-2016; sed -n '/^def _derivation_checks/,/^def python_of/p;/^def reusable/,/^def strip/p' tools/entry.py; python tools/entry.py all --help | tail -12; sed -n '/"run"/,/fresh/p' tools/entry.py | head -30; grep -n "workers" -r tools/entry.py | head
```

```
-197903.73069274292 -197903.73069274292 99 0.32 0.31
-197928.38884685928 -197928.3888468593 99 0.31 0.25
-199383.39248329276 -199383.39248329273 99 0.35 0.26
def _derivation_checks(report: Report, where, code: str) -> None:
    if UNSEEDED.search(code) or (GLOBAL_DRAW.search(code) and "np.random.seed(" not in code):
        report.error(where, "draws random numbers without a seed; take the seed from the claim (docs/protocol.md)")
    if EMBEDDED_IMAGE.search(code):
        report.error(where, "contains an encoded image; figures must be computed from the data")
    if READS_A_FIGURE.search(code):
        report.error(where, "reads an image file; figures must be computed from the data")
    if any(not _local_data(code, m.start() + 1) for m in LOCAL_PATH.finditer(code)):
        report.error(where, "names a local path; stream the data from the archive")
    if LONG_LITERAL.search(code):
        report.error(where, f"contains a literal of more than {MAX_LITERAL_NUMBERS} numbers; "
                            "results must be computed from the data")


# --- lock and run -------------------------------------------------------------

LOCK_VERSION = re.compile(r"--python-version\s+(\d+\.\d+)")
[... 100 more lines not kept]
```

**Agent**

`em` can be sped up about 20% by batching its matrix products, with likelihoods that match to rounding. I'll confirm that over many starts before using it, since every clustering step depends on it.

**Agent calls Bash**

```bash
python3 - <<'E'
p='entries/baden-2016/rgc.py'; s=open(p).read()
a=s.index("    n, dim = x.shape\n    x2 = x * x\n"); b=s.index("    return ll, mu, var, w\n")
new='''    n, dim = x.shape
    xx = np.hstack([x * x, x])   # squares and values side by side: one matrix product per step
    mu, var, w = x[rng.choice(n, c, replace=False)], np.tile(x.var(0, ddof=1) + reg, (c, 1)), np.full(c, 1 / c)
    old = np.inf
    for _ in range(max_iter):
        iv = 1 / var
        r = xx @ np.hstack([-0.5 * iv, mu * iv]).T
        r += np.log(w) - 0.5 * ((mu * mu * iv).sum(1) + np.log(var).sum(1) + dim * np.log(2 * np.pi))
        top = r.max(1, keepdims=True)
        np.exp(np.subtract(r, top, out=r), out=r)
        tot = r.sum(1)
        ll = (top[:, 0] + np.log(tot)).sum()
        if abs(ll - old) < tol * abs(ll):
            break
        old = ll
        r /= tot[:, None]
        nk = r.sum(0) + 1e-300
        w = np.maximum(nk / n, 1e-300)
        s = r.T @ xx
        mu = s[:, dim:] / nk[:, None]
        var = np.maximum(s[:, :dim] / nk[:, None] - mu * mu, 0) + reg
'''
open(p,'w').write(s[:a]+new+s[b:])
E
git diff --stat
cat > $TMPDIR/eq.py <<'E'
import sys,importlib.util
sys.path.insert(0,sys.argv[1])
import rgc,numpy as np,time
sp=importlib.util.spec_from_file_location("oldrgc",sys.argv[2]); old=importlib.util.module_from_spec(sp); sys.modules["oldrgc"]=old; sp.loader.exec_module(old)
d=rgc.load_cells(); sel=d["sel"]; F,_=rgc.features(d,sel); ds=d["ds"][sel]
def j(a):
    m,c,i=a; x=F[ds] if m else F[~ds]
    t=time.time(); A=old.em(x,c,np.random.default_rng([7,c,i])); t1=time.time(); B=rgc.em(x,c,np.random.default_rng([7,c,i])); t2=time.time()
    return abs(A[0]-B[0]),np.abs(A[1]-B[1]).max(),(old.posterior_labels(x,A)!=rgc.posterior_labels(x,B)).sum(),t1-t,t2-t1
jobs=[(m,c,i) for m,cs in((1,(24,33)),(0,(48,58))) for c in cs for i in range(25)]
R=np.array(rgc.pool(j,jobs)); print(len(jobs),"starts; max |dLL|, max |dmu|, labels differing, s old, s new:",R[:,0].max(),R[:,1].max(),R[:,2].sum(),R[:,3].sum().round(1),R[:,4].sum().round(1))
E
time executed/baden-2016/.venv/bin/python $TMPDIR/eq.py entries/baden-2016 $TMPDIR/rgc.py
```

```
entries/baden-2016/rgc.py | 19 ++++++++++---------
 1 file changed, 10 insertions(+), 9 deletions(-)
100 starts; max |dLL|, max |dmu|, labels differing, s old, s new: 2.735760062932968e-09 7.0011774155887e-12 0.0 31.3 25.1

real	0m15.585s
user	0m57.098s
sys	0m0.326s
```

**Agent calls Bash**

```bash
cat > $TMPDIR/x1.py <<'E'
import sys; sys.path.insert(0,sys.argv[1])
import rgc,numpy as np,time,json
d=rgc.load_cells(); sel=d["sel"]; ds=d["ds"][sel]; s0=rgc.seed("cluster-numbers-bic"); r=float(sys.argv[2])
F,_=rgc.features(d,sel,ridge=r); t0=time.time()
full=sys.argv[3]=="full"
seeds=[0] if full else [1000,2000,3000,4000]
gd,gn=(np.arange(16,37),np.arange(36,63)) if full else (np.arange(16,37,2),np.arange(36,63,3))
jobs=[(F[ds] if n=="DS" else F[~ds],int(c),s0+k,n,k) for k in seeds for n,g in(("DS",gd),("non",gn)) for c in g]
jobs.sort(key=lambda j:-j[1]*len(j[0]))
b=rgc.pool(rgc._bic_job,[j[:3] for j in jobs])
for k in seeds:
    for n,g in(("DS",gd),("non",gn)):
        v={j[1]:x for j,x in zip(jobs,b) if j[3]==n and j[4]==k}; v=np.array([v[int(c)] for c in g])
        print(r,k,n,"opt",g[v.argmin()],rgc.last_strong(g,v),dict(zip(g.tolist(),(v-v.min()).round().astype(int).tolist())),flush=True)
print(round(time.time()-t0),"s")
E
PY=executed/baden-2016/.venv/bin/python
$PY $TMPDIR/x1.py entries/baden-2016 1 full; $PY $TMPDIR/x1.py entries/baden-2016 0.01 full; date -u
```

**Agent calls Bash**

```bash
PY=executed/baden-2016/.venv/bin/python
$PY $TMPDIR/x1.py entries/baden-2016 1 seeds; $PY $TMPDIR/x1.py entries/baden-2016 0.01 seeds; date -u
```

```
1.0 0 DS opt 26 26 {16: 2723, 17: 2141, 18: 1752, 19: 1318, 20: 1021, 21: 550, 22: 531, 23: 440, 24: 263, 25: 125, 26: 0, 27: 30, 28: 121, 29: 67, 30: 40, 31: 196, 32: 327, 33: 460, 34: 403, 35: 458, 36: 1188}
1.0 0 non opt 49 49 {36: 2054, 37: 1476, 38: 936, 39: 1175, 40: 807, 41: 1006, 42: 874, 43: 605, 44: 258, 45: 156, 46: 211, 47: 449, 48: 585, 49: 0, 50: 676, 51: 397, 52: 332, 53: 741, 54: 906, 55: 1046, 56: 906, 57: 832, 58: 1035, 59: 1384, 60: 1034, 61: 1607, 62: 1466}
59 s
0.01 0 DS opt 22 22 {16: 975, 17: 735, 18: 524, 19: 279, 20: 152, 21: 79, 22: 0, 23: 221, 24: 64, 25: 255, 26: 207, 27: 265, 28: 363, 29: 581, 30: 825, 31: 911, 32: 1693, 33: 1530, 34: 1497, 35: 1923, 36: 2111}
0.01 0 non opt 47 47 {36: 690, 37: 586, 38: 267, 39: 647, 40: 356, 41: 476, 42: 75, 43: 432, 44: 438, 45: 128, 46: 341, 47: 0, 48: 417, 49: 428, 50: 667, 51: 1160, 52: 1600, 53: 1139, 54: 2041, 55: 1899, 56: 1979, 57: 2518, 58: 2378, 59: 2783, 60: 2482, 61: 2909, 62: 3268}
60 s
Sat Dec 26 05:16:09 UTC 2026
```

```
1.0 1000 DS opt 28 28 {16: 2633, 18: 1577, 20: 1176, 22: 437, 24: 137, 26: 65, 28: 0, 30: 470, 32: 557, 34: 619, 36: 771}
1.0 1000 non opt 45 45 {36: 1421, 39: 685, 42: 323, 45: 0, 48: 84, 51: 525, 54: 586, 57: 1077, 60: 1325}
1.0 2000 DS opt 28 28 {16: 2711, 18: 1794, 20: 850, 22: 789, 24: 252, 26: 208, 28: 0, 30: 302, 32: 204, 34: 933, 36: 1100}
1.0 2000 non opt 45 45 {36: 1307, 39: 583, 42: 779, 45: 0, 48: 139, 51: 539, 54: 309, 57: 987, 60: 1268}
1.0 3000 DS opt 32 32 {16: 2793, 18: 1832, 20: 1234, 22: 781, 24: 230, 26: 430, 28: 194, 30: 308, 32: 0, 34: 727, 36: 862}
1.0 3000 non opt 48 48 {36: 1039, 39: 576, 42: 268, 45: 155, 48: 0, 51: 204, 54: 698, 57: 616, 60: 786}
1.0 4000 DS opt 26 26 {16: 2863, 18: 2078, 20: 1300, 22: 682, 24: 477, 26: 0, 28: 486, 30: 588, 32: 573, 34: 1055, 36: 1312}
1.0 4000 non opt 48 48 {36: 1289, 39: 1040, 42: 379, 45: 171, 48: 0, 51: 670, 54: 913, 57: 1224, 60: 1297}
88 s
0.01 1000 DS opt 24 24 {16: 1081, 18: 507, 20: 167, 22: 151, 24: 0, 26: 102, 28: 588, 30: 896, 32: 1506, 34: 1460, 36: 2252}
0.01 1000 non opt 42 42 {36: 414, 39: 325, 42: 0, 45: 273, 48: 473, 51: 1035, 54: 1616, 57: 1954, 60: 2563}
0.01 2000 DS opt 22 22 {16: 888, 18: 521, 20: 188, 22: 0, 24: 137, 26: 334, 28: 619, 30: 756, 32: 1094, 34: 1695, 36: 2065}
0.01 2000 non opt 39 39 {36: 387, 39: 0, 42: 252, 45: 820, 48: 524, 51: 1265, 54: 1453, 57: 2217, 60: 2633}
0.01 3000 DS opt 22 22 {16: 1067, 18: 561, 20: 143, 22: 0, 24: 206, 26: 559, 28: 427, 30: 779, 32: 982, 34: 1570, 36: 2230}
0.01 3000 non opt 42 42 {36: 492, 39: 494, 42: 0, 45: 441, 48: 422, 51: 964, 54: 1392, 57: 1815, 60: 2957}
0.01 4000 DS opt 22 22 {16: 947, 18: 402, 20: 19, 22: 0, 24: 132, 26: 308, 28: 336, 30: 724, 32: 701, 34: 1688, 36: 2139}
0.01 4000 non opt 45 45 {36: 110, 39: 263, 42: 345, 45: 0, 48: 540, 51: 1016, 54: 1389, 57: 1740, 60: 2856}
81 s
Sat Dec 26 05:19:05 UTC 2026
```

**Agent calls Bash**

```bash
cat > $TMPDIR/x2.py <<'E'
import sys; sys.path.insert(0,sys.argv[1])
import rgc,numpy as np,time
d=rgc.load_cells(); G=d["g"]; every=np.ones(len(G),bool)
kind,what=sys.argv[2:4]; t0=time.time()
mask,kw,nd,nn=(d["sel"],dict(ridge=1.),26,49) if what=="ridge1" else (every,{},31,68)
F,_=rgc.features(d,mask,**kw); ds=d["ds"][mask]; W=2
if kind=="cons":
    s0=rgc.seed("clustering-consistency")
    for n,x,c in(("DS",F[ds],nd),("non",F[~ds],nn)):
        o=rgc.best_fit(x,c,s0)[1]; r=rgc.pool(rgc._surrogate_job,[(x,c,o,s0+10*i) for i in range(8)],W)
        print(what,n,c,np.mean(r).round(3),np.std(r,ddof=1).round(3),round(time.time()-t0),flush=True)
else:
    s0=rgc.seed("joint-clustering-misses-ds-types"); e=np.column_stack([d[k][mask] for k in("cell_dsi","cell_osi","cell_area","rf_size")])
    X=np.hstack([F,(e-e.mean(0))/e.std(0,ddof=1)]); cs=np.arange(48,90,5)
    b=np.array(rgc.pool(rgc._bic_job,[(X,int(c),s0) for c in cs],W)); best=int(cs[b.argmin()])
    split=np.vstack([rgc.best_fit(x,c,s0)[1] for c,x in((nd,F[ds]),(nn,F[~ds]))]); fit=rgc.best_fit(X,best,s0); lab=rgc.posterior_labels(X,fit); g=G[mask]
    print(what,dict(zip(cs.tolist(),(b-b.min()).round().tolist())),best,round(np.median(rgc.best_match(fit[1][:,:40],split)),3))
    for q in rgc.DS_GROUPS:
        h=[int(c) for c in np.unique(lab) if ds[lab==c].mean()>.5 and (g[(lab==c)&ds]==q).mean()>.5]
        if h: print("  G",q,[((lab==c).sum(),ds[lab==c].mean().round(2),(g[(lab==c)&ds]==q).mean().round(2)) for c in h])
print(kind,what,round(time.time()-t0),"s")
E
PY=executed/baden-2016/.venv/bin/python
$PY $TMPDIR/x2.py entries/baden-2016 cons ridge1 & $PY $TMPDIR/x2.py entries/baden-2016 joint ridge1 & wait
```

**Agent calls Bash**

```bash
PY=executed/baden-2016/.venv/bin/python
$PY $TMPDIR/x2.py entries/baden-2016 cons all & $PY $TMPDIR/x2.py entries/baden-2016 joint all & wait; date -u
```

**Agent calls Bash**

```bash
cat > $TMPDIR/x3.py <<'E'
import sys; sys.path.insert(0,sys.argv[1])
import rgc,numpy as np
from scipy import stats
from scipy.optimize import curve_fit
d=rgc.load_cells(); G=d["g"]; ct=d["chirp_time"]; sel=d["sel"]; groups=np.arange(1,33)
# CF without near-empty
nf=np.bincount(d["field"]); few=nf[d["field"]]<=3
print("cells in near-empty fields",few.sum(),"grouped RGC",(few&d["rgc"]).sum())
area=np.pi*(d["rf_size"]/2)**2; q=d["rf_qi"]>.3
gauss=lambda x,a,m,s:a*np.exp(-(x-m)**2/(2*s**2))
def hf(cf,w=.5):
    h,e=np.histogram(cf,np.arange(0,14,w)); p=curve_fit(gauss,e[:-1]+w/2,h,p0=[h.max(),np.median(cf),.7],maxfev=20000)[0]; return p[1],abs(p[2])
for nm,use,n in(("all",np.ones(len(G),bool),171),("no near-empty",~few,144)):
    size=np.array([np.median(area[(G==k)&q&use]) for k in groups]); cf=np.array([((G==k)&use).sum() for k in groups])*1.29*1.08*size/(n*110**2/.652)
    print(nm,"fit",np.round(hf(cf),2),"mean",cf.mean().round(2),"G12,17,31",cf[[11,16,30]].round(2),"median",np.median(cf).round(2),[np.round(hf(cf,w),2) for w in(.25,.75,1.)])
P=None
for name,kw in [("c inf",{}),("s inf",dict(per_bin=True)),("c 1",dict(ridge=1.)),("c .01",dict(ridge=.01))]:
    F,L=rgc.features(d,sel,**kw); at=np.array([np.average(ct,weights=np.abs(L[:,k])) for k in range(20)]); o=np.argsort(at); P=stats.norm.cdf(F[:,o]); g=G[sel]
    ix=lambda j,k:(P[:,j-1]-P[:,k-1])/(P[:,j-1]+P[:,k-1]); ins=lambda a,b:np.where((at[o]>=a)&(at[o]<b))[0]+1
    fr,co=ins(10,18),ins(20,28)
    for r,(j,k,a,b) in {"rank":(12,9,17,15),"last/first":(fr[-1],fr[0],co[-1],co[0])}.items():
        for h,f in(("med",np.median),("mean",np.mean)):
            x=np.array([f(ix(j,k)[g==u]) for u in groups]); y=np.array([f(ix(a,b)[g==u]) for u in groups])
            print(name,r,(j,k,a,b),h,(x>0).sum(),"low",(x[y<0]>0).mean().round(2),(y<0).sum(),"rest",(x[y>=0]>0).mean().round(2))
# broad types over recorded cells
ret=np.unique(d["retina"]); big=[e for e in ret if (d["retina"]==e).sum()>=198]
p=np.array([[100*(d["rgc"]&(d["retina"]==e)).sum()/(d["retina"]==e).sum(),100*(d["dac"]&(d["retina"]==e)).sum()/(d["retina"]==e).sum()] for e in big]); print("of all recorded: mean",p.mean(0),"sd",p.std(0,ddof=1),p.min(0),p.max(0))
# colour order reversed
E
executed/baden-2016/.venv/bin/python $TMPDIR/x3.py entries/baden-2016
```

```
ridge1 DS 26 0.978 0.009 9
ridge1 non 49 0.967 0.006 39
cons ridge1 39 s
ridge1 {48: 1763.0, 53: 960.0, 58: 0.0, 63: 431.0, 68: 755.0, 73: 760.0, 78: 2081.0, 83: 2341.0, 88: 4193.0} 58 0.957
  G 12 [(np.int64(197), np.float64(0.73), np.float64(0.85))]
joint ridge1 73 s
```

```
all DS 31 0.964 0.005 11
all non 68 0.963 0.004 74
cons all 74 s
all {48: 7961.0, 53: 5415.0, 58: 3104.0, 63: 2090.0, 68: 1354.0, 73: 584.0, 78: 0.0, 83: 206.0, 88: 259.0} 78 0.96
  G 12 [(np.int64(203), np.float64(0.64), np.float64(0.82))]
joint all 112 s
Sat Dec 26 05:22:36 UTC 2026
```

```
cells in near-empty fields 32 grouped RGC 28
all fit [2.38 0.78] mean 3.16 G12,17,31 [ 8.1   7.3  10.08] median 2.55 [array([2.34, 0.53]), array([2.43, 0.65]), array([2.33, 0.75])]
no near-empty fit [2.82 0.69] mean 3.73 G12,17,31 [ 9.61  8.69 11.88] median 3.03 [array([2.74, 0.54]), array([2.91, 0.92]), array([2.94, 1.01])]
c inf rank (12, 9, 17, 15) med 16 low 0.47 19 rest 0.54
c inf rank (12, 9, 17, 15) mean 14 low 0.35 17 rest 0.53
c inf last/first (np.int64(13), np.int64(8), np.int64(18), np.int64(15)) med 15 low 0.2 20 rest 0.92
c inf last/first (np.int64(13), np.int64(8), np.int64(18), np.int64(15)) mean 17 low 0.26 19 rest 0.92
s inf rank (12, 9, 17, 15) med 11 low 0.18 17 rest 0.53
s inf rank (12, 9, 17, 15) mean 15 low 0.18 17 rest 0.8
s inf last/first (np.int64(16), np.int64(15), np.int64(19), np.int64(17)) med 14 low 0.54 13 rest 0.37
s inf last/first (np.int64(16), np.int64(15), np.int64(19), np.int64(17)) mean 13 low 0.38 21 rest 0.45
c 1 rank (12, 9, 17, 15) med 17 low 0.57 14 rest 0.5
c 1 rank (12, 9, 17, 15) mean 17 low 0.5 12 rest 0.55
c 1 last/first (np.int64(14), np.int64(10), np.int64(19), np.int64(16)) med 18 low 0.3 20 rest 1.0
c 1 last/first (np.int64(14), np.int64(10), np.int64(19), np.int64(16)) mean 18 low 0.26 19 rest 1.0
c .01 rank (12, 9, 17, 15) med 15 low 0.5 14 rest 0.44
c .01 rank (12, 9, 17, 15) mean 20 low 0.69 16 rest 0.56
c .01 last/first (np.int64(12), np.int64(9), np.int64(20), np.int64(16)) med 15 low 0.56 18 rest 0.36
c .01 last/first (np.int64(12), np.int64(9), np.int64(20), np.int64(16)) mean 20 low 0.67 18 rest 0.57
of all recorded: mean [45.32496144 27.16233509] sd [8.66209766 6.3933848 ] [34.25925926 17.5074184 ] [63.75       39.23766816]
```

**Agent calls Bash**

```bash
cat >> $TMPDIR/edit.py <<'E'
import json,sys
p='entries/baden-2016/reproduce_baden_2016.ipynb'
nb=json.load(open(p)); raw=open(p).read()
C={c['id']:c for c in nb['cells']}
src=lambda i:''.join(C[i]['source'])
def put(i,s): C[i]['source']=s.strip('\n').splitlines(True)
def sub(i,a,b):
    s=src(i); assert s.count(a)==1,(i,a[:50],s.count(a)); put(i,s.replace(a,b))
def after(i,new,kind,s,tags=()):
    k=[c['id'] for c in nb['cells']].index(i)
    c=dict(cell_type=kind,id=new,metadata=({"tags":list(tags)} if tags else {}),source=s.strip('\n').splitlines(True))
    if kind=='code': c.update(execution_count=None,outputs=[])
    nb['cells'].insert(k+1,c); C[new]=c

sub('c000','| on-alpha-pv-positive-mini-not, alpha-mini-independent-mosaics | tested |','| on-alpha-pv-positive-mini-not | tested |')
sub('c000','| groups-uniform-in-space, broad-types','| alpha-mini-independent-mosaics, groups-uniform-in-space, broad-types')

after('c005','r005','code','''
readme = rgc.readme_lines()
for word in ("cluster_idx", "sel_idx", "cell_id", "color_", "rf_size", "noise_time", "noise_stim", "rois", "staining", "not present", "structural"):
    for line in readme:
        if word in line:
            print(f"{word:12s} | {line}")
print("lines of the README that name green or blue:", [x for x in readme if "green" in x.lower() or "blue" in x.lower()])
''',['sanity'])
after('c005','r006','markdown','''
The passages of the dataset's README that this notebook relies on, printed from the PDF:
''')

after('c011','r011','code','''
# Do somata and receptive field centres share axes and signs? Deviations from the field's median, within each field.
pos = rgc.montage(d, centre)
fitted = (d["rf_qi"] > .5) & np.isfinite(centre[:, 0])
soma, rf, shift = [], [], {}
for f in np.unique(d["field"]):
    m = fitted & (d["field"] == f)
    if m.sum() >= 5:
        soma.append(centre[m] - np.median(centre[m], 0))
        rf.append(d["rf_gauss_mean"][m] - np.median(d["rf_gauss_mean"][m], 0))
        o = d["rf_gauss_mean"][m] - centre[m]
        pick = np.random.default_rng([rgc.seed("data-check", 1), f]).integers(0, len(o), (300, len(o)))
        shift[f] = (np.median(o, 0), np.median(o[pick], 1).std(0))
soma, rf = np.vstack(soma), np.vstack(rf)
r = np.array([[stats.spearmanr(soma[:, i], rf[:, j])[0] for j in (0, 1)] for i in (0, 1)])
print(f"{len(soma)} cells in {len(shift)} fields, Spearman r within fields: soma row with RF axis 1 {r[0, 0]:.2f}, with RF axis 2 {r[0, 1]:.2f}; "
      f"soma column with RF axis 1 {r[1, 0]:.2f}, with RF axis 2 {r[1, 1]:.2f}")
near = np.abs(rf).max(1) < 150
print("slope of RF position on soma position (1: same units and sign):", np.linalg.lstsq(soma[near], rf[near], rcond=None)[0].diagonal().round(2))
se = np.array([v[1] for v in shift.values()])
print(f"bootstrap s.e. of a field's position, um: median {np.median(se):.1f}, 90th percentile {np.percentile(se, 90):.1f}")
print("experiment 17, field centres, um:", {int(f): shift[f][0].round().astype(int).tolist() for f in np.unique(d["field"][d["retina"] == 17])})
plt.figure(figsize=(4.5, 4.5))
for f in np.unique(d["field"][d["retina"] == 17]):
    m = d["field"] == f
    plt.plot(pos[m, 1], pos[m, 0], ".", ms=4)
    y, x = shift[f][0]
    plt.plot(x + 55 * np.array([-1, 1, 1, -1, -1]), y + 55 * np.array([-1, -1, 1, 1, -1]), "k-", lw=.6)
plt.gca().set_aspect("equal"); plt.gca().invert_yaxis()
plt.title("experiment 17: somata by field, as placed"); plt.xlabel("um"); plt.ylabel("um"); plt.show()
''',['sanity'])
after('c011','r012','markdown','''
`offsets` is empty, so the claims on spatial arrangement place each field by the median offset between its cells' receptive field
centres and somata. That needs both to have the same axes, signs and units, which the next cell checks.
''')
after('r011','r013','markdown','''
Within a field, receptive field positions follow soma positions along the same axis (r 0.78 and 0.84) with a slope just below 1, and not along the other
axis (r about 0), so the two share axes, signs and units. `rf_map` is the array that is flipped (see the receptive field check above), not `rf_gauss_mean`. The
nine fields of experiment 17 fall on a grid of three by three with about 110 um between neighbours, as the montage of Fig. 1a2 has nine neighbouring
fields. The position of a field is uncertain by about 5 um.
''')

sub('c025','The reverse order changes the sign.','The reverse order changes the sign, so it is run as a\nsecond reading: the Methods\' "blue and green" could be the order of the flashes.')
sub('c026','print("mean absolute response over cells','''for name, v in index.items():
    f = np.array([v[d["field"] == k].mean() for k in np.unique(d["field"])])
    print(f"second reading, blue first: {name:9s} fields that prefer blue: {(-f < 0).sum()} of {len(f)} ({(-f < 0).mean():.2f})")
print("mean absolute response over cells''')
put('c027','''
**Result: reproduced, on an assumption.** With green as the first flash, 87% of fields prefer blue in the ON response, 78% in
the OFF response and 85% in their mean. With blue first the same responses give 13%, 22% and 15%, and the claim would not be reproduced. The data
show that cells respond more to the second flash; that the second is blue is assumed.
''')

sub('c031','The next\ncell shows which version has that.','''The next
cell shows which version has that. The first check, that a feature's bins lie close together, rests on the Methods alone. The second assumes that the
feature numbers of Fig. E10 run in time order, which the paper does not state.''')
sub('c032','''    print(f"{name:24s} feature 9''','''    inside = [int(sum(((t[load[:, k] != 0] >= a) & (t[load[:, k] != 0] < b)).all() for k in range(20))) for a, b in ((10, 18), (20, 28))]
    print(f"{name:24s} features wholly inside the frequency part {inside[0]}, the contrast part {inside[1]}; in extraction order 9, 12, 15, 17 are at {at[[8, 11, 14, 16]].round(1)} s")
    print(f"{'':24s} feature 9''')
put('c034','''
t0, rows = time.time(), []
def add(name, r):
    found = [r[n][i] for n in ("DS", "non-DS") for i in (0, 3, 4)]
    rows.append([name, *found, 21.6 <= found[1] <= 26.4 and 43.2 <= found[4] <= 52.8])
for k in (1000, 2000, 3000, 4000):
    add(f"main, seed + {k}", optimum(sel, {}, np.arange(20, 39, 2), np.arange(46, 71, 3), s0 + k))
for name in ("centred, ridge 1", "centred, ridge 0.01"):
    r = optimum(sel, versions[name], np.arange(16, 37), np.arange(36, 63), s0)
    add(name, r)
    for n in ("DS", "non-DS"):
        print(f"{name}, {n}, BIC above the minimum by", dict(zip(r[n][1].tolist(), (r[n][2] - r[n][2].min()).round().astype(int).tolist())))
    for k in (1000, 2000, 3000, 4000):
        add(f"{name}, seed + {k}", optimum(sel, versions[name], np.arange(16, 37, 2), np.arange(36, 63, 3), s0 + k))
add("bins scaled, ridge inf", optimum(sel, versions["bins scaled, ridge inf"], np.arange(16, 39, 2), np.arange(33, 70, 4), s0))
add("all recorded cells", optimum(everyone, {}, np.arange(22, 45, 3), np.arange(48, 84, 5), s0))
print(pd.DataFrame(rows, columns=["version", "DS cells", "DS (a)", "DS (b)", "non-DS cells", "non-DS (a)", "non-DS (b)", "both within 10%"]).to_string(index=False))
print("Paper: 24 and 48; accepted 22 to 26 and 44 to 52.  ", f"{time.time() - t0:.0f} s")
''')
put('c035','''
**Result: not reproduced, on an assumption.** With the features only centred and an infinite ridge, the BIC is lowest at 33 DS and 58
non-DS clusters, against 24 and 48; reading (b) of the optimum gives the same. Four more seeds give 26 to 32 and 49 to 61, and none
puts both numbers within 10% of the paper's. The minimum is shallow: 25 to 33 DS clusters are within about 270 BIC units of
each other, and the curve moves by several hundred from one number to the next.

The ridge the paper leaves open matters as much. Under the claim's seed a ridge of 1 (26 and 49) and one of 0.01 (22 and 47) put both numbers within
tolerance. Over five seeds each does so in two: a ridge of 1 gives 26 to 32 and 45 to 49, a ridge of 0.01 gives 22 to 24 and 39 to 47. So these matches are no
firmer than the miss, though both ridges come closer to the paper than the version adopted. Scaled bins (22 and 37) and all recorded
cells (31 and 68) miss. The version adopted is the one whose features are localised in time, as the Methods say: 2 of 20 spread over more than 3 s,
against 11 to 14 in the others. If the features of Fig. E10 are numbered in time order, which is an assumption, it is also the only one whose features 9, 12, 15 and 17
fall in the frequency and contrast parts.
''')

sub('c037','print(f"{time.time() - t0:.0f} s")','''variants = {"centred, ridge 1": (sel, versions["centred, ridge 1"], 26, 49), "all recorded cells": (everyone, {}, 31, 68)}   # numbers found above
for name, (mask, kw, *found) in variants.items():
    Fv, dv = rgc.features(d, mask, **kw)[0], d["ds"][mask]
    for part_, x, c in (("DS", Fv[dv], found[0]), ("non-DS", Fv[~dv], found[1])):
        original = rgc.best_fit(x, c, s0)[1]
        r = rgc.pool(rgc._surrogate_job, [(x, c, original, s0 + 10 * i) for i in range(8)])
        print(f"variant {name}: {part_}, {c} clusters, 8 surrogates: {np.mean(r):.3f}")
print(f"{time.time() - t0:.0f} s")''')
sub('c038','The features rest on the choices of cluster-numbers-bic.','''With a ridge of 1 the
correlations are 0.978 and 0.967, and with all recorded cells 0.964 and 0.963, so the result does not hang on the features or cells chosen in cluster-numbers-bic.''')

s=src('c040')
a=s.index('g = G[sel]'); 
put('c040',s[:a]+'''def separate(lab, ds_, g):
    out = {}
    for q in rgc.DS_GROUPS:
        hits = [int(c) for c in np.unique(lab) if ds_[lab == c].mean() > .5 and (g[(lab == c) & ds_] == q).mean() > .5]
        if hits:
            out[f"G{q}"] = [(int((lab == c).sum()), round(float(ds_[lab == c].mean()), 2), round(float((g[(lab == c) & ds_] == q).mean()), 2)) for c in hits]
    return out
fits = rgc.pool(rgc._fit_job, [(X, best, s0 + k) for k in (0, 1000, 2000, 3000, 4000)])
for k, fit in zip((0, 1000, 2000, 3000, 4000), fits):
    print(f"seed + {k}: separate DS groups (cells, DS share, share of its DS cells in the group):", separate(rgc.posterior_labels(X, fit), ds, G[sel]),
          f"; median correlation of cluster means with the split clustering {np.median(rgc.best_match(fit[1][:, :40], split)):.3f}")
for name, (mask, kw, *found) in variants.items():
    Fv, dv = rgc.features(d, mask, **kw)[0], d["ds"][mask]
    e = np.column_stack([d[k][mask] for k in ("cell_dsi", "cell_osi", "cell_area", "rf_size")])
    Xv = np.hstack([Fv, (e - e.mean(0)) / e.std(0, ddof=1)])
    c = int(counts[rgc.bic_curve(Xv, counts, s0).argmin()])
    fit = rgc.best_fit(Xv, c, s0)
    sp = np.vstack([rgc.best_fit(x, k, s0)[1] for k, x in zip(found, (Fv[dv], Fv[~dv]))])
    print(f"variant {name}: {c} clusters; separate DS groups:", separate(rgc.posterior_labels(Xv, fit), dv, G[mask]),
          f"; median correlation with the split clustering {np.median(rgc.best_match(fit[1][:, :40], sp)):.3f}")
print(f"{time.time() - t0:.0f} s")
''')
sub('c041','The features rest on the choices of\ncluster-numbers-bic.','''The number of clusters
was searched in steps of five with one seed. With a ridge of 1 (58 clusters) and with all recorded cells (78) G12 is again the only one, and the median correlation is
0.957 and 0.960.''')

sub('c042','of the Methods (two of G8, two of G5, one of G24) and G19.','''of the Methods (two of G8, two of G5, one of G24) and G19. G19 is not one of the
Methods' alpha clusters: it is left out as the sixth because 75 less 69 is six and it is the other small group with large somata. The count without the five alone is shown too.''')
sub('c043','print("clusters with 5 to 8','''five = split_off & (grp != 19)
print(f"(a) without the {five.sum()} alpha clusters ", count(~five))
print("clusters with 5 to 8''')

sub('c053','have the eight highest\nshares.','have the eight highest\nshares. That is by construction: the paper clustered DS and non-DS cells separately, so a DS cluster holds tuned cells only.')
sub('c102','All cells of G2 and G6 are direction tuned,','All cells of G2 and G6 are direction tuned (by construction, as DS cells were clustered separately),')

sub('c058','pos = rgc.montage(d, centre)\n','')
sub('c059','''(p = 0.011, and 0.008 to 0.011 under the other seeds)''','''(p = 0.009 under the claim's seed, 0.008 to 0.011 over five)''')

sub('c061','''   chi-squared test of equal shares: p =", f"{stats.chi2_contingency(c)[1]:.1e}")''','''   chi-squared test of equal shares: p =", f"{stats.chi2_contingency(c)[1]:.1e}")
    r = 100 * c / np.array([(d["retina"] == e).sum() for e in big])[:, None]
    print("   as % of all recorded cells, mean, s.d., range:", {k: (*np.round([v.mean(), v.std(ddof=1)], 1).tolist(), f"{v.min():.1f} to {v.max():.1f}") for k, v in zip(ss, r.T)})''')
sub('c062','most for the uncertain groups (4.7 to 38.6%).','''most for the uncertain groups (4.7 to 38.6%). As a share of all recorded cells, the other
meaning of the legend's "percentage of cells", RGCs are 45.3 +/- 8.7% (34 to 64%), no more even.''')

sub('c064','print("\\nCF per group','''full = np.bincount(d["field"])[d["field"]] > 3      # cells of the 144 fields with more than 3 cells
size = np.array([np.median(area[(G == k) & full & qualities["explained > 0.3"]]) for k in groups])
cf144 = np.array([((G == k) & full).sum() for k in groups]) * 1.29 * 1.08 * size / (144 * rgc.FIELD_UM ** 2 / .652)
print(f"\\nadopted reading without the 27 fields of 3 cells or fewer: histogram fit {histogram_fit(cf144)[0]:.2f}, s.d. {histogram_fit(cf144)[1]:.2f}; mean {cf144.mean():.2f}; "
      f"G12 {cf144[11]:.2f}, G17 {cf144[16]:.2f}, G31 {cf144[30]:.2f}")
print("\\nCF per group''')
put('c065',src('c065')+'''

The match is fragile. The scan area counts all 171 fields, as the Methods say ("total scan area across all experiments"), including the 27 with three cells or
fewer. Without those the same reading gives 2.82, outside 2.0 +/- 0.7.''')
put('c068',src('c068')+'''
Without the 27 fields of three cells or fewer (cell above) the same reading gives 9.61 and 8.69, both outside tolerance, so the match also rests on counting the
whole scanned area.''')

put('c080',src('c080')+'''
One regression was fitted per pair. A single regression over all groups was not run: with a term for each group it gives the same likelihood ratio
for each pair.''')

put('c087','''
## alpha-mini-independent-mosaics

> Alpha and mini alpha cells form independent mosaics.


The paper shows one experiment and gives no measure. Two readings are run. Reading (b): cells of a type are further from the nearest cell of the same
type than when group labels are shuffled among the RGCs of each field, and distances between types are not. Reading
(a): neighbouring receptive fields of one type overlap less than those of the two types. Somata are placed across fields through the
receptive fields (checked above), since the file has no field positions; the test is also run within single fields, which needs no placement. A
simulation gives the power of the test for regular types of this abundance. A one-sided p < 0.05 is used to count detections; it is this notebook's, not the paper's.
''')
sub('c088','for k in (8, 9, 24, 23):\n    x = rgc.nearest','''own = RGC & np.isfinite(centre[:, 0])      # within single fields: the field takes the place of the retina
r = rgc.close_pairs(centre[own], d["field"][own], d["field"][own], G[own], pairs[:4], np.random.default_rng(s0 + 2))
print("(b) within single fields, no placement:", {f"G{a}": f"median {v[0]:.0f} um, shuffled {v[1].round(0).tolist()}, p = {v[2]:.3f}" for (a, b), v in r.items()})
for k in (8, 9, 24, 23):
    x = rgc.nearest''')
sub('c088','''np.sort(x).round(0).tolist())''','''np.sort(x).round(0).tolist())
i9 = np.where((d["retina"] == 17) & (G == 9) & placed)[0]
D9 = np.linalg.norm(pos[i9][:, None] - pos[i9][None], axis=2) + 1e9 * np.eye(len(i9))
a, b = np.unravel_index(D9.argmin(), D9.shape)
print(f"closest G9 pair of experiment 17: {D9[a, b]:.1f} um apart, in fields {d['field'][i9[a]]} and {d['field'][i9[b]]}")''')
put('c090','''
**Result: blocked, methods underspecified.** The paper states the mosaics from a map of one experiment and gives no measure of a mosaic, of independence or of what would
count against them, and neither does its code. The example experiment holds only 2 ON alpha cells, which cannot show a mosaic.

What was run does not support the claim. No type is spaced more regularly than chance: the median distance to the nearest cell of the
same type is 64 um (G8), 44 um (G9), 40 um (G24) and 38 um (G23), with p of 0.219, 0.144, 1.000 and 0.846, and no seed gives p below 0.14 for any of them.
Within single fields, where no placement is needed, the result is the same (smallest p 0.16).
Receptive fields of neighbours of one type overlap about as much as those of the two types (nearest distance 0.13 to 0.21 of a diameter
within a type, 0.15 and 0.16 between). Distances between types are at chance, as independence predicts.

These results do not settle it either. A regular type of 55 cells would be
detected in 95% of simulated runs if every cell were rightly labelled, 70% with a quarter misplaced and 23% with half; with 32 cells, near the 38 of G24, the test
finds it in about half. Cells left out or assigned to the wrong group could hide a mosaic. Errors in placing the fields do not explain it: they are about 5 um, and the closest G9 pair lies within
one field.
''')
sub('c104','\nprint("criterion: ds-and-nonds-groups partially reproduced, alpha-large-somata reproduced, g10-local-edge-detector reproduced")','')

put('c128','''
F, load = rgc.features(d, sel)
at = np.array([np.average(ct, weights=np.abs(load[:, k])) for k in range(20)])
print("adopted version, feature: time, s:", {i + 1: round(float(x), 1) for i, x in enumerate(np.sort(at))})
g_ = G[sel]
for version, kw in versions.items():
    F, load = rgc.features(d, sel, **kw)
    at = np.array([np.average(ct, weights=np.abs(load[:, k])) for k in range(20)])
    order = np.argsort(at)
    P = stats.norm.cdf(F[:, order])
    index = lambda j, k: (P[:, j - 1] - P[:, k - 1]) / (P[:, j - 1] + P[:, k - 1])     # Fig. E10 legend
    inside = lambda a, b: np.where((at[order] >= a) & (at[order] < b))[0] + 1
    fr, co = inside(10, 18), inside(20, 28)
    print(version)
    for name, (j, k, a, b) in {"(a) same rank": (12, 9, 17, 15), "(b) last against first": (fr[-1], fr[0], co[-1], co[0])}.items():
        for how, f_ in (("median", np.median), ("mean", np.mean)):
            x = np.array([f_(index(j, k)[g_ == q]) for q in groups])
            y = np.array([f_(index(a, b)[g_ == q]) for q in groups])
            print(f"   {name}, features {j}/{k} and {a}/{b}, group {how}: frequency index above 0 in {(x > 0).sum()} of 32 groups; share {(x[y < 0] > 0).mean():.2f} of {(y < 0).sum()} low-contrast groups, {(x[y >= 0] > 0).mean():.2f} of the rest")
''')
put('c129','''
**Result: blocked, methods underspecified.** The feature set behind the figure is not in the dataset, and with the features extracted again
the verdict turns on choices the paper does not fix. With the features adopted here the frequency index is above zero in 14 to 17 of the 32 groups, on both sides of the
one half that the criterion reads as "a few", depending on the features and on the median or mean. With the three other versions of the sparse PCA it is 11 to 20. The
share is smaller among low-contrast groups with the features adopted (0.20 to 0.47 against 0.53 to 0.92), as the paper says, but not in every reading
of the other versions.
''')

sub('c133','| cluster-numbers-bic | not reproduced (assumption: scaling and ridge of the sparse PCA) |','| cluster-numbers-bic | not reproduced (assumption: scaling and ridge of the sparse PCA; two other ridges match under some seeds) |')
sub('c133','| alpha-mini-independent-mosaics | not reproduced (assumption: test of spacing) |','| alpha-mini-independent-mosaics | blocked: methods underspecified |')
sub('c133','''the limit for a substantial overlap and
the test for mosaics are assumptions.''','''and the limit for a substantial overlap are
assumptions.''')
json.dump(nb,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')
E
head -c 300 entries/baden-2016/reproduce_baden_2016.ipynb; tail -c 60 entries/baden-2016/reproduce_baden_2016.ipynb | xxd | tail -2
python3 $TMPDIR/edit.py && git diff --stat
python3 - <<'E'
p='entries/baden-2016/rgc.py'; s=open(p).read()
s=s.replace('''def variables():''','''def readme_lines():
    """The lines of text of the dataset's README, a PDF."""
    from pypdf import PdfReader
    return [x.strip() for page in PdfReader(STAGED / "README_for_BadenEtAl_RGCs_2016_v1.pdf").pages for x in page.extract_text().splitlines()]


def variables():''',1)
open(p,'w').write(s)
r='entries/baden-2016/requirements.in'; L=open(r).read().split(); open(r,'w').write("\n".join(sorted(L+["pypdf"]))+"\n")
E
python tools/entry.py lock entries/baden-2016 2>&1 | tail -3; git diff --stat; python tools/entry.py check entries/baden-2016 | tail; date -u
```

```
{
 "cells": [
  {
   "cell_type": "markdown",
   "id": "c000",
   "metadata": {},
   "source": [
    "# Reproducing Baden et al. (2016) from DRYAD:d9v38\n",
    "\n",
    "**Paper.** Baden T, Berens P, Franke K, Román Rosón M, Bethge M, Euler T (2016). The functional diversity of retinal\n",
    "00000020: 3a20 342c 0a20 226e 6266 6f72 6d61 745f  : 4,. "nbformat_
00000030: 6d69 6e6f 7222 3a20 350a 7d0a            minor": 5.}.
 entries/baden-2016/reproduce_baden_2016.ipynb | 297 ++++++++++++++++++++------
 entries/baden-2016/rgc.py                     |  19 +-
 2 files changed, 239 insertions(+), 77 deletions(-)
wrote baden-2016/requirements.lock.txt (Python 3.13, with hashes)
 entries/baden-2016/reproduce_baden_2016.ipynb | 297 ++++++++++++++++++++------
 entries/baden-2016/requirements.in            |   1 +
 entries/baden-2016/requirements.lock.txt      |   4 +
 entries/baden-2016/rgc.py                     |  25 ++-
[... 3 more lines not kept]
```

**Agent**

Checks pass. I'll dry-run every cheap cell first, skipping the four clustering cells, so any error shows up before the full run.

**Agent calls Bash**

```bash
uv venv -q --python 3.13 $TMPDIR/v2 && uv pip install -q --python $TMPDIR/v2/bin/python -r entries/baden-2016/requirements.lock.txt ipython 2>&1 | tail -2
cat > $TMPDIR/dry.py <<'E'
import json,sys,os,io,contextlib
sys.path.insert(0,'entries/baden-2016'); import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
nb=json.load(open('entries/baden-2016/reproduce_baden_2016.ipynb')); g={}
show={'r005','r011','c026','c032','c043','c058','c061','c064','c088','c104','c128'}
skip={'c033','c034','c037','c040','c089','c006','c008','c076'}
plt.show=lambda:(plt.savefig(os.environ['TMPDIR']+'/fig.png') if cur=='r011' else None, plt.close('all'))
pre="from scipy import stats\n"
for c in nb['cells']:
    if c['cell_type']!='code': continue
    cur=c['id']
    if cur in skip:
        if cur=='c006': g.update(ON=slice(11,15),OFF=slice(18,22)); 
        continue
    if cur in('c131',): continue
    b=io.StringIO()
    try:
        with contextlib.redirect_stdout(b): exec(compile(''.join(c['source']),cur,'exec'),g)
    except Exception as e: print('FAIL',cur,repr(e))
    if cur in show: print('#####',cur,'\n'+b.getvalue()[:5500])
E
time $TMPDIR/v2/bin/python $TMPDIR/dry.py > $TMPDIR/dry.txt 2>&1; head -c 28000 $TMPDIR/dry.txt
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig.png"
}
```

```
real	0m26.732s
user	0m33.070s
sys	0m0.522s
##### r005 
cluster_idx  | cluster_idx #cells Cluster numbers as in Suppl. Data S3; RGCs: 1-39, uncertain: 40-49, ACs: 50-75
sel_idx      | sel_idx #cells Indicates whether cells meet the selection criterion for use in clustering
cell_id      | cell_id #cells 7 year / month / day / experiment number / global scan number / scan number / cell number
color_       | color_avg #samples #cells Median of all repeats, scaled to max(abs(x))=1
color_       | color_byrepeat #samples #repeats #cells Individual repeats, scaled with same scaling factor as chirp_avg
color_       | color_time #samples Time base for responses
color_       | color_qi #cells Quality index as defined in paper
rf_size      | rf_size #cells 2-std-ellipse area as receptive field size
noise_time   | noise_time #samples Time base for response to checkerboard noise stimulus
noise_stim   | noise_stim #samples Checkerboard noise stimulus
noise_stim   | noise_stim_time #samples Time base for checkerboard noise stimulus
rois         | rois 64 64 #scans rois used for each recorded field (indexed by global scan number)
staining     | 1: staining present; 0.75: staining likely present; 0.5: staining undecided;
staining     | 0.25: staining likely not present; 0: staining not present; NaN: not stained
not present  | 0.25: staining likely not present; 0: staining not present; NaN: not stained
not present  | 1: genetic marker present; 0: genetic marker not present
[... 151 more lines not kept]
```

Result: no output.

**Agent calls Bash**

```bash
cat > $TMPDIR/edit2.py <<'E'
p='entries/baden-2016/reproduce_baden_2016.ipynb'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
r("the result is the same (smallest p 0.16)","the result is the same (smallest p 0.14)")
r("cells (accepted: 7.2 to 8.8).","cells (accepted: 7.2 to 8.8). Without the five alpha clusters alone it is 10.")
open(p,'w').write(s)
E
python3 $TMPDIR/edit2.py
python3 - <<'E'
import json,glob,yaml
s=json.load(open([f for f in glob.glob('**/*attempt*.json',recursive=True) if 'node_modules' not in f and '.venv' not in f][0]))
def find(o,k):
    if isinstance(o,dict):
        for a,b in o.items():
            if a==k: yield b
            yield from find(b,k)
    elif isinstance(o,list):
        for b in o: yield from find(b,k)
for v in find(s,'verifications'): print(json.dumps(v,indent=0)[:4500]); break
E
ls schemas* schema* 2>/dev/null; sed -n 1,40p questions/README.md; grep -l "status: open\|asked" questions/*.yaml | head -3; head -30 questions/daume-2024.yaml
grep -l "round: 1" attempts/*.yaml | tail -2 | xargs -I{} sh -c "grep -n -A40 '^verifications' {} | head -45"; grep -n "wide\|width" tools/*.py | head -5
```

```
schemas:
attempt.schema.json
claims.schema.json
entry.schema.json
paper-match.schema.json
record.schema.json

schemas:
attempt.schema.json
claims.schema.json
entry.schema.json
paper-match.schema.json
record.schema.json
# Questions

`<dandiset>.yaml` holds an attempt's questions to a reader: places where the author or a verifier
believes the claims file misreads the paper (docs/protocol.md, "Author", step 1.6, and "Hand over for
verification"), and the reader's answers ("Reader", step 6), which say whether the claims file was
amended and why. Each question has `claim`, `question`, `passage`, `why` (how the misreading could
change the outcome), and, once answered, `answer` and `answered` (a date). Method details the claims
[... 42 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
s=json.load(open('schemas/attempt.schema.json'))
t=json.dumps(s,indent=1); i=t.find('"verifications"'); print(t[i:i+6500])
i=t.find('"proposed"'); print(t[i:i+300])
E
grep -l "^verifications" attempts/*.yaml | tail -1 | xargs -I{} sh -c 'grep -n -A45 "^verifications" {}'; head -14 questions/dijk-2018.yaml; grep -h "^dataset\|^dandiset\|^paper" questions/*.yaml | sort | uniq -c | sort -rn | head -5; grep -n "questions" tools/*.py | head
```

```
"verifications": {
   "type": "array",
   "items": {
    "type": "object",
    "additionalProperties": false,
    "required": [
     "date",
     "kind",
     "by",
     "results"
    ],
    "properties": {
     "date": {
      "type": "string",
      "format": "date"
     },
     "kind": {
      "enum": [
       "agent",
       "person",
[... 255 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "verification\|round\|assumed" tools/entry.py | head -60; sed -n 80,110p entries/dijk-2018/README.md 2>/dev/null | head -5; tail -25 transcripts/baden-2016/verifier-1.md | cut -c1-600
```

```
35:`handover` builds what a verifier is given in its first round
416:        # A verification round's review of a finding points at the finding by its number in the record.
417:        for r, rnd in enumerate(attempt.get("verifications") or [], 1):
420:                    report.error(where, f"verification round {r} reviews finding {item['finding']}, and the record "
422:        # The latest round that reviewed a claim decides it; a third round may review only some. Round 1
423:        # does not bind: the revision after it may change outcomes, and round 2 reviews them.
425:        for rnd in (attempt.get("verifications") or [])[1:]:
447:                                    f"verification agreed with {verified!r}; record the change under `proposed`, "
448:                                    "and verify it in another round")
668:        seconds = round(time.time() - started)
683:            "entry": entry["name"], "hash": entry_hash(entry_dir), "finished": round(time.time()),
692:    """The notebook without the author's conclusions, for a verifier's first round."""
8. **[does not affect a conclusion]** [42, 75] The 100% DS shares are by construction, because DS cells were clustered separately. The notebook does not say this.
9. **[does not affect a conclusion]** [17] G18's DS cluster (106 cells) is larger than its non-DS cluster (65). This contradicts the paper's stated reason for merging it. It is a discrepancy between data and paper, not a coding error.
10. **[does not affect a conclusion]** [85] Seven groups that the paper does not name (G5, 7, 9, 3, 20, 4 and 11) have a higher OS share than G30. The output shows this, but no text points it out.
11. **[does not affect a conclusion]** [60] Reading (b), one regression over all groups, was not run and this is not stated. For a saturated model the likelihood-ratio contrast is identical.
12. **[does not affect a conclusion]** [77] A typed string states three outcomes. It is not derived from data, and it left author conc
[... 20 more lines not kept]
```

**Agent**

Now the attempt record: the revised outcomes and the round-1 verification block, with reasons quoted from the report's table. I'll first check that a YAML round trip keeps the file's style.

**Agent calls Bash**

```bash
cat > $TMPDIR/rec.py <<'E'
import yaml,re,sys
p='attempts/baden-2016-01.yaml'
class D(yaml.SafeDumper):
    def increase_indent(self,flow=False,indentless=False): return super().increase_indent(flow,False)
dump=lambda d: yaml.dump(d,Dumper=D,sort_keys=False,allow_unicode=True,width=100)
if len(sys.argv)>1:
    a=open(p).read(); b=dump(yaml.safe_load(a)); import difflib
    print(sum(1 for l in difflib.unified_diff(a.splitlines(),b.splitlines()) if l[:1] in '+-'),len(a.splitlines())); sys.exit()
d=yaml.safe_load(open(p)); O={o['claim']:o for o in d['outcomes']}
def rep(c,a,b,k='notes'):
    assert O[c][k].count(a)==1,(c,a); O[c][k]=O[c][k].replace(a,b)

rep('ventral-chromatic-preference','It reverses if blue came first: the data show only that the second flash gives the larger response.','Second reading, blue first: 22 (13%), 37 (22%) and 25 (15%) of 171 fields prefer blue, and the claim would not be reproduced. The data show only that the second flash gives the larger response, and no line of the README names green or blue.')
rep('cluster-numbers-bic','The open choices change the outcome. A ridge of 1 gives 26 and 49 and a ridge of 0.01 gives 22 and 45, both within tolerance; bins scaled to unit variance give 22 and 37, and all recorded cells 31 and 68.',
 "The open choices change the outcome. Under the claim's seed a ridge of 1 gives 26 and 49 and a ridge of 0.01 gives 22 and 47 (searched in steps of one), all within tolerance. Under the four other seeds a ridge of 1 gives 28 and 45, 28 and 45, 32 and 48, 26 and 48, and a ridge of 0.01 gives 24 and 42, 22 and 39, 22 and 42, 22 and 45, so each puts both numbers within tolerance in two of five seeds. Bins scaled to unit variance give 22 and 37, and all recorded cells 31 and 68. The round-1 verifier would give partially_reproduced, because two ridges match; the disagreement is recorded.")
A=("Assumption: the sparse PCA takes time bins that are centred but not scaled, with an infinite ridge penalty (soft thresholding). The paper gives neither (Methods, Feature extraction). The ridge is the value the authors' later code passes to the same toolbox (ret2p-matlab, FeatBasis.m), which also scales each bin. Centring only is adopted because its features are localised in time, as the Methods say (\"The extracted features are localised in time\"): 2 of 20 spread over more than 3 s, against 11 to 14 in the three other versions run. A second check agrees but assumes that the features of Extended Data Fig. E10 are numbered in time order, which the paper does not state: only in this version do features 9, 12, 15 and 17 then fall in the frequency and contrast parts of the chirp.")
for c in ('cluster-numbers-bic','clustering-consistency','joint-clustering-misses-ds-types'):
    i=[k for k,x in enumerate(O[c]['deviations']) if x.startswith('Assumption: the sparse PCA')]; assert len(i)==1; O[c]['deviations'][i[0]]=A
x=O['cluster-numbers-bic']['deviations']; i=[k for k,v in enumerate(x) if v.startswith('The search covered')][0]
x[i]="The search covered 18 to 40 DS and 42 to 70 non-DS clusters in steps of one, and 16 to 36 and 36 to 62 for the two finite ridges. Other seeds used steps of 2 and 3, and the scaled bins and all recorded cells steps of 2 to 5."
O['clustering-consistency']['notes']+=" With a ridge of 1 (26 and 49 clusters, 8 surrogates) it is 0.978 and 0.967, and with all recorded cells (31 and 68) 0.964 and 0.963, so the outcome does not depend on those choices."
O['joint-clustering-misses-ds-types']['notes']+=" With a ridge of 1 (58 clusters) and with all recorded cells (78) G12 is again the only separate DS group, with median correlations of 0.957 and 0.960."
O['joint-clustering-misses-ds-types']['deviations'].append('The number of clusters was searched in steps of five with one seed.')
rep('gad-staining-separates-clusters','9 is still outside.','9 is still outside. Without the five alpha clusters alone the counts are 29, 26, 5 and 10.')
x=O['gad-staining-separates-clusters']['deviations']; x[0]+=" G19 is not one of the five alpha clusters of the Methods; it is left out as the sixth because 75 less 69 is six and its median soma area is above the threshold."
rep('ds-and-nonds-groups','the eight highest shares.','the eight highest shares, which is by construction, as the paper clustered DS and non-DS cells separately.')
rep('groups-uniform-in-space','(p = 0.011; 0.008 to 0.011 under four other seeds)',"(p = 0.009 under the claim's seed, 0.008 to 0.011 over five)")
rep('broad-types-consistent-across-experiments','Every set is present','As a share of all recorded cells RGCs are 45.3% (s.d. 8.7, range 34.3 to 63.8). Every set is present')
rep('coverage-factor-mean','Question for the authors:','The scan area includes 27 fields with three cells or fewer, as the Methods count all scans; without them the adopted reading gives 2.82, outside the tolerance. Question for the authors:')
O['high-cf-groups-hold-several-types']['notes']+=" Without the 27 fields of three cells or fewer the matching reading gives 9.61 and 8.69, both outside tolerance."
O['alpha-large-somata']['notes']+=" The claims file ties the 136 um2 to RGC and uncertain clusters (Fig. E2g legend); the Methods say \"total soma size distribution\". A question for a reader is recorded, and the outcome is the same either way."
O['alpha-smi32-positive-mini-not']['deviations'][0]="The minis are all negative and G24 all positive, so the fitted coefficient diverges and the likelihood-ratio test of the same logistic model decides, as the criterion says. One regression was fitted per pair; a single one over all groups was not run, as with a term for each group it gives the same likelihood ratios."
O['g2-new-off-ds']['notes']=O['g2-new-off-ds']['notes'].replace('100% direction tuned,','100% direction tuned (by construction, as DS cells were clustered separately),')
m=O['alpha-mini-independent-mosaics']; m['outcome']='blocked'; m.pop('assumed')
ks=list(m); new={}
for k in ks:
    new[k]=m[k]
    if k=='outcome': new['blocked_by']='methods_underspecified'
m.clear(); m.update(new)
m['notes']=("Changed from not_reproduced after round 1. The paper gives no measure of a mosaic or of independence, and its evidence is a map of one experiment, where the ON alpha has 2 cells (experiment 17). What was run does not support the claim. Reading (b): the median distance to the nearest cell of the same type is 64 (G8), 44 (G9), 40 (G24) and 38 um (G23), against 59, 39, 67 and 43 um with group labels shuffled within fields (p = 0.219, 0.144, 1.000 and 0.846; smallest p over five seeds 0.144). Within single fields, which needs no placement, p is 0.259, 0.139, 0.841 and 0.965. Distances between types are at chance (p = 0.507 and 0.612), as independence predicts. Reading (a): receptive fields of nearest neighbours overlap as much within a type (distance 0.13 to 0.21 of a diameter) as between types (0.15 and 0.16). A null result is weak evidence: a simulated regular type of 55 cells is detected in 95% of runs, 70% with a quarter of its cells misplaced and 23% with half, and one of 32 cells in about half. Question for the authors: how were mosaics and their independence judged?")
m['deviations']=["The nearest-neighbour test against labels shuffled within fields, and its p < 0.05, were chosen here; the paper gives no test (Results, Example RGC types, paragraph 2).",
 "The dataset has no field positions. Each field was placed by the median offset between its receptive field centres and somata; 4,546 of 5,024 RGCs could be placed. The two share axes and signs (within-field correlation 0.78 and 0.84 along the same axis, about 0 across), the position of a field has a standard error of about 5 um, and the nine fields of experiment 17 form a grid of three by three."]
rep('few-groups-prefer-high-frequency','The share is smaller among low-contrast groups in all four versions (0.47 against 0.54, 0.35 against 0.53, 0.20 against 0.92, 0.26 against 0.92).','Under the three other versions of the sparse PCA of cluster-numbers-bic it is 11 to 20. The share is smaller among low-contrast groups in all four readings of the adopted version (0.47 against 0.54, 0.35 against 0.53, 0.20 against 0.92, 0.26 against 0.92), but not in every reading of the others.')

tab={}
for l in open('transcripts/baden-2016/verifier-1-report.md'):
    r=re.match(r'\| ([a-z0-9-]+) \| (.+?) \| (.+) \|$',l)
    if r and r[1] in O: tab[r[1]]=(r[2],r[3])
assert set(tab)==set(O)
resp={
'cells-per-field':'No change.',
'ventral-chromatic-preference':'(B1) Blue first is now run and printed as a second reading: 13, 22 and 15% of fields then prefer blue, and the conclusion says the claim would not be reproduced. The README is printed; no line of it names green or blue, so the order stays an assumption and a question for the authors.',
'cluster-numbers-bic':"Outcome kept, disagreement recorded. The curves asked for were added: steps of one for both finite ridges, and four more seeds. Under the claim's seed they give 26 and 49 (ridge 1) and 22 and 47 (ridge 0.01), but each puts both numbers within tolerance in only two of five seeds, and the version adopted in none. The criterion leaves the ridge open, and where such readings differ the protocol has the author adopt the best supported one. The version adopted is the only one whose features are localised in time, as the Methods say, which does not need the feature numbers of Fig. E10 to be in time order. That second check is now said to rest on this assumption. The conclusion says that both finite ridges come closer to the paper. (B2)",
'clustering-consistency':'(B6) Added a ridge of 1 (0.978 and 0.967) and all recorded cells (0.964 and 0.963), with 8 surrogates each. The outcome is the same.',
'joint-clustering-misses-ds-types':'(B6) Added a ridge of 1 and all recorded cells: G12 is again the only separate DS group, with median correlations of 0.957 and 0.960. The step of five and the single seed of the BIC search are now stated. The search was not refined.',
'gad-staining-separates-clusters':'(B7) The text now says that G19 is not one of the five alpha clusters and why it was left out; the count without the five alone (29, 26, 5, 10) was added.',
'ds-and-nonds-groups':'(B8, B9) The conclusion now says that the 100% shares are by construction. The size of the DS cluster in G18 was already a finding about the paper.',
'known-types-accounted-for':'(B12) The typed line that stated three outcomes was removed from the code.',
'groups-uniform-in-space':"(B4) The placement of fields is now checked in the data section: somata and receptive field centres share axes and signs (within-field r 0.78 and 0.84, about 0 across), and experiment 17 forms a grid of three by three. The p for experiment 17 is now given under the claim's seed (0.009).",
'broad-types-consistent-across-experiments':'(B15) Shares of all recorded cells were added: RGCs 45.3%, s.d. 8.7, range 34.3 to 63.8.',
'coverage-factor-mean':'(B5) A row without the 27 near-empty fields was added: 2.82, outside the tolerance. The conclusion now says the match is fragile. All fields are kept in the main result, as the Methods count the total scan area.',
'high-cf-groups-hold-several-types':'(B5) Without the near-empty fields G12 is 9.61 and G17 8.69, both outside tolerance. The conclusion now says so.',
'alpha-large-somata':'(B16) A question for a reader was added to questions/baden-2016.yaml. The claim is unchanged.',
'alpha-smi32-positive-mini-not':'(B11) The notebook now says that the single regression over all groups was not run, and why it gives the same contrast.',
'alpha-mini-independent-mosaics':'Changed to blocked, methods_underspecified. The paper gives no measure, the p < 0.05 rule was this attempt\'s own, and the simulated power shows that a null result is weak, so it is now treated as groups-uniform-in-space is. (B3, B4) Added the check of axes and signs, the map of experiment 17 and a test within single fields that needs no placement (p 0.139 to 0.965). The 8 um pair lies within one field, so it is not a placement error.',
'g2-new-off-ds':'(B8) The conclusion now says that the 100% shares are by construction.',
'os-enriched-groups':'(B10) No change: the conclusion, which was removed from the verifier\'s copy, already names the seven groups above G30.',
'dsi-does-not-separate-ds':'(B14) No change.',
'groups-span-polarity-and-locality':'(B13) No change.',
'ds-groups-several-directions':'No change. The notes already give the within-retina agreement of G29 (0.27) and G6 (0.24).',
'few-groups-prefer-high-frequency':'The group counts under the other sparse PCA versions were added (11 to 20 of 32). They showed that the smaller share among low-contrast groups does not hold in every reading of the other versions, and the text was corrected.',
}
extra={'cluster-numbers-bic':' (Problem 2) Seeds alone move the optimum over 26 to 33 (DS) and 49 to 61 (non-DS), so neither the miss nor the matches are firm.',
'alpha-mini-independent-mosaics':" (Problem 3) The mosaic claim is labelled \"tested\", while uniformity, which also lacks a measure, is labelled \"blocked\". The p < 0.05 rule is the author's own."}
res=[]
for c in O:
    v,why=tab[c]; o=v.split(',')[0].split(' (')[0].strip()
    q=re.search(r'\((.*)\)|, (conditional)',v)
    t=(f"{v[0].upper()+v[1:]}. " if ('conditional' in v or 'premise' in v) else '')+re.sub(r'\s*\[[\d, ]+\]','',why).replace('–',' to ').replace('−','-')+extra.get(c,'')
    was='not_reproduced' if c in('cluster-numbers-bic','alpha-mini-independent-mosaics') else O[c]['outcome']
    assert '—' not in t
    res.append(dict(claim=c,agrees=o==was,outcome=o,reason=t,response=resp.get(c,'No change.')))
print([r['claim'] for r in res if not r['agrees']])
d['verifications']=[dict(date='2026-12-26',kind='agent',by='Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)',
 reviewed="The first executed notebook with the conclusion cells and the summary removed, the helper module and the claims file, with the paper's full text. The verifier tested the mixture model, sparse PCA, permutation, likelihood-ratio, quality and pair-concentration helpers on synthetic data. It had no attempt record, and agreement is judged here against the outcomes of the record at that time. Its report is transcripts/baden-2016/verifier-1-report.md.",results=res)]
order=list(d); 
if order.index('findings')<order.index('verifications'):
    f=d.pop('findings'); d['findings']=f
open(p,'w').write(dump(d))
E
python3 $TMPDIR/rec.py test && python3 $TMPDIR/rec.py && git diff --stat
cat > questions/baden-2016.yaml <<'E'
# Questions from attempt baden-2016-01 (author-revise-1, 2026-12-26) about the claims file
# claims/baden-2016.yaml, raised by the round-1 verifier (problem B16) and asked under docs/protocol.md,
# "Hand over for verification". The claim is tested as written.
paper: doi:10.1038/nature16468
questions:
- claim: alpha-large-somata
  asked: 2026-12-26
  question: >-
    The criterion calls 136 um^2 the mean plus 1 s.d. of the soma size distribution of cells in RGC and
    uncertain clusters. The Methods call it the mean plus 1 s.d. of the "total soma size distribution".
    Should the criterion name the distribution of all recorded cells?
  passage: >-
    "We extracted all cells with large cell bodies (>136 μm²; mean +1 s.d. of total soma size
    distribution; Extended Data Fig. E2g,h) from RGC and uncertain clusters." (Methods, Identification
    of alpha-RGCs). "distribution of region of interest (ROI) area (as proxy for soma size) for all
    cells classified as RGCs and “uncertain” (e 2). ... Dashed line marks threshold to separating
    large-soma cells (Methods)." (Extended Data Fig. E2g legend)
  why: >-
    The number is the threshold of the claim. In the dataset the mean plus 1 s.d. is 136.5 um^2 over all
    recorded cells and 165.8 um^2 over RGC and uncertain groups, so the first reading gives the paper's
    number. The outcome does not change here, as the threshold is fixed at 136 um^2 and the median soma
    areas of G5, G8 and G24 (213, 201 and 242 um^2) exceed both values.
E
sed -i 's/^| cluster-numbers-bic .*/| cluster-numbers-bic | Not reproduced, on an assumption |/; s/^| alpha-mini-independent-mosaics .*/| alpha-mini-independent-mosaics | Blocked: methods underspecified |/; s/traces and stimuli\. Those/traces and stimuli; somata and receptive field centres on the same axes, for placing fields. Those/' entries/baden-2016/README.md
git diff entries/baden-2016/README.md; python tools/entry.py check entries/baden-2016; grep -n "—\|rather" entries/baden-2016/*.{md,py,ipynb,yaml} attempts/baden-2016-01.yaml questions/baden-2016.yaml; date -u
```

```
0 641
['cluster-numbers-bic', 'alpha-mini-independent-mosaics']
 attempts/baden-2016-01.yaml                   | 459 +++++++++++++++++++++-----
 entries/baden-2016/reproduce_baden_2016.ipynb | 299 +++++++++++++----
 entries/baden-2016/requirements.in            |   1 +
 entries/baden-2016/requirements.lock.txt      |   4 +
 entries/baden-2016/rgc.py                     |  25 +-
 5 files changed, 636 insertions(+), 152 deletions(-)
diff --git a/entries/baden-2016/README.md b/entries/baden-2016/README.md
index 514aec85..946f0ca5 100644
--- a/entries/baden-2016/README.md
+++ b/entries/baden-2016/README.md
@@ -30,7 +30,7 @@ mouse ganglion cell layer, with the paper's clusters, groups, stains and genetic
 | alpha-smi32-positive-mini-not | Reproduced |
 | sustained-off-alpha-moderate-smi32 | Reproduced |
 | on-alpha-pv-positive-mini-not | Reproduced |
-| alpha-mini-independent-mosaics | Not reproduced, on an assumption |
+| alpha-mini-independent-mosaics | Blocked: methods underspecified |
 | mini-alpha-smaller-arbours | Blocked: data missing |
 | g10-local-edge-detector | Reproduced |
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
python tools/entry.py all entries/baden-2016; date -u; python3 $TMPDIR/dump.py executed/baden-2016/reproduce_baden_2016.ipynb > $TMPDIR/new.txt
python3 - <<'E'
import json
new=json.load(open('executed/baden-2016/reproduce_baden_2016.ipynb'))
def out(c): return ''.join(''.join(o.get('text') or []) for o in c.get('outputs',[]))
N={c['id']:c for c in new['cells']}
for i in ('c001','c033','c034','c037','c040','c089','c131'): print('####',i,'\n'+out(N[i])[:6000])
print('errors',[c['id'] for c in new['cells'] for o in c.get('outputs',[]) if o['output_type']=='error' or o.get('name')=='stderr'])
E
```

```
Installed kernelspec registry-baden-2016 in executed/baden-2016/.venv/share/jupyter/kernels/registry-baden-2016
0 error(s)
pass  reproduce_baden_2016.ipynb  (1078 s)
Sat Dec 26 05:44:27 UTC 2026
#### c001 
DRYAD:d9v38 version 615, loaded in 0 s
BadenEtAl_RGCs_2016_v1.mat MD5 matches Dryad's file list: True
README_for_BadenEtAl_RGCs_2016_v1.pdf MD5 matches Dryad's file list: True

#### c033 
DS: 2523 cells, optimum (a) 33, (b) 33; BIC above the minimum by {18: 2626, 19: 2291, 20: 1791, 21: 1554, 22: 973, 23: 688, 24: 546, 25: 37, 26: 273, 27: 246, 28: 162, 29: 197, 30: 183, 31: 147, 32: 132, 33: 0, 34: 286, 35: 438, 36: 361, 37: 928, 38: 705, 39: 985, 40: 895}
non-DS: 5699 cells, optimum (a) 58, (b) 58; BIC above the minimum by {42: 2045, 43: 1581, 44: 1528, 45: 1106, 46: 1028, 47: 668, 48: 961, 49: 296, 50: 1146, 51: 641, 52: 426, 53: 463, 54: 180, 55: 567, 56: 522, 57: 152, 58: 0, 59: 450, 60: 839, 61: 578, 62: 844, 63: 1070, 64: 773, 65: 922, 66: 1261, 67: 1051, 68: 1363, 69: 1375, 70: 2075}
75 s

#### c034 
centred, ridge 1, DS, BIC above the minimum by {16: 2723, 17: 2141, 18: 1752, 19: 1318, 20: 1021, 21: 550, 22: 531, 23: 440, 24: 263, 25: 125, 26: 0, 27: 30, 28: 121, 29: 67, 30: 40, 31: 196, 32: 327, 33: 460, 34: 403, 35: 458, 36: 1188}
centred, ridge 1, non-DS, BIC above the minimum by {36: 2054, 37: 1476, 38: 936, 39: 1175, 40: 807, 41: 1006, 42: 874, 43: 605, 44: 258, 45: 156, 46: 211, 47: 449, 48: 585, 49: 0, 50: 676, 51: 397, 52: 332, 53: 741, 54: 906, 55: 1046, 56: 906, 57: 832, 58: 1035, 59: 1384, 60: 1034, 61: 1607, 62: 1466}
centred, ridge 0.01, DS, BIC above the minimum by {16: 975, 17: 735, 18: 524, 19: 279, 20: 152, 21: 79, 22: 0, 23: 221, 24: 64, 25: 255, 26: 207, 27: 265, 28: 363, 29: 581, 30: 825, 31: 911, 32: 1693, 33: 1530, 34: 1497, 35: 1923, 36: 2111}
centred, ridge 0.01, non-DS, BIC above the minimum by {36: 690, 37: 586, 38: 267, 39: 647, 40: 356, 41: 476, 42: 75, 43: 432, 44: 438, 45: 128, 46: 341, 47: 0, 48: 417, 49: 428, 50: 667, 51: 1
[... 60 more lines not kept]
```

**Agent**

Every number matches the text. The run now takes 18 minutes, not the 13 the README and `entry.yaml` state. I'll check whether correcting that invalidates the run's stamp.

**Agent calls Bash**

```bash
sed -n '/^def entry_hash/,/^def reusable/p' tools/entry.py; python tools/entry.py hash entries/baden-2016
sed -i 's/It takes about 13 minutes/It takes about 18 minutes/' entries/baden-2016/README.md; sed -i 's/runtime_minutes: 13/runtime_minutes: 18/' entries/baden-2016/entry.yaml
python tools/entry.py hash entries/baden-2016; git status --short | grep -v '^?? \.'
```

```
def entry_hash(entry_dir: Path) -> str:
    """A hash of everything a run of the entry's notebooks reads from the repository: every file of the entry (its
    notebooks, helpers, lock and entry.yaml, which names the Python and the dataset versions), the packages `run`
    adds, and RUN_VERSION. Two runs from the same hash execute the same code on the same data versions."""
    import hashlib
    h = hashlib.sha256(f"run {RUN_VERSION}; harness {' '.join(HARNESS)}; python {python_of(entry_dir)}\n".encode())
    for path in sorted(p for p in entry_dir.rglob("*") if p.is_file()):
        rel = path.relative_to(entry_dir)
        if any(part in ("__pycache__", ".ipynb_checkpoints", ".venv") or part.endswith(".pyc") for part in rel.parts):
            continue
        h.update(f"{rel.as_posix()}\0{file_hash(path)}\n".encode())
    return h.hexdigest()


def reusable(entry_dir: Path, output_dir: Path, max_minutes: float) -> dict | None:
7979da536352e4f7b24a544b86f29912fb81f38f027467ec9e8e6e412bf4c75f
a05b8893ed6b4cec7f143d2acfb2a8cfcba02abf84f00f1321dcaf6ba03cd93f
 M attempts/baden-2016-01.yaml
 M entries/baden-2016/README.md
 M entries/baden-2016/entry.yaml
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la scripts | head -5; cp executed/baden-2016/reproduce_baden_2016.ipynb $TMPDIR/run1.ipynb
( python tools/entry.py all entries/baden-2016 > $TMPDIR/all.log 2>&1; echo "exit $?" >> $TMPDIR/all.log ) &
cat > $TMPDIR/chk.py <<'E'
import re,yaml,json,os
T=os.environ['TMPDIR']
old=open(T+'/nb1.txt').read(); new=open(T+'/new.txt').read()
def outs(t):
    r={}
    for b in re.split(r'\n##### ',t):
        m=re.search(r'id=(\w+)',b); 
        if m: r[m[1]]=[l.replace('--> ','') for x in [b.split('\n--> ',1)] if len(x)>1 for l in x[1].splitlines() if l.strip()]
    return r
a,b=outs(old),outs(new)
for k in a:
    miss=[l for l in a[k] if l not in b.get(k,[])]
    if miss: print(k,len(miss),[m[:150] for m in miss[:4]])
d=yaml.safe_load(open('attempts/baden-2016-01.yaml'))
nums=set(re.findall(r'\d+(?:\.\d+)?',new.replace(',','')))
for o in d['outcomes']:
    n=[x for x in re.findall(r'\d+\.\d+|\d{2,}',str(o.get('notes')).replace(',','')) if x not in nums]
    if n: print(o['claim'],n)
from collections import Counter; print(Counter(o['outcome'] for o in d['outcomes'])); print(len(d['verifications'][0]['results']))
for r in d['verifications'][0]['results']:
    if not r['agrees'] or 'condition' in r['reason'] or 'premise' in r['reason']: print(r['claim'],r['outcome'],'|',r['reason'])
E
python3 $TMPDIR/chk.py; wait; cat $TMPDIR/all.log; date -u
python3 - <<'E'
import json,os
f=lambda p:{c['id']:''.join(''.join(o.get('text') or []) for o in c.get('outputs',[])) for c in json.load(open(p))['cells']}
a,b=f(os.environ['TMPDIR']+'/run1.ipynb'),f('executed/baden-2016/reproduce_baden_2016.ipynb')
import re
z=lambda s:re.sub(r'\d+(\.\d+)? (s|min)\b','',s)
print('cells whose output differs between the two runs, times aside:',[k for k in a if z(a[k])!=z(b[k])])
E
```

```
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 26 04:54 scripts
c032 4 ['centred, ridge inf       feature 9, 12, 15, 17 in time order at [10.9 14.8 20.9 25.7] s; features spread over more than 3 s: 2 of 20', 'bins scaled, ridge inf   feature 9, 12, 15, 17 in time order at [ 2.   4.6 11.9 21.1] s; features spread over more than 3 s: 11 of 20', 'centred, ridge 1         feature 9, 12, 15, 17 in time order at [ 9.4 12.7 18.  23.6] s; features spread over more than 3 s: 11 of 20', 'centred, ridge 0.01      feature 9, 12, 15, 17 in time order at [10.8 15.  19.6 21.5] s; features spread over more than 3 s: 14 of 20']
c033 1 ['215 s']
c034 10 ['               version  DS cells  DS (a)  DS (b)  non-DS cells  non-DS (a)  non-DS (b)', '     main, seed + 1000      2523      32      32          5699          58          58', '     main, seed + 2000      2523      26      26          5699          61          61', '     main, seed + 3000      2523      30      30          5699          49          49']
c037 1 ['447 s']
c040 1 ['197 s']
c104 1 ['criterion: ds-and-nonds-groups partially reproduced, alpha-large-somata reproduced, g10-local-edge-detector reproduced']
c128 5 ['feature: time, s: {1: 2.0, 2: 2.8, 3: 3.6, 4: 4.7, 5: 6.2, 6: 6.5, 7: 8.9, 8: 10.0, 9: 10.9, 10: 11.9, 11: 13.0, 12: 14.8, 13: 14.9, 14: 18.4, 15: 20.', '(a) same rank, features 12/9 and 17/15, group median: frequency index above 0 in 16 of 32 groups; share 0.47 of 19 low-contrast groups, 0.54 of the re', '(a) same rank, features 12/9 and 17/15, group mean: frequency index above 0 in 14 of 32 groups; share 0.35 of 17 low-contrast groups, 0.53 of the rest', '(b) last against first, features 13/8 and 18/15, group median: frequency index above 0 in 15 of 32 groups; share 0.20 of 20 low-contrast groups, 0.92 ']
c131 1 ['notebook run time 26.3 min']
mini-alpha-smaller-rf ['0.01232', '0.00026', '0.0085']
g17-diverse-to-other-bars ['826']
Counter({'reproduced': 26, 'blocked': 12, 'partially_reproduced': 5, 'not_reproduced': 1})
[... 12 more lines not kept]
```

**Agent**

# Round 1 revision of `baden-2016-01`

The revision is finished: one outcome changed and one disagreement with the verifier is recorded. `python tools/entry.py all entries/baden-2016` passes in 18 minutes. Two full runs gave identical results, and nothing is committed. The record now stands at 26 reproduced, 5 partially reproduced, 1 not reproduced and 12 blocked.

## Outcomes
- **Changed: `alpha-mini-independent-mosaics`**, from not reproduced to blocked (`methods_underspecified`). The paper gives no measure of a mosaic, the p < 0.05 rule was mine, and the simulations show that a null result is weak evidence. The conclusion still says that nothing run supports the claim.
- **Kept, disagreement recorded: `cluster-numbers-bic`** stays not reproduced; the verifier would give partially reproduced because two other ridge penalties match.
  - I ran the full curves it asked for. Each of those ridges puts both cluster numbers within tolerance in only 2 of 5 seeds, and the adopted version does in none.
  - The adopted version is the only one whose features are localised in time, as the Methods say.
  - The conclusion says that both other ridges come closer to the paper.

The verifier agreed with the other 42 outcomes.

## Added
- **Colour order:** blue first is now a second reading, and it would reverse the outcome. The README, now printed in the notebook, never names green or blue.
- **Field placement:** somata and receptive fields share axes and signs, and experiment 17 forms a 3 x 3 grid. A mosaic test within single fields gives the same result.
- **Coverage factor:** without the 27 near-empty fields, the mean (2.82), G12 (9.61) and G17 (8.69) all miss tolerance. The conclusions now call the match fragile.
- **Consistency and joint clustering:** both hold with a ridge of 1 and with all recorded cells.
- **Smaller additions:** GAD67 counts without the five alpha clusters alone, and broad-type shares of all recorded cells.

## Corrected
- **High-frequency claim:** I had written that the share is smaller among low-contrast groups "in every version". That fails under some of the other feature versions. The claim stays blocked.
- **Wording:** the text now says that the 100% direction-selective shares are by construction. I removed the typed line of outcomes, and corrected the p-value for experiment 17 to 0.009.
- **Fitting code:** about 20% faster, with identical cluster labels in 100 test fits.

I added one question for a reader in `questions/baden-2016.yaml`, on which soma size distribution the 136 µm² threshold refers to. It does not affect the outcome.

## Not done
- The joint clustering search still uses steps of five and one seed, which the text now states.
- The single regression over all groups for SMI-32 was not run, because it gives the same contrast.
- I did not compare the sparse PCA code with its sources again, and the Supplementary Information is still unavailable.
- No finding is rated critical, so round 2 has none to review.

## End of run

38 turns, 53 minutes, $3.25 at API prices, result: success.
