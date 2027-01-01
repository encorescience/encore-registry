# brennan-2016 · author · run 52891524709

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat docs/protocol.md; ls; ls paper entries attempts claims docs
```

**Agent calls Bash**

```bash
cat claims/brennan-2016.yaml; cat docs/archives/openneuro.md; wc paper/*
```

```
<persisted-output>
Output too large (89.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/30282d65-5ad5-4d96-896a-86565c3c2a03/tool-results/bhcs14f9y.txt

Preview (first 2KB):
Thu Dec 31 03:28:20 UTC 2026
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

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "limit": 700,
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
[... 680 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/brennan-2016.yaml",
 "allow_large": true
}
```

```
1	# Claims for Brennan, Stabler, Van Wagenen, Luh & Hale (2016), "Abstract linguistic structure
2	# correlates with temporal activity during naturalistic comprehension", Brain and Language.
3	#
4	# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub
5	# Actions"), 2026-12-31, protocol as stated in docs/protocol.md.
6	#
7	# TEXT READ. The accepted author manuscript in PubMed Central (PMC4893969, flattened from JATS),
8	# in full: main text, Methods, figure and table legends, Table 1, footnotes. It is not the
9	# version of record. No PDF was supplied, so no figure was seen. No dataset file was opened.
10	#
11	# NOT READ. The supplement (Section S.3, Figures S1 to S4, Tables S1 to S8, the audio) is cited
12	# but not supplied. The main text states every finding claimed here and its corrected p-value
13	# bound. The supplement would add the raw p-values and test statistics of each comparison (Table
14	# S2), the coordinates of each participant's regions (Table S1), the comparison with the
15	# complexity metrics in reverse order (Table S3), the sensitivity of the results to region size
16	# and inclusion (Section S.3) and the whole brain cluster tables (Table S8). The main text does not
17	# say how the reversed order or the sensitivity analysis came out, so there is no claim on either.
18	#
19	# CODE. The paper links no analysis code and names no deposit of its data or predictors.
20	#
[... 663 more lines not kept]
```

**Agent calls Bash**

```bash
wc -l docs/protocol.md; cat docs/archives/openneuro.md; wc paper/*; ls . entries attempts claims docs
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
date -u; sed -n 700,819p docs/protocol.md; sed -n 30,200p docs/archives/openneuro.md | cut -c1-1200; ls . entries attempts claims docs paper; wc paper/*
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat papers/datasets/brennan-2016.yaml; ls papers/author-notes; ls -la entries/fouke-2025; cat entries/fouke-2025/{entry.yaml,requirements.in,README.md}; cat attempts/fouke-2025-01.yaml | head -250; nproc; free -g; df -h .
```

```
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.1016/j.bandl.2016.04.008
title: Abstract linguistic structure correlates with temporal activity during naturalistic comprehension
datasets:
- archive: openneuro
  id: ds002322
  relation: primary
ls: cannot access 'papers/author-notes': No such file or directory
total 152
drwxr-xr-x   2 runner runner  4096 Dec 31 03:09 .
drwxr-xr-x 755 runner runner 28672 Dec 31 03:09 ..
-rw-r--r--   1 runner runner  2144 Dec 31 03:09 README.md
-rw-r--r--   1 runner runner   907 Dec 31 03:09 entry.yaml
-rw-r--r--   1 runner runner 16218 Dec 31 03:09 omr.py
-rw-r--r--   1 runner runner 79403 Dec 31 03:09 reproduce_fouke_2025.ipynb
-rw-r--r--   1 runner runner    61 Dec 31 03:09 requirements.in
-rw-r--r--   1 runner runner  5989 Dec 31 03:09 requirements.lock.txt
schema_version: 1
name: fouke-2025
[... 317 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/l.py <<'E'
import json,urllib.request
q='query { snapshot(datasetId: "ds002322", tag: "1.0.4") { files(recursive: true) { filename size annexed id urls } } }'
r=urllib.request.Request("https://openneuro.org/crn/graphql",json.dumps({"query":q}).encode(),{"content-type":"application/json"})
f=json.load(urllib.request.urlopen(r))["data"]["snapshot"]["files"]
json.dump(f,open("/tmp/claude/files.json","w")) if __import__("os").makedirs("/tmp/claude",exist_ok=True) is None else 0
print(len(f))
import re,collections
c=collections.defaultdict(list)
for x in f: c[re.sub(r"\d+","N",x["filename"])].append(x["size"])
for k,v in c.items(): print(k,len(v),min(v),max(v))
g={x["filename"]:x for x in f}
for n in g:
    if "/" not in n and g[n]["size"]<60000:
        print("=====",n); print(urllib.request.urlopen(g[n]["urls"][0]).read().decode(errors="replace")[:9000])
E
python3 $TMPDIR/l.py
```

```
162
CHANGES 1 423 423
README 1 3602 3602
dataset_description.json 1 1597 1597
.gitattributes 1 284 284
participants.json 1 350 350
participants.tsv 1 424 424
sub-N/sub-N_task-alice_bold.json 26 208 740
sub-N/sub-N_task-alice_events.tsv 26 81 84
sub-N/func/sub-N_task-alice_echo-N_bold.nii.gz 14 57854844 64559937
sub-N/anat/sub-N_TNw.nii.gz 26 9148699 11329471
sub-N/func/sub-N_task-alice_bold.nii.gz 12 102342870 112419466
stimuli/DownTheRabbitHoleFinal_mono_expN_NRN_pad.wav 1 65590796 65590796
derivatives/sub-N/sub-N_preprocess.mat 24 99152 120528
derivatives/sub-N/sub-N_task-alice_bold_preprocessed.nii.gz 23 235157725 292746993
code/annotations.tsv 1 242056 242056
code/comprehension_questions.tsv 1 2330 2330
.datalad/.gitattributes 1 132 132
.datalad/config 1 63 63
===== CHANGES
[... 101 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/l2.py <<'E'
import json,urllib.request
f=json.load(open("/tmp/claude/files.json"));g={x["filename"]:x for x in f}
rd=lambda n: urllib.request.urlopen(g[n]["urls"][0]).read().decode(errors="replace")
for n in g:
    if n.startswith("sub-18/") or n.startswith("derivatives/"): print(n,g[n]["size"])
a=rd("code/annotations.tsv"); print(a[:3000]); print(a.count("\n"))
print(rd("code/comprehension_questions.tsv"))
import collections
c=collections.defaultdict(list)
for n in g:
    if n.endswith("_bold.json") or n.endswith("_events.tsv"): c[rd(n)].append(n[:6])
for k,v in c.items(): print(v,k)
E
python3 $TMPDIR/l2.py; ls paper; wc paper/*
```

**Agent calls Bash**

```bash
sed -n 30,200p docs/archives/openneuro.md | cut -c1-6000 | head -c 14000
```

Result: not kept, because it reads the paper's text.

````
`snapshot_size_gb` does not).
- **Reading.** Everything is public, with no account. List a snapshot's files
  by POSTing a query to `https://openneuro.org/crn/graphql`:

  ```graphql
  { snapshot(datasetId: "ds002778", tag: "1.0.5") {
      description { Name ReferencesAndLinks HowToAcknowledge }
      files(recursive: true) { filename size annexed directory id urls } } }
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
[... 26 more lines not kept]
````

**Agent calls Bash**

```bash
date -u; grep -n -i "^2\|^3\|method\|^#" paper/*.txt | cut -c1-150 | head -80
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.bandl.2016.04.008.txt",
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
date -u; sed -n 200,229p paper/*.txt >/dev/null; which uv python3; mkdir -p $TMPDIR/w; cd $TMPDIR/w; echo $TMPDIR; uv venv -q --python 3.12 v && . v/bin/activate && uv pip install -q numpy scipy pandas nibabel matplotlib statsmodels fsspec aiohttp requests jupyter soundfile && python -V
cat > probe.py <<'E'
import json,urllib.request,time,gzip,io,sys
import numpy as np, nibabel as nib, scipy.io as sio
g={x["filename"]:x for x in json.load(open("/tmp/claude/files.json"))}
def rd(n):
    t=time.time(); b=urllib.request.urlopen(g[n]["urls"][0]).read(); print(n,len(b)/1e6,"MB",round(time.time()-t,1),"s"); return b
for s in ("18","53","38"):
    m=sio.loadmat(io.BytesIO(rd(f"derivatives/sub-{s}/sub-{s}_preprocess.mat")),struct_as_record=False,squeeze_me=True)
    def walk(o,p,d=0):
        if hasattr(o,"_fieldnames"):
            for f in o._fieldnames: walk(getattr(o,f),p+"."+f,d+1)
        elif isinstance(o,np.ndarray) and o.dtype==object:
            for i,q in enumerate(o.ravel()[:3]): walk(q,p+f"[{i}/{o.size}]",d+1)
        else: print(p,str(o)[:160].replace("\n"," "))
    for k,v in m.items():
        if k[0]!="_": walk(v,k)
for s in ("18","53"):
    for n in (f"derivatives/sub-{s}/sub-{s}_task-alice_bold_preprocessed.nii.gz",[k for k in g if k.startswith(f"sub-{s}/func")][0]):
        r=urllib.request.Request(g[n]["urls"][0],headers={"Range":"bytes=0-400000"})
        d=__import__("zlib").decompressobj(31).decompress(urllib.request.urlopen(r).read())
        h=nib.Nifti1Header.from_fileobj(io.BytesIO(d),check=False); print(n,h.get_data_shape(),h.get_data_dtype(),h.get_zooms(),h["scl_slope"],h["descrip"],"\n",h.get_best_affine())
E
python probe.py
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; cat > probe2.py <<'E'
import json,urllib.request,time,io,sys
import numpy as np, scipy.io as sio, soundfile as sf
g={x["filename"]:x for x in json.load(open("/tmp/claude/files.json"))}
rd=lambda n: urllib.request.urlopen(g[n]["urls"][0]).read()
def walk(o,p):
    if hasattr(o,"_fieldnames"):
        for f in o._fieldnames: walk(getattr(o,f),p+"."+f)
    elif isinstance(o,np.ndarray) and o.dtype==object:
        for i in ([0,o.size-1] if o.size>10 else range(o.size)): walk(o.ravel()[i],p+f"[{i}/{o.size}]")
    elif "exbranch" not in p: print("  ",p,str(o)[:150].replace("\n"," "))
for s in sorted({n.split("/")[1] for n in g if n.startswith("derivatives/")}):
    b=sio.loadmat(io.BytesIO(rd(f"derivatives/{s}/{s}_preprocess.mat")),struct_as_record=False,squeeze_me=True)["matlabbatch"]
    d=b[0].spm.spatial.realign.estwrite; 
    print(s,len(b),len(d.data),str(d.data[0])[-75:],str(d.data[-1])[-60:],"rtm",d.eoptions.rtm, "vox",b[2].spm.spatial.normalise.estwrite.roptions.vox)
    if s in("sub-18","sub-53"):
        for k in b[3:]: walk(k,"b")
b=rd("stimuli/"+[n for n in g if n.startswith("stimuli")][0][8:]); x,fs=sf.read(io.BytesIO(b)); print(x.shape,fs,len(x)/fs)
e=np.sqrt(np.add.reduceat(x**2,np.arange(0,len(x),fs))/fs); print("first s with sound",np.nonzero(e>1e-3)[0][:5],"last",np.nonzero(e>1e-3)[0][-3:],e[:25].round(4))
E
python probe2.py; date -u
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; cat > ann.py <<'E'
import json,urllib.request,io
import numpy as np,pandas as pd
g={x["filename"]:x for x in json.load(open("/tmp/claude/files.json"))}
a=pd.read_csv(g["code/annotations.tsv"]["urls"][0],sep="\t"); print(a.describe().T.to_string()); print(a.dtypes); print(a.isna().sum().sum()); print(a.tail(5).to_string())
print((a["Word Offset"].diff()<0).sum(), (a["Word Offset"]<a["Word Onset"]).sum())
print(a[["LogFreq","ProsBreak"]].apply(lambda c:c.value_counts().head(6)))
print(a.iloc[:,3:].drop(columns="POS").corr().round(2).to_string())
E
python ann.py
uv pip download atlasreader 2>/dev/null; python - <<'E'
import urllib.request,json
for u in ["https://api.github.com/repos/miykael/atlasreader/commits/master","https://api.github.com/repos/miykael/atlasreader/contents/atlasreader/data/atlases","https://api.github.com/repos/templateflow/tpl-MNI152NLin6Asym/contents/","https://api.anaconda.org/package/conda-forge/fsl-data_atlases","https://www.nitrc.org/frs/download.php/9902/HarvardOxford.tgz","https://fsl.fmrib.ox.ac.uk/fsldownloads/fslconda/public/noarch/repodata.json"]:
    try:
        r=urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"python"}),timeout=30); b=r.read(3000000); print(u,r.status,len(b))
        if "contents" in u: print([(f["name"],f["size"]) for f in json.loads(b)])
        elif "commits" in u: print(json.loads(b)["sha"])
        elif "repodata" in u: import re; print(re.findall(rb'"fsl-data_atlases[^"]*"',b)[:5])
    except Exception as e: print(u,e)
E
```

```
sub-18 5 372 jects/neuro/fmri/scanner/Subject18/functional/epiRTwm2_scan_0004__003.nii,1 scanner/Subject18/functional/epiRTwm2_scan_0004__003.nii,372 rtm 0 vox [2 2 2]
   b.spm.spatial.normalise.write.subj.matname.tname Parameter File
   b.spm.spatial.normalise.write.subj.matname.tgt_spec[0/2].name filter
   b.spm.spatial.normalise.write.subj.matname.tgt_spec[0/2].value mat
   b.spm.spatial.normalise.write.subj.matname.tgt_spec[1/2].name strtype
   b.spm.spatial.normalise.write.subj.matname.tgt_spec[1/2].value e
   b.spm.spatial.normalise.write.subj.matname.sname Normalise: Estimate & Write: Norm Params File (Subj 1)
   b.spm.spatial.normalise.write.subj.matname.src_output[0/2].type ()
   b.spm.spatial.normalise.write.subj.matname.src_output[0/2].subs 1
   b.spm.spatial.normalise.write.subj.matname.src_output[1/2].type .
   b.spm.spatial.normalise.write.subj.matname.src_output[1/2].subs params
   b.spm.spatial.normalise.write.subj.resample.tname Images to Write
   b.spm.spatial.normalise.write.subj.resample.tgt_spec[0/2].name filter
   b.spm.spatial.normalise.write.subj.resample.tgt_spec[0/2].value image
   b.spm.spatial.normalise.write.subj.resample.tgt_spec[1/2].name strtype
   b.spm.spatial.normalise.write.subj.resample.tgt_spec[1/2].value e
   b.spm.spatial.normalise.write.subj.resample.sname Realign: Estimate & Reslice: Realigned Images (Sess 1)
   b.spm.spatial.normalise.write.subj.resample.src_output[0/3].type .
   b.spm.spatial.normalise.write.subj.resample.src_output[0/3].subs sess
   b.spm.spatial.normalise.write.subj.resample.src_output[1/3].type ()
[... 94 more lines not kept]
```

```
count        mean         std        min         25%         50%         75%         max
Word Onset        2101.0  379.239744  208.761494  20.119801  199.561757  379.183125  555.480473  742.970761
Word Offset       2101.0  379.520940  208.764729  20.636777  199.785737  379.436319  556.048537  743.392752
IsLex             2132.0    0.428705    0.495007   0.000000    0.000000    0.000000    1.000000    1.000000
LogFreq           2132.0   13.004206    2.611833   0.000000   11.290000   13.270000   14.990000   16.960000
ProsBreak         2094.0    1.712512    1.077266   0.000000    1.000000    1.000000    2.000000    4.000000
CFG Surprisal     2132.0    5.765347    2.246372   0.000000    4.048625    5.564932    7.279595   15.909711
CFG BU nodeCount  2126.0    3.194732    2.739805   0.000000    2.000000    2.000000    3.000000   40.000000
CFG TD nodeCount  2126.0    3.218250    0.963506   0.000000    3.000000    3.000000    4.000000    8.000000
MG BU nodeCount   2126.0    6.774224    8.817673   0.000000    1.000000    4.000000    8.000000   75.000000
MG TD nodeCount   2126.0    6.790687    5.313240   1.000000    3.000000    5.000000    9.000000   48.000000
Words                      str
Word Onset             float64
Word Offset            float64
IsLex                    int64
LogFreq                float64
POS                        str
ProsBreak              float64
2-gram lexSurprisal        str
3-gram lexSurprisal        str
[... 59 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; cat > ann.py <<'E'
import json,urllib.request,io
import numpy as np,pandas as pd
pd.set_option("display.width",260); pd.set_option("display.max_columns",30)
g={x["filename"]:x for x in json.load(open("/tmp/claude/files.json"))}
a=pd.read_csv(g["code/annotations.tsv"]["urls"][0],sep="\t")
a.columns=["w","on","off","lex","freq","pos","brk","l2","l3","p2","p3","cs","cbu","ctd","mbu","mtd"]
raw=a.copy()
for c in ["l2","l3","p2","p3"]: a[c]=pd.to_numeric(a[c],errors="coerce")
bad=raw[a.isna().any(axis=1)]
print(bad.to_string())
print("noff order",a[a.off.diff()<0], a[a.off<a.on])
print(raw[(raw.freq==0)|(raw.cs==0)].to_string()[:3000])
i=np.nonzero(raw.on.isna())[0]; print(i); print(raw.iloc[max(0,i[0]-3):i[0]+4].to_string())
print(a.drop(columns=["w","pos"]).corr().round(2).to_string())
E
python ann.py
python - <<'E'
import urllib.request,io,nibabel as nib,gzip,numpy as np
s="https://raw.githubusercontent.com/miykael/atlasreader/093fe0f360941a89bcc3e019ffbe54c57fc083e5/atlasreader/data/atlases/"
b=urllib.request.urlopen(s+"atlas_harvard_oxford.nii.gz").read()
im=nib.Nifti1Image.from_bytes(gzip.decompress(b)); d=np.asarray(im.dataobj); print(d.shape,d.dtype,d.max(),im.affine)
print(urllib.request.urlopen(s+"labels_harvard_oxford.csv").read().decode())
E
```

```
w          on         off  lex       freq             pos  brk                                 l2                                 l3                                 p2                                 p3         cs   cbu  ctd   mbu   mtd
45             ’s         NaN         NaN    0  15.680000              VB  NaN                        4.333654516                        5.383848863                        2.601837064                        0.779051933   4.763411   2.0  4.0   1.0   5.0
67             as   42.691139   42.784731    0  14.790000             NaN  0.0                        2.586406708                        1.223834851                        3.092296493                        1.917284019   4.511190   NaN  NaN   NaN   NaN
101          when   52.403635   53.184579    0  13.760000           minor  NaN                        1.889851537                        2.798877229                        6.622462973                        7.001229214   6.012500   4.0  5.0   0.0   2.0
102      suddenly   53.184579   52.403635    1   9.960000              RB  NaN                        5.615719444                        2.798877229                        4.400624586                        3.866524987   7.858849   3.0  4.0   1.0   2.0
112           her   56.908956   57.147614    0  13.300000             NaN  4.0                        5.584692636                        3.798890531                        2.127761383                        2.421403217   3.703799   NaN  NaN   NaN   NaN
155      occurred   71.877803   72.327043    1   9.388000             NaN  1.0                        8.968541471                        2.798877229                        1.639557543                        1.450426889   8.516625   2.0  3.0   8.0  10.0
186     waistcoat   81.408323   82.137561    1   4.078000             NaN  2.0                        7.722751997                         5.79889056                        2.614672994                        3.825864587   9.509585   6.0  2.0   4.
[... 221 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p entries/brennan-2016; cat > entries/brennan-2016/alice.py <<'E'
"""Loading and measures for OpenNeuro ds002322 (the Alice fMRI dataset), snapshot 1.0.4.

Everything is read from the pinned snapshot into memory; nothing is written to disk.

Where the parameters come from ("criterion" is the claims file claims/brennan-2016.yaml, which
cites the paper; "paper" is a passage of the paper):

- point events at word offsets, canonical HRF, orthogonalised to Word Rate, sampled at 0.5 Hz, first
  10 volumes left out: criterion of fig4-cfg-surprisal-all-rois (paper 2.4.1, 2.4.2, Figure 2).
- HRF: the SPM8 canonical HRF (two gamma functions, peak 6 s, undershoot 16 s, ratio 6, length
  32 s), the standard choice named in the criterion.
- high-pass at 1/128 Hz: paper 2.4.1. SPM's discrete cosine filter, as SPM8 is the paper's software.
- regions, spheres of 10 mm, t of at least 2.0: criterion of table1-roi-timecourse-counts (2.4.3).
- mixed-effects models and likelihood ratio tests: criteria of fig4-cfg-surprisal-all-rois and
  table1-latl-markov (paper 2.5).
- whole brain model and cluster inference: criterion of fig5-word-rate-localizer (paper 2.6).
- movement parameters: re-estimated here from the raw images, with the settings of the deposited SPM
  batch files (reference first volume, 5 mm smoothing, 4 mm sampling), as they are not deposited.
"""
import gzip
import io
import json
import time
import urllib.request

import nibabel as nib
import numpy as np
import pandas as pd
import soundfile as sf
from scipy import ndimage, optimize, signal, special, stats

DATASET, TAG = "ds002322", "1.0.4"
TR, NVOL, NDROP = 2.0, 372, 10
SHAPE = (79, 95, 68)                      # grid of the deposited preprocessed images (2 mm)
AFFINE = np.array([[-2., 0, 0, 78], [0, 2, 0, -112], [0, 0, 2, -50], [0, 0, 0, 1]])
DT = 0.01                                 # s, grid on which events are convolved (standard choice)
SYN = ["2gram.l", "3gram.l", "2gram.p", "3gram.p", "cfg.surp", "cfg.bu", "cfg.td", "mg.bu", "mg.td"]
CTRL = ["sound", "rate", "freq", "breaks"]
MOVE = [f"move{i}" for i in range(6)]
ROIS = ["LATL", "RATL", "LIFG", "LPTL", "LIPL", "LPreM"]
ATLAS = ("https://raw.githubusercontent.com/miykael/atlasreader/"
         "093fe0f360941a89bcc3e019ffbe54c57fc083e5/atlasreader/data/atlases/")


# ---------------------------------------------------------------- reading

def fetch(url, data=None, headers=None, tries=5):
    for k in range(tries):
        try:
            req = urllib.request.Request(url, data, headers or {})
            with urllib.request.urlopen(req, timeout=120) as r:
                return r.read()
        except Exception:
            if k == tries - 1:
                raise
            time.sleep(5 * (k + 1))


def files():
    """The snapshot's files, name -> {size, id, url}; the url is pinned to the snapshot."""
    q = ('query { snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) '
         '{ filename size annexed id urls } } }' % (DATASET, TAG))
    r = json.loads(fetch("https://openneuro.org/crn/graphql", json.dumps({"query": q}).encode(),
                         {"content-type": "application/json"}))
    return {f["filename"]: dict(size=f["size"], id=f["id"], url=f["urls"][0])
            for f in r["data"]["snapshot"]["files"]}


def table(F, name):
    return pd.read_csv(io.BytesIO(fetch(F[name]["url"])), sep="\t")


def image(F, name):
    """Header and int16 array (x, y, z, t) of a gzipped NIfTI file, held in memory."""
    raw = gzip.decompress(fetch(F[name]["url"]))
    h = nib.Nifti1Header.from_fileobj(io.BytesIO(raw[:1000]), check=False)
    a = np.frombuffer(raw, dtype=h.get_data_dtype(), offset=int(h["vox_offset"]),
                      count=int(np.prod(h.get_data_shape())))
    return h, a.reshape(h.get_data_shape(), order="F")


def raw_name(F, sub):
    return next(n for n in F if n.startswith(f"sub-{sub}/func/") and n.endswith("bold.nii.gz"))


def pre_name(sub):
    return f"derivatives/sub-{sub}/sub-{sub}_task-alice_bold_preprocessed.nii.gz"


COLS = {"Words": "word", "Word Onset": "on", "Word Offset": "off", "LogFreq": "freq",
        "ProsBreak": "breaks", "2-gram lexSurprisal": "2gram.l", "3-gram lexSurprisal": "3gram.l",
        "2-gram posSurprisal": "2gram.p", "3-gram posSurprisal": "3gram.p",
        "CFG Surprisal": "cfg.surp", "CFG BU nodeCount": "cfg.bu", "CFG TD nodeCount": "cfg.td",
        "MG BU nodeCount": "mg.bu", "MG TD nodeCount": "mg.td"}


def words(raw):
    """The authors' word annotations as numbers.

    Choices for the file's irregular rows, none of which the paper describes (standard choices, whose
    effect the notebook shows): a cell with two values ("onto", "Alice's", "me") is the sum
    of the two, as the surprisal of two tokens adds; "suddenly" has its onset and offset swapped with
    the word before, and both take the later time.
    """
    a = raw.rename(columns=COLS)[list(COLS.values())].copy()
    num = lambda s: sum(float(x) for x in str(s).split(","))
    for c in SYN[:4]:
        a[c] = a[c].map(num)
    bad = a["off"] < a["on"]
    a.loc[bad, "off"] = a.loc[bad, "on"]
    return a


def sound(F):
    """Mean squared amplitude (power) and its root in bins of DT, from the stimulus file."""
    name = next(n for n in F if n.startswith("stimuli/"))
    x, fs = sf.read(io.BytesIO(fetch(F[name]["url"])))
    k = int(fs * DT)
    x = x[: len(x) // k * k].reshape(-1, k)
    p = (x ** 2).mean(1)
    return p, np.sqrt(p)


# ---------------------------------------------------------------- predictors

def spm_hrf(dt=DT):
    u = np.arange(0, 32 + dt / 2, dt)
    h = stats.gamma.pdf(u, 6) - stats.gamma.pdf(u, 16) / 6
    return h / h.sum()


def dct_filter(y, n=None, tr=TR, cutoff=128.0):
    """SPM's high-pass filter (spm_filter): removes the cosine drifts slower than the cutoff."""
    n = len(y)
    k = int(np.floor(2 * n * tr / cutoff + 1))
    t = np.arange(n)
    C = np.sqrt(2 / n) * np.cos(np.pi * (2 * t[:, None] + 1) * np.arange(1, k)[None] / (2 * n))
    return y - C @ (C.T @ y)


def predictors(a, power, onset=0.0, convolve_sound=True, clitics="drop", shift=0.0, orth=True):
    """Predictors at the volumes kept (362 x 13 table), before z-scoring.

    onset: start of the audio relative to the first volume (events.tsv).
    clitics: words with no time ("'s", "'ll", 31 rows) are dropped, or "host" adds their values to
    the word before them, the one they are attached to.
    """
    a = a.copy()
    if clitics == "host":
        host = a["off"].ffill()
        a["off"] = host
    timed = a["off"].notna()
    a = a[timed]
    n = int(NVOL * TR / DT)
    h = spm_hrf()
    at = np.round((NDROP + np.arange(NVOL - NDROP)) * TR / DT + shift / DT).astype(int)
    idx = np.round((a["off"].to_numpy() + onset) / DT).astype(int)
    ok = idx < n

    def conv(values):
        s = np.zeros(n)
        np.add.at(s, idx[ok], values[ok])
        return signal.fftconvolve(s, h)[at]

    out = {}
    env = np.zeros(n)
    k0 = int(round(onset / DT))
    m = min(n - k0, len(power))
    env[k0:k0 + m] = power[:m]
    if convolve_sound:
        out["sound"] = signal.fftconvolve(env, h)[at]
    else:                                 # mean over the volume acquired from each sample time
        c = np.r_[0, np.cumsum(env)]
        w = int(TR / DT)
        out["sound"] = (c[np.minimum(at + w, n)] - c[at]) / w
    is_word = np.ones(len(a)) if clitics == "drop" else (a["on"].notna()).to_numpy(float)
    out["rate"] = conv(is_word)
    for c in ["freq", "breaks"] + SYN:
        out[c] = conv(a[c].fillna(0).to_numpy(float))
    D = pd.DataFrame(out)
    if orth:
        R = np.c_[np.ones(len(D)), D["rate"]]
        for c in SYN:
            D[c] = D[c] - R @ np.linalg.lstsq(R, D[c], rcond=None)[0]
    return D


def z(x):
    x = np.asarray(x, float)
    return (x - x.mean(0)) / x.std(0)


# ---------------------------------------------------------------- movement

def _rigid(p):
    x, y, zz, a, b, c = p
    Rx = np.array([[1, 0, 0], [0, np.cos(a), np.sin(a)], [0, -np.sin(a), np.cos(a)]])
    Ry = np.array([[np.cos(b), 0, np.sin(b)], [0, 1, 0], [-np.sin(b), 0, np.cos(b)]])
    Rz = np.array([[np.cos(c), np.sin(c), 0], [-np.sin(c), np.cos(c), 0], [0, 0, 1]])
    M = np.eye(4)
    M[:3, :3] = Rx @ Ry @ Rz
    M[:3, 3] = x, y, zz
    return M


def realign(vols, affine, zooms, fwhm=5.0, sep=4.0, iters=12):
    """Six rigid-body parameters per volume (mm, radians) relative to the first volume.

    Gauss-Newton least squares with a free intensity scale, as SPM8's spm_realign, with linear
    interpolation of the smoothed images. vols: (x, y, z, t).
    """
    sig = fwhm / 2.3548 / np.asarray(zooms[:3])
    smooth = lambda v: ndimage.gaussian_filter(v.astype(np.float32), sig, truncate=3)
    ref = smooth(vols[..., 0])
    step = np.maximum(np.round(sep / np.asarray(zooms[:3])), 1).astype(int)
    grid = np.stack(np.meshgrid(*[np.arange(2, s - 2, st) for s, st in zip(ref.shape, step)],
                                indexing="ij"), -1).reshape(-1, 3).astype(float)
    val = ndimage.map_coordinates(ref, grid.T, order=1)
    grid = grid[val > 0.25 * np.percentile(ref, 98)]
    xyz = np.c_[grid, np.ones(len(grid))] @ affine.T
    inv = np.linalg.inv(affine)
    sample = lambda im, p: ndimage.map_coordinates(
        im, ((_rigid(p) @ xyz.T).T @ inv.T)[:, :3].T, order=1, mode="nearest")
    y = sample(ref, np.zeros(6))
    J = np.empty((len(y), 7))
    for i, d in enumerate([.1, .1, .1, .002, .002, .002]):
        e = np.zeros(6)
        e[i] = d
        J[:, i] = (sample(ref, e) - sample(ref, -e)) / (2 * d)
    J[:, 6] = y
    P = np.linalg.pinv(J)
    out = np.zeros((vols.shape[3], 6))
    p = np.zeros(6)
    for t in range(1, vols.shape[3]):
        im = smooth(vols[..., t])
        for _ in range(iters):
            s = sample(im, p)
            s = s * (y @ s) / (s @ s)
            step_ = P @ (y - s)
            p = p + step_[:6]
            if np.abs(step_[:3]).max() < 2e-3 and np.abs(step_[3:6]).max() < 3e-5:
                break
        out[t] = p
    return out
E
cat > $TMPDIR/w/t1.py <<'E'
import sys,time,resource; sys.path.insert(0,"entries/brennan-2016")
import numpy as np, alice as A
F=A.files()
from concurrent.futures import ProcessPoolExecutor as P
def f(s):
    t=time.time(); h,r=A.image(F,A.raw_name(F,s)); t1=time.time()
    res=[s,r.shape,round(t1-t,1)]
    g=r[20:45,20:45,10:25].astype(np.float32).reshape(-1,r.shape[3],order="F").mean(0)
    m=A.realign(r[...,:372],h.get_best_affine(),h.get_zooms()); t2=time.time()
    res+=["realign",round(t2-t1,1),"max abs",np.abs(m).max(0).round(3)]
    if A.pre_name(s) in F:
        h2,q=A.image(F,A.pre_name(s)); res+=["pre",round(time.time()-t2,1),q.shape,int(q.min()),int(q.max())]
        gq=q[25:55,30:65,20:45].astype(np.float32).mean((0,1,2)); 
        d=lambda x:np.diff(x)
        res+=[[ (o,round(np.corrcoef(d(g[o:o+372]),d(gq))[0,1],3)) for o in (0,1,2,3,8,10,12,18) if o+372<=len(g)]]
        q0=q[25:55,30:65,20:45].reshape(-1,372).astype(float); q0=q0[q0.std(1)>0]; q0-=q0.mean(1,keepdims=True); res+=["lowfreq frac var",round(float(1-(A.dct_filter(q0.T)**2).sum()/(q0**2).sum()),3)]
    res+=["rss",resource.getrusage(resource.RUSAGE_SELF).ru_maxrss//1000]
    return res
with P(2) as ex:
    for r in ex.map(f,sys.argv[1:]): print(*r,flush=True)
E
cd $TMPDIR/w && . v/bin/activate && cd - >/dev/null; export OPENBLAS_NUM_THREADS=1; time python $TMPDIR/w/t1.py 18 53; date -u
```

```
concurrent.futures.process._RemoteTraceback: 
"""
Traceback (most recent call last):
  File "/home/runner/.local/share/uv/python/cpython-3.12.16-linux-x86_64-gnu/lib/python3.12/concurrent/futures/process.py", line 264, in _process_worker
    r = call_item.fn(*call_item.args, **call_item.kwargs)
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/runner/.local/share/uv/python/cpython-3.12.16-linux-x86_64-gnu/lib/python3.12/concurrent/futures/process.py", line 213, in _process_chunk
    return [fn(*args) for args in chunk]
            ^^^^^^^^^
  File "/tmp/claude-1001/w/t1.py", line 6, in f
    t=time.time(); h,r=A.image(F,A.raw_name(F,s)); t1=time.time()
                       ^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "entries/brennan-2016/alice.py", line 76, in image
    h = nib.Nifti1Header.from_fileobj(io.BytesIO(raw[:1000]), check=False)
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/claude-1001/w/v/lib/python3.12/site-packages/nibabel/nifti1.py", line 876, in from_fileobj
    hdr.extensions = klass.exts_klass.from_fileobj(fileobj, extsize, byteswap)
                     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/claude-1001/w/v/lib/python3.12/site-packages/nibabel/nifti1.py", line 780, in from_fileobj
    raise HeaderDataError('failed to read extension content')
[... 29 more lines not kept]
```

**Agent calls Bash**

```bash
sed -i 's/h = nib.Nifti1Header.from_fileobj(io.BytesIO(raw\[:1000\]), check=False)/h = nib.Nifti1Header(raw[:348], check=False)/' entries/brennan-2016/alice.py
. $TMPDIR/w/v/bin/activate; export OPENBLAS_NUM_THREADS=1; time python $TMPDIR/w/t1.py 18 53; date -u
```

```
18 (72, 72, 44, 374) 2.9 realign 3.6 max abs [0.12  0.164 1.078 0.009 0.004 0.003] pre 7.2 (79, 95, 68, 372) 0 11205 [(0, np.float64(0.993)), (1, np.float64(0.124)), (2, np.float64(0.046))] lowfreq frac var 0.114 rss 1582
concurrent.futures.process._RemoteTraceback: 
"""
Traceback (most recent call last):
  File "/home/runner/.local/share/uv/python/cpython-3.12.16-linux-x86_64-gnu/lib/python3.12/concurrent/futures/process.py", line 264, in _process_worker
    r = call_item.fn(*call_item.args, **call_item.kwargs)
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/runner/.local/share/uv/python/cpython-3.12.16-linux-x86_64-gnu/lib/python3.12/concurrent/futures/process.py", line 213, in _process_chunk
    return [fn(*args) for args in chunk]
            ^^^^^^^^^
  File "/tmp/claude-1001/w/t1.py", line 12, in f
    h2,q=A.image(F,A.pre_name(s)); res+=["pre",round(time.time()-t2,1),q.shape,int(q.min()),int(q.max())]
         ^^^^^^^^^^^^^^^^^^^^^^^^
  File "entries/brennan-2016/alice.py", line 75, in image
    raw = gzip.decompress(fetch(F[name]["url"]))
          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/runner/.local/share/uv/python/cpython-3.12.16-linux-x86_64-gnu/lib/python3.12/gzip.py", line 655, in decompress
    raise BadGzipFile("CRC check failed")
gzip.BadGzipFile: CRC check failed
"""
[... 27 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/crc.py <<'E'
import sys,hashlib,zlib,time; sys.path.insert(0,"entries/brennan-2016")
import alice as A
from concurrent.futures import ProcessPoolExecutor as P
F=A.files()
N=[n for n in F if n.endswith("bold_preprocessed.nii.gz")]
def f(n):
    b=A.fetch(F[n]["url"]); m=hashlib.md5(b).hexdigest(); ok=m in F[n]["id"]
    d=zlib.decompressobj(31); L=0; err=""
    try:
        for i in range(0,len(b),1<<22): L+=len(d.decompress(b[i:i+(1<<22)]))
        err="" if d.eof else "no eof"
    except zlib.error as e: err=str(e)
    return n[-45:],len(b),F[n]["size"],"md5ok" if ok else "MD5 DIFF "+m+" "+F[n]["id"],L,(L-352)/(79*95*68*2),err
t=time.time()
with P(4) as ex:
    for r in ex.map(f,N): print(*r,flush=True)
print(time.time()-t)
E
. $TMPDIR/w/v/bin/activate; python $TMPDIR/w/crc.py
```

**Agent calls Bash**

```bash
cat tools/entry.py | head -120; python - <<'E'
import json
n=json.load(open("entries/fouke-2025/reproduce_fouke_2025.ipynb"))
for c in n["cells"][:9]: print(c["cell_type"],c["metadata"],"".join(c["source"])[:1800],"\n----")
print(n["metadata"])
E
```

```
53/sub-53_task-alice_bold_preprocessed.nii.gz 276387826 276387826 md5ok 374495756 366.90775169494844 Error -3 while decompressing data: incorrect data check
51/sub-51_task-alice_bold_preprocessed.nii.gz 270677665 270677665 md5ok 379693312 372.0 
50/sub-50_task-alice_bold_preprocessed.nii.gz 283259438 283259438 md5ok 379693312 372.0 
49/sub-49_task-alice_bold_preprocessed.nii.gz 279309053 279309053 md5ok 379693312 372.0 
48/sub-48_task-alice_bold_preprocessed.nii.gz 277541968 277541968 md5ok 379693312 372.0 
47/sub-47_task-alice_bold_preprocessed.nii.gz 274422062 274422062 md5ok 379693312 372.0 
45/sub-45_task-alice_bold_preprocessed.nii.gz 267972958 267972958 md5ok 379693312 372.0 
44/sub-44_task-alice_bold_preprocessed.nii.gz 281412626 281412626 md5ok 379693312 372.0 
43/sub-43_task-alice_bold_preprocessed.nii.gz 235157725 235157725 md5ok 379693312 372.0 
42/sub-42_task-alice_bold_preprocessed.nii.gz 278740675 278740675 md5ok 379693312 372.0 
41/sub-41_task-alice_bold_preprocessed.nii.gz 280812159 280812159 md5ok 379693312 372.0 
39/sub-39_task-alice_bold_preprocessed.nii.gz 277269007 277269007 md5ok 379693312 372.0 
37/sub-37_task-alice_bold_preprocessed.nii.gz 291503729 291503729 md5ok 379693312 372.0 
36/sub-36_task-alice_bold_preprocessed.nii.gz 290975955 290975955 md5ok 379693312 372.0 
35/sub-35_task-alice_bold_preprocessed.nii.gz 290610808 290610808 md5ok 379693312 372.0 
31/sub-31_task-alice_bold_preprocessed.nii.gz 286275181 286275181 md5ok 379693312 372.0 
30/sub-30_task-alice_bold_preprocessed.nii.gz 283956578 283956578 md5ok 379693312 372.0 
28/sub-28_task-alice_bold_preprocessed.nii.gz 289441134 289441134 md5ok 379693312 372.0 
26/sub-26_task-alice_bold_preprocessed.nii.gz 289075845 289075845 md5ok 379693312 372.0 
24/sub-24_task-alice_bold_preprocessed.nii.gz 282860250 282860250 md5ok 379693312 372.0 
[... 4 more lines not kept]
```

```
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
- each notebook, or a helper it imports, names the dataset the entry uses (its identifier and version);
[... 260 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/s53.py <<'E'
import sys,zlib,json; sys.path.insert(0,"entries/brennan-2016")
import numpy as np, alice as A
r=json.loads(A.fetch("https://openneuro.org/crn/graphql",json.dumps({"query":'query { dataset(id:"ds002322"){ snapshots { tag created } latestSnapshot { tag } } }'}).encode(),{"content-type":"application/json"})); print(r)
F=A.files(); b=A.fetch(F[A.pre_name("53")]["url"])
for t in [s["tag"] for s in r["data"]["dataset"]["snapshots"]]:
    q='query { snapshot(datasetId: "ds002322", tag: "%s") { files(recursive: true) { filename size id } } }'%t
    f=json.loads(A.fetch("https://openneuro.org/crn/graphql",json.dumps({"query":q}).encode(),{"content-type":"application/json"}))["data"]["snapshot"]["files"]
    print(t,len(f),[x["id"][:60] for x in f if x["filename"]==A.pre_name("53")],[x["filename"] for x in f if "sub-38_task-alice_bold_pre" in x["filename"]])
d=zlib.decompressobj(31); out=bytearray(); 
for i in range(0,len(b),65536):
    try: out+=d.decompress(b[i:i+65536])
    except zlib.error as e: print(e,"at compressed byte",i,"of",len(b),"out",len(out)); break
a=np.frombuffer(bytes(out[352:352+(len(out)-352)//2*2]),dtype="<i2"); nv=79*95*68; k=len(a)//nv; print(k)
v=a[:k*nv].reshape(k,nv).astype(np.float32)[:, ::7]
m=v[:10].mean(0); c=[np.corrcoef(m,x)[0,1] for x in v]
print("corr with first 10:",np.round(c,4)[::15]); bad=[i for i,x in enumerate(c) if x<0.99]; print("first below .99",bad[:10],len(bad)); print(v.min(1)[::20],v.max(1)[::20])
E
. $TMPDIR/w/v/bin/activate; python $TMPDIR/w/s53.py; date -u
```

```
{'data': {'dataset': {'snapshots': [{'tag': '1.0.0', 'created': '2019-11-15T22:20:17.000Z'}, {'tag': '1.0.1', 'created': '2019-11-22T21:32:02.000Z'}, {'tag': '1.0.2', 'created': '2020-02-19T18:52:08.000Z'}, {'tag': '1.0.3', 'created': '2020-02-24T20:38:29.000Z'}, {'tag': '1.0.4', 'created': '2020-06-22T18:44:18.000Z'}], 'latestSnapshot': {'tag': '1.0.4'}}}, 'extensions': {'openneuro': {'version': '5.14.0'}}}
1.0.0 160 ['MD5E-s276387826--b9dd3db98d4c271ee07a576f76c12f8b.nii.gz'] []
1.0.1 164 ['MD5E-s276387826--b9dd3db98d4c271ee07a576f76c12f8b.nii.gz'] []
1.0.2 162 ['MD5E-s276387826--b9dd3db98d4c271ee07a576f76c12f8b.nii.gz'] []
1.0.3 162 ['MD5E-s276387826--b9dd3db98d4c271ee07a576f76c12f8b.nii.gz'] []
1.0.4 162 ['MD5E-s276387826--b9dd3db98d4c271ee07a576f76c12f8b.nii.gz'] []
Error -3 while decompressing data: incorrect data check at compressed byte 276365312 of 276387826 out 379636338
371
corr with first 10: [0.9941 0.4588 0.4587 0.4584 0.4593 0.4591 0.4587 0.4583 0.4591 0.4583
 0.4586 0.4583 0.4591 0.4596 0.459  0.4587 0.4597 0.4591 0.4592 0.4593
 0.4589 0.4594 0.4593 0.4591 0.4582]
first below .99 [11, 12, 13, 14, 15, 16, 17, 18, 19, 20] 360
[0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0.] [8739. 6193. 6208. 6270. 6234. 6285. 6209. 6230. 6233. 6259. 6263. 6224.
 6234. 6225. 6213. 6257. 6239. 6208. 6215.]
Thu Dec 31 03:32:55 UTC 2026
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/s53b.py <<'E'
import sys,zlib,struct; sys.path.insert(0,"entries/brennan-2016")
import numpy as np, alice as A
F=A.files(); b=A.fetch(F[A.pre_name("53")]["url"])
raw=zlib.decompressobj(-15).decompress(b[b.index(b"\x08",3) if False else (10+(b[3]&8 and b[10:].index(b"\0")+1)):]) 
need=352+79*95*68*2*372; print("got",len(raw),"need",need,"missing",need-len(raw),"isize",struct.unpack("<I",b[-4:])[0])
nv=79*95*68
tail=raw[-(nv*2*371 - 0):] 
a=np.frombuffer(raw[len(raw)-nv*2*362:],dtype="<i2").reshape(362,nv); f=np.frombuffer(raw,dtype="<i2",offset=352,count=10*nv).reshape(10,nv)
m=f.mean(0)[::7]; c=np.array([np.corrcoef(m,x[::7].astype(float))[0,1] for x in a]); print("head-anchored 0-9 vs tail-anchored 10..371:",c[:4],c.min(),c.argmin())
d=np.abs(np.diff(a[:,::5].astype(np.float32),axis=0)); print("max |diff| per vol (first)",d.max(1)[:6],np.median(d.max(1)),d.max(1).max()); print("mean |diff|",d.mean(1)[:5],np.median(d.mean(1)),d.mean(1).max())
# where head-anchored stops agreeing
h=np.frombuffer(raw,dtype="<i2",offset=352,count=13*nv).reshape(13,nv)
mm=a[:20].mean(0)
for v in range(8,13):
    e=np.abs(h[v]-mm).reshape(68,-1).mean(1); print("vol",v,"slice err",e.round(0)[::6])
h_,r=A.image(F,A.raw_name(F,"53")); print(r.shape)
g=r[20:45,20:45,10:25].astype(np.float32).mean((0,1,2)); q=a.reshape(362,68,95,79)[:,20:45,30:65,25:55].astype(np.float32).mean((1,2,3))
print([(o,round(np.corrcoef(np.diff(g[o+10:o+372]),np.diff(q))[0,1],3)) for o in (0,1,2,8,10,18)])
E
. $TMPDIR/w/v/bin/activate; python $TMPDIR/w/s53b.py; date -u
```

```
got 379693912 need 379693312 missing -600 isize 379693312
head-anchored 0-9 vs tail-anchored 10..371: [0.46021227 0.16930536 0.25932226 0.5982133 ] 0.1693053568601105 1
max |diff| per vol (first) [38041. 58871. 47107. 23305. 11038.   190.] 528.0 58871.0
mean |diff| [2413.385   1857.4647   876.6126   339.38382   64.89796] 9.579594 2413.385
vol 8 slice err [281. 216. 107. 112. 109. 117. 122. 133. 160. 215. 288. 551.]
vol 9 slice err [282. 211. 114. 116. 113. 118. 125. 136. 166. 218. 291. 553.]
vol 10 slice err [280. 210. 116. 115. 112. 116. 122. 134. 161. 216. 289. 553.]
vol 11 slice err [ 280.  644. 1569. 1668. 1633. 1767. 1864. 2058. 2309. 3254. 4650. 6085.]
vol 12 slice err [3042. 1762. 1449. 1733. 1689. 1638. 1719. 1732. 1900. 2279. 1547. 3953.]
(64, 64, 33, 390)
[(0, np.float64(0.3)), (1, np.float64(-0.019)), (2, np.float64(-0.119)), (8, np.float64(-0.088)), (10, np.float64(0.051)), (18, np.float64(0.012))]
Thu Dec 31 03:33:18 UTC 2026
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/s53c.py <<'E'
import sys,zlib; sys.path.insert(0,"entries/brennan-2016")
import numpy as np, alice as A
F=A.files(); b=A.fetch(F[A.pre_name("53")]["url"])
raw=zlib.decompressobj(-15).decompress(b[10:] if not b[3]&8 else b[10+b[10:].index(b"\0")+1:])
nv=79*95*68; a=np.frombuffer(raw[len(raw)-nv*2*362:],dtype="<i2").reshape(362,nv)
m=a[100:].mean(0); e=np.abs(a[:,::3]-m[::3]).mean(1); print("mean abs dev, volume 10+i:",e[:20].round(1),"later median",np.median(e[20:]).round(1),"max",e[20:].max().round(1),e[20:].argmax()+30)
c=[np.corrcoef(m[::3],x[::3].astype(float))[0,1] for x in a]; print("min corr later",min(c[8:]),np.round(c[:9],4))
h_,r=A.image(F,A.raw_name(F,"53"))
g=r[20:45,20:45,10:25].astype(np.float32).mean((0,1,2)); q=a.reshape(362,68,95,79)[:,20:45,30:65,25:55].astype(np.float32).mean((1,2,3))
k=20
print([(o,round(np.corrcoef(np.diff(g[o+10+k:o+372]),np.diff(q[k:]))[0,1],3)) for o in range(0,19)])
E
. $TMPDIR/w/v/bin/activate; python $TMPDIR/w/s53c.py; date -u
```

```
mean abs dev, volume 10+i: [1078.  1589.5  833.8  332.5   78.2   23.6   23.8   24.9   25.7   24.5
   23.7   23.1   22.5   22.3   22.3   22.4   21.5   22.1   22.6   22.5] later median 13.3 max 22.8 39
min corr later 0.9996515890744541 [0.4598 0.1683 0.2565 0.5946 0.9183 0.9997 0.9997 0.9997 0.9997]
[(0, np.float64(0.865)), (1, np.float64(0.013)), (2, np.float64(-0.472)), (3, np.float64(-0.198)), (4, np.float64(0.088)), (5, np.float64(0.045)), (6, np.float64(-0.024)), (7, np.float64(-0.035)), (8, np.float64(0.009)), (9, np.float64(0.073)), (10, np.float64(-0.002)), (11, np.float64(-0.126)), (12, np.float64(-0.039)), (13, np.float64(0.12)), (14, np.float64(0.065)), (15, np.float64(-0.063)), (16, np.float64(-0.029)), (17, np.float64(0.038)), (18, np.float64(0.046))]
Thu Dec 31 03:33:38 UTC 2026
```

**Agent**

sub-53 is usable: volumes 15 to 371 are intact and line up with its raw scan. Now I'm writing the full measures: localizer, regions, mixed models and whole-brain random field inference.

**Agent calls Bash**

```bash
cat >> entries/brennan-2016/alice.py <<'E'


# ---------------------------------------------------------------- preprocessed images

FIRST = {"53": 15}     # first sound volume where it is not NDROP (see preprocessed)


def preprocessed(F, sub):
    """Deposited preprocessed series as (volumes kept, x, y, z) and the index of the first volume.

    sub-53's file is damaged: it fails its gzip checksum and decompresses to 600 bytes too many, with
    volumes 11 to 14 scrambled. Counted from the end of the file, volumes 15 to 371 are
    intact, and those are used. The other files are read as they are, from volume 10.
    """
    first = FIRST.get(sub, NDROP)
    b = fetch(F[pre_name(sub)]["url"])
    if sub in FIRST:
        import zlib
        start = 10 + (b[10:].index(b"\0") + 1 if b[3] & 8 else 0)
        raw = zlib.decompressobj(-15).decompress(b[start:])
    else:
        raw = gzip.decompress(b)
    n = int(np.prod(SHAPE)) * (NVOL - first)
    a = np.frombuffer(raw, dtype="<i2", offset=len(raw) - 2 * n, count=n)
    return a.reshape((NVOL - first,) + SHAPE[::-1]).transpose(0, 3, 2, 1), first


def brain_mask():
    """The MNI 152 average's brain mask (nilearn's copy of the ICBM 152 template) on the image grid."""
    from nilearn import datasets, image as ni
    m = ni.resample_to_img(datasets.load_mni152_brain_mask(resolution=1),
                           nib.Nifti1Image(np.zeros(SHAPE, np.int8), AFFINE), interpolation="nearest",
                           force_resample=True, copy_header=True)
    return np.asarray(m.dataobj) > 0


def atlas():
    """Harvard-Oxford probabilities (percent) sampled at the image voxels, and the label names."""
    im = nib.Nifti1Image.from_bytes(gzip.decompress(fetch(ATLAS + "atlas_harvard_oxford.nii.gz")))
    lab = pd.read_csv(io.BytesIO(fetch(ATLAS + "labels_harvard_oxford.csv"))).name.tolist()
    ijk = np.stack(np.meshgrid(*[np.arange(s) for s in SHAPE], indexing="ij"), -1).reshape(-1, 3)
    xyz = ijk @ AFFINE[:3, :3].T + AFFINE[:3, 3]
    v = np.round((xyz - im.affine[:3, 3]) @ np.linalg.inv(im.affine[:3, :3]).T).astype(int)
    ok = ((v >= 0) & (v < im.shape[:3])).all(1)
    d = np.asarray(im.dataobj)
    out = np.zeros((len(v), len(lab)), np.uint8)
    out[ok] = d[v[ok, 0], v[ok, 1], v[ok, 2]]
    return out.reshape(SHAPE + (-1,)), lab, xyz.reshape(SHAPE + (3,))


def parts(lab, side, *stems):
    return [i for i, n in enumerate(lab) if n.startswith(side) and any(s in n for s in stems)]


def areas(P, lab, XYZ):
    """Anatomical areas of each region under each reading of table1-roi-timecourse-counts.

    Keys: (roi, rule50, pole, heschl, mfg), with None where a detail does not concern the region.
    """
    y = XYZ[..., 1]
    out = {}

    def over(idx, rule):
        q = P[..., idx].astype(int)
        return (q.sum(-1) if rule == "sum" else q.max(-1)) > 50

    for roi, side in (("LATL", "Left"), ("RATL", "Right"), ("LPTL", "Left")):
        hg = P[..., parts(lab, side, "Heschl")[0]].astype(float)
        centre = (hg * y).sum() / hg.sum()
        ext = y[hg > 50]
        for rule in ("sum", "one"):
            for hes in ("centre", "edge"):
                if roi == "LPTL":
                    m = over(parts(lab, side, "Superior_Temporal", "Middle_Temporal"), rule)
                    out[roi, rule, None, hes, None] = m & (y < (centre if hes == "centre" else ext.min()))
                    continue
                for pole in ("pole", "nopole"):
                    idx = parts(lab, side, "Superior_Temporal", "Middle_Temporal", "Inferior_Temporal",
                                *(["Temporal_Pole"] if pole == "pole" else []))
                    out[roi, rule, pole, hes, None] = over(idx, rule) & (
                        y > (centre if hes == "centre" else ext.max()))
    mfg = P[..., parts(lab, "Left", "Middle_Frontal")[0]] > 50
    half = (y[mfg].min() + y[mfg].max()) / 2
    out["LPreM", None, None, None, "half"] = mfg & (y < half)
    out["LPreM", None, None, None, "whole"] = mfg
    for rule in ("sum", "one"):
        out["LIFG", rule, None, None, None] = over(parts(lab, "Left", "Inferior_Frontal"), rule)
        out["LIPL", rule, None, None, None] = over(parts(lab, "Left", "Angular", "Supramarginal"), rule)
    return out


def opercularis_centre(P, lab, XYZ):
    w = P[..., parts(lab, "Left", "pars_opercularis")[0]].astype(float)
    return (w[..., None] * XYZ).sum((0, 1, 2)) / w.sum()


# ---------------------------------------------------------------- first-level models

def whiten(x, rho):
    """AR(1) prewhitening along the first axis."""
    x = np.asarray(x)
    out = np.empty(x.shape, dtype=x.dtype)
    out[0] = x[0] * np.sqrt(1 - rho ** 2)
    out[1:] = x[1:] - rho * x[:-1]
    return out


def glm(Y, X):
    """GLM with one AR(1) coefficient pooled over voxels (standing in for SPM8's pooled AR(1)).

    Returns betas (p x V), their standard errors, and the coefficient.
    """
    R = Y - X @ (np.linalg.pinv(X) @ Y)
    rho = float((R[1:] * R[:-1]).sum() / (R ** 2).sum())
    Yw, Xw = whiten(Y, np.float32(rho)), whiten(X, rho)
    B = np.linalg.pinv(Xw) @ Yw
    s2 = ((Yw - Xw @ B) ** 2).sum(0) / (len(Y) - np.linalg.matrix_rank(Xw))
    return B, np.sqrt(np.outer(np.diag(np.linalg.pinv(Xw.T @ Xw)), s2)), rho


def residualise(D, target, against):
    X = np.c_[np.ones(len(D)), D[against].to_numpy()]
    return D[target].to_numpy() - X @ np.linalg.lstsq(X, D[target].to_numpy(), rcond=None)[0]


WHOLE = ["rate", "freq", "2gram.p", "cfg.surp", "mg.td"]     # maps kept from the whole brain model


def subject(F, sub, D, mask, area, XYZ, centre):
    """Everything taken from one participant's images.

    D: predictors() for this participant (volumes 10 to 371).
    """
    h, raw = image(F, raw_name(F, sub))
    mov = realign(raw[..., :NVOL], h.get_best_affine(), h.get_zooms())
    nraw, zooms = raw.shape, tuple(float(v) for v in h.get_zooms())
    del raw
    img, first = preprocessed(F, sub)
    D = D.iloc[first - NDROP:].reset_index(drop=True)
    D[MOVE] = mov[first:]
    flat = np.flatnonzero(mask)
    Y = img.reshape(len(img), -1)[:, flat].astype(np.float32)
    zero = (Y == 0).any(0)
    gm = float(Y[:, ~zero].mean())
    Y = dct_filter(Y).astype(np.float32)
    F32 = lambda names, T=D: np.c_[np.ones(len(T)), dct_filter(z(T[names]))].astype(np.float32)

    # localizer t maps, under the two readings of the covariates
    tmap = {}
    for loc, names in (("full", CTRL + MOVE), ("alone", ["rate"])):
        B, se, rho = glm(Y, F32(names))
        k = 1 + names.index("rate")
        t = np.zeros(SHAPE, np.float32)
        t.reshape(-1)[flat] = np.where(zero, 0, B[k] / np.maximum(se[k], 1e-9))
        tmap[loc] = t

    series, peaks = {}, []
    for loc, t in tmap.items():
        top = (t == ndimage.maximum_filter(t, size=3)) & (t >= 2.0)
        for key, m in area.items():
            idx = np.argwhere(top & m)
            for pick in (("max", "pref") if key[0] in ("LATL", "RATL", "LIFG") else ("max",)):
                rec = dict(zip(("roi", "rule50", "pole", "heschl", "mfg"), key), loc=loc, pick=pick,
                           sub=sub, n_peaks=len(idx))
                if len(idx):
                    tv, xyz = t[tuple(idx.T)], XYZ[tuple(idx.T)]
                    if pick == "max":
                        j = tv.argmax()
                    elif key[0] == "LIFG":
                        j = np.linalg.norm(xyz - centre, axis=1).argmin()
                    else:
                        j = np.lexsort((-tv, -xyz[:, 1]))[0]
                    c = tuple(int(v) for v in xyz[j])
                    rec.update(x=c[0], y=c[1], z=c[2], t=float(tv[j]))
                    if c not in series:
                        near = np.linalg.norm(XYZ - np.array(c), axis=-1) <= 10
                        series[c] = dct_filter(img[:, near].astype(np.float64).mean(1))
                peaks.append(rec)

    # whole brain model: predictors residualised in the order of Table 1 (paper 2.6)
    W = D[CTRL + MOVE].copy()
    for s in ("2gram.p", "cfg.surp", "mg.td"):
        W[s] = residualise(D, s, CTRL + MOVE + SYN[:SYN.index(s)])
    B, se, rho = glm(Y * (100 / gm), F32(list(W), W))
    betas = B[[1 + list(W).index(c) for c in WHOLE]]
    betas[:, zero] = np.nan
    hes = area["heschl"].reshape(-1)[flat] if "heschl" in area else None
    return dict(sub=sub, move=mov, first=first, raw_shape=nraw, zooms=zooms, grand_mean=gm, rho=rho,
                n_zero=int(zero.sum()), peaks=peaks, series=series, betas=betas.astype(np.float32),
                heschl=None)


# ---------------------------------------------------------------- mixed-effects models

class LMM:
    """Linear mixed model by maximum likelihood: random intercept and Word Rate slope by participant.

    Works on the cross-products of each participant's data, since the two random columns are also
    fixed columns. Checked against statsmodels in the notebook.
    """

    def __init__(self, ys, Xs, names):
        self.names = ["const"] + list(names)
        W = [np.c_[np.ones(len(y)), X, y] for y, X in zip(ys, Xs)]
        self.S = np.array([w.T @ w for w in W])
        self.N, self.G = sum(map(len, ys)), len(ys)

    def fit(self, use, corr=True, start=None):
        ix = [0] + [self.names.index(u) for u in use]
        full = np.array(ix + [len(self.names)])
        r = np.array([0, self.names.index("rate")])
        S = self.S[:, full][:, :, full]
        U = self.S[:, r][:, :, full]
        ZZ = self.S[:, r][:, :, r]
        T0 = S.sum(0)
        sc = 1 / np.sqrt(np.diag(ZZ.mean(0)))

        def parts_(th):
            L = np.array([[th[0], 0], [th[1] if corr else 0, th[-1]]]) * sc[:, None]
            A = np.eye(2) + L.T @ ZZ @ L
            LU = L.T @ U
            return T0 - np.einsum("gai,gaj->ij", LU, np.linalg.solve(A, LU)), np.linalg.slogdet(A)[1].sum()

        def dev(th):
            M, ld = parts_(th)
            c = np.linalg.solve(M[:-1, :-1], M[:-1, -1])
            rss = M[-1, -1] - c @ M[:-1, -1]
            return self.N * np.log(2 * np.pi * rss / self.N) + self.N + ld

        n = 3 if corr else 2
        best = None
        for x0 in ([start] if start is not None else [np.r_[np.full(n - 1, .3), .5], np.full(n, 1.5)]):
            o = optimize.minimize(dev, x0, method="Nelder-Mead",
                                  options=dict(xatol=1e-4, fatol=1e-5, maxiter=2000))
            if best is None or o.fun < best.fun:
                best = o
        M, _ = parts_(best.x)
        XX = M[:-1, :-1]
        b = np.linalg.solve(XX, M[:-1, -1])
        s2 = (M[-1, -1] - b @ M[:-1, -1]) / self.N
        se = np.sqrt(np.diag(np.linalg.inv(XX)) * s2)
        lab = ["const"] + list(use)
        return dict(dev=best.fun, b=dict(zip(lab, b)), se=dict(zip(lab, se)), theta=best.x, s2=s2,
                    ok=best.success)


def roi_tests(ys, Ds, bold="raw", hp=False, corr=True, ar=None):
    """The single-predictor models (Figure 4) and the nested comparisons (Table 1) of one region.

    bold: "raw" as extracted, "z" standardised within participant. hp: predictors high-pass filtered.
    ar: an AR(1) coefficient per participant, for the variant with serial correlation.
    """
    names = CTRL + MOVE + SYN
    Xs = []
    for D in Ds:
        X = D[names].to_numpy(float)
        if hp:
            X = dct_filter(X)
        ismove = np.array([n in MOVE for n in names])
        Xs.append(np.where(ismove, X - X.mean(0), z(X)))
    ys = [z(y) if bold == "z" else y - 0 for y in ys]
    if ar is not None:
        # the intercept is whitened too: handled by removing means first
        ys = [whiten(y - y.mean(), r) for y, r in zip(ys, ar)]
        Xs = [whiten(X, r) for X, r in zip(Xs, ar)]
    M = LMM(ys, Xs, names)
    base = CTRL + MOVE
    null = M.fit(base, corr)
    out = []
    prev = null
    kept, last = [], null
    for i, s in enumerate(SYN):
        one = M.fit(base + [s], corr, null["theta"])
        cum = M.fit(base + SYN[:i + 1], corr, prev["theta"])
        stp = M.fit(base + kept + [s], corr, last["theta"])
        p = lambda a, b: float(stats.chi2.sf(max(a["dev"] - b["dev"], 0), 1))
        rec = dict(syn=s, b1=one["b"][s], lo=one["b"][s] - 1.96 * one["se"][s],
                   hi=one["b"][s] + 1.96 * one["se"][s], p_null=p(null, one),
                   chi2=prev["dev"] - cum["dev"], p=p(prev, cum), b=cum["b"][s],
                   chi2_step=last["dev"] - stp["dev"], p_step=p(last, stp), b_step=stp["b"][s],
                   ok=one["ok"] and cum["ok"] and stp["ok"])
        rec["sig1"] = rec["lo"] > 0 or rec["hi"] < 0
        out.append(rec)
        prev = cum
        if rec["p_step"] < 0.05 / 6:
            kept, last = kept + [s], stp
    return pd.DataFrame(out)


# ---------------------------------------------------------------- group maps

def resels(mask, fwhm):
    """Resel counts of a mask (SPM's spm_resels_vol)."""
    m = mask.astype(bool)
    e = [m[1:] & m[:-1], m[:, 1:] & m[:, :-1], m[:, :, 1:] & m[:, :, :-1]]
    fxy = e[0][:, 1:] & e[0][:, :-1]
    fxz = e[0][:, :, 1:] & e[0][:, :, :-1]
    fyz = e[1][:, :, 1:] & e[1][:, :, :-1]
    c = fxy[:, :, 1:] & fxy[:, :, :-1]
    P, (Ex, Ey, Ez), Fxy, Fxz, Fyz, C = m.sum(), [q.sum() for q in e], fxy.sum(), fxz.sum(), fyz.sum(), c.sum()
    rx, ry, rz = 1 / np.asarray(fwhm)
    return np.array([P - (Ex + Ey + Ez) + (Fyz + Fxz + Fxy) - C,
                     (Ex - Fxy - Fxz + C) * rx + (Ey - Fxy - Fyz + C) * ry + (Ez - Fxz - Fyz + C) * rz,
                     (Fxy - C) * rx * ry + (Fxz - C) * rx * rz + (Fyz - C) * ry * rz,
                     C * rx * ry * rz])


def ec_density(t, v):
    a = 4 * np.log(2)
    b = np.exp(special.gammaln((v + 1) / 2) - special.gammaln(v / 2))
    c = (1 + t ** 2 / v) ** ((1 - v) / 2)
    return np.array([stats.t.sf(t, v), a ** .5 / (2 * np.pi) * c,
                     a / (2 * np.pi) ** 1.5 * c * t / np.sqrt(v / 2) * b,
                     a ** 1.5 / (2 * np.pi) ** 2 * c * ((v - 1) * t ** 2 / v - 1)])


class Group:
    """One-sample t-test over participants with cluster inference by random field theory (as SPM8)."""

    def __init__(self, maps):                # maps: (participants, x, y, z), NaN outside
        self.mask = np.isfinite(maps).all(0)
        self.n, self.v = len(maps), len(maps) - 1
        m = np.where(self.mask, np.nan_to_num(maps), 0)
        mean = m.mean(0)
        res = m - mean
        sd = np.sqrt((res ** 2).sum(0) / self.v)
        sd = np.where(self.mask & (sd > 0), sd, np.inf)
        self.t = mean / sd * np.sqrt(self.n)
        e = res / sd
        ok = self.mask[:-1, :-1, :-1] & self.mask[1:, :-1, :-1] & self.mask[:-1, 1:, :-1] & self.mask[:-1, :-1, 1:]
        g = [(np.diff(e, axis=k + 1)[:, :self.mask.shape[0] - 1, :self.mask.shape[1] - 1,
                                     :self.mask.shape[2] - 1])[:, ok] for k in range(3)]
        lam = np.array([[(a * b).sum(0) / self.v for b in g] for a in g])      # 3 x 3 x voxels
        det = np.linalg.det(np.moveaxis(lam, -1, 0))
        rpv = np.sqrt(np.clip(det, 0, None) / (4 * np.log(2)) ** 3).mean()
        ax = np.sqrt(np.array([lam[k, k] for k in range(3)]) / (4 * np.log(2))).mean(1)
        self.fwhm = 1 / (ax * (rpv / ax.prod()) ** (1 / 3))                   # voxels
        self.R = resels(self.mask, self.fwhm)

    def clusters(self, p, kmin=0, sign=1):
        """Clusters above voxel p, with size and corrected cluster p (spm_P_RF)."""
        u = stats.t.isf(p, self.v)
        lab, n = ndimage.label(sign * self.t > u, ndimage.generate_binary_structure(3, 2))
        if n == 0:
            return [], lab
        ec = ec_density(u, self.v)
        en = ec[0] / ec[3]
        beta = (special.gamma(2.5) / en) ** (2 / 3)
        size = np.bincount(lab.ravel())
        peak = ndimage.maximum(sign * self.t, lab, np.arange(1, n + 1))
        where = ndimage.maximum_position(sign * self.t, lab, np.arange(1, n + 1))
        out = []
        for i in range(n):
            k = size[i + 1]
            if k < max(kmin, 1):
                continue
            pk = np.exp(-beta * (k / self.fwhm.prod()) ** (2 / 3))
            out.append(dict(id=i + 1, k=int(k), p_fwe=float(-np.expm1(-(self.R @ ec) * pk)), t=float(peak[i]),
                            ijk=tuple(int(q) for q in where[i])))
        return sorted(out, key=lambda c: -c["k"]), lab


def to_3mm(vol):
    """A 2 mm map resampled to 3 mm by linear interpolation (betas are linear in the images)."""
    n = [int(np.floor((s - 1) * 2 / 3)) + 1 for s in vol.shape]
    g = np.stack(np.meshgrid(*[np.arange(k) * 1.5 for k in n], indexing="ij"))
    return ndimage.map_coordinates(vol, g, order=1, mode="nearest")      # NaN spreads to neighbours
E
python - <<'E'
p="entries/brennan-2016/alice.py"; s=open(p).read()
s=s.replace('''    hes = area["heschl"].reshape(-1)[flat] if "heschl" in area else None
''','''    hes = np.zeros(SHAPE, bool)
    for k in (("LATL", "sum", "pole", "centre", None), ("LPTL", "sum", None, "centre", None)):
        hes |= area[k]
    stl = Y[:, hes.reshape(-1)[flat] & ~zero].mean(1)
''').replace("heschl=None)","temporal=stl)")
open(p,"w").write(s)
E
cat > $TMPDIR/w/run1.py <<'E'
import sys,time,pickle,resource,os; sys.path.insert(0,"entries/brennan-2016")
import numpy as np, alice as A
from concurrent.futures import ProcessPoolExecutor as P
F=A.files(); a=A.words(A.table(F,"code/annotations.tsv")); pw,rms=A.sound(F)
mask=A.brain_mask(); PR,lab,XYZ=A.atlas(); area=A.areas(PR,lab,XYZ); cen=A.opercularis_centre(PR,lab,XYZ)
print("mask",mask.sum(),"cen",cen); [print(k,v.sum(),(v&mask).sum()) for k,v in area.items()]
def f(s):
    t=time.time(); on=float(A.table(F,f"sub-{s}/sub-{s}_task-alice_events.tsv").onset[0]); D=A.predictors(a,pw,on)
    r=A.subject(F,s,D,mask,area,XYZ,cen); r["onset"]=on; r["sec"]=time.time()-t; r["rss"]=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss//1000; return r
subs=sys.argv[2:] or sorted(n.split("-")[1][:2] for n in F if n.endswith("preprocessed.nii.gz"))
R=[]; t=time.time()
with P(3) as ex:
    for r in ex.map(f,subs):
        R.append(r); print(r["sub"],r["onset"],r["raw_shape"],"gm",round(r["grand_mean"]),"rho",round(r["rho"],2),"zero",r["n_zero"],"mov",np.abs(r["move"]).max(0).round(2),round(r["sec"]),"s rss",r["rss"],{k:round(next((q.get("t",0) for q in r["peaks"] if q["roi"]==k and q["loc"]=="full"),0),1) for k in A.ROIS},flush=True)
pickle.dump((R,mask),open(sys.argv[1],"wb")); print(time.time()-t)
E
. $TMPDIR/w/v/bin/activate; uv pip install -q nilearn; time OPENBLAS_NUM_THREADS=1 python $TMPDIR/w/run1.py $TMPDIR/w/two.pkl 18 53; date -u
```

```
mask 230571 cen [-49.97106182  14.30377005  16.46123254]
('LATL', 'sum', 'pole', 'centre', None) 2831 2831
('LATL', 'sum', 'nopole', 'centre', None) 1227 1227
('LATL', 'sum', 'pole', 'edge', None) 2523 2523
('LATL', 'sum', 'nopole', 'edge', None) 919 919
('LATL', 'one', 'pole', 'centre', None) 1843 1843
('LATL', 'one', 'nopole', 'centre', None) 408 408
('LATL', 'one', 'pole', 'edge', None) 1741 1741
('LATL', 'one', 'nopole', 'edge', None) 306 306
('RATL', 'sum', 'pole', 'centre', None) 2952 2945
('RATL', 'sum', 'nopole', 'centre', None) 1307 1307
('RATL', 'sum', 'pole', 'edge', None) 2475 2468
('RATL', 'sum', 'nopole', 'edge', None) 830 830
('RATL', 'one', 'pole', 'centre', None) 1852 1846
('RATL', 'one', 'nopole', 'centre', None) 414 414
('RATL', 'one', 'pole', 'edge', None) 1686 1680
('RATL', 'one', 'nopole', 'edge', None) 248 248
('LPTL', 'sum', None, 'centre', None) 1148 1148
('LPTL', 'sum', None, 'edge', None) 822 822
('LPTL', 'one', None, 'centre', None) 725 725
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
. $TMPDIR/w/v/bin/activate; OPENBLAS_NUM_THREADS=1 python $TMPDIR/w/run1.py $TMPDIR/w/all.pkl | grep -v "^("; date -u
```

**Agent calls Bash**

```bash
. $TMPDIR/w/v/bin/activate; cat > $TMPDIR/w/m3.py <<'E'
import sys; sys.path.insert(0,"entries/brennan-2016")
import numpy as np, alice as A
F=A.files()
for s in ("38","46","52"):
    h,r=A.image(F,A.raw_name(F,s)); m=A.realign(r[...,:372],h.get_best_affine(),h.get_zooms()); print(s,r.shape,np.abs(m).max(0).round(3),"max vol-to-vol",np.abs(np.diff(m,axis=0)).max(0).round(3))
E
OPENBLAS_NUM_THREADS=1 python $TMPDIR/w/m3.py
```

**Agent calls Bash**

```bash
. $TMPDIR/w/v/bin/activate; cat > $TMPDIR/w/corr.py <<'E'
import sys; sys.path.insert(0,"entries/brennan-2016")
import numpy as np, alice as A, pandas as pd
F=A.files(); a=A.words(A.table(F,"code/annotations.tsv")); pw,rms=A.sound(F)
pairs=[("2gram.p","3gram.p",.84),("cfg.surp","freq",-.54),("cfg.surp","2gram.p",.45),("cfg.surp","3gram.p",.45),("cfg.td","cfg.bu",.43),("mg.bu","mg.td",.9)]
for kw in (dict(orth=True),dict(orth=False),dict(orth=True,clitics="host"),dict(orth=False,clitics="host"),dict(orth=True,shift=1)):
    D=A.predictors(a,pw,**kw); C=np.corrcoef(D.to_numpy().T); C=pd.DataFrame(C,D.columns,D.columns)
    f=np.c_[np.ones(len(D)),D.rate]; fr=D.freq-f@np.linalg.lstsq(f,D.freq,rcond=None)[0]
    print(kw,[round(C.loc[x,y],2) for x,y,_ in pairs],"freq orth:",round(np.corrcoef(fr,D["cfg.surp"])[0,1],2))
w=a.dropna(subset=["off"]); print("word level",[round(w[x].corr(w[y]),2) for x,y,_ in pairs])
E
python $TMPDIR/w/corr.py
```

```
mask 230571 cen [-49.97106182  14.30377005  16.46123254]
18 0.657 (72, 72, 44, 374) gm 3201 rho 0.22 zero 0 mov [0.12 0.16 1.08 0.01 0.   0.  ] 21 s rss 2661 {'LATL': 4.5, 'RATL': 3.9, 'LIFG': 2.8, 'LPTL': 2.6, 'LIPL': 3.7, 'LPreM': 0}
22 0.427 (72, 72, 44, 374) gm 3164 rho 0.33 zero 0 mov [0.09 0.3  1.06 0.   0.   0.  ] 19 s rss 2661 {'LATL': 4.0, 'RATL': 3.5, 'LIFG': 3.6, 'LPTL': 4.5, 'LIPL': 3.9, 'LPreM': 0}
23 0.282 (72, 72, 44, 374) gm 3222 rho 0.3 zero 0 mov [0.19 0.14 1.01 0.02 0.01 0.  ] 21 s rss 2661 {'LATL': 3.3, 'RATL': 2.9, 'LIFG': 4.7, 'LPTL': 2.6, 'LIPL': 4.4, 'LPreM': 0}
24 0.802 (72, 72, 44, 374) gm 3072 rho 0.44 zero 0 mov [0.21 0.21 0.84 0.01 0.01 0.01] 18 s rss 2684 {'LATL': 0, 'RATL': 2.1, 'LIFG': 0, 'LPTL': 2.5, 'LIPL': 3.0, 'LPreM': 0}
26 0.837 (72, 72, 44, 374) gm 3528 rho 0.52 zero 0 mov [0.12 0.21 1.32 0.01 0.   0.01] 20 s rss 2684 {'LATL': 3.2, 'RATL': 3.0, 'LIFG': 0, 'LPTL': 3.2, 'LIPL': 2.6, 'LPreM': 0}
28 0.665 (72, 72, 44, 374) gm 3332 rho 0.49 zero 0 mov [0.18 0.27 2.55 0.03 0.01 0.  ] 19 s rss 2684 {'LATL': 3.0, 'RATL': 2.6, 'LIFG': 0, 'LPTL': 2.6, 'LIPL': 2.5, 'LPreM': 0}
30 0.291 (72, 72, 44, 374) gm 3231 rho 0.25 zero 0 mov [0.11 0.32 0.52 0.03 0.01 0.01] 16 s rss 2685 {'LATL': 3.1, 'RATL': 3.1, 'LIFG': 2.2, 'LPTL': 0, 'LIPL': 3.0, 'LPreM': 2.2}
31 0.255 (72, 72, 44, 374) gm 3357 rho 0.21 zero 0 mov [0.06 0.22 1.31 0.   0.   0.  ] 17 s rss 2684 {'LATL': 2.0, 'RATL': 3.0, 'LIFG': 2.5, 'LPTL': 0, 'LIPL': 2.6, 'LPreM': 0}
35 0.802 (72, 72, 44, 374) gm 3220 rho 0.3 zero 0 mov [0.07 0.26 0.5  0.   0.   0.  ] 18 s rss 2684 {'LATL': 2.6, 'RATL': 2.7, 'LIFG': 2.3, 'LPTL': 2.6, 'LIPL': 0, 'LPreM': 0}
36 0.348 (72, 72, 44, 374) gm 3165 rho 0.28 zero 0 mov [0.25 0.3  1.21 0.01 0.01 0.01] 18 s rss 2685 {'LATL': 2.5, 'RATL': 2.7, 'LIFG': 0, 'LPTL': 0, 'LIPL': 0, 'LPreM': 0}
37 0.661 (72, 72, 44, 374) gm 3187 rho 0.32 zero 0 mov [0.2  0.11 0.47 0.01 0.   0.  ] 18 s rss 2684 {'LATL': 3.3, 'RATL': 0, 'LIFG': 0, 'LPTL': 2.1, 'LIPL': 0, 'LPreM': 0}

[... 14 more lines not kept]
```

```
38 (72, 72, 44, 374) [0.098 0.232 0.796 0.008 0.004 0.003] max vol-to-vol [0.078 0.1   0.427 0.003 0.003 0.002]
46 (64, 64, 33, 390) [0.264 1.135 1.89  0.009 0.009 0.009] max vol-to-vol [0.102 0.153 0.726 0.006 0.005 0.003]
52 (64, 64, 33, 390) [0.241 1.031 2.132 0.012 0.006 0.007] max vol-to-vol [0.212 0.215 0.685 0.007 0.003 0.004]
```

```
{'orth': True} [np.float64(0.84), np.float64(-0.08), np.float64(0.43), np.float64(0.38), np.float64(0.42), np.float64(0.9)] freq orth: -0.52
{'orth': False} [np.float64(0.94), np.float64(0.87), np.float64(0.82), np.float64(0.83), np.float64(0.81), np.float64(0.94)] freq orth: -0.21
{'orth': True, 'clitics': 'host'} [np.float64(0.85), np.float64(-0.01), np.float64(0.47), np.float64(0.43), np.float64(0.49), np.float64(0.91)] freq orth: -0.03
{'orth': False, 'clitics': 'host'} [np.float64(0.94), np.float64(0.87), np.float64(0.83), np.float64(0.83), np.float64(0.82), np.float64(0.94)] freq orth: -0.01
{'orth': True, 'shift': 1} [np.float64(0.84), np.float64(-0.08), np.float64(0.42), np.float64(0.38), np.float64(0.42), np.float64(0.9)] freq orth: -0.51
word level [np.float64(0.87), np.float64(-0.73), np.float64(0.26), np.float64(0.24), np.float64(0.02), np.float64(0.76)]
```

**Agent calls Bash**

```bash
. $TMPDIR/w/v/bin/activate; cat > $TMPDIR/w/cnt.py <<'E'
import sys,pickle; sys.path.insert(0,"entries/brennan-2016")
import numpy as np, pandas as pd, alice as A
R,mask=pickle.load(open(sys.argv[1],"rb"))
p=pd.concat([pd.DataFrame(r["peaks"]) for r in R]); p["has"]=p.n_peaks>0
print(p.fillna("-").groupby(["roi","loc","pick","rule50","pole","heschl","mfg"]).has.sum().unstack("loc").to_string())
# timing + duplicates
F=A.files(); a=A.words(A.table(F,"code/annotations.tsv")); pw,_=A.sound(F)
T=np.array([np.r_[np.full(r["first"]-10,np.nan),r["temporal"]] for r in R]); T=T[:,5:]
C=np.corrcoef(T)-np.eye(len(T)); print("max between-subject r",C.max().round(2),"mean",C.mean().round(3))
mean=(T/T.std(1,keepdims=True)); 
sh=np.arange(-8,9,1.0)
for name in ("rate","sound"):
    L=np.array([[np.corrcoef(T[i],A.dct_filter(A.predictors(a,pw,r["onset"],shift=-s,orth=False)[name].to_numpy())[5:])[0,1] for s in sh] for i,r in enumerate(R)])
    print(name,"mean r by lag",dict(zip(sh,L.mean(0).round(3)))); print(" best lag per sub",dict(zip([r["sub"] for r in R],sh[L.argmax(1)])), "max r",L.max(1).round(2))
E
OPENBLAS_NUM_THREADS=1 python $TMPDIR/w/cnt.py $TMPDIR/w/all.pkl; date -u
```

**Agent calls Bash**

```bash
. $TMPDIR/w/v/bin/activate; cat > $TMPDIR/w/grp.py <<'E'
import sys,pickle; sys.path.insert(0,"entries/brennan-2016")
import numpy as np, alice as A
R,mask=pickle.load(open(sys.argv[1],"rb")); PR,lab,XYZ=A.atlas()
def vol(b): v=np.full(A.SHAPE,np.nan,np.float32); v[mask]=b; return v
for vox in (2,3):
    for i,n in enumerate(A.WHOLE):
        m=np.array([vol(r["betas"][i]) for r in R]); 
        if vox==3: m=np.array([A.to_3mm(x) for x in m])
        g=A.Group(m); L=np.stack([A.to_3mm(PR[...,j].astype(float)) for j in range(96)],-1) if vox==3 else PR[...,:96]
        X=np.stack([A.to_3mm(XYZ[...,k]) for k in range(3)],-1) if vox==3 else XYZ
        print("====",vox,"mm",n,"N",g.n,"vox",g.mask.sum(),"fwhm mm",(g.fwhm*vox).round(1),"tmax",g.t[g.mask].max().round(2),"tmin",g.t[g.mask].min().round(2))
        ml=np.where(L.max(-1)>0,L.argmax(-1),-1)
        for p in (.001,.01):
            for s in (1,-1):
                c,cl=g.clusters(p,50 if p<.005 else 0,s)
                print(" p",p,"sign",s,"n",len(c))
                for q in c[:5 if p<.005 else 3]:
                    w=ml[cl==q["id"]]; u,k=np.unique(w[w>=0],return_counts=True); o=np.argsort(-k)[:4]
                    print("    k",q["k"],"pfwe %.3g"%q["p_fwe"],"t %.1f"%q["t"],X[q["ijk"]].astype(int),[(lab[u[j]][:34],int(k[j])) for j in o])
E
OPENBLAS_NUM_THREADS=2 python $TMPDIR/w/grp.py $TMPDIR/w/all.pkl; date -u
```

**Agent calls Bash**

```bash
. $TMPDIR/w/v/bin/activate; cat > $TMPDIR/w/lmm.py <<'E'
import sys,pickle,time; sys.path.insert(0,"entries/brennan-2016")
import numpy as np, pandas as pd, alice as A
R,mask=pickle.load(open(sys.argv[1],"rb"))
F=A.files(); a=A.words(A.table(F,"code/annotations.tsv")); pw,_=A.sound(F)
DD={}
for r in R:
    D=A.predictors(a,pw,r["onset"]).iloc[r["first"]-10:].reset_index(drop=True); D[A.MOVE]=r["move"][r["first"]:]; DD[r["sub"]]=D
prim=dict(LATL=("sum","pole","centre",None),RATL=("sum","pole","centre",None),LPTL=("sum",None,"centre",None),LIFG=("sum",None,None,None),LIPL=("sum",None,None,None),LPreM=(None,None,None,"whole"))
def get(roi,key,loc,pick):
    ys,Ds=[],[]
    for r in R:
        q=next(q for q in r["peaks"] if q["roi"]==roi and (q["rule50"],q["pole"],q["heschl"],q["mfg"])==key and q["loc"]==loc and q["pick"]==pick)
        if q["n_peaks"]: ys.append(r["series"][(q["x"],q["y"],q["z"])]); Ds.append(DD[r["sub"]])
    return ys,Ds
if __name__=="__main__":
  t=time.time()
  for roi in A.ROIS:
    ys,Ds=get(roi,prim[roi],"full","max"); r=A.roi_tests(ys,Ds); print("=====",roi,len(ys),round(time.time()-t,1)); print(r.drop(columns="ok").round(4).to_string())
  # statsmodels check
  import statsmodels.api as sm
  names=A.CTRL+A.MOVE+["cfg.surp"]; ys,Ds=get("LATL",prim["LATL"],"full","max"); M=A.LMM(ys,[np.where([n in A.MOVE for n in names],D[names]-D[names].mean(),A.z(D[names])) for D in Ds],names)
  f=M.fit(names); X=np.concatenate([np.c_[np.ones(len(y)),np.where([n in A.MOVE for n in names],D[names]-D[names].mean(),A.z(D[names]))] for y,D in zip(ys,Ds)]); y=np.concatenate(ys); g=np.repeat(range(len(ys)),[len(v) for v in ys])
  m=sm.MixedLM(y,X,g,exog_re=X[:,[0,2]]).fit(reml=False); print("mine",-f["dev"]/2,f["b"]["cfg.surp"],f["se"]["cfg.surp"],"sm",m.llf,m.params[11],m.bse[11])
E
OPENBLAS_NUM_THREADS=1 python $TMPDIR/w/lmm.py $TMPDIR/w/all.pkl; date -u
```

```
/tmp/claude-1001/w/cnt.py:5: Pandas4Warning: 'str' is not supported as a fill value for float64 dtype. In a future version, calling fillna with an incompatible value will raise. Explicitly cast to a common dtype before filling.
  print(p.fillna("-").groupby(["roi","loc","pick","rule50","pole","heschl","mfg"]).has.sum().unstack("loc").to_string())
loc                                    alone  full
roi   pick rule50 pole   heschl mfg               
LATL  max  one    nopole centre -         14    12
                         edge   -         11     6
                  pole   centre -         21    19
                         edge   -         21    18
           sum    nopole centre -         22    18
                         edge   -         22    15
                  pole   centre -         22    21
                         edge   -         22    20
      pref one    nopole centre -         14    12
                         edge   -         11     6
                  pole   centre -         21    19
                         edge   -         21    18
           sum    nopole centre -         22    18
                         edge   -         22    15
                  pole   centre -         22    21
                         edge   -         22    20
[... 36 more lines not kept]
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/w/grp.py", line 2, in <module>
    import numpy as np, alice as A
  File "entries/brennan-2016/alice.py", line 28, in <module>
    import pandas as pd
  File "/tmp/claude-1001/w/v/lib/python3.12/site-packages/pandas/__init__.py", line 46, in <module>
    from pandas.core.api import (
  File "/tmp/claude-1001/w/v/lib/python3.12/site-packages/pandas/core/api.py", line 46, in <module>
    from pandas.core.groupby import (
  File "/tmp/claude-1001/w/v/lib/python3.12/site-packages/pandas/core/groupby/__init__.py", line 1, in <module>
    from pandas.core.groupby.generic import (
  File "/tmp/claude-1001/w/v/lib/python3.12/site-packages/pandas/core/groupby/generic.py", line 62, in <module>
    from pandas.core.frame import DataFrame
  File "/tmp/claude-1001/w/v/lib/python3.12/site-packages/pandas/core/frame.py", line 150, in <module>
    from pandas.core.generic import NDFrame
  File "/tmp/claude-1001/w/v/lib/python3.12/site-packages/pandas/core/generic.py", line 123, in <module>
    from pandas.core.methods.describe import describe_ndframe
  File "/tmp/claude-1001/w/v/lib/python3.12/site-packages/pandas/core/methods/describe.py", line 38, in <module>
    from pandas.io.formats.format import format_percentiles
  File "/tmp/claude-1001/w/v/lib/python3.12/site-packages/pandas/io/formats/format.py", line 89, in <module>
[... 10 more lines not kept]
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/w/lmm.py", line 2, in <module>
    import numpy as np, pandas as pd, alice as A
  File "/tmp/claude-1001/w/v/lib/python3.12/site-packages/pandas/__init__.py", line 46, in <module>
    from pandas.core.api import (
  File "/tmp/claude-1001/w/v/lib/python3.12/site-packages/pandas/core/api.py", line 46, in <module>
    from pandas.core.groupby import (
  File "/tmp/claude-1001/w/v/lib/python3.12/site-packages/pandas/core/groupby/__init__.py", line 1, in <module>
    from pandas.core.groupby.generic import (
  File "/tmp/claude-1001/w/v/lib/python3.12/site-packages/pandas/core/groupby/generic.py", line 62, in <module>
    from pandas.core.frame import DataFrame
  File "/tmp/claude-1001/w/v/lib/python3.12/site-packages/pandas/core/frame.py", line 150, in <module>
    from pandas.core.generic import NDFrame
  File "/tmp/claude-1001/w/v/lib/python3.12/site-packages/pandas/core/generic.py", line 123, in <module>
    from pandas.core.methods.describe import describe_ndframe
  File "/tmp/claude-1001/w/v/lib/python3.12/site-packages/pandas/core/methods/describe.py", line 38, in <module>
    from pandas.io.formats.format import format_percentiles
  File "/tmp/claude-1001/w/v/lib/python3.12/site-packages/pandas/io/formats/format.py", line 89, in <module>
    from pandas.io.common import (
  File "/tmp/claude-1001/w/v/lib/python3.12/site-packages/pandas/io/common.py", line 33, in <module>
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
. $TMPDIR/w/v/bin/activate; cd $TMPDIR/w && mv grp.py groupmaps.py && cd - >/dev/null; python - <<'E'
p="entries/brennan-2016/alice.py"; s=open(p).read()
a=s.index("    hes = np.zeros(SHAPE, bool)"); b=s.index("    return dict(sub=sub, move=mov")
s=s[:a]+'''    aud = area["auditory"].reshape(-1)[flat] & ~zero      # for the clock check only
    sd = Y[:, aud].std(0)
    stl = (Y[:, aud] / sd).mean(1)
'''+s[b:]
s=s.replace("temporal=stl)","auditory=stl)")
s=s.replace("        for key, m in area.items():\n","        for key, m in area.items():\n            if key == \"auditory\":\n                continue\n")
s=s.replace('''        out["LIPL", rule, None, None, None] = over(parts(lab, "Left", "Angular", "Supramarginal"), rule)
''','''        out["LIPL", rule, None, None, None] = over(parts(lab, "Left", "Angular", "Supramarginal"), rule)
    out["auditory"] = P[..., parts(lab, "Left", "Heschl") + parts(lab, "Right", "Heschl")].max(-1) > 25
''')
open(p,"w").write(s)
E
(OPENBLAS_NUM_THREADS=1 python $TMPDIR/w/lmm.py $TMPDIR/w/all.pkl > $TMPDIR/w/lmm.out 2>&1 &  OPENBLAS_NUM_THREADS=1 python $TMPDIR/w/groupmaps.py $TMPDIR/w/all.pkl > $TMPDIR/w/grp.out 2>&1 & wait); cat $TMPDIR/w/grp.out $TMPDIR/w/lmm.out; date -u
```

```
==== 2 mm rate N 23 vox 222258 fwhm mm [8.5 8.5 7.8] tmax 5.73 tmin -5.86
 p 0.001 sign 1 n 2
    k 63 pfwe 0.108 t 5.7 [-58 -12  -8] [('Left_Middle_Temporal_Gyrus_posteri', 21), ('Left_Superior_Temporal_Gyrus_anter', 18), ('Left_Superior_Temporal_Gyrus_poste', 13), ('Left_Middle_Temporal_Gyrus_anterio', 11)]
    k 56 pfwe 0.163 t 5.2 [-56  30   4] [('Left_Inferior_Frontal_Gyrus_pars_t', 56)]
 p 0.001 sign -1 n 2
    k 81 pfwe 0.0384 t 5.2 [-16 -70  22] [('Left_Precuneous_Cortex', 34), ('Left_Cuneal_Cortex', 21), ('Left_Supracalcarine_Cortex', 18), ('Left_Intracalcarine_Cortex', 8)]
    k 58 pfwe 0.145 t 4.3 [  4 -60  50] [('Right_Precuneous_Cortex', 50), ('Left_Precuneous_Cortex', 8)]
 p 0.01 sign 1 n 124
    k 401 pfwe 0.00669 t 4.7 [-30   8  24] [('Left_Inferior_Frontal_Gyrus_pars_o', 191), ('Left_Inferior_Frontal_Gyrus_pars_t', 87), ('Left_Precentral_Gyrus', 44), ('Left_Frontal_Operculum_Cortex', 43)]
    k 383 pfwe 0.00905 t 5.7 [-58 -12  -8] [('Left_Superior_Temporal_Gyrus_poste', 206), ('Left_Middle_Temporal_Gyrus_posteri', 89), ('Left_Superior_Temporal_Gyrus_anter', 49), ('Left_Middle_Temporal_Gyrus_anterio', 30)]
    k 204 pfwe 0.225 t 5.2 [-56  30   4] [('Left_Inferior_Frontal_Gyrus_pars_t', 196), ('Left_Frontal_Pole', 5), ('Left_Frontal_Orbital_Cortex', 2), ('Left_Inferior_Frontal_Gyrus_pars_o', 1)]
 p 0.01 sign -1 n 185
    k 1935 pfwe 5.6e-11 t 5.2 [-16 -70  22] [('Left_Precuneous_Cortex', 987), ('Right_Precuneous_Cortex', 563), ('Left_Cuneal_Cortex', 141), ('Left_Intracalcarine_Cortex', 65)]
    k 637 pfwe 0.000179 t 5.9 [ 20 -48  24] [('Right_Precuneous_Cortex', 488), ('Right_Intracalcarine_Cortex', 38), ('Right_Supracalcarine_Cortex', 37), ('Right_Cuneal_Cortex', 35)]
    k 268 pfwe 0.0688 t 4.9 [-20  54 -16] [('Left_Frontal_Pole', 267), ('Left_Frontal_Medial_Cortex', 1)]
==== 2 mm freq N 23 vox 222258 fwhm mm [8.5 8.6 7.8] tmax 5.74 tmin -6.0
 p 0.001 sign 1 n 3
    k 70 pfwe 0.075 t 4.4 [  4 -60  50] [('Right_Precuneous_Cortex', 58), ('Left_Precune
[... 198 more lines not kept]
```

**Agent calls Bash**

```bash
. $TMPDIR/w/v/bin/activate; python - <<'E'
p="entries/brennan-2016/alice.py"; s=open(p).read()
s=s.replace('''def subject(F, sub, D, mask, area, XYZ, centre):
    """Everything taken from one participant's images.

    D: predictors() for this participant (volumes 10 to 371).
    """
''','''def orth_controls(D):
    """Word frequency and prosodic breaks made orthogonal to Word Rate (variant "orth"; see notebook)."""
    D = D.copy()
    for c in ("freq", "breaks"):
        D[c] = residualise(D, c, ["rate"])
    return D


def subject(F, sub, D, sound_raw, mask, area, XYZ, centre):
    """Everything taken from one participant's images.

    D: predictors() for this participant (volumes 10 to 371). sound_raw: the sound predictor without
    convolution. Localizer and whole brain models are fitted under these readings: "full", all
    non-syntactic predictors; "alone", Word Rate alone (localizer only); "nosconv", as full with sound
    power not convolved; "orth", as full with frequency and breaks orthogonal to Word Rate.
    """
    D = D.assign(sound_raw=np.asarray(sound_raw))
''')
s=s.replace('''    for loc, names in (("full", CTRL + MOVE), ("alone", ["rate"])):
        B, se, rho = glm(Y, F32(names))
''','''    Dn, Do = D.assign(sound=D["sound_raw"]), orth_controls(D)
    for loc, names, T in (("full", CTRL + MOVE, D), ("alone", ["rate"], D),
                          ("nosconv", CTRL + MOVE, Dn), ("orth", CTRL + MOVE, Do)):
        B, se, rho = glm(Y, F32(names, T))
''')
a=s.index("    W = D[CTRL + MOVE].copy()"); b=s.index("    aud = area[")
s=s[:a]+'''    betas = {}
    for loc, T in (("full", D), ("nosconv", Dn), ("orth", Do)):
        W = T[CTRL + MOVE].copy()
        for s in ("2gram.p", "cfg.surp", "mg.td"):
            W[s] = residualise(T, s, CTRL + MOVE + SYN[:SYN.index(s)])
        B, se, rho = glm(Y * (100 / gm), F32(list(W), W))
        b = B[[1 + list(W).index(c) for c in WHOLE]].astype(np.float32)
        b[:, zero] = np.nan
        betas[loc] = b
'''+s[b:]
s=s.replace("betas=betas.astype(np.float32),","betas=betas,")
open(p,"w").write(s)
q=open("/tmp/claude-1001/w/run1.py").read()
q=q.replace("r=A.subject(F,s,D,mask","r=A.subject(F,s,D,A.predictors(a,pw,on,convolve_sound=False)['sound'],mask")
open("/tmp/claude-1001/w/run1.py","w").write(q)
E
time OPENBLAS_NUM_THREADS=1 python $TMPDIR/w/run1.py $TMPDIR/w/all.pkl | tail -3
cat > $TMPDIR/w/clock.py <<'E'
import sys,pickle; sys.path.insert(0,"entries/brennan-2016")
import numpy as np, alice as A
R,mask=pickle.load(open(sys.argv[1],"rb")); F=A.files(); a=A.words(A.table(F,"code/annotations.tsv")); pw,rms=A.sound(F)
T=np.array([r["auditory"][-357:] for r in R]); N=len(T); subs=[r["sub"] for r in R]
def isc(lag):  # each vs mean others, shifted by lag TRs
    o=[]
    for i in range(N):
        m=np.delete(T,i,0).mean(0); o.append(np.corrcoef(T[i][max(0,lag):357+min(0,lag)],m[max(0,-lag):357-max(0,lag)])[0,1])
    return np.array(o)
L=np.array([isc(k) for k in range(-6,7)]); print("ISC by lag(TR)",dict(zip(range(-6,7),L.mean(1).round(3)))); print({s:(int(L[:,i].argmax()-6),round(L[6,i],2)) for i,s in enumerate(subs)})
sh=np.arange(-6,7,1.)
for nm,x in (("power",pw),("rms",rms)):
  for v in ("sound","rate"):
    Q=np.array([[np.corrcoef(T[i],A.dct_filter(A.predictors(a,x,r["onset"],shift=-s,orth=False)[v].to_numpy())[-357:])[0,1] for s in sh] for i,r in enumerate(R)])
    print(nm,v,"group mean r",dict(zip(sh,Q.mean(0).round(3)))); print("  best",{s:int(sh[k]) for s,k in zip(subs,Q.argmax(1))})
E
OPENBLAS_NUM_THREADS=1 python $TMPDIR/w/clock.py $TMPDIR/w/all.pkl; date -u
```

```
51 0.0047 (64, 64, 33, 390) gm 2820 rho 0.25 zero 234 mov [0.23 0.55 0.75 0.01 0.   0.  ] 18 s rss 2755 {'LATL': 3.8, 'RATL': 3.4, 'LIFG': 3.5, 'LPTL': 4.0, 'LIPL': 2.1, 'LPreM': 0}
53 0.0052 (64, 64, 33, 390) gm 3109 rho 0.4 zero 0 mov [0.28 0.39 1.6  0.02 0.01 0.01] 16 s rss 2755 {'LATL': 3.7, 'RATL': 3.7, 'LIFG': 3.8, 'LPTL': 3.2, 'LIPL': 2.9, 'LPreM': 2.9}
158.39975833892822

real	2m44.171s
user	4m5.845s
sys	0m59.268s
ISC by lag(TR) {-6: np.float64(-0.007), -5: np.float64(-0.016), -4: np.float64(-0.002), -3: np.float64(0.015), -2: np.float64(0.019), -1: np.float64(0.078), 0: np.float64(0.152), 1: np.float64(0.076), 2: np.float64(0.023), 3: np.float64(0.019), 4: np.float64(0.001), 5: np.float64(-0.013), 6: np.float64(-0.007)}
{'18': (0, np.float64(0.15)), '22': (0, np.float64(0.08)), '23': (2, np.float64(0.06)), '24': (-2, np.float64(0.01)), '26': (-5, np.float64(0.08)), '28': (0, np.float64(0.25)), '30': (-1, np.float64(0.12)), '31': (0, np.float64(0.25)), '35': (0, np.float64(0.31)), '36': (0, np.float64(0.23)), '37': (0, np.float64(0.22)), '39': (0, np.float64(0.18)), '41': (4, np.float64(0.07)), '42': (0, np.float64(0.14)), '43': (-6, np.float64(0.08)), '44': (0, np.float64(0.16)), '45': (0, np.float64(0.19)), '47': (0, np.float64(0.11)), '48': (0, np.float64(0.17)), '49': (5, np.float64(0.1)), '50': (0, np.float64(0.25)), '51': (0, np.float64(0.21)), '53': (-2, np.float64(0.13))}
power sound group mean r {np.float64(-6.0): np.float64(0.047), np.float64(-5.0): np.float64(0.061), np.float64(-4.0): np.float64(0.075), np.float64(-3.0): np.float64(0.084), np.float64(-2.0): np.float64(0.083), np.float64(-1.0): np.float64(0.067), np.float64(0.0): np.float64(0.043), np.float64(1.0): np.float64(0.025), np.float64(2.0): np.float64(0.019), np.float64(3.0): np.float64(0.022), np.float64(4.0): np.float64(0.023), np.float64(5.0): np.float64(0.02), np.float64(6.0): np.float64(0.012)}
  best {'18': -3, '22': -4, '23': 0, '24': -6, '26': -2, '28': -3, '30': -3, '31': -4, '35
[... 7 more lines not kept]
```

**Agent calls Bash**

```bash
. $TMPDIR/w/v/bin/activate; cat > $TMPDIR/w/onset.py <<'E'
import sys,pickle; sys.path.insert(0,"entries/brennan-2016")
import numpy as np, alice as A
from concurrent.futures import ProcessPoolExecutor as Pq
R,mask=pickle.load(open(sys.argv[1],"rb")); F=A.files(); pw,rms=A.sound(F); PR,lab,XYZ=A.atlas(); aud=A.areas(PR,lab,XYZ)["auditory"]
T=np.array([r["auditory"][-357:] for r in R])
g=np.array([r["onset"]>0.1 for r in R])
def fir(y,x):
    n=A.NVOL; e=np.zeros(n*200+4000); e[:min(len(e),len(x))]=x[:len(e)]
    b=e[:n*200].reshape(n,2,100).mean(2).ravel()  # 1 s bins
    lags=range(-8,18); idx=np.arange(15,372)*2
    X=np.array([[b[i-l] if 0<=i-l<len(b) else 0 for l in lags] for i in idx]); X=A.dct_filter(X-X.mean(0)); X/=X.std()
    P=np.diff(np.eye(len(lags)),axis=0); return np.linalg.solve(X.T@X+30*np.eye(len(lags))+100*P.T@P,X.T@A.dct_filter(y))
for nm,m in (("all",slice(None)),("group1 single echo",g),("group2 multi echo",~g)):
    print(nm,"FIR lag(s):",dict(zip(range(-8,18),(100*fir(T[m].mean(0),rms)).round(1))))
def f(s):
    h,q=A.image(F,A.pre_name(s)); y=np.stack([q[...,t][aud] for t in range(372)]).astype(float); y=y[:,y.min(0)>0]; y=100*(y/y[20:].mean(0)-1); return y.mean(1)[:30]
S=["18","28","31","35","36","39","44","45","50"]
with Pq(3) as ex: O=np.array(list(ex.map(f,S)))
print("first 30 volumes, % of mean; story starts at 20.1 s (volume 10)"); print(np.c_[np.arange(30),np.arange(30)*2,O.mean(0).round(2),O[:5].mean(0).round(2),O[5:].mean(0).round(2)])
E
OPENBLAS_NUM_THREADS=1 python $TMPDIR/w/onset.py $TMPDIR/w/all.pkl; date -u
```

```
all FIR lag(s): {-8: np.float64(-1.2), -7: np.float64(-1.0), -6: np.float64(-0.8), -5: np.float64(-1.0), -4: np.float64(0.2), -3: np.float64(-0.2), -2: np.float64(0.8), -1: np.float64(0.1), 0: np.float64(1.0), 1: np.float64(0.3), 2: np.float64(3.0), 3: np.float64(4.1), 4: np.float64(3.0), 5: np.float64(0.6), 6: np.float64(0.1), 7: np.float64(-0.6), 8: np.float64(0.3), 9: np.float64(0.5), 10: np.float64(0.5), 11: np.float64(0.7), 12: np.float64(-0.8), 13: np.float64(0.6), 14: np.float64(-0.4), 15: np.float64(-0.6), 16: np.float64(-0.3), 17: np.float64(-0.6)}
group1 single echo FIR lag(s): {-8: np.float64(-1.4), -7: np.float64(-0.6), -6: np.float64(0.3), -5: np.float64(-0.0), -4: np.float64(0.5), -3: np.float64(0.4), -2: np.float64(0.8), -1: np.float64(0.1), 0: np.float64(1.6), 1: np.float64(1.3), 2: np.float64(4.4), 3: np.float64(4.5), 4: np.float64(3.5), 5: np.float64(1.5), 6: np.float64(0.5), 7: np.float64(0.7), 8: np.float64(0.8), 9: np.float64(0.8), 10: np.float64(1.1), 11: np.float64(0.8), 12: np.float64(-0.5), 13: np.float64(-0.2), 14: np.float64(-1.1), 15: np.float64(-1.5), 16: np.float64(-0.9), 17: np.float64(-1.5)}
group2 multi echo FIR lag(s): {-8: np.float64(-1.1), -7: np.float64(-1.4), -6: np.float64(-1.7), -5: np.float64(-2.0), -4: np.float64(-0.2), -3: np.float64(-0.6), -2: np.float64(0.8), -1: np.float64(0.1), 0: np.float64(0.6), 1: np.float64(-0.7), 2: np.float64(1.7), 3: np.float64(3.7), 4: np.float64(2.6), 5: np.float64(-0.2), 6: np.float64(-0.2), 7: np.float64(-1.7), 8: np.float64(-0.1), 9: np.float64(0.2), 10: np.float64(-0.0), 11: np.float64(0.5), 12: np.float64(-1.1), 13: np.float64(1.3), 14: np.float64(0.3), 15: np.float64(0.3), 16: np.float64(0.1), 17: np.float64(0.1)}
first 30 volumes, % of mean; story starts at 20.1 s (volume 10)
[[ 0.000e+00  0.000e+00  3.797e+01  3.682e+01  3.940e+01]
 [ 1.000e+00  2.000e+00  1.950e+00  2.010e+00  1.880e+00]
 [ 2.000e+00  4.000e+00  5.600e-01  6.200e-01  4.800e-01]
 [ 3.000e+00  6.000e+00  9.000e-02  1.100
[... 27 more lines not kept]
```

**Agent calls Bash**

```bash
. $TMPDIR/w/v/bin/activate; cat >> entries/brennan-2016/alice.py <<'E'


# ---------------------------------------------------------------- readings of the region analysis

# The main reading: the first the criteria list for every open detail.
MAIN = dict(loc="full", pick="max", rule50="sum", pole="pole", heschl="centre", mfg="whole",
            bold="raw", hp=False, sound="conv", corr=True)
MODEL = ("bold", "hp", "sound", "corr")


def region_keys(roi):
    """Every reading of a region's definition (criterion of table1-roi-timecourse-counts)."""
    from itertools import product
    o = dict(loc=("full", "alone"), pick=("max",), rule50=(None,), pole=(None,), heschl=(None,), mfg=(None,))
    if roi in ("LATL", "RATL"):
        o.update(pick=("max", "pref"), rule50=("sum", "one"), pole=("pole", "nopole"), heschl=("centre", "edge"))
    elif roi == "LPTL":
        o.update(rule50=("sum", "one"), heschl=("centre", "edge"))
    elif roi == "LIFG":
        o.update(pick=("max", "pref"), rule50=("sum", "one"))
    elif roi == "LIPL":
        o.update(rule50=("sum", "one"))
    else:
        o.update(mfg=("whole", "half"))
    return [dict(zip(o, v)) for v in product(*o.values())]


def main_key(roi):
    return next(k for k in region_keys(roi) if all(v is None or v == MAIN[n] for n, v in k.items()))


def select(R, roi, key, sound="conv"):
    """Participants with the region under a reading: list of (sub, centre)."""
    loc = "nosconv" if (sound == "raw" and key["loc"] == "full") else key["loc"]
    out = []
    for r in R:
        for q in r["peaks"]:
            if q["roi"] == roi and q["loc"] == loc and all(q[n] == key[n] for n in key if n != "loc"):
                if q["n_peaks"]:
                    out.append((r["sub"], (q["x"], q["y"], q["z"])))
    return out


def region_job(args):
    """All model readings for one set of timecourses (one process of the grid)."""
    ys, Dc, Dr, models = args
    out = []
    for m in models:
        t = roi_tests(ys, Dc if m["sound"] == "conv" else Dr, m["bold"], m["hp"], m["corr"])
        out.append(t.assign(**m))
    return pd.concat(out)
E
cat > $TMPDIR/w/grid.py <<'E'
import sys,pickle,time; sys.path.insert(0,"entries/brennan-2016")
from itertools import product
import numpy as np, pandas as pd, alice as A
from concurrent.futures import ProcessPoolExecutor as Pq
R,mask=pickle.load(open(sys.argv[1],"rb")); rois=A.ROIS
F=A.files(); a=A.words(A.table(F,"code/annotations.tsv")); pw,rms=A.sound(F); by={r["sub"]:r for r in R}
def preds(**kw):
    o={}
    for r in R:
        D=A.predictors(a,kw.get("x",pw),r["onset"],**{k:v for k,v in kw.items() if k!="x"}).iloc[r["first"]-10:].reset_index(drop=True); D[A.MOVE]=r["move"][r["first"]:]; o[r["sub"]]=D
    return o
DC,DR=preds(),preds(convolve_sound=False)
jobs={}; 
for roi in rois:
    for k in A.region_keys(roi):
        for snd in ("conv","raw"):
            jobs.setdefault((roi,tuple(A.select(R,roi,k,snd)),snd),[]).append(k)
print("jobs",len(jobs)); t=time.time()
def args(j):
    sel=j[1]; return ([by[s]["series"][c] for s,c in sel],[DC[s] for s,_ in sel],[DR[s] for s,_ in sel],[dict(bold=b,hp=h,sound=j[2],corr=c) for b,h,c in product(("raw","z"),(False,True),(True,False))])
with Pq(4) as ex: res=list(ex.map(A.region_job,map(args,jobs)))
rows=[]
for (j,ks),r in zip(jobs.items(),res):
    for k in ks: rows.append(r.assign(roi=j[0],n=len(j[1]),**{a_:(b_ or "-") for a_,b_ in k.items()}))
G=pd.concat(rows,ignore_index=True); G.to_pickle(sys.argv[2]); print(len(G),time.time()-t,"not ok",(~G.ok).sum())
E
OPENBLAS_NUM_THREADS=1 python $TMPDIR/w/grid.py $TMPDIR/w/all.pkl $TMPDIR/w/grid.pkl; date -u
```

**Agent calls Bash**

```bash
. $TMPDIR/w/v/bin/activate; cat > $TMPDIR/w/gm2.py <<'E'
import sys,pickle; sys.path.insert(0,"entries/brennan-2016")
import numpy as np, alice as A
R,mask=pickle.load(open(sys.argv[1],"rb")); PR,lab,XYZ=A.atlas()
def vol(b): v=np.full(A.SHAPE,np.nan,np.float32); v[mask]=b; return v
L3=np.stack([A.to_3mm(PR[...,j].astype(float)) for j in range(96)],-1); X3=np.stack([A.to_3mm(XYZ[...,k]) for k in range(3)],-1)
for loc in sys.argv[2:]:
  for vox in (2,3):
    for i,n in enumerate(A.WHOLE):
        if loc=="orth" and n not in("rate","freq"): continue
        m=[vol(r["betas"][loc][i]) for r in R]; m=np.array([A.to_3mm(x) for x in m] if vox==3 else m)
        g=A.Group(m); L,X=(L3,X3) if vox==3 else (PR[...,:96],XYZ); ml=np.where(L.max(-1)>0,L.argmax(-1),-1)
        print("====",loc,vox,"mm",n,"tmax",g.t[g.mask].max().round(2),"tmin",g.t[g.mask].min().round(2),"nvox>.001 L/R",((g.t>3.5)&(X[...,0]<0)).sum(),((g.t>3.5)&(X[...,0]>0)).sum())
        for p,s in ((.001,1),(.001,-1),(.01,1),(.01,-1)):
            c,cl=g.clusters(p,50 if p<.005 else 0,s)
            for q in c[:9 if p<.005 else 2]:
                w=ml[cl==q["id"]]; u,k=np.unique(w[w>=0],return_counts=True); o=np.argsort(-k)[:4]
                print("  ",p,s,"k",q["k"],"pfwe %.3g"%q["p_fwe"],"t %.1f"%q["t"],X[q["ijk"]].astype(int),[(lab[u[j]][:30],int(k[j])) for j in o])
E
for l in nosconv orth; do OPENBLAS_NUM_THREADS=1 python $TMPDIR/w/gm2.py $TMPDIR/w/all.pkl $l > $TMPDIR/w/g_$l.out 2>&1 & done; wait; cat $TMPDIR/w/g_*.out
python - <<'E'
import sys,pickle; sys.path.insert(0,"entries/brennan-2016")
import pandas as pd, os
R,_=pickle.load(open(os.environ.get("TMPDIR","/tmp")+"/w/all.pkl","rb"))
p=pd.concat([pd.DataFrame(r["peaks"]) for r in R]); p["has"]=p.n_peaks>0
p[["rule50","pole","heschl","mfg"]]=p[["rule50","pole","heschl","mfg"]].astype(object).where(p[["rule50","pole","heschl","mfg"]].notna(),"-")
print(p[p.pick=="max"].groupby(["roi","rule50","pole","heschl","mfg","loc"]).has.sum().unstack("loc").to_string())
E
```

```
jobs 163
12672 81.47453141212463 not ok 0
Thu Dec 31 03:45:25 UTC 2026
```

```
==== nosconv 2 mm rate tmax 6.39 tmin -5.68 nvox>.001 L/R 333 21
   0.001 1 k 130 pfwe 0.00326 t 6.4 [-56 -12  -8] [('Left_Superior_Temporal_Gyrus_p', 53), ('Left_Superior_Temporal_Gyrus_a', 32), ('Left_Middle_Temporal_Gyrus_pos', 30), ('Left_Middle_Temporal_Gyrus_ant', 11)]
   0.001 1 k 53 pfwe 0.202 t 5.4 [-56  30   4] [('Left_Inferior_Frontal_Gyrus_pa', 53)]
   0.001 -1 k 94 pfwe 0.0201 t 5.4 [-16 -70  22] [('Left_Precuneous_Cortex', 51), ('Left_Cuneal_Cortex', 22), ('Left_Supracalcarine_Cortex', 14), ('Left_Intracalcarine_Cortex', 7)]
   0.001 -1 k 66 pfwe 0.0951 t 4.4 [  4 -60  50] [('Right_Precuneous_Cortex', 57), ('Left_Precuneous_Cortex', 9)]
   0.01 1 k 535 pfwe 0.000903 t 6.4 [-56 -12  -8] [('Left_Superior_Temporal_Gyrus_p', 267), ('Left_Middle_Temporal_Gyrus_pos', 133), ('Left_Superior_Temporal_Gyrus_a', 62), ('Left_Middle_Temporal_Gyrus_ant', 40)]
   0.01 1 k 427 pfwe 0.00482 t 4.6 [-30   8  24] [('Left_Inferior_Frontal_Gyrus_pa', 227), ('Left_Inferior_Frontal_Gyrus_pa', 86), ('Left_Precentral_Gyrus', 46), ('Left_Frontal_Operculum_Cortex', 35)]
   0.01 -1 k 2176 pfwe 7.55e-12 t 5.4 [-16 -70  22] [('Left_Precuneous_Cortex', 1114), ('Right_Precuneous_Cortex', 594), ('Left_Cuneal_Cortex', 172), ('Left_Lateral_Occipital_Cortex_', 63)]
   0.01 -1 k 590 pfwe 0.000402 t 5.3 [ 22 -48  24] [('Right_Precuneous_Cortex', 437), ('Right_Intracalcarine_Cortex', 41), ('Right_Supracalcarine_Cortex', 40), ('Right_Cuneal_Cortex', 38)]
==== nosconv 2 mm freq tmax 5.65 tmin -6.33 nvox>.001 L/R 193 247
   0.001 1 k 70 pfwe 0.0756 t 4.4 [  4 -60  50] [('Right_Precuneous_Cortex', 58), ('Left_Precuneous_Cortex', 12)]
   0.001 1 k 64 pfwe 0.107 t 4.7 [-16 -68  22] [('Left_Precuneous_Cortex', 27), ('Left_Cuneal_Cortex', 18), ('Left_Supracalcarine_Cortex', 13), ('Left_Intracalcarine_Cortex', 6)]
   0.001 1 k 51 pfwe 0.227 t 4.8 [ 52 -18  12] [('Right_Central_Opercular_Cortex', 33), ("Right_Heschl's_Gyrus_(includes", 9), ('Right_Parietal_Operculum_Corte', 6), ('Right_Planum_Temporal
[... 144 more lines not kept]
```

**Agent calls Bash**

```bash
. $TMPDIR/w/v/bin/activate; cat >> entries/brennan-2016/alice.py <<'E'


ALPHA = 0.05 / 6                           # Bonferroni over six regions (paper 2.5)


def judge(T, col="p", bcol="b"):
    """Outcome of every region claim from one set of six tables (roi -> table by predictor).

    col/bcol: "p"/"b" for reading (a) of the comparison order, "p_step"/"b_step" for (b), and
    "p_null" for (c), which only table1-latl-markov has. Follows the criteria word for word.
    """
    s1 = lambda roi, s: bool(T[roi].sig1[s])
    ad = lambda roi, s: bool(T[roi][col][s] < ALPHA)
    pos = lambda roi, s: bool(T[roi][bcol][s] > 0)
    grade = lambda hits, n: "reproduced" if hits == n else "partially_reproduced" if hits else "not_reproduced"
    four, o = ["LATL", "RATL", "LIFG", "LPTL"], {}
    o["fig4-cfg-surprisal-all-rois"] = grade(sum(s1(r, "cfg.surp") for r in ROIS), 6)
    o["fig4-pos-ngrams-four-rois"] = grade(sum(s1(r, s) for r in four for s in ("2gram.p", "3gram.p")), 8)
    one = [s1(r, "cfg.bu") or s1(r, "cfg.td") for r in ("LATL", "LPTL")]
    other = any(s1(r, s) for r in ("RATL", "LIFG", "LIPL", "LPreM") for s in ("cfg.bu", "cfg.td"))
    o["fig4-cfg-node-counts-latl-lptl"] = ("reproduced" if all(one) and not other else
                                           "partially_reproduced" if any(one) else "not_reproduced")
    o["fig4-mg-node-counts-four-rois"] = grade(sum(s1(r, "mg.bu") or s1(r, "mg.td") for r in four), 4)
    o["table1-latl-markov"] = grade(ad("LATL", "3gram.l") + ad("LATL", "2gram.p"), 2)
    o["table1-latl-cfg"] = grade(ad("LATL", "cfg.surp") + ad("LATL", "cfg.td"), 2)
    o["table1-latl-mg"] = ("not_reproduced" if not ad("LATL", "mg.td") else
                           "reproduced" if pos("LATL", "mg.td") else "partially_reproduced")
    a = ad("RATL", "2gram.p") + ad("RATL", "cfg.surp")
    extra = any(ad("RATL", s) for s in SYN if s not in ("2gram.p", "cfg.surp"))
    o["table1-ratl-pos-bigram-cfg-surprisal"] = ("reproduced" if a == 2 and not extra else
                                                 "partially_reproduced" if a else "not_reproduced")
    o["table1-lifg-markov"] = grade(sum(ad("LIFG", s) for s in SYN[:3]), 3)
    o["table1-lifg-no-hierarchical"] = ("not_reproduced" if any(ad("LIFG", s) for s in SYN[4:])
                                        else "reproduced")
    o["table1-lptl-markov"] = grade(sum(ad("LPTL", s) for s in SYN[:3]), 3)
    o["table1-lptl-cfg"] = grade(ad("LPTL", "cfg.surp") + ad("LPTL", "cfg.td"), 2)
    m = [(ad("LPTL", s), pos("LPTL", s)) for s in ("mg.bu", "mg.td")]
    o["table1-lptl-mg"] = ("reproduced" if all(x and y for x, y in m) else "partially_reproduced"
                           if any(x and y for x, y in m) or all(x for x, _ in m) else "not_reproduced")
    e = [ad(r, "cfg.surp") for r in ("LIPL", "LPreM")]
    clean = [not any(ad(r, s) for s in SYN if s != "cfg.surp") for r in ("LIPL", "LPreM")]
    o["table1-lipl-lprem-cfg-surprisal-only"] = (
        "reproduced" if all(e) and all(clean) else "partially_reproduced"
        if all(e) or any(x and y for x, y in zip(e, clean)) else "not_reproduced")
    o["table1-mg-absent-outside-left-temporal"] = (
        "not_reproduced" if any(ad(r, s) for r in ("RATL", "LIFG", "LIPL", "LPreM")
                                for s in ("mg.bu", "mg.td")) else "reproduced")
    return o
E
cat > $TMPDIR/w/judge.py <<'E'
import sys; sys.path.insert(0,"entries/brennan-2016")
import pandas as pd, numpy as np, alice as A
G=pd.read_pickle(sys.argv[1]); idc=["loc","pick","rule50","pole","heschl","mfg"]
print("share of readings significant: single (Fig 4); nested p; step p, with share positive b")
rows=[]
for (roi,s),g in G.groupby(["roi","syn"],sort=False):
    rows.append((roi,s,len(g),g.sig1.mean(),(g.b1>0).mean(),(g.p<A.ALPHA).mean(),(g.b>0).mean(),(g.p_step<A.ALPHA).mean(),(g.b_step>0).mean()))
t=pd.DataFrame(rows,columns="roi syn n sig1 b1pos sigA bpos sigB bposB".split()).round(2); print(t.to_string())
def main(roi,**m):
    k={a:(b or "-") for a,b in A.main_key(roi).items()}; mm={**{x:A.MAIN[x] for x in A.MODEL},**m}
    q=np.logical_and.reduce([G[c]==v for c,v in {**k,**mm,"roi":roi}.items()]); return G[q].set_index("syn")
from itertools import product
for b,h,s,c in product(("raw","z"),(False,True),("conv","raw"),(True,)):
    T={r:main(r,bold=b,hp=h,sound=s,corr=c) for r in A.ROIS}
    oa,ob=A.judge(T),A.judge(T,"p_step","b_step"); print(b,h,s,c,{k[:32]:(oa[k][:4],ob[k][:4]) for k in oa})
E
python $TMPDIR/w/judge.py $TMPDIR/w/grid.pkl; date -u
```

```
share of readings significant: single (Fig 4); nested p; step p, with share positive b
      roi       syn    n  sig1  b1pos  sigA  bpos  sigB  bposB
0    LATL   2gram.l  512  0.21   0.65  0.10  0.65  0.10   0.65
1    LATL   3gram.l  512  0.51   0.00  0.22  0.00  0.17   0.00
2    LATL   2gram.p  512  0.62   0.97  0.43  0.97  0.41   0.97
3    LATL   3gram.p  512  0.21   0.92  0.15  0.03  0.11   0.51
4    LATL  cfg.surp  512  0.65   0.98  0.15  0.94  0.30   0.98
5    LATL    cfg.bu  512  0.25   0.88  0.02  0.79  0.08   0.82
6    LATL    cfg.td  512  0.75   1.00  0.46  0.96  0.43   1.00
7    LATL     mg.bu  512  0.65   0.91  0.05  0.76  0.23   0.82
8    LATL     mg.td  512  0.66   0.91  0.00  0.73  0.08   0.79
9    RATL   2gram.l  512  0.16   0.70  0.04  0.70  0.04   0.70
10   RATL   3gram.l  512  0.15   0.77  0.05  0.76  0.06   0.77
11   RATL   2gram.p  512  0.38   0.69  0.20  0.70  0.21   0.69
12   RATL   3gram.p  512  0.31   0.46  0.39  0.00  0.12   0.26
13   RATL  cfg.surp  512  0.48   0.23  0.37  0.06  0.23   0.11
14   RATL    cfg.bu  512  0.11   0.50  0.00  0.50  0.00   0.50
15   RATL    cfg.td  512  0.63   1.00  0.52  1.00  0.40   1.00
16   RATL     mg.bu  512  0.53   1.00  0.06  0.87  0.12   0.99
17   RATL     mg.td  512  0.71   1.00  0.12  0.76  0.29   0.93
[... 45 more lines not kept]
```

**Agent calls Bash**

```bash
. $TMPDIR/w/v/bin/activate; cat > $TMPDIR/w/nib53.py <<'E'
import sys,io,gzip; sys.path.insert(0,"entries/brennan-2016")
import numpy as np, nibabel as nib, alice as A
F=A.files(); b=A.fetch(F[A.pre_name("53")]["url"])
fh=nib.FileHolder(fileobj=gzip.GzipFile(fileobj=io.BytesIO(b)))
try:
    im=nib.Nifti1Image.from_file_map({"header":fh,"image":fh}); d=np.asanyarray(im.dataobj); print("nibabel read without error",d.shape)
    good,first=A.preprocessed(F,"53"); 
    for t in (5,9,10,11,12,20,100,371): print(t,"equal to recovered" if t>=15 else "", (np.array_equal(d[...,t],good[t-15]) if t>=15 else ""),"corr with vol 5",np.corrcoef(d[...,5].ravel()[::9],d[...,t].ravel()[::9].astype(float))[0,1].round(3))
except Exception as e: print("ERR",repr(e))
E
python $TMPDIR/w/nib53.py
cat > $TMPDIR/w/re.py <<'E'
import sys; sys.path.insert(0,"entries/brennan-2016")
import numpy as np, alice as A
from scipy import ndimage
F=A.files(); h,r=A.image(F,A.raw_name(F,"39")); v0=r[...,5].astype(float); af=h.get_best_affine()
P=np.array([[0]*6,[.3,-.2,.5,.004,-.003,.002],[-1,.8,1.5,.02,.01,-.015]])
ijk=np.stack(np.meshgrid(*map(np.arange,v0.shape),indexing="ij"),-1).reshape(-1,3); xyz=np.c_[ijk,np.ones(len(ijk))]@af.T
vs=[]
for p in P:
    q=(np.linalg.inv(af)@np.linalg.inv(A._rigid(p))@xyz.T)[:3]; vs.append(ndimage.map_coordinates(v0,q,order=3,mode="nearest").reshape(v0.shape))
print(A.realign(np.stack(vs,-1),af,h.get_zooms()).round(4)); print(P)
E
OPENBLAS_NUM_THREADS=1 python $TMPDIR/w/re.py; ls questions | head -3; cat questions/$(ls questions | head -1) | head -40; ls schema* 2>/dev/null; date -u
```

**Agent calls Skill**

```json
{
 "skill": "dataviz"
}
```

```
nibabel read without error (79, 95, 68, 372)
5   corr with vol 5 1.0
9   corr with vol 5 1.0
10   corr with vol 5 1.0
11   corr with vol 5 0.034
12   corr with vol 5 0.05
20 equal to recovered False corr with vol 5 0.46
100 equal to recovered False corr with vol 5 0.46
371 equal to recovered False corr with vol 5 0.459
Traceback (most recent call last):
  File "/tmp/claude-1001/w/re.py", line 2, in <module>
    import numpy as np, alice as A
  File "/tmp/claude-1001/w/v/lib/python3.12/site-packages/numpy/__init__.py", line 109, in <module>
    from numpy.__config__ import show_config
  File "/tmp/claude-1001/w/v/lib/python3.12/site-packages/numpy/__config__.py", line 3, in <module>
    from numpy._core._multiarray_umath import (
  File "/tmp/claude-1001/w/v/lib/python3.12/site-packages/numpy/_core/__init__.py", line 24, in <module>
    from . import multiarray
  File "/tmp/claude-1001/w/v/lib/python3.12/site-packages/numpy/_core/multiarray.py", line 11, in <module>
    from . import _multiarray_umath, overrides
[... 38 more lines not kept]
```

```
Launching skill: dataviz
```

## Prompt

Base directory for this skill: /tmp/claude-1001/bundled-skills/2.1.354/804c07553307996b1456cab356c071cf/dataviz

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
. $TMPDIR/w/v/bin/activate; rm $TMPDIR/w/re.py; python - <<'E'
p="entries/brennan-2016/alice.py"; s=open(p).read()
a=s.index("def subject(F, sub, D, sound_raw"); b=s.index("    h, raw = image(F, raw_name(F, sub))",a)
s=s[:a]+'''def tables(a, power, onset):
    """Predictor tables for one participant's first-level models (volumes 10 to 371).

    "full": the main reading. "nosconv": sound power not convolved. "orth": frequency and breaks
    orthogonal to Word Rate as well. "mid": sampled at the middle of each volume (SPM's default).
    """
    D = predictors(a, power, onset)
    return dict(full=D, nosconv=predictors(a, power, onset, convolve_sound=False), orth=orth_controls(D),
                mid=predictors(a, power, onset, shift=TR / 2))


def subject(F, sub, P, mask, area, XYZ, centre):
    """Everything taken from one participant's images. P: tables() for this participant.

    The localizer is fitted with each table, and with Word Rate alone ("alone"); the whole brain
    model with each table.
    """
'''+s[b:]
s=s.replace('''    D = D.iloc[first - NDROP:].reset_index(drop=True)
    D[MOVE] = mov[first:]
    flat''','''    P = {k: D.iloc[first - NDROP:].reset_index(drop=True) for k, D in P.items()}
    for D in P.values():
        D[MOVE] = mov[first:]
    flat''')
s=s.replace("F32 = lambda names, T=D:","F32 = lambda names, T:")
a=s.index("    Dn, Do = D.assign("); b=s.index("        B, se, rho = glm(Y, F32(names, T))")
s=s[:a]+'''    for loc, names, T in [(k, CTRL + MOVE, T) for k, T in P.items()] + [("alone", ["rate"], P["full"])]:
'''+s[b:]
s=s.replace('for loc, T in (("full", D), ("nosconv", Dn), ("orth", Do)):','for loc, T in P.items():')
s+='''

# ---------------------------------------------------------------- drivers (four processes at most)

_G = {}


def _extract(sub):
    t = time.time()
    on = float(table(_G["F"], f"sub-{sub}/sub-{sub}_task-alice_events.tsv")["onset"][0])
    r = subject(_G["F"], sub, tables(_G["a"], _G["power"], on), _G["mask"], _G["area"], _G["XYZ"], _G["centre"])
    return dict(r, onset=on, seconds=time.time() - t)


def extract(subs, workers=3, **shared):
    """subject() for every participant; about 3 GB of memory per process."""
    import multiprocessing as mp
    _G.update(shared)
    with mp.get_context("fork").Pool(workers, maxtasksperchild=1) as pool:
        return pool.map(_extract, subs, chunksize=1)


def prediction_sets(R, a, x, orth=False, **kw):
    """Predictor table with movement for every participant, on the volumes used."""
    out = {}
    for r in R:
        D = predictors(a, x, r["onset"], **kw)
        D = (orth_controls(D) if orth else D).iloc[r["first"] - NDROP:].reset_index(drop=True)
        D[MOVE] = r["move"][r["first"]:]
        out[r["sub"]] = D
    return out


def grid(R, Dc, Dr, workers=4):
    """roi_tests under every reading of the region and of the model; one row per predictor."""
    import multiprocessing as mp
    from itertools import product
    by = {r["sub"]: r for r in R}
    jobs = {}
    for roi in ROIS:
        for k in region_keys(roi):
            for snd in ("conv", "raw"):
                jobs.setdefault((roi, tuple(select(R, roi, k, snd)), snd), []).append(k)
    args = [([by[s]["series"][c] for s, c in sel], [Dc[s] for s, _ in sel], [Dr[s] for s, _ in sel],
             [dict(bold=b, hp=h, sound=snd, corr=c)
              for b, h, c in product(("raw", "z"), (False, True), (True, False))]) for _, sel, snd in jobs]
    with mp.get_context("fork").Pool(workers) as pool:
        res = pool.map(region_job, args, chunksize=2)
    rows = []
    for ((roi, sel, _), keys), t in zip(jobs.items(), res):
        for k in keys:
            rows.append(t.assign(roi=roi, n=len(sel), **{n: v or "-" for n, v in k.items()}))
    return pd.concat(rows, ignore_index=True)


def variant(R, D, loc="full", drop=(), ar1=False):
    """The six regions' tests at the main reading, with other predictors, localizer or participants."""
    by, T = {r["sub"]: r for r in R}, {}
    for roi in ROIS:
        sel = [(s, c) for s, c in select(R, roi, dict(main_key(roi), loc=loc)) if s not in drop]
        ys, Ds = [by[s]["series"][c] for s, c in sel], [D[s] for s, _ in sel]
        ar = None
        if ar1:
            ar = []
            for y, d in zip(ys, Ds):
                X = np.c_[np.ones(len(y)), d[CTRL + MOVE + SYN].to_numpy()]
                e = y - X @ np.linalg.lstsq(X, y, rcond=None)[0]
                ar.append((e[1:] * e[:-1]).sum() / (e ** 2).sum())
        T[roi] = roi_tests(ys, Ds, ar=ar).set_index("syn").assign(n=len(sel))
    return T


def group_maps(R, mask, loc, name, vox=2, drop=()):
    m = []
    for r in R:
        if r["sub"] not in drop:
            v = np.full(SHAPE, np.nan, np.float32)
            v[mask] = r["betas"][loc][WHOLE.index(name)]
            m.append(to_3mm(v) if vox == 3 else v)
    return Group(np.array(m))
'''
open(p,"w").write(s)
E
cat > $TMPDIR/w/realigncheck.py <<'E'
import sys; sys.path.insert(0,"entries/brennan-2016")
import numpy as np, alice as A
from scipy import ndimage
F=A.files(); h,r=A.image(F,A.raw_name(F,"39")); v0=r[...,5].astype(float); af=h.get_best_affine()
P=np.array([[0]*6,[.3,-.2,.5,.004,-.003,.002],[-1,.8,1.5,.02,.01,-.015]])
ijk=np.stack(np.meshgrid(*map(np.arange,v0.shape),indexing="ij"),-1).reshape(-1,3); xyz=np.c_[ijk,np.ones(len(ijk))]@af.T
vs=[ndimage.map_coordinates(v0,(np.linalg.inv(af)@np.linalg.inv(A._rigid(p))@xyz.T)[:3],order=3,mode="nearest").reshape(v0.shape) for p in P]
print(A.realign(np.stack(vs,-1),af,h.get_zooms()).round(4)); print(P)
E
cat > $TMPDIR/w/run2.py <<'E'
import sys,pickle,time; sys.path.insert(0,"entries/brennan-2016")
import alice as A
t=time.time(); F=A.files(); a=A.words(A.table(F,"code/annotations.tsv")); pw,rms=A.sound(F); mask=A.brain_mask(); PR,lab,XYZ=A.atlas()
R=A.extract(sorted(n.split("-")[1][:2] for n in F if n.endswith("preprocessed.nii.gz")),F=F,a=a,power=pw,mask=mask,area=A.areas(PR,lab,XYZ),XYZ=XYZ,centre=A.opercularis_centre(PR,lab,XYZ))
pickle.dump((R,mask),open(sys.argv[1],"wb")); print(len(R),time.time()-t)
E
OPENBLAS_NUM_THREADS=1 python $TMPDIR/w/realigncheck.py & OPENBLAS_NUM_THREADS=1 python $TMPDIR/w/run2.py $TMPDIR/w/all2.pkl; wait; date -u
ls /tmp/claude-1001/bundled-skills/2.1.354/*/dataviz/references; grep -n -i "slot\|#[0-9a-f]\{6\}" /tmp/claude-1001/bundled-skills/2.1.354/*/dataviz/references/palette.md | head -40; cat $(ls questions/*.yaml | tail -1) | head -40; sed -n 1,80p schemas/attempt.schema.json 2>/dev/null | head -5; ls *.json schemas 2>/dev/null
```

```
[[ 0.      0.      0.      0.      0.      0.    ]
 [ 0.3178 -0.189   0.5268  0.0046 -0.0031  0.0022]
 [-1.0448  0.8199  1.4355  0.0201  0.0102 -0.0146]]
[[ 0.     0.     0.     0.     0.     0.   ]
 [ 0.3   -0.2    0.5    0.004 -0.003  0.002]
 [-1.     0.8    1.5    0.02   0.01  -0.015]]
23 173.13507509231567
Thu Dec 31 03:50:23 UTC 2026
anti-patterns.md
choosing-a-form.md
color-formula.md
components.md
interaction.md
marks-and-anatomy.md
palette.md
10:Everything below is plain hex. In an HTML chart, **define the slots you use as
18:  --surface-1:      #ffffff;   /* chart surface */
19:  --text-primary:   #191919;
20:  --text-secondary: #666666;
21:  --series-1:       #257de0;   /* categorical slot 1 */
[... 71 more lines not kept]
```

**Agent**

Realignment recovers known movements to within about 0.06 mm. Now the whole-brain judging code, then everything together.

**Agent calls Bash**

```bash
. $TMPDIR/w/v/bin/activate; cat >> entries/brennan-2016/alice.py <<'E'


