# romo-1999 · author · run 50983922870

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; ls paper claims entries attempts docs docs/archives tools | head -120; wc docs/*.md README.md
```

```
Tue Dec 22 05:52:18 UTC 2026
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
paper
papers
pnpm-lock.yaml
protocol.lock
[... 146 more lines not kept]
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
ls -la paper; ls entries/fouke-2025 docs/archives tools questions | head -80; cat README.md docs/design.md | cut -c1-600; cat docs/archives.md docs/archives/crcns.md; ls papers | head; cat papers/datasets/romo-1999.yaml; ls papers/author-notes questions | grep romo
```

```
<persisted-output>
Output too large (32KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5c75c9e6-3640-4768-815a-8e13ac432ecd/tool-results/bjujd7od9.txt

Preview (first 2KB):
total 400
drwxr-xr-x  2 runner runner   4096 Dec 22 05:52 .
drwxr-xr-x 20 runner runner   4096 Dec 22 05:52 ..
-rw-r--r--  1 runner runner 360699 Dec 22 05:52 10.1038-20939.pdf
-rw-r--r--  1 runner runner  31789 Dec 22 05:52 10.1038-20939.txt
-rw-r--r--  1 runner runner   2976 Dec 22 05:52 pfc-4.data-description.txt
docs/archives:
crcns.md
dandi.md
dryad.md
ebrains.md
figshare.md
openneuro.md
osf.md
physionet.md
sparc.md
[... 74 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/romo-1999.yaml
```

```
<persisted-output>
Output too large (39.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5c75c9e6-3640-4768-815a-8e13ac432ecd/tool-results/bwx7oy5m1.txt

Preview (first 2KB):
# Claims for Romo, Brody, Hernandez & Lemus (1999), "Neuronal correlates of parametric working
# memory in the prefrontal cortex", Nature 399, 470-473, on CRCNS:pfc-4.
#
# Text read: the version of record, all four pages (main text, figure legends and Methods). The
# paper cites no supplement and links no code or data deposit, so no code was read. Figures 1b, 1c
# and 3 were read from the PDF, because the text garbles them. The file under paper/ begins with the
# end of another article that shares the first page; nothing here comes from it.
#
# Data the paper used:
# - Four macaques (Macaca mulatta) discriminating two vibrations given in sequence to one fingertip.
#   Base stimulus (500 ms in Figure 1a), delay, comparison stimulus, then key release (KU) and a push
#   button to say whether the comparison was higher or lower than the base.
# - Single neurons from seven microelectrodes in the inferior convexity of the prefrontal cortex
#   (PFC), left hemisphere of three monkeys and right hemisphere of two (Methods).
# - Stimulus set A (first three monkeys), base>comparison in Hz, read from Figure 1b: 10>18, 14>22,
#   18>26, 18>10, 22>30, 22>14, 26>34, 26>18, 30>22, 34>26. 493 neurons judged task-related during
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
cat paper/pfc-4.data-description.txt; wc paper/*
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "claims/romo-1999.yaml",
 "allow_large": true
}
```

```
1	# Claims for Romo, Brody, Hernandez & Lemus (1999), "Neuronal correlates of parametric working
2	# memory in the prefrontal cortex", Nature 399, 470-473, on CRCNS:pfc-4.
3	#
4	# Text read: the version of record, all four pages (main text, figure legends and Methods). The
5	# paper cites no supplement and links no code or data deposit, so no code was read. Figures 1b, 1c
6	# and 3 were read from the PDF, because the text garbles them. The file under paper/ begins with the
7	# end of another article that shares the first page; nothing here comes from it.
8	#
9	# Data the paper used:
10	# - Four macaques (Macaca mulatta) discriminating two vibrations given in sequence to one fingertip.
11	#   Base stimulus (500 ms in Figure 1a), delay, comparison stimulus, then key release (KU) and a push
12	#   button to say whether the comparison was higher or lower than the base.
13	# - Single neurons from seven microelectrodes in the inferior convexity of the prefrontal cortex
14	#   (PFC), left hemisphere of three monkeys and right hemisphere of two (Methods).
15	# - Stimulus set A (first three monkeys), base>comparison in Hz, read from Figure 1b: 10>18, 14>22,
16	#   18>26, 18>10, 22>30, 22>14, 26>34, 26>18, 30>22, 34>26. 493 neurons judged task-related during
17	#   recording, 318 of them monotonic in the delay, 260 of those studied with a fixed 3-s delay, and
18	#   43 also with a 6-s delay.
19	# - Stimulus set B (a fourth monkey), read from Figure 1c: 10>18, 10>6, 14>22, 14>8, 18>26, 18>10,
20	#   24>32, 24>16, 30>38, 30>22, 34>44, 34>26. The axis has no tick at 24, 8, 16, 32 or 44 Hz; these
[... 455 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-20939.txt",
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat docs/archives/crcns.md docs/archives.md docs/design.md; cat papers/datasets/romo-1999.yaml; grep -A8 romo-1999 papers/keys.yaml targets/* -r | head -40; ls papers/author-notes questions | grep romo
```

```
# CRCNS

- **Datasets.** A CRCNS data set, identified by its short name (`ret-1`,
  `hc-3`), with a DOI of its own (`10.6080/...`). The registry's list is
  `targets/crcns.json`, written by hand; for now it holds one data set, to test
  the pipeline beyond DANDI.
- **Versions.** CRCNS data sets are not versioned. Record the version as
  `unversioned`, with the data set's DOI under `dataset: doi`, and give in the
  notebook header the MD5 sums from the data set's `checksums.md5` for the
  files read, so a later change is detectable.
- **Reading.** The files are in the public S3 bucket `crcnsarchive` (region
  us-west-2), under `<id>/`, readable without an account at
  `https://crcnsarchive.s3-us-west-2.amazonaws.com/<id>/<file>`; list a data
  set with `?list-type=2&prefix=<id>/` on the bucket's address. The site
  crcns.org asks for a login to download; the bucket does not. Most data sets
  are zip files of MATLAB or other files: open the zip in place with
  `fsspec.open(url, block_size=2**20).open()` and Python's `zipfile`, which
  read only the parts needed over range requests (`remfile` lacks what
  `zipfile` needs to read a member), and load members in memory
  (`scipy.io.loadmat`, or `h5py` for MATLAB 7.3 files). Do not download whole
[... 386 more lines not kept]
```

**Agent calls Bash**

```bash
cat README.md; cat entries/fouke-2025/{entry.yaml,README.md,requirements.in,omr.py}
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
[... 509 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/fouke-2025-01.yaml | head -330; ls tools schemas
```

```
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
  runner:
[... 372 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
n=json.load(open('entries/fouke-2025/reproduce_fouke_2025.ipynb'))
print(n['metadata'],n['nbformat'],n['nbformat_minor'])
for c in n['cells'][:14]+n['cells'][-3:]:
    print('=====',c['cell_type'],c['metadata'],c.get('id')); print(''.join(c['source'])[:2500])
E
wc -l tools/entry.py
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

[... 325 more lines not kept]
```

**Agent**

Now the bucket.

**Agent calls Bash**

```bash
cd $TMPDIR; date -u; curl -s "https://crcnsarchive.s3-us-west-2.amazonaws.com/?list-type=2&prefix=pfc-4/" | python3 -c "
import sys,re
s=sys.stdin.read()
print(re.findall('<IsTruncated>.*?<',s))
for k,l,sz in re.findall(r'<Key>(.*?)</Key><LastModified>(.*?)<.*?<Size>(\d+)',s): print(k,l,sz)"
for f in checksums.md5 live/checksums.md5; do curl -s https://crcnsarchive.s3-us-west-2.amazonaws.com/pfc-4/$f | head -20; done
which uv; uv --version; python3 -c "import scipy,numpy,fsspec,matplotlib,pandas;print('ok')"; nproc
```

**Agent calls Bash**

```bash
cat tools/entry.py; cat schemas/attempt.schema.json; cat schemas/entry.schema.json | head -120
```

Result: the fetched text is not kept.

```
<persisted-output>
Output too large (75KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5c75c9e6-3640-4768-815a-8e13ac432ecd/tool-results/bvs5wdwq3.txt

Preview (first 2KB):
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

[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 60,420p tools/entry.py
```

```
from jsonschema import Draft202012Validator

sys.path.insert(0, str(Path(__file__).resolve().parent))
from roots import PROTOCOL, REGISTRY  # noqa: E402

ROOT = REGISTRY   # the records (tools/roots.py)
PYTHON_VERSION = "3.13"
HARNESS = ["ipykernel", "nbconvert"]      # needed to execute, not part of the entry
STAMP = ".clean-run.json"                 # beside the executed copies: what they were made from (entry_hash)
RUN_VERSION = 1                           # raise when `run` changes in a way that changes what a run produces
REUSE_DAYS = 30                           # executed copies older than this are made again
MAX_LITERAL_NUMBERS = 200                 # more numbers than this in one literal is "embedded data"

EMBEDDED_IMAGE = re.compile(r"data:image/|iVBORw0KGgo|/9j/4AAQ")
READS_A_FIGURE = re.compile(r"""(imread|Image\.open|IPython\.display\.Image|display\.Image)\s*\(""")
LOCAL_PATH = re.compile(r"""["'](?:~/|/(?:Users|home|tmp|mnt|media|Volumes|data|scratch)/|[A-Za-z]:[\\/])""")
LONG_LITERAL = re.compile(r"[\[(]\s*(?:-?\d+\.?\d*(?:e-?\d+)?\s*,\s*){%d,}" % MAX_LITERAL_NUMBERS)


class Report:
[... 341 more lines not kept]
```

**Agent calls Bash**

```bash
cat schemas/attempt.schema.json | python3 -c "
import json,sys
d=json.load(sys.stdin)
def w(n,p=''):
    if isinstance(n,dict):
        for k,v in n.get('properties',{}).items():
            print(p+k, v.get('type',''), v.get('enum',''), v.get('pattern',''), (v.get('description','') or '')[:160], 'req' if k in n.get('required',[]) else '')
            w(v,p+'  '); w(v.get('items',{}),p+'  []')
w(d)
for k,v in d.get('\$defs',{}).items(): print('DEF',k); w(v,'   ')
"; curl -s https://crcnsarchive.s3-us-west-2.amazonaws.com/pfc-4/live/filelist.txt
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR && uv venv -q --python 3.13 v && uv pip install -q --python v/bin/python numpy scipy pandas matplotlib requests fsspec aiohttp numba && cat > peek.py <<'E'
import requests,tarfile,time
t=time.time()
r=requests.get("https://crcnsarchive.s3-us-west-2.amazonaws.com/pfc-4/live/data.tar.gz",stream=True)
tf=tarfile.open(fileobj=r.raw,mode="r|gz")
import io,scipy.io as sio, collections
c=collections.Counter(); n=0; ex=[]
for m in tf:
    c[(m.name.rsplit('/',1)[0],m.name.rsplit('.',1)[-1], m.isfile())]+=1
    if n<6 and m.isfile(): ex.append((m.name,m.size)); 
    n+=1
print(n,time.time()-t); print(c); print(ex)
E
v/bin/python peek.py
```

```
274 3.0440900325775146
Counter({('data/rr015/prefront/left', 'mat', True): 129, ('data/rr014/prefront', 'mat', True): 85, ('data/rr015/prefront/right', 'mat', True): 53, ('data', 'data', False): 1, ('data', 'data/rr014', False): 1, ('data/rr014', 'data/rr014/prefront', False): 1, ('data', 'data/rr015', False): 1, ('data/rr015', 'data/rr015/prefront', False): 1, ('data/rr015/prefront', 'data/rr015/prefront/left', False): 1, ('data/rr015/prefront', 'data/rr015/prefront/right', False): 1})
[('data/rr014/prefront/R14002_001.mat', 774752), ('data/rr014/prefront/R14022_001.mat', 550640), ('data/rr014/prefront/R14027_002.mat', 245224)]
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && cat > peek2.py <<'E'
import requests,tarfile,io,pickle,collections
import scipy.io as sio, numpy as np
r=requests.get("https://crcnsarchive.s3-us-west-2.amazonaws.com/pfc-4/live/data.tar.gz",stream=True)
tf=tarfile.open(fileobj=r.raw,mode="r|gz")
H=collections.Counter(); keys=collections.Counter(); n=0; names=collections.defaultdict(list)
for m in tf:
    if not m.isfile(): continue
    d=sio.loadmat(io.BytesIO(tf.extractfile(m).read()))
    ks=tuple(k for k in d if k[0]!='_'); keys[ks]+=1
    res=d.get('result'); 
    names[m.name.rsplit('/',1)[0]].append(m.name.rsplit('/',1)[1])
    if res is None: print(m.name,ks); continue
    hdr=tuple(str(x.squeeze()) if x.size else '' for x in res[0]); H[(hdr)]+=1
    if n in(0,100,250):
        print(m.name,res.shape)
        for rr in res[1:4]:
            for h,v in zip(hdr,rr):
                if v.dtype==object: print('  ',h,v.shape,[ (x.shape,x.dtype.str,x.ravel()[:4]) for x in v.ravel()])
                else: print('  ',h,v.shape,v.dtype,v.ravel()[:6])
    n+=1
print(keys); 
for h,c in H.items(): print(c,h)
for k,v in names.items(): print(k,sorted(v))
E
v/bin/python -I peek2.py
```

```
data/rr014/prefront/R14002_001.mat (109, 18)
   class (1, 1) uint8 [2]
   trial (1, 1) uint8 [1]
   hit (1, 1) uint8 [1]
   f1 (1, 1) uint8 [34]
   f2 (1, 1) uint8 [44]
   spikes (1, 9) [((1, 50), '<f8', array([412.6, 580.6, 799.4, 866.6])), ((1, 56), '<f8', array([ 915.9, 1060.8, 1209.1, 1234.9])), ((1, 159), '<f8', array([ 88.2, 142.4, 248.3, 277.6])), ((1, 41), '<f8', array([  6.7, 297.6, 377.4, 425. ])), ((1, 0), '|u1', array([], dtype=uint8)), ((1, 1), '<f8', array([905.3])), ((1, 37), '<f8', array([246.4, 301.5, 362.2, 396.7])), ((1, 264), '<f8', array([ 66.5,  74.2, 114.4, 128.1])), ((1, 41), '<f8', array([3075.2, 3104.6, 3134. , 3163.4]))]
   PD (1, 1) float64 [498.1]
   KD (1, 1) float64 [1182.9]
   SO1 (1, 1) float64 [3071.1]
   SO2 (1, 1) float64 [6571.1]
   SF1 (1, 1) float64 [3571.1]
   SF2 (1, 1) float64 [7071.1]
   KU (1, 1) float64 [7421.5]
   PU (1, 1) float64 [7657.1]
   PK (1, 1) float64 [7657.1]
   RW (1, 1) float64 [7657.1]
   of1 (1, 1) uint8 [34]
   of2 (1, 1) uint8 [0]
   class (1, 1) uint8 [3]
[... 151 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && cat > cache.py <<'E'
import requests,tarfile,io,pickle,collections
import scipy.io as sio, numpy as np, pandas as pd
r=requests.get("https://crcnsarchive.s3-us-west-2.amazonaws.com/pfc-4/live/data.tar.gz",stream=True)
tf=tarfile.open(fileobj=r.raw,mode="r|gz")
rows=[];sp={}
for m in tf:
    if not m.isfile(): continue
    res=sio.loadmat(io.BytesIO(tf.extractfile(m).read()))['result']
    h=[str(x.squeeze()) for x in res[0]]
    f='/'.join(m.name.split('/')[1:])
    for i,rr in enumerate(res[1:]):
        d={'file':f,'row':i}
        for k,v in zip(h,rr):
            if k=='spikes':
                sp[f,i]=[np.asarray(x,float).ravel() for x in v.ravel()] if v.dtype==object else None
                d['nsp']=v.size; continue
            d[k]=float(v.ravel()[0]) if v.size==1 else np.nan; d['n_'+k]=v.size
        rows.append(d)
T=pd.DataFrame(rows); pickle.dump((T,sp),open('c.pkl','wb'))
E
v/bin/python -I cache.py; cat > s.py <<'E'
import pickle,numpy as np,pandas as pd
pd.set_option('display.width',220,'display.max_rows',400,'display.max_columns',50)
T,sp=pickle.load(open('c.pkl','rb'))
print(len(T), T.nsp.value_counts().to_dict()); print(T.describe().T.to_string())
T['reg']=T.file.str.rsplit('/',n=1).str[0]
T['delay']=T.SO2-T.SF1; T['stim']=T.SF1-T.SO1
print(T.groupby('reg').delay.apply(lambda s:s.round(-1).value_counts(dropna=False).head(12)).to_string())
print(T.stim.describe())
print(T.groupby('reg').hit.value_counts(dropna=False))
g=T.groupby('file')
d=pd.DataFrame({'n':g.size(),'delays':g.delay.apply(lambda s:sorted(set((s.dropna()/100).round().astype(int)))),'f1':g.f1.apply(lambda s:sorted(set(s.dropna().astype(int)))),'pairs':g.apply(lambda x:len(set(zip(x.f1,x.f2))),include_groups=False),'pc':g.hit.mean().round(2),
 'ch':g.apply(lambda x:''.join(str(int(any(len(sp[x.name,i][c]) for i in x.row))) for c in range(9)),include_groups=False)})
print(d.to_string())
print(T.groupby('reg').apply(lambda x:pd.crosstab(x.f1,x.f2)).to_string())
E
v/bin/python s.py
```

```
<persisted-output>
Output too large (44.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5c75c9e6-3640-4768-815a-8e13ac432ecd/tool-results/b7s5d4e8m.txt

Preview (first 2KB):
28891 {9: 28891}
           count          mean           std     min       25%      50%        75%       max
row      28891.0     66.743069     48.879769     0.0    27.000     57.0     98.000     219.0
class    28891.0      8.888304      5.348132     1.0     4.000      8.0     13.000      22.0
n_class  28891.0      1.000000      0.000000     1.0     1.000      1.0      1.000       1.0
trial    28891.0      4.519504      2.652766     1.0     2.000      4.0      6.000      10.0
n_trial  28891.0      1.000000      0.000000     1.0     1.000      1.0      1.000       1.0
hit      28891.0      0.913226      0.281509     0.0     1.000      1.0      1.000       1.0
n_hit    28891.0      1.000000      0.000000     1.0     1.000      1.0      1.000       1.0
f1       28891.0     21.819736      8.965078     6.0    14.000     20.0     30.000      48.0
n_f1     28891.0      1.000000      0.000000     1.0     1.000      1.0      1.000       1.0
f2       28891.0     22.370427     10.799676     6.0    16.000     22.0     26.000      48.0
n_f2     28891.0      1.000000      0.000000     1.0     1.000      1.0      1.000       1.0
nsp      28891.0      9.000000      0.000000     9.0     9.000      9.0      9.000       9.0
PD       28890.0    499.559034      5.079820   497.9   498.300    498.6    498.800     548.8
n_PD     28891.0      1.000035      0.005883     1.0     1.000      1.0      1.000       2.0
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
cat /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5c75c9e6-3640-4768-815a-8e13ac432ecd/tool-results/b7s5d4e8m.txt | tail -n +22 | cut -c1-210 | head -c 24000
```

```
n_SO2    28891.0      1.000035      0.005883     1.0     1.000      1.0      1.000       2.0
SF1      28891.0   4468.707781    500.126816   468.0  4180.100   4741.4   4799.500    6489.5
n_SF1    28891.0      1.000000      0.000000     1.0     1.000      1.0      1.000       1.0
SF2      28891.0   7976.726801    500.369669  3280.9  7688.900   8247.7   8308.200    9989.5
n_SF2    28891.0      1.000000      0.000000     1.0     1.000      1.0      1.000       1.0
KU       11402.0   8031.745527   1044.209136   468.0  7441.725   7828.2   8248.200   12201.7
n_KU     28891.0      0.394656      0.488785     0.0     0.000      0.0      1.000       1.0
PU       28886.0  10092.480672   1604.048845   468.0  8290.075  11252.8  11315.375   12989.5
n_PU     28891.0      1.000173      0.013154     1.0     1.000      1.0      1.000       2.0
PK       10717.0   8038.151087    460.897031   468.0  7662.200   8026.6   8416.900   11902.9
n_PK     28891.0      0.370946      0.483066     0.0     0.000      0.0      1.000       1.0
RW        9463.0   8035.608887    459.271228   468.0  7661.750   8026.1   8412.700   11829.9
n_RW     28891.0      0.327541      0.469325     0.0     0.000      0.0      1.000       1.0
of1      28891.0     21.789277      8.964414     0.0    14.000     20.0     30.000      48.0
n_of1    28891.0      1.000000      0.000000     1.0     1.000      1.0      1.000       1.0
of2      28891.0   1285.902032  25702.961986     0.0    10.000     20.0     26.000  522818.1
n_of2    28891.0      1.000000      0.000000     1.0     1.000      1.0      1.000       1.0
reg                         
rr014/prefront        3000.0    7998
                      3020.0    2334
[... 194 more lines not kept]
```

**Agent calls Bash**

```bash
cat /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5c75c9e6-3640-4768-815a-8e13ac432ecd/tool-results/b7s5d4e8m.txt | tail -n +22 | cut -c1-210 | tail -c +24000
```

```
eft/R15065_002.mat   219      [30]                 [8, 10, 14, 18, 20, 22, 26, 30, 34, 40]     21  0.82  111111101
rr015/prefront/left/R15066_001.mat    43      [30]                                [10, 14, 18, 24, 30, 34]     12  1.00  111111101
rr015/prefront/left/R15067_001.mat    71      [30]                                [10, 14, 18, 24, 30, 34]     12  0.94  111111101
rr015/prefront/left/R15068_001.mat   119      [30]                                [10, 14, 18, 24, 30, 34]     12  0.92  111111101
rr015/prefront/left/R15069_001.mat    62      [30]                                [10, 14, 18, 24, 30, 34]     12  0.95  111111101
rr015/prefront/left/R15070_001.mat    60      [30]                                [10, 14, 18, 24, 30, 34]     12  1.00  111111101
rr015/prefront/left/R15071_001.mat    55      [30]                                [10, 14, 18, 24, 30, 34]     12  0.96  111111101
rr015/prefront/left/R15072_001.mat    86  [30, 31]                                [10, 14, 18, 24, 30, 34]     12  0.93  111111101
rr015/prefront/left/R15073_001.mat    43      [30]                                [10, 14, 18, 24, 30, 34]     12  1.00  111111101
rr015/prefront/left/R15074_001.mat    41      [30]                                [10, 14, 18, 24, 30, 34]     12  0.90  111011001
rr015/prefront/left/R15075_001.mat    36      [30]                                [10, 14, 18, 24, 30, 34]     12  0.94  111111101
rr015/prefront/left/R15076_001.mat    75      [30]                                [10, 14, 18, 24, 30, 34]     12  0.93  111111001
rr015/prefront/left/R15077_001.mat   118      [30]                                [10, 14, 18, 24, 30, 34]     12  0.95  111111001
rr015/prefront/left/R15078_001.mat    60      [30]                                [10, 14, 18, 24, 30, 34]     12  0.95  111011001
rr015/prefront/left/R15079_001.mat   103      [30]                                [10, 14, 18, 24, 30, 34]     12  0.99  111111001
rr015/prefront/left/R15080_001.mat    60      [30] 
[... 133 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && cat > s2.py <<'E'
import pickle,numpy as np,pandas as pd,collections
pd.set_option('display.width',220,'display.max_rows',400,'display.max_columns',50)
T,sp=pickle.load(open('c.pkl','rb'))
A={(10,18),(14,22),(18,26),(18,10),(22,30),(22,14),(26,34),(26,18),(30,22),(34,26)}
B={(10,18),(10,6),(14,22),(14,8),(18,26),(18,10),(24,32),(24,16),(30,38),(30,22),(34,44),(34,26)}
g=T.groupby('file')
S={f:frozenset(zip(x.f1.astype(int),x.f2.astype(int))) for f,x in g}
c=collections.Counter()
for f,s in S.items():
    k='A' if s==A else 'B' if s==B else 'other'; c[f[:7],k]+=1
    if k=='A' or (k=='other' and (len(s)==12 or f.endswith('R14014_001.mat'))): print(f,k,len(T[T.file==f]),sorted(s))
print(c)
# weird trials
T['delay']=T.SO2-T.SF1;T['stim']=T.SF1-T.SO1
w=T[(~T.delay.between(2990,3110))|(~T.stim.between(490,560))|T.SO2.isna()|(T.SO1<1500)|(T.f1!=T.of1)|((T.f2!=T.of2)&False)]
print(len(w)); print(w[['file','row','f1','f2','of1','of2','hit','SO1','SF1','SO2','SF2','KD','KU','PU','delay','stim']].head(40).to_string())
print('of2 mism',((T.f2!=T.of2)).sum(), T[T.f2!=T.of2].of2.value_counts().head(8).to_dict())
print('stim',T.stim.round(-1).value_counts().to_dict()); print('n_ with >1',{k:T.index[T[k]>1].tolist() for k in T if k.startswith('n_') and (T[k]>1).any()})
print(T.groupby(T.file.str[:7]).delay.describe())
print('delay vs f1',T.groupby('f1').delay.agg(['median','min','max','nunique']).to_string())
print('trialdur vs f2 dur',(T.SF2-T.SO2).round(-1).value_counts().head().to_dict())
#dup
h=collections.defaultdict(list)
for (f,i),v in sp.items():
    for ch in range(7):
        if len(v[ch])>=8: h[v[ch].tobytes()].append((f,i,ch+1))
d=[v for v in h.values() if len(v)>1]; print('dup trains',len(d)); 
print(collections.Counter(((a[0][0],a[0][2]),(a[1][0],a[1][2])) for a in d).most_common(60))
E
v/bin/python s2.py; cat > s3.py <<'E'
import pickle,numpy as np,pandas as pd,collections
T,sp=pickle.load(open('c.pkl','rb'))
pat=collections.Counter()
rows=[]
for f,x in T.groupby('file'):
    for ch in range(7):
        n=np.array([len(sp[f,i][ch]) for i in x.row]); 
        if n.sum()==0: pat['empty']+=1; continue
        e=n==0
        lead=np.argmax(~e); tail=np.argmax(~e[::-1])
        rows.append((f,ch+1,len(n),n.sum(),e.mean(),lead,tail, max((len(s) for s in ''.join('1' if z else ' ' for z in e).split()),default=0)))
d=pd.DataFrame(rows,columns='f ch ntr nsp fempty lead tail maxrun'.split()); print(pat,len(d))
print(d.fempty.describe(),(d.fempty>0).sum()); print(d.sort_values('maxrun',ascending=False).head(40).to_string()); 
print((d.nsp/d.ntr).describe(percentiles=[.01,.05,.1,.25,.5]))
# ordering/within
bad=0; neg=0; mx=0
for v in sp.values():
    for ch in range(7):
        if len(v[ch])>1 and (np.diff(v[ch])<=0).any(): bad+=1
        if len(v[ch]): mx=max(mx,v[ch].max()); neg+=v[ch].min()<0
print('unsorted',bad,'neg',neg,'max',mx)
E
v/bin/python s3.py
```

```
rr014/prefront/R14001_001.mat A 140 [(10, 18), (14, 22), (18, 10), (18, 26), (22, 14), (22, 30), (26, 18), (26, 34), (30, 22), (34, 26)]
rr014/prefront/R14014_001.mat other 117 [(10, 6), (10, 18), (14, 18), (14, 22), (30, 22), (30, 38), (34, 26), (34, 44)]
rr014/prefront/R14014_002.mat other 198 [(10, 6), (10, 18), (14, 8), (14, 22), (18, 10), (18, 26), (24, 16), (24, 32), (30, 22), (30, 38), (34, 26), (34, 42)]
rr014/prefront/R14014_003.mat A 42 [(10, 18), (14, 22), (18, 10), (18, 26), (22, 14), (22, 30), (26, 18), (26, 34), (30, 22), (34, 26)]
rr014/prefront/R14015_001.mat other 200 [(10, 6), (10, 18), (14, 8), (14, 22), (18, 10), (18, 26), (24, 16), (24, 32), (30, 22), (30, 38), (34, 26), (34, 42)]
rr014/prefront/R14015_002.mat A 100 [(10, 18), (14, 22), (18, 10), (18, 26), (22, 14), (22, 30), (26, 18), (26, 34), (30, 22), (34, 26)]
rr014/prefront/R14016_001.mat other 71 [(10, 6), (10, 18), (14, 8), (14, 22), (18, 10), (18, 26), (24, 16), (24, 32), (30, 22), (30, 38), (34, 26), (34, 42)]
rr014/prefront/R14017_001.mat other 98 [(10, 6), (10, 18), (14, 8), (14, 22), (18, 10), (18, 26), (24, 16), (24, 32), (30, 22), (30, 38), (34, 26), (34, 42)]
rr014/prefront/R14021_001.mat other 119 [(10, 6), (10, 18), (14, 8), (14, 22), (18, 10), (18, 26), (24, 16), (24, 32), (30, 22), (30, 38), (34, 26), (34, 42)]
rr014/prefront/R14023_001.mat other 120 [(10, 6), (10, 18), (14, 8), (14, 22), (18, 10), (18, 26), (24, 16), (24, 32), (30, 22), (30, 38), (34, 26), (34, 42)]
rr014/prefront/R14023_002.mat A 50 [(10, 18), (14, 22), (18, 10), (18, 26), (22, 14), (22, 30), (26, 18), (26, 34), (30, 22), (34, 26)]
rr014/prefront/R14024_001.mat other 121 [(10, 6), (10, 18), (14, 8), (14, 22), (18, 10), (18, 26), (24, 16), (24, 32), (30, 22), (30, 38), (34, 26), (34, 42)]
rr014/prefront/R14025_001.mat other 101 [(10, 6), (10, 18), (14, 8), (14, 22), (18, 10), (18, 26), (24, 16), (24, 32), (30, 22), (30, 38), (34, 26), (34, 42)]
rr014/prefront/R14027_002.mat A 50 [(10, 18), (14, 22), (18, 10)
[... 124 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && uv pip install -q --python v/bin/python pymupdf && cat > fig.py <<'E'
import fitz,sys
d=fitz.open(sys.argv[1]); print(d.page_count)
p=d[0]; print(p.rect)
for w in p.get_text('words'):
    if w[4] in('6','10','14','18','22','26','30','34','38','42','Set','Base','Comparison') and w[0]>300: print([round(x,1) for x in w[:4]],w[4])
r=fitz.Rect(p.rect.width/2,p.rect.height*0.45,p.rect.width,p.rect.height)
p.get_pixmap(dpi=300,clip=r).save('fig1.png')
p=d[2]; p.get_pixmap(dpi=300,clip=fitz.Rect(p.rect.width/2,0,p.rect.width,p.rect.height*0.6)).save('fig3.png')
E
v/bin/python fig.py paper/10.1038-20939.pdf
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig1.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR && cat > fig2.py <<'E'
import pymupdf,sys
p=pymupdf.open(sys.argv[1])[0]
R=pymupdf.Rect(445,430,545,530)
for d in p.get_drawings():
    r=d['rect']
    if r in R and r.width<25: print([round(x,1) for x in r],d['type'],d.get('fill'),len(d['items']))
for w in p.get_text('words'):
    if pymupdf.Rect(w[:4]) in pymupdf.Rect(455,430,545,527): print([round(x,1) for x in w[:4]],w[4])
print(p.get_images())
p.get_pixmap(dpi=700,clip=pymupdf.Rect(300,425,545,550)).save('f1bc.png')
E
v/bin/python fig2.py paper/10.1038-20939.pdf
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
mkdir -p entries/romo-1999 && cat > entries/romo-1999/pwm.py <<'E'
"""Loading and measures for the prefrontal recordings of CRCNS pfc-4 (vibrotactile discrimination).

Romo, Brody, Hernandez & Lemus (1999), Nature 399, 470-473, doi:10.1038/20939.

The data set (crcns:pfc-4, version `unversioned`, doi 10.6080/K0V40S4D) is one archive,
pfc-4/live/data.tar.gz, with one MATLAB file per run. `load` streams it from the public bucket and
reads each file in memory; nothing is written to disk. Times in the files are in milliseconds.

Where the parameters come from ("criterion" is claims/romo-1999.yaml, claim setb-monotonic-fraction,
which cites the paper's Methods, "Data analysis"; page numbers are the paper's):

- Gaussian kernel of 150 ms in the delay and 50 ms in stimulus periods, each period computed apart
  from the others and corrected for edge effects: Methods, p. 473, and the criterion.
- Linear fit of the mean against base frequency, slope P < 0.01, goodness of fit Q > 0.05, linear or
  sigmoidal by the higher Q: Methods, p. 473. The open details (1) to (6) are arguments of `mark`
  and `Settings`, with the criterion's first reading as the default.
- Four-parameter logistic, division by the kernel's mass inside the period, 10-ms time step: standard
  choices named in the criterion.
- Early, persistent, late (`timing_group`): main text, p. 472, and criterion of setb-timing-groups.
- Soft and hard sigmoid (`soft`): the two operational readings of the criterion of setb-smooth-shape.

Choices the paper and the criterion do not make (assumptions, each with a variant in the notebook):

- KERNEL_CUT. The kernel is cut at 4 standard deviations. Without a cut no s.e.m. is ever exactly
  zero, and the criterion's rule for "no spikes near that time in any trial" would have no meaning.
- Trials without a single spike. A unit that fires throughout and then has no spike in whole trials
  (each 8 to 13 s long), often for tens of trials in a row, was not being recorded. Such trials are
  left out when the unit has at least MIN_MEAN_COUNT spikes in its mean non-empty trial (a Poisson
  unit at that rate would have an empty trial with probability below 0.007), and kept as zero
  otherwise. The files do not mark them.
- Bounds of the logistic. The midpoint lies within the range of base frequencies used, and the width
  between 0.2 Hz and five times that range (where the logistic is a straight line over the range).
"""

from __future__ import annotations

import io
import tarfile
import zlib
from dataclasses import dataclass, replace

import numpy as np
import pandas as pd
import requests
import scipy.io
from numba import njit
from scipy import stats
from scipy.optimize import brentq

DATASET = "pfc-4"
VERSION = "unversioned"
BASE_URL = "https://crcnsarchive.s3-us-west-2.amazonaws.com/pfc-4/live/"
MD5 = "a8b1607706ee9cf04f7832b6f602655b"      # of data.tar.gz, from the data set's checksums.md5

# Stimulus sets as (base, comparison) in Hz, from Figure 1b and 1c as the claims file lists them.
SET_A = {(10, 18), (14, 22), (18, 26), (22, 30), (26, 34), (18, 10), (22, 14), (26, 18), (30, 22), (34, 26)}
SET_B = {(10, 18), (14, 22), (18, 26), (24, 32), (30, 38), (34, 44), (10, 6), (14, 8), (18, 10), (24, 16),
         (30, 22), (34, 26)}
SET_B42 = (SET_B - {(34, 44)}) | {(34, 42)}   # the same design with 42 for 44 Hz; not the paper's set

N_ELECTRODES = 7            # cells 8 and 9 of `spikes` are auxiliary (data descriptor)
DELAY_S = 3.0
SIGMA_DELAY, SIGMA_STIM = 0.150, 0.050
KERNEL_CUT = 4.0
MIN_MEAN_COUNT = 5.0
P_SLOPE, Q_FIT = 0.01, 0.05
MIN_TRIALS = 2              # per base frequency, for an s.e.m. (criterion, open detail 5)


def seed(claim: str, extra: int = 0) -> int:
    """The seed the protocol fixes for a claim."""
    return zlib.crc32(f"romo-1999/{claim}".encode()) + extra


# --- loading ------------------------------------------------------------------

def published_md5() -> str:
    """The MD5 of data.tar.gz that the data set's checksums.md5 gives today."""
    text = requests.get(BASE_URL + "checksums.md5", timeout=60).text
    return next(line.split()[0] for line in text.splitlines() if line.endswith("data.tar.gz"))


def stimulus_set(pairs: set) -> str:
    return {frozenset(SET_A): "A", frozenset(SET_B): "B", frozenset(SET_B42): "B42"}.get(frozenset(pairs), "other")


def load() -> tuple[pd.DataFrame, dict]:
    """All trials (one row each) and all spike trains, {(file, row): [9 arrays of ms]}."""
    response = requests.get(BASE_URL + "data.tar.gz", stream=True, timeout=300)
    response.raise_for_status()
    rows, spikes = [], {}
    with tarfile.open(fileobj=response.raw, mode="r|gz") as archive:
        for member in archive:
            if not member.isfile():
                continue
            result = scipy.io.loadmat(io.BytesIO(archive.extractfile(member).read()))["result"]
            names = [str(c.squeeze()) for c in result[0]]
            file = member.name.split("/")[-1][:-4]
            region = "/".join(member.name.split("/")[1:-1])
            for i, cells in enumerate(result[1:]):
                row = {"file": file, "region": region, "row": i}
                for name, value in zip(names, cells):
                    if name == "spikes":
                        spikes[file, i] = [np.asarray(v, float).ravel() for v in value.ravel()]
                    else:
                        row[name] = float(value.ravel()[0]) if value.size == 1 else np.nan
                rows.append(row)
    trials = pd.DataFrame(rows)
    trials["monkey"] = trials.region.str[:5].str.upper()
    trials["session"] = trials.file.str[:6]
    sets = {f: stimulus_set(set(zip(t.f1.astype(int), t.f2.astype(int)))) for f, t in trials.groupby("file")}
    trials["set"] = trials.file.map(sets)
    trials["delay"] = (trials.SO2 - trials.SF1) / 1000
    trials["valid"] = trials.delay.between(2.9, 3.2) & (trials.SF1 > trials.SO1)
    return trials.sort_values(["file", "row"], ignore_index=True), spikes


# --- spike densities ----------------------------------------------------------

def _mass(t, lo, hi, sigma, cut):
    """Kernel mass inside [lo, hi] for a kernel centred on t and cut at `cut` standard deviations."""
    a = np.clip((lo - t) / sigma, -cut, cut)
    b = np.clip((hi - t) / sigma, -cut, cut)
    return stats.norm.cdf(b) - stats.norm.cdf(a)


def densities(trains, durations, times, sigma=SIGMA_DELAY, cut=KERNEL_CUT) -> np.ndarray:
    """Spike density (spikes/s) of each trial at `times` (s). `trains`: spike times (s) within
    [0, duration] of one period, so that periods are computed apart from each other."""
    out = np.zeros((len(trains), len(times)), np.float64)
    for i, (train, end) in enumerate(zip(trains, durations)):
        if len(train):
            u = (times[:, None] - train[None, :]) / sigma
            k = np.exp(-0.5 * u * u) * (np.abs(u) <= cut)
            out[i] = k.sum(1) / (sigma * np.sqrt(2 * np.pi)) / _mass(times, 0.0, end, sigma, cut)
    return out


@dataclass
class Neuron:
    file: str
    electrode: int
    monkey: str
    region: str
    set: str
    session: str
    base: np.ndarray          # base frequency per trial, Hz
    hit: np.ndarray
    recorded: np.ndarray      # False where the unit was taken as not recorded (see the module's docstring)
    trains: list              # delay spikes per trial, seconds from the end of the base stimulus
    delays: np.ndarray

    @property
    def key(self):
        return self.file, self.electrode


def neurons(trials: pd.DataFrame, spikes: dict, sets=("A", "B", "B42")) -> tuple[list[Neuron], pd.DataFrame]:
    """Every electrode with a spike in a run of the given sets, and a table of what was dropped."""
    out, dropped = [], []
    for file, t in trials[trials.set.isin(sets) & trials.valid].groupby("file"):
        first = t.iloc[0]
        for e in range(N_ELECTRODES):
            whole = [spikes[file, r][e] for r in t.row]
            counts = np.array([len(w) for w in whole])
            info = {"file": file, "electrode": e + 1, "monkey": first.monkey, "set": first.set}
            if counts.sum() == 0:
                dropped.append(info | {"why": "no spikes on the electrode"})
                continue
            lost = (counts == 0) & (counts[counts > 0].mean() >= MIN_MEAN_COUNT)
            trains = [w[(w >= a) & (w < b)] / 1000 - a / 1000 for w, a, b in zip(whole, t.SF1, t.SO2)]
            out.append(Neuron(file, e + 1, first.monkey, first.region, first.set, first.session,
                              t.f1.to_numpy(), t.hit.to_numpy() == 1, ~lost, trains, t.delay.to_numpy()))
    return out, pd.DataFrame(dropped)


# --- the marking procedure ----------------------------------------------------

@dataclass(frozen=True)
class Settings:
    """One set of readings; the defaults are the criterion's first readings."""
    correct_only: bool = False       # open detail 1
    slope_test: str = "sem"          # open detail 2: "sem" or "residuals"
    literal_dof: bool = False        # open detail 3: False, points minus parameters; True, 2 and 4
    drop_zero_sem: bool = False      # open detail 4: False, time not marked; True, condition left out
    step: float = 0.010              # s
    cut: float = KERNEL_CUT
    keep_empty: bool = False         # True keeps trials in which the unit was taken as not recorded
    midpoint_margin: float = 0.0     # how far the midpoint may lie outside the base range, in ranges

    def times(self):
        return np.arange(0, DELAY_S + self.step / 2, self.step)


MAIN = Settings()
READINGS = {"main": MAIN, "1b correct trials": replace(MAIN, correct_only=True),
            "2b t test on residuals": replace(MAIN, slope_test="residuals"),
            "3b literal dof": replace(MAIN, literal_dof=True),
            "4b drop zero-s.e.m.": replace(MAIN, drop_zero_sem=True)}
VARIANTS = {"50 ms step": replace(MAIN, step=0.050), "kernel cut at 3 sd": replace(MAIN, cut=3.0),
            "kernel cut at 6 sd": replace(MAIN, cut=6.0), "empty trials kept": replace(MAIN, keep_empty=True),
            "midpoint one range outside": replace(MAIN, midpoint_margin=1.0)}


@njit(cache=False)
def _fit_at(x, y, w, m, s):
    """Weighted least squares of y on baseline + amplitude * logistic((x - m)/s): chi-squared, amplitude."""
    sw = sg = sgg = sy = sgy = syy = 0.0
    for i in range(len(x)):
        g = 1.0 / (1.0 + np.exp(-(x[i] - m) / s))
        sw += w[i]; sg += w[i] * g; sgg += w[i] * g * g
        sy += w[i] * y[i]; sgy += w[i] * g * y[i]
    det = sw * sgg - sg * sg
    if det <= 1e-12 * sw * sgg:
        return np.inf, 0.0
    b = (sw * sgy - sg * sy) / det
    a = (sy - b * sg) / sw
    c = 0.0
    for i in range(len(x)):
        r = y[i] - a - b / (1.0 + np.exp(-(x[i] - m) / s))
        c += w[i] * r * r
    return c, b


@njit(cache=False)
def fit_logistic(x, Y, W, lo, hi, smax):
    """Least-squares logistic at each row of Y: chi-squared, midpoint, width. A grid over midpoint and
    log width, then a shrinking pattern search from its best point."""
    nt = Y.shape[0]
    out = np.empty((nt, 3))
    nm, ns, smin = 33, 25, 0.2
    ls0, ls1 = np.log(smin), np.log(smax)
    for t in range(nt):
        best, bm, bs = np.inf, 0.0, 0.0
        for i in range(nm):
            m = lo + (hi - lo) * i / (nm - 1)
            for j in range(ns):
                ls = ls0 + (ls1 - ls0) * j / (ns - 1)
                c, _ = _fit_at(x, Y[t], W[t], m, np.exp(ls))
                if c < best:
                    best, bm, bs = c, m, ls
        dm, ds = (hi - lo) / (nm - 1), (ls1 - ls0) / (ns - 1)
        for _ in range(200):
            moved = False
            for a in (-1, 0, 1):
                for b in (-1, 0, 1):
                    if a == 0 and b == 0:
                        continue
                    m, ls = min(max(bm + a * dm, lo), hi), min(max(bs + b * ds, ls0), ls1)
                    c, _ = _fit_at(x, Y[t], W[t], m, np.exp(ls))
                    if c < best - 1e-12:
                        best, bm, bs, moved = c, m, ls, True
            if not moved:
                dm, ds = dm / 2, ds / 2
                if dm < 1e-3 and ds < 1e-3:
                    break
        out[t, 0], out[t, 1], out[t, 2] = best, bm, np.exp(bs)
    return out


def condition_stats(D: np.ndarray, base: np.ndarray, freqs: np.ndarray):
    """Mean and s.e.m. over trials per base frequency: arrays (time, frequency)."""
    onehot = (base[:, None] == freqs[None, :]).astype(float)
    n = onehot.sum(0)
    mean = D.T @ onehot / n
    var = (np.square(D).T @ onehot / n - mean ** 2) * n / (n - 1)
    zero = (np.abs(D).T @ onehot) == 0
    return np.where(zero, 0, mean), np.where(zero, 0, np.sqrt(np.clip(var, 0, None) / n)), n


def fits(freqs, mean, sem, s: Settings, need_sigmoid: str = "marked"):
    """Slope test and both fits at each time (row). `need_sigmoid`: "marked" fits the logistic at every
    time whose slope is significant (needed for shapes); "minimal" only where the line fails."""
    ok = sem > 1e-9
    usable = ok.all(1) if not s.drop_zero_sem else ok.sum(1) >= 3
    w = np.where(ok, 1 / np.where(ok, sem, 1) ** 2, 0.0) * usable[:, None]
    n_used = np.where(usable, ok.sum(1), 0)
    x = freqs.astype(float)
    with np.errstate(all="ignore"):
        S, Sx, Sxx, Sy, Sxy = w.sum(1), (w * x).sum(1), (w * x * x).sum(1), (w * mean).sum(1), (w * x * mean).sum(1)
        delta = S * Sxx - Sx ** 2
        slope = (S * Sxy - Sx * Sy) / delta
        icept = (Sxx * Sy - Sx * Sxy) / delta
        chi_lin = (w * (mean - icept[:, None] - slope[:, None] * x) ** 2).sum(1)
        se = np.sqrt(S / delta)
        if s.slope_test == "sem":
            p = 2 * stats.norm.sf(np.abs(slope / se))
            stat = slope / se
        else:                            # ordinary line through the means, t test on its residuals
            k = ok.astype(float)
            n = k.sum(1)
            mx, my = (k * x).sum(1) / n, (k * mean).sum(1) / n
            dx = k * (x - mx[:, None])
            sxx = (dx * dx).sum(1)
            slope = (dx * (mean - my[:, None])).sum(1) / sxx
            res = k * (mean - my[:, None] - slope[:, None] * (x - mx[:, None]))
            stat = slope / np.sqrt((res ** 2).sum(1) / (n - 2) / sxx)
            p = 2 * stats.t.sf(np.abs(stat), n - 2)
        q_lin = stats.chi2.sf(chi_lin, 2 if s.literal_dof else np.maximum(n_used - 2, 1))
    significant = usable & (p < P_SLOPE)
    todo = significant & (True if need_sigmoid == "marked" else ~(q_lin > Q_FIT))
    chi_sig, mid, width = (np.full(len(mean), np.nan) for _ in range(3))
    q_sig = np.zeros(len(mean))
    if todo.any():
        span = x.max() - x.min()
        f = fit_logistic(x, mean[todo], w[todo], x.min() - s.midpoint_margin * span,
                         x.max() + s.midpoint_margin * span, 5 * span)
        chi_sig[todo], mid[todo], width[todo] = f.T
        dof = np.full(todo.sum(), 4) if s.literal_dof else n_used[todo] - 4
        q_sig[todo] = np.where(dof > 0, stats.chi2.sf(f[:, 0], np.maximum(dof, 1)), 0.0)
    marked = significant & ((np.nan_to_num(q_lin) > Q_FIT) | (q_sig > Q_FIT))
    return {"marked": marked, "significant": significant, "slope": slope, "stat": stat, "p": p, "q_lin": q_lin,
            "q_sig": q_sig, "mid": mid, "width": width, "usable": usable}


# "Approximately linear" (criterion of setb-smooth-shape, open detail 1), as a half-width in units of the
# logistic's width: (a) slope at least half its maximum; (b) within 5% of the amplitude of the tangent.
HALF_WIDTH = {"a": 2 * np.arccosh(np.sqrt(2)),
              "b": brentq(lambda u: u / 4 - (1 / (1 + np.exp(-u)) - 0.5) - 0.05, 0.1, 10)}


def soft(mid, width, freqs, rule: str):
    lo = np.maximum(mid - HALF_WIDTH[rule] * width, freqs.min())
    hi = np.minimum(mid + HALF_WIDTH[rule] * width, freqs.max())
    return (hi - lo) >= (freqs.max() - freqs.min()) / 2


class Prepared:
    """A neuron's delay densities under one set of readings, ready for true or shuffled labels."""

    def __init__(self, neuron: Neuron, s: Settings = MAIN):
        keep = np.ones(len(neuron.base), bool)
        if not s.keep_empty:
            keep &= neuron.recorded
        if s.correct_only:
            keep &= neuron.hit
        self.neuron, self.s, self.keep = neuron, s, keep
        self.base = neuron.base[keep]
        self.freqs = np.unique(neuron.base)
        self.n = np.array([(self.base == f).sum() for f in self.freqs])
        self.enough = bool((self.n >= MIN_TRIALS).all())
        if self.enough:
            self.times = s.times()
            idx = np.flatnonzero(keep)
            self.D = densities([neuron.trains[i] for i in idx], neuron.delays[idx], self.times, cut=s.cut)
            self.rate = np.array([len(neuron.trains[i]) / neuron.delays[i] for i in idx])

    def mark(self, base=None, need_sigmoid="marked"):
        mean, sem, _ = condition_stats(self.D, self.base if base is None else base, self.freqs)
        return fits(self.freqs, mean, sem, self.s, need_sigmoid)

    def shuffled(self, rng):
        return self.mark(rng.permutation(self.base), need_sigmoid="minimal")


def timing_group(times, marked) -> str:
    """Main text, p. 472: signal in the first, middle and last second of the delay."""
    first = marked[times < 1].any()
    middle = marked[(times >= 1) & (times < 2)].any()
    last = marked[times >= 2].any()
    if first and not last:
        return "early"
    if first and middle and last:
        return "persistent"
    if last and not first:
        return "late"
    return "none"


def summarise(prepared: Prepared) -> dict:
    """One neuron's row: whether it is marked, its sign, timing group and times per shape."""
    n = prepared.neuron
    row = {"file": n.file, "electrode": n.electrode, "monkey": n.monkey, "region": n.region, "set": n.set,
           "session": n.session, "trials": int(prepared.keep.sum()), "min_trials": int(prepared.n.min()),
           "lost_trials": int((~n.recorded).sum()), "enough": prepared.enough}
    if not prepared.enough:
        return row
    f = prepared.mark()
    m = f["marked"]
    row |= {"rate": prepared.rate.mean(), "marked": bool(m.any()), "n_times": int(m.sum()),
            "usable": float(f["usable"].mean())}
    if m.any():
        up, down = (f["slope"][m] > 0).any(), (f["slope"][m] < 0).any()
        row["sign"] = "changes" if up and down else "positive" if up else "negative"
        row["group"] = timing_group(prepared.times, m)
        linear = m & (f["q_lin"] >= f["q_sig"])
        row["linear"] = int(linear.sum())
        for rule in "ab":
            is_soft = m & ~linear & soft(f["mid"], f["width"], prepared.freqs, rule)
            row[f"soft_{rule}"], row[f"hard_{rule}"] = int(is_soft.sum()), int((m & ~linear & ~is_soft).sum())
        row["mask"] = m
    return row
E
cd $TMPDIR && cat > t1.py <<'E'
import sys,time,pickle,resource; sys.path.insert(0,'entries/romo-1999')
import pwm,numpy as np,pandas as pd
t=time.time(); T,sp=pwm.load(); print('load',time.time()-t); pickle.dump((T,sp),open('d.pkl','wb'))
print(T.groupby(['monkey','set']).file.nunique())
N,dr=pwm.neurons(T,sp); print(len(N),len(dr),time.time()-t)
sub=[n for n in N if n.set=='B'][::20]
pwm.summarise(pwm.Prepared(sub[0]))
t=time.time(); P=[pwm.Prepared(n) for n in sub]; print('prep',time.time()-t); t=time.time()
R=pd.DataFrame([pwm.summarise(p) for p in P]); print(len(sub),'sum',time.time()-t)
print(R.drop(columns='mask').to_string())
rng=np.random.default_rng(1); t=time.time()
print('shuf',np.mean([p.shuffled(rng)['marked'].any() for p in P for _ in range(10)]),time.time()-t)
print(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
E
uv pip install -q --python v/bin/python scipy pandas; v/bin/python t1.py; date -u
```

```
load 2.757113456726074
monkey  set  
RR014   A          6
        B         58
        B42        8
        other     13
RR015   B        147
        other     35
Name: file, dtype: int64
1397 136 4.520167827606201
prep 0.5834896564483643
66 sum 1.1796696186065674
          file  electrode monkey                region set session  trials  min_trials  lost_trials  enough       rate marked  n_times    usable      sign       group  linear  soft_a  hard_a  soft_b  hard_b
0   R14013_001          2  RR014        rr014/prefront   B  R14013     199          20            1    True   2.910062  False      0.0  1.000000       NaN         NaN     NaN     NaN     NaN     NaN     NaN
1   R14022_001          1  RR014        rr014/prefront   B  R14022      98           9            2    True   6.843191  False      0.0  1.000000       NaN         NaN     NaN     NaN     NaN     NaN     NaN
2   R14027_001          7  RR014        rr014/prefront   B  R14027     140          14            0    True   3.564923  False      0.0  1.000000       NaN         NaN     NaN     NaN     NaN     NaN     NaN
3   R14031_001          2  RR014        rr014/prefront   B  R14031     120          12            0    True   5.621674  False      0.0  1.000000       NaN         NaN     NaN     NaN     NaN     NaN     NaN
4   R14034_001          4  RR014        rr014/prefront   B  R14034     200          20            0    True   7.759151   True     40.0  1.000000  positive       early     0.0     0.0    40.0     0.0    40.0
5   R14037_001          6  RR014        rr014/prefront   B  R14037     120          12            0    True   9.307015   True     63.0  1.000000  negative       early    34.0     0.0    29.0     0.0    29.0
6   R14041_001          2  RR014        rr014/prefront   B  R14041     160          16            0    True   4.815907  False      0.0  1.000000       NaN         NaN     NaN     NaN     NaN     NaN     NaN
[... 72 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && cat > t2.py <<'E'
import sys,time,pickle; sys.path.insert(0,'entries/romo-1999')
import pwm,numpy as np,pandas as pd
T,sp=pickle.load(open('d.pkl','rb')); N,dr=pwm.neurons(T,sp)
for name,s in list(pwm.READINGS.items())+list(pwm.VARIANTS.items()):
    t=time.time()
    P=[pwm.Prepared(n,s) for n in N if n.set in 'AB']; R=pd.DataFrame([pwm.summarise(p) for p in P]); R=R[R.enough]
    rng=np.random.default_rng(1); 
    ma=[bool(m) for m in R.marked]
    PP=[p for p in P if p.enough]
    sh=np.array([p.shuffled(rng)['marked'].any() for p in PP]); 
    R['sh']=sh
    print('==',name,round(time.time()-t))
    for lab,q in (('A',R.set=='A'),('B14',(R.set=='B')&(R.monkey=='RR014')),('B15',(R.set=='B')&(R.monkey=='RR015')),('B',R.set=='B')):
        r=R[q]; m=r[r.marked]
        w=m[['linear','soft_a','hard_a','soft_b','hard_b']].sum(); w=(w/ (w.linear+w.soft_a+w.hard_a)).round(3).to_dict()
        pn={k:round(((m.linear+m['soft_'+k])/m.n_times).mean(),3) for k in 'ab'}
        print(lab,len(r),'frac',round(len(m)/len(r),3),'sh(marked)',round(m.sh.mean(),3),'sh(all)',round(r.sh.mean(),3),m.sign.value_counts(normalize=True).round(3).to_dict(),m.group.value_counts(normalize=True).round(3).to_dict(),w,pn)
E
v/bin/python t2.py; date -u
```

```
== main 18
A 38 frac 0.658 sh(marked) 0.72 sh(all) 0.526 {'negative': 0.48, 'positive': 0.36, 'changes': 0.16} {'none': 0.28, 'early': 0.28, 'persistent': 0.24, 'late': 0.2} {'linear': 0.391, 'soft_a': 0.023, 'hard_a': 0.586, 'soft_b': 0.006, 'hard_b': 0.603} {'a': np.float64(0.33), 'b': np.float64(0.323)}
B14 310 frac 0.506 sh(marked) 0.172 sh(all) 0.174 {'positive': 0.618, 'negative': 0.293, 'changes': 0.089} {'persistent': 0.357, 'early': 0.299, 'late': 0.185, 'none': 0.159} {'linear': 0.516, 'soft_a': 0.043, 'hard_a': 0.441, 'soft_b': 0.019, 'hard_b': 0.465} {'a': np.float64(0.548), 'b': np.float64(0.537)}
B15 986 frac 0.583 sh(marked) 0.357 sh(all) 0.332 {'negative': 0.471, 'positive': 0.414, 'changes': 0.115} {'late': 0.323, 'early': 0.27, 'none': 0.214, 'persistent': 0.193} {'linear': 0.531, 'soft_a': 0.039, 'hard_a': 0.43, 'soft_b': 0.016, 'hard_b': 0.453} {'a': np.float64(0.546), 'b': np.float64(0.538)}
B 1296 frac 0.565 sh(marked) 0.317 sh(all) 0.294 {'positive': 0.458, 'negative': 0.433, 'changes': 0.109} {'late': 0.294, 'early': 0.276, 'persistent': 0.228, 'none': 0.202} {'linear': 0.526, 'soft_a': 0.04, 'hard_a': 0.434, 'soft_b': 0.017, 'hard_b': 0.456} {'a': np.float64(0.547), 'b': np.float64(0.538)}
== 1b correct trials 17
A 38 frac 0.711 sh(marked) 0.704 sh(all) 0.632 {'negative': 0.519, 'positive': 0.296, 'changes': 0.185} {'persistent': 0.37, 'none': 0.333, 'late': 0.185, 'early': 0.111} {'linear': 0.377, 'soft_a': 0.042, 'hard_a': 0.58, 'soft_b': 0.026, 'hard_b': 0.597} {'a': np.float64(0.344), 'b': np.float64(0.337)}
B14 310 frac 0.494 sh(marked) 0.203 sh(all) 0.194 {'positive': 0.614, 'negative': 0.301, 'changes': 0.085} {'persistent': 0.346, 'early': 0.307, 'late': 0.176, 'none': 0.17} {'linear': 0.506, 'soft_a': 0.036, 'hard_a': 0.459, 'soft_b': 0.016, 'hard_b': 0.478} {'a': np.float64(0.518), 'b': np.float64(0.509)}
B15 986 frac 0.593 sh(marked) 0.378 sh(all) 0.364 {'negative': 0.465, 'positive': 0.419, 'changes': 0.116} {'late': 0.328, 'earl
[... 43 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && cat > common.py <<'E'
import sys,time,pickle; sys.path.insert(0,'entries/romo-1999')
import pwm,numpy as np,pandas as pd
from scipy import stats
pd.set_option('display.width',200); pd.set_option('display.max_columns',40)
T,sp=pickle.load(open('/tmp/claude-1001/d.pkl','rb')); N,dr=pwm.neurons(T,sp); B=[n for n in N if n.set=='B']
E
cat > e1.py <<'E'
from common import *
# chance rate by trials; calibrated trialwise regression; min duration
rows=[]; rng=np.random.default_rng(2)
def runlen(m):
    best=c=0
    for v in m:
        c=c+1 if v else 0; best=max(best,c)
    return best
for n in B:
    p=pwm.Prepared(n)
    if not p.enough: continue
    f=p.mark(need_sigmoid='minimal')
    def tw(b):
        x=b-b.mean(); D=p.D-p.D.mean(0); r=(x@D)/np.sqrt((x@x)*(D*D).sum(0)+1e-300); k=len(x)-2
        return (2*stats.t.sf(np.abs(r)*np.sqrt(k/(1-r*r)),k)<.01)
    row=dict(mk=n.monkey,n=p.n.min(),rate=p.rate.mean(),real=runlen(f['marked']),realtw=runlen(tw(p.base)))
    for k in range(3):
        b=rng.permutation(p.base); g=p.mark(b,need_sigmoid='minimal'); rows.append(row|dict(sh=runlen(g['marked']),shs=runlen(g['significant']),shtw=runlen(tw(b))))
R=pd.DataFrame(rows)
R['nb']=pd.cut(R.n,[1,4,6,8,11,15,19,25]); R['rb']=pd.cut(R.rate,[-1,1,5,20,500])
for c in ('sh','shs','shtw','real','realtw'): R[c+'_any']=R[c]>0
a=['real_any','sh_any','shs_any','realtw_any','shtw_any']
print(R.groupby(['mk','nb'],observed=True)[a].mean().round(3).join(R.groupby(['mk','nb'],observed=True).size().rename('k')).to_string())
print(R.groupby(['mk','rb'],observed=True)[a].mean().round(3).to_string()); print(R.groupby('mk')[a].mean().round(3))
for d in (1,5,10,15,20,30,40,50): print(d*10,'ms',{m:(round((r.real>=d).mean(),3),round((r.sh>=d).mean(),3),round((r.sh[r.real>=d]>=d).mean(),3)) for m,r in R.groupby('mk')})
E
cat > e2.py <<'E'
from common import *
# performance
for lab,q in (('A',T.set=='A'),('B14',(T.set=='B')&(T.monkey=='RR014')),('B15',(T.set=='B')&(T.monkey=='RR015')),('B',T.set=='B')):
    t=T[q]; g=t.groupby(['f1','f2']).hit; s=t.groupby(['file','f1','f2']).hit.mean().groupby(['f1','f2']).mean()
    print(lab,len(t)); print(pd.DataFrame({'pool':g.mean()*100,'n':g.size(),'sess':s*100}).round(1).T.to_string())
    print((t.f2<t.f1).groupby(t.f1).mean().round(3).to_dict())
# aux channel 9 pulses vs f1, clock
rows=[]
for i,r in T[T.valid].iterrows():
    a=sp[r.file,r.row][8]; a=a[(a>=r.SO1-5)&(a<r.SF1)]
    b=sp[r.file,r.row][8]; b=b[(b>=r.SO2-5)&(b<r.SF2)]
    rows.append((r.file[:3],r.f1,r.f2,(a[0]-r.SO1) if len(a) else np.nan, 1000/np.median(np.diff(a)) if len(a)>1 else np.nan,1000/np.median(np.diff(b)) if len(b)>1 else np.nan,len(a)))
d=pd.DataFrame(rows,columns='m f1 f2 lag hz hz2 n'.split()); d['ok']=(d.hz-d.f1).abs()<.05*d.f1+.3; d['ok2']=(d.hz2-d.f2).abs()<.05*d.f2+.3
print(d.groupby('m')[['lag','ok','ok2','n']].describe().T.to_string()); print(d.isna().mean()); print(d[~d.ok&d.hz.notna()].head(12))
# PU after; KU missing
print(T.groupby('monkey')[['KU','PU','PK','RW']].agg(lambda s:s.isna().mean()))
print(T.groupby(['monkey','hit'])[['KU','PK','RW']].agg(lambda s:s.isna().mean()))
q=T[T.monkey=='RR015']; print(((q.PU-q.SF2)).describe())
q=T[T.monkey=='RR014']; print(((q.PU-q.SF2)).describe())
E
cat > e3.py <<'E'
from common import *
rng=np.random.default_rng(3)
# fig3g, firing vs time, fig3af, fig2 for marked neurons
def go(name,s,pop):
    P=[p for p in (pwm.Prepared(n,s) for n in pop) if p.enough]
    R=pd.DataFrame([pwm.summarise(p) for p in P]); 
    M=np.array([m if isinstance(m,np.ndarray) else np.zeros(len(P[0].times),bool) for m in R['mask'].where(R.marked,None)])
    Sh=np.array([p.shuffled(rng)['marked'] for p in P])
    t=P[0].times
    def course(M,q,w=.05):
        e=np.floor(np.minimum(t,2.9999)/w+1e-9).astype(int); c=np.array([M[q][:,e==k].any(1).sum() for k in range(int(round(3/w)))]); k=len(c)//3
        return c[:k].max(),c[k:2*k].min(),c[2*k:].max()
    W=[]
    for p in P:
        idx=np.flatnonzero(p.keep); a=np.array([(p.neuron.trains[i]<1).sum() for i in idx]); b=np.array([((p.neuron.trains[i]>=p.neuron.delays[i]-1)).sum() for i in idx])
        W.append(stats.wilcoxon(a,b).pvalue if (a!=b).any() else 1.)
    R['w']=W
    for lab,q in (('A',R.set=='A'),('B14',(R.set=='B')&(R.monkey=='RR014')),('B15',(R.set=='B')&(R.monkey=='RR015')),('B',R.set=='B'),('all',R.set!='zz')):
        q=q.to_numpy(); m=R[q&R.marked.astype(bool)]
        shg=pd.Series([pwm.timing_group(t,x) for x in Sh[q] if x.any()]).value_counts().to_dict()
        print(name,lab,'n',q.sum(),'mk',len(m),'course',course(M,q),'shuf',course(Sh,q),'W<.01 marked',round((m.w<.01).mean(),3),'all',round((R[q].w<.01).mean(),3),'notpers',round((m.group!='persistent').mean(),3),'late',round((m.group=='late').sum()/q.sum(),3),'shlate',round(shg.get('late',0)/q.sum(),3), pd.crosstab(m.group,m.sign).to_dict() if name=='main' else '')
for k in sys.argv[1:]: go(k,pwm.READINGS[k],[n for n in N if n.set in 'AB'])
E
cat > e4.py <<'E'
from common import *
rng=np.random.default_rng(4)
from dataclasses import replace
for lab,pop in (('A',[n for n in N if n.set=='A']),('B14',[n for n in B if n.monkey=='RR014']),('B15',[n for n in B if n.monkey=='RR015'])):
  for rd in ('main','1b correct trials','2b t test on residuals','3b literal dof'):
    out={}
    for shuf in (0,1):
        c={}
        for n in pop:
            s=pwm.READINGS[rd]; k=n.recorded&(n.hit if s.correct_only else True); base=n.base[k]; fr=np.unique(n.base)
            if min((base==f).sum() for f in fr)<2: continue
            r=np.array([len(n.trains[i])/n.delays[i] for i in np.flatnonzero(k)])[:,None]
            if shuf: base=rng.permutation(base)
            me,se,_=pwm.condition_stats(r,base,fr); f=pwm.fits(fr,me,se,s)
            c['n']=c.get('n',0)+1
            if f['significant'][0] and f['q_sig'][0]>.05:
                for rule in 'ab':
                    if pwm.soft(f['mid'],f['width'],fr,rule)[0]:
                        kk=rule+('+' if f['slope'][0]>0 else '-'); c[kk]=c.get(kk,0)+1
        out['shuf' if shuf else 'real']=c
    print(lab,rd,out)
E
for f in e1 e2 e4; do v/bin/python $f.py > $f.txt 2>&1 & done
v/bin/python e3.py "main" "1b correct trials" "2b t test on residuals" "3b literal dof" "4b drop zero-s.e.m." > e3.txt 2>&1 & 
time wait; cat e1.txt e2.txt
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat e3.txt e4.txt; curl -s "https://crcnsarchive.s3-us-west-2.amazonaws.com/?list-type=2&delimiter=/" | grep -o '<Prefix>[^<]*' | sed 's/<Prefix>//' | tr '\n' ' '; date -u
```

```
real	1m35.151s
user	2m8.826s
sys	0m1.735s
                real_any  sh_any  shs_any  realtw_any  shtw_any    k
mk    nb                                                            
RR014 (4, 6]       0.300   0.183    0.233       0.250     0.050   60
      (6, 8]       0.200   0.133    0.200       0.200     0.133   15
      (8, 11]      0.326   0.225    0.246       0.217     0.087  138
      (11, 15]     0.579   0.240    0.262       0.443     0.107  420
      (15, 19]     0.455   0.288    0.318       0.455     0.061   66
      (19, 25]     0.571   0.169    0.190       0.506     0.104  231
RR015 (1, 4]       0.679   0.690    0.726       0.286     0.095   84
      (4, 6]       0.676   0.581    0.604       0.297     0.108  222
      (6, 8]       0.557   0.470    0.499       0.278     0.110  345
      (8, 11]      0.562   0.355    0.384       0.339     0.084  726
      (11, 15]     0.558   0.333    0.348       0.403     0.141  462
      (15, 19]     0.509   0.287    0.300       0.396     0.117  477
      (19, 25]     0.650   0.238    0.254       0.495     0.095  642
                 real_any  sh_any  shs_any  realtw_any  shtw_any
mk    rb                                                        
[... 109 more lines not kept]
```

Result: the fetched text is not kept.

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

Base directory for this skill: /tmp/claude-1001/bundled-skills/2.1.354/42faf8b15fe1dcfb67a0a1d59e395d98/dataviz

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
cat >> entries/romo-1999/pwm.py <<'E'


# --- whole populations --------------------------------------------------------

def permutations(population: list[Neuron], s: Settings, seeds) -> list[list[np.ndarray]]:
    """Per neuron, one permutation of its kept trials per seed. Each seed's generator runs through the
    neurons in order, so the result does not depend on how the work is split."""
    sizes = [int(((n.recorded | s.keep_empty) & (n.hit | (not s.correct_only))).sum()) for n in population]
    per_seed = []
    for value in seeds:
        rng = np.random.default_rng(value)
        per_seed.append([rng.permutation(k) for k in sizes])
    return [list(p) for p in zip(*per_seed)] if per_seed else [[] for _ in population]


def _one(job):
    neuron, s, perms = job
    p = Prepared(neuron, s)
    row = summarise(p)
    row["shuffled"] = []
    if p.enough:
        row["wilcoxon_p"] = first_last_test(p)
        for order in perms:
            f = p.mark(p.base[order], need_sigmoid="minimal")
            m = f["marked"]
            row["shuffled"].append(
                {"marked": bool(m.any()), "share_of_times": float(m.mean()), "mask": m,
                 "group": timing_group(p.times, m) if m.any() else None, "longest": longest_run(m)})
        row["longest"] = longest_run(row["mask"]) if row["marked"] else 0
    return row


def analyse(population: list[Neuron], s: Settings = MAIN, seeds=(), workers: int = 4) -> pd.DataFrame:
    """`summarise` for every neuron, with its labels shuffled once under each seed."""
    import multiprocessing as mp
    jobs = list(zip(population, [s] * len(population), permutations(population, s, seeds)))
    with mp.get_context("fork").Pool(workers) as pool:
        table = pd.DataFrame(pool.map(_one, jobs, chunksize=16))
    table["marked"] = table["marked"].eq(True)
    return table


def longest_run(mask) -> int:
    best = run = 0
    for v in mask:
        run = run + 1 if v else 0
        best = max(best, run)
    return best


def first_last_test(p: Prepared) -> float:
    """Paired Wilcoxon signed-rank P of spike counts in the first against the last second of the delay
    (criterion of firing-depends-on-time)."""
    n, idx = p.neuron, np.flatnonzero(p.keep)
    a = np.array([(n.trains[i] < 1).sum() for i in idx])
    b = np.array([(n.trains[i] >= n.delays[i] - 1).sum() for i in idx])
    return float(stats.wilcoxon(a, b).pvalue) if (a != b).any() else 1.0


def time_course(masks: np.ndarray, times: np.ndarray, width: float = 0.05) -> np.ndarray:
    """Neurons with a significantly monotonic time in each bin of the delay (Figure 3g)."""
    bins = np.minimum((times / width + 1e-6).astype(int), int(round(DELAY_S / width)) - 1)
    return np.array([masks[:, bins == b].any(1).sum() for b in range(bins.max() + 1)])


def whole_delay_fit(n: Neuron, s: Settings = MAIN, order_rng=None):
    """Figure 2e and 2f: mean and s.e.m. over trials of the rate in the whole delay, with both fits."""
    keep = n.recorded & (n.hit if s.correct_only else True)
    base, freqs = n.base[keep], np.unique(n.base)
    if min((base == f).sum() for f in freqs) < MIN_TRIALS:
        return None
    rate = np.array([len(n.trains[i]) / n.delays[i] for i in np.flatnonzero(keep)])[:, None]
    if order_rng is not None:
        base = order_rng.permutation(base)
    mean, sem, _ = condition_stats(rate, base, freqs)
    f = fits(freqs, mean, sem, s)
    passes = bool(f["significant"][0] and f["q_sig"][0] > Q_FIT)
    out = {"file": n.file, "electrode": n.electrode, "monkey": n.monkey, "set": n.set, "passes": passes,
           "slope": f["slope"][0], "p": f["p"][0], "q_sig": f["q_sig"][0], "q_lin": f["q_lin"][0],
           "mid": f["mid"][0], "width": f["width"][0], "freqs": freqs, "mean": mean[0], "sem": sem[0]}
    for rule in "ab":
        out[f"soft_{rule}"] = passes and bool(soft(f["mid"], f["width"], freqs, rule)[0])
    return out


def logistic_curve(row, x):
    """The weighted least-squares logistic of a `whole_delay_fit` row at frequencies x."""
    g = lambda v: 1 / (1 + np.exp(-(v - row["mid"]) / row["width"]))
    A = np.column_stack([np.ones(len(row["freqs"])), g(row["freqs"])]) / row["sem"][:, None]
    a, b = np.linalg.lstsq(A, row["mean"] / row["sem"], rcond=None)[0]
    return a + b * g(x)
E
cd $TMPDIR && cat > syn.py <<'E'
from common import *
from scipy.optimize import curve_fit
rng=np.random.default_rng(0); x=np.array([10,14,18,24,30,34.])
# logistic vs multi-start curve_fit
Y=[];W=[];C=[]
for k in range(60):
    m,s=rng.uniform(10,34),np.exp(rng.uniform(np.log(.5),np.log(30))); y=5+10/(1+np.exp(-(x-m)/s))+rng.normal(0,1,6); sd=rng.uniform(.6,1.5,6)
    best=np.inf
    for m0 in (12,18,24,30):
        for s0 in (1,4,15):
            try:
                p,_=curve_fit(lambda x,a,b,m,s:a+b/(1+np.exp(-(x-m)/s)),x,y,p0=(5,10,m0,s0),sigma=sd,bounds=([-np.inf,-np.inf,10,.2],[np.inf,np.inf,34,120]),max_nfev=2000); best=min(best,(((y-(p[0]+p[1]/(1+np.exp(-(x-p[2])/p[3]))))/sd)**2).sum())
            except Exception: pass
    Y.append(y);W.append(1/sd**2);C.append(best)
t=time.time(); f=pwm.fit_logistic(x,np.array(Y),np.array(W),10.,34.,120.); d=f[:,0]-np.array(C); print('chi2 mine-scipy max/min',d.max(),d.min())
# null calibration of the slope test, by trials per base
for n in (5,10,20,200):
    base=np.repeat(x,n); D=rng.normal(10,3,(6*n,20000)); m,se,_=pwm.condition_stats(D,base,x); r=pwm.fits(x,m,se,pwm.MAIN,'minimal'); r2=pwm.fits(x,m,se,pwm.READINGS['2b t test on residuals'],'minimal')
    print(n,'null pointwise slope P<.01:',r['significant'].mean(),'residual t:',r2['significant'].mean())
    if n==200: print('Q_lin uniform? ',np.mean(r['q_lin']<.05), 'slope check', np.abs(r['slope'][:3]-[np.polyfit(x,m[i],1,w=1/se[i])[0] for i in range(3)]).max())
# density: integral & edge
tr=[np.sort(rng.uniform(0,3,30000))]; print('flat density',pwm.densities(tr,[3.],np.array([0,.1,1.5,3.])))
# rates in same session runs
s=T[T.set=='B'].groupby('session').file.nunique(); print(s[s>1])
E
cat > pop.py <<'E'
from common import *
t=time.time(); sd=[pwm.seed('shuffle-false-positive-rate',k) for k in (0,1000,2000,3000,4000)]
R=pwm.analyse(B,pwm.MAIN,sd); print(len(R),time.time()-t)
R=R[R.enough]
for m in ('RR014','RR015'):
    r=R[R.monkey==m]; k=r[r.marked]; print(m,[round(np.mean([x[i]['marked'] for x in k.shuffled]),3) for i in range(5)],[round(np.mean([x[i]['marked'] for x in r.shuffled]),3) for i in range(5)],'late real',round((k.group=='late').sum()/len(r),3),[round(np.mean([x[i]['group']=='late' for x in r.shuffled]),3) for i in range(5)],'pointwise',np.mean([x[0]['share_of_times'] for x in r.shuffled]))
E
v/bin/python syn.py & v/bin/python pop.py > pop.txt; wait; cat pop.txt
```

```
chi2 mine-scipy max/min 0.0005681347860868602 -3.087021127612388e-08
5 null pointwise slope P<.01: 0.08245 residual t: 0.00935
10 null pointwise slope P<.01: 0.0326 residual t: 0.01005
20 null pointwise slope P<.01: 0.0185 residual t: 0.0103
200 null pointwise slope P<.01: 0.0095 residual t: 0.009
Q_lin uniform?  0.052 slope check 4.388850394221322e-16
flat density [[ 9972.62587354 10032.38894471  9934.95230029  9976.5821403 ]]
session
R15035    2
R15121    2
R15158    2
Name: file, dtype: int64
1306 11.180822610855103
RR014 [np.float64(0.191), np.float64(0.159), np.float64(0.172), np.float64(0.217), np.float64(0.166)] [np.float64(0.229), np.float64(0.19), np.float64(0.158), np.float64(0.203), np.float64(0.181)] late real 0.094 [np.float64(0.071), np.float64(0.065), np.float64(0.058), np.float64(0.055), np.float64(0.061)] pointwise 0.017983067195370274
RR015 [np.float64(0.357), np.float64(0.334), np.float64(0.388), np.float64(0.362), np.float64(0.355)] [np.float64(0.332), np.float64(0.338), np.float64(0.367), np.float64(0.341), np.float64(0.333)] late real 0.189 [np.float64(0.11), np.float64(0.121), np.float64(0.131), np.float64(0.109), np.float64(0.124)] pointwise 0.030001415161092504
Shell cwd was reset to
```

**Agent calls Bash**

```bash
sed -n 1,60p /tmp/claude-1001/bundled-skills/2.1.354/42faf8b15fe1dcfb67a0a1d59e395d98/dataviz/references/palette.md
cat > entries/romo-1999/requirements.in <<'E'
matplotlib
numba
numpy
pandas
requests
scipy
E
cat > entries/romo-1999/entry.yaml <<'E'
schema_version: 1
name: romo-1999
type: reproduction
title: Parametric working memory in monkey prefrontal cortex (Romo et al. 1999)
description: Tests the findings of Romo, Brody, Hernandez and Lemus (1999) on CRCNS pfc-4, spike trains of
  prefrontal neurons in two monkeys that compared two vibrations separated by a 3-s delay. It checks task
  performance per stimulus pair, applies the paper's marking of monotonic delay activity under every reading
  its Methods allow, and compares it with shuffled base frequencies.
license: Apache-2.0
notebooks:
- path: reproduce_romo_1999.ipynb
  title: Reproducing Romo et al. (1999) from CRCNS pfc-4
  runtime_minutes: 4
helpers:
- pwm.py
related:
- id: crcns:pfc-4/unversioned
  relation: uses_data
- id: doi:10.1038/20939
  relation: reproduces
E
head -30 schemas/claims.schema.json >/dev/null; python tools/entry.py lock entries/romo-1999 2>&1 | tail -5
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
[... 41 more lines not kept]
````

**Agent calls Bash**

```bash
cat > $TMPDIR/build.py <<'PYEOF'
import nbformat as nbf, sys, os, hashlib
sys.path.insert(0, os.path.dirname(__file__))
try: from texts import X
except ImportError: X = {}
cells=[]
def md(key, default=""):
    s = X.get(key, default or f"TODO {key}")
    c = nbf.v4.new_markdown_cell(s.strip()); c.id = "m-"+key.replace(":","-")[:58]; cells.append(c)
n=[0]
def code(src, *tags):
    n[0]+=1
    c = nbf.v4.new_code_cell(src.strip()); c.id=f"c{n[0]:02d}"
    if tags: c.metadata["tags"]=list(tags)
    cells.append(c)

md("header")
code('''
import time
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

import pwm

pd.set_option("display.width", 200, "display.max_columns", 40, "display.max_rows", 200)
plt.rcParams.update({"axes.spines.top": False, "axes.spines.right": False, "font.size": 9, "figure.dpi": 110})
BLUE, ORANGE, GREY = "#257de0", "#f47230", "0.6"

started = time.time()
print("MD5 of data.tar.gz in checksums.md5 today:", pwm.published_md5(), "; recorded here:", pwm.MD5)
trials, spikes = pwm.load()      # crcns pfc-4, version unversioned, streamed from the archive
print(f"loaded {trials.file.nunique()} runs and {len(trials)} trials in {time.time() - started:.0f} s")
''')
md("check0")
code('''
print("Runs per region and stimulus set (A, B: the paper's sets; B42: set B with 42 for 44 Hz):")
print(pd.crosstab(trials.drop_duplicates("file").region, trials.drop_duplicates("file").set, margins=True).to_string())
print("\\nTrials per region and set:"); print(pd.crosstab(trials.region, trials.set, margins=True).to_string())
print("\\nColumns:", [c for c in trials.columns if c not in ("file", "region", "row", "monkey", "session", "set", "delay", "valid")], "+ spikes")
print("\\nDelay, SF1 to SO2 (s):", trials.delay.describe()[["min", "50%", "max"]].to_dict(), "; trials without a delay:", int(trials.delay.isna().sum()))
print("Base stimulus, SO1 to SF1 (ms), counts by 10 ms:", (trials.SF1 - trials.SO1).round(-1).value_counts().to_dict())
print("Trials left out of the delay analysis (delay not 2.9 to 3.2 s):", int((~trials.valid).sum()))
print("hit:", trials.hit.value_counts().to_dict())
population, dropped = pwm.neurons(trials, spikes)
table = pd.DataFrame([{"monkey": n.monkey, "region": n.region, "set": n.set, "rate": np.mean([len(t) for t in n.trains]) / 3,
                       "min_trials": min((n.base == f).sum() for f in np.unique(n.base))} for n in population])
print("\\nElectrodes with spikes, per region and set:"); print(pd.crosstab(table.region, table.set, margins=True).to_string())
print("Electrodes without a spike in the run (dropped):", len(dropped))
print("Delay firing rate (spikes/s), quantiles:", table.rate.quantile([0, .05, .25, .5, .75, .95, 1]).round(2).to_dict())
print("Fewest trials per base frequency, median over electrodes:"); print(table.groupby(["monkey", "set"]).min_trials.describe()[["min", "50%", "max"]].to_string())
last = max(max((s.max() for s in v[:7] if len(s)), default=0) for v in spikes.values())
unsorted = sum((np.diff(s) <= 0).any() for v in spikes.values() for s in v[:7] if len(s) > 1)
print(f"Latest spike {last:.0f} ms, last comparison ends {trials.SF2.max():.0f} ms; trains with unsorted times: {unsorted}")
seen = {}
for (file, row), v in spikes.items():
    for e, s in enumerate(v[:7]):
        if len(s) >= 8:
            seen.setdefault(s.tobytes(), []).append((file, row, e + 1))
print("Trains of 8 or more spikes that occur twice anywhere:", sum(len(v) > 1 for v in seen.values()), "of", len(seen))
''', "sanity")
md("check1")
code('''
# Clock and labels. (1) Auxiliary cell 9 against f1, f2 and the event times. (2) The electrodes' own spikes:
# in 250-ms windows around SO1, the share of electrodes whose count depends on f1 (P < 0.01, linear regression
# over trials), with the true labels. (3) Per run, a change of rate at SO1 on any electrode.
rows = []
for r in trials[trials.valid].itertuples():
    aux = spikes[r.file, r.row][8]
    a, b = aux[(aux >= r.SO1 - 5) & (aux < r.SF1)], aux[(aux >= r.SO2 - 5) & (aux < r.SF2)]
    rows.append((r.monkey, r.f1, r.f2, a[0] - r.SO1, 1000 / np.median(np.diff(a)), 1000 / np.median(np.diff(b))))
aux = pd.DataFrame(rows, columns=["monkey", "f1", "f2", "lag", "hz1", "hz2"])
print("Cell 9: first pulse after SO1 (ms), median", aux.lag.median().round(2), "; pulse rate within 5% of f1 in",
      f"{(abs(aux.hz1 / aux.f1 - 1) < .05).mean():.4f} and of f2 in {(abs(aux.hz2 / aux.f2 - 1) < .05).mean():.4f} of {len(aux)} trials")

edges = np.arange(-1000, 1001, 250)
tuned, response = {m: [] for m in ("RR014", "RR015")}, []
for file, t in trials[trials.valid & trials.set.isin(["A", "B", "B42"])].groupby("file"):
    f1, best = t.f1.to_numpy(), 1.0
    for e in range(7):
        counts = np.array([np.histogram(spikes[file, r][e] - so, edges)[0] for r, so in zip(t.row, t.SO1)])
        if counts.sum() < 20:
            continue
        tuned[t.monkey.iloc[0]].append([stats.linregress(f1, c).pvalue < .01 if c.std() > 0 else False for c in counts.T])
        before, during = counts[:, 2:4].sum(1), counts[:, 4:6].sum(1)
        if (before != during).any():
            best = min(best, stats.wilcoxon(before, during).pvalue * 7)
    response.append((file, best))
print("\\nShare of electrodes whose count depends on f1, by window from SO1 (ms):")
print(pd.DataFrame({m: np.mean(v, 0) for m, v in tuned.items()}, index=[f"{a} to {a + 250}" for a in edges[:-1]]).T.round(3).to_string())
response = pd.DataFrame(response, columns=["run", "p"])
print(f"\\nRuns with a rate change at SO1 on some electrode (Wilcoxon, P x 7 < 0.05): {(response.p < .05).sum()} of {len(response)}")
print("Runs without:", response[response.p >= .05].run.tolist())
''', "sanity")
md("check2")
code('''
# Which runs could be the paper's: stimulus set, delay and monkey of every run. (trials, spikes = pwm.load())
runs = trials[trials.valid].groupby("file").agg(monkey=("monkey", "first"), set=("set", "first"), trials=("row", "size"),
                                                longest_delay_s=("delay", "max"))
print("Monkeys:", runs.monkey.unique().tolist(), "(the paper has four)")
print("Runs with the paper's set A:"); print(runs[runs.set == "A"].to_string())
print("Longest delay in any run:", runs.longest_delay_s.max().round(3), "s (the paper also used 6 s)")
print("Neurons with set A: the paper 493;", "here", int(((table.set == "A")).sum()), "electrodes with spikes, all in", table[table.set == "A"].monkey.unique().tolist())
''', "finding-set-a-and-6s-missing")
code('''
# Response events by monkey: share of trials with no value, and the time of PU after the comparison ends.
events = trials[trials.valid]
print("Share of trials with an empty field:"); print(events.groupby("monkey")[["KU", "PU", "PK", "RW"]].agg(lambda s: s.isna().mean()).round(3).to_string())
print("PU minus SF2 (ms):"); print((events.PU - events.SF2).groupby(events.monkey).describe()[["5%"] if False else ["min", "25%", "50%", "75%", "max"]].round(0).to_string())
''', "finding-response-times")
code('''
# Electrodes whose unit has whole trials without a spike although it fires at 5 or more spikes per trial otherwise.
rows = []
for file, t in trials.groupby("file"):
    for e in range(7):
        counts = np.array([len(spikes[file, r][e]) for r in t.row])
        if counts.any():
            rows.append((file, e + 1, len(counts), int((counts == 0).sum()), pwm.longest_run(counts == 0), counts[counts > 0].mean()))
silent = pd.DataFrame(rows, columns=["run", "electrode", "trials", "empty", "longest_empty_run", "spikes_in_others"])
lost = silent[(silent.spikes_in_others >= 5) & (silent.longest_empty_run >= 10)]
print(f"{len(lost)} of {len(silent)} electrodes have 10 or more empty trials in a row and 5 or more spikes in a mean other trial")
print(lost.sort_values("longest_empty_run", ascending=False).head(8).round(0).to_string(index=False))
print("Electrodes with fewer than 20 spikes in the whole run:", int((silent.spikes_in_others * (silent.trials - silent.empty) < 20).sum()))
''', "finding-lost-units")
code('''
# Electrodes against the number of neurons the paper reports for set B; columns that could flag a selection.
print("Set B, electrodes with spikes:", table[table.set == "B"].monkey.value_counts().to_dict(), "; the paper: 123 neurons judged task-related")
print("Columns of `result`:", ["class", "trial", "hit", "f1", "f2", "spikes", "PD", "KD", "SO1", "SO2", "SF1", "SF2", "KU", "PU", "PK", "RW", "of1", "of2"])
''', "finding-no-task-related-flag")
code('''
# Stimulus sets other than the one the data description gives, and the columns of1 and of2.
runs["f1_values"] = trials.groupby("file").f1.apply(lambda s: " ".join(str(int(v)) for v in sorted(s.unique())))
described = runs.f1_values == "10 14 18 24 30 34"
print(f"Runs whose f1 values are 10 14 18 24 30 34, as described: {described.sum()} of {len(runs)}; others:")
print(runs[~described].groupby(["monkey", "f1_values"]).size().to_string())
print("Runs with 34>42 in place of 34>44:", int((runs.set == "B42").sum()))
print("Trials where of1 differs from f1:", int((trials.of1 != trials.f1).sum()), "; of2 from f2:", int((trials.of2 != trials.f2).sum()), "; largest of2:", trials.of2.max())
print("Trial without a base or comparison onset:"); print(trials[~trials.valid][["file", "row", "SO1", "SF1", "SO2", "SF2"]].to_string())
''', "finding-other-sets-and-columns")
code('''
# Runs of one session (same number, other suffix): do the electrodes hold the same units? Correlation of log rates.
rate = pd.DataFrame([{"file": n.file, "session": n.session, "set": n.set, "electrode": n.electrode,
                      "rate": np.log10(np.mean([len(t) for t in n.trains]) / 3 + .1)} for n in population])
pairs = rate.merge(rate, on=["session", "electrode"]); pairs = pairs[pairs.file_x < pairs.file_y]
print("Pairs of runs of one session:", sorted({(a, b, x, y) for a, b, x, y in zip(pairs.file_x, pairs.file_y, pairs.set_x, pairs.set_y)}))
print(f"Same electrode in two runs of a session: r of log rate = {np.corrcoef(pairs.rate_x, pairs.rate_y)[0, 1]:.2f} over {len(pairs)} pairs")
first = rate.drop_duplicates(["session", "electrode"]); nxt = first.assign(session=first.session.str[:3] + (first.session.str[3:].astype(int) + 1).astype(str).str.zfill(3))
neighbour = first.merge(nxt, on=["session", "electrode"])
print(f"Same electrode in consecutive sessions: r = {np.corrcoef(neighbour.rate_x, neighbour.rate_y)[0, 1]:.2f} over {len(neighbour)} pairs")
''', "sanity")
md("check3")

md("c:perf")
code('''
PAPER_B = {(10, 18): 82, (14, 22): 89, (18, 26): 85, (24, 32): 89, (30, 38): 94, (34, 44): 95, (10, 6): 93, (14, 8): 91,
           (18, 10): 94, (24, 16): 90, (30, 22): 89, (34, 26): 82}
PAPER_A = {(10, 18): 91, (14, 22): 92, (18, 26): 95, (22, 30): 96, (26, 34): 94, (18, 10): 96, (22, 14): 96, (26, 18): 97,
           (30, 22): 96, (34, 26): 91}


def performance(t, paper):
    pooled = t.groupby(["f1", "f2"]).hit.mean() * 100
    sessions = (t.groupby(["file", "f1", "f2"]).hit.mean() * 100).groupby(["f1", "f2"]).mean()
    out = pd.DataFrame({"paper": paper, "pooled": {k: pooled[k] for k in paper}, "sessions": {k: sessions[k] for k in paper},
                        "trials": {k: int((t.f1.eq(k[0]) & t.f2.eq(k[1])).sum()) for k in paper}})
    return out


setb = trials[trials.set == "B"]
perf = {m: performance(setb if m == "both" else setb[setb.monkey == m], PAPER_B) for m in ("RR014", "RR015", "both")}
for m, p in perf.items():
    print(f"{m}: {setb[setb.monkey.eq(m) | (m == 'both')].file.nunique()} runs"); print(p.T.round(1).to_string())
    for reading in ("pooled", "sessions"):
        d = p[reading] - p.paper
        print(f"  {reading}: {(d.abs() <= .1 * p.paper).sum()} of 12 pairs within 10%; largest difference {d.abs().max():.1f} points; "
              f"mean absolute difference {d.abs().mean():.1f}; r with the paper {np.corrcoef(p[reading], p.paper)[0, 1]:.2f}")
fig, ax = plt.subplots(figsize=(4, 3.6))
for m, colour, marker in (("RR014", BLUE, "o"), ("RR015", ORANGE, "s")):
    ax.scatter(perf[m].paper, perf[m].pooled, color=colour, marker=marker, s=40, edgecolor="white", label=m)
ax.plot([75, 100], [75, 100], color=GREY, lw=1)
ax.set(xlabel="paper, Figure 1c (% correct)", ylabel="this data set, trials pooled (% correct)", xlim=(75, 100), ylim=(75, 100))
ax.legend(frameon=False); plt.tight_layout(); plt.show()
print("All 24 points lie inside the axes; pooled values range", min(p.pooled.min() for p in perf.values()).round(1), "to", max(p.pooled.max() for p in perf.values()).round(1))
''', "claim:fig1c-setb-performance")
md("r:perfB")
md("c:perfA")
code('''
seta = trials[trials.set == "A"]
p = performance(seta, PAPER_A)
print(f"Set A: {seta.file.nunique()} runs, {len(seta)} trials, monkeys {seta.monkey.unique().tolist()}"); print(p.T.round(1).to_string())
print("Binomial standard error of the pooled values (points):", (100 * np.sqrt(p.pooled / 100 * (1 - p.pooled / 100) / p.trials)).round(1).tolist())
for reading in ("pooled", "sessions"):
    inside = (p[reading] - p.paper).abs() <= .1 * p.paper
    print(f"{reading}: {inside.sum()} of 10 pairs within 10%; outside: {[k for k in p.index if not inside[k]]}")
print("Per cent correct per run:", (seta.groupby("file").hit.mean() * 100).round(1).to_dict())
''', "claim:fig1b-seta-performance")
md("r:perfA")
md("c:motor")
code('''
P = (seta.f2 < seta.f1).groupby(seta.f1).mean()
print("Set A, share of trials with the comparison lower than the base:"); print(P.round(3).to_string())
print("Never falls as the base rises:", bool((P.diff().dropna() >= -0.0).all()))
''', "claim:seta-motor-probability")
code('''
pairs_b = pd.DataFrame(sorted(pwm.SET_B), columns=["f1", "f2"])
out = pd.DataFrame({"over pairs": (pairs_b.f2 < pairs_b.f1).groupby(pairs_b.f1).mean()})
for m in ("RR014", "RR015", "both"):
    t = setb if m == "both" else setb[setb.monkey == m]
    out["trials, " + m] = (t.f2 < t.f1).groupby(t.f1).mean()
print("Set B, share with the comparison lower than the base:"); print(out.round(3).to_string())
per_run = (setb.f2 < setb.f1).groupby([setb.file, setb.f1]).mean()
print("Over single runs, lowest and highest value at any base frequency:", per_run.min().round(2), per_run.max().round(2))
''', "claim:setb-motor-probability")
md("r:motor")

md("c:marking")
code('''
FPR = [pwm.seed("shuffle-false-positive-rate", k) for k in (0, 1000, 2000, 3000, 4000)]
ENC = [pwm.seed("setb-encodes-base-not-motor", k) for k in (0, 1000, 2000, 3000, 4000)]
ab = [n for n in population if n.set in "AB"]
clock = time.time()
results = {name: pwm.analyse(ab, s, FPR + ENC if name == "main" else FPR[:1] + ENC[:1])
           for name, s in (pwm.READINGS | pwm.VARIANTS).items()}
print(f"{len(results)} settings in {time.time() - clock:.0f} s")
MONKEYS = ("RR014", "RR015", "both")


def select(name, which, enough=True):
    """Neurons of one stimulus set and monkey under one reading: which is 'A' or a set B monkey."""
    r = results[name]
    r = r[r.set.eq("A")] if which == "A" else r[r.set.eq("B") & (r.monkey.eq(which) | (which == "both"))]
    return r[r.enough] if enough else r


def shuffled_share(r, k, group=None):
    hit = [x[k]["marked"] if group is None else x[k]["group"] == group for x in r.shuffled]
    return np.mean(hit) if len(r) else np.nan


rows = []
for name in results:
    for m in MONKEYS:
        r, everyone = select(name, m), select(name, m, False)
        f = r.marked.mean()
        rows.append({"reading": name, "monkey": m, "neurons": len(r), "too few trials": len(everyone) - len(r), "marked": int(r.marked.sum()),
                     "fraction": f, "by criterion alone": "reproduced" if abs(f - .69) <= .069 else "partial" if f > .5 else "not",
                     "shuffled, marked neurons": shuffled_share(r[r.marked], 0), "shuffled, all": shuffled_share(r, 0)})
marking = pd.DataFrame(rows)
print("Set B. Paper: 85 of 123 neurons (0.69); shuffled 13 of 318 (0.04). The first five are readings, the rest variants.")
print(marking.round(3).to_string(index=False))
right = select("main", "RR015"); print("\\nMain reading, RR015 by hemisphere:", right.groupby("region").marked.agg(["mean", "size"]).round(3).to_dict("index"))
''', "claim:setb-monotonic-fraction")
code('''
# Variants of the population. (1) Neurons with a rate change in the base, delay or comparison period against the
# 500 ms before the base stimulus (Wilcoxon, P < 0.01 in any): a stand-in for "judged task-related", not the paper's.
# (2) One run per session. (3) With the runs that use 34>42.
index = trials.set_index(["file", "row"])
task = {}
for n in ab:
    t = index.loc[n.file]; t = t[t.valid]
    c = np.array([[((s >= a) & (s < b)).sum() / (b - a) for a, b in ((r.SO1 - 500, r.SO1), (r.SO1, r.SF1), (r.SF1, r.SO2), (r.SO2, r.SF2))]
                  for r, s in ((r, spikes[n.file, r.Index][n.electrode - 1]) for r in t.itertuples())])[n.recorded]
    task[n.key] = any(stats.wilcoxon(c[:, 0], c[:, k]).pvalue < .01 for k in (1, 2, 3) if (c[:, 0] != c[:, k]).any())
r = select("main", "both").copy(); r["task"] = [task[k] for k in zip(r.file, r.electrode)]
b42 = pwm.analyse([n for n in population if n.set == "B42"]); b42 = b42[b42.enough]
once = r[~r.duplicated(["session", "electrode"])]
for m in MONKEYS:
    q = r[r.monkey.eq(m) | (m == "both")]; o = once[once.monkey.eq(m) | (m == "both")]
    print(f"{m}: rate change {q.task.sum()} of {len(q)} neurons, marked {q[q.task].marked.mean():.3f}, shuffled {shuffled_share(q[q.task], 0):.3f}; "
          f"one run per session {o.marked.mean():.3f} of {len(o)}")
q = pd.concat([select("main", "RR014"), b42]); print(f"RR014 with the 34>42 runs: {q.marked.mean():.3f} of {len(q)}")
''')
md("r:setbfrac")
md("c:shuffle")
code('''
rows = []
for m in MONKEYS + ("A",):
    r = select("main", m); k = r[r.marked]
    rows.append({"neurons": "set A" if m == "A" else "set B, " + m, "marked": len(k), **{f"seed +{1000 * i}": shuffled_share(k, i) for i in range(5)}})
print("Main reading: share of the marked neurons marked again after shuffling (paper 0.04, tolerance 0.022):")
print(pd.DataFrame(rows).round(3).to_string(index=False))
print("\\nOther readings, claim's seed:")
print(marking.pivot(index="reading", columns="monkey", values="shuffled, marked neurons").loc[list(results)].round(3).to_string())
r = select("main", "both"); r = r.assign(sh=[np.mean([x[i]["marked"] for i in range(5)]) for x in r.shuffled],
        times=[np.mean([x[i]["share_of_times"] for i in range(5)]) for x in r.shuffled], bin=pd.cut(r.min_trials, [1, 4, 6, 8, 11, 15, 19, 30]))
print("\\nMain reading, all set B neurons, mean of five shuffles, by the fewest trials per base frequency:")
print(r.groupby(["monkey", "bin"], observed=True).agg(neurons=("sh", "size"), shuffled_marked=("sh", "mean"), share_of_times=("times", "mean"), marked=("marked", "mean")).round(3).to_string())
''', "claim:shuffle-false-positive-rate")
code('''
# Where the excess comes from. (1) Size of the slope test on synthetic gaussian data with no effect.
# (2) A test over trials (linear regression, P < 0.01) at any delay time on shuffled labels, which is not a reading.
# (3) A least duration for the marked times, which the Methods do not mention, as a variant.
rng = np.random.default_rng(pwm.seed("shuffle-false-positive-rate", 1))
x = np.array([10, 14, 18, 24, 30, 34.0])
for k in (5, 10, 20, 200):
    base = np.repeat(x, k)
    mean, sem, _ = pwm.condition_stats(rng.normal(10, 3, (6 * k, 20000)), base, x)
    print(f"{k} trials per frequency, no effect: slope P < 0.01 in {pwm.fits(x, mean, sem, pwm.MAIN, 'minimal')['significant'].mean():.4f} (from s.e.m.), "
          f"{pwm.fits(x, mean, sem, pwm.READINGS['2b t test on residuals'], 'minimal')['significant'].mean():.4f} (residuals)")
rows = []
for n in (n for n in ab if n.set == "B"):
    p = pwm.Prepared(n)
    if p.enough:
        d = p.D - p.D.mean(0)
        for labels, b in (("true", p.base), ("shuffled", rng.permutation(p.base))):
            z = b - b.mean(); c = (z @ d) / np.sqrt((z @ z) * (d * d).sum(0) + 1e-300)
            rows.append((n.monkey, labels, (2 * stats.t.sf(abs(c) * np.sqrt((len(z) - 2) / (1 - c * c)), len(z) - 2) < .01).any()))
print("\\nRegression over trials, P < 0.01 at any delay time:")
print(pd.DataFrame(rows, columns=["monkey", "labels", "marked"]).groupby(["monkey", "labels"]).marked.mean().unstack().round(3).to_string())
rows = []
for ms in (10, 100, 200, 300, 400, 500):
    for m in ("RR014", "RR015"):
        r = select("main", m); true = r.longest * 10 >= ms
        rows.append({"least duration (ms)": ms, "monkey": m, "marked": true.mean(), "shuffled, marked neurons": np.mean([x[i]["longest"] * 10 >= ms for x in r[true].shuffled for i in range(5)])})
print("\\nMain reading with a least duration of the significant times:"); print(pd.DataFrame(rows).pivot(index="least duration (ms)", columns="monkey").round(3).to_string())
''')
md("r:shuffle")

md("c:setbdep")
code('''
rows = []
for name in results:
    for m in MONKEYS:
        k = select(name, m); k = k[k.marked]; s = k.sign.value_counts()
        pos, neg, ch = (s.get(v, 0) / len(k) for v in ("positive", "negative", "changes"))
        verdict = "reproduced" if abs(pos - .69) <= .069 and abs(neg - .29) <= .029 else "partial" if pos > neg > ch else "not"
        rows.append((name, m, len(k), pos, neg, ch, verdict))
print("Set B signs. Paper: positive 0.69, negative 0.29, changing 1 of 85.")
print(pd.DataFrame(rows, columns=["reading", "monkey", "marked", "positive", "negative", "changes", "by criterion alone"]).round(3).to_string(index=False))
''', "claim:setb-sign")
code('''
rows = []
for name in results:
    for m in MONKEYS:
        k = select(name, m); k = k[k.marked]; g = k.group.value_counts()
        e, p, l, o = (g.get(v, 0) / len(k) for v in ("early", "persistent", "late", "none"))
        ok = abs(e - .38) <= .038 and abs(p - .35) <= .035 and abs(l - .19) <= .019
        rows.append((name, m, len(k), e, p, l, o, "reproduced" if ok else "partial" if e > p > l and e + p + l > .5 else "not"))
print("Set B timing groups. Paper: early 0.38, persistent 0.35, late 0.19. All runs have a fixed 3-s delay, so readings (a) and (b) coincide.")
print(pd.DataFrame(rows, columns=["reading", "monkey", "marked", "early", "persistent", "late", "none", "by criterion alone"]).round(3).to_string(index=False))
''', "claim:setb-timing-groups")
code('''
def shapes(k):
    total = k.n_times.sum()
    out = {"linear": k.linear.sum() / total}
    for rule in "ab":
        out |= {f"soft {rule}": k[f"soft_{rule}"].sum() / total, f"hard {rule}": k[f"hard_{rule}"].sum() / total,
                f"smooth {rule}, pooled": (k.linear + k[f"soft_{rule}"]).sum() / total,
                f"smooth {rule}, per neuron": ((k.linear + k[f"soft_{rule}"]) / k.n_times).mean()}
    return out


rows = []
for name in results:
    for m in MONKEYS:
        k = select(name, m); rows.append({"reading": name, "monkey": m} | shapes(k[k.marked]))
print("Set B, share of significantly monotonic delay time by best fit. Paper: linear or soft 0.69 (tolerance 0.069).")
print(pd.DataFrame(rows).round(3).to_string(index=False))
''', "claim:setb-smooth-shape")
code('''
rows = []
for name in results:
    for m in MONKEYS:
        r = select(name, m)
        for i in (range(5) if name == "main" else range(1)):
            k = i + (5 if name == "main" else 1)          # the shuffles made with this claim's seeds
            rows.append((name, m, f"+{1000 * i}", len(r), r.marked.mean(), shuffled_share(r, k), (r.group == "late").mean(), shuffled_share(r, k, "late")))
enc = pd.DataFrame(rows, columns=["reading", "monkey", "seed", "neurons", "monotonic", "shuffled", "late", "late, shuffled"])
enc["both exceed"] = (enc.monotonic > enc.shuffled) & (enc.late > enc["late, shuffled"])
print(enc.round(3).to_string(index=False)); print("Rows where both shares exceed their shuffled values:", enc["both exceed"].sum(), "of", len(enc))
''', "claim:setb-encodes-base-not-motor")
md("r:setbdep")

md("c:seta")
code('''
rows = []
for name in list(pwm.READINGS):
    r = select(name, "A"); k = r[r.marked]; s, g = k.sign.value_counts(normalize=True), k.group.value_counts(normalize=True); h = shapes(k)
    rows.append({"reading": name, "neurons": len(r), "marked": len(k), "fraction": r.marked.mean(), "shuffled, marked": shuffled_share(k, 0), "shuffled, all": shuffled_share(r, 0),
                 "positive": s.get("positive", 0), "negative": s.get("negative", 0), "changes": s.get("changes", 0), "early": g.get("early", 0),
                 "persistent": g.get("persistent", 0), "late": g.get("late", 0), "none": g.get("none", 0), "linear": h["linear"], "soft a": h["soft a"], "hard a": h["hard a"]})
print("Set A runs of RR014. Paper (first three monkeys): fraction 0.65; positive 0.50, negative 0.44, changes 0.05; early 0.34, persistent 0.23,")
print("late 0.33, none 0.10; linear 0.40, soft 0.21, hard 0.39; shuffled 0.04.")
print(pd.DataFrame(rows).round(3).set_index("reading").T.to_string())
r = select("main", "A", False); print("\\nFewest trials per base frequency by run:", r.groupby("file").min_trials.max().to_dict())
''', "claim:seta-monotonic-fraction")
md("r:seta")

md("c:fig2")
code('''
rows = []
examples = {}
for name, s in pwm.READINGS.items():
    for label, keep in (("A", lambda n: n.set == "A"), ("B, RR014", lambda n: n.set == "B" and n.monkey == "RR014"), ("B, RR015", lambda n: n.set == "B" and n.monkey == "RR015")):
        for kind in ("true", "shuffled"):
            rng = np.random.default_rng(pwm.seed("fig2-example-neurons")) if kind == "shuffled" else None
            w = pd.DataFrame([f for f in (pwm.whole_delay_fit(n, s, rng) for n in ab if keep(n)) if f])
            if name == "main" and kind == "true":
                examples[label] = w
            rows.append({"reading": name, "set": label, "labels": kind, "neurons": len(w)} | {
                f"soft {r}, {sign}": int((w[f"soft_{r}"] & (np.sign(w.slope) == v)).sum()) for r in "ab" for sign, v in (("positive", 1), ("negative", -1))})
print("Neurons whose mean delay rate meets both thresholds with a soft sigmoid:"); print(pd.DataFrame(rows).to_string(index=False))
b = pd.concat([examples["B, RR014"], examples["B, RR015"]]); b = b[b.soft_a & b.soft_b]
fig, axes = plt.subplots(1, 2, figsize=(7, 2.8))
for ax, v, title in zip(axes, (1, -1), ("positive", "negative")):
    e = b[np.sign(b.slope) == v].sort_values("p").iloc[0]
    ax.errorbar(e.freqs, e["mean"], e["sem"], fmt="o", color=BLUE, ms=5, lw=1.5); grid = np.linspace(e.freqs.min(), e.freqs.max(), 100)
    ax.plot(grid, pwm.logistic_curve(e, grid), color=GREY, lw=2, zorder=0)
    ax.set(xlabel="base frequency (Hz)", ylabel="rate over the delay (spikes/s)", title=f"{title}: {e.file}, electrode {e.electrode}")
    print(f"{title} example {e.file} electrode {e.electrode}: slope P = {e.p:.2g}, sigmoid Q = {e.q_sig:.2f}, rates {np.round(e['mean'], 1).tolist()} spikes/s, s.e.m. {np.round(e['sem'], 2).tolist()}")
plt.tight_layout(); plt.show()
''', "claim:fig2-example-neurons")
md("r:fig2")

md("c:fig3")
code('''
rows = []
for name in results:
    for m in ("A",) + MONKEYS:
        r = select(name, m); k = r[r.marked]
        for kind in ("true",) + (("shuffled (mean of 5)",) if name == "main" else ()):
            row = {"reading": name, "set": m if m == "A" else "B, " + m, "labels": kind}
            for g in ("early", "persistent", "late"):
                for s in ("positive", "negative"):
                    if kind == "true":
                        row[f"{g} {s}"] = int(((k.group == g) & (k.sign == s)).sum())
                if kind != "true":
                    row[f"{g} positive"] = f"({np.mean([sum(x[i]['group'] == g for x in r.shuffled) for i in range(5)]):.0f} both signs)"
            rows.append(row)
combos = pd.DataFrame(rows).fillna("")
print(combos.to_string(index=False))
longer = select("main", "both"); longer = longer[longer.marked & (longer.longest >= 40)]
print("\\nMain reading, only neurons with significant times lasting 400 ms or more:"); print(pd.crosstab([longer.monkey, longer.group], longer.sign).to_string())
''', "claim:fig3af-both-signs-per-group")
md("r:fig3af")
md("c:fig3g")
code('''
def three(course):
    k = len(course) // 3
    return course[:k].max(), course[k:2 * k].min(), course[2 * k:].max()


def masks(r, pick=None):
    size = len(next(m for m in r["mask"] if isinstance(m, np.ndarray)))
    return np.array([(m if isinstance(m, np.ndarray) else np.zeros(size, bool)) for m in (r["mask"] if pick is None else [x[pick]["mask"] for x in r.shuffled])])


rows, courses = [], {}
for name, s in (pwm.READINGS | pwm.VARIANTS).items():
    for label in ("A", "A and B", "B, RR014", "B, RR015"):
        r = select(name, "A") if label == "A" else pd.concat([select(name, "A"), select(name, "both")]) if label == "A and B" else select(name, label[3:])
        for width in ((.05, .1) if name == "main" else (.05,)):
            c = pwm.time_course(masks(r), s.times(), width); a, b, d = three(c); total = r.marked.sum()
            if name == "main" and width == .05:
                courses[label] = (c, np.mean([pwm.time_course(masks(r, i), s.times(), width) for i in range(5)], 0))
            rows.append((name, label, width, total, a, b, d, a / total, b / total, d / total, min(a, d) >= 1.5 * b))
print("Paper (260 neurons): 105, 45, 106; shares 0.404, 0.173, 0.408")
print(pd.DataFrame(rows, columns=["reading", "neurons of set", "bin (s)", "marked", "max first s", "min middle s", "max last s", "share first", "share middle", "share last", "both maxima >= 1.5 x min"]).round(3).to_string(index=False))
print("Shuffled labels, main reading, mean of five:", {k: [round(float(x), 1) for x in three(v[1])] for k, v in courses.items()})
fig, axes = plt.subplots(1, 2, figsize=(8, 2.8))
for ax, label in zip(axes, ("A and B", "B, RR014")):
    t = np.arange(60) * .05 + .025
    ax.plot(t, courses[label][0], color=BLUE, lw=2, label="true labels"); ax.plot(t, courses[label][1], color=ORANGE, lw=2, label="shuffled labels")
    ax.set(xlabel="time in the delay (s)", ylabel="neurons with signal", title=f"set {label}", ylim=(0, None), xlim=(0, 3)); ax.legend(frameon=False)
plt.tight_layout(); plt.show()
''', "claim:fig3g-signal-time-course")
md("r:fig3g")
md("c:time")
code('''
rows = []
for name in results:
    for m in ("A",) + MONKEYS:
        r = select(name, m); k = r[r.marked]
        rows.append((name, m if m == "A" else "B, " + m, len(k), (k.wilcoxon_p < .01).mean(), (r.wilcoxon_p < .01).mean(), (k.group != "persistent").mean()))
print("Share of neurons, 'many' being 0.23 or more:")
print(pd.DataFrame(rows, columns=["reading", "set", "marked", "(a) rate changes, marked", "(a) rate changes, all neurons", "(b) not persistent, marked"]).round(3).to_string(index=False))
''', "claim:firing-depends-on-time")
md("r:time")
md("summary")
code('''
import resource
print(f"Notebook run time {(time.time() - started) / 60:.1f} min; peak memory {resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6:.1f} GB")
''')
nb=nbf.v4.new_notebook(cells=cells, metadata={"kernelspec":{"display_name":"Python 3","language":"python","name":"python3"}})
nbf.write(nb, sys.argv[1]); print(len(cells), "cells")
PYEOF
PY=$(which python); $PY $TMPDIR/build.py entries/romo-1999/reproduce_romo_1999.ipynb && sed -i 's/\[\["5%"\] if False else \["min"/[["min"/' $TMPDIR/build.py; sed -i 's/\[\["min", "25%", "50%", "75%", "max"\]\]\.round/[["min", "25%", "50%", "75%", "max"]].round/' $TMPDIR/build.py
$PY $TMPDIR/build.py entries/romo-1999/reproduce_romo_1999.ipynb && date -u && time python tools/entry.py run entries/romo-1999 2>&1 | tail -30
```

```
55 cells
55 cells
Tue Dec 22 06:05:11 UTC 2026
Installed kernelspec registry-romo-1999 in executed/romo-1999/.venv/share/jupyter/kernels/registry-romo-1999
pass  reproduce_romo_1999.ipynb  (130 s)

real	2m14.837s
user	6m21.439s
sys	0m8.966s
```

**Agent calls Bash**

```bash
cat > $TMPDIR/out.py <<'E'
import nbformat,sys,base64
nb=nbformat.read('executed/romo-1999/reproduce_romo_1999.ipynb',4); k=0
for c in nb.cells:
    if c.cell_type!='code': continue
    print('#####',c.id,c.metadata.get('tags'))
    for o in c.outputs:
        if 'text' in o: print(o.text)
        elif 'data' in o and 'image/png' in o.data: k+=1; open(f'{sys.argv[1]}/f{k}.png','wb').write(base64.b64decode(o.data['image/png']))
E
python $TMPDIR/out.py $TMPDIR > $TMPDIR/out.txt; wc $TMPDIR/out.txt; head -c 28000 $TMPDIR/out.txt
```

```
671  6302 62591 /tmp/claude-1001/out.txt
##### c01 None
MD5 of data.tar.gz in checksums.md5 today: a8b1607706ee9cf04f7832b6f602655b ; recorded here: a8b1607706ee9cf04f7832b6f602655b

loaded 267 runs and 28891 trials in 3 s

##### c02 ['sanity']
Runs per region and stimulus set (A, B: the paper's sets; B42: set B with 42 for 44 Hz):
set                   A    B  B42  other  All
region                                       
rr014/prefront        6   58    8     13   85
rr015/prefront/left   0  109    0     20  129
rr015/prefront/right  0   38    0     15   53
All                   6  205    8     48  267

Trials per region and set:
set                     A      B   B42  other    All
region                                              
rr014/prefront        452   8087  1028   1148  10715
rr015/prefront/left     0   8922     0   2421  11343
[... 373 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +28001 $TMPDIR/out.txt | head -c 29000
```

```
0.452             0.548                 0.540
       4b drop zero-s.e.m.   both   0.527   0.040   0.433             0.567                 0.550   0.017   0.455             0.545                 0.540
                50 ms step  RR014   0.515   0.043   0.442             0.558                 0.540   0.019   0.465             0.535                 0.530
                50 ms step  RR015   0.529   0.038   0.432             0.568                 0.544   0.016   0.455             0.545                 0.536
                50 ms step   both   0.525   0.040   0.435             0.565                 0.543   0.017   0.458             0.542                 0.534
        kernel cut at 3 sd  RR014   0.515   0.043   0.442             0.558                 0.541   0.019   0.466             0.534                 0.530
        kernel cut at 3 sd  RR015   0.531   0.038   0.431             0.569                 0.545   0.016   0.453             0.547                 0.537
        kernel cut at 3 sd   both   0.526   0.040   0.434             0.566                 0.545   0.017   0.457             0.543                 0.535
        kernel cut at 6 sd  RR014   0.516   0.043   0.441             0.559                 0.551   0.019   0.464             0.536                 0.540
        kernel cut at 6 sd  RR015   0.532   0.039   0.430             0.570                 0.547   0.016   0.452             0.548                 0.538
        kernel cut at 6 sd   both   0.527   0.040   0.433             0.567                 0.548   0.017   0.456             0.544                 0.539
         empty trials kept  RR014   0.516   0.043   0.442             0.558                 0.544   0.018   0.466             0.534                 0.533
         empty trials kept  RR015   0.532   0.038   0.429             0.571                 0.545   0.016   0.452             0.548                 0.536
         empty trials kept   both   0.527   0.040   0.433             0.567                 0.545   0.017 
[... 218 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +57001 $TMPDIR/out.txt; cd $TMPDIR; v/bin/python -c "
from PIL import Image
ims=[Image.open(f'f{i}.png') for i in range(1,4)]
w=max(i.width for i in ims);h=sum(i.height for i in ims);o=Image.new('RGB',(w,h),'white');y=0
for i in ims:o.paste(i,(0,y));y+=i.height
o.save('all.png')"
```

```
abels, main reading, mean of five: {'A': [4.4, 2.0, 5.0], 'A and B': [54.0, 40.2, 50.4], 'B, RR014': [8.2, 3.6, 7.6], 'B, RR015': [43.8, 31.6, 40.4]}

##### c26 ['claim:firing-depends-on-time']
Share of neurons, 'many' being 0.23 or more:
                   reading      set  marked  (a) rate changes, marked  (a) rate changes, all neurons  (b) not persistent, marked
                      main        A      25                     0.520                          0.500                       0.760
                      main B, RR014     157                     0.745                          0.568                       0.643
                      main B, RR015     575                     0.683                          0.609                       0.807
                      main  B, both     732                     0.697                          0.599                       0.772
         1b correct trials        A      27                     0.519                          0.500                       0.630
         1b correct trials B, RR014     153                     0.719                          0.552                       0.654
         1b correct trials B, RR015     585                     0.668                          0.600                       0.800
         1b correct trials  B, both     738                     0.679                          0.589                       0.770
    2b t test on residuals        A      10                     0.500                          0.500                       0.800
    2b t test on residuals B, RR014      98                     0.827                          0.568                       0.796
    2b t test on residuals B, RR015     345                     0.742                          0.609                       0.867
    2b t test on residuals  B, both     443                     0.761                          0.599                       0.851
            3b literal dof        A      25                     0.520               
[... 31 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/patch.py <<'E'
import os
p=os.environ['TMPDIR']+'/build.py'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r('(silent.trials - silent.empty) < 20','(silent.trials - silent["empty"]) < 20')
r('combos = pd.DataFrame(rows).fillna("")','combos = pd.DataFrame(rows).astype(object).fillna("")')
r('FPR + ENC if name == "main" else FPR[:1] + ENC[:1])','FPR + ENC if name in pwm.READINGS else FPR[:1] + ENC[:1])')
i=s.index("print(\"\\\\nOther readings, claim's seed:\")") if "print(\"\\\\nOther readings, claim's seed:\")" in s else s.index("Other readings, claim's seed")
r('''print(marking.pivot(index="reading", columns="monkey", values="shuffled, marked neurons").loc[list(results)].round(3).to_string())''',
'''print(marking.pivot(index="reading", columns="monkey", values="shuffled, marked neurons").loc[list(results)].round(3).to_string())
print("\\\\nEvery reading, five seeds: lowest, mean and highest share, and seeds within 0.04 +- 0.022:")
rows = []
for name in pwm.READINGS:
    for m in MONKEYS:
        k = select(name, m); k = k[k.marked]; v = np.array([shuffled_share(k, i) for i in range(5)])
        rows.append((name, m, len(k), v[0], v.min(), v.mean(), v.max(), int((abs(v - .04) <= .022).sum())))
print(pd.DataFrame(rows, columns=["reading", "monkey", "marked", "claim's seed", "lowest", "mean", "highest", "seeds within"]).round(3).to_string(index=False))''')
r('''        for i in (range(5) if name == "main" else range(1)):
            k = i + (5 if name == "main" else 1)          # the shuffles made with this claim's seeds''',
'''        for i in (range(5) if name in pwm.READINGS else range(1)):
            k = i + (5 if name in pwm.READINGS else 1)    # the shuffles made with this claim's seeds''')
r('''print(enc.round(3).to_string(index=False)); print("Rows where both shares exceed their shuffled values:", enc["both exceed"].sum(), "of", len(enc))''',
'''print("Main reading, each seed:"); print(enc[enc.reading == "main"].round(3).to_string(index=False))
short = enc.groupby(["reading", "monkey"], sort=False).agg(seeds=("seed", "size"), monotonic=("monotonic", "first"), shuffled_max=("shuffled", "max"),
        late=("late", "first"), late_shuffled_mean=("late, shuffled", "mean"), late_shuffled_max=("late, shuffled", "max"), seeds_where_both_exceed=("both exceed", "sum"))
print("\\\\nEvery reading and variant:"); print(short.round(3).to_string())''')
r('''print("\\nPairs''' if False else '''# Runs of one session (same number''','''# Runs of one session (same number''')
r("""consecutive sessions: r = {np.corrcoef(neighbour.rate_x, neighbour.rate_y)[0, 1]:.2f} over {len(neighbour)} pairs")
''', "sanity")""","""consecutive sessions: r = {np.corrcoef(neighbour.rate_x, neighbour.rate_y)[0, 1]:.2f} over {len(neighbour)} pairs")
''', "finding-runs-of-one-session")""")
open(p,'w').write(s)
E
python $TMPDIR/patch.py && python $TMPDIR/build.py entries/romo-1999/reproduce_romo_1999.ipynb && python tools/entry.py run entries/romo-1999 2>&1 | tail -3; python $TMPDIR/out.py $TMPDIR > $TMPDIR/out2.txt; grep -n -A45 "Every reading, five seeds" $TMPDIR/out2.txt; grep -n -A70 "##### c21" $TMPDIR/out2.txt; grep -n "fewer than 20\|settings in\|run time" $TMPDIR/out2.txt; date -u
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/all.png"
}
```

**Agent calls ToolSearch**

```json
{
 "query": "select:WebSearch"
}
```

```
55 cells
Installed kernelspec registry-romo-1999 in executed/romo-1999/.venv/share/jupyter/kernels/registry-romo-1999
pass  reproduce_romo_1999.ipynb  (146 s)
266:Every reading, five seeds: lowest, mean and highest share, and seeds within 0.04 +- 0.022:
267-               reading monkey  marked  claim's seed  lowest  mean  highest  seeds within
268-                  main  RR014     157         0.146   0.146 0.197    0.261             0
269-                  main  RR015     575         0.398   0.337 0.369    0.398             0
270-                  main   both     732         0.344   0.306 0.333    0.344             0
271-     1b correct trials  RR014     153         0.183   0.137 0.179    0.209             0
272-     1b correct trials  RR015     585         0.403   0.356 0.379    0.403             0
273-     1b correct trials   both     738         0.358   0.318 0.337    0.358             0
274-2b t test on residuals  RR014      98         0.071   0.071 0.112    0.143             0
275-2b t test on residuals  RR015     345         0.188   0.142 0.172    0.191             0
276-2b t test on residuals   both     443         0.163   0.140 0.158    0.172             0
277-        3b literal dof  RR014     163         0.160   0.160 0.212    0.264             0
278-        3b literal dof  RR015     588         0.413   0.357 0.385    0.413             0
279-        3b literal dof   both     751         0.358   0.329 0.348    0.358             0
280-   4b drop zero-s.e.m.  RR014     158         0.146   0.146 0.197    0.259             0
281-   4b drop zero-s.e.m.  RR015     578         0.401   0.343 0.372    0.401             0
282-   4b drop zero-s.e.m.   both     736         0.346   0.310 0.335    0.346             0
[... 104 more lines not kept]
```

Result: no output.

Result: no output.

**Agent calls WebSearch**

```json
{
 "query": "Romo vibrotactile discrimination monkey neuron recordings public dataset S1 S2 prefrontal spike data deposit 6 s delay stimulus set download"
}
```

**Agent calls Bash**

```bash
sed -n 311,330p $TMPDIR/out2.txt; sed -n 90,104p $TMPDIR/out2.txt; python - <<'E'
import re
s=open('tools/entry.py').read()
i=s.index('def handover'); print(s[i:i+3500])
E
```

Result: the fetched text is not kept.

```
monkey                
RR014      0.094  0.41
RR015      0.113  0.38

Main reading with a least duration of the significant times:
                    marked        shuffled, marked neurons       
monkey               RR014  RR015                    RR014  RR015
least duration (ms)                                              
10                   0.506  0.583                    0.197  0.369
100                  0.461  0.523                    0.154  0.301
200                  0.387  0.423                    0.098  0.194
300                  0.319  0.318                    0.051  0.094
400                  0.274  0.253                    0.026  0.054
500                  0.235  0.197                    0.019  0.024

##### c18 ['claim:setb-sign']
Set B signs. Paper: positive 0.69, negative 0.29, changing 1 of 85.
                   reading monkey  marked  positive  negative  changes by criterion alone
                      main  RR014     157     0.618     0.293    0.089            partial
                      main  RR015     575     0.414     0.471    0.115                not
[... 74 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; curl -sS -m 40 -w '\n%{http_code}\n' "https://data.mendeley.com/public-api/datasets/9zd4yhkgb3?version=1" | head -c 6000; echo; curl -sS -m 40 -w '\n%{http_code}\n' "https://data.mendeley.com/public-api/datasets/9zd4yhkgb3/files?folder_id=root&version=1" | head -c 5000
```

Result: the fetched text is not kept.

**Agent calls WebSearch**

```json
{
 "query": "\"9zd4yhkgb3\" OR \"Single-neuron spike trains from macaque prefrontal and secondary somatosensory cortex during a vibrotactile frequency-discrimination working-memory task\" Mendeley Data description delay 3 s 6 s f1 f2 stimulus set RR11 RR13"
}
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; uv pip install -q --python v/bin/python pymupdf; cat > m1.py <<'E'
import requests,io,zipfile,fsspec,collections,pymupdf
import scipy.io as sio
U="https://data.mendeley.com/public-files/datasets/9zd4yhkgb3/files/%s/file_downloaded"
d=pymupdf.open(stream=requests.get(U%"863d88e3-608c-4329-8672-feca75ff6074",timeout=60).content,filetype='pdf')
print('\n'.join(p.get_text() for p in d))
for n,i in (('RR11S2',"e9dc64b8-9a64-4095-9e8a-8cbf4d73fbe7"),('RR13PFC',"c30706f7-6906-43a6-9fb5-9c914348beef"),('RR13S2',"6e1b2243-a136-4976-9de4-bd9254415cec")):
    r=requests.get(U%i,stream=True,timeout=60,headers={'Range':'bytes=0-99'}); print(n,r.status_code,r.headers.get('Content-Range'),r.url[:70])
    z=zipfile.ZipFile(fsspec.open(r.url,block_size=2**20).open()); L=[x for x in z.infolist() if not x.is_dir()]
    print(len(L),[(x.filename,x.file_size) for x in L[:5]])
    m=sio.loadmat(io.BytesIO(z.read(next(x for x in L if x.filename.endswith('.mat')))))
    for k,v in m.items():
        if k[0]!='_': print(k,v.shape,v.dtype, v.ravel()[:3] if v.size<50 else '')
E
v/bin/python -I m1.py | head -c 14000
```

```
Enable JavaScript and cookies to continue

RR11S2 403 None https://data.mendeley.com/public-files/datasets/9zd4yhkgb3/files/e9dc6
Traceback (most recent call last):
  File "/tmp/claude-1001/v/lib/python3.13/site-packages/fsspec/implementations/http.py", line 447, in _info
    await _file_info(
    ...<5 lines>...
    )
  File "/tmp/claude-1001/v/lib/python3.13/site-packages/fsspec/implementations/http.py", line 865, in _file_info
    r.raise_for_status()
    ~~~~~~~~~~~~~~~~~~^^
  File "/tmp/claude-1001/v/lib/python3.13/site-packages/aiohttp/client_reqrep.py", line 842, in raise_for_status
    raise ClientResponseError(
    ...<5 lines>...
    )
aiohttp.client_exceptions.ClientResponseError: 403, message='Forbidden', url='https://data.mendeley.com/public-files/datasets/9zd4yhkgb3/files/e9dc64b8-9a64-4095-9e8a-8cbf4d73fbe7/file_downloaded'

The above exception was the direct cause of the following exception:

Traceback (most recent call last):
[... 28 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json
d=json.load(open('schemas/claims.schema.json'))
p=d['properties']['claims']['items']['properties']
for k in ('data','where'): print(k,p.get(k))
print(json.dumps(d).count('elsewhere'))
E
grep -rn -B3 -A6 "elsewhere" tools/entry.py tools/claims_check.py | head -60; ls tools/archives; grep -ln "data: elsewhere" claims/*.yaml | head
```

```
data {'description': "What the claim's test uses: the dataset alone (`dataset`, the default); the dataset with names for its own codes taken from elsewhere (`with_labels`), which counts as the dataset; the dataset with other data from elsewhere (`with_inputs`), which is counted apart; or data the paper deposited in another public archive, which the dataset does not hold (`elsewhere`), counted apart from both. Outside sources that a test uses are listed under `inputs` in the attempt.", 'enum': ['dataset', 'with_labels', 'with_inputs', 'elsewhere']}
where {'description': "For a claim with data `elsewhere`: the archive and the pinned identifier of the data, e.g. 'PRIDE PXD012345' or 'Zenodo doi:10.5281/zenodo.123'.", 'type': 'string', 'minLength': 1}
6
tools/entry.py-308-        if lookup(labels_used, attempt):
tools/entry.py-309-            kinds = {f.get("kind") for f in attempt.get("findings") or []}
tools/entry.py-310-            if not attempt.get("inputs") or not kinds & {"metadata_insufficient", "identifier_missing"}:
tools/entry.py:311:                report.error(where, "claims take names for the dataset's codes from elsewhere (`with_labels`), so "
tools/entry.py-312-                                    "list the source under `inputs` and record the missing names as a finding "
tools/entry.py-313-                                    "(metadata_insufficient or identifier_missing)")
tools/entry.py-314-        if known is None:
tools/entry.py-315-            report.error(where, "no claims file for this paper")
tools/entry.py-316-            continue
tools/entry.py-317-        recorded = [o.get("claim") for o in attempt.get("outcomes", [])]
--
tools/entry.py-429-        for outcome in attempt.get("outcomes", []):
tools/entry.py-430-            # A claim on data in another archive names where they are, so it is never blocked for missing data,
tools/entry.py-431-            # and when it is tested the archive is an input. Only the latest attempt is held to this: the
t
[... 34 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; curl -sS -m 60 "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12772205/fullTextXML" -o p.xml; ls -l p.xml; python3 -I - <<'E'
import re
s=re.sub(r'<[^>]+>',' ',open('p.xml').read()); s=re.sub(r'\s+',' ',s)
seen=-1
for m in re.finditer(r'RR13|RR11|delay period|stimulus set|3 s|6 s|data are available|Mendeley',s):
    if m.start()>seen: print('..',s[max(0,m.start()-250):m.end()+350]); seen=m.end()+350
E
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; python3 -I - <<'E'
import re
s=re.sub(r'<[^>]+>',' ',open('p.xml').read()); s=re.sub(r'\s+',' ',s)
for k in (r'two monkeys',r'monkeys? RR ?13',r'delay (?:interval|duration|length)',r'\b(?:3|6) ?-?s delay',r'Hz\)',r'Data, Materials',r'class(?:es)? ',r'recorded (?:from|in)'):
    for m in list(re.finditer(k,s,re.I))[:4]: print(k,'>>',s[max(0,m.start()-200):m.end()+300],'\n')
E
```

```
two monkeys >> resentations that are closely linked to behavioral biases. Results Tasks. This study analyzes neural recordings from S2 obtained in previous experiments ( 6 , 13 ) ( Materials and Methods ), in which two monkeys performed a vibrotactile frequency discrimination task ( Fig. 1 A ). In this task, the animals had to compare two sequentially presented frequencies, f 1 and f 2 , separated by a delay interval. After the presentation of f 2 , both monkeys were required to indicate their choice immediately. For one 

two monkeys >> oss trials, taking one of five possible values: 1, 1.5, 2, 2.5, or 3 s. For the other animal (monkey two), the interval was fixed at 3 s for all trials. Moreover, the stimulus sets varied between the two monkeys. The first subject was exposed to set 1 ( Fig. 1 B, Left ), while the second was presented with set 2 ( Fig. 1 B, Right ). The probability distributions of f 1 and f 2 ( Fig. 1 C ) are derived from these respective stimulus sets. Each set organizes the ( f 1 , f 2 ) frequency pairs (classes) into t 

two monkeys >> ass was assigned a label, as indicated inside the squares in Fig. 1 B . Fig. 1. Task design, stimulus sets, and behavior. ( A ) Timeline illustration of the frequency discrimination task performed by two monkeys. First, the smooth skin of a finger on the monkey’s restrained hand is contacted by a mechanical probe (Probe Down, PD). To begin the trial, a key is pressed (Key Down, KD) by the monkey with its unrestrained hand. Then, after a variable delay (1.5 to 3 s), a 500 ms mechanical vibration (first stim 

two monkeys >> se class-dependent variations can be attributed to the contraction bias ( 7 , 9 , 11 , 12 , 14 ), which differentially affected decision accuracy depending on the specific pairing of stimuli. For the two monkeys, this effect induced a shift in the perceived frequency of the first stimulus, f 1 , toward the mean of its frequency distribution (i.e., ⟨ f 1 ⟩ = 20.8 Hz and ⟨ f 1 ⟩ = 22 Hz, as derive
[... 35 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/texts.py <<'PYEOF'
X = {}
X["header"] = """
# Reproducing Romo et al. (1999) from CRCNS pfc-4

Paper. Romo R, Brody CD, Hernandez A, Lemus L (1999). Neuronal correlates of parametric working memory in the
prefrontal cortex. *Nature* 399, 470-473. [doi:10.1038/20939](https://doi.org/10.1038/20939). The claims file
(`claims/romo-1999.yaml`) was written from the version of record: main text, legends and Methods.

Data set. CRCNS pfc-4, [doi:10.6080/K0V40S4D](https://doi.org/10.6080/K0V40S4D), version `unversioned`. CRCNS data
sets have no versions and the paper cites none, so the files in the public bucket today are used. They were read from
`pfc-4/live/data.tar.gz`, MD5 `a8b1607706ee9cf04f7832b6f602655b` in the data set's `checksums.md5`, so that a later
change can be detected. The archive is streamed; nothing is written to disk.

What it holds. 267 runs of two monkeys, RR014 and RR015, all with a 3-s delay. 205 runs use the paper's stimulus set B
and six, all of RR014, use set A. RR014 matches the performance the paper prints for its fourth monkey (Figure 1c).
The recordings of the first three monkeys are not here.

Method. The marking procedure (spike densities, line and sigmoid fitted to the mean rate against base frequency at each
time of the delay) is in `pwm.py`, whose docstring says where each parameter comes from. The claims file names two
readings for each detail the paper leaves open; every one is run.

| Claim | Status |
|---|---|
| fig1c-setb-performance, fig1b-seta-performance | tested |
| setb-motor-probability, seta-motor-probability | tested |
| shuffle-false-positive-rate | tested |
| fig2-example-neurons, fig3af-both-signs-per-group, fig3g-signal-time-course, firing-depends-on-time | tested |
| setb-monotonic-fraction, setb-sign, setb-timing-groups, setb-smooth-shape, setb-encodes-base-not-motor | run, then blocked: the chance rate is far from the paper's (methods underspecified) |
| seta-monotonic-fraction, seta-sign, seta-fit-shape, seta-timing-groups, setab-similar-responses | blocked: the set A recordings are not here (dataset missing); the six runs of RR014 are shown |
| s2-early-like-neurons | blocked: dataset missing |
| late-neurons-scale-with-delay, inferior-convexity-only, s1-no-delay-response | blocked: data missing |
"""
X["check0"] = """
## Data check

Each check of the description against the values is stated under its output. The cells tagged `finding-...` each show one
problem of the data set. They use `trials, spikes = pwm.load()` from the cell above.
"""
X["check1"] = """
Times are in milliseconds, as the 500-ms stimuli and 3000-ms delays show. Every run but one trial has a delay of 3.0 to
3.1 s. A run holds up to seven electrodes; 1397 electrodes of runs with set A, set B or its 42-Hz form have spikes. No
spike train is unsorted and none is deposited twice.
"""
X["check2"] = """
The clock. Auxiliary cell 9 holds pulses at the base and comparison frequencies, starting 4.2 ms after the recorded onset,
so it shares the clock of the event times and confirms the frequency labels. For the neurons' own spikes, the share of
electrodes whose count depends on f1 is about the 0.01 expected by chance in every window before the base stimulus and 0.12
to 0.21 in the windows during it, in both monkeys, so spikes, event times and labels agree. Per run, 208 of 219 show a
rate change at the onset; for the 11 runs listed the alignment could not be established one by one.
"""
X["check3"] = """
What these cells show. The data set has two of the paper's four monkeys and no 6-s delay. The key release (KU) is empty in
96% of the trials of RR015, and its PU is 3000 ms after the comparison in most trials, so it is not a response time. On 48
electrodes a unit that fires in other trials has 10 or more trials in a row without a spike; the files do not say that it
was not being recorded. Nothing marks the 123 neurons the paper analysed with set B. One run in five uses other stimulus
sets than the description gives. For runs of one session, the rates on an electrode agree more (r = 0.82) than between
consecutive sessions (0.38), which is consistent with the same units, but the files do not say so. Each run is treated
as its own set of neurons, and one run per session is a variant.
"""
X["c:perf"] = """
## Performance with set B (fig1c-setb-performance)

> With stimulus set B performance was 82 to 95% correct per base and comparison pair.

Readings: trials pooled, or the mean over sessions (each run is a session, as the data description says), for each monkey
and both together.
"""
X["r:perfB"] = """
**Result: reproduced.** In RR014 all 12 pairs are within 10% of the printed value under both readings; pooled over trials the
largest difference is 2.5 points and the mean 0.5 (r = 0.99). RR015 has 9 of 12 pairs within 10%, with a mean difference of
6.0 points. RR014 is therefore the likely fourth monkey of the paper. The paper does not name it, so this is an inference.
"""
X["c:perfA"] = """
## Performance with set A (fig1b-seta-performance)

> With stimulus set A performance was 91 to 97% correct per base and comparison pair.

The paper's values come from its first three monkeys. The only set A trials here are 452 of RR014.
"""
X["r:perfA"] = """
**Result: partially reproduced.** 6 of 10 pairs are within 10% with trials pooled and 7 of 10 with the mean over sessions. Under
both, the pairs 26>18, 30>22 and 34>26 are too low. With 41 to 51 trials per pair the standard errors reach 6.4 points, and
the animal is probably not one of those behind the paper's values, so this says little about them.
"""
X["c:motor"] = """
## Does the base frequency predict the motor act? (seta-motor-probability, setb-motor-probability)

> In set A the base frequency predicts the motor act ... from 0 at 10 and 14 Hz to 1 at 30 and 34 Hz.

> In set B the base frequency carries no information about the motor act ... P ... is 0.5 for every base frequency.
"""
X["r:motor"] = """
**Result: both reproduced.** In set A, P is 0 at 10 and 14 Hz, 0.5 to 0.506 at 18 to 26 Hz and 1 at 30 and 34 Hz, and never
falls. In set B it is 0.5 over pairs and 0.499 to 0.502 over trials at every base frequency, in each monkey.
"""
X["c:marking"] = """
## Monotonic delay activity with set B (setb-monotonic-fraction)

> With set B ... 85 of 123 neurons with task-related responses (69%) still had delay firing rates that were significantly
> monotonic functions of the base stimulus frequency.

The five readings are the criterion's; "1b" to "4b" change one open detail of the main reading at a time. The variants change
choices that neither the paper nor the criterion makes. "By criterion alone" applies the claim's tolerance and leaves the
chance rate aside. The last columns give the share marked after the base frequencies were shuffled among a neuron's trials.
"""
X["r:setbfrac"] = """
**Result: blocked, methods underspecified.** The main reading marks 0.506 of 310 neurons in RR014, 0.583 of 986 in RR015 and
0.565 of both, against 0.69; no reading reaches the tolerance. The t test on residuals gives 0.316 to 0.350. The marking also
finds far more in shuffled data than the paper's 0.04 (next section), so it is not the paper's procedure, and the
protocol then blocks the claim. The readings also disagree: by the criterion alone most give a partial outcome and the t
test gives none. The denominators differ too, as the paper counted only neurons judged task-related during recording;
keeping neurons with a rate change in the task raises the fraction to 0.577 in RR014 and 0.624 in RR015.
"""
X["c:shuffle"] = """
## The chance rate of the marking procedure (shuffle-false-positive-rate)

> After the base frequency labels were shuffled among the trials of each of the 318 monotonic neurons, only 13 were marked
> monotonic again, a chance rate of about 0.04.
"""
X["r:shuffle"] = """
**Result: not reproduced.** Of the set B neurons marked under the main reading, 0.146 (RR014), 0.398 (RR015) and 0.344 (both) are
marked again after one shuffle; over five seeds the ranges are 0.146 to 0.261, 0.337 to 0.398 and 0.306 to 0.344. No reading,
monkey or seed falls within 0.04 +- 0.022. The nearest is the t test on residuals in RR014, 0.071 to 0.143.

Two things add up. Taking the s.e.m. of 10 trials as exact makes a P < 0.01 slope test fire in 0.033 of null cases, and of 20
trials in 0.017. And the test is repeated over a 3-s delay: a regression over trials, whose P does not lean on the s.e.m. in
this way, still marks 0.094 to 0.113 of shuffled neurons at some time. The paper's 0.04 thus suggests a step
that the Methods do not state. A least duration of 300 to 400 ms would give 0.051 to 0.026 in RR014, but would leave only
0.319 to 0.274 of its neurons marked, far from 0.69. The question is for the authors.
"""
X["c:setbdep"] = """
## Sign, timing, shape and the motor act, set B (setb-sign, setb-timing-groups, setb-smooth-shape, setb-encodes-base-not-motor)

> Of the 85 monotonic neurons of set B, 59 (69%) were positive monotonic, 25 (29%) negative monotonic, and one changed sign.

> With set B, 38% of the monotonic neurons were early, 35% persistent and 19% late.

> With set B the delay responses were smooth functions (linear or soft sigmoid) of the base frequency 69% of the time.

> Monotonic delay activity, including that of late neurons, is present when the base frequency carries no information about
> the coming motor act.

These four claims depend on setb-monotonic-fraction, so they are blocked with it. The numbers are shown under every reading.
"""
X["r:setbdep"] = """
**Result: all four blocked, methods underspecified, with setb-monotonic-fraction.** What the runs give:

- Sign. RR014, main reading: 0.618 positive, 0.293 negative, 0.089 changing (paper 0.69, 0.29 and 1 of 85). RR015 has more
  negative (0.471) than positive (0.414) neurons.
- Timing. RR014, main reading: 0.299 early, 0.357 persistent, 0.185 late (paper 0.38, 0.35, 0.19). RR015: 0.270, 0.193, 0.323.
- Shape. Linear or soft sigmoid for 0.559 (rule a) or 0.535 (rule b) of the time in RR014, against 0.69. It is 0.684 to
  0.785 with the t test on residuals. With literal degrees of freedom a line never has the higher Q, because the sigmoid
  fits at least as well and gets more of them, so that reading cannot give the paper's 40% linear.
- Motor act. The share of monotonic neurons exceeds its shuffled value under every reading, monkey and seed (RR014 0.506
  against at most 0.216, main reading). For late neurons it does so in RR015 and in both monkeys together under every seed.
  In RR014 alone the late share, 0.094, is close to chance (mean 0.068) and falls below it under one seed of five in the
  main reading. By the criterion alone, with the claim's own seed, this claim would be reproduced under every reading.
"""
X["c:seta"] = """
## Set A neurons (seta-monotonic-fraction, seta-sign, seta-timing-groups, seta-fit-shape, setab-similar-responses)

> With set A, 318 of 493 neurons with task-related responses (65%) had delay period firing rates that varied as a monotonic
> function of the base stimulus frequency.

The paper's set A neurons come from its first three monkeys, which are not in pfc-4. The six set A runs of RR014 are shown for
completeness.
"""
X["r:seta"] = """
**Result: all five blocked, dataset missing.** The six runs have 38 usable neurons, not 493, from what is probably the fourth
monkey, and four of the six have 4 to 7 trials for some base frequency. The marked fraction, 0.658, agrees with the paper's
0.65, but so many shuffled neurons are marked (0.605 of all, 0.760 of those marked) that the agreement means nothing. Recordings
of a monkey (RR13) that worked with a set of the same description as set A were deposited on Mendeley Data in 2026
(doi:10.17632/9zd4yhkgb3.1), but the site refuses automated downloads, so they were not read.
"""
X["c:fig2"] = """
## Example neurons (fig2-example-neurons)

> Example neurons show delay firing that rises (positive) or falls (negative) with base frequency, and their mean rates over
> the entire delay are fitted by a soft sigmoid.

The test is one of existence, on the mean rate in the whole delay. This is one test per neuron, not the search over time whose
chance rate is in question.
"""
X["r:fig2"] = """
**Result: reproduced.** With set B, 23 positive and 5 negative neurons of RR014 meet both thresholds with a soft sigmoid by rule
(a), and 17 and 5 by rule (b); after shuffling none does. RR015 has 23 and 36 by rule (a), 3 and 0 after shuffling. Every
reading gives neurons of both signs. The set A runs have none that is positive under the main reading, so the claim rests on
set B neurons, which are not the paper's examples.
"""
X["c:fig3"] = """
## Both signs in each timing group (fig3af-both-signs-per-group)

> Each timing group, early, persistent and late, contains both positive and negative monotonic neurons.
"""
X["r:fig3af"] = """
**Result: reproduced.** With set B all six combinations occur in each monkey under every reading and variant. The smallest count
is one, for negative persistent neurons of RR014 with the t test on residuals; under the main reading the smallest is 7. Chance
matters here: shuffled labels give 21 late neurons in RR014, where the true labels give 29 in all. All six
combinations remain in both monkeys, with 3 or more neurons each, when the significant times must last 400 ms. The set A
runs have all six under the main reading, on 25 marked neurons.
"""
X["c:fig3g"] = """
## Number of neurons with signal over the delay (fig3g-signal-time-course)

> The number of neurons carrying a significant monotonic signal falls after the start of a fixed 3-s delay and rises markedly
> towards its end, with a maximum of 105 in the first second, a minimum of 45 in the middle second and a maximum of 106 in the
> last second.
"""
X["r:fig3g"] = """
**Result: partially reproduced.** Over all neurons with a 3-s delay (reading b, sets A and B, 757 marked) the counts are 250, 144 and
280, and both maxima exceed the minimum by more than half of it under every reading. RR014 with set B alone has 79, 47 and 72.
With shuffled labels the course is flat (54, 40 and 50), so chance does not make the shape. Reading (b) can reach only the
partial outcome. Under reading (a), set A alone, the shares of the main reading (0.400, 0.160, 0.440) fall within the
tolerances, but they rest on 25 marked neurons of which 0.760 are marked again after shuffling, and with the t test on
residuals they do not. They are not taken as a reproduction; that is an assumption of this attempt.
"""
X["c:time"] = """
## Dependence on elapsed time (firing-depends-on-time)

> The delay firing rate of many neurons depended on elapsed time as well as on the memorized stimulus.
"""
X["r:time"] = """
**Result: reproduced.** Under the main reading the rate differs between the first and last second (P < 0.01) in 0.745 of the marked
set B neurons of RR014, 0.683 of RR015 and 0.520 of the set A runs, and 0.643, 0.807 and 0.760 are not persistent. All are above
0.23, under every reading. The first measure hardly depends on the marking: 0.568 and 0.609 of all set B neurons of the two
monkeys, marked or not, change their rate.
"""
X["summary"] = """
## Summary

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the
paper's method.

| Claim | Outcome |
|---|---|
| fig1c-setb-performance | reproduced |
| fig1b-seta-performance | partially reproduced |
| seta-motor-probability, setb-motor-probability | reproduced |
| shuffle-false-positive-rate | not reproduced |
| fig2-example-neurons | reproduced |
| fig3af-both-signs-per-group | reproduced |
| fig3g-signal-time-course | partially reproduced |
| firing-depends-on-time | reproduced |
| setb-monotonic-fraction, setb-sign, setb-timing-groups, setb-smooth-shape, setb-encodes-base-not-motor | blocked: methods underspecified |
| seta-monotonic-fraction, seta-sign, seta-fit-shape, seta-timing-groups, setab-similar-responses | blocked: dataset missing |
| s2-early-like-neurons | blocked: dataset missing |
| late-neurons-scale-with-delay, inferior-convexity-only, s1-no-delay-response | blocked: data missing |

How the analysis differs from the paper's. All electrodes with spikes are used, as nothing marks the neurons judged task-related.
The kernel is cut at 4 standard deviations, trials in which a unit was taken as not recorded are left out, and the sigmoid's
midpoint is kept within the base frequencies; variants show that none of these changes an outcome. The marking procedure follows the Methods, but
its chance rate (0.146 to 0.398) is far above the paper's 0.04, so some step of the paper's procedure is not known.

What was found about the data set.

- It holds two of the paper's four monkeys, set A only in six short runs, and no 6-s delays.
- RR015 has almost no key release times, and its PU follows the comparison by 3 s.
- On 48 electrodes the unit is silent for 10 or more trials in a row, which the files do not mark as not recorded.
- Nothing says which neurons the paper analysed: 310 electrodes of RR014 have set B data, against the paper's 123 neurons.
- 54 of 267 runs use base frequencies other than those the description gives; of2 differs from f2 in 2142 trials.
- Files of one session are not said to hold the same neurons.
"""
PYEOF
python $TMPDIR/build.py entries/romo-1999/reproduce_romo_1999.ipynb; grep -c TODO entries/romo-1999/reproduce_romo_1999.ipynb; grep -n "rather\|—" $TMPDIR/texts.py entries/romo-1999/pwm.py; cat questions/README.md | head -20; tail -25 attempts/fouke-2025-01.yaml | cut -c1-160; grep -rl "dataset_missing" attempts | head -2
```

```
55 cells
0
# Questions

`<dandiset>.yaml` holds an attempt's questions to a reader: places where the author or a verifier
believes the claims file misreads the paper (docs/protocol.md, "Author", step 1.6, and "Hand over for
verification"), and the reader's answers ("Reader", step 6), which say whether the claims file was
amended and why. Each question has `claim`, `question`, `passage`, `why` (how the misreading could
change the outcome), and, once answered, `answer` and `answered` (a date). Method details the claims
file lacks are not asked here: the author takes them from the paper, and a detail the paper does not
settle is a question for the paper's authors, recorded in the claim's notes and as a
`methods_unavailable` finding in the attempt. Files from before protocol `pilot-11` also hold
questions about method details, asked under the earlier rule.
    response: No change needed.
findings_review:
  date: 2026-11-19
  basis: Each finding about the data was rated from its statement alone, against the definitions of docs/protocol.md
    (the attempt record), and every critical rating was then read a second time. The attempt did not rate
    them.
  findings:
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import os
p=os.environ['TMPDIR']+'/texts.py'; s=open(p).read()
for a,b in (("It is 0.684 to\n  0.785 with the t test on residuals.","Pooled over time it is\n  0.684 to 0.785 with the t test on residuals."),
 ("Every run but one trial has a delay of 3.0 to\n3.1 s.","All trials but one have a delay of 3.0 to\n3.1 s."),
 ("of a monkey (RR13) that worked with a set of the same description as set A were deposited on Mendeley Data in 2026\n(doi:10.17632/9zd4yhkgb3.1), but the site refuses automated downloads, so they were not read.",
  "of a monkey (RR13) were deposited on Mendeley Data in 2026 (doi:10.17632/9zd4yhkgb3.1). What their companion paper\n(doi:10.1073/pnas.2519255122) says of the stimuli fits set A, but the site refuses automated downloads, so they were not read.")):
    assert a in s,a; s=s.replace(a,b)
open(p,'w').write(s)
E
python $TMPDIR/build.py entries/romo-1999/reproduce_romo_1999.ipynb
cat > entries/romo-1999/README.md <<'E'
# Romo, Brody, Hernandez & Lemus (1999) from CRCNS pfc-4

Tests the findings of [Romo et al. (1999)](https://doi.org/10.1038/20939) on
[CRCNS pfc-4](https://doi.org/10.6080/K0V40S4D): spike trains from the prefrontal cortex of two monkeys, RR014 and
RR015, that compared two vibrations separated by a 3-s delay.

| Claim | Outcome |
|---|---|
| Performance per pair with set B, 82 to 95% | Reproduced (RR014 within 2.5 points for all 12 pairs) |
| Performance per pair with set A, 91 to 97% | Partially reproduced (six runs of RR014) |
| Base frequency predicts the motor act in set A, not in set B (two claims) | Reproduced |
| Chance rate of the marking procedure, 0.04 | Not reproduced (0.146 to 0.398) |
| Example neurons of both signs with a soft sigmoid | Reproduced |
| Both signs in each timing group | Reproduced |
| Signal falls after the start of the delay and rises to its end | Partially reproduced |
| Firing depends on elapsed time | Reproduced |
| Set B: monotonic fraction, sign, timing, shape, base and not motor act (five claims) | Blocked: methods underspecified |
| Set A neurons, and their likeness to set B (five claims) | Blocked: dataset missing |
| Early-like neurons in S2 | Blocked: dataset missing |
| 6-s delays; pilot sites outside the inferior convexity; S1 | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The marking procedure of the paper's Methods, under every reading the claims file names, marks far more shuffled neurons as
monotonic than the paper reports. Claims whose numbers come from that selection are therefore blocked, with the numbers shown.

Checks made: units of the times; delay and stimulus lengths; counts of runs, trials and electrodes; order of the spike times;
trains deposited twice (none); the pulses of auxiliary cell 9 against the frequencies and onsets; dependence of the neurons'
counts on the base frequency before and during the stimulus; a rate change at the base onset in each run (208 of 219; the 11
others are listed in the notebook).

- `reproduce_romo_1999.ipynb`: the analysis, about three minutes.
- `pwm.py`: loading, spike densities, the marking procedure and its readings.

The attempt record is [`attempts/romo-1999-01.yaml`](../../attempts/romo-1999-01.yaml).
E
cat > $TMPDIR/rec.py <<'E'
import yaml
nb="reproduce_romo_1999.ipynb"
MARK="The marking procedure's chance rate is far above the paper's (shuffle-false-positive-rate), so the procedures differ."
ALL="All electrodes with spikes are used; the paper counted neurons judged task-related during recording, which nothing in the files marks."
o=[]
def add(claim,outcome,notes,dev=(),tag=None,**k):
    d={"claim":claim,"outcome":outcome}
    if "blocked_by" in k: d["blocked_by"]=k.pop("blocked_by")
    if tag!=0: d["notebook"]=nb; d["output"]=tag or "claim:"+claim
    d.update(k); d["notes"]=notes
    if dev: d["deviations"]=list(dev)
    o.append(d)
MU=dict(blocked_by="methods_underspecified"); DS=dict(blocked_by="dataset_missing"); DM=dict(blocked_by="data_missing",tag=0)
add("fig1b-seta-performance","partially_reproduced","Six set A runs of RR014, 452 trials. 6 of 10 pairs are within 10% with trials pooled (measured values) and 7 of 10 with the mean over sessions (82.7, 91.0, 86.9, 92.6, 93.3, 100.0, 98.3, 82.6, 82.7, 78.5). Too low under both are 26>18, 30>22 and 34>26. With 41 to 51 trials per pair the standard errors reach 6.4 points. RR014 is probably the paper's fourth monkey (fig1c-setb-performance), and the paper's values are from its first three, so the difference says little about the paper.",
 ["The trials are from RR014, probably not one of the three monkeys behind the paper's values, whose recordings are not in the data set.","The legend's \"overall\" has two readings; both are shown and both give this outcome."],
 measured=[82.4,88.2,85.4,92.7,92.7,100.0,97.6,81.0,78.4,70.6])
add("fig1c-setb-performance","reproduced","RR014, 58 runs, 8087 trials. All 12 pairs are within 10% under both readings; with trials pooled (measured values) the largest difference is 2.5 points, the mean absolute difference 0.5 and r with the paper 0.99. RR015, 147 runs, has 9 of 12 pairs within 10% (mean difference 6.0 points), both together 11 of 12. RR014 is therefore the likely fourth monkey of the paper, an inference, as the paper does not name it.",
 ["The paper does not identify its fourth monkey; RR014, RR015 and both together are the criterion's readings, and only RR014 matches all pairs.","Eight runs of RR014 with 34>42 in place of 34>44 are not set B by the criterion's 1 Hz rule and are left out."],
 measured=[82.1,89.1,85.4,89.4,94.6,95.4,93.1,91.1,93.3,89.6,88.4,79.5])
add("seta-motor-probability","reproduced","Over the 452 set A trials P is 0 at 10 and 14 Hz, 0.500 at 18, 0.506 at 22 and 26, and 1 at 30 and 34 Hz; it never falls.",["The trials are six runs of RR014, not the paper's first three monkeys."],measured=[0,1])
add("setb-motor-probability","reproduced","P is 0.5 at every base frequency over the pairs, and 0.499 to 0.502 over trials, in RR014, RR015 and both. In single runs it ranges from 0.38 to 0.60.",measured=0.5)
seta="The paper's 493 set A neurons are from its first three monkeys, which are not in pfc-4. A deposit by one of the paper's authors, Mendeley Data doi:10.17632/9zd4yhkgb3.1, holds PFC recordings of monkey RR13; its companion paper (doi:10.1073/pnas.2519255122) gives a fixed 3-s delay, an 8 Hz difference in every pair and a mean base of 22 Hz, which fits set A. Its files answer automated requests with a browser check (HTTP 403), so they were not read. "
add("seta-monotonic-fraction","blocked",seta+"The six set A runs of RR014 have 38 usable neurons. The main reading marks 25 (0.658), but after shuffling 0.605 of all and 0.760 of the marked neurons are marked, so the agreement with 0.65 has no weight; the t test on residuals marks 0.263.",**DS)
for c,t in (("seta-sign","Of the 25 marked neurons of RR014, 0.36 are positive, 0.48 negative and 0.16 change sign."),("seta-fit-shape","In the 25 marked neurons of RR014, 0.391 of the time is linear, 0.023 soft and 0.586 hard (rule a)."),("seta-timing-groups","Of the 25 marked neurons of RR014, 0.28 are early, 0.24 persistent, 0.20 late and 0.28 in none.")):
    add(c,"blocked","Depends on seta-monotonic-fraction and is blocked with it. "+t+" With 0.760 of them marked again after shuffling, these shares have no weight.",tag="claim:seta-monotonic-fraction",**DS)
add("fig2-example-neurons","reproduced","Set B neurons were used, which are not the paper's examples. On the mean rate over the whole delay, main reading, 23 positive and 5 negative neurons of RR014 (of 310) meet both thresholds with a soft sigmoid by rule (a), 17 and 5 by rule (b), and none after shuffling. RR015 (986 neurons) has 23 and 36 by rule (a), 3 and 0 after shuffling. Both signs occur under every reading. The set A runs (38 neurons) have 0 positive and 2 negative under the main reading.",
 ["Set B neurons, as the set A runs are few.","Both operational readings of \"approximately linear\" are run and agree."])
add("fig3af-both-signs-per-group","reproduced","With set B all six combinations occur in RR014 and in RR015 under every reading and variant. Main reading, RR014, positive and negative, early 31 and 14, persistent 42 and 7, late 12 and 16; RR015 57 and 89, 37 and 54, 92 and 82. The smallest count is 1 (negative persistent, RR014, t test on residuals). Chance bears on this claim of existence; shuffled labels give a mean of 21 late neurons in RR014, against 29 true ones. With significant times of 400 ms or more, all six remain in both monkeys, with at least 3 neurons each. The set A runs have all six under the main reading, among 25 marked neurons.",
 [MARK+" The claim is kept tested, as every reading and the stricter 400-ms variant give the same outcome.",ALL])
add("fig3g-signal-time-course","partially_reproduced","Measured values are reading (b), all 1334 neurons, 757 marked, as shares of the marked; the counts are 250, 144 and 280. Both maxima exceed the minimum by more than half of it under every marking reading. RR014 with set B gives 79, 47 and 72 (with 0.1-s bins 82, 50 and 72, just short of the mark for the last second) and RR015 166, 87 and 203. With shuffled labels the course is flat (54, 40, 50). Reading (a), set A alone, gives 0.400, 0.160 and 0.440 under the main reading, within the tolerances, on 25 marked neurons of which 0.760 are marked again after shuffling; under the t test on residuals it gives 0.500, 0.100 and 0.300.",
 ["Assumption. The match under reading (a) is not taken as a reproduction, because it rests on 25 marked neurons of one monkey, most of them marked by chance, and does not hold under every reading of the slope test. Reading (b) decides and can reach only the partial outcome.",MARK+" The shape holds under every reading and is absent in shuffled data.",ALL],
 measured=[0.330,0.190,0.370],assumed=True)
add("late-neurons-scale-with-delay","blocked","No run has a delay above 3.1 s, so no neuron was recorded with a 6-s delay. The paper gives the finding as unpublished results and names no deposit. The S2 and PFC deposit on Mendeley Data (doi:10.17632/9zd4yhkgb3.1) is described with delays of 1 to 3 s only.",**DM)
OPEN=["The five readings of the criterion were run one at a time; they are described in the helper module and shown in the notebook.",
 "The kernel is cut at 4 standard deviations, as without a cut no s.e.m. is zero and open detail 4 has no meaning. Cuts at 3 and 6 give the same picture.",
 "Trials in which a unit has no spike at all are left out as not recorded when its other trials average 5 or more spikes. Keeping them gives 0.510 (RR014) and 0.567 (RR015).",
 "The sigmoid's midpoint is kept within the base frequencies; letting it lie one range outside changes no fraction.",ALL]
add("setb-monotonic-fraction","blocked","The analysis ran, but the marking procedure marks 0.146 (RR014), 0.398 (RR015) and 0.344 (both) of its marked neurons again after shuffling, against the paper's 0.04, so it is not the paper's procedure (protocol, record the attempt, on chance levels). Fractions under the main reading are 0.506 of 310 (RR014), 0.583 of 986 (RR015) and 0.565 of 1296 (both), against 0.69 of 123. Correct trials only 0.494, 0.593, 0.569; t test on residuals 0.316, 0.350, 0.342; literal degrees of freedom 0.526, 0.596, 0.579; conditions with zero s.e.m. left out 0.510, 0.586, 0.568. None is within tolerance, and by the criterion alone they would be partial or not reproduced. No reading gives both the paper's fraction and its chance rate, so no choice is defensible. Neurons with a rate change in the task (a stand-in for task-related) give 0.577 and 0.624. With one run per session 0.506 and 0.581. Ten neurons of RR015 had too few recorded trials. For the paper's authors, how was the slope's significance computed from the standard errors, was a least duration or any correction over time applied, and how were neurons judged task-related?",OPEN,**MU)
dep="Depends on setb-monotonic-fraction and is blocked with it, for the same reason. "
add("setb-sign","blocked",dep+"Main reading, positive, negative and changing, RR014 0.618, 0.293, 0.089; RR015 0.414, 0.471, 0.115; both 0.458, 0.433, 0.109. The t test on residuals gives RR014 0.735, 0.245, 0.020. By the criterion alone RR014 would be partial under every reading, RR015 not reproduced.",**MU)
add("setb-timing-groups","blocked",dep+"Main reading, early, persistent and late, RR014 0.299, 0.357, 0.185; RR015 0.270, 0.193, 0.323; both 0.276, 0.228, 0.294. No reading meets the criterion. All set B runs have a 3-s delay, so the two denominators are the same.",**MU)
add("setb-smooth-shape","blocked",dep+"Share of time linear or soft, pooled, main reading, RR014 0.559 (rule a) and 0.535 (rule b), RR015 0.570 and 0.547. The t test on residuals gives 0.684 to 0.785 and literal degrees of freedom 0.217 to 0.305. With literal degrees of freedom (2 for the line, 4 for the sigmoid) a line never has the higher Q, which cannot give the paper's 40% linear with set A. The paper gives no rule for \"approximately linear over at least half the range\". For the authors, what rule was used, and are the 2 and 4 degrees of freedom the numbers of fitted parameters?",**MU)
add("setab-similar-responses","blocked","Depends on the set A claims, whose neurons are not in the data set, and on the set B claims, which are blocked as methods_underspecified.",tag=0,**DS)
add("setb-encodes-base-not-motor","blocked",dep+"By the criterion alone, with the claim's seed, it would be reproduced under every reading and monkey, since the criterion compares with the procedure's own shuffles. Main reading, monotonic share against shuffled over five seeds, RR014 0.506 against 0.161 to 0.216, RR015 0.583 against 0.324 to 0.377. Late share, RR015 0.189 against 0.111 to 0.120, both 0.166 against 0.097 to 0.112. In RR014 alone the late share 0.094 is close to chance (0.077, 0.100, 0.058, 0.048, 0.055) and does not exceed it under one seed. That P is 0.5 holds (setb-motor-probability).",["Blocked because the protocol blocks a claim that depends on a blocked claim, though this criterion carries its own chance level."],**MU)
add("shuffle-false-positive-rate","not_reproduced","Measured on set B, both monkeys, main reading. Seeds 0, 1000, 2000, 3000 and 4000 added give RR014 0.146, 0.261, 0.204, 0.191, 0.185; RR015 0.398, 0.358, 0.376, 0.337, 0.377; both 0.344, 0.337, 0.339, 0.306, 0.336. No reading, monkey or seed is within tolerance; the nearest is RR014 with the t test on residuals, 0.071 to 0.143. The s.e.m. of few trials taken as exact makes the slope test fire in 0.033 (10 trials) and 0.017 (20 trials) of null cases at P < 0.01, and the test is repeated over the delay; a regression over trials still marks 0.094 (RR014) and 0.113 (RR015) of shuffled neurons at some time. A least duration of 300 ms gives 0.051 in RR014 but leaves 0.319 of its neurons marked. This shows that the procedure as published is incomplete or was read differently here, not that the paper's rate is wrong.",
 ["Computed on set B; the paper's 318 neurons match its set A count.","The open details of the marking procedure follow setb-monotonic-fraction; all readings are shown and agree.",ALL],measured=0.344)
add("firing-depends-on-time","reproduced","Main reading, marked neurons with a rate change between the first and last second (reading a), RR014 set B 0.745, RR015 0.683, set A runs 0.520; not persistent (reading b) 0.643, 0.807, 0.760. All are above 0.23 under every reading. Of all set B neurons, marked or not, 0.568 (RR014) and 0.609 (RR015) change their rate, so reading (a) hardly depends on the marking.",[MARK+" The outcome is the same under every reading and without the marking.",ALL])
add("inferior-convexity-only","blocked","The files give no recording sites and no pilot recordings from around the principal sulcus. The folders name only the monkey, prefront, and left or right. The paper names no deposit of them.",**DM)
add("s2-early-like-neurons","blocked","pfc-4 holds prefrontal recordings only. S2 recordings of monkeys RR11 and RR13 in this task are on Mendeley Data (doi:10.17632/9zd4yhkgb3.1), whose files answer automated requests with a browser check (HTTP 403), so they were not read.",tag=0,**DS)
add("s1-no-delay-response","blocked","pfc-4 holds prefrontal recordings only, the paper names no deposit, and a web search found no public S1 recordings of this discrimination task.",**DM)
F=[]
def f(kind,st,tag=None,**k):
    d={"kind":kind,"statement":st}|k
    if tag: d|={"notebook":nb,"output":tag}
    F.append(d)
f("data_missing","The data set holds two of the paper's four monkeys. Set A, used with the first three, is in six runs of RR014 only (452 trials, 39 electrodes with spikes, against 493 neurons), and no run has the 6-s delay. The set A and 6-s findings cannot be tested.","finding-set-a-and-6s-missing",severity="major")
f("data_missing","In RR015 the key release time (KU) is empty in 96% of trials and PK and RW in nearly all, and PU is 3000 ms after the end of the comparison in most trials, while in RR014 it follows by a median of 591 ms. Reaction times of RR015 cannot be had, and nothing says that its trials end differently.","finding-response-times",severity="major")
f("metadata_insufficient","On 48 of 1699 electrodes a unit that averages 5 or more spikes in its other trials has 10 or more trials in a row without a spike, up to 178. The files give these as empty trains and do not say that the unit was not being recorded, so they can be taken for silence.","finding-lost-units",severity="major")
f("selection_undocumented","Nothing says which neurons, or which monkey, the paper analysed. RR014, whose performance matches Figure 1c, has 310 electrodes with spikes under set B, and RR015 has 996, against the paper's 123 neurons judged task-related.","finding-no-task-related-flag",about="data",severity="major")
f("metadata_error","The description says that both monkeys had the base frequencies 10, 14, 18, 24, 30 and 34 Hz. 54 of 267 runs use others, among them set A and sets with a fixed 20 Hz or many pairs, and eight runs pair 34 with 42 Hz in place of 44. The column of2 has no description, differs from f2 in 2142 trials and reaches 522818.1; of1 differs from f1 in 20. One trial (R14076_001, row 42) has no comparison onset and a base stimulus of zero length.","finding-other-sets-and-columns",severity="minor")
f("metadata_insufficient","Several sessions have more than one file (for example R14027_001 and R14027_002). The description calls each file a session and does not say whether an electrode holds the same neuron in them. Log rates agree more between such files (r = 0.82) than between consecutive sessions (0.38), so probably many do.","finding-runs-of-one-session",severity="minor")
f("methods_unavailable","The Methods do not fix the marking of monotonic neurons well enough to repeat it. As published it marks 0.146 to 0.398 of shuffled neurons here, against the paper's 0.04, and even a regression over trials at P < 0.01 marks about 0.10 at some time of a 3-s delay. How was the significance of the slope computed from the standard errors, were error trials used, and was a least duration, a time step or a correction over time applied?")
f("methods_unavailable","A soft sigmoid is defined as approximately linear over at least half the range of base frequencies, with no rule for approximately linear, and the fits are given 2 (linear) and 4 (sigmoidal) degrees of freedom. Taken literally these would never favour a line, against the paper's 40% linear. What rule was used, and are 2 and 4 the numbers of fitted parameters?")
rec={"schema_version":3,"id":"romo-1999-01","datasets":[{"archive":"crcns","id":"pfc-4","version":"unversioned","doi":"10.6080/K0V40S4D","relation":"primary"}],
"missing_datasets":[{"archive":"mendeley","id":"9zd4yhkgb3","name":"Single-neuron spike trains from macaque prefrontal and secondary somatosensory cortex during a vibrotactile frequency-discrimination working-memory task (Serrano-Fernandez, Romo and Parga, 2026)","why":"Public (doi:10.17632/9zd4yhkgb3.1, CC BY 4.0) and names this paper as an original publication, with PFC and S2 recordings of monkey RR13 and S2 recordings of RR11. The site answers automated file requests with a browser check (HTTP 403), and the registry has no reader for Mendeley Data. That RR13 worked with set A is inferred from the companion paper, not checked in the files."}],
"paper":"doi:10.1038/20939","date":"2026-12-22","entry":"romo-1999",
"provenance":{"kind":"agent","accountable":{"name":"CatalystNeuro"},"agent":{"harness":"Claude Code","model":"claude-opus-5-6","protocol":"pilot-20"},"runner":{"platform":"GitHub Actions","url":"https://github.com/encorescience/encore-registry/actions/runs/50983922870"}},
"outcomes":o,"findings":F}
s=yaml.safe_dump(rec,sort_keys=False,width=100,allow_unicode=True)
assert "—" not in s and " rather" not in s
open("attempts/romo-1999-01.yaml","w").write(s); print(len(o))
E
python $TMPDIR/rec.py && python tools/entry.py all entries/romo-1999 2>&1 | tail -20 && python tools/entry.py handover entries/romo-1999; python $TMPDIR/out.py $TMPDIR > $TMPDIR/out3.txt; diff $TMPDIR/out2.txt $TMPDIR/out3.txt; git status --short; date -u
```

```
55 cells
23
Installed kernelspec registry-romo-1999 in executed/romo-1999/.venv/share/jupyter/kernels/registry-romo-1999
0 error(s)
pass  reproduce_romo_1999.ipynb  (138 s)
wrote executed/romo-1999/handover
165d164
< 
202c201
< 10 settings in 106 s
---
> 10 settings in 99 s
692c691
< Notebook run time 2.3 min; peak memory 1.5 GB
---
> Notebook run time 2.2 min; peak memory 1.5 GB
?? .bash_profile
?? .bashrc
?? .gitconfig
?? .idea
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
git status --short --ignored entries/romo-1999 scripts; ls -la scripts | head -4; git diff --stat; grep -c "Result:" executed/romo-1999/handover/*.ipynb; ls executed/romo-1999/handover; python - <<'E'
import yaml,collections
r=yaml.safe_load(open('attempts/romo-1999-01.yaml')); c=yaml.safe_load(open('claims/romo-1999.yaml'))
print(len(c['claims']),{x['id'] for x in c['claims']}^{x['claim'] for x in r['outcomes']},collections.Counter((x['outcome'],x.get('blocked_by')) for x in r['outcomes']))
E
```

```
?? entries/romo-1999/
?? scripts
!! entries/romo-1999/__pycache__/
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 22 05:45 scripts
0
pwm.py
reproduce_romo_1999.ipynb
romo-1999.yaml
23 set() Counter({('reproduced', None): 6, ('blocked', 'dataset_missing'): 6, ('blocked', 'methods_underspecified'): 5, ('blocked', 'data_missing'): 3, ('partially_reproduced', None): 2, ('not_reproduced', None): 1})
```

**Agent**

The attempt on romo-1999 is finished through step 6: 6 claims reproduced, 2 partially reproduced, 1 not reproduced and 14 blocked. The entry passes its checks and ran from a clean environment in 138 s. I have not verified it, and nothing is committed.

## 1. Outcomes

| Claim | Outcome |
|---|---|
| fig1c-setb-performance | reproduced: in monkey RR014 all 12 pairs are within 2.5 points |
| fig1b-seta-performance | partially reproduced: 6 or 7 of 10 pairs, from six runs of RR014 |
| seta-motor-probability | reproduced |
| setb-motor-probability | reproduced |
| shuffle-false-positive-rate | not reproduced: 0.146 to 0.398, paper 0.04 |
| fig2-example-neurons | reproduced, on set B neurons |
| fig3af-both-signs-per-group | reproduced |
| fig3g-signal-time-course | partially reproduced, resting on an assumption |
| firing-depends-on-time | reproduced |
| setb-monotonic-fraction | blocked, `methods_underspecified`: 0.506 in RR014, 0.583 in RR015, paper 0.69 |
| setb-sign, setb-timing-groups, setb-smooth-shape, setb-encodes-base-not-motor | blocked, `methods_underspecified`: they depend on setb-monotonic-fraction |
| seta-monotonic-fraction, seta-sign, seta-fit-shape, seta-timing-groups, setab-similar-responses | blocked, `dataset_missing` |
| s2-early-like-neurons | blocked, `dataset_missing` |
| late-neurons-scale-with-delay, inferior-convexity-only, s1-no-delay-response | blocked, `data_missing` |

## 2. Dataset, assumptions and questions

**What the dataset holds**
- RR014's performance matches Figure 1c almost exactly, so it is probably the paper's fourth monkey.
- Set A appears only in six short RR014 runs, and there are no 6-s delays.
- RR015 has almost no key release times.
- On 48 electrodes the unit has 10 or more trials in a row without a spike, and the files do not say it was not being recorded.
- Nothing marks the 123 neurons the paper analysed.
- 54 of 267 runs use base frequencies that the description does not give.

**A second deposit to list for this paper:** [Mendeley Data 9zd4yhkgb3](https://data.mendeley.com/datasets/9zd4yhkgb3/1) (doi:10.17632/9zd4yhkgb3.1).
- It names this paper as an original source and holds prefrontal and S2 recordings of monkey RR13.
- Its [companion paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC12772205) describes stimuli that fit set A. I inferred that and have not seen the files.
- The site answers automated file requests with a browser check (HTTP 403), and I did not try to get around it.
- If someone supplies the files, up to six blocked claims might become testable.

**Assumptions**
- fig3g: set A alone matches the paper's numbers, but I did not count that as a reproduction. It rests on 25 neurons, 76% of which are marked again after shuffling.
- Three smaller choices do not change an outcome: where the kernel is cut, dropping trials where the unit looks unrecorded, and the bounds on the sigmoid's midpoint.

**Questions for the paper's authors**
- How was the slope's significance computed, and was a minimum duration or a correction over time applied?
- Were error trials used?
- How were neurons judged task-related?
- What counts as "approximately linear", and what do the 2 and 4 degrees of freedom mean?

I asked a reader nothing.

## 3. Where the protocol was unclear

1. **Dependent claims:** a claim that depends on a blocked one must be blocked, even when its own criterion corrects for chance. setb-encodes-base-not-motor would otherwise be reproduced under every reading with the claim's seed. In RR014 alone its late-neuron share is close to chance. I followed the rule and recorded the numbers.
2. **Reach of the chance-rate rule:** it does not say whether it covers claims that use the selection without a declared dependency. I kept fig3af, fig3g and firing-depends-on-time as tested because every reading gives the same outcome.
3. **The chance-rate claim itself:** the protocol does not say whether a mismatch there is "not reproduced" or "blocked". I used "not reproduced".
4. **A criterion met by chance:** nothing covers this case (fig3g, set A alone). I recorded an assumption.
5. **Public data that software cannot fetch, in an archive the registry does not read:** no block reason fits exactly. I used `dataset_missing`.
6. **Set A trials from a different animal than the paper's:** the protocol does not say whether to test these. I tested performance and blocked the neuron claims.
7. **What a session is:** some sessions have several files. I treated each file as a session, as the description does, and showed one run per session as a variant.
8. **Blocked claims that were still run:** the protocol does not say how to show them. I gave them tagged sections with a "Result: blocked" line.

## 4. Runtime and failures

- The notebook takes about 2.2 minutes and 1.5 GB, and two clean runs gave identical results. The work took about half an hour.
- The only failure was the Mendeley download.
- Git lists files such as `.bashrc`, `.mcp.json` and `scripts` as untracked. They are sandbox placeholders, so the workflow should stage only `entries/romo-1999/` and `attempts/romo-1999-01.yaml`.

## End of run

51 turns, 25 minutes, $5.50 at API prices, result: success.
