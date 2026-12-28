# soda-2019 · author · run 50977363728

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; cat docs/protocol.md
```

```
<persisted-output>
Output too large (49.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ea1bda4f-d9b0-41e1-8d0a-3c0a25dfa0e4/tool-results/brv1qv4b8.txt

Preview (first 2KB):
Tue Dec 22 05:21:16 UTC 2026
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
[... 44 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/soda-2019.yaml; ls -la paper entries claims attempts docs docs/archives tools
```

```
<persisted-output>
Output too large (166KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ea1bda4f-d9b0-41e1-8d0a-3c0a25dfa0e4/tool-results/b0nalnmz8.txt

Preview (first 2KB):
# Claims for Soda, Mapelli, Locatelli, Botta, Goldfarb, Prestori & D'Angelo (2019), J Neurosci
# 39(13):2383-2397, "Hyperexcitability and Hyperplasticity Disrupt Cerebellar Signal Transfer in the
# IB2 KO Mouse Model of Autism", doi:10.1523/jneurosci.1985-18.2019, on EBRAINS 4B2J-MWG.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-22,
# protocol as stated in docs/protocol.md (Reader), version pilot-20.
#
# Text read: the version of record, as text extracted from its PDF (main text, Methods, Table 1,
# legends of Figures 1 to 9). The paper mentions no supplement. The extraction turns the signs for
# plus-minus, equals, minus, less-than, micro and others into one glyph, so signs and numbers were
# read from the PDF pages, and quotes are cut with "..." at those glyphs. Figures 1 to 9 and Table 1
# were seen in the PDF. Values said below to be "read from the figure" are approximate.
#
# Code: the paper links none. It says VSDi maps were made with "custom-made routines written in
# MATLAB", and patch-clamp data analyzed with pClamp10 and Mini Analysis Program.
#
# The dataset: only its title and description on the archive were read ("Investigation of spatial
[... 11 more lines not kept]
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

**Agent calls Bash**

```bash
wc claims/soda-2019.yaml; ls -la paper entries claims attempts docs docs/archives questions tools targets queue| head -120; grep -n "soda" -r --include=* targets queue questions papers summaries -il | head; grep -nE "^  - id:|^    (title|short):" claims/soda-2019.yaml | head -150
```

```
932 10017 61462 claims/soda-2019.yaml
attempts:
total 37536
drwxr-xr-x  2 runner runner  32768 Dec 22 05:07 .
drwxr-xr-x 20 runner runner   4096 Dec 22 05:21 ..
-rw-r--r--  1 runner runner  46589 Dec 22 05:07 adams-2017-01.yaml
-rw-r--r--  1 runner runner  54157 Dec 22 05:07 aimon-2019-01.yaml
-rw-r--r--  1 runner runner 178059 Dec 22 05:07 alasfour-2024-01.yaml
-rw-r--r--  1 runner runner  66568 Dec 22 05:07 allen-2026-01.yaml
-rw-r--r--  1 runner runner  59056 Dec 22 05:07 alonso-2020-01.yaml
-rw-r--r--  1 runner runner  43070 Dec 22 05:07 alvarez-estevez-2022-01.yaml
-rw-r--r--  1 runner runner  36003 Dec 22 05:07 amjad-2025-01.yaml
-rw-r--r--  1 runner runner  43703 Dec 22 05:07 amjad-2025-02.yaml
-rw-r--r--  1 runner runner  46144 Dec 22 05:07 andreassen-2022-01.yaml
-rw-r--r--  1 runner runner  47458 Dec 22 05:07 andrews-2024-01.yaml
-rw-r--r--  1 runner runner  21910 Dec 22 05:07 arbabi-2023-01.yaml
-rw-r--r--  1 runner runner  68061 Dec 22 05:07 arbabi-2023-02.yaml
-rw-r--r--  1 runner runner  80896 Dec 22 05:07 armstrong-2026-01.yaml
-rw-r--r--  1 runner runner  36985 Dec 22 05:07 arsenault-2019-01.yaml
-rw-r--r--  1 runner runner  71222 Dec 22 05:07 asari-2009-01.yaml
[... 105 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/archives/ebrains.md; cat docs/archives.md | head -150
```

```
# EBRAINS

- **Datasets.** A dataset version in the EBRAINS Knowledge Graph. The registry
  names it by its DOI's suffix: `10.25493/Q0FG-1X8` is `EBRAINS:Q0FG-1X8`, in
  folders `ebrains-q0fg-1x8` (EBRAINS DOIs ignore case). The version's
  Knowledge Graph id, a UUID, is `kg_id` in the registry's list,
  `targets/ebrains.json`; its record is at
  `https://search.kg.ebrains.eu/instances/<kg_id>`, and its public metadata,
  with no account, at
  `https://search.kg.ebrains.eu/api/groups/public/documents/<kg_id>`. Only
  datasets whose files the data proxy lists without an account can be read;
  most EBRAINS datasets need a login.
- **The target list.** `tools/build_ebrains_targets.py` builds
  `targets/ebrains.json`. The Knowledge Graph's search needs an account, but
  every EBRAINS DOI (prefix `10.25493`) is in DataCite, which is public. The
  builder reads them all and keeps the datasets that name a paper (a DOI
  outside `10.25493` that the DOI's record relates as `IsDocumentedBy`, or
  among the publications of the Knowledge Graph record), whose files the data
  proxy lists anonymously, one version per dataset (the newest it serves).
  Of these candidates, the registry chooses which become targets in
[... 99 more lines not kept]
```

**Agent calls Bash**

```bash
B=https://data-proxy.ebrains.eu/api/v1/public/datasets/071117f4-3d05-400b-8e2a-696adb93346f; curl -s "$B?limit=1000" | head -c 6000
```

```
{"objects":[{"hash":"030820460b5aa57407891d1ed7c3fb47","last_modified":"2025-01-24T13:33:26","bytes":755406,"name":"HBP_DataDescriptor_VSD.pdf","content_type":"application/pdf"},{"hash":"368857ff4d0e4b14c745d94db7f7d3ff","last_modified":"2025-01-24T13:33:26","bytes":143466,"name":"Licence (CCBY-NC-SA).pdf","content_type":"application/pdf"},{"hash":"d41d8cd98f00b204e9800998ecf8427e","last_modified":"2025-02-27T09:17:49","bytes":0,"name":"VSD_Subject01_14-04-14","content_type":"binary/octet-stream"},{"hash":"a1e149af2d0d22ffd37ae93f0b469178","last_modified":"2025-01-24T13:33:29","bytes":8380416,"name":"VSD_Subject01_14-04-14/VSD_Subject01_140414004A.dml","content_type":"application/octet-stream"},{"hash":"ecf63bc2bdb7b35155b177091b64da2f","last_modified":"2025-01-24T13:33:29","bytes":8380416,"name":"VSD_Subject01_14-04-14/VSD_Subject01_140414005A.dml","content_type":"application/octet-stream"},{"hash":"6d4330a26431567518b53d8d449c43db","last_modified":"2025-01-24T13:33:29","bytes":8380416,"name":"VSD_Subject01_14-04-14/VSD_Subject01_140414006A.dml","content_type":"application/octet-stream"},{"hash":"d41d8cd98f00b204e9800998ecf8427e","last_modified":"2025-02-27T09:17:50","bytes":0,"name":"VSD_Subject02_05-11-14","content_type":"binary/octet-stream"},{"hash":"0d6785d86071324fb5353fab4be7acfa","last_modified":"2025-01-24T13:33:29","bytes":8380416,"name":"VSD_Subject02_05-11-14/VSD_Subject02_051114003A.dml","content_type":"application/octet-stream"},{"hash":"2bad739ab9424b9e7ebedcfbd908f039","last_modified":"2025-01-24T13:33:29","bytes":8380416,"name":"VSD_Subject02_05-11-14/VSD_Subject02_051114004A.dml","content_type":"application/octet-stream"},{"hash":"509ee7e6054572f0e27e6bc21b987fc2","last_modified":"2025-01-24T13:33:29","bytes":8380416,"name":"VSD_Subject02_05-11-14/VSD_Subject02_051114005A.dml","content_type":"application/octet-stream"},{"hash":"d41d8cd98f00b204e9800998ecf8427e","last_modified":"2025-02-27T09:17:50","bytes":0,"name":"VSD_Subject03_13-11-14","conten
[... 1 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/soda-2019.yaml",
 "allow_large": true
}
```

```
1	# Claims for Soda, Mapelli, Locatelli, Botta, Goldfarb, Prestori & D'Angelo (2019), J Neurosci
2	# 39(13):2383-2397, "Hyperexcitability and Hyperplasticity Disrupt Cerebellar Signal Transfer in the
3	# IB2 KO Mouse Model of Autism", doi:10.1523/jneurosci.1985-18.2019, on EBRAINS 4B2J-MWG.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-22,
5	# protocol as stated in docs/protocol.md (Reader), version pilot-20.
6	#
7	# Text read: the version of record, as text extracted from its PDF (main text, Methods, Table 1,
8	# legends of Figures 1 to 9). The paper mentions no supplement. The extraction turns the signs for
9	# plus-minus, equals, minus, less-than, micro and others into one glyph, so signs and numbers were
10	# read from the PDF pages, and quotes are cut with "..." at those glyphs. Figures 1 to 9 and Table 1
11	# were seen in the PDF. Values said below to be "read from the figure" are approximate.
12	#
13	# Code: the paper links none. It says VSDi maps were made with "custom-made routines written in
14	# MATLAB", and patch-clamp data analyzed with pClamp10 and Mini Analysis Program.
15	#
16	# The dataset: only its title and description on the archive were read ("Investigation of spatial
17	# distribution of excitation in cerebellar cortical slices"). They describe voltage-sensitive dye
18	# recordings of the spread of excitation in the granular layer after single-pulse mossy fiber
19	# stimulation in acute slices of the cerebellar vermis, as in this paper. They do not mention the
20	# patch-clamp recordings, the genotypes, the drugs or the plasticity induction. Which of the
[... 913 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper; wc paper/*; ls questions | head; cat papers/match/ebrains-4b2j-mwg.yaml; cat papers/datasets/soda-2019.yaml; ls papers papers/author-notes | grep -i -E "soda|author"; python3 - <<E
import json
d=json.load(open('targets/ebrains.json'))
def f(o):
    if isinstance(o,dict):
        if str(o.get('id','')).upper()=='4B2J-MWG': print(json.dumps(o,indent=1)[:5000]); return
        for v in o.values(): f(v)
    elif isinstance(o,list):
        for v in o: f(v)
f(d)
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls entries/fouke-2025; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in entries/fouke-2025/README.md; head -c 14000 attempts/fouke-2025-01.yaml; which pdftotext uv; python3 --version; python3 -c "import yaml,numpy"
```

```
Exit code 1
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
[... 179 more lines not kept]
```

**Agent calls Bash**

```bash
cat paper/*.txt | sed -n 60,330p
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat paper/*.txt | grep -n -i -E "VSD|dye|MICAM|granular layer" | cut -c1-300
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/v; cd $TMPDIR/v; uv venv -q --python 3.12 .venv 2>&1; . .venv/bin/activate; uv pip install -q numpy scipy matplotlib pandas fsspec aiohttp requests pypdf pymupdf 2>&1 | tail -3
cat > desc.py <<'E'
import fsspec,io,pypdf
B="https://data-proxy.ebrains.eu/api/v1/public/datasets/071117f4-3d05-400b-8e2a-696adb93346f/"
b=fsspec.open(B+"HBP_DataDescriptor_VSD.pdf").open().read()
for i,p in enumerate(pypdf.PdfReader(io.BytesIO(b)).pages): print('--- PAGE',i+1); print(p.extract_text())
E
python desc.py; echo $TMPDIR
```

**Agent calls Bash**

```bash
curl -s https://search.kg.ebrains.eu/api/groups/public/documents/071117f4-3d05-400b-8e2a-696adb93346f | head -c 9000
```

```
--- PAGE 1
 
 
                               Data descriptor 
 
 
 
1. TITLE:  
 
 
Investigation of spatial distribution of excitation in cerebellar cortical slices. 
 
 
2. SUMMARY: 
 
   The aim of this project is to describe the spatial distribution of excitation in the cerebellar cortex, in particular 
in the granular layer, following mossy fiber electrical stimulation. 
The granular layer of the cerebellar cortex is composed by densely packed granule cells and fewer Golgi cells. 
The excitatory input to this layer is provided by glutamatergic mossy fibers, which contact both granule and 
Golgi cells in peculiar structures called cerebellar glomeruli. While granule cells are excitatory neurons and 
[... 96 more lines not kept]
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/v; . .venv/bin/activate
cat > load.py <<'E'
import fsspec,json,urllib.request,urllib.parse
from concurrent.futures import ThreadPoolExecutor
B="https://data-proxy.ebrains.eu/api/v1/public/datasets/071117f4-3d05-400b-8e2a-696adb93346f"
L=[o for o in json.load(urllib.request.urlopen(B+"?limit=500"))["objects"] if o["name"].endswith(".dml")]
def g(o):
    return o["name"].split("/")[-1], fsspec.open(B+"/"+urllib.parse.quote(o["name"])).open().read()
def all():
    with ThreadPoolExecutor(5) as ex: return dict(ex.map(g,L))
E
cat > a.py <<'E'
import load,pickle,numpy as np,time
t=time.time(); D=load.all(); print(time.time()-t)
for k,b in D.items():
    print(k,len(b)); 
b=list(D.values())[0]
print(b[:2048])
a=np.frombuffer(b,'<i2'); print(a[:80]); 
for k,b in D.items():
    a=np.frombuffer(b,'<i2'); nz=np.flatnonzero(a); print(k,nz[0],nz[-1],a.min(),a.max(),len(a))
    print(b[:64])
E
timeout 120 python a.py; timeout 25 curl -s https://search.kg.ebrains.eu/api/groups/public/documents/071117f4-3d05-400b-8e2a-696adb93346f | head -c 7000
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/v; . .venv/bin/activate
cat > b.py <<'E'
import load,numpy as np,pickle
D=load.all(); pickle.dump(D,open('/dev/shm/d.pkl','wb')) if False else None
np.set_printoptions(linewidth=200)
X={k:np.frombuffer(b,'<i2').reshape(682,64,96) for k,b in D.items()}
k0=list(X)[0];x=X[k0]
print('header all files, words 0:66 that differ')
H=np.array([v[0,0,:66] for v in X.values()])
for j in np.flatnonzero((H!=H[0]).any(0)): print(j,H[:,j])
for k,b in D.items(): print(k, b[40:130].replace(b'\0',b' '))
for f in (0,1,2,3,340,341,342,681): print('frame',f); print(x[f,:3,:16]); print(x[f,30,::6]); print(x[f,63,::6])
for k,v in X.items():
    fm=v[:,10:55,20:80].astype(float); print(k,'framemeans',fm.mean((1,2))[[0,1,2,3,4,5,50,100,340,341,342,343,600,681]].round(1), 'sd', fm.std((1,2))[[0,1,2,100,341,681]].round(1))
E
timeout 120 python b.py
```

**Agent calls Bash**

```bash
timeout 40 curl -sL -m 20 https://api.datacite.org/dois/10.25493/4b2j-mwg | head -c 5000; echo; timeout 40 curl -s -m 30 https://search.kg.ebrains.eu/api/groups/public/documents/071117f4-3d05-400b-8e2a-696adb93346f | head -c 6000
```

**Agent calls Bash**

```bash
sed -n 425,560p paper/*.txt; sed -n 645,690p paper/*.txt; sed -n 735,747p paper/*.txt
```

**Agent calls ToolSearch**

```json
{
 "query": "select:WebSearch,WebFetch"
}
```

```
header all files, words 0:66 that differ
16 [ 0  0  0 17 17 17 32 32 32 32 32 32]
30 [13361 13361 13361 13616 13616 13616 13105 13105 13105 13105 13361 13361]
31 [13360 13360 13360 12593 12593 12593 12593 12593 12593 12593 12593 12593]
33 [12336 12336 12336 12336 12336 12336 12336 12336 12336 12592 12336 12336]
34 [16692 16693 16694 16691 16692 16693 16692 16693 16697 16688 16692 16693]
58 [13617 13617 13617 13617 13617 13617 13617 13617 13873 13873 13617 13617]
59 [13370 13626 13626 12858 13114 13370 13370 13626 12602 12858 13114 13370]
60 [14899 14896 14902 14904 14900 14897 14901 14897 14905 14902 14899 14896]
61 [14643 13874 12853 14130 14642 14641 12851 13876 14642 13619 13363 13360]
VSD_Subject01_140414004A.dml b'd       \xd0\x01\xd0\x07 \x01\x02 \xf4\x01  140414004A.dml                                       ;  15:43:39    ` '
VSD_Subject01_140414005A.dml b'd       \xd0\x01\xd0\x07 \x01\x02 \xf4\x01  140414005A.dml                                       ;  15:50:26    ` '
VSD_Subject01_140414006A.dml b'd       \xd0\x01\xd0\x07 \x01\x02 \xf4\x01  140414006A.dml                                       ;  15:56:52    ` '
VSD_Subject02_051114003A.dml b'd       \xd0\x01\xd0\x07 \x01\x02 \xf4\x01  051114003A.dml                                       ;  15:28:27    ` '
VSD_Subject02_051114004A.dml b'd       \xd0\x01\xd0\x07 \x01\x02 \xf4\x01  051114004A.dml                                       ;  15:34:29    ` '
VSD_Subject02_051114005A.dml b'd       \xd0\x01\xd0\x07 \x01\x02 \xf4\x01  051114005A.dml                                       ;  15:41:19    ` '
VSD_Subject03a_131114004A.dml b'd       \xd0\x01\xd0\x07 \x01\x02 \xf4\x01  131114004A.dml                                       ;  15:45:32    ` '
VSD_Subject03a_131114005A.dml b'd       \xd0\x01\xd0\x07 \x01\x02 \xf4\x01  131114005A.dml                                       ;  15:51:46    ` '
VSD_Subject03b_131114009A.dml b'd       \xd0\x01\xd0\x07 \x01\x02 \xf4\x01  131114009A.dml                                  
[... 64 more lines not kept]
```

Result: the fetched text is not kept.

Result: not kept, because it reads the paper's text.

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR/v; . .venv/bin/activate
cat > c.py <<'E'
import load,numpy as np
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from scipy.ndimage import uniform_filter
D=load.all(); X={k:np.frombuffer(b,'<i2').reshape(682,64,96) for k,b in D.items()}
np.set_printoptions(linewidth=220,suppress=True)
x=list(X.values())[0]
print('column sd over time', x[1:,:,:].astype(float).std(0).mean(0).round(0))
print('row sd', x[1:].astype(float).std(0)[:,20:80].mean(1).round(0))
print('counter jumps',[ (k,np.flatnonzero(np.diff(v[:,0,0])!=1)) for k,v in X.items()][:2])
# side columns 0-15: any time structure (stim / analog)
for k,v in X.items():
    s=v[1:,1:,:16].astype(float)
    print(k,'side unique per col',[len(np.unique(s[:,:,c])) for c in range(16)])
fig,ax=plt.subplots(12,3,figsize=(17,34))
for i,(k,v) in enumerate(X.items()):
    d=v[1:,2:62,14:94].astype(float)
    bg=v[0].astype(float)+8188
    ax[i,0].imshow(bg[:, 5:],cmap='gray'); ax[i,0].set_title(k)
    g=d[:,8:52,8:72]; t=np.arange(1,682)
    m=g.mean((1,2)); ax[i,1].plot(t,m,lw=.6); ax[i,1].set_title('global mean')
    s=np.array([uniform_filter(f,7) for f in d]); q=s[:,8:52:7,8:72:7].reshape(681,-1)
    q=q-q[:100].mean(0); 
    ax[i,2].imshow(q.T,aspect='auto',vmin=-600,vmax=600,cmap='RdBu_r')
    big=np.abs(m-np.median(m)); print(k,'peak frame',t[big.argmax()],big.max().round(),'sd',m.std().round(), 'binned mean/40fr',m[:680].reshape(17,40).mean(1).round(0))
    for a in (0,1): a
    h=v[1:,1:,:].astype(float)
    # analog-like columns
    for c in range(0,14):
        y=h[:,:,c].reshape(-1)
        if c<4 and i in(0,3): print('  col',c,y[:6],y.min(),y.max())
plt.tight_layout(); plt.savefig('c.png',dpi=55)
# duplicates
ks=list(X); F=[X[k][1:300,10:55:3,20:85:3].astype(float).ravel() for k in ks]; C=np.corrcoef(F); np.fill_diagonal(C,0); print('max corr',C.max(), np.unravel_index(C.argmax(),C.shape))
B0=np.corrcoef([X[k][0,5:60,10:90].ravel() for k in ks]).round(2); print(B0)
E
timeout 200 python c.py; cp c.png /tmp/claude-1001/c.png 2>/dev/null; pwd
```

**Agent calls WebSearch**

```json
{
 "query": "BrainVision MiCAM01 .dml file format background frame differential frames reader python MATLAB \"dml\" 96x64 88x60 optical imaging"
}
```

**Agent calls WebSearch**

```json
{
 "query": "EBRAINS Mapelli D'Angelo voltage sensitive dye cerebellar slices dataset IB2 KO mossy fiber long-term plasticity VSD gabazine data descriptor"
}
```

```
column sd over time [  55.    0. 3870.    0.    3.  279.  402.  396.  378.  368.  364.  361.  360.  361.  359.  358.  356.  356.  356.  355.  355.  356.  357.  357.  354.  354.  354.  354.  351.  351.  354.  355.  354.  354.  356.  354.
  353.  352.  353.  353.  353.  353.  354.  352.  353.  353.  353.  353.  352.  350.  354.  353.  353.  349.  350.  348.  350.  348.  346.  347.  347.  348.  347.  348.  347.  347.  345.  346.  345.  344.  345.  345.
  343.  344.  342.  342.  344.  351.  358.  353.  357.  352.  340.  337.  336.  336.  336.  335.  356.  355.  341.  334.  333.  331.  331.  332.]
row sd [  2. 357. 359. 354. 354. 353. 358. 360. 357. 360. 355. 356. 360. 359. 361. 362. 357. 361. 361. 361. 360. 359. 359. 359. 359. 359. 363. 363. 360. 363. 358. 362. 363. 362. 364. 365. 370. 374. 364. 359. 361. 360. 360.
 358. 357. 356. 360. 359. 360. 359. 354. 355. 357. 355. 355. 359. 355. 354. 355. 353. 351. 355. 351. 189.]
counter jumps [('VSD_Subject01_140414004A.dml', array([0, 1])), ('VSD_Subject01_140414005A.dml', array([0, 1]))]
VSD_Subject01_140414004A.dml side unique per col [290, 1, 681, 1, 192, 1316, 1652, 1664, 1645, 1579, 1479, 1559, 1663, 1544, 1445, 1515]
VSD_Subject01_140414005A.dml side unique per col [278, 1, 681, 1, 211, 1336, 1726, 1823, 1765, 1578, 1605, 1597, 1631, 1514, 1529, 1547]
VSD_Subject01_140414006A.dml side unique per col [280, 1, 681, 1, 221, 1417, 1898, 1731, 1622, 1557, 1681, 1733, 1613, 1595, 1592, 1528]
VSD_Subject02_051114003A.dml side unique per col [291, 1, 681, 1, 1365, 1554, 1776, 1821, 1748, 1618, 1619, 1641, 1613, 1572, 1586, 1542]
VSD_Subject02_051114004A.dml side unique per col [294, 1, 681, 1, 1218, 1353, 1760, 1638, 1778, 1741, 1661, 1598, 1595, 1615, 1572, 1655]
VSD_Subject02_051114005A.dml side unique per col [291, 1, 681, 1, 1275, 1466, 1702, 1694, 1760, 1661, 1565, 1615, 1651, 1585, 1519, 1433]
VSD_Subject03a_131114004A.dml side unique per col [291, 1, 681, 1, 1315, 1453, 1730, 1665, 1577, 1562, 1497, 1534, 1594, 1608, 1635,
[... 40 more lines not kept]
```

Result: the fetched text is not kept.

Result: the fetched text is not kept.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/v/c.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR/v
(timeout 40 curl -s "https://api.datacite.org/dois?query=relatedIdentifiers.relatedIdentifier:%2210.1523%2Fjneurosci.1985-18.2019%22&page%5Bsize%5D=50" -o q1.json) & 
(timeout 40 curl -s -G "https://api.datacite.org/dois" --data-urlencode 'query=prefix:10.25493 AND (creators.familyName:Mapelli OR creators.familyName:Soda OR creators.familyName:Prestori OR creators.familyName:Locatelli OR contributors.familyName:"D'"'"'Angelo" OR creators.familyName:"D'"'"'Angelo")' --data-urlencode 'page[size]=100' -o q2.json) &
(timeout 40 curl -s -G "https://api.datacite.org/dois" --data-urlencode 'query=titles.title:(IB2 AND cerebell*) OR descriptions.description:"IB2 KO"' --data-urlencode 'page[size]=50' -o q3.json) &
(timeout 30 curl -s -m 28 https://search.kg.ebrains.eu/api/groups/public/documents/071117f4-3d05-400b-8e2a-696adb93346f -o kg.json) & wait
python3 - <<'E'
import json
for f in('q1.json','q2.json','q3.json'):
    d=json.load(open(f)); print(f,d['meta'].get('total'))
    for r in d['data']:
        a=r['attributes']; print(' ',a['doi'],a['titles'][0]['title'][:120],a['publicationYear'],[x.get('relatedIdentifier') for x in a['relatedIdentifiers']][:4])
E
head -c 3000 kg.json
cd - >/dev/null; grep -n -i -E "granule cell|cerebell" targets/ebrains.json | cut -c1-200 | head -30
```

**Agent calls Bash**

```bash
cd $TMPDIR/v; . .venv/bin/activate
cat > d.py <<'E'
import load,numpy as np
from scipy.ndimage import uniform_filter, gaussian_filter
D=load.all(); X={k:np.frombuffer(b,'<i2').reshape(682,64,96) for k,b in D.items()}
np.set_printoptions(linewidth=220,suppress=True)
S={}
for k,v in X.items():
    c0=v[1:,1:,0].astype(int).ravel(); c2=v[1:,1:,2]
    big=np.flatnonzero(np.abs(c0)>1000); c4=v[1:,1:,4]
    print(k,'col0 big:',len(big),(big/63+1).round(2)[:12],c0[big][:12],'c2 const/frame',(c2==c2[:,:1]).all(), 'lastrow',v[3,63,:6], 'max', c0.max())
    d=v[1:,2:62,14:90].astype(float); n=d[:80]-d[:80].mean(0)
    h=(n[:,:,1:]*n[:,:,:-1]).mean()/(n**2).mean(); h2=(n[:,:,2:]*n[:,:,:-2]).mean()/(n**2).mean();ve=(n[:,1:]*n[:,:-1]).mean()/(n**2).mean();ve2=(n[:,2:]*n[:,:-2]).mean()/(n**2).mean();tt=(n[1:]*n[:-1]).mean()/(n**2).mean()
    n0=n-n.mean((1,2),keepdims=True)
    print('   noise corr h1 %.2f h2 %.2f v1 %.2f v2 %.2f t1 %.2f'%(h,h2,ve,ve2,tt))
    r=-(d-d[60:85].mean(0)); S[k]=r
    m=r.mean((1,2)); print('   mean -dF frames 82..104',m[81:104].round(0), 'base sd',m[:80].std().round(0))
ks=list(S)
print('response map (frames 88-93, 9px smooth) similarity and amplitude between recordings of a slice')
P={k:uniform_filter(S[k][87:93].mean(0),7) for k in ks}
Q={k:uniform_filter(S[k][30:36].mean(0),7) for k in ks}
for a,b in [(0,1),(1,2),(0,2),(3,4),(4,5),(3,5),(6,7),(8,9),(10,11)]:
    print(ks[a][4:],ks[b][4:],'r=%.2f  null r=%.2f'%(np.corrcoef(P[ks[a]].ravel(),P[ks[b]].ravel())[0,1],np.corrcoef(Q[ks[a]].ravel(),Q[ks[b]].ravel())[0,1]),'mean',P[ks[a]].mean().round(),P[ks[b]].mean().round(),'max',P[ks[a]].max().round(),P[ks[b]].max().round())
E
timeout 200 python d.py
```

**Agent calls Bash**

```bash
sed -n 1,400p tools/entry.py | grep -n "def \|argparse\|sentence\|README" | head -80; ls schemas; python3 -c "
import json;d=json.load(open('schemas/attempt.schema.json'));print(json.dumps(d)[:9000])"; ls questions/ | wc -l; git status --short | head
```

Result: the fetched text is not kept.

```
VSD_Subject01_140414004A.dml col0 big: 2 [50.08 50.1 ] [-4936 -1356] c2 const/frame True lastrow [ 54   0 -60   0   0   0] max 282
   noise corr h1 0.62 h2 0.28 v1 0.07 v2 0.05 t1 -0.01
   mean -dF frames 82..104 [-101.  -16.   -8.  -43.   -4.  167.  124.  104.  157.  146.   72.   14.   57.  -18.   21.  -10.   55.   30.  -19.    3.  -79.  -80.   16.] base sd 53.0
VSD_Subject01_140414005A.dml col0 big: 2 [50.11 50.13] [-5048 -1194] c2 const/frame True lastrow [-82   0 -60   0   0   0] max 270
   noise corr h1 0.62 h2 0.28 v1 0.07 v2 0.05 t1 -0.01
   mean -dF frames 82..104 [ 20.  26.   5. -41.  83. 147.  82.  79.  78. 149. 129. 138. 107.  67.  36.  43.  89.  74.  67. -14.  45.  61.  44.] base sd 45.0
VSD_Subject01_140414006A.dml col0 big: 2 [50.1  50.11] [-4902 -1330] c2 const/frame True lastrow [  8   0 -60   0   0   0] max 292
   noise corr h1 0.63 h2 0.29 v1 0.08 v2 0.07 t1 -0.00
   mean -dF frames 82..104 [ 24. -13.   3.  59.  87.  93. 164. 142. 131. 133.  44. 153.  10. -10.  66.  25.  86. -43.  64.  71. -14.  86. 131.] base sd 56.0
VSD_Subject02_051114003A.dml col0 big: 2 [50.11 50.13] [-1318 -3548] c2 const/frame True lastrow [-32   0 -60   0 108  76] max 278
   noise corr h1 0.62 h2 0.28 v1 0.06 v2 0.05 t1 -0.01
   mean -dF frames 82..104 [ -4. -46. -40.  32. 165. 157.  48. 126. 143. 122. 116. 146. 104. 120. 146.  96.  83. -10. -43.  94. -36.   1.  32.] base sd 44.0
VSD_Subject02_051114004A.dml col0 big: 2 [50.03 50.05] [-1484 -3586] c2 const/frame True lastrow [  58    0  -60    0 -102  -14] max 306
   noise corr h1 0.63 h2 0.29 v1 0.07 v2 0.06 t1 -0.01
   mean -dF frames 82..104 [-28. -42. -27. 117. 161. 177. 154. 109. 184. 168.  91. 121.  99. 120.  66.  52. 138.  73.  78.  53. 162. 109.  36.] base sd 52.0
VSD_Subject02_051114005A.dml col0 big: 2 [50.03 50.05] [-1358 -3480] c2 const/frame True lastrow [-96   0 -60   0 156 264] max 304
   noise corr h1 0.63 h2 0.28 v1 0.06 v2 0.05 t1 -0.01
   mean -dF frames 82..104 [ 79.  -0.  27.  75. 214.  63. 181. 190. 16
[... 29 more lines not kept]
```

```
47:import argparse
80:    def __init__(self):
83:    def error(self, where, message: str) -> None:
88:def dataset_id(record: dict) -> str | None:
97:def dataset_ids(record: dict) -> list[str]:
102:def claims_paths() -> list[Path]:
108:def claims_target(data: dict) -> tuple:
113:def lookup(index: dict, attempt: dict):
122:def schema(name: str) -> Draft202012Validator:
133:def _parsed(text: str):
141:def _schema_errors(text: str, schema_name: str) -> tuple[str, ...]:
147:def load(report: Report, path: Path):
155:def validate(report: Report, path: Path, schema_name: str) -> dict | None:
164:def _plain(value):
175:def code_of(notebook_path: Path) -> str:
182:def check(entry_dir: Path) -> Report:
375:                                    f"to the notebook and the README, and remove it from `findings`")
attempt.schema.json
claims.schema.json
entry.schema.json
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/v; python3 - <<'E'
import json,textwrap
d=json.load(open('q2.json'))
for r in d['data']:
    a=r['attributes']
    if a['doi'].split('/')[1] in ('1ggf-y82','f2vk-mb4','g07q-k87','mvhq-4ya','mdar-xeb','4af6-wsd','6r48-e3v','jnfa-hdp','chjg-7qc','xmph-mts'):
        s=a['descriptions'][0]['description'] if a['descriptions'] else ''
        print(a['doi'],a['url'],[c['name'] for c in a['creators']],'\n  ',s[:1500],'\n   IB2' , 'IB2' in s,'KO' in s)
E
grep -n -i "1ggf" -r $OLDPWD/targets $OLDPWD/papers | head -5; cd - >/dev/null; grep -n -i "1ggf-y82\|mvhq\|f2vk\|mdar-xeb" -r targets papers | head
timeout 25 curl -sL -m 22 -o /dev/null -w "%{http_code} %{url_effective}\n" https://doi.org/10.25493/1GGF-Y82; date -u
```

**Agent calls Bash**

```bash
sed -n 182,520p tools/entry.py
```

**Agent calls Bash**

```bash
python3 -c "
import json;d=json.load(open('schemas/attempt.schema.json'));print(json.dumps(d['properties']['findings'],indent=0)[:5000])
nb=json.load(open('entries/fouke-2025/reproduce_fouke_2025.ipynb'));print({k:nb[k] for k in nb if k!='cells'})
for c in nb['cells'][:7]+nb['cells'][-2:]: print('-----',c['cell_type'],c['metadata'],c.get('id'));print(''.join(c['source'])[:1800])"
grep -rl "archive: ebrains" attempts --include=*.yaml | head -2; grep -n "findings:" -A25 attempts/fouke-2025-01.yaml | head -50; ls questions/fouke* 2>/dev/null; cat questions/README.md | head -40
```

Result: the fetched text is not kept.

```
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
    for name in helpers:
        if not (entry_dir / name).is_file():
            report.error(rel / "entry.yaml", f"listed helper {name!r} does not exist")

[... 318 more lines not kept]
```

```
{
"description": "What the attempt found, whatever the outcomes: about the dataset itself (`about: data`, for its owner and the archive, shown on the dataset's page) or about the paper (`about: paper`, shown on the paper's page).",
"type": "array",
"items": {
"type": "object",
"additionalProperties": false,
"required": [
"kind",
"statement"
],
"properties": {
"kind": {
"enum": [
"metadata_error",
"data_missing",
"identifier_missing",
"metadata_insufficient",
"selection_undocumented",
"methods_unavailable",
"format_error",
[... 299 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/v; . .venv/bin/activate
cat > e.py <<'E'
import load,numpy as np
from scipy.ndimage import gaussian_filter
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
D=load.all(); X={k:np.frombuffer(b,'<i2').reshape(682,64,96) for k,b in D.items()}
ks=list(X)
def hp(k,lo=1,hi=5):
    b=np.log(X[k][0,2:62,14:90].astype(float)+8188+200); return gaussian_filter(b,lo)-gaussian_filter(b,hi)
H={k:hp(k) for k in ks}
def best(a,b,m=20):
    r=(-2,)
    for dy in range(-m,m+1):
        for dx in range(-m,m+1):
            A=a[max(0,dy):60+min(0,dy),max(0,dx):76+min(0,dx)];B=b[max(0,-dy):60+min(0,-dy),max(0,-dx):76+min(0,-dx)]
            c=np.corrcoef(A.ravel(),B.ravel())[0,1]
            if c>r[0]: r=(c,dy,dx)
    return r
pairs=[(0,1),(3,5),(6,7),(8,9),(10,11),(6,8),(7,8),(7,9),(6,10),(6,3),(8,10),(3,10),(0,3)]
for i,j in pairs: print(ks[i][4:-5],ks[j][4:-5],'hp r=%.2f shift %d,%d'%best(H[ks[i]],H[ks[j]]),'zero-shift %.2f'%np.corrcoef(H[ks[i]].ravel(),H[ks[j]].ravel())[0,1])
fig,ax=plt.subplots(2,4,figsize=(20,9))
for a,i in zip(ax.T,(6,7,8,9)):
    a[0].imshow(X[ks[i]][0,2:62,14:90],cmap='gray'); a[0].set_title(ks[i]); a[1].imshow(H[ks[i]],cmap='gray',vmin=-.05,vmax=.05)
plt.tight_layout(); plt.savefig('/tmp/claude-1001/e.png',dpi=50)
E
time timeout 100 python e.py
```

```
Subject01_140414004 Subject01_140414005 hp r=0.99 shift 0,0 zero-shift 0.99
Subject02_051114003 Subject02_051114005 hp r=0.99 shift 0,1 zero-shift 0.98
Subject03a_131114004 Subject03a_131114005 hp r=0.97 shift 1,1 zero-shift 0.88
Subject03b_131114009 Subject03b_131114010 hp r=0.98 shift 0,0 zero-shift 0.98
Subject04_141114004 Subject04_141114005 hp r=0.97 shift 1,0 zero-shift 0.93
Subject03a_131114004 Subject03b_131114009 hp r=0.81 shift 3,4 zero-shift 0.32
Subject03a_131114005 Subject03b_131114009 hp r=0.87 shift 2,3 zero-shift 0.55
Subject03a_131114005 Subject03b_131114010 hp r=0.85 shift 2,3 zero-shift 0.53
Subject03a_131114004 Subject04_141114004 hp r=0.57 shift 0,15 zero-shift -0.04
Subject03a_131114004 Subject02_051114003 hp r=0.89 shift -20,18 zero-shift -0.05
Subject03b_131114009 Subject04_141114004 hp r=0.55 shift -3,11 zero-shift 0.48
Subject02_051114003 Subject04_141114004 hp r=0.64 shift 19,0 zero-shift 0.13
Subject01_140414004 Subject02_051114003 hp r=0.51 shift -10,20 zero-shift 0.25

real	0m10.817s
user	0m2.635s
sys	0m0.245s
Shell cwd was reset to
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/e.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR/v; . .venv/bin/activate
sed -e '/^fig,ax/,$d' -e '/^pairs=/,$d' e.py > f.py
cat >> f.py <<'E'
print('tissue only: columns 0-50 (no electrode), rows 0-60, max shift 10, overlap kept')
G={k:H[k][:, :50] for k in ks}
def b2(a,b,m=10):
    r=(-2,)
    for dy in range(-m,m+1):
        for dx in range(-m,m+1):
            A=a[max(0,dy):60+min(0,dy),max(0,dx):50+min(0,dx)];B=b[max(0,-dy):60+min(0,-dy),max(0,-dx):50+min(0,-dx)]
            c=np.corrcoef(A.ravel(),B.ravel())[0,1]
            if c>r[0]: r=(round(c,2),dy,dx)
    return r
sl=[0,3,6,8,10]
for a in range(12):
    print(ks[a][4:-5],[b2(G[ks[a]],G[ks[b]]) for b in range(12) if b>a])
E
time timeout 100 python f.py
```

```
tissue only: columns 0-50 (no electrode), rows 0-60, max shift 10, overlap kept
Subject01_140414004 [(np.float64(0.97), 0, 0), (np.float64(0.96), 0, 0), (np.float64(0.55), 0, 10), (np.float64(0.55), 0, 10), (np.float64(0.53), 0, 10), (np.float64(0.34), 0, 10), (np.float64(0.36), 0, 10), (np.float64(0.35), 0, 10), (np.float64(0.39), 0, 0), (np.float64(0.64), -1, -1), (np.float64(0.64), 0, 0)]
Subject01_140414005 [(np.float64(0.96), 0, 0), (np.float64(0.56), 0, 10), (np.float64(0.55), 0, 10), (np.float64(0.53), 0, 10), (np.float64(0.35), 0, 10), (np.float64(0.37), 0, 10), (np.float64(0.36), 0, 0), (np.float64(0.41), 0, 0), (np.float64(0.66), -1, 0), (np.float64(0.65), 0, 1)]
Subject01_140414006 [(np.float64(0.56), 0, 10), (np.float64(0.55), 0, 10), (np.float64(0.53), 0, 10), (np.float64(0.36), 0, 10), (np.float64(0.37), 0, 10), (np.float64(0.36), 0, 10), (np.float64(0.4), 0, 10), (np.float64(0.66), 0, 0), (np.float64(0.67), 0, -1)]
Subject02_051114003 [(np.float64(0.98), 0, 0), (np.float64(0.98), 0, 1), (np.float64(0.29), 0, -9), (np.float64(0.27), 0, -9), (np.float64(0.26), 0, -10), (np.float64(0.3), 0, -9), (np.float64(0.3), 0, -10), (np.float64(0.29), 0, -10)]
Subject02_051114004 [(np.float64(0.99), 0, 0), (np.float64(0.3), 0, -10), (np.float64(0.28), 0, -10), (np.float64(0.27), 0, -10), (np.float64(0.32), 0, -10), (np.float64(0.31), 0, -10), (np.float64(0.29), 0, -9)]
Subject02_051114005 [(np.float64(0.3), 0, -9), (np.float64(0.3), 0, -10), (np.float64(0.27), 0, -10), (np.float64(0.31), 0, -9), (np.float64(0.3), 0, -10), (np.float64(0.28), 0, -10)]
Subject03a_131114004 [(np.float64(0.96), 0, 0), (np.float64(0.91), 1, 1), (np.float64(0.91), 0, 1), (np.float64(0.26), 0, -10), (np.float64(0.28), 0, -10)]
Subject03a_131114005 [(np.float64(0.93), 0, 1), (np.float64(0.93), 0, 1), (np.float64(0.27), 0, 0), (np.float64(0.27), 0, -10)]
Subject03b_131114009 [(np.float64(0.96), 0, 0), (np.float64(0.28), 0, 0), (np.float64(0.29), 0, 0)]
Subject03b_131114010 [(np.float64(0.31)
[... 7 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p entries/soda-2019 && cd entries/soda-2019
cat > entry.yaml <<'E'
schema_version: 1
name: soda-2019
type: reproduction
title: Granular layer excitation in IB2 KO mice (Soda et al. 2019)
description: Establishes what can be tested of Soda et al. (2019) on EBRAINS dataset 4B2J-MWG, which
  holds twelve voltage-sensitive dye recordings of cerebellar slices from four mice. It decodes the
  camera files, checks them against the data descriptor, and shows why no claim of the paper can be
  tested. The files name no genotype, drug or plasticity protocol, and there are no patch-clamp
  recordings.
license: Apache-2.0
notebooks:
- path: reproduce_soda_2019.ipynb
  title: What EBRAINS 4B2J-MWG can test of Soda et al. (2019)
  runtime_minutes: 2
helpers:
- vsdi.py
related:
- id: ebrains:4b2j-mwg/v1
  relation: uses_data
- id: doi:10.1523/jneurosci.1985-18.2019
  relation: reproduces
E
printf 'aiohttp\nfsspec\nmatplotlib\nnumpy\npandas\npypdf\nrequests\nscipy\n' > requirements.in
cat > vsdi.py <<'E'
"""Load the MiCAM01 `.dml` recordings of EBRAINS 4B2J-MWG and make the maps of Soda et al. (2019).

The `.dml` layout is documented neither in the dataset nor in the paper. It was read off the bytes:
682 blocks of 64 x 96 little-endian 16-bit integers. Block 0 is a background image, stored with an
offset of -8188; blocks 1 to 681 are difference images. Row 0 of a block repeats the header, and the
first columns are not image: column 0 holds a trace with one brief excursion, column 2 the
block number. The scale between the difference images and the background is not known.

Where each parameter comes from:
- FRAME_MS: Methods, voltage-sensitive dye imaging, "Full-frame image acquisition was performed at 0.5 kHz".
- PIXEL_UM: same section, "The final pixel size was 4.5 x 4.5 um with a 20x objective".
- F0_MS: same section, background fluorescence "sampled for 50 ms before triggering electrical stimulation".
- 3 x 3 filters: Methods, VSDi data analysis, "a cubic filter (3 x 3) and a spatial filter (3 x 3)".
  Their kernels are not given; a 3 x 3 spatial mean and a 3-frame mean are assumed here.
- Depolarization is taken as a fall of fluorescence, as is usual for Di-4-ANEPPS above 580 nm.
- IMAGE rows and columns, and the limit on background brightness: choices made here, to leave out the
  header, the side columns and the shadow of the electrode. They decide no outcome.
"""
import io
import json
import re
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor

import fsspec
import numpy as np
from scipy.ndimage import gaussian_filter, uniform_filter

DATASET, VERSION, DOI = "4b2j-mwg", "v1", "10.25493/4B2J-MWG"
KG_ID = "071117f4-3d05-400b-8e2a-696adb93346f"
BASE = f"https://data-proxy.ebrains.eu/api/v1/public/datasets/{KG_ID}"
SHAPE = (682, 64, 96)
IMAGE = (slice(2, 62), slice(14, 90))
OFFSET = 8188
FRAME_MS, PIXEL_UM, F0_MS = 2.0, 4.5, 50.0


def list_files():
    with urllib.request.urlopen(f"{BASE}?limit=500", timeout=60) as r:
        return json.load(r)["objects"]


def read(name):
    with fsspec.open(f"{BASE}/{urllib.parse.quote(name)}", "rb") as f:
        return f.read()


def descriptor_text():
    """Text of the dataset's data descriptor."""
    import pypdf
    return "\n".join(p.extract_text() for p in pypdf.PdfReader(io.BytesIO(read("HBP_DataDescriptor_VSD.pdf"))).pages)


def decode(path, raw):
    v = np.frombuffer(raw, "<i2").reshape(SHAPE)
    side = v[1:, 1:63, 0].astype(int)
    frames, _ = np.nonzero(np.abs(side) > 1000)
    label = re.search(r"Subject(\d+[ab]?)_(\d{6})(\d{3})", path.split("/")[-1])
    clock = re.search(rb"\d\d:\d\d:\d\d", raw[:192]).group().decode()
    h, m, s = map(int, clock.split(":"))
    return {"path": path, "name": f"S{label[1]}-{label[3]}", "slice": f"S{label[1]}", "date": label[2],
            "clock": clock, "minute": h * 60 + m + s / 60, "header": v[0, 0, :66].copy(),
            "background": v[0][IMAGE].astype(float) + OFFSET, "diff": v[1:][(slice(None), *IMAGE)].astype(np.float32),
            "marker_frames": sorted(set((frames + 1).tolist()))}


def load_all():
    """Every recording, in path order, streamed into memory (about 8 MB each)."""
    paths = sorted(o["name"] for o in list_files() if o["name"].endswith(".dml"))
    with ThreadPoolExecutor(4) as pool:
        return [decode(p, raw) for p, raw in zip(paths, pool.map(read, paths))]


def depolarization(rec, onset):
    """Fall of fluorescence over the background image, filtered, minus the 50 ms before `onset` (a frame)."""
    x = -rec["diff"] / rec["background"]
    n0 = int(F0_MS / FRAME_MS)
    x = x - x[onset - 1 - n0:onset - 1].mean(0)
    return uniform_filter(x, 3)


def mask(rec):
    return rec["background"] > 0.4 * np.percentile(rec["background"], 99)


def peak_map(rec, onset, last=None):
    """Largest depolarization per pixel from `onset` to `last` (default: the end of the sweep, the claims
    file's PEAK assumption)."""
    return depolarization(rec, onset)[onset - 1:last].max(0)


def balance(control, drug, ok):
    """(E - I)/E, cut at -1 and 1. E is the control peak map, I the drug map minus the control map, each
    over its maximum; where E is not positive the sign of E - I (criterion of fig3ab-wt-center-surround)."""
    e = control / control[ok].max()
    i = drug - control
    i = i / i[ok].max()
    b = np.where(e > 0, (e - i) / np.where(e > 0, e, 1), np.sign(e - i))
    return np.where(ok, np.clip(b, -1, 1), np.nan)


def centre(m, ok):
    return np.unravel_index(np.argmax(np.where(ok, m, -np.inf)), m.shape)


def radial(m, c, edges):
    """Mean of a map in rings around `c`; `edges` in um."""
    y, x = np.indices(m.shape)
    r = np.hypot(y - c[0], x - c[1]) * PIXEL_UM
    return np.array([np.nanmean(m[(r >= a) & (r < b)]) if np.isfinite(m[(r >= a) & (r < b)]).any() else np.nan
                     for a, b in zip(edges[:-1], edges[1:])])


def texture(rec, low=1.0, high=5.0):
    """Fine structure of the background image: log brightness, band-passed."""
    b = np.log(rec["background"] + 200)
    return gaussian_filter(b, low) - gaussian_filter(b, high)


def best_match(a, b, m=8):
    """Largest correlation of two images over shifts of up to `m` pixels, with the shift."""
    h, w = a.shape
    best = (-2.0, 0, 0)
    for dy in range(-m, m + 1):
        for dx in range(-m, m + 1):
            p = a[max(0, dy):h + min(0, dy), max(0, dx):w + min(0, dx)]
            q = b[max(0, -dy):h + min(0, -dy), max(0, -dx):w + min(0, -dx)]
            best = max(best, (float(np.corrcoef(p.ravel(), q.ravel())[0, 1]), dy, dx))
    return best
E
cat > $TMPDIR/v/t.py <<'E'
import sys; sys.path.insert(0,'entries/soda-2019')
import vsdi,numpy as np,itertools,time,resource
t=time.time();R=vsdi.load_all();print(time.time()-t)
np.set_printoptions(precision=2,suppress=True,linewidth=200)
for nm,reg,lo,hi in [('left',(slice(0,60),slice(0,50)),1,5),('above line, fine',(slice(0,24),slice(0,30)),1,3),('below',(slice(38,56),slice(0,22)),1,3)]:
    T=[vsdi.texture(r,lo,hi)[reg] for r in R]; G={'within':[],'3a3b':[],'between':[]}
    for i,j in itertools.combinations(range(12),2):
        a,b=R[i]['slice'],R[j]['slice']; k='within' if a==b else '3a3b' if {a,b}=={'S03a','S03b'} else 'between'
        G[k].append(vsdi.best_match(T[i],T[j],5)[0])
    print(nm,{k:(round(min(v),2),round(max(v),2)) for k,v in G.items()})
print([r['mask'] if 0 else vsdi.mask(r).mean().round(2) for r in R],[r['marker_frames'] for r in R])
ED=np.arange(0,46,5.)
onset=86
for last in (None,136):
    P={r['name']:vsdi.peak_map(r,onset,last) for r in R}; N={r['name']:vsdi.peak_map(r,26,76) for r in R}
    for r in R: ok=vsdi.mask(r); print(r['name'],last,'peak evoked med %.4f  pre med %.4f'%(np.median(P[r['name']][ok]),np.median(N[r['name']][ok])))
    for a,b in itertools.permutations(R,2):
        if a['slice']!=b['slice'] : continue
        ok=vsdi.mask(a)&vsdi.mask(b); B=vsdi.balance(P[a['name']],P[b['name']],ok); c=vsdi.centre(P[a['name']],ok); print(a['name'],b['name'],c,vsdi.radial(B,c,ED),'pos area %.2f'%(B[ok]>0).mean())
print(time.time()-t, resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
E
cd ../..; . $TMPDIR/v/.venv/bin/activate; time timeout 240 python $TMPDIR/v/t.py
```

```
10.304905652999878
left {'within': (0.96, 0.99), '3a3b': (0.91, 0.93), 'between': (0.18, 0.67)}
above line, fine {'within': (0.86, 0.96), '3a3b': (0.82, 0.88), 'between': (0.28, 0.78)}
below {'within': (0.45, 0.83), '3a3b': (0.73, 0.77), 'between': (0.09, 0.59)}
[np.float64(0.84), np.float64(0.84), np.float64(0.85), np.float64(0.94), np.float64(0.94), np.float64(0.94), np.float64(0.99), np.float64(1.0), np.float64(1.0), np.float64(1.0), np.float64(1.0), np.float64(1.0)] [[50], [50], [50], [50], [50], [50], [50], [50], [50], [50], [50], [50]]
S01-004 None peak evoked med 0.0392  pre med 0.0215
S01-005 None peak evoked med 0.0410  pre med 0.0252
S01-006 None peak evoked med 0.0428  pre med 0.0168
S02-003 None peak evoked med 0.0366  pre med 0.0214
S02-004 None peak evoked med 0.0364  pre med 0.0196
S02-005 None peak evoked med 0.0343  pre med 0.0221
S03a-004 None peak evoked med 0.0384  pre med 0.0202
S03a-005 None peak evoked med 0.0387  pre med 0.0252
S03b-009 None peak evoked med 0.0358  pre med 0.0221
S03b-010 None peak evoked med 0.0322  pre med 0.0214
S04-004 None peak evoked med 0.0437  pre med 0.0215
S04-005 None peak evoked med 0.0394  pre med 0.0228
S01-004 S01-005 (np.int64(59), np.int64(26)) [1.   0.82 0.41 0.63 0.37 0.32 0.43 0.66 0.55] pos area 0.89
S01-004 S01-006 (np.int64(59), np.int64(26)) [1.   0.81 0.8  0.86 0.51 0.68 0.81 0.88 0.7 ] pos area 0.89
S01-005 S01-004 (np.int64(59), np.int64(35)) [1.   0.99 0.9  0.88 0.95 0.94 0.84 0.92 0.88] pos area 0.97
[... 50 more lines not kept]
```

**Agent calls Bash**

```bash
sed -i 's/IMAGE = (slice(2, 62), slice(14, 90))/IMAGE = (slice(5, 57), slice(14, 90))/' entries/soda-2019/vsdi.py
cat > $TMPDIR/v/build.py <<'E'
import nbformat as nbf, yaml, sys
claims=[c['id'] for c in yaml.safe_load(open('claims/soda-2019.yaml'))['claims']]
fig34=[c for c in claims if c.startswith(('fig3','fig4'))]; fig9=[c for c in claims if c.startswith('fig9')]
pc=[c for c in claims if c not in fig34+fig9]
assert len(claims)==len(pc)+len(fig34)+len(fig9)
C=[]
def md(s): C.append(nbf.v4.new_markdown_cell(s.strip()))
def code(s,*t): C.append(nbf.v4.new_code_cell(s.strip(),metadata={'tags':list(t)} if t else {}))
rows='\n'.join(f'| {c} | blocked: {"data missing" if c in pc+fig9 else "metadata insufficient"} |' for c in claims)
md(f'''
# What EBRAINS 4B2J-MWG can test of Soda et al. (2019)

**Paper.** Soda T, Mapelli L, Locatelli F, Botta L, Goldfarb M, Prestori F, D'Angelo E (2019).
Hyperexcitability and Hyperplasticity Disrupt Cerebellar Signal Transfer in the IB2 KO Mouse Model of
Autism. *J Neurosci* 39(13):2383-2397.
[doi:10.1523/jneurosci.1985-18.2019](https://doi.org/10.1523/jneurosci.1985-18.2019). The claims file
`claims/soda-2019.yaml` was written from the version of record.

**Dataset.** [EBRAINS 4B2J-MWG](https://doi.org/10.25493/4B2J-MWG), version v1. The paper cites no
dataset; v1 is the only published version in the registry's list, so it is the one pinned.

**What it holds.** Twelve voltage-sensitive dye recordings from four mice: the technique of Figures 3, 4
and 9. It holds no patch-clamp recordings (Table 1, Figures 1, 2 and 5 to 8). No file says which genotype,
drug or plasticity protocol it was made under.

**No claim could be tested.** This notebook shows why, and what a user of the files needs to know. One
exploratory section makes the paper's excitation/inhibition maps under every assignment of the missing
drug labels, to ask whether the recordings could settle the labels by themselves. No random numbers are
drawn.

| Claim | Status |
|---|---|
{rows}
''')
code('''
import itertools
import re
import time

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

import vsdi

pd.set_option("display.width", 200)
pd.set_option("display.max_columns", 30)
started = time.time()
recs = vsdi.load_all()
print(f"streamed {len(recs)} recordings of EBRAINS {vsdi.DATASET} {vsdi.VERSION} in {time.time() - started:.0f} s")
''')
md('## Data check')
code('''
files = vsdi.list_files()
print("Files by extension:", pd.Series([f["name"].rsplit(".", 1)[-1] if f["bytes"] else "(empty folder object)" for f in files]).value_counts().to_dict())
info = pd.DataFrame([{"recording": r["name"], "date (ddmmyy)": r["date"], "clock": r["clock"],
                      "blocks x rows x cols": "x".join(map(str, vsdi.SHAPE)),
                      "background median": np.median(r["background"]), "diff min": r["diff"].min(), "diff max": r["diff"].max(),
                      "diff SD": r["diff"].std(), "marker frame": r["marker_frames"]} for r in recs])
print(info.round(0).to_string(index=False))
print("\\nMice:", len({r["date"] for r in recs}), " folders labelled as slices:", len({r["slice"] for r in recs}), " recordings:", len(recs))
print(f"Sweep length at {vsdi.FRAME_MS} ms per frame: {(vsdi.SHAPE[0] - 1) * vsdi.FRAME_MS:.0f} ms")
c = np.corrcoef([r["diff"][:300, ::3, ::3].ravel() for r in recs])
print("Largest correlation between the traces of two recordings (a copy would give 1):", round(np.max(c - np.eye(len(recs))), 3))

fig, ax = plt.subplots(3, 4, figsize=(14, 8))
t = np.arange(1, vsdi.SHAPE[0]) * vsdi.FRAME_MS
lo = hi = 0
for a, r in zip(ax.flat, recs):
    y = 100 * depol if (depol := -(r["diff"] / r["background"]).mean((1, 2))) is None else -100 * (r["diff"] / r["background"]).mean((1, 2))
    y = y - y[:80].mean(); lo, hi = min(lo, y.min()), max(hi, y.max())
    a.plot(t, y, lw=0.6); a.axvline(100, color="k", lw=0.6, ls=":"); a.set_title(r["name"], fontsize=9); a.set_ylim(-3, 5)
fig.supxlabel("time in sweep (ms); dotted: marker"); fig.supylabel("mean fall of fluorescence (% of background, scale not calibrated)")
fig.tight_layout(); plt.show()
print(f"Range of the plotted traces: {lo:.2f} to {hi:.2f}; axes -3 to 5")
'''.replace('100 * depol if (depol := -(r["diff"] / r["background"]).mean((1, 2))) is None else ',''),'sanity')
md('''
The files decode as 682 blocks of 64 x 96 values: a background image and 681 difference images. No two
recordings are copies. Every recording shows a brief fall of fluorescence, the sign expected for a
depolarization with this dye, at the same time in the sweep. The descriptor and the paper agree on the
objective, the pixel size, the dye, the slice thickness and the temperature, so the recordings are consistent with the
paper's method; nothing in them shows that they are recordings the paper used.
''')
md('## Finding: the files do not say what was recorded')
code('''
text = " ".join(vsdi.descriptor_text().split())
for word in ("protocol applied", "Sv129", "single-pulse"):
    i = text.find(word); print(f"descriptor, '{word}': ...{text[max(0, i - 90):i + 110]}...\\n")
print("words found in the descriptor or any file path:")
paths = " ".join(r["path"] for r in recs)
for w in ("IB2", "KO", "knock", "wild", "WT", "gabazine", "SR95531", "APV", "HFS", "plasticity", "LTP"):
    print(f"  {w:10s} descriptor {bool(re.search(chr(92) + 'b' + w, text))!s:6} paths {w in paths}")
print("\\nfile names:"); print("\\n".join("  " + r["path"].split("/")[-1] for r in recs))
h = np.array([r["header"] for r in recs])
print("\\nheader words that differ between recordings (26 to 57 hold the file name, 58 to 61 the clock):",
      np.flatnonzero((h != h[0]).any(0)).tolist())
print("header word 16 by recording:", dict(zip([r["name"] for r in recs], h[:, 16].tolist())))
''','finding-no-condition-labels')
md('''
The descriptor says "the protocol applied in each case is indicated in the filename". The file names hold a
subject, a date and a running number, and no protocol. The descriptor names one strain, Sv129, and no
genotype, drug or plasticity induction. In the headers only the name, the clock and one undocumented word
differ, and that word is the same for every recording of a day.
''')
md('## Finding: the two "slices" of Subject 03 show the same tissue')
code('''
# Fine structure of the background images, left of the electrode, matched over shifts of up to 5 pixels.
regions = {"left 50 columns": ((slice(0, 52), slice(0, 50)), 5.0), "upper left, finer scale": ((slice(0, 21), slice(0, 30)), 3.0)}
for label, (region, high) in regions.items():
    tex = {r["name"]: vsdi.texture(r, 1.0, high)[region] for r in recs}
    groups = {"same folder": [], "Subject03a against 03b": [], "different mice": []}
    for a, b in itertools.combinations(recs, 2):
        key = "same folder" if a["slice"] == b["slice"] else "Subject03a against 03b" if a["date"] == b["date"] else "different mice"
        groups[key].append((*vsdi.best_match(tex[a["name"]], tex[b["name"]], 5), a["name"], b["name"]))
    print(label)
    for key, v in groups.items():
        rs = [x[0] for x in v]
        print(f"  {key:24s} pairs {len(v):2d}  r {min(rs):.2f} to {max(rs):.2f}")
    print("   ", [(x[3], x[4], round(x[0], 2), f"shift {x[1]},{x[2]} px") for x in groups["Subject03a against 03b"]])

fig, ax = plt.subplots(2, 5, figsize=(16, 5))
for k, name in enumerate(("S01-004", "S02-003", "S03a-005", "S03b-009", "S04-004")):
    r = next(x for x in recs if x["name"] == name); z = vsdi.texture(r)
    ax[0, k].imshow(r["background"], cmap="gray"); ax[0, k].set_title(name); ax[1, k].imshow(z, cmap="gray", vmin=-0.05, vmax=0.05)
    print(name, "texture range", z.min().round(2), z.max().round(2), "; share outside the grey scale", (np.abs(z) > 0.05).mean().round(2))
fig.tight_layout(); plt.show()
''','finding-same-slice')
md('''
The background images of `Subject03a ... slice1` and `Subject03b ... slice2` match within one pixel
(4.5 um), with correlations as high as those of recordings from one folder and above every pair from
different mice. Only the electrode has moved. Two slices do not share fine structure and
position in the field in this way, so the two folders show one slice, recorded twice. The dataset then has
four distinct slices, not five.
''')
md('## Finding: no documented plasticity recording')
code('''
rows = []
for a, b in itertools.combinations(recs, 2):
    if a["date"] == b["date"]:
        rows.append({"first": a["name"], "second": b["name"], "start to start (min)": round(b["minute"] - a["minute"], 1),
                     "same folder": a["slice"] == b["slice"]})
gaps = pd.DataFrame(rows); print(gaps.to_string(index=False))
print("longest interval within a folder:", gaps[gaps["same folder"]]["start to start (min)"].max(), "min; the paper compares before with 30 min after HFS")
''','finding-no-plasticity')
md('''
Within a folder no two recordings are 30 minutes apart, the interval of Figure 9. Only the two folders of
Subject 03, which show one slice, span such a time. The descriptor describes single-pulse stimulation and
no induction, so nothing says that plasticity was induced between them.
''')
md('## Finding: the file format, the time of the stimulus and the filtering are not described')
code('''
rows = []
for r in recs:
    y = -r["diff"].mean((1, 2)); y = y - y[:80].mean(); sd = y[:80].std()
    s = np.convolve(y, np.ones(5) / 5, "valid"); on = np.flatnonzero(s[80:] > 4 * sd / np.sqrt(5))
    onset = 81 + on[0] + 2 if len(on) else np.nan
    n = r["diff"][:80] - r["diff"][:80].mean(0); v = (n ** 2).mean()
    rows.append({"recording": r["name"], "marker frame": r["marker_frames"][0], "response frame": onset,
                 "delay (ms)": (onset - r["marker_frames"][0]) * vsdi.FRAME_MS,
                 "noise r, 1 px across": (n[:, :, 1:] * n[:, :, :-1]).mean() / v, "2 px across": (n[:, :, 2:] * n[:, :, :-2]).mean() / v,
                 "1 px down": (n[:, 1:] * n[:, :-1]).mean() / v, "1 frame": (n[1:] * n[:-1]).mean() / v})
timing = pd.DataFrame(rows); print(timing.round(2).to_string(index=False))
print("noise SD of one pixel and frame, as % of the background if both had one scale:",
      round(100 * np.median([(r["diff"][:80].std(0) / r["background"]).mean() for r in recs]), 1))
print("header words 24 to 25 and 39 to 53, not described:", recs[0]["header"][24:30].tolist())
print("A 3 x 3 mean filter gives white noise a correlation of 0.67 at 1 px and 0.33 at 2 px, across and down.")
''','finding-format')
md('''
The `.dml` files belong to the camera's own software, and neither the descriptor nor the paper gives the layout or the
scale from stored values to Delta F/F0. A trace beside the image has one brief excursion at frame 50, and the
response starts tens of milliseconds later, far beyond the latency of a mossy fiber response; what the excursion marks and
when the stimulus was given are not stated. The descriptor says the data were filtered with 3 x 3 cubic and
spatial filters. The noise is correlated across columns as after a 3-pixel mean, and hardly down rows or
between frames, so a 3 x 3 spatial filter is not in the stored values.
''')
md('''
## Exploration: could the recordings settle the missing drug labels?

fig3ab-wt-center-surround needs one recording before and one after gabazine in the same slice. The files do
not say which, if any, are. Below, each ordered pair within a folder is taken in turn as "control, then
gabazine", and the balance (E - I)/E is made as the claim's criterion says: peak maps, both maps over their
maximum, values cut at -1 and 1, centered on the control peak. Reading (e), the mean over all directions, is
used, as the direction of the mossy fiber bundle is not recorded. The peak is searched from the response
onset to the end of the sweep (the claims file's assumption) and, as a variant, over 100 ms. If the reversed
order gives as good a Mexican hat as the recorded one, the data cannot tell the conditions apart. No outcome
rests on this.
''')
code('''
ONSET = int(timing["response frame"].median()) - 1
edges = np.arange(0, 41, 5.0)
print("onset frame used:", ONSET, "; rings (um):", edges.tolist())
for label, last in (("to the end of the sweep", None), ("first 100 ms", ONSET + 49)):
    peaks = {r["name"]: vsdi.peak_map(r, ONSET, last) for r in recs}
    width = (last or vsdi.SHAPE[0] - 1) - ONSET + 1
    print(f"\\n=== peak searched {label} ({width} frames)")
    if last:
        quiet = {r["name"]: vsdi.peak_map(r, 26, 75) for r in recs}
        ratio = [np.median(quiet[r["name"]][vsdi.mask(r)]) / np.median(peaks[r["name"]][vsdi.mask(r)]) for r in recs]
        print(f"median pixel's peak in 100 ms before the response, over its evoked peak: {min(ratio):.2f} to {max(ratio):.2f}")
    prof = {"recorded order": [], "reversed order": []}
    for a, b in itertools.permutations(recs, 2):
        if a["slice"] != b["slice"]:
            continue
        ok = vsdi.mask(a) & vsdi.mask(b)
        bal = vsdi.balance(peaks[a["name"]], peaks[b["name"]], ok)
        p = vsdi.radial(bal, vsdi.centre(peaks[a["name"]], ok), edges)
        order = "recorded order" if a["minute"] < b["minute"] else "reversed order"
        prof[order].append(p)
        print(f"{a['name']:>9s} then {b['name']:<9s} {order:15s} rings {np.round(p, 2)}  below zero within 30 um: {bool(np.nanmin(p[:6]) < 0)}  "
              f"excitation area {100 * (bal[ok] > 0).mean():.0f}%")
    for order, v in prof.items():
        m = np.nanmean(v, 0)
        print(f"mean, {order}: {np.round(m, 2)}  pairs below zero within 30 um: {sum(np.nanmin(p[:6]) < 0 for p in v)} of {len(v)}")
print("\\nMean response over the field, first 40 ms, % of background (uncalibrated):")
print({r["name"]: round(100 * float(vsdi.depolarization(r, ONSET)[ONSET - 1:ONSET + 19].mean()), 2) for r in recs})
''','exploration-ei-balance')
md('''__EI__''')
md('''
## Summary

| Claims | Outcome |
|---|---|
| Table 1, Figures 1, 2 and 5 to 8 ('''+str(len(pc))+''' claims) | blocked: data missing (no patch-clamp recordings) |
| Figures 3 and 4 ('''+str(len(fig34))+''' claims) | blocked: metadata insufficient (no genotype or drug labels) |
| Figure 9 ('''+str(len(fig9))+''' claims) | blocked: data missing (no recordings before and after HFS) |

**Why Figures 3 and 4 could not be tested in part.** They compare recordings before and after a drug in five
WT and five IB2 KO slices. The dataset has at most five slices, four once Subject 03 is counted once, so it
cannot hold the paper's sets even if labels were supplied. With labels, single-genotype results such as the WT center/surround
map could be tried on it.

**What was found about the dataset.**

- The file names do not hold the protocol the descriptor says they hold, and no file or document gives
  genotype, drug or induction.
- The two "slices" of Subject 03 show the same tissue.
- The patch-clamp data and the HFS recordings of the paper are not in it.
- The file format, its scale and the time of the stimulus are not described, and the stored values do not
  look filtered as the descriptor says.

**What would make the claims testable.** For each recording: genotype, drug, stimulation protocol, time
from HFS, the stimulus frame, the direction of the mossy fiber bundle and an outline of the granular layer.
''')
nb=nbf.v4.new_notebook(cells=C,metadata={'kernelspec':{'display_name':'Python 3','language':'python','name':'python3'}})
for i,c in enumerate(nb.cells): c['id']=f'cell-{i:02d}'
nbf.write(nb,'entries/soda-2019/reproduce_soda_2019.ipynb')
print(len(pc),len(fig34),len(fig9))
E
. $TMPDIR/v/.venv/bin/activate; uv pip install -q nbformat pyyaml jsonschema; python $TMPDIR/v/build.py
python - <<'E' > $TMPDIR/v/run.py
import nbformat
print("import sys;sys.path.insert(0,'entries/soda-2019');import matplotlib;matplotlib.use('Agg')")
for c in nbformat.read('entries/soda-2019/reproduce_soda_2019.ipynb',4).cells:
    if c.cell_type=='code': print("print('#####',%r)"%c.metadata.get('tags')); print(c.source)
E
time timeout 240 python $TMPDIR/v/run.py; date -u
```

```
24 7 7
##### None
streamed 12 recordings of EBRAINS 4b2j-mwg v1 in 11 s
##### ['sanity']
Files by extension: {'dml': 12, '(empty folder object)': 6, 'pdf': 2}
recording date (ddmmyy)    clock blocks x rows x cols  background median  diff min  diff max  diff SD marker frame
  S01-004        140414 15:43:39            682x64x96             8652.0   -2576.0    5502.0    499.0         [50]
  S01-005        140414 15:50:26            682x64x96             8752.0   -2536.0    4362.0    506.0         [50]
  S01-006        140414 15:56:52            682x64x96             8912.0   -2408.0    4990.0    511.0         [50]
  S02-003        051114 15:28:27            682x64x96            10263.0   -2438.0    2198.0    498.0         [50]
  S02-004        051114 15:34:29            682x64x96            10380.0   -2630.0    2602.0    512.0         [50]
  S02-005        051114 15:41:19            682x64x96            10448.0   -2534.0    2360.0    505.0         [50]
 S03a-004        131114 15:45:32            682x64x96            10343.0   -2510.0    2480.0    504.0         [50]
 S03a-005        131114 15:51:46            682x64x96            10382.0   -2506.0    2606.0    502.0         [50]
 S03b-009        131114 16:19:29            682x64x96            10508.0   -2540.0    2630.0    509.0         [50]
 S03b-010        131114 16:26:35            682x64x96            10534.0   -2464.0    2284.0    509.0         [50]
  S04-004        141114 15:33:34            682x64x96            10026.0   -2618.0    2430.0    495.0         [50]
  S04-005        141114 15:40:04            682x64x96            10058.0   -2644.0    2786.0    507.0         [50]

Mice: 4  folders labelled as slices: 5  recordings: 12
[... 143 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/v/patch.py <<'E'
import os
p=os.environ['TMPDIR']+'/v/build.py'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r('"upper left, finer scale": ((slice(0, 21), slice(0, 30)), 3.0)}','"upper left, finer scale": ((slice(0, 21), slice(0, 30)), 3.0),\n           "lower left, finer scale": ((slice(35, 52), slice(0, 22)), 3.0)}')
r('''match within one pixel
(4.5 um), with correlations as high as those of recordings from one folder and above every pair from
different mice. Only the electrode has moved. Two slices do not share fine structure and
position in the field in this way, so the two folders show one slice, recorded twice. The dataset then has
four distinct slices, not five.''','''match with almost
no shift. Over the left 50 columns their correlations are far above those of every pair from different mice
and just below those of recordings from one folder. In the two smaller regions at a finer scale they are again
high, though there the best pairs from different mice come close, or overlap in the upper left, where a pattern of the camera or the
light may be shared. The electrode shadow differs. A second slice would not be expected to lie in the field
in the same place with the same structure, so the two folders appear to hold one slice, recorded twice. The
images alone do not prove it. If so, the dataset has four distinct slices, not five.''')
r('on = np.flatnonzero(s[80:] > 4 * sd / np.sqrt(5))','on = np.flatnonzero(s[80:] > 3 * sd / np.sqrt(5))')
r('timing = pd.DataFrame(rows);','# response frame: the first 5-frame mean after frame 80 above 3 standard errors of the first 80 frames (a choice made here)\ntiming = pd.DataFrame(rows);')
r("(200,","(200,") if False else None
r('four once Subject 03 is counted once','four if the two folders of Subject 03 hold one slice')
r('- The two "slices" of Subject 03 show the same tissue.','- The two "slices" of Subject 03 appear to be one slice.')
r('show the same tissue\')','appear to be one slice\')')
r('span such a time','span about such a time')
r('Subject 03, which show one slice,','Subject 03, which appear to hold one slice,')
r('__EI__','''Whichever recording is taken as the one in gabazine, the balance stays positive around the center in almost
every pair. An averaged Mexican hat appears in neither order, and the orders look alike. The peak of a single pixel
is in large part noise: in 100 ms before the response the median pixel already reaches about half or more of
its evoked peak. The recordings therefore cannot supply the missing labels, and this says nothing against the
paper's result, since no pair is known to be a gabazine experiment.''')
open(p,'w').write(s)
E
. $TMPDIR/v/.venv/bin/activate; python $TMPDIR/v/patch.py && python $TMPDIR/v/build.py
cat > entries/soda-2019/README.md <<'E'
# Soda et al. (2019) on EBRAINS 4B2J-MWG

Establishes what can be tested of [Soda et al. (2019)](https://doi.org/10.1523/jneurosci.1985-18.2019)
on [EBRAINS 4B2J-MWG](https://doi.org/10.25493/4B2J-MWG) (v1), which holds twelve voltage-sensitive dye
recordings of cerebellar slices from four mice. No claim could be tested.

| Claims | Outcome |
|---|---|
| Table 1, Figures 1, 2 and 5 to 8: patch clamp (24 claims) | Blocked: data missing |
| Figures 3 and 4: excitation, inhibition and NMDA maps (7 claims) | Blocked: metadata insufficient |
| Figure 9: plasticity maps (7 claims) | Blocked: data missing |

The files do not say which genotype, drug or stimulation protocol each recording was made under, although
the data descriptor says the file name gives the protocol. The two folders for "slice1" and "slice2" of
Subject 03 appear to hold one slice.

Checks made: no recording is a copy of another; all twelve have the same shape and an evoked response at
about the same time in the sweep; the descriptor's objective, pixel size, dye, slice thickness and
temperature agree with the paper's Methods.

- `reproduce_soda_2019.ipynb`: the checks, a cell for each problem found, and an exploration that makes the
  paper's excitation/inhibition maps under every assignment of the missing drug labels. It takes under a minute.
- `vsdi.py`: streams and decodes the camera's `.dml` files and makes peak maps and balance maps. Its
  docstring gives the file layout, which the dataset does not document.

The attempt record is [`attempts/soda-2019-01.yaml`](../../attempts/soda-2019-01.yaml).
E
(time python tools/entry.py lock entries/soda-2019) 2>&1 | tail -8
which python; git -C . status --short | grep -v '^?? \.'
```

```
24 7 7
wrote soda-2019/requirements.lock.txt (Python 3.13, with hashes)

real	0m0.273s
user	0m0.199s
sys	0m0.068s
/tmp/claude-1001/v/.venv/bin/python
?? entries/soda-2019/
?? scripts
```

**Agent calls Bash**

```bash
grep -n "requirements\|uv run\|dependencies" README.md docs/pipeline.md .github/workflows/attempt.yml 2>/dev/null | head; sed -n 1,46p tools/entry.py
```

```
README.md:133:`requirements.in` listing its direct dependencies, and its notebooks, committed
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
[... 26 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/v/rec.py <<'E'
import yaml
cl=yaml.safe_load(open('claims/soda-2019.yaml'))['claims']; NB='reproduce_soda_2019.ipynb'
def out(i):
    o={'claim':i,'outcome':'blocked'}
    if i.startswith(('fig3','fig4')):
        drug='50 uM APV' if i.startswith('fig4') else 'gabazine'
        o.update(blocked_by='metadata_insufficient',notebook=NB,output='finding-no-condition-labels',
        notes=f'The test needs maps before and after {drug} in the same slice'+(' of WT mice' if i=='fig3ab-wt-center-surround' else ', in five WT and five IB2 KO slices')+
        '. The dataset holds two or three recordings per slice folder, but no file, header or document says which drug, if any, or which genotype a recording has. '
        'The descriptor says the file name gives the protocol, and it does not. '+
        ('Taking each ordered pair within a folder in turn as control and gabazine (cell exploration-ei-balance), the averaged profile has no inhibitory surround in either order, and the two orders look alike, so the recordings do not settle the labels. This is not evidence against the claim, as no pair is known to be a gabazine experiment. The direction of the mossy fiber bundle is not recorded either.'
         if i=='fig3ab-wt-center-surround' else
         'The data would also fall short with labels (data_missing), since there are at most five slices, four if the two folders of Subject 03 hold one slice, against the ten the comparison uses, and the descriptor names only Sv129 mice.'))
    elif i.startswith('fig9'):
        o.update(blocked_by='data_missing',notebook=NB,output='finding-no-plasticity',
        notes='The test needs maps before and 30 min after HFS in six WT and six IB2 KO slices. The descriptor mentions single-pulse stimulation only and no plasticity induction. Recordings in one folder start at most 13.2 min apart. The two folders of Subject 03, which appear to hold one slice, start 27.7 to 41.1 min apart, but nothing says HFS was given between them, and no genotype is given. No other public dataset with these recordings was found.')
    else:
        o.update(blocked_by='data_missing',
        notes='The claim rests on patch-clamp recordings of granule cells. The dataset holds only voltage-sensitive dye recordings (twelve .dml files and two PDFs). The paper names no deposit. A search of DataCite found no other dataset related to the paper, and none of the EBRAINS datasets of the same laboratory that it returned mentions IB2 mice in its description.')
    return o
F=[
dict(kind='metadata_insufficient',severity='major',notebook=NB,output='finding-no-condition-labels',statement='No recording says what it is. The data descriptor states that the protocol applied is indicated in the filename, but the names hold only a subject, a date and a running number. Neither the names, the file headers nor the descriptor gives genotype (the descriptor says only Sv129 mice), drug (control, gabazine, APV) or plasticity induction. The seven claims of Figures 3 and 4 cannot be tested for this reason. Question for the dataset\'s authors. For each of the twelve files, what were the genotype, the drug in the bath and the stimulation, and is it one of the recordings of the paper?'),
dict(kind='data_missing',severity='major',notebook=NB,output='finding-no-plasticity',statement='The dataset holds a small part of the paper\'s data at most. There are no patch-clamp recordings (Table 1, Figures 1, 2 and 5 to 8), and nothing is documented as recorded before and after HFS (Figure 9). The twelve dye recordings come from four mice and at most five slices, against ten slices in each of Figures 3 and 4 and twelve in Figure 9.'),
dict(kind='metadata_error',severity='major',notebook=NB,output='finding-same-slice',statement='The folders "Subject03a_13-11-14 slice1" and "Subject03b_13-11-14 slice2" appear to hold recordings of one slice. Their background images match with a shift of at most one pixel (4.5 um), with correlations of 0.89 to 0.93 over the part of the field away from the electrode, against 0.96 to 0.99 within a folder and at most 0.61 between mice. The images do not prove it, and in small regions at a finer scale the separation from other mice is smaller. Counting the folders as two slices would count one sample twice. Question for the dataset\'s authors. Are these two slices, or one slice recorded again after about half an hour?'),
dict(kind='metadata_insufficient',severity='major',notebook=NB,output='finding-format',statement='The recordings are in the camera\'s own .dml format, whose layout is not described in the dataset or the paper. The layout could be read off the bytes (a background image and 681 difference images of 64 x 96 values), but the scale that turns the stored differences into Delta F/F0 could not. Amplitudes are therefore in arbitrary units.'),
dict(kind='metadata_insufficient',severity='minor',notebook=NB,output='finding-format',statement='The time of the stimulus is not given. A trace stored beside the image has one brief excursion at frame 50 of every recording (100 ms at the paper\'s 0.5 kHz), while the evoked response starts near frame 86, about 70 ms later, too late for a response to a stimulus at the excursion. What the excursion marks is not stated. The onset of the response is visible and can be used in its place.'),
dict(kind='metadata_error',severity='minor',notebook=NB,output='finding-format',statement='The descriptor says the data were filtered with a cubic (3 x 3) and a spatial (3 x 3) filter. In the stored values the noise is correlated between neighboring columns (0.62 to 0.66), as after a 3-pixel mean, but hardly between rows (0.06 to 0.08) or frames (about 0), so a 3 x 3 spatial filter has not been applied to them.'),
dict(kind='paper_inconsistency',statement='Two p-values printed for Figure 9 do not follow from the printed means, SEMs and n = 6 per group with the two-sided unpaired t test the Methods name. LTD magnitude (-34.9 +/- 2.8 against -24.9 +/- 2.6%) gives p of about 0.026, not 0.0026, and LTP area (3.3 +/- 1.5 against 10.2 +/- 3.3%) gives about 0.09, not 0.047. The claims file notes both. No outcome here rests on them.'),
]
d=dict(schema_version=3,id='soda-2019-01',datasets=[dict(archive='ebrains',id='4b2j-mwg',version='v1',doi='10.25493/4B2J-MWG',relation='primary')],
 paper='doi:10.1523/jneurosci.1985-18.2019',date=__import__('datetime').date(2026,12,22),entry='soda-2019',
 provenance=dict(kind='agent',accountable=dict(name='CatalystNeuro'),agent=dict(harness='Claude Code',model='claude-opus-5-6',protocol='pilot-20'),
  runner=dict(platform='GitHub Actions',url='https://github.com/encorescience/encore-registry/actions/runs/50977363728')),
 outcomes=[out(c['id']) for c in cl],findings=F)
yaml.safe_dump(d,open('attempts/soda-2019-01.yaml','w'),sort_keys=False,width=100,allow_unicode=True)
from collections import Counter; print(Counter(o['blocked_by'] for o in d['outcomes']))
E
. $TMPDIR/v/.venv/bin/activate; python $TMPDIR/v/rec.py
time python tools/entry.py all entries/soda-2019 2>&1 | tail -25 && python tools/entry.py handover entries/soda-2019
python - <<'E'
import nbformat,glob
nb=nbformat.read('executed/soda-2019/reproduce_soda_2019.ipynb',4)
for c in nb.cells:
    if c.cell_type=='code' and (set(c.metadata.get('tags',[]))&{'finding-same-slice','finding-format','finding-no-plasticity','exploration-ei-balance'}):
        for o in c.outputs:
            t=o.get('text','') or ('[figure]' if 'data' in o else str(o)[:500]); print(c.metadata.tags, '\n'.join(l for l in t.splitlines() if ' then ' not in l))
E
ls -R executed/soda-2019 | head -20; grep -nE "—|\brather\b" entries/soda-2019/*.{md,py,yaml,ipynb} attempts/soda-2019-01.yaml; date -u
```

```
Counter({'data_missing': 31, 'metadata_insufficient': 7})
Installed kernelspec registry-soda-2019 in executed/soda-2019/.venv/share/jupyter/kernels/registry-soda-2019
0 error(s)
pass  reproduce_soda_2019.ipynb  (23 s)

real	0m34.851s
user	0m17.426s
sys	0m3.683s
wrote executed/soda-2019/handover
['finding-same-slice'] left 50 columns
  same folder              pairs  9  r 0.96 to 0.99
  Subject03a against 03b   pairs  4  r 0.89 to 0.93
  different mice           pairs 53  r 0.16 to 0.61
    [('S03a-004', 'S03b-009', 0.9, 'shift 1,1 px'), ('S03a-004', 'S03b-010', 0.89, 'shift 0,1 px'), ('S03a-005', 'S03b-009', 0.93, 'shift 0,0 px'), ('S03a-005', 'S03b-010', 0.92, 'shift 0,1 px')]
['finding-same-slice'] upper left, finer scale
  same folder              pairs  9  r 0.87 to 0.96
  Subject03a against 03b   pairs  4  r 0.79 to 0.84
  different mice           pairs 53  r 0.31 to 0.81
    [('S03a-004', 'S03b-009', 0.8, 'shift 0,1 px'), ('S03a-004', 'S03b-010', 0.79, 'shift 0,1 px'), ('S03a-005', 'S03b-009', 0.84, 'shift 0,1 px'), ('S03a-005', 'S03b-010', 0.82, 'shift 0,1 px')]
['finding-same-slice'] lower left, finer scale
[... 64 more lines not kept]
```

**Agent**

Everything passes. Two printed labels for header word positions are wrong, though, so I'll fix those and give the response onset as its true range, then do the final run.

**Agent calls Bash**

```bash
. $TMPDIR/v/.venv/bin/activate
sed -i 's/(26 to 57 hold the file name, 58 to 61 the clock)/(30 to 36 hold the file name, 58 to 61 the clock)/; s/header words 24 to 25 and 39 to 53, not described:/header words 24 to 28, not described:/; s/\["header"\]\[24:30\]/["header"][24:29]/' $TMPDIR/v/build.py
sed -i 's/starts near frame 86, about 70 ms later/starts at frames 83 to 87, 66 to 74 ms later/' $TMPDIR/v/rec.py
sed -i 's/runtime_minutes: 2/runtime_minutes: 1/' entries/soda-2019/entry.yaml
python $TMPDIR/v/build.py && python $TMPDIR/v/rec.py && python tools/entry.py all entries/soda-2019 2>&1 | tail -3 && python tools/entry.py handover entries/soda-2019
python - <<'E'
import nbformat
for c in nbformat.read('executed/soda-2019/reproduce_soda_2019.ipynb',4).cells:
    if 'finding-no-condition-labels' in c.metadata.get('tags',[]) or 'finding-format' in c.metadata.get('tags',[]): print(c.outputs[0]['text'][-420:])
E
git status --short | grep -E "soda|entries|attempts|claims|questions"; date -u
```

```
24 7 7
Counter({'data_missing': 31, 'metadata_insufficient': 7})
Installed kernelspec registry-soda-2019 in executed/soda-2019/.venv/share/jupyter/kernels/registry-soda-2019
0 error(s)
pass  reproduce_soda_2019.ipynb  (22 s)
wrote executed/soda-2019/handover
31114010A.dml
  VSD_Subject04_141114004A.dml
  VSD_Subject04_141114005A.dml

header words that differ between recordings (30 to 36 hold the file name, 58 to 61 the clock): [16, 30, 31, 33, 34, 58, 59, 60, 61]
header word 16 by recording: {'S01-004': 0, 'S01-005': 0, 'S01-006': 0, 'S02-003': 17, 'S02-004': 17, 'S02-005': 17, 'S03a-004': 32, 'S03a-005': 32, 'S03b-009': 32, 'S03b-010': 32, 'S04-004': 32, 'S04-005': 32}

    70.0                  0.65         0.30       0.06    -0.01
  S04-005            50              85        70.0                  0.66         0.32       0.07    -0.01
noise SD of one pixel and frame, as % of the background if both had one scale: 3.6
header words 24 to 28, not described: [464, 2000, 256, 2, 500]
A 3 x 3 mean filter gives white noise a correlation of 0.67 at 1 px and 0.33 at 2 px, across and down.

?? attempts/soda-2019-01.yaml
[... 2 more lines not kept]
```

**Agent**

# Soda et al. (2019) on EBRAINS 4B2J-MWG v1: attempt `soda-2019-01`

All 38 claims are blocked. The dataset holds 12 voltage-sensitive dye (VSD) recordings, and nothing says which genotype, drug or stimulation protocol each one had. The entry, attempt record and handover package are written, and the entry's checks pass with 0 errors. Nothing is committed.

## 1. Outcomes

| Claims | Outcome |
|---|---|
| `table1-*`, `fig1*`, `fig2*`, `fig5*` to `fig8*` (24, patch clamp) | Blocked, `data_missing` |
| `fig3ab-wt-center-surround`, `fig3c-core-diameter`, `fig3-weaker-surround-inhibition`, `fig3c-excitation-area`, `fig3b-stovepipe-shift`, `fig4-nmda-component-larger`, `fig4c-nmda-core-diameter` (7) | Blocked, `metadata_insufficient` |
| `fig9*` (7, plasticity maps) | Blocked, `data_missing` |

## 2. The dataset

- **No condition labels (major).** The descriptor says the filename gives the protocol, but it doesn't. The only strain named is Sv129.
- **Most of the paper's data are absent (major).** There are no patch-clamp recordings and no documented before/after HFS recordings. The files come from four mice and at most five slices; Figures 3 and 4 each need ten.
- **Subject 03 "slice1" and "slice2" appear to be one slice (major).** Their background images correlate at 0.89 to 0.93 with at most a 1-pixel shift, against at most 0.61 between mice. The images do not prove it.
- **Undocumented file format (major).** I worked out the `.dml` layout from the bytes, but not the ΔF/F0 scale.
- **Stimulus time and filtering (minor).** A marker sits 66 to 74 ms before the response, unexplained. The stored values do not show the 3 x 3 spatial filter the descriptor states.
- **The paper.** Two printed p-values for Figure 9 do not follow from its means and SEMs, as the claims file already notes.

I also made the Figure 3 excitation/inhibition maps with each recording of a pair in turn treated as the gabazine one. Neither order gave an averaged Mexican hat, so the data cannot supply the missing labels. This is not evidence against the paper.

**Assumptions:** no outcome rests on one. The exploratory maps assume filter kernels and a brightness mask, both stated in `vsdi.py`.

**Questions for the authors** (in the findings):
1. What were the genotype, drug and stimulation for each file, and is it one of the paper's recordings?
2. Is Subject 03 one slice or two?

**Questions for a reader:** none.

## 3. Protocol points

1. **Two block reasons can apply at once.** Figures 3 and 4 lack both labels and enough slices. I used `metadata_insufficient` throughout and put the shortage in the notes.
2. **No guidance when every claim is blocked.** The protocol doesn't say whether an entry is still expected. I wrote one with the data checks and finding cells.
3. **Exploratory analysis of a blocked claim has no defined place.** I gave it its own section and tag, `exploration-ei-balance`, and said no outcome rests on it.
4. **Severity of a probable but unproven mislabelling.** It would be `critical` if certain. I applied the "at most `major`" rule for unsettled problems.
5. **Questions about the data have no field.** `methods_unavailable` covers only the paper's methods, so I put them in the finding statements.
6. **The prompt and protocol pull apart on the pilot notes.** The protocol links them, but I was told not to read them, and did not.

## 4. Runtime and failures

- The final clean run took 22 s.
- The EBRAINS Knowledge Graph page timed out, so I used DataCite and the data descriptor instead. I did not see any extra metadata that page may hold.
- DataCite lists no other dataset linked to this paper. I judged the lab's other EBRAINS datasets by their descriptions only, and did not open their files.
- A web search for the `.dml` format found nothing useful.

## End of run

38 turns, 11 minutes, $2.97 at API prices, result: success.
