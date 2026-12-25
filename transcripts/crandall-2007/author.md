# crandall-2007 · author · run 51164875808

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls . docs docs/archives paper claims entries attempts tools entries/fouke-2025; wc docs/*.md docs/archives/crcns.md paper/* README.md claims/crandall-2007.yaml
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

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat claims/crandall-2007.yaml
```

```
<persisted-output>
Output too large (42.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/9a7bf7a9-6dfb-4729-959e-ca68fa30123b/tool-results/bbnqfe98d.txt

Preview (first 2KB):
# Claims for Crandall, Aoki & Nick (2007), J Neurophysiol 97:806-816, "Developmental Modulation of
# the Temporal Relationship Between Brain and Behavior", doi:10.1152/jn.00907.2006.
#
# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-22, protocol as stated in docs/protocol.md.
#
# Text read: the version of record, paper/10.1152-jn.00907.2006.txt (main text, Methods, legends,
# Table 1). PDF pages 2 to 7, 9 and 10 were rendered to read the figure axes, Table 1 and the
# symbols the text garbles ("<", ">", "+/-", "=" all print as one unknown character).
# Not supplied: the online supplement (Supplementary Figs. 1 to 6, Supplementary Videos 1 to 3).
# The main results rest on the main text. Four claims lean on the supplement and say so:
# burst-threshold-robust, supfig3-second-juvenile, supfig4-similarity-correlation and
# prepostmotor-phasic-all-stimuli.
# Code: the paper links none ("custom-written Matlab functions (by TA Nick)"), so none was read.
# The data set's own description says that a ToolBox of the laboratory's Matlab analysis code
# comes with the data. It is part of the data set's files, so this reader did not open it. Where it
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 21000 claims/crandall-2007.yaml
```

```
# Claims for Crandall, Aoki & Nick (2007), J Neurophysiol 97:806-816, "Developmental Modulation of
# the Temporal Relationship Between Brain and Behavior", doi:10.1152/jn.00907.2006.
#
# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-22, protocol as stated in docs/protocol.md.
#
# Text read: the version of record, paper/10.1152-jn.00907.2006.txt (main text, Methods, legends,
# Table 1). PDF pages 2 to 7, 9 and 10 were rendered to read the figure axes, Table 1 and the
# symbols the text garbles ("<", ">", "+/-", "=" all print as one unknown character).
# Not supplied: the online supplement (Supplementary Figs. 1 to 6, Supplementary Videos 1 to 3).
# The main results rest on the main text. Four claims lean on the supplement and say so:
# burst-threshold-robust, supfig3-second-juvenile, supfig4-similarity-correlation and
# prepostmotor-phasic-all-stimuli.
# Code: the paper links none ("custom-written Matlab functions (by TA Nick)"), so none was read.
# The data set's own description says that a ToolBox of the laboratory's Matlab analysis code
# comes with the data. It is part of the data set's files, so this reader did not open it. Where it
# settles a detail named open below, the order of docs/protocol.md (Reader, step 2) applies.
# The data description (paper/am-2.data-description.txt) was read only to know what the data set
# is meant to hold; no claim comes from it.
#
[... 299 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +21001 claims/crandall-2007.yaml
```

```
stic: F(24,15825) = 92.2
    p: 0.0001
    p_relation: "<"
    n: bird Blue-70; 22,527 motifs over 37 days in Figure 3
  criterion: As fig3d-duration-falls-with-age, with burst rate per motif (the unit the error degrees
    of freedom show) under both readings of O5. Reproduced when the ANOVA has p < 0.05 and the mean
    of the daily means after 85 days is higher than that before 80 days.
- id: fig3de-transition-and-plateau
  statement: In Blue-70 the change from long bursts at a low rate to short bursts at a higher rate
    falls at about 80 to 85 days, and both measures plateau at adult values at about 90 days, with
    day-by-day shaping and no abrupt crystallization.
  source: Figure 3, D and E; Results, HVC vocal activity is sculpted daily during song development,
    paragraph 1
  quote: An abrupt crystallization of HVC activity was not observed, but instead motif burst duration
    and rate were shaped daily and plateaued at adult values at the approximate time of song
    crystallization (about 90 days) ... Comparison across all days revealed a transition from long
    bursts at a low rate to short bursts at a higher rate at about 80-85 days
  depends_on:
  - fig3d-duration-falls-with-age
  - fig3e-rate-rises-with-age
[... 269 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper entries/fouke-2025 papers papers/datasets/crandall* papers/author-notes questions/crandall* 2>&1 | head -60; ls questions | wc -l; cat paper/am-2.data-description.txt; wc paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat docs/archives/crcns.md; cat docs/archives.md | head -c 12000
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
[... 82 more lines not kept]
```

**Agent calls Bash**

```bash
cat paper/10.1152-jn.00907.2006.txt | head -640
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat entries/fouke-2025/{README.md,entry.yaml,requirements.in}; cat attempts/fouke-2025-01.yaml | head -c 26000; cat papers/datasets/crandall-2007.yaml; head -c 6000 README.md
```

```
<persisted-output>
Output too large (34.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/9a7bf7a9-6dfb-4729-959e-ca68fa30123b/tool-results/b21dxmvr0.txt

Preview (first 2KB):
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
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
nproc; free -g|head -2; curl -s "https://crcnsarchive.s3-us-west-2.amazonaws.com/?list-type=2&prefix=am-2/" | sed 's/<Contents>/\n/g' | sed 's/<[^>]*>/ /g'; curl -s https://crcnsarchive.s3-us-west-2.amazonaws.com/am-2/checksums.md5 | head -40; which python uv; python -c "import fsspec,scipy,numpy;print('ok')"
```

Result: the fetched text is not kept.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1152-jn.00907.2006.txt",
 "offset": 90,
 "limit": 460
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat entries/fouke-2025/{entry.yaml,requirements.in}; head -c 3500 attempts/fouke-2025-01.yaml; echo; echo ------; grep -n "^findings\|^provenance\|^verif\|^inputs\|^summary" attempts/fouke-2025-01.yaml; sed -n '/^findings/,$p' attempts/fouke-2025-01.yaml | head -c 7000; cat papers/datasets/crandall-2007.yaml; ls schemas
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
[... 196 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && uv venv -q v && uv pip install -q --python v/bin/python numpy scipy fsspec aiohttp requests matplotlib nbformat h5py && cat > tb.py <<'E'
import fsspec,zipfile
B="https://crcnsarchive.s3-us-west-2.amazonaws.com/am-2/"
z=zipfile.ZipFile(fsspec.open(B+"ToolBox.zip",block_size=2**20).open())
for i in z.infolist():
    print("=====",i.filename,i.file_size)
    if i.filename.endswith(('.m','.txt')) and '__MACOSX' not in i.filename: print(z.read(i).decode('latin1'))
E
v/bin/python -I tb.py
```

```
===== ToolBox/ 0
===== ToolBox/.DS_Store 6148
===== __MACOSX/ 0
===== __MACOSX/ToolBox/ 0
===== __MACOSX/ToolBox/._.DS_Store 120
===== ToolBox/findvocs2.m 15178
function findvocs2(ext)
%form: findvocs2(ext)
%
%This function finds songs, calls, etc etc in dat files from Nicklab_Main.vi and converts
%them to wav files and saves them in directory data or analysis_results, depending on machine, qanimalname-date.
%
%This function saves syllables with minspace between them as one file.
%The q and later version does NOT have a movement screen, with the expectation that
%that will be done later. This version enables ALL vocalizations to be
%identified, not just pristine ones.  


if ~exist('eeg','var')
    eeg=1;
[... 569 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && cat > ls.py <<'E'
import fsspec,zipfile,collections,pickle
B="https://crcnsarchive.s3-us-west-2.amazonaws.com/am-2/"
allf={}
for n in "Blue15 Blue70_1 Blue70_2 Blue70_3 Orange222 White293 blk161 bu46 bu57 bu81 r87".split():
    z=zipfile.ZipFile(fsspec.open(B+n+".zip",block_size=2**20).open())
    L=[(i.filename,i.file_size,i.compress_size,i.header_offset,i.compress_type) for i in z.infolist()]
    allf[n]=L
    d=collections.OrderedDict()
    for f in L:
        if '__MACOSX' in f[0] or f[0].endswith('/'): continue
        k=(f[0].rsplit('/',1)[0],f[0].rsplit('.',1)[-1]); a=d.setdefault(k,[0,0,0,f[0]]); a[0]+=1;a[1]+=f[1];a[2]+=f[2]
    print("==",n,len(L))
    for k,a in d.items(): print("  ",k,a[0],"unz %.0fMB z %.0fMB"%(a[1]/1e6,a[2]/1e6),a[3].rsplit('/',1)[-1])
pickle.dump(allf,open('files.pkl','wb'))
E
v/bin/python -I ls.py; date -u
```

```
== Blue15 594
   ('Blue15', 'DS_Store') 1 unz 0MB z 0MB .DS_Store
   ('Blue15/sngbu151217wtrig2a02-May082522', 'mat') 1 unz 1MB z 1MB sng132954_1217v9.mat
   ('Blue15/sngbu151230wtrig1a02-May102400', 'mat') 122 unz 123MB z 123MB sng092604_1230v3.mat
   ('Blue15/sngbu151230wtrig1b02-May114202', 'mat') 136 unz 140MB z 140MB sng070205_1230v2.mat
   ('Blue15/sngbu151230wtrig2a02-May124754', 'mat') 215 unz 271MB z 271MB sng122748_1230v8.mat
   ('Blue15/sngbu151230wtrig2b02-May145828', 'mat') 110 unz 150MB z 150MB sng150456_1230v2.mat
== Blue70_1 7056
   ('Blue70_1', 'DS_Store') 1 unz 0MB z 0MB .DS_Store
   ('Blue70_1/sngbu700417wtrigA28-Apr095143', 'mat') 40 unz 38MB z 38MB sng084208_0417v5.mat
   ('Blue70_1/sngbu700418wtrigA28-Apr134840', 'mat') 24 unz 35MB z 35MB sng075501_0418v11.mat
   ('Blue70_1/sngbu700419wtrigA28-Apr173947', 'mat') 209 unz 253MB z 253MB sng075441_0419v10.mat
   ('Blue70_1/sngbu700419wtrigB28-Apr181751', 'mat') 341 unz 329MB z 329MB sng092058_0419v6.mat
   ('Blue70_1/sngbu700420wtrigA28-Apr215905', 'mat') 412 unz 449MB z 449MB sng075604_0420v11.mat
   ('Blue70_1/sngbu700422wtrigA29-Apr063425', 'mat') 598 unz 660MB z 660MB sng075614_0422v5.mat
   ('Blue70_1/sngbu700423wtrigB29-Apr151811', 'mat') 527 unz 593MB z 593MB sng145520_0423v1.mat
   ('Blue70_1/sngbu700424wtrigA29-Apr163829', 'mat') 251 unz 284MB z 284MB sng075545_0424v6.mat
   ('Blue70_1/sngbu700425wtrigB30-Apr003831', 'mat') 61 unz 58MB z 58MB sng144507_0425v1.mat
   ('Blue70_1/sngbu700426wtrigA10-May222904', 'mat') 418 unz 396MB z 397MB sng070134_0426v13.mat
   ('Blue70_1/sngbu700426wtrigB11-May000900', 'mat') 725 unz 778MB z 778MB sng104951_0426v1.mat
[... 177 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && cat > peek.py <<'E'
import fsspec,zipfile,io,time,numpy as np,scipy.io as sio
B="https://crcnsarchive.s3-us-west-2.amazonaws.com/am-2/"
def op(n,bs=2**23): return zipfile.ZipFile(fsspec.open(B+n+".zip",block_size=bs).open())
for n,sub in [("blk161","0307wtrigA"),("bu81","0221"),("bu81","0224"),("bu81","0311wtrigA"),("Blue15","1217"),("r87","0115"),("Orange222","0417"),("White293","0913"),("bu46","0108wtrigA"),("bu57","0128wtriga"),("Blue70_1","0417")]:
    z=op(n); L=[i for i in z.infolist() if sub in i.filename and i.filename.endswith('.mat')]
    t=time.time(); by=0
    for k,i in enumerate(L[:12]):
        b=z.read(i); by+=len(b); m=sio.loadmat(io.BytesIO(b))
        if k==0:
            print("==",i.filename,[ (q,v.shape,v.dtype) for q,v in m.items() if q[0]!='_'], m['__header__'])
            for q,v in m.items():
                if q[0]!='_' and v.dtype!=object: v=v.astype(float).ravel(); print("   ",q,"mean %.3g sd %.3g min %.3g max %.3g"%(v.mean(),v.std(),v.min(),v.max()), v[:4])
    print("   %.1f MB/s"%(by/1e6/(time.time()-t)))
E
v/bin/python -I peek.py
```

```
Exit code 1
== blk161/sngblk1610307wtrigA23-Mar125009/sng072401_0307v2.mat [('e1', (1, 70275), dtype('<i2')), ('e2', (1, 70275), dtype('<i2')), ('e3', (1, 70275), dtype('<i2')), ('ref', (1, 70275), dtype('<i2')), ('sng', (70275, 1), dtype('<i2'))] b'MATLAB 5.0 MAT-file, Platform: PCWIN, Created on: Thu Mar 23 12:51:29 2006'
    e1 mean -11.1 sd 497 min -3.05e+03 max 3.16e+03 [377. 614. 187. 161.]
    e2 mean -11.5 sd 522 min -4.47e+03 max 3.28e+03 [458. 548. 438. 103.]
    e3 mean -346 sd 2.86e+03 min -1.04e+04 max 1.01e+04 [-899. -948. -958. -991.]
    ref mean -75.7 sd 480 min -3.99e+03 max 5.34e+03 [-1006. -1166. -1029.  -839.]
    sng mean -38.7 sd 276 min -3.93e+03 max 2.5e+03 [ 7. 11.  7.  3.]
   8.6 MB/s
Traceback (most recent call last):
  File "/tmp/claude-1001/peek.py", line 8, in <module>
    b=z.read(i); by+=len(b); m=sio.loadmat(io.BytesIO(b))
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/zipfile/__init__.py", line 1646, in read
    with self.open(name, "r", pwd) as fp:
         ~~~~~~~~~^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/zipfile/__init__.py", line 1704, in open
    raise BadZipFile("Bad magic number for file header")
zipfile.BadZipFile: Bad magic number for file header
```

**Agent**

`bu81.zip` is over 4 GB but seems to lack zip64 offsets, so `zipfile` misplaces its members. I'll check whether unwrapping the offsets fixes it.

**Agent calls Bash**

```bash
cd $TMPDIR && cat > rd.py <<'E'
import fsspec,zipfile,io,time,numpy as np,scipy.io as sio,struct
B="https://crcnsarchive.s3-us-west-2.amazonaws.com/am-2/"
def op(n,bs=2**23):
    z=zipfile.ZipFile(fsspec.open(B+n+".zip",block_size=bs).open())
    c=z._start_disk if hasattr(z,'_start_disk') else None
    k=0; prev=-1; ch=0
    L=z.infolist(); raw=[i.header_offset % 2**32 for i in L]
    for i,r in zip(L,raw):
        if r<prev: k+=1
        prev=r; t=r+k*2**32
        if t!=i.header_offset: ch+=1
        i.header_offset=t
        if hasattr(i,'_end_offset'): i._end_offset=None
    print(n,"members",len(L),"wraps",k,"changed",ch,"raw monotone")
    return z
E
sed -i '1,3d' peek.py; sed -i '1i import sys; sys.path.insert(0,sys.argv[1])\nfrom rd import *' peek.py; v/bin/python -I peek.py $PWD
```

```
Exit code 1
blk161 members 969 wraps 0 changed 0 raw monotone
== blk161/sngblk1610307wtrigA23-Mar125009/sng072401_0307v2.mat [('e1', (1, 70275), dtype('<i2')), ('e2', (1, 70275), dtype('<i2')), ('e3', (1, 70275), dtype('<i2')), ('ref', (1, 70275), dtype('<i2')), ('sng', (70275, 1), dtype('<i2'))] b'MATLAB 5.0 MAT-file, Platform: PCWIN, Created on: Thu Mar 23 12:51:29 2006'
    e1 mean -11.1 sd 497 min -3.05e+03 max 3.16e+03 [377. 614. 187. 161.]
    e2 mean -11.5 sd 522 min -4.47e+03 max 3.28e+03 [458. 548. 438. 103.]
    e3 mean -346 sd 2.86e+03 min -1.04e+04 max 1.01e+04 [-899. -948. -958. -991.]
    ref mean -75.7 sd 480 min -3.99e+03 max 5.34e+03 [-1006. -1166. -1029.  -839.]
    sng mean -38.7 sd 276 min -3.93e+03 max 2.5e+03 [ 7. 11.  7.  3.]
   8.5 MB/s
bu81 members 12140 wraps 3 changed 11434 raw monotone
== bu81/sngbu810221wtrig28-Mar220312/sng070851_0221v2.mat [('e1', (1, 97473), dtype('<i2')), ('e2', (1, 97473), dtype('<i2')), ('e3', (1, 97473), dtype('<i2')), ('ref', (1, 97473), dtype('<i2')), ('sng', (97473, 1), dtype('<i2'))] b'MATLAB 5.0 MAT-file, Platform: PCWIN, Created on: Tue Mar 28 22:04:27 2006'
    e1 mean 545 sd 896 min -4.04e+03 max 4.72e+03 [-610. -700.  437.  350.]
    e2 mean 596 sd 1.21e+03 min -8.38e+03 max 8.41e+03 [ 299. 1375.  357.   18.]
    e3 mean 43.8 sd 2.62e+03 min -9.34e+03 max 8.74e+03 [-1641. -1155.  -966. -1211.]
    ref mean 111 sd 521 min -7e+03 max 7.32e+03 [820. 448. 208. 569.]
    sng mean 26.3 sd 353 min -3.58e+03 max 2.51e+03 [87. 86. 77. 75.]
   12.8 MB/s
bu81 members 12140 wraps 3 changed 11434 raw monotone
== bu81/sngbu810224wtrigB29-Mar004820/sng095630_0224v4.mat [('e1', (1, 68315), dtype('<i2')), ('e2', (1, 68315), dtype('<i2')), ('e3', (1, 68315), dtype('<i2')), ('ref', (1, 68315), dtype('<i2')), ('sng', (68315, 1), dtype('<i2'))] b'MATLAB 5.0 MAT-file, Platform: PCWIN, Created on: Wed Mar 29 01:05:24 2006'
    e1 mean 586 sd 780 min -2.79e+03 max 4.22e+03 [ 569. 1350. 1113. 1310.]
[... 39 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && cat > off.py <<'E'
import sys; sys.path.insert(0,sys.argv[1])
import fsspec,zipfile
from rd import B
for n in "Blue15 Blue70_1 Blue70_2 Blue70_3 Orange222 White293 blk161 bu46 bu57 bu81 r87".split():
    f=fsspec.open(B+n+".zip",block_size=2**20).open(); z=zipfile.ZipFile(f)
    e=zipfile._EndRecData(f); L=z.infolist(); o=[i.header_offset for i in L]
    concat=e[9]-e[5]-e[6]
    print(n,"size",f.size,"cd_off",e[6],"concat",concat,"n",e[4],len(L),"first",o[:3],"descents",sum(b<a for a,b in zip(o,o[1:])), "sig64", e[0])
E
v/bin/python -I off.py $PWD
```

```
Blue15 size 686024573 cd_off 685955877 concat 0 n 594 594 first [0, 53, 1704] descents 0 sig64 b'PK\x05\x06'
Blue70_1 size 7400508232 cd_off 3104715931 concat 4294967296 n 7056 7056 first [4294967296, 4294967351, 4294968646] descents 1 sig64 b'PK\x05\x06'
Blue70_2 size 9325619384 cd_off 734617834 concat 8589934592 n 9117 9117 first [8589934592, 8589934647, 8589935360] descents 2 sig64 b'PK\x05\x06'
Blue70_3 size 10919208681 cd_off 2328058113 concat 8589934592 n 10390 10390 first [8589934592, 8589934647, 8589935323] descents 2 sig64 b'PK\x05\x06'
Orange222 size 2024537037 cd_off 2045310268 concat -20971520 n 1685 1685 first [-20971520, -20971464, -20970880] descents 0 sig64 b'PK\x05\x06'
White293 size 1795319298 cd_off 1795107173 concat 0 n 1821 1821 first [0, 55, 899] descents 0 sig64 b'PK\x05\x06'
blk161 size 482484224 cd_off 482370121 concat 0 n 969 969 first [0, 53, 809] descents 0 sig64 b'PK\x05\x06'
bu46 size 1288198551 cd_off 1288075494 concat 0 n 1093 1093 first [0, 51, 2590] descents 0 sig64 b'PK\x05\x06'
bu57 size 1785840112 cd_off 1785673766 concat 0 n 1482 1482 first [0, 51, 2489] descents 0 sig64 b'PK\x05\x06'
bu81 size 13834209185 cd_off 947932637 concat 12884901888 n 12140 12140 first [12884901888, 12884901939, 12884903940] descents 3 sig64 b'PK\x05\x06'
r87 size 59798592 cd_off 59791536 concat 0 n 66 66 first [0, 50, 1605] descents 0 sig64 b'PK\x05\x06'
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && cat > gap.py <<'E'
import sys; sys.path.insert(0,sys.argv[1])
import fsspec,zipfile,hashlib,time,urllib.request
from rd import B
n="Orange222"
f=fsspec.open(B+n+".zip",block_size=2**16).open(); z=zipfile.ZipFile(f); L=z.infolist()
c=-20971520; raw=[i.header_offset-c for i in L]
def ok(o,name):
    f.seek(o); h=f.read(30+len(name)); return h[:4]==b'PK\x03\x04' and h[30:]==name.encode()
lo,hi=0,len(L)-1
while hi-lo>1:
    m=(lo+hi)//2
    if ok(raw[m],L[m].filename): lo=m
    else: hi=m
print("last ok at stored offset",lo,L[lo].filename,raw[lo])
j=lo+1
while not ok(raw[j]+c,L[j].filename): j+=1
print("first ok at shifted",j,L[j].filename,raw[j],"lost members",[ (L[k].filename,L[k].file_size) for k in range(lo,j)])
t=time.time(); h=hashlib.md5(); 
r=urllib.request.urlopen(B+n+".zip"); s=0
while (b:=r.read(2**22)): h.update(b); s+=len(b)
print(h.hexdigest(),s,"%.0f MB/s"%(s/1e6/(time.time()-t)))
E
v/bin/python -I gap.py $PWD
cat > thr.py <<'E'
import urllib.request,time,sys
from concurrent.futures import ThreadPoolExecutor as P
U="https://crcnsarchive.s3-us-west-2.amazonaws.com/am-2/Blue70_3.zip"
def g(k):
    r=urllib.request.Request(U,headers={"Range":"bytes=%d-%d"%(k*2**25,(k+1)*2**25-1)}); return len(urllib.request.urlopen(r).read())
for w in (1,4,12):
    t=time.time(); s=sum(P(w).map(g,range(w*4))); print(w,"%.0f MB/s"%(s/1e6/(time.time()-t)))
E
v/bin/python -I thr.py
```

```
last ok at stored offset 119 Orange222/sngo2220417wtrig30-Apr004632/sng174734_0417v6.mat 156465164
first ok at shifted 135 Orange222/sngo2220417wtrig30-Apr004632/sng181052_0417v3.mat 178795864 lost members [('Orange222/sngo2220417wtrig30-Apr004632/sng174734_0417v6.mat', 1283466), ('Orange222/sngo2220417wtrig30-Apr004632/sng174928_0417v6.mat', 1578911), ('Orange222/sngo2220417wtrig30-Apr004632/sng175101_0417v1.mat', 2222082), ('Orange222/sngo2220417wtrig30-Apr004632/sng175101_0417v2.mat', 1275578), ('Orange222/sngo2220417wtrig30-Apr004632/sng175101_0417v3.mat', 1331893), ('Orange222/sngo2220417wtrig30-Apr004632/sng180017_0417v4.mat', 1830517), ('Orange222/sngo2220417wtrig30-Apr004632/sng180342_0417v2.mat', 1907971), ('Orange222/sngo2220417wtrig30-Apr004632/sng180409_0417v1.mat', 1372758), ('Orange222/sngo2220417wtrig30-Apr004632/sng180409_0417v2.mat', 1319647), ('Orange222/sngo2220417wtrig30-Apr004632/sng180409_0417v3.mat', 1037336), ('Orange222/sngo2220417wtrig30-Apr004632/sng180409_0417v4.mat', 949446), ('Orange222/sngo2220417wtrig30-Apr004632/sng181011_0417v1.mat', 1118472), ('Orange222/sngo2220417wtrig30-Apr004632/sng181011_0417v2.mat', 1246029), ('Orange222/sngo2220417wtrig30-Apr004632/sng181011_0417v3.mat', 1105454), ('Orange222/sngo2220417wtrig30-Apr004632/sng181052_0417v1.mat', 1417809), ('Orange222/sngo2220417wtrig30-Apr004632/sng181052_0417v2.mat', 1324709)]
3ebf7af7412dd2707a68f90876372f09 2024537037 45 MB/s
1 21 MB/s
4 84 MB/s
12 238 MB/s
Shell cwd was reset to
```

**Agent calls Bash**

```bash
mkdir -p entries/crandall-2007 && cd entries/crandall-2007 && cat > hvc.py <<'E'
"""Loading for CRCNS:am-2."""
import asyncio, io, re, struct, zipfile, zlib
from concurrent.futures import ThreadPoolExecutor
import fsspec, numpy as np, scipy.io as sio

BUCKET = "https://crcnsarchive.s3-us-west-2.amazonaws.com/am-2/"
FS = 44100


def members(zipname):
    """Every .mat member of a zip: (name, true offset, compressed size, method)."""
    f = fsspec.open(BUCKET + zipname + ".zip", block_size=2**20).open()
    e = zipfile._EndRecData(f)
    concat = e[9] - e[5] - e[6]          # what zipfile added to each stored offset
    z = zipfile.ZipFile(f)
    out, k, prev = [], 0, -1
    for i in z.infolist():
        stored = (i.header_offset - concat) % 2**32
        if stored < prev:
            k += 1                        # the 32-bit offset wrapped
        prev = stored
        if i.filename.endswith(".mat") and "__MACOSX" not in i.filename:
            out.append((i.filename, stored + k * 2**32, i.compress_size, i.compress_type))
    return out


def fetch(zipname, mem, shift=0):
    """Bytes of consecutive members, read as one range and unpacked in memory."""
    url = BUCKET + zipname + ".zip"
    a = mem[0][1] + shift
    b = mem[-1][1] + shift + mem[-1][2] + 30 + 400
    fs = fsspec.filesystem("http")
    buf = fs.cat_file(url, start=a, end=b)
    out = {}
    for name, off, csize, method in mem:
        p = off + shift - a
        if buf[p:p+4] != b"PK\x03\x04":
            out[name] = None; continue
        n, x = struct.unpack("<HH", buf[p+26:p+30])
        raw = buf[p+30+n+x:p+30+n+x+csize]
        try:
            raw = zlib.decompress(raw, -15) if method == 8 else raw
            m = sio.loadmat(io.BytesIO(raw))
            out[name] = {k: m[k].ravel() for k in ("e1", "e2", "e3", "ref", "sng") if k in m}
        except Exception as err:
            out[name] = None
    return out
E
cd $TMPDIR && uv pip install -q --python v/bin/python pymupdf
cat > spec.py <<'E'
import sys; sys.path.insert(0,sys.argv[1])
import hvc,re,numpy as np,matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from scipy.signal import spectrogram
from concurrent.futures import ThreadPoolExecutor as P
J=[("blk161","0308wtrigA"),("Orange222","0420wtrigB"),("r87","0119"),("White293","0920wtrigB"),("Blue15","1230wtrig2b"),("bu46","0113"),("bu57","0206|0207|0205"),("Blue70_1","0505"),("bu81","0318wtrigB")]
def one(j):
    n,s=j; M=[m for m in hvc.members(n) if re.search(s,m[0].split('/')[1])]
    M=sorted(M,key=lambda m:-m[2]); M=M[2:len(M):max(1,len(M)//14)][:8]
    sh=-20971520 if n=="Orange222" else 0
    return n,[(m[0],hvc.fetch(n,[m],sh)[m[0]]) for m in M]
for n,R in P(9).map(one,J):
    fig,ax=plt.subplots(8,1,figsize=(20,22))
    for a,(nm,d) in zip(ax,R):
        if d is None: a.set_title("bad "+nm); continue
        x=d["sng"].astype(float); f,t,S=spectrogram(x,44100,nperseg=512,noverlap=384); k=f<9000
        L=10*np.log10(S[k]+1e-3); a.imshow(L,origin="lower",aspect="auto",extent=[0,t[-1],0,9],vmin=np.percentile(L,40),vmax=L.max()-5,cmap="gray_r"); a.set_xlim(0,3.5); a.set_xticks(np.arange(0,3.5,.1)); a.tick_params(labelsize=6); a.set_title(nm.split('/',1)[1],fontsize=8)
    plt.tight_layout(); plt.savefig("sp_%s.png"%n,dpi=60); plt.close()
import pymupdf
d=pymupdf.open(sys.argv[2])
for p in (3,4,6): d[p].get_pixmap(dpi=110).save("pg%d.png"%(p+1))
E
time v/bin/python -I spec.py $OLDPWD $OLDPWD/../../paper/10.1152-jn.00907.2006.pdf; echo $TMPDIR
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pg4.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pg5.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/sp_blk161.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/sp_Orange222.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/sp_r87.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/sp_White293.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/sp_Blue15.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/sp_bu46.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/sp_bu57.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/sp_Blue70_1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/sp_bu81.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR && cat > spec2.py <<'E'
import sys; sys.path.insert(0,sys.argv[1])
import hvc,re,numpy as np,matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from scipy.signal import spectrogram
from concurrent.futures import ThreadPoolExecutor as P
def get(j):
    n,s,k=j; M=[m for m in hvc.members(n) if re.search(s,m[0].split('/')[1])]
    M=sorted(M,key=lambda m:-m[2])[:k]; return [(m[0],hvc.fetch(n,[m])[m[0]]) for m in M]
R=sum(P(6).map(get,[("blk161","0309",3),("bu81","0224",1),("bu81","0223",5),("bu81","0221",4),("bu57","0207",3),("Blue15","1217",1),("bu57","0127",1)]),[])
fig,ax=plt.subplots(len(R),1,figsize=(20,2.4*len(R)))
for a,(nm,d) in zip(ax,R):
    x=d["sng"].astype(float); f,t,S=spectrogram(x,44100,nperseg=512,noverlap=384); k=f<9000
    L=10*np.log10(S[k]+1e-3); a.imshow(L,origin="lower",aspect="auto",extent=[0,t[-1],0,9],vmin=np.percentile(L,40),vmax=L.max()-5,cmap="gray_r"); a.set_xlim(0,3.5); a.set_xticks(np.arange(0,3.5,.1)); a.tick_params(labelsize=6); a.set_title(nm,fontsize=8)
plt.tight_layout(); plt.savefig("sp2.png",dpi=55)
E
v/bin/python -I spec2.py $OLDPWD/entries/crandall-2007; date -u
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pg7.png"
}
```

```
Tue Dec 22 20:53:58 UTC 2026
Shell cwd was reset to
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/sp2.png"
}
```

Result: no output.

## Prompt

[Image: original 1100x2376, displayed at 926x2000. Multiply coordinates by 1.19 to map to original image.]

**Agent calls Bash**

```bash
cd entries/crandall-2007 && cat > hvc.py <<'E'
"""Loading and measures for CRCNS:am-2 (Crandall, Aoki & Nick 2007).

Where each parameter comes from. "Methods CPA n" is Methods, Chronic population analysis,
paragraph n, of the paper; "O1" to "O8" are the open points of claims/crandall-2007.yaml.

  song envelope        1 to 8 kHz band-pass, rectify, 50 Hz low-pass (Methods CPA 4)
  neural envelope      300 to 6,000 Hz band-pass, rectify, 50 Hz low-pass (Methods CPA 5)
  filters              FIR, Hamming window ("fixed-impulse response hamming", Methods CPA 4)
  low-pass order       not in the paper (O3). LONG = 2940 (transition about 50 Hz wide), LONGER =
                       5880, and LAB = 256, the order in the laboratory's findvocs2.m (ToolBox.zip)
  band-pass order      256, as in findvocs2.m, for every reading
  zero phase           the filter delay is removed, as findvocs2.m does
  burst                a continuous period above the mean of the day's motif activity (Methods CPA 5)
  canonical motifs     ASSUMPTION (O1), see MOTIFS
  peak cut             O2, see the notebook
  reference            O4, both readings: wire minus reference ("d") and wire as stored ("w")
  envelope step        40 samples (0.91 ms), a standard choice; threshold crossings are interpolated
  entropy variance     Wiener entropy as in Sound Analysis Pro: 9.27 ms windows, 1 ms step, 1,024-point
                       FFT, two Slepian tapers, log of geometric over arithmetic mean power. A
                       reimplementation, with the band 0.4 to 8.6 kHz (standard choice).
"""
import io, re, struct, zipfile, zlib, datetime
from multiprocessing import get_context
import fsspec
import numpy as np
import scipy.io as sio
from scipy.signal import firwin, upfirdn, oaconvolve
from scipy.signal.windows import dpss

BUCKET = "https://crcnsarchive.s3-us-west-2.amazonaws.com/am-2/"
FS, DOWN = 44100, 40
FE = FS / DOWN
LONG, LONGER, LAB = 2940, 5880, 256
ORDERS = {"long": LONG, "longer": LONGER, "lab": LAB}

# From the data description (docs/crcns-am2-data-description.pdf): zips, good electrodes, date of
# hatching (a: arrival, so age is a minimum), surgery date. The year of each recording is not in the
# file names; it is the one that puts the recording after the surgery.
BIRDS = {
    "blk161": dict(zips=["blk161"], el=[2], hatch="2005-08-19", arrival=True, surgery="2006-03-01", group="adult"),
    "o222": dict(zips=["Orange222"], el=[1, 2], hatch="2005-08-05", arrival=False, surgery="2005-09-28", group="adult"),
    "r87": dict(zips=["r87"], el=[1, 2], hatch="2005-08-27", arrival=False, surgery="2005-11-14", group="adult"),
    "w293": dict(zips=["White293"], el=[2], hatch="2005-03-03", arrival=True, surgery="2005-09-08", group="adult"),
    "bu15": dict(zips=["Blue15"], el=[2], hatch="2005-09-26", arrival=False, surgery="2005-11-29", group="juvenile"),
    "bu46": dict(zips=["bu46"], el=[2], hatch="2005-11-04", arrival=False, surgery="2006-01-05", group="juvenile"),
    "bu57": dict(zips=["bu57"], el=[2], hatch="2005-11-30", arrival=False, surgery="2006-01-18", group="juvenile"),
    "bu70": dict(zips=["Blue70_1", "Blue70_2", "Blue70_3"], el=[2], hatch="2006-01-14", arrival=False, surgery="2006-03-23", group="juvenile"),
    "bu81": dict(zips=["bu81"], el=[1, 2], hatch="2005-12-16", arrival=False, surgery="2006-02-17", group="juvenile"),
}

# ASSUMPTION (O1): the canonical motifs, picked by eye on sonograms of the bird's oldest day with song.
# Rule: the syllable sequence the bird repeats, without the introductory notes, with about 15 ms of
# margin. blk161, bu46 and bu70 follow the sonograms of Figures 2B, 2A and 3A (about 0.87, 0.63 and
# 0.69 s by the scale bars). A second candidate cuts the sequence at another plausible boundary.
# (file name, start s, end s); "syl" is the longest syllable, in seconds from the start of motif 1.
MOTIFS = {
    "blk161": [("sng080046_0308v5", 0.46, 1.32), ("sng080046_0308v5", 0.60, 1.29)],
    "o222": [("sng121630_0420v2", 1.80, 2.55), ("sng121630_0420v2", 1.91, 2.55)],
    "r87": [("sng162610_0119v8", 0.58, 1.33), ("sng162042_0119v6", 1.03, 1.96)],
    "w293": [("sng081308_0920v6", 1.81, 2.46), ("sng081308_0920v6", 1.02, 1.79)],
    "bu15": [("sng174737_1230v3", 0.89, 1.48), ("sng174737_1230v3", 0.89, 1.60)],
    "bu46": [("sng081033_0113v3", 0.73, 1.36), ("sng081033_0113v3", 0.73, 1.23)],
    "bu57": [("sng174255_0207v1", 1.77, 2.49), ("sng174255_0207v1", 2.02, 2.49)],
    "bu70": [("sng150653_0505v1", 1.10, 1.78), ("sng150653_0505v1", 0.93, 1.78)],
    "bu81": [("sng130202_0318v2", 1.06, 1.72), ("sng130202_0318v2", 1.06, 1.54)],
}


def members(zipname):
    """Every .mat member of a zip: (name, true offset, compressed size, method, crc).

    The zips over 4 GB have 32-bit offsets that wrapped, with no zip64 records, so zipfile alone
    cannot read them. The members are in file order, so each fall in the stored offset is a wrap."""
    f = fsspec.open(BUCKET + zipname + ".zip", block_size=2**20).open()
    e = zipfile._EndRecData(f)
    concat = e[9] - e[5] - e[6]           # what zipfile added to every stored offset
    out, k, prev = [], 0, -1
    for i in zipfile.ZipFile(f).infolist():
        stored = (i.header_offset - concat) % 2**32
        k += stored < prev
        prev = stored
        if i.filename.endswith(".mat") and "__MACOSX" not in i.filename:
            off = stored + k * 2**32
            # Orange222.zip lacks 20 MiB inside its members 119 to 134; those after it sit 20 MiB earlier
            if concat < 0 and off > f.size / 2**0 * 0 + GAP_AFTER:
                off += concat
            out.append((i.filename, off, i.compress_size, i.compress_type, i.CRC))
    return out


GAP_AFTER = 156465164                     # stored offset of the last readable header before the gap


def fetch(url, mem):
    """Read consecutive members as one range request and unpack them in memory."""
    a, b = mem[0][1], mem[-1][1] + mem[-1][2] + 430
    a = max(a, 0)
    buf = fsspec.filesystem("http").cat_file(url, start=a, end=b)
    out = []
    for name, off, csize, method, crc in mem:
        p, d = off - a, None
        if buf[p:p + 4] == b"PK\x03\x04":
            n, x = struct.unpack("<HH", buf[p + 26:p + 30])
            raw = buf[p + 30 + n + x:p + 30 + n + x + csize]
            try:
                raw = zlib.decompress(raw, -15) if method == 8 else raw
                if zlib.crc32(raw) == crc:
                    m = sio.loadmat(io.BytesIO(raw))
                    d = {k: m[k].ravel() for k in ("e1", "e2", "e3", "ref", "sng") if k in m}
            except Exception:
                d = None
        out.append((name, d))
    return out


def when(name):
    """(month-day, folder, file stem) of a member."""
    parts = name.split("/")
    stem = parts[-1][:-4]
    return stem.split("_")[1][:4], parts[-2], stem


def date_of(bird, md):
    s = datetime.date.fromisoformat(BIRDS[bird]["surgery"])
    d = datetime.date(s.year, int(md[:2]), int(md[2:]))
    return d if d >= s else datetime.date(s.year + 1, int(md[:2]), int(md[2:]))


def age(bird, md):
    return (date_of(bird, md) - datetime.date.fromisoformat(BIRDS[bird]["hatch"])).days


def implant_day(bird, md):
    return (date_of(bird, md) - datetime.date.fromisoformat(BIRDS[bird]["surgery"])).days


# ---------------------------------------------------------------- filters and envelopes
_BP = {b: firwin(257, b, pass_zero=False, fs=FS, window="hamming") for b in [(1000, 8000), (300, 6000)]}
_LP = {k: firwin(n + 1, 50, fs=FS, window="hamming") for k, n in ORDERS.items()}


def bandpass(x, band):
    x = np.asarray(x, np.float32)
    return oaconvolve(x - x.mean(), _BP[band].astype(np.float32), mode="same")


def smooth(rect, order):
    """Zero-phase low-pass of a rectified signal, read out every DOWN samples."""
    h = _LP[order]
    half = (len(h) - 1) // 2
    pre = (-half) % DOWN                  # zeros so that the output grid starts at sample 0
    y = upfirdn(np.r_[np.zeros(pre), h], rect, 1, DOWN)
    s = (half + pre) // DOWN
    return y[s:s + int(np.ceil(len(rect) / DOWN))].astype(np.float32)


def song_env(sng):
    return smooth(np.abs(bandpass(sng, (1000, 8000))), "long")


def ncc(env, tmpl):
    """Pearson correlation of the template with every stretch of env of its length."""
    n = len(tmpl)
    if len(env) < n:
        return np.zeros(0)
    t = tmpl - tmpl.mean()
    t = t / np.sqrt((t**2).sum())
    num = np.correlate(env.astype(float), t, "valid")
    c1 = np.r_[0, np.cumsum(env, dtype=float)]
    c2 = np.r_[0, np.cumsum(env.astype(float)**2)]
    v = (c2[n:] - c2[:-n]) - (c1[n:] - c1[:-n])**2 / n
    return num / np.sqrt(np.maximum(v, 1e-9))


def peaks(r, sep, floor):
    """Local maxima above floor, the highest first, none closer than sep."""
    if len(r) < 3:
        return []
    k = np.flatnonzero((r[1:-1] >= r[:-2]) & (r[1:-1] > r[2:]) & (r[1:-1] >= floor)) + 1
    out = []
    for i in k[np.argsort(-r[k])]:
        if all(abs(i - j) >= sep for j in out):
            out.append(int(i))
    return sorted(out)


# ---------------------------------------------------------------- Sound Analysis features
_WIN, _HOP, _NFFT = 409, 44, 1024
_TAP = dpss(_WIN, 1.5, 2)
_F = np.fft.rfftfreq(_NFFT, 1 / FS)
_BAND = (_F >= 400) & (_F <= 8600)


def spectra(x):
    x = np.asarray(x, float)
    n = (len(x) - _WIN) // _HOP + 1
    fr = np.lib.stride_tricks.sliding_window_view(x, _WIN)[::_HOP][:n]
    return [np.fft.rfft(fr * t, _NFFT) for t in _TAP]


def wiener(S):
    P = sum(np.abs(s)**2 for s in S)[:, _BAND] + 1e-6
    return np.log(P).mean(1) - np.log(P.mean(1))


def features(x):
    """Per ms: Wiener entropy, frequency modulation, mean frequency, amplitude modulation, goodness."""
    S = spectra(x)
    P = sum(np.abs(s)**2 for s in S)[:, _BAND] + 1e-6
    ent = np.log(P).mean(1) - np.log(P.mean(1))
    a, b = S[0][:, _BAND], S[1][:, _BAND]
    dt = -(a.real * b.real + a.imag * b.imag)      # time derivative of the multitaper spectrum
    df = a.imag * b.real - a.real * b.imag         # frequency derivative
    fm = np.degrees(np.arctan2(np.sqrt((dt**2).sum(1)), np.sqrt((df**2).sum(1)) + 1e-9))
    mf = (P * _F[_BAND]).sum(1) / P.sum(1)
    am = dt.sum(1) / P.sum(1)
    D = df / np.sqrt((df**2).mean(1, keepdims=True) + 1e-9)
    good = np.abs(np.fft.rfft(D, axis=1))[:, 20:].max(1)   # peak of the derivative cepstrum
    return np.c_[ent, fm, mf, am, good].astype(np.float32)


# ---------------------------------------------------------------- one pass over the files
def _job(a):
    """Everything kept from a run of files of one bird."""
    bird, url, mem, tm, syl, opt = a
    B = BIRDS[bird]
    out = []
    for name, d in fetch(url, mem):
        md, folder, stem = when(name)
        rec = dict(name=stem, folder=folder, md=md, ok=d is not None)
        out.append(rec)
        if d is None or len(d.get("sng", ())) < 6000:
            rec["ok"] = False
            continue
        sng = d["sng"]
        rec["dur"] = len(sng) / FS
        rec["refsd"] = float(np.std(d["ref"].astype(float)))
        se = song_env(sng)
        rec["hits"] = []
        found = []
        for c, t in enumerate(tm):
            r = ncc(se, t)
            for i in peaks(r, len(t) // 2, opt["floor"]):
                found.append((c, i, float(r[i]), len(t)))
        # neural envelopes, only when something needs them
        sil = se < opt["silence"][bird] if opt.get("silence") else None
        need = bool(found) or opt.get("pads")
        ne = {}
        if need:
            ref = d["ref"].astype(np.float32)
            for e in B["el"]:
                w = d["e%d" % e].astype(np.float32)
                for rn, x in (("d", w - ref), ("w", w)):
                    a_ = np.abs(bandpass(x, (300, 6000)))
                    for o in (("long", "longer", "lab") if rn == "d" else ("long",)):
                        ne[e, rn, o] = smooth(a_, o)
                    if opt.get("pads"):
                        rec.setdefault("raw", {})[e, rn] = _pads(x, a_, se, opt["silence"][bird])
        for c, i, r, n in found:
            h = dict(c=c, i=i, r=r)
            keys = ne if c == 0 else [k for k in ne if k[1:] == ("d", "long")]
            h["ne"] = {k: ne[k][i:i + n] for k in keys}
            if c == 0:
                h["se"] = se[i:i + n]
                if syl is not None:
                    h["ev"] = _ev(sng, se, i, syl)
                if opt.get("feat") and (stem, i) in opt["feat"]:
                    s = i * DOWN
                    h["feat"] = features(sng[s:s + n * DOWN])
            rec["hits"].append(h)
        if opt.get("pads"):
            rec["edge"] = _edges(se, ne, opt["silence"][bird])
        rec["maxsil"] = _longest(se < opt["silence"][bird]) / FE if opt.get("silence") else None
    return out


def _longest(b):
    k = np.flatnonzero(np.diff(np.r_[0, b.astype(int), 0]))
    return int((k[1::2] - k[::2]).max()) if len(k) else 0


def _ev(sng, se, i, syl):
    """Entropy variance and mean entropy of the tracked syllable in the motif that starts at i."""
    a, b = i + int((syl[0] - .015) * FE), i + int((syl[1] + .015) * FE)
    w = se[max(a, 0):b]
    k = np.flatnonzero(w > 0.1 * w.max())
    a = max(a, 0)
    x = sng[(a + k[0]) * DOWN:(a + k[-1] + 1) * DOWN]
    if len(x) < 40 * 44:
        return (np.nan, np.nan, np.nan)
    e = wiener(spectra(x))
    return float(e.var()), float(e.mean()), len(x) / FS


def _voc(se, cut):
    k = np.flatnonzero(se >= cut)
    return (k[0], k[-1]) if len(k) else None


def _edges(se, ne, cut):
    """Neural envelope 0.5 s before the first sound and after the last, with 0.1 s inside the song."""
    p, q = int(.5 * FE), int(.1 * FE)
    # the file is song with 0.5 s of padding, so the first sound after 0.45 s starts the song
    s = int(.45 * FE)
    v = _voc(se[s:len(se) - s], cut)
    if v is None:
        return None
    on, off = v[0] + s, v[1] + s
    out = {}
    for k, y in ne.items():
        if k[2] != "long":
            continue
        pre, post = np.full(p + q, np.nan, np.float32), np.full(p + q, np.nan, np.float32)
        a = y[max(0, on - p):on + q]; pre[p + q - len(a):] = a
        b = y[off - q:off + p]; post[:len(b)] = b
        m = np.convolve(y, np.ones(q) / q, "valid")
        sil = se < cut
        out[k[:2]] = (pre, post, float(y[sil].mean()) if sil.any() else np.nan, float(m.min()))
    return dict(env=out, pre_silent=bool((se[max(0, on - p):on] < cut).all()),
                post_silent=bool((se[off + 1:off + p] < cut).all()), on=on, off=off)


def _pads(x, a_, se, cut):
    """RMS of the longest silent stretch, in raw counts: as acquired, and 300 to 6,000 Hz."""
    b = se < cut
    k = np.flatnonzero(np.diff(np.r_[0, b.astype(int), 0]))
    if not len(k):
        return None
    j = np.argmax(k[1::2] - k[::2])
    s, e = k[2 * j] * DOWN, k[2 * j + 1] * DOWN
    v = x[s:e]
    return (e - s) / FS, float(np.sqrt(np.mean((v - v.mean())**2))), float(np.sqrt(np.mean(a_[s:e]**2)))


def chunks(mem, size=24e6):
    out, cur, tot = [], [], 0
    for m in mem:
        if cur and (tot + m[2] > size or m[1] - cur[-1][1] > 4e7):
            out.append(cur); cur, tot = [], 0
        cur.append(m); tot += m[2]
    return out + ([cur] if cur else [])


def template(bird, c, index):
    """Song envelope of a canonical motif."""
    stem, a, b = MOTIFS[bird][c]
    z, m = next((z, m) for z, m in index if m[0].endswith("/" + stem + ".mat"))
    d = fetch(BUCKET + z + ".zip", [m])[0][1]
    e = song_env(d["sng"])
    return e[int(a * FE):int(b * FE)], d["sng"][int(a * FS):int(b * FS)]


def run(jobs, procs=4, threads=3):
    """Map _job over the jobs, several requests open per process."""
    ctx = get_context("spawn")
    with ctx.Pool(procs * threads) as p:
        return [r for part in p.imap(_job, jobs, chunksize=1) for r in part]


# ---------------------------------------------------------------- bursts
def bursts(y, thr):
    """Bursts of one motif: (onsets, durations, cut) in seconds, crossings interpolated.
    cut marks bursts that run into the edge of the motif."""
    up = y > thr
    d = np.diff(up.astype(int))
    on, off = np.flatnonzero(d == 1), np.flatnonzero(d == -1)
    ton = on + (thr - y[on]) / (y[on + 1] - y[on])
    tof = off + (y[off] - thr) / (y[off] - y[off + 1])
    cut0, cut1 = bool(up[0]), bool(up[-1])
    if cut0:
        ton = np.r_[0.0, ton]
    if cut1:
        tof = np.r_[tof, len(y) - 1.0]
    cut = np.zeros(len(ton), bool)
    if len(cut):
        cut[0] |= cut0; cut[-1] |= cut1
    return ton / FE, (tof - ton) / FE, cut


def burst_table(Y, thr="mean"):
    """Per-motif burst measures of one day. Y is motifs x time; the threshold is the day's."""
    t = {"mean": Y.mean(), "median": np.median(Y), "mean+sd": Y.mean() + Y.std()}[thr]
    T = Y.shape[1] / FE
    rows, alldur, alldur_in = [], [], []
    for y in Y:
        on, du, cut = bursts(y, t)
        inn = du[~cut]
        rows.append((du.mean() if len(du) else np.nan, inn.mean() if len(inn) else np.nan, len(du) / T,
                     len(inn) / T, 1 / np.diff(on).mean() if len(on) > 1 else np.nan))
        alldur.append(du); alldur_in.append(inn)
    r = np.array(rows)
    return dict(dur=r[:, 0], dur_in=r[:, 1], rate=r[:, 2], rate_in=r[:, 3], rate_ioi=r[:, 4],
                all=np.concatenate(alldur), all_in=np.concatenate(alldur_in))
E
python - <<'E'
p='hvc.py'; s=open(p).read()
s=s.replace("if concat < 0 and off > f.size / 2**0 * 0 + GAP_AFTER:","if concat < 0 and off > GAP_AFTER:")
open(p,'w').write(s)
E
cd $TMPDIR && cat > dev1.py <<'E'
import sys; sys.path.insert(0,sys.argv[1])
import hvc,numpy as np,time,pickle,resource
if __name__=="__main__":
    b=sys.argv[2].split(','); 
    for bird in b:
        t=time.time(); idx=[(z,m) for z in hvc.BIRDS[bird]["zips"] for m in hvc.members(z)]
        days=sys.argv[3].split(',') if len(sys.argv)>3 else None
        T=[hvc.template(bird,c,idx)[0] for c in (0,1)]
        print(bird,len(idx),"template",[len(x)/hvc.FE for x in T],time.time()-t)
        J=[]
        for z in hvc.BIRDS[bird]["zips"]:
            mem=[m for zz,m in idx if zz==z and (not days or hvc.when(m[0])[0] in days)]
            J+=[(bird,hvc.BUCKET+z+".zip",c,T,None,dict(floor=.5)) for c in hvc.chunks(mem)]
        R=hvc.run(J); print("jobs",len(J),"files",len(R),"bad",sum(not r['ok'] for r in R),"%.0fs"%(time.time()-t))
        pickle.dump(R,open("R_%s.pkl"%bird,"wb"))
        for md in sorted({r['md'] for r in R}):
            r=np.array([h['r'] for x in R if x['ok'] and x['md']==md for h in x['hits'] if h['c']==0])
            print(md,"age",hvc.age(bird,md),"impl",hvc.implant_day(bird,md),"files",sum(x['md']==md for x in R),{c:int((r>=c).sum()) for c in (.5,.6,.7,.75,.8,.85,.9,.95)})
E
for s in "Blue70_1 0505"; do :; done
v/bin/python - $OLDPWD <<'E'
import sys; sys.path.insert(0,sys.argv[1]); import hvc
print([hvc.when(m[0])[2] for m in hvc.members("bu57") if '0207' in m[0]])
E
v/bin/python dev1.py $OLDPWD blk161,r87
```

```
['sng070400_0207v4', 'sng124140_0207v7', 'sng173203_0207v5', 'sng173314_0207v6', 'sng174055_0207v1', 'sng174255_0207v1', 'sng183745_0207v2', 'sng183745_0207v3']
blk161 465 template [0.8598639455782313, 0.6902494331065759] 1.8867075443267822
jobs 18 files 465 bad 0 16s
0302 age 195 impl 1 files 1 {0.5: 0, 0.6: 0, 0.7: 0, 0.75: 0, 0.8: 0, 0.85: 0, 0.9: 0, 0.95: 0}
0303 age 196 impl 2 files 1 {0.5: 0, 0.6: 0, 0.7: 0, 0.75: 0, 0.8: 0, 0.85: 0, 0.9: 0, 0.95: 0}
0305 age 198 impl 4 files 5 {0.5: 1, 0.6: 0, 0.7: 0, 0.75: 0, 0.8: 0, 0.85: 0, 0.9: 0, 0.95: 0}
0306 age 199 impl 5 files 6 {0.5: 5, 0.6: 0, 0.7: 0, 0.75: 0, 0.8: 0, 0.85: 0, 0.9: 0, 0.95: 0}
0307 age 200 impl 6 files 121 {0.5: 220, 0.6: 207, 0.7: 198, 0.75: 191, 0.8: 169, 0.85: 121, 0.9: 28, 0.95: 1}
0308 age 201 impl 7 files 328 {0.5: 528, 0.6: 466, 0.7: 434, 0.75: 407, 0.8: 336, 0.85: 210, 0.9: 68, 0.95: 5}
0309 age 202 impl 8 files 3 {0.5: 1, 0.6: 0, 0.7: 0, 0.75: 0, 0.8: 0, 0.85: 0, 0.9: 0, 0.95: 0}
r87 58 template [0.7501133786848072, 0.9297052154195011] 1.665642499923706
jobs 3 files 58 bad 0 11s
0115 age 141 impl 62 files 30 {0.5: 39, 0.6: 23, 0.7: 14, 0.75: 7, 0.8: 1, 0.85: 0, 0.9: 0, 0.95: 0}
0117 age 143 impl 64 files 6 {0.5: 8, 0.6: 7, 0.7: 4, 0.75: 3, 0.8: 1, 0.85: 1, 0.9: 0, 0.95: 0}
0119 age 145 impl 66 files 22 {0.5: 29, 0.6: 23, 0.7: 16, 0.75: 11, 0.8: 8, 0.85: 2, 0.9: 2, 0.95: 1}
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && cat > dev2.py <<'E'
import sys; sys.path.insert(0,sys.argv[1])
import hvc,numpy as np,pickle
R=pickle.load(open("R_blk161.pkl","rb"))
for md in ("0307","0308"):
    for cut in (.6,.7,.8,.853,.9):
        H=[h for x in R if x['ok'] and x['md']==md for h in x['hits'] if h['c']==0 and h['r']>=cut]
        for k in [(2,'d','long'),(2,'w','long'),(2,'d','longer'),(2,'d','lab')]:
            if k!=(2,'d','long') and cut!=.853: continue
            b=hvc.burst_table(np.array([h['ne'][k] for h in H]))
            print(md,cut,len(H),k,"dur %.1f in %.1f | rate %.1f in %.1f ioi %.1f | alldur %.1f in %.1f"%(np.nanmean(b['dur'])*1e3,np.nanmean(b['dur_in'])*1e3,b['rate'].mean(),b['rate_in'].mean(),np.nanmean(b['rate_ioi']),b['all'].mean()*1e3,b['all_in'].mean()*1e3))
E
v/bin/python dev2.py $OLDPWD; date -u
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/dev2.py", line 2, in <module>
    import hvc,numpy as np,pickle
ModuleNotFoundError: No module named 'hvc'
Tue Dec 22 20:55:53 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
E=$PWD/entries/crandall-2007; cd $TMPDIR; v/bin/python dev2.py $E
```

```
0307 0.6 207 (2, 'd', 'long') dur 22.6 in 21.3 | rate 22.3 in 21.3 ioi 24.0 | alldur 22.4 in 21.1
0307 0.7 198 (2, 'd', 'long') dur 22.6 in 21.3 | rate 22.3 in 21.3 ioi 24.0 | alldur 22.4 in 21.1
0307 0.8 169 (2, 'd', 'long') dur 22.3 in 20.9 | rate 22.4 in 21.4 ioi 24.1 | alldur 22.2 in 20.7
0307 0.853 116 (2, 'd', 'long') dur 22.4 in 20.9 | rate 22.3 in 21.3 ioi 24.0 | alldur 22.2 in 20.8
0307 0.853 116 (2, 'w', 'long') dur 22.9 in 21.4 | rate 22.3 in 21.3 ioi 23.9 | alldur 22.8 in 21.3
0307 0.853 116 (2, 'd', 'longer') dur 21.9 in 20.5 | rate 22.8 in 21.8 ioi 24.5 | alldur 21.8 in 20.4
0307 0.853 116 (2, 'd', 'lab') dur 8.4 in 8.2 | rate 56.2 in 55.3 ioi 60.3 | alldur 8.4 in 8.1
0307 0.9 28 (2, 'd', 'long') dur 22.6 in 21.1 | rate 22.0 in 21.1 ioi 23.9 | alldur 22.4 in 20.8
0308 0.6 466 (2, 'd', 'long') dur 719.1 in 19.6 | rate 0.7 in 0.3 ioi 12.0 | alldur 528.8 in 20.6
0308 0.7 434 (2, 'd', 'long') dur 712.2 in 19.5 | rate 0.7 in 0.3 ioi 12.0 | alldur 517.1 in 20.4
0308 0.8 336 (2, 'd', 'long') dur 701.2 in 19.2 | rate 0.7 in 0.3 ioi 12.1 | alldur 501.3 in 20.0
0308 0.853 203 (2, 'd', 'long') dur 708.3 in 19.4 | rate 0.6 in 0.3 ioi 12.7 | alldur 495.2 in 20.4
0308 0.853 203 (2, 'w', 'long') dur 510.0 in 14.0 | rate 2.0 in 1.6 ioi 11.9 | alldur 166.3 in 13.9
0308 0.853 203 (2, 'd', 'longer') dur 708.2 in 19.0 | rate 0.7 in 0.3 ioi 13.3 | alldur 486.7 in 19.7
0308 0.853 203 (2, 'd', 'lab') dur 612.8 in 7.0 | rate 0.9 in 0.5 ioi 17.9 | alldur 355.3 in 8.8
0308 0.9 68 (2, 'd', 'long') dur 468.2 in 12.6 | rate 1.3 in 1.0 ioi 9.5 | alldur 168.3 in 12.5
Shell cwd was reset to
```

**Agent calls Bash**

```bash
E=$PWD/entries/crandall-2007; cd $TMPDIR; cat > dev3.py <<'X'
import sys; sys.path.insert(0,sys.argv[1])
import hvc,numpy as np,pickle
R=pickle.load(open("R_blk161.pkl","rb"))
for md in ("0307","0308"):
  for f in sorted({x['folder'] for x in R if x['md']==md}):
    X=[(x,h) for x in R if x['ok'] and x['folder']==f for h in x['hits'] if h['c']==0 and h['r']>=.853]
    if not X: print(f,0); continue
    k=(2,'d','long'); Y=np.array([h['ne'][k] for x,h in X]); W=np.array([h['ne'][2,'w','long'] for x,h in X]); m=Y.mean(1)
    b=hvc.burst_table(Y)
    print(f,"n",len(Y),"env mean pctl",np.percentile(m,[0,10,50,90,100]).round(),"wire",np.percentile(W.mean(1),[0,50,100]).round(),"refsd",np.percentile([x['refsd'] for x,h in X],[0,50,100]).round(),"dur %.1f rate %.1f"%(np.nanmean(b['dur'])*1e3,b['rate'].mean()))
    print("   first/last file",X[0][0]['name'],X[-1][0]['name'])
    t=np.array([int(x['name'][3:9]) for x,h in X]); o=np.argsort(t); print("   by time",list(zip(t[o][::12],m[o][::12].round())))
X
v/bin/python dev3.py $E
```

```
sngblk1610307wtrigA23-Mar125009 n 116 env mean pctl [677. 763. 810. 846. 879.] wire [562. 719. 793.] refsd [354. 384. 439.] dur 22.4 rate 22.3
   first/last file sng072941_0307v2 sng100946_0307v3
   by time [(np.int64(72941), np.float32(759.0)), (np.int64(73116), np.float32(789.0)), (np.int64(73839), np.float32(817.0)), (np.int64(74030), np.float32(824.0)), (np.int64(74145), np.float32(853.0)), (np.int64(74559), np.float32(825.0)), (np.int64(74715), np.float32(793.0)), (np.int64(80147), np.float32(796.0)), (np.int64(92409), np.float32(879.0)), (np.int64(100912), np.float32(845.0))]
sngblk1610307wtrigB23-Mar131559 0
sngblk1610308wtrigA23-Mar133853 n 64 env mean pctl [3734. 3819. 3968. 4277. 4454.] wire [2113. 2249. 2513.] refsd [6711. 6771. 6936.] dur 22.1 rate 22.5
   first/last file sng070335_0308v2 sng080444_0308v6
   by time [(np.int64(70335), np.float32(4184.0)), (np.int64(73839), np.float32(4065.0)), (np.int64(74134), np.float32(3805.0)), (np.int64(74815), np.float32(4083.0)), (np.int64(80113), np.float32(3905.0)), (np.int64(80339), np.float32(3958.0))]
sngblk1610308wtrigB23-Mar134644 n 109 env mean pctl [   7.    7.    7.  613. 2037.] wire [   5.    5. 1938.] refsd [ 12.  12. 449.] dur 458.8 rate 0.7
   first/last file sng082936_0308v3 sng110725_0308v2
   by time [(np.int64(82936), np.float32(743.0)), (np.int64(92152), np.float32(260.0)), (np.int64(94336), np.float32(7.0)), (np.int64(95713), np.float32(7.0)), (np.int64(101743), np.float32(7.0)), (np.int64(101947), np.float32(7.0)), (np.int64(102105), np.float32(7.0)), (np.int64(102544), np.float32(7.0)), (np.int64(104806), np.float32(8.0)), (np.int64(110725), np.float32(7.0))]
sngblk1610308wtrigC23-Mar140834 n 30 env mean pctl [619. 634. 704. 763. 775.] wire [516. 611. 690.] refsd [356. 372. 432.] dur 23.4 rate 20.4
   first/last file sng121732_0308v2 sng163839_0308v4
   by time [(np.int64(121732), np.float32(729.0)), (np.int64(125238), np.float32(762.0)), (np.int64(163704), np.float32(678.0))]
Shell cwd was r
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
E=$PWD/entries/crandall-2007; cd $TMPDIR; cat > prof.py <<'X'
import sys; sys.path.insert(0,sys.argv[1])
import os; os.environ["OMP_NUM_THREADS"]="1"
import hvc,numpy as np,cProfile,pstats,time
idx=[("bu81",m) for m in hvc.members("bu81")]
print("gaps", sum(1 for a in idx if '0317wtrigB' in a[1][0]))
T=[hvc.template("bu81",c,idx)[0] for c in (0,1)]
mem=[m for z,m in idx if '0317wtrigB' in m[0]][:60]
a=("bu81",hvc.BUCKET+"bu81.zip",mem,T,(.30,.48),dict(floor=.5))
p=cProfile.Profile(); t=time.time(); p.enable(); R=hvc._job(a); p.disable(); print(time.time()-t, sum(len(r.get('hits',[])) for r in R))
pstats.Stats(p).sort_stats("tottime").print_stats(14)
X
OMP_NUM_THREADS=1 v/bin/python prof.py $E
```

```
gaps 666
7.786883115768433 271
         261018 function calls (261010 primitive calls) in 7.787 seconds

   Ordered by: internal time
   List reduced from 512 to 14 due to restriction <14>

   ncalls  tottime  percall  cumtime  percall filename:lineno(function)
      540    4.900    0.009    4.924    0.009 /tmp/claude-1001/v/lib/python3.13/site-packages/scipy/signal/_upfirdn.py:91(apply_filter)
     1181    1.384    0.001    1.384    0.001 {method 'poll' of 'select.epoll' objects}
      300    0.231    0.001    0.231    0.001 /tmp/claude-1001/v/lib/python3.13/site-packages/scipy/io/matlab/_mio5.py:240(read_var_header)
      300    0.159    0.001    0.159    0.001 /tmp/claude-1001/v/lib/python3.13/site-packages/scipy/io/matlab/_mio5.py:275(read_var_array)
      236    0.118    0.000    0.118    0.001 /tmp/claude-1001/v/lib/python3.13/site-packages/numpy/fft/_pocketfft.py:58(_raw_fft)
      600    0.079    0.000    0.079    0.000 {built-in method scipy.fft._duccfft.pyduccfft.r2c}
      300    0.068    0.000    0.068    0.000 {built-in method scipy.fft._duccfft.pyduccfft.c2r}
     4948    0.067    0.000    0.067    0.000 {method 'read' of '_ssl._SSLSocket' objects}
      9/8    0.064    0.007    0.064    0.008 {method 'acquire' of '_thread.lock' objects}
      354    0.042    0.000    0.042    0.000 entries/crandall-2007/hvc.py:202(<genexpr>)
      714    0.038    0.000    0.038    0.000 {method 'join' of 'bytes' objects}
      987    0.036    0.000    0.036    0.000 {method 'recv_into' of '_socket.socket' objects}
[... 3 more lines not kept]
```

**Agent**

The low-pass is the bottleneck, so I'll switch it to overlap-add. I'll also plot the canonical motifs with their envelopes to check boundaries and find the longest syllable of each.

**Agent calls Bash**

```bash
E=$PWD/entries/crandall-2007; cd $E; python - <<'X'
import re
s=open('hvc.py').read()
a=s.index("def smooth("); b=s.index("def song_env(")
s=s[:a]+'''def smooth(rect, order):
    """Zero-phase low-pass of a rectified signal, read out every DOWN samples."""
    return oaconvolve(np.asarray(rect, np.float32), _LP[order].astype(np.float32), mode="same")[::DOWN]


'''+s[b:]
s=s.replace("import firwin, upfirdn, oaconvolve","import firwin, oaconvolve")
open('hvc.py','w').write(s)
X
cd $TMPDIR; cat > tm.py <<'X'
import sys; sys.path.insert(0,sys.argv[1])
import hvc,numpy as np,matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from concurrent.futures import ThreadPoolExecutor as P
def g(b):
    idx=[(z,m) for z in hvc.BIRDS[b]["zips"] for m in hvc.members(z)]
    return b,[hvc.template(b,c,idx) for c in (0,1)]
R=list(P(9).map(g,hvc.BIRDS))
fig,ax=plt.subplots(9,2,figsize=(20,27))
for r,(b,T) in enumerate(R):
    for c,(e,x) in enumerate(T):
        a=ax[r,c]; a.specgram(x.astype(float),NFFT=400,noverlap=330,Fs=44100,cmap="gray_r",vmin=-35); a.set_ylim(0,9000)
        t=np.arange(len(e))/hvc.FE; a.plot(t,e/e.max()*8500,'r'); a.set_xticks(np.arange(0,t[-1],.05)); a.set_title("%s %d %s"%(b,c,hvc.MOTIFS[b][c]))
plt.tight_layout(); plt.savefig("tm.png",dpi=55)
X
v/bin/python tm.py $E & OMP_NUM_THREADS=1 v/bin/python prof.py $E | sed -n 1,10p; wait
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/tm.png"
}
```

```
gaps 666
3.8544254302978516 271
         436275 function calls (436273 primitive calls) in 3.854 seconds

   Ordered by: internal time
   List reduced from 470 to 14 due to restriction <14>

   ncalls  tottime  percall  cumtime  percall filename:lineno(function)
     1582    1.248    0.001    1.248    0.001 {method 'poll' of 'select.epoll' objects}
     1680    0.591    0.000    0.591    0.000 {built-in method scipy.fft._duccfft.pyduccfft.r2c}
Shell cwd was reset to
```

Result: no output.

**Agent calls Bash**

```bash
E=$PWD/entries/crandall-2007; cd $E; python - <<'X'
s=open('hvc.py').read()
s=s.replace('''

def members(zipname):''','''
# The longest syllable of motif 1 (start, end in s), the one tracked for entropy variance (Methods,
# Behavioral analysis). For bu70 it has the shape of the insets of Figure 4A.
SYLLABLE = {"bu70": (.275, .485), "bu81": (.30, .48), "bu46": (.215, .485), "bu57": (.01, .205), "bu15": (.35, .575)}


def members(zipname):''',1)
s=s.replace('''        sil = se < opt["silence"][bird] if opt.get("silence") else None
        need = bool(found) or opt.get("pads")
''','''        cut = opt["silence"]
        pads = md in opt["pads"]
''')
s=s.replace("        if need:\n","        if found or pads:\n").replace('if opt.get("pads"):','if pads:').replace('opt["silence"][bird]','cut')
s=s.replace('''                if opt.get("feat") and (stem, i) in opt["feat"]:
                    s = i * DOWN
                    h["feat"] = features(sng[s:s + n * DOWN])
''','''                h["feat"] = features(sng[i * DOWN:(i + n) * DOWN])
''')
s=s.replace(''' / FE if opt.get("silence") else None''',''' / FE''')
a=s.index("def run(jobs"); b=s.index("# ---------------------------------------------------------------- bursts")
s=s[:a]+'''def index():
    """Members of every zip, by bird: [(zip, member)], in time order within each zip."""
    from concurrent.futures import ThreadPoolExecutor
    zs = [(b, z) for b in BIRDS for z in BIRDS[b]["zips"]]
    with ThreadPoolExecutor(len(zs)) as p:
        got = list(p.map(lambda a: members(a[1]), zs))
    out = {b: [] for b in BIRDS}
    for (b, z), m in zip(zs, got):
        out[b] += [(z, x) for x in m]
    return out


def load(birds, idx, tm, floor=0.6, procs=12):
    """One pass over every file of the birds. Several processes, since most of the wait is network."""
    jobs = []
    for b in birds:
        days = sorted({when(m[0])[0] for _, m in idx[b]}, key=lambda d: date_of(b, d))
        opt = dict(floor=floor, silence=0.05 * float(np.percentile(tm[b][0][0], 95)), pads=set(days[:PAD_DAYS]))
        for z in BIRDS[b]["zips"]:
            for c in chunks([m for y, m in idx[b] if y == z]):
                jobs.append((b, BUCKET + z + ".zip", c, [t[0] for t in tm[b]], SYLLABLE.get(b), opt))
    out = {b: [] for b in birds}
    with get_context("spawn").Pool(procs) as p:
        for j, part in zip(jobs, p.imap(_job, jobs)):
            out[j[0]] += part
    return out


PAD_DAYS = 6                              # the youngest days read for the silence around songs


'''+s[b:]
open('hvc.py','w').write(s)
X
cd $TMPDIR; cat > full.py <<'X'
import sys; sys.path.insert(0,sys.argv[1])
import os; os.environ["OMP_NUM_THREADS"]="1"; os.environ["OPENBLAS_NUM_THREADS"]="1"
import hvc,numpy as np,time,pickle,resource
if __name__=="__main__":
    B=sys.argv[2].split(','); t=time.time(); idx=hvc.index(); tm={b:[hvc.template(b,c,idx[b]) for c in (0,1)] for b in B}
    print("index",time.time()-t)
    R=hvc.load(B,idx,tm)
    print("%.0fs"%(time.time()-t),resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss/1e6)
    for b in B:
        pickle.dump(R[b],open("F_%s.pkl"%b,"wb"))
        print(b,len(R[b]),"bad",sum(not r['ok'] for r in R[b]),"maxsil",max(r.get('maxsil') or 0 for r in R[b]))
        for md in sorted({r['md'] for r in R[b]},key=lambda d:hvc.date_of(b,d)):
            X=[x for x in R[b] if x['ok'] and x['md']==md]; r=np.array([h['r'] for x in X for h in x['hits'] if h['c']==0])
            print("  ",md,"age",hvc.age(b,md),"impl",hvc.implant_day(b,md),"files",len(X),{c:int((r>=c).sum()) for c in (.6,.7,.8,.85,.9)})
X
v/bin/python full.py $E blk161,r87,o222,w293,bu15,bu46,bu57; date -u
```

```
index 4.469381332397461
167s 0.894664 0.372524
blk161 465 bad 0 maxsil 0.5306122448979592
   0302 age 195 impl 1 files 1 {0.6: 0, 0.7: 0, 0.8: 0, 0.85: 0, 0.9: 0}
   0303 age 196 impl 2 files 1 {0.6: 0, 0.7: 0, 0.8: 0, 0.85: 0, 0.9: 0}
   0305 age 198 impl 4 files 5 {0.6: 0, 0.7: 0, 0.8: 0, 0.85: 0, 0.9: 0}
   0306 age 199 impl 5 files 6 {0.6: 0, 0.7: 0, 0.8: 0, 0.85: 0, 0.9: 0}
   0307 age 200 impl 6 files 121 {0.6: 207, 0.7: 198, 0.8: 169, 0.85: 121, 0.9: 28}
   0308 age 201 impl 7 files 328 {0.6: 466, 0.7: 434, 0.8: 336, 0.85: 210, 0.9: 68}
   0309 age 202 impl 8 files 3 {0.6: 0, 0.7: 0, 0.8: 0, 0.85: 0, 0.9: 0}
r87 58 bad 0 maxsil 0.5043083900226757
   0115 age 141 impl 62 files 30 {0.6: 23, 0.7: 14, 0.8: 1, 0.85: 0, 0.9: 0}
   0117 age 143 impl 64 files 6 {0.6: 7, 0.7: 4, 0.8: 1, 0.85: 1, 0.9: 0}
   0119 age 145 impl 66 files 22 {0.6: 23, 0.7: 16, 0.8: 8, 0.85: 2, 0.9: 2}
o222 1674 bad 27 maxsil 0.9215419501133787
   0417 age 255 impl 201 files 195 {0.6: 751, 0.7: 628, 0.8: 596, 0.85: 593, 0.9: 583}
   0418 age 256 impl 202 files 342 {0.6: 1327, 0.7: 1144, 0.8: 1057, 0.85: 1051, 0.9: 1044}
   0419 age 257 impl 203 files 380 {0.6: 1386, 0.7: 1158, 0.8: 1083, 0.85: 1080, 0.9: 1066}
   0420 age 258 impl 204 files 730 {0.6: 1686, 0.7: 1436, 0.8: 1247, 0.85: 1215, 0.9: 1198}
w293 1803 bad 0 maxsil 0.6839002267573696
[... 33 more lines not kept]
```

**Agent calls Bash**

```bash
E=$PWD/entries/crandall-2007; cd $E; sed -i 's/if cur and (tot + m\[2\] > size or m\[1\] - cur\[-1\]\[1\] > 4e7):/if cur and (tot + m[2] > size or m[1] < cur[-1][1] or m[1] - cur[-1][1] > 4e7):/' hvc.py; grep -n "m\[1\] < cur" hvc.py
cd $TMPDIR; cat > spd.py <<'X'
import sys; sys.path.insert(0,sys.argv[1])
import os; os.environ["OMP_NUM_THREADS"]="1"; os.environ["OPENBLAS_NUM_THREADS"]="1"
import hvc,time,os,resource
if __name__=="__main__":
    m=hvc.members("bu81"); T=[hvc.template("bu81",c,[("bu81",x) for x in m])[0:2] for c in (0,1)]
    for k,P in enumerate((12,20,28)):
        idx={"bu81":[("bu81",x) for x in m[4000+k*900:4900+k*900]]}; t=time.time(); c0=resource.getrusage(resource.RUSAGE_CHILDREN)
        hvc.load(["bu81"],idx,{"bu81":T},procs=P); c1=resource.getrusage(resource.RUSAGE_CHILDREN); w=time.time()-t
        print(P,"wall %.0f cpu %.0f MB %.0f"%(w,c1.ru_utime+c1.ru_stime-c0.ru_utime-c0.ru_stime,sum(x[1][2] for x in idx["bu81"])/1e6))
X
v/bin/python spd.py $E
```

```
335:        if cur and (tot + m[2] > size or m[1] < cur[-1][1] or m[1] - cur[-1][1] > 4e7):
12 wall 45 cpu 101 MB 926
20 wall 32 cpu 123 MB 1001
28 wall 34 cpu 134 MB 894
Shell cwd was reset to
```

**Agent calls Bash**

```bash
E=$PWD/entries/crandall-2007; cd $E; sed -i 's/floor=0.6, procs=12/floor=0.6, procs=16/' hvc.py
cd $TMPDIR; cat > sub.py <<'X'
import sys; sys.path.insert(0,sys.argv[1])
import os; os.environ["OMP_NUM_THREADS"]="1"; os.environ["OPENBLAS_NUM_THREADS"]="1"
import hvc,time,pickle
from collections import defaultdict
if __name__=="__main__":
    t=time.time(); idx=hvc.index(); B=["bu81","bu70","o222"]; sub={}
    for b in B:
        by=defaultdict(list)
        for z,m in idx[b]: by[(z,hvc.when(m[0])[1])].append((z,m))
        sub[b]=[x for v in by.values() for i,x in enumerate(v) if len(v)<80 or (i//20)%(6 if b!="o222" else 8)==0]
    tm={b:[hvc.template(b,c,idx[b]) for c in (0,1)] for b in B}
    R=hvc.load(B,sub,tm)
    for b in B:
        if b!="o222": pickle.dump(R[b],open("F_%s.pkl"%b,"wb"))
        print(b,len(R[b]),"bad",sum(not r['ok'] for r in R[b]),"maxsil",max(r.get('maxsil') or 0 for r in R[b]))
    print("%.0fs"%(time.time()-t))
X
v/bin/python sub.py $E; ls -la F_*; date -u
```

```
bu81 2607 bad 0 maxsil 0.5941043083900227
bu70 4898 bad 0 maxsil 0.5723356009070295
o222 266 bad 0 maxsil 0.8653061224489796
180s
-rw-r--r-- 1 runner runner  31718888 Dec 22 21:00 F_blk161.pkl
-rw-r--r-- 1 runner runner  33839308 Dec 22 21:00 F_bu15.pkl
-rw-r--r-- 1 runner runner  74393777 Dec 22 21:00 F_bu46.pkl
-rw-r--r-- 1 runner runner  87593378 Dec 22 21:00 F_bu57.pkl
-rw-r--r-- 1 runner runner 354734604 Dec 22 21:05 F_bu70.pkl
-rw-r--r-- 1 runner runner 174154295 Dec 22 21:05 F_bu81.pkl
-rw-r--r-- 1 runner runner 301171857 Dec 22 21:00 F_o222.pkl
-rw-r--r-- 1 runner runner   4237281 Dec 22 21:00 F_r87.pkl
-rw-r--r-- 1 runner runner 131021291 Dec 22 21:00 F_w293.pkl
Tue Dec 22 21:05:32 UTC 2026
Shell cwd was reset to
```

**Agent**

Now recording validity by bird, day and session, then burst measures per electrode.

**Agent calls Bash**

```bash
E=$PWD/entries/crandall-2007; cd $TMPDIR; cat > q.py <<'X'
import sys; sys.path.insert(0,sys.argv[1])
import hvc,numpy as np,pickle
from concurrent.futures import ThreadPoolExecutor
for b in sys.argv[2].split(','):
    R=pickle.load(open("F_%s.pkl"%b,"rb")); fs=[]
    for f in dict.fromkeys(sorted((x['md'],x['folder']) for x in R)): fs.append(f)
    for md,f in fs:
        X=[x for x in R if x['ok'] and x['folder']==f]; H=[(x,h) for x in X for h in x['hits'] if h['c']==0]
        if len(H)<1: continue
        s="%s %s n%4d ref %s"%(b,f[3:20],len(H),np.percentile([x['refsd'] for x,h in H],[5,50,95]).round().astype(int))
        for e in hvc.BIRDS[b]['el']:
            for r in 'dw': s+=" | %d%s %s"%(e,r,np.percentile([h['ne'][e,r,'long'].mean() for x,h in H],[5,50,95]).round().astype(int))
        print(s)
X
for b in blk161,r87,o222,w293,bu15 bu46,bu57 bu81 bu70; do v/bin/python q.py $E $b > q_$b.txt & done; wait; cat q_*
```

```
blk161 blk1610307wtrigA2 n 207 ref [360 385 423] | 2d [744 808 858] | 2w [645 718 766]
blk161 blk1610308wtrigA2 n 160 ref [6711 6786 6896] | 2d [3778 3991 4402] | 2w [2123 2261 2435]
blk161 blk1610308wtrigB2 n 225 ref [ 12  12 445] | 2d [  7   7 810] | 2w [  5   5 713]
blk161 blk1610308wtrigC2 n  81 ref [356 372 411] | 2d [622 687 768] | 2w [516 585 669]
r87 r870115wtrigB02-A n  23 ref [476 482 506] | 1d [ 954  996 1033] | 1w [749 790 839] | 2d [691 719 737] | 2w [427 444 458]
r87 r870117wtrig02-Ap n   7 ref [467 468 493] | 1d [857 949 972] | 1w [662 767 784] | 2d [643 662 690] | 2w [386 404 421]
r87 r870119wtrig02-Ap n  23 ref [461 473 516] | 1d [882 915 944] | 1w [678 708 736] | 2d [686 713 731] | 2w [421 440 454]
o222 o2220417wtrig30-A n 751 ref [418 429 473] | 1d [571 635 676] | 1w [465 540 579] | 2d [601 659 698] | 2w [473 541 578]
o222 o2220418wtrig30-A n1327 ref [422 436 475] | 1d [607 673 718] | 1w [501 579 623] | 2d [642 704 745] | 2w [519 591 632]
o222 o2220419wtrigA30- n 931 ref [430 450 501] | 1d [637 688 736] | 1w [538 593 637] | 2d [684 730 778] | 2w [560 616 660]
o222 o2220419wtrigB30- n 455 ref [351 363 441] | 1d [573 667 707] | 1w [474 585 625] | 2d [596 695 734] | 2w [500 614 649]
o222 o2220420wtrigA30- n 247 ref [5140 5166 5193] | 1d [ 3807  4364 15045] | 1w [ 3792  4349 13730] | 2d [ 597  709 4459] | 2w [488 617 704]
o222 o2220420wtrigB30- n1439 ref [357 384 708] | 1d [567 675 724] | 1w [399 592 636] | 2d [598 715 761] | 2w [432 633 675]
w293 w2930913wtrigB30- n  94 ref [658 693 847] | 2d [552 817 895] | 2w [345 614 629]
w293 w2930914wtrigA30- n   1 ref [786 786 786] | 2d [727 727 727] | 2w [491 491 491]
w293 w2930914wtrigB30- n  90 ref [655 691 906] | 2d [745 799 863] | 2w [551 592 615]
w293 w2930915wtrigA30- n 123 ref [678 715 909] | 2d [804 836 888] | 2w [600 614 631]
w293 w2930915wtrigB30- n 160 ref [709 734 798] | 2d [829 885 952] | 2w [617 654 688]
w293 w2930915wtrigC30- n  78 ref [701 728 792] | 2d [870 903 960] | 2w [654 676 698]
w293 w29
[... 127 more lines not kept]
```

**Agent calls Bash**

```bash
E=$PWD/entries/crandall-2007; cd $TMPDIR; cat > g.py <<'X'
import sys; sys.path.insert(0,sys.argv[1])
import hvc,numpy as np,pickle
from collections import defaultdict
from scipy.stats import ranksums,mannwhitneyu
D={}
for b in hvc.BIRDS:
    R=pickle.load(open("F_%s.pkl"%b,"rb")); X=[]
    for x in R:
        if not x['ok'] or 'female' in x['folder']: continue
        for h in x['hits']:
            X.append((x['md'],x['refsd'],h['c'],h['r'],h['ne']))
    med=np.median([a[1] for a in X]); m={e:np.median([a[4][e,'d','long'].mean() for a in X]) for e in hvc.BIRDS[b]['el']}
    D[b]=[(a[0],a[2],a[3],{e:(1/3<a[1]/med<3 and 1/3<a[4][e,'d','long'].mean()/m[e]<3) for e in m},a[4]) for a in X]
pickle.dump(D,open("D.pkl","wb"))
def val(b,e,days,cut,ref='d',o='long',c=0,thr='mean',minn=1):
    use=[a for a in D[b] if a[1]==c and a[2]>=cut and a[3][e]]
    ds=sorted({a[0] for a in use},key=lambda d:hvc.date_of(b,d)); ds=[d for d in ds if sum(a[0]==d for a in use)>=minn]
    if days=='young': ds=ds[:1]
    if not ds: return None
    T=[hvc.burst_table(np.array([a[4][e,ref,o] for a in use if a[0]==d]),thr) for d in ds]
    return {k:np.nanmean(np.concatenate([t[k] for t in T])) for k in T[0]}|{'n':sum(len(t['dur']) for t in T),'d':ds[0]}
G=[(b,e) for b in hvc.BIRDS for e in hvc.BIRDS[b]['el']]
def grp(label,days='a',**k):
    V={}
    for b,e in G:
        dd='young' if (days=='a' or hvc.BIRDS[b]['group']=='juvenile') else 'all'
        V[b,e]=val(b,e,dd,**k)
    A=[g for g in G if hvc.BIRDS[g[0]]['group']=='adult']; J=[g for g in G if g not in A]
    if any(v is None for v in V.values()): print("missing",[g for g in V if V[g] is None])
    out=[]
    for m,s in (('dur',1e3),('dur_in',1e3),('all',1e3),('rate',1),('rate_in',1),('rate_ioi',1)):
        a=[V[g][m]*s for g in A if V[g]]; j=[V[g][m]*s for g in J if V[g]]
        out.append("%s J%.1f A%.1f p%.3f"%(m,np.median(j),np.median(a),ranksums(j,a).pvalue))
    print(label,days,'|',' | '.join(out))
    return V
for cut in (.853,.8,.7,.6):
  for days in 'ab':
    V=grp("cut%.3f"%cut,days,cut=cut)
    if days=='a' and cut in(.853,.7): print({g:(V[g]['d'],V[g]['n'],round(V[g]['dur']*1e3,1),round(V[g]['rate'],1)) for g in V})
grp("wire",cut=.853,ref='w'); grp("longer",cut=.853,o='longer'); grp("lab",cut=.853,o='lab'); grp("cand2",cut=.853,c=1)
grp("cand2 .7",cut=.7,c=1)
grp("median",cut=.853,thr='median'); grp("m+sd",cut=.853,thr='mean+sd'); grp("min10",cut=.853,minn=10); grp("min10",days='b',cut=.853,minn=10)
X
v/bin/python g.py $E
```

```
cut0.853 a | dur J25.8 A19.5 p0.055 | dur_in J26.4 A19.6 p0.037 | all J25.0 A19.4 p0.037 | rate J20.9 A24.4 p0.078 | rate_in J19.1 A23.8 p0.025 | rate_ioi J21.3 A25.2 p0.025
{('blk161', 2): ('0307', 116, np.float64(22.4), np.float64(22.3)), ('o222', 1): ('0417', 593, np.float64(18.6), np.float64(26.8)), ('o222', 2): ('0417', 593, np.float64(19.1), np.float64(25.8)), ('r87', 1): ('0119', 2, np.float64(19.9), np.float64(24.0)), ('r87', 2): ('0119', 2, np.float64(23.7), np.float64(22.0)), ('w293', 2): ('0913', 57, np.float64(17.8), np.float64(24.8)), ('bu15', 2): ('1230', 882, np.float64(21.0), np.float64(23.6)), ('bu46', 2): ('0108', 28, np.float64(23.5), np.float64(22.7)), ('bu57', 2): ('0128', 16, np.float64(30.1), np.float64(15.4)), ('bu70', 2): ('0417', 62, np.float64(19.8), np.float64(24.5)), ('bu81', 1): ('0308', 3, np.float64(28.8), np.float64(18.2)), ('bu81', 2): ('0308', 3, np.float64(28.2), np.float64(19.2))}
cut0.853 b | dur J25.8 A20.3 p0.078 | dur_in J26.4 A20.2 p0.055 | all J25.0 A19.9 p0.055 | rate J20.9 A23.0 p0.200 | rate_in J19.1 A23.0 p0.078 | rate_ioi J21.3 A24.3 p0.078
cut0.800 a | dur J21.2 A18.8 p0.150 | dur_in J21.7 A18.9 p0.109 | all J21.0 A18.7 p0.150 | rate J23.5 A24.5 p0.631 | rate_in J21.8 A23.2 p0.522 | rate_ioi J24.2 A25.1 p0.200
cut0.800 b | dur J21.2 A20.1 p0.522 | dur_in J21.7 A20.2 p0.262 | all J21.0 A19.6 p0.423 | rate J23.5 A23.8 p1.000 | rate_in J21.8 A23.2 p0.873 | rate_ioi J24.2 A24.5 p1.000
cut0.700 a | dur J21.7 A19.6 p0.200 | dur_in J22.1 A19.9 p0.150 | all J21.5 A19.4 p0.262 | rate J23.0 A24.6 p0.262 | rate_in J21.5 A23.5 p0.109 | rate_ioi J23.9 A25.0 p0.150
{('blk161', 2): ('0307', 198, np.float64(22.6), np.float64(22.3)), ('o222', 1): ('0417', 628, np.float64(19.4), np.float64(26.2)), ('o222', 2): ('0417', 628, np.float64(19.9), np.float64(25.3)), ('r87', 1): ('0115', 14, np.float64(19.3), np.float64(24.5)), ('r87', 2): ('0115', 14, np.float64(24.3), np.float64(20.6)), ('w293', 2): ('0913', 69, np.float64(17.9), np.float64
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
E=$PWD/entries/crandall-2007; cd $TMPDIR; cat > s.py <<'X'
import sys; sys.path.insert(0,sys.argv[1])
import hvc,numpy as np,pickle
from scipy.stats import pearsonr,f_oneway
for b in sys.argv[2].split(','):
    R=pickle.load(open("F_%s.pkl"%b,"rb"))
    ref=np.median([x['refsd'] for x in R if x['ok']])
    for cut in (.853,.7):
        rows=[]; per=[]
        for md in sorted({x['md'] for x in R},key=lambda d:hvc.date_of(b,d)):
            H=[h for x in R if x['ok'] and x['md']==md and 'female' not in x['folder'] and 1/3<x['refsd']/ref<3 for h in x['hits'] if h['c']==0 and h['r']>=cut]
            if len(H)<5: continue
            T=[hvc.burst_table(np.array([h['ne'][e,'d','long'] for h in H])) for e in hvc.BIRDS[b]['el']]
            ev=np.array([h['ev'] for h in H]) if 'ev' in H[0] else np.full((len(H),3),np.nan)
            rows.append([hvc.age(b,md),len(H)]+[T[0]['dur'].mean()*1e3,T[0]['rate'].mean(),T[-1]['dur'].mean()*1e3,T[-1]['rate'].mean(),np.nanmean(ev[:,0]),np.nanmean(ev[:,1]),np.nanmean(ev[:,2])*1e3]); per.append(T[0]['all'])
        r=np.array(rows); print(b,cut); print(np.round(r,2))
        for nm,c in (('dur e0',2),('rate e0',3),('dur e-1',4),('EV',6)): print("  age vs",nm,"r=%.2f p=%.3g"%pearsonr(r[:,0],r[:,c]))
        for c in (2,4): print("  EV vs dur r=%.2f p=%.3g"%pearsonr(r[:,6],r[:,c]))
        print("  ANOVA",f_oneway(*per))
X
v/bin/python s.py $E bu81 >s1 & v/bin/python s.py $E bu70 >s2 & v/bin/python s.py $E bu46,bu57 >s3 & wait; cat s1 s2 s3
```

```
bu81 0.853
[[ 83.    10.    26.12  18.78  24.18  20.29   0.38  -2.59 186.39]
 [ 84.    26.    24.05  19.63  23.91  20.97   0.32  -2.57 181.3 ]
 [ 85.    19.    24.64  19.13  24.46  20.01   0.27  -2.64 173.72]
 [ 86.    26.    22.72  20.44  23.46  21.32   0.29  -2.64 180.85]
 [ 87.    11.    22.31  21.48  24.79  20.51   0.36  -2.8  175.72]
 [ 88.    16.    26.02  19.21  24.34  20.35   0.41  -2.74 186.  ]
 [ 89.    10.    25.08  19.84  19.63  24.38   0.29  -2.69 180.5 ]
 [ 90.     6.    23.17  20.7   22.99  21.71   0.26  -2.69 192.14]
 [ 91.    30.    23.42  21.05  23.12  22.06   0.26  -2.75 182.55]
 [ 92.    58.    22.99  21.8   22.67  22.43   0.25  -2.7  179.22]]
  age vs dur e0 r=-0.39 p=0.262
  age vs rate e0 r=0.72 p=0.0192
  age vs dur e-1 r=-0.48 p=0.164
  age vs EV r=-0.51 p=0.131
  EV vs dur r=0.55 p=0.0971
  EV vs dur r=0.45 p=0.196
  ANOVA F_onewayResult(statistic=np.float64(1.1188789933052439), pvalue=np.float64(0.34528645554874143))
bu81 0.7
[[ 6.7000e+01  5.0000e+00  1.9400e+01  2.5140e+01  2.1590e+01  2.3020e+01
[... 177 more lines not kept]
```

**Agent calls Bash**

```bash
E=$PWD/entries/crandall-2007; cd $TMPDIR; cat > f1.py <<'X'
import sys; sys.path.insert(0,sys.argv[1])
import hvc,numpy as np,pickle
for b in sys.argv[2].split(','):
    R=pickle.load(open("F_%s.pkl"%b,"rb")); ref=np.median([x['refsd'] for x in R if x['ok']])
    for md in sorted({x['md'] for x in R},key=lambda d:hvc.date_of(b,d))[:6]:
        X=[x for x in R if x['ok'] and x['md']==md and x.get('edge') and 1/3<x['refsd']/ref<3]
        if len(X)<3: continue
        for e in hvc.BIRDS[b]['el']:
          for r in 'd':
            G=[x['edge']['env'][e,r] for x in X]
            pre=[g[0] for g,x in zip(G,X) if x['edge']['pre_silent']]; post=[g[1] for g,x in zip(G,X) if x['edge']['post_silent']]
            if len(pre)<3 or len(post)<3: print(b,md,'few silent',len(X),len(pre),len(post)); continue
            A=np.nanmean(pre,0); B=np.nanmean(post,0); q=int(.1*hvc.FE)
            s=[]
            for nm,j in (('sil',2),('quiet',3)):
                bl=np.nanmean([g[j] for g in G]); y=A[:len(A)-q]>bl; z=B[q:]>bl
                lead=(np.flatnonzero(~y[::-1])[0] if (~y).any() else len(y))/hvc.FE; lag=(np.flatnonzero(~z)[0] if (~z).any() else len(z))/hvc.FE
                s.append("%s bl%.0f lead%.3f lag%.3f"%(nm,bl,lead,lag))
            k=int(.05*hvc.FE); f=lambda v:np.array([np.nanmean(v[i:i+k]) for i in range(0,len(v)-k+1,k)]).round().astype(int)
            print(b,md,hvc.age(b,md),e,r,"n",len(X),len(pre),len(post),*s); print("   pre",f(A),"post",f(B))
X
v/bin/python f1.py $E bu81,blk161,r87,w293,bu46,bu57
```

```
/tmp/claude-1001/f1.py:13: RuntimeWarning: Mean of empty slice
  A=np.nanmean(pre,0); B=np.nanmean(post,0); q=int(.1*hvc.FE)
bu81 0221 67 1 d n 22 18 13 sil bl736 lead0.048 lag0.000 quiet bl584 lead0.500 lag0.500
   pre [749 703 785 704 720 686 726 719 700 811 768 714] post [690 651 673 709 675 735 724 711 764 805 917 862]
bu81 0221 67 2 d n 22 18 13 sil bl971 lead0.052 lag0.000 quiet bl697 lead0.498 lag0.500
   pre [ 853  831  897  846  861  831  852  896  901 1170 1012 1035] post [ 972  848  801  820  766  855  841  834  867  930 1039 1008]
bu81 0223 69 1 d n 5 4 5 sil bl710 lead0.045 lag0.000 quiet bl560 lead0.297 lag0.500
   pre [679 606 601 580 582 605 613 624 655 873 740 690] post [ 706  636  613  611  606  994 1101  673  766  583 1026 1007]
bu81 0223 69 2 d n 5 4 5 sil bl1089 lead0.066 lag0.000 quiet bl739 lead0.497 lag0.361
   pre [ 885  851  839  785  895  935  901  937 1065 1531 1141 1246] post [1208  994  977  848  824 1220 1289  872 1002  777 1221 1214]
bu81 0226 72 1 d n 43 28 30 sil bl766 lead0.044 lag0.000 quiet bl649 lead0.498 lag0.500
   pre [799 742 734 769 788 714 713 714 735 798 759 748] post [762 751 768 694 734 776 739 779 794 784 792 805]
bu81 0226 72 2 d n 43 28 30 sil bl1165 lead0.057 lag0.000 quiet bl795 lead0.498 lag0.500
   pre [ 972  934  951  995 1032  978 1009 1017 1116 1629 1141 1369] post [1254 1102  962  867  933  982  925  965  954  949  951  985]
bu81 0227 73 1 d n 36 27 25 sil bl775 lead0.058 lag0.000 quiet bl648 lead0.499 lag0.500
   pre [744 728 743 785 822 825 759 754 763 821 816 791] post [743 729 709 712 720 791 780 815 807 767 732 804]
bu81 0227 73 2 d n 36 27 25 sil bl1143 lead0.057 lag0.000 quiet bl768 lead0.499 lag0.500
   pre [ 885  902  916  991 1066 1082 1027 1031 1128 1510 1175 1373] post [1238 1075  899  842  902  955  925  943  932  848  840  928]
bu81 0228 74 1 d n 31 21 22 sil bl891 lead0.044 lag0.000 quiet bl692 lead0.499 lag0.500
   pre [ 820  884 1084  806  769  771  771  792  803  955  884  855] post [ 792  7
[... 56 more lines not kept]
```

**Agent calls Bash**

```bash
E=$PWD/entries/crandall-2007; cd $E; python - <<'X'
s=open('hvc.py').read()
s=s.replace('''                h["se"] = se[i:i + n]
''','').replace("features(sng[i * DOWN:(i + n) * DOWN])","features(sng[i * DOWN:(i + n) * DOWN]).astype(np.float16)")
s=s.replace("import numpy as np\nimport scipy.io","import numpy as np\nimport scipy.io",1)
s+='''

# ---------------------------------------------------------------- selection
def motifs(bird, recs):
    """Flat list of motif matches. ok[e] is the validity of electrode e in that file.

    ASSUMPTION: the paper gives no rule for dead or overloaded recordings. A match is used for an
    electrode when the SD of the reference and the electrode's mean envelope are within a factor of 3
    of their medians over the bird. Sessions labelled "female" are left out, since every recording of
    the paper was made in the absence of a female (Methods, Subjects)."""
    out = []
    for x in recs:
        if x["ok"] and "female" not in x["folder"]:
            for h in x["hits"]:
                out.append(dict(h, md=x["md"], folder=x["folder"], refsd=x["refsd"], name=x["name"]))
    lvl = {e: np.array([h["ne"][e, "d", "long"].mean() for h in out]) for e in BIRDS[bird]["el"]}
    ref = np.array([h["refsd"] for h in out])
    good = lambda v: (v > np.median(v) / 3) & (v < np.median(v) * 3)
    g = {e: good(v) & good(ref) for e, v in lvl.items()}
    for i, h in enumerate(out):
        h["ok"] = {e: bool(g[e][i]) for e in g}
    return out


def days_of(bird, M, e, cut, c=0, minn=1, valid=True):
    n = {}
    for h in M:
        if h["c"] == c and h["r"] >= cut and (h["ok"][e] or not valid):
            n[h["md"]] = n.get(h["md"], 0) + 1
    return sorted([d for d in n if n[d] >= minn], key=lambda d: date_of(bird, d))


def day_table(M, md, e, cut, c=0, ref="d", order="long", thr="mean", valid=True, folder=None):
    Y = [h["ne"][e, ref, order] for h in M if h["md"] == md and h["c"] == c and h["r"] >= cut
         and (h["ok"][e] or not valid) and (folder is None or h["folder"].startswith(folder))]
    return burst_table(np.array(Y), thr) if Y else None


def electrode(bird, M, e, cut, which="young", minn=1, c=0, **k):
    """One electrode's burst measures: ms for durations and Hz for rates, with days and motif count."""
    ds = days_of(bird, M, e, cut, c, minn)
    ds = ds[:1] if which == "young" else ds
    if not ds:
        return None
    T = [day_table(M, d, e, cut, c, **k) for d in ds]
    v = {m: float(np.nanmean(np.concatenate([t[m] for t in T]))) for m in T[0]}
    for m in ("dur", "dur_in", "all", "all_in"):
        v[m] *= 1e3
    return dict(v, n=sum(len(t["dur"]) for t in T), days=ds)


# ---------------------------------------------------------------- song similarity
def scale_features(F):
    """Median and MAD of each feature over a list of motifs."""
    A = np.concatenate(F).astype(float)
    m = np.median(A, 0)
    return m, np.median(np.abs(A - m), 0) + 1e-9


def best_match(A, B, w=25):
    """For each 50 ms stretch of A, its smallest mean squared feature distance to any stretch of B.
    A and B are scaled features every 2 ms, so w = 25 frames is 50 ms, the interval of Sound
    Analysis Pro's similarity."""
    D = ((A[:, None] - B[None])**2).mean(2)
    n, m = len(A) - w + 1, len(B) - w + 1
    S = np.zeros((n, m))
    for k in range(w):
        S += D[k:k + n, k:k + m]
    return S.min(1) / w


def _sim(a):
    ref, tests, thr = a
    return [100 * float(np.mean([np.mean(best_match(A, B) < thr) for A in ref for B in t if A is not B])) for t in tests]


def pmap(f, jobs, procs=4):
    with get_context("spawn").Pool(procs) as p:
        return p.map(f, jobs, chunksize=1)
'''
open('hvc.py','w').write(s)
X
cat > requirements.in <<'X'
aiohttp
fsspec
ipykernel
matplotlib
numpy
pandas
requests
scipy
X
cat ../fouke-2025/requirements.in; sed -n 1,60p $E/../../tools/entry.py; python - <<'X'
import json
n=json.load(open('entries/fouke-2025/reproduce_fouke_2025.ipynb'))
print(n['metadata']); 
for c in n['cells'][:6]: print(c['cell_type'],c['metadata'],''.join(c['source'])[:1500]); print('--')
for c in n['cells'][-2:]: print(c['cell_type'],c['metadata'],''.join(c['source'])[:2500])
X
```

```
dandi
h5py
matplotlib
numpy
pandas
remfile
scipy
statsmodels
"""Lock, check and run one entry. This is the whole local workflow for a deposit.

    python tools/entry.py lock  entries/<name>   # pin the environment
    python tools/entry.py check entries/<name>   # validate metadata and conventions
    python tools/entry.py check entries/*/       # the same for every entry, in one process
    python tools/entry.py run   entries/<name>   # execute every notebook from a clean environment
    python tools/entry.py all   entries/<name>   # check, then run
    python tools/entry.py handover entries/<name> # the verifier's package, from the executed copies

