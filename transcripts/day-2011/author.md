# day-2011 · author · run 51176323435

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; ls paper docs claims entries attempts; cat docs/protocol.md
```

```
<persisted-output>
Output too large (77.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ba657396-8aa4-4eb1-b895-e79dcb815944/tool-results/bcap6318w.txt

Preview (first 2KB):
Tue Dec 22 21:43:41 UTC 2026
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
cat README.md docs/design.md docs/archives/crcns.md; cat claims/day-2011.yaml; cat paper/am-1.data-description.txt; wc paper/*
```

Result: not kept, because it reads the paper's text.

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

**Agent calls Read**

```json
{
 "file_path": "claims/day-2011.yaml"
}
```

```
1	# Claims for Day, Kerrigan, Aoki & Nick (2011), J Neurophysiol 106:3205-3215, on CRCNS am-1.
2	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-22,
3	# protocol as stated in docs/protocol.md. The writer did not look at the dataset's data or files.
4	# Its description (paper/am-1.data-description.txt) was read, including the table there that lists
5	# sessions, birds, ages, identified units and antidromic latencies. No claim, expected value or
6	# criterion comes from it.
7	#
8	# Text read: the version of record, as a text extraction of the publisher's PDF, with the PDF.
9	# The extraction prints "<", ">", "=", "+/-" and Greek letters as a replacement glyph. They were
10	# read from rendered PDF pages 2 to 9, and quotes are cut around them. The paper refers to no
11	# supplement.
12	#
13	# Code read: none. The paper links no analysis code of its own. It names MClust 3.5
14	# (A. D. Redish) and KlustaKwik (K. Harris) for spike sorting and otherwise says "custom software".
15	#
16	# Data the paper used. Male zebra finches under urethane anesthesia, head-fixed. HVC of the right
17	# hemisphere recorded with a 4-tetrode NeuroNexus array (a4x1, shanks 150 um apart, rostrocaudal),
18	# 15 channels (one site of one tetrode was given up to record sound), 22.05 kHz, 300 to 10,000 Hz,
19	# in 10- to 15-min sessions. Bipolar electrodes in Area X and RA, one stimulated at a time, single
20	# 200-us monophasic pulses at 0.5 Hz, 20 to 400 uA, at the beginning and end of each session, with
[... 662 more lines not kept]
```

**Agent calls Bash**

```bash
cat paper/am-1.data-description.txt | head -c 28000; wc -c paper/*
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat docs/archives/crcns.md; ls entries/fouke-2025; ls claims | grep day; ls questions | head; ls -a entries | grep day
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
[... 23 more lines not kept]
```

**Agent calls Bash**

```bash
cat paper/10.1152-jn.00468.2011.txt | head -c 29000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat paper/10.1152-jn.00468.2011.txt | tail -c +29000 | head -c 14000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd entries/fouke-2025; cat README.md entry.yaml requirements.in; head -80 omr.py; cat ../../attempts/fouke-2025-01.yaml | head -c 14000; cat ../../papers/datasets/day-2011.yaml; ls ../../papers ../../papers/author-notes ../../tools; cat ../../targets/crcns.json | grep -n -A15 am-1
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
[... 450 more lines not kept]
```

**Agent calls Bash**

```bash
curl -s "https://crcnsarchive.s3-us-west-2.amazonaws.com/?list-type=2&prefix=am-1/" | python3 -c "
import sys,re
t=sys.stdin.read()
for k,s in re.findall(r'<Key>(.*?)</Key>.*?<Size>(\d+)</Size>',t): print(k,int(s)/1e6)"; which python uv; python --version; nproc; free -g; python -c "import numpy,scipy,fsspec,sklearn,h5py,matplotlib,nbformat;print('ok')"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd  echo $TMPDIR; mkdir -p $TMPDIR/w; uv venv -q --python 3.13 $TMPDIR/v && uv pip install -q --python $TMPDIR/v/bin/python numpy scipy fsspec aiohttp h5py matplotlib pandas requests nbformat scikit-learn 2>&1 | tail -2
cat > $TMPDIR/w/ls.py <<'E'
import fsspec,zipfile,re,urllib.request,json,concurrent.futures as cf
B='https://crcnsarchive.s3-us-west-2.amazonaws.com/'
t=urllib.request.urlopen(B+'?list-type=2&prefix=am-1/').read().decode()
K=[k for k in re.findall(r'<Key>(.*?)</Key>',t) if k.endswith('.zip')]
def f(k):
    z=zipfile.ZipFile(fsspec.open(B+k,block_size=2**20).open())
    return k,[(i.filename,i.file_size,i.compress_size,i.CRC,i.compress_type) for i in z.infolist()]
with cf.ThreadPoolExecutor(8) as e: r=dict(e.map(f,K))
import os
json.dump(r,open(os.path.dirname(__file__)+'/ls.json','w'))
for k in r: print(k,len(r[k]))
E
time $TMPDIR/v/bin/python $TMPDIR/w/ls.py; for f in checksums.md5 filelist.txt CONDITIONS.txt; do curl -s https://crcnsarchive.s3-us-west-2.amazonaws.com/am-1/$f; done
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/w; python - <<'E'
import json
r=json.load(open('ls.json'))
for k in ['am-1/7327_R161_011510_Adult7327_RA.zip','am-1/6293_O236_122010_Adult6293pair.zip','am-1/Toolbox.zip']:
    print('##',k)
    for n,s,c,crc,t in r[k]:
        if '__MACOSX' in n or n.endswith('/'): continue
        print(f'{s/1e6:9.2f} {c/1e6:9.2f} {t}',n)
E
```

```
<persisted-output>
Output too large (34.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ba657396-8aa4-4eb1-b895-e79dcb815944/tool-results/bs5t7c689.txt

Preview (first 2KB):
## am-1/7327_R161_011510_Adult7327_RA.zip
  2851.08   1256.78 8 7327_R161_011510_Adult7327_RA/data7341537327.txt
     0.00      0.00 8 7327_R161_011510_Adult7327_RA/dir7341537327_CluRun1_Tet3/autodflts.mclust
     0.01      0.01 8 7327_R161_011510_Adult7327_RA/dir7341537327_CluRun1_Tet3/autosave.clusters
     0.00      0.00 0 7327_R161_011510_Adult7327_RA/dir7341537327_CluRun1_Tet3/burst1.mat
     0.00      0.00 0 7327_R161_011510_Adult7327_RA/dir7341537327_CluRun1_Tet3/burst2.mat
     0.00      0.00 0 7327_R161_011510_Adult7327_RA/dir7341537327_CluRun1_Tet3/burst3.mat
     0.00      0.00 8 7327_R161_011510_Adult7327_RA/dir7341537327_CluRun1_Tet3/clustdat.mat
     0.06      0.06 8 7327_R161_011510_Adult7327_RA/dir7341537327_CluRun1_Tet3/cluster0.mat
     0.48      0.48 8 7327_R161_011510_Adult7327_RA/dir7341537327_CluRun1_Tet3/cluster1.mat
     0.16      0.16 8 7327_R161_011510_Adult7327_RA/dir7341537327_CluRun1_Tet3/cluster2.mat
     0.11      0.11 8 7327_R161_011510_Adult7327_RA/dir7341537327_CluRun1_Tet3/cluster3.mat
     1.36      1.36 8 7327_R161_011510_Adult7327_RA/dir7341537327_CluRun1_Tet3/clusterwvLONG1.mat
     0.45      0.45 8 7327_R161_011510_Adult7327_RA/dir7341537327_CluRun1_Tet3/clusterwvLONG2.mat
     0.30      0.30 8 7327_R161_011510_Adult7327_RA/dir7341537327_CluRun1_Tet3/clusterwvLONG3.mat
     0.02      0.00 8 7327_R161_011510_Adult7327_RA/dir7341537327_CluRun1_Tet3/dir7341537327_CluRun1_Tet3_012411.xls
[... 8 more lines not kept]
```

**Agent**

The dataset holds 29 sessions. Bird R-493 (Fig. 8) isn't among them, so those two claims can't be tested. Next I'm looking at the file structure of the adult sessions.

**Agent calls Bash**

```bash
cd $TMPDIR/w; python - <<'E'
import json,re
r=json.load(open('ls.json'))
def show(k,tail=True):
    print('##',k)
    for n,s,c,crc,t in r[k]:
        if '__MACOSX' in n or n.endswith('/') : continue
        print(f'{s/1e6:.2f} {t}',n.split('/',1)[1])
show('am-1/7327_R161_011510_Adult7327_RA.zip')
for n,*_ in r['am-1/Toolbox.zip']:
    if 'MACOSX' not in n: print(n)
E
```

```
## am-1/7327_R161_011510_Adult7327_RA.zip
2851.08 8 data7341537327.txt
0.00 8 dir7341537327_CluRun1_Tet3/autodflts.mclust
0.01 8 dir7341537327_CluRun1_Tet3/autosave.clusters
0.00 0 dir7341537327_CluRun1_Tet3/burst1.mat
0.00 0 dir7341537327_CluRun1_Tet3/burst2.mat
0.00 0 dir7341537327_CluRun1_Tet3/burst3.mat
0.00 8 dir7341537327_CluRun1_Tet3/clustdat.mat
0.06 8 dir7341537327_CluRun1_Tet3/cluster0.mat
0.48 8 dir7341537327_CluRun1_Tet3/cluster1.mat
0.16 8 dir7341537327_CluRun1_Tet3/cluster2.mat
0.11 8 dir7341537327_CluRun1_Tet3/cluster3.mat
1.36 8 dir7341537327_CluRun1_Tet3/clusterwvLONG1.mat
0.45 8 dir7341537327_CluRun1_Tet3/clusterwvLONG2.mat
0.30 8 dir7341537327_CluRun1_Tet3/clusterwvLONG3.mat
0.02 8 dir7341537327_CluRun1_Tet3/dir7341537327_CluRun1_Tet3_012411.xls
0.01 8 dir7341537327_CluRun1_Tet3/dir7341537327_CluRun1_Tet3_110510x.xls
0.02 8 dir7341537327_CluRun1_Tet3/dir7341537327_CluRun1_Tet3_isi101111.xls
0.00 8 dir7341537327_CluRun1_Tet3/dir7341537327_CluRun1_Tet3x.txt
0.00 8 dir7341537327_CluRun1_Tet3/filestats3.mat
[... 184 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; python - <<'E'
import json,re
r=json.load(open('ls.json'))
for k,v in r.items():
    if 'dult' not in k and '6216' not in k: continue
    print('##',k)
    d={}
    for n,s,c,crc,t in v:
        if '__MACOSX' in n or n.endswith('/'): continue
        p=n.split('/')
        d.setdefault('/'.join(p[1:-1]),[]).append((p[-1],s))
    for dd,f in d.items():
        cl=sorted(x for x,_ in f if re.match(r'cluster\d+\.mat',x))
        oth=[(x,round(s/1e6,2)) for x,s in f if re.search(r'^(data|info|stim|twv|antid)|\.t$|\.xls|qual|stats|spikedat',x)]
        print('  [',dd,']',len(f),'clusters',[re.findall(r'\d+',c)[0] for c in cl]); print('      ',oth)
E
```

```
<persisted-output>
Output too large (34KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ba657396-8aa4-4eb1-b895-e79dcb815944/tool-results/b8z289pza.txt

Preview (first 2KB):
## am-1/1649_R25_020210_Adult1649_RA.zip
  [  ] 2 clusters []
       [('data734171649.txt', 3133.46), ('info734171649.mat', 0.0)]
  [ dir734171649_CluRun1_Tet2 ] 40 clusters ['1', '2']
       [('dir734171649_CluRun1_Tet2_012411.xls', 0.02), ('dir734171649_CluRun1_Tet2_050310x.xls', 0.01), ('dir734171649_CluRun1_Tet2_isi101111.xls', 0.02), ('filestats2.mat', 0.0), ('spikedat1.mat', 0.0), ('spikedat2.mat', 0.0), ('stimtimes.mat', 0.0), ('t734171649-2_1.t', 0.0), ('t734171649-2_2.t', 0.0), ('twv.mat', 8.92), ('twvlong.mat', 25.3)]
  [ dir734171649_CluRun1_Tet3 ] 31 clusters ['1']
       [('dir734171649_CluRun1_Tet3_012411.xls', 0.02), ('dir734171649_CluRun1_Tet3_050310x.xls', 0.01), ('dir734171649_CluRun1_Tet3_isi101111.xls', 0.02), ('filestats3.mat', 0.01), ('spikedat1.mat', 0.0), ('stimtimes.mat', 0.0), ('t734171649-3_1.t', 0.0), ('twv.mat', 28.21), ('twvlong.mat', 80.36)]
  [ dir734171649_CluRun1_Tet4 ] 41 clusters ['0', '1', '2']
       [('dir734171649_CluRun1_Tet4_012411.xls', 0.02), ('dir734171649_CluRun1_Tet4_050310x.xls', 0.01), ('dir734171649_CluRun1_Tet4_isi101111.xls', 0.02), ('filestats4.mat', 0.01), ('spikedat1.mat', 0.0), ('spikedat2.mat', 0.0), ('stimtimes.mat', 0.0), ('t734171649-4_1.t', 0.0), ('t734171649-4_2.t', 0.0), ('twv.mat', 13.11), ('twvlong.mat', 37.38)]
## am-1/5846_O491_092911_Adult5846_X.zip
  [  ] 2 clusters []
       [('data7347755846.txt', 4178.24), ('info7347755846.mat', 0.0)]
  [ dir7347755846_CluRun1_Tet1 ] 37 clusters ['1', '2']
       [('dir7347755846_CluRun1_Tet1_isi101111.xls', 0.02), ('filestats1.mat', 0.0), ('spikedat1.mat', 0.0), ('spikedat2.mat', 0.0), ('stimtimes.mat', 0.0), ('t7347755846-1_1.t', 0.0), ('t7347755846-1_2.t', 0.0), ('twv.mat', 11.3), ('twvlong.mat', 32.82)]
  [ dir7347755846_CluRun1_T
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; uv pip install -q --python $TMPDIR/v/bin/python xlrd; cat > z.py <<'E'
import fsspec,zipfile,io,json,os,re
from scipy.io import loadmat
B='https://crcnsarchive.s3-us-west-2.amazonaws.com/'
L=json.load(open(os.path.dirname(os.path.abspath(__file__))+'/ls.json'))
def key(s): return [k for k in L if k.startswith('am-1/'+str(s))][0]
_c={}
def zf(s):
    if s not in _c: _c[s]=zipfile.ZipFile(fsspec.open(B+key(s),block_size=2**20).open())
    return _c[s]
def names(s): return [n[0] for n in L[key(s)] if '__MACOSX' not in n[0] and not n[0].endswith('/')]
def rd(s,pat):
    n=[x for x in names(s) if re.search(pat,x)]
    return n,[zf(s).read(x) for x in n]
E
cat > a.py <<'E'
from z import *
import numpy as np,xlrd
np.set_printoptions(threshold=30,linewidth=180)
def desc(o,p='',d=0):
    if isinstance(o,np.ndarray) and o.dtype.names:
        for n in o.dtype.names:
            desc(o[n].flat[0] if o.size else None,p+'.'+n,d+1)
    elif isinstance(o,np.ndarray):
        print(p,o.dtype,o.shape,str(o.ravel()[:8]) if o.dtype!=object else '')
        if o.dtype==object:
            for i,x in enumerate(o.flat[:3] if False else list(o.flat)[:4]): desc(x,p+f'[{i}]',d+1)
    else: print(p,type(o),o)
for n in names(7327):
    if 'Tet3/' not in n and 'info' not in n: continue
    b=n.split('/')[-1]
    if n.endswith('.mat') and not re.search(r'[13]\.mat$',b) or 'info' in b or 'filestats' in b:
        print('==',n)
        try:
            m=loadmat(io.BytesIO(zf(7327).read(n)))
            for k,v in m.items():
                if not k.startswith('__'): desc(v,k)
        except Exception as e: print('ERR',e)
    if n.endswith('.xls') :
        print('==',n); w=xlrd.open_workbook(file_contents=zf(7327).read(n))
        for s in w.sheets():
            print(s.name,s.nrows,s.ncols)
            for i in range(min(s.nrows,45)): print([c for c in s.row_values(i) if c!=''])
    if n.endswith('x.txt') or n.endswith('.log') or 'clusters'==n.split('.')[-1]: print('==',n,zf(7327).read(n)[:700])
E
python - <<'E'
E
$TMPDIR/v/bin/python a.py; for f in README.md daq6.m Nick_TetLoadEngd.m prep4Clust.m spiketimes_tetd.m tetread.m; do echo "#### $f"; done
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > tb.py <<'E'
import fsspec,zipfile
from z import *
z=zipfile.ZipFile(fsspec.open(B+'am-1/Toolbox.zip',block_size=2**20).open())
for f in ['README.md','Nick_TetLoadEngd.m','prep4Clust.m','spiketimes_tetd.m','tetread.m','.git/config','.git/packed-refs']:
    print('####',f); print(z.read('Toolbox/'+f).decode('latin1')[:12000])
E
$TMPDIR/v/bin/python tb.py
```

```
== 7327_R161_011510_Adult7327_RA/dir7341537327_CluRun1_Tet3/autosave.clusters b'MATLAB 5.0 MAT-file, Platform: PCWIN64, Created on: Sun Feb 06 11:03:18 2011                                                \x00\x01IM\x0f\x00\x00\x00\x07\x01\x00\x00x\x9c\xe3c``p`c`\x00"\x06\x0e fca\x00\x03V(\xdf\x01\x88\x99\x81\x98\x11\x88y\x81\xd8\xd79\xa7\xb4\xb8$\xde9?\'\xbf\xa8\x18\xc8\xe7\x04)fc\xc0\x01>\xd8\xc3X\xf3\xe7\x81\xc0=8_\x00\x0c\x1e\xd8\xa3\xab+\x04\x83\x87\xf6\xa8\xf2\x98\xe6\xa1\xeb\x87\xf1a\xb4\x04\x18\xbc\xc0P\x8f*\xfe\x01C?.{`t(\x18\\\x85\xd3a`\xfa)N\x1a\xdd\x1e\x18\r\xd1\x7f\x14n\x0eD\xfc\x01\\\xdf\xeaU \xf0\n\xc3=\xb4\x06\x93T<\x81\xe8\x90=\x84\xbed\x7f{[.\x08A\xf9\x8f\xec\xb7\x83\xb9\xcf\xec\xef\x80\xc5_\x13t\xdf\x83\xfb`\x00\r\xbf\r8\xe2\x0f\x01\xaa\xc0\xe0\x15\x868z<\x10\xf2\x07i\xf1\x8f\xcb=\x98\xe9\n{\xbc20\xa0\xa7\x07\xe2\xe4\x89\x07\xf4J/\xd4\x89\x7fL\xfb\xe7\xce\x01\x8178\xe3U\x04\x0c\x9e\xd8C\xd2\xcb{\x9c\xea\xd0\xedA\x8f\x1f\x08}\x81\xc8\xfc\x8f\x0e0\xf3)mi\xda\x01r\xd3\x0b\xb9\xf1\x0f\x003{\x17D\x0f\x00\x00\x00? \x00\x00x\x9c\xecYgtSg\xb6U\xef\xbd\xf7\xde{\xef]\xb2,\xc9*&\xa67\x1b\xb0\xe9\x18\x02\x86`L \xa18`\x9a\r\xa1\x87\x80C\t%\x06B\x8d\rC1\x043\x94\xd0\x9b\xf3L\x1cz\x0b\x10HB30f\x1e\x0cIff\xcd\xbc\xfc\xc8\x9f\xe7\xb3\xd6\xd1w\xf7\xf9\xf6\xbe\x92\xce\xbdw\xad-\x1d\x1c\x00\x00\xe8\xef\x01\x00`\xad+\xa25\x81\x10\xc0\xdf\x03\xfa\x06\xb7&\xe4\xf5\x8ao\xcdTx\xf0\xc8\x11%\xf9\x7f\x7f-\x1a>\x02\x80{Ef\xbd\xd5\x83\x01\xff\xac\x7f\x93\x80\xd7+\xb25\x87\xf4\xe9\xf3\xbf\xa7\xf8\x07\x1f\x02 \xbc\xde\xdf\xd3\x9a\xc5\xbd\x86\x14\x01~\x15\xa3\x0b\x07\x0cI\xb7\xd6F\xbc\xc6\xa5\xbf\xc3\xaf\xf6\xf3\x86\x8e\x1c\xde\xe7u\xa5\xf4w\xb8\xcfh\xc0o\xa2O\xe9oq\xb0\xb00:\xb8W\xbf\x7f\xe0\xe1E}z\r\xee\xf3v\x7fHi\xee\xd0\x01\xc5%#\xde\xe2\xcc\xf0\x01\xfd\xde\xd6\xa2C\x87\xf7\x1ePXXT\xfc\xba\xf4\xaa/\x06\xc0\xdb\xbe@\xfeE_\xde\xf4\xf5U\x10ZQNQ\xd1\xb0W:\xc5\xaft\xc0\xdf\xe9\xde\xc4\x9b\xfa\xffG\xfe\xaf\xfb\n\xfb\x0f'
== 7327_R161_011510_Adult7327_RA/dir7341537327_CluRun1_Tet3/bu
[... 100 more lines not kept]
```

```
<persisted-output>
Output too large (31.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ba657396-8aa4-4eb1-b895-e79dcb815944/tool-results/b52vn0hka.txt

Preview (first 2KB):
#### README.md
DataAcquisition_MatlabFunction
===============

This legacy code is provided for those of you who would like an inexpensive way to acquire tetrode data. 
You may modify it as you wish (see LICENSE). It requires matlab and the Data Acquisition Toolbox.
Getting it to work on your particular system may be problematic due to incompatibilities in the parent application, 
OS, and/or NI card.

This daq6.m function was used to acquire data for several neuroscience papers, including:

Identification of single neurons in a forebrain network.
Day NF, Kerrigan SJ, Aoki N, Nick TA.
J Neurophysiol. 2011 Dec;106(6):3205-15

Directed functional connectivity matures with motor learning in a cortical pattern generator.
[... 25 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; $TMPDIR/v/bin/python tb.py > tb.txt; grep -n '####' tb.txt; sed -n '/#### Nick_Tet/,/#### tetread/p' tb.txt | grep -v '^%*\s*$'| cut -c1-170
```

```
1:#### README.md
49:#### Nick_TetLoadEngd.m
199:#### prep4Clust.m
602:#### spiketimes_tetd.m
691:#### tetread.m
1080:#### .git/config
1095:#### .git/packed-refs
#### Nick_TetLoadEngd.m
function [t,wv] = Nick_TetLoadEngd(filename,records_to_get,record_units)
%form:  [t,wv] = loadforclustunpkc(filename,records_to_get,record_units)
%these data are for export to mclust for cluster analysis
% this file must be updated in matlab_functions/tetrodeanalysis &
% matlab_functions\MClust-3.5\MClust\LoadingEngines\Nick_TetLoadEng
%fs=22050;
%look for mat file containing all t's and wv's in current directory
x=which('twv.mat');
if isempty(x) %mat file has not been created from binary files
    sprintf('Converting binary files to handy mat file...')
    fn=FindFiles('filestats');
    fn=fn{1};
[... 479 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -n '/#### tetread/,$p' tb.txt | grep -n -i 'fread\|fopen\|fseek\|channel\|chan\|fs\b' | cut -c1-170 | head -60; cat > inv.py <<'E'
from z import *
import numpy as np, concurrent.futures as cf
def m(s,n): return loadmat(io.BytesIO(zf(s).read(n)))
def run(s):
    out=[f'## {key(s)}']
    z=zf(s); 
    ds=sorted({n.rsplit('/',1)[0] for n in names(s) if 'cluster' in n})
    for n in names(s):
        if 'info' in n.split('/')[-1]:
            q=m(s,n); out.append('  '+n.split('/')[-1]+str({k:np.ravel(v)[:3].tolist() for k,v in q.items() if k[:2]!='__'}))
        if re.search(r'/data[^/]*\.txt$',n): out.append(f'  {n} {z.getinfo(n).file_size}')
    for d in ds:
        fl=[n for n in names(s) if n.rsplit('/',1)[0]==d]
        b={n.rsplit('/',1)[1]:n for n in fl}
        out.append('  -- '+d)
        for x,n in b.items():
            if x.startswith('filestats'):
                q=m(s,n); out.append(f"     {x} tr={np.ravel(q.get('timerange'))} fs={np.ravel(q['fs'])} ch={np.ravel(q['channels'])} len={np.ravel(q.get('triallen'))} sz={np.ravel(q.get('sizetimes'))} mthr={np.round(np.ravel(q.get('mthr')),4)}")
            if x=='stimtimes.mat':
                q=m(s,n)
                for k,v in q.items():
                    if k[:2]!='__':
                        v=np.ravel(v).astype(float)/22050; 
                        g=np.flatnonzero(np.diff(v)>60)
                        out.append(f'     stim {k} n={v.size} range {v[:1]} {v[-1:]} biggaps {[(round(v[i]),round(v[i+1])) for i in g]} mindiff {np.diff(v).min() if v.size>1 else None}')
            if x.startswith('latency'):
                q=m(s,n); L=np.ravel(q['lat'][:,0]) if 'lat' in q else []; out.append(f"     {x} { {k:np.shape(v) for k,v in q.items() if k[:2]!='__'} } mean {np.mean(L):.3f} sd {np.std(L,ddof=1)*1000:.1f}us rng {np.min(L):.2f} {np.max(L):.2f}" if len(L) else f'     {x} {list(q)}')
            if re.match(r'(clustdat)',x):
                q=m(s,n); out.append(f"     {x} { {k:(np.ravel(v).tolist() if np.size(v)<25 else np.shape(v)) for k,v in q.items() if k[:2]!='__'} }")
            r=re.match(r'cluster(\d+)\.mat',x)
            if r:
                q=m(s,n); t=np.ravel(q['spktimes']).astype(float)/22050
                w=np.ravel(q['spktimesWithStim']) if 'spktimesWithStim' in q else []
                out.append(f"     c{r[1]} n={t.size} stimn={len(w)} t {t.min() if t.size else 0:.0f}-{t.max() if t.size else 0:.0f} viol {np.ravel(q.get('prcviol'))} fr {np.ravel(q.get('fr'))} keys {[k for k in q if k[:2]!='__' and k not in('spktimes','spktimesWithStim','prcviol','fr','waveforms')]}")
        oth=[x for x in b if not re.match(r'(cluster|filestats|stimt|burst|isidat|spikedat|spikewid|Run-|swv|wv|t\d|twv|Finished|autod|autos|dir.*xls|latency|clustdat)',x)]
        if oth: out.append('     other '+str(oth))
    return '\n'.join(out)
import sys
S=[k.split('/')[1][:4] for k in L if 'Tool' not in k]
with cf.ProcessPoolExecutor(4) as e:
    r=list(e.map(run,S))
open('inv.txt','w').write('\n'.join(r))
E
time $TMPDIR/v/bin/python inv.py; wc inv.txt
```

```
72:    set(handles.fs,'Value',22050);
75:%initialize channels
151:sprintf('One of the channels from the 4th tetrode was discarded due to bandwidth limitations (16 chs).')
173:%get channels,plotduration and sampling rate
175:        %add 1 to channels because AM amp is 0-15 and NI is 1-16
177:        sr=get(handles.fs,'Value');
197:            dat=daqread(filename,'Channels',c,'Samples',[1 round(ed*sr)]);
199:            dat=daqread(filename,'Channels',c,'Samples',[round(beg*sr)+1 round(ed*sr)]);
233:            dat=daqread(filename,'Channels',c,'Samples',[1 round(ed*sr)]);
235:            dat=daqread(filename,'Channels',c,'Samples',[round(beg*sr)+1 round(ed*sr)]);
263:            dat=daqread(filename,'Channels',c,'Samples',[round(beg*sr)+1 round(ed*sr)]);
295:            dat=daqread(filename,'Channels',c,'Samples',[1 round(ed*sr)]);
297:            dat=daqread(filename,'Channels',c,'Samples',[round(beg*sr)+1 round(ed*sr)]);
358:% --- Executes on selection change in Directory.
400:	fetch = +refs/heads/*:refs/remotes/origin/*
403:	merge = refs/heads/master
405:#### .git/packed-refs
406:# pack-refs with: peeled fully-peeled 
407:4cee90b6f81771afda262f27dbd2ca151b83fcf0 refs/remotes/origin/master

[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; awk '/^##/{p=($0 ~ /dult|6216/)} p' inv.txt | grep -v 'keys \[\]$XX' | sed -E 's/ keys \[\]//; s/dir[0-9]+_//' | cut -c1-260 | head -330
```

```
## am-1/1649_R25_020210_Adult1649_RA.zip
  1649_R25_020210_Adult1649_RA/data734171649.txt 3133463199
  info734171649.mat{'DaqStart': [734171.6489543519], 'Reference': [nan], 'soundchannel': [0], 'DaqStop': [734171.661807176]}
  -- 1649_R25_020210_Adult1649_RA/CluRun1_Tet2
     clustdat.mat {'spikedatmat': [], 'goodclusters': [1, 2]}
     c1 n=62 stimn=256 t 150-464 viol [0] fr [0.05585736]
     c2 n=19 stimn=100 t 165-458 viol [0] fr [0.01711758]
     filestats2.mat tr=[   0 1109] fs=[22050.71664829] ch=[6 5 8 9] len=[24475637] sz=[17567] mthr=[0.018  0.0188 0.0181 0.0171]
     stim stimtimes n=21 range [16.00004535] [821.00117914] biggaps [(48, 149), (149, 471), (471, 774)] mindiff 2.0002721088435322
  -- 1649_R25_020210_Adult1649_RA/CluRun1_Tet3
     clustdat.mat {'spikedatmat': [], 'goodclusters': [1]}
     c1 n=78 stimn=427 t 576-764 viol [0] fr [0.07027216]
     filestats3.mat tr=[   0 1109] fs=[22050.71664829] ch=[10 11 14 13] len=[24475637] sz=[56122] mthr=[0.0191 0.0189 0.0174 0.0182]
     stim stimtimes n=50 range [9.9999093] [1078.14471655] biggaps [(149, 332), (332, 471), (471, 569), (576, 774), (838, 973), (973, 1052)] mindiff 1.9995918367346945
  -- 1649_R25_020210_Adult1649_RA/CluRun1_Tet4
     clustdat.mat {'spikedatmat': [], 'goodclusters': [1, 2]}
     c0 n=34092 stimn=0 t 0-1080 viol [None] fr [None]
     c1 n=99 stimn=362 t 847-1049 viol [0] fr [0.08919159]
     c2 n=6 stimn=71 t 847-1050 viol [0] fr [0.00540555]
     filestats4.mat tr=[   0 1109] fs=[22050.71664829] ch=[16 15 12 12] len=[24475637] sz=[34092] mthr=[0.0188 0.0186 0.0188 0.0188]
[... 311 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; awk '/^##/{p=($0 ~ /dult/ && $0 !~ /1649|5846|6091|6293|6399|6644|6693/)} p' inv.txt | grep -v ' c0 \|info\|clustdat\|goodclusters\.mat\|pED1\|stim pE' | sed -E 's/ keys \[\]//; s/dir[0-9]+_//; s/ mthr.*//' | cut -c1-230
```

```
## am-1/6741_O86_121709_Adult6741_X.zip
  6741_O86_121709_Adult6741_X/data7341246741.txt 2117207267
  -- 6741_O86_121709_Adult6741_X/CluRun1_Tet2
     c1 n=14487 stimn=16235 t 77-701 viol [0.46199335] fr [19.3165215]
     c2 n=5115 stimn=6069 t 77-700 viol [0.03295979] fr [6.82018413]
     c3 n=12390 stimn=14224 t 77-700 viol [0.2038951] fr [16.52044601]
     filestats2.mat tr=[  0 749] fs=[22050.71664829] ch=[6 5 8 9] len=[16537591] sz=[72500]
     stim stimtimes n=48 range [2.57401361] [718.67002268] biggaps [(77, 701)] mindiff 1.9995918367346945
     other ['CluRun1_Tet2x.txt', 'stimOLDtimesOLD.mat']
  -- 6741_O86_121709_Adult6741_X/CluRun1_Tet3
     c1 n=747 stimn=863 t 77-700 viol [0.34802784] fr [0.99602689]
     c2 n=1013 stimn=1201 t 77-699 viol [0.25] fr [1.35070313]
     c3 n=2847 stimn=3310 t 77-700 viol [0.33242672] fr [3.79610249]
     filestats3.mat tr=[  0 749] fs=[22050.71664829] ch=[10 11 14 13] len=[16537591] sz=[47761]
     stim stimtimes n=48 range [2.57401361] [718.67002268] biggaps [(77, 701)] mindiff 1.9995918367346945
     other ['CluRun1_Tet3x.txt']
  -- 6741_O86_121709_Adult6741_X/CluRun1_Tet4
     c1 n=2518 stimn=3106 t 77-700 viol [0] fr [3.35742398]
     c2 n=1338 stimn=1535 t 77-700 viol [0.39113429] fr [1.78404816]
     c3 n=171 stimn=188 t 77-697 viol [0] fr [0.22800616]
[... 278 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; python - <<'E'
import json,re
r=json.load(open('ls.json'))
# csv etc and clusters duplicates across sessions
from collections import defaultdict
d=defaultdict(list)
for k,v in r.items():
    if 'Tool' in k: continue
    for n,s,c,crc,t in v:
        if 'MACOSX' in n or s<2000: continue
        d[(s,crc)].append(n)
for a,b in d.items():
    if len(b)>1 and len({x.split('/')[0] for x in b})>1: print(a,b[:4])
for k,v in r.items():
    if 'dult' not in k: continue
    nn=[n for n,*_ in v if 'MACOSX' not in n]
    for t in range(1,5):
        pass
    print(k[5:9],'noclusterdirs?',sorted({n.split('/')[1] for n in nn if n.count('/')>1}), 'LFP' if any('lfp' in n.lower() for n in nn) else '', [n.split('/')[-1] for n in nn if re.search('qual|ratio|isol|Lr',n,re.I)])
E
```

```
1649 noclusterdirs? ['dir734171649_CluRun1_Tet2', 'dir734171649_CluRun1_Tet3', 'dir734171649_CluRun1_Tet4']  []
5846 noclusterdirs? ['dir7347755846_CluRun1_Tet1', 'dir7347755846_CluRun1_Tet2', 'dir7347755846_CluRun1_Tet3', 'dir7347755846_CluRun1_Tet4']  []
6091 noclusterdirs? ['dir7345216091_CluRun1_Tet1', 'dir7345216091_CluRun1_Tet2', 'dir7345216091_CluRun1_Tet3', 'dir7345216091_CluRun1_Tet4']  []
6293 noclusterdirs? ['dir7344866293_CluRun1_Tet1', 'dir7344866293_CluRun1_Tet2', 'dir7344866293_CluRun1_Tet3', 'dir7344866293_CluRun1_Tet4']  []
6399 noclusterdirs? ['dir7343696399_CluRun1_Tet1', 'dir7343696399_CluRun1_Tet2', 'dir7343696399_CluRun1_Tet3', 'dir7343696399_CluRun1_Tet4']  []
6644 noclusterdirs? ['dir7341536644_CluRun1_Tet3', 'dir7341536644_CluRun1_Tet4']  []
6693 noclusterdirs? ['dir7347686693_CluRun1_Tet2', 'dir7347686693_CluRun1_Tet3', 'dir7347686693_CluRun1_Tet4']  []
6741 noclusterdirs? ['dir7341246741_CluRun1_Tet2', 'dir7341246741_CluRun1_Tet3', 'dir7341246741_CluRun1_Tet4']  []
6803 noclusterdirs? ['dir7348386803_CluRun1_Tet2', 'dir7348386803_CluRun1_Tet3', 'dir7348386803_CluRun1_Tet4']  []
6838 noclusterdirs? ['dir7345216838_CluRun1_Tet1', 'dir7345216838_CluRun1_Tet2', 'dir7345216838_CluRun1_Tet3', 'dir7345216838_CluRun1_Tet4']  []
6871 noclusterdirs? ['dir7341656871_CluRun1_Tet3', 'dir7341656871_CluRun1_Tet4']  []
6997 noclusterdirs? ['dir7347756997_CluRun1_Tet1', 'dir7347756997_CluRun1_Tet2', 'dir7347756997_CluRun1_Tet3', 'dir7347756997_CluRun1_Tet4']  []
7327 noclusterdirs? ['dir7341537327_CluRun1_Tet3', 'dir7341537327_CluRun1_Tet4']  []
7393 noclusterdirs? ['dir7347687393_CluRun2_Tet1', 'dir7347687393_CluRun2_Tet2', 'dir7347687393_CluRun2_Tet3', 'dir7347687393_CluRun2_Tet4']  []
7626 noclusterdirs? ['dir7341657626_CluRun1_Tet1', 'dir7341657626_CluRun1_Tet2', 'dir7341657626_CluRun1_Tet3', 'dir7341657626_CluRun1_Tet4']  []
8588 noclusterdirs? ['dir734488588_CluRun1_Tet1', 'dir734488588_CluRun1_Tet2', 'dir734488588_CluRun1_Tet3', 'dir734488588_CluRun
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > b.py <<'E'
from z import *
import numpy as np
np.set_printoptions(linewidth=180,suppress=True,precision=4)
d='7327_R161_011510_Adult7327_RA/dir7341537327_CluRun1_Tet3/'
for f in ['t7341537327-3.fd','t7341537327-3_energy.fd','t7341537327-3_energyD1.fd','t7341537327-3_wavePC1.fd','t7341537327-3_peak.fd']:
    b=zf(7327).read(d+f); print(f,b[:40]);
    m=loadmat(io.BytesIO(b))
    for k,v in m.items():
        if k[:2]!='__': print('  ',k,v.dtype,v.shape,v.ravel()[:6] if v.dtype!=object else [x.ravel()[:3] for x in v.ravel()[:16]])
print(zf(7327).read(d+'t7341537327-3.fet.1')[:300]); print(zf(7327).read(d+'t7341537327-3.clu.1')[:60])
print(zf(7327).read(d+'t7341537327-3_2.t')[:400])
print(re.findall(rb"UseFeat.*|.*ormaliz.*|gPar.*",zf(7327).read(d+'Run-18Jan2010-15-46-11.log'))[:20])
g=lambda f: loadmat(io.BytesIO(zf(7327).read(d+f)))
st=g('stimtimes.mat')['stimtimes'].ravel(); c=g('cluster2.mat'); w=c['spktimesWithStim'].ravel(); l=g('latency2.mat')
fs=22050
print(st/fs)
for a,b in l['lat'][:60]: 
    i=np.argmin(abs(w/fs-b)); s=w[i]; 
    p=st[st<=s]; print(f'{a:.4f} {b:.4f} spk{i} {s/fs:.4f} rel {(s-p[-1])/fs*1000 if p.size else None}',end=' | ')
print()
for s in st:
    r=(w-s)/fs*1000; print(round(s/fs,2), np.round(r[(r>-3)&(r<20)],2),end=' ; ')
E
$TMPDIR/v/bin/python b.py
cat > raw0.py <<'E'
from z import *
f=zf(7327).open([n for n in names(7327) if '/data' in n][0])
b=f.read(1200000)
print(b[:200]); import numpy as np
nz=re.finditer(rb'[ -~]{6,}',b[:60000]); print([ (m.start(),m[0][:60]) for m in nz][:60])
open('head.bin','wb').write(b)
E
$TMPDIR/v/bin/python raw0.py
```

```
<persisted-output>
Output too large (36.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ba657396-8aa4-4eb1-b895-e79dcb815944/tool-results/ba5xsjg3u.txt

Preview (first 2KB):
t7341537327-3.fd b'MATLAB 5.0 MAT-file, Platform: PCWIN64, '
   FeatureTimestamps int32 (20628, 1) [ 153  535 1618 1785 3539 5327]
   FeatureData float64 (20628, 16) [-0.6165 -1.3826 -0.3337 -0.4521  0.2774 -0.0058]
   FeaturesToUse object (1, 16) [array(['energy'], dtype='<U6'), array(['wavePC1'], dtype='<U7'), array(['energyD1'], dtype='<U8'), array(['peak'], dtype='<U4'), array(['energy'], dtype='<U6'), array(['wavePC1'], dtype='<U7'), array(['energyD1'], dtype='<U8'), array(['peak'], dtype='<U4'), array(['energy'], dtype='<U6'), array(['wavePC1'], dtype='<U7'), array(['energyD1'], dtype='<U8'), array(['peak'], dtype='<U4'), array(['energy'], dtype='<U6'), array(['wavePC1'], dtype='<U7'), array(['energyD1'], dtype='<U8'), array(['peak'], dtype='<U4')]
   ChannelValidity uint8 (1, 4) [1 1 1 1]
   FeatureNames object (16, 1) [array(['Energy: 1'], dtype='<U9'), array(['Energy: 2'], dtype='<U9'), array(['Energy: 3'], dtype='<U9'), array(['Energy: 4'], dtype='<U9'), array(['WavePC1: 1'], dtype='<U10'), array(['WavePC1: 2'], dtype='<U10'), array(['WavePC1: 3'], dtype='<U10'), array(['WavePC1: 4'], dtype='<U10'), array(['EnergyD1: 1'], dtype='<U11'), array(['EnergyD1: 2'], dtype='<U11'), array(['EnergyD1: 3'], dtype='<U11'), array(['EnergyD1: 4'], dtype='<U11'), array(['_Peak: 1'], dtype='<U8'), array(['_Peak: 2'], dtype='<U8'), array(['_Peak: 3'], dtype='<U8'), array(['_Peak: 4'], dtype='<U8')]
   FeaturePar <U5 (1,) ['empty']
   FD_av float64 (1, 16) [307.1599 636.7502 171.737  226.3912   0.0679   0.1528]
   FD_sd float64 (1, 16) [498.385  460.6283 515.1144 500.8426   2.6227   2.6642]
   FeatureIndex uint16 (1, 20628) [1 2 3 4 5 6]
   TT_file_name <U13 (1,) ['t7341537327-3']
t7341537327-3_energy.fd b'MATLAB 5.0 MAT-file, Platform: PCWIN64
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
F=$(ls /home/runner/.claude/projects/*/*/tool-results/ba5xsjg3u.txt); grep -v "^\s*Feature\|TT_file" $F | tail -n +12 | cut -c1-5000 | head -c 15000
```

```
FD_sd float64 (1, 4) [281.2235 284.0384 282.9898 268.1311]
t7341537327-3_wavePC1.fd b'MATLAB 5.0 MAT-file, Platform: PCWIN64, '
   ChannelValidity uint8 (1, 4) [1 1 1 1]
               -0.1425, -0.032 ,  0.0153],
              [-0.1409, -0.3697,  0.0304,  0.0292,  0.1821, -0.3836,  0.0411, -0.2429,  0.084 , -0.1062,  0.0838,  0.0021, -0.0941, -0.0408, -0.1034,  0.0502, -0.69  ,  0.2076, -0.054 ,
                0.1696, -0.0007, -0.0266],
              [-0.1404, -0.3614,  0.0372,  0.0761,  0.2062, -0.257 ,  0.0547,  0.1089, -0.1783,  0.1794, -0.3968,  0.3106, -0.456 ,  0.299 ,  0.0408,  0.0292,  0.3117, -0.0217,  0.0087,
               -0.0567,  0.0198,  0.0116],
              [-0.1463, -0.3463,  0.0022,  0.0942,  0.22  ,  0.0706, -0.0734,  0.4893, -0.1986,  0.3151, -0.1587, -0.0791,  0.5317, -0.2958, -0.0527, -0.0328, -0.0813, -0.0109,  0.0141,
                0.0097, -0.001 , -0.0197],
              [-0.144 , -0.3227, -0.0167,  0.104 ,  0.1409,  0.4683, -0.1293,  0.3752,  0.0369, -0.3625,  0.4093, -0.1508, -0.3085,  0.1967,  0.0931, -0.0123, -0.0276,  0.0162, -0.0018,
                0.0007, -0.001 ,  0.0253],
              [-0.0347, -0.3421,  0.0919,  0.1983, -0.1259,  0.5914, -0.0445, -0.4977,  0.1543,  0.0134, -0.2644,  0.2922,  0.0894, -0.1312, -0.0836,  0.0038, -0.0153, -0.007 ,  0.0082,
               -0.0816,  0.0128, -0.0072],
              [ 0.1612, -0.265 ,  0.2398,  0.1129, -0.3886,  0.037 ,  0.1359, -0.117 , -0.1564,  0.3218,  0.0504, -0.4736, -0.0146,  0.2354,  0.1207,  0.1008,  0.0919,  0.0483, -0.0454,
                0.4453, -0.0504, -0.01  ],
              [ 0.1888, -0.2383,  0.1962, -0.0826, -0.4749, -0.1221,  0.0903,  0.138 , -0.124 ,  0.0339,  0.0891, -0.0461, -0.0939, -0.0463, -0.0582, -0.0814, -0.1969, -0.0781,  0.0667,
               -0.6884,  0.1518,  0.0287],
              [ 0.1621, -0.2444,  0.0025, -0.3584, -0.4136, -0.1126, -0.1079,  0.2588,  0.0829, -0.2927, -0.0136,  0.398 ,  0.0112, -0.2402, -0.0922, -0.0321,  0.1374,  0.055 , -0.026 
[... 106 more lines not kept]
```

**Agent calls Bash**

```bash
F=$(ls /home/runner/.claude/projects/*/*/tool-results/ba5xsjg3u.txt); L=$(grep -n '_peak.fd b' $F | cut -d: -f1); tail -n +$L $F | cut -c1-9000 | head -c 16000; cat $TMPDIR/w/tb.txt | grep -n "artif\|stimtimes" | head
```

```
t7341537327-3_peak.fd b'MATLAB 5.0 MAT-file, Platform: PCWIN64, '
   TT_file_name <U13 (1,) ['t7341537327-3']
   FeaturesToUse object (1, 4) [array(['energy'], dtype='<U6'), array(['wavePC1'], dtype='<U7'), array(['energyD1'], dtype='<U8'), array(['peak'], dtype='<U4')]
   ChannelValidity uint8 (1, 4) [1 1 1 1]
   FeatureData float64 (20628, 4) [-132.4892 -463.0439   21.1899   51.4746 -199.1801 -453.3786]
   FeatureTimestamps int32 (20628, 1) [ 153  535 1618 1785 3539 5327]
   FeaturePar <U5 (1,) ['empty']
   FeatureIndex uint16 (1, 20628) [1 2 3 4 5 6]
   FD_av float64 (1, 4) [  -8.4668 -370.7126  181.2061   83.559 ]
   FD_sd float64 (1, 4) [922.6919 935.7828 904.7021 912.06  ]
   FeatureNames object (4, 1) [array(['_Peak: 1'], dtype='<U8'), array(['_Peak: 2'], dtype='<U8'), array(['_Peak: 3'], dtype='<U8'), array(['_Peak: 4'], dtype='<U8')]
b' 16 \n-0.616545\t-1.382579\t-0.333694\t-0.452147\t0.277367\t-0.005818\t0.477246\t-0.288871\t-0.353847\t-0.303313\t-0.332011\t-0.331365\t0.009031\t0.396047\t-0.200489\t-0.091654\t\n-0.616278\t-1.382425\t-0.333635\t-0.452058\t0.234137\t-0.028147\t0.394378\t-0.095868\t-0.353635\t-0.303044\t-0.332256\t-0.331403\t0.008952\t0.396058\t-0'
b'16\r\n14\r\n14\r\n14\r\n11\r\n12\r\n11\r\n5\r\n12\r\n12\r\n6\r\n11\r\n6\r\n12\r\n5\r\n12\r\n'
b"%%BEGINHEADER\n% Program: matlab\n% MClust version: 3.5A.04, 29 May 2008\n% Date: 18-Jan-2010 16:52:22\n% Directory: E:\\TetrodeAnalysis\\dir7341537327_CluRun1_Tet3\n% T-file\n% Output from MClust'Time of spiking stored in timestamps (tenths of msecs)\n% as unsigned integer\n%%ENDHEADER\n\x00\x00\x819\x00\x01F\xc9\x00\x01\xa95\x00\x05\x10\xbd\x00\x08\x91M\x00\t\x07\xf3\x00\t:\xdc\x00\t\xbe]\x00\t\xbe\xff\x00\n\xcf\x13\x00\x0b]#\x00\x0b]\xe8\x00\r-!\x00\r]\x03\x00\x0e\xa8\x12\x00\x0e\xdc\xb2\x00\x0e\xddJ\x00\x0f\x0e\x95\x00\x0f\x86_\x00\x13]q\x00\x14\xcde\x00\x14\xcd\xd5\x00\x14\xcee\x00\x14\xdf\xa6\x00\x15Wc\x00\x15W\xa8\x00\x15W\xe7\x00\x15XY\x00\x15\x82\xf8\x00\x16\x00\xe1\x00\x16"
[b'gPar = \r', b"U
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > c.py <<'E'
import numpy as np
b=open('head.bin','rb').read()
print(b[5949:6460])
# find data start: test offsets where doubles look sane
def sane(o,n=2048*16):
    a=np.frombuffer(b[o:o+n*8],'<f8'); return np.mean((np.abs(a)<2)&(np.abs(a)>1e-7))
best=[o for o in range(6000,6700) if sane(o,1600)>.98]; print(best)
o=best[0] if best else 0
print(b[o-64:o])
B=2048*16*8
for k in range(3):
    e=o+(k+1)*B+k*48; print(k,b[e:e+48].hex(), np.frombuffer(b[e+48:e+48+32],'<f8'))
E
$TMPDIR/v/bin/python c.py
```

```
b"Channel\x00\x00\x00\x00\x00\x00\x00\x00\x00x.ChannelName='';x.HwChannel=15;x.Index=16;x.InputRange=[-1.000000 1.000000];x.NativeOffset=0.;x.NativeScaling=1.;x.SensorRange=[-10.000000 10.000000];x.Type=['Channel'];x.Units='Volts';x.UnitsRange=[-10.000000 10.000000];\xb0\xfb\x03\x00\x01\x00\x00\x000\x00\x00\x00\x14\x00\x00\x006cS\xeb>\xd4\xd2A\xff`[\xeb>\xd4\xd2A\t\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x07\x00\x00\x00:\xc4\xfcc\xdb\x9em\xbfZ\x9eL\x9e\xbft\xa1\xbf\xbc\xa5|\x9e0\x94\x94?\x05YDU+\x87\x94\xbf\x0cx\xb7g\x18\x03\x8a\xbfZ\x9eL\x9e\xbft\xa1\xbf\x1e.P\xc4\xcf\xc8\xae\xbf\xc7\x7f&+\x00\x96\x89?\x08g\xa5\x9f}o\xa3\xbf{h\xed\x9f\x0cL\x94\xbf\xac7\xa6=\xda\xef\xac\xbf\xe2\x1b+\x87E\xa14?\xf2$\x1d\x0e\x89{\x92\xbfd\xb8~\\;\xe9\\?\x8d\x91\xcb\x05\xbb\xe5\xa3\xbf0pvr\xdcH\x92\xbf\x80r\xaf5l\xe2m\xbf\xdb\xbb^\x92p\x19\xa2\xbf\xe9\x13\xa1\xb8=\x07\x93?\n\x13\x7f\x82ew\x9a\xbfL@|\xe4nV\x84\xbf\xb2N\x0e\x86\x0bg\xa3\xbf`\x87\xeb\xb8\xfd,\xb0\xbfY \x8a\x0c\x85'{?\n\x8a\xaf\xc4\xfc\xcd\xa4\xbf\xd2\x88\xf0r\x1b\x02\x90\xbfH\xe4>\x99\xf4\xb8\xac\xbftwR96k\x86?\\"
[6003, 6011, 6019, 6027, 6035, 6043, 6051, 6059, 6067, 6075, 6083, 6091, 6099, 6107, 6115, 6123, 6131, 6139, 6147, 6155, 6163, 6171, 6179, 6187, 6195, 6203, 6211, 6219, 6227, 6235, 6243, 6251, 6259, 6267, 6275, 6283, 6291, 6299, 6307, 6315, 6323, 6331, 6339, 6347, 6355, 6363, 6371, 6379, 6387, 6395, 6403, 6411, 6419, 6427, 6435, 6443, 6451, 6459, 6467, 6475, 6483, 6491, 6499, 6507, 6515, 6523, 6531, 6539, 6547, 6555, 6563, 6571, 6579, 6587, 6595, 6603, 6611, 6619, 6627, 6635, 6643, 6651, 6659, 6667, 6675, 6683, 6691, 6699]
b"\x00\x00 \x00\x00\x00\x13\x00\x00\x00Channel\x00\x00\x00\x00\x00\x00\x00\x00\x00x.ChannelName='';x.HwChannel=15;x.Inde"
0 6cbff828021e854aa1bfb46cae26ad89983f9d126b6e6ac786bffcbed8b117a05cbf7f89c8bba8859bbfdc20a65748a3 [-2.94632043e+085 -2.65675751e+255  5.59616405e+019  4.63298196e-074]
1 6abf3af0bb7df3afa9bf58cd462a29f3903f9c11dc00098c9fbf26f587cb25b082bf21c2d2d26180a3bf5d918b642a54 [-
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; date -u; python3 - <<'E'
import json,re
L=json.load(open('ls.json'))
S=['1649','6091','6293','6399','6644','6741','6838','6871','7327','7626','8588','9306','6216']
for p in [r'/cluster[1-9]\d*\.mat$',r'(energy|energyD1|wavePC1)\.fd$',r'/twv\.mat$',r'/twvlong\.mat$',r'/data',r'_\d+\.t$']:
    tot={s:[(n,c) for k in L if '/'+s in k for n,_,c,*_ in L[k] if 'MACOSX' not in n and re.search(p,n)] for s in S}
    print(p,{s:(len(v),round(sum(c for _,c in v)/1e6,1)) for s,v in tot.items()})
E
cat > t.py <<'E'
from z import *
import numpy as np,time
from collections import defaultdict
def go(s):
    o=[]
    for n in names(s):
        r=re.search(r'_Tet(\d)/cluster(\d+)\.mat$',n)
        if not r or r[2]=='0' : continue
        q=loadmat(io.BytesIO(zf(s).read(n)),variable_names=['spktimes','spktimesWithStim'])
        d=n.rsplit('/',1)[0]
        T=[x for x in names(s) if x.startswith(d+'/') and re.search(r'-\d_0?%s\.t$'%r[2],x)]
        a=q['spktimesWithStim'].ravel() if 'spktimesWithStim' in q else np.array([]); b=None
        if T:
            raw=zf(s).read(T[0]); raw=raw[raw.index(b'%%ENDHEADER\n')+12:]; b=np.frombuffer(raw,'>u4')
        sp=q['spktimes'].ravel()
        if b is None or not np.array_equal(a,b): o.append((s,r[1],r[2],len(sp),len(a),None if b is None else len(b), None if b is None else np.isin(sp,b).mean(), None if b is None else len(np.intersect1d(a,b))))
    return o
import concurrent.futures as cf
with cf.ProcessPoolExecutor(4) as e:
    for o in e.map(go,['1649','6091','6293','6399','6644','6741','6838','6871','7327','7626','8588','9306','6216']):
        for x in o: print(x)
E
time $TMPDIR/v/bin/python t.py
```

```
Tue Dec 22 21:47:23 UTC 2026
/cluster[1-9]\d*\.mat$ {'1649': (5, 0.2), '6091': (14, 14.0), '6293': (17, 27.6), '6399': (21, 30.8), '6644': (7, 11.3), '6741': (11, 20.8), '6838': (12, 7.1), '6871': (5, 1.4), '7327': (5, 1.5), '7626': (14, 3.7), '8588': (7, 1.2), '9306': (14, 4.9), '6216': (25, 36.3)}
(energy|energyD1|wavePC1)\.fd$ {'1649': (9, 10.4), '6091': (12, 12.2), '6293': (12, 20.7), '6399': (12, 31.2), '6644': (6, 3.6), '6741': (9, 13.4), '6838': (12, 7.7), '6871': (6, 2.8), '7327': (6, 3.2), '7626': (12, 5.7), '8588': (15, 4.1), '9306': (12, 2.8), '6216': (15, 13.1)}
/twv\.mat$ {'1649': (3, 50.2), '6091': (4, 60.4), '6293': (4, 107.2), '6399': (4, 169.1), '6644': (2, 17.6), '6741': (3, 68.5), '6838': (4, 43.9), '6871': (2, 13.2), '7327': (2, 15.0), '7626': (4, 27.9), '8588': (4, 14.5), '9306': (4, 15.3), '6216': (5, 76.6)}
/twvlong\.mat$ {'1649': (3, 143.0), '6091': (4, 165.4), '6293': (4, 302.1), '6399': (4, 473.5), '6644': (2, 49.0), '6741': (3, 191.1), '6838': (4, 125.8), '6871': (2, 37.1), '7327': (2, 42.1), '7626': (4, 78.0), '8588': (4, 41.2), '9306': (4, 43.4), '6216': (5, 199.5)}
/data {'1649': (1, 1384.8), '6091': (1, 1253.2), '6293': (1, 1509.9), '6399': (1, 1284.6), '6644': (1, 780.4), '6741': (1, 908.6), '6838': (1, 867.2), '6871': (1, 1567.3), '7327': (1, 1256.8), '7626': (1, 1333.4), '8588': (1, 1307.3), '9306': (1, 869.1), '6216': (1, 1075.8)}
_\d+\.t$ {'1649': (5, 0.0), '6091': (15, 0.1), '6293': (18, 0.3), '6399': (21, 0.3), '6644': (8, 0.1), '6741': (11, 0.2), '6838': (12, 0.1), '6871': (5, 0.0), '7327': (5, 0.0), '7626': (14, 0.0), '8588': (7, 0.0), '9306': (14, 0.1), '6216': (25, 0.3)}
('7626', '4', '2', 365, 0, 365, np.float64(1.0), 0)
('6216', '1', '1', 7731, 9953, 9760, np.float64(0.9817617384555685), 9760)

real	0m18.399s
user	0m3.020s
sys	0m0.925s
Shell cwd was reset to
```

**Agent calls Bash**

```bash
mkdir -p entries/day-2011; cat > entries/day-2011/hvc.py <<'E'
"""Loading and measures for the zebra finch HVC tetrode data of CRCNS am-1.

Day, Kerrigan, Aoki & Nick (2011), J Neurophysiol 106:3205-3215, doi:10.1152/jn.00468.2011.

Each zip holds one session of one bird: the raw recording (a MATLAB Data Acquisition file named
data*.txt), and one folder per tetrode with the detected events, their features, and the authors'
sorted clusters. The zips are opened in place on the public S3 bucket; nothing is written to disk.

What the files hold (the archive describes them in one line each; the rest was found here):

- `<t-file>_<k>.t`: every spike of cluster k, in samples from the start of the recording, big-endian
  uint32 after an MClust text header. The header says tenths of milliseconds; they are samples.
- `cluster<k>.mat`: `spktimesWithStim`, the same spikes, and `spktimes`, the authors' spontaneous
  subset. In some folders the subset covers another period (see `spontaneous`).
- `*_energy.fd`, `*_energyD1.fd`, `*_wavePC1.fd`: the features of every event on 4 channels.
- `stimtimes.mat`: stimulus times in samples, found by the authors in each tetrode's recording.
- `latency<k>.mat`: `lat`, the authors' latency (ms) and stimulus time (s) for each driven spike.
- `twv.mat`, `twvlong.mat`: 22- and 64-point waveforms of every event, in volts, sign inverted
  (Toolbox/prep4Clust.m: `dat=-dat`, "biggest spikes are usually downward deflecting").

Where the parameters come from:

- `FS`: 22.05 kHz (Methods, Recording and electrical stimulation); filestats gives 22050.717.
- `REFRACTORY_MS`, `L_RATIO_MAX`, `ISOLATION_MIN`, `VIOLATIONS_MAX`: Methods, Spike sorting.
- `POST_STIM_S`: "All spikes that were collected during and 100 ms after stimulation were
  excluded" (Methods, Identification of clustered antidromic single units).
- `VARIABILITY_MAX_US`: 125 us (same section).
- `WINDOW_S`: +/- 5 ms (Methods, Analyses of functional interactions and statistics).
- `EPOCH_GAP_S`: stimuli come at 0.5 Hz (Methods), so a stretch of 60 s without one lies between
  stimulation epochs. The 60 s is a choice made here; `longest_only` gives the variant.
- `LAT_HALF_MS`: antidromic spikes are looked for within +/- 1.6 ms, half the shaded band of
  Fig. 5 (claims file, fig5b-collision), of the unit's main latency.
- `MERGE_S`: stimulus times found on several tetrodes within 5 ms are one stimulus (made here).
"""

from __future__ import annotations

import io
import re
import struct
import urllib.request
import zlib
from concurrent.futures import ThreadPoolExecutor
from functools import lru_cache
from zipfile import ZipFile

import fsspec
import numpy as np
from scipy.io import loadmat
from scipy.stats import chi2

BUCKET = "https://crcnsarchive.s3-us-west-2.amazonaws.com/"
FS = 22050.0
REFRACTORY_MS, L_RATIO_MAX, ISOLATION_MIN, VIOLATIONS_MAX = 1.0, 0.1, 16.0, 1.0
VARIABILITY_MAX_US = 125.0
POST_STIM_S, WINDOW_S, EPOCH_GAP_S, LAT_HALF_MS, MERGE_S = 0.1, 0.005, 60.0, 1.6, 0.005
PAPER_ACCEPTED = "2011-09-03"      # title page of the paper


def seed(claim: str) -> int:
    return zlib.crc32(f"day-2011/{claim}".encode())


def get_text(name: str) -> str:
    return urllib.request.urlopen(BUCKET + "am-1/" + name).read().decode("latin1")


@lru_cache(1)
def zip_keys() -> dict[str, str]:
    """Session number -> key of its zip in the bucket."""
    xml = urllib.request.urlopen(BUCKET + "?list-type=2&prefix=am-1/").read().decode()
    keys = re.findall(r"<Key>(am-1/\d{4}_[^<]*\.zip)</Key>", xml)
    return {k[5:9]: k for k in keys}


@lru_cache(None)
def open_zip(session: str) -> ZipFile:
    return ZipFile(fsspec.open(BUCKET + zip_keys()[session], block_size=2**20).open())


def members(session: str) -> list[str]:
    return [i.filename for i in open_zip(session).infolist()
            if "__MACOSX" not in i.filename and not i.filename.endswith("/")]


def read_mat(session: str, name: str, variables=None) -> dict:
    return loadmat(io.BytesIO(open_zip(session).read(name)), variable_names=variables)


def readme_table() -> list[dict]:
    """The identified units as README.txt lists them."""
    rows = []
    for line in get_text("README.txt").splitlines():
        p = line.split("\t")
        if len(p) >= 8 and re.fullmatch(r"\d{4}", p[0].strip()):
            t, c = re.fullmatch(r"T(\d)C(\d+)", p[4].strip()).groups()
            rows.append(dict(session=p[0].strip(), target=p[1].strip(), bird=p[2].strip(),
                             age=int(p[3]), tet=int(t), clu=int(c), latency=float(p[5]),
                             sd_us=float(p[7])))
    return rows


def _t_file(raw: bytes) -> np.ndarray:
    mark = b"%%ENDHEADER\n"
    return np.frombuffer(raw[raw.index(mark) + len(mark):], ">u4").astype(np.int64)


def load_session(session: str, features: bool = True) -> dict:
    """Every tetrode folder of a session, its clusters, stimuli and (optionally) features."""
    z, names = open_zip(session), members(session)
    dirs = sorted({n.rsplit("/", 1)[0] for n in names if re.search(r"_Tet\d/stimtimes\.mat$", n)})
    info = read_mat(session, next(n for n in names if re.search(r"/info[^/]*\.mat$", n)))
    out = dict(session=session, tets={}, datenum=float(info["DaqStart"].ravel()[0]))
    stims = []
    for d in dirs:
        tet = int(d[-1])
        files = {n.rsplit("/", 1)[1]: n for n in names if n.rsplit("/", 1)[0] == d}
        fst = read_mat(session, files[f"filestats{tet}.mat"])
        t = dict(dir=d, files=files, stim=np.sort(
            read_mat(session, files["stimtimes.mat"], ["stimtimes"])["stimtimes"].ravel()
            .astype(np.int64)), channels=fst["channels"].ravel(),
            timerange=fst["timerange"].ravel().astype(float),
            n_samples=int(fst["triallen"].ravel()[0]), clusters={}, latency={}, authors_spont={},
            extra_t=[])
        stims.append(t["stim"])
        good = read_mat(session, files["clustdat.mat"], ["goodclusters"])["goodclusters"]
        t["good"] = [int(k) for k in good.ravel()]
        for f, n in files.items():
            if m := re.fullmatch(r"t\d+-\d_0?(\d+)\.t", f):
                k = int(m[1])
                if f"cluster{k}.mat" in files:
                    t["clusters"][k] = _t_file(z.read(n))
                    t["authors_spont"][k] = read_mat(session, files[f"cluster{k}.mat"],
                                                     ["spktimes"])["spktimes"].ravel()
                else:
                    t["extra_t"].append(k)
            elif m := re.fullmatch(r"latency(\d+)\.mat", f):
                t["latency"][int(m[1])] = read_mat(session, n)["lat"]
        if features:
            fd, valid = [], None
            for kind in ("energy", "energyD1", "wavePC1"):
                q = read_mat(session, next(n for f, n in files.items()
                                           if f.endswith(f"_{kind}.fd")))
                fd.append(q["FeatureData"])
            # tetrode 4 repeats its third channel (12 12): only distinct channels carry features
            keep = [i for i, c in enumerate(t["channels"]) if c not in t["channels"][:i]]
            t["features"] = np.hstack([x[:, keep] for x in fd])
            t["event_times"] = q["FeatureTimestamps"].ravel().astype(np.int64)
        out["tets"][tet] = t
    s = np.sort(np.concatenate(stims))
    out["stim"] = s[np.r_[True, np.diff(s) > MERGE_S * FS]]
    out["clustered_end"] = max(np.floor(t["timerange"][1] / 60) * 60 for t in out["tets"].values())
    out["duration"] = max(t["n_samples"] for t in out["tets"].values()) / FS
    return out


def load_many(sessions, features=True) -> dict:
    with ThreadPoolExecutor(4) as pool:
        return dict(zip(sessions, pool.map(lambda s: load_session(s, features), sessions)))


def units(sess: dict):
    for tet, t in sess["tets"].items():
        for k in sorted(t["clusters"]):
            yield (tet, k), t["clusters"][k]


# ---- cluster quality --------------------------------------------------------------------------

def quality(features: np.ndarray, member: np.ndarray) -> tuple[float, float]:
    """L-ratio (Schmitzer-Torbert et al. 2005) and isolation distance (Harris et al. 2001).

    Mahalanobis distances of all other events of the tetrode to the cluster. L-ratio is the sum of
    1 - chi2 CDF over the other events, divided by the number of cluster spikes; isolation distance
    is the squared distance of the n-th closest other event, n being the number of cluster spikes
    (not defined when fewer than n other events exist).
    """
    x, n = features[member], int(member.sum())
    if n <= features.shape[1] + 1:
        return np.nan, np.nan
    inv = np.linalg.inv(np.cov(x.T))
    dev = features[~member] - x.mean(0)
    d2 = np.einsum("ij,jk,ik->i", dev, inv, dev)
    iso = np.partition(d2, n - 1)[n - 1] if n <= d2.size else np.nan
    return float(chi2.sf(d2, features.shape[1]).sum() / n), float(iso)


def violations(samples: np.ndarray) -> float:
    """Percent of interspike intervals below 1 ms."""
    isi = np.diff(np.sort(samples)) / FS * 1000
    return 100.0 * float(np.mean(isi < REFRACTORY_MS)) if isi.size else np.nan


def paper_features(waves: np.ndarray, normalise: bool) -> np.ndarray:
    """Energy, energy of the derivative and first principal component, per channel.

    waves: events x channels x 22 points. Energy is the root mean square of the waveform, as in
    MClust. The component is of the waveforms as recorded or divided by their energy.
    """
    out = []
    for kind in ("energy", "energyD1", "pc1"):
        for c in range(waves.shape[1]):
            w = waves[:, c, :]
            e = np.sqrt(np.mean(w**2, axis=1))
            if kind == "energy":
                out.append(e)
            elif kind == "energyD1":
                out.append(np.sqrt(np.mean(np.diff(w, axis=1)**2, axis=1)))
            else:
                v = w / np.where(e == 0, 1, e)[:, None] if normalise else w
                v = v - v.mean(0)
                vec = np.linalg.eigh(v.T @ v)[1][:, -1]
                out.append(v @ vec)
    return np.column_stack(out)


# ---- stimulation ------------------------------------------------------------------------------

def stim_free(sess: dict, longest_only: bool = False) -> list[tuple[float, float]]:
    """Stretches (s) between stimulation epochs, from 100 ms after a stimulus to the next one."""
    s = sess["stim"] / FS
    gaps = [(a + POST_STIM_S, b) for a, b in zip(s[:-1], s[1:]) if b - a > EPOCH_GAP_S]
    if not gaps:      # the closing epoch was not clustered: up to the end of the clustered part
        gaps = [(s[-1] + POST_STIM_S, sess["clustered_end"])]
    return [max(gaps, key=lambda g: g[1] - g[0])] if longest_only else gaps


def within(times_s: np.ndarray, stretches) -> np.ndarray:
    keep = np.zeros(times_s.size, bool)
    for a, b in stretches:
        keep |= (times_s >= a) & (times_s < b)
    return times_s[keep]


def spontaneous(sess: dict, longest_only: bool = False) -> dict:
    """(tetrode, cluster) -> spike times (s) between the stimulation epochs.

    Taken from all the cluster's spikes, not from the authors' `spktimes`, which in some folders
    covers another period of the recording than the rest of the session.
    """
    st = stim_free(sess, longest_only)
    return {u: within(np.sort(x) / FS, st) for u, x in units(sess)}


def collided(spikes: np.ndarray, stim: np.ndarray, before_ms: float) -> np.ndarray:
    """For each stimulus, whether a spike of the unit precedes it by at most before_ms."""
    d = (stim[:, None] - spikes[None, :]) / FS * 1000
    return ((d > 0) & (d <= before_ms)).any(1)


def latencies(spikes: np.ndarray, stim: np.ndarray, centre=None, half=LAT_HALF_MS):
    """Latency (ms) of the spike nearest `centre` within +/- half for each stimulus (NaN if none).

    Without a centre, it is the median of the spikes in the densest 1-ms bin from 1 to 15 ms.
    """
    rel = (spikes[None, :] - stim[:, None]) / FS * 1000
    if centre is None:
        pool = rel[(rel >= 1) & (rel <= 15)]
        if pool.size == 0:
            return np.full(stim.size, np.nan), np.nan
        starts = np.arange(1, 14.51, 0.25)
        a = starts[np.argmax([((pool >= s) & (pool < s + 1)).sum() for s in starts])]
        centre = float(np.median(pool[(pool >= a) & (pool < a + 1)]))
    dist = np.abs(rel - centre)
    i = dist.argmin(1)
    r = np.arange(stim.size)
    return np.where(dist[r, i] <= half, rel[r, i], np.nan), centre


# ---- spike trains -----------------------------------------------------------------------------

def bursts(times_s: np.ndarray, max_isi_ms: float) -> list[np.ndarray]:
    """Runs of at least two spikes with every interval at most max_isi_ms."""
    if times_s.size < 2:
        return []
    cut = np.flatnonzero(np.diff(times_s) * 1000 > max_isi_ms) + 1
    return [b for b in np.split(times_s, cut) if b.size > 1]


def shuffle_isi(times_s: np.ndarray, stretches, rng) -> np.ndarray:
    """Reorder the interspike intervals at random, within each stretch."""
    out = []
    for a, b in stretches:
        x = times_s[(times_s >= a) & (times_s < b)]
        out.append(x if x.size < 3 else x[0] + np.r_[0, np.cumsum(rng.permutation(np.diff(x)))])
    return np.concatenate(out)


def conditional(proj: np.ndarray, other: np.ndarray) -> tuple[float, float]:
    """P(projection neuron within +/- 5 ms | other fired): (a) fraction of the other unit's spikes
    with at least one, (b) projection spikes in the windows per spike of the other unit."""
    if other.size == 0:
        return np.nan, np.nan
    n = (np.searchsorted(proj, other + WINDOW_S, "right")
         - np.searchsorted(proj, other - WINDOW_S, "left"))
    return float(np.mean(n > 0)), float(np.mean(n))


# ---- raw recording ----------------------------------------------------------------------------

def raw_blocks(session: str):
    """Stream the raw recording: yields (first sample, samples x 16 channels, volts).

    The .daq layout was worked out here: a text header, then blocks that start with their size in
    bytes, their type (1) and the size of their header (48), and hold 8-byte floats, 16 channels
    interleaved.
    """
    name = next(n for n in members(session) if re.search(r"/data[^/]*\.txt$", n))
    # a file object of its own, with a larger read-ahead than the one used for the small files
    z = ZipFile(fsspec.open(BUCKET + zip_keys()[session], block_size=2**24).open())
    with z.open(name) as f:
        head = f.read(65536)
        at = re.search(rb"\x01\x00\x00\x00\x30\x00\x00\x00", head[head.rindex(b"UnitsRange"):])
        buf = bytearray(head[head.rindex(b"UnitsRange") + at.start() - 4:])
        first = 0
        while True:
            while len(buf) < 48:
                more = f.read(2**22)
                if not more:
                    return
                buf += more
            size, kind, hsize = struct.unpack("<iii", buf[:12])
            if kind != 1 or hsize != 48:
                return
            while len(buf) < size:
                more = f.read(2**22)
                if not more:
                    return
                buf += more
            x = np.frombuffer(bytes(buf[48:size]), "<f8").reshape(-1, 16)
            del buf[:size]
            yield first, x
            first += x.shape[0]
E
cat > $TMPDIR/w/e1.py <<'E'
import sys,time,pickle,os; sys.path.insert(0,'entries/day-2011')
import hvc, numpy as np
t0=time.time()
S=['1649','6091','6293','6399','6644','6741','6838','6871','7327','7626','8588','9306','6216']
D=hvc.load_many(S); print('load',time.time()-t0)
pickle.dump(D,open(os.environ['TMPDIR']+'/w/D.pkl','wb'))
from datetime import datetime,timedelta
R=hvc.readme_table(); print(len(R))
for s in S:
    d=D[s]; date=datetime.fromordinal(int(d['datenum'])-366)
    tot=0;ok=0; rows=[]
    ident={(r['tet'],r['clu']):r for r in R if r['session']==s}
    for tet,t in d['tets'].items():
        for k,x in t['clusters'].items():
            m=np.isin(t['event_times'],x); L,I=hvc.quality(t['features'],m); v=hvc.violations(x)
            p=(L<.1)and((I>16) )and v<1; tot+=1; ok+=p
            tag='*'+ident[(tet,k)]['target'] if (tet,k) in ident else ''
            rows.append(f"T{tet}C{k}{tag} n{len(x)}/{m.sum()} L{L:.3f} I{I:.0f} v{v:.2f}{'' if p else ' FAIL'}")
    print(s,date.date(),'dur',round(d['duration']),'stretches',[(round(a),round(b)) for a,b in hvc.stim_free(d)],'nstim',d['stim'].size,'good==clusters',all(sorted(t['good'])==sorted(t['clusters']) for t in d['tets'].values()),'extra',{k:t['extra_t'] for k,t in d['tets'].items() if t['extra_t']},'UNITS',tot,'PASS',ok)
    print('   ','; '.join(rows))
E
time $TMPDIR/v/bin/python $TMPDIR/w/e1.py
```

```
load 28.214341163635254
42
1649 2010-02-02 dur 1110 stretches [(149, 332), (332, 471), (471, 569), (576, 774), (838, 973), (973, 1052)] nstim 50 good==clusters True extra {} UNITS 5 PASS 4
    T2C1 n256/256 L0.126 I23 v0.00 FAIL; T2C2 n100/100 L0.066 I40 v0.00; T3C1 n427/427 L0.007 I41 v0.00; T4C1 n362/362 L0.013 I28 v0.00; T4C2*RA n71/71 L0.000 I113 v0.00
6091 2011-01-18 dur 1020 stretches [(49, 913)] nstim 40 good==clusters True extra {1: [1]} UNITS 14 PASS 14
    T1C2 n117/117 L0.002 I63 v0.86; T1C3 n4662/4662 L0.011 I38 v0.00; T2C1 n3628/3628 L0.000 I220 v0.00; T2C2 n1290/1290 L0.011 I56 v0.00; T2C3 n4199/4199 L0.004 I199 v0.07; T2C4 n2341/2341 L0.001 I70 v0.09; T3C1 n2325/2325 L0.000 I338 v0.00; T3C2 n9183/9183 L0.001 I79 v0.00; T3C3*X n85/85 L0.002 I51 v0.00; T3C4 n1635/1635 L0.003 I46 v0.06; T4C1 n72/72 L0.004 I49 v0.00; T4C2 n568/568 L0.000 I117 v0.00; T4C3 n302/302 L0.014 I28 v0.66; T4C4 n46/46 L0.000 I99 v0.00
6293 2010-12-14 dur 1220 stretches [(99, 663), (664, 1073)] nstim 81 good==clusters True extra {2: [2]} UNITS 17 PASS 16
    T1C1 n8871/8871 L0.020 I56 v0.05; T1C2 n1472/1472 L0.001 I100 v0.14; T1C3 n3859/3859 L0.000 I60 v0.05; T1C4 n4062/4062 L0.065 I27 v0.12; T1C5 n94/94 L0.000 I167 v0.00; T2C1*RA n3070/3070 L0.038 I32 v0.16; T2C3 n776/776 L0.039 I30 v0.00; T2C4 n2316/2316 L0.065 I37 v0.00; T2C5 n175/175 L0.082 I27 v0.00; T2C6 n986/986 L0.000 I60 v0.41; T3C1*X n165/165 L0.079 I35 v0.61; T3C2 n32808/32808 L0.000 Inan v0.02 FAIL; T3C3 n39/39 L0.000 I55 v0.00; T3C4 n765/765 L0.030 I29 v0.13; T3C5 n942/942 L0.009 I35 v0.00; T4C1 n355/355 L0.045 I24 v0.00; T4C2 n13549/13549 L0.001 I121 v0.01
6399 2010-08-19 dur 1000 stretches [(146, 775)] nstim 124 good==clusters True extra {} UNITS 21 PASS 20
    T1C1 n7712/7712 L0.033 I35 v0.06; T1C2 n3087/3087 L0.000 I112 v0.10; T1C3 n924/924 L0.000 I65 v0.65; T1C4 n6508/6508 L0.058 I28 v0.22; T2C1 n4076/4076 L0.000 I82 v0.02; T2C2 n1099/1099 L0.020 I30 v0.09; T2C3 n10891/10891 L0.022 I43 v0.06; T2C4 n11427/11427 L0.
[... 22 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/e2.py <<'E'
import sys,time,pickle,os; sys.path.insert(0,'entries/day-2011')
import hvc, numpy as np
from scipy.stats import wilcoxon
D=pickle.load(open(os.environ['TMPDIR']+'/w/D.pkl','rb'))
R=hvc.readme_table(); S=[s for s in D if s!='6216']
if sys.argv[1]=='lat':
    for r in R:
        if r['session'] not in D: continue
        d=D[r['session']]; t=d['tets'][r['tet']]; x=t['clusters'][r['clu']]
        res=[]
        for nm,st in (('tet',t['stim']),('all',d['stim'])):
            col=hvc.collided(x,st,1.75); L,c=hvc.latencies(x,st[~col]); g=L[~np.isnan(L)]
            res.append(f"{nm}: c{c:.2f} n{g.size}/{(~col).sum()} col{col.sum()} {g.mean():.3f} sd{g.std(ddof=1)*1000:.0f}")
        A=t['latency'].get(r['clu']); a=A[:,0]
        # epochs
        mid=d['stim'][0]+ (d['stim'][-1]-d['stim'][0])/2
        print(r['session'],r['target'],r['bird'],f"T{r['tet']}C{r['clu']} doc {r['latency']:.3f}/{r['sd_us']:.0f} file n{a.size} {a.mean():.3f}/{a.std(ddof=1)*1000:.0f} |",' | '.join(res))
if sys.argv[1]=='cp':
    for tgt in ('X','RA'):
        rng=np.random.default_rng(hvc.seed('x')); rows=[]
        for r in R:
            if r['session'] not in S or r['target']!=tgt: continue
            d=D[r['session']]; st=hvc.stim_free(d); sp=hvc.spontaneous(d); p=sp[(r['tet'],r['clu'])]
            for u,o in sp.items():
                if u==(r['tet'],r['clu']): continue
                rec=hvc.conditional(p,o)
                sh=np.array([[hvc.conditional(hvc.shuffle_isi(p,st,rng),o),hvc.conditional(p,hvc.shuffle_isi(o,st,rng))] for _ in range(100)])
                rows.append((r['session'],*rec,*sh[0].ravel(),*sh.mean(0).ravel(),len(p),len(o)))
        A=np.array([x[1:] for x in rows]); print(tgt,'pairs',len(A),'nan',np.isnan(A).any(1).sum())
        A=A[~np.isnan(A).any(1)]
        for j,l in ((0,'a'),(1,'b')):
            for si,sn in ((2,'single'),(6,'mean')):
                for wi,wn in ((0,'proj'),(2,'other')):
                    q=A[:,si+wi+j]; w=wilcoxon(A[:,j],q)
                    print(l,sn,wn,'med rec %.4f sh %.4f Q3 %.3f mean %.4f %.4f p %.2g up %d/%d'%(np.median(A[:,j]),np.median(q),np.quantile(A[:,j],.75),A[:,j].mean(),q.mean(),w.pvalue,(A[:,j]>q).sum(),len(A)))
        for s in sorted({x[0] for x in rows}):
            a=np.array([x[1:] for x in rows if x[0]==s]); print('  ',s,len(a),'nproj',a[0,-2],np.nanmedian(a[:,0]).round(4),np.nanmedian(a[:,6]).round(4))
if sys.argv[1]=='burst':
    for mx in (5,10):
        B=[];I=[];U=[];UI=[]
        for r in R:
            if r['session'] not in S or r['target']!='RA': continue
            d=D[r['session']]; p=hvc.spontaneous(d)[(r['tet'],r['clu'])]
            b=hvc.bursts(p,mx); rate=[(x.size-1)/(x[-1]-x[0]) for x in b]; inst=[1/v for x in b for v in np.diff(x)]
            print(mx,r['session'],r['bird'],'spk',p.size,'bursts',len(b),'>=4:',sum(x.size>=4 for x in b),np.round([np.mean(rate),np.mean(inst)],0) if b else '')
            B+=rate;I+=inst
            if b: U.append(np.mean(rate));UI.append(np.mean(inst))
        for n,v in (('burst pooled',B),('isi pooled',I),('burst units',U),('isi units',UI)): print(mx,n,len(v),round(np.mean(v),1),round(np.std(v,ddof=1),1),'median',round(np.median(v)))
if sys.argv[1]=='q6':
    d=D['7327'];t=d['tets'][3]; w=hvc.read_mat('7327',t['files']['twv.mat']); W=w['wvt']; print(np.array_equal(w['tt'].ravel(),t['event_times']))
    x=t['clusters'][2]; sp=x[np.isin(x,t['authors_spont'][2])]
    pk=hvc.read_mat('7327',[f for n,f in t['files'].items() if n.endswith('_peak.fd')][0])['FeatureData']
    for nm,F in (('deposit',t['features']),('as rec',hvc.paper_features(W,False)),('norm',hvc.paper_features(W,True)),('16 w peak',np.hstack([t['features'],pk])),('energy4',t['features'][:,:4]),('e+pc',t['features'][:,[0,1,2,3,8,9,10,11]]),('e+d',t['features'][:,:8])):
        print(nm,[hvc.quality(F,np.isin(t['event_times'],y)) for y in (x,sp)])
    # noise restricted? events unclustered
    st=hvc.stim_free(d); 
    ev=t['event_times']/22050; k=(ev>st[0][0])&(ev<st[0][1])
    for nm,F in (('dep, stim-free ev',t['features']),): print(nm,hvc.quality(F[k],np.isin(t['event_times'][k],x)))
    P=hvc.paper_features(W,True); print([abs(np.corrcoef(P[:,i],t['features'][:,i])[0,1]).round(4) for i in range(12)])
E
cd  for a in lat cp burst q6; do $TMPDIR/v/bin/python $TMPDIR/w/e2.py $a > $TMPDIR/w/o_$a.txt 2>&1 & done; time wait; cd $TMPDIR/w; tail -n 100 o_*.txt
```

```
real	0m6.664s
user	0m11.323s
sys	0m0.961s
==> o_burst.txt <==
5 1649 R-25 spk 22 bursts 0 >=4: 0 
5 6293 O-236 spk 2537 bursts 78 >=4: 0 [443. 685.]
5 6644 R-161 spk 202 bursts 0 >=4: 0 
5 6871 R-757 spk 377 bursts 45 >=4: 1 [247. 633.]
5 7327 R-161 spk 274 bursts 40 >=4: 4 [812. 667.]
5 7626 R-757 spk 493 bursts 8 >=4: 0 [246. 246.]
5 8588 O-248 spk 7 bursts 0 >=4: 0 
5 burst pooled 171 468.7 1669.8 median 272
5 isi pooled 204 648.4 2626.4 median 272
5 burst units 4 437.1 266.7 median 345
5 isi units 4 557.5 208.9 median 650
10 1649 R-25 spk 22 bursts 0 >=4: 0 
10 6293 O-236 spk 2537 bursts 208 >=4: 10 [238. 326.]
10 6644 R-161 spk 202 bursts 7 >=4: 0 [117. 120.]
10 6871 R-757 spk 377 bursts 92 >=4: 4 [194. 372.]
10 7327 R-161 spk 274 bursts 53 >=4: 8 [619. 454.]
[... 68 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/e3.py <<'E'
import sys,pickle,os; sys.path.insert(0,'entries/day-2011')
import hvc, numpy as np
from scipy.stats import wilcoxon
D=pickle.load(open(os.environ['TMPDIR']+'/w/D.pkl','rb'))
R=hvc.readme_table(); S=[s for s in D if s!='6216']
a=sys.argv[1]
if a=='q8':
    for s in D:
        o=[];n=0
        for tet,t in D[s]['tets'].items():
            m=t['features'].shape[1]//3; F=t['features'][:,np.r_[0:m,2*m:3*m]]
            for k,x in t['clusters'].items():
                L,I=hvc.quality(F,np.isin(t['event_times'],x)); v=hvc.violations(x); n+=1
                if not(L<.1 and I>16 and v<1): o.append((tet,k,round(L,3),round(I,1),round(v,2)))
        print(s,n,'fail8',o)
if a=='bst':
    P={}
    for r in R:
        if r['session'] in S and r['target']=='RA': P[r['session']]=hvc.spontaneous(D[r['session']])[(r['tet'],r['clu'])]
    for s,p in P.items():
        i=np.diff(p)*1000; print(s,'isi<1:',np.round(i[i<1],2),' 1-10:',np.round(np.sort(i[(i>=1)&(i<10)])[:12],2),((i>=1)&(i<10)).sum())
    for mx in (5,10,15,20):
      for mn in (0,1):
        for ms in (2,3,4):
          B=[];I=[];U=[]
          for s,p in P.items():
            q=p[np.r_[True,np.diff(p)*1000>=mn]]
            b=[x for x in hvc.bursts(q,mx) if x.size>=ms]; f=[(x.size-1)/(x[-1]-x[0]) for x in b]; B+=f; I+=[1/v for x in b for v in np.diff(x)]
            if f: U.append(np.mean(f))
          if len(B)>1: print(mx,'minISI',mn,'minspk',ms,'n',len(B),'burst %.0f±%.0f isi %.0f±%.0f unit %.0f±%.0f(%d)'%(np.mean(B),np.std(B,ddof=1),np.mean(I),np.std(I,ddof=1),np.mean(U),np.std(U,ddof=1) if len(U)>1 else 0,len(U)))
if a=='au':
    for tgt in ('X','RA'):
        rows=[]
        for r in R:
            if r['session'] not in S or r['target']!=tgt: continue
            d=D[r['session']]; sp={(te,k):np.sort(v)/22050 for te,t in d['tets'].items() for k,v in t['authors_spont'].items()}
            mine=hvc.spontaneous(d); p=sp[(r['tet'],r['clu'])]
            bad=[(u,len(v),len(mine[u])) for u,v in sp.items() if abs(len(v)-len(mine[u]))>5]
            for u,o in sp.items():
                if u!=(r['tet'],r['clu']): rows.append((r['session'],*hvc.conditional(p,o)))
            a_=np.array([x[1:] for x in rows if x[0]==r['session']]); print(tgt,r['session'],len(a_),'mean',a_.mean(0).round(4),'median',np.median(a_,0).round(4),'differs',bad)
        A=np.array([x[1:] for x in rows]); print(tgt,len(A),'MEAN',A.mean(0),'SD',A.std(0,ddof=1),'MED',np.median(A,0))
if a=='lat2':
    print('\n'.join(str((s,te,t['stim'].size)) for s in ('6741',) for te,t in D[s]['tets'].items()))
    for ages in (1,):
        for r in R:
            if r['session'] not in S: continue
            d=D[r['session']]; t=d['tets'][r['tet']]; x=t['clusters'][r['clu']]
            col=hvc.collided(x,t['stim'],1.75); L,c=hvc.latencies(x,t['stim'][~col]); st=t['stim'][~col]/22050; g=~np.isnan(L)
            mid=np.mean(hvc.stim_free(d,True)[0]); e=st<mid; f=lambda v: f"{v.size}:{v.mean():.3f}/{v.std(ddof=1)*1000:.0f}" if v.size>1 else str(v.size)
            print(r['session'],r['target'],r['bird'],'doc %.3f/%.0f'%(r['latency'],r['sd_us']),'c%.2f'%c,'all',f(L[g]),'begin',f(L[g&e]),'end',f(L[g&~e]),'ncol',col.sum(), 'hasfile',r['clu'] in t['latency'])
E
for a in q8 bst au lat2; do $TMPDIR/v/bin/python $TMPDIR/w/e3.py $a > $TMPDIR/w/p_$a.txt 2>&1 & done; wait; cd $TMPDIR/w; tail -n 100 p_*.txt; cd - >/dev/null
```

```
==> p_au.txt <==
X 6091 13 mean [0.0101 0.012 ] median [0.0014 0.0014] differs []
X 6293 16 mean [0.006  0.0061] median [0.0027 0.0027] differs [((4, 1), 127, 286), ((4, 2), 6594, 11080)]
X 6399 20 mean [0.0011 0.0011] median [0. 0.] differs [((4, 6), 10558, 10503)]
X 6741 10 mean [0.1761 0.2004] median [0.1677 0.185 ] differs []
X 6838 11 mean [0.0343 0.0358] median [0.0159 0.0171] differs []
X 9306 13 mean [0.0082 0.0083] median [0.0096 0.0096] differs [((2, 1), 57, 622), ((2, 2), 40, 436), ((2, 3), 60, 594), ((3, 1), 1244, 1215), ((3, 3), 1084, 1065), ((4, 1), 235, 1990), ((4, 2), 66, 578)]
X 83 MEAN [0.03006247 0.0335107 ] SD [0.07029843 0.08110034] MED [0.00352113 0.00352113]
RA 1649 4 mean [0.0025 0.0025] median [0. 0.] differs [((2, 1), 62, 192), ((2, 2), 19, 74), ((3, 1), 78, 338), ((4, 1), 99, 288), ((4, 2), 6, 22)]
RA 6293 16 mean [0.0667 0.0708] median [0.0551 0.0551] differs [((4, 1), 127, 286), ((4, 2), 6594, 11080)]
RA 6644 6 mean [0.0231 0.0235] median [0.014 0.014] differs [((3, 1), 10586, 10404), ((3, 2), 472, 461), ((3, 3), 2962, 2886), ((4, 1), 265, 202), ((4, 2), 7567, 6447), ((4, 3), 3135, 2659)]
RA 6871 4 mean [0.0153 0.0173] median [0.0089 0.0118] differs []
RA 7327 4 mean [0.0471 0.0579] median [0.0412 0.0432] differs []
RA 7626 13 mean [0.0088 0.0088] median [0.0103 0.0103] differs [((1, 1), 290, 327), ((1, 2), 120, 150), ((1, 3), 138, 155), ((1, 4), 1373, 1606), ((2, 1), 1563, 1799), ((2, 2), 1180, 1401), ((2, 3), 581, 675), ((3, 1), 455, 493), ((3, 2), 561, 603), ((4, 1), 23, 205), ((4, 2), 365, 303), ((4, 3), 64, 827), ((4, 4), 69, 1044), ((4, 5), 98, 1096)]
RA 8588 6 mean [0.0041 0.0041] median [0.0007 0.0007] differs []
RA 53 MEAN [0.03027478 0.03252622] SD [0.03742024 0.04150269] MED [0.01643836 0.01643836]

==> p_bst.txt <==
1649 isi<1: []  1-10: [] 0
6293 isi<1: [1.   0.91 1.   0.05]  1-10: [1.13 1.13 1.22 1.22 1.27 1.32 1.32 1.45 1.5  1.5  1.5  1.54] 245
[... 62 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/r1.py <<'E'
import sys,time; sys.path.insert(0,'entries/day-2011')
import hvc, numpy as np, pickle, os
D=pickle.load(open(os.environ['TMPDIR']+'/w/D.pkl','rb'))
s=sys.argv[1]; lim=float(sys.argv[2]); d=D[s]; t0=time.time(); X=[];n=0
for first,x in hvc.raw_blocks(s):
    X.append(x.astype('f4')); n=first+len(x)
    if n>lim*22050: break
X=np.concatenate(X); print(s,n/22050,'s in',time.time()-t0,X.shape)
print('sd per ch',X[:200000].std(0).round(4))
st=d['stim'][d['stim']<n-200]
for q in st[:6]:
    w=X[q-30:q+30,9:14]; k=np.abs(w-np.median(w,0)).max(1); print(q, 'art idx rel(ms) >0.1:',np.round((np.flatnonzero(k>0.3*k.max())-30)/22.05,2)[:12],'max',k.max())
tet=int(sys.argv[3]); t=d['tets'][tet]; w=hvc.read_mat(s,t['files']['twv.mat']); ch=t['channels']-1
from scipy.signal import firwin
b=firwin(251,[300,10000],fs=22050,pass_zero=False)
i=[j for j in range(len(w['tt'])) if 2000<w['tt'].ravel()[j]<n-2000][:200:20]
for j in i[:8]:
    q=int(w['tt'].ravel()[j]); best=[]
    for off in range(-12,6):
        seg=-X[q+off-125:q+off+22+125][:, ch]; f=np.array([np.convolve(seg[:,c],b,'valid')[:22] for c in range(4)]); best.append((np.corrcoef(f.ravel(),w['wvt'][j].ravel())[0,1],off))
    print(q,max(best))
E
(timeout 100 $TMPDIR/v/bin/python $TMPDIR/w/r1.py 7327 90 3 & timeout 100 $TMPDIR/v/bin/python $TMPDIR/w/r1.py 6871 60 4; wait)
```

```
6871 0.061587301587301586 s in 2.6424927711486816 (1358, 16)
sd per ch [0.0008 0.0082 0.0079 0.0071 0.0069 0.0071 0.0081 0.0073 0.0068 0.0072
 0.0063 0.0069 0.0066 0.0074 0.007  0.0067]
7327 0.09247165532879818 s in 2.5684049129486084 (2039, 16)
sd per ch [0.0008 0.0066 0.0065 0.0063 0.0066 0.0066 0.0062 0.0064 0.006  0.0069
 0.0061 0.007  0.0065 0.0064 0.0063 0.0063]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/e4.py <<'E'
import sys,pickle,os; sys.path.insert(0,'entries/day-2011')
import hvc, numpy as np
np.set_printoptions(linewidth=200,suppress=True)
D=pickle.load(open(os.environ['TMPDIR']+'/w/D.pkl','rb'))
for s,te,k in (('6741',4,4),('8588',4,1),('7327',3,2)):
    t=D[s]['tets'][te]; x=t['clusters'][k]; r=(x[None]-t['stim'][:,None])/22.05
    print(s,'per stim',[np.round(v[(v>-3)&(v<12)],2).tolist() for v in r])
    if k in t['latency']: print('authors',np.sort(t['latency'][k][:,0]).round(2))
t=D['7327']['tets'][3]
E
$TMPDIR/v/bin/python $TMPDIR/w/e4.py
cat > $TMPDIR/w/r2.py <<'E'
import sys; sys.path.insert(0,'entries/day-2011')
import hvc,struct,numpy as np
z=hvc.open_zip('7327'); n=next(n for n in hvc.members('7327') if '/data' in n)
b=z.open(n).read(1500000)
p=b.rindex(b'x.ChannelName',0,20000); p=b.index(b'\x01\x00\x00\x00\x30\x00\x00\x00',p)-4
for i in range(8):
    h=struct.unpack('<iiii',b[p:p+16]); print(p,h,b[p+16:p+48].hex(), (h[0]-48)/128); p+=h[0]
    if h[0]<=0 or p>len(b)-60: break
E
$TMPDIR/v/bin/python $TMPDIR/w/r2.py
```

```
6741 per stim [[3.4], [3.36], [4.17], [4.08, 8.75], [4.13], [4.26], [4.22], [4.17], [4.22], [4.13], [4.22], [4.17], [4.22], [4.26], [4.22], [4.17], [4.26], [3.49], [3.45], [3.49], [], [4.13], [2.68], [], [4.17], [], [4.31], [4.26], [], [4.17], [4.22], [4.17], [4.17], [4.17], [4.17], [4.26], [-1.22, 3.95], [4.22], [4.13], [4.13], [4.13], [4.17], [4.17], [3.99], [4.17], [4.22], [4.13], [4.17]]
8588 per stim [[3.54], [3.54], [3.36], [3.36], [3.63], [3.49], [3.67], [3.72], [3.58], [3.54], [3.49], [3.54], [3.49], [3.49], [3.49], [3.58], [3.63], [3.4], [3.45], [3.58], [3.54], [3.54], [3.54], [3.49], [3.49], [3.54], [3.63], [3.45], [3.4], [3.49], [3.4], [3.54], [3.49], [3.49], [3.54], [3.54], [2.86], [2.86], [2.9], [2.9]]
authors [3.36 3.36 3.4  3.4  3.4  3.45 3.45 3.49 3.49 3.49 3.49 3.49 3.49 3.49 3.49 3.49 3.49 3.54 3.54 3.54 3.54 3.54 3.54 3.54 3.54 3.54 3.54 3.54 3.58 3.58 3.58 3.63 3.63 3.63 3.67 3.72]
7327 per stim [[-1.68], [-1.63], [-1.59, 5.76], [-1.59], [-1.59], [-1.63], [-1.63], [-1.59, 6.3], [-1.63], [-1.63], [-1.45], [-1.63], [-1.59], [-1.59], [-1.59], [-2.27], [-1.63], [-1.63], [7.89], [7.98], [7.94], [], [8.03], [8.03], [7.98], [8.07], [8.12], [7.98], [8.03], [8.03], [8.03], [7.98], [8.03], [8.3], [8.12], [8.03], [8.16], [7.98], [7.94], [7.94], [8.03], [], [7.98], [8.03], [8.39], [8.03], [8.21], [8.03], [8.07], [8.16], [8.34], [8.21], [8.25], [8.34], [8.34], [8.16], [8.21], [], [8.07], [8.03], [7.98], [8.12], [8.03], [8.03], [8.16], [8.07], [8.21], [8.12], [8.16], [-1.59], [8.07], [-1.63], [-1.63], [-1.59], [-1.59, 6.17], [-1.59], [-1.63, 5.44], [-1.63], [-1.59], [-1.59], [-1.63], [-1.59], [-1.63], [-2.27]]
authors [5.44 5.76 6.17 6.3  7.89 7.94 7.94 7.94 7.98 7.98 7.98 7.98 7.98 7.98 7.98 8.03 8.03 8.03 8.03 8.03 8.03 8.03 8.03 8.03 8.03 8.03 8.03 8.03 8.03 8.07 8.07 8.07 8.07 8.07 8.12 8.12 8.12 8.12 8.16
 8.16 8.16 8.16 8.16 8.21 8.21 8.21 8.21 8.25 8.3  8.34 8.34 8.34 8.39]
6187 (261040, 1, 48, 20) 366353eb3ed4d241ff605beb3ed4d24109000000000000000000000
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
p='entries/day-2011/hvc.py'; s=open(p).read()
s=s.replace('''            if kind != 1 or hsize != 48:
                return
''','').replace('''            x = np.frombuffer(bytes(buf[48:size]), "<f8").reshape(-1, 16)
            del buf[:size]
            yield first, x
            first += x.shape[0]''','''            block = bytes(buf[hsize:size])
            del buf[:size]
            if kind == 1:
                x = np.frombuffer(block, "<f8").reshape(-1, 16)
                yield first, x
                first += x.shape[0]
            elif not 0 < hsize <= size < 2**22:
                raise ValueError(f"unexpected block in {name} after sample {first}")''')
s=s.replace('''bytes, their type (1) and the size of their header (48), and hold 8-byte floats, 16 channels
    interleaved.''','''bytes, their type and the size of their header. Blocks of type 1 hold 8-byte floats, 16 channels
    interleaved, in the order of the samples; the few others are event records and are skipped.''')
open(p,'w').write(s)
E
cat > $TMPDIR/w/e5.py <<'E'
import sys,pickle,os; sys.path.insert(0,'entries/day-2011')
import hvc, numpy as np
D=pickle.load(open(os.environ['TMPDIR']+'/w/D.pkl','rb'))
for s in ('6741','6091'):
    for n in hvc.members(s):
        if 'stimOLD' in n:
            q=hvc.read_mat(s,n); print(n)
            for k,v in q.items():
                if k[:2]!='__':
                    v=v.ravel(); print(k,v.shape,v[:4]); 
                    st=D[s]['tets'][4]['stim']; print((np.sort(v)[:len(st)]-st[:len(v)])[:50]/22.05 if len(v)==len(st) else (len(v),len(st)))
E
$TMPDIR/v/bin/python $TMPDIR/w/e5.py
(timeout 100 $TMPDIR/v/bin/python $TMPDIR/w/r1.py 7327 90 3 & timeout 100 $TMPDIR/v/bin/python $TMPDIR/w/r1.py 6871 60 4 & timeout 100 $TMPDIR/v/bin/python $TMPDIR/w/r1.py 6741 20 4 ; wait)
```

```
6741_O86_121709_Adult6741_X/dir7341246741_CluRun1_Tet2/stimOLDtimesOLD.mat
stimtimes (49,) [ 56757 100863 144969 189075]
(49, 48)
6091_O408_011811_6091Adult_X/dir7345216091_CluRun1_Tet1/stimOLDtimesOLD.mat
stimtimes (40,) [240745 284851 328957 373063]
[0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0.
 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0.]
6741 20.061632653061224 s in 3.5913197994232178 (442359, 16)
sd per ch [0.0008 0.0022 0.0023 0.0022 0.0195 0.0198 0.0023 0.0198 0.019  0.02
 0.0192 0.0187 0.0191 0.0192 0.0188 0.0191]
56757 art idx rel(ms) >0.1: [-0.82 -0.77 -0.73 -0.68 -0.63 -0.59 -0.54 -0.5  -0.45 -0.41 -0.36 -0.32] max 1.1062295
100863 art idx rel(ms) >0.1: [-0.86 -0.82 -0.77 -0.73 -0.68 -0.63 -0.59 -0.54 -0.5  -0.45 -0.41 -0.36] max 1.1073895
144954 art idx rel(ms) >0.1: [-0.18 -0.14 -0.09 -0.05  0.    0.05  0.09  0.14  0.18  0.23  0.27  0.32] max 1.09919
189060 art idx rel(ms) >0.1: [-0.18 -0.14 -0.09 -0.05  0.    0.05  0.09  0.14  0.18  0.23  0.27  0.32] max 1.0925853
233165 art idx rel(ms) >0.1: [-0.14 -0.09 -0.05  0.    0.05  0.09  0.14  0.18  0.23  0.27  0.32  0.36] max 1.1025567
277271 art idx rel(ms) >0.1: [-0.14 -0.09 -0.05  0.    0.05  0.09  0.14  0.18  0.23  0.27  0.32  0.36] max 1.1068095
2228 (np.float64(0.2660738918795178), -5)
16046 (np.float64(0.5241508179345415), 3)
20271 (np.float64(0.35208201763828967), -2)
24010 (np.float64(0.29121424067543406), -4)
[... 38 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/r3.py <<'E'
import sys,time; sys.path.insert(0,'entries/day-2011')
import hvc, numpy as np, pickle, os
from scipy.signal import firwin,fftconvolve
D=pickle.load(open(os.environ['TMPDIR']+'/w/D.pkl','rb'))
s,tet=sys.argv[1],int(sys.argv[2]); X=[]
for f,x in hvc.raw_blocks(s):
    X.append(x.copy())
    if f>45*22050: break
X=np.concatenate(X); t=D[s]['tets'][tet]; w=hvc.read_mat(s,t['files']['twv.mat']); tt=w['tt'].ravel(); W=w['wvt']
print(s,'wave example ch means/std',W[:5].mean(2).round(4).tolist(), 'raw mean',X[:100000].mean(0).round(4))
b=firwin(251,[300,10000],fs=22050,pass_zero=False)
big=[j for j in np.argsort(-np.ptp(W[:,0],axis=1)) if 5000<tt[j]<len(X)-5000 and np.abs(tt[j]-D[s]['stim']).min()>4000][:6]
for nm,Y in (('raw',X),('filt',np.column_stack([np.convolve(X[:,c],b,'same') for c in range(16)]))):
    for j in big[:4]:
        res=[]
        for wc in range(4):
            v=W[j,wc]-W[j,wc].mean(); v/=np.linalg.norm(v)
            for c in range(16):
                seg=Y[tt[j]-1500:tt[j]+1500,c]; S=np.lib.stride_tricks.sliding_window_view(seg,22); S=S-S.mean(1,keepdims=True); r=S@v/np.linalg.norm(S,axis=1); i=np.abs(r).argmax(); res.append((abs(r[i]).round(3),r[i].round(3),wc,c,i-1500))
        res.sort(reverse=True); print(nm,tt[j],[tuple(map(float,q[1:])) for q in res[:5]])
np.save(os.environ['TMPDIR']+f'/w/X{s}.npy',X)
E
(timeout 200 $TMPDIR/v/bin/python $TMPDIR/w/r3.py 7327 3 & timeout 200 $TMPDIR/v/bin/python $TMPDIR/w/r3.py 6871 4 & wait)
```

```
/tmp/claude-1001/w/r3.py:17: RuntimeWarning: invalid value encountered in divide
  v=W[j,wc]-W[j,wc].mean(); v/=np.linalg.norm(v)
6871 wave example ch means/std [[-0.0116, -0.0413, 0.0053, 0.0], [-0.0114, -0.0409, 0.0061, 0.0], [-0.0161, -0.0448, 0.0034, 0.0], [-0.0109, -0.0405, 0.0088, 0.0], [-0.0129, -0.0417, 0.0017, 0.0]] raw mean [-0.0011 -0.0359  0.0183 -0.0177 -0.0076 -0.0353 -0.0569  0.0123 -0.0294
 -0.0218 -0.0587  0.0032 -0.0146 -0.0056 -0.0427 -0.0137]
raw 840728 [(1.0, 2.0, 12.0, -9.0), (1.0, 2.0, 11.0, -9.0), (1.0, 2.0, 9.0, -9.0), (1.0, 1.0, 14.0, -9.0), (1.0, 0.0, 15.0, -9.0)]
raw 223245 [(1.0, 2.0, 11.0, -9.0), (1.0, 2.0, 9.0, -9.0), (1.0, 1.0, 14.0, -9.0), (1.0, 0.0, 15.0, -9.0), (0.999, 2.0, 13.0, -9.0)]
raw 796622 [(1.0, 2.0, 13.0, -9.0), (1.0, 2.0, 12.0, -9.0), (1.0, 2.0, 11.0, -9.0), (1.0, 2.0, 9.0, -9.0), (1.0, 2.0, 8.0, -9.0)]
raw 620198 [(1.0, 2.0, 15.0, -9.0), (1.0, 2.0, 13.0, -9.0), (1.0, 2.0, 12.0, -9.0), (1.0, 2.0, 11.0, -9.0), (1.0, 2.0, 9.0, -9.0)]
filt 840728 [(0.999, 2.0, 13.0, -9.0), (0.999, 2.0, 5.0, -9.0), (0.999, 2.0, 4.0, -9.0), (0.998, 2.0, 3.0, -9.0), (0.998, 2.0, 2.0, -9.0)]
filt 223245 [(0.998, 0.0, 15.0, -9.0), (0.997, 2.0, 11.0, -9.0), (0.996, 2.0, 12.0, -9.0), (0.996, 2.0, 10.0, -9.0), (0.996, 2.0, 9.0, -9.0)]
filt 796622 [(0.999, 2.0, 13.0, -9.0), (0.999, 2.0, 12.0, -9.0), (0.999, 2.0, 11.0, -9.0), (0.999, 2.0, 9.0, -9.0), (0.999, 2.0, 8.0, -9.0)]
filt 620198 [(0.999, 2.0, 15.0, -9.0), (0.999, 2.0, 13.0, -9.0), (0.999, 2.0, 11.0, -9.0), (0.999, 2.0, 9.0, -9.0), (0.999, 2.0, 7.0, -9.0)]
7327 wave example ch means/std [[-0.0242, -0.0586, -0.0075, -0.0152], [-0.0308, -0.0616, -0.0098, -0.0183], [-0.0238, -0.0584, -0.003, -0.0108], [-0.0253, -0.0611, -0.0089, -0.0181], [-0.0253, -0.0588, -0.0052, -0.0134]] raw mean [-0.0029 -0.0373  0.0168 -0.0194 -0.01   -0.0382 -0.0579  0.0108 -0.0314
 -0.0245 -0.0596  0.0017 -0.0158 -0.0069 -0.0438 -0.015 ]
raw 83657 [(1.0, 3.0, 12.0, -9.0), (1.0, 2.0, 13.0, -9.0), (1.0, 1.0, 10.0, -9.0), (
[... 7 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
p='entries/day-2011/hvc.py'; s=open(p).read()
i=s.index('# ---- raw recording')
s=s[:i]+'''# ---- raw recording ----------------------------------------------------------------------------

def _inflate(session: str, name: str):
    """Decompress one member of the zip as it arrives, from a single range request."""
    info = open_zip(session).getinfo(name)
    url = BUCKET + zip_keys()[session]

    def get(a, b):
        req = urllib.request.Request(url, headers={"Range": f"bytes={a}-{b}"})
        return urllib.request.urlopen(req, timeout=120)

    local = get(info.header_offset, info.header_offset + 29).read()
    n_name, n_extra = struct.unpack("<HH", local[26:30])
    pos = info.header_offset + 30 + n_name + n_extra
    end = pos + info.compress_size
    if info.compress_type != 8:
        raise ValueError(f"{name} is not deflated")
    out, tries = zlib.decompressobj(-15), 0
    while pos < end:                      # reopened where it stopped if the connection drops
        try:
            with get(pos, end - 1) as r:
                while chunk := r.read(2**21):
                    pos += len(chunk)
                    yield out.decompress(chunk)
        except OSError:
            tries += 1
            if tries > 5:
                raise
    yield out.flush()


def raw_blocks(session: str):
    """Stream the raw recording: yields (first sample, samples x 16 channels, volts).

    The .daq layout was worked out here: a text header, then blocks that start with their size in
    bytes, their type and the size of their header. Blocks of type 1 hold 8-byte floats, 16 channels
    interleaved, in the order of the samples; the few others are event records and are skipped.
    """
    name = next(n for n in members(session) if re.search(r"/data[^/]*\\.txt$", n))
    buf, first, started = bytearray(), 0, False
    for chunk in _inflate(session, name):
        buf += chunk
        if not started:
            if len(buf) < 65536:
                continue
            head = bytes(buf[:65536])
            last = head.rindex(b"UnitsRange")
            at = re.search(rb"\\x01\\x00\\x00\\x00\\x30\\x00\\x00\\x00", head[last:])
            del buf[:last + at.start() - 4]
            started = True
        p = 0
        while len(buf) - p >= 12:
            size, kind, hsize = struct.unpack_from("<iii", buf, p)
            if not 0 < hsize <= size < 2**24:
                if first:                 # what follows the last block is not data
                    return
                raise ValueError(f"unexpected block in {name}")
            if len(buf) - p < size:
                break
            if kind == 1:
                x = np.frombuffer(bytes(buf[p + hsize:p + size]), "<f8").reshape(-1, 16)
                yield first, x
                first += x.shape[0]
            p += size
        del buf[:p]


def raw_segments(session: str, windows, channels=None) -> tuple[list[np.ndarray], int]:
    """The raw samples of each (start, stop) window, in one pass, and the samples read."""
    channels = list(range(16)) if channels is None else list(channels)
    out = [np.full((b - a, len(channels)), np.nan) for a, b in windows]
    starts = np.array([a for a, _ in windows])
    stops = np.array([b for _, b in windows])
    n = 0
    for first, x in raw_blocks(session):
        n = first + x.shape[0]
        for i in np.flatnonzero((starts < n) & (stops > first)):
            a, b = max(starts[i], first), min(stops[i], n)
            out[i][a - starts[i]:b - starts[i]] = x[a - first:b - first][:, channels]
    return out, n


def onset(segment: np.ndarray, centre: int, level: float = 0.3, reach_ms: float = 1.5) -> float:
    """First sample of the stimulus artefact near `centre`, relative to it: where the median over
    channels first departs from its value before the stimulus by `level` of its largest excursion
    (a choice made here). The artefact is common to all channels, a spike is not."""
    r = int(reach_ms / 1000 * FS)
    y = np.median(segment - np.median(segment[:centre - r], axis=0), axis=1)[centre - r:centre + r]
    return float(np.flatnonzero(np.abs(y) > level * np.abs(y).max())[0] - r)
'''
s=s.replace('''  `twv.mat`, `twvlong.mat`: 22- and 64-point waveforms of every event, in volts, sign inverted
  (Toolbox/prep4Clust.m: `dat=-dat`, "biggest spikes are usually downward deflecting").''','''  `twv.mat`, `twvlong.mat`: 22- and 64-point waveforms of every event, cut from the raw trace as
  recorded (volts after the amplifier, not filtered, not inverted), the 22-point one starting 9
  samples before the event time.''')
open(p,'w').write(s)
E
cat > $TMPDIR/w/r4.py <<'E'
import sys,time; sys.path.insert(0,'entries/day-2011')
import hvc, numpy as np, pickle, os
D=pickle.load(open(os.environ['TMPDIR']+'/w/D.pkl','rb')); s=sys.argv[1]; d=D[s]; t0=time.time()
P=int(.02*22050); win=[(int(q)-P,int(q)+P) for q in d['stim']]
seg,n=hvc.raw_segments(s,win); on=np.array([hvc.onset(x,P) for x in seg])
pickle.dump((on,seg),open(os.environ['TMPDIR']+f'/w/on{s}.pkl','wb'))
print(s,round(time.time()-t0,1),'s','samples',n,'expected',max(t['n_samples'] for t in d['tets'].values()),'onset-stim ms',dict(zip(*np.unique((on/22.05).round(2),return_counts=True))),flush=True)
E
time timeout 280 $TMPDIR/v/bin/python $TMPDIR/w/r4.py 6741
```

**Agent calls Bash**

```bash
time (echo 6644 1649 6091 6293 6399 6838 6871 7327 7626 8588 9306 6216 | tr ' ' '\n' | xargs -P 4 -I{} timeout 280 $TMPDIR/v/bin/python $TMPDIR/w/r4.py {}); date -u
```

```
6741 50.1 s samples 16537591 expected 16537591 onset-stim ms {np.float64(-0.82): np.int64(7), np.float64(-0.18): np.int64(19), np.float64(-0.14): np.int64(19), np.float64(-0.09): np.int64(2), np.float64(0.0): np.int64(1)}

real	0m51.216s
user	0m7.634s
sys	0m1.323s
```

```
6644 19.9 s samples 13672440 expected 13672440 onset-stim ms {np.float64(-1.5): np.int64(4), np.float64(-1.36): np.int64(1), np.float64(-1.27): np.int64(1), np.float64(-1.22): np.int64(1), np.float64(-1.09): np.int64(1), np.float64(-0.86): np.int64(14), np.float64(-0.82): np.int64(27), np.float64(-0.77): np.int64(6), np.float64(-0.23): np.int64(1), np.float64(-0.09): np.int64(1)}
6091 31.1 s samples 22491127 expected 22491127 onset-stim ms {np.float64(-0.18): np.int64(20), np.float64(-0.14): np.int64(20)}
1649 34.6 s samples 24475637 expected 24475637 onset-stim ms {np.float64(-0.18): np.int64(15), np.float64(-0.14): np.int64(12), np.float64(-0.09): np.int64(23)}
6293 37.5 s samples 26900401 expected 26900401 onset-stim ms {np.float64(-0.45): np.int64(1), np.float64(-0.18): np.int64(25), np.float64(-0.14): np.int64(44), np.float64(-0.09): np.int64(10), np.float64(-0.05): np.int64(1)}
6399 32.0 s samples 22050807 expected 22050807 onset-stim ms {np.float64(-0.18): np.int64(8), np.float64(-0.14): np.int64(93), np.float64(-0.09): np.int64(22), np.float64(-0.05): np.int64(1)}
6838 22.2 s samples 15433719 expected 15433719 onset-stim ms {np.float64(-0.18): np.int64(2), np.float64(-0.14): np.int64(19), np.float64(-0.09): np.int64(19)}
7327 31.0 s samples 22269943 expected 22269943 onset-stim ms {np.float64(-0.82): np.int64(2), np.float64(-0.18): np.int64(29), np.float64(-0.14): np.int64(49), np.float64(-0.09): np.int64(3), np.float64(-0.05): np.int64(1)}
6871 37.3 s samples 27344206 expected 27344206 onset-stim ms {np.float64(-0.18): np.int64(2), np.float64(-0.14): np.int64(17), np.float64(-0.09): np.int64(6)}
7626 32.9 s samples 23371767 expected 23371767 onset-stim ms {np.float64(-0.14): np.int64(22), np.float64(-0.09): np.int64(14)}
8588 32.8 s samples 23594929 expected 23594929 onset-stim ms {np.float64(-0.91): np.int64(1), np.float64(-0.86): np.int64(3), np.float64(-0.18): np.int64(12), np.float64(-0.14): np.int64(18), np.float64(-0.09): np.int64(4), np.float64(-0.05
[... 7 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/e6.py <<'E'
import sys,pickle,os; sys.path.insert(0,'entries/day-2011')
import hvc, numpy as np
np.set_printoptions(linewidth=180,suppress=True)
T=os.environ['TMPDIR']+'/w/'
D=pickle.load(open(T+'D.pkl','rb')); R=hvc.readme_table()
a=sys.argv[1]
def ons(s): 
    on,_=pickle.load(open(T+f'on{s}.pkl','rb')); return on
if a=='lat':
  out={}
  for r in R:
    s=r['session']
    if s not in D: continue
    d=D[s]; t=d['tets'][r['tet']]; x=t['clusters'][r['clu']]; on=ons(s)
    i=np.array([np.abs(d['stim']-q).argmin() for q in t['stim']]); o=d['stim'][i]+on[i]
    line=[]
    for nm,ref in (('dep',t['stim'].astype(float)),('onset',o)):
        col=hvc.collided(x,ref,2.0); L,c=hvc.latencies(x,ref[~col])
        for hw in (1.6,'3sd'):
            if hw=='3sd':
                g=L[~np.isnan(L)]; core=g[np.abs(g-c)<.5]; h=3*core.std(ddof=1); LL=np.where(np.abs(L-core.mean())<=h,L,np.nan)
            else: LL=L
            g=LL[~np.isnan(LL)]; line.append(f"{nm}{hw}: n{g.size}/{(~col).sum()} {g.mean():.3f}/{g.std(ddof=1)*1000:.0f}"); out[(s,r['target'],r['tet'],nm,hw)]=(g.mean(),g.std(ddof=1)*1000)
    before=[(ref[j]-x[(x<ref[j])].max(initial=-1e9))/22.05 for j in range(len(ref))]; before=[round(b,2) for b in before if b<2.5]
    print(s,r['target'],r['bird'],f"T{r['tet']}C{r['clu']} {r['latency']:.2f}/{r['sd_us']:.0f} |",' | '.join(line),'pre(onset)',before)
  for tg in('X','RA'):
    for nm in ('dep','onset'):
      for hw in (1.6,'3sd'):
        v=np.array([q for k,q in out.items() if k[0]!='6216' and k[1]==tg and k[3]==nm and k[4]==hw]); print(tg,nm,hw,len(v),'lat %.2f-%.2f mean %.2f sd %.2f'%(v[:,0].min(),v[:,0].max(),v[:,0].mean(),v[:,0].std(ddof=1)),'var %.1f sd %.1f'%(v[:,1].mean(),v[:,1].std(ddof=1)))
if a=='pop':
  for r in R:
    s=r['session']
    if s not in D: continue
    d=D[s]; st=hvc.stim_free(d); sp=hvc.spontaneous(d); u=(r['tet'],r['clu']); p=sp[u]
    def count(p):
        # windows of 100ms containing p spike w >=3 tetrodes active (incl. own)
        k=0
        for q in p:
            ok=False
            for a0 in np.arange(q-.1,q+.001,.01):
                te={v[0] for v,o in sp.items() if v!=u and np.searchsorted(o,a0+.1)>np.searchsorted(o,a0)}
                if len(te)>=3: ok=True;break
            k+=ok
        return k
    pp=p[:400]; rng=np.random.default_rng(0); print(s,r['target'],r['bird'],'ntet',len(d['tets']),'spikes',p.size,'tested',pp.size,'in pop',count(pp),'shuf',count(hvc.shuffle_isi(p,st,rng)[:400]))
if a=='f7':
  d=D['6216']; sp=hvc.spontaneous(d); U=[(2,5),(2,6),(3,4)]; n=0
  best=[]
  for q in sp[(2,6)]:
     for a0 in np.arange(q-1.2,q+.01,.1):
        c=[((sp[u]>=a0)&(sp[u]<a0+1.2)).sum() for u in U]
        if min(c)>0: best.append((sum(1 for o in sp.values() if ((o>=a0)&(o<a0+1.2)).any()),round(float(a0),2),c))
  print(len(best),sorted(best,reverse=True)[:5])
if a=='w3':
  for s in ('6399','6293'):
    sp=hvc.spontaneous(D[s]); st=hvc.stim_free(D[s]); r=[x for x in R if x['session']==s and x['target']==('X' if s=='6399' else 'RA')][0]; u=(r['tet'],r['clu'])
    c=[]
    for q in sp[u]:
        for a0 in np.arange(q-3,q+.01,.5): c.append(sum(1 for o in sp.values() if np.searchsorted(o,a0+3)>np.searchsorted(o,a0)))
    print(s,len(sp),'active units in 3s windows w/ proj',np.unique(c,return_counts=True))
if a=='bs':
  P=[hvc.spontaneous(D[r['session']])[(r['tet'],r['clu'])] for r in R if r['session'] in D and r['session']!='6216' and r['target']=='RA']
  for mx in (5,6,7,8,9,10):
    for mn in (0,1):
      B=[];I=[]
      for p in P:
        q=p[np.r_[True,np.diff(p)*1000>=mn]]
        for x in hvc.bursts(q,mx): B.append((x.size-1)/(x[-1]-x[0])); I+=list(1/np.diff(x))
      print(mx,mn,len(B),'%.0f±%.0f  %.0f±%.0f'%(np.mean(B),np.std(B,ddof=1),np.mean(I),np.std(I,ddof=1)))
E
for a in lat pop f7 w3 bs; do $TMPDIR/v/bin/python $TMPDIR/w/e6.py $a > $TMPDIR/w/s_$a.txt 2>&1 & done; wait; tail -n 60 $TMPDIR/w/s_*.txt
```

```
==> /tmp/claude-1001/w/s_bs.txt <==
5 0 171 469±1670  648±2626
5 1 167 326±154  318±145
6 0 236 384±1427  502±2186
6 1 232 280±147  275±135
7 0 287 340±1296  435±1968
7 1 283 254±142  251±130
8 0 328 312±1214  400±1851
8 1 324 237±138  237±128
9 0 356 291±1166  372±1758
9 1 353 223±132  225±127
10 0 385 273±1121  350±1687
10 1 383 213±131  215±126

==> /tmp/claude-1001/w/s_f7.txt <==
56 [(17, 589.97, [np.int64(1), np.int64(1), np.int64(1)]), (17, 589.87, [np.int64(1), np.int64(1), np.int64(1)]), (17, 589.77, [np.int64(1), np.int64(1), np.int64(1)]), (17, 589.67, [np.int64(1), np.int64(1), np.int64(1)]), (17, 589.57, [np.int64(1), np.int64(1), np.int64(1)])]

==> /tmp/claude-1001/w/s_lat.txt <==
1649 RA R-25 T4C2 4.11/82 | dep1.6: n35/40 4.108/83 | dep3sd: n35/40 4.108/83 | onset1.6: n35/40 4.228/100 | onset3sd: n34/40 4.219/85 pre(onset) [np.float64(2.18), np.float64(2.13), np.float64(2.13), np.float64(2.13)]
6091 X O-408 T3C3 3.38/37 | dep1.6: n15/40 3.380/38 | dep3sd: n15/40 3.380/38 | onset1.6: n15/40 3.562/38 | onset3sd: n15/40 3.562/38 pre(onset) []
[... 44 more lines not kept]
```

**Agent**

Latencies now line up: from the raw-trace onset, every identified unit's variability is close to the README's value. Next, prototypes for Fig. 4 (burst capture) and Fig. 6C/D (waveforms).

**Agent calls Bash**

```bash
cat > $TMPDIR/w/f6.py <<'E'
import sys,pickle,os; sys.path.insert(0,'entries/day-2011')
import hvc, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
T=os.environ['TMPDIR']+'/w/'; D=pickle.load(open(T+'D.pkl','rb')); d=D['7327']; t=d['tets'][3]; x=t['clusters'][2]
q=hvc.read_mat('7327',t['files']['twvlong.mat']); W=q['swvt'][np.isin(t['event_times'],x)]; print(W.shape, np.array_equal(q['tt'].ravel(),t['event_times']))
rel=(x[:,None]-t['stim'][None])/22.05
drv=((rel>6.49)&(rel<9.69)).any(1); col=((rel<0)&(rel>-1.75)).any(1); sp=np.isin(x,t['authors_spont'][2]); print(drv.sum(),col.sum(),sp.sum(),((rel>1)&(rel<15)).any(1).sum())
fig,ax=plt.subplots(2,4,figsize=(18,8)); 
for c in range(4):
    for g,co in ((sp,'k'),(col,'b'),(drv,'m')):
        m=W[g][:,c]-np.median(W[g][:,c,:12],axis=1,keepdims=True); ax[0,c].plot(np.arange(64)/22.05,np.median(m,0)*1000,co); 
        if co!='b': ax[1,c].plot(np.arange(64)/22.05,m[:25].T*1000,co,lw=.3)
plt.savefig(T+'f6.png',dpi=60)
for c in range(4): print(c,[np.round((np.median(W[g][:,c],0)-np.median(W[g][:,c,:12]))*1000,0)[10:40].astype(int).tolist() for g in (sp,drv)])
E
$TMPDIR/v/bin/python $TMPDIR/w/f6.py
cat > $TMPDIR/w/f4.py <<'E'
import sys,pickle,os; sys.path.insert(0,'entries/day-2011')
import hvc, numpy as np
from scipy.signal import firwin
T=os.environ['TMPDIR']+'/w/'; D=pickle.load(open(T+'D.pkl','rb')); d=D['6871']; t=d['tets'][4]; p=hvc.spontaneous(d)[(4,4)]
bs=[b for b in hvc.bursts(p,10) if b.size>=4]; print([ (np.round(b[0],3),b.size,np.round(np.diff(b)*1000,2)) for b in bs])
ch=[15,14,11]; mid=int(d['duration']/2)*22050; H=1102
win=[(mid-60*22050,mid+60*22050)]+[(int(b[0]*22050)-H,int(b[-1]*22050)+H) for b in bs]
seg,n=hvc.raw_segments('6871',win,ch); pickle.dump((bs,win,seg),open(T+'f4.pkl','wb'))
E
$TMPDIR/v/bin/python $TMPDIR/w/f4.py
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/pg.py <<'E'
import fitz,sys
d=fitz.open('paper/10.1152-jn.00468.2011.pdf')
for p in (3,5): d[p].get_pixmap(dpi=110).save(f"{sys.argv[1]}/p{p+1}.png")
E
uv pip install -q --python $TMPDIR/v/bin/python pymupdf; $TMPDIR/v/bin/python $TMPDIR/w/pg.py $TMPDIR/w; ls $TMPDIR/w/*.png
```

```
(504, 4, 64) True
49 30 274 53
0 [[0, 2, 3, -21, -92, -98, -65, -25, 12, 40, 55, 57, 58, 54, 51, 47, 42, 36, 30, 23, 17, 11, 5, -1, -4, -7, -10, -13, -15, -15], [1, 3, -6, -40, -110, -129, -91, -48, -7, 27, 47, 59, 63, 64, 61, 59, 55, 51, 47, 42, 34, 30, 24, 20, 15, 10, 6, 4, 2, 1]]
1 [[1, 1, 8, 4, -42, -69, -56, -32, -7, 14, 27, 34, 36, 36, 33, 32, 28, 25, 21, 17, 14, 9, 6, 1, -1, -3, -5, -7, -8, -9], [-4, 6, 8, -2, -46, -86, -74, -50, -23, 2, 19, 31, 36, 40, 40, 38, 38, 35, 30, 29, 26, 21, 16, 14, 10, 8, 7, 4, 4, 2]]
2 [[-1, -3, -23, -51, -78, -63, -30, -1, 25, 43, 53, 53, 52, 48, 44, 39, 34, 28, 23, 17, 12, 6, 2, -2, -6, -9, -11, -13, -13, -14], [-14, -28, -51, -70, -91, -78, -48, -10, 18, 42, 51, 57, 57, 54, 54, 49, 47, 47, 47, 43, 39, 33, 26, 22, 20, 17, 12, 11, 10, 9]]
3 [[0, 0, -2, -14, -43, -50, -37, -18, 1, 17, 27, 31, 31, 31, 29, 27, 24, 21, 17, 14, 11, 6, 3, 0, -2, -3, -5, -6, -7, -8], [-9, -7, -11, -22, -47, -60, -47, -28, -6, 12, 22, 28, 31, 32, 32, 30, 28, 26, 25, 23, 20, 16, 15, 12, 12, 10, 9, 6, 5, 8]]
[(np.float64(365.964), 4, array([6.3 , 5.53, 6.39])), (np.float64(554.649), 4, array([3.85, 4.04, 4.9 ])), (np.float64(750.721), 4, array([5.03, 4.08, 6.94])), (np.float64(892.495), 4, array([4.35, 4.44, 8.3 ]))]
```

Result: not kept, because it reads the paper's text.

**Agent**

The burst at 554.6 s has intervals of 3.85, 4.04 and 4.90 ms, which fits the four spikes of Fig. 4 (3.9 to 4.9 ms).

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/f6.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/p6.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/f4b.py <<'E'
import sys,pickle,os; sys.path.insert(0,'entries/day-2011')
import hvc, numpy as np
from scipy.signal import firwin
T=os.environ['TMPDIR']+'/w/'; D=pickle.load(open(T+'D.pkl','rb')); d=D['6871']; t=d['tets'][4]; bs,win,seg=pickle.load(open(T+'f4.pkl','rb'))
b=firwin(251,[300,10000],fs=22050,pass_zero=False); filt=lambda y: np.column_stack([np.convolve(y[:,c],b,'same') for c in range(y.shape[1])])
F=filt(seg[0]); med=np.median(F,0); sd=F.std(0); print('sd',sd,'mthr',read:=hvc.read_mat('6871',t['files']['filestats4.mat'])['mthr'])
x=t['clusters'][4]; W=hvc.read_mat('6871',t['files']['twv.mat'])['wvt'][np.isin(t['event_times'],x)][:,:3]; W=W-W.mean(2,keepdims=True); tm=np.median(W,0); print('template mV',(tm*1000).round(0).astype(int))
r=np.array([np.corrcoef(w.ravel(),tm.ravel())[0,1] for w in W]); amp=np.array([(w*tm).sum()/(tm**2).sum() for w in W]); print('unit r pct',np.percentile(r,[1,5,50]),'amp',np.percentile(amp,[1,5,50,95,99]))
allt=t['event_times']; lab={int(k):c for c,v in t['clusters'].items() for k in v}
for bb,(a,e),y in zip(bs,win[1:],seg[1:]):
    f=filt(y)-med; ev=[]
    for sg in (1,-1):
        for c in range(3):
            o=sg*f[:,c]>4*sd[c]; k=np.flatnonzero(o[1:]&~o[:-1]); ev+=[(int(i)+int(np.argmax(sg*f[i:i+12,c])),sg) for i in k]
    lo,hi=int(bb[0]*22050)-a-66,int(bb[-1]*22050)-a+66
    times=sorted({i for i,_ in ev if lo<=i<=hi}); g=[]
    for i in times:
        if g and i-g[-1][-1]<11: g[-1].append(i)
        else: g.append([i])
    print('burst',bb[0].round(3),'sorted rel',np.round((bb*22050-a-lo-66)/22.05,2))
    for q in g:
        # best template match around
        best=max(((np.corrcoef((z:=(y[s-9:s+13]-y[s-9:s+13].mean(0)).T).ravel(),tm.ravel())[0,1],(z*tm).sum()/(tm**2).sum(),s) for s in range(q[0]-12,q[-1]+13)))
        near=[(int(v)-a,lab.get(int(v),'-')) for v in allt[np.abs(allt-a-best[2])<=14]]
        print('   ',round((q[0]-lo-66)/22.05,2),'ms r%.2f amp%.2f'%best[:2],'event',near,'bestpos',best[2])
E
$TMPDIR/v/bin/python $TMPDIR/w/f4b.py
```

```
sd [0.00608581 0.00629413 0.00600939] mthr [[0.01698086 0.01735138 0.01678083 0.01675877]]
template mV [[  -2   -1   -2    0    6    2  -20  -29  -27  -20  -11   -3    4    9
    11   13   14   13   13   12   11   10]
 [  -8   -8   -8   -3   16  -11 -103 -108  -77  -40   -5   20   34   39
    42   42   40   37   34   30   26   21]
 [  -2   -2   -2   -1    6   -3  -33  -40  -35  -24  -11    0    8   13
    17   18   19   19   18   16   14   13]]
unit r pct [0.48489001 0.7270315  0.95815706] amp [0.50587588 0.64907324 0.98810194 1.33916119 1.43190891]
burst 365.964 sorted rel [ 0.    6.3  11.84 18.23]
    -0.14 ms r0.96 amp0.91 event [(1102, 4)] bestpos 1102
    6.21 ms r0.99 amp0.91 event [(1241, 4)] bestpos 1241
    7.57 ms r0.51 amp0.11 event [] bestpos 1270
    11.75 ms r0.95 amp0.79 event [(1363, 4)] bestpos 1363
    18.14 ms r0.97 amp0.89 event [(1504, 4)] bestpos 1504
    19.46 ms r0.35 amp0.07 event [] bestpos 1534
burst 554.649 sorted rel [ 0.    3.85  7.89 12.79]
    -0.14 ms r0.95 amp0.94 event [(1102, 4)] bestpos 1102
    3.76 ms r0.96 amp0.93 event [(1187, 4)] bestpos 1187
    7.76 ms r0.93 amp0.76 event [(1276, 4)] bestpos 1276
    12.7 ms r0.92 amp0.79 event [(1384, 4)] bestpos 1385
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/f6b.py <<'E'
import sys,pickle,os; sys.path.insert(0,'entries/day-2011')
import hvc, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, fitz
T=os.environ['TMPDIR']+'/w/'; D=pickle.load(open(T+'D.pkl','rb')); d=D['7327']; t=d['tets'][3]; x=t['clusters'][2]
W=hvc.read_mat('7327',t['files']['twvlong.mat'])['swvt'][np.isin(t['event_times'],x)]
rel=(x[:,None]-t['stim'][None])/22.05
drv=((rel>6.49)&(rel<9.69)).any(1); sp=np.isin(x,t['authors_spont'][2]);col=((rel<0)&(rel>-1.75)).any(1)
fig,ax=plt.subplots(1,4,figsize=(18,5))
rng=np.random.default_rng(0)
for c in range(4):
    for g,co in ((sp,'k'),(col,'b'),(drv,'m')):
        m=W[g][:,c]*1000; m=m-np.median(m[:,:6],1,keepdims=True); md=np.median(m,0); ax[c].plot(range(2,30),md[2:30],co+'.-')
        b=np.array([np.median(m[rng.integers(0,len(m),len(m))],0) for _ in range(300)]); ax[c].fill_between(range(2,30),*np.quantile(b[:,2:30],[.025,.975],axis=0),color=co,alpha=.2)
        print(c,co,np.round(md[2:20],1))
    ax[c].set_ylim(-45,25)
plt.tight_layout();plt.savefig(T+'f6b.png',dpi=60)
p=fitz.open('paper/10.1152-jn.00468.2011.pdf')[5]; r=p.rect; p.get_pixmap(dpi=400,clip=fitz.Rect(r.width*.25,r.height*.35,r.width*.62,r.height*.48)).save(T+'p6z.png')
E
$TMPDIR/v/bin/python $TMPDIR/w/f6b.py 2>/dev/null
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/f6b.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/p6z.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
sed -n 1,60p entries/fouke-2025/reproduce_fouke_2025.ipynb | head -80; python - <<'E'
import json
n=json.load(open('entries/fouke-2025/reproduce_fouke_2025.ipynb'))
print(n['metadata'],n['nbformat'],n['nbformat_minor'])
for c in n['cells'][:6]: print(c['cell_type'],c.get('metadata'),''.join(c['source'])[:900]); print('--')
print(''.join(n['cells'][-1]['source'])[:2500])
E
sed -n '/^findings/,$p' attempts/fouke-2025-01.yaml | head -60; grep -n "handover\|def \|tag" tools/entry.py | head -60; ls schemas; ls questions | wc -l
```

```
{
 "cells": [
  {
   "cell_type": "markdown",
   "id": "55a2264c",
   "metadata": {},
   "source": [
    "# Reproducing Fouke et al. (2025) from dandiset 001453\n",
    "\n",
    "**Paper.** Fouke KE, He Z, Loring MD, Naumann EA (2025). Neural circuits underlying divergent\n",
    "visuomotor strategies of zebrafish and *Danionella cerebrum*. *Current Biology*.\n",
    "[doi:10.1016/j.cub.2025.04.027](https://doi.org/10.1016/j.cub.2025.04.027). This attempt used the\n",
    "full text of the accepted author manuscript in PubMed Central (PMC12218792); the version of record\n",
    "is not open access.\n",
    "\n",
    "**Dandiset.** [DANDI:001453](https://dandiarchive.org/dandiset/001453/0.250518.1950), version\n",
    "0.250518.1950. The paper cites no DANDI version (its data statement points to a GitLab repository\n",
    "that holds code only). This is the only published version. The draft holds the same 37 files\n",
    "(same blobs and sizes); it differs only in metadata added later (authors, keywords, and a\n",
    "`relatedResource` link to the paper), none of which the analysis uses.\n",
[... 288 more lines not kept]
```

**Agent**

Fig. 6C reproduces in detail, including the small dip before the peak in the driven spikes only. I'll check the validator's rules before writing the notebook.

**Agent calls Bash**

```bash
sed -n 225,475p tools/entry.py; sed -n 475,506p tools/entry.py; sed -n 689,732p tools/entry.py; python - <<'E'
import json
s=json.load(open('schemas/attempt.schema.json')); d=s.get('$defs',s.get('definitions',{}))
print(s['required'],list(s['properties'])); print(json.dumps(s['properties']['outcomes'])[:3500]); print(json.dumps(s['properties']['findings'])[:3500])
print(json.dumps(s['properties']['provenance'])[:1500])
E
grep -n -B2 -A12 "crcns" attempts/asari-2009-01.yaml 2>/dev/null | head -5; grep -ln "crcns:" entries/*/entry.yaml | head -3
```

```
<persisted-output>
Output too large (30.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ba657396-8aa4-4eb1-b895-e79dcb815944/tool-results/b03op012n.txt

Preview (first 2KB):
    versions = {d: v for d, _, v in used}
    if entry.get("type") in ("orientation", "reproduction"):
        if not dandisets:
            report.error(rel / "entry.yaml", "an orientation or reproduction entry must relate to a dataset")
        for d, v in versions.items():
            if not v:
                report.error(rel / "entry.yaml", f"pin the version of dataset {d}, as {archives[d]}:{d}/<version>")
    helper_code = "\n".join((entry_dir / h).read_text() for h in helpers if (entry_dir / h).is_file())

    for name in [n for n in listed if n in present]:
        path = entry_dir / name
        nb = nbformat.read(path, as_version=4)
        if any(c.cell_type == "code" and (c.get("outputs") or c.get("execution_count")) for c in nb.cells):
            report.error(rel / name, "commit notebooks without outputs (clear them before committing)")
        if not any("sanity" in c.metadata.get("tags", []) for c in nb.cells if c.cell_type == "code"):
            report.error(rel / name, "no code cell tagged `sanity` (the data check; see docs/protocol.md)")
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
F=$(ls /home/runner/.claude/projects/*/*/tool-results/b03op012n.txt); sed -n 28,215p $F | cut -c1-240; tail -c 9500 $F
```

```
_derivation_checks(report, rel / name, (entry_dir / name).read_text())

    # Claims and attempts that go with this entry.
    claims_by_target, labels_used, kinds_by_target, claims_checked = {}, {}, {}, {}
    for path in claims_paths():
        data = validate(report, path, "claims") or {}
        ids = {c["id"] for c in data.get("claims", [])}
        claims_by_target[claims_target(data)] = ids
        claims_checked[claims_target(data)] = max((str(c.get("date") or "") for c in data.get("checks") or []),
                                                  default="")
        kinds_by_target[claims_target(data)] = {
            c["id"]: c.get("data", "dataset") for c in data.get("claims", [])}
        labels_used[claims_target(data)] = any(
            c.get("data") == "with_labels" for c in data.get("claims", []))
        for c in data.get("claims", []):
            for other in c.get("depends_on", []):
                if other not in ids:
                    report.error(path.relative_to(ROOT), f"claim {c['id']!r} depends on {other!r}, which is not in the file")
    mine = [p for p in sorted((ROOT / "attempts").glob("*.yaml"))
            if isinstance(load(Report(), p), dict) and load(Report(), p).get("entry") == entry["name"]]
[... 204 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/al.py <<'E'
import sys; sys.path.insert(0,'entries/day-2011')
import hvc, numpy as np, re
from datetime import datetime
T=hvc.readme_table(); K=hvc.zip_keys(); sess=sorted(K)
import time; t0=time.time(); A=hvc.load_many(sess,False); print(time.time()-t0)
for s in sess:
    d=A[s]; date=datetime.fromordinal(int(d['datenum'])-366).strftime('%m%d%y'); z=re.search(r'_(\d{6})_',K[s])[1]
    if z!=date: print('date',s,'zip',z,'file',date,K[s])
    own=[(te,k,len(v),round(float(v.min()/22050)),round(float(v.max()/22050)),len(hvc.spontaneous(d)[(te,k)])) for te,t in d['tets'].items() for k,v in t['authors_spont'].items() if len(v)]
    bad=[]
    st=hvc.stim_free(d); 
    for te,k,n,a,b,m in own:
        if n<0.7*m: bad.append((te,k,n,m,a,b))
    if bad: print('spk',s,[(round(a),round(b)) for a,b in st],bad)
for r in T:
    t=A[r['session']]['tets'].get(r['tet'])
    l=None if t is None else t['latency'].get(r['clu'])
    ok= t is not None and r['clu'] in t['clusters']
    if l is None or not ok: print('noLat',r,ok, t and list(t['latency'])); continue
    m,sd=l[:,0].mean(),l[:,0].std(ddof=1)*1000
    if abs(m-r['latency'])>.02 or abs(sd-r['sd_us'])>3: print('diff',r['session'],r['tet'],r['clu'],r['latency'],r['sd_us'],round(m,3),round(sd,1),len(l))
E
$TMPDIR/v/bin/python $TMPDIR/w/al.py
```

```
54.30546498298645
spk 1649 [(149, 332), (332, 471), (471, 569), (576, 774), (838, 973), (973, 1052)] [(2, 1, 62, 192, 150, 464), (2, 2, 19, 74, 165, 458), (3, 1, 78, 338, 576, 764), (4, 1, 99, 288, 847, 1049), (4, 2, 6, 22, 847, 1050)]
spk 5846 [(341, 450), (450, 566), (566, 633), (641, 1308)] [(1, 1, 59, 85, 659, 1269), (1, 2, 373, 546, 641, 1306), (2, 1, 6697, 9835, 641, 1308), (2, 3, 208, 365, 643, 1302), (2, 4, 974, 1440, 641, 1308), (3, 1, 1875, 2680, 641, 1307), (3, 2, 3512, 5521, 641, 1308), (3, 3, 770, 1106, 641, 1308), (4, 3, 292, 432, 644, 1301), (4, 5, 511, 731, 641, 1310), (4, 6, 535, 771, 641, 1310)]
spk 6035 [(149, 781)] [(3, 1, 191, 532, 419, 628), (3, 2, 330, 1070, 417, 627), (3, 3, 948, 2864, 416, 628), (3, 4, 1097, 3227, 416, 628), (3, 5, 955, 2748, 416, 628), (3, 6, 1522, 4461, 416, 628)]
spk 6077 [(187, 260), (349, 517), (517, 654), (654, 716), (716, 778)] [(4, 1, 56, 148, 349, 516), (4, 2, 36, 124, 351, 510), (4, 3, 90, 270, 349, 516), (4, 4, 2964, 8711, 349, 517), (4, 5, 7071, 21365, 349, 517)]
date 6293 zip 122010 file 121410 am-1/6293_O236_122010_Adult6293pair.zip
spk 6293 [(99, 663), (664, 1073)] [(4, 1, 127, 286, 99, 659), (4, 2, 6594, 11080, 99, 663)]
spk 7626 [(55, 118), (238, 952), (954, 1015)] [(4, 1, 23, 205, 57, 114), (4, 3, 64, 827, 48, 115), (4, 4, 69, 1044, 48, 117), (4, 5, 98, 1096, 47, 117)]
spk 8926 [(489, 579), (616, 755), (755, 858)] [(1, 1, 97, 139, 617, 858), (1, 2, 33, 51, 667, 854), (3, 1, 83, 152, 580, 749), (3, 2, 145, 296, 582, 754), (3, 3, 136, 241, 580, 753)]
spk 9306 [(63, 240)] [(2, 1, 57, 622, 9, 24), (2, 2, 40, 436, 9, 24), (2, 3, 60, 594, 9, 24), (4, 1, 235, 1990, 9, 24), (4, 2, 66, 578, 9, 24)]
diff 5846 3 4 5.34 140.2 5.371 451.9 147
noLat {'session': '6077', 'target': 'X', 'bird': 'O-379', 'age': 54, 'tet': 4, 'clu': 1, 'latency': 3.74, 'sd_us': 91.0} True []
diff 6722 3 3 3.104 69.0 3.137 245.4 55
noLat {'session': '6741', 'target': 'X', 'bird': 'O-086', 'age': 308, 'tet': 4, 'clu': 4, 'latency': 3.67, 'sd_us
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
p='entries/day-2011/hvc.py'; s=open(p).read()
s=s.replace('''def load_many(sessions, features=True) -> dict:
    with ThreadPoolExecutor(4) as pool:
        return dict(zip(sessions, pool.map(lambda s: load_session(s, features), sessions)))
''','''def load_many(sessions, with_features=()) -> dict:
    with ThreadPoolExecutor(8) as pool:
        return dict(zip(sessions, pool.map(lambda s: load_session(s, s in with_features), sessions)))
''')
s=s.replace('''# ---- spike trains''','''def listed(lat: np.ndarray, authors: np.ndarray) -> np.ndarray:
    """Keep the latencies that are in the authors' own list (`latency<k>.mat`), to one sample."""
    a = authors[:, 0]
    return np.array([v if not np.isnan(v) and np.abs(a - v).min() < 0.025 else np.nan
                     for v in lat])


def three_sd(lat: np.ndarray, centre: float) -> np.ndarray:
    """Keep the latencies within 3 SD of the unit's mean, both from those within 0.5 ms of its
    main latency, so that a stray spike does not widen the window that is meant to exclude it."""
    core = lat[np.abs(lat - centre) < 0.5]
    return np.where(np.abs(lat - core.mean()) <= 3 * core.std(ddof=1), lat, np.nan)


def population_windows(proj: np.ndarray, proj_unit, trains: dict, width: float = 0.1,
                       n_tets: int = 3) -> int:
    """Spikes of the projection unit that share a window of at most `width` s with spikes of other
    units on at least n_tets tetrodes. Every window that starts at a spike is tried."""
    by_tet = {}
    for u, t in trains.items():
        if u != proj_unit:
            by_tet.setdefault(u[0], []).append(t)
    by_tet = [np.sort(np.concatenate(v)) for v in by_tet.values()]
    if len(by_tet) < n_tets or proj.size == 0:
        return 0
    every = np.sort(np.concatenate(by_tet))
    lo, hi = np.searchsorted(every, proj - width), np.searchsorted(every, proj, "right")
    who = np.repeat(np.arange(proj.size), hi - lo + 1)
    start = np.concatenate([np.r_[every[a:b], q] for a, b, q in zip(lo, hi, proj)])
    active = sum((np.searchsorted(t, start + width, "right") > np.searchsorted(t, start)).astype(int)
                 for t in by_tet)
    return int(np.unique(who[active >= n_tets]).size)


# ---- spike trains''',1)
s=s.replace('''Day, Kerrigan, Aoki & Nick (2011), J Neurophysiol 106:3205-3215, doi:10.1152/jn.00468.2011.
''','''Day, Kerrigan, Aoki & Nick (2011), J Neurophysiol 106:3205-3215, doi:10.1152/jn.00468.2011.
Data set crcns:am-1/unversioned (doi:10.6080/K0SF2T3M).
''',1)
open(p,'w').write(s)
E
cat > entries/day-2011/requirements.in <<'E'
aiohttp
fsspec
matplotlib
numpy
pandas
requests
scipy
E
cat > entries/day-2011/entry.yaml <<'E'
schema_version: 1
name: day-2011
type: reproduction
title: Antidromically identified neurons in zebra finch HVC (Day et al. 2011)
description: Tests the findings of Day, Kerrigan, Aoki and Nick (2011) on CRCNS data set am-1, which
  holds tetrode recordings of HVC in anesthetized zebra finches with the authors' sorted clusters.
  It checks cluster quality, the antidromic latencies and collision test of the identified
  projection neurons, their waveforms and bursts, and whether they fire together with the other
  units of the same recording.
license: Apache-2.0
notebooks:
- path: reproduce_day_2011.ipynb
  title: Reproducing Day et al. (2011) from CRCNS am-1
  runtime_minutes: 6
helpers:
- hvc.py
related:
- id: crcns:am-1/unversioned
  relation: uses_data
- id: doi:10.1152/jn.00468.2011
  relation: reproduces
E
cat entries/asari-2009/entry.yaml | tail -12
```

```
runtime_minutes: 23
- path: earlier_findings.ipynb
  title: Findings of the earlier attempt asari-2009-01, checked on this version
  runtime_minutes: 9
helpers:
- asari.py
- wehr_strf.py
related:
- id: crcns:ac-1/unversioned
  relation: uses_data
- id: doi:10.1152/jn.00577.2009
  relation: reproduces
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/build.py <<'EOF'
import nbformat as nbf, sys, re
src=open(sys.argv[1]).read()
nb=nbf.v4.new_notebook(metadata={'kernelspec':{'display_name':'Python 3','language':'python','name':'python3'}})
for i,part in enumerate(re.split(r'^#%% ?',src,flags=re.M)[1:]):
    head,body=part.split('\n',1); body=body.strip('\n')
    if head.startswith('md'): c=nbf.v4.new_markdown_cell(body)
    else:
        c=nbf.v4.new_code_cell(body); tags=head.split()[1:]
        if tags: c.metadata['tags']=tags
    c['id']=f'cell-{i:02d}'; nb.cells.append(c)
nbf.write(nb,sys.argv[2])
EOF
cat > $TMPDIR/w/nb1.txt <<'EOF'
#%% md
@@HEADER@@
#%% code
import re
import time
import warnings
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy.signal import firwin
from scipy.stats import wilcoxon

import hvc
from hvc import FS

pd.set_option("display.width", 200)
pd.set_option("display.max_columns", 40)
pd.set_option("display.max_rows", 300)
began = time.time()

table = hvc.readme_table()                        # identified units, from README.txt
keys = hvc.zip_keys()                             # session -> zip
age = {r["session"]: r["age"] for r in table}
bird = {r["session"]: r["bird"] for r in table}
adult = sorted(s for s in keys if age[s] > 130)
FIG7 = "6216"
data = hvc.load_many(sorted(keys), with_features=adult + [FIG7])
recorded = {s: datetime.fromordinal(int(d["datenum"]) - 366).date() for s, d in data.items()}
early = [s for s in adult if str(recorded[s]) <= hvc.PAPER_ACCEPTED]    # the paper can hold these
late = [s for s in adult if s not in early]                             # and not these
print(f"{len(data)} sessions, {len(adult)} of adults over 130 days, loaded in {time.time() - began:.0f} s")
#%% md
## Data check
#%% code sanity
rows = []
for s, d in data.items():
    t0 = next(iter(d["tets"].values()))
    gaps = hvc.stim_free(d)
    rows.append(dict(session=s, bird=bird[s], age=age[s], recorded=str(recorded[s]),
                     minutes=round(d["duration"] / 60, 1), clustered_to_s=int(d["clustered_end"]),
                     tetrodes="".join(map(str, d["tets"])), units=sum(1 for _ in hvc.units(d)),
                     identified=" ".join(f"{r['target']}:T{r['tet']}C{r['clu']}" for r in table if r["session"] == s),
                     stimuli=d["stim"].size, stim_free_s=round(sum(b - a for a, b in gaps)), stretches=len(gaps)))
info = pd.DataFrame(rows)
print(info.to_string(index=False))
print("\nBirds:", info.bird.nunique(), "| sessions:", len(info), "| identified units in README:", len(table))
print("Adults over 130 days:", len(adult), "sessions,", len({bird[s] for s in adult}), "birds")
print("  recorded before the paper was accepted (3 September 2011):", len(early), "sessions,",
      len({bird[s] for s in early}), "birds:", sorted({bird[s] for s in early}))
print("  recorded after it:", [(s, bird[s], str(recorded[s])) for s in late])
print("Bird R-493 (Fig. 8) in the data set:", "R-493" in set(bird.values()))
print("Zips whose name mentions playback or song:", [k for k in keys.values() if re.search("song|play|bos", k, re.I)])
print("Clusters on file are the authors' `goodclusters` in every folder:",
      all(sorted(t["good"]) == sorted(t["clusters"]) for d in data.values() for t in d["tets"].values()))
print("Sample count per session is unique (no recording deposited twice):",
      len({(t["n_samples"]) for d in data.values() for t in list(d["tets"].values())[:1]}) == len(data))
print("\nMD5 of the files read (checksums.md5):")
print(hvc.get_text("checksums.md5"))
#%% md
The sessions of adults recorded before the paper was accepted come from nine birds and are twelve in
number, the counts the paper gives for its quantitative sample. Five more adult sessions, of three
other birds, were recorded in September and November 2011, after the paper was accepted on 3 September
2011 (its title page), so they cannot be in it. "The final sample" is therefore sought in the twelve.
The other five appear as a variant.

Next, the raw recordings are streamed once, to check that the spike times, stimulus times and raw traces
share one clock, and to find the start of each stimulus artefact.
#%% code
PAD = int(0.02 * FS)
SAMPLE = early + [FIG7]
BURST_SESSION, BURST_UNIT, TRIODE = "6871", (4, 4), [15, 14, 11]    # Fig. 4: R-757, "the same triode"
burst_spikes = hvc.spontaneous(data[BURST_SESSION])[BURST_UNIT]
long_bursts = [b for b in hvc.bursts(burst_spikes, 10.0) if b.size >= 4]
PADB = int(0.05 * FS)
middle = int(data[BURST_SESSION]["duration"] // 2 * FS)
extra = [(middle - int(60 * FS), middle + int(60 * FS))] + [
    (int(round(b[0] * FS)) - PADB, int(round(b[-1] * FS)) + PADB) for b in long_bursts]
wave_check = {}


def one_pass(s):
    d = data[s]
    windows = [(int(q) - PAD, int(q) + PAD) for q in d["stim"]]
    tet = max(d["tets"])                                   # events of one tetrode, away from stimuli
    ev = d["tets"][tet]["event_times"]
    free = ev[(np.abs(ev[:, None] - d["stim"][None]).min(1) > 2 * PAD) & (ev < 100 * FS)][:40]
    windows += [(int(q) - 9, int(q) + 13) for q in free]
    if s == BURST_SESSION:
        windows += extra
    seg, n = hvc.raw_segments(s, windows)
    k = d["stim"].size
    return seg[:k], (tet, free, seg[k:k + free.size]), seg[k + free.size:], n


t0 = time.time()
with ThreadPoolExecutor(4) as pool:
    passes = dict(zip(SAMPLE, pool.map(one_pass, SAMPLE)))
print(f"{len(passes)} raw recordings streamed in {time.time() - t0:.0f} s")
#%% code sanity
onsets, rows = {}, []
for s in SAMPLE:
    d = data[s]
    seg, (tet, free, cut), _, n = passes[s]
    on = np.array([hvc.onset(x, PAD) for x in seg])
    onsets[s] = d["stim"] + on
    t = d["tets"][tet]
    w = hvc.read_mat(s, t["files"]["twv.mat"], ["tt", "wvt"])
    at = np.searchsorted(w["tt"].ravel(), free)
    ch = [c - 1 for c in t["channels"][:3]]
    r = [np.corrcoef(w["wvt"][i][:3].ravel(), x[:, ch].T.ravel())[0, 1] for i, x in zip(at, cut)]
    peak = np.median([np.ptp(x[PAD - 40:PAD + 40, 1:], axis=0).max() for x in seg])
    ms = on / FS * 1000
    rows.append(dict(session=s, samples_read=n, samples_stated=t["n_samples"], events_checked=len(r),
                     min_r_stored_vs_raw=round(min(r), 4), stimuli=len(on), artefact_V=round(float(peak), 2),
                     onset_median_ms=round(np.median(ms), 2), onset_min_ms=round(ms.min(), 2), onset_max_ms=round(ms.max(), 2)))
print("Onset of the stimulus artefact in the raw trace, relative to the deposited stimulus time:")
print(pd.DataFrame(rows).to_string(index=False))
#%% md
The raw file of every session holds exactly the number of samples its metadata states. The stored
waveforms are the raw trace at the stored event times (correlations in the table), so spike times and
raw trace share a clock, and every deposited stimulus time falls on or just after a large artefact in
the raw trace, so the stimuli do too. The deposited waveforms are not inverted, although the
toolbox's detection code inverts the trace.

The artefact mostly begins 0.1 to 0.2 ms before the deposited stimulus time. In some sessions part of the
stimuli are marked about 0.8 ms after it. The next cells show this and the other problems found.
#%% code finding-stimtimes-jitter
for s, u in (("6741", (4, 4)), ("8588", (4, 1)), ("6644", (4, 1))):
    d, on = data[s], (onsets[s] - data[s]["stim"]) / FS * 1000
    own = np.isin(d["stim"], d["tets"][u[0]]["stim"])
    x = d["tets"][u[0]]["clusters"][u[1]]
    lat, _ = hvc.latencies(x, d["stim"])
    late_mark = own & (on < -0.5)
    print(f"session {s}: stimuli of tetrode {u[0]} marked more than 0.5 ms after the artefact begins:",
          f"{late_mark.sum()} of {own.sum()}")
    for name, m in (("marked late", late_mark), ("others", own & ~late_mark)):
        v, w = lat[m], (lat - on)[m]
        if np.isfinite(v).any():
            print(f"   {name:11s} median latency of T{u[0]}C{u[1]} from the deposited time {np.nanmedian(v):.2f} ms,",
                  f"from the artefact {np.nanmedian(w):.2f} ms")
#%% code finding-spktimes-period
print("Clusters whose `spktimes` (the spontaneous subset) hold under 70% of the cluster's spikes")
print("between stimulation epochs, all from `spktimesWithStim`:")
for s, d in data.items():
    sp, out = hvc.spontaneous(d), []
    for tet, t in d["tets"].items():
        part = [(k, v / FS, sp[(tet, k)].size) for k, v in t["authors_spont"].items() if v.size]
        part = [(k, v, n) for k, v, n in part if v.size < 0.7 * n]
        if part:
            out.append(f"T{tet} ({len(part)} of {len(t['clusters'])} units) {min(v.min() for _, v, _ in part):.0f} to "
                       f"{max(v.max() for _, v, _ in part):.0f} s")
    if out:
        print(f"  {s}: stimulus-free from {hvc.stim_free(d)[0][0]:.0f} to {hvc.stim_free(d)[-1][1]:.0f} s;", "; ".join(out))
#%% code finding-readme-latencies
print("README latency and SD against the authors' own per-trial lists (latency<k>.mat):")
for r in table:
    t = data[r["session"]]["tets"][r["tet"]]
    lat = t["latency"].get(r["clu"])
    name = f"  {r['session']} {r['bird']} T{r['tet']}C{r['clu']} README {r['latency']:.2f} ms, {r['sd_us']:.0f} us;"
    if lat is None:
        v = hvc.latencies(t["clusters"][r["clu"]], t["stim"])[0]
        print(name, f"no list on file; from the spikes {np.nanmedian(v):.2f} ms (median), SD {np.nanstd(v, ddof=1) * 1000:.0f} us")
    elif abs(lat[:, 0].mean() - r["latency"]) > 0.02 or abs(lat[:, 0].std(ddof=1) * 1000 - r["sd_us"]) > 3:
        print(name, f"list {lat[:, 0].mean():.2f} ms, {lat[:, 0].std(ddof=1) * 1000:.0f} us (n = {len(lat)})")
var = [(l.split("\t")[0], l.split("\t")[4], float(l.split("\t")[6]), float(l.split("\t")[7])) for l in
       hvc.get_text("README.txt").splitlines() if re.match(r"\d{4}\t", l)]
print("README rows whose variance is not the square of the SD (more than 2-fold off; variance in ms2, SD in us):")
print("  ", [(a, b, v, sd) for a, b, v, sd in var if v == v and not 0.5 < v / (sd / 1000) ** 2 < 2])
print("Zip names whose date is not the recording date:",
      [(k, str(recorded[s])) for s, k in keys.items()
       if re.search(r"_(\d{6})_", k)[1] != recorded[s].strftime("%m%d%y")])
#%% code finding-stimulus-target
d = data["6293"]
x, r = (hvc.latencies(d["tets"][t]["clusters"][k], d["stim"])[0] for t, k in ((3, 1), (2, 1)))
print("Session 6293, stimulated in both targets. Stimuli in order, X = the HVCX responds, R = the HVCRA does:")
print("  ", "".join("B" if a and b else "X" if a else "R" if b else "." for a, b in zip(~np.isnan(x), ~np.isnan(r))))
print("Variables of its stimtimes.mat:", [k for k in hvc.read_mat("6293", d["tets"][2]["files"]["stimtimes.mat"]) if k[0] != "_"])
print("Variables of its info file:", [k for k in hvc.read_mat("6293", next(n for n in hvc.members("6293") if "/info" in n)) if k[0] != "_"])
#%% md
Four problems are shown above, each in its own cell: stimulus times that are not at a fixed point of the
artefact, `spktimes` that cover different periods on different tetrodes of one session, README
latencies that the deposited spikes do not give, and stimuli without a target or current. The analysis
below therefore takes each unit's spontaneous spikes from all its spikes (`hvc.spontaneous`), and gives
latencies from both the deposited stimulus times and the artefact.

## Cluster quality of every unit

L-ratio and isolation distance are computed on the authors' deposited features (`*.fd`). The paper lists
twelve (energy, derivative of energy and first principal component on each channel; nine on the tetrode with
three channels). It does not say which of them enter the two measures. The variant uses energy and the
component only (eight, or six).
#%% code
def pick(features, kinds):
    m = features.shape[1] // 3
    return features[:, np.concatenate([np.arange(k * m, (k + 1) * m) for k in kinds])]


rows = []
for s in adult + [FIG7]:
    for tet, t in data[s]["tets"].items():
        for k, x in t["clusters"].items():
            m = np.isin(t["event_times"], x)
            assert m.sum() == x.size
            l12, i12 = hvc.quality(t["features"], m)
            l8, i8 = hvc.quality(pick(t["features"], (0, 2)), m)
            target = next((r["target"] for r in table if (r["session"], r["tet"], r["clu"]) == (s, tet, k)), "")
            rows.append(dict(session=s, bird=bird[s], tet=tet, clu=k, target=target, spikes=x.size, L12=l12, ID12=i12,
                             L8=l8, ID8=i8, viol=hvc.violations(x), half=m.mean() > 0.5))
q = pd.DataFrame(rows)


def passes_q(L, I, v, half):
    # isolation distance has no value for a cluster that holds over half of the tetrode's events
    return (L < hvc.L_RATIO_MAX) & ((I > hvc.ISOLATION_MIN) | half) & (v < hvc.VIOLATIONS_MAX)


q["pass12"] = passes_q(q.L12, q.ID12, q.viol, q.half)
q["pass8"] = passes_q(q.L8, q.ID8, q.viol, q.half)
main = q[q.session.isin(early)]
print("The twelve sessions:", len(main), "clusters; pass on 12 features:", main.pass12.sum(), "; on 8:", main.pass8.sum(),
      "; isolation distance undefined (over half the events):", main.half.sum())
print("\nClusters that fail under either, and all identified units:")
show = main[(~main.pass12) | (~main.pass8) | (main.target != "")]
print(show.round({"L12": 3, "ID12": 1, "L8": 3, "ID8": 1, "viol": 2}).to_string(index=False))
#%% md
Nearly all of the authors' clusters pass when their quality is measured again, so the measures behave
as the paper's do. 

## Latencies of the identified units

The Methods define latency as the mean time from stimulation to the peak of the spike over at least ten
trials, and variability as the SD. They do not say how the antidromic spike is searched for. Four
readings are run on every unit, collision trials left out:

- `listed`: the trials in the authors' own list for the unit (`latency<k>.mat`), recomputed from the spikes.
  T4C4 of session 6741 has no list and takes the 3 SD window.
- `band`: the spike nearest the unit's main latency, within 1.6 ms (the shaded band of Fig. 5).
- `3 SD`: within 3 SD of the unit's latencies.
- `artefact`: as `3 SD`, from the start of the artefact in the raw trace, not the deposited stimulus time.

`listed` is adopted, as an assumption: it is the authors' own choice of trials.
#%% code
def unit_latency(s, tet, clu):
    """Latencies (ms) per stimulus outside collisions, by reading, and whether each is in the first epoch."""
    d = data[s]
    t = d["tets"][tet]
    x, stim = t["clusters"][clu], t["stim"].astype(float)
    ref = onsets[s][[np.abs(d["stim"] - v).argmin() for v in stim]]
    col = hvc.collided(x, ref, 2.0)       # triggering spikes precede the artefact by up to 1.54 ms
    band, c = hvc.latencies(x, stim[~col])
    art, c2 = hvc.latencies(x, ref[~col])
    sd3 = hvc.three_sd(band, c)
    lst = hvc.listed(band, t["latency"][clu]) if clu in t["latency"] else sd3
    longest = max(hvc.stim_free(d), key=lambda g: g[1] - g[0])
    return dict(listed=lst, band=band, sd3=sd3, artefact=hvc.three_sd(art, c2)), stim[~col] / FS < np.mean(longest), int(col.sum())


READINGS = {"listed": "listed", "band": "band", "sd3": "3 SD", "artefact": "artefact"}
lat, rows = {}, []
for r in table:
    if r["session"] not in SAMPLE:
        continue
    key = (r["session"], r["tet"], r["clu"])
    got, first, n_col = lat[key] = unit_latency(*key)
    row = dict(session=key[0], bird=r["bird"], unit=f"T{key[1]}C{key[2]}", target=r["target"], README=f"{r['latency']:.2f}/{r['sd_us']:.0f}",
               stimuli=first.size, collisions=n_col)
    for k, name in READINGS.items():
        v = got[k][~np.isnan(got[k])]
        row[name] = f"{v.mean():.2f}/{v.std(ddof=1) * 1000:.0f} (n{v.size})"
    for name, m in (("begin", first), ("end", ~first)):
        v = got["listed"][m]
        v = v[~np.isnan(v)]
        row[name] = f"{v.mean():.2f}/{v.std(ddof=1) * 1000:.0f} (n{v.size})" if v.size > 1 else f"n{v.size}"
    rows.append(row)
print("Latency (ms) / variability (us) (trials). begin and end: the `listed` trials of each stimulation epoch.")
print(pd.DataFrame(rows).to_string(index=False))


def summary(units_, reading, epoch=None):
    """Mean latency and SD (ms) of each unit; an epoch with under ten trials falls back on all."""
    out = []
    for u in units_:
        got, first, _ = lat[u]
        v = got[reading]
        if epoch is not None:
            part = v[first if epoch == "begin" else ~first]
            v = part if np.isfinite(part).sum() >= 10 else v
        v = v[~np.isnan(v)]
        out.append((v.mean(), v.std(ddof=1)))
    return np.array(out)


ident = {t: [(r["session"], r["tet"], r["clu"]) for r in table if r["session"] in early and r["target"] == t]
         for t in ("X", "RA")}
#%% md
## results-final-sample

> The final quantitative analyses included 12 antidromically identified units, 5 HVCX and 7 HVCRA,
> from 9 animals.
#%% code claim:results-final-sample
flag = main[main.target != ""].set_index(["session", "tet", "clu"])
print("Expected: 12 units, 5 HVCX, 7 HVCRA, 9 animals\n")
for feat in ("pass12", "pass8"):
    for reading in READINGS:
        keep = {t: [u for u in us if flag.loc[u, feat] and summary([u], reading)[0, 1] * 1000 < hvc.VARIABILITY_MAX_US]
                for t, us in ident.items()}
        everyone = keep["X"] + keep["RA"]
        lost = [f"{u[0]} T{u[1]}C{u[2]}" for t in ident for u in ident[t] if u not in everyone]
        print(f"quality on {feat[4:]:>2} features, latencies {READINGS[reading]:8s}: {len(everyone)} units, "
              f"{len(keep['X'])} HVCX, {len(keep['RA'])} HVCRA, {len({bird[u[0]] for u in everyone})} animals, "
              f"{len({u[0] for u in everyone})} sessions; left out: {lost}")
print("\nReading (b), a unit above 125 us kept when a collision test succeeds, changes nothing: units with collision")
print("trials are", [(u, lat[u][2]) for us in ident.values() for u in us if lat[u][2]], "(unit, trials)")
print("L-ratio of 6293 T3C1:", flag.loc[("6293", 3, 1), ["L12", "L8"]].astype(float).round(4).to_dict())
extra_u = [r for r in table if r["session"] in late]
ok = [r for r in extra_u if r["sd_us"] < 125 and q.set_index(["session", "tet", "clu"]).loc[(r["session"], r["tet"], r["clu"]), "pass12"]]
print(f"Variant, the adult sessions recorded after the paper added (README variability): {13 + len(ok)} units,",
      f"{6 + sum(r['target'] == 'X' for r in ok)} HVCX, {7 + sum(r['target'] == 'RA' for r in ok)} HVCRA,",
      len({bird[s] for s in early} | {r["bird"] for r in ok}), "animals")
#%% md
@@R:results-final-sample@@

## results-units-and-sessions

> Across the 9 adult animals, 134 single units were recorded over 12 sessions, with 5 to 21 units
> recorded simultaneously.
#%% code claim:results-units-and-sessions
per = main.groupby("session").agg(bird=("bird", "first"), deposited=("clu", "size"), pass12=("pass12", "sum"), pass8=("pass8", "sum"))
print(per.to_string())
print("\nExpected: 134 units (120.6 to 147.4), 12 sessions, smallest 5 (4.5 to 5.5), largest 21 (18.9 to 23.1)")
for c, name in (("pass12", "pass the criteria, 12 features"), ("pass8", "pass the criteria, 8 features"), ("deposited", "authors' clusters as deposited")):
    print(f"  {name:32s}: {per[c].sum()} units, {len(per)} sessions, {per[c].min()} to {per[c].max()} per session")
#%% md
@@R:results-units-and-sessions@@

## fig2-hvcx-ensemble and fig3-hvcra-ensemble

> An identified HVCX was recorded together with 14 other single units, 15 in all (O-365, 155 days).

> An identified HVCRA was recorded together with its local circuit, 15 single units in all (O-236, 139
> days).
#%% code claim:fig2-hvcx-ensemble claim:fig3-hvcra-ensemble
for s, target in (("6399", "X"), ("6293", "RA")):
    m = main[main.session == s]
    u = next(u for u in ident[target] if u[0] == s)
    print(f"session {s}, bird {bird[s]}, {age[s]} days: HVC{target} T{u[1]}C{u[2]} identified; other sessions of this bird:",
          [k for k in keys if bird[k] == bird[s] and k != s])
    print(f"   units: deposited {len(m)}, pass on 12 features {m.pass12.sum()}, on 8 {m.pass8.sum()} (expected 15);",
          "per tetrode", m.groupby("tet").size().to_dict())
    sp = hvc.spontaneous(data[s])
    n = [sum(np.searchsorted(o, a + 3) > np.searchsorted(o, a) for o in sp.values())
         for x in sp[u[1:]] for a in np.arange(x - 3, x + 0.01, 0.5)]
    print(f"   units active in 3-s windows around its spikes: median {np.median(n):.0f}, range {min(n)} to {max(n)};",
          f"{np.mean(np.array(n) == 15):.0%} of windows hold exactly 15")
#%% md
@@R:fig2@@

## fig4-hvcra-burst-captured

> Spike sorting of tetrode data captures every spike of the high-frequency burst of an HVCRA unit
> (example from bird R-757, 270 days).

R-757 has two sessions. The legend says the traces are from one triode, so the unit is T4C4 of
session 6871 (the other session's HVCRA is on tetrode 3). For each burst of at least four spikes, the raw
trace of the three channels is filtered (300 to 10,000 Hz, Methods) and every crossing of 4 SD from the
median, of either sign, is listed. A crossing has "the unit's waveform" when, at its best alignment, its
22-point waveform on the three channels correlates with the unit's median waveform at least as well, and is
at least as large, as the 5th percentile of the unit's own spikes. That rule is a choice made here. The
thresholds deposited by the authors, which are lower, are used as well.
#%% code claim:fig4-hvcra-burst-captured
t = data[BURST_SESSION]["tets"][4]
clean = lambda w: w - w.mean(-1, keepdims=True)
W = clean(hvc.read_mat(BURST_SESSION, t["files"]["twv.mat"], ["wvt"])["wvt"][np.isin(t["event_times"], t["clusters"][4])][:, :3])
template = np.median(W, 0)
match = lambda w: (np.corrcoef(w.ravel(), template.ravel())[0, 1], (w * template).sum() / (template**2).sum())
own = np.array([match(w) for w in W])
r_min, a_min = np.percentile(own, 5, axis=0)
fir = firwin(251, [300, 10000], fs=FS, pass_zero=False)
filt = lambda y: np.column_stack([np.convolve(y[:, c], fir, "same") for c in range(y.shape[1])])
noise = filt(passes[BURST_SESSION][2][0][:, TRIODE])
sd, med = noise.std(0), np.median(noise, 0)
deposited = hvc.read_mat(BURST_SESSION, t["files"]["filestats4.mat"], ["mthr"])["mthr"].ravel()[:3]
print(f"unit T4C4, {len(W)} spikes; rule for its waveform: r >= {r_min:.2f} and size >= {a_min:.2f} of the median")
print("4 SD (V):", (4 * sd).round(4), "; the authors' thresholds:", deposited.round(4))


def crossings(seg, thr):
    f, found = filt(seg) - med, []
    for sign in (1, -1):
        for c in range(3):
            over = sign * f[:, c] > thr[c]
            for i in np.flatnonzero(over[1:] & ~over[:-1]) + 1:
                found.append(i + int(np.argmax(sign * f[i:i + 12, c])))
    groups = []
    for i in sorted(found):
        if groups and i - groups[-1][-1] < 11:
            groups[-1].append(i)
        else:
            groups.append([i])
    return groups


complete = {}
for thr_name, thr in (("4 SD", 4 * sd), ("authors' thresholds", deposited)):
    done = []
    for b, (a, _), seg in zip(long_bursts, extra[1:], passes[BURST_SESSION][2][1:]):
        seg, spikes = seg[:, TRIODE], np.round(b * FS).astype(int) - a
        like, missed = 0, 0
        for g in crossings(seg, thr):
            if not spikes[0] - 66 <= g[0] <= spikes[-1] + 66:      # the burst and 3 ms on each side
                continue
            (r, size), at = max((match(clean(seg[i - 9:i + 13].T)), i) for i in range(g[0] - 12, g[-1] + 13))
            if r >= r_min and size >= a_min:
                like += 1
                missed += np.abs(spikes - at).min() > 5
        done.append(missed == 0 and like >= b.size)
        print(f"  {thr_name:19s} burst at {b[0]:7.2f} s: {b.size} sorted spikes, intervals {np.diff(b * 1000).round(2)} ms;",
              f"crossings with the unit's waveform {like}, not assigned to it {missed}")
    complete[thr_name] = done
for limit in (5.0, 10.0):
    use = [np.diff(b).max() * 1000 <= limit for b in long_bursts]
    print(f"intervals at most {limit:.0f} ms: {sum(use)} bursts of at least four spikes; complete:",
          {k: sum(d and u for d, u in zip(v, use)) for k, v in complete.items()})

fig, ax = plt.subplots(figsize=(9, 3.6))
i = int(np.argmin([np.diff(b).max() for b in long_bursts]))
seg, b = passes[BURST_SESSION][2][1 + i][:, TRIODE], long_bursts[i]
ms = (np.arange(len(seg)) - PADB) / FS * 1000
keep = (ms > -8) & (ms < 22)
for c in range(3):
    ax.plot(ms[keep], (seg[keep, c] - np.median(seg[:, c])) * 1000 - 180 * c, color="0.25", lw=0.8)
ax.plot((b - b[0]) * 1000, np.full(b.size, 90), "v", color="tab:red", label="sorted spikes of the HVCRA")
ax.set(xlabel="time (ms)", ylabel="amplified voltage (mV), offset per channel", title=f"Burst at {b[0]:.2f} s, session 6871, three channels of tetrode 4")
ax.legend(loc="lower right", frameon=False)
plt.show()
print("plotted voltage range (mV):", np.round([(seg[keep] - np.median(seg, 0)).min() * 1000, (seg[keep] - np.median(seg, 0)).max() * 1000]))
#%% md
@@R:fig4@@

## results-hvcra-burst-rate

> The firing rate of spikes within HVCRA bursts was 248 +/- 121 Hz.
#%% code claim:results-hvcra-burst-rate
trains = {u: hvc.spontaneous(data[u[0]])[u[1:]] for u in ident["RA"]}
print("Expected 248 (223.2 to 272.8) and 121 (108.9 to 133.1)\n")


def burst_rates(limit, min_isi=0.0):
    rate, inst = {}, {}
    for u, x in trains.items():
        if min_isi and x.size > 1:
            x = x[np.r_[True, np.diff(x) * 1000 >= min_isi]]
        b = hvc.bursts(x, limit)
        if b:
            rate[u] = [(v.size - 1) / (v[-1] - v[0]) for v in b]
            inst[u] = [1 / g for v in b for g in np.diff(v)]
    ms = lambda v: (np.mean(v), np.std(v, ddof=1))
    return {"(i) per burst, (1) pooled": ms(sum(rate.values(), [])), "(ii) per interval, (1) pooled": ms(sum(inst.values(), [])),
            "(i) per burst, (2) units": ms([np.mean(v) for v in rate.values()]), "(ii) per interval, (2) units": ms([np.mean(v) for v in inst.values()])}, sum(map(len, rate.values())), len(rate)


hit = lambda m, s: abs(m - 248) <= 24.8 and abs(s - 121) <= 12.1
for limit, name in ((5, "(a)"), (10, "(b)")):
    got, n, k = burst_rates(limit)
    print(f"{name} intervals at most {limit} ms: {n} bursts in {k} of 7 units")
    for r, (m, s) in got.items():
        print(f"     {r:30s} {m:6.0f} +/- {s:5.0f} Hz   both match: {hit(m, s)}")
short = {f"{u[0]} T{u[1]}C{u[2]}": (np.diff(x)[np.diff(x) < 0.001] * 1000).round(2).tolist() for u, x in trains.items()}
print("\nIntervals under 1 ms (one sample is 0.045 ms):", {k: v for k, v in short.items() if v})
print("Variant without them, with the limit moved in 1-ms steps (not one of the named readings):")
for limit in range(5, 13):
    got, n, k = burst_rates(limit, 1.0)
    print(f"   {limit:2d} ms ({n} bursts):", "; ".join(f"{r[:4].strip()}{r[-7:].strip()} {m:.0f} +/- {s:.0f}{' *' if hit(m, s) else ''}" for r, (m, s) in got.items()))
#%% md
@@R:burst@@

## fig5a-example-latency

> Stimulation of RA reliably drove an HVCRA unit at an antidromic latency of 8.09 ms with a latency
> variability of 119 us (bird R-161, 150 days).
#%% code claim:fig5a-example-latency
FIG5 = ("7327", 3, 2)
print("Expected 8.09 ms (7.281 to 8.899) and 119 us (107.1 to 130.9). R-161 has HVCRA units", [u for u in ident["RA"] if bird[u[0]] == "R-161"])
for reading in READINGS:
    for epoch in (None, "begin", "end"):
        m, s = summary([FIG5], reading, epoch)[0]
        got, first, _ = lat[FIG5]
        mask = np.ones_like(first) if epoch is None else first if epoch == "begin" else ~first
        print(f"  {READINGS[reading]:8s} {'(a) both epochs' if epoch is None else '(b) ' + epoch + ' only':16s}: {m:.3f} ms, {s * 1000:.0f} us,",
              f"spike in {np.isfinite(got[reading][mask]).sum()} of {mask.sum()} stimuli")
raw = data["7327"]["tets"][3]["latency"][2]
print(f"The authors' list holds {len(raw)} spikes, {np.sum(raw[:, 0] < 6.49)} of them at {np.sort(raw[raw[:, 0] < 6.49, 0]).round(2)} ms, all in collision trials;",
      f"with them the mean is {raw[:, 0].mean():.2f} ms and the SD {raw[:, 0].std(ddof=1) * 1000:.0f} us")
#%% md
@@R:fig5a@@

## fig5b-collision

> When a spontaneous spike of the unit triggered the stimulus within 1.5 ms, the orthodromic and antidromic
> spikes collided and no antidromic spike was seen, which confirms antidromic activation.
#%% code claim:fig5b-collision
d, t = data["7327"], data["7327"]["tets"][3]
x, stim = t["clusters"][2], t["stim"].astype(float)
ref = onsets["7327"][[np.abs(d["stim"] - v).argmin() for v in stim]]
before = np.array([(v - x[x < v].max(initial=-10**9)) / FS * 1000 for v in ref])
print("Spike to artefact, trials with a spike in the 3 ms before it (ms: trials):",
      dict(zip(*(a.tolist() for a in np.unique(before[before < 3].round(2), return_counts=True)))))
m, s = summary([FIG5], "listed")[0]
after = (x[None] - stim[:, None]) / FS * 1000
for name, col in (("spike at most 1.5 ms before the artefact", before <= 1.5 + 0.5 / FS * 1000),
                  ("at most 1.5 ms before the deposited stimulus time", hvc.collided(x, stim, 1.5)),
                  ("all trials with a triggering spike (up to 2 ms)", before <= 2.0)):
    print(f"\ncollision trials = {name}: {col.sum()}; other trials without a spike in the 2 ms before: {(before > 2).sum()}")
    for w, half in (("(a) +/- 1.6 ms", 1.6), ("(b) +/- 3 SD", 3 * s)):
        in_window = (np.abs(after - m) <= half).any(1)
        print(f"   {w:14s} ({m - half:.2f} to {m + half:.2f} ms): antidromic spike in {in_window[col].sum()} of {col.sum()} collision trials,",
              f"{in_window[before > 2].sum()} of {(before > 2).sum()} others")
c = before <= 2.0
print("\nLater spikes of the unit in collision trials, 1 to 15 ms after the stimulus (ms):", after[c][(after[c] > 1) & (after[c] < 15)].round(2))

seg = passes["7327"][0]
fig, axes = plt.subplots(1, 2, figsize=(10, 3.2), sharey=True)
idx = {int(v): i for i, v in enumerate(d["stim"])}
for ax, mask, title in ((axes[0], before > 2, "no spike before the stimulus"), (axes[1], c, "stimulus triggered by a spike")):
    for v, w in [(v, w) for v, w, k in zip(stim, ref, mask) if k][-6:]:
        i = int(np.abs(d["stim"] - v).argmin())
        y = seg[i][:, 9]
        ms = (np.arange(y.size) - PAD - (w - d["stim"][i])) / FS * 1000
        ax.plot(ms, (y - np.median(y)) * 1000, lw=0.7, color="0.3")
    ax.axvspan(8.245 - 1.6, 8.245 + 1.6, color="tab:orange", alpha=0.2)
    ax.set(xlim=(-4, 14), ylim=(-250, 200), xlabel="time from the artefact (ms)", title=f"{title}, last six trials")
axes[0].set_ylabel("channel 10 (mV, amplified)")
plt.show()
print("The stimulus artefact exceeds the axes (about 1 V); it is the only part outside them within 4 to 14 ms:",
      f"{sum((np.abs(seg[i][PAD + 88:PAD + 309, 9] - np.median(seg[i][:, 9])) > 0.2).any() for i in range(len(seg)))} traces go beyond 200 mV there")
#%% md
@@R:fig5b@@

## results-latency-hvcx and results-latency-hvcra

> The antidromic latencies of HVCX neurons ranged from 3.4 to 9.9 ms, mean 5.1 +/- 2.4 ms (SD).

> The antidromic latencies of HVCRA neurons ranged from 3.5 to 8.1 ms, mean 5.4 +/- 1.7 ms (SD).
#%% code claim:results-latency-hvcx claim:results-latency-hvcra
expect = {"X": ((3.4, .34), (9.9, .99), (5.1, 2.4), (2.4, .24)), "RA": ((3.5, .35), (8.1, .81), (5.4, 1.7), (1.7, .17))}
for target, exp in expect.items():
    us = ident[target]
    print(f"HVC{target}: {len(us)} units; expected", ", ".join(f"{n} {v} +/- {t:.2f}" for n, (v, t) in zip(("shortest", "longest", "mean", "SD"), exp)))
    def line(name, L):
        v = [L.min(), L.max(), L.mean(), L.std(ddof=1)]
        ok = [abs(a - b) <= c + 1e-9 for a, (b, c) in zip(v, exp)]
        print(f"   {name:34s} {v[0]:.2f} to {v[1]:.2f}, mean {v[2]:.2f} (within 10%: {abs(v[2] / exp[2][0] - 1) <= .1}), SD {v[3]:.2f}; match {ok}")
    for reading in READINGS:
        line(f"(a) {READINGS[reading]}, both epochs", summary(us, reading)[:, 0])
    for epoch in ("begin", "end"):
        line(f"(b) listed, {epoch} epoch", summary(us, "listed", epoch)[:, 0])
    small = [u for u in us if flag.loc[u, "pass8"] and flag.loc[u, "pass12"]]
    if len(small) < len(us):
        line(f"(a) listed, the {len(small)} that pass on 8 features", summary(small, "listed")[:, 0])
    if target == "X":
        for u in us:
            line(f"(a) listed, five units, no {u[0]}", summary([v for v in us if v != u], "listed")[:, 0])
#%% md
@@R:latency@@

## results-latency-variability

> The latency variability of antidromic spikes was 0.078 +/- 0.035 ms in HVCX neurons and 0.072 +/- 0.027
> ms in HVCRA neurons (mean +/- SD).
#%% code claim:results-latency-variability
print("Expected (ms): HVCX 0.078 +/- 0.035 with an SD of 0.035 +/- 0.0035; HVCRA 0.072 +/- 0.027 with an SD of 0.027 +/- 0.0027\n")
goal = ((0.078, 0.035), (0.035, 0.0035), (0.072, 0.027), (0.027, 0.0027))
def vline(name, x, r):
    v = [x.mean(), x.std(ddof=1), r.mean(), r.std(ddof=1)]
    ok = [abs(a - b) <= c + 1e-9 for a, (b, c) in zip(v, goal)]
    print(f"  {name:28s} HVCX {v[0]:.4f} +/- {v[1]:.4f} (n{x.size}), HVCRA {v[2]:.4f} +/- {v[3]:.4f} (n{r.size}); match {ok};",
          f"means within 10%: {abs(v[0] / .078 - 1) <= .1}, {abs(v[2] / .072 - 1) <= .1}")
for reading in READINGS:
    vline(f"(a) {READINGS[reading]}", summary(ident["X"], reading)[:, 1], summary(ident["RA"], reading)[:, 1])
for epoch in ("begin", "end"):
    vline(f"(b) listed, {epoch}", summary(ident["X"], "listed", epoch)[:, 1], summary(ident["RA"], "listed", epoch)[:, 1])
sds = {(r["session"], r["tet"], r["clu"]): r["sd_us"] / 1000 for r in table}
vline("README values, for reference", *(np.array([sds[u] for u in ident[t]]) for t in ("X", "RA")))
#%% md
@@R:variability@@

## fig6ab-hvcra-cluster-isolated

> An antidromically identified HVCRA unit is well isolated from noise and from the other units of its
> tetrode, with an L-ratio of 0.001 and an isolation distance of 120.9 (bird R-161, 150 days).

The unit is T3C2 of session 7327, that of Fig. 5: its deposited spontaneous spikes number 274, as in Fig. 6C.
#%% code claim:fig6ab-hvcra-cluster-isolated
t = data["7327"]["tets"][3]
member = np.isin(t["event_times"], t["clusters"][2])
waves = hvc.read_mat("7327", t["files"]["twv.mat"], ["wvt"])["wvt"]
sets = {"(a) 12 features, component of the waveforms as recorded": hvc.paper_features(waves, False),
        "(b) 12 features, waveforms divided by their energy": hvc.paper_features(waves, True),
        "    12 features as deposited (*.fd)": t["features"]}
print(f"{member.sum()} spikes in the cluster, {(~member).sum()} other events. Expected L-ratio 0.001 (0.0005 to 0.0015), isolation distance 120.9 (108.81 to 132.99)")
for name, F in sets.items():
    L, I = hvc.quality(F, member)
    print(f"  {name:58s} L-ratio {L:.5f}, isolation distance {I:.1f}; both match: {abs(L - .001) <= .0005 and abs(I - 120.9) <= 12.09}; passes the cut-offs: {L < .1 and I > 16}")
print("Variants, which do not decide the outcome:")
for name, kinds in (("energy and component (8)", (0, 2)), ("energy and derivative (8)", (0, 1)), ("derivative and component (8)", (1, 2)), ("energy (4)", (0,)), ("component (4)", (2,))):
    L, I = hvc.quality(pick(t["features"], kinds), member)
    print(f"  {name:30s} L-ratio {L:.5f}, isolation distance {I:.2f}")
#%% md
@@R:fig6ab@@

## fig6c-waveforms-similar

> Antidromic and spontaneous waveforms of the identified unit are very similar, with a slight
> difference, the initial segment spike, seen in the antidromic waveforms.
#%% code claim:fig6c-waveforms-similar
x = t["clusters"][2]
rel = (x[:, None] - t["stim"][None]) / FS * 1000
groups = {"antidromic": (np.abs(rel - m) <= 1.6).any(1), "collided": ((rel < 0) & (rel > -2)).any(1) & ~((rel < -1.75) & (rel > -2)).any(1),
          "spontaneous": np.isin(x, t["authors_spont"][2])}
driven = ((rel > 1) & (rel < 15)).any(1)
print("Spikes found (Fig. 6C prints 53, 30 and 274):", {k: int(v.sum()) for k, v in groups.items()}, "; all spikes 1 to 15 ms after a stimulus:", driven.sum())
long = hvc.read_mat("7327", t["files"]["twvlong.mat"], ["swvt"])["swvt"][member] * 1000
colours = {"antidromic": "tab:pink", "collided": "tab:blue", "spontaneous": "black"}
fig, axes = plt.subplots(2, 4, figsize=(13, 6))
medians, rng = {}, np.random.default_rng(hvc.seed("fig6c-waveforms-similar"))
for g, mask in groups.items():
    w = long[mask]
    w = w - np.median(w[:, :, :6], axis=2, keepdims=True)
    medians[g] = np.median(w, 0)
    for c in range(4):
        cut = 40 if g == "collided" else 64            # a collided waveform runs into the artefact
        axes[0, c].plot(np.arange(cut) / FS * 1000, w[:, c, :cut].T, color=colours[g], lw=0.15, alpha=0.3)
        axes[0, c].plot(np.arange(cut) / FS * 1000, medians[g][c, :cut], color=colours[g], lw=2, label=g)
        axes[1, c].plot(np.arange(22) / FS * 1000, medians[g][c, :22], color=colours[g], lw=2)
        axes[1, c].set(ylim=(-45, 25), xlabel="ms")
        axes[0, c].set(title=f"channel {c + 1}", ylim=(-180, 120))
axes[0, 0].legend(frameon=False)
axes[0, 0].set_ylabel("mV, amplified")
axes[1, 0].set_ylabel("before the peak, enlarged")
plt.show()
for c in range(4):
    print(f"channel {c + 1}:", "; ".join(f"{g} trough {v[c, :40].min():.0f} at {v[c, :40].argmin() / FS * 1000:.2f} ms, peak {v[c, :40].max():.0f} at {v[c, :40].argmax() / FS * 1000:.2f} ms" for g, v in medians.items()))
print("order of channels by trough:", {g: (np.argsort(v[:, :40].min(1)) + 1).tolist() for g, v in medians.items()})
print("correlation with the spontaneous median (first 40 points, four channels):", {g: round(np.corrcoef(v[:, :40].ravel(), medians['spontaneous'][:, :40].ravel())[0, 1], 3) for g, v in medians.items()})
print("\nMean of samples 6 to 10 (0.27 to 0.45 ms, before the trough), median over spikes and 95% bootstrap interval (mV):")
for g, mask in groups.items():
    w = long[mask]
    v = (w - np.median(w[:, :, :6], axis=2, keepdims=True))[:, :, 6:11].mean(2)
    ci = np.quantile([np.median(v[rng.integers(0, len(v), len(v))], 0) for _ in range(1000)], [.025, .975], axis=0)
    print(f"   {g:12s}", "; ".join(f"ch{c + 1} {np.median(v[:, c]):.1f} ({ci[0, c]:.1f} to {ci[1, c]:.1f})" for c in range(4)))
#%% md
@@R:fig6c@@

## fig6d-coclustering

> Antidromic, collided and spontaneous spikes of the unit fall in one cluster, which allows its spontaneous
> spikes to be assigned to an identified projection neuron.
#%% code claim:fig6d-coclustering
L, I = hvc.quality(t["features"], member)
print(f"The cluster that holds all three groups: violations {hvc.violations(x):.2f}%")
for name, F in sets.items():
    print("   ", name.strip(), "L-ratio %.5f, isolation distance %.1f" % hvc.quality(F, member))
three = t["features"][:, [0, 1, 4]]                     # energy of channels 1 and 2, derivative of channel 1
inside = three[member]
sp = inside[groups["spontaneous"]]
inv = np.linalg.inv(np.cov(sp.T))
dist = lambda y: np.sqrt(np.einsum("ij,jk,ik->i", y - sp.mean(0), inv, y - sp.mean(0)))
edge = dist(sp).max()
rest = three[~member]
print(f"\nMahalanobis distance from the spontaneous spikes in the three dimensions of Fig. 6D (their own maximum {edge:.1f}):")
for name, y in (("antidromic", inside[groups["antidromic"]]), ("collided", inside[groups["collided"]]), ("spontaneous", sp), ("other events", rest)):
    v = dist(y)
    print(f"   {name:12s} n {len(y):5d}, median {np.median(v):5.2f}, 5th to 95th percentile {np.percentile(v, 5):.2f} to {np.percentile(v, 95):.2f}, within the spontaneous maximum {np.mean(v <= edge):.1%}")
lo, hi = sp.min(0), sp.max(0)
print("   within the range of the spontaneous spikes on each axis:", {k: f"{np.mean(((inside[groups[k]] >= lo) & (inside[groups[k]] <= hi)).all(1)):.0%}" for k in ("antidromic", "collided")})
got, first, _ = lat[FIG5]
print(f"\nStimuli outside collisions with a spike of the cluster at the antidromic latency: {np.isfinite(got['band']).sum()} of {first.size}")
miss = stim[before > 2][np.isnan(got["band"])] if (before > 2).sum() == first.size else []
ev = t["event_times"]
print("In the others, the tetrode's events within 1.6 ms of that latency, by cluster:",
      [[next((k for k, v in t["clusters"].items() if e in v), "unsorted") for e in ev[np.abs((ev - s0) / FS * 1000 - m) <= 1.6]] for s0 in miss])

fig = plt.figure(figsize=(6.5, 5))
ax = fig.add_subplot(projection="3d")
ax.scatter(*rest[::4, [2, 0, 1]].T, s=1, color="0.7")
for g in ("spontaneous", "collided", "antidromic"):
    ax.scatter(*inside[groups[g]][:, [2, 0, 1]].T, s=6, color=colours[g], label=g)
ax.set(xlabel="derivative, ch. 1", ylabel="energy, ch. 1", zlabel="energy, ch. 2")
ax.legend(frameon=False)
plt.show()
print("one in four of the other events is drawn; axes cover all points:", three.min(0).round().tolist(), "to", three.max(0).round().tolist())
#%% md
@@R:fig6d@@

## fig7-three-hvcx-simultaneous

> Three HVCX neurons, two of them on the same tetrode, were identified in one session (bird O-37, 49 days)
> with antidromic latencies of 9.47, 10.85 and 6.68 ms, and were active together in a population burst.
#%% code claim:fig7-three-hvcx-simultaneous
three_x = [("6216", 2, 5), ("6216", 2, 6), ("6216", 3, 4)]
print("bird", bird[FIG7], "age", age[FIG7])
for u, e in zip(three_x, (9.47, 10.85, 6.68)):
    v = {f"{READINGS[k]}{'' if ep is None else ' ' + ep}": round(float(summary([u], k, ep)[0, 0]), 2) for k in READINGS for ep in ((None, "begin", "end") if k == "listed" else (None,))}
    row = q[(q.session == FIG7) & (q.tet == u[1]) & (q.clu == u[2])].iloc[0]
    print(f"  T{u[1]}C{u[2]} expected {e} ms: {v}; all within 10%: {all(abs(a / e - 1) <= .1 for a in v.values())}; variability {summary([u], 'listed')[0, 1] * 1000:.0f} us;",
          f"L-ratio {row.L12:.3f}, isolation distance {row.ID12:.0f}, violations {row.viol:.2f}% of {row.spikes} spikes")
sp7 = hvc.spontaneous(data[FIG7])
sets7 = [sp7[u[1:]] for u in three_x]
found = []
for x0 in np.concatenate(sets7):                       # windows of 1.2 s that start at a spike of one of the three
    if all(np.searchsorted(v, x0 + 1.2) > np.searchsorted(v, x0) for v in sets7):
        found.append((sum(np.searchsorted(v, x0 + 1.2) > np.searchsorted(v, x0) for v in sp7.values()), round(float(x0), 2)))
print(f"spikes between stimulation epochs: {[v.size for v in sets7]}; windows of 1.2 s with all three active: {len(found)};",
      f"most units active in one: {max(found)[0]} of {len(sp7)}, at {max(found)[1]} s; fewest {min(found)[0]}")
#%% md
@@R:fig7@@

## fig9ab-active-in-population-bursts

> Both HVCX and HVCRA units fire within population bursts of HVC under anesthesia (example rasters from two
> animals).

A window is at most 100 ms and holds the projection unit and other units on at least three of the four
tetrodes (claims file). Three HVCRA sessions have clusters on two tetrodes only and cannot meet it.
#%% code claim:fig9ab-active-in-population-bursts
SEEDS = [0, 1000, 2000, 3000, 4000]
rows, has = [], {k: {"X": set(), "RA": set()} for k in SEEDS}
for target in ("X", "RA"):
    for u in ident[target]:
        d = data[u[0]]
        sp, free = hvc.spontaneous(d), hvc.stim_free(d)
        n = hvc.population_windows(sp[u[1:]], u[1:], sp)
        shuffled = []
        for k in SEEDS:
            rng = np.random.default_rng(hvc.seed("fig9ab-active-in-population-bursts") + k + int(u[0]))
            shuffled.append(hvc.population_windows(hvc.shuffle_isi(sp[u[1:]], free, rng), u[1:], sp))
        rows.append(dict(target=target, session=u[0], bird=bird[u[0]], tetrodes=len(d["tets"]), spikes=sp[u[1:]].size, in_windows=n,
                         percent=round(100 * n / sp[u[1:]].size, 1), shuffled_own_seed=shuffled[0], shuffled_range=f"{min(shuffled)} to {max(shuffled)}"))
r9 = pd.DataFrame(rows)
print(r9.to_string(index=False))
some = r9[r9.in_windows > 0]
print("birds with such windows: HVCX", sorted(set(some[some.target == "X"].bird)), "; HVCRA", sorted(set(some[some.target == "RA"].bird)))
#%% md
@@R:fig9ab@@

## fig9c, fig9d and fig9cd: conditional probabilities

> HVCX units are more likely to fire within 5 ms of a spike of another HVC unit than expected from spike trains
> with shuffled interspike intervals (86 pairs).

> HVCRA units are more likely to fire within 5 ms of a spike of another HVC unit than expected from spike
> trains with shuffled interspike intervals (43 pairs).

> The typical conditional probability of a projection unit firing within 5 ms of another unit is about 0.034
> for HVCX and 0.027 for HVCRA, against about 0.008 and 0.006 after shuffling.

Readings: the probability is (a) the fraction of the other unit's spikes with a projection spike within 5 ms,
or (b) projection spikes in the windows per spike of the other unit. The shuffled train is (i) the projection
unit's or (ii) the other unit's. The shuffle is (1) single or (2) the mean of 100. Intervals are shuffled
within each stimulus-free stretch.
#%% code
def pairs_of(target, seed, choose=lambda s, u: True, longest=False, n_shuffle=100, sample=None):
    rng, out = np.random.default_rng(seed), []
    for u in (sample or ident[target]):
        d = data[u[0]]
        sp, free = hvc.spontaneous(d, longest), hvc.stim_free(d, longest)
        p = sp[u[1:]]
        for v, o in sp.items():
            if v == u[1:] or not choose(u[0], v):
                continue
            sh = np.array([[hvc.conditional(hvc.shuffle_isi(p, free, rng), o), hvc.conditional(p, hvc.shuffle_isi(o, free, rng))] for _ in range(n_shuffle)])
            out.append(dict(session=u[0], unit=v, rec=np.array(hvc.conditional(p, o)), one=sh[0], many=sh.mean(0)))
    return out


def readings_of(pairs):
    pairs = [p for p in pairs if np.isfinite(p["rec"]).all()]
    for j, a in enumerate("ab"):
        for i, tr in enumerate(("i", "ii")):
            for k, nm in (("one", "1"), ("many", "2")):
                rec, sh = np.array([p["rec"][j] for p in pairs]), np.array([p[k][i, j] for p in pairs])
                yield f"({a})({tr})({nm})", rec, sh, wilcoxon(rec, sh).pvalue


def report(claim, target, bound):
    verdict = []
    for k in SEEDS:
        pairs = pairs_of(target, hvc.seed(claim) + k)
        res = list(readings_of(pairs))
        ok = [p < 0.05 and np.median(r) > np.median(s) for _, r, s, p in res]
        verdict.append(all(ok))
        if k == 0:
            keep = pairs
            print(f"HVC{target}: {len(pairs)} pairs; other units with no spike: {sum(~np.isfinite(p['rec']).all() for p in pairs)}; the paper has P < {bound:.1e}")
            for (n, r, s, p), good in zip(res, ok):
                print(f"   {n:11s} median recorded {np.median(r):.4f}, shuffled {np.median(s):.4f}; recorded higher in {np.sum(r > s)} of {r.size} pairs; P = {p:.2g} (below the paper's bound: {p < bound}); holds: {good}")
        else:
            print(f"   seed + {k}: P from {min(p for *_, p in res):.1e} to {max(p for *_, p in res):.1e}, holds in {sum(ok)} of {len(ok)} readings")
    print("   all readings hold, by seed:", verdict)
    by = {}
    for p in keep:
        by.setdefault(p["session"], []).append((p["rec"][0], p["many"][0, 0]))
    print("   by session, reading (a)(i)(2), pairs / median recorded / median shuffled / recorded higher:")
    for s, v in by.items():
        v = np.array(v)
        print(f"      {s} {bird[s]:6s} {len(v):3d} {np.median(v[:, 0]):.4f} {np.median(v[:, 1]):.4f} {np.sum(v[:, 0] > v[:, 1])}")
    return keep


def variants(claim, target):
    good = {(r.session, r.tet, r.clu) for r in main[main.pass12].itertuples()}
    seed = hvc.seed(claim)
    todo = {"longest stimulus-free stretch only": dict(longest=True), "other units that pass on 12 features": dict(choose=lambda s, v: (s, *v) in good)}
    if target == "X":
        todo["without 6293 T3C1 (fails on 8 features)"] = dict(sample=[u for u in ident["X"] if u[0] != "6293"])
        todo["late adult sessions added"] = dict(sample=ident["X"] + [(r["session"], r["tet"], r["clu"]) for r in ok])
    for name, kw in todo.items():
        res = {n: (r, s, p) for n, r, s, p in readings_of(pairs_of(target, seed, n_shuffle=20, **kw))}
        r, s, p = res["(a)(i)(2)"]
        print(f"   variant, {name}: {r.size} pairs, median {np.median(r):.4f} against {np.median(s):.4f}, P = {p:.1e} (20 shuffles); holds in {sum(p < .05 and np.median(r) > np.median(s) for r, s, p in res.values())} of 8 readings")
#%% code claim:fig9c-hvcx-conditional-probability
pairs_x = report("fig9c-hvcx-conditional-probability", "X", 1.5e-6)
variants("fig9c-hvcx-conditional-probability", "X")
#%% md
@@R:fig9c@@
#%% code claim:fig9d-hvcra-conditional-probability
pairs_ra = report("fig9d-hvcra-conditional-probability", "RA", 2.1e-7)
variants("fig9d-hvcra-conditional-probability", "RA")
#%% md
@@R:fig9d@@
#%% code claim:fig9cd-probability-values
goal = (("HVCX recorded", .034, .0034), ("HVCX shuffled", .008, .001), ("HVCRA recorded", .027, .0027), ("HVCRA shuffled", .006, .001))
print("Expected:", "; ".join(f"{n} {v} +/- {t}" for n, v, t in goal), "\n")
for k in SEEDS:
    base = hvc.seed("fig9cd-probability-values") + k
    X, R = pairs_of("X", base), pairs_of("RA", base + 1)
    n_all = {"median": 0, "mean": 0}
    for (n, a, b, _), (_, c, e, _) in zip(readings_of(X), readings_of(R)):
        for stat, f in (("median", np.median), ("mean", np.mean)):
            v = [f(a), f(b), f(c), f(e)]
            hits = [abs(x - y) <= z for x, (_, y, z) in zip(v, goal)]
            n_all[stat] += all(hits)
            if k == 0:
                print(f"  {n:11s} {stat:6s}", " ".join(f"{x:.4f}{'*' if h else ' '}" for x, h in zip(v, hits)),
                      f"  upper quartile recorded {np.quantile(a, .75):.3f}, {np.quantile(c, .75):.3f}; mean + SD {a.mean() + a.std(ddof=1):.3f}, {c.mean() + c.std(ddof=1):.3f}" if stat == "median" else "")
    print(f"seed + {k}: readings in which all four values match: {n_all}")
print("(* within tolerance. The paper's upper lines are at about 0.118 and 0.112.)")
#%% md
@@R:fig9cd@@

## Claims that cannot be tested

- **results-antidromic-yield** needs all 41 implanted birds. The data set holds only sessions with an
  identified unit, from @@NBIRDS@@ birds. Blocked: data missing.
- **fig8-unit-prefers-bos** and **fig8-hvcx-precise-to-bos** need the playback session of bird R-493.
  It is not in the data set, whose documentation says that no auditory stimuli were presented in these
  sessions. Blocked: data missing.

## Summary

@@SUMMARY@@
#%% code
print(f"notebook run in {(time.time() - began) / 60:.1f} minutes")
EOF
sed -i 's/\*\*results-antidromic-yield\*\*/`results-antidromic-yield`/; s/\*\*fig8-unit-prefers-bos\*\*/`fig8-unit-prefers-bos`/; s/\*\*fig8-hvcx-precise-to-bos\*\*/`fig8-hvcx-precise-to-bos`/' $TMPDIR/w/nb1.txt
cd entries/day-2011 && $TMPDIR/v/bin/python $TMPDIR/w/build.py $TMPDIR/w/nb1.txt $TMPDIR/w/dev.ipynb && uv pip install -q --python $TMPDIR/v/bin/python nbconvert ipykernel && cp hvc.py $TMPDIR/w/ && cd $TMPDIR/w && time timeout 1500 $TMPDIR/v/bin/jupyter nbconvert --to notebook --execute --allow-errors dev.ipynb --output devx.ipynb 2>&1 | tail -3; cat > show.py <<'E'
import nbformat,sys,re
n=nbformat.read(sys.argv[1],4)
for c in n.cells:
    if c.cell_type=='code':
        print('=====',c.metadata.get('tags'))
        for o in c.outputs:
            if o.output_type=='stream': print(o.text)
            elif o.output_type=='error': print('ERROR',o.ename,o.evalue,'\n'.join(o.traceback)[-1500:])
E
$TMPDIR/v/bin/python show.py devx.ipynb > out.txt; wc out.txt; grep -n ERROR out.txt
```

```
[NbConvertApp] Converting notebook dev.ipynb to notebook
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
[NbConvertApp] Writing 124828 bytes to devx.ipynb

real	0m46.926s
user	0m13.560s
sys	0m3.134s
  345  2358 29465 out.txt
2:ERROR RuntimeError generator raised StopIteration ;28;01mfor[39;00m s [38;5;28;01min[39;00m adult [38;5;28;01mif[39;00m str(recorded[s]) <= hvc.PAPER_ACCEPTED]    [38;5;66;03m# the paper can hold these[39;00m
12:ERROR NameError name 'data' is not defined [31m---------------------------------------------------------------------------[39m
23:ERROR NameError name 'early' is not defined [31m---------------------------------------------------------------------------[39m
34:ERROR NameError name 'SAMPLE' is not defined [31m---------------------------------------------------------------------------[39m
45:ERROR NameError name 'data' is not defined [31m---------------------------------------------------------------------------[39m
59:ERROR NameError name 'data' is not defined [31m---------------------------------------------------------------------------[39m
73:ERROR NameError name 'data' is not defined [31m---------------------------------------------------------------------------[39m
85:ERROR NameError name 'data' is not defined [31m---------------------------------------------------------------------------[39m
95:ERROR NameError name 'data' is not defined [31m---------------------------------------------------------------------------[39m
109:ERROR NameError name 'SAMPLE' is not defined [31m---------------------------------------------------------------------------[39m
123:ERROR NameError name 'main' is not defined [31m---------------------------------------------------------------------------
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; python3 - <<'E'
import json,re
L=json.load(open('ls.json'))
for k,v in L.items():
    if 'dult' not in k: continue
    n=[x[0] for x in v if 'MACOSX' not in x[0]]
    for d in sorted({x.rsplit('/',1)[0] for x in n if re.search(r'_Tet\d/stimtimes\.mat$',x)}):
        f=[x.rsplit('/',1)[1] for x in n if x.rsplit('/',1)[0]==d and '.fd' in x]
        for kind in('energy','energyD1','wavePC1'):
            m=[x for x in f if x.endswith(f'_{kind}.fd')]
            if len(m)!=1: print(d,kind,m,f)
E
```

```
6803_O897_120111_Adult6803_X/dir7348386803_CluRun1_Tet2 energy [] ['t7348386803-2.fd', 't7348386803-2_Energy.fd', 't7348386803-2_EnergyD1.fd', 't7348386803-2_WavePC1.fd']
6803_O897_120111_Adult6803_X/dir7348386803_CluRun1_Tet2 energyD1 [] ['t7348386803-2.fd', 't7348386803-2_Energy.fd', 't7348386803-2_EnergyD1.fd', 't7348386803-2_WavePC1.fd']
6803_O897_120111_Adult6803_X/dir7348386803_CluRun1_Tet2 wavePC1 [] ['t7348386803-2.fd', 't7348386803-2_Energy.fd', 't7348386803-2_EnergyD1.fd', 't7348386803-2_WavePC1.fd']
6803_O897_120111_Adult6803_X/dir7348386803_CluRun1_Tet3 energy [] ['t7348386803-3.fd', 't7348386803-3_Energy.fd', 't7348386803-3_EnergyD1.fd', 't7348386803-3_WavePC1.fd']
6803_O897_120111_Adult6803_X/dir7348386803_CluRun1_Tet3 energyD1 [] ['t7348386803-3.fd', 't7348386803-3_Energy.fd', 't7348386803-3_EnergyD1.fd', 't7348386803-3_WavePC1.fd']
6803_O897_120111_Adult6803_X/dir7348386803_CluRun1_Tet3 wavePC1 [] ['t7348386803-3.fd', 't7348386803-3_Energy.fd', 't7348386803-3_EnergyD1.fd', 't7348386803-3_WavePC1.fd']
6803_O897_120111_Adult6803_X/dir7348386803_CluRun1_Tet4 energy [] ['t7348386803-4.fd', 't7348386803-4_Energy.fd', 't7348386803-4_EnergyD1.fd', 't7348386803-4_WavePC1.fd']
6803_O897_120111_Adult6803_X/dir7348386803_CluRun1_Tet4 energyD1 [] ['t7348386803-4.fd', 't7348386803-4_Energy.fd', 't7348386803-4_EnergyD1.fd', 't7348386803-4_WavePC1.fd']
6803_O897_120111_Adult6803_X/dir7348386803_CluRun1_Tet4 wavePC1 [] ['t7348386803-4.fd', 't7348386803-4_Energy.fd', 't7348386803-4_EnergyD1.fd', 't7348386803-4_WavePC1.fd']
8588_O248_121610_Adult8588RApair/dir734488588_CluRun1_Tet1 energy ['t734488588-1.fet_energy.fd', 't734488588-1_energy.fd'] ['t734488588-1.fd', 't734488588-1.fet.fd', 't734488588-1.fet_energy.fd', 't734488588-1.fet_energyD1.fd', 't734488588-1.fet_wavePC1.fd', 't734488588-1_energy.fd', 't734488588-1_energyD1.fd', 't734488588-1_wavePC1.fd']
8588_O248_121610_Adult8588RApair/dir734488588_CluRun1_Tet1 energyD1 ['t734488588-1.fet_energyD1.fd', 't734488588
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
p='entries/day-2011/hvc.py'; s=open(p).read()
s=s.replace('''if f.endswith(f"_{kind}.fd")))''','''if re.search(rf"-\\d_{kind}\\.fd$", f, re.I)))''')
open(p,'w').write(s)
E
cat > $TMPDIR/w/dev.sh <<'E'
cd $TMPDIR/w && cp $OLDPWD/entries/day-2011/hvc.py . 
sed -e 's|^data = hvc.load_many(.*|import pickle,os\nif os.path.exists("cd.pkl"): data=pickle.load(open("cd.pkl","rb"))\nelse:\n    data = hvc.load_many(sorted(keys), with_features=adult + [FIG7]); pickle.dump(data,open("cd.pkl","wb"))|' -e 's|^    passes = dict(zip.*|    passes = pickle.load(open("cp.pkl","rb")) if os.path.exists("cp.pkl") else dict(zip(SAMPLE, pool.map(one_pass, SAMPLE)))\n    os.path.exists("cp.pkl") or pickle.dump(passes,open("cp.pkl","wb"))|' nb1.txt > nbd.txt
$TMPDIR/v/bin/python build.py nbd.txt dev.ipynb && timeout 1200 $TMPDIR/v/bin/jupyter nbconvert --to notebook --execute --allow-errors dev.ipynb --output devx.ipynb >/dev/null 2>&1; $TMPDIR/v/bin/python show.py devx.ipynb > out.txt; wc out.txt; grep -n ERROR out.txt
E
time bash $TMPDIR/w/dev.sh; date -u
```

```
520  6179 43651 out.txt

real	3m50.858s
user	2m59.469s
sys	0m19.841s
Tue Dec 22 22:07:54 UTC 2026
```

**Agent**

The whole notebook ran without errors in under four minutes. Reading the outputs now.

**Agent calls Bash**

```bash
sed -n 1,75p $TMPDIR/w/out.txt | grep -v '^[0-9a-f]\{32\}';
```

```
===== None
29 sessions, 17 of adults over 130 days, loaded in 39 s

===== ['sanity']
session  bird  age   recorded  minutes  clustered_to_s tetrodes  units           identified  stimuli  stim_free_s  stretches
   1636 R-951   66 2011-10-15     15.7             900     1234     30        X:T2C7 X:T3C6       63          693          1
   1649  R-25  336 2010-02-02     18.5            1080      234      5              RA:T4C2       50          832          6
   5804 O-181   51 2009-08-26     12.5             720     1234     23               X:T3C7       80          538          1
   5846 O-491  264 2011-09-29     24.7            1440     1234     16 X:T1C2 X:T3C3 X:T3C4      161          958          4
   6015 O-173   58 2009-09-07     12.5             720     1234     13               X:T3C3       37          624          1
   6035 O-375   61 2010-05-25     16.8             960     1234     26               X:T2C1      128          632          1
   6077 O-379   54 2010-05-14     16.5             960     1234     20               X:T4C1      133          503          5
   6091 O-408  155 2011-01-18     17.0             960     1234     14               X:T3C3       40          864          1
   6216 O-037   49 2009-03-11     13.2             780     1234     21 X:T2C6 X:T2C5 X:T3C4       77          598          2
   6293 O-236  139 2010-12-14     20.3            1200     1234     17       RA:T2C1 X:T3C1       81          974          2
   6399 O-365  155 2010-08-19     16.7             960     1234     21               X:T2C8      124          630          1
   6442 O-173   58 2009-09-07      8.2             480     1234     18        X:T1C1 X:T3C2       35            1          1
   6644 R-161  150 2010-01-15     10.3             600       34      7              RA:T4C1       57          501          1
   6693 O-834  233 2011-09-22     21.2            1260      234      8               X:T4C1      118         1002          1
   6722 O-310   55 2010-01-25    120.0  
[... 25 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '76,290p' $TMPDIR/w/out.txt
```

```
a66c7c1e0f0275f23cde99bcab0c7df8  CONDITIONS.txt
eeb8f1ebc3bfcc97c94732ffea4d1d4d  README.txt
618ed6d5d3276968a41f6daeb280635b  Toolbox.zip
1d543806d022423745b8409745aaedad  crcns-am1-data-description.docx
8d10e5f042f00dd94af79dbe77d06725  crcns-am1-data-description.pdf
e15fa294eefbc0415cffd7495474c405  filelist.txt


===== None
13 raw recordings streamed in 115 s

===== ['sanity']
Onset of the stimulus artefact in the raw trace, relative to the deposited stimulus time:
session  samples_read  samples_stated  events_checked  min_r_stored_vs_raw  stimuli  artefact_V  onset_median_ms  onset_min_ms  onset_max_ms
   1649      24475637        24475637              40                  1.0       50        2.11            -0.14         -0.18         -0.09
   6091      22491127        22491127              40                  1.0       40        2.11            -0.16         -0.18         -0.14
   6293      26900401        26900401              40                  1.0       81        2.11            -0.14         -0.45         -0.05
   6399      22050807        22050807              40                  1.0      124        2.11            -0.14         -0.18         -0.05
   6644      13672440        13672440              40                  1.0       57        2.11            -0.82         -1.50         -0.09
   6741      16537591        16537591              40                  1.0       48        2.11            -0.18         -0.82          0.00
[... 195 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '291,520p' $TMPDIR/w/out.txt
```

```
artefact (a) both epochs : 8.245 ms, 121 us, spike in 49 of 52 stimuli
  artefact (b) begin only  : 8.200 ms, 110 us, spike in 27 of 29 stimuli
  artefact (b) end only    : 8.299 ms, 112 us, spike in 22 of 23 stimuli
The authors' list holds 53 spikes, 4 of them at [5.44 5.76 6.17 6.3 ] ms, all in collision trials; with them the mean is 7.93 ms and the SD 598 us

===== ['claim:fig5b-collision']
Spike to artefact, trials with a spike in the 3 ms before it (ms: trials): {1.41: 2, 1.45: 19, 1.5: 10, 1.54: 1}

collision trials = spike at most 1.5 ms before the artefact: 31; other trials without a spike in the 2 ms before: 52
   (a) +/- 1.6 ms (6.49 to 9.69 ms): antidromic spike in 0 of 31 collision trials, 49 of 52 others
   (b) +/- 3 SD   (7.73 to 8.45 ms): antidromic spike in 0 of 31 collision trials, 49 of 52 others

collision trials = at most 1.5 ms before the deposited stimulus time: 1; other trials without a spike in the 2 ms before: 52
   (a) +/- 1.6 ms (6.49 to 9.69 ms): antidromic spike in 0 of 1 collision trials, 49 of 52 others
   (b) +/- 3 SD   (7.73 to 8.45 ms): antidromic spike in 0 of 1 collision trials, 49 of 52 others

collision trials = all trials with a triggering spike (up to 2 ms): 32; other trials without a spike in the 2 ms before: 52
   (a) +/- 1.6 ms (6.49 to 9.69 ms): antidromic spike in 0 of 32 collision trials, 49 of 52 others
   (b) +/- 3 SD   (7.73 to 8.45 ms): antidromic spike in 0 of 32 collision trials, 49 of 52 others

[... 210 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/g1.py <<'E'
import pickle,os,sys; sys.path.insert(0,'entries/day-2011'); import hvc,numpy as np
from collections import defaultdict
T=os.environ['TMPDIR']+'/w/'; data=pickle.load(open(T+'cd.pkl','rb')); g=defaultdict(list)
for s,d in data.items(): g[next(iter(d['tets'].values()))['n_samples']].append(s)
dup=[v for v in g.values() if len(v)>1]; print(dup)
for v in dup:
    a,b=v; print([hvc.zip_keys()[x] for x in v],[data[x]['datenum'] for x in v],[data[x]['stim'][:4]/22050 for x in v],[[len(t['clusters'][k]) for t in data[x]['tets'].values() for k in sorted(t['clusters'])] for x in v])
    for x in v:
        n=next(n for n in hvc.members(x) if '/data' in n); i=hvc.open_zip(x).getinfo(n); print(n,i.CRC,i.file_size)
# events coincidence across all pairs of sessions
S=list(data); ev={s:np.unique(np.concatenate([x for _,x in hvc.units(data[s])])) for s in S}
print(sorted(((len(np.intersect1d(ev[a],ev[b]))/min(len(ev[a]),len(ev[b])),a,b) for i,a in enumerate(S) for b in S[i+1:]),reverse=True)[:4])
print('6442',data['6442']['stim']/22050)
t=data['7327']['tets'][3]; m=np.isin(t['event_times'],t['clusters'][2]); X=t['features'][:,[0,1,4]]; x=t['clusters'][2]; rel=(x[:,None]-t['stim'][None])/22.05
an=(abs(rel-8.09)<1.6).any(1); sp=np.isin(x,t['authors_spont'][2]); N=X[~m]; ic=np.linalg.inv(np.cov(N.T)); f=lambda y:np.sqrt(np.einsum('ij,jk,ik->i',y-N.mean(0),ic,y-N.mean(0)))
for n,y in (('noise',N),('sp',X[m][sp]),('an',X[m][an])): print(n,np.percentile(f(y),[0,5,50,95,100]).round(1), np.median(y,0).round(0), y.min(0).round(),y.max(0).round())
E
$TMPDIR/v/bin/python $TMPDIR/w/g1.py; cat > $TMPDIR/w/img.py <<'E'
import nbformat,base64,sys
n=nbformat.read('devx.ipynb',4);k=0
for c in n.cells:
    for o in c.get('outputs',[]):
        if 'image/png' in o.get('data',{}): open(f'im{k}.png','wb').write(base64.b64decode(o.data['image/png'])); print(k,c.metadata.tags); k+=1
E
cd $TMPDIR/w && $TMPDIR/v/bin/python img.py; $TMPDIR/v/bin/python -c "
import matplotlib.pyplot as p,matplotlib; f,a=p.subplots(2,2,figsize=(20,13))
for i,x in enumerate(a.flat): x.imshow(p.imread(f'im{i}.png'));x.axis('off')
p.tight_layout();p.savefig('all.png',dpi=60)"
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/all.png"
}
```

```
[['5804', '6741'], ['6035', '6978', '7327']]
['am-1/5804_O181_082609_Juvenile5804_X.zip', 'am-1/6741_O86_121709_Adult6741_X.zip'] [734011.5804186459, 734124.6741391782] [array([ 6.28535147,  8.28562358, 10.28589569, 12.2861678 ]), array([2.57401361, 4.57428571, 6.57387755, 8.57414966])] [[309, 218, 194, 323, 113, 354, 207, 953, 222, 431, 507, 598, 543, 260, 3450, 266, 7463, 7395, 3086, 3216, 179, 388, 109], [16235, 6069, 14224, 863, 1201, 3310, 3106, 1535, 188, 2538, 355]]
5804_O181_082609_Juvenile5804_X/data7340115804.txt 102663538 2117207266
6741_O86_121709_Adult6741_X/data7341246741.txt 1622911332 2117207267
Traceback (most recent call last):
  File "/tmp/claude-1001/w/g1.py", line 7, in <module>
    a,b=v; print([hvc.zip_keys()[x] for x in v],[data[x]['datenum'] for x in v],[data[x]['stim'][:4]/22050 for x in v],[[len(t['clusters'][k]) for t in data[x]['tets'].values() for k in sorted(t['clusters'])] for x in v])
    ^^^
ValueError: too many values to unpack (expected 2)
0 ['claim:fig4-hvcra-burst-captured']
1 ['claim:fig5b-collision']
2 ['claim:fig6c-waveforms-similar']
3 ['claim:fig6d-coclustering']
Shell cwd was reset to
```

Result: no output.

**Agent calls Bash**

```bash
cd  sed -i '/^for v in dup:/,/^        n=next/{/^    a,b=v/d}' $TMPDIR/w/g1.py; $TMPDIR/v/bin/python $TMPDIR/w/g1.py
```

```
[['5804', '6741'], ['6035', '6978', '7327']]
5804_O181_082609_Juvenile5804_X/data7340115804.txt 102663538 2117207266
6741_O86_121709_Adult6741_X/data7341246741.txt 1622911332 2117207267
6035_O375_052510_Juvenile6035_X/data7342836035.txt 2421905661 2851082674
6978_O375_052510_Juvenile6978_RAX/data7342836978.txt 2306433521 2851082674
7327_R161_011510_Adult7327_RA/data7341537327.txt 4052447498 2851082674
[(0.01564100176892282, '6077', '6803'), (0.015015439262144544, '6077', '6741'), (0.01481979273511831, '6077', '6644'), (0.014722284184697747, '6077', '6871')]
6442 [410.72820862 412.72848073 414.72875283 416.72902494 418.72929705
 420.72956916 422.72984127 424.73011338 426.73038549 428.7306576
 430.73092971 432.73120181 434.73147392 436.73174603 438.73201814
 440.73229025 442.73256236 444.73283447 446.73310658 448.73337868
 450.73365079 452.7339229  454.73419501 456.73446712 458.73473923
 460.73501134 462.73528345 464.73555556 466.73582766 468.73609977
 470.73637188 472.73664399 474.7369161  476.73718821 478.73746032]
noise [ 0.   0.2  0.7  1.8 26.3] [258. 597.  75.] [120. 399.  32.] [7697. 7663. 5069.]
sp [ 3.7  5.8  8.5 10.5 12.4] [487. 620. 246.] [389. 528. 154.] [586. 721. 277.]
an [ 9.5  9.9 11.9 14.1 15.2] [583. 628. 263.] [520. 537. 236.] [723. 694. 295.]
```

**Agent**

No recording is deposited twice; the shared sample counts have different checksums. I have everything for the conclusions, so I'm finalising the notebook text, README and attempt record.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/final.py <<'EOF'
import os,re
T=os.environ['TMPDIR']+'/w/'
p='entries/day-2011/hvc.py'; s=open(p).read()
s=s.replace('''    if not gaps:      # the closing epoch was not clustered: up to the end of the clustered part
        gaps = [(s[-1] + POST_STIM_S, sess["clustered_end"])]
''','''    if not gaps:      # one of the two epochs was not clustered: the longer side of the other one
        gaps = [max((0.0, s[0]), (s[-1] + POST_STIM_S, sess["clustered_end"]), key=lambda g: g[1] - g[0])]
''')
s=s.replace('- `MERGE_S`: stimulus times','''- `listed`, `three_sd`: which driven spikes a latency is taken over. The paper does not say; the
  notebook runs four readings and adopts the authors' own lists of trials (an assumption).
- `MERGE_S`: stimulus times''')
open(p,'w').write(s)
n=open(T+'nb1.txt').read()
def sub(a,b,c=1):
    global n
    assert a in n,a[:60]; n=n.replace(a,b)
sub('''print("Sample count per session is unique (no recording deposited twice):",
      len({(t["n_samples"]) for d in data.values() for t in list(d["tets"].values())[:1]}) == len(data))''',
'''raw_file = {s: next(i for i in hvc.open_zip(s).infolist() if re.search(r"/data[^/]*\\.txt$", i.filename)) for s in keys}
spikes_of = {s: np.unique(np.concatenate([x for _, x in hvc.units(d)])) for s, d in data.items()}
shared = max((np.intersect1d(spikes_of[a], spikes_of[b]).size / min(spikes_of[a].size, spikes_of[b].size), a, b)
             for a in spikes_of for b in spikes_of if a < b)
print("Raw files with the same checksum (a recording deposited twice):", len(keys) - len({i.CRC for i in raw_file.values()}),
      f"; largest share of spike times two sessions have in common: {shared[0]:.1%} ({shared[1]} and {shared[2]})")''')
sub('''((rel < 0) & (rel > -2)).any(1) & ~((rel < -1.75) & (rel > -2)).any(1)''','''((rel < 0) & (rel >= -1.75)).any(1)''')
sub('''print("Spikes found (Fig. 6C''','''print("Collided: within 1.75 ms before the deposited stimulus time; stimuli with a spike 1.75 to 2.5 ms before it:", int(((rel < -1.75) & (rel > -2.5)).any(0).sum()))
print("Spikes found (Fig. 6C''')
sub('''ax.scatter(*rest[::4, [2, 0, 1]].T, s=1, color="0.7")''','''limits = np.array([500, 1000, 1000])                    # the axes of Fig. 6D
near = rest[(rest[:, [2, 0, 1]] < limits).all(1)]
ax.scatter(*near[::4][:, [2, 0, 1]].T, s=1, color="0.7")''')
sub('''ax.set(xlabel="derivative, ch. 1", ylabel="energy, ch. 1", zlabel="energy, ch. 2")''','''ax.set(xlabel="derivative, ch. 1", ylabel="energy, ch. 1", zlabel="energy, ch. 2", xlim=(0, 500), ylim=(0, 1000), zlim=(0, 1000))''')
sub('''print("one in four of the other events is drawn; axes cover all points:", three.min(0).round().tolist(), "to", three.max(0).round().tolist())''','''print(f"one in four of the other events is drawn; {len(rest) - len(near)} of {len(rest)} other events and {(inside[:, [2, 0, 1]] >= limits).any(1).sum()} of the cluster's lie beyond the axes")''')
sub('''print("   within the range of the spontaneous''','''inv_n = np.linalg.inv(np.cov(near.T))
far = lambda y: np.median(np.sqrt(np.einsum("ij,jk,ik->i", y - near.mean(0), inv_n, y - near.mean(0))))
print("   median distance from the centre of the other events (in their own SDs):", {k: round(float(far(inside[groups[k]])), 1) for k in groups})
print("   within the range of the spontaneous''')
sub('ax.legend(loc="lower right", frameon=False)','ax.legend(loc="upper left", bbox_to_anchor=(0, -0.18), frameon=False)')
sub('"v", color="tab:red"','"v", ls="", color="tab:red"')
sub('match {ok}")\n    for reading','match {[bool(k) for k in ok]}")\n    for reading')
sub('match {ok};",','match {[bool(k) for k in ok]};",')
sub('sum(d and u for d, u in zip(v, use))','int(sum(d and u for d, u in zip(v, use)))')
sub('''g: round(np.corrcoef(''','''g: round(float(np.corrcoef('''); sub('''[0, 1], 3) for g, v in medians.items()})''','''[0, 1]), 3) for g, v in medians.items()})''')
sub('''print("(* within tolerance.''','''pr = [x for x in readings_of(pairs_of("X", hvc.seed("fig9cd-probability-values"))) if x[0] == "(b)(i)(2)"][0]
print(f"HVCX, reading (b)(i)(2), bars as mean with mean + SD: {pr[1].mean():.4f} to {pr[1].mean() + pr[1].std(ddof=1):.3f}, shuffled {pr[2].mean():.4f}")
print("(* within tolerance.''')

R={}
R['results-final-sample']='''**Result: partially reproduced, resting on an assumption.** On the twelve features the paper lists, with the authors' own
trials, 13 identified units meet the rules: 7 HVCRA, as reported, and 6 HVCX, one more than reported. They
come from 9 animals and 12 sessions, as reported. If the L-ratio is taken on energy and first component only, the HVCX of
session 6293 has an L-ratio of 0.103 and drops out, and all four counts match the paper (12, 5, 7 and 9). The paper does
not say which features enter the measure. The twelve it lists are adopted. The 8-feature reading would also take out the
9.9-ms unit that the paper's own latency range needs. With the 1.6-ms search window two units exceed 125 us, because
some of their stimulus times are marked late, and 11 remain.'''
R['results-units-and-sessions']='''**Result: partially reproduced, resting on an assumption.** 127 units pass the measured criteria, over 12 sessions and up to 21 per session, all
within tolerance of the paper's values. The smallest session has 4 passing units, not 5, under either feature set. The
clusters as the authors deposited them number 132 over 12 sessions, 5 to 21 per session, which matches all four values.
Three clusters that hold over half of their tetrode's events have no isolation distance and are counted as
passing it.'''
R['fig2']='''**Result: partially reproduced, for both claims.** Each session holds the identified neuron the figure shows, an HVCX in
O-365 and an HVCRA in O-236, recorded with more than 14 other units. The counts are not the paper's 15: they are 21 deposited
and 21 passing for O-365, and 17 and 17 for O-236. The paper itself gives 21 as its largest number of simultaneous
units, and the O-365 session is the only one here with 21. In O-365, 28% of the 3-s windows around the HVCX's spikes hold exactly 15
active units, so 15 may be the units active in the window drawn. The paper does not say so.'''
R['fig4']='''**Result: reproduced, resting on an assumption.** The unit has four bursts of at least four spikes with intervals up to 10 ms, and in all
four every crossing with the unit's waveform is assigned to it, under both thresholds. One of them, at 554.65 s, also has
all intervals under 5 ms (3.85, 4.04 and 4.90 ms), the spacing of the burst drawn in Fig. 4 (3.9 to 4.9 ms, claims file). The rule for "the
unit's waveform" is a choice made here.'''
R['burst']='''**Result: blocked, methods underspecified.** None of the eight named readings gives both values. The claims file
names two limits because the paper defines no burst, and the answer depends on the limit. A few intervals of one sample, one spike detected twice, inflate the
pooled means and SDs. Without intervals under 1 ms, the pooled rate falls steadily from 326 Hz with a 5-ms limit to 213 Hz
with a 10-ms limit, and both of the paper's values are met for limits of 7 to 9 ms. A match can thus be had by tuning the limit,
and a mismatch by keeping the named ones, so neither is evidence. The data are consistent with the paper's rate, no more.'''
R['fig5a']='''**Result: reproduced.** The unit is T3C2 of session 7327, with a latency of 8.09 ms and a variability of 120 us over 49 trials.
Each epoch alone gives 8.05 ms and 111 us, and 8.14 ms and 109 us, also within tolerance, as does every search window. From
the artefact in the raw trace the values are 8.24 ms and 121 us.'''
R['fig5b']='''**Result: reproduced.** In 31 trials a spike of the unit precedes the artefact by at most 1.5 ms. None of them has an
antidromic spike, in either window, while 49 of the 52 trials without a preceding spike do. The one trial at 1.54 ms has none
either. Measured from the deposited stimulus times, which lie after the start of the artefact, only one of these trials is within 1.5 ms. In four
collision trials the unit has a spike at 5.4 to 6.3 ms, before both windows.'''
R['latency']='''**Result: reproduced, for both claims, resting on an assumption.** HVCX latencies range from 3.38 to 9.92 ms with a mean of 5.34 and an SD of 2.32
ms, over six units, not five. HVCRA latencies range from 3.52 to 8.09 ms with a mean of 5.40 and an SD of 1.80 ms, over seven units.
Every value is within tolerance, and both means are within 10%, for every reading from the deposited stimulus times and
for each epoch alone. Measured from the artefact, the HVCRA SD is 1.96 ms, above the tolerance, mostly because the stimuli of session 6644 are
marked 0.8 ms late. Leaving out one HVCX to reach five keeps the match for four of the six choices; it fails without the unit of
6091 (the shortest) or of 6293 (the longest).'''
R['variability']='''**Result: reproduced, resting on an assumption.** Over the authors' own trials the variability is 0.081 +/- 0.032 ms in HVCX and 0.073 +/- 0.027 ms in
HVCRA, all four values within tolerance and both means within 10%. The match rests on the choice of trials. The HVCX SD is out of tolerance with
the 1.6-ms window, with the 3 SD window, from the artefact, and for each epoch alone, and it is close to the edge of the tolerance
(0.0315) in the adopted reading. The HVCX mean is out of tolerance only with the 1.6-ms window, where late-marked stimuli widen two units. The
README's own values give the paper's numbers.'''
R['fig6ab']='''**Result: partially reproduced.** On all twelve features the cluster passes the paper's cut-offs under every reading, with
L-ratios of 0.0001 or less and isolation distances of 57.6 to 176.2, but not with the printed values. On energy and first component alone the deposited features give 0.00097
and 120.87, which are the printed 0.001 and 120.9. The criterion treats a smaller feature set as a variant
that does not decide the outcome. This one shows that the cluster is the figure's and that the paper's measures very likely
left out the derivative of energy.'''
R['fig6c']='''**Result: reproduced.** The three medians have the same shape on every channel, a negative peak then a positive one, with the
channels in the same order of size. The antidromic median also dips before its negative peak on all four channels, by 3 to 12 mV
(amplified), and its interval excludes zero on each; the spontaneous and collided medians there are within 2 mV of zero. The collided and
spontaneous spikes number 30 and 274, as printed. The printed 53 antidromic spikes are the 49 at the antidromic
latency and four earlier ones that fall in collision trials.'''
R['fig6d']='''**Result: partially reproduced.** One cluster holds all three groups and passes the quantitative criteria under every reading,
with 0.20% violations. In the three dimensions of Fig. 6D it stands apart from the other events, none of which lies as close to the
spontaneous spikes as the farthest of those do. The collided spikes lie within the spontaneous cloud (97%). The antidromic ones only
partly do: 69% are no farther from its centre than its farthest spike, and they are shifted away from the noise, not towards it. The
criterion asks for them to lie within the cloud. No antidromic spike was found in another sorted cluster: 49 of 52
stimuli drove the cluster, and in the other three the events near that latency are unsorted.'''
R['fig7']='''**Result: reproduced.** The three units have latencies of 9.47, 10.85 and 6.68 ms, the printed values, the first two on tetrode 2 and the third
on tetrode 3. Nine of the 1.2-s windows that start at a spike of one of the three hold all three, with 12 to 16 of the 21 units
active. The third unit has 1.16% of intervals under 1 ms, just above the paper's limit of 1%; the other two have none.'''
R['fig9ab']='''**Result: reproduced, resting on an assumption.** Such windows are found for all six HVCX, from five birds, and for four of the seven HVCRA, from four birds, so for both types in
different animals. The other three HVCRA come from sessions with clusters on two tetrodes. The window is a weak test in active sessions: for O-365 all 29 spikes
qualify, and so do all after shuffling. In 6741, 6838, 6293 and 7626 the recorded count exceeds the shuffled one under every
seed.'''
R['fig9c']='''**Result: reproduced.** Over 83 pairs (86 in the paper, within tolerance) the median conditional probability is 0.0069 and
0.0012 to 0.0016 after shuffling, and P is below 0.05 in all eight readings under all five seeds (at most 5e-05). P is
not below the paper's 1.5e-6 under the claim's own seed. The effect differs between birds: in 6399 and 9306 the recorded value is
higher in fewer than half of the pairs. It holds with the longest stretch only, without the clusters that
fail, without the HVCX of 6293, and with the later sessions added.'''
R['fig9d']='''**Result: reproduced.** Over 53 pairs the median conditional probability is 0.0172 and 0.0043 to 0.0058 after shuffling, with P below
0.05 in all eight readings under all five seeds (at most 2.3e-06). P is below the paper's 2.1e-7 in six of the eight readings under the claim's own seed. The paper has 43
pairs, so its sample differs from the deposit by ten, outside the tolerance.'''
R['fig9cd']='''**Result: not reproduced.** No reading gives the four values as medians, under any seed. The HVCX medians are 0.0069 recorded and
0.0012 to 0.0013 shuffled, against 0.034 and 0.008. The HVCRA medians are 0.0172 and 0.0043 to 0.0060, against 0.027 and 0.006. As means, with reading (b), the
HVCX values are 0.0340 and 0.0075 to 0.0078, and mean plus SD is 0.115 against the 0.118 of the figure's upper line. The bars of Fig. 9C thus look like means
with SD, not medians with quartiles as the Methods say. The HVCRA means (0.031 to 0.034 and 0.010 to 0.011) do not match the
figure's, whose 43 pairs are not identified.'''
for k,v in R.items():
    k='@@R:%s@@'%k; assert k in n,k; n=n.replace(k,v)
out=[('results-antidromic-yield','blocked: data missing'),('results-final-sample','partially reproduced (assumption)'),('results-units-and-sessions','partially reproduced (assumption)'),('fig2-hvcx-ensemble','partially reproduced'),('fig3-hvcra-ensemble','partially reproduced'),('fig4-hvcra-burst-captured','reproduced (assumption)'),('results-hvcra-burst-rate','blocked: methods underspecified'),('fig5a-example-latency','reproduced'),('fig5b-collision','reproduced'),('results-latency-hvcx','reproduced (assumption)'),('results-latency-hvcra','reproduced (assumption)'),('results-latency-variability','reproduced (assumption)'),('fig6ab-hvcra-cluster-isolated','partially reproduced'),('fig6c-waveforms-similar','reproduced'),('fig6d-coclustering','partially reproduced'),('fig7-three-hvcx-simultaneous','reproduced'),('fig8-unit-prefers-bos','blocked: data missing'),('fig8-hvcx-precise-to-bos','blocked: data missing'),('fig9ab-active-in-population-bursts','reproduced (assumption)'),('fig9c-hvcx-conditional-probability','reproduced'),('fig9d-hvcra-conditional-probability','reproduced'),('fig9cd-probability-values','not reproduced')]
status={'results-antidromic-yield':'blocked: needs all 41 implanted birds','results-hvcra-burst-rate':'analysed, then blocked: no definition of a burst','fig8-unit-prefers-bos':'blocked: bird R-493 is not in the data set','fig8-hvcx-precise-to-bos':'blocked: bird R-493 is not in the data set'}
header='''# Reproducing Day et al. (2011) from CRCNS am-1

Paper: Day NF, Kerrigan SJ, Aoki N, Nick TA (2011). Identification of single neurons in a forebrain network.
*J Neurophysiol* 106:3205-3215. [doi:10.1152/jn.00468.2011](https://doi.org/10.1152/jn.00468.2011). The claims file was
written from the version of record; the paper has no supplement and links no analysis code.

Data set: [CRCNS am-1](http://crcns.org/data-sets/aa/am-1), doi:10.6080/K0SF2T3M, version `unversioned`. CRCNS does not
version its data sets and the paper cites none, so there is one version to use. The MD5 sums of its files, printed in the data
check, make a later change detectable. The files are read in place from the public bucket.

What it holds: tetrode recordings of HVC in anesthetized zebra finches, 29 sessions from 21 birds, with the raw traces, the
authors' sorted clusters and features, stimulus times and per-trial antidromic latencies. It holds adults and juveniles; this
paper's quantitative sample is of adults over 130 days.

Random draws (interval shuffles, a bootstrap) use the seed of each claim, `zlib.crc32(b"day-2011/<claim id>")`, and four more.

| Claim | Status |
|---|---|
'''+'\n'.join(f'| {c} | {status.get(c,"tested")} |' for c,_ in out)
n=n.replace('@@HEADER@@',header).replace('@@NBIRDS@@','21')
FAIL='A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper\'s method.'
tab='| Claim | Outcome |\n|---|---|\n'+'\n'.join(f'| {c} | {o} |' for c,o in out)
summ=FAIL+'\n\n'+tab+'''

How the analysis differs from the paper's. The paper does not list its sample, so it is sought in the twelve adult sessions recorded
before the paper was accepted. The authors' clusters are used as deposited and their quality is measured again. Spontaneous
spikes are taken from each unit's full spike train, not from the authors' subset. Latencies use the authors' lists of
trials. The features of the quality measures, the search window of the antidromic spike, the definition of a burst, and the form of the
conditional probability are open in the paper; every reading is shown.

What was found about the data set.

- The `spktimes` of the clusters cover different periods on different tetrodes in eight sessions. In 1649 the three tetrodes do not
  overlap at all.
- Stimulus times are marked about 0.8 ms late for part of the stimuli in some sessions, which shifts latencies.
- The stimulated target and the current of each stimulus are not given.
- The README's latency for the HVCX of session 6741 (3.67 ms) cannot be obtained from its spikes (4.17 ms).
- Counts differ a little from the paper's: 132 units against 134, 6 HVCX against 5, 53 HVCRA pairs against 43, and 21 and 17 units
  in the sessions of Figs. 2 and 3 against 15.
- The playback session of Fig. 8 is missing, and five adult sessions were recorded after the paper was accepted.
- The variables in the files are not described, and the raw files are named .txt but are in a binary MATLAB format.'''
n=n.replace('@@SUMMARY@@',summ)
assert '@@' not in n
open(T+'nb1f.txt','w').write(n)
readme='# Day, Kerrigan, Aoki & Nick (2011) from CRCNS am-1\n\nTests the findings of [Day et al. (2011)](https://doi.org/10.1152/jn.00468.2011) on\n[CRCNS am-1](http://crcns.org/data-sets/aa/am-1) (doi:10.6080/K0SF2T3M), tetrode recordings of HVC in\nanesthetized zebra finches with antidromically identified projection neurons. The paper\'s sample is taken to\nbe the twelve adult sessions recorded before it was accepted.\n\n'+tab+'\n\n'+FAIL+'''

Checks made on the data: every raw recording used holds the number of samples its metadata states; the stored waveforms
equal the raw trace at the stored event times; each stimulus time falls on an artefact in the raw trace; no recording is
deposited twice; the authors' cluster quality is measured again. The problems found are in the attempt record,
[`attempts/day-2011-01.yaml`](../../attempts/day-2011-01.yaml), with the reasons and the differences from the paper's method.

- `reproduce_day_2011.ipynb`: the analysis. It takes about five minutes, two of them to stream 13 raw recordings.
- `hvc.py`: loading of the sessions, a reader for the raw MATLAB acquisition files, cluster quality, antidromic latencies and
  conditional probabilities. Other notebooks on this data set can import it.
'''
open('entries/day-2011/README.md','w').write(readme)
EOF
python $TMPDIR/w/final.py && cp $TMPDIR/w/nb1f.txt $TMPDIR/w/nb1.txt.f && $TMPDIR/v/bin/python $TMPDIR/w/build.py $TMPDIR/w/nb1f.txt entries/day-2011/reproduce_day_2011.ipynb && time python tools/entry.py lock entries/day-2011 2>&1 | tail -5; ls executed 2>/dev/null
```

```
Exit code 2
wrote day-2011/requirements.lock.txt (Python 3.13, with hashes)

real	0m0.284s
user	0m0.206s
sys	0m0.081s
```

**Agent**

Now the attempt record, then the full check and clean run.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/rec.py <<'EOF'
import yaml,textwrap
NB='reproduce_day_2011.ipynb'
SAMPLE="The paper does not list its sample. It is sought in the twelve sessions of adults over 130 days recorded before the paper was accepted (3 September 2011, title page); the five later adult sessions cannot be in it and are a variant."
TRIALS="The paper does not say which driven spikes a latency is taken over, or how they are searched for (Methods, Identification of clustered antidromic single units, gives the mean and SD over at least 10 trials). Assumed: the trials in the authors' deposited lists (latency<k>.mat), as their own choice; 6741 T4C4 has no list and takes a 3 SD window. A 1.6 ms window, a 3 SD window and latencies from the artefact in the raw trace are shown."
FEAT="The paper does not say which features enter the L-ratio and isolation distance. Assumed: the twelve it lists (Methods, Spike sorting), as deposited by the authors; the reading with energy and first component only is shown."
SPONT="Spontaneous spikes are those of the full spike train between stimulation epochs (stretches of over 60 s without a stimulus, from 100 ms after it), not the authors' `spktimes`, which cover different periods on different tetrodes in some sessions. The 60 s is a choice made here; the longest stretch alone is a variant."
def o(c,out,notes,dev=None,meas=None,assumed=False,blocked=None,tag=True):
    d=dict(claim=c,outcome=out)
    if blocked: d['blocked_by']=blocked
    if tag: d['notebook']=NB; d['output']='claim:'+c
    if meas is not None: d['measured']=meas
    if assumed: d['assumed']=True
    d['notes']=notes
    if dev: d['deviations']=dev
    return d
O=[
o('results-antidromic-yield','blocked',"The counts need all 41 implanted birds, with the units that failed the criteria. The data set holds only sessions with an identified unit (29 sessions, 21 birds, adults and juveniles), and no other deposit is named in the paper.",blocked='data_missing',tag=False),
o('results-final-sample','partially_reproduced',"13 units meet the rules, 6 HVCX and 7 HVCRA, from 9 animals and 12 sessions; the paper has 12 (5 and 7) from 9 animals. With the L-ratio on energy and first component only, 6293 T3C1 (HVCX, 9.92 ms) has 0.103 and drops out, and all four counts match. That feature set gives the paper's printed Fig. 6 values exactly, but it also removes the 9.9 ms unit that the paper's latency range needs, so it is not adopted here. With a 1.6 ms search window 6741 T4C4 and 8588 T4C1 exceed 125 us and 11 units remain. A successful collision test (reading b) changes nothing. With the later adult sessions there are 19 units. Question for the authors: which 12 units are in the sample, and which features entered the L-ratio?",
  [SAMPLE,FEAT,TRIALS,"Visual separation, the fourth criterion, is taken as passed by the authors' deposited clusters (claims file)."],[13,6,7,9],True),
o('results-units-and-sessions','partially_reproduced',"127 units pass the measured criteria over 12 sessions, 4 to 21 per session, on 12 features and also on 8. The smallest count is out of tolerance (4 against 5; 1649 T2C1 has an L-ratio of 0.126 on 12 features). The clusters as deposited number 132, 5 to 21 per session, and match all four values.",
  [SAMPLE,FEAT,"Isolation distance has no value for three clusters that hold over half of their tetrode's events; they are counted as passing it."],[127,12,4,21],True),
o('fig2-hvcx-ensemble','partially_reproduced',"Session 6399 (O-365, 155 days, the bird's only session) holds the HVCX T2C8 with 20 other units, 21 in all, and all 21 pass. The figure says 15. The Results give 21 as the largest number recorded at once, and this is the only session of the sample with 21. In 28% of the 3-s windows around the HVCX's spikes exactly 15 units are active (range 13 to 20).",[FEAT],21),
o('fig3-hvcra-ensemble','partially_reproduced',"Session 6293 (O-236, 139 days, the bird's only session) holds the HVCRA T2C1 with 16 other units, 17 in all; 17 pass on 12 features and 16 on 8. The figure says 15.",[FEAT],17),
o('fig4-hvcra-burst-captured','reproduced',"Unit T4C4 of session 6871. Four bursts of at least four spikes with intervals up to 10 ms, one of them with all intervals under 5 ms; in all four, every crossing with the unit's waveform is assigned to the unit, at 4 SD and at the authors' lower thresholds. The burst at 554.65 s has intervals of 3.85, 4.04 and 4.90 ms, as the one drawn.",
  ["R-757 has two sessions; 6871 is used because the legend says the traces are from one triode, and its HVCRA is on tetrode 4 (three channels).","Assumed: a crossing has the unit's waveform when its correlation with the unit's median waveform, and its size, are at least the 5th percentile of the unit's own spikes. The paper gives no measure.",SPONT],None,True),
o('results-hvcra-burst-rate','blocked',"No definition of a burst or formula for the rate is given in the paper. None of the eight named readings gives both values: with intervals up to 5 ms 469 +/- 1670, 648 +/- 2626, 437 +/- 267 and 558 +/- 209 Hz (per burst pooled, per interval pooled, and each over units), with 10 ms 273 +/- 1121, 350 +/- 1687, 268 +/- 201 and 288 +/- 140 Hz. A few intervals of one sample (one spike detected twice) inflate these. Without intervals under 1 ms the pooled rate per interval is 318 +/- 145 Hz at 5 ms and 215 +/- 126 Hz at 10 ms, and both paper values are met at limits of 7 to 9 ms, so the outcome would follow from the limit chosen. Question for the authors: what is a burst (longest interval, fewest spikes), how is its rate computed, and is 121 Hz the SD over bursts, intervals or units?",
  [SAMPLE,SPONT],None,False,'methods_underspecified'),
o('fig5a-example-latency','reproduced',"T3C2 of session 7327: 8.090 ms and 120 us over 49 trials; first epoch 8.046 ms and 111 us, last epoch 8.145 ms and 109 us. The same under every search window. From the artefact in the raw trace, 8.245 ms and 121 us. The other HVCRA of this bird (6644 T4C1) has 7.63 ms.",
  ["The search window is not given in the paper; 1.6 ms, 3 SD and the authors' own list of trials give the same trials."],[8.09,120]),
o('fig5b-collision','reproduced',"31 trials have a spike of the unit at most 1.5 ms before the stimulus artefact; none has an antidromic spike within 1.6 ms or 3 SD of the latency. 49 of the 52 trials without a preceding spike do. One more trial, at 1.54 ms, has none. In four collision trials the unit has a spike at 5.4 to 6.3 ms, outside both windows.",
  ["The 1.5 ms (Methods, Recording and electrical stimulation) is measured to the start of the artefact in the raw trace. The deposited stimulus times lie after it, and only one trial is within 1.5 ms of them; all 32 triggered trials give the same result."]),
o('results-latency-hvcx','reproduced',"Six HVCX: 3.38 to 9.92 ms, mean 5.34 (within 10%), SD 2.32 ms. All readings of the trials, each epoch alone, and latencies from the artefact (3.56 to 10.09, mean 5.49, SD 2.32) match. The paper has five units. Leaving one out keeps the match in four of six cases, and not without 6091 T3C3 (the shortest) or 6293 T3C1 (the longest).",[SAMPLE,TRIALS,"An epoch with under 10 trials falls back on both epochs."],[3.38,9.92,5.34,2.32],True),
o('results-latency-hvcra','reproduced',"Seven HVCRA: 3.52 to 8.09 ms, mean 5.40 (within 10%), SD 1.80 ms. All readings from the deposited stimulus times, and each epoch alone, match. From the artefact the SD is 1.96 ms, above the tolerance, mostly because the stimuli of session 6644 are marked about 0.8 ms late (8.47 ms in place of 7.63).",[SAMPLE,TRIALS,"An epoch with under 10 trials falls back on both epochs."],[3.52,8.09,5.4,1.8],True),
o('results-latency-variability','reproduced',"HVCX 0.0810 +/- 0.0323 ms (6 units), HVCRA 0.0730 +/- 0.0271 ms (7 units); both means within 10%. The outcome depends on the trials used. With the 1.6 ms window, HVCX 0.127 +/- 0.103 and HVCRA 0.091 +/- 0.058; with 3 SD, 0.066 +/- 0.026 and 0.073 +/- 0.027; from the artefact, 0.071 +/- 0.029 and 0.072 +/- 0.031; first epoch, 0.066 +/- 0.022 and 0.072 +/- 0.026; last epoch, 0.090 +/- 0.041 and 0.071 +/- 0.027. In each of these at least the HVCX SD is out of tolerance. The README's values give 0.0785 +/- 0.0354 and 0.0727 +/- 0.0270. Question for the authors: how were antidromic spikes selected for the latency measures?",[SAMPLE,TRIALS,"An epoch with under 10 trials falls back on both epochs."],[0.081,0.0323,0.073,0.0271],True),
o('fig6ab-hvcra-cluster-isolated','partially_reproduced',"T3C2 of session 7327. On 12 features the L-ratio is 0.00006 and the isolation distance 57.6 with the component of the waveforms as recorded, 0.00004 and 176.2 with waveforms divided by their energy, and 0.00010 and 141.6 on the deposited features. The cut-offs are passed under every reading; the printed values are not met. On energy and first component only (8 deposited features) they are 0.00097 and 120.87, the printed 0.001 and 120.9. The criterion makes this a variant that does not decide the outcome. Question for the authors: were the measures computed on energy and first component?",
  ["The measured values are those of the first reading of the criterion."],[0.00006,57.6]),
o('fig6c-waveforms-similar','reproduced',"The medians of the 49 antidromic, 30 collided and 274 spontaneous spikes have the same shape and the same order of channels (1, 3, 2, 4 by trough). Before the trough the antidromic median is at -3.3, -5.2, -11.2 and -11.9 mV (amplified) on channels 1 to 4, each with a 95% bootstrap interval below zero; the other groups are within 2 mV of zero. Correlation with the spontaneous median 0.94 (antidromic) and 0.998 (collided). The printed 53 antidromic spikes are the 49 and four earlier ones in collision trials.",
  ["The size of the deflection is measured as the mean of samples 6 to 10; the outcome is judged by eye, as the criterion says."]),
o('fig6d-coclustering','partially_reproduced',"The cluster that holds the three groups passes the quantitative criteria under every reading (violations 0.20%). In the three dimensions of Fig. 6D no other event is as close to the spontaneous spikes as their own farthest spike. 97% of the collided spikes are within that distance, and 69% of the antidromic ones, whose median distance is 3.99 against 1.48. They are shifted away from the other events. The criterion asks for them to lie within the spontaneous cloud, which holds in part. 49 of 52 stimuli outside collisions drove the cluster; in the other three the events near the latency are unsorted.",
  ["The paper judges by eye; the Mahalanobis distance from the spontaneous spikes is a measure chosen here."]),
o('fig7-three-hvcx-simultaneous','reproduced',"Session 6216: T2C5 9.47, T2C6 10.85 and T3C4 6.68 ms, the same under every reading. Nine 1.2-s windows that start at a spike of one of the three hold all three, with 12 to 16 of 21 units active. T3C4 has 1.16% of intervals under 1 ms, above the paper's 1%.",[SPONT],[9.47,10.85,6.68]),
o('fig8-unit-prefers-bos','blocked',"Bird R-493 is not in the data set, and its documentation says no auditory stimuli were presented in these sessions. The paper names no other deposit.",blocked='data_missing',tag=False),
o('fig8-hvcx-precise-to-bos','blocked',"Bird R-493 is not in the data set (see fig8-unit-prefers-bos).",blocked='data_missing',tag=False),
o('fig9ab-active-in-population-bursts','reproduced',"Windows of at most 100 ms with the projection unit and other units on three tetrodes exist for all six HVCX (five birds) and four of seven HVCRA (O-236, O-248, R-25 and R-757). The other three HVCRA come from sessions with clusters on two tetrodes. After shuffling, the number of spikes in such windows falls in 6741 (1894 to 732), 6838 (205 to 120), 6293 (HVCRA 2367 to 1813, HVCX 111 to 89) and 7626 (112 to 60), under all five seeds; in 6399 it does not (29 of 29 both ways).",
  ["Assumed, from the claims file: the 100 ms and three tetrodes are read from the figure, as the paper defines no population burst. The other units must be on three tetrodes without counting the projection unit.",SAMPLE,SPONT]),
o('fig9c-hvcx-conditional-probability','reproduced',"83 pairs. Median recorded 0.0069, shuffled 0.0012 to 0.0016, P from 5.8e-6 to 4.7e-5 over the eight readings, two-sided. Under all five seeds every reading holds (P from 6.8e-7 to 4.7e-5). P is not below the paper's 1.5e-6 under the claim's seed. In 6399 and 9306 fewer than half of the pairs are higher than shuffled. Without the HVCX of 6293, 67 pairs and P = 2.0e-4; with the later adult sessions, 178 pairs and P = 1.4e-18.",
  [SAMPLE,SPONT,"Intervals are shuffled within each stimulus-free stretch.","All deposited clusters are used as other units; leaving out those that fail the criteria (81 pairs) changes nothing."],83),
o('fig9d-hvcra-conditional-probability','reproduced',"53 pairs, against 43 in the paper (outside the tolerance, a difference of sample). Median recorded 0.0172, shuffled 0.0043 to 0.0058, P from 9.4e-9 to 6.5e-7 over the eight readings; below the paper's 2.1e-7 in six. Under all five seeds every reading holds (P at most 2.3e-6).",
  [SAMPLE,SPONT,"Intervals are shuffled within each stimulus-free stretch."],53),
o('fig9cd-probability-values','not_reproduced',"Medians: HVCX 0.0069 recorded and 0.0012 to 0.0013 shuffled, HVCRA 0.0172 and 0.0043 to 0.0060. No reading matches all four or both recorded values, under any of five seeds. As means with reading (b), HVCX is 0.0340 and 0.0075 to 0.0078, and mean plus SD 0.115 (the figure's upper line is at about 0.118), so the bars look like means with SD. The HVCRA means, 0.031 to 0.034 and 0.010 to 0.011, do not match; the paper's 43 pairs are not identified. Question for the authors: are the bars of Fig. 9 means and SD, and which pairs are in D?",
  [SAMPLE,SPONT,"The measured values are the medians of the first reading (a, projection train shuffled once)."],[0.0069,0.0013,0.0172,0.0057]),
]
O[18]['assumed']=True
def f(kind,st,sev=None,tag=None,about=None):
    d=dict(kind=kind)
    if about: d['about']=about
    if sev: d['severity']=sev
    d['statement']=st
    if tag: d['notebook']=NB; d['output']=tag
    return d
F=[
f('metadata_error',"The `spktimes` of the cluster files, documented as the spike times of each unit, cover different periods on different tetrodes of one session in eight sessions (1649, 5846, 6035, 6077, 6293, 7626, 8926, 9306). In 1649 the three tetrodes hold 150 to 464, 576 to 764 and 847 to 1050 s, with no overlap, and in 9306 tetrodes 2 and 4 hold 9 to 24 s, inside the stimulation epoch. Units on such tetrodes look silent when the others fire. `spktimesWithStim` in the same files, and the .t files, hold the full trains.",'major','finding-spktimes-period'),
f('metadata_error',"The deposited stimulus times are not at a fixed point of the stimulus. Most are 0.1 to 0.2 ms after the artefact begins in the raw trace, but 7 of 48 in session 6741, 4 of 40 in 8588 and 36 of 37 on tetrode 4 of 6644 are over 0.5 ms (mostly about 0.8 ms) after it. Antidromic latencies from these times are too short by that much, and within a session the variability is inflated.",'major','finding-stimtimes-jitter'),
f('metadata_insufficient',"The target (Area X or RA) and the current of each stimulus are not given. In sessions with both, such as 6293, the target can only be guessed from which identified unit responds.",'major','finding-stimulus-target'),
f('data_missing',"The auditory playback session of Fig. 8 (bird R-493, 166 days) is not in the data set, so its findings cannot be tested.",'major','sanity'),
f('metadata_error',"The README gives 3.67 ms and 37 us for the HVCX of session 6741 (T4C4). Its deposited spikes give a median of 4.17 ms, and no per-trial list is on file. Lists on file for 5846 T3C4, 6722 T3C3, 6997 T3C8 and 7327 T3C2 hold spikes the README values leave out (7327: 598 us with them, 119 us stated). Two variances (6442 T1C1, 6722 T3C3) are not the square of the SD, and the variance column is in ms squared, not ms.",'minor','finding-readme-latencies'),
f('metadata_error',"The zip of session 6293 is dated 122010 in its name; the recording's own start time is 14 December 2010.",'minor','finding-readme-latencies'),
f('metadata_insufficient',"The variables inside the files are not described (features, latencies, spike times and their unit). The raw recordings are named .txt but are binary MATLAB Data Acquisition files, whose reader is no longer in MATLAB's current releases, and the .t files state tenths of milliseconds but hold samples at 22.05 kHz.",'minor'),
f('selection_undocumented',"The data set does not say which sessions and units the paper used. Five of its 17 adult sessions were recorded after the paper was accepted. The other twelve match the paper's 12 sessions and 9 birds, but with small differences: 132 units against 134, 6 HVCX against 5, 53 HVCRA pairs against 43, 83 HVCX pairs against 86, and 21 and 17 units in the sessions of Figs. 2 and 3 against 15.",'minor','claim:results-units-and-sessions','data'),
f('methods_unavailable',"The paper does not say which features enter the L-ratio and isolation distance. Its printed values for Fig. 6 (0.001 and 120.9) are obtained from energy and first principal component only (0.00097 and 120.87), not from the twelve parameters it says were used to sort spikes. Were the measures computed on those eight features, and which 12 units are in the final sample?"),
f('methods_unavailable',"The paper defines neither a burst nor the firing rate within it. The reported 248 +/- 121 Hz is met for a longest interval of 7 to 9 ms when intervals under 1 ms are dropped, and not at 5 or 10 ms. What was the definition, and over what is 121 Hz the spread?"),
f('methods_unavailable',"The paper does not say how antidromic spikes were selected for the latency and its variability. The reported variability is obtained from the authors' own lists of trials and not from fixed search windows. What was the rule?"),
f('methods_unavailable',"The paper does not say which form of the conditional probability was used, which train was shuffled or how often. All readings support the finding; the bar heights depend on them. Which was used, and which 43 HVCRA pairs are in Fig. 9D?"),
f('paper_inconsistency',"The Methods say central tendencies are medians with interquartile range except where noted, and the legend of Fig. 9 notes nothing. The HVCX bars of Fig. 9C match means (0.0340 recorded, about 0.008 shuffled) and mean plus SD (0.115), not medians (0.0069 and 0.0013)."),
]
rec=dict(schema_version=3,id='day-2011-01',datasets=[dict(archive='crcns',id='am-1',version='unversioned',doi='10.6080/K0SF2T3M',relation='primary')],paper='doi:10.1152/jn.00468.2011',date='2026-12-22',entry='day-2011',
 provenance=dict(kind='agent',accountable=dict(name='CatalystNeuro'),agent=dict(harness='Claude Code',model='claude-opus-5-6',protocol='pilot-20'),runner=dict(platform='GitHub Actions',url='https://github.com/encorescience/encore-registry/actions/runs/51176323435')),
 outcomes=O,findings=F)
class D(yaml.SafeDumper):
    def ignore_aliases(self,x): return True
txt=yaml.dump(rec,Dumper=D,sort_keys=False,width=100,allow_unicode=True)
import re
open('attempts/day-2011-01.yaml','w').write(txt)
print(len(O),{x:sum(q['outcome']==x for q in O) for x in ('reproduced','partially_reproduced','not_reproduced','blocked')})
EOF
uv pip install -q --python $TMPDIR/v/bin/python pyyaml; sed -n 1,12p entries/asari-2009/entry.yaml >/dev/null; grep -n "date:" attempts/fouke-2025-01.yaml | head -2; $TMPDIR/v/bin/python $TMPDIR/w/rec.py && sed -i "s/^date: '\(.*\)'/date: \1/" attempts/day-2011-01.yaml && grep -nE "—|\brather\b|\*\*" attempts/day-2011-01.yaml entries/day-2011/README.md entries/day-2011/hvc.py; grep -nE "—|\brather\b" $TMPDIR/w/nb1f.txt; python tools/entry.py check entries/day-2011 && (time timeout 3400 python tools/entry.py all entries/day-2011) 2>&1 | tail -25; date -u
```

```
10:date: 2026-10-14
315:- date: '2026-10-14'
22 {'reproduced': 11, 'partially_reproduced': 6, 'not_reproduced': 1, 'blocked': 4}
entries/day-2011/hvc.py:81:    return ZipFile(fsspec.open(BUCKET + zip_keys()[session], block_size=2**20).open())
entries/day-2011/hvc.py:207:            e = np.sqrt(np.mean(w**2, axis=1))
entries/day-2011/hvc.py:211:                out.append(np.sqrt(np.mean(np.diff(w, axis=1)**2, axis=1)))
entries/day-2011/hvc.py:357:                while chunk := r.read(2**21):
entries/day-2011/hvc.py:389:            if not 0 < hsize <= size < 2**24:
0 error(s)
----- stdout -----
   other events n 20124, median  7.21, 5th to 95th percentile 6.26 to 8.34, within the spontaneous maximum 0.0%
------------------

[31m---------------------------------------------------------------------------[39m
[31mNameError[39m                                 Traceback (most recent call last)
[36mCell[39m[36m [39m[32mIn[22][39m[32m, line 17[39m
[32m     13[39m [38;5;28;01mfor[39;00m name, y [38;5;28;01min[39;00m (([33m"antidromic"[39m, inside[groups[[33m"antidromic"[39m]]), ([33m"collided"[39m, inside[groups[[33m"collided"[39m]]), ([33m"spontaneous"[39m, sp), ([33m"other events"[39m, rest)):
[32m     14[39m     v = dist(y)
[32m     15[39m     print(f"   {name:12s} n {len(y):5d}, median {np.median(v):5.2f}, 5th to 95th percentile {np.percentile(v, [32m5[39m):.2f} to {np.percentile(v, [32m95[39m):.2f}, within the spontaneous maximum {np.mean(v <= edge):.1%}")
[32m     16[39m lo, hi = sp.min([32m0[39m), sp.max([32m0[39m)
[... 15 more lines not kept]
```

**Agent**

A variable was used before it was defined. I'll fix it and test the affected part with cached data before running the whole thing again.

**Agent calls Bash**

```bash
python - <<'E'
import os
T=os.environ['TMPDIR']+'/w/'
p=T+'final.py'; s=open(p).read()
s=s.replace('''limits = np.array([500, 1000, 1000])                    # the axes of Fig. 6D
near = rest[(rest[:, [2, 0, 1]] < limits).all(1)]
ax.scatter''','''ax.scatter''')
s=s.replace("sub('''print(\"   within the range of the spontaneous''','''inv_n","sub('''print(\"   within the range of the spontaneous''','''limits = np.array([500, 1000, 1000])                    # the axes of Fig. 6D\nnear = rest[(rest[:, [2, 0, 1]] < limits).all(1)]      # leaves out the stimulus artefacts\ninv_n")
open(p,'w').write(s)
r=open(T+'rec.py').read()
a=", whose reader is no longer in MATLAB's current releases,"
assert a in r; r=r.replace(a,","); open(T+'rec.py','w').write(r)
E
python $TMPDIR/w/final.py
$TMPDIR/v/bin/python $TMPDIR/w/build.py $TMPDIR/w/nb1f.txt entries/day-2011/reproduce_day_2011.ipynb
cd $TMPDIR/w && python3 - <<'E'
s=open('nb1f.txt').read(); s=s[:s.index('## fig9ab-active')]
import re
s=re.sub(r'^data = hvc.load_many\(.*$','import pickle,os\ndata=pickle.load(open("cd.pkl","rb"))',s,flags=re.M)
s=re.sub(r'^    passes = dict\(zip.*$','    passes = pickle.load(open("cp.pkl","rb"))',s,flags=re.M)
open('nbq.txt','w').write(s)
E
cp $OLDPWD/entries/day-2011/hvc.py . && $TMPDIR/v/bin/python build.py nbq.txt q.ipynb && time $TMPDIR/v/bin/jupyter nbconvert --to notebook --execute --allow-errors q.ipynb --output devx.ipynb >/dev/null 2>&1; $TMPDIR/v/bin/python show.py devx.ipynb > q.txt; grep -n "ERROR" q.txt; grep -n -A22 "fig6d" q.txt; grep -n "checksum\|6442" q.txt; grep -n -A6 "fig6c" q.txt; $TMPDIR/v/bin/python img.py
```

```
real	0m51.836s
user	0m25.171s
sys	0m1.212s
379:===== ['claim:fig6d-coclustering']
380-The cluster that holds all three groups: violations 0.20%
381-    (a) 12 features, component of the waveforms as recorded L-ratio 0.00006, isolation distance 57.6
382-    (b) 12 features, waveforms divided by their energy L-ratio 0.00004, isolation distance 176.2
383-    12 features as deposited (*.fd) L-ratio 0.00010, isolation distance 141.6
384-
385-Mahalanobis distance from the spontaneous spikes in the three dimensions of Fig. 6D (their own maximum 4.8):
386-   antidromic   n    49, median  3.99, 5th to 95th percentile 2.46 to 6.70, within the spontaneous maximum 69.4%
387-   collided     n    30, median  1.65, 5th to 95th percentile 0.49 to 4.31, within the spontaneous maximum 96.7%
388-   spontaneous  n   274, median  1.48, 5th to 95th percentile 0.61 to 2.91, within the spontaneous maximum 100.0%
389-
390-   other events n 20124, median  7.21, 5th to 95th percentile 6.26 to 8.34, within the spontaneous maximum 0.0%
391-   median distance from the centre of the other events (in their own SDs): {'antidromic': 17.4, 'collided': 14.8, 'spontaneous': 13.4}
392-   within the range of the spontaneous spikes on each axis: {'antidromic': '49%', 'collided': '80%'}
393-
394-Stimuli outside collisions with a spike of the cluster at the antidromic latency: 49 of 52
395-In the others, the tetrode's events within 1.6 ms of that latency, by cluster: [['unsorted', 'unsorted'], ['unsorted', 'unsorted'], ['unsorted']]
[... 23 more lines not kept]
```

**Agent calls Bash**

```bash
sed -i 's|within the spontaneous maximum {np.mean(v <= edge):.1%}|within the spontaneous maximum {np.sum(v <= edge)} ({np.mean(v <= edge):.1%})|' $TMPDIR/w/nb1.txt && python $TMPDIR/w/final.py && $TMPDIR/v/bin/python $TMPDIR/w/build.py $TMPDIR/w/nb1f.txt entries/day-2011/reproduce_day_2011.ipynb && $TMPDIR/v/bin/python $TMPDIR/w/rec.py && sed -i "s/^date: '\(.*\)'/date: \1/" attempts/day-2011-01.yaml
(time timeout 3400 python tools/entry.py all entries/day-2011) 2>&1 | tail -8
$TMPDIR/v/bin/python $TMPDIR/w/show.py executed/day-2011/reproduce_day_2011.ipynb > $TMPDIR/w/ex.txt; diff <(sed 's/\[np.*//' $TMPDIR/w/out.txt) $TMPDIR/w/ex.txt | grep '^>' | cut -c1-330
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/im3.png"
}
```

```
22 {'reproduced': 11, 'partially_reproduced': 6, 'not_reproduced': 1, 'blocked': 4}
Installed kernelspec registry-day-2011 in executed/day-2011/.venv/share/jupyter/kernels/registry-day-2011
0 error(s)
pass  reproduce_day_2011.ipynb  (538 s)

real	9m12.151s
user	3m23.772s
sys	0m24.795s
> 29 sessions, 17 of adults over 130 days, loaded in 38 s
>    6442 O-173   58 2009-09-07      8.2             480     1234     18        X:T1C1 X:T3C2       35          411          1
> 
> Raw files with the same checksum (a recording deposited twice): 0 ; largest share of spike times two sessions have in common: 1.6% (6077 and 6803)
> 13 raw recordings streamed in 408 s
> 
> intervals at most 5 ms: 1 bursts of at least four spikes; complete: {'4 SD': 1, "authors' thresholds": 1}
> intervals at most 10 ms: 4 bursts of at least four spikes; complete: {'4 SD': 4, "authors' thresholds": 4}
>    (a) listed, both epochs            3.38 to 9.92, mean 5.34 (within 10%: True), SD 2.32; match [True, True, True, True]
>    (a) band, both epochs              3.38 to 9.92, mean 5.32 (within 10%: True), SD 2.33; match [True, True, True, True]
>    (a) 3 SD, both epochs              3.38 to 9.93, mean 5.35 (within 10%: True), SD 2.32; match [True, True, True, True]
>    (a) artefact, both epochs          3.56 to 10.09, mean 5.49 (within 10%: True), SD 2.32; match [True, True, True, True]
[... 33 more lines not kept]
```

Result: no output.

## Prompt

This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.


Summary:
1. **Primary Request and Intent**

The user (repo ` branch `attempt/day-2011`) asked me to be the **author** of a reproduction attempt in the reproduction registry, following `docs/protocol.md` (version `pilot-20`) exactly: paper doi:10.1152/jn.00468.2011 (Day, Kerrigan, Aoki & Nick 2011) on CRCNS:am-1. Do Author steps 1 to 5, then `python tools/entry.py handover entries/day-2011` (step 6). Do not verify own work. Lock/check/run with `python tools/entry.py lock|all entries/<name>`. Full wording and constraints are under section 6.

2. **Key Technical Concepts**
- Streaming zips from public S3 (`https://crcnsarchive.s3-us-west-2.amazonaws.com/am-1/`) with fsspec/zipfile; raw `.daq` parsing by one range request + zlib inflate; nothing saved to disk by the entry.
- L-ratio / isolation distance, antidromic latency/collision tests, ISI shuffles, conditional probability ±5 ms, Wilcoxon.
- Seeds `zlib.crc32(b"day-2011/<claim id>")` plus +1000..+4000.
- Notebook claims tagged `claim:<id>`, findings `finding-<name>`, `sanity`; conclusions start `**Result: ...**`.

3. **Files and Code Sections** (all created by me; nothing pre-existing was modified)
- `entries/day-2011/hvc.py`: helper (loading, quality, latencies, bursts, conditional, population_windows, raw_blocks/raw_segments/onset). Done.
- `entries/day-2011/entry.yaml` (runtime_minutes 6), `requirements.in`, `requirements.lock.txt` (written by `entry.py lock`, Python 3.13), `README.md` (written by final.py).
- `entries/day-2011/reproduce_day_2011.ipynb`: built from `$TMPDIR/w/nb1f.txt` by `$TMPDIR/w/build.py`; the current copy contains the latest `near` fix.
- `attempts/day-2011-01.yaml`: written by `$TMPDIR/w/rec.py` (+ sed to unquote the date). **It has NOT been regenerated since the last edit of rec.py**, which removed the unsupported phrase ", whose reader is no longer in MATLAB's current releases," from the findings.
- Dev tooling in `$TMPDIR/w` (= `/tmp/claude-1001/w`): `nb1.txt` (template with @@R placeholders), `final.py` (applies fixes + conclusions + README, writes `nb1f.txt`; it is safe to re-run on nb1.txt), `rec.py`, `build.py <txt> <ipynb>`, `show.py <ipynb>` (prints outputs), `img.py`, caches `cd.pkl`/`cp.pkl`, `out.txt` (full dev-run outputs). Dev venv python: `$TMPDIR/v/bin/python`. The first-run venv has pyyaml.

Commands to regenerate: `python $TMPDIR/w/final.py; $TMPDIR/v/bin/python $TMPDIR/w/build.py $TMPDIR/w/nb1f.txt entries/day-2011/reproduce_day_2011.ipynb; $TMPDIR/v/bin/python $TMPDIR/w/rec.py && sed -i "s/^date: '\(.*\)'/date: \1/" attempts/day-2011-01.yaml`

4. **Errors and fixes**
- `.daq` parser stopped at the first non-type-1 block: now skips event blocks.
- `_energy.fd` etc. names differ in case in 6803, and 8588 T1 has extra `.fet_*` files: regex `-\d_{kind}\.fd$`, case-insensitive.
- "Sample count unique" check was False (5804/6741; 6035/6978/7327 share lengths): replaced by raw-file CRC and shared-spike-time checks (0 duplicates; max 1.6% shared).
- 6442 stimulus-free fallback: now takes the longer side of the only epoch.
- First full `entry.py all`: FAIL (229 s) with NameError `near` not defined in the fig6d cell; fixed by moving `limits`/`near` up (in final.py).

5. **Problem Solving / checks run and results**
- `python tools/entry.py check entries/day-2011`: 0 errors (before the last notebook rebuild and before regenerating the record).
- `python tools/entry.py all`: FAILED once as above; **no clean full run has passed yet**.
- Full dev run with cached loads (before final text edits): no cell errors, 3.8 min; outputs in out.txt.
- After the fix, a cached partial run (cells up to and including fig7): no errors; fig6d prints distances from other events 17.4 (antidromic), 14.8 (collided), 13.4 (spontaneous); 6442 stimulus-free 411 s; 0 duplicate raw files. The fig9 cells were not in that partial run (only change there: an added print of HVCX mean + SD in fig9cd, not yet executed). The four figures were extracted again but the new versions of the Fig 4 legend and the 6D axes have not been viewed.
- Data checks: raw sample counts equal metadata in 13 sessions; stored waveforms equal raw trace (r = 1.0); stimulus artefact mostly begins 0.1 to 0.2 ms before the deposited stimulus time.
- grep found no em dashes or "rather" in the files.

Outcomes recorded (22 claims: 11 reproduced, 6 partially, 1 not, 4 blocked):

| Claim | Outcome | Key numbers |
|---|---|---|
| results-antidromic-yield | blocked data_missing | needs 41 birds |
| results-final-sample | partially (assumed) | 13 units, 6 HVCX, 7 HVCRA, 9 animals; on 8 features (energy+PC1) 12/5/7/9 |
| results-units-and-sessions | partially (assumed) | 127 pass, 12 sessions, 4 to 21; deposited 132, 5 to 21 |
| fig2-hvcx-ensemble | partially | 21 vs 15 |
| fig3-hvcra-ensemble | partially | 17 vs 15 |
| fig4-hvcra-burst-captured | reproduced (assumed) | 4 of 4 bursts complete |
| results-hvcra-burst-rate | blocked methods_underspecified | no named reading matches; 7 to 9 ms limit would |
| fig5a-example-latency | reproduced | 8.09 ms, 120 us |
| fig5b-collision | reproduced | 0/31 collision, 49/52 others |
| results-latency-hvcx | reproduced (assumed) | 3.38 to 9.92, 5.34 ± 2.32 |
| results-latency-hvcra | reproduced (assumed) | 3.52 to 8.09, 5.40 ± 1.80 |
| results-latency-variability | reproduced (assumed) | 0.081 ± 0.032; 0.073 ± 0.027; depends on trial choice |
| fig6ab | partially | 12 features fail printed values; 8 features give 0.00097 / 120.87 |
| fig6c | reproduced | 49 (53), 30, 274 spikes |
| fig6d | partially | 69% antidromic, 97% collided within cloud |
| fig7 | reproduced | 9.47, 10.85, 6.68 ms |
| fig8 (both) | blocked data_missing | R-493 absent |
| fig9ab | reproduced (assumed) | 6 HVCX, 4 of 7 HVCRA |
| fig9c | reproduced | 83 pairs, 0.0069 vs ~0.0013, all readings and seeds |
| fig9d | reproduced | 53 pairs, 0.0172 vs ~0.0055, all readings and seeds |
| fig9cd-probability-values | not reproduced | medians miss; HVCX means (b) 0.0340/0.0075-0.0078, mean+SD 0.115 match the bars |

Findings (13): data: `spktimes` cover different periods across tetrodes in 8 sessions (major); stimulus times ~0.8 ms late for some stimuli in 6741, 8588, 6644 (major); stimulus target/current missing (major); Fig. 8 session missing (major); README latency of 6741 and others (minor); 6293 zip date (minor); undescribed variables, .txt that are binary, .t unit header (minor); sample undocumented, 5 adult sessions recorded after acceptance on 3 Sept 2011 (minor). Paper: L-ratio features, burst definition, antidromic trial selection, conditional probability form/43 pairs (methods_unavailable); Fig. 9 means+SD vs Methods' medians (paper_inconsistency). No question was put to a reader (none in `questions/`).

Assumptions: sample = 12 adult sessions recorded before acceptance; 12 deposited features for quality; authors' listed trials (6741 by 3 SD); burst-waveform match rule; Fig 9ab window from claims file; spontaneous spikes from full trains.

Protocol/setup points to report (not yet written up): (1) the claims file fixes the 12-feature reading as deciding fig6ab although an 8-feature set reproduces the printed values exactly; I followed the criterion. (2) The protocol does not say whether sessions recorded after publication may be excluded from a "rules-based" sample; I excluded them and showed a variant. (3) Named readings that all fail while an unnamed value in between matches (burst rate): protocol unclear between not_reproduced and blocked; I blocked. (4) Undefined isolation distance for clusters over half of events is not covered; counted as passing. (5) `crcns.md` lacks advice on large raw members (single range-request inflate was needed) and mentions `docs/` folder, whereas am-1 has its documentation at top level. (6) The rule for one-count tolerances of zero makes "partially" vs "not reproduced" a judgement for Figs 2 and 3. (7) fig6d criterion "within the cloud" is unquantified; I used Mahalanobis distance. (8) A medians-only criterion for fig9cd leaves means as a variant that cannot decide.

6. **All user messages**
- Main task message, with these instructions: "Follow docs/protocol.md exactly; it is the whole method. Read it first, then README.md and docs/design.md for context. Look at the newest entry (entries/fouke-2025/ with claims/fouke-2025.yaml and attempts/fouke-2025-01.yaml) for the file formats, but do not read docs/pilot-notes.md or other attempts". "The claims file decides what is tested: do not change a claim's statement, expected values or criterion. Take a method detail it lacks from the paper, citing the passage". "Read the files anonymously from the public S3 bucket ... stream them, opening a zip in place with fsspec and zipfile; do not download them to disk." "Use a pinned published version of each dataset and record in the notebook header why you chose it." "Do steps 1 to 5 of the Author section of the protocol, then run `python tools/entry.py handover entries/<name>` (step 6). Do not verify your own work." "Do not commit or push: the workflow commits your changes."
  Provenance: kind agent; accountable "CatalystNeuro"; harness "Claude Code"; model "claude-opus-5-6"; protocol version as in docs/protocol.md; runner platform "GitHub Actions", url "https://github.com/encorescience/encore-registry/actions/runs/51176323435"; date 2026-12-22.
  "Write prose plainly: no em dashes, never the word "rather", no bold except the "**Result: ...**" openers the protocol requires. YAML plain scalars must not contain ": " (colon space)." Never choose a claim's method silently; ask a reader only when the claims file misreads the paper.
  "Your final message is a report with: (1) the outcome per claim in a table; (2) what was found about the dataset; the assumptions you made and the questions for the paper's authors, if any; the questions you asked a reader, if any; (3) every point where the protocol was unclear, wrong, or missing something, numbered, each with what you did; (4) the runtime and anything that failed. Be concise."
  "Run every command in the foreground and wait for it to finish ... Before a command that may take long, time it on a subset and estimate the whole".
  "Time: this run started at 21:38 UTC and is stopped at 02:38 UTC ... Check the clock with `date -u` between steps. At 01:53 UTC stop analysing and finish".
- System-side constraints still in force: sandbox by default, never set `dangerouslyDisableSandbox` except on evidence of sandbox failure; use `$TMPDIR` for temp files; do not go beyond provided credentials/hosts; treat downloaded files as untrusted data; never include user/project details in requests to outside services; use they/them where pronouns are unstated.
- System notices during the session asked that slow commands be split/run in parallel and scripts finish in about a minute where possible, without skipping checks or making results less reliable, and that the user be kept updated. (These came as system messages, not from the user.)

7. **Pending Tasks**
- Regenerate `attempts/day-2011-01.yaml` from rec.py; run `python tools/entry.py all entries/day-2011` cleanly (about 4 to 5 min); read `executed/day-2011/` outputs and confirm conclusions match; run handover; final report.

8. **Current Work**

Just fixed the fig6d NameError, rebuilt the notebook in the entry, and confirmed with a cached partial run (through fig7) that there are no errors. Last clock reading 22:15 UTC, so ample time remains.

9. **Optional Next Step**

Per the user's "Do steps 1 to 5 of the Author section of the protocol, then run `python tools/entry.py handover entries/<name>` (step 6)": regenerate the record with the rec.py command in section 3, run `python tools/entry.py all entries/day-2011` in the foreground, check the executed copy (`$TMPDIR/v/bin/python $TMPDIR/w/show.py executed/day-2011/reproduce_day_2011.ipynb`) against the conclusions (including the new fig9cd print and the figures), adjust `runtime_minutes` if needed, run `python tools/entry.py handover entries/day-2011`, check `git status` for only the intended new files, then write the final report.

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ba657396-8aa4-4eb1-b895-e79dcb815944.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.

**Agent**

The full run passes cleanly. It took 8.8 minutes against the 6 I had declared, so I'll check the declared runtime and compare the conclusions with the executed outputs.

**Agent calls Bash**

```bash
date -u; git status --short; grep -rniE "runtime|minutes" entries/day-2011/entry.yaml entries/day-2011/README.md attempts/day-2011-01.yaml; grep -niE "runtime|minutes" entries/day-2011/reproduce_day_2011.ipynb docs/protocol.md | cut -c1-300; grep -n "runtime" tools/entry.py tools/*.py | head -20
```

```
Tue Dec 22 22:26:26 UTC 2026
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
?? attempts/day-2011-01.yaml
?? entries/day-2011/
?? scripts
entries/day-2011/entry.yaml:15:  runtime_minutes: 6
entries/day-2011/README.md:40:- `reproduce_day_2011.ipynb`: the analysis. It takes about five minutes, two of them to stream 13 raw recordings.
entries/day-2011/reproduce_day_2011.ipynb:114:    "                     minutes=round(d[\"duration\"] / 60, 1), clustered_to_s=int(d[\"clustered_end\"]),\n",
entries/day-2011/reproduce_day_2011.ipynb:1493:    "print(f\"notebook run in {(time.time() - began) / 60:.1f} minutes\")"
docs/protocol.md:430:  Aim for under ten minutes, and keep every notebook under sixty in your own
```

**Agent calls Bash**

```bash
$TMPDIR/v/bin/python - <<'E'
import json
n=json.load(open('executed/day-2011/reproduce_day_2011.ipynb'))
for c in n['cells']:
    s=''.join(c['source'])
    if c['cell_type']=='markdown' and '**Result' in s: print(c['metadata'].get('tags'),s[s.index('**Result'):],'\n')
E
```

```
None **Result: partially reproduced, resting on an assumption.** On the twelve features the paper lists, with the authors' own
trials, 13 identified units meet the rules: 7 HVCRA, as reported, and 6 HVCX, one more than reported. They
come from 9 animals and 12 sessions, as reported. If the L-ratio is taken on energy and first component only, the HVCX of
session 6293 has an L-ratio of 0.103 and drops out, and all four counts match the paper (12, 5, 7 and 9). The paper does
not say which features enter the measure. The twelve it lists are adopted. The 8-feature reading would also take out the
9.9-ms unit that the paper's own latency range needs. With the 1.6-ms search window two units exceed 125 us, because
some of their stimulus times are marked late, and 11 remain.

## results-units-and-sessions

> Across the 9 adult animals, 134 single units were recorded over 12 sessions, with 5 to 21 units
> recorded simultaneously. 

None **Result: partially reproduced, resting on an assumption.** 127 units pass the measured criteria, over 12 sessions and up to 21 per session, all
within tolerance of the paper's values. The smallest session has 4 passing units, not 5, under either feature set. The
clusters as the authors deposited them number 132 over 12 sessions, 5 to 21 per session, which matches all four values.
Three clusters that hold over half of their tetrode's events have no isolation distance and are counted as
passing it.

## fig2-hvcx-ensemble and fig3-hvcra-ensemble
[... 227 more lines not kept]
```

**Agent calls Bash**

```bash
wc -c $TMPDIR/w/ex.txt; cut -c1-260 $TMPDIR/w/ex.txt | tail -n +40 | head -c 28000
```

```
43584 /tmp/claude-1001/w/ex.txt
Bird R-493 (Fig. 8) in the data set: False
Zips whose name mentions playback or song: []
Clusters on file are the authors' `goodclusters` in every folder: True

Raw files with the same checksum (a recording deposited twice): 0 ; largest share of spike times two sessions have in common: 1.6% (6077 and 6803)

MD5 of the files read (checksums.md5):

6eda8953ec4f1ba8b95febd801e0919f  1636_R951_101511_Juv1636XpLFP.zip
0ff0a1d7dfb2122bf21470a1a7c22b13  1649_R25_020210_Adult1649_RA.zip
5ba3db0da71c894475a97e6b103c7e2e  5804_O181_082609_Juvenile5804_X.zip
52c3574bcb3143631acc52e5e9909e0c  5846_O491_092911_Adult5846_X.zip
eea633e0456f661c68e54b9201d50c07  6015_O173_090709_Juvenile6015_X.zip
8bf6954dd629b9dcca5a6ec78dff5b0d  6035_O375_052510_Juvenile6035_X.zip
4ced3d3085d8ec028c2aff28afaf53e0  6077_O379_051410_Juvenile6077_X.zip
db86ec39045c62122b205acaf926c261  6091_O408_011811_6091Adult_X.zip
0565026df0dd64ddb1e65eeb04d86286  6216_O037_031109_Juvenile6216_X.zip
100011e94c73e33d5a1bec91ade45817  6293_O236_122010_Adult6293pair.zip
9185c45b66568c5217bd2076abdb63ac  6399_O365_081910_Adult_6399_X.zip
[... 315 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat img.py; mkdir -p figs; $TMPDIR/v/bin/python - <<'E'
import json,base64,os
n=json.load(open('executed/day-2011/reproduce_day_2011.ipynb'));i=0
for c in n['cells']:
    for o in c.get('outputs',[]):
        if 'image/png' in o.get('data',{}): open(f'figs/{i}.png','wb').write(base64.b64decode(o['data']['image/png'])); print(i,c['metadata'].get('tags')); i+=1
E
```

```
import nbformat,base64,sys
n=nbformat.read('devx.ipynb',4);k=0
for c in n.cells:
    for o in c.get('outputs',[]):
        if 'image/png' in o.get('data',{}): open(f'im{k}.png','wb').write(base64.b64decode(o.data['image/png'])); print(k,c.metadata.tags); k+=1
0 ['claim:fig4-hvcra-burst-captured']
1 ['claim:fig5b-collision']
2 ['claim:fig6c-waveforms-similar']
3 ['claim:fig6d-coclustering']
Shell cwd was reset to
```

**Agent calls Bash**

```bash
grep -nE "stands apart|none of which|as close to|as the farthest|farthest" $TMPDIR/w/{nb1.txt,final.py,rec.py} attempts/day-2011-01.yaml entries/day-2011/README.md; grep -nE "five minutes|two of them|to stream 13|runtime_minutes|minutes" $TMPDIR/w/{final.py,rec.py}; ls -la scripts; awk '/fig6c-waveforms/{f=1} f' $TMPDIR/w/ex.txt | sed -n '12,400p' | cut -c1-260
```

```
/tmp/claude-1001/w/final.py:103:with 0.20% violations. In the three dimensions of Fig. 6D it stands apart from the other events, none of which lies as close to the
/tmp/claude-1001/w/final.py:104:spontaneous spikes as the farthest of those do. The collided spikes lie within the spontaneous cloud (97%). The antidromic ones only
/tmp/claude-1001/w/final.py:105:partly do: 69% are no farther from its centre than its farthest spike, and they are shifted away from the noise, not towards it. The
/tmp/claude-1001/w/rec.py:39:o('fig6d-coclustering','partially_reproduced',"The cluster that holds the three groups passes the quantitative criteria under every reading (violations 0.20%). In the three dimensions of Fig. 6D no other event is as close to the spontaneous spikes as their own farthest spike. 97% of the collided spikes are within that distance, and 69% of the antidromic ones, whose median distance is 3.99 against 1.48. They are shifted away from the other events. The criterion asks for them to lie within the spontaneous cloud, which holds in part. 49 of 52 stimuli outside collisions drove the cluster; in the other three the events near the latency are unsorted.",
attempts/day-2011-01.yaml:279:    (violations 0.20%). In the three dimensions of Fig. 6D no other event is as close to the spontaneous
attempts/day-2011-01.yaml:280:    spikes as their own farthest spike. 97% of the collided spikes are within that distance, and 69% of
/tmp/claude-1001/w/final.py:183:- `reproduce_day_2011.ipynb`: the analysis. It takes about five minutes, two of them to stream 13 raw recordings.
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 22 21:34 scripts
Mean of samples 6 to 10 (0.27 to 0.45 ms, before the trough), median over spikes and 95% bootstrap interval (mV):
   antidromic   ch1 -3.3 (-5.8 to -0.3); ch2 -5.2 (-7.9 to -3.2); ch3 -11.2 (-16.3 to -7.0); ch4 -11.9 (-16.4 to -6.7)
   collided     ch1 0.7 (-2.0 to 3.5); ch2 0.4 (-2.6 to 2.9); ch3 -1.5 (-3.4 to 0.6); ch4 0.4 (-2.1 to 1.8)
   spontaneo
[... 148 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/figs/0.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/figs/3.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cat attempts/day-2011-01.yaml; grep -n -iE "handover|executed" docs/protocol.md | head -30
```

```
schema_version: 3
id: day-2011-01
datasets:
- archive: crcns
  id: am-1
  version: unversioned
  doi: 10.6080/K0SF2T3M
  relation: primary
paper: doi:10.1152/jn.00468.2011
date: 2026-12-22
entry: day-2011
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-6
    protocol: pilot-20
  runner:
[... 466 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && python - <<'E'
def r(f,a,b):
    s=open(f).read(); assert s.count(a)==1,(f,a,s.count(a)); open(f,'w').write(s.replace(a,b))
r('final.py',"it stands apart from the other events, none of which lies as close to the\nspontaneous spikes as the farthest of those do.","it stands apart from nearly all other events: 8 of 20,124 lie as close to the\nspontaneous spikes as the farthest of those do.")
r('final.py',"It takes about five minutes, two of them to stream 13 raw recordings.","It takes four to nine minutes, most of which can go to streaming 13 raw recordings, depending on the network.")
r('rec.py',"no other event is as close to the spontaneous spikes as their own farthest spike.","8 of the 20,124 other events are as close to the spontaneous spikes as their own farthest spike.")
E
cd - >/dev/null
sed -i 's/runtime_minutes: 6/runtime_minutes: 9/' entries/day-2011/entry.yaml
python $TMPDIR/w/final.py && $TMPDIR/v/bin/python $TMPDIR/w/build.py $TMPDIR/w/nb1f.txt entries/day-2011/reproduce_day_2011.ipynb && $TMPDIR/v/bin/python $TMPDIR/w/rec.py && sed -i "s/^date: '\(.*\)'/date: \1/" attempts/day-2011-01.yaml
cp $TMPDIR/w/ex.txt $TMPDIR/w/ex1.txt
(time timeout 3400 python tools/entry.py all entries/day-2011) 2>&1 | tail -6
$TMPDIR/v/bin/python $TMPDIR/w/show.py executed/day-2011/reproduce_day_2011.ipynb > $TMPDIR/w/ex.txt; diff $TMPDIR/w/ex1.txt $TMPDIR/w/ex.txt
grep -n "20,124" entries/day-2011/*.ipynb attempts/day-2011-01.yaml | cut -c1-200; grep -nP "\x{2014}|\brather\b" -r entries/day-2011 attempts/day-2011-01.yaml | head
```

```
22 {'reproduced': 11, 'partially_reproduced': 6, 'not_reproduced': 1, 'blocked': 4}
0 error(s)
pass  reproduce_day_2011.ipynb  (437 s)

real	7m31.421s
user	3m23.692s
sys	0m25.359s
2c2
< 29 sessions, 17 of adults over 130 days, loaded in 38 s
---
> 29 sessions, 17 of adults over 130 days, loaded in 39 s
86c86
< 13 raw recordings streamed in 408 s
---
> 13 raw recordings streamed in 307 s
388d387
< 
389a389
> 
524c524
[... 5 more lines not kept]
```

**Agent**

The second clean run gives identical numbers; only the timings differ. Next is the handover.

**Agent calls Bash**

```bash
python tools/entry.py handover entries/day-2011; echo "exit $?"; ls -R executed/day-2011/handover | head -30; git status --short | grep -E "entries|attempts|executed|claims|docs|tools"; git diff --stat; ls -la entries/day-2011; date -u
```

**Agent calls Bash**

```bash
sed -n 636,665p docs/protocol.md; python tools/entry.py check entries/day-2011
```

```
wrote executed/day-2011/handover
exit 0
executed/day-2011/handover:
day-2011.yaml
hvc.py
reproduce_day_2011.ipynb
?? attempts/day-2011-01.yaml
?? entries/day-2011/
total 272
drwxr-xr-x   3 runner runner   4096 Dec 22 22:26 .
drwxr-xr-x 524 runner runner  20480 Dec 22 21:48 ..
-rw-r--r--   1 runner runner   2558 Dec 22 22:26 README.md
drwxr-xr-x   2 runner runner   4096 Dec 22 22:27 __pycache__
-rw-r--r--   1 runner runner    836 Dec 22 22:26 entry.yaml
-rw-r--r--   1 runner runner  20380 Dec 22 22:26 hvc.py
-rw-r--r--   1 runner runner  82042 Dec 22 22:26 reproduce_day_2011.ipynb
-rw-r--r--   1 runner runner     54 Dec 22 22:00 requirements.in
-rw-r--r--   1 runner runner 130010 Dec 22 22:10 requirements.lock.txt
Tue Dec 22 22:35:01 UTC 2026
```

```
reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method."

### 6. Hand over for verification

Do not verify your own attempt. Give the verifier:

- the executed notebook with the conclusion cells and the summary removed;
- the helper module;
- the claims file.

`python tools/entry.py handover entries/<name>` builds these in
`executed/<name>/handover/` from the executed copy. The verifier also gets the
paper, under `paper/`, but checks the analysis against the claims file, and a
method detail the author took from the paper against the passage the author
cites. A place where the claims file misreads the paper is reported; the
revision adds it to `questions/<paper>.yaml` as a question for a reader, as in
step 1.6, and does not change the claim. A reader answers it after the
attempt, in an `answer` run started by hand; the claim's outcome stays as
tested on the claims file, and a later attempt takes up any change.
[... 11 more lines not kept]
```

**Agent**

The day-2011 attempt is finished through step 6. The full run and check pass with 0 errors, and the handover is in `executed/day-2011/handover/`. I have not verified my own work or committed anything.

## 1. Outcomes
There are 22 claims: 11 reproduced, 6 partially reproduced, 1 not reproduced and 4 blocked. "(A)" marks an outcome that rests on an assumption.

| Claim | Outcome | Measured (paper) |
|---|---|---|
| results-antidromic-yield | blocked, data missing | needs all 41 birds |
| results-final-sample | partially (A) | 13 units, 6 HVCX, 7 HVCRA, 9 animals (12, 5, 7, 9) |
| results-units-and-sessions | partially (A) | 127 units, 12 sessions, 4 to 21 each (134, 12, 5 to 21) |
| fig2-hvcx-ensemble | partially | 21 units (15) |
| fig3-hvcra-ensemble | partially | 17 units (15) |
| fig4-hvcra-burst-captured | reproduced (A) | 4 of 4 bursts complete |
| results-hvcra-burst-rate | blocked, methods underspecified | no named reading gives 248 ± 121 Hz |
| fig5a-example-latency | reproduced | 8.09 ms, 120 us (8.09, 119) |
| fig5b-collision | reproduced | antidromic spike in 0 of 31 collision trials, 49 of 52 others |
| results-latency-hvcx | reproduced (A) | 3.38 to 9.92, mean 5.34 ± 2.32 ms (3.4 to 9.9, 5.1 ± 2.4) |
| results-latency-hvcra | reproduced (A) | 3.52 to 8.09, mean 5.40 ± 1.80 ms (3.5 to 8.1, 5.4 ± 1.7) |
| results-latency-variability | reproduced (A) | 0.081 ± 0.032 and 0.073 ± 0.027 ms (0.078 ± 0.035, 0.072 ± 0.027) |
| fig6ab-hvcra-cluster-isolated | partially | passes the cut-offs, but not the printed values on 12 features |
| fig6c-waveforms-similar | reproduced | 49, 30 and 274 spikes (53, 30, 274) |
| fig6d-coclustering | partially | 97% of collided and 69% of antidromic spikes within the spontaneous cloud |
| fig7-three-hvcx-simultaneous | reproduced | 9.47, 10.85, 6.68 ms (same) |
| fig8-unit-prefers-bos | blocked, data missing | bird R-493 absent |
| fig8-hvcx-precise-to-bos | blocked, data missing | bird R-493 absent |
| fig9ab-active-in-population-bursts | reproduced (A) | 6 of 6 HVCX, 4 of 7 HVCRA |
| fig9c-hvcx-conditional-probability | reproduced | 83 pairs (86); holds in all readings and seeds |
| fig9d-hvcra-conditional-probability | reproduced | 53 pairs (43); holds in all readings and seeds |
| fig9cd-probability-values | not reproduced | medians 0.0069 and 0.0172 (0.034, 0.027) |

The latency variability match is fragile: the HVCX SD fails under every other choice of trials I tried.

## 2. Data set, assumptions and questions
**Major findings**
- **Spike times:** `spktimes` covers different periods on different tetrodes in eight sessions. In session 1649 they do not overlap at all.
- **Stimulus times:** some are marked about 0.8 ms late in sessions 6741, 8588 and 6644, which shortens latencies.
- **Stimulus details:** the target and current of each stimulus are not given.
- **Missing session:** the Fig. 8 playback session is not in the deposit.

**Minor findings**
- The README latency for 6741 is 3.67 ms, but its spikes give 4.17 ms. Other README values also disagree with the files.
- The zip name of 6293 carries the wrong date.
- File variables and formats are poorly described.
- The paper's sample is not documented.

**Assumptions**
- The sample is the 12 adult sessions recorded before the paper was accepted.
- Cluster quality uses the 12 deposited features.
- Latencies use the authors' own trial lists. Session 6741 has none, so it uses a 3 SD window.
- The rule for "the unit's waveform" in Fig. 4 is mine.
- The population-burst window comes from the claims file.
- Spontaneous spikes come from the full spike trains, not `spktimes`.

**Questions for the authors**
1. Which 12 units are in the sample, and was isolation computed on energy and first component only? That set gives 0.00097 and 120.87, against the printed 0.001 and 120.9.
2. How are a burst and its rate defined? Limits of 7 to 9 ms would match.
3. How were antidromic spikes selected for the latency measures?
4. Which conditional probability and shuffle were used, and which 43 pairs are in Fig. 9D?
5. Are the bars of Fig. 9 means with SD? The HVCX bars match means, although the Methods say medians.

I asked no reader any questions.

## 3. Protocol and setup points
1. **Fixed feature set (fig6ab):** the claims file makes 12 features decisive although 8 give the printed values. I followed it and showed the 8 as a variant.
2. **Sessions after acceptance:** the protocol does not say whether they may be excluded. I excluded five and showed them as a variant.
3. **All named readings fail but one in between matches (burst rate):** it is unclear whether this is not reproduced or blocked. I blocked it.
4. **Undefined isolation distance:** clusters holding over half of a tetrode's events have none. I counted all three as passing.
5. **Zero tolerance on counts (Figs. 2 and 3):** partially or not reproduced is a judgement. I chose partially, as the neuron and its large ensemble are there.
6. **"Within the cloud" (fig6d):** this has no number. I used Mahalanobis distance, with the farthest spontaneous spike as the edge.
7. **Medians only (fig9cd):** the means can only be a variant, so I recorded not reproduced and reported the match as a finding.
8. **`crcns.md`:** it has no advice on large raw files and expects a `docs/` folder, but am-1 keeps its documentation at top level. I read each raw file with one range request.

## 4. Runtime and failures
- **Runtime:** the notebook took 7.2 minutes in the last run and 8.8 in the one before, with identical results. Streaming raw recordings took 5 to 7 of those, so I declared 9 minutes.
- **Failed run:** the first full run stopped on an undefined name in the Fig. 6D cell, now fixed.
- **Corrected text:** my Fig. 6D conclusion said no other event lay as close as the farthest spontaneous spike. The output shows 8 of 20,124 do, so I corrected the notebook and record and re-ran. The outcome did not change.

The new files are `entries/day-2011/` and `attempts/day-2011-01.yaml`.

## End of run

76 turns, 52 minutes, $7.49 at API prices, result: success.
