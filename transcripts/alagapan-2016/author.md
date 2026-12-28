# alagapan-2016 · author · run 52047219937

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat docs/protocol.md; ls . docs docs/archives paper entries claims attempts tools
```

**Agent calls Bash**

```bash
cat claims/alagapan-2016.yaml; cat README.md docs/archives/zenodo.md
```

```
<persisted-output>
Output too large (82.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e27be42c-df9e-4fa2-aedb-6de1d63413be/tool-results/bbc5atryq.txt

Preview (first 2KB):
Sun Dec 27 03:11:54 UTC 2026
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

```
<persisted-output>
Output too large (55.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e27be42c-df9e-4fa2-aedb-6de1d63413be/tool-results/bzg9a9ic1.txt

Preview (first 2KB):
# Claims for Alagapan, Schmidt, Lefebvre, Hadar, Shin & Frohlich (2016), PLoS Biology,
# "Modulation of Cortical Oscillations by Low-Frequency Direct Cortical Stimulation Is
# State-Dependent", doi:10.1371/journal.pbio.1002424. Dataset ZENODO:45811.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-27, protocol as stated in docs/protocol.md.
#
# Text read. The version of record from PubMed Central (PMC4811434, open access JATS), in
# paper/10.1371-journal.pbio.1002424.txt: main text, Materials and Methods, Tables 1 and 2, figure
# legends and the legends of S1 to S5 Fig (the whole supplement). That file drops the displayed
# equations, so they were read in the JATS at Europe PMC. No PDF was supplied. Figures 1, 2 and 4
# and S1, S3, S4 and S5 Fig were viewed as images from the publisher's site. Values read off a
# figure are marked as such and are approximate.
#
# Code read. None. The paper links no analysis or model code ("custom scripts written in Matlab").
# It links only the Zenodo record, of which the title and description alone were read, not the file.
#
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
 "file_path": "claims/alagapan-2016.yaml"
}
```

```
1	# Claims for Alagapan, Schmidt, Lefebvre, Hadar, Shin & Frohlich (2016), PLoS Biology,
2	# "Modulation of Cortical Oscillations by Low-Frequency Direct Cortical Stimulation Is
3	# State-Dependent", doi:10.1371/journal.pbio.1002424. Dataset ZENODO:45811.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
5	# 2026-12-27, protocol as stated in docs/protocol.md.
6	#
7	# Text read. The version of record from PubMed Central (PMC4811434, open access JATS), in
8	# paper/10.1371-journal.pbio.1002424.txt: main text, Materials and Methods, Tables 1 and 2, figure
9	# legends and the legends of S1 to S5 Fig (the whole supplement). That file drops the displayed
10	# equations, so they were read in the JATS at Europe PMC. No PDF was supplied. Figures 1, 2 and 4
11	# and S1, S3, S4 and S5 Fig were viewed as images from the publisher's site. Values read off a
12	# figure are marked as such and are approximate.
13	#
14	# Code read. None. The paper links no analysis or model code ("custom scripts written in Matlab").
15	# It links only the Zenodo record, of which the title and description alone were read, not the file.
16	#
17	# Data the paper used. Three patients with epilepsy (all female, right-handed) with subdural grids,
18	# recorded at 800 Hz (Table 1; Methods, ECoG Data Collection).
19	#   P001, age 21, eyes-closed and task-engaged (visual working memory), 14 stimulation pairs, 28
20	#     stimulations, 1 per pair per condition; 24 right parietal electrodes, four noisy electrodes
[... 667 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/archives/zenodo.md; ls -la . docs docs/archives paper entries claims attempts tools; date -u
```

```
<persisted-output>
Output too large (134.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e27be42c-df9e-4fa2-aedb-6de1d63413be/tool-results/bi7gns8ye.txt

Preview (first 2KB):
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
  identifiers marked `isSupplementTo`, `isDescribedBy` or `isCitedBy` that
  are journal articles or preprints; otherwise give the paper's DOI to the
  builder (`<record id>=<paper DOI>`), from the paper's data statement.
  Related identifiers marked `isSupplementTo` a GitHub repository are listed
  under `code`.
[... 16 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 420,
 "limit": 480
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
sed -n '30,200p' docs/archives/zenodo.md; ls . docs docs/archives paper claims tools questions; ls entries attempts | head -50; ls -la entries/fouke-2025; python3 - <<'E'
import json
d=json.load(open('targets/zenodo.json'))
L=d if isinstance(d,list) else d.get('targets',d.get('datasets',d))
for t in L:
    if '45811' in json.dumps(t)[:3000]: print(json.dumps(t,indent=1)[:6000])
E
```

```
files are at `https://zenodo.org/api/records/<id>` (under `files`, each with
  `key`, `size` and `checksum`), and each file at
  `https://zenodo.org/api/records/<id>/files/<key>/content`. Open it with
  `fsspec.open(url, block_size=2**20)`, opening a zip in place with
  `zipfile`, or with `pandas`, and read it into memory; do not download whole
  files to disk. A record whose files are restricted or embargoed
  (`access_right` other than `open`) is not a target. The record's
  description, in the target list, and a README among its files, when there
  is one, describe the data.
- **In an entry.** The entry names the dataset as `zenodo:<id>/<id>` under
  `related`, and gives in the notebook header the MD5 of each file read.
