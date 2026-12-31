# bai-2025 · author · run 52543547815

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; ls paper entries attempts claims tools docs docs/archives; cat docs/protocol.md
```

```
<persisted-output>
Output too large (88.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/675d0198-aace-4c71-8035-90ade8765051/tool-results/b4nlz5ko9.txt

Preview (first 2KB):
Tue Dec 29 14:53:55 UTC 2026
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
[... 97 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/bai-2025.yaml; wc paper/*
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
 "file_path": "claims/bai-2025.yaml",
 "allow_large": true
}
```

```
1	# Claims for Bai et al. (2025), "Altering Temporal Dynamics of Sleepiness and Mood During Sleep
2	# Deprivation: Evidence from Resting-State EEG Microstates", Brain Sciences,
3	# doi:10.3390/brainsci15040423. Tested on OpenNeuro ds004902.
4	#
5	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-29,
6	# protocol as stated in docs/protocol.md.
7	#
8	# Text read: the published version, full text from PubMed Central (PMC12025901, JATS XML flattened),
9	# with the Methods, Table 1 and the legends of Figs. 1 to 4, and the supplement (File S1, a PDF of two
10	# pages with Figs. S1 and S2). No PDF of the main paper was supplied, so the images of Figs. 1 to 4
11	# were not seen; the bar heights of Fig. 2 (means of the microstate parameters) are not in the text and
12	# are not recorded here. The reference list is missing from the extracted text. The paper says a SET
13	# file with the grand mean maps is also supplementary material; it was not supplied and not seen.
14	# Methods 2.2 sends the reader to "the original study" (reference 33) for details of the procedure; it
15	# was not supplied and not read.
16	# The two quotes from the supplement are not in the main text file. They were checked with
17	# tools/claims_check.py against the reader's own copy of those two sentences from the PDF, so a second
18	# reader should compare them with the PDF.
19	#
20	# Code: the paper links no analysis code of its own. It links its toolbox, MICROSTATELAB, through the
[... 696 more lines not kept]
```

**Agent calls Bash**

```bash
wc paper/*; ls paper questions entries/fouke-2025 docs docs/archives; ls entries claims questions| grep -i bai; nproc; free -g
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat paper/*.txt | cut -c1-6000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat docs/archives/openneuro.md docs/archives.md; cat README.md | head -150; ls papers; cat papers/datasets/bai-2025.yaml; ls papers/author-notes; cat questions/README.md questions/baier-2025.yaml | head -60
```

```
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
  `dataset_description.json`, as DOIs, PubMed links, journal links or bare
  citations. The builder reads DOIs, PubMed ids and Nature links from all of
  them; otherwise give the paper's DOI to the builder (`<id>=<paper DOI>`).
- **Versions.** A snapshot, tagged `1.0.5` (older datasets also have
[... 312 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/design.md | head -200; cat entries/fouke-2025/{README.md,entry.yaml,requirements.in,omr.py}
```

```
# Reproduction registry: design

Status: draft for discussion. "Reproduction registry" is a working name.

## Goal

Agents work through the dandisets on the DANDI Archive that have an associated
paper. For each one, an agent tries to reproduce the paper's key findings and
figures from the open data, writes the analysis as a notebook, and registers it
here. People can deposit too, but most deposits are expected to come from
agents.

This serves two purposes:

1. **Check the data.** A finding that can be reproduced shows the dandiset is
   complete and accurate enough to support it. A finding that cannot be
   reproduced, with the reason, tells the data owner and the archive what is
   missing.
2. **Give analysts a starting point.** Someone who wants to test a new
   hypothesis on a dandiset starts from notebooks that already load the data
[... 550 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/fouke-2025-01.yaml | head -400; pdftotext paper/*.pdf - 2>/dev/null; python tools/entry.py --help
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python - <<'E'
import json
n=json.load(open('entries/fouke-2025/reproduce_fouke_2025.ipynb'))
print(n['metadata'],n['nbformat_minor'])
for c in n['cells'][:12]+n['cells'][-3:]:
    print('=====',c['cell_type'],c.get('id'),c['metadata']); print(''.join(c['source'])[:2500])
E
```

```
{'kernelspec': {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'}} 5
===== markdown 55a2264c {}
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

[... 270 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.3390-brainsci15040423.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.3390-brainsci15040423.supp-brainsci-3557146-supplementary.pdf"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python --version; python - <<'E'
import json,urllib.request,collections,re
q='{ snapshot(datasetId: "ds004902", tag: "1.0.8") { description { Name ReferencesAndLinks HowToAcknowledge DatasetDOI Authors } files(recursive: true) { filename size annexed id urls } } }'
r=urllib.request.Request("https://openneuro.org/crn/graphql",json.dumps({"query":q}).encode(),{"Content-Type":"application/json"})
d=json.load(urllib.request.urlopen(r))["data"]["snapshot"]
print(d["description"]); f=d["files"]; print(len(f))
c=collections.Counter(re.sub(r'sub-\d+','sub-X',x["filename"]) for x in f)
for k,v in c.items(): print(k,v)
for x in f:
    if x["filename"].count('/')==0 or 'sub-01/' in x["filename"]: print(x)
q='{ dataset(id:"ds004902"){ snapshots { tag created } } }'
r=urllib.request.Request("https://openneuro.org/crn/graphql",json.dumps({"query":q}).encode(),{"Content-Type":"application/json"})
print(urllib.request.urlopen(r).read())
for x in f:
    if x["filename"].count('/')==0:
        b=urllib.request.urlopen(x["urls"][0]).read()
        print("#####",x["filename"]); print(b.decode()[:9000])
E
```

```
Python 3.13.18
{'Name': 'A Resting-state EEG Dataset for Sleep Deprivation', 'ReferencesAndLinks': None, 'HowToAcknowledge': None, 'DatasetDOI': 'doi:10.18112/openneuro.ds004902.v1.0.8', 'Authors': ['Chuqin Xiang', 'Xinrui Fan', 'Duo Bai', 'Ke Lv', 'Xu Lei']}
1231
CHANGES 1
README 1
dataset_description.json 1
.gitattributes 1
participants.json 1
participants.tsv 1
sub-X/ses-2/eeg/sub-X_ses-2_electrodes.json 71
sub-X/ses-2/eeg/sub-X_ses-2_electrodes.tsv 71
sub-X/ses-2/eeg/sub-X_ses-2_task-eyesopen_channels.tsv 71
sub-X/ses-2/eeg/sub-X_ses-2_task-eyesopen_eeg.fdt 71
sub-X/ses-2/eeg/sub-X_ses-2_task-eyesopen_eeg.json 71
sub-X/ses-2/eeg/sub-X_ses-2_task-eyesopen_eeg.set 71
sub-X/ses-2/beh/sub-X_ses-2_task-pvt_beh.tsv 37
sub-X/ses-1/eeg/sub-X_ses-1_electrodes.json 71
sub-X/ses-1/eeg/sub-X_ses-1_electrodes.tsv 71
sub-X/ses-1/eeg/sub-X_ses-1_task-eyesopen_channels.tsv 71
sub-X/ses-1/eeg/sub-X_ses-1_task-eyesopen_eeg.fdt 71
[... 318 more lines not kept]
```

**Agent**

The PANAS SD columns look like copies of the SAI columns from sub-39 on. I'll check that across versions, then survey the EEG files and the rest of the metadata.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/w; cd $TMPDIR/w; echo $TMPDIR; cat > ls.py <<'E'
import json,urllib.request,pickle,io
import pandas as pd
def gq(q):
    r=urllib.request.Request("https://openneuro.org/crn/graphql",json.dumps({"query":q}).encode(),{"Content-Type":"application/json"})
    return json.load(urllib.request.urlopen(r))["data"]
def files(tag): return gq('{ snapshot(datasetId: "ds004902", tag: "%s") { files(recursive: true) { filename size annexed id urls } } }'%tag)["snapshot"]["files"]
if __name__=="__main__":
    pd.set_option("display.width",250,"display.max_columns",60,"display.max_rows",200)
    F={}
    for v in ["1.0.%d"%i for i in range(9)]:
        f=files(v);F[v]={x["filename"]:x for x in f}
        p=F[v].get("participants.tsv"); 
        print(v,len(f),p and p["id"])
        if p:
            d=pd.read_csv(io.BytesIO(urllib.request.urlopen(p["urls"][0]).read()),sep="\t")
            c=[c for c in d if "PANAS" in c or "SAI" in c]
            print(d.shape,[x for x in d.columns][:6]); 
            if c: print(d[c].iloc[36:42]); print(d[c].describe().loc[["count","mean","max"]].round(2))
    for a,b in [("1.0.5","1.0.6"),("1.0.6","1.0.7"),("1.0.7","1.0.8"),("1.0.3","1.0.5")]:
        print(a,b,[k for k in F[b] if k not in F[a] or F[a][k]["id"]!=F[b][k]["id"]][:12],[k for k in F[a] if k not in F[b]][:5])
    x=F["1.0.8"]
    print(urllib.request.urlopen(x["code/FIGURE4and5.m"]["urls"][0]).read().decode(errors="replace"))
    for s in ("sub-01/ses-2/beh/sub-01_ses-2_task-pvt_beh.tsv","sub-02/ses-1/beh/sub-02_ses-1_task-pvt_beh.tsv","sub-01/ses-1/eeg/sub-01_ses-1_electrodes.tsv","sub-01/ses-1/eeg/sub-01_ses-1_electrodes.json","sub-01/ses-1/eeg/sub-01_ses-1_task-eyesopen_channels.tsv","sub-01/ses-1/eeg/sub-01_ses-1_task-eyesopen_eeg.json"):
        print("##",s); print(urllib.request.urlopen(x[s]["urls"][0]).read().decode(errors="replace")[:1500])
E
python ls.py
```

```
Exit code 1
/tmp/claude-1001
Traceback (most recent call last):
  File "/tmp/claude-1001/w/ls.py", line 2, in <module>
    import pandas as pd
ModuleNotFoundError: No module named 'pandas'
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; export UV_CACHE_DIR=$TMPDIR/uv; cat ~/work/encore-registry/encore-registry/entries/fouke-2025/entry.yaml | grep python; uv venv -p 3.12 v >/dev/null 2>&1; uv pip install -p v/bin/python numpy scipy pandas matplotlib numba requests statsmodels mne scikit-learn threadpoolctl 2>&1 | tail -3; mv ls.py onlist.py; v/bin/python onlist.py
```

```
+ tzdata==2026.6
 + urllib3==2.8.1
 + wrapt==2.5.2
1.0.0 1062 52bf8c9ca4fe095f6df0c06ee0e175ed98e0983c
(71, 37) ['participant_id', 'Gender', 'Age', 'SessionOrder', 'RecordingTime_NS', 'RecordingTime_SD']
    PANAS_P_NS  PANAS_P_SD  PANAS_N_NS  PANAS_N_SD  SAI_NS  SAI_SD
36          36        32.0          25        25.0     NaN     NaN
37          19        14.0          16        13.0     NaN     NaN
38          38        30.0          21        35.0    30.0    35.0
39          23        65.0          42        45.0    65.0    45.0
40          26        49.0          29        43.0    49.0    43.0
41          31        38.0          13        43.0    38.0    43.0
       PANAS_P_NS  PANAS_P_SD  PANAS_N_NS  PANAS_N_SD  SAI_NS  SAI_SD
count       71.00       68.00       71.00       68.00   31.00   31.00
mean        27.96       30.21       16.73       30.06   38.58   42.55
max         41.00       65.00       42.00       67.00   65.00   67.00
1.0.1 1073 52bf8c9ca4fe095f6df0c06ee0e175ed98e0983c
(71, 37) ['participant_id', 'Gender', 'Age', 'SessionOrder', 'RecordingTime_NS', 'RecordingTime_SD']
    PANAS_P_NS  PANAS_P_SD  PANAS_N_NS  PANAS_N_SD  SAI_NS  SAI_SD
36          36        32.0          25        25.0     NaN     NaN
[... 405 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > a.py <<'E'
import pandas as pd,numpy as np,io,urllib.request,itertools
from scipy import stats
from concurrent.futures import ThreadPoolExecutor
from onlist import files
pd.set_option("display.width",250,"display.max_columns",60,"display.max_rows",200)
F={x["filename"]:x for x in files("1.0.8")}
get=lambda k: urllib.request.urlopen(F[k]["urls"][0]).read()
d=pd.read_csv(io.BytesIO(get("participants.tsv")),sep="\t").set_index("participant_id")
print(d.iloc[37:,[0,1,2,3,5,7,8,9]+list(range(15,28))+[30,33]].to_string())
print(d.select_dtypes("number").describe().T.round(2).to_string()); print(d.Gender.value_counts())
def tt(a,b,m=None):
    x=d[[a,b]].dropna(); x=x if m is None else x[m.loc[x.index]]
    print(a,b,len(x),x.mean().round(2).tolist(),x.std().round(2).tolist(),stats.ttest_rel(x[a],x[b]))
bad=(d.PANAS_P_SD==d.SAI_NS)&(d.PANAS_N_SD==d.SAI_SD); print("bad",bad.sum(), "sai present",d.SAI_NS.notna().sum())
for a,b in [("KSS_NS","KSS_SD"),("PVT_item2_NS","PVT_item2_SD"),("PVT_item3_NS","PVT_item3_SD"),("PVT_item1_NS","PVT_item1_SD"),("PANAS_P_NS","PANAS_P_SD"),("PANAS_N_NS","PANAS_N_SD"),("SAI_NS","SAI_SD")]:
    tt(a,b); 
    if "PANAS" in a: tt(a,b,~bad)
keys=[k for k in F if k.endswith("_beh.tsv")]
with ThreadPoolExecutor(8) as p: B=dict(zip(keys,p.map(get,keys)))
import hashlib,collections
h=collections.defaultdict(list)
for k,v in B.items(): h[hashlib.md5(v).hexdigest()].append(k[-28:])
print("dups",[v for v in h.values() if len(v)>1])
print(collections.Counter(v.split(b"\n")[0] for v in B.values()))
R=[]
for k,v in sorted(B.items()):
    t=pd.read_csv(io.BytesIO(v),sep="\t"); r=pd.to_numeric(t.iloc[:,1],errors="coerce").dropna()
    s,ses=k.split("/")[:2]; c="NS" if ses=="ses-1" else "SD"
    R.append((s,c,len(r),r.min(),r.max(),r.median(),d.loc[s,"PVT_item2_"+c],round(r.std(),2),d.loc[s,"PVT_item3_"+c],(r>500).sum(),(r>700).sum(),d.loc[s,"PVT_item1_"+c],(r<100).sum()))
R=pd.DataFrame(R,columns="s c n min max med med_t sd sd_t l500 l700 l_t fast".split()); print(R.to_string())
for c in ["PVT_item2_NS","PVT_item3_NS","PVT_item2_SD","PVT_item3_SD"]:
    g=d.dropna(subset=[c]).groupby(c).groups; print(c,{k:list(v) for k,v in g.items() if len(v)>1})
E
v/bin/python a.py
```

```
Gender  Age SessionOrder EEG_SamplingTime_Open_NS EEG_SamplingTime_Open_SD PVT_SamplingTime_NS PVT_SamplingTime_SD  PVT_item1_NS  PANAS_P_NS  PANAS_P_SD  PANAS_N_NS  PANAS_N_SD  ATQ_NS  ATQ_SD  SAI_NS  SAI_SD  SSS_NS  SSS_SD  KSS_NS  KSS_SD SleepDiary_item1_NS    EQ  PSQI_item1
participant_id                                                                                                                                                                                                                                                                                       
sub-38              F   21       NS->SD                  8:56:43                 10:18:04            10:05:37             9:39:22           NaN          19        14.0          16        13.0    45.0    43.0     NaN     NaN     4.0     7.0     NaN     NaN                2:30  37.0         1.0
sub-39              M   19       NS->SD                 15:00:55                 14:29:34                 NaN                 NaN           NaN          38        30.0          21        35.0     NaN     NaN    30.0    35.0     NaN     NaN     6.0     3.0                0:40  27.0         2.0
sub-40              F   19       SD->NS                 15:20:56                 15:42:53                 NaN                 NaN           NaN          23        65.0          42        45.0     NaN     NaN    65.0    45.0     NaN     NaN     5.0     7.0                 NaN  34.0         1.0
sub-41              M   20       NS->SD                 14:45:31                 13:54:45                 NaN                 NaN           NaN          26        49.0          29        43.0     NaN     NaN    49.0    43.0     NaN     NaN     4.0     6.0               23:40  32.0         1.0
sub-42              F   23       SD->NS                 15:17:29                 16:51:37                 NaN                 NaN           NaN          31        38.0          13        43.0     NaN     NaN    38.0    43.0     NaN     NaN     8.0    
[... 149 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > b.py <<'E'
import numpy as np,io,urllib.request,time,collections
import scipy.io as sio
from onlist import files
f=files("1.0.8"); F={x["filename"]:x for x in f}
get=lambda k: urllib.request.urlopen(F[k]["urls"][0]).read()
eo=[x for x in f if "eyesopen_eeg.fdt" in x["filename"]]
print(len(eo),collections.Counter(x["size"] for x in eo).most_common(20)); print(sum(x["size"] for x in eo)/1e9)
h=collections.defaultdict(list)
for x in f:
    if x["filename"].endswith((".fdt")): h[x["id"]].append(x["filename"])
print("dup fdt",[v for v in h.values() if len(v)>1])
c=collections.Counter((k.split("_")[-1],x["id"]) for k,x in F.items() if k.endswith(("channels.tsv","electrodes.tsv","eeg.json"))); print(c)
for s in ["sub-01/ses-1/eeg/sub-01_ses-1","sub-40/ses-2/eeg/sub-40_ses-2"]:
    t=time.time(); m=sio.loadmat(io.BytesIO(get(s+"_task-eyesopen_eeg.set")),squeeze_me=True,struct_as_record=False)
    E=m.get("EEG"); 
    g=(lambda k: m[k]) if E is None else (lambda k:getattr(E,k))
    print(list(m)[:60])
    for k in ["setname","nbchan","pnts","trials","srate","xmin","xmax","ref","icaweights","history","comments","data","saved","filename","chaninfo","reject"]:
        try: v=g(k); print(k, v if not isinstance(v,np.ndarray) else v.shape)
        except Exception as e: print(k,"ERR",e)
    ev=g("event"); print("events",np.size(ev),[ (e.type,e.latency) for e in np.atleast_1d(ev)[:10]])
    ch=g("chanlocs"); print([ (q.labels,q.X,q.Y,q.Z) for q in ch[:4]],len(ch))
    b=get(s+"_task-eyesopen_eeg.fdt"); x=np.frombuffer(b,"<f4").reshape(-1,61).T
    print(x.shape,time.time()-t,"mean",x.mean(1)[:5],"sd",x.std(1).round(1))
E
v/bin/python b.py
```

```
142 [(36600000, 128), (366000000, 2), (29016480, 1), (34596760, 1), (30375560, 1), (35162840, 1), (32308040, 1), (30675680, 1), (44503160, 1), (35482480, 1), (36092480, 1), (288986576, 1), (29409500, 1), (27805326, 1)]
6.071214882
dup fdt []
Counter({('channels.tsv', '105960eb0ac14bae43bea73aa479a5c6d995c7a3'): 218, ('electrodes.tsv', 'b67c2ffca99c09924af8bfea93755263339cbc39'): 142, ('eeg.json', '4809e3870f0f3003979f6fce28d953182cd2871f'): 130, ('eeg.json', '0caefddbd64ad659b36d682d0460af2c8e72d0dc'): 76, ('eeg.json', '2ad44702cecf81e313a068e037376ed8a54a26f4'): 3, ('eeg.json', '122e4a960fb51c3e683358acb3853e8f2ee7d9ed'): 1, ('eeg.json', '4450e752d9cae6f1d237d1faf01375dc3d8c163e'): 1, ('eeg.json', '50483c8d5abffc0cd6fae5f28924cbf4494d28bd'): 1, ('eeg.json', '9e6c65e3d5a6d2ebfbd030c35f474a43d23e4981'): 1, ('eeg.json', 'd8bf6ed8a549443d6eb9109c7c545e98ff44fa03'): 1, ('eeg.json', '77bc6d6eddd6644202f13d160af386b577d8513b'): 1, ('eeg.json', 'b2d0424b855ceef6efd96ed232c944eb3a4caef2'): 1, ('eeg.json', '3ba10d0b0090870279d4028fdcb34346612285ef'): 1, ('eeg.json', '7e0c2ee85e873d9c9a3c6b64e149a9366e2cfe56'): 1})
['__header__', '__version__', '__globals__', 'EEG']
setname (0,)
nbchan 61
pnts 150000
trials 1
srate 500
xmin 0
xmax 299.998
ref common
icaweights (0,)
history 
EEG.etc.eeglabvers = '2023.0'; % this tracks which version of EEGLAB is being used, you may ignore it
% multiple datasets command: % EEG = pop_taskinfo(EEG);[EEG, STUDY, command] = pop_participantinfo(EEG, STUDY);
% multiple datasets command: [EEG, STUDY, command] = pop_participantinfo(EEG, STUDY);
% multiple datasets command: % EEG = pop_taskinfo(EEG);
% multiple datasets command: [EEG, STUDY, command] = pop_participantinfo(EEG, STUDY);
[... 57 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > c.py <<'E'
import numpy as np,io,urllib.request,time,collections,pandas as pd,pickle
import scipy.io as sio, scipy.signal as ss
from concurrent.futures import ThreadPoolExecutor
from onlist import files
pd.set_option("display.width",250,"display.max_columns",60,"display.max_rows",200)
f=files("1.0.8"); F={x["filename"]:x for x in f}
get=lambda k: urllib.request.urlopen(F[k]["urls"][0]).read()
tsv=pd.read_csv(io.BytesIO(get("sub-01/ses-1/eeg/sub-01_ses-1_task-eyesopen_channels.tsv")),sep="\t").name.tolist()
el=pd.read_csv(io.BytesIO(get("sub-01/ses-1/eeg/sub-01_ses-1_electrodes.tsv")),sep="\t").set_index("name")
P=el[["x","y","z"]].astype(float)
print(el.to_string()); print("electrodes order == channels order",list(el.index)==tsv, len(el))
def dcorr(C,names):
    p=P.loc[names].values; p=p/np.linalg.norm(p,axis=1)[:,None]; D=p@p.T; i=np.triu_indices(len(names),1)
    return np.corrcoef(D[i],C[i])[0,1]
def one(k):
    try:
        m=sio.loadmat(io.BytesIO(get(k+"_eeg.set")),squeeze_me=True,struct_as_record=False); E=m.get("EEG"); g=(lambda q:m[q]) if E is None else (lambda q:getattr(E,q))
        ch=[str(c.labels) for c in g("chanlocs")]; sr=float(g("srate"))
        b=get(k+"_eeg.fdt"); n=len(b)//4//len(ch); x=np.frombuffer(b,"<f4",count=n*len(ch)).reshape(n,len(ch)).T
        q=int(round(sr/500)); 
        x=x.astype("f4")
        y=ss.decimate(x,q,ftype="fir",axis=1) if q>1 else x
        fr,p=ss.welch(y,500,nperseg=2048)
        bd=lambda a,b_: np.median(p[:,(fr>=a)&(fr<b_)].mean(1))
        sos=ss.butter(2,[2,20],"band",fs=500,output="sos"); z=ss.sosfiltfilt(sos,y-y.mean(1,keepdims=True),axis=1); z-=z.mean(0)
        C=np.corrcoef(z); ev=np.atleast_1d(g("event"))
        r=dict(k=k[-28:],n=len(ch),pnts=int(g("pnts")),npt=n,sr=sr,dur=n/sr,trials=int(g("trials")),ev=len(ev),types=collections.Counter(str(e.type) for e in ev).most_common(3),order=hash(tuple(ch))%1000,sameorder=ch==tsv,sameset=set(ch)==set(tsv),dc=np.median(abs(y.mean(1))),sd=np.median(x.std(1)),sdband=np.median(z.std(1)),p01=bd(.2,.6),p1=bd(.6,1.5),p10=bd(8,12),p50=bd(49,51),p45=bd(40,45),p80=bd(80,95),flat=[c for c,s in zip(ch,x.std(1)) if s<.1],ref=str(g("ref")),nan=int(np.isnan(x).sum()),
          dset=dcorr(C,ch) if set(ch)<=set(P.index) else np.nan, dtsv=dcorr(C,tsv) if len(ch)==61 else np.nan, bad=[c for c,s in zip(ch,z.std(1)) if s>4*np.median(z.std(1))])
        return r,ch,z[:,::50].astype("f4")
    except Exception as e: return dict(k=k,err=repr(e)),None,None
ks=sorted(k[:-8] for k in F if k.endswith("eyesopen_eeg.set"))
t=time.time()
with ThreadPoolExecutor(3) as p: R=list(p.map(one,ks))
print("t",time.time()-t); pickle.dump(R,open("surv.pkl","wb"))
d=pd.DataFrame([r[0] for r in R]); print(d.drop(columns=["ref","nan"]).round(2).to_string()); print(d.ref.value_counts(),d.nan.sum())
# duplicates
S=[(r[0]["k"],r[1],r[2]) for r in R if r[1]]
Z=[]
for k,c,z in S:
    if set(c)!=set(tsv): continue
    v=z[[c.index(q) for q in tsv]]; Z.append((k,v))
for i in range(len(Z)):
    for j in range(i):
        n=min(Z[i][1].shape[1],Z[j][1].shape[1]); a=np.corrcoef(Z[i][1][:,:n].ravel(),Z[j][1][:,:n].ravel())[0,1]
        if abs(a)>.3: print("similar",Z[i][0],Z[j][0],a)
E
free -m|head -2; v/bin/python c.py
```

```
<persisted-output>
Output too large (43.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/675d0198-aace-4c71-8035-90ade8765051/tool-results/blr5rd9ny.txt

Preview (first 2KB):
               total        used        free      shared  buff/cache   available
Mem:           15700        1029       10356          50        4701       14671
                 x             y        z         manufacturer
name                                                          
Fp1   8.078400e+01  2.613300e+01  -4.0011  Brain Products GmbH
AF3   7.615280e+01  3.148280e+01  20.8468  Brain Products GmbH
AF7   6.869110e+01  4.970940e+01  -5.9589  Brain Products GmbH
Fz    6.073850e+01  0.000000e+00  59.4629  Brain Products GmbH
F1    5.991270e+01  2.604210e+01  54.3808  Brain Products GmbH
F3    5.755110e+01  4.820040e+01  39.8697  Brain Products GmbH
F5    5.403790e+01  6.305820e+01  18.1264  Brain Products GmbH
F7    4.987140e+01  6.842330e+01  -7.4895  Brain Products GmbH
FC1   3.243620e+01  3.235140e+01  71.5981  Brain Products GmbH
FC3   3.095530e+01  5.927500e+01  52.4714  Brain Products GmbH
FC5   2.876280e+01  7.624740e+01  24.1669  Brain Products GmbH
FT7   2.620750e+01  8.041000e+01  -8.5086  Brain Products GmbH
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; date -u; cat > d.py <<'E'
import pickle,pandas as pd
R=pickle.load(open("surv.pkl","rb")); d=pd.DataFrame([r[0] for r in R]); d["k"]=d.k.str[-28:-14]
pd.set_option("display.width",220,"display.max_columns",60,"display.max_rows",200,"display.max_colwidth",60)
if "err" in d: print(d[d.err.notna()][["k","err"]].to_string())
print(d.groupby(["n","sr","order","sameorder","sameset"]).size(), d.ref.value_counts(), d.trials.value_counts())
print(d[["k","pnts","npt","sr","dur","ev","order","dc","sd","sdband","p01","p1","p10","p50","p45","p80","dset","dtsv"]].round(2).to_string())
print(d[d.flat.str.len()>0][["k","flat"]].to_string()); print(d[d.bad.str.len()>0][["k","bad"]].to_string())
E
v/bin/python d.py; grep -E "^t |similar" /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/675d0198-aace-4c71-8035-90ade8765051/tool-results/blr5rd9ny.txt; grep "electrodes order" /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/675d0198-aace-4c71-8035-90ade8765051/tool-results/blr5rd9ny.txt
```

```
Tue Dec 29 14:58:13 UTC 2026
n   sr      order  sameorder  sameset
61  500.0   223    True       True       124
            649    False      True        15
    5000.0  649    False      True         3
dtype: int64 ref
common     141
average      1
Name: count, dtype: int64 trials
1    142
Name: count, dtype: int64
                  k     pnts      npt      sr     dur  ev  order          dc          sd  sdband          p01          p1        p10         p50   p45   p80  dset  dtsv
0    g/sub-01_ses-1   150000   150000   500.0  300.00   0    223    0.030000    9.110000    2.73    44.980000    5.060000   0.560000    0.000000  0.04  0.00  0.90  0.90
1    g/sub-01_ses-2   150000   113956   500.0  227.91   0    223   14.160000   26.980000    3.20    44.950001    8.270000   1.640000    0.000000  0.07  0.04  0.88  0.88
2    g/sub-02_ses-1   150000   150000   500.0  300.00   0    223   12.320000   33.750000    5.31   259.600006   38.860001   3.090000    0.000000  0.30  0.25  0.57  0.57
3    g/sub-02_ses-2   150000   150000   500.0  300.00   0    223   10.180000   35.070000    5.54   393.739990   46.770000   3.010000    0.000000  0.14  0.07  0.72  0.72
4    g/sub-03_ses-1   150000   150000   500.0  300.00   0    223   26.910000   52.380001    4.77   340.619995   44.439999   1.500000    0.000000  0.20  0.16  0.73  0.73
5    g/sub-03_ses-2   150000   150000   500.0  300.00   0    223   26.540001   59.060001    4.88   479.760010   39.439999   2.750000    0.000000  0.12  0.04  0.87  0.87
6    g/sub-04_ses-1   150000   150000   500.0  300.00   0    223    5.100000   20.090000    3.87   105.250000   21.950001   1.330000    0.000000  0.07  0.03  0.85  0.85
7    g/sub-04_ses-2   150000   150000   500.0  300.00   0    223    7.200000   24.320000    3.78   155.110001   21.100000   1.820000    0.000000  0.08  0.03  0.70  0.70
[... 190 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; date -u; mkdir -p tb; cd tb; for c in af25c6e 3e142e3; do (mkdir -p $c; curl -sL https://github.com/ThomasKoenigBern/microstates/archive/$c.tar.gz | tar xz -C $c --strip-components 1; ls $c | wc -l) & done; wait; ls af25c6e af25c6e/Templates* ; cd af25c6e; find . -iname "*koenig*" ; wc -l $(find . -iname "AssignMStates.m" -o -iname "Quantify*.m" -o -iname "eeg_kMeans.m" -o -iname "pop_CombMSMaps.m" -o -iname "pop_FindMSMaps.m" -o -iname "pop_BackFit*.m"); diff -r . ../3e142e3 -q | head -60
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > e.py <<'E'
import pickle,numpy as np,pandas as pd,io,urllib.request
from onlist import files
R=pickle.load(open("surv.pkl","rb"))
F={x["filename"]:x for x in files("1.0.8")}
rd=lambda k: pd.read_csv(io.BytesIO(urllib.request.urlopen(F[k]["urls"][0]).read()),sep="\t")
P=rd("sub-01/ses-1/eeg/sub-01_ses-1_electrodes.tsv").set_index("name")[["x","y","z"]].astype(float)
T=list(P.index); M=[r[1] for r in R if r[1]!=T][0]; print("M",M)
import collections
print("distinct orders",len({tuple(r[1]) for r in R}))
def dc(z,names,):
    s=z.std(1); ok=(s<4*np.median(s))&(s>.1*np.median(s)); C=np.corrcoef(z[ok]); p=P.loc[[n for n,o in zip(names,ok) if o]].values; p/=np.linalg.norm(p,axis=1)[:,None]; D=p@p.T; i=np.triu_indices(len(p),1); return np.corrcoef(D[i],C[i])[0,1]
rows=[]
for r in R:
    a,b,c=dc(r[2],r[1]),dc(r[2],T),dc(r[2],M); rows.append((r[0]["k"][-28:-14],"T" if r[1]==T else "M",a,b,c))
d=pd.DataFrame(rows,columns=["k","set","dset","dT","dM"]); d["best"]=np.where(d.dT>d.dM,"T","M")
pd.set_option("display.width",200,"display.max_rows",200)
print(d[(d.best!=d.set)|(d[["dT","dM"]].max(axis=1)<.6)|(d.set=="M")].round(2).to_string()); print(pd.crosstab(d.set,d.best)); print(d[["dT","dM"]].max(axis=1).describe(),d[["dT","dM"]].min(axis=1).describe())
# permutation-invariant duplicate check
G=[r[2].std(0) for r in R]
for i in range(142):
    for j in range(i):
        n=min(len(G[i]),len(G[j])); c=np.corrcoef(G[i][:n],G[j][:n])[0,1]
        if c>.5: print("dup?",rows[i][0],rows[j][0],round(c,3))
E
v/bin/python e.py
```

```
M ['Fp1', 'Fp2', 'F3', 'F4', 'C3', 'C4', 'P3', 'P4', 'O1', 'O2', 'F7', 'F8', 'T7', 'T8', 'P7', 'P8', 'Fz', 'Cz', 'Pz', 'Oz', 'FC1', 'FC2', 'CP1', 'CP2', 'FC5', 'FC6', 'CP5', 'CP6', 'TP9', 'TP10', 'POz', 'F1', 'F2', 'C1', 'C2', 'P1', 'P2', 'AF3', 'AF4', 'FC3', 'FC4', 'CP3', 'CP4', 'PO3', 'PO4', 'F5', 'F6', 'C5', 'C6', 'P5', 'P6', 'AF7', 'AF8', 'FT7', 'FT8', 'TP7', 'TP8', 'PO7', 'PO8', 'Fpz', 'CPz']
distinct orders 2
                  k set  dset    dT    dM best
26   g/sub-14_ses-1   T  0.11  0.11  0.01    T
32   g/sub-17_ses-1   T  0.53  0.53 -0.04    T
33   g/sub-17_ses-2   T  0.52  0.52 -0.05    T
36   g/sub-19_ses-1   T  0.09  0.09 -0.01    T
37   g/sub-19_ses-2   T  0.12  0.12 -0.02    T
57   g/sub-29_ses-2   T  0.10  0.10  0.77    M
58   g/sub-30_ses-1   T  0.13  0.13 -0.02    T
61   g/sub-31_ses-2   T  0.02  0.02 -0.01    T
62   g/sub-32_ses-1   T  0.10  0.10 -0.00    T
64   g/sub-33_ses-1   T  0.02  0.02  0.01    T
68   g/sub-35_ses-1   T  0.08  0.08  0.01    T
70   g/sub-36_ses-1   T  0.09  0.09 -0.02    T
77   g/sub-39_ses-2   M  0.82  0.03  0.82    M
78   g/sub-40_ses-1   M  0.03  0.83  0.03    T
79   g/sub-40_ses-2   M  0.78  0.07  0.78    M
85   g/sub-43_ses-2   M  0.83  0.05  0.83    M
87   g/sub-44_ses-2   M  0.88  0.05  0.88    M
[... 39 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > g.py <<'E'
import pickle,numpy as np,time
from scipy.optimize import quadratic_assignment
from concurrent.futures import ProcessPoolExecutor
from e_common import R,P,T,M
key=lambda r:r[0]["k"][-28:-14]
def order(r):
    from e_common import dc
    a,b=dc(r[2],T),dc(r[2],M); return ("T" if a>b else "M") if max(a,b)>.5 else None
good=[];badr=[]
for r in R:
    o=order(r)
    if o is None: badr.append(r); continue
    n=T if o=="T" else M; z=r[2][[n.index(q) for q in T]]; good.append(np.corrcoef(z))
Ct=np.mean(np.arctanh(np.clip(np.array(good),-.999,.999)),0); Ct=np.tanh(Ct)
def solve(r):
    C=np.corrcoef(r[2]); best=None
    for s in range(12):
        rng=np.random.default_rng(s); 
        q=quadratic_assignment(Ct,C,method="faq",options=dict(maximize=True,P0="randomized" if s else "barycenter",rng=rng))
        if best is None or q.fun>best.fun: best=q
    perm=best.col_ind # T[i] is at channel perm[i]
    i=np.triu_indices(61,1); cc=np.corrcoef(C[np.ix_(perm,perm)][i],Ct[i])[0,1]
    lab=[None]*61
    for a,b in enumerate(perm): lab[b]=T[a]
    return key(r),cc,lab
if __name__=="__main__":
    t=time.time(); i=np.triu_indices(61,1)
    print("good self-corr", np.percentile([np.corrcoef(g[i],Ct[i])[0,1] for g in good],[0,5,50]))
    A=[np.corrcoef(r[2])[i] for r in badr]; print([key(r) for r in badr]); print(np.corrcoef(A).round(2))
    with ProcessPoolExecutor(4) as p:
        for k,cc,lab in p.map(solve,badr): print(k,round(cc,3)," ".join(lab))
    print(time.time()-t)
E
sed -n '1,/^print("M"/p' e.py | sed '$d' > e_common.py; sed -n '/^def dc/,/return/p' e.py >> e_common.py; OPENBLAS_NUM_THREADS=1 v/bin/python g.py
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/tb/af25c6e; sed -n 60,255p analysis_functions/clustering_functions/eeg_kMeans.m; echo =======ASSIGN; sed -n 60,248p analysis_functions/fitting_functions/AssignMStates.m; echo ====QUANT; cat analysis_functions/fitting_functions/QuantifyMSDynamics.m; diff -bB analysis_functions/fitting_functions/AssignMStates.m ../3e142e3/analysis_functions/fitting_functions/AssignMStates.m | tr -d '\r' | head -40; cat analysis_functions/helper_functions/{L2NormDim,NormDim}.m analysis_functions/helper_functions/MakeResampleMatrices.m | tail -90
```

```
M ['Fp1', 'Fp2', 'F3', 'F4', 'C3', 'C4', 'P3', 'P4', 'O1', 'O2', 'F7', 'F8', 'T7', 'T8', 'P7', 'P8', 'Fz', 'Cz', 'Pz', 'Oz', 'FC1', 'FC2', 'CP1', 'CP2', 'FC5', 'FC6', 'CP5', 'CP6', 'TP9', 'TP10', 'POz', 'F1', 'F2', 'C1', 'C2', 'P1', 'P2', 'AF3', 'AF4', 'FC3', 'FC4', 'CP3', 'CP4', 'PO3', 'PO4', 'F5', 'F6', 'C5', 'C6', 'P5', 'P6', 'AF7', 'AF8', 'FT7', 'FT8', 'TP7', 'TP8', 'PO7', 'PO8', 'Fpz', 'CPz']
distinct orders 2
                  k set  dset    dT    dM best
26   g/sub-14_ses-1   T  0.11  0.11  0.01    T
32   g/sub-17_ses-1   T  0.53  0.53 -0.04    T
33   g/sub-17_ses-2   T  0.52  0.52 -0.05    T
36   g/sub-19_ses-1   T  0.09  0.09 -0.01    T
37   g/sub-19_ses-2   T  0.12  0.12 -0.02    T
57   g/sub-29_ses-2   T  0.10  0.10  0.77    M
58   g/sub-30_ses-1   T  0.13  0.13 -0.02    T
61   g/sub-31_ses-2   T  0.02  0.02 -0.01    T
62   g/sub-32_ses-1   T  0.10  0.10 -0.00    T
64   g/sub-33_ses-1   T  0.02  0.02  0.01    T
68   g/sub-35_ses-1   T  0.08  0.08  0.01    T
70   g/sub-36_ses-1   T  0.09  0.09 -0.02    T
77   g/sub-39_ses-2   M  0.82  0.03  0.82    M
78   g/sub-40_ses-1   M  0.03  0.83  0.03    T
79   g/sub-40_ses-2   M  0.78  0.07  0.78    M
85   g/sub-43_ses-2   M  0.83  0.05  0.83    M
87   g/sub-44_ses-2   M  0.88  0.05  0.88    M
[... 66 more lines not kept]
```

```
if ~contains(flags,'p')
    pmode = 0;
else
    pmode = 1;
end

if ~contains(flags,'+')
    plusmode = 0;
else
    plusmode = 1;
end


% Average reference
newRef = eye(n_chan);
newRef = newRef -1/n_chan;
eeg = eeg*newRef;

org_data = eeg;

[... 559 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/tb/af25c6e; cat analysis_functions/sorting_functions/{PermutedMeanMaps,ArrangeMapsBasedOnMean,StepwiseSort}.m; sed -n 230,426p pop_CombMSMaps.m; grep -n "PeakFit\|'b'\|UseGFP\|def\|Default" pop_FitMSMaps.m analysis_functions/fitting_functions/SetFittingParameters.m | head -40; sed -n 380,610p pop_FindMSMaps.m; tr -d '\r' < MicrostateAnalysisDemo.m | sed -n 60,260p
```

```
<persisted-output>
Output too large (43.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/675d0198-aace-4c71-8035-90ade8765051/tool-results/bnxljnjp8.txt

Preview (first 2KB):
function [MeanMap,SortedMaps,OldMapFit,SharedVar] = PermutedMeanMaps(in,RespectPolarity, Montage, Reruns, UseEMD)

    AutoReruns = false;

    if nargin < 5
        UseEMD = false;
    end
    
    if nargin < 4
        Reruns = [];
    end
    
    if isempty(Reruns)
        Reruns = 20;
        AutoReruns = true;
    end
[... 55 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > h.py <<'E'
import numpy as np,pandas as pd,itertools
from g import R,T,M,Ct,key,solve
from e_common import dc
D=[c for c in M if c not in("POz","Oz")]+["POz","Oz"]; D2=[c for c in M if c not in("POz","Oz")]+["Oz","POz"]
A=["Fp1","Fz","F3","F7","FC5","FC1","C3","T7","TP9","CP5","CP1","Pz","P3","P7","O1","Oz","O2","P4","P8","TP10","CP6","CP2","Cz","C4","T8","FC6","FC2","F4","F8","Fp2","AF7","AF3","F1","F5","FT7","FC3","C1","C5","TP7","CP3","P1","P5","PO7","PO3","POz","PO4","PO8","P6","P2","CPz","CP4","TP8","C6","C2","FC4","FT8","F6","AF8","AF4","F2","Fpz"]
O={"T":T,"M":M,"D":D,"D2":D2,"A":A}
H={}
for x,y,z in itertools.product(O,O,O):
    n=tuple(O[x][O[y].index(c)] for c in O[z])
    H.setdefault(n,f"{x}<{y}<{z}")
print(len(H))
bad=[r for r in R if max(dc(r[2],T),dc(r[2],M))<.5]
rows=[]
for r in R:
    s=sorted(((dc(r[2],list(n)),h) for n,h in H.items()),reverse=True)
    nat="T" if r[1]==T else "M"
    if s[0][1] not in("T<T<T",) or nat!="T" or r in bad: print(key(r),nat,[(round(a,3),b) for a,b in s[:4]], "native", round(dc(r[2],r[1]),2))
i=np.triu_indices(61,1)
for r in bad:
    k,cc,lab=solve(r); print(k,"QAP",round(cc,2),"dcorr",round(dc(r[2],lab),3))
E
OPENBLAS_NUM_THREADS=1 v/bin/python h.py | grep -v "^M \[" | tail -50; sed -i 's/^    q=.*//' /dev/null
```

```
Exit code 4
77
g/sub-04_ses-2 T [(np.float64(0.733), 'D<D2<T'), (np.float64(0.733), 'T<T<T'), (np.float64(0.728), 'T<D<D2'), (np.float64(0.575), 'T<M<D')] native 0.73
g/sub-07_ses-2 T [(np.float64(0.722), 'D<D2<T'), (np.float64(0.721), 'T<T<T'), (np.float64(0.719), 'T<D<D2'), (np.float64(0.565), 'T<M<D')] native 0.72
g/sub-14_ses-1 T [(np.float64(0.81), 'D<M<T'), (np.float64(0.807), 'D2<M<T'), (np.float64(0.164), 'M<D<T'), (np.float64(0.16), 'M<D2<T')] native 0.11
g/sub-19_ses-1 T [(np.float64(0.809), 'D<M<T'), (np.float64(0.807), 'D2<M<T'), (np.float64(0.149), 'M<D<T'), (np.float64(0.148), 'M<D2<T')] native 0.09
g/sub-19_ses-2 T [(np.float64(0.875), 'D<M<T'), (np.float64(0.873), 'D2<M<T'), (np.float64(0.217), 'M<D<T'), (np.float64(0.216), 'M<D2<T')] native 0.12
g/sub-29_ses-2 T [(np.float64(0.771), 'D<D2<M'), (np.float64(0.771), 'T<T<M'), (np.float64(0.655), 'M<D<D2'), (np.float64(0.367), 'A<T<M')] native 0.1
g/sub-30_ses-1 T [(np.float64(0.852), 'D<M<T'), (np.float64(0.849), 'D2<M<T'), (np.float64(0.215), 'M<D<T'), (np.float64(0.21), 'M<D2<T')] native 0.13
g/sub-31_ses-2 T [(np.float64(0.885), 'T<M<T'), (np.float64(0.567), 'T<D<T'), (np.float64(0.564), 'T<D2<T'), (np.float64(0.459), 'A<D<T')] native 0.02
g/sub-32_ses-1 T [(np.float64(0.819), 'D<M<T'), (np.float64(0.816), 'D2<M<T'), (np.float64(0.15), 'M<D<T'), (np.float64(0.146), 'M<D2<T')] native 0.1
g/sub-33_ses-1 T [(np.float64(0.579), 'D<M<T'), (np.float64(0.578), 'D2<M<T'), (np.float64(0.149), 'A<T<A'), (np.float64(0.112), 'A<M<D')] native 0.02
g/sub-35_ses-1 T [(np.float64(0.787), 'D<M<T'), (np.float64(0.786), 'D2<M<T'), (np.float64(0.161), 'M<D<T'), (np.float64(0.152), 'M<D2<T')] native 0.08
g/sub-36_ses-1 T [(np.float64(0.794), 'D<M<T'), (np.float64(0.791), 'D2<M<T'), (np.float64(0.13), 'M<D<T'), (np.float64(0.129), 'M<D2<T')] native 0.09
g/sub-39_ses-2 M [(np.float64(0.817), 'T<T<M'), (np.float64(0.813), 'D<D2<M'), (np.float64(0.73), 'M<D<D2'), (np.float64(0.413), 'A<T<M')] native 0.82
g/sub-40_ses-1 M [(
[... 36 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; date -u; cat > i.py <<'E'
import numpy as np
from g import R,T,M,Ct,key
from e_common import dc,P
from scipy.optimize import quadratic_assignment
Z={key(r)[2:]:r for r in R}
a,b=[np.corrcoef(Z[k][2]) for k in("sub-70_ses-1","sub-71_ses-1")]
def sol(C,n=300):
    best=None
    for s in range(n):
        q=quadratic_assignment(Ct,C,method="faq",options=dict(maximize=True,P0="randomized",rng=np.random.default_rng(s),tol=.01))
        q2=quadratic_assignment(Ct,C,method="2opt",options=dict(maximize=True,partial_guess=np.c_[np.arange(61),q.col_ind],rng=np.random.default_rng(s))) if s%10==0 else q
        for w in(q,q2):
            if best is None or w.fun>best.fun: best=w
    lab=[None]*61
    for i,j in enumerate(best.col_ind): lab[j]=T[i]
    return best.fun,lab
for nm,C in(("70+71",(a+b)/2),("70",a),("71",b)):
    f,l=sol(C,150); print(nm,f,"self",(Ct**2).sum()); print(" T-order:"," ".join(f"{x}>{y}" for x,y in zip(T,l))); print(" via M:"," ".join(l[T.index(m)] for m in M))
r=Z["sub-47_ses-1"]; z=r[2]; print("47_1 sd",dict(zip(T,z.std(1).round(1))))
C=np.corrcoef(z); p=P.values/np.linalg.norm(P.values,axis=1)[:,None]; D=p@p.T-3*np.eye(61); nn=np.argsort(-D,1)[:,:4]
print("neighbour corr 47_1",{T[i]:round(np.mean(C[i,nn[i]]),2) for i in range(61)})
ok=[i for i in range(61) if np.mean(C[i,nn[i]])>.5]; print(len(ok))
z2=z[ok]-z[ok].mean(0); C2=np.corrcoef(z2); D2=p[ok]@p[ok].T; i=np.triu_indices(len(ok),1); print("dcorr kept",np.corrcoef(C2[i],D2[i])[0,1])
E
OPENBLAS_NUM_THREADS=2 timeout 120 v/bin/python i.py | grep -v "^M \["
```

```
Tue Dec 29 15:00:27 UTC 2026
distinct orders 2
                  k set  dset    dT    dM best
26   g/sub-14_ses-1   T  0.11  0.11  0.01    T
32   g/sub-17_ses-1   T  0.53  0.53 -0.04    T
33   g/sub-17_ses-2   T  0.52  0.52 -0.05    T
36   g/sub-19_ses-1   T  0.09  0.09 -0.01    T
37   g/sub-19_ses-2   T  0.12  0.12 -0.02    T
57   g/sub-29_ses-2   T  0.10  0.10  0.77    M
58   g/sub-30_ses-1   T  0.13  0.13 -0.02    T
61   g/sub-31_ses-2   T  0.02  0.02 -0.01    T
62   g/sub-32_ses-1   T  0.10  0.10 -0.00    T
64   g/sub-33_ses-1   T  0.02  0.02  0.01    T
68   g/sub-35_ses-1   T  0.08  0.08  0.01    T
70   g/sub-36_ses-1   T  0.09  0.09 -0.02    T
77   g/sub-39_ses-2   M  0.82  0.03  0.82    M
78   g/sub-40_ses-1   M  0.03  0.83  0.03    T
79   g/sub-40_ses-2   M  0.78  0.07  0.78    M
85   g/sub-43_ses-2   M  0.83  0.05  0.83    M
87   g/sub-44_ses-2   M  0.88  0.05  0.88    M
[... 52 more lines not kept]
```

**Agent**

sub-70 and sub-71 ses-1 look like the two 32-channel amplifier blocks were swapped. I'm pinning down the four midline channels by enumeration.

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -i '/^print(/d;/^    d=pd/d' e_common.py; cat > j.py <<'E'
import numpy as np,itertools
from g import R,T,M,Ct,key
from e_common import dc
Z={key(r)[2:]:r for r in R}; iu=np.triu_indices(61,1)
b2=M[M.index("F1"):M.index("PO8")+1]; b1=M[:M.index("Pz")+1]; b1b=M[M.index("FC1"):M.index("TP10")+1]
def score(r,raw):
    # raw = true label at recorded position, recorded positions called M then sorted to T
    lab=[raw[M.index(t)] for t in T]; C=np.corrcoef(r[2]); p=[lab.index(t) for t in T]
    return dc(r[2],lab),np.corrcoef(C[np.ix_(p,p)][iu],Ct[iu])[0,1]
for k in("sub-70_ses-1","sub-71_ses-1"):
    S=[]
    for a,b,c,d in itertools.permutations(["Fpz","CPz","POz","Oz"]):
        for nm,raw in(("3+1",b2+[a,b,c]+b1+[d]+b1b),("4+0",b2+[a,b,c,d]+b1+b1b)):
            S.append((*np.round(score(Z[k],raw),3),nm,a,b,c,d))
    S.sort(key=lambda s:-s[1]); print(k,S[:5])
D=[c for c in M if c not in("POz","Oz")]
for k in ("sub-14_ses-1","sub-19_ses-1","sub-19_ses-2","sub-30_ses-1","sub-32_ses-1","sub-33_ses-1","sub-35_ses-1","sub-36_ses-1"):
    S=[]
    i=D.index("Fpz")
    for q in itertools.permutations(["Fpz","CPz","POz","Oz"]): S.append((*np.round(score(Z[k],D[:i]+list(q)),3),*q))
    S.sort(key=lambda s:-s[1]); print(k,S[:3])
E
OPENBLAS_NUM_THREADS=2 v/bin/python j.py
```

**Agent calls Bash**

```bash
O=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/675d0198-aace-4c71-8035-90ade8765051/tool-results/bnxljnjp8.txt; tr -d '\r' < $O | grep -v "^ *%" | sed -n 60,420p
```

```
M ['Fp1', 'Fp2', 'F3', 'F4', 'C3', 'C4', 'P3', 'P4', 'O1', 'O2', 'F7', 'F8', 'T7', 'T8', 'P7', 'P8', 'Fz', 'Cz', 'Pz', 'Oz', 'FC1', 'FC2', 'CP1', 'CP2', 'FC5', 'FC6', 'CP5', 'CP6', 'TP9', 'TP10', 'POz', 'F1', 'F2', 'C1', 'C2', 'P1', 'P2', 'AF3', 'AF4', 'FC3', 'FC4', 'CP3', 'CP4', 'PO3', 'PO4', 'F5', 'F6', 'C5', 'C6', 'P5', 'P6', 'AF7', 'AF8', 'FT7', 'FT8', 'TP7', 'TP8', 'PO7', 'PO8', 'Fpz', 'CPz']
sub-70_ses-1 [(np.float64(0.766), np.float64(0.936), '3+1', 'CPz', 'POz', 'Oz', 'Fpz'), (np.float64(0.768), np.float64(0.936), '3+1', 'POz', 'Oz', 'CPz', 'Fpz'), (np.float64(0.766), np.float64(0.934), '3+1', 'CPz', 'Oz', 'POz', 'Fpz'), (np.float64(0.766), np.float64(0.934), '3+1', 'Oz', 'POz', 'CPz', 'Fpz'), (np.float64(0.763), np.float64(0.932), '3+1', 'POz', 'CPz', 'Oz', 'Fpz')]
sub-71_ses-1 [(np.float64(0.799), np.float64(0.875), '3+1', 'POz', 'Oz', 'CPz', 'Fpz'), (np.float64(0.789), np.float64(0.872), '3+1', 'CPz', 'POz', 'Oz', 'Fpz'), (np.float64(0.797), np.float64(0.872), '3+1', 'Oz', 'POz', 'CPz', 'Fpz'), (np.float64(0.786), np.float64(0.868), '3+1', 'POz', 'CPz', 'Oz', 'Fpz'), (np.float64(0.789), np.float64(0.867), '3+1', 'CPz', 'Oz', 'POz', 'Fpz')]
sub-14_ses-1 [(np.float64(0.81), np.float64(0.917), 'Fpz', 'CPz', 'POz', 'Oz'), (np.float64(0.807), np.float64(0.914), 'Fpz', 'CPz', 'Oz', 'POz'), (np.float64(0.791), np.float64(0.893), 'Fpz', 'POz', 'CPz', 'Oz')]
sub-19_ses-1 [(np.float64(0.809), np.float64(0.903), 'Fpz', 'CPz', 'POz', 'Oz'), (np.float64(0.807), np.float64(0.899), 'Fpz', 'CPz', 'Oz', 'POz'), (np.float64(0.795), np.float64(0.884), 'Fpz', 'POz', 'CPz', 'Oz')]
sub-19_ses-2 [(np.float64(0.875), np.float64(0.937), 'Fpz', 'CPz', 'POz', 'Oz'), (np.float64(0.873), np.float64(0.932), 'Fpz', 'CPz', 'Oz', 'POz'), (np.float64(0.85), np.float64(0.905), 'Fpz', 'POz', 'CPz', 'Oz')]
sub-30_ses-1 [(np.float64(0.852), np.float64(0.951), 'Fpz', 'CPz', 'POz', 'Oz'), (np.float64(0.849), np.float64(0.947), 'Fpz', 'CPz', 'Oz', 'POz'), (np.float64(0.827), np.float64(0.919), '
[... 5 more lines not kept]
```

```
if debug == true
                figure(1000);
                spidx = 1;
                X = cell2mat({Montage.X});
                Y = cell2mat({Montage.Y});
                Z = cell2mat({Montage.Z});
                for s = 1:nSubjects
                    for c = 1:nMaps
                        subplot(nSubjects+1,nMaps,spidx);
                        dspQMap(squeeze(SortedMaps(s,c,:)),[X;Y;Z],'Resolution',5);
                        spidx = spidx+1;
                    end
                end
                for c = 1:nMaps
                    subplot(nSubjects+1,nMaps,spidx);
                    dspQMap(squeeze(MeanMap(1,c,:)),[X;Y;Z],'Resolution',5);
                    spidx = spidx+1;
                end
            end
        
[... 341 more lines not kept]
```

**Agent calls Bash**

```bash
O=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/675d0198-aace-4c71-8035-90ade8765051/tool-results/bnxljnjp8.txt; tr -d '\r' < $O | grep -v "^ *%" | sed -n 420,900p; cd $TMPDIR/w; v/bin/python - <<'E'
import scipy.io as s
m=s.loadmat("tb/af25c6e/Templates/Koenig2002.set",squeeze_me=True,struct_as_record=False); E=m.get("EEG"); 
g=E if E is not None else type("x",(),m)
print(g.nbchan,[c.labels for c in g.chanlocs],[(c.labels,c.X,c.Y,c.Z) for c in g.chanlocs[:3]])
mi=g.msinfo; print(mi._fieldnames); 
import numpy as np
for q in np.atleast_1d(mi.MSMaps): 
    if np.size(q.Maps): print(q._fieldnames,q.Maps.shape,q.Labels, q.Maps.shape)
E
```

```
end

        if isfield(outstruct, 'ShowMaps')
            ShowMaps = outstruct.ShowMaps;
        end

        if numel(SelectedSets) < 2
            errordlg2('You must select at least two sets of microstate maps to combine.', 'Identify mean microstate maps error');
            return;
        end
    end    

    MinClasses     = AllEEG(SelectedSets(1)).msinfo.ClustPar.MinClasses;
    MaxClasses     = AllEEG(SelectedSets(1)).msinfo.ClustPar.MaxClasses;
    tempIPolarity  = AllEEG(SelectedSets(1)).msinfo.ClustPar.IgnorePolarity;
    GFPPeaks       = AllEEG(SelectedSets(1)).msinfo.ClustPar.GFPPeaks;
    
    if ~isfield(AllEEG(SelectedSets(1)).msinfo.ClustPar,'UseEMD')
        UseEMD = false;
    else
[... 468 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; date -u; (UV_CACHE_DIR=$TMPDIR/uv uv pip install -p v/bin/python mne-icalabel onnxruntime python-picard 2>&1 | tail -4); cat > k.py <<'E'
import numpy as np,pandas as pd,io,urllib.request,json,collections
from concurrent.futures import ThreadPoolExecutor
from onlist import files
F={x["filename"]:x for x in files("1.0.8")}
get=lambda k: urllib.request.urlopen(F[k]["urls"][0]).read()
d=pd.read_csv(io.BytesIO(get("participants.tsv")),sep="\t").set_index("participant_id")
base=json.loads(get("sub-01/ses-1/eeg/sub-01_ses-1_task-eyesopen_eeg.json"))
seen={}
for k in F:
    if k.endswith("eyesopen_eeg.json"): seen.setdefault(F[k]["id"],[]).append(k)
for i,ks in seen.items():
    j=json.loads(get(ks[0])); 
    if j!=base: print([q[-32:-9] for q in ks],{a:b for a,b in j.items() if base.get(a)!=b})
ks=sorted(k for k in F if k.endswith("_beh.tsv"))
with ThreadPoolExecutor(8) as p: B=dict(zip(ks,p.map(get,ks)))
S={}
for k,v in B.items():
    r=pd.to_numeric(pd.read_csv(io.BytesIO(v),sep="\t").iloc[:,1]); s,e=k.split("/")[:2]; c="NS" if e=="ses-1" else "SD"
    S[s,c]={(nm):(round(float(q.median()),2),round(float(q.std()),2)) for nm,q in (("all",r),("<=lapse",r[r<=(500 if c=="NS" else 700)]),("<=500",r[r<=500]),("<=700",r[r<=700]))}
tab={(s,c):(d.loc[s,"PVT_item2_"+c],d.loc[s,"PVT_item3_"+c]) for s in d.index for c in("NS","SD") if d.loc[s,"PVT_item2_"+c]==d.loc[s,"PVT_item2_"+c]}
own=0
for k in sorted(set(S)|set(tab)):
    t=tab.get(k); m=[n for n,v in S.get(k,{}).items() if t and abs(v[0]-t[0])<.01 and abs(v[1]-t[1])<.02]
    if m: own+=1; continue
    oth=[(q,n) for q,x in S.items() for n,v in x.items() if t and abs(v[0]-t[0])<.01 and abs(v[1]-t[1])<.02]
    print(k,"table",t,"file",S.get(k,{}).get("<=lapse"),"table row equals file of",sorted({q for q,_ in oth}))
print("own match",own,"of",len(set(S)&set(tab)))
E
v/bin/python k.py; cat > l.py <<'E'
import numpy as np
from g import R,T,M,key
Z={key(r)[2:]:r for r in R}
b2=M[M.index("F1"):M.index("PO8")+1]; b1=M[:M.index("Pz")+1]; b1b=M[M.index("FC1"):M.index("TP10")+1]
for k in("sub-70_ses-1","sub-71_ses-1"):
    z=Z[k][2]; raw=b2+["a","b","c"]+b1+["d"]+b1b; x={raw[M.index(t)]:z[i] for i,t in enumerate(T)}
    for q in "abcd": print(k,q,{"+".join(g):round(np.corrcoef(x[q],sum(x[w] for w in g))[0,1],2) for g in (("CP1","CP2"),("P1","P2"),("PO3","PO4"),("O1","O2"),("Fp1","Fp2"),("Cz",))})
E
v/bin/python l.py; cat tb/af25c6e/analysis_functions/sorting_functions/{SwapMaps,GetMapSeriesOverallFit}.m | grep -v "^%"
```

```
Tue Dec 29 15:02:20 UTC 2026
 + onnxruntime==1.32.0
 + protobuf==7.37.1
 + psutil==7.2.2
 + python-picard==0.8.3
['-65_ses-2_task-eyesopen'] {'RecordingDuration': 237.84}
['-62_ses-2_task-eyesopen'] {'RecordingDuration': 283.58}
['-60_ses-1_task-eyesopen'] {'RecordingDuration': 248.98}
['-59_ses-2_task-eyesopen'] {'RecordingDuration': 288.22}
['-58_ses-2_task-eyesopen'] {'RecordingDuration': 264.82}
['-57_ses-2_task-eyesopen'] {'RecordingDuration': 251.44}
['-52_ses-2_task-eyesopen'] {'RecordingDuration': 364.78}
['-51_ses-2_task-eyesopen'] {'RecordingDuration': 290.84}
['-46_ses-2_task-eyesopen'] {'RecordingDuration': 295.84}
['-44_ses-2_task-eyesopen', '-43_ses-2_task-eyesopen', '-39_ses-2_task-eyesopen'] {'SamplingFrequency': 5000}
('sub-01', 'SD') table (np.float64(350.0), np.float64(80.26)) file (308.0, 76.01) table row equals file of [('sub-06', 'SD')]
('sub-02', 'NS') table (np.float64(303.0), np.float64(69.69)) file (328.0, 36.62) table row equals file of [('sub-03', 'NS')]
('sub-03', 'NS') table (np.float64(349.0), np.float64(63.44)) file (303.0, 69.69) table row equals file of [('sub-08', 'NS')]
('sub-04', 'SD') table (np.float64(308.0), np.float64(76.0)) file (295.0, 44.45) table row equals file of [('sub-01', 'SD')]
('sub-05', 'NS') table (np.float64(327.5), np.float64(35.77)) file None table row equals file of [('sub-07', 'NS')]
[... 70 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; S=v/lib/python3.12/site-packages/mne_icalabel/iclabel; ls $S $S/network 2>/dev/null; sed -n 1,400p $S/features.py | grep -v "^ *#" | head -330; sed -n 1,80p $S/label_components.py; ls $S/network/assets 2>/dev/null
```

```
v/lib/python3.12/site-packages/mne_icalabel/iclabel:
__init__.py
_config.py
_utils.py
features.py
label_components.py
network

v/lib/python3.12/site-packages/mne_icalabel/iclabel/network:
__init__.py
assets
onnx.py
torch.py
utils.py
from __future__ import annotations

from typing import TYPE_CHECKING

import numpy as np
from mne import BaseEpochs
[... 404 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p ~/work/encore-registry/encore-registry/entries/bai-2025; cd ~/work/encore-registry/encore-registry/entries/bai-2025; cat > sleepms.py <<'E'
"""Loading, cleaning and microstate measures for OpenNeuro ds004902 (resting EEG, sleep deprivation).

Bai et al. (2025), Brain Sciences 15(4):423, doi:10.3390/brainsci15040423. "SC" (sleep control) is
session 1 of the dataset and "SD" (sleep deprivation) session 2 (dataset README).

Files are read into memory from the pinned snapshot's own URLs; nothing is written to disk.

Where the parameters come from. P0 to P7 are the shared points at the top of claims/bai-2025.yaml.

- Band-pass 2 to 20 Hz, ICA, removal of ocular and muscle components, average reference: Methods 2.4
  (P3). Filters are EEGLAB's default design (pop_eegfiltnew: zero-phase Hamming-windowed FIR, its
  transition-band rule), a standard choice named in P3.
- The manual steps of Methods 2.4 cannot be repeated from the text. ASSUMPTIONS, automatic rules in
  place of them: bad electrodes by amplitude, high-frequency noise and correlation with the other
  electrodes (`bad_channels`, after the PREP pipeline's criteria); noisy data by 1 s windows
  (`noisy_windows`); components by the ICLabel classifier that EEGLAB 2021 carries
  (`ICLABEL_THRESHOLD`). Interpolation of bad electrodes is by spherical splines (EEGLAB's default).
- ICA: extended infomax solved by Picard from an identity start, so no random numbers are drawn. The
  paper does not name an algorithm; extended infomax is EEGLAB's default (standard choice).
- Clustering, combination of maps, backfitting and parameters follow MICROSTATELAB
  (github.com/ThomasKoenigBern/microstates at commit af25c6e), as P4 to P6 say: eeg_kMeans.m,
  PermutedMeanMaps.m, AssignMStates.m, QuantifyMSDynamics.m.
- Welch spectra: 8192-point FFT, and theta as FFT bins 67 to 132 (3.97 to 8.00 Hz) of the power in
  dB, from the script the dataset carries for its own spectra (code/FIGURE4and5.m). The window (4 s
  Hamming, half overlapping) is given nowhere and is a standard choice.
- The electrode order of each recording: see `ORDERS`.
"""

from __future__ import annotations

import io
import json
import time
import urllib.request
import warnings

import numpy as np
import pandas as pd
import scipy.io
from scipy import signal
from scipy.optimize import linear_sum_assignment

DATASET, TAG = "ds004902", "1.0.8"          # openneuro:ds004902/1.0.8
TOOLBOX = "https://raw.githubusercontent.com/ThomasKoenigBern/microstates/af25c6e/"
FS = 500
CLASSES = "ABCD"
CONDITIONS = ("SC", "SD")                   # ses-1, ses-2
ICLABEL_THRESHOLD = 0.9                     # EEGLAB's default for flagging (pop_icflag), muscle and eye
WINDOW = FS                                 # 1 s windows for noisy data
NFFT = 8192


# ---------------------------------------------------------------- reading

def fetch(url: str, tries: int = 5) -> bytes:
    for attempt in range(tries):
        try:
            with urllib.request.urlopen(url, timeout=120) as r:
                return r.read()
        except Exception:
            if attempt == tries - 1:
                raise
            time.sleep(2 ** attempt)


def snapshot_files(tag: str = TAG) -> dict[str, dict]:
    """Every file of a snapshot: name -> size, checksum id and pinned URL."""
    query = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) '
             '{ filename size annexed id urls } } }' % (DATASET, tag))
    request = urllib.request.Request("https://openneuro.org/crn/graphql",
                                     json.dumps({"query": query}).encode(),
                                     {"Content-Type": "application/json"})
    with urllib.request.urlopen(request, timeout=120) as r:
        files = json.load(r)["data"]["snapshot"]["files"]
    return {f["filename"]: f for f in files}


def read_tsv(files: dict, name: str) -> pd.DataFrame:
    return pd.read_csv(io.BytesIO(fetch(files[name]["urls"][0])), sep="\t")


def stem(subject: str, condition: str, task: str = "eyesopen") -> str:
    s = f"ses-{1 + CONDITIONS.index(condition)}"
    return f"{subject}/{s}/eeg/{subject}_{s}_task-{task}"


def electrode_table(files: dict) -> pd.DataFrame:
    """Electrode positions (x to the front, y to the left, mm). All 142 tables are the same file."""
    t = read_tsv(files, "sub-01/ses-1/eeg/sub-01_ses-1_electrodes.tsv").set_index("name")
    return t[["x", "y", "z"]].astype(float)


# ---------------------------------------------------------------- electrode order

def unit(p):
    return p / np.linalg.norm(p, axis=1, keepdims=True)


def orders(table: list[str]) -> dict[str, list[str]]:
    """The electrode orders tried for a recording's rows, given the order of channels.tsv.

    `table` is the order of every channels.tsv. `cap` is the other order found in the .set files.
    The rest are what a wrong assumption about the recorder's order makes of the labels:
    "end4": recorded in the cap order with Fpz, CPz, POz, Oz last, but relabelled as if in the cap order;
    "twice": already in the table's order, but reordered from the cap order once more;
    "blocks": the cap's two connector blocks exchanged, then relabelled as if in the cap order.
    """
    cap = ("Fp1 Fp2 F3 F4 C3 C4 P3 P4 O1 O2 F7 F8 T7 T8 P7 P8 Fz Cz Pz Oz FC1 FC2 CP1 CP2 FC5 FC6 CP5 "
           "CP6 TP9 TP10 POz F1 F2 C1 C2 P1 P2 AF3 AF4 FC3 FC4 CP3 CP4 PO3 PO4 F5 F6 C5 C6 P5 P6 AF7 "
           "AF8 FT7 FT8 TP7 TP8 PO7 PO8 Fpz CPz").split()
    end4 = [c for c in cap if c not in ("POz", "Oz")] + ["POz", "Oz"]
    first, second = cap[:cap.index("Pz") + 1], cap[cap.index("FC1"):cap.index("TP10") + 1]
    third = cap[cap.index("F1"):cap.index("PO8") + 1]
    blocks = third + ["POz", "Oz", "CPz"] + first + ["Fpz"] + second
    relabel = lambda recorded: [recorded[cap.index(c)] for c in table]
    return {"table": list(table), "cap": cap, "end4": relabel(end4), "twice": relabel(table),
            "blocks": relabel(blocks)}


def layout_fit(data: np.ndarray, names: list[str], positions: pd.DataFrame) -> float:
    """Correlation, over electrode pairs, of the signals' correlation with the cosine of the angle
    between the electrodes. Near 0 when the names do not belong to the rows. Electrodes with an
    amplitude over 4 times or under 0.1 times the median are left out."""
    sd = data.std(1)
    ok = (sd < 4 * np.median(sd)) & (sd > 0.1 * np.median(sd))
    c = np.corrcoef(data[ok])
    p = unit(positions.loc[[n for n, k in zip(names, ok) if k]].to_numpy())
    i = np.triu_indices(len(p), 1)
    return float(np.corrcoef((p @ p.T)[i], c[i])[0, 1])


# ---------------------------------------------------------------- filters, splines

def eeglab_fir(low: float, high: float, fs: float) -> np.ndarray:
    """Band-pass of EEGLAB's pop_eegfiltnew: transition width from its default rule, -6 dB cutoffs
    half a transition outside the pass band, Hamming window, order 3.3 / (width / fs)."""
    width = min(max(low * 0.25, 2), low)
    order = int(np.ceil(3.3 / (width / fs) / 2) * 2)
    return signal.firwin(order + 1, [low - width / 2, high + width / 2], pass_zero=False,
                         window="hamming", fs=fs)


def zero_phase(x: np.ndarray, taps: np.ndarray) -> np.ndarray:
    pad = len(taps) // 2
    padded = np.pad(x, ((0, 0), (pad, pad)), mode="reflect")
    return signal.oaconvolve(padded, taps[None].astype(x.dtype), mode="valid", axes=1)


def spline_matrix(source: np.ndarray, target: np.ndarray, stiffness: int = 4, terms: int = 50) -> np.ndarray:
    """Spherical spline interpolation (Perrin et al. 1989) from unit vectors `source` to `target`."""
    n = np.arange(1, terms + 1)
    factors = np.r_[0, (2 * n + 1) / (n ** stiffness * (n + 1) ** stiffness * 4 * np.pi)]
    g = lambda a, b: np.polynomial.legendre.legval(np.clip(a @ b.T, -1, 1), factors)
    k = len(source)
    c = np.zeros((k + 1, k + 1))
    c[:k, :k] = g(source, source) + 1e-5 * np.eye(k)
    c[:k, k] = c[k, :k] = 1
    return (np.c_[g(target, source), np.ones(len(target))] @ np.linalg.pinv(c))[:, :k]


# ---------------------------------------------------------------- automatic stand-ins for manual steps

def robust_z(v):
    m = np.median(v)
    return (v - m) / (1.4826 * np.median(np.abs(v - m)) + 1e-12)


def bad_channels(band: np.ndarray, wide: np.ndarray, wide_fs: int) -> np.ndarray:
    """Electrodes to interpolate: amplitude, noise and correlation criteria of the PREP pipeline.

    Median-referenced data in 1 s windows. Bad when the robust z of the log median amplitude in the
    analysis band is beyond 5, or that of the ratio of 30 to 45 Hz to band amplitude is above 5, or
    when in more than a quarter of the windows no other electrode correlates above 0.6 with it.
    """
    b = band - np.median(band, 0)
    n = b.shape[1] // WINDOW
    w = b[:, :n * WINDOW].reshape(len(b), n, WINDOW)
    amplitude = np.median(w.std(2), 1)
    sos = signal.butter(4, [30, 45], "band", fs=wide_fs, output="sos")
    h = signal.sosfiltfilt(sos, wide - np.median(wide, 0), axis=1)
    noise = 1.4826 * np.median(np.abs(h), 1) / (amplitude + 1e-9)
    low = np.zeros(len(b))
    for k in range(n):
        c = np.abs(np.corrcoef(w[:, k] + 1e-9 * np.arange(WINDOW)))
        np.fill_diagonal(c, 0)
        low += np.nan_to_num(c).max(1) < 0.6
    return ((np.abs(robust_z(np.log(amplitude + 1e-9))) > 5) | (robust_z(np.log(noise)) > 5)
            | (low / n > 0.25))


def noisy_windows(x: np.ndarray, limit: float) -> np.ndarray:
    """1 s windows whose largest absolute value over electrodes, or whose median amplitude over
    electrodes, has a robust z (of the log) above `limit`."""
    n = x.shape[1] // WINDOW
    w = x[:, :n * WINDOW].reshape(len(x), n, WINDOW)
    peak = np.log(np.abs(w).max(2).max(0) + 1e-9)
    level = np.log(np.median(w.std(2), 0) + 1e-9)
    return (robust_z(peak) > limit) | (robust_z(level) > limit)


def unmix(x: np.ndarray) -> tuple[np.ndarray, np.ndarray, bool]:
    """Extended infomax (Picard, identity start). Returns unmixing, mixing, converged."""
    from picard import picard
    x = x - x.mean(1, keepdims=True)
    u, s, _ = np.linalg.svd(x @ x.T / x.shape[1])
    keep = s > s[0] * 1e-9
    white = (u[:, keep] / np.sqrt(s[keep])).T
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        _, w, _ = picard(white @ x, ortho=False, extended=True, whiten=False, centering=False,
                         w_init=np.eye(int(keep.sum())), max_iter=300, tol=1e-4)
    weights = w @ white
    return weights, np.linalg.pinv(weights), not any("converge" in str(c.message) for c in caught)


def iclabel(wide: np.ndarray, fs: float, weights: np.ndarray, mixing: np.ndarray, names: list[str],
            positions: pd.DataFrame) -> np.ndarray:
    """ICLabel probabilities (brain, muscle, eye, heart, line, channel, other) per component, from the
    activations on 1 to 100 Hz data and the average-referenced component maps."""
    import mne
    from mne_icalabel.iclabel import features as f
    from mne_icalabel.iclabel.network import run_iclabel
    mne.set_log_level("ERROR")
    p = positions.loc[names].to_numpy() / 1000
    montage = mne.channels.make_dig_montage({n: [-y, x, z] for n, (x, y, z) in zip(names, p)}, coord_frame="head")
    info = mne.create_info(names, fs, "eeg")
    activations = weights @ wide
    raw = mne.io.RawArray(np.zeros_like(wide), info).set_montage(montage)
    stub = type("ICA", (), {"n_components_": len(weights)})()
    topo = f._eeg_topoplot(raw, mixing - mixing.mean(0), names)
    psd = f._eeg_rpsd(raw, stub, activations)
    auto = f._eeg_autocorr_welch(raw, stub, activations)
    return run_iclabel(topo * 0.99, psd * 0.99, auto * 0.99, backend="onnx")


# ---------------------------------------------------------------- one recording

def gfp_peaks(gfp: np.ndarray) -> np.ndarray:
    return np.flatnonzero((gfp[:-2] < gfp[1:-1]) & (gfp[1:-1] > gfp[2:])) + 1


def load_raw(files: dict, subject: str, condition: str) -> dict:
    """One eyes-open recording at 500 Hz (rows as stored), with what its .set header says."""
    k = stem(subject, condition)
    m = scipy.io.loadmat(io.BytesIO(fetch(files[k + "_eeg.set"]["urls"][0])), squeeze_me=True, struct_as_record=False)
    get = (lambda n: getattr(m["EEG"], n)) if "EEG" in m else (lambda n: m[n])
    names = [str(c.labels) for c in get("chanlocs")]
    blob = fetch(files[k + "_eeg.fdt"]["urls"][0])
    n = len(blob) // 4 // len(names)
    x = np.frombuffer(blob, "<f4", count=n * len(names)).reshape(n, len(names)).T
    rate = int(get("srate"))
    out = dict(names=names, rate=rate, header_samples=int(get("pnts")), samples=n,
               partial_values=len(blob) // 4 - n * len(names), events=int(np.size(get("event"))),
               offset=float(np.median(np.abs(x.mean(1)))), sd=float(np.median(x.std(1))))
    x = x - x.mean(1, keepdims=True)
    out["data"] = (signal.decimate(x, rate // FS, ftype="fir", axis=1) if rate != FS else x).astype(np.float32)
    return out


def segments(good: np.ndarray, length: int) -> list[tuple[int, int]]:
    """Runs of kept 1 s windows, as sample ranges."""
    edge = np.flatnonzero(np.diff(np.r_[0, good.astype(int), 0]))
    return [(a * WINDOW, min(b * WINDOW, length)) for a, b in zip(edge[::2], edge[1::2])]


def process(files: dict, subject: str, condition: str, positions: pd.DataFrame, order: str = "resolved",
            readings=("filter_first", "ica_first"), spectra: bool = True) -> dict:
    """Clean one recording and keep what the claims need: the maps at the GFP peaks and the spectra.

    order: "resolved" names the rows by the best fitting of `orders`, and keeps the .set file's names
    unless they fit below 0.2 and another order fits above 0.5; "stored" always keeps the .set names.
    readings (P3): "filter_first" fits the ICA to the 2 to 20 Hz data, "ica_first" to 1 to 100 Hz data
    before the band-pass. Each gives results without FCz (61 electrodes) and with FCz put back (62).
    """
    raw = load_raw(files, subject, condition)
    table = list(positions.index)
    x = raw.pop("data")
    band = zero_phase(x, eeglab_fir(2, 20, FS))
    centred = band - np.median(band, 0)
    stored = raw.pop("names")
    fits = {k: layout_fit(centred, v, positions) for k, v in orders(table).items()}
    raw["stored_order"] = "table" if stored == table else "cap"
    best = max(fits, key=fits.get)
    changed = order == "resolved" and fits[raw["stored_order"]] < 0.2 and fits[best] > 0.5
    raw["used_order"] = best if changed else raw["stored_order"]
    raw.update({"fit_" + k: v for k, v in fits.items()})
    raw["gfp_signature"] = band.std(0)[::25].astype(np.float32)     # does not depend on the names
    names = orders(table)[raw["used_order"]]
    index = [names.index(c) for c in table]
    x, band = x[index], band[index]

    down = signal.decimate(x, 2, ftype="fir", axis=1)
    wide = zero_phase(down, eeglab_fir(1, 100, FS // 2)).astype(np.float32)
    bad = bad_channels(band, wide, FS // 2)
    if raw["used_order"] == "blocks":
        bad[table.index("CPz")] = True      # the row that must be CPz does not follow its neighbours
    good = ~bad
    kept = [c for c, g in zip(table, good) if g]
    n = band.shape[1] // WINDOW
    gross = noisy_windows(band[good] - np.median(band[good], 0), 6)
    p = unit(positions.to_numpy())
    fill = np.eye(len(table))
    out = dict(subject=subject, condition=condition, info=raw, bad=[c for c, b in zip(table, bad) if b],
               seconds=n, gross=int(gross.sum()), readings={})
    psd_band = zero_phase(x, eeglab_fir(0.2, 45, FS)).astype(np.float32) if spectra else None
    use500 = np.repeat(~gross, WINDOW)
    for reading in readings:
        fit = band[good][:, :n * WINDOW][:, use500][:, ::5] if reading == "filter_first" else \
            wide[good][:, :n * WINDOW // 2][:, use500[::2]][:, ::2]
        weights, mixing, converged = unmix(fit.astype(np.float64))
        prob = iclabel(wide[good], FS / 2, weights, mixing, kept, positions)
        drop = (prob[:, 1] >= ICLABEL_THRESHOLD) | (prob[:, 2] >= ICLABEL_THRESHOLD)
        clean = np.eye(len(kept)) - mixing[:, drop] @ weights[drop]
        # back to all 61 electrodes, the bad ones by spherical splines (reference FCz throughout)
        full = np.zeros((len(table), len(kept)))
        full[good] = clean
        if bad.any():
            full[bad] = spline_matrix(p[good], p[bad]) @ clean
        y = (full @ band[good]).astype(np.float32)
        res = dict(components=len(weights), converged=converged, eye=int((prob[:, 2] >= ICLABEL_THRESHOLD).sum()),
                   muscle=int((prob[:, 1] >= ICLABEL_THRESHOLD).sum()),
                   eye_or_muscle_likely=int(np.isin(prob.argmax(1), (1, 2)).sum()))
        for label, z in (("61", y), ("62", np.vstack([y, np.zeros((1, y.shape[1]), np.float32)]))):
            z = z - z.mean(0)
            noisy = gross | noisy_windows(z, 3)
            maps, at, seg, gfps = [], [], [], []
            spans = segments(~noisy, z.shape[1])
            for s, (a, b) in enumerate(spans):
                g = z[:, a:b].std(0)
                k = gfp_peaks(g)
                maps.append(z[:, a + k].T), at.append(k), seg.append(np.full(len(k), s)), gfps.append(g[k])
            res[label] = dict(maps=np.concatenate(maps).astype(np.float32), at=np.concatenate(at),
                              seg=np.concatenate(seg), lengths=[b - a for a, b in spans],
                              retained=float((~noisy).sum()), peak_uv=float(np.median(np.concatenate(gfps))))
            if spectra and label == "61":
                q = (full @ psd_band[good]).astype(np.float32)
                q -= q.mean(0)
                win = signal.get_window("hamming", 4 * FS)
                total, count = 0, 0
                for a, b in spans:
                    for start in range(a, b - 4 * FS + 1, 2 * FS):
                        piece = q[:, start:start + 4 * FS]
                        total = total + np.abs(np.fft.rfft((piece - piece.mean(1, keepdims=True)) * win, NFFT)) ** 2
                        count += 1
                density = 2 * total / max(count, 1) / (FS * (win ** 2).sum())
                res["db"] = 10 * np.log10(density[:, :740] + 1e-12).astype(np.float32)   # up to 45 Hz
                res["psd_windows"] = count
        out["readings"][reading] = res
    return out
E
cat > $TMPDIR/w/t1.py <<'E'
import sys,time,resource; sys.path.insert(0,sys.argv[1])
import sleepms as s
from concurrent.futures import ProcessPoolExecutor
F=s.snapshot_files(); P=s.electrode_table(F)
import threadpoolctl
def go(a):
    threadpoolctl.threadpool_limits(1); t=time.time(); o=s.process(F,*a,P); o["t"]=time.time()-t; o["mem"]=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6; return o
if __name__=="__main__":
    ks=[("sub-14","SC"),("sub-07","SD"),("sub-44","SD"),("sub-70","SC"),("sub-47","SC"),("sub-25","SD"),("sub-60","SD"),("sub-01","SC")]
    t=time.time()
    with ProcessPoolExecutor(4) as p:
        for o in p.map(go,ks):
            i=o["info"]; print(o["subject"],o["condition"],round(o["t"]),round(o["mem"],1),i["stored_order"],i["used_order"],round(i["fit_"+i["used_order"]],2),"bad",o["bad"],o["seconds"],"gross",o["gross"])
            for r,q in o["readings"].items(): print("   ",r,{k:v for k,v in q.items() if k not in("61","62","db")},[(q[l]["retained"],len(q[l]["maps"]),round(q[l]["peak_uv"],1),len(q[l]["lengths"])) for l in("61","62")],q["db"][12,66:132].mean().round(1))
    print(time.time()-t)
E
cd $TMPDIR/w; timeout 600 v/bin/python t1.py ~/work/encore-registry/encore-registry/entries/bai-2025 2>&1 | tail -40
```

```
sub-14 SC 30 1.0 table end4 0.84 bad [] 300 gross 0
    filter_first {'components': 61, 'converged': True, 'eye': 2, 'muscle': 7, 'eye_or_muscle_likely': 21, 'psd_windows': 124} [(278.0, 6040, 3.1, 12), (278.0, 6042, 3.1, 12)] -4.9
    ica_first {'components': 61, 'converged': True, 'eye': 2, 'muscle': 14, 'eye_or_muscle_likely': 27, 'psd_windows': 125} [(278.0, 5991, 2.9, 12), (278.0, 5979, 2.9, 12)] -5.0
sub-07 SD 35 1.0 table table 0.71 bad ['C5', 'O1', 'CPz'] 300 gross 0
    filter_first {'components': 58, 'converged': True, 'eye': 0, 'muscle': 5, 'eye_or_muscle_likely': 12, 'psd_windows': 147} [(299.0, 5155, 6.5, 2), (299.0, 5157, 6.5, 2)] 0.7
    ica_first {'components': 58, 'converged': True, 'eye': 0, 'muscle': 9, 'eye_or_muscle_likely': 15, 'psd_windows': 147} [(299.0, 5027, 6.5, 2), (299.0, 5042, 6.5, 2)] 0.6
sub-44 SD 37 0.9 cap cap 0.85 bad ['C3'] 236 gross 3
    filter_first {'components': 60, 'converged': True, 'eye': 0, 'muscle': 0, 'eye_or_muscle_likely': 0, 'psd_windows': 92} [(214.0, 5082, 5.5, 14), (214.0, 5077, 5.5, 14)] -1.5
    ica_first {'components': 60, 'converged': True, 'eye': 2, 'muscle': 4, 'eye_or_muscle_likely': 15, 'psd_windows': 98} [(224.0, 5487, 5.0, 11), (224.0, 5471, 5.0, 11)] -1.8
sub-70 SC 36 1.0 table blocks 0.8 bad ['CPz'] 300 gross 0
    filter_first {'components': 60, 'converged': True, 'eye': 1, 'muscle': 13, 'eye_or_muscle_likely': 26, 'psd_windows': 149} [(300.0, 5795, 5.0, 1), (300.0, 5789, 5.0, 1)] 0.3
    ica_first {'components': 60, 'converged': True, 'eye': 1, 'muscle': 11, 'eye_or_muscle_likely': 26, 'psd_windows': 147} [(299.0, 5785, 5.1, 2), (299.0, 5778, 5.1, 2)] 0.3
sub-47 SC 30 1.0 table table 0.45 bad ['C3', 'PO7'] 300 gross 6
    filter_first {'components': 59, 'converged': True, 'eye': 0, 'muscle': 0, 'eye_or_muscle_likely': 0, 'psd_windows': 121} [(281.0, 2891, 15.0, 17), (281.0, 2890, 14.9, 17)] 3.4
    ica_first {'components': 59, 'converged': True, 'eye': 1, 'muscle': 4, 'eye_or_muscle_likely': 10, 'psd
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry/entries/bai-2025; python3 - <<'E'
s=open('sleepms.py').read()
a=s.index("    for reading in readings:\n        fit =")
b=s.index("        res = dict(components=")
s=s[:a]+'''    fits_done = {}
    for reading in readings:
        source = "ica_first" if reading == "ica_first" else "filter_first"
        if source not in fits_done:
            fit = band[good][:, :n * WINDOW][:, use500][:, ::5] if source == "filter_first" else \\
                wide[good][:, :n * WINDOW // 2][:, use500[::2]][:, ::2]
            weights, mixing, converged = unmix(fit.astype(np.float64))
            fits_done[source] = (weights, mixing, converged,
                                 iclabel(wide[good], FS / 2, weights, mixing, kept, positions))
        weights, mixing, converged, prob = fits_done[source]
        if reading == "likely":
            drop = np.isin(prob.argmax(1), (1, 2))
        else:
            drop = (prob[:, 1] >= ICLABEL_THRESHOLD) | (prob[:, 2] >= ICLABEL_THRESHOLD)
        clean = np.eye(len(kept)) - mixing[:, drop] @ weights[drop]
        # back to all 61 electrodes, the bad ones by spherical splines (reference FCz throughout)
        full = np.zeros((len(table), len(kept)))
        full[good] = clean
        if bad.any():
            full[bad] = spline_matrix(p[good], p[bad]) @ clean
        y = (full @ band[good]).astype(np.float32)
'''+s[b:]
s=s.replace('''res = dict(components=len(weights), converged=converged, eye''','''res = dict(components=len(weights), converged=converged, removed=int(drop.sum()), eye''')
s=s.replace('''            readings=("filter_first", "ica_first"), spectra''','''            readings=("filter_first", "ica_first", "likely"), spectra''')
s=s.replace('''    before the band-pass. Each gives''','''    before the band-pass, "likely" is filter_first with every component removed whose most probable
    ICLabel class is eye or muscle, whatever its probability. Each gives''')
s+='''

# ---------------------------------------------------------------- microstates (MICROSTATELAB)

def normed(m):
    return m / np.maximum(np.linalg.norm(m, axis=-1, keepdims=True), 1e-12)


def first_axis(cov: np.ndarray) -> np.ndarray:
    return scipy.linalg.eigh(cov, subset_by_index=[len(cov) - 1] * 2)[1][:, 0]


def kmeans(maps: np.ndarray, k: int, rng: np.random.Generator, restarts: int = 20):
    """eeg_kMeans.m with the toolbox's defaults: normalized maps, polarity ignored, random starting
    maps, each class the first principal axis of its members, best of `restarts` by the summed fit.
    Returns the maps and the explained variance of each class."""
    maps = maps - maps.mean(1, keepdims=True)
    x = normed(maps).astype(np.float32)
    best = (-1, None)
    for _ in range(restarts):
        model = normed(x[rng.integers(len(x), size=k)])
        label = np.abs(x @ model.T).argmax(1)
        for _ in range(1000):
            new = []
            for i in range(k):
                members = x[label == i]
                new.append(first_axis(members.T @ members) if len(members) else x[rng.integers(len(x))])
            model = normed(np.array(new, np.float32))
            previous, label = label, np.abs(x @ model.T).argmax(1)
            if (label == previous).all():
                break
        fit = np.abs(maps @ model.T)
        score = fit.max(1).sum()
        if score > best[0]:
            best = (score, model, fit)
    _, model, fit = best
    label = fit.argmax(1)
    explained = np.array([(fit[label == i, i] ** 2).sum() for i in range(k)]) / (maps ** 2).sum()
    return model.astype(float), explained


def mean_maps(sets: np.ndarray, rng: np.random.Generator, restarts: int = 20) -> np.ndarray:
    """PermutedMeanMaps.m: mean maps over sets (sets x classes x electrodes), permuting each set's
    classes for the best mean absolute correlation with the mean, from random starts. The toolbox
    updates the mean after each set; here all sets are assigned, then the mean is updated."""
    sets = normed(sets - sets.mean(2, keepdims=True))
    n, k, _ = sets.shape
    best = (-1, None)
    for _ in range(restarts):
        mean = np.array([sets[rng.integers(n), rng.integers(k)] for _ in range(k)])
        previous = None
        for _ in range(100):
            fit = np.abs(np.einsum("ske,me->smk", sets, mean))          # set, mean class, own class
            order = np.array([linear_sum_assignment(-f)[1] for f in fit])
            if previous is not None and (order == previous).all():
                break
            previous = order
            chosen = np.take_along_axis(sets, order[:, :, None], 1)
            mean = normed(np.array([first_axis(chosen[:, i].T @ chosen[:, i]) for i in range(k)]))
        score = np.take_along_axis(fit, order[:, :, None], 2).mean()
        if score > best[0]:
            best = (score, mean)
    return best[1]


def match(maps: np.ndarray, template: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """The order of `maps` that fits `template` best (ArrangeMapsBasedOnMean.m), and |correlation|
    of every template class (rows) with every map (columns)."""
    a, b = normed(maps - maps.mean(1, keepdims=True)), normed(template - template.mean(1, keepdims=True))
    c = np.abs(b @ a.T)
    return linear_sum_assignment(-c)[1], c


def koenig2002() -> tuple[np.ndarray, list[str], np.ndarray]:
    """The toolbox's published template with four classes: maps (A to D), electrodes, unit positions."""
    m = scipy.io.loadmat(io.BytesIO(fetch(TOOLBOX + "Templates/Koenig2002.set")), squeeze_me=True, struct_as_record=False)
    e = m["EEG"] if "EEG" in m else type("EEG", (), m)
    four = next(s for s in np.atleast_1d(e.msinfo.MSMaps) if np.shape(s.Maps)[0:1] == (4,))
    assert list(four.Labels) == list(CLASSES)
    return (np.asarray(four.Maps, float), [str(c.labels) for c in e.chanlocs],
            unit(np.array([[c.X, c.Y, c.Z] for c in e.chanlocs], float)))


def backfit(rec: dict, maps: np.ndarray) -> dict:
    """AssignMStates.m and QuantifyMSDynamics.m, with the defaults: classes at the GFP peaks, the
    nearer peak's class between peaks (linear interpolation), no smoothing, the states cut by the ends
    of a run of kept data left out. As in the toolbox a duration runs from the first to the last
    sample of a state, and occurrence is per second of the summed durations."""
    k = len(maps)
    m = normed(maps - maps.mean(1, keepdims=True))
    fit = np.abs(rec["maps"] @ m.T)
    label = fit.argmax(1)
    top = fit.max(1) ** 2
    power = (rec["maps"].astype(float) ** 2).sum()
    explained = np.array([top[label == i].sum() for i in range(k)]) / power
    duration, hits, points = np.zeros(k), np.zeros(k), np.zeros(k)
    at, seg = rec["at"], rec["seg"]
    change = np.flatnonzero(np.diff(seg)) + 1
    for a, b in zip(np.r_[0, change], np.r_[change, len(seg)]):
        lab, t = label[a:b], at[a:b]
        c = np.flatnonzero(np.diff(lab)) + 1                 # peaks that begin a new class
        if len(c) < 2:
            continue
        i, mid = lab[c - 1] < lab[c], (t[c - 1] + t[c]) / 2
        # at an exact midpoint both classes have weight 0.5 and max() takes the lower class number
        start = np.where((mid % 1 == 0) & i, mid + 1, np.ceil(mid)).astype(int)
        length = np.diff(start)
        cls = lab[c[:-1]]
        np.add.at(duration, cls, (length - 1) / FS)
        np.add.at(hits, cls, 1)
        np.add.at(points, cls, length)
    with np.errstate(invalid="ignore", divide="ignore"):
        return dict(duration=1000 * duration / hits, occurrence=hits / duration.sum(),
                    coverage=100 * points / points.sum(), explained=explained)
'''
s=s.replace("import scipy.io\n","import scipy.io\nimport scipy.linalg\n")
open('sleepms.py','w').write(s)
E
cat > $TMPDIR/w/t2.py <<'E'
import sys,time,threadpoolctl,cProfile,pstats; sys.path.insert(0,sys.argv[1]); threadpoolctl.threadpool_limits(1)
import sleepms as s,numpy as np
F=s.snapshot_files(); P=s.electrode_table(F)
pr=cProfile.Profile(); pr.enable(); o=s.process(F,"sub-14","SC",P); pr.disable()
pstats.Stats(pr).sort_stats("cumtime").print_stats(28)
r=o["readings"]["filter_first"]["61"]; print(r["maps"].shape)
for k in (4,7):
    t=time.time(); m,e=s.kmeans(r["maps"],k,np.random.default_rng(1)); print(k,time.time()-t,e.sum())
    m2,e2=s.kmeans(r["maps"],k,np.random.default_rng(2)); print(e2.sum(),np.abs(m@m2.T).max(1))
    if k==4:
        T,n,p=s.koenig2002(); M=s.spline_matrix(p,s.unit(P.to_numpy()))@T.T; print(s.match(m,M.T)); print(s.backfit(r,m))
        # brute-force check of the backfit against a sample-by-sample version
        lab=np.abs(r["maps"]@m.T).argmax(1); D=np.zeros(4);H=np.zeros(4);N=np.zeros(4)
        for q in np.unique(r["seg"]):
            j=r["seg"]==q; at=r["at"][j]; l=lab[j]; x=np.arange(at[-1]+1); f=np.array([np.interp(x,at,(l==c)*1.,left=0,right=0) for c in range(4)]); w=f.argmax(0)+1; w[f.max(0)==0]=0
            ch=np.flatnonzero(np.diff(w[at[0]:]))+1+at[0]
            for a,b in zip(ch[:-1],ch[1:]): D[w[a]-1]+=(b-1-a)/500; H[w[a]-1]+=1; N[w[a]-1]+=b-a
        print("brute",1000*D/H,H/D.sum(),100*N/N.sum())
E
cd $TMPDIR/w; timeout 300 v/bin/python t2.py ~/work/encore-registry/encore-registry/entries/bai-2025 2>&1 | grep -v "^$" | cut -c1-150
```

```
11976006 function calls (11939398 primitive calls) in 17.500 seconds
   Ordered by: cumulative time
   List reduced from 7613 to 28 due to restriction <28>
   ncalls  tottime  percall  cumtime  percall filename:lineno(function)
        2    0.022    0.011    7.947    3.973 entries/bai-2025/sleepms.py:202(unmix)
        2    0.006    0.003    7.732    3.866 /tmp/claude-1001/w/v/lib/python3.12/site-packages/picard/solver.py:16(picard)
        2    1.601    0.801    7.714    3.857 /tmp/claude-1001/w/v/lib/python3.12/site-packages/picard/_core_picard.py:13(core_picard)
        2    0.029    0.014    6.621    3.311 /tmp/claude-1001/w/v/lib/python3.12/site-packages/onnxruntime/capi/onnxruntime_inference_collection.py:6
        2    0.002    0.001    4.591    2.296 /tmp/claude-1001/w/v/lib/python3.12/site-packages/mne_icalabel/iclabel/features.py:198(_eeg_topoplot)
      122    0.004    0.000    4.550    0.037 /tmp/claude-1001/w/v/lib/python3.12/site-packages/mne_icalabel/iclabel/features.py:213(_topoplotFast)
      122    0.980    0.008    4.534    0.037 /tmp/claude-1001/w/v/lib/python3.12/site-packages/mne_icalabel/iclabel/_utils.py:87(_gdatav4)
      178    0.991    0.006    4.156    0.023 /tmp/claude-1001/w/v/lib/python3.12/site-packages/picard/_core_picard.py:195(_line_search)
      344    0.202    0.001    3.160    0.009 /tmp/claude-1001/w/v/lib/python3.12/site-packages/picard/_core_picard.py:180(_loss)
    20984    2.398    0.000    2.398    0.000 /tmp/claude-1001/w/v/lib/python3.12/site-packages/picard/densities.py:43(log_lik)
   124928    0.986    0.000    2.217    0.000 /tmp/claude-1001/w/v/lib/python3.12/site-packages/numpy/_core/numeric.py:2320(isclose)
      180    1.741    0.010    1.741    0.010 /tmp/claude-1001/w/v/lib/python3.12/site-packages/picard/densities.py:50(score_and_der)
   249856    0.407    0.000    1.094    0.000 /tmp/claude-1001/w/v/lib/python3.12/site-packages/numpy/lib/_shape_base_impl.py:513(expand_dims)
      625    1.093    0.002    1.093
[... 27 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry/entries/bai-2025; python3 - <<'E'
s=open('sleepms.py').read()
old=s[s.index("        label = np.abs(x @ model.T).argmax(1)\n        for _ in range(1000):"):s.index("        fit = np.abs(maps @ model.T)\n        score = fit.max(1)")]
new='''        label = np.abs(x @ model.T).argmax(1)
        cov = np.array([(lambda m: m.T @ m)(x[label == i]) for i in range(k)], np.float64)
        for _ in range(1000):
            model = normed(np.array([first_axis(c) if c.any() else x[rng.integers(len(x))] for c in cov], np.float32))
            previous, label = label, np.abs(x @ model.T).argmax(1)
            moved = np.flatnonzero(label != previous)
            if not len(moved):
                break
            for i in range(k):                      # only the maps that changed class
                come, go = x[moved[label[moved] == i]], x[moved[previous[moved] == i]]
                cov[i] += come.T @ come - go.T @ go
'''
s=s.replace(old,new); open('sleepms.py','w').write(s)
E
cat > $TMPDIR/w/run.py <<'E'
import sys,time,pickle,os; sys.path.insert(0,sys.argv[1])
os.environ["OPENBLAS_NUM_THREADS"]="1"; os.environ["OMP_NUM_THREADS"]="1"
import sleepms as s, numpy as np, threadpoolctl
from concurrent.futures import ProcessPoolExecutor
F=s.snapshot_files(); P=s.electrode_table(F)
def go(a):
    threadpoolctl.threadpool_limits(1); return s.process(F,a[0],a[1],P,order=a[2],readings=a[3],spectra=a[2]=="resolved")
if __name__=="__main__":
    R3=("filter_first","ica_first","likely"); t=time.time()
    subs=["sub-%02d"%i for i in range(1,72)]; jobs=[(a,c,"resolved",R3) for a in subs for c in s.CONDITIONS]
    with ProcessPoolExecutor(4) as p:
        out=list(p.map(go,jobs)); print("main",time.time()-t,flush=True)
        ch=[(o["subject"],o["condition"],"stored",("filter_first",)) for o in out if o["info"]["used_order"]!=o["info"]["stored_order"]]
        st=list(p.map(go,ch))
    pickle.dump((out,st),open("proc.pkl","wb")); print(len(out),len(st),time.time()-t)
E
cd $TMPDIR/w; v/bin/python t2.py ~/work/encore-registry/encore-registry/entries/bai-2025 2>&1 | grep -A3 "^(6039"; df -h $TMPDIR | tail -1; date -u; v/bin/python run.py ~/work/encore-registry/encore-registry/entries/bai-2025; date -u
```

```
(6039, 61)
4 1.2379703521728516 0.65799534
0.65799534 [0.99999999 0.99999998 0.99999999 1.00000011]
(array([0, 3, 2, 1]), array([[0.88929849, 0.21822771, 0.60752698, 0.09202275],
/dev/mapper/cow-root  145G   58G   87G  40% /tmp/claude-1001
Tue Dec 29 15:07:33 UTC 2026
main 1084.9968900680542
142 15 1140.1068918704987
Tue Dec 29 15:26:34 UTC 2026
Shell cwd was reset to
```

**Agent**

The full preprocessing took 18 minutes, and exactly the 15 expected recordings had their order corrected. Next: QC and clustering.

**Agent calls Bash**

```bash
cd $TMPDIR/w; date -u; cat > q.py <<'E'
import pickle,sys,os,time; sys.path.insert(0,sys.argv[1])
import numpy as np,pandas as pd
pd.set_option("display.width",220,"display.max_columns",60,"display.max_rows",200)
out,st=pickle.load(open("proc.pkl","rb"))
d=pd.DataFrame([dict(s=o["subject"][4:],c=o["condition"],stored=o["info"]["stored_order"],used=o["info"]["used_order"],fit=o["info"]["fit_"+o["info"]["used_order"]],nbad=len(o["bad"]),bad=" ".join(o["bad"][:6]),sec=o["seconds"],gross=o["gross"],
  ret=o["readings"]["filter_first"]["61"]["retained"],ret2=o["readings"]["ica_first"]["61"]["retained"],eye=o["readings"]["filter_first"]["eye"],mus=o["readings"]["filter_first"]["muscle"],eye2=o["readings"]["ica_first"]["eye"],mus2=o["readings"]["ica_first"]["muscle"],lik=o["readings"]["likely"]["removed"],conv=o["readings"]["filter_first"]["converged"],conv2=o["readings"]["ica_first"]["converged"],pk=o["readings"]["filter_first"]["61"]["peak_uv"],n=len(o["readings"]["filter_first"]["61"]["at"]),win=o["readings"]["filter_first"]["psd_windows"]) for o in out])
print(d.groupby("c")[["nbad","ret","ret2","eye","mus","eye2","mus2","lik","pk","n","sec","win"]].agg(["mean","std","min","max"]).T.round(1).to_string()); print(d.conv.sum(),d.conv2.sum())
print(d[(d.used!=d.stored)|(d.nbad>5)|(d.ret<240)|(d.fit<.6)].round(2).to_string())
E
cat > cl.py <<'E'
import pickle,sys,os,time,zlib; sys.path.insert(0,sys.argv[1])
os.environ["OPENBLAS_NUM_THREADS"]="1"
import sleepms as s,numpy as np
from concurrent.futures import ProcessPoolExecutor
out,st=pickle.load(open("proc.pkl","rb")); L={}
seed=zlib.crc32(b"bai-2025/fig2a-canonical-topographies")
def go(a):
    r,l,sd,i,which=a; o=out[i]
    if which=="stored": o=next((x for x in st if (x["subject"],x["condition"])==(o["subject"],o["condition"])),o)
    return s.kmeans(o["readings"][r][l]["maps"],4,np.random.default_rng([sd,i]))
if __name__=="__main__":
    t=time.time(); V=[("filter_first","61",seed,"r")]+[("filter_first","61",seed+k,"r") for k in(1000,2000,3000,4000)]+[("filter_first","62",seed,"r"),("ica_first","61",seed,"r"),("ica_first","62",seed,"r"),("likely","61",seed,"r"),("likely","62",seed,"r"),("filter_first","61",seed,"stored")]
    with ProcessPoolExecutor(4) as p: res=list(p.map(go,[(r,l,sd,i,w) for r,l,sd,w in V for i in range(142)],chunksize=20))
    pickle.dump({v:res[j*142:(j+1)*142] for j,v in enumerate(V)},open("clus.pkl","wb")); print(time.time()-t)
E
v/bin/python q.py ~/work/encore-registry/encore-registry/entries/bai-2025; v/bin/python cl.py ~/work/encore-registry/encore-registry/entries/bai-2025
```

```
Tue Dec 29 15:26:50 UTC 2026
c              SC      SD
nbad mean     1.0     0.7
     std      1.7     1.1
     min      0.0     0.0
     max     11.0     5.0
ret  mean   281.7   285.3
     std     16.9    22.3
     min    230.0   200.0
     max    300.0   363.0
ret2 mean   283.9   284.6
     std     14.8    20.0
     min    233.0   201.0
     max    300.0   342.0
eye  mean     1.6     1.7
     std      0.8     0.8
     min      0.0     0.0
     max      3.0     4.0
mus  mean     4.5     5.3
     std      5.0     4.9
[... 58 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry/entries/bai-2025; cp sleepms.py $TMPDIR/w/sleepms_old.py; python3 - <<'E'
s=open('sleepms.py').read()
s=s.replace('''            model = normed(np.array([first_axis(c) if c.any() else x[rng.integers(len(x))] for c in cov], np.float32))
''','''            model = np.array([m if c.any() else x[rng.integers(len(x))] for m, c in zip(first_axes(cov, model), cov)],
                             np.float32)
''')
s=s.replace('''def kmeans(maps''','''def first_axes(cov: np.ndarray, start: np.ndarray) -> np.ndarray:
    """First principal axis of each matrix, by power iteration from `start` (faster than
    `first_axis` inside the clustering, where the start is the axis of the previous step)."""
    v = start.astype(float)[:, :, None]
    for _ in range(60):
        previous = v
        for _ in range(5):
            v = cov @ v
        v = v / np.maximum(np.linalg.norm(v, axis=1, keepdims=True), 1e-300)
        if np.abs(v - previous).max() < 1e-6:
            break
    return v[:, :, 0]


def kmeans(maps''')
open('sleepms.py','w').write(s)
E
cd $TMPDIR/w; cat > t3.py <<'E'
import sys,pickle,time,threadpoolctl; threadpoolctl.threadpool_limits(1); sys.path.insert(0,sys.argv[1])
import sleepms as s,sleepms_old as o,numpy as np
out,_=pickle.load(open("proc.pkl","rb"))
for i in (5,60,120):
    x=out[i]["readings"]["filter_first"]["61"]["maps"]
    for k in(4,5,6,7):
        t=time.time(); a=s.kmeans(x,k,np.random.default_rng(i)); t1=time.time(); b=o.kmeans(x,k,np.random.default_rng(i)); t2=time.time()
        print(i,k,round(t1-t,2),round(t2-t1,2),a[1].sum(),b[1].sum(),np.abs(a[0]@b[0].T).max(1).min())
E
v/bin/python t3.py ~/work/encore-registry/encore-registry/entries/bai-2025 &
cat > st.py <<'E'
import pickle,sys,os,itertools; sys.path.insert(0,sys.argv[1])
import sleepms as s,numpy as np,pandas as pd
from scipy import stats
out,st=pickle.load(open("proc.pkl","rb")); CL=pickle.load(open("clus.pkl","rb"))
F=s.snapshot_files(); P=s.electrode_table(F); d=s.read_tsv(F,"participants.tsv").set_index("participant_id"); pos=s.unit(P.to_numpy())
T,n,tp=s.koenig2002(); fcz=s.unit(np.array([[1.,0,2.05]])) # rough
fc=(P.loc["FC1"]+P.loc["FC2"]).to_numpy(); 
p62=np.vstack([pos,s.unit(fc[None])])
Tm={"61":(s.spline_matrix(tp,pos)@T.T).T,"62":(s.spline_matrix(tp,p62)@T.T).T}
sub=[o["subject"] for o in out[::2]]
bad_paint=(d.PANAS_P_SD==d.SAI_NS)&(d.PANAS_N_SD==d.SAI_SD)
X=pd.DataFrame(index=sub); X["kss"]=d.KSS_SD-d.KSS_NS; X["rt"]=d.PVT_item2_SD-d.PVT_item2_NS; X["paSD"]=d.PANAS_P_SD.mask(bad_paint); X["paSC"]=d.PANAS_P_NS; X["dpa"]=X.paSD-X.paSC; X["dna"]=d.PANAS_N_SD.mask(bad_paint)-d.PANAS_N_NS; X["paSDraw"]=d.PANAS_P_SD
ret=np.array([[out[2*i+c]["readings"]["filter_first"]["61"]["retained"] for c in(0,1)] for i in range(71)]); nb=np.array([[len(out[2*i+c]["bad"]) for c in(0,1)] for i in range(71)])
rows=[]
for v,cl in CL.items():
    r,l,sd,w=v; M=np.array([c[0] for c in cl]); ev=np.array([c[1].sum() for c in cl]); rng=np.random.default_rng([sd,999])
    cond=[s.mean_maps(M[c::2],rng) for c in(0,1)]; 
    for c in(0,1):
        o,cc=s.match(cond[c],Tm[l]); cond[c]=cond[c][o]; 
        if sd==CL and 0: pass
        print(v,c,"argmax template per map",cc.argmax(0)[o],np.round(cc[:,o],2).tolist(),"ev",round(ev[c::2].mean(),3))
    grand=s.mean_maps(np.array(cond),rng); grand=grand[s.match(grand,Tm[l])[0]]
    for mp in("grand","cond","own","templ"):
        R=[]
        for i,o in enumerate(out):
            if w=="stored": o=next((x for x in st if (x["subject"],x["condition"])==(o["subject"],o["condition"])),o)
            m={"grand":grand,"cond":cond[i%2],"own":M[i][s.match(M[i],grand)[0]],"templ":Tm[l]}[mp]; R.append(s.backfit(o["readings"][r][l],m))
        A={k:np.array([x[k] for x in R]).reshape(71,2,4) for k in("duration","occurrence","coverage","explained")}
        for pn,ok in(("71",np.ones(71,bool)),("65",None)):
            if ok is None:
                art=(300-ret.min(1))/300+nb.max(1)/61; ok=np.ones(71,bool); ok[np.argsort(-art)[:6]]=False
            q=dict(v=f"{r[:6]}{l}{w[0]}{sd%10000}",mp=mp,pn=pn)
            for k,a in(("duration","dur"),("occurrence","occ"),("coverage","cov")):
                for j,cn in enumerate("ABCD"): q[a+cn]=stats.ttest_rel(A[k][ok,0,j],A[k][ok,1,j]).statistic
            D={k:A[k][:,1]-A[k][:,0] for k in A}
            def cr(a,b):
                m=ok&~np.isnan(a)&~np.isnan(b); z=stats.pearsonr(a[m],b[m]); return z.statistic
            q["r3a"]=cr(X.kss.values,D["occurrence"][:,1]); q["r3b"]=cr(X.kss.values,D["occurrence"][:,2]); q["r3c"]=cr(X.rt.values,D["duration"][:,1]); q["r3d"]=cr(X.rt.values,D["duration"][:,2])
            q["r4a"]=cr(X.paSD.values,A["duration"][:,1,1]); q["r4b"]=cr(X.paSC.values,A["duration"][:,0,1]); q["cov"]=cr(X.paSD.values,A["coverage"][:,1,1]); q["gev"]=A["explained"].sum(2)[ok].mean(0).round(3).tolist()
            rows.append(q)
pd.set_option("display.width",260,"display.max_columns",60,"display.max_rows",200); print(pd.DataFrame(rows).round(2).to_string())
E
v/bin/python st.py ~/work/encore-registry/encore-registry/entries/bai-2025; wait; date -u
```

```
('filter_first', '61', 452915961, 'r') 0 argmax template per map [0 2 2 1] [[0.94, 0.1, 0.71, 0.24], [0.19, 0.66, 0.68, 0.89], [0.6, 0.82, 0.92, 0.43], [0.32, 0.1, 0.73, 0.88]] ev 0.663
('filter_first', '61', 452915961, 'r') 1 argmax template per map [3 1 2 2] [[0.82, 0.44, 0.59, 0.56], [0.46, 0.87, 0.24, 0.8], [0.56, 0.17, 0.9, 0.89], [0.94, 0.3, 0.12, 0.73]] ev 0.671
('filter_first', '61', 452916961, 'r') 0 argmax template per map [0 1 2 2] [[0.94, 0.21, 0.16, 0.71], [0.19, 0.91, 0.61, 0.69], [0.59, 0.43, 0.85, 0.91], [0.33, 0.86, 0.09, 0.76]] ev 0.663
('filter_first', '61', 452916961, 'r') 1 argmax template per map [3 1 2 2] [[0.81, 0.43, 0.59, 0.57], [0.46, 0.87, 0.22, 0.8], [0.55, 0.18, 0.9, 0.89], [0.95, 0.31, 0.11, 0.73]] ev 0.671
('filter_first', '61', 452917961, 'r') 0 argmax template per map [0 1 2 2] [[0.96, 0.09, 0.14, 0.71], [0.1, 0.92, 0.66, 0.7], [0.65, 0.35, 0.84, 0.9], [0.4, 0.81, 0.13, 0.77]] ev 0.663
('filter_first', '61', 452917961, 'r') 1 argmax template per map [3 1 2 2] [[0.82, 0.45, 0.59, 0.56], [0.47, 0.86, 0.24, 0.81], [0.57, 0.15, 0.91, 0.89], [0.94, 0.31, 0.12, 0.72]] ev 0.671
('filter_first', '61', 452918961, 'r') 0 argmax template per map [0 1 2 3] [[0.97, 0.08, 0.22, 0.72], [0.03, 0.95, 0.63, 0.71], [0.69, 0.33, 0.88, 0.83], [0.45, 0.66, 0.15, 0.86]] ev 0.663
('filter_first', '61', 452918961, 'r') 1 argmax template per map [2 1 2 3] [[0.8, 0.25, 0.59, 0.74], [0.02, 0.93, 0.77, 0.52], [0.82, 0.43, 0.92, 0.5], [0.19, 0.35, 0.7, 0.97]] ev 0.672
('filter_first', '61', 452919961, 'r') 0 argmax template per map [0 1 2 2] [[0.95, 0.17, 0.15, 0.71], [0.17, 0.91, 0.63, 0.69], [0.6, 0.4, 0.85, 0.91], [0.36, 0.85, 0.11, 0.76]] ev 0.663
('filter_first', '61', 452919961, 'r') 1 argmax template per map [2 1 2 3] [[0.8, 0.24, 0.6, 0.72], [0.03, 0.93, 0.77, 0.52], [0.82, 0.45, 0.91, 0.46], [0.2, 0.36, 0.71, 0.98]] ev 0.671
('filter_first', '62', 452915961, 'r') 0 argmax template per map [0 1 2 2] [[0.95, 0.26, 0.11, 0.7], [0.17, 0.89, 0.61, 0.71], [0.
[... 114 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > mm.py <<'E'
import pickle,sys,os,time; sys.path.insert(0,sys.argv[1]); os.environ["OPENBLAS_NUM_THREADS"]="1"
import sleepms as s,numpy as np
from concurrent.futures import ProcessPoolExecutor
CL=pickle.load(open("clus.pkl","rb")); K=list(CL)
def go(a):
    vi,c,start=a; M=np.array([q[0] for q in CL[K[vi]]])[c::2]; res=[]
    M=s.normed(M-M.mean(2,keepdims=True))
    for r in range(start,start+60):
        m=s.mean_maps(M,np.random.default_rng([7,r]),restarts=1)
        f=np.abs(np.einsum("ske,me->smk",M,m)); from scipy.optimize import linear_sum_assignment as L
        res.append((np.mean([x[L(-x)].mean() for x in f]),m))
    return vi,c,res
if __name__=="__main__":
    t=time.time()
    with ProcessPoolExecutor(4) as p: R=list(p.map(go,[(v,c,r) for v in (0,1,4,6,8,10) for c in(0,1) for r in(0,60)]))
    by={}
    for v,c,r in R: by.setdefault((v,c),[]).extend(r)
    for k,r in by.items():
        r.sort(key=lambda x:-x[0]); b=r[0][1]
        print(K[k[0]],k[1],"scores",[round(x[0],5) for x in r[:12:1]],"n at best",sum(abs(x[0]-r[0][0])<1e-6 for x in r),"of",len(r),"map agreement of next distinct",[ (round(x[0],5),np.abs(x[1]@b.T).max(1).round(2).tolist()) for x in r if r[0][0]-x[0]>1e-6][:3])
    print(time.time()-t)
E
v/bin/python mm.py ~/work/encore-registry/encore-registry/entries/bai-2025
```

```
('filter_first', '61', 452915961, 'r') 0 scores [np.float64(0.85124), np.float64(0.85124), np.float64(0.85124), np.float64(0.85124), np.float64(0.85124), np.float64(0.85123), np.float64(0.85123), np.float64(0.85121), np.float64(0.85121), np.float64(0.85121), np.float64(0.85121), np.float64(0.85121)] n at best 2 of 120 map agreement of next distinct [(np.float64(0.85124), [1.0, 1.0, 1.0, 1.0]), (np.float64(0.85124), [1.0, 1.0, 1.0, 1.0]), (np.float64(0.85124), [1.0, 1.0, 1.0, 1.0])]
('filter_first', '61', 452915961, 'r') 1 scores [np.float64(0.85387), np.float64(0.85387), np.float64(0.85387), np.float64(0.85387), np.float64(0.85387), np.float64(0.85387), np.float64(0.85387), np.float64(0.85387), np.float64(0.85387), np.float64(0.85387), np.float64(0.85387), np.float64(0.85387)] n at best 18 of 120 map agreement of next distinct [(np.float64(0.85356), [1.0, 1.0, 1.0, 1.0]), (np.float64(0.85356), [1.0, 1.0, 1.0, 1.0]), (np.float64(0.85341), [0.94, 0.95, 0.99, 1.0])]
('filter_first', '61', 452916961, 'r') 0 scores [np.float64(0.85121), np.float64(0.85121), np.float64(0.85121), np.float64(0.85121), np.float64(0.85121), np.float64(0.85117), np.float64(0.85117), np.float64(0.85117), np.float64(0.85117), np.float64(0.85112), np.float64(0.85112), np.float64(0.85112)] n at best 5 of 120 map agreement of next distinct [(np.float64(0.85117), [1.0, 1.0, 1.0, 1.0]), (np.float64(0.85117), [1.0, 1.0, 1.0, 1.0]), (np.float64(0.85117), [1.0, 1.0, 1.0, 1.0])]
('filter_first', '61', 452916961, 'r') 1 scores [np.float64(0.8542), np.float64(0.8542), np.float64(0.8542), np.float64(0.8542), np.float64(0.8542), np.float64(0.8542), np.float64(0.8542), np.float64(0.8542), np.float64(0.8542), np.float64(0.8542), np.float64(0.8542), np.float64(0.85414)] n at best 11 of 120 map agreement of next distinct [(np.float64(0.85414), [1.0, 1.0, 1.0, 1.0]), (np.float64(0.85403), [1.0, 1.0, 1.0, 1.0]), (np.float64(0.85403), [1.0, 1.0, 1.0, 1.0])]
('filter_first', '61', 452919961, 'r') 0 scores [np.float6
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry/entries/bai-2025; python3 - <<'E'
s=open('sleepms.py').read()
s=s.replace("def mean_maps(sets: np.ndarray, rng: np.random.Generator, restarts: int = 20)","def mean_maps(sets: np.ndarray, rng: np.random.Generator, restarts: int = 200)")
s=s.replace("updates the mean after each set; here all sets are assigned, then the mean is updated.\"\"\"","updates the mean after each set and stops 20 starts after the last improvement; here all sets are\n    assigned, then the mean is updated, and 200 starts are made.\"\"\"")
s=s.replace("from scipy import signal\n","from scipy import signal, stats\n").replace("import urllib.request\nimport warnings\n","import urllib.request\nimport warnings\nfrom concurrent.futures import ProcessPoolExecutor\nfrom functools import partial\n")
s+='''

# ---------------------------------------------------------------- all recordings

WORKERS = 4


def _limit():
    import threadpoolctl
    _limit.keep = threadpoolctl.threadpool_limits(1)


def _process(job, files, positions):
    subject, condition, order, readings, spectra = job
    return process(files, subject, condition, positions, order, readings, spectra)


def clean_all(files, positions, subjects) -> tuple[list[dict], list[dict]]:
    """Every eyes-open recording cleaned (subject by subject, SC then SD), and the recordings whose
    electrode order was corrected cleaned once more with the names stored in the files."""
    jobs = [(a, c, "resolved", ("filter_first", "ica_first", "likely"), True) for a in subjects for c in CONDITIONS]
    with ProcessPoolExecutor(WORKERS, initializer=_limit) as pool:
        work = partial(_process, files=files, positions=positions)
        resolved = list(pool.map(work, jobs))
        again = [(o["subject"], o["condition"], "stored", ("filter_first",), False) for o in resolved
                 if o["info"]["used_order"] != o["info"]["stored_order"]]
        redone = {(o["subject"], o["condition"]): o for o in pool.map(work, again)}
    stored = [redone.get((o["subject"], o["condition"]), o) for o in resolved]
    return resolved, stored


def _cluster(job):
    maps, k, seed = job
    return kmeans(maps, k, np.random.default_rng(seed))


def cluster_all(records, reading, montage, seed, ks=(4,)) -> dict[int, list]:
    """Clustering of each recording by itself; its generator is seeded by (seed, recording, classes)."""
    jobs = ((o["readings"][reading][montage]["maps"], k, [seed, i, k]) for k in ks for i, o in enumerate(records))
    with ProcessPoolExecutor(WORKERS, initializer=_limit) as pool:
        done = list(pool.map(_cluster, jobs, chunksize=4))
    return {k: done[j * len(records):(j + 1) * len(records)] for j, k in enumerate(ks)}


def group_maps(clusters: list, seed: int, template: np.ndarray | None = None) -> dict:
    """Mean maps of SC and SD and the grand mean of the two (pop_CombMSMaps). With a template (four
    classes) all are put in its order, A to D; otherwise the condition means follow the grand mean."""
    each = np.array([c[0] for c in clusters])
    rng = np.random.default_rng([seed, 10_000])
    means = [mean_maps(each[c::2], rng) for c in (0, 1)]
    grand = mean_maps(np.array(means), rng)
    if template is not None:
        grand = grand[match(grand, template)[0]]
        means = [m[match(m, template)[0]] for m in means]
    else:
        means = [m[match(m, grand)[0]] for m in means]
    return dict(each=each, SC=means[0], SD=means[1], grand=grand)


def parameters(records, reading, montage, group: dict, maps: str, template=None) -> dict[str, np.ndarray]:
    """Microstate parameters, participants x (SC, SD) x classes, under a reading of P5: maps is
    "grand", "condition", "own" (each recording's, in the grand mean's order) or "template"."""
    rows = []
    for i, o in enumerate(records):
        if maps == "own":
            m = group["each"][i][match(group["each"][i], group["grand"])[0]]
        else:
            m = {"grand": group["grand"], "condition": group[CONDITIONS[i % 2]], "template": template}[maps]
        rows.append(backfit(o["readings"][reading][montage], m))
    return {k: np.array([r[k] for r in rows]).reshape(len(records) // 2, 2, -1) for k in rows[0]}


def paired(sc, sd) -> dict:
    """Paired-sample t-test, two-sided, sign SC minus SD as the paper prints it (P1)."""
    ok = ~(np.isnan(sc) | np.isnan(sd))
    r = stats.ttest_rel(sc[ok], sd[ok])
    return dict(n=int(ok.sum()), SC=float(sc[ok].mean()), SD=float(sd[ok].mean()), t=float(r.statistic), p=float(r.pvalue))


def pearson(a, b) -> dict:
    ok = ~(np.isnan(a) | np.isnan(b))
    r = stats.pearsonr(a[ok], b[ok])
    ci = r.confidence_interval()
    return dict(n=int(ok.sum()), r=float(r.statistic), p=float(r.pvalue), low=float(ci.low), high=float(ci.high))
'''
open('sleepms.py','w').write(s)
E
printf 'matplotlib\nmne\nmne-icalabel\nnumpy\nonnxruntime\npandas\npython-picard\nscipy\nthreadpoolctl\n' > requirements.in
cat > entry.yaml <<'E'
schema_version: 1
name: bai-2025
type: reproduction
title: EEG microstates, sleepiness and mood after sleep deprivation (Bai et al. 2025)
description: Tests the findings of Bai, Fan, Xiang and Lei (2025) on OpenNeuro ds004902, resting EEG of
  71 participants after normal sleep and after a night without sleep, with sleepiness, vigilance and
  mood scores. It cleans the eyes-open recordings with automatic rules, clusters and backfits four
  microstates as MICROSTATELAB does, and compares their parameters between the conditions and with the
  scores. It also shows recordings whose electrode labels do not belong to their signals.
license: Apache-2.0
notebooks:
- path: reproduce_bai_2025.ipynb
  title: Reproducing Bai et al. (2025) from ds004902
  runtime_minutes: 35
helpers:
- sleepms.py
related:
- id: openneuro:ds004902/1.0.8
  relation: uses_data
- id: doi:10.3390/brainsci15040423
  relation: reproduces
E
cd ../..; date -u; python tools/entry.py lock entries/bai-2025 2>&1 | tail -5; grep -n python entries/bai-2025/entry.yaml; grep -nE "^(numpy|onnx|mne|scipy|torch|numba)" entries/bai-2025/requirements.lock.txt; head -80 entries/fouke-2025/*.ipynb | grep -n "pip install" ; ls schemas; grep -rl "openneuro" entries/*/entry.yaml | head -3
```

```
Tue Dec 29 15:39:46 UTC 2026
wrote bai-2025/requirements.lock.txt (Python 3.13, with hashes)
11:python: "3.13"
705:mne==1.13.2 \
711:mne-icalabel==0.10.0 \
719:numpy==2.6.0 \
805:onnxruntime==1.32.0 \
1086:scipy==1.18.1 \
attempt.schema.json
claims.schema.json
entry.schema.json
paper-match.schema.json
record.schema.json
entries/bai-2025/entry.yaml
entries/dimakopoulos-2022/entry.yaml
entries/hassall-2022/entry.yaml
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

Base directory for this skill: /tmp/claude-1001/bundled-skills/2.1.354/081b4217ab9b8b3421960776d65f1d8a/dataviz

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
grep -nEi "slot|blue|#[0-9a-f]{6}" /tmp/claude-1001/bundled-skills/2.1.354/081b4217ab9b8b3421960776d65f1d8a/dataviz/references/palette.md | head -40
```

```
10:Everything below is plain hex. In an HTML chart, **define the slots you use as
18:  --surface-1:      #ffffff;   /* chart surface */
19:  --text-primary:   #191919;
20:  --text-secondary: #666666;
21:  --series-1:       #257de0;   /* categorical slot 1 */
27:    --surface-1:      #191919;
28:    --text-primary:   #efefef;
29:    --text-secondary: #9c9c9c;
30:    --series-1:       #338ced;
35:  --surface-1:      #191919;
36:  --text-primary:   #efefef;
37:  --text-secondary: #9c9c9c;
38:  --series-1:       #338ced;
52:| Slot | Hue | Light | Dark |
54:| 1 | blue | `#257de0` | `#338ced` |
55:| 2 | orange | `#f47230` | `#e76624` |
56:| 3 | aqua | `#00b894` | `#00a888` |
57:| 4 | yellow | `#f2a600` | `#d28e05` |
58:| 5 | magenta | `#ee7fac` | `#e24d8b` |
59:| 6 | green | `#008a17` | `#0aac23` |
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > build.py <<'EOF'
import sys, os, zlib
OUT = sys.argv[1]
cells = []
def md(t): cells.append(("markdown", t.strip("\n"), []))
def code(t, *tags): cells.append(("code", t.strip("\n"), list(tags)))
exec(open("text.py").read())

md(HEADER)
code('''
import io
import time
import warnings
import zlib

import matplotlib.pyplot as plt
import mne
import numpy as np
import pandas as pd
import scipy.io
from scipy import stats

import sleepms as ms

pd.set_option("display.width", 200, "display.max_columns", 60, "display.max_rows", 200)
started = time.time()
files = ms.snapshot_files()
positions = ms.electrode_table(files)
table = ms.read_tsv(files, "participants.tsv").set_index("participant_id")
subjects = list(table.index)
seed = lambda claim: zlib.crc32(f"bai-2025/{claim}".encode())
print(f"{ms.DATASET} snapshot {ms.TAG}: {len(files)} files; participants.tsv id {files['participants.tsv']['id']}")

resolved, stored = ms.clean_all(files, positions, subjects)
print(f"cleaned {len(resolved)} eyes-open recordings in {(time.time() - started) / 60:.1f} min")
''')
md("## Data check\n\nEach check of the metadata against the values is stated under its output.")
code('''
print("Participants:", len(table), "; sex:", table.Gender.value_counts().to_dict(), "; session order:", table.SessionOrder.value_counts().to_dict())
numeric = ["Age", "PSQI_GlobalScore", "SleepDiary_item3_NS", "KSS_NS", "KSS_SD", "SSS_NS", "SSS_SD", "PANAS_P_NS", "PANAS_P_SD",
           "PANAS_N_NS", "PANAS_N_SD", "SAI_NS", "SAI_SD", "PVT_item1_NS", "PVT_item1_SD", "PVT_item2_NS", "PVT_item2_SD", "PVT_item3_NS", "PVT_item3_SD"]
print(table[numeric].describe().T[["count", "mean", "std", "min", "max"]].round(2).to_string())
print("\\nValid pairs: KSS", int(table[["KSS_NS", "KSS_SD"]].notna().all(axis=1).sum()), "(paper 33); PVT",
      int(table[["PVT_item2_NS", "PVT_item2_SD"]].notna().all(axis=1).sum()), "(paper 38); PANAS",
      int(table[["PANAS_P_NS", "PANAS_P_SD"]].notna().all(axis=1).sum()), "(paper 71 SC, 68 SD)")
eyes = lambda t: sorted(k for k in files if k.endswith(f"task-{t}_eeg.fdt"))
print("Eyes-open recordings:", len(eyes("eyesopen")), "; eyes-closed:", len(eyes("eyesclosed")), "; PVT trial files:", sum(k.endswith("_beh.tsv") for k in files))
print("Files under derivatives/, or lists of exclusions or of rejected data:", [k for k in files if "deriv" in k or "exclu" in k or "reject" in k])
''', "sanity")
code('''
info = pd.DataFrame([dict(subject=o["subject"], condition=o["condition"], seconds=o["seconds"], n_bad=len(o["bad"]), gross=o["gross"],
                          **{k: v for k, v in o["info"].items() if k != "gfp_signature"},
                          **{f"{r}_{k}": o["readings"][r][k] for r in ("filter_first", "ica_first", "likely") for k in ("removed", "converged")},
                          retained=o["readings"]["filter_first"]["61"]["retained"], retained_ica_first=o["readings"]["ica_first"]["61"]["retained"],
                          peak_uv=o["readings"]["filter_first"]["61"]["peak_uv"], peaks=len(o["readings"]["filter_first"]["61"]["at"])) for o in resolved])
print("Sampling rate by condition:"); print(pd.crosstab(info.condition, info.rate).to_string())
print("\\nGFP at its peaks after cleaning (uV): median %.1f, range %.1f to %.1f, as expected for eyes-open EEG in uV" % (info.peak_uv.median(), info.peak_uv.min(), info.peak_uv.max()))
print("\\nCleaning, mean (sd) per recording [paper: retained 225.13 (29.17) and 231.00 (38.08) s; interpolated 2.38 (2.15) and 2.44 (2.26)]")
print(info.groupby("condition")[["seconds", "retained", "retained_ica_first", "n_bad", "filter_first_removed", "ica_first_removed", "likely_removed", "peaks"]].agg(["mean", "std"]).round(2).T.unstack().to_string())
print("ICA converged:", int(info.filter_first_converged.sum()), "and", int(info.ica_first_converged.sum()), "of", len(info))

# the same recording deposited twice? The GFP trace does not depend on the electrode names.
g = [o["info"]["gfp_signature"] for o in resolved]
top = []
for i in range(len(g)):
    for j in range(i):
        n = min(len(g[i]), len(g[j]))
        top.append((np.corrcoef(g[i][:n], g[j][:n])[0, 1], i, j))
top.sort(reverse=True)
print("\\nLargest correlations of the GFP traces of two recordings:", [(round(float(c), 2), *(f"{resolved[k]['subject']} {resolved[k]['condition']}" for k in (i, j))) for c, i, j in top[:4]])
''', "sanity")
md(SANITY)
md("### Problems found in the files\n\nEach has a cell of its own.")
code('''
t = ms.read_tsv(ms.snapshot_files(), "participants.tsv")
same = (t.PANAS_P_SD == t.SAI_NS) & (t.PANAS_N_SD == t.SAI_SD)
print("Rows with an SAI score:", int(t.SAI_NS.notna().sum()), "; of these PANAS_P_SD = SAI_NS and PANAS_N_SD = SAI_SD in", int(same.sum()),
      "(", t.participant_id[same].iloc[0], "to", t.participant_id[same].iloc[-1], ")")
print("Rows without an SAI score where the columns could be compared:", int((t.SAI_NS.isna() & t.PANAS_P_SD.notna()).sum()))
print(t.loc[same, ["participant_id", "PANAS_P_SD", "SAI_NS", "PANAS_N_SD", "SAI_SD"]].head(5).to_string(index=False))
print("PANAS scales run from 10 to 50; PANAS_P_SD or PANAS_N_SD above 50 in", int(((t.PANAS_P_SD > 50) | (t.PANAS_N_SD > 50)).sum()), "rows")
print("Mean PANAS_P_SD: all %.2f, other rows %.2f, paper 21.72" % (t.PANAS_P_SD.mean(), t.PANAS_P_SD[~same].mean()))
print("Mean PANAS_N_SD: all %.2f, other rows %.2f, paper 16.63" % (t.PANAS_N_SD.mean(), t.PANAS_N_SD[~same].mean()))
''', "finding-panas-sai")
code('''
# How well the signals follow the electrode layout: over pairs of electrodes, the correlation of the
# signals' correlation with the closeness of the electrodes, under the .set file's names, the names of
# channels.tsv, and the orders that explain the misfits (sleepms.orders).
fit = info[["subject", "condition", "stored_order", "used_order", "fit_table", "fit_cap", "fit_end4", "fit_twice", "fit_blocks"]].copy()
fit["fit_set_names"] = [r["fit_" + r.stored_order] for _, r in fit.iterrows()]
changed = fit[fit.used_order != fit.stored_order]
rest = fit[fit.used_order == fit.stored_order]
print("channels.tsv is one file for all recordings:", len({files[ms.stem(a, c) + "_channels.tsv"]["id"] for a in subjects for c in ms.CONDITIONS}) == 1)
print("Order of the names in the .set files:", fit.stored_order.value_counts().to_dict(), "(table = as channels.tsv, cap = another order)")
print("\\nRecordings whose .set names do not fit the signals, and the order that does:")
print(changed.drop(columns="stored_order").round(2).to_string(index=False))
print("\\nBy condition:", changed.condition.value_counts().to_dict())
print("Fit of the .set names in the other %d recordings: median %.2f, lowest %s" % (len(rest), rest.fit_set_names.median(), rest.nsmallest(3, "fit_set_names")[["subject", "condition", "fit_set_names"]].round(2).values.tolist()))
wrong_tsv = fit[fit.used_order != "table"]
print("Recordings for which channels.tsv has the wrong order:", len(wrong_tsv), "; of these the .set file is right in", int((wrong_tsv.used_order == wrong_tsv.stored_order).sum()))
''', "finding-electrode-names")
code('''
def trials(subject, condition):
    s = f"ses-{1 + ms.CONDITIONS.index(condition)}"
    name = f"{subject}/{s}/beh/{subject}_{s}_task-pvt_beh.tsv"
    return pd.to_numeric(ms.read_tsv(files, name).iloc[:, 1]) if name in files else None

LAPSE = {"SC": 500, "SD": 700}          # Methods 2.3
column = {"SC": "NS", "SD": "SD"}
pvt = {(a, c): trials(a, c) for a in subjects for c in ms.CONDITIONS}
pvt = {k: v for k, v in pvt.items() if v is not None}
summary = {k: (v[v <= LAPSE[k[1]]].median(), v[v <= LAPSE[k[1]]].std()) for k, v in pvt.items()}
own, rows = 0, []
for (a, c), v in pvt.items():
    row = (table.loc[a, "PVT_item2_" + column[c]], table.loc[a, "PVT_item3_" + column[c]])
    agrees = lambda s: abs(s[0] - row[0]) < 0.01 and abs(s[1] - row[1]) < 0.02
    if agrees(summary[a, c]):
        own += 1
    elif not np.isnan(row[0]):
        rows.append(dict(row=a, condition=c, table_median=row[0], table_sd=row[1], own_file_median=summary[a, c][0], own_file_sd=round(summary[a, c][1], 2),
                         equals_file_of=", ".join(f"{x} {y}" for (x, y), s in summary.items() if agrees(s)) or "none"))
print(f"{len(pvt)} trial files. The table's median and SD of RT equal those of the row's own file, lapses left out, in {own}; in {len(rows)} they do not:")
print(pd.DataFrame(rows).to_string(index=False))
''', "finding-pvt-rows")
code('''
short = info[info.samples < info.header_samples]
print("Data files shorter than their header says:")
print(short[["subject", "condition", "rate", "header_samples", "samples", "partial_values"]].to_string(index=False), "\\n(partial_values: numbers left over after the last whole sample of 61)")
print("Sidecar RecordingDuration:", {f"{r.subject} {r.condition}": __import__("json").loads(ms.fetch(files[ms.stem(r.subject, r.condition) + "_eeg.json"]["urls"][0]))["RecordingDuration"] for r in short.itertuples()},
      "s; in the data:", (short.samples / short.rate).round(1).tolist(), "s")
''', "finding-truncated")
code('''
hour = lambda s: pd.to_numeric(s.str.split(":").str[0], errors="coerce")
times = pd.DataFrame({"SC": hour(table.EEG_SamplingTime_Open_NS), "SD": hour(table.EEG_SamplingTime_Open_SD)})
print("Hour of the eyes-open EEG (paper: between 9:00 and 10:00 a.m.):")
print(times.apply(lambda s: pd.cut(s, [0, 8.5, 9.5, 12.5, 24], labels=["7 or 8", "9", "10 to 12", "13 or later"]).value_counts().reindex(["7 or 8", "9", "10 to 12", "13 or later"])).to_string())
print("Afternoon or evening in both sessions:", int((times > 12).all(axis=1).sum()), "participants, of whom with KSS", int(((times > 12).all(axis=1) & table.KSS_SD.notna()).sum()))
''', "finding-recording-times")
code('''
odd = info[(info.offset < 0.5) & (info.sd < 15)]
print("Median absolute offset of the electrodes: %.1f uV over all recordings" % info.offset.median())
print("Recordings with no offset and little slow signal, unlike the rest (already high-pass filtered):")
print(odd[["subject", "condition", "offset", "sd"]].round(2).to_string(index=False))
names_kept = 0
for o in resolved[:6] + resolved[80:86]:
    m = scipy.io.loadmat(io.BytesIO(ms.fetch(files[ms.stem(o["subject"], o["condition"]) + "_eeg.set"]["urls"][0])), squeeze_me=True, struct_as_record=False)["EEG"]
    text = " ".join([str(m.setname), str(m.comments), str(m.history)])
    names_kept += any(w in text for w in (".eeg", ".vhdr", ".cnt"))
print("Of 12 .set headers read, those that keep an original recording's file name:", names_kept, "(names not printed)")
''', "finding-headers")
md(FINDINGS)

md("## Behaviour and questionnaires")
md("### table1-participants\n\n> The sample is 71 participants with a mean age of 20.00 years, 47.89% female, with a mean PSQI score of 5.05 (66 participants) and a mean diary rating of the last night's sleep of 7.51 in the sleep control condition (53 participants).")
code('''
values = [("participants", len(table), 71, 0), ("mean age", table.Age.mean(), 20.0, 2.0), ("female (%)", 100 * (table.Gender == "F").mean(), 47.89, 4.789),
          ("mean PSQI", table.PSQI_GlobalScore.mean(), 5.05, 0.505), ("mean diary rating, SC", table.SleepDiary_item3_NS.mean(), 7.51, 0.751)]
for name, v, e, tol in values:
    print(f"{name}: {v:.2f}, paper {e} (tolerance {tol}): {'holds' if abs(v - e) <= tol else 'does not hold'}")
print("Valid values: PSQI", int(table.PSQI_GlobalScore.notna().sum()), "(paper 66); diary SC", int(table.SleepDiary_item3_NS.notna().sum()), "(paper 53); diary SD: no such column (paper 51)")
''', "claim:table1-participants")
md(R["table1-participants"])
md("""### The paired tests of Table 1 and Figure 1

Paired-sample t-tests, SC against SD (Methods 2.6). The rows of the PANAS after sleep deprivation that hold SAI scores are left out. The readings of the FDR correction (P1) are computed over these tests.""")
code('''
bad_panas = (table.PANAS_P_SD == table.SAI_NS) & (table.PANAS_N_SD == table.SAI_SD)
pa_sd, na_sd = table.PANAS_P_SD.mask(bad_panas), table.PANAS_N_SD.mask(bad_panas)
tests = {"KSS": (table.KSS_NS, table.KSS_SD), "median RT": (table.PVT_item2_NS, table.PVT_item2_SD), "PANAS-PA": (table.PANAS_P_NS, pa_sd),
         "PANAS-NA": (table.PANAS_N_NS, na_sd), "lapses": (table.PVT_item1_NS, table.PVT_item1_SD), "SD of RT": (table.PVT_item3_NS, table.PVT_item3_SD)}
behaviour = pd.DataFrame({k: ms.paired(a.to_numpy(float), b.to_numpy(float)) for k, (a, b) in tests.items()}).T
behaviour["mean_SC_all_valid"] = [a.mean() for a, b in tests.values()]
behaviour["mean_SD_all_valid"] = [b.mean() for a, b in tests.values()]
behaviour["p_BH_4_tests"] = np.r_[stats.false_discovery_control(behaviour.p[:4].astype(float)), [np.nan] * 2]
behaviour["p_BH_6_tests"] = stats.false_discovery_control(behaviour.p.astype(float))
behaviour["paper_t"] = [-5.72, -7.42, 5.22, 0.20, -0.25, -4.27]
print(behaviour.astype(float).round(4).to_string())
''')
def beh(cid, title, body, extra=""):
    md(f"### {cid}\n\n> {title}")
    code(body, "claim:" + cid)
    md(R[cid])
beh("fig1a-kss-increase", "Subjective sleepiness (KSS score) is higher after sleep deprivation than after normal sleep (6.70 against 4.67).", '''
r = behaviour.loc["KSS"]
print(f"KSS: SC {r.SC:.2f} (paper 4.67), SD {r.SD:.2f} (paper 6.70), t = {r.t:.2f} (paper -5.72), p = {r.p:.2g}, n = {r.n:.0f}")
''')
beh("fig1b-rt-increase", "Median reaction time on the PVT is longer after sleep deprivation than after normal sleep (355.26 against 315.54 ms).", '''
r = behaviour.loc["median RT"]
print(f"participants.tsv: pairs SC {r.SC:.2f}, SD {r.SD:.2f}; all valid SC {r.mean_SC_all_valid:.2f}, SD {r.mean_SD_all_valid:.2f} (paper 315.54, 355.26); t = {r.t:.2f} (paper -7.42), p = {r.p:.2g}, n = {r.n:.0f}")
both = [a for a in subjects if (a, "SC") in pvt and (a, "SD") in pvt]
def from_trials(measure):
    return ms.paired(*[np.array([measure(pvt[a, c], c) for a in both], float) for c in ms.CONDITIONS])
variants = {"all responses": lambda v, c: v.median(), "without responses under 100 ms": lambda v, c: v[v >= 100].median(),
            "without lapses, as the table": lambda v, c: v[v <= LAPSE[c]].median()}
for name, f in variants.items():
    q = from_trials(f)
    print(f"trial files, {name}: SC {q['SC']:.2f}, SD {q['SD']:.2f}, t = {q['t']:.2f}, p = {q['p']:.2g}, n = {q['n']}")
''')
beh("table1-rt-variability-increase", "The standard deviation of PVT reaction time is larger after sleep deprivation than after normal sleep (78.55 against 58.27).", '''
r = behaviour.loc["SD of RT"]
print(f"participants.tsv: pairs SC {r.SC:.2f}, SD {r.SD:.2f}; all valid SC {r.mean_SC_all_valid:.2f}, SD {r.mean_SD_all_valid:.2f} (paper 58.27, 78.55); t = {r.t:.2f} (paper -4.27), p = {r.p:.2g}, n = {r.n:.0f}")
for name, f in {"all responses": lambda v, c: v.std(), "without lapses, as the table": lambda v, c: v[v <= LAPSE[c]].std()}.items():
    q = from_trials(f)
    print(f"trial files, {name}: SC {q['SC']:.2f}, SD {q['SD']:.2f}, t = {q['t']:.2f}, p = {q['p']:.2g}, n = {q['n']}")
''')
beh("table1-lapses-unchanged", "The number of PVT lapses does not differ between sleep deprivation and normal sleep (2.24 against 2.00, p = 0.808), with lapses defined by a longer threshold after deprivation.", '''
r = behaviour.loc["lapses"]
print(f"participants.tsv: pairs SC {r.SC:.2f}, SD {r.SD:.2f}; all valid SC {r.mean_SC_all_valid:.2f}, SD {r.mean_SD_all_valid:.2f} (paper 2.00, 2.24); t = {r.t:.2f} (paper -0.25), p = {r.p:.3f}, n = {r.n:.0f}")
for name, f in {"over 500 ms in SC, over 700 ms in SD": lambda v, c: (v > LAPSE[c]).sum(), "over 500 ms in both": lambda v, c: (v > 500).sum()}.items():
    q = from_trials(f)
    print(f"trial files, {name}: SC {q['SC']:.2f}, SD {q['SD']:.2f}, t = {q['t']:.2f}, p = {q['p']:.3g}, n = {q['n']}")
''')
beh("fig1c-positive-affect-decrease", "Positive affect (PANAS-PA) is lower after sleep deprivation than after normal sleep (21.72 against 27.96).", '''
r = behaviour.loc["PANAS-PA"]
print(f"SAI rows left out: (a) all valid SC {r.mean_SC_all_valid:.2f}, SD {r.mean_SD_all_valid:.2f}; (b) pairs SC {r.SC:.2f}, SD {r.SD:.2f} (paper 27.96, 21.72; tolerances 2.796, 2.172)")
print(f"t = {r.t:.2f} (paper 5.22), p = {r.p:.3g}, BH over 4 tests {r.p_BH_4_tests:.3g}, over 6 {r.p_BH_6_tests:.3g}, n = {r.n:.0f} pairs")
q = ms.paired(table.PANAS_P_NS.to_numpy(float), table.PANAS_P_SD.to_numpy(float))
print(f"file as it is: SC {q['SC']:.2f}, SD {q['SD']:.2f}, t = {q['t']:.2f}, p = {q['p']:.3g}, n = {q['n']}")
lost = int(bad_panas.sum()); print(f"mean the {lost} missing scores need for the paper's 21.72 over 68: {(21.72 * 68 - pa_sd.sum()) / lost:.2f}")
''')
beh("fig1c-negative-affect-unchanged", "Negative affect (PANAS-NA) does not change after sleep deprivation (16.63 against 16.73).", '''
r = behaviour.loc["PANAS-NA"]
print(f"SAI rows left out: pairs SC {r.SC:.2f}, SD {r.SD:.2f}; all valid SC {r.mean_SC_all_valid:.2f}, SD {r.mean_SD_all_valid:.2f} (paper 16.73, 16.63); t = {r.t:.2f} (paper 0.20), p = {r.p:.3g}, n = {r.n:.0f} pairs")
q = ms.paired(table.PANAS_N_NS.to_numpy(float), table.PANAS_N_SD.to_numpy(float))
print(f"file as it is: SC {q['SC']:.2f}, SD {q['SD']:.2f}, t = {q['t']:.2f}, p = {q['p']:.3g}, n = {q['n']}")
print(f"mean the {lost} missing scores need for the paper's 16.63 over 68: {(16.63 * 68 - na_sd.sum()) / lost:.2f}")
''')

md(MSINTRO)
code('''
koenig, koenig_names, koenig_at = ms.koenig2002()
cap61 = ms.unit(positions.to_numpy())
fcz = ms.unit((positions.loc["FC1"] + positions.loc["FC2"]).to_numpy()[None])       # midway between FC1 and FC2
cap62 = np.vstack([cap61, fcz])
template = {"61": (ms.spline_matrix(koenig_at, cap61) @ koenig.T).T, "62": (ms.spline_matrix(koenig_at, cap62) @ koenig.T).T}

base = seed("fig2a-canonical-topographies")
SEEDS = [base + k for k in (0, 1000, 2000, 3000, 4000)]
groups = {}
def cluster(name, records, reading, montage, s):
    each = ms.cluster_all(records, reading, montage, s)[4]
    groups[name] = dict(records=records, reading=reading, montage=montage, seed=s, clusters=each, **ms.group_maps(each, s, template[montage]))
t0 = time.time()
for reading in ("filter_first", "ica_first", "likely"):
    for montage in ("61", "62"):
        cluster((reading, montage, "corrected", 0), resolved, reading, montage, base)
for k, s in enumerate(SEEDS[1:], 1):
    cluster(("filter_first", "61", "corrected", k), resolved, "filter_first", "61", s)
for k, s in enumerate(SEEDS):
    cluster(("filter_first", "61", "stored", k), stored, "filter_first", "61", s)
MAIN = ("filter_first", "61", "corrected", 0)
print(f"{len(groups)} clusterings of {len(resolved)} recordings in {(time.time() - t0) / 60:.1f} min")

# P2 (b): the six participants with the most artifact by the cleaning used here
per = info.assign(lost=1 - info.retained / info.seconds, interpolated=info.n_bad / 61, fit=[r["fit_" + r.used_order] for _, r in info.iterrows()])
score = per.assign(s=per.lost + per.interpolated + (per.fit < 0.5)).groupby("subject").s.max()
six = list(score.sort_values(ascending=False).index[:6])
print("Left out under reading (b) of P2:", {a: round(float(score[a]), 2) for a in six}, "; next:", {a: round(float(score[a]), 2) for a in score.sort_values(ascending=False).index[6:9]})
include = {"65": np.array([a not in six for a in subjects]), "71": np.ones(71, bool)}
relabelled = sorted(set(changed.subject))
print("Participants with a recording whose electrode names were corrected:", len(relabelled))
''')
code('''
def sorted_group(name):
    g = groups[name]
    return {c: ms.match(g[c], template[g["montage"]])[1] for c in ("SC", "SD", "grand")}

def topographies(corr):
    """fig2a: in a condition, each map's best template class is a different one."""
    clean = [len(set(corr[c].argmax(0))) == 4 for c in ms.CONDITIONS]
    return "reproduced" if all(clean) else "partially_reproduced" if any(clean) else "not_reproduced"

for name in groups:
    c = sorted_group(name)
    best = {k: "".join(ms.CLASSES[i] for i in c[k].argmax(0)) for k in c}
    print(name, "best template class of maps A, B, C, D: SC", best["SC"], ", SD", best["SD"], ", grand mean", best["grand"], "->", topographies(c),
          "| own-class |r| SC", np.diag(c["SC"]).round(2), "SD", np.diag(c["SD"]).round(2))
main = sorted_group(MAIN)
for c in ms.CONDITIONS:
    print(f"\\nMain reading, {c}: |spatial correlation| of template classes (rows) with maps (columns)")
    print(pd.DataFrame(main[c], index=list(ms.CLASSES), columns=list(ms.CLASSES)).round(2).to_string())
print("\\n|r| between the SC and SD maps of a class: corrected", np.abs((ms.normed(groups[MAIN]["SC"]) * ms.normed(groups[MAIN]["SD"])).sum(1)).round(2),
      "; names as stored", np.abs((ms.normed(groups["filter_first", "61", "stored", 0]["SC"]) * ms.normed(groups["filter_first", "61", "stored", 0]["SD"])).sum(1)).round(2))
''', "claim:fig2a-canonical-topographies")
code('''
montage = mne.channels.make_dig_montage({n: [-y / 1000, x / 1000, z / 1000] for n, (x, y, z) in positions.iterrows()}, coord_frame="head")
layout = mne.create_info(list(positions.index), 500, "eeg").set_montage(montage)
shown = [("SC", groups[MAIN]["SC"]), ("SD", groups[MAIN]["SD"]), ("SC, names as stored", groups["filter_first", "61", "stored", 0]["SC"]), ("Koenig 2002 template", template["61"])]
fig, axes = plt.subplots(len(shown), 4, figsize=(7.5, 7.5))
for row, (label, maps) in zip(axes, shown):
    for j, ax in enumerate(row):
        v = ms.normed(maps - maps.mean(1, keepdims=True))[j]
        v = v * np.sign(v @ ms.normed(template["61"] - template["61"].mean(1, keepdims=True))[j])
        mne.viz.plot_topomap(v, layout, axes=ax, show=False, contours=4, cmap="RdBu_r", vlim=(-0.3, 0.3), sensors=False)
        ax.set_title(f"{label}\\n{ms.CLASSES[j]}" if j == 0 else ms.CLASSES[j], fontsize=9)
fig.tight_layout(); plt.show()
print("Largest absolute map value drawn (unit-norm maps, colours end at 0.3):", round(max(float(np.abs(ms.normed(m - m.mean(1, keepdims=True))).max()) for _, m in shown), 2))
''')
md(R["fig2a-canonical-topographies"])

md(CLAIMFN)
code('''
KINDS = dict(duration="mean duration (ms)", occurrence="occurrence (per s)", coverage="coverage (%)")
scores = pd.DataFrame({"KSS": table.KSS_SD - table.KSS_NS, "RT": table.PVT_item2_SD - table.PVT_item2_NS, "lapses": table.PVT_item1_SD - table.PVT_item1_NS,
                       "PA": pa_sd - table.PANAS_P_NS, "NA": na_sd - table.PANAS_N_NS, "PA_SD": pa_sd, "PA_SC": table.PANAS_P_NS}).astype(float)
CHANGES = {"fig2b-duration-b-decrease": ("duration", 1, 1, 2.82), "fig2b-duration-c-increase": ("duration", 2, -1, -3.32), "fig2c-occurrence-c-increase": ("occurrence", 2, -1, -3.12),
           "fig2c-occurrence-a-decrease": ("occurrence", 0, 1, 2.77), "fig2c-occurrence-b-decrease": ("occurrence", 1, 1, 3.42), "results-coverage-a-decrease": ("coverage", 0, 1, 2.65),
           "results-coverage-b-decrease": ("coverage", 1, 1, 3.79), "results-coverage-c-increase": ("coverage", 2, -1, -4.24)}
# claim: score, parameter, class, session (None for the SD minus SC change), printed r, tolerance (None for a claim of absence)
CORRELATIONS = {"fig3a-kss-occurrence-b": ("KSS", "occurrence", 1, None, -0.40, 0.04), "fig3b-kss-occurrence-c-none": ("KSS", "occurrence", 2, None, 0.19, None),
                "fig3c-rt-duration-b": ("RT", "duration", 1, None, -0.37, 0.037), "fig3d-rt-duration-c-none": ("RT", "duration", 2, None, -0.13, None),
                "fig4a-pa-duration-b-sd": ("PA_SD", "duration", 1, 1, 0.38, 0.038), "fig4b-pa-duration-b-sc-none": ("PA_SC", "duration", 1, 0, -0.05, None),
                "results-pa-coverage-b-sd": ("PA_SD", "coverage", 1, 1, 0.32, 0.032)}

def value(par, kind, cls, session):
    return par[kind][:, 1, cls] - par[kind][:, 0, cls] if session is None else par[kind][:, session, cls]

def evaluate(par, use, scores=scores):
    """Every microstate claim under one reading: outcome (without FDR correction), statistic, p."""
    t = {k: [ms.paired(par[k][use, 0, j], par[k][use, 1, j]) for j in range(4)] for k in KINDS}
    out = {}
    for claim, (kind, cls, sign, _) in CHANGES.items():
        q = t[kind][cls]
        out[claim] = ("reproduced" if q["p"] < 0.05 and np.sign(q["t"]) == sign else "not_reproduced", q["t"], q["p"])
    q = t["occurrence"][3]
    out["occurrence-d-no-increase"] = ("not_reproduced" if q["p"] < 0.05 and q["t"] < 0 else "reproduced", q["t"], q["p"])
    corr = lambda s, *w: ms.pearson(scores[s].to_numpy()[use], value(par, *w)[use])
    for claim, (s, kind, cls, session, r, tol) in CORRELATIONS.items():
        q = corr(s, kind, cls, session)
        if tol is None:
            o = "reproduced" if q["p"] >= 0.05 else "not_reproduced"
        else:
            o = "not_reproduced" if q["p"] >= 0.05 or np.sign(q["r"]) != np.sign(r) else "reproduced" if abs(q["r"] - r) <= tol else "partially_reproduced"
        out[claim] = (o, q["r"], q["p"])
    kss = [corr("KSS", "occurrence", j, None) for j in (0, 2, 3)]
    low = min(kss, key=lambda q: q["p"])
    out["kss-only-occurrence-b"] = ("reproduced" if low["p"] >= 0.05 else "not_reproduced", low["r"], low["p"])
    mood = {(s, k, j): corr(s, k, j, None) for s in ("PA", "NA") for k in KINDS for j in range(4)}
    hits = [k for k, q in mood.items() if q["p"] < 0.05]
    low = min(mood.values(), key=lambda q: q["p"])
    out["mood-change-no-correlation"] = ("reproduced" if not hits else "not_reproduced" if any(s == "PA" and j == 1 for s, _, j in hits) else "partially_reproduced", low["r"], low["p"])
    return out

MAPS = ("grand", "condition", "own", "template")
parameters = {(n, m): ms.parameters(groups[n]["records"], n[0], n[1], groups[n], m, template[n[1]]) for n in groups for m in MAPS if n[3] == 0 or m == "grand"}
main_par = parameters[MAIN, "grand"]
use = include["65"]
READINGS = [((r, f, "corrected", 0), m, p) for r in ("filter_first", "ica_first", "likely") for f in ("61", "62") for m in MAPS for p in ("65", "71")]
results = {x: evaluate(parameters[x[0], x[1]], include[x[2]]) for x in READINGS}
by_seed = [evaluate(parameters[("filter_first", "61", "corrected", k), "grand"], use) for k in range(5)]
as_stored = [evaluate(parameters[("filter_first", "61", "stored", k), "grand"], use) for k in range(5)]
result = results[MAIN, "grand", "65"]

# Without any correction of names: only participants whose two recordings fit the names in the files
sure = np.array([a not in relabelled for a in subjects])
keep = np.repeat(sure, 2)
part = [o for o, k in zip(resolved, keep) if k]
by_seed_sure = []
for k in range(5):
    g = groups["filter_first", "61", "corrected", k]
    gg = ms.group_maps([c for c, q in zip(g["clusters"], keep) if q], g["seed"], template["61"])
    by_seed_sure.append(evaluate(ms.parameters(part, "filter_first", "61", gg, "grand"), use[sure], scores[sure]))

print("Main reading (names corrected, filter before ICA, 61 electrodes, grand mean maps, 65 participants): mean SC, mean SD, t (SC minus SD), p")
rows = []
for kind in KINDS:
    q = [ms.paired(main_par[kind][use, 0, j], main_par[kind][use, 1, j]) for j in range(4)]
    adj = stats.false_discovery_control([x["p"] for x in q])
    rows += [dict(parameter=KINDS[kind], cls=ms.CLASSES[j], SC=x["SC"], SD=x["SD"], t=x["t"], p=x["p"], p_BH_in_parameter=adj[j]) for j, x in enumerate(q)]
tests12 = pd.DataFrame(rows)
tests12["p_BH_12_tests"] = stats.false_discovery_control(tests12.p)
print(tests12.round(4).to_string(index=False))

def show(claim, unit="t"):
    o, v, p = result[claim]
    print(f"{claim}: main {unit} = {v:.2f}, p = {p:.3g} -> {o}")
    tally = pd.Series([results[x][claim][0] for x in READINGS]).value_counts().to_dict()
    vals = [results[x][claim][1] for x in READINGS]
    print(f"  48 readings of P2, P3 and P5: {tally}, {unit} from {min(vals):.2f} to {max(vals):.2f}")
    for m in MAPS:
        print(f"    maps {m}:", pd.Series([results[x][claim][0] for x in READINGS if x[1] == m]).value_counts().to_dict(), f"; with the main cleaning {unit} = {results[MAIN, m, '65'][claim][1]:.2f}, p = {results[MAIN, m, '65'][claim][2]:.3g}")
    line = lambda rs: "; ".join(f"{r[claim][1]:.2f} (p {r[claim][2]:.2g}) {r[claim][0]}" for r in rs)
    print(f"  five seeds: {line(by_seed)}")
    print(f"  variant, electrode names as stored, five seeds: {line(as_stored)}")
    print(f"  variant, only the {int((use & sure).sum())} participants whose names needed no correction, five seeds: {line(by_seed_sure)}")
''')
code('''
gev = lambda n: parameters[n, "grand"]["explained"].sum(2)[use].mean(0) * 100
print("Explained variance of the four grand mean maps (%), SC and SD [paper 54.6 and 60.4]")
for k in range(5):
    print(f"  seed {k}: names corrected", gev(("filter_first", "61", "corrected", k)).round(1), "; names as stored", gev(("filter_first", "61", "stored", k)).round(1))
compare = pd.DataFrame({"paper": {c: v[3] for c, v in CHANGES.items()}, "names as stored": {c: np.median([r[c][1] for r in as_stored]) for c in CHANGES},
                        "names corrected": {c: np.median([r[c][1] for r in by_seed]) for c in CHANGES}, "participants needing no correction": {c: np.median([r[c][1] for r in by_seed_sure]) for c in CHANGES}})
print("\\nt of the eight changes the paper reports (SC minus SD), median over five seeds:"); print(compare.round(2).to_string())
print("\\nSignificant in the paper's direction, of 8, per seed: names as stored", [sum(r[c][0] == "reproduced" for c in CHANGES) for r in as_stored], "; corrected", [sum(r[c][0] == "reproduced" for c in CHANGES) for r in by_seed],
      "; needing no correction", [sum(r[c][0] == "reproduced" for c in CHANGES) for r in by_seed_sure])
''', "finding-names-make-effect")
md(NAMEEFFECT)
STM = __import__("yaml").safe_load(open(sys.argv[2]))["claims"]
STM = {c["id"]: " ".join(c["statement"].split()) for c in STM}
CH = ["fig2b-duration-b-decrease","fig2b-duration-c-increase","fig2c-occurrence-c-increase","fig2c-occurrence-a-decrease","fig2c-occurrence-b-decrease"]
CO = ["results-coverage-a-decrease","results-coverage-b-decrease","results-coverage-c-increase"]
def msc(cid, extra="", unit="t"):
    md(f"### {cid}\n\n> {STM[cid]}")
    code(f'show("{cid}"' + (f', "{unit}")' if unit != "t" else ")") + ("\n" + extra.strip("\n") if extra else ""), "claim:" + cid)
    md(R[cid])
fdr = '''
row = tests12[(tests12.parameter == KINDS[CHANGES["%s"][0]]) & (tests12.cls == ms.CLASSES[CHANGES["%s"][1]])].iloc[0]
print(f"  paper t = {CHANGES['%s'][3]}; here SC {row.SC:.2f}, SD {row.SD:.2f}; p uncorrected {row.p:.3g}, BH within the parameter {row.p_BH_in_parameter:.3g}, BH over 12 tests {row.p_BH_12_tests:.3g}")
'''
for c in CH: msc(c, fdr % (c, c, c))
msc("occurrence-d-no-increase", '''
print(tests12[(tests12.cls == "D") | ((tests12.cls == "A") & (tests12.parameter == KINDS["duration"]))].round(4).to_string(index=False))
''')
for c in CO: msc(c, fdr % (c, c, c))
md("### Correlations\n\nPearson correlations over the participants with every value (P7). The PVT scores are those of participants.tsv; a variant takes each participant's medians from the trial files under their own name.")
cor = '''
s, kind, cls, session, printed, tol = CORRELATIONS["%s"]
q = ms.pearson(scores[s].to_numpy()[use], value(main_par, kind, cls, session)[use])
print(f"  main: r = {q['r']:.2f}, 95%% CI {q['low']:.2f} to {q['high']:.2f}, n = {q['n']}; paper r = {printed}")
'''
rtx = '''
own_rt = pd.Series({a: pvt[a, "SD"][pvt[a, "SD"] <= 700].median() - pvt[a, "SC"][pvt[a, "SC"] <= 500].median() for a in both}).reindex(subjects).to_numpy(float)
q = ms.pearson(own_rt[use], value(main_par, kind, cls, session)[use])
print(f"  variant, RT from each participant's own trial files: r = {q['r']:.2f}, p = {q['p']:.3g}, n = {q['n']}")
q = ms.pearson(scores["lapses"].to_numpy()[use], value(main_par, kind, cls, session)[use])
print(f"  variant, number of lapses in place of RT: r = {q['r']:.2f}, p = {q['p']:.3g}, n = {q['n']}")
'''
raw = '''
q = ms.pearson(table.PANAS_P_SD.to_numpy(float)[use], value(main_par, kind, cls, session)[use])
print(f"  variant, PANAS_P_SD as in the file, SAI scores included: r = {q['r']:.2f}, p = {q['p']:.3g}, n = {q['n']}")
'''
msc("fig3a-kss-occurrence-b", cor % "fig3a-kss-occurrence-b", "r")
msc("fig3b-kss-occurrence-c-none", cor % "fig3b-kss-occurrence-c-none", "r")
msc("fig3c-rt-duration-b", cor % "fig3c-rt-duration-b" + rtx, "r")
msc("fig3d-rt-duration-c-none", cor % "fig3d-rt-duration-c-none" + rtx, "r")
msc("kss-only-occurrence-b", '''
print("  (r and p above are those of the smallest p among classes A, C and D)")
for kind in KINDS:
    print(f"  change in KSS with change in {KINDS[kind]}:", {ms.CLASSES[j]: (lambda q: f"r {q['r']:.2f} p {q['p']:.3f}")(ms.pearson(scores["KSS"].to_numpy()[use], value(main_par, kind, j, None)[use])) for j in range(4)})
''', "r")
msc("mood-change-no-correlation", '''
print("  (r and p above are those of the smallest p of the 24 tests)")
for s in ("PA", "NA"):
    for kind in KINDS:
        q = [ms.pearson(scores[s].to_numpy()[use], value(main_par, kind, j, None)[use]) for j in range(4)]
        print(f"  change in PANAS-{s} with change in {KINDS[kind]}:", {ms.CLASSES[j]: f"r {x['r']:.2f} p {x['p']:.3f}" for j, x in enumerate(q)}, "n", q[0]["n"])
''', "r")
msc("fig4a-pa-duration-b-sd", cor % "fig4a-pa-duration-b-sd" + raw, "r")
msc("fig4b-pa-duration-b-sc-none", cor % "fig4b-pa-duration-b-sc-none", "r")
msc("results-pa-coverage-b-sd", cor % "results-pa-coverage-b-sd" + raw, "r")

md("### methods-explained-variance\n\n> " + STM["methods-explained-variance"])
code('''
printed = np.array([[54.6, 60.4], [56.6, 62.3], [57.6, 63.1], [58.9, 64.6]])
KS = (4, 5, 6, 7)
def explained(records, s, detail=False):
    """Mean explained variance (%), classes x (SC, SD), under (a) the clustering of each recording and (b) backfitting."""
    out, per = {k: np.zeros((4, 2)) for k in ("a: clustering", "b: grand mean maps", "b: condition maps", "b: own maps")}, {}
    done = ms.cluster_all(records, "filter_first", "61", s, KS)
    for i, k in enumerate(KS):
        each = np.array([c[1].sum() for c in done[k]]).reshape(71, 2)
        out["a: clustering"][i] = 100 * each[use].mean(0)
        per[k] = each
        g = ms.group_maps(done[k], s)
        for name, m in (("b: grand mean maps", "grand"), ("b: condition maps", "condition"), ("b: own maps", "own")):
            e = ms.parameters(records, "filter_first", "61", g, m)["explained"]
            out[name][i] = 100 * e.sum(2)[use].mean(0)
            if m == "grand":
                per["classes", k] = 100 * e[use].mean(0)
    return out, per

def judge(v):
    near = bool((np.abs(v - printed) <= 0.1 * printed).all())
    rise = v[3] - v[0]
    small = bool(rise[0] <= 4.73 and rise[1] <= 4.62)
    return near, small, "reproduced" if near and small else "partially_reproduced" if near or small else "not_reproduced"

ev_seed, best = seed("methods-explained-variance"), []
for n, k in enumerate((0, 1000, 2000, 3000, 4000)):
    out, per = explained(resolved, ev_seed + k)
    if n == 0:
        first = per
        for name, v in out.items():
            print(f"{name}: SC", v[:, 0].round(1), "SD", v[:, 1].round(1), "for 4 to 7 classes; rise 4 to 7", (v[3] - v[0]).round(1), "; all eight within 10%, rise within bound, outcome:", judge(v))
        print("paper: SC", printed[:, 0], "SD", printed[:, 1], "; rise", (printed[3] - printed[0]).round(1))
    else:
        print(f"seed + {k}:", {name: judge(v)[2] for name, v in out.items()}, "clustering 4 classes", out["a: clustering"][0].round(1), "grand mean maps 4 classes", out["b: grand mean maps"][0].round(1))
print("\\nPaired t-tests of the individual clustering, 4 against more classes:", {f"{c} 4 against {k}": f"t {stats.ttest_rel(first[k][use, j], first[4][use, j]).statistic:.1f}" for j, c in enumerate(ms.CONDITIONS) for k in KS[1:]})
for k in KS:
    print(f"explained variance per class, {k} grand mean maps (%): SC", first["classes", k][0].round(1), "SD", first["classes", k][1].round(1))
out, _ = explained(stored, ev_seed)
print("\\nVariant, electrode names as stored:")
for name, v in out.items():
    print(f"  {name}: SC", v[:, 0].round(1), "SD", v[:, 1].round(1), judge(v))
''', "claim:methods-explained-variance")
md(R["methods-explained-variance"])

md("## Spectra\n\nThe cleaned data filtered from 0.2 to 45 Hz (File S1), with the component removal, interpolation and kept windows of the main cleaning. Welch spectra with an 8192-point FFT and power in dB, as the dataset's script `code/FIGURE4and5.m` has them.")
md("### figs1-theta-cz-increase\n\n> " + STM["figs1-theta-cz-increase"])
code('''
freq = np.arange(740) * ms.FS / ms.NFFT
theta, upto40 = slice(66, 132), (freq >= 2) & (freq <= 40)          # bins 67 to 132 of the dataset's script
def spectra(reading):
    return np.array([o["readings"][reading]["db"] for o in resolved]).reshape(71, 2, 61, 740)
cz = list(positions.index).index("Cz")
dbs = {r: spectra(r) for r in ("filter_first", "ica_first", "likely")}
for r, db in dbs.items():
    for p in ("65", "71"):
        m = db[include[p]][:, :, cz].mean(0)
        gap = m[1] - m[0]
        q = ms.paired(db[include[p]][:, 0, cz, theta].mean(1), db[include[p]][:, 1, cz, theta].mean(1))
        print(f"{r}, {p} participants: SD minus SC at Cz, 4 to 8 Hz, {gap[theta].min():.2f} to {gap[theta].max():.2f} dB, above 0 at every frequency: {bool((gap[theta] > 0).all())}; "
              f"2 to 40 Hz above 0 at {100 * (gap[upto40] > 0).mean():.0f}% of frequencies (lowest {gap[upto40].min():.2f} dB); theta SC {q['SC']:.2f}, SD {q['SD']:.2f} dB, t = {q['t']:.2f}, p = {q['p']:.3g}")
q = ms.paired(*[dbs["filter_first"][use & sure][:, c, cz, theta].mean(1) for c in (0, 1)])
print(f"only participants whose names needed no correction: t = {q['t']:.2f}, p = {q['p']:.3g}, n = {q['n']}")
m = dbs["filter_first"][use][:, :, cz]
fig, ax = plt.subplots(figsize=(6, 3.6))
for c, (name, colour) in enumerate((("sleep control", "#257de0"), ("sleep deprivation", "#f47230"))):
    mean, sem = m[:, c].mean(0), m[:, c].std(0, ddof=1) / np.sqrt(use.sum())
    ax.fill_between(freq[upto40], (mean - sem)[upto40], (mean + sem)[upto40], color=colour, alpha=0.2, lw=0)
    ax.plot(freq[upto40], mean[upto40], color=colour, lw=2, label=name)
ax.set(xlabel="Frequency (Hz)", ylabel="Power at Cz (dB)", title="Mean and standard error over 65 participants"); ax.legend(frameon=False); ax.grid(alpha=0.2)
ax.spines[["top", "right"]].set_visible(False); plt.show()
print("Plotted means from", m.mean(0)[:, upto40].min().round(1), "to", m.mean(0)[:, upto40].max().round(1), "dB")
''', "claim:figs1-theta-cz-increase")
md(R["figs1-theta-cz-increase"])
md("### figs2-theta-increase\n\n> " + STM["figs2-theta-increase"])
code('''
for r, db in dbs.items():
    for p in ("65", "71"):
        x = db[include[p]][..., theta].mean(-1)                      # participants x condition x electrode
        a = ms.paired(x[:, 0].mean(1), x[:, 1].mean(1))
        b = ms.paired(x[:, 0].mean(0), x[:, 1].mean(0))
        print(f"{r}, {p} participants: (a) over participants SC {a['SC']:.2f}, SD {a['SD']:.2f} dB, t = {a['t']:.2f}, p = {a['p']:.3g}, n = {a['n']}; (b) over electrodes t = {b['t']:.2f}, p = {b['p']:.3g}, n = {b['n']} [paper t = -26.23]")
''', "claim:figs2-theta-increase")
md(R["figs2-theta-increase"])
code('print(f"total time {(time.time() - started) / 60:.1f} min")')
md(SUMMARY)

import nbformat
nb = nbformat.v4.new_notebook(metadata={"kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"}})
for i, (t, src, tags) in enumerate(cells):
    c = nbformat.v4.new_markdown_cell(src) if t == "markdown" else nbformat.v4.new_code_cell(src)
    c["id"] = "%08x" % zlib.crc32(f"{i}".encode())
    if tags: c.metadata["tags"] = tags
    nb.cells.append(c)
nbformat.write(nb, OUT)
open("asscript.py", "w").write("\n".join(f"print('\\n#### {t}')\n{s}" for k, s, t in cells if k == "code"))
EOF
cat > text.py <<'E'
import collections
HEADER=SANITY=FINDINGS=MSINTRO=CLAIMFN=NAMEEFFECT=SUMMARY="tbd"
R=collections.defaultdict(lambda:"tbd")
E
R=~/work/encore-registry/encore-registry; python build.py $R/entries/bai-2025/reproduce_bai_2025.ipynb $R/claims/bai-2025.yaml && cat > dev.py <<'E'
import sys,pickle; sys.path.insert(0,sys.argv[1])
import matplotlib; matplotlib.use("agg")
import sleepms as ms
def fake(files,positions,subjects):
    out,st=pickle.load(open("proc.pkl","rb")); q={(o["subject"],o["condition"]):o for o in st}
    return out,[q.get((o["subject"],o["condition"]),o) for o in out]
ms.clean_all=fake
import matplotlib.pyplot as plt; n=[0]
def sh(): n[0]+=1; plt.savefig(f"fig{n[0]}.png",dpi=70); plt.close()
plt.show=sh
if __name__=="__main__": exec(compile(open("asscript.py").read(),"nb","exec"))
E
date -u; v/bin/python dev.py $R/entries/bai-2025 > dev.log 2>&1; date -u; wc dev.log; head -c 28000 dev.log
```

```
Tue Dec 29 15:42:52 UTC 2026
Tue Dec 29 15:42:53 UTC 2026
  8  30 393 dev.log
Traceback (most recent call last):
  File "/tmp/claude-1001/w/dev.py", line 11, in <module>
    if __name__=="__main__": exec(compile(open("asscript.py").read(),"nb","exec"))
                                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "nb", line 27
    print('\n#### ['sanity']')
          ^^^^^^^^^^^^^^^^
SyntaxError: invalid syntax. Perhaps you forgot a comma?
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; R=~/work/encore-registry/encore-registry; sed -i "s/print('\\\\\\\\n#### {t}')/print('#### ', {t!r})/" build.py; tail -1 build.py; python build.py $R/entries/bai-2025/reproduce_bai_2025.ipynb $R/claims/bai-2025.yaml; v/bin/python dev.py $R/entries/bai-2025 > dev.log 2>&1; date -u; wc dev.log; head -c 29000 dev.log
```

```
open("asscript.py", "w").write("\n".join(f"print('#### ', {t!r})\n{s}" for k, s, t in cells if k == "code"))
Tue Dec 29 15:49:51 UTC 2026
  218  2273 16260 dev.log
####  []
ds004902 snapshot 1.0.8: 1231 files; participants.tsv id a9e553b41812fcf76041ca50426ec3274f9a02b3
cleaned 142 eyes-open recordings in 0.0 min
####  ['sanity']
Participants: 71 ; sex: {'M': 37, 'F': 34} ; session order: {'NS->SD': 41, 'SD->NS': 30}
                     count    mean    std     min     max
Age                   71.0   20.00   1.44   17.00   23.00
PSQI_GlobalScore      66.0    5.05   2.45    0.00   12.00
SleepDiary_item3_NS   53.0    7.51   1.42    3.00    9.00
KSS_NS                33.0    4.67   1.53    2.00    8.00
KSS_SD                33.0    6.70   1.81    3.00    9.00
SSS_NS                38.0    2.68   1.16    1.00    5.00
SSS_SD                37.0    4.22   1.40    1.00    7.00
PANAS_P_NS            71.0   27.96   6.83   10.00   41.00
PANAS_P_SD            68.0   30.21  11.02   10.00   65.00
PANAS_N_NS            71.0   16.73   5.99   10.00   42.00
PANAS_N_SD            68.0   30.06  13.26   10.00   67.00
[... 202 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; R=~/work/encore-registry/encore-registry; cat > patch.py <<'E'
s=open("dev.py").read()
s=s.replace("n=[0]","FIG=[0]").replace("n[0]","FIG[0]")
s=s.replace("ms.clean_all=fake\n",'''ms.clean_all=fake
import os,hashlib
real=ms.cluster_all
def cached(records,reading,montage,seed,ks=(4,)):
    st=records[52]["info"]["used_order"]
    out={}
    for k in ks:
        f=f"c_{st}_{reading}_{montage}_{seed}_{k}.pkl"
        if not os.path.exists(f): pickle.dump(real(records,reading,montage,seed,(k,))[k],open(f,"wb"))
        out[k]=pickle.load(open(f,"rb"))
    return out
ms.cluster_all=cached
''')
open("dev.py","w").write(s)
E
python patch.py; date -u; v/bin/python dev.py $R/entries/bai-2025 > dev.log 2>&1; date -u; L=$(grep -n "between the SC and SD maps" dev.log|cut -d: -f1); tail -n +$L dev.log | head -c 29500
```

```
Tue Dec 29 15:50:02 UTC 2026
Tue Dec 29 16:07:28 UTC 2026
|r| between the SC and SD maps of a class: corrected [0.9  0.73 0.99 0.81] ; names as stored [0.9  0.73 0.99 0.81]
####  []
Largest absolute map value drawn (unit-norm maps, colours end at 0.3): 0.28
####  []
Main reading (names corrected, filter before ICA, 61 electrodes, grand mean maps, 65 participants): mean SC, mean SD, t (SC minus SD), p
         parameter cls      SC      SD       t      p  p_BH_in_parameter  p_BH_12_tests
mean duration (ms)   A 61.8004 62.3584 -0.6395 0.5248             0.6997         0.5725
mean duration (ms)   B 60.0447 59.8395  0.2961 0.7681             0.7681         0.7681
mean duration (ms)   C 69.5621 75.9952 -2.4203 0.0184             0.0367         0.0551
mean duration (ms)   D 58.0540 60.5374 -2.7879 0.0070             0.0279         0.0279
occurrence (per s)   A  3.9111  3.7207  1.9253 0.0586             0.1173         0.1351
occurrence (per s)   B  3.9581  3.6659  4.4021 0.0000             0.0002         0.0005
occurrence (per s)   C  4.2472  4.1742  1.0564 0.2948             0.3930         0.4421
occurrence (per s)   D  3.8453  3.7666  0.8497 0.3986             0.3986         0.5104
      coverage (%)   A 24.2657 23.3755  1.2465 0.2171             0.2895         0.3722
      coverage (%)   B 23.7263 21.9486  4.0653 0.0001             0.0005         0.0008
      coverage (%)   C 29.5341 31.6554 -1.8596 0.0675             0.1351         0.1351
      coverage (%)   D 22.4739 23.0206 -0.8023 0.4254             0.4254         0.5104
[... 247 more lines not kept]
```

**Message**

This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.


Summary:
## 1. Primary Request and Intent

The user (one message) made me the **author** of a reproduction attempt in the registry checked out at ` (branch `attempt/bai-2025`). Target: Bai et al. 2025, doi:10.3390/brainsci15040423, on OPENNEURO:ds004902 snapshot **1.0.8** (DOI 10.18112/openneuro.ds004902.v1.0.8). Follow `docs/protocol.md` (version `pilot-20`) exactly; do Author steps 1 to 5, then `python tools/entry.py handover entries/bai-2025` (step 6). Do not verify my own work. Lock/check/run with `python tools/entry.py lock|all entries/bai-2025`. **Do not commit or push** (the workflow commits).

Constraints, verbatim or near verbatim (keep applying):
- "do not read docs/pilot-notes.md or other attempts" (fouke-2025 entry/claims/attempt is the allowed format example, already read).
- "The claims file decides what is tested: do not change a claim's statement, expected values or criterion. Take a method detail it lacks from the paper, citing the passage (protocol, "Author", step 1.6)."
- "Do not download files to disk, and do not read the bucket's unversioned keys, which hold the latest snapshot." Read files anonymously at urls[0] into memory. "Use a pinned published version of each dataset and record in the notebook header why you chose it."
- Provenance: kind agent; accountable name "CatalystNeuro"; harness "Claude Code"; model "claude-opus-5-6"; protocol: version in docs/protocol.md (`pilot-20`); runner platform "GitHub Actions", url "https://github.com/encorescience/encore-registry/actions/runs/52543547815". Date 2026-12-29.
- "Write prose plainly: no em dashes, never the word "rather", no bold except the "**Result: ...**" openers the protocol requires. YAML plain scalars must not contain ": " (colon space)."
- Ambiguities: make a reasonable choice and record it; never choose a claim's method silently; where the paper leaves it open, run every reading, adopt the best-supported choice as a stated assumption (`assumed: true`) or block; record the question for the paper's authors (`methods_unavailable` finding). "Ask a reader only when you believe the claims file misreads the paper."
- "Run every command in the foreground and wait for it to finish: the run ends when you stop". Time long commands on a subset first.
- **Time:** run started 14:47 UTC, stopped at **19:47 UTC**; at **19:02 UTC stop analysing and finish** (record untested claims as blocked `too_large`, write the record, run the checks). Check `date -u` between steps. Last clock seen: 15:49:51 UTC.
- Final message = report with: (1) outcome per claim in a table; (2) what was found about the dataset, assumptions and questions for the paper's authors, questions asked of a reader; (3) every point where the protocol was unclear, wrong or missing something, numbered, each with what I did; (4) runtime and anything that failed. Be concise.

System-level rules that apply: a mid-conversation system note asks to make slow commands finish sooner, run independent parts in parallel, scripts about a minute unless longer needed for reliability, still run every check; no overloading the machine; ask before deleting things I did not create. Work in the sandbox; temp files under `$TMPDIR` (=/tmp/claude-1001); do not stage sandbox placeholders; keep private details out of external requests. Use they/them for people. Keep the user updated when there is something to tell. The .set headers hold original recording file names that look like participants' names: **never print or repeat those names** in the notebook, record or report.

## 2. Key Technical Concepts
BIDS/OpenNeuro GraphQL; EEGLAB .set/.fdt; EEG electrode-order diagnosis (correlation of signal correlation with electrode closeness); EEGLAB FIR filters; Picard extended infomax ICA; ICLabel (mne-icalabel, onnxruntime); PREP-like bad channels; MICROSTATELAB (github ThomasKoenigBern/microstates commit af25c6e) k-means, PermutedMeanMaps, peak-fit backfitting, QuantifyMSDynamics; Koenig2002 template; paired t-tests, BH-FDR, Pearson; Welch 8192-point; claim seeds `zlib.crc32(b"bai-2025/<claim>")` plus 1000..4000.

## 3. Files and Code Sections

Created by me (nothing pre-existing in the repo was modified):
- `entries/bai-2025/sleepms.py`: helper module. Contains `snapshot_files, read_tsv, stem, electrode_table, orders (table, cap, end4, twice, blocks), layout_fit, eeglab_fir, zero_phase, spline_matrix, bad_channels, noisy_windows, unmix, iclabel, load_raw, process, first_axis, first_axes (power iteration), kmeans, mean_maps (200 restarts), match, koenig2002, backfit, clean_all, cluster_all, group_maps, parameters, paired, pearson`. Uses `functools.partial`, ProcessPoolExecutor with 4 workers, 1 BLAS thread each.
- `entries/bai-2025/requirements.in` (matplotlib mne mne-icalabel numpy onnxruntime pandas python-picard scipy threadpoolctl), `requirements.lock.txt` (locked, Python 3.13), `entry.yaml` (runtime_minutes 35; `python: "3.13"` added by lock).
- `entries/bai-2025/reproduce_bai_2025.ipynb`: generated by the builder; its markdown texts are still "tbd".
- Still to create: `entries/bai-2025/README.md`, `attempts/bai-2025-01.yaml` (schema_version 3, format as attempts/fouke-2025-01.yaml, schema in schemas/attempt.schema.json).

Working files in `$TMPDIR/w` (/tmp/claude-1001/w):
- `build.py`: notebook builder; run `python build.py $R/entries/bai-2025/reproduce_bai_2025.ipynb $R/claims/bai-2025.yaml` with `R=~/work/encore-registry/encore-registry`; reads markdown texts from `text.py` and also writes `asscript.py`.
- `text.py`: must define HEADER, SANITY, FINDINGS, MSINTRO, CLAIMFN, NAMEEFFECT, SUMMARY and dict `R[claim id]` (each a "**Result: ...**" conclusion). Currently all "tbd".
- `dev.py`: runs asscript.py using `proc.pkl` (saved cleaned results) in place of clean_all: `v/bin/python dev.py $R/entries/bai-2025 > dev.log`.
- `v/` venv (Python 3.12, dev), `proc.pkl` (cleaned recordings from the current helper's `process`), `clus.pkl`, `surv.pkl`, `tb/af25c6e` and `tb/3e142e3` (toolbox source), `onlist.py`.

Notebook structure: setup+clean_all; two `sanity` cells; finding cells `finding-panas-sai`, `finding-electrode-names`, `finding-pvt-rows`, `finding-truncated`, `finding-recording-times`, `finding-headers`; behaviour claims; clustering cell; `claim:fig2a-canonical-topographies`; topomap figure; evaluation cell (48 readings = 3 cleaning x 2 montage x 4 map x 2 participant; 5 seeds; names-as-stored x5; participants needing no correction x5); `finding-names-make-effect`; one cell per microstate/correlation claim via `show()`; `claim:methods-explained-variance`; `claim:figs1-theta-cz-increase`; `claim:figs2-theta-increase`; total time; Summary. Per protocol the Summary heading must be `## Summary`, conclusions begin "**Result: ...**", and README plus summary must carry: "A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method."

## 4. Errors and fixes
- No pandas in system Python: made venv in $TMPDIR/w/v.
- asscript generation quoted tags wrongly (SyntaxError): fixed with `print('#### ', {t!r})`.
- **Current failure:** dev.py `sh()` uses global `n` list, but the notebook code reassigns `n` (int), giving `TypeError: 'int' object is not subscriptable` at the topomap figure. Fix: rename the counter in dev.py (e.g. `_figs=[0]`) . Not a notebook bug.
- k-means eigendecomposition was slow: replaced by warm-started power iteration; checked on 3 recordings x 4 class counts: identical explained variance and maps (agreement 0.99999998 or better), about 2x faster.
- Mean-map averaging not converged with 20 starts: use 200 starts (test with 120 starts showed near-tied top solutions with the same maps).

## 5. Problem Solving: checks run and results

Checks run:
- Backfit compared with a brute-force sample-by-sample version on one recording: identical (pass).
- ICA converged in 142 of 142 for both ICA readings (pass).
- Duplicate recordings: checksums all distinct; GFP trace correlations at most 0.23 (no duplicates).
- Full preprocessing: 18 min for 142 recordings, 19 min with the 15 reruns (4 workers, about 1 GB each). 15 clusterings 6.8 min in dev (expected shorter); estimated whole notebook about 35 to 40 min.
- `entry.py lock` succeeded (Python 3.13). `entry.py check/run/all/handover` NOT yet run. Notebook has not been run end to end; the dev run passed through fig2a and stopped at the figure.
- Paper supplement PDF viewed: Fig. S1 plotted 2 to 40 Hz, Cz; Fig. S2 theta maps with 61 electrodes.

Dataset facts and findings:
- participants.tsv identical in 1.0.3 to 1.0.8; PANAS problem present in all snapshots 1.0.0 to 1.0.8. 1.0.8 is newest; released 2025-04-27; the paper's access date is 5 Feb 2025 (1.0.7 is dated 2025-02-05); 1.0.8 differs from 1.0.7 by sub-01 ses-1 eyes-open fdt and added electrodes.json files; 1.0.7 updated sub-06 ses-1; 1.0.6 updated sub-04 ses-1. The user specified 1.0.8.
- PANAS_P_SD = SAI_NS and PANAS_N_SD = SAI_SD in 31 rows (sub-39 to sub-69), 4 rows exceed the scale maximum 50 (critical).
- Electrode names: channels.tsv is one file for all, wrong order for 29 recordings (the .set is right in 16 of them). In 15 recordings (12 SC, 3 SD; 14 participants) the .set names do not fit the signals: end4 (sub-14 SC, 19 SC, 19 SD, 30 SC, 32 SC, 33 SC, 35 SC, 36 SC), cap (29 SD, 50 SC), table (40 SC, 67 SC), twice (31 SD), blocks (70 SC, 71 SC, where the CPz row does not follow neighbours and is interpolated). Fits rise from about 0 to 0.14 to 0.62 to 0.86; others median 0.81, lowest sub-47 SC 0.45 (just a poor recording), sub-42 SC 0.55 (critical).
- With names as stored, the paper's pattern appears (earlier exploratory run, seed 1, grand mean, 65: durB 2.46, durC -3.77, occC -2.77, occA 1.62, occB 1.65, covA 2.44, covB 2.95, covC -4.35; explained variance 50.5/59.0% against the paper's 54.6/60.4%); with names corrected it mostly disappears (explained variance about 60.4/61.1%) and results are strongly seed dependent (e.g. dur B t from -2.06 to 1.2, occ B significant in 4 of 5 seeds). State as "consistent with", not proof that the paper's result came from this. Decision: main reading uses corrected names (trust the data); names as stored is a variant, plus the variant of participants needing no correction.
- PVT: table median/SD equal the row's own trial file (lapses left out) in 49 of 67; 18 do not; 14 of these equal the file of another participant or session (rows of sub-01 to sub-13 shifted; sub-23 SC and SD swapped); which is right is unknown. The table's medians exclude lapses, not stated in the paper. Only 30 PVT pairs (paper 38).
- Truncated .fdt: sub-01 SD (227.9 s), sub-28 SD (241.1 s), sub-44 SD (236.9 s, 5000 Hz), header and sidecar say 300 s.
- Three files at 5000 Hz (sub-39, 43, 44 SD; sidecars say 5000).
- Recording times: 31 participants recorded in the afternoon or later in both sessions (all with KSS) vs paper 9:00 to 10:00.
- sub-01 SC and sub-06 SC already high-pass filtered, unlike the rest.
- .set headers keep original recording file names (12 of 12 read) that look like participants' names (privacy; do not repeat them).
- No cleaned data, exclusion list, or SD diary column in the dataset; its code/FIGURE4and5.m uses 66 participants, 8192-point FFT, channel 13 = Cz.

Behaviour results: table1 all five hold (reproduced). KSS 4.67/6.70, t=-5.72, p=2.4e-6, n=33 (reproduced). RT 317.8/359.0 pairs, 318.2/355.8 all, t=-7.31, n=30; trial files t=-6.26, -6.22, -6.96, n=29 (reproduced). SD of RT 57.9/80.3, t=-4.72, p=5.6e-5 (reproduced; check SD pair mean 80.33 within 7.855 yes). Lapses 2.47/2.43, t=0.04, p=0.967 (reproduced; 500 ms in both: t=-3.88). PANAS-PA without SAI rows: SC 27.96 all/27.54 pairs, SD 23.19, t=2.49, p=0.0176, BH 0.0176/0.0211, n=37 (reproduced). PANAS-NA: 17.05/19.59, t=-2.97, p=0.0053, n=37 (not_reproduced on valid half; missing 31 scores would need mean 13.09 to give the paper's 16.63). methods-data-quality-equal: blocked `data_missing` (own cleaning retained 281.7/285.3 s, interpolated 1.03/0.75, vs paper 225/231 and 2.38/2.44).
fig2a main (corrected, seed 0): SC best classes ACCD, SD CBCD: not_reproduced; not_reproduced under all five seeds and all stored-name seeds, partially only for ica_first/61.
Six left out (P2 b): sub-47, 53, 03, 02, 44, 63.

Main reading chosen before outcomes: filter before ICA, 61 electrodes (FCz not put back; Fig. S2 and dataset code have 61), ICLabel eye or muscle >= 0.9 (EEGLAB default), grand mean maps, 65 participants, no FDR correction (P1 a), claim seed of fig2a for all dependants, explained variance with its own seed.

## 6. All user messages
- The single task message (all of section 1). Accompanying system reminders gave git status and attribution lines; no other user messages. (Mid-conversation notes about slow commands and keeping the user updated were system messages.)

## 7. Pending Tasks
1. Fix dev.py counter; finish the dev run; inspect remaining outputs (microstate claims, names-make-effect, correlations, explained variance, spectra) and figures.
2. Write `text.py`: HEADER (paper, dataset, version and why 1.0.8, text the claims came from, file ids, seeds, table of tested/blocked claims, assumptions, inputs), checks, findings, conclusions per claim with numbers from outputs, SUMMARY with outcome table, differences, dataset findings, the required failure sentence. No em dashes, no "rather", no bold except Result openers.
3. Rebuild the notebook; `python tools/entry.py all entries/bai-2025` (foreground, about 40 min; must be under 60); read `executed/bai-2025/`, confirm conclusions match numbers; adjust.
4. Write `entries/bai-2025/README.md`; update runtime_minutes.
5. Write `attempts/bai-2025-01.yaml`: datasets (archive openneuro, id ds004902, version 1.0.8, doi, relation primary), one outcome per claim (27 or so, all ids in claims file) with notes, measured, deviations citing passages, `assumed: true`, `seed_sensitive: true` where the five seeds differ, blocked_by; inputs (Koenig2002 template and toolbox at commit af25c6e; ICLabel network via mne-icalabel); findings with kind, about, severity, notebook, output (critical/major need cells), versions, plus `methods_unavailable` questions to the paper's authors (excluded six, cleaning, clustering settings, maps used for backfitting, template, FDR family, pairs behind t=-26.23, electrode order used, PANAS SD scores, lapses left out of median) and any paper_inconsistency.
6. Re-run check; `python tools/entry.py handover entries/bai-2025`.
7. Final report as specified.
No reader question is planned so far (no `questions/bai-2025.yaml` needed unless a misreading is found).

## 8. Current Work
The dev run of the notebook code (`dev.py`, using saved cleaned data) had just printed correct outputs up to the fig2a cell and then crashed in dev.py's `sh()` figure helper because the notebook code overwrites the global `n`. I was about to fix that and continue to the remaining sections.

## 9. Optional Next Step
In `$TMPDIR/w/dev.py`, rename the figure counter (`n` to a private name), rerun `v/bin/python dev.py $R/entries/bai-2025 > dev.log 2>&1` (about 7 min clustering plus explained variance about 7 min), and read the rest of `dev.log`; then write `text.py`, per the user's instruction "Do steps 1 to 5 of the Author section of the protocol, then run `python tools/entry.py handover entries/<name>` (step 6)."

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/675d0198-aace-4c71-8035-90ade8765051.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.

**Agent**

The clustering and correlation cells now run. One printed line looks wrong: the map correlations are identical for corrected and stored names. I'll check that and read the rest of the output.

**Agent calls Bash**

```bash
cd $TMPDIR/w; date -u; L=$(grep -n "seed + 3000: {'a: clus" dev.log|cut -d: -f1); tail -n +$L dev.log; ls -la *.pkl *.png | head -60; grep -n "between the SC and SD maps" -B25 build.py; cat dev.py
```

```
Tue Dec 29 16:08:36 UTC 2026
seed + 3000: {'a: clustering': 'not_reproduced', 'b: grand mean maps': 'not_reproduced', 'b: condition maps': 'not_reproduced', 'b: own maps': 'not_reproduced'} clustering 4 classes [66.3 67.2] grand mean maps 4 classes [61.3 61.1]
seed + 4000: {'a: clustering': 'not_reproduced', 'b: grand mean maps': 'not_reproduced', 'b: condition maps': 'not_reproduced', 'b: own maps': 'not_reproduced'} clustering 4 classes [66.3 67.2] grand mean maps 4 classes [61.2 61.1]

Paired t-tests of the individual clustering, 4 against more classes: {'SC 4 against 5': 't 35.6', 'SC 4 against 6': 't 39.7', 'SC 4 against 7': 't 44.0', 'SD 4 against 5': 't 24.6', 'SD 4 against 6': 't 29.7', 'SD 4 against 7': 't 31.4'}
explained variance per class, 4 grand mean maps (%): SC [22.6 18.7 10.5  9.6] SD [23.  20.1  9.1  9. ]
explained variance per class, 5 grand mean maps (%): SC [15.5  6.1 10.3  9.1 23.1] SD [16.7  5.5  8.9  8.6 24.1]
explained variance per class, 6 grand mean maps (%): SC [11.3 10.9  5.1 20.8 10.7  6.5] SD [12.  11.2  4.7 21.1 10.3  5.6]
explained variance per class, 7 grand mean maps (%): SC [10.6  8.2  4.5  5.9 20.7  9.7  7. ] SD [10.5  8.9  4.   5.5 22.6  8.3  6.2]

Variant, electrode names as stored:
  a: clustering: SC [66.3 68.8 70.5 71.8] SD [67.2 69.7 71.3 72.7] (False, False, 'not_reproduced')
  b: grand mean maps: SC [51.  53.7 55.  56.1] SD [58.7 61.5 62.4 63.5] (True, False, 'partially_reproduced')
  b: condition maps: SC [51.2 53.6 55.  56.2] SD [59.  61.6 62.7 63.8] (True, False, 'partially_reproduced')
  b: own maps: SC [54.5 56.7 58.2 59.3] SD [64.7 67.  68.6 69.9] (True, False, 'partially_reproduced')
####  ['claim:figs1-theta-cz-increase']
filter_first, 65 participants: SD minus SC at Cz, 4 to 8 Hz, 1.23 to 1.68 dB, above 0 at every frequency: True; 2 to 40 Hz above 0 at 100% of frequencies (lowest 0.08 dB); theta SC -1.63, SD -0.13 dB, t = -6.40, p = 2.07e-08
filter_first, 71 participants: SD minus SC at Cz, 4 to 8 Hz, 1.09 to 1.6
[... 99 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; grep -n "tbd\|T\.\|text\." build.py | head -60; cat text.py; sed -n 1,400p docs 2>/dev/null; grep -n "Ambig\|assumed\|seed_sensitive\|Summary\|header" ~/work/encore-registry/encore-registry/docs/protocol.md | cut -c1-300 | head -60
```

```
6:exec(open("text.py").read())
58:print(info.groupby("condition")[["seconds", "retained", "retained_ica_first", "n_bad", "filter_first_removed", "ica_first_removed", "likely_removed", "peaks"]].agg(["mean", "std"]).round(2).T.unstack().to_string())
import collections
HEADER=SANITY=FINDINGS=MSINTRO=CLAIMFN=NAMEEFFECT=SUMMARY="tbd"
R=collections.defaultdict(lambda:"tbd")
231:   why in the notebook's header. If versions differ in content the analysis
333:     Record it as an assumption: a deviation that says what was assumed and
334:     why, and `assumed: true` on the outcome. The notebook still shows the
344:     differ, and what was assumed), and add a `methods_unavailable` finding
422:  set `seed_sensitive: true` on the outcome (step 5).
480:4. **Summary.** A table of all claims and outcomes, how the analysis differs
537:- **`assumed`**: `true` on an outcome that rests on an assumption about a
538:  method the paper leaves open (step 1.6); a deviation says what was assumed
544:- **`seed_sensitive`**: `true` on an outcome that is not the same under all
760:  entry's relation (`local:<id>/<fingerprint>`), the notebook header and the
786:   claims file; units; leakage between training and test data; the statistics; anything assumed and never
798:   assumption an outcome rests on (`assumed`) is stated and reasonable.
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; grep -n "cluster_all" build.py $OLDPWD/entries/bai-2025/sleepms.py; sed -n 205,262p build.py; grep -n "Variant, electrode names as stored" -B12 build.py
```

```
build.py:240:    each = ms.cluster_all(records, reading, montage, s)[4]
build.py:459:    done = ms.cluster_all(records, "filter_first", "61", s, KS)
entries/bai-2025/sleepms.py:529:def cluster_all(records, reading, montage, seed, ks=(4,)) -> dict[int, list]:
beh("table1-lapses-unchanged", "The number of PVT lapses does not differ between sleep deprivation and normal sleep (2.24 against 2.00, p = 0.808), with lapses defined by a longer threshold after deprivation.", '''
r = behaviour.loc["lapses"]
print(f"participants.tsv: pairs SC {r.SC:.2f}, SD {r.SD:.2f}; all valid SC {r.mean_SC_all_valid:.2f}, SD {r.mean_SD_all_valid:.2f} (paper 2.00, 2.24); t = {r.t:.2f} (paper -0.25), p = {r.p:.3f}, n = {r.n:.0f}")
for name, f in {"over 500 ms in SC, over 700 ms in SD": lambda v, c: (v > LAPSE[c]).sum(), "over 500 ms in both": lambda v, c: (v > 500).sum()}.items():
    q = from_trials(f)
    print(f"trial files, {name}: SC {q['SC']:.2f}, SD {q['SD']:.2f}, t = {q['t']:.2f}, p = {q['p']:.3g}, n = {q['n']}")
''')
beh("fig1c-positive-affect-decrease", "Positive affect (PANAS-PA) is lower after sleep deprivation than after normal sleep (21.72 against 27.96).", '''
r = behaviour.loc["PANAS-PA"]
print(f"SAI rows left out: (a) all valid SC {r.mean_SC_all_valid:.2f}, SD {r.mean_SD_all_valid:.2f}; (b) pairs SC {r.SC:.2f}, SD {r.SD:.2f} (paper 27.96, 21.72; tolerances 2.796, 2.172)")
print(f"t = {r.t:.2f} (paper 5.22), p = {r.p:.3g}, BH over 4 tests {r.p_BH_4_tests:.3g}, over 6 {r.p_BH_6_tests:.3g}, n = {r.n:.0f} pairs")
q = ms.paired(table.PANAS_P_NS.to_numpy(float), table.PANAS_P_SD.to_numpy(float))
print(f"file as it is: SC {q['SC']:.2f}, SD {q['SD']:.2f}, t = {q['t']:.2f}, p = {q['p']:.3g}, n = {q['n']}")
lost = int(bad_panas.sum()); print(f"mean the {lost} missing scores need for the paper's 21.72 over 68: {(21.72 * 68 - pa_sd.sum()) / lost:.2f}")
''')
beh("fig1c-negative-affect-unchanged", "Negative affect (PANAS-NA) does not change after sleep deprivation (16.63 against 16.73).", '
[... 56 more lines not kept]
```

**Agent**

Corrected results were computed first, so those are valid. Next I fix the key and rerun, which only recomputes the stored-name clusterings.

**Agent calls Bash**

```bash
cd $TMPDIR/w; R=~/work/encore-registry/encore-registry; cat > patch.py <<'E'
s=open("dev.py").read()
s=s.replace('st=records[52]["info"]["used_order"]','''st="table" if any(r["info"]["used_order"]!=r["info"].get("stored_order","table") for r in records) else "stored"''')
open("dev.py","w").write(s)
E
grep -n "used_order\|stored *=" build.py $R/entries/bai-2025/sleepms.py | head -30
```

```
build.py:33:resolved, stored = ms.clean_all(files, positions, subjects)
build.py:88:fit = info[["subject", "condition", "stored_order", "used_order", "fit_table", "fit_cap", "fit_end4", "fit_twice", "fit_blocks"]].copy()
build.py:90:changed = fit[fit.used_order != fit.stored_order]
build.py:91:rest = fit[fit.used_order == fit.stored_order]
build.py:98:wrong_tsv = fit[fit.used_order != "table"]
build.py:99:print("Recordings for which channels.tsv has the wrong order:", len(wrong_tsv), "; of these the .set file is right in", int((wrong_tsv.used_order == wrong_tsv.stored_order).sum()))
build.py:254:per = info.assign(lost=1 - info.retained / info.seconds, interpolated=info.n_bad / 61, fit=[r["fit_" + r.used_order] for _, r in info.iterrows()])
build.py:350:as_stored = [evaluate(parameters[("filter_first", "61", "stored", k), "grand"], use) for k in range(5)]
entries/bai-2025/sleepms.py:284:    stored = raw.pop("names")
entries/bai-2025/sleepms.py:286:    raw["stored_order"] = "table" if stored == table else "cap"
entries/bai-2025/sleepms.py:289:    raw["used_order"] = best if changed else raw["stored_order"]
entries/bai-2025/sleepms.py:292:    names = orders(table)[raw["used_order"]]
entries/bai-2025/sleepms.py:299:    if raw["used_order"] == "blocks":
entries/bai-2025/sleepms.py:518:                 if o["info"]["used_order"] != o["info"]["stored_order"]]
entries/bai-2025/sleepms.py:520:    stored = [redone.get((o["subject"], o["condition"]), o) for o in resolved]
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; R=~/work/encore-registry/encore-registry; python patch.py; time v/bin/python dev.py $R/entries/bai-2025 > dev2.log 2>&1; ls c_stored*; diff dev.log dev2.log | grep '^>' ; tail -1 dev2.log; date -u
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; L=$(grep -n "between the SC and SD maps" dev2.log|cut -d: -f1); head -$((L)) dev2.log | cut -c1-420
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/fig1.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/fig2.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "claims/bai-2025.yaml"
}
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; sed -n 215,560p docs/protocol.md
```

```
real	6m50.715s
user	20m26.500s
sys	0m4.219s
c_stored_filter_first_61_2083711013_4.pkl
c_stored_filter_first_61_2083711013_5.pkl
c_stored_filter_first_61_2083711013_6.pkl
c_stored_filter_first_61_2083711013_7.pkl
c_stored_filter_first_61_452915961_4.pkl
c_stored_filter_first_61_452916961_4.pkl
c_stored_filter_first_61_452917961_4.pkl
c_stored_filter_first_61_452918961_4.pkl
c_stored_filter_first_61_452919961_4.pkl
> 15 clusterings of 142 recordings in 2.6 min
> ('filter_first', '61', 'stored', 0) best template class of maps A, B, C, D: SC ACCD , SD CBCD , grand mean ABCD -> not_reproduced | own-class |r| SC [0.93 0.67 0.91 0.88] SD [0.79 0.94 0.91 0.97]
> ('filter_first', '61', 'stored', 1) best template class of maps A, B, C, D: SC ABCC , SD CBCD , grand mean ABCD -> not_reproduced | own-class |r| SC [0.93 0.87 0.85 0.76] SD [0.77 0.92 0.91 0.98]
> ('filter_first', '61', 'stored', 2) best template class of maps A, B, C, D: SC ABCC , SD CBCD , grand mean ABCD -> not_reproduced | own-class |r| SC [0.95 0.89 0.82 0.78] SD [0.77 0.92 0.9  0.98]
> ('filter_first', '61', 'stored', 3) best template class of maps A, B, C, D: SC ABCC , SD CBCD , grand mean ABCD -> not_reproduced | own-class |r| SC [0.93 0.89 0.82 0.75] SD [0.77 0.92 0.91 0.97]
> ('filter_first', '61', 'stored', 4) best template class of maps A, B, C, D: SC ACCD , SD CBCD , grand mean ACCD -> not_reproduced | own-class |r| SC [0.92 0.71 0.91 0.88] SD [0.6  0.87 0.9  0.95]
> |r| between the SC and SD maps of a class: corrected [0.9  0.73 0.99 0.81] ; names as stored [0.88 0.75 0.99 0.78]
>   seed 0: names corrected [61.2 61.2] ; names as stored [51.  58.6]
[... 38 more lines not kept]
```

```
####  []
ds004902 snapshot 1.0.8: 1231 files; participants.tsv id a9e553b41812fcf76041ca50426ec3274f9a02b3
cleaned 142 eyes-open recordings in 0.0 min
####  ['sanity']
Participants: 71 ; sex: {'M': 37, 'F': 34} ; session order: {'NS->SD': 41, 'SD->NS': 30}
                     count    mean    std     min     max
Age                   71.0   20.00   1.44   17.00   23.00
PSQI_GlobalScore      66.0    5.05   2.45    0.00   12.00
SleepDiary_item3_NS   53.0    7.51   1.42    3.00    9.00
KSS_NS                33.0    4.67   1.53    2.00    8.00
KSS_SD                33.0    6.70   1.81    3.00    9.00
SSS_NS                38.0    2.68   1.16    1.00    5.00
SSS_SD                37.0    4.22   1.40    1.00    7.00
PANAS_P_NS            71.0   27.96   6.83   10.00   41.00
PANAS_P_SD            68.0   30.21  11.02   10.00   65.00
PANAS_N_NS            71.0   16.73   5.99   10.00   42.00
PANAS_N_SD            68.0   30.06  13.26   10.00   67.00
SAI_NS                31.0   38.58   8.07   24.00   65.00
SAI_SD                31.0   42.55   7.20   29.00   67.00
PVT_item1_NS          31.0    2.39   2.46    0.00    8.00
[... 189 more lines not kept]
```

Result: no output.

Result: no output.

```
1	# Claims for Bai et al. (2025), "Altering Temporal Dynamics of Sleepiness and Mood During Sleep
2	# Deprivation: Evidence from Resting-State EEG Microstates", Brain Sciences,
3	# doi:10.3390/brainsci15040423. Tested on OpenNeuro ds004902.
4	#
5	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-29,
6	# protocol as stated in docs/protocol.md.
7	#
8	# Text read: the published version, full text from PubMed Central (PMC12025901, JATS XML flattened),
9	# with the Methods, Table 1 and the legends of Figs. 1 to 4, and the supplement (File S1, a PDF of two
10	# pages with Figs. S1 and S2). No PDF of the main paper was supplied, so the images of Figs. 1 to 4
11	# were not seen; the bar heights of Fig. 2 (means of the microstate parameters) are not in the text and
12	# are not recorded here. The reference list is missing from the extracted text. The paper says a SET
13	# file with the grand mean maps is also supplementary material; it was not supplied and not seen.
14	# Methods 2.2 sends the reader to "the original study" (reference 33) for details of the procedure; it
15	# was not supplied and not read.
16	# The two quotes from the supplement are not in the main text file. They were checked with
17	# tools/claims_check.py against the reader's own copy of those two sentences from the PDF, so a second
18	# reader should compare them with the PDF.
19	#
20	# Code: the paper links no analysis code of its own. It links its toolbox, MICROSTATELAB, through the
[... 696 more lines not kept]
```

```
### 1. Establish what can be tested

Do this before any analysis.

1. List the dataset's files and read its metadata from the archive. Open a
   file and list everything it holds, including every column of every table.
2. Work out which of the subjects, sessions, conditions and measured
   variables that the claims file describes are in the dataset. A dataset
   that names a paper may hold only part of its data. Check for recordings
   deposited more than once (identical traces, frame counts or annotations),
   report each pair, and count each recording once. Where the analysis treats
   a unit as the same across sessions, show that it is, or state it as an
   assumption and also give results per session.
3. Choose the version to pin. Pin the version the paper cites, as the claims
   file gives it. If it cites none, pin the most recent published version,
   unless an earlier one matches the claims file's description better. Say
   why in the notebook's header. If versions differ in content the analysis
   uses, show the difference. When the version you pin is not the newest
   published one, look for each problem you find in the data in the newest
   version too, and record which versions have it (step 5, `findings`): a
[... 326 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; sed -n 560,775p docs/protocol.md; ls entries/fouke-2025; wc attempts/fouke-2025-01.yaml entries/fouke-2025/README.md
```

```
on the dataset's page. A mismatch between the files and the paper is about
    the data: it is what a user of the dataset needs to know.
  - **the paper** (`about: paper`): the paper, its methods or its published
    code, with nothing wrong in the files. These are on the paper's page.

  The kinds are `metadata_error`, `data_missing`, `identifier_missing`,
  `format_error` (files that break their own format, such as unsorted spike
  times) and `metadata_insufficient` (a variable without a description or a
  needed mapping), which are about the data; `methods_unavailable`,
  `code_mismatch` (published code that disagrees with the paper or the data)
  and `paper_inconsistency` (the paper disagrees with itself), which are
  about the paper; and `selection_undocumented` and `other`, which can be
  either, so give `about` for these two. In an attempt on several datasets,
  give each finding about the data its `datasets` (their folders, as in the
  claims file).

  Give each finding about the data its `severity`: how much it harms someone
  who uses the dataset. Rate what the finding shows, not how much work it
  took to find.

[... 206 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; cat entries/fouke-2025/README.md; cat entries/bai-2025/entry.yaml; cat papers/datasets/bai-2025.yaml; head -150 attempts/fouke-2025-01.yaml; echo ......; grep -n "^findings" -A60 attempts/fouke-2025-01.yaml; tail -60 attempts/fouke-2025-01.yaml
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
[... 342 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; python - <<'E'
import json
s=json.load(open("schemas/attempt.schema.json"))
print(json.dumps(s,indent=1)[:15000])
E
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
[... 533 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -n 1,200p build.py; sed -n 281,560p build.py
```

```
<persisted-output>
Output too large (33.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/675d0198-aace-4c71-8035-90ade8765051/tool-results/buhvm8ml8.txt

Preview (first 2KB):
import sys, os, zlib
OUT = sys.argv[1]
cells = []
def md(t): cells.append(("markdown", t.strip("\n"), []))
def code(t, *tags): cells.append(("code", t.strip("\n"), list(tags)))
exec(open("text.py").read())

md(HEADER)
code('''
import io
import time
import warnings
import zlib

import matplotlib.pyplot as plt
import mne
[... 31 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; grep -n "^md\|^beh\|^def \|R\[" build.py | cut -c1-330; sed -n 288,350p build.py
```

```
4:def md(t): cells.append(("markdown", t.strip("\n"), []))
5:def code(t, *tags): cells.append(("code", t.strip("\n"), list(tags)))
8:md(HEADER)
36:md("## Data check\n\nEach check of the metadata against the values is stated under its output.")
71:md(SANITY)
72:md("### Problems found in the files\n\nEach has a cell of its own.")
102:def trials(subject, condition):
150:md(FINDINGS)
152:md("## Behaviour and questionnaires")
153:md("### table1-participants\n\n> The sample is 71 participants with a mean age of 20.00 years, 47.89% female, with a mean PSQI score of 5.05 (66 participants) and a mean diary rating of the last night's sleep of 7.51 in the sleep control condition (53 participants).")
161:md(R["table1-participants"])
162:md("""### The paired tests of Table 1 and Figure 1
170:behaviour = pd.DataFrame({k: ms.paired(a.to_numpy(float), b.to_numpy(float)) for k, (a, b) in tests.items()}).T
171:behaviour["mean_SC_all_valid"] = [a.mean() for a, b in tests.values()]
172:behaviour["mean_SD_all_valid"] = [b.mean() for a, b in tests.values()]
173:behaviour["p_BH_4_tests"] = np.r_[stats.false_discovery_control(behaviour.p[:4].astype(float)), [np.nan] * 2]
174:behaviour["p_BH_6_tests"] = stats.false_discovery_control(behaviour.p.astype(float))
175:behaviour["paper_t"] = [-5.72, -7.42, 5.22, 0.20, -0.25, -4.27]
178:def beh(cid, title, body, extra=""):
181:    md(R[cid])
[... 95 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -n 350,560p build.py; sed -n 1,75p ~/work/encore-registry/encore-registry/entries/bai-2025/sleepms.py
```

```
as_stored = [evaluate(parameters[("filter_first", "61", "stored", k), "grand"], use) for k in range(5)]
result = results[MAIN, "grand", "65"]

# Without any correction of names: only participants whose two recordings fit the names in the files
sure = np.array([a not in relabelled for a in subjects])
keep = np.repeat(sure, 2)
part = [o for o, k in zip(resolved, keep) if k]
by_seed_sure = []
for k in range(5):
    g = groups["filter_first", "61", "corrected", k]
    gg = ms.group_maps([c for c, q in zip(g["clusters"], keep) if q], g["seed"], template["61"])
    by_seed_sure.append(evaluate(ms.parameters(part, "filter_first", "61", gg, "grand"), use[sure], scores[sure]))

print("Main reading (names corrected, filter before ICA, 61 electrodes, grand mean maps, 65 participants): mean SC, mean SD, t (SC minus SD), p")
rows = []
for kind in KINDS:
    q = [ms.paired(main_par[kind][use, 0, j], main_par[kind][use, 1, j]) for j in range(4)]
    adj = stats.false_discovery_control([x["p"] for x in q])
    rows += [dict(parameter=KINDS[kind], cls=ms.CLASSES[j], SC=x["SC"], SD=x["SD"], t=x["t"], p=x["p"], p_BH_in_parameter=adj[j]) for j, x in enumerate(q)]
tests12 = pd.DataFrame(rows)
[... 255 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; grep -n '"""' -A9 ~/work/encore-registry/encore-registry/entries/bai-2025/sleepms.py | sed -n 75,420p | cut -c1-210; grep -n "Preprocess\|preprocess\|bad channel\|excluded\|original study\|Koenig\|FDR\|9:00\|FCz" ~/work/encore-registry/encore-registry/paper/10.3390-brainsci15040423.txt | cut -c1-900
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -n 62,152p build.py; sed -n 298,301p build.py; grep -n "severity\|versions\|fixed_in\|\"output\"" -A6 ~/work/encore-registry/encore-registry/schemas/attempt.schema.json | tail -50; date -u
```

```
g = [o["info"]["gfp_signature"] for o in resolved]
top = []
for i in range(len(g)):
    for j in range(i):
        n = min(len(g[i]), len(g[j]))
        top.append((np.corrcoef(g[i][:n], g[j][:n])[0, 1], i, j))
top.sort(reverse=True)
print("\\nLargest correlations of the GFP traces of two recordings:", [(round(float(c), 2), *(f"{resolved[k]['subject']} {resolved[k]['condition']}" for k in (i, j))) for c, i, j in top[:4]])
''', "sanity")
md(SANITY)
md("### Problems found in the files\n\nEach has a cell of its own.")
code('''
t = ms.read_tsv(ms.snapshot_files(), "participants.tsv")
same = (t.PANAS_P_SD == t.SAI_NS) & (t.PANAS_N_SD == t.SAI_SD)
print("Rows with an SAI score:", int(t.SAI_NS.notna().sum()), "; of these PANAS_P_SD = SAI_NS and PANAS_N_SD = SAI_SD in", int(same.sum()),
      "(", t.participant_id[same].iloc[0], "to", t.participant_id[same].iloc[-1], ")")
print("Rows without an SAI score where the columns could be compared:", int((t.SAI_NS.isna() & t.PANAS_P_SD.notna()).sum()))
print(t.loc[same, ["participant_id", "PANAS_P_SD", "SAI_NS", "PANAS_N_SD", "SAI_SD"]].head(5).to_string(index=False))
print("PANAS scales run from 10 to 50; PANAS_P_SD or PANAS_N_SD above 50 in", int(((t.PANAS_P_SD > 50) | (t.PANAS_N_SD > 50)).sum()), "rows")
print("Mean PANAS_P_SD: all %.2f, other rows %.2f, paper 21.72" % (t.PANAS_P_SD.mean(), t.PANAS_P_SD[~same].mean()))
[... 127 more lines not kept]
```

**Agent**

Everything the notebook concludes from is now in hand. I'm writing the text and adding one small cell for the scores the dataset lacks. After that comes the full clean run.

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > patch2.py <<'E'
s=open("build.py").read()
new='''code(\'\'\'
t = ms.read_tsv(ms.snapshot_files(), "participants.tsv")
pairs = lambda a, b: int((t[a].notna() & t[b].notna()).sum())
print("Pairs of PVT scores:", pairs("PVT_item2_NS", "PVT_item2_SD"), "(paper 38); values SC", int(t.PVT_item2_NS.notna().sum()), ", SD", int(t.PVT_item2_SD.notna().sum()))
print("Pairs of KSS scores:", pairs("KSS_NS", "KSS_SD"), "(paper 33)")
print("Diary columns:", [c for c in t.columns if "Diary" in c], "; the paper has ratings of 51 participants for SD")
print("Files or columns naming excluded participants, rejected segments or interpolated electrodes:",
      [f for f in files if any(w in f.lower() for w in ("exclu", "reject", "derivatives", "badchan"))] + [c for c in t.columns if any(w in c.lower() for w in ("exclu", "reject", "bad"))])
\'\'\', "finding-missing")
md(FINDINGS)
'''
assert s.count("\nmd(FINDINGS)\n")==1
s=s.replace("\nmd(FINDINGS)\n","\n"+new)
open("build.py","w").write(s)
E
python patch2.py
cat > text.py <<'E'
FAIL = "A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method."
T = [
 ("table1-participants", "reproduced", "71 participants, age 20.00, 47.89% female, PSQI 5.05, diary 7.51"),
 ("fig1a-kss-increase", "reproduced", "4.67 to 6.70, t = -5.72"),
 ("fig1b-rt-increase", "reproduced", "317.8 to 359.0 ms, t = -7.31"),
 ("table1-rt-variability-increase", "reproduced", "57.9 to 80.3 ms, t = -4.72"),
 ("table1-lapses-unchanged", "reproduced", "2.47 and 2.43, p = 0.967"),
 ("fig1c-positive-affect-decrease", "reproduced", "27.96 to 23.19, p = 0.018, on the 37 rows that hold PANAS scores"),
 ("fig1c-negative-affect-unchanged", "not reproduced", "17.05 to 19.59, p = 0.005, on the same 37 rows"),
 ("methods-data-quality-equal", "blocked, data missing", "the cleaned data and the record of the manual cleaning are not in the dataset"),
 ("methods-explained-variance", "not reproduced", "61.4 and 61.2% with four classes, rise to seven 5.3 and 4.9 points"),
 ("fig2a-canonical-topographies", "not reproduced", "two maps share a best template class in each condition"),
 ("fig2b-duration-b-decrease", "not reproduced", "t = 0.30, p = 0.77"),
 ("fig2b-duration-c-increase", "reproduced", "t = -2.42, p = 0.018; depends on the seed"),
 ("fig2c-occurrence-c-increase", "not reproduced", "t = 1.06, p = 0.29"),
 ("fig2c-occurrence-a-decrease", "not reproduced", "t = 1.93, p = 0.059; depends on the seed"),
 ("fig2c-occurrence-b-decrease", "reproduced", "t = 4.40, p < 0.001; depends on the seed"),
 ("occurrence-d-no-increase", "reproduced", "t = 0.85, p = 0.40"),
 ("results-coverage-a-decrease", "not reproduced", "t = 1.25, p = 0.22; depends on the seed"),
 ("results-coverage-b-decrease", "reproduced", "t = 4.07, p < 0.001; depends on the seed"),
 ("results-coverage-c-increase", "not reproduced", "t = -1.86, p = 0.068"),
 ("fig3a-kss-occurrence-b", "not reproduced", "r = -0.07, p = 0.70"),
 ("fig3b-kss-occurrence-c-none", "reproduced", "r = 0.27, p = 0.15"),
 ("fig3c-rt-duration-b", "not reproduced", "r = -0.05, p = 0.78"),
 ("fig3d-rt-duration-c-none", "reproduced", "r = -0.26, p = 0.17; depends on the seed"),
 ("kss-only-occurrence-b", "reproduced", "smallest p of classes A, C and D 0.15"),
 ("mood-change-no-correlation", "reproduced", "smallest p of 24 tests 0.079; depends on the seed"),
 ("fig4a-pa-duration-b-sd", "not reproduced", "r = 0.09, p = 0.61"),
 ("fig4b-pa-duration-b-sc-none", "reproduced", "r = -0.07, p = 0.57"),
 ("results-pa-coverage-b-sd", "not reproduced", "r = 0.18, p = 0.29"),
 ("figs1-theta-cz-increase", "reproduced", "SD above SC by 1.23 to 1.68 dB from 4 to 8 Hz"),
 ("figs2-theta-increase", "reproduced", "t = -6.86 over participants, -33.34 over electrodes"),
]
tested = "\n".join(f"| `{c}` | {'Blocked (data missing)' if o.startswith('blocked') else 'Tested'} |" for c, o, _ in T)
outcomes = "\n".join(f"| `{c}` | {o.capitalize()} | {n} |" for c, o, n in T)

HEADER = f"""
# Reproducing Bai et al. (2025) from OpenNeuro ds004902

**Paper.** Bai, Fan, Xiang and Lei (2025), "Altering Temporal Dynamics of Sleepiness and Mood During Sleep Deprivation: Evidence from Resting-State EEG Microstates", Brain Sciences 15(4):423, [doi:10.3390/brainsci15040423](https://doi.org/10.3390/brainsci15040423).

**Dataset.** [ds004902](https://openneuro.org/datasets/ds004902/versions/1.0.8), snapshot 1.0.8, doi:10.18112/openneuro.ds004902.v1.0.8. The paper cites no version. 1.0.8 is the newest published one. It was released on 27 April 2025; the paper gives 5 February 2025 as its date of access, when 1.0.7 was the newest. Compared outside this notebook, participants.tsv is the same file in 1.0.3 to 1.0.8, and 1.0.8 differs from 1.0.7 in the eyes-open signal file of sub-01, session 1, and in added electrode position files.

**Claims.** From `claims/bai-2025.yaml`, written from the published full text (PubMed Central, PMC12025901) and the supplement (File S1). P0 to P7 below are the shared points at the top of that file.

**Conditions.** SC (sleep control) is session 1 and SD (sleep deprivation) is session 2.

**Seeds.** Every generator is seeded by `zlib.crc32` of the paper key and a claim id. The microstate claims all rest on one clustering, so they share the seed of `fig2a-canonical-topographies`; `methods-explained-variance` has its own. Seed-dependent results are repeated with 1000, 2000, 3000 and 4000 added.

| Claim | Status |
|---|---|
{tested}

`methods-data-quality-equal` needs the authors' cleaned data or their record of rejected segments and electrodes. Neither is in the dataset (cell `finding-missing`). The numbers of the cleaning used here are in the data check; they test this attempt's rule and not the claim.

The electrode names stored with 15 recordings do not belong to their signals (cell `finding-electrode-names`). The main reading corrects them. Every microstate result is also shown with the names as stored, and for only the participants whose names needed no correction.
""".replace("**Paper.**", "Paper:").replace("**Dataset.**", "Dataset:").replace("**Claims.**", "Claims:").replace("**Conditions.**", "Conditions:").replace("**Seeds.**", "Seeds:")

SANITY = """
What was checked, against the outputs above:

- Participants: 71, each with two eyes-open recordings. KSS has the paper's 33 pairs. PVT has 30 pairs, the paper 38.
- Ranges: KSS (2 to 9), SSS, PSQI and age are within their scales. PANAS after deprivation is not: it reaches 65 and 67 on a scale that ends at 50 (`finding-panas-sai`).
- Sampling rate: 500 Hz, except three SD files at 5000 Hz, resampled here to 500 Hz. The paper states 500 Hz for all.
- Amplitude: the median field strength at its peaks is 4.8, consistent with microvolts.
- Repeated recordings: the field strength traces of any two recordings correlate at most 0.23, so none is deposited twice.
- Cleaning: 282 s (SC) and 285 s (SD) are kept, where the paper keeps 225 and 231 s, and 1.03 and 0.75 electrodes are interpolated, where the paper has 2.38 and 2.44. The automatic rules are more lenient than the authors' manual ones. ICA converged for every recording.
"""

FINDINGS = """
- PANAS: in the 31 rows of sub-39 to sub-69, the two PANAS columns for SD repeat the two SAI (state anxiety) columns, and in 4 rows they exceed the scale. These rows are left out wherever a PANAS score after deprivation is needed.
- Electrode names: for 15 recordings (12 SC, 3 SD, 14 participants) the names in the .set file fit the signals no better than chance (0.14 or less), while another order fits at 0.62 to 0.86. The other recordings have a median fit of 0.81. The orders are electrodes shifted by one amplifier block or the order of the other cap file, so the mistake is likely one of export. channels.tsv, one file for all recordings, has the wrong order for 29 recordings. The main reading uses the order that fits.
- PVT: 18 of 67 scores in the table do not match the trial file of their own participant and session, and 14 of these equal the file of another. Either the table or the files are shifted. The data do not say which.
- Three signal files are shorter than their headers and sidecars say (227.9, 241.1 and 236.9 s in place of 300 s). The data that are there are used.
- Recording times: the paper has EEG between 9:00 and 10:00. In the table 31 participants were recorded in the afternoon or later in both sessions, and these are 31 of the 33 with KSS scores.
- Two recordings (sub-01 SC and sub-06 SC) were already high-pass filtered, unlike the rest.
- The .set headers read keep the file name of the original recording.
- Scores and records the paper used that are not here: 8 of 38 PVT pairs, the diary ratings for SD, the list of the six excluded participants, and the record of the manual cleaning.
"""

R = {}
R["table1-participants"] = "**Result: reproduced.** All five values hold: 71 participants, mean age 20.00, 47.89% female, mean PSQI 5.05 and mean diary rating 7.51. The numbers of valid values match for PSQI (66) and the SC diary (53); the SD diary is not in the dataset."
R["fig1a-kss-increase"] = "**Result: reproduced.** KSS rises from 4.67 to 6.70 with t = -5.72 over 33 pairs, the paper's own numbers. It also holds after Benjamini-Hochberg correction."
R["fig1b-rt-increase"] = "**Result: reproduced.** Median RT rises from 317.8 to 359.0 ms (t = -7.31, 30 pairs), within tolerance of 315.54 and 355.26. It also holds with medians taken from the trial files under each participant's own name, with all responses (t = -6.26), without those under 100 ms (-6.22) and without lapses (-6.96). The scores of participants.tsv leave lapses out of the median, which the paper does not say."
R["table1-rt-variability-increase"] = "**Result: reproduced.** The standard deviation of RT rises from 57.9 to 80.3 ms (t = -4.72, 30 pairs), within tolerance of 58.27 and 78.55. These scores leave lapses out; with all responses the values are 98.4 and 208.9 ms (t = -2.22, p = 0.035)."
R["table1-lapses-unchanged"] = "**Result: reproduced.** Lapses do not differ (2.47 and 2.43, t = 0.04, p = 0.967, 30 pairs). The absence depends on the longer threshold after deprivation: with 500 ms in both conditions, lapses rise from 2.55 to 6.97 (t = -3.88, p = 0.00058)."
R["fig1c-positive-affect-decrease"] = "**Result: reproduced.** On the 37 rows that hold PANAS scores for both sessions, positive affect falls (t = 2.49, p = 0.018; 0.018 and 0.021 after correction over four and six tests). The means over all valid values are 27.96 and 23.19, and over the pairs 27.54 and 23.19, within tolerance of 27.96 and 21.72. With the file as it is, the SD mean is 30.21 and there is no fall (p = 0.19), so the paper cannot have used the column as deposited."
R["fig1c-negative-affect-unchanged"] = "**Result: not reproduced.** On the 37 rows that hold PANAS scores for both sessions, negative affect rises from 17.05 to 19.59 (t = -2.97, p = 0.0053). The paper's SD mean of 16.63 over 68 participants would need a mean of 13.09 in the 31 rows whose scores are missing. The paper's result may still hold on its full data, which the dataset does not contain."

MSINTRO = """
## Microstates

Cleaning (P3). The dataset holds no cleaned data, so the steps of Methods 2.4 are rerun from the raw recordings. These are assumptions, automatic rules in place of the paper's manual steps; `sleepms.py` gives each. The readings are

- `filter_first` (main): the ICA is fitted to the 2 to 20 Hz data, and components that ICLabel calls eye or muscle with probability 0.9 or more are removed (EEGLAB's default flag);
- `ica_first`: the ICA is fitted before the 2 to 20 Hz filter, on 1 to 100 Hz data;
- `likely`: as the main one, with every component removed whose most probable class is eye or muscle.

Each is run without FCz (`61`, main) and with the reference FCz put back (`62`). 61 is taken as the main one because Methods 2.4 names 61 electrodes and Figure S2 shows 61.

Clustering (P4) follows MICROSTATELAB's defaults at commit af25c6e, with 20 restarts, all GFP peaks and polarity ignored. The mean maps use 200 starts, as 20 were not enough for a stable best solution. The labels A to D follow the toolbox's Koenig2002 template.

Participants (P2). The paper does not name the six it excluded. The main reading leaves out the six with the most artifact by the cleaning used here; the other keeps all 71.
"""
R["fig2a-canonical-topographies"] = "**Result: not reproduced.** In SC the maps labelled A, B, C and D fit classes A, C, C and D best; in SD they fit C, B, C and D best. So two maps share a best class in each condition, and the labels do not follow without a conflict. The outcome is the same under all five seeds and with the names as stored. One of the six cleaning and montage readings (`ica_first`, 61 electrodes) gives a clean match in SD only, which would be partial. The maps still resemble the classes they are given: the correlations with their own class are 0.66 to 0.94 in SC and 0.81 to 0.97 in SD, and in the main reading the grand mean maps match all four classes one to one. The rule is the registry's; the paper gives no measure for \"highly similar\"."

CLAIMFN = """
### Microstate parameters and the readings

The parameters follow the toolbox (P6). The main reading backfits the grand mean maps to all recordings, which the paper best supports (P5), takes the cleaning and participants above, and uses no FDR correction, as the p-values the paper prints look uncorrected (P1). It was chosen before the results were seen.

For each claim the cell shows the main result; the outcomes under 48 readings (three cleanings, two montages, four choices of maps, two of participants); the five seeds; and two variants, each with five seeds: the electrode names as stored, and only the participants whose names needed no correction, whose maps are combined again from their own recordings. t is for SC minus SD, as the paper prints it.
"""
NAMEEFFECT = """
What the wrong electrode names do. The change of names touches 15 of 142 recordings, 12 of them SC. With the names as stored, 7, 8, 8, 8 and 2 of the paper's eight changes are significant in its direction over the five seeds. The median t values are near the printed ones for class C (duration -4.12 against -3.32, occurrence -2.66 against -3.12), and the explained variance is lower in SC than in SD (51.0 and 58.6%), as in the paper (54.6 and 60.4%). With the names corrected, 3, 3, 3, 2 and 2 of the eight remain, and the explained variance is equal in the two conditions (61.2 and 61.2%). A mislabelled recording is fitted badly by the group maps, and as most of these are SC recordings, this alone makes a difference between the conditions.

This is consistent with the paper having used the names as stored. It does not prove it, as the authors' cleaned data are not available. The changes in class B (occurrence and coverage) are found either way, and are stronger with the names corrected or among the participants whose names needed no correction.
"""
A48 = "Of the 48 readings, "
R["fig2b-duration-b-decrease"] = "**Result: not reproduced.** The mean duration of B is 60.04 ms in SC and 59.84 in SD (t = 0.30, p = 0.77; paper t = 2.82). No seed gives a shorter duration in SD; one gives a longer one (t = -2.43). " + A48 + "5 reproduce the claim, all with maps of each condition. With the names as stored, four of five seeds reproduce it."
R["fig2b-duration-c-increase"] = "**Result: reproduced.** The mean duration of C rises from 69.56 to 76.00 ms (t = -2.42, p = 0.018; paper t = -3.32). It passes a correction within the parameter (0.037) and just misses one over 12 tests (0.055). It depends on the seed: three of five reproduce it (t from -2.46 to -1.31). " + A48 + "21 reproduce it. Among participants whose names needed no correction, all five seeds do."
R["fig2c-occurrence-c-increase"] = "**Result: not reproduced.** The occurrence of C is 4.25 per s in SC and 4.17 in SD (t = 1.06, p = 0.29; paper t = -3.12), so it does not rise. No seed gives a rise, and one gives a significant fall (t = 2.22). " + A48 + "6 reproduce the claim, all with maps of each condition. With the names as stored, four of five seeds do."
R["fig2c-occurrence-a-decrease"] = "**Result: not reproduced.** The occurrence of A falls from 3.91 to 3.72 per s, which misses the threshold (t = 1.93, p = 0.059; paper t = 2.77). It depends on the seed: one of five is significant (t from 1.66 to 2.56). " + A48 + "3 reproduce the claim. Among participants whose names needed no correction all five seeds do, so a fall in A is plausible."
R["fig2c-occurrence-b-decrease"] = "**Result: reproduced.** The occurrence of B falls from 3.96 to 3.67 per s (t = 4.40, p = 0.00004; paper t = 3.42), and passes both corrections. Four of five seeds reproduce it, and the fifth has t = 1.94, p = 0.057. " + A48 + "34 reproduce it. Among participants whose names needed no correction, all five seeds do."
R["occurrence-d-no-increase"] = "**Result: reproduced.** The occurrence of D is 3.85 per s in SC and 3.77 in SD (t = 0.85, p = 0.40), with no rise under any of the five seeds or the 48 readings. Of the other parameters the paper leaves out of its changes, the duration of A and the coverage of D do not change (p = 0.52 and 0.43), but the duration of D rises here (58.05 to 60.54 ms, p = 0.0070)."
R["results-coverage-a-decrease"] = "**Result: not reproduced.** The coverage of A is 24.27% in SC and 23.38% in SD (t = 1.25, p = 0.22; paper t = 2.65). It depends on the seed: one of five is significant (t from 0.76 to 2.19). " + A48 + "1 reproduces the claim. With the names as stored, all five seeds do."
R["results-coverage-b-decrease"] = "**Result: reproduced.** The coverage of B falls from 23.73 to 21.95% (t = 4.07, p = 0.00013; paper t = 3.79), and passes both corrections. Four of five seeds reproduce it; the fifth has t = -1.57, p = 0.12. " + A48 + "26 reproduce it. Among participants whose names needed no correction, all five seeds do."
R["results-coverage-c-increase"] = "**Result: not reproduced.** The coverage of C rises from 29.53 to 31.66%, which misses the threshold (t = -1.86, p = 0.068; paper t = -4.24). No seed is significant (t from -1.93 to 0.87). " + A48 + "11 reproduce the claim. Among participants whose names needed no correction all five seeds do (t from -3.03 to -2.09), so a rise is plausible."
R["fig3a-kss-occurrence-b"] = "**Result: not reproduced.** The change in KSS does not go with the change in the occurrence of B (r = -0.07, p = 0.70, 29 participants; paper r = -0.40). The interval, -0.43 to 0.30, just includes the paper's value. No seed gives a significant negative correlation, nor do the names as stored. " + A48 + "4 reproduce the claim and 6 do so in part."
R["fig3b-kss-occurrence-c-none"] = "**Result: reproduced.** The change in KSS is not significantly correlated with the change in the occurrence of C (r = 0.27, p = 0.15; paper r = 0.19). This holds under all five seeds and 44 of 48 readings. With 29 participants the interval is wide (-0.10 to 0.58)."
R["fig3c-rt-duration-b"] = "**Result: not reproduced.** The change in RT does not go with the change in the duration of B (r = -0.05, p = 0.78, 28 participants; paper r = -0.37). The interval, -0.42 to 0.32, includes the paper's value. No seed gives a significant correlation, nor do the names as stored or RT from the trial files (r = -0.16). " + A48 + "4 reproduce the claim and 1 does so in part. The number of lapses in place of RT gives r = -0.46 (p = 0.014)."
R["fig3d-rt-duration-c-none"] = "**Result: reproduced.** The change in RT is not significantly correlated with the change in the duration of C (r = -0.26, p = 0.17, 28 participants; paper r = -0.13). It depends on the seed: four of five agree, and one gives r = -0.40, p = 0.034. 46 of 48 readings agree. The interval is wide (-0.58 to 0.12)."
R["kss-only-occurrence-b"] = "**Result: reproduced.** The change in KSS is not significantly correlated with the change in occurrence of A, C or D (p = 0.92, 0.15 and 0.58), under all five seeds and 43 of 48 readings. Nor is it with any change in duration or coverage. The positive part, the correlation with B, is not found here (`fig3a-kss-occurrence-b`), so the word \"only\" has no support in this attempt."
R["mood-change-no-correlation"] = "**Result: reproduced.** None of the 24 correlations is significant; the smallest p is 0.079 (positive affect with coverage of B, r = -0.30, 36 participants). It depends on the seed: four of five agree and one is partial. Of the 48 readings, 30 reproduce the claim and 18 do so in part, with a significant test that does not involve B and positive affect."
R["fig4a-pa-duration-b-sd"] = "**Result: not reproduced.** After deprivation positive affect does not go with the duration of B (r = 0.09, p = 0.61, 36 participants; paper r = 0.38). The interval, -0.25 to 0.41, includes the paper's value. The scores of 31 participants are missing from the file, so the paper's test, on nearly twice as many participants, cannot be repeated. No seed gives a significant correlation. " + A48 + "2 reproduce the claim and 2 do so in part."
R["fig4b-pa-duration-b-sc-none"] = "**Result: reproduced.** After normal sleep positive affect is not correlated with the duration of B (r = -0.07, p = 0.57, 65 participants; paper r = -0.05), under all five seeds and all 48 readings."
R["results-pa-coverage-b-sd"] = "**Result: not reproduced.** After deprivation positive affect does not go significantly with the coverage of B (r = 0.18, p = 0.29, 36 participants; paper r = 0.32). The interval, -0.16 to 0.48, includes the paper's value, and 31 scores are missing from the file. No seed gives a significant correlation. " + A48 + "10 reproduce the claim."
R["methods-explained-variance"] = "**Result: not reproduced.** Under no reading are all eight values within 10% of the printed ones, and under none is the rise from four to seven classes within the bound (4.73 and 4.62 points). With the grand mean maps, four classes explain 61.4% in SC and 61.2% in SD (paper 54.6 and 60.4), and seven explain 5.3 and 4.9 points more (paper 4.3 and 4.2). The five seeds agree. The SD values are close to the paper's; the SC values are higher. With the names as stored, the grand mean maps give 51.0 and 58.6%, all eight values are within 10% and the claim is reproduced in part. The paper names no test for \"no significant increase\"; paired t-tests of the individual clustering give t of 24.6 to 44.0 for more classes against four."
R["figs1-theta-cz-increase"] = "**Result: reproduced.** The mean spectrum at Cz is higher after deprivation at every frequency from 4 to 8 Hz, by 1.23 to 1.68 dB, and also at every frequency from 2 to 40 Hz. Theta power at Cz differs with t = -6.40 (p < 0.001), and all three cleanings and both sets of participants agree, as do the participants whose names needed no correction (t = -5.07)."
R["figs2-theta-increase"] = "**Result: reproduced.** Theta power over the scalp is higher after deprivation under both readings and all cleanings: over participants t = -6.86 (p < 0.001, n = 65), over electrodes t = -33.34 (n = 61). Only the second is near the size of the printed -26.23, which suggests that the paper's pairs are electrodes."

SUMMARY = f"""
## Summary

| Claim | Outcome | Main result |
|---|---|---|
{outcomes}

Of 30 claims, 17 are reproduced, 12 are not and 1 is blocked. {FAIL}

What holds. The behavioural results agree with the paper where the dataset has the scores. Theta power is higher after deprivation. Of the paper's eight microstate changes, the fall in B (occurrence and coverage) and the longer duration of C are found. Many of the other claims reproduced are absences of a correlation in about 29 to 36 participants, which is weak evidence.

What does not. The other five microstate changes, the correlations with class B and the match of the maps to the four classes are not found. Several microstate results change with the random seed, the cleaning or the maps used for backfitting, so the outcomes marked as depending on the seed should not be given much weight in either direction.

How the analysis differs from the paper's

- The manual cleaning is replaced by automatic rules, which keep more data and interpolate fewer electrodes.
- The six excluded participants are not named; six were chosen by the artifact in this cleaning.
- Electrode names are corrected for 15 recordings. With the names as stored, most of the paper's microstate changes appear.
- 31 PANAS scores after deprivation are missing, so tests of mood use 37 pairs (36 with EEG), where the paper has 68 scores. 30 PVT pairs are present, where the paper has 38.
- The clustering settings, the maps used for backfitting and the template are taken from the toolbox's defaults and the text of Methods 2.5 (P4, P5).

What was found about the dataset

- The PANAS scores after deprivation of 31 participants are overwritten by their anxiety scores.
- The electrode names of 15 recordings do not belong to their signals, and channels.tsv is wrong for 29.
- 18 PVT scores do not match the trial file of their own participant and session.
- Three signal files are shorter than their headers say.
- 31 participants were recorded in the afternoon or later, not between 9:00 and 10:00.
- Some of the paper's scores, the list of exclusions and the record of the cleaning are missing.
"""
E
R=~/work/encore-registry/encore-registry
grep -n "—\|–\|\brather\b" text.py; python - <<'E'
exec(open("text.py").read()); import collections; print(len(T),collections.Counter(o for _,o,_ in T)); print(set(c for c,_,_ in T)-set(R))
E
head -c 600 text.py >/dev/null; v/bin/python build.py $R/entries/bai-2025/reproduce_bai_2025.ipynb $R/claims/bai-2025.yaml && grep -c finding-missing asscript.py; cd $R; python tools/entry.py check entries/bai-2025; date -u
```

```
30 Counter({'reproduced': 17, 'not reproduced': 12, 'blocked, data missing': 1})
{'methods-data-quality-equal'}
Traceback (most recent call last):
  File "/tmp/claude-1001/w/build.py", line 407, in <module>
    STM = __import__("yaml").safe_load(open(sys.argv[2]))["claims"]
          ^^^^^^^^^^^^^^^^^^
ModuleNotFoundError: No module named 'yaml'
0 error(s)
Tue Dec 29 16:18:06 UTC 2026
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; R=~/work/encore-registry/encore-registry
python build.py $R/entries/bai-2025/reproduce_bai_2025.ipynb $R/claims/bai-2025.yaml && grep -c finding-missing asscript.py; cd $R; date -u; time python tools/entry.py all entries/bai-2025 2>&1 | tail -30; date -u; ls -la executed/bai-2025
```

```
1
Tue Dec 29 16:18:10 UTC 2026
Installed kernelspec registry-bai-2025 in executed/bai-2025/.venv/share/jupyter/kernels/registry-bai-2025
0 error(s)
pass  reproduce_bai_2025.ipynb  (2444 s)

real	40m56.307s
user	148m27.319s
sys	2m16.814s
Tue Dec 29 16:59:07 UTC 2026
total 732
drwxr-xr-x 3 runner runner   4096 Dec 29 16:59 .
drwxr-xr-x 3 runner runner   4096 Dec 29 16:18 ..
-rw-r--r-- 1 runner runner    311 Dec 29 16:59 .clean-run.json
drwxr-xr-x 5 runner runner   4096 Dec 29 16:18 .venv
-rw-r--r-- 1 runner runner 726208 Dec 29 16:59 reproduce_bai_2025.ipynb
-rw-r--r-- 1 runner runner    165 Dec 29 16:59 result.json
```

**Agent**

The clean run passed in 41 minutes. Now I'll compare every number in its output with the development run I wrote the conclusions from.

**Agent calls Bash**

```bash
cd $TMPDIR/w; R=~/work/encore-registry/encore-registry; cat > dump.py <<'E'
import nbformat,sys,base64
nb=nbformat.read(sys.argv[1],4); n=0; out=[]
for c in nb.cells:
    if c.cell_type!="code": continue
    out.append(f"####  {c.metadata.get('tags',[])}")
    for o in c.outputs:
        if o.output_type=="stream": out.append(o.text.rstrip("\n") if o.name=="stdout" else "STDERR "+o.text)
        elif o.output_type=="error": out.append("ERROR")
        elif "image/png" in o.get("data",{}): n+=1; open(f"exec{n}.png","wb").write(base64.b64decode(o.data["image/png"]))
open("exec.log","w").write("\n".join(out)+"\n")
E
python dump.py $R/executed/bai-2025/reproduce_bai_2025.ipynb
diff <(sed 's/[ ]*$//' dev2.log | tr -s '\n') <(sed 's/[ ]*$//' exec.log | tr -s '\n') | cut -c1-900 | head -150; grep -c "STDERR\|ERROR" exec.log; cat $R/executed/bai-2025/result.json
```

```
3c3,11
< cleaned 142 eyes-open recordings in 0.0 min
---
> STDERR executed/bai-2025/.venv/lib/python3.13/site-packages/tqdm/auto.py:21: TqdmWarning: IProgress not found. Please update jupyter and ipywidgets. See https://ipywidgets.readthedocs.io/en/stable/user_install.html
>   from .autonotebook import tqdm as notebook_tqdm
> STDERR executed/bai-2025/.venv/lib/python3.13/site-packages/tqdm/auto.py:21: TqdmWarning: IProgress not found. Please update jupyter and ipywidgets. See https://ipywidgets.readthedocs.io/en/stable/user_install.html
>   from .autonotebook import tqdm as notebook_tqdm
> STDERR executed/bai-2025/.venv/lib/python3.13/site-packages/tqdm/auto.py:21: TqdmWarning: IProgress not found. Please update jupyter and ipywidgets. See https://ipywidgets.readthedocs.io/en/stable/user_install.html
>   from .autonotebook import tqdm as notebook_tqdm
> STDERR executed/bai-2025/.venv/lib/python3.13/site-packages/tqdm/auto.py:21: TqdmWarning: IProgress not found. Please update jupyter and ipywidgets. See https://ipywidgets.readthedocs.io/en/stable/user_install.html
>   from .autonotebook import tqdm as notebook_tqdm
> cleaned 142 eyes-open recordings in 19.1 min
127a136,140
> ####  ['finding-missing']
> Pairs of PVT scores: 30 (paper 38); values SC 31 , SD 37
> Pairs of KSS scores: 33 (paper 33)
> Diary columns: ['SleepDiary_item1_NS', 'SleepDiary_item2_NS', 'SleepDiary_item3_NS'] ; the paper has ratings of 51 participants for SD
> Files or columns naming excluded participants, rejected segments or interpolated electrodes: []
168c181
< 15 clusterings of 142 recordings in 2.6 min
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > numcheck.py <<'E'
import re
exec(open("text.py").read())
log=open("exec.log").read(); secs={}
for s in log.split("####  ")[1:]:
    h,_,b=s.partition("\n"); 
    for t in re.findall(r"'([^']+)'",h): secs[t]=secs.get(t,"")+b
beh=log[log.index("p_BH_4_tests")-200:][:1500]
mainT=log[log.index("Main reading (names"):][:2500]
num=lambda t:[x for x in re.findall(r"(?<![\w.])-?\d+(?:\.\d+)?",t.replace(",",""))]
def ok(x,pool):
    d=len(x.partition(".")[2]); v=float(x)
    return any(abs(round(p,d)-v)<10**-d*0.51 or abs(abs(p)-abs(v))<0.501*10**-d for p in pool)
paper=__import__("yaml").safe_load(open("claims/bai-2025.yaml"))["claims"]
P={c["id"]:str(c) for c in paper}
txt={k:(v,secs["claim:"+k]+beh+mainT+P[k]) for k,v in R.items()}
txt["NAME"]=(NAMEEFFECT,secs["finding-names-make-effect"]+mainT)
txt["SAN+FIND"]=(SANITY+FINDINGS,log[:log.index("claim:table1")]+" 225 231 2.38 2.44")
for c,o,n in T: 
    if c in R: txt["T:"+c]=(n,secs["claim:"+c]+beh+mainT+P[c])
for k,(t,o) in txt.items():
    pool=[float(x) for x in num(o)]+[float(x) for x in re.findall(r"\d+\.\d+e-\d+",o)]
    bad=[x for x in num(t) if not ok(x,pool)]
    if bad: print(k,bad)
E
python numcheck.py; grep -n "def orders" -A42 ~/work/encore-registry/encore-registry/entries/bai-2025/sleepms.py; grep -n "ORDERS" -A3 ~/work/encore-registry/encore-registry/entries/bai-2025/sleepms.py | head -20
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/exec1.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/exec2.png"
}
```

```
fig4a-pa-duration-b-sd ['31']
results-pa-coverage-b-sd ['31']
NAME ['15', '142', '12']
102:def orders(table: list[str]) -> dict[str, list[str]]:
103-    """The electrode orders tried for a recording's rows, given the order of channels.tsv.
104-
105-    `table` is the order of every channels.tsv. `cap` is the other order found in the .set files.
106-    The rest are what a wrong assumption about the recorder's order makes of the labels:
107-    "end4": recorded in the cap order with Fpz, CPz, POz, Oz last, but relabelled as if in the cap order;
108-    "twice": already in the table's order, but reordered from the cap order once more;
109-    "blocks": the cap's two connector blocks exchanged, then relabelled as if in the cap order.
110-    """
111-    cap = ("Fp1 Fp2 F3 F4 C3 C4 P3 P4 O1 O2 F7 F8 T7 T8 P7 P8 Fz Cz Pz Oz FC1 FC2 CP1 CP2 FC5 FC6 CP5 "
112-           "CP6 TP9 TP10 POz F1 F2 C1 C2 P1 P2 AF3 AF4 FC3 FC4 CP3 CP4 PO3 PO4 F5 F6 C5 C6 P5 P6 AF7 "
113-           "AF8 FT7 FT8 TP7 TP8 PO7 PO8 Fpz CPz").split()
114-    end4 = [c for c in cap if c not in ("POz", "Oz")] + ["POz", "Oz"]
115-    first, second = cap[:cap.index("Pz") + 1], cap[cap.index("FC1"):cap.index("TP10") + 1]
116-    third = cap[cap.index("F1"):cap.index("PO8") + 1]
117-    blocks = third + ["POz", "Oz", "CPz"] + first + ["Fpz"] + second
118-    relabel = lambda recorded: [recorded[cap.index(c)] for c in table]
[... 31 more lines not kept]
```

Result: no output.

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR/w; R=~/work/encore-registry/encore-registry
python - <<'E'
s=open("text.py").read()
def r(a,b):
    global s; assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
r("fit the signals no better than chance (0.14 or less)","hardly fit the signals (0.14 or less, where 0 is no relation)")
r("The orders are electrodes shifted by one amplifier block or the order of the other cap file, so the mistake is likely one of export.","The orders that fit are what is left when a recording is relabelled from a wrong assumption about its channel order (`sleepms.orders`), so the mistake is likely one of export.")
r("this alone makes a difference between the conditions","this can make a difference between the conditions")
r("The rule is the registry's;","The rule is the registry's.") if False else None
open("text.py","w").write(s)
p="entries/bai-2025/"
h=open(p+"sleepms.py").read(); assert h.count("see `ORDERS`")==1
open(p+"sleepms.py","w").write(h.replace("see `ORDERS`","see `orders`"))
e=open(p+"entry.yaml").read(); open(p+"entry.yaml","w").write(e.replace("runtime_minutes: 35","runtime_minutes: 41"))
E
cat > readme.py <<'E'
exec(open("text.py").read())
rows="\n".join(f"| `{c}` | {o.capitalize()} | {n} |" for c,o,n in T)
open("entries/bai-2025/README.md","w").write(f"""# Bai, Fan, Xiang & Lei (2025) from OpenNeuro ds004902

Tests the findings of [Bai et al. (2025)](https://doi.org/10.3390/brainsci15040423) on
[ds004902](https://openneuro.org/datasets/ds004902/versions/1.0.8), snapshot 1.0.8, which holds
resting EEG of 71 participants after normal sleep (SC) and after a night without sleep (SD), with
scores of sleepiness, vigilance and mood.

| Claim | Outcome | Main result |
|---|---|---|
{rows}

{FAIL}

The microstate outcomes rest on assumptions, as the paper's cleaning was done by hand and its
clustering settings are not stated. Several change with the random seed.

The electrode names stored with 15 of the 142 recordings do not belong to their signals. The main
reading corrects them. With the names as stored, most of the microstate changes the paper reports
appear; with the names corrected, about a third do. The mood scores after deprivation of 31
participants are overwritten by anxiety scores and are left out.

Checks made: counts of participants and scores, score ranges, sampling rates, recording lengths,
amplitudes, repeated recordings, electrode names against signals, vigilance scores against the
trial files, recording times against the paper, and convergence of every ICA.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/bai-2025-01.yaml`](../../attempts/bai-2025-01.yaml).

- `reproduce_bai_2025.ipynb`: the analysis. It takes about 41 minutes, about 19 of them streaming
  and cleaning the recordings with four processes.
- `sleepms.py`: loading, the electrode orders, cleaning, microstate clustering and backfitting as
  in MICROSTATELAB, and the tests. Other notebooks on this dataset can import it.
""")
E
python readme.py
python build.py $R/entries/bai-2025/reproduce_bai_2025.ipynb $R/claims/bai-2025.yaml
grep -n "mne-icalabel==\|onnxruntime==" $R/entries/bai-2025/requirements.lock.txt
curl -s https://openneuro.org/crn/graphql -H 'Content-Type: application/json' -d '{"query":"{ dataset(id: \"ds004902\") { snapshots { tag created } } }"}'; echo
cd $R; grep -nw "rather" -r entries/bai-2025 --include=*.md --include=*.py --include=*.ipynb; grep -c "—" entries/bai-2025/*.{md,py,ipynb}
date -u; python tools/entry.py all entries/bai-2025 2>&1 | tail -5; date -u
```

Result: the fetched text is not kept.

**Agent**

The final clean run passed too. Now the attempt record, with measured values and seed ranges taken from the executed output.

**Agent calls Bash**

```bash
cd $TMPDIR/w; R=~/work/encore-registry/encore-registry
cp exec.log exec_prev.log; python dump.py $R/executed/bai-2025/reproduce_bai_2025.ipynb; diff exec_prev.log exec.log; python numcheck.py
cat > record.py <<'E'
import re,yaml,textwrap
exec(open("text.py").read())
log=open("exec.log").read()
sec=lambda c: log.split(f"['claim:{c}']")[1].split("####  ")[0]
NB="reproduce_bai_2025.ipynb"
CLEAN="The paper cleaned the recordings by hand and does not give the rules (Methods 2.4, paragraph 2). Assumed automatic rules in place of each manual step, as P3 of the claims file allows; bad electrodes by the PREP criteria, noisy 1 s windows by a robust z, and ICA components that ICLabel calls eye or muscle with probability 0.9 or more (EEGLAB's default flag). More data are kept (282 and 285 s against 225 and 231 s)."
ORDER="Methods 2.4 does not say whether the filter came before the ICA, nor whether FCz was put back. Assumed filter first and 61 electrodes, the number Methods 2.4 names and Figure S2 shows; the other choices are shown."
NAMES="The electrode names of 15 recordings are corrected, as those stored in their files do not fit the signals (finding on electrode names). The names as stored are shown as a variant."
SIX="The six excluded participants are not named (Methods 2.4, paragraph 1). Assumed the six with the most artifact by the cleaning used here (sub-02, sub-03, sub-44, sub-47, sub-53 and sub-63); results with all 71 are shown."
MAPS="The paper does not say which maps were backfitted. Assumed the grand mean maps for all recordings, as Methods 2.5 speaks of combining group mean maps into grand mean maps; the other three choices are shown."
CLUST="The clustering settings and the template are not stated (Methods 2.5). Assumed MICROSTATELAB's defaults at commit af25c6e and its Koenig2002 template, as P4 of the claims file says. The mean maps use 200 random starts, where the toolbox stops 20 starts after the last improvement."
SEED="The generator is seeded by the claim fig2a-canonical-topographies, as all microstate claims rest on one clustering."
FDR="No FDR correction decides the outcome. The legend of Figure 2 states one for the asterisks, but the p printed for t = 2.82 is below 0.01 only without it. Both corrections are shown."
PVT="Uses the PVT scores of participants.tsv, 30 pairs where the paper has 38. 18 of the 67 scores do not match the trial file of their own participant and session; a variant uses the trial files."
PANAS="The 31 rows whose PANAS scores after deprivation repeat the SAI scores are left out."
Q=" Open questions for the authors are the electrode names, the cleaning, the excluded participants and the maps used for backfitting (see the findings)."
MS=[CLEAN,ORDER,NAMES,SIX,MAPS,CLUST,SEED]
behav={"fig1b-rt-increase":["30 pairs of PVT scores, where the paper has 38.","The scores of participants.tsv leave lapses out of the median, which the paper does not state; medians of all responses are shown."],
"table1-rt-variability-increase":["30 pairs of PVT scores, where the paper has 38.","The scores of participants.tsv leave lapses out; the standard deviation of all responses is shown."],
"table1-lapses-unchanged":["30 pairs of PVT scores, where the paper has 38."],
"fig1c-positive-affect-decrease":[PANAS+" 37 pairs, where the paper has 68 scores after deprivation."],
"fig1c-negative-affect-unchanged":[PANAS+" 37 pairs, where the paper has 68 scores after deprivation."]}
measured={"table1-participants":[71,20.0,47.89,5.05,7.51],"fig1a-kss-increase":[4.67,6.70],"fig1b-rt-increase":[317.82,359.03],
"table1-rt-variability-increase":[57.87,80.33],"table1-lapses-unchanged":[2.47,2.43],"fig1c-positive-affect-decrease":[27.96,23.19],
"fig1c-negative-affect-unchanged":[17.05,19.59],"fig3a-kss-occurrence-b":-0.07,"fig3c-rt-duration-b":-0.05,"fig4a-pa-duration-b-sd":0.09,"results-pa-coverage-b-sd":0.18}
v=[l for l in sec("methods-explained-variance").splitlines() if l.startswith("a: clustering")][0]
nums=[float(x) for x in re.findall(r"\d+\.\d",v)][:8]; measured["methods-explained-variance"]=[x for i in range(4) for x in (nums[i],nums[4+i])]
def notes(c):
    t=R[c].split("**",2)[2].strip()
    s=sec(c); m=re.search(r"^  five seeds: (.*)$",s,re.M)
    sens=False
    if m:
        outs=re.findall(r"(-?[\d.]+) \(p ([^)]+)\) (\w+)",m[1]); u="r" if "main r" in s else "t"
        sens=len({o for *_,o in outs})>1
        t+=f" Under the five seeds {u} = "+", ".join(f"{a} (p {b})" for a,b,_ in outs)+"."
    return t.replace("`",""),sens
out=[]
for c,o,_ in T:
    if o.startswith("blocked"):
        out.append(dict(claim=c,outcome="blocked",blocked_by="data_missing",notes="The claim is about the authors' manual cleaning. The dataset holds no cleaned data, no list of rejected segments or interpolated electrodes and no list of excluded participants, and the paper links none. The cleaning used here kept 281.70 and 285.27 s and interpolated 1.03 and 0.75 electrodes over 71 participants; that tests this attempt's rule and not the claim.")); continue
    n,sens=notes(c); d=dict(claim=c,outcome=o.replace(" ","_"),notebook=NB,output="claim:"+c)
    if c in measured: d["measured"]=measured[c]
    if c in behav: d["notes"]=n; d["deviations"]=behav[c]
    elif c in ("table1-participants","fig1a-kss-increase"): d["notes"]=n
    else:
        d["assumed"]=True
        if sens: d["seed_sensitive"]=True
        dev=list(MS)
        if c.startswith("figs"):
            dev=[CLEAN,ORDER,NAMES,SIX,"Welch's window and overlap are not given (File S1). An 8192-point FFT, from the dataset's script code/FIGURE4and5.m, and a 4 s Hamming window with half overlap are used, a standard choice."]
            q=" All cleanings and both sets of participants agree."
            if c.startswith("figs2"): q+=" Open for the authors is what the pairs behind t = -26.23 are."
        elif c=="methods-explained-variance":
            dev=[CLEAN,ORDER,NAMES,SIX,CLUST,"The paper does not say how explained variance was computed. All readings of the criterion are run (in the clustering, and in backfitting with three choices of maps) and none meets it, so the outcome does not rest on this choice. The measured values are those of the first reading, the individual clustering."]; q=Q
        elif c=="fig2a-canonical-topographies": dev=[CLEAN,ORDER,NAMES,CLUST]; q=" Under the five seeds the outcome is the same. The template is not named in the paper; which one was used is a question for the authors."
        else:
            q=Q
            if c.startswith(("fig2b","fig2c","results-coverage")): dev.append(FDR)
            if c.startswith(("fig3c","fig3d")): dev.append(PVT)
            if c in("mood-change-no-correlation","fig4a-pa-duration-b-sd","results-pa-coverage-b-sd"): dev.append(PANAS)
        d["notes"]=n+q; d["deviations"]=dev
    out.append(d)
allv=[f"1.0.{i}" for i in range(9)]; tsv=[f"1.0.{i}" for i in range(3,9)]
def D(kind,sev,tag,st,**k): return dict(kind=kind,about="data",severity=sev,statement=st,**k,notebook=NB,output=tag)
def P(kind,st): return dict(kind=kind,about="paper",statement=st)
F=[
D("metadata_error","critical","finding-panas-sai","In participants.tsv the 31 rows of sub-39 to sub-69 hold the state anxiety scores in the PANAS columns for sleep deprivation. PANAS_P_SD equals SAI_NS and PANAS_N_SD equals SAI_SD in every row that has SAI scores, and 4 of them exceed 50, the end of the PANAS scale. The mean PANAS_P_SD is 30.21 with these rows and 23.19 without them; the paper has 21.72. The true PANAS scores of these participants after deprivation are not in the dataset.",versions=allv),
D("metadata_error","critical","finding-electrode-names","The electrode names stored in the .set files of 15 eyes-open recordings do not belong to their signals (session 1 of sub-14, 19, 30, 32, 33, 35, 36, 40, 50, 67, 70 and 71, and session 2 of sub-19, 29 and 31). Under the stored names the correlation of the signals between electrodes is hardly related to their distance (0.14 or less); another order of the same names gives 0.62 to 0.86, near the median of the other recordings (0.81). channels.tsv is one file for all recordings and has the wrong order for 29 of them. Twelve of the 15 are from normal sleep, so the error can look like a difference between the conditions."),
D("metadata_error","critical","finding-pvt-rows","18 of 67 PVT scores in participants.tsv do not equal those computed from the trial file of the same participant and session, while the other 49 match exactly once lapses are left out. 14 of the 18 equal the file of another participant or session, mostly a shift by one or more rows among sub-01 to sub-13, and sub-23 has its two sessions exchanged. The data do not say whether the table or the files are misplaced."),
D("format_error","major","finding-truncated","The eyes-open signal files of session 2 of sub-01, sub-28 and sub-44 are cut short. They hold 227.9, 241.1 and 236.9 s, and end within a sample, where the header and the sidecar's RecordingDuration say 300 s."),
D("data_missing","major","finding-missing","Scores the paper used are not in the dataset. There are 30 pairs of PVT scores where the paper has 38, and no diary ratings for sleep deprivation, for which the paper has 51."),
dict(kind="selection_undocumented",about="data",severity="major",statement="The six participants the paper excluded for EEG artifacts are not named in the dataset or the paper, and the dataset has no record of rejected segments, interpolated electrodes or removed components. The 65 participants of the microstate results cannot be selected.",notebook=NB,output="finding-missing"),
D("other","major","finding-recording-times","The paper says that EEG was recorded between 9:00 and 10:00 a.m. In participants.tsv 31 of 71 participants have their eyes-open EEG at 13:00 or later in both sessions, among them 31 of the 33 with KSS scores."),
D("other","minor","sanity","Three eyes-open recordings of session 2 are sampled at 5000 Hz (sub-39, sub-43 and sub-44, as their sidecars say), where the paper states 500 Hz for all."),
D("other","minor","finding-headers","The eyes-open recordings of session 1 of sub-01 and sub-06 were already high-pass filtered, unlike the others, and nothing in the dataset says so."),
D("other","minor","finding-headers","The .set headers keep the file name of the original recording, in all 12 that were read. Such names can point to participants, so the data owner may want to remove them."),
P("methods_unavailable","Question for the authors. Were the electrode names used as stored in the files? For 15 recordings they do not belong to the signals. With the names as stored, 7, 8, 8, 8 and 2 of the paper's eight microstate changes are significant over five seeds, and the explained variance is 51.0% (SC) and 58.6% (SD), near the pattern of the paper's 54.6 and 60.4%. With corrected names it is 3, 3, 3, 2 and 2 changes, and 61.2% in both. This is consistent with the names having been used as stored but does not prove it."),
P("methods_unavailable","Question for the authors. Which six participants were excluded, which segments and electrodes were rejected and by what rule, which ICA algorithm was used and how components were chosen, whether the filter came before the ICA, and whether FCz was put back? Methods 2.4 leaves these open and several microstate outcomes depend on them."),
P("methods_unavailable","Question for the authors. Which clustering settings, random starts, template for the labels A to D and maps for backfitting (grand mean, condition or individual) were used in MICROSTATELAB? Methods 2.5 does not say. The outcomes for class C and for the duration of B change with the maps, and several change with the random seed."),
P("methods_unavailable","Question for the authors. Which method and which family of tests does the FDR correction in the legends of Figures 1 and 2 refer to, and are the printed p-values corrected? The Methods do not mention it. The p printed for the duration of B (t = 2.82, p below 0.01) fits an uncorrected test."),
P("methods_unavailable","Question for the authors. What are the pairs behind t = -26.23 for theta power in File S1? Over electrodes this attempt has t = -33.34 and over participants -6.86, so electrodes are likely. Such a test does not generalise over participants."),
P("methods_unavailable","Question for the authors. Were lapses left out of the median and the standard deviation of reaction time? The scores in the dataset leave them out and Methods 2.3 does not say so. With all responses the standard deviations are 98.4 and 208.9 ms, where the paper has 58.27 and 78.55."),
P("methods_unavailable","Question for the authors. What are the PANAS scores after sleep deprivation of sub-39 to sub-69? The dataset holds anxiety scores in their place. They are needed to test negative affect and the correlations of positive affect with microstate B."),
]
rec=dict(schema_version=3,id="bai-2025-01",datasets=[dict(archive="openneuro",id="ds004902",version="1.0.8",doi="10.18112/openneuro.ds004902.v1.0.8",relation="primary")],
paper="doi:10.3390/brainsci15040423",date=__import__("datetime").date(2026,12,29),entry="bai-2025",
provenance=dict(kind="agent",accountable=dict(name="CatalystNeuro"),agent=dict(harness="Claude Code",model="claude-opus-5-6",protocol="pilot-20"),
 runner=dict(platform="GitHub Actions",url="https://github.com/encorescience/encore-registry/actions/runs/52543547815")),
inputs=[dict(what="The published microstate template Koenig2002 (maps of classes A to D), read at run time, and the definitions and defaults of MICROSTATELAB, which the helper follows.",source="https://github.com/ThomasKoenigBern/microstates at commit af25c6e"),
 dict(what="The trained ICLabel network, which classifies ICA components, as shipped in the Python package mne-icalabel.",source="https://pypi.org/project/mne-icalabel/0.10.0/")],
outcomes=out,findings=F)
class Dm(yaml.SafeDumper):
    def increase_indent(self,flow=False,indentless=False): return super().increase_indent(flow,True)
open("attempts/bai-2025-01.yaml","w").write(yaml.dump(rec,Dumper=Dm,sort_keys=False,width=100,allow_unicode=True))
print([ (d["claim"],d.get("measured")) for d in out if "measured" in d][-6:]); print([d["claim"] for d in out if d.get("seed_sensitive")])
E
python record.py; cd $R; grep -n "\brather\b\|—\|\*\*" attempts/bai-2025-01.yaml; grep -n "'" attempts/bai-2025-01.yaml | grep ": '" | head
python tools/entry.py all entries/bai-2025 2>&1 | tail -4; python tools/entry.py handover entries/bai-2025; ls tools executed/bai-2025/handover; git status --short; date -u
```

```
15c15
< cleaned 142 eyes-open recordings in 19.1 min
---
> cleaned 142 eyes-open recordings in 19.9 min
191c191
< 15 clusterings of 142 recordings in 6.8 min
---
> 15 clusterings of 142 recordings in 6.9 min
519c519
< total time 40.6 min
---
> total time 41.6 min
fig4a-pa-duration-b-sd ['31']
results-pa-coverage-b-sd ['31']
NAME ['15', '142', '12']
[('fig1c-negative-affect-unchanged', [17.05, 19.59]), ('methods-explained-variance', [66.3, 67.2, 68.8, 69.7, 70.5, 71.3, 71.8, 72.7]), ('fig3a-kss-occurrence-b', -0.07), ('fig3c-rt-duration-b', -0.05), ('fig4a-pa-duration-b-sd', 0.09), ('results-pa-coverage-b-sd', 0.18)]
['fig2b-duration-c-increase', 'fig2c-occurrence-a-decrease', 'fig2c-occurrence-b-decrease', 'results-coverage-a-decrease', 'results-coverage-b-decrease', 'fig3d-rt-duration-c-none', 'mood-change-no-correlation']
44:notes: 'All five values hold: 71 participants, mean age 20.00, 47.89% female, mean PSQI 5.05 and mean
95:notes: 'Lapses do not differ (2.47 and 2.43, t = 0.04, p = 0.967, 30 pairs). The absence depends on the
187:notes: 'In SC the maps labelled A, B, C and D fit classes A, C, C and D best; in SD they fit C, B, C and
[... 86 more lines not kept]
```

**Agent**

The notebook is reused unchanged, but the record fails to parse. My dumper wrote list indentation badly, and some strings contain ": ", which the style rule forbids. Fixing both.

**Agent calls Bash**

```bash
cd $TMPDIR/w; R=~/work/encore-registry/encore-registry
python - <<'E'
s=open("record.py").read()
s=s.replace("return super().increase_indent(flow,True)","return super().increase_indent(flow,False)")
s=s.replace("class Dm(","""def clean(x):
    if isinstance(x,dict): return {k:clean(v) for k,v in x.items()}
    if isinstance(x,list): return [clean(v) for v in x]
    return x.replace(": ",", ") if isinstance(x,str) else x
rec=clean(rec)
class Dm(""",1)
open("record.py","w").write(s)
E
python record.py >/dev/null; cd $R; sed -n 1,60p attempts/bai-2025-01.yaml; grep -c ": '" attempts/bai-2025-01.yaml; grep -n ": '" attempts/bai-2025-01.yaml | cut -c1-160
(python tools/entry.py all entries/bai-2025 2>&1 | tail -6); python tools/entry.py handover entries/bai-2025
python - <<'E'
import yaml,json,jsonschema
a=yaml.safe_load(open("attempts/bai-2025-01.yaml")); 
a["date"]=str(a["date"]); jsonschema.validate(a,json.load(open("schemas/attempt.schema.json")))
c=[x["id"] for x in yaml.safe_load(open("claims/bai-2025.yaml"))["claims"]]
o={x["claim"] for x in a["outcomes"]}; print("claims",len(c),"missing",set(c)-o,"extra",o-set(c))
import nbformat,collections
tags={t for q in nbformat.read("entries/bai-2025/reproduce_bai_2025.ipynb",4).cells for t in q.metadata.get("tags",[])}
print("bad tags",[x["output"] for x in a["outcomes"]+a["findings"] if "output" in x and x["output"] not in tags]); print(collections.Counter(x["outcome"] for x in a["outcomes"]))
h=nbformat.read("executed/bai-2025/handover/reproduce_bai_2025.ipynb",4); t="\n".join(q.source for q in h.cells); print("Result: in handover","**Result" in t,"Summary" in t)
for q in h.cells:
    if q.cell_type=="markdown" and any(w in q.source for w in("reproduce","consistent with the paper")): print("LEAK?",q.source[:300])
E
sed -n '/fig2b-duration-c/,/^- claim: fig2c-occurrence-c/p' attempts/bai-2025-01.yaml; date -u
```

```
<persisted-output>
Output too large (59.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/675d0198-aace-4c71-8035-90ade8765051/tool-results/bgo2wn08u.txt

Preview (first 2KB):
schema_version: 3
id: bai-2025-01
datasets:
  - archive: openneuro
    id: ds004902
    version: 1.0.8
    doi: 10.18112/openneuro.ds004902.v1.0.8
    relation: primary
paper: doi:10.3390/brainsci15040423
date: 2026-12-29
entry: bai-2025
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 45 more lines not kept]
```

**Agent calls Bash**

```bash
f=$(ls /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/675d0198-aace-4c71-8035-90ade8765051/tool-results/bgo2wn08u.txt); grep -n "error(s)\|pass \|wrote\|reuse\|unchanged\|claims [0-9]\|bad tags\|Counter\|handover\|LEAK\|Error" $f | cut -c1-500; tail -75 $f | cut -c1-400
```

```
62:0 error(s)
63:pass  reproduce_bai_2025.ipynb  (2499 s, reused)
64:reused the executed copies of 2026-12-29 17:41 UTC: nothing the run reads has changed since (hash a01eb1e91f6f). Nothing was executed and no environment was built; --fresh runs it again.
65:wrote executed/bai-2025/handover
66:claims 30 missing set() extra set()
67:bad tags []
68:Counter({'reproduced': 17, 'not_reproduced': 12, 'blocked': 1})
69:Result: in handover False False
70:LEAK? What the wrong electrode names do. The change of names touches 15 of 142 recordings, 12 of them SC. With the names as stored, 7, 8, 8, 8 and 2 of the paper's eight changes are significant in its direction over the five seeds. The median t values are near the printed ones for class C (duration -4.12 
800:    statement: The eyes-open recordings of session 1 of sub-01 and sub-06 were already high-pass filtered,
      or the paper, and the dataset has no record of rejected segments, interpolated electrodes or removed
      components. The 65 participants of the microstate results cannot be selected.
    notebook: reproduce_bai_2025.ipynb
    output: finding-missing
  - kind: other
    about: data
    severity: major
    statement: The paper says that EEG was recorded between 9:00 and 10:00 a.m. In participants.tsv 31
      of 71 participants have their eyes-open EEG at 13:00 or later in both sessions, among them 31 of
      the 33 with KSS scores.
[... 65 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; R=~/work/encore-registry/encore-registry; grep -n "def.*handover" -A45 $R/tools/entry.py | head -80
cat > t.py <<'E'
import json,re
f="/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/675d0198-aace-4c71-8035-90ade8765051.jsonl"
for i,l in enumerate(open(f)):
    d=json.loads(l); m=d.get("message") or {}; c=m.get("content")
    if not isinstance(c,list): continue
    for b in c:
        t=b.get("text") or b.get("thinking") or (json.dumps(b.get("content")) if b.get("type")=="tool_result" else "") or ""
        if b.get("type")=="tool_use": t=json.dumps(b["input"])
        for k in ("durB","main reading","Main reading","as stored","primary reading"):
            for q in list(re.finditer(k,t))[:1]:
                print(i,d.get("timestamp","")[11:19],b.get("type"),k,"|",t[max(0,q.start()-200):q.start()+250].replace("\\n"," ").replace("\n"," "))
E
python t.py | awk -F: '$1<100000' | head -40 | cut -c1-560
```

```
705:def handover(entry_dir: Path, output_dir: Path) -> int:
706-    entry = yaml.safe_load((entry_dir / "entry.yaml").read_text())
707-    target = output_dir / "handover"
708-    target.mkdir(parents=True, exist_ok=True)
709-    for notebook in entry["notebooks"]:
710-        executed = output_dir / notebook["path"]
711-        if not executed.is_file():
712-            print(f"error: no executed copy of {notebook['path']} in {output_dir}; run the entry first",
713-                  file=sys.stderr)
714-            return 1
715-        nb = strip_conclusions(nbformat.read(executed, as_version=4))
716-        nbformat.write(nb, target / notebook["path"])
717-    for helper in entry.get("helpers", []):
718-        shutil.copy(entry_dir / helper, target / helper)
719-    papers = {r["id"] for r in entry.get("related", []) if r["relation"] == "reproduces"}
720-    dandisets = {r["id"].split(":", 1)[1].split("/")[0]
721-                 for r in entry.get("related", []) if not r["id"].startswith(("doi:", "entry:"))}
722-    # The paper's own claims file when it has one; before the cutover, the per-dataset file of this entry's dataset.
723-    found = [(path, yaml.safe_load(path.read_text()) or {}) for path in claims_paths()]
724-    found = [(path, c) for path, c in found if c.get("paper") in papers]
[... 27 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; R=~/work/encore-registry/encore-registry; grep -n "def strip_conclusions" -A22 $R/tools/entry.py; python t.py > t.out 2>&1; wc -l t.out; cut -c1-520 t.out | head -30; date -u
```

```
691:def strip_conclusions(nb):
692-    """The notebook without the author's conclusions, for a verifier's first round."""
693-    kept = []
694-    for cell in nb.cells:
695-        text = cell.source.lstrip()
696-        if cell.cell_type == "markdown" and text.startswith("## Summary"):
697-            break
698-        if cell.cell_type == "markdown" and text.startswith("**Result:"):
699-            continue
700-        kept.append(cell)
701-    nb.cells = kept
702-    return nb
703-
704-
705-def handover(entry_dir: Path, output_dir: Path) -> int:
706-    entry = yaml.safe_load((entry_dir / "entry.yaml").read_text())
707-    target = output_dir / "handover"
708-    target.mkdir(parents=True, exist_ok=True)
709-    for notebook in entry["notebooks"]:
710-        executed = output_dir / notebook["path"]
[... 36 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; R=~/work/encore-registry/encore-registry
python - <<'E'
s=open("text.py").read()
def r(a,b):
    global s; assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
r("It was chosen before the results were seen.","These choices follow the paper, the claims file and the toolbox's and EEGLAB's defaults. They were not fixed blind: exploratory runs of several readings, with the names as stored and corrected, had been seen when the main reading was written down. All readings are therefore shown.")
r("What the wrong electrode names do. The change of names","**Result: the wrong electrode names can produce most of the paper's changes.** The change of names")
open("text.py","w").write(s)
q=open("record.py").read()
q=q.replace('Assumed filter first and 61 electrodes, the number Methods 2.4 names and Figure S2 shows; the other choices are shown.','Assumed filter first and 61 electrodes, the number Methods 2.4 names and Figure S2 shows; the other choices are shown. The main reading was not fixed blind, as exploratory runs of several readings had been seen.')
open("record.py","w").write(q)
E
grep -c "not fixed blind" text.py record.py
python build.py $R/entries/bai-2025/reproduce_bai_2025.ipynb $R/claims/bai-2025.yaml; sed -i 's/runtime_minutes: 41/runtime_minutes: 42/' $R/entries/bai-2025/entry.yaml; sed -i 's/about 41 minutes, about 19/about 42 minutes, about 20/' $R/entries/bai-2025/README.md
python record.py >/dev/null; cd $R; date -u; python tools/entry.py all entries/bai-2025 2>&1 | tail -4; date -u
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; R=~/work/encore-registry/encore-registry; cp exec.log exec_prev.log; python dump.py $R/executed/bai-2025/reproduce_bai_2025.ipynb; diff exec_prev.log exec.log; python numcheck.py; python record.py | tail -1; cd $R
python tools/entry.py check entries/bai-2025; python tools/entry.py all entries/bai-2025 2>&1 | tail -3; python tools/entry.py handover entries/bai-2025
python - <<'E'
import nbformat
h=nbformat.read("executed/bai-2025/handover/reproduce_bai_2025.ipynb",4); t="\n".join(q.source for q in h.cells)
print("leaks:", "**Result" in t, "## Summary" in t, "wrong electrode names can" in t)
x=nbformat.read("entries/bai-2025/reproduce_bai_2025.ipynb",4); print("outputs in committed copy:",sum(len(c.get("outputs",[])) for c in x.cells))
E
grep -nE "—|\brather\b" entries/bai-2025/README.md entries/bai-2025/*.ipynb entries/bai-2025/sleepms.py entries/bai-2025/entry.yaml attempts/bai-2025-01.yaml; ls -la entries/bai-2025; git diff --stat; date -u
```

```
text.py:1
record.py:1
Tue Dec 29 17:44:42 UTC 2026
Installed kernelspec registry-bai-2025 in executed/bai-2025/.venv/share/jupyter/kernels/registry-bai-2025
0 error(s)
pass  reproduce_bai_2025.ipynb  (2427 s)
Tue Dec 29 18:25:20 UTC 2026
```

```
15c15
< cleaned 142 eyes-open recordings in 19.9 min
---
> cleaned 142 eyes-open recordings in 19.1 min
191c191
< 15 clusterings of 142 recordings in 6.9 min
---
> 15 clusterings of 142 recordings in 6.8 min
519c519
< total time 41.6 min
---
> total time 40.4 min
fig4a-pa-duration-b-sd ['31']
results-pa-coverage-b-sd ['31']
NAME ['15', '142', '12']
['fig2b-duration-c-increase', 'fig2c-occurrence-a-decrease', 'fig2c-occurrence-b-decrease', 'results-coverage-a-decrease', 'results-coverage-b-decrease', 'fig3d-rt-duration-c-none', 'mood-change-no-correlation']
0 error(s)
0 error(s)
pass  reproduce_bai_2025.ipynb  (2427 s, reused)
reused the executed copies of 2026-12-29 18:25 UTC: nothing the run reads has changed since (hash 08aa00c8f9ee). Nothing was executed and no environment was built; --fresh runs it again.
[... 14 more lines not kept]
```

**Agent**

The reproduction attempt on Bai et al. (2025) is finished: of 30 claims, 17 are reproduced, 12 are not and 1 is blocked. The final clean run and all checks pass with 0 errors, and the handover is in `executed/bai-2025/handover`. I committed nothing.

The main finding is that the electrode names stored with 15 recordings do not belong to their signals. This may explain much of the paper's microstate result.

## 1. Outcomes

t is SC (normal sleep) minus SD (sleep deprivation). "Seed" marks outcomes that change across the five seeds.

| Claim | Outcome | Main result |
|---|---|---|
| table1-participants | Reproduced | all five values hold |
| fig1a-kss-increase | Reproduced | 4.67 to 6.70, t = -5.72 |
| fig1b-rt-increase | Reproduced | 317.8 to 359.0 ms, t = -7.31 |
| table1-rt-variability-increase | Reproduced | 57.9 to 80.3 ms, t = -4.72 |
| table1-lapses-unchanged | Reproduced | p = 0.967 |
| fig1c-positive-affect-decrease | Reproduced | 27.96 to 23.19, p = 0.018, 37 pairs |
| fig1c-negative-affect-unchanged | Not reproduced | 17.05 to 19.59, p = 0.005, 37 pairs |
| methods-data-quality-equal | Blocked (`data_missing`) | needs the authors' cleaning record |
| methods-explained-variance | Not reproduced | 61.4 and 61.2% with four classes (paper 54.6 and 60.4%) |
| fig2a-canonical-topographies | Not reproduced | two maps share a best class in each condition |
| fig2b-duration-b-decrease | Not reproduced | t = 0.30 |
| fig2b-duration-c-increase | Reproduced (seed) | t = -2.42, p = 0.018 |
| fig2c-occurrence-c-increase | Not reproduced | t = 1.06 |
| fig2c-occurrence-a-decrease | Not reproduced (seed) | t = 1.93, p = 0.059 |
| fig2c-occurrence-b-decrease | Reproduced (seed) | t = 4.40 |
| occurrence-d-no-increase | Reproduced | t = 0.85 |
| results-coverage-a-decrease | Not reproduced (seed) | t = 1.25 |
| results-coverage-b-decrease | Reproduced (seed) | t = 4.07 |
| results-coverage-c-increase | Not reproduced | t = -1.86, p = 0.068 |
| fig3a-kss-occurrence-b | Not reproduced | r = -0.07 (paper -0.40) |
| fig3b-kss-occurrence-c-none | Reproduced | r = 0.27, p = 0.15 |
| fig3c-rt-duration-b | Not reproduced | r = -0.05 (paper -0.37) |
| fig3d-rt-duration-c-none | Reproduced (seed) | r = -0.26, p = 0.17 |
| kss-only-occurrence-b | Reproduced | smallest p of A, C and D is 0.15 |
| mood-change-no-correlation | Reproduced (seed) | smallest p of 24 is 0.079 |
| fig4a-pa-duration-b-sd | Not reproduced | r = 0.09 (paper 0.38) |
| fig4b-pa-duration-b-sc-none | Reproduced | r = -0.07 |
| results-pa-coverage-b-sd | Not reproduced | r = 0.18 (paper 0.32) |
| figs1-theta-cz-increase | Reproduced | 1.23 to 1.68 dB higher |
| figs2-theta-increase | Reproduced | t = -6.86 over participants, -33.34 over electrodes |

Several of the reproduced claims are absences of a correlation in about 30 participants, which is weak evidence. A failure to reproduce here may be a failure of this attempt, not of the paper.

## 2. Dataset, assumptions and questions

**Critical problems in the dataset**
- **Electrode names:** they are wrong in 15 of 142 recordings, 12 of them SC. `channels.tsv` is wrong for 29. Of the paper's eight microstate changes, this many are significant in each of the five seeds:
  - names as stored: 7, 8, 8, 8 and 2
  - names corrected: 3, 3, 3, 2 and 2

  This is consistent with the paper having used the stored names, but does not prove it.
- **Mood scores:** for sub-39 to sub-69, the PANAS scores after deprivation are overwritten by anxiety scores.
- **PVT scores:** 18 of 67 do not match the participant's own trial file, and 14 of those equal another participant's or session's file.

**Major problems in the dataset**
- Three signal files are cut short.
- PVT pairs, the SD diary ratings, the exclusion list and the cleaning record are missing.
- 31 participants were recorded in the afternoon or later, where the paper says 9:00 to 10:00.

**Privacy:** the `.set` headers keep original recording file names that can point to participants. You may want to tell the data owner privately before this finding is published.

**Assumptions**
- Automatic rules replace the manual cleaning, which keeps more data than the authors did.
- The band-pass filter comes before the ICA, and the 61 recorded electrodes are used.
- The six excluded participants are my choice, by amount of artifact.
- Clustering uses the MICROSTATELAB defaults and its Koenig2002 template.
- The grand mean maps are fitted to all recordings.

**Questions recorded for the paper's authors**
- Which electrode names were used?
- How were the data cleaned, and which six participants were excluded?
- What were the clustering, template and map settings?
- What does the FDR correction cover?
- What are the pairs behind t = -26.23?
- Were lapses left out of the reaction-time scores?
- What are the missing PANAS scores?

I asked no questions of a reader.

## 3. Protocol points

1. **Shared clustering, one seed per claim.** The protocol does not cover claims that rest on one random step. I used the seed of `fig2a-canonical-topographies` for all of them.
2. **Corrupt metadata with a plausible repair.** "Trust the data" does not say whether a repair may be the main reading. I corrected the names and showed the stored names as a variant.
3. **`assumed` covers methods only.** It does not fit choices about faulty data, so I recorded those as deviations.
4. **Claims that depend on a failed claim.** Only dependence on a blocked claim is covered. I tested them anyway.
5. **Many readings, few reproducing.** There is no rule for how a 48-reading tally should weigh on an outcome. I reported the tally and let the main reading decide.
6. **Exploratory results seen early.** The protocol does not say what to do when results are seen before the main reading is fixed. That happened here, and I say so in the notebook and record.
7. **Handover stripping.** The tool removes only cells that open with "**Result:". Other interpretive text reaches the verifier, so I gave my interpretation cell that opener.
8. **Text edits force a full re-run.** Fixing prose cost about 40 minutes each time. I batched the edits.
9. **Privacy findings.** No severity or private route exists for them. I rated this one `minor` and did not repeat any names.

## 4. Runtime and failures

- The notebook takes about 41 minutes, over the ten-minute aim but under the 60-minute limit. About 19 of those are streaming and cleaning.
- I ran it in full three times; the last two followed text and wording edits. The results were identical each time.
- A cache in my development script briefly gave wrong "names as stored" numbers. I found and fixed it before writing any conclusions, and the notebook never used it.
- The first draft of the attempt record did not parse as YAML. That is fixed.
- No claim was dropped for time.

## End of run

78 turns, 213 minutes, $8.56 at API prices, result: success.