`lock` compiles the entry's requirements.in (direct dependencies only) into
requirements.lock.txt with every version pinned.

[... 196 more lines not kept]
```

**Agent**

Now the notebook builder. It also emits a dev script that runs the same cells on the cached recordings, so I can debug without re-streaming.

**Agent calls Bash**

```bash
cat > $TMPDIR/build.py <<'PYEOF'
import nbformat as nbf, sys, re
C=[]
def md(s,tag=None): C.append(("md",s.strip("\n"),tag))
def code(s,tag=None): C.append(("code",s.strip("\n"),tag))
RES=eval(open(sys.argv[2]).read()) if len(sys.argv)>2 else {}
def res(k): md(RES.get(k,"**Result: to be written.**"))

md(RES.get("header","# header"))
code('''
import os
os.environ["OMP_NUM_THREADS"] = os.environ["OPENBLAS_NUM_THREADS"] = "1"
import time, warnings, zipfile, zlib
from collections import Counter, defaultdict
import fsspec
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats
import hvc

warnings.filterwarnings("ignore", category=RuntimeWarning)
pd.set_option("display.width", 220); pd.set_option("display.max_columns", 40); pd.set_option("display.max_rows", 300)
seed = lambda claim, k=0: zlib.crc32(f"crandall-2007/{claim}".encode()) + 1000 * k
BIRDS = hvc.BIRDS
ADULT = [(b, e) for b in BIRDS for e in BIRDS[b]["el"] if BIRDS[b]["group"] == "adult"]
JUV = [(b, e) for b in BIRDS for e in BIRDS[b]["el"] if BIRDS[b]["group"] == "juvenile"]
print("data set crcns:am-2/unversioned,", hvc.BUCKET)
print(fsspec.open(hvc.BUCKET + "checksums.md5").open().read().decode())
t0 = time.time()
index = hvc.index()
templates = {b: [hvc.template(b, c, index[b]) for c in (0, 1)] for b in BIRDS}
print(f"{sum(map(len, index.values()))} recordings listed in {time.time() - t0:.0f} s")
''')
code('''#LOAD
recs, M = {}, {}
for group in (["bu70"], ["bu81"], [b for b in BIRDS if b not in ("bu70", "bu81")]):
    r = hvc.load(group, index, templates)
    for b in group:
        recs[b], M[b] = r[b], hvc.motifs(b, r[b])
    print(group, f"{time.time() - t0:.0f} s")
''')
md('''
## Data check

Each check of the description against the files is stated under its output.''')
code('''
rows = []
for b in BIRDS:
    for d in sorted({r["md"] for r in recs[b]}, key=lambda d: hvc.date_of(b, d)):
        R = [r for r in recs[b] if r["md"] == d]
        ok = [r for r in R if r["ok"]]
        m = [h for h in M[b] if h["md"] == d and h["c"] == 0]
        rows.append(dict(bird=b, group=BIRDS[b]["group"], date=hvc.date_of(b, d), age=hvc.age(b, d), implant_day=hvc.implant_day(b, d),
                         files=len(R), unreadable=len(R) - len(ok), minutes=round(sum(r.get("dur", 0) for r in ok) / 60, 1),
                         ref_sd=round(np.median([r["refsd"] for r in ok if "refsd" in r])),
                         r60=sum(h["r"] >= .6 for h in m), r70=sum(h["r"] >= .7 for h in m), r80=sum(h["r"] >= .8 for h in m)))
days = pd.DataFrame(rows)
print("One row per bird and day. ref_sd is in raw counts; r60 to r80 count the matches to the canonical motif at a correlation of 0.6 to 0.8.")
print(days.to_string(index=False))
print("\\nPer bird:"); print(days.groupby(["group", "bird"], sort=False).agg(days=("date", "size"), first_age=("age", "min"), last_age=("age", "max"), files=("files", "sum"), unreadable=("unreadable", "sum"), minutes=("minutes", "sum")).to_string())
dur = np.concatenate([[r["dur"] for r in recs[b] if r["ok"]] for b in BIRDS])
print(f"\\nRecording length: {dur.min():.2f} to {dur.max():.2f} s, median {np.median(dur):.2f} s")
''', "sanity")
code('''
# Recordings deposited twice: same size and CRC-32 in the zip directories.
def sizes(z):
    return [(b, m[0], m[2], m[4]) for b in BIRDS for y, m in index[b] if y == z]
seen = defaultdict(list)
for b in BIRDS:
    for z, m in index[b]:
        seen[m[4], m[2]].append(m[0])
dup = [v for v in seen.values() if len(v) > 1]
print("recordings with an identical copy:", len(dup), dup[:5])
stems = Counter((b, hvc.when(m[0])[2]) for b in BIRDS for _, m in index[b])
print("file names used twice within a bird:", sum(v > 1 for v in stems.values()))

# Song and neural channels share a clock: the averaged neural envelope around song onset (100 ms bins of 25 ms).
print("\\nNeural envelope (wire minus reference) around the first sound, as a ratio to its mean 500 to 300 ms before it:")
for b in BIRDS:
    for e in BIRDS[b]["el"]:
        P = [r["edge"]["env"][e, "d"][0] for r in recs[b] if r.get("edge") and r["edge"]["pre_silent"]]
        a = np.nanmean(P, 0); k = int(.025 * hvc.FE); on = len(a) - int(.1 * hvc.FE)
        base = a[:int(.2 * hvc.FE)].mean()
        print(f"  {b} e{e} n={len(P):4d}", " ".join(f"{1000 * j * k / hvc.FE:+.0f}ms:{a[on + j * k:on + (j + 1) * k].mean() / base:.2f}" for j in range(-5, 4)))
''', "sanity")
md(RES.get("sanity","sanity text"))
code('''
# Zip directories: stored 32-bit offsets against the size of each file.
for z in [z for b in BIRDS for z in BIRDS[b]["zips"]]:
    f = fsspec.open(hvc.BUCKET + z + ".zip", block_size=2**20).open()
    e = zipfile._EndRecData(f)
    n_bad = 0
    print(f"{z:10s} size {f.size:>12,} B | directory stored at {e[6]:>13,}, found at {e[9] - e[5]:>14,} | difference {(e[9] - e[5] - e[6]) / 2**20:>9.1f} MiB | zip64 record: {e[0] == zipfile.stringEndArchive64}")
''', "finding-zip-offsets")
code('''
# Orange222.zip: read the header of every member around the place where 20 MiB are missing.
f = fsspec.open(hvc.BUCKET + "Orange222.zip", block_size=2**16).open()
z = zipfile.ZipFile(f); shift = 20 * 2**20
lost = []
for i in z.infolist()[100:160]:
    stored = i.header_offset + shift           # zipfile subtracts the 20 MiB from every offset
    head = []
    for off in (stored, stored - shift):
        f.seek(off); h = f.read(30 + len(i.filename)); head.append(h[:4] == b"PK\\x03\\x04" and h[30:] == i.filename.encode())
    if not head[1] and not (head[0] and stored + i.compress_size < 156465164 + 1):
        lost.append(i.filename.split("/")[-1])
print("members with no readable header, or cut by the gap:", len(lost)); print(lost)
print("unreadable recordings in the full pass:", {b: sum(not r["ok"] for r in recs[b]) for b in BIRDS})
''', "finding-orange222-gap")
code('''
# Sessions whose reference or electrode is dead or overloaded, in raw counts.
rows = []
for b in BIRDS:
    med = np.median([h["refsd"] for h in M[b]])
    lvl = {e: np.median([h["ne"][e, "d", "long"].mean() for h in M[b]]) for e in BIRDS[b]["el"]}
    for d in dict.fromkeys(h["folder"] for h in M[b]):
        H = [h for h in M[b] if h["folder"] == d]
        for e in lvl:
            bad = np.mean([not h["ok"][e] for h in H])
            if bad > .05:
                rows.append(dict(bird=b, session=d, electrode=e, motifs=len(H), left_out=f"{bad:.0%}", ref_sd=round(np.median([h["refsd"] for h in H])), bird_ref_sd=round(med),
                                 envelope=round(np.median([h["ne"][e, "w", "long"].mean() for h in H]), 1), bird_envelope=round(np.median([h["ne"][e, "w", "long"].mean() for h in M[b]]))))
print(pd.DataFrame(rows).to_string(index=False))
print("matches left out, all birds:", {(b, e): f"{sum(not h['ok'][e] for h in M[b])}/{len(M[b])}" for b in BIRDS for e in BIRDS[b]["el"]})
''', "finding-bad-sessions")
code('''
# Sessions whose folder names carry a label that no document explains.
for b in BIRDS:
    c = Counter(m[0].split("/")[-2] for _, m in index[b])
    for k, n in c.items():
        if any(w in k for w in ("fem", "only", "last")):
            print(b, k, n, "files")
''', "finding-session-labels")
code('''
# Days in the files against the days the paper reports.
s = days[days.r60 > 0].groupby("bird", sort=False).agg(first_age=("age", "min"), last_age=("age", "max"), days=("date", "size"), first_implant_day=("implant_day", "min"))
print(s.to_string())
print("Paper: Blue-70 on 37 days, 72 to 111 days of age; earliest ages of the five juveniles 62, 65, 66, 72 and 72 days.")
print("Blue-81, 7 days after implant (02-24):", days[(days.bird == "bu81") & (days.implant_day == 7)][["files", "r60"]].values.tolist(), "[files, motif matches]; the paper has 41 motifs")
print("Blue-70, 6 days after implant:", int(((days.bird == "bu70") & (days.implant_day == 6)).sum()), "recordings")
''', "finding-missing-days")
code('''
# Longest silent stretch in any recording, and the scale of the numbers.
for b in BIRDS:
    print(b, f"longest silence {max(r.get('maxsil') or 0 for r in recs[b]):.2f} s in {len(recs[b])} files")
z, m = index["blk161"][20]
d = hvc.fetch(hvc.BUCKET + z + ".zip", [m])[0][1]
print("variables:", {k: (v.dtype.name, v.shape, int(v.min()), int(v.max())) for k, v in d.items()}, "and no scale, gain or sampling rate")
''', "finding-silence-and-scale")