.:
LICENSE
LICENSE-data
README.md
attempts
bunfig.toml
claims
docs
entries
[... 1189 more lines not kept]
```

**Agent calls Bash**

```bash
wc paper/*; cat papers/datasets/alagapan-2016.yaml; ls papers papers/author-notes questions 2>/dev/null| head -40; cat docs/design.md | head -c 28000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat paper/*.txt | cut -c1-6000 | head -330
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat entries/fouke-2025/{README.md,entry.yaml,requirements.in}; head -c 14000 attempts/fouke-2025-01.yaml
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
[... 278 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/fouke-2025; python3 - <<'E'
import json
n=json.load(open('reproduce_fouke_2025.ipynb'))
print(n['metadata'],n['nbformat'],n['nbformat_minor'])
for c in n['cells'][:12]:
    print('=====',c['cell_type'],c.get('metadata'),c.get('id')); print(''.join(c['source'])[:3500])
E
which uv python3; python3 -V; python3 -c "import numpy,scipy,fsspec,docx;print(numpy.__version__)"; df -h $TMPDIR; nproc
```

```
{'kernelspec': {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'}} 4 5
===== markdown {} 55a2264c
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

[... 220 more lines not kept]
```

**Agent calls Bash**

```bash
cd  date -u; sed -n '20,400p' paper/*.txt | head -c 28000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  sed -n '20,400p' paper/*.txt | tail -c +28001 | head -c 28000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  uv venv -q $TMPDIR/v && VIRTUAL_ENV=$TMPDIR/v uv pip install -q numpy scipy matplotlib pandas fsspec aiohttp requests python-docx h5py; 
mkdir -p $TMPDIR/w; cat > $TMPDIR/w/look.py <<'E'
import fsspec,io,hashlib,scipy.io as sio,numpy as np,docx,re
U="https://zenodo.org/api/records/45811/files/%s/content"
for k in ("README.docx","CompleteDataset.mat"):
    with fsspec.open(U%k,block_size=2**20) as f: b=f.read()
    print(k,len(b),hashlib.md5(b).hexdigest())
    if k.endswith('docx'):
        d=docx.Document(io.BytesIO(b)); print("\n".join(p.text for p in d.paragraphs))
        for t in d.tables:
            for r in t.rows: print([c.text for c in r.cells])
    else:
        print(b[:128]); m=sio.loadmat(io.BytesIO(b))
        def show(n,v,dep=0):
            p='  '*dep
            if isinstance(v,np.ndarray) and v.dtype==object:
                print(p,n,'cell',v.shape)
                for i,x in enumerate(v.ravel()): show(f'[{i}]',x,dep+1)
            elif isinstance(v,np.ndarray) and v.dtype.names:
                print(p,n,'struct',v.shape,v.dtype.names)
                for q in v.dtype.names: show(q,v[q][0,0] if v.size==1 else v[q],dep+1)
            elif isinstance(v,np.ndarray):
                s=''
                if v.dtype.kind in 'fiu' and v.size: s=f'min {np.nanmin(v):.4g} max {np.nanmax(v):.4g} nan {np.isnan(v.astype(float)).sum()}'
                else: s=str(v)
                print(p,n,v.shape,v.dtype,s)
            else: print(p,n,type(v),v)
        for n in m: show(n,m[n])
E
$TMPDIR/v/bin/python $TMPDIR/w/look.py
```

```
README.docx 15751 0342d61a6048c19dea0ed0d63bb6eea1
Dataset accompanying publication:
"Modulation of Cortical Oscillations by Low-Frequency Direct Cortical Stimulation is State-Dependent", Alagapan, Schmidt, Lefebvre, Hadar, Shin and Frohlich
For questions, contact [removed: an e-mail address]
The mat file consists of the following Matlab variables
Electrode Distance: 3 x 1 cell array containing the arrays (trial x electrode) of distance from stimulating electrode to recording electrode for the three ECoG participants. (First array corresponds to P001, Second array corresponds to P005 and Third array corresponds to P008)
Spectra_Electrode_EC: 3 x 1 cell array consisting of nTrial x nFreq x nChannels x nEpochs matrices for each subject’s eyes-closed experiment. nTrial  corresponds to number of trials, nFreq corresponds to frequencies at which spectral power is calculated, nChannels corresponds to number of electrodes in the analysis and nEpochs corresponds to “Before Stimulation”, “During Stimulation” and “After Stimulation” epochs. 
Spectra_Electrode_EO: 3 x 1 cell array consisting of nTrial x nFreq x nChannels x nEpochs matrices for each subject’s eyes-open experiment. The dimensions are the same as above. The first array consists of task-engaged dataset from Participant P001.
MI_Summary: 8 x 1 cell array consisting of 3 x 1 cell arrays of modulation indexes for the three participants. The 8 arrays stand for the modulation indexes in different epochs and different frequencies. Refer MI_Summary_Names
MI_Summary_Names: 8 x 1 cell array consisting of strings denoting the arrays in MI_Summary. During in text corresponds to “During Stimulation” epoch and After corresponds to “After Stimulation” epoch. 
f: Frequencies at which spectral power was estimated.
NetworkModel: Matlab struct containing the time series generated by the network model and corresponding spectra. The timeseries consists of 4 columns – 1st column corresponds to time, 2nd column corresponds to task-engag
[... 84 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n '20,504p' paper/*.txt | tail -c +54800 | grep -v '^$' | head -120 | cut -c1-2500
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/w; curl -sS -m 60 "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC4811434/fullTextXML" -o jats.xml; ls -la jats.xml; $TMPDIR/v/bin/python -I - <<'E'
import re
s=open('jats.xml',encoding='utf8').read()
i=s.find('Computational Model</title>'); 
for m in re.finditer('<title>Computational Model</title>',s): i=m.start()
t=s[i:i+60000]
j=t.find('</sec>'); t=t[:j+10]
t=re.sub(r'<mml:mfrac[^>]*>','(FRAC ',t); t=re.sub('</mml:mfrac>',')',t)
t=re.sub(r'<mml:msub[^>]*>','{SUB ',t); t=re.sub('</mml:msub>','}',t)
t=re.sub(r'<mml:msup[^>]*>','{SUP ',t); t=re.sub('</mml:msup>','}',t)
t=re.sub(r'<mml:msubsup[^>]*>','{SUBSUP ',t); t=re.sub('</mml:msubsup>','}',t)
t=re.sub(r'<mml:munderover[^>]*>','{UO ',t); t=re.sub('</mml:munderover>','}',t)
t=re.sub(r'</mml:m[ino]>',' ',t); t=re.sub('</p>|</disp-formula>','\n',t)
t=re.sub('<[^>]+>','',t); print(t[:9000])
for m in re.finditer('<table-wrap[^>]*id="[^"]*t002".*?</table-wrap>',s,re.S): print(re.sub(r'<[^>]+>','|',m.group(0)))
E
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > ld.py <<'E'
import fsspec,io,scipy.io as sio,numpy as np,os
def load():
    with fsspec.open("https://zenodo.org/api/records/45811/files/CompleteDataset.mat/content",block_size=2**20) as f: b=f.read()
    return sio.loadmat(io.BytesIO(b),squeeze_me=False)
E
cat > a.py <<'E'
from ld import *; from scipy import stats
np.set_printoptions(linewidth=220,precision=3,suppress=True)
m=load(); f=m['f'].ravel(); print(f[:5],f[190:200],f[-3:],np.diff(f).min())
D=m['ElectrodeDistance'].ravel(); EC=m['Spectra_Electrode_EC'].ravel(); EO=m['Spectra_Electrode_EO'].ravel()
for p in range(3):
    print('== P',p); print(D[p])
    for n,S in (('EC',EC[p]),('EO',EO[p])):
        z=(S==0).all(axis=(1)); print(n,S.shape,'allzero trial x elec by epoch'); print([np.argwhere(z[:,:,e]).tolist() for e in range(3)]); print('any zero elsewhere',((S==0).any(axis=1)&~z).sum())
        flat=S.reshape(S.shape[0],-1)
        for i in range(len(flat)):
            for j in range(i): 
                if np.allclose(flat[i],flat[j]): print('dup trials',i,j)
N=[str(x[0]) for x in m['MI_Summary_Names'].ravel()]
for k,n in enumerate(N):
    for p in range(3):
        v=m['MI_Summary'].ravel()[k].ravel()[p].astype(float); w=v[~np.isnan(v)]
        t=stats.ttest_1samp(w,0); print(n,'P',p,len(w),'mean %.4f sem %.4f p %.4f'%(w.mean(),stats.sem(w),t.pvalue))
E
$TMPDIR/v/bin/python a.py
```

```
[0.5 0.6 0.7 0.8 0.9] [19.5 19.6 19.7 19.8 19.9 20.  21.  22.  23.  24. ] [78. 79. 80.] 0.09999999999999787
== P 0
[[54.199 50.196 47.752 46.068 70.186 71.422 73.165 75.7   79.233 80.272 81.654 84.942]
 [58.144 51.819 46.049 40.149 70.084 68.465 67.669 67.738 79.021 77.59  76.685 77.709]
 [65.216 58.574 51.302 42.861 73.174 69.254 65.978 63.024 81.119 77.539 74.276 72.646]
 [74.917 69.19  61.937 53.103 79.392 73.978 68.762 62.896 85.73  80.532 75.198 70.904]
 [44.512 40.422 38.321 37.566 60.474 61.957 64.128 67.31  69.562 70.8   72.561 76.389]
 [49.249 42.347 36.138 30.124 60.392 58.627 57.988 58.588 69.4   67.901 67.191 68.652]
 [59.09  51.925 44.049 34.923 65.42  60.867 57.178 54.081 73.235 69.173 65.634 63.902]
 [69.24  63.067 55.369 46.129 71.918 65.785 60.003 53.72  78.036 72.257 66.503 61.876]
 [22.326 22.024 24.599 30.969  5.095  5.095 14.436 24.76  11.158 10.949 17.583 27.39 ]
 [37.519 33.837 30.654 30.335 24.509 14.662  5.372  5.372 26.641 17.897 11.288 12.454]
 [29.39  31.192 34.375 40.368 10.798 11.406 17.867 26.813  4.98   4.98  14.704 25.369]
 [42.473 40.947 39.526 40.424 26.731 18.413 12.313 11.443 24.924 15.183  5.37   5.37 ]
 [17.452 11.269 11.157 18.58  14.865 14.22  19.291 27.857 24.137 23.876 27.414 34.719]
 [33.499 25.516 17.296 10.676 31.546 25.169 21.69  22.471 38.92  34.094 31.58  32.957]
 [54.199 50.196 47.752 46.068 70.186 71.422 73.165 75.7   79.233 80.272 81.654 84.942]
 [58.144 51.819 46.049 40.149 70.084 68.465 67.669 67.738 79.021 77.59  76.685 77.709]
 [65.216 58.574 51.302 42.861 73.174 69.254 65.978 63.024 81.119 77.539 74.276 72.646]
 [74.917 69.19  61.937 53.103 79.392 73.978 68.762 62.896 85.73  80.532 75.198 70.904]
[... 104 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > b.py <<'E'
from ld import *
np.set_printoptions(linewidth=200,precision=3,suppress=True)
m=load(); f=m['f'].ravel(); S={'EC':m['Spectra_Electrode_EC'].ravel(),'EO':m['Spectra_Electrode_EO'].ravel()}
MI=m['MI_Summary'].ravel(); N=[str(x[0]) for x in m['MI_Summary_Names'].ravel()]
np.seterr(all='ignore')
n=196
for k,name in enumerate(N):
    st=name[-2:]; ep=1 if 'During' in name or 'Stim_Stim' in name else 2
    for p in range(3):
        s=S[st][p].astype(float)[:,:n]; T=MI[k].ravel()[p].astype(float).T
        c=np.concatenate([np.zeros((s.shape[0],1)+s.shape[2:]),np.cumsum(s,1)],1)
        best=[]
        for i in range(0,n-1):
            for j in range(i+1,min(n,i+80)+1):
                a=(c[:,j,:,0]-c[:,i,:,0]); b=(c[:,j,:,ep]-c[:,i,:,ep]); mi=(b-a)/(b+a)
                best.append((np.nanmax(abs(mi-T)),i,j))
        best.sort(); print(name,'P',p,[(f'{e:.1e}',round(f[i],1),round(f[j-1],1)) for e,i,j in best[:2]])
# mean-spectrum peaks
def pk(y,lo=4,hi=10):
    ix=[i for i in range(1,n-1) if y[i]>=y[i-1] and y[i]>y[i+1] and lo<=f[i]<=hi]
    return sorted([(round(float(y[i]),1),round(float(f[i]),1)) for i in ix],reverse=True)[:4]
for p in range(3):
    b=[np.where((S[x][p]==0).all(1)[:,None],np.nan,S[x][p]) for x in('EC','EO')]
    for nm,i in (('EC',0),('EO',1)):
        print(p,nm,'before',pk(np.nanmean(b[i][...,0],(0,2))),'during',pk(np.nanmean(b[i][...,1],(0,2)),4,20),'after',pk(np.nanmean(b[i][...,2],(0,2)),4,20))
    print(p,'both pooled',pk(np.nanmean(np.concatenate([b[0][...,0],b[1][...,0]]),(0,2))),'mean of states',pk((np.nanmean(b[0][...,0],(0,2))+np.nanmean(b[1][...,0],(0,2)))/2))
E
$TMPDIR/v/bin/python b.py
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > c.py <<'E'
from ld import *
np.set_printoptions(linewidth=200,precision=4,suppress=True)
m=load()
N=m['NetworkModel'][0,0]; T=N['TimeSeries']; Sp=N['Spectra'][0,0]; f=Sp['f'].ravel()
print(np.diff(T[:,0])[:3],np.diff(T[:,0]).std(),T[0],T[-1],f[:3],len(f))
for i,n in ((3,'EC'),(2,'EO'),(1,'Task')):
    for w in((0,5),(5,10),(10,15),(5,7.5),(7.5,10),(10,12.5),(12.5,15.3)):
        q=T[(T[:,0]>=w[0])&(T[:,0]<w[1]),i]; print(n,w,len(q),q.mean().round(4),q.std().round(4))
for i,n in ((2,'EC'),(1,'EO'),(0,'Task')):
    for e in Sp.dtype.names[:3]:
        y=Sp[e][:,i]; k=[j for j in range(1,400) if y[j]>y[j-1] and y[j]>=y[j+1]]; k.sort(key=lambda j:-y[j])
        print(n,e,'y0',y[:3].round(2),[(round(f[j],2),round(y[j],3)) for j in k[:6]],'10Hz',y[np.argmin(abs(f-10))].round(4))
# relation spectra to series
for w0 in (0,5,5.12,10,10.24):
    pass
from scipy import signal
for seg,e in ((slice(0,5120),'BeforeStimulation'),(slice(5120,10240),'DuringStimulation'),(slice(10240,15360),'AfterStimulation')):
    for i,c in((3,2),(2,1),(1,0)):
        x=T[seg,i]; P=abs(np.fft.rfft(x))**2; P2=abs(np.fft.rfft(x-x.mean()))**2; y=Sp[e][:,c]
        print(e,c,'corr',np.corrcoef(P[:len(y)],y)[0,1].round(4),'ratio@max',(y[5:200]/P[5:200])[np.argsort(-P[5:200])[:3]])
s=m['SummationModel'][0,0]; ts=s['Timeseries'][0,0]; t=ts['t'].ravel(); print('t',t[:3],t[-1])
for st in ('EyesClosed','EyesOpen','Task'):
    b=ts['BeforeStimulation'][0,0][st].ravel(); d=ts['DuringStimulation'][0,0][st].ravel()
    fr=np.fft.rfftfreq(len(b),t[1]-t[0]); B=abs(np.fft.rfft(b))**2; D=abs(np.fft.rfft(d))**2
    g=lambda P,x:P[np.argmin(abs(fr-x))]
    print(st,'amp',b.max(),'pk',fr[np.argmax(B)],'7Hz',g(B,7),g(D,7),'rel',(g(D,7)/g(B,7)-1),'10Hz',g(B,10),g(D,10),'10/7',g(D,10)/g(D,7),'add7',g(D,7)-g(B,7),'add10',g(D,10)-g(B,10),'below thr changed',(abs(d-b)[b+0<0]>1e-9).mean())
P=s['Parametrization'][0,0]
for k in P.dtype.names: print(k); print(P[k][np.ix_([0,1,3,9,19,49,99],[0,9,19,49,99])])
E
$TMPDIR/v/bin/python c.py
```

```
MI_EndogenousFrequency_During_EC P 0 [('1.4e-01', np.float64(5.2), np.float64(9.9)), ('1.4e-01', np.float64(5.4), np.float64(9.8))]
MI_EndogenousFrequency_During_EC P 1 [('2.2e-01', np.float64(1.8), np.float64(9.7)), ('2.2e-01', np.float64(1.8), np.float64(9.6))]
MI_EndogenousFrequency_During_EC P 2 [('5.6e-02', np.float64(3.2), np.float64(6.3)), ('6.0e-02', np.float64(3.6), np.float64(6.0))]
MI_EndogenousFrequency_During_EO P 0 [('1.2e-01', np.float64(5.6), np.float64(9.8)), ('1.2e-01', np.float64(5.6), np.float64(9.9))]
MI_EndogenousFrequency_During_EO P 1 [('1.8e-01', np.float64(3.2), np.float64(11.1)), ('1.8e-01', np.float64(3.3), np.float64(10.9))]
MI_EndogenousFrequency_During_EO P 2 [('5.0e-02', np.float64(3.4), np.float64(6.0)), ('5.1e-02', np.float64(3.4), np.float64(6.1))]
MI_Stim_Stim_EC P 0 [('2.0e-07', np.float64(9.1), np.float64(10.9)), ('1.3e-02', np.float64(9.1), np.float64(11.0))]
MI_Stim_Stim_EC P 1 [('2.7e-01', np.float64(8.4), np.float64(9.6)), ('2.7e-01', np.float64(8.3), np.float64(9.7))]
MI_Stim_Stim_EC P 2 [('1.4e-07', np.float64(9.1), np.float64(10.9)), ('1.4e-02', np.float64(9.1), np.float64(11.0))]
MI_Stim_Stim_EO P 0 [('1.4e-07', np.float64(9.1), np.float64(10.9)), ('1.2e-02', np.float64(9.1), np.float64(11.0))]
MI_Stim_Stim_EO P 1 [('1.1e-01', np.float64(8.9), np.float64(11.9)), ('1.1e-01', np.float64(8.9), np.float64(12.0))]
MI_Stim_Stim_EO P 2 [('1.4e-07', np.float64(9.1), np.float64(10.9)), ('9.4e-03', np.float64(9.1), np.float64(11.0))]
MI_EndogenousFrequency_After_EC P 0 [('1.1e-01', np.float64(5.4), np.float64(9.5)), ('1.1e-01', np.float64(5.5), np.float64(9.5))]
MI_EndogenousFrequency_After_EC P 1 [('2.0e-01', np.float64(2.1), np.float64(8.9)), ('2.0e-01', np.float64(2.1), np.float64(9.0))]
MI_EndogenousFrequency_After_EC P 2 [('5.0e-02', np.float64(3.4), np.float64(6.4)), ('5.0e-02', np.float64(3.3), np.float64(6.5))]
MI_EndogenousFrequency_After_EO P 0 [('1.3e-01', np.float64(6.2), np.float64(9.4)), ('1.3e-01', np.float64(6.3), 
[... 18 more lines not kept]
```

```
[0.001 0.001 0.001] 6.150864310628249e-16 [ 0.      0.3969 -0.1837 -0.3064] [15.359   0.4053 -0.1645 -0.3337] [0.     0.1954 0.3908] 2560
EC (0, 5) 5000 -0.5141 0.2981
EC (5, 10) 5000 -0.5074 0.2952
EC (10, 15) 5000 -0.5149 0.2986
EC (5, 7.5) 2500 -0.5104 0.2927
EC (7.5, 10) 2500 -0.5043 0.2976
EC (10, 12.5) 2500 -0.513 0.3008
EC (12.5, 15.3) 2800 -0.5122 0.2985
EO (0, 5) 5000 -0.2215 0.0738
EO (5, 10) 5000 -0.1797 0.3092
EO (10, 15) 5000 -0.1038 0.3373
EO (5, 7.5) 2500 -0.212 0.242
EO (7.5, 10) 2500 -0.1474 0.3613
EO (10, 12.5) 2500 -0.1358 0.3106
EO (12.5, 15.3) 2800 -0.0673 0.3644
Task (0, 5) 5000 -0.1281 0.0123
Task (5, 10) 5000 0.0399 0.2569
Task (10, 15) 5000 0.1943 0.2308
Task (5, 7.5) 2500 -0.0574 0.1784
Task (7.5, 10) 2500 0.1372 0.285
[... 49 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > d.py <<'E'
from ld import *
np.set_printoptions(linewidth=220,precision=3,suppress=True)
np.seterr(all='ignore')
m=load(); f=m['f'].ravel(); n=196
S={'EC':m['Spectra_Electrode_EC'].ravel(),'EO':m['Spectra_Electrode_EO'].ravel()}
MI=m['MI_Summary'].ravel(); N=[str(x[0]) for x in m['MI_Summary_Names'].ravel()]
def mis(s,ep,i,j): 
    a=s[:,i:j,:,0].astype(float).mean(1); b=s[:,i:j,:,ep].astype(float).mean(1); return (b-a)/(b+a)
i,j=np.argmin(abs(f-9.1)),np.argmin(abs(f-10.9))+1
print('P005 stim, element matching anywhere')
for k,st,ep in((2,'EC',1),(3,'EO',1),(6,'EC',2),(7,'EO',2)):
    M=mis(S[st][1],ep,i,j); T=MI[k].ravel()[1].astype(float).T
    print(N[k],'own mean',np.nanmean(M),'dep mean',np.nanmean(T))
    where={}
    for (a,b),v in np.ndenumerate(T):
        if np.isnan(v): continue
        q=np.argwhere(abs(M-v)<1e-5); where[(a,b)]=[tuple(map(int,x)) for x in q]
    print(' matched',sum(len(v)>0 for v in where.values()),'of',len(where)); print(' ',list(where.items())[:18]); print('  nan dep',np.argwhere(np.isnan(T)).tolist())
print('endogenous elementwise bands')
def bands(p,st,k,ep,perm=None):
    s=S[st][p][:,:n].astype(float); T=MI[k].ravel()[p].astype(float).T
    c=np.concatenate([np.zeros((s.shape[0],1)+s.shape[2:]),np.cumsum(s,1)],1); out={}
    for w in range(25,34):
        A=c[:,w:]-c[:,:-w]; mi=(A[...,ep]-A[...,0])/(A[...,ep]+A[...,0])
        e=abs(mi-T[:,None,:]); 
        out[w]=(np.nanmin(np.where(np.isnan(e),9,e),1)<2e-6).sum()
    w=max(out,key=out.get); A=c[:,w:]-c[:,:-w]; mi=(A[...,ep]-A[...,0])/(A[...,ep]+A[...,0]); e=np.where(np.isnan(mi),9,abs(mi-T[:,None,:]))
    cen=np.where(e.min(1)<2e-6,f[e.argmin(1)]+(w-1)*.05,np.nan)
    return out,w,cen
for p in (0,2):
    for k,st,ep in((0,'EC',1),(1,'EO',1),(4,'EC',2),(5,'EO',2)):
        o,w,c=bands(p,st,k,ep); print(p,N[k],o,'best width bins',w); print(c)
E
$TMPDIR/v/bin/python d.py
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > e.py <<'E'
from ld import *
from scipy import signal
m=load(); N=m['NetworkModel'][0,0]; T=N['TimeSeries']; Sp=N['Spectra'][0,0]; f=Sp['f'].ravel()
for (a,b),e in (((0,5120),'BeforeStimulation'),((5120,10240),'DuringStimulation'),((10240,15360),'AfterStimulation')):
    for i,c,n in((3,2,'EC'),(2,1,'EO'),(1,0,'Task')):
        y=Sp[e][:400,c]; r=[]
        for nm,w in (('box',np.ones(b-a)),('hann',np.hanning(b-a)),('hamm',np.hamming(b-a))):
            for nq in range(1,4):
              x=T[a:b,nq]; P=abs(np.fft.rfft((x-x.mean())*w))[:400]**2; r.append((round(np.corrcoef(P,y)[0,1],4),nm,nq,round(f[P.argmax()],2),round(y.max()/P.max(),4)))
        r.sort(reverse=True); print(n,e,'dep peak',round(f[y.argmax()],2),r[:3])
E
$TMPDIR/v/bin/python e.py
```

```
P005 stim, element matching anywhere
MI_Stim_Stim_EC own mean -0.03255930498521355 dep mean -0.030786328830955816
 matched 131 of 140
  [((0, 0), [(0, 0)]), ((0, 1), [(0, 1)]), ((0, 2), [(0, 2)]), ((0, 3), []), ((0, 4), [(0, 4)]), ((0, 5), [(0, 5)]), ((0, 6), [(0, 6)]), ((0, 7), [(0, 7)]), ((0, 8), [(0, 8)]), ((0, 9), [(0, 9)]), ((0, 10), [(0, 10)]), ((0, 11), [(0, 11)]), ((0, 12), [(0, 12)]), ((0, 13), [(0, 13)]), ((0, 14), [(0, 14)]), ((0, 15), [(0, 15)]), ((1, 0), [(1, 0)]), ((1, 1), [(1, 1)])]
  nan dep [[7, 9], [7, 13], [8, 9], [8, 13]]
MI_Stim_Stim_EO own mean -0.018907815174284904 dep mean -0.022603342060803347
 matched 116 of 124
  [((0, 0), [(0, 0)]), ((0, 1), [(0, 1)]), ((0, 2), [(0, 2)]), ((0, 3), []), ((0, 4), [(0, 4)]), ((0, 5), [(0, 5)]), ((0, 6), [(0, 6)]), ((0, 7), [(0, 7)]), ((0, 8), [(0, 8)]), ((0, 9), [(0, 9)]), ((0, 10), [(0, 10)]), ((0, 11), [(0, 11)]), ((0, 12), [(0, 12)]), ((0, 13), [(0, 13)]), ((0, 14), [(0, 14)]), ((0, 15), [(0, 15)]), ((1, 0), [(1, 0)]), ((1, 1), [(1, 1)])]
  nan dep [[6, 9], [6, 13], [7, 9], [7, 13]]
MI_StimulationFrequency_After_EC own mean -0.04876601812857789 dep mean -0.04788601336656159
 matched 131 of 140
  [((0, 0), [(0, 0)]), ((0, 1), [(0, 1)]), ((0, 2), [(0, 2)]), ((0, 3), []), ((0, 4), [(0, 4)]), ((0, 5), [(0, 5)]), ((0, 6), [(0, 6)]), ((0, 7), [(0, 7)]), ((0, 8), [(0, 8)]), ((0, 9), [(0, 9)]), ((0, 10), [(0, 10)]), ((0, 11), [(0, 11)]), ((0, 12), [(0, 12)]), ((0, 13), [(0, 13)]), ((0, 14), [(0, 14)]), ((0, 15), [(0, 15)]), ((1, 0), [(1, 0)]), ((1, 1), [(1, 1)])]
  nan dep [[7, 9], [7, 13], [8, 9], [8, 13]]
MI_StimulationFrequency_After_EO own mean 0.013938364515627175 dep mean 0.010244448176367328
 matched 116 of 124
  [((0, 0), [(0, 0)]), ((0, 1), [(0, 1)]), ((0, 2), [(0, 2)]), ((0, 3), []), ((0, 4), [(0, 4)]), ((0, 5), [(0, 5)]), ((0, 6), [(0, 6)]), ((0, 7), [(0, 7)]), ((0, 8), [(0, 8)]), ((0, 9), [(0, 9)]), ((0, 10), [(0, 10)]), ((0, 11), [(0, 11)]), ((0, 12), [(0, 12)]), ((0, 13), [(0, 13)]), ((0, 14), [(0, 
[... 107 more lines not kept]
```

```
EC BeforeStimulation dep peak 5.08 [(np.float64(0.9039), 'box', 3, np.float64(5.08), np.float64(0.0013)), (np.float64(0.884), 'hann', 3, np.float64(5.08), np.float64(0.0037)), (np.float64(0.8807), 'hamm', 3, np.float64(5.08), np.float64(0.0033))]
EO BeforeStimulation dep peak 6.84 [(np.float64(0.9583), 'box', 2, np.float64(6.84), np.float64(0.0041)), (np.float64(0.9576), 'hamm', 2, np.float64(6.84), np.float64(0.013)), (np.float64(0.9423), 'hann', 2, np.float64(6.84), np.float64(0.015))]
Task BeforeStimulation dep peak 5.47 [(np.float64(0.9484), 'box', 1, np.float64(5.47), np.float64(0.1432)), (np.float64(0.6534), 'hamm', 1, np.float64(5.47), np.float64(0.5567)), (np.float64(0.5786), 'hann', 1, np.float64(5.47), np.float64(0.6547))]
EC DuringStimulation dep peak 5.28 [(np.float64(0.8947), 'box', 3, np.float64(5.28), np.float64(0.0014)), (np.float64(0.828), 'hamm', 3, np.float64(5.47), np.float64(0.0042)), (np.float64(0.8124), 'hann', 3, np.float64(5.47), np.float64(0.0042))]
EO DuringStimulation dep peak 6.64 [(np.float64(0.9003), 'hamm', 2, np.float64(6.64), np.float64(0.0045)), (np.float64(0.8974), 'hann', 2, np.float64(6.64), np.float64(0.0051)), (np.float64(0.8831), 'box', 2, np.float64(6.64), np.float64(0.0015))]
Task DuringStimulation dep peak 9.97 [(np.float64(0.9277), 'box', 1, np.float64(9.97), np.float64(0.0017)), (np.float64(0.8837), 'hamm', 1, np.float64(9.97), np.float64(0.0038)), (np.float64(0.8806), 'hann', 1, np.float64(9.97), np.float64(0.0042))]
EC AfterStimulation dep peak 5.28 [(np.float64(0.9412), 'box', 3, np.float64(5.28), np.float64(0.0015)), (np.float64(0.8042), 'hamm', 3, np.float64(5.08), np.float64(0.004)), (np.float64(0.7678), 'hann', 3, np.float64(5.08), np.float64(0.004))]
EO AfterStimulation dep peak 6.64 [(np.float64(0.8811), 'hann', 2, np.float64(6.64), np.float64(0.004)), (np.float64(0.8811), 'hamm', 2, np.float64(6.64), np.float64(0.0034)), (np.float64(0.8803), 'box', 2, np.float64(6.64), np.float64(0.0011))]
Task AfterStimulation
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > g.py <<'E'
from ld import *
np.set_printoptions(linewidth=220,precision=3,suppress=True)
np.seterr(all='ignore')
m=load(); f=m['f'].ravel(); n=196
S={x:[np.where((s==0).all(1)[:,None],np.nan,s.astype(float)) for s in m['Spectra_Electrode_'+x].ravel()] for x in('EC','EO')}
MI=m['MI_Summary'].ravel()
KS=[(0,'EC',1),(1,'EO',1),(4,'EC',2),(5,'EO',2)]; KT=[(2,'EC',1),(3,'EO',1),(6,'EC',2),(7,'EO',2)]
def pk(y,lo=4,hi=10):
    ix=[i for i in range(1,n-1) if y[i]>y[i-1] and y[i]>=y[i+1] and lo-1e-9<=f[i]<=hi+1e-9]
    return round(float(f[max(ix,key=lambda i:y[i])]),1) if ix else np.nan
for p in range(3):
    ne=S['EC'][p].shape[2]
    for e in range(ne):
        best=[]
        for i in range(0,n-20):
            for w in range(15,45):
                if i+w>n: continue
                er=0
                for k,st,ep in KS:
                    s=S[st][p][:,i:i+w,e]; a=s[...,0].mean(1); b=s[...,ep].mean(1); er=max(er,np.nanmax(abs((b-a)/(b+a)-MI[k].ravel()[p].astype(float)[e])))
                best.append((er,round(f[i],1),round(f[i+w-1],1)))
        best.sort(); er,a,b=best[0]
        Bc=np.nanmean(S['EC'][p][:,:n,e,0],0); Bo=np.nanmean(S['EO'][p][:,:n,e,0],0); al=np.nanmean(np.concatenate([S['EC'][p][:,:n,e,0],S['EO'][p][:,:n,e,0]]),0)
        a3=np.nanmean(np.concatenate([S['EC'][p][:,:n,e],S['EO'][p][:,:n,e]]),(0,2))
        st=[max(np.nanmax(abs((lambda A,B:(B-A)/(B+A))(S[s][p][:,86:105,e,0].mean(1),S[s][p][:,86:105,e,ep].mean(1))-MI[k].ravel()[p].astype(float)[e])) for k,s,ep in KT)]
        print(p,e,'err %.0e'%er,a,b,'centre',round((a+b)/2,2),'| peaks EC',pk(Bc),'EO',pk(Bo),'both',pk(al),'all ep',pk(a3),'| stim err %.0e'%st[0])
print('P005 duplicate electrodes?')
for st in('EC','EO'):
    for p in range(3):
        s=S[st][p]
        for a in range(s.shape[2]):
            for b in range(a):
                d=abs(s[:,:,a]-s[:,:,b])
                if np.nanmax(d[:3])<1e-3: print(st,p,a,b)
s=S['EC'][1]; print('P005 EC log mean power by elec', np.log10(np.nanmean(s[:,:n],(0,1,3)))); print('EO',np.log10(np.nanmean(S['EO'][1][:,:n],(0,1,3))))
E
time $TMPDIR/v/bin/python g.py
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > r.py <<'E'
from ld import *; from scipy import stats
np.seterr(all='ignore')
m=load(); f=m['f'].ravel(); n=196
S={x:[np.where((s==0).all(1)[:,None],np.nan,s.astype(float)) for s in m['Spectra_Electrode_'+x].ravel()] for x in('EC','EO')}
def pk(y,lo=4,hi=10):
    ix=[i for i in range(1,n-1) if y[i]>y[i-1] and y[i]>=y[i+1] and lo-1e-9<=f[i]<=hi+1e-9]
    return float(f[max(ix,key=lambda i:y[i])])
def mi(p,st,ep,c,h):
    s=S[st][p]; c=np.broadcast_to(c,(s.shape[2],)); out=np.full((s.shape[0],s.shape[2]),np.nan)
    for e in range(s.shape[2]):
        k=abs(f-c[e])<=h+1e-6; a=s[:,k,e,0].mean(1); b=s[:,k,e,ep].mean(1); out[:,e]=(b-a)/(b+a)
    return out
def unit(M,u): return M[~np.isnan(M)] if u=='a' else np.nanmean(M,0 if u=='b' else 1)
shade=[7.8,6.3,5.0]; H={'a':(1.5,1.0),'b':(3,2),'c':(.6,.6)}
def cen(p,o2,st):
    b={x:S[x][p][...,0] for x in S}
    if o2=='a': return pk(np.nanmean(np.concatenate([b['EC'],b['EO']])[:,:n],(0,2)))
    if o2=='b': return pk(np.nanmean(b[st][:,:n],(0,2)))
    if o2=='c': return shade[p]
    if o2=='d': return 7.1
    if o2=='e': return np.array([pk(np.nanmean(np.concatenate([b['EC'],b['EO']])[:,:n,e],0)) for e in range(b['EC'].shape[2])])
P={('0','end',1):(.011,.01,-.0042,.013),('0','stim',1):(.034,.011,.0414,.011),('0','end',2):(.0279,.0117,-.031,.011),('0','stim',2):(-.0017,.01,.030,.01),
('1','end',1):(-.006,.016,.034,.011),('1','end',2):(-.071,.016,.035,.012),('1','stim',1):(-.031,.015,-.023,.010),('1','stim',2):(-.048,.014,.010,.010),
('2','end',1):(.046,.014,.041,.010),('2','stim',1):(.083,.017,.061,.02),('2','stim',2):(.043,.015,-.014,.013),('2','end',2):None}
for (p,b,ep),x in P.items():
    print('==P',p,b,'during' if ep==1 else 'after','paper',x); p=int(p)
    for o2 in (['-'] if b=='stim' else ['a','b','c']+(['d'] if p==0 else [])+['e']):
        for o3 in 'abc':
            for o1 in 'abc':
                v=[unit(mi(p,st,ep,10. if b=='stim' else cen(p,o2,st),H[o3][b=='stim']),o1) for st in('EC','EO')]
                q=[stats.ttest_1samp(w,0).pvalue for w in v]; d=stats.ttest_ind(*v).pvalue
                ok='' if x is None else 'IN' if abs(v[0].mean()-x[0])<=x[1] and abs(v[1].mean()-x[2])<=x[3] else ''
                pr=stats.ttest_rel(*v).pvalue if len(v[0])==len(v[1]) else np.nan
                print(f' O2{o2} O3{o3} O1{o1} EC {v[0].mean():+.4f} p{q[0]:.4f} | EO {v[1].mean():+.4f} p{q[1]:.4f} | diff p{d:.4f} paired {pr:.4f} {ok}')
E
$TMPDIR/v/bin/python r.py
```

```
/tmp/claude-1001/w/g.py:34: RuntimeWarning: All-NaN slice encountered
  if np.nanmax(d[:3])<1e-3: print(st,p,a,b)
0 0 err 2e-07 5.7 8.6 centre 7.15 | peaks EC 7.2 EO 4.1 both 7.4 all ep 8.6 | stim err 2e-07
0 1 err 2e-07 5.6 8.4 centre 7.0 | peaks EC 7.0 EO 4.7 both 7.1 all ep 4.7 | stim err 1e-07
0 2 err 1e-07 5.5 8.3 centre 6.9 | peaks EC 6.9 EO 9.5 both 6.8 all ep 7.3 | stim err 1e-07
0 3 err 1e-07 5.6 8.6 centre 7.1 | peaks EC 7.1 EO 5.1 both 4.5 all ep 4.9 | stim err 1e-07
0 4 err 2e-07 5.6 8.6 centre 7.1 | peaks EC 7.1 EO 7.7 both 7.3 all ep 7.3 | stim err 1e-07
0 5 err 1e-07 5.2 8.1 centre 6.65 | peaks EC 6.7 EO 4.5 both 6.8 all ep 7.5 | stim err 1e-07
0 6 err 1e-07 5.6 8.4 centre 7.0 | peaks EC 7.0 EO 4.7 both 7.0 all ep 7.2 | stim err 2e-07
0 7 err 1e-07 5.6 8.4 centre 7.0 | peaks EC 7.0 EO 4.0 both 7.0 all ep 8.1 | stim err 1e-07
0 8 err 1e-07 7.1 9.9 centre 8.5 | peaks EC 8.5 EO 6.4 both 8.4 all ep 8.3 | stim err 1e-07
0 9 err 1e-07 7.2 10.1 centre 8.65 | peaks EC 8.7 EO 6.3 both 8.6 all ep 8.6 | stim err 1e-07
0 10 err 2e-07 5.6 8.6 centre 7.1 | peaks EC 7.1 EO 7.9 both 7.4 all ep 8.4 | stim err 1e-07
0 11 err 1e-07 7.2 10.1 centre 8.65 | peaks EC 8.7 EO 4.7 both 8.6 all ep 8.7 | stim err 1e-07
1 0 err 2e-07 3.6 6.5 centre 5.05 | peaks EC 5.1 EO 4.9 both 5.0 all ep 5.5 | stim err 1e-07
1 1 err 2e-07 3.6 6.5 centre 5.05 | peaks EC 5.1 EO 6.3 both 6.3 all ep 6.2 | stim err 1e-07
1 2 err 2e-07 4.9 7.8 centre 6.35 | peaks EC 6.3 EO 6.0 both 6.2 all ep 6.3 | stim err 1e-07
1 3 err 2e-01 7.3 9.6 centre 8.45 | peaks EC 4.6 EO 5.9 both 4.5 all ep 6.4 | stim err 4e-01
1 4 err 2e-07 3.6 6.5 centre 5.05 | peaks EC 5.1 EO 5.8 both 5.1 all ep 5.6 | stim err 1e-07
1 5 err 2e-07 3.9 6.8 centre 5.35 | peaks EC 5.3 EO 6.3 both 6.2 all ep 5.3 | stim err 1e-07
[... 28 more lines not kept]
```

```
==P 0 end during paper (0.011, 0.01, -0.0042, 0.013)
 O2a O3a O1a EC +0.0118 p0.2289 | EO -0.0083 p0.5324 | diff p0.2237 paired 0.1342 IN
 O2a O3a O1b EC +0.0106 p0.3514 | EO -0.0115 p0.7171 | diff p0.5069 paired 0.3577 IN
 O2a O3a O1c EC +0.0140 p0.4911 | EO -0.0086 p0.7019 | diff p0.4509 paired 0.3410 IN
 O2a O3b O1a EC +0.0283 p0.0012 | EO +0.0118 p0.2847 | diff p0.2376 paired 0.1235 
 O2a O3b O1b EC +0.0271 p0.0328 | EO +0.0092 p0.7195 | diff p0.5197 paired 0.2935 
 O2a O3b O1c EC +0.0303 p0.1029 | EO +0.0123 p0.5051 | diff p0.4741 paired 0.3602 
 O2a O3c O1a EC +0.0018 p0.8747 | EO -0.0203 p0.1892 | diff p0.2485 paired 0.1792 
 O2a O3c O1b EC +0.0007 p0.9474 | EO -0.0236 p0.4864 | diff p0.4880 paired 0.3557 
 O2a O3c O1c EC +0.0046 p0.8511 | EO -0.0203 p0.4609 | diff p0.4947 paired 0.4272 
 O2b O3a O1a EC +0.0136 p0.1540 | EO +0.0268 p0.0158 | diff p0.3652 paired 0.2788 
 O2b O3a O1b EC +0.0123 p0.3538 | EO +0.0246 p0.2593 | diff p0.6166 paired 0.3623 
 O2b O3a O1c EC +0.0160 p0.3513 | EO +0.0276 p0.1266 | diff p0.6284 paired 0.5927 
 O2b O3b O1a EC +0.0208 p0.0217 | EO +0.0064 p0.5420 | diff p0.2955 paired 0.1687 IN
 O2b O3b O1b EC +0.0194 p0.1384 | EO +0.0040 p0.8665 | diff p0.5610 paired 0.3056 IN
 O2b O3b O1c EC +0.0229 p0.2111 | EO +0.0067 p0.6775 | diff p0.4970 paired 0.3764 
 O2b O3c O1a EC +0.0105 p0.3140 | EO +0.0346 p0.0096 | diff p0.1518 paired 0.1274 
 O2b O3c O1b EC +0.0092 p0.4767 | EO +0.0320 p0.2207 | diff p0.4190 paired 0.2436 
 O2b O3c O1c EC +0.0124 p0.4422 | EO +0.0349 p0.0611 | diff p0.3410 paired 0.3193 
 O2c O3a O1a EC +0.0078 p0.4149 | EO -0.0064 p0.6225 | diff p0.3787 paired 0.2887 IN
[... 281 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; date -u; python3 -I - <<'E'
import re
s=open('jats.xml',encoding='utf8').read()
i=s.find('obeyed the dimensionless equations'); t=s[i:i+7000]
print('msqrt' in t, re.findall(r'<mml:msqrt>.*?</mml:msqrt>',t)[:3]); 
for m in re.finditer(r'f</mml:mi>.{0,1200}35.{0,600}',t): print(re.sub('<[^>]+>','',m.group(0))[:200])
E
cat > sim.py <<'E'
import numpy as np,time,sys
def sim(N=100,seeds=4,g1=-.5,g2=.85,I=(0,.27,.5),pulse='step',dense=False,T=15360,rng=None,stim=True,sqrt=True,D=.01,dt=1.,S=.2,burn=3000,hs=(-.5,-.3,.15),weff=1.):
    rng=rng or np.random.default_rng(0); te,ti,a=10.,6.6,-1.5
    I=np.repeat(np.array(I,float),seeds)[:,None]; B=len(I)
    if dense: W=[None]*6
    else: W=[(rng.random((N,N))<.8).astype(float)/(.8*N) for _ in range(6)]
    app=lambda k,x: np.broadcast_to(x.mean(1,keepdims=True)/.8,x.shape) if dense else x@W[k].T
    f=lambda v,h:1/(1+np.exp(np.clip(-35*(v-h),-500,500)))
    n1,n2=int(65/dt),int(290/dt); tot=int((T+burn)/dt); L=n2+1
    buf=np.zeros((L,B,N)); Ve=rng.normal(-.2,.05,(B,N)); Vi=rng.normal(-.2,.05,(B,N)); buf[:]=Ve
    amp=np.sqrt(2*D) if sqrt else 2*D; out=np.zeros((T,B)); per=int(100/dt); sq=np.sqrt(dt); b0=int(burn/dt); on,off=b0+int(5120/dt),b0+int(10240/dt); every=int(round(1/dt)); 
    for k in range(tot):
        s=0.
        if stim and on<=k<off:
            r=(k-on)%per
            if pulse=='step': s=S if r==0 else -S if r==1 else 0.     # one step each
            elif pulse=='mono': s=S if r==0 else 0.
            elif pulse=='fine': s=S if r<2 else -S if r<4 else 0.      # dt=.1: 2 steps each
            elif isinstance(pulse,(int,float)): s=S if r<pulse else -S if r<2*pulse else 0.
        v1,v2=buf[(k-n1)%L],buf[(k-n2)%L]
        fe,fi=f(Ve,hs[0]),f(Vi,hs[0])
        dVe=a*Ve+app(0,fe)-app(1,fi)+(g1*app(2,f(v1,hs[1])) if g1 else 0)+(g2*app(3,f(v2,hs[2])) if g2 else 0)-.23+I+s
        dVi=a*Vi+app(4,fe)-app(5,fi)+s
        Ve=Ve+dt/te*dVe+sq/te*amp*rng.standard_normal((B,N)); Vi=Vi+dt/ti*dVi+sq/ti*amp*rng.standard_normal((B,N))
        buf[(k+1)%L]=Ve   # value at time k+1
        j=k-b0
        if j>=0 and j%every==0: out[j//every]=(Ve+Vi).mean(1)
    return out.reshape(T,-1,seeds)
def spec(x,a,b): 
    y=x[a:b]; y=y-y.mean(0); return np.fft.rfftfreq(b-a,.001),abs(np.fft.rfft(y,axis=0))**2/len(y)
def report(o,tag,names=('0.00','0.27','0.50')):
    for c,nm in enumerate(names):
        r=[]
        for a,b in((0,5120),(5120,10240),(10240,15360)):
            f,P=spec(o[:,c],a,b); P=P.mean(1); k=(f>4)&(f<15); k10=abs(f-10)<.15; j=np.where(k)[0][P[k].argmax()]; r.append(f'pk {f[j]:.2f}Hz {P[j]:.3g} P10 {P[k10].max():.3g} sd {o[a:b,c].std(0).mean():.3f}')
        print(tag,nm,' | '.join(r),flush=True)
if __name__=='__main__':
    t=time.time()
    for kw in (dict(),dict(sqrt=False),dict(dense=True),dict(pulse='mono')): report(sim(**kw),str(kw)); print(time.time()-t)
E
timeout 300 $TMPDIR/v/bin/python sim.py;
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > r2.py <<'E'
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): exec(open('r.py').read())
def mi2(p,st,ep,c,h,strict,skip=None):
    s=S[st][p]; c=np.broadcast_to(c,(s.shape[2],)); out=np.full((s.shape[0],s.shape[2]),np.nan)
    for e in range(s.shape[2]):
        if e==skip: continue
        k=abs(f-c[e])<h-1e-6 if strict else abs(f-c[e])<=h+1e-6
        a=s[:,k,e,0].mean(1); b=s[:,k,e,ep].mean(1); out[:,e]=(b-a)/(b+a)
    return out
ecp=lambda p:np.array([pk(np.nanmean(S['EC'][p][:,:n,e,0],0)) for e in range(S['EC'][p].shape[2])])
print([ (np.median(ecp(p)),ecp(p)) for p in range(3)])
for (p,b,ep),x in P.items():
    p=int(p); print('==P',p,b,ep,x)
    for nm,c in (('main',10. if b=='stim' else cen(p,'a','EC')),('elecEC',10. if b=='stim' else ecp(p))):
        if b=='stim' and nm!='main': continue
        for strict in (0,1):
          for skip in ((None,3) if p==1 else (None,)):
            v=[unit(mi2(p,st,ep,c,1. if b=='stim' else 1.5,strict,skip),'a') for st in('EC','EO')]
            q=[stats.ttest_1samp(w,0).pvalue for w in v]; d=stats.ttest_ind(*v).pvalue
            print(f' {nm} strict{strict} skip{skip} EC {v[0].mean():+.4f} sem {stats.sem(v[0]):.4f} p{q[0]:.4f} | EO {v[1].mean():+.4f} sem {stats.sem(v[1]):.4f} p{q[1]:.4f} | diff p{d:.4f}')
print('PEAK SHIFT P001')
def pkr(y,lo,hi):
    ix=[i for i in range(1,n-1) if y[i]>y[i-1] and y[i]>=y[i+1] and lo-1e-9<=f[i]<=hi+1e-9]
    return float(f[max(ix,key=lambda i:y[i])]) if ix else np.nan
for rg in ((5.6,11),(4,20)):
    for u in 'abc':
        R={}
        for st in('EC','EO'):
            s=S[st][0][:,:n]
            for ep in range(3):
                Y=s[...,ep]
                if u=='a': Z=[Y[i,:,e] for i in range(14) for e in range(12) if not np.isnan(Y[i,0,e])]
                elif u=='b': Z=list(np.nanmean(Y,0).T)
                else: Z=list(np.nanmean(Y,2))
                R[st,ep]=np.array([pkr(z,*rg) for z in Z])
        for st in('EC','EO'):
            print(rg,u,st,'med',[np.nanmedian(R[st,e]) for e in range(3)],'nan',[int(np.isnan(R[st,e]).sum()) for e in range(3)],'p dur %.4f aft %.4f'%tuple(stats.ranksums(R[st,e][~np.isnan(R[st,e])],R[st,0][~np.isnan(R[st,0])]).pvalue for e in(1,2)))
    print('avg task before pk',pkr(np.nanmean(S['EO'][0][:,:n,:,0],(0,2)),*rg))
print('S5')
D=[d.astype(float) for d in m['ElectrodeDistance'].ravel()]
d0=D[0][:14],D[0][14:]; d1=D[1][[0,1,2,5,6,9,10,13,14]],D[1][[3,4,7,8,11,12,15,16]]; q=D[2][~np.isnan(D[2][:,0])]; d2=q[[0,1,4,5,8,9,12,13,16,17]],q[[2,3,6,7,10,11,14,15,18,19]]
DD=[d0,d1,d2]
for h in(1.,2.,.6):
  for strict in(0,1):
    for pool in('both','EC'):
        x=[];y=[]
        for p in range(3):
            for k,st in enumerate(('EC','EO') if pool=='both' else('EC',)):
                M=mi2(p,st,1,10.,h,strict); g=~np.isnan(M); x+=list(DD[p][k][g]); y+=list(M[g]); assert DD[p][k][~g].max()<6 and DD[p][k][g].min()>6
        x,y=np.array(x),np.array(y); a,b=y[x<20],y[x>20]
        print(h,strict,pool,len(a),f'{a.mean():+.4f} p{stats.ttest_1samp(a,0).pvalue:.2e}',len(b),f'{b.mean():+.4f} p{stats.ttest_1samp(b,0).pvalue:.4f}','diff %.2e'%stats.ttest_ind(a,b).pvalue,x.min())
E
$TMPDIR/v/bin/python r2.py
```

```
Sun Dec 27 03:16:47 UTC 2026
True ['<mml:msqrt><mml:mrow><mml:mn>2</mml:mn><mml:mi>D</mml:mi></mml:mrow></mml:msqrt>', '<mml:msqrt><mml:mrow><mml:mn>2</mml:mn><mml:mi>D</mml:mi></mml:mrow></mml:msqrt>']
f[V]=(1+exp[−35(V−h)])−1
{} 0.00 pk 7.81Hz 0.000661 P10 0.000151 sd 0.006 | pk 8.79Hz 0.00057 P10 0.000568 sd 0.008 | pk 4.69Hz 0.000988 P10 0.00024 sd 0.006
{} 0.27 pk 7.03Hz 13.4 P10 0.0027 sd 0.078 | pk 7.03Hz 13.6 P10 0.000967 sd 0.079 | pk 7.03Hz 14.2 P10 0.00184 sd 0.078
{} 0.50 pk 6.84Hz 0.000434 P10 0.000253 sd 0.004 | pk 7.03Hz 0.000544 P10 0.000211 sd 0.007 | pk 8.20Hz 0.000369 P10 0.000155 sd 0.004
4.013241529464722
{'sqrt': False} 0.00 pk 13.87Hz 1.14e-05 P10 2.4e-06 sd 0.001 | pk 9.96Hz 0.00016 P10 0.00016 sd 0.007 | pk 4.69Hz 1.44e-05 P10 4.28e-06 sd 0.001
{'sqrt': False} 0.27 pk 7.03Hz 14.8 P10 0.000902 sd 0.079 | pk 7.03Hz 14.7 P10 0.00114 sd 0.079 | pk 7.03Hz 14.8 P10 0.000707 sd 0.079
{'sqrt': False} 0.50 pk 6.84Hz 7.78e-06 P10 4.81e-06 sd 0.001 | pk 9.96Hz 0.000122 P10 0.000122 sd 0.005 | pk 8.20Hz 7.52e-06 P10 3.37e-06 sd 0.001
8.027348756790161
{'dense': True} 0.00 pk 13.87Hz 0.000394 P10 0.000191 sd 0.005 | pk 6.84Hz 0.000359 P10 0.000268 sd 0.010 | pk 5.86Hz 0.000288 P10 0.000117 sd 0.005
{'dense': True} 0.27 pk 6.25Hz 351 P10 0.127 sd 0.561 | pk 6.25Hz 366 P10 0.132 sd 0.559 | pk 6.25Hz 364 P10 0.262 sd 0.561
{'dense': True} 0.50 pk 7.03Hz 0.00186 P10 0.000124 sd 0.005 | pk 7.42Hz 0.00163 P10 0.000444 sd 0.007 | pk 6.84Hz 0.0024 P10 0.000133 sd 0.005
12.280407667160034
{'pulse': 'mono'} 0.00 pk 7.81Hz 0.000661 P10 0.000151 sd 0.006 | pk 9.96Hz 0.00413 P10 0.00413 sd 0.008 | pk 4.69Hz 0.000988 P10 0.000239 sd 0.006
{'pulse': 'mono'} 0.27 pk 7.03Hz 13.4 P10 0.0027 sd 0.078 | pk 7.03Hz 13 P10 0.0366 sd 0.077 | pk 7.03Hz 14.2 P10 0.00182 sd 0.078
{'pulse': 'mono'} 0.50 pk 6.84Hz 0.000434 P10 0.000253 sd 0.004 | pk 9.96Hz 0.0288 P10 0.0288 sd 0.009 | pk 8.20Hz 0.000366 P10 0.000155 sd 0.004
16.284359455108643
Shell cwd was reset to
```

```
[(np.float64(7.1000000000000005), array([7.2, 7. , 6.9, 7.1, 7.1, 6.7, 7. , 7. , 8.5, 8.7, 7.1, 8.7])), (np.float64(5.6000000000000005), array([5.1, 5.1, 6.3, 4.6, 5.1, 5.3, 5.3, 7.7, 5.9, 6. , 7.9, 8.2, 4.3,
       6.6, 6.3, 5.1])), (np.float64(4.95), array([4.4, 4.9, 4.9, 5.1, 5.1, 5.2, 5. , 5.1, 4.5, 4.6]))]
==P 0 end 1 (0.011, 0.01, -0.0042, 0.013)
 main strict0 skipNone EC +0.0118 sem 0.0098 p0.2289 | EO -0.0083 sem 0.0133 p0.5324 | diff p0.2237
 main strict1 skipNone EC +0.0106 sem 0.0099 p0.2877 | EO -0.0101 sem 0.0135 p0.4557 | diff p0.2184
 elecEC strict0 skipNone EC +0.0126 sem 0.0099 p0.2049 | EO -0.0034 sem 0.0128 p0.7922 | diff p0.3237
 elecEC strict1 skipNone EC +0.0109 sem 0.0101 p0.2815 | EO -0.0043 sem 0.0130 p0.7400 | diff p0.3554
==P 0 stim 1 (0.034, 0.011, 0.0414, 0.011)
 main strict0 skipNone EC +0.0325 sem 0.0111 p0.0038 | EO +0.0396 sem 0.0111 p0.0005 | diff p0.6524
 main strict1 skipNone EC +0.0342 sem 0.0112 p0.0027 | EO +0.0414 sem 0.0113 p0.0003 | diff p0.6503
==P 0 end 2 (0.0279, 0.0117, -0.031, 0.011)
 main strict0 skipNone EC +0.0300 sem 0.0117 p0.0115 | EO -0.0351 sem 0.0115 p0.0027 | diff p0.0001
 main strict1 skipNone EC +0.0309 sem 0.0119 p0.0100 | EO -0.0371 sem 0.0117 p0.0019 | diff p0.0001
 elecEC strict0 skipNone EC +0.0277 sem 0.0116 p0.0183 | EO -0.0307 sem 0.0111 p0.0063 | diff p0.0003
 elecEC strict1 skipNone EC +0.0276 sem 0.0118 p0.0202 | EO -0.0320 sem 0.0113 p0.0051 | diff p0.0003
==P 0 stim 2 (-0.0017, 0.01, 0.03, 0.01)
 main strict0 skipNone EC -0.0011 sem 0.0099 p0.9092 | EO +0.0297 sem 0.0096 p0.0024 | diff p0.0263
 main strict1 skipNone EC -0.0017 sem 0.0099 p0.8674 | EO +0.0304 sem 0.0098 p0.0022 | diff p0.0220
==P 1 end 1 (-0.006, 0.016, 0.034, 0.011)
 main strict0 skipNone EC +0.0018 sem 0.0169 p0.9148 | EO +0.0391 sem 0.0105 p0.0003 | diff p0.0704
[... 71 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; date -u; export OPENBLAS_NUM_THREADS=1
cat > s1.py <<'E'
from sim import *
o=sim(N=60,seeds=1,I=np.arange(-.2,.61,.05),stim=False,T=10240)
o2=sim(N=60,seeds=1,I=np.arange(-.2,.61,.05),stim=False,T=10240,dense=True)
for nm,q in(('sparse',o),('ones',o2)):
    for c,I in enumerate(np.arange(-.2,.61,.05)):
        f,P=spec(q[:,c,0],0,10240); k=(f>2)&(f<20); print(nm,f'I {I:.2f} mean {q[:,c].mean():.3f} sd {q[:,c].std():.4f} pk {f[k][P[k].argmax()]:.2f}')
E
cat > s2.py <<'E'
from sim import *
for N in(50,200): 
    for p in('step',): report(sim(N=N,seeds=8,I=(0,.27,.5),pulse=p),f'N{N} {p}')
for w in (1,5,10,25,50): report(sim(N=60,seeds=4,pulse=w if w>1 else 'step'),f'biphasic width {w} ms')
E
cat > s3.py <<'E'
from sim import *
for p,S in (('mono',.2),('mono',2.),('step',2.),('step',10.),('mono',5.)): report(sim(N=60,seeds=4,pulse=p,S=S),f'{p} S{S}')
for p,S in (('mono',2.),('mono',5.)): report(sim(N=60,seeds=4,pulse=p,S=S,dense=True),f'ones {p} S{S}')
E
cat > s4.py <<'E'
from sim import *
t=time.time(); report(sim(N=50,seeds=3,pulse='fine',dt=.1),'fine dt.1 N50'); print(time.time()-t)
E
for i in 1 2 3 4; do timeout 600 $TMPDIR/v/bin/python s$i.py > s$i.out 2>&1 & done; wait; cat s1.out s2.out s3.out s4.out; date -u
```

```
Sun Dec 27 03:17:35 UTC 2026
sparse I -0.20 mean -1.212 sd 0.0058 pk 7.23
sparse I -0.15 mean -1.178 sd 0.0060 pk 12.11
sparse I -0.10 mean -1.145 sd 0.0059 pk 2.64
sparse I -0.05 mean -1.108 sd 0.0063 pk 7.71
sparse I -0.00 mean -1.060 sd 0.0087 pk 5.18
sparse I 0.05 mean -0.742 sd 0.5158 pk 5.27
sparse I 0.10 mean -0.672 sd 0.5395 pk 5.96
sparse I 0.15 mean -0.616 sd 0.5381 pk 6.15
sparse I 0.20 mean -0.536 sd 0.5124 pk 6.15
sparse I 0.25 mean -0.235 sd 0.1198 pk 6.84
sparse I 0.30 mean -0.221 sd 0.0114 pk 6.93
sparse I 0.35 mean -0.201 sd 0.0072 pk 6.93
sparse I 0.40 mean -0.181 sd 0.0063 pk 7.13
sparse I 0.45 mean -0.159 sd 0.0062 pk 6.84
sparse I 0.50 mean -0.135 sd 0.0058 pk 9.18
sparse I 0.55 mean -0.108 sd 0.0057 pk 8.20
sparse I 0.60 mean -0.078 sd 0.0056 pk 9.08
ones I -0.20 mean -1.262 sd 0.0062 pk 3.61
ones I -0.15 mean -1.228 sd 0.0064 pk 18.26
[... 63 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > st.py <<'E'
from ld import *; from scipy import stats
m=load(); P=m['SummationModel'][0,0]['Parametrization'][0,0]; B,D,Q=[P[k] for k in P.dtype.names]
os_=np.arange(1,101)*.5; ss=np.arange(1,101)*.1
rel=(D-B)/B*100; raw=D-B
def nonmono(C): k=C.argmax(0); return (k>0)&(k<99)&(C[0]<C.max(0))&(C[-1]<C.max(0))
for n,C in(('rel',rel),('raw',raw)): r=nonmono(C); print(n,'stim2',r[19],os_[C[:,19].argmax()],C[[0,C[:,19].argmax(),99],19],'frac stim ok',r.mean(),'fails at',ss[~r]); 
for n,C in(('StimFreq',Q),('Q*B(before norm->raw)',Q*B),('Q*D',Q*D)):
    d=np.diff(C,axis=0); print(n,'vs osc: stim2 never inc',(d[:,19]<=0).all(),'frac',(d<=0).all(0).mean(),'rho',stats.spearmanr(os_,C[:,19])[0],'max step',d[:,19].max(), 'n inc',(d[:,19]>0).sum(),C[[0,-1],19])
    d=np.diff(C,axis=1); print('   vs stim: osc10 never dec',(d[19]>=0).all(),'frac',(d>=0).all(1).mean(),C[19,[0,49,99]])
for n,C in(('rel',rel),('raw',raw)):
    k=C.argmax(1); half=(C[:,99]-C[:,49])<(C[:,49]-C[:,0]); print(n,'part2 osc10',ss[k[19]],half[19],'frac',((k<99)|half).mean(),C[19,[0,19,49,99]])
# what is Q
print('scale inv',np.abs(rel[19,19]-rel[9,9]),Q[19,19],Q[9,9]); 
# rebuild
def model(A,Sx,tau,fs=20000,T=5.):
    t=np.arange(int(T*fs))/fs; ms=t*1e3; r=ms*np.exp(-tau*ms); r/=r.max(); p=np.zeros(len(t)); p[::int(.1*fs)]=1; c=np.convolve(p,r)[:len(t)]*Sx; b=A*np.sin(2*np.pi*7*t); s=b+c; return b,np.where(s>0,s,b),c
def pw(x,f0): return abs(np.fft.rfft(x)[int(round(f0*5))])**2
ts=m['SummationModel'][0,0]['Timeseries'][0,0]
for tau in(.2,.01):
    for A,nm in((9,'EyesClosed'),(3,'EyesOpen'),(.6,'Task')):
        b,s,c=model(A,1.,tau); d=ts['DuringStimulation'][0,0][nm].ravel(); print(tau,nm,'maxabs diff to deposit',abs(s-d).max().round(3),'corr of added',np.corrcoef(s-b,d-ts['BeforeStimulation'][0,0][nm].ravel())[0,1].round(3))
    for o,s_ in((.5,.1),(10,2),(10,10),(.5,10),(50,.1)):
        b,x,c=model(o,s_,tau); i,j=int(o*2)-1,int(round(s_*10))-1
        print(tau,o,s_,'B',pw(b,7),B[i,j],'rel7',(pw(x,7)/pw(b,7)-1)*100,rel[i,j],'10/7dur',pw(x,10)/pw(x,7),'10/7bef',pw(x,10)/pw(b,7),'Q',Q[i,j])
E
$TMPDIR/v/bin/python st.py; curl -sS -m 40 "https://zenodo.org/api/records?q=alagapan&size=20" | $TMPDIR/v/bin/python -c "
import json,sys
for h in json.load(sys.stdin)['hits']['hits']: print(h['id'],h['metadata']['title'],h['metadata']['publication_date'])"
```

**Agent calls Bash**

```bash
cd  ls schemas; python3 - <<'E'
import json
s=json.load(open('schemas/attempt.schema.json')); print(json.dumps(s)[:9000])
E
grep -n "def \|raise\|problems.append\|errors.append" tools/entry.py | head -150; sed -n '/^findings/,$p' attempts/fouke-2025-01.yaml | head -60
```

Result: the fetched text is not kept.

```
attempt.schema.json
claims.schema.json
entry.schema.json
paper-match.schema.json
record.schema.json
{"$schema": "https://json-schema.org/draft/2020-12/schema", "title": "One attempt at reproducing the claims of a target", "description": "Draft. To be revised after the pilot. An attempt is recorded whether or not it produced a working notebook.", "type": "object", "additionalProperties": false, "required": ["schema_version", "id", "datasets", "paper", "date", "provenance", "outcomes"], "properties": {"schema_version": {"const": 3}, "id": {"type": "string", "pattern": "^[a-z0-9]+(-[a-z0-9]+)*$"}, "datasets": {"description": "Every dataset the attempt used (docs/protocol.md, \"Record the attempt\").", "type": "array", "minItems": 1, "items": {"description": "A dataset the attempt used: the archive, the dataset's identifier there, the pinned version, and how the paper relates to it.", "type": "object", "additionalProperties": false, "required": ["archive", "id", "version", "relation"], "properties": {"archive": {"description": "The archive that holds the dataset, in lower case: dandi, ebrains, openneuro, dryad, zenodo, figshare and so on.", "type": "string", "pattern": "^[a-z][a-z0-9-]*$"}, "id": {"description": "The dataset's identifier in that archive, e.g. 000003 on DANDI.", "type": "string", "minLength": 1}, "version": {"description": "The version the attempt read, e.g. 0.220127.0436, or draft.", "type": "string", "minLength": 1}, "modified": {"description": "For a version that can still change, such as a draft, when the archive says it was last modified. A published version is fixed and needs none; it usually has a DOI instead.", "type": "string", "format": "date-time"}, "doi": {"description": "The DOI of the version read, when it has one: an identifier that holds across archives.", "type": "string", "pattern": "^10\\.[0-9]{4,9}/.+$"}, "relation": {"description": "primary: the data the paper was published with; reuses: data the paper reuses from another study.", "e
[... 91 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; curl -sS -m 40 https://zenodo.org/api/records/45783 | $TMPDIR/v/bin/python -c "
import json,sys; h=json.load(sys.stdin); print(h.get('conceptrecid'),h['doi'],h['metadata']['access_right'],h['created'],h['metadata'].get('related_identifiers'))
for f in h.get('files',[]): print(f['key'],f['size'],f['checksum'])
print(h['metadata']['description'][:600])"
cat > cmp.py <<'E'
import fsspec,io,hashlib,scipy.io as sio,numpy as np,json,urllib.request
from ld import load
fs=json.load(urllib.request.urlopen('https://zenodo.org/api/records/45783',timeout=60)).get('files',[])
new=load()
def cmp(n,a,b):
    if isinstance(a,np.ndarray) and a.dtype==object:
        if a.shape!=b.shape: print(n,'shape',a.shape,b.shape); return
        for i,(x,y) in enumerate(zip(a.ravel(),b.ravel())): cmp(f'{n}[{i}]',x,y)
    elif isinstance(a,np.ndarray) and a.dtype.names:
        if a.dtype.names!=b.dtype.names: print(n,'fields',a.dtype.names,b.dtype.names); return
        for q in a.dtype.names: cmp(n+'.'+q,a[q][0,0],b[q][0,0])
    elif a.shape!=b.shape: print(n,'shape 45783',a.shape,'45811',b.shape)
    elif a.dtype.kind in 'US': print(n,'same' if (a==b).all() else (a,b))
    else: print(n,'same' if np.array_equal(a,b,equal_nan=True) else 'DIFF max %.3g'%np.nanmax(abs(a.astype(float)-b.astype(float))))
for x in fs:
    if x['key'].endswith('.mat'):
        with fsspec.open(f"https://zenodo.org/api/records/45783/files/{x['key']}/content",block_size=2**20) as h: b=h.read()
        print(x['key'],hashlib.md5(b).hexdigest()); old=sio.loadmat(io.BytesIO(b))
        k1,k2=[{k for k in q if k[0]!='_'} for q in(old,new)]; print('only old',k1-k2,'only new',k2-k1)
        for k in sorted(k1&k2): cmp(k,old[k],new[k])
E
$TMPDIR/v/bin/python cmp.py
cat > st2.py <<'E'
from ld import *
m=load(); P=m['SummationModel'][0,0]['Parametrization'][0,0]; B,D,Q=[P[k] for k in P.dtype.names]; ts=m['SummationModel'][0,0]['Timeseries'][0,0]; t=ts['t'].ravel()
b,d=[ts[k][0,0]['Task'].ravel() for k in('BeforeStimulation','DuringStimulation')]; e=d-b
for nm in('EyesClosed','EyesOpen','Task'):
    x=ts['BeforeStimulation'][0,0][nm].ravel(); print(nm,'vs +sin',abs(x-x.max()*np.sin(2*np.pi*7*t)).max(),'vs -sin',abs(x+x.max()*np.sin(2*np.pi*7*t)).max(),'cos',abs(x-x.max()*np.cos(2*np.pi*7*t)).max(),x[:3])
print('added: first nonzero t',t[np.argmax(e>1e-9)],'max',e.max()); on=e>1e-9; edges=np.where(np.diff(on.astype(int))!=0)[0]; print('edges s',t[edges[:20]].round(4))
i=int(.4/5*1e5); seg=e[:4200]; print('added every 5ms',seg[::100].round(3))
r=lambda ms,k:(ms*np.exp(-k*ms))/(np.exp(-1)/k)
for k in(.2,.1,.01):
    fs=1/(t[1]-t[0]); ms=t*1e3; p=np.zeros(len(t)); p[np.round(np.arange(0,5,.1)*fs).astype(int)]=1
    c=np.convolve(p,r(ms,k))[:len(t)]; 
    s=b+c; q=np.where(s>0,s,b); print('tau',k,'max err task',abs(q-d).max(),'max added c',c.max())
E
$TMPDIR/v/bin/python st2.py
```

**Agent calls Bash**

```bash
cd  sed -n 182,505p tools/entry.py; sed -n 691,732p tools/entry.py; cat questions/README.md | head -40; cat docs/archives.md | head -60
```

Result: the fetched text is not kept.

```
<persisted-output>
Output too large (29.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e27be42c-df9e-4fa2-aedb-6de1d63413be/tool-results/bwqq4lzjg.txt

Preview (first 2KB):
def check(entry_dir: Path) -> Report:
    report = Report()
    rel = entry_dir.relative_to(ROOT)
    entry = validate(report, entry_dir / "entry.yaml", "entry")
    if entry is None:
        return report
    if entry.get("name") != entry_dir.name:
        report.error(rel / "entry.yaml", f"name {entry.get('name')!r} must match the directory name")

    listed = [n["path"] for n in entry.get("notebooks", [])]
    present = sorted(p.name for p in entry_dir.glob("*.ipynb"))
    for name in sorted(set(present) - set(listed)):
        report.error(rel / name, "notebook is not listed in entry.yaml")
    for name in sorted(set(listed) - set(present)):
        report.error(rel / "entry.yaml", f"listed notebook {name!r} does not exist")
    helpers = entry.get("helpers", [])
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > st3.py <<'E'
from ld import *
m=load(); P=m['SummationModel'][0,0]['Parametrization'][0,0]; B,D,Q=[P[k] for k in P.dtype.names]; ts=m['SummationModel'][0,0]['Timeseries'][0,0]; t=ts['t'].ravel(); n=len(t)
b,d=[ts[k][0,0]['Task'].ravel() for k in('BeforeStimulation','DuringStimulation')]; e=d-b; g=lambda nm:(ts['BeforeStimulation'][0,0][nm].ravel(),ts['DuringStimulation'][0,0][nm].ravel())
fs=20000
def build(A,Sx,k=.2,sh=.015,L=.03,n=100000):
    ms=np.arange(int(L*fs))/fs*1e3; r=ms*np.exp(-k*ms); r/=r.max(); p=np.zeros(n+int(L*fs)); p[np.arange(0,n+1,2000)]=1
    c=np.convolve(p,r)[int(sh*fs):int(sh*fs)+n]*Sx; tt=np.arange(n)/fs; b=-A*np.sin(2*np.pi*7*tt); s=b+c; return b,np.where(s>0,s,b)
for sh in(.015,.0151,.0152):
    print(sh,[round(float(abs(build(A,1,sh=sh)[1]-g(x)[1]).max()),4) for A,x in((9,'EyesClosed'),(3,'EyesOpen'),(.6,'Task'))],[round(float(np.sqrt(np.mean((build(A,1,sh=sh)[1]-g(x)[1])**2))),4) for A,x in((9,'EyesClosed'),(3,'EyesOpen'),(.6,'Task'))])
pw=lambda x,f0:abs(np.fft.rfft(x)[round(f0*5)])**2
for nm in('EyesClosed','EyesOpen','Task'): bb,dd=g(nm); print(nm,'series rel7',(pw(dd,7)/pw(bb,7)-1)*100)
for o,s_ in((9,1),(3,1),(.5,.8),(10,2),(10,10),(.5,10),(50,.1)):
    x0,x=build(o,s_); i,j=int(o*2)-1,int(round(s_*10))-1; F=abs(np.fft.rfft(x))**2
    print(o,s_,'rel7',(pw(x,7)/pw(x0,7)-1)*100,'grid',rel if (rel:=(D[i,j]/B[i,j]-1)*100) else 0,'P10/tot(noDC)',F[50]/F[1:].sum(),'P10/tot',F[50]/F.sum(),'P10/P7',F[50]/F[35],'Q',Q[i,j])
E
$TMPDIR/v/bin/python st3.py; cat attempts/andreassen-2022-01.yaml >/dev/null; sed -n '/_derivation_checks/,/^def python_of/p;/def strip_conclusions/,/^def handover/p' tools/entry.py; grep -n "report.error\|report.warn" tools/entry.py | cut -c1-190; date -u
```

```
0.015 [0.8947, 1.0019, 0.6244] [0.0399, 0.0912, 0.0623]
0.0151 [0.9123, 1.0019, 0.5835] [0.0405, 0.0905, 0.0613]
0.0152 [0.923, 1.0019, 0.5904] [0.0412, 0.0899, 0.0612]
EyesClosed series rel7 1.9010687615554467
EyesOpen series rel7 5.756988259718554
Task series rel7 0.06712928435850252
9 1 rel7 1.8962260332378245 grid 7.085457378525284 P10/tot(noDC) 0.00019952125536665496 P10/tot 0.00019947489757133127 P10/P7 0.00019971084739085217 Q 0.0021514920471597853
3 1 rel7 5.530773081951046 grid 7.997533271463997 P10/tot(noDC) 0.0021840839551205858 P10/tot 0.0021785975935527907 P10/P7 0.0022047931599150604 Q 0.03015670070653709
0.5 0.8 rel7 7.2771392945399915 grid 4.683778536939998 P10/tot(noDC) 0.08966680992095276 P10/tot 0.08145249364376222 P10/P7 0.12121889372871963 Q 0.14301665990347134
10 2 rel7 3.3930435775801238 grid 11.24118137786021 P10/tot(noDC) 0.0006964175322137924 P10/tot 0.0006958542196458246 P10/P7 0.0006986503800396222 Q 0.007861244938525906
10 10 rel7 10.418277369780448 grid 5.515042937272696 P10/tot(noDC) 0.030180124343621734 P10/tot 0.02918398013723867 P10/P7 0.03370221790757587 Q 0.11755958730988837
0.5 10 rel7 0.6882118889407263 grid 3.8541756691542473 P10/tot(noDC) 0.40463446429133193 P10/tot 0.27523041783598595 P10/P7 24.35628042759499 Q 0.16520714992939547
50 0.1 rel7 0.03406096527687197 grid 0.136267291276293 P10/tot(noDC) 6.138495888834785e-08 P10/tot 6.138495450601459e-08 P10/P7 6.138497758104765e-08 Q 4.5303188097935756e-07
        _derivation_checks(report, rel / name, code)
    for name in helpers:
        if (entry_dir / name).is_file():
            _derivation_checks(report, rel / name, (entry_dir / name).read_text())

    # Claims and attempts that go with this entry.
    claims_by_target, labels_used, kinds_by_target, claims_checked = {}, {}, {}, {}
[... 332 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > st4.py <<'E'
from ld import *
m=load(); P=m['SummationModel'][0,0]['Parametrization'][0,0]; B,D,Q=[P[k] for k in P.dtype.names]
fs=4000; n=5*fs; tt=np.arange(n)/fs; pts=[(9,1),(3,1),(10,2),(10,10),(.5,10),(50,1)]
ix=[(int(o*2)-1,int(round(s*10))-1) for o,s in pts]; R=np.array([(D[i]/B[i]-1)*100 for i in ix]); q=np.array([Q[i] for i in ix]); print('grid rel',R.round(2),'Q',q.round(4))
best=[]
for k in (.01,.03,.05,.1,.2,.4):
  for L in (.03,.1,.5):
    ms=np.arange(int(L*fs))/fs*1e3; r=ms*np.exp(-k*ms); r/=r.max(); p=np.zeros(n); p[::fs//10]=1; c0=np.fft.irfft(np.fft.rfft(p)*np.fft.rfft(r,n),n)
    for sh in range(0,fs//10,8):
        c=np.roll(c0,-sh)
        rr=[];qq=[]
        for o,s in pts:
            b=np.sin(2*np.pi*7*tt)*o; x=b+c*s; x=np.where(x>0,x,b); F=abs(np.fft.rfft(x))**2; rr.append((F[35]/(o*n/2)**2-1)*100); qq.append(F[50]/(F[0]+2*F[1:].sum()))
        best.append((np.abs(np.array(rr)-R).max(),k,L,sh/fs*1e3,np.round(rr,2),np.round(qq,4)))
best.sort(key=lambda x:x[0])
for b in best[:4]: print(b)
E
time $TMPDIR/v/bin/python st4.py
```

```
grid rel [ 7.09  8.   11.24  5.52  3.85  1.37] Q [2.200e-03 3.020e-02 7.900e-03 1.176e-01 1.652e-01 1.000e-04]
(np.float64(5.1356776108521185), 0.05, 0.03, 34.0, array([3.4 , 9.88, 6.11, 9.94, 0.18, 0.61]), array([0.0003, 0.0032, 0.001 , 0.0497, 0.2135, 0.    ]))
(np.float64(5.137943793324373), 0.05, 0.03, 48.0, array([ 3.4 ,  9.87,  6.1 , 10.08,  0.17,  0.61]), array([0.0003, 0.0032, 0.001 , 0.0495, 0.2135, 0.    ]))
(np.float64(5.139258962431237), 0.05, 0.03, 20.0, array([ 3.4 ,  9.87,  6.1 , 10.12,  0.18,  0.61]), array([0.0003, 0.0032, 0.001 , 0.0495, 0.2135, 0.    ]))
(np.float64(5.1412289546034495), 0.05, 0.03, 62.0, array([3.4 , 9.87, 6.1 , 9.98, 0.17, 0.61]), array([0.0003, 0.0032, 0.001 , 0.0497, 0.2135, 0.    ]))

real	0m10.763s
user	0m3.259s
sys	0m0.108s
Shell cwd was reset to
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

Base directory for this skill: /tmp/claude-1001/bundled-skills/2.1.354/f12076da1ae45d617b29e9d11babddb0/dataviz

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
cd $TMPDIR/w; cat > h.py <<'E'
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): exec(open('r.py').read())
# electrode 4 of P005: similarity with the others, trial by trial
for st in('EC','EO'):
    for ep in range(3):
        L=np.log(S[st][1][:,:n,:,ep]); C=np.nanmean([np.corrcoef(L[t].T) for t in range(5)],0); np.fill_diagonal(C,np.nan)
        print(st,ep,'mean corr with others',np.nanmean(C,1).round(2),'e4 best',np.nanargmax(C[3])+1,C[3].round(2))
# cross-state duplicates
for p in range(3):
    a=S['EC'][p].reshape(S['EC'][p].shape[0],-1); b=S['EO'][p].reshape(S['EO'][p].shape[0],-1); print(p,min(np.nanmax(abs(x-y)) for x in a for y in b))
# harmonics near electrodes
Fi=lambda h:np.argmin(abs(f-h)); print(f[195:210])
E
$TMPDIR/v/bin/python h.py; cd  python3 - <<'E'
import json;print(json.dumps(json.load(open('schemas/entry.schema.json')))[:3500])
E
grep -n "LONG_LITERAL =\|LOCAL_PATH =\|MAX_LITERAL" -A3 tools/entry.py | head -30
```

```
EC 0 mean corr with others [0.59 0.6  0.52 0.34 0.63 0.63 0.31 0.4  0.65 0.65 0.59 0.66 0.65 0.6
 0.61 0.62] e4 best 3 [0.25 0.22 0.78  nan 0.39 0.51 0.68 0.57 0.23 0.2  0.29 0.33 0.25 0.11
 0.13 0.15]
EC 1 mean corr with others [0.72 0.73 0.7  0.61 0.75 0.73 0.6  0.63 0.79 0.77 0.73 0.74 0.78 0.74
 0.77 0.75] e4 best 3 [0.55 0.55 0.83  nan 0.66 0.65 0.67 0.74 0.63 0.59 0.55 0.52 0.58 0.5
 0.54 0.53]
EC 2 mean corr with others [0.6  0.56 0.54 0.32 0.59 0.55 0.29 0.38 0.64 0.65 0.61 0.6  0.62 0.59
 0.6  0.59] e4 best 3 [0.37 0.22 0.7   nan 0.54 0.57 0.6  0.46 0.24 0.2  0.2  0.14 0.18 0.08
 0.11 0.23]
EO 0 mean corr with others [0.58 0.61 0.47 0.27 0.58 0.55 0.28 0.41 0.62 0.63 0.56 0.61 0.59 0.55
 0.57 0.58] e4 best 3 [ 0.3   0.34  0.76   nan  0.36  0.54  0.68  0.65  0.1   0.08  0.06  0.14
  0.09 -0.05 -0.02  0.06]
EO 1 mean corr with others [0.77 0.75 0.72 0.58 0.73 0.69 0.63 0.54 0.78 0.79 0.77 0.75 0.76 0.76
 0.75 0.76] e4 best 3 [0.58 0.48 0.87  nan 0.66 0.65 0.76 0.7  0.54 0.51 0.5  0.47 0.51 0.49
 0.48 0.52]
EO 2 mean corr with others [0.66 0.65 0.57 0.42 0.66 0.59 0.45 0.38 0.68 0.68 0.66 0.67 0.65 0.63
 0.64 0.66] e4 best 3 [0.48 0.47 0.82  nan 0.57 0.57 0.72 0.64 0.24 0.24 0.31 0.32 0.26 0.2
 0.19 0.27]
0 12393.7939453125
1 24686.166015625
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -A22 "Categorical" /tmp/claude-1001/bundled-skills/2.1.354/*/dataviz/references/palette.md | head -50; cd  python3 tools/entry.py check entries/fouke-2025; VIRTUAL_ENV=$TMPDIR/v uv pip install -q nbformat ipykernel nbclient; cat entries/fouke-2025/entry.yaml | tail -3
mkdir -p entries/alagapan-2016; cat > entries/alagapan-2016/dcs.py <<'E'
"""Loading and measures for ZENODO:45811 (Alagapan et al. 2016, direct cortical stimulation).

The record holds one MATLAB file, read into memory from its published version and checked against the
MD5 the archive lists. Where each parameter comes from is said beside it. M1 to M6 and O1 to O4 are the
labels of the claims file (claims/alagapan-2016.yaml), which cites the paper for each.

Participants are indexed 0, 1, 2 for P001, P005, P008. "EC" is eyes-closed. "EO" is eyes-open, except for
P001, where it is the task-engaged state (the record's README). Epochs are 0 before, 1 during, 2 after.
"""
import hashlib
import io
import zlib