# ---------------------------------------------------------------- judging the whole brain claims

TEMPORAL = ["Temporal_Pole", "Superior_Temporal", "Middle_Temporal", "Inferior_Temporal", "Heschl",
            "Planum_Polare", "Planum_Temporale", "Temporal_Fusiform"]
FRONTAL = ["Frontal_Pole", "Superior_Frontal", "Middle_Frontal", "Inferior_Frontal", "Precentral",
           "Frontal_Orbital", "Frontal_Operculum", "Juxtapositional", "Paracingulate", "Frontal_Medial"]


def label_masks(P, lab, XYZ, vox=2):
    """Areas for the whole brain claims, by the most probable cortical label of each voxel."""
    pr, xyz = P[..., :96], XYZ
    if vox == 3:
        pr = np.stack([to_3mm(pr[..., j].astype(float)) for j in range(96)], -1)
        xyz = np.stack([to_3mm(XYZ[..., k].astype(float)) for k in range(3)], -1)
    best = np.where(pr.max(-1) > 0, pr.argmax(-1), -1)
    y, out = xyz[..., 1], {}
    isin = lambda side, *stems: np.isin(best, parts(lab, side, *stems))
    for side in ("Left", "Right"):
        hg = pr[..., parts(lab, side, "Heschl")[0]].astype(float)
        cy = (hg * y).sum() / hg.sum()
        out[side, "temporal"], out[side, "frontal"] = isin(side, *TEMPORAL), isin(side, *FRONTAL)
        out[side, "post_temporal"] = isin(side, "Superior_Temporal", "Middle_Temporal") & (y < cy)
        out[side, "ant_temporal"] = isin(side, "Superior_Temporal", "Middle_Temporal", "Inferior_Temporal",
                                         "Temporal_Pole") & (y > cy)
        out[side, "fusiform"] = isin(side, "Fusiform")
        out[side, "ifg"] = isin(side, "Inferior_Frontal")
        out[side, "precentral"], out[side, "postcentral"] = isin(side, "Precentral"), isin(side, "Postcentral")
        out[side, "half"] = xyz[..., 0] < 0 if side == "Left" else xyz[..., 0] > 0
    return out, best, xyz