md('''
## Methods shared by the burst claims

The canonical motifs are picked by eye (O1, an assumption). They are drawn here from the recordings.''')
code('''
fig, ax = plt.subplots(3, 3, figsize=(15, 8))
for a, b in zip(ax.flat, BIRDS):
    env, x = templates[b][0]
    a.specgram(x.astype(float), NFFT=400, noverlap=330, Fs=hvc.FS, cmap="gray_r", vmin=-35)
    a.plot(np.arange(len(env)) / hvc.FE, env / env.max() * 7500, color="tab:red", lw=1); a.set_ylim(500, 8000)
    a.set_title(f"{b} ({BIRDS[b]['group']}), {hvc.MOTIFS[b][0][0]}", fontsize=9); a.set_xlabel("s"); a.set_ylabel("Hz")
plt.tight_layout(); plt.show()
r6 = np.sort([h["r"] for h in M["blk161"] if h["md"] == "0307" and h["c"] == 0])[::-1]
CUT = float(r6[115])
print(f"O2 (a): Black-161 has {len(r6)} matches at 6 days after implant with r >= 0.6; r >= {CUT:.3f} gives the paper's 116 motifs. This cut is used for every bird.")
n7 = sum(h["r"] >= CUT for h in M["blk161"] if h["md"] == "0308" and h["c"] == 0); n7v = sum(h["r"] >= CUT and h["ok"][2] for h in M["blk161"] if h["md"] == "0308" and h["c"] == 0)
print(f"At 7 days the same cut gives {n7} motifs, {n7v} with a working recording (paper: 103).")
''')

