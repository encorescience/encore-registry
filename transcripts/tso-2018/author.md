# tso-2018 · author · run 52840438303

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat docs/protocol.md; ls; ls paper entries claims attempts
```

```
<persisted-output>
Output too large (88.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/1313580c-e80d-4ccc-ba6a-9c2cd6d78fca/tool-results/bxqed7u1h.txt

Preview (first 2KB):
Wed Dec 30 21:30:53 UTC 2026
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

**Agent calls Bash**

```bash
cat claims/tso-2018.yaml docs/archives/openneuro.md; ls -la paper; wc paper/*
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "allow_large": true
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
 "file_path": "claims/tso-2018.yaml",
 "allow_large": true
}
```

```
1	# Claims for Tso, Rutherford, Fang, Angstadt & Taylor (2018), PLOS ONE 13(5), e0196503, "The 'social
2	# brain' is highly sensitive to the mere presence of social information: An automated meta-analysis
3	# and an independent study", doi:10.1371/journal.pone.0196503, tested on OPENNEURO:ds001339.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-30,
5	# protocol as stated in docs/protocol.md (Reader).
6	#
7	# Text read: the version of record as served by PubMed Central (PMC5933734), full text including the
8	# Methods, both tables and all legends, in paper/10.1371-journal.pone.0196503.txt, and the only
9	# supplement, S1 Table (the IAPS image numbers per condition). There is no PDF under paper/ and the
10	# text garbles Table 2 and leaves out the figures and the data availability statement, so these were
11	# read from the publisher's copy of the same article (journals.plos.org, article XML and the images of
12	# Figures 1 to 3). Bayes factors in Figure 3 are printed numbers in that image.
13	#
14	# Code. The paper links no analysis code. It names SPM8, SPM12, FSL (mcflirt) and the anovaBF command
15	# of the R package BayesFactor. Every method below is from the text, a legend or a table, or is named
16	# as open. The data availability statement gives the dataset (openneuro ds001339 version 00001,
17	# doi:10.5281/zenodo.1210217) and the NeuroSynth page of the term "social".
18	#
19	# Data the paper used, as it reports them (Materials and methods). Fifteen healthy participants, one
20	# lost to archival errors, so 14 (4 female), 23 to 50 years (mean 38.6, SD 10.1). Appraisal task with
[... 388 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/archives/openneuro.md; ls -la . paper entries entries/fouke-2025 claims attempts tools; wc paper/*; nproc; free -g; df -h .
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +1900 docs/archives/openneuro.md; ls entries entries/fouke-2025 tools; wc paper/*; nproc; free -g; df -h . | tail -1; ls papers questions; cat papers/datasets/tso-2018.yaml; ls papers/author-notes
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat paper/*0196503.txt | head -c 60000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat README.md | head -150; cat attempts/fouke-2025-01.yaml | head -c 24000; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in entries/fouke-2025/README.md
```

```
<persisted-output>
Output too large (36KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/1313580c-e80d-4ccc-ba6a-9c2cd6d78fca/tool-results/bmiicwsxz.txt

Preview (first 2KB):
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
[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
cat tools/entry.py | head -c 28000; which Rscript R octave matlab fsl flirt singularity apptainer docker
```

```
Exit code 1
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
[... 150 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; grep -v '^$' paper/*0196503.txt | sed -n '14,75p' | cut -c1-6000 | head -c 29000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -la paper entries/fouke-2025 questions 2>/dev/null| head -40; ls questions | grep tso; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in entries/fouke-2025/README.md; head -c 9000 attempts/fouke-2025-01.yaml
```

```
entries/fouke-2025:
total 148
drwxr-xr-x   2 runner runner  4096 Dec 30 21:09 .
drwxr-xr-x 750 runner runner 24576 Dec 30 21:09 ..
-rw-r--r--   1 runner runner  2144 Dec 30 21:09 README.md
-rw-r--r--   1 runner runner   907 Dec 30 21:09 entry.yaml
-rw-r--r--   1 runner runner 16218 Dec 30 21:09 omr.py
-rw-r--r--   1 runner runner 79403 Dec 30 21:09 reproduce_fouke_2025.ipynb
-rw-r--r--   1 runner runner    61 Dec 30 21:09 requirements.in
-rw-r--r--   1 runner runner  5989 Dec 30 21:09 requirements.lock.txt

paper:
total 60
drwxr-xr-x  2 runner runner  4096 Dec 30 21:30 .
drwxr-xr-x 20 runner runner  4096 Dec 30 21:31 ..
-rw-r--r--  1 runner runner 13705 Dec 30 21:30 10.1371-journal.pone.0196503.supp-pone.0196503.s001.docx
-rw-r--r--  1 runner runner 35094 Dec 30 21:30 10.1371-journal.pone.0196503.txt

questions:
total 2128
[... 239 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/ls.py <<'E'
import requests,json,sys
for tag in ["00001","00002","00003"]:
    q='{ snapshot(datasetId: "ds001339", tag: "%s") { created description { Name ReferencesAndLinks HowToAcknowledge DatasetDOI } files(recursive: true) { filename size annexed directory id urls } } }'%tag
    r=requests.post("https://openneuro.org/crn/graphql",json={"query":q}).json()
    s=(r.get("data") or {}).get("snapshot")
    if not s: print(tag,str(r)[:500]); continue
    print(tag,s["created"],s["description"],len(s["files"]))
    json.dump(s,open(sys.argv[1]+f"/files_{tag}.json","w"))
    if tag=="00003":
        for f in s["files"]: 
            if 'sub-' not in f["filename"] or 'sub-01' in f["filename"]: print(f["filename"],f["size"],f["id"],f["urls"][:1])
E
python3 $TMPDIR/ls.py $TMPDIR; python3 --version; uv --version
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/ls.py", line 1, in <module>
    import requests,json,sys
ModuleNotFoundError: No module named 'requests'
Python 3.13.18
uv 0.14.0 (x86_64-unknown-linux-gnu)
```

**Agent calls Bash**

```bash
cd $TMPDIR && uv venv -q -p 3.13 v && VIRTUAL_ENV=$TMPDIR/v uv pip install -q requests fsspec aiohttp nibabel nilearn scipy pandas numpy matplotlib python-docx nbformat pyyaml && time v/bin/python ls.py $TMPDIR; free -g|head -2; nproc
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; which python3 python; python -c "import yaml,nbformat;print('ok')"; df -h . | tail -1; ls /home/runner/.cache 2>/dev/null; curl -sI https://api.github.com/repos/neurosynth/neurosynth-data | head -3; curl -sI https://neurosynth.org/analyses/terms/social/ | head -3; curl -sI https://pypi.org/simple/antspyx/ | head -1; curl -sI https://conda.anaconda.org/conda-forge/linux-64/repodata.json | head -1; curl -sI https://fsl.fmrib.ox.ac.uk/fsldownloads/fslconda/public/ | head -1
```

```
00001 2018-07-18T03:06:49.000Z {'Name': 'SocialBrain', 'ReferencesAndLinks': ['The social brain is highly sensitive to the mere presence of social information: An automated meta-analysis and an independent study'], 'HowToAcknowledge': 'When using this data please cite', 'DatasetDOI': '10.52181/zenodod.1210217'} 171
00002 2018-07-18T03:09:01.000Z {'Name': 'SocialBrain', 'ReferencesAndLinks': ['The social brain is highly sensitive to the mere presence of social information: An automated meta-analysis and an independent study'], 'HowToAcknowledge': 'When using this data please cite:\nTso IF, Rutherford S, Fang Y, Angstadt M, Taylor SF. (2018). The "social brain" is highly sensitive to the mere presence of social information: An automated meta-analysis and an independent study. PLoS ONE. Doi: 10.1371/journal.pone.0196503', 'DatasetDOI': '10.52181/zenodod.1210217'} 171
00003 2018-07-18T03:10:14.000Z {'Name': 'SocialBrain', 'ReferencesAndLinks': ['The social brain is highly sensitive to the mere presence of social information: An automated meta-analysis and an independent study'], 'HowToAcknowledge': 'When using this data please cite:\nTso IF, Rutherford S, Fang Y, Angstadt M, Taylor SF. (2018). The "social brain" is highly sensitive to the mere presence of social information: An automated meta-analysis and an independent study. PLoS ONE. Doi: 10.1371/journal.pone.0196503', 'DatasetDOI': '10.52181/zenodod.1210217'} 172
CHANGES 194 039eeb630368ad8585951aa02197bbec0608aa55 ['https://openneuro.org/crn/datasets/ds001339/objects/039eeb630368ad8585951aa02197bbec0608aa55?filename=CHANGES']
dataset_description.json 813 0ffb560ef45acb1afd616230983f84acd0df18cc ['https://openneuro.org/crn/datasets/ds001339/objects/0ffb560ef45acb1afd616230983f84acd0df18cc?filename=dataset_description.json']
.gitattributes 284 9033cfb3fffc6cd7fc6678ff17eddba7acb2fcd0 ['https://openneuro.org/crn/datasets/ds001339/objects/9033cfb3fffc6cd7fc6678ff17eddba7acb2fcd0?filename=.gitattributes']
task-iaps_bold
[... 22 more lines not kept]
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cat > $TMPDIR/meta.py <<'E'
import requests,json,sys,io
import pandas as pd, nibabel as nib, fsspec, gzip
D=sys.argv[1]
S={t:json.load(open(f"{D}/files_{t}.json")) for t in ["00001","00002","00003"]}
F={f["filename"]:f for f in S["00003"]["files"]}
for t in ["00001","00002"]:
    G={f["filename"]:f for f in S[t]["files"]}
    print(t,[k for k in set(F)|set(G) if (F.get(k,{}).get("id")!=G.get(k,{}).get("id"))])
for k in ["CHANGES","dataset_description.json","task-iaps_bold.json"]: print(k,requests.get(F[k]["urls"][0]).text)
ids={}
for k,f in F.items(): ids.setdefault(f["id"],[]).append(k)
print("dup",[v for v in ids.values() if len(v)>1])
E_={}
for k in sorted(F):
    if k.endswith("events.tsv"): E_[k]=pd.read_csv(io.StringIO(requests.get(F[k]["urls"][0]).text),sep="\t")
pd.to_pickle(E_,D+"/ev.pkl")
k=list(E_)[0]; print(k); print(E_[k].to_string())
print({tuple(e.columns) for e in E_.values()})
for k,e in E_.items(): print(k[11:],len(e),e.isna().sum().sum(),e.iloc[:, :2].agg(['min','max']).values.tolist(), dict(e.iloc[:,2].value_counts()))
for k in sorted(F):
    if k.endswith(".nii"):
        with fsspec.open(F[k]["urls"][0],block_size=65536) as fh: b=fh.read(352)
        h=nib.Nifti1Header.from_fileobj(io.BytesIO(b[:348]+b"\0"*4))
        if 'sub-01' in k or 'sub-02' in k or 'run-01' in k or 'anat' in k: print(k[7:],h.get_data_shape(),h.get_zooms(),h.get_data_dtype(),h['qform_code'],h['sform_code'],h['descrip'],h.get_xyzt_units(),h.get_best_affine().round(2).tolist())
E
$TMPDIR/v/bin/python $TMPDIR/meta.py $TMPDIR > $TMPDIR/meta.txt 2>&1; head -c 26000 $TMPDIR/meta.txt
```

**Agent calls Bash**

```bash
cd $TMPDIR; curl -s https://api.github.com/repos/neurosynth/neurosynth-data/contents | grep -E '"(name|size)"'; curl -s "https://api.github.com/repos/neurosynth/neurosynth-data/commits?per_page=60" | grep -E '"(sha|date|message)"' | head -120; curl -s -m 60 "http://web.archive.org/cdx/search/cdx?url=neurosynth.org/analyses/terms/social*&limit=60"; curl -sI https://neurosynth.org/ | head -5; curl -s -m 60 "https://neurosynth.org/api/v2/analyses/social" | head -c 600
```

**Agent calls Bash**

```bash
$TMPDIR/v/bin/python - <<'E'
import docx
d=docx.Document("paper/10.1371-journal.pone.0196503.supp-pone.0196503.s001.docx")
for p in d.paragraphs: print("P",p.text)
for t in d.tables:
    for r in t.rows: print([c.text for c in r.cells])
E
```

```
00001 ['sub-06/func/sub-06_task-iaps_run-01_bold.nii', 'sub-04/func/sub-04_task-iaps_run-02_events.tsv', 'sub-14/func/sub-14_task-iaps_run-01_events.tsv', 'sub-01/func/sub-01_task-iaps_run-05_bold.nii', 'sub-12/func/sub-12_task-iaps_run-04_events.tsv', 'sub-05/func/sub-05_task-iaps_run-04_events.tsv', 'sub-09/func/sub-09_task-iaps_run-02_events.tsv', 'sub-05/func/sub-05_task-iaps_run-02_events.tsv', 'sub-06/func/sub-06_task-iaps_run-03_bold.nii', 'sub-09/func/sub-09_task-iaps_run-01_events.tsv', 'sub-06/func/sub-06_task-iaps_run-02_bold.nii', 'sub-10/func/sub-10_task-iaps_run-04_bold.nii', 'sub-14/func/sub-14_task-iaps_run-01_bold.nii', 'sub-03/func/sub-03_task-iaps_run-04_events.tsv', 'sub-12/func/sub-12_task-iaps_run-02_bold.nii', 'sub-14/func/sub-14_task-iaps_run-02_events.tsv', 'sub-02/func/sub-02_task-iaps_run-02_bold.nii', 'sub-13/func/sub-13_task-iaps_run-04_events.tsv', 'sub-04/func/sub-04_task-iaps_run-03_events.tsv', 'sub-07/func/sub-07_task-iaps_run-03_bold.nii', 'sub-03/func/sub-03_task-iaps_run-03_bold.nii', 'sub-11/func/sub-11_task-iaps_run-05_events.tsv', 'sub-02/func/sub-02_task-iaps_run-02_events.tsv', 'sub-06/func/sub-06_task-iaps_run-01_events.tsv', 'sub-13/func/sub-13_task-iaps_run-03_bold.nii', 'sub-09/func/sub-09_task-iaps_run-05_events.tsv', 'sub-11/func/sub-11_task-iaps_run-05_bold.nii', 'sub-11/func/sub-11_task-iaps_run-01_bold.nii', 'sub-01/func/sub-01_task-iaps_run-01_bold.nii', 'sub-07/func/sub-07_task-iaps_run-04_events.tsv', 'sub-06/func/sub-06_task-iaps_run-03_events.tsv', 'sub-08/func/sub-08_task-iaps_run-03_bold.nii', 'sub-14/func/sub-14_task-iaps_run-04_bold.nii', 'sub-07/func/sub-07_task-iaps_run-01_bold.nii', 'sub-09/func/sub-09_task-iaps_run-04_events.tsv', 'sub-09/func/sub-09_task-iaps_run-01_bold.nii', 'sub-06/func/sub-06_task-iaps_run-05_bold.nii', 'sub-07/func/sub-07_task-iaps_run-04_bold.nii', 'sub-13/func/sub-13_task-iaps_run-01_events.tsv', 'sub-10/func/sub-10_task-iaps_run-03_events.tsv', 'sub-10/func/sub-10_task-iaps_run
[... 146 more lines not kept]
```

Result: the fetched text is not kept.

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR; grep -n "anat/\|sub-04\|sub-14\|sub-02/func" meta.txt | grep -v "^[12]:\|_events.tsv 48" | cut -c1-420 | grep nii
cat > chk.py <<'E'
import json,pandas as pd,requests,io
S={t:{f["filename"]:f for f in json.load(open(f"files_{t}.json"))["files"]} for t in ["00001","00002","00003"]}
for t,F in S.items():
    ids={}
    for k,f in F.items(): ids.setdefault(f["id"],[]).append(k)
    print(t,"dups",[v for v in ids.values() if len(v)>1])
    print(t,F["sub-04/func/sub-04_task-iaps_run-05_events.tsv"]["size"])
k="sub-04/func/sub-04_task-iaps_run-01_events.tsv"
print(requests.get(S["00001"][k]["urls"][0]).text[:700])
print(repr(requests.get(S["00003"][k.replace("run-01","run-05")]["urls"][0]).text))
print(requests.get(S["00001"][k.replace("run-01","run-05")]["urls"][0]).text[:300])
print(requests.get(S["00001"]["task-iaps_bold.json"]["urls"][0]).text)
E=pd.read_pickle("ev.pkl")
a={k[7+5:].split("/")[-1]:v for k,v in E.items()}
g=lambda s,r:E[f"sub-{s:02d}/func/sub-{s:02d}_task-iaps_run-{r:02d}_events.tsv"]
for r in range(1,6):
    seqs={}
    for s in range(1,15):
        e=g(s,r); bl=tuple(e.image.str.split("\\").str[0].iloc[::4]) if len(e) else ()
        seqs.setdefault(tuple(e.image),[]).append(s)
        if s in(1,2,4,14): print(r,s,bl)
    print(r,"identical image sequences",[v for v in seqs.values() if len(v)>1])
al=pd.concat([v.assign(s=k[4:6]) for k,v in E.items()]); al["code"]=al.image.str.split("\\").str[0]; al["num"]=al.image.str.extract(r"(\d+)\.bmp")[0]
print(al[~al.code.str.startswith("Blank")].groupby("code").num.nunique()); print(al.groupby("s").num.nunique()); print(al.duration.describe())
E
v/bin/python chk.py
cat > ns.py <<'E'
import requests,gzip,io,numpy as np,pandas as pd,scipy.sparse as sp
c="209c33cd009d0b069398a802198b41b9c488b9b7"; b=f"https://raw.githubusercontent.com/neurosynth/neurosynth-data/{c}/data-neurosynth_version-"
for v in range(3,8):
    voc=requests.get(f"{b}{v}_vocab-terms_vocabulary.txt").text.split("\n")
    X=sp.load_npz(io.BytesIO(requests.get(f"{b}{v}_vocab-terms_source-abstract_type-tfidf_features.npz").content)).tocsc()
    m=pd.read_csv(io.BytesIO(requests.get(f"{b}{v}_metadata.tsv.gz").content),sep="\t",compression="gzip")
    co=pd.read_csv(io.BytesIO(requests.get(f"{b}{v}_coordinates.tsv.gz").content),sep="\t",compression="gzip")
    x=X[:,voc.index("social")].toarray().ravel()
    print(v,X.shape,len(voc),len(m),co.shape,"social>0",(x>0).sum(),">=.001",(x>=.001).sum(),">.05",(x>.05).sum(),dict(m.space.value_counts()) if 'space' in m else m.columns.tolist())
E
v/bin/python ns.py
```

**Agent calls Bash**

```bash
curl -s https://pypi.org/pypi/antspyx/json | python -c "import json,sys;d=json.load(sys.stdin);print(d['info']['version'],[u['filename'] for u in d['urls'] if '313' in u['filename'] or 'cp312' in u['filename']])"; for p in spm-python spm-runtime mpython-core nitime nipy templateflow antspynet SimpleITK itk-elastix hd-bet fslpy brainextractor greedyreg picsl-greedy rpy2 pingouin; do curl -s https://pypi.org/pypi/$p/json | python -c "import json,sys
try:
  d=json.load(sys.stdin);print('$p',d['info']['version'],d['info']['summary'],[u['filename'] for u in d['urls']][:3])
except Exception as e: print('$p none')"; done; sed -n '/def lock/,/^def /p' tools/entry.py | head -60; cat pyproject.toml .python-version 2>/dev/null | head -30; grep -ln "nilearn\|antspy\|nibabel" entries/*/requirements.in
```

```
22:dup [['sub-14/func/sub-14_task-iaps_run-01_bold.nii', 'sub-04/func/sub-04_task-iaps_run-01_bold.nii'], ['sub-14/func/sub-14_task-iaps_run-02_bold.nii', 'sub-04/func/sub-04_task-iaps_run-02_bold.nii'], ['sub-14/func/sub-14_task-iaps_run-03_bold.nii', 'sub-04/func/sub-04_task-iaps_run-03_bold.nii'], ['sub-14/anat/sub-14_T1w.nii', 'sub-04/anat/sub-04_T1w.nii'], ['sub-14/anat/sub-14_acq-highres_T1w.nii', 'sub-04/anat/
144:anat/sub-01_T1w.nii (256, 256, 40) (np.float32(0.78), np.float32(0.78), np.float32(3.0)) int16 2 2 np.bytes_(b'FSL4.1') ('mm', 'sec') [[-0.78, 0.0, 0.0, 99.06], [0.0, 0.78, 0.0, -99.06], [0.0, 0.0, 3.0, -57.0], [0.0, 0.0, 0.0, 1.0]]
145:anat/sub-01_acq-highres_T1w.nii (256, 256, 116) (np.float32(0.94), np.float32(0.94), np.float32(1.0)) int16 2 2 np.bytes_(b'FSL4.1') ('mm', 'sec') [[-0.94, 0.0, 0.0, 119.38], [0.0, 0.94, 0.0, -119.38], [0.0, 0.0, 1.0, -57.0], [0.0, 0.0, 0.0, 1.0]]
151:anat/sub-02_T1w.nii (256, 256, 40) (np.float32(0.78), np.float32(0.78), np.float32(3.0)) int16 2 2 np.bytes_(b'FSL4.1') ('mm', 'sec') [[-0.78, 0.0, 0.0, 99.06], [0.0, 0.78, 0.0, -99.06], [0.0, 0.0, 3.0, -57.0], [0.0, 0.0, 0.0, 1.0]]
152:anat/sub-02_acq-highres_T1w.nii (256, 256, 120) (np.float32(0.94), np.float32(0.94), np.float32(1.0)) int16 2 2 np.bytes_(b'FSL4.1') ('mm', 'sec') [[-0.94, 0.0, 0.0, 119.38], [0.0, 0.94, 0.0, -119.38], [0.0, 0.0, 1.0, -59.0], [0.0, 0.0, 0.0, 1.0]]
158:anat/sub-03_T1w.nii (256, 256, 40) (np.float32(0.78), np.float32(0.78), np.float32(3.0)) int16 2 2 np.bytes_(b'FSL4.1') ('mm', 'sec') [[-0.78, 0.0, 0.0, 99.06], [0.0, 0.78, 0.0, -99.06], [0.0, 0.0, 3.0, -57.0], [0.0, 0.0, 0.0, 1.0]]
159:anat/sub-03_acq-highres_T1w.nii (256, 256, 120) (np.float32(0.94), np.float32(0.94), np.float32(1.0)) int16 2 2 np.bytes_(b'FSL4.1') ('mm', 'sec') [[-0.94, 0.0, 0.0, 119.38], [0.0, 0.94, 0.0, -119.38], [0.0, 0.0, 1.0, -59.0], [0.0, 0.0, 0.0, 1.0]]
161:anat/sub-04_T1w.nii (256, 256, 40) (np.float32(0.78), np.float32(0.78), np.float32(3.0)) int16 2 2 np.bytes_
[... 35 more lines not kept]
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR
sed -i 's/^    print(t,F\["sub-04.*$/    print(t,len(F),{k[12:]:(F[k]["size"],F[k]["id"][-40:]) for k in sorted(F) if k.startswith("sub-04")}, {k[12:]:F[k]["id"][-40:] for k in sorted(F) if k.startswith("sub-14") and "bold" in k})/; /run-01","run-05")\]\["urls"\]\[0\]).text\[:300\]/d' chk.py; sed -i 's/^for r in range(1,6):/for r in range(1,6):\n    print("samefile onset", r, [ (s,t) for s in range(1,15) for t in range(s+1,15) if len(g(s,r)) and len(g(t,r)) and g(s,r).equals(g(t,r))])/' chk.py
cat > hdr.py <<'E'
import json,requests,numpy as np,nibabel as nib,io,hashlib
from concurrent.futures import ThreadPoolExecutor as T
S={t:{f["filename"]:f for f in json.load(open(f"files_{t}.json"))["files"]} for t in ["00001","00002","00003"]}
def get(a):
    t,s,r=a;k=f"sub-{s:02d}/func/sub-{s:02d}_task-iaps_run-{r:02d}_bold.nii"
    if k not in S[t]: return a,None
    b=requests.get(S[t][k]["urls"][0]).content
    h=nib.Nifti1Header.from_fileobj(io.BytesIO(b[:348]+b"\0"*4))
    return a,(len(b),hashlib.md5(b[352:]).hexdigest()[:10],h.get_data_shape(),h['qform_code'],h['sform_code'],h.get_qform().round(2).tolist() ,h.get_sform().round(2).tolist(),h['pixdim'][:5],h['descrip'])
L=[(t,s,r) for t in ["00001","00003"] for s in (4,14) for r in range(1,6)]+[("00001",1,1),("00002",1,1),("00003",1,1),("00002",4,1)]
with T(4) as p:
    for a,v in p.map(get,L): print(a,v)
E
v/bin/python chk.py > chk.txt 2>&1 & v/bin/python hdr.py & wait; cat chk.txt
```

**Agent calls Bash**

```bash
cd $TMPDIR; for p in contents/toolbox/OldNorm contents/canonical "commits?per_page=2" ; do curl -s "https://api.github.com/repos/spm/spm12/$p" | grep -E '"(name|sha|size)"' | head -60; done; curl -s https://api.github.com/repos/neurosynth/neurosynth/contents/neurosynth/resources | grep -E '"(name|size)"'; curl -s "https://api.github.com/repos/neurosynth/neurosynth/commits?per_page=1" | grep sha | head -1; for f in analysis/meta.py analysis/stats.py base/imageutils.py base/transformations.py base/dataset.py; do mkdir -p nsc/$(dirname $f); curl -s https://raw.githubusercontent.com/neurosynth/neurosynth/master/neurosynth/$f -o nsc/$f; done; cat nsc/analysis/meta.py nsc/analysis/stats.py nsc/base/imageutils.py
```

```
('00001', 4, 1) (39321952, '3f4708f93b', (64, 64, 40, 120), array(1, dtype=int16), array(1, dtype=int16), [[3.12, 0.0, 0.0, 0.0], [0.0, 3.12, 0.0, 0.0], [0.0, 0.0, 3.0, 0.0], [0.0, 0.0, 0.0, 1.0]], [[0.0, 0.0, 0.0, 0.0], [0.0, 0.0, 0.0, 0.0], [0.0, 0.0, 0.0, 0.0], [0.0, 0.0, 0.0, 1.0]], array([1.   , 3.125, 3.125, 3.   , 2.   ], dtype=float32), array(b'5.0.10\x00eta', dtype='|S80'))
('00001', 4, 2) (39321952, '6340dddfbe', (64, 64, 40, 120), array(1, dtype=int16), array(1, dtype=int16), [[3.12, 0.0, 0.0, 0.0], [0.0, 3.12, 0.0, 0.0], [0.0, 0.0, 3.0, 0.0], [0.0, 0.0, 0.0, 1.0]], [[0.0, 0.0, 0.0, 0.0], [0.0, 0.0, 0.0, 0.0], [0.0, 0.0, 0.0, 0.0], [0.0, 0.0, 0.0, 1.0]], array([1.   , 3.125, 3.125, 3.   , 2.   ], dtype=float32), array(b'5.0.10\x00eta', dtype='|S80'))
('00001', 4, 3) (39321952, '66bcb94b64', (64, 64, 40, 120), array(1, dtype=int16), array(1, dtype=int16), [[3.12, 0.0, 0.0, 0.0], [0.0, 3.12, 0.0, 0.0], [0.0, 0.0, 3.0, 0.0], [0.0, 0.0, 0.0, 1.0]], [[0.0, 0.0, 0.0, 0.0], [0.0, 0.0, 0.0, 0.0], [0.0, 0.0, 0.0, 0.0], [0.0, 0.0, 0.0, 1.0]], array([1.   , 3.125, 3.125, 3.   , 2.   ], dtype=float32), array(b'5.0.10\x00eta', dtype='|S80'))
('00001', 4, 4) None
('00001', 4, 5) None
('00001', 14, 1) (39321952, '3f4708f93b', (64, 64, 40, 120), array(1, dtype=int16), array(1, dtype=int16), [[3.12, 0.0, 0.0, 0.0], [0.0, 3.12, 0.0, 0.0], [0.0, 0.0, 3.0, 0.0], [0.0, 0.0, 0.0, 1.0]], [[3.12, 0.0, 0.0, 0.0], [0.0, 3.12, 0.0, 0.0], [0.0, 0.0, 3.0, 0.0], [0.0, 0.0, 0.0, 1.0]], array([1.   , 3.125, 3.125, 3.   , 2.   ], dtype=float32), array(b'5.0.10', dtype='|S80'))
('00001', 14, 2) (39321952, '6340dddfbe', (64, 64, 40, 120), array(1, dtype=int16), array(1, dtype=int16), [[3.12, 0.0, 0.0, 0.0], [0.0, 3.12, 0.0, 0.0], [0.0, 0.0, 3.0, 0.0], [0.0, 0.0, 0.0, 1.0]], [[0.0, 0.0, 0.0, 0.0], [0.0, 0.0, 0.0, 0.0], [0.0, 0.0, 0.0, 0.0], [0.0, 0.0, 0.0, 1.0]], array([1.   , 3.125, 3.125, 3.   , 2.   ], dtype=float32), array(b'5.0.10', dtype='|S80'))
('00001', 14, 3) (39321952, '66bcb94b6
[... 96 more lines not kept]
```

Result: the fetched text is not kept.

**Agent**

The image data are the same in all three snapshots. sub-04's three runs are copies of sub-14's, so only 13 of the 14 participants are distinct. Rebuilding the NeuroSynth map now.

**Agent calls Bash**

```bash
cd $TMPDIR; cat nsc/base/transformations.py | head -120; grep -n "r=\|r =\|xyz\|transform\|UNKNOWN\|space" nsc/base/dataset.py | head -60
cat > nsmap.py <<'E'
import requests,gzip,io,sys,time,numpy as np,pandas as pd,scipy.sparse as sp,nibabel as nib
from scipy import ndimage as ndi, special, stats
C="209c33cd009d0b069398a802198b41b9c488b9b7"; b=f"https://raw.githubusercontent.com/neurosynth/neurosynth-data/{C}/data-neurosynth_version-"
CODE="948ce7edce15d7df693446e76834e0c23bfe8f11"
def gz(u): return requests.get(u).content
def run(v,tal,r=6):
    voc=requests.get(f"{b}{v}_vocab-terms_vocabulary.txt").text.split("\n")
    X=sp.load_npz(io.BytesIO(gz(f"{b}{v}_vocab-terms_source-abstract_type-tfidf_features.npz"))).tocsc()
    m=pd.read_csv(io.BytesIO(gz(f"{b}{v}_metadata.tsv.gz")),sep="\t",compression="gzip")
    co=pd.read_csv(io.BytesIO(gz(f"{b}{v}_coordinates.tsv.gz")),sep="\t",compression="gzip")
    sel=X[:,voc.index("social")].toarray().ravel()>=.001
    mk=nib.Nifti1Image.from_bytes(gzip.decompress(gz("https://raw.githubusercontent.com/neurosynth/neurosynth/master/neurosynth/resources/MNI152_T1_2mm_brain.nii.gz")))
    M=mk.get_fdata()>0; A=mk.affine
    xyz=co[["x","y","z"]].to_numpy(float); sid=co["id"].map({i:k for k,i in enumerate(m.id)}).to_numpy()
    if tal:
        T=np.array([[0.9254,0.0024,-0.0118,-1.0207],[-0.0048,0.9316,-0.0871,-1.7667],[0.0152,0.0883,0.8924,4.0926],[0,0,0,1.]])
        t=co["id"].map(m.set_index("id").space).to_numpy()=="TAL"
        xyz[t]=nib.affines.apply_affine(np.linalg.inv(T),xyz[t])
    ijk=nib.affines.apply_affine(np.linalg.inv(A),xyz); ijk=np.trunc(ijk) if False else np.round(ijk)
    k=int(r//2); g=np.mgrid[-k:k+1,-k:k+1,-k:k+1].reshape(3,-1).T; g=g[(4*(g**2).sum(1))<=r*r]
    vox=(ijk[:,None]+g[None]).astype(int); s=np.repeat(sid,len(g)); vox=vox.reshape(-1,3)
    ok=((vox>=0)&(vox<M.shape)).all(1); f=np.ravel_multi_index(vox[ok].T,M.shape); u=np.unique(s[ok].astype(np.int64)*M.size+f)
    st=u//M.size; f=u%M.size
    a=np.bincount(f[sel[st]],minlength=M.size)[M.ravel()]; c=np.bincount(f[~sel[st]],minlength=M.size)[M.ravel()]
    n1=sel.sum(); n0=(~sel).sum(); N=n1+n0; act=a+c
    with np.errstate(all="ignore"):
        chi=N*(a*(n0-c)-c*(n1-a))**2/(n1*n0*act*(N-act)); 
    p=special.chdtrc(1,np.where(act>0,chi,0)); p=np.maximum(p,1e-240)
    p2=p.copy(); p2[act==0]=special.chdtrc(1,2.) # as in the code
    q=np.sort(p2); below=np.where(q<=np.arange(1,len(q)+1)*.01/len(q))[0]; th=q[below.max()]
    z=np.abs(stats.norm.ppf(p/2))*np.sign(a/n1-c/n0); z[(p>th)|(act==0)]=0
    Z=np.zeros(M.shape); Z[M]=z
    return Z,A,n1,th
if __name__=="__main__":
  for v in (6,5,7):
   for tal in (True,False):
    if v!=6 and not tal: continue
    t=time.time(); Z,A,n1,th=run(v,tal); 
    if v==6: np.savez_compressed(f"ns6_{int(tal)}.npz",Z=Z,A=A)
    print("v",v,"tal",tal,n1,"p thr",th,"minz",Z[Z>0].min().round(2),"t",round(time.time()-t,1))
    for nm,X in (("pos",Z>0),("both signs",Z!=0)):
      for c in (1,2,3):
        L,n=ndi.label(X,ndi.generate_binary_structure(3,c)); sz=np.bincount(L.ravel())[1:]
        print(nm,"conn",(6,18,26)[c-1],"n",n,">=100",(sz>=100).sum(),np.sort(sz)[::-1][:16])
        if nm=="pos":
          for i in np.where(sz>=100)[0]+1:
            print("   ",sz[i-1],Z[L==i].max().round(2),nib.affines.apply_affine(A,ndi.center_of_mass(L==i)).round(1)) if c==1 else None
E
v/bin/python nsmap.py
```

```
""" Various transformations between coordinate frames, atlas spaces, etc. """

import numpy as np
from numpy import linalg
import logging

logger = logging.getLogger('neurosynth.transformations')


def transform(foci, mat):
    """ Convert coordinates from one space to another using provided
    transformation matrix. """
    t = linalg.pinv(mat)
    foci = np.hstack((foci, np.ones((foci.shape[0], 1))))
    return np.dot(foci, t)[:, 0:3]


def xyz_to_mat(foci, xyz_dims=None, mat_dims=None):
    """ Convert an N x 3 array of XYZ coordinates to matrix indices. """
    foci = np.hstack((foci, np.ones((foci.shape[0], 1))))
[... 206 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR
cat > ds.py <<'E'
import numpy as np,nibabel as nib
from scipy import ndimage as ndi
d=np.load("ns6_1.npz");Z,A=d["Z"],d["A"]
T1={"dmPFC":(9.25,494,-1.6,54.2,27.6),"vmPFC":(7.04,193,1.9,47.2,-14.9),"R OTJ":(7.26,288,52.3,-51,12.5),"L OTJ":(6.91,177,-52.8,-60,18.6),"PCC":(9.25,165,-.7,-55.5,34),"R TP":(7.24,209,52,3.4,-27.4),"L TP":(6.5,195,-45.5,13.1,-23.6),"R IFG":(8.13,107,49.8,28.7,-2.1),"R Amy":(7.82,103,19.9,-2,-18.8),"L Amy":(6.82,74,-20.8,-4.7,-18),"R Fus":(6.11,69,43.2,-44.5,-21.4)}
L,n=ndi.label(Z>0,np.ones((3,3,3)));sz=np.bincount(L.ravel());big=[i for i in range(1,n+1) if sz[i]>=100]
def grid(o,s): 
    B=np.diag([3.,3,3,1]);B[:3,3]=o;return B,s
G={"SPM":grid((-78,-112,-50),(53,63,46)),"FSL":grid((-90,-126,-72),(61,73,61))}
for g,(B,s) in G.items():
  ijk=np.indices(s).reshape(3,-1); M=np.linalg.inv(A)@B; c=M[:3,:3]@ijk+M[:3,3:]
  for meth in ("nn_floor","nn","lin>0","lin>thr","linmask.5"):
    tot=0; out=[]
    thr=Z[Z>0].min()
    for i in big:
        X=np.where(L==i,Z,0)
        if meth=="nn": v=ndi.map_coordinates(X,c,order=0)
        elif meth=="nn_floor": v=ndi.map_coordinates(X,np.floor(c+1e-9),order=0)
        else: v=ndi.map_coordinates(X,c,order=1)
        if meth=="lin>thr": v=np.where(v>=thr,v,0)
        if meth=="linmask.5": v=np.where(ndi.map_coordinates((L==i)*1.,c,order=1)>.5,v,0)
        k=v>0; w=nib.affines.apply_affine(B,ijk.T[k]); com=w.mean(0); cz=(w*v[k,None]).sum(0)/v[k].sum()
        nm=min(T1,key=lambda q:np.linalg.norm(com-T1[q][2:])); t=T1[nm]
        ok=(abs(v.max()-t[0])<=.1*t[0],abs(k.sum()-t[1])<=.1*t[1],(abs(com-t[2:])<=3).all()); tot+=all(ok)
        out.append(f"   {nm:6s} z {v.max():.2f}/{t[0]} n {k.sum()}/{t[1]} com {com.round(1)} cz {cz.round(1)} {t[2:]} {ok}")
    print(g,meth,tot); print("\n".join(out))
E
v/bin/python ds.py
date -u
```

```
SPM nn_floor 8
   R OTJ  z 7.26/7.26 n 290/288 com [ 52.3 -51.   12.7] cz [ 52.3 -51.   12.6] (52.3, -51, 12.5) (np.True_, np.True_, np.True_)
   R TP   z 7.25/7.24 n 212/209 com [ 51.8   3.5 -27.5] cz [ 51.9   3.6 -27.4] (52, 3.4, -27.4) (np.True_, np.True_, np.True_)
   R IFG  z 8.13/8.13 n 108/107 com [49.8 28.7 -1.8] cz [49.8 28.6 -2.1] (49.8, 28.7, -2.1) (np.True_, np.True_, np.True_)
   R Fus  z 6.12/6.11 n 69/69 com [ 43.3 -44.6 -21.4] cz [ 43.2 -44.5 -21.4] (43.2, -44.5, -21.4) (np.True_, np.True_, np.True_)
   R Amy  z 7.82/7.82 n 115/103 com [ 20.8  -1.1 -19.1] cz [ 20.5  -1.2 -19. ] (19.9, -2, -18.8) (np.True_, np.False_, np.True_)
   dmPFC  z 9.25/9.25 n 498/494 com [-1.6 53.8 27.7] cz [-1.6 54.2 27.6] (-1.6, 54.2, 27.6) (np.True_, np.True_, np.True_)
   vmPFC  z 7.47/7.04 n 219/193 com [  1.4  45.7 -14.8] cz [  1.5  45.6 -15.1] (1.9, 47.2, -14.9) (np.True_, np.False_, np.True_)
   PCC    z 9.26/9.25 n 169/165 com [ -0.5 -55.4  34.1] cz [ -0.6 -55.4  34.1] (-0.7, -55.5, 34) (np.True_, np.True_, np.True_)
   L Amy  z 6.83/6.82 n 75/74 com [-20.8  -4.4 -18.1] cz [-20.8  -4.6 -18. ] (-20.8, -4.7, -18) (np.True_, np.True_, np.True_)
   L TP   z 6.50/6.5 n 222/195 com [-44.5  13.2 -25.1] cz [-44.7  13.1 -25. ] (-45.5, 13.1, -23.6) (np.True_, np.False_, np.True_)
   L OTJ  z 6.91/6.91 n 183/177 com [-52.6 -60.2  18.7] cz [-52.7 -60.4  18.6] (-52.8, -60, 18.6) (np.True_, np.True_, np.True_)
SPM nn 5
   R OTJ  z 6.94/7.26 n 277/288 com [ 52.7 -51.8  12.2] cz [ 52.6 -51.9  12.2] (52.3, -51, 12.5) (np.True_, np.True_, np.True_)
   R TP   z 7.77/7.24 n 220/209 com [ 52.5   3.6 -29.1] cz [ 52.6   3.7 -29.1] (52, 3.4, -27.4) (np.True_, np.True_, np.True_)
   R IFG  z 7.46/8.13 n 119/107 com [50.3 27.7 -4.2] cz [50.2 27.7 -4.4] (49.8, 28.7, -2.1) (np.True_, np.False_, np.True_)
   R Fus  z 6.67/6.11 n 62/69 com [ 44.4 -46.4 -23.3] cz [ 44.4 -46.  -23.2] (43.2, -44.5, -21.4) (np.True_, np.False_, np.True_)
   R Amy  z 6.65/7.82 n 129/103 com [ 22.7  -2.6 -19.6] cz [ 22
[... 104 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; mkdir -p img; cat > fetch.py <<'E'
import json,requests,sys,time
from concurrent.futures import ThreadPoolExecutor as T
F={f["filename"]:f for f in json.load(open("files_00003.json"))["files"]}
t=time.time()
L=[k for k in F if k.endswith(".nii") and any(s in k for s in ("sub-01","sub-02"))]
b=[requests.get(F[k]["urls"][0]).content for k in L[:3]]; print("serial s/file",(time.time()-t)/3,[len(x) for x in b])
t=time.time()
with T(4) as p: x=list(p.map(lambda k:len(requests.get(F[k]["urls"][0]).content),L)); print("par",time.time()-t,sum(x)/1e6)
E
v/bin/python fetch.py; for f in spm_affreg spm_normalise spm_write_sn; do curl -s https://raw.githubusercontent.com/spm/spm12/3085dac00ac804adb190a7e82c6ef11866c8af02/toolbox/OldNorm/$f.m -o $f.m; done; curl -s https://raw.githubusercontent.com/spm/spm12/3085dac00ac804adb190a7e82c6ef11866c8af02/spm_uc_clusterFDR.m; curl -s https://raw.githubusercontent.com/spm/spm12/3085dac00ac804adb190a7e82c6ef11866c8af02/spm_P_RF.m | grep -v "^%"; sed -n 60,330p spm_normalise.m
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
mkdir -p entries/tso-2018; cat > entries/tso-2018/prep.py <<'E'
"""Registration and resampling for ds001339, in numpy and scipy.

SPM8, SPM12 and FSL, which the paper used, cannot be pinned in a Python lock file, so the steps the paper
names are written here after the published algorithms. Sources of the choices:

- slice timing by sinc interpolation with a Hanning window, realignment to the 10th volume, coregistration to
  the high resolution T1, normalization to MNI152, 6 mm smoothing: the paper, "fMRI acquisition and
  processing", paragraph 2 (M1 of the claims file);
- slice order, sequential ascending: the dataset's task-iaps_bold.json;
- reference slice: the middle of the TR, a standard choice (SPM12's default for the microtime onset);
- normalization (a), SPM8's Normalise (Ashburner & Friston 1999): a 12-parameter affine fit and discrete
  cosine warps with a 25 mm cutoff, 16 iterations, bending energy, regularization 1, images smoothed 8 mm,
  which are the defaults in toolbox/OldNorm of SPM12, whose spm_normalise.m this follows;
- normalization (b), an affine registration with 12 parameters, as FSL's FLIRT does by default;
- trilinear interpolation, the default of SPM8's Normalise (Write), applied once to the composed transform.
"""
import numpy as np
from scipy import ndimage as ndi
from scipy.optimize import minimize

FWHM = np.sqrt(8 * np.log(2))


def apply(M, x):
    """A 4 x 4 transform on points, 3 x n."""
    return M[:3, :3] @ x + M[:3, 3:]


def smooth(v, fwhm_mm, vox):
    return ndi.gaussian_filter(v.astype(np.float32), [fwhm_mm / FWHM / s for s in vox], mode="constant", truncate=3)


def voxsize(A):
    return np.sqrt((A[:3, :3] ** 2).sum(0))


def sample(v, A, xyz, cval=0.0):
    """Trilinear value of volume v (voxel to mm affine A) at mm points, 3 x n."""
    return ndi.map_coordinates(v, apply(np.linalg.inv(A), xyz), order=1, mode="constant", cval=cval, output=np.float32)


def rigid(p):
    """Translations (mm) and rotations (radians) to a 4 x 4 matrix, rotations about x, y, z in SPM's order."""
    cx, cy, cz = np.cos(p[3:6]); sx, sy, sz = np.sin(p[3:6])
    Rx = np.array([[1, 0, 0], [0, cx, sx], [0, -sx, cx]])
    Ry = np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]])
    Rz = np.array([[cz, sz, 0], [-sz, cz, 0], [0, 0, 1]])
    M = np.eye(4); M[:3, :3] = Rx @ Ry @ Rz; M[:3, 3] = p[:3]
    return M


def params(M):
    """Inverse of rigid()."""
    R = M[:3, :3]
    ry = np.arcsin(np.clip(R[0, 2], -1, 1))
    return np.array([*M[:3, 3], np.arctan2(R[1, 2], R[2, 2]), ry, np.arctan2(R[0, 1], R[0, 0])])


def centred(A, shape):
    """The affine with its origin moved to the centre of the volume (the origins in the headers are nominal)."""
    B = A.copy(); B[:3, 3] = -A[:3, :3] @ ((np.array(shape[:3]) - 1) / 2)
    return B


# ---- time ------------------------------------------------------------------------------------------------------
def slice_time(d, tr=2.0, half=4):
    """Shift each slice (last spatial axis, acquired in ascending order) to the middle of the TR with a sinc
    kernel under a Hanning window of +-half volumes."""
    nz, nt = d.shape[2], d.shape[3]
    out = np.empty_like(d, dtype=np.float32)
    lags = np.arange(-half, half + 1)
    for z in range(nz):
        shift = 0.5 - z / nz                            # volumes from this slice's time to the reference time
        x = shift - lags
        w = np.sinc(x) * np.where(np.abs(x) <= half + 1, 0.5 * (1 + np.cos(np.pi * x / (half + 1))), 0)
        w /= w.sum()
        out[:, :, z] = ndi.correlate1d(d[:, :, z].astype(np.float32), w, axis=-1, mode="nearest")
    return out


# ---- realignment -----------------------------------------------------------------------------------------------
class Realigner:
    """Least squares rigid registration to a reference volume (Gauss-Newton with an intensity scale)."""

    def __init__(self, ref, A, fwhm=5.0, step=2):
        self.A, self.vox = A, voxsize(A)
        self.fwhm = fwhm
        r = smooth(ref, fwhm, self.vox)
        g = np.stack(np.gradient(r)).reshape(3, -1)
        ijk = np.indices(ref.shape).reshape(3, -1)
        keep = (r.ravel() > 0.3 * np.percentile(r, 98)) & (ijk % step == 0).all(0)
        ijk = ijk[:, keep]
        self.x = apply(A, ijk.astype(float))
        gm = np.linalg.inv(A[:3, :3]).T @ g[:, keep]     # gradient in mm
        self.r = r.ravel()[keep]
        x = self.x
        J = np.stack([gm[0], gm[1], gm[2],
                      gm[1] * x[2] - gm[2] * x[1],       # derivatives with respect to rigid()'s angles at zero
                      gm[0] * x[2] - gm[2] * x[0],
                      gm[0] * x[1] - gm[1] * x[0], self.r], 1)
        self.J, self.H = J, np.linalg.inv(J.T @ J)

    def fit(self, vol, M=None, n=25):
        """The transform from reference mm to this volume's mm."""
        M = np.eye(4) if M is None else M
        v = smooth(vol, self.fwhm, self.vox)
        s = 1.0
        for _ in range(n):
            f = sample(v, self.A, apply(M, self.x))
            s = (f @ self.r) / (self.r @ self.r)
            d = self.H @ (self.J.T @ (f / s - self.r))
            M = M @ np.linalg.inv(rigid(d[:6]))
            if np.abs(d[:3]).max() < 0.002 and np.abs(d[3:6]).max() < 4e-5:
                break
        return M


# ---- coregistration --------------------------------------------------------------------------------------------
def nmi(h):
    h = ndi.gaussian_filter(h, 7 / FWHM, mode="constant") + 1e-12
    h /= h.sum()
    a, b = h.sum(0), h.sum(1)
    return ((a * np.log2(a)).sum() + (b * np.log2(b)).sum()) / (h * np.log2(h)).sum()


def _bins(v, lo=0.5, hi=99.5, n=63):
    a, b = np.percentile(v, [lo, hi])
    return np.clip((v - a) / (b - a), 0, 1) * n


def coreg(ref, Aref, mov, Amov, start=None, seps=(6, 3)):
    """Rigid registration by normalized mutual information (Powell), as spm_coreg does. Returns the transform
    from reference mm to moving mm, and the NMI at the end."""
    vr, vm = voxsize(Aref), voxsize(Amov)
    p = np.zeros(6) if start is None else params(start)
    unit = np.array([1, 1, 1, .02, .02, .02])
    val = 0
    for sep in seps:
        a = _bins(smooth(ref, np.sqrt(max(sep ** 2 - vr.max() ** 2, 0)) + 1e-3, vr))
        b = _bins(smooth(mov, np.sqrt(max(sep ** 2 - vm.max() ** 2, 0)) + 1e-3, vm))
        st = np.maximum(np.round(sep / vr / 1.0), 1).astype(int)
        ijk = np.stack([q.ravel() for q in np.meshgrid(*[np.arange(0, n, s) for n, s in zip(ref.shape, st)], indexing="ij")])
        x = apply(Aref, ijk.astype(float)); av = np.round(a[tuple(ijk)]).astype(int)
        shape = np.array(mov.shape)[:, None]
        iA = np.linalg.inv(Amov)

        def cost(q):
            c = apply(iA @ rigid(q * unit), x)
            ok = ((c >= 0) & (c <= shape - 1)).all(0)
            if ok.sum() < 0.3 * ok.size:
                return 0.0
            f = ndi.map_coordinates(b, c[:, ok], order=1, output=np.float64)
            lo = np.floor(f).astype(int); w = f - lo
            h = np.bincount(av[ok] * 65 + lo, 1 - w, minlength=64 * 65) + np.bincount(av[ok] * 65 + lo + 1, w, minlength=64 * 65)
            return -nmi(h.reshape(64, 65))
        r = minimize(cost, p / unit, method="Powell", options=dict(xtol=0.01, ftol=1e-6, maxiter=20))
        p, val = r.x * unit, -r.fun
    return rigid(p), val


# ---- normalization --------------------------------------------------------------------------------------------
def affine_fit(T, AT, V, AV, start, step=4, dof=12, n=60, fwhm=8.0, start_smooth=16.0):
    """Affine from template mm to image mm, least squares with an intensity scale, on images smoothed 8 mm."""
    M = start.copy()
    for fw, st, d in ((start_smooth, 8, 7), (start_smooth, 8, 12), (fwhm, step, dof)):
        t, v = smooth(T, fw, voxsize(AT)), smooth(V, fw, voxsize(AV))
        s = np.maximum(np.round(st / voxsize(AT)), 1).astype(int)
        ijk = np.stack([q.ravel() for q in np.meshgrid(*[np.arange(0, k, i) for k, i in zip(T.shape, s)], indexing="ij")])
        x = apply(AT, ijk.astype(float)); tv = t[tuple(ijk)]
        G = np.stack(np.gradient(v)); iA = np.linalg.inv(AV); shape = np.array(V.shape)[:, None]
        last = np.inf
        for _ in range(n):
            y = apply(M, x); c = apply(iA, y)
            ok = ((c >= 0) & (c <= shape - 1)).all(0)
            f = ndi.map_coordinates(v, c[:, ok], order=1)
            g = iA[:3, :3].T @ np.stack([ndi.map_coordinates(q, c[:, ok], order=1) for q in G])
            tt, yy = tv[ok], y[:, ok]
            sc = (f @ tt) / (tt @ tt); r = f - sc * tt
            if d == 7:                                   # rigid and one zoom
                J = np.stack([*g, g[1] * yy[2] - g[2] * yy[1], g[0] * yy[2] - g[2] * yy[0], g[0] * yy[1] - g[1] * yy[0],
                              (g * yy).sum(0), -tt], 1)
            else:
                J = np.concatenate([g, (g[:, None] * yy[None]).reshape(9, -1), -tt[None]]).T
            q = -np.linalg.lstsq(J.T @ J, J.T @ r, rcond=None)[0]
            D = np.eye(4)
            if d == 7:
                D = rigid(np.clip(q[:6], -10, 10)); D[:3, :3] *= 1 + np.clip(q[6], -.1, .1)
            else:
                D[:3, 3] = q[:3]; D[:3, :3] += q[3:12].reshape(3, 3)
            M = D @ M
            e = (r ** 2).mean() / sc ** 2
            if abs(last - e) < 1e-6 * e:
                break
            last = e
    return M


def dct(n, k, at=None):
    """Orthonormal discrete cosine basis with k functions, at voxel positions `at` (from 0)."""
    at = np.arange(n) if at is None else at
    j = np.arange(k)
    return np.cos(np.pi * (2 * at[:, None] + 1) * j / (2 * n)) * np.where(j == 0, np.sqrt(1 / n), np.sqrt(2 / n))


def warp_fit(T, AT, V, AV, M, cutoff=25.0, nits=16, reg=1.0, fwhm=8.0):
    """Cosine warps u (in template voxels) with f(M A_T (x + u(x))) = template x (w0 + w1 x + w2 y + w3 z).
    Follows snbasis in SPM's spm_normalise.m: bending energy prior, error variance corrected for smoothness."""
    vt = voxsize(AT)
    t, v = smooth(T, fwhm, vt), smooth(V, fwhm, voxsize(AV))
    t = t / t[t > t.mean() / 8].mean(); v = v / v[v > v.mean() / 8].mean()
    dim = np.array(T.shape)
    k = np.maximum(np.round(dim * vt / cutoff), 1).astype(int)
    st = np.maximum(np.round(fwhm / 2 / vt), 1).astype(int)
    ax = [np.arange(0, d, s) for d, s in zip(dim, st)]
    B = [dct(d, q, a.astype(float)) for d, q, a in zip(dim, k, ax)]
    shp = tuple(len(a) for a in ax)
    X = np.stack(np.meshgrid(*ax, indexing="ij")).astype(float)
    tv = t[np.ix_(*ax)]
    W = np.stack([tv] + [tv * (X[i] - dim[i] / 2) / dim[i] for i in range(3)])
    BB = [np.einsum("ai,aj->aij", b, b).reshape(len(b), -1) for b in B]
    kk = [(np.pi * np.arange(q) / d / s) ** 2 for q, d, s in zip(k, dim, vt)]
    E = kk[0][:, None, None] + kk[1][None, :, None] + kk[2][None, None, :]
    P = int(np.prod(k))
    prior = np.concatenate([(reg * E ** 2 * s ** 4).ravel() for s in vt] + [np.zeros(4)])
    full = np.linalg.inv(AV) @ M @ AT
    G = np.stack(np.gradient(v)); vs = np.array(V.shape).reshape(3, 1)
    theta = np.zeros(3 * P + 4); theta[3 * P] = 1
    fw, pvar = 30.0, np.inf
    sq = lambda w: np.einsum("abc,ai,bj,ck->ijk", w, *BB, optimize=True)
    si = lambda w: np.einsum("abc,ai,bj,ck->ijk", w, *B, optimize=True).ravel()
    perm = lambda w: w.reshape(k[0], k[0], k[1], k[1], k[2], k[2]).transpose(0, 2, 4, 1, 3, 5).reshape(P, P)
    for _ in range(nits):
        C = theta[:3 * P].reshape(3, *k)
        u = np.stack([np.einsum("ijk,ai,bj,ck->abc", c, *B, optimize=True) for c in C])
        c = apply(full, (X + u).reshape(3, -1))
        ok = ((c >= 0) & (c <= vs - 1)).all(0)
        f = ndi.map_coordinates(v, c, order=1).reshape(shp)
        g = (full[:3, :3].T @ np.stack([ndi.map_coordinates(q, c, order=1) for q in G])).reshape(3, *shp)
        m = ok.reshape(shp)
        r = (f - np.einsum("i,iabc->abc", theta[3 * P:], W)) * m
        ss = (r ** 2).sum()
        dr = [np.diff(r, axis=i) / (st[i] * vt[i]) for i in range(3)]
        fw = min(fw, np.sqrt(4 * np.log(2) * ss / (sum((q ** 2).sum() for q in dr) / 3)))
        frac = np.prod(np.minimum(st * vt / (fw * 1.0645), 1))
        var = ss / ((m.sum() - 3 * P - 4) * frac)
        scal = 1.0
        if var > pvar:
            scal, var = pvar / var, pvar
        pvar = var
        H = np.zeros((3 * P + 4,) * 2); b = np.zeros(3 * P + 4)
        for i in range(3):
            for j in range(i, 3):
                H[i * P:(i + 1) * P, j * P:(j + 1) * P] = perm(sq(g[i] * g[j] * m))
                H[j * P:(j + 1) * P, i * P:(i + 1) * P] = H[i * P:(i + 1) * P, j * P:(j + 1) * P].T
            for j in range(4):
                H[i * P:(i + 1) * P, 3 * P + j] = -si(g[i] * W[j] * m); H[3 * P + j, i * P:(i + 1) * P] = H[i * P:(i + 1) * P, 3 * P + j]
            b[i * P:(i + 1) * P] = si(g[i] * r)
        Wm = (W * m).reshape(4, -1)
        H[3 * P:, 3 * P:] = Wm @ Wm.T; b[3 * P:] = -Wm @ r.ravel()
        H /= var; b /= var
        theta = np.linalg.solve(H + np.diag(prior * scal), H @ theta - b)
    return theta[:3 * P].reshape(3, *k)


def warp_points(xyz, AT, dim, C=None):
    """Template mm points moved by the cosine warps C, still in template mm (before the affine)."""
    if C is None:
        return xyz
    v = apply(np.linalg.inv(AT), xyz)
    B = [dct(d, q, a) for d, q, a in zip(dim, C.shape[1:], v)]
    u = np.stack([np.einsum("ijk,ni,nj,nk->n", c, *B, optimize=True) for c in C])
    return apply(AT, v + u)
E
cat > $TMPDIR/dev1.py <<'E'
import sys,json,requests,time,gzip,numpy as np,nibabel as nib,os
sys.path.insert(0,"entries/tso-2018"); import prep as P
D=os.environ["TMPDIR"]; s=int(sys.argv[1])
F={f["filename"]:f for f in json.load(open(D+"/files_00003.json"))["files"]}
def g(k): 
    i=nib.Nifti1Image.from_bytes(requests.get(F[k]["urls"][0]).content); return np.asarray(i.dataobj),i.affine
S=f"sub-{s:02d}"
hi,Ah=g(f"{S}/anat/{S}_acq-highres_T1w.nii"); ov,Ao=g(f"{S}/anat/{S}_T1w.nii"); f,Af=g(f"{S}/func/{S}_task-iaps_run-01_bold.nii")
f=P.slice_time(f); ref=f[...,9]
t=time.time(); A=P.centred(Af,f.shape); R=P.Realigner(ref,A); Ms=[R.fit(f[...,i]) for i in range(0,120,6)]
q=np.array([P.params(M) for M in Ms]); print(S,"realign s/vol",(time.time()-t)/20,"max mm",abs(q[:,:3]).max().round(3),"deg",np.degrees(abs(q[:,3:]).max()).round(3))
# self test: known motion
T=P.rigid(np.array([1.2,-.8,.5,.02,-.015,.01])); ijk=np.indices(ref.shape).reshape(3,-1).astype(float)
v=P.sample(ref,A,P.apply(np.linalg.inv(T),P.apply(A,ijk))).reshape(ref.shape); print("  recovered",P.params(R.fit(v)).round(3))
Ohd,Hhd=Ao,Ah
flip=np.diag([-1.,1,1,1])
for nm,AA in (("header (x right)",A),("flipped (x left)",flip@A)):
    t=time.time(); M,v=P.coreg(ov,P.centred(Ao,ov.shape),ref,AA); print("  overlay->func",nm,"NMI",round(v,5),P.params(M).round(3),round(time.time()-t,1),"s")
M,v=P.coreg(ov,Ao,hi,Ah); print("  overlay->high (header)",round(v,4),P.params(M).round(3))
Hf=Ah.copy(); Hf=flip@Hf; 
M2,v2=P.coreg(ov,Ao,hi,np.diag([-1.,1,1,1])@Ah); print("  overlay->high mirrored",round(v2,4),P.params(M2).round(3))
np.savez(f"{D}/img/dev{s}.npz",ref=ref,ov=ov,hi=hi)
E
export OMP_NUM_THREADS=1; for s in 1 2 3 5; do $TMPDIR/v/bin/python $TMPDIR/dev1.py $s & done; wait
```

```
sub-03 realign s/vol 0.026795077323913574 max mm 0.235 deg 0.443
  recovered [ 1.209 -0.721  0.654  0.027 -0.014  0.01 ]
  overlay->func header (x right) NMI 1.09362 [1.276 1.26  1.588 0.    0.002 0.053] 8.3 s
  overlay->func flipped (x left) NMI 1.09662 [-2.356e+00  1.933e+00  1.593e+00 -1.000e-03  2.000e-03 -3.000e-03] 5.7 s
  overlay->high (header) 1.1297 [-3.182  0.404  3.446 -0.009 -0.032  0.031]
  overlay->high mirrored 1.1117 [ 3.116  0.174  3.477 -0.007  0.053  0.007]
sub-01 realign s/vol 0.03216308355331421 max mm 0.269 deg 0.161
  recovered [ 1.211 -0.653  0.58   0.026 -0.014  0.01 ]
  overlay->func header (x right) NMI 1.0875 [-2.491  1.184  1.664 -0.003  0.004  0.078] 8.3 s
  overlay->func flipped (x left) NMI 1.09322 [-2.233e+00  2.600e-01  1.643e+00 -3.000e-03  1.000e-03 -5.000e-03] 8.2 s
  overlay->high (header) 1.1233 [-6.589e+00  4.050e+00  2.655e+00  5.400e-02 -2.500e-02  5.000e-03]
  overlay->high mirrored 1.1014 [3.035 4.124 2.752 0.054 0.058 0.07 ]
sub-02 realign s/vol 0.030613231658935546 max mm 0.421 deg 0.978
  recovered [ 1.192 -0.705  0.644  0.026 -0.016  0.011]
  overlay->func header (x right) NMI 1.09048 [ 2.21   1.384  1.687 -0.015  0.06   0.116] 10.7 s
  overlay->func flipped (x left) NMI 1.09905 [-2.196e+00  2.162e+00  1.643e+00  1.000e-03  2.000e-03 -5.000e-03] 6.8 s
  overlay->high (header) 1.1293 [ 4.963  5.517 -2.69   0.083  0.026  0.1  ]
  overlay->high mirrored 1.106 [-3.752  5.423 -2.842  0.078  0.055 -0.032]
sub-05 realign s/vol 0.019731760025024414 max mm 0.303 deg 0.202
  recovered [ 1.195 -0.736  0.585  0.026 -0.015  0.009]
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
p="entries/tso-2018/prep.py"; s=open(p).read()
s=s.replace('''def smooth(v, fwhm_mm, vox):
    return ndi.gaussian_filter(v.astype(np.float32), [fwhm_mm / FWHM / s for s in vox], mode="constant", truncate=3)''','''def smooth(v, fwhm_mm, vox, mode="constant"):
    return ndi.gaussian_filter(v.astype(np.float32), [fwhm_mm / FWHM / s for s in vox], mode=mode, truncate=3)''')
s=s.replace('''        r = smooth(ref, fwhm, self.vox)
''','''        r = smooth(ref, fwhm, self.vox, "nearest")
        self.shape = np.array(ref.shape)[:, None]
''').replace('''(ijk % step == 0).all(0)
''','''(ijk % step == 0).all(0) \\
            & (ijk >= 2).all(0) & (ijk <= self.shape - 3).all(0)
''').replace('''        v = smooth(vol, self.fwhm, self.vox)
        s = 1.0
        for _ in range(n):
            f = sample(v, self.A, apply(M, self.x))
            s = (f @ self.r) / (self.r @ self.r)
            d = self.H @ (self.J.T @ (f / s - self.r))
''','''        v = smooth(vol, self.fwhm, self.vox, "nearest")
        iA = np.linalg.inv(self.A)
        for _ in range(n):
            c = apply(iA @ M, self.x)
            ok = ((c >= 0) & (c <= self.shape - 1)).all(0)
            f = ndi.map_coordinates(v, c, order=1, mode="nearest")
            s = (f[ok] @ self.r[ok]) / (self.r[ok] @ self.r[ok])
            d = self.H @ (self.J.T @ np.where(ok, f / s - self.r, 0))
''')
open(p,"w").write(s)
E
cat > $TMPDIR/dev2.py <<'E'
import sys,json,requests,time,gzip,numpy as np,nibabel as nib,os
sys.path.insert(0,"entries/tso-2018"); import prep as P
D=os.environ["TMPDIR"]; s=int(sys.argv[1])
F={f["filename"]:f for f in json.load(open(D+"/files_00003.json"))["files"]}
def g(k): 
    i=nib.Nifti1Image.from_bytes(requests.get(F[k]["urls"][0]).content); return np.asarray(i.dataobj),i.affine
z=np.load(f"{D}/img/dev{s}.npz"); ref=z["ref"]; hi=z["hi"]; S=f"sub-{s:02d}"
_,Ah=nib.Nifti1Image.from_bytes(requests.get(F[f"{S}/anat/{S}_acq-highres_T1w.nii"]["urls"][0]).content).affine,None; Ah=_
A=P.centred(np.diag([3.125,3.125,3,1.]),ref.shape); R=P.Realigner(ref,A)
T=P.rigid(np.array([1.2,-.8,.5,.02,-.015,.01])); ijk=np.indices(ref.shape).reshape(3,-1).astype(float)
v=P.sample(ref,A,P.apply(np.linalg.inv(T),P.apply(A,ijk))).reshape(ref.shape); print(S,"recovered",P.params(R.fit(v)).round(4))
SP="https://raw.githubusercontent.com/spm/spm12/3085dac00ac804adb190a7e82c6ef11866c8af02/"
ti=nib.Nifti1Image.from_bytes(requests.get(SP+"toolbox/OldNorm/T1.nii").content); TT=ti.get_fdata().astype(np.float32); AT=ti.affine
if s==1: print(TT.shape,AT.tolist())
t=time.time(); M=P.affine_fit(TT,AT,hi,Ah,np.eye(4)); print(S,"affine",round(time.time()-t,1),M.round(3).tolist())
t=time.time(); C=P.warp_fit(TT,AT,hi,Ah,M); print(S,"warp",round(time.time()-t,1),"C max",abs(C).max())
B=np.diag([2.,2,2,1]);B[:3,3]=[-90,-126,-72]; sh=(91,109,91); x=P.apply(B,np.indices(sh).reshape(3,-1).astype(float))
a=P.sample(hi,Ah,P.apply(M,x)).reshape(sh); xw=P.warp_points(x,AT,TT.shape,C); w=P.sample(hi,Ah,P.apply(M,xw)).reshape(sh); tt=P.sample(TT,AT,x).reshape(sh)
sm=lambda q:P.smooth(q,8,(2,2,2)); br=(slice(10,-10),)*3
print(S,"corr affine",np.corrcoef(sm(a)[br].ravel(),sm(tt)[br].ravel())[0,1].round(4),"warp",np.corrcoef(sm(w)[br].ravel(),sm(tt)[br].ravel())[0,1].round(4),"max disp mm",np.abs(xw-x).max().round(1))
np.savez(f"{D}/img/n{s}.npz",a=a,w=w,tt=tt)
E
export OMP_NUM_THREADS=1; for s in 1 2 3 5; do $TMPDIR/v/bin/python $TMPDIR/dev2.py $s & done; wait
cat > $TMPDIR/show.py <<'E'
import numpy as np,matplotlib,os; matplotlib.use("Agg"); import matplotlib.pyplot as plt
D=os.environ["TMPDIR"]; fig,ax=plt.subplots(5,6,figsize=(17,14))
for r,s in enumerate((1,2,3,5)):
    z=np.load(f"{D}/img/n{s}.npz")
    for c,(k,sl) in enumerate((("a",np.s_[45,:,:]),("w",np.s_[45,:,:]),("a",np.s_[:,:,40]),("w",np.s_[:,:,40]),("w",np.s_[:,45,:]))): ax[r,c].imshow(z[k][sl].T,origin="lower",cmap="gray"); ax[r,c].contour(z["tt"][sl].T,levels=[.35*z["tt"].max(),.6*z["tt"].max()],colors="r",linewidths=.5)
    d=np.load(f"{D}/img/dev{s}.npz"); ax[r,5].imshow(np.hstack([d["ref"][:,:,14].T/np.percentile(d["ref"],99.5),d["ov"][::4,::4,14].T/np.percentile(d["ov"],99.5)]),origin="lower",cmap="gray",vmax=1)
for c,sl in enumerate((np.s_[45,:,:],np.s_[:,:,40])): ax[4,c].imshow(z["tt"][sl].T,origin="lower",cmap="gray")
for c,k in enumerate((8,20,26,32)): ax[4,c+2].imshow(np.hstack([d["ref"][:,:,k].T/np.percentile(d["ref"],99.5),d["ov"][::4,::4,k].T/np.percentile(d["ov"],99.5)]),origin="lower",cmap="gray",vmax=1)
[a.axis("off") for a in ax.ravel()]; plt.tight_layout(); plt.savefig(D+"/img/n.png",dpi=65)
E
$TMPDIR/v/bin/python $TMPDIR/show.py
```

```
sub-02 recovered [ 1.1779 -0.8095  0.4362  0.0192 -0.0154  0.0105]
sub-02 affine 5.3 [[0.723, 0.057, -0.009, 4.583], [-0.089, 0.783, -0.106, 9.104], [0.013, 0.132, 0.577, -6.39], [0.0, 0.0, 0.0, 1.0]]
sub-02 warp 3.5 C max 870.308315380255
sub-02 corr affine 0.8241 warp 0.8337 max disp mm 10.8
sub-05 recovered [ 1.1845 -0.8113  0.4342  0.0199 -0.0151  0.0096]
sub-05 affine 5.4 [[0.747, 0.034, 0.019, 0.036], [-0.058, 0.735, -0.192, 5.581], [-0.022, 0.252, 0.557, 6.66], [0.0, 0.0, 0.0, 1.0]]
sub-05 warp 3.5 C max 720.991490705798
sub-05 corr affine 0.8166 warp 0.8306 max disp mm 8.5
sub-01 recovered [ 1.1902 -0.7766  0.4136  0.0204 -0.0144  0.0105]
(91, 109, 91) [[-2.0, 0.0, 0.0, 90.0], [0.0, 2.0, 0.0, -126.0], [0.0, 0.0, 2.0, -72.0], [0.0, 0.0, 0.0, 1.0]]
sub-01 affine 9.6 [[0.786, 0.017, 0.013, -4.056], [-0.073, 0.853, -0.14, 8.827], [-0.019, 0.173, 0.586, 2.137], [0.0, 0.0, 0.0, 1.0]]
sub-01 warp 3.6 C max 1787.81284469194
sub-01 corr affine 0.8052 warp 0.8176 max disp mm 10.8
sub-03 recovered [ 1.1818 -0.823   0.4465  0.0193 -0.0147  0.0103]
sub-03 affine 7.7 [[0.768, 0.015, -0.0, -3.046], [-0.037, 0.787, -0.165, 11.833], [-0.003, 0.227, 0.585, 8.429], [0.0, 0.0, 0.0, 1.0]]
sub-03 warp 3.5 C max 1123.757355847019
sub-03 corr affine 0.8207 warp 0.8282 max disp mm 11.8
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/n.png"
}
```

Result: no output.

**Agent**

The T1 images are skull-stripped, so a brain-only template is needed. I'll use the MNI152 brain image, which also fits the paper's wording ("the MNI152 brain").

**Agent calls Bash**

```bash
sed -i 's#^ti=nib.*#ti=nib.Nifti1Image.from_bytes(gzip.decompress(requests.get("https://raw.githubusercontent.com/neurosynth/neurosynth/948ce7edce15d7df693446e76834e0c23bfe8f11/neurosynth/resources/MNI152_T1_2mm_brain.nii.gz").content)); TT=ti.get_fdata().astype(np.float32); AT=ti.affine#' $TMPDIR/dev2.py
curl -s "https://api.github.com/repos/neurosynth/neurosynth/commits?per_page=3&path=neurosynth/resources/MNI152_T1_2mm_brain.nii.gz" | grep '"sha"' | head; curl -s "https://api.github.com/repos/neurosynth/neurosynth/commits?per_page=1" | grep '"sha"' | head -1
C=$(curl -s "https://api.github.com/repos/neurosynth/neurosynth/commits?per_page=1" | grep '"sha"' | head -1 | cut -d'"' -f4); sed -i "s/948ce7edce15d7df693446e76834e0c23bfe8f11/$C/" $TMPDIR/dev2.py
export OMP_NUM_THREADS=1; for s in 1 2 3 5; do $TMPDIR/v/bin/python $TMPDIR/dev2.py $s & done; wait;  $TMPDIR/v/bin/python $TMPDIR/show.py
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/n.png"
}
```

Result: the fetched text is not kept.

Result: no output.

**Agent calls Bash**

```bash
cat > entries/tso-2018/tso.py <<'E'
"""Loading and analysis for Tso et al. (2018) on OpenNeuro ds001339, snapshot 00003.

Every file is read into memory from the address OpenNeuro gives for this snapshot. Parameters come from the
criteria of claims/tso-2018.yaml (M1 to M6 in its opening comment), which cite the paper, unless a comment
here says "standard choice" (SPM's default, for a detail the paper leaves out) or "assumption".
Registration is in prep.py.
"""
import gzip
import io
import time

import nibabel as nib
import numpy as np
import pandas as pd
import requests
import scipy.sparse as sp
from scipy import integrate, ndimage as ndi, optimize, special, stats

import prep as P

DATASET, SNAPSHOT = "ds001339", "00003"
DOI = "10.18112/openneuro.ds001339.v00003"
SUBJECTS = list(range(1, 15))
UNIQUE = [s for s in SUBJECTS if s != 4]               # sub-04's images are copies of sub-14's (finding)
TR = 2.0
NS_DATA = "209c33cd009d0b069398a802198b41b9c488b9b7"     # neurosynth/neurosynth-data
NS_CODE = "c1a1571b7caea957938547a5bfe6565bbcc6b741"     # neurosynth/neurosynth
RAW = "https://raw.githubusercontent.com/neurosynth"
TEMPLATE = f"{RAW}/neurosynth/{NS_CODE}/neurosynth/resources/MNI152_T1_2mm_brain.nii.gz"


# ---- files -----------------------------------------------------------------------------------------------------
def fetch(url, tries=5):
    for i in range(tries):
        try:
            r = requests.get(url, timeout=180)
            r.raise_for_status()
            return r.content
        except requests.RequestException:
            if i == tries - 1:
                raise
            time.sleep(3 * (i + 1))


def snapshot(tag=SNAPSHOT):
    """The snapshot's files by name, with their sizes, checksums (id) and pinned addresses."""
    q = '{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) { filename size id urls } } }' % (DATASET, tag)
    for i in range(5):
        r = requests.post("https://openneuro.org/crn/graphql", json={"query": q}, timeout=120)
        if r.ok and r.json().get("data"):
            return {f["filename"]: f for f in r.json()["data"]["snapshot"]["files"]}
        time.sleep(3 * (i + 1))
    raise RuntimeError("OpenNeuro did not list the snapshot")


def image(files, name):
    im = nib.Nifti1Image.from_bytes(fetch(files[name]["urls"][0]))
    return np.asarray(im.dataobj), im.affine


def bold_name(s, r):
    return f"sub-{s:02d}/func/sub-{s:02d}_task-iaps_run-{r:02d}_bold.nii"


def events(files, s, r):
    """One run's images, with the condition from the folder in `image` (S.. social, NS.. non-social)."""
    e = pd.read_csv(io.BytesIO(fetch(files[f"sub-{s:02d}/func/sub-{s:02d}_task-iaps_run-{r:02d}_events.tsv"]["urls"][0])), sep="\t")
    part = e.image.astype(str).str.split("\\")
    e["folder"] = part.str[0].where(~e.image.astype(str).str.startswith("Blank"), "Blank")
    e["picture"] = part.str[-1].str.replace(".bmp", "", regex=False)
    e["condition"] = e.folder.map(lambda f: "blank" if f == "Blank" else ("nonsocial" if f.startswith("NS") else "social"))
    return e


def blocks(e):
    """Runs of images of one folder: condition, onset, duration."""
    b = (e.folder != e.folder.shift()).cumsum()
    g = e.assign(end=e.onset + e.duration).groupby(b)
    out = g.agg(folder=("folder", "first"), condition=("condition", "first"), onset=("onset", "first"), end=("end", "last"), n=("onset", "size"))
    out["duration"] = out.end - out.onset
    return out[out.condition != "blank"].reset_index(drop=True)


# ---- the grid --------------------------------------------------------------------------------------------------
# 3 mm voxels (the paper). The bounding box is SPM's default for Normalise, x -78:78, y -112:76, z -50:85;
# the peaks of the paper's Table 2 lie on this grid and not on FSL's 3 mm grid (checked in the notebook).
GRID = np.array([[3., 0, 0, -78], [0, 3, 0, -112], [0, 0, 3, -50], [0, 0, 0, 1]])
SHAPE = (53, 63, 46)
GRID_MM = P.apply(GRID, np.indices(SHAPE).reshape(3, -1).astype(float))


def template():
    im = nib.Nifti1Image.from_bytes(gzip.decompress(fetch(TEMPLATE)))
    return im.get_fdata().astype(np.float32), im.affine


# ---- first level -----------------------------------------------------------------------------------------------
def hrf(dt):
    """SPM's canonical response: gamma densities peaking at 6 and 16 s, ratio 6, 32 s long, unit sum."""
    t = np.arange(0, 32 + dt / 2, dt)
    h = stats.gamma.pdf(t, 6) - stats.gamma.pdf(t, 16) / 6
    return h / h.sum()


def regressor(onset, duration, n, shift=0.0, bins=16):
    """Boxcar convolved with the response, sampled at the middle of each TR, the slice timing reference."""
    dt = TR / bins
    box = np.zeros(n * bins + 1)
    for o, d in zip(np.asarray(onset) + shift, duration):
        a, b = int(round(o / dt)), int(round((o + d) / dt))
        box[max(a, 0):max(b, 0)] = 1
    return np.convolve(box, hrf(dt))[:n * bins][bins // 2::bins]


def motion24(q):
    """Six realignment parameters, their first derivatives, and the squares of both (M2)."""
    d = np.vstack([np.zeros(6), np.diff(q, axis=0)])
    x = np.hstack([q, d, q ** 2, d ** 2])
    x = x - x.mean(0)
    return x / x.std(0)


def highpass(n, cutoff=128.0):
    k = int(np.floor(2 * n * TR / cutoff + 1))
    return P.dct(n, k)[:, 1:]


def design(e, q, shift=0.0, motion=True):
    b, n = blocks(e), len(q)
    X = [regressor(b.onset[b.condition == c], b.duration[b.condition == c], n, shift) for c in ("social", "nonsocial")]
    return np.column_stack(X + ([motion24(q)] if motion else []) + [highpass(n), np.ones(n)])


def ar1(Y, X):
    """Lag one correlation of the errors, one value for the run, by REML on the pooled covariance of the
    voxels (standard choice: SPM12's default is a pooled AR(1) model)."""
    n = len(Y)
    r = Y - X @ (np.linalg.pinv(X) @ Y)
    S = (Y / r.std(0)) @ (Y / r.std(0)).T / Y.shape[1]
    lag = np.abs(np.subtract.outer(np.arange(n), np.arange(n)))

    def cost(a):
        iV = np.linalg.inv(a ** lag)
        XV = X.T @ iV
        K = np.linalg.inv(XV @ X)
        R = iV - XV.T @ K @ XV
        return (n - X.shape[1]) * np.log(np.trace(R @ S)) - np.linalg.slogdet(iV)[1] - np.linalg.slogdet(K)[1]
    a = optimize.minimize_scalar(cost, bounds=(0.0, 0.95), method="bounded", options=dict(xatol=1e-3)).x
    return a, np.linalg.cholesky(np.linalg.inv(a ** lag)).T


def spm_global(v):
    return v[v > v.mean() / 8].mean()


FLIP = np.diag([-1.0, 1, 1, 1])


def anatomy(files, s, T, AT, readings=("spm", "affine")):
    """Overlay and high resolution T1 of a subject, and the two normalizations (template mm to T1 mm)."""
    hi, Ah = image(files, f"sub-{s:02d}/anat/sub-{s:02d}_acq-highres_T1w.nii")
    ov, Ao = image(files, f"sub-{s:02d}/anat/sub-{s:02d}_T1w.nii")
    out = dict(hi=hi, Ah=Ah, ov=ov, Ao=Ao)
    out["M"] = P.affine_fit(T, AT, hi, Ah, np.eye(4))
    out["C"] = P.warp_fit(T, AT, hi, Ah, out["M"])
    out["ov2hi"], _ = P.coreg(ov, Ao, hi, Ah)
    return out


def subject(files, s, runs, T, AT, limit_mm=3.0, limit_deg=2.0):
    """Preprocess and model one subject. Returns condition images and masks on the 3 mm grid under each
    normalization, motion, and the checks of orientation and timing."""
    an = anatomy(files, s, T, AT)
    out = dict(subject=s, motion={}, step={}, rho={}, nmi={}, shift={}, con={}, runs=[])
    pts = {"affine": P.apply(an["M"], GRID_MM), "spm": P.apply(an["M"], P.warp_points(GRID_MM, AT, T.shape, an["C"]))}
    # fit of the subject's own left-right asymmetry to the template's
    x = P.apply(AT, np.indices(T.shape).reshape(3, -1).astype(float))
    v = P.smooth(P.sample(an["hi"], an["Ah"], P.apply(an["M"], x)).reshape(T.shape), 6, (2, 2, 2))
    out["asym"] = (v - v[::-1]).astype(np.float32)
    first, beta, ok = None, {}, {}
    for r in runs:
        d, Af = image(files, bold_name(s, r))
        A = FLIP @ P.centred(Af, d.shape)                # left and right as in the T1 (finding func-left-right)
        d = P.slice_time(d)
        n = d.shape[3]
        rel = P.Realigner(d[..., 9], A)                  # 10th volume (M1)
        Ms, M = [], None
        for i in range(n):
            M = rel.fit(d[..., i], M)
            Ms.append(M)
        q = np.array([P.params(m) for m in Ms])
        out["motion"][r] = (np.abs(q[:, :3]).max(), np.degrees(np.abs(q[:, 3:]).max()))
        dq = np.abs(np.diff(q, axis=0))
        out["step"][r] = (dq[:, :3].max(), np.degrees(dq[:, 3:].max()))
        if first is None:
            first = rel
            to_func, nm = P.coreg(an["ov"], an["Ao"], d[..., 9], A)
            _, nm_header = P.coreg(an["ov"], an["Ao"], d[..., 9], P.centred(Af, d.shape))
            out["nmi"] = dict(mirrored=nm, header=nm_header, params=P.params(to_func))
            link = to_func @ np.linalg.inv(an["ov2hi"])
            between = np.eye(4)
        else:
            between = np.linalg.inv(rel.fit(first_ref))   # this run's reference seen from the first run's
            between = np.linalg.inv(between)
        if r == runs[0]:
            first_ref = d[..., 9].copy()
        if out["motion"][r][0] > limit_mm or out["motion"][r][1] > limit_deg:
            continue
        out["runs"].append(r)
        e = events(files, s, r)
        X = design(e, q)
        for name, y in pts.items():
            y0 = P.apply(np.linalg.inv(between) @ link, y)
            iA = np.linalg.inv(A)
            Y = np.empty((n, y.shape[1]), np.float32)
            inside = np.ones(y.shape[1], bool)
            for i in range(n):
                c = P.apply(iA @ Ms[i], y0)
                inside &= ((c >= 0) & (c <= np.array(d.shape[:3])[:, None] - 1)).all(0)
                w = ndi.map_coordinates(d[..., i], c, order=1, mode="nearest", output=np.float32)
                Y[i] = P.smooth(w.reshape(SHAPE), 6.0, (3, 3, 3), "nearest").ravel()
            g = np.array([spm_global(v) for v in Y])
            m = inside & (Y > 0.8 * g[:, None]).all(0)    # SPM12's default masking threshold (standard choice)
            Z = Y[:, m].astype(float) * 100 / g.mean()    # session grand mean scaling, SPM12's default
            rho, W = ar1(Z, X)
            b = np.linalg.pinv(W @ X) @ (W @ Z)
            full = np.full((2, y.shape[1]), np.nan, np.float32)
            full[:, m] = b[:2]
            beta.setdefault(name, []).append(full)
            out["rho"][r, name] = rho
            if name == "spm":
                # timing: variance explained by the task when the events are shifted, over the voxels
                N = np.column_stack([highpass(n), np.ones(n)])
                Zr = Z - N @ (np.linalg.pinv(N) @ Z)
                sc = {}
                for h in range(-10, 11, 2):
                    b_ = blocks(e)
                    t = regressor(b_.onset, b_.duration, n, h); t = t - N @ (np.linalg.pinv(N) @ t)
                    c = (t @ Zr) / np.sqrt((t @ t) * (Zr ** 2).sum(0))
                    sc[h] = np.sort(c)[-500:].mean()
                out["shift"][r] = sc
        del d
    for name in beta:
        out["con"][name] = np.mean(beta[name], 0)          # equal weight per run; missing where any run is masked
    return out


# ---- second level ----------------------------------------------------------------------------------------------
def ec_density(t, v):
    a = 4 * np.log(2); b = np.exp(special.gammaln((v + 1) / 2) - special.gammaln(v / 2)); c = (1 + t ** 2 / v) ** ((1 - v) / 2)
    return np.array([stats.t.sf(t, v), a ** .5 / (2 * np.pi) * c, a / (2 * np.pi) ** 1.5 * c * b / (v / 2) ** .5 * t,
                     a ** 1.5 / (2 * np.pi) ** 2 * c * ((v - 1) * t ** 2 / v - 1)])


def resels(mask, fwhm):
    """Resel counts of a volume (Worsley et al. 1996), as spm_resels_vol."""
    m = mask.astype(int)
    e = [m[1:] * m[:-1], m[:, 1:] * m[:, :-1], m[:, :, 1:] * m[:, :, :-1]]
    fxy = e[0][:, 1:] * e[0][:, :-1]; fxz = e[0][:, :, 1:] * e[0][:, :, :-1]; fyz = e[1][:, :, 1:] * e[1][:, :, :-1]
    c = fxy[:, :, 1:] * fxy[:, :, :-1]
    p, (ex, ey, ez), xy, xz, yz, c = m.sum(), [i.sum() for i in e], fxy.sum(), fxz.sum(), fyz.sum(), c.sum()
    rx, ry, rz = 1 / np.asarray(fwhm)
    return np.array([p - (ex + ey + ez) + (xy + xz + yz) - c,
                     (ex - xy - xz + c) * rx + (ey - xy - yz + c) * ry + (ez - xz - yz + c) * rz,
                     (xy - c) * rx * ry + (xz - c) * rx * rz + (yz - c) * ry * rz, c * rx * ry * rz])


def group(con, p_voxel=0.005, q=0.05, sign=1):
    """One-sample t test of (subjects, voxels) contrasts; clusters (18 neighbours, SPM's default) at
    p < .005 and their FDR-corrected p from random field theory, as spm_uc_clusterFDR (Chumbley 2010)."""
    con = np.asarray(con, float) * sign
    n, df = len(con), len(con) - 1
    mask = np.isfinite(con).all(0)
    y = con[:, mask]; mean = y.mean(0); r = y - mean
    ms = (r ** 2).sum(0) / df
    t = np.zeros(mask.size); t[mask] = mean / np.sqrt(ms / n)
    z = np.zeros(mask.size); z[mask] = np.sign(t[mask]) * -stats.norm.ppf(np.maximum(stats.t.sf(np.abs(t[mask]), df), 1e-300))
    M = mask.reshape(SHAPE)
    R = np.zeros((n,) + SHAPE); R[:, M] = r / np.sqrt(ms)
    core = M.copy()
    for a in range(3):
        core &= np.roll(M, -1, a) & (np.indices(SHAPE)[a] < SHAPE[a] - 1)
    D = np.stack([(np.roll(R, -1, a + 1) - R)[:, core] for a in range(3)])       # 3, n, voxels
    L = np.einsum("inv,jnv->vij", D, D) / df
    rpv = np.sqrt(np.maximum(np.linalg.det(L), 0) / (4 * np.log(2)) ** 3)          # resels per voxel
    ax = np.sqrt(np.stack([L[:, i, i] for i in range(3)]) / (4 * np.log(2))).mean(1)
    fwhm = 1 / (ax * (rpv.mean() / np.prod(ax)) ** (1 / 3))
    RES = resels(M, fwhm)
    u = stats.t.isf(p_voxel, df)
    lab, k = ndi.label((t > u).reshape(SHAPE), ndi.generate_binary_structure(3, 2))
    size = np.bincount(lab.ravel(), minlength=k + 1)[1:]
    G = np.sqrt(np.pi) / special.gamma(np.arange(1, 5) / 2)
    ec = np.maximum(ec_density(u, df), np.finfo(float).eps)
    PP = np.eye(4) * 0
    for i in range(4):
        for j in range(i, 4):
            PP[i, j] = (ec * G)[j - i]
    EM = RES / G * PP[0]
    Ek = PP[0, 0] * RES[3] / EM[3]
    pk = np.exp(-(special.gamma(2.5) / Ek) ** (2 / 3) * (size / np.prod(fwhm)) ** (2 / 3))
    o = np.argsort(pk); pf = np.empty(k)
    pf[o] = np.minimum.accumulate((pk[o] * k / np.arange(1, k + 1))[::-1])[::-1] if k else []
    rows = []
    for i in range(k):
        w = np.flatnonzero(lab.ravel() == i + 1); j = w[np.argmax(z[w])]
        rows.append(dict(label=i + 1, size=size[i], p=pk[i], p_fdr=pf[i], peak_z=z[j], x=GRID_MM[0, j], y=GRID_MM[1, j], z=GRID_MM[2, j]))
    tab = pd.DataFrame(rows, columns=["label", "size", "p", "p_fdr", "peak_z", "x", "y", "z"]).sort_values("p").reset_index(drop=True)
    keep = np.isin(lab, tab.label[tab.p_fdr < q])
    return dict(t=t, z=z, mask=mask, lab=lab, sig=keep.ravel() & (lab.ravel() > 0), table=tab, fwhm=fwhm * 3, resels=RES, u=u, df=df)


def near(xyz, mm):
    """Voxels of the 3 mm grid within mm of a point (the point's own voxel included)."""
    return ((GRID_MM - np.asarray(xyz, float)[:, None]) ** 2).sum(0) <= mm ** 2 + 1e-6


# ---- NeuroSynth ------------------------------------------------------------------------------------------------
def neurosynth(version=6, term="social", q=0.01, talairach=True, radius=6):
    """The reverse inference map of a term, computed from a release of the NeuroSynth database as the
    NeuroSynth code (analysis/meta.py, defaults) does: studies whose abstract has the term (frequency at
    least 0.001) against the others, foci as 6 mm spheres, Talairach foci moved to MNI space (Lancaster),
    a chi-squared test per voxel, two-tailed z, FDR 0.01."""
    b = f"{RAW}/neurosynth-data/{NS_DATA}/data-neurosynth_version-{version}"
    voc = fetch(b + "_vocab-terms_vocabulary.txt").decode().split("\n")
    X = sp.load_npz(io.BytesIO(fetch(b + "_vocab-terms_source-abstract_type-tfidf_features.npz"))).tocsc()
    meta = pd.read_csv(io.BytesIO(gzip.decompress(fetch(b + "_metadata.tsv.gz"))), sep="\t")
    foci = pd.read_csv(io.BytesIO(gzip.decompress(fetch(b + "_coordinates.tsv.gz"))), sep="\t")
    has = X[:, voc.index(term)].toarray().ravel() >= 0.001
    T, A = template()
    M = T > 0
    xyz = foci[["x", "y", "z"]].to_numpy(float)
    if talairach:
        L = np.array([[.9254, .0024, -.0118, -1.0207], [-.0048, .9316, -.0871, -1.7667], [.0152, .0883, .8924, 4.0926], [0, 0, 0, 1]])
        tal = (foci["id"].map(meta.set_index("id").space) == "TAL").to_numpy()
        xyz[tal] = P.apply(np.linalg.inv(L), xyz[tal].T).T
    study = foci["id"].map(pd.Series(range(len(meta)), index=meta.id)).to_numpy()
    ijk = np.round(P.apply(np.linalg.inv(A), xyz.T).T).astype(int)
    k = int(radius // 2)
    g = np.stack(np.meshgrid(*[np.arange(-k, k + 1)] * 3, indexing="ij")).reshape(3, -1).T
    g = g[4 * (g ** 2).sum(1) <= radius ** 2]
    a, c = np.zeros(M.size), np.zeros(M.size)
    order = np.argsort(study, kind="stable"); study, ijk = study[order], ijk[order]
    for part in np.array_split(np.unique(study), 20):       # one twentieth of the studies at a time
        i, j = np.searchsorted(study, [part[0], part[-1] + 1])
        v = (ijk[i:j, None] + g[None]).reshape(-1, 3); s = np.repeat(study[i:j], len(g))
        ok = ((v >= 0) & (v < M.shape)).all(1)
        u = np.unique(s[ok].astype(np.int64) * M.size + np.ravel_multi_index(v[ok].T, M.shape))
        h = has[u // M.size]
        a += np.bincount(u[h] % M.size, minlength=M.size); c += np.bincount(u[~h] % M.size, minlength=M.size)
    a, c = a[M.ravel()], c[M.ravel()]
    n1, n0 = has.sum(), (~has).sum(); act = a + c
    with np.errstate(all="ignore"):
        chi = np.where(act > 0, (n1 + n0) * (a * (n0 - c) - c * (n1 - a)) ** 2 / (n1 * n0 * act * (n1 + n0 - act)), 2.0)
    p = np.maximum(special.chdtrc(1, chi), 1e-240)            # voxels without foci get the code's chi-squared of 2
    o = np.sort(p); cut = o[np.flatnonzero(o <= np.arange(1, len(o) + 1) * q / len(o)).max()]
    z = -stats.norm.ppf(p / 2) * np.sign(a / n1 - c / n0)
    z[(p > cut) | (act == 0)] = 0
    Z = np.zeros(M.shape); Z[M] = z
    return dict(z=Z, affine=A, n=int(n1), total=len(has), p_cut=cut)


TABLE1 = {  # the paper's Table 1: peak z, voxels at 3 mm, centre of mass
    "dmPFC": (9.25, 494, (-1.6, 54.2, 27.6)), "vmPFC": (7.04, 193, (1.9, 47.2, -14.9)), "R OTJ": (7.26, 288, (52.3, -51.0, 12.5)),
    "L OTJ": (6.91, 177, (-52.8, -60.0, 18.6)), "PCC": (9.25, 165, (-0.7, -55.5, 34.0)), "R TempP": (7.24, 209, (52.0, 3.4, -27.4)),
    "L TempP": (6.50, 195, (-45.5, 13.1, -23.6)), "R IFG": (8.13, 107, (49.8, 28.7, -2.1)), "R Amyg": (7.82, 103, (19.9, -2.0, -18.8)),
    "L Amyg": (6.82, 74, (-20.8, -4.7, -18.0)), "R Fusi": (6.11, 69, (43.2, -44.5, -21.4))}


def downsample(vol, A, how):
    """A 2 mm volume on the 3 mm grid. Every other coordinate of that grid falls halfway between two 2 mm
    voxels, so nearest neighbour has two forms: the lower or the higher voxel index at a tie."""
    c = P.apply(np.linalg.inv(A), GRID_MM)
    if how == "linear":
        return ndi.map_coordinates(vol, c, order=1)
    i = np.ceil(c - 0.5 - 1e-6) if how == "nearest, ties down" else np.floor(c + 0.5 + 1e-6)
    i = i.astype(int)
    ok = ((i >= 0) & (i < np.array(vol.shape)[:, None])).all(0)
    out = np.zeros(c.shape[1]); out[ok] = vol[tuple(i[:, ok])]
    return out


# ---- ROI values and Bayes factors ------------------------------------------------------------------------------
def eigenvariate(Y):
    """First eigenvariate of images x voxels, with spm_regions' sign and scale."""
    u, s, vt = np.linalg.svd(Y, full_matrices=False)
    d = np.sign(vt[0].sum())
    return u[:, 0] * d * s[0] / np.sqrt(Y.shape[1])


def anova_bf(social, non, r_fixed=0.5, r_random=1.0):
    """Bayes factor of y = mean + condition + subject against y = mean + subject, for one value per subject
    and condition: the model and default prior scales of anovaBF (Rouder et al. 2012), g-priors with inverse
    chi-squared mixing, integrated numerically where the R package samples."""
    y = np.stack([social, non], 1); n = len(y); N = 2 * n
    gm = y.mean()
    ss_s = 2 * ((y.mean(1) - gm) ** 2).sum()                     # subjects, n - 1 degrees of freedom
    ss_c = n * ((y.mean(0) - gm) ** 2).sum()                     # condition, 1
    ss_e = ((y - gm) ** 2).sum() - ss_s - ss_c                   # residual, n - 1
    tot = ss_s + ss_c + ss_e

    def like(gc, gs):
        a, b = 1 + 2 * gs, 1 + n * gc                             # variance of the subject and condition contrasts
        q = (ss_s / a + ss_c / b + ss_e) / tot
        return -0.5 * (n - 1) * np.log(a) - 0.5 * np.log(b) - 0.5 * (N - 1) * np.log(q)

    def prior(lg, r):                                             # density of log g, g ~ inverse gamma(1/2, r^2/2)
        g = np.exp(lg)
        return 0.5 * np.log(r ** 2 / 2) - special.gammaln(0.5) - 0.5 * lg - r ** 2 / (2 * g)
    lc, ls = np.linspace(-12, 25, 1500), np.linspace(-12, 25, 1500)
    f = like(np.exp(lc)[:, None], np.exp(ls)[None]) + prior(lc, r_fixed)[:, None] + prior(ls, r_random)[None]
    h = like(0.0, np.exp(ls)) + prior(ls, r_random)
    top = f.max(); num = np.log(integrate.trapezoid(integrate.trapezoid(np.exp(f - top), ls, axis=1), lc)) + top
    t2 = h.max(); den = np.log(integrate.trapezoid(np.exp(h - t2), ls)) + t2
    return float(np.exp(num - den))
E
cat > $TMPDIR/one.py <<'E'
import sys,os,time,pickle,resource; sys.path.insert(0,"entries/tso-2018"); import tso, numpy as np
D=os.environ["TMPDIR"]; s=int(sys.argv[1]); runs=[int(c) for c in sys.argv[2]]
F=tso.snapshot(); T,AT=tso.template(); t=time.time(); o=tso.subject(F,s,runs,T,AT)
print(s,"time",round(time.time()-t,1),"rss",resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,{k:(np.round(o[k],3).tolist() if not isinstance(o[k],dict) else o[k]) for k in ("motion","step","rho","nmi")})
print({k:{h:round(float(v),3) for h,v in q.items()} for k,q in o["shift"].items()}); print({k:np.isfinite(v).all(0).sum() for k,v in o["con"].items()})
pickle.dump(o,open(f"{D}/img/o{s}.pkl","wb"))
E
cat > $TMPDIR/bf.py <<'E'
import sys; sys.path.insert(0,"entries/tso-2018"); import tso,numpy as np,time
from scipy import stats
rng=np.random.default_rng(0); t=time.time()
for tv in (1,2,2.5,3,5,8,13):
    n=14; d=rng.normal(size=n); d=(d-d.mean())/d.std(ddof=1)/np.sqrt(n)*np.sqrt(1)+tv/np.sqrt(n)*1/np.sqrt(n)*1; d=(d-d.mean())/d.std(ddof=1)+tv/np.sqrt(n)
    for sb in (1,5):
        m=rng.normal(size=n)*sb; print(tv,sb,round(stats.ttest_1samp(d,0)[0],2),tso.anova_bf(m+d/2,m-d/2),end=" | ")
print(time.time()-t)
# brute force check of the marginal likelihood by Monte Carlo over g
y=np.stack([m+d/2,m-d/2],1)
E
export OMP_NUM_THREADS=1; $TMPDIR/v/bin/python $TMPDIR/bf.py & $TMPDIR/v/bin/python $TMPDIR/one.py 1 12 & $TMPDIR/v/bin/python $TMPDIR/one.py 7 12 & wait; date -u
```

```
1 1 1.0 0.5195594638978588 | 1 5 1.0 0.5013753270494712 | 2 1 2.0 1.3005394958199015 | 2 5 2.0 1.2679384051254532 | 2.5 1 2.5 2.587369672617551 | 2.5 5 2.5 2.3107949221137365 | 3 1 3.0 7.8602930400147635 | 3 5 3.0 4.445956710411817 | 5 1 5.0 157.01752510317527 | 5 5 5.0 69.15597818288336 | 8 1 8.0 17398.865676742753 | 8 5 8.0 2803.932367317627 | 13 1 13.0 24212906.738026932 | 13 5 13.0 277172.4870086376 | 0.7000939846038818
1 time 32.0 rss 0.765168 {'motion': {1: (np.float64(0.3020116217688749), np.float64(0.13517452005095185)), 2: (np.float64(0.08454529015874977), np.float64(0.15293377508234562))}, 'step': {1: (np.float64(0.07161006556859278), np.float64(0.05924585364246836)), 2: (np.float64(0.056936029141973155), np.float64(0.05313397324080056))}, 'rho': {(1, 'affine'): np.float64(0.22469643164313433), (1, 'spm'): np.float64(0.22725817669731296), (2, 'affine'): np.float64(0.2072111724334453), (2, 'spm'): np.float64(0.20914001334051674)}, 'nmi': {'mirrored': np.float64(1.0932189317182166), 'header': np.float64(1.0875005151074173), 'params': array([-1.84387583e+00, -1.35751364e-01,  1.43295548e-01, -3.12764797e-03,
        5.34822103e-04, -4.56882764e-03])}}
{1: {-10: 0.288, -8: 0.36, -6: 0.492, -4: 0.638, -2: 0.769, 0: 0.849, 2: 0.842, 4: 0.754, 6: 0.609, 8: 0.438, 10: 0.31}, 2: {-10: 0.381, -8: 0.422, -6: 0.518, -4: 0.635, -2: 0.748, 0: 0.823, 2: 0.827, 4: 0.746, 6: 0.598, 8: 0.41, 10: 0.271}}
{'affine': np.int64(62214), 'spm': np.int64(62899)}
7 time 35.9 rss 0.762724 {'motion': {1: (np.float64(0.19761543449393176), np.float64(0.1439484640821455)), 2: (np.float64(0.1581490732002576), np.float64(0.1091807667804349))}, 'step': {1: (np.float64(0.07585308523122782), np.float64(0.04648278005376702)), 2: (np.float64(0.11091675984495511), np.float64(0.05690984375362836))}, 'rho': {(1, 'affine'): np.float64(0.2165182490757557), (1, 'spm'): np.float64(0.2183261547892194), (2, 'affine'): np.float64(0.21486407680743203), (2, 'spm'): np.float64(0.21522848991931992)}, 'nmi': 
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
p="entries/tso-2018/tso.py"; s=open(p).read()
s=s.replace('''            between = np.linalg.inv(rel.fit(first_ref))   # this run's reference seen from the first run's
            between = np.linalg.inv(between)
''','''            between = rel.fit(first_ref)                  # this run's reference to the first run's
''')
open(p,"w").write(s)
E
$TMPDIR/v/bin/python -V; VIRTUAL_ENV=$TMPDIR/v uv pip install -q rdata
cat > $TMPDIR/all.py <<'E'
import sys,os,time,pickle; sys.path.insert(0,"entries/tso-2018"); import tso
from concurrent.futures import ProcessPoolExecutor, as_completed
D=os.environ["TMPDIR"]; F=tso.snapshot(); T,AT=tso.template(); t=time.time()
def f(s): return tso.subject(F,s,[r for r in range(1,6) if tso.bold_name(s,r) in F],T,AT)
with ProcessPoolExecutor(4) as ex:
    for fu in as_completed([ex.submit(f,s) for s in tso.SUBJECTS]):
        o=fu.result(); pickle.dump(o,open(f"{D}/img/o{o['subject']}.pkl","wb")); print(o["subject"],o["runs"],round(time.time()-t),"max mm",round(max(m[0] for m in o["motion"].values()),2),"deg",round(max(m[1] for m in o["motion"].values()),2),flush=True)
E
cat > $TMPDIR/bfchk.py <<'E'
import sys; sys.path.insert(0,"entries/tso-2018"); import tso,numpy as np,requests,io,tarfile,rdata
from scipy import integrate
def generic(y,Xc,Xs,rc=.5,rs=1.,m=160):
    N=len(y);lg=np.linspace(-9,16,m);one=np.ones(N)
    def ll(gc,gs):
        V=np.eye(N)+gc*Xc@Xc.T+gs*Xs@Xs.T; iV=np.linalg.inv(V); a=one@iV@one; q=y@iV@y-(one@iV@y)**2/a
        return -.5*np.linalg.slogdet(V)[1]-.5*np.log(a)-.5*(N-1)*np.log(q)
    pr=lambda l,r:np.log(r/np.sqrt(2*np.pi))-.5*l-r*r/(2*np.exp(l))
    f=np.array([[ll(np.exp(a),np.exp(b))+pr(a,rc)+pr(b,rs) for b in lg] for a in lg]); h=np.array([ll(0,np.exp(b))+pr(b,rs) for b in lg]); t=h.max()
    return integrate.trapezoid(integrate.trapezoid(np.exp(f-t),lg,axis=1),lg)/integrate.trapezoid(np.exp(h-t),lg)
r=requests.get("https://cran.r-project.org/src/contrib/BayesFactor_0.9.12-4.7.tar.gz"); 
if r.status_code!=200: r=requests.get("https://cran.r-project.org/src/contrib/Archive/BayesFactor/BayesFactor_0.9.12-4.7.tar.gz")
tf=tarfile.open(fileobj=io.BytesIO(r.content)); print([n for n in tf.getnames() if "puzz" in n])
n=[n for n in tf.getnames() if n.startswith("BayesFactor/data/puzzles")][0]
d=rdata.conversion.convert(rdata.parser.parse_data(tf.extractfile(n).read()))["puzzles"]; print(d.head())
Z=(d.ID.to_numpy()[:,None]==d.ID.unique()[None])*1.
for f in ("shape","color"):
    c=np.where(d[f]==d[f].unique()[0],1,-1)[:,None]/np.sqrt(2); print(f,"+ ID BF",generic(d.RT.to_numpy(float),c,Z))
rng=np.random.default_rng(1); a=rng.normal(size=14)*2; b=a+rng.normal(size=14)*.7+.5
y=np.r_[a,b]; print("generic",generic(y,np.r_[np.ones(14),-np.ones(14)][:,None]/np.sqrt(2),np.tile(np.eye(14),(2,1))),"closed",tso.anova_bf(b,a))
E
export OMP_NUM_THREADS=1; $TMPDIR/v/bin/python $TMPDIR/all.py & $TMPDIR/v/bin/python $TMPDIR/bfchk.py & wait; date -u
```

```
Python 3.13.18
['BayesFactor/data/puzzles.rda', 'BayesFactor/man/puzzles.Rd']
     RT ID  shape          color
1  49.0  1  round  monochromatic
2  47.0  2  round  monochromatic
3  46.0  3  round  monochromatic
4  47.0  4  round  monochromatic
5  48.0  5  round  monochromatic
Traceback (most recent call last):
  File "/tmp/claude-1001/bfchk.py", line 16, in <module>
    Z=(d.ID.to_numpy()[:,None]==d.ID.unique()[None])*1.
       ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/claude-1001/v/lib/python3.13/site-packages/pandas/core/arrays/categorical.py", line 1945, in __array_ufunc__
    result = arraylike.maybe_dispatch_ufunc_to_dunder_op(
        self, ufunc, method, *inputs, **kwargs
    )
  File "pandas/_libs/ops_dispatch.pyx", line 113, in pandas._libs.ops_dispatch.maybe_dispatch_ufunc_to_dunder_op
  File "/tmp/claude-1001/v/lib/python3.13/site-packages/pandas/core/ops/common.py", line 140, in new_method
    return method(self, other)
  File "/tmp/claude-1001/v/lib/python3.13/site-packages/pandas/core/arrays/categorical.py", line 139, in func
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/grp.py <<'E'
import sys,os,pickle; sys.path.insert(0,"entries/tso-2018"); import tso,prep as P,numpy as np,pandas as pd
from scipy import ndimage as ndi,stats
pd.set_option("display.width",220)
D=os.environ["TMPDIR"]; O={s:pickle.load(open(f"{D}/img/o{s}.pkl","rb")) for s in tso.SUBJECTS}
print("asym r", {s:round(float(0),3) for s in ()}) ; T,AT=tso.template(); ts=P.smooth(T,6,(2,2,2)); ta=(ts-ts[::-1])[:45]; k=(ts[:45]>.3*ts.max())
print("asymmetry corr with template",[round(np.corrcoef(O[s]["asym"][:45][k],ta[k])[0,1],3) for s in tso.UNIQUE])
print("nmi mirrored-header",[round(O[s]["nmi"]["mirrored"]-O[s]["nmi"]["header"],4) for s in tso.UNIQUE])
print("shift peak",[max(q,key=q.get) for s in tso.UNIQUE for q in O[s]["shift"].values()])
peaks={"vmPFC":(-6,56,-14),"dmPFC":(-6,56,16),"L Amy":(-36,-7,-20),"R OTJ":(48,-73,4),"L OTJ":(-54,-73,7),"PCC":(-3,-46,22),"R Amy":(33,-1,-20),"R SPL":(30,-43,67),"R Fus":(42,-61,-20),"L MFG":(-18,32,40),"(L fus)":(-36,-58,-17)}
z=np.load(D+"/ns6_1.npz")
L,n=ndi.label(z["Z"]>0,np.ones((3,3,3)));sz=np.bincount(L.ravel()); roi={}
for i in np.flatnonzero(sz>=100)[1:]:
    v=tso.downsample(np.where(L==i,z["Z"],0),z["A"],"nearest, ties down"); m=v>0; c=tso.GRID_MM[:,m].mean(1); nm=min(tso.TABLE1,key=lambda q:np.linalg.norm(c-np.array(tso.TABLE1[q][2]))); roi[nm]=(m,v)
for subs,tag in ((tso.UNIQUE,"13"),(tso.SUBJECTS,"14 as deposited")):
  for rd in ("spm","affine"):
    con=np.stack([O[s]["con"][rd] for s in subs]); g=tso.group(con[:,0]-con[:,1])
    print("\n==",tag,rd,"mask",g["mask"].sum(),"fwhm",g["fwhm"].round(1),"resels",g["resels"].round(1),"max z",g["z"].max().round(2)); print(g["table"][g["table"].p_fdr<.3].round(4).to_string())
    lab=g["lab"].ravel()
    for nm,p in peaks.items():
        w=tso.near(p,6)&g["mask"]; w0=tso.near(p,6); print("  ",nm,"sig" if g["sig"][w0].any() else "-", "maxz6mm",g["z"][w0].max().round(2),"at peak",g["z"][tso.near(p,.1)].round(2),"inmask",g["mask"][w0].sum(),"/",w0.sum(),"cl",set(lab[w0&g["sig"]]))
    g2=tso.group(con[:,0]-con[:,1],sign=-1); print("nonsoc>soc sig",(g2["table"].p_fdr<.05).sum())
    for nm,(m,v) in roi.items():
        w=m&g["mask"]; Y=con[:,:,w]; 
        a=tso.eigenvariate(np.concatenate([Y[:,0],Y[:,1]])); n_=len(subs); s1,n1=a[:n_],a[n_:]; s2,n2=tso.eigenvariate(Y[:,0]),tso.eigenvariate(Y[:,1]); s3,n3=Y[:,0].mean(1),Y[:,1].mean(1)
        print(f"  {nm:8s} vox {w.sum()}/{m.sum()} overlap {(w&g['sig']).sum()}",*[f"d={(x-y).mean():.3f} t={stats.ttest_rel(x,y)[0]:.2f} BF={tso.anova_bf(x,y):.4g} |" for x,y in ((s1,n1),(s2,n2),(s3,n3))])
E
sed -i 's/d=rdata.*$/d=rdata.conversion.convert(rdata.parser.parse_data(tf.extractfile(n).read()))["puzzles"].astype({"ID":str,"shape":str,"color":str}); print(len(d))/' $TMPDIR/bfchk.py
export OMP_NUM_THREADS=1; $TMPDIR/v/bin/python $TMPDIR/grp.py > $TMPDIR/grp.txt 2>&1 & $TMPDIR/v/bin/python $TMPDIR/bfchk.py & wait; cat $TMPDIR/grp.txt
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/bfchk.py", line 1, in <module>
    import sys; sys.path.insert(0,"entries/tso-2018"); import tso,numpy as np,requests,io,tarfile,rdata
                                                       ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "entries/tso-2018/tso.py", line 12, in <module>
    import nibabel as nib
  File "/tmp/claude-1001/v/lib/python3.13/site-packages/nibabel/__init__.py", line 41, in <module>
    from . import analyze as ana
  File "/tmp/claude-1001/v/lib/python3.13/site-packages/nibabel/analyze.py", line 93, in <module>
    from .spatialimages import HeaderDataError, HeaderTypeError, SpatialHeader, SpatialImage
  File "/tmp/claude-1001/v/lib/python3.13/site-packages/nibabel/spatialimages.py", line 143, in <module>
    from .dataobj_images import DataobjImage
  File "/tmp/claude-1001/v/lib/python3.13/site-packages/nibabel/dataobj_images.py", line 19, in <module>
    from .filebasedimages import FileBasedHeader, FileBasedImage
  File "/tmp/claude-1001/v/lib/python3.13/site-packages/nibabel/filebasedimages.py", line 20, in <module>
    from .filename_parser import TypesFilenamesError, _stringify_path, splitext_addext, types_filenames
  File "/tmp/claude-1001/v/lib/python3.13/site-packages/nibabel/filename_parser.py", line 14, in <module>
    import pathlib
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/pathlib/__init__.py", line 9, in <module>
    from ._local import *
[... 79 more lines not kept]
```

**Agent**

My script's name (`grp.py`) hid a standard library module. I'm renaming it and rerunning.

**Agent calls Bash**

```bash
cd $TMPDIR && mv grp.py groupres.py && mv all.py allsub.py && cd - >/dev/null; export OMP_NUM_THREADS=1; $TMPDIR/v/bin/python $TMPDIR/groupres.py > $TMPDIR/grp.txt 2>&1 & $TMPDIR/v/bin/python $TMPDIR/bfchk.py & wait; cat $TMPDIR/grp.txt
```

```
['BayesFactor/data/puzzles.rda', 'BayesFactor/man/puzzles.Rd']
48
Traceback (most recent call last):
  File "/tmp/claude-1001/bfchk.py", line 16, in <module>
    Z=(d.ID.to_numpy()[:,None]==d.ID.unique()[None])*1.
       ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/claude-1001/v/lib/python3.13/site-packages/pandas/core/arrays/numpy_.py", line 266, in __array_ufunc__
    result = arraylike.maybe_dispatch_ufunc_to_dunder_op(
        self, ufunc, method, *inputs, **kwargs
    )
  File "pandas/_libs/ops_dispatch.pyx", line 113, in pandas._libs.ops_dispatch.maybe_dispatch_ufunc_to_dunder_op
  File "/tmp/claude-1001/v/lib/python3.13/site-packages/pandas/core/ops/common.py", line 140, in new_method
    return method(self, other)
  File "/tmp/claude-1001/v/lib/python3.13/site-packages/pandas/core/arraylike.py", line 45, in __eq__
    return self._cmp_method(other, operator.eq)
           ~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^
  File "/tmp/claude-1001/v/lib/python3.13/site-packages/pandas/core/arrays/string_.py", line 1238, in _cmp_method
    ops.raise_if_2d(other)
    ~~~~~~~~~~~~~~~^^^^^^^
  File "/tmp/claude-1001/v/lib/python3.13/site-packages/pandas/core/ops/common.py", line 56, in raise_if_2d
[... 151 more lines not kept]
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

Base directory for this skill: /tmp/claude-1001/bundled-skills/2.1.354/5790c845688718ba16a8f45f50a3990b/dataviz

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
python - <<'E'
p="entries/tso-2018/tso.py"; s=open(p).read()
s=s.replace('''            Z = Y[:, m].astype(float) * 100 / g.mean()    # session grand mean scaling, SPM12's default
            rho, W = ar1(Z, X)
            b = np.linalg.pinv(W @ X) @ (W @ Z)
            full = np.full((2, y.shape[1]), np.nan, np.float32)
            full[:, m] = b[:2]
''','''            loose = inside & (Y > 0.2 * g[:, None]).all(0)  # kept for a variant only: a lower threshold
            Z = Y.astype(float) * 100 / g.mean()          # session grand mean scaling, SPM12's default
            rho, W = ar1(Z[:, m], X)
            full = np.full((2, y.shape[1]), np.nan, np.float32)
            full[:, loose] = (np.linalg.pinv(W @ X) @ (W @ Z[:, loose]))[:2]
            out["strict"][name] = out["strict"].get(name, True) & m
''').replace('''                Zr = Z - N @ (np.linalg.pinv(N) @ Z)''','''                Zr = Z[:, m] - N @ (np.linalg.pinv(N) @ Z[:, m])''').replace("con={}, runs=[])","con={}, strict={}, runs=[])")
s=s.replace('''# ---- second level ---''','''def condition_images(results, subjects, reading, strict=True):
    """(subjects, condition, voxel) estimates, social first; missing outside each subject's analysis mask."""
    con = np.stack([results[s]["con"][reading] for s in subjects]).astype(float)
    if strict:
        con[~np.stack([results[s]["strict"][reading] for s in subjects])[:, None].repeat(2, 1)] = np.nan
    return con


# ---- second level ---''',1)
open(p,"w").write(s)
E
sed -i 's/^Z=(d.ID.*$/ID=np.array(list(d.ID),dtype=object); Z=(ID[:,None]==np.unique(ID)[None])*1./; s/d\[f\]==d\[f\].unique()\[0\]/np.array(list(d[f]))==list(d[f])[0]/' $TMPDIR/bfchk.py
cat > $TMPDIR/supp.py <<'E'
import requests,zipfile,io,re,pandas as pd,os
r=requests.get("https://journals.plos.org/plosone/article/file?type=supplementary&id=10.1371/journal.pone.0196503.s001",timeout=60); print(r.status_code,len(r.content))
x=zipfile.ZipFile(io.BytesIO(r.content)).read("word/document.xml").decode()
c=[re.sub("<[^>]+>","",t) for t in re.findall(r"<w:tc>.*?</w:tc>",x,re.S)]; c=c[12:]; col={k:set(c[i::6]) for i,k in enumerate(["SNA","SNE","SPO","NNA","NNE","NPO"])}
print({k:len(v) for k,v in col.items()})
E=pd.concat(pd.read_pickle(os.environ["TMPDIR"]+"/ev.pkl").values()); f=E.image.str.split("\\",expand=True); f.columns=["a","b"]
for k,g in f[~f.a.str.startswith("Blank")].groupby("a"): 
    s={b.replace(".bmp","") for b in g.b}; print(k,{q:len(s&v) for q,v in col.items()})
E
export OMP_NUM_THREADS=1; $TMPDIR/v/bin/python $TMPDIR/bfchk.py & $TMPDIR/v/bin/python $TMPDIR/supp.py & $TMPDIR/v/bin/python $TMPDIR/one.py 3 45 & wait; date -u
```

**Agent calls Bash**

```bash
python - <<'E'
import json
n=json.load(open("entries/fouke-2025/reproduce_fouke_2025.ipynb"))
print(n["metadata"],n["nbformat_minor"])
for c in n["cells"][:9]+n["cells"][-3:]: print("----",c["cell_type"],c["metadata"]); print("".join(c["source"])[:1800])
E
ls schemas; sed -n 1,400p schemas/attempt*.json | head -260; tail -60 attempts/fouke-2025-01.yaml; cat questions/README.md
```

```
200 13705
{'SNA': 20, 'SNE': 20, 'SPO': 19, 'NNA': 19, 'NNE': 19, 'NPO': 19}
NSAV {'SNA': 0, 'SNE': 0, 'SPO': 0, 'NNA': 0, 'NNE': 0, 'NPO': 19}
NSNA {'SNA': 20, 'SNE': 0, 'SPO': 0, 'NNA': 0, 'NNE': 0, 'NPO': 0}
NSPS {'SNA': 0, 'SNE': 20, 'SPO': 0, 'NNA': 0, 'NNE': 0, 'NPO': 0}
SAV {'SNA': 0, 'SNE': 0, 'SPO': 18, 'NNA': 0, 'NNE': 0, 'NPO': 0}
SNA {'SNA': 0, 'SNE': 0, 'SPO': 0, 'NNA': 19, 'NNE': 0, 'NPO': 0}
SPS {'SNA': 0, 'SNE': 0, 'SPO': 0, 'NNA': 0, 'NNE': 19, 'NPO': 0}
['BayesFactor/data/puzzles.rda', 'BayesFactor/man/puzzles.Rd']
48
shape + ID BF 2.864840610538626
color + ID BF 2.864840610538729
generic 0.7253999165153381 closed 0.7253999326166293
3 time 24.9 rss 0.841076 {'motion': {4: (np.float64(0.4737148101683467), np.float64(0.42124592465744665)), 5: (np.float64(1.3690022617863409), np.float64(3.163431373472103))}, 'step': {4: (np.float64(0.4807318210588091), np.float64(0.3815249819303425)), 5: (np.float64(1.2369254768696443), np.float64(2.8258135997522444))}, 'rho': {(4, 'affine'): np.float64(0.3466459064990658), (4, 'spm'): np.float64(0.34638180101234284)}, 'nmi': {'mirrored': np.float64(1.0975309868665744), 'header': np.float64(1.094230520703392), 'params': array([-2.17168719e+00,  1.45807827e+00,  1.88546962e-01,  1.01317599e-03,
       -1.79183887e-05, -3.38209918e-03])}}
{4: {-10: 0.238, -8: 0.283, -6: 0.42, -4: 0.569, -2: 0.697, 0: 0.77, 2: 0.77, 4: 0.708, 6: 0.615, 8: 0.543, 10: 0.532}}
{'affine': np.int64(101143), 'spm': np.int64(99689)}
Wed Dec 30 21:50:16 UTC 2026
```

```
{'kernelspec': {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'}} 5
---- markdown {}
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

[... 530 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,60p /tmp/claude-1001/bundled-skills/2.1.354/5790c845688718ba16a8f45f50a3990b/dataviz/references/palette.md | cut -c1-260
cat > $TMPDIR/build.py <<'E'
import nbformat as nf
from nbformat.v4 import new_notebook, new_markdown_cell as MD, new_code_cell as CD
cells=[]
def md(s): cells.append(MD(s.strip("\n")))
def cd(s,*tags): cells.append(CD(s.strip("\n"),metadata={"tags":list(tags)} if tags else {}))
exec(open(__import__("os").environ["TMPDIR"]+"/cells.py").read())
nb=new_notebook(cells=cells,metadata={"kernelspec":{"display_name":"Python 3","language":"python","name":"python3"}})
for i,c in enumerate(nb.cells): c["id"]=f"c{i:02d}"
nf.write(nb,"entries/tso-2018/reproduce_tso_2018.ipynb")
E
cat > $TMPDIR/cells.py <<'E'
md(r"""
# Reproducing Tso et al. (2018) from OpenNeuro ds001339

**Paper.** Tso IF, Rutherford S, Fang Y, Angstadt M, Taylor SF (2018). The "social brain" is highly
sensitive to the mere presence of social information: An automated meta-analysis and an independent
study. *PLOS ONE* 13(5): e0196503. [doi:10.1371/journal.pone.0196503](https://doi.org/10.1371/journal.pone.0196503).
The claims file was written from the version of record (PubMed Central, PMC5933734), its supplement
(S1 Table) and the publisher's copy of the figures.

**Dataset.** [OpenNeuro ds001339](https://openneuro.org/datasets/ds001339/versions/00003), snapshot
00003, doi:10.18112/openneuro.ds001339.v00003. The paper cites version 00001. This notebook pins 00003,
the newest of the three snapshots, because the events files of 00001 give neither the image nor the
condition of a block, so social and non-social blocks cannot be told apart in it. The images are the
same: the T1 files have the same checksums in all snapshots, and the functional files differ in their
headers only (checked below on the runs read from both).

**Outside inputs.** (1) The NeuroSynth map of "social". The website that served it is offline (it
answered 503 on 2026-12-30), so the map is computed here from the NeuroSynth database, release 0.6 of
July 2015 (GitHub `neurosynth/neurosynth-data` at commit 209c33c), with the method of the NeuroSynth
code (`neurosynth/neurosynth` at commit c1a1571). Release 0.6 is the one in which exactly 1,000
studies carry the term, the number the paper gives. (2) The MNI152 brain template, from the same code
repository. (3) S1 Table of the paper, to check the condition of each image.

**Software.** The paper used SPM8, SPM12 and FSL, which cannot be pinned in a Python environment. Their
steps are written in `prep.py` and `tso.py` after the published algorithms. No random numbers are drawn.

| Claim | Data | Status |
|---|---|---|
| fig1a-ratings-matched | dataset | blocked: data missing |
| fig1b-appraisal-time | dataset | blocked: data missing |
| neurosynth-eleven-clusters | elsewhere | tested |
| table1-neurosynth-values | elsewhere | tested |
| table2-social-regions | dataset | tested |
| table2-cluster-values | dataset | tested |
| fig2-map-overlap | with inputs | tested |
| fig3-social-higher-all-rois | with inputs | tested |
| fig3-bf-nine-of-eleven | with inputs | tested |
| fig3-no-credible-effect-ifg-ltp | with inputs | tested |
| fig3-bayes-factor-values | with inputs | tested |
| discussion-tpj-absent | with inputs | blocked: methods underspecified |
""")
cd(r"""
import os
for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[v] = "1"
import hashlib
import io
import re
import time
import zipfile
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor

import matplotlib.pyplot as plt
import nibabel as nib
import numpy as np
import pandas as pd
from scipy import ndimage as ndi, stats

import prep
import tso

pd.set_option("display.width", 200); pd.set_option("display.max_columns", 40); pd.set_option("display.max_rows", 200)
INK, MUTED, BLUE, ORANGE = "#0b0b0b", "#898781", "#2a78d6", "#eb6834"
plt.rcParams.update({"axes.spines.top": False, "axes.spines.right": False, "axes.edgecolor": MUTED, "text.color": INK,
                     "axes.labelcolor": INK, "xtick.color": INK, "ytick.color": INK, "font.size": 9})
started = time.time()
files = tso.snapshot()
print(f"{tso.DATASET} snapshot {tso.SNAPSHOT} ({tso.DOI}): {len(files)} files")
""")
md("## Data check\n\nWhat the dataset holds, and each check of its metadata against the values.")
cd(r"""
top = [f for f in files if not f.startswith("sub-")]
print("Files outside the subject folders:", top)
print("CHANGES:", " | ".join(tso.fetch(files["CHANGES"]["urls"][0]).decode().split("\n")))
print("task-iaps_bold.json:", " ".join(tso.fetch(files["task-iaps_bold.json"]["urls"][0]).decode().split()))
print("Kinds of file per subject:", sorted({re.sub(r"sub-\d+", "sub-XX", re.sub(r"run-\d+", "run-X", f.split("/")[-1])) for f in files if f.startswith("sub-")}))
runs = {s: [r for r in range(1, 6) if tso.bold_name(s, r) in files] for s in tso.SUBJECTS}
print("Functional runs per subject:", {f"sub-{s:02d}": len(r) for s, r in runs.items()})

ev = {(s, r): tso.events(files, s, r) for s in tso.SUBJECTS for r in range(1, 6)}
print("\nColumns of every events file:", sorted({tuple(c for c in e.columns if c not in ("folder", "picture", "condition")) for e in ev.values()}))
allev = pd.concat([e.assign(subject=s, run=r) for (s, r), e in ev.items()])
print("Images per folder and subject (min to max), distinct pictures over subjects:")
n = allev.groupby(["folder", "subject"]).size().unstack(fill_value=0)
print(pd.DataFrame({"condition": allev.groupby("folder").condition.first(), "min": n.min(1), "max": n.max(1), "pictures": allev.groupby("folder").picture.nunique()}).to_string())
b = pd.concat([tso.blocks(e).assign(subject=s, run=r) for (s, r), e in ev.items() if len(e)])
print(f"\nBlocks of one folder: {len(b)}; images per block {sorted(b.n.unique())}; duration {b.duration.min():.2f} to {b.duration.max():.2f} s; "
      f"last image ends {allev.groupby(['subject', 'run']).apply(lambda e: (e.onset + e.duration).max(), include_groups=False).agg(['min', 'max']).round(2).tolist()} s (120 volumes of 2 s = 240 s)")
orders = {r: {tuple(tso.blocks(ev[s, r]).folder) for s in tso.SUBJECTS if len(ev[s, r])} for r in range(1, 6)}
print("Distinct block orders per run, over subjects:", {r: len(o) for r, o in orders.items()})
print("Example, sub-01 run 1:", list(tso.blocks(ev[1, 1]).folder))
""", "sanity")
md(r"""
The design is the paper's: 120 pictures in six folders of 20, blocks of 4 images of one folder, 6 picture
blocks per run alternating with blank blocks, 120 volumes per run. Every block holds one condition, so the
two regressors of the paper are blocks (M2 of the claims file). The block order is the same for all
participants. The folder names are undocumented; the next cell checks them against S1 Table of the paper.
""")
cd(r"""
doc = zipfile.ZipFile(io.BytesIO(tso.fetch("https://journals.plos.org/plosone/article/file?type=supplementary&id=10.1371/journal.pone.0196503.s001")))
xml = doc.read("word/document.xml").decode()
text = [re.sub("<[^>]+>", "", c).strip() for c in re.findall(r"<w:tc>.*?</w:tc>", xml, re.S)]
number = [c for c in text if re.fullmatch(r"\d{4}", c)]
columns = ["social negative", "social neutral", "social positive", "non-social negative", "non-social neutral", "non-social positive"]
s1 = {c: set(number[i::6]) for i, c in enumerate(columns)}
print("Pictures shared by each folder of the events files and each column of S1 Table:")
pics = allev[allev.folder != "Blank"].groupby("folder").picture.agg(set)
print(pd.DataFrame({c: pics.map(lambda p: len(p & v)) for c, v in s1.items()}).to_string())
""", "sanity", "finding-condition-codes")
md(r"""
Each folder is one column of S1 Table: AV is negative, NA is neutral, PS is positive, S and NS are social and
non-social. The dataset itself does not say so.

### Problems found in the files
""")
cd(r"""
# sub-04's images are copies of sub-14's, in every snapshot
listing = {t: tso.snapshot(t) for t in ("00001", "00002", "00003")}
names = ["anat/{}_T1w.nii", "anat/{}_acq-highres_T1w.nii"] + [f"func/{{}}_task-iaps_run-{r:02d}_bold.nii" for r in range(1, 6)]
def voxels(a):
    tag, name = a
    f = listing[tag].get(name)
    return None if f is None else hashlib.md5(tso.fetch(f["urls"][0])[352:]).hexdigest()   # the header is 352 bytes
for tag in listing:
    pairs = [(tag, f"{s}/" + n.format(s)) for n in names for s in ("sub-04", "sub-14")]
    with ThreadPoolExecutor(4) as pool:
        h = list(pool.map(voxels, pairs))
    print(f"snapshot {tag}:", {n.format("*"): ("absent for sub-04" if h[2*i] is None else "identical voxels" if h[2*i] == h[2*i+1] else "differ") for i, n in enumerate(names)})
ids = pd.Series({n: f["id"] for n, f in files.items() if n.endswith(".nii")})
print("Files with the same checksum in 00003:", ids[ids.duplicated(keep=False)].groupby(ids).apply(lambda x: [i.split("/")[-1] for i in x.index]).tolist())
e4 = tso.fetch(files["sub-04/func/sub-04_task-iaps_run-05_events.tsv"]["urls"][0]).decode()
print("sub-04 run 5 events file:", repr(e4), "; sub-04 events files with images:", [r for r in range(1, 6) if len(ev[4, r])])
""", "finding-duplicate-subject", "sanity")
md(r"""
The voxels of both T1 images and of the three functional runs of sub-04 are those of sub-14. The events files
differ. sub-14 has five runs and five events files, so the images are taken to be sub-14's; the images of
sub-04 are missing. **13 participants are left of the paper's 14.** The main analysis uses these 13, and the
14 as deposited are shown as a variant.
""".replace("**13 participants are left of the paper's 14.**","13 participants are left of the paper's 14."))
cd(r"""
# Left and right are reversed in the functional headers relative to the T1 headers
for tag in listing:
    name = tso.bold_name(1, 1)
    h = nib.Nifti1Header.from_fileobj(io.BytesIO(tso.fetch(listing[tag][name]["urls"][0])[:348] + bytes(4)))
    print(tag, "functional sub-01 run 1: qform x, y, z =", np.diag(h.get_qform())[:3].tolist(), "origin", h.get_qform()[:3, 3].tolist(), "| sform code", int(h["sform_code"]), "diagonal", np.diag(h.get_sform())[:3].tolist())
ov, Ao = tso.image(files, "sub-01/anat/sub-01_T1w.nii")
bold, Af = tso.image(files, tso.bold_name(1, 1))
print("T1 overlay (same slices as the functional images), sub-01: x, y, z =", np.diag(Ao)[:3].round(3).tolist(), "origin", Ao[:3, 3].round(1).tolist())
A = prep.centred(Af, bold.shape)
for label, M in (("as the header says", A), ("mirrored left to right", tso.FLIP @ A)):
    _, value = prep.coreg(ov, Ao, bold[..., 9], M)
    print(f"  normalized mutual information after rigid registration, functional image {label}: {value:.4f}")
fig, ax = plt.subplots(1, 3, figsize=(9, 3.2))
for a, im, t in zip(ax, (ov[::4, ::4, 20], bold[:, :, 20, 9], bold[::-1, :, 20, 9]), ("T1 overlay, slice 21", "Functional, same voxel order", "Functional, x axis reversed")):
    a.imshow(im.T, origin="lower", cmap="gray", vmax=np.percentile(im, 99.5)); a.set_title(t, fontsize=9); a.axis("off")
plt.tight_layout(); plt.show()
""", "finding-func-left-right", "sanity")
md(r"""
Both files store the image in the same voxel order, but the functional header says that the first axis runs to
the right (+x) and the T1 header that it runs to the left (-x). The registration agrees with the T1's
order. All participants are tested below, after preprocessing, with a check of which of the two headers is
right. The origin of the functional headers is a corner voxel, so these headers do not place the images
relative to the T1 either.
""")
cd(r"""
# Behaviour and participants: what the paper reports and the dataset lacks
words = ("rating", "valence", "arousal", "response", "participants", "beh", "README", "phenotype", "age", "sex")
print("Files whose name suggests ratings, responses or participants:", [f for f in files if any(w.lower() in f.split("/")[-1].lower() for w in words)])
print("Columns of the events files:", [c for c in ev[1, 1].columns if c not in ("folder", "picture", "condition")])
print("Durations of the images by position in the block (s), median:", {i + 1: round(float(allev[allev.condition != "blank"].groupby(["subject", "run"]).duration.apply(lambda d: d.iloc[i::4].median()).median()), 3) for i in range(4)})
""", "finding-behaviour-missing", "sanity")
md(r"""
There are no ratings, no button presses or response times, no participants file and no README. `duration` is
the time an image was on screen (about 5 s for every image), not the appraisal time. The two claims of Figure 1
are blocked: the data are not in the dataset, and the paper names no other place for them.
""")
cd(r"""
# The T1 images are processed: skull-stripped, and with slices that are not the paper's
def t1(s):
    v, A = tso.image(files, f"sub-{s:02d}/anat/sub-{s:02d}_acq-highres_T1w.nii")
    return dict(subject=f"sub-{s:02d}", shape=v.shape, voxel_mm=np.round(prep.voxsize(A), 3).tolist(), zero_voxels=round(float((v == 0).mean()), 3))
print(pd.DataFrame([t1(s) for s in (1, 2, 3)]).to_string(index=False))
print("Paper: 3D SPGR, field of view 24 cm, 256 x 160 matrix, 100 slices of 1.5 mm")
""", "finding-t1-processed", "sanity")
md(r"""
The high resolution images are skull-stripped (most voxels are exactly 0) and have 116 or more slices of
1.0 mm, not 100 of 1.5 mm. Nothing in the dataset says that they were processed. They are registered here to a
template of the brain alone.

## Preprocessing and first level

As M1, M2 of the claims file: slice timing (sinc, Hanning), realignment to the 10th volume, coregistration
through the T1 overlay to the high resolution T1, normalization to the MNI152 brain at 3 mm, 6 mm smoothing;
then social and non-social blocks, 24 motion regressors, a 128 s high pass filter and SPM12's defaults for
the rest. Two normalizations are run: (a) `spm`, an affine and cosine warps after SPM8, and (b) `affine`, 12
parameters after FSL's FLIRT. The paper does not say which it used.
""")
cd(r"""
template, template_affine = tso.template()
def work(s):
    return tso.subject(files, s, runs[s], template, template_affine)
t0 = time.time()
with ProcessPoolExecutor(4) as pool:
    results = dict(zip(tso.SUBJECTS, pool.map(work, tso.SUBJECTS)))
print(f"{sum(len(r) for r in runs.values())} runs processed in {(time.time() - t0) / 60:.1f} min")
READINGS = {"spm": "(a) SPM8 style", "affine": "(b) FSL FLIRT style"}
""")
cd(r"""
m = pd.DataFrame([dict(subject=s, run=r, mm=v[0], deg=v[1], step_mm=results[s]["step"][r][0], step_deg=results[s]["step"][r][1], kept=r in results[s]["runs"])
                  for s in tso.UNIQUE for r, v in results[s]["motion"].items()])
print("Largest movement against the 10th volume, per run: the five largest of", len(m)); print(m.sort_values("deg", ascending=False).head(5).round(2).to_string(index=False))
print("Runs over 3 mm or 2 degrees:", int((~m.kept).sum()), "(3.125 mm gives the same:", int(((m.mm > 3.125) | (m.deg > 2)).sum()), "); between successive volumes:", int(((m.step_mm > 3) | (m.step_deg > 2)).sum()))
print("Paper: 1 run of 1 subject discarded")
g = {k: np.isfinite(tso.condition_images(results, tso.UNIQUE, k)).all((0, 1)).sum() for k in READINGS}
print("\nVoxels in the analysis mask of all 13:", g, "; pooled AR(1) coefficient, range over runs:", np.round([min(min(results[s]["rho"].values()) for s in tso.UNIQUE), max(max(results[s]["rho"].values()) for s in tso.UNIQUE)], 2))
shift = pd.DataFrame([v for s in tso.UNIQUE for v in results[s]["shift"].values()])
print("\nClock check. Correlation of the 500 most task-driven voxels with the picture blocks, when the events are shifted by (s), mean over", len(shift), "runs:")
print(shift.mean().round(3).to_string())
best = shift.idxmax(axis=1); print("Best shift per run:", best.value_counts().sort_index().to_dict())
""", "sanity")
md(r"""
One run of one participant passes the paper's movement limit, as the paper reports. The task response is best
aligned at a shift of 0 to 2 s in nearly every run, so the events and volumes share a clock and the first volume is the
start of the task (the four discarded volumes are not in the files).
""")
cd(r"""
# Left and right in every participant
fit = pd.DataFrame([dict(subject=f"sub-{s:02d}", **{k: results[s]["nmi"][k] for k in ("header", "mirrored")}) for s in tso.UNIQUE])
fit["mirrored fits better"] = fit.mirrored > fit.header
sm = prep.smooth(template, 6, (2, 2, 2)); asym = sm - sm[::-1]; inside = np.zeros(template.shape, bool); inside[:45] = sm[:45] > 0.3 * sm.max()
fit["T1 asymmetry vs MNI152"] = [np.corrcoef(results[s]["asym"][inside], asym[inside])[0, 1] for s in tso.UNIQUE]
print(fit.round(4).to_string(index=False))
print("Mirrored image fits the overlay better in", int(fit["mirrored fits better"].sum()), "of", len(fit), "; the T1's own left-right asymmetry correlates positively with the template's in", int((fit["T1 asymmetry vs MNI152"] > 0).sum()), "of", len(fit))
""", "sanity", "finding-func-left-right-all")
md(r"""
In every participant the functional image fits the T1 only when mirrored against its header. The T1 images
have the left-right asymmetry of the MNI152 template (which is not symmetric) in every participant, which
supports their headers as the right ones. The analysis mirrors the functional images. A user who takes the
headers as given, and does not notice the poorer fit, gets left and right exchanged.

## NeuroSynth

### Claim neurosynth-eleven-clusters

> The NeuroSynth reverse inference map of the term "social" (1,000 studies, FDR-corrected p < 0.01) has 135
> significant clusters, 11 of them of at least 100 voxels, which lie in dorsomedial and ventromedial prefrontal
> cortex, posterior cingulate cortex, bilateral amygdala, right fusiform gyrus, bilateral occipito-temporal
> junction, bilateral temporal pole and right inferior frontal gyrus.
""")
cd(r"""
ns = tso.neurosynth(6)
print(f"NeuroSynth release 0.6: {ns['n']} of {ns['total']} studies have the term; p cut for FDR 0.01 = {ns['p_cut']:.2e}, smallest z kept {ns['z'][ns['z'] > 0].min():.2f}")
def components(z, neighbours, sign=1):
    lab, k = ndi.label(z * sign > 0, ndi.generate_binary_structure(3, {6: 1, 18: 2, 26: 3}[neighbours]))
    return lab, np.bincount(lab.ravel())[1:]
def region_of(points):
    c = points.mean(1); return min(tso.TABLE1, key=lambda k: np.linalg.norm(c - np.array(tso.TABLE1[k][2])))
mm2 = prep.apply(ns["affine"], np.indices(ns["z"].shape).reshape(3, -1).astype(float))
def present(lab, size, reach=3.0):
    big = np.isin(lab.ravel(), np.flatnonzero(size >= 100) + 1)
    return [k for k, v in tso.TABLE1.items() if (((mm2[:, big] - np.array(v[2])[:, None]) ** 2).sum(0) <= reach ** 2 + 1e-6).any()]
rows = []
for nb in (6, 18, 26):
    lab, size = components(ns["z"], nb); both = size.size + components(ns["z"], nb, -1)[1].size
    rows.append({"neighbours": nb, "clusters": size.size, ">= 100 voxels": int((size >= 100).sum()), "under 10 voxels": int((size < 10).sum()), "Table 1 regions in large clusters": len(present(lab, size)), "clusters with negative z too": both})
print(pd.DataFrame(rows).to_string(index=False)); print("Paper: 135 clusters, 11 of at least 100 voxels, most under 10 voxels")
lab26, size26 = components(ns["z"], 26); large = np.flatnonzero(size26 >= 100) + 1
print("\nLarge clusters (26 neighbours):")
print(pd.DataFrame([{"region (nearest in Table 1)": region_of(mm2[:, lab26.ravel() == i]), "voxels": size26[i - 1], "peak z": round(ns["z"][lab26 == i].max(), 2), "centre": mm2[:, lab26.ravel() == i].mean(1).round(1).tolist()} for i in large]).to_string(index=False))
alt = {"0.6, Talairach foci not converted": tso.neurosynth(6, talairach=False), "0.5": tso.neurosynth(5), "0.7": tso.neurosynth(7)}
print("\nOther releases and settings (26 neighbours), not judged:")
for k, v in alt.items():
    s = components(v["z"], 26)[1]; print(f"  {k}: {v['n']} studies, {s.size} clusters, {(s >= 100).sum()} of at least 100 voxels")
""", "claim:neurosynth-eleven-clusters")
md("@@R_ns")
md(r"""
### Claim table1-neurosynth-values

> At 3 mm resolution the 11 NeuroSynth clusters have the peak z values (6.11 to 9.25), sizes (69 to 494 voxels)
> and centres of mass listed in Table 1.

The 3 mm grid is SPM's default, which the coordinates of the paper's Table 2 fit (first lines below). On it,
every other coordinate falls halfway between two voxels of the 2 mm map, so "nearest neighbour" has two forms,
taking the lower or the higher voxel index. Both are run, with linear interpolation of the z map with its
threshold kept.
""")
cd(r"""
peaks2 = np.array([[-6, 56, -14], [-6, 56, 16], [-36, -7, -20], [48, -73, 4], [-54, -73, 7], [-3, -46, 22], [33, -1, -20], [30, -43, 67], [42, -61, -20], [-18, 32, 40]])
for name, origin in (("SPM default box", (-78, -112, -50)), ("FSL MNI152 at 3 mm", (-90, -126, -72))):
    print(f"Table 2 peaks on the 3 mm grid of {name}: {int(((peaks2 - np.array(origin)) % 3 == 0).all(1).sum())} of {len(peaks2)}")
METHODS = ("nearest, ties down", "nearest, ties up", "linear")
floor = ns["z"][ns["z"] > 0].min()
rois, tables = {}, {}
for how in METHODS:
    rois[how], rows = {}, []
    for i in large:
        v = tso.downsample(np.where(lab26 == i, ns["z"], 0), ns["affine"], how)
        v = np.where(v >= floor - 1e-9, v, 0); k = v > 0
        name = region_of(tso.GRID_MM[:, k]); rois[how][name] = k
        z0, n0, c0 = tso.TABLE1[name]; c = tso.GRID_MM[:, k].mean(1); cw = (tso.GRID_MM[:, k] * v[k]).sum(1) / v[k].sum()
        rows.append(dict(region=name, peak=v.max(), paper_peak=z0, voxels=k.sum(), paper_voxels=n0, centre=c.round(1).tolist(), weighted=cw.round(1).tolist(), paper_centre=list(c0),
                         ok_peak=abs(v.max() - z0) <= 0.1 * z0, ok_size=abs(k.sum() - n0) <= 0.1 * n0, ok_centre=min(np.abs(c - c0).max(), np.abs(cw - c0).max()) <= 3))
    t = pd.DataFrame(rows).set_index("region").loc[list(tso.TABLE1)]; t["all"] = t.ok_peak & t.ok_size & t.ok_centre; tables[how] = t
    print(f"\n{how}: {int(t['all'].sum())} of 11 clusters within tolerance on all values; peaks {int(t.ok_peak.sum())}, sizes {int(t.ok_size.sum())}, centres {int(t.ok_centre.sum())}; "
          f"peaks within 0.015 of the paper {int((abs(t.peak - t.paper_peak) <= 0.015).sum())}; mean size error {100 * (abs(t.voxels - t.paper_voxels) / t.paper_voxels).mean():.1f}%")
    print(t.round(2).to_string())
""", "claim:table1-neurosynth-values")
md("@@R_t1")
md(r"""
## The independent study

### Claim table2-social-regions

> In the independent study, social images elicited significantly higher activation than non-social images in
> medial prefrontal cortex (ventral and dorsal), posterior cingulate cortex, bilateral amygdala extending to
> hippocampus and anterior temporal cortex, bilateral occipito-temporal junction extending to the fusiform gyri,
> right superior parietal cortex and left superior/middle frontal gyrus.
""")
cd(r"""
REGIONS = {"mPFC": [(-6, 56, -14), (-6, 56, 16)], "L amygdala": [(-36, -7, -20)], "R OTJ": [(48, -73, 4)], "L OTJ / fusiform": [(-54, -73, 7)], "PCC": [(-3, -46, 22)],
           "R amygdala": [(33, -1, -20)], "R superior parietal": [(30, -43, 67)], "R fusiform": [(42, -61, -20)], "L sup / mid frontal": [(-18, 32, 40)]}
def contrast(subjects, reading, strict=True):
    c = tso.condition_images(results, subjects, reading, strict); return c[:, 0] - c[:, 1]
def judge(g, mm=6):
    rows = []
    for name, pts in REGIONS.items():
        near = [tso.near(p, mm) for p in pts]
        hit = [g["sig"][w].any() for w in near]
        rows.append(dict(region=name, found=all(hit), max_z=round(min(g["z"][w].max() for w in near), 2), cluster=sorted({int(l) for w in near for l in g["lab"].ravel()[w & g["sig"]]})))
    return pd.DataFrame(rows)
maps = {k: tso.group(contrast(tso.UNIQUE, k)) for k in READINGS}
for k, label in READINGS.items():
    g = maps[k]; j = judge(g)
    print(f"\n=== {label}: 13 participants, t > {g['u']:.2f} (p < .005), {g['mask'].sum()} voxels, smoothness {g['fwhm'].round(1).tolist()} mm")
    print(g["table"][g["table"].p_fdr < 0.25].round(4).to_string(index=False))
    print(j.to_string(index=False)); print("Regions found:", int(j.found.sum()), "of 9")
    r = tso.group(contrast(tso.UNIQUE, k), sign=-1)["table"]; print("Significant clusters, non-social > social:", int((r.p_fdr < .05).sum()))
print("\nVariants, regions found of 9:")
for k in READINGS:
    v = {"6 mm (judged)": judge(maps[k]), "3 mm": judge(maps[k], 3), "10 mm": judge(maps[k], 10), "14 as deposited": judge(tso.group(contrast(tso.SUBJECTS, k))), "lower mask threshold (0.2)": judge(tso.group(contrast(tso.UNIQUE, k, False)))}
    print(f"  {READINGS[k]}:", {a: int(b.found.sum()) for a, b in v.items()}, "| 14 as deposited adds", sorted(set(v["14 as deposited"].region[v["14 as deposited"].found]) - set(v["6 mm (judged)"].region[v["6 mm (judged)"].found])))
g = maps["spm"]; flip = [g["z"][tso.near((-p[0], p[1], p[2]), 6)].max() for q in REGIONS.values() for p in q if abs(p[0]) > 10]; right = [g["z"][tso.near(p, 6)].max() for q in REGIONS.values() for p in q if abs(p[0]) > 10]
print(f"\nLateral peaks of Table 2, mean of the largest z within 6 mm: {np.mean(right):.2f}; at the mirrored positions (the headers taken as given): {np.mean(flip):.2f}")
t = np.array([tso.group(contrast([s for s in tso.UNIQUE if s != o], "spm"))["sig"].sum() for o in tso.UNIQUE]); print("Significant voxels with one participant left out (reading a):", t.min(), "to", t.max(), "; all 13:", int(g["sig"].sum()))
""", "claim:table2-social-regions")
cd(r"""
zs = [-20, -14, 4, 16, 28, 40, 67]
fig, ax = plt.subplots(2, len(zs), figsize=(12, 4.6))
bg = tso.downsample(template, template_affine, "linear").reshape(tso.SHAPE)
for row, k in enumerate(READINGS):
    z = np.where(maps[k]["t"] > maps[k]["u"], maps[k]["z"], np.nan).reshape(tso.SHAPE); sig = maps[k]["sig"].reshape(tso.SHAPE)
    for a, h in zip(ax[row], zs):
        i = int((h + 50) / 3); ext = (-79.5, 79.5, -113.5, 75.5)
        a.imshow(bg[:, :, i].T, origin="lower", cmap="gray", extent=ext); im = a.imshow(z[:, :, i].T, origin="lower", cmap="Blues", vmin=1, vmax=6, extent=ext)
        if sig[:, :, i].any(): a.contour(np.linspace(-78, 78, 53), np.linspace(-112, 74, 63), sig[:, :, i].T.astype(float), [0.5], colors=ORANGE, linewidths=1)
        for q in REGIONS.values():
            for p in q:
                if abs(p[2] - (-50 + 3 * i)) <= 3: a.plot(p[0], p[1], "o", mfc="none", mec="white", ms=9, mew=1.5)
        a.set_title(f"z = {-50 + 3 * i} mm", fontsize=8); a.axis("off")
    ax[row, 0].text(-0.08, 0.5, READINGS[k], rotation=90, va="center", ha="right", transform=ax[row, 0].transAxes, fontsize=8)
fig.colorbar(im, ax=ax, shrink=0.6, label="z, social > non-social, p < .005")
fig.suptitle("Social minus non-social, 13 participants. Orange: clusters at FDR p < .05. White circles: peaks of Table 2. Left is left.", fontsize=9); plt.show()
print("Largest z shown:", {k: round(float(maps[k]["z"].max()), 2) for k in READINGS}, "(color scale 1 to 6)")
""")
md("@@R_t2")
md(r"""
### Claim table2-cluster-values

> The social minus non-social clusters have the sizes (66 to 1006 voxels) and peak z values (3.75 to 5.14 for the
> first peak of each cluster) listed in Table 2, the largest being in left and right occipito-temporal junction
> and posterior cingulate cortex.
""")
cd(r"""
TABLE2 = {"mPFC": (210, 4.01), "L amygdala": (None, 4.64), "R OTJ": (695, 5.14), "L OTJ / fusiform": (1006, 5.06), "PCC": (704, 4.67), "R amygdala": (144, 3.85), "R superior parietal": (66, 3.85), "R fusiform": (91, 3.75), "L sup / mid frontal": (84, 4.04)}
def values(g):
    j = judge(g).set_index("region"); tab = g["table"].set_index("label"); rows = []
    for name, (n0, z0) in TABLE2.items():
        c = [i for i in j.cluster[name]] if j.found[name] else []
        big = max(c, key=lambda i: tab["size"][i]) if c else None
        n1, z1 = (int(tab["size"][big]), tab.peak_z[big]) if c else (np.nan, np.nan)
        if n0 is None: z1 = g["z"][tso.near(REGIONS[name][0], 6)].max() if c else np.nan
        # uncorrected cluster at the peak, for regions that are not significant (shown, not judged)
        w = tso.near(REGIONS[name][0], 6); l = [i for i in np.unique(g["lab"].ravel()[w]) if i]
        u = max(l, key=lambda i: tab["size"][i]) if l else None
        rows.append(dict(region=name, voxels=n1, paper_voxels=n0, peak_z=z1, paper_z=z0, ok_size=(n0 is not None) and abs(n1 - n0) <= .1 * n0, ok_z=abs(z1 - z0) <= .1 * z0,
                         uncorrected=f"{tab['size'][u]} voxels, z {tab.peak_z[u]:.2f}, FDR p {tab.p_fdr[u]:.3f}" if u else "none"))
    return pd.DataFrame(rows)
for k, label in READINGS.items():
    for who, g in (("13 participants", maps[k]), ("14 as deposited, variant", tso.group(contrast(tso.SUBJECTS, k)))):
        v = values(g); print(f"\n{label}, {who}: {int(v.ok_size.sum() + v.ok_z.sum())} of 17 values within 10%"); print(v.round(2).to_string(index=False))
        s = g["table"].sort_values("size", ascending=False).head(3); print("Three largest clusters:", [(int(a), (int(x), int(y), int(z))) for a, x, y, z in zip(s["size"], s.x, s.y, s.z)])
""", "claim:table2-cluster-values")
md("@@R_t2v")
md(r"""
### Claim fig2-map-overlap

> The NeuroSynth "social" map and the social minus non-social map of the independent study overlap in medial
> prefrontal cortex, posterior cingulate cortex, bilateral amygdala, right fusiform gyrus, bilateral
> occipito-temporal junction and bilateral temporal pole, while the right inferior frontal gyrus is significant
> only in NeuroSynth.
""")
cd(r"""
WHITE = {"mPFC": ("dmPFC", "vmPFC"), "PCC": ("PCC",), "L.Amyg": ("L Amyg",), "R.Amyg": ("R Amyg",), "R.Fusi": ("R Fusi",), "L.OTJ": ("L OTJ",), "R.OTJ": ("R OTJ",), "L.TempP": ("L TempP",), "R.TempP": ("R TempP",)}
def overlap(g, how, which):
    on = g["sig"] if which == "clusters" else (g["t"] > g["u"])
    r = {k: int(sum((rois[how][q] & on).sum() for q in v)) for k, v in WHITE.items()}; r["R.IFG"] = int((rois[how]["R IFG"] & on).sum())
    return r
rows = []
for who, subjects in (("13", tso.UNIQUE), ("14 as deposited", tso.SUBJECTS)):
    for k in READINGS:
        g = tso.group(contrast(subjects, k))
        for which in ("clusters", "p < .005"):
            for how in METHODS:
                o = overlap(g, how, which); rows.append({"n": who, "normalization": k, "study map": which, "downsampling": how, **o, "of nine": sum(o[w] > 0 for w in WHITE)})
print("Voxels (3 mm) above threshold in both maps:"); print(pd.DataFrame(rows).to_string(index=False))
""", "claim:fig2-map-overlap")
md("@@R_f2")
md(r"""
## ROI analysis

### Claim fig3-social-higher-all-rois

> In all 11 NeuroSynth ROIs, social images elicited higher activation than non-social images.

Every combination is run: two normalizations, three forms of downsampling, and the first eigenvariate over the
images of both conditions together (`joint`) or over each condition's images (`separate`). The mean over the
ROI is a variant.
""")
cd(r"""
def roi_values(subjects, reading, how, strict=True):
    con = tso.condition_images(results, subjects, reading, strict); ok = np.isfinite(con).all((0, 1)); n = len(con); out = []
    for name in tso.TABLE1:
        w = rois[how][name] & ok; Y = con[:, :, w]; e = tso.eigenvariate(np.concatenate([Y[:, 0], Y[:, 1]]))
        for kind, (a, b) in {"joint": (e[:n], e[n:]), "separate": (tso.eigenvariate(Y[:, 0]), tso.eigenvariate(Y[:, 1])), "mean": (Y[:, 0].mean(1), Y[:, 1].mean(1))}.items():
            out.append(dict(normalization=reading, downsampling=how, value=kind, region=name, voxels=int(w.sum()), of=int(rois[how][name].sum()), social=a.mean(), nonsocial=b.mean(),
                            difference=(a - b).mean(), t=stats.ttest_rel(a, b).statistic, higher=int((a > b).sum()), BF=tso.anova_bf(a, b)))
    return out
roi = pd.DataFrame([r for k in READINGS for how in METHODS for r in roi_values(tso.UNIQUE, k, how)])
combos = roi[roi.value != "mean"]
key = ["normalization", "downsampling", "value"]
print("ROIs with a higher mean for social, of 11, under each combination:"); print(roi.assign(up=roi.difference > 0).groupby(key).up.sum().unstack().to_string())
main = roi[(roi.normalization == "spm") & (roi.downsampling == METHODS[0]) & (roi.value == "joint")].set_index("region")
print("\nAdopted reading (SPM style, nearest with ties down, joint eigenvariate):"); print(main[["voxels", "of", "social", "nonsocial", "difference", "t", "higher", "BF"]].round(3).to_string())
print("`higher`: participants (of 13) with a larger value for social; `voxels` of `of`: ROI voxels inside the analysis mask")
""", "claim:fig3-social-higher-all-rois")
md("@@R_f3a")
md(r"""
### Claim fig3-bf-nine-of-eleven

> Bayesian evidence favoured a Social effect in 9 of the 11 NeuroSynth ROIs, and was substantial or stronger (Bayes
> factor > 3) in all 9, namely dmPFC, vmPFC, PCC, right fusiform gyrus, bilateral occipito-temporal junction, right
> temporal pole and bilateral amygdala.
""")
cd(r"""
NINE = ["dmPFC", "vmPFC", "PCC", "R Fusi", "L OTJ", "R OTJ", "R TempP", "L Amyg", "R Amyg"]
def table_bf(d): return d.pivot_table(index=key, columns="region", values="BF")[NINE + ["R IFG", "L TempP"]]
bf = table_bf(roi); up = roi.pivot_table(index=key, columns="region", values="difference")[NINE] > 0
print("Bayes factors, every combination (the mean is a variant):"); print(bf.map(lambda v: f"{v:.3g}").to_string())
s = pd.DataFrame({"above 3": ((bf[NINE] > 3) & up).sum(axis=1), "above 1": ((bf[NINE] > 1) & up).sum(axis=1)}); print("\nOf the nine named ROIs, with social higher:"); print(s.to_string())
v14 = pd.DataFrame([r for k in READINGS for r in roi_values(tso.SUBJECTS, k, METHODS[0])]); lo = pd.DataFrame([r for k in READINGS for r in roi_values(tso.UNIQUE, k, METHODS[0], False)])
for name, d in (("14 as deposited", v14), ("lower mask threshold (0.2)", lo)):
    b14 = table_bf(d); print(f"\nVariant, {name}:"); print(b14.map(lambda v: f"{v:.3g}").to_string()); print("above 3:", (b14[NINE] > 3).sum(axis=1).tolist(), "; above 1:", (b14[NINE] > 1).sum(axis=1).tolist())
""", "claim:fig3-bf-nine-of-eleven")
md("@@R_f3b")
md(r"""
### Claim fig3-no-credible-effect-ifg-ltp

> The right inferior frontal gyrus and the left temporal pole did not show a credible social effect in the
> independent data.
""")
cd(r"""
two = roi[roi.region.isin(["R IFG", "L TempP"])]
print(two[key + ["region", "voxels", "of", "difference", "t", "BF"]].sort_values(["region"] + key).round(3).to_string(index=False))
c = two[two.value != "mean"].pivot_table(index=key, columns="region", values="BF") <= 1
print("\nCombinations with a Bayes factor of 1 or lower:", c.sum().to_dict(), "of", len(c)); print("Paper: R IFG 0.61, L TempP 0.91")
for name, d in (("14 as deposited", v14), ("lower mask threshold (0.2)", lo)):
    print("Variant,", name, ":", d[d.region.isin(["R IFG", "L TempP"]) & (d.value != "mean")].groupby("region").BF.agg(["min", "max"]).round(2).to_dict("index"))
""", "claim:fig3-no-credible-effect-ifg-ltp")
md("@@R_f3c")
md(r"""
### Claim fig3-bayes-factor-values

> The Bayes factors for a Social effect are 7.38 in dmPFC, 3.02 in vmPFC, 0.61 in right IFG, 387.32 in PCC, 27.19 in
> right fusiform gyrus, 583402.3 in left and 185.87 in right occipito-temporal junction, 0.91 in left and 3.22 in
> right temporal pole, and 4.95 in left and 3.59 in right amygdala.
""")
cd(r"""
PAPER = {"dmPFC": 7.38, "vmPFC": 3.02, "R IFG": 0.61, "PCC": 387.32, "R Fusi": 27.19, "L OTJ": 583402.3, "R OTJ": 185.87, "L TempP": 0.91, "R TempP": 3.22, "L Amyg": 4.95, "R Amyg": 3.59}
BAND = {**{k: (3, 10) for k in ("dmPFC", "vmPFC", "R TempP", "L Amyg", "R Amyg")}, "R IFG": (0, 1), "L TempP": (0, 1), "R Fusi": (10, 30), "PCC": (100, np.inf), "L OTJ": (100, np.inf), "R OTJ": (100, np.inf)}
order = list(PAPER); p = pd.Series(PAPER); lo_, hi_ = pd.DataFrame(BAND).loc[0], pd.DataFrame(BAND).loc[1]
b = bf[order]; res = pd.DataFrame({"within 10%": (abs(b - p) <= .1 * p).sum(axis=1), "in the paper's band": ((b > lo_) & (b <= hi_)).sum(axis=1), "r of log BF with the paper": [np.corrcoef(np.log(r), np.log(p))[0, 1] for r in b.to_numpy()]})
print("Of 11 ROIs, per combination:"); print(res.round(3).to_string())
adopted = b.loc[("spm", METHODS[0], "joint")]
print("\nAdopted reading:"); print(pd.DataFrame({"here": adopted, "paper": p, "ratio": adopted / p, "in band": (adopted > lo_) & (adopted <= hi_), "lowest": b.drop("mean", level="value").min(), "highest": b.drop("mean", level="value").max()}).round(3).to_string())
fig, ax = plt.subplots(figsize=(7.5, 4)); y = np.arange(11)[::-1]; r = b.drop("mean", level="value")
ax.hlines(y, r.min(), r.max(), color=BLUE, lw=2, alpha=.45, label="Here, range over 12 combinations"); ax.plot(adopted, y, "o", color=BLUE, ms=8, mec="white", label="Here, adopted reading"); ax.plot(p, y, "D", color=ORANGE, ms=7, mec="white", label="Paper, Figure 3")
for v, t in ((1, "1"), (3, "3")): ax.axvline(v, color=MUTED, lw=.8, ls="--" if v == 3 else "-")
ax.set_xscale("log"); ax.set_yticks(y, order); ax.set_xlabel("Bayes factor for a Social effect (log scale; lines at 1 and 3)"); ax.legend(frameon=False, loc="lower right", fontsize=8); plt.tight_layout(); plt.show()
print(f"Plotted range: {min(r.min().min(), p.min()):.2f} to {max(r.max().max(), p.max()):.3g}")
""", "claim:fig3-bayes-factor-values")
md("@@R_f3d")
md("@@SUMMARY")
cd(r"""
print(f"Whole notebook: {(time.time() - started) / 60:.1f} min")
""")
E
printf 'matplotlib\nnibabel\nnumpy\npandas\nrequests\nscipy\n' > entries/tso-2018/requirements.in
cat > entries/tso-2018/entry.yaml <<'E'
schema_version: 1
name: tso-2018
type: reproduction
title: Social and non-social pictures in the social brain (Tso et al. 2018)
description: Tests the findings of Tso, Rutherford, Fang, Angstadt and Taylor (2018) on OpenNeuro
  ds001339, fMRI of people judging social and non-social pictures. It rebuilds the NeuroSynth map of the
  term "social" from the database release the paper used, maps the social minus non-social contrast from
  the raw functional images, and compares the two by overlap and by Bayes factors in 11 regions. The
  picture ratings and appraisal times are not in the dataset.
license: Apache-2.0
notebooks:
- path: reproduce_tso_2018.ipynb
  title: Reproducing Tso et al. (2018) from OpenNeuro ds001339
  runtime_minutes: 8
helpers:
- prep.py
- tso.py
related:
- id: openneuro:ds001339/00003
  relation: uses_data
- id: doi:10.1371/journal.pone.0196503
  relation: reproduces
E
python $TMPDIR/build.py && python tools/entry.py lock entries/tso-2018 && time python tools/entry.py run entries/tso-2018; date -u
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
[... 80 more lines not kept]
````

**Agent**

Only the last analysis cell failed, on a column order mismatch. I'll fix it and make a cached development runner so each iteration takes about a minute instead of rerunning the whole notebook.

**Agent calls Bash**

```bash
cd $TMPDIR; python - <<'E'
import os
p=os.environ["TMPDIR"]+"/cells.py"; s=open(p).read()
s=s.replace("lo_, hi_ = pd.DataFrame(BAND).loc[0], pd.DataFrame(BAND).loc[1]","lo_, hi_ = (pd.DataFrame(BAND)[order].loc[i] for i in (0, 1))")
s=s.replace("#2a78d6","#257de0").replace("#eb6834","#f47230")
open(p,"w").write(s)
E
cat > devrun.py <<'E'
# executes the notebook's code cells with downloads, NeuroSynth maps and subject results cached under TMPDIR
import os,sys,pickle,hashlib,traceback
for v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS"): os.environ[v]="1"
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt, nbformat
D=os.environ["TMPDIR"]; os.chdir("entries/tso-2018"); sys.path.insert(0,"."); import tso
os.makedirs(D+"/cache",exist_ok=True)
def disk(fn,name):
    def g(*a,**k):
        p=f"{D}/cache/{name}-{hashlib.md5(repr((a,k)).encode()).hexdigest()}"
        if os.path.exists(p): return pickle.load(open(p,"rb"))
        r=fn(*a,**k); pickle.dump(r,open(p+f".{os.getpid()}","wb")); os.replace(p+f".{os.getpid()}",p); return r
    return g
tso.fetch=disk(tso.fetch,"f"); tso.neurosynth=disk(tso.neurosynth,"ns"); tso.snapshot=disk(tso.snapshot,"s")
raw=tso.subject
def subj(files,s,runs,T,AT):
    p=f"{D}/cache/subject{s}"
    if os.path.exists(p): return pickle.load(open(p,"rb"))
    r=raw(files,s,runs,T,AT); pickle.dump(r,open(p,"wb")); return r
tso.subject=subj
k=[0]
def show(): plt.savefig(f"{D}/img/fig{k[0]}.png",dpi=70,bbox_inches="tight"); k[0]+=1; plt.close("all")
plt.show=show
G={"__name__":"nb"}; import types; m=types.ModuleType("nb"); sys.modules["nb"]=m; G=m.__dict__; G["__name__"]="nb"
for i,c in enumerate(nbformat.read("reproduce_tso_2018.ipynb",4).cells):
    if c.cell_type!="code": continue
    print(f"\n######## cell {i} {c.metadata.get('tags')}",flush=True)
    try: exec(compile(c.source,f"cell{i}","exec"),G)
    except Exception: traceback.print_exc()
E
cd - >/dev/null; python $TMPDIR/build.py; time $TMPDIR/v/bin/python $TMPDIR/devrun.py > $TMPDIR/dev.txt 2>&1; cat $TMPDIR/dev.txt | head -c 28000
```

**Agent calls Bash**

```bash
tail -c +28001 $TMPDIR/dev.txt | head -c 29000; date -u
```

```
real	7m17.028s
user	18m17.755s
sys	0m39.328s

######## cell 1 None
ds001339 snapshot 00003 (10.18112/openneuro.ds001339.v00003): 172 files

######## cell 3 ['sanity']
Files outside the subject folders: ['CHANGES', 'dataset_description.json', '.gitattributes', 'task-iaps_bold.json', '.datalad/.gitattributes', '.datalad/config']
CHANGES: 3.0.0	2018-05-29 |  | 	- Updated event files to include IAPS image numbers, copied qform to sform.  |  | 2.0.0	2018-04-24 |  | 	- Added paper citation |  | 1.0.0	2018-04-24 |  | 	- Added slice order info |  | undefined
task-iaps_bold.json: { "RepetitionTime": 2, "TaskName": "iaps", "SliceTimeComputationMethod": "sequential ascending" }
Kinds of file per subject: ['sub-XX_T1w.nii', 'sub-XX_acq-highres_T1w.nii', 'sub-XX_task-iaps_run-X_bold.nii', 'sub-XX_task-iaps_run-X_events.tsv']
Functional runs per subject: {'sub-01': 5, 'sub-02': 5, 'sub-03': 5, 'sub-04': 3, 'sub-05': 5, 'sub-06': 5, 'sub-07': 5, 'sub-08': 5, 'sub-09': 5, 'sub-10': 5, 'sub-11': 5, 'sub-12': 5, 'sub-13': 5, 'sub-14': 5}

Columns of every events file: [('onset', 'duration', 'Run', 'Trial', 'image')]
Images per folder and subject (min to max), distinct pictures over subjects:
        condition  min  max  pictures
folder                               
Blank       blank   96  120         4
NSAV    nonsocial   16   20        20
[... 327 more lines not kept]
```

```
eposited        affine  clusters   nearest, ties up   138  151      34       0       0    168    141        0        0      0        5
14 as deposited        affine  clusters             linear   116  109      29       0       0    121    112        0        0      0        5
14 as deposited        affine  p < .005 nearest, ties down   150  149      39      12      14    138    149        3        4      0        9
14 as deposited        affine  p < .005   nearest, ties up   147  151      34      13      16    168    141        7        4      0        9
14 as deposited        affine  p < .005             linear   123  109      29      10      13    121    112        1        1      0        9

######## cell 36 ['claim:fig3-social-higher-all-rois']
ROIs with a higher mean for social, of 11, under each combination:
value                             joint  mean  separate
normalization downsampling                             
affine        linear                 11    11        11
              nearest, ties down     11    11        11
              nearest, ties up       11    11        11
spm           linear                 11    11        11
              nearest, ties down     11    11        11
              nearest, ties up       11    11        11

Adopted reading (SPM style, nearest with ties down, joint eigenvariate):
         voxels   of  social  nonsocial  difference      t  higher        BF
region                                                                      
[... 165 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/t1b.py <<'E'
import os,sys,pickle,io,re,zipfile,requests; sys.path.insert(0,"entries/tso-2018"); import tso,numpy as np,pandas as pd,itertools,glob
from scipy import ndimage as ndi
z=np.load(os.environ["TMPDIR"]+"/ns6_1.npz"); Z,A=z["Z"],z["A"]
L,n=ndi.label(Z>0,np.ones((3,3,3))); sz=np.bincount(L.ravel()); 
def rep(V,conn,tag):
    l,k=ndi.label(V.reshape(tso.SHAPE)>0,ndi.generate_binary_structure(3,conn)); s=np.bincount(l.ravel()); out=[]
    for nm,(p,m,c) in tso.TABLE1.items():
        b=min((i for i in range(1,k+1) if s[i]>=15),key=lambda i:np.linalg.norm(tso.GRID_MM[:,l.ravel()==i].mean(1)-c)+0*s[i]); w=l.ravel()==b; g=tso.GRID_MM[:,w]; v=V[w]
        out.append((nm,s[b],m,round(v.max(),2),p,(g*v).sum(1).round(1)/1 if 0 else ((g*v).sum(1)/v.sum()).round(1).tolist(),c))
    ok=sum(abs(o[1]-o[2])<=.1*o[2] and abs(o[3]-o[4])<=.1*o[4] for o in out); ex=sum(o[1]==o[2] for o in out); print(tag,conn,"ok",ok,"exact sizes",ex); return out
big=np.isin(L,np.flatnonzero(sz>=100)[1:])
for how in ("nearest, ties down","nearest, ties up"):
    V=tso.downsample(Z,A,how)
    for c in (1,2,3):
        o=rep(V,c,how); 
        if how.endswith("down"): print(*o,sep="\n")
xml=zipfile.ZipFile("paper/10.1371-journal.pone.0196503.supp-pone.0196503.s001.docx").read("word/document.xml").decode()
num=[c for c in (re.sub("<[^>]+>","",c).strip() for c in re.findall(r"<w:tc>.*?</w:tc>",xml,re.S)) if re.fullmatch(r"\d{4}",c)]; print(len(num)); s=set(num[0::6])
E=pd.concat(pd.read_pickle(os.environ["TMPDIR"]+"/ev.pkl").values()); e={i.split("\\")[1][:-4] for i in E.image if i.startswith("SAV")}; print("events not S1",e-s,"S1 not events",s-e, "elsewhere in S1", [(q,[i for i in range(6) if q in num[i::6]]) for q in e-s])
print(E[E.image.str.contains("|".join(e-s))].image.value_counts())
E
$TMPDIR/v/bin/python $TMPDIR/t1b.py
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/patch.py <<'E'
import os
p=os.environ["TMPDIR"]+"/cells.py"; s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)>=1,a[:60]; s=s.replace(a,b)
r('''METHODS = ("nearest, ties down", "nearest, ties up", "linear")
''','''METHODS = ("nearest, ties down, reclustered", "nearest, ties down", "nearest, ties up", "linear")
''')
r('''    rois[how], rows = {}, []
    for i in large:
        v = tso.downsample(np.where(lab26 == i, ns["z"], 0), ns["affine"], how)
        v = np.where(v >= floor - 1e-9, v, 0); k = v > 0
''','''    rois[how], rows = {}, []
    if how.endswith("reclustered"):                      # clusters formed again on the 3 mm map, 6 neighbours
        whole = tso.downsample(np.where(ns["z"] > 0, ns["z"], 0), ns["affine"], "nearest, ties down")
        lab3, _ = ndi.label(whole.reshape(tso.SHAPE) > 0); lab3 = lab3.ravel()
    for i in large:
        v = tso.downsample(np.where(lab26 == i, ns["z"], 0), ns["affine"], how.replace(", reclustered", ""))
        v = np.where(v >= floor - 1e-9, v, 0); k = v > 0
        if how.endswith("reclustered"):                  # the 3 mm cluster that holds most of the 2 mm cluster
            k = lab3 == np.bincount(lab3[k]).argmax(); v = np.where(k, whole, 0)
''')
r('''centres {int(t.ok_centre.sum())}; "''','''centres {int(t.ok_centre.sum())}; sizes equal to the paper's {int((t.voxels == t.paper_voxels).sum())}; "''')
r('''taking the lower or the higher voxel index. Both are run, with linear interpolation of the z map with its
threshold kept.''','''taking the lower or the higher voxel index. Both are run, with linear interpolation of the z map with its
threshold kept. The paper also does not say whether the sizes are those of the 2 mm clusters carried to 3 mm, or
of clusters formed again on the 3 mm map. The second is run for the nearest neighbour form that fits Table 1
better, with voxels joined by their faces (6 neighbours).''')
r('''print(pd.DataFrame({c: pics.map(lambda p: len(p & v)) for c, v in s1.items()}).to_string())
''','''print(pd.DataFrame({c: pics.map(lambda p: len(p & v)) for c, v in s1.items()}).to_string())
shown = set().union(*pics); listed = set().union(*s1.values())
print("Shown but not in S1 Table:", {p: pics.index[[p in q for q in pics]].tolist() for p in shown - listed}, "; in S1 Table but not shown:", {p: [c for c, v in s1.items() if p in v] for p in listed - shown})
''')
r('''Each folder is one column of S1 Table: AV''','''Each folder is one column of S1 Table, but for one picture: the events files have 3030 where the table has 3053. AV''')
r("two normalizations, three forms of downsampling","two normalizations, four forms of the ROI masks")
r("Adopted reading (SPM style, nearest with ties down, joint eigenvariate)","Adopted reading (SPM style, the masks that match Table 1, joint eigenvariate)")
r("range over 12 combinations","range over 16 combinations")
open(p,"w").write(s)
E
python $TMPDIR/patch.py; python $TMPDIR/build.py; time $TMPDIR/v/bin/python $TMPDIR/devrun.py > $TMPDIR/dev.txt 2>&1; python - <<'E'
import os,re
t=open(os.environ["TMPDIR"]+"/dev.txt").read(); c=re.split(r"\n#{8} ",t)
print("Traceback" in t)
for x in c:
    if x.startswith(("cell 5 ","cell 7 ","cell 33","cell 36","cell 39","cell 42","cell 45","cell 48")): print(x[:9000])
    if x.startswith("cell 23"): print(x[:2700])
E
```

```
real	0m35.375s
user	0m31.420s
sys	0m5.813s
False
cell 5 ['sanity', 'finding-condition-codes']
Pictures shared by each folder of the events files and each column of S1 Table:
        social negative  social neutral  social positive  non-social negative  non-social neutral  non-social positive
folder                                                                                                                
NSAV                  0               0                0                   20                   0                    0
NSNA                  0               0                0                    0                  20                    0
NSPS                  0               0                0                    0                   0                   20
SAV                  19               0                0                    0                   0                    0
SNA                   0              20                0                    0                   0                    0
SPS                   0               0               20                    0                   0                    0
Shown but not in S1 Table: {'3030': ['SAV']} ; in S1 Table but not shown: {'3053': ['social negative']}

cell 7 ['finding-duplicate-subject', 'sanity']
snapshot 00001: {'anat/*_T1w.nii': 'identical voxels', 'anat/*_acq-highres_T1w.nii': 'identical voxels', 'func/*_task-iaps_run-01_bold.nii': 'identical voxels', 'func/*_task-iaps_run-02_bold.nii': 'identical voxels', 'func/*_task-iaps_run-03_bold.nii': 'identical voxels', 'func/*_task-iaps_run-04_bold.nii': 'absent for sub-04', 'func/*_task-iaps_run-05_bold.nii': 'absent for sub-04'}
snapshot 00002: {'anat/*_T1w.nii': 'identical voxels', 'anat/*_acq-highres_T1w.nii': 'identical voxels', 'func/*_task-iaps_run-01_bold.nii': 'identical voxels', 'func/*_task-iaps_run-02_bold.nii': 'identical voxels', 'func/*_task-iaps_run-03_bold.nii': 'identical voxels', 'func/*_task-iaps_run-04_bold.nii': 'absent for sub-04', 'func
[... 272 more lines not kept]
```

**Agent**

All the numbers are settled. I'll check the figures before writing the conclusions.

**Agent calls Bash**

```bash
cd $TMPDIR; ls img/fig*; v/bin/python -c "
from PIL import Image
I=[Image.open(f'img/fig{i}.png').convert('RGB') for i in range(3)]
w=max(i.width for i in I);o=Image.new('RGB',(w,sum(i.height for i in I)),'white');y=0
for i in I: o.paste(i,(0,y)); y+=i.height
o.save('img/all.png')"
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/all.png"
}
```

```
img/fig0.png
img/fig1.png
img/fig2.png
Shell cwd was reset to
```

Result: no output.

**Agent**

The figures are fine. Writing the conclusions, summary, README and attempt record now.

**Agent calls Bash**

```bash
cat > $TMPDIR/results.py <<'E'
R={}
R["@@R_ns"]=r"""
**Result: reproduced.** Release 0.6 of the database has 1,000 studies with the term, as the paper states. With
clusters joined over 26 neighbours the map has 135 clusters, 11 of them of at least 100 voxels, the paper's
two numbers exactly, and 108 of the 135 have fewer than 10 voxels. The 11 large clusters are the 11 regions of
Table 1. With 6 or 18 neighbours the map has 308 or 158 clusters, also with 11 large ones. The other releases
do not give the paper's counts (122 and 171 clusters).
"""
R["@@R_t1"]=r"""
**Result: reproduced, on an assumption about the downsampling.** When the thresholded map is taken to the 3 mm
grid by nearest neighbour (lower voxel index at ties) and clusters are formed again there by shared faces, all
11 cluster sizes equal the paper's, all 11 peaks are within 0.015 and all centres of mass, weighted by z, agree. The paper does not
describe this step. The criterion adopts the reading closest to the sizes of Table 1, and this one has no size
error. The other readings do worse: the 2 mm clusters carried to 3 mm have 8 of 11 clusters within tolerance
with ties down and 5 with ties up, and linear interpolation has none. The masks of the first reading are therefore
used below as the paper's ROIs, with the others beside them.
"""
R["@@R_t2"]=r"""
**Result: partially reproduced, on an assumption about the normalization.** With the SPM8 style normalization 5
of the 9 regions are found: medial prefrontal cortex (ventral and dorsal), posterior cingulate cortex, right and
left occipito-temporal junction, and right fusiform gyrus. With the affine normalization 4 are found (not the
right fusiform), which alone would be "not reproduced". Reading (a) is adopted because the ten peaks of Table 2
lie on SPM's default 3 mm grid and none on FSL's (printed under table1-neurosynth-values), which fits images
written by SPM's normalization. Three of the
missing regions have weaker effects near their peaks in reading (a): right superior parietal (z 4.19, 49 voxels,
FDR p = .071) and left superior/middle frontal (z 4.10, 39 voxels, p = .123) do not pass the cluster threshold,
and the right amygdala reaches z 2.77 within 6 mm. At the left amygdala peak of the paper the largest z is 2.23; a cluster at
-24, -7, -14 (z 3.93) has FDR p = .071. With the 14 participants as deposited, one of them counted twice, the
right superior parietal cluster is also found (6 of 9). A significant cluster not in the nine regions lies at
-51, -16, -14 (87 voxels), and there are 3 significant clusters for non-social over social.
"""
R["@@R_t2v"]=r"""
**Result: not reproduced.** 2 of the 17 values are within 10% with the SPM8 style normalization and 4 of 17 with
the affine one, against the 9 needed for a partial reproduction. The clusters are smaller than the paper's in
both occipito-temporal junctions and the posterior cingulate (706, 445 and 528 voxels against 1006, 695 and 704)
and their order is partly the same: these three are the largest here too. Peaks of the regions found are
between 4.69 and 5.57 in reading (a), against 3.75 to 5.14 in the paper. The right fusiform is part of the right
occipito-temporal cluster here. Four of the nine regions have no significant cluster in reading (a) and so no value.
"""
R["@@R_f2"]=r"""
**Result: partially reproduced, on an assumption about the normalization and the threshold.** With the clusters of the
SPM8 style map, 6 of the 9 regions overlap the NeuroSynth map (medial prefrontal, posterior cingulate, right
fusiform, both occipito-temporal junctions, and left temporal pole with 4 voxels) and the right inferior frontal
gyrus has no overlap. Both amygdalae and the right temporal pole have none. With all voxels at p < .005, all nine
regions overlap and the right inferior frontal gyrus still does not, under every normalization and mask, which
alone would be "reproduced". With the clusters of the affine map 4 of 9 overlap, which alone would be "not
reproduced". The cluster reading is adopted because the legend of Figure 2 speaks of regions significant in both,
and the SPM8 style normalization for the reason given above.
"""
R["@@R_f3a"]=r"""
**Result: reproduced.** In all 11 ROIs the mean value is higher for social than for non-social images, under every
combination of normalization, ROI mask and eigenvariate, and for the plain ROI mean. In the adopted reading the
difference is smallest in the right inferior frontal gyrus (0.059, 8 of 13 participants) and largest in the
posterior cingulate (0.530, 13 of 13). Part of some ROIs lies outside the analysis mask, where the functional signal is
lost: 51 of 103 voxels remain in the right amygdala and 95 of 195 in the left temporal pole.
"""
R["@@R_f3b"]=r"""
**Result: partially reproduced.** The Bayes factor is above 3, with social higher, in 7 of the 9 named ROIs under every
combination: dmPFC, vmPFC, PCC, right fusiform, both occipito-temporal junctions and left amygdala. It is not
above 3 in the right temporal pole (1.75 in the adopted reading, 1.19 to 1.84 over the combinations) or the right
amygdala (1.58, and 0.38 to 2.35). It is above 1 in all nine with the SPM8 style normalization and in eight with
the affine one. The 14 participants as deposited, and a lower mask threshold, also give 7 of 9.
"""
R["@@R_f3c"]=r"""
**Result: partially reproduced, on an assumption about the normalization and the masks.** The right inferior frontal
gyrus shows no credible effect: its Bayes factor is 0.54 in the adopted reading and at most 0.74 in all 16
combinations (paper 0.61). The left temporal pole has 1.79 in the adopted reading (paper 0.91), above the
threshold of 1 but in the weakest band, with a difference of 0.134. It is above 1 in 14 of 16 combinations; the two at or below 1
(0.86 and 0.78, affine normalization with linear interpolation) would alone give "reproduced". That
interpolation does not give the paper's masks, so it is not adopted.
"""
R["@@R_f3d"]=r"""
**Result: not reproduced.** At most 2 of the 11 values are within 10% of the paper's in any combination, and at most 7
are in the paper's band of evidence, where all 11 are needed for a partial reproduction. In the adopted reading 5
are in the band (dmPFC, right IFG, PCC, both occipito-temporal junctions). The order of the regions is much the same:
the correlation of the log Bayes factors with the paper's is 0.91 to 0.97 over the combinations, and the left
occipito-temporal junction has by far the largest value in each. With one eigenvariate per condition its value
rises to 1.7e+05, closer to the paper's 5.8e+05 than the 8.7e+03 of the joint one.
"""
R["@@SUMMARY"]=r"""
## Summary

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the
differences from the paper's method.

| Claim | Data | Outcome |
|---|---|---|
| fig1a-ratings-matched | dataset | blocked: data missing |
| fig1b-appraisal-time | dataset | blocked: data missing |
| neurosynth-eleven-clusters | elsewhere | reproduced |
| table1-neurosynth-values | elsewhere | reproduced (assumption: downsampling) |
| table2-social-regions | dataset | partially reproduced (assumption: normalization) |
| table2-cluster-values | dataset | not reproduced |
| fig2-map-overlap | with inputs | partially reproduced (assumption: normalization, threshold) |
| fig3-social-higher-all-rois | with inputs | reproduced |
| fig3-bf-nine-of-eleven | with inputs | partially reproduced |
| fig3-no-credible-effect-ifg-ltp | with inputs | partially reproduced (assumption: normalization, masks) |
| fig3-bayes-factor-values | with inputs | not reproduced |
| discussion-tpj-absent | with inputs | blocked: methods underspecified |

The TPJ claim is blocked because the paper gives no coordinates, atlas or mask for the TPJ and does not say how it
differs from its occipito-temporal clusters, so no test of it is defined.

**How the analysis differs from the paper's.** 13 participants, not 14, because the images of one are missing.
The steps of SPM8, SPM12 and FSL are written in Python after the published algorithms; the images are interpolated
once and not at each step. The paper does not name the normalization, so two were run. The functional images are
mirrored left to right against their headers. The NeuroSynth map is computed from the database, not downloaded.
Bayes factors are integrated numerically where the R package samples.

**What was found about the dataset.**

- The images of sub-04 are copies of sub-14's, in all three snapshots. One participant's images are missing.
- Left and right are reversed in the headers of the functional images, compared with the T1 images.
- The ratings, the appraisal times, and the participants' age and sex are not in the dataset.
- The folder codes in the events files are not described, and one picture (3030) differs from S1 Table (3053).
- The T1 images are skull-stripped and resampled, which is not stated.
- The dataset's own DOI field is not a valid DOI of the dataset.
"""
E
python - <<'E'
import os
D=os.environ["TMPDIR"]; p=D+"/cells.py"; s=open(p).read(); exec(open(D+"/results.py").read())
for k,v in R.items(): assert f'md("{k}")' in s,k; s=s.replace(f'md("{k}")','md(r"""'+v.replace('"""','')+'""")')
s=s.replace('''md(r"""
There are no ratings, no button''','''cd(r"""
import json
about = json.loads(tso.fetch(files["dataset_description.json"]["urls"][0]))
print("DatasetDOI in dataset_description.json:", about["DatasetDOI"]); print("Resolver answers:", tso.requests.get("https://doi.org/api/handles/" + about["DatasetDOI"], timeout=60).json().get("responseCode"), "(1 found, 100 not found)")
print("The DOI the paper gives, 10.5281/zenodo.1210217:", tso.requests.get("https://doi.org/api/handles/10.5281/zenodo.1210217", timeout=60).json().get("responseCode"))
""", "finding-dataset-doi")
md(r"""
There are no ratings, no button''')
open(p,"w").write(s)
E
curl -s https://doi.org/api/handles/10.52181/zenodod.1210217; echo; curl -s https://doi.org/api/handles/10.5281/zenodo.1210217 | head -c 200; echo
python $TMPDIR/build.py; python tools/entry.py check entries/tso-2018 | tail -8; grep -nE "—|rather|\*\*" entries/tso-2018/*.py; python -c "
import json;[print(l.strip()[:120]) for c in json.load(open('entries/tso-2018/reproduce_tso_2018.ipynb'))['cells'] if c['cell_type']=='markdown' for l in c['source'] if '—' in l or 'rather' in l or '**' in l]"; sed -n '/"findings"/,/^    }/p' schemas/attempt.schema.json | head -110; date -u
```

Result: the fetched text is not kept.

**Agent**

Removing the extra bold text and the doi.org dependency, then writing the record while the full clean run goes.

**Agent calls Bash**

```bash
python - <<'E'
import os,re
p=os.environ["TMPDIR"]+"/cells.py"; s=open(p).read()
s=re.sub(r"\*\*(Paper\.|Dataset\.|Outside inputs\.|Software\.|How the analysis differs from the paper's\.|What was found about the dataset\.)\*\*",r"\1",s)
i=s.index('print("DatasetDOI in'); j=s.index('""", "finding-dataset-doi")')
s=s[:i]+'''print("DatasetDOI in dataset_description.json:", about["DatasetDOI"])
print("DOI the paper gives for the dataset:    10.5281/zenodo.1210217")
print("DOI of this snapshot at OpenNeuro:     ", tso.DOI)
'''+s[j:]
open(p,"w").write(s)
E
python $TMPDIR/build.py
cat > $TMPDIR/rec.py <<'E'
import yaml
NB="reproduce_tso_2018.ipynb"
def o(claim,outcome,notes,dev=None,**k):
    d=dict(claim=claim,outcome=outcome)
    if outcome!="blocked": d.update(notebook=NB,output="claim:"+claim)
    d.update(k); d["notes"]=notes
    if dev: d["deviations"]=dev
    return d
N13="13 participants, where the paper has 14. The images deposited as sub-04 are copies of sub-14's, so sub-04 is left out. The 14 as deposited are a variant."
SOFT="SPM8, SPM12 and FSL cannot be pinned in the entry's environment. Their steps are written in Python after the published algorithms (prep.py, tso.py), with one interpolation in place of one per step."
NORM="Assumption on the normalization, which the paper does not name (\"spatially normalized to the MNI152 brain\", fMRI acquisition and processing, paragraph 2). Two were run, SPM8 style (affine and cosine warps) and FSL FLIRT style (affine). The first is adopted because all ten peaks of Table 2 lie on SPM's default 3 mm grid and none on FSL's."
FLIP="The functional images are mirrored left to right against their headers, as the T1 images require (second finding)."
SMALL="Standard choices for what the paper leaves out, by SPM12's defaults. The reference slice is the middle of the TR, the mask threshold 0.8 of the global mean, serial correlations a pooled AR(1) model, and cluster connectivity 18 neighbours. A mask threshold of 0.2 is a variant."
MASK="Assumption on the ROI masks. The paper does not say how the map was downsampled (Automated meta-analysis). The masks adopted are those that give the sizes of Table 1 exactly. Three other forms were run."
EIG="The paper does not say over which images \"the first eigenvector of beta estimates\" was taken (Statistical analyses, paragraph 4). Both readings of the criterion were run."
Q="Questions for the paper's authors. "
rec=dict(schema_version=3,id="tso-2018-01",
 datasets=[dict(archive="openneuro",id="ds001339",version="00003",doi="10.18112/openneuro.ds001339.v00003",relation="primary")],
 paper="doi:10.1371/journal.pone.0196503",date="2026-12-30",entry="tso-2018",
 provenance=dict(kind="agent",accountable=dict(name="CatalystNeuro"),agent=dict(harness="Claude Code",model="claude-opus-5-6",protocol="pilot-20"),
  runner=dict(platform="GitHub Actions",url="https://github.com/encorescience/encore-registry/actions/runs/52840438303")),
 inputs=[
  dict(what="The NeuroSynth database (study terms, foci), release 0.6 of July 2015, from which the map of the term \"social\" is computed; releases 0.5 and 0.7 for comparison",source="https://github.com/neurosynth/neurosynth-data at commit 209c33cd009d0b069398a802198b41b9c488b9b7"),
  dict(what="The method of the NeuroSynth meta-analysis code (analysis/meta.py) and its MNI152 2 mm brain template, also used for normalization",source="https://github.com/neurosynth/neurosynth at commit c1a1571b7caea957938547a5bfe6565bbcc6b741"),
  dict(what="S1 Table of the paper, the IAPS picture numbers per condition, used to check the condition of each picture",source="https://doi.org/10.1371/journal.pone.0196503.s001")],
 outcomes=[
 o("fig1a-ratings-matched","blocked","The valence and arousal ratings are not in the dataset. There is no participants file, no phenotype or beh file, and the events files have only onset, duration, Run, Trial and image. The paper names no other place for them.",blocked_by="data_missing"),
 o("fig1b-appraisal-time","blocked","The button presses and appraisal times are not in the dataset. The duration column is the time an image was on screen, about 5 s for every image, not the time to the press.",blocked_by="data_missing"),
 o("neurosynth-eleven-clusters","reproduced","Release 0.6 has 1,000 of 11,406 studies with the term, the paper's number. With 26 neighbours the map has 135 clusters, 11 of at least 100 voxels, and all 11 regions of Table 1 are present; 108 clusters have fewer than 10 voxels. With 6 or 18 neighbours there are 308 or 158 clusters, 11 of them large. Releases 0.5 and 0.7 (906 and 1,302 studies) give 122 and 171 clusters.",
   ["The website that served the map is offline (503 on 2026-12-30). The map is computed from the database with the method and defaults of the NeuroSynth code, not downloaded.","The database release is not given in the paper. It was identified by the 1,000 studies the paper reports (Automated meta-analysis)."],measured=[135,11]),
 o("table1-neurosynth-values","reproduced","In the adopted reading all 11 sizes equal the paper's, all peaks are within 0.015 and the centres of mass weighted by z agree. The 2 mm clusters carried to 3 mm have 8 of 11 clusters within tolerance (nearest neighbour, ties to the lower index; partial) or 5 (ties to the higher; not reproduced), and linear interpolation has 0 (not reproduced). "+Q+"How was the map downsampled, and were the clusters formed again at 3 mm?",
   ["Assumption on the downsampling. The paper says only that the results \"were downsampled from a voxel size of 2 x 2 x 2 mm3 to 3 x 3 x 3 mm3\" (Automated meta-analysis). Adopted is nearest neighbour onto SPM's default 3 mm grid, ties to the lower voxel index, with clusters formed again by shared faces, because the criterion prefers the reading closest to the sizes of Table 1 and this one has no error. The reading was found by comparing variants with Table 1."],
   assumed=True,measured="M1"),
 o("table2-social-regions","partially_reproduced","SPM8 style normalization, 5 of 9 regions found (mPFC, PCC, R OTJ, L OTJ, R fusiform); affine, 4 of 9 (without R fusiform), which alone is not reproduced. In the adopted reading R superior parietal (z 4.19, 49 voxels) has FDR p .071, L superior/middle frontal (z 4.10, 39 voxels) p .123, R amygdala z 2.77 and L amygdala z 2.23 within 6 mm; a left cluster at -24, -7, -14 (z 3.93) has p .071. As deposited with 14, 6 of 9 and 4 of 9. A further significant cluster lies at -51, -16, -14, and 3 clusters are significant for non-social over social. The left cluster extends to the fusiform gyrus. "+Q+"Which normalization was used?",
   [NORM,N13,FLIP,SOFT,SMALL,"One run (sub-03, run 5, 3.16 degrees) is discarded by the paper's movement limit, measured against the 10th volume. The paper discarded 1 run of 1 subject."],assumed=True),
 o("table2-cluster-values","not_reproduced","2 of 17 values are within 10% with the SPM8 style normalization (peak z of both OTJ clusters) and 4 of 17 with the affine one. Sizes in the first are L OTJ 706, PCC 528, R OTJ 445 and mPFC 278 voxels, against 1006, 704, 695 and 210. The three largest clusters are the paper's three. R fusiform is part of the R OTJ cluster. Four regions have no significant cluster and so no value. As deposited with 14, 2 of 17 in both. The missing participant and the software differ from the paper's, and cluster sizes depend on both.",
   ["Normalization open in the paper; both were run and give the same outcome.",N13,FLIP,SOFT,SMALL]),
 o("fig2-map-overlap","partially_reproduced","Clusters of the SPM8 style map, 6 of 9 regions overlap (mPFC 140 voxels, PCC 137, R fusiform 18, L OTJ 111, R OTJ 168, L temporal pole 4), and R IFG has none. All voxels at p < .005 give 9 of 9 and none in R IFG under both normalizations, which alone is reproduced. Clusters of the affine map give 4 of 9, which alone is not reproduced. As deposited with 14, 7 of 9 and 5 of 9 with clusters. The form of the masks changes no count. "+Q+"Was the study's map in Figure 2 limited to significant clusters, or to voxels at p < .005?",
   ["Assumption on the threshold of the study's map. Significant clusters are used, since the legend of Figure 2 says \"Regions significant in both our data and the NeuroSynth results\".",NORM,N13,FLIP,SOFT],assumed=True),
 o("fig3-social-higher-all-rois","reproduced","All 11 ROIs have a higher mean for social in each of the 16 combinations (two normalizations, four forms of the masks, two eigenvariates), and for the plain ROI mean. In the adopted reading the difference is 0.059 (R IFG) to 0.530 (PCC). Part of some ROIs is outside the analysis mask; 51 of 103 voxels remain in R amygdala, 49 of 74 in L amygdala and 95 of 195 in L temporal pole.",
   [EIG,"Normalization and masks open in the paper; every combination gives the same outcome.",N13,FLIP,SOFT],measured=[11]),
 o("fig3-bf-nine-of-eleven","partially_reproduced","The Bayes factor is above 3, with social higher, in 7 of 9 ROIs in every combination. R temporal pole has 1.75 (1.19 to 1.84 over the combinations) and R amygdala 1.58 (0.38 to 2.35). All nine are above 1 with the SPM8 style normalization and eight with the affine one. As deposited with 14, also 7 above 3.",
   [EIG,"Normalization and masks open in the paper; every combination gives the same outcome.","Bayes factors are computed by numerical integration of the model of anovaBF (Rouder et al. 2012) with its default prior scales, not with the R package, so no seed is needed.",N13,FLIP,SOFT]),
 o("fig3-no-credible-effect-ifg-ltp","partially_reproduced","R IFG has 0.54 (at most 0.74 over 16 combinations; paper 0.61). L temporal pole has 1.79 (paper 0.91), above 1 in 14 of 16 combinations; affine normalization with linear interpolation gives 0.86 and 0.78, which alone is reproduced. The differences in beta are 0.059 and 0.134. 1.79 is in the paper's weakest band, so it is little evidence for an effect. "+Q+"Which normalization was used, and over which images was the eigenvector taken?",
   [NORM,MASK,EIG,"Bayes factors by numerical integration, not the R package.",N13,FLIP,SOFT],assumed=True),
 o("fig3-bayes-factor-values","not_reproduced","At most 2 of 11 values are within 10% and at most 7 in the paper's evidence band, over 16 combinations; in the adopted reading 0 and 5 (dmPFC, R IFG, PCC, both OTJ). The log values correlate with the paper's at 0.91 to 0.97. L OTJ is the largest in all; one eigenvariate per condition gives 1.7e+05, closer to the paper's 583402 than the joint one's 8.7e+03.",
   [EIG,"Normalization and masks open in the paper; every combination gives the same outcome.","Bayes factors by numerical integration, not the R package.",N13,FLIP,SOFT],measured="M2"),
 o("discussion-tpj-absent","blocked","The paper gives no coordinates, atlas or mask for the TPJ, and does not say how it is told apart from its occipito-temporal clusters, whose centres (52, -51, 13 and -53, -60, 19) lie where the TPJ is often placed. Any definition chosen here would be arbitrary and would decide the outcome, so no reading was run. "+Q+"Where is the TPJ, for this statement?",blocked_by="methods_underspecified")],
 findings=[
 dict(kind="identifier_missing",about="data",severity="critical",notebook=NB,output="finding-duplicate-subject",versions=["00001","00002","00003"],statement="The images of sub-04 are those of sub-14. Both T1 images and functional runs 1 to 3 have identical voxels, and in snapshot 00003 the files have the same checksums. The events files differ. sub-14 has five runs and sub-04 only these three, so the images are taken to be sub-14's, and one participant's images are missing. The dataset holds 13 distinct participants, not 14. An analysis of all 14 counts one twice. sub-04 has an events file for run 4 with no images, and an empty one for run 5 (in 00003)."),
 dict(kind="metadata_error",about="data",severity="critical",notebook=NB,output="finding-func-left-right-all",versions=["00001","00002","00003"],statement="Left and right are reversed in the headers of the functional images, compared with the T1 images. Both store the image in the same voxel order, but the functional header has a positive x axis and the T1 header a negative one. In all 13 distinct participants the functional image fits the T1 better when mirrored, and the T1 images have the asymmetry of the MNI152 brain, which supports their headers. An analysis that follows the headers exchanges the hemispheres. The origin is also a corner voxel, so the headers do not place the images relative to the T1. In 00001 and 00002 this was seen in the header of one run, whose qform is the same."),
 dict(kind="data_missing",about="data",severity="major",notebook=NB,output="finding-behaviour-missing",statement="The behaviour is not in the dataset. The paper reports valence and arousal ratings of every picture and the time to a button press; the files have neither. There is also no participants file (age, sex) and no README."),
 dict(kind="metadata_insufficient",about="data",severity="minor",notebook=NB,output="finding-condition-codes",statement="The condition codes in the image column of the events files (SAV, SNA, SPS, NSAV, NSNA, NSPS) are not described. S1 Table of the paper identifies them as social or non-social with negative, neutral or positive valence. One picture differs from the table. The events files show 3030 among the social negative pictures, where the table lists 3053."),
 dict(kind="metadata_insufficient",about="data",severity="minor",notebook=NB,output="finding-t1-processed",statement="The high resolution T1 images are skull-stripped and have 116 or more slices of 1.0 mm, where the paper reports 100 slices of 1.5 mm. The dataset does not say that they were processed or how."),
 dict(kind="metadata_error",about="data",severity="minor",notebook=NB,output="finding-dataset-doi",statement="DatasetDOI in dataset_description.json is 10.52181/zenodod.1210217, which doi.org does not know (checked outside the notebook on 2026-12-30). The paper gives 10.5281/zenodo.1210217."),
 dict(kind="methods_unavailable",about="paper",statement="Question for the authors. Which algorithm normalized the images to the MNI152 brain? The paper names SPM8 and FSL and not the method. The coordinates of Table 2 fit SPM's default grid. The choice decides table2-social-regions, fig2-map-overlap and, with the masks, fig3-no-credible-effect-ifg-ltp."),
 dict(kind="methods_unavailable",about="paper",statement="Question for the authors. How was the NeuroSynth map taken from 2 to 3 mm, and from which release? Release 0.6, nearest neighbour resampling and clusters formed again by shared faces give every size in Table 1 exactly. Can they confirm this?"),
 dict(kind="methods_unavailable",about="paper",statement="Question for the authors. Was the study's map in the conjunction of Figure 2 limited to clusters significant at FDR p < .05, or did it hold all voxels at p < .005? With all voxels every labelled region overlaps here; with clusters 6 of 9 do."),
 dict(kind="methods_unavailable",about="paper",statement="Question for the authors. Was the first eigenvector of the beta estimates taken over the images of both conditions together, or for each condition? The paper does not say. The outcomes here are the same, but the Bayes factor of the left occipito-temporal junction differs about twentyfold."),
 dict(kind="methods_unavailable",about="paper",statement="Question for the authors. Which region is meant by the TPJ that did not show up in either map (Discussion, paragraph 3)? No coordinates, atlas or mask are given, so the statement cannot be tested."),
 ])
import sys,json,os
m=json.load(open(os.environ["TMPDIR"]+"/m.json"))
for x in rec["outcomes"]:
    if x.get("measured") in ("M1","M2"): x["measured"]=m[x["measured"]]
class D(yaml.SafeDumper): pass
D.ignore_aliases=lambda *a:True
D.increase_indent=lambda self,flow=False,indentless=False:yaml.SafeDumper.increase_indent(self,flow,False) if False else super(D,self).increase_indent(flow,indentless)
yaml.dump(rec,open("attempts/tso-2018-01.yaml","w"),Dumper=D,sort_keys=False,width=110,allow_unicode=True)
E
cat > entries/tso-2018/README.md <<'E'
# Tso, Rutherford, Fang, Angstadt & Taylor (2018) from OpenNeuro ds001339

Tests the findings of [Tso et al. (2018)](https://doi.org/10.1371/journal.pone.0196503) on
[OpenNeuro ds001339](https://openneuro.org/datasets/ds001339/versions/00003), snapshot 00003, which holds fMRI
of people judging social and non-social pictures.

| Claim | Outcome |
|---|---|
| Ratings of social and non-social pictures do not differ | Blocked: data missing |
| Appraisal times do not differ | Blocked: data missing |
| NeuroSynth map of "social" has 135 clusters, 11 large | Reproduced |
| Peaks, sizes and centres of the 11 clusters (Table 1) | Reproduced, on an assumption |
| Nine regions more active for social pictures (Table 2) | Partially reproduced, on an assumption |
| Sizes and peaks of those clusters | Not reproduced |
| Overlap of the two maps (Figure 2) | Partially reproduced, on an assumption |
| Social above non-social in all 11 ROIs | Reproduced |
| Bayes factor above 3 in nine ROIs | Partially reproduced |
| No credible effect in right IFG and left temporal pole | Partially reproduced, on an assumption |
| Values of the 11 Bayes factors | Not reproduced |
| The TPJ is in neither map | Blocked: methods underspecified |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

Anyone using this dataset should know that the images of sub-04 are copies of sub-14's, and that left
and right are reversed in the headers of the functional images, compared with the T1 images.

Checks made: the design (blocks, pictures, durations) against the paper, the condition codes against S1
Table, the clock of the events against the task response in every run, movement against the paper's limit,
the orientation of the functional images in every participant, and copies of images between participants.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/tso-2018-01.yaml`](../../attempts/tso-2018-01.yaml).

- `reproduce_tso_2018.ipynb`: the analysis. It takes about eight minutes, most of it preprocessing.
- `prep.py`: slice timing, realignment, coregistration and normalization in numpy and scipy.
- `tso.py`: loading, first and second level models, cluster inference, the NeuroSynth map, ROI values and
  Bayes factors. Other notebooks on this dataset can import both.
E
cat >> $TMPDIR/devrun.py <<'E'
import json; T=G["tables"][G["METHODS"][0]]; ks=["dmPFC","vmPFC","R OTJ","L OTJ","PCC","R TempP","L TempP","R IFG","R Amyg","L Amyg","R Fusi"]
json.dump({"M1":[x for k in ks for x in (round(float(T.peak[k]),2),int(T.voxels[k]))],"M2":[round(float(G["adopted"][k]),2) for k in G["order"]]},open(D+"/m.json","w"))
E
(python tools/entry.py run entries/tso-2018 > $TMPDIR/run.txt 2>&1; tail -4 $TMPDIR/run.txt) &
($TMPDIR/v/bin/python $TMPDIR/devrun.py > $TMPDIR/dev2.txt 2>&1; python $TMPDIR/rec.py; cat $TMPDIR/m.json; python tools/entry.py check entries/tso-2018; grep -nE "—|[Rr]ather" attempts/tso-2018-01.yaml entries/tso-2018/*.md entries/tso-2018/*.ipynb) & wait; date -u
```

```
{"M1": [9.25, 494, 7.05, 193, 7.26, 288, 6.91, 177, 9.26, 165, 7.25, 209, 6.5, 195, 8.13, 107, 7.82, 103, 6.83, 74, 6.12, 69], "M2": [9.46, 12.61, 0.54, 287.05, 7.69, 8653.42, 540.5, 1.79, 1.75, 26.54, 1.58]}0 error(s)
Installed kernelspec registry-tso-2018 in executed/tso-2018/.venv/share/jupyter/kernels/registry-tso-2018
pass  reproduce_tso_2018.ipynb  (470 s)
Wed Dec 30 22:19:38 UTC 2026
```

**Agent**

The clean run passes (470 s) and the checks show 0 errors. I'll confirm the executed copy matches the numbers I wrote, then build the handover.

**Agent calls Bash**

```bash
python - <<'E'
import nbformat,os,re
n=nbformat.read("executed/tso-2018/reproduce_tso_2018.ipynb",4); dev=open(os.environ["TMPDIR"]+"/dev2.txt").read()
bad=0
for i,c in enumerate(n.cells):
    if c.cell_type!="code": continue
    t="".join(o.get("text","") for o in c.outputs if o.output_type=="stream"); 
    for o in c.outputs:
        if o.output_type=="error" or o.get("name")=="stderr": print(i,"ERR",str(o)[:300])
    for l in t.splitlines():
        if l.strip() and l not in dev and " min" not in l: bad+=1; print(i,l[:160])
print("lines differing from the development run:",bad)
E
python tools/entry.py handover entries/tso-2018; python tools/entry.py check entries/tso-2018; ls executed/tso-2018/handover; git status --short; date -u
```

```
3 ERR {'name': 'stderr', 'output_type': 'stream', 'text': '/tmp/claude-1001/ipykernel_65/2263743868.py:14: Pandas4Warning: Starting with pandas version 4.0 all arguments of min will be keyword-only.\n  print(pd.DataFrame({"condition": allev.groupby("folder").condition.first(), "min": n.min(1), "max": n.ma
3   print(pd.DataFrame({"condition": allev.groupby("folder").condition.first(), "min": n.min(1), "max": n.max(1), "pictures": allev.groupby("folder").picture.nuni
3 /tmp/claude-1001/ipykernel_65/2263743868.py:14: Pandas4Warning: Starting with pandas version 4.0 all arguments of max will be keyword-only.
3   print(pd.DataFrame({"condition": allev.groupby("folder").condition.first(), "min": n.min(1), "max": n.max(1), "pictures": allev.groupby("folder").picture.nuni
lines differing from the development run: 3
wrote executed/tso-2018/handover
0 error(s)
prep.py
reproduce_tso_2018.ipynb
tso-2018.yaml
tso.py
?? .bash_profile
?? .bashrc
?? .gitconfig
?? .idea
?? .mcp.json
?? .profile
?? .ripgreprc
?? .vscode
?? .zprofile
[... 5 more lines not kept]
```

**Agent**

The attempt on Tso et al. (2018) is recorded and handed over. The clean run passed in 470 s with 0 check errors, and nothing is committed. Of the 12 claims, 3 are reproduced, 4 partially reproduced, 2 not reproduced and 3 blocked.

## 1. Outcomes

| Claim | Outcome | Key numbers |
|---|---|---|
| fig1a-ratings-matched | blocked, `data_missing` | no ratings in the dataset |
| fig1b-appraisal-time | blocked, `data_missing` | no button presses or response times |
| neurosynth-eleven-clusters | reproduced | 135 clusters, 11 large; both exact |
| table1-neurosynth-values | reproduced (assumed) | all 11 sizes exact, peaks within 0.015 |
| table2-social-regions | partially reproduced (assumed) | 5 of 9 regions; 4 with affine normalization |
| table2-cluster-values | not reproduced | 2 of 17 values within 10%; 4 with affine |
| fig2-map-overlap | partially reproduced (assumed) | 6 of 9 regions overlap, none in right IFG |
| fig3-social-higher-all-rois | reproduced | 11 of 11 in every combination run |
| fig3-bf-nine-of-eleven | partially reproduced | 7 of 9 above 3 in every combination |
| fig3-no-credible-effect-ifg-ltp | partially reproduced (assumed) | right IFG 0.54, left temporal pole 1.79 |
| fig3-bayes-factor-values | not reproduced | 0 of 11 within 10% in the adopted reading, at most 2 in any; log values correlate at 0.91 to 0.97 |
| discussion-tpj-absent | blocked, `methods_underspecified` | the paper does not define the TPJ |

## 2. Dataset, assumptions and questions

**Dataset findings**
- **Critical:** sub-04's images are copies of sub-14's in all three snapshots. Only 13 distinct participants remain, so the main analysis uses 13.
- **Critical:** left and right are reversed in the functional headers relative to the T1 images, in all 13 participants. The analysis mirrors the functional images.
- **Major:** ratings, appraisal times, age and sex are missing, and there is no README.
- **Minor:**
  - The condition codes are not described, and picture 3030 is shown where S1 Table lists 3053.
  - The T1 images are skull-stripped and resampled without saying so.
  - The `DatasetDOI` field is malformed.

**Assumptions**
- **Normalization:** SPM8 style, because the Table 2 peaks lie on SPM's default 3 mm grid and not on FSL's.
- **NeuroSynth masks at 3 mm:** nearest-neighbour resampling, then clusters formed again. I found this reading by comparing variants with Table 1.
- **Figure 2:** significant clusters only, following its legend. Using all voxels at p < .005 would give "reproduced".

**Questions for the paper's authors** (all in the record)
- Which normalization was used?
- How was the NeuroSynth map downsampled, and from which database release?
- What threshold was used for the study's map in Figure 2?
- Over which images was the eigenvector taken?
- Where is the TPJ for the Discussion's statement?

I asked a reader no questions.

## 3. Protocol points

1. **Version to pin.** The protocol says to pin the version the paper cites (00001), but you specified 00003. I used 00003; the events files in 00001 do not give conditions.
2. **Paper's software unavailable.** The protocol does not say when a reimplementation is acceptable and when to block as `not_runnable`. I reimplemented the SPM and FSL steps in Python and recorded it as a deviation.
3. **Outside map offline.** neurosynth.org answered 503. I recomputed the map from NeuroSynth release 0.6 at a fixed commit, identified by its 1,000 "social" studies.
4. **Choosing a reading by its fit to the expected values.** The claims file allows this for Table 1, but the protocol does not discuss the circularity. I marked the outcome as assumed and showed every reading.
5. **Duplicated participant.** "Count each recording once" conflicts with matching the paper's 14. I used 13 and showed 14 as a variant.
6. **`measured` with missing values.** The field has no way to mark a region with no cluster. I left it out for table2-cluster-values and put the numbers in the notes.
7. **Bold text.** The example entry uses bold in its header, which your instructions forbid. I used bold only for the Result openers.

## 4. Runtime and failures

- The notebook takes about 8 minutes on 4 CPUs. The work ran from about 21:30 to 22:21 UTC.
- The first full run failed on a column-order error in the last analysis cell, which I fixed.
- One harmless pandas deprecation warning remains in the data check cell.
- `git status` also lists dotfiles such as `.bashrc` and `.mcp.json`, and `scripts`, which I did not create. The dotfiles are sandbox placeholders and `scripts` probably is too, though I did not check it. The workflow should commit only `entries/tso-2018/` and `attempts/tso-2018-01.yaml`.

## End of run

48 turns, 50 minutes, $5.55 at API prices, result: success.