def cluster_table(g, L, p, kmin, sign, names=()):
    """Clusters with, for each named area, the number of the cluster's voxels in it."""
    masks, best, xyz = L
    cl, lab = g.clusters(p, kmin, sign)
    for c in cl:
        m = lab == c["id"]
        c.update(sign="+" if sign > 0 else "-", peak=tuple(int(round(v)) for v in xyz[c.pop("ijk")]))
        for n in names:
            c[n[0][0] + "_" + n[1]] = int((m & masks[n]).sum())
        c["_mask"] = m
        u, k = np.unique(best[m & (best >= 0)], return_counts=True)
        c["_main"] = int(u[k.argmax()]) if len(u) else -1
    return cl


def judge_maps(G, L):
    """Outcome of each whole brain claim for one reading. G: name -> Group; L: label_masks()."""
    both = lambda n: [("Left", n), ("Right", n)]
    sig = lambda name, sign, names=(): [c for c in cluster_table(G[name], L, .001, 50, sign, names)
                                        if c["p_fwe"] < .05]
    masks, o, d = L[0], {}, {}
    c = sig("rate", 1, both("temporal") + both("frontal") + both("half"))
    T, Fr = any(q["L_temporal"] + q["R_temporal"] for q in c), any(q["L_frontal"] + q["R_frontal"] for q in c)
    nl, nr = sum(q["L_half"] for q in c), sum(q["R_half"] for q in c)
    pl, pr = (float(G["rate"].t[masks[s, "half"]].max()) for s in ("Left", "Right"))
    o["fig5-word-rate-localizer"] = ("reproduced" if T and Fr and (nl > nr or pl > pr) else
                                     "partially_reproduced" if T or Fr else "not_reproduced")
    d["fig5-word-rate-localizer"] = dict(n=len(c), temporal=T, frontal=Fr, left=nl, right=nr,
                                         t_left=round(pl, 2), t_right=round(pr, 2))
    two = lambda n, cs: sum(any(q[s + n] for q in cs) for s in ("L_", "R_"))
    grade = {2: "reproduced", 1: "partially_reproduced", 0: "not_reproduced"}
    cp, cn = (sig("2gram.p", s, both("post_temporal") + both("fusiform")) for s in (1, -1))
    o["fig5-pos-bigram-posterior-temporal"] = grade[max(two("post_temporal", cp), two("post_temporal", cn))]
    o["fig5-pos-bigram-fusiform"] = grade[two("fusiform", cp)]
    n = {(s, k): len(sig(s, k)) for s in ("cfg.surp", "mg.td") for k in (1, -1)}
    o["whole-brain-no-cfg-mg-effects"] = "not_reproduced" if any(n.values()) else "reproduced"
    d["whole-brain-no-cfg-mg-effects"] = {f"{s}{'+' if k > 0 else '-'}": v for (s, k), v in n.items()}
    for tag, kmin in (("", 50), (" (any size)", 1)):
        c = cluster_table(G["cfg.surp"], L, .01, kmin, 1, [("Left", "ant_temporal"), ("Right", "precentral"),
                                                          ("Right", "postcentral")])
        a = [q for q in c if q["L_ant_temporal"]]
        b = [q for q in c if q["R_precentral"] and q["R_postcentral"]]
        ns = all(q["p_fwe"] > .05 for q in a[:1] + b[:1])
        o["fig5-cfg-surprisal-uncorrected-trends" + tag] = (
            "reproduced" if a and b and ns else "partially_reproduced" if a or b else "not_reproduced")
        d["fig5-cfg-surprisal-uncorrected-trends" + tag] = {
            k: (v[0]["k"], round(v[0]["p_fwe"], 3), v[0]["peak"]) if v else None for k, v in
            (("left anterior temporal", a), ("right central", b))}
    c = cluster_table(G["mg.td"], L, .01, 50, 1)
    o["whole-brain-mg-no-clusters-liberal"] = "not_reproduced" if c else "reproduced"
    d["whole-brain-mg-no-clusters-liberal"] = [q["k"] for q in c]
    c = [dict(sign=q["sign"], k=q["k"], p=round(q["p_fwe"], 4), peak=q["peak"], in_ifg=q["L_ifg"])
         for s in (1, -1) for q in sig("freq", s, [("Left", "ifg")]) if q["L_ifg"]]
    o["whole-brain-frequency-lifg"] = "reproduced" if c else "not_reproduced"
    d["whole-brain-frequency-lifg"] = c
    return o, d