md('''
## Longer bursts in juveniles (fig2c-burst-duration)

> HVC activity bursts during learned song motifs are longer in juveniles than in adults.

The primary reading, fixed before the full data were read: the count-calibrated cut (O2 a), low-pass order
2940 (O3 a), wire minus reference (O4 a), bursts at the motif's edges kept (O6 a), the mean over motifs of each
motif's mean (O7 a), and the youngest day with motifs of every bird (reading a of the days).''')
code('''
BASE = dict(cut=CUT, days="a", ref="d", order="long", thr="mean", minn=1, c=0)
def table(birds=None, **k):
    k = {**BASE, **k}; cut, dd = k.pop("cut"), k.pop("days")
    V = {}
    for b, e in ADULT + JUV:
        if birds and b not in birds: continue
        V[b, e] = hvc.electrode(b, M[b], e, cut, "all" if dd == "b" and (b, e) in ADULT else "young", **k)
    return V
def compare(V, m):
    j = [V[g][m] for g in JUV if V.get(g)]; a = [V[g][m] for g in ADULT if V.get(g)]
    return dict(juv=np.median(j), adult=np.median(a), p=stats.ranksums(j, a).pvalue, n=f"{len(j)}/{len(a)}")
def show(V):
    print(pd.DataFrame([dict(group=BIRDS[b]["group"], bird=b, electrode=e, day=v["days"][0], age=hvc.age(b, v["days"][0]), motifs=v["n"],
          dur_ms=v["dur"], dur_no_edge=v["dur_in"], dur_all_bursts=v["all"], rate_hz=v["rate"], rate_ioi=v["rate_ioi"]) for (b, e), v in V.items() if v]).round(2).to_string(index=False))
V0 = table(); show(V0)
VARIANTS = [("primary", {}), ("days (b): all adult days", dict(days="b")), ("cut 0.8", dict(cut=.8)), ("cut 0.7", dict(cut=.7)), ("cut 0.6", dict(cut=.6)),
            ("cut 0.8, days (b)", dict(cut=.8, days="b")), ("cut 0.7, days (b)", dict(cut=.7, days="b")), ("cut 0.6, days (b)", dict(cut=.6, days="b")),
            ("O3 order 5880", dict(order="longer")), ("O3 (b) order 256", dict(order="lab")), ("O4 (b) wire", dict(ref="w")),
            ("O1 second motif", dict(c=1)), ("O1 second motif, cut 0.7", dict(c=1, cut=.7)), ("days with 10+ motifs", dict(minn=10)),
            ("without bu15 and bu70 (93+ days)", dict(birds=[b for b in BIRDS if b not in ("bu15", "bu70")]))]
VV = {n: table(**k) for n, k in VARIANTS}
def report(ms):
    print(pd.DataFrame([dict(variant=n, measure=l, **{k: (round(v, 3) if not isinstance(v, str) else v) for k, v in compare(V, m).items()}) for n, V in VV.items() for m, l in ms if (n == "primary" or m == ms[0][0] or n.startswith("days (b)"))]).to_string(index=False))
print("\\nMedians over electrodes and Wilcoxon rank-sum p (juvenile/adult electrodes). The first measure is shown under every reading:")
report([("dur", "duration, ms"), ("dur_in", "O6 (b) no edge bursts"), ("all", "O7 (b) over bursts")])
''', "claim:fig2c-burst-duration")
code('''
fig, ax = plt.subplots(1, 2, figsize=(8, 3.4))
for a, m, l in ((ax[0], "dur", "burst duration (ms)"), (ax[1], "rate", "burst rate (Hz)")):
    for x, G, col in ((0, JUV, "tab:red"), (1, ADULT, "black")):
        a.plot([x] * len(G), [V0[g][m] for g in G if V0[g]], "o", color=col)
    a.set_xticks([0, 1], ["juvenile", "adult"]); a.set_xlim(-.5, 1.5); a.set_ylabel(l)
plt.tight_layout(); plt.show()
print("plotted range:", {m: (round(min(v[m] for v in V0.values() if v), 1), round(max(v[m] for v in V0.values() if v), 1)) for m in ("dur", "rate")})
''')
res("fig2c")
md('''
## Higher burst rate in adults (fig2d-burst-rate)

> The rate of HVC activity bursts during learned song motifs is higher in adults than in juveniles.''')
code('''
report([("rate", "bursts / motif duration"), ("rate_ioi", "O5 (b) 1 / onset interval"), ("rate_in", "O6 (b) no edge bursts")])
print("\\nO5 (b) under every reading:")
print(pd.DataFrame([dict(variant=n, **compare(V, "rate_ioi")) for n, V in VV.items()]).round(3).to_string(index=False))
''', "claim:fig2d-burst-rate")
res("fig2d")
md('''
## Other burst thresholds (burst-threshold-robust)

> The differences in burst duration and rate do not depend on the burst threshold; they hold when the median or
> the mean plus one SD replaces the mean.''')
code('''
rows = []
for thr in ("mean", "median", "mean+sd"):
    for n, k in (("primary", {}), ("cut 0.7", dict(cut=.7)), ("O4 (b) wire", dict(ref="w")), ("O3 order 5880", dict(order="longer")), ("days (b)", dict(days="b"))):
        V = table(thr=thr, **k)
        for m in ("dur", "rate", "rate_ioi"):
            rows.append(dict(threshold=thr, variant=n, measure=m, **compare(V, m)))
print(pd.DataFrame(rows).round(3).to_string(index=False))
''', "claim:burst-threshold-robust")
res("thr")
md('''
## Longer canonical motifs in adults (canonical-motif-longer-in-adults)

> The canonical motif of every adult is longer than that of every juvenile.''')
code('''
D = pd.DataFrame([dict(bird=b, group=BIRDS[b]["group"], motif1=hvc.MOTIFS[b][0][2] - hvc.MOTIFS[b][0][1], motif2=hvc.MOTIFS[b][1][2] - hvc.MOTIFS[b][1][1]) for b in BIRDS])
# extent of sound inside each pick: envelope above 5% of its 95th percentile
for c in (0, 1):
    D[f"sound{c + 1}"] = [(lambda k: (k[-1] - k[0]) / hvc.FE)(np.flatnonzero(templates[b][c][0] > .05 * np.percentile(templates[b][c][0], 95))) for b in BIRDS]
print(D.round(3).to_string(index=False))
for m in ("motif1", "motif2", "sound1", "sound2"):
    a, j = D[D.group == "adult"][m], D[D.group == "juvenile"][m]
    print(f"{m}: adult {a.min():.2f} to {a.max():.2f} s, median {a.median():.2f}; juvenile {j.min():.2f} to {j.max():.2f} s, median {j.median():.2f}; every adult longer: {a.min() > j.max()}")
hi, lo = D[["motif1", "motif2"]].max(axis=1), D[["motif1", "motif2"]].min(axis=1)
print(f"longest pick of each adult against shortest of each juvenile: {hi[D.group == 'adult'].min():.2f} against {lo[D.group == 'juvenile'].max():.2f} s")
print(f"shortest pick of each adult against longest of each juvenile: {lo[D.group == 'adult'].min():.2f} against {hi[D.group == 'juvenile'].max():.2f} s")
''', "claim:canonical-motif-longer-in-adults")
res("motif")
md('''
## Burst duration and entropy variance in a second juvenile (supfig3-second-juvenile)

> In another juvenile finch HVC burst duration also correlates with syllable entropy variance, whichever way that
> feature changes with development.

Days with at least 5 motifs count. Each day's entropy variance is the mean over 50 randomly drawn motifs (all when
fewer), and the burst duration the day's mean. The sign agrees with burst duration falling with age when r is
positive and entropy variance falls, or r is negative and it rises.''')
code('''
def series(b, e, cut, rng=None, n=50, minn=5):
    out = []
    for d in hvc.days_of(b, M[b], e, cut, minn=minn):
        H = [h for h in M[b] if h["md"] == d and h["c"] == 0 and h["r"] >= cut and h["ok"][e]]
        T = hvc.day_table(M[b], d, e, cut)
        ev = np.array([h["ev"][0] for h in H]); ev = ev[np.isfinite(ev)]
        if rng is not None and len(ev) > n: ev = rng.choice(ev, n, replace=False)
        out.append((hvc.age(b, d), len(H), 1e3 * np.nanmean(T["dur"]), np.nanmean(T["rate"]), np.nanmean(T["rate_ioi"]), ev.mean(), 1e3 * np.nanmean(T["all"])))
    return pd.DataFrame(out, columns=["age", "motifs", "dur", "rate", "rate_ioi", "ev", "dur_all"])
def sup3(k):
    rng = np.random.default_rng(seed("supfig3-second-juvenile", k)); rows = []
    for cut in (CUT, .8, .7, .6):
        for b, e in JUV:
            if b in ("bu15", "bu70"): continue
            S = series(b, e, cut, rng)
            if len(S) < 4: continue
            r, p = stats.pearsonr(S.dur, S.ev); ra, pa = stats.pearsonr(S.age, S.ev); rd, pd_ = stats.pearsonr(S.age, S.dur)
            rows.append(dict(cut=round(cut, 3), bird=b, electrode=e, days=len(S), r=r, p=p, r_ev_age=ra, r_dur_age=rd, p_dur_age=pd_, sign_ok=(r > 0) == (ra < 0), passes=bool(p < .05 and (r > 0) == (ra < 0))))
    return pd.DataFrame(rows)
S3 = [sup3(k) for k in range(5)]
print(S3[0].round(3).to_string(index=False))
print("\\nr under the five seeds, and how often each passes:")
q = S3[0][["cut", "bird", "electrode"]].copy()
for k in range(5): q[f"r{k}"] = S3[k].r.round(3); q[f"p{k}"] = S3[k].p.round(3)
q["passes"] = sum(s.passes.astype(int) for s in S3); print(q.to_string(index=False))
print("\\nBlue-81 by day, cut", round(CUT, 3)); print(series("bu81", 1, CUT).merge(series("bu81", 2, CUT)[["age", "dur"]], on="age", suffixes=("_e1", "_e2")).round(2).to_string(index=False))
''', "claim:supfig3-second-juvenile")
res("sup3")
md('''
## Song similarity and burst duration (supfig4-similarity-correlation)

> Song maturity, measured as the similarity of each day's motifs to those of the most mature day, correlates with
> HVC burst duration, so that bursts shorten as song matures.

Sound Analysis Pro is not run. Its similarity is approximated: five features per ms (Wiener entropy, FM, mean
frequency, AM, goodness of pitch), scaled by median and MAD, are compared over 50 ms stretches, and the
percentage is the share of the mature motif whose best match is closer than 95% of the best matches between
motifs of different birds.''')
code('''
FE_ = {b: hvc.scale_features([h["feat"] for h in M[b] if "feat" in h][::20]) for b in BIRDS}
allf = hvc.scale_features([h["feat"] for b in BIRDS for h in [h for h in M[b] if "feat" in h][::max(1, len(M[b]) // 100)]])
norm = lambda h: ((h["feat"].astype(float) - allf[0]) / allf[1])[::2]
rng = np.random.default_rng(seed("supfig4-similarity-correlation") + 1)
null = []
for a in BIRDS:
    for b in BIRDS:
        if a != b:
            A, B = [[h for h in M[x] if "feat" in h and h["r"] >= CUT] for x in (a, b)]
            for _ in range(4): null.append(hvc.best_match(norm(A[rng.integers(len(A))]), norm(B[rng.integers(len(B))])))
THR = np.percentile(np.concatenate(null), 5); print(f"threshold from {len(null)} pairs of motifs of different birds: {THR:.3f}")
def sup4_jobs(k):
    rng = np.random.default_rng(seed("supfig4-similarity-correlation", k)); jobs, keys = [], []
    for b in ("bu70", "bu81", "bu57", "bu46"):
        e = BIRDS[b]["el"][0]; ds = hvc.days_of(b, M[b], e, CUT, minn=5)
        pick = lambda d: [norm(h) for h in (lambda H: [H[i] for i in rng.choice(len(H), min(25, len(H)), replace=False)])([h for h in M[b] if h["md"] == d and h["c"] == 0 and h["r"] >= CUT and h["ok"][e]])]
        ref = pick(ds[-1])
        for d in ds: jobs.append((ref, [pick(d)], THR)); keys.append((k, b, d))
    return jobs, keys
J = [sup4_jobs(k) for k in range(5)]
sim = dict(zip(sum((k for _, k in J), []), [s[0] for s in hvc.pmap(hvc._sim, sum((j for j, _ in J), []))]))
rows = []
for b, e in JUV:
    if b == "bu15": continue
    T = {d: 1e3 * np.nanmean(hvc.day_table(M[b], d, e, CUT)["dur"]) for d in hvc.days_of(b, M[b], e, CUT, minn=5)}
    for last in (True, False):
        for k in range(5):
            ds = [d for d in T if (k, b, d) in sim]; ds = ds if last else ds[:-1]
            s = [sim[k, b, d] for d in ds]; r, p = stats.pearsonr(s, [T[d] for d in ds]); ra = stats.pearsonr([hvc.age(b, d) for d in ds], s)[0]
            rows.append(dict(bird=b, electrode=e, mature_day="in" if last else "out", seed=k, days=len(ds), sim_min=min(s), sim_max=max(s), r_sim_age=ra, r=r, p=p, passes=bool(r < 0 and p < .05)))
S4 = pd.DataFrame(rows); print(S4[S4.seed == 0].round(3).to_string(index=False))
print("\\nr over the five seeds:"); print(S4.groupby(["bird", "electrode", "mature_day"], sort=False).agg(r_min=("r", "min"), r_max=("r", "max"), p_min=("p", "min"), p_max=("p", "max"), passes=("passes", "sum")).round(3).to_string())
print("\\nDaily similarity (%), seed 0:"); print({b: {hvc.age(b, d): round(v) for (k, bb, d), v in sim.items() if k == 0 and bb == b} for b in ("bu70", "bu81", "bu57", "bu46")})
''', "claim:supfig4-similarity-correlation")
res("sup4")
md('''
## Blocked claims: what the files do show

The claims below cannot be judged. The cells give the part that could be computed, for the reader and as a check
of the method.

### Days since implantation (implant-day6-comparison, implant-day7-comparison)''')
code('''
rows = []
for d, day, exp in (("0307", 6, (23.1, 22.2, 116)), ("0308", 7, (20.7, 24.1, 103))):
    for n, k in (("primary", {}), ("wire", dict(ref="w")), ("order 5880", dict(order="longer")), ("order 256", dict(order="lab")), ("no validity rule", dict(valid=False)), ("session A", dict(valid=False, folder="sngblk161" + d + "wtrigA")), ("session C", dict(folder="sngblk161" + d + "wtrigC"))):
        T = hvc.day_table(M["blk161"], d, 2, CUT, **k)
        if T: rows.append(dict(implant_day=day, variant=n, motifs=len(T["dur"]), dur=1e3 * np.nanmean(T["dur"]), rate=np.nanmean(T["rate"]), rate_ioi=np.nanmean(T["rate_ioi"]), paper_dur=exp[0], paper_rate=exp[1], paper_n=exp[2]))
print("Adult side, Black-161:"); print(pd.DataFrame(rows).round(1).to_string(index=False))
print("\\nJuvenile side: Blue-70 day 6 and Blue-81 day 7.")
print(days[((days.bird == "bu70") | (days.bird == "bu81")) & (days.implant_day <= 11)][["bird", "date", "implant_day", "files", "r60", "r70", "r80"]].to_string(index=False), "\\nfirst Blue-70 day:", days[days.bird == "bu70"].implant_day.min())
''', "claim:implant-day6-comparison")
res("implant")
md('''
### Blue-70 across age (fig3d, fig3e, fig3de, fig4a, fig4b)''')
code('''
S70 = {c: series("bu70", 2, c, np.random.default_rng(seed("fig4a-entropy-variance-falls"))) for c in (CUT, .7)}
print(S70[CUT].round(2).to_string(index=False))
for c, S in S70.items():
    ds = hvc.days_of("bu70", M["bu70"], 2, c, minn=5); T = [hvc.day_table(M["bu70"], d, 2, c) for d in ds]
    fd, fr = stats.f_oneway(*[t["all"] for t in T]), stats.f_oneway(*[t["rate"] for t in T])
    fm = lambda a, b: "r = %.2f, p = %.3g" % stats.pearsonr(a, b)
    print(f"\\ncut {c:.3f}: {len(S)} days, {S.motifs.sum()} motifs, {sum(len(t['all']) for t in T)} bursts; ANOVA over days: duration F = {fd.statistic:.1f} p = {fd.pvalue:.2g}, rate F = {fr.statistic:.1f} p = {fr.pvalue:.2g}")
    print("  over 93 to 111 days: duration with age", fm(S.age, S.dur), "| rate with age", fm(S.age, S.rate), "| entropy variance with age", fm(S.age, S.ev), "| duration with entropy variance", fm(S.ev, S.dur))
    A = table(cut=c)
    for m in ("dur", "rate", "rate_ioi"):
        a = [A[g][m] for g in ADULT if A[g]]; v = S[m].mean()
        print(f"  plateau, {m}: Blue-70 mean of days {v:.1f}, adult electrodes {min(a):.1f} to {max(a):.1f}, inside: {min(a) <= v <= max(a)}")
print("\\ndays before 80 days of age in the files:", int((days[days.bird == "bu70"].age < 80).sum()))
''', "claim:fig3d-duration-falls-with-age")
code('''
fig, ax = plt.subplots(1, 3, figsize=(13, 3.2)); S = S70[CUT]
for a, m, l in zip(ax, ("dur", "rate", "ev"), ("burst duration (ms)", "burst rate (Hz)", "entropy variance")):
    a.plot(S.age, S[m], "o-", color="black", ms=4); a.set_xlabel("age (days)"); a.set_ylabel(l)
plt.suptitle("Blue-70, the days in the files"); plt.tight_layout(); plt.show()
print("plotted ranges:", {m: (round(S[m].min(), 2), round(S[m].max(), 2)) for m in ("dur", "rate", "ev")})
''')
res("bu70")
md('''
### Activity around vocalizations (fig1-activity-outlasts-vocalization)''')
code('''
rows = []
for b in BIRDS:
    med = np.median([h["refsd"] for h in M[b]])
    for d in sorted({r["md"] for r in recs[b] if r.get("edge")}, key=lambda d: hvc.date_of(b, d)):
        X = [r["edge"] for r in recs[b] if r["md"] == d and r.get("edge") and med / 3 < r["refsd"] < med * 3 and "female" not in r["folder"]]
        pre, post = [x for x in X if x["pre_silent"]], [x for x in X if x["post_silent"]]
        if min(len(pre), len(post)) < 5: continue
        q = int(.1 * hvc.FE)
        for e in BIRDS[b]["el"]:
            A = np.nanmean([x["env"][e, "d"][0] for x in pre], 0); B = np.nanmean([x["env"][e, "d"][1] for x in post], 0)
            a, z = A[:-q], B[q:]
            song = np.nanmean(np.r_[A[-q:], B[:q]])
            row = dict(bird=b, group=BIRDS[b]["group"], age=hvc.age(b, d), electrode=e, n_pre=len(pre), n_post=len(post), pad_over_song=np.nanmean(np.r_[a[:len(a) // 2], z[len(z) // 2:]]) / song)
            for nm, base in (("a", np.nanmean(np.r_[a, z])), ("b", np.nanmean([x["env"][e, "d"][3] for x in X]))):
                f = lambda v: (np.flatnonzero(v <= base)[0] if (v <= base).any() else len(v)) * 1000 / hvc.FE
                row[f"lead_{nm}"], row[f"lag_{nm}"] = f(a[::-1]), f(z)
            rows.append(row)
F1 = pd.DataFrame(rows)
print("Lead and lag in ms (500 is the end of the padding, so a lower bound). Baseline (a) is the mean of the silent padding, (b) the quietest 100 ms of each recording.")
print("pad_over_song is the envelope 250 to 500 ms away from the song over that in its first and last 100 ms.")
print(F1.round(2).to_string(index=False))
print("\\npad_over_song, median by bird:", F1.groupby("bird", sort=False).pad_over_song.median().round(2).to_dict())
''', "claim:fig1-activity-outlasts-vocalization")
res("fig1")
md('''
### Activity in silence near vocalizations (near-vocalization-rms)''')
code('''
def rms(k, band, ref):
    rng = np.random.default_rng(seed("near-vocalization-rms", k)); G = {"juvenile": [], "adult": []}; el = {}
    for b, e in ADULT + JUV:
        med = np.median([h["refsd"] for h in M[b]]); by = defaultdict(list)
        for r in recs[b]:
            v = (r.get("raw") or {}).get((e, ref))
            if v and v[0] >= .4 and med / 3 < r["refsd"] < med * 3 and "female" not in r["folder"]: by[r["md"]].append(v[band])
        ds = [d for d in sorted(by, key=lambda d: hvc.date_of(b, d)) if len(by[d]) >= 5][:3]
        el[b, e] = [float(np.mean(rng.choice(by[d], min(20, len(by[d])), replace=False))) for d in ds]; G[BIRDS[b]["group"]] += el[b, e]
    return G, el
for ref in "dw":
    for band, l in ((1, "as acquired"), (2, "300 to 6,000 Hz")):
        o = []
        for k in range(5):
            G, el = rms(k, band, ref); t = stats.ttest_ind(G["juvenile"], G["adult"]); o.append((np.mean(G["juvenile"]), np.mean(G["adult"]), t.pvalue))
        print(f"{'wire minus reference' if ref == 'd' else 'wire'}, {l}: juvenile {o[0][0]:.0f}, adult {o[0][1]:.0f} raw counts, ratio {o[0][0] / o[0][1]:.2f} (paper 1.71), p = {o[0][2]:.3g} (seeds {min(x[2] for x in o):.3g} to {max(x[2] for x in o):.3g}), n = {len(G['juvenile'])} and {len(G['adult'])} days")
G, el = rms(0, 1, "d"); print("by electrode:", {g: [round(x) for x in v] for g, v in el.items()})
''', "claim:near-vocalization-rms")
res("rms")
code('''
print(f"notebook run time so far: {(time.time() - t0) / 60:.1f} min")
''')
md(RES.get("summary","## Summary"))
nb=nbf.v4.new_notebook(); nb.metadata={'kernelspec':{'display_name':'Python 3','language':'python','name':'python3'}}
for i,(k,s,t) in enumerate(C):
    c=nbf.v4.new_markdown_cell(s) if k=="md" else nbf.v4.new_code_cell(s.replace("#LOAD\n",""))
    c["id"]="c%02d"%i
    if t: c.metadata["tags"]=[t]
    nb.cells.append(c)
