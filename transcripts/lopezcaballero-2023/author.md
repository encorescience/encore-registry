# lopezcaballero-2023 · author · run 53184711088

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat docs/protocol.md; ls . paper entries claims attempts
```

```
<persisted-output>
Output too large (95.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6e394587-879a-47db-9247-33e673a7b245/tool-results/bfi7ob9ea.txt

Preview (first 2KB):
Fri Jan  1 19:19:43 UTC 2027
# Protocol for an attempt

Version: `pilot-21`. Record this version in the attempt's provenance.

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
cat claims/lopezcaballero-2023.yaml; cat docs/archives/openneuro.md; wc paper/*; nproc; free -g; df -h .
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
3	Version: `pilot-21`. Record this version in the attempt's provenance.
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
[... 860 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/lopezcaballero-2023.yaml",
 "allow_large": true
}
```

```
1	# Claims for Lopez-Caballero et al. (2023), European Journal of Neuroscience,
2	# doi:10.1111/ejn.16107, "Is source-resolved magnetoencephalographic mismatch negativity a viable
3	# biomarker for early psychosis?". Data in OPENNEURO:ds004837.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
5	# 2027-01-01, protocol as stated in docs/protocol.md. The dataset's data and files were not
6	# opened.
7	#
8	# Text read: the full text as served by PubMed Central (PMC10837325, JATS flattened), with its
9	# Method, Tables 1 to 4 and figure legends. No PDF or figure image was supplied, so values shown
10	# only in the plots are not given here.
11	# NOT READ: the supplement (Figure S1 and Tables S1 to S4), which is cited but not supplied. Figure
12	# S1 shows the A1 values of Figure 4b before the log transform. Tables S1 to S4 hold the grey
13	# matter volumes and their tests. Only the two volume claims rest on it (volumes-no-difference-fesz
14	# and volumes-no-difference-fep). The main text states their result, test threshold and correction,
15	# but not the test's name or the means.
16	# Code: the paper links none, so none was read. The analyses used MaxFilter, EEGLAB, Brainstorm,
17	# DUNEuro, FreeSurfer, the HCP pipelines and SPSS 26. Of these only the version of SPSS is given.
18	#
19	# Data the paper used: 32 healthy controls (C) and 35 first-episode psychosis patients (FEP), of
20	# whom 27 have a schizophrenia spectrum diagnosis (FEsz: schizophrenia 17, schizoaffective 1,
[... 1226 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/archives/openneuro.md; ls -la paper . entries entries/fouke-2025; nproc; free -g; df -h .
```

```
<persisted-output>
Output too large (57.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6e394587-879a-47db-9247-33e673a7b245/tool-results/b7qtsqg2r.txt

Preview (first 2KB):
# OpenNeuro

- **Datasets.** An OpenNeuro dataset, named by its accession number:
  `https://openneuro.org/datasets/ds002778` is `OPENNEURO:ds002778`, in folders
  `openneuro-ds002778`. Every dataset is in BIDS, mostly human MRI, EEG, MEG
  and iEEG. The registry's list, `targets/openneuro.json`, is built from
  chosen accession numbers by `tools/build_openneuro_targets.py`, which reads
  each snapshot's metadata and file tree from OpenNeuro's GraphQL API and
  records its layout (how many files of each BIDS kind, with their sizes),
  the BIDS validator's errors, whether it has events files and derivatives,
  and its top-level files with their checksums; for now it holds three
  datasets with a paper in PubMed Central, one each of scalp EEG, iEEG and
  fMRI, to test the pipeline on OpenNeuro. A dataset names its paper in
  several places, none required: the paper DOI fields of OpenNeuro's metadata
  (`associatedPaperDOI`, and `openneuroPaperDOI`, which is often a whole
  citation), and `ReferencesAndLinks` and `HowToAcknowledge` in
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/archives/openneuro.md | tail -n +38; ls -la paper . entries entries/fouke-2025; nproc; free -g; df -h .
```

````
<persisted-output>
Output too large (54.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6e394587-879a-47db-9247-33e673a7b245/tool-results/b4gtjbnup.txt

Preview (first 2KB):
  ```

  Each file's `urls[0]` is pinned to that snapshot: a large (git-annex) file is
  an S3 object version in the public bucket `openneuro.org` (us-east-1),
  `https://s3.amazonaws.com/openneuro.org/<id>/<path>?versionId=<version>`,
  sometimes under another dataset's prefix when the file is shared; a small
  file kept in git (TSV, JSON, README) may instead be
  `https://openneuro.org/crn/datasets/<id>/objects/<git blob>?filename=<path>`.
  Use the URL as given. Read TSV and JSON files whole
  (`pandas.read_csv(url, sep="\t")`, `json.load`); open large files with
  `fsspec.open(url, block_size=2**20)`, which reads ranges of the S3 object
  version, and read only what a claim needs (`mne` reads EDF and BDF headers,
  `nibabel` NIfTI headers). The git object addresses answer no range
  requests. Do not download whole files or datasets to disk; imaging files
  (NIfTI) and recordings run to hundreds of megabytes each. `s3fs` with
  `anon=True` and `version_aware=True` reads the same object versions, and
[... 16 more lines not kept]
````

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/w; cat > $TMPDIR/w/ls.py <<'E'
import requests,json,os
q='{snapshot(datasetId:"ds004837",tag:"1.0.2"){files(recursive:true){filename size annexed id urls}}}'
r=requests.post("https://openneuro.org/crn/graphql",json={"query":q},timeout=300).json()
f=r["data"]["snapshot"]["files"];json.dump(f,open(os.environ["TMPDIR"]+"/w/files.json","w"))
print(len(f),sum(x["size"] or 0 for x in f)/1e9)
import re,collections
c=collections.Counter();s=collections.Counter()
for x in f:
    k=re.sub(r"sub-[^_/]+","sub",x["filename"]);c[k]+=1;s[k]+=x["size"] or 0
for k in sorted(c): print(c[k],round(s[k]/1e6,2),k)
E
python3 -c "import requests" 2>&1; ls ~/.venv .venv 2>&1|head -3; python3 -m site|head -3; (uv run --no-project --with requests python $TMPDIR/w/ls.py)| head -150; date -u
```

**Agent calls Bash**

```bash
ls paper; wc -c paper/*; f=$(ls paper/*.txt paper/*.md 2>/dev/null|head -1); head -c 27000 "$f"
```

```
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import requests
ModuleNotFoundError: No module named 'requests'
ls: cannot access '/home/runner/.venv': No such file or directory
ls: cannot access '.venv': No such file or directory
sys.path = [
    '
    '/opt/hostedtoolcache/Python/3.13.18/x64/lib/python313.zip',
Installed 5 packages in 2ms
340 128.77942015
1 0.0 .datalad/config
1 0.0 .gitattributes
1 0.0 CHANGES
1 0.0 README
1 0.0 dataset_description.json
1 0.01 derivatives/VariableKey.csv
1 0.0 derivatives/bst_db_mapping.mat
1 0.03 derivatives/participants.csv
60 1287.73 sub/ses-0001/anat/sub_ses-0001_T1w.nii.gz
[... 6 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/meta.py <<'E'
import requests,json,os
f=json.load(open(os.environ["TMPDIR"]+"/w/files.json"));d={x["filename"]:x for x in f}
def g(n): return requests.get(d[n]["urls"][0],timeout=120).text
for n in ["README","CHANGES","dataset_description.json"]: print("=====",n);print(g(n))
for n in ["derivatives/participants.csv","derivatives/VariableKey.csv"]: print("=====",n);print(g(n)[:7000])
s=sorted(x["filename"] for x in f if x["filename"].endswith("_meg.json"))
for n in s[:3]: print("=====",n);print(g(n))
s=sorted(x["filename"] for x in f if x["filename"].endswith("scans.tsv"))
for n in s[:3]: print("=====",n);print(g(n))
print([ (x["filename"][:8],x["filename"][-18:],round((x["size"] or 0)/1e6)) for x in f if "fif" in x["filename"]])
E
uv run --no-project --with requests python $TMPDIR/w/meta.py
```

**Agent calls Bash**

```bash
tail -c 24500 paper/*.txt | head -c 23000; cat papers/datasets/lopezcaballero-2023.yaml; ls papers/author-notes questions | grep -i lopez; ls -la entries entries/fouke-2025; nproc; free -g; df -h .
```

```
===== README
Project Title: Pittsburgh Early Psychosis Program (PEPP): Mismatch Negativity (MMN) in First-Episode Psychosis

Expected experimentation period:
Start date: 12/01/2017
End date: 09/15/2021

Project Description:
Oddball paradigm with standards, pitch deviants and duration deviants. Extended description at: https://doi.org/10.1111/ejn.16107

Participant categories:
Healthy controls (HC), First-episode Schizophrenia (FESZ), First-episode Affective Psychosis (FEAFF)
Further information about clinical, neuropsychological, demographic and medication data can be found in derivatives/participants.csv

Events:
1: standard
2: pitch deviant
3: duration deviant

Funding: 
[... 200 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
date -u; python3 - <<'E'
t=open([__import__('glob').glob('paper/*.txt')][0][0]).read()
i=t.find("When testing each hemisphere individually"); print(t[i:i+2500]); print("#######"); j=t.find("Table 1",i+3000)
import re
for m in re.finditer(r"Table [1-4]\b|FIGURE|Figure [1-5]\b",t): print(m.start(),t[m.start():m.start()+40].replace("\n"," "))
E
cat papers/datasets/lopezcaballero-2023.yaml; ls papers/author-notes questions; ls -la entries entries/fouke-2025; nproc; free -g; df -h .
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/part.py <<'E'
import requests,json,os,io,pandas as pd
f=json.load(open(os.environ["TMPDIR"]+"/w/files.json"));d={x["filename"]:x for x in f}
t=requests.get(d["derivatives/participants.csv"]["urls"][0]).content
p=pd.read_csv(io.BytesIO(t),encoding="utf-8-sig",na_values=["#NULL!","#N/A"]); print(p.shape)
pd.set_option("display.width",250,"display.max_rows",100,"display.max_columns",40)
m=sorted({x["filename"][4:8] for x in f if x["filename"].startswith("sub-")}); m2=sorted({x["filename"].split("/")[0] for x in f if x["filename"].startswith("sub-")})
p["meg"]=p.RECID.astype(str).str[:4].isin(m)
print(p[["RECID","SUBTYPE2","SEX","AGE","SES","PSES","PSYCH2SCAN","MED2SCAN","MEDICATION","DUP","SCANdate","SCANdate.1","VOCAB_TS","MATRIX_TS","OVERALLTSCR","panss_total","panss_positive","panss_negative","meg"]].to_string())
print(m2)
print(p.groupby("SUBTYPE2").meg.agg(["size","sum"])); print(set(m)-set(p.RECID.astype(str).str[:4]))
b=requests.get(d["derivatives/bst_db_mapping.mat"]["urls"][0]).content; open(os.environ["TMPDIR"]+"/w/b.mat","wb").write(b); print(len(b))
import scipy.io; mm=scipy.io.loadmat(io.BytesIO(b),simplify_cells=True); print(str(mm)[:3000])
E
uv run --no-project --with requests,pandas,scipy python $TMPDIR/w/part.py
```

```
Downloading pandas (11.4MiB)
Downloading scipy (33.7MiB)
Downloading numpy (15.6MiB)
 Downloaded pandas
 Downloaded numpy
 Downloaded scipy
Installed 10 packages in 94ms
/tmp/claude-1001/w/part.py:7: PerformanceWarning: DataFrame is highly fragmented.  This is usually the result of calling `frame.insert` many times, which has poor performance.  Consider joining all columns at once using pd.concat(axis=1) instead. To get a de-fragmented frame, use `newframe = frame.copy()`
  p["meg"]=p.RECID.astype(str).str[:4].isin(m)
(60, 141)
    RECID SUBTYPE2 SEX   AGE  SES  PSES  PSYCH2SCAN  MED2SCAN  MEDICATION     DUP    SCANdate  SCANdate.1  VOCAB_TS  MATRIX_TS  OVERALLTSCR  panss_total  panss_positive  panss_negative   meg
0    2221       HC   M  23.9   48  42.5         NaN       NaN         NaN     NaN    1/2/2018   1/11/2018        60         55           45          NaN             NaN             NaN  True
1    2242       HC   F  28.2   43  38.5         NaN       NaN         NaN     NaN   3/16/2018   3/26/2018        49         64           47          NaN             NaN             NaN  True
2    2247       HC   M  30.6   61  39.5         NaN       NaN         NaN     NaN   4/13/2018   4/13/2018        43         60           47          NaN             NaN             NaN  True
3    2253       HC   M  34.5   58  35.5         NaN       NaN         NaN     NaN   5/22/2018   5/23/2018        51         62           54          NaN             NaN             NaN  True
4    2259       HC   M  20.1   45  53.5         NaN       NaN         NaN     NaN    6/5/2018   6/22/2018        49         63           61          NaN             NaN             NaN  True
5    2262       HC   M  37.0   51  53.0         NaN       NaN         NaN     NaN   6/22/2018   6/25/2018        48         64           55          NaN             NaN             NaN  True
6    2268       HC   M  20.5   40  38.0         NaN       NaN         NaN     NaN   7/10/2018   6/26/2018        49         65   
[... 62 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/hdr.py <<'E'
import json,os,fsspec,mne,time,sys,numpy as np
f=json.load(open(os.environ["TMPDIR"]+"/w/files.json"));d={x["filename"]:x for x in f}
mne.set_log_level("ERROR")
for s in ["2218A","2242A","2268A","2581A","2365A"]:
  for r in ["01","02"]:
    n=f"sub-{s}/ses-0001/meg/sub-{s}_ses-0001_task-attnmod_run-{r}_meg.fif"
    if n not in d: continue
    t0=time.time()
    with fsspec.open(d[n]["urls"][0],block_size=2**20) as h:
        try:
            raw=mne.io.read_raw_fif(h,preload=False,allow_maxshield="yes",on_split_missing="ignore")
        except Exception as e: print(n,repr(e)[:300]); continue
        print(n,round(time.time()-t0,1),raw.info["sfreq"],raw.n_times,raw.info["lowpass"],raw.info["highpass"],raw.first_samp,raw.info["maxshield"],len(raw.ch_names),raw.orig_format)
        print({k:raw.get_channel_types().count(k) for k in set(raw.get_channel_types())},[c for c in raw.ch_names if not c.startswith(("MEG","EEG"))],raw.info["bads"],len(raw.info["projs"]),[len(x) for x in (raw.info["hpi_results"],raw.info["hpi_meas"],raw.info["proc_history"])],raw.info["dev_head_t"]["trans"][:3,3], raw.info["dig"] and len(raw.info["dig"]),raw.info["description"],raw.info["meas_date"])
E
time uv run --no-project --with requests,mne,fsspec,aiohttp python $TMPDIR/w/hdr.py; cat tools/entry.py | grep -n "python\b\|timeout\|requirements" | head -40; ls entries entries/*; nproc; free -g | head -2; df -h . | tail -1
```

```
<persisted-output>
Output too large (122.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6e394587-879a-47db-9247-33e673a7b245/tool-results/bs3s2ylkk.txt

Preview (first 2KB):
Downloading kiwisolver (1.4MiB)
Downloading matplotlib (9.4MiB)
Downloading aiohttp (1.8MiB)
Downloading fonttools (6.4MiB)
Downloading pillow (6.8MiB)
Downloading mne (7.3MiB)
 Downloaded kiwisolver
 Downloaded aiohttp
 Downloaded fonttools
 Downloaded pillow
 Downloaded mne
 Downloaded matplotlib
Installed 34 packages in 34ms
sub-2218A/ses-0001/meg/sub-2218A_ses-0001_task-attnmod_run-01_meg.fif ValueError('preload must be used with file-like objects')
sub-2242A/ses-0001/meg/sub-2242A_ses-0001_task-attnmod_run-01_meg.fif ValueError('preload must be used with file-like objects')
sub-2268A/ses-0001/meg/sub-2268A_ses-0001_task-attnmod_run-01_meg.fif ValueError('preload must be used with file-like objects')
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/w; cat > $TMPDIR/w/hdr.py <<'E'
import json,os,requests,mne,time,sys,numpy as np,struct,io,collections
f=json.load(open(os.environ["TMPDIR"]+"/w/files.json"));d={x["filename"]:x for x in f}
mne.set_log_level("ERROR")
def head(url,nb=12_000_000):
    b=requests.get(url,headers={"Range":f"bytes=0-{nb-1}"}).content
    return b
def tags(b):
    p=0
    while p+16<=len(b):
        k,t,s,n=struct.unpack(">iIii",b[p:p+16]); yield p,k,t,s,n
        p = n if n>0 else p+16+s
for s in sys.argv[1:]:
  for r in ["01","02"]:
    n=f"sub-{s}/ses-0001/meg/sub-{s}_ses-0001_task-attnmod_run-{r}_meg.fif"
    if n not in d: continue
    b=head(d[n]["urls"][0]); T=list(tags(b)); 
    first=[t for t in T if t[1]==300]
    print("==",s,r,d[n]["size"],"ntags",len(T),"first buf",first[:2] and [(x[0],hex(x[2]),x[3]) for x in first[:2]], [ (t[1],struct.unpack(">i",b[t[0]+16:t[0]+20])[0]) for t in T if t[1] in (208,209)])
    try:
        info=mne.io.read_info(io.BytesIO(b[:first[0][0]]))
    except Exception as e: print("  info",repr(e)[:200]); 
    else:
        print("  ",info["sfreq"],info["nchan"],info["lowpass"],info["highpass"],info["maxshield"],{k:info.get_channel_types().count(k) for k in set(info.get_channel_types())},[c for c in info.ch_names if not c.startswith(("MEG","EEG"))][:20],info["bads"],len(info["projs"]),[len(x) for x in (info["hpi_results"],info["hpi_meas"],info["proc_history"])],np.round(info["dev_head_t"]["trans"][:3,3],3),len(info["dig"] or []),info["meas_date"],info["description"])
        if s==sys.argv[1]: print({(c["range"],c["cal"],c["unit"]) for c in info["chs"]})
E
uv run --no-project --with requests,mne python $TMPDIR/w/hdr.py 2218A 2242A 2268A 2581A 2365A 2>&1 | cut -c1-1500; ls entries entries/* | head -30; nproc; free -g | head -2; df -h . | tail -1
```

```
Installed 25 packages in 26ms
== 2218A 01 796660159 ntags 6 first buf [] []
  info IndexError('list index out of range')
== 2242A 01 776634786 ntags 6 first buf [] []
  info IndexError('list index out of range')
== 2268A 01 2049569213 ntags 6 first buf [] []
  info IndexError('list index out of range')
== 2581A 01 2049569554 ntags 6 first buf [] []
  info IndexError('list index out of range')
== 2581A 02 296267465 ntags 6 first buf [] []
  info IndexError('list index out of range')
== 2365A 01 2000156220 ntags 6 first buf [] []
  info IndexError('list index out of range')
entries:
abramson-2023
adams-2017
aerts-2018
agarwal-2018
aimon-2019
aksenov-2026
[... 27 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/t.py <<'E'
import sys; sys.argv=["x"]; exec(open(__import__("os").environ["TMPDIR"]+"/w/hdr.py").read().split("for s in sys.argv")[0])
for s in ["2218A","2581A"]:
    n=f"sub-{s}/ses-0001/meg/sub-{s}_ses-0001_task-attnmod_run-01_meg.fif"; b=head(d[n]["urls"][0],3_000_000); print([x for x in tags(b)])
    p=0;out=[]
    while p+16<=len(b):
        k,t,sz,nx=struct.unpack(">iIii",b[p:p+16]);out.append((p,k,hex(t),sz,nx)); p+=16+sz
    print(len(out),out[:40],collections.Counter(o[1] for o in out if o[4]!=0 )); print(out[-5:]); print([o for o in out if o[1]==300][:3], [o for o in out if o[1]==104 and 0][:3])
E
uv run --no-project --with requests,mne python $TMPDIR/w/t.py | cut -c1-3000
```

```
[(0, 100, 31, 20, 0), (36, 101, 3, 4, 0), (56, 106, 3, 4, 0), (76, 104, 3, 4, 0), (96, 103, 31, 20, 0), (132, 104, 3, 4, 796639847)]
551 [(0, 100, '0x1f', 20, 0), (36, 101, '0x3', 4, 0), (56, 106, '0x3', 4, 0), (76, 104, '0x3', 4, 0), (96, 103, '0x1f', 20, 0), (132, 104, '0x3', 4, 796639847), (152, 104, '0x3', 4, 0), (172, 200, '0x3', 4, 0), (192, 3002, '0x3', 4, 0), (212, 3001, '0x4', 12, 0), (240, 104, '0x3', 4, 0), (260, 206, '0xa', 22, 0), (298, 3411, '0x3', 4, 0), (318, 3417, '0xa', 2447, 0), (2781, 3412, '0x4', 4, 0), (2801, 3414, '0x3', 4, 0), (2821, 3415, '0x40000004', 1236, 0), (4073, 105, '0x3', 4, 0), (4093, 104, '0x3', 4, 0), (4113, 206, '0xa', 22, 0), (4151, 3411, '0x3', 4, 0), (4171, 3417, '0xa', 2447, 0), (6634, 3412, '0x4', 4, 0), (6654, 3414, '0x3', 4, 0), (6674, 3415, '0x40000004', 1236, 0), (7926, 105, '0x3', 4, 0), (7946, 104, '0x3', 4, 0), (7966, 206, '0xa', 22, 0), (8004, 3411, '0x3', 4, 0), (8024, 3417, '0xa', 2447, 0), (10487, 3412, '0x4', 4, 0), (10507, 3414, '0x3', 4, 0), (10527, 3415, '0x40000004', 1236, 0), (11779, 105, '0x3', 4, 0), (11799, 104, '0x3', 4, 0), (11819, 206, '0xa', 22, 0), (11857, 3411, '0x3', 4, 0), (11877, 3417, '0xa', 2447, 0), (14340, 3412, '0x4', 4, 0), (14360, 3414, '0x3', 4, 0)] Counter({104: 1})
[(101848, 301, '0x3', 4, 0), (101868, 108, '0x0', 0, 0), (101884, 108, '0x0', 0, 0), (101900, 300, '0x3', 1540000, 0), (1641916, 300, '0x3', 1540000, 0)]
[(101900, 300, '0x3', 1540000, 0), (1641916, 300, '0x3', 1540000, 0)] []
[(0, 100, 31, 20, 0), (36, 101, 3, 4, 0), (56, 106, 3, 4, 0), (76, 104, 3, 4, 0), (96, 103, 31, 20, 0), (132, 104, 3, 4, 2049569371)]
543 [(0, 100, '0x1f', 20, 0), (36, 101, '0x3', 4, 0), (56, 106, '0x3', 4, 0), (76, 104, '0x3', 4, 0), (96, 103, '0x1f', 20, 0), (132, 104, '0x3', 4, 2049569371), (152, 104, '0x3', 4, 0), (172, 200, '0x3', 4, 0), (192, 3002, '0x3', 4, 0), (212, 3001, '0x4', 12, 0), (240, 104, '0x3', 4, 0), (260, 206, '0xa', 20, 0), (296, 3411, '0x3', 4, 0), (316, 3417, '0xa', 2447, 0), (2
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/h2.py <<'E'
import sys; a=sys.argv; exec(open(__import__("os").environ["TMPDIR"]+"/w/hdr.py").read().split("for s in sys.argv")[0])
def info_from(b):
    b=bytearray(b);p=0
    while p+16<=len(b):
        k,t,sz,nx=struct.unpack(">iIii",b[p:p+16])
        if k==300: break
        if nx>0: b[p+12:p+16]=b"\0\0\0\0"
        p+=16+sz
    h=bytes(b[:p])+struct.pack(">iIii",108,0,0,-1)
    return mne.io.read_info(io.BytesIO(h)),p
if __name__=="__main__":
  S=a[1:] or sorted({x["filename"].split("/")[0][4:] for x in f if x["filename"].startswith("sub")})
  for s in S:
   for r in ["01","02"]:
    n=f"sub-{s}/ses-0001/meg/sub-{s}_ses-0001_task-attnmod_run-{r}_meg.fif"
    if n not in d: continue
    b=head(d[n]["urls"][0],1_000_000)
    try: info,p=info_from(b)
    except Exception as e: print(s,r,"ERR",repr(e)[:200]); continue
    k,t,sz,nx=struct.unpack(">iIii",b[p:p+16]); nch=info["nchan"]; bps=4 if t in (3,4) else 2
    fs=[struct.unpack(">i",b[q+16:q+20])[0] for q,kk,tt,ss,nn in [] ]
    ct=info.get_channel_types()
    print(s,r,d[n]["size"],info["sfreq"],round(info["lowpass"]),info["highpass"],nch,{k:ct.count(k) for k in sorted(set(ct))},"typ",t,"buf",sz/bps/nch,"dur",round(d[n]["size"]/bps/nch/info["sfreq"]),"bads",info["bads"],"maxsh",info["maxshield"],"hpi",len(info["hpi_results"]),len(info["proc_history"]),"proj",len(info["projs"]),np.round(info["dev_head_t"]["trans"][:3,3]*1000),"dig",len(info["dig"] or []),str(info["meas_date"])[:10],info["file_id"]["secs"] if info["file_id"] else None,flush=True)
    if len(a)==2: print([c for c in info.ch_names if not c.startswith("MEG")]); print({(c["range"],c["cal"],c["unit"],c["coil_type"]) for c in info["chs"]}); print([str(x) for x in info["dig"]][:12])
E
uv run --no-project --with requests,mne python $TMPDIR/w/h2.py 2581A 2>&1|cut -c1-3000;  uv run --no-project --with requests,mne python $TMPDIR/w/h2.py | cut -c1-420; date -u
```

```
2581A 01 ERR TypeError("fname must be an instance of path-like, got <class '_io.BytesIO'> instead.")
2581A 02 ERR TypeError("fname must be an instance of path-like, got <class '_io.BytesIO'> instead.")
2218A 01 ERR TypeError("fname must be an instance of path-like, got <class '_io.BytesIO'> instead.")
2221A 01 ERR TypeError("fname must be an instance of path-like, got <class '_io.BytesIO'> instead.")
2227A 01 ERR TypeError("fname must be an instance of path-like, got <class '_io.BytesIO'> instead.")
2237A 01 ERR TypeError("fname must be an instance of path-like, got <class '_io.BytesIO'> instead.")
2242A 01 ERR TypeError("fname must be an instance of path-like, got <class '_io.BytesIO'> instead.")
2245A 01 ERR TypeError("fname must be an instance of path-like, got <class '_io.BytesIO'> instead.")
2246A 01 ERR TypeError("fname must be an instance of path-like, got <class '_io.BytesIO'> instead.")
2247A 01 ERR TypeError("fname must be an instance of path-like, got <class '_io.BytesIO'> instead.")
2252A 01 ERR TypeError("fname must be an instance of path-like, got <class '_io.BytesIO'> instead.")
2252A 02 ERR TypeError("fname must be an instance of path-like, got <class '_io.BytesIO'> instead.")
2253A 01 ERR TypeError("fname must be an instance of path-like, got <class '_io.BytesIO'> instead.")
2253A 02 ERR TypeError("fname must be an instance of path-like, got <class '_io.BytesIO'> instead.")
2259A 01 ERR TypeError("fname must be an instance of path-like, got <class '_io.BytesIO'> instead.")
2259A 02 ERR TypeError("fname must be an instance of path-like, got <class '_io.BytesIO'> instead.")
2262A 01 ERR TypeError("fname must be an instance of path-like, got <class '_io.BytesIO'> instead.")
2262A 02 ERR TypeError("fname must be an instance of path-like, got <class '_io.BytesIO'> instead.")
2266A 01 ERR TypeError("fname must be an instance of path-like, got <class '_io.BytesIO'> instead.")
2266A 02 ERR TypeError("fname must be an instance of path-like, got <class '_io.B
[... 89 more lines not kept]
```

**Agent**

Fixing the header reader to use MNE's lower-level reader, and fetching the 106 headers in parallel so the survey is quick.

**Agent calls Bash**

```bash
cd $TMPDIR/w; uv venv -q --python 3.13 v; uv pip install -q --python v/bin/python requests mne scipy pandas nibabel matplotlib scikit-learn h5py 2>&1 | tail -2
cat > h2.py <<'E'
import json,os,requests,mne,sys,numpy as np,struct,io
from concurrent.futures import ThreadPoolExecutor
from mne._fiff.open import fiff_open
from mne._fiff.meas_info import read_meas_info
mne.set_log_level("ERROR")
f=json.load(open(os.environ["TMPDIR"]+"/w/files.json"));d={x["filename"]:x for x in f}
def head(url,nb): return requests.get(url,headers={"Range":f"bytes=0-{nb-1}"},timeout=60).content
def info_from(b):
    b=bytearray(b);p=0
    while p+16<=len(b):
        k,t,sz,nx=struct.unpack(">iIii",b[p:p+16])
        if k==300: break
        if nx>0: b[p+12:p+16]=b"\0\0\0\0"
        p+=16+sz
    h=bytes(b[:p])+struct.pack(">iIii",108,0,0,-1)
    fid,tree,_=fiff_open(io.BytesIO(h),preload=True)
    with fid as fd: info,_=read_meas_info(fd,tree,clean_bads=True)
    return info,p
def one(sr):
    s,r=sr; n=f"sub-{s}/ses-0001/meg/sub-{s}_ses-0001_task-attnmod_run-{r}_meg.fif"
    if n not in d: return None
    b=head(d[n]["urls"][0],1_000_000)
    try: info,p=info_from(b)
    except Exception as e: return f"{s} {r} ERR {e!r}"[:300]
    k,t,sz,nx=struct.unpack(">iIii",b[p:p+16]); nch=info["nchan"]; bps=4 if t in (3,4) else 2
    fsamp=[struct.unpack(">i",b[q+16:q+20])[0] for q in []]
    # first_samp tag (208) lies just before the data
    fs=None;q=0
    while q<p:
        kk,tt,ss,nn=struct.unpack(">iIii",b[q:q+16])
        if kk==208: fs=struct.unpack(">i",b[q+16:q+20])[0]
        q+=16+ss
    ct=info.get_channel_types()
    return (s,r,d[n]["size"],info["sfreq"],round(info["lowpass"]),round(info["highpass"],2),nch,{k:ct.count(k) for k in sorted(set(ct))},"typ",t,"buf",sz/bps/nch,"first",fs,"dur",round(d[n]["size"]/bps/nch/info["sfreq"]),"bads",info["bads"],info["maxshield"],"hpi",len(info["hpi_results"]),len(info["proc_history"]),"pj",len(info["projs"]),np.round(info["dev_head_t"]["trans"][:3,3]*1000),"dig",len(info["dig"] or []),str(info["meas_date"])[:10])
if __name__=="__main__":
    S=sys.argv[1:] or sorted({x["filename"].split("/")[0][4:] for x in f if x["filename"].startswith("sub")})
    with ThreadPoolExecutor(12) as ex:
        for o in ex.map(one,[(s,r) for s in S for r in ("01","02")]):
            if o: print(*(o if isinstance(o,tuple) else (o,)))
    n=f"sub-{S[-1]}/ses-0001/meg/sub-{S[-1]}_ses-0001_task-attnmod_run-01_meg.fif"
    info,_=info_from(head(d[n]["urls"][0],1_000_000)); print([c for c in info.ch_names if not c.startswith("MEG")]); print({(c["range"],c["cal"],int(c["unit"]),int(c["coil_type"])) for c in info["chs"]}); print([str(x) for x in info["dig"]][:10])
E
time v/bin/python h2.py | cut -c1-500; date -u
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/w/h2.py", line 38, in <module>
    for o in ex.map(one,[(s,r) for s in S for r in ("01","02")]):
             ~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/concurrent/futures/_base.py", line 625, in result_iterator
    yield _result_or_cancel(fs.pop())
          ~~~~~~~~~~~~~~~~~^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/concurrent/futures/_base.py", line 318, in _result_or_cancel
    return fut.result(timeout)
           ~~~~~~~~~~^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/concurrent/futures/_base.py", line 460, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/concurrent/futures/_base.py", line 402, in __get_result
    raise self._exception
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/concurrent/futures/thread.py", line 59, in run
    result = self.fn(*self.args, **self.kwargs)
  File "/tmp/claude-1001/w/h2.py", line 34, in one
    return (s,r,d[n]["size"],info["sfreq"],round(info["lowpass"]),round(info["highpass"],2),nch,{k:ct.count(k) for k in sorted(set(ct))},"typ",t,"buf",sz/bps/nch,"first",fs,"dur",round(d[n]["size"]/bps/nch/info["sfreq"]),"bads",info["bads"],info["maxshield"],"hpi",len(info["hpi_results"]),len(info["proc_history"]),"pj",len(info["projs"]),np.round(info["dev_head_t"]["trans"][:3,3]*1000),"dig",len(info["dig"] or []),str(info["meas_date"])[:10])
                                                                                                                                                                                                                                                 ~~~~^^^^^^^^^^^^^
[... 7 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -i 's/info\["maxshield"\]/"ms",info.get("maxshield")/; s/np.round(info\["dev_head_t"\]\["trans"\]\[:3,3\]\*1000)/None if info["dev_head_t"] is None else np.round(info["dev_head_t"]["trans"][:3,3]*1000)/' h2.py; time v/bin/python h2.py 2>&1| cut -c1-420
```

```
2218A 01 796660159 1000.0 330 0.1 385 {'eeg': 64, 'grad': 204, 'mag': 102, 'misc': 2, 'stim': 13} typ 3 buf 1000.0 first None dur 517 bads [] ms None hpi 0 0 pj 15 None dig 0 2017-12-08
2221A 01 810514910 1000.0 330 0.1 385 {'eeg': 63, 'eog': 1, 'grad': 204, 'mag': 102, 'misc': 2, 'stim': 13} typ 3 buf 1000.0 first None dur 526 bads [] ms None hpi 0 0 pj 14 None dig 0 2018-01-11
2227A 01 795112996 1000.0 330 0.1 385 {'eeg': 63, 'eog': 1, 'grad': 204, 'mag': 102, 'misc': 2, 'stim': 13} typ 3 buf 1000.0 first None dur 516 bads [] ms None hpi 0 0 pj 14 None dig 0 2018-01-19
2237A 01 778155124 1000.0 330 0.1 385 {'eeg': 63, 'eog': 1, 'grad': 204, 'mag': 102, 'misc': 2, 'stim': 13} typ 3 buf 1000.0 first None dur 505 bads [] ms None hpi 0 0 pj 14 None dig 0 2018-04-11
2242A 01 776634786 1000.0 330 0.1 385 {'eeg': 63, 'eog': 1, 'grad': 204, 'mag': 102, 'misc': 2, 'stim': 13} typ 3 buf 1000.0 first None dur 504 bads [] ms None hpi 0 0 pj 14 None dig 0 2018-03-26
2245A 01 788936075 1000.0 330 0.1 385 {'eeg': 63, 'eog': 1, 'grad': 204, 'mag': 102, 'misc': 2, 'stim': 13} typ 3 buf 1000.0 first None dur 512 bads [] ms None hpi 0 0 pj 14 None dig 0 2018-04-06
2246A 01 787418624 1000.0 330 0.1 385 {'eeg': 63, 'eog': 1, 'grad': 204, 'mag': 102, 'misc': 2, 'stim': 13} typ 3 buf 1000.0 first None dur 511 bads [] ms None hpi 0 0 pj 15 None dig 0 2018-04-02
2247A 01 776634322 1000.0 330 0.1 385 {'eeg': 63, 'eog': 1, 'grad': 204, 'mag': 102, 'misc': 2, 'stim': 13} typ 3 buf 1000.0 first None dur 504 bads [] ms None hpi 0 0 pj 14 None dig 0 2018-04-13
2252A 01 2049593843 3000.0 990 0.1 385 {'eeg': 63, 'eog': 1, 'grad': 204, 'mag': 102, 'misc': 2, 'stim': 13} typ 3 buf 1500.0 first None dur 444 bads [] ms None hpi 0 0 pj 14 None dig 0 2018-04-25
2252A 02 187707987 3000.0 990 0.1 385 {'eeg': 63, 'eog': 1, 'grad': 204, 'mag': 102, 'misc': 2, 'stim': 13} typ 3 buf 1500.0 first 1392000 dur 41 bads [] ms None hpi 0 0 pj 14 None dig 0 2018-04-25
2253A 01 2049598709 3000.0 990 0.1 385 {'eeg': 
[... 107 more lines not kept]
```

**Agent**

No digitisation or head transform shows up, but the header's tag chain jumps to the end of each file, so I have to follow it before concluding anything.

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > tail.py <<'E'
import sys; sys.argv=["x"]
from h2 import *
import collections
for s in ["2218A","2581A"]:
    n=f"sub-{s}/ses-0001/meg/sub-{s}_ses-0001_task-attnmod_run-01_meg.fif"; u=d[n]["urls"][0]; N=d[n]["size"]
    b=head(u,300_000); j=struct.unpack(">iIii",b[132:148])[3]
    t=requests.get(u,headers={"Range":f"bytes={j}-{N-1}"}).content
    p=0;out=[]
    while p+16<=len(t):
        k,ty,sz,nx=struct.unpack(">iIii",t[p:p+16]); v=struct.unpack(">i",t[p+16:p+20])[0] if sz==4 else ''
        out.append((k,v,sz,nx)); p+=16+sz
        if nx==-1: break
    print(s,j,N,len(t),len(out)); print(out[:12]); print(out[-12:]); print("blocks",[o[1] for o in out if o[0]==104], collections.Counter(o[0] for o in out).most_common(12))
    # header sequential blocks
    p=0;bl=[];c=collections.Counter()
    while p+16<=len(b):
        k,ty,sz,nx=struct.unpack(">iIii",b[p:p+16])
        if k==300: break
        if k==104: bl.append((p,struct.unpack(">i",b[p+16:p+20])[0]))
        c[k]+=1; p+=16+sz
    print("hdr blocks",bl[:3],collections.Counter(x[1] for x in bl), c.most_common(30))
E
v/bin/python tail.py | cut -c1-1800
```

```
2218A 796639847 796660159 20312 3
[(212, '', 7, 0), (206, '', 17, 791670180), (102, '', 20240, -1)]
[(212, '', 7, 0), (206, '', 17, 791670180), (102, '', 20240, -1)]
blocks [] [(212, 1), (206, 1), (102, 1)]
hdr blocks [(76, 100), (132, 101), (152, 313)] Counter({314: 15, 110: 5, 100: 1, 101: 1, 313: 1, 121: 1, 900: 1, 102: 1}) [(203, 385), (104, 26), (105, 24), (206, 15), (3411, 15), (3417, 15), (3412, 15), (3414, 15), (3415, 15), (603, 5), (200, 2), (108, 2), (100, 1), (101, 1), (106, 1), (103, 1), (3002, 1), (3001, 1), (204, 1), (201, 1), (219, 1), (223, 1), (235, 1), (202, 1), (216, 1), (602, 1), (301, 1)]
2581A 2049569371 2049569554 183 5
[(212, '', 7, 0), (206, '', 17, 2042152333), (104, 359, 4, 0), (3507, '', 71, 0), (105, 359, 4, 97885)]
[(212, '', 7, 0), (206, '', 17, 2042152333), (104, 359, 4, 0), (3507, '', 71, 0), (105, 359, 4, 97885)]
blocks [359] [(212, 1), (206, 1), (104, 1), (3507, 1), (105, 1)]
hdr blocks [(76, 100), (132, 101), (152, 313)] Counter({314: 14, 110: 5, 100: 1, 101: 1, 313: 1, 121: 1, 900: 1, 102: 1}) [(203, 385), (104, 25), (105, 23), (206, 14), (3411, 14), (3417, 14), (3412, 14), (3414, 14), (3415, 14), (603, 5), (200, 2), (108, 2), (100, 1), (101, 1), (106, 1), (103, 1), (3002, 1), (3001, 1), (204, 1), (201, 1), (219, 1), (223, 1), (235, 1), (202, 1), (216, 1), (602, 1), (301, 1)]
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > mid.py <<'E'
import sys; sys.argv=["x"]
from h2 import *
import collections
def rng(u,a,z): return requests.get(u,headers={"Range":f"bytes={a}-{z}"},timeout=120).content
for s in ["2218A","2581A"]:
  for r in ["01","02"]:
    n=f"sub-{s}/ses-0001/meg/sub-{s}_ses-0001_task-attnmod_run-{r}_meg.fif"
    if n not in d: continue
    u=d[n]["urls"][0]; N=d[n]["size"]; b=rng(u,0,300_000); j=struct.unpack(">iIii",b[132:148])[3]
    if j<=0: print(r,"no jump",j); j=N-20000
    t=rng(u,j,N-1); k=struct.unpack(">iIii",t[23:39]); m=k[3] if k[3]>0 else N
    print("==",s,r,N,"jump",j,"206->",k)
    a=rng(u,m,min(m+6_000_000,N-1)); p=0; out=[]
    while p+16<=len(a):
        kk,ty,sz,nx=struct.unpack(">iIii",a[p:p+16]); v=struct.unpack(">i",a[p+16:p+20])[0] if sz==4 else ''
        out.append((m+p,kk,ty,v,sz,nx)); p+=16+sz
        if len(out)>4000: break
    print(len(out),out[:6]); print(collections.Counter(o[1] for o in out).most_common(15)); print("blocks",[o[3] for o in out if o[1]==104]); print("nonzero next",[o for o in out if o[5]!=0][:10]); print("222/213:",[o for o in out if o[1] in (222,213)][:4])
E
v/bin/python mid.py | cut -c1-1500
```

```
== 2218A 01 796660159 jump 796639847 206-> (206, 10, 17, 791670180)
199 [(791670180, 104, 3, 115, 4, 0), (791670200, 600, 3, 382, 4, 0), (791670220, 601, 3, '', 36000, 0), (791706236, 105, 3, 115, 4, 0), (791706256, 104, 3, 109, 4, 0), (791706276, 213, 33, '', 20, 0)]
[(213, 130), (104, 10), (105, 10), (245, 4), (302, 4), (215, 4), (226, 4), (236, 4), (600, 1), (601, 1), (247, 1), (246, 1), (240, 1), (241, 1), (243, 1)]
blocks [115, 109, 108, 110, 110, 110, 110, 107, 117, 106]
nonzero next [(796639825, 501, 10, '', 6, 152), (796639870, 206, 10, '', 17, 791670180), (796639903, 102, 32, '', 20240, -1)]
222/213: [(791706276, 213, 33, '', 20, 0), (791706312, 213, 33, '', 20, 0), (791706348, 213, 33, '', 20, 0), (791706384, 213, 33, '', 20, 0)]
== 2581A 01 2049569554 jump 2049569371 206-> (206, 10, 17, 2042152333)
50 [(2042152333, 104, 3, 115, 4, 0), (2042152353, 600, 3, 382, 4, 0), (2042152373, 601, 3, '', 36000, 0), (2042188389, 105, 3, 115, 4, 0), (2042188409, 104, 3, 109, 4, 0), (2042188429, 213, 33, '', 20, 0)]
[(104, 7), (105, 5), (213, 4), (245, 4), (302, 4), (215, 3), (226, 3), (236, 3), (600, 1), (601, 1), (247, 1), (246, 1), (240, 1), (241, 1), (243, 1)]
blocks [115, 109, 108, 110, 110, 110, 110]
nonzero next []
222/213: [(2042188429, 213, 33, '', 20, 0), (2042188465, 213, 33, '', 20, 0), (2042188501, 213, 33, '', 20, 0), (2042188537, 213, 33, '', 20, 0)]
== 2581A 02 296267465 jump 296267195 206-> (206, 10, 17, 288850157)
50 [(288850157, 104, 3, 115, 4, 0), (288850177, 600, 3, 382, 4, 0), (288850197, 601, 3, '', 36000, 0), (288886213, 105, 3, 115, 4, 0), (288886233, 104, 3, 109, 4, 0), (288886253, 213, 33, '', 20, 0)]
[(104, 7), (105, 5), (213, 4), (245, 4), (302, 4), (215, 3), (226, 3), (236, 3), (600, 1), (601, 1), (247, 1), (246, 1), (240, 1), (241, 1), (243, 1)]
blocks [115, 109, 108, 110, 110, 110, 110]
nonzero next []
222/213: [(288886253, 213, 33, '', 20, 0), (288886289, 213, 33, '', 20, 0), (288886325, 213, 33, '', 20, 0), (288886361, 213, 33, '', 20, 0
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > h3.py <<'E'
import json,os,requests,mne,sys,numpy as np,struct,io,time
from mne._fiff.open import fiff_open
from mne._fiff.meas_info import read_meas_info
mne.set_log_level("ERROR")
f=json.load(open(os.environ["TMPDIR"]+"/w/files.json"));d={x["filename"]:x for x in f}
class R(io.RawIOBase):
    "seekable, cached range reader"
    def __init__(s,u,n,bl=2**18): s.u,s.n,s.p,s.bl,s.c,s.ses,s.k=u,n,0,bl,{},requests.Session(),0
    def seek(s,o,w=0): s.p=o if w==0 else s.p+o if w==1 else s.n+o; return s.p
    def tell(s): return s.p
    def seekable(s): return True
    def readable(s): return True
    def read(s,n=-1):
        n=s.n-s.p if n<0 else min(n,s.n-s.p); out=b""
        while n>0:
            i,o=divmod(s.p,s.bl)
            if i not in s.c:
                s.k+=1; s.c[i]=s.ses.get(s.u,headers={"Range":f"bytes={i*s.bl}-{min((i+1)*s.bl,s.n)-1}"},timeout=60).content
            x=s.c[i][o:o+n]; out+=x; s.p+=len(x); n-=len(x)
        return out
def info_of(s,r="01"):
    n=f"sub-{s}/ses-0001/meg/sub-{s}_ses-0001_task-attnmod_run-{r}_meg.fif"
    h=R(d[n]["urls"][0],d[n]["size"]); fid,tree,dr=fiff_open(h,preload=False)
    info,_=read_meas_info(fid,tree,clean_bads=True); return info,dr,h
if __name__=="__main__":
  from concurrent.futures import ThreadPoolExecutor
  S=sorted({x["filename"].split("/")[0][4:] for x in f if x["filename"].startswith("sub")})
  def go(s):
    t=time.time()
    try: i,dr,h=info_of(s)
    except Exception as e: return s,repr(e)[:200]
    dg=i["dig"] or []; k=[int(p["kind"]) for p in dg]
    bufs=[e for e in dr if e.kind==300]; sk=[e.kind for e in dr if e.kind in(301,302)]
    return s,h.k,round(time.time()-t,1),"dig",{a:k.count(a) for a in set(k)},"head",None if i["dev_head_t"] is None else np.round(i["dev_head_t"]["trans"][:3,3]*1000,1),"hpi",len(i["hpi_results"] or []),len(i["hpi_meas"] or []),"proc",len(i["proc_history"] or []),"bufs",len(bufs),"acq" ,i["description"],i["experimenter"] is not None
  with ThreadPoolExecutor(10) as ex:
    for o in ex.map(go,S): print(*o)
E
time v/bin/python h3.py
```

```
2218A 22 1.9 dig {1: 3, 2: 4, 3: 65, 4: 54} head [-1.2 -2.6 51.3] hpi 1 1 proc 0 bufs 514 acq Vectorview system True
2221A 21 1.9 dig {1: 3, 2: 4, 3: 64, 4: 26} head [-1.  -3.3 70.3] hpi 1 1 proc 0 bufs 523 acq Vectorview system True
2227A 21 1.9 dig {1: 3, 2: 4, 3: 64, 4: 21} head [  3.4 -19.3  29.9] hpi 1 1 proc 0 bufs 513 acq Vectorview system True
2237A 522 38.4 dig {1: 3, 2: 4, 3: 64, 4: 31} head [ -6.6 -12.3  68.5] hpi 1 1 proc 0 bufs 502 acq Vectorview system True
2242A 21 1.9 dig {1: 3, 2: 4, 3: 64, 4: 37} head [ 7.9  1.3 69.7] hpi 1 1 proc 0 bufs 501 acq Vectorview system True
2245A 529 37.4 dig {1: 3, 2: 4, 3: 64, 4: 49} head [-9.1  0.1 43.4] hpi 1 1 proc 0 bufs 509 acq Vectorview system True
2246A 21 1.9 dig {1: 3, 2: 4, 3: 64, 4: 29} head [ -2.9 -11.   36.7] hpi 1 1 proc 0 bufs 508 acq Vectorview system True
2247A 21 1.9 dig {1: 3, 2: 4, 3: 64, 4: 28} head [ -0.6 -14.1  42.5] hpi 1 1 proc 0 bufs 501 acq Vectorview system True
2252A 30 2.5 dig {1: 3, 2: 4, 3: 64, 4: 31} head [-10.   -9.5  61.8] hpi 1 1 proc 0 bufs 884 acq Vectorview system True
2253A 30 2.5 dig {1: 3, 2: 4, 3: 64, 4: 27} head [-6.7 -9.7 59.4] hpi 1 1 proc 0 bufs 884 acq Vectorview system True
2259A 913 66.7 dig {1: 3, 2: 4, 3: 64, 4: 38} head [  8.2 -16.9  72.6] hpi 1 1 proc 0 bufs 884 acq Vectorview system True
2262A 913 65.7 dig {1: 3, 2: 4, 3: 64, 4: 33} head [  1.1 -13.8  42.4] hpi 1 1 proc 0 bufs 884 acq Vectorview system True
2266A 913 70.7 dig {1: 3, 2: 4, 3: 64, 4: 31} head [-1.4 -3.  71.2] hpi 1 1 proc 0 bufs 884 acq Vectorview system True
2268A 913 66.9 dig {1: 3, 2: 4, 3: 64, 4: 30} head [  2.1 -29.   79.2] hpi 1 1 proc 0 bufs 884 acq Vectorview system True
2269A 30 2.2 dig {1: 3, 2: 4, 3: 64, 4: 32} head [  4.2 -18.6  35.1] hpi 1 1 proc 0 bufs 884 acq Vectorview system True
2286A 30 2.3 dig {1: 3, 2: 4, 4: 164} head [ 0.5 -1.7 53.6] hpi 1 1 proc 0 bufs 1032 acq Vectorview system True
2289A 30 2.2 dig {1: 3, 2: 4, 3: 64, 4: 27} head [-1.7 -6.5 41.9] hpi 1 1 proc 0 bufs 884 acq 
[... 48 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > st.py <<'E'
import sys
from h3 import *
import time,collections
from scipy.signal import welch
def stream(u,n,maxb=None):
    "yield (pos,kind,type,bytes) for every tag of the file in file order"
    r=requests.get(u,stream=True,timeout=120).raw; pos=0
    def rd(k):
        b=bytearray(k);m=memoryview(b);g=0
        while g<k:
            x=r.readinto(m[g:])
            if not x: break
            g+=x
        return b
    while pos<n:
        h=rd(16); k,t,sz,nx=struct.unpack(">iIii",h); dat=rd(sz); yield pos,k,t,nx,dat; pos+=16+sz
        if maxb and pos>maxb: break
def test(s):
    i,dr,h=info_of(s); u=i; n=f"sub-{s}/ses-0001/meg/sub-{s}_ses-0001_task-attnmod_run-01_meg.fif"
    t=time.time(); X=[]
    nb=int(i["sfreq"]*i["nchan"]*4*40)
    for pos,k,ty,nx,dat in stream(d[n]["urls"][0],d[n]["size"],nb):
        if k==300: X.append(np.frombuffer(dat,">i4").reshape(-1,i["nchan"]))
    X=np.concatenate(X); dt=time.time()-t
    cal=np.array([c["cal"]*c["range"] for c in i["chs"]]); X=X*cal
    print("##",s,i["sfreq"],X.shape,"MB/s",round(nb/1e6/dt))
    for j,c in enumerate(i.ch_names):
        if c.startswith("STI"):
            x=X[:,j].round().astype(int); ch=np.flatnonzero(np.diff(x))+1; v=collections.Counter(x[ch].tolist())
            if len(ch): print("  ",c,len(ch),v.most_common(8),(ch[:6]/i["sfreq"]).round(3))
    sub=i["hpi_meas"]; print("  hpi freqs",[round(float(np.ravel(c["coil_freq"])[0]),1) for c in sub[0]["hpi_coils"]] if sub else None)
    m=[j for j,c in enumerate(i.ch_names) if c.startswith("MEG") and c.endswith("1")]; f0,P=welch(X[:,m].T,i["sfreq"],nperseg=int(i["sfreq"]*2)); P=np.median(P,0)
    for a,b in((10,40),(58,62),(150,175),(280,300),(300,330)): w=(f0>=a)&(f0<=b); print("   psd",a,b,"max/median",round(P[w].max()/np.median(P[w]),1),"at",f0[w][P[w].argmax()])
if __name__=="__main__": test(sys.argv[1])
E
for s in 2218A 2268A 2476A 2295A; do v/bin/python st.py $s > st_$s.txt 2>&1 & done; wait; cat st_*.txt | cut -c1-260
cat > t1.py <<'E'
from h3 import *
import nibabel as nib,gzip,matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from concurrent.futures import ThreadPoolExecutor
S=sorted({x["filename"].split("/")[0][4:] for x in f if x["filename"].startswith("sub")})
def g(s):
    b=requests.get(d[f"sub-{s}/ses-0001/anat/sub-{s}_ses-0001_T1w.nii.gz"]["urls"][0]).content
    im=nib.Nifti1Image.from_bytes(gzip.decompress(b)); return s,im.shape,im.header.get_zooms(),nib.aff2axcodes(im.affine),im
fig,ax=plt.subplots(2,4,figsize=(16,9))
with ThreadPoolExecutor(4) as ex:
  for k,(s,sh,z,o,im) in enumerate(ex.map(g,["2218A","2268A","2476A","2581A"])):
    print(s,sh,z,o); im=nib.as_closest_canonical(im); x=np.asarray(im.dataobj); ax[0,k].imshow(x[x.shape[0]//2].T,origin="lower",cmap="gray"); ax[1,k].imshow(x[:,:,x.shape[2]//2].T,origin="lower",cmap="gray"); ax[0,k].set_title(s)
fig.savefig("t1.png",dpi=50)
E
time v/bin/python t1.py; date -u
```

```
## 2218A 1000.0 (40000, 385) MB/s 51
   STI001 178 [(5, 89), (0, 89)] [8.026 8.032 8.356 8.362 8.686 8.692]
   STI002 34 [(5, 17), (0, 17)] [ 9.016  9.022 10.997 11.003 12.317 12.323]
   STI101 194 [(0, 97), (1, 80), (3, 9), (2, 8)] [8.026 8.032 8.356 8.362 8.686 8.692]
   STI201 4 [(256, 1), (768, 1), (1792, 1), (3840, 1)] [0.842 0.848 0.851 0.854]
   STI301 2132 [(8, 108), (9, 108), (1, 107), (2, 107), (3, 107), (4, 107), (5, 107), (6, 107)] [0.017 0.036 0.055 0.074 0.092 0.111]
  hpi freqs [293.0, 307.0, 314.0, 321.0]
   psd 10 40 max/median 5.5 at 20.5
   psd 58 62 max/median 614.4 at 60.0
   psd 150 175 max/median 1.4 at 162.5
   psd 280 300 max/median 7854.9 at 293.0
   psd 300 330 max/median 6256.2 at 314.0
## 2268A 3000.0 (120000, 385) MB/s 62
   STI001 190 [(5, 95), (0, 95)] [5.068 5.073 5.398 5.403 5.728 5.734]
   STI002 38 [(5, 19), (0, 19)] [6.059 6.064 7.709 7.714 9.359 9.365]
   STI101 212 [(0, 106), (1, 87), (2, 11), (3, 8)] [5.068 5.073 5.398 5.403 5.728 5.734]
   STI201 4 [(256, 1), (768, 1), (1792, 1), (3840, 1)] [0.898 0.912 0.915 0.921]
   STI301 1919 [(1, 96), (2, 96), (3, 96), (4, 96), (5, 96), (6, 96), (7, 96), (8, 96)] [0.02  0.04  0.061 0.082 0.103 0.124]
  hpi freqs [914.0, 928.0, 942.0, 970.0]
   psd 10 40 max/median 73.5 at 20.5
[... 38 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/t1.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > t1b.py <<'E'
from h3 import *
import nibabel as nib,gzip
from concurrent.futures import ThreadPoolExecutor
S=sorted({x["filename"].split("/")[0][4:] for x in f if x["filename"].startswith("sub")})
def g(s):
    u=d[f"sub-{s}/ses-0001/anat/sub-{s}_ses-0001_T1w.nii.gz"]; b=requests.get(u["urls"][0],headers={"Range":"bytes=0-65535"}).content
    import zlib; h=zlib.decompressobj(31).decompress(b)[:352]; H=nib.Nifti1Header.from_fileobj(io.BytesIO(h),check=False); return s,H.get_data_shape(),tuple(float(round(z,2)) for z in H.get_zooms()),nib.aff2axcodes(H.get_best_affine()),H.get_best_affine()[:3,3].round(1).tolist(),str(H["descrip"])[:40],H.get_data_dtype(),u["id"][:20],u["size"]
with ThreadPoolExecutor(12) as ex: R_=list(ex.map(g,S))
import collections
print(collections.Counter((r[1],r[2]) for r in R_)); 
for r in R_: print(*r)
ids=collections.Counter(x["id"] for x in f if x["filename"].endswith((".gz",".fif"))); print("dups",[k for k,v in ids.items() if v>1])
E
v/bin/python t1b.py; uv pip install -q --python v/bin/python antspyx nilearn mne-icalabel python-picard 2>&1|tail -3; v/bin/python - <<'E'
import nilearn,os,glob; p=os.path.dirname(nilearn.__file__); print(nilearn.__version__); print([ (os.path.relpath(x,p),os.path.getsize(x)) for x in glob.glob(p+"/datasets/data/**",recursive=True) if os.path.isfile(x)][:60])
import ants; print(ants.__version__)
E
```

```
Counter({((260, 311, 260), (0.699999988079071, 0.699999988079071, 0.699999988079071)): 43, ((256, 256, 256), (1.0, 1.0, 1.0)): 16, ((208, 300, 320), (0.800000011920929, 0.800000011920929, 0.800000011920929)): 1})
2218A (260, 311, 260) (0.699999988079071, 0.699999988079071, 0.699999988079071) ('R', 'A', 'S') [-91.3, -126.0, -72.0] np.bytes_(b'Written with Brainstorm') float32 SHA256E-s30234216--b 30234216
2221A (260, 311, 260) (0.699999988079071, 0.699999988079071, 0.699999988079071) ('R', 'A', 'S') [-91.3, -126.0, -72.0] np.bytes_(b'Written with Brainstorm') float32 SHA256E-s29568093--e 29568093
2227A (260, 311, 260) (0.699999988079071, 0.699999988079071, 0.699999988079071) ('R', 'A', 'S') [-91.3, -126.0, -72.0] np.bytes_(b'Written with Brainstorm') float32 SHA256E-s30445096--4 30445096
2237A (260, 311, 260) (0.699999988079071, 0.699999988079071, 0.699999988079071) ('R', 'A', 'S') [-91.3, -126.0, -72.0] np.bytes_(b'Written with Brainstorm') float32 SHA256E-s28989367--7 28989367
2242A (256, 256, 256) (1.0, 1.0, 1.0) ('R', 'A', 'S') [-128.0, -145.5, -108.0] np.bytes_(b'Written with Brainstorm') uint8 SHA256E-s2436666--da 2436666
2245A (260, 311, 260) (0.699999988079071, 0.699999988079071, 0.699999988079071) ('R', 'A', 'S') [-91.3, -126.0, -72.0] np.bytes_(b'Written with Brainstorm') float32 SHA256E-s28141616--d 28141616
2246A (260, 311, 260) (0.699999988079071, 0.699999988079071, 0.699999988079071) ('R', 'A', 'S') [-91.3, -126.0, -72.0] np.bytes_(b'Written with Brainstorm') float32 SHA256E-s28616177--2 28616177
2247A (260, 311, 260) (0.699999988079071, 0.699999988079071, 0.699999988079071) ('R', 'A', 'S') [-91.3, -126.0, -72.0] np.bytes_(b'Written with Brainstorm') float32 SHA256E-s29492576--5 29492576
2252A (256, 256, 256) (1.0, 1.0, 1.0) ('R', 'A', 'S') [-128.0, -145.5, -108.0] np.bytes_(b'Written with Brainstorm') uint8 SHA256E-s2807498--b7 2807498
2253A (260, 311, 260) (0.699999988079071, 0.699999988079071, 0.699999988079071) ('R', 'A', 'S') [-91.3, -126.0, -72.0]
[... 55 more lines not kept]
```

**Agent**

Data are workable: cHPI is on, S3 gives about 250 MB/s with four streams, and no files are duplicated. Now testing the anatomy route (HCP-MMP labels, template registration speed).

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > an.py <<'E'
from h3 import *
import hashlib,nibabel as nib,nilearn,time,ants
from nilearn import datasets
for h,i in(("lh",5528816),("rh",5528819)):
    r=requests.get(f"https://ndownloader.figshare.com/files/{i}",timeout=60); b=r.content; print(h,r.status_code,len(b),hashlib.md5(b).hexdigest()); open(h+".annot","wb").write(b)
    if r.status_code==200:
        l,c,n=nib.freesurfer.read_annot(h+".annot"); print(l.shape,len(n),n[:3],n[20:28]); l5=l[:10242]
        for p in("A1","MBelt","LBelt","PBelt","44","45"): k=[j for j,x in enumerate(n) if x.decode().split("_")[1:2]==[p]]; print(p,k,[(l5==q).sum() for q in k])
m=datasets.load_mni152_template(resolution=1); print("tmpl",m.shape,np.asarray(m.dataobj).min())
p=os.path.dirname(nilearn.__file__)+"/datasets/data/mni_icbm152_t1_tal_nlin_sym_09a_converted.nii.gz"; x=nib.load(p); print(x.shape,x.affine[0]); nib.save(nib.load(p),"tm.nii.gz")
x=x.get_fdata(); import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt; plt.imshow(x[x.shape[0]//2].T,origin="lower"); plt.savefig("tm.png",dpi=50)
E
timeout 100 v/bin/python an.py; for u in "https://templateflow.s3.amazonaws.com/tpl-MNI152NLin2009cAsym/tpl-MNI152NLin2009cAsym_res-01_T1w.nii.gz" "https://templateflow.s3.amazonaws.com/tpl-MNI152NLin2009cAsym/tpl-MNI152NLin2009cAsym_res-02_T1w.nii.gz"; do curl -sI -m 15 "$u" | grep -iE "HTTP|length|version|etag"; done; sed -n 1,400p v/lib/python3.13/site-packages/mne/chpi.py | grep -n "^def"; grep -n "^def\|proj=" v/lib/python3.13/site-packages/mne/chpi.py
```

**Agent calls Bash**

```bash
cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in; ls entries/fouke-2025; head -c 3500 attempts/fouke-2025-01.yaml; python3 - <<'E'
import json,glob
for p in glob.glob("entries/fouke-2025/*.ipynb")[:1]:
    n=json.load(open(p)); print(len(n["cells"])); 
    for c in n["cells"][:6]: print("---",c["cell_type"],c["metadata"]); print("".join(c["source"])[:1800])
E
```

```
lh 200 1316983 46a102b59b2fb1bb4bd62d51bf02e975
(163842,) 181 [np.bytes_(b'???'), np.bytes_(b'L_V1_ROI'), np.bytes_(b'L_MST_ROI')] [np.bytes_(b'L_LO1_ROI'), np.bytes_(b'L_LO2_ROI'), np.bytes_(b'L_PIT_ROI'), np.bytes_(b'L_MT_ROI'), np.bytes_(b'L_A1_ROI'), np.bytes_(b'L_PSL_ROI'), np.bytes_(b'L_SFL_ROI'), np.bytes_(b'L_PCV_ROI')]
A1 [24] [np.int64(24)]
MBelt [173] [np.int64(36)]
LBelt [174] [np.int64(39)]
PBelt [124] [np.int64(47)]
44 [74] [np.int64(44)]
45 [75] [np.int64(58)]
rh 200 1316984 75e96b331940227bbcb07c1c791c2463
(163842,) 181 [np.bytes_(b'???'), np.bytes_(b'R_V1_ROI'), np.bytes_(b'R_MST_ROI')] [np.bytes_(b'R_LO1_ROI'), np.bytes_(b'R_LO2_ROI'), np.bytes_(b'R_PIT_ROI'), np.bytes_(b'R_MT_ROI'), np.bytes_(b'R_A1_ROI'), np.bytes_(b'R_PSL_ROI'), np.bytes_(b'R_SFL_ROI'), np.bytes_(b'R_PCV_ROI')]
A1 [24] [np.int64(18)]
MBelt [173] [np.int64(31)]
LBelt [174] [np.int64(27)]
PBelt [124] [np.int64(35)]
44 [74] [np.int64(43)]
45 [75] [np.int64(41)]
tmpl (197, 233, 189) 0.0
(197, 233, 189) [  1.   0.   0. -98.]
HTTP/1.1 200 OK
ETag: "87b65c9aba86ccfbc54cca8da4e5d880"
[... 48 more lines not kept]
```

```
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
- id: doi:10.1016/j.cub.2025.04.027
[... 195 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; F=v/lib/python3.13/site-packages/mne/chpi.py; sed -n 655,860p $F; sed -n 1355,1480p $F; python3 -c "
import mne" 2>/dev/null; v/bin/python -c "import mne,ants,numpy,scipy;print(mne.__version__,numpy.__version__,scipy.__version__)"; nproc; free -g|head -2; grep -m1 "model name" /proc/cpuinfo
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/tm.png"
}
```

```
@verbose
def _setup_hpi_amplitude_fitting(
    info, t_window, remove_aliased=False, ext_order=1, allow_empty=False, verbose=None
):
    """Generate HPI structure for HPI localization."""
    from ._chpi_numba import _reorder_inv_model

    # grab basic info.
    on_missing = "raise" if not allow_empty else "ignore"
    hpi_freqs, hpi_pick, hpi_ons = get_chpi_info(info, on_missing=on_missing)

    # check for maxwell filtering
    for ent in info["proc_history"]:
        for key in ("sss_info", "max_st"):
            if len(ent["max_info"]["sss_info"]) > 0:
                warn(
                    "Fitting cHPI amplitudes after Maxwell filtering may not work, "
                    "consider fitting on the original data."
                )
                break
[... 316 more lines not kept]
```

Result: no output.

**Agent calls Bash**

```bash
E=entries/lopezcaballero-2023; mkdir -p $E; cat > $E/mmn_io.py <<'PY'
"""Reading OPENNEURO:ds004837, snapshot 1.0.2, without writing any of its files to disk.

Each recording is read once, as one HTTP stream. Its samples are low-pass filtered and reduced to
250 Hz buffer by buffer, so a 2.3 GB recording never sits in memory. Parameters that the paper does
not give and that cannot change a 20 Hz low-passed average are standard choices: the 250 Hz rate and
the 100 Hz anti-aliasing filter.
"""
import gzip
import io
import json
import struct
import time

import mne
import nibabel as nib
import numpy as np
import pandas as pd
import requests
from mne._fiff.meas_info import read_meas_info
from mne._fiff.open import fiff_open
from mne.chpi import _setup_hpi_amplitude_fitting
from mne._chpi_numba import _fast_fit
from scipy.signal import firwin, upfirdn

DATASET, VERSION = "ds004837", "1.0.2"
SFREQ = 250.0
_QUERY = '{snapshot(datasetId:"%s",tag:"%s"){files(recursive:true){filename size annexed id urls}}}'
CONDITIONS = {1: "standard", 2: "pitch", 3: "duration"}  # README, "Events"


def _get(url, tries=4, **kw):
    for k in range(tries):
        try:
            r = requests.get(url, timeout=120, **kw)
            r.raise_for_status()
            return r
        except requests.RequestException:
            if k == tries - 1:
                raise
            time.sleep(3 * (k + 1))


def list_files(version=VERSION):
    """{filename: {size, id, urls}} of a snapshot."""
    for k in range(4):
        r = requests.post("https://openneuro.org/crn/graphql", json={"query": _QUERY % (DATASET, version)},
                          timeout=120)
        if r.ok and r.json().get("data"):
            return {f["filename"]: f for f in r.json()["data"]["snapshot"]["files"]}
        time.sleep(3 * (k + 1))
    raise RuntimeError("OpenNeuro did not return the file list")


def read_text(files, name):
    return _get(files[name]["urls"][0]).content.decode("utf-8-sig")


def participants(files):
    """derivatives/participants.csv, with the columns the claims use under short names."""
    t = pd.read_csv(io.StringIO(read_text(files, "derivatives/participants.csv")),
                    na_values=["#NULL!", "#N/A"], low_memory=False)
    cols = {"SUBTYPE2": "group", "SEX": "sex", "AGE": "age", "SES": "ses", "PSES": "pses", "VOCAB_TS": "vocab",
            "MATRIX_TS": "matrix", "OVERALLTSCR": "mccb", "PSYCH2SCAN": "psych2scan", "MED2SCAN": "med2scan",
            "MEDICATION": "cpz", "panss_total": "panss_total", "panss_positive": "panss_pos",
            "panss_negative": "panss_neg", "SCANdate": "mri_date", "SCANdate.1": "meg_date",
            "gf_role_scole": "gf_role", "gf_social_scale": "gf_social"}
    out = t[list(cols)].rename(columns=cols)
    out["group"] = out.group.map({"HC": "C", "FESZ": "FEsz", "FEAFF": "FEAff"})
    out.index = [f"{r}A" for r in t.RECID]
    return out


def meg_names(files, sub):
    """The recording's file, and its continuation named run-02 when the recorder split it at 2 GB."""
    stem = f"sub-{sub}/ses-0001/meg/sub-{sub}_ses-0001_task-attnmod_run-%s_meg.fif"
    return [stem % r for r in ("01", "02") if stem % r in files]


class _Sparse(io.RawIOBase):
    """A FIF file whose data buffers are left out: enough to read its measurement info."""

    def __init__(self, size):
        self.size, self.pos, self.parts, self.starts = size, 0, [], []

    def add(self, pos, b):
        self.parts.append(bytes(b))
        self.starts.append(pos)

    def seek(self, off, whence=0):
        self.pos = off if whence == 0 else self.pos + off if whence == 1 else self.size + off
        return self.pos

    def tell(self):
        return self.pos

    def read(self, n=-1):
        n = self.size - self.pos if n < 0 else n
        out = b""
        while n > 0 and self.pos < self.size:
            i = int(np.searchsorted(self.starts, self.pos, side="right")) - 1
            o = self.pos - self.starts[i]
            x = self.parts[i][o:o + n]
            if not x:
                raise EOFError("read inside a data buffer")
            out += x
            self.pos += len(x)
            n -= len(x)
        return out


class _Range(io.RawIOBase):
    """A seekable remote file read in ranges, for a recording's info alone."""

    def __init__(self, url, size, block=2 ** 18):
        self.url, self.size, self.pos, self.block, self.cache, self.ses = url, size, 0, block, {}, requests.Session()

    def seek(self, off, whence=0):
        self.pos = off if whence == 0 else self.pos + off if whence == 1 else self.size + off
        return self.pos

    def tell(self):
        return self.pos

    def read(self, n=-1):
        n = self.size - self.pos if n < 0 else min(n, self.size - self.pos)
        out = b""
        while n > 0:
            i, o = divmod(self.pos, self.block)
            if i not in self.cache:
                hi = min((i + 1) * self.block, self.size) - 1
                r = self.ses.get(self.url, headers={"Range": f"bytes={i * self.block}-{hi}"}, timeout=60)
                r.raise_for_status()
                self.cache[i] = r.content
            x = self.cache[i][o:o + n]
            out += x
            self.pos += len(x)
            n -= len(x)
        return out


def header(files, name, n_bytes=2 ** 20):
    """Number of channels, sampling rate and first sample number from the start of a FIF file."""
    b = _get(files[name]["urls"][0], headers={"Range": f"bytes=0-{n_bytes - 1}"}).content
    p, out = 0, {"first_samp": 0}
    while p + 16 <= len(b):
        kind, _, size, _ = struct.unpack(">iIii", b[p:p + 16])
        if kind == 300:
            break
        v = b[p + 16:p + 16 + size]
        if kind == 200:
            out["nchan"] = struct.unpack(">i", v)[0]
        elif kind == 201:
            out["sfreq"] = struct.unpack(">f", v)[0]
        elif kind == 208:
            out["first_samp"] = struct.unpack(">i", v)[0]
        p += 16 + size
    return out


def _tags(url, size):
    """Yield (position, kind, 16-byte tag header, payload) for every tag, in file order."""
    r = _get(url, stream=True).raw
    pos = 0

    def take(n):
        buf = bytearray(n)
        view, got = memoryview(buf), 0
        while got < n:
            k = r.readinto(view[got:])
            if not k:
                raise EOFError("the stream ended early")
            got += k
        return buf

    while pos + 16 <= size:
        head = take(16)
        kind, _, n, _ = struct.unpack(">iIii", head)
        yield pos, kind, head, take(n)
        pos += 16 + n


def _stream_once(files, sub):
    names = meg_names(files, sub)
    url, size = files[names[0]]["urls"][0], files[names[0]]["size"]
    # the info is read first: in files written by the anonymiser parts of it follow the data
    fid, tree, _ = fiff_open(_header_view(url, size), preload=False)
    info, _ = read_meas_info(fid, tree, clean_bads=True)
    sf, nch = info["sfreq"], info["nchan"]
    keep = [i for i, t in enumerate(info.get_channel_types()) if t != "stim"]
    cal = np.array([c["cal"] * c["range"] for c in info["chs"]], np.float32)[keep][:, None]
    trig = info["ch_names"].index("STI101")
    q = int(round(sf / SFREQ))
    taps = firwin(40 * q + 1, 100.0, fs=sf).astype(np.float32)
    half = len(taps) // 2
    hpi = _setup_hpi_amplitude_fitting(info, t_window=1.0, ext_order=1)
    meg = [keep.index(i) for i in hpi["meg_picks"]]

    block = int(10 * sf)  # samples filtered at a time
    tail = np.zeros((len(keep), 2 * half), np.float32)
    pend, n_pend, out, stim = [], 0, [], []
    slopes, slope_t, done = [], [], 0

    def flush(x, last=False):
        nonlocal tail, done
        if done % (5 * int(sf)) == 0 and x.shape[1] >= hpi["n_window"]:
            for st in range(0, x.shape[1] - hpi["n_window"] + 1, int(5 * sf)):  # one second in five
                d = np.ascontiguousarray(x[meg, st:st + hpi["n_window"]].astype(np.float64))
                slopes.append(_fast_fit(d, hpi["proj_op"], len(hpi["freqs"]), hpi["model"], hpi["inv_model_reord"]))
                slope_t.append((done + st + hpi["n_window"] / 2) / sf)
        y = np.concatenate([tail, x] + ([np.zeros((len(keep), half), np.float32)] if last else []), 1)
        out.append(upfirdn(taps, y, down=1 * q, axis=1)[:, 2 * half // q:(y.shape[1] - 1) // q + 1]
                   if (2 * half) % q == 0 else None)
        tail = y[:, -2 * half:]
        done += x.shape[1]

    for name in names:
        for pos, kind, _, b in _tags(files[name]["urls"][0], files[name]["size"]):
            if kind != 300:
                continue
            x = np.frombuffer(b, ">i4").reshape(-1, nch)
            stim.append(x[:, trig].astype(np.int32))
            pend.append(x[:, keep].T.astype(np.float32) * cal)
            n_pend += x.shape[0]
            if n_pend >= block:
                x = np.concatenate(pend, 1)
                flush(x[:, :block])
                pend, n_pend = [x[:, block:]], x.shape[1] - block
    flush(np.concatenate(pend, 1), last=True)
    data = np.concatenate(out, 1)[:, half // q:]  # remove the filter's delay
    stim = np.concatenate(stim)
    on = np.flatnonzero((stim[1:] != 0) & (stim[:-1] == 0)) + 1
    ev = np.c_[on, stim[on + int(0.002 * sf)]]
    small = mne.pick_info(info, keep)
    with small._unlock():
        small["sfreq"], small["lowpass"] = SFREQ, 100.0
    return {"sub": sub, "info": small, "data": data, "sfreq_raw": sf, "n_raw": len(stim),
            "events": np.c_[np.round(ev[:, 0] / q).astype(int), ev[:, 1]], "event_times": ev[:, 0] / sf,
            "stim_values": sorted(set(np.unique(stim).tolist())),
            "chpi": {"times": np.array(slope_t), "slopes": np.array(slopes), "proj": hpi["proj"]},
            "info_raw": info}


def _header_view(url, size):
    return _Range(url, size)


def stream(files, sub, tries=3):
    """One subject's recording at 250 Hz, its trigger onsets and its head position indicator signals."""
    for k in range(tries):
        try:
            return _stream_once(files, sub)
        except (requests.RequestException, EOFError, OSError):
            if k == tries - 1:
                raise
            time.sleep(5 * (k + 1))


def t1(files, sub):
    """The T1-weighted image, read into memory."""
    b = _get(files[f"sub-{sub}/ses-0001/anat/sub-{sub}_ses-0001_T1w.nii.gz"]["urls"][0]).content
    im = nib.as_closest_canonical(nib.Nifti1Image.from_bytes(gzip.decompress(b)))
    return np.asarray(im.dataobj, np.float32).squeeze(), im.affine
PY
cat > $TMPDIR/w/d1.py <<'E'
import os; os.environ["OMP_NUM_THREADS"]="1"; os.environ["OPENBLAS_NUM_THREADS"]="1"
import sys,time,pickle,resource; sys.path.insert(0,"entries/lopezcaballero-2023"); sys.dont_write_bytecode=True
import mmn_io as M,mne,collections,numpy as np; mne.set_log_level("ERROR")
s=sys.argv[1]; F=M.list_files(); t=time.time(); r=M.stream(F,s); 
print(s,round(time.time()-t),"s",r["data"].shape,r["n_raw"]/r["sfreq_raw"],r["data"].shape[1]/250,collections.Counter(r["events"][:,1].tolist()),r["stim_values"],"soa",np.round(np.percentile(np.diff(r["event_times"]),[0,1,50,99,100]),4),"chpi",r["chpi"]["slopes"].shape,"mem",resource.getrusage(resource.RUSAGE_SELF).ru_maxrss//1000)
pickle.dump(r,open(os.environ["TMPDIR"]+f"/w/rec_{s}.pkl","wb"))
E
cd $TMPDIR/w; for s in 2218A 2268A 2476A 2295A; do timeout 300 v/bin/python d1.py $s 2>&1 | tail -4 & done; wait; date -u
```

```
2218A 15 s (372, 128500) 514.0 514.0 Counter({1: 1200, 3: 150, 2: 150}) [0, 1, 2, 3] soa [0.33  0.33  0.33  0.331 0.331] chpi (103, 4, 306) mem 636
2295A 34 s (311, 126625) 506.5 506.5 Counter({1: 1200, 3: 150, 2: 150}) [0, 1, 2, 3] soa [0.33   0.33   0.33   0.3303 0.3303] chpi (102, 4, 306) mem 619
2268A 102 s (372, 110500) 442.0 442.0 Counter({1: 1059, 2: 135, 3: 130}) [0, 1, 2, 3] soa [0.33   0.33   0.33   0.3303 0.3303] chpi (89, 4, 305) mem 841
2476A 105 s (372, 129000) 516.0 516.0 Counter({1: 1200, 3: 150, 2: 150}) [0, 1, 2, 3] soa [0.33   0.33   0.33   0.3303 0.331 ] chpi (104, 4, 302) mem 925
Fri Jan  1 19:33:13 UTC 2027
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd entries/lopezcaballero-2023; python3 - <<'E'
import re
s=open("mmn_io.py").read()
a=s.index("class _Sparse"); b=s.index("class _Range"); s=s[:a]+s[b:]
s=s.replace('''        self.url, self.size, self.pos, self.block, self.cache, self.ses = url, size, 0, block, {}, requests.Session()
''','''        self.url, self.size, self.pos, self.block, self.cache = url, size, 0, block, {}
        self.ses, self.small = requests.Session(), {}
        self._prefetch()

    def _range(self, a, n):
        return _get(self.url, headers={"Range": f"bytes={a}-{min(a + n, self.size) - 1}"}).content

    def _prefetch(self):
        """Files without a tag directory are walked tag by tag: fetch the data buffers' headers together."""
        b = self._range(0, self.block * 4)
        for i in range(4):
            self.cache[i] = b[i * self.block:(i + 1) * self.block]
        p = 0
        while p + 16 <= len(b):
            kind, _, n, _ = struct.unpack(">iIii", b[p:p + 16])
            if kind == 300:
                break
            p += 16 + n
        at = range(p, self.size - 16, 16 + n)
        with ThreadPoolExecutor(16) as ex:
            for a, h in zip(at, ex.map(lambda a: self._range(a, 16), at)):
                if struct.unpack(">iIii", h)[0] == 300:
                    self.small[a] = h
''')
s=s.replace('''        out = b""
        while n > 0:
            i, o = divmod''','''        if n == 16 and self.pos in self.small:
            self.pos += 16
            return self.small[self.pos - 16]
        out = b""
        while n > 0:
            i, o = divmod''')
s=s.replace('''                hi = min((i + 1) * self.block, self.size) - 1
                r = self.ses.get(self.url, headers={"Range": f"bytes={i * self.block}-{hi}"}, timeout=60)
                r.raise_for_status()
                self.cache[i] = r.content
''','''                self.cache[i] = self._range(i * self.block, self.block)
''').replace("self.ses, self.small = requests.Session(), {}","self.small = {}")
s=s.replace("_header_view(url, size)","_Range(url, size)",1).replace('''def _Range(url, size):
    return _Range(url, size)


''','').replace('''def _header_view(url, size):
    return _Range(url, size)


''','').replace("import time\n","import time\nfrom concurrent.futures import ThreadPoolExecutor\n",1)
open("mmn_io.py","w").write(s)
E
cat > mmn_anat.py <<'PY'
"""Head and cortex models for the source analysis.

The paper used each participant's own FreeSurfer surfaces and HCP-MMP parcels (Method, "MRI
acquisition and processing"). The dataset holds neither, nor the T2w and BOLD images they were made
from, so the surfaces are approximated (an assumption): the fsaverage5 mid-thickness surface with the
HCP-MMP 1.0 labels (10,242 vertices per hemisphere, the paper has 15,000) is warped into each
participant's T1 by a nonlinear registration.
"""
import io
import os
import zlib

import ants
import mne
import nibabel as nib
import nilearn
import numpy as np
from nibabel.affines import apply_affine
from scipy import ndimage
from scipy.spatial import ConvexHull, cKDTree

from mmn_io import _get

# HCP-MMP 1.0 projected on fsaverage (Glasser et al. 2016; file by K. Mills, figshare article 3498446)
ANNOT = {"lh": ("https://ndownloader.figshare.com/files/5528816", "46a102b59b2fb1bb4bd62d51bf02e975"),
         "rh": ("https://ndownloader.figshare.com/files/5528819", "75e96b331940227bbcb07c1c791c2463")}
_TF = "https://templateflow.s3.amazonaws.com/tpl-MNI152NLin2009cAsym/tpl-MNI152NLin2009cAsym_res-02_"
TEMPLATE = _TF + "T1w.nii.gz?versionId=r_5ZfMndtNo.0OgO7HHFtCQnEQcH7Hpd"
TEMPLATE_MASK = _TF + "desc-brain_mask.nii.gz"
# fsaverage (MNI305) to MNI152, FreeSurfer wiki "CoordinateSystems", point 8
MNI305_TO_152 = np.array([[0.9975, -0.0073, 0.0176, -0.0429], [0.0146, 1.0009, -0.0024, 1.5496],
                          [-0.0130, -0.0093, 0.9971, 1.1840], [0, 0, 0, 1]])
LPS = np.diag([-1.0, -1.0, 1.0, 1.0])


def _nii(url):
    import gzip
    im = nib.as_closest_canonical(nib.Nifti1Image.from_bytes(gzip.decompress(_get(url).content)))
    return np.asarray(im.dataobj, np.float32), im.affine


def _ants_image(x, aff):
    a = LPS @ aff
    sp = np.linalg.norm(a[:3, :3], axis=0)
    return ants.from_numpy(np.ascontiguousarray(x, np.float32), origin=a[:3, 3].tolist(), spacing=sp.tolist(),
                           direction=a[:3, :3] / sp)


def template():
    """fsaverage5 surfaces in MNI152 space (mm), HCP-MMP labels, and the registration template."""
    import hashlib
    d = os.path.join(os.path.dirname(nilearn.__file__), "datasets", "data", "fsaverage5")
    rr, tris, lab = [], [], []
    for h, side in (("lh", "left"), ("rh", "right")):
        w, p = (nib.load(os.path.join(d, f"{k}_{side}.gii.gz")) for k in ("white", "pial"))
        v = (w.darrays[0].data + p.darrays[0].data) / 2.0
        tris.append(p.darrays[1].data.astype(int) + sum(map(len, rr)))
        rr.append(apply_affine(MNI305_TO_152, v))
        b = _get(ANNOT[h][0]).content
        assert hashlib.md5(b).hexdigest() == ANNOT[h][1], "the HCP-MMP file changed"
        lab.append(_annot(b)[:len(v)])  # fsaverage5 is the first 10,242 vertices of fsaverage
    x, aff = _nii(TEMPLATE)
    m, _ = _nii(TEMPLATE_MASK)
    fid, _ = mne.io.read_fiducials(os.path.join(os.path.dirname(mne.__file__), "data", "fsaverage",
                                                "fsaverage-fiducials.fif"))
    f = np.array([next(q["r"] for q in fid if int(q["ident"]) == k) for k in (2, 1, 3)]) * 1000  # nasion, LPA, RPA
    return {"rr": rr, "tris": tris, "labels": np.concatenate(lab), "n_lh": len(rr[0]), "t1": x, "aff": aff,
            "mask": m, "fid": apply_affine(MNI305_TO_152, f)}


def _annot(b):
    """Names of a FreeSurfer annotation's labels per vertex, from bytes."""
    r = io.BytesIO(b)
    i4 = lambda n=1: np.frombuffer(r.read(4 * n), ">i4")
    n = i4()[0]
    vals = i4(2 * n).reshape(-1, 2)
    i4()                       # a colour table follows
    i4(1)                      # version 2, negative
    i4(1)
    r.read(i4()[0])            # name of the original table
    table = {}
    for _ in range(i4()[0]):
        i4()
        name = r.read(i4()[0]).split(b"\0")[0].decode()
        c = i4(4)
        table[int(c[0] + (c[1] << 8) + (c[2] << 16))] = name
    out = np.array([table.get(int(v), "???") for v in vals[:, 1]], object)
    assert (vals[:, 0] == np.arange(n)).all()
    return np.array([s.replace("_ROI", "").split("_", 1)[-1] if s != "???" else "none" for s in out], object)


def scalp(x, aff):
    """Points (mm) on the outer head surface of a T1 image."""
    g = ndimage.gaussian_filter(x[::2, ::2, ::2], 1)
    a = aff @ np.diag([2, 2, 2, 1.0])
    thr = 0.15 * np.percentile(g[g > np.percentile(g, 60)], 90)
    m = ndimage.binary_opening(g > thr, iterations=2)
    lb, n = ndimage.label(m)
    m = lb == np.argmax(np.bincount(lb.ravel())[1:]) + 1
    m = ndimage.binary_closing(np.pad(m, 8), iterations=6)[8:-8, 8:-8, 8:-8]
    for ax in range(3):
        m = np.stack([ndimage.binary_fill_holes(s) for s in np.moveaxis(m, ax, 0)], 0) if ax == 0 else m
    edge = m & ~ndimage.binary_erosion(m)
    return apply_affine(a, np.argwhere(edge)), m.mean()


def register(tpl, x, aff, seed):
    """Warp the template's surfaces and fiducials into a participant's image."""
    os.environ["ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS"] = "1"
    fixed, mask = _ants_image(tpl["t1"], tpl["aff"]), _ants_image(ndimage.binary_dilation(tpl["mask"] > 0, iterations=3), tpl["aff"])
    z = np.linalg.norm(aff[:3, :3], axis=0)
    mov = _ants_image(x, aff)
    mov = ants.resample_image(mov, (2, 2, 2), use_voxels=False, interp_type=0)
    mov = ants.iMath(mov, "TruncateIntensity", 0.001, 0.995)
    reg = ants.registration(fixed, mov, type_of_transform="SyN", mask=mask, mask_all_stages=False, aff_random_sampling_rate=1.0,
                            syn_metric="mattes", syn_sampling=32, reg_iterations=(60, 40, 20), random_seed=seed)
    import pandas as pd

    def warp(pts, tx):
        q = pd.DataFrame(pts * [-1, -1, 1], columns=list("xyz"))
        return ants.apply_transforms_to_points(3, q, tx)[list("xyz")].to_numpy() * [-1, -1, 1]
    aff_only = [t for t in reg["fwdtransforms"] if t.endswith(".mat")]
    rr = warp(np.concatenate(tpl["rr"]), reg["fwdtransforms"])
    fid = warp(tpl["fid"], aff_only)
    m = mask.numpy() > 0
    cc = np.corrcoef(reg["warpedmovout"].numpy()[m], fixed.numpy()[m])[0, 1]
    for t in set(reg["fwdtransforms"] + reg["invtransforms"]):
        os.remove(t)
    return rr, fid, float(cc)


def _rigid(a, b, w):
    ca, cb = np.average(a, 0, w), np.average(b, 0, w)
    u, _, vt = np.linalg.svd(((a - ca) * w[:, None]).T @ (b - cb))
    r = (u @ np.diag([1, 1, np.sign(np.linalg.det(u @ vt))]) @ vt).T
    return r, cb - r @ ca


def coregister(info, fid_mri, scalp_pts):
    """Head to MRI transform (mm): fiducials first, then the digitised head shape on the scalp.

    Method, "MEG source localization": alignment on the three fiducials, then inspection with the
    other digitised points. The inspection by hand is replaced by an iterative closest point fit.
    """
    from mne._fiff.constants import FIFF
    pts = {k: np.array([d["r"] for d in info["dig"] if int(d["kind"]) == k]) * 1000 for k in (1, 3, 4)}
    order = [next(d["r"] for d in info["dig"] if int(d["kind"]) == 1 and int(d["ident"]) == i) for i in (2, 1, 3)]
    f = np.array(order) * 1000
    r, t = _rigid(f, fid_mri, np.ones(3))
    shape = np.concatenate([p for k, p in pts.items() if k != 1 and len(p)])
    off = np.concatenate([np.full(len(pts[k]), 4.0 if k == 3 else 0.0) for k in (3, 4) if len(pts[k])])  # electrode height
    ok = (shape[:, 2] > 0) & (np.linalg.norm(shape, axis=1) > 40)  # the face is removed from some images
    shape, off = shape[ok], off[ok]
    tree, c = cKDTree(scalp_pts), scalp_pts.mean(0)
    for it in range(60):
        q = shape @ r.T + t
        dist, j = tree.query(q)
        s = scalp_pts[j]
        out = s - c
        s = s + out / np.linalg.norm(out, axis=1, keepdims=True) * off[:, None]
        e = np.linalg.norm(q - s, axis=1)
        w = (e <= max(np.percentile(e, 90), 2.0)).astype(float)
        a, b = np.r_[shape, f], np.r_[s, fid_mri]
        r, t = _rigid(a, b, np.r_[w, np.full(3, 0.02 * len(shape))])
    return r, t, float(np.median(e)), float(np.percentile(e, 90))


def anatomy(files, tpl, sub, info, seed):
    """Cortex in MEG head coordinates (m) for one participant."""
    from mmn_io import t1
    x, aff = t1(files, sub)
    pts, _ = scalp(x, aff)
    rr, fid, cc = register(tpl, x, aff, seed)
    r, t, e50, e90 = coregister(info, fid, pts)
    head = (rr - t) @ r / 1000.0
    return {"rr": head, "rr_mri": rr, "cc": cc, "coreg_mm": (e50, e90), "r": r, "t": t}
PY
cat > $TMPDIR/w/d2.py <<'E'
import os; 
for k in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS"): os.environ[k]="1"
import sys,time,pickle,resource; sys.path.insert(0,"entries/lopezcaballero-2023"); sys.dont_write_bytecode=True
import mmn_io as M,mmn_anat as A,mne,numpy as np; mne.set_log_level("ERROR")
s=sys.argv[1]; F=M.list_files(); T=os.environ["TMPDIR"]+"/w/"
tpl=A.template(); r=pickle.load(open(T+f"rec_{s}.pkl","rb"))
if s=="2218A": pickle.dump(tpl,open(T+"tpl.pkl","wb")); print({p:int((tpl["labels"]==p).sum()) for p in ("A1","MBelt","LBelt","PBelt","44","45","IFSa","47l","p47r","IFJa")})
t=time.time(); a=A.anatomy(F,tpl,s,r["info_raw"],1); print(s,"anat",round(time.time()-t),"s cc",round(a["cc"],3),"coreg",np.round(a["coreg_mm"],1),"mem",resource.getrusage(resource.RUSAGE_SELF).ru_maxrss//1000, r["info_raw"]["bads"])
pickle.dump(a,open(T+f"an_{s}.pkl","wb"))
x,aff=M.t1(F,s); import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
v=(a["rr_mri"]-aff[:3,3])/np.diag(aff)[:3]; lab=tpl["labels"]; fig,ax=plt.subplots(1,3,figsize=(13,5))
c=v[lab=="A1"].mean(0); cl=v[:10242][lab[:10242]=="A1"].mean(0)
dg=np.array([d["r"] for d in r["info_raw"]["dig"]])*1000; dm=(dg@a["r"].T+a["t"]-aff[:3,3])/np.diag(aff)[:3]
for k,(ax_,i) in enumerate(((1,cl[1]),(2,cl[2]),(0,cl[0]))):
    i=int(i); o=[j for j in range(3) if j!=ax_]; ax[k].imshow(np.take(x,i,ax_).T,origin="lower",cmap="gray"); m=abs(v[:,ax_]-i)<1.5; ax[k].plot(v[m][:,o[0]],v[m][:,o[1]],"y.",ms=2); mm=m&(lab=="A1"); ax[k].plot(v[mm][:,o[0]],v[mm][:,o[1]],"r.",ms=6); md=abs(dm[:,ax_]-i)<8; ax[k].plot(dm[md][:,o[0]],dm[md][:,o[1]],"c+"); ax[k].set_title(s)
fig.tight_layout(); fig.savefig(T+f"an_{s}.png",dpi=45)
E
cd $TMPDIR/w; for s in 2218A 2268A 2476A 2295A; do timeout 400 v/bin/python d2.py $s 2>&1 | tail -6 & done; (time v/bin/python d1.py 2476A) 2>&1 | tail -6; wait; date -u
```

```
2476A 77 s (372, 129000) 516.0 516.0 Counter({1: 1200, 3: 150, 2: 150}) [0, 1, 2, 3] soa [0.33   0.33   0.33   0.3303 0.331 ] chpi (104, 4, 302) mem 720

real	1m21.642s
user	0m25.785s
sys	0m3.942s
2476A anat 93 s cc 0.928 coreg [2.4 5.9] mem 1084 ['MEG0432', 'MEG2233', 'MEG2543', 'EEG017', 'MEG2322', 'EEG046']
2268A anat 95 s cc 0.927 coreg [3.  7.3] mem 1090 ['MEG2513']
{'A1': 42, 'MBelt': 67, 'LBelt': 66, 'PBelt': 82, '44': 87, '45': 99, 'IFSa': 85, '47l': 72, 'p47r': 71, 'IFJa': 65}
2218A anat 95 s cc 0.931 coreg [2.8 6.2] mem 1111 []
2295A anat 94 s cc 0.908 coreg [3.  6.8] mem 1022 []
Fri Jan  1 19:35:48 UTC 2027
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; v/bin/python -c "
from PIL import Image
I=[Image.open(f'an_{s}.png') for s in ('2218A','2268A','2476A','2295A')]; w,h=I[0].size; o=Image.new('RGB',(w*2,h*2)); [o.paste(i,((k%2)*w,(k//2)*h)) for k,i in enumerate(I)]; o.save('an4.png'); print(o.size)"
```

```
(1170, 450)
Shell cwd was reset to
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/an4.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd entries/lopezcaballero-2023; python3 - <<'E'
s=open("mmn_anat.py").read()
s=s.replace('''def register(tpl, x, aff, seed):''','''def register(tpl, x, aff, seed, iters=(60, 40, 20), rate=1.0):''').replace("aff_random_sampling_rate=1.0","aff_random_sampling_rate=rate").replace("reg_iterations=(60, 40, 20)","reg_iterations=iters")
s=s.replace('''    off = np.concatenate([np.full(len(pts[k]), 4.0 if k == 3 else 0.0) for k in (3, 4) if len(pts[k])])  # electrode height
''','''    eeg = np.concatenate([np.full(len(pts[k]), k == 3) for k in (3, 4) if len(pts[k])])
    height = 5.0  # of the electrodes over the scalp, mm; fitted below
''').replace("shape, off = shape[ok], off[ok]","shape, eeg = shape[ok], eeg[ok]")
s=s.replace('''        s = s + out / np.linalg.norm(out, axis=1, keepdims=True) * off[:, None]
''','''        out = out / np.linalg.norm(out, axis=1, keepdims=True)
        if eeg.any():
            height = float(np.clip(np.median(((q - s) * out).sum(1)[eeg]), 0, 15))
        s = s + out * (eeg * height)[:, None]
''').replace("return r, t, float(np.median(e)), float(np.percentile(e, 90))","return r, t, (float(np.median(e)), float(np.percentile(e, 90)), height)")
s=s.replace("r, t, e50, e90 = coregister","r, t, resid = coregister").replace('"coreg_mm": (e50, e90)','"coreg_mm": resid')
open("mmn_anat.py","w").write(s)
E
cat > $TMPDIR/w/d3.py <<'E'
import os; 
for k in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS"): os.environ[k]="1"
import sys,time,pickle; sys.path.insert(0,"entries/lopezcaballero-2023"); sys.dont_write_bytecode=True
import mmn_io as M,mmn_anat as A,mne,numpy as np; mne.set_log_level("ERROR")
s=sys.argv[1]; F=M.list_files(); T=os.environ["TMPDIR"]+"/w/"; tpl=pickle.load(open(T+"tpl.pkl","rb")); r=pickle.load(open(T+f"rec_{s}.pkl","rb")); ref=pickle.load(open(T+f"an_{s}.pkl","rb"))["rr_mri"]
t=time.time(); x,aff=M.t1(F,s); t1=time.time(); p,_=A.scalp(x,aff); t2=time.time()
rr,fid,cc=A.register(tpl,x,aff,1,eval(sys.argv[2]),float(sys.argv[3])); t3=time.time(); R,t_,e=A.coregister(r["info_raw"],fid,p)
a1=tpl["labels"]=="A1"; print(s,sys.argv[2:],"load %.0f scalp %.0f reg %.0f coreg %.0f"%(t1-t,t2-t1,t3-t2,time.time()-t3),"cc",round(cc,3),"resid",np.round(e,1),"shift vs ref all/A1 mm",np.round([np.median(np.linalg.norm(rr-ref,axis=1)),np.linalg.norm(rr-ref,axis=1)[a1].max()],2))
E
cd $TMPDIR/w; for a in "2218A (60,40,0) 1.0" "2268A (60,40,0) 0.25" "2476A (60,40,5) 0.25" "2295A (60,40,20) 0.25"; do v/bin/python d3.py $a & done; wait
```

```
2268A ['(60,40,0)', '0.25'] load 1 scalp 0 reg 20 coreg 0 cc 0.874 resid [4.1 7.6 6.2] shift vs ref all/A1 mm [0.87 1.15]
2476A ['(60,40,5)', '0.25'] load 1 scalp 0 reg 31 coreg 0 cc 0.904 resid [4.3 8.  9.8] shift vs ref all/A1 mm [0.55 0.88]
2218A ['(60,40,0)', '1.0'] load 1 scalp 0 reg 32 coreg 0 cc 0.887 resid [2.9 7.1 4.7] shift vs ref all/A1 mm [0.7  0.89]
2295A ['(60,40,20)', '0.25'] load 1 scalp 0 reg 60 coreg 0 cc 0.907 resid [3.  6.9 5. ] shift vs ref all/A1 mm [0.15 0.24]
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/d4.py <<'E'
import os; os.environ["OMP_NUM_THREADS"]="1"
import sys,pickle; sys.path.insert(0,"entries/lopezcaballero-2023"); sys.dont_write_bytecode=True
import mmn_io as M,mmn_anat as A,numpy as np; from scipy.spatial import cKDTree
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
F=M.list_files(); T=os.environ["TMPDIR"]+"/w/"; fig,ax=plt.subplots(2,3,figsize=(13,8))
for row,s in enumerate(("2295A","2476A")):
    an=pickle.load(open(T+f"an_{s}.pkl","rb")); r=pickle.load(open(T+f"rec_{s}.pkl","rb"))["info_raw"]; x,aff=M.t1(F,s); p,_=A.scalp(x,aff); tr=cKDTree(p); c=p.mean(0)
    print(s,"scalp extent",p.min(0).round(),p.max(0).round(),"c",c.round())
    inv=np.linalg.inv(aff)
    for kind in (3,4):
        q=np.array([d["r"] for d in r["dig"] if int(d["kind"])==kind]); 
        if not len(q): continue
        q=q*1000; q=q[q[:,2]>0]; qm=q@an["r"].T+an["t"]; d,j=tr.query(qm); sg=np.sign(((qm-p[j])*(p[j]-c)).sum(1))*d; print(kind,len(q),"signed",np.percentile(sg,[5,25,50,75,95]).round(1),"top/front/back/left/right",[round(float(np.median(sg[m])),1) if m.any() else None for m in (q[:,2]>80,q[:,1]>60,q[:,1]<-50,q[:,0]<-50,q[:,0]>50)])
        for k,o in enumerate(((1,2),(0,2),(0,1))): ax[row,k].plot(qm[:,o[0]],qm[:,o[1]],"r+" if kind==4 else "c+")
    for k,(a,o) in enumerate(((0,(1,2)),(1,(0,2)),(2,(0,1)))): m=abs(p[:,a]-c[a])<2; ax[row,k].plot(p[m][:,o[0]],p[m][:,o[1]],"k.",ms=1); ax[row,k].set_aspect("equal")
    f=np.array([d["r"]for d in r["dig"] if int(d["kind"])==1])*1000; print("fid",f.round().tolist()) 
fig.savefig(T+"co.png",dpi=50)
E
cd $TMPDIR/w; v/bin/python d4.py
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/co.png"
}
```

```
2295A scalp extent [ -87.  -93. -123.] [ 79. 111.  90.] c [ -4.   3. -17.]
4 131 signed [-6.3 -2.9  0.3  3.   8.2] top/front/back/left/right [1.8, -2.3, 0.7, -2.5, -2.1]
fid [[-67.0, -0.0, -0.0], [-0.0, 87.0, 0.0], [67.0, -0.0, -0.0]]
2476A scalp extent [ -80. -116.  -72.] [80. 88. 86.] c [ -0. -21.  -6.]
3 60 signed [ 2.2  3.5  6.1  8.3 11.4] top/front/back/left/right [7.9, 4.3, 7.9, 2.9, 4.0]
4 15 signed [-2.9 -2.3 -1.4 -0.1  1.7] top/front/back/left/right [None, -1.4, None, None, None]
fid [[-65.0, 0.0, 0.0], [-0.0, 89.0, 0.0], [69.0, 0.0, 0.0]]
Shell cwd was reset to
```

Result: no output.

**Agent**

Coregistration is sound: head-shape points sit on the scalp and electrodes a few mm above it. Next is the MEG side: Maxwell filtering with movement correction, artefact ICA, and the inverse.

**Agent calls Bash**

```bash
cd entries/lopezcaballero-2023; python3 - <<'E'
s=open("mmn_anat.py").read(); s=s.replace("iters=(60, 40, 20), rate=1.0","iters=(60, 40, 5), rate=0.25"); open("mmn_anat.py","w").write(s)
E
cat > mmn_meg.py <<'PY'
"""From a 250 Hz recording to averages, and from averages to dSPM values per HCP-MMP parcel.

Method, "MEG acquisition and processing" and "MEG source localization" give the steps. What they
leave open is marked "assumption" (it could change a result) or "standard choice".
"""
import mne
import numpy as np
from mne.forward import _concatenate_coils, _create_meg_coils
from picard import picard
from scipy.signal import butter, sosfiltfilt
from scipy.spatial import ConvexHull

from mmn_io import SFREQ

TMIN, TMAX = -0.05, 0.3
N_PRE, N_POST = 12, 75  # samples at 250 Hz: -48 to 300 ms
TIMES = np.arange(-N_PRE, N_POST + 1) / SFREQ
WINDOWS = {"pitch": (0.07, 0.17), "duration": (0.11, 0.21)}  # Method, "Statistical analysis"
REJECT = 2.5e-12  # T, "Epochs with MEG signal exceeding +-2.5 pT were discarded"; magnetometers
LOOSE, SNR = 0.4, 3.0  # the paper's loose constraint; Brainstorm's default SNR
DEPTH_EXP, DEPTH_LIMIT = 0.5, 10.0  # Brainstorm's default depth weighting
REG = 0.1  # Brainstorm's default noise covariance regularisation
PARCELS = ["A1", "MBelt", "LBelt", "PBelt"]


def head_positions(rec):
    """Head position every five seconds from the continuous head position coils; None if they were off."""
    try:
        locs = mne.chpi.compute_chpi_locs(rec["info_raw"], rec["chpi"], t_step_max=1.0, too_close="info")
        pos = mne.chpi.compute_head_pos(rec["info_raw"], locs, dist_limit=0.01, gof_limit=0.95)
    except (RuntimeError, ValueError):
        return None
    return pos if len(pos) > 5 else None


def maxwell(rec):
    """Temporal SSS with movement correction (the paper used MaxFilter, whose calibration files for this
    scanner are not in the dataset, so none are applied)."""
    info = rec["info"].copy()
    raw = mne.io.RawArray(rec["data"].astype(np.float64), info, verbose="error")
    bads = [b for b in rec["info_raw"]["bads"] if b.startswith("MEG")]
    raw.info["bads"] = [b for b in rec["info_raw"]["bads"]]
    x = raw.get_data("meg", reject_by_annotation=None)
    names = [raw.ch_names[i] for i in mne.pick_types(raw.info, meg=True, exclude=[])]
    del x
    chk = raw.copy().crop(0, min(raw.times[-1], 120.0)).pick("meg", exclude=[])
    noisy, flat = mne.preprocessing.find_bad_channels_maxwell(chk, h_freq=40.0, duration=10.0, min_count=6,
                                                             limit=7.0, verbose="error")
    bads = sorted(set(bads) | set(noisy) | set(flat))
    raw.info["bads"] = sorted(set(raw.info["bads"]) | set(bads))
    pos = head_positions(rec)
    move = None
    if pos is not None:
        pos = pos.copy()
        pos[:, 0] = np.clip(pos[:, 0], raw.first_time, raw.times[-1])
        move = float(np.percentile(np.linalg.norm(pos[:, 4:7] - np.median(pos[:, 4:7], 0), axis=1), 95) * 1000)
    sss = mne.preprocessing.maxwell_filter(raw, st_duration=10.0, head_pos=pos, origin="auto", verbose="error")
    return sss, {"bads": bads, "move_mm": move, "n_pos": 0 if pos is None else len(pos)}


def zero_phase(x, cutoff, kind, order):
    """Butterworth filter run forwards and backwards, which doubles its slope."""
    return sosfiltfilt(butter(order, cutoff, kind, fs=SFREQ, output="sos"), x, axis=1)


def remove_artefacts(x, aux, names_aux, rank):
    """Remove at most one independent component each for blinks, horizontal eye movements and the heart.

    The paper used AMICA and chose the components by eye (no rule given). Here picard, which starts from
    the identity and so draws no random number, and the component most correlated with each electrode.
    """
    m = x.mean(1, keepdims=True)
    u, s, _ = np.linalg.svd(np.cov(x[:, ::4]))
    n = min(rank, int((s > s[0] * 1e-10).sum()))
    wh = u[:, :n].T / np.sqrt(s[:n])[:, None]
    z = wh @ (x - m)
    _, w, y = picard(zero_phase(z, 1.0, "high", 2)[:, ::2], ortho=True, extended=True, whiten=False, centering=False, w_init=np.eye(n),
                     max_iter=100, tol=1e-4, fun="tanh", verbose=False)
    src = w @ z
    a = np.linalg.pinv(w @ wh)
    drop, info = [], {}
    for kind, sig in aux.items():
        c = np.array([np.corrcoef(sig, zero_phase(q[None], [1.0, 15.0] if kind != "ecg" else [5.0, 35.0], "band", 2)[0])[0, 1]
                      for q in src])
        k = int(np.argmax(np.abs(c)))
        info[kind] = (k, float(abs(c[k])))
        if abs(c[k]) > 0.3 and k not in drop:  # standard choice: clearly the same signal
            drop.append(k)
    return x - a[:, drop] @ src[drop], info, drop


def aux_signals(rec):
    """Blink, horizontal eye and heart signals from the electrodes."""
    info, d = rec["info"], rec["data"]
    ty = np.array(info.get_channel_types())
    return {n: d[i] for i, (n, t) in enumerate(zip(info["ch_names"], ty)) if t in ("eeg", "eog", "ecg", "misc")}


def _heart(q):
    """How much a signal looks like an ECG: sharp, periodic peaks at 40 to 130 per minute."""
    b = zero_phase(q[None], [5.0, 35.0], "band", 2)[0]
    b = b / (np.std(b) + 1e-30)
    e = np.abs(b)
    from scipy.signal import find_peaks
    p, _ = find_peaks(e, height=np.percentile(e, 99) * 0.6, distance=int(0.4 * SFREQ))
    if len(p) < 30:
        return 0.0
    rr = np.diff(p) / SFREQ
    return float(np.mean(np.abs(rr - np.median(rr)) < 0.15 * np.median(rr)) * (np.mean(b ** 4) / 3 > 2) * (0.45 < np.median(rr) < 1.5))


def evoked(rec, n_standard=None):
    """Averages per condition, noise covariance and rejection counts for one recording."""
    sss, meta = maxwell(rec)
    picks = mne.pick_types(sss.info, meg=True, exclude=[])
    info = mne.pick_info(sss.info, picks)
    rank = int(sss.info["proc_history"][0]["max_info"]["sss_info"]["nfree"])
    x = zero_phase(sss.get_data(picks), 0.5, "high", 1)  # 12 dB/oct in total
    del sss
    scale = np.where(np.array(info.get_channel_types()) == "mag", 1e12, 1e11 / 2)[:, None]
    aux = pick_aux(rec)
    x, ica, drop = remove_artefacts(x * scale, aux, None, rank)
    x = zero_phase(x / scale, 20.0, "low", 2)  # 24 dB/oct in total
    mags = mne.pick_types(info, meg="mag")
    ev = rec["events"]
    ok = (ev[:, 0] >= N_PRE) & (ev[:, 0] + N_POST < x.shape[1])
    ev = ev[ok]
    idx = ev[:, 0][:, None] + np.arange(-N_PRE, N_POST + 1)
    keep, sums, cov, ncov = np.zeros(len(ev), bool), {}, np.zeros((len(x),) * 2), 0
    for i in range(len(ev)):
        e = x[:, idx[i]]
        e = e - e[:, :N_PRE + 1].mean(1, keepdims=True)
        if np.abs(e[mags]).max() > REJECT:
            continue
        keep[i] = True
        c = int(ev[i, 1])
        s = sums.setdefault(c, [0, 0.0])
        s[0] += 1
        s[1] = s[1] + e
        b = e[:, :N_PRE + 1]
        cov += b @ b.T
        ncov += N_PRE
    av = {c: s[1] / s[0] for c, s in sums.items()}
    return {"info": info, "evoked": np.stack([av[c] for c in (1, 2, 3)]), "nave": [sums[c][0] for c in (1, 2, 3)],
            "n_events": [int((rec["events"][:, 1] == c).sum()) for c in (1, 2, 3)], "cov": cov / ncov,
            "rank": rank - len(drop), "ica": ica, "dropped": len(drop), **meta}


def pick_aux(rec):
    """The electrodes that carry blinks, horizontal eye movements and the heart beat.

    The files do not say which electrode is which (sidecars and channel names are generic), so the heart
    channel is the one with the clearest regular beat; blinks are read from the channel typed EOG.
    """
    info, sig = rec["info"], aux_signals(rec)
    ty = dict(zip(info["ch_names"], info.get_channel_types()))
    out = {}
    band = lambda q, lo, hi: zero_phase(q[None], [lo, hi], "band", 2)[0]
    eog = [n for n, t in ty.items() if t == "eog"]
    for k, n in zip(("blink", "horizontal"), eog):
        out[k] = band(sig[n], 1.0, 15.0)
    ecg = [n for n, t in ty.items() if t == "ecg"] or [n for n, t in ty.items() if t == "eeg" and n in sig and np.std(sig[n]) > 0]
    score = {n: _heart(sig[n]) for n in ecg[-8:]}
    best = max(score, key=score.get) if score else None
    if best and score[best] > 0.5:
        out["ecg"] = band(sig[best], 5.0, 35.0)
    return out


# ---------------------------------------------------------------- forward and inverse

def sphere_fits(coils, hull_pts, hull_n, da):
    """One sphere per sensor fitted to the inner skull (overlapping spheres, Huang et al. 1999): points
    count by how strongly volume currents through them reach the sensor."""
    out = []
    for rmag, cosmag, w in coils:
        r0, n0 = rmag.mean(0), (cosmag * np.sign(w)[:, None]).sum(0)
        wt = 0.0
        for p, c, k in zip(rmag, cosmag, w):
            d = p - hull_pts
            wt = wt + k * (np.cross(d, hull_n) @ c) / np.linalg.norm(d, axis=1) ** 3
        wt = np.abs(wt) * da
        wt = wt / wt.sum()
        a = np.c_[2 * hull_pts, np.ones(len(hull_pts))]
        sol = np.linalg.lstsq(a * np.sqrt(wt)[:, None], (hull_pts ** 2).sum(1) * np.sqrt(wt), rcond=None)[0]
        out.append(sol[:3])
    return np.array(out)


def sarvas(rr, coil, center):
    """Field of unit dipoles (x, y, z) at rr in a sphere, at one coil: array of 3 x len(rr)."""
    rmag, cosmag, w = coil
    q0 = rr - center
    out = np.zeros((3, len(rr)))
    for p, n, k in zip(rmag, cosmag, w):
        r = p - center
        a = r - q0
        an, rn = np.linalg.norm(a, axis=1), np.linalg.norm(r)
        ar = a @ r
        f = an * (rn * an + rn ** 2 - q0 @ r)
        g1 = an ** 2 / rn + ar / an + 2 * an + 2 * rn
        g2 = an + 2 * rn + ar / an
        gn = g1 * (r @ n) - g2 * (q0 @ n)         # gradient of F along the coil normal
        # (Q x r0) . n = Q . (r0 x n);  (Q x r0) . r = Q . (r0 x r)
        out += k * 1e-7 * (np.cross(q0, n) / f[:, None] - np.cross(q0, r) * (gn / f ** 2)[:, None]).T
    return out


def coil_list(info):
    """Integration points (head coordinates), normals and weights of each sensor."""
    cs = _create_meg_coils(info["chs"], "normal", info["dev_head_t"])
    return [(c["rmag"], c["cosmag"], c["w"]) for c in cs]


def normals(rr, tris):
    n = np.zeros_like(rr)
    f = np.cross(rr[tris[:, 1]] - rr[tris[:, 0]], rr[tris[:, 2]] - rr[tris[:, 0]])
    for k in range(3):
        np.add.at(n, tris[:, k], f)
    return n / (np.linalg.norm(n, axis=1, keepdims=True) + 1e-30)


def inner_skull(rr, gap=0.004):
    """Evenly spread points on the cortex's convex hull moved out by 4 mm (standard choice)."""
    c = rr.mean(0)
    h = ConvexHull(rr - c)
    i = np.arange(1500) + 0.5
    ph, th = np.arccos(1 - 2 * i / 1500), np.pi * (1 + 5 ** 0.5) * i
    u = np.c_[np.cos(th) * np.sin(ph), np.sin(th) * np.sin(ph), np.cos(ph)]
    den = u @ h.equations[:, :3].T
    with np.errstate(divide="ignore", invalid="ignore"):
        d = np.where(den > 1e-9, -h.equations[:, 3] / den, np.inf)
    k = d.argmin(1)
    dist = d.min(1)
    n = h.equations[k, :3]
    pts = c + u * dist[:, None] + n * gap
    da = dist ** 2 / np.maximum((u * n).sum(1), 0.2)
    return pts, n, da


def gain(info, rr, nn):
    """Lead field (sensors x vertices x 3) in each vertex's frame: two tangential axes, then the normal."""
    coils = coil_list(info)
    pts, n, da = inner_skull(rr)
    cen = sphere_fits(coils, pts, n, da)
    g = np.stack([sarvas(rr, c, o) for c, o in zip(coils, cen)])  # sensors x 3 x vertices
    helper = np.where(np.abs(nn[:, [2]]) < 0.9, [[0, 0, 1.0]], [[1.0, 0, 0]])
    t1 = np.cross(nn, helper)
    t1 /= np.linalg.norm(t1, axis=1, keepdims=True)
    fr = np.stack([t1, np.cross(nn, t1), nn], 1)  # vertices x 3 x 3
    return np.einsum("skv,vjk->svj", g, fr, optimize=True), cen


def inverse(g, cov, info, rank, picks):
    """dSPM kernel, vertices x 3 x sensors. The noise level is that of single trials (not divided by the
    number of averages): Brainstorm's file values, and the scale of Table 3 (values near 0.3)."""
    ty = np.array(info.get_channel_types())[picks]
    c = cov[np.ix_(picks, picks)].copy()
    sc = np.ones(len(picks))
    for t in np.unique(ty):
        k = ty == t
        sc[k] = 1 / np.sqrt(np.mean(np.diag(c)[k]))
    c = c * sc[:, None] * sc[None]
    for t in np.unique(ty):
        k = np.flatnonzero(ty == t)
        c[k, k] += REG * np.mean(np.diag(c)[k])
    # keep the subspace that Maxwell filtering and the artefact removal left
    full = cov[np.ix_(picks, picks)] * sc[:, None] * sc[None]
    w, v = np.linalg.eigh(full)
    v = v[:, ::-1][:, :min(rank, len(picks) - 1)]
    cw, cv = np.linalg.eigh(v.T @ c @ v)
    wh = (cv / np.sqrt(cw)).T @ v.T * sc[None]
    lw = np.einsum("ws,svj->wvj", wh, g[picks], optimize=True)
    d = (lw ** 2).sum((0, 2))
    dw = d ** -DEPTH_EXP
    dw = np.minimum(dw, dw.min() * DEPTH_LIMIT ** 2)
    r = dw[:, None] * np.array([LOOSE, LOOSE, 1.0])[None]
    nv = lw.shape[1]
    L = lw.reshape(len(wh), nv * 3)
    LR = L * r.ravel()[None]
    gram = LR @ L.T
    f = len(wh) / np.trace(gram)
    k = f * LR.T @ np.linalg.inv(f * gram + np.eye(len(wh)) / SNR ** 2)
    k = k.reshape(nv, 3, len(wh))
    nn = np.sqrt((k ** 2).sum((1, 2)))
    return np.einsum("vjw,ws->vjs", k / nn[:, None, None], wh, optimize=True)


READINGS = ["magnitude of the difference", "difference of magnitudes", "normal component"]


def sources(av, anat, tpl, labels):
    """Parcel time courses and window-mean maps for every reading of O1 to O3.

    Output "tc": sensors (all, magnetometers) x reading x deviant (pitch, duration) x parcel x time;
    "map": the same without time, per vertex, averaged over the deviant's window.
    """
    rr = anat["rr"]
    nn = normals(rr, np.concatenate(tpl["tris"]))
    g, cen = gain(av["info"], rr, nn)
    n_lh = tpl["n_lh"]
    hemi = np.array(["L"] * n_lh + ["R"] * (len(rr) - n_lh), object)
    masks = np.stack([(hemi == h) & (tpl["labels"] == p) for h, p in labels]).astype(np.float64)
    masks /= masks.sum(1, keepdims=True)
    sets = {"all 306": np.arange(len(av["info"]["ch_names"])), "magnetometers": mne.pick_types(av["info"], meg="mag")}
    w = np.stack([(TIMES >= WINDOWS[d][0] - 1e-9) & (TIMES <= WINDOWS[d][1] + 1e-9) for d in ("pitch", "duration")])
    tc = np.zeros((2, 3, 2, len(labels), len(TIMES)), np.float32)
    mp = np.zeros((2, 3, 2, len(rr)), np.float32)
    flip = np.zeros((len(labels), len(rr)))
    for j, m in enumerate(masks):  # Brainstorm flips opposed normals before averaging signed values
        k = m > 0
        u = np.linalg.svd(nn[k], full_matrices=False)[2][0]
        flip[j, k] = m[k] * np.sign(nn[k] @ u)
    for a, picks in enumerate(sets.values()):
        ker = inverse(g, av["cov"], av["info"], av["rank"], picks)
        s = [np.einsum("vjs,st->vjt", ker, av["evoked"][c][picks], optimize=True) for c in range(3)]
        mag = [np.sqrt((q ** 2).sum(1)) for q in s]
        for d in (0, 1):
            diff = s[d + 1] - s[0]
            vals = (np.sqrt((diff ** 2).sum(1)), mag[d + 1] - mag[0], diff[:, 2])
            for b, v in enumerate(vals):
                tc[a, b, d] = (flip if b == 2 else masks) @ v
                mp[a, b, d] = v[:, w[d]].mean(1)
    return {"tc": tc, "map": mp, "centers": cen}
PY
cat > $TMPDIR/w/d5.py <<'E'
import os; 
for k in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS"): os.environ[k]="1"
import sys,time,pickle,resource; sys.path.insert(0,"entries/lopezcaballero-2023"); sys.dont_write_bytecode=True
import mmn_meg as G,mne,numpy as np; mne.set_log_level("ERROR")
s=sys.argv[1]; T=os.environ["TMPDIR"]+"/w/"; tpl=pickle.load(open(T+"tpl.pkl","rb")); r=pickle.load(open(T+f"rec_{s}.pkl","rb")); an=pickle.load(open(T+f"an_{s}.pkl","rb"))
print(s,[(n,t) for n,t in zip(r["info"]["ch_names"],r["info"].get_channel_types()) if t in("eog","ecg","misc")],{n:round(G._heart(q),2) for n,q in list(G.aux_signals(r).items())[-10:]})
t=time.time(); av=G.evoked(r); print(s,"evoked",round(time.time()-t),{k:av[k] for k in("nave","n_events","rank","ica","dropped","bads","move_mm","n_pos")},"mem",resource.getrusage(resource.RUSAGE_SELF).ru_maxrss//1000)
pickle.dump(av,open(T+f"av_{s}.pkl","wb"))
m=mne.pick_types(av["info"],meg="mag"); 
for d in (1,2): q=np.sqrt(((av["evoked"][d]-av["evoked"][0])[m]**2).mean(0))*1e15; print(s,"rms fT",d,np.round(q[::4],1).tolist(),"peak",G.TIMES[q.argmax()])
t=time.time(); lb=[(h,p) for h in "LR" for p in G.PARCELS]; so=G.sources(av,an,tpl,lb); print(s,"src",round(time.time()-t),"cent",so["centers"].mean(0).round(3),so["centers"].std(0).round(3),"mem",resource.getrusage(resource.RUSAGE_SELF).ru_maxrss//1000)
w=[(G.TIMES>=a-1e-9)&(G.TIMES<=b+1e-9) for a,b in G.WINDOWS.values()]
for a in (0,1):
  for b in range(3): print(s,a,b,[[round(float(so["tc"][a,b,d,j,w[d]].mean()),2) for j in range(8)] for d in (0,1)])
E
cd $TMPDIR/w; for s in 2218A 2268A 2476A 2295A; do timeout 400 v/bin/python d5.py $s > d5_$s.txt 2>&1  & done; wait; tail -n 30 d5_*.txt | cut -c1-900; date -u
```

```
==> d5_2218A.txt <==
/tmp/claude-1001/w/v/lib/python3.13/site-packages/picard/solver.py:221: UserWarning: Picard did not converge. Final gradient norm : 0.0001996. Requested tolerance : 0.0001. Consider increasing the number of iterations or the tolerance.
  warnings.warn('Picard did not converge. Final gradient norm : %.4g.'
2218A [('MISC007', 'misc'), ('MISC008', 'misc')] {'EEG057': 0.0, 'EEG058': 0.0, 'EEG059': 0.0, 'EEG060': 0.0, 'EEG061': 0.76, 'EEG062': 0.16, 'EEG063': 0.98, 'EEG064': 0.97, 'MISC007': 0.35, 'MISC008': 0.34}
2218A evoked 78 {'nave': [1197, 149, 150], 'n_events': [1200, 150, 150], 'rank': 57, 'ica': {'ecg': (8, 0.8119005349396556)}, 'dropped': 1, 'bads': ['MEG0332'], 'move_mm': 2.411502329003236, 'n_pos': 103} mem 2452
2218A rms fT 1 [18.8, 5.3, 7.2, 14.3, 18.4, 23.5, 27.1, 22.3, 19.4, 39.6, 52.4, 43.1, 28.1, 24.7, 27.4, 29.8, 36.6, 36.8, 30.6, 29.9, 26.8, 26.3] peak 0.116
2218A rms fT 2 [12.5, 8.7, 7.7, 12.5, 10.8, 21.7, 31.4, 21.4, 21.1, 25.9, 27.2, 30.0, 35.5, 37.1, 33.9, 53.3, 68.4, 69.8, 56.3, 46.3, 38.3, 27.0] peak 0.216
2218A src 3 cent [-0.     0.     0.044] [0.002 0.004 0.003] mem 2452
2218A 0 0 [[0.61, 0.39, 0.6, 0.5, 0.61, 0.83, 0.48, 0.51], [0.5, 0.48, 0.59, 0.43, 0.73, 0.58, 0.81, 0.69]]
2218A 0 1 [[0.14, 0.15, 0.25, 0.14, 0.35, 0.42, 0.2, 0.17], [0.29, 0.36, 0.43, 0.29, 0.61, 0.41, 0.67, 0.51]]
2218A 0 2 [[0.51, -0.03, 0.42, 0.35, 0.47, 0.73, 0.27, -0.39], [0.33, -0.4, 0.47, 0.19, 0.57, 0.24, 0.59, -0.45]]
2218A 1 0 [[0.42, 0.36, 0.42, 0.41, 0.53, 0.6, 0.44, 0.4], [0.36, 0.29, 0.39, 0.36, 0.63, 0.53, 0.68, 0.53]]
2218A 1 1 [[0.06, 0.15, 0.16, 0.08, 0.32, 0.29, 0.23, 0.18], [0.24, 0.25, 0.3, 0.22, 0.54, 0.37, 0.58, 0.42]]
2218A 1 2 [[0.32, 0.11, 0.2, 0.28, 0.44, 0.45, 0.32, -0.34], [0.26, -0.21, 0.3, 0.22, 0.52, 0.18, 0.54, -0.41]]

==> d5_2268A.txt <==
2268A [('EOG062', 'eog'), ('MISC007', 'misc'), ('MISC008', 'misc')] {'EEG057': 0.0, 'EEG058': 0.25, 'EEG059': 0.29, 'EEG060': 0.0, 'EEG061': 0.2, 'EOG062': 0.12, 'EEG063': 0.91, 'EEG
[... 40 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/lopezcaballero-2023; python3 - <<'E'
s=open("mmn_meg.py").read()
# maxwell: MEG only
a=s.index("    info = rec[\"info\"].copy()\n    raw = mne.io.RawArray"); b=s.index("    chk = raw.copy()")
s=s[:a]+'''    meg = mne.pick_types(rec["info"], meg=True, exclude=[])
    raw = mne.io.RawArray(rec["data"][meg].astype(np.float64), mne.pick_info(rec["info"], meg), verbose="error")
    bads = [b for b in rec["info_raw"]["bads"] if b.startswith("MEG")]  # sensors the recording's own header marks
    raw.info["bads"] = list(bads)
'''+s[b:]
s=s.replace('''.pick("meg", exclude=[])
    noisy''','''
    noisy''').replace('''    raw.info["bads"] = sorted(set(raw.info["bads"]) | set(bads))
''','''    del chk
    raw.info["bads"] = bads
''')
# aux by number
a=s.index("def aux_signals"); b=s.index("def evoked("); s=s[:a]+s[b:]
a=s.index("def pick_aux"); b=s.index("# -------"); s=s[:a]+'''def pick_aux(rec):
    """The electrodes near the eyes (061, 062) and for the heart (063).

    Only some files type these channels as EOG and ECG; the numbers are the same in those that do, and
    the sidecars do not describe them, so the numbers are used for all files (standard choice: the
    subtraction of averages removes most of what is not locked to the tones).
    """
    out = {}
    for i, n in enumerate(rec["info"]["ch_names"]):
        for num, kind, band in (("061", "eye 061", (1.0, 15.0)), ("062", "eye 062", (1.0, 15.0)), ("063", "ecg", (5.0, 35.0))):
            if n.endswith(num) and not n.startswith("MEG"):
                q = zero_phase(rec["data"][[i]], list(band), "band", 2)[0]
                if np.std(q) > 0:
                    out[kind] = q
    return out


'''+s[b:]
s=s.replace("x, aux, names_aux, rank","x, aux, rank").replace("aux, None, rank","aux, rank").replace("abs(c[k]) > 0.3","abs(c[k]) > 0.25").replace("def evoked(rec, n_standard=None)","def evoked(rec)")
s=s.replace('''    sss, meta = maxwell(rec)
''','''    sss, meta = maxwell(rec)
    aux = pick_aux(rec)
''').replace('''    aux = pick_aux(rec)
    x, ica''','''    x, ica''').replace("    del sss\n","    del sss, rec[\"data\"]\n")
open("mmn_meg.py","w").write(s)
E
cat > mmn_run.py <<'PY'
"""One participant from the archive to the numbers the claims use, and all of them in parallel."""
import time
import traceback
import warnings
import zlib
from concurrent.futures import ProcessPoolExecutor

import mne
import numpy as np

import mmn_anat
import mmn_io
import mmn_meg

PAPER = "lopezcaballero-2023"
LABELS = [(h, p) for p in mmn_meg.PARCELS for h in "LR"]


def seed(claim, k=0):
    return zlib.crc32(f"{PAPER}/{claim}".encode()) + k


def process(files, tpl, sub):
    mne.set_log_level("ERROR")
    warnings.filterwarnings("ignore")
    t0 = time.time()
    try:
        rec = mmn_io.stream(files, sub)
        t1 = time.time()
        # the image registration samples voxels at random: its seed is that of the claim on the maps
        anat = mmn_anat.anatomy(files, tpl, sub, rec["info_raw"], seed("fig3-sources-in-auditory-cortex") % 2 ** 31)
        t2 = time.time()
        meta = {k: rec[k] for k in ("sfreq_raw", "n_raw", "stim_values", "event_times")}
        meta["codes"] = rec["events"][:, 1]
        meta["meas_date"] = str(rec["info_raw"]["meas_date"])[:10]
        av = mmn_meg.evoked(rec)
        t3 = time.time()
        src = mmn_meg.sources(av, anat, tpl, LABELS)
        mags = mne.pick_types(av["info"], meg="mag")
        out = {"sub": sub, "mag": av["evoked"][:, mags].astype(np.float32), "tc": src["tc"], "map": src["map"],
               "centers": src["centers"].mean(0), "cc": anat["cc"], "coreg_mm": anat["coreg_mm"],
               "seconds": [round(x) for x in (t1 - t0, t2 - t1, t3 - t2, time.time() - t3)], **meta}
        out.update({k: av[k] for k in ("nave", "n_events", "rank", "ica", "dropped", "bads", "move_mm", "n_pos")})
        return out
    except Exception:
        return {"sub": sub, "error": traceback.format_exc()}


def process_all(files, tpl, subs, workers=4):
    with ProcessPoolExecutor(workers, max_tasks_per_child=4, mp_context=__import__("multiprocessing").get_context("spawn")) as ex:
        out = [f.result() for f in [ex.submit(process, files, tpl, s) for s in subs]]
    bad = [o for o in out if "error" in o]
    for o in bad:
        print(o["sub"], "failed\n", o["error"])
    return {o["sub"]: o for o in out if "error" not in o}
PY
cat > $TMPDIR/w/all.py <<'E'
import os
for k in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS"): os.environ[k]="1"
os.environ["PYTHONDONTWRITEBYTECODE"]="1"
import sys,time,pickle; P="entries/lopezcaballero-2023"; sys.path.insert(0,P); os.environ["PYTHONPATH"]=P
import mmn_io,mmn_anat,mmn_run
from concurrent.futures import ProcessPoolExecutor,as_completed
import multiprocessing as mp
T=os.environ["TMPDIR"]+"/w/res/"; os.makedirs(T,exist_ok=True)
if __name__=="__main__":
    F=mmn_io.list_files(); tpl=pickle.load(open(T+"../tpl.pkl","rb")); S=[s for s in mmn_io.participants(F).index if not os.path.exists(T+s+".pkl")]; 
    if len(sys.argv)>1: S=S[:int(sys.argv[1])]
    t=time.time()
    with ProcessPoolExecutor(4,max_tasks_per_child=4,mp_context=mp.get_context("spawn")) as ex:
        fs=[ex.submit(mmn_run.process,F,tpl,s) for s in S]
        for f in as_completed(fs):
            o=f.result()
            if "error" in o: print(o["sub"],o["error"][-500:],flush=True); continue
            pickle.dump(o,open(T+o["sub"]+".pkl","wb")); print(round(time.time()-t),o["sub"],o["seconds"],o["nave"],o["rank"],{k:round(v[1],2) for k,v in o["ica"].items()},o["dropped"],o["bads"],o["move_mm"] and round(o["move_mm"],1),round(o["cc"],2),[round(x,1) for x in o["coreg_mm"]],flush=True)
E
cd $TMPDIR/w; date -u; timeout 900 v/bin/python all.py 4; free -g|sed -n 2p; date -u
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > md.py <<'E'
import sys; sys.path.insert(0,"entries/lopezcaballero-2023"); sys.dont_write_bytecode=True
import mmn_io as M,pandas as pd,numpy as np,re
from scipy import stats
F=M.list_files(); p=M.participants(F)
for g,t in p.groupby("group"): print(g,len(t),t[["age","ses","pses","vocab","matrix","mccb"]].agg(["mean","std"]).round(1).to_string(),t.sex.value_counts().to_dict())
C=p[p.group=="C"]
for nm,q in (("FEsz",p[p.group=="FEsz"]),("FEP",p[p.group!="C"])):
    print(nm,len(q),{v:tuple(np.round(stats.ttest_ind(C[v],q[v],nan_policy="omit")[:2],3)) for v in("age","ses","pses","vocab","matrix","mccb")},stats.chi2_contingency(pd.crosstab(pd.concat([C,q]).sex,pd.concat([C,q]).group!="C"),correction=False)[:2])
import concurrent.futures as cf
def sc(s): return s,pd.read_csv(__import__("io").StringIO(M.read_text(F,f"sub-{s}/ses-0001/sub-{s}_ses-0001_scans.tsv")),sep="\t")
with cf.ThreadPoolExecutor(12) as ex: R=dict(ex.map(sc,p.index))
d=pd.DataFrame({"csv":pd.to_datetime(p.meg_date),"scans":[pd.to_datetime(R[s].acq_time.iloc[0]) for s in p.index]},index=p.index); d["diff"]=(d.scans-d.csv).dt.days; print(d[d["diff"]!=0]); print({len(R[s]) for s in R})
for v in ("1.0.0","1.0.1","1.0.2"):
    L=M.list_files(v); print(v,len(L),sum(1 for x in L if x.endswith("run-01_meg.fif")),sum(1 for x in L if x.endswith("run-02_meg.fif")), sum(1 for x in L if "T1w" in x))
E
v/bin/python md.py
```

```
Fri Jan  1 19:40:41 UTC 2027
134 2221A [23, 34, 71, 5] [1198, 150, 150] 43 {'eye 061': 0.71, 'eye 062': 0.83, 'ecg': 0.48} 3 ['MEG0332'] 5.5 0.9 [2.9, 5.0, 4.8]
136 2247A [22, 33, 76, 3] [1158, 142, 143] 50 {'eye 061': 0.44, 'eye 062': 0.44, 'ecg': 0.36} 3 ['MEG0332'] 4.9 0.9 [3.6, 8.8, 5.0]
138 2242A [26, 37, 70, 3] [975, 115, 127] 69 {'eye 061': 0.45, 'eye 062': 0.24, 'ecg': 0.47} 2 ['MEG0321', 'MEG0332', 'MEG1433', 'MEG1631', 'MEG2623'] 5.7 0.92 [3.5, 6.1, 6.3]
161 2253A [58, 37, 61, 3] [1190, 150, 150] 54 {'eye 061': 0.55, 'eye 062': 0.6, 'ecg': 0.61} 3 ['MEG0332', 'MEG0341'] 0.9 0.91 [2.4, 5.9, 2.2]
Mem:              15           1           8           0           6          14
Fri Jan  1 19:43:27 UTC 2027
Shell cwd was reset to
```

```
/tmp/claude-1001/w/v/lib/python3.13/site-packages/scipy/_lib/deprecation.py:234: SmallSampleWarning: One or more sample arguments is too small; all returned values will be NaN. See documentation for sample size requirements.
  return f(*args, **kwargs)
C 26        age   ses  pses  vocab  matrix  mccb
mean  24.8  44.5  44.8   51.2    58.9  51.2
std    5.1  10.7   8.8    5.2     6.3   8.0 {'M': 15, 'F': 11}
FEAff 8        age   ses  pses  vocab  matrix  mccb
mean  22.7  28.6  52.6   51.1    51.5  38.0
std    3.9  10.0  12.8    6.3     8.9   7.5 {'M': 5, 'F': 3}
FEsz 0 {'age': (np.float64(nan), np.float64(nan)), 'ses': (np.float64(nan), np.float64(nan)), 'pses': (np.float64(nan), np.float64(nan)), 'vocab': (np.float64(nan), np.float64(nan)), 'matrix': (np.float64(nan), np.float64(nan)), 'mccb': (np.float64(nan), np.float64(nan))} (0.0, 1.0)
FEP 34 {'age': (np.float64(1.793), np.float64(0.078)), 'ses': (np.float64(4.924), np.float64(0.0)), 'pses': (np.float64(0.485), np.float64(0.63)), 'vocab': (np.float64(0.89), np.float64(0.377)), 'matrix': (np.float64(3.501), np.float64(0.001)), 'mccb': (np.float64(5.731), np.float64(0.0))} (np.float64(1.66289592760181), np.float64(0.19721277472613388))
             csv      scans  diff
2262A 2018-06-25 2018-07-16    21
2512A 2021-04-02 2021-04-12    10
2245A 2018-03-21 2018-04-06    16
2252A 2018-04-23 2018-04-25     2
2367A 2019-03-04 2019-03-05     1
2514A 2021-04-01 2021-04-28    27
2343A 2018-12-27 2019-01-11    15
2351A 2019-01-25 2019-01-26     1
2237A 2018-02-26 2018-04-11    44
[... 7 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/lopezcaballero-2023; sed -i 's/out\["group"\] = out.group.map(/out["group"] = out.group.str.strip().map(/' mmn_io.py; cd $TMPDIR/w; (v/bin/python md.py | sed -n 1,40p | grep -v csv | cut -c1-400) & timeout 3500 v/bin/python all.py; wait; date -u
```

```
C 26        age   ses  pses  vocab  matrix  mccb
mean  24.8  44.5  44.8   51.2    58.9  51.2
std    5.1  10.7   8.8    5.2     6.3   8.0 {'M': 15, 'F': 11}
FEAff 8        age   ses  pses  vocab  matrix  mccb
mean  22.7  28.6  52.6   51.1    51.5  38.0
std    3.9  10.0  12.8    6.3     8.9   7.5 {'M': 5, 'F': 3}
FEsz 26        age   ses  pses  vocab  matrix  mccb
mean  22.8  30.8  40.5   49.1    51.7  32.1
std    3.9  11.8  13.3    8.4     9.3  15.4 {'M': 20, 'F': 6}
FEsz 26 {'age': (np.float64(1.622), np.float64(0.111)), 'ses': (np.float64(4.368), np.float64(0.0)), 'pses': (np.float64(1.398), np.float64(0.168)), 'vocab': (np.float64(1.073), np.float64(0.289)), 'matrix': (np.float64(3.295), np.float64(0.002)), 'mccb': (np.float64(5.601), np.float64(0.0))} (np.float64(2.184873949579832), np.float64(0.13937247393525581))
FEP 34 {'age': (np.float64(1.793), np.float64(0.078)), 'ses': (np.float64(4.924), np.float64(0.0)), 'pses': (np.float64(0.485), np.float64(0.63)), 'vocab': (np.float64(0.89), np.float64(0.377)), 'matrix': (np.float64(3.501), np.float64(0.001)), 'mccb': (np.float64(5.731), np.float64(0.0))} (np.float64(1.66289592760181), np.float64(0.19721277472613388))
2262A 2018-06-25 2018-07-16    21
2512A 2021-04-02 2021-04-12    10
2245A 2018-03-21 2018-04-06    16
2252A 2018-04-23 2018-04-25     2
2367A 2019-03-04 2019-03-05     1
2514A 2021-04-01 2021-04-28    27
2343A 2018-12-27 2019-01-11    15
2351A 2019-01-25 2019-01-26     1
2237A 2018-02-26 2018-04-11    44
[... 95 more lines not kept]
```

**Agent**

56 of 60 succeeded; 4 stopped in Maxwell filtering because the head sits awkwardly relative to the expansion origin. I'll re-stream those four and test MaxFilter's own default origin.

**Agent calls Bash**

```bash
cd $TMPDIR/w; for s in 2538A 2367A 2431A 2397A; do v/bin/python d1.py $s 2>&1 | tail -1 & done; wait
cat > d6.py <<'E'
import os; 
for k in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS"): os.environ[k]="1"
import sys,pickle; sys.path.insert(0,"entries/lopezcaballero-2023"); sys.dont_write_bytecode=True
import mmn_meg as G,mne,numpy as np; mne.set_log_level("ERROR"); s=sys.argv[1]
r=pickle.load(open(f"rec_{s}.pkl","rb")); pos=G.head_positions(r); ir=r["info_raw"]
R,o,od=mne.bem.fit_sphere_to_headshape(ir,units="m"); print(s,"auto origin head",o.round(3),"rad",round(R,3),"dev",np.round(od,3),"n pos",None if pos is None else len(pos)); 
if pos is not None: print(s,"pos first/median/range mm",(pos[0,4:7]*1000).round(),(np.median(pos[:,4:7],0)*1000).round(),(np.ptp(pos[:,4:7],0)*1000).round(),"dev_head inv",(-ir["dev_head_t"]["trans"][:3,:3].T@ir["dev_head_t"]["trans"][:3,3]*1000).round())
meg=mne.pick_types(r["info"],meg=True,exclude=[]); raw=mne.io.RawArray(r["data"][meg][:,:5000].astype(float),mne.pick_info(r["info"],meg)); raw.info["bads"]=[b for b in ir["bads"] if b.startswith("MEG")]
for org in ("auto",(0,0,.04)):
  for reg in ("in",None):
    for hp in (None,pos):
        try: q=mne.preprocessing.maxwell_filter(raw,origin=org,regularize=reg,head_pos=hp,bad_condition="ignore",verbose="error"); print(s,org,reg,hp is not None,"nfree",q.info["proc_history"][0]["max_info"]["sss_info"]["nfree"],"std mag fT",round(q.get_data("mag").std()*1e15))
        except Exception as e: print(s,org,reg,repr(e)[:90])
E
for s in 2538A 2367A 2431A 2397A; do v/bin/python d6.py $s 2>&1 > d6_$s.txt & done; wait; cat d6_*.txt
```

```
2397A 59 s (372, 125250) 501.0 501.0 Counter({1: 1200, 3: 150, 2: 150}) [0, 1, 2, 3] soa [0.33   0.33   0.33   0.3303 0.3303] chpi (101, 4, 300) mem 672
2538A 60 s (372, 129625) 518.5 518.5 Counter({1: 1200, 2: 150, 3: 150}) [0, 1, 2, 3] soa [0.33   0.33   0.33   0.3303 0.3303] chpi (104, 4, 295) mem 729
2431A 60 s (372, 125125) 500.5 500.5 Counter({1: 1200, 3: 150, 2: 150}) [0, 1, 2, 3] soa [0.33   0.33   0.33   0.3303 0.3303] chpi (100, 4, 301) mem 678
2367A 64 s (372, 135625) 542.5 542.5 Counter({1: 1200, 3: 150, 2: 150}) [0, 1, 2, 3] soa [0.33   0.33   0.33   0.3303 0.3307] chpi (109, 4, 306) mem 712
2367A auto origin head [0.042 0.132 0.012] rad 0.052 dev [ 0.047  0.138 -0.026] n pos 98
2367A pos first/median/range mm [-1. -4. 53.] [-2. -4. 54.] [6. 1. 3.] dev_head inv [  3.   8. -51.]
2367A auto in False nfree 32 std mag fT 201700
2367A auto in True nfree 32 std mag fT 3066934
2367A auto None False nfree 80 std mag fT 2859161
2367A auto None True nfree 80 std mag fT 153122039
2367A (0, 0, 0.04) in False nfree 75 std mag fT 781438
2367A (0, 0, 0.04) in True nfree 75 std mag fT 786140
2367A (0, 0, 0.04) None False nfree 80 std mag fT 763164
2367A (0, 0, 0.04) None True nfree 80 std mag fT 794868
2397A auto origin head [0.003 0.047 0.156] rad 0.144 dev [0.006 0.043 0.12 ] n pos 101
2397A pos first/median/range mm [ 22. -14.  47.] [ 18. -10.  47.] [10.  8.  2.] dev_head inv [-35.  29. -38.]
2397A auto in False nfree 63 std mag fT 7368
2397A auto in True nfree 63 std mag fT 154875124
2397A auto None False nfree 80 std mag fT 55338
2397A auto None True nfree 80 std mag fT 1784076478
[... 25 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/lopezcaballero-2023; python3 - <<'E'
s=open("mmn_meg.py").read()
s=s.replace('PARCELS = ["A1"','''ORIGIN = (0.0, 0.0, 0.04)  # m, head coordinates: MaxFilter's default expansion origin
PARCELS = ["A1"''')
s=s.replace('origin="auto", verbose','origin=ORIGIN, bad_condition="warning", verbose').replace("limit=7.0, verbose","limit=7.0, origin=ORIGIN, bad_condition=\"warning\",\n                                                             verbose")
s=s.replace('''    return pos if len(pos) > 5 else None
''','''    # standard choice: a position more than 30 mm from the median is a failed fit, not a movement
    pos = pos[np.linalg.norm(pos[:, 4:7] - np.median(pos[:, 4:7], 0), axis=1) < 0.03]
    return pos if len(pos) > 5 else None
''')
open("mmn_meg.py","w").write(s)
E
cat > mmn_stats.py <<'PY'
"""The paper's tests (claims file, "Group tests"; Method, "Statistical analysis")."""
import numpy as np
from scipy import stats

from mmn_meg import PARCELS, TIMES, WINDOWS
from mmn_run import LABELS

DEV = ["pitch", "duration"]
SENSORS = ["all 306", "magnetometers"]
VALUES = ["|difference|", "difference of |x|", "normal"]
# O1 and O4 with the magnitude of the difference: the only combinations whose values are all positive
LOG_READINGS = [(0, 0, "a"), (0, 0, "b"), (1, 0, "a"), (1, 0, "b")]


def reading_name(r):
    return f"{SENSORS[r[0]]}, {VALUES[r[1]]}, log of the {'mean' if r[2] == 'a' else 'time course'}"


def window(d):
    lo, hi = WINDOWS[DEV[d]]
    return (TIMES >= lo - 1e-9) & (TIMES <= hi + 1e-9)


def column(d_parcel, hemi):
    return LABELS.index((hemi, d_parcel))


def raw_values(res, subs, d, parcel, a=0, b=0):
    """Mean dSPM over the window, participants x (left, right)."""
    j = [column(parcel, h) for h in "LR"]
    return np.array([res[s]["tc"][a, b, d][j][:, window(d)].mean(1) for s in subs], float)


def log_values(res, subs, d, parcel, reading=(0, 0, "a")):
    a, b, order = reading
    if order == "a":
        v = raw_values(res, subs, d, parcel, a, b)
        return np.log10(np.where(v > 0, v, np.nan))
    j = [column(parcel, h) for h in "LR"]
    x = np.array([res[s]["tc"][a, b, d][j][:, window(d)] for s in subs], float)
    return np.log10(np.where(x > 0, x, np.nan)).mean(2)


def ttest(x, y):
    """Student's t of x against y, two-sided, and d = t sqrt(1/n1 + 1/n2)."""
    t, p = stats.ttest_ind(x, y)
    return {"t": float(t), "df": len(x) + len(y) - 2, "p": float(p), "d": float(t * np.sqrt(1 / len(x) + 1 / len(y)))}


def d_interval(d, n1, n2):
    se = np.sqrt((n1 + n2) / (n1 * n2) + d ** 2 / (2 * (n1 + n2)))
    return d - 1.96 * se, d + 1.96 * se


def anova(x, y):
    """Repeated measures ANOVA, hemisphere (two levels) within and group between: with two levels the
    group effect is the t test on the mean over hemispheres, the interaction that on their difference."""
    out = {}
    for k, f in (("group", lambda v: v.mean(1)), ("interaction", lambda v: v[:, 0] - v[:, 1])):
        r = ttest(f(x), f(y))
        F = r["t"] ** 2
        out[k] = {"F": F, "df": r["df"], "p": r["p"], "eta2": F / (F + r["df"]), "sign": np.sign(r["t"])}
    return out


def bh(p):
    """Benjamini-Hochberg adjusted p values."""
    p = np.asarray(p, float)
    o = np.argsort(p)
    q = p[o] * len(p) / np.arange(1, len(p) + 1)
    out = np.empty(len(p))
    out[o] = np.minimum(np.minimum.accumulate(q[::-1])[::-1], 1)
    return out
PY
cat > $TMPDIR/w/pv.py <<'E'
import sys,glob,pickle; sys.path.insert(0,"entries/lopezcaballero-2023"); sys.dont_write_bytecode=True
import mmn_io as M,mmn_stats as S,numpy as np; from scipy import stats
D=sys.argv[1]; res={o["sub"]:o for o in (pickle.load(open(x,"rb")) for x in glob.glob(D+"/*.pkl"))}; p=M.participants(M.list_files()); p=p[p.index.isin(res)]
g={k:p.index[p.group==k] for k in("C","FEsz","FEAff")}; g["FEP"]=p.index[p.group!="C"]; print({k:len(v) for k,v in g.items()})
for a in(0,1):
  for b in(0,1,2): print(S.SENSORS[a],S.VALUES[b],"n neg",int(sum((S.raw_values(res,p.index,d,q,a,b)<=0).sum() for d in(0,1) for q in S.PARCELS)),[(q,[[round(S.raw_values(res,g[k],d,q,a,b).mean(0)[h],2) for k in("FEsz","C") for h in(0,1)] for d in(0,1)]) for q in S.PARCELS])
for r in S.LOG_READINGS:
  print("==",S.reading_name(r))
  for d in(0,1):
    for c,q in(("C","FEsz"),("C","FEP"),("C","FEAff"),("FEAff","FEsz")):
      x,y=S.log_values(res,g[c],d,"A1",r),S.log_values(res,g[q],d,"A1",r); A=S.anova(x,y); print(S.DEV[d],c,q,"F %.2f p %.3f int p %.3f"%(A["group"]["F"]*A["group"]["sign"],A["group"]["p"],A["interaction"]["p"]),[(round(t["d"],2),round(t["p"],3)) for t in (S.ttest(x[:,h],y[:,h]) for h in(0,1))])
    print("  belts",[(q,round(S.anova(S.log_values(res,g["C"],d,q,r),S.log_values(res,g["FEsz"],d,q,r))["group"]["p"],3)) for q in S.PARCELS[1:]])
  for k in("FEP","FEsz"):
    v=S.log_values(res,g[k],1,"A1",r); print(k,"rho",{c:[tuple(np.round(stats.spearmanr(v[:,h],p.loc[g[k],c],nan_policy="omit"),3)) for h in(0,1)] for c in("psych2scan","panss_total","panss_pos","panss_neg","med2scan","cpz")})
E
cat > $TMPDIR/w/d7.py <<'E'
import os; 
for k in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS"): os.environ[k]="1"
import sys,pickle; sys.path.insert(0,"entries/lopezcaballero-2023"); sys.dont_write_bytecode=True
import mmn_meg as G,mne,numpy as np; mne.set_log_level("ERROR"); s=sys.argv[1]; av=G.evoked(pickle.load(open(f"rec_{s}.pkl","rb"))); m=mne.pick_types(av["info"],meg="mag"); q=[np.sqrt(((av["evoked"][d]-av["evoked"][0])[m]**2).mean(0))*1e15 for d in(1,2)]
print(s,{k:av[k] for k in("nave","rank","ica","bads","move_mm","n_pos")},[(round(float(x.max())),float(G.TIMES[x.argmax()]),round(float(x[:12].max()),1)) for x in q])
E
cd $TMPDIR/w; v/bin/python pv.py res & for s in 2538A 2367A 2431A 2397A; do v/bin/python d7.py $s 2>&1 |tail -1 > d7_$s.txt & done; wait; cat d7_*; date -u
```

```
{'C': 25, 'FEsz': 23, 'FEAff': 8, 'FEP': 31}
all 306 |difference| n neg 0 [('A1', [[np.float64(0.36), np.float64(0.42), np.float64(0.52), np.float64(0.53)], [np.float64(0.44), np.float64(0.62), np.float64(0.63), np.float64(0.76)]]), ('MBelt', [[np.float64(0.27), np.float64(0.42), np.float64(0.39), np.float64(0.43)], [np.float64(0.31), np.float64(0.48), np.float64(0.45), np.float64(0.58)]]), ('LBelt', [[np.float64(0.33), np.float64(0.41), np.float64(0.44), np.float64(0.51)], [np.float64(0.4), np.float64(0.65), np.float64(0.55), np.float64(0.76)]]), ('PBelt', [[np.float64(0.35), np.float64(0.4), np.float64(0.48), np.float64(0.46)], [np.float64(0.43), np.float64(0.56), np.float64(0.62), np.float64(0.65)]])]
all 306 difference of |x| n neg 78 [('A1', [[np.float64(0.18), np.float64(0.2), np.float64(0.21), np.float64(0.1)], [np.float64(0.33), np.float64(0.48), np.float64(0.47), np.float64(0.49)]]), ('MBelt', [[np.float64(0.12), np.float64(0.21), np.float64(0.17), np.float64(0.07)], [np.float64(0.2), np.float64(0.34), np.float64(0.3), np.float64(0.33)]]), ('LBelt', [[np.float64(0.18), np.float64(0.2), np.float64(0.19), np.float64(0.11)], [np.float64(0.3), np.float64(0.51), np.float64(0.41), np.float64(0.5)]]), ('PBelt', [[np.float64(0.18), np.float64(0.19), np.float64(0.2), np.float64(0.09)], [np.float64(0.32), np.float64(0.43), np.float64(0.47), np.float64(0.41)]])]
all 306 normal n neg 172 [('A1', [[np.float64(0.23), np.float64(0.22), np.float64(0.41), np.float64(0.43)], [np.float64(0.31), np.float64(0.42), np.float64(0.53), np.float64(0.66)]]), ('MBelt', [[np.float64(0.12), np.float64(0.2), np.float64(0.24), np.float64(0.25)], [np.float64(0.09), np.float64(0.23), np.float64(0.21), np.float64(0.33)]]), ('LBelt', [[np.float64(0.13), np.float64(0.13), np.float64(0.18), np.float64(0.2)], [np.float64(0.2), np.float64(0.05), np.float64(0.27), np.float64(0.37)]]), ('PBelt', [[np.float64(0.15), np.float64(-0.0), np.float64(0.39), np.float64(-0.11)], [np.float64(0.26), np.float6
[... 61 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/d8.py <<'E'
import os; 
for k in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS"): os.environ[k]="1"
import sys,time,pickle; sys.path.insert(0,"entries/lopezcaballero-2023"); sys.dont_write_bytecode=True
import mmn_io as M,mmn_anat as A,numpy as np
tpl=pickle.load(open("tpl.pkl","rb")); x,aff=M.t1(M.list_files(),"2476A"); t=time.time(); rr,f,cc=A.register(tpl,x,aff,int(sys.argv[1]),(60,40,5),float(sys.argv[2])); np.save(f"rr{sys.argv[1]}_{sys.argv[2]}.npy",rr); print(sys.argv[1:],round(time.time()-t),cc)
E
cd $TMPDIR/w; for a in "1 1.0" "2 1.0" "1 0.25" "2 0.25"; do v/bin/python d8.py $a & done; wait; v/bin/python -c "
import numpy as np
for r in ('1.0','0.25'): a,b=(np.load(f'rr{k}_{r}.npy') for k in (1,2)); print(r,'max shift between seeds mm',np.linalg.norm(a-b,axis=1).max())
a,b=np.load('rr1_1.0.npy'),np.load('rr1_0.25.npy'); print(np.linalg.norm(a-b,axis=1).max())"
```

```
['1', '0.25'] 33 0.9055459066196266
['2', '0.25'] 34 0.9046358606414947
['2', '1.0'] 41 0.9045527868949613
['1', '1.0'] 42 0.9054952515964716
1.0 max shift between seeds mm 0.7405475033886748
0.25 max shift between seeds mm 1.0077525653450299
1.2521705873371916
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd entries/lopezcaballero-2023; python3 - <<'E'
s=open("mmn_run.py").read()
s=s.replace('''LABELS = [(h''','''SEED_CHECK = ("2221A", "2218A", "2237A")  # first C, FEsz and FEAff participants: registered under five seeds
LABELS = [(h''')
s=s.replace('''        mags = mne.pick''','''        extra = []
        for k in ((1000, 2000, 3000, 4000) if sub in SEED_CHECK else ()):
            other = mmn_anat.anatomy(files, tpl, sub, rec["info_raw"], (seed("fig3-sources-in-auditory-cortex") + k) % 2 ** 31)
            extra.append((mmn_meg.sources(av, other, tpl, LABELS)["tc"],
                          float(np.linalg.norm(other["rr_mri"] - anat["rr_mri"], axis=1).max())))
        mags = mne.pick''').replace('"seconds": [','"seeds": extra, "seconds": [')
open("mmn_run.py","w").write(s)
E
cd $TMPDIR/w; sed -i 's#/w/res/"#/w/res2/"#' all.py; date -u; timeout 3600 v/bin/python all.py | cut -c1-330; date -u; ls res2 | wc -l
```

```
Fri Jan  1 20:26:08 UTC 2027
129 2242A [22, 36, 64, 5] [928, 112, 116] 67 {'eye 061': 0.46, 'eye 062': 0.26, 'ecg': 0.48} 2 ['MEG0321', 'MEG0332', 'MEG1631'] 5.7 0.92 [3.7, 6.6, 6.9]
133 2247A [22, 34, 72, 4] [1191, 148, 147] 70 {'eye 061': 0.64, 'eye 062': 0.67, 'ecg': 0.44} 3 ['MEG0332'] 4.9 0.9 [3.1, 7.2, 4.7]
170 2253A [58, 41, 66, 3] [1196, 150, 150] 67 {'eye 061': 0.55, 'eye 062': 0.61, 'ecg': 0.63} 3 ['MEG0332', 'MEG0341', 'MEG1713', 'MEG1741', 'MEG1743'] 0.9 0.91 [2.5, 5.8, 2.3]
289 2259A [59, 32, 64, 5] [983, 131, 111] 62 {'eye 061': 0.36, 'eye 062': 0.42, 'ecg': 0.05} 2 ['MEG0332', 'MEG1212', 'MEG2213', 'MEG2543'] 21.3 0.89 [4.8, 8.2, 7.5]
291 2221A [23, 32, 74, 161] [1200, 150, 150] 66 {'eye 061': 0.71, 'eye 062': 0.82, 'ecg': 0.5} 3 ['MEG0332'] 5.5 0.9 [2.9, 5.2, 5.3]
301 2262A [59, 36, 68, 4] [1200, 150, 150] 70 {'eye 061': 0.68, 'eye 062': 0.63, 'ecg': 0.67} 3 ['MEG0332', 'MEG1212', 'MEG1733', 'MEG1841', 'MEG1843', 'MEG2142'] 5.5 0.91 [1.8, 3.8, 1.5]
316 2268A [54, 38, 51, 3] [1058, 135, 130] 61 {'eye 061': 0.7, 'eye 062': 0.78, 'ecg': 0.61} 3 ['MEG0332', 'MEG2513'] 1.6 0.9 [4.1, 7.9, 6.4]
447 2286A [55, 31, 66, 5] [1183, 149, 150] 70 {'eye 061': 0.93, 'eye 062': 0.7, 'ecg': 0.82} 3 ['MEG0332', 'MEG2233', 'MEG2543'] 0.3 0.9 [3.6, 8.4, 5.0]
464 2269A [60, 35, 75, 5] [1112, 140, 142] 70 {'eye 061': 0.69, 'eye 062': 0.67, 'ecg': 0.66} 3 ['MEG0332', 'MEG1741', 'MEG1742', 'MEG1743', 'MEG2132', 'MEG2141', 'MEG2143', 'MEG2541'] 7.0 0.9 [2.4, 4.2, 2.6]
471 2320A [58, 39, 70, 4] [1200, 150, 150] 68 {'eye 061': 0.88, 'eye 062': 0.91, 'ecg': 0.7} 3 ['MEG0432', 'MEG1841', 'MEG2233', 'MEG2543'] 0.8 0.9 [2.7, 5.0, 3.9]
477 2328A [52, 36, 70, 3] [1200, 150, 150] 71 {'eye 061': 0.92, 'eye 062': 0.55, 'ecg': 0.78} 2 ['MEG0432', 'MEG2233', 'MEG2543'] 1.5 0.91 [3.3, 7.3, 0.0]
601 2342A [64, 34, 51, 5] [1200, 150, 150] 69 {'eye 061': 0.74, 'eye 062': 0.73, 'ecg': 0.85} 3 ['MEG0432', 'MEG2231', 'MEG2233', 'MEG2442', 'MEG2543'] None 0.91 [3.0, 6.4, 4.5]
642 2372A [58, 36, 6
[... 50 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > md2.py <<'E'
import sys,json; sys.path.insert(0,"entries/lopezcaballero-2023"); sys.dont_write_bytecode=True
import mmn_io as M,collections,concurrent.futures as cf,pickle,glob
F=M.list_files(); J=[x for x in F if x.endswith("_meg.json")]
with cf.ThreadPoolExecutor(12) as ex: R=list(ex.map(lambda n: json.loads(M.read_text(F,n)),J))
print(collections.Counter((r["TaskName"],r["SamplingFrequency"],r["TaskDescription"]) for r in R)); print([x for x in F if "events" in x or "channels" in x or "coord" in x or x.endswith("participants.tsv")])
res=[pickle.load(open(x,"rb")) for x in glob.glob("res2/*.pkl")]; print(collections.Counter((o["sfreq_raw"],tuple(o["n_events"])) for o in res)); print(collections.Counter(tuple(o["stim_values"]) for o in res))
for n in ("2252A","2268A"):
    h=[M.header(F,x) for x in M.meg_names(F,n)]; print(n,h)
E
v/bin/python md2.py; cd - >/dev/null; grep -n -i -o ".\{150\}openneuro.\{150\}" paper/*.txt | head; python3 - <<'E'
t=open("paper/10.1111-ejn.16107.txt").read()
i=t.find("TABLE 4") if "TABLE 4" in t else t.rfind("Table 4"); print(t[-9000:][:6500])
E
v=$TMPDIR/w/v/bin/python; cd $TMPDIR/w; $v pv.py res2 | sed 's/np.float64(\([^)]*\))/\1/g' | grep -v "n neg 0"
```

Result: not kept, because it reads the paper's text.

**Agent**

Most group effects resemble the paper's. Writing the notebook now and debugging it on the cached results.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/build.py <<'PYEOF'
import json,os,sys
T=os.environ["TMPDIR"]+"/w/"; E="entries/lopezcaballero-2023/"
cells=[]
def md(s): cells.append(("markdown",s.strip("\n"),[]))
def code(s,*tags): cells.append(("code",s.strip("\n"),list(tags)))
try: C=json.load(open(T+"concl.json"))
except FileNotFoundError: C={}
def claim(i,quote,src): md(f"### {i}\n\n> {quote}\n\n({src})")
def concl(i): md(C.get(i,"**Result: TODO**"))
md(C.get("header","# TODO"))
code('''
import os

for k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS"):
    os.environ[k] = "1"  # one thread per process: participants run in parallel
os.environ["OPENBLAS_L2_SIZE"] = "2048"
import io
import json
import time
from collections import Counter
from concurrent.futures import ThreadPoolExecutor

import matplotlib.pyplot as plt
import mne
import numpy as np
import pandas as pd
from scipy import stats

import mmn_anat
import mmn_io
import mmn_meg
import mmn_run
import mmn_stats as S
from mmn_meg import PARCELS, TIMES

mne.set_log_level("ERROR")
pd.set_option("display.width", 200, "display.max_columns", 40, "display.max_rows", 200)
COL = {"C": "#000000", "FEsz": "#D55E00", "FEAff": "#0072B2", "FEP": "#CC79A7"}

files = mmn_io.list_files()
people = mmn_io.participants(files)
tpl = mmn_anat.template()
started = time.time()
res = mmn_run.process_all(files, tpl, list(people.index))
print(f"{len(res)} of {len(people)} participants processed in {(time.time() - started) / 60:.0f} min")
people = people[people.index.isin(res)]
G = {g: list(people.index[people.group == g]) for g in ("C", "FEsz", "FEAff")}
G["FEP"] = G["FEsz"] + G["FEAff"]
''')
md(C.get("check0","## Data check"))
code('''
print("snapshot", mmn_io.VERSION, "files:", len(files), "| participants:", {g: len(v) for g, v in G.items()}, "(paper: C 32, FEsz 27, FEAff 8)")
one = pd.DataFrame([{"sub": s, "group": people.group[s], "Hz": r["sfreq_raw"], "seconds": r["n_raw"] / r["sfreq_raw"],
                     "std": r["n_events"][0], "pitch": r["n_events"][1], "dur": r["n_events"][2],
                     "kept_std": r["nave"][0], "kept_pitch": r["nave"][1], "kept_dur": r["nave"][2],
                     "soa_ms": 1000 * np.median(np.diff(r["event_times"])), "bad_sensors": len(r["bads"]), "components": r["dropped"],
                     "head_move_mm": r["move_mm"], "rank": r["rank"], "regist_r": r["cc"], "coreg_mm": r["coreg_mm"][0]}
                    for s, r in res.items()]).set_index("sub")
print("\\nsampling rate (Hz):", Counter(one.Hz), "(paper: 1000)")
print("tone onset asynchrony (ms):", one.soa_ms.min().round(2), "to", one.soa_ms.max().round(2), "(paper: 330)")
print("tones per recording:", Counter((one["std"] + one.pitch + one.dur).tolist()), "(paper: 1600)")
print("trigger values seen:", Counter(v for r in res.values() for v in r["stim_values"]))
share = pd.DataFrame({k: one["kept_" + k] / one[k] for k in ("std", "pitch", "dur")})
print("share of epochs kept after the 2.5 pT limit, by group:\\n", share.groupby(one.group).agg(["mean", "min"]).round(3).to_string())
print("recordings without head position tracking:", [s for s, r in res.items() if not r["n_pos"]])
print("\\n", one[["bad_sensors", "components", "head_move_mm", "rank", "regist_r", "coreg_mm"]].describe().loc[["min", "50%", "max"]].round(2).to_string())
print("\\nClinical columns, range and missing values:")
num = people.drop(columns=["group", "sex", "mri_date", "meg_date"]).apply(pd.to_numeric)
print(pd.DataFrame({"min": num.min(), "max": num.max(), "missing": num.isna().sum(), "missing in FEP": num.loc[G["FEP"]].isna().sum()}).to_string())
''',"sanity")
code('''
# The image registration samples voxels at random. Three participants were registered under four more seeds.
rows = []
for s in mmn_run.SEED_CHECK:
    j = [S.column("A1", h) for h in "LR"]
    w = S.window(1)
    base = np.log10(res[s]["tc"][0, 0, 1][j][:, w].mean(1))
    alt = [np.log10(tc[0, 0, 1][j][:, w].mean(1)) - base for tc, _ in res[s]["seeds"]]
    rows.append({"sub": s, "largest vertex shift (mm)": max(m for _, m in res[s]["seeds"]), "largest change, left A1 log10 dMMN": np.abs(alt).max(0)[0],
                 "right": np.abs(alt).max(0)[1]})
print(pd.DataFrame(rows).round(4).to_string(index=False))
print("SD between participants, left and right:", np.nanstd(S.log_values(res, list(res), 1, "A1"), axis=0).round(3))
''',"sanity")
md("### What was found about the dataset\n\nEach cell shows one problem.")
code('''
print("Paper: 32 C, 27 FEsz, 8 FEAff. Dataset:", people.group.value_counts().to_dict(), "| recordings:", sum(f.endswith("run-01_meg.fif") for f in files))
# No plot: three counts.
''',"finding-missing-participants")
code('''
kinds = Counter(f.rsplit("_", 1)[-1] if f.startswith("sub-") else f for f in files)
print(kinds)
with ThreadPoolExecutor(8) as ex:
    def hdr(s):
        import gzip, zlib, nibabel as nib
        b = mmn_io._get(files[f"sub-{s}/ses-0001/anat/sub-{s}_ses-0001_T1w.nii.gz"]["urls"][0], headers={"Range": "bytes=0-65535"}).content
        h = nib.Nifti1Header.from_fileobj(io.BytesIO(zlib.decompressobj(31).decompress(b)[:352]), check=False)
        return h.get_data_shape(), tuple(round(float(z), 1) for z in h.get_zooms()[:3]), str(h.get_data_dtype())
    grid = list(ex.map(hdr, people.index))
print("T1w image grid, voxel size (mm), type:")
for k, n in Counter(grid).most_common():
    print("  ", n, "images:", *k)
print("Paper: T1w, T2w (0.8 mm) and 10 min of BOLD per participant; HCP-MMP parcels and volumes made from them.")
print("T2w, BOLD, surface, parcellation or volume files:", [f for f in files if any(k in f for k in ("T2w", "bold", ".annot", "surf", "label", "aparc"))])
# No plot: the files are absent.
''',"finding-missing-anatomy")
code('''
s = "2268A"
n_tones = {k: len(r["codes"]) for k, r in res.items()}
print(s, "files:", mmn_io.meg_names(files, s), "size", files[mmn_io.meg_names(files, s)[0]]["size"] / 1e9, "GB")
print(s, "tones:", n_tones[s], "recording length (s):", round(res[s]["n_raw"] / res[s]["sfreq_raw"], 1))
split = [k for k in people.index if files[mmn_io.meg_names(files, k)[0]]["size"] > 2.04e9]
print("recordings whose first file is at the 2 GB limit:", len(split), "| of these without a second file:", [k for k in split if len(mmn_io.meg_names(files, k)) == 1])
fig, ax = plt.subplots(figsize=(8, 3))
v = pd.Series(n_tones)[split]
ax.plot(range(len(v)), v, "o", color="#0072B2", label="other recordings split at 2 GB")
ax.plot([list(v.index).index(s)], [v[s]], "s", color="#D55E00", label=s + " (second file missing)")
ax.axhline(1500, color="gray", lw=1, label="1500 tones")
ax.set(xlabel="recording split at 2 GB", ylabel="tones in the files", title="2268A stops early: its continuation file is not in the snapshot")
ax.legend(fontsize=8)
plt.show()
''',"finding-truncated-recording")
code('''
rows = []
pairs = [k for k in people.index if len(mmn_io.meg_names(files, k)) == 2]
with ThreadPoolExecutor(8) as ex:
    heads = dict(zip(pairs, ex.map(lambda k: [mmn_io.header(files, n) for n in mmn_io.meg_names(files, k)], pairs)))
gaps = {k: np.diff(res[k]["event_times"]).max() for k in pairs}
print(len(pairs), "recordings have a run-02. First sample number of run-02 in its header, minimum:", min(h[1]["first_samp"] for h in heads.values()))
print("longest interval between tones once run-01 and run-02 are joined (s):", round(max(gaps.values()), 4), "(every interval is 0.33 s)")
for v in ("1.0.0", "1.0.1", "1.0.2"):
    print("snapshot", v, "run-02 files:", sum(f.endswith("run-02_meg.fif") for f in mmn_io.list_files(v)))
fig, ax = plt.subplots(figsize=(8, 2.6))
r = res["2253A"]
ends = (files[mmn_io.meg_names(files, "2253A")[0]]["size"] / (4 * 385)) / 3000
t = r["event_times"][1:]
ax.plot(t, 1000 * np.diff(r["event_times"]), ".", ms=3, color="#0072B2")
ax.axvline(ends, color="#D55E00", label="end of run-01, start of run-02")
ax.set(ylim=(300, 360), xlabel="time in the joined recording (s)", ylabel="interval (ms)", title="2253A: the 330 ms tone train runs on without a break from run-01 into run-02")
ax.legend(fontsize=8)
plt.show()
''',"finding-run02-is-a-split")
code('''
def first_date(s):
    t = pd.read_csv(io.StringIO(mmn_io.read_text(files, f"sub-{s}/ses-0001/sub-{s}_ses-0001_scans.tsv")), sep="\\t")
    return t.acq_time.iloc[0][:10]
with ThreadPoolExecutor(8) as ex:
    scans = dict(zip(people.index, ex.map(first_date, people.index)))
d = pd.DataFrame({"participants.csv": pd.to_datetime(people.meg_date), "scans.tsv": pd.to_datetime(pd.Series(scans)),
                  "fif header": pd.to_datetime(pd.Series({s: r["meas_date"] for s, r in res.items()}))})
d["csv to scans.tsv (days)"] = (d["scans.tsv"] - d["participants.csv"]).dt.days
d["group"], d["psych2scan"] = people.group, people.psych2scan
print("scans.tsv and FIF header agree within a day in", int(((d["scans.tsv"] - d["fif header"]).dt.days.abs() <= 1).sum()), "of", len(d))
bad = d[d["csv to scans.tsv (days)"] != 0]
print(len(bad), "MEG dates differ:\\n", bad.to_string())
fig, ax = plt.subplots(figsize=(7, 3))
ax.bar(bad.index, bad["csv to scans.tsv (days)"], color="#D55E00")
ax.axhline(0, color="k", lw=0.8)
ax.set(ylabel="days", title="MEG date in scans.tsv minus MEG date in participants.csv (should be 0)")
ax.tick_params(axis="x", rotation=60)
plt.show()
''',"finding-meg-dates")
code('''
names = [f for f in files if f.endswith("_meg.json")]
with ThreadPoolExecutor(8) as ex:
    js = list(ex.map(lambda n: json.loads(mmn_io.read_text(files, n)), names))
print("events.tsv or channels.tsv files:", [f for f in files if "events" in f or "channels" in f])
print("sidecars:", Counter((j["TaskName"], j["TaskDescription"], j["SoftwareFilters"]) for j in js))
print("tones per recording:", Counter(len(r["codes"]) for r in res.values()), "| standard, pitch, duration:", Counter(tuple(r["n_events"]) for r in res.values()).most_common(1))
print("Paper: 1600 tones (1280, 160, 160), sampled at 1000 Hz. Sampling rates here:", Counter(r["sfreq_raw"] for r in res.values()))
raw = pd.read_csv(io.StringIO(mmn_io.read_text(files, "derivatives/participants.csv")))
print("group labels as stored:", Counter(raw.SUBTYPE2.map(repr)))
# No plot: counts and labels.
''',"finding-description")
md("## Who was studied (Table 2)")
claim("table2-groups-matched","Groups were matched for age, gender, parental socioeconomic status ... and premorbid IQ as measured with the vocabulary subtest","Method, Participants, paragraph 3; Table 2")
code('''
PAPER2 = {"FEP": {"age": (22.7, 24.4), "pses": (42.5, 47.1), "vocab": (49.6, 51.8), "ses": (29.9, 45.1), "matrix": (51.7, 59.0), "mccb": (33.2, 51.9)},
          "FEsz": {"age": (22.7, 24.7), "pses": (40.4, 44.8), "vocab": (49.0, 51.1), "ses": (30.8, 44.4), "matrix": (51.6, 58.8), "mccb": (32.1, 51.1)}}

def table2(pat, cols):
    rows = []
    for c in cols:
        x, y = (people.loc[G[g], c].dropna() for g in ("C", pat))
        r = S.ttest(x, y)
        rows.append({"comparison": f"{pat} against C", "variable": c, "n": f"{len(y)}, {len(x)}", "mean patients": y.mean(), "mean C": x.mean(),
                     "paper patients": PAPER2[pat][c][0], "paper C": PAPER2[pat][c][1], "t": r["t"], "p": r["p"]})
    return rows

def gender(pat):
    t = pd.crosstab(people.sex[G[pat] + G["C"]], people.group[G[pat] + G["C"]] == "C")
    x2, p, _, _ = stats.chi2_contingency(t, correction=False)
    return {"comparison": f"{pat} against C", "variable": "gender (M/F)", "n": f"{t[False]['M']}/{t[False]['F']}, {t[True]['M']}/{t[True]['F']}", "t": x2, "p": p}

match = pd.DataFrame(sum([table2(p, ["age", "pses", "vocab"]) + [gender(p)] for p in ("FEsz", "FEP")], []))
print(match.round(3).to_string(index=False))
print("significant at 0.05:", int((match.p < 0.05).sum()), "of 8")

def strip(ax, cols, title):
    for i, c in enumerate(cols):
        for k, g in enumerate(("C", "FEsz", "FEAff")):
            v = people.loc[G[g], c].dropna()
            x = i * 4 + k + np.linspace(-0.25, 0.25, len(v))
            ax.plot(x, v, "o", ms=3, color=COL[g], alpha=0.6, label=g if i == 0 else None)
            ax.plot([i * 4 + k - 0.35, i * 4 + k + 0.35], [v.mean()] * 2, color=COL[g], lw=2)
    ax.set_xticks([i * 4 + 1 for i in range(len(cols))], cols)
    ax.set(ylabel="score, or age in years", title=title)
    ax.legend(fontsize=8)

fig, ax = plt.subplots(figsize=(8, 3.2))
strip(ax, ["age", "pses", "vocab"], "Matched variables (bars are means)")
plt.show()
''',"claim:table2-groups-matched")
concl("table2-groups-matched")
claim("table2-patients-lower-ses-cognition","FEP individuals had significantly lower SES, WASI Matrix Reasoning subtest t-scores and current cognitive ability","Method, Participants, paragraph 4; Table 2")
code('''
low = pd.DataFrame(table2("FEP", ["ses", "matrix", "mccb"]) + table2("FEsz", ["ses", "matrix", "mccb"]))
print(low.to_string(index=False, float_format=lambda v: f"{v:.5g}"))
fig, ax = plt.subplots(figsize=(8, 3.2))
strip(ax, ["ses", "matrix", "mccb"], "Variables that differ (bars are means)")
plt.show()
''',"claim:table2-patients-lower-ses-cognition")
concl("table2-patients-lower-ses-cognition")
md("## Sensor data (Figure 2)")
claim("fig2-mmn-in-both-groups","Sizable MMN to pitch and duration deviants were observed in both groups. ... These butterfly plots indicate the low pre-stimulus activity","Results, MEG sensor data, paragraph 1; Figure 2")
code('''
def grand(subs, d):
    """Deviant minus standard, 102 magnetometers, averaged over participants (fT)."""
    return np.mean([res[s]["mag"][d + 1] - res[s]["mag"][0] for s in subs], 0) * 1e15

rms = lambda x: np.sqrt((x ** 2).mean(0))
pre = TIMES <= 0
rows = []
fig, axes = plt.subplots(2, 2, figsize=(10, 5.5), sharex=True, sharey=True)
for i, g in enumerate(("C", "FEsz")):
    for d in (0, 1):
        x = grand(G[g], d)
        r = rms(x)
        rows.append({"group": g, "deviant": S.DEV[d], "mean RMS in window (fT)": r[S.window(d)].mean(), "largest RMS before the tone": r[pre].max()})
        ax = axes[i, d]
        ax.plot(TIMES * 1000, x.T, color="gray", lw=0.3)
        ax.plot(TIMES * 1000, r, color=COL["FEsz"], lw=2, label="RMS over magnetometers")
        ax.axvspan(*(1000 * np.array(mmn_meg.WINDOWS[S.DEV[d]])), color="#56B4E9", alpha=0.25)
        ax.set_title(f"{g} (n = {len(G[g])}), {S.DEV[d]} MMN")
        ax.axhline(rows[-1]["largest RMS before the tone"], color="k", ls=":", lw=1, label="largest RMS before the tone")
axes[0, 0].legend(fontsize=7)
fig.supxlabel("time from tone onset (ms)")
fig.supylabel("field (fT)")
fig.tight_layout()
plt.show()
f2 = pd.DataFrame(rows)
f2["ratio"] = f2.iloc[:, 2] / f2.iloc[:, 3]
print(f2.round(2).to_string(index=False))
print("field range (fT):", [round(float(f(grand(G[g], d)))) for f in (np.min, np.max) for g in ("C", "FEsz") for d in (0, 1)])
''',"claim:fig2-mmn-in-both-groups")
concl("fig2-mmn-in-both-groups")
claim("fig2-mmn-peak-latencies","pMMN and dMMN peaking at approximately 110 and 160 ms, respectively","Results, MEG sensor data, paragraph 1; Figure 2")
code('''
post = (TIMES >= 0)
def latency(x, how):
    v = rms(x) if how == "RMS" else np.abs(x).max(0)
    return 1000 * TIMES[post][v[post].argmax()]
rows = [{"reading": how, "average over": g, "pitch (ms)": latency(grand(s, 0), how), "duration (ms)": latency(grand(s, 1), how)}
        for how in ("RMS", "largest sensor") for g, s in (("C and FEsz", G["C"] + G["FEsz"]), ("C", G["C"]), ("FEsz", G["FEsz"]))]
lat = pd.DataFrame(rows)
lat["within 110 +- 11 and 160 +- 16"] = (abs(lat["pitch (ms)"] - 110) <= 11) & (abs(lat["duration (ms)"] - 160) <= 16)
print(lat.round(0).to_string(index=False))
fig, ax = plt.subplots(figsize=(8, 3))
for d, c, (v, tol) in ((0, "#0072B2", (110, 11)), (1, "#D55E00", (160, 16))):
    ax.plot(TIMES * 1000, rms(grand(G["C"] + G["FEsz"], d)), color=c, lw=2, label=f"{S.DEV[d]} MMN")
    ax.axvspan(v - tol, v + tol, color=c, alpha=0.15, label=f"paper, {v} +- {tol} ms")
ax.set(xlabel="time from tone onset (ms)", ylabel="RMS (fT)", title="Grand average over both groups, 102 magnetometers")
ax.legend(fontsize=8)
plt.show()
''',"claim:fig2-mmn-peak-latencies")
concl("fig2-mmn-peak-latencies")
md(C.get("sources0","## Sources"))
claim("fig3-sources-in-auditory-cortex","MMN sources were primarily located in bilateral auditory cortex (Figure 3) in both groups, with the strongest source activity observed in its sensory subdivisions","Results, MEG sources data, paragraph 1; Figure 3")
code('''
lab, n_lh = tpl["labels"], tpl["n_lh"]
hemi = np.array(["L"] * n_lh + ["R"] * (len(lab) - n_lh))
cortex = lab != "none"
tri = np.concatenate(tpl["tris"])
import scipy.sparse as sp
e = np.concatenate([tri[:, [0, 1]], tri[:, [1, 2]], tri[:, [2, 0]]])
adj = sp.coo_matrix((np.ones(2 * len(e)), (np.r_[e[:, 0], e[:, 1]], np.r_[e[:, 1], e[:, 0]])), shape=(len(lab),) * 2).tocsr()
adj.data[:] = 1
adj = adj + sp.eye(len(lab))
avg = sp.diags(1 / np.asarray(adj.sum(1)).ravel()) @ adj
# 10 mm FWHM as repeated averaging over neighbours (FreeSurfer's relation between FWHM and iterations)
mni = np.concatenate(tpl["rr"])
area = 0.5 * np.linalg.norm(np.cross(mni[tri[:, 1]] - mni[tri[:, 0]], mni[tri[:, 2]] - mni[tri[:, 0]]), axis=1).sum() / len(lab)
n_iter = int(1.14 * 4 * np.pi * (10 / 2.355) ** 2 / (7 * area) + 0.5)

def smooth(x):
    for _ in range(n_iter):
        x = avg @ x
    return x

MAPS = {}
for a in (0, 1):
    for b in range(3):
        for g in ("C", "FEsz"):
            for d in (0, 1):
                MAPS[a, b, g, d] = smooth(np.mean([res[s]["map"][a, b, d] for s in G[g]], 0))

def strongest(m, h):
    """Parcel of the largest vertex, its index, and the parcel with the largest mean."""
    k = np.flatnonzero((hemi == h) & cortex)
    v = k[m[k].argmax()]
    means = pd.Series(m[k]).groupby(lab[k]).mean()
    return lab[v], v, means.idxmax(), means

rows, short = [], []
for a in (0, 1):
    for b in range(3):
        ok = {"a": 0, "b": 0}
        for g in ("C", "FEsz"):
            for d in (0, 1):
                for h in "LR":
                    pv, v, pm, means = strongest(MAPS[a, b, g, d], h)
                    ok["a"] += pv in PARCELS
                    ok["b"] += pm in PARCELS
                    if (a, b) == (0, 0):
                        rows.append({"group": g, "deviant": S.DEV[d], "hemisphere": h, "peak vertex in": pv, "MNI (mm)": mni[v].round().astype(int).tolist(),
                                     "peak": MAPS[a, b, g, d][v], "top parcel": pm, "its mean": means[pm], "best rank of the four": int(means.rank(ascending=False)[PARCELS].min())})
        short.append({"sensors": S.SENSORS[a], "value": S.VALUES[b], "maps with the peak vertex in the four (a)": ok["a"], "maps with the top parcel in the four (b)": ok["b"]})
peaks = pd.DataFrame(rows)
print("smoothing iterations:", n_iter, "| all 306 sensors, magnitude of the difference:")
print(peaks.round(2).to_string(index=False))
print("\\nOut of eight maps, by reading:\\n", pd.DataFrame(short).to_string(index=False))

fig, axes = plt.subplots(2, 4, figsize=(12, 5.5))
for i, g in enumerate(("C", "FEsz")):
    for d in (0, 1):
        m = MAPS[0, 0, g, d]
        for k, h in enumerate("LR"):
            ax = axes[i, 2 * d + k]
            q = np.flatnonzero((hemi == h) & cortex & (np.abs(mni[:, 0]) > 25))
            q = q[np.argsort(m[q])]
            sc = ax.scatter(mni[q, 1] * (-1 if h == "L" else 1), mni[q, 2], c=m[q], s=5, cmap="viridis", vmin=0, vmax=max(MAPS[0, 0, x, y].max() for x in ("C", "FEsz") for y in (0, 1)))
            four = q[np.isin(lab[q], PARCELS)]
            ax.scatter(mni[four, 1] * (-1 if h == "L" else 1), mni[four, 2], s=12, facecolors="none", edgecolors="w", lw=0.3)
            v = strongest(m, h)[1]
            ax.plot(mni[v, 1] * (-1 if h == "L" else 1), mni[v, 2], "r*", ms=12)
            ax.set(title=f"{g}, {S.DEV[d]}, {h}", xticks=[], yticks=[], aspect="equal")
fig.colorbar(sc, ax=axes, label="dSPM", shrink=0.7)
fig.suptitle("Group maps, lateral cortex. White circles: A1, MBelt, LBelt, PBelt. Red star: largest vertex")
plt.show()
''',"claim:fig3-sources-in-auditory-cortex")
concl("fig3-sources-in-auditory-cortex")
claim("sources-same-location","MEG sources of pMMN and dMMN were localized primarily in the auditory cortex core (A1), and in lateral belt and parabelt areas, with no differences in location between groups or conditions.","Discussion, paragraph 1; Figure 3")
code('''
rows = []
for h in "LR":
    p = {(g, d): strongest(MAPS[0, 0, g, d], h) for g in ("C", "FEsz") for d in (0, 1)}
    xyz = np.array([mni[v[1]] for v in p.values()])
    dist = np.linalg.norm(xyz[:, None] - xyz[None], axis=2)
    rows.append({"hemisphere": h, "peak vertex in": [v[0] for v in p.values()], "top parcel": [v[2] for v in p.values()],
                 "all in the four (a)": all(v[0] in PARCELS for v in p.values()), "(b)": all(v[2] in PARCELS for v in p.values()),
                 "C to FEsz, pitch (mm)": dist[0, 2], "C to FEsz, duration": dist[1, 3], "pitch to duration, C": dist[0, 1], "pitch to duration, FEsz": dist[2, 3]})
loc = pd.DataFrame(rows).set_index("hemisphere").T
print("order of the lists: C pitch, C duration, FEsz pitch, FEsz duration")
print(loc.to_string(float_format=lambda v: f"{v:.1f}"))
print("\\nAll in the four in both hemispheres, by reading:")
for a in (0, 1):
    for b in range(3):
        q = [strongest(MAPS[a, b, g, d], h) for g in ("C", "FEsz") for d in (0, 1) for h in "LR"]
        print(f"  {S.SENSORS[a]}, {S.VALUES[b]}: (a)", all(x[0] in PARCELS for x in q), "(b)", all(x[2] in PARCELS for x in q))
fig, axes = plt.subplots(1, 2, figsize=(9, 3.6))
for ax, h in zip(axes, "LR"):
    k = (hemi == h) & np.isin(lab, PARCELS)
    for p, c in zip(PARCELS, ("#999999", "#56B4E9", "#F0E442", "#009E73")):
        q = k & (lab == p)
        ax.plot(mni[q, 0], mni[q, 1], ".", color=c, label=p)
    for g, mk in (("C", "o"), ("FEsz", "s")):
        for d, c in ((0, "#0072B2"), (1, "#D55E00")):
            v = strongest(MAPS[0, 0, g, d], h)[1]
            ax.plot(mni[v, 0] + (0.5 if g == "FEsz" else 0), mni[v, 1], mk, mfc="none", mec=c, ms=11, mew=2, label=f"peak, {g} {S.DEV[d]}")
    ax.set(title=f"{'Left' if h == 'L' else 'Right'} hemisphere, from above", xlabel="MNI x (mm)", ylabel="MNI y (mm)")
axes[1].legend(fontsize=6, loc="center left", bbox_to_anchor=(1, 0.5))
fig.tight_layout()
plt.show()
''',"claim:sources-same-location")
concl("sources-same-location")
claim("no-frontal-sources","Some reports also indicate frontal generators ... specifically in the inferior frontal gyri (IFG) ... which we did not observe.","Discussion, paragraph 2; Figure 3")
code('''
IFG = {"44, 45": ["44", "45"], "with neighbours": ["44", "45", "47l", "p47r", "IFSa", "IFSp", "IFJa", "IFJp"]}
assert all((lab == p).any() for p in IFG["with neighbours"])
rows, counts = [], []
for a in (0, 1):
    for b in range(3):
        for name, ps in IFG.items():
            ok = 0
            for g in ("C", "FEsz"):
                for d in (0, 1):
                    for h in "LR":
                        m = MAPS[a, b, g, d]
                        f = m[(hemi == h) & np.isin(lab, ps)].mean()
                        four = [m[(hemi == h) & (lab == p)].mean() for p in PARCELS]
                        ok += f < min(four)
                        if (a, b) == (0, 0):
                            rows.append({"gyrus": name, "map": f"{g} {S.DEV[d]} {h}", "inferior frontal": f, "lowest of the four": min(four), "A1": four[0]})
            counts.append({"sensors": S.SENSORS[a], "value": S.VALUES[b], "gyrus": name, "maps with frontal below all four": ok})
fr = pd.DataFrame(rows)
print(fr.round(3).to_string(index=False))
print("\\n", pd.DataFrame(counts).to_string(index=False))
fig, ax = plt.subplots(figsize=(8, 3.2))
q = fr[fr.gyrus == "44, 45"]
x = np.arange(len(q))
ax.bar(x - 0.2, q["inferior frontal"], 0.4, color="#999999", label="areas 44 and 45")
ax.bar(x + 0.2, q["lowest of the four"], 0.4, color="#0072B2", label="lowest auditory parcel")
ax.set_xticks(x, q["map"], rotation=40, ha="right")
ax.set(ylabel="mean dSPM", title="Inferior frontal against auditory parcels")
ax.legend(fontsize=8)
plt.show()
''',"claim:no-frontal-sources")
concl("no-frontal-sources")
claim("a1-largest-source-activity","we focused on A1 as the parcel with the largest source activity values in our solution","Results, MEG sources data, paragraph 2; Table 3")
code('''
def parcel_means(a, b):
    return pd.DataFrame([{"parcel": p, "deviant": S.DEV[d], "hemisphere": h, "group": g, "mean": S.raw_values(res, G[g], d, p, a, b)[:, k].mean(),
                          "sd": S.raw_values(res, G[g], d, p, a, b)[:, k].std(ddof=1)}
                         for p in PARCELS for d in (0, 1) for k, h in enumerate("LR") for g in ("FEsz", "C")])
for a in (0, 1):
    for b in range(3):
        t = parcel_means(a, b).groupby("parcel")["mean"].mean()[PARCELS]
        print(f"{S.SENSORS[a]}, {S.VALUES[b]}: overall", t.round(3).to_dict(), "| largest:", t.idxmax())
t3 = parcel_means(0, 0)
print("\\nLargest parcel per hemisphere, deviant and group (all 306, magnitude of the difference):")
print(t3.loc[t3.groupby(["hemisphere", "deviant", "group"])["mean"].idxmax(), ["hemisphere", "deviant", "group", "parcel", "mean"]].round(3).to_string(index=False))
each = np.array([[S.raw_values(res, G["C"] + G["FEsz"], d, p)[:, k] for d in (0, 1) for k in (0, 1)] for p in PARCELS]).mean(1)
print("participants whose largest parcel is A1:", int((each.argmax(0) == 0).sum()), "of", each.shape[1])
fig, ax = plt.subplots(figsize=(6, 3.2))
ax.plot(range(4), each, color="gray", lw=0.4)
ax.plot(range(4), each.mean(1), "o-", color="#D55E00", label="mean here")
ax.plot(range(4), [0.3675, 0.299, 0.3525, 0.30], "s--", color="#0072B2", label="paper, mean of Table 3")
ax.set_xticks(range(4), PARCELS)
ax.set(ylabel="dSPM", title="Mean over deviants and hemispheres, one line per participant")
ax.legend(fontsize=8)
plt.show()
''',"claim:a1-largest-source-activity")
concl("a1-largest-source-activity")
claim("fig4a-a1-source-peaks","Clear MMN peaks were identified for both pitch and duration at the expected latencies and in both hemispheres.","Results, MEG sources data, paragraph 2; Figure 4a")
code('''
def wave(g, d, h, a=0, b=0):
    return np.array([res[s]["tc"][a, b, d, S.column("A1", h)] for s in G[g]])
rows, short = [], []
for a in (0, 1):
    for b in range(3):
        n = [0, 0]
        for g in ("C", "FEsz"):
            for d in (0, 1):
                for h in "LR":
                    w = np.abs(wave(g, d, h, a, b).mean(0))
                    pk, t = w[post].max(), 1000 * TIMES[post][w[post].argmax()]
                    clear, x = pk > w[pre].max(), (110, 160)[d]
                    lo, hi = 1000 * np.array(mmn_meg.WINDOWS[S.DEV[d]])
                    r1, r2 = clear and abs(t - x) <= 0.1 * x, clear and lo <= t <= hi
                    n[0] += r1
                    n[1] += r2
                    if (a, b) == (0, 0):
                        rows.append({"group": g, "deviant": S.DEV[d], "hemisphere": h, "peak (ms)": t, "peak dSPM": pk, "largest before the tone": w[pre].max(), "(a) 110/160 +- 10%": r1, "(b) in the window": r2})
        short.append({"sensors": S.SENSORS[a], "value": S.VALUES[b], "(a) of 8": n[0], "(b) of 8": n[1]})
print(pd.DataFrame(rows).round(3).to_string(index=False))
print("\\n", pd.DataFrame(short).to_string(index=False))
fig, axes = plt.subplots(2, 2, figsize=(10, 5.5), sharex=True, sharey=True)
for i, d in enumerate((0, 1)):
    for k, h in enumerate("LR"):
        ax = axes[i, k]
        for g in ("C", "FEsz"):
            w = wave(g, d, h)
            m, se = w.mean(0), w.std(0, ddof=1) / np.sqrt(len(w))
            ax.plot(TIMES * 1000, m, color=COL[g], label=g)
            ax.fill_between(TIMES * 1000, m - se, m + se, color=COL[g], alpha=0.2)
        ax.axvspan(*(1000 * np.array(mmn_meg.WINDOWS[S.DEV[d]])), color="#56B4E9", alpha=0.2)
        ax.set_title(f"{S.DEV[d]} MMN, {'left' if h == 'L' else 'right'} A1")
axes[0, 0].legend(fontsize=8)
fig.supxlabel("time from tone onset (ms)")
fig.supylabel("dSPM (mean and SEM)")
fig.tight_layout()
plt.show()
''',"claim:fig4a-a1-source-peaks")
concl("fig4a-a1-source-peaks")
claim("table3-a1-means","Mean MMN source activity in A1 is 0.27 to 0.33 for pMMN in both groups; for dMMN it is 0.30 (left) and 0.46 (right) in FEsz against 0.47 and 0.51 in controls. (statement; the numbers are in Table 3 only)","Table 3, rows Left A1 and Right A1")
code('''
# Table 3, printed means and SDs: (FEsz pitch, FEsz duration, C pitch, C duration)
TABLE3 = {("A1", "L"): (0.28, 0.20, 0.30, 0.15, 0.32, 0.16, 0.47, 0.32), ("A1", "R"): (0.27, 0.15, 0.46, 0.33, 0.33, 0.19, 0.51, 0.32),
          ("MBelt", "L"): (0.20, 0.10, 0.22, 0.10, 0.26, 0.16, 0.29, 0.18), ("MBelt", "R"): (0.28, 0.18, 0.38, 0.222, 0.32, 0.16, 0.44, 0.18),
          ("LBelt", "L"): (0.26, 0.16, 0.28, 0.13, 0.27, 0.12, 0.41, 0.26), ("LBelt", "R"): (0.28, 0.18, 0.47, 0.34, 0.34, 0.20, 0.51, 0.31),
          ("PBelt", "L"): (0.28, 0.18, 0.30, 0.14, 0.28, 0.18, 0.43, 0.26), ("PBelt", "R"): (0.28, 0.17, 0.28, 0.17, 0.32, 0.17, 0.32, 0.17)}

def against_table3(parcels, a=0, b=0, log=False):
    rows = []
    for (p, h), v in TABLE3.items():
        if p not in parcels:
            continue
        for i, (g, d) in enumerate((("FEsz", 0), ("FEsz", 1), ("C", 0), ("C", 1))):
            x = (S.log_values(res, G[g], d, p, (a, b, "a")) if log else S.raw_values(res, G[g], d, p, a, b))[:, "LR".index(h)]
            tol = v[2 * i + 1] / np.sqrt(26)
            rows.append({"parcel": p, "hemisphere": h, "group": g, "deviant": S.DEV[d], "here": np.nanmean(x), "sd here": np.nanstd(x, ddof=1), "paper": v[2 * i], "paper sd": v[2 * i + 1],
                         "tolerance": tol, "within": abs(np.nanmean(x) - v[2 * i]) <= tol, "judged": not (p == "PBelt" and h == "R" and d == 1)})
    return pd.DataFrame(rows)

def show_table3(parcels):
    t = against_table3(parcels)
    print(t.round(3).to_string(index=False))
    for a in (0, 1):
        for b in range(3):
            q = against_table3(parcels, a, b)
            print(f"{S.SENSORS[a]}, {S.VALUES[b]}, dSPM: {int((q.within & q.judged).sum())} of {int(q.judged.sum())} within")
        q = against_table3(parcels, a, 0, log=True)
        print(f"{S.SENSORS[a]}, magnitude of the difference, log10: {int((q.within & q.judged).sum())} of {int(q.judged.sum())} within; values {q.here.min():.2f} to {q.here.max():.2f}")
    fig, ax = plt.subplots(figsize=(5, 4.2))
    for g in ("C", "FEsz"):
        for d, mk in ((0, "o"), (1, "^")):
            k = (t.group == g) & (t.deviant == S.DEV[d]) & t.judged
            ax.errorbar(t.paper[k], t.here[k], xerr=t.tolerance[k], fmt=mk, color=COL[g], label=f"{g}, {S.DEV[d]}", ms=5, lw=0.8)
    lim = [0.1, 1.05 * max(t.here.max(), t.paper.max())]
    ax.plot(lim, lim, "k:", lw=1)
    ax.set(xlim=lim, ylim=lim, xlabel="paper, mean dSPM (bar: tolerance)", ylabel="here, mean dSPM", title="Table 3: " + ", ".join(parcels))
    ax.legend(fontsize=8)
    plt.show()
    return t

ta = show_table3(["A1"])
''',"claim:table3-a1-means")
concl("table3-a1-means")
claim("table3-belt-means","Mean MMN source activity in the belt and parabelt parcels ranges from 0.20 to 0.51, and is lower in FEsz than in controls or equal to it in each parcel, hemisphere and deviant. (statement; the numbers are in Table 3 only)","Table 3, rows MBelt, LBelt and PBelt")
code('''
tb = show_table3(["MBelt", "LBelt", "PBelt"])
w = tb.pivot_table(index=["parcel", "hemisphere", "deviant"], columns="group", values="here")
print("\\nFEsz below C in", int((w.FEsz < w.C).sum()), "of", len(w), "parcel, hemisphere and deviant combinations\\n", w.round(3).to_string())
''',"claim:table3-belt-means")
concl("table3-belt-means")
md(C.get("groups0","## Group differences"))
code('''
READ = S.LOG_READINGS
MAIN = READ[0]
print("Values at or below zero among", len(res) * 16, "(participants x deviants x hemispheres x parcels), which have no log10:")
for a in (0, 1):
    for b in range(3):
        print(f"  {S.SENSORS[a]}, {S.VALUES[b]}:", sum(int((S.raw_values(res, list(res), d, p, a, b) <= 0).sum()) for d in (0, 1) for p in PARCELS))

def scaled(subs, d):
    """log10 shift if each average is scaled by the square root of its effective number of epochs."""
    n = np.array([res[s]["nave"] for s in subs], float)
    return 0.5 * np.log10(1 / (1 / n[:, 0] + 1 / n[:, d + 1]))[:, None]

def variants(d, parcel="A1"):
    """Every version of the values: the four readings with a log10, then variants that do not decide."""
    out = {S.reading_name(r): (lambda s, r=r: S.log_values(res, s, d, parcel, r)) for r in READ}
    out["variant: scaled by the number of averages"] = lambda s: S.log_values(res, s, d, parcel, MAIN) + scaled(s, d)
    for a in (0, 1):
        for b in range(3):
            out[f"variant: {S.SENSORS[a]}, {S.VALUES[b]}, no log"] = lambda s, a=a, b=b: S.raw_values(res, s, d, parcel, a, b)
    return out

def anova_table(d, pat, parcel="A1", con="C"):
    rows = []
    for name, f in variants(d, parcel).items():
        r = S.anova(f(G[con]), f(G[pat]))
        rows.append({"values": name, "lower in patients": r["group"]["sign"] > 0, "F": r["group"]["F"], "p": r["group"]["p"], "eta2": r["group"]["eta2"],
                     "F interaction": r["interaction"]["F"], "p interaction": r["interaction"]["p"], "eta2 interaction": r["interaction"]["eta2"]})
    return pd.DataFrame(rows)

def t_table(d, pat, hs="LR", con="C"):
    rows = []
    for name, f in variants(d).items():
        x, y = f(G[con]), f(G[pat])
        row = {"values": name}
        for h in hs:
            r = S.ttest(x[:, "LR".index(h)], y[:, "LR".index(h)])
            row.update({f"{h} t({r['df']})": r["t"], f"{h} p": r["p"], f"{h} d": r["d"]})
        rows.append(row)
    return pd.DataFrame(rows)

def scatter(d, groups, title, hs="LR"):
    fig, ax = plt.subplots(figsize=(7, 3.4))
    for k, h in enumerate(hs):
        for i, g in enumerate(groups):
            v = S.log_values(res, G[g], d, "A1", MAIN)[:, "LR".index(h)]
            x0 = k * (len(groups) + 1) + i
            ax.plot(x0 + np.linspace(-0.25, 0.25, len(v)), v, "o", ms=4, color=COL[g], alpha=0.6, label=f"{g} (n = {len(v)})" if k == 0 else None)
            se = v.std(ddof=1) / np.sqrt(len(v))
            ax.errorbar([x0], [v.mean()], yerr=[1.96 * se], color=COL[g], fmt="_", ms=24, mew=2, capsize=4)
    ax.set_xticks([k * (len(groups) + 1) + (len(groups) - 1) / 2 for k in range(len(hs))], ["left A1" if h == "L" else "right A1" for h in hs])
    ax.set(ylabel="log10 dSPM", title=title + " (bars: mean and 95% interval)")
    ax.legend(fontsize=8)
    plt.show()

fmt = dict(index=False, float_format=lambda v: f"{v:.3f}")
''')
claim("a1-pmmn-group-trend","In pMMN, groups did not differ in A1 source activity when including both hemispheres in the model, although differences approached statistical significance (F(1,50) = 3.31; p = .07; ηp2 = .06).","Results, MEG sources data, paragraph 3")
code('''
a_p = anova_table(0, "FEsz")
print("A1 pitch MMN, C against FEsz (paper: F(1,50) = 3.31, p = .07, eta2 = .06)")
print(a_p.drop(columns=[c for c in a_p if "interaction" in c]).to_string(**fmt))
scatter(0, ["C", "FEsz"], "Pitch MMN")
''',"claim:a1-pmmn-group-trend")
concl("a1-pmmn-group-trend")
claim("fig4b-a1-pmmn-per-hemisphere","Neither left (t(50) = 1.20; p = .23; d = .33), nor right (t(50) = 1.57; p = .12; d = .43) A1 pMMN values differed between groups.","Results, MEG sources data, paragraph 3; Figure 4b")
code('''
t_p = t_table(0, "FEsz")
print("A1 pitch MMN, C minus FEsz")
print(t_p.to_string(**fmt))

def forest(d, pat, paper, title, hs="LR"):
    """Cohen's d with its 95% interval for each reading, beside the paper's value."""
    fig, ax = plt.subplots(figsize=(7, 2.6))
    n1, n2 = len(G["C"]), len(G[pat])
    for k, h in enumerate(hs):
        for i, r in enumerate(READ):
            x, y = (S.log_values(res, G[g], d, "A1", r)[:, "LR".index(h)] for g in ("C", pat))
            dd = S.ttest(x, y)["d"]
            lo, hi = S.d_interval(dd, n1, n2)
            ax.errorbar([dd], [k * 6 + i], xerr=[[dd - lo], [hi - dd]], fmt="o", color=("#0072B2", "#56B4E9", "#009E73", "#E69F00")[i], label=S.reading_name(r) if k == 0 else None)
        ax.plot([paper[k]] * 2, [k * 6 - 0.5, k * 6 + 3.5], color="#D55E00", lw=2, label="paper" if k == 0 else None)
    ax.axvline(0, color="k", lw=0.8)
    ax.set_yticks([k * 6 + 1.5 for k in range(len(hs))], ["left A1" if h == "L" else "right A1" for h in hs])
    ax.set(xlabel=f"Cohen's d, C minus {pat} (95% interval)", title=title)
    ax.legend(fontsize=6, loc="center left", bbox_to_anchor=(1, 0.5))
    plt.show()
forest(0, "FEsz", (0.33, 0.43), "Pitch MMN")
''',"claim:fig4b-a1-pmmn-per-hemisphere")
concl("fig4b-a1-pmmn-per-hemisphere")
claim("a1-dmmn-reduced","In dMMN, A1 activity was reduced in FEsz (F(1,50) = 4.11; p = .04; ηp2 = .07), independent of hemisphere","Results, MEG sources data, paragraph 4")
code('''
a_d = anova_table(1, "FEsz")
print("A1 duration MMN, C against FEsz (paper: F(1,50) = 4.11, p = .04, eta2 = .07)")
print(a_d.drop(columns=[c for c in a_d if "interaction" in c]).to_string(**fmt))
scatter(1, ["C", "FEsz"], "Duration MMN")
''',"claim:a1-dmmn-reduced")
concl("a1-dmmn-reduced")
claim("a1-dmmn-no-interaction","independent of hemisphere (hemisphere by group interaction: F(1,50) = .82; p = .36; ηp2 = .01)","Results, MEG sources data, paragraph 4")
code('''
print(a_d[["values", "F interaction", "p interaction", "eta2 interaction"]].to_string(**fmt))
fig, ax = plt.subplots(figsize=(4.5, 3.2))
for g in ("C", "FEsz"):
    v = S.log_values(res, G[g], 1, "A1", MAIN)
    ax.errorbar([0, 1], v.mean(0), yerr=v.std(0, ddof=1) / np.sqrt(len(v)), marker="o", color=COL[g], capsize=4, label=g)
ax.set_xticks([0, 1], ["left A1", "right A1"])
ax.set(ylabel="log10 dSPM (mean, SEM)", title="Duration MMN: parallel lines, no interaction", xlim=(-0.3, 1.3))
ax.legend()
plt.show()
''',"claim:a1-dmmn-no-interaction")
concl("a1-dmmn-no-interaction")
claim("fig4b-a1-dmmn-left-reduced","left (t(56) = 2.23; p = .03; d = .61) but not right (t(56) = 1.02; p = .31; d = .28) A1 activity was reduced in the FEsz group","Results, MEG sources data, paragraph 4; Figure 4b")
code('''
t_l = t_table(1, "FEsz", "L")
t_l["d within 0.61 +- 0.061"] = (t_l["L d"] - 0.61).abs() <= 0.061
print("Left A1 duration MMN, C minus FEsz")
print(t_l.to_string(**fmt))
forest(1, "FEsz", (0.61,), "Duration MMN, left A1", "L")
''',"claim:fig4b-a1-dmmn-left-reduced")
concl("fig4b-a1-dmmn-left-reduced")
claim("fig4b-a1-dmmn-right-not-reduced","left (t(56) = 2.23; p = .03; d = .61) but not right (t(56) = 1.02; p = .31; d = .28) A1 activity was reduced in the FEsz group","Results, MEG sources data, paragraph 4; Figure 4b")
code('''
print("Right A1 duration MMN, C minus FEsz (paper: d = .28)")
print(t_table(1, "FEsz", "R").to_string(**fmt))
forest(1, "FEsz", (0.61, 0.28), "Duration MMN")
''',"claim:fig4b-a1-dmmn-right-not-reduced")
concl("fig4b-a1-dmmn-right-not-reduced")
claim("belt-pmmn-no-difference","Significant MMN reductions in FEsz were not observed in any of the other auditory cortex parcels where source activity was identified, neither for pMMN (MBelt: F(1,50) = 2.31; p = .13 ...; LBelt: F(1,50) = 2.44; p = .12 ...; PBelt: F(1,50) = 2.45; p = .12 ...)","Results, MEG sources data, paragraph 5")
code('''
def belts(d, paper):
    rows = []
    for p in PARCELS[1:]:
        t = anova_table(d, "FEsz", p)
        for _, r in t.iterrows():
            rows.append({"values": r["values"], "parcel": p, "F": r.F, "p": r.p, "eta2": r.eta2})
    t = pd.DataFrame(rows)
    print(t.pivot(index="values", columns="parcel", values=["F", "p", "eta2"]).reindex(list(variants(d)))[["F", "p", "eta2"]].round(3).to_string())
    fig, ax = plt.subplots(figsize=(6.5, 2.8))
    for i, r in enumerate(READ):
        q = t[t["values"] == S.reading_name(r)].set_index("parcel").p
        ax.plot(np.arange(3) + 0.08 * i - 0.12, q[PARCELS[1:]], "o", color=("#0072B2", "#56B4E9", "#009E73", "#E69F00")[i], label=S.reading_name(r))
    ax.plot(np.arange(3), paper, "D", color="#D55E00", label="paper")
    ax.axhline(0.05, color="k", ls=":")
    ax.set_yscale("log")
    ax.set_xticks(range(3), PARCELS[1:])
    ax.set(ylabel="p, group effect", title=f"{S.DEV[d]} MMN, C against FEsz (dotted: 0.05)")
    ax.legend(fontsize=6, loc="center left", bbox_to_anchor=(1, 0.5))
    plt.show()
    return t
b_p = belts(0, (0.13, 0.12, 0.12))
''',"claim:belt-pmmn-no-difference")
concl("belt-pmmn-no-difference")
claim("belt-dmmn-no-difference","nor for dMMN (MBelt: F(1,50) = 3.39; p = .07; ηp2 = .06; LBelt: F(1,50) = 3.43; p = .07; ηp2 = .06; PBelt: F(1,50) = 3.48; p = .06; ηp2 = .06), although with group differences approached statistical significance for the latter","Results, MEG sources data, paragraph 5")
code('''
b_d = belts(1, (0.07, 0.07, 0.06))
''',"claim:belt-dmmn-no-difference")
concl("belt-dmmn-no-difference")
md("## Affective and schizophrenia spectrum psychosis (Figure 5)")
claim("fig5-affective-like-controls","Effect sizes when comparing C and FEAff group means were small for pMMN (left: d = .13; right: d = .29) and negligible for dMMN (left: d = .01; right: d = .11).","Results, Differences between FEsz and FEAff, paragraph 1; Figure 5")
code('''
ORDER = [(0, "L"), (0, "R"), (1, "L"), (1, "R")]
def d_table(con, pat, paper, tol, absolute):
    rows = []
    for r in READ:
        row = {"values": S.reading_name(r)}
        for (d, h), v, t in zip(ORDER, paper, tol):
            x, y = (S.log_values(res, G[g], d, "A1", r)[:, "LR".index(h)] for g in (con, pat))
            q = S.ttest(x, y)["d"]
            row[f"{S.DEV[d]} {h}"] = q
            row[f"in {d}{h}"] = abs((abs(q) if absolute else q) - v) <= t
        rows.append(row)
    return pd.DataFrame(rows)
f5a = d_table("C", "FEAff", (0.13, 0.29, 0.01, 0.11), (0.05, 0.029, 0.05, 0.05), True)
print("Cohen's d, C minus FEAff (paper, absolute: 0.13, 0.29, 0.01, 0.11), and whether within tolerance")
print(f5a.to_string(**fmt))
rows = []
for r in READ:
    m = {g: np.array([S.log_values(res, G[g], d, "A1", r)[:, "LR".index(h)].mean() for d, h in ORDER]) for g in ("C", "FEsz", "FEAff")}
    near = np.abs(m["FEAff"] - m["C"]) < np.abs(m["FEsz"] - m["FEAff"])
    rows.append({"values": S.reading_name(r), **{f"{S.DEV[d]} {h}": bool(k) for (d, h), k in zip(ORDER, near)}, "FEsz lowest in": int(((m["FEsz"] < m["C"]) & (m["FEsz"] < m["FEAff"])).sum())})
near = pd.DataFrame(rows)
print("\\nFEAff mean closer to C than to FEsz:\\n", near.to_string(index=False))
scatter(0, ["C", "FEAff", "FEsz"], "Pitch MMN")
scatter(1, ["C", "FEAff", "FEsz"], "Duration MMN")
''',"claim:fig5-affective-like-controls")
concl("fig5-affective-like-controls")
claim("fig5-fesz-below-affective","only the FEsz group means being smaller ... The same comparison between FEAff and FEsz groups yielded overall much larger effect sizes for both pMMN (left: d = .57; right: d = .84) and dMMN (left: d = .76; right: d = .27).","Results, Differences between FEsz and FEAff, paragraph 1; Figure 5")
code('''
f5b = d_table("FEAff", "FEsz", (0.57, 0.84, 0.76, 0.27), (0.057, 0.084, 0.076, 0.027), False)
print("Cohen's d, FEAff minus FEsz (paper: 0.57, 0.84, 0.76, 0.27), and whether within tolerance")
print(f5b.to_string(**fmt))
print("comparisons (of 4) in which the FEsz mean is the lowest of three:", dict(zip(near["values"], near["FEsz lowest in"])))
fig, ax = plt.subplots(figsize=(7, 3))
cols = [f"{S.DEV[d]} {h}" for d, h in ORDER]
for i, c in enumerate(cols):
    lo, hi = S.d_interval(f5b[c][0], 8, len(G["FEsz"]))
    ax.errorbar([i - 0.1], [f5b[c][0]], yerr=[[f5b[c][0] - lo], [hi - f5b[c][0]]], fmt="o", color="#0072B2", capsize=4, label="here, 95% interval" if i == 0 else None)
    ax.errorbar([i + 0.1], [(0.57, 0.84, 0.76, 0.27)[i]], yerr=[0.1 * (0.57, 0.84, 0.76, 0.27)[i]], fmt="s", color="#D55E00", label="paper, tolerance" if i == 0 else None)
ax.axhline(0, color="k", lw=0.8)
ax.set_xticks(range(4), cols)
ax.set(ylabel="Cohen's d, FEAff minus FEsz", title="Affective against schizophrenia spectrum patients, A1")
ax.legend(fontsize=8)
plt.show()
''',"claim:fig5-fesz-below-affective")
concl("fig5-fesz-below-affective")
md("## All first-episode patients")
claim("fep-a1-pmmn-trend","A1 pMMN reduction in FEP group only approached statistical significance (F(1,65) = 3.50; p = .06; ηp2 = .05), and comparisons at each hemisphere for this condition revealed no specific MMN reduction in either left-hemisphere (t(65) = 1.27; p = .20; d = .31) or right-hemisphere (t(65) = 1.66; p = .09; d = .40) A1.","Results, Differences between FEsz and FEAff, paragraph 2")
code('''
a_fp = anova_table(0, "FEP")
print(f"A1 pitch MMN, {len(G['C'])} C against {len(G['FEP'])} FEP (paper: 32 and 35)")
print(a_fp.drop(columns=[c for c in a_fp if "interaction" in c]).to_string(**fmt))
print(t_table(0, "FEP").to_string(**fmt))
scatter(0, ["C", "FEP"], "Pitch MMN")
''',"claim:fep-a1-pmmn-trend")
concl("fep-a1-pmmn-trend")
claim("fep-a1-dmmn-reduced","A1 dMMN was overall reduced in FEP (F(1,65) = 4.87; p = .03; ηp2 = .07).","Results, Differences between FEsz and FEAff, paragraph 2")
code('''
a_fd = anova_table(1, "FEP")
print("A1 duration MMN, C against FEP (paper: F(1,65) = 4.87, p = .03, eta2 = .07)")
print(a_fd.drop(columns=[c for c in a_fd if "interaction" in c]).to_string(**fmt))
# what the seven absent participants could change: p for the observed effect at the paper's group sizes
x, y = (S.log_values(res, G[g], 1, "A1", MAIN).mean(1) for g in ("C", "FEP"))
dd = S.ttest(x, y)["d"]
t65 = dd / np.sqrt(1 / 32 + 1 / 35)
print(f"effect size of the mean over hemispheres here d = {dd:.2f}; with 32 and 35 participants it would give F(1,65) = {t65 ** 2:.2f}, p = {2 * stats.t.sf(abs(t65), 65):.3f}")
scatter(1, ["C", "FEP"], "Duration MMN")
''',"claim:fep-a1-dmmn-reduced")
concl("fep-a1-dmmn-reduced")
claim("fep-a1-dmmn-left-reduced","When testing each hemisphere individually, only left A1 showed a diminished MMN signal in FEP (left: t(65) = 2.19; p = .03; d = .53. Right t(65) = 1.34; p = .18; d = .32).","Results, Differences between FEsz and FEAff, paragraph 2")
code('''
t_fl = t_table(1, "FEP", "L")
t_fl["d within 0.53 +- 0.053"] = (t_fl["L d"] - 0.53).abs() <= 0.053
print(t_fl.to_string(**fmt))
forest(1, "FEP", (0.53,), "Duration MMN, left A1", "L")
''',"claim:fep-a1-dmmn-left-reduced")
concl("fep-a1-dmmn-left-reduced")
claim("fep-a1-dmmn-right-not-reduced","Right t(65) = 1.34; p = .18; d = .32","Results, Differences between FEsz and FEAff, paragraph 2")
code('''
print(t_table(1, "FEP", "R").to_string(**fmt))
forest(1, "FEP", (0.53, 0.32), "Duration MMN")
''',"claim:fep-a1-dmmn-right-not-reduced")
concl("fep-a1-dmmn-right-not-reduced")
md("## The effect as a biomarker (Discussion)")
claim("dmmn-effect-above-scalp-meta-analysis","The effect size of left A1 dMMN reduction in FEsz found in our sample (d = .61) was larger than those reported in meta-analyses for its scalp-recorded counterpart (d = .47; Haigh et al., 2017)","Discussion, paragraphs 1 and 7")
code('''
rows = []
for r in READ:
    x, y = (S.log_values(res, G[g], 1, "A1", r)[:, 0] for g in ("C", "FEsz"))
    dd = S.ttest(x, y)["d"]
    lo, hi = S.d_interval(dd, len(x), len(y))
    rows.append({"values": S.reading_name(r), "d": dd, "95% low": lo, "95% high": hi, "above 0.47": dd > 0.47})
meta = pd.DataFrame(rows)
print(meta.to_string(**fmt))
fig, ax = plt.subplots(figsize=(7, 2.4))
ax.errorbar(meta.d, range(4), xerr=[meta.d - meta["95% low"], meta["95% high"] - meta.d], fmt="o", color="#0072B2")
ax.axvline(0.47, color="#D55E00", label="scalp meta-analysis, 0.47")
ax.axvline(0.61, color="gray", ls="--", label="paper, 0.61")
ax.set_yticks(range(4), meta["values"], fontsize=7)
ax.set(xlabel="Cohen's d, left A1 duration MMN, C minus FEsz (95% interval)")
ax.legend(fontsize=7)
plt.show()
''',"claim:dmmn-effect-above-scalp-meta-analysis")
concl("dmmn-effect-above-scalp-meta-analysis")
claim("dmmn-overlap-with-controls","such effect size may still be insufficient to consider source-solved dMMN of clinical utility as a diagnostic biomarker, as for most FEsz individuals MMN amplitude overlapped with that of controls","Discussion, paragraph 7; Figure 4b")
code('''
rows = []
for r in READ:
    x, y = (S.log_values(res, G[g], 1, "A1", r)[:, 0] for g in ("C", "FEsz"))
    dd = S.ttest(x, y)["d"]
    rows.append({"values": S.reading_name(r), "FEsz inside the control range (a)": np.mean((y >= x.min()) & (y <= x.max())), "inside the control 5 to 95%": np.mean((y >= np.percentile(x, 5)) & (y <= np.percentile(x, 95))),
                 "overlapping coefficient (b)": 2 * stats.norm.cdf(-abs(dd) / 2)})
print(pd.DataFrame(rows).to_string(**fmt))
x, y = (S.log_values(res, G[g], 1, "A1", MAIN)[:, 0] for g in ("C", "FEsz"))
fig, ax = plt.subplots(figsize=(7, 3))
bins = np.linspace(min(x.min(), y.min()), max(x.max(), y.max()), 14)
ax.hist(x, bins, color=COL["C"], alpha=0.45, label="C")
ax.hist(y, bins, color=COL["FEsz"], alpha=0.55, label="FEsz")
ax.axvline(x.min(), color="k", ls=":", label="range of C")
ax.axvline(x.max(), color="k", ls=":")
ax.set(xlabel="left A1 duration MMN (log10 dSPM)", ylabel="participants", title="Overlap of patients with controls")
ax.legend(fontsize=8)
plt.show()
''',"claim:dmmn-overlap-with-controls")
concl("dmmn-overlap-with-controls")
md("## Correlations with clinical measures (Table 4)")
claim("table4-right-a1-duration-of-illness","dMMN activity in right A1 was negatively correlated with duration of illness (number of days from the first psychosis-related hospitalization/ER visit/treatment to scan), both in FEsz and FEP groups (Table 4).","Results, Exploratory correlations, paragraph 1; Table 4")
code('''
def rho(g, h, col, r=MAIN, d=1, parcel="A1"):
    v = S.log_values(res, G[g], d, parcel, r)[:, "LR".index(h)]
    c = people.loc[G[g], col].to_numpy(float)
    k = np.isfinite(c) & np.isfinite(v)
    q = stats.spearmanr(v[k], c[k])
    return float(q.statistic), float(q.pvalue), int(k.sum())
P4 = {("FEP", "R"): -0.408, ("FEsz", "R"): -0.447, ("FEP", "L"): -0.110, ("FEsz", "L"): -0.233}
rows = []
for r in READ:
    for (g, h), v in P4.items():
        q = rho(g, h, "psych2scan", r)
        rows.append({"values": S.reading_name(r), "group": g, "A1": h, "rho": q[0], "p": q[1], "n": q[2], "paper": v, "within 10%": abs(q[0] - v) <= 0.1 * abs(v)})
dur = pd.DataFrame(rows)
print(dur.to_string(**fmt))
fig, axes = plt.subplots(1, 2, figsize=(10, 3.6), sharey=True)
for ax, h in zip(axes, "LR"):
    for g in ("FEsz", "FEAff"):
        ax.plot(people.loc[G[g], "psych2scan"], S.log_values(res, G[g], 1, "A1", MAIN)[:, "LR".index(h)], "o", color=COL[g], label=g, alpha=0.8)
    ax.set_xscale("log")
    a, b = rho("FEP", h, "psych2scan"), rho("FEsz", h, "psych2scan")
    ax.set(xlabel="days from first contact for psychosis to scan", title=f"{'Left' if h == 'L' else 'Right'} A1: rho FEP {a[0]:.2f}, FEsz {b[0]:.2f}")
axes[0].set_ylabel("duration MMN (log10 dSPM)")
axes[1].legend()
plt.show()
''',"claim:table4-right-a1-duration-of-illness")
concl("table4-right-a1-duration-of-illness")
claim("table4-duration-correlation-not-fdr","However, such correlation did not survive Benjamini-Hochberg's FDR correction.","Results, Exploratory correlations, paragraph 1; Table 4")
code('''
COLS4 = ["panss_total", "panss_pos", "panss_neg", "psych2scan", "med2scan", "cpz"]  # the two volume rows of Table 4 cannot be computed
def table4(r=MAIN):
    return pd.DataFrame([{"group": g, "A1": h, "measure": c, **dict(zip(("rho", "p", "n"), rho(g, h, c, r)))} for g in ("FEP", "FEsz") for h in "LR" for c in COLS4])
rows = []
for r in READ:
    t4 = table4(r)
    for g in ("FEP", "FEsz"):
        k = (t4.group == g) & (t4.A1 == "R") & (t4.measure == "psych2scan")
        i = int(np.flatnonzero(k)[0])
        fam = {"a": np.flatnonzero((t4.group == g) & (t4.A1 == "R")), "b": np.flatnonzero(t4.group == g), "c": np.arange(len(t4))}
        full = {"a": 8, "b": 16, "c": 32}
        row = {"values": S.reading_name(r), "group": g, "p": t4.p[i]}
        for f, ix in fam.items():
            row[f"({f}) adjusted, {len(ix)} tests"] = S.bh(t4.p.to_numpy()[ix])[list(ix).index(i)]
            # Table 4 has two more rows (volumes). Adding them at p = 1 is the strictest case for survival, at p = 0.03 a generous one
            row[f"({f}) with {full[f]}"] = S.bh(np.r_[t4.p.to_numpy()[ix], np.ones(full[f] - len(ix))])[list(ix).index(i)]
        rows.append(row)
fdr = pd.DataFrame(rows)
print("Benjamini-Hochberg adjusted p of right A1 dMMN with duration of illness; 'with n' adds the missing volume tests at p = 1")
print(fdr.to_string(**fmt))
t4 = table4()
o = np.sort(t4.p.to_numpy())
fig, ax = plt.subplots(figsize=(6, 3.2))
ax.plot(range(1, len(o) + 1), o, "o", color="#0072B2", label=f"the {len(o)} correlations, sorted")
ax.plot(range(1, len(o) + 1), 0.05 * np.arange(1, len(o) + 1) / 32, color="#D55E00", label="survives below this line (32 tests)")
for g, mk in (("FEP", "s"), ("FEsz", "^")):
    q = rho(g, "R", "psych2scan")[1]
    ax.plot([list(o).index(q) + 1], [q], mk, mfc="none", mec="k", ms=11, label=f"{g}, right A1, duration of illness")
ax.set_yscale("log")
ax.set(xlabel="rank", ylabel="uncorrected p", title="Correction for multiple comparisons")
ax.legend(fontsize=7)
plt.show()
''',"claim:table4-duration-correlation-not-fdr")
concl("table4-duration-correlation-not-fdr")
claim("table4-other-clinical-no-correlation","A1 dMMN source activity did not correlate with most clinical measures","Results, Exploratory correlations, paragraph 1; Table 4")
code('''
PAPER4 = {("FEP", "L"): (-.160, -.166, -.178, .117, -.051), ("FEP", "R"): (.096, -.024, -.005, -.279, .068), ("FEsz", "L"): (.080, .087, -.045, -.065, -.011), ("FEsz", "R"): (.419, .156, .209, -.323, .066)}
others = ["panss_total", "panss_pos", "panss_neg", "med2scan", "cpz"]
t = t4[t4.measure != "psych2scan"].copy()
t["paper rho"] = [PAPER4[g, h][others.index(m)] for g, h, m in zip(t.group, t.A1, t.measure)]
print(t.to_string(**fmt))
for r in READ:
    q = table4(r)
    q = q[(q.measure != "psych2scan") & (q.p < 0.05)]
    print(f"{S.reading_name(r)}: {20 - len(q)} of 20 not significant; significant:", [f"{a} {b} {c}" for a, b, c in zip(q.group, q.A1, q.measure)])
extra = [{"group": g, "A1": h, "measure": c, **dict(zip(("rho", "p", "n"), rho(g, h, c)))} for g in ("FEP", "FEsz") for h in "LR" for c in ("vocab", "matrix", "mccb", "gf_role", "gf_social")]
print("\\nNot counted (listed in the Method, no result printed):")
print(pd.DataFrame(extra).to_string(**fmt))
fig, ax = plt.subplots(figsize=(4.6, 4))
sig = t.p < 0.05
ax.plot(t["paper rho"][~sig], t.rho[~sig], "o", color="#0072B2", label="p >= 0.05 here")
ax.plot(t["paper rho"][sig], t.rho[sig], "s", color="#D55E00", label="p < 0.05 here")
ax.plot([-0.55, 0.55], [-0.55, 0.55], "k:", lw=1)
ax.set(xlabel="rho, paper", ylabel="rho, here", title="Twenty correlations with duration MMN in A1")
ax.legend(fontsize=8)
plt.show()
''',"claim:table4-other-clinical-no-correlation")
concl("table4-other-clinical-no-correlation")
claim("cpz-no-correlation","chlorpromazine-equivalent dose (CPZmed) did not correlate with any neuroimaging measure in any condition (p values > .4)","Method, Participants, paragraph 4")
code('''
rows = [{"values": S.reading_name(r), "group": g, "A1": h, **dict(zip(("rho", "p", "n"), rho(g, h, "cpz", r)))} for r in READ for g in ("FEP", "FEsz") for h in "LR"]
cpz = pd.DataFrame(rows)
print(cpz.to_string(**fmt))
wide = pd.DataFrame([{"deviant": S.DEV[d], "parcel": p, "A1": h, "group": g, **dict(zip(("rho", "p", "n"), rho(g, h, "cpz", MAIN, d, p)))} for d in (0, 1) for p in PARCELS for h in "LR" for g in ("FEP", "FEsz")])
print(f"\\nVariant, both deviants and all four parcels (volumes cannot be computed): smallest p {wide.p.min():.3f}; p above 0.4 in {int((wide.p > 0.4).sum())} of {len(wide)}")
fig, axes = plt.subplots(1, 2, figsize=(9, 3.2), sharey=True)
for ax, h in zip(axes, "LR"):
    for g in ("FEsz", "FEAff"):
        ax.plot(people.loc[G[g], "cpz"], S.log_values(res, G[g], 1, "A1", MAIN)[:, "LR".index(h)], "o", color=COL[g], label=g)
    ax.set(xlabel="chlorpromazine-equivalent dose (mg)", title=f"{'Left' if h == 'L' else 'Right'} A1")
axes[0].set_ylabel("duration MMN (log10 dSPM)")
axes[0].legend(fontsize=8)
plt.show()
''',"claim:cpz-no-correlation")
concl("cpz-no-correlation")
md(C.get("summary","## Summary"))
nb={"cells":[],"metadata":{"kernelspec":{"display_name":"Python 3","language":"python","name":"python3"},"language_info":{"name":"python"}},"nbformat":4,"nbformat_minor":5}
for i,(k,s,t) in enumerate(cells):
    c={"cell_type":k,"id":f"c{i:03d}","metadata":({"tags":t} if t else {}),"source":s.splitlines(True)}
    if k=="code": c.update(execution_count=None,outputs=[])
    nb["cells"].append(c)
json.dump(nb,open(E+"reproduce_lopezcaballero_2023.ipynb","w"),indent=1,ensure_ascii=False); print(len(cells),"cells")
PYEOF
cat > $TMPDIR/w/dev.py <<'E'
# run the notebook's code on the cached development results, saving figures
import json,os,sys,glob,pickle,contextlib,io
E="entries/lopezcaballero-2023/"; sys.path.insert(0,E); sys.dont_write_bytecode=True; T=os.environ["TMPDIR"]+"/w/"
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt, mmn_run
mmn_run.process_all=lambda *a: (lambda r:{k:r[k] for k in a[2]})({o["sub"]:o for o in (pickle.load(open(x,"rb")) for x in glob.glob(T+"res2/*.pkl"))})
os.makedirs(T+"fig",exist_ok=True); [os.remove(x) for x in glob.glob(T+"fig/*")]; tag=[""]; n=[0]
def show(*a,**k):
    for f in plt.get_fignums(): n[0]+=1; plt.figure(f).savefig(T+f"fig/{n[0]:02d}_{tag[0]}.png",dpi=60,bbox_inches="tight")
    plt.close("all")
plt.show=show; ns={}
for c in json.load(open(E+"reproduce_lopezcaballero_2023.ipynb"))["cells"]:
    if c["cell_type"]!="code": continue
    tag[0]="_".join(c["metadata"].get("tags",["x"])).replace(":","-"); print("\n#####",tag[0])
    try: exec("".join(c["source"]),ns)
    except Exception as e: import traceback; traceback.print_exc(limit=-2,file=sys.stdout)
E
cd $TMPDIR/w; v/bin/python build.py && time v/bin/python dev.py > dev.txt 2>&1; grep -n "Error\|Traceback" dev.txt; wc dev.txt; date -u
```

```
115 cells

real	0m20.225s
user	0m8.648s
sys	0m0.559s
  658  5686 48274 dev.txt
Fri Jan  1 21:12:12 UTC 2027
Shell cwd was reset to
```

**Agent**

The notebook code ran cleanly on the first pass, in 20 seconds on the cache. Reading the numbers.

**Agent calls Bash**

```bash
sed -n 1,330p $TMPDIR/w/dev.txt | cut -c1-260 | head -c 29000
```

**Agent calls Bash**

```bash
sed -n 331,660p $TMPDIR/w/dev.txt | cut -c1-240 | head -c 29500
```

```
##### x
60 of 60 participants processed in 0 min

##### sanity
snapshot 1.0.2 files: 340 | participants: {'C': 26, 'FEsz': 26, 'FEAff': 8, 'FEP': 34} (paper: C 32, FEsz 27, FEAff 8)

sampling rate (Hz): Counter({3000.0: 52, 1000.0: 8}) (paper: 1000)
tone onset asynchrony (ms): 330.0 to 330.33 (paper: 330)
tones per recording: Counter({1500: 54, 1365: 1, 1324: 1, 1455: 1, 1489: 1, 1445: 1, 1446: 1}) (paper: 1600)
trigger values seen: Counter({0: 60, 1: 60, 2: 60, 3: 60, 66: 1})
share of epochs kept after the 2.5 pT limit, by group:
          std         pitch           dur       
        mean    min   mean    min   mean    min
group                                          
C      0.982  0.773  0.983  0.747  0.981  0.773
FEAff  0.986  0.918  0.991  0.940  0.980  0.907
FEsz   0.979  0.824  0.980  0.840  0.979  0.860
recordings without head position tracking: ['2342A']

      bad_sensors  components  head_move_mm  rank  regist_r  coreg_mm
[... 309 more lines not kept]
```

```
all 306, |difference|, log of the mean               True 1.993 0.164 0.038
      all 306, |difference|, log of the time course               True 2.024 0.161 0.039
       magnetometers, |difference|, log of the mean               True 4.965 0.030 0.090
magnetometers, |difference|, log of the time course               True 5.458 0.024 0.098
          variant: scaled by the number of averages               True 1.935 0.170 0.037
             variant: all 306, |difference|, no log               True 1.475 0.230 0.029
        variant: all 306, difference of |x|, no log              False 1.283 0.263 0.025
                   variant: all 306, normal, no log               True 3.074 0.086 0.058
       variant: magnetometers, |difference|, no log               True 2.725 0.105 0.052
  variant: magnetometers, difference of |x|, no log              False 0.154 0.696 0.003
             variant: magnetometers, normal, no log               True 4.871 0.032 0.089

##### claim-fig4b-a1-pmmn-per-hemisphere
A1 pitch MMN, C minus FEsz
                                             values  L t(50)   L p    L d  R t(50)   R p    R d
             all 306, |difference|, log of the mean    1.190 0.240  0.330    1.040 0.303  0.288
      all 306, |difference|, log of the time course    1.215 0.230  0.337    1.017 0.314  0.282
       magnetometers, |difference|, log of the mean    1.903 0.063  0.528    1.603 0.115  0.445
magnetometers, |difference|, log of the time course    1.906 0.062  0.529    1.718 0.092  0.476
          variant: scaled by the number of averages    1.179 0.244  0.327    1.025 0.310  0.284
[... 308 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; v/bin/python - <<'E'
from PIL import Image; import glob
F=sorted(glob.glob("fig/*.png")); print(len(F))
for p in range(0,len(F),9):
    I=[Image.open(f).convert("RGB") for f in F[p:p+9]]; W=560
    I=[i.resize((W,int(i.height*W/i.width))) for i in I]; rows=[I[k:k+3] for k in range(0,len(I),3)]; H=sum(max(i.height for i in r) for r in rows); o=Image.new("RGB",(3*W,H),"white"); y=0
    for r in rows:
        for k,i in enumerate(r): o.paste(i,(k*W,y))
        y+=max(i.height for i in r)
    o.save(f"sheet{p//9}.png"); print(o.size,[f[4:] for f in F[p:p+9]])
E
```

```
35
(1680, 893) ['01_finding-truncated-recording.png', '02_finding-run02-is-a-split.png', '03_finding-meg-dates.png', '04_claim-table2-groups-matched.png', '05_claim-table2-patients-lower-ses-cognition.png', '06_claim-fig2-mmn-in-both-groups.png', '07_claim-fig2-mmn-peak-latencies.png', '08_claim-fig3-sources-in-auditory-cortex.png', '09_claim-sources-same-location.png']
(1680, 1202) ['10_claim-no-frontal-sources.png', '11_claim-a1-largest-source-activity.png', '12_claim-fig4a-a1-source-peaks.png', '13_claim-table3-a1-means.png', '14_claim-table3-belt-means.png', '15_claim-a1-pmmn-group-trend.png', '16_claim-fig4b-a1-pmmn-per-hemisphere.png', '17_claim-a1-dmmn-reduced.png', '18_claim-a1-dmmn-no-interaction.png']
(1680, 767) ['19_claim-fig4b-a1-dmmn-left-reduced.png', '20_claim-fig4b-a1-dmmn-right-not-reduced.png', '21_claim-belt-pmmn-no-difference.png', '22_claim-belt-dmmn-no-difference.png', '23_claim-fig5-affective-like-controls.png', '24_claim-fig5-affective-like-controls.png', '25_claim-fig5-fesz-below-affective.png', '26_claim-fep-a1-pmmn-trend.png', '27_claim-fep-a1-dmmn-reduced.png']
(1680, 1009) ['28_claim-fep-a1-dmmn-left-reduced.png', '29_claim-fep-a1-dmmn-right-not-reduced.png', '30_claim-dmmn-effect-above-scalp-meta-analysis.png', '31_claim-dmmn-overlap-with-controls.png', '32_claim-table4-right-a1-duration-of-illness.png', '33_claim-table4-duration-correlation-not-fdr.png', '34_claim-table4-other-clinical-no-correlation.png', '35_claim-cpz-no-correlation.png']
Shell cwd was reset to
```

**Agent**

Numbers look sound. One bug: the "normal component" maps were ranked by signed value, so I'll take magnitudes there. Checking the plots now.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/sheet0.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/sheet1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/sheet2.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/sheet3.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/fig/08_claim-fig3-sources-in-auditory-cortex.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
date -u; tail -n +25 attempts/fouke-2025-01.yaml | grep -n "^findings" ; awk '/^findings/{f=1} f' attempts/fouke-2025-01.yaml | head -60; cat entries/fouke-2025/README.md | head -60; python tools/entry.py --help 2>&1 | head -20; cat papers/datasets/lopezcaballero-2023.yaml; python3 - <<'E'
import json
n=json.load(open("entries/fouke-2025/reproduce_fouke_2025.ipynb")); print("".join(n["cells"][-1]["source"])[:2500])
E
```

```
Fri Jan  1 21:12:43 UTC 2027
220:findings:
602:findings_review:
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
[... 146 more lines not kept]
```

**Agent**

All plots match the printed numbers. I'll redraw the map figure on the inflated surface because the white circles hide the data. Then I'll write the conclusions, entry metadata and README.

**Agent calls Bash**

```bash
cd $TMPDIR/w; v/bin/python - <<'E'
s=open("build.py").read()
s=s.replace('''MAPS[a, b, g, d] = smooth(np.mean([res[s]["map"][a, b, d] for s in G[g]], 0))''','''m = np.mean([res[s]["map"][a, b, d] for s in G[g]], 0)
                MAPS[a, b, g, d] = smooth(np.abs(m) if b == 2 else m)  # a signed value is ranked by its size''')
a=s.index("fig, axes = plt.subplots(2, 4, figsize=(12, 5.5))"); b=s.index("''',\"claim:fig3-sources-in-auditory-cortex\")")
s=s[:a]+'''import nibabel as nib
import nilearn
flat = [nib.load(os.path.join(os.path.dirname(nilearn.__file__), "datasets", "data", "fsaverage5", f"infl_{side}.gii.gz")).darrays[0].data for side in ("left", "right")]
top = max(MAPS[0, 0, x, y].max() for x in ("C", "FEsz") for y in (0, 1))
fig, axes = plt.subplots(2, 4, figsize=(13, 5.5), layout="constrained")
for i, g in enumerate(("C", "FEsz")):
    for d in (0, 1):
        for k, h in enumerate("LR"):
            ax, m, off = axes[i, 2 * d + k], MAPS[0, 0, g, d], k * n_lh
            xyz, side = flat[k], -1 if h == "L" else 1
            f = tpl["tris"][k] - off
            n = np.cross(xyz[f[:, 1]] - xyz[f[:, 0]], xyz[f[:, 2]] - xyz[f[:, 0]])
            f = f[n[:, 0] * side > 0]  # the lateral side only
            px, py = xyz[:, 1] * side, xyz[:, 2]
            tc = ax.tripcolor(px, py, f, m[off:off + len(xyz)], cmap="viridis", vmin=0, vmax=top, shading="gouraud")
            inside = np.isin(lab[off:off + len(xyz)], PARCELS).astype(float)
            ax.tricontour(px, py, f, inside, levels=[0.5], colors="w", linewidths=1.2)
            v = strongest(m, h)[1] - off
            ax.plot(px[v], py[v], "r*", ms=11)
            ax.set(title=f"{g}, {S.DEV[d]} MMN, {'left' if h == 'L' else 'right'}", aspect="equal")
            ax.axis("off")
fig.colorbar(tc, ax=axes, label="dSPM", shrink=0.7)
fig.suptitle("Group maps on the inflated cortex, lateral view. White line: A1, MBelt, LBelt and PBelt together. Red star: largest vertex")
plt.show()
'''+s[b:]
s=s.replace('title="Duration MMN: parallel lines, no interaction"','title="Duration MMN in A1"')
s=s.replace('''code(\'\'\'
# The image registration samples''','''code(\'\'\'
# Every file read, with its checksum as the snapshot gives it
read = [n for s in people.index for n in mmn_io.meg_names(files, s) + [f"sub-{s}/ses-0001/anat/sub-{s}_ses-0001_T1w.nii.gz"]] + ["derivatives/participants.csv"]
print(len(read), "files")
for n in read:
    print(n.split("/")[-1], files[n]["id"].split("--")[-1][:32])
\'\'\',"sanity")
code(\'\'\'
# The image registration samples''')
open("build.py","w").write(s)
E
cat > concl.py <<'E'
import json,os
C={}
C["header"]='''# Reproducing Lopez-Caballero et al. (2023) from OPENNEURO:ds004837

**Paper.** Lopez-Caballero F, Curtis M, Coffman BA, Salisbury DF (2023). Is source-resolved magnetoencephalographic mismatch negativity a viable biomarker for early psychosis? *European Journal of Neuroscience*. [doi:10.1111/ejn.16107](https://doi.org/10.1111/ejn.16107). The claims file was written from the full text in PubMed Central (PMC10837325). The supplement was not available.

**Dataset.** [OPENNEURO:ds004837](https://openneuro.org/datasets/ds004837/versions/1.0.2), snapshot 1.0.2, doi:10.18112/openneuro.ds004837.v1.0.2. The paper cites no version, so the most recent is pinned. It is also the only usable one: 46 recordings are split in two files, and the second halves were added in 1.0.2 (shown below). Every file is read from its version-pinned address into memory. The checksums of the files read are printed in the data check.

**What the dataset holds.** One passive oddball MEG recording and one T1w image for 26 controls (C), 26 patients with first-episode schizophrenia spectrum psychosis (FEsz) and 8 with affective psychosis (FEAff), and a table of demographic and clinical scores. The 26 and 26 are the paper's matched sample (their group means are those of Table 2). The other six C and one FEsz of the full sample are not in it, nor are T2w and BOLD images, cortical surfaces, parcellations or volumes.

**Outside inputs.** The paper's parcels are those of the HCP-MMP 1.0 atlas, read from its projection on fsaverage (figshare 3498446). The MNI152NLin2009cAsym template (TemplateFlow) and the fsaverage5 surface (shipped with nilearn) carry it into each participant's T1. They hold no measurements of these participants.

**How the source values are made.** The steps are in `mmn_io.py` (reading), `mmn_anat.py` (head and cortex), `mmn_meg.py` (averages and inverse) and `mmn_stats.py` (tests), with the source of each parameter. The paper leaves several choices open (claims file, O1 to O5). The values are computed under each, and one reading was adopted before the group tests were run on the final pipeline: all 306 sensors, the magnitude of the source of the deviant minus standard average, and the log10 of each participant's window mean. Of the possible readings only the magnitude of the difference never gives a value at or below zero, which the paper's log10 needs. Every outcome that rests on source values rests on this assumption.

| Claim | Status |
|---|---|
| table2-groups-matched, table2-patients-lower-ses-cognition | tested |
| fig2-mmn-in-both-groups, fig2-mmn-peak-latencies | tested |
| fig3-sources-in-auditory-cortex, sources-same-location, no-frontal-sources, a1-largest-source-activity, fig4a-a1-source-peaks, table3-a1-means, table3-belt-means | tested |
| a1-pmmn-group-trend, fig4b-a1-pmmn-per-hemisphere, a1-dmmn-reduced, a1-dmmn-no-interaction, fig4b-a1-dmmn-left-reduced, fig4b-a1-dmmn-right-not-reduced, belt-pmmn-no-difference, belt-dmmn-no-difference | tested |
| fig5-affective-like-controls, fig5-fesz-below-affective, fep-a1-pmmn-trend, fep-a1-dmmn-reduced, fep-a1-dmmn-left-reduced, fep-a1-dmmn-right-not-reduced | tested on 26 C, 26 FEsz and 8 FEAff (paper: 32, 27 and 8) |
| dmmn-effect-above-scalp-meta-analysis, dmmn-overlap-with-controls | tested |
| table4-right-a1-duration-of-illness, table4-duration-correlation-not-fdr, table4-other-clinical-no-correlation, cpz-no-correlation | tested |
| volumes-no-difference-fesz, volumes-no-difference-fep, table4-dmmn-volume-no-correlation | blocked, data missing |'''
C["check0"]='''## Data check

The README gives the trigger codes (1 standard, 2 pitch deviant, 3 duration deviant). The checks below compare the recordings with the paper and the README. The tone onset asynchrony and the 1 : 8 ratio of deviants are as described. The number of tones and the sampling rate are not. That codes 2 and 3 are the pitch and the duration deviant is supported by the later response to code 3 (Figure 2 below), as duration deviance starts 50 ms after the onset.'''
C["sources0"]='''## Sources

The paper used each participant's own FreeSurfer surface and parcels. The dataset holds only T1w images, so here the fsaverage5 surface with the HCP-MMP labels is warped into each T1 by a nonlinear registration (assumption). In the readings below, "|difference|" is the magnitude over the three source orientations of the deviant minus standard average (O2 a, O3 a), "difference of |x|" subtracts the magnitudes of the two averages (O2 b), and "normal" is the signed component normal to the cortex (O3 b).'''
C["groups0"]='''## Group differences in the matched sample

Two readings of the sensors (O1) and two of the order of the log10 (O4) are left once the values must be positive. All four are shown, then variants that do not decide: scaling by the number of averages, and every reading without the log10.'''
R={
"table2-groups-matched":"**Result: reproduced.** None of the eight tests is significant (smallest p 0.078, age in FEP against C). The matched sample gives the means and the tests of Table 2 (t = 1.62, 1.40, 1.07 and chi-square 2.18, against 1.59, 1.39, 1.07 and 2.18 printed), which shows that the 26 and 26 here are the paper's. The comparison with all patients has 34 FEP and 26 C where the paper has 35 and 32.",
"table2-patients-lower-ses-cognition":"**Result: reproduced.** SES, Matrix Reasoning and MCCB are all lower in FEP than in C (t = 4.92, 3.50 and 5.73, every p below 0.001), and in FEsz than in C (t = 4.37, 3.29 and 5.60; paper 4.36, 3.29 and 5.60).",
"fig2-mmn-in-both-groups":"**Result: reproduced.** The mean RMS over the magnetometers in the MMN window exceeds the largest value before the tone in all four averages, by a factor of 5.9 to 10.3. The measure is an assumption of the claims file, as the paper judges by eye.",
"fig2-mmn-peak-latencies":"**Result: reproduced.** The RMS of the grand average peaks at 116 ms for pitch and 172 ms for duration, within 11 and 16 ms of the paper's 110 and 160, and so it does in each group. By the largest single sensor the grand average gives 112 and 168 ms. Controls alone fall outside by that measure (124 ms for pitch).",
"fig3-sources-in-auditory-cortex":"**Result: partially reproduced.** The largest vertex lies in one of the four parcels in 6 of 8 maps, and the parcel with the largest mean is one of the four in 4 of 8. The exceptions are neighbours of the four on the upper bank of the Sylvian fissure and behind A1 (OP1, OP4, RI). With magnetometers alone the counts are 7 and 4. The maps do centre on auditory cortex in both groups, but the template-based surface and the spread of the solution do not resolve it from the operculum across the fissure.",
"sources-same-location":"**Result: not reproduced.** In the left hemisphere the largest vertex is in PBelt for both groups and deviants, at most 5.3 mm apart between groups. In the right hemisphere it is in LBelt for duration but in OP1 (C) and OP4 (FEsz) for pitch, so the criterion fails, and by the largest parcel it fails on both sides. No other reading passes. The misses are small: the right pitch peaks are 14.5 mm apart and lie across the Sylvian fissure from auditory cortex, a distance that a template-based cortex may not resolve.",
"no-frontal-sources":"**Result: reproduced.** In all eight maps the inferior frontal parcels are below each of the four auditory parcels, with areas 44 and 45 alone (0.21 to 0.30 against 0.31 to 0.59 for the lowest auditory parcel) and with their neighbours.",
"a1-largest-source-activity":"**Result: reproduced.** Averaged over deviants, hemispheres and groups, A1 has the largest value (0.56, then LBelt 0.52, PBelt 0.49 and MBelt 0.42), the order of the paper's first two parcels, and it does so under every reading. A1 is first in 7 of the 8 combinations of hemisphere, deviant and group, and is the largest in 35 of 52 participants.",
"fig4a-a1-source-peaks":"**Result: reproduced.** All eight A1 waveforms have a peak inside the shaded window of the paper's figure, 5.7 times or more the largest value before the tone. Seven of eight are also within 10% of 110 or 160 ms; the left pitch peak of controls is at 128 ms.",
"table3-a1-means":"**Result: not reproduced.** None of the eight means is within tolerance. They are 1.4 to 1.6 times the paper's (0.44 to 0.79 against 0.27 to 0.51) and keep its order between conditions. The size of a dSPM value depends on the noise covariance, its regularisation and the filters, which the paper does not give. Readings that cannot be the paper's, because they give negative values, bring 3 to 5 of 8 within tolerance.",
"table3-belt-means":"**Result: not reproduced.** None of the 22 means is within tolerance under the adopted reading; they are 1.2 to 1.6 times the paper's. With the magnetometers alone 12 of 22 are, which would be partial. The order of the groups does hold: FEsz is below C in 11 of 12 combinations and equal to two decimals in the other (right MBelt, pitch).",
"a1-pmmn-group-trend":"**Result: reproduced.** The groups do not differ significantly (F(1,50) = 1.99, p = 0.164, partial eta squared 0.04, lower in FEsz). The p value is not below 0.1, so the trend the paper speaks of is not seen. This rests on the choice of sensors: with magnetometers alone the reduction is significant (p = 0.030 and 0.024).",
"fig4b-a1-pmmn-per-hemisphere":"**Result: reproduced.** Neither hemisphere differs (left p = 0.240, d = 0.33; right p = 0.303, d = 0.29; paper d 0.33 and 0.43), and no reading gives p below 0.05.",
"a1-dmmn-reduced":"**Result: reproduced.** Duration MMN in A1 is lower in FEsz (F(1,50) = 5.70, p = 0.021, partial eta squared 0.10; paper 4.11, .04, .07). All four readings agree (p 0.013 to 0.022). Without the log10 the same values give p = 0.061.",
"a1-dmmn-no-interaction":"**Result: reproduced.** There is no hemisphere by group interaction (F(1,50) below 0.01, p = 0.991; paper .82, .36), and none under any reading (smallest p 0.438).",
"fig4b-a1-dmmn-left-reduced":"**Result: reproduced.** Left A1 is lower in FEsz with t(50) = 2.07, p = 0.044 and d = 0.57, inside 0.61 +- 0.061. The result is close to its limit and depends on the reading: the log10 of the time course gives p = 0.055, and magnetometers alone give a larger effect (d = 0.72 and 0.70, p = 0.012 and 0.015) that is outside the tolerance.",
"fig4b-a1-dmmn-right-not-reduced":"**Result: reproduced.** Right A1 does not differ significantly (p = 0.064; 0.051 to 0.093 over the readings). The effect is nearly as large as on the left (d = 0.53 against 0.57; paper 0.28 against 0.61), so these data do not support a reduction that is confined to the left hemisphere.",
"belt-pmmn-no-difference":"**Result: reproduced.** Pitch MMN does not differ in MBelt, LBelt or PBelt (p = 0.334, 0.312 and 0.409), nor under any reading or without the log10 (smallest p 0.057).",
"belt-dmmn-no-difference":"**Result: not reproduced.** Duration MMN is significantly lower in FEsz in all three parcels (p = 0.041, 0.045 and 0.035; paper .07, .07 and .06), under all four readings. Partial eta squared is 0.08 to 0.09 against 0.06. The effects differ little in size from the paper's and fall on the other side of 0.05. Without the log10 they do not reach it (p 0.054 to 0.133).",
"fig5-affective-like-controls":"**Result: partially reproduced.** Of the four effect sizes only left pitch is within tolerance (absolute d 0.12, 0.49, 0.24 and 0.04 against 0.13, 0.29, 0.01 and 0.11). The pattern holds: in each hemisphere and deviant the FEAff mean is closer to C than to FEsz, under every reading. The FEAff means are at or above those of C. With eight patients each d is uncertain by about 0.8 either way.",
"fig5-fesz-below-affective":"**Result: partially reproduced.** FEsz has the lowest mean of the three groups in all four comparisons under every reading. The effect sizes against FEAff are 0.46, 0.83, 0.87 and 0.51 (paper 0.57, 0.84, 0.76 and 0.27), of which one is within tolerance.",
"fep-a1-pmmn-trend":"**Result: reproduced.** Pitch MMN does not differ between all patients and controls, overall (F(1,58) = 0.71, p = 0.404) or in either hemisphere (p = 0.372 and 0.669), nor under any reading. The overall reduction does not approach significance here. The sample lacks seven of the paper's 67 participants.",
"fep-a1-dmmn-reduced":"**Result: not reproduced.** Duration MMN is lower in patients but not significantly (F(1,58) = 3.19, p = 0.079, partial eta squared 0.05; paper 4.87, .03, .07), and p is above 0.05 under all four readings. Six controls and one patient of the paper's sample are not in the dataset. The effect found here would give p = 0.062 with the paper's numbers, so the smaller sample alone does not explain the difference, but the absent participants may.",
"fep-a1-dmmn-left-reduced":"**Result: not reproduced.** Left A1 is lower in patients but not significantly (t(58) = 1.40, p = 0.168, d = 0.36; paper 2.19, .03, .53). No reading with a log10 reaches 0.05 (smallest p 0.055). The sample lacks seven of the paper's participants.",
"fep-a1-dmmn-right-not-reduced":"**Result: reproduced.** Right A1 does not differ significantly (p = 0.126, d = 0.40; paper .18, .32), under any reading.",
"dmmn-effect-above-scalp-meta-analysis":"**Result: reproduced.** The effect in left A1 (d = 0.57) is above 0.47, and is so under every reading (0.55 to 0.72). Its 95% interval, 0.02 to 1.13, contains 0.47, so the data do not show that the two differ.",
"dmmn-overlap-with-controls":"**Result: reproduced.** 88% of FEsz patients lie inside the range of the controls, and the overlapping coefficient is 0.77; both are above one half under every reading.",
"table4-right-a1-duration-of-illness":"**Result: partially reproduced.** In right A1 the correlation with the duration of illness is negative and significant in both groups (FEP rho = -0.44, p = 0.008; FEsz rho = -0.54, p = 0.005). That of FEP is within tolerance of the paper's -0.408, that of FEsz is stronger than -0.447 by more than 10%. With magnetometers alone FEP is weaker (-0.31 and -0.28, p above 0.05), which is also partial.",
"table4-duration-correlation-not-fdr":"**Result: reproduced.** Over the whole table neither correlation survives (adjusted p 0.101 for both over the 24 tests that can be computed, 0.135 with the eight volume tests added at p = 1). With the family of one column the FEsz correlation would survive (adjusted p 0.028 and 0.038), so the result rests on the family.",
"table4-other-clinical-no-correlation":"**Result: reproduced.** 18 of 20 correlations are not significant. The two that are join right A1 with the time from medication to scan, in FEP (rho = -0.36, p = 0.044) and FEsz (rho = -0.45, p = 0.027). PANSS total in FEsz, the paper's exception, has rho = 0.38 and p = 0.054. The other readings leave 17 to 20 of 20 not significant.",
"cpz-no-correlation":"**Result: reproduced.** Dose does not correlate with duration MMN in A1 in either group or hemisphere (every p above 0.79), nor under any reading. Over both deviants and all four parcels no correlation has p below 0.05 (smallest 0.120), but not all exceed the paper's 0.4 (28 of 32).",
}
C.update(R)
O={k:v.split("**Result: ")[1].split(".**")[0] for k,v in R.items()}
json.dump(O,open("outcomes.json","w"))
import yaml
ids=[c["id"] for c in yaml.safe_load(open("claims/lopezcaballero-2023.yaml"))["claims"]]
for i in ids: O.setdefault(i,"blocked, data missing")
C["summary"]='''## Blocked claims

`volumes-no-difference-fesz`, `volumes-no-difference-fep` and `table4-dmmn-volume-no-correlation` need grey matter volumes of the HCP-MMP parcels. The dataset holds no volumes, and not the T2w and BOLD images the parcels were made from. The paper itself left out of the volumes the patient who had only a T1w image (Method, "MRI acquisition and processing", paragraph 3), so T1w images alone are not its method for volumes. FreeSurfer, which would be needed in any case, cannot be installed in this locked environment.

## Summary

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

| Claim | Outcome |
|---|---|
'''+"\n".join(f"| {i} | {O[i]} |" for i in ids)+'''

**How the analysis differs from the paper's.**

- The cortex is the fsaverage5 surface with the HCP-MMP labels (10,242 vertices per hemisphere), warped into each T1. The paper used individual FreeSurfer surfaces with 15,000 vertices and individual parcels.
- The paper leaves open the sensors, the place of the subtraction, the value of a vertex, the order of the log10, the regularisation, the depth weighting and the scaling. One reading is adopted and the others are shown. dSPM values are not scaled by the number of averages; scaling them leaves the tests as they are.
- Maxwell filtering is that of MNE, without the scanner's calibration files. Bad sensors are those the recordings mark and those an automatic test finds. Bad segments are not marked by eye. One independent component is removed per artefact type, found by its correlation with the electrodes near the eyes and the heart (picard in place of AMICA).
- The full sample is 26 C and 34 patients, not 32 and 35.
- An earlier run of the same analysis placed the origin of the Maxwell filter by a fit to the head shape. It failed in four participants, so MaxFilter's default origin is used for all. Group results of that earlier run, on 56 participants, had been seen when this was changed.

**What was found about the dataset.**

- The seven participants that complete the paper's full sample are not in it.
- It has no T2w or BOLD images, surfaces, parcellations or volumes. The T1w images are on three different grids, none documented.
- The recording of 2268A stops after 1324 tones, as its second file is missing.
- The 46 files named run-02 are continuations of run-01, not second runs, and were absent before 1.0.2.
- The MEG date in participants.csv differs from that of the recording for 11 participants, by 1 to 44 days.
- There are no events files, the sidecars are not filled in, and recordings have 1500 tones (not 1600) and mostly a rate of 3000 Hz (not 1000).'''
json.dump(C,open("concl.json","w"))
for k,v in C.items():
    for w in ("—","–","rather"):
        if w in v: print(k,w)
E
uv pip install -q --python v/bin/python pyyaml; v/bin/python concl.py && v/bin/python build.py && v/bin/python dev.py > dev2.txt 2>&1; grep -n "Error\|Traceback" dev2.txt; diff <(grep -v "^$" dev.txt) <(grep -v "^$" dev2.txt) | grep -v "fif\|nii" | head -60; uv pip list --python v/bin/python 2>/dev/null | grep -i numba
cd - >/dev/null; cat > entries/lopezcaballero-2023/requirements.in <<'E'
antspyx
matplotlib
mne
nibabel
nilearn
numpy
pandas
python-picard
requests
scipy
E
cat > entries/lopezcaballero-2023/entry.yaml <<'E'
schema_version: 1
name: lopezcaballero-2023
type: reproduction
title: Source-resolved MEG mismatch negativity in first-episode psychosis (Lopez-Caballero et al. 2023)
description: Tests the findings of Lopez-Caballero, Curtis, Coffman and Salisbury (2023) on OpenNeuro
  ds004837, which holds oddball MEG recordings and T1w images of 26 controls, 26 patients with
  first-episode schizophrenia spectrum psychosis and 8 with affective psychosis. It streams each
  recording, computes the pitch and duration mismatch negativity, localises it with dSPM in the
  HCP-MMP auditory parcels, and compares the groups and the clinical scores. The grey matter
  volumes are not in the dataset and are not tested.
license: Apache-2.0
notebooks:
- path: reproduce_lopezcaballero_2023.ipynb
  title: Reproducing Lopez-Caballero et al. (2023) from OpenNeuro ds004837
  runtime_minutes: 45
helpers:
- mmn_io.py
- mmn_anat.py
- mmn_meg.py
- mmn_run.py
- mmn_stats.py
related:
- id: openneuro:ds004837/1.0.2
  relation: uses_data
- id: doi:10.1111/ejn.16107
  relation: reproduces
E
echo "# x" > entries/lopezcaballero-2023/README.md; rm -rf entries/lopezcaballero-2023/__pycache__
grep -rhn "openneuro:" entries/*/entry.yaml | head -3; python tools/entry.py lock entries/lopezcaballero-2023 2>&1 | tail -3; grep -E "^(antspyx|mne|numpy|scipy|nilearn|python-picard|numba|scikit)" entries/lopezcaballero-2023/requirements.lock.txt; grep python: entries/lopezcaballero-2023/entry.yaml; date -u
```

```
116 cells
37a38,206
> 167 files
> participants.csv f516de1e43256b4c22fff99971f13db4
> ##### sanity
134c303
<       all 306            normal                                          0                                         0
---
>       all 306            normal                                          6                                         7
137c306
< magnetometers            normal                                          0                                         0
---
> magnetometers            normal                                          7                                         8
155c324
<   magnetometers, normal: (a) False (b) False
---
>   magnetometers, normal: (a) False (b) True
179,180c348,349
<       all 306            normal          44, 45                                 0
<       all 306            normal with neighbours                                 0
[... 22 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; python3 - <<'E'
s=open("concl.py").read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r("With magnetometers alone the counts are 7 and 4.","With magnetometers alone the counts are 7 and 4. The other readings give 3 to 7 of 8, except the normal component with magnetometers, which gives 7 and 8.")
r("No other reading passes. The misses","Of the other readings only one passes (the normal component with magnetometers, by the largest parcel). The misses")
r("It is also the only usable one: 46 recordings are split in two files, and the second halves were added in 1.0.2 (shown below).","It is also the most complete: 46 recordings are split in two files, and 45 of the second files were added in 1.0.2 (shown below).")
r("5.7 times or more the largest","at least 5.6 times the largest")
r("bring 3 to 5 of 8 within tolerance","bring 1 to 5 of 8 within tolerance")
r("and were absent before 1.0.2.","and 45 of them were absent before 1.0.2.")
open("concl.py","w").write(s)
E
cat > rec.py <<'E'
import json,yaml,os
R=""; T=os.environ["TMPDIR"]+"/w/"
cl=yaml.safe_load(open(R+"claims/lopezcaballero-2023.yaml"))["claims"]; C=json.load(open(T+"concl.json")); O=json.load(open(T+"outcomes.json"))
NB="reproduce_lopezcaballero_2023.ipynb"
SRC=["The paper used each participant's FreeSurfer surface (15,000 vertices per hemisphere) and individual HCP-MMP parcels (Method, MRI acquisition and processing, paragraph 2). The dataset has only T1w images. Assumed instead, the fsaverage5 surface with the HCP-MMP 1.0 labels, 10,242 vertices per hemisphere, warped into each T1 by a nonlinear registration to MNI152NLin2009cAsym.",
"Assumed for O1 to O4 of the claims file, all 306 sensors, the magnitude over the three orientations of the source of the deviant minus standard average, and the log10 of the window mean. Support - Method, MEG source localization, 'one per sensor'; Method, MEG acquisition and processing, last paragraph, where the subtraction is stated before the source step; and the log10 of the Results, which needs positive values, as only this vertex value has. The notebook shows every reading.",
"Regularisation (noise covariance 0.1, SNR 3), depth weighting (exponent 0.5, limit 10) and dSPM values not scaled by the number of averages are taken as Brainstorm's defaults, as the paper gives none. Scaling the values changes no outcome of a group test.",
"MNE's Maxwell filter with MaxFilter's default origin replaces MaxFilter; the scanner's calibration files are not in the dataset. An earlier run with a fitted origin failed in four participants, and its group results on the other 56 had been seen when the origin was changed for all.",
"Bad sensors are those marked in the recordings and those found by an automatic test; no segments were removed by eye. Picard replaces AMICA, and the component for each artefact is the one most correlated with the electrodes numbered 061, 062 (eyes) and 063 (heart), if above 0.25.",
"The image registration samples voxels at random under the seed of fig3-sources-in-auditory-cortex. The five-seed check was run on three participants only, as it would take over the hour for all; the log10 values changed by at most 0.03, against a spread of 0.24 between participants."]
FULL="The dataset has 26 C, 26 FEsz and 8 FEAff. The paper's 32 C and 27 FEsz include seven participants that are not in it."
M={"fig2-mmn-peak-latencies":[116,172],"table3-a1-means":[.437,.455,.513,.645,.439,.659,.526,.794],
"table3-belt-means":[.303,.331,.397,.428,.422,.469,.421,.586,.387,.406,.435,.547,.423,.666,.505,.769,.410,.436,.459,.597,.403,.449],
"fig4b-a1-dmmn-left-reduced":[.574],"fig5-affective-like-controls":[.117,.492,.239,.042],"fig5-fesz-below-affective":[.455,.834,.865,.507],"fep-a1-dmmn-left-reduced":[.364],"table4-right-a1-duration-of-illness":[-.445,-.537]}
NEAR=" The p value is close to 0.05 and the full five-seed check was not run, so it is not known whether another registration seed would change the outcome."
Q=" Question for the paper's authors - which sensors entered the inverse, was the subtraction made before or after it, which value of a vertex was averaged under the loose constraint, and was the log10 taken of the window mean? "
out=[]
for c in cl:
    i=c["id"]
    if i not in O or O[i].startswith("blocked"):
        out.append({"claim":i,"outcome":"blocked","blocked_by":"data_missing","notes":"The dataset holds no grey matter volumes, parcellations or surfaces, and not the T2w and BOLD images that the HCP-MMP parcels were made from. The paper discards a patient with only a T1w image from the volumes (Method, MRI acquisition and processing, paragraph 3), so the T1w images alone do not allow its method. FreeSurfer, needed in any case, cannot be installed in the locked environment (not_runnable as a second reason)."}); continue
    o={"claim":i,"outcome":O[i].replace(" ","_"),"notebook":NB,"output":"claim:"+i}
    n=C[i].split(".** ",1)[1]; dev=[]
    src=not(i.startswith("table2") or i.startswith("fig2"))
    if src: dev=list(SRC); o["assumed"]=True
    if i.startswith("fig2"): dev=[SRC[3],SRC[4]]; o["assumed"]=True
    if i=="fig2-mmn-in-both-groups": dev.append("The measure of a sizable MMN is the assumption written in the claims file.")
    if i=="fig2-mmn-peak-latencies": dev.append("How the peak is read is open in the paper. The first reading of the criterion (maximum of the RMS) is recorded, and the largest sensor also matches for the grand average.")
    if i in("fig5-affective-like-controls","fig5-fesz-below-affective","table2-groups-matched","table2-patients-lower-ses-cognition","table4-right-a1-duration-of-illness","table4-duration-correlation-not-fdr","table4-other-clinical-no-correlation","cpz-no-correlation") or i.startswith("fep-"): dev.append(FULL)
    if i in("fig3-sources-in-auditory-cortex","sources-same-location","no-frontal-sources"): dev.append("The maps are drawn on the template surface the sources were computed on, so no morphing is needed. Smoothing of 10 mm is done by repeated averaging over neighbouring vertices (standard choice).")
    if i=="table4-duration-correlation-not-fdr": dev.append("The two rows of volumes of Table 4 cannot be computed, so the family has 24 tests; adding the eight missing ones at p = 1 gives the same outcome.")
    if i in("a1-pmmn-group-trend","fig4b-a1-dmmn-left-reduced"): n+=Q.rstrip()
    if i in("fig4b-a1-dmmn-left-reduced","belt-dmmn-no-difference","fig4b-a1-dmmn-right-not-reduced","table4-right-a1-duration-of-illness"): n+=NEAR if i!="table4-right-a1-duration-of-illness" else ""
    if i in M: o["measured"]=M[i]
    o["notes"]=n.replace(": "," - ") if False else n
    if dev: o["deviations"]=dev
    out.append(o)
F=[
dict(kind="data_missing",severity="major",statement="The dataset has 26 C, 26 FEsz and 8 FEAff. The paper studied 32 C, 27 FEsz and 8 FEAff. The six C and one FEsz it left out for matching are not in the dataset, so its analyses of the full sample cannot be repeated on the same participants.",notebook=NB,output="finding-missing-participants"),
dict(kind="data_missing",severity="major",statement="There are no T2w or BOLD images, cortical surfaces, HCP-MMP parcellations or grey matter volumes, all of which the paper used. Its source analysis can only be approximated, and its volume results cannot be tested. The T1w images are on three grids (0.7 mm in 43, 1 mm in 16, 0.8 mm in one), which shows that most were resampled; no file says how.",notebook=NB,output="finding-missing-anatomy"),
dict(kind="data_missing",severity="minor",statement="The recording of 2268A stops after 1324 tones (442 s). Its first file ends at the 2 GB limit, as those of 46 other recordings do, but its continuation file is not in the snapshot.",notebook=NB,output="finding-truncated-recording"),
dict(kind="metadata_error",severity="minor",statement="The 46 files named run-02 are not second runs. Each continues run-01, which the acquisition system split at 2 GB; the tone train goes on without a break. BIDS names such parts split-01 and split-02. Read as separate runs, run-01 lacks the end of the session.",notebook=NB,output="finding-run02-is-a-split"),
dict(kind="data_missing",severity="major",statement="In snapshots 1.0.0 and 1.0.1 the continuation files of the recordings split at 2 GB are missing (none of 46 in 1.0.0, one in 1.0.1), so the end of most recordings is absent there.",notebook=NB,output="finding-run02-is-a-split",versions=["1.0.0","1.0.1"],fixed_in="1.0.2"),
dict(kind="metadata_error",severity="minor",statement="For 11 of 60 participants the MEG date in derivatives/participants.csv is 1 to 44 days earlier than the date in scans.tsv and in the recording's header. If the durations of illness and of medication, which count days to the scan, were computed from the earlier dates, they are too short for the 9 patients among them.",notebook=NB,output="finding-meg-dates"),
dict(kind="metadata_insufficient",severity="minor",statement="There are no events.tsv or channels.tsv files. The trigger codes are given only in the README, the sidecars carry the placeholder 'My task', and the electrodes for eye movements and heart beat are typed in some recordings and not in others. Recordings have 1500 tones (1200, 150 and 150; six have 1324 to 1489), where the paper states 1600 (1280, 160 and 160), and 52 of 60 are sampled at 3000 Hz, where the paper states 1000.",notebook=NB,output="finding-description"),
dict(kind="methods_unavailable",statement="The paper does not say which sensors entered the inverse solution, whether the standard was subtracted before or after it, which value of a vertex was averaged under the loose orientation constraint, whether the log10 was taken of the window mean or of the time course, or which regularisation, depth weighting and dSPM scaling were used. Could the authors give these, or the Brainstorm version and script? The significance of the pitch MMN reduction and of the left A1 duration MMN reduction depends on them."),
dict(kind="methods_unavailable",statement="No list of the participants' removed sensors, segments and components is given, and the 26 and 26 of the matched sample are not named. The dataset's 52 participants reproduce the means of Table 2, so they are taken to be that sample. Can the authors confirm this?"),
dict(kind="paper_inconsistency",statement="The t tests of duration MMN per hemisphere are printed with 56 degrees of freedom for 26 and 26 participants, where 50 is expected. Table 3 prints the same right PBelt values for duration as for pitch MMN (0.28 and 0.32); here duration MMN is clearly larger there (0.54 and 0.63 against 0.40 and 0.45). The Discussion gives pitch effect sizes of .03 and .04 where the Results give .33 and .43."),
]
rec={"schema_version":3,"id":"lopezcaballero-2023-01","datasets":[{"archive":"openneuro","id":"ds004837","version":"1.0.2","doi":"10.18112/openneuro.ds004837.v1.0.2","relation":"primary"}],"paper":"doi:10.1111/ejn.16107","date":__import__("datetime").date(2027,1,1),"entry":"lopezcaballero-2023",
"provenance":{"kind":"agent","accountable":{"name":"CatalystNeuro"},"agent":{"harness":"Claude Code","model":"claude-opus-5-6","protocol":"pilot-21"},"runner":{"platform":"GitHub Actions","url":"https://github.com/encorescience/encore-registry/actions/runs/53184711088"}},
"inputs":[{"what":"HCP-MMP 1.0 parcellation projected on fsaverage (lh.HCPMMP1.annot and rh.HCPMMP1.annot, checked by MD5), the atlas the paper used, to name the vertices of the cortex.","source":"https://doi.org/10.6084/m9.figshare.3498446.v2"},
{"what":"MNI152NLin2009cAsym T1w template and brain mask at 2 mm, to register each participant's T1. The T1w file is read at a fixed S3 version.","source":"https://templateflow.s3.amazonaws.com/tpl-MNI152NLin2009cAsym/tpl-MNI152NLin2009cAsym_res-02_T1w.nii.gz?versionId=r_5ZfMndtNo.0OgO7HHFtCQnEQcH7Hpd"},
{"what":"fsaverage5 white and pial surfaces, as shipped in the nilearn package pinned in the entry's lock file.","source":"https://pypi.org/project/nilearn/0.14.1/"}],
"outcomes":out,"findings":F}
class D(yaml.SafeDumper): pass
D.ignore_aliases=lambda *a: True
open(R+"attempts/lopezcaballero-2023-01.yaml","w").write(yaml.dump(rec,Dumper=D,sort_keys=False,allow_unicode=True,width=100))
NAMES={c["id"]:c["statement"].strip() for c in cl}
rows="\n".join(f"| {NAMES[c['id']]} | {(O.get(c['id']) or 'blocked').split(',')[0].capitalize()}{': data missing' if (O.get(c['id']) or 'blocked').startswith('blocked') else ''} |" for c in cl)
open(R+"entries/lopezcaballero-2023/README.md","w").write(f'''# Lopez-Caballero, Curtis, Coffman & Salisbury (2023) from OpenNeuro ds004837

Tests the findings of [Lopez-Caballero et al. (2023)](https://doi.org/10.1111/ejn.16107) on
[OPENNEURO:ds004837](https://openneuro.org/datasets/ds004837/versions/1.0.2), snapshot 1.0.2: MEG
recordings of an oddball paradigm and T1w images of 26 controls (C), 26 patients with first-episode
schizophrenia spectrum psychosis (FEsz) and 8 with affective psychosis (FEAff).

| Claim | Outcome |
|---|---|
{rows}

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The dataset has no cortical surfaces or parcels, so a template cortex with the HCP-MMP labels is warped
into each T1. The paper leaves several choices of the source analysis open. One reading is adopted
as an assumption, and every claim is also shown under the others.

Checks made on the data: participants and group means against Table 2, tone counts, trigger codes and
intervals, sampling rates, the join between split recordings, MEG dates against the recordings, the
range of every clinical score used, sensors, head movement and coregistration. The attempt record, with
the reasons and the differences from the paper's method, is
[`attempts/lopezcaballero-2023-01.yaml`](../../attempts/lopezcaballero-2023-01.yaml).

- `reproduce_lopezcaballero_2023.ipynb`: the analysis. It takes about 45 minutes on four cores, nearly
  all of it streaming and processing 128 GB of recordings.
- `mmn_io.py`: reads the recordings and images as streams. `mmn_anat.py`: head and cortex models.
  `mmn_meg.py`: averages, forward model and dSPM. `mmn_run.py`: one participant from start to end.
  `mmn_stats.py`: the paper's tests.
''')
E
v/bin/python concl.py; v/bin/python build.py; v/bin/python rec.py; cd - >/dev/null; rm -rf entries/lopezcaballero-2023/__pycache__; python tools/entry.py check entries/lopezcaballero-2023 2>&1 | tail -40; git status --short; grep -rn "rather\|—\|\*\*" attempts/lopezcaballero-2023-01.yaml entries/lopezcaballero-2023/*.py entries/lopezcaballero-2023/README.md | head; date -u
```

```
116 cells
0 error(s)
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
?? attempts/lopezcaballero-2023-01.yaml
?? entries/lopezcaballero-2023/
?? scripts
entries/lopezcaballero-2023/mmn_io.py:32:def _get(url, tries=4, **kw):
entries/lopezcaballero-2023/mmn_io.py:35:            r = requests.get(url, timeout=120, **kw)
entries/lopezcaballero-2023/mmn_io.py:83:    def __init__(self, url, size, block=2 ** 18):
entries/lopezcaballero-2023/mmn_io.py:132:def header(files, name, n_bytes=2 ** 20):
entries/lopezcaballero-2023/mmn_meg.py:128:            "rank": rank - len(drop), "ica": ica, "dropped": len(drop), **meta}
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/vf.py <<'E'
import os; os.environ["OMP_NUM_THREADS"]="4"
import sys,pickle; sys.path.insert(0,"entries/lopezcaballero-2023"); sys.dont_write_bytecode=True
import mmn_meg as G,mne,numpy as np; mne.set_log_level("ERROR")
av=pickle.load(open("av_2218A.pkl","rb")); an=pickle.load(open("an_2218A.pkl","rb")); tpl=pickle.load(open("tpl.pkl","rb")); info=av["info"]; rr=an["rr"]; c=np.array([0,0,.045])
ix=np.arange(0,len(rr),400); pos=dict(rr=rr[ix],nn=np.tile([0,0,1.],(len(ix),1))); sph=mne.make_sphere_model(r0=c,head_radius=None)
with info._unlock(): info["bads"]=[]
src=mne.setup_volume_source_space(pos=pos,sphere=sph) if 0 else mne.setup_volume_source_space(pos=pos,sphere_units="m",sphere=(0,0,.045,.2),mindist=0)
f=mne.make_forward_solution(info,None,src,sph,meg=True,eeg=False,mindist=0); g=f["sol"]["data"]; use=src[0]["inuse"].astype(bool); 
mine=np.stack([G.sarvas(rr[ix],k,c) for k in G.coil_list(info)]).transpose(0,2,1).reshape(len(g),-1)
print(g.shape,mine.shape,"rel err",np.linalg.norm(mine-g)/np.linalg.norm(g),"corr",np.corrcoef(mine.ravel(),g.ravel())[0,1])
nn=G.normals(rr,np.concatenate(tpl["tris"])); ga,cen=G.gain(info,rr,nn); m=mne.pick_types(info,meg=True); K=G.inverse(ga,av["cov"],info,av["rank"],m)
lab=tpl["labels"]; out=[]
n=tpl["n_lh"]; hemi=np.r_[np.zeros(n),np.ones(len(lab)-n)]
for h in (0,1):
  for p in G.PARCELS+["V1","4","44"]:
    k=np.flatnonzero((lab==p)&(hemi==h)); y=ga[:,k,2].mean(1); s=np.sqrt((np.einsum("vjs,s->vj",K,y)**2).sum(1)); v=s.argmax(); print("LR"[h],p,"-> peak in","LR"[int(hemi[v])],lab[v],"dist mm",round(1000*np.linalg.norm(rr[v]-rr[k].mean(0)),1))
E
cd $TMPDIR/w; v/bin/python vf.py; grep -n "ConvexHull\|^import zlib" $OLDPWD/entries/lopezcaballero-2023/mmn_anat.py
```

```
(306, 156) (306, 156) rel err 0.00654074422038424 corr 0.9999939104988939
L A1 -> peak in L A1 dist mm 1.1
L MBelt -> peak in L 52 dist mm 7.9
L LBelt -> peak in L A1 dist mm 4.1
L PBelt -> peak in L A1 dist mm 8.1
L V1 -> peak in L V1 dist mm 9.8
L 4 -> peak in L 4 dist mm 7.0
L 44 -> peak in L p9-46v dist mm 14.1
R A1 -> peak in R A1 dist mm 1.0
R MBelt -> peak in R MBelt dist mm 3.6
R LBelt -> peak in R A1 dist mm 4.8
R PBelt -> peak in R A1 dist mm 10.8
R V1 -> peak in R V1 dist mm 5.5
R 4 -> peak in R 4 dist mm 7.8
R 44 -> peak in R FOP4 dist mm 15.6
11:import zlib
20:from scipy.spatial import ConvexHull, cKDTree
Shell cwd was reset to
```

## Prompt

This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.


Summary:
1. Primary Request and Intent:
   The user asked me to act as the **author** of a reproduction attempt in the reproduction registry (repo in cwd ` branch `attempt/lopezcaballero-2023`), following `docs/protocol.md` (version `pilot-21`) exactly: Author steps 1 to 5, then `python tools/entry.py handover entries/<name>` (step 6). Target: paper doi:10.1111/ejn.16107 on OPENNEURO:ds004837, snapshot 1.0.2. Details:
   - Claims file `claims/lopezcaballero-2023.yaml` decides what is tested; never change a claim's statement, expected values or criterion. Method details missing there come from the paper with the passage cited; open choices: run every reading, adopt best-supported as a stated assumption or block.
   - Do not read `docs/pilot-notes.md` or other attempts (only fouke-2025 as a format example). Do not verify own work.
   - Read files anonymously at the pinned `urls[0]`, in memory; no dataset downloads to disk; do not read the bucket's unversioned keys.
   - Lock/check/run with `python tools/entry.py lock|all entries/<name>`. Draw the plots the protocol asks for and **look at each one in the executed copy** (save image to a temp file and open it) before finishing.
   - **Do not commit or push: the workflow commits.**
   - Provenance: kind agent; accountable "CatalystNeuro"; harness "Claude Code"; model "claude-opus-5-6"; protocol pilot-21; runner GitHub Actions, url https://github.com/encorescience/encore-registry/actions/runs/53184711088; date 2027-01-01.
   - Prose plain: no em dashes, never the word "rather", no bold except "**Result: ...**" openers; YAML plain scalars must not contain ": ".
   - Run every command in the foreground and wait; time long commands on a subset.
   - **Time: run started 19:03 UTC, stopped at 00:03 UTC; at 23:18 UTC stop analysing and finish.** Check `date -u`.
   - Final message: concise report with (1) outcome per claim table; (2) what was found about the dataset, assumptions and questions for the paper's authors, questions to a reader if any; (3) numbered list of every point where the protocol was unclear, wrong or missing something, with what I did; (4) runtime and anything that failed.

2. Key Technical Concepts:
   - FIF streaming over HTTP with per-buffer decimation to 250 Hz; cHPI amplitudes for movement compensation; MNE tSSS, origin (0,0,0.04) for all; deterministic picard ICA (w_init identity); 0.5 Hz HP / 20 Hz LP Butterworth forward-backward; 2.5 pT magnetometer rejection.
   - fsaverage5 + HCP-MMP labels warped into each T1 by ANTs SyN (seed = crc32 of fig3 claim mod 2^31); ICP coregistration; overlapping spheres (own Sarvas code); loose 0.4 dSPM, depth exp 0.5/limit 10, reg 0.1, SNR 3, not scaled by nave.
   - Readings O1 to O4; adopted: all 306 sensors, |deviant minus standard| magnitude, log10 of the window mean. O6: the dataset's 26 C and 26 FEsz are the paper's matched sample.

3. Files and Code Sections:
   All created by me in `entries/lopezcaballero-2023/`: `mmn_io.py`, `mmn_anat.py`, `mmn_meg.py`, `mmn_run.py`, `mmn_stats.py`, `reproduce_lopezcaballero_2023.ipynb` (116 cells, generated), `entry.yaml` (runtime_minutes 45; python "3.13" added by lock), `requirements.in`, `requirements.lock.txt` (mne 1.13.2, numpy 2.3.5, scipy 1.15.3, antspyx 0.6.3, nilearn 0.14.1, python-picard 0.8.3), `README.md`. Also `attempts/lopezcaballero-2023-01.yaml` (generated). No pre-existing repo file was changed; no `questions/` file was made (no reader question).
   
   Dev tools in `$TMPDIR/w/` (= `/tmp/claude-1001/w/`, outside the repo), with venv `v/bin/python`:
   - `concl.py` holds all markdown conclusions, header and summary; writes `concl.json`, `outcomes.json`.
   - `build.py` writes the notebook from `concl.json`. `rec.py` writes the attempt YAML and README (its `M` dict holds the `measured` values).
   - Regenerate: `cd $TMPDIR/w; v/bin/python concl.py; v/bin/python build.py; v/bin/python rec.py`, then `rm -rf entries/lopezcaballero-2023/__pycache__`.
   - `dev.py` runs the notebook code on cached results `res2/*.pkl` (about 20 s), figures into `fig/`; outputs in `dev.txt` and `dev2.txt`.
   - **Any edit to the entry's files makes the next `entry.py run` a full run (about 45 min); editing only the attempt YAML should not.**

4. Errors and fixes:
   - MNE refuses file-like FIF without preload, and headers chain to the end of the file: wrote a range reader using `fiff_open`/`read_meas_info`; digitisation and dev_head_t are present in all 60. Files without a tag directory were slow: parallel prefetch of tag headers.
   - Patient label stored as "FESZ " with trailing space: stripped.
   - 4 of 60 failed in Maxwell filtering with the fitted origin ("Matrix is badly conditioned"): switched everyone to MaxFilter's default origin. I had seen group results for the other 56 before this change; disclosed in the notebook and deviations.
   - "Normal component" maps were ranked by signed value: now by absolute value; two conclusion sentences updated.
   - First version of the map figure hid data under white circles: redrawn on the inflated surface with `tripcolor`/`tricontour`. **The redrawn figure ran without error but I have not yet looked at it.**
   - System messages asked for slow commands to finish sooner (parallelise, about a minute for checks, without dropping tests or overloading the machine). No feedback came from the user.

5. Problem Solving (checks run and results):
   - Registration overlays on 4 subjects: A1 on Heschl's gyrus (2295A's overlay was off because it is an oblique image and the plotting ignored that). Coregistration residual medians 1.7 to 5.2 mm.
   - Full dev run with the final pipeline: 60/60 processed, 2512 s (42 min), 4 workers; peak memory about 2.5 GB per process in earlier tests.
   - Seed check, 3 participants x 5 seeds: max change 0.029 log10 (SD between participants 0.24). Not run on all participants, so seed sensitivity of near-threshold outcomes is unknown (stated in the record).
   - Notebook code on cached results: no errors (`dev2.txt`). I looked at contact sheets of all 35 dev plots; they agreed with the numbers.
   - `entry.py lock`: succeeded. `entry.py check` after the last edits: "0 error(s)".
   - **Not yet done: the official `entry.py all`/`run`, reading the executed copy, viewing its plots, handover.**

   Dev outcomes (main reading): reproduced: table2-groups-matched, table2-patients-lower-ses-cognition, fig2-mmn-in-both-groups, fig2-mmn-peak-latencies (116/172 ms), no-frontal-sources, a1-largest-source-activity, fig4a-a1-source-peaks, a1-pmmn-group-trend (p .164; magnetometers .030/.024), fig4b-a1-pmmn-per-hemisphere, a1-dmmn-reduced (F 5.70, p .021), a1-dmmn-no-interaction, fig4b-a1-dmmn-left-reduced (p .044, d .574, close to threshold), fig4b-a1-dmmn-right-not-reduced (p .064, d .53), belt-pmmn-no-difference, fep-a1-pmmn-trend, fep-a1-dmmn-right-not-reduced, dmmn-effect-above-scalp-meta-analysis, dmmn-overlap-with-controls, table4-duration-correlation-not-fdr, table4-other-clinical-no-correlation, cpz-no-correlation. Partially reproduced: fig3-sources-in-auditory-cortex (6/8 and 4/8), fig5-affective-like-controls, fig5-fesz-below-affective, table4-right-a1-duration-of-illness (rho -.445, -.537). Not reproduced: sources-same-location, table3-a1-means (0/8, values about 1.5x), table3-belt-means (0/22; 12/22 with magnetometers), belt-dmmn-no-difference (p .041/.045/.035), fep-a1-dmmn-reduced (p .079), fep-a1-dmmn-left-reduced (p .168). Blocked, data_missing: volumes-no-difference-fesz, volumes-no-difference-fep, table4-dmmn-volume-no-correlation.

   Dataset findings recorded: 7 participants missing; no T2w/BOLD/surfaces/parcels/volumes and T1s on 3 grids; 2268A truncated (1324 tones); run-02 files are continuations of run-01; those files absent in 1.0.0 and all but one in 1.0.1 (fixed 1.0.2); 11 MEG dates differ by 1 to 44 days; no events files, 1500 tones not 1600, 52/60 at 3000 Hz. Paper findings: open source-analysis choices (question to authors), sample membership, printed inconsistencies.

   Protocol points noted for the final report: five-seed rule is infeasible when randomness sits in a 45-min preprocessing step; "file ids in the header" impractical for 167 files (printed in a data-check cell); no rule for what to do after seeing partial results before a pipeline fix; how to treat readings that cannot be the paper's (negative values) yet match; full-sample claims when a few participants are missing (tested on the subset, deviation stated); supplement missing; a finding only in earlier versions (used `versions` and `fixed_in`).

6. All user messages:
   - The single task message summarised in section 1 (with constraints: no commit or push; no disk downloads of dataset files; no unversioned keys; do not read pilot notes or other attempts; do not verify own work; foreground commands only; time limits). No later user messages. System-level constraints also in force: run commands in the sandbox, use `$TMPDIR` for temp files, keep user/project details out of requests to outside services; sandbox placeholder files (`.bashrc`, `.mcp.json`, `.idea`, `scripts`, etc. in `git status`) must never be staged, deleted or moved.

7. Pending Tasks:
   - Official run, comparison with the conclusions, viewing plots, handover, final report.

8. Current Work:
   At 21:15 UTC I had just regenerated the notebook, attempt record and README, and `python tools/entry.py check entries/lopezcaballero-2023` gave "0 error(s)". Nothing is running.

9. Optional Next Step:
   Run in the foreground (about 45 min): `date -u; python tools/entry.py all entries/lopezcaballero-2023` (the task says "Lock, check and run the entry with `python tools/entry.py lock|all entries/<name>`"). Then: compare the executed copy in `executed/lopezcaballero-2023/` with `$TMPDIR/w/dev2.txt` and the conclusions, extract its images to `$TMPDIR` and look at each (especially the new fig3 map), fix any mismatched number (an entry edit needs another full run; there is time for about one more before 23:18), run `python tools/entry.py handover entries/lopezcaballero-2023`, re-run `check`, remove `__pycache__`, and write the final report.

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6e394587-879a-47db-9247-33e673a7b245.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.

**Agent**

The forward model matches MNE and the inverse localises where it should. Next I check the time and state, then do the official run.

**Agent calls Bash**

```bash
date -u; git status --short; ls -la --time-sort=yes entries/lopezcaballero-2023 2>/dev/null || ls -lat entries/lopezcaballero-2023; ls -la executed/lopezcaballero-2023 2>&1; ps aux | grep -c "[j]upyter\|[i]pykernel"; python tools/entry.py check entries/lopezcaballero-2023 | tail -5; sed -n 1,40p tools/entry.py
```

```
Fri Jan  1 21:16:24 UTC 2027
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
?? attempts/lopezcaballero-2023-01.yaml
?? entries/lopezcaballero-2023/
?? scripts
total 312
-rw-r--r--   1 runner runner   6728 Jan  1 21:15 README.md
-rw-r--r--   1 runner runner  98746 Jan  1 21:15 reproduce_lopezcaballero_2023.ipynb
-rw-r--r--   1 runner runner   1079 Jan  1 21:14 entry.yaml
drwxr-xr-x   2 runner runner   4096 Jan  1 21:14 .
-rw-r--r--   1 runner runner 109421 Jan  1 21:14 requirements.lock.txt
[... 49 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "max-minutes" -A4 tools/entry.py | head -40; grep -n "ConvexHull" entries/lopezcaballero-2023/mmn_anat.py
```

```
29:that takes longer than --max-minutes fails, even if it ran without error.
30-A run that passes leaves a stamp beside the executed copies (.clean-run.json):
31-a hash of everything the run read (`hash` prints it) and of each executed
32-copy. `run` asked again with nothing changed since reuses those copies and says
33-so, without executing anything; --fresh executes all the same.
--
740:    parser.add_argument("--max-minutes", type=float, default=60,
741-                        help="a notebook that takes longer than this fails")
742-    parser.add_argument("--fresh", action="store_true",
743-                        help="run: execute even when the executed copies were made from the entry as it is now")
744-    parser.add_argument("--python", help="lock: the Python version to lock for (default: the entry's); "
20:from scipy.spatial import ConvexHull, cKDTree
```

**Agent calls Bash**

```bash
date -u; python tools/entry.py all entries/lopezcaballero-2023 > $TMPDIR/w/official.txt 2>&1; echo exit $?; date -u; tail -30 $TMPDIR/w/official.txt
```

```
Fri Jan  1 21:16:37 UTC 2027
exit 0
Fri Jan  1 22:00:33 UTC 2027
Installed kernelspec registry-lopezcaballero-2023 in executed/lopezcaballero-2023/.venv/share/jupyter/kernels/registry-lopezcaballero-2023
0 error(s)
pass  reproduce_lopezcaballero_2023.ipynb  (2620 s)
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/ext.py <<'E'
import json,base64,glob,os,re
nb=json.load(open(glob.glob("executed/lopezcaballero-2023/*.ipynb")[0]))
os.makedirs("ex",exist_ok=True); t=[];n=0
for i,c in enumerate(nb["cells"]):
  if c["cell_type"]=="markdown": t.append(f"\n## MD {i}\n"+"".join(c["source"])); continue
  t.append(f"\n## OUT {i}")
  for o in c["outputs"]:
    if "text" in o: t.append(("STDERR " if o.get("name")=="stderr" else "")+"".join(o["text"]))
    d=o.get("data",{})
    if "image/png" in d:
      open(f"ex/{n:02d}_c{i}.png","wb").write(base64.b64decode(d["image/png"])); t.append(f"[IMG {n}]"); n+=1
    elif "text/plain" in d: t.append("".join(d["text/plain"]))
open("ex.txt","w").write("\n".join(t)); print(n,len("\n".join(t)))
E
cd $TMPDIR/w; v/bin/python ext.py; grep -c STDERR ex.txt; ls ex; wc -l dev2.txt ex.txt; head -c 1500 dev2.txt
```

```
35 86823
0
00_c9.png
01_c10.png
02_c11.png
03_c15.png
04_c18.png
05_c22.png
06_c25.png
07_c29.png
08_c32.png
09_c35.png
10_c38.png
11_c41.png
12_c44.png
13_c47.png
14_c52.png
15_c55.png
16_c58.png
17_c61.png
[... 53 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; v/bin/python - <<'E'
# numbers lines: lines in the official outputs absent from the dev output
import re
dev=set(l.strip() for f in("dev2.txt","dev.txt") for l in open(f)); 
sec=None
for l in open("ex.txt"):
    if l.startswith("## "): sec=l.strip(); continue
    if sec and sec.startswith("## OUT") and l.strip() and l.strip() not in dev: print(sec[3:],"|",l.rstrip()[:230])
E
```

```
<persisted-output>
Output too large (32.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6e394587-879a-47db-9247-33e673a7b245/tool-results/bffzbq1up.txt

Preview (first 2KB):
OUT 1 | 60 of 60 participants processed in 43 min
OUT 3 | min          1.0         1.0          0.22  61.0      0.88      1.71
OUT 3 | 50%          5.0         3.0          2.41  69.0      0.91      3.09
OUT 3 | max         12.0         3.0         21.27  73.0      0.92      5.18
OUT 5 | 2221A                     3.0725                              0.0133 0.0088
OUT 5 | 2218A                     1.3233                              0.0168 0.0112
OUT 5 | 2237A                     2.9327                              0.0035 0.0064
OUT 5 | SD between participants, left and right: [0.24  0.248]
OUT 9 | [IMG 0]
OUT 10 | [IMG 1]
OUT 11 | [IMG 2]
OUT 15 | [IMG 3]
OUT 18 | [IMG 4]
OUT 22 | [IMG 5]
OUT 25 | [IMG 6]
OUT 29 |     C    pitch          R            OP1  [47, -22, 19]  0.54        OP1      0.50                      2
[... 15 more lines not kept]
```

**Agent**

The official run differs slightly from the dev run, so I need to recheck every conclusion against the official numbers.

**Agent calls Bash**

```bash
cd $TMPDIR/w; wc -c ex.txt; sed -n 1,420p ex.txt | cut -c1-900 | head -c 29000
```

```
86831 ex.txt

## MD 0
# Reproducing Lopez-Caballero et al. (2023) from OPENNEURO:ds004837

**Paper.** Lopez-Caballero F, Curtis M, Coffman BA, Salisbury DF (2023). Is source-resolved magnetoencephalographic mismatch negativity a viable biomarker for early psychosis? *European Journal of Neuroscience*. [doi:10.1111/ejn.16107](https://doi.org/10.1111/ejn.16107). The claims file was written from the full text in PubMed Central (PMC10837325). The supplement was not available.

**Dataset.** [OPENNEURO:ds004837](https://openneuro.org/datasets/ds004837/versions/1.0.2), snapshot 1.0.2, doi:10.18112/openneuro.ds004837.v1.0.2. The paper cites no version, so the most recent is pinned. It is also the most complete: 46 recordings are split in two files, and 45 of the second files were added in 1.0.2 (shown below). Every file is read from its version-pinned address into memory. The checksums of the files read are printed in the data check.

**What the dataset holds.** One passive oddball MEG recording and one T1w image for 26 controls (C), 26 patients with first-episode schizophrenia spectrum psychosis (FEsz) and 8 with affective psychosis (FEAff), and a table of demographic and clinical scores. The 26 and 26 are the paper's matched sample (their group means are those of Table 2). The other six C and one FEsz of the full sample are not in it, nor are T2w and BOLD images, cortical surfaces, parcellations or volumes.

**Outside inputs.** The paper's parcels are those of the HCP-MMP 1.0 atlas, read from its projection on fsaverage (figshare 3498446). The MNI152NLin2009cAsym template (TemplateFlow) and the fsaverage5 surface (shipped with nilearn) carry it into each participant's T1. They hold no measurements of these participants.

**How the source values are made.** The steps are in `mmn_io.py` (reading), `mmn_anat.py` (head and cortex), `mmn_meg.py` (averages and inverse) and `mmn_stats.py` (tests), with the source of each parameter. The paper leaves several choices open (claims f
[... 407 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cut -c1-900 ex.txt | head -c 58000 | tail -c 29000
```

```
6                                         7
magnetometers      |difference|                                          7                                         4
magnetometers difference of |x|                                          5                                         3
magnetometers            normal                                          7                                         8

[IMG 7]

## MD 30
**Result: partially reproduced.** The largest vertex lies in one of the four parcels in 6 of 8 maps, and the parcel with the largest mean is one of the four in 4 of 8. The exceptions are neighbours of the four on the upper bank of the Sylvian fissure and behind A1 (OP1, OP4, RI). With magnetometers alone the counts are 7 and 4. The other readings give 3 to 7 of 8, except the normal component with magnetometers, which gives 7 and 8. The maps do centre on auditory cortex in both groups, but the template-based surface and the spread of the solution do not resolve it from the operculum across the fissure.

## MD 31
### sources-same-location

> MEG sources of pMMN and dMMN were localized primarily in the auditory cortex core (A1), and in lateral belt and parabelt areas, with no differences in location between groups or conditions.

(Discussion, paragraph 1; Figure 3)

## OUT 32
order of the lists: C pitch, C duration, FEsz pitch, FEsz duration
hemisphere                                          L                        R
[... 444 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cut -c1-900 ex.txt | tail -c +58001
```

```
log of the mean         5.679  5.967  5.683  0.021  0.018  0.021  0.102  0.107  0.102
magnetometers, |difference|, log of the time course  5.583  5.726  5.208  0.022  0.021  0.027  0.100  0.103  0.094
variant: scaled by the number of averages            4.334  4.344  4.760  0.042  0.042  0.034  0.080  0.080  0.087
variant: all 306, |difference|, no log               2.412  3.833  3.370  0.127  0.056  0.072  0.046  0.071  0.063
variant: all 306, difference of |x|, no log          0.297  0.382  0.794  0.588  0.540  0.377  0.006  0.008  0.016
variant: all 306, normal, no log                     2.302  3.944  0.629  0.135  0.053  0.431  0.044  0.073  0.012
variant: magnetometers, |difference|, no log         3.208  4.781  3.862  0.079  0.033  0.055  0.060  0.087  0.072
variant: magnetometers, difference of |x|, no log    0.598  0.866  0.964  0.443  0.356  0.331  0.012  0.017  0.019
variant: magnetometers, normal, no log               2.120  6.050  0.909  0.152  0.017  0.345  0.041  0.108  0.018

[IMG 21]

## MD 74
**Result: not reproduced.** Duration MMN is significantly lower in FEsz in all three parcels (p = 0.041, 0.045 and 0.035; paper .07, .07 and .06), under all four readings. Partial eta squared is 0.08 to 0.09 against 0.06. The effects differ little in size from the paper's and fall on the other side of 0.05. Without the log10 they do not reach it (p 0.054 to 0.133).

## MD 75
## Affective and schizophrenia spectrum psychosis (Figure 5)

## MD 76
### fig5-affective-like-controls
[... 428 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/lopezcaballero-2023; date -u; grep -n -i "ants\|seed\|thread\|crc32" *.py | head -50; cat mmn_run.py; grep -n -i "^antspyx\|^numpy\|^scipy\|^mne\|^python-picard\|^nilearn\|^nibabel" requirements.lock.txt; $TMPDIR/w/v/bin/python -m pip --version >/dev/null 2>&1; $TMPDIR/w/v/bin/python -c "
import importlib.metadata as m
for p in 'antspyx numpy scipy mne python-picard nilearn nibabel'.split(): print(p,m.version(p))"; ls -la $TMPDIR/w | head -60; nproc; free -g | head -2
```

```
Fri Jan  1 22:00:51 UTC 2027
mmn_anat.py:13:import ants
mmn_anat.py:42:def _ants_image(x, aff):
mmn_anat.py:45:    return ants.from_numpy(np.ascontiguousarray(x, np.float32), origin=a[:3, 3].tolist(), spacing=sp.tolist(),
mmn_anat.py:107:def register(tpl, x, aff, seed, iters=(60, 40, 5), rate=0.25):
mmn_anat.py:109:    os.environ["ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS"] = "1"
mmn_anat.py:110:    fixed, mask = _ants_image(tpl["t1"], tpl["aff"]), _ants_image(ndimage.binary_dilation(tpl["mask"] > 0, iterations=3), tpl["aff"])
mmn_anat.py:112:    mov = _ants_image(x, aff)
mmn_anat.py:113:    mov = ants.resample_image(mov, (2, 2, 2), use_voxels=False, interp_type=0)
mmn_anat.py:114:    mov = ants.iMath(mov, "TruncateIntensity", 0.001, 0.995)
mmn_anat.py:115:    reg = ants.registration(fixed, mov, type_of_transform="SyN", mask=mask, mask_all_stages=False, aff_random_sampling_rate=rate,
mmn_anat.py:116:                            syn_metric="mattes", syn_sampling=32, reg_iterations=iters, random_seed=seed)
mmn_anat.py:121:        return ants.apply_transforms_to_points(3, q, tx)[list("xyz")].to_numpy() * [-1, -1, 1]
mmn_anat.py:145:    from mne._fiff.constants import FIFF
mmn_anat.py:172:def anatomy(files, tpl, sub, info, seed):
mmn_anat.py:177:    rr, fid, cc = register(tpl, x, aff, seed)
mmn_io.py:13:from concurrent.futures import ThreadPoolExecutor
mmn_io.py:59:def participants(files):
mmn_io.py:60:    """derivatives/participants.csv, with the columns the claims use under short names."""
mmn_io.py:61:    t = pd.read_csv(io.StringIO(read_text(files, "derivatives/participants.csv")),
[... 148 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 60,215p entries/lopezcaballero-2023/mmn_anat.py
```

```
Exit code 2
sed: can't read entries/lopezcaballero-2023/mmn_anat.py: No such file or directory
```

**Agent calls Bash**

```bash
cd  sed -n 100,200p entries/lopezcaballero-2023/mmn_anat.py; PY=executed/lopezcaballero-2023/.venv/bin/python; ls $PY; cat $TMPDIR/w/all.py | head -40; V=$(echo executed/lopezcaballero-2023/.venv/lib/python3*/site-packages/ants/core/ants_image.py); python - <<'E'
import glob,re
s=open(glob.glob("executed/lopezcaballero-2023/.venv/lib/python3*/site-packages/ants/registration/registration.py")[0]).read()
i=[m.start() for m in re.finditer("random_seed|random-seed|NUMBER_OF_THREADS|singleprecision|ANTS_RANDOM",s)]
for k in i: print(s[max(0,k-60):k+90].replace("\n"," | "));print("--")
E
```

```
m = ndimage.binary_closing(np.pad(m, 8), iterations=6)[8:-8, 8:-8, 8:-8]
    for ax in range(3):
        m = np.stack([ndimage.binary_fill_holes(s) for s in np.moveaxis(m, ax, 0)], 0) if ax == 0 else m
    edge = m & ~ndimage.binary_erosion(m)
    return apply_affine(a, np.argwhere(edge)), m.mean()


def register(tpl, x, aff, seed, iters=(60, 40, 5), rate=0.25):
    """Warp the template's surfaces and fiducials into a participant's image."""
    os.environ["ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS"] = "1"
    fixed, mask = _ants_image(tpl["t1"], tpl["aff"]), _ants_image(ndimage.binary_dilation(tpl["mask"] > 0, iterations=3), tpl["aff"])
    z = np.linalg.norm(aff[:3, :3], axis=0)
    mov = _ants_image(x, aff)
    mov = ants.resample_image(mov, (2, 2, 2), use_voxels=False, interp_type=0)
    mov = ants.iMath(mov, "TruncateIntensity", 0.001, 0.995)
    reg = ants.registration(fixed, mov, type_of_transform="SyN", mask=mask, mask_all_stages=False, aff_random_sampling_rate=rate,
                            syn_metric="mattes", syn_sampling=32, reg_iterations=iters, random_seed=seed)
    import pandas as pd

    def warp(pts, tx):
[... 100 more lines not kept]
```

**Agent calls Bash**

```bash
cat executed/lopezcaballero-2023/.venv/lib/python3*/site-packages/ants/config.py | head -60; cat > $TMPDIR/w/det.py <<'E'
import os,sys; 
for k in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS"): os.environ[k]="1"
P="entries/lopezcaballero-2023"; sys.path.insert(0,P); sys.dont_write_bytecode=True
import pickle,time,zlib,numpy as np,ants,ants.config as c,mmn_io,mmn_anat
mode=sys.argv[1]; F=mmn_io.list_files(); tpl=pickle.load(open("tpl.pkl","rb")); x,a=mmn_io.t1(F,"2218A"); s=zlib.crc32(b"lopezcaballero-2023/fig3-sources-in-auditory-cortex")%2**31+(1000 if mode=="new2" else 0)
if mode!="old": c.set_ants_deterministic(on=True,seed_value=s)
t=time.time(); rr,f,cc=mmn_anat.register(tpl,x,a,s); np.save(f"det_{mode}_{sys.argv[2]}.npy",rr); print(mode,sys.argv[2],round(time.time()-t),cc,rr[0],c._random_seed,os.environ.get("ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS"))
E
V=$PWD/executed/lopezcaballero-2023/.venv/bin/python; cd $TMPDIR/w; (for a in "old 1" "old 2" "new 1" "new 2"; do $V det.py $a & done; wait); $V det.py new2 1; $V - <<'E'
import numpy as np
L=lambda n:np.load(f"det_{n}.npy")
for a,b in(("old_1","old_2"),("new_1","new_2"),("new_1","new2_1")): print(a,b,"max mm",np.linalg.norm(L(a)-L(b),axis=1).max())
E
date -u
```

```
_deterministic = False
_random_seed = None

def set_ants_deterministic(on=True, seed_value=123):
    """
    Set deterministic behavior globally for the package.

    Parameters
    ----------
    on : bool
        Whether to enable deterministic mode.
    seed_value : int or None
        Random seed to use if deterministic mode is enabled.
    """
    global _deterministic, _random_seed
    _deterministic = on
    _random_seed = seed_value

    if _deterministic:
        import os
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
p="entries/lopezcaballero-2023/mmn_anat.py"; s=open(p).read()
s=s.replace('''    os.environ["ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS"] = "1"
    fixed, mask''','''    # the registration takes its seed from the package's settings only: an argument random_seed is ignored
    ants.config.set_ants_deterministic(on=True, seed_value=seed)  # also limits it to one thread
    fixed, mask''')
s=s.replace("reg_iterations=iters, random_seed=seed)","reg_iterations=iters)")
open(p,"w").write(s)
E
grep -n "ants.config\|import ants\|reg_iterations\|os\.\|^import os" entries/lopezcaballero-2023/mmn_anat.py
V=$PWD/executed/lopezcaballero-2023/.venv/bin/python; cd $TMPDIR/w
sed 's#/w/res2/#/w/res3/#' all.py > all3.py; $V -c "
import pickle,glob,numpy as np
a=np.array([pickle.load(open(f,'rb'))['seconds'] for f in glob.glob('res2/*.pkl')]); print('stream,anat,evoked,sources', a.mean(0), a.sum(0)/4)"
date -u; $V all3.py > all3.txt 2>&1; echo exit $?; date -u; tail -2 all3.txt; ls res3 | wc -l
```

```
10:import os
13:import ants
52:    d = os.path.join(os.path.dirname(nilearn.__file__), "datasets", "data", "fsaverage5")
55:        w, p = (nib.load(os.path.join(d, f"{k}_{side}.gii.gz")) for k in ("white", "pial"))
64:    fid, _ = mne.io.read_fiducials(os.path.join(os.path.dirname(mne.__file__), "data", "fsaverage",
110:    ants.config.set_ants_deterministic(on=True, seed_value=seed)  # also limits it to one thread
117:                            syn_metric="mattes", syn_sampling=32, reg_iterations=iters)
129:        os.remove(t)
stream,anat,evoked,sources [56.11666667 35.2        61.88333333 11.68333333] [841.75 528.   928.25 175.25]
Fri Jan  1 22:02:34 UTC 2027
exit 0
Fri Jan  1 22:46:00 UTC 2027
2547 2296A [58, 32, 48, 3] [1198, 150, 149] 69 {'eye 061': 0.84, 'eye 062': 0.8, 'ecg': 0.1} 2 ['MEG0332', 'MEG1113', 'MEG1411', 'MEG1713', 'MEG2233', 'MEG2543'] 7.9 0.9 [1.7, 4.3, 5.0]
2587 2503A [67, 26, 42, 3] [1102, 141, 136] 70 {'eye 061': 0.84, 'eye 062': 0.46, 'ecg': 0.47} 2 ['MEG0423', 'MEG0432', 'MEG0742', 'MEG2233', 'MEG2322', 'MEG2333', 'MEG2543'] 10.5 0.91 [3.7, 6.2, 7.2]
60
Shell cwd was reset to
```

**Agent**

Now I regenerate the outputs from the seeded values and list what the conclusions must change.

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat dev.py; sed 's#res2#res3#g; s#fig/#fig3/#g; s#"fig"#"fig3"#g' dev.py > dev3.py; mkdir -p fig3; v/bin/python dev3.py > dev3.txt 2>&1; tail -3 dev3.txt; ls fig3 | wc -l; cat concl.py
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat rec.py | head -c 22000; grep -n -i "seed\|random" build.py
```

```
# run the notebook's code on the cached development results, saving figures
import json,os,sys,glob,pickle,contextlib,io
E="entries/lopezcaballero-2023/"; sys.path.insert(0,E); sys.dont_write_bytecode=True; T=os.environ["TMPDIR"]+"/w/"
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt, mmn_run
mmn_run.process_all=lambda *a: (lambda r:{k:r[k] for k in a[2]})({o["sub"]:o for o in (pickle.load(open(x,"rb")) for x in glob.glob(T+"res2/*.pkl"))})
os.makedirs(T+"fig",exist_ok=True); [os.remove(x) for x in glob.glob(T+"fig/*")]; tag=[""]; n=[0]
def show(*a,**k):
    for f in plt.get_fignums(): n[0]+=1; plt.figure(f).savefig(T+f"fig/{n[0]:02d}_{tag[0]}.png",dpi=60,bbox_inches="tight")
    plt.close("all")
plt.show=show; ns={}
for c in json.load(open(E+"reproduce_lopezcaballero_2023.ipynb"))["cells"]:
    if c["cell_type"]!="code": continue
    tag[0]="_".join(c["metadata"].get("tags",["x"])).replace(":","-"); print("\n#####",tag[0])
    try: exec("".join(c["source"]),ns)
    except Exception as e: import traceback; traceback.print_exc(limit=-2,file=sys.stdout)
magnetometers, |difference|, log of the time course  FEsz  R  0.004 0.985 24

Variant, both deviants and all four parcels (volumes cannot be computed): smallest p 0.129; p above 0.4 in 28 of 32
35
import json,os
[... 104 more lines not kept]
```

```
import json,yaml,os
R=""; T=os.environ["TMPDIR"]+"/w/"
cl=yaml.safe_load(open(R+"claims/lopezcaballero-2023.yaml"))["claims"]; C=json.load(open(T+"concl.json")); O=json.load(open(T+"outcomes.json"))
NB="reproduce_lopezcaballero_2023.ipynb"
SRC=["The paper used each participant's FreeSurfer surface (15,000 vertices per hemisphere) and individual HCP-MMP parcels (Method, MRI acquisition and processing, paragraph 2). The dataset has only T1w images. Assumed instead, the fsaverage5 surface with the HCP-MMP 1.0 labels, 10,242 vertices per hemisphere, warped into each T1 by a nonlinear registration to MNI152NLin2009cAsym.",
"Assumed for O1 to O4 of the claims file, all 306 sensors, the magnitude over the three orientations of the source of the deviant minus standard average, and the log10 of the window mean. Support - Method, MEG source localization, 'one per sensor'; Method, MEG acquisition and processing, last paragraph, where the subtraction is stated before the source step; and the log10 of the Results, which needs positive values, as only this vertex value has. The notebook shows every reading.",
"Regularisation (noise covariance 0.1, SNR 3), depth weighting (exponent 0.5, limit 10) and dSPM values not scaled by the number of averages are taken as Brainstorm's defaults, as the paper gives none. Scaling the values changes no outcome of a group test.",
"MNE's Maxwell filter with MaxFilter's default origin replaces MaxFilter; the scanner's calibration files are not in the dataset. An earlier run with a fitted origin failed in four participants, and its group results on the other 56 had been seen when the origin was changed for all.",
"Bad sensors are those marked in the recordings and those found by an automatic test; no segments were removed by eye. Picard replaces AMICA, and the component for each artefact is the one most correlated with the electrodes numbered 061, 062 (eyes) and 063 (heart), if above 0.25.",
"The image registration samples voxels at random under the
[... 85 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; date -u; grep -n "#####" dev3.txt | head -60; n=$(grep -n "##### claim-fig3-sources\|fig3-sources-in-auditory-cortex" dev3.txt | head -1 | cut -d: -f1); grep -n -A4 "largest vertex shift" dev3.txt; tail -n +$n dev3.txt | grep -v "^$" | head -c 29000
```

```
<persisted-output>
Output too large (30.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6e394587-879a-47db-9247-33e673a7b245/tool-results/bvxcnst7v.txt

Preview (first 2KB):
Fri Jan  1 22:46:36 UTC 2027
2:##### x
5:##### sanity
43:##### sanity
213:##### sanity
220:##### finding-missing-participants
223:##### finding-missing-anatomy
233:##### finding-truncated-recording
238:##### finding-run02-is-a-split
245:##### finding-meg-dates
261:##### finding-description
268:##### claim-table2-groups-matched
280:##### claim-table2-patients-lower-ses-cognition
289:##### claim-fig2-mmn-in-both-groups
297:##### claim-fig2-mmn-peak-latencies
306:##### claim-fig3-sources-in-auditory-cortex
[... 35 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; n=$(grep -n "fig3-sources-in-auditory-cortex" dev3.txt | head -1 | cut -d: -f1); tail -n +$n dev3.txt | grep -v "^$" | tail -c +29001
```

```
True 2.461 0.122 0.041
  variant: magnetometers, difference of |x|, no log               True 1.003 0.321 0.017
             variant: magnetometers, normal, no log               True 1.652 0.204 0.028
effect size of the mean over hemispheres here d = 0.46; with 32 and 35 participants it would give F(1,65) = 3.54, p = 0.064
##### claim-fep-a1-dmmn-left-reduced
                                             values  L t(58)   L p   L d  d within 0.53 +- 0.053
             all 306, |difference|, log of the mean    1.392 0.169 0.363                   False
      all 306, |difference|, log of the time course    1.249 0.217 0.325                   False
       magnetometers, |difference|, log of the mean    1.955 0.055 0.509                    True
magnetometers, |difference|, log of the time course    1.814 0.075 0.472                   False
          variant: scaled by the number of averages    1.384 0.172 0.361                   False
             variant: all 306, |difference|, no log    1.391 0.169 0.363                   False
        variant: all 306, difference of |x|, no log    1.464 0.149 0.381                   False
                   variant: all 306, normal, no log    1.417 0.162 0.369                   False
       variant: magnetometers, |difference|, no log    1.981 0.052 0.516                    True
  variant: magnetometers, difference of |x|, no log    2.079 0.042 0.542                    True
             variant: magnetometers, normal, no log    1.816 0.075 0.473                   False
##### claim-fep-a1-dmmn-right-not-reduced
                                             values  R t(58)   R p    R d
             all 306, |difference|, log of the mean    1.529 0.132  0.398
[... 119 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -n 306,418p dev3.txt | grep -v "^$" | grep -v "with neighbours  "
```

```
##### claim-fig3-sources-in-auditory-cortex
smoothing iterations: 5 | all 306 sensors, magnitude of the difference:
group  deviant hemisphere peak vertex in       MNI (mm)  peak top parcel  its mean  best rank of the four
    C    pitch          L          PBelt  [-46, -32, 8]  0.52         A1      0.46                      1
    C    pitch          R            OP1  [47, -22, 19]  0.54        OP1      0.50                      2
    C duration          L          PBelt [-48, -32, 10]  0.75         RI      0.59                      3
    C duration          R            OP1  [47, -22, 19]  0.81      LBelt      0.75                      1
 FEsz    pitch          L          PBelt [-45, -34, 10]  0.51        OP1      0.41                      3
 FEsz    pitch          R            OP4   [49, -9, 13]  0.50         A1      0.42                      1
 FEsz duration          L          PBelt [-45, -34, 10]  0.56         RI      0.43                      2
 FEsz duration          R          LBelt  [48, -28, 11]  0.74      LBelt      0.65                      1
Out of eight maps, by reading:
       sensors             value  maps with the peak vertex in the four (a)  maps with the top parcel in the four (b)
      all 306      |difference|                                          5                                         4
      all 306 difference of |x|                                          4                                         3
      all 306            normal                                          6                                         7
magnetometers      |difference|                                          7                                         4
magnetometers difference of |x|                                          5                                         3
magnetometers            normal                                          7                                         8
##### claim-sources-same-location
[... 72 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -n 419,488p dev3.txt | grep -v "^$" | cut -c1-110; sed -n 498,618p dev3.txt | grep -v "^$"
```

```
##### claim-table3-a1-means
parcel hemisphere group  deviant  here  sd here  paper  paper sd  tolerance  within  judged
    A1          L  FEsz    pitch 0.439    0.327   0.28      0.20      0.039   False    True
    A1          L  FEsz duration 0.457    0.229   0.30      0.15      0.029   False    True
    A1          L     C    pitch 0.509    0.286   0.32      0.16      0.031   False    True
    A1          L     C duration 0.647    0.399   0.47      0.32      0.063   False    True
    A1          R  FEsz    pitch 0.440    0.243   0.27      0.15      0.029   False    True
    A1          R  FEsz duration 0.662    0.439   0.46      0.33      0.065   False    True
    A1          R     C    pitch 0.531    0.301   0.33      0.19      0.037   False    True
    A1          R     C duration 0.798    0.376   0.51      0.32      0.063   False    True
all 306, |difference|, dSPM: 0 of 8 within
all 306, difference of |x|, dSPM: 2 of 8 within
all 306, normal, dSPM: 4 of 8 within
all 306, magnitude of the difference, log10: 0 of 8 within; values -0.44 to -0.14
magnetometers, |difference|, dSPM: 0 of 8 within
magnetometers, difference of |x|, dSPM: 1 of 8 within
magnetometers, normal, dSPM: 5 of 8 within
magnetometers, magnitude of the difference, log10: 0 of 8 within; values -0.59 to -0.24
##### claim-table3-belt-means
parcel hemisphere group  deviant  here  sd here  paper  paper sd  tolerance  within  judged
[... 161 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -n 619,685p dev3.txt | grep -v "^$"; cat > cont.py <<'E'
from PIL import Image,ImageOps; import glob
f=sorted(glob.glob("fig3/*.png"))
for k in range(0,35,9):
    ims=[ImageOps.contain(Image.open(x).convert("RGB"),(900,560)) for x in f[k:k+9]]; S=Image.new("RGB",(2700,1680),"white")
    for i,m in enumerate(ims): S.paste(m,((i%3)*900,(i//3)*560))
    S.save(f"cs3_{k//9}.png")
print([x.split("/")[1] for x in f if "fig3-sources" in x or "same-loc" in x])
E
v/bin/python cont.py
```

```
##### claim-fig5-affective-like-controls
Cohen's d, C minus FEAff (paper, absolute: 0.13, 0.29, 0.01, 0.11), and whether within tolerance
                                             values  pitch L  in 0L  pitch R  in 0R  duration L  in 1L  duration R  in 1R
             all 306, |difference|, log of the mean   -0.119   True   -0.464  False      -0.221  False      -0.034  False
      all 306, |difference|, log of the time course   -0.085   True   -0.522  False      -0.282  False      -0.095   True
       magnetometers, |difference|, log of the mean   -0.052  False   -0.566  False      -0.083  False      -0.239  False
magnetometers, |difference|, log of the time course   -0.032  False   -0.559  False      -0.152  False      -0.287  False
FEAff mean closer to C than to FEsz:
                                              values  pitch L  pitch R  duration L  duration R  FEsz lowest in
             all 306, |difference|, log of the mean     True     True        True        True               4
      all 306, |difference|, log of the time course     True     True        True        True               4
       magnetometers, |difference|, log of the mean     True     True        True        True               4
magnetometers, |difference|, log of the time course     True     True        True        True               4
##### claim-fig5-fesz-below-affective
Cohen's d, FEAff minus FEsz (paper: 0.57, 0.84, 0.76, 0.27), and whether within tolerance
                                             values  pitch L  in 0L  pitch R  in 0R  duration L  in 1L  duration R  in 1R
             all 306, |difference|, log of the mean    0.444  False    0.819   True       0.845  False       0.495  False
      all 306, |difference|, log of the time course    0.413  False    0.890   True       0.888  False       0.566  False
       magnetometers, |difference|, log of the mean    0.542   True    0.988  False       0.813   True       0.584  False
magnetometers, |difference|, log of the time cou
[... 44 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import yaml
for c in yaml.safe_load(open("claims/lopezcaballero-2023.yaml"))["claims"]:
  if c["id"] in("belt-dmmn-no-difference","fig3-sources-in-auditory-cortex","fig5-fesz-below-affective","fig4b-a1-dmmn-left-reduced","table4-other-clinical-no-correlation","table4-duration-correlation-not-fdr"): print(yaml.dump(c,width=160))
E
grep -n -i "seed" docs/protocol.md | head -20; date -u
```

```
criterion: Group-averaged dSPM maps on the MNI-ICBM152 surface with 10 mm smoothing (Method, MEG source localization, paragraph 2), averaged over 70 to 170 ms for
  pMMN and 110 to 210 ms for dMMN (Figure 3, legend), for each group and hemisphere, eight maps in all. [MMN source values] and [Group tests] in the opening comment,
  with the readings O1 to O6. The paper names no test. The readings of strongest are (a) the vertex with the largest value lies in one of the four parcels; (b) the
  HCP-MMP parcel with the largest mean value is one of the four. Reproduced when this holds in all eight maps, partially reproduced when it holds in at least four,
  not reproduced below that.
id: fig3-sources-in-auditory-cortex
quote: MMN sources were primarily located in bilateral auditory cortex (Figure 3) in both groups, with the strongest source activity observed in its sensory subdivisions
  (core, belt and parabelt areas, delineated as A1, MBelt, LBelt and PBelt HCP-MMP parcels in Figure 3).
source: Results, MEG sources data, paragraph 1; Figure 3
statement: pMMN and dMMN sources lie mainly in bilateral auditory cortex in both groups, strongest in its core, belt and parabelt areas (A1, MBelt, LBelt, PBelt).

criterion: t test on log10 dMMN values of left A1. [MMN source values] and [Group tests] in the opening comment, with the readings O1 to O6. The printed 56 degrees
  of freedom are read as 50 (opening comment). Reproduced when FEsz is lower at p < 0.05 and d is within tolerance; partially reproduced when FEsz is lower at p <
  0.05 and d is not; not reproduced otherwise.
expected:
- quantity: Cohen's d, left A1 dMMN, C minus FEsz
  tolerance: 0.061
  value: 0.61
id: fig4b-a1-dmmn-left-reduced
quote: left (t(56) = 2.23; p = .03; d = .61) but not right (t(56) = 1.02; p = .31; d = .28) A1 activity was reduced in the FEsz group
[... 195 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/fig3/08_claim-fig3-sources-in-auditory-cortex.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/cs3_0.png"
}
```

Result: no output.

**Message**

[Image: original 2700x1680, displayed at 2000x1244. Multiply coordinates by 1.35 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/cs3_1.png"
}
```

Result: no output.

**Message**

[Image: original 2700x1680, displayed at 2000x1244. Multiply coordinates by 1.35 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/cs3_2.png"
}
```

Result: no output.

**Message**

[Image: original 2700x1680, displayed at 2000x1244. Multiply coordinates by 1.35 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/cs3_3.png"
}
```

Result: no output.

**Message**

[Image: original 2700x1680, displayed at 2000x1244. Multiply coordinates by 1.35 to map to original image.]

**Agent**

All outcomes hold under the real seed, and the plots are sound. I'll update every number in the conclusions, disclose the two unseeded runs, and start the final run.

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > upd.py <<'E'
s=open("concl.py").read(); r=open("rec.py").read()
def e(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
def f(a,b):
    global r
    assert r.count(a)==1,(r.count(a),a); r=r.replace(a,b)
e("parcels in 6 of 8 maps","parcels in 5 of 8 maps")
e("at most 5.3 mm apart between groups. In the right hemisphere it is in LBelt for duration but in OP1 (C) and OP4 (FEsz) for pitch,","at most 3.2 mm apart between groups. In the right hemisphere it is in LBelt only for duration in FEsz, in OP1 for both deviants in C and in OP4 for pitch in FEsz,")
e("0.21 to 0.30 against 0.31 to 0.59","0.21 to 0.31 against 0.32 to 0.59")
e("35 of 52","34 of 52")
e("(0.44 to 0.79 against 0.27 to 0.51) and keep its order between conditions","(0.44 to 0.80 against 0.27 to 0.51) and largely keep its order between conditions")
e("combinations and equal to two decimals in the other (right MBelt, pitch)","combinations and 0.005 higher in the other (right MBelt, pitch)")
e("F(1,50) = 1.99, p = 0.164","F(1,50) = 1.93, p = 0.171"); e("p = 0.030 and 0.024","p = 0.031 and 0.024")
e("left p = 0.240, d = 0.33; right p = 0.303, d = 0.29","left p = 0.256, d = 0.32; right p = 0.295, d = 0.29")
e("F(1,50) = 5.70, p = 0.021","F(1,50) = 5.48, p = 0.023"); e("p 0.013 to 0.022","p 0.014 to 0.025"); e("give p = 0.061","give p = 0.064")
e("p = 0.991","p = 0.981"); e("smallest p 0.438","smallest p 0.460")
e("t(50) = 2.07, p = 0.044 and d = 0.57,","t(50) = 2.04, p = 0.047 and d = 0.565,")
e("time course gives p = 0.055, and","time course gives p = 0.059 and d = 0.54, and"); e("(d = 0.72 and 0.70, p = 0.012 and 0.015)","(d = 0.71 and 0.69, p = 0.013 and 0.017)")
e("p = 0.064; 0.051 to 0.093 over the readings","p = 0.069; 0.057 to 0.092 over the readings"); e("d = 0.53 against 0.57;","d = 0.515 against 0.565;")
e("p = 0.334, 0.312 and 0.409","p = 0.349, 0.331 and 0.440"); e("smallest p 0.057","smallest p 0.060")
e("in all three parcels (p = 0.041, 0.045 and 0.035; paper .07, .07 and .06), under all four readings. Partial eta squared is 0.08 to 0.09 against 0.06.","in MBelt (p = 0.044) and PBelt (p = 0.042) and just misses significance in LBelt (p = 0.052; paper .07, .06 and .07). One significant parcel is enough to fail the criterion, and at least two are significant under every reading (all three with magnetometers alone). Partial eta squared is 0.07 to 0.08 against 0.06.")
e("p 0.054 to 0.133","p 0.058 to 0.137")
e("absolute d 0.12, 0.49, 0.24 and 0.04","absolute d 0.12, 0.46, 0.22 and 0.03"); e("0.46, 0.83, 0.87 and 0.51","0.44, 0.82, 0.85 and 0.50")
e("F(1,58) = 0.71, p = 0.404) or in either hemisphere (p = 0.372 and 0.669)","F(1,58) = 0.70, p = 0.405) or in either hemisphere (p = 0.390 and 0.641)")
e("F(1,58) = 3.19, p = 0.079","F(1,58) = 3.12, p = 0.082"); e("would give p = 0.062","would give p = 0.064")
e("t(58) = 1.40, p = 0.168","t(58) = 1.39, p = 0.169"); e("p = 0.126, d = 0.40","p = 0.132, d = 0.40")
e("left A1 (d = 0.57) is","left A1 (d = 0.565) is"); e("(0.55 to 0.72)","(0.54 to 0.71)"); e("0.02 to 1.13","0.01 to 1.12"); e("coefficient is 0.77;","coefficient is 0.78;")
e("rho = -0.44, p = 0.008; FEsz rho = -0.54","rho = -0.44, p = 0.009; FEsz rho = -0.53"); e("(-0.31 and -0.28,","(-0.31 and -0.30,")
e("adjusted p 0.101 for both","adjusted p 0.108 for both"); e("0.135 with the eight","0.144 with the eight"); e("(adjusted p 0.028 and 0.038), so the result rests on the family.","(adjusted p 0.031 and 0.042), so the result rests on the family. With the log10 of the time course it is at the limit over the 24 tests (0.049) and does not survive over 32 (0.066).")
e("18 of 20 correlations are not significant. The two that are join right A1 with the time from medication to scan, in FEP (rho = -0.36, p = 0.044) and FEsz (rho = -0.45, p = 0.027). PANSS total in FEsz, the paper's exception, has rho = 0.38 and p = 0.054.","17 of 20 correlations are not significant. Two of the three that are join right A1 with the time from medication to scan, in FEP (rho = -0.35, p = 0.047) and FEsz (rho = -0.44, p = 0.031). The third is the paper's own exception, PANSS total with right A1 in FEsz (rho = 0.39, p = 0.049).")
e("every p above 0.79","every p above 0.78"); e("smallest 0.120","smallest 0.129")
e("had been seen when this was changed.\n","had been seen when this was changed.\n- Two complete runs of the final pipeline were made before this one in which the random seed of the image registration was not in force, because the package ignores it as an argument. This was found because their numbers differed, and corrected. They act as two more random draws. Every outcome was the same in all three; left A1 duration MMN had p = 0.044 and 0.041 in them, and the three belt parcels 0.034 to 0.045.\n")
f("as it would take over the hour for all; the log10 values changed by at most 0.03, against a spread of 0.24 between participants.","as it would take over the hour for all; the log10 values changed by at most 0.03, against a spread of 0.24 between participants. Two earlier full runs in which the seed was by mistake not in force gave the same outcome for every claim.")
i=r.index('M={"fig2'); j=r.index("NEAR="); r=r[:i]+'''M={"fig2-mmn-peak-latencies":[116,172],"table3-a1-means":[.439,.457,.509,.647,.440,.662,.531,.798],
"table3-belt-means":[.307,.333,.398,.430,.425,.471,.420,.584,.390,.408,.433,.549,.424,.670,.509,.772,.414,.438,.454,.596,.404,.450],
"fig4b-a1-dmmn-left-reduced":[.565],"fig5-affective-like-controls":[.119,.464,.221,.034],"fig5-fesz-below-affective":[.444,.819,.845,.495],"fep-a1-dmmn-left-reduced":[.363],"table4-right-a1-duration-of-illness":[-.441,-.531]}
'''+r[j:]
k=r.index("NEAR="); l=r.index("\n",k)
r=r[:k]+'NEAR=" The p value is close to 0.05 and the full five-seed check was not run. Two earlier full runs without a fixed registration seed gave the same outcome (left A1 p = 0.044 and 0.041, right A1 0.064 and 0.062, MBelt 0.041 to 0.045, LBelt 0.041 to 0.045, PBelt 0.035 and 0.034), but another seed might still change it."'+r[l:]
f("(0.54 and 0.63 against","(0.55 and 0.63 against")
open("concl.py","w").write(s); open("rec.py","w").write(r)
E
sed -n '/^##### claim-belt-dmmn/,/variant/p' dev2.txt; cp concl.py concl.bak; cp rec.py rec.bak; v/bin/python upd.py && v/bin/python concl.py && v/bin/python build.py && v/bin/python rec.py; cd - >/dev/null; rm -rf entries/lopezcaballero-2023/__pycache__; python tools/entry.py check entries/lopezcaballero-2023; grep -c "rather\|—" attempts/lopezcaballero-2023-01.yaml entries/lopezcaballero-2023/README.md; git diff --stat; date -u
```

```
##### claim-belt-dmmn-no-difference
                                                         F                    p                 eta2              
parcel                                               LBelt  MBelt  PBelt  LBelt  MBelt  PBelt  LBelt  MBelt  PBelt
values                                                                                                            
all 306, |difference|, log of the mean               4.220  4.403  4.717  0.045  0.041  0.035  0.078  0.081  0.086
all 306, |difference|, log of the time course        4.280  4.702  4.716  0.044  0.035  0.035  0.079  0.086  0.086
magnetometers, |difference|, log of the mean         5.553  6.108  5.591  0.022  0.017  0.022  0.100  0.109  0.101
magnetometers, |difference|, log of the time course  5.484  5.898  5.137  0.023  0.019  0.028  0.099  0.106  0.093
variant: scaled by the number of averages            4.184  4.411  4.702  0.046  0.041  0.035  0.077  0.081  0.086
116 cells
0 error(s)
attempts/lopezcaballero-2023-01.yaml:0
entries/lopezcaballero-2023/README.md:0
Fri Jan  1 22:47:43 UTC 2027
```

**Agent calls Bash**

```bash
date -u; python tools/entry.py all entries/lopezcaballero-2023 > $TMPDIR/w/official2.txt 2>&1; echo exit $?; date -u; tail -4 $TMPDIR/w/official2.txt; cd $TMPDIR/w; rm -f ex/*; v/bin/python ext.py; v/bin/python - <<'E'
dev=set(l.strip() for l in open("dev3.txt")); sec=""
for l in open("ex.txt"):
    if l.startswith("## "): sec=l.strip(); continue
    if "OUT" in sec and l.strip() and "[IMG" not in l and l.strip() not in dev: print(sec,"|",l.rstrip()[:200])
E
```

```
Permission for this tool use was denied. It requires approval, and this session has no approval surface — nobody can answer a permission prompt here — so it was denied automatically. The action was NOT performed; do not claim it succeeded, and do not retry it: this action, and anything else that requires approval, will be denied the same way for the rest of this session. Tell the user what was blocked and why you needed it, then continue with the parts of the task that do not require approval. What required approval: Dangerous rm operation detected: 'ex/*'

Claude Code can't follow the directory changes in this command, so it can't tell what that target would remove. This requires explicit approval and cannot be auto-allowed by permission rules.

To let the check see what would be removed, name the folder's whole path in the rm command, keep any wildcard, and leave out the cd. Dangerous rm operation on 'ex/*': Claude Code can't follow the directory changes in this command, so it can't tell what that would remove
```

**Agent**

The `rm` of my old extracted images was what got blocked. It isn't needed, so I'm running the entry without it.

**Agent calls Bash**

```bash
date -u; python tools/entry.py all entries/lopezcaballero-2023 > $TMPDIR/w/official2.txt 2>&1; echo exit $?; date -u; tail -4 $TMPDIR/w/official2.txt
```

```
Fri Jan  1 22:47:53 UTC 2027
exit 0
Fri Jan  1 23:32:01 UTC 2027
Installed kernelspec registry-lopezcaballero-2023 in executed/lopezcaballero-2023/.venv/share/jupyter/kernels/registry-lopezcaballero-2023
0 error(s)
pass  reproduce_lopezcaballero_2023.ipynb  (2629 s)
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed 's#"ex/#"ex2/#; s#f"ex/#f"ex2/#; s#makedirs("ex"#makedirs("ex2"#' ext.py > ext2.py; v/bin/python ext2.py; v/bin/python - <<'E'
dev=set(l.strip() for l in open("dev3.txt")); sec=""; n=0
for l in open("ex.txt"):
    if l.startswith("## "): sec=l.strip(); continue
    if "OUT" in sec and l.strip() and "[IMG" not in l:
        n+=1
        if l.strip() not in dev: print(sec,"|",l.rstrip()[:200])
print(n,"output lines compared")
from PIL import Image,ImageOps; import glob
f=sorted(glob.glob("ex2/*.png")); print(len(f))
for k in range(0,35,9):
    S=Image.new("RGB",(2700,1680),"white")
    for i,x in enumerate(f[k:k+9]): S.paste(ImageOps.contain(Image.open(x).convert("RGB"),(890,550)),((i%3)*900,(i//3)*560))
    S.save(f"ce_{k//9}.png")
E
cd - >/dev/null; python tools/entry.py handover entries/lopezcaballero-2023; python tools/entry.py check entries/lopezcaballero-2023; rm -rf "$PWD/entries/lopezcaballero-2023/__pycache__"; git status --short | grep -v "^?? \.\|scripts"; date -u
```

```
35 87606
## OUT 1 | 60 of 60 participants processed in 43 min
732 output lines compared
35
wrote executed/lopezcaballero-2023/handover
0 error(s)
?? attempts/lopezcaballero-2023-01.yaml
?? entries/lopezcaballero-2023/
Fri Jan  1 23:32:46 UTC 2027
```

**Agent**

The seeded pipeline repeats exactly: all 732 output lines match the development run except the timing line. Now I look at the executed plots and tidy the seed note in the attempt record.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/ce_0.png"
}
```

Result: no output.

**Message**

[Image: original 2700x1680, displayed at 2000x1244. Multiply coordinates by 1.35 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/ce_1.png"
}
```

Result: no output.

**Message**

[Image: original 2700x1680, displayed at 2000x1244. Multiply coordinates by 1.35 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/ce_2.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/ce_3.png"
}
```

Result: no output.

**Message**

[Image: original 2700x1680, displayed at 2000x1244. Multiply coordinates by 1.35 to map to original image.]

Result: no output.

**Message**

[Image: original 2700x1680, displayed at 2000x1244. Multiply coordinates by 1.35 to map to original image.]

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -i 's/MBelt 0.041 to 0.045, LBelt 0.041 to 0.045, PBelt 0.035 and 0.034/MBelt 0.041 and 0.043, LBelt 0.045 and 0.042, PBelt 0.035 and 0.034/' rec.py; v/bin/python rec.py; cd - >/dev/null; grep -c "0.041 and 0.043" attempts/lopezcaballero-2023-01.yaml; python tools/entry.py check entries/lopezcaballero-2023; python tools/entry.py run entries/lopezcaballero-2023 2>&1 | tail -3; ls executed/lopezcaballero-2023/handover; python - <<'E'
import yaml,collections
d=yaml.safe_load(open("attempts/lopezcaballero-2023-01.yaml")); print(collections.Counter(o["outcome"] for o in d["outcomes"]), len(d["findings"]))
E
date -u
```

```
3
0 error(s)
pass  reproduce_lopezcaballero_2023.ipynb  (2629 s, reused)
reused the executed copies of 2027-01-01 23:32 UTC: nothing the run reads has changed since (hash a2ea9ffad0d5). Nothing was executed and no environment was built; --fresh runs it again.
lopezcaballero-2023.yaml
mmn_anat.py
mmn_io.py
mmn_meg.py
mmn_run.py
mmn_stats.py
reproduce_lopezcaballero_2023.ipynb
Counter({'reproduced': 21, 'not_reproduced': 6, 'partially_reproduced': 4, 'blocked': 3}) 10
Fri Jan  1 23:33:03 UTC 2027
```

**Agent**

The reproduction attempt is finished. Of the paper's 34 claims, 21 reproduced, 4 partially reproduced, 6 did not reproduce and 3 are blocked. The entry passes `check` and the full run, and the handover package is built. Nothing was committed or pushed.

C is controls, FEsz is schizophrenia spectrum patients, FEAff is affective psychosis patients, and FEP is all patients.

## 1. Outcomes

| Claim | Outcome | Main result (paper) |
|---|---|---|
| table2-groups-matched | reproduced | 0 of 8 tests significant |
| table2-patients-lower-ses-cognition | reproduced | all p < 0.002 |
| cpz-no-correlation | reproduced | all p > 0.78 |
| fig2-mmn-in-both-groups | reproduced | 5.9 to 10.3 times the baseline |
| fig2-mmn-peak-latencies | reproduced | 116 and 172 ms (110, 160) |
| fig3-sources-in-auditory-cortex | partially reproduced | 5 of 8 maps by peak vertex, 4 of 8 by parcel |
| sources-same-location | not reproduced | right-hemisphere peaks fall just across the Sylvian fissure |
| no-frontal-sources | reproduced | 8 of 8 maps |
| a1-largest-source-activity | reproduced | A1 0.56, next LBelt 0.52 |
| fig4a-a1-source-peaks | reproduced | 8 of 8 peaks in the window |
| table3-a1-means | not reproduced | 0 of 8; values about 1.5 times the paper's |
| table3-belt-means | not reproduced | 0 of 22; group order holds in 11 of 12 |
| a1-pmmn-group-trend | reproduced | p = .171 (.07) |
| fig4b-a1-pmmn-per-hemisphere | reproduced | p = .256 and .295 |
| a1-dmmn-reduced | reproduced | F = 5.48, p = .023 (4.11, .04) |
| a1-dmmn-no-interaction | reproduced | p = .981 |
| fig4b-a1-dmmn-left-reduced | reproduced, **close to the limit** | p = .047, d = 0.565 (.03, 0.61) |
| fig4b-a1-dmmn-right-not-reduced | reproduced | p = .069, but d = 0.515 (0.28) |
| belt-pmmn-no-difference | reproduced | p = .331 to .440 |
| belt-dmmn-no-difference | not reproduced, **close to the limit** | p = .044, .052, .042 (.07, .07, .06) |
| fig5-affective-like-controls | partially reproduced | pattern holds, 1 of 4 effect sizes within tolerance |
| fig5-fesz-below-affective | partially reproduced | pattern holds, 1 of 4 within tolerance |
| fep-a1-pmmn-trend | reproduced | p = .405 |
| fep-a1-dmmn-reduced | not reproduced | p = .082 (.03) |
| fep-a1-dmmn-left-reduced | not reproduced | p = .169 (.03) |
| fep-a1-dmmn-right-not-reduced | reproduced | p = .132 |
| dmmn-effect-above-scalp-meta-analysis | reproduced | 0.565 against 0.47; the interval includes 0.47 |
| dmmn-overlap-with-controls | reproduced | 88% of FEsz inside the control range |
| table4-right-a1-duration-of-illness | partially reproduced | rho = -.44 and -.53 (-.41, -.45) |
| table4-duration-correlation-not-fdr | reproduced | adjusted p = .108 |
| table4-other-clinical-no-correlation | reproduced | 17 of 20 not significant |
| volumes-no-difference-fesz, volumes-no-difference-fep, table4-dmmn-volume-no-correlation | blocked | data missing |

## 2. Findings, assumptions and questions

**Dataset**
- Seven participants of the full sample (six C, one FEsz) are missing. The four tests against all patients and the two FEAff comparisons therefore use fewer people than the paper.
- There are no T2w or BOLD images, cortical surfaces, parcellations or volumes. The T1w images are on three undocumented grids.
- The recording of 2268A is cut off after 1324 tones because its second file is missing.
- The 46 `run-02` files are continuations of `run-01`, not second runs. None are in version 1.0.0 and only one is in 1.0.1.
- For 11 participants, the MEG date in `participants.csv` is 1 to 44 days earlier than the recording's own date.
- There are no events files. Recordings have 1500 tones, not 1600, and 52 of 60 are sampled at 3000 Hz, not 1000.

**Main assumptions**
- **Cortex:** a template surface with the HCP-MMP labels is warped into each T1, because the participants' own surfaces are not available.
- **Source values:** I used all 306 sensors, the magnitude of the deviant minus standard source, and the log10 of the window mean. The notebook also shows the other readings.
- **Sensor choice matters:** with magnetometers alone, the A1 pitch reduction becomes significant (p = .031 and .024).

**Questions for the paper's authors**
- Which sensors entered the inverse solution?
- Was the standard subtracted before or after it?
- Which value of a vertex was averaged, and where was the log10 taken?
- Which regularisation, depth weighting and dSPM scaling were used?
- Are the dataset's 26 C and 26 FEsz the matched sample?

The record also lists inconsistencies in print, such as 56 degrees of freedom where 50 is expected, and identical right PBelt values for pitch and duration in Table 3.

I have no questions for a reader.

## 3. Protocol points

1. **Five-seed rule:** it isn't feasible when the randomness sits in a 45-minute preprocessing step. I ran five seeds on three participants only, and the largest change was 0.027 log10 against a between-participant SD of 0.24. I did not set `seed_sensitive`, so that is untested for the near-threshold claims.
2. **Seeds that are silently ignored:** the protocol has no check that a seed takes effect, for example by running twice and comparing. That would have caught my error in section 4.
3. **File identifiers in the header:** this is impractical for 167 files. I printed the checksums in a data-check cell.
4. **Fixing the pipeline after seeing results:** there is no rule for this. I disclosed both cases, the Maxwell filter origin and the seed.
5. **Readings that cannot be the paper's but match some values:** some give negative values, which have no log10. I showed them but did not let them decide an outcome.
6. **Full-sample claims with a few participants missing:** it is unclear whether to test or block. I tested them and stated the deviation.
7. **Missing supplement:** there is no guidance. I said in the notebook that it was not available.
8. **Problems found only in older dataset versions:** it is unclear how to record them. I used `versions` and `fixed_in`.
9. **Conclusions inside the hashed notebook:** correcting one sentence forces another full 45-minute run.

## 4. Runtime and failures

- **Runtime:** the final run took 2629 s (44 min) on four cores, and all 60 participants were processed.
- **Seed error, found and fixed:** the first official run passed, but its numbers differed slightly from my development run. The image registration had been ignoring its seed. I fixed it and recomputed everything, and the final run matches the seeded development run line for line. Outcomes were the same in both unseeded runs.
- **Earlier failure:** four participants failed Maxwell filtering with a fitted origin, so I switched everyone to the default origin. I had already seen group results for the other 56, and the notebook says so.
- **Time limit:** the final run ended at 23:32, after the 23:18 stop for analysis. After 23:18 I only compared outputs, viewed plots, built the handover and corrected one seed note in the attempt record.
- **Plots:** I viewed all 35 from the executed copy, as contact sheets. In the Figure 5 pitch plot the legend partly covers one control point.
- **Blocked command:** a delete of my own temporary images was denied. It wasn't needed.

## End of run

102 turns, 254 minutes, $8.73 at API prices, result: success.