E
cat > $TMPDIR/w/final.py <<'E'
import sys,pickle,time; sys.path.insert(0,"entries/brennan-2016")
import numpy as np, pandas as pd, alice as A
R,mask=pickle.load(open(sys.argv[1],"rb")); PR,lab,XYZ=A.atlas()
if sys.argv[2]=="wb":
    L={v:A.label_masks(PR,lab,XYZ,v) for v in (2,3)}
    for loc,v,drop in (("full",2,()),("full",3,()),("nosconv",2,()),("nosconv",3,()),("orth",2,()),("mid",2,()),("full",2,("53",)),("orth",3,())):
        G={n:A.group_maps(R,mask,loc,n,v,drop) for n in A.WHOLE}; o,d=A.judge_maps(G,L[v]); print("##",loc,v,drop)
        for k in o: print("   ",k,o[k],d.get(k,""))
else:
    F=A.files(); a=A.words(A.table(F,"code/annotations.tsv")); pw,rms=A.sound(F); D=A.prediction_sets(R,a,pw)
    V={"main":A.variant(R,D),"orth":A.variant(R,A.prediction_sets(R,a,pw,orth=True),"orth"),"mid":A.variant(R,A.prediction_sets(R,a,pw,shift=1.),"mid"),"rms":A.variant(R,A.prediction_sets(R,a,rms)),"host":A.variant(R,A.prediction_sets(R,a,pw,clitics="host")),"no53":A.variant(R,D,drop=("53",)),"ar1":A.variant(R,D,ar1=True)}
    print(pd.DataFrame({(k,c):A.judge(T,*x) for k,T in V.items() for c,x in (("a",()),("b",("p_step","b_step")))}).replace({"reproduced":"REPR","partially_reproduced":"part","not_reproduced":"no"}).to_string())
    for k in ("main","orth","ar1"): print(k,pd.DataFrame({r:V[k][r].apply(lambda q:f"{q.b1:+.2f}{'*' if q.sig1 else ' '} {q.chi2:5.1f} {q.p:.4f}{'#' if q.p<A.ALPHA else ' '}{'+' if q.b>0 else '-'}",axis=1) for r in A.ROIS}).to_string(),{r:int(V[k][r].n.iloc[0]) for r in A.ROIS})