nbf.write(nb,sys.argv[1]+"/reproduce_crandall_2007.ipynb")
dev=["import matplotlib; matplotlib.use('Agg')","if __name__=='__main__':"]
body=[]
for k,s,t in C:
    if k!="code": continue
    if s.startswith("#LOAD"): s='''import pickle
recs={b:pickle.load(open(os.environ["TMPDIR"]+"/F_%s.pkl"%b,"rb")) for b in BIRDS}
M={b:hvc.motifs(b,recs[b]) for b in BIRDS}'''
    body.append("print('=======',%r,round(time.time()-t0) if 't0' in dir() else '')\n"%(t or "")+s if body else s)
dev.append("\n".join("    "+l for l in "\n".join(body).split("\n")))
open(sys.argv[1]+"/../../../dev_nb.py","w").write("\n".join(dev)) if 0 else open(__import__("os").environ["TMPDIR"]+"/dev_nb.py","w").write("\n".join(dev))
PYEOF
E=entries/crandall-2007; cd $TMPDIR; uv pip install -q --python v/bin/python pandas; v/bin/python build.py $E && time PYTHONPATH=$E v/bin/python dev_nb.py > dev.out 2>dev.err; tail -5 dev.err; wc dev.out; head -c 24000 dev.out | tail -c +5500
```

```
real	0m28.679s
user	0m6.104s
sys	0m1.148s
Traceback (most recent call last):
  File "/tmp/claude-1001/dev_nb.py", line 101, in <module>
    envelope=round(np.median([h["ne"][e, "w", "long"].mean() for h in H]), 1), bird_envelope=round(np.median([h["ne"][e, "w", "long"].mean() for h in M[b]]))))
                              ~~~~~~~^^^^^^^^^^^^^^^^
KeyError: (2, 'w', 'long')
  157  1662 14017 dev.out
bu70 juvenile 2006-04-20   96           28    296           0     14.3     320  604  469  325
  bu70 juvenile 2006-04-21   97           29    300           0     15.6     358  659  506  398
  bu70 juvenile 2006-04-22   98           30    320           0     17.0     327  727  580  432
  bu70 juvenile 2006-04-23   99           31    340           0     16.8     320  728  564  439
  bu70 juvenile 2006-04-24  100           32    251           0     11.8     368  502  381  293
  bu70 juvenile 2006-04-25  101           33    237           0     11.3     317  478  376  302
  bu70 juvenile 2006-04-26  102           34    205           0      9.8     321  403  294  214
  bu70 juvenile 2006-04-27  103           35    117           0      5.6     335  234  179  144
  bu70 juvenile 2006-04-28  104           36    314           0     14.4     331  678  475  329
  bu70 juvenile 2006-04-29  105           37    260           0     12.1     322  569  435  264
  bu70 juvenile 2006-04-30  106           38    240           0     10.7     324  488  371  250
[... 79 more lines not kept]
```

**Agent**

Clock check passes: in every bird the neural envelope peaks in the 50 ms before song onset. I'll fix the KeyError and make the dev script carry on past failing cells so one run surfaces everything.

**Agent calls Bash**

```bash
E=$PWD/entries/crandall-2007; cd $TMPDIR; python - <<'X'
s=open('build.py').read()
s=s.replace('''rows = []
for b in BIRDS:
    med = np.median([h["refsd"] for h in M[b]])
    lvl =''','''rows = []
M0 = {b: [h for h in M[b] if h["c"] == 0] for b in BIRDS}
for b in BIRDS:
    med = np.median([h["refsd"] for h in M0[b]])
    lvl =''')
a=s.index("lvl = {e: np.median"); z=s.index('"finding-bad-sessions"'); s=s[:a]+s[a:z].replace("M[b]","M0[b]")+s[z:]
a=s.index('dev=["import'); s=s[:a]+'''dev=["import matplotlib; matplotlib.use('Agg')","import os,time,traceback","def cell(src,tag):","    print('=======',tag,round(time.time()-T0),flush=True)","    try: exec(compile(src,tag or 'cell','exec'),globals())","    except Exception: traceback.print_exc()","if __name__=='__main__':","    T0=time.time()"]
for k,s,t in C:
    if k!="code": continue
    if s.startswith("#LOAD"): s="""import pickle
recs={b:pickle.load(open(os.environ["TMPDIR"]+"/F_%s.pkl"%b,"rb")) for b in BIRDS}
M={b:hvc.motifs(b,recs[b]) for b in BIRDS}"""
    dev.append("    cell(%r,%r)"%(s,t or ""))
open(__import__("os").environ["TMPDIR"]+"/dev_nb.py","w").write("\\n".join(dev))
'''
open('build.py','w').write(s)
X
v/bin/python build.py $E && time PYTHONPATH=$E v/bin/python dev_nb.py > dev.out 2>dev.err; grep -v Warning dev.err | tail -30; grep ===== dev.out; sed -n '/finding-bad/,/=.*fig2d/p' dev.out
```

**Agent calls Bash**

```bash
sed -n '/=.*fig2d/,$p' $TMPDIR/dev.out; date -u
```

```
real	3m49.631s
user	11m49.251s
sys	0m2.382s
=======  0
=======  7
======= sanity 9
======= sanity 9
======= finding-zip-offsets 9
======= finding-orange222-gap 13
======= finding-bad-sessions 27
======= finding-session-labels 28
======= finding-missing-days 28
======= finding-silence-and-scale 28
=======  29
======= claim:fig2c-burst-duration 29
=======  35
======= claim:fig2d-burst-rate 35
======= claim:burst-threshold-robust 35
======= claim:canonical-motif-longer-in-adults 39
======= claim:supfig3-second-juvenile 39
[... 93 more lines not kept]
```

```
======= claim:fig2d-burst-rate 35
                         variant                   measure    juv  adult     p   n
                         primary   bursts / motif duration 20.989 24.380 0.078 6/6
                         primary O5 (b) 1 / onset interval 21.377 25.238 0.025 6/6
                         primary     O6 (b) no edge bursts 19.157 23.787 0.025 6/6
        days (b): all adult days   bursts / motif duration 20.989 22.997 0.200 6/6
        days (b): all adult days O5 (b) 1 / onset interval 21.377 24.297 0.078 6/6
        days (b): all adult days     O6 (b) no edge bursts 19.157 22.997 0.078 6/6
                         cut 0.8   bursts / motif duration 23.506 24.507 0.631 6/6
                         cut 0.7   bursts / motif duration 23.010 24.615 0.262 6/6
                         cut 0.6   bursts / motif duration 21.010 22.966 0.025 6/6
               cut 0.8, days (b)   bursts / motif duration 23.506 23.775 1.000 6/6
               cut 0.7, days (b)   bursts / motif duration 23.010 23.225 0.749 6/6
               cut 0.6, days (b)   bursts / motif duration 21.010 22.483 0.337 6/6
                   O3 order 5880   bursts / motif duration 21.788 25.492 0.037 6/6
                O3 (b) order 256   bursts / motif duration 73.817 78.533 0.522 6/6
                     O4 (b) wire   bursts / motif duration 19.357 26.270 0.037 6/6
                 O1 second motif   bursts / motif duration 24.899 24.760 0.873 6/6
        O1 second motif, cut 0.7   bursts / motif duration 23.039 24.916 0.078 6/6
            days with 10+ motifs   bursts / motif duration 21.545 25.280 0.055 6/4
