# emmorey-2025 · author · run 52533092555

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat docs/protocol.md; ls . paper entries entries/* claims attempts tools docs docs/archives
```

**Agent calls Bash**

```bash
cat claims/emmorey-2025.yaml; cat docs/archives/openneuro.md; wc paper/*
```

**Agent calls Bash**

```bash
cat README.md docs/design.md
```

Result: not kept, because it reads the paper's text.

```
<persisted-output>
Output too large (183.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5082243d-629e-44dc-959f-dc7e86ce60b9/tool-results/bv05n30jb.txt

Preview (first 2KB):
Tue Dec 29 13:53:24 UTC 2026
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
Exit code 1
bwrap: Can't get type of source .git/config.worktree.lock: No such file or directory
```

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
 "file_path": "claims/emmorey-2025.yaml",
 "allow_large": true
}
```

```
1	# Claims for Emmorey, Akers, Martinez, Midgley & Holcomb (2025), Neuropsychologia,
2	# doi:10.1016/j.neuropsychologia.2025.109171, on OpenNeuro ds005296.
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
4	# 2026-12-29, protocol pilot-20 as stated in docs/protocol.md.
5	#
6	# Text read: the full text in PubMed Central (PMC12302020, the NIH author manuscript
7	# NIHMS2096386): main text, Methods, figure legends and Tables 1 to 7. The text cites no
8	# supplement. No PDF and no figure image was available, so nothing below is read from a plot.
9	# Figure 2, which marks the 15 analysed sites, could not be seen (see "Sites").
10	#
11	# Code: the paper links none. Its data statement names only the stimuli and raw EEG on
12	# OpenNeuro (ds005296, v1.0.0).
13	#
14	# Data the paper used: 66 participants recorded, 62 analysed: 31 deaf ASL signers (mean age
15	# 33.1 years) and 31 hearing monolingual English speakers (mean age 32.0 years). Two hearing
16	# and two deaf participants were excluded (artifact rates in three, one deaf participant
17	# misunderstood the task); the paper does not identify them. Each participant has scores on
18	# the PPVT, Woodcock-Johnson IV (WJ) Passage Comprehension and Reading Fluency, years of
19	# education, and, if deaf, the ASL-SRT (one deaf participant did not take it). Task: 180 sentences shown word by word (600 ms word,
20	# 200 ms blank), each followed by an acceptability judgment. Six sentence types: 1 control for
[... 1072 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/archives/openneuro.md; ls . paper entries entries/* claims attempts tools docs; wc paper/*
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 25,200p docs/archives/openneuro.md; ls . paper entries entries/* claims tools docs; ls attempts | tail -30; wc paper/*
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat README.md | head -150; wc docs/design.md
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
[... 131 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/fouke-2025-01.yaml | head -c 25000; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in entries/fouke-2025/README.md; ls -la entries/fouke-2025 questions papers; cat papers/datasets/emmorey-2025.yaml; ls papers/author-notes
```

```
Exit code 2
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
[... 179 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper; python3 - <<'E'
t=open('attempts/fouke-2025-01.yaml').read()
i=t.find('\nfindings:'); print(t[i:i+5000])
E
cat papers/datasets/emmorey-2025.yaml; cat questions/README.md; ls schemas; sed -n 45,75p docs/archives/openneuro.md | cut -c1-1500
```

```
total 76
drwxr-xr-x  2 runner runner  4096 Dec 29 13:53 .
drwxr-xr-x 20 runner runner  4096 Dec 29 13:53 ..
-rw-r--r--  1 runner runner 67017 Dec 29 13:53 10.1016-j.neuropsychologia.2025.109171.txt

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
[... 117 more lines not kept]
```

**Agent calls Bash**

```bash
cat schemas/attempt*.json | head -c 28000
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
[... 828 more lines not kept]
```

**Agent**

Now the paper.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.neuropsychologia.2025.109171.txt",
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/w; cd $TMPDIR/w; cat > ls.py <<'E'
import requests,json,sys
def snap(tag):
    q='{ snapshot(datasetId: "ds005296", tag: "%s") { created description { Name ReferencesAndLinks HowToAcknowledge } files(recursive: true) { filename size annexed directory id urls } } }'%tag
    r=requests.post("https://openneuro.org/crn/graphql",json={"query":q}); return r.json()["data"]["snapshot"]
if __name__=="__main__":
    r=requests.post("https://openneuro.org/crn/graphql",json={"query":'{dataset(id:"ds005296"){snapshots{tag created}}}'});print(r.text)
    for t in ["1.0.0","1.0.1"]:
        s=snap(t); json.dump(s,open(t+".json","w"))
        print(t,s["description"],len(s["files"]),sum(f["size"] for f in s["files"] if not f["directory"])/1e9)
    a={f["filename"]:f for f in s["files"]}; b={f["filename"]:f for f in json.load(open("1.0.0.json"))["files"]}
    print("diff",[k for k in a.keys()|b.keys() if a.get(k,{}).get("id")!=b.get(k,{}).get("id") and not (a.get(k) or b.get(k))["directory"]][:50])
    for f in s["files"][:60]: print(f["filename"],f["size"])
    for f in s["files"]:
        if not f["filename"].startswith("sub") and not f["directory"]: print("TOP",f["filename"],f["size"])
E
python3 -c "import mne" ; python3 -V; which uv; cat ~/work/encore-registry/encore-registry/.python-version; uv venv v -q && uv pip install -q -p v requests mne pandas scipy statsmodels fsspec aiohttp eeglabio matplotlib pymatreader h5py&& v/bin/python ls.py
```

```
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import mne
ModuleNotFoundError: No module named 'mne'
Python 3.13.18
/opt/hostedtoolcache/Python/3.13.18/x64/bin/uv
cat: .python-version: No such file or directory
{"data":{"dataset":{"snapshots":[{"tag":"1.0.0","created":"2024-06-28T23:22:32.000Z"},{"tag":"1.0.1","created":"2026-03-11T05:52:00.000Z"}]}},"extensions":{"openneuro":{"version":"5.14.0"}}}

1.0.0 {'Name': 'Sentence semantic and syntactic violations', 'ReferencesAndLinks': [''], 'HowToAcknowledge': None} 320 9.154623627
1.0.1 {'Name': 'Assessing sensitivity to semantic and syntactic information in deaf readers: An ERP\nstudy', 'ReferencesAndLinks': [''], 'HowToAcknowledge': 'Emmorey, K., Akers, E. M., Martinez, P. M., Midgley, K. J., & Holcomb, P. J. (2025). Assessing sensitivity to semantic and syntactic information in deaf readers: An ERP study. Neuropsychologia, 109171. https://doi.org/10.1016/j.neuropsychologia.2025.109171'} 320 9.154624035
diff ['dataset_description.json', 'CHANGES']
CHANGES 69
README 2142
dataset_description.json 859
.gitattributes 427
participants.json 667
participants.tsv 3151
task-sentencesemanticandsyntacticviolations_events.json 2
sub-9/eeg/sub-9_task-sentencesemanticandsyntacticviolations_channels.tsv 379
[... 63 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; v/bin/python -m ensurepip >/dev/null 2>&1; uv pip install -q -p v openpyxl; cat > meta.py <<'E'
import json,requests,io,pandas as pd,openpyxl
F={f["filename"]:f for f in json.load(open("1.0.1.json"))["files"]}
g=lambda n: requests.get(F[n]["urls"][0]).content
for n in ["README","dataset_description.json","CHANGES","participants.json","participants.tsv","task-sentencesemanticandsyntacticviolations_events.json"]: print("==",n,F[n]["urls"][0]); print(g(n).decode())
p="sub-9/eeg/sub-9_task-sentencesemanticandsyntacticviolations_"
for s in ["channels.tsv","eeg.json"]: print(g(p+s).decode())
e=pd.read_csv(io.BytesIO(g(p+"events.tsv")),sep="\t"); print(e.head(40).to_string()); print(e.iloc[:,3:].nunique())
for n in ["code/CODING.xlsx","stimuli/sentece-lists.xlsx"]:
    wb=openpyxl.load_workbook(io.BytesIO(g(n)),read_only=True)
    for ws in wb:
        print("##",n,ws.title,ws.dimensions)
        for i,r in enumerate(ws.iter_rows(values_only=True)):
            if i<(70 if "COD" in n else 12): print([c for c in r[:30]])
E
v/bin/python meta.py > meta.txt; wc meta.txt; head -c 30000 meta.txt
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/w/meta.py", line 11, in <module>
    print("##",n,ws.title,ws.dimensions)
                          ^^^^^^^^^^^^^
AttributeError: 'ReadOnlyWorksheet' object has no attribute 'dimensions'
  248  1452 10543 meta.txt
== README https://s3.amazonaws.com/openneuro.org/ds005296/README?versionId=hcO1YJMWYTbMKaXayTi9zts1iirl.jR4
Data collection took place at the NeuroCognition Laboratory (NCL) in San Diego, California under the supervision of Dr. Phillip Holcomb. This project followed the San Diego State University’s IRB guidelines.                                                                                                                                                                                                                            
                                                                                                                                                                                                                                                                                                                                                                                                                                           
Participants sat in a comfortable chair in a darkened sound attenuated room throughout the experiment. They were given a keyboard for button pressing and wore a lightweight headset to record their verbal responses. They were instructed to watch the LCD video monitor that was at a viewing distance of 60in.                                                                                                                         
                                                                                                                                                                                                                                                                                                                                              
[... 244 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -i 's/ws.dimensions/ws.max_row,ws.max_column/' meta.py; v/bin/python meta.py > meta.txt; grep -n '##' meta.txt | head -80; awk '/## code/{p=1} p' meta.txt | cut -c1-900 | head -c 28000
```

```
grep: meta.txt: binary file matches
## code/CODING.xlsx codes 44 19
[None, 'codes', None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None]
['Experimenter instructions', 130, None, None, None, '//', 'code', 'dur', 'ISI', 'ITI', 'Y', 'X', 'R', 'G', 'B', 'font', 'masking', 'trial type', None]
['instuctions(sub) list 1-8 + practice', '131-139', None, None, 'CONRTOL', None, None, None, None, None, None, None, None, None, None, None, None, None, None]
['?', 102, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None]
['responses Y', 251, None, None, 1, '+', 101, 400, 0, 0, 280, 620, 0, 0, 0, 0, 1, 1, 'black + (get ready)']
['responses N', 252, None, None, 2, 'The', 11, None, None, None, None, None, None, None, None, None, None, None, 'FIRST WORD']
['(  +  )', 103, None, None, 3, 'machine', 12, None, None, None, None, None, None, None, None, None, None, None, 'SUBJECT']
['+', 101, None, None, 4, 'quickly', 13, None, None, None, None, None, None, None, None, None, None, None, 'PRECRITICAL']
['control sentence', '11-16', None, None, 5, 'performs', 14, None, None, None, None, None, None, None, None, None, None, None, 'CRITICAL']
['syntactic violation', '21-26', None, None, 6, 'complicated', 15, None, None, None, None, None, None, None, None, None, None, None, 'POST CRITICAL']
['semantic violation', '31-36', None, None, 7, 'tasks.', 16, None, None, None, None, None, None, None, None, None, None, None, 'FINAL']
['double violations', '41-46', None, None, 8, '?', 102, -1, None, None, None, None, None, None, None, None, None, None, 'RESPONSE']
['control sentence', '51-56', None, None, 9, '(  +  )', 103, None, None, None, None, None, None, None, None, None, None, None, 'purple + (blink)']
['syntactic violation', '61-66', None, None, 10, '+', 101, 1000, 0, 0, 280, 620, 147, 112, 219, 0, 1, 1, None]
['semantic violation', '71-76', None, None, None, None, None, None, None, None, None, None, No
[... 156 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > ev.py <<'E'
import json,requests,io,pandas as pd,re,concurrent.futures as cf,openpyxl,pickle
F={f["filename"]:f for f in json.load(open("1.0.1.json"))["files"]}
g=lambda n: requests.get(F[n]["urls"][0]).content
T="_task-sentencesemanticandsyntacticviolations_"
def one(s): return s,pd.read_csv(io.BytesIO(g(f"sub-{s}/eeg/sub-{s}{T}events.tsv")),sep="\t"),pd.read_csv(io.BytesIO(g(f"sub-{s}/eeg/sub-{s}{T}channels.tsv")),sep="\t"),json.loads(g(f"sub-{s}/eeg/sub-{s}{T}eeg.json"))
with cf.ThreadPoolExecutor(8) as ex: R=list(ex.map(one,range(1,63)))
wb=openpyxl.load_workbook(io.BytesIO(g("stimuli/sentece-lists.xlsx")),read_only=True)
L={ws.title:list(ws.iter_rows(values_only=True)) for ws in wb}
pickle.dump((R,L),open("ev.pkl","wb"))
ref=R[0]
from collections import Counter
for s,e,c,j in R:
    v=e.value.astype(str)
    k=Counter(v); kk={}
    for a,b in k.items():
        if a.isdigit() and a.endswith("4") and len(a)<=3: kk[int(a)]=b
    print(s,len(e),c.name.tolist()==ref[2].name.tolist(),j["SamplingFrequency"],j["RecordingDuration"],j["SoftwareFilters"]["FilterDescription"],j["EEGReference"],"resp",k["251"],k["252"],"q",k["102"],"crit",sorted(kk.items()),"list",[a for a in k if a in map(str,range(130,140))],"dup",e.duplicated("sample").sum(),e.value.dtype, e["sample"].is_monotonic_increasing)
E
v/bin/python ev.py
```

```
1 2199 True 500 1961.1 {'Description': '.1-30Hz'} Left Mastoid resp 97 95 q 180 crit [(14, 15), (24, 15), (34, 15), (44, 15), (54, 15), (64, 15), (74, 15), (84, 15), (114, 30), (124, 30)] list ['130', '131'] dup 0 int64 True
2 2193 True 500 2182.6 {'Description': '.1-30Hz'} Left Mastoid resp 93 97 q 180 crit [(14, 15), (24, 15), (34, 15), (44, 15), (54, 15), (64, 15), (74, 15), (84, 15), (114, 30), (124, 30)] list ['132', '130'] dup 0 int64 True
3 2205 True 500 2054.3 {'Description': '.1-30Hz'} Left Mastoid resp 103 93 q 180 crit [(14, 15), (24, 15), (34, 15), (44, 15), (54, 15), (64, 15), (74, 15), (84, 15), (114, 30), (124, 30)] list ['133', '130'] dup 0 int64 True
4 2193 True 500 2100.5 {'Description': '.1-30Hz'} Left Mastoid resp 94 94 q 180 crit [(14, 15), (24, 15), (34, 15), (44, 15), (54, 15), (64, 15), (74, 15), (84, 15), (114, 30), (124, 30), (134, 8)] list ['134', '130'] dup 0 int64 True
5 2216 True 500 2057.2 {'Description': '.1-30Hz'} Left Mastoid resp 99 112 q 180 crit [(14, 15), (24, 15), (34, 15), (44, 15), (54, 15), (64, 15), (74, 15), (84, 15), (114, 30), (124, 30)] list ['136', '130'] dup 0 int64 True
6 2197 True 500 2049.5 {'Description': '.1-30Hz'} Left Mastoid resp 99 89 q 180 crit [(14, 15), (24, 15), (34, 15), (44, 15), (54, 15), (64, 15), (74, 15), (84, 15), (114, 30), (124, 30)] list ['137', '130'] dup 0 int64 True
7 2192 True 500 1951.9 {'Description': '.1-30Hz'} Left Mastoid resp 148 40 q 180 crit [(14, 15), (24, 15), (34, 15), (44, 15), (54, 15), (64, 15), (74, 15), (84, 15), (114, 30), (124, 30)] list ['138', '130'] dup 0 int64 True
8 2264 True 500 2165.9 {'Description': '.1-30Hz'} Left Mastoid resp 82 177 q 180 crit [(14, 15), (24, 15), (34, 15), (44, 15), (54, 15), (64, 15), (74, 15), (84, 15), (114, 30), (124, 30)] list ['131', '130'] dup 0 int64 True
9 2203 True 500 2296.8 {'Description': '.1-30Hz'} Left Mastoid resp 72 128 q 180 crit [(14, 15), (24, 15), (34, 15), (44, 15), (54, 15), (64, 15), (74, 15), (84, 15), (114, 30), (124, 30
[... 54 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > beh.py <<'E'
import pickle,numpy as np,pandas as pd,re
R,L=pickle.load(open("ev.pkl","rb"))
cond={1:'C',5:'C',2:'A',6:'A',3:'S',7:'S',4:'D',8:'D',11:'W',12:'WC'}
rows=[]
for s,e,_,_ in R:
    v=e.value.values; t=e["sample"].values
    lst=[x for x in v if 131<=x<=138]; lst=lst[0]-130
    cr=[i for i,x in enumerate(v) if x%10==4 and x//10 in cond]
    # list codes
    sheet=L[f"List{lst}"]; sc=[r[2] for r in sheet[1:] if isinstance(r[2],(int,float))]
    a=[int(x) for x in sc if (x<130 and x not in(101,102,103))]; b=[x for x in v if x<130 and x not in(101,102,103,99)]
    n=sum(1 for x in zip(a,b) if x[0]==x[1])
    if a!=b: print(s,"list",lst,len(a),len(b),"mismatch; list positions of crit equal:",[x for x in a if x%10==4 and x!=98]==[x for x in b if x%10==4])
    for k,i in enumerate(cr):
        # final word
        j=i+1
        while j<len(v) and v[j]!=102 and v[j]!=101 and not(v[j]%10==4 and v[j]//10 in cond): j+=1
        fin=[m for m in range(i,j) if v[m]==v[i]+2]
        q=j if j<len(v) and v[j]==102 else None
        r=[]
        if q is not None:
            m=q+1
            while m<len(v) and v[m] !=101 and v[m]<130 or (m<len(v) and v[m]>=251):
                if v[m] in(251,252): r.append((v[m],t[m]-t[q]))
                m+=1
        rows.append(dict(s=s,k=k,c=cond[v[i]//10],code=v[i],nf=len(fin),q=q is not None,nr=len(r),r1=r[0][0] if r else 0,rl=r[-1][0] if r else 0,rt=r[0][1]/500 if r else np.nan,nd=len(set(x[0] for x in r)),gap=(t[fin[0]]-t[i])/500 if fin else np.nan,pre=(t[i]-t[i-1])/500))
d=pd.DataFrame(rows); d["g"]=np.where(d.s<=31,"deaf","hearing"); d.to_pickle("beh.pkl")
print(d.groupby("s").size().value_counts(),d.nf.value_counts(),d.q.value_counts(),d.nr.value_counts(),d.nd.value_counts(),d.rt.describe(),d.pre.describe(),d.gap.describe(),sep="\n")
d["yes"]=d.r1==251; d["ok"]=np.where(d.c.isin(["C","WC"]),d.r1==251,d.r1==252)
p=d.groupby(["g","s","c"]).ok.mean().unstack(); p["allC"]=d[d.c.isin(["C","WC"])].groupby(["g","s"]).ok.mean()
print((p*100).round(0).to_string())
print((p*100).groupby("g").agg(["mean","std"]).round(1).to_string())
E
v/bin/python beh.py
```

```
1 list 1 1458 1461 mismatch; list positions of crit equal: True
3 list 3 1458 1459 mismatch; list positions of crit equal: True
4 list 4 1458 1459 mismatch; list positions of crit equal: True
6 list 7 1458 1460 mismatch; list positions of crit equal: True
11 list 4 1458 1459 mismatch; list positions of crit equal: True
13 list 6 1458 1459 mismatch; list positions of crit equal: False
14 list 7 1458 1458 mismatch; list positions of crit equal: True
16 list 1 1458 1457 mismatch; list positions of crit equal: True
19 list 4 1458 1457 mismatch; list positions of crit equal: True
23 list 8 1458 1459 mismatch; list positions of crit equal: True
26 list 3 1458 1457 mismatch; list positions of crit equal: True
28 list 5 1458 1459 mismatch; list positions of crit equal: True
30 list 8 1458 1460 mismatch; list positions of crit equal: True
32 list 1 1458 1459 mismatch; list positions of crit equal: True
33 list 2 1458 1460 mismatch; list positions of crit equal: True
35 list 4 1458 1452 mismatch; list positions of crit equal: False
36 list 5 1458 1459 mismatch; list positions of crit equal: True
42 list 3 1458 1459 mismatch; list positions of crit equal: True
46 list 7 1458 1459 mismatch; list positions of crit equal: True
47 list 1 1458 1459 mismatch; list positions of crit equal: True
[... 126 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > e1.py <<'E'
import json,requests,io,numpy as np,time,scipy.io as sio,sys
F={f["filename"]:f for f in json.load(open("1.0.1.json"))["files"]}
T="_task-sentencesemanticandsyntacticviolations_"
s=int(sys.argv[1]); n=f"sub-{s}/eeg/sub-{s}{T}eeg"
t0=time.time(); b=requests.get(F[n+".set"]["urls"][0]).content
m=sio.loadmat(io.BytesIO(b),struct_as_record=False,squeeze_me=True); E=m.get("EEG",None)
print(m.keys())
if E is None:
    class X:pass
    E=X(); E.__dict__.update(m)
for k in E._fieldnames if hasattr(E,"_fieldnames") else m:
    v=getattr(E,k); print(k, v if np.size(v)<6 and not hasattr(v,"_fieldnames") else (type(v),np.shape(v)))
ev=np.atleast_1d(E.event); print(len(ev),{k:getattr(ev[5],k) for k in ev[5]._fieldnames})
print([ (c.labels) for c in E.chanlocs]); print({k:getattr(E.chanlocs[4],k) for k in E.chanlocs[4]._fieldnames})
t0=time.time(); r=requests.get(F[n+".fdt"]["urls"][0]).content; print("dl",time.time()-t0,len(r)/1e6)
x=np.frombuffer(r,"<f4").reshape(-1,32)
print(x.shape,"mean",x.mean(0).round(1),"\nstd",x.std(0).round(1),"\nstart",x[:3].round(1)); 
from scipy.signal import welch
f,p=welch(x[:,4].astype(float),500,nperseg=20000)
for a in [0.025,.05,.1,.2,.5,1,2,5,10,15,20,25,30,35,40,50,60,70,100,150,200,240]: print(a,p[np.argmin(abs(f-a))])
np.save("x%d.npy"%s,x)
E
v/bin/python e1.py 9
```

```
dict_keys(['__header__', '__version__', '__globals__', 'setname', 'filename', 'filepath', 'subject', 'group', 'condition', 'session', 'comments', 'nbchan', 'trials', 'pnts', 'srate', 'xmin', 'xmax', 'times', 'data', 'icaact', 'icawinv', 'icasphere', 'icaweights', 'icachansind', 'chanlocs', 'urchanlocs', 'chaninfo', 'ref', 'event', 'urevent', 'eventdescription', 'epoch', 'epochdescription', 'reject', 'stats', 'specdata', 'specicaact', 'splinefile', 'icasplinefile', 'dipfit', 'history', 'saved', 'etc', 'run', 'roi', 'datfile', 'BIDS'])
__header__ b'MATLAB 5.0 MAT-file, Platform: PCWIN64, Created on: Fri Jun 28 16:01:38 2024'
__version__ 1.0
__globals__ []
setname Neuroscan Curry file
filename sub-9_task-sentencesemanticandsyntacticviolations_eeg.set
filepath Z:\NCL-members\_USR\Priscilla\_Study_folders_pm______________\3SV_pm_11.2019\3SV_BIDS\BIDS\sub-9\eeg
subject 9
group 1
condition []
session []
comments Original file: \\zz-ncl-fstation\ncl\NCL-members\_USR\Priscilla\_Study_folders_pm______________\3SV_pm_11.2019\3SV_DIG\_D\raw\curry\_10_2359D_3SV_L2.dap
nbchan 32
trials 1
pnts 1148400
srate 500
xmin 0
xmax 2296.798
times (<class 'numpy.ndarray'>, (1148400,))
data sub-9_task-sentencesemanticandsyntacticviolations_eeg.fdt
[... 77 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > chk.py <<'E'
import pickle,numpy as np,pandas as pd,json,requests,io
from collections import Counter
from scipy import stats
R,L=pickle.load(open("ev.pkl","rb")); d=pd.read_pickle("beh.pkl")
known=set(range(130,140))|{101,102,103,251,252,98,99}|{10*a+b for a in(1,2,3,4,5,6,7,8,11,12) for b in range(1,7)}
c=Counter()
for s,e,_,_ in R:
    u=[(int(x),i) for i,x in enumerate(e.value) if x not in known]
    for x,i in u: c[x]+=1
    if u and len(u)<12: print(s,[(x,e.value.values[i-3:i+4].tolist()) for x,i in u][:4])
print(c)
nr=d[d.nr==0]; print(nr.groupby(["s","c"]).size())
for _,r in nr.head(12).iterrows():
    e=R[r.s-1][1]; i=np.flatnonzero(e.value.values==r.code); cr=[i for i,x in enumerate(e.value.values) if x%10==4 and x//10 in(1,2,3,4,5,6,7,8,11,12)][r.k]; print(r.s,r.k,e.value.values[cr:cr+14],e.onset.values[cr:cr+14].round(1))
print(d[(d.nf==0)|(d.gap>8)|(d.pre>.81)|(~d.q)]); print(d[d.rt<.1].groupby("s").size())
print(d[d.nd==2])
e=R[34][1]; g=np.diff(e.onset); i=np.argmax(g); print("max gap 35",g[i]); print(e.iloc[i-12:i+12].to_string())
for s,e,_,_ in R:
    g=np.diff(e.onset.values); 
# compare events in crit order for 13, 35
F={f["filename"]:f for f in json.load(open("1.0.1.json"))["files"]}
p=pd.read_csv(F["participants.tsv"]["urls"][0],sep="\t"); p["n"]=p.participant_id.str[4:].astype(int)
for c in ["Age","PPVT_score","WJ_passage_score","WJ_readingscore","ASL_SRTscore"]:
    a=p[p.Group==1][c].dropna(); b=p[p.Group==2][c].dropna()
    print(c,len(a),a.mean().round(2),a.std().round(2),a.min(),a.max(),len(b),b.mean().round(2),b.std().round(2), stats.ttest_ind(a,b) if len(b) else "")
aoa=p[p.Group==1].ASL_AoA.str.replace(" years","").str.replace("18 months","1.5").astype(float); print(aoa.mean(),aoa.std(),(aoa==0).sum(),(aoa.between(0.1,5)).sum(),(aoa>5).sum())
print(p.groupby(["Group","Gender"]).size(),p.groupby(["Group","Handedness"]).size(),p.groupby("Group").Highest_degree.value_counts())
E
v/bin/python chk.py
```

**Agent calls Bash**

```bash
date -u; nproc; free -g | head -2; ls entries | wc -l; for f in entries/*/entry.yaml; do grep -l openneuro $f; done | head; sed -n 1,80p tools/entry.py
```

```
Exit code 1
1 [(127, [251, 103, 101, 127, 111, 98, 112]), (127, [124, 125, 98, 127, 126, 102, 251]), (127, [122, 98, 98, 127, 123, 124, 125])]
3 [(255, [98, 16, 102, 255, 251, 103, 101]), (255, [125, 126, 102, 255, 251, 103, 101]), (255, [66, 102, 252, 255, 103, 101, 71]), (127, [121, 122, 98, 127, 123, 124, 125])]
4 [(7, [53, 54, 55, 7, 98, 98, 98]), (255, [98, 66, 102, 255, 103, 101, 111])]
5 [(255, [102, 252, 103, 255, 101, 11, 12]), (255, [98, 126, 102, 255, 251, 103, 101])]
6 [(127, [252, 103, 101, 127, 111, 112, 98]), (127, [251, 103, 101, 127, 111, 98, 112]), (255, [98, 66, 102, 255, 251, 103, 101]), (255, [98, 26, 102, 255, 251, 103, 101])]
7 [(255, [45, 46, 102, 255, 251, 103, 101])]
8 [(255, [98, 98, 16, 255, 251, 102, 251]), (239, [252, 103, 101, 239, 111, 112, 98])]
10 [(255, [65, 66, 102, 255, 252, 133, 133])]
11 [(129, [125, 98, 126, 129, 102, 252, 103])]
12 [(254, [98, 86, 102, 254, 252, 103, 101]), (255, [98, 56, 102, 255, 251, 103, 101])]
13 [(4, [66, 102, 251, 4, 103, 101, 21]), (191, [101, 61, 62, 191, 63, 64, 65])]
14 [(255, [121, 122, 98, 255, 123, 124, 125]), (255, [98, 116, 102, 255, 252, 103, 101]), (255, [123, 124, 125, 255, 102, 251, 103]), (2, [103, 101, 61, 2, 62, 63, 64])]
15 [(255, [115, 98, 116, 255, 102, 252, 103])]
16 [(239, [252, 103, 101, 239, 98, 98, 112]), (255, [75, 76, 102, 255, 252, 103, 101])]
17 [(255, [125, 126, 102, 255, 103, 101, 111]), (191, [61, 98, 62, 191, 63, 64, 65]), (255, [98, 16, 102, 255, 251, 103, 101])]
18 [(253, [98, 123, 124, 253, 125, 98, 126])]
19 [(255, [98, 26, 102, 255, 252, 103, 101]), (255, [98, 126, 102, 255, 103, 101, 41]), (255, [123, 124, 125, 255, 126, 102, 251]), (255, [98, 126, 102, 255, 252, 103, 101])]
20 [(255, [76, 252, 102, 255, 103, 101, 11]), (239, [252, 103, 101, 239, 111, 112, 98]), (254, [116, 252, 102, 254, 252, 103, 101]), (255, [124, 125, 98, 255, 126, 102, 251])]
21 [(254, [75, 98, 76, 254, 102, 252, 103]), (255, [121, 122, 98, 255, 123, 124, 125]), (255, [26, 251, 102, 255, 251, 
[... 146 more lines not kept]
```

```
Tue Dec 29 13:55:26 UTC 2026
4
               total        used        free      shared  buff/cache   available
Mem:              15           1          10           0           4          14
712
entries/dimakopoulos-2022/entry.yaml
entries/hassall-2022/entry.yaml
entries/holtze-2021/entry.yaml
entries/holtze-2022/entry.yaml
entries/jackson-2019/entry.yaml
entries/jamshidi-2025/entry.yaml
entries/lu-2019/entry.yaml
entries/mikkelsen-2017/entry.yaml
entries/miltiadous-2021/entry.yaml
entries/mittag-2022/entry.yaml
"""Lock, check and run one entry. This is the whole local workflow for a deposit.

    python tools/entry.py lock  entries/<name>   # pin the environment
    python tools/entry.py check entries/<name>   # validate metadata and conventions
    python tools/entry.py check entries/*/       # the same for every entry, in one process
[... 75 more lines not kept]
```

**Agent**

Behaviour and reading scores match the paper closely. Some recordings have breaks in them, so the event and EEG clocks need checking after each break. I'll build the helper module next.

**Agent calls Bash**

```bash
mkdir -p entries/emmorey-2025; cat > entries/emmorey-2025/deafread.py <<'E'
"""Loading and measures for OpenNeuro ds005296, snapshot 1.0.1 (Emmorey et al. 2025,
doi:10.1016/j.neuropsychologia.2025.109171).

Where the parameters come from. "Claims file" is claims/emmorey-2025.yaml, whose opening comment
cites the paper. "Methods" is the paper's section "Data acquisition and analysis".

- Condition codes: the dataset's own code/CODING.xlsx, checked against stimuli/sentece-lists.xlsx.
- Epoch 0 to 1000 ms for artifacts, 100 ms baseline, 15 Hz low-pass, windows 350 to 550 and 600 to
  900 ms: Methods, paragraphs 2 and 3. Final-word window 350 to 500 ms: headings of the Results.
- Fifteen sites: reading (a) of the claims file. Nine central-posterior sites: Methods, paragraph 4.
- Low-pass type: a zero-phase second-order Butterworth filter, run forwards and backwards. A
  standard choice, as the claims file says. It is run on the continuous signal, which for a linear
  filter is the same as filtering the averages, without edge effects.
- Artifact threshold: ASSUMPTION. The paper names no method. A trial is rejected when the
  baseline-corrected voltage of any channel of a set exceeds a threshold in absolute value within
  1000 ms of word onset. The two channel sets, and the rule that sets the threshold from the
  paper's rejection rates (9.3% deaf, 7.8% hearing), are the claims file's readings.
- Reference: left mastoid as recorded, or the average of the mastoids (claims file readings).
"""
from __future__ import annotations

import concurrent.futures as cf
import io
import itertools
import time

import numpy as np
import pandas as pd
import requests
from scipy import signal, stats

DATASET, TAG = "ds005296", "1.0.1"
TASK = "task-sentencesemanticandsyntacticviolations"
FS = 500
CHANNELS = ["LE", "HE", "A2", "Fz", "Cz", "Pz", "C3", "Fp1", "F7", "T3", "T5", "O1", "F3", "FC5",
            "CP5", "P3", "FC1", "CP1", "Fpz", "FC2", "CP2", "Oz", "F4", "FC6", "CP6", "P4", "C4",
            "Fp2", "F8", "T4", "T6", "O2"]
EYE = [CHANNELS.index(c) for c in ("LE", "HE")]
A2 = CHANNELS.index("A2")
SCALP = [i for i in range(32) if i not in EYE + [A2]]
# rows prefrontal to occipital, columns left, middle, right
GRID = np.array([[CHANNELS.index(c) for c in row] for row in
                 (("Fp1", "Fpz", "Fp2"), ("F3", "Fz", "F4"), ("C3", "Cz", "C4"),
                  ("P3", "Pz", "P4"), ("O1", "Oz", "O2"))])
CP9 = GRID[2:].ravel()                    # the nine central-posterior sites
WINDOWS = {"N400": (350, 550), "P600": (600, 900), "N400r": (350, 500)}
WKEYS = list(WINDOWS)
# condition of each tens digit(s) of a word code; the sixth to ninth sets repeat the first four
COND = {1: "C", 5: "C", 2: "A", 6: "A", 3: "S", 7: "S", 4: "D", 8: "D", 11: "W", 12: "WC"}
CONDS = ["C", "S", "A", "D", "W", "WC"]
NAMES = {"C": "control (type 1)", "S": "semantic", "A": "agreement", "D": "double",
         "W": "word order", "WC": "word order control (type 6)"}
CONTROL = {"S": "C", "A": "C", "D": "C", "W": "WC"}
PAPER_REJECT = {"deaf": 9.3, "hearing": 7.8}


# ---------------------------------------------------------------- files
def snapshot_files(tag=TAG):
    q = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) '
         '{ filename size annexed directory id urls } } }' % (DATASET, tag))
    for k in range(5):
        try:
            r = requests.post("https://openneuro.org/crn/graphql", json={"query": q}, timeout=120)
            r.raise_for_status()
            return {f["filename"]: f for f in r.json()["data"]["snapshot"]["files"]
                    if not f["directory"]}
        except Exception:
            if k == 4:
                raise
            time.sleep(5 * (k + 1))


def get(files, name, first=None):
    """Bytes of a file at its pinned address (the first `first` bytes when given)."""
    f = files[name]
    h = {} if first is None else {"Range": f"bytes=0-{first - 1}"}
    want = f["size"] if first is None else min(first, f["size"])
    for k in range(5):
        try:
            b = requests.get(f["urls"][0], headers=h, timeout=300).content
            if len(b) != want:
                raise OSError(f"{name}: {len(b)} bytes, expected {want}")
            return b
        except Exception:
            if k == 4:
                raise
            time.sleep(5 * (k + 1))


def path(s, kind):
    return f"sub-{s}/eeg/sub-{s}_{TASK}_{kind}"


def read_tsv(files, name):
    return pd.read_csv(io.BytesIO(get(files, name)), sep="\t")


def participants(files):
    p = read_tsv(files, "participants.tsv")
    p["sub"] = p.participant_id.str[4:].astype(int)
    p["group"] = p.Group.map({1: "deaf", 2: "hearing"})   # 1 has the ASL scores
    return p.set_index("sub").sort_index()


# ---------------------------------------------------------------- trials
def trials(ev):
    """One row per experimental sentence. Practice sentences carry code 99 and are not included."""
    v, t = ev["value"].values, ev["sample"].values
    crit = [i for i, x in enumerate(v) if x % 10 == 4 and x // 10 in COND]
    rows = []
    for k, i in enumerate(crit):
        end = i + 1                                      # up to the next fixation cross
        while end < len(v) and v[end] != 101 and not (v[end] % 10 == 4 and v[end] // 10 in COND):
            end += 1
        seg = range(i, end)
        fin = [m for m in seg if v[m] == v[i] + 2]
        q = [m for m in seg if v[m] == 102]
        resp = [m for m in seg if v[m] in (251, 252)]
        after = [m for m in resp if q and m > q[0]]
        # the first response after the question mark; a few came just before it
        use = after[0] if after else (resp[-1] if resp else None)
        ok_final = bool(fin) and (t[fin[0]] - t[i]) / FS < 10   # not across a pause
        rows.append(dict(trial=k, code=v[i], cond=COND[v[i] // 10], crit=t[i],
                         final=t[fin[0]] if ok_final else -1,
                         resp=0 if use is None else v[use]))
    return pd.DataFrame(rows)


# ---------------------------------------------------------------- EEG
def load_eeg(files, s):
    """The recording as samples x 32 channels, float32, in microvolts (EEGLAB .fdt)."""
    return np.frombuffer(get(files, path(s, "eeg.fdt")), "<f4").reshape(-1, 32)


def _filt(x, band, fc):
    sos = signal.butter(2, fc, band, fs=FS, output="sos")
    out = np.empty(x.shape, "f4")
    for c in range(x.shape[1]):
        out[:, c] = signal.sosfiltfilt(sos, x[:, c].astype(float))
    return out


def _windows(y, on):
    """Baseline-corrected window means, onsets x channels x windows."""
    out = np.full((len(on), y.shape[1], len(WINDOWS)), np.nan, "f4")
    for k, o in enumerate(on):
        if o < 50 or o + 500 > len(y):
            continue
        b = y[o - 50:o].mean(0)
        for w, (a, z) in enumerate(WINDOWS.values()):
            out[k, :, w] = y[o + a // 2:o + z // 2 + 1].mean(0) - b
    return out


def word_average(y, on, pre=50, post=400):
    on = [o for o in on if o >= pre and o + post <= len(y)]
    e = np.mean([y[o - pre:o + post] for o in on], 0)
    return e - e[:pre].mean(0)


def process(files, s, ev):
    """Everything the analysis keeps of one recording."""
    x = load_eeg(files, s)
    tr = trials(ev)
    y = _filt(x, "lowpass", 15)
    h = _filt(y, "highpass", 0.1)            # variant only
    out = {"sub": s, "trials": tr, "n": len(x), "std": x.std(0), "max": np.abs(x).max(0)}
    for pos in ("crit", "final"):
        on = tr[pos].values
        out[pos] = _windows(y, on)
        out[pos + "_hp"] = _windows(h, on)
        absmax = np.full((len(on), 32), np.nan, "f4")
        ptp = absmax.copy()
        cz = np.full((len(on), 110), np.nan, "f4")
        for k, o in enumerate(on):
            if o < 50 or o + 500 > len(x):
                continue
            e = x[o:o + 501]
            absmax[k] = np.abs(e - x[o - 50:o].mean(0)).max(0)
            ptp[k] = np.ptp(e, 0)
            w = y[o - 50:o + 500, 4]
            cz[k] = (w - w[:50].mean())[::5]
        out[pos + "_abs"], out[pos + "_ptp"], out[pos + "_cz"] = absmax, ptp, cz
    # clock checks: response to every word, split at the middle of the session, and eye activity
    v, t = ev["value"].values, ev["sample"].values
    words = t[[(a % 10 in range(1, 7) and a // 10 in COND) or a == 98 for a in v]]
    mid = np.median(tr.crit)
    out["word"] = [word_average(y, words[words < mid]), word_average(y, words[words >= mid])]
    # late: words after the longest pause, when there is one
    gap = np.diff(tr.crit)
    out["pause_s"] = gap.max() / FS
    after = tr.crit.values[gap.argmax() + 1]
    out["word_pause"] = word_average(y, words[words >= after][:300])
    blink = []
    for code in (101, 103):                  # sentence start and "you may blink"
        on = [o for o in t[v == code] if o + 750 <= len(x)]
        blink.append(np.median([np.ptp(x[o:o + 750, 0]) for o in on]))
    out["eye"] = blink
    return out


def load_all(files, events, workers=3, subs=None):
    subs = subs or sorted(events)
    with cf.ThreadPoolExecutor(workers) as ex:
        return list(ex.map(lambda s: process(files, s, events[s]), subs))


# ---------------------------------------------------------------- artifact rejection
def keep(rec, pos, thr, chans, measure="abs"):
    if thr is None:
        return ~np.isnan(rec[pos][:, 4, 0])
    m = rec[f"{pos}_{measure}"][:, chans]
    return ~np.isnan(m).any(1) & (m <= thr).all(1)


def reject_rates(recs, thr, chans, measure="abs", pos="crit"):
    r = {"deaf": [], "hearing": []}
    for rec in recs:
        r[rec["group"]].append(100 * (1 - keep(rec, pos, thr, chans, measure).mean()))
    return {g: np.array(v) for g, v in r.items()}


def calibrate(recs, chans, measure="abs"):
    """The threshold (steps of 5 uV) whose two group means are nearest to the paper's rates."""
    best = None
    for thr in range(30, 801, 5):
        r = reject_rates(recs, thr, chans, measure)
        d = sum((r[g].mean() - PAPER_REJECT[g]) ** 2 for g in PAPER_REJECT)
        if best is None or d < best[1]:
            best = (thr, d)
    return best[0]


# ---------------------------------------------------------------- averages
def averages(recs, thr, chans, measure="abs", ref="left", hp=False):
    """amp[pos]: participants x conditions x channels x windows; n[pos]: trials averaged."""
    amp, n = {}, {}
    for pos in ("crit", "final"):
        a = np.full((len(recs), len(CONDS), 32, len(WINDOWS)), np.nan)
        m = np.zeros((len(recs), len(CONDS)), int)
        for i, rec in enumerate(recs):
            k = keep(rec, pos, thr, chans, measure)
            d = rec[pos + ("_hp" if hp else "")]
            for c, cond in enumerate(CONDS):
                sel = k & (rec["trials"].cond.values == cond)
                m[i, c] = sel.sum()
                if sel.any():
                    a[i, c] = d[sel].mean(0)
        if ref == "mastoids":
            a = a - a[:, :, [A2]] / 2
        amp[pos], n[pos] = a, m
    return amp, n


# ---------------------------------------------------------------- ANOVA
def _contrasts(k):
    return np.linalg.qr(np.column_stack([np.ones(k), np.eye(k)[:, 1:]]))[0][:, 1:]


def anova(data, group=None):
    """Repeated-measures ANOVA of data (participants x Violation x Laterality x Anteriority), with
    a between-participants factor when `group` is given (equal group sizes). Greenhouse-Geisser p.
    Returns the effects that involve Violation, as the paper examines (Methods, paragraph 3)."""
    N = len(data)
    dims = data.shape[1:]
    y = data.reshape(N, -1)
    letters = ["Violation", "Laterality", "Anteriority"]
    labels = np.zeros(N, int) if group is None else np.unique(group, return_inverse=True)[1]
    G = labels.max() + 1
    rows = []
    for r in range(3):
        for extra in itertools.combinations((1, 2), r):
            m = np.ones((1, 1))
            for f, k in enumerate(dims):
                m = np.kron(m, _contrasts(k) if f == 0 or f in extra
                            else np.ones((k, 1)) / np.sqrt(k))
            z = y @ m
            q = z.shape[1]
            means = np.array([z[labels == g].mean(0) for g in range(G)])
            ns = np.bincount(labels)
            assert len(set(ns)) == 1
            err = z - means[labels]
            sse, dfe = (err ** 2).sum(), (N - G) * q
            S = err.T @ err / (N - G)
            eps = np.trace(S) ** 2 / (q * (S ** 2).sum())
            name = " x ".join(["Violation"] + [letters[f] for f in extra])
            todo = [(name, N * (z.mean(0) ** 2).sum(), q)]
            if G > 1:
                todo.append(("Group x " + name,
                             (ns[:, None] * (means - z.mean(0)) ** 2).sum(), (G - 1) * q))
            for nm, ss, df in todo:
                F = (ss / df) / (sse / dfe)
                rows.append(dict(effect=nm, df1=df, df2=dfe, F=F, eps=eps,
                                 p=stats.f.sf(F, df * eps, dfe * eps), eta2p=ss / (ss + sse)))
    return pd.DataFrame(rows).set_index("effect")


def cells(amp, viol, pos, win, sel=None, rows=slice(None)):
    """participants x (control, violation) x laterality x anteriority."""
    a = amp[pos][:, :, :, WKEYS.index(win)]
    if sel is not None:
        a = a[sel]
    g = GRID[rows]
    return np.stack([a[:, CONDS.index(c)][:, g].transpose(0, 2, 1)
                     for c in (CONTROL[viol], viol)], 1)


def diff_sites(amp, viol, pos, win, sites):
    """violation minus control per participant, averaged over sites"""
    a = amp[pos][:, :, :, WKEYS.index(win)][:, :, np.asarray(sites).ravel()].mean(2)
    return a[:, CONDS.index(viol)] - a[:, CONDS.index(CONTROL[viol])]


# ---------------------------------------------------------------- d-prime
def dprime_table(beh, control="own", corr="2N"):
    """beh: rows with sub, cond, bad (judged unacceptable). d' = z(hits) - z(false alarms)."""
    g = beh.groupby(["sub", "cond"]).bad.agg(["sum", "count"])
    k, n = g["sum"].unstack(), g["count"].unstack()

    def z(k, n):
        if corr == "2N":
            r = (k / n).clip(1 / (2 * n), 1 - 1 / (2 * n))
        else:
            r = (k + .5) / (n + 1)
        return stats.norm.ppf(r)
    kc, nc = k.C + k.WC, n.C + n.WC
    out = pd.DataFrame(index=k.index)
    for v in "SADW":
        c = CONTROL[v]
        out[v] = z(k[v], n[v]) - (z(k[c], n[c]) if control == "own" else z(kc, nc))
    hits = sum(k[v] for v in "SADW")
    out["all"] = z(hits, sum(n[v] for v in "SADW")) - z(kc, nc)
    return out


def tukey(d, repeated=True):
    """Tukey tests over the four violation types; d is participants x types (data frame)."""
    y = d.values
    n, k = y.shape
    if repeated:
        r = y - y.mean(1, keepdims=True) - y.mean(0) + y.mean()
        df = (n - 1) * (k - 1)
    else:
        r = y - y.mean(0)
        df = k * (n - 1)
    se = np.sqrt((r ** 2).sum() / df / n)
    out = {}
    for a, b in itertools.combinations(d.columns, 2):
        diff = d[a].mean() - d[b].mean()
        out[a, b] = (diff, stats.studentized_range.sf(abs(diff) / se, k, df))
        out[b, a] = (-diff, out[a, b][1])
    return out
E
cd $TMPDIR/w; uv pip install -q -p v pytest; cat > dev.py <<'E'
import sys,time,pickle,resource; sys.path.insert(0,"entries/emmorey-2025")
import deafread as d
f=d.snapshot_files(); p=d.participants(f)
subs=eval(sys.argv[1]); 
from concurrent.futures import ThreadPoolExecutor as T
with T(8) as ex: ev=dict(zip(subs,ex.map(lambda s:d.read_tsv(f,d.path(s,"events.tsv")),subs)))
t=time.time(); R=d.load_all(f,ev,3,subs)
for r in R: r["group"]=p.group[r["sub"]]
print(time.time()-t, resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
pickle.dump((R,ev,p),open(sys.argv[2],"wb"))
E
v/bin/python dev.py "[9,35,42]" t.pkl
cat > val.py <<'E'
import sys; sys.path.insert(0,"entries/emmorey-2025")
import deafread as d,numpy as np,pandas as pd
from statsmodels.stats.anova import AnovaRM
r=np.random.default_rng(0); x=r.normal(size=(12,2,3,5)).cumsum(3)+r.normal(size=(12,1,1,1))
i=pd.MultiIndex.from_product([range(12),range(2),range(3),range(5)],names="svla").to_frame(index=False); i["y"]=x.ravel()
print(AnovaRM(i,"y","s",["v","l","a"]).fit().anova_table); print(d.anova(x))
g=np.repeat([0,1],6); print(d.anova(x,g))
z=(x[:,1]-x[:,0]).mean((1,2)); from scipy import stats; print(stats.ttest_ind(z[:6],z[6:])[0]**2)
import itertools
from statsmodels.stats.multicomp import pairwise_tukeyhsd
y=pd.DataFrame(r.normal(size=(10,4))+[0,.5,1,2],columns=list("SADW")); print(pairwise_tukeyhsd(y.values.ravel(),np.tile(list("SADW"),10)).pvalues, {k:round(v[1],4) for k,v in d.tukey(y,False).items()})
E
v/bin/python val.py
```

```
Exit code 1
5.321159839630127 1.665452
Traceback (most recent call last):
  File "/tmp/claude-1001/w/val.py", line 5, in <module>
    i=pd.MultiIndex.from_product([range(12),range(2),range(3),range(5)],names="svla").to_frame(index=False); i["y"]=x.ravel()
      ~~~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/claude-1001/w/v/lib/python3.13/site-packages/pandas/core/indexes/multi.py", line 688, in from_product
    return cls(levels, codes, sortorder=sortorder, names=names)
  File "/tmp/claude-1001/w/v/lib/python3.13/site-packages/pandas/core/indexes/multi.py", line 344, in __new__
    result._set_names(names)
    ~~~~~~~~~~~~~~~~~^^^^^^^
  File "/tmp/claude-1001/w/v/lib/python3.13/site-packages/pandas/core/indexes/multi.py", line 1747, in _set_names
    raise ValueError("Names should be list-like for a MultiIndex")
ValueError: Names should be list-like for a MultiIndex
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -i 's/names="svla"/names=list("svla")/' val.py; v/bin/python val.py; time v/bin/python dev.py "list(range(1,63))" all.pkl; ls -la *.pkl
```

```
F Value  Num DF  Den DF    Pr > F
v      1.553153     1.0    11.0  0.238559
l      0.892345     2.0    22.0  0.424011
a      0.895028     4.0    44.0  0.475032
v:l    0.010583     2.0    22.0  0.989478
v:a    1.329552     4.0    44.0  0.273989
l:a    0.405842     8.0    88.0  0.914459
v:l:a  1.278708     8.0    88.0  0.264931
                                      df1  df2  ...         p     eta2p
effect                                          ...                    
Violation                               1   11  ...  0.238559  0.123726
Violation x Laterality                  2   22  ...  0.988485  0.000961
Violation x Anteriority                 4   44  ...  0.285045  0.107835
Violation x Laterality x Anteriority    8   88  ...  0.295449  0.104140

[4 rows x 6 columns]
                                              df1  df2  ...         p     eta2p
effect                                                  ...                    
Violation                                       1   10  ...  0.194323  0.162169
Group x Violation                               1   10  ...  0.083016  0.270527
[... 21 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > c1.py <<'E'
import sys,pickle; sys.path.insert(0,"entries/emmorey-2025")
import deafread as d,numpy as np,pandas as pd
R,ev,p=pickle.load(open("all.pkl","rb"))
# word response alignment: per half and after pause vs mean of others, Cz & O avg
def sig(e): return np.concatenate([e[50:350,c]-e[50:350,c].mean() for c in (4,3,26,11,31)])
def lag(e,T):
    best=[]
    for L in range(-50,51,1):
        a=np.concatenate([e[50+L:350+L,c]-e[50+L:350+L,c].mean() for c in (4,3,26,11,31)]); best.append(np.corrcoef(a,T)[0,1])
    return (np.argmax(best)-50)*2,max(best),best[50]
A=np.array([ (r["word"][0]+r["word"][1])/2 for r in R])
for i,r in enumerate(R):
    T=sig(np.delete(A,i,0).mean(0)); o=[lag(e,T) for e in (*r["word"],r["word_pause"])]
    lowch=[d.CHANNELS[c] for c in range(32) if r["std"][c]<2]; hi=[d.CHANNELS[c]+":%d"%r["std"][c] for c in d.SCALP if r["std"][c]>80]
    print(r["sub"],[(a,round(b,2),round(c,2)) for a,b,c in o],"pause %.0f"%r["pause_s"],"eye %.0f %.0f"%tuple(r["eye"]),lowch,hi,"stdLE %.0f HE %.0f"%(r["std"][0],r["std"][1]), "max %.0f"%r["max"].max())
E
cat > c2.py <<'E'
import sys,pickle; sys.path.insert(0,"entries/emmorey-2025")
import deafread as d,numpy as np
R,ev,p=pickle.load(open("all.pkl","rb"))
for nm,ch in (("eye",d.EYE),("eye+scalp",d.EYE+d.SCALP)):
  for m in ("abs","ptp"):
    t=d.calibrate(R,ch,m); r=d.reject_rates(R,t,ch,m); rf=d.reject_rates(R,t,ch,m,"final")
    print(nm,m,t,{g:(v.mean().round(1),v.max().round(0),np.sort(v)[-6:].round(0)) for g,v in r.items()},{g:v.mean().round(1) for g,v in rf.items()})
    a,n=d.averages(R,t,ch,m); print(" min trials",{k:(v.min(),v.min(0)) for k,v in n.items()})
    for x in (75,100,150): print("   ",x,{g:v.mean().round(1) for g,v in d.reject_rates(R,x,ch,m).items()})
E
cat > c3.py <<'E'
import sys; sys.argv=["x"]; exec(open("val.py").read().split("import itertools")[0].replace("print(d.anova(x))","print(d.anova(x).F)"))
E
v/bin/python c1.py & v/bin/python c2.py > c2.txt & v/bin/python c3.py > c3.txt & wait; cat c2.txt; grep -A6 effect c3.txt | head -8
```

```
1 [(np.int64(2), np.float64(0.52), np.float64(0.52)), (np.int64(6), np.float64(0.68), np.float64(0.67)), (np.int64(8), np.float64(0.65), np.float64(0.63))] pause 16 eye 28 30 [] [] stdLE 20 HE 18 max 432
2 [(np.int64(12), np.float64(0.11), np.float64(0.09)), (np.int64(6), np.float64(0.37), np.float64(0.36)), (np.int64(0), np.float64(0.25), np.float64(0.25))] pause 89 eye 84 103 [] [] stdLE 38 HE 41 max 655
3 [(np.int64(-12), np.float64(0.74), np.float64(0.7)), (np.int64(-8), np.float64(0.66), np.float64(0.64)), (np.int64(-8), np.float64(0.69), np.float64(0.67))] pause 33 eye 40 76 [] ['F4:94'] stdLE 53 HE 31 max 1469
4 [(np.int64(-2), np.float64(0.56), np.float64(0.56)), (np.int64(-4), np.float64(0.62), np.float64(0.62)), (np.int64(-6), np.float64(0.56), np.float64(0.55))] pause 83 eye 42 146 [] [] stdLE 43 HE 42 max 945
5 [(np.int64(-6), np.float64(0.67), np.float64(0.66)), (np.int64(-6), np.float64(0.7), np.float64(0.7)), (np.int64(-4), np.float64(0.7), np.float64(0.69))] pause 42 eye 53 186 [] ['Fp1:93', 'Fpz:328', 'Fp2:104'] stdLE 46 HE 41 max 3988
6 [(np.int64(2), np.float64(0.45), np.float64(0.45)), (np.int64(18), np.float64(0.51), np.float64(0.49)), (np.int64(6), np.float64(0.45), np.float64(0.45))] pause 35 eye 174 194 [] [] stdLE 55 HE 43 max 953
7 [(np.int64(2), np.float64(0.44), np.float64(0.44)), (np.int64(2), np.float64(0.5), np.float64(0.5)), (np.int64(2), np.float64(0.37), np.float64(0.37))] pause 22 eye 104 177 [] ['Fp1:88', 'Fpz:86', 'Fp2:112'] stdLE 44 HE 32 max 855
8 [(np.int64(-4), np.float64(0.42), np.float64(0.41)), (np.int64(-2), np.float64(0.7), np.float64(0.7)), (np.int64(-4), np.float64(0.68), np.float64(0.67))] pause 94 eye 219 232 [] ['Fp1:599', 'Fpz:306', 'Fp2:120'] stdLE 140 HE 60 max 6415
9 [(np.int64(14), np.float64(0.78), np.float64(0.72)), (np.int64(12), np.float64(0.69), np.float64(0.65)), (np.int64(14), np.float64(0.72), np.float64(0.66))] pause 118 eye 36 107 [] [] stdLE 41 HE 32 max 713
10 [(np.int64(50), np.float64(0.44), np.fl
[... 81 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/emmorey-2025; python3 - <<'E'
s=open("deafread.py").read()
a=s.index("def word_average("); b=s.index("def process(")
s=s[:a]+'''def word_average(z, on, ok_abs=100):
    """Average response to words in the 800 ms between word onsets, over epochs without artifact
    (all channels within 100 uV after the 1 to 15 Hz filter). Returns samples x channels, n."""
    e = [z[o:o + 400] for o in on if o + 400 <= len(z)]
    e = [k for k in e if np.abs(k).max() < ok_abs]
    if not e:
        return np.full((400, z.shape[1]), np.nan, "f4"), 0
    m = np.mean(e, 0)
    return m - m.mean(0), len(e)


'''+s[b:]
a=s.index("    out[\"word\"] = ["); b=s.index("    blink = []")
s=s[:a]+'''    z = _filt(y, "highpass", 1)              # clock check only
    third = np.array_split(words, 3)
    out["word"] = [word_average(z, k) for k in third]
    gap = np.diff(tr.crit)
    out["pause_s"] = gap.max() / FS
    out["word_pause"] = word_average(z, words[words >= tr.crit.values[gap.argmax() + 1]])
'''+s[b:]
s=s.replace("# clock checks: response to every word, split at the middle of the session, and eye activity","# clock checks: response to every word, by thirds of the session and after the longest pause,\n    # and eye activity")
s=s.replace('''def load_all(files, events, workers=3, subs=None):
    subs = subs or sorted(events)
    with cf.ThreadPoolExecutor(workers) as ex:
        return list(ex.map(lambda s: process(files, s, events[s]), subs))
''','''def load_all(files, events, workers=4, subs=None):
    """Four processes, each holding one recording (about 150 MB) and its filtered copies."""
    subs = subs or sorted(events)
    with cf.ProcessPoolExecutor(workers) as ex:
        return list(ex.map(process, [files] * len(subs), subs, [events[s] for s in subs]))


def lag_check(recs):
    """For each recording and part of the session, the shift (ms, circular over the 800 ms between
    words) at which its word response best matches the mean of the other recordings."""
    chans = SCALP
    norm = lambda m: (m[:, chans] - m[:, chans].mean(1, keepdims=True))
    full = {r["sub"]: norm(np.nanmean([m for m, n in r["word"]], 0)) for r in recs}
    full = {s: m / np.linalg.norm(m) for s, m in full.items()}
    rows = []
    for r in recs:
        t = np.mean([m for s, m in full.items() if s != r["sub"]], 0)
        parts = r["word"] + [(np.nanmean([m for m, n in r["word"]], 0),
                              sum(n for m, n in r["word"])), r["word_pause"]]
        row = dict(sub=r["sub"])
        for nm, (m, n) in zip(("third1", "third2", "third3", "all", "after pause"), parts):
            m = norm(m)
            c = [np.corrcoef(np.roll(m, -k, 0).ravel(), t.ravel())[0, 1] for k in range(-200, 200)]
            k = int(np.argmax(c))
            row.update({f"{nm} lag": (k - 200) * 2, f"{nm} r": c[k], f"{nm} r0": c[200],
                        f"{nm} n": n})
        rows.append(row)
    return pd.DataFrame(rows).set_index("sub")
''')
open("deafread.py","w").write(s)
E
cd $TMPDIR/w; sed -i 's/R=d.load_all(f,ev,3,subs)/R=d.load_all(f,ev,4,subs)/; s/^import sys,time/import os;os.environ["OMP_NUM_THREADS"]="1"\nimport sys,time/' dev.py
time v/bin/python dev.py "list(range(1,63))" all.pkl; cat > c4.py <<'E'
import sys,pickle; sys.path.insert(0,"entries/emmorey-2025")
import deafread as d,pandas as pd
R,ev,p=pickle.load(open("all.pkl","rb")); t=d.lag_check(R); print(t[[c for c in t if not c.endswith(" n")]].round(2).to_string(header=[c.replace("third","t").replace("after pause","ap") for c in t if not c.endswith(" n")])); print(t["all n"].min())
E
time v/bin/python c4.py
```

```
91.11391162872314 0.214264

real	1m33.834s
user	4m22.678s
sys	0m36.493s
    t1 lag  t1 r t1 r0 t2 lag  t2 r t2 r0 t3 lag  t3 r t3 r0 all lag all r all r0 ap lag  ap r ap r0
sub                                                                                                 
1        4  0.58  0.57      6  0.64  0.63      8  0.64  0.62       6  0.64   0.63     10  0.64  0.60
2        4  0.38  0.38      4  0.42  0.42      6  0.50  0.49       6  0.45   0.44      6  0.49  0.48
3      -16  0.73  0.64    -10  0.66  0.62    -12  0.68  0.61     -12  0.72   0.65    -10  0.69  0.64
4        4  0.57  0.57      0  0.59  0.59      2  0.63  0.63       2  0.61   0.61      0  0.61  0.61
5      -12  0.53  0.50    -18  0.58  0.50    -14  0.52  0.48     -16  0.56   0.51    -14  0.56  0.51
6        6  0.34  0.34     12  0.36  0.34     12  0.42  0.40      10  0.38   0.37     12  0.40  0.38
7       -4  0.44  0.44     -4  0.50  0.49     -2  0.57  0.57      -4  0.52   0.52     -2  0.54  0.54
8       -8  0.57  0.54     -6  0.69  0.67     -4  0.69  0.68      -6  0.67   0.65     -6  0.70  0.69
9       10  0.79  0.76     12  0.74  0.69     10  0.75  0.71      10  0.77   0.73      8  0.76  0.73
10      50  0.58  0.08     60  0.58 -0.01     56  0.59  0.08      56  0.60   0.05     56  0.59  0.07
11       4  0.42  0.42      2  0.49  0.49      2  0.51  0.51       2  0.48   0.48      0  0.51  0.51
12      26  0.66  0.55     26  0.64  0.53     28  0.62  0.50      26  0.65   0.53     28  0.64  0.52
13     -14  0.70  0.64     -6  0.72  0.70     -8  0.66  0.64     -10  0.71   0.68     -8  0.68  0.66
[... 55 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/emmorey-2025; python3 - <<'E'
s=open("deafread.py").read()
old=s[s.index("    for r in recs:\n        t = np.mean([m for s, m in full"):s.index("    return pd.DataFrame(rows).set_index(\"sub\")\n")]
new='''    total = sum(full.values())
    for r in recs:
        t = total - full[r["sub"]]
        ft = np.conj(np.fft.rfft((t - t.mean()) / (t.std() * t.size), axis=0))
        parts = r["word"] + [(np.nanmean([m for m, n in r["word"]], 0),
                              sum(n for m, n in r["word"])), r["word_pause"]]
        row = dict(sub=r["sub"])
        for nm, (m, n) in zip(("third1", "third2", "third3", "all", "after pause"), parts):
            m = norm(m)
            # correlation over channels and time at every circular shift
            c = np.fft.irfft(np.fft.rfft((m - m.mean()) / m.std(), axis=0) * ft, 400, 0).sum(1)
            k = int(np.argmax(c))
            row.update({f"{nm} lag": ((k + 200) % 400 - 200) * 2, f"{nm} r": c[k],
                        f"{nm} r0": c[0], f"{nm} n": n})
        rows.append(row)
'''
s=s.replace(old,new); open("deafread.py","w").write(s)
E
cat > criteria.py <<'E'
"""The criteria of claims/emmorey-2025.yaml as code, one function per claim that has readings.

Each function takes an analysis under one reading (`ERP` or a d-prime table) and returns the
outcome the criterion gives and the numbers it rests on. Only criteria are here; how the
amplitudes and d-primes are made is in deafread.py.
"""
import functools

import numpy as np
import pandas as pd
from scipy import stats

import deafread as dr

R, P, N = "reproduced", "partially_reproduced", "not_reproduced"
A = .05


class ERP:
    """Averages under one reading, with the ANOVAs the paper runs on them."""

    def __init__(self, recs, scores, thr, chans, measure="abs", ref="left", hp=False,
                 final="N400"):
        self.amp, self.n = dr.averages(recs, thr, chans, measure, ref, hp)
        self.group = np.array([r["group"] for r in recs])
        self.scores = scores
        self.final = final                     # window at the final word

    def window(self, pos, win):
        return self.final if pos == "final" else win

    @functools.lru_cache(None)
    def anova(self, viol, pos, win, group=None, posterior=False):
        """group None: the group ANOVA. Otherwise the within-group ANOVA."""
        sel = None if group is None else self.group == group
        d = dr.cells(self.amp, viol, pos, self.window(pos, win), sel,
                     slice(2, None) if posterior else slice(None))
        return dr.anova(d, self.group if group is None else None)

    def diff(self, viol, pos, win, group=None, sites=dr.GRID):
        """mean violation minus control, uV"""
        d = dr.diff_sites(self.amp, viol, pos, self.window(pos, win), sites)
        return d.mean() if group is None else d[self.group == group].mean()

    def corr(self, viol, pos, win, group):
        d = dr.diff_sites(self.amp, viol, pos, self.window(pos, win), dr.CP9)
        g = self.group == group
        return stats.pearsonr(d[g], self.scores[g])


V, VL, VA, VLA = ("Violation", "Violation x Laterality", "Violation x Anteriority",
                  "Violation x Laterality x Anteriority")
LEFT, RIGHT, FRONT = dr.GRID[:, 0], dr.GRID[:, 2], dr.GRID[:2]
D, H = "deaf", "hearing"


def f(t, e):
    r = t.loc[e]
    return f"{e} F({r.df1},{r.df2}) = {r.F:.2f}, p = {r.p:.4f}"


def group_main(viol, pos, win, sign):
    def test(e):
        t = e.anova(viol, pos, win)
        d = e.diff(viol, pos, win)
        return (R if t.p[V] < A and sign * d > 0 else N,
                f"{f(t, V)}; difference {d:+.2f} uV (deaf {e.diff(viol, pos, win, D):+.2f}, "
                f"hearing {e.diff(viol, pos, win, H):+.2f})")
    return test


def none_significant(viol, pos, win, group=None, only=None):
    def test(e):
        t = e.anova(viol, pos, win, group)
        if only:
            t = t[[only(i) for i in t.index]]
        low = t.p.idxmin()
        gs = [group] if group else [D, H]
        return (N if (t.p < A).any() else R,
                f"smallest p: {f(t, low)}; significant: {list(t.index[t.p < A]) or 'none'}; "
                "difference " + ", ".join(f"{g} {e.diff(viol, pos, win, g):+.2f}" for g in gs)
                + " uV")
    return test


def semantic_group(e):
    t = e.anova("S", "crit", "N400")
    d, h = e.diff("S", "crit", "N400", D), e.diff("S", "crit", "N400", H)
    gv, gvl = "Group x " + V, "Group x " + VL
    o = N if d >= h else R if t.p[gv] < A else P if t.p[gvl] < A else N
    return o, f"{f(t, gv)}; {f(t, gvl)}; difference deaf {d:+.2f}, hearing {h:+.2f} uV"


def deaf_n400(viol, inter):
    def test(e):
        t = e.anova(viol, "crit", "N400", D)
        a, cp, fr = (e.diff(viol, "crit", "N400", D, s) for s in (dr.GRID, dr.CP9, dr.FRONT6))
        main = t.p[V] < A and a < 0
        rest = all(t.p[i] < A for i in inter) and cp < fr
        return (R if main and rest else P if main else N,
                "; ".join(f(t, i) for i in [V] + inter)
                + f"; difference {a:+.2f}, central-posterior {cp:+.2f}, other six {fr:+.2f} uV")
    return test


def control_group(sites):
    def test(e):
        a = e.amp["crit"][:, 0, :, 0][:, np.ravel(sites)].mean(1)
        r = stats.ttest_ind(a[e.group == D], a[e.group == H])
        return (R if r.pvalue >= A else N,
                f"deaf {a[e.group == D].mean():+.2f}, hearing {a[e.group == H].mean():+.2f} uV, "
                f"t(60) = {r.statistic:.2f}, p = {r.pvalue:.4f}")
    return test


def semantic_p600_hearing(e):
    t, h = e.anova("S", "crit", "P600"), e.anova("S", "crit", "P600", H)
    r, l = (e.diff("S", "crit", "P600", H, s) for s in (RIGHT, LEFT))
    hear = h.p[VL] < A and r > l
    o = R if hear and t.p["Group x " + VL] < A else P if hear else N
    return o, (f"{f(t, 'Group x ' + VL)}; hearing {f(h, VL)}; hearing right {r:+.2f}, left "
               f"{l:+.2f} uV; main effect p = {t.p[V]:.4f}")


def agreement_p600_group(e):
    t = e.anova("A", "crit", "P600")
    d, h = e.diff("A", "crit", "P600", D), e.diff("A", "crit", "P600", H)
    return (R if t.p["Group x " + V] < A and h > d else N,
            f"{f(t, 'Group x ' + V)}; {f(t, V)}; difference deaf {d:+.2f}, hearing {h:+.2f} uV")


def within_main(viol, win, group):
    def test(e):
        t = e.anova(viol, "crit", win, group)
        d = e.diff(viol, "crit", win, group)
        i = t.p.drop(V)
        return (R if t.p[V] < A and d > 0 else N,
                f"{f(t, V)}; difference {d:+.2f} uV; interactions p " +
                ", ".join(f"{x:.4f}" for x in i))
    return test


def double_n400_hearing(e):
    t = e.anova("D", "crit", "N400", H)
    cp, fr = (e.diff("D", "crit", "N400", H, s) for s in (dr.CP9, dr.FRONT6))
    return (R if t.p[VA] < A and cp < 0 and cp < fr else N,
            f"{f(t, VA)}; central-posterior {cp:+.2f}, other six {fr:+.2f} uV")


def double_p600_group(e):
    t = e.anova("D", "crit", "P600")
    d, h = e.diff("D", "crit", "P600", D), e.diff("D", "crit", "P600", H)
    gv, gvl = "Group x " + V, "Group x " + VL
    o = N if h <= d else R if t.p[gv] < A else P if t.p[gvl] < A else N
    return o, (f"{f(t, gv)}; {f(t, gvl)}; {f(t, V)}; difference deaf {d:+.2f}, hearing "
               f"{h:+.2f} uV")


def right_negativity(viol, win, effect):
    def test(e):
        t = e.anova(viol, "crit", win, D)
        r, l = (e.diff(viol, "crit", win, D, s) for s in (RIGHT, LEFT))
        return (R if t.p[effect] < A and r < 0 and r < l else N,
                f"{f(t, effect)}; right {r:+.2f}, left {l:+.2f} uV")
    return test


def double_p600_hearing(e):
    t, n = e.anova("D", "crit", "P600", H), e.anova("D", "crit", "P600", H, True)
    d = e.diff("D", "crit", "P600", H, dr.CP9)
    main = n.p[V] < A and d > 0
    none = not (t.p < A).any()
    return (R if main and none else P if main else N,
            f"nine sites {f(n, V)}, difference {d:+.2f} uV, interactions p " +
            ", ".join(f"{x:.4f}" for x in n.p.drop(V)) +
            "; 15 sites p " + ", ".join(f"{x:.4f}" for x in t.p))


def word_order_p600(e):
    t = e.anova("W", "crit", "P600")
    d = e.diff("W", "crit", "P600")
    g = t.p[[i for i in t.index if i.startswith("Group")]]
    main = t.p[V] < A and d > 0
    return (N if not main else P if (g < A).any() else R,
            f"{f(t, V)}; difference {d:+.2f} uV; Group interactions p " +
            ", ".join(f"{x:.4f}" for x in g))


def word_order_p600_hearing(e):
    t = e.anova("W", "crit", "P600", H)
    a, cp, fr = (e.diff("W", "crit", "P600", H, s) for s in (dr.GRID, dr.CP9, dr.FRONT6))
    main = t.p[V] < A and a > 0
    return (R if main and t.p[VA] < A and cp > fr else P if main else N,
            f"{f(t, V)}; {f(t, VA)}; difference {a:+.2f}, central-posterior {cp:+.2f}, other six "
            f"{fr:+.2f} uV")


def final_group(e):
    low, bad = [], []
    for v in "SADW":
        t = e.anova(v, "final", "N400")
        g = t.p[[i for i in t.index if i.startswith("Group")]]
        low.append(f"{dr.NAMES[v]} p from {g.min():.4f} (deaf {e.diff(v, 'final', 'N400', D):+.2f}"
                   f", hearing {e.diff(v, 'final', 'N400', H):+.2f} uV)")
        bad += [f"{dr.NAMES[v]}: {i} p = {g[i]:.4f}" for i in g.index[g < A]]
    return N if bad else R, "; ".join(low) + "; significant: " + (", ".join(bad) or "none")


CRIT5 = [("S", "N400"), ("A", "P600"), ("D", "N400"), ("D", "P600"), ("W", "P600")]


def corr_none(pairs, pos, groups):
    def test(e):
        out, bad = [], False
        for g in groups:
            for v, w in pairs:
                r = e.corr(v, pos, w, g)
                bad |= r.pvalue < A
                out.append(f"{g} {dr.NAMES[v]} {w} r = {r.statistic:+.3f} (p = {r.pvalue:.3f})")
        return N if bad else R, "; ".join(out)
    return test


def corr_semantic(e):
    r = e.corr("S", "crit", "N400", H)
    return (R if r.statistic > 0 and r.pvalue < A else N,
            f"r = {r.statistic:+.3f}, p = {r.pvalue:.4f}")


def corr_p600(e):
    d, a = e.corr("D", "crit", "P600", H), e.corr("A", "crit", "P600", H)
    k = (d.statistic > 0 and d.pvalue < A) + (a.statistic > 0 and a.pvalue < .1)
    return ([N, P, R][k], f"double r = {d.statistic:+.3f}, p = {d.pvalue:.4f}; agreement r = "
            f"{a.statistic:+.3f}, p = {a.pvalue:.4f}")


# claim: (test, does it use the final word)
TESTS = {
    "fig4-semantic-n400": (group_main("S", "crit", "N400", -1), False),
    "fig4-semantic-n400-group-interaction": (semantic_group, False),
    "fig4a-semantic-n400-deaf": (deaf_n400("S", [VL, VA]), False),
    "fig4b-semantic-n400-hearing-trend": (none_significant("S", "crit", "N400", H), False),
    "fig4b-semantic-p600-hearing-right": (semantic_p600_hearing, False),
    "fig4a-semantic-p600-deaf-none": (none_significant("S", "crit", "P600", D), False),
    "fig4cd-semantic-final-n400": (group_main("S", "final", "N400", -1), True),
    "fig5-agreement-n400-none": (none_significant("A", "crit", "N400"), False),
    "fig5-agreement-p600-group-interaction": (agreement_p600_group, False),
    "fig5b-agreement-p600-hearing": (within_main("A", "P600", H), False),
    "fig5a-agreement-p600-deaf-none": (none_significant("A", "crit", "P600", D), False),
    "fig5cd-agreement-final-n400": (group_main("A", "final", "N400", -1), True),
    "fig6-double-n400": (group_main("D", "crit", "N400", -1), False),
    "fig6a-double-n400-deaf": (deaf_n400("D", [VLA]), False),
    "fig6b-double-n400-hearing": (double_n400_hearing, False),
    "fig6-double-p600-group-interaction": (double_p600_group, False),
    "fig6a-double-p600-deaf-right-negativity": (right_negativity("D", "P600", VLA), False),
    "fig6b-double-p600-hearing-posterior": (double_p600_hearing, False),
    "fig6cd-double-final-n400": (group_main("D", "final", "N400", -1), True),
    "fig7a-word-order-n400-deaf-right": (right_negativity("W", "N400", VL), False),
    "fig7b-word-order-n400-hearing-none": (
        none_significant("W", "crit", "N400", H, lambda i: i != V), False),
    "fig7-word-order-p600": (word_order_p600, False),
    "fig7a-word-order-p600-deaf": (within_main("W", "P600", D), False),
    "fig7b-word-order-p600-hearing": (word_order_p600_hearing, False),
    "fig7cd-word-order-final-n400": (group_main("W", "final", "N400", -1), True),
    "final-word-n400-no-group-difference": (final_group, True),
    "table5-deaf-erp-reading-none": (corr_none(CRIT5, "crit", [D]), False),
    "table5-hearing-semantic-n400-reading": (corr_semantic, False),
    "table5-hearing-p600-reading": (corr_p600, False),
    "table5-final-word-reading-none": (
        corr_none([(v, "N400") for v in "SADW"], "final", [D, H]), True),
}


# ---------------------------------------------------------------- behaviour
def ttest1(x, y, hearing_higher=True):
    """hearing against deaf: t(60), one-tailed p in the direction hearing higher, two-tailed p"""
    r = stats.ttest_ind(x, y)
    return r.statistic, stats.t.sf(r.statistic, 60), r.pvalue


def dprime_group(d, g):
    k, out = 0, []
    for c in ("S", "D", "W", "all"):
        t, p1, p2 = ttest1(d[c][g == H], d[c][g == D])
        k += p1 < A
        out.append(f"{dr.NAMES.get(c, 'overall')} {d[c][g == D].mean():.2f} against "
                   f"{d[c][g == H].mean():.2f}, t = {t:.2f}, p = {p1:.4f} (two-tailed {p2:.4f})")
    return R if k == 4 else P if k >= 2 else N, "; ".join(out)


def dprime_agreement(d, g):
    t, p1, p2 = ttest1(d["A"][g == H], d["A"][g == D])
    return R if p1 >= A else N, (f"deaf {d['A'][g == D].mean():.2f}, hearing "
                                 f"{d['A'][g == H].mean():.2f}, t = {t:.2f}, p = {p1:.4f} "
                                 f"(two-tailed {p2:.4f})")


def _tk(d, g, rep):
    return {k: dr.tukey(d.loc[g == k, list("SADW")], rep) for k in (D, H)}


def _pairs(t, pairs):
    return "; ".join(f"{g} {dr.NAMES[a]} minus {dr.NAMES[b]} {t[g][a, b][0]:+.2f}, "
                     f"p = {t[g][a, b][1]:.4f}" for g, a, b in pairs)


def tk_lowest(d, g, rep):
    t = _tk(d, g, rep)
    ok = {k: all(t[k]["A", v][0] < 0 and t[k]["A", v][1] < A for v in "SDW") for k in (D, H)}
    return (R if all(ok.values()) else P if any(ok.values()) else N,
            _pairs(t, [(k, "A", v) for k in (D, H) for v in "SDW"]))


def tk_same(d, g, rep):
    t = _tk(d, g, rep)
    pr = [(D, "S", "D"), (H, "S", "D"), (D, "W", "S"), (D, "W", "D")]
    return N if any(t[k][a, b][1] < A for k, a, b in pr) else R, _pairs(t, pr)


def tk_word_order(d, g, rep):
    t = _tk(d, g, rep)
    pr = [(H, "W", "S"), (H, "W", "D")]
    k = sum(t[g_][a, b][1] < A and t[g_][a, b][0] > 0 for g_, a, b in pr)
    return [N, P, R][k], _pairs(t, pr)


def dcorr(types, kind):
    def test(d, g, wj):
        r = {(k, c): stats.pearsonr(d[c][g == k], wj[g == k]) for c in types for k in (D, H)}
        txt = "; ".join(f"{k} {dr.NAMES.get(c, 'overall')} r = {v.statistic:+.3f}, "
                        f"p = {v.pvalue:.4f}" for (k, c), v in r.items())
        sig = {k: v.pvalue < A for k, v in r.items()}
        if kind == "all":
            n = sum(sig[k] and r[k].statistic > 0 for k in r)
            return R if n == 6 else P if n >= 3 else N, txt
        if kind == "none":
            return N if any(sig.values()) else R, txt
        deaf = sig[D, "W"] and r[D, "W"].statistic > 0
        return (N if not deaf else P if sig[H, "W"] else R), txt
    return test


DTESTS = {"fig3-hearing-better-dprime": dprime_group,
          "fig3-agreement-dprime-no-group-difference": dprime_agreement}
TUKEY = {"dprime-agreement-lowest": tk_lowest,
         "dprime-semantic-double-no-difference": tk_same,
         "dprime-hearing-word-order-highest": tk_word_order}
DCORR = {"table4-reading-dprime-semantic-double-overall": dcorr(["S", "D", "all"], "all"),
         "table4-reading-dprime-agreement-none": dcorr(["A"], "none"),
         "table4-reading-dprime-word-order-deaf-only": dcorr(["W"], "deaf")}


def table(rows):
    """rows of (reading, (outcome, numbers)) printed one reading per paragraph"""
    for name, (o, txt) in rows:
        print(f"[{name}] {o.replace('_', ' ')}\n    {txt}")
    return pd.Series({n: o for n, (o, _) in rows})
E
sed -i 's/^WINDOWS = /FRONT6 = GRID[:2].ravel()                 # the other six\nWINDOWS = /' deafread.py; sed -i 's/^LEFT, RIGHT, FRONT = .*/LEFT, RIGHT = dr.GRID[:, 0], dr.GRID[:, 2]/' criteria.py
cat > $TMPDIR/w/res.py <<'E'
import sys,pickle; sys.path.insert(0,"entries/emmorey-2025")
import deafread as dr,criteria as c,numpy as np,pandas as pd,time
t0=time.time()
recs,ev,p=pickle.load(open("all.pkl","rb")); wj=p.WJ_passage_score.values.astype(float); g=p.group.values
b=pd.concat([r["trials"].assign(sub=r["sub"]) for r in recs]); b=b[b.resp>0]; b["bad"]=b.resp==252
for ctl in("own","pooled"):
  for co in("2N","loglin"):
    d=dr.dprime_table(b,ctl,co); print("##",ctl,co)
    for k,f in c.DTESTS.items(): print(k,*f(d,g))
    for k,f in c.DCORR.items(): print(k,*f(d,g,wj))
    for rep in(True,False):
      for k,f in c.TUKEY.items(): print(k,rep,*f(d,g,rep))
S={"eye":(dr.calibrate(recs,dr.EYE),dr.EYE),"all":(dr.calibrate(recs,dr.EYE+dr.SCALP),dr.EYE+dr.SCALP)}
O={}
E={}
for a in("all","eye"):
  for ref in("left","mastoids"):
    for w in("N400","N400r"): E[a,ref,w]=c.ERP(recs,wj,*S[a],ref=ref,final=w)
E["all120ptp","left","N400"]=c.ERP(recs,wj,dr.calibrate(recs,S["all"][1],"ptp"),S["all"][1],"ptp")
E["all75","left","N400"]=c.ERP(recs,wj,75,S["all"][1]); E["all150","left","N400"]=c.ERP(recs,wj,150,S["all"][1])
E["none","left","N400"]=c.ERP(recs,wj,None,S["all"][1]); E["all_hp","left","N400"]=c.ERP(recs,wj,*S["all"],hp=True)
for k,(t,fin) in c.TESTS.items():
    print("\n==",k)
    for n,e in E.items():
        if n[2]=="N400r" and not fin: continue
        o,x=t(e); O.setdefault(k,{})["/".join(n)]=o[:3]; print("  ",n,o,"|",x)
print(pd.DataFrame(O).T.to_string()); print(time.time()-t0)
E
cd $TMPDIR/w; v/bin/python res.py > res.txt; head -c 9000 res.txt; echo; echo; tail -34 res.txt
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/w/res.py", line 26, in <module>
    o,x=t(e); O.setdefault(k,{})["/".join(n)]=o[:3]; print("  ",n,o,"|",x)
        ~^^^
  File "entries/emmorey-2025/criteria.py", line 233, in corr_p600
    return ([N, P, R][k], f"double r = {d.statistic:+.3f}, p = {d.pvalue:.4f}; agreement r = "
            ~~~~~~~~~^^^
TypeError: list indices must be integers or slices, not numpy.bool
## own 2N
fig3-hearing-better-dprime reproduced semantic 2.10 against 2.72, t = 2.61, p = 0.0057 (two-tailed 0.0113); double 2.47 against 2.86, t = 1.70, p = 0.0468 (two-tailed 0.0935); word order 2.74 against 3.42, t = 2.81, p = 0.0034 (two-tailed 0.0067); overall 1.92 against 2.43, t = 2.69, p = 0.0046 (two-tailed 0.0092)
fig3-agreement-dprime-no-group-difference not_reproduced deaf 0.79, hearing 1.27, t = 1.70, p = 0.0471 (two-tailed 0.0943)
table4-reading-dprime-semantic-double-overall reproduced deaf semantic r = +0.582, p = 0.0006; hearing semantic r = +0.640, p = 0.0001; deaf double r = +0.560, p = 0.0011; hearing double r = +0.652, p = 0.0001; deaf overall r = +0.630, p = 0.0001; hearing overall r = +0.599, p = 0.0004
table4-reading-dprime-agreement-none not_reproduced deaf agreement r = +0.203, p = 0.2746; hearing agreement r = +0.452, p = 0.0106
table4-reading-dprime-word-order-deaf-only reproduced deaf word order r = +0.628, p = 0.0002; hearing word order r = +0.351, p = 0.0530
dprime-agreement-lowest True reproduced deaf agreement minus semantic -1.30, p = 0.0000; deaf agreement minus double -1.68, p = 0.0000; deaf agreement minus word order -1.95, p = 0.0000; hearing agreement minus semantic -1.44, p = 0.0000; hearing agreement minus double -1.58, p = 0.0000; hearing agreement minus word order -2.15, p = 0.0000
dprime-semantic-double-no-difference True not_reproduced deaf semantic minus double -0.37, p = 0.2704; hearing semantic minus double -0.14, p = 0.6549; deaf word order minus semantic +0.64, p = 0.0121; deaf word order min
[... 72 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/emmorey-2025; sed -i 's/    k = (d.statistic > 0 and d.pvalue < A) + (a.statistic/    k = int(d.statistic > 0 and d.pvalue < A) + int(a.statistic/; s/    k = sum(t\[g_\]\[a, b\]\[1\] < A and t\[g_\]\[a, b\]\[0\] > 0 for/    k = sum(bool(t[g_][a, b][1] < A and t[g_][a, b][0] > 0) for/' criteria.py; cd $TMPDIR/w; cat > dp.py <<'E'
import sys,pickle; sys.path.insert(0,"entries/emmorey-2025")
import deafread as dr,numpy as np,pandas as pd
from scipy import stats
recs,ev,p=pickle.load(open("all.pkl","rb")); wj=p.WJ_passage_score.values.astype(float); g=p.group.values; z=stats.norm.ppf
b=pd.concat([r["trials"].assign(sub=r["sub"]) for r in recs]); b=b[b.resp>0]; b["bad"]=b.resp==252
q=b.groupby(["sub","cond"]).bad.agg(["sum","count"]); k,n=q["sum"].unstack(),q["count"].unstack()
def show(nm,f):
    o=[]
    for v in ["S","A","D","W","all"]:
        x=f(v); x=np.asarray(x,float); o.append("%s t%+.2f r%+.3f/%+.3f"%(v,stats.ttest_ind(x[g=="deaf"],x[g=="hearing"])[0],stats.pearsonr(x[g=="deaf"],wj[g=="deaf"])[0],stats.pearsonr(x[g=="hearing"],wj[g=="hearing"])[0]))
    print(nm,o)
print("paper: S .502/.481 A -.43 .008/.295 D .498/.509 W .645/.282 all .602/.457")
def kn(v,c):
    if v=="all": return sum(k[i] for i in "SADW"),sum(n[i] for i in "SADW"),k.C+k.WC,n.C+n.WC
    return (k[v],n[v],k[dr.CONTROL[v]],n[dr.CONTROL[v]]) if c=="own" else (k[v],n[v],k.C,n.C) if c=="C" else (k[v],n[v],k.C+k.WC,n.C+n.WC)
for c in("own","pool","C"):
    for e in (.01,.001,.05): show(f"{c} clip{e}",lambda v:(lambda a,b_,d,f:z((a/b_).clip(e,1-e))-z((d/f).clip(e,1-e)))(*kn(v,c)))
    show(f"{c} acc",lambda v:(lambda a,b_,d,f:a/b_-d/f)(*kn(v,c)))
show("hit rate",lambda v:(lambda a,b_,d,f:a/b_)(*kn(v,"own")))
E
v/bin/python dp.py & v/bin/python res.py > res.txt & wait; grep -A40 "== fig4-sem" res.txt | grep -v "'N400r'" | cut -c1-420 | head -40; tail -34 res.txt
```

```
paper: S .502/.481 A -.43 .008/.295 D .498/.509 W .645/.282 all .602/.457
own clip0.01 ['S t-2.50 r+0.565/+0.647', 'A t-1.60 r+0.190/+0.448', 'D t-1.64 r+0.538/+0.651', 'W t-2.77 r+0.622/+0.372', 'all t-2.71 r+0.630/+0.599']
own clip0.001 ['S t-2.08 r+0.490/+0.634', 'A t-1.24 r+0.149/+0.425', 'D t-1.40 r+0.464/+0.616', 'W t-2.56 r+0.582/+0.405', 'all t-2.50 r+0.621/+0.599']
own clip0.05 ['S t-2.74 r+0.614/+0.595', 'A t-1.89 r+0.233/+0.439', 'D t-1.94 r+0.616/+0.614', 'W t-2.73 r+0.614/+0.254', 'all t-2.98 r+0.623/+0.589']
own acc ['S t-2.63 r+0.594/+0.581', 'A t-1.83 r+0.221/+0.403', 'D t-1.96 r+0.623/+0.621', 'W t-2.57 r+0.621/+0.249', 'all t-2.93 r+0.632/+0.525']
pool clip0.01 ['S t-2.82 r+0.581/+0.626', 'A t-1.86 r+0.188/+0.427', 'D t-1.92 r+0.562/+0.630', 'W t-2.71 r+0.702/+0.421', 'all t-2.71 r+0.630/+0.599']
pool clip0.001 ['S t-2.56 r+0.549/+0.614', 'A t-1.68 r+0.177/+0.395', 'D t-1.81 r+0.534/+0.592', 'W t-2.64 r+0.687/+0.431', 'all t-2.50 r+0.621/+0.599']
pool clip0.05 ['S t-3.01 r+0.585/+0.616', 'A t-1.97 r+0.172/+0.436', 'D t-2.15 r+0.572/+0.654', 'W t-2.69 r+0.682/+0.371', 'all t-2.98 r+0.623/+0.589']
pool acc ['S t-2.79 r+0.558/+0.565', 'A t-1.87 r+0.171/+0.384', 'D t-2.14 r+0.595/+0.622', 'W t-2.52 r+0.679/+0.302', 'all t-2.93 r+0.632/+0.525']
C clip0.01 ['S t-2.50 r+0.565/+0.647', 'A t-1.60 r+0.190/+0.448', 'D t-1.64 r+0.538/+0.651', 'W t-2.48 r+0.701/+0.447', 'all t-2.71 r+0.630/+0.599']
C clip0.001 ['S t-2.08 r+0.490/+0.634', 'A t-1.24 r+0.149/+0.425', 'D t-1.40 r+0.464/+0.616', 'W t-2.31 r+0.659/+0.467', 'all t-2.50 r+0.621/+0.599']
C clip0.05 ['S t-2.74 r+0.614/+0.595', 'A t-1.89 r+0.233/+0.439', 'D t-1.94 r+0.616/+0.614', 'W t-2.47 r+0.716/+0.355', 'all t-2.98 r+0.623/+0.589']
C acc ['S t-2.63 r+0.594/+0.581', 'A t-1.83 r+0.221/+0.403', 'D t-1.96 r+0.623/+0.621', 'W t-2.41 r+0.712/+0.334', 'all t-2.93 r+0.632/+0.525']
hit rate ['S t-2.11 r+0.433/+0.459', 'A t-1.44 r+0.064/+0.328', 'D t-1.47 r+0.555/+0.544', 'W t-1.98 r+0.607/+0.180', 'all t-2.42 
[... 75 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > find.py <<'E'
import sys,pickle,re,requests; sys.path.insert(0,"entries/emmorey-2025")
import deafread as dr,numpy as np,pandas as pd
from concurrent.futures import ThreadPoolExecutor as T
from collections import Counter
from scipy import stats
recs,ev,p=pickle.load(open("all.pkl","rb")); f=dr.snapshot_files()
def tail(s):
    F=f[dr.path(s,"eeg.set")]; b=requests.get(F["urls"][0],headers={"Range":"bytes=0-6000"}).content; c=requests.get(F["urls"][0],headers={"Range":f"bytes={F['size']-700000}-"}).content
    t=(b+c).replace(b"\0",b"").decode("latin1"); return s,re.findall(r"'Cutoff', *\[([^\]]*)\]",t),re.findall(r"3SV_DIG[^\n]{0,40}?raw[^\n]{0,60}?\.(?:dap|cdt|dat)",t)[:1],re.findall(r"EEG *= *(pop_\w+|loadcurry)",t),len(c)
with T(8) as ex: X=list(ex.map(tail,range(1,63)))
for s,c,o,h,_ in X: print(s,c,re.sub(r"\d{4}","####",o[0][-24:]) if o else None,h,[int(x)-130 for x in ev[s].value if 131<=x<=138][:1])
print(Counter(str(x[1]) for x in X))
a=p[p.group=="deaf"]
for c in ("Age","PPVT_score","WJ_passage_score","WJ_readingscore","ASL_SRTscore"):
    for g,q in p.groupby("group"): print(c,g,q[c].count(),round(float(q[c].mean()),2),round(float(q[c].std()),2),q[c].min(),q[c].max())
ao=a.ASL_AoA.str.extract(r"([\d.]+)")[0].astype(float); ao[a.ASL_AoA.str.contains("month",na=False)]/=12; print("AoA",ao.mean(),ao.std(),(ao==0).sum(),((ao>0)&(ao<5)).sum(),(ao>=5).sum(),sorted(ao))
known=set(range(130,140))|{101,102,103,251,252,98,99}|{10*a+b for a in dr.COND for b in range(1,7)}
c=Counter(int(x) for e in ev.values() for x in e.value if x not in known); print(c,sum(c.values()),sum(len(e) for e in ev.values()))
print("pauses",{s:int((e.value>=700000).sum()) for s,e in ev.items() if (e.value>=700000).any()})
yrs={"High":12,"Associate's":14,"Bachelor's":16,"Master's":18,"Doctorate/similar":20}
import criteria as c2
E=c2.ERP(recs,p.WJ_passage_score.values.astype(float),dr.calibrate(recs,dr.EYE+dr.SCALP),dr.EYE+dr.SCALP)
import statsmodels.api as sm
p["yrs"]=p.Highest_degree.str.split().str[0].map(yrs); print(p.yrs.isna().sum(),p.groupby("group").yrs.describe())
M={v+w:dr.diff_sites(E.amp,v,"crit",w,dr.CP9) for v,w in c2.CRIT5}
for g in("deaf","hearing"):
  q=(p.group==g).values
  for cols in([],["SN400","AP600","WP600"],["DN400","DP600"]):
    m=sm.OLS(E.scores[q],sm.add_constant(np.column_stack([p.yrs[q]]+[M[k][q] for k in cols]))).fit(); print(g,["yrs"]+cols,m.params[1:].round(3),m.pvalues[1:].round(3))
E
v/bin/python find.py; grep -A3 "fig5-agreement-p600-group\|final-word-reading\|p600-hearing-posterior\|deaf-right-neg\|== fig7b-word-order-p600\|== table5-hearing-p6" res.txt | cut -c1-600; date -u
```

```
1 [' 0.01 30'] rry\_01_####D_3SV_R1.dap ['loadcurry', 'pop_basicfilter', 'loadcurry', 'pop_taskinfo'] [1]
2 [' 0.01 30'] rry\_02_####D_3SV_R2.dap ['loadcurry', 'pop_basicfilter', 'pop_taskinfo'] [2]
3 [' 0.01 30'] rry\_03_####D_3SV_R3.dap ['loadcurry', 'pop_basicfilter', 'pop_taskinfo'] [3]
4 [' 0.01 30'] rry\_04_####D_3SV_R4.dap ['loadcurry', 'pop_basicfilter', 'pop_taskinfo'] [4]
5 [' 0.01 30'] rry\_06_####D_3SV_R6.dap ['loadcurry', 'pop_basicfilter', 'pop_taskinfo'] [6]
6 [' 0.01 30'] rry\_07_####D_3SV_R7.dap ['loadcurry', 'pop_basicfilter', 'pop_taskinfo'] [7]
7 [' 0.01 30'] rry\_08_####D_3SV_R8.dap ['loadcurry', 'pop_basicfilter', 'pop_taskinfo'] [8]
8 [' 0.01 30'] w\curry\09_####N_3SV.dap ['loadcurry', 'pop_basicfilter', 'pop_taskinfo'] [1]
9 [' 0.01 30'] rry\_10_####D_3SV_L2.dap ['loadcurry', 'pop_basicfilter', 'pop_taskinfo'] [2]
10 [' 0.01 30'] w\curry\11_####D_3SV.dap ['loadcurry', 'pop_basicfilter', 'pop_taskinfo'] [3]
11 [' 0.01 30'] w\curry\12_####D_3SV.dap ['loadcurry', 'pop_basicfilter', 'pop_taskinfo'] [4]
12 [' 0.01 30'] w\curry\13_####D_3SV.dap ['loadcurry', 'pop_basicfilter', 'pop_taskinfo'] [5]
13 [' 0.01 30'] w\curry\14_####D_3SV.dap ['loadcurry', 'pop_basicfilter', 'pop_taskinfo'] [6]
14 [' 0.01 30'] w\curry\15_####D_3SV.dap ['loadcurry', 'pop_basicfilter', 'pop_taskinfo'] [7]
15 [' 0.01 30'] w\curry\16_####N_3SV.dap ['loadcurry', 'pop_basicfilter', 'pop_taskinfo'] [8]
16 [' 0.01 30'] w\curry\17_####D_3SV.dap ['loadcurry', 'pop_basicfilter', 'pop_taskinfo'] [1]
17 [' 0.01 30'] w\curry\18_####D_3SV.dap ['loadcurry', 'pop_basicfilter', 'pop_taskinfo'] [2]
18 [' 0.01 30'] w\curry\19_####N_3SV.dap ['loadcurry', 'pop_basicfilter', 'pop_taskinfo'] [3]
19 [' 0.01 30'] w\curry\20_####D_3SV.dap ['loadcurry', 'pop_basicfilter', 'pop_taskinfo'] [4]
20 [' 0.01 30'] w\curry\21_####N_3SV.dap ['loadcurry', 'pop_basicfilter', 'pop_taskinfo'] [5]
[... 111 more lines not kept]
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

Base directory for this skill: /tmp/claude-1001/bundled-skills/2.1.354/33920103abb7569eb4ac51e0a10f2ca8/dataviz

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
cd $TMPDIR/w; python3 - <<'E'
import json
n=json.load(open("entries/fouke-2025/reproduce_fouke_2025.ipynb"))
for c in n["cells"][:7]: print(c["cell_type"],c["metadata"],"".join(c["source"])[:1800],"\n---")
print(n["metadata"]); 
for c in n["cells"][-2:]: print("".join(c["source"])[:2500])
E
grep -v "none', 'left\|all_hp\|all75\|all150\|ptp" res.txt | sed -n '/== fig4b-semantic-p600/,/== table5-deaf/p' | cut -c1-520
```

```
markdown {} # Reproducing Fouke et al. (2025) from dandiset 001453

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

**Outside inputs.** The stimulus codes in the files have no names. The names come from the paper's
analysis notebook `Fig1-S1.ipynb` (GitLab `ean26/danionella_omr_neuralcircuits2025`, commit
[... 314 more lines not kept]
```

**Agent calls Bash**

```bash
B=/tmp/claude-1001/bundled-skills/2.1.354/33920103abb7569eb4ac51e0a10f2ca8/dataviz; grep -n -i -m14 "slot\|| 1 \|| 2 " $B/references/palette.md | cut -c1-220
cd entries/emmorey-2025; python3 - <<'E'
import re
s=open("criteria.py").read()
s=re.sub(r"p = \{([^{}]*?):\.[34]f\}",r"{pv(\1)}",s)
s=s.replace('''def f(t, e):''','''def pv(p):
    return "p < 0.0001" if p < .0001 else f"p = {p:.4f}"


def f(t, e):''').replace("F({r.df1},{r.df2})","F({r.df1:.0f},{r.df2:.0f})")
s=s.replace('''def table(rows):''','''# the effect each claim is about, for counts of participants: violation, position, window, groups
EFFECT = {k: (dict(semantic="S", agreement="A", double="D", word="W")[k.split("-")[1]],
              "final" if "final" in k else "crit", "P600" if "p600" in k else "N400",
              [D] if "deaf" in k else [H] if "hearing" in k else [D, H])
          for k in TESTS if k.startswith("fig")}


def count_line(e, cid):
    v, pos, win, groups = EFFECT[cid]
    d = dr.diff_sites(e.amp, v, pos, e.window(pos, win), dr.GRID)
    sign, word = (-1, "negative") if win == "N400" else (1, "positive")
    return "participants with a " + word + " difference over the 15 sites: " + ", ".join(
        f"{(sign * d[e.group == g] > 0).sum()} of {(e.group == g).sum()} {g}" for g in groups)


def table(rows):''')
open("criteria.py","w").write(s)
E
grep -n "pv(" criteria.py | head -30
printf 'matplotlib\nnumpy\nopenpyxl\npandas\nrequests\nscipy\nstatsmodels\n' > requirements.in
cat ../hassall-2022/entry.yaml | head -30; date -u
```

```
10:Everything below is plain hex. In an HTML chart, **define the slots you use as
21:  --series-1:       #257de0;   /* categorical slot 1 */
52:| Slot | Hue | Light | Dark |
54:| 1 | blue | `#257de0` | `#338ced` |
55:| 2 | orange | `#f47230` | `#e76624` |
70:chart forms carry a series cap: **the first three slots validate all-pairs
73:facet: the fourth slot puts yellow and orange on screen
76:both modes, so re-ordering cannot raise the cap. Four light-mode slots (orange,
83:The slot **ordering** is the CVD-safety mechanism, not cosmetic - candidate
93:once, the second takes the next categorical slot's hue (orange), each as its own
127:is the same green as dark slot 6. On the light surface, warning and
130:deliberately distinct from the categorical slots so a status color never
136:slot-2 orange sits 5.2 from status-serious, and the success text
57:def pv(p):
63:    return f"{e} F({r.df1:.0f},{r.df2:.0f}) = {r.F:.2f}, {pv(r.p)}"
116:                f"t(60) = {r.statistic:.2f}, {pv(r.pvalue)}")
126:               f"{l:+.2f} uV; main effect {pv(t.p[V])}")
209:        bad += [f"{dr.NAMES[v]}: {i} {pv(g[i])}" for i in g.index[g < A]]
223:                out.append(f"{g} {dr.NAMES[v]} {w} r = {r.statistic:+.3f} ({pv(r.pvalue)})")
231:            f"r = {r.statistic:+.3f}, {pv(r.pvalue)}")
[... 35 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > miss.py <<'E'
import sys,pickle; sys.path.insert(0,"entries/emmorey-2025")
import deafread as dr,criteria as c,numpy as np,pandas as pd
from scipy import stats
recs,ev,p=pickle.load(open("all.pkl","rb")); wj=p.WJ_passage_score.values.astype(float); g=p.group.values
S=dr.EYE+dr.SCALP; Rd={"a/left (adopted)":(100,S,"left"),"a/mast":(100,S,"mastoids"),"eye/left":(70,dr.EYE,"left"),"eye/mast":(70,dr.EYE,"mastoids")}
for k,(t,ch,r) in Rd.items():
    e=c.ERP(recs,wj,t,ch,ref=r)
    print(k,c.control_group(dr.GRID)(e),c.control_group(dr.CP9)(e))
    if k.startswith("a/left"):
        for cid in c.EFFECT: print(cid,c.count_line(e,cid))
        print("WO group N400",e.anova("W","crit","N400").round(4)[["F","p"]]); print(e.anova("D","crit","N400").loc["Group x "+c.VL])
        for k_ in ("table5-hearing-semantic-n400-reading","table5-hearing-p600-reading"): print(c.TESTS[k_][0](e))
        for pos in e.n: print(pos,pd.DataFrame(e.n[pos],columns=dr.CONDS).groupby(g).agg(["mean","min"]).round(1).to_string())
b=pd.concat([r["trials"].assign(sub=r["sub"]) for r in recs]); print("no resp",(b.resp==0).sum(),len(b)); b=b[b.resp>0]; b["ok"]=(b.resp==252)==(~b.cond.isin(["C","WC"]))
t=b.groupby(["sub","cond"]).ok.mean().unstack()*100; t["both"]=b[b.cond.isin(["C","WC"])].groupby("sub").ok.mean()*100; print(t.groupby(g).agg(["mean","std"]).round(1).to_string())
for s in ("PPVT_score","WJ_passage_score","WJ_readingscore"):
    x=stats.ttest_ind(p[s][g=="hearing"],p[s][g=="deaf"]); print(s,x.statistic,x.pvalue/2,x.pvalue)
E
v/bin/python miss.py; date -u
```

```
a/left (adopted) ('reproduced', 'deaf -0.16, hearing -1.38 uV, t(60) = 1.95, p = 0.0560') ('reproduced', 'deaf -0.13, hearing -0.97 uV, t(60) = 1.37, p = 0.1764')
fig4-semantic-n400 participants with a negative difference over the 15 sites: 25 of 31 deaf, 17 of 31 hearing
fig4-semantic-n400-group-interaction participants with a negative difference over the 15 sites: 25 of 31 deaf, 17 of 31 hearing
fig4a-semantic-n400-deaf participants with a negative difference over the 15 sites: 25 of 31 deaf
fig4b-semantic-n400-hearing-trend participants with a negative difference over the 15 sites: 17 of 31 hearing
fig4b-semantic-p600-hearing-right participants with a positive difference over the 15 sites: 16 of 31 hearing
fig4a-semantic-p600-deaf-none participants with a positive difference over the 15 sites: 11 of 31 deaf
fig4cd-semantic-final-n400 participants with a negative difference over the 15 sites: 18 of 31 deaf, 22 of 31 hearing
fig5-agreement-n400-none participants with a negative difference over the 15 sites: 18 of 31 deaf, 11 of 31 hearing
fig5-agreement-p600-group-interaction participants with a positive difference over the 15 sites: 15 of 31 deaf, 21 of 31 hearing
fig5b-agreement-p600-hearing participants with a positive difference over the 15 sites: 21 of 31 hearing
fig5a-agreement-p600-deaf-none participants with a positive difference over the 15 sites: 15 of 31 deaf
fig5cd-agreement-final-n400 participants with a negative difference over the 15 sites: 23 of 31 deaf, 19 of 31 hearing
fig6-double-n400 participants with a negative difference over the 15 sites: 27 of 31 deaf, 17 of 31 hearing
fig6a-double-n400-deaf participants with a negative difference over the 15 sites: 27 of 31 deaf
fig6b-double-n400-hearing participants with a negative difference over the 15 sites: 17 of 31 hearing
fig6-double-p600-group-interaction participants with a positive difference over the 15 sites: 14 of 31 deaf, 20 of 31 hearing
fig6a-double-p600-deaf-right-negativity participants wi
[... 48 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/build.py <<'PY'
import yaml, nbformat as nbf, re, sys, textwrap
root=""
C={c["id"]:c for c in yaml.safe_load(open(root+"claims/emmorey-2025.yaml"))["claims"]}
exec(open(sys.argv[1]).read())   # OUT: id -> (outcome, assumed, result text)
nb=nbf.v4.new_notebook(); nb.metadata["kernelspec"]={"display_name":"Python 3","language":"python","name":"python3"}
def wrap(t): return "\n\n".join(textwrap.fill(" ".join(p.split()),98,break_long_words=False,break_on_hyphens=False) if not p.lstrip().startswith(("|","-","#")) else p for p in t.strip().split("\n\n"))
n=[0]
def add(c):
    n[0]+=1; c["id"]=f"c{n[0]:03d}"; nb.cells.append(c)
def md(t): add(nbf.v4.new_markdown_cell(wrap(t)))
def code(t,*tags):
    c=nbf.v4.new_code_cell(t.strip())
    if tags: c.metadata["tags"]=list(tags)
    add(c)
word=lambda o:o.replace("_"," ")
rows="\n".join(f"| {k} | {'blocked: data missing' if OUT[k][0]=='blocked' else 'tested'} |" for k in C)
md(f"""# Reproducing Emmorey et al. (2025) from OpenNeuro ds005296

**Paper.** Emmorey K, Akers EM, Martinez PM, Midgley KJ, Holcomb PJ (2025). Assessing sensitivity to semantic and syntactic information in deaf readers: An ERP study. *Neuropsychologia*. [doi:10.1016/j.neuropsychologia.2025.109171](https://doi.org/10.1016/j.neuropsychologia.2025.109171). The claims file was written from the author manuscript in PubMed Central (PMC12302020), without its figures.

**Dataset.** [OpenNeuro ds005296](https://openneuro.org/datasets/ds005296/versions/1.0.1), snapshot 1.0.1, [doi:10.18112/openneuro.ds005296.v1.0.1](https://doi.org/10.18112/openneuro.ds005296.v1.0.1). The paper cites snapshot 1.0.0. The two differ only in `dataset_description.json` and `CHANGES` (shown below), so 1.0.1, the newest, is read. The `id` (checksum) of every file read is printed below.

**What it holds.** Continuous EEG (32 channels, 500 Hz), event codes for every word and response, the stimulus lists, and reading scores, for 62 participants, 31 per group. Years of education, which the regressions use, are not in it.

**Choices the paper leaves open.** The claims file names readings for each. Every one is run. Where they give different outcomes, the outcome is that of the reading adopted here, as an assumption, fixed before any ERP or d' comparison was looked at:

- Artifacts: a voltage threshold on the eye and scalp channels, because the paper removes "trials with artifact, including eye movements and blinks" (Methods, Data acquisition and analysis, paragraph 2), which is wider than eye artifacts. The other reading uses the eye channels alone.
- Reference: the left mastoid, as recorded ("the left mastoid electrode was used as the reference", same section, paragraph 1). The other is the average of the mastoids.
- Final-word window: 350 to 550 ms, the Methods' window. The other is 350 to 500 ms, from the headings of the Results.
- d': false alarms from each violation's own control ("for contrast with types 2-4", Sentence stimuli), and rates of 0 or 1 replaced by 1/(2N) and 1 - 1/(2N), a standard choice. The others pool the controls and use the log-linear correction.
- Tukey tests: with the error term of a repeated-measures ANOVA, because each participant judged all types. The other treats the types as independent. This one was settled when the results were first tabulated, not before.

No random numbers are drawn anywhere in this notebook.

| Claim | Status |
|---|---|
{rows}""")
code('''
import time
import warnings
from concurrent.futures import ThreadPoolExecutor

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import statsmodels.api as sm
from scipy import stats

import criteria as cr
import deafread as dr

pd.set_option("display.width", 200, "display.max_columns", 50, "display.max_rows", 400)
warnings.filterwarnings("ignore", category=RuntimeWarning)
start = time.time()
files = dr.snapshot_files()                       # ds005296, snapshot 1.0.1
people = dr.participants(files)
with ThreadPoolExecutor(8) as ex:
    events = dict(zip(people.index, ex.map(
        lambda s: dr.read_tsv(files, dr.path(s, "events.tsv")), people.index)))
recs = dr.load_all(files, events)
for r in recs:
    r["group"] = people.group[r["sub"]]
group, reading = people.group.values, people.WJ_passage_score.values.astype(float)
print(f"loaded {len(recs)} recordings of {dr.DATASET} {dr.TAG} in {time.time() - start:.0f} s")
''')
md("## Data check\n\nEach check of the description against the values is stated under its output.")
code('''
old = dr.snapshot_files("1.0.0")
print("Files that differ between snapshots 1.0.0 and 1.0.1:",
      [k for k in sorted(set(old) | set(files))
       if old.get(k, {}).get("id") != files.get(k, {}).get("id")])
used = ["participants.tsv", "code/CODING.xlsx", "stimuli/sentece-lists.xlsx"]
used += [dr.path(s, k) for s in people.index for k in ("eeg.fdt", "eeg.set", "events.tsv")]
print("Checksums of the files read:")
for k in used:
    print("  ", k.replace(dr.TASK + "_", ""), files[k]["id"])
''',"sanity")
code('''
print("Participants:", people.groupby("group").size().to_dict())
for g, q in people.groupby("group"):
    print(f"{g}: age {q.Age.mean():.1f} (SD {q.Age.std():.1f}, {q.Age.min()} to {q.Age.max()}), "
          f"men {(q.Gender == 'M').sum()}, not right-handed {(q.Handedness != 'R').sum()}")
print("Paper: deaf 33.1 (7.3, 18 to 53), 18 men, 4; hearing 32.0 (9.4, 20 to 58), 17 men, 4")
print("Distinct EEG files (checksums):", len({files[dr.path(s, "eeg.fdt")]["id"] for s in people.index}))
z = np.array([stats.zscore(r["crit"][:179, dr.SCALP, 0].ravel(), nan_policy="omit") for r in recs])
c = np.ma.corrcoef(np.ma.masked_invalid(z)); np.fill_diagonal(c, 0)
print(f"Largest correlation of single-trial N400 amplitudes between two recordings: {c.max():.2f}")
print("Channels, sampling rate as described:",
      all(r["n"] * 32 * 4 == files[dr.path(r["sub"], "eeg.fdt")]["size"] for r in recs))
print("Recording length (min): %.0f to %.0f" % tuple(np.array([min(r["n"] for r in recs), max(r["n"] for r in recs)]) / 30000))
sd = np.array([r["std"] for r in recs])
print(f"SD over the recording, scalp channels: median {np.median(sd[:, dr.SCALP]):.0f}, "
      f"5th to 95th percentile {np.percentile(sd[:, dr.SCALP], 5):.0f} to {np.percentile(sd[:, dr.SCALP], 95):.0f} "
      f"(consistent with microvolts); channels with SD below 1: {(sd < 1).sum()}")
tr = pd.concat([r["trials"].assign(sub=r["sub"], group=r["group"]) for r in recs])
print("\\nSentences per participant and condition (paper: 30 of each violation, 60 controls):")
print(tr.groupby(["sub", "cond"]).size().unstack().agg(["min", "max"]).to_string())
print("Recordings without 180 sentences:", tr.groupby("sub").size().loc[lambda x: x != 180].to_dict())
print("Sentences without a usable final word:", (tr.final < 0).sum(),
      "; without a response code:", (tr.resp == 0).sum(), "of", len(tr))
''',"sanity")
code('''
import io
book = pd.read_excel(io.BytesIO(dr.get(files, "stimuli/sentece-lists.xlsx")), sheet_name=None, header=None)
same = {}
for r in recs:
    v = events[r["sub"]].value
    lst = int(v[v.between(131, 138)].iloc[0]) - 130
    want = pd.to_numeric(book[f"List{lst}"][2], errors="coerce")
    want = [int(x) for x in want.dropna() if x % 10 == 4 and x // 10 in dr.COND]
    same[r["sub"]] = want == r["trials"].code.tolist()
print("Order of critical-word codes equals the stimulus list named by the event codes:",
      sum(same.values()), "of", len(same), "; not:", [k for k, v in same.items() if not v])
def sentences(tens, k):
    out, cur = [], []
    for w, c in book["List1"][[1, 2]].iloc[3:].values:
        c = pd.to_numeric(c, errors="coerce")
        if c == 101:
            cur = []
        elif c == 102 and any(x // 10 == tens for _, x in cur):
            out.append(" ".join(f"[{str(a).strip()}]" if x % 10 == 4 and x != 98 else str(a).strip() for a, x in cur))
        elif c < 130:
            cur.append((w, int(c)))
    return out[:k]
for t in (1, 3, 2, 4, 11, 12):
    print(f"\\n{dr.NAMES[dr.COND[t]]} (codes {t}1 to {t}6), critical word in brackets:", *sentences(t, 3), sep="\\n   ")
''',"sanity")
md("""The groups match the paper's in number, age, sex and handedness. No recording is deposited twice. The codes are matched to conditions by their sentences: codes 111 to 116 are the word order violations and 121 to 126 their controls, whatever the paper's Table 2 numbers them. The dataset marks the critical word of a word order violation as the first word of the reversed pair, as the claims file reads it.""")
code('''
lag = dr.lag_check(recs)
print("Shift (ms) at which each recording's word response best matches the other recordings', and the correlation there")
print(lag[[c for c in lag if c.endswith((" lag", " r"))]].round(2).to_string())
print("\\nRecordings by size of the shift, whole session:", np.histogram(lag["all lag"].abs(), [0, 10, 20, 30, 400])[0],
      "(0-9, 10-19, 20-29, 30 ms or more):", lag.index[lag["all lag"].abs() >= 30].tolist())
t3 = lag[["third1 lag", "third2 lag", "third3 lag"]]
print("Largest change of the shift between thirds of one session:", int((t3.max(axis=1) - t3.min(axis=1)).max()), "ms;",
      "after the longest pause against the whole session:", int((lag["after pause lag"] - lag["all lag"]).abs().max()), "ms")
eye = np.array([r["eye"] for r in recs])
print("Eye channel, median peak-to-peak in 1.5 s after the 'you may blink' cross above that after the sentence-start cross:",
      (eye[:, 1] > eye[:, 0]).sum(), "of", len(eye), f"recordings; medians {np.median(eye[:, 1]):.0f} and {np.median(eye[:, 0]):.0f} uV")
''',"sanity")
md("""Every recording holds a response locked to the word codes, at the same delay through the session and after its longest pause, so the codes and the EEG share a clock. The participants blink more after the cross that permits it, which ties the codes to the right part of the trial. In sub-10 and sub-16 the response comes 56 and 40 ms later than in the others. This could be a late response or a constant offset, and cannot be settled here. Both are deaf participants and are kept.""")
code('''
ALL = dr.EYE + dr.SCALP
SETS = {"eye+scalp": ALL, "eye": dr.EYE}
THR = {k: dr.calibrate(recs, v) for k, v in SETS.items()}
print("Paper: 9.3% of trials rejected in deaf, 7.8% in hearing participants (critical word)")
rows = []
for k, ch in SETS.items():
    for t in sorted({THR[k], 75, 100, 150}):
        for pos in ("crit", "final"):
            q = dr.reject_rates(recs, t, ch, pos=pos)
            rows.append(dict(channels=k, uV=t, chosen=t == THR[k], word=pos, **{f"{g} mean %": v.mean() for g, v in q.items()},
                             **{f"{g} max %": v.max() for g, v in q.items()}))
print(pd.DataFrame(rows).round(1).to_string(index=False))

# the readings, the first being the adopted one; then variants that decide nothing
ERPS = {}
for a in SETS:
    for ref in ("left", "mastoids"):
        for w in ("N400", "N400r"):
            ERPS[a, ref, w] = cr.ERP(recs, reading, THR[a], SETS[a], ref=ref, final=w)
MAIN = ERPS["eye+scalp", "left", "N400"]
VARIANTS = {"threshold 75 uV": cr.ERP(recs, reading, 75, ALL), "threshold 150 uV": cr.ERP(recs, reading, 150, ALL),
            "peak-to-peak threshold": cr.ERP(recs, reading, dr.calibrate(recs, ALL, "ptp"), ALL, "ptp"),
            "0.1 Hz high-pass": cr.ERP(recs, reading, THR["eye+scalp"], ALL, hp=True),
            "no rejection": cr.ERP(recs, reading, None, ALL)}
print("\\nTrials averaged per participant, adopted reading:")
for pos in ("crit", "final"):
    q = pd.DataFrame(MAIN.n[pos], columns=dr.CONDS).groupby(group).agg(["mean", "min"])
    print(pos, q.round(1).to_string(), sep="\\n")
# cell counts and the ANOVA against statsmodels
from statsmodels.stats.anova import AnovaRM
d = dr.cells(MAIN.amp, "S", "crit", "N400", group == "deaf")
ix = pd.MultiIndex.from_product([range(k) for k in d.shape], names=list("svla")).to_frame(index=False)
t = AnovaRM(ix.assign(y=d.ravel()), "y", "s", list("vla")).fit().anova_table
print("\\nLargest difference in F between this ANOVA and statsmodels:",
      f"{np.abs(t.loc[['v', 'v:l', 'v:a', 'v:l:a'], 'F Value'].values - dr.anova(d).F.values).max():.1e}")
''',"sanity")
md("""The thresholds that bring the rejection rates nearest to the paper's are 100 uV over all channels and 70 uV on the eye channels. More trials are lost at the final word, for which the paper gives no rate.""")
code('''
OUTCOME = {}
def label(k, final):
    return f"{k[0]} threshold, {k[1]} reference" + (f", {'350-550' if k[2] == 'N400' else '350-500'} ms" if final else "")

def decide(cid, rows):
    got = cr.table(rows)
    agree = got.nunique() == 1
    OUTCOME[cid] = (got.iloc[0], not agree)
    print("Named readings " + ("all agree." if agree else "differ; the first is the adopted one."))

def show(cid):
    """A claim under every named reading, then the variants."""
    test, final = cr.TESTS[cid]
    decide(cid, [(label(k, final), test(e)) for k, e in ERPS.items() if final or k[2] == "N400"])
    if cid in cr.EFFECT:
        print(cr.count_line(MAIN, cid) + " (adopted reading)")
    print("\\nVariants, which decide nothing (otherwise as the adopted reading):")
    cr.table([(k, test(e)) for k, e in VARIANTS.items()])
''')
def claim(cid,src,intro=""):
    c=C[cid]; 
    q=c.get("quote"); 
    md(f"### {cid}\n\n{c['statement']}\n\n"+(f"> {' '.join(q.split())}\n\n" if q else "")+f"Source: {c['source']}."+("\n\n"+intro if intro else ""))
    if src: code(src,f"claim:{cid}")
    o,a,t=OUT[cid]
    md(f"**Result: {word(o)}{' (data missing)' if o=='blocked' else ''}.** {t}"+(" The outcome rests on the adopted reading, an assumption." if a else ""))
md("## Participants and behaviour")
claim("table1-groups-reading-matched",'''
paper = {"PPVT_score": (202.3, 198.1, .104), "WJ_passage_score": (37.2, 35.6, .093), "WJ_readingscore": (73.4, 78.9, .083)}
ps = []
for c, (mh, md_, p) in paper.items():
    h, d = people[c][group == "hearing"], people[c][group == "deaf"]
    t = stats.ttest_ind(h, d)
    ps.append(t.pvalue / 2)
    print(f"{c}: hearing {h.mean():.2f} (SD {h.std():.1f}), deaf {d.mean():.2f} (SD {d.std():.1f}), t(60) = {t.statistic:.2f}, "
          f"one-tailed p = {t.pvalue / 2:.3f}, two-tailed p = {t.pvalue:.3f}; paper {mh} and {md_}, p = {p}")
OUTCOME["table1-groups-reading-matched"] = (cr.R if min(ps) >= .05 else cr.N, False)
''')
claim("table3-accuracy",'''
beh = tr[tr.resp > 0].copy()
beh["bad"] = beh.resp == 252                       # 251 yes, 252 no (code/CODING.xlsx)
beh["correct"] = beh.bad == ~beh.cond.isin(["C", "WC"])
acc = beh.groupby(["sub", "cond"]).correct.mean().unstack() * 100
acc["both"] = beh[beh.cond.isin(["C", "WC"])].groupby("sub").correct.mean() * 100
want = {"deaf": (88, 79, 37, 86, 84), "hearing": (92, 86, 46, 88, 92)}
rows = []
for name, c in (("both controls pooled", "both"), ("type 1 alone", "C")):
    n, txt = 0, []
    for g in ("deaf", "hearing"):
        for k, w in zip((c, "S", "A", "D", "W"), want[g]):
            m = acc[k][group == g].mean()
            n += abs(m - w) <= w / 10
            txt.append(f"{g} {k} {m:.1f} (SD {acc[k][group == g].std():.0f}; paper {w})")
    rows.append((name, (cr.R if n == 10 else cr.P if n >= 7 else cr.N, f"{n} of 10 within 10%: " + ", ".join(txt))))
got = cr.table(rows)
OUTCOME["table3-accuracy"] = (cr.R if (got == cr.R).any() else got.iloc[0], False)
low = acc[["both", "S", "D", "W"]].min(axis=1)
print("\\nParticipants below 50% in a condition other than agreement:",
      {int(s): acc.loc[s, ["both", "S", "D", "W"]].astype(int).to_dict() for s in low.index[low < 50]})
''',"Trials without a response code are left out. Practice sentences carry their own code and are not counted.")
code('''
DP = {(c, k): dr.dprime_table(beh, c, k) for c in ("own", "pooled") for k in ("2N", "loglinear")}
CN = {"own": "own control", "pooled": "controls pooled"}
def show_d(cid):
    if cid in cr.TUKEY:
        rows = [(f"{CN[c]}, {k}, {'repeated-measures' if rep else 'independent'} error", cr.TUKEY[cid](d, group, rep))
                for rep in (True, False) for (c, k), d in DP.items()]
    elif cid in cr.DTESTS:
        rows = [(f"{CN[c]}, {k}", cr.DTESTS[cid](d, group)) for (c, k), d in DP.items()]
    else:
        rows = [(f"{CN[c]}, {k}", cr.DCORR[cid](d, group, reading)) for (c, k), d in DP.items()]
    decide(cid, rows)
ext = beh.groupby(["sub", "cond"]).bad.mean().unstack()
print("Rates of 0 or 1, which the correction changes, of 62 participants:", ((ext == 0) | (ext == 1)).sum().to_dict())
''')
for k in ("fig3-hearing-better-dprime","fig3-agreement-dprime-no-group-difference","dprime-agreement-lowest","dprime-semantic-double-no-difference","dprime-hearing-word-order-highest","table4-reading-dprime-semantic-double-overall","table4-reading-dprime-agreement-none","table4-reading-dprime-word-order-deaf-only"):
    claim(k,f'show_d("{k}")',"Paper, Table 4 (deaf, hearing): semantic .502, .481; double .498, .509; overall .602, .457; agreement .008, .295; word order .645, .282." if k.startswith("table4") else "")
md("## ERPs\n\nAverages at Cz under the adopted reading, as in the paper's Figures 4 to 7. Negative is up. The shaded spans are the measured windows.")
code('''
# participant averages at Cz, 100 Hz
CONTROL_COLOR, VIOLATION_COLOR, INK = "#257de0", "#f47230", "#444444"
ms = np.arange(110) * 10 - 100
wave = {}
for pos in ("crit", "final"):
    w = np.full((len(recs), len(dr.CONDS), 110), np.nan)
    for i, r in enumerate(recs):
        k = dr.keep(r, pos, THR["eye+scalp"], ALL)
        for c, cond in enumerate(dr.CONDS):
            w[i, c] = r[pos + "_cz"][k & (r["trials"].cond.values == cond)].mean(0)
    wave[pos] = w
fig, axes = plt.subplots(4, 4, figsize=(13, 11), sharex=True, sharey=True)
lo, hi = 0, 0
for i, v in enumerate("SADW"):
    for j, (pos, g) in enumerate([("crit", "deaf"), ("crit", "hearing"), ("final", "deaf"), ("final", "hearing")]):
        ax = axes[i, j]
        for a, z in ([(350, 550), (600, 900)] if pos == "crit" else [(350, 550)]):
            ax.axvspan(a, z, color="#eeeeee", lw=0)
        for c, col, lab in ((dr.CONTROL[v], CONTROL_COLOR, "control"), (v, VIOLATION_COLOR, "violation")):
            y = wave[pos][group == g, dr.CONDS.index(c)].mean(0)
            lo, hi = min(lo, y.min()), max(hi, y.max())
            ax.plot(ms, y, color=col, lw=2, label=lab)
        ax.axhline(0, color=INK, lw=.6); ax.axvline(0, color=INK, lw=.6)
        ax.spines[["top", "right"]].set_visible(False)
        ax.set_title(f"{dr.NAMES[v]}, {'critical' if pos == 'crit' else 'final'} word, {g}", fontsize=9, color=INK)
axes[0, 0].invert_yaxis()
axes[0, 0].legend(frameon=False, fontsize=9)
for ax in axes[-1]:
    ax.set_xlabel("ms after word onset")
for ax in axes[:, 0]:
    ax.set_ylabel("uV at Cz")
fig.tight_layout(); plt.show()
print(f"Range of the plotted averages: {lo:.2f} to {hi:.2f} uV; none outside the axes")
''')
erp=[k for k in C if k.startswith("fig") and not k.startswith("fig3") or k=="semantic-control-n400-no-group-difference" or k=="final-word-n400-no-group-difference"]
for k in erp:
    if k=="semantic-control-n400-no-group-difference":
        claim(k,'''
rows = [(label(q, False) + f", {name} sites", cr.control_group(sites)(e)) for name, sites in (("15", dr.GRID), ("9", dr.CP9))
        for q, e in ERPS.items() if q[2] == "N400"]
decide("semantic-control-n400-no-group-difference", rows)
print("\\nVariants, which decide nothing:")
cr.table([(q, cr.control_group(dr.GRID)(e)) for q, e in VARIANTS.items()])
''',"The 15 sites, those of the ANOVAs, are the adopted reading of the sites.")
        continue
    extra=""
    if k=="fig7a-word-order-n400-deaf-right": extra='\nprint("\\nGroup ANOVA, adopted reading:")\nprint(MAIN.anova("W", "crit", "N400")[["df1", "df2", "F", "p"]].round(4).to_string())'
    if k=="fig6-double-n400": extra='\nprint("\\nAdopted reading:", cr.f(MAIN.anova("D", "crit", "N400"), "Group x Violation x Laterality"))'
    claim(k,f'show("{k}"){extra}')
md("## Reading comprehension and ERPs\n\nPaper, Table 5, critical word (deaf, hearing): semantic N400 -.031, .374; agreement P600 .268, .327; double N400 .124, -.011; double P600 .059, .446; word order P600 .140, -.153. Final word: semantic .041, .159; agreement -.214, -.074; double .242, .013 and .182, -.035; word order -.170, -.120.")
for k in C:
    if k.startswith("table5"): claim(k,f'show("{k}")')
md("## Claims that cannot be tested: the regressions\n\nThey need each participant's years of education. `participants.tsv` holds the highest degree only.")
code('''
print("Columns of participants.tsv:", list(people.columns[:11]))
print("Files that could hold participant data:", [k for k in files if not k.startswith("sub-")])
print("Highest degree, by group:")
print(people.groupby("group").Highest_degree.value_counts().to_string())
''',"finding-education")
code('''
# Not a test of the claims: typical years for each degree in place of the missing values.
years = people.Highest_degree.str.split().str[0].map(
    {"High": 12, "Associate's": 14, "Bachelor's": 16, "Master's": 18, "Doctorate/similar": 20}).values
mag = {v + w: dr.diff_sites(MAIN.amp, v, "crit", w, dr.CP9) for v, w in cr.CRIT5}
for g in ("deaf", "hearing"):
    k = group == g
    for block, cols in ((1, []), (2, ["SN400", "AP600", "WP600"]), (3, ["DN400", "DP600"])):
        m = sm.OLS(reading[k], sm.add_constant(np.column_stack([years[k]] + [mag[c][k] for c in cols]))).fit()
        print(g, "block", block, "; ".join(f"{c} {b:+.3f} (SE {s:.3f}, p = {p:.3f})" for c, b, s, p in
                                          zip(["degree years"] + cols, m.params[1:], m.bse[1:], m.pvalues[1:])))
''')
for k in ("table7-hearing-agreement-p600-predicts-reading","table6-7-other-predictors-none"): claim(k,None)
md("## Problems found in the dataset\n\nEach cell loads what it needs and prints the values that show the problem.")
code('''
# The EEG called raw was filtered before it was deposited, and the sidecar gives another pass band.
import json, re, requests
from collections import Counter
def history(s):
    f = files[dr.path(s, "eeg.set")]
    tail = requests.get(f["urls"][0], headers={"Range": f"bytes={f['size'] - 700000}-"}, timeout=120).content
    cut = re.findall(rb"pop_basicfilter\\([^)]*", tail.replace(b"\\0", b""))
    side = json.loads(dr.get(files, dr.path(s, "eeg.json")))["SoftwareFilters"]["FilterDescription"]["Description"]
    return cut[0].decode("latin1") if cut else None, side
with ThreadPoolExecutor(8) as ex:
    h = list(ex.map(history, people.index))
print(Counter(h))
''',"finding-filter")
code('''
# ASL-SRT scores: the paper gives a mean of 23.6 (SD 5.3) for the deaf group, on the 35-sentence version
a = people.ASL_SRTscore[group == "deaf"].dropna()
print(f"n = {len(a)}, mean {a.mean():.2f}, SD {a.std():.2f}, range {a.min():.0f} to {a.max():.0f}")
''',"finding-asl-srt")
code('''
# Means of the scores against Table 1 (hearing, deaf): PPVT 202.3, 198.1; Reading Fluency 73.4, 78.9
print(people.groupby("group")[["PPVT_score", "WJ_passage_score", "WJ_readingscore"]].agg(["mean", "std"]).round(2).to_string())
''',"finding-scores")
code('''
# Codes that code/CODING.xlsx does not define, and pauses inside recordings
defined = {130, 101, 102, 103, 251, 252, 98, 99} | set(range(131, 140)) | {10 * t + k for t in dr.COND for k in range(1, 7)}
odd = pd.concat([e.assign(sub=s) for s, e in events.items()])
odd = odd[~odd.value.isin(defined)]
print("Undefined codes and their counts:", odd.value.value_counts().to_dict(), "of", sum(map(len, events.values())), "events")
near = Counter()
for s, e in events.items():
    v = e.value.values
    near.update(int(v[i - 1]) for i in np.flatnonzero(v == 255) if i)
print("Code before a 255:", near.most_common(6))
print("Recordings with 700001 (their times in s):", {int(s): q.onset.tolist() for s, q in odd[odd.value == 700001].groupby("sub")})
q = tr[tr.final < 0]
print("Sentences whose final word has no code or follows a pause of over 10 s:", list(zip(q["sub"], q.trial + 1)))
print("Sentences without a response code, by recording:", tr[tr.resp == 0].groupby("sub").size().to_dict())
''',"finding-event-codes")
code('''
# Descriptions of the variables
for k in files:
    if k.endswith("_events.json"):
        print(k, dr.get(files, k).decode().strip())
print({k: v.get("Description") for k, v in json.loads(dr.get(files, "participants.json")).items()})
print(dr.read_tsv(files, dr.path(1, "channels.tsv")).head(3).to_string(index=False))
print(" ".join(dr.get(files, "README").decode().split())[:560])
''',"finding-descriptions")
code('''
# Original file names in the .set headers: running number, group letter (the lab's own number is hidden)
def original(s):
    head = dr.get(files, dr.path(s, "eeg.set"), 6000).replace(b"\\0", b"").decode("latin1")
    m = re.search(r"curry\\\\+_?(\\d+)_\\d+([A-Z])_3SV", head)
    return (int(m[1]), m[2]) if m else (None, None)
with ThreadPoolExecutor(8) as ex:
    o = pd.DataFrame(list(ex.map(original, people.index)), columns=["number", "letter"], index=people.index)
print("Running numbers missing from each group:",
      {g: sorted(set(range(1, int(q.number.max()) + 1)) - set(q.number)) for g, q in o.groupby(group)})
print(pd.crosstab(group, o.letter).to_string())
k = (group == "deaf") & (o.letter == "N").values
print(people[k][["Group", "ASL_AoA", "ASL_SRTscore"]].to_string())
''',"finding-selection")
code('''
print(pd.DataFrame(OUTCOME, index=["outcome", "rests on the adopted reading"]).T.to_string())
print(f"\\nWhole notebook: {(time.time() - start) / 60:.1f} min")
''')
tab="\n".join(f"| {k} | {'blocked: data missing' if OUT[k][0]=='blocked' else word(OUT[k][0])} | {'yes' if OUT[k][1] else ''} |" for k in C)
md(f"""## Summary

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

| Claim | Outcome | Rests on an assumption |
|---|---|---|
{tab}

{SUMMARY}""")
nbf.validate(nb); nbf.write(nb,root+"entries/emmorey-2025/reproduce_emmorey_2025.ipynb")
PY
cat > $TMPDIR/w/out.py <<'PY'
R,P,N,B="reproduced","partially_reproduced","not_reproduced","blocked"
OUT={
"table1-groups-reading-matched":(R,0,"No score differs between the groups at p < 0.05, one-tailed (PPVT p = 0.105, Passage Comprehension p = 0.074, Reading Fluency p = 0.109) or two-tailed (p = 0.148 or more). The Passage Comprehension means match Table 1; the deaf means of the other two are 0.3 and 0.5 points below it."),
"table3-accuracy":(R,0,"All ten means are within 10% of Table 3 with either reading of the control row. The largest gap is 2.3 points (hearing, word order violations, 94.3 against 92). Agreement violations are far the lowest, at 36.6% in deaf and 46.9% in hearing participants."),
"fig3-hearing-better-dprime":(R,1,"Under the adopted reading all four d' scores are higher in hearing participants with one-tailed p < 0.05 (semantic 0.0057, double 0.0468, word order 0.0034, overall 0.0046). Double violations are at the edge: two-tailed p = 0.0935, and with own controls and the log-linear correction one-tailed p = 0.0509, which would make the outcome partially reproduced. The t values run from 1.70 to 2.81, a narrower range than the paper's 1.57 to 3.96, and none reaches the paper's p < .002."),
"fig3-agreement-dprime-no-group-difference":(N,1,"d' for agreement violations is 0.79 in deaf and 1.27 in hearing participants, t = 1.70, one-tailed p = 0.0471, where the paper has t = 0.43. The two-tailed p is 0.0943. Of the four readings, three give p < 0.05 and one (own control, log-linear) gives p = 0.0574. The t is 1.60 or more in all of them, so none comes near the paper's value."),
"dprime-agreement-lowest":(R,0,"In both groups and under all eight readings d' for agreement violations is lower than for each other type, by 1.25 to 2.15, with p = 0.0001 or less."),
"dprime-semantic-double-no-difference":(N,1,"Semantic and double violations do not differ in either group (p = 0.27 and 0.65), nor do word order and double violations in deaf participants (p = 0.55). Word order violations have a higher d' than semantic ones in deaf participants, by 0.64, p = 0.0121, which the paper does not find. This comparison loses significance when the controls are pooled (p = 0.13) or the types are treated as independent (p = 0.12), and the claim then holds."),
"dprime-hearing-word-order-highest":(R,1,"Hearing participants' d' is higher for word order violations than for semantic (by 0.71) and double violations (by 0.57), both p < 0.0001. Three repeated-measures readings of four, and all with own controls, agree at p < 0.05; with pooled controls and independent types neither difference is significant."),
"table4-reading-dprime-semantic-double-overall":(R,0,"All six correlations are positive with p < 0.01 under every reading. Under the adopted one r is .582 and .640 for semantic, .560 and .652 for double and .630 and .599 for all violations (deaf, hearing), somewhat above Table 4."),
"table4-reading-dprime-agreement-none":(N,0,"In deaf participants the correlation is not significant (r = .203, p = 0.27). In hearing participants it is, r = .452, p = 0.0106, against .295 in Table 4, and p stays below 0.02 under all four readings."),
"table4-reading-dprime-word-order-deaf-only":(R,1,"The correlation is .628 (p = 0.0002) in deaf participants and .351 (p = 0.0530) in hearing ones. The absence in hearing participants is marginal: under the other three readings their correlation is .370 to .419 with p < 0.05, which would make the outcome partially reproduced. The deaf correlation is the larger under every reading, as the Results and Table 4 have it and not as the Discussion says."),
"fig4-semantic-n400":(R,0,"Semantic violations are more negative than controls by 0.92 uV, F(1,60) = 17.43, p < 0.0001 (paper F = 10.52). All four readings agree, with F of 10.07 or more. Without artifact rejection the effect is lost (p = 0.26)."),
"fig4-semantic-n400-group-interaction":(R,0,"Group x Violation has F(1,60) = 7.80, p = 0.0070 (paper 4.03, p = .0492), with a difference of -1.53 uV in deaf and -0.30 uV in hearing participants. All four readings agree. With a peak-to-peak threshold p is 0.09 and only the interaction with Laterality is significant."),
"fig4a-semantic-n400-deaf":(P,0,"Deaf participants show the N400 effect (-1.53 uV, F(1,30) = 23.42, p < 0.0001; 25 of 31 participants). Its interaction with Laterality is significant (p = 0.0113), but that with Anteriority is not (p = 0.0917, paper .0033), though the effect is larger over the nine central-posterior sites (-1.73 uV) than over the other six (-1.24 uV). No reading gives both interactions."),
"fig4b-semantic-n400-hearing-trend":(N,1,"There is no main effect in hearing participants (-0.30 uV), but Violation interacts with Laterality (p = 0.0358) and with Anteriority (p < 0.05), where the paper reports only a trend for the latter (p = .0718). With the threshold on the eye channels no effect is significant and Violation x Anteriority has p = 0.0768, close to the paper."),
"semantic-control-n400-no-group-difference":(R,1,"Control words give -0.16 uV in deaf and -1.38 uV in hearing participants over the 15 sites, t(60) = 1.95, p = 0.0560, and p = 0.1764 over the nine central-posterior sites. The absence is marginal over 15 sites: with the threshold on the eye channels p is 0.029 and 0.034 there. The difference has the direction that would shrink the hearing group's N400 effect."),
"fig4b-semantic-p600-hearing-right":(R,1,"Group x Violation x Laterality has p = 0.0037 and, in hearing participants, Violation x Laterality has p = 0.0234, with +0.47 uV over right and +0.06 uV over left sites. There is no main effect (p = 0.4578). With the threshold on the eye channels neither interaction is significant (p = 0.22 and 0.41)."),
"fig4a-semantic-p600-deaf-none":(R,1,"No effect of semantic violations is significant in deaf participants in the P600 window (smallest p = 0.0585; difference -0.68 uV). With the threshold on the eye channels there is a significant negativity (-1.07 uV, p = 0.0338). There is no sign of a positivity under any reading."),
"fig4cd-semantic-final-n400":(R,0,"The final word is more negative after a semantic violation by 1.09 uV, F(1,60) = 14.84, p = 0.0003 (paper 13.21). All eight readings agree."),
"fig5-agreement-n400-none":(R,0,"No effect of agreement violations is significant in the N400 window (smallest p = 0.2585; difference -0.40 uV in deaf and +0.14 uV in hearing participants). All four readings agree."),
"fig5-agreement-p600-group-interaction":(N,1,"The hearing group's positivity is larger (+1.00 uV against -0.11 uV), but Group x Violation has F(1,60) = 3.65, p = 0.0610, just short of 0.05 (paper 5.41, p = .0234). The other three named readings give p = 0.0209 to 0.0464, so the outcome turns on the reading. The direction is the paper's in all of them. The main effect has p = 0.1320 (paper .12)."),
"fig5b-agreement-p600-hearing":(R,0,"Hearing participants show a positivity of 1.00 uV to agreement violations, F(1,30) = 7.17, p = 0.0119 (paper 6.61, p = .0153); 21 of 31 participants have it. All four readings agree."),
"fig5a-agreement-p600-deaf-none":(R,0,"No effect of agreement violations is significant in deaf participants (smallest p = 0.0804; difference -0.11 uV). All four readings agree."),
"fig5cd-agreement-final-n400":(R,1,"The final word is more negative after an agreement violation by 0.74 uV, F(1,60) = 8.10, p = 0.0061 (paper 7.1), about equally in deaf (-0.73 uV) and hearing (-0.74 uV) participants. Six of eight readings agree; the threshold on the eye channels with the left mastoid reference gives p = 0.0800 and 0.1016."),
"fig6-double-n400":(R,0,"Double violations are more negative than controls by 1.30 uV, F(1,60) = 13.92, p = 0.0004 (paper 21.61). All four readings agree. Group x Violation x Laterality is significant too, p = 0.0077 (paper .0255)."),
"fig6a-double-n400-deaf":(R,0,"Deaf participants show an N400 effect of -2.09 uV, F(1,30) = 13.04, p = 0.0011 (27 of 31 participants), with a three-way interaction (p = 0.0065). It is larger over the nine central-posterior sites (-2.47 uV) than over the other six (-1.51 uV). All four readings agree."),
"fig6b-double-n400-hearing":(R,0,"In hearing participants Violation x Anteriority has F(4,120) = 13.34, p < 0.0001, with -1.18 uV over the nine central-posterior sites and +0.48 uV over the other six. All four readings agree."),
"fig6-double-p600-group-interaction":(R,0,"Group x Violation has F(1,60) = 4.81, p = 0.0322 (paper 4.26, p = .0434), with -0.87 uV in deaf and +0.68 uV in hearing participants and no main effect (p = 0.7827). All four readings agree."),
"fig6a-double-p600-deaf-right-negativity":(N,0,"The effect is more negative over right (-1.14 uV) than left sites (-0.65 uV), the paper's direction, but the three-way interaction is not significant: F(8,240) = 1.63, p = 0.1732, and p = 0.0508 with the threshold on the eye channels (paper 2.71, p = .0263). No P600 is seen in this group."),
"fig6b-double-p600-hearing-posterior":(R,1,"Over the nine central-posterior sites hearing participants show a positivity of 0.95 uV, F(1,30) = 5.58, p = 0.0249 (paper 4.83, p = .0358), and over the 15 sites no effect is significant (smallest p = 0.0764). The readings differ: with averaged mastoids the main effect over 15 sites is significant (p = 0.0459), and with the eye threshold and left mastoid the nine-site effect is not (p = 0.1105). Within the nine sites one interaction with scalp site has p = 0.0197, where the paper has all p > .08."),
"fig6cd-double-final-n400":(R,0,"The final word is more negative after a double violation by 1.37 uV, F(1,60) = 21.08, p < 0.0001 (paper 16.07). All eight readings agree."),
"fig7a-word-order-n400-deaf-right":(R,0,"In deaf participants Violation x Laterality has F(2,60) = 8.42, p = 0.0022 (paper 8.52, p = .002), with -1.15 uV over right and -0.43 uV over left sites. All four readings agree. Unlike the paper, the group ANOVA also has a significant Violation x Laterality (p = 0.0014), and Group x Violation x Anteriority is not marginal (p = 0.46)."),
"fig7b-word-order-n400-hearing-none":(R,0,"In hearing participants no interaction with word order violations is significant in the N400 window (smallest p = 0.2230), and the mean difference is -0.02 uV. All four readings agree."),
"fig7-word-order-p600":(R,0,"Word order violations are more positive than controls by 1.39 uV, F(1,60) = 16.62, p = 0.0001 (paper 22.84), and no interaction with Group is significant (smallest p = 0.2906). All four readings agree."),
"fig7a-word-order-p600-deaf":(R,0,"Deaf participants show a positivity of 1.43 uV, F(1,30) = 9.82, p = 0.0038 (paper 18.58); 23 of 31 have it. All four readings agree. Two interactions with scalp site are significant (p = 0.0353 and 0.0256), where the paper has all p > .07."),
"fig7b-word-order-p600-hearing":(P,1,"Hearing participants show a positivity of 1.35 uV, F(1,30) = 7.10, p = 0.0123 (paper 6.3). It is larger over the nine central-posterior sites (+1.72 uV) than over the other six (+0.81 uV), but Violation x Anteriority is not significant (p = 0.1316, paper .0071). With the threshold on the eye channels it is (p = 0.0278), and the claim is then reproduced."),
"fig7cd-word-order-final-n400":(R,0,"The final word is more negative after a word order violation by 2.17 uV, F(1,60) = 56.36, p < 0.0001 (paper 70.75), the largest of the final-word effects. All eight readings agree."),
"final-word-n400-no-group-difference":(R,0,"No interaction of Group and Violation is significant at the final word for any violation type (smallest p = 0.1253). All eight readings agree. With an added 0.1 Hz high-pass filter, a variant, one interaction with Laterality reaches p < 0.05 for agreement and for double violations."),
"table5-deaf-erp-reading-none":(R,0,"None of the five critical-word effects correlates with reading comprehension in deaf participants: r from .034 to .223, smallest p = 0.2282. All four readings agree. With a 75 uV threshold, a variant, the agreement P600 reaches r = .366, p = 0.043."),
"table5-hearing-semantic-n400-reading":(N,0,"The correlation in hearing participants is positive but small, r = .102, p = 0.5858, against .374 in the paper. Under the other readings it is .068 to .242, and no reading or variant gives p < 0.05."),
"table5-hearing-p600-reading":(P,1,"In hearing participants the agreement P600 correlates with reading, r = .406, p = 0.0234 (paper .327, p = .072). The double P600 has r = .342, p = 0.0599, short of 0.05 (paper .446). The other three named readings give both parts of the claim."),
"table5-final-word-reading-none":(N,1,"In deaf participants no correlation is significant. In hearing participants two are, both negative: double violations r = -.374, p = 0.0383, and word order violations r = -.356, p = 0.0492, so better readers have a larger final-word effect. With the 350 to 500 ms window and the left mastoid reference none is significant; with averaged mastoids some are in either window. Eight correlations are tested without correction, and none would survive one."),
"table7-hearing-agreement-p600-predicts-reading":(B,0,"The regression includes years of education, which the dataset does not hold. With years guessed from the highest degree, which is not a test of the claim, the agreement P600 coefficient in hearing participants is +0.379, p = 0.181 (paper +.394, p = .064)."),
"table6-7-other-predictors-none":(B,0,"Years of education, a predictor in every block, is not in the dataset. The coefficients printed above use years guessed from the highest degree and are not a test of the claim."),
}
SUMMARY="""**How the analysis differs from the paper's.** The deposited EEG had already been band-pass filtered at 0.01 to 30 Hz. The paper does not say how artifacts were found, so a voltage threshold set to its rejection rates stands in for its method. The names of the six prefrontal and frontal sites are a reading, as Figure 2 was not available. The d' formula, the reference, the final-word window and the error term of the Tukey tests are readings too. Where these change an outcome the table says so.

**What was found about the dataset.**

- Years of education, a predictor in all the paper's regressions, are missing.
- The EEG, called raw in the paper, was band-pass filtered before deposit. The files' history says 0.01 to 30 Hz and the JSON sidecars say 0.1 to 30 Hz.
- The deaf group's ASL-SRT scores have a mean of 13.67 and a maximum of 20, where the paper gives a mean of 23.6 on a 35-sentence test.
- The events file has no description of its codes and several columns of `participants.tsv` have none. The codes are explained in `code/CODING.xlsx`.
- 188 of 136,580 events have codes that are defined nowhere, 18 sentences have no usable response code, and one recording (sub-35) lacks a sentence.
- The four excluded participants are not deposited or mentioned.
- Two deaf-group means differ slightly from Table 1."""
PY
cd $TMPDIR/w && uv pip install -q -p v nbformat pyyaml && v/bin/python build.py out.py && cd - >/dev/null
cat > entries/emmorey-2025/entry.yaml <<'E'
schema_version: 1
name: emmorey-2025
type: reproduction
title: Sentence reading in deaf and hearing adults, N400 and P600 (Emmorey et al. 2025)
description: Tests the findings of Emmorey, Akers, Martinez, Midgley and Holcomb (2025) on OpenNeuro
  ds005296, the EEG, responses and reading scores of 31 deaf signers and 31 hearing readers who
  judged sentences with semantic, agreement, double and word order violations. It rebuilds the
  accuracy and d-prime scores, the N400 and P600 effects at the critical and final words, and their
  correlations with reading comprehension, under every reading of the methods the paper leaves open.
  The regressions need years of education, which are not in the dataset.
license: Apache-2.0
notebooks:
- path: reproduce_emmorey_2025.ipynb
  title: Reproducing Emmorey et al. (2025) from OpenNeuro ds005296
  runtime_minutes: 4
helpers:
- deafread.py
- criteria.py
related:
- id: openneuro:ds005296/1.0.1
  relation: uses_data
- id: doi:10.1016/j.neuropsychologia.2025.109171
  relation: reproduces
E
time python tools/entry.py lock entries/emmorey-2025 2>&1 | tail -5; time python tools/entry.py run entries/emmorey-2025 2>&1 | tail -40; date -u
```

```
wrote emmorey-2025/requirements.lock.txt (Python 3.13, with hashes)

real	0m0.331s
user	0m0.269s
sys	0m0.062s
Installed kernelspec registry-emmorey-2025 in executed/emmorey-2025/.venv/share/jupyter/kernels/registry-emmorey-2025
pass  reproduce_emmorey_2025.ipynb  (116 s)

real	1m59.718s
user	4m40.771s
sys	0m39.777s
Tue Dec 29 14:08:39 UTC 2026
```

**Agent**

The full run passes in 116 s. I'll read the executed output against the text, and profile one recording at the same time to see where the load can be sped up.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/prof.py <<'E'
import sys,time; sys.path.insert(0,"entries/emmorey-2025")
import deafread as d,numpy as np
f=d.snapshot_files(); t=time.time(); x=d.load_eeg(f,9); print("dl",time.time()-t)
t=time.time(); y=d._filt(x,"lowpass",15); print("filt",time.time()-t)
from scipy import signal
sos=signal.butter(2,15,"lowpass",fs=500,output="sos")
t=time.time(); y2=signal.sosfiltfilt(sos,x.T.astype(float)).T.astype("f4"); print("2d",time.time()-t,np.abs(y-y2).max())
t=time.time(); X=np.ascontiguousarray(x.T); o=np.empty_like(X)
for c in range(32): o[c]=signal.sosfiltfilt(sos,X[c].astype(float))
y3=np.ascontiguousarray(o.T); print("transposed",time.time()-t,np.abs(y-y3).max())
E
$TMPDIR/w/v/bin/python $TMPDIR/w/prof.py
python3 - <<'E'
import json
n=json.load(open("executed/emmorey-2025/reproduce_emmorey_2025.ipynb"))
import base64,os
for c in n["cells"]:
    if c["cell_type"]!="code": continue
    t=c["metadata"].get("tags",[])
    out=""
    for o in c["outputs"]:
        if "text" in o: out+="".join(o["text"])
        elif "data" in o:
            if "image/png" in o["data"]: open(os.environ["TMPDIR"]+"/fig.png","wb").write(base64.b64decode(o["data"]["image/png"]))
            else: out+="".join(o["data"].get("text/plain",""))
    if "Checksums" in out: out=out[:600]
    if any(x.startswith("claim:fig") and "fig3" not in x or "table5" in x for x in t): 
        k=out.split("\nVariants")[0]; print("##",t, "agree" in k, k.split("]")[1][:30].strip()); continue
    print("##",t,out[:3800])
E
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig.png"
}
```

```
<persisted-output>
Output too large (36.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5082243d-629e-44dc-959f-dc7e86ce60b9/tool-results/bo4vlejkb.txt

Preview (first 2KB):
dl 1.9260921478271484
filt 1.114142656326294
2d 0.7917866706848145 0.0
transposed 0.9627623558044434 0.0
## [] loaded 62 recordings of ds005296 1.0.1 in 93 s

## ['sanity'] Files that differ between snapshots 1.0.0 and 1.0.1: ['CHANGES', 'dataset_description.json']
Checksums of the files read:
   participants.tsv 7613ee5601e5cf1a095ea74a8af18e874461e9bc
   code/CODING.xlsx SHA256E-s17046--5108bc65091fccdf847d5112d329eca24597f867ba4511d09a9bcac2d3dce392.xlsx
   stimuli/sentece-lists.xlsx SHA256E-s1018005--e91de66ca1f6744c24bd518cfd39043f50b68c79ff54adfc24cf69913ee526dc.xlsx
   sub-1/eeg/sub-1_eeg.fdt SHA256E-s125510400--b13dc0d067315eda632c37112663d54cfbba3faf6de5e0c60aea5e683ee69f00.fdt
   sub-1/eeg/sub-1_eeg.set SHA256E-s8527216--f72f44c380523a1335bc5d34d315ab9e
## ['sanity'] Participants: {'deaf': 31, 'hearing': 31}
deaf: age 33.1 (SD 7.3, 18 to 53), men 18, not right-handed 4
hearing: age 32.0 (SD 9.4, 20 to 58), men 17, not right-handed 4
[... 21 more lines not kept]
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5082243d-629e-44dc-959f-dc7e86ce60b9/tool-results/bo4vlejkb.txt",
 "offset": 36
}
```

```
36	   Her kitten often [scratches] people when scared.
37	
38	semantic (codes 31 to 36), critical word in brackets:
39	   His turtle slowly [skips] along the ground.
40	   The lion typically [invests] small animals.
41	   The announcement unfortunately [smells] that the game is cancelled.
42	
43	agreement (codes 21 to 26), critical word in brackets:
44	   The computer programs only [works] on Windows.
45	   The competent doctors carefully [diagnoses] the patients.
46	   The mosquitoes sometimes [transmits] fatal diseases.
47	
48	double (codes 41 to 46), critical word in brackets:
49	   Their webpages effectively [murders] all of their products.
50	   The hand creams effectively [falsifies] your skin.
51	   The eagles precisely [sells] a squirrel from the air.
52	
53	word order (codes 111 to 116), critical word in brackets:
54	   The Dutch artist painted for much [the] of day.
55	   Our cat will eat food [a] from bowl.
[... 414 more lines not kept]
```

**Agent**

All results match the text I drafted except a few sentences, which I'm correcting. I'm also trimming the filter cost, then writing the README and the attempt record.

**Agent calls Bash**

```bash
python3 - <<'E'
import os
p="entries/emmorey-2025/deafread.py"; s=open(p).read()
a=s.index("def _filt("); b=s.index("def word_average(")
s=s[:a]+'''def _filt(x, band, fc, fs=FS):
    sos = signal.butter(2, fc, band, fs=fs, output="sos")
    return signal.sosfiltfilt(sos, x.T.astype(float)).T.astype("f4")


def _windows(y, on, fs=FS):
    """Baseline-corrected window means, onsets x channels x windows. y is sampled at fs."""
    out = np.full((len(on), y.shape[1], len(WINDOWS)), np.nan, "f4")
    at = lambda ms: round(ms * fs / 1000)
    for k, o in enumerate(on):
        o = round(o * fs / FS)
        if o < at(100) or o + at(1000) > len(y):
            continue
        b = y[o - at(100):o].mean(0)
        for w, (a, z) in enumerate(WINDOWS.values()):
            out[k, :, w] = y[o + at(a):o + at(z) + 1].mean(0) - b
    return out


'''+s[b:]
s=s.replace('''    h = _filt(y, "highpass", 0.1)            # variant only''','''    h = _filt(y[::2], "highpass", 0.1, FS / 2)   # variant only, at 250 Hz''')
s=s.replace('_windows(h, on)','_windows(h, on, FS / 2)')
open(p,"w").write(s)
p="entries/emmorey-2025/criteria.py"; s=open(p).read()
s=s.replace('''significant: {list(t.index[t.p < A]) or 'none'}; "''','''significant: "
                + (", ".join(f"{i} ({pv(t.p[i])})" for i in t.index[t.p < A]) or "none") + "; "''')
open(p,"w").write(s)
p=os.environ["TMPDIR"]+"/w/build.py"; s=open(p).read()
s=s.replace("\n    cr.table([(k, test(e)) for k, e in VARIANTS.items()])","\n    _ = cr.table([(k, test(e)) for k, e in VARIANTS.items()])").replace("\ncr.table([(q, cr.control","\n_ = cr.table([(q, cr.control").replace('years guessed','years guessed')
open(p,"w").write(s)
p=os.environ["TMPDIR"]+"/w/out.py"; s=open(p).read()
s=s.replace("Three repeated-measures readings of four, and all with own controls, agree at p < 0.05; with","Six of eight readings agree; with").replace("with p = 0.0001 or less.","all p < 0.0001.")
open(p,"w").write(s)
E
grep -n -A12 "def none_significant" entries/emmorey-2025/criteria.py
cat > $TMPDIR/w/cmp.py <<'E'
import sys,pickle,time; sys.path.insert(0,"entries/emmorey-2025")
import deafread as d,criteria as c,numpy as np,os
R,ev,p=pickle.load(open(os.environ["TMPDIR"]+"/w/all.pkl","rb")); f=d.snapshot_files()
t=time.time(); n=d.load_all(f,ev,2,[9,35]); print(time.time()-t)
for r in n:
    o=R[r["sub"]-1]; print(np.nanmax(abs(r["crit"]-o["crit"])),np.nanmax(abs(r["crit_hp"]-o["crit_hp"])),np.nanmedian(abs(r["crit_hp"]-o["crit_hp"])),abs(r["word"][0][0]-o["word"][0][0]).max())
g=p.group.values; e=c.ERP(R,p.WJ_passage_score.values.astype(float),100,d.EYE+d.SCALP); print(c.TESTS["fig4b-semantic-n400-hearing-trend"][0](e))
E
$TMPDIR/w/v/bin/python $TMPDIR/w/cmp.py
```

```
76:def none_significant(viol, pos, win, group=None, only=None):
77-    def test(e):
78-        t = e.anova(viol, pos, win, group)
79-        if only:
80-            t = t[[only(i) for i in t.index]]
81-        low = t.p.idxmin()
82-        gs = [group] if group else [D, H]
83-        return (N if (t.p < A).any() else R,
84-                f"smallest p: {f(t, low)}; significant: "
85-                + (", ".join(f"{i} ({pv(t.p[i])})" for i in t.index[t.p < A]) or "none") + "; "
86-                "difference " + ", ".join(f"{g} {e.diff(viol, pos, win, g):+.2f}" for g in gs)
87-                + " uV")
88-    return test
3.9639508724212646
3.0517578e-05 1.5400162 0.08674717 0.0
0.00030517578 3.6488037 0.07677466 0.0
('not_reproduced', 'smallest p: Violation x Laterality F(2,60) = 3.91, p = 0.0358; significant: Violation x Laterality (p = 0.0358), Violation x Anteriority (p = 0.0365); difference hearing -0.30 uV')
```

**Agent calls Bash**

```bash
sed -i 's/with Anteriority (p < 0.05)/with Anteriority (p = 0.0365)/' $TMPDIR/w/out.py
cat > entries/emmorey-2025/README.md <<'E'
# Emmorey et al. (2025) from OpenNeuro ds005296

Tests the findings of [Emmorey, Akers, Martinez, Midgley and Holcomb (2025)](https://doi.org/10.1016/j.neuropsychologia.2025.109171)
on [OpenNeuro ds005296](https://openneuro.org/datasets/ds005296/versions/1.0.1), snapshot 1.0.1: EEG,
responses and reading scores of 31 deaf signers and 31 hearing readers who judged sentences with
semantic, verb agreement, double and word order violations.

TABLE

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The paper leaves some methods open: how artifacts were found, the d' formula, whether the data were
re-referenced, the final-word window and the error term of its Tukey tests. The notebook runs every
reading the claims file names. Where they disagree, the outcome is that of one adopted reading and
is marked as resting on an assumption.

Checks made on the data: group sizes, ages, sex and handedness against the paper; no recording
deposited twice; the order of the event codes against the stimulus lists; the condition codes against
the sentences; the event times against the EEG response to each word, through each session and after
its pauses; and the ANOVA code against statsmodels.

- `reproduce_emmorey_2025.ipynb`: the analysis, about two minutes, most of it streaming 9 GB of EEG.
- `deafread.py`: loading, trials, filtering, artifact rejection, averages, ANOVA, d' and Tukey tests.
  Other notebooks on this dataset can import it.
- `criteria.py`: the criteria of the claims file as code.

The attempt record is [`attempts/emmorey-2025-01.yaml`](../../attempts/emmorey-2025-01.yaml).
E
cat > $TMPDIR/w/rec.py <<'PY'
import yaml,sys,textwrap
root=""
exec(open(sys.argv[1]).read())
C={c["id"]:c for c in yaml.safe_load(open(root+"claims/emmorey-2025.yaml"))["claims"]}
nbk="reproduce_emmorey_2025.ipynb"
ART="The paper gives no artifact method (Methods, Data acquisition and analysis, paragraph 2, only says that trials with artifact, including eye movements and blinks, within 1000 ms were removed). A voltage threshold is used, set to the value whose rejection rates are nearest to the paper's 9.3% and 7.8% (100 uV on eye and scalp channels, giving 8.1% and 8.8%; 70 uV on the eye channels, giving 9.6% and 7.5%)."
FILT="The deposited EEG was already band-pass filtered at 0.01 to 30 Hz. The 15 Hz low-pass is a zero-phase second-order Butterworth filter, a standard choice."
SITE="The prefrontal and frontal sites (Fp1, Fpz, Fp2, F3, Fz, F4) are the claims file's reading, since Figure 2 was not available."
AS_E="Assumed, since the named readings give different outcomes. Artifacts are sought on the eye and scalp channels, because the paper's wording, artifact including eye movements and blinks, is wider than eye artifacts, and the left mastoid stays the reference, as recorded, because no re-referencing is stated."
AS_W=" The final-word window is 350 to 550 ms, the only N400 window in the Methods."
AS_D="Assumed, since the named readings give different outcomes. False alarms come from each violation's own control (Sentence stimuli has type 1 as the control of types 2 to 4 and type 6 as that of type 5), and rates of 0 or 1 are replaced by 1/(2N) and 1 - 1/(2N), a standard choice."
AS_T=" The Tukey tests use the error term of a repeated-measures ANOVA, because every participant judged all types."
Q_E=" Question for the authors: how were artifacts found (channels, method, threshold), and were the data re-referenced?"
Q_D=" Question for the authors: how was d' calculated (which control sentences, which correction for rates of 0 or 1)?"
outs=[]
for k in C:
    o,a,t=OUT[k]; r=dict(claim=k,outcome=o)
    if o=="blocked": r["blocked_by"]="data_missing"; t="Years of education, a predictor in every regression of Tables 6 and 7, are not in the dataset, which gives the highest degree only, and the paper names no other source. "+("With years guessed from the degree, which is not a test of the claim, the agreement P600 coefficient in hearing participants is +0.379, p = 0.181 (paper +.394, p = .064)." if k.startswith("table7") else "The two double-violation magnitudes and the semantic N400 are available, but the models that hold them cannot be fitted as the paper has them.")
    d=[]
    r["notebook"]=nbk; r["output"]="finding-education" if o=="blocked" else f"claim:{k}"
    if k=="table3-accuracy": r["measured"]=[88.0,77.4,36.6,85.6,84.5,92.2,87.3,46.9,90.2,94.3]; d=["Eighteen of 11159 sentences without a response code are left out."]
    elif k=="table1-groups-reading-matched": d=[]
    elif k.startswith(("fig3","dprime","table4")):
        if a: d=[AS_D+(AS_T if k.startswith("dprime") else "")]; t+=Q_D+(" Which ANOVA stands behind the Tukey tests?" if k.startswith("dprime") else "")
        else: d=["The paper does not give its d' formula. Every reading of the control sentences and of the correction for rates of 0 or 1 was run, and all give this outcome."]
        if k in("fig3-hearing-better-dprime",): d.append("Overall d' pools the hits of the four violation types and the false alarms of all controls.")
    elif o!="blocked":
        d=[ART,FILT] + ([] if k.startswith("table5") or k.startswith("semantic-control") else [SITE])
        if a: d.append(AS_E+(AS_W if "final" in k else "")+(" The 15 sites of the ANOVAs are used, as the paper names no others for this test." if k.startswith("semantic-control") else "")); t+=Q_E+(" Which final-word window was used, 350 to 550 or 350 to 500 ms?" if k=="table5-final-word-reading-none" else "")
    if a: r["assumed"]=True
    r["notes"]=t.replace("printed above ","")
    if d: r["deviations"]=d
    outs.append(r)
F=lambda kind,st,sev=None,out=None,about=None,**k:{**dict(kind=kind,statement=st),**({"about":about} if about else {}),**({"severity":sev} if sev else {}),**k,**({"notebook":nbk,"output":out} if out else {})}
V={"versions":["1.0.0","1.0.1"]}
finds=[
F("data_missing","Years of education are not in the dataset. participants.tsv gives only the highest degree. The paper's multiple regressions (Tables 6 and 7) all include years of education, so two claims cannot be tested.","major","finding-education",**V),
F("metadata_error","The paper calls the deposited EEG raw, but the processing history in all 62 .set files shows a band-pass filter of 0.01 to 30 Hz (second-order Butterworth) applied before deposit. The JSON sidecars give another pass band, .1-30Hz. The unfiltered recording, from DC to 200 Hz, is not available.","major","finding-filter",**V),
F("other","The ASL-SRT scores of the deaf group have a mean of 13.67 (SD 3.61) and range from 5 to 20 in 30 participants. The paper's Table 1 gives a mean of 23.6 (SD 5.3) for the 35-sentence version. The column has no description, so it cannot be told which version or scoring it holds.","major","finding-asl-srt","data",**V),
F("metadata_insufficient","The events JSON file is empty, seven columns of participants.tsv have an empty description (among them all scores), the Group codes 1 and 2 are not explained, and the channels files give no type or unit. The event codes are explained in code/CODING.xlsx, group 1 can be told by its ASL scores, and the EEG values are consistent with microvolts. The README describes a keyboard and a headset for verbal responses, where the paper has a gamepad.","minor","finding-descriptions",**V),
F("metadata_insufficient","Of 136580 events, 188 have codes defined nowhere in the dataset, 116 of them the code 255, which mostly follows the question mark, and 11 the code 700001, in seven recordings. Eighteen sentences have no usable response code, sub-14 and sub-50 each lack a final-word code, and sub-35 lacks one sentence.","minor","finding-event-codes",**V),
F("selection_undocumented","The dataset holds the 62 participants the paper analysed and does not mention the four it excluded. The running numbers in the original file names skip two in each group. The same names mark four deaf participants (sub-8, sub-15, sub-18 and sub-20) with the letter N, which all hearing participants have, and the other 27 with D. These four have ASL scores, which fits their group label, but the letter is not explained.","minor","finding-selection","data",**V),
F("other","Two deaf-group means differ slightly from the paper's Table 1, PPVT 197.81 (paper 198.1) and Reading Fluency 78.42 (paper 78.9). The hearing means and both Passage Comprehension means match.","minor","finding-scores","data",**V),
F("methods_unavailable","The paper does not say how trials with artifact were found. Which channels, which measure (absolute voltage, peak-to-peak or another) and which threshold were used, was the threshold the same for all participants, and were the data re-referenced from the left mastoid? Eleven ERP outcomes depend on the answer."),
F("methods_unavailable","The paper does not give its d' formula. Which control sentences give the false alarm rate for each violation type, how were rates of 0 or 1 handled, were the t-tests one-tailed, and which ANOVA and error term stand behind the Tukey tests? The outcomes of four behavioural claims depend on the answer. No reading run here gives the printed t(60) = -0.43 for agreement violations; the values are 1.60 to 1.87 in size."),
F("methods_unavailable","The Methods and figure legends give the final-word N400 window as 350 to 550 ms and the headings of the Results as 350 to 500 ms. Which was used? The outcome on final-word effects and reading comprehension depends on it."),
F("paper_inconsistency","The printed t(60) values from -1.57 to -3.96 are given with all p < .002, but t(60) = -1.57 has p = .06 one-tailed and .12 two-tailed."),
F("paper_inconsistency","The Discussion (paragraph 2) says that only hearing readers showed an association between reading ability and sensitivity to word order violations. The Results and Table 4 say only deaf readers did, and the deposited data give the larger correlation in deaf readers."),
F("paper_inconsistency","The rejected trials are given as 11.4 (9.3%) and 8.7 (7.8%), which implies about 123 and 112 trials per participant. The design and the event files have 180."),
]
ne=sum(1 for k in OUT if OUT[k][1] and not k.startswith(("fig3","dprime","table4"))); nd=sum(1 for k in OUT if OUT[k][1] and k.startswith(("fig3","dprime","table4"))); print("assumed ERP",ne,"behav",nd)
w={11:"Eleven",12:"Twelve",10:"Ten",9:"Nine"}; n={3:"three",4:"four",5:"five",6:"six"}
finds[7]["statement"]=finds[7]["statement"].replace("Eleven",w[ne]); finds[8]["statement"]=finds[8]["statement"].replace("four behavioural",n[nd]+" behavioural")
rec=dict(schema_version=3,id="emmorey-2025-01",datasets=[dict(archive="openneuro",id="ds005296",version="1.0.1",doi="10.18112/openneuro.ds005296.v1.0.1",relation="primary")],paper="doi:10.1016/j.neuropsychologia.2025.109171",date="2026-12-29",entry="emmorey-2025",
 provenance=dict(kind="agent",accountable=dict(name="CatalystNeuro"),agent=dict(harness="Claude Code",model="claude-opus-5-6",protocol="pilot-20"),runner=dict(platform="GitHub Actions",url="https://github.com/encorescience/encore-registry/actions/runs/52533092555")),
 outcomes=outs,findings=finds)
yaml.safe_dump(rec,open(root+"attempts/emmorey-2025-01.yaml","w"),sort_keys=False,width=98,allow_unicode=True)
from collections import Counter; print(Counter(v[0] for v in OUT.values()))
p=root+"entries/emmorey-2025/README.md"; s=open(p).read()
short=lambda k:C[k]["statement"].split("\n")[0]
tab="| Claim | Outcome |\n|---|---|\n"+"\n".join(f"| {' '.join(C[k]['statement'].split())} | {'Blocked: data missing' if o=='blocked' else o.replace('_',' ').capitalize()}{' (assumption)' if a else ''} |" for k,(o,a,_) in OUT.items())
open(p,"w").write(s.replace("TABLE",tab))
E=open(p).read()
PY
cd $TMPDIR/w && v/bin/python rec.py out.py && v/bin/python build.py out.py; cd - >/dev/null
sed -i 's/runtime_minutes: 4/runtime_minutes: 2/' entries/emmorey-2025/entry.yaml
time python tools/entry.py all entries/emmorey-2025 2>&1 | tail -20
python - <<'E'
import json,yaml,re
n=json.load(open("executed/emmorey-2025/reproduce_emmorey_2025.ipynb")); rec=yaml.safe_load(open("attempts/emmorey-2025-01.yaml"))
last=[ "".join("".join(o.get("text","")) for o in c["outputs"]) for c in n["cells"] if c["cell_type"]=="code"]
got={l.split()[0]:l.split()[1:] for l in last[-1].splitlines() if len(l.split())==3}
for o in rec["outcomes"]:
    g=got.get(o["claim"]); 
    if o["outcome"]=="blocked": print("blocked",o["claim"],g); continue
    if g!=[o["outcome"],str(o.get("assumed",False))]: print("DIFF",o["claim"],g,o["outcome"],o.get("assumed"))
print(last[-1][-60:], last[0])
# every number in a result must be printed in its own cell
prev=""
norm=lambda s:s.replace("+","").replace("−","-")
for c in n["cells"]:
    if c["cell_type"]=="code": prev=norm("".join("".join(o.get("text","")) for o in c["outputs"]))
    else:
        s="".join(c["source"])
        if s.startswith("**Result"):
            miss=[x for x in re.findall(r"-?\d*\.\d+",s) if x.lstrip("-").rstrip("0") not in prev and x not in prev]
            if miss: print(s[:70].replace("\n"," "),miss)
for c in n["cells"]:
    if "claim:final-word-n400-no-group-difference" in c["metadata"].get("tags",[]): print("".join(c["outputs"][0]["text"])[-1500:])
E
date -u
```

```
assumed ERP 10 behav 5
Counter({'reproduced': 30, 'not_reproduced': 8, 'partially_reproduced': 3, 'blocked': 2})
Installed kernelspec registry-emmorey-2025 in executed/emmorey-2025/.venv/share/jupyter/kernels/registry-emmorey-2025
0 error(s)
pass  reproduce_emmorey_2025.ipynb  (88 s)

real	1m46.999s
user	2m58.590s
sys	0m47.006s
blocked table7-hearing-agreement-p600-predicts-reading None
blocked table6-7-other-predictors-none None
duced                         True

Whole notebook: 1.3 min
 loaded 62 recordings of ds005296 1.0.1 in 66 s

**Result: reproduced.** No score differs between the groups at p < 0.0 ['0.05', '0.3', '0.5']
**Result: reproduced.** All ten means are within 10% of Table 3 with e ['2.3']
**Result: reproduced.** Under the adopted reading all four d' scores a ['1.57', '3.96', '.002']
**Result: not reproduced.** d' for agreement violations is 0.79 in dea ['0.43']
[... 29 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json
n=json.load(open("executed/emmorey-2025/reproduce_emmorey_2025.ipynb"))
for c in n["cells"]:
    for t in c["metadata"].get("tags",[]):
        if t in("claim:final-word-n400-no-group-difference","claim:table5-deaf-erp-reading-none","claim:table5-final-word-reading-none","claim:fig4-semantic-n400","claim:fig6-double-n400","claim:semantic-control-n400-no-group-difference"):
            o="".join("".join(x.get("text","")) for x in c["outputs"]); print("##",t); print(o[:700]); i=o.find("[0.1 Hz"); print("...",o[i:i+700]); i=o.find("[threshold 75"); print("...",o[i:i+400])
E
grep -c . executed/emmorey-2025/.clean-run.json; git status --short | head
```

```
## claim:fig4-semantic-n400
[eye+scalp threshold, left reference] reproduced
    Violation F(1,60) = 17.43, p < 0.0001; difference -0.92 uV (deaf -1.53, hearing -0.30)
[eye+scalp threshold, mastoids reference] reproduced
    Violation F(1,60) = 17.13, p = 0.0001; difference -0.90 uV (deaf -1.44, hearing -0.35)
[eye threshold, left reference] reproduced
    Violation F(1,60) = 10.07, p = 0.0024; difference -1.10 uV (deaf -1.92, hearing -0.28)
[eye threshold, mastoids reference] reproduced
    Violation F(1,60) = 11.14, p = 0.0015; difference -1.03 uV (deaf -1.73, hearing -0.33)
Named readings all agree.
participants with a negative difference over the 15 sites: 25 of 31 deaf, 17 of 31 hearing (adopted reading)

Variants
... [0.1 Hz high-pass] reproduced
    Violation F(1,60) = 6.73, p = 0.0119; difference -0.72 uV (deaf -1.49, hearing +0.05)
[no rejection] not reproduced
    Violation F(1,60) = 1.29, p = 0.2598; difference -0.48 uV (deaf -1.14, hearing +0.17)

... [threshold 75 uV] reproduced
    Violation F(1,60) = 22.64, p < 0.0001; difference -1.00 uV (deaf -1.69, hearing -0.30)
[... 116 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -i 's/0\.2282/0.2280/; s/p = 0\.0383/p = 0.0380/; s/p = 0\.0492/p = 0.0494/' out.py
sed -i "s/This one was settled when the results were first tabulated, not before\./This one, and the use of the 15 ANOVA sites for the comparison of control words, were settled when the results were first tabulated, not before./" build.py
v/bin/python rec.py out.py && v/bin/python build.py out.py; cd - >/dev/null
python tools/entry.py all entries/emmorey-2025 2>&1 | tail -4 && python tools/entry.py handover entries/emmorey-2025 2>&1 | tail -5
grep -nP "—|\brather\b" entries/emmorey-2025/* attempts/emmorey-2025-01.yaml | grep -v lock | cut -c1-160
git status --short | grep -v '^?? \.'; python tools/entry.py check entries/emmorey-2025; sed -n 1,40p attempts/emmorey-2025-01.yaml; date -u
```

```
assumed ERP 10 behav 5
Counter({'reproduced': 30, 'not_reproduced': 8, 'partially_reproduced': 3, 'blocked': 2})
Installed kernelspec registry-emmorey-2025 in executed/emmorey-2025/.venv/share/jupyter/kernels/registry-emmorey-2025
0 error(s)
pass  reproduce_emmorey_2025.ipynb  (86 s)
wrote executed/emmorey-2025/handover
grep: entries/emmorey-2025/__pycache__: Is a directory
?? attempts/emmorey-2025-01.yaml
?? entries/emmorey-2025/
?? scripts
0 error(s)
schema_version: 3
id: emmorey-2025-01
datasets:
- archive: openneuro
  id: ds005296
  version: 1.0.1
  doi: 10.18112/openneuro.ds005296.v1.0.1
  relation: primary
paper: doi:10.1016/j.neuropsychologia.2025.109171
[... 32 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la scripts | head; rm -r entries/emmorey-2025/__pycache__; ls -la entries/emmorey-2025 executed/emmorey-2025/handover; git status --short --ignored entries attempts | head
```

```
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 29 13:44 scripts
entries/emmorey-2025:
total 268
drwxr-xr-x   3 runner runner  4096 Dec 29 14:15 .
drwxr-xr-x 715 runner runner 28672 Dec 29 13:56 ..
drwxr-xr-x   3 runner runner  4096 Dec 29 14:04 .claude
-rw-r--r--   1 runner runner  8141 Dec 29 14:12 README.md
-rw-r--r--   1 runner runner 15935 Dec 29 14:09 criteria.py
-rw-r--r--   1 runner runner 16924 Dec 29 14:09 deafread.py
-rw-r--r--   1 runner runner  1052 Dec 29 14:10 entry.yaml
-rw-r--r--   1 runner runner 92242 Dec 29 14:12 reproduce_emmorey_2025.ipynb
-rw-r--r--   1 runner runner    60 Dec 29 14:03 requirements.in
-rw-r--r--   1 runner runner 83553 Dec 29 14:06 requirements.lock.txt

executed/emmorey-2025/handover:
total 704
drwxr-xr-x 2 runner runner   4096 Dec 29 14:14 .
drwxr-xr-x 4 runner runner   4096 Dec 29 14:14 ..
-rw-r--r-- 1 runner runner  15935 Dec 29 14:14 criteria.py
-rw-r--r-- 1 runner runner  16924 Dec 29 14:14 deafread.py
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
cd  find entries/emmorey-2025/.claude -ls; git ls-files -o entries/emmorey-2025
```

```
8787583      4 drwxr-xr-x   3 runner   runner       4096 Dec 29 14:04 entries/emmorey-2025/.claude
  8792042      4 drwx------   2 runner   runner       4096 Dec 29 14:04 entries/emmorey-2025/.claude/.cc-writes
entries/emmorey-2025/README.md
entries/emmorey-2025/criteria.py
entries/emmorey-2025/deafread.py
entries/emmorey-2025/entry.yaml
entries/emmorey-2025/reproduce_emmorey_2025.ipynb
entries/emmorey-2025/requirements.in
entries/emmorey-2025/requirements.lock.txt
```

**Agent**

The attempt on emmorey-2025 is finished: 41 of the 43 claims were tested and 2 are blocked. The entry passes its checks and runs from a clean environment. The verifier's package is built, and I have not verified my own work or committed anything.

## 1. Outcomes

30 claims were reproduced, 3 partially reproduced, 8 not reproduced and 2 blocked. An asterisk marks an outcome that rests on an assumption, because the readings of the method the claims file allows disagree.

| Claim | Outcome |
|---|---|
| table1-groups-reading-matched | reproduced |
| table3-accuracy (all ten means within 10%) | reproduced |
| fig3-hearing-better-dprime | reproduced* |
| fig3-agreement-dprime-no-group-difference | not reproduced* (one-tailed p = 0.047) |
| dprime-agreement-lowest | reproduced |
| dprime-semantic-double-no-difference | not reproduced* |
| dprime-hearing-word-order-highest | reproduced* |
| table4-reading-dprime-semantic-double-overall | reproduced |
| table4-reading-dprime-agreement-none | not reproduced (hearing r = .45) |
| table4-reading-dprime-word-order-deaf-only | reproduced* |
| fig4-semantic-n400 | reproduced |
| fig4-semantic-n400-group-interaction | reproduced |
| fig4a-semantic-n400-deaf | partially reproduced |
| fig4b-semantic-n400-hearing-trend | not reproduced* |
| semantic-control-n400-no-group-difference | reproduced* (p = 0.056) |
| fig4b-semantic-p600-hearing-right | reproduced* |
| fig4a-semantic-p600-deaf-none | reproduced* |
| fig4cd-semantic-final-n400 | reproduced |
| fig5-agreement-n400-none | reproduced |
| fig5-agreement-p600-group-interaction | not reproduced* (p = 0.061; the other three readings give p < 0.05) |
| fig5b-agreement-p600-hearing | reproduced |
| fig5a-agreement-p600-deaf-none | reproduced |
| fig5cd-agreement-final-n400 | reproduced* |
| fig6-double-n400 | reproduced |
| fig6a-double-n400-deaf | reproduced |
| fig6b-double-n400-hearing | reproduced |
| fig6-double-p600-group-interaction | reproduced |
| fig6a-double-p600-deaf-right-negativity | not reproduced |
| fig6b-double-p600-hearing-posterior | reproduced* |
| fig6cd-double-final-n400 | reproduced |
| fig7a-word-order-n400-deaf-right | reproduced |
| fig7b-word-order-n400-hearing-none | reproduced |
| fig7-word-order-p600 | reproduced |
| fig7a-word-order-p600-deaf | reproduced |
| fig7b-word-order-p600-hearing | partially reproduced* |
| fig7cd-word-order-final-n400 | reproduced |
| final-word-n400-no-group-difference | reproduced |
| table5-deaf-erp-reading-none | reproduced |
| table5-hearing-semantic-n400-reading | not reproduced (r = .10, paper .37) |
| table5-hearing-p600-reading | partially reproduced* |
| table5-final-word-reading-none | not reproduced* |
| table7-hearing-agreement-p600-predicts-reading | blocked: data missing |
| table6-7-other-predictors-none | blocked: data missing |

## 2. Dataset, assumptions and questions

**Dataset findings**
- **Contents:** it holds the paper's 62 participants. Ages, sex, handedness and accuracy match the paper, and the event codes match the EEG. Snapshots 1.0.0 and 1.0.1 differ only in two text files.
- **Years of education missing (major):** the regressions need it, and only the highest degree is given.
- **EEG is not raw (major):** the files' history shows a 0.01 to 30 Hz filter applied before deposit. The JSON sidecars say 0.1 to 30 Hz.
- **ASL-SRT scores differ (major):** the deaf group's mean is 13.7 (maximum 20), where the paper gives 23.6.
- **Minor problems:**
  - The event and score descriptions are empty.
  - 188 of 136,580 events have undefined codes.
  - The four excluded participants are not mentioned.
  - Two deaf-group means differ slightly from Table 1.
- **Not settled:** the word response comes 56 ms late in sub-10 and 40 ms late in sub-16. This could be a constant offset or a slow response. Both are kept.

**Assumptions**
- Artifacts are found with a 100 µV threshold on the eye and scalp channels.
- The left mastoid stays the reference.
- The final-word window is 350 to 550 ms.
- d' uses each violation type's own control sentences and the 1/(2N) correction.
- The Tukey tests use repeated-measures error. I settled this one, and the use of the 15 ANOVA sites for the control-word comparison, after seeing the results; the notebook says so.

**Questions for the paper's authors**
- How were artifacts found, and were the data re-referenced?
- How was d' calculated, were the t-tests one-tailed, and which ANOVA is behind the Tukey tests?
- Which final-word window was used?

I asked a reader nothing.

## 3. Protocol points

1. **Which reading to adopt:** the protocol does not say when to choose it if the readings may differ. I fixed most choices before computing any d' or ERP comparison, and disclosed the two exceptions.
2. **Absence claims:** the protocol says the rule for several readings does not apply to them, but here the paper's own test is underspecified. I ran every reading and adopted one as an assumption.
3. **`assumed` when all readings agree:** the artifact threshold is still not the paper's. I left `assumed` off and recorded a deviation.
4. **Blocked claims with a possible stand-in:** the protocol does not cover this. I blocked the regressions and showed a fit with years guessed from the degree, labelled as not a test.
5. **Clock check:** the protocol's examples do not fit word-by-word EEG. I used the response to each word by thirds of the session, and blinks after the cross that permits them.
6. **Checksums in the notebook header:** 189 are too many for the header, so a cell prints them.
7. **`.set` files:** the filter history sits at the end of a large file. I read byte ranges of the pinned address.

## 4. Runtime and failures

The notebook takes about 90 seconds and streams about 8.6 GB. The whole run took about 30 minutes. No notebook run failed. A few of my own scripts crashed during development and were fixed.

The sandbox left an empty `.claude` folder in `entries/emmorey-2025/`. Git does not list it, so it should not be committed.

## End of run

43 turns, 22 minutes, $5.22 at API prices, result: success.