E
export OPENBLAS_NUM_THREADS=1; python $TMPDIR/w/final.py $TMPDIR/w/all2.pkl wb > $TMPDIR/w/wb.out 2>&1 & python $TMPDIR/w/final.py $TMPDIR/w/all2.pkl roi 2>&1; wait; cat $TMPDIR/w/wb.out; date -u
```

```
main        orth         mid         rms        host        no53         ar1      
                                           a     b     a     b     a     b     a     b     a     b     a     b     a     b
fig4-cfg-surprisal-all-rois             part  part  part  part  part  part  part  part  part  part  part  part  part  part
fig4-pos-ngrams-four-rois               part  part  part  part  part  part  part  part  part  part  part  part  part  part
fig4-cfg-node-counts-latl-lptl          part  part  part  part  part  part  part  part  part  part  part  part    no    no
fig4-mg-node-counts-four-rois           part  part  REPR  REPR  part  part  part  part  REPR  REPR  part  part  part  part
table1-latl-markov                        no    no  REPR  REPR  part  part    no    no    no    no    no    no    no    no
table1-latl-cfg                         part    no  part  part    no    no  part    no  REPR  part  part    no    no    no
table1-latl-mg                          REPR  REPR    no    no  REPR  REPR  REPR  REPR  REPR  REPR  REPR  REPR  REPR    no
table1-ratl-pos-bigram-cfg-surprisal      no    no    no    no    no    no    no    no    no    no    no    no    no    no
table1-lifg-markov                      part    no    no    no  part    no  part  part  part  part  part  part    no    no
table1-lifg-no-hierarchical               no    no    no  REPR    no    no    no    no    no    no    no    no    no    no
table1-lptl-markov                      part  part  part  part  part  part  part  part  REPR  REPR  part  part    no    no
table1-lptl-cfg                           no    no  part  REPR    no    no    no    no  REPR  part    no    no    no    no
table1-lptl-mg                            no    no    no    no    no    no    no    no    no    no    no    no    no    no
table1-lipl-lprem-cfg-surprisal-only      no    no    no    no    no    no    no    no  part    no    no    no    no    no
table1-mg-absent-outside-left-temporal  REPR  REPR    no    no    no    
[... 106 more lines not kept]
```

**Agent calls Bash**

```bash
. $TMPDIR/w/v/bin/activate; cat >> entries/brennan-2016/alice.py <<'E'


def grid_outcomes(G):
    """Outcome of every region claim under every joint reading: one row per reading and order.

    A setting (for example the 50% rule) is applied to all six regions at once.
    """
    from itertools import product
    from types import SimpleNamespace
    dims = ["loc", "pick", "rule50", "pole", "heschl", "mfg"]
    cols = ["sig1", "p", "b", "p_step", "b_step"]
    look = {}
    for key, g in G.groupby(["roi"] + dims + list(MODEL), sort=False):
        g = g.set_index("syn")
        t = {c: g[c].to_dict() for c in cols}
        look[key] = type("T", (dict,), {"sig1": t["sig1"]})(t)
    has = {r: {d: main_key(r)[d] is not None for d in dims} for r in ROIS}
    for r in ROIS:
        has[r]["pick"] = r in ("LATL", "RATL", "LIFG")
    rows = []
    opts = dict(loc=("full", "alone"), pick=("max", "pref"), rule50=("sum", "one"), pole=("pole", "nopole"),
                heschl=("centre", "edge"), mfg=("whole", "half"), bold=("raw", "z"), hp=(False, True),
                sound=("conv", "raw"), corr=(True, False))
    for v in product(*opts.values()):
        s = dict(zip(opts, v))
        T = {r: look[(r,) + tuple((s[d] if has[r][d] else ("max" if d == "pick" else "-")) for d in dims)
                  + tuple(s[m] for m in MODEL)] for r in ROIS}
        for order, c in (("a", ("p", "b")), ("b", ("p_step", "b_step"))):
            rows.append(dict(s, order=order, **judge(T, *c)))
    return pd.DataFrame(rows)
E
cat > $TMPDIR/w/go.py <<'E'
import sys,pickle,time; sys.path.insert(0,"entries/brennan-2016")
import pandas as pd, alice as A
R,mask=pickle.load(open(sys.argv[1],"rb")); F=A.files(); a=A.words(A.table(F,"code/annotations.tsv")); pw,rms=A.sound(F)
t=time.time(); G=A.grid(R,A.prediction_sets(R,a,pw),A.prediction_sets(R,a,pw,convolve_sound=False)); print("grid s",time.time()-t); G.to_pickle(sys.argv[2])
t=time.time(); O=A.grid_outcomes(G); print(len(O),time.time()-t)
C=[c for c in O if c.startswith(("fig4","table1"))]
print(pd.DataFrame({c:O[c].value_counts(normalize=True) for c in C}).T.fillna(0).round(3).to_string())
g=G[(G.syn=="3gram.l")|(G.syn=="2gram.p")]; g=g[g.roi=="LATL"]
print("LATL (c) p_null<alpha share",(g.p_null<A.ALPHA).groupby(g.syn).mean())
print("2gram.p LATL share both c", )
E
OPENBLAS_NUM_THREADS=1 python $TMPDIR/w/go.py $TMPDIR/w/all2.pkl $TMPDIR/w/grid2.pkl; date -u
```

**Agent calls Bash**

```bash
python - <<'E'
import json
for f in ("attempt","entry"):
    s=json.load(open(f"schemas/{f}.schema.json")); print(json.dumps(s)[:9000]); print()