import fsspec
import numpy as np
import scipy.io
from scipy import stats

RECORD = "45811"          # zenodo:45811/45811, doi:10.5281/zenodo.45811
URL = "https://zenodo.org/api/records/45811/files/{}/content"
MD5 = {"CompleteDataset.mat": "a263310fe18a6b27208d067f5c7ee4ab",
       "README.docx": "0342d61a6048c19dea0ed0d63bb6eea1"}
PEOPLE = ("P001", "P005", "P008")
STATES = ("EC", "EO")
STATE_NAMES = {(0, "EC"): "eyes-closed", (0, "EO"): "task-engaged", (1, "EC"): "eyes-closed",
               (1, "EO"): "eyes-open", (2, "EC"): "eyes-closed", (2, "EO"): "eyes-open"}

# Bands. Methods, Data Analysis: "A symmetric 3 Hz band was chosen around the peak of the spectra for the
# endogenous frequency, and a symmetric 2 Hz band was chosen around 10 Hz". Half widths of O3 (a), (b), (c).
HALF = {"a": {"end": 1.5, "stim": 1.0}, "b": {"end": 3.0, "stim": 2.0}, "c": {"end": 0.6, "stim": 0.6}}
SHADE = (7.8, 6.3, 5.0)   # O2(c): centres of the shading of Figure 4A, as the claims file reads them
PRINTED_P001 = 7.1        # O2(d): Results, participant P001