[... 287 more lines not kept]
```

**Agent calls Bash**

```bash
E=$PWD/entries/crandall-2007; cd $TMPDIR; cat > lv.py <<'X'
import sys; sys.path.insert(0,sys.argv[1])
import hvc,numpy as np,pickle
R=pickle.load(open("F_bu70.pkl","rb"))
L=sorted((x['name'][3:9],x['folder'][11:18],float(np.mean([h['ne'][2,'w','long'].mean() for h in x['hits'] if h['c']==0])),x['refsd']) for x in R if x['md']=='0423' and any(h['c']==0 for h in x['hits']))
for i in range(0,len(L),14): print(L[i][0],L[i][1],round(L[i][2]),round(L[i][3]))
X
cat > simx.py <<'X'
import sys; sys.path.insert(0,sys.argv[1])
import hvc,numpy as np,pickle,itertools
rng=np.random.default_rng(0); F={}
for b in ("blk161","bu15","bu46","bu57","w293","r87"):
    H=[h for x in pickle.load(open("F_%s.pkl"%b,"rb")) for h in x['hits'] if 'feat' in h and h['r']>=.8]
    F[b]=[H[i]['feat'].astype(float) for i in rng.choice(len(H),min(8,len(H)),replace=False)]
m,s=hvc.scale_features(sum(F.values(),[]))
names=['ent','fm','mf','am','good']; print(m,s)
for sub in ([0,1,2,3,4],[0,1,2],[0,1,2,4],[0,2],[0,1,2,3]):
  for clip in (None,4):
    for w in (25,):
        n=lambda f:(lambda z:np.clip(z,-clip,clip) if clip else z)(((f-m)/s)[::2][:,sub])
        same,diff=[],[]
        for b in F:
            for i,j in ((0,1),(2,3),(4,5)): same.append(hvc.best_match(n(F[b][i]),n(F[b][j]),w))
            for c in F:
                if c!=b: diff.append(hvc.best_match(n(F[b][0]),n(F[c][0]),w))
        t=np.percentile(np.concatenate(diff),5); print([names[k] for k in sub],clip,"same-bird % below 5%% null: %.0f"%(100*np.mean(np.concatenate(same)<t)))
X
v/bin/python lv.py $E & v/bin/python simx.py $E & wait
```

```
075529 wtrigA2 834 316
075737 wtrigA2 753 325
083333 wtrigA2 741 324
091454 wtrigA2 827 290
091924 wtrigA2 762 332
095314 wtrigA2 750 365
102522 wtrigA2 833 321
110013 wtrigA2 714 308
110509 wtrigA2 845 322
113300 wtrigA2 801 346
120923 wtrigA2 856 327
124018 wtrigA2 816 412
124838 wtrigA2 886 325
134216 wtrigA2 812 329
140639 wtrigA2 1473 316
144048 wtrigA2 1722 297
144419 wtrigA2 1325 370
150503 wtrigB2 1651 372
162125 wtrigB2 1583 327
162650 wtrigB2 1521 343
[... 13 more lines not kept]
```

**Agent**

Confirmed: at about 14:00 on 23 April the Blue-70 electrode's level steps from about 810 to 1,500 counts and stays higher on later days. Fixing the format typo in the similarity check.

**Agent calls Bash**

```bash
E=$PWD/entries/crandall-2007; cd $TMPDIR; sed -i 's/same-bird % below 5%% null/same-bird pct below 5pct null/' simx.py; v/bin/python simx.py $E; date -u
```

```
[-1.99212188e+00  4.14001331e+01  3.00655859e+03 -3.75074940e-03
  3.53954010e+01] [7.57381440e-01 1.37908230e+01 7.54237305e+02 7.01070182e-02
 5.40309906e+00]
['ent', 'fm', 'mf', 'am', 'good'] None same-bird pct below 5pct null: 20
['ent', 'fm', 'mf', 'am', 'good'] 4 same-bird pct below 5pct null: 21
['ent', 'fm', 'mf'] None same-bird pct below 5pct null: 26
['ent', 'fm', 'mf'] 4 same-bird pct below 5pct null: 26
['ent', 'fm', 'mf', 'good'] None same-bird pct below 5pct null: 27
['ent', 'fm', 'mf', 'good'] 4 same-bird pct below 5pct null: 27
['ent', 'mf'] None same-bird pct below 5pct null: 26
['ent', 'mf'] 4 same-bird pct below 5pct null: 26
['ent', 'fm', 'mf', 'am'] None same-bird pct below 5pct null: 14
['ent', 'fm', 'mf', 'am'] 4 same-bird pct below 5pct null: 14
Tue Dec 22 21:14:34 UTC 2026
Shell cwd was reset to
```

**Agent**

Silent gaps probably match each other trivially and dominate the null. Sound Analysis Pro scores only sound, so I'll add a power column to exclude silence and retest on a few fetched motifs.

**Agent calls Bash**

```bash
E=$PWD/entries/crandall-2007; cd $E; python - <<'X'
s=open('hvc.py').read()
s=s.replace('return np.c_[ent, fm, mf, am, good].astype(np.float32)','return np.c_[ent, fm, mf, am, good, 10 * np.log10(P.sum(1))].astype(np.float32)')
s=s.replace('modulation, goodness."""','modulation, goodness,\n    and power in dB (used only to leave out silence)."""')
open('hvc.py','w').write(s)
X
cd $TMPDIR; cat > simy.py <<'X'
import sys; sys.path.insert(0,sys.argv[1])
import hvc,numpy as np,pickle
from concurrent.futures import ThreadPoolExecutor as P
rng=np.random.default_rng(0); B=("blk161","bu15","bu46","bu57","w293","r87","bu81","bu70")
def g(b):
    L=[(x['name'],h['i']) for x in pickle.load(open("F_%s.pkl"%b,"rb")) for h in x['hits'] if 'feat' in h and h['r']>=.8]
    n=int(len(hvc.MOTIFS[b]) and (hvc.MOTIFS[b][0][2]-hvc.MOTIFS[b][0][1])*hvc.FE); I={m[0].split('/')[-1][:-4]:(z,m) for z in hvc.BIRDS[b]["zips"] for m in hvc.members(z)}
    out=[]
    for k in np.random.default_rng(1).choice(len(L),min(8,len(L)),replace=False):
        nm,i=L[k]; z,m=I[nm]; d=hvc.fetch(hvc.BUCKET+z+".zip",[m])[0][1]; out.append(hvc.features(d['sng'][i*hvc.DOWN:(i+n)*hvc.DOWN]).astype(float))
    return out
F=dict(zip(B,map(g,B))); pickle.dump(F,open("simF.pkl","wb"))
snd=lambda f:f[:,5]>f[:,5].max()-30
m,s=hvc.scale_features([f[snd(f)] for v in F.values() for f in v])
def cov(f,w=25): v=snd(f)[::2].astype(float); c=np.r_[0,np.cumsum(v)]; return (c[w:]-c[:-w])/w>.8
names=['ent','fm','mf','am','good']
for sub in ([0,1,2,3,4],[0,1,2],[0,1,2,4],[0,2]):
    n=lambda f:((f-m)/s)[::2][:,sub]; same,diff,by=[],[],{}
    for b in F:
        for i,j in ((0,1),(2,3),(4,5),(6,7)): 
            if j<len(F[b]): x=hvc.best_match(n(F[b][i]),n(F[b][j]))[cov(F[b][i])]; same.append(x); by.setdefault(b,[]).append(x)
        for c in F:
            if c!=b: diff.append(hvc.best_match(n(F[b][0]),n(F[c][0]))[cov(F[b][0])])
    t=np.percentile(np.concatenate(diff),5); print([names[k] for k in sub],"same %.0f"%(100*np.mean(np.concatenate(same)<t)),{b:round(100*np.mean(np.concatenate(v)<t)) for b,v in by.items()})
X
v/bin/python simy.py $E
```

```
['ent', 'fm', 'mf', 'am', 'good'] same 19 {'blk161': 28, 'bu15': 34, 'bu46': 3, 'bu57': 13, 'w293': 18, 'r87': 23, 'bu81': 19, 'bu70': 12}
['ent', 'fm', 'mf'] same 31 {'blk161': 50, 'bu15': 40, 'bu46': 26, 'bu57': 13, 'w293': 31, 'r87': 42, 'bu81': 17, 'bu70': 22}
['ent', 'fm', 'mf', 'good'] same 33 {'blk161': 48, 'bu15': 34, 'bu46': 30, 'bu57': 26, 'w293': 46, 'r87': 29, 'bu81': 19, 'bu70': 28}
['ent', 'mf'] same 20 {'blk161': 36, 'bu15': 18, 'bu46': 22, 'bu57': 13, 'w293': 17, 'r87': 26, 'bu81': 11, 'bu70': 13}
Shell cwd was reset to
```

**Agent calls Bash**

```bash
E=$PWD/entries/crandall-2007; cd $E; python - <<'X'
import os
s=open('hvc.py').read()
a=s.index("def best_match("); b=s.index("def pmap(")
s=s[:a]+'''def prepare(f, scale):
    """Features every 2 ms: entropy, FM, mean frequency and goodness, scaled; and whether the frame is sound
    (within 30 dB of the motif's loudest frame). Amplitude modulation is left out: with it, motifs of
    one bird were told from those of other birds less well."""
    f = f.astype(float)
    z = ((f[:, :5] - scale[0][:5]) / scale[1][:5])[::2][:, [0, 1, 2, 4]]
    return z, (f[:, 5] > f[:, 5].max() - 30)[::2]


def best_match(A, B, w=25):
    """For each 50 ms stretch of A that is at least 80% sound, its smallest mean squared feature
    distance to any stretch of B. w = 25 frames of 2 ms is 50 ms, the interval of Sound Analysis Pro."""
    (A, sa), (B, _) = A, B
    D = ((A[:, None] - B[None])**2).mean(2)
    n, m = len(A) - w + 1, len(B) - w + 1
    S = np.zeros((n, m))
    for k in range(w):
        S += D[k:k + n, k:k + m]
    c = np.r_[0, np.cumsum(sa.astype(float))]
    return (S.min(1) / w)[(c[w:] - c[:-w]) / w >= .8]


def _sim(a):
    """Mean percentage of the reference motifs matched, for one day's motifs. A pair of the same motif is skipped."""
    ref, tests, thr = a
    v = [np.mean(best_match(A, B) < thr) for A in ref for B in tests if not np.array_equal(A[0], B[0])]
    return 100 * float(np.nanmean(v))


'''+s[b:]
open('hvc.py','w').write(s)
p=os.environ["TMPDIR"]+'/build.py'; s=open(p).read()
s=s.replace('''percentage is the share of the mature motif whose best match is closer than 95% of the best matches between
motifs of different birds.''','''percentage is the share of the sound in the mature motif whose best match is closer than 95% of the best matches
between motifs of different birds.''').replace("five features per ms (Wiener entropy, FM, mean\nfrequency, AM, goodness of pitch)","four features (Wiener entropy, FM, mean\nfrequency, goodness of pitch)")
a=s.index('FE_ = {b: hvc.scale'); b=s.index('rng = np.random.default_rng(seed("supfig4-similarity-correlation") + 1)')
s=s[:a]+'''sample = [h["feat"].astype(float) for b in BIRDS for h in [h for h in M[b] if "feat" in h][::max(1, len(M[b]) // 100)]]
scale = hvc.scale_features([f[f[:, 5] > f[:, 5].max() - 30] for f in sample])
norm = lambda h: hvc.prepare(h["feat"], scale)
'''+s[b:]
s=s.replace('''def sup4_jobs(k):
''','''same = []
for b in BIRDS:
    A = [h for h in M[b] if "feat" in h and h["r"] >= CUT]
    for _ in range(6):
        i, j = rng.choice(len(A), 2, replace=False); same.append(hvc.best_match(norm(A[i]), norm(A[j])))
print(f"share of stretches under the threshold: {100 * np.mean(np.concatenate(same) < THR):.0f}% between motifs of one bird, 5% between birds (by construction)")
def sup4_jobs(k, cut):
''').replace('e = BIRDS[b]["el"][0]; ds = hvc.days_of(b, M[b], e, CUT, minn=5)','e = BIRDS[b]["el"][0]; ds = hvc.days_of(b, M[b], e, cut, minn=5)').replace('h["c"] == 0 and h["r"] >= CUT and h["ok"][e]])]\n        ref','h["c"] == 0 and h["r"] >= cut and h["ok"][e]])]\n        ref')
s=s.replace('jobs.append((ref, [pick(d)], THR)); keys.append((k, b, d))','jobs.append((ref, pick(d), THR)); keys.append((k, round(cut, 3), b, d))')
a=s.index("J = [sup4_jobs(k) for"); b=s.index("res(\"sup4\")")
s=s[:a]+'''J = [sup4_jobs(k, CUT) for k in range(5)] + [sup4_jobs(0, .7)]
sim = dict(zip(sum((k for _, k in J), []), hvc.pmap(hvc._sim, sum((j for j, _ in J), []))))
rows = []
for cut in (CUT, .7):
    for b, e in JUV:
        if b == "bu15": continue
        T = {d: 1e3 * np.nanmean(hvc.day_table(M[b], d, e, cut)["dur"]) for d in hvc.days_of(b, M[b], e, cut, minn=5)}
        for last in (True, False):
            for k in range(5 if cut == CUT else 1):
                ds = [d for d in T if (k, round(cut, 3), b, d) in sim]; ds = ds if last else ds[:-1]
                v = [sim[k, round(cut, 3), b, d] for d in ds]; r, p = stats.pearsonr(v, [T[d] for d in ds]); ra = stats.pearsonr([hvc.age(b, d) for d in ds], v)[0]
                rows.append(dict(cut=round(cut, 3), bird=b, electrode=e, mature_day="in" if last else "out", seed=k, days=len(ds), sim_min=min(v), sim_max=max(v), r_sim_age=ra, r=r, p=p, passes=bool(r < 0 and p < .05)))
S4 = pd.DataFrame(rows); print(S4[S4.seed == 0].round(3).to_string(index=False))
print("\\\\nr over the five seeds:"); print(S4[S4.cut == round(CUT, 3)].groupby(["bird", "electrode", "mature_day"], sort=False).agg(r_min=("r", "min"), r_max=("r", "max"), p_min=("p", "min"), p_max=("p", "max"), passes=("passes", "sum")).round(3).to_string())
print("\\\\nDaily similarity (%), seed 0:"); print({b: {hvc.age(b, d): round(v) for (k, c, bb, d), v in sim.items() if k == 0 and c == round(CUT, 3) and bb == b} for b in ("bu70", "bu81", "bu57", "bu46")})
\'\'\', "claim:supfig4-similarity-correlation")
'''+s[b:]
s=s.replace('''code(\'\'\'
# Sessions whose folder names carry''','''code(\'\'\'
# Blue-70, 23 April (99 days): the electrode's level steps up in the early afternoon.
by = defaultdict(list)
for h in M["bu70"]:
    if h["md"] == "0423" and h["c"] == 0: by[h["name"][3:5]].append((h["ne"][2, "w", "long"].mean(), h["refsd"]))
for k in sorted(by): print(f"{k} h: {len(by[k]):3d} motifs, wire envelope {np.median([x[0] for x in by[k]]):6.0f}, reference SD {np.median([x[1] for x in by[k]]):4.0f} (raw counts, medians)")
\'\'\', "finding-level-step")
code(\'\'\'
# Sessions whose folder names carry''')
s=s.replace('''a = [A[g][m] for g in ADULT if A[g]]; v = S[m].mean()''','''a = [A[g][m] for g in ADULT if A[g]]; v = S[m].mean(); w = S[S.age != 99][m].mean()''').replace('Blue-70 mean of days {v:.1f},','Blue-70 mean of days {v:.1f} ({w:.1f} without day 99),')
s=s.replace('''M={b:hvc.motifs(b,recs[b]) for b in BIRDS}"""''','''for b in BIRDS:
    for x in recs[b]:
        for h in x.get("hits",[]):
            if "feat" in h and h["feat"].shape[1]==5: h["feat"]=np.c_[h["feat"],np.zeros(len(h["feat"]))]
M={b:hvc.motifs(b,recs[b]) for b in BIRDS}"""''')
open(p,'w').write(s)
X
cat > entry.yaml <<'X'
schema_version: 1
name: crandall-2007
type: reproduction
title: HVC bursting and song development in zebra finches (Crandall et al. 2007)
description: Tests the population-recording findings of Crandall, Aoki and Nick (2007) on CRCNS am-2,
  which holds song and HVC recordings of five juvenile and four adult zebra finches. Song motifs are
  found by correlating song envelopes with one motif per bird, and the duration and rate of HVC bursts
  in them are compared between juveniles and adults and across days. The first 21 days of the bird
  followed through development, and all single-unit recordings, are not in the data set.
license: Apache-2.0
notebooks:
- path: reproduce_crandall_2007.ipynb
  title: Reproducing Crandall, Aoki and Nick (2007) from CRCNS am-2
  runtime_minutes: 30
helpers:
- hvc.py
related:
- id: crcns:am-2/unversioned
  relation: uses_data
- id: doi:10.1152/jn.00907.2006
  relation: reproduces
X
cd $TMPDIR; v/bin/python build.py $E
# trimmed dev check: only the changed cells
python - <<'X'
import os
s=open(os.environ["TMPDIR"]+'/dev_nb.py').read().split("\n    cell(")
keep=[s[0]]+[c for c in s[1:] if any(k in c for k in ("index = hvc.index()","import pickle","BASE = dict","CUT = float","def series","finding-level-step","claim:supfig4","claim:fig3d"))]
t="\n    cell(".join(keep).replace("range(5)] + [sup4","range(1)] + [sup4").replace("rng.choice(len(H), min(25","rng.choice(len(H), min(8")
open(os.environ["TMPDIR"]+'/dev_s.py','w').write(t)
X
(PYTHONPATH=$E v/bin/python dev_s.py > devs.out 2>devs.err) & (cd $E/../..; python tools/entry.py lock entries/crandall-2007 2>&1 | tail -3; python tools/entry.py check entries/crandall-2007 2>&1 | tail -15) ; wait; grep -v Warn devs.err | tail -8; sed -n '/level-step/,/=.*fig2c/p;/supfig4/,$p' devs.out; date -u
```

```
wrote crandall-2007/requirements.lock.txt (Python 3.13, with hashes)
0 error(s)
Traceback (most recent call last):
  File "/tmp/claude-1001/dev_s.py", line 5, in cell
    try: exec(compile(src,tag or 'cell','exec'),globals())
         ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "claim:fig3d-duration-falls-with-age", line 13, in <module>
    cell('BASE = dict(cut=CUT, days="a", ref="d", order="long", thr="mean", minn=1, c=0)\ndef table(birds=None, **k):\n    k = {**BASE, **k}; cut, dd = k.pop("cut"), k.pop("days")\n    V = {}\n    for b, e in ADULT + JUV:\n        if birds and b not in birds: continue\n        V[b, e] = hvc.electrode(b, M[b], e, cut, "all" if dd == "b" and (b, e) in ADULT else "young", **k)\n    return V\ndef compare(V, m):\n    j = [V[g][m] for g in JUV if V.get(g)]; a = [V[g][m] for g in ADULT if V.get(g)]\n    return dict(juv=np.median(j), adult=np.median(a), p=stats.ranksums(j, a).pvalue, n=f"{len(j)}/{len(a)}")\ndef show(V):\n    print(pd.DataFrame([dict(group=BIRDS[b]["group"], bird=b, electrode=e, day=v["days"][0], age=hvc.age(b, v["days"][0]), motifs=v["n"],\n          dur_ms=v["dur"], dur_no_edge=v["dur_in"], dur_all_bursts=v["all"], rate_hz=v["rate"], rate_ioi=v["rate_ioi"]) for (b, e), v in V.items() if v]).round(2).to_string(index=False))\nV0 = table(); show(V0)\nVARIANTS = [("primary", {}), ("days (b): all adult days", dict(days="b")), ("cut 0.8", dict(cut=.8)), ("cut 0.7", dict(cut=.7)), ("cut 0.6", dict(cut=.6)),\n            ("cut 0.8, days (b)", dict(cut=.8, days="b")), ("cut 0.7, days (b)", dict(cut=.7, days="b")), ("cut 0.6, days (b)", dict(cut=.6, days="b")),\n            ("O3 order 5880", dict(order="longer")), ("O3 (b) order 256", dict(order="lab")), ("O4 (b) wire", dict(ref="w")),\n            ("O1 second motif", dict(c=1)), ("O1 second motif, cut 0.7", dict(c=1, cut=.7)), ("days with 10+ motifs", dict(minn=10)),\n            ("without bu15 and bu70 (93+ days)", dict(birds=[b for b in BIRDS if b not in ("bu15", "bu
[... 57 more lines not kept]
```

**Agent**

The "days" error only comes from skipping a cell in this trimmed run. The similarity cell stopped early, though, so I'm checking that.

**Agent calls Bash**

```bash
grep -n "Error" $TMPDIR/devs.err | cut -c1-300; grep -n -B12 "Error" $TMPDIR/devs.err | grep -v cell\( | cut -c1-200 | tail -30
```

```
7:    raise ValueError('`x` and `y` must have length at least 2.')
8:ValueError: `x` and `y` must have length at least 2.
16:NameError: name 'days' is not defined
1-Traceback (most recent call last):
2-  File "/tmp/claude-1001/dev_s.py", line 5, in cell
3-    try: exec(compile(src,tag or 'cell','exec'),globals())
4-         ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
5-  File "claim:supfig4-similarity-correlation", line 36, in <module>
6-  File "/tmp/claude-1001/v/lib/python3.13/site-packages/scipy/stats/_stats_py.py", line 4696, in pearsonr
7:    raise ValueError('`x` and `y` must have length at least 2.')
8:ValueError: `x` and `y` must have length at least 2.
9-Traceback (most recent call last):
10-  File "/tmp/claude-1001/dev_s.py", line 5, in cell
11-    try: exec(compile(src,tag or 'cell','exec'),globals())
12-         ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
13-  File "claim:fig3d-duration-falls-with-age", line 13, in <module>
15-                                                         ^^^^
16:NameError: name 'days' is not defined
```

**Agent**

That's also an artifact of trimming to one seed, and the full version is consistent. Now the one full run from a clean environment, about 25 to 30 minutes for 50 GB.

**Agent calls Bash**

```bash
python - <<'X'
import json
n=json.load(open('entries/crandall-2007/reproduce_crandall_2007.ipynb'))
c=[c for c in n['cells'] if 'claim:supfig4-similarity-correlation' in c['metadata'].get('tags',[])][0]
print(''.join(c['source'])[-1500:])
import ast
for c in n['cells']:
    if c['cell_type']=='code': ast.parse(''.join(c['source']))
X
date -u; time python tools/entry.py run entries/crandall-2007 2>&1 | tail -25; date -u
```

```
d))
    return jobs, keys
J = [sup4_jobs(k, CUT) for k in range(5)] + [sup4_jobs(0, .7)]
sim = dict(zip(sum((k for _, k in J), []), hvc.pmap(hvc._sim, sum((j for j, _ in J), []))))
rows = []
for cut in (CUT, .7):
    for b, e in JUV:
        if b == "bu15": continue
        T = {d: 1e3 * np.nanmean(hvc.day_table(M[b], d, e, cut)["dur"]) for d in hvc.days_of(b, M[b], e, cut, minn=5)}
        for last in (True, False):
            for k in range(5 if cut == CUT else 1):
                ds = [d for d in T if (k, round(cut, 3), b, d) in sim]; ds = ds if last else ds[:-1]
                v = [sim[k, round(cut, 3), b, d] for d in ds]; r, p = stats.pearsonr(v, [T[d] for d in ds]); ra = stats.pearsonr([hvc.age(b, d) for d in ds], v)[0]
                rows.append(dict(cut=round(cut, 3), bird=b, electrode=e, mature_day="in" if last else "out", seed=k, days=len(ds), sim_min=min(v), sim_max=max(v), r_sim_age=ra, r=r, p=p, passes=bool(r < 0 and p < .05)))
S4 = pd.DataFrame(rows); print(S4[S4.seed == 0].round(3).to_string(index=False))
print("\nr over the five seeds:"); print(S4[S4.cut == round(CUT, 3)].groupby(["bird", "electrode", "mature_day"], sort=False).agg(r_min=("r", "min"), r_max=("r", "max"), p_min=("p", "min"), p_max=("p", "max"), passes=("passes", "sum")).round(3).to_string())
print("\nDaily similarity (%), seed 0:"); print({b: {hvc.age(b, d): round(v) for (k, c, bb, d), v in sim.items() if k == 0 and c == round(CUT, 3) and bb == b} for b in ("bu70", "bu81", "bu57", "bu46")})
Tue Dec 22 21:16:38 UTC 2026
Installed kernelspec registry-crandall-2007 in executed/crandall-2007/.venv/share/jupyter/kernels/registry-crandall-2007
pass  reproduce_crandall_2007.ipynb  (1247 s)
[... 5 more lines not kept]
```

**Agent**

The full run passed in 21 minutes. Reading its outputs before writing any conclusions.

**Agent calls Bash**

```bash
cat > $TMPDIR/out.py <<'X'
import json,sys
n=json.load(open('executed/crandall-2007/reproduce_crandall_2007.ipynb'))
want=sys.argv[1:]
for c in n['cells']:
    if c['cell_type']!='code': continue
    t=(c['metadata'].get('tags') or ['-'])[0]
    if want and not any(w in t for w in want): continue
    print("=====",t)
    for o in c['outputs']:
        if 'text' in o: print(''.join(o['text']))
        elif o.get('output_type')=='error': print(o['evalue'])