E
cat .github/workflows/attempt.yml | grep -n -i "questions" | head; cat docs/design.md | head -60; head -c 2500 README.md; sed -n 250,330p attempts/fouke-2025-01.yaml
```

```
grid s 82.38915967941284
2048 0.3942553997039795
                                        not_reproduced  partially_reproduced  reproduced
fig4-cfg-surprisal-all-rois                      0.023                 0.977       0.000
fig4-pos-ngrams-four-rois                        0.031                 0.969       0.000
fig4-cfg-node-counts-latl-lptl                   0.082                 0.918       0.000
fig4-mg-node-counts-four-rois                    0.074                 0.926       0.000
table1-latl-markov                               0.529                 0.324       0.146
table1-latl-cfg                                  0.395                 0.538       0.067
table1-latl-mg                                   0.959                 0.000       0.041
table1-ratl-pos-bigram-cfg-surprisal             0.508                 0.492       0.000
table1-lifg-markov                               0.438                 0.562       0.000
table1-lifg-no-hierarchical                      0.703                 0.000       0.297
table1-lptl-markov                               0.109                 0.844       0.047
table1-lptl-cfg                                  0.492                 0.508       0.000
table1-lptl-mg                                   1.000                 0.000       0.000
table1-lipl-lprem-cfg-surprisal-only             0.789                 0.195       0.016
table1-mg-absent-outside-left-temporal           0.373                 0.000       0.627
LATL (c) p_null<alpha share syn
2gram.p    0.417969
[... 4 more lines not kept]
```

```
{"$schema": "https://json-schema.org/draft/2020-12/schema", "title": "One attempt at reproducing the claims of a target", "description": "Draft. To be revised after the pilot. An attempt is recorded whether or not it produced a working notebook.", "type": "object", "additionalProperties": false, "required": ["schema_version", "id", "datasets", "paper", "date", "provenance", "outcomes"], "properties": {"schema_version": {"const": 3}, "id": {"type": "string", "pattern": "^[a-z0-9]+(-[a-z0-9]+)*$"}, "datasets": {"description": "Every dataset the attempt used (docs/protocol.md, \"Record the attempt\").", "type": "array", "minItems": 1, "items": {"description": "A dataset the attempt used: the archive, the dataset's identifier there, the pinned version, and how the paper relates to it.", "type": "object", "additionalProperties": false, "required": ["archive", "id", "version", "relation"], "properties": {"archive": {"description": "The archive that holds the dataset, in lower case: dandi, ebrains, openneuro, dryad, zenodo, figshare and so on.", "type": "string", "pattern": "^[a-z][a-z0-9-]*$"}, "id": {"description": "The dataset's identifier in that archive, e.g. 000003 on DANDI.", "type": "string", "minLength": 1}, "version": {"description": "The version the attempt read, e.g. 0.220127.0436, or draft.", "type": "string", "minLength": 1}, "modified": {"description": "For a version that can still change, such as a draft, when the archive says it was last modified. A published version is fixed and needs none; it usually has a DOI instead.", "type": "string", "format": "date-time"}, "doi": {"description": "The DOI of the version read, when it has one: an identifier that holds across archives.", "type": "string", "pattern": "^10\\.[0-9]{4,9}/.+$"}, "relation": {"description": "primary: the data the paper was published with; reuses: data the paper reuses from another study.", "enum": ["primary", "reuses"]}}, "if": {"properties": {"archive": {"const": "dandi"}}}, "then": {"prop
[... 178 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/build.py <<'E'
import nbformat as nbf, yaml, textwrap, os
E="entries/brennan-2016/"
C={c["id"]:c for c in yaml.safe_load(open("claims/brennan-2016.yaml"))["claims"]}
nb=nbf.v4.new_notebook(); nb.metadata={"kernelspec":{"display_name":"Python 3","language":"python","name":"python3"}}
def md(s): nb.cells.append(nbf.v4.new_markdown_cell(s.strip("\n")))
def code(s,*tags):
    c=nbf.v4.new_code_cell(s.strip("\n")); c.metadata={"tags":list(tags)} if tags else {}; nb.cells.append(c)
def claim(i): 
    c=C[i]; return f"### {i}\n\n**Claim.** {' '.join(c['statement'].split())}\n\n> {' '.join(c['quote'].split())}\n\n({' '.join(c['source'].split())})\n"
exec(open(os.path.join(os.path.dirname(__file__),"cells.py")).read())
for i,c in enumerate(nb.cells): c["id"]=f"c{i:02d}"
nbf.validate(nb); nbf.write(nb,E+"reproduce_brennan_2016.ipynb"); print(len(nb.cells))
E
cat > $TMPDIR/w/cells.py <<'E'
RES=dict(l.split("\t",1) for l in open(os.path.join(os.path.dirname(__file__),"results.txt")).read().strip().split("\n")) if os.path.exists(os.path.join(os.path.dirname(__file__),"results.txt")) else {}
res=lambda k: md("**Result: "+RES[k]) if k in RES else md("**Result: pending.**")
OUT=RES.get("OUTCOMES","")
md(f"""
# Reproducing Brennan et al. (2016) from OpenNeuro ds002322

**Paper.** Brennan JR, Stabler EP, Van Wagenen SE, Luh WM, Hale JT (2016). Abstract linguistic
structure correlates with temporal activity during naturalistic comprehension. *Brain and Language*
157, 81-94. [doi:10.1016/j.bandl.2016.04.008](https://doi.org/10.1016/j.bandl.2016.04.008). The claims
file was written from the accepted manuscript in PubMed Central (PMC4893969). The supplement was not
supplied, so Tables S1 to S8 were not available to the claims file or to this analysis.

**Dataset.** [ds002322](https://openneuro.org/datasets/ds002322/versions/1.0.4), snapshot 1.0.4,
doi:10.18112/openneuro.ds002322.v1.0.4. The paper names no deposit, so the most recent snapshot is
pinned. The file `CHANGES` says that 1.0.1 added the word annotations and 1.0.4 replaced the audio file;
the damaged file described below has the same checksum in all five snapshots.

**What it holds.** Raw fMRI of 26 participants, the authors' SPM8 preprocessed images for 23 of them, the
audio, and the authors' word by word values of all nine syntactic predictors, word frequency and
prosodic breaks. It does not hold the movement parameters, the sound power predictor, or the regions.

**Outside inputs.** The Harvard-Oxford probabilistic atlas the paper names (copy in
`miykael/atlasreader`, commit 093fe0f), and the MNI 152 brain mask shipped with nilearn.

**Choices.** The paper leaves many details open. The main reading takes, for each detail a criterion
lists, the first reading listed. It was fixed before any outcome was seen, together with sampling
the predictors at the start of each volume, a point the claims file does not list (Figure 2E says only
"sampled at 0.5 Hz"). Every other reading was run too and is shown. No random numbers are drawn, so no
seed is used.

| Claim | Status |
|---|---|
"""+"\n".join(f"| {i} | tested |" for i in C))
code("""
import os
os.environ["OPENBLAS_NUM_THREADS"] = "1"
import time
import warnings

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import ndimage, stats

import alice as A

warnings.filterwarnings("ignore", category=FutureWarning)
pd.set_option("display.width", 220, "display.max_columns", 50, "display.max_rows", 300)
started = time.time()
F = A.files()
people = A.table(F, "participants.tsv").set_index("participant_id")
annotations = A.table(F, "code/annotations.tsv")
subs = [str(s) for s in people.index]
have = [s for s in subs if A.pre_name(s) in F]
print(f"{A.DATASET} {A.TAG}: {len(F)} files, {len(subs)} participants, {len(have)} with preprocessed images")
print("\\nFiles read, with their checksums:")
for n in ["participants.tsv", "code/annotations.tsv"] + [n for n in F if n.startswith("stimuli/")] + \\
        [x for s in subs for x in (A.raw_name(F, s), A.pre_name(s)) if x in F]:
    print(" ", n, F[n]["id"])
""")
md("""
## Data check

First the participants, then each stream the analysis uses, then the clock.
""")
code("""
events = pd.concat([A.table(F, f"sub-{s}/sub-{s}_task-alice_events.tsv").assign(sub=s) for s in subs]).set_index("sub")
p = people.assign(onset=events.onset.values, preprocessed=[s in have for s in subs],
                  multi_echo=["echo-2" in A.raw_name(F, s) for s in subs])
print(p.to_string())
print("\\nDeposited:", p.sex.value_counts().to_dict(), "; paper, the 26 analysed: 15 women, 11 men")
print("Quiz score below 7, which the paper excludes:", p[p.quiz_score < 7][["sex", "quiz_score", "onset", "preprocessed"]].to_dict("index"))
print("With 7 or more:", p[p.quiz_score >= 7].sex.value_counts().to_dict())
print("Ages:", p.age.min(), "to", p.age.max(), "; paper 18 to 24")
""", "sanity", "finding-participants")
md("""
The 26 deposited participants are not the paper's 26. Participants 46 and 52 scored 6 and 5, below the
paper's cut of 7, have no stimulus onset, and have no preprocessed images. Without them 13 women and
11 men remain. The paper analysed 15 women and 11 men, so two women it analysed are not in the dataset.
""")
code("""
missing = [s for s in subs if s not in have]
for s in missing:
    print(f"sub-{s}: derivatives", [n.split("/")[-1] for n in F if n.startswith(f"derivatives/sub-{s}/")])
print("\\nKinds of file under derivatives/:", sorted({n.split("task-alice_")[-1].split("_", 1)[-1] if "bold" in n else
      n.split("_")[-1] for n in F if n.startswith("derivatives/")}))
print("Files naming movement, regressors or confounds:",
      [n for n in F if any(k in n.lower() for k in ("rp_", "motion", "movement", "confound", "regressor"))])
""", "finding-missing-derivatives")
md("""
sub-38 has the batch file of its preprocessing but no image, and sub-46 and sub-52 have neither. The
analysis therefore uses 23 participants. No movement parameters are deposited. They are estimated here
from the raw images.
""")
code("""
import gzip, io, zlib
import nibabel as nib

b = A.fetch(F[A.pre_name("53")]["url"])
import hashlib
print("MD5 equals the registered key:", hashlib.md5(b).hexdigest() in F[A.pre_name("53")]["id"])
try:
    gzip.decompress(b)
except Exception as e:
    print("gzip:", type(e).__name__, e)
raw = zlib.decompressobj(-15).decompress(b[10 + (b[10:].index(b"\\0") + 1 if b[3] & 8 else 0):])
print("bytes in the stream:", len(raw), "; expected from the header:", 352 + 2 * int(np.prod(A.SHAPE)) * A.NVOL)
fh = nib.FileHolder(fileobj=gzip.GzipFile(fileobj=io.BytesIO(b)))
d = np.asanyarray(nib.Nifti1Image.from_file_map({"header": fh, "image": fh}).dataobj)
r = lambda x, y: np.corrcoef(x.ravel()[::9].astype(float), y.ravel()[::9].astype(float))[0, 1]
print("nibabel opens it without an error. Correlation of each volume with volume 5:")
print({t: round(r(d[..., 5], d[..., t]), 3) for t in (9, 10, 11, 12, 13, 14, 15, 20, 100, 371)})
good, first = A.preprocessed(F, "53")
print("Counted from the end of the file, same correlations:",
      {t: round(r(d[..., 5], good[t - first]), 3) for t in (15, 16, 20, 100, 371)})
del raw, d, good
""", "finding-sub53-damaged")
md("""
The preprocessed image of sub-53 is damaged as deposited: it matches its registered checksum but fails
its own gzip check. A reader that stops at the expected length, as nibabel does here, raises no error
and returns volumes 11 onwards scrambled or displaced. Counted from the end of the file, volumes 15 to 371 are
intact, and the analysis uses those. Results without this participant are given as a variant.
""")
code("""
_, img = A.image(F, A.pre_name("18"))
inside = img[25:55, 30:65, 20:45].astype(np.float32).reshape(-1, img.shape[3])
g = inside.mean(0)
print("sub-18 preprocessed:", img.shape, "; README: first 10 volumes discarded, high-pass filtered at 1/128 Hz")
print("Mean of a central block, first 12 volumes, % of its later mean:", np.round(100 * g[:12] / g[20:].mean() - 100, 1))
y = inside[inside.std(1) > 0].T[10:]
y = y - y.mean(0)
print("Share of the variance slower than 1/128 Hz:", round(float(1 - (A.dct_filter(y) ** 2).sum() / (y ** 2).sum()), 3))
_, rawimg = A.image(F, A.raw_name(F, "18"))
rg = rawimg[20:45, 20:45, 10:25].astype(np.float32).mean((0, 1, 2))
print("Raw series:", rawimg.shape, "; correlation of volume to volume change with the preprocessed series, by offset:",
      {o: round(float(np.corrcoef(np.diff(rg[o:o + 372])[3:], np.diff(g)[3:])[0, 1]), 3) for o in (0, 1, 2)})
del img, rawimg, inside
""", "finding-volumes-not-discarded")
md("""
The README says the deposited preprocessed data are high-pass filtered and lack the first ten volumes.
They have all 372 volumes from the start of the scan, with the start-up transient of the first
volumes, and still hold slow drift. The analysis drops the first ten volumes and applies the filter.
Anyone who took the README at its word would place every event 20 s late.
""")
code("""
a = A.words(annotations)
raw = annotations
print(len(raw), "rows;", raw["Word Offset"].isna().sum(), "without a time:", sorted(set(raw[raw["Word Offset"].isna()].Words)))
two = raw["2-gram lexSurprisal"].astype(str).str.contains(",")
print("\\nTwo values in one cell:\\n", raw[two].iloc[:, [0, 7, 9]].to_string())
print("\\nOffset before onset:\\n", raw[raw["Word Offset"] < raw["Word Onset"]].iloc[:, :3].to_string())
z0 = pd.to_numeric(raw["2-gram lexSurprisal"], errors="coerce") == 0
print("\\nSurprisal exactly 0:", z0.sum(), raw[z0].Words.tolist())
print("Rows with LogFreq 0:", raw[raw.LogFreq == 0].Words.tolist())
print("Missing values:", raw.isna().sum()[lambda s: s > 0].to_dict())
print("Data dictionary for the columns:", [n for n in F if "annotations" in n and n.endswith("json")])
print("\\nWord offsets", a.off.min().round(2), "to", a.off.max().round(2), "s;",
      a[["freq", "breaks"] + A.SYN].describe().loc[["min", "max"]].round(2).to_string())
""", "finding-annotations", "sanity")
md("""
The columns hold what the paper describes, under names that can be matched one to one, but there is
no data dictionary and some rows are irregular. Words with no time are clitics ("'s", "'ll") whose
time is part of the word before. They are left out here, and a variant adds them to that word. The
three cells with two values are summed, missing values add nothing, and the one word
with its times swapped takes the later one.

Next, everything is taken from the images: movement from the raw series, then the localizer maps, the
region timecourses and the whole brain betas from the preprocessed series (`alice.subject`).
""")
code("""
power, rms = A.sound(F)
mask = A.brain_mask()
P, lab, XYZ = A.atlas()
R = A.extract(have, F=F, a=a, power=power, mask=mask, area=A.areas(P, lab, XYZ), XYZ=XYZ,
              centre=A.opercularis_centre(P, lab, XYZ))
print(pd.DataFrame([dict(sub=r["sub"], raw=r["raw_shape"], first_volume=r["first"], onset=r["onset"],
      mean_signal=round(r["grand_mean"]), ar1=round(r["rho"], 2), voxels_without_data=r["n_zero"],
      max_shift_mm=np.abs(r["move"][:, :3]).max().round(2), max_rotation_deg=np.degrees(np.abs(r["move"][:, 3:]).max()).round(2))
      for r in R]).to_string(index=False))
print(f"\\nBrain mask {mask.sum()} voxels of 2 mm; {len(power) * A.DT:.1f} s of audio; {time.time() - started:.0f} s so far")
""", "sanity")
code("""
# The movement estimate, on a volume moved by known amounts.
h, v = A.image(F, A.raw_name(F, "39"))
v0, af = v[..., 5].astype(float), h.get_best_affine()
true = np.array([[0] * 6, [.3, -.2, .5, .004, -.003, .002], [-1, .8, 1.5, .02, .01, -.015]])
ijk = np.stack(np.meshgrid(*map(np.arange, v0.shape), indexing="ij"), -1).reshape(-1, 3)
xyz = np.c_[ijk, np.ones(len(ijk))] @ af.T
moved = [ndimage.map_coordinates(v0, (np.linalg.inv(af) @ np.linalg.inv(A._rigid(p)) @ xyz.T)[:3], order=3,
                                 mode="nearest").reshape(v0.shape) for p in true]
print("true movement (mm, radians):\\n", true, "\\nestimated:\\n", A.realign(np.stack(moved, -1), af, h.get_zooms()).round(4))

# The clock: auditory cortex (Heschl's gyrus) against the other participants and against the sound.
T = np.array([r["auditory"][-357:] for r in R])
def others(lag):
    out = []
    for i in range(len(T)):
        m = np.delete(T, i, 0).mean(0)
        out.append(np.corrcoef(T[i][max(0, lag):357 + min(0, lag)], m[max(0, -lag):357 - max(0, lag)])[0, 1])
    return out
L = np.array([others(k) for k in range(-6, 7)])
print("\\nCorrelation with the mean of the other participants, by shift in volumes:",
      dict(zip(range(-6, 7), L.mean(1).round(3))))
print("Participants whose best shift is not 0:", {r["sub"]: (int(L[:, i].argmax()) - 6, L[6, i].round(2))
      for i, r in enumerate(R) if L[:, i].argmax() != 6})
print("Largest correlation between two participants:", (np.corrcoef(T) - np.eye(len(T))).max().round(2), "(a copy would give 1)")
s = np.zeros(A.NVOL * 200); n = min(len(s), len(rms)); s[:n] = rms[:n]
s1 = s.reshape(-1, 100).mean(1)                       # sound level in 1 s bins
lags = np.arange(-8, 17)
X = np.array([[s1[i - l] if 0 <= i - l < len(s1) else 0 for l in lags] for i in np.arange(15, 372) * 2])
X = A.dct_filter(X - X.mean(0)); X /= X.std()
D1 = np.diff(np.eye(len(lags)), axis=0)
w = np.linalg.solve(X.T @ X + 30 * np.eye(len(lags)) + 100 * D1.T @ D1, X.T @ A.dct_filter(T.mean(0)))
print("Response of the mean auditory timecourse to sound, by delay in s (x100):", dict(zip(lags.tolist(), (100 * w).round(1))))
""", "sanity")
md("""
The participants share one clock: the correlation with the others peaks at no shift, and falls to near
zero two volumes away. For the participants listed above their own best shift is elsewhere, so their
clock is not established one by one; most of them have a weak correlation at every shift. The auditory
response follows the sound by about 2 to 4 s, so the sound and the images are on the same clock. This is
earlier than the peak of the canonical HRF. Slices are acquired over 2 s without slice timing
correction, which accounts for 1 s of that; the variant that samples predictors at mid-volume bears on it.

## Behaviour
""")
md(claim("quiz-scores-above-chance"))
code("""
prob = stats.binom.sf(6, 12, 0.25)
for name, q in (("score 7 or more (the paper's exclusion applied)", people.quiz_score[people.quiz_score >= 7]),
                ("all 26 deposited", people.quiz_score)):
    print(f"{name}: n = {len(q)}, median {q.median()}, range {q.min()} to {q.max()}")
print(f"P(score >= 7) by guessing = {prob:.4f}; paper 0.014")
""", "claim:quiz-scores-above-chance")
res("quiz-scores-above-chance")
md("## Predictors\n\n"+claim("predictor-correlations"))
code("""
pairs = [("2gram.p", "3gram.p", .84), ("cfg.surp", "freq", -.54), ("cfg.surp", "2gram.p", .45),
         ("cfg.surp", "3gram.p", .45), ("cfg.td", "cfg.bu", .43), ("mg.bu", "mg.td", .90)]
def six(D):
    c = D.corr()
    return [c.loc[x, y] for x, y, _ in pairs]
main, before = A.predictors(a, power), A.predictors(a, power, orth=False)
table = pd.DataFrame({"paper": [v for *_, v in pairs], "(a) after orthogonalisation": six(main), "(b) before": six(before),
    "variant: frequency too": six(A.orth_controls(main)), "variant: mid-volume": six(A.predictors(a, power, shift=1.0)),
    "variant: clitics added": six(A.predictors(a, power, clitics="host")),
    "words, no convolution": [a[a.off.notna()][x].corr(a[a.off.notna()][y]) for x, y, _ in pairs]},
    index=[f"{x} ~ {y}" for x, y, _ in pairs])
print(table.round(3).to_string())
for c in table.columns[1:3]:
    print(c, "within 10% of the paper:", int(((table[c] - table.paper).abs() <= .1 * table.paper.abs()).sum()), "of 6")
""", "claim:predictor-correlations")
res("predictor-correlations")
md("## Regions of interest\n\n"+claim("table1-roi-timecourse-counts"))
code("""
paper_n = dict(LATL=23, RATL=22, LIFG=21, LPTL=24, LIPL=24, LPreM=24)
peaks = pd.concat([pd.DataFrame(r["peaks"]) for r in R])
rows = []
for roi in A.ROIS:
    ks = A.region_keys(roi)
    n = {str(k): len(A.select(R, roi, k)) for k in ks}
    m = A.main_key(roi)
    rows.append(dict(roi=roi, paper=paper_n[roi], main=n[str(m)],
        within=abs(n[str(m)] - paper_n[roi]) <= .1 * paper_n[roi],
        word_rate_alone=len(A.select(R, roi, dict(m, loc="alone"))),
        sound_not_convolved=len(A.select(R, roi, m, "raw")), fewest=min(n.values()), most=max(n.values()),
        variant_frequency_orthogonal=len(A.select(R, roi, dict(m, loc="orth"))),
        variant_mid_volume=len(A.select(R, roi, dict(m, loc="mid")))))
print(f"Participants with a region, of {len(R)}:")
print(pd.DataFrame(rows).to_string(index=False))
print("\\nEvery reading (covariates, then the anatomical rules; the choice among peaks cannot change a count):")
for roi in A.ROIS:
    print(roi, [(*[v for v in k.values() if v and v != "max"], len(A.select(R, roi, k))) for k in A.region_keys(roi) if k["pick"] == "max"])
best = {roi: max(A.region_keys(roi), key=lambda k: -abs(len(A.select(R, roi, k)) - paper_n[roi])) for roi in A.ROIS}
print("\\nBest reading for each region taken separately:", {r: len(A.select(R, r, k)) for r, k in best.items()})
print("\\nMain reading, centres (MNI) and t:")
for roi in A.ROIS:
    q = peaks[(peaks.roi == roi) & (peaks.loc[:, "loc"] == "full") & (peaks.pick == "max") & (peaks.n_peaks > 0)]
    for n, v in A.main_key(roi).items():
        if v and n not in ("loc", "pick"):
            q = q[q[n] == v]
    print(f"  {roi}: median ({q.x.median():.0f}, {q.y.median():.0f}, {q.z.median():.0f}), t {q.t.min():.1f} to {q.t.max():.1f}; missing", sorted(set(have) - set(q["sub"])))
""", "claim:table1-roi-timecourse-counts")
res("table1-roi-timecourse-counts")
md("""
### Models for all region claims

The next cells fit every model the region claims use. Each region has one mixed-effects model per
predictor (Figure 4) and the nested sequence (Table 1), under every reading: up to 32 definitions of a
region, times the scale of the BOLD signal, filtering of the predictors, convolution of the sound,
and correlation of the random effects. Order (a) compares each model with the one a letter before it,
(b) with the last that improved the fit.
""")
code("""
D = A.prediction_sets(R, a, power)
Draw = A.prediction_sets(R, a, power, convolve_sound=False)
M = A.variant(R, D)

# The model code against statsmodels, for LATL with cfg.surp.
import statsmodels.api as sm
names = A.CTRL + A.MOVE + ["cfg.surp"]
sel = A.select(R, "LATL", A.main_key("LATL"))
by = {r["sub"]: r for r in R}
ys = [by[s]["series"][c] for s, c in sel]
Xs = [np.where([n in A.MOVE for n in names], D[s][names] - D[s][names].mean(), A.z(D[s][names])) for s, _ in sel]
f = A.LMM(ys, Xs, names).fit(names)
XX = np.concatenate([np.c_[np.ones(len(x)), x] for x in Xs])
with warnings.catch_warnings():
    warnings.simplefilter("ignore")
    sm_fit = sm.MixedLM(np.concatenate(ys), XX, np.repeat(range(len(ys)), [len(y) for y in ys]), exog_re=XX[:, [0, 2]]).fit(reml=False)
print(f"log-likelihood, coefficient, SE: here {-f['dev'] / 2:.3f} {f['b']['cfg.surp']:.4f} {f['se']['cfg.surp']:.4f}; "
      f"statsmodels {sm_fit.llf:.3f} {sm_fit.params[11]:.4f} {sm_fit.bse[11]:.4f}")

G = A.grid(R, D, Draw)
O = A.grid_outcomes(G)
print(f"{len(G)} rows of tests, {(~G.ok).sum()} fits that did not converge; {len(O)} joint readings (two orders each)")
V = {"main": M,
     "mid-volume sampling": A.variant(R, A.prediction_sets(R, a, power, shift=1.0), "mid"),
     "frequency and breaks orthogonal": A.variant(R, A.prediction_sets(R, a, power, orth=True), "orth"),
     "sound as RMS": A.variant(R, A.prediction_sets(R, a, rms)),
     "clitics added": A.variant(R, A.prediction_sets(R, a, power, clitics="host")),
     "without sub-53": A.variant(R, D, drop=("53",)),
     "AR(1) residuals": A.variant(R, D, ar1=True)}

def show(title, roi_list, syn, single=False):
    print(title)
    for roi in roi_list:
        t = M[roi]
        print(f"  {roi} (n = {t.n.iloc[0]})")
        for s in syn:
            q = t.loc[s]
            g = G[(G.roi == roi) & (G.syn == s)]
            if single:
                print(f"    {s:9s} b {q.b1:+.3f} [{q.lo:+.3f}, {q.hi:+.3f}] {'*' if q.sig1 else ' '}   "
                      f"significant in {g.sig1.mean():4.0%} of readings, positive in {(g.b1 > 0).mean():4.0%}")
            else:
                print(f"    {s:9s} (a) chi2 {q.chi2:6.2f} p {q.p:.5f} b {q.b:+.3f} {'*' if q.p < A.ALPHA else ' '}   (b) chi2 {q.chi2_step:6.2f} "
                      f"p {q.p_step:.5f} b {q.b_step:+.3f} {'*' if q.p_step < A.ALPHA else ' '}   significant in "
                      f"{(g.p < A.ALPHA).mean():4.0%} / {(g.p_step < A.ALPHA).mean():4.0%} of readings")

def verdict(c):
    m = [A.judge(M)[c], A.judge(M, "p_step", "b_step")[c]]
    print(f"\\nMain reading: order (a) {m[0]}, order (b) {m[1]}")
    print("Over the joint readings:", {k: f"{v:.1%}" for k, v in O[c].value_counts(normalize=True).items()})
    print("Variants, orders (a), (b):")
    for k, t in V.items():
        if k != "main":
            print(f"  {k}: {A.judge(t)[c]}, {A.judge(t, 'p_step', 'b_step')[c]}")
""")
code("""
fig, axes = plt.subplots(1, 6, figsize=(13, 3.6), sharey=True)
for ax, roi in zip(axes, A.ROIS):
    t = M[roi]
    for i, s in enumerate(A.SYN):
        q = t.loc[s]
        c = "#257de0" if q.sig1 else "#8a8a8a"
        ax.plot([q.lo, q.hi], [i, i], color=c, lw=2)
        ax.plot(q.b1, i, "o", ms=8, color=c if q.p < A.ALPHA else "white", mec=c, mew=2)
    ax.axvline(0, color="#cccccc", lw=1, zorder=0)
    ax.set_title(f"{roi} (n = {t.n.iloc[0]})", fontsize=10, color="#191919")
    ax.spines[["top", "right", "left"]].set_visible(False)
    ax.tick_params(colors="#666666", labelsize=8, length=0)
axes[0].set_yticks(range(9), A.SYN)
axes[0].invert_yaxis()
fig.supxlabel("coefficient, image units per SD, with 95% interval (blue: excludes 0; filled: improves the nested model)", fontsize=9, color="#666666")
fig.tight_layout()
plt.show()
print("Plotted intervals span", {r: (round(M[r].lo.min(), 2), round(M[r].hi.max(), 2)) for r in A.ROIS})

# By participant: least squares fits, share of participants with a positive coefficient.
rows = {}
for roi in A.ROIS:
    sel = A.select(R, roi, A.main_key(roi))
    for s in A.SYN:
        b = []
        for sub, c in sel:
            X = np.c_[np.ones(len(D[sub])), D[sub][A.CTRL + A.MOVE + [s]]]
            b.append(np.linalg.lstsq(X, by[sub]["series"][c], rcond=None)[0][-1])
        rows.setdefault(s, {})[roi] = f"{int((np.array(b) > 0).sum())}/{len(b)}"
print("\\nParticipants with a positive coefficient, one predictor at a time:")
print(pd.DataFrame(rows).T.to_string())
""")
md("## One predictor at a time (Figure 4)")
FIG4=[("fig4-cfg-surprisal-all-rois","A.ROIS",'["cfg.surp"]'),("fig4-pos-ngrams-four-rois","A.ROIS",'["2gram.p", "3gram.p"]'),("fig4-cfg-node-counts-latl-lptl","A.ROIS",'["cfg.bu", "cfg.td"]'),("fig4-mg-node-counts-four-rois","A.ROIS",'["mg.bu", "mg.td"]')]
for i,r,s in FIG4:
    md(claim(i)); code(f'show("Main reading, 95% Wald interval", {r}, {s}, single=True)\nverdict("{i}")',"claim:"+i); res(i)
md("## Nested comparisons (Table 1)\n\nThe threshold is raw p < 0.0083 throughout (0.05 over six regions).")
T1=[("table1-latl-markov",'["LATL"]','["3gram.l", "2gram.p"]'),("table1-latl-cfg",'["LATL"]','["cfg.surp", "cfg.td"]'),("table1-latl-mg",'["LATL"]','["mg.td"]'),("table1-ratl-pos-bigram-cfg-surprisal",'["RATL"]','A.SYN'),("table1-lifg-markov",'["LIFG"]','A.SYN[:3]'),("table1-lifg-no-hierarchical",'["LIFG"]','A.SYN[4:]'),("table1-lptl-markov",'["LPTL"]','A.SYN[:3]'),("table1-lptl-cfg",'["LPTL"]','["cfg.surp", "cfg.td"]'),("table1-lptl-mg",'["LPTL"]','["mg.bu", "mg.td"]'),("table1-lipl-lprem-cfg-surprisal-only",'["LIPL", "LPreM"]','A.SYN'),("table1-mg-absent-outside-left-temporal",'["RATL", "LIFG", "LIPL", "LPreM"]','["mg.bu", "mg.td"]')]
for i,r,s in T1:
    md(claim(i)); x=""
    if i=="table1-latl-markov": x='''print("\\nReading (c), each added directly to the null model:")
for s in ("3gram.l", "2gram.p"):
    g = G[(G.roi == "LATL") & (G.syn == s)]
    print(f"  {s}: p {M['LATL'].p_null[s]:.4f}; below 0.0083 in {(g.p_null < A.ALPHA).mean():.0%} of readings")'''
    code(f'show("Main reading", {r}, {s})\nverdict("{i}")\n'+x,"claim:"+i); res(i)
md("""
## Whole brain

First-level betas come from the model of the criterion; the group test is a one-sample t-test over 23
participants with cluster inference by random field theory (`alice.Group`). The deposited batch files
write the normalised images at 2 mm (printed below), so of the criterion's two voxel sizes 2 mm is
the one the authors used; 3 mm is still shown.
""")
code("""
import scipy.io as sio
vox = {}
for s in have:
    m = sio.loadmat(io.BytesIO(A.fetch(F[f"derivatives/sub-{s}/sub-{s}_preprocess.mat"]["url"])), struct_as_record=False, squeeze_me=True)["matlabbatch"]
    v = tuple(int(q) for q in m[3].spm.spatial.normalise.write.roptions.vox), tuple(int(q) for q in m[4].spm.spatial.smooth.fwhm), len(m)
    vox[v] = vox.get(v, 0) + 1
print("Voxel size written (mm), smoothing (mm), batch steps -> participants:", vox)
LM = {v: A.label_masks(P, lab, XYZ, v) for v in (2, 3)}
readings = [("main: sound convolved, 2 mm", "full", 2, ()), ("sound not convolved, 2 mm", "nosconv", 2, ()),
            ("sound convolved, 3 mm", "full", 3, ()), ("sound not convolved, 3 mm", "nosconv", 3, ()),
            ("variant: mid-volume sampling, 2 mm", "mid", 2, ()),
            ("variant: frequency and breaks orthogonal, 2 mm", "orth", 2, ()),
            ("variant: without sub-53, 2 mm", "full", 2, ("53",))]
W = {}
for title, loc, v, drop in readings:
    maps = {n: A.group_maps(R, mask, loc, n, v, drop) for n in A.WHOLE}
    W[title] = (maps, *A.judge_maps(maps, LM[v]))
g0 = W[readings[0][0]][0]
print({n: dict(voxels=int(g.mask.sum()), fwhm_mm=(g.fwhm * 2).round(1).tolist(), t=(round(float(g.t[g.mask].min()), 2),
      round(float(g.t[g.mask].max()), 2))) for n, g in g0.items()})

def clusters(name, p=.001, kmin=50, signs=(1, -1), title=readings[0][0], top=8):
    v = 3 if "3 mm" in title else 2
    for s in signs:
        c = A.cluster_table(W[title][0][name], LM[v], p, kmin, s)
        print(f"  {name} {'+' if s > 0 else '-'} at voxel p < {p}, {kmin} voxels or more: {len(c)} clusters" + (f", largest {top} shown" if len(c) > top else ""))
        for q in c[:top]:
            print(f"    k {q['k']:5d}  corrected p {q['p_fwe']:.3g}  t {q['t']:.2f}  at {q['peak']}  mostly {lab[q['_main']] if q['_main'] >= 0 else 'no cortical label'}")

def by_reading(c):
    print("\\nUnder each reading and variant:")
    for title, (_, o, d) in W.items():
        for k in o:
            if k.split(" (")[0] == c:
                print(f"  {title}{k[len(c):]}: {o[k]}  {d.get(k, '')}")
""")
code("""
def mip(ax, g, side, u):
    half = (XYZ[..., 0] < 0) if side == "Left" else (XYZ[..., 0] > 0)
    ax.imshow(np.where((mask & half).any(0), 1, 0).T, origin="lower", cmap="Greys", vmin=0, vmax=9)
    m = np.where(half, g.t, 0).max(0)
    im = ax.imshow(np.ma.masked_less(m, u).T, origin="lower", cmap=plt.matplotlib.colors.LinearSegmentedColormap.from_list("b", ["#84b9f3", "#257de0", "#0e3d7e"]), vmin=u, vmax=7)
    ax.set_axis_off()
    return im
u = stats.t.isf(.001, len(R) - 1)
show_ = [("Word Rate, main", readings[0][0], "rate"), ("Word Rate, mid-volume", readings[4][0], "rate"),
         ("Word Rate, frequency orthogonal", readings[5][0], "rate"), ("2gram.p, main", readings[0][0], "2gram.p")]
fig, ax = plt.subplots(2, 4, figsize=(12, 5))
for j, (t, k, n) in enumerate(show_):
    for i, side in enumerate(("Left", "Right")):
        im = mip(ax[i, j], W[k][0][n], side, u)
    ax[0, j].set_title(t, fontsize=10, color="#191919")
for i, side in enumerate(("left", "right")):
    ax[i, 0].text(-2, 34, side, rotation=90, va="center", ha="right", fontsize=10, color="#666666")
fig.colorbar(im, ax=ax, shrink=.6, label="largest positive t across the hemisphere (voxel p < 0.001)")
plt.show()
print("Side views, front to the right. Largest t plotted:", {t: round(float(W[k][0][n].t.max()), 2) for t, k, n in show_}, "; scale from", round(u, 2), "to 7")
""")
WB=[("fig5-word-rate-localizer",'clusters("rate")\nprint("With frequency and breaks orthogonal to Word Rate as well:")\nclusters("rate", signs=(1,), title=readings[5][0])\nprint("Sampled at mid-volume:")\nclusters("rate", signs=(1,), title=readings[4][0])'),
("fig5-pos-bigram-posterior-temporal",'clusters("2gram.p")\nfor c in A.cluster_table(g0["2gram.p"], LM[2], .001, 50, 1, [("Left", "post_temporal"), ("Right", "post_temporal")]):\n    print("    k", c["k"], "corrected p %.3g" % c["p_fwe"], "voxels in posterior temporal: left", c["L_post_temporal"], "right", c["R_post_temporal"])'),
("fig5-pos-bigram-fusiform",'for title in (readings[0][0], readings[2][0], readings[6][0]):\n    print(title)\n    for c in A.cluster_table(W[title][0]["2gram.p"], LM[3 if "3 mm" in title else 2], .001, 1, 1, [("Left", "fusiform"), ("Right", "fusiform")]):\n        if c["L_fusiform"] + c["R_fusiform"]:\n            print("    k", c["k"], "corrected p %.3g" % c["p_fwe"], "at", c["peak"], "voxels in fusiform: left", c["L_fusiform"], "right", c["R_fusiform"])'),
("whole-brain-no-cfg-mg-effects",'clusters("cfg.surp")\nclusters("mg.td")'),
("fig5-cfg-surprisal-uncorrected-trends",'clusters("cfg.surp", p=.01, signs=(1,))\nclusters("cfg.surp", p=.01, signs=(-1,), top=4)'),
("whole-brain-mg-no-clusters-liberal",'clusters("mg.td", p=.01, signs=(1,), top=30)\nall_ = [c["k"] for c in A.cluster_table(g0["mg.td"], LM[2], .01, 1, 1)]\nprint("  sizes of all", len(all_), "clusters:", all_)'),
("whole-brain-frequency-lifg",'clusters("freq")')]
for i,c in WB:
    md(claim(i)); code(c+f'\nby_reading("{i}")',"claim:"+i); res(i)
md("## Summary\n\n"+(open(os.path.join(os.path.dirname(__file__),"summary.md")).read() if os.path.exists(os.path.join(os.path.dirname(__file__),"summary.md")) else "pending"))
code('print(f"Total time {(time.time() - started) / 60:.1f} min")')
E
cat > entries/brennan-2016/entry.yaml <<'E'
schema_version: 1
name: brennan-2016
type: reproduction
title: Syntactic structure and BOLD while listening to Alice in Wonderland (Brennan et al. 2016)
description: Tests the findings of Brennan, Stabler, Van Wagenen, Luh and Hale (2016) on OpenNeuro
  ds002322, fMRI of people listening to the first chapter of Alice in Wonderland. It builds the
  predictors from the authors' word by word values, defines regions with the Word Rate localizer, fits
  the mixed-effects models of Figure 4 and Table 1, and repeats the whole brain analysis of Figure 5.
  Every reading of the details the paper leaves open is run.
license: Apache-2.0
notebooks:
- path: reproduce_brennan_2016.ipynb
  title: Reproducing Brennan et al. (2016) from ds002322
  runtime_minutes: 9
helpers:
- alice.py
related:
- id: openneuro:ds002322/1.0.4
  relation: uses_data
- id: doi:10.1016/j.bandl.2016.04.008
  relation: reproduces
E
printf 'matplotlib\nnibabel\nnilearn\nnumpy\npandas\nscipy\nsoundfile\nstatsmodels\n' > entries/brennan-2016/requirements.in
echo x > entries/brennan-2016/README.md
. $TMPDIR/w/v/bin/activate; uv pip install -q pyyaml jsonschema nbformat; python $TMPDIR/w/build.py && deactivate
python -c "import yaml,jsonschema,nbformat" && PY=python || PY=$TMPDIR/w/v/bin/python; echo $PY
$PY tools/entry.py lock entries/brennan-2016 && time $PY tools/entry.py run entries/brennan-2016 2>&1 | tail -40; date -u
```

```
101
python
wrote brennan-2016/requirements.lock.txt (Python 3.13, with hashes)
Installed kernelspec registry-brennan-2016 in executed/brennan-2016/.venv/share/jupyter/kernels/registry-brennan-2016
pass  reproduce_brennan_2016.ipynb  (361 s)

real	6m6.158s
user	11m53.842s
sys	1m21.483s
Thu Dec 31 04:01:18 UTC 2026
```

**Agent**

Clean run passed in 6 minutes. Reading the outputs so I can write conclusions from the numbers.

**Agent calls Bash**

```bash
python - <<'E' > $TMPDIR/w/out.txt
import json
n=json.load(open("executed/brennan-2016/reproduce_brennan_2016.ipynb"))
for i,c in enumerate(n["cells"]):
    if c["cell_type"]!="code": continue
    print("#####",i,c["metadata"].get("tags"))
    for o in c["outputs"]:
        if "text" in o: print("".join(o["text"]) if i>1 else "")
        elif "data" in o and "image/png" in o["data"]:
            import base64,os; open(os.environ.get("TMPDIR","/tmp")+f"/w/fig{i}.png","wb").write(base64.b64decode(o["data"]["image/png"])); print("FIG",i)
E
wc $TMPDIR/w/out.txt; ls $TMPDIR/w/*.png; head -c 28000 $TMPDIR/w/out.txt
```

```
754  7223 53959 /tmp/claude-1001/w/out.txt
/tmp/claude-1001/w/fig27.png
/tmp/claude-1001/w/fig77.png
##### 1 None

##### 3 ['sanity', 'finding-participants']
                age sex  quiz_score  final_dB   onset  preprocessed  multi_echo
participant_id                                                                 
18               22   M          11       5.0  0.6570          True       False
22               22   M          11      13.0  0.4270          True       False
23               19   F          11       5.5  0.2820          True       False
24               21   F           7       8.0  0.8020          True       False
26               21   M           9       6.0  0.8370          True       False
28               18   M          10       7.0  0.6650          True       False
30               19   F          10       5.0  0.2910          True       False
31               20   F          10       6.0  0.2550          True       False
35               19   M          11       8.5  0.8020          True       False
36               21   M          11      10.0  0.3480          True       False
37               20   M          11      11.0  0.6610          True       False
38               19   F          10      11.0  0.0154         False       False
[... 385 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +28001 $TMPDIR/w/out.txt | head -c 29000
```

```
t_reproduced
  frequency and breaks orthogonal: not_reproduced, not_reproduced
  sound as RMS: partially_reproduced, partially_reproduced
  clitics added: partially_reproduced, partially_reproduced
  without sub-53: partially_reproduced, partially_reproduced
  AR(1) residuals: not_reproduced, not_reproduced

##### 58 ['claim:table1-lifg-no-hierarchical']
Main reading
  LIFG (n = 16)
    cfg.surp  (a) chi2   3.84 p 0.05014 b -0.418     (b) chi2   0.43 p 0.51313 b -0.122     significant in   3% /   0% of readings
    cfg.bu    (a) chi2  17.18 p 0.00003 b -0.694 *   (b) chi2  16.38 p 0.00005 b -0.666 *   significant in  59% /  38% of readings
    cfg.td    (a) chi2  13.66 p 0.00022 b +0.665 *   (b) chi2  10.30 p 0.00133 b +0.566 *   significant in  69% /  14% of readings
    mg.bu     (a) chi2   0.39 p 0.53296 b -0.110     (b) chi2   0.00 p 0.98014 b -0.004     significant in   3% /   2% of readings
    mg.td     (a) chi2   5.28 p 0.02162 b +0.920     (b) chi2   1.28 p 0.25838 b +0.192     significant in   8% /   6% of readings

Main reading: order (a) not_reproduced, order (b) not_reproduced
Over the joint readings: {'not_reproduced': '70.3%', 'reproduced': '29.7%'}
Variants, orders (a), (b):
  mid-volume sampling: not_reproduced, not_reproduced
[... 332 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +57001 $TMPDIR/w/out.txt
```

```
(Bash completed with no output)
```

**Agent**

The numbers hold together. Checking the two figures, and the question file format used since the paper-first change.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/fig27.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/fig77.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
grep -L "^dandiset\|^dataset" questions/*.yaml | head -4; f=$(grep -L "^dandiset\|^dataset" questions/*.yaml | grep yaml | tail -1); [ -n "$f" ] && head -12 $f; grep -n "questions" tools/entry.py tools/*.py | head; python - <<'E'
import json
s=json.load(open("schemas/attempt.schema.json"))["properties"]
print(json.dumps(s["findings"])[:3500]); print(json.dumps(s["inputs"]))
E
```

```
questions/aimon-2019.yaml
questions/amjad-2025.yaml
questions/asari-2009.yaml
questions/baden-2016.yaml
questions:
- claim: offline-bursts-above-shuffle
  question: The criterion compares the true burst frequency with surrogates whose mean population
    trace is "recomputed and z-scored as for the data". Does the paper say the surrogate trace is
    z-scored again before the z = 2 threshold is applied? The Extended Data Fig. 3l legend says only
    that the "mean population activity was re-computed each time" and that "The burst frequency was
    computed for each of these shuffles". A second reading the text allows is that each surrogate
    is thresholded at the level that defines a burst in the true trace (its mean plus 2 SD). Should
    the criterion list both readings, as reader step 3 asks for a detail that could change the
    outcome?
  passage: 'Extended Data Fig. 3l legend, "Neuron activities were circularly shuffled 1000 times
    relative to one another and the mean population activity was re-computed each time. This
tools/agent_run.py:205:               "questions": paper_records.questions_file(key).relative_to(ROOT).as_posix(),
tools/build_site.py:292:    """A kind of record (claims, questions) with the datasets each is about: a paper's own file,
tools/build_site.py:605:    (papers/manifest.yaml), each claims file's last check, and each attempt's open questions."""
tools/build_site.py:608:    checks, questions, items, paper_checks, paper_questions = {}, {}, {}, {}, {}
[... 8 more lines not kept]
```

**Agent**

Figures are fine apart from two overlapping titles. Writing the conclusions, summary, README, attempt record and reader questions now.

**Agent calls Bash**

```bash
cd $TMPDIR/w; python - <<'E'
s=open("cells.py").read()
s=s.replace('"Word Rate, frequency orthogonal", readings','"Word Rate, frequency\\northogonal", readings').replace('("Word Rate, mid-volume", readings','("Word Rate,\\nmid-volume", readings')
s=s.replace('{t: round(float(W[k][0][n].t.max()), 2) for t, k, n in show_}','{t.replace("\\\\n", " "): round(float(W[k][0][n].t.max()), 2) for t, k, n in show_}')
s=s.replace('pd.set_option("display.width"','np.set_printoptions(legacy="1.25")\npd.set_option("display.width"')
s=s.replace('del raw, d, good\n','''import json
q = 'query { snapshot(datasetId: "ds002322", tag: "%s") { files(recursive: true) { filename id } } }'
for tag in ("1.0.0", "1.0.1", "1.0.2", "1.0.3", "1.0.4"):
    got = json.loads(A.fetch("https://openneuro.org/crn/graphql", json.dumps({"query": q % tag}).encode(),
                             {"content-type": "application/json"}))["data"]["snapshot"]["files"]
    print("snapshot", tag, [x["id"] for x in got if x["filename"] == A.pre_name("53")])
del raw, d, good
''')
s=s.replace('''print(f"\\nBrain mask''','''shift = {r["sub"]: float(np.abs(r["move"][:, :3]).max().round(2)) for r in R}
print("\\\\nParticipants who move more than 1 mm from the first volume by this estimate:", sum(v > 1 for v in shift.values()), "of", len(shift))
print(f"\\nBrain mask''') if False else s.replace('print(f"\\\\nBrain mask','shift = [np.abs(r["move"][:, :3]).max() for r in R]\nprint("\\\\nMore than 1 mm from the first volume, by this estimate:", sum(v > 1 for v in shift), "of", len(shift), "participants")\nprint(f"\\\\nBrain mask')
s=s.replace('which accounts for 1 s of that; the variant that samples predictors at mid-volume bears on it.','which accounts for 1 s of that; the variant that samples predictors at mid-volume bears on it.\n\nThe paper excluded one participant for moving more than 1 mm. By the estimate here more than half of\nthe participants kept move more than that from the first volume, so the paper must have measured\nmovement in another way. No participant is excluded for movement here.')
open("cells.py","w").write(s)
E
cat > results.txt <<'E'
quiz-scores-above-chance	Reproduced.** With the paper's own cut of 7 applied, 24 participants have a median of 10 and a range of 7 to 12, and P(7 or more by guessing) is 0.0143, all as the paper reports. This is 24 participants, where the paper has 26. The lower end follows partly from the cut. Among all 26 deposited participants two score below 7 (range 5 to 12).
predictor-correlations	Partially reproduced.** After orthogonalisation four of six correlations are within 10% of the paper: 0.845 against 0.84, 0.425 against 0.45, 0.420 against 0.43 and 0.904 against 0.90. cfg.surp with 3gram.p is 0.384 against about 0.45. cfg.surp with word frequency is -0.082 against -0.54. Before orthogonalisation one of six is within tolerance. The paper's -0.54 is close to what appears when word frequency is also made orthogonal to Word Rate (-0.517), which the text does not say was done.
table1-roi-timecourse-counts	Partially reproduced.** In the main reading LATL (21 against 23) and RATL (21 against 22) are within 10%, and LIFG (16 against 21), LPTL (16 against 24), LIPL (15 against 24) and LPreM (11 against 24) are below. There are 23 participants here and 26 in the paper. No reading of LIFG, LPTL, LIPL or LPreM comes within 10%; the most found are 16, 21, 20 and 16. The authors picked peaks by eye, and their coordinates (Table S1) were not available.
fig4-cfg-surprisal-all-rois	Partially reproduced.** In the main reading CFG surprisal has an interval that excludes zero in four of six regions, LATL, RATL, LPTL and LPreM, but the coefficient is negative in RATL and LPreM. It is not significant in LIFG or LIPL. No joint reading gives all six regions, and 97.7% give some.
fig4-pos-ngrams-four-rois	Partially reproduced.** Of the eight tests two are significant in the main reading, 2gram.p and 3gram.p in LPTL, both positive. No joint reading gives all eight. In LPreM, where the paper mentions no effect, both are significant and negative.
fig4-cfg-node-counts-latl-lptl	Partially reproduced.** In the main reading cfg.td is significant in LATL (+0.411). Neither count is significant in LPTL, and cfg.bu is significant and negative in LIFG and LIPL, where the paper finds nothing. No joint reading reproduces the claim, and 91.8% give it in part.
fig4-mg-node-counts-four-rois	Partially reproduced.** In the main reading both MG node counts are significant and positive in LATL, and neither is in RATL, LIFG or LPTL. No joint reading gives all four regions. Two variants outside the criterion's readings do: frequency and breaks made orthogonal to Word Rate, and clitics added to the word before.
table1-latl-markov	Not reproduced.** In the main reading neither 3gram.l (p = 0.068 in order (a), 0.123 in (b)) nor 2gram.p (0.205 and 0.155) reaches 0.0083, and added directly to the null model neither does (0.123 and 0.155). The readings disagree: 52.9% give neither, 32.4% one and 14.6% both. With frequency and breaks orthogonal to Word Rate both are significant.
table1-latl-cfg	Partially reproduced.** In order (a), adding cfg.td improves the fit in LATL (chi-square 11.84, p = 0.0006) and adding cfg.surp does not (2.49, p = 0.115). In order (b) neither passes 0.0083 (p = 0.0110 and 0.0114). Over the joint readings 53.8% give one, 39.5% neither and 6.7% both.
table1-latl-mg	Reproduced, but fragile.** In the main reading adding mg.td improves the fit in LATL in both orders (chi-square 7.64, p = 0.0057, and 15.65, p = 0.00008), with positive coefficients. Only 4.1% of the joint readings give this result. It depends on taking the highest peak, the main anatomical rules and the BOLD signal in image units, so it is weak support for the claim.
table1-ratl-pos-bigram-cfg-surprisal	Not reproduced.** In the main reading no predictor passes 0.0083 in RATL. The nearest is cfg.surp (p = 0.016 in order (a)), with a negative coefficient. Over the joint readings 49.2% give part of the claim and none gives all of it.
table1-lifg-markov	Partially reproduced.** In order (a) one of three additions passes in LIFG, 3gram.l (chi-square 8.15, p = 0.0043), with a negative coefficient. In order (b) it just misses (p = 0.0085). 2gram.l (p = 0.090) and 2gram.p (p = 0.343) do not pass. No joint reading gives all three.
table1-lifg-no-hierarchical	Not reproduced.** In LIFG adding cfg.bu (chi-square 17.18, p = 0.00003, negative) and cfg.td (13.66, p = 0.0002, positive) both improve the fit in the main reading, and also in order (b). The two MG counts and cfg.surp do not pass (cfg.surp p = 0.050, mg.td p = 0.022). 29.7% of the joint readings find no such effect, as the paper does.
table1-lptl-markov	Partially reproduced.** In the main reading 2gram.l (chi-square 13.24, p = 0.0003) and 3gram.l (7.63, p = 0.0058, negative) improve the fit in LPTL. 2gram.p (6.64, p = 0.00997) would pass without the correction but not with it. 84.4% of the joint readings give part of the claim and 4.7% all of it.
table1-lptl-cfg	Not reproduced.** In the main reading neither cfg.surp (p = 0.226) nor cfg.td (p = 0.026) passes 0.0083 in LPTL in order (a), and neither does in order (b). About half of the joint readings (50.8%) give one of the two, nearly always cfg.td; none gives both.
table1-lptl-mg	Not reproduced.** In LPTL adding mg.bu (p = 0.492) or mg.td (p = 0.750) does not improve the fit in the main reading. The coefficients are positive. No joint reading and no variant finds either effect.
table1-lipl-lprem-cfg-surprisal-only	Not reproduced.** In the main reading adding cfg.surp improves the fit in neither LIPL (p = 0.215) nor LPreM (p = 0.355), and cfg.bu does in LIPL (chi-square 22.68), with a negative coefficient. 78.9% of the joint readings agree, 19.5% give part of the claim and 1.6% all of it.
table1-mg-absent-outside-left-temporal	Reproduced.** In the main reading neither MG count improves the fit in RATL, LIFG, LIPL or LPreM. The smallest p-values are 0.022 (mg.td in LIFG) and 0.024 (mg.td in LPreM), against 0.0083. 62.7% of the joint readings agree. An absence is easier to find with the few timecourses available here (11 to 21).
fig5-word-rate-localizer	Not reproduced, resting on assumptions.** With the criterion's model, two positive clusters pass the voxel threshold, one in the left temporal lobe (63 voxels) and one in the left frontal lobe (56), and neither survives cluster correction (p = 0.108 and 0.163). The outcome turns on two details. When the predictors are sampled at the middle of each volume, or when word frequency and breaks are also made orthogonal to Word Rate, large left temporal and left frontal clusters survive and none on the right, as in the paper's Figure 5.
fig5-pos-bigram-posterior-temporal	Reproduced.** Part-of-speech bigram surprisal has positive clusters in the posterior superior and middle temporal gyri on the left (747 voxels, corrected p = 4.7e-13) and on the right (232 voxels, p = 1.7e-05). Every reading and variant gives the same outcome.
fig5-pos-bigram-fusiform	Reproduced.** Positive clusters reach into the fusiform gyrus on the right (93 of 359 voxels, corrected p = 1.2e-07) and on the left (63 of 90 voxels, p = 0.017), in its occipital part. The left cluster is the weaker: with images at 3 mm it has 30 voxels, below the limit of 50, and without sub-53 its corrected p is 0.066.
whole-brain-no-cfg-mg-effects	Not reproduced.** At the threshold of the paper cfg.surp has one significant cluster, negative, in the right temporal lobe (148 voxels, corrected p = 0.0012), and mg.td has a positive one in LIFG (97 voxels, p = 0.0068) and a negative one in the right angular gyrus (71 voxels, p = 0.035). At 3 mm, where 50 voxels are a volume 3.4 times larger, there are none.
fig5-cfg-surprisal-uncorrected-trends	Not reproduced.** At voxel p < 0.01 cfg.surp has two positive clusters of 50 voxels or more. One (218 voxels, corrected p = 0.168) lies beside the right central sulcus but does not cover both the precentral and the postcentral gyrus; its peak is in the postcentral gyrus. The other is mostly in the right insula. No cluster of that size is in the left anterior temporal lobe; without a size limit the largest there has 13 voxels. Sampled at mid-volume there is one of 97 voxels.
whole-brain-mg-no-clusters-liberal	Not reproduced.** At voxel p < 0.01 mg.td has 18 positive clusters of 50 voxels or more, the largest 461 voxels, and four have a corrected p below 0.05. Every reading and variant finds some.
whole-brain-frequency-lifg	Reproduced.** Word frequency has a significant cluster in the pars triangularis of LIFG (100 voxels, corrected p = 0.0145). The effect is negative: rarer words go with a stronger signal. With images at 3 mm, or without sub-53, no cluster survives.
E
cat > outcomes.py <<'E'
O={ "quiz-scores-above-chance":"reproduced","table1-roi-timecourse-counts":"partially_reproduced","predictor-correlations":"partially_reproduced",
"fig4-cfg-surprisal-all-rois":"partially_reproduced","fig4-pos-ngrams-four-rois":"partially_reproduced","fig4-cfg-node-counts-latl-lptl":"partially_reproduced","fig4-mg-node-counts-four-rois":"partially_reproduced",
"table1-latl-markov":"not_reproduced","table1-latl-cfg":"partially_reproduced","table1-latl-mg":"reproduced","table1-ratl-pos-bigram-cfg-surprisal":"not_reproduced","table1-lifg-markov":"partially_reproduced","table1-lifg-no-hierarchical":"not_reproduced","table1-lptl-markov":"partially_reproduced","table1-lptl-cfg":"not_reproduced","table1-lptl-mg":"not_reproduced","table1-lipl-lprem-cfg-surprisal-only":"not_reproduced","table1-mg-absent-outside-left-temporal":"reproduced",
"fig5-word-rate-localizer":"not_reproduced","fig5-pos-bigram-posterior-temporal":"reproduced","fig5-pos-bigram-fusiform":"reproduced","whole-brain-no-cfg-mg-effects":"not_reproduced","fig5-cfg-surprisal-uncorrected-trends":"not_reproduced","whole-brain-mg-no-clusters-liberal":"not_reproduced","whole-brain-frequency-lifg":"reproduced"}
NOASSUME={"quiz-scores-above-chance","predictor-correlations","table1-lptl-mg","fig5-pos-bigram-posterior-temporal","fig5-pos-bigram-fusiform","whole-brain-no-cfg-mg-effects","whole-brain-frequency-lifg"}
E
python - <<'E'
from outcomes import *
r=lambda o:o.replace("_"," ").capitalize()
t="| Claim | Outcome | Rests on an assumption |\n|---|---|---|\n"+"\n".join(f"| {k} | {r(v)} | {'no' if k in NOASSUME else 'yes'} |" for k,v in O.items())
S="A failure to reproduce here may be a failure of this attempt, not of the paper: see the\nreasoning and the differences from the paper's method."
body=f"""{t}

{S}

**How firm the region outcomes are.** They depend heavily on how regions are chosen and models are set
up, which the paper leaves open and partly did by eye. Each region claim's section gives the share of
2048 joint readings with each outcome. The steadiest are that adding MG node counts does not
improve the fit in LPTL (all readings) and that each Figure 4 claim holds in part (92% to 98%). The one
region result that supports the paper's main conclusion, the MG effect in LATL, holds in 4% of readings.

**Differences from the paper's method.**

- 23 participants, where the paper has 26. Two of the paper's participants are not deposited, and one
  (sub-38) has no preprocessed image. sub-53 is used from volume 15, recovered from a damaged file.
- Movement parameters are estimated here from the raw images; the authors' are not deposited.
- Regions are picked by rule, where the authors chose among peaks by eye. Their coordinates (Table S1)
  were not available.
- Sound power is computed here from the audio as mean squared amplitude.
- One AR(1) coefficient per participant stands in for SPM8's pooled estimate, and the cluster
  inference is a reimplementation of SPM8's formulas.
- Predictors are sampled at the start of each volume. The paper does not say where in the volume it
  sampled. Sampling at mid-volume changes the outcome of the Word Rate map to reproduced.

**What was found about the dataset.** The preprocessed image of sub-53 is damaged and opens without an
error. Preprocessed images are missing for three participants. Two participants fall below the paper's
quiz cut, and two women the paper analysed are absent. The README says the preprocessed images are filtered
and lack the first ten volumes, and they are not and do not. Movement parameters are not deposited, and
the word annotations have no data dictionary and some irregular rows.

**A point about the paper.** Its correlation of -0.54 between CFG surprisal and word frequency appears
here only when frequency is made orthogonal to Word Rate (-0.52, against -0.08). The text describes this
for the syntactic predictors. If it was also done for frequency and breaks, Word Rate in the localizer
measures something else, and the paper's Word Rate map is reproduced.
"""
open("summary.md","w").write(body.replace("**How firm the region outcomes are.**","How firm the region outcomes are.").replace("**Differences from the paper's method.**","Differences from the paper's method:").replace("**What was found about the dataset.**","What was found about the dataset.").replace("**A point about the paper.**","A point about the paper."))
readme=f"""# Brennan et al. (2016) from OpenNeuro ds002322

Tests the findings of [Brennan et al. (2016)](https://doi.org/10.1016/j.bandl.2016.04.008) on
[ds002322](https://openneuro.org/datasets/ds002322/versions/1.0.4), snapshot 1.0.4: fMRI of people
listening to the first chapter of *Alice in Wonderland*, with the authors' word by word values of the
syntactic predictors. 23 participants can be used.

{t}

{S}

The region outcomes depend heavily on details the paper leaves open. The notebook runs every reading and
gives the share that supports each outcome. The attempt record, with the reasons and the differences
from the paper's method, is [`attempts/brennan-2016-01.yaml`](../../attempts/brennan-2016-01.yaml).

Checks made: participants, scores and sex against the paper; file integrity; the volumes in the
preprocessed images against the raw ones; the word annotations; the movement estimate on a volume moved by
known amounts; the shared clock, from auditory cortex; the mixed-model code against statsmodels.

- `reproduce_brennan_2016.ipynb`: the analysis. It takes about six minutes, half of it reading images.
- `alice.py`: loading the images and annotations, the predictors, movement, regions, mixed models and
  cluster inference. Other notebooks on this dataset can import it.
"""
import os
open("entries/brennan-2016/README.md","w").write(readme)
E
cd - >/dev/null; sed -i 's/runtime_minutes: 9/runtime_minutes: 6/' entries/brennan-2016/entry.yaml
$TMPDIR/w/v/bin/python $TMPDIR/w/build.py && grep -c "pending" entries/brennan-2016/reproduce_brennan_2016.ipynb; grep -n -i "rather\|—" entries/brennan-2016/* | grep -v lock | head; date -u
```

```
101
0
grep: entries/brennan-2016/__pycache__: Is a directory
Thu Dec 31 04:02:30 UTC 2026
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; python - <<'E'
s=open("cells.py").read()
s=s.replace("""    code(f'show("Main reading", {r}, {s})\\nverdict("{i}")\\n'+x""","""    if i=="table1-latl-mg": x='''q = O[O["table1-latl-mg"] == "reproduced"]
print("\\\\nSettings of the", len(q), "joint readings that reproduce it:")
for d in ("order", "loc", "pick", "rule50", "pole", "heschl", "bold", "hp", "sound", "corr"):
    print(f"  {d}:", q[d].value_counts().to_dict())'''
    code(f'show("Main reading", {r}, {s})\\nverdict("{i}")\\n'+x""")
open("cells.py","w").write(s)
r=open("results.txt").read()
r=r.replace("One (218 voxels, corrected p = 0.168) lies beside the right central sulcus but does not cover both the precentral and the postcentral gyrus; its peak is in the postcentral gyrus.","One (218 voxels, corrected p = 0.168) is mostly in the right postcentral gyrus and does not reach the precentral gyrus, so it does not span the central sulcus.")
open("results.txt","w").write(r)
E
cat > mg.py <<'E'
import sys; sys.path.insert(0,"entries/brennan-2016"); import pandas as pd, alice as A
O=A.grid_outcomes(pd.read_pickle(sys.argv[1])); q=O[O["table1-latl-mg"]=="reproduced"]
for d in ("order","loc","pick","rule50","pole","heschl","bold","hp","sound","corr"): print(d,q[d].value_counts().to_dict())
E
cd - >/dev/null; $TMPDIR/w/v/bin/python $TMPDIR/w/mg.py $TMPDIR/w/grid2.pkl
```

```
order {'b': 80, 'a': 4}
loc {'alone': 44, 'full': 40}
pick {'max': 60, 'pref': 24}
rule50 {'sum': 72, 'one': 12}
pole {'pole': 68, 'nopole': 16}
heschl {'edge': 48, 'centre': 36}
bold {'raw': 60, 'z': 24}
hp {False: 64, True: 20}
sound {'conv': 64, 'raw': 20}
corr {True: 42, False: 42}
```

**Agent**

My draft sentence about which settings drive the LATL MG result was wrong. I'm correcting it from this output, then writing the record and running the full check.

**Agent calls Bash**

```bash
cd $TMPDIR/w; python - <<'E'
r=open("results.txt").read()
a="It depends on taking the highest peak, the main anatomical rules and the BOLD signal in image units, so it is weak support for the claim."
assert a in r
r=r.replace(a,"Of those 84 readings 80 take order (b), and most take the summed 50% rule with the temporal pole, sound convolved, and predictors not filtered. This is weak support for the claim.")
open("results.txt","w").write(r)
E
cat > rec.py <<'E'
import yaml,sys,os
W=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,W)
from outcomes import *
R=dict(l.split("\t",1) for l in open(W+"/results.txt").read().strip().split("\n"))
NB="reproduce_brennan_2016.ipynb"
clean=lambda s:s.split("**",1)[1].strip()
exp={"quiz-scores-above-chance":[10,7,12,0.0143],"predictor-correlations":[.845,-.082,.425,.384,.420,.904],"table1-roi-timecourse-counts":[21,21,16,16,15,11]}
N23="23 participants, where the paper has 26 (two are not deposited, sub-38 has no preprocessed image); sub-53 is used from volume 15 of a damaged file."
MOV="The six movement parameters are estimated here from the raw images with the settings in the deposited SPM batch files, as the authors' are not deposited."
PH="Assumption. Predictors are sampled at the start of each volume. Figure 2, legend, says only 'sampled at 0.5 Hz to match the sampling rate of the collected data'. Mid-volume sampling, SPM's default, is shown as a variant. The start was chosen before any outcome was seen."
SND="Sound power is the mean squared amplitude of the deposited audio in 10 ms bins (Methods 2.5 names 'sound power' and no more); its root is shown as a variant."
MAIN="Assumption. For each detail the criteria list as open, the outcome is that of the first reading listed (localizer with all non-syntactic predictors, highest peak, summed 50% rule, temporal pole included, centre of Heschl's gyrus, whole middle frontal gyrus, BOLD as extracted, predictors not filtered, sound convolved, correlated random effects). These follow the paper's wording most closely (Methods 2.4.2, 2.4.3 and 2.5). All readings are run and disagree."
ORD="Assumption. Where the two orders of comparison disagree, order (a) is adopted, each model against the one a letter before, as Table 1 says 'add' and Methods 2.6 residualises against all lower-level predictors."
AR="One AR(1) coefficient per participant, pooled over voxels, stands in for SPM8's pooled estimate, and the random field theory p-values come from a reimplementation of SPM8's formulas."
VOX="The voxel size is 2 mm, reading (a), as the deposited SPM batch files write the images at 2 mm; 3 mm is shown by resampling the betas."
Q="Question for the paper's authors. "
extra={
"predictor-correlations":Q+"Was word frequency made orthogonal to Word Rate, as r = -0.54 suggests? Methods 2.4.2 says so for 'all syntactic predictors'. A reader is asked about the criterion's sentence that only these were.",
"table1-roi-timecourse-counts":Q+"Which covariates did the single participant localizer have, and what were the centres in Table S1? With Word Rate alone the counts are 22, 22, 12, 21, 20 and 16. With frequency and breaks orthogonal to Word Rate they are 21, 17, 12, 19, 19 and 20 (reader asked).",
"fig5-word-rate-localizer":Q+"Where in the volume were predictors sampled, and were frequency and breaks orthogonal to Word Rate? With sound not convolved the temporal cluster alone survives (130 voxels), which would be partially reproduced; at 3 mm none does. Mid-volume sampling gives left clusters of 491 and 106 voxels, and orthogonal frequency and breaks five left clusters of 100 to 936 voxels, both of which would be reproduced. A reader is asked about the second.",
"fig5-cfg-surprisal-uncorrected-trends":"The outcome is at reading (a), 50 voxels. With no size limit a left anterior temporal cluster of 13 voxels makes it partially reproduced. "+Q+"What cluster size was shown at p < 0.01, and where in the volume were predictors sampled?",
"whole-brain-no-cfg-mg-effects":"Both signs are tested, as the paper says 'any statistically reliable correlations'. Positive effects alone still give the mg.td cluster in LIFG.",
}
roi_q=Q+"What were the region centres (Table S1), the scale of the BOLD timecourses, and the filtering of the predictors? The passages are Methods 2.4.2, 2.4.3 and 2.5; the shares above show how the readings differ."
out=[]
for k,o in O.items():
    d=dict(claim=k,outcome=o,notebook=NB,output="claim:"+k)
    if k in exp: d["measured"]=exp[k]
    n=clean(R[k]); 
    if k in extra: n+=" "+extra[k]
    elif k.startswith(("fig4","table1")) and k!="table1-lptl-mg": n+=" "+roi_q
    d["notes"]=n; dv=[]
    if k=="quiz-scores-above-chance":
        dv=["24 participants. The 26 deposited are not the 26 the paper analysed; the paper's exclusion of scores below 7 (Results 3.1) is applied to them."]
    elif k=="predictor-correlations":
        dv=["Predictors are built from the authors' deposited word values. 31 clitics without a time are left out, three cells with two values are summed, and missing values add nothing.",PH.replace("Assumption. ","")+" It changes no correlation by more than 0.003."]
    elif k.startswith(("fig4","table1")):
        dv=[N23,MOV,SND,MAIN,PH]
        if k=="table1-lptl-mg": dv=[N23,MOV,SND,MAIN.replace("Assumption. ","").replace("and disagree","and agree"),PH.replace("Assumption. ","")]
        if k in ("table1-latl-cfg","table1-lifg-markov"): dv.append(ORD)
        if k=="table1-roi-timecourse-counts": dv=[N23,MOV,SND,MAIN,PH,"The atlas is the Harvard-Oxford probabilistic atlas in atlasreader, sampled at the image voxels."]
        else: dv.append("Peaks are picked by rule, where the authors chose among them by eye (Methods 2.4.3).")
    else:
        dv=[N23,MOV,SND,VOX,AR,PH if k in("fig5-word-rate-localizer","fig5-cfg-surprisal-uncorrected-trends") else PH.replace("Assumption. ","")]
        if k=="fig5-word-rate-localizer": dv.append("Assumption. Sound power is convolved with the HRF, reading (a), as all other predictors are.")
        if k=="fig5-cfg-surprisal-uncorrected-trends": dv.append("Assumption. The smallest cluster shown is 50 voxels, the paper's only stated extent (Methods 2.6).")
        if k=="whole-brain-mg-no-clusters-liberal": dv.append("Assumption. A coherent cluster is one of at least 50 voxels, as the criterion says.")
    d["deviations"]=dv
    if k not in NOASSUME: d["assumed"]=True
    out.append(d)
V5=["1.0.0","1.0.1","1.0.2","1.0.3","1.0.4"]
F=[dict(kind="format_error",severity="critical",versions=V5,notebook=NB,output="finding-sub53-damaged",statement="The preprocessed image of sub-53 (derivatives/sub-53/sub-53_task-alice_bold_preprocessed.nii.gz) is damaged as deposited. It matches its registered MD5 but fails its own gzip check and decompresses to 600 bytes too many. Nibabel opens it without an error and returns volumes 11 to 14 scrambled and volumes 15 to 371 displaced (correlation with volume 5 is 0.46, where it should be above 0.99). Counted from the end of the file, volumes 15 to 371 are intact."),
dict(kind="metadata_error",severity="major",notebook=NB,output="finding-volumes-not-discarded",statement="The README says the preprocessed images are high-pass filtered at 1/128 Hz and lack the first 10 volumes. They have all 372 volumes from the start of the scan, including the start-up transient (the first volume of sub-18 is 39% above the mean), and keep slow drift (36% of the variance of a central block in sub-18). Taking the README at its word places every event 20 s late."),
dict(kind="data_missing",severity="major",notebook=NB,output="finding-missing-derivatives",statement="Three of 26 participants have no preprocessed image. sub-38 has the SPM batch file of its preprocessing but not the image; sub-46 and sub-52 have neither."),
dict(kind="selection_undocumented",about="data",severity="major",notebook=NB,output="finding-participants",statement="The 26 participants are not the 26 of the paper, though the README says the exclusions were applied. sub-46 and sub-52 scored 6 and 5 of 12, below the cut of 7, and their stimulus onset is n/a. The other 24 are 13 women and 11 men, where the paper analysed 15 and 11, so two women it analysed are missing. sub-53 is 26 years old, outside the stated 18 to 24."),
dict(kind="data_missing",severity="minor",notebook=NB,output="finding-missing-derivatives",statement="The six movement parameters that every model of the paper uses are not deposited, nor are the sound power predictor and the region centres. Movement can be estimated again from the raw images, and sound power from the audio."),
dict(kind="metadata_insufficient",severity="minor",notebook=NB,output="finding-annotations",statement="code/annotations.tsv has no data dictionary, and some rows are irregular. 31 clitics have no time; three cells of each n-gram column hold two values ('onto', 'Alice's', 'me'); 'suddenly' ends before it starts (53.18 to 52.40 s); 15 words have a surprisal of exactly 0 (such as 'hole' after 'rabbit'); 'true' is stored as TRUE with a log frequency of 0; and up to 38 values are missing in a column."),
dict(kind="paper_inconsistency",statement="Methods 2.4.2 says the syntactic predictors were made orthogonal to Word Rate, and does not say so of word frequency. The reported correlation of cfg.surp with word frequency (-0.54) appears with the authors' values only when frequency is made orthogonal too (-0.52, against -0.08). To the authors, was this done for word frequency and prosodic breaks? It changes what Word Rate measures in the localizer and the whole brain model."),
dict(kind="methods_unavailable",statement="To the authors, where in each volume were the predictors sampled? Figure 2 says only 'sampled at 0.5 Hz'. Sampled at the start of the volume the Word Rate map has no significant positive cluster; at the middle it has left temporal and left frontal ones, as in Figure 5."),
dict(kind="methods_unavailable",statement="To the authors, how were the regions chosen and the regression models set up? Open are the covariates of the single participant localizer, the choice among peaks (made by eye), how the 50% rule applies over several gyri, whether the temporal pole counts, the scale of the BOLD timecourses, whether predictors were filtered, whether sound power was convolved, and which model each comparison in Table 1 is made against. Over the 2048 joint readings here, 14 of the 15 claims on region models have more than one outcome. Table S1 was not supplied and would settle the regions."),
dict(kind="methods_unavailable",statement="To the authors, how was head movement measured for the exclusion at 'an absolute threshold of 1 mm' (Methods 2.4.1), which excluded one participant? By the estimate here 14 of the 23 participants with images move more than 1 mm from the first volume.")]
rec=dict(schema_version=3,id="brennan-2016-01",datasets=[dict(archive="openneuro",id="ds002322",version="1.0.4",doi="10.18112/openneuro.ds002322.v1.0.4",relation="primary")],paper="doi:10.1016/j.bandl.2016.04.008",date="2026-12-31",entry="brennan-2016",
provenance=dict(kind="agent",accountable=dict(name="CatalystNeuro"),agent=dict(harness="Claude Code",model="claude-opus-5-6",protocol="pilot-20"),runner=dict(platform="GitHub Actions",url="https://github.com/encorescience/encore-registry/actions/runs/52891524709")),
inputs=[dict(what="Harvard-Oxford cortical and subcortical probabilistic atlas (atlas_harvard_oxford.nii.gz and its labels), the atlas the paper names in Methods 2.4.3",source="https://github.com/miykael/atlasreader at commit 093fe0f360941a89bcc3e019ffbe54c57fc083e5"),
dict(what="Brain mask of the MNI ICBM 152 average, for the mask of the paper's footnote 3, as shipped in the nilearn package pinned in the entry's lock file",source="https://github.com/nilearn/nilearn, the release pinned in entries/brennan-2016/requirements.lock.txt")],outcomes=out,findings=F)
class D(yaml.SafeDumper): pass
D.ignore_aliases=lambda *a:True
yaml.dump(rec,open("attempts/brennan-2016-01.yaml","w"),Dumper=D,sort_keys=False,width=100,allow_unicode=True)
p="We orthogonalize all syntactic predictors against this baseline, after it has been convolved with the HRF (Methods 2.4.2). The cfg.surp model was anti-correlated with unigram frequency (r = −0.54) (Methods 2.5)."
ques="The criterion of fig4-cfg-surprisal-all-rois, which this claim uses for its predictors, says 'Only the syntactic predictors are orthogonalised'. The paper says that all syntactic predictors were; it does not say 'only'. Its own r of -0.54 between cfg.surp and word frequency suggests that word frequency was too. Should the criterion list, as a second reading, word frequency and prosodic breaks also made orthogonal to Word Rate?"
why={"predictor-correlations":"With frequency orthogonal to Word Rate the correlation is -0.517, within tolerance of -0.54; without it, -0.082. The claim stays partially reproduced, as cfg.surp with 3gram.p is 0.384 either way.",
"table1-roi-timecourse-counts":"Word Rate in the localizer then takes up the shared variance, and the regions change. The counts become 21, 17, 12, 19, 19 and 20 in place of 21, 21, 16, 16, 15 and 11, and the region claims are tested on other timecourses.",
"fig5-word-rate-localizer":"The outcome changes from not reproduced to reproduced, with five left clusters including the temporal and frontal lobes."}
yaml.dump(dict(paper="doi:10.1016/j.bandl.2016.04.008",questions=[dict(claim=c,asked="2026-12-31",question=ques,passage=p,why=w) for c,w in why.items()]),open("questions/brennan-2016.yaml","w"),Dumper=D,sort_keys=False,width=100,allow_unicode=True)
E
cd - >/dev/null; P=$TMPDIR/w/v/bin/python; $P $TMPDIR/w/build.py; $P $TMPDIR/w/rec.py; rm -rf entries/brennan-2016/__pycache__
python tools/entry.py lock entries/brennan-2016 && python tools/entry.py all entries/brennan-2016 2>&1 | tail -30; date -u; git status --short; grep -n "rather\|—" attempts/brennan-2016-01.yaml questions/brennan-2016.yaml entries/brennan-2016/{*.py,*.md,*.yaml,*.ipynb}
```

```
Exit code 1
101
wrote brennan-2016/requirements.lock.txt (Python 3.13, with hashes)
    im = ax.imshow(np.ma.masked_less(m, u).T, origin="lower", cmap=plt.matplotlib.colors.LinearSegmentedColormap.from_list("b", ["#84b9f3", "#257de0", "#0e3d7e"]), vmin=u, vmax=7)
    ax.set_axis_off()
    return im
u = stats.t.isf(.001, len(R) - 1)
show_ = [("Word Rate, main", readings[0][0], "rate"), ("Word Rate,
mid-volume", readings[4][0], "rate"),
         ("Word Rate, frequency
orthogonal", readings[5][0], "rate"), ("2gram.p, main", readings[0][0], "2gram.p")]
fig, ax = plt.subplots(2, 4, figsize=(12, 5))
for j, (t, k, n) in enumerate(show_):
    for i, side in enumerate(("Left", "Right")):
        im = mip(ax[i, j], W[k][0][n], side, u)
    ax[0, j].set_title(t, fontsize=10, color="#191919")
for i, side in enumerate(("left", "right")):
    ax[i, 0].text(-2, 34, side, rotation=90, va="center", ha="right", fontsize=10, color="#666666")
fig.colorbar(im, ax=ax, shrink=.6, label="largest positive t across the hemisphere (voxel p < 0.001)")
plt.show()
[... 28 more lines not kept]
```

**Agent**

A newline-escaping mistake in the figure cell caused the failure. I'll compile every cell before running again.

**Agent calls Bash**

```bash
P=$TMPDIR/w/v/bin/python; $P - <<'E'
import os
p=os.environ["TMPDIR"]+"/w/cells.py"; s=open(p).read()
s=s.replace('"Word Rate,\\nmid-volume"','"Word Rate,\\\\nmid-volume"').replace('frequency\\northogonal','frequency\\\\northogonal').replace('t.replace("\\n", " ")','t.replace("\\\\n", " ")')
open(p,"w").write(s)
E
grep -n 'mid-volume", readings\|northogonal\|t.replace' $TMPDIR/w/cells.py
$P $TMPDIR/w/build.py; $P - <<'E'
import json
for i,c in enumerate(json.load(open("entries/brennan-2016/reproduce_brennan_2016.ipynb"))["cells"]):
    if c["cell_type"]=="code": compile("".join(c["source"]),f"cell{i}","exec")
print("all cells compile")
E
ls -la scripts .vscode | head; python tools/entry.py all entries/brennan-2016 2>&1 | tail -15; date -u
```

```
466:show_ = [("Word Rate, main", readings[0][0], "rate"), ("Word Rate,\\nmid-volume", readings[4][0], "rate"),
467:         ("Word Rate, frequency\\northogonal", readings[5][0], "rate"), ("2gram.p, main", readings[0][0], "2gram.p")]
477:print("Side views, front to the right. Largest t plotted:", {t.replace("\\n", " "): round(float(W[k][0][n].t.max()), 2) for t, k, n in show_}, "; scale from", round(u, 2), "to 7")
101
all cells compile
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 31 03:08 .vscode
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 31 03:08 scripts
Installed kernelspec registry-brennan-2016 in executed/brennan-2016/.venv/share/jupyter/kernels/registry-brennan-2016
0 error(s)
pass  reproduce_brennan_2016.ipynb  (367 s)
Thu Dec 31 04:16:13 UTC 2026
```

**Agent**

The checks report 0 errors and the notebook runs clean. Now verifying the conclusions against the executed copy, looking at the changed cells, and building the handover.

**Agent calls Bash**

```bash
python tools/entry.py handover entries/brennan-2016; python - <<'E'
import json,re,base64,os,yaml
n=json.load(open("executed/brennan-2016/reproduce_brennan_2016.ipynb"))["cells"]
att={o["claim"]:o for o in yaml.safe_load(open("attempts/brennan-2016-01.yaml"))["outcomes"]}
claims=[c["id"] for c in yaml.safe_load(open("claims/brennan-2016.yaml"))["claims"]]
print("claims",len(claims),"outcomes",len(att),set(claims)^set(att))
txt=lambda c:"".join("".join(o.get("text","")) for o in c["outputs"])
for i,c in enumerate(n):
    for t in c["metadata"].get("tags",[]):
        if t.startswith("claim:"):
            k=t[6:]; o=txt(c); m=re.search(r"Main reading: order \(a\) (\w+), order \(b\) (\w+)",o) or re.search(r"main: sound convolved, 2 mm: (\w+)",o)
            res="".join(n[i+1]["source"])
            nums=set(re.findall(r"\d+\.\d+",res)); miss=[x for x in nums if x.rstrip("%") not in o]
            print(k,att[k]["outcome"],m.groups() if m else "-","| not literal in output:",miss)
        if t in("finding-sub53-damaged","claim:table1-latl-mg"): print(txt(c)[-1500:])
    if i in(13,): print(txt(c)[-300:])
    for o in c.get("outputs",[]):
        if "image/png" in o.get("data",{}): open(os.environ["TMPDIR"]+f"/w/f{i}.png","wb").write(base64.b64decode(o["data"]["image/png"])); print("fig",i)
E
ls executed/brennan-2016/handover; rm -rf entries/brennan-2016/__pycache__; git status --short --ignored | grep brennan; git diff --stat; date -u
```

```
wrote executed/brennan-2016/handover
claims 25 outcomes 25 set()
MD5 equals the registered key: True
gzip: BadGzipFile CRC check failed
bytes in the stream: 379693912 ; expected from the header: 379693312
nibabel opens it without an error. Correlation of each volume with volume 5:
{9: 1.0, 10: 1.0, 11: 0.034, 12: 0.05, 13: 0.224, 14: 0.422, 15: 0.46, 20: 0.46, 100: 0.46, 371: 0.459}
Counted from the end of the file, same correlations: {15: 1.0, 16: 1.0, 20: 1.0, 100: 1.0, 371: 0.999}
snapshot 1.0.0 ['MD5E-s276387826--b9dd3db98d4c271ee07a576f76c12f8b.nii.gz']
snapshot 1.0.1 ['MD5E-s276387826--b9dd3db98d4c271ee07a576f76c12f8b.nii.gz']
snapshot 1.0.2 ['MD5E-s276387826--b9dd3db98d4c271ee07a576f76c12f8b.nii.gz']
snapshot 1.0.3 ['MD5E-s276387826--b9dd3db98d4c271ee07a576f76c12f8b.nii.gz']
snapshot 1.0.4 ['MD5E-s276387826--b9dd3db98d4c271ee07a576f76c12f8b.nii.gz']

     234          0.75              0.66
 53 (64, 64, 33, 390)            15 0.0052         3109 0.40                    0          1.60              1.08

More than 1 mm from the first volume, by this estimate: 14 of 23 participants

Brain mask 230571 voxels of 2 mm; 743.6 s of audio; 213 s so far
[... 61 more lines not kept]
```

**Agent**

I tested all 25 claims in the Brennan 2016 attempt: 7 reproduced, 8 partially reproduced, 10 not reproduced, none blocked. The entry's checks give 0 errors, the notebook runs clean in about 6 minutes, and the handover for the verifier is built. The analysis uses 23 participants, where the paper has 26.

## 1. Outcomes

"Assumed" means the outcome rests on a choice the paper leaves open.

| Claim | Outcome | Assumed |
|---|---|---|
| quiz-scores-above-chance | reproduced (24 participants) | |
| table1-roi-timecourse-counts | partial (21, 21, 16, 16, 15, 11 against 23, 22, 21, 24, 24, 24) | yes |
| predictor-correlations | partial (4 of 6) | |
| fig4-cfg-surprisal-all-rois | partial (4 of 6 regions) | yes |
| fig4-pos-ngrams-four-rois | partial (2 of 8 tests) | yes |
| fig4-cfg-node-counts-latl-lptl | partial | yes |
| fig4-mg-node-counts-four-rois | partial (LATL only) | yes |
| table1-latl-markov | not reproduced | yes |
| table1-latl-cfg | partial | yes |
| table1-latl-mg | reproduced, fragile | yes |
| table1-ratl-pos-bigram-cfg-surprisal | not reproduced | yes |
| table1-lifg-markov | partial | yes |
| table1-lifg-no-hierarchical | not reproduced | yes |
| table1-lptl-markov | partial | yes |
| table1-lptl-cfg | not reproduced | yes |
| table1-lptl-mg | not reproduced (all readings) | |
| table1-lipl-lprem-cfg-surprisal-only | not reproduced | yes |
| table1-mg-absent-outside-left-temporal | reproduced | yes |
| fig5-word-rate-localizer | not reproduced, depends on two details | yes |
| fig5-pos-bigram-posterior-temporal | reproduced (all readings) | |
| fig5-pos-bigram-fusiform | reproduced | |
| whole-brain-no-cfg-mg-effects | not reproduced | |
| fig5-cfg-surprisal-uncorrected-trends | not reproduced | yes |
| whole-brain-mg-no-clusters-liberal | not reproduced | yes |
| whole-brain-frequency-lifg | reproduced (negative effect) | |

**Region results are fragile.** I ran 2,048 combinations of the readings the paper allows. The Minimalist Grammar effect in LATL, which carries the paper's main conclusion, holds in only 4% of them.

**The Word Rate map could go either way.** It is reproduced if predictors are sampled at mid-volume, or if word frequency and prosodic breaks are also made orthogonal to Word Rate. I had fixed the main reading before seeing any outcome, so I kept it and show both alternatives.

## 2. Dataset, assumptions and questions

**Dataset problems:**
- **sub-53 (critical):** the preprocessed image is corrupt in all five snapshots, and nibabel opens it without an error. Volumes 15 to 371 could be recovered and are used.
- **README (major):** it says the preprocessed images are filtered and lack the first 10 volumes. They are not filtered and have all 372 volumes.
- **Missing images (major):** sub-38, sub-46 and sub-52 have no preprocessed image.
- **Participants (major):** these are not the paper's 26. Two scored below its quiz cut, and two women it analysed are missing.
- **Minor:** no movement parameters are deposited, and the word annotations have no data dictionary and some irregular rows.

**Assumptions:**
- I took the first reading each criterion lists.
- Predictors are sampled at the start of each volume.
- Each nested model is compared with the one a letter before it.
- A cluster needs at least 50 voxels.

**Questions for the paper's authors:**
- Was word frequency also made orthogonal to Word Rate? The reported r = -0.54 appears only if it was (-0.52, against -0.08).
- Where in the volume were predictors sampled?
- How were the regions chosen and the models set up?
- How was the 1 mm movement limit measured? By my estimate 14 of 23 participants exceed it.

**Question for a reader:** it is filed on three claims in `questions/brennan-2016.yaml`. The claims file says "only" the syntactic predictors were orthogonalised, and the paper does not say "only".

## 3. Protocol points

1. **Too many open details to cross by hand.** The protocol does not say how to combine them. I applied each setting to all regions at once and reported the share of readings per outcome.
2. **An open detail the criterion does not list** (sampling phase). I treated it as an assumption and showed the alternative as a variant.
3. **The dataset can settle a reading.** The deposited SPM files show 2 mm voxels. I used that and did not mark those outcomes as assumed.
4. **A criterion's wording conflicts with the paper's own number.** I tested it as written, showed the variant and asked a reader.
5. **Damaged files that can be partly recovered are not covered.** I used the intact part and gave results without that participant. Two reproduced claims weaken without sub-53: fusiform becomes partial and frequency in LIFG is lost.
6. **The atlas and brain mask are outside inputs, but the claims are marked `data: dataset`.** I kept that marking and listed both under `inputs`.
7. **Severity for a file whose checksum fails but which opens silently is unclear.** I rated it critical, for the verifier to review.

## 4. Runtime and failures

- The final run took 367 s, about half of it reading images. No model fit failed to converge.
- One earlier full run failed on a syntax error in a figure cell, which I fixed before running again.
- The paper's supplement was not available. Its Table S1 would settle the region centres.
- The movement estimates, the AR(1) step and the cluster statistics are my own reimplementations of SPM8's methods. The movement code was tested on known shifts and the mixed models against statsmodels, but the cluster statistics were not compared with SPM8.

## End of run

56 turns, 49 minutes, $6.35 at API prices, result: success.