def fetch(key):
    """A file of the record, whole, in memory, checked against the archive's MD5."""
    with fsspec.open(URL.format(key), block_size=2**20) as handle:
        data = handle.read()
    digest = hashlib.md5(data).hexdigest()
    if digest != MD5[key]:
        raise ValueError(f"{key}: MD5 {digest} is not the record's {MD5[key]}")
    return data


def load():
    """The MATLAB file as plain Python containers. All-zero spectra (stimulating electrodes) become NaN."""
    m = scipy.io.loadmat(io.BytesIO(fetch("CompleteDataset.mat")))
    raw = {s: [x.astype(float) for x in m["Spectra_Electrode_" + s].ravel()] for s in STATES}
    spectra = {s: [np.where((x == 0).all(axis=1)[:, None], np.nan, x) for x in raw[s]] for s in STATES}
    names = [str(x[0]) for x in m["MI_Summary_Names"].ravel()]
    # Deposited MIs are electrode x trial; turned here to trial x electrode, like the spectra and distances.
    deposited = {}
    for name, cell in zip(names, m["MI_Summary"].ravel()):
        band = "end" if "Endogenous" in name else "stim"
        epoch = 2 if "After" in name else 1        # "MI_Stim_Stim_*" is the stimulation band during stimulation
        for p, x in enumerate(cell.ravel()):
            deposited[p, name[-2:], band, epoch] = x.astype(float).T
    net, summ = m["NetworkModel"][0, 0], m["SummationModel"][0, 0]
    ns = net["Spectra"][0, 0]
    ts, par = summ["Timeseries"][0, 0], summ["Parametrization"][0, 0]
    return {
        "f": m["f"].ravel(), "raw": raw, "spectra": spectra, "deposited": deposited, "names": names,
        "distance_rows": [x.astype(float) for x in m["ElectrodeDistance"].ravel()],
        "net_series": net["TimeSeries"], "net_f": ns["f"].ravel(),
        "net_spectra": [ns[k] for k in ("BeforeStimulation", "DuringStimulation", "AfterStimulation")],
        "series": {k: {s: ts[k][0, 0][s].ravel() for s in ("EyesClosed", "EyesOpen", "Task")}
                   for k in ("BeforeStimulation", "DuringStimulation")},
        "series_t": ts["t"].ravel(),
        "sweep": {k: par[k] for k in ("BeforeStimulation", "DuringStimulation", "StimulationFrequency")}}


# --- peaks and modulation indices ----------------------------------------------------------------

def local_max(f, y, lo, hi):
    """Frequency of the largest local maximum of y in [lo, hi] (O2: "the largest local maximum")."""
    i = np.arange(1, len(f) - 1)
    ok = (y[i] > y[i - 1]) & (y[i] >= y[i + 1]) & (f[i] >= lo - 1e-9) & (f[i] <= hi + 1e-9)
    i = i[ok]
    return float(f[i[np.argmax(y[i])]]) if len(i) else np.nan


def endogenous(d, p, reading, state=None):
    """Centre of the endogenous band under the readings of O2, limits 4 to 10 Hz as O2 gives them.

    "a" one peak per participant, both states; "b" per state; "c" shading of Figure 4A; "d" the printed
    7.1 Hz (P001). "e" is not in the claims file: one peak per electrode, from its eyes-closed spectrum
    before stimulation, which is what the deposited MIs turn out to use. Shown, never deciding an outcome.
    """
    f = d["f"]
    before = {s: d["spectra"][s][p][..., 0] for s in STATES}
    if reading == "a":
        return local_max(f, np.nanmean(np.concatenate([before["EC"], before["EO"]]), axis=(0, 2)), 4, 10)
    if reading == "b":
        return local_max(f, np.nanmean(before[state], axis=(0, 2)), 4, 10)
    if reading == "c":
        return SHADE[p]
    if reading == "d":
        return PRINTED_P001
    if reading == "e":
        return np.array([local_max(f, y, 4, 10) for y in np.nanmean(before["EC"], axis=0).T])
    raise ValueError(reading)


def mi(d, p, state, epoch, centre, half, edges="open"):
    """Modulation index per trial and electrode, M3: (S2 - S1) / (S2 + S1), S the mean power in the band.

    edges "open" keeps |f - centre| < half (9.1 to 10.9 Hz for the 2 Hz band), "closed" also the bins at the
    edge. The paper does not say; "open" is what reproduces the deposited MIs, and both are run.
    """
    x = d["spectra"][state][p]
    f, centre = d["f"], np.broadcast_to(centre, (x.shape[2],))
    out = np.full((x.shape[0], x.shape[2]), np.nan)
    for e, c in enumerate(centre):
        gap = np.abs(f - c)
        k = gap < half - 1e-6 if edges == "open" else gap <= half + 1e-6
        s1, s2 = x[:, k, e, 0].mean(axis=1), x[:, k, e, epoch].mean(axis=1)
        out[:, e] = (s2 - s1) / (s2 + s1)
    return out


def units(m, reading):
    """O1: "a" every trial and electrode pair, "b" electrodes (mean over trials), "c" trials."""
    return m[~np.isnan(m)] if reading == "a" else np.nanmean(m, axis=0 if reading == "b" else 1)


def compare(ec, eo):
    """The tests of M5 on two sets of MIs. The paired test (O4) needs units that pair."""
    return {"ec": ec.mean(), "ec_sem": stats.sem(ec), "p_ec": stats.ttest_1samp(ec, 0).pvalue,
            "eo": eo.mean(), "eo_sem": stats.sem(eo), "p_eo": stats.ttest_1samp(eo, 0).pvalue,
            "p_diff": stats.ttest_ind(ec, eo).pvalue,
            "p_paired": stats.ttest_rel(ec, eo).pvalue if len(ec) == len(eo) else np.nan,
            "n_ec": len(ec), "n_eo": len(eo)}