X
python $TMPDIR/out.py sanity - finding | grep -v "^   *\(blk161\|o222\|w293\|bu15\|bu46\|bu57\|bu70\|r87\) .* 20[0-9][0-9]-"
```

```
<persisted-output>
Output too large (39.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/9a7bf7a9-6dfb-4729-959e-ca68fa30123b/tool-results/byi32v007.txt

Preview (first 2KB):
===== -
data set crcns:am-2/unversioned, https://crcnsarchive.s3-us-west-2.amazonaws.com/am-2/

9e856ea6280a9745f04b8e18c843ef9b  Blue15.zip
3ecdd2390870f1d7ee50d8d7718bfd93  Blue70_1.zip
3265dc4b081fbe15b2baba77557c3095  Blue70_2.zip
45f66c73fc31ec3f2b78ebcfbb4b90a1  Blue70_3.zip
3ebf7af7412dd2707a68f90876372f09  Orange222.zip
6b293d8c23c29b3769e52d2a893e8e2a  ToolBox.zip
139a7c63e11980454a2459d1bd586a17  White293.zip
ac980ec816ca775f6371ca1bef083beb  blk161.zip
22729fe1317341c7657d0341a2504165  bu46.zip
76a1c2ee49a65fe1bef1b39072eaf8fd  bu57.zip
d0bc08c744931741d50b57f63d72fd01  bu81.zip
c712e5d15f8de201fb740025aa057e1b  docs/Crandall-NickDescription.txt
5110a083efc57308f848cea82fb65701  docs/crcns-am2-data-description.pdf
[... 26 more lines not kept]
```

**Agent calls Bash**

```bash
python $TMPDIR/out.py claim:fig2 claim:burst claim:canon claim:supfig3
```

```
===== claim:fig2c-burst-duration
   group   bird  electrode  day  age  motifs  dur_ms  dur_no_edge  dur_all_bursts  rate_hz  rate_ioi
   adult blk161          2 0307  200     116   22.38        20.93           22.24    22.29     23.95
   adult   o222          1 0417  255     625   18.63        18.81           18.43    26.74     27.21
   adult   o222          2 0417  255     625   19.08        19.38           18.87    25.78     26.03
   adult    r87          1 0119  145       2   19.86        19.86           19.88    24.00     25.55
   adult    r87          2 0119  145       2   23.75        23.75           22.54    22.00     23.05
   adult   w293          2 0913  194      57   17.80        18.04           17.67    24.76     24.93
juvenile   bu15          2 1230   95     881   20.95        20.74           20.55    23.64     24.14
juvenile   bu46          2 0108   65      27   23.38        24.16           22.87    22.80     22.56
juvenile   bu57          2 0128   59      16   30.05        28.54           27.09    15.36     15.70
juvenile   bu70          2 0417   93     260   20.00        19.97           19.95    24.36     24.48
juvenile   bu81          1 0307   81       3   28.86        26.34           28.41    17.67     17.40
juvenile   bu81          2 0307   81       3   23.67        23.47           23.46    21.20     21.09


Medians over electrodes and Wilcoxon rank-sum p (juvenile/adult electrodes). The first measure is shown under every reading:
                         variant               measure    juv  adult     p   n
                         primary          duration, ms 23.525 19.467 0.055 6/6
                         primary O6 (b) no edge bursts 23.814 19.619 0.037 6/6
[... 176 more lines not kept]
```

**Agent calls Bash**

```bash
python $TMPDIR/out.py claim:supfig4 claim:impl claim:fig3 claim:fig1 claim:near
```

```
===== claim:supfig4-similarity-correlation
threshold from 288 pairs of motifs of different birds: 0.667
share of stretches under the threshold: 25% between motifs of one bird, 5% between birds (by construction)

  cut bird  electrode mature_day  seed  days  sim_min  sim_max  r_sim_age      r     p  passes
0.853 bu46          2         in     0     6    9.802   12.269      0.203 -0.336 0.514   False
0.853 bu46          2        out     0     5    9.802   12.061     -0.293  0.080 0.898   False
0.853 bu57          2         in     0    10    7.922   15.984      0.770  0.200 0.580   False
0.853 bu57          2        out     0     9    7.922   15.984      0.808  0.165 0.671   False
0.853 bu70          2         in     0    19    8.109   18.231      0.836 -0.123 0.616   False
0.853 bu70          2        out     0    18    8.109   18.231      0.806 -0.085 0.737   False
0.853 bu81          1         in     0    11   15.106   22.664      0.663 -0.292 0.383   False
0.853 bu81          1        out     0    10   15.106   22.664      0.561 -0.130 0.721   False
0.853 bu81          2         in     0    11   15.106   22.664      0.663 -0.388 0.238   False
0.853 bu81          2        out     0    10   15.106   22.664      0.561 -0.259 0.470   False
0.700 bu46          2         in     0     6    7.225   13.929     -0.263  0.178 0.736   False
0.700 bu46          2        out     0     5    7.225   13.929     -0.570  0.384 0.524   False
0.700 bu57          2         in     0    10    7.240   14.200      0.923  0.204 0.572   False
0.700 bu57          2        out     0     9    7.240   14.200      0.951  0.091 0.816   False
0.700 bu70          2         in     0    19    6.147   13.809      0.834 -0.115 0.640   False
[... 152 more lines not kept]
```

**Agent calls Bash**

```bash
python $TMPDIR/out.py sanity finding | sed -n '/^Per bird/,$p' | grep -v '^$' | cut -c1-230; grep -c "^- id:" claims/crandall-2007.yaml; tail -45 attempts/fouke-2025-01.yaml | head -5; python - <<'X'
import json
s=json.load(open('schemas/attempt.schema.json')); print(json.dumps(s.get('required'))); print(json.dumps(s['properties'].get('findings'))[:2500]); print(json.dumps(s['properties'].get('provenance'))[:900]); print(json.dumps(s['properties'].get('outcomes'))[:2500]); print(json.dumps(s.get('$defs',{}))[:2500])
X
ls questions | head -3; ls attempts | tail -2; date -u
```

```
Per bird:
                 days  first_age  last_age  files  unreadable  minutes
group    bird                                                         
adult    blk161     7        195       202    465           0     19.6
         o222       4        255       258   1674          16     92.9
         r87        3        141       145     58           0      2.9
         w293       7        194       201   1803           0     85.4
juvenile bu15       2         82        95    584           0     31.1
         bu46       7         64        70   1074           0     63.1
         bu57      12         58        69   1452           0     81.3
         bu70      19         93       111  26510           5   1300.5
         bu81      24         67        92  12092           0    618.0
Recording length: 1.01 to 14.26 s, median 2.80 s
===== sanity
recordings with an identical copy: 0 []
file names used twice within a bird: 0
Neural envelope (wire minus reference) around the first sound, as a ratio to its mean 500 to 300 ms before it:
  blk161 e2 n= 306 -122ms:1.04 -98ms:1.06 -73ms:1.12 -49ms:1.27 -24ms:1.32 +0ms:1.24 +24ms:1.13 +49ms:1.07 +73ms:1.11
  o222 e1 n=1218 -122ms:1.01 -98ms:1.04 -73ms:1.09 -49ms:1.33 -24ms:1.49 +0ms:1.37 +24ms:1.26 +49ms:1.19 +73ms:1.22
  o222 e2 n=1218 -122ms:1.02 -98ms:1.06 -73ms:1.12 -49ms:1.42 -24ms:1.62 +0ms:1.54 +24ms:1.39 +49ms:1.28 +73ms:1.29
[... 98 more lines not kept]
```

**Agent calls Bash**

```bash
E=$PWD/entries/crandall-2007; cd $TMPDIR; cat > bad.py <<'X'
import sys; sys.path.insert(0,sys.argv[1])
import hvc,fsspec,struct,zlib
from concurrent.futures import ThreadPoolExecutor as P
def z(n):
    mem=hvc.members(n); u=hvc.BUCKET+n+".zip"; r=[]
    # smallest members, those next to chunk edges, and a look at every header size consistency (gap to next offset)
    small=sorted(mem,key=lambda m:m[2])[:12]
    odd=[(a,b[1]-a[1]-a[2]) for a,b in zip(mem,mem[1:]) if not 30<b[1]-a[1]-a[2]<3000]
    for m in small+[a for a,_ in odd[:20]]:
        d=hvc.fetch(u,[m])[0][1]; r.append((n,hvc.when(m[0])[1][:20],hvc.when(m[0])[2],m[2],None if d is None else {k:len(v) for k,v in d.items()}))
    return r,[(o[0][0][-40:],o[1]) for o in odd[:8]],len(odd)
for r,o,k in P(3).map(z,("Blue70_1","Blue70_2","Blue70_3")):
    print(k,o)
    for x in r: 
        if x[4] is None or x[4].get('sng',0)<6000 or len(x[4])<5: print("  BAD",x)
    print("  smallest",[x[3] for x in r[:12]])
X
v/bin/python bad.py $E
```

```
0 []
  smallest [391518, 393909, 399791, 412861, 413203, 424230, 426307, 441485, 443126, 447343, 452750, 455207]
0 []
  smallest [350999, 353395, 363076, 378435, 379487, 379989, 381871, 383017, 384186, 384212, 384559, 386107]
0 []
  smallest [358562, 360961, 361433, 363106, 363988, 375075, 377757, 380125, 381052, 385263, 386839, 389531]
Shell cwd was reset to
```

**Agent**

The structure is intact, so it's either corrupted content or an incomplete network read. A CRC-only pass over the three Blue-70 zips, with no analysis, will settle it.

**Agent calls Bash**

```bash
E=$PWD/entries/crandall-2007; cd $TMPDIR; cat > crc.py <<'X'
import sys; sys.path.insert(0,sys.argv[1])
import hvc,time,zlib,struct,urllib.request
from concurrent.futures import ThreadPoolExecutor
n=sys.argv[2]; mem=hvc.members(n); u=hvc.BUCKET+n+".zip"
def ck(c):
    a,b=c[0][1],c[-1][1]+c[-1][2]+430
    buf=urllib.request.urlopen(urllib.request.Request(u,headers={"Range":f"bytes={a}-{b-1}"})).read(); bad=[]
    for name,off,cs,me,crc in c:
        p=off-a
        x,y=struct.unpack("<HH",buf[p+26:p+30]); raw=buf[p+30+x+y:p+30+x+y+cs]
        try: ok=zlib.crc32(zlib.decompress(raw,-15) if me==8 else raw)==crc; why="crc"
        except Exception as e: ok=False; why=repr(e)
        if not ok: bad.append((name,cs,why,len(raw)))
    return bad
t=time.time()
with ThreadPoolExecutor(8) as p: r=sum(p.map(ck,hvc.chunks(mem)),[])
print(n,len(mem),"bad",r,"%.0fs"%(time.time()-t))
X
for n in Blue70_1 Blue70_2 Blue70_3; do v/bin/python crc.py $E $n & done; wait; date -u
```

```
Blue70_1 7028 bad [] 54s
Blue70_2 9104 bad [] 79s
Blue70_3 10378 bad [] 81s
Tue Dec 22 21:39:47 UTC 2026
Shell cwd was reset to
```

**Agent**

Every zip member is intact, so the failure is either in the MAT content or in my reader. Checking the variables in each file the same way:

**Agent calls Bash**

```bash
E=$PWD/entries/crandall-2007; cd $TMPDIR; cat > mat.py <<'X'
import sys; sys.path.insert(0,sys.argv[1])
import hvc,time,io,scipy.io as sio
from concurrent.futures import ThreadPoolExecutor
n=sys.argv[2]; mem=hvc.members(n); u=hvc.BUCKET+n+".zip"
def ck(c):
    bad=[]
    for name,d in hvc.fetch(u,c):
        if d is None or len(d)<5 or len(d['sng'])<6000 or len({len(v) for v in d.values()})>1: bad.append((name,None if d is None else {k:len(v) for k,v in d.items()}))
    return bad
t=time.time()
with ThreadPoolExecutor(8) as p: r=sum(p.map(ck,hvc.chunks(mem)),[])
print(n,"bad",len(r)," %.0fs"%(time.time()-t))
for name,d in r:
    m=next(x for x in mem if x[0]==name); print(name,d,m[2]); 
X
for n in Blue70_1 Blue70_2 Blue70_3; do v/bin/python mat.py $E $n & done; wait; date -u
```

```
Blue70_1 bad 0  75s
Blue70_2 bad 3  90s
Blue70_2/sngbu700420wtrigB28-Apr231120/sng165457_0420v6.mat None 779155
Blue70_2/sngbu700425wtrigA29-Apr212418/sng110320_0425v3.mat None 562923
Blue70_2/sngbu700428wtrigC11-May050926/sng144512_0428v4.mat None 689797
Blue70_3 bad 2  97s
Blue70_3/sngbu700418wtrigB28-Apr135412/sng144636_0418v3.mat None 656358
Blue70_3/sngbu700423wtrigA29-Apr114110/sng092704_0423v2.mat None 1352436
Tue Dec 22 21:41:35 UTC 2026
Shell cwd was reset to
```

**Agent**

It's reproducible: the same 5 files, each with a valid CRC but a MAT body that won't parse. I'll get the actual errors.

**Agent calls Bash**

```bash
E=$PWD/entries/crandall-2007; cd $TMPDIR; cat > b5.py <<'X'
import sys; sys.path.insert(0,sys.argv[1])
import hvc,io,struct,zlib,fsspec,scipy.io as sio
fs=fsspec.filesystem("http")
for z,names in (("Blue70_2",("sng165457_0420v6","sng110320_0425v3","sng144512_0428v4")),("Blue70_3",("sng144636_0418v3","sng092704_0423v2"))):
    for m in hvc.members(z):
        if m[0].split('/')[-1][:-4] in names:
            b=fs.cat_file(hvc.BUCKET+z+".zip",start=m[1],end=m[1]+m[2]+430); x,y=struct.unpack("<HH",b[26:30]); raw=b[30+x+y:30+x+y+m[2]]; raw=zlib.decompress(raw,-15) if m[3]==8 else raw
            print(m[0].split('/')[-1],len(raw),raw[:20])
            try: sio.loadmat(io.BytesIO(raw))
            except Exception as e: print("   ",repr(e)[:150])
            p=128
            while p<len(raw):
                t,n=struct.unpack("<II",raw[p:p+8]); 
                try: d=zlib.decompress(raw[p+8:p+8+n]); s="ok %d"%len(d)
                except Exception as e: s=repr(e)
                print("    element type",t,"bytes",n,s); p+=8+n
                if t!=15: break
X
v/bin/python b5.py $E
```

```
sng165457_0420v6.mat 778924 b'MATLAB 5.0 MAT-file,'
    ValueError('Did not read any bytes')
    element type 15 bytes 0 error('Error -5 while decompressing data: incomplete or truncated stream')
    element type 2553060472 bytes 1465218053 error('Error -3 while decompressing data: incorrect header check')
sng110320_0425v3.mat 562762 b'MATLAB 5.0 MAT-file,'
    ValueError('Did not read any bytes')
    element type 15 bytes 0 error('Error -5 while decompressing data: incomplete or truncated stream')
    element type 2553060472 bytes 1460959237 error('Error -3 while decompressing data: incorrect header check')
sng144512_0428v4.mat 689595 b'MATLAB 5.0 MAT-file,'
    ValueError('Did not read any bytes')
    element type 15 bytes 0 error('Error -5 while decompressing data: incomplete or truncated stream')
    element type 2553060472 bytes 3612701701 error('Error -3 while decompressing data: incorrect header check')
sng144636_0418v3.mat 656175 b'MATLAB 5.0 MAT-file,'
    ValueError('Did not read any bytes')
    element type 15 bytes 0 error('Error -5 while decompressing data: incomplete or truncated stream')
    element type 2569837688 bytes 1163170823 error('Error -3 while decompressing data: incorrect header check')
sng092704_0423v2.mat 1352034 b'MATLAB 5.0 MAT-file,'
    ValueError('Did not read any bytes')
    element type 15 bytes 0 error('Error -5 while decompressing data: incomplete or truncated stream')
    element type 2554633336 bytes 3608441861 error('Error -3 while decompressing data: incorrect header check')
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/patch.py <<'X'
import os
p=os.environ["TMPDIR"]+'/build.py'; s=open(p).read()
if "finding-broken-mat" not in s:
    s=s.replace('''print("unreadable recordings in the full pass:", {b: sum(not r["ok"] for r in recs[b]) for b in BIRDS})
''','')
    s=s.replace('''code(\'\'\'
# Sessions whose reference or electrode is dead''','''code(\'\'\'
# Recordings that could not be read in the full pass. In Blue-70 the zip member is intact and the MAT file is not.
print("unreadable:", {b: sum(not r["ok"] for r in recs[b]) for b in BIRDS})
for r in recs["bu70"]:
    if not r["ok"]:
        z, m = next((z, m) for z, m in index["bu70"] if m[0].endswith(r["folder"] + "/" + r["name"] + ".mat"))
        b = fsspec.filesystem("http").cat_file(hvc.BUCKET + z + ".zip", start=m[1], end=m[1] + m[2] + 430)
        k = 30 + int.from_bytes(b[26:28], "little") + int.from_bytes(b[28:30], "little"); raw = b[k:k + m[2]]
        raw = zlib.decompress(raw, -15) if m[3] == 8 else raw
        print(z, r["folder"], r["name"], "CRC matches the zip:", zlib.crc32(raw) == m[4], "| first element: type", int.from_bytes(raw[128:132], "little"), "length", int.from_bytes(raw[132:136], "little"), "bytes, in a file of", len(raw))
\'\'\', "finding-broken-mat")
code(\'\'\'
# What the ToolBox holds, and the laboratory functions it calls but does not hold.
import re
tb = zipfile.ZipFile(fsspec.open(hvc.BUCKET + "ToolBox.zip").open())
src = {n.split("/")[-1]: tb.read(n).decode("latin1") for n in tb.namelist() if n.endswith(".m") and "__MACOSX" not in n}
print("Matlab files:", list(src))
for w in ("loaddatvi", "binthreshi", "silfromtvoc"): print(f"  {w}: called in {[n for n, t in src.items() if w + '(' in t]}, included: {w + '.m' in src}")
print("  mentions of cross-correlation or bursts:", {n: re.findall("xcorr|burst", t) for n, t in src.items()})
print("  filter orders in findvocs2.m:", re.findall("(?:q|bp)order=[0-9]+", src["findvocs2.m"]))
\'\'\', "finding-toolbox")
code(\'\'\'
# Sessions whose reference or electrode is dead''')
open(p,'w').write(s)
X
python $TMPDIR/patch.py
cat > $TMPDIR/res.txt <<'X'
{
"header": """# Reproducing Crandall, Aoki & Nick (2007) from CRCNS am-2

**Paper.** Crandall SR, Aoki N, Nick TA (2007). Developmental modulation of the temporal relationship between
brain and behavior. *J Neurophysiol* 97:806-816.
[doi:10.1152/jn.00907.2006](https://doi.org/10.1152/jn.00907.2006). The claims file was written from the version of
record. The online supplement was not available.

**Data set.** CRCNS:am-2 (crcns:am-2/unversioned), read from the public bucket. CRCNS data sets have no versions, so
there is only this one to use; the published MD5 sums are printed by the first cell. It holds recordings of single
songs, with 0.5 s before and after, from HVC of five juvenile and four adult zebra finches.

**What it does not hold.** Blue-70, the bird followed through development, starts at 93 days of age (72 in the
paper). There are no single-unit recordings, no 2 s silences between songs, and no voltage scale.

| Claim | Status |
|---|---|
| fig2c-burst-duration, fig2d-burst-rate, burst-threshold-robust | tested |
| canonical-motif-longer-in-adults | tested |
| supfig3-second-juvenile | tested |
| fig1-activity-outlasts-vocalization, near-vocalization-rms | blocked: data missing, partial results shown |
| implant-day6-comparison, implant-day7-comparison | blocked: data missing, adult side shown |
| fig3d, fig3e, fig3de, fig4a, fig4b (Blue-70 across age) | blocked: data missing, 93 to 111 days shown |
| supfig4-similarity-correlation | blocked: data missing, partial results shown |
| table1 (three claims), prepostmotor (two), fig6j (two), fig6k: single units | blocked: data missing |

Methods taken from the paper, and the assumptions, are listed with their passages in `hvc.py`.""",
"sanity": """The ages follow from the recording dates and the hatching dates of the data description. The year is not in the
file names; it is the one that puts each recording after its surgery. Blue-46 at 65 days and Red-87 at 141 days
agree with the paper. In every bird the averaged neural envelope is highest between 50 ms before the first sound and
25 ms after it, as expected of a premotor nucleus, so song and neural channels are consistent with one clock. No
recording is deposited twice.""",
"fig2c": """**Result: partially reproduced, on assumptions.** Juvenile bursts are longer: the median over electrodes is
23.5 ms against 19.5 ms in adults, with p = 0.055 (six electrodes each). The direction is the same in every variant.
p is below 0.05 in some (wire alone 0.016, low-pass order 5880 0.025, no edge bursts 0.037, mean over bursts 0.025)
and not in others (all adult days 0.078, cut 0.8 0.055, cuts 0.7 and 0.6 0.200, order 256 0.200, second motif 0.749), so the
outcome rests on the primary reading. Several juvenile electrodes are older than the paper's 62 to 72 days: Blue-15
at 95, Blue-70 at 93 and Blue-81 at 81. Without Blue-15 and Blue-70 the medians are 26.3 and 19.5 ms, p = 0.033.""",
"fig2d": """**Result: partially reproduced, on assumptions.** The adult median is higher, 24.4 against 22.0 Hz, with
p = 0.078. With the inverse of the onset interval it is 25.2 against 21.8 Hz, p = 0.025. The adult median is higher in
all variants but one with the first definition (second motif, 24.8 against 25.1 Hz, p = 0.873) and one with the second
(cut 0.7 with all adult days, 23.94 against 23.95 Hz, p = 0.631), and p is below 0.05 in only some. The electrodes'
rates, 15.4 to 26.7 Hz, are on the scale of the rates in the paper's text and not of its Figure 2D (11.8 to 18.9 Hz).""",
"thr": """**Result: not reproduced, on assumptions.** In the primary reading none of the four tests has p below 0.05: with
the median, duration 0.078 and rate 0.055; with the mean plus one SD, 0.873 and 0.423. All four differences have
the paper's direction. With the median and the wire alone both tests pass (0.037 and 0.025), and with the mean plus
one SD duration never does (0.262 to 1.000). The tests with the mean itself are also above 0.05 here (0.055 and
0.078), so this says that the differences are weak in these data, more than that the threshold matters.""",
"motif": """**Result: partially reproduced, on assumptions.** With the motifs picked here the adult median is longer
(0.75 against 0.66 s), but the shortest adult motif (White-293, 0.65 s) is shorter than the longest juvenile one
(Blue-57, 0.72 s). The second picks give the same outcome (medians 0.73 and 0.50 s). The answer depends on where the
observer cuts: the longest pick of each adult is above the shortest of each juvenile (0.75 against 0.68 s).""",
"sup3": """**Result: not reproduced, on assumptions.** No juvenile passes at any cut or under any of the five seeds. At the
count-calibrated cut the correlations are 0.53 and 0.31 for the two electrodes of Blue-81 (11 days, p = 0.098 and
0.347), -0.48 for Blue-57 (10 days, p = 0.158) and -0.49 for Blue-46 (6 days, p = 0.323). Electrode 1 of Blue-81 does
correlate at cuts of 0.8 and 0.7 (r = 0.63 and 0.73), but there entropy variance rises with age, so the positive sign
does not go with bursts that shorten with age. In Blue-57 at 0.7 the correlation is negative (r = -0.71, p = 0.021)
while entropy variance falls. Four bird and electrode series were tried at each cut.""",
"sup4": """**Result: blocked, data missing.** The claim rests on the Blue-70 series, whose first 21 days are not in the
files, and the paper does not say which bird it used. In what is there, similarity to the most mature day rises with
age in Blue-70 (r = 0.84) and Blue-81 (r = 0.66), and its correlation with burst duration is negative but not
significant under the claim's seed: -0.12 (p = 0.616) in Blue-70 from 93 to 111 days, -0.29 (p = 0.383) and -0.39
(p = 0.238) at the two electrodes of Blue-81. One seed of five gives p below 0.05 at each Blue-81 electrode. The
measure is a weak stand-in for Sound Analysis Pro: 25% of the sound matches between motifs of one bird, against 5%
between birds.""",
"implant": """**Result: blocked, data missing.** Neither juvenile side is in the files: Blue-70 starts 25 days after implant,
and the one Blue-81 file at 7 days has two matches at 0.6 and none at 0.7, against the paper's 41 motifs. The adult
side at 6 days agrees with the paper: 22.4 ms and 22.3 Hz here, 23.1 ms and 22.2 Hz printed, for the 116 motifs that
the cut was set to give. Only the low-pass order of the laboratory's code (256) is far off, at 8.4 ms and 56.2 Hz, so
the paper's envelopes were not made with it. At 7 days two of the three sessions have a faulty channel. The day's
working recordings give 22.2 ms and 17.4 Hz (20.7 and 24.1 printed); session A alone gives 22.1 ms and 22.5 Hz.""",
"bu70": """**Result: blocked, data missing.** The claims compare days before 80 with days after 85 or place a change at 80
to 85 days, and no recording is younger than 93 days. From 93 to 111 days burst duration and rate have no trend with
age (r = -0.11, p = 0.668 and r = 0.17, p = 0.496), and duration does not follow entropy variance (r = 0.19, p = 0.445).
Entropy variance rises (r = 0.59, p = 0.008). The mean from 90 days on lies inside the range of the adult electrodes
for duration (21.5 ms in 17.8 to 23.7) and rate (23.2 Hz in 22.0 to 26.7), which is the plateau part of fig3de. Day 99
has long bursts (43.6 ms) because the electrode's level steps up that afternoon and one daily mean does not fit
both halves; without it the means are 20.3 ms and 24.1 Hz.""",
"fig1": """**Result: blocked, data missing.** The recordings stop 0.5 s before and after each song, and no longer silence is
there to give a baseline. With the quietest 100 ms as baseline, lead and lag reach the end of the padding in Blue-81
at 67 days (both electrodes), and the lead does in Black-161 as well, so the two birds cannot be ordered. With the mean of the
padding itself as baseline, all leads and lags of both birds are below 200 ms, except one lead of Blue-81 at 73 days
(295 ms), because the baseline is made of the activity in question. What can be said fits the paper: 250 to 500 ms
from the song, activity is 1.09 and 0.93 of its level at the song's edges in Blue-81 at 67 days, and 0.68 to 0.72 in
Black-161. The other juveniles (median 0.69 to 0.80) are not set apart from the adults (0.67 to 0.87).""",
"rms": """**Result: blocked, data missing.** The longest silence in any file is 1.53 s, short of the 2 s periods, and
the files give no scale in microvolts. On the silent padding (0.4 s or more, the three youngest days of each
electrode), juveniles are higher in raw counts: 1137 against 856 for wire minus reference, a ratio of 1.33, p = 0.0015
(0.0012 to 0.0025 over five seeds). The ratio is 1.33 to 1.48 over the readings, against 1.71 in the paper. This has the paper's direction, if the gain was the same
in all birds, which the files do not say.""",
"summary": """## Summary

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences
from the paper's method.

| Claim | Outcome |
|---|---|
| fig2c-burst-duration | partially reproduced (assumed) |
| fig2d-burst-rate | partially reproduced (assumed) |
| burst-threshold-robust | not reproduced (assumed) |
| canonical-motif-longer-in-adults | partially reproduced (assumed) |
| supfig3-second-juvenile | not reproduced (assumed) |
| fig1-activity-outlasts-vocalization | blocked: data missing |
| near-vocalization-rms | blocked: data missing |
| implant-day6-comparison, implant-day7-comparison | blocked: data missing |
| fig3d-duration-falls-with-age, fig3e-rate-rises-with-age, fig3de-transition-and-plateau | blocked: data missing |
| fig4a-entropy-variance-falls, fig4b-burst-duration-entropy-variance | blocked: data missing |
| supfig4-similarity-correlation | blocked: data missing |
| table1-pre-and-postmotor-neurons, table1-interneurons-premotor-projection-not, table1-spike-width-same | blocked: data missing |
| prepostmotor-neurons-auditory, prepostmotor-phasic-all-stimuli | blocked: data missing |
| fig6j-tutor-song-strongest, fig6j-conspecific-similarity-trend, fig6k-projection-neuron-inhibited | blocked: data missing |

**How the analysis differs from the paper's.** The canonical motifs are new picks, since the paper does not identify
its own. The correlation cut is set to give the paper's 116 motifs for Black-161 at 6 days after implant and used for
every bird. Recordings with a dead or overloaded channel are left out by a rule made here. Three of the five
juveniles enter the group comparison at 81 to 95 days, not 62 to 72. Entropy variance and song similarity are
reimplemented, not computed in Sound Analysis Pro, and the syllable is followed by its place in the motif, not by
clustering.

**What was found about the data set.**

- Blue-70 has 19 of the paper's 37 days, from 93 days of age. Blue-15 has song only at 95 days, and Blue-81 has no song
  at 7 days after implant. The single-unit recordings are not deposited.
- Orange222.zip lacks 20 MiB in its middle, and 16 recordings with it. Its MD5 is the published one.
- The four zips over 4 GB store wrapped offsets and no zip64 record, so Python's zipfile cannot read most of them.
- Five Blue-70 MAT files are broken inside.
- Five sessions in three birds have a dead or overloaded channel, and Blue-70's electrode level steps up within 23
  April. Nothing in the documentation says so.
- The files have no voltage scale and at most 1.53 s of silence.
- Two Blue-70 sessions are labelled "female", while the paper says no female was present.
- The ToolBox holds the song finder and a plotting function, without the motif and burst analysis.""",
}
X
E=$PWD/entries/crandall-2007; python - <<'X'
import os
s=open(os.environ["TMPDIR"]+'/res.txt').read(); d=eval(s)
import re
print([k for k,v in d.items() if '—' in v or 'rather' in v])
X
$TMPDIR/v/bin/python $TMPDIR/build.py $E $TMPDIR/res.txt && python tools/entry.py check entries/crandall-2007 | tail -4
# quick check of the two new cells
cd $TMPDIR && python - <<'X'
import os
s=open('dev_nb.py').read().split("\n    cell(")
keep=[s[0]]+[c for c in s[1:] if any(k in c for k in ("index = hvc.index()","finding-toolbox"))]
open('dev_t.py','w').write("\n    cell(".join(keep))
X
PYTHONPATH=$E v/bin/python dev_t.py 2>&1 | tail -9
```

```
[]
0 error(s)

45712 recordings listed in 5 s
======= finding-toolbox 7
Matlab files: ['findvocs2.m', 'pltmatvocb.m']
  loaddatvi: called in ['findvocs2.m'], included: False
  binthreshi: called in ['findvocs2.m'], included: False
  silfromtvoc: called in ['findvocs2.m'], included: False
  mentions of cross-correlation or bursts: {'findvocs2.m': [], 'pltmatvocb.m': []}
  filter orders in findvocs2.m: ['qorder=256', 'bporder=256']
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cat > entries/crandall-2007/README.md <<'X'
# Crandall, Aoki & Nick (2007) from CRCNS am-2

Tests the findings of [Crandall et al. (2007)](https://doi.org/10.1152/jn.00907.2006) that can be tested on
[CRCNS:am-2](https://crcns.org/data-sets/motor-cortex/am-2), which holds song and HVC population recordings of five
juvenile and four adult zebra finches.

| Claim | Outcome |
|---|---|
| HVC bursts in motifs are longer in juveniles (Figure 2C) | Partially reproduced |
| Burst rate is higher in adults (Figure 2D) | Partially reproduced |
| Both hold with other burst thresholds | Not reproduced |
| Every adult's canonical motif is longer than every juvenile's | Partially reproduced |
| Burst duration follows entropy variance in a second juvenile | Not reproduced |
| Activity outlasts vocalization in juveniles (Figure 1) | Blocked: data missing |
| Activity near vocalizations is greater in juveniles | Blocked: data missing |
| Comparisons at 6 and 7 days after implant (two claims) | Blocked: data missing |
| Blue-70 across age (Figures 3 and 4, five claims) | Blocked: data missing |
| Burst duration follows song similarity | Blocked: data missing |
| Single units (Table 1, Figures 5 and 6, eight claims) | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

Every tested outcome rests on assumptions, the main one being the choice of each bird's canonical motif, which the
paper does not identify. As a check of the method, Black-161 at 6 days after implant gives 22.4 ms and 22.3 Hz,
where the paper prints 23.1 ms and 22.2 Hz.

Checks made on the data: files, ages and days per bird against the data description and the paper; recordings
deposited twice (none); the timing of neural activity against song onset (consistent with one clock in every bird);
dead or overloaded channels; damaged files; the longest silence.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/crandall-2007-01.yaml`](../../attempts/crandall-2007-01.yaml).

- `reproduce_crandall_2007.ipynb`: the analysis. It streams about 50 GB and takes about 21 minutes.
- `hvc.py`: reading the zips in place (including those with wrapped offsets), the envelopes, motif matching, burst
  measures, entropy variance and song similarity, with the source of each parameter.
X
sed -i 's/runtime_minutes: 30/runtime_minutes: 21/; s/^        (step/&/' entries/crandall-2007/entry.yaml
cat > $TMPDIR/att.py <<'X'
import yaml,textwrap
NB="reproduce_crandall_2007.ipynb"
A_motif="Assumption (O1). The canonical motifs are picks made here by eye on sonograms of each bird's oldest day with song, as the paper does not identify its own (Methods, Chronic population analysis, \"a canonical motif was identified by a skilled observer from the oldest day available\"). The rule was the repeated syllable sequence without introductory notes. Blue-46, Black-161 and Blue-70 follow the sonograms of Figures 2A, 2B and 3A. A second pick per bird is a variant."
A_cut="Assumption (O2). Matches count from a correlation of 0.853, the cut that gives the 116 motifs the paper prints for Black-161 at 6 days after implant, used for every bird. Fixed cuts of 0.6, 0.7 and 0.8 are variants."
A_read="Assumption (O3, O4). The low-pass has order 2940, which falls off near 50 Hz as the text says, and the signal is the wire minus the reference (the data description says wires were referenced to each other). Order 5880, order 256 (findvocs2.m in the ToolBox) and the wire alone are variants. The band-pass order, 256, is that of findvocs2.m."
A_valid="Assumption. Recordings whose reference or electrode level is more than a factor of 3 from the bird's median are left out, as the paper gives no rule for faulty channels. Two sessions labelled \"female\" are left out, since \"All recordings were made in the absence of a female\" (Methods, Subjects)."
D_age="Three of five juveniles enter at 81 to 95 days (Blue-15 95, Blue-70 93, Blue-81 81), not the 62 to 72 days of Figure 2, because the earlier days are not in the files or have no match at the cut."
Q="Question for the paper's authors. Which motif was canonical for each bird, what correlation counted as a sharp peak, was the reference subtracted, and which recordings were left out for faulty channels?"
o=[]
def T(c,out,notes,dev,**k):
    d=dict(claim=c,outcome=out,notebook=NB,output="claim:"+c,notes=notes); 
    d.update(k); d["deviations"]=dev; o.append(d)
def B(c,notes,out=None,dev=None):
    d=dict(claim=c,outcome="blocked",blocked_by="data_missing",notes=notes)
    if out: d["notebook"]=NB; d["output"]=out
    if dev: d["deviations"]=dev
    o.append(d)
B("fig1-activity-outlasts-vocalization","The recordings stop 0.5 s before and after each song, so neither baseline of the criterion can be measured. With the quietest 100 ms of each recording as baseline, lead and lag reach the end of the padding in Blue-81 at 67 days, and the lead does in Black-161 as well (498 to 500 ms), so the lower bounds cannot be ordered. With the mean of the silent padding, all are below 200 ms in both birds except one lead of Blue-81 at 73 days (295 ms). The envelope 250 to 500 ms from the song is 1.09 and 0.93 of its level at the song's edges in Blue-81 at 67 days (two electrodes) and 0.68 to 0.72 in Black-161, which fits the paper. The other juveniles (medians 0.69 to 0.80) are not set apart from the adults (0.67 to 0.87).","claim:fig1-activity-outlasts-vocalization")
B("near-vocalization-rms","The 2 s silent periods are not in the files (longest silence 1.53 s), and the files give no scale in microvolts (also metadata_insufficient), so neither mean can be compared with the paper. A variant on the silent padding (0.4 s or more, three youngest days of each electrode, 20 periods a day) gives 1137 raw counts in juveniles and 856 in adults, ratio 1.33 (paper 1.71), p = 0.0015 (0.0012 to 0.0025 over five seeds), and ratios of 1.35 to 1.48 for the other band and reference readings. The direction is the paper's if the gain was the same in all birds.","claim:near-vocalization-rms")
T("fig2c-burst-duration","partially_reproduced","Median over electrodes 23.5 ms in juveniles and 19.5 ms in adults, Wilcoxon rank-sum p = 0.055, 6 and 6 electrodes. Juveniles are higher under every reading. p is 0.078 with all adult days, 0.055, 0.200 and 0.200 at cuts of 0.8, 0.7 and 0.6, 0.025 with low-pass order 5880, 0.200 with order 256, 0.016 with the wire alone, 0.037 without bursts at the edges, 0.025 with the mean over bursts, and 0.749 with the second motif. The readings give reproduced or partially reproduced, and the outcome is that of the primary reading, fixed before the full data were read. Without Blue-15 and Blue-70 the medians are 26.3 and 19.5 ms, p = 0.033. "+Q,[A_motif,A_cut,A_read,"Assumption (O6, O7). Bursts at the motif's edges are kept and a recording's value is the mean of motif means (Figure 2 legend, \"motif by motif\"). The other readings are shown.",A_valid,D_age,"The youngest day with a motif is used for every bird (reading a). Red-87 then has 2 motifs and each Blue-81 electrode 3. Days with 10 or more motifs are a variant (p = 0.033, without Red-87)."],assumed=True)
T("fig2d-burst-rate","partially_reproduced","Median over electrodes 24.4 Hz in adults and 22.0 Hz in juveniles, Wilcoxon rank-sum p = 0.078, for bursts divided by motif duration. For the inverse of the onset interval 25.2 and 21.8 Hz, p = 0.025. p ranges from 0.025 to 0.873 over the readings, and the adult median is not higher with the second motif (24.8 against 25.1 Hz) nor, for the onset interval, at a cut of 0.7 with all adult days. The electrodes' rates (15.4 to 26.7 Hz) are on the scale of the paper's text, not of Figure 2D. "+Q+" How was burst rate computed for Figure 2D?",[A_motif,A_cut,A_read,"Assumption (O5). Rate is the number of bursts divided by the motif's duration, the plain meaning of a rate in Hz. The inverse of the mean onset interval is shown.",A_valid,D_age],assumed=True)
T("burst-threshold-robust","not_reproduced","None of the four tests has p < 0.05 in the primary reading. With the median, duration p = 0.078 and rate p = 0.055; with the mean plus one SD, 0.873 and 0.423. All four differences have the paper's direction. With the wire alone both median tests pass (0.037 and 0.025) and one of the other two does (rate, 0.037), which would be partially reproduced. The tests with the mean itself are also above 0.05 (0.055 and 0.078), so the result reflects weak group differences here more than an effect of the threshold. The Blue-70 variant of the criterion was not run, as its days before 93 are missing. "+Q,[A_motif,A_cut,A_read,A_valid,D_age,"The readings of O6 and O7 are as in fig2c-burst-duration."],assumed=True)
B("implant-day6-comparison","Blue-70 has no recording before 25 days after implant, so the juvenile side is missing. The adult side, Black-161 at 6 days, gives 22.4 ms and 22.3 Hz for 116 motifs (paper 23.1 ms and 22.2 Hz); the number of motifs was set by the cut. With low-pass order 256 it gives 8.4 ms and 56.2 Hz.","claim:implant-day6-comparison")
B("implant-day7-comparison","Blue-81 has one file at 7 days after implant, with two matches at a correlation of 0.6 and none at 0.7 (paper 41 motifs). Counting the surgery day as day 1 points to 23 February, with two matches. The adult side, Black-161 at 7 days, gives 22.2 ms and 17.4 Hz for the 48 motifs with working channels and 22.1 ms and 22.5 Hz for session A alone, whose reference is overloaded (paper 20.7 ms and 24.1 Hz).","claim:implant-day6-comparison")
T("canonical-motif-longer-in-adults","partially_reproduced","Adult motifs last 0.86, 0.75, 0.75 and 0.65 s (median 0.75) and juvenile motifs 0.59, 0.63, 0.72, 0.68 and 0.66 s (median 0.66). The shortest adult motif, White-293, is shorter than the longest juvenile one, Blue-57. The second picks give medians of 0.73 and 0.50 s and the same outcome. The longest pick of each adult is above the shortest of each juvenile (0.75 against 0.68 s), so other picks could give the claim. "+Q,[A_motif,"The picks were made before durations were tabulated, but their start and end times were visible when they were made."],assumed=True)
for c,t in (("fig3d-duration-falls-with-age","From 93 to 111 days burst duration has no trend with age (r = -0.11, p = 0.668). The ANOVA over the 19 days has F = 1270.5, driven by day 99, when the electrode's level stepped up."),("fig3e-rate-rises-with-age","From 93 to 111 days burst rate has no trend with age (r = 0.17, p = 0.496)."),("fig3de-transition-and-plateau","The transition at 80 to 85 days cannot be tested. The plateau part holds for both measures. The mean of the daily means from 90 days on is 21.5 ms (adult electrodes 17.8 to 23.7) and 23.2 Hz (22.0 to 26.7), or 20.3 ms and 24.1 Hz without day 99."),("fig4a-entropy-variance-falls","From 93 to 111 days the entropy variance of the longest syllable rises (r = 0.59, p = 0.008), between 1.73 and 2.12."),("fig4b-burst-duration-entropy-variance","From 93 to 111 days burst duration and entropy variance do not correlate (r = 0.19, p = 0.445).")):
    B(c,"The files hold 19 of the 37 days of Blue-70, all from 93 days of age, so the days before 80 that the claim needs are missing. "+t,"claim:fig3d-duration-falls-with-age")
T("supfig3-second-juvenile","not_reproduced","No juvenile passes at any cut or under any of the five seeds. At the cut of 0.853, r = 0.525 (p = 0.098) and 0.314 (p = 0.347) at the two electrodes of Blue-81 over 11 days, -0.483 (p = 0.158) in Blue-57 over 10 days and -0.491 (p = 0.323) in Blue-46 over 6 days. Over the five seeds r is 0.321 to 0.525, 0.216 to 0.338, -0.576 to -0.458 and -0.491. Electrode 1 of Blue-81 has p < 0.05 at cuts of 0.8 (r = 0.630) and 0.7 (r = 0.733), but entropy variance rises with age there, so the sign does not agree with bursts that shorten. Four series in three juveniles were tried; Blue-15 has one day with song. "+Q+" Which bird and syllable does Supplementary Fig. 3 show?",[A_motif,A_cut,A_read,A_valid,"Entropy variance is a reimplementation of the Sound Analysis Pro feature (Wiener entropy in 9.27 ms windows every 1 ms, two tapers, 0.4 to 8.6 kHz). In Blue-70 it is 1.73 to 2.12, near the 2.0 to 2.4 of Figure 4A at those ages.","The longest syllable is followed by its place in the matched motif, not by clustering (Methods, Behavioral analysis).","Days with fewer than 5 motifs are left out, and days with fewer than 50 use all of them."],assumed=True)
B("supfig4-similarity-correlation","The claim depends on fig3d-duration-falls-with-age, blocked for the missing days of Blue-70, and the paper does not say which bird it used. In the files, a substitute for the Sound Analysis Pro similarity correlates with burst duration at -0.12 (p = 0.616) in Blue-70 from 93 to 111 days, and at -0.29 (p = 0.383) and -0.39 (p = 0.238) at the two electrodes of Blue-81 over 11 days. One seed of five gives p < 0.05 at each Blue-81 electrode. The substitute separates birds weakly (25% of sound matched within a bird, 5% between birds). The question for the authors is which bird Supplementary Fig. 4 shows.","claim:supfig4-similarity-correlation",["Song similarity is a substitute with four features compared over 50 ms, not Sound Analysis Pro."])
for c in "table1-pre-and-postmotor-neurons table1-interneurons-premotor-projection-not table1-spike-width-same prepostmotor-neurons-auditory prepostmotor-phasic-all-stimuli fig6j-tutor-song-strongest fig6j-conspecific-similarity-trend fig6k-projection-neuron-inhibited".split():
    B(c,"The triode recordings of six juveniles, with playback, are not in the data set, which holds the population recordings only (its description says no auditory stimuli were presented). The paper names no other archive.")
F=[]
def f(kind,st,**k): F.append(dict(kind=kind,**k,statement=st))
def dat(kind,sev,tag,st,**k): f(kind,st,severity=sev,**({"notebook":NB,"output":tag} if tag else {}),**k)
dat("data_missing","major","finding-missing-days","Blue-70, the bird the paper follows from 72 to 111 days on 37 days, has recordings on 19 days, from 93 days of age. Blue-15 has song on one day only, at 95 days, and Blue-81 has no song at 7 days after implant, where the paper has 41 motifs. The description says that only days without song are left out.")
dat("data_missing","major","finding-missing-days","The triode single-unit recordings of the paper (16 units in six juveniles, with sound playback) are not in the data set. The cell lists every bird the files hold.")
dat("format_error","major","finding-orange222-gap","Orange222.zip lacks 20 MiB (20,971,520 bytes) in its middle. Sixteen recordings of 17 April are lost, and those after the gap sit 20 MiB before the offsets in the zip's directory. The file has the MD5 that CRCNS publishes, so the loss came before the checksum.")
dat("other","major","finding-bad-sessions","Five sessions have a dead or overloaded channel, with nothing in the files or the description to say so. They are Black-161 on 8 March (session A, reference SD 6786 counts against 385 for the bird; session B, most recordings with an SD of 12 counts), Orange-222 on 20 April session A (5166 against 432), and Blue-81 on 28 February session A (3663 against 703) and 11 March session A (22 against 703).",about="data")
dat("other","major","finding-level-step","The level of the Blue-70 electrode steps up within 23 April (99 days), from about 900 to 1600 raw counts between 13 and 14 h, with the reference unchanged. A threshold taken from the day's mean fits neither half, and the day's mean burst duration comes out at 43.6 ms against 19 to 22.5 ms on the other days.",about="data")
dat("metadata_insufficient","major","finding-silence-and-scale","The recordings are integers with no gain or scale to volts in the files or the description, so amplitudes such as the paper's RMS in microvolts cannot be computed, and it is not said whether the gain was the same in all birds.")
dat("data_missing","major","finding-silence-and-scale","The files hold songs with 0.5 s of padding. The longest silence in any is 1.53 s, so the 2 s silent periods near vocalizations that the paper measures are missing, as is a baseline for activity before and after song.")
dat("format_error","minor","finding-zip-offsets","The four zips over 4 GB (Blue70_1, Blue70_2, Blue70_3, bu81) store member offsets that wrapped at 4 GiB, with no zip64 record. Python's zipfile fails on most of their members. The offsets can be restored from the order of the members.")
dat("format_error","minor","finding-broken-mat","Five Blue-70 MAT files cannot be opened. Their zip members are intact, and the first element of each has a length of zero, so the files were broken before they were zipped.")
dat("metadata_insufficient","minor","finding-session-labels","Session folders carry labels that are not explained. Two Blue-70 sessions of 27 April are labelled \"female\", while the paper says all recordings were made in the absence of a female, and one Blue-81 session is labelled \"sndonly\" and has no working electrode.")
dat("other","minor","finding-toolbox","The description says that the data analysis code is in the ToolBox. It holds the song finder and a plotting function, without the motif extraction or the burst analysis, and the song finder calls three functions that are not included (loaddatvi, binthreshi, silfromtvoc).",about="data")
dat("other","minor","finding-missing-days","The ages do not match the paper's list of earliest ages (62, 65, 66, 72 and 72 days). Blue-57 sings at 59 days and Blue-46 at 64 by the description's hatching dates.",about="data")
f("methods_unavailable","The paper does not say which motif was canonical for each bird, or how high a peak in the cross-correlation had to be. All burst results rest on both. Question for the authors. Can the canonical motifs (file and times) and the peak criterion be given?")
f("methods_unavailable","The paper does not say whether the reference was subtracted, how long the filters were, or how recordings with faulty channels were treated. The group test here is on either side of p = 0.05 depending on the first two. Question for the authors. What was done in each case?")
f("methods_unavailable","The birds, syllable and statistics of the second-juvenile and song-similarity correlations are given only in Supplementary Figs. 3 and 4, which were not available to this attempt. Question for the authors. Which birds do they show?")
f("paper_inconsistency","Figure 2D plots burst rates of about 11.8 to 18.9 Hz, while the text and Figure 3E give 17 to 28 Hz for birds of the same groups. Rates computed here are 15.4 to 26.7 Hz, on the scale of the text. Question for the authors. How was the rate of Figure 2D computed?")
rec=dict(schema_version=3,id="crandall-2007-01",datasets=[dict(archive="crcns",id="am-2",version="unversioned",relation="primary")],paper="doi:10.1152/jn.00907.2006",date="@@DATE",entry="crandall-2007",
 provenance=dict(kind="agent",accountable=dict(name="CatalystNeuro"),agent=dict(harness="Claude Code",model="claude-opus-5-6",protocol="pilot-20"),runner=dict(platform="GitHub Actions",url="https://github.com/encorescience/encore-registry/actions/runs/51164875808")),
 outcomes=o,findings=F)
s=yaml.safe_dump(rec,sort_keys=False,width=100,allow_unicode=True).replace("'@@DATE'","2026-12-22")
open("attempts/crandall-2007-01.yaml","w").write(s); print(len(o),len(F))
X
python $TMPDIR/att.py && python tools/entry.py check entries/crandall-2007 | tail -12; grep -n "am-2" -A12 targets/crcns.json | head -30; grep -n "crcns" attempts/*.yaml -A3 | grep doi | head -3; grep -rn "—\|rather" attempts/crandall-2007-01.yaml entries/crandall-2007 | head
```

```
23 16
0 error(s)
3293:   "id": "am-2",
3294-   "name": "Neural population spiking activity during singing: adult and longitudinal developmental recordings in the zebra finch",
3295:   "url": "http://crcns.org/data-sets/aa/am-2",
3296-   "doi": "10.6080/K0NP22C8",
3297-   "published_version": null,
3298-   "asset_count": 15,
3299-   "size_gb": 49.6,
3300-   "data_standards": [
3301-    "compressed archives"
3302-   ],
3303-   "species": [
3304-    "Zebra finch"
3305-   ],
3306-   "approaches": [
3307-    "electrophysiological approach"
attempts/aimon-2019-01.yaml-7-  doi: 10.6080/K01J97ZN
attempts/asari-2009-01.yaml-7-  doi: 10.6080/K0KW5CXR
attempts/asari-2009-02.yaml-7-  doi: 10.6080/K0KW5CXR
```

**Agent calls Bash**

```bash
sed -i 's#https://crcns.org/data-sets/motor-cortex/am-2#https://doi.org/10.6080/K0NP22C8#' entries/crandall-2007/README.md
sed -i 's/version="unversioned",relation/version="unversioned",doi="10.6080\/K0NP22C8",relation/; s/has F = 1270.5, driven by day 99, when the electrode.s level stepped up\./has F = 1270.5, with day 99, when the electrode'"'"'s level stepped up, at 43.6 ms./' $TMPDIR/att.py
sed -i 's#read from the public bucket\.#doi:10.6080/K0NP22C8, read from the public bucket.#' $TMPDIR/res.txt
python $TMPDIR/att.py; $TMPDIR/v/bin/python $TMPDIR/build.py $PWD/entries/crandall-2007 $TMPDIR/res.txt; grep -c "43.6 ms" attempts/crandall-2007-01.yaml; head -14 attempts/crandall-2007-01.yaml
cp executed/crandall-2007/reproduce_crandall_2007.ipynb $TMPDIR/prev.ipynb
time python tools/entry.py all entries/crandall-2007 2>&1 | tail -6; date -u
```

```
23 16
2
schema_version: 3
id: crandall-2007-01
datasets:
- archive: crcns
  id: am-2
  version: unversioned
  doi: 10.6080/K0NP22C8
  relation: primary
paper: doi:10.1152/jn.00907.2006
date: 2026-12-22
entry: crandall-2007
provenance:
  kind: agent
  accountable:
Installed kernelspec registry-crandall-2007 in executed/crandall-2007/.venv/share/jupyter/kernels/registry-crandall-2007
0 error(s)
pass  reproduce_crandall_2007.ipynb  (1253 s)

[... 5 more lines not kept]
```

**Agent**

Passed again. Now I'll diff its outputs against the run the conclusions were written from, check the new finding cell, and build the handover.

**Agent calls Bash**

```bash
python - <<'X'
import json,os,difflib
def g(p):
    d={}
    for c in json.load(open(p))['cells']:
        if c['cell_type']=='code':
            t=(c['metadata'].get('tags') or ['-'])[0]; d.setdefault(t,[]).append("".join("".join(o.get('text','')) for o in c['outputs']))
    return {k:"\n".join(v) for k,v in d.items()}
a=g(os.environ["TMPDIR"]+'/prev.ipynb'); b=g('executed/crandall-2007/reproduce_crandall_2007.ipynb')
norm=lambda s:[l for l in s.split("\n") if l.strip()]
for k in b:
    if k not in a: print("NEW",k); print(b[k][:1500]); continue
    for l in difflib.unified_diff(norm(a[k]),norm(b[k]),lineterm="",n=0): print(k,l[:200])
X
python tools/entry.py handover entries/crandall-2007; ls executed/crandall-2007/handover; python tools/entry.py check entries/crandall-2007 | tail -2; git status --short | head; date -u
```

```
- --- 
- +++ 
- @@ -18,4 +18,4 @@
- -45712 recordings listed in 6 s
- -['bu70'] 582 s
- -['bu81'] 863 s
- -['blk161', 'o222', 'r87', 'w293', 'bu15', 'bu46', 'bu57'] 1033 s
- +45712 recordings listed in 5 s
- +['bu70'] 581 s
- +['bu81'] 861 s
- +['blk161', 'o222', 'r87', 'w293', 'bu15', 'bu46', 'bu57'] 1031 s
- @@ -26 +26 @@
- -notebook run time so far: 20.6 min
- +notebook run time so far: 20.7 min
finding-orange222-gap --- 
finding-orange222-gap +++ 
finding-orange222-gap @@ -3 +2,0 @@
finding-orange222-gap -unreadable recordings in the full pass: {'blk161': 0, 'o222': 16, 'r87': 0, 'w293': 0, 'bu15': 0, 'bu46': 0, 'bu57': 0, 'bu70': 5, 'bu81': 0}
NEW finding-broken-mat
unreadable: {'blk161': 0, 'o222': 16, 'r87': 0, 'w293': 0, 'bu15': 0, 'bu46': 0, 'bu57': 0, 'bu70': 5, 'bu81': 0}
[... 30 more lines not kept]
```

**Agent calls Bash**

```bash
sed -i 's/^The primary reading, fixed before the full data were read:/The primary reading was fixed before the full data were read, but after all readings had been seen on a development\nsubset (every file of seven birds, about a sixth of Blue-70 and a fifth of Blue-81), where it gave p = 0.055 too. It is/' $TMPDIR/build.py
sed -i 's/the outcome is that of the primary reading, fixed before the full data were read\./the outcome is that of the primary reading. It was fixed before the full data were read, but after all readings had been seen on a development subset (all files of seven birds, about a sixth of Blue-70 and a fifth of Blue-81), where it also gave p = 0.055./' $TMPDIR/att.py
python $TMPDIR/att.py; $TMPDIR/v/bin/python $TMPDIR/build.py $PWD/entries/crandall-2007 $TMPDIR/res.txt
grep -c "development" attempts/crandall-2007-01.yaml entries/crandall-2007/reproduce_crandall_2007.ipynb
cp executed/crandall-2007/reproduce_crandall_2007.ipynb $TMPDIR/prev.ipynb
python tools/entry.py all entries/crandall-2007 2>&1 | tail -3
python tools/entry.py handover entries/crandall-2007
python - <<'X'
import json,os
def g(p): return [("".join("".join(o.get('text','')) for o in c['outputs'])) for c in json.load(open(p))['cells'] if c['cell_type']=='code' and any(t.startswith(('claim','finding','sanity')) for t in c['metadata'].get('tags',[]))]
n=lambda L:["\n".join(l for l in s.split("\n") if l.strip()) for s in L]
print("tagged outputs identical:",n(g(os.environ["TMPDIR"]+'/prev.ipynb'))==n(g('executed/crandall-2007/reproduce_crandall_2007.ipynb')))
X
git status --short claims entries attempts questions; date -u
```

```
23 16
attempts/crandall-2007-01.yaml:1
entries/crandall-2007/reproduce_crandall_2007.ipynb:3
Installed kernelspec registry-crandall-2007 in executed/crandall-2007/.venv/share/jupyter/kernels/registry-crandall-2007
0 error(s)
pass  reproduce_crandall_2007.ipynb  (1278 s)
wrote executed/crandall-2007/handover
tagged outputs identical: True
?? attempts/crandall-2007-01.yaml
?? entries/crandall-2007/
Tue Dec 22 22:29:04 UTC 2026
```

**Agent calls Bash**

```bash
git status --short -uall entries attempts; ls -a entries/crandall-2007
```

```
?? attempts/crandall-2007-01.yaml
?? entries/crandall-2007/README.md
?? entries/crandall-2007/entry.yaml
?? entries/crandall-2007/hvc.py
?? entries/crandall-2007/reproduce_crandall_2007.ipynb
?? entries/crandall-2007/requirements.in
?? entries/crandall-2007/requirements.lock.txt
.
..
.claude
README.md
__pycache__
entry.yaml
hvc.py
reproduce_crandall_2007.ipynb
requirements.in
requirements.lock.txt
```

**Agent**

The crandall-2007 entry is finished: 5 of the 23 claims were tested and none fully reproduced; the other 18 are blocked because the deposit lacks the data. It is locked, passes its checks, runs cleanly, and the handover is built. Nothing is committed.

## 1. Outcomes

| Claim | Outcome | Main result |
|---|---|---|
| fig2c-burst-duration | Partially reproduced* | Juveniles 23.5 ms, adults 19.5 ms, p = 0.055 |
| fig2d-burst-rate | Partially reproduced* | Adults 24.4 Hz, juveniles 22.0 Hz, p = 0.078 |
| burst-threshold-robust | Not reproduced* | All four tests go the paper's way; p = 0.055 to 0.873 |
| canonical-motif-longer-in-adults | Partially reproduced* | Medians 0.75 s and 0.66 s, but the ranges overlap |
| supfig3-second-juvenile | Not reproduced* | No juvenile passes at any cut or seed |
| fig1-activity-outlasts-vocalization, near-vocalization-rms | Blocked, data missing | Partial results shown |
| implant-day6-comparison, implant-day7-comparison | Blocked, data missing | Adult side only |
| fig3d, fig3e, fig3de, fig4a, fig4b | Blocked, data missing | Blue-70 at 93 to 111 days shown |
| supfig4-similarity-correlation | Blocked, data missing | Partial results shown |
| table1 (3), prepostmotor (2), fig6j (2), fig6k | Blocked, data missing | No single-unit data |

\* Rests on assumptions.

**Method check:** Black-161 at 6 days after implant gives 22.4 ms and 22.3 Hz; the paper prints 23.1 ms and 22.2 Hz.

## 2. The data set, assumptions and questions

**Problems found in the data**
- **Missing recordings:** Blue-70 has 19 of the paper's 37 days, starting at 93 days of age. Blue-15 has song only at 95 days. No single-unit recordings are deposited.
- **Damaged files:** `Orange222.zip` is missing 20 MiB and 16 recordings, yet matches its published MD5. Five Blue-70 MAT files are broken.
- **Zip format:** the four zips over 4 GB have wrapped offsets, so Python's `zipfile` can't read most of their files.
- **Faulty channels:** five sessions have a dead or overloaded channel, and nothing documents it. Blue-70's electrode level also jumps partway through 23 April.
- **No scale or long silences:** there is no voltage scale, and the longest silence is 1.53 s (the paper used 2 s periods).
- **Labels and code:** two Blue-70 sessions are labelled "female", though the paper says none was present. The ToolBox lacks the motif and burst analysis.

**Assumptions**
- I picked the canonical motifs by eye, guided by the paper's sonograms where it shows one.
- The correlation cut is the one that gives the paper's 116 motifs for Black-161.
- The low-pass filter is long enough to fall off near 50 Hz, and the reference is subtracted.
- Burst rate is the number of bursts divided by motif duration.
- Recordings with faulty channels are left out by a rule I made.

The group p-values fall on either side of 0.05 depending on these choices. I fixed the primary reading before the full run, but after seeing every reading on a development subset; the record says so. Three of the five juveniles enter the comparison at 81 to 95 days, not 62 to 72.

**Questions for the paper's authors**
- Which motifs were canonical, and what counted as a sharp peak?
- Was the reference subtracted, how long were the filters, and how were faulty channels handled?
- Which birds do Supplementary Figs. 3 and 4 show?
- How was the rate in Figure 2D computed?

I asked a reader nothing.

## 3. Protocol points

1. **Dependent claims:** supfig4 depends on a blocked claim, but one of its readings uses another bird. I applied the rule, blocked it, and showed the partial results.
2. **Bounded measures:** the fig1 criterion allows lower bounds but doesn't say what to do when both birds hit the bound. I blocked it.
3. **"Partially" with several tests:** burst-threshold-robust doesn't cover all directions agreeing with none significant. I followed the wording: not reproduced.
4. **Choices made by eye:** the protocol has no procedure for picks such as motifs. I stated a rule, ran a second pick per bird, and disclosed that durations were visible while picking.
5. **Developing on a subset:** this exposes results before the primary reading is fixed, and the protocol doesn't address it. I disclosed it.
6. **CRCNS instructions:** opening the zips with `zipfile` fails on the large ones. The helper `hvc.py` restores the offsets; `docs/archives/crcns.md` should mention this.
7. **Faulty recordings:** there is no guidance for when the paper gives no exclusion rule. I treated mine as an assumption.
8. **Blocked claims with partial results:** it isn't said whether these should carry a claim tag. I tagged the cells and pointed the record at them.

## 4. Runtime and failures

The notebook takes about 21 minutes and streams about 50 GB. All three full runs passed, and the results were identical each time. The last re-run was only for the disclosure wording. Nothing was blocked for time or size.

My stand-in for Sound Analysis Pro's similarity score is weak: it matches 25% of sound within a bird and 5% between birds. It affects only the blocked supfig4 claim.

## End of run

73 turns, 101 minutes, $6.49 at API prices, result: success.