def distances(d):
    """Distance rows matched to trials: {state: [trial x electrode per participant]}.

    The record does not say which row is which trial. P001 has its 14 eyes-closed trials, then its 14 task
    trials. P005 and P008 have rows grouped by stimulated pair (identical rows), so within each group the
    eyes-closed trials are taken first; rows of one group are equal, so only the group matters. P005 has 9
    eyes-closed trials and groups of 5, 4, 4, 4, so the group of 5 is given 3 of them (assumption). The
    all-NaN rows of P008 are dropped. `check` in the notebook tests the match on the stimulating electrodes.
    """
    rows = [r[~np.isnan(r).all(axis=1)] for r in d["distance_rows"]]
    out = {"EC": [rows[0][:14]], "EO": [rows[0][14:]]}
    for r in rows[1:]:
        cuts = np.flatnonzero(np.abs(np.diff(r, axis=0)).max(axis=1) > 0) + 1
        groups = np.split(np.arange(len(r)), cuts)
        first = [g[:(len(g) + 1) // 2] for g in groups]
        second = [g[(len(g) + 1) // 2:] for g in groups]
        out["EC"].append(r[np.concatenate(first)])
        out["EO"].append(r[np.concatenate(second)])
    return out


# --- static summation model ----------------------------------------------------------------------

def bin_power(x, hz, seconds=5.0):
    return np.abs(np.fft.rfft(x)[int(round(hz * seconds))]) ** 2


def summation(amplitude, strength, k=0.2, lead=0.015, length=0.030, fs=20000, seconds=5.0):
    """The model of the Results (first paragraph): 7 Hz sine plus the response to a pulse every 100 ms, the
    sum used where it exceeds 0 and the sine elsewhere. The response is t.exp(-k t), t in ms, scaled to a
    peak of `strength`. The sine's sign, the 30 ms length of the response and its onset 15 ms before each
    100 ms mark are those of the deposited series."""
    n, m = int(fs * seconds), int(length * fs)
    t, ms = np.arange(n) / fs, np.arange(m) / fs * 1e3
    r = ms * np.exp(-k * ms)
    pulses = np.zeros(n + m)
    pulses[np.arange(0, n + 1, fs // 10)] = 1
    shift = int(round(lead * fs))
    response = strength * np.convolve(pulses, r / r.max())[shift:shift + n]
    sine = -amplitude * np.sin(2 * np.pi * 7 * t)
    total = sine + response
    return sine, np.where(total > 0, total, sine)


# --- network model -------------------------------------------------------------------------------

def simulate(seed, conditions, n=100, reps=8, dt=1.0, width=None, burn=2000):
    """Network model of the Methods (Computational Model) with the values of Table 2.

    conditions: list of (g1, g2, input). Returns the "synthetic ECoG", mean of Ve + Vi, at 1 ms, as time x
    condition x repetition, 5.12 s each before, during and after stimulation (the deposited epochs).
    tau dV/dt = a V + recurrent + F1 + F2 + bias + input + sqrt(2D) noise + S(t), Euler-Maruyama.
    Weights are 1/(rho N) with connection probability rho. Pulse, S then -S: `width` steps each; one step at
    dt = 1 ms (reading (a) of the claims file), 0.2 ms at dt = 0.1 ms (reading (b)).
    """
    rng = np.random.default_rng(seed)
    te, ti, a, rho, bias, amp, noise = 10.0, 6.6, -1.5, 0.8, -0.23, 0.20, np.sqrt(2 * 0.01)
    h0, h1, h2, d1, d2 = -0.50, -0.30, 0.15, int(round(65 / dt)), int(round(290 / dt))
    width = width or (1 if dt == 1.0 else int(round(0.2 / dt)))
    cond = np.repeat(np.array(conditions, float), reps, axis=0)
    g1, g2, drive = cond[:, [0]], cond[:, [1]], cond[:, [2]]
    b = len(cond)
    w = [((rng.random((n, n)) < rho) / (rho * n)).T for _ in range(6)]

    def f(v, h):
        return 1 / (1 + np.exp(np.clip(-35 * (v - h), -500, 500)))

    every, length = int(round(1 / dt)), d2 + 1
    ve, vi = rng.normal(-0.2, 0.05, (b, n)), rng.normal(-0.2, 0.05, (b, n))
    past = np.broadcast_to(ve, (length, b, n)).copy()
    out = np.zeros((15360, b))
    start, on, off = int(burn / dt), int((burn + 5120) / dt), int((burn + 10240) / dt)
    period, sq = int(round(100 / dt)), np.sqrt(dt) * noise
    for k in range(int((burn + 15360) / dt)):
        s = 0.0
        if on <= k < off:
            r = (k - on) % period
            s = amp if r < width else -amp if r < 2 * width else 0.0
        fe, fi = f(ve, h0), f(vi, h0)
        de = (a * ve + fe @ w[0] - fi @ w[1] + g1 * (f(past[(k - d1) % length], h1) @ w[2])
              + g2 * (f(past[(k - d2) % length], h2) @ w[3]) + bias + drive + s)
        di = a * vi + fe @ w[4] - fi @ w[5] + s
        ve = ve + dt / te * de + sq / te * rng.standard_normal((b, n))
        vi = vi + dt / ti * di + sq / ti * rng.standard_normal((b, n))
        past[(k + 1) % length] = ve
        j = k - start
        if j >= 0 and j % every == 0:
            out[j // every] = (ve + vi).mean(axis=1)
    return out.reshape(15360, len(conditions), reps)


def epoch_spectra(x):
    """Periodogram of each 5.12 s epoch: frequencies, list of three arrays frequency x condition x repetition."""
    out = []
    for i in range(3):
        y = x[5120 * i:5120 * (i + 1)]
        out.append(np.abs(np.fft.rfft(y - y.mean(axis=0), axis=0)) ** 2 / 5120)
    return np.fft.rfftfreq(5120, 1e-3), out


def claim_seed(claim, extra=0):
    return zlib.crc32(f"alagapan-2016/{claim}".encode()) + extra


def run_job(job):
    """One simulation, reduced to per repetition powers; a top-level function so that processes can take it."""
    name, seed, conditions, options = job
    x = simulate(seed, conditions, **options)
    f, spectra = epoch_spectra(x)
    band, ten = np.flatnonzero((f > 4) & (f < 15)), int(np.argmin(np.abs(f - 10)))
    near = np.arange(ten - 1, ten + 2)
    peak = band[np.argmax(spectra[0].mean(axis=2)[band], axis=0)]
    rows = []
    for c, (g1, g2, drive) in enumerate(conditions):
        k = np.flatnonzero(np.abs(f - f[peak[c]]) < 1.5)
        rows.append({"job": name, "seed": seed, "g1": g1, "g2": g2, "input": drive, "peak_hz": f[peak[c]],
                     "peak_before": spectra[0].mean(axis=2)[peak[c], c],
                     "end": [s[k, c].max(axis=0) for s in spectra],       # height of the endogenous peak
                     "ten": [s[near, c].max(axis=0) for s in spectra],    # 10 Hz, nearest three bins
                     "sd": x[:5120, c].std(axis=0).mean(), "mean": x[:5120, c].mean()})
    return rows
E
cd entries/alagapan-2016; cat > $TMPDIR/w/t.py <<'E'
import sys,time; sys.path.insert(0,sys.argv[1]); import dcs,numpy as np
t=time.time(); r=dcs.run_job(("b",1,[(-.5,.85,.27)],dict(dt=.1,n=100,burn=100))); print(time.time()-t)
D=dcs.load(); z=dcs.distances(D)
for s in dcs.STATES:
    for p in range(3):
        g=np.isnan(D["spectra"][s][p][:,0,:,0]); print(s,p,z[s][p].shape,g.shape,z[s][p][g].max(),z[s][p][~g].min())
E
OPENBLAS_NUM_THREADS=1 $TMPDIR/v/bin/python -B $TMPDIR/w/t.py $PWD
```

```
47:## Categorical palette
48-
49-Both modes are selected. The dark column is the same eight hues stepped for the
50-dark surface, not a separate palette:
51-
52-| Slot | Hue | Light | Dark |
53-|------|-----|-------|------|
54-| 1 | blue | `#257de0` | `#338ced` |
55-| 2 | orange | `#f47230` | `#e76624` |
56-| 3 | aqua | `#00b894` | `#00a888` |
57-| 4 | yellow | `#f2a600` | `#d28e05` |
58-| 5 | magenta | `#ee7fac` | `#e24d8b` |
59-| 6 | green | `#008a17` | `#0aac23` |
60-| 7 | violet | `#6a4ce2` | `#9887ef` |
61-| 8 | red | `#ec4647` | `#eb6263` |
62-
63-This order passes every hard gate in both modes on the default *adjacent*
64-pairlist (stacks, bars, lines): worst adjacent CVD Delta E 11.8 light / 10.1 dark
65-(OKLab ×100, >=8 target), worst adjacent normal-vision Delta E 20.5 light / 21.1
66-dark (>=15 floor). Under `--pairs all` (scatter, bubble, choropleth, small
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/b; cat > $TMPDIR/b/cells.py <<'E'
# (kind, tag, source); md texts for results are in texts.py under the same key
C=[]
def md(s): C.append(("md",None,s))
def res(key): C.append(("res",key,None))
def code(tag,s): C.append(("code",tag,s.strip("\n")))
res("HEADER")
code(None,'''
import os
os.environ["OPENBLAS_NUM_THREADS"] = "1"      # many small matrix products, in several processes
import itertools
import time
from concurrent.futures import ProcessPoolExecutor

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

import dcs

pd.set_option("display.width", 220, "display.max_columns", 40, "display.max_rows", 200)
plt.rcParams.update({"axes.spines.top": False, "axes.spines.right": False, "lines.linewidth": 2, "font.size": 9,
                     "axes.edgecolor": "#888888"})
BLUE, ORANGE, AQUA = "#257de0", "#f47230", "#00b894"
np.seterr(all="ignore")
D = dcs.load()
f = D["f"]
DIST = dcs.distances(D)
print("Read CompleteDataset.mat of record", dcs.RECORD, "with MD5", dcs.MD5["CompleteDataset.mat"])
''')
md('''## Data check

What the file holds, and each check of the record's description against the values.''')
code("sanity",'''
print("Spectra, trial x frequency x electrode x epoch:")
for s in dcs.STATES:
    for p, person in enumerate(dcs.PEOPLE):
        x, raw = D["spectra"][s][p], D["raw"][s][p]
        zero = np.isnan(x[:, 0, :, 0])
        print(f"  {person} {dcs.STATE_NAMES[p, s]:13s} {x.shape}  power {np.nanmin(x):.3g} to {np.nanmax(x):.4g}  "
              f"all-zero trial and electrode pairs {zero.sum()}  pairs used {(~zero).sum()}  "
              f"other zeros {int(((raw == 0).any(axis=1) & ~(raw == 0).all(axis=1)).sum())}")
print("Frequencies: %.1f to %.1f Hz in %.1f Hz steps (%d), then %.0f to %.0f Hz in 1 Hz steps (%d)" % (
    f[0], f[195], np.diff(f[:196]).mean(), 196, f[196], f[-1], len(f) - 196))
print("\\nTrials per participant, eyes-closed + other state (Table 1 total):",
      {q: f"{len(D['spectra']['EC'][p])} + {len(D['spectra']['EO'][p])} ({t})"
       for p, (q, t) in enumerate(zip(dcs.PEOPLE, (28, 18, 20)))})
print("Electrodes per participant (Table 1, parietal grid):",
      {q: f"{D['spectra']['EC'][p].shape[2]} ({t})" for p, (q, t) in enumerate(zip(dcs.PEOPLE, (24, 12, 10)))})
print("\\nSmallest difference between any two trials of a participant, as the largest absolute difference in power:")
for p, person in enumerate(dcs.PEOPLE):
    trials = [t.ravel() for s in dcs.STATES for t in D["spectra"][s][p]]
    print(" ", person, round(min(np.nanmax(np.abs(a - b)) for a, b in itertools.combinations(trials, 2)), 1))
print("\\nDistances (mm):", {q: (r.shape, round(np.nanmin(r), 1), round(np.nanmax(r), 1))
                            for q, r in zip(dcs.PEOPLE, D["distance_rows"])})
print("Deposited MIs:", D["names"])
print("  range", round(min(np.nanmin(v) for v in D["deposited"].values()), 3), "to",
      round(max(np.nanmax(v) for v in D["deposited"].values()), 3))
''')
res("CHECK1")
code("finding-distance-rows",'''
# Which row of ElectrodeDistance belongs to which trial: the stimulating electrodes (all-zero spectra) should be
# the ones about 5 mm from the centre of the stimulated pair. Compare the matched order with rows taken in
# file order, eyes-closed trials first.
for p, person in enumerate(dcs.PEOPLE):
    rows = D["distance_rows"][p]
    empty = np.isnan(rows).all(axis=1)
    n = [len(D["spectra"][s][p]) for s in dcs.STATES]
    print(f"{person}: {len(rows)} rows for {sum(n)} trials, {empty.sum()} rows all NaN")
    in_order = {"EC": rows[~empty][:n[0]], "EO": rows[~empty][n[0]:]}
    for label, use in (("matched by pair", {s: DIST[s][p] for s in dcs.STATES}), ("file order", in_order)):
        z = [np.isnan(D["spectra"][s][p][:, 0, :, 0]) for s in dcs.STATES]
        zero = np.concatenate([use[s][k] for s, k in zip(dcs.STATES, z)])
        rest = np.concatenate([use[s][~k] for s, k in zip(dcs.STATES, z)])
        print(f"   {label:16s} zero-spectrum pairs at {zero.min():.1f} to {zero.max():.1f} mm, others at {rest.min():.1f} to {rest.max():.1f} mm")
''')
res("CHECK2")
code("finding-mi-recomputed",'''
# The deposited MIs against MIs recomputed from the deposited spectra.
rows = []
for (p, s, band, epoch), dep in D["deposited"].items():
    centre = 10.0 if band == "stim" else dcs.endogenous(D, p, "e")
    gap = np.abs(dcs.mi(D, p, s, epoch, centre, dcs.HALF["a"][band]) - dep)
    per_electrode = np.nanmax(gap, axis=0)
    rows.append({"who": dcs.PEOPLE[p], "state": dcs.STATE_NAMES[p, s], "band": band, "epoch": ["", "during", "after"][epoch],
                 "largest gap": per_electrode.max(), "electrode": per_electrode.argmax() + 1,
                 "largest gap, other electrodes": np.sort(per_electrode)[-2]})
print("Stimulation band 9.1 to 10.9 Hz; endogenous band within 1.5 Hz of each electrode's own eyes-closed peak")
print(pd.DataFrame(rows).to_string(index=False, float_format=lambda v: f"{v:.1e}"))
''')
code("finding-electrode-peaks",'''
# Which endogenous band the deposited MIs used: for each electrode, the band (any start, 1.5 to 4.5 Hz wide) that
# gives its deposited endogenous MIs in both states and epochs, against the electrode's own spectral peak.
lines = []
for p, person in enumerate(dcs.PEOPLE):
    own = dcs.endogenous(D, p, "e")
    for e in range(len(own)):
        best = (np.inf, 0, 0)
        x = {s: np.concatenate([np.zeros_like(D["spectra"][s][p][:, :1, e]), np.cumsum(D["spectra"][s][p][:, :196, e], axis=1)], axis=1)
             for s in dcs.STATES}
        for w in range(15, 46):
            worst = np.zeros(197 - w)
            for s, ep in itertools.product(dcs.STATES, (1, 2)):
                b = x[s][:, w:] - x[s][:, :-w]
                m = (b[..., ep] - b[..., 0]) / (b[..., ep] + b[..., 0])
                worst = np.maximum(worst, np.nanmax(np.abs(m - D["deposited"][p, s, "end", ep][:, [e]]), axis=0))
            if worst.min() < best[0]:
                best = (worst.min(), f[worst.argmin()], f[worst.argmin() + w - 1])
        lines.append((person, e + 1, own[e], best[1], best[2], best[1] / 2 + best[2] / 2, best[0]))
bands = pd.DataFrame(lines, columns=["who", "electrode", "own eyes-closed peak", "band from", "band to", "band centre", "error"])
exact = bands[bands.error < 1e-5]
print(bands.round({"band centre": 2}).to_string(index=False, formatters={"error": "{:.0e}".format}))
print(f"\\nElectrodes with an exact band: {len(exact)} of {len(bands)}; largest distance of its centre from the electrode's own peak:",
      round((exact["band centre"] - exact["own eyes-closed peak"]).abs().max(), 3), "Hz")
print("Median over electrodes of the own peak:", bands.groupby("who")["own eyes-closed peak"].median().round(2).to_dict())
print("One peak per participant, reading O2(a):", {q: dcs.endogenous(D, p, "a") for p, q in enumerate(dcs.PEOPLE)})
print("One peak per state, reading O2(b):", {(q, dcs.STATE_NAMES[p, s]): dcs.endogenous(D, p, "b", s)
                                             for p, q in enumerate(dcs.PEOPLE) for s in dcs.STATES})
''')
res("CHECK3")
code("sanity",'''
# The network model's file: clock, columns, and whether the spectra belong to the series.
T = D["net_series"]
print(f"Network series {T.shape}: time {T[0, 0]:.3f} to {T[-1, 0]:.3f}, step {np.diff(T[:, 0]).mean():.4f} s; "
      f"spectra {D['net_spectra'][0].shape}, {D['net_f'][0]:.0f} to {D['net_f'][-1]:.0f} Hz, step {D['net_f'][1]:.4f} Hz")
print("Correlation of each deposited spectrum with the periodogram of each column of the series, same 5.12 s epoch, 0 to 78 Hz")
for ep, name in enumerate(("before", "during", "after")):
    y = T[5120 * ep:5120 * (ep + 1), 1:]
    P = np.abs(np.fft.rfft(y - y.mean(axis=0), axis=0))[:400] ** 2
    print(f"  {name:7s}", {n: [round(np.corrcoef(D["net_spectra"][ep][:400, c], P[:, j])[0, 1], 2) for j in range(3)]
                          for c, n in enumerate(("task-engaged", "eyes-open", "eyes-closed"))})
print("\\nSummation model: series", {k: [round(v[s].max(), 3) for s in v] for k, v in D["series"].items()},
      "(largest value; eyes-closed, eyes-open, task-engaged)")
B, W, Q = (D["sweep"][k] for k in ("BeforeStimulation", "DuringStimulation", "StimulationFrequency"))
OSC, STIM = np.arange(1, 101) * 0.5, np.arange(1, 101) * 0.1    # the record's description: rows, columns
print("Sweep: power before varies along rows only:", bool(np.ptp(B, axis=1).max() == 0),
      "; it follows (strength x samples / 2)^2 to", f"{np.abs(B[:, 0] / (OSC * 5e4) ** 2 - 1).max():.1e}")
''')
code("finding-sweep-differs",'''
# The sweep and the example series are both of the summation model. For the same strengths, do they agree?
print("Change in 7 Hz power during stimulation (%), and 10 Hz over 7 Hz power during stimulation")
for s, a in (("EyesClosed", 9.0), ("EyesOpen", 3.0)):
    b, d = D["series"]["BeforeStimulation"][s], D["series"]["DuringStimulation"][s]
    x, y = dcs.summation(a, 1.0)
    i, j = int(a * 2) - 1, 9
    print(f"  {s:11s} strengths {a:g} and 1: series {100 * (dcs.bin_power(d, 7) / dcs.bin_power(b, 7) - 1):.2f}, rebuilt model "
          f"{100 * (dcs.bin_power(y, 7) / dcs.bin_power(x, 7) - 1):.2f}, sweep {100 * (W[i, j] / B[i, j] - 1):.2f};  "
          f"series {dcs.bin_power(d, 10) / dcs.bin_power(d, 7):.5f}, sweep's StimulationFrequency {Q[i, j]:.5f}")
d = D["series"]["DuringStimulation"]["Task"] - D["series"]["BeforeStimulation"]["Task"]
on = D["series_t"][d > 1e-9]
print(f"Added response in the task-engaged series: first at {on[0]:.4f} s, largest {d.max():.3f}")
print("Rebuilt model against the series, RMS difference with t.exp(-0.2t) and t.exp(-0.01t):",
      {s: [round(float(np.sqrt(np.mean((dcs.summation(a, 1.0, k=k)[1] - D['series']['DuringStimulation'][s]) ** 2))), 3) for k in (0.2, 0.01)]
       for s, a in (("EyesClosed", 9.0), ("EyesOpen", 3.0), ("Task", 0.6))})
''')
res("CHECK4")

md('''## Static summation model

### static-osc-strength-endogenous

> the strongest enhancement occurred for an intermediate level of oscillation strength

The change in power at the oscillation frequency against oscillation strength, in the deposited sweep.''')
code("claim:static-osc-strength-endogenous",'''
change = {"(i) percent of power before": 100 * (W - B) / B, "(iii) raw difference": W - B}
for name, c in change.items():
    k = c.argmax(axis=0)
    inside = (k > 0) & (k < 99) & (c[0] < c.max(axis=0)) & (c[-1] < c.max(axis=0))
    j = 19
    print(f"{name}: at stimulation strength {STIM[j]:.1f}, {c[0, j]:.4g} at oscillation strength {OSC[0]}, largest {c[k[j], j]:.4g} at "
          f"{OSC[k[j]]}, {c[-1, j]:.4g} at {OSC[-1]}; maximum strictly inside and both ends lower: {bool(inside[j])}")
    print(f"   over all {len(STIM)} stimulation strengths it holds for {inside.sum()}; not for {STIM[~inside].round(1).tolist() if inside.any() else 'all'}")
print("(ii) total power of the spectrum: the sweep holds peak powers only, so it cannot be formed.")
fig, ax = plt.subplots(1, 2, figsize=(9, 3))
for a, x, y, lab in ((ax[0], OSC, change["(i) percent of power before"][:, 19], "Oscillation strength (stimulation 2)"),
                     (ax[1], STIM, change["(i) percent of power before"][19], "Stimulation strength (oscillation 10)")):
    a.plot(x, y, color=BLUE); a.set_xlabel(lab); a.set_ylabel("Change in 7 Hz power (%)"); a.set_ylim(0)
    print(f"plotted {lab}: {y.min():.2f} to {y.max():.2f} %")
plt.tight_layout(); plt.show()
''')
res("static-osc-strength-endogenous")
md('''### static-osc-strength-stimulation

> The power at stimulation frequency (green line) decreases with increasing oscillation strength as stimulation effect is observed in a restricted range of phases.

The sweep's `StimulationFrequency` is the normalized power at 10 Hz. The record does not say by what it is normalized, so the readings of the normalisation are also run on the rebuilt model.''')
code("claim:static-osc-strength-stimulation",'''
step = np.diff(Q, axis=0)
print(f"Deposited, stimulation strength 2.0: {Q[0, 19]:.4f} at oscillation strength 0.5, {Q[-1, 19]:.6f} at 50; steps that increase {(step[:, 19] > 0).sum()} of 99")
print(f"Deposited, all strengths: never increases for {(step <= 0).all(axis=0).sum()} of 100, lower at the strongest for {(Q[-1] < Q[0]).sum()} of 100")
grid = [0.5, 1, 2, 3, 5, 7, 10, 15, 20, 30, 50]
out = []
for a in grid:
    x, y = dcs.summation(a, 2.0)
    P = np.abs(np.fft.rfft(y)) ** 2
    out.append((P[50] / dcs.bin_power(x, 7), P[50] / P.sum(), P[50]))
out = pd.DataFrame(out, index=grid, columns=["(i) over 7 Hz before", "(ii) over total", "(iii) raw"])
print("\\nRebuilt model, stimulation strength 2, power at 10 Hz during stimulation:")
print(out.to_string(float_format=lambda v: f"{v:.3g}"))
print("Steps that increase:", (out.diff().iloc[1:] > 0).sum().to_dict(), " Spearman:", {c: round(stats.spearmanr(grid, out[c])[0], 2) for c in out})
''')
res("static-osc-strength-stimulation")
md('''### static-stim-strength

> As stimulation strength increases, the power at oscillation frequency increases until the strength relative to oscillation strength is high enough to cause increase in power at stimulation frequency. Beyond this, the increase in power at oscillation frequency is minimal, and power at stimulation frequency increases monotonically.''')
code("claim:static-stim-strength",'''
one = (np.diff(Q, axis=1) >= 0).all(axis=1)
print(f"(1) 10 Hz power never decreases with stimulation strength: oscillation strength 10 {bool(one[19])} ({Q[19, 0]:.2g} to {Q[19, -1]:.3f}); all strengths {one.sum()} of 100")
for name, c in change.items():
    k = c.argmax(axis=1)
    lower, upper = c[:, 49] - c[:, 0], c[:, 99] - c[:, 49]
    two = (k < 99) | (upper < lower)
    print(f"(2) {name}: oscillation strength 10: {c[19, 0]:.4g} at stimulation 0.1, largest {c[19, k[19]]:.4g} at {STIM[k[19]]:.1f}, {c[19, 99]:.4g} at 10; "
          f"holds {bool(two[19])}; all strengths {two.sum()} of 100, by a maximum before the end {(k < 99).sum()}")
''')
res("static-stim-strength")
md('''### static-state-dependence

> In the eyes-closed state, stimulation-induced changes are minimal. In the eyes-open state, the stimulation-induced change is still constrained by the endogenous frequency. In the task-engaged state, stimulation produces change at all phases resulting in entrainment.''')
code("claim:static-state-dependence",'''
def states(series):
    r = {}
    for s, (x, y) in series.items():
        p = {hz: (dcs.bin_power(x, hz), dcs.bin_power(y, hz)) for hz in (7, 10)}
        r[s] = {"7 Hz change %": 100 * (p[7][1] / p[7][0] - 1), "added 7 Hz": p[7][1] - p[7][0], "added 10 Hz": p[10][1] - p[10][0],
                "10 Hz over 7 Hz": p[10][1] / p[7][1]}
    r = pd.DataFrame(r).T
    parts = (r["7 Hz change %"]["EyesClosed"] < r["7 Hz change %"]["EyesOpen"], r["added 7 Hz"]["EyesOpen"] > r["added 10 Hz"]["EyesOpen"],
             r["10 Hz over 7 Hz"].idxmax() == "Task")
    return r, [bool(q) for q in parts]
r, parts = states({s: (D["series"]["BeforeStimulation"][s], D["series"]["DuringStimulation"][s]) for s in ("EyesClosed", "EyesOpen", "Task")})
print("(a) deposited series\\n", r.to_string(float_format=lambda v: f"{v:.3g}"), "\\n parts (1), (2), (3):", parts)
for k in (0.2, 0.01):
    r, parts = states({s: dcs.summation(a, 1.0, k=k) for s, a in (("EyesClosed", 4.6), ("EyesOpen", 1.5), ("Task", 0.33))})
    print(f"(b) rebuilt, amplitudes 4.6, 1.5, 0.33, response t.exp(-{k}t)\\n", r.to_string(float_format=lambda v: f"{v:.3g}"), "\\n parts:", parts)
print("\\nShare of the 50 stimulation cycles in which the series changes at all, and of the time with a response in the task-engaged series:")
resp = (D["series"]["DuringStimulation"]["Task"] - D["series"]["BeforeStimulation"]["Task"]) > 1e-9
for s in ("EyesClosed", "EyesOpen", "Task"):
    e = np.abs(D["series"]["DuringStimulation"][s] - D["series"]["BeforeStimulation"][s]) > 1e-9
    print(f"  {s:11s} {np.mean([c.any() for c in np.array_split(e, 50)]):.2f}  {e.sum() / resp.sum():.2f}")
''')
res("static-state-dependence")

md('''## Network model

The deposited spectra. The columns are task-engaged, eyes-open and eyes-closed (the record's description), checked above against the series.''')
code(None,'''
NF, NS = D["net_f"], D["net_spectra"]
COL = {"task-engaged": 0, "eyes-open": 1, "eyes-closed": 2}
def peak(y, lo=0.3, hi=80):
    k = np.flatnonzero((NF >= lo) & (NF <= hi))
    i = k[np.argmax(y[k])]
    return NF[i], y[i]
def near(y, c, half):
    return y[np.abs(NF - c) <= half]
def index(a, b):
    return (b - a) / (b + a)
rows = []
for s, c in COL.items():
    home = peak(NS[0][:, c], 4)[0]
    for ep, name in enumerate(("before", "during", "after")):
        y = NS[ep][:, c]
        rows.append({"state": s, "epoch": name, "largest peak Hz": peak(y)[0], "its power": peak(y)[1], "largest above 4 Hz": peak(y, 4)[0],
                     "its power ": peak(y, 4)[1], "endogenous Hz (before)": home, "endogenous height": near(y, home, 1.5).max(),
                     "10 Hz height": near(y, 10, 0.2).max(), "10 +/- 1 Hz mean": near(y, 10, 1).mean()})
net = pd.DataFrame(rows)
print(net.round(2).to_string(index=False))
fig, axes = plt.subplots(1, 3, figsize=(10, 2.8), sharex=True)
for ax, s in zip(axes, ("eyes-closed", "eyes-open", "task-engaged")):
    for ep, (name, col) in enumerate((("before", BLUE), ("during", ORANGE), ("after", AQUA))):
        ax.plot(NF[NF < 20], NS[ep][NF < 20, COL[s]], color=col, label=name)
    ax.set_title(s); ax.set_xlabel("Frequency (Hz)")
axes[0].set_ylabel("Power (deposited units)"); axes[0].legend(frameon=False); plt.tight_layout(); plt.show()
print("plotted range of power, 0 to 20 Hz:", round(min(x[NF < 20].min() for x in NS), 3), "to", round(max(x[NF < 20].max() for x in NS), 1))
''')
md('''### network-eyes-closed

> During the eyes-closed state (blue trace), a strong oscillation is observed in the alpha frequency range. Stimulation onset does not alter the dynamics significantly.''')
code("claim:network-eyes-closed",'''
c, o = COL["eyes-closed"], COL["eyes-open"]
print("Largest peak, eyes-closed (Hz):", [round(peak(NS[e][:, c])[0], 2) for e in range(3)])
print("Modulation index at the endogenous peak, during and after stimulation")
for label, half in (("(a) peak height within 1.5 Hz", None), ("(b) mean within 1.5 Hz", 1.5), ("(b) mean within 3 Hz", 3), ("(b) mean within 0.6 Hz", 0.6)):
    v = {}
    for s in ("eyes-closed", "eyes-open"):
        home = peak(NS[0][:, COL[s]], 4)[0]
        h = [near(NS[e][:, COL[s]], home, 1.5).max() if half is None else near(NS[e][:, COL[s]], home, half).mean() for e in range(3)]
        v[s] = [index(h[0], h[1]), index(h[0], h[2])]
    print(f"  {label:30s} eyes-closed {v['eyes-closed'][0]:+.3f} {v['eyes-closed'][1]:+.3f}   eyes-open {v['eyes-open'][0]:+.3f} {v['eyes-open'][1]:+.3f}   "
          f"smaller in eyes-closed: {all(abs(a) < abs(b) for a, b in zip(v['eyes-closed'], v['eyes-open']))}")
''')
res("network-eyes-closed")
md('''### network-eyes-open

> We found enhancement both at the endogenous frequency and at the stimulation frequency.''')
code("claim:network-eyes-open",'''
home = peak(NS[0][:, o], 4)[0]
print(f"Endogenous peak before stimulation: {home:.2f} Hz")
for label, half, ten in (("(a) peak height", None, None), ("(b) 1.5 and 1 Hz", 1.5, 1), ("(b) 3 and 2 Hz", 3, 2), ("(b) 0.6 and 0.6 Hz", 0.6, 0.6)):
    e = [near(NS[k][:, o], home, 1.5).max() if half is None else near(NS[k][:, o], home, half).mean() for k in range(3)]
    s = [near(NS[k][:, o], 10, 0.2).max() if half is None else near(NS[k][:, o], 10, ten).mean() for k in range(3)]
    print(f"  {label:20s} endogenous {e[0]:.1f}, {e[1]:.1f}, {e[2]:.1f}   10 Hz {s[0]:.1f}, {s[1]:.1f}, {s[2]:.1f}   "
          f"all three increases: {e[1] > e[0] and s[1] > s[0] and e[2] > e[0]}")
print("Standard deviation of the eyes-open series: before %.3f, during %.3f, after, first half %.3f, second half %.3f" % (
    T[:5120, 2].std(), T[5120:10240, 2].std(), T[10240:12800, 2].std(), T[12800:, 2].std()))
''')
res("network-eyes-open")
md('''### network-task-engaged

> In this state, stimulation causes the network to oscillate at the stimulation frequency, which persists and decays in the epoch after stimulation.''')
code("claim:network-task-engaged",'''
t = COL["task-engaged"]
print("(1) largest peak before stimulation:", {s: round(peak(NS[0][:, k])[1], 1) for s, k in COL.items()})
for ep, name in ((1, "during"), (2, "after")):
    hz, y = peak(NS[ep][:, t], 4)
    print(f"({ep + 1}) {name}: largest peak above 4 Hz at {hz:.2f} Hz, power {y:.1f}; same bin before {NS[0][NF == hz, t][0]:.1f}; "
          f"mean within 1 Hz of 10 Hz {near(NS[ep][:, t], 10, 1).mean():.1f}, before {near(NS[0][:, t], 10, 1).mean():.1f}")
print("Standard deviation of the series: before %.3f, during %.3f, after, first half %.3f, second half %.3f" % (
    T[:5120, 1].std(), T[5120:10240, 1].std(), T[10240:12800, 1].std(), T[12800:, 1].std()))
''')
res("network-task-engaged")
md('''### network-no-thalamus and network-no-cortico-cortical (S1 Fig)

> With thalamic interactions absent, no endogenous alpha oscillation was generated, and stimulation produced an increase in power at stimulation frequency in the eyes-open and task-engaged states without any outlasting effect.

> Spectral dynamics of the model with cortico-cortical interactions absent revealed a lack of outlasting stimulation effects.

The record holds no simulation without a loop, so the model is rebuilt from the Methods and Table 2. The criterion sets a condition first: the full model must show the eyes-open enhancement (more power at the endogenous peak and at 10 Hz during stimulation, and at the endogenous peak after it) under the same choices. The deposited eyes-open simulation shows it. "Higher" is judged over eight repetitions with a one-sided Wilcoxon signed-rank test at p < 0.05, so that a chance difference between noisy epochs does not count (a choice made here).''')
code(None,'''
FULL = [(-0.5, 0.85, 0.27), (-0.5, 0.85, 0.0)]
LESION = {"network-no-thalamus": (0.0, 0.85), "network-no-cortico-cortical": (-0.5, 0.0)}
jobs = []
for claim, (g1, g2) in LESION.items():
    lesion = [(g1, g2, i) for i in (0.27, 0.0, 0.5)]
    for k in range(5):
        seed = dcs.claim_seed(claim, 1000 * k)
        cond = FULL + lesion if k == 0 else FULL
        jobs.append(((claim, "(a) 1 ms steps, N 100"), seed, cond, dict(n=100)))
        jobs.append(((claim, "(b) 0.2 ms at dt 0.1 ms, N 100"), seed, cond, dict(n=100, dt=0.1)))
    seed = dcs.claim_seed(claim)
    jobs.append(((claim, "(a) 1 ms steps, N 300"), seed, FULL, dict(n=300)))
    for w in (5, 10, 25, 50):
        jobs.append(((claim, f"not the paper's: {w} ms per phase"), seed, FULL + [(-0.5, 0.85, 0.5)] + lesion, dict(n=100, width=w)))
jobs.sort(key=lambda j: -("dt" in j[3]) * len(j[2]))
clock = time.time()
with ProcessPoolExecutor(4) as pool:
    sims = pd.DataFrame([r for rows in pool.map(dcs.run_job, jobs, chunksize=1) for r in rows])
sims["claim"], sims["pulse"] = sims.job.str[0], sims.job.str[1]
print(f"{len(jobs)} simulations in {time.time() - clock:.0f} s")
def up(x, i, j=0):
    return stats.wilcoxon(x[i] - x[j], alternative="greater").pvalue
def full_ok(r):
    return up(r.end, 1) < 0.05 and up(r.ten, 1) < 0.05 and up(r.end, 2) < 0.05
def show(r):
    e, s = [x.mean() for x in r.end], [x.mean() for x in r.ten]
    return (f"peak {r.peak_hz:5.2f} Hz, sd {r.sd:.3f}; endogenous x{e[1] / e[0]:.2f} during, x{e[2] / e[0]:.2f} after; 10 Hz x{s[1] / s[0]:.2f} during, "
            f"x{s[2] / s[0]:.2f} after; p {up(r.end, 1):.3f}, {up(r.ten, 1):.3f}, {up(r.end, 2):.3f}")
home = peak(NS[0][:, o], 4)[0]
e, s = [near(NS[k][:, o], home, 1.5).max() for k in range(3)], [near(NS[k][:, o], 10, 0.2).max() for k in range(3)]
print(f"Deposited eyes-open simulation: endogenous x{e[1] / e[0]:.2f} during, x{e[2] / e[0]:.2f} after; 10 Hz x{s[1] / s[0]:.1f} during, x{s[2] / s[0]:.1f} after")
def precondition(claim):
    q = sims[(sims.claim == claim) & (sims.g1 == -0.5) & (sims.g2 == 0.85) & sims.pulse.str.startswith("(")].sort_values(["pulse", "input", "seed"])
    first = dcs.claim_seed(claim)
    print("Full model, power relative to before stimulation, p for: endogenous during, 10 Hz during, endogenous after")
    for _, r in q.iterrows():
        print(f"  {r.pulse:32s} input {r.input:.2f} seed +{r.seed - first:<5d}{show(r)}  shown: {full_ok(r)}")
    print("  condition met in", sum(full_ok(r) for _, r in q.iterrows()), "of", len(q), "runs")
def lesions(claim):
    g1, g2 = LESION[claim]
    q = sims[(sims.claim == claim) & (sims.g1 == g1) & (sims.g2 == g2)].sort_values(["pulse", "input"])
    print("\\nWithout the loop (claim's seed), for information:")
    for _, r in q.iterrows():
        near_before = [abs(x[2].mean() - x[0].mean()) < abs(x[2].mean() - x[1].mean()) for x in (r.end, r.ten)]
        print(f"  {r.pulse:34s} input {r.input:.2f}: {show(r)}; peak before {r.peak_before:.2g}; after closer to before (endogenous, 10 Hz): {near_before}")
''')
code("claim:network-no-thalamus",'''
precondition("network-no-thalamus")
lesions("network-no-thalamus")
''')
res("network-no-thalamus")
code("claim:network-no-cortico-cortical",'''
precondition("network-no-cortico-cortical")
lesions("network-no-cortico-cortical")
''')
code("finding-network-pulse",'''
# What pulse would the full model need? Longer pulses than the paper states, at the paper's amplitude.
q = sims[(sims.claim == "network-no-cortico-cortical") & (sims.g1 == -0.5) & (sims.g2 == 0.85)]
q = q[(q.seed == dcs.claim_seed("network-no-cortico-cortical")) & (q.pulse.str.startswith("not") | q.pulse.str.startswith("(a) 1 ms steps, N 100"))]
for _, r in q.sort_values(["input", "pulse"]).iterrows():
    print(f"input {r.input:.2f}  {r.pulse:34s} {show(r)}")
print("Deposited series before stimulation: mean and sd", {s: (round(T[:5120, k + 1].mean(), 2), round(T[:5120, k + 1].std(), 3)) for s, k in COL.items()})
print("Rebuilt full model before stimulation, by input:", {i: (round(g["mean"].mean(), 2), round(g.sd.mean(), 3)) for i, g in q.groupby("input")})
''')
res("network-no-cortico-cortical")

md('''## ECoG: modulation indices

Every combination of the readings the claims file lists is run: the unit of the tests (O1), the endogenous peak (O2) and the band width (O3). The paper does not say whether the bins at the edge of a band belong to it, so both are run ("open" leaves them out, as the deposited MIs do; "closed" keeps them). The first reading of each is the main one. `rule` applies Rule R or Rule A of the claims file as written.''')
code(None,'''
EXPECT = {("P001", "end", 1): (0.011, 0.01, -0.0042, 0.013), ("P001", "stim", 1): (0.034, 0.011, 0.0414, 0.011),
          ("P001", "end", 2): (0.0279, 0.0117, -0.031, 0.011), ("P001", "stim", 2): (-0.0017, 0.010, 0.030, 0.010),
          ("P005", "end", 1): (-0.006, 0.016, 0.034, 0.011), ("P005", "end", 2): (-0.071, 0.016, 0.035, 0.012),
          ("P005", "stim", 1): (-0.031, 0.015, -0.023, 0.010), ("P005", "stim", 2): (-0.048, 0.014, 0.010, 0.010),
          ("P008", "end", 1): (0.046, 0.014, 0.041, 0.010), ("P008", "stim", 1): (0.083, 0.017, 0.061, 0.020),
          ("P008", "stim", 2): (0.043, 0.015, -0.014, 0.013)}      # the claims file: mean and tolerance, EC then EO
def table(person, band, epoch, extra=False, skip=None):
    """All readings: one row per combination. extra adds the per-electrode peak, which the claims file does not list."""
    p, rows = dcs.PEOPLE.index(person), []
    peaks = ["-"] if band == "stim" else ["a", "b", "c"] + (["d"] if p == 0 else [])
    peaks = ["e"] if extra else peaks
    for o2, o3, edges, o1 in itertools.product(peaks, "abc", ("open", "closed"), "abc"):
        m = {}
        for s in dcs.STATES:
            c = 10.0 if band == "stim" else dcs.endogenous(D, p, o2, s)
            x = dcs.mi(D, p, s, epoch, c, dcs.HALF[o3][band], edges)
            if skip is not None:
                x = np.delete(x, skip, axis=1)
            m[s] = dcs.units(x, o1)
        rows.append({"O1": o1, "O2": o2, "O3": o3, "edges": edges, **dcs.compare(m["EC"], m["EO"])})
    return pd.DataFrame(rows)
SIGNS = {"+": lambda m, p: (p < 0.05) & (m > 0), "-": lambda m, p: (p < 0.05) & (m < 0), "0": lambda m, p: p >= 0.05, None: lambda m, p: p == p}
def rule_r(t, key, ec, eo, diff):
    x = EXPECT[key]
    t["tests"] = SIGNS[ec](t.ec, t.p_ec) & SIGNS[eo](t.eo, t.p_eo) & (True if diff is None else (t.p_diff < 0.05) == diff)
    t["in tol"] = ((t.ec - x[0]).abs() <= x[1]) & ((t.eo - x[2]).abs() <= x[3])
    t["rule R"] = t.tests & t["in tol"]
    return t
FMT = {k: "{:+.4f}".format for k in ("ec", "eo")} | {k: "{:.4f}".format for k in ("ec_sem", "eo_sem", "p_ec", "p_eo", "p_diff", "p_paired")}
def report(person, band, epoch, ec, eo, diff):
    key = (person, band, epoch)
    p = dcs.PEOPLE.index(person)
    print(f"{person}, {'endogenous' if band == 'end' else '10 Hz'}, {['', 'during', 'after'][epoch]}; EC eyes-closed, EO {dcs.STATE_NAMES[p, 'EO']}")
    print("paper: EC %.4f +/- %.4f, EO %.4f +/- %.4f" % EXPECT[key])
    t = rule_r(table(*key), key, ec, eo, diff)
    print(t.to_string(index=False, formatters=FMT))
    dep = dcs.compare(*(dcs.units(D["deposited"][p, s, band, epoch], "a") for s in dcs.STATES))
    print("\\ndeposited MIs, every trial and electrode:", {k: round(float(v), 4) for k, v in dep.items()})
    if band == "end":
        e = rule_r(table(*key, extra=True), key, ec, eo, diff)
        e = e[(e.O1 == "a") & (e.O3 == "a")]
        print("per-electrode peak (not in the claims file, not judged):\\n", e.to_string(index=False, formatters=FMT))
    if person == "P005":
        q = rule_r(table(*key, skip=3), key, ec, eo, diff)
        print("electrode 4 left out, main readings:\\n", q[(q.O1 == "a") & (q.O3 == "a") & q.O2.isin(["a", "-"])].to_string(index=False, formatters=FMT))
        print("electrode 4 left out: combinations that meet rule R", int(q["rule R"].sum()), "of", len(q))
    main = t[(t.O1 == "a") & (t.O3 == "a") & t.O2.isin(["a", "-"])]
    print(f"\\nRule R met by {t['rule R'].sum()} of {len(t)} combinations; tests alone by {t.tests.sum()}; by unit O1:",
          t.groupby("O1")["rule R"].sum().to_dict(), "; by band O3:", t.groupby("O3")["rule R"].sum().to_dict())
    print("Main readings meet it:", dict(zip(main.edges, main["rule R"])))
    ok = t["rule R"].any()
    print("Outcome by rule R:", "reproduced" if ok else "partially reproduced" if t.tests.any() else "not reproduced")
    return t
fig, axes = plt.subplots(2, 3, figsize=(10, 4.8), sharex=True)
top = 0
for p, person in enumerate(dcs.PEOPLE):
    for r, s in enumerate(dcs.STATES):
        for ep, (name, col) in enumerate((("before", BLUE), ("during", ORANGE), ("after", AQUA))):
            y = np.nanmean(D["spectra"][s][p][:, :196, :, ep], axis=(0, 2))
            axes[r, p].plot(f[:196], y / 1e3, color=col, label=name); top = max(top, y.max())
        axes[r, p].set_title(f"{person} {dcs.STATE_NAMES[p, s]}"); axes[r, p].set_ylim(0)
        axes[r, p].axvline(10, color="#bbbbbb", lw=1, zorder=0)
for a in axes[1]: a.set_xlabel("Frequency (Hz)")
for a in axes[:, 0]: a.set_ylabel("Mean power (1000, file units)")
axes[0, 0].legend(frameon=False); plt.tight_layout(); plt.show()
print(f"Mean spectra (as Figure 4A), 0.5 to 20 Hz, largest value {top:.0f}; grey line at 10 Hz")
''')
Q={
"p001-stimulation-during":("During stimulation, activity was enhanced at the stimulation frequency of 10 Hz (eyes closed: MI = 0.034 ± 0.011; p = 0.002; task: MI = 0.0414 ± 0.011; p <0.001; one sample t tests)",'"P001", "stim", 1, "+", "+", None'),
"p001-endogenous-after":("After stimulation, the peak at the endogenous frequency was enhanced in the eyes-closed state (MI = 0.0279 ± 0.0117; p = 0.018) but decreased in the task-engaged state (MI = -0.031 ± 0.011; p = 0.006).",'"P001", "end", 2, "+", "-", True'),
"p001-stimulation-after":("the peak at the stimulation frequency was increased in the task-engaged state (MI = 0.030 ± 0.010; p = 0.002) but not in the eyes-closed state (MI = -0.0017 ± 0.010; p = 0.867).",'"P001", "stim", 2, "0", "+", True'),
"p005-endogenous-during":("both during stimulation (eyes-open: MI = 0.034 ± 0.011; p = 0.002; eyes-closed: MI = -0.006 ± 0.016; p = 0.693; one sample t tests; difference: p = 0.04; two sample t test)",'"P005", "end", 1, "0", "+", True'),
"p005-endogenous-after":("after stimulation (eyes-open: MI = 0.035 ± 0.012; p = 0.006; eyes-closed: MI = -0.071 ± 0.016; p < 0.001; difference: p < 0.001).",'"P005", "end", 2, "-", "+", True'),
"p005-stimulation-during":("The power at the stimulation frequency either decreased or did not change both during stimulation (eyes-open: MI = -0.023 ± 0.010; p = 0.031; eyes-closed: MI = -0.031 ± 0.015; p = 0.043)",'"P005", "stim", 1, "-", "-", None'),
"p005-stimulation-after":("after stimulation (eyes-open: MI = 0.010 ± 0.001; p = 0.280; eyes-closed: MI = -0.048 ± 0.014; p < 0.001).",'"P005", "stim", 2, "-", "0", None'),
"p008-endogenous-during":("During stimulation, the power increased at the endogenous frequency (eyes-closed state: MI = 0.046 ± 0.014; p = 0.001; eyes-open state: MI = 0.041 ± 0.010; p < 0.001, one sample t tests; difference: p = 0.802; two sample t test)",'"P008", "end", 1, "+", "+", False'),
"p008-stimulation-during":("increased again at the stimulation frequency (eyes-closed state: MI = 0.083 ± 0.017; p < 0.001; eyes-open state: MI = 0.061 ± 0.020; p = 0.002; difference: p = 0.397).",'"P008", "stim", 1, "+", "+", False'),
"p008-stimulation-after":("After stimulation, there was only a significant modulation of the power at the stimulation frequency, which was state-dependent (eyes-closed state: MI = 0.043 ± 0.015; p = 0.005; eyes-open state: MI = -0.014 ± 0.013; p = 0.282, difference p = 0.005).",'"P008", "stim", 2, "+", "0", True'),
}
def rr(k): md(f"### {k}\n\n> {Q[k][0]}"); code("claim:"+k,f"t = report({Q[k][1]})"); res(k)
rr("p001-stimulation-during")
md('''### p001-endogenous-during

> but not at the endogenous frequency (eyes closed: MI = 0.011 ± 0.01; p = 0.275; task: MI = -0.0042 ± 0.013; p = 0.747)

A claim of absence: Rule A, judged on the main readings alone.''')
code("claim:p001-endogenous-during",'''
def absence(person, band, epoch, columns):
    t = table(person, band, epoch)
    key = (person, band, epoch)
    if key in EXPECT:
        t = rule_r(t, key, "0", "0", None).drop(columns=["tests", "rule R"])
    print(t.to_string(index=False, formatters=FMT))
    main = t[(t.O1 == "a") & (t.O3 == "a") & t.O2.isin(["a", "-"])]
    print(f"\\n{person} {band} epoch {epoch}, main readings:\\n", main.to_string(index=False, formatters=FMT))
    p = dcs.PEOPLE.index(person)
    dep = dcs.compare(*(dcs.units(D["deposited"][p, s, band, epoch], "a") for s in dcs.STATES))
    print("deposited MIs, every trial and electrode:", {k: round(float(v), 4) for k, v in dep.items()})
    print("No effect at p < 0.05 in", columns, "under the main readings:", bool((main[columns] >= 0.05).all().all()),
          "; combinations with an effect:", int((t[columns] < 0.05).any(axis=1).sum()), "of", len(t))
absence("P001", "end", 1, ["p_ec", "p_eo"])
''')
res("p001-endogenous-during")
md('''### p001-no-state-difference-during

> We found no difference in power modulation as a function of state (endogenous frequency: p = 0.354, stimulation frequency: p = 0.650).

A claim of absence: Rule A on the two two-sample t tests.''')
code("claim:p001-no-state-difference-during",'''
absence("P001", "end", 1, ["p_diff"])
absence("P001", "stim", 1, ["p_diff"])
''')
res("p001-no-state-difference-during")
md('''### p001-peak-shift-during and p001-peak-shift-after

> in only the task-engaged state, there was an acceleration of oscillation frequency from the endogenous peak (7.1 Hz) toward 10 Hz with a median peak frequency at 9 Hz ( p = 0.010; Wilcoxon rank-sum test)

> The shift in peak frequency persisted at a median of 8.95 Hz ( p = 0.014) in the task-engaged state.''')
code(None,'''
def spectra_units(x, o1):
    """Spectra of P001 per unit: x is trial x frequency x electrode."""
    if o1 == "a":
        y = np.moveaxis(x, 1, 2).reshape(-1, x.shape[1])
        return y[~np.isnan(y[:, 0])]
    return np.nanmean(x, axis=0).T if o1 == "b" else np.nanmean(x, axis=2)
def shift(lo, hi, o1):
    g = f[:196]
    row = {"range": f"{lo:g}-{hi:g}", "O1": o1}
    for s, tag in (("EC", "EC"), ("EO", "task")):
        k = [np.array([dcs.local_max(g, y, lo, hi) for y in spectra_units(D["spectra"][s][0][:, :196, :, e], o1)]) for e in range(3)]
        k = [v[~np.isnan(v)] for v in k]
        row |= {f"{tag} before": np.median(k[0]), f"{tag} during": np.median(k[1]), f"{tag} after": np.median(k[2]),
                f"{tag} p during": stats.ranksums(k[1], k[0]).pvalue, f"{tag} p after": stats.ranksums(k[2], k[0]).pvalue}
    return row
main_shift = pd.DataFrame([shift(lo, hi, o1) for lo, hi in ((5.6, 11), (4, 20)) for o1 in "abc"])
scan = pd.DataFrame([shift(lo, hi, o1) for lo in np.arange(4, 8.6, 0.5) for hi in (10, 11, 12, 13, 15, 20) for o1 in "abc"])
''')
code("claim:p001-peak-shift-during",'''
print("Median peak frequency (Hz) and rank-sum p against before stimulation; expected 7.1 before and 9 during (task-engaged)")
print(main_shift.round(4).to_string(index=False))
g = f[:196]
print("\\nWhat 7.1 Hz is: (x) the task-engaged medians before, above; (y) peak of the average task-engaged spectrum, by range:",
      [dcs.local_max(g, np.nanmean(D["spectra"]["EO"][0][:, :196, :, 0], axis=(0, 2)), lo, hi) for lo, hi in ((5.6, 11), (4, 20))],
      "; (z) peak over both states:", dcs.endogenous(D, 0, "a"))
print("Not listed: median over electrodes of the eyes-closed peaks", np.median(dcs.endogenous(D, 0, "e")).round(2))
ok = (main_shift["task p during"] < 0.05) & (main_shift["task during"] > main_shift["task before"])
print("\\nReadings with a significant upward shift in the task-engaged state during stimulation:", int(ok.sum()), "of", len(main_shift))
ok = (scan["task p during"] < 0.05) & (scan["task during"] > scan["task before"])
print(f"Other search ranges (from 4 to 8.5 Hz, up to 10 to 20 Hz, three units): {int(ok.sum())} of {len(scan)}; smallest p",
      round(scan["task p during"].min(), 3), "; medians during", scan["task during"].min().round(2), "to", scan["task during"].max().round(2))
print("10 Hz power during against before, task-engaged: see p001-stimulation-during.")
''')
res("p001-peak-shift-during")
code("claim:p001-peak-shift-after",'''
v = main_shift[["range", "O1", "task before", "task after", "task p after", "EC before", "EC after", "EC p after"]].copy()
v["in tolerance"] = (v["task after"] - 8.95).abs() <= 0.895
v["test"] = (v["task p after"] < 0.05) & (v["task after"] > v["task before"])
v["reproduced"] = v["in tolerance"] & v.test
print("Expected median 8.95 +/- 0.895 Hz after stimulation, p < 0.05 against before")
print(v.round(4).to_string(index=False))
w = (scan["task p after"] < 0.05) & (scan["task after"] > scan["task before"])
z = w & ((scan["task after"] - 8.95).abs() <= 0.895)
print(f"Other search ranges: test holds in {int(w.sum())} of {len(scan)}, with the median in tolerance in {int(z.sum())}; by unit", scan[z].groupby("O1").size().to_dict())
''')
res("p001-peak-shift-after")
for k in list(Q)[1:]: rr(k)
md('''### p008-endogenous-after

> After stimulation, there was only a significant modulation of the power at the stimulation frequency

A claim of absence: Rule A on the two one-sample t tests. The two-sample test is reported and not judged.''')
code("claim:p008-endogenous-after",'''
absence("P008", "end", 2, ["p_ec", "p_eo"])
''')
res("p008-endogenous-after")
md('''### figs5-local-enhancement

> During stimulation, the power at stimulation frequency was enhanced very close to stimulation electrodes (<20 mm) while there was no change at longer distances (>20 mm).''')
code("claim:figs5-local-enhancement",'''
def by_distance(o3, edges, pool, people=(0, 1, 2), dist=None, skip4=False):
    x, y = [], []
    for p in people:
        for s in pool:
            m = dcs.mi(D, p, s, 1, 10.0, dcs.HALF[o3]["stim"], edges)
            r = (dist or DIST)[s][p]
            k = ~np.isnan(m)
            if skip4 and p == 1:
                k[:, 3] = False
            x.append(r[k]); y.append(m[k])
    return np.concatenate(x), np.concatenate(y)
def line(x, y):
    a, b = y[x < 20], y[x > 20]
    return {"n <20": len(a), "MI <20": a.mean(), "p <20": stats.ttest_1samp(a, 0).pvalue, "n >20": len(b), "MI >20": b.mean(),
            "p >20": stats.ttest_1samp(b, 0).pvalue, "p between": stats.ttest_ind(a, b).pvalue, "at 20": int((x == 20).sum())}
both, one = ("EC", "EO"), ("EC",)
t = pd.DataFrame([{"states": n, "O3": o3, "edges": e, **line(*by_distance(o3, e, pool))}
                  for n, pool in (("(a) both", both), ("(b) eyes-closed", one)) for o3 in "abc" for e in ("open", "closed")])
g = {k: "{:.1e}".format for k in ("p <20", "p between")} | {k: "{:+.4f}".format for k in ("MI <20", "MI >20")}
print(t.to_string(index=False, formatters=g, float_format=lambda v: f"{v:.3f}"))
print("\\nCombinations that meet the criterion:", int(((t["MI <20"] > 0) & (t["p <20"] < 0.05) & (t["p >20"] >= 0.05)).sum()), "of", len(t))
print("\\nBy participant, both states, main band:")
print(pd.DataFrame([{"who": q, **line(*by_distance("a", "open", both, (p,)))} for p, q in enumerate(dcs.PEOPLE)]).to_string(index=False, formatters=g, float_format=lambda v: f"{v:.3f}"))
naive = {s: [] for s in both}
for p in range(3):
    r = D["distance_rows"][p]; r = r[~np.isnan(r).all(axis=1)]; n = len(D["spectra"]["EC"][p])
    naive["EC"].append(r[:n]); naive["EO"].append(r[n:])
print("Distance rows taken in file order:", {k: round(float(v), 4) for k, v in line(*by_distance("a", "open", both, dist=naive)).items()})
print("P005 electrode 4 left out:", {k: round(float(v), 4) for k, v in line(*by_distance("a", "open", both, skip4=True)).items()})
x, y = by_distance("a", "open", both)
edges_mm = np.arange(7.5, 95, 5)
bins = pd.DataFrame({"mm": np.digitize(x, edges_mm) * 5 + 5, "mi": y}).groupby("mm").mi.agg(["mean", "sem", "size"])
print("\\nMean MI per 5 mm bin (centre):"); print(bins.round(4).T.to_string())
fig, ax = plt.subplots(figsize=(6.5, 3))
ax.axhline(0, color="#bbbbbb", lw=1); ax.axvline(20, color="#bbbbbb", lw=1, ls="--")
ax.errorbar(bins.index, bins["mean"], bins["sem"], fmt="o", ms=7, color=BLUE, lw=1.5)
ax.set_xlabel("Distance from the stimulated pair (mm)"); ax.set_ylabel("MI at 10 Hz, during")
plt.tight_layout(); plt.show()
print(f"plotted: means {bins['mean'].min():.3f} to {bins['mean'].max():.3f}, bars are standard errors, largest distance {x.max():.1f} mm")
# Could it be what is left of the stimulation artifact? Its harmonics would then rise near the electrodes as well.
print("\\nPower during over before stimulation at the harmonics, relative to the neighbouring bins (2 Hz away), median over pairs:")
for hz in (30, 40, 50, 60):
    q = {True: [], False: []}
    for p in range(3):
        for s in both:
            z = D["spectra"][s][p]
            i = int(np.argmin(np.abs(f - hz)))
            rel = z[:, i] / (0.5 * (z[:, i - 2] + z[:, i + 2]))
            v = rel[..., 1] / rel[..., 0]
            for near20 in (True, False):
                k = ~np.isnan(v) & ((DIST[s][p] < 20) == near20)
                q[near20].append(v[k])
    a, b = np.concatenate(q[True]), np.concatenate(q[False])
    print(f"  {hz} Hz: within 20 mm {np.median(a):.3f}, further {np.median(b):.3f}, rank-sum p {stats.ranksums(a, b).pvalue:.3f}")
''')
res("figs5-local-enhancement")
md('''## Blocked without a test: artifact-suppression

> Spectra of the same waveform after artifact suppression confirming the effectiveness of the algorithm. The only remaining exogenous peak is at 60 Hz, caused by electric line noise.''')
code("claim:artifact-suppression",'''
print("Files of the record:", list(dcs.MD5))
print("Variables: spectra", [x.shape for x in D["raw"]["EC"]], ", distances, MIs, and the two models; no recorded voltage.")
print("Series in the file, all simulated:", D["net_series"].shape, D["series_t"].shape)
''')
res("artifact-suppression")
res("SUMMARY")
E
cat > $TMPDIR/b/build.py <<'E'
import sys,re,nbformat as nb,hashlib
sys.path.insert(0,sys.argv[1]); from cells import C
from texts import T
out=[]
for i,(k,t,s) in enumerate(C):
    if k=='res':
        s=T.get(t); 
        if s is None: print('no text',t); continue
        c=nb.v4.new_markdown_cell(s.strip())
    elif k=='md': c=nb.v4.new_markdown_cell(s)
    else:
        c=nb.v4.new_code_cell(s); 
        if t: c.metadata['tags']=[t]
    c['id']=hashlib.md5(f'{i}'.encode()).hexdigest()[:8]; out.append(c)
n=nb.v4.new_notebook(cells=out,metadata={'kernelspec':{'display_name':'Python 3','language':'python','name':'python3'}})
nb.validate(n); nb.write(n,sys.argv[2])
E
echo 'T={}' > $TMPDIR/b/texts.py
cat > $TMPDIR/b/runnb.py <<'E'
import sys,nbformat as nb,time
from nbclient import NotebookClient
n=nb.read(sys.argv[1],4); t=time.time(); 
try: NotebookClient(n,timeout=3000,kernel_name='python3',resources={'metadata':{'path':sys.argv[2]}}).execute()
finally:
    with open(sys.argv[3],'w') as h:
        for c in n.cells:
            if c.cell_type=='code':
                h.write('\n######## '+str(c.metadata.get('tags'))+'\n')
                for o in c.outputs: h.write(o.get('text') or '\n'.join(o.get('traceback',[])) or '[fig]\n')
    nb.write(n,sys.argv[4]); print('sec',time.time()-t)
E
E=$PWD; cd $TMPDIR/b; P=$TMPDIR/v/bin; $P/python build.py $PWD dev.ipynb | wc -l; PATH=$P:$PATH $P/python runnb.py dev.ipynb $E out.txt ex.ipynb 2>&1 | tail -15; wc out.txt; date -u; rm -rf $E/__pycache__
```

```
32
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
sec 295.7323865890503
  1156  17405 116135 out.txt
Sun Dec 27 03:31:28 UTC 2026
Shell cwd was reset to
```

**Agent**

The whole notebook ran end to end in 5 minutes with no errors. Reading the outputs before writing any conclusions.

**Agent calls Bash**

```bash
cd $TMPDIR/b; n=$(grep -n "claim:p001-stimulation-during" out.txt | cut -d: -f1); head -$((n-1)) out.txt | head -c 29000
```

```
######## None
Read CompleteDataset.mat of record 45811 with MD5 a263310fe18a6b27208d067f5c7ee4ab

######## ['sanity']
Spectra, trial x frequency x electrode x epoch:
  P001 eyes-closed   (14, 256, 12, 3)  power 188 to 3.306e+04  all-zero trial and electrode pairs 8  pairs used 160  other zeros 0
  P005 eyes-closed   (9, 256, 16, 3)  power 88.3 to 6.466e+04  all-zero trial and electrode pairs 4  pairs used 140  other zeros 0
  P008 eyes-closed   (10, 256, 10, 3)  power 57.5 to 1.446e+04  all-zero trial and electrode pairs 20  pairs used 80  other zeros 0
  P001 task-engaged  (14, 256, 12, 3)  power 131 to 1.841e+04  all-zero trial and electrode pairs 8  pairs used 160  other zeros 0
  P005 eyes-open     (8, 256, 16, 3)  power 88.9 to 5.464e+04  all-zero trial and electrode pairs 4  pairs used 124  other zeros 0
  P008 eyes-open     (10, 256, 10, 3)  power 56.2 to 1.463e+04  all-zero trial and electrode pairs 20  pairs used 80  other zeros 0
Frequencies: 0.5 to 20.0 Hz in 0.1 Hz steps (196), then 21 to 80 Hz in 1 Hz steps (60)

Trials per participant, eyes-closed + other state (Table 1 total): {'P001': '14 + 14 (28)', 'P005': '9 + 8 (18)', 'P008': '10 + 10 (20)'}
Electrodes per participant (Table 1, parietal grid): {'P001': '12 (24)', 'P005': '16 (12)', 'P008': '10 (10)'}

Smallest difference between any two trials of a participant, as the largest absolute difference in power:
  P001 7855.3
  P005 22480.9
  P008 3600.7
[... 266 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/b; n=$(grep -n "claim:p001-stimulation-during" out.txt | cut -d: -f1); head -$((n-1)) out.txt | tail -c +29001 | head -c 14000; echo; echo ==========SHORT; grep -nE "^########|deposited MIs,|Rule R met|Main readings|Outcome by|electrode 4 left|No effect|^P0" out.txt | tail -n +45
```

```
9  shown: False
  (a) 1 ms steps, N 300            input 0.27 seed +0    peak  7.03 Hz, sd 0.077; endogenous x1.00 during, x1.00 after; 10 Hz x1.26 during, x1.18 after; p 0.371, 0.098, 0.098  shown: False
  (b) 0.2 ms at dt 0.1 ms, N 100   input 0.00 seed +0    peak  5.86 Hz, sd 0.005; endogenous x1.10 during, x0.86 after; 10 Hz x1.49 during, x0.90 after; p 0.230, 0.098, 0.961  shown: False
  (b) 0.2 ms at dt 0.1 ms, N 100   input 0.00 seed +1000 peak  5.86 Hz, sd 0.004; endogenous x0.73 during, x0.63 after; 10 Hz x1.25 during, x1.00 after; p 0.926, 0.473, 0.961  shown: False
  (b) 0.2 ms at dt 0.1 ms, N 100   input 0.00 seed +2000 peak  7.23 Hz, sd 0.005; endogenous x0.87 during, x0.82 after; 10 Hz x1.10 during, x0.66 after; p 0.473, 0.422, 0.770  shown: False
  (b) 0.2 ms at dt 0.1 ms, N 100   input 0.00 seed +3000 peak  5.27 Hz, sd 0.005; endogenous x0.76 during, x0.76 after; 10 Hz x1.09 during, x1.23 after; p 0.875, 0.473, 0.945  shown: False
  (b) 0.2 ms at dt 0.1 ms, N 100   input 0.00 seed +4000 peak  4.30 Hz, sd 0.005; endogenous x0.86 during, x0.69 after; 10 Hz x0.96 during, x1.37 after; p 0.809, 0.680, 0.996  shown: False
  (b) 0.2 ms at dt 0.1 ms, N 100   input 0.27 seed +0    peak  7.03 Hz, sd 0.073; endogenous x1.02 during, x1.02 after; 10 Hz x0.68 during, x1.17 after; p 0.273, 0.973, 0.230  shown: False
  (b) 0.2 ms at dt 0.1 ms, N 100   input 0.27 seed +1000 peak  7.03 Hz, sd 0.085; endogenous x1.01 during, x1.00 after; 10 Hz x1.33 during, x2.03 after; p 0.191, 0.055, 0.473  shown: False
  (b) 0.2 ms at dt 0.1 ms, N 100   input 0.27 seed +2000 peak  7.03 Hz, sd 0.081; endogenous x1.00 during, x1.00 after; 10 Hz x1.32 during, x1.96 after; p 0.770, 0.156, 0.629  shown: False
  (b) 0.2 ms at dt 0.1 ms, N 100   input 0.27 seed +3000 peak  7.03 Hz, sd 0.071; endogenous x1.01 during, x1.00 after; 10 Hz x0.81 during, x1.37 after; p 0.422, 0.926, 0.578  shown: False
  (b) 0.2 ms at dt 0.1 ms, N 100   input 0.27 seed +4000 peak  7.03 Hz, sd 0.070; endogenous x
[... 180 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/b; awk '/claim:p001-peak-shift-during/{p=1} /claim:p001-endogenous-after/{p=0} /claim:figs5/{p=1} p' out.txt; awk '/^P005, endogenous, during/{p=1} /electrode 4/{p=0} p' out.txt; awk '/^P005, 10 Hz, during/{p=1} /electrode 4 left out: c/{p=0} p' out.txt; grep -A3 "main readings:" out.txt; grep -A7 "per-electrode peak (not" out.txt; grep -A4 "electrode 4 left out, main" out.txt
```

```
######## ['claim:p001-peak-shift-during']
Median peak frequency (Hz) and rank-sum p against before stimulation; expected 7.1 before and 9 during (task-engaged)
 range O1  EC before  EC during  EC after  EC p during  EC p after  task before  task during  task after  task p during  task p after
5.6-11  a       7.40       7.50      7.70       0.8723      0.4389         7.55         7.25        8.10         0.6548        0.0165
5.6-11  b       7.10       7.30      7.70       0.3865      0.0304         6.75         6.85        8.70         0.7075        0.1659
5.6-11  c       8.35       7.95      7.95       0.6625      0.9817         7.45         6.45        8.80         0.8904        0.0077
  4-20  a       7.30       7.10      7.70       0.1259      0.2570         5.80         5.15        6.55         0.1832        0.0435
  4-20  b       7.10       7.30      7.70       0.7290      0.0304         4.90         4.70        8.45         0.4357        0.0531
  4-20  c       8.35       7.95      7.95       0.6625      0.9817         5.75         4.75        8.05         0.2507        0.1078

What 7.1 Hz is: (x) the task-engaged medians before, above; (y) peak of the average task-engaged spectrum, by range: [7.6000000000000005, 4.4] ; (z) peak over both states: 7.300000000000001
Not listed: median over electrodes of the eyes-closed peaks 7.1

Readings with a significant upward shift in the task-engaged state during stimulation: 0 of 6
Other search ranges (from 4 to 8.5 Hz, up to 10 to 20 Hz, three units): 36 of 180; smallest p 0.0 ; medians during 4.7 to 9.9
10 Hz power during against before, task-engaged: see p001-stimulation-during.

######## ['claim:p001-peak-shift-after']
Expected median 8.95 +/- 0.895 Hz after stimulation, p < 0.05 against before
 range O1  task before  task after  task p after  EC before  EC after  EC p after  in tolerance  test  reproduced
[... 259 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/b; $TMPDIR/v/bin/python - <<'E'
s=open('cells.py').read()
s=s.replace('np.seterr(all="ignore")\nD = dcs','np.seterr(all="ignore")\nnp.set_printoptions(legacy="1.25")\nD = dcs')
s=s.replace('''print("10 Hz power during against before, task-engaged: see p001-stimulation-during.")
''','''s2 = scan[ok].copy()
s2["meets criterion"] = (s2["EC p during"] >= 0.05) & ((s2["task during"] - 9).abs() <= 0.9)
print("Those ranges, by lower limit and unit:", s2.groupby([s2.range.str.split("-").str[0].astype(float), "O1"]).size().to_dict())
print("With the eyes-closed test and the median of 9 Hz as the criterion asks, and 7.1 Hz read as (z):", int(s2["meets criterion"].sum()))
print(s2[s2["meets criterion"]][["range", "O1", "task before", "task during", "task p during", "EC before", "EC during", "EC p during"]].round(4).to_string(index=False))
''')
s=s.replace('''    q = {True: [], False: []}
''','''    q = {(n, e): [] for n in (True, False) for e in (1, 2)}
''').replace('''            v = rel[..., 1] / rel[..., 0]
            for near20 in (True, False):
                k = ~np.isnan(v) & ((DIST[s][p] < 20) == near20)
                q[near20].append(v[k])
    a, b = np.concatenate(q[True]), np.concatenate(q[False])
    print(f"  {hz} Hz: within 20 mm {np.median(a):.3f}, further {np.median(b):.3f}, rank-sum p {stats.ranksums(a, b).pvalue:.3f}")
''','''            for near20, e in q:
                v = rel[..., e] / rel[..., 0]
                k = ~np.isnan(v) & ((DIST[s][p] < 20) == near20)
                q[near20, e].append(v[k])
    a, b, c, d = (np.concatenate(q[k]) for k in ((True, 1), (False, 1), (True, 2), (False, 2)))
    print(f"  {hz} Hz: during, within 20 mm {np.median(a):.3f}, further {np.median(b):.3f}, rank-sum p {stats.ranksums(a, b).pvalue:.1e};  "
          f"after, {np.median(c):.3f} and {np.median(d):.3f}, p {stats.ranksums(c, d).pvalue:.2f}")
''').replace('Power during over before stimulation at the harmonics','Power relative to before stimulation at the harmonics')
# harmonic check gets its own finding cell
i=s.index('# Could it be what is left'); j=s.index("''')\nres(\"figs5-local-enhancement\")")
h=s[i:j]; s=s[:i]+"''')\ncode(\"finding-harmonics-near\",'''\n"+h+s[j:]
open('cells.py','w').write(s)
E
cat > part.py <<'E'
import sys,re; sys.path.insert(0,sys.argv[1]); sys.path.insert(0,'.')
from cells import C
want=sys.argv[2].split(','); src=[c[2] for c in C if c[0]=='code' and ('import dcs' in c[2] or c[1] in want or 'def spectra_units' in c[2])]
import matplotlib; matplotlib.use('Agg'); exec('\n'.join(src),{'__name__':'x'})
E
$TMPDIR/v/bin/python -B part.py $PWD/../../../home 2>/dev/null; R=entries/alagapan-2016; $TMPDIR/v/bin/python -B part.py $R claim:p001-peak-shift-during,claim:figs5-local-enhancement,finding-harmonics-near | grep -vE "^\((a|b)\)|^ *\((a|b)\)" | tail -75
```

```
5.6-11  a       7.40       7.50      7.70       0.8723      0.4389         7.55         7.25        8.10         0.6548        0.0165
5.6-11  b       7.10       7.30      7.70       0.3865      0.0304         6.75         6.85        8.70         0.7075        0.1659
5.6-11  c       8.35       7.95      7.95       0.6625      0.9817         7.45         6.45        8.80         0.8904        0.0077
  4-20  a       7.30       7.10      7.70       0.1259      0.2570         5.80         5.15        6.55         0.1832        0.0435
  4-20  b       7.10       7.30      7.70       0.7290      0.0304         4.90         4.70        8.45         0.4357        0.0531
  4-20  c       8.35       7.95      7.95       0.6625      0.9817         5.75         4.75        8.05         0.2507        0.1078

What 7.1 Hz is: (x) the task-engaged medians before, above; (y) peak of the average task-engaged spectrum, by range: [7.6000000000000005, 4.4] ; (z) peak over both states: 7.300000000000001
Not listed: median over electrodes of the eyes-closed peaks 7.1

Readings with a significant upward shift in the task-engaged state during stimulation: 0 of 6
Other search ranges (from 4 to 8.5 Hz, up to 10 to 20 Hz, three units): 36 of 180; smallest p 0.0 ; medians during 4.7 to 9.9
Those ranges, by lower limit and unit: {(6.5, 'b'): 3, (7.0, 'a'): 5, (7.0, 'b'): 5, (7.0, 'c'): 6, (7.5, 'a'): 3, (7.5, 'b'): 5, (7.5, 'c'): 4, (8.0, 'a'): 2, (8.0, 'b'): 3}
With the eyes-closed test and the median of 9 Hz as the criterion asks, and 7.1 Hz read as (z): 36
 range O1  task before  task during  task p during  EC before  EC during  EC p during
6.5-10  b         8.00         9.00         0.0349       7.10       7.30       0.1659
6.5-11  b         8.00         9.00         0.0349       7.10       7.30       0.1659
6.5-12  b         8.00         9.00         0.0349       7.10       7.30       0.1659
  7-10  a         8.10         8.60         0.0010       8.30       8.30       0.4836
  7-10  b       
[... 56 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/b; $TMPDIR/v/bin/python - <<'E'
s=open('cells.py').read()
s=s.replace('''z = w & ((scan["task after"] - 8.95)''','''print("\\nTrials averaged over electrodes (c), search from 7 Hz (not in the paper or the claims file); the paper prints 9 Hz, p 0.010 and 8.95 Hz, p 0.014:")
u = scan[(scan.O1 == "c") & scan.range.str.startswith("7-")]
print(u[["range", "task before", "task during", "task p during", "task after", "task p after", "EC p during", "EC p after"]].round(4).to_string(index=False))
z = w & ((scan["task after"] - 8.95)''')
open('cells.py','w').write(s)
E
R=entries/alagapan-2016; $TMPDIR/v/bin/python -B part.py $R claim:p001-peak-shift-after | tail -11; grep -n "p008-endogenous-after" -A60 out.txt | grep " a  a  a\|< 0" | head
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/b/part.py", line 4, in <module>
    import matplotlib; matplotlib.use('Agg'); exec('\n'.join(src),{'__name__':'x'})
                                              ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "<string>", line 48
    print("
          ^
SyntaxError: unterminated string literal (detected at line 48)
1052- a  a  a   open -0.0181 0.0132 0.1732 +0.0170 0.0099 0.0919 0.0352   0.0258    80    80
1055- a  a  a closed -0.0168 0.0128 0.1952 +0.0154 0.0097 0.1158 0.0472   0.0367    80    80
1109- a  a  a   open -0.0181 0.0132 0.1732 +0.0170 0.0099 0.0919 0.0352   0.0258    80    80
1110- a  a  a closed -0.0168 0.0128 0.1952 +0.0154 0.0097 0.1158 0.0472   0.0367    80    80
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/b; sed -i 's/^print("\\nTrials averaged/print("\\\\nTrials averaged/' cells.py; R=entries/alagapan-2016; $TMPDIR/v/bin/python -B part.py $R claim:p001-peak-shift-after | tail -10; date -u
```

```
Trials averaged over electrodes (c), search from 7 Hz (not in the paper or the claims file); the paper prints 9 Hz, p 0.010 and 8.95 Hz, p 0.014:
range  task before  task during  task p during  task after  task p after  EC p during  EC p after
 7-10         7.75         8.95         0.0108        8.80        0.0191       0.3824      0.8542
 7-11         7.75         8.95         0.0108        8.80        0.0191       0.3824      0.8542
 7-12         7.75         8.95         0.0108        8.80        0.0191       0.3824      0.8542
 7-13         7.75         8.95         0.0108        8.80        0.0191       0.3824      0.8542
 7-15         7.75         8.95         0.0108        8.80        0.0191       0.2507      0.8542
 7-20         7.75         8.95         0.0108        8.85        0.0131       0.2507      0.8542
Other search ranges: test holds in 83 of 180, with the median in tolerance in 76; by unit {'a': 23, 'b': 23, 'c': 30}
Sun Dec 27 03:33:01 UTC 2026
Shell cwd was reset to
```

**Agent**

Now the conclusions, the entry files and the attempt record.

**Agent calls Bash**

```bash
cat > $TMPDIR/b/texts.py <<'E'
T={}
FAIL="A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method."
T["HEADER"]='''# Reproducing Alagapan et al. (2016) from ZENODO:45811

**Paper.** Alagapan S, Schmidt SL, Lefebvre J, Hadar E, Shin HW, Frohlich F (2016). Modulation of Cortical Oscillations by Low-Frequency Direct Cortical Stimulation Is State-Dependent. *PLoS Biology*. [doi:10.1371/journal.pbio.1002424](https://doi.org/10.1371/journal.pbio.1002424). The claims were written from the version of record in PubMed Central (PMC4811434), with its supplement.

**Dataset.** [ZENODO:45811](https://zenodo.org/records/45811), doi:10.5281/zenodo.45811, published 2016-02-09. This record is pinned because it is the one the paper cites, and it is the only version of the deposit. Zenodo also lists record 45783, with the same title and description and created the same day; its files are restricted, so it could not be compared.

| File | MD5 | Use |
|---|---|---|
| CompleteDataset.mat | a263310fe18a6b27208d067f5c7ee4ab | read whole into memory, MD5 checked on loading |
| README.docx | 0342d61a6048c19dea0ed0d63bb6eea1 | read while preparing; it repeats the record's description |

**What it holds.** Power spectra per trial, electrode and epoch for three patients in two states each, ready-made modulation indices (MI), electrode distances, and the output of the static and the network model. It holds no recorded voltage and no simulation of the model with a loop removed.

**Random numbers** are drawn only for the rebuilt network model, from the claims' own seeds.

| Claim | Status |
|---|---|
| static-osc-strength-endogenous, static-osc-strength-stimulation, static-stim-strength, static-state-dependence | tested |
| network-eyes-closed, network-eyes-open, network-task-engaged | tested |
| network-no-thalamus, network-no-cortico-cortical | blocked: the model as printed does not show the effect the criterion asks for first |
| artifact-suppression | blocked: no recorded voltage |
| p001-stimulation-during, p001-endogenous-during, p001-no-state-difference-during, p001-peak-shift-during, p001-peak-shift-after, p001-endogenous-after, p001-stimulation-after | tested |
| p005-endogenous-during, p005-endogenous-after, p005-stimulation-during, p005-stimulation-after | tested |
| p008-endogenous-during, p008-stimulation-during, p008-stimulation-after, p008-endogenous-after | tested |
| figs5-local-enhancement | tested |'''
T["HEADER"]=T["HEADER"].replace("**Paper.**","Paper.").replace("**Dataset.**","Dataset.").replace("**What it holds.**","What it holds.").replace("**Random numbers**","Random numbers")
T["CHECK1"]='''The states, epochs and frequencies are as described. No trial is deposited twice. The unit of power is not stated; MIs are ratios and do not depend on it.

- P005 has 17 trials where Table 1 gives 18 stimulations.
- P001 has 12 electrodes where Table 1 gives 24 parietal ones, and P005 has 16 where it gives 12. Both numbers agree with what Figure 3A draws, as the claims file reads it. The file does not name its electrodes.
- Some trial and electrode pairs hold zero at every frequency. The next cell shows that they are the stimulating electrodes, which the Methods leave out. They are treated as missing, as in the deposited MIs.

The next cell checks which distance belongs to which trial.'''
T["CHECK2"]='''The record does not say how the distance rows are ordered. Matched by stimulated pair, every all-zero spectrum is an electrode about 5 mm from the centre of the stimulated pair, and every other electrode is 10.7 mm or more away. Taken in file order this fails for P005 and P008, whose rows are grouped by pair with the states mixed. P008 has 12 rows with no values. That the group of five rows in P005 covers three eyes-closed trials is an assumption, since the zeros identify only the last pair.

The distance is measured to the centre of the pair, since both stimulating electrodes are about 5 mm away in a 10 mm grid.'''
T["CHECK3"]='''What these two cells show:

- For the stimulation frequency, the spectra give back the deposited MIs to 1e-6 or better with the bins from 9.1 to 10.9 Hz, except for electrode 4 of P005. This identifies the band as 2 Hz in total, with the bins at its edges left out.
- For the endogenous frequency, 37 of 38 electrodes have a band that gives back their deposited MIs. Its centre is within 0.05 Hz of the electrode's own largest peak in the eyes-closed spectrum before stimulation, and its width is 2.8 to 3 Hz. So the deposited MIs use one peak per electrode, taken from the eyes-closed state and applied to both. The paper does not say so. The median of these peaks in P001 is 7.1 Hz, the value the paper prints. The first cell uses a fixed 1.5 Hz on each side, so it differs by up to 0.02 where the deposited band is a bin shorter.
- For electrode 4 of P005 no band works, in either state. Its deposited spectra and its deposited MIs come from different data. The file does not show which of the two is right.
- The deposited MIs have one value per trial and electrode (electrode by trial, the reverse of the spectra), which is reading O1(a) of the claims file.'''
T["CHECK4"]='''The network spectra belong to the series, column by column as the description says (each correlates at 0.88 to 0.96 with the periodogram of its own column). In the correlation table the series columns are in the order task-engaged, eyes-open, eyes-closed.

The example series of the summation model are rebuilt closely by a 7 Hz sine and a response of t.exp(-0.2t), t in ms, cut at 30 ms. The printed t.exp(-0.01t) fits worse. The parameter sweep does not agree with the series. For the same strengths it gives a larger change in 7 Hz power (7.09% against 1.90% for a ratio of 9) and a larger 10 Hz value. The record does not say what differs, nor by what `StimulationFrequency` is normalized. Figure 1F rests on the sweep and Figure 1E on the series; each claim below uses the one its figure uses.'''
T["static-osc-strength-endogenous"]='''**Result: reproduced, taking the change in percent.** At stimulation strength 2 the change in 7 Hz power is 2.14% at the weakest oscillation, rises to 11.62% at oscillation strength 9.5 and falls to 2.72% at 50. The maximum is inside the range for 99 of 100 stimulation strengths, all but the weakest. The raw difference in power grows with the oscillation up to the strongest one. The outcome rests on the percent change, which is what the axis of Figure 1F and the criterion name.'''
T["static-osc-strength-stimulation"]='''**Result: reproduced.** The deposited normalized power at 10 Hz falls from 0.162 to 0.0002 at stimulation strength 2 without one increasing step, and the same holds at all 100 stimulation strengths. In the rebuilt model the three normalisations also fall at every step.'''
T["static-stim-strength"]='''**Result: reproduced.** Power at 10 Hz never decreases with stimulation strength, at any of the 100 oscillation strengths. The change in 7 Hz power at oscillation strength 10 is largest at stimulation 2.1 (11.59%) and is 5.52% at the strongest stimulation. Both parts hold at every oscillation strength and under both normalisations that can be formed. Beyond its maximum the 7 Hz change declines, where the legend speaks of a minimal increase.'''
T["static-state-dependence"]='''**Result: reproduced.** In the deposited series the 7 Hz power changes by 1.90% for eyes-closed and 5.76% for eyes-open. In eyes-open the added power at 7 Hz (1.3e9) exceeds that at 10 Hz (3.8e7). The ratio of 10 Hz to 7 Hz power is highest for task-engaged (0.169 against 0.0016 and 0.0002). The three parts also hold with the amplitudes read off Figure 1E, for both response functions. In the task-engaged series the response is present at all times it could be, and in the other two about half of the time (0.51 in each), so the series do not show the eyes-closed state to be more restricted than eyes-open. At 7 Hz the task-engaged oscillation still has more power than 10 Hz.'''
T["network-eyes-closed"]='''**Result: reproduced.** The largest peak stays at 5.1 to 5.3 Hz in all three epochs. The index at that peak is -0.034 during and -0.049 after stimulation, against 0.449 and 0.582 for eyes-open. It is smaller in eyes-closed under every reading of the band. The oscillation the paper calls alpha-like is at about 5 Hz here.'''
T["network-eyes-open"]='''**Result: reproduced.** Power at the endogenous peak rises from 246.6 to 649.2 during and 932.2 after stimulation, and at 10 Hz from 7.0 to 496.2 during. All three increases hold under every reading of the band. The legend adds that the oscillation then slowly decays. In the 5 s deposited it does not. Its standard deviation is 0.313 in the first half of the epoch after stimulation and 0.375 in the second.'''
T["network-task-engaged"]='''**Result: reproduced.** Before stimulation the largest peak has a power of 7.0, against 246.6 and 747.0 in the other states. During stimulation the largest peak above 4 Hz is at 9.97 Hz (582.9, from 3.0 before) and after it at 10.16 Hz (778.1, from 6.3). The decay the legend mentions does not appear in the epoch deposited. The standard deviation is 0.227 in its first half and 0.232 in its second.'''
T["network-no-thalamus"]='''**Result: blocked, methods underspecified.** The criterion asks that the full model first show the eyes-open enhancement under the same choices. It does so in 0 of 22 runs, which cover both readings of the pulse, both readings of the input, two network sizes and five seeds. With input 0.27 the power at the endogenous peak changes by a factor of 0.99 to 1.05 during stimulation, where the deposited simulation has 2.63. The runs without the loop are shown for information and decide nothing. They have no strong endogenous peak, and with pulses of 5 ms or longer per phase their 10 Hz power rises during stimulation and falls back, as the paper says.'''
T["network-no-cortico-cortical"]='''**Result: blocked, methods underspecified.** As for network-no-thalamus, the full model as printed shows the eyes-open enhancement in 0 of 22 runs.

What the rebuilt model does match is the eyes-open state before stimulation. It oscillates at 7.03 Hz with a mean of -0.23 and a standard deviation of 0.074; the deposited series has 6.84 Hz, -0.22 and 0.074. With the eyes-closed input of Table 2 (0.00) it is silent (standard deviation 0.005 against 0.298). Longer pulses raise 10 Hz power in the full model by large factors, and with 25 ms per phase the task-engaged state keeps oscillating near 10 Hz after stimulation, as in the deposit. None of the pulse lengths tried raises the endogenous peak at input 0.27 during stimulation. So something in the authors' simulation differs from the text, and there is no defensible basis for choosing what.'''
T["p001-stimulation-during"]='''**Result: reproduced.** Under the main readings the mean MI is 0.0342 (p = 0.0027) for eyes-closed and 0.0414 (p = 0.0003) for task-engaged. The paper has 0.034 and 0.0414. The rule is met by 9 of 18 combinations, for every unit of the test, and by none with the wider band O3(b).'''
T["p001-endogenous-during"]='''**Result: reproduced.** Under the main readings neither state differs from 0. The MI is 0.0106 (p = 0.288) for eyes-closed and -0.0101 (p = 0.456) for task-engaged, both within the paper's tolerance. With the bins at the edge included the p-values are 0.229 and 0.532. An effect appears in 17 of the 72 combinations, which the rule reports and does not judge.'''
T["p001-no-state-difference-during"]='''**Result: reproduced.** Under the main readings the states do not differ at the endogenous frequency (p = 0.218) nor at 10 Hz (p = 0.650, as the paper prints). No combination of readings finds a difference, in 72 and 18. The deposited MIs give p = 0.342 and 0.650.'''
T["p001-peak-shift-during"]='''**Result: not reproduced under the ranges the criterion lists.** In none of the six readings does the task-engaged peak move up during stimulation. The medians before and during are 7.55 and 7.25 Hz for single trials and electrodes (p = 0.655), and the smallest p of the six, 0.183, goes with a move down. The eyes-closed state does not shift either.

The result depends on the range searched for the peak, which the paper does not give. Of 180 other combinations, 36 show the shift, all with a lower limit of 6.5 to 8 Hz, and all 36 would meet the criterion. With trials averaged over electrodes and a search from 7 Hz, the median during stimulation is 8.95 Hz with p = 0.0108, close to the printed 9 Hz and 0.010. That is probably what the paper did. It was found by scanning the data, and neither the paper nor the criterion names it, so it does not decide the outcome. With that range the median before stimulation is 7.75 Hz, and peaks below 7 Hz are left out.'''
T["p001-peak-shift-after"]='''**Result: reproduced, resting on the range searched for the peak.** With the range 5.6 to 11 Hz the task-engaged median rises from 7.55 to 8.10 Hz for single trials and electrodes (p = 0.017), and from 7.45 to 8.80 Hz for trials (p = 0.008). Both medians are within 0.895 Hz of 8.95 Hz, the first only just. For electrodes (p = 0.166) and for the range 4 to 20 Hz the criterion is not met. Of the 180 other combinations 76 meet it. The shift after stimulation is less dependent on the range than the one during it.'''
T["p001-endogenous-after"]='''**Result: reproduced.** Under the main readings the MI is positive for eyes-closed (0.0309, p = 0.010) and negative for task-engaged (-0.0371, p = 0.0019), and the states differ (p = 0.0001). Both means are within tolerance. The rule is met by 12 of 72 combinations, all with the 3 Hz band and none with trials as the unit. The band per electrode gives 0.0276 and -0.0320, nearer the printed 0.0279 and -0.031.'''
T["p001-stimulation-after"]='''**Result: reproduced.** Under the main readings the MI is 0.0304 (p = 0.0022) for task-engaged and -0.0017 (p = 0.867) for eyes-closed, and the states differ (p = 0.022). These are the printed values. With electrodes or trials as the unit, or the wider band, the rule is not met (4 of 18 combinations meet it).'''
T["p005-endogenous-during"]='''**Result: reproduced, resting on the choice of the endogenous peak.** Eyes-open is enhanced and eyes-closed is not under the main readings (0.0390, p = 0.0004, and 0.0020, p = 0.905), but the difference between states is not significant there (p = 0.076). Rule R is met by 9 of 54 combinations, among them the same test with one peak per state and the bins at the edge included (0.0415 and 0.0008, difference p = 0.049), and electrodes as the unit (difference p = 0.042). The band per electrode, which the authors used, gives p = 0.026, and the deposited MIs 0.039, where the paper prints 0.04. Leaving out electrode 4 does not change the pattern (main difference p = 0.082).'''
T["p005-endogenous-after"]='''**Result: reproduced.** Under the main readings the MI is 0.0370 (p = 0.008) for eyes-open and -0.0791 (p < 0.0001) for eyes-closed, and the states differ (p < 0.0001). Both means are within tolerance. The rule is met by 29 of 54 combinations, and by the main readings without electrode 4.'''
T["p005-stimulation-during"]='''**Result: reproduced, resting on the width of the band or on electrode 4.** Under the main readings both MIs are negative and within tolerance, but the eyes-open one is not significant (-0.0189, p = 0.079; eyes-closed -0.0326, p = 0.040). With the 4 Hz band, O3(b), both are (-0.0241, p = 0.006, and -0.0440, p = 0.004) and within tolerance. The difference from the paper comes from electrode 4, whose deposited spectra do not give its deposited MIs. Without it the main readings meet the rule (-0.0242, p = 0.031, and -0.0329, p = 0.043). The deposited MIs give -0.0226 (p = 0.031) and -0.0308 (p = 0.043), the printed values.'''
T["p005-stimulation-after"]='''**Result: reproduced.** Under the main readings the MI is -0.0488 (p = 0.0012) for eyes-closed and 0.0139 (p = 0.162) for eyes-open, both within tolerance. The rule is met by 12 of 18 combinations. The states differ (p = 0.0007), which Figure 4B marks and the text does not mention. The deposited eyes-open MIs have a mean of 0.0102 with a standard error of 0.0094, so the printed 0.001 is probably a misprint.'''
T["p008-endogenous-during"]='''**Result: reproduced.** Under the main readings the MI is 0.0497 (p = 0.0005) for eyes-closed and 0.0457 (p < 0.0001) for eyes-open, with no difference between states (p = 0.807). Both means are within tolerance. The rule is met by 24 of 54 combinations, none with the narrow band or with trials as the unit.'''
T["p008-stimulation-during"]='''**Result: reproduced.** Under the main readings the MI is 0.0831 (p < 0.0001) for eyes-closed and 0.0611 (p = 0.0025) for eyes-open, with no difference between states (p = 0.397). These are the printed values. The rule is met by 16 of 18 combinations.'''
T["p008-stimulation-after"]='''**Result: reproduced.** Under the main readings the MI is 0.0427 (p = 0.0049) for eyes-closed and -0.0142 (p = 0.282) for eyes-open, and the states differ (p = 0.0045). These are the printed values. The rule is met by 12 of 18 combinations, none with trials as the unit.'''
T["p008-endogenous-after"]='''**Result: reproduced.** Under the main readings neither state differs from 0. The MI is -0.0181 (p = 0.173) for eyes-closed and 0.0170 (p = 0.092) for eyes-open. Six of 54 combinations find an effect in one state. The two states differ from each other under the main readings (two-sample p = 0.035). In the deposited MIs the paired test gives p = 0.047 and the two-sample test 0.057, so the asterisk in Figure 4B fits the paired test its legend names.'''
T["figs5-local-enhancement"]='''**Result: reproduced, pooled over participants.** Within 20 mm the mean MI at 10 Hz is 0.114 (114 pairs, p = 2e-9). Beyond 20 mm it is 0.0059 (630 pairs, p = 0.305). All 12 combinations of readings agree.

Two cautions. The absence of change beyond 20 mm holds only for the pool. Taken one by one, all three participants change there, P001 and P008 upwards (0.026, p = 0.002, and 0.044, p < 0.001) and P005 downwards (-0.041, p < 0.001), and these cancel. In each of them the MI is higher within 20 mm than beyond. Second, during stimulation the power at 30, 40 and 50 Hz near the electrodes is 5 to 10% above that of the neighbouring bins, relative to before, and not further away nor after stimulation. This may be left over from the stimulation artifact or be a response locked to the pulses. The spectra cannot tell, and either could add to the 10 Hz power near the electrodes.'''
T["artifact-suppression"]='''**Result: blocked, data missing.** The test compares the voltage at 800 Hz before and after the artifact is removed. The record holds only spectra computed after artifact removal and the notch filter, and the paper names no other place for the recordings. The harmonics in the deposited spectra are looked at under figs5-local-enhancement.'''
rows=[("static-osc-strength-endogenous","reproduced (assumption: percent change)"),("static-osc-strength-stimulation","reproduced"),("static-stim-strength","reproduced"),("static-state-dependence","reproduced"),("network-eyes-closed","reproduced"),("network-eyes-open","reproduced"),("network-task-engaged","reproduced"),("network-no-thalamus","blocked: methods underspecified"),("network-no-cortico-cortical","blocked: methods underspecified"),("artifact-suppression","blocked: data missing"),("p001-stimulation-during","reproduced"),("p001-endogenous-during","reproduced"),("p001-no-state-difference-during","reproduced"),("p001-peak-shift-during","not reproduced"),("p001-peak-shift-after","reproduced (assumption: search range)"),("p001-endogenous-after","reproduced"),("p001-stimulation-after","reproduced"),("p005-endogenous-during","reproduced (assumption: endogenous peak)"),("p005-endogenous-after","reproduced"),("p005-stimulation-during","reproduced (assumption: band width)"),("p005-stimulation-after","reproduced"),("p008-endogenous-during","reproduced"),("p008-stimulation-during","reproduced"),("p008-stimulation-after","reproduced"),("p008-endogenous-after","reproduced"),("figs5-local-enhancement","reproduced")]
T["SUMMARY"]="## Summary\n\n| Claim | Outcome |\n|---|---|\n"+"\n".join(f"| {a} | {b} |" for a,b in rows)+f'''

{FAIL}

How the analysis differs from the paper's:

- It starts from the deposited spectra. Artifact removal, filtering, referencing and the wavelet transform were done by the authors and cannot be checked.
- The endogenous band is centred on one peak per participant or per state, as the claims file reads the paper. The deposited MIs use one peak per electrode, from the eyes-closed state.
- The range searched for the peak frequency of P001 is not given in the paper. The two ranges of the claims file do not give the shift during stimulation; a search from 7 Hz does.
- The network model was rebuilt from the text for the two claims on S1 Fig, and does not respond to the stimulation as printed.

What was found about the dataset:

- The deposited MIs follow from the deposited spectra for 37 of 38 electrodes. For electrode 4 of P005 they do not.
- The rows of the distance table are in an order that is not described and differs between participants, and P008 has 12 empty rows.
- The parameter sweep of the summation model does not agree with its example series.
- The recorded voltages and the simulations of S1 Fig are not deposited.
- Near the stimulating electrodes a little power remains at the harmonics of 10 Hz during stimulation.'''
E
cd entries/alagapan-2016
printf 'aiohttp\nfsspec\nmatplotlib\nnumpy\npandas\nrequests\nscipy\n' > requirements.in
cat > entry.yaml <<'E'
schema_version: 1
name: alagapan-2016
type: reproduction
title: State-dependent effects of 10 Hz direct cortical stimulation (Alagapan et al. 2016)
description: Tests the findings of Alagapan, Schmidt, Lefebvre, Hadar, Shin and Frohlich (2016) on Zenodo
  record 45811, which holds power spectra, modulation indices and electrode distances of three patients
  stimulated at 10 Hz through subdural grids, and the output of a static and a network model. It recomputes
  the modulation indices from the spectra under every reading the paper allows, compares them with the
  deposited ones, and tests the model findings and the effect of distance.
license: Apache-2.0
notebooks:
- path: reproduce_alagapan_2016.ipynb
  title: Reproducing Alagapan et al. (2016) from ZENODO:45811
  runtime_minutes: 6
helpers:
- dcs.py
related:
- id: zenodo:45811/45811
  relation: uses_data
- id: doi:10.1371/journal.pbio.1002424
  relation: reproduces
E
P=$TMPDIR/v/bin/python; (cd $TMPDIR/b && $P build.py . $OLDPWD/reproduce_alagapan_2016.ipynb); 
cat > $TMPDIR/b/readme.py <<'E'
import sys; sys.path.insert(0,sys.argv[1]); from texts import rows,FAIL
print(f'''# Alagapan et al. (2016) from Zenodo record 45811

Tests the findings of [Alagapan et al. (2016)](https://doi.org/10.1371/journal.pbio.1002424) on
[ZENODO:45811](https://zenodo.org/records/45811), which holds spectra, modulation indices (MI) and
electrode distances of three patients stimulated at 10 Hz, and the output of the paper's two models.

| Claim | Outcome |
|---|---|''')
for a,b in rows: print(f"| {a} | {b[0].upper()+b[1:]} |")
print(f'''
{FAIL}

The shift of P001's peak frequency during stimulation depends on the range searched for the peak, which
the paper does not give. The two ranges fixed in the claims file do not show it. A search from 7 Hz gives
nearly the printed values (8.95 Hz, p = 0.0108, against 9 Hz and 0.010).

Checks made on the data: the file's MD5; trial, electrode and frequency counts; repeated trials (none);
the match of distance rows to trials, through the stimulating electrodes; the deposited MIs against the
spectra; the network spectra against their series; the example series of the summation model against a
rebuilt model and against the parameter sweep.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/alagapan-2016-01.yaml`](../../attempts/alagapan-2016-01.yaml).

- `reproduce_alagapan_2016.ipynb`: the analysis. It takes about six minutes, most of it simulating the
  network model.
- `dcs.py`: loading the file, the modulation index under each reading, the distances matched to trials,
  and the two models. Other notebooks on this record can import it.''')
E
$P $TMPDIR/b/readme.py $TMPDIR/b > README.md; rm -rf __pycache__; ls
cd ../..; python3 tools/entry.py lock entries/alagapan-2016 2>&1 | tail -3; (time python3 tools/entry.py all entries/alagapan-2016) 2>&1 | tail -15; date -u
```

```
README.md
dcs.py
entry.yaml
reproduce_alagapan_2016.ipynb
requirements.in
wrote alagapan-2016/requirements.lock.txt (Python 3.13, with hashes)
Installed kernelspec registry-alagapan-2016 in executed/alagapan-2016/.venv/share/jupyter/kernels/registry-alagapan-2016
0 error(s)
pass  reproduce_alagapan_2016.ipynb  (299 s)

real	5m14.653s
user	18m19.675s
sys	0m4.280s
Sun Dec 27 03:39:31 UTC 2026
```

**Agent**

Clean locked run, 299 s, no check errors. Now spot-checking the prose against the executed outputs and viewing the figures.

**Agent calls Bash**

```bash
cd executed/alagapan-2016 2>/dev/null || cd executed/alagapan-2016; ls; $TMPDIR/v/bin/python - <<'E'
import nbformat as nb,base64,os
n=nb.read('reproduce_alagapan_2016.ipynb',4); k=0
for c in n.cells:
    if c.cell_type!='code': continue
    t=str(c.metadata.get('tags')); s=''.join(o.get('text','') for o in c.outputs)
    for o in c.outputs:
        if 'image/png' in o.get('data',{}): open(os.environ['TMPDIR']+f'/w/fig{k}.png','wb').write(base64.b64decode(o['data']['image/png'])); k+=1
        if o.get('name')=='stderr' or o.output_type=='error': print('STDERR',t,str(o)[:400])
    L=s.splitlines()
    if 'p008-endogenous-after' in t:
        for l in L[:56]:
            q=l.split()
            if len(q)>8 and q[0] in 'abc' and (float(q[6])<.05 or float(q[9])<.05): print(l)
    if 'p001-endogenous-during' in t: print(sum(1 for l in L[:73] if len(l.split())>8 and l.split()[0] in 'abc' and (float(l.split()[6])<.05 or float(l.split()[9])<.05)))
    if any(x in t for x in('after','stimulation-during','p008-endogenous-during')) and 'claim:p' in t:
        print(t); print('\n'.join(l for l in L if l.split()[:4] in (['a','a','a','open'],['a','-','a','open'],['a','e','a','open']))); print([l for l in L if l.startswith('Rule R met')])
    if 'thalamus' in t or 'cortico-c' in t:
        import re; v=[float(re.search(r'endogenous x([\d.]+)',l)[1]) for l in L if 'input 0.27 seed' in l]; print(t,min(v),max(v),[l for l in L if 'condition met' in l])
E
rm -f $TMPDIR/w/m.png; $TMPDIR/v/bin/python - <<'E'
import os,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as p
d=os.environ['TMPDIR']+'/w/'; f=[x for x in sorted(os.listdir(d)) if x.startswith('fig')]; F,a=p.subplots(len(f),1,figsize=(10,4*len(f)))
for x,y in zip(a,f): x.imshow(p.imread(d+y)); x.axis('off')
p.tight_layout(); F.savefig(d+'m.png',dpi=80)
E
echo $TMPDIR
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/m.png"
}
```

```
reproduce_alagapan_2016.ipynb
result.json
['claim:network-no-thalamus'] 0.99 1.05 ['  condition met in 0 of 22 runs']
['claim:network-no-cortico-cortical'] 0.98 1.05 ['  condition met in 0 of 22 runs']
['claim:p001-stimulation-during']
 a  -  a   open +0.0342 0.0112 0.0027 +0.0414 0.0113 0.0003 0.6503   0.5905   160   160   True    True    True
["Rule R met by 9 of 18 combinations; tests alone by 9; by unit O1: {'a': 4, 'b': 2, 'c': 3} ; by band O3: {'a': 3, 'b': 0, 'c': 6}"]
17
['claim:p001-peak-shift-after']

[]
['claim:p001-endogenous-after']
 a  a  a   open +0.0309 0.0119 0.0100 -0.0371 0.0117 0.0019 0.0001   0.0001   160   160   True    True    True
 a  e  a   open +0.0276 0.0118 0.0202 -0.0320 0.0113 0.0051 0.0003   0.0007   160   160   True    True    True
["Rule R met by 12 of 72 combinations; tests alone by 22; by unit O1: {'a': 8, 'b': 4, 'c': 0} ; by band O3: {'a': 12, 'b': 0, 'c': 0}"]
['claim:p001-stimulation-after']
 a  -  a   open -0.0017 0.0099 0.8674 +0.0304 0.0098 0.0022 0.0220   0.0217   160   160   True    True    True
["Rule R met by 4 of 18 combinations; tests alone by 4; by unit O1: {'a': 4, 'b': 0, 'c': 0} ; by band O3: {'a': 2, 'b': 0, 'c': 2}"]
['claim:p005-endogenous-after']
 a  a  a   open -0.0791 0.0169 0.0000 +0.0370 0.0137 0.0080 0.0000      NaN   140   124   True    True    True
[... 32 more lines not kept]
```

Result: no output.

**Agent**

Numbers match and the figures read fine; the last distance bin needs a label saying it pools everything beyond 92.5 mm. Writing the attempt record, then one final run.

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/b/att.py <<'E'
import yaml,sys
NB="reproduce_alagapan_2016.ipynb"
UNIT="The paper gives no n for its t tests. The unit is taken as every trial and electrode pair, reading O1(a) of the claims file. The deposited MIs have one value per pair and their standard errors match the printed ones."
EDGE="The paper does not say whether the bins at the edge of a band belong to it (Methods, Data Analysis, 'a symmetric 2 Hz band'). They are left out, as in the deposited MIs, and the other choice is shown."
PRE="The analysis starts from the deposited spectra. The authors' artifact removal, filtering, referencing and wavelet transform cannot be checked."
PEAK="The endogenous peak is one per participant from the average spectrum before stimulation, reading O2(a), limits 4 to 10 Hz. The deposited MIs use one peak per electrode from the eyes-closed state, which the paper does not say (Methods, Data Analysis, 'around the peak of the spectra'). It is shown and not judged."
E4="Electrode 4 of P005 is kept, though its deposited spectra do not give its deposited MIs. Results without it are shown."
O=[]
def o(c,out,notes,dev=None,meas=None,assumed=False,by=None):
    d={"claim":c,"outcome":out}
    if by: d["blocked_by"]=by
    d["notebook"]=NB; d["output"]="claim:"+c
    if meas: d["measured"]=meas
    if assumed: d["assumed"]=True
    d["notes"]=notes
    if dev: d["deviations"]=dev
    O.append(d)
R="reproduced"
o("static-osc-strength-endogenous",R,"In the deposited sweep at stimulation strength 2, the change in 7 Hz power is 2.14% at oscillation strength 0.5, 11.62% at 9.5 (the maximum) and 2.72% at 50. The maximum is inside the range for 99 of 100 stimulation strengths, all but 0.1. The raw difference in power, reading (iii), grows up to the strongest oscillation and has no inner maximum. Total power, reading (ii), cannot be formed from the sweep. Question for the authors, is the violet line of Figure 1F the percent change relative to power before stimulation at the same frequency.",
  ["Assumed that the change is taken in percent of the power before stimulation at the same frequency. The axis of Figure 1F, as the claims file reads it, is in percent, and the Results speak of 'enhancement of power'. The raw difference gives the other outcome."],assumed=True)
o("static-osc-strength-stimulation",R,"The deposited normalized power at 10 Hz falls from 0.162 to 0.0002 at stimulation strength 2, with no increasing step in 99. The same holds at all 100 stimulation strengths. In the rebuilt model, at 11 oscillation strengths, power at 10 Hz over 7 Hz power before, over total power, and raw all fall at every step.",
  ["The record does not say by what StimulationFrequency is normalized. The three readings were run on a rebuilt model, since they cannot be formed from the sweep, and all agree."])
o("static-stim-strength",R,"Power at 10 Hz never decreases with stimulation strength at any of 100 oscillation strengths. At oscillation strength 10 the change in 7 Hz power is 0.68% at stimulation 0.1, 11.59% at 2.1 (the maximum) and 5.52% at 10. Both parts hold at every oscillation strength, for the percent change and the raw difference. Past its maximum the change declines, where the legend says the increase is minimal.")
o("static-state-dependence",R,"In the deposited series 7 Hz power changes by 1.90% (eyes-closed) and 5.76% (eyes-open). In eyes-open the added power is 1.3e9 at 7 Hz and 3.8e7 at 10 Hz. The ratio of 10 Hz to 7 Hz power during stimulation is 0.169 for task-engaged, 0.0016 for eyes-open and 0.0002 for eyes-closed. All three parts also hold for a rebuilt model with the amplitudes read off Figure 1E and either response function. The response is present for all of its possible time in task-engaged and 0.51 of it in both other states, so the series do not show eyes-closed as more restricted than eyes-open.",
  ["The rebuilt model takes the sign of the sine, the 30 ms length of the response and its timing from the deposited series, as the paper gives none of them."])
o("network-eyes-closed",R,"The largest peak is at 5.08, 5.28 and 5.28 Hz before, during and after stimulation. The modulation index at its height is -0.034 during and -0.049 after, against 0.449 and 0.582 for eyes-open. It is smaller in eyes-closed under all four readings of the band. One deposited simulation per state, so no spread can be given.")
o("network-eyes-open",R,"Peak height at the endogenous frequency (6.84 Hz) is 246.6 before, 649.2 during and 932.2 after stimulation. At 10 Hz it is 7.0 before and 496.2 during. The three increases hold under all four readings of the band. The slow decay of the legend is not seen in the 5 s deposited (standard deviation of the series 0.313 in the first half of the epoch after stimulation, 0.375 in the second).")
o("network-task-engaged",R,"The largest peak before stimulation has a power of 7.0, against 246.6 (eyes-open) and 747.0 (eyes-closed). The largest peak above 4 Hz is at 9.97 Hz during stimulation (582.9, 3.0 before) and at 10.16 Hz after it (778.1, 6.3 before). No decay is seen within the epoch after stimulation (standard deviation 0.227 in the first half, 0.232 in the second).")
net=" With input 0.27 the full model oscillates at 7.03 Hz before stimulation, close to the deposited 6.84 Hz, but its endogenous power changes by a factor of only {} during stimulation, where the deposited simulation has 2.63. The condition is met in 0 of 22 runs (pulse readings (a) and (b), inputs 0.27 and 0.00, 100 and 300 units, five seeds). Pulses of 5 to 50 ms per phase, which contradict the text, raise 10 Hz power but not the endogenous peak at input 0.27. No choice that would make the model respond as in the deposit has a basis in the paper. Question for the authors, how was the 200 us pulse of amplitude 0.20 applied at a 1 ms step, how many units were used, and is Table 2 complete (with its eyes-closed input of 0.00 the model is silent)."
nd=["Simulated for this attempt from the equations and Table 2. They were read in the paper's JATS at Europe PMC, as the text file under paper/ drops the displayed equations.",
    "Connections are drawn with probability 0.8 and weight 1/(0.8 N), from 'sparse synaptic connectivity matrices with connection probability' (Methods, Computational Model).",
    "Higher power was judged over eight repetitions with a one-sided Wilcoxon signed-rank test at p < 0.05, a choice made here so that noise between epochs does not count."]
o("network-no-thalamus","blocked","The criterion asks that the full model first show network-eyes-open under the same choices, and it does not."+net.format("0.99 to 1.05")+" The runs without the thalamo-cortical loop are shown for information. They have no strong endogenous peak, and with pulses of 5 ms or more per phase 10 Hz power rises during stimulation and falls back after it.",nd,by="methods_underspecified")
o("network-no-cortico-cortical","blocked","The criterion asks that the full model first show network-eyes-open under the same choices, and it does not."+net.format("0.98 to 1.05"),nd,by="methods_underspecified")
o("artifact-suppression","blocked","The test needs the ECoG at 800 Hz before and after artifact removal. The record holds spectra computed after it, and no recorded voltage. The paper's data statement names only this record. A Zenodo search for the first author found one more deposit, 45783, with the same title and description and restricted files.",by="data_missing")
o("p001-stimulation-during",R,"Main readings, eyes-closed MI 0.0342 (standard error 0.0112, p = 0.0027), task-engaged 0.0414 (0.0113, p = 0.0003), n = 160 pairs each. Rule R is met by 9 of 18 combinations, for each unit, and by none with the wider band O3(b).",[PRE,UNIT,EDGE],[0.0342,0.0414])
o("p001-endogenous-during",R,"Main readings, eyes-closed MI 0.0106 (p = 0.288), task-engaged -0.0101 (p = 0.456), both within the paper's tolerance. With the edge bins included p is 0.229 and 0.532. An effect appears in 17 of 72 combinations. The deposited MIs give 0.0119 (p = 0.237) and -0.0036 (p = 0.777).",[PRE,UNIT,EDGE,PEAK],[0.0106,-0.0101])
o("p001-no-state-difference-during",R,"Main readings, two-sample p = 0.218 at the endogenous frequency and 0.650 at 10 Hz. No difference in any of 72 and 18 combinations. The paired test (O4) gives 0.133 and 0.591. The deposited MIs give 0.342 and 0.650.",[PRE,UNIT,EDGE,PEAK])
o("p001-peak-shift-during","not_reproduced","In none of the six readings of the criterion (ranges 5.6 to 11 Hz and 4 to 20 Hz, three units) does the task-engaged peak rise during stimulation. For single trials and electrodes at 5.6 to 11 Hz the median goes from 7.55 to 7.25 Hz (p = 0.655). The smallest p of the six is 0.183, with a fall. The eyes-closed peak does not shift. The measured values are P001's peak over both states, 7.3 Hz, and that 7.25 Hz. The result depends on the range, which the paper does not give. Of 180 other combinations of range and unit, 36 meet the criterion, all with a lower limit of 6.5 to 8 Hz. With trials averaged over electrodes and a search from 7 Hz the median during stimulation is 8.95 Hz with p = 0.0108, close to the printed 9 Hz and 0.010, so this is probably what the paper did. It was found by scanning the data and is not in the paper or the criterion, so it does not decide the outcome. Question for the authors, over which range was the peak searched, and were spectra averaged over electrodes first. The printed 7.1 Hz equals the median over electrodes of the eyes-closed peaks.",
  [PRE,"The paper does not give the range searched for the peak or the unit of the rank-sum test (Results, participant P001). The two ranges and three units of the claims file were run and agree. Others were scanned and are shown."],[7.3,7.25])
o("p001-peak-shift-after",R,"With the range 5.6 to 11 Hz the task-engaged median rises from 7.55 to 8.10 Hz for single trials and electrodes (p = 0.017), just inside the tolerance (8.055 to 9.845), and from 7.45 to 8.80 Hz for trials (p = 0.008). For electrodes the median is 8.70 Hz with p = 0.166. With 4 to 20 Hz no unit meets the criterion. Of 180 other combinations 76 meet it. With trials and a search from 7 to 20 Hz the median is 8.85 Hz with p = 0.013 (paper 8.95 Hz, 0.014). The question for the authors is that of p001-peak-shift-during.",
  [PRE,"Assumed that the peak is searched from 5.6 to 11 Hz, the first range of the claims file, which spans the endogenous and stimulation bands (M4). The paper gives no range. The range 4 to 20 Hz takes in the low-frequency peak and gives another outcome."],8.1,assumed=True)
o("p001-endogenous-after",R,"Main readings, eyes-closed MI 0.0309 (p = 0.010), task-engaged -0.0371 (p = 0.0019), difference p = 0.0001 (paired p = 0.0001). Rule R is met by 12 of 72 combinations, all with the 3 Hz band. With one peak per electrode the means are 0.0276 and -0.0320.",[PRE,UNIT,EDGE,PEAK],[0.0309,-0.0371])
o("p001-stimulation-after",R,"Main readings, task-engaged MI 0.0304 (p = 0.0022), eyes-closed -0.0017 (p = 0.867), difference p = 0.022 (paired p = 0.022). Rule R is met by 4 of 18 combinations, all with every trial and electrode pair as the unit and none with the wider band.",[PRE,UNIT,EDGE],[0.0304,-0.0017])
o("p005-endogenous-during",R,"Rule R is met by 9 of 54 combinations and not by the main readings. There eyes-open is 0.0390 (p = 0.0004) and eyes-closed 0.0020 (p = 0.905), but the difference has p = 0.076. The measured values are the first combination that meets the rule in the order of the claims file with the unit of the deposited MIs, one peak per state with the edge bins included (0.0415 and 0.0008, difference p = 0.049). With electrodes as the unit and the main bands the difference has p = 0.042. One peak per electrode gives 0.0404 and -0.0046, p = 0.026, and the deposited MIs p = 0.039 (paper 0.04). Without electrode 4 the main difference has p = 0.082. Question for the authors, was the endogenous band centred on each electrode's own eyes-closed peak.",
  [PRE,UNIT,"Assumed one endogenous peak per state, reading O2(b), as the paper does not say which spectra the peak is taken from. The band the deposited MIs use, one peak per electrode, gives the same outcome. One peak per participant does not.",EDGE+" Here the combination that meets the rule with one peak per state includes them.",E4],[0.0415,0.0008],assumed=True)
o("p005-endogenous-after",R,"Main readings, eyes-open MI 0.0370 (p = 0.008), eyes-closed -0.0791 (p < 0.0001), difference p < 0.0001. Rule R is met by 29 of 54 combinations, and by the main readings without electrode 4 (0.0364 and -0.0787).",[PRE,UNIT,EDGE,PEAK,E4],[0.037,-0.0791])
o("p005-stimulation-during",R,"Rule R is met by 2 of 18 combinations, those with the band O3(b), 10 +/- 2 Hz (eyes-open -0.0241, p = 0.006, eyes-closed -0.0440, p = 0.004). Under the main readings both means are negative and within tolerance, but eyes-open is not significant (-0.0189, p = 0.079, eyes-closed -0.0326, p = 0.040). The gap comes from electrode 4, whose spectra do not give its deposited MIs. Without it the main readings meet the rule (-0.0242, p = 0.031, and -0.0329, p = 0.043). The deposited MIs give -0.0226 (p = 0.031) and -0.0308 (p = 0.043), as printed. Question for the authors, which data are right for electrode 4 of P005.",
  [PRE,UNIT,"Assumed the wider band, 10 +/- 2 Hz, reading O3(b) of 'a symmetric 2 Hz band' (Methods, Data Analysis). The deposited MIs use 9.1 to 10.9 Hz, with which the outcome holds only when electrode 4 is left out.",EDGE,E4],[-0.0241,-0.044],assumed=True)
o("p005-stimulation-after",R,"Main readings, eyes-open MI 0.0139 (p = 0.162), eyes-closed -0.0488 (p = 0.0012). Rule R is met by 12 of 18 combinations. The states differ (p = 0.0007), as Figure 4B marks. The deposited eyes-open MIs have a mean of 0.0102 and a standard error of 0.0094, so the printed error of 0.001 is probably a misprint.",[PRE,UNIT,EDGE,E4],[0.0139,-0.0488])
o("p008-endogenous-during",R,"Main readings, eyes-closed MI 0.0497 (p = 0.0005), eyes-open 0.0457 (p < 0.0001), difference p = 0.807 (paired 0.800). Rule R is met by 24 of 54 combinations.",[PRE,UNIT,EDGE,PEAK],[0.0497,0.0457])
o("p008-stimulation-during",R,"Main readings, eyes-closed MI 0.0831 (p < 0.0001), eyes-open 0.0611 (p = 0.0025), difference p = 0.397 (paired 0.245). Rule R is met by 16 of 18 combinations.",[PRE,UNIT,EDGE],[0.0831,0.0611])
o("p008-stimulation-after",R,"Main readings, eyes-closed MI 0.0427 (p = 0.0049), eyes-open -0.0142 (p = 0.282), difference p = 0.0045 (paired 0.0047). Rule R is met by 12 of 18 combinations.",[PRE,UNIT,EDGE],[0.0427,-0.0142])
o("p008-endogenous-after",R,"Main readings, eyes-closed MI -0.0181 (p = 0.173), eyes-open 0.0170 (p = 0.092). Six of 54 combinations find an effect, in eyes-closed. The states differ by the two-sample test (p = 0.035), which is reported and not judged. In the deposited MIs the paired test gives p = 0.047 and the two-sample test 0.057, so the asterisk of Figure 4B fits the paired test its legend names.",[PRE,UNIT,EDGE,PEAK])
o("figs5-local-enhancement",R,"Main readings, mean MI at 10 Hz 0.114 within 20 mm (114 pairs, p = 2.2e-9) and 0.0059 beyond (630 pairs, p = 0.305). All 12 combinations agree. No pair is at exactly 20 mm. The absence of change beyond 20 mm holds only for the pool. P001 (0.026, p = 0.002) and P008 (0.044, p < 0.001) rise there and P005 falls (-0.041, p < 0.001). Within 20 mm all three are raised. Residual power at 30 to 50 Hz near the electrodes during stimulation means that some of the local 10 Hz rise may be left over from the stimulation artifact.",
  [PRE,EDGE,"The record does not describe the order of the distance rows. They were matched to trials by stimulated pair, checked on the stimulating electrodes. That the group of five rows of P005 covers three eyes-closed trials is an assumption, from the count of 9 and 8 trials.","Distances are used as deposited. They are to the centre of the stimulated pair, as both stimulating electrodes lie about 5 mm away."])
def fd(kind,st,sev=None,tag=None,about=None):
    d={"kind":kind}
    if about: d["about"]=about
    if sev: d["severity"]=sev
    d["statement"]=st
    if tag: d["notebook"]=NB; d["output"]=tag
    return d
F=[
fd("other","For electrode 4 of P005 the deposited modulation indices cannot be obtained from the deposited spectra, in either state, epoch or band. The indices differ by up to 0.43. For the other 37 electrodes they agree to 1e-6 or better. The spectra and the indices of this electrode come from different data, and the file does not show which is right. With the deposited spectra one of the paper's tests for P005 (10 Hz, eyes-open, during stimulation) is no longer significant.","major","finding-mi-recomputed","data"),
fd("metadata_insufficient","The rows of ElectrodeDistance are described as trials, but their order is not given and differs between participants. P001 has all eyes-closed trials first. P005 and P008 have rows grouped by stimulated pair, with the two states mixed. P008 has 12 rows with no values among 32, for 20 trials. Taking the rows in file order gives wrong distances for P005 and P008. The order can be worked out from the stimulating electrodes, whose spectra are zero.","major","finding-distance-rows"),
fd("data_missing","The recorded ECoG is not in the record, only spectra computed after artifact removal and filtering. The artifact removal of Figure 3, on which every result during stimulation rests, cannot be checked. The simulations of S1 Fig, without the thalamo-cortical or the cortico-cortical loop, are not in the record either.","major","claim:artifact-suppression"),
fd("other","The parameter sweep of the summation model does not agree with the example series of the same model. For an oscillation 9 times as strong as the stimulation, 7 Hz power rises by 7.09% in the sweep and 1.90% in the series. For a ratio of 3 it is 8.00% and 5.76%. The record does not say how the two differ, nor by what the sweep's StimulationFrequency is normalized.","minor","finding-sweep-differs","data"),
fd("metadata_insufficient","Several conventions of the file are not described. All-zero spectra mark the stimulating electrodes. The modulation indices are stored electrode by trial, the reverse of the spectra. MI_Stim_Stim means the stimulation band during stimulation. The electrodes have no names or positions, and the power has no unit.","minor","sanity"),
fd("other","Trial and electrode counts differ from Table 1. P005 has 17 trials where the table gives 18. P001 has 12 electrodes where it gives 24 parietal ones, and P005 has 16 where it gives 12.","minor","sanity","data"),
fd("other","During stimulation, within 20 mm of the stimulated pair, power at 30, 40 and 50 Hz is a median 5 to 10% above that of the neighbouring frequencies, relative to before stimulation. It is not so further away or after stimulation. It may be left over from the stimulation artifact or a response locked to the pulses, and the spectra cannot tell which. A user of the 10 Hz values near the electrodes should allow for it.","minor","finding-harmonics-near","data"),
fd("methods_unavailable","The paper centres the endogenous band 'around the peak of the spectra' without saying which. The deposited modulation indices show one peak per electrode, taken from its eyes-closed spectrum before stimulation and used for both states. Can the authors confirm this. The printed 7.1 Hz of P001 is the median of these peaks."),
fd("methods_unavailable","The range searched for the peak frequency of P001, and whether spectra were averaged over electrodes first, are not given. The shift during stimulation is absent for searches from 4 or 5.6 Hz, and appears with nearly the printed values for a search from 7 Hz on spectra averaged over electrodes. Can the authors say what was used."),
fd("methods_unavailable","The network model as printed does not respond to the stimulation. A pulse of 0.20 for 200 us per phase leaves the rebuilt eyes-open state unchanged, where the deposited simulation has 2.6 times the endogenous power and 71 times the 10 Hz power during stimulation. With the eyes-closed input of Table 2, 0.00, the rebuilt model does not oscillate, where the deposited one does. The number of units is not given and the pulse is shorter than the time step. Can the authors give the code or the missing settings."),
fd("methods_unavailable","The unit and n of the t tests are not stated. The deposited indices show that every trial and electrode pair was taken as independent (80 to 160 per state), from 8 to 14 trials. With trials as the unit almost none of the differences is significant."),
fd("methods_unavailable","The violet line of Figure 1F is a change in power without a stated reference. As a percentage it has the maximum at intermediate strength that the text describes, and as a raw difference it does not. Can the authors confirm the percentage."),
fd("paper_inconsistency","The response function is printed as t.exp(-0.01t), with t in ms, but the deposited series are fitted by t.exp(-0.2t), cut at 30 ms (RMS difference 0.04 to 0.09 against 0.24 to 0.35)."),
fd("paper_inconsistency","The eyes-open MI of P005 at 10 Hz after stimulation is printed as 0.010 +/- 0.001 with p = 0.280. The deposited indices give 0.0102 with a standard error of 0.0094 and p = 0.280."),
fd("paper_inconsistency","The Results and Methods name a two-sample t test for the difference between states and the legend of Figure 4B a paired one. For P008's endogenous frequency after stimulation, which the figure marks as different and the text does not mention, the deposited indices give p = 0.047 paired and 0.057 two-sample."),
fd("paper_inconsistency","S5 Fig and the Results report no change at 10 Hz beyond 20 mm. That holds for the three participants pooled. Each of them changes there, P001 and P008 upwards and P005 downwards."),
]
A={"schema_version":3,"id":"alagapan-2016-01","datasets":[{"archive":"zenodo","id":"45811","version":"45811","doi":"10.5281/zenodo.45811","relation":"primary"}],
"paper":"doi:10.1371/journal.pbio.1002424","date":"@@","entry":"alagapan-2016","provenance":{"kind":"agent","accountable":{"name":"CatalystNeuro"},"agent":{"harness":"Claude Code","model":"claude-opus-5-6","protocol":"pilot-20"},"runner":{"platform":"GitHub Actions","url":"https://github.com/encorescience/encore-registry/actions/runs/52047219937"}},"outcomes":O,"findings":F}
t=yaml.safe_dump(A,sort_keys=False,width=100,allow_unicode=True).replace("'@@'","2026-12-27")
open(sys.argv[1],"w").write(t)
for w in (chr(8212),"rather"): assert w not in t
from collections import Counter; print(Counter(x["outcome"] for x in O),len(O))
E
VIRTUAL_ENV=$TMPDIR/v uv pip install -q pyyaml
cd $TMPDIR/b; sed -i 's/print("\\\\nMean MI per 5 mm bin (centre):")/print("\\\\nMean MI per 5 mm bin (centre; the last bin holds everything beyond 92.5 mm):")/' cells.py; grep -c "last bin holds" cells.py
R= $TMPDIR/v/bin/python att.py $R/attempts/alagapan-2016-01.yaml && $TMPDIR/v/bin/python build.py . $R/entries/alagapan-2016/reproduce_alagapan_2016.ipynb; $TMPDIR/v/bin/python readme.py . > $R/entries/alagapan-2016/README.md
cd $R; grep -nE "—|\brather\b" entries/alagapan-2016/{README.md,entry.yaml,dcs.py,*.ipynb} | cut -c1-200; python3 tools/entry.py check entries/alagapan-2016
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/b; sed -i 's/With trials as the unit almost none of the differences is significant\./With trials as the unit, no combination of readings gives the paper'"'"'s result for the five claims with a significant difference between states./' att.py; R= $TMPDIR/v/bin/python att.py $R/attempts/alagapan-2016-01.yaml; cd $R; rm -rf entries/alagapan-2016/__pycache__; (time python3 tools/entry.py all entries/alagapan-2016) 2>&1 | tail -6; python3 tools/entry.py handover entries/alagapan-2016; python3 tools/claims_check.py claims/alagapan-2016.yaml 2>&1 | tail -3; git status --short | grep -v '^?? \.' | head; rm -rf entries/alagapan-2016/__pycache__; ls entries/alagapan-2016 executed/alagapan-2016/handover; date -u
$TMPDIR/v/bin/python - <<'E'
import nbformat as nb
n=nb.read('executed/alagapan-2016/handover/reproduce_alagapan_2016.ipynb',4); print(len(n.cells),[c.source[:60] for c in n.cells if 'Result:' in c.source or 'Summary' in c.source])
m=nb.read('executed/alagapan-2016/reproduce_alagapan_2016.ipynb',4)
for c in m.cells:
    t=str(c.metadata.get('tags'))
    if any(k in t for k in('peak-shift-during','harmonics','thalamus','cortico-cort')): s=''.join(o.get('text','') for o in c.outputs); print(t,[l for l in s.splitlines() if 'condition met' in l or '40 Hz' in l or '7-12  c' in l])
E
```

```
Counter({'reproduced': 22, 'blocked': 3, 'not_reproduced': 1}) 26
0 error(s)
pass  reproduce_alagapan_2016.ipynb  (310 s)

real	5m27.006s
user	18m31.696s
sys	0m5.002s
wrote executed/alagapan-2016/handover
checker does not know (a garbled PDF glyph, "p = 0.04, 0.05 and 0.16") is reported, to be
confirmed by reading. Exits non-zero on any problem.

?? attempts/alagapan-2016-01.yaml
?? entries/alagapan-2016/
?? scripts
entries/alagapan-2016:
README.md
dcs.py
entry.yaml
reproduce_alagapan_2016.ipynb
requirements.in
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la scripts | head; git status --short claims questions docs tools | head
```

```
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 27 02:56 scripts
```

**Agent**

The attempt on alagapan-2016 is recorded: 22 of 26 claims reproduced, 1 not reproduced and 3 blocked. The entry passes `tools/entry.py all`, and the handover for the verifier is built. Nothing was committed. `git status` also lists an untracked `scripts`; it is a sandbox placeholder, not mine, and should not be staged.

## 1. Outcomes

| Claim | Outcome |
|---|---|
| static-osc-strength-endogenous | reproduced, assumed (percent change) |
| static-osc-strength-stimulation, static-stim-strength, static-state-dependence | reproduced |
| network-eyes-closed, network-eyes-open, network-task-engaged | reproduced |
| network-no-thalamus, network-no-cortico-cortical | blocked, `methods_underspecified` |
| artifact-suppression | blocked, `data_missing` (no recorded voltage) |
| p001-stimulation-during, p001-endogenous-during, p001-no-state-difference-during | reproduced |
| p001-peak-shift-during | **not reproduced** |
| p001-peak-shift-after | reproduced, assumed (search range) |
| p001-endogenous-after, p001-stimulation-after | reproduced |
| p005-endogenous-during | reproduced, assumed (which endogenous peak) |
| p005-stimulation-during | reproduced, assumed (band width) |
| p005-endogenous-after, p005-stimulation-after | reproduced |
| p008-endogenous-during, p008-endogenous-after, p008-stimulation-during, p008-stimulation-after | reproduced |
| figs5-local-enhancement | reproduced when participants are pooled |

- **The claim not reproduced is fragile.** Neither search range in the claims file shows P001's peak shifting during stimulation. Searching from 7 Hz on trial-averaged spectra gives 8.95 Hz, p = 0.0108; the paper prints 9 Hz, p = 0.010. I found that range by scanning the data, so it is reported but does not decide the outcome.
- **The S5 Fig result hides differences.** "No change beyond 20 mm" holds only for the pool: P001 and P008 rise there, P005 falls, and they cancel.

## 2. The dataset, assumptions and questions

**Findings about the data**
- **P005, electrode 4 (major):** its deposited modulation indices do not follow from its deposited spectra. The other 37 electrodes agree to 1e-6 or better.
- **Distance table (major):** the row order is undocumented and differs between participants. Taken in file order, distances are wrong for P005 and P008. P008 also has 12 empty rows.
- **Missing data (major):** the raw ECoG and the S1 Fig simulations are not in the record.
- **Minor:**
  - The static model's parameter sweep disagrees with its example series.
  - Trial and electrode counts differ from Table 1.
  - Several file conventions are undocumented.
  - Some power remains at 30 to 50 Hz near the electrodes during stimulation.

**Assumptions:** the four marked in the table. I also assumed that P005's group of five distance rows covers three eyes-closed trials.

**Questions for the paper's authors**
1. Was the endogenous band centred on each electrode's own eyes-closed peak? The deposited indices show this, and the paper does not say it.
2. What range was searched for P001's peak, and were spectra averaged over electrodes first?
3. How was the network model stimulated? With the printed pulse and Table 2 values, the rebuilt model does not respond, and its eyes-closed state does not oscillate.
4. Is the violet line in Figure 1F a percent change?
5. Which data are right for P005's electrode 4?

**Questions for a reader:** none.

## 3. Points where the protocol was unclear

1. **A reading found in the data.** It does not say what to do when the data reveal a method the criterion does not list (per-electrode peaks, the 7 Hz search). I showed both and let neither decide an outcome.
2. **When to set `assumed`.** It is unclear for a rule met by "any combination of readings". I set it where the main readings fail or the listed readings disagree.
3. **Which value to record under `measured`** when only some combinations pass. I used a passing combination and named it in the notes.
4. **Band edges.** Neither the paper nor the claims file says whether edge bins count. I ran both; the main reading leaves them out, as the deposited indices do.
5. **"Higher than before" in a noisy simulation.** The criterion gives no test. I used eight repetitions and a one-sided Wilcoxon test.
6. **A failed precondition inside a criterion.** No blocking reason is named for it. I used `methods_underspecified`.
7. **Equations missing from `paper/`.** The text file drops them, so I read them at Europe PMC.
8. **A sibling deposit.** Zenodo record 45783 has the same title and restricted files. The protocol does not cover this; I noted it and did not use it.
9. **Severity when it is unknown which of two arrays is wrong.** I used `major`, following the "at most major" rule.

## 4. Runtime and failures

The notebook takes about 5 minutes, nearly all of it network simulation. The whole attempt took about 50 minutes of the 5 hours. No analysis had to be cut for time or memory, and nothing in the final run failed.

The entry is in `entries/alagapan-2016/` and the record is `attempts/alagapan-2016-01.yaml`.

## End of run

50 turns, 36 minutes, $5.78 at API prices, result: success.
