# willmore-2010 · author · run 51802481003

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; ls paper entries claims tools docs docs/archives | head -80; wc -c docs/*.md paper/*; cat docs/protocol.md
```

**Agent calls Bash**

```bash
cat claims/willmore-2010.yaml; cat docs/archives/crcns.md
```

Result: not kept, because it reads the paper's text.

```
<persisted-output>
Output too large (58.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/a8b3eea7-c9b2-4866-9b69-24eb29465d0d/tool-results/bpw012hii.txt

Preview (first 2KB):
# Claims for Willmore, Prenger & Gallant (2010), "Neural Representation of Natural Images in Visual
# Area V2", Journal of Neuroscience 30(6), 2102-2114, doi:10.1523/jneurosci.4099-09.2010, on CRCNS
# data set v2-1.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-25,
# protocol as stated in docs/protocol.md (Reader), version pilot-20.
#
# Text read: the version of record as the PubMed Central article page, flattened to text under
# paper/ (main text, Materials and Methods, figure legends, Table 1). The text cites no supplement.
# No PDF was supplied, so no figure was seen, and the displayed equations are missing from the text:
# the STRF model, the loss, the two boosting updates, and the definition of the excitation index E
# in the Figure 6 inset. The prose around each one says what it does; see E below. The data set's
# description (paper/v2-1.data-description.txt) was read only to know what it holds; no claim comes
# from it.
#
# Code: the paper links none. It cites other papers for the wavelet transform (BWT, Willmore et al.,
# 2008), for boosting (Friedman, 2001) and for explainable variance (David and Gallant, 2005). Those
[... 11 more lines not kept]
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

**Agent calls Read**

```json
{
 "file_path": "claims/willmore-2010.yaml"
}
```

```
1	# Claims for Willmore, Prenger & Gallant (2010), "Neural Representation of Natural Images in Visual
2	# Area V2", Journal of Neuroscience 30(6), 2102-2114, doi:10.1523/jneurosci.4099-09.2010, on CRCNS
3	# data set v2-1.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-25,
5	# protocol as stated in docs/protocol.md (Reader), version pilot-20.
6	#
7	# Text read: the version of record as the PubMed Central article page, flattened to text under
8	# paper/ (main text, Materials and Methods, figure legends, Table 1). The text cites no supplement.
9	# No PDF was supplied, so no figure was seen, and the displayed equations are missing from the text:
10	# the STRF model, the loss, the two boosting updates, and the definition of the excitation index E
11	# in the Figure 6 inset. The prose around each one says what it does; see E below. The data set's
12	# description (paper/v2-1.data-description.txt) was read only to know what it holds; no claim comes
13	# from it.
14	#
15	# Code: the paper links none. It cites other papers for the wavelet transform (BWT, Willmore et al.,
16	# 2008), for boosting (Friedman, 2001) and for explainable variance (David and Gallant, 2005). Those
17	# were not read. Every method below comes from the Methods, Results, legends and Table 1.
18	#
19	# Data the paper used (Methods, Data collection; Results, paragraph 1): well isolated single neurons
20	# in parafoveal V1 (46) and V2 (96) of three awake, fixating male Macaca mulatta, tungsten
[... 858 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/archives/crcns.md"
}
```

```
1	# CRCNS
2	
3	- **Datasets.** A CRCNS data set, identified by its short name (`ret-1`,
4	  `hc-3`), with a DOI of its own (`10.6080/...`). The registry's list is
5	  `targets/crcns.json`, written by hand; for now it holds one data set, to test
6	  the pipeline beyond DANDI.
7	- **Versions.** CRCNS data sets are not versioned. Record the version as
8	  `unversioned`, with the data set's DOI under `dataset: doi`, and give in the
9	  notebook header the MD5 sums from the data set's `checksums.md5` for the
10	  files read, so a later change is detectable.
11	- **Reading.** The files are in the public S3 bucket `crcnsarchive` (region
12	  us-west-2), under `<id>/`, readable without an account at
13	  `https://crcnsarchive.s3-us-west-2.amazonaws.com/<id>/<file>`; list a data
14	  set with `?list-type=2&prefix=<id>/` on the bucket's address. The site
15	  crcns.org asks for a login to download; the bucket does not. Most data sets
16	  are zip files of MATLAB or other files: open the zip in place with
17	  `fsspec.open(url, block_size=2**20).open()` and Python's `zipfile`, which
18	  read only the parts needed over range requests (`remfile` lacks what
19	  `zipfile` needs to read a member), and load members in memory
20	  (`scipy.io.loadmat`, or `h5py` for MATLAB 7.3 files). Do not download whole
[... 7 more lines not kept]
```

**Agent calls Bash**

```bash
wc paper/*; ls entries/fouke-2025; ls attempts/fouke-2025*; wc entries/fouke-2025/*.* attempts/fouke-2025-01.yaml claims/fouke-2025.yaml; nproc; free -g; df -h . | tail -1
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat paper/v2-1.data-description.txt; sed -n 1,330p paper/10.1523-jneurosci.4099-09.2010.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat README.md docs/design.md | cut -c1-600; cat docs/archives.md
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
[... 500 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/fouke-2025/{README.md,entry.yaml,requirements.in}; head -c 9000 attempts/fouke-2025-01.yaml; grep -n "^[a-z]" attempts/fouke-2025-01.yaml; ls papers questions; ls papers/author-notes papers/datasets | grep -i willm; cat papers/datasets/willmore-2010.yaml; ls attempts entries questions| grep -i willm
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
[... 537 more lines not kept]
```

**Agent calls Bash**

```bash
curl -s "https://crcnsarchive.s3-us-west-2.amazonaws.com/?list-type=2&prefix=v2-1/" | sed 's/<Contents>/\n/g' | sed 's/<[^>]*>/ /g' | cut -c1-200; curl -s "https://crcnsarchive.s3-us-west-2.amazonaws.com/?list-type=2&prefix=pvc-4/" | sed 's/<Contents>/\n/g' | sed 's/<[^>]*>/ /g' | cut -c1-200
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
sed -n 38,95p paper/v2-1.data-description.txt; B=https://crcnsarchive.s3-us-west-2.amazonaws.com; for f in v2-1/checksums.md5 v2-1/filelist.txt pvc-4/crcns-pvc4-readme.txt pvc-4/filelist.txt pvc-4/checksums.md5; do echo "== $f"; curl -s $B/$f; done
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1523-jneurosci.4099-09.2010.txt",
 "limit": 250
}
```

Result: not kept, because it reads the paper's text.

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
date -u; mkdir -p $TMPDIR/w; cd $TMPDIR/w; echo $TMPDIR; which python uv; uv venv -q v 2>&1; uv pip install -q --python v/bin/python fsspec aiohttp requests numpy scipy matplotlib pandas numba threadpoolctl 2>&1 | tail -3
cat > ls.py <<'E'
import fsspec,zipfile,io,json
from concurrent.futures import ThreadPoolExecutor
B='https://crcnsarchive.s3-us-west-2.amazonaws.com/'
def f(u):
    z=zipfile.ZipFile(fsspec.open(B+u,block_size=2**20).open()); return u,[(i.filename,i.file_size,i.compress_size,i.CRC) for i in z.infolist() if not i.is_dir()]
L=[f'v2-1/V2Data{i:02d}.zip' for i in range(1,21) if i not in(9,18)]+['pvc-4/crcns-pvc4-data.zip','v2-1/crcns-v2-1-functions.zip']
d=dict(ThreadPoolExecutor(8).map(f,L)); json.dump(d,open('ls.json','w'))
for u in L:
    print(u,len(d[u]))
    for x in d[u]:
        if not u.startswith('pvc') : print('  ',*x)
z=zipfile.ZipFile(fsspec.open(B+L[-1]).open())
for n in z.namelist():
    if n.endswith('.m'): print('=====',n); print(z.read(n).decode('latin1'))
E
v/bin/python -I ls.py > ls.txt; wc ls.txt; head -150 ls.txt
```

```
Fri Dec 25 15:03:19 UTC 2026
/tmp/claude-1001
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python
/opt/hostedtoolcache/Python/3.13.18/x64/bin/uv
  1780   6099 105464 ls.txt
v2-1/V2Data01.zip 36
   V2Data1/DGrat/e0046/gratrev2004-192.index60.1.pixel.imsm 294912024 57199761 1636823490
   V2Data1/DGrat/e0046/e0046.edrev3.006.p1.mat 15234224 436921 3681450176
   V2Data1/DGrat/e0046/e0046.edrev3.006.p1_summary_file.mat 775 768 2439534566
   V2Data1/DGrat/e0050/e0050.edrev3.005.p1_summary_file.mat 775 766 3317793220
   V2Data1/DGrat/e0050/e0050.edrev3.005.p1.mat 30274944 632761 763572641
   V2Data1/DGrat/e0050/gratrev2004-256.index60.1.pixel.imsm 524288024 86319893 3142670568
   V2Data1/DGrat/e0072/e0072.edrev3.005.p1.mat 21079552 551555 2782964574
   V2Data1/DGrat/e0072/gratrev2004-64.index60.1.pixel.imsm 32768024 12667251 67704871
   V2Data1/DGrat/e0072/e0072.edrev3.005.p1_summary_file.mat 768 757 3357849943
   V2Data1/DGrat/e0033/gratrev2004-64.index60.1.pixel.imsm 32768024 12667251 67704871
   V2Data1/DGrat/e0033/gratrev2004-192.index60.1.pixel.imsm 294912024 57199761 1636823490
   V2Data1/DGrat/e0033/e0033.edrev3.006.p1.mat 12218920 436358 3805937689
   V2Data1/DGrat/e0033/e0033.edrev3.009.p1_summary_file.mat 774 767 2412927482
   V2Data1/DGrat/e0033/e0033.edrev3.009.p1.mat 15498168 460284 635554630
[... 136 more lines not kept]
```

**Agent**

The archive reads anonymously. Next I'm surveying the natural-image files and the format.

**Agent calls Bash**

```bash
cd $TMPDIR/w; grep -n "=====" ls.txt; sed -n '/=====/,$p' ls.txt | head -330; cat > s.py <<'E'
import json,collections
d=json.load(open('ls.json'))
c=collections.Counter(); 
for u in d:
    cl=collections.defaultdict(lambda:[0,0,0,set()])
    for n,s,z,crc in d[u]:
        p=n.split('/')
        k=next((q for q in p if q in('DGrat','Nat','NatRev')),'?')
        a=cl[k]; a[0]+=1;a[1]+=s;a[2]+=z;a[3].add(p[-2] if len(p)>1 else '')
    print(u,{k:(a[0],round(a[1]/1e9,1),round(a[2]/1e9,2),len(a[3])) for k,a in cl.items()})
E
v/bin/python -I s.py
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; grep NatRev ls.txt | awk '{print $1,$2,$3,$4}' | cut -c1-170
```

```
1085:===== functions/loadimfile.m
1235:===== functions/openimfile.m
1336:===== functions/respload.m
1497:===== functions/strsep.m
1547:===== functions/readfromimfile.m
===== functions/loadimfile.m
% function mov = loadimfile(sImFile,startframe,endframe,scale_to_pix,
%                           mask_to_pix,crop_to_pix,smallfmt,dosmooth)
%
% movie is X x T in size. X is the total number of spatial
% channels. imfile header contains info on how X breaks down into
% different spatial dimentions. the number of dimensions can vary.
%
% sImFile - file name of imsm file
% startframe - first frame to load. default=1.
% endframe - last frame to load. default=end. (also end if endframe<startframe)
% scale_to_pix - special to movies where space is X x X (2D
%                square). rescale each frame to scale_to_pix x
%                scale_to_pix after loading. default=original pix size.
% mask_to_pix - apply a circular mask of diameter mask_to_pix in
[... 336 more lines not kept]
```

```
<persisted-output>
Output too large (60.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/a8b3eea7-c9b2-4866-9b69-24eb29465d0d/tool-results/b4z13zqt1.txt

Preview (first 2KB):
V2Data7/NatRev/e0018/e0018.edrev3.002.p1_summary_file.mat 774 767 846814257
V2Data7/NatRev/e0018/natrev2004-256.index60.conf.pixel.imsm 39321624 20554218 4005903417
V2Data7/NatRev/e0018/e0018.edrev3.001.p1_summary_file.mat 778 771 1846640401
V2Data7/NatRev/e0018/e0018.edrev3.002.p1.mat 4704480 184335 663436093
V2Data7/NatRev/e0018/natrev2004-256.index60.1.pixel.imsm 524288024 276477974 444339352
V2Data7/NatRev/e0018/e0018.edrev3.001.p1.mat 14462232 291425 3704870803
V2Data7/NatRev/e0021/e0021.edrev3.002.p1_summary_file.mat 776 770 2655910803
V2Data7/NatRev/e0021/natrev2004-256.index60.conf.pixel.imsm 39321624 20554218 4005903417
V2Data7/NatRev/e0021/e0021.edrev3.001.p1.mat 13804664 264629 1969993285
V2Data7/NatRev/e0021/e0021.edrev3.002.p1.mat 3833584 146671 3159874185
V2Data7/NatRev/e0021/e0021.edrev3.001.p1_summary_file.mat 779 771 2415306727
V2Data7/NatRev/e0021/natrev2004-256.index60.1.pixel.imsm 524288024 276477974 444339352
V2Data7/NatRev/e0017/natrev2004-256.index60.conf.pixel.imsm 39321624 20554218 4005903417
V2Data7/NatRev/e0017/e0017.edrev3.002.p1.mat 13484872 286242 2483854677
V2Data7/NatRev/e0017/natrev2004-256.index60.1.pixel.imsm 524288024 276477974 444339352
V2Data7/NatRev/e0017/e0017.edrev3.003.p1_summary_file.mat 776 768 2553567193
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; date -u; cat > u.py <<'E'
import json,collections
d=json.load(open('ls.json'))
g=collections.defaultdict(list); cells=set(); nat=set(); dg=set()
for u in d:
    for n,s,z,crc in d[u]:
        p=n.split('/')
        if 'NatRev' in p:
            if u.startswith('v2'): cells.add(p[-2])
            if '.imsm' in n: g[(u[:3],p[-1],s,z,crc)].append(p[-2])
        elif u.startswith('v2') and 'Nat' in p: nat.add(p[-2])
        elif 'DGrat' in p and u.startswith('v2'): dg.add(p[-2])
for k in sorted(g): print(*k,len(g[k]),g[k][:4])
print(len(cells),sorted(cells)); print('nat',nat); print('dg',len(dg),'common',len(dg&cells), sorted(cells-dg), sorted(dg-cells))
print(sum(k[3] for k in g if k[0]=='v2-')/1e9, sum(k[2] for k in g if k[0]=='v2-')/1e9)
for u in d:
  if u.startswith('pvc'):
    for x in d[u]:
      if 'NatRev' in x[0] or '?' in x[0]: print(x)
E
v/bin/python -I u.py
cat > tl.py <<'E'
import tarfile,sys,time,fsspec,json,zlib,requests
def go(i):
    t=time.time()
    r=requests.get(f'https://crcnsarchive.s3-us-west-2.amazonaws.com/v2-1/V2Data{i:02d}.tar.gz',stream=True); r.raw.decode_content=False
    o=[]
    with tarfile.open(fileobj=r.raw,mode='r|gz',bufsize=2**20) as T:
        for m in T:
            if m.isfile():
                h=0;f=T.extractfile(m)
                if '.imsm' in m.name:
                    while b:=f.read(2**22): h=zlib.crc32(b,h)
                o.append((m.name,m.size,0,h)); 
    json.dump(o,open(f'tar{i}.json','w')); print(i,len(o),time.time()-t,flush=True)
go(int(sys.argv[1]))
E
(time v/bin/python -I tl.py 9) & (time v/bin/python -I tl.py 18) & wait; date -u
```

```
Fri Dec 25 15:03:38 UTC 2026
pvc NatRev.MountLake.40.150.imsm 17348816 10406008 2171544255 2 ['r0148A', 'r0150B']
pvc test.natrev.1.imsm 52041616 29732869 3098465738 1 ['r0210A']
pvc test.natrev.2.imsm 52041616 26936098 2883122446 1 ['r0210A']
pvc test.natrev.24_Hz.1.imsm 155520016 30004905 2735402794 1 ['r0210A']
pvc test.natrev.3.imsm 52041616 26308755 3055994537 1 ['r0210A']
pvc test.natrev.andros.20_pix.imsm 46259216 30404572 3611653724 1 ['r0217B']
pvc test.natrev.andros.24_pix.imsm 66613264 43219702 2615043976 5 ['r0211A', 'r0219B', 'r0220A', 'r0223A']
pvc test.natrev.andros.30_pix.imsm 26020816 17402463 1722621074 1 ['r0208D']
pvc test.natrev.andros.32_pix.imsm 59211792 37665266 1974241338 2 ['r0215B', 'r0221A']
pvc test.natrev.canoe.24Hz.1.imsm 66585616 13159009 4164633051 1 ['r0206B']
pvc test.natrev.clown.24sm.imsm 37469968 19257973 1365830677 1 ['r0168B']
pvc test.natrev.forestferns.20_pix.imsm 46259216 25867362 3994443776 1 ['r0217B']
pvc test.natrev.forestferns.24_pix.imsm 66613264 37260779 3813605845 2 ['r0212B', 'r0223A']
pvc test.natrev.forestferns.32_pix.imsm 59211792 32845190 3982084565 2 ['r0215B', 'r0221A']
pvc test.natrev.mountlake.20sm.imsm 26020816 14761778 1169926618 2 ['r0158A', 'r0166C']
pvc test.natrev.mountlake.24sm.imsm 37469968 20982947 3553498189 1 ['r0168B']
pvc test.natrev.mountlake.24sm.imsm 37469968 20982960 2633536271 1 ['r0162B']
pvc test.natrev.mountlake.32sm.imsm 66613264 36628184 4157161448 1 ['r0164C']
pvc test.natrev.mountlake.imsm 46259216 25651441 1563621873 1 ['r0169B']
[... 184 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; date -u; cat > tlp.py <<'E'
import json
for i in (9,18):
    for n,s,z,c in json.load(open(f'tar{i}.json')): print(i,n,s,c)
E
v/bin/python -I tlp.py | grep imsm; v/bin/python -I tlp.py | grep -v imsm | head -5
cat > sm.py <<'E'
import json,fsspec,zipfile,io,numpy as np
from scipy.io import loadmat
from concurrent.futures import ThreadPoolExecutor
d=json.load(open('ls.json'))
B='https://crcnsarchive.s3-us-west-2.amazonaws.com/'
def f(u):
    z=zipfile.ZipFile(fsspec.open(B+u,block_size=2**18).open()); o=[]
    for n,s,_,c in d[u]:
        if 'summary' in n and ('/NatRev/' in n):
            m=loadmat(io.BytesIO(z.read(n)),squeeze_me=True,struct_as_record=False); o.append((n,m))
    return o
L=[u for u in d if u.startswith('v2-1/V2')]
R=sum(ThreadPoolExecutor(8).map(f,L),[])
first=True
def show(v):
    if hasattr(v,'_fieldnames'): return {k:show(getattr(v,k)) for k in v._fieldnames}
    if isinstance(v,np.ndarray) and v.dtype==object: return [show(x) for x in v.ravel()]
    return v
rows=[]
for n,m in R:
    m={k:show(v) for k,v in m.items() if k[0]!='_'}
    if first: print(n,m); first=False
    for k,v in m.items():
        for r in (v if isinstance(v,list) else [v]):
            rows.append((n,r))
print(len(rows)); json.dump(rows,open('sum.json','w'),default=lambda x:x.tolist() if hasattr(x,'tolist') else str(x))
print({len(r) if hasattr(r,'__len__') else type(r) for n,r in rows})
for n,r in rows:
    print(n.split('/')[-2], {k:v for k,v in r.items() if k not in('stimpath','path')} if isinstance(r,dict) else r)
E
v/bin/python -I sm.py > sm.txt; head -c 3500 sm.txt; date -u
```

```
Fri Dec 25 15:06:16 UTC 2026
9 V2Data9/NatRev/e0051/natrev2004-256.index60.1.pixel.imsm 524288024 444339352
9 V2Data9/NatRev/e0051/natrev2004-256.index60.conf.pixel.imsm 39321624 4005903417
9 V2Data9/NatRev/e0050/natrev2004-256.index60.1.pixel.imsm 524288024 444339352
9 V2Data9/NatRev/e0050/natrev2004-256.index60.2.pixel.imsm 524288024 3477812642
9 V2Data9/NatRev/e0050/natrev2004-256.index60.conf.pixel.imsm 39321624 4005903417
9 V2Data9/NatRev/e0049/natrev2004-128.index60.1.pixel.imsm 131072024 796600407
9 V2Data9/NatRev/e0048/natrev2004-256.index60.1.pixel.imsm 524288024 444339352
9 V2Data9/NatRev/e0048/natrev2004-256.index60.conf.pixel.imsm 39321624 4005903417
9 V2Data9/NatRev/e0047/natrev2004-256.index60.1.pixel.imsm 524288024 444339352
9 V2Data9/NatRev/e0047/natrev2004-256.index60.conf.pixel.imsm 39321624 4005903417
9 V2Data9/NatRev/e0047/natrev2004-256.index7.5.1.pixel.imsm 4194304024 83698142
9 V2Data9/NatRev/e0047/natrev2004-256.index7.5.sconf.pixel.imsm 39321624 720621472
9 V2Data9/NatRev/e0046/natrev2004-192.index60.1.pixel.imsm 294912024 2514627174
9 V2Data9/NatRev/e0046/natrev2004-192.index60.conf.pixel.imsm 22118424 2744475851
9 V2Data9/NatRev/e0043/natrev2004-160.index60.1.pixel.imsm 204800024 1061402359
9 V2Data9/NatRev/e0043/natrev2004-160.index60.conf.pixel.imsm 15360024 1805943417
9 V2Data9/NatRev/e0043/natrev2004-160.index7.5.sconf.pixel.imsm 15360024 2786461119
9 V2Data9/NatRev/e0040/natrev2004-256.index60.1.pixel.imsm 524288024 444339352
9 V2Data9/NatRev/e0040/natrev2004-256.index60.conf.pixel.imsm 39321624 4005903417
[... 49 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > tm.py <<'E'
import tarfile,sys,time,requests,io,pickle
i=int(sys.argv[1]); o={}
r=requests.get(f'https://crcnsarchive.s3-us-west-2.amazonaws.com/v2-1/V2Data{i:02d}.tar.gz',stream=True)
with tarfile.open(fileobj=r.raw,mode='r|gz',bufsize=2**20) as T:
    for m in T:
        if m.isfile() and '.imsm' not in m.name: o[m.name]=T.extractfile(m).read()
pickle.dump(o,open(f'tar{i}mats.pkl','wb')); print(i,len(o))
E
v/bin/python -I tm.py 9 & v/bin/python -I tm.py 18 &
cat > tab.py <<'E'
import json,collections
rows=json.load(open('sum.json'))
C=collections.Counter
print(C(r['area'] for n,r in rows),C(str(r['stimspeedid']) for n,r in rows),C(str(r['respfilefmt']) for n,r in rows),C(str(r['bad']) for n,r in rows),C(str(r['well']) for n,r in rows),C(str(r['addedby']) for n,r in rows))
for n,r in sorted(rows,key=lambda x:x[1]['cellid']):
    print(r['cellid'],r['area'],r['resplen'],r['repcount'],r['respfile'][:46],r['respfilefmt'],r['stimfile'],r['stimiconside'],r['stimfilecrf'],r['stimwindowsize'],r['stimspeedid'],r['spikes'],r['bad'],r['well'],r['info'])
E
v/bin/python -I tab.py > tab.txt; cat tab.txt; wait; date -u
```

```
<persisted-output>
Output too large (33.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/a8b3eea7-c9b2-4866-9b69-24eb29465d0d/tool-results/b7f9esp5m.txt

Preview (first 2KB):
Counter({'V2': 271}) Counter({'60': 202, '15': 54, '7.5': 11, '8': 2, '72': 1, '30': 1}) Counter({'PSTH': 271}) Counter({'0': 271}) Counter({'4': 76, '3': 60, '2': 36, '17': 28, '5': 27, '13': 21, '1': 12, '11': 6, '7': 4, '0': 1}) Counter({'willmore': 243, 'david': 28})
e0017 V2 600 10 e0017.edrev3.003.p1.mat PSTH natrev2004-256.index60.conf.pixel.imsm 256,256 2.56 256 60 94 0 1 checkraw2cell.m
e0017 V2 7852 1 e0017.edrev3.002.p1.mat PSTH natrev2004-256.index60.1.pixel.imsm 256,256 2.56 256 60 1073 0 1 checkraw2cell.m
e0018 V2 600 12 e0018.edrev3.002.p1.mat PSTH natrev2004-256.index60.conf.pixel.imsm 256,256 2.56 256 60 163 0 1 checkraw2cell.m
e0018 V2 7826 1 e0018.edrev3.001.p1.mat PSTH natrev2004-256.index60.1.pixel.imsm 256,256 2.56 256 60 2621 0 1 checkraw2cell.m
e0021 V2 600 9 e0021.edrev3.002.p1.mat PSTH natrev2004-256.index60.conf.pixel.imsm 256,256 3.7101 256 60 52 0 1 checkraw2cell.m
e0021 V2 7909 1 e0021.edrev3.001.p1.mat PSTH natrev2004-256.index60.1.pixel.imsm 256,256 3.7101 256 60 640 0 1 checkraw2cell.m
e0022 V2 8137 1 e0022.edrev3.010.p1.mat PSTH natrev2004-160.index7.5.1.pixel.imsm 160,160 3.2 160 7.5 3473 0 1 checkraw2cell.m
e0022 V2 600 9 e0022.edrev3.002.p1.mat PSTH natrev2004-160.index60.conf.pixel.imsm 160,160 3.2 160 60 273 0 1 checkraw2cell.m
e0022 V2 7749 1 e0022.edrev3.009.p1.mat PSTH natrev2004-160.index60.2.pixel.imsm 160,160 3.2 160 60 3898 0 1 checkraw2cell.m
e0022 V2 7807 1 e0022.edrev3.001.p1.mat PSTH natrev2004-160.index60.1.pixel.imsm 160,160 3.2 160 60 3461 0 1 checkraw2cell.m
e0024 V2 7691 1 e0024.edrev3.001.p1.mat PSTH natrev2004-256.index60.1.pixel.imsm 256,256 3.3684 256 60 3135 0 1 checkraw2cell.m
e0024 V2 600 9 e0024.edrev3.002.p1.mat PSTH natrev2004-256.index60.conf.pixel.imsm 256,256 3.3684 256
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > tab2.py <<'E'
import json,pickle,io,re,collections,fsspec,zipfile
from scipy.io import loadmat
rows=json.load(open('sum.json'))
def show(v):
    import numpy as np
    if hasattr(v,'_fieldnames'): return {k:show(getattr(v,k)) for k in v._fieldnames}
    if isinstance(v,np.ndarray) and v.dtype==object: return [show(x) for x in v.ravel()]
    return v
for i in (9,18):
    o=pickle.load(open(f'tar{i}mats.pkl','rb'))
    for n,b in o.items():
        if 'summary' in n:
            v=show(loadmat(io.BytesIO(b),squeeze_me=True,struct_as_record=False)['celldata'])
            for r in (v if isinstance(v,list) else [v]): rows.append((f'V2Data{i:02d}.tar.gz',r))
json.dump(rows,open('sum2.json','w'),default=lambda x:x.tolist() if hasattr(x,'tolist') else str(x))
g=collections.defaultdict(list)
for n,r in rows: g[r['cellid']].append(r)
print(len(rows),len(g),collections.Counter(r['area'] for _,r in rows),collections.Counter(c[0] for c in g))
for c in sorted(g):
    s=[]
    for r in sorted(g[c],key=lambda r:str(r['stimfile'])):
        s.append(f"{str(r['stimfile']).replace('.pixel.imsm','').replace('natrev','n')}[{r['resplen']}x{r['repcount']},{r['spikes']}sp,{r['stimspeedid']}Hz,crf{r['stimfilecrf']},b{r['bad']}w{r['well']}]")
    print(c,' '.join(s))
z=zipfile.ZipFile(fsspec.open('https://crcnsarchive.s3-us-west-2.amazonaws.com/pvc-4/crcns-pvc4-data.zip',block_size=2**18).open())
print('PVC4')
for n in z.namelist():
    if 'NatRev' in n and 'summary' in n:
        v=show(loadmat(io.BytesIO(z.read(n)),squeeze_me=True,struct_as_record=False)['celldata'])
        for r in (v if isinstance(v,list) else [v]): print(r['cellid'],r['area'],r['stimfile'],r['resplen'],r['repcount'],r['stimiconside'],r['stimfilecrf'],r['stimspeedid'],r['respfilefmt'],r['spikes'])
E
v/bin/python -I tab2.py > tab2.txt; cut -c1-700 tab2.txt | head -170
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > r1.py <<'E'
import pickle,io,numpy as np
from scipy.io import loadmat
o=pickle.load(open('tar9mats.pkl','rb'))
for n in sorted(o)[:12]:
    if 'summary' in n: continue
    m=loadmat(io.BytesIO(o[n])); print(n,{k:(v.shape,v.dtype) for k,v in m.items() if k[0]!='_'})
    p=m['psth'].astype(float); 
    print(' uniq',np.unique(p[:3000][~np.isnan(p[:3000])])[:12],'nanfrac',np.isnan(p).mean(), 'neg',(p<0).sum())
    ok=~np.isnan(p); 
    if p.shape[1]>1:
        q=p[:,1:]; oq=~np.isnan(q); print(' col0==mean',np.nanmax(np.abs(p[:,0]-np.nanmean(q,1))), 'trials len',np.percentile(oq.sum(0),[0,10,50,90,100]),'reps',np.percentile(oq.sum(1),[0,10,50,90,100]))
        s=[np.flatnonzero(oq[:,j]) for j in range(min(6,q.shape[1]))]; print([ (a.min(),a.max(),len(a)) if len(a) else None for a in s])
E
v/bin/python -I r1.py
```

```
326 129 Counter({'V2': 326}) Counter({'e': 81, 'r': 28, 'z': 16, 'm': 4})
e0017 n2004-256.index60.1[7852x1,1073sp,60Hz,crf2.56,b0w1] n2004-256.index60.conf[600x10,94sp,60Hz,crf2.56,b0w1]
e0018 n2004-256.index60.1[7826x1,2621sp,60Hz,crf2.56,b0w1] n2004-256.index60.conf[600x12,163sp,60Hz,crf2.56,b0w1]
e0021 n2004-256.index60.1[7909x1,640sp,60Hz,crf3.7101,b0w1] n2004-256.index60.conf[600x9,52sp,60Hz,crf3.7101,b0w1]
e0022 n2004-160.index60.1[7807x1,3461sp,60Hz,crf3.2,b0w1] n2004-160.index60.2[7749x1,3898sp,60Hz,crf3.2,b0w1] n2004-160.index60.conf[600x9,273sp,60Hz,crf3.2,b0w1] n2004-160.index7.5.1[8137x1,3473sp,7.5Hz,crf3.2,b0w1]
e0024 n2004-256.index60.1[7691x1,3135sp,60Hz,crf3.3684,b0w1] n2004-256.index60.conf[600x9,206sp,60Hz,crf3.3684,b0w1]
e0026 n2004-192.index60.1[7798x1,3663sp,60Hz,crf3.0476,b0w2] n2004-192.index60.2[2945x1,1600sp,60Hz,crf3.0476,b0w2] n2004-192.index60.conf[600x9,287sp,60Hz,crf3.0476,b0w2]
e0028 n2004-128.index60.1[7856x1,2764sp,60Hz,crf2.9091,b0w2] n2004-128.index60.conf[600x10,242sp,60Hz,crf2.9091,b0w2]
e0029 n2004-192.index60.1[7875x1,254sp,60Hz,crf3.2,b0w2]
e0030 n2004-128.index60.conf[600x4,11sp,60Hz,crf3.2,b0w2]
e0031 n2004-128.index60.1[7794x1,389sp,60Hz,crf4.2667,b0w2] n2004-128.index60.conf[600x10,33sp,60Hz,crf4.2667,b0w2] n2004-128.index7.5.1[7709x1,662sp,7.5Hz,crf4.2667,b0w2]
e0032 n2004-128.index60.1[7769x1,4731sp,60Hz,crf3.2,b0w2] n2004-128.index60.conf[600x10,335sp,60Hz,crf3.2,b0w2]
e0033 n2004-192.index60.1[7757x1,949sp,60Hz,crf3.2,b0w2] n2004-192.index60.conf[600x10,91sp,60Hz,crf3.2,b0w2] n2004-192.index7.5.conf[4685x1,1611sp,7.5Hz,crf3.2,b0w2]
e0034 n2004-96.index60.1[7718x1,3155sp,60Hz,crf4,b0w2] n2004-96.index60.conf[600x10,258sp,60Hz,crf4,b0w2]
e0035 n2004-32.index60.1[7876x1,1680sp,60Hz,crf3.2,b0w2] n2004-32.index60.conf[600x12,124sp,60Hz,crf3.2,b0w2]
e0036 n2004-64.index60.1[7762x1,414sp,60Hz,crf6.4,b0w2] n2004-64.index60.conf[600x10,33sp,60Hz,crf6.4,b0w2]
e0037 n2004-64.index60.1[7630x1,972sp,60Hz,crf3.2,b0w2] n2004-64.index
[... 146 more lines not kept]
```

```
V2Data9/NatRev/e0037/e0037.edrev3.003.p1.mat {'matfile': ((1,), dtype('<U23')), 'fext': ((1,), dtype('<U16')), 'outpath': ((1,), dtype('<U40')), 'smoothspikes': ((1, 1), dtype('uint8')), 'plxfn': ((0, 0), dtype('uint8')), 'chanid': ((1,), dtype('<U1')), 'unitid': ((1, 1), dtype('uint8')), 'psth': ((8000, 1), dtype('<f8')), 'rnz': ((8000, 1), dtype('uint8')), 'trialcount': ((1, 1), dtype('uint8')), 'freps': ((8000, 1), dtype('uint8')), 'shortstimlist': ((8000, 2), dtype('<u2')), 'kHzdata': ((1, 1), dtype([('resp', 'O'), ('stim', 'O'), ('trialstartidx', 'O')])), 'sid': ((8000, 1), dtype('<u2')), 'ypos': ((8000, 48), dtype('<f8')), 'xpos': ((8000, 48), dtype('<f8')), 'r': ((8000, 48), dtype('<f8')), 'fpath': ((1,), dtype('<U30')), 'refreshperframe': ((1, 1), dtype('uint8')), 'spiketime': ((1276, 2), dtype('<u2')), 'eyepos': ((223970, 4), dtype('<i2')), 'droptime': ((0, 0), dtype('uint8')), 'phototime': ((4619, 2), dtype('<u2')), 'stimtime': ((9151, 4), dtype('<i2')), 'flist': ((1, 8000), dtype('O')), 'h': ((1, 1), dtype([('rawfile', 'O'), ('stim', 'O'), ('pix', 'O'), ('framecount', 'O'), ('acquirelongerthanXms', 'O'), ('useXfixwin', 'O'), ('iscanXpri', 'O'), ('siteXdepth', 'O'), ('Xhost', 'O'), ('siteXwell', 'O'), ('extraXrewardXtimeXms', 'O'), ('owner', 'O'), ('monXvXppd', 'O'), ('bgXbefore', 'O'), ('winXsize', 'O'), ('extraXrewardXrelsize', 'O'), ('eyeXsmooth', 'O'), ('monXdpyh', 'O'), ('minXerr', 'O'), ('minusefulholdXms', 'O'), ('XeyeXxoff', 'O'), ('iti', 'O'), ('monXfps', 'O'), ('fixdurXms', 'O'), ('relrewprob', 'O'), ('spikeXpolarity', 'O'), ('lagcorrected', 'O'), ('monXdpyw', 'O'), ('minreward', 'O'), ('releasebarforXms', 'O'), ('photoXpolarity', 'O'), ('fixXring', 'O'), ('photoXthresh', 'O'), ('usebar', 'O'), ('centerXy', 'O'), ('useXeyespot', 'O'), ('uimax', 'O'), ('nreps', 'O'), ('fixXsize', 'O'), ('moviedir', 'O'), ('saveXchnX1', 'O'), ('spotdimcolor', 'O'), ('bgXduring', 'O'), ('viewdist', 'O'), ('maxrt', 'O'), ('timeout', 'O'), ('indexfile', 'O'), ('refres
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; date -u; cat > r2.py <<'E'
import pickle,io,numpy as np
from scipy.io import loadmat
np.set_printoptions(linewidth=200,precision=3,suppress=True)
o=pickle.load(open('tar9mats.pkl','rb'))
for n in [k for k in o if 'e0039.edrev3.00' in k and 'summ' not in k]:
    m=loadmat(io.BytesIO(o[n]),squeeze_me=True,struct_as_record=False); print(n)
    for k in ('matfile','fext','outpath','smoothspikes','chanid','unitid','trialcount','fpath','refreshperframe'): print(k,m[k],end='; ')
    h=m['h']; print({k:getattr(h,k) for k in h._fieldnames if k in('rawfile','stim','pix','framecount','lagcorrected','eyelag','settletimeXms','fixdurXms','refreshXhz','indexfile','subject','fx','fy','centerXx','centerXy','monXppd','Xwinsize','winXsize','acquirelongerthanXms','cell','siteXwell','XmonXfps','monXfps','nreps','saveXchnX0','eyetracker')})
    r=m['r'];p=m['psth'];f=m['freps'];print(r.shape,p.shape,'r uniq',np.unique(r[~np.isnan(r)])[:8])
    ok=~np.isnan(r); print('mean match',np.nanmax(np.abs(np.nanmean(r,1)-p)), 'freps match',(ok.sum(1)==f).mean(), ok.sum(1)[:30],f[:30])
    for j in range(4):
        a=np.flatnonzero(ok[:,j]); print('trial',j,a[:3],a[-3:],len(a), 'contig',(np.diff(a)==1).all())
    print('sid',m['sid'][:10],'s',m['s'][:3],m['shortstimlist'][:3],m['flist'][:3], 'rnz',m['rnz'][:10])
    print('stimtime',m['stimtime'][:14]); print('spiketime',m['spiketime'][:8]); k=m['kHzdata']; print({q:np.shape(getattr(k,q)) for q in k._fieldnames}); print('photo',m['phototime'][:5])
    print('kHz',[np.asarray(getattr(k,q)).ravel()[:10] for q in k._fieldnames])
o=pickle.load(open('tar18mats.pkl','rb'))
for n in [k for k in o if ('r0358' in k or 'z0111' in k) and 'summ' not in k]:
    m=loadmat(io.BytesIO(o[n]),squeeze_me=True,struct_as_record=False); print(n,{k:np.shape(v) for k,v in m.items() if k[0]!='_'})
E
v/bin/python -I r2.py
```

```
Fri Dec 25 15:15:55 UTC 2026
/tmp/claude-1001/w/r2.py:10: RuntimeWarning: Mean of empty slice
  ok=~np.isnan(r); print('mean match',np.nanmax(np.abs(np.nanmean(r,1)-p)), 'freps match',(ok.sum(1)==f).mean(), ok.sum(1)[:30],f[:30])
V2Data9/NatRev/e0039/e0039.edrev3.001.p1.mat
matfile e0039.edrev3.001.p1.mat; fext e0039.edrev3.001; outpath /auto/data2/archive/ed_data/e2004-03-29/; smoothspikes 0; chanid p; unitid 1; trialcount 72; fpath /auto/sal1/stim/natrev2004/160/; refreshperframe 1; {'rawfile': 'e0039.edrev3.001', 'stim': 'nr', 'pix': 160, 'framecount': 8000, 'acquirelongerthanXms': 100, 'siteXwell': array([], dtype=uint8), 'winXsize': 20, 'monXfps': 60, 'fixdurXms': 3037, 'lagcorrected': 1, 'centerXy': 115, 'nreps': 20, 'indexfile': 'index60.1', 'refreshXhz': 60, 'saveXchnX0': 0, 'eyelag': 0, 'cell': 39, 'Xwinsize': 20, 'subject': 'e', 'fx': -366, 'fy': 0, 'eyetracker': 'EYELINK', 'settletimeXms': 200, 'monXppd': 15.3527, 'centerXx': 627}
(8000, 72) (8000,) r uniq [0. 1. 2. 3. 4. 5.]
mean match 0.0 freps match 0.893375 [2 2 2 2 2 2 2 2 2 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3] [1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1]
trial 0 [0 1 2] [169 170 171] 172 contig True
trial 1 [172 173 174] [288 289 290] 119 contig True
trial 2 [282 283 284] [294 295 318] 15 contig False
trial 3 [310 311 312] [380 381 382] 73 contig True
sid [0 1 2 3 4 5 6 7 8 9] s [[0 1]
 [1 1]
 [2 1]] [[0 1]
 [1 1]
 [2 1]] ['imageX00001Xpgm' 'imageX00002Xpgm' 'imageX00003Xpgm'] rnz [2 2 2 2 2 2 2 2 2 3]
stimtime [[   1 1841   -1    1]
 [   1 1862 7988    0]
 [   1 1867 7989    1]
 [   1 1882 7990    0]
[... 73 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > c.py <<'E'
import json,collections
rows=json.load(open('sum2.json')); g=collections.defaultdict(lambda:[0,0,0,0]); 
R=collections.defaultdict(list)
for n,r in rows:
    f=r['stimfile']; c=r['cellid']; hz=float(r['stimspeedid']); conf='conf' in f
    if hz==60: g[c][1 if conf else 0]+= r['repcount'] if conf else r['resplen']
    else: g[c][3 if conf else 2]+=1
    R[(c,f)].append((r['respfile'],r['resplen'],r['repcount'],r['spikes'],r['rawid'],r['singleid'],r['singlerawid']))
a=[c for c in g if g[c][0]>0]; print('60Hz est',len(a)); print('60Hz est+conf',len([c for c in a if g[c][1]>0]), 'conf rep>=10', len([c for c in a if g[c][1]>=10]))
print('no60',[c for c in g if g[c][0]==0]); print('60 noconf',[(c,g[c]) for c in a if g[c][1]==0])
for k,v in R.items():
    if len(v)>1: print(k,v)
q=collections.Counter(r['respfile'].split('.')[-2] for _,r in rows if r['respfile'].endswith('mat')); print(q)
print([r['respfile'] for _,r in rows if not r['respfile'].endswith('p1.mat')])
s=collections.defaultdict(set)
for _,r in rows: s[r['cellid']].add(r['singleid'])
print([(c,v) for c,v in s.items() if len(v)>1])
E
v/bin/python -I c.py
```

```
60Hz est 115
60Hz est+conf 82 conf rep>=10 58
no60 ['e0030', 'e0116', 'e0112', 'e0115', 'e0119', 'e0122', 'e0132', 'e0131', 'e0129', 'e0125', 'e0128', 'r0187A', 'r0336', 'r0340']
60 noconf [('e0029', [7875, 0, 0, 0]), ('e0063', [7571, 0, 0, 0]), ('e0052', [4188, 0, 0, 0]), ('e0056', [2320, 0, 0, 0]), ('e0067', [7407, 0, 0, 0]), ('e0068', [6975, 0, 0, 0]), ('e0087', [6963, 0, 0, 0]), ('e0091', [7832, 0, 0, 0]), ('e0090', [5286, 0, 0, 0]), ('e0101', [1693, 0, 0, 0]), ('e0113', [6471, 0, 1, 2]), ('e0120', [7987, 0, 1, 2]), ('m0255', [17817, 0, 0, 0]), ('m0257', [35634, 0, 0, 0]), ('m0260', [35634, 0, 0, 0]), ('m0259', [17817, 0, 0, 0]), ('r0232B', [29554, 0, 0, 0]), ('r0230B', [17665, 0, 0, 0]), ('r0315', [13258, 0, 0, 0]), ('r0313', [11141, 0, 0, 0]), ('r0230C', [17665, 0, 0, 0]), ('r0228C', [29554, 0, 1, 0]), ('r0229B', [17693, 0, 1, 0]), ('r0317', [17564, 0, 0, 0]), ('r0332', [17195, 0, 0, 0]), ('r0318', [17864, 0, 0, 0]), ('r0337', [34645, 0, 0, 0]), ('r0329', [17234, 0, 0, 0]), ('z0118', [5339, 0, 0, 0]), ('e0049', [5087, 0, 0, 0]), ('r0353', [19568, 0, 0, 0]), ('r0352', [33877, 0, 0, 0]), ('r0349', [8225, 0, 0, 0])]
('e0073', 'natrev2004-64.index60.1.pixel.imsm') [('e0073.edrev3.007.p1.mat', 1006, 1, 174, 3311, 882, 4208), ('e0073.edrev3.001.p1.mat', 7780, 1, 2531, 3305, 882, 4202)]
('e0083', 'natrev2004-256.index60.1.pixel.imsm') [('e0083.edrev3.005.p1.mat', 7666, 1, 4368, 3366, 892, 4263), ('e0083.edrev3.003.p1.mat', 259, 1, 170, 3364, 892, 4261)]
('e0107', 'natrev2005-192.index60.conf.pixel.imsm') [('e0107.edrev3.011.p1.mat', 600, 9, 512, 3506, 935, 4398), ('e0107.edrev3.006.p1.mat', 600, 10, 427, 3501, 935, 4393)]
('e0109', 'natrev2005-192.index15.conf.pixel.imsm') [('e0109.edrev3.011.p1.mat', 600, 10, 354, 3536, 937, 4428), ('e0109.edrev3.003.p1.mat', 600, 8, 300, 3528, 937, 4420)]
('e0110', 'natrev2005-192.index15.1.pixel.imsm') [('e0110.edrev3.009.p1.mat', 7947, 1, 7181, 3549, 938, 4441), ('e0110.edrev3.003.p1.mat', 7875, 1, 4810, 3543, 938, 4435)]
('e0110
[... 21 more lines not kept]
```

**Agent calls WebSearch**

```json
{
 "query": "Willmore Prenger Wu Gallant 2008 \"Berkeley wavelet transform\" biologically inspired orthogonal wavelet transform mother wavelets 3x3 piecewise constant definition odd even orientation PMC"
}
```

**Agent calls WebSearch**

```json
{
 "query": "David Gallant 2005 \"Predicting neuronal responses during natural vision\" explainable variance validation noise correlation repeats formula fraction of explainable variance"
}
```

Result: the fetched text is not kept.

Result: the fetched text is not kept.

**Agent calls WebFetch**

```json
{
 "url": "https://www.mathworks.com/matlabcentral/fileexchange/19860-berkeley-wavelet-transform",
 "prompt": "Give any definition of the Berkeley wavelet transform mother wavelets, the code content (bwt.m), image size constraints and the coefficient ordering."
}
```

**Agent calls WebFetch**

```json
{
 "url": "https://hearingbrain.org/pdf/david_hayden_gallant_jneurophys2006.pdf",
 "prompt": "Quote exactly the passages on how prediction accuracy / explainable variance / validation noise ceiling was computed, with equations, including any citing David and Gallant 2005."
}
```

**Agent calls WebFetch**

```json
{
 "url": "https://hearingbrain.org/pdf/wu_david_gallant_annrev_2006.pdf",
 "prompt": "Quote exactly the passages defining explainable variance and how to estimate the noise ceiling from repeated trials (equations included), citing David & Gallant 2005."
}
```

**Agent calls WebFetch**

```json
{
 "url": "https://hearingbrain.org/publications",
 "prompt": "List the URL of the PDF for David and Gallant 2005 \"Predicting neuronal responses during natural vision\" (Network)."
}
```

Result: the fetched text is not kept.

Result: the fetched text is not kept.

Result: the fetched text is not kept.

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/w; date -u; uv pip install -q --python v/bin/python pypdf 2>&1|tail -1
cat > pdf.py <<'E'
import sys,re,pypdf
for f in sys.argv[1:]:
    t='\n'.join(p.extract_text() for p in pypdf.PdfReader(f).pages); print('#####',f,len(t))
    last=-1000
    for m in re.finditer(r'(?i)explainable|noise ceiling|David and Gallant\s+2005|validation noise|David & Gallant 2005',t):
        if m.start()>last+900: print('...',t[max(0,m.start()-500):m.start()+900].replace('\n',' ')); last=m.start()
E
D=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/a8b3eea7-c9b2-4866-9b69-24eb29465d0d/tool-results
v/bin/python -I pdf.py $D/webfetch-*.pdf | head -c 14000
for u in https://hearingbrain.org/pdf/david_gallant_network_2005.pdf https://hearingbrain.org/pdf/david_gallant_network2005.pdf https://hearingbrain.org/docs/david_gallant_network_2005.pdf https://hearingbrain.org/ ; do curl -sL -m 20 -o x.bin -w "$u %{http_code} %{content_type} %{size_download}\n" $u; done; grep -oi 'href="[^"]*2005[^"]*"' x.bin | head
```

**Agent calls Bash**

```bash
curl -sL -m 30 -A "generic-client" "https://www.mathworks.com/matlabcentral/mlc-downloads/downloads/submissions/19860/versions/2/download/zip" -o $TMPDIR/w/bwt.zip -w "%{http_code} %{content_type} %{size_download}\n"; curl -sL -m 30 "https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=%22Berkeley%20wavelet%20transform%22&format=json&pageSize=25" | python3 -c "
import json,sys
for r in json.load(sys.stdin)['resultList']['result']: print(r.get('pmcid'),r.get('isOpenAccess'),r.get('pubYear'),r['title'][:100])"
```

```
Fri Dec 25 15:17:46 UTC 2026
##### /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/a8b3eea7-c9b2-4866-9b69-24eb29465d0d/tool-results/webfetch-1798211852809-guy9dp.pdf 91905
... ct. J Neurophysiol 96: 3492–3505, 2006. First published September 20, 2006; doi:10.1152/jn.00575.2006. 3492 0022-3077/06 $8.00 Copyright © 2006 The American Physiological Society www.jn.org  on March 13, 2007 jn.physiology.org Downloaded from  To determine whether the SRF provides an effective general description of shape selectivity in V4, we recorded the re- sponses of single V4 neurons to a large set of natural images and estimated the SRF of each neuron using linearized reverse correlation (David and Gallant 2005; Theunissen et al. 2001; Wu et al. 2006). We then used the SRFs to predict how each neuron would respond to stimuli used in the studies described above (i.e., Cartesian and non-Cartesian gratings and curved- contour elements). Across the entire set of V4 SRFs, we observed a pattern of selectivity for non-Cartesian gratings and curved contours consistent with the conclusions of experiments using synthetic stimulus sets. Inspection of estimated SRFs revealed mechanisms that may underlie this selectivity for complex features. We performed a similar analysis using primary visual cortex (V1) neurons. Neurons in V1 have consistently simpler spectral tuning and are selective for Car- tesian gratings rather than for the other stimulus classes. Therefore the tuning we observe in area V4 is an emergent property of the extrastriate cortical network. METHODS Neurophysiological
... e used to characterize V4 neurons because these cells show nonlinear position invariance and visual selectivity does not depend on the precise position of the stimulus in the receptive ﬁeld (Desimone and Schein 1987; Gallant et al. 1996). To account for position invariance in V4 we used a nonlinear Fourier power model. According to this model the response of a neuron is a weighted su
[... 15 more lines not kept]
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/w; date -u; mkdir -p bw; cd bw; python3 -I -m zipfile -e ../bwt.zip . ; find . -type f | head -30; for f in $(find . -name "*.m"); do echo "== $f"; cat "$f"; done | head -330; find . -iname "*licen*" -exec cat {} \;
```

```
Fri Dec 25 15:17:54 UTC 2026
./bwt/bwt.m
./bwt/bwt_onelevel.m
./bwt/bwtrecon.m
./bwt/ibwt.m
./bwt/bwt_test.m
./bwt/makebw.m
./bwt/ibwt_onelevel.m
./bwt/bwtfilter.m
./license.txt
== ./bwt/bwt.m
function decomp = bwt(im)
% function decomp = bwt(im)
%
% BWT decomposition
% Version 1.2
%
% Arguments:
%  im: A square image; side length must be a power of 3
%
[... 345 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > pdf2.py <<'E'
import re,pypdf
D='/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/a8b3eea7-c9b2-4866-9b69-24eb29465d0d/tool-results/webfetch-1798211853567-935ol6.pdf'
t='\n'.join(p.extract_text() for p in pypdf.PdfReader(D).pages).replace('\n',' ')
i=t.find('As long as the validation data set is independent'); print(t[i-200:i+6500])
E
v/bin/python -I pdf2.py; for i in PMC5464375; do curl -sL -m 30 -A "Mozilla/5.0" https://pmc.ncbi.nlm.nih.gov/articles/$i/ -o $i.html -w "%{http_code} %{size_download}\n"; python3 -c "
import re,html;t=html.unescape(re.sub('<[^>]+>',' ',open('$i.html').read()));t=re.sub(r'\s+',' ',t)
for m in re.finditer('mother wavelet|scale level|V2',t): print('>>',t[max(0,m.start()-150):m.start()+300])" | head -30; done
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/w/bw/bwt; for f in makebw bwtfilter; do echo == $f; grep -v '^%' $f.m; grep -n "0 \|deg\|phase" $f.m|head -20; done; grep -v "^%" bwt_test.m
sed -n 140,400p /dev/null; cd ~/work/encore-registry/encore-registry; sed -n 250,438p paper/10.1523-jneurosci.4099-09.2010.txt | grep -v '^$' | cut -c1-2500 | head -90
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/w; date -u; cat > r3.py <<'E'
import json,fsspec,zipfile,io,numpy as np,collections
from scipy.io import loadmat
from concurrent.futures import ThreadPoolExecutor
d=json.load(open('ls.json')); B='https://crcnsarchive.s3-us-west-2.amazonaws.com/'
rows=json.load(open('sum2.json')); want={r['respfile']:r for n,r in rows if float(r['stimspeedid'])==60}
def f(u):
    z=zipfile.ZipFile(fsspec.open(B+u,block_size=2**20).open()); o=[]
    for n,s,_,c in d[u]:
        b=n.split('/')[-1]
        if '/NatRev/' in n and b in want and b[0] in 'mrR':
            raw=z.read(n)
            try: m=loadmat(io.BytesIO(raw),squeeze_me=True,struct_as_record=False)
            except Exception as e: o.append((b,repr(e)[:100],raw[:100])); continue
            r=want[b]; v=m.get('r'); p=m.get(r['respvarname'] or 'psth')
            h=m.get('h'); 
            o.append((b,r['resplen'],r['repcount'],r['spikes'],r['respvarname'],{k:np.shape(x) for k,x in m.items() if k in('psth','r','freps','s','spiketime')},np.unique(p[~np.isnan(p)])[:5] if p is not None else list(m)[:20], np.isnan(p).mean() if p is not None else '', (p<0).sum() if p is not None else '', getattr(h,'lagcorrected',None), getattr(h,'settletimeXms',None)))
    return o
L=[u for u in d if u.startswith('v2-1/V2') and any('/NatRev/' in x[0] for x in d[u])]
for o in ThreadPoolExecutor(6).map(f,L):
    for x in o: print(*x)
E
v/bin/python -I r3.py; date -u
```

```
Fri Dec 25 15:18:25 UTC 2026
m0255.mac_review.000.mat 17817 1 739 psth {'psth': (17817,), 'freps': (9000,), 'r': (17817, 130), 'spiketime': (1128, 2), 's': (9000, 2)} [0.         0.33333333 0.5        1.         2.        ] 0.10686423079081776 0 1 None
m0257.mac_review.003.mat 17817 1 2484 psth {'psth': (17817,), 'freps': (9000,), 'r': (17817, 68), 'spiketime': (3840, 2), 's': (9000, 2)} [0.  0.5 1.  2.  3. ] 0.3541000168378515 0 1 None
m0257.mac_review.002.mat 17817 1 5028 psth {'psth': (17817,), 'freps': (9000,), 'r': (17817, 57), 'spiketime': (7074, 2), 's': (9000, 2)} [0.  0.5 1.  2.  3. ] 0.4159510579783353 0 1 None
m0260.mac_review.000.mat 17817 1 7520 psth {'psth': (17817,), 'freps': (9000,), 'r': (17817, 95), 'spiketime': (10862, 2), 's': (9000, 2)} [0.         0.33333333 0.5        0.66666667 1.        ] 0.19599259134534433 0 1 None
m0260.mac_review.001.mat 17817 1 632 psth {'psth': (17817,), 'freps': (9000,), 'r': (17817, 31), 'spiketime': (1091, 2), 's': (9000, 2)} [0.  0.5 1.  2.  3. ] 0.7678060279508335 0 1 None
m0259.mac_review.000.mat 17817 1 4829 psth {'psth': (17817,), 'freps': (9000,), 'r': (17817, 153), 'spiketime': (11016, 2), 's': (9000, 2)} [0.         0.33333333 0.5        0.66666667 1.        ] 0.07711735982488635 0 1 None
R232B.reese_review.010.mat 5961 1 2256 psth {'psth': (5961,), 'freps': (3000,), 'r': (5961, 28), 'spiketime': (2905, 2), 's': (3000, 2)} [0.         0.33333333 0.5        0.66666667 1.        ] 0.007045797684952189 0 1 None
R232B.reese_review.005.mat 5843 1 2685 psth {'psth': (5843,), 'freps': (3000,), 'r': (5843, 32), 'spiketime': (3444, 2), 's': (3000, 2)} [0.         0.33333333 0.5        0.66666667 1.        ] 0.01848365565634092 0 1 None
R232B.reese_review.009.mat 5928 1 1972 psth {'psth': (5928,), 'freps': (3000,), 'r': (5928, 24), 'spiketime': (2392, 2), 's': (3000, 2)} [0.  0.5 1.  1.5 2. ] 0.020411605937921726 0 1 None
R232B.reese_review.004.mat 5925 1 2686 psth {'psth': (5925,), 'freps': (3000,), 'r': (5925, 26), 
[... 42 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > im.py <<'E'
import fsspec,zipfile,json,numpy as np
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
d=json.load(open('ls.json')); B='https://crcnsarchive.s3-us-west-2.amazonaws.com/'
def head(name,nb):
    for u in d:
        for n,*_ in d[u]:
            if n.endswith('/'+name): 
                return zipfile.ZipFile(fsspec.open(B+u,block_size=2**20).open()).open(n).read(nb)
L=['natrev2004-256.index60.1.pixel.imsm','natrev2004-256.index60.conf.pixel.imsm','natrev-128.index60.1.pixel.imsm','natrev_128_1.indexfast.pixel.imsm','natrev2005-192.index60.1.pixel.imsm','natrev-apr-96.index60.1.pixel.imsm','natrev_100_1.indexfast.pixel.imsm','natrev2004-64.index60.1.pixel.imsm']
fig,ax=plt.subplots(len(L),6,figsize=(12,2*len(L)))
for i,n in enumerate(L):
    b=head(n,24+65536*12); h=np.frombuffer(b[:24],'<u4'); print(n,h, end=' ')
    S=int(h[4]) if h[1] in(3,4,5) else int(np.sqrt(h[1])); off=16+4*h[3] if h[1] in(3,4,5) else 8
    if h[1]==3 and False: pass
    N=(len(b)-off)//(S*S); a=np.frombuffer(b[off:off+N*S*S],np.uint8).reshape(N,S,S); print(S,off,N,'corner',a[:4,0,0],'mean',a.mean(),a.min(),a.max(),'same as prev',[(a[k]==a[k-1]).all() for k in range(1,min(N,12))])
    for k in range(6):
        if k<N: ax[i,k].imshow(a[k].T,cmap='gray',vmin=0,vmax=255)
        ax[i,k].axis('off')
plt.tight_layout(); plt.savefig('im.png',dpi=60)
E
v/bin/python -I im.py; echo $TMPDIR
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/im.png"
}
```

```
natrev2004-256.index60.1.pixel.imsm [   0    3 8000    2  256  256] 256 24 12 corner [73 73 73 73] mean 81.02310307820638 17 255 same as prev [np.False_, np.False_, np.False_, np.False_, np.False_, np.False_, np.False_, np.False_, np.False_, np.False_, np.False_]
natrev2004-256.index60.conf.pixel.imsm [  0   3 600   2 256 256] 256 24 12 corner [73 73 73 73] mean 82.28864415486653 17 255 same as prev [np.False_, np.False_, np.False_, np.False_, np.False_, np.False_, np.False_, np.False_, np.False_, np.False_, np.False_]
natrev-128.index60.1.pixel.imsm [    0     3 18000     2   128   128] 128 24 48 corner [46 46 46 46] mean 47.95867665608724 1 255 same as prev [np.False_, np.False_, np.False_, np.False_, np.False_, np.False_, np.False_, np.False_, np.False_, np.False_, np.False_]
natrev_128_1.indexfast.pixel.imsm [    0     3 17817     2   128   128] 128 24 48 corner [113 113 113 113] mean 112.784486134847 0 255 same as prev [np.True_, np.False_, np.True_, np.False_, np.False_, np.True_, np.False_, np.False_, np.False_, np.True_, np.False_]
natrev2005-192.index60.1.pixel.imsm [   0    3 8000    2  192  192] 192 24 21 corner [73 73 73 73] mean 68.45804656498017 17 255 same as prev [np.False_, np.False_, np.False_, np.False_, np.False_, np.False_, np.False_, np.False_, np.False_, np.False_, np.False_]
natrev-apr-96.index60.1.pixel.imsm [    0     3 18000     2    96    96] 96 24 85 corner [46 46 46 46] mean 51.67363025939542 0 255 same as prev [np.False_, np.False_, np.False_, np.False_, np.False_, np.False_, np.False_, np.False_, np.False_, np.False_, np.False_]
natrev_100_1.indexfast.pixel.imsm [   0    3 5925    2  101  101] 101 24 77 corner [113 113 113 113] mean 114.47178848012099 5 255 same as prev [np.True_, np.False_, np.True_, np.True_, np.False_, np.True_, np.False_, np.False_, np.False_, np.True_, np.False_]
natrev2004-64.index60.1.pixel.imsm [   0    3 8000    2   64   64] 64 24 192 corner [73 73 73 73] mean 73.19595718383789 17 255 same as prev [np.False_,
[... 2 more lines not kept]
```

Result: no output.

**Agent calls Bash**

```bash
mkdir -p ~/work/encore-registry/encore-registry/entries/willmore-2010 && cd ~/work/encore-registry/encore-registry/entries/willmore-2010 && cat > v2data.py <<'E'
"""Load the V2 recordings of CRCNS data set v2-1 and reduce their stimuli, for Willmore et al. (2010).

Everything is streamed from the public bucket of the CRCNS archive. The 18 zip files are opened in place
and only the members needed are read. V2Data09 and V2Data18 are tar.gz files, which have no index, so
they are read as a stream from start to end, once for the response files and once for the stimuli. No
file is written to disk; each stimulus movie is reduced to 27 x 27 pixels as it is read.

Where the choices come from (the paper is Willmore, Prenger and Gallant 2010; "criterion" and P1 to P6
are in claims/willmore-2010.yaml):
- Runs: natural image sequences ("NatRev") whose image changes in every 16.7 ms frame (Methods, Data
  collection). These are the movies named index60. The 9 cells with only "indexfast" movies hold each
  image for several frames, and other cells have only 15, 7.5, 30 or 72 Hz movies; they are left out.
- Region: P1 (a), the square of 3 x 3 CRF diameters centred on the image, cropped where the image is
  larger and padded with the image's gray background where it is smaller; P1 (b), the whole image.
- Resampling to 27 x 27: area averaging, a standard choice; the paper does not describe it.
- Pixel order: MATLAB column order (the data set's loadimfile.m), checked by eye: skies are at the top.
"""
import collections
import io
import json
import re
import tarfile
import zipfile
import zlib
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor

import fsspec
import numpy as np
import requests
from scipy.io import loadmat

BUCKET = "https://crcnsarchive.s3-us-west-2.amazonaws.com/"
TARS = (9, 18)
ZIPS = [i for i in range(1, 21) if i not in TARS]
SIDE = 27  # 729 coefficients (Methods, STRF estimation) are a 27 x 27 grid
NAT60 = re.compile(r"natrev.*\.index60\.(\d|conf)\.pixel\.imsm$")


def url(i):
    return f"{BUCKET}v2-1/V2Data{i:02d}." + ("tar.gz" if i in TARS else "zip")


def open_zip(u, block=2**20):
    return zipfile.ZipFile(fsspec.open(u, block_size=block).open())


def open_tar(i):
    r = requests.get(url(i), stream=True, timeout=120)
    r.raise_for_status()
    return tarfile.open(fileobj=r.raw, mode="r|gz", bufsize=2**20)


def _plain(v):
    if hasattr(v, "_fieldnames"):
        return {k: _plain(getattr(v, k)) for k in v._fieldnames}
    if isinstance(v, np.ndarray) and v.dtype == object:
        return [_plain(x) for x in v.ravel()]
    return v


def read_summary(raw):
    """The rows of a summary file, one per response file."""
    v = _plain(loadmat(io.BytesIO(raw), squeeze_me=True, struct_as_record=False)["celldata"])
    return v if isinstance(v, list) else [v]


def read_response(raw, trials=False):
    """PSTH (spikes per 16.7 ms frame), presentations per frame and header of one response file."""
    m = loadmat(io.BytesIO(raw), squeeze_me=True, struct_as_record=False,
                variable_names=["psth", "r", "h"])
    r = np.asarray(m["r"], float)
    n = (~np.isnan(r)).sum(1)
    out = dict(psth=np.asarray(m["psth"], np.float32), n=n.astype(np.int16), trials=r.shape[1],
               psth_is_mean=float(np.nanmax(np.abs(np.nansum(r, 1)[n > 0] / n[n > 0] - m["psth"][n > 0]))))
    h = m["h"]
    for k in ("subject", "settletimeXms", "lagcorrected", "refreshXhz", "monXppd", "fx", "fy", "centerXx", "centerXy"):
        out[k] = _plain(getattr(h, k, None))
    if trials:
        out["r"] = r.astype(np.float32)
    return out


def list_zip(i):
    return [(i, x.filename, x.file_size, x.CRC) for x in open_zip(url(i)).infolist()
            if not x.is_dir()]


def _mats_zip(i):
    z, out = open_zip(url(i)), {}
    for x in z.infolist():
        if "/NatRev/" in x.filename and x.filename.endswith((".mat", ".neg_flag")):
            out[x.filename] = z.read(x)
    return i, out, []


def _mats_tar(i):
    out, movies = {}, []
    with open_tar(i) as t:
        for m in t:
            if m.isfile() and m.name.endswith(".mat"):
                out[m.name] = t.extractfile(m).read()
            elif m.isfile():
                movies.append((i, m.name, m.size, None))
    return i, out, movies


def _digest(args):
    i, out, movies = args
    rows, resp = [], {}
    for n, raw in out.items():
        if "summary" in n:
            rows += [dict(r, archive=i) for r in read_summary(raw)]
    for r in rows:
        name = next(n for n in out if n.split("/")[-1] == r["respfile"])
        if NAT60.search(r["stimfile"]):
            resp[r["respfile"]] = read_response(out[name], trials="conf" in r["stimfile"])
            resp[r["respfile"]]["crc"] = zlib.crc32(out[name])
    return rows, resp, movies


def _load_one(i):
    return _digest(_mats_tar(i) if i in TARS else _mats_zip(i))


def load_responses(workers=4):
    """Summary rows of every NatRev run, the responses of the 60 Hz runs, and the list of movies."""
    nat = [i for i in ZIPS if i >= 7]
    with ThreadPoolExecutor(8) as ex:
        files = sum(ex.map(list_zip, ZIPS), [])
    rows, resp = [], {}
    with ProcessPoolExecutor(workers) as ex:
        for a, b, c in ex.map(_load_one, list(TARS) + nat[::-1]):
            rows += a
            resp.update(b)
            files += c
    return rows, resp, files


def bins(side, crf):
    """27 x side weights of area averaging over 3 CRF diameters (crf: image size in CRF diameters);
    the part of a bin outside the image is returned as the weight of the gray background."""
    width = side if crf is None else 3 * side / crf
    e = side / 2 + width * (np.arange(SIDE + 1) / SIDE - 0.5)
    lo = np.maximum(e[:-1, None], np.arange(side)[None])
    hi = np.minimum(e[1:, None], np.arange(1, side + 1)[None])
    return (np.clip(hi - lo, 0, None) / (width / SIDE)).astype(np.float32)


def reduce_movie(f, crfs, chunk=400):
    """Movie to 27 x 27 images (y, x), one array per CRF ratio, with each frame's pixel mean and SD."""
    h = np.frombuffer(f.read(24), "<u4")
    if h[0] != 0 or h[1] != 3 or h[3] != 2:
        raise ValueError(f"unexpected movie header {h}")
    n, side = int(h[2]), int(h[4])
    ws = {c: bins(side, c) for c in crfs}
    out = {c: np.empty((n, SIDE, SIDE), np.float16) for c in crfs}
    mean, sd, same, k = np.empty(n, np.float32), np.empty(n, np.float32), 0, 0
    gray = last = None
    while k < n:
        raw = f.read(min(chunk, n - k) * side * side)
        a = np.frombuffer(raw, np.uint8)
        a = a[: len(a) // (side * side) * side * side].reshape(-1, side, side)
        if len(a) == 0:  # the movie is cut short in the archive
            break
        if gray is None:
            gray = float(a[0, 0, 0])
        same += int((a[1:, ::7, ::7] == a[:-1, ::7, ::7]).all((1, 2)).sum())
        x = a.astype(np.float32).transpose(0, 2, 1)  # column order: the second index is x
        mean[k:k + len(a)], sd[k:k + len(a)] = x.mean((1, 2)), x.std((1, 2))
        for c, w in ws.items():
            out[c][k:k + len(a)] = (w @ (x - gray)) @ w.T
        k += len(a)
    return dict(img={c: v[:k] for c, v in out.items()}, mean=mean[:k] - gray, sd=sd[:k], gray=gray,
                frames=n, read=k, repeats=same, side=side)


def _movies_zip(args):
    i, todo = args
    z = open_zip(url(i), 2**22)
    return {name: reduce_movie(z.open(path), c) for name, path, c in todo}


def _movies_tar(args):
    i, todo = args
    want, out = {path: (name, c) for name, path, c in todo}, {}
    with open_tar(i) as t:
        for m in t:
            if m.name in want:
                name, c = want[m.name]
                out[name] = reduce_movie(t.extractfile(m), c)
                if len(out) == len(want):
                    break
    return out


def _movies(a):
    return _movies_tar(a) if a[0] in TARS else _movies_zip(a)


def load_movies(runs, files, workers=4):
    """Each 60 Hz movie once, reduced for the CRF ratios of the cells that saw it (None: whole image)."""
    crfs = collections.defaultdict(lambda: {None})
    for r in runs:
        crfs[r["stimfile"]].add(float(r["stimfilecrf"]))
    where = {}
    for i, path, size, crc in sorted(files, key=lambda x: (x[0] in TARS, x[1])):
        name = path.split("/")[-1]
        if "/NatRev/" in path and name in crfs and name not in where:
            where[name] = (i, path, size)
    jobs = collections.defaultdict(list)
    for name, (i, path, size) in where.items():
        jobs[i if i in TARS else (i, name)].append((name, path, sorted(crfs[name], key=lambda c: c or 0)))
    size = {k: sum(where[n][2] for n, _, _ in v) for k, v in jobs.items()}
    order = sorted(jobs, key=lambda k: (k not in TARS, -size[k]))
    out = {}
    with ProcessPoolExecutor(workers) as ex:
        for part in ex.map(_movies, [(k if k in TARS else k[0], jobs[k]) for k in order]):
            out.update(part)
    return out
E
cat > $TMPDIR/w/dev.py <<'E'
import sys,time,pickle,os
sys.path.insert(0,os.environ['ENT']); import v2data as v, numpy as np
if __name__=='__main__':
    t=time.time(); rows,resp,files=v.load_responses(); print(len(rows),len(resp),len(files),time.time()-t,flush=True)
    runs=[r for r in rows if v.NAT60.search(r['stimfile'])]; print(len(runs),len({r['cellid'] for r in runs}))
    pickle.dump((rows,resp,files),open('resp.pkl','wb'))
    t=time.time(); mv=v.load_movies(runs,files); print(len(mv),time.time()-t, sum(a.nbytes for m in mv.values() for a in m['img'].values())/1e9)
    pickle.dump(mv,open('mov.pkl','wb'),protocol=5)
    for n,m in sorted(mv.items()): print(n,m['side'],m['frames'],m['read'],m['repeats'],m['gray'],[None if c is None else round(c,2) for c in m['img']])
E
cd $TMPDIR/w; uv pip install -q --python v/bin/python pandas; time ENT=$OLDPWD v/bin/python -P dev.py; date -u
```

```
326 228 1114 130.23472595214844
228 107
67 806.5202231407166 2.6421876
natrev-128.index60.1.pixel.imsm 128 18000 18000 1 46.0 [None, 2.91, 3.05, 3.2, 3.37, 3.56, 4.0, 4.41]
natrev-128.index60.2.pixel.imsm 128 18000 18000 0 46.0 [None, 2.91, 3.56]
natrev-128.index60.conf.pixel.imsm 128 600 600 0 46.0 [None, 3.05, 4.41]
natrev-192.index60.1.pixel.imsm 192 18000 18000 0 46.0 [None, 3.69]
natrev-64.index60.1.pixel.imsm 64 18000 18000 5 46.0 [None, 0.93]
natrev-64.index60.2.pixel.imsm 64 18000 18000 5 46.0 [None, 0.93]
natrev-64.index60.3.pixel.imsm 64 18000 18000 9 46.0 [None, 0.93]
natrev-64.index60.conf.pixel.imsm 64 600 600 0 46.0 [None, 0.93]
natrev-96.index60.1.pixel.imsm 96 18000 18000 1 46.0 [None, 1.92]
natrev-96.index60.2.pixel.imsm 96 18000 18000 1 46.0 [None, 1.92]
natrev-apr-128.index60.1.pixel.imsm 128 18000 18000 0 46.0 [None, 4.0]
natrev-apr-128.index60.2.pixel.imsm 128 18000 18000 0 46.0 [None, 4.0]
natrev-apr-128.index60.conf.pixel.imsm 128 600 600 0 46.0 [None, 4.0]
natrev-apr-160.index60.1.pixel.imsm 160 18000 18000 0 46.0 [None, 2.29, 2.67, 4.0]
natrev-apr-160.index60.2.pixel.imsm 160 18000 18000 0 46.0 [None, 2.29, 2.67, 4.0]
natrev-apr-160.index60.3.pixel.imsm 160 18000 18000 0 46.0 [None, 2.29]
natrev-apr-160.index60.4.pixel.imsm 160 18000 18000 0 46.0 [None, 2.29]
[... 56 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry/entries/willmore-2010 && cat > strf.py <<'E'
"""The rectified BWT STRF of Willmore et al. (2010), its alternatives, and L2Boost.

Sources ("Methods" and "Results" are the paper's; "P1" to "P6" are the open details listed in
claims/willmore-2010.yaml):
- BWT: the triadic wavelets of Willmore et al. (2008), which the paper cites (Results, Wavelet STRFs).
  Their nine 3 x 3 filters are taken from makebw.m of the first author's code
  (MATLAB File Exchange 19860, version 1.1.0). 0 degrees is vertical structure.
- Rectification into positive and negative parts, standardized means and SDs: Methods, STRF estimation.
- Ten lags, 0 to 9 frames: P2 (a). Eleven lags: P2 (b).
- L2Boost: step of 1% of the SD of the PSTH, one coefficient per iteration, largest absolute
  gradient of the mean-square error (Methods, Boosting).
- Early stopping on a first reserved 10%, a second reserved 10% for testing (Methods, Boosting).
"""
import numpy as np

STEP = 0.01  # Methods, Boosting: "1% of the SD of the neuronal PSTH"
PATIENCE = 200  # iterations without a better prediction before the search for the best one ends (assumption)

_C, _D = np.array([1., 1, 1]), np.array([-1., 0, 1])
_E = np.array([-1., 2, -1])
MOTHER = {  # (orientation in degrees, phase): filter indexed [y, x]
    (0, "odd"): np.outer(_C, _D), (0, "even"): np.outer(_C, _E),
    (90, "odd"): np.outer(_D, _C), (90, "even"): np.outer(_E, _C),
    (45, "odd"): np.array([[-1., 1, 0], [1, 0, -1], [0, -1, 1]]),
    (45, "even"): np.array([[-1., -1, 2], [-1, 2, -1], [2, -1, -1]]),
    (135, "odd"): np.array([[0., -1, 1], [1, 0, -1], [-1, 1, 0]]),
    (135, "even"): np.array([[2., -1, -1], [-1, 2, -1], [-1, -1, 2]]),
}


def bwt_basis():
    """The 729 x 729 orthonormal transform and, per row, its scale (1 = coarsest, 3 = finest),
    orientation, phase and whether it lies in the CRF: the central square at scale level 2
    (Figure 6 legend). The last row is the constant term (scale 0, orientation -1)."""
    rows, meta = [], []
    for level, size in ((1, 27), (2, 9), (3, 3)):
        n = 27 // size
        for (ori, ph), m in MOTHER.items():
            f = np.kron(m, np.ones((size // 3, size // 3)))
            f /= np.sqrt((f ** 2).sum())
            for iy in range(n):
                for ix in range(n):
                    w = np.zeros((27, 27))
                    w[iy * size:(iy + 1) * size, ix * size:(ix + 1) * size] = f
                    cy, cx = (iy + .5) * size, (ix + .5) * size
                    rows.append(w.ravel())
                    meta.append((level, ori, ph == "even", 9 < cy < 18 and 9 < cx < 18, iy, ix))
    rows.append(np.full(729, 1 / 27))
    meta.append((0, -1, False, True, 0, 0))
    m = np.array(meta)
    return np.array(rows, np.float32), dict(scale=m[:, 0], ori=m[:, 1], even=m[:, 2] > 0,
                                             crf=m[:, 3] > 0, iy=m[:, 4], ix=m[:, 5])


BWT, META = bwt_basis()


def rectify(w):
    """Positive parts, then negative parts."""
    return np.concatenate([np.maximum(w, 0), np.maximum(-w, 0)], 1)


class Cell:
    """The runs of one neuron laid end to end, with the frames a fit may use."""

    def __init__(self, runs, nlag=10):
        self.nlag = nlag
        self.y = np.concatenate([r["psth"] for r in runs]).astype(np.float32)
        ok = []
        for r in runs:
            v = r["n"] > 0
            v[:10] = False  # no history before the start of a movie (kept the same for 10 and 11 lags)
            ok.append(v)
        self.ok = np.concatenate(ok) & np.isfinite(self.y)
        self.t = np.flatnonzero(self.ok)

    def split(self, how="blocks", rng=None):
        """Train, stop and test frames. P3 (a): contiguous tenths, the last two reserved (which tenths is
        a standard choice); P3 (b): frames drawn at random."""
        t = self.t if how == "blocks" else rng.permutation(self.t)
        k = len(t) // 10
        return np.sort(t[:-2 * k]), np.sort(t[-2 * k:-k]), np.sort(t[-k:])


def standardize(X, t):
    m, s = X[t].mean(0), X[t].std(0)
    s = np.where(s > 1e-6 * max(s.max(), 1e-12), s, np.inf)
    return m, s


def _corr(a, b):
    a, b = a - a.mean(), b - b.mean()
    d = np.sqrt((a @ a) * (b @ b))
    return float(a @ b / d) if d > 0 else 0.0


def boost(S, y, train, stop, nlag=10, max_iter=6000, cache=None):
    """L2Boost of y on the standardized channels S (frames x channels) at nlag lags.

    Returns the weights under four stopping rules (P4), all from the same path: 'best' (highest
    correlation with the first reserved set), 'best_mse', 'fall' (last iteration before the correlation
    first falls) and 'fall_mse'."""
    T, F = S.shape
    mu = float(y[train].mean())
    eps = STEP * float(y[train].std())
    n = len(train)

    def back(v):  # X' v for a vector v over frames, all lags
        V = np.zeros((T, nlag), np.float32, order="F")
        for m in range(nlag):
            V[:T - m, m] = v[m:]
        return (S.T @ V).T.ravel()  # lag by channel

    res = np.zeros(T, np.float32)
    res[train] = y[train] - mu
    g = back(res)
    ys = y[stop] - mu
    p = np.zeros(len(stop), np.float32)
    cache = {} if cache is None else cache
    path, corr, mse = [], [0.0], [float(ys @ ys)]
    best = 0
    while len(path) < max_iter:
        j = int(np.argmax(np.abs(g)))
        s = 1.0 if g[j] > 0 else -1.0
        if j not in cache:
            v = np.zeros(T, np.float32)
            v[train] = S[train - j // F, j % F]
            cache[j] = (back(v), S[stop - j // F, j % F].copy())
        col, xs = cache[j]
        g -= (s * eps) * col
        p += (s * eps) * xs
        path.append(j if s > 0 else -j - 1)
        corr.append(_corr(p, ys))
        d = ys - p
        mse.append(float(d @ d))
        if corr[-1] > corr[best]:
            best = len(path)
        if len(path) - max(best, int(np.argmin(mse))) >= PATIENCE:
            break
    corr, mse = np.array(corr), np.array(mse)
    fall = np.flatnonzero(np.diff(corr) < 0)
    fall_mse = np.flatnonzero(np.diff(mse) > 0)
    ends = dict(best=int(np.argmax(corr)), best_mse=int(np.argmin(mse)),
                fall=int(fall[0]) if len(fall) else len(path),
                fall_mse=int(fall_mse[0]) if len(fall_mse) else len(path))
    out = {}
    for k, e in ends.items():
        h = np.zeros(nlag * F, np.float32)
        for j in path[:e]:
            if j >= 0:
                h[j] += eps
            else:
                h[-j - 1] -= eps
        out[k] = h.reshape(nlag, F)
    return out, dict(iters=ends, ran=len(path), n=n, capped=len(path) >= max_iter)


def predict(S, h, t):
    """Response predicted at frames t, without the constant."""
    p = np.zeros(len(t), np.float32)
    for m in range(h.shape[0]):
        k = np.flatnonzero(h[m])
        if len(k):
            p += S[np.ix_(t - m, k)] @ h[m, k]
    return p


def excitation_index(h):
    """E = (sum h+ - sum |h-|) / (sum h+ + sum |h-|); NaN for an empty STRF."""
    a, b = h[h > 0].sum(), -h[h < 0].sum()
    return float((a - b) / (a + b)) if a + b > 0 else np.nan
E
cat > $TMPDIR/w/t1.py <<'E'
import sys,time,pickle,os
os.environ['OPENBLAS_NUM_THREADS']='1'
sys.path.insert(0,os.environ['ENT']); import v2data as v, strf as s, numpy as np
print('orth',np.abs(s.BWT@s.BWT.T-np.eye(729)).max())
rows,resp,files=pickle.load(open('resp.pkl','rb')); mv=pickle.load(open('mov.pkl','rb'))
for c in sys.argv[1:]:
    rr=[r for r in rows if r['cellid']==c and v.NAT60.search(r['stimfile'])]; est=[r for r in rr if 'conf' not in r['stimfile']]; con=[r for r in rr if 'conf' in r['stimfile']]
    t0=time.time()
    P=np.concatenate([mv[r['stimfile']]['img'][float(r['stimfilecrf'])].reshape(-1,729) for r in est]).astype(np.float32)
    ce=s.Cell([resp[r['respfile']] for r in est]); tr,st,te=ce.split()
    X=s.rectify(P@s.BWT.T); m,sd=s.standardize(X,tr); S=((X-m)/sd).astype(np.float32); t1=time.time()
    H,info=s.boost(S,ce.y,tr,st); t2=time.time()
    print(c,len(tr),'prep %.1f fit %.1f'%(t1-t0,t2-t1),info)
    for k,h in H.items():
        lagE=np.abs(h).sum(1); o=''
        for q in con[:1]:
            R=resp[q['respfile']]; Xc=s.rectify(mv[q['stimfile']]['img'][float(q['stimfilecrf'])].reshape(-1,729).astype(np.float32)@s.BWT.T); Sc=(Xc-m)/sd
            t=np.arange(10,600); p=s.predict(Sc,h,t); o='conf r %.3f n %s'%(s._corr(p,R['psth'][t]),np.percentile(R['n'],[0,50,100]))
        print('  ',k,'E %.2f'%s.excitation_index(h),'nz',(h!=0).sum(),'test r %.3f'%s._corr(s.predict(S,h,te),ce.y[te]),o,'lag',np.round(lagE/lagE.sum(),2))
E
cd $TMPDIR/w; ENT=$OLDPWD v/bin/python -P t1.py e0058 e0078 e0036 z0124 r0347
```

```
orth 5.662441253662109e-07
e0058 6247 prep 0.2 fit 2.6 {'iters': {'best': 156, 'best_mse': 156, 'fall': 2, 'fall_mse': 23}, 'ran': 356, 'n': 6247, 'capped': False}
   best E 0.04 nz 102 test r 0.338 conf r 0.533 n [11. 13. 25.] lag [0.01 0.25 0.37 0.19 0.06 0.02 0.04 0.02 0.03 0.01]
   best_mse E 0.04 nz 102 test r 0.338 conf r 0.533 n [11. 13. 25.] lag [0.01 0.25 0.37 0.19 0.06 0.02 0.04 0.02 0.03 0.01]
   fall E 1.00 nz 1 test r 0.104 conf r 0.254 n [11. 13. 25.] lag [0. 0. 1. 0. 0. 0. 0. 0. 0. 0.]
   fall_mse E 0.30 nz 11 test r 0.230 conf r 0.379 n [11. 13. 25.] lag [0.   0.22 0.78 0.   0.   0.   0.   0.   0.   0.  ]
e0078 6146 prep 0.2 fit 4.6 {'iters': {'best': 348, 'best_mse': 387, 'fall': 3, 'fall_mse': 34}, 'ran': 587, 'n': 6146, 'capped': False}
   best E 0.20 nz 252 test r 0.382 conf r 0.567 n [10. 14. 27.] lag [0.04 0.07 0.07 0.34 0.17 0.04 0.1  0.08 0.05 0.06]
   best_mse E 0.18 nz 287 test r 0.377 conf r 0.567 n [10. 14. 27.] lag [0.04 0.06 0.07 0.32 0.17 0.04 0.1  0.08 0.06 0.06]
   fall E 1.00 nz 2 test r 0.254 conf r 0.337 n [10. 14. 27.] lag [0. 0. 0. 1. 0. 0. 0. 0. 0. 0.]
   fall_mse E 1.00 nz 15 test r 0.301 conf r 0.452 n [10. 14. 27.] lag [0.   0.   0.   0.85 0.15 0.   0.   0.   0.   0.  ]
e0036 6202 prep 0.2 fit 3.1 {'iters': {'best': 163, 'best_mse': 163, 'fall': 2, 'fall_mse': 2}, 'ran': 363, 'n': 6202, 'capped': False}
   best E 0.20 nz 143 test r 0.043 conf r 0.036 n [10. 11. 23.] lag [0.07 0.04 0.11 0.18 0.18 0.1  0.02 0.1  0.1  0.08]
   best_mse E 0.20 nz 143 test r 0.043 conf r 0.036 n [10. 11. 23.] lag [0.07 0.04 0.11 0.18 0.18 0.1  0.02 0.1  0.1  0.08]
   fall E 1.00 nz 2 test r 0.065 conf r 0.015 n [10. 11. 23.] lag [0.  0.  0.  0.5 0.  0.  0.  0.  0.5 0. ]
   fall_mse E 1.00 nz 2 test r 0.065 conf r 0.015 n [10. 11. 23.] lag [0.  0.  0.  0.5 0.  0.  0.  0.  0.5 0. ]
z0124 6297 prep 0.2 fit 4.5 {'iters': {'best': 377, 'best_mse': 377, 'fall': 6, 'fall_mse': 14}, 'ran': 577, 'n': 6297, 'capped': False}
   best E 0.07 nz 289 test r 0.4
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > sel.py <<'E'
import pickle,os,sys,re,collections
sys.path.insert(0,os.environ['ENT']); import v2data as v
rows,resp,files=pickle.load(open('resp.pkl','rb'))
rr=[r for r in rows if v.NAT60.search(r['stimfile'])]
g=collections.defaultdict(list)
for r in rr: g[r['cellid']].append(r)
est={c:[r for r in x if 'conf' not in r['stimfile']] for c,x in g.items()}; est={c:x for c,x in est.items() if x}
print('est',len(est))
ok={c for c,x in est.items() if any(2<=float(r['stimfilecrf'])<=4 for r in x)}
print('2-4',len(ok),'out',[(c,sorted({r['stimfilecrf'] for r in est[c]})) for c in est if c not in ok])
fr={c:sum((resp[r['respfile']]['n']>0).sum() for r in x) for c,x in est.items()}
rl={c:sum(r['resplen'] for r in x) for c,x in est.items()}
print('frames sorted',sorted([(rl[c],c) for c in est])[:20], max(rl.values()))
print('conf in 2-4',len([c for c in ok if any('conf' in r['stimfile'] for r in g[c])]))
print('animals',collections.Counter(c[0] for c in ok),collections.Counter(c[0] for c in est))
import numpy as np
sp={c:sum(r['spikes'] for r in x) for c,x in est.items()}; print('few spikes',sorted((s,c) for c,s in sp.items())[:12])
E
ENT=~/work/encore-registry/encore-registry/entries/willmore-2010 v/bin/python -P sel.py
```

```
est 106
2-4 96 out [('e0050', [1.7067]), ('r0345', [1.8286]), ('z0129', [4.2667]), ('r0328', [4.4138]), ('r0327', [0.92754]), ('r0337', [1.92]), ('e0103', [5.3333]), ('e0058', [1.641]), ('e0036', [6.4]), ('e0031', [4.2667])]
frames sorted [(1693, 'e0101'), (2320, 'e0056'), (4188, 'e0052'), (4768, 'z0109'), (5087, 'e0049'), (5278, 'e0121'), (5286, 'e0090'), (5339, 'z0118'), (6471, 'e0113'), (6938, 'z0119'), (6963, 'e0087'), (6975, 'e0068'), (7338, 'z0125'), (7387, 'e0103'), (7407, 'e0067'), (7447, 'e0106'), (7521, 'e0072'), (7539, 'e0071'), (7560, 'e0040'), (7571, 'e0063')] 119177
conf in 2-4 73
animals Counter({'e': 65, 'r': 16, 'z': 15}) Counter({'e': 70, 'r': 20, 'z': 16})
few spikes [(74, 'e0101'), (115, 'e0068'), (136, 'e0095'), (231, 'e0113'), (237, 'e0053'), (254, 'e0029'), (316, 'z0125'), (357, 'e0070'), (389, 'e0031'), (398, 'e0094'), (405, 'e0052'), (414, 'e0036')]
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry/entries/willmore-2010 && cat > $TMPDIR/w/patch.py <<'E'
import re,sys
p=sys.argv[1]; s=open(p).read()
a=s.index("def boost("); b=s.index("def predict(")
new='''class Columns:
    """X'X columns of the lagged channels over the training frames, computed when a fit first needs them.

    The training frames are cut into blocks, so that fits that leave one block out (the jackknives) share
    the work. A miss computes the most promising unseen columns together, which changes the speed only."""

    def __init__(self, S, y, blocks, stop, nlag=10, batch=8):
        self.S, self.blocks, self.stop, self.nlag, self.batch = S, blocks, stop, nlag, batch
        self.F = S.shape[1]
        self.y, self.col, self.xs = y, {}, {}
        # frames each block touches: its own and those up to nlag - 1 before
        self.span = [(max(int(b.min()) - nlag + 1, 0), int(b.max()) + 1) for b in blocks]
        self.n = np.array([len(b) for b in blocks])
        self.sum = np.array([y[b].sum() for b in blocks])
        self.xty = self._back([[y[b]] for b in blocks])[:, 0]
        self.xt1 = self._back([[np.ones(len(b), np.float32)] for b in blocks])[:, 0]

    def _back(self, vs):
        """X' v per block for lists of vectors: blocks x vectors x (lag, channel)."""
        k, L = len(vs[0]), self.nlag
        out = np.empty((len(vs), k, L * self.F), np.float32)
        for i, (b, (lo, hi)) in enumerate(zip(self.blocks, self.span)):
            V = np.zeros((hi - lo, k * L), np.float32, order="F")
            for q, v in enumerate(vs[i]):
                w = np.zeros(hi - lo, np.float32)
                w[b - lo] = v
                for m in range(L):
                    V[: hi - lo - m, q * L + m] = w[m:]
            out[i] = (V.T @ self.S[lo:hi]).reshape(k, L * self.F)
        return out

    def get(self, j, g):
        if j not in self.col:
            top = np.argpartition(-np.abs(g), 4 * self.batch)[: 4 * self.batch]
            top = [int(q) for q in top[np.argsort(-np.abs(g[top]))] if int(q) not in self.col and q != j]
            js = [j] + top[: self.batch - 1]
            c = self._back([[self.S[b - q // self.F, q % self.F] for q in js] for b in self.blocks])
            for i, q in enumerate(js):
                self.col[q] = c[:, i].copy()
                self.xs[q] = self.S[self.stop - q // self.F, q % self.F].copy()
        return self.col[j], self.xs[j]


def boost(C, leave=None, allowed=None, nlag=None, max_iter=6000):
    """L2Boost on the columns C, without training block `leave`, on the channels `allowed` and the first
    `nlag` lags.

    Returns the weights under four stopping rules (P4), all from the same path: 'best' (highest
    correlation with the first reserved set), 'best_mse', 'fall' (last iteration before the correlation
    first falls) and 'fall_mse'."""
    F, L = C.F, C.nlag
    keep = np.ones(len(C.blocks), bool)
    if leave is not None:
        keep[leave] = False
    n = C.n[keep].sum()
    mu = float(C.sum[keep].sum() / n)
    yt = np.concatenate([C.y[b] for b, k in zip(C.blocks, keep) if k])
    eps = STEP * float(yt.std())
    g = C.xty[keep].sum(0) - mu * C.xt1[keep].sum(0)
    ok = None
    if allowed is not None or nlag is not None:
        ok = np.zeros((L, F), bool)
        ok[: nlag or L, slice(None) if allowed is None else allowed] = True
        ok = ok.ravel()
    ys = C.y[C.stop] - mu
    p = np.zeros(len(ys), np.float32)
    path, corr, mse, best, bestm = [], [0.0], [float(ys @ ys)], 0, 0
    ysc = ys - ys.mean()
    ny = np.sqrt(ysc @ ysc)
    while len(path) < max_iter:
        a = np.abs(g) if ok is None else np.where(ok, np.abs(g), 0)
        j = int(np.argmax(a))
        s = 1.0 if g[j] > 0 else -1.0
        col, xs = C.get(j, g if ok is None else np.where(ok, g, 0))
        for i in np.flatnonzero(keep):
            g -= (s * eps) * col[i]
        p += (s * eps) * xs
        path.append(j if s > 0 else -j - 1)
        d = p - p.mean()
        q = np.sqrt(d @ d) * ny
        corr.append(float(d @ ysc / q) if q > 0 else 0.0)
        d = ys - p
        mse.append(float(d @ d))
        best = len(path) if corr[-1] > corr[best] else best
        bestm = len(path) if mse[-1] < mse[bestm] else bestm
        if len(path) - max(best, bestm) >= PATIENCE:
            break
    fall, fallm = np.flatnonzero(np.diff(corr) < 0), np.flatnonzero(np.diff(mse) > 0)
    ends = dict(best=best, best_mse=bestm, fall=int(fall[0]) if len(fall) else len(path),
                fall_mse=int(fallm[0]) if len(fallm) else len(path))
    out = {}
    for k, e in ends.items():
        q = np.array(path[:e], int)
        h = np.zeros(L * F, np.float32)
        np.add.at(h, np.where(q >= 0, q, -q - 1), np.where(q >= 0, eps, -eps))
        out[k] = h.reshape(L, F)[: nlag or L]
    return out, dict(ends, ran=len(path), n=int(n), capped=len(path) >= max_iter)


'''
open(p,'w').write(s[:a]+new+s[b:])
E
python3 -I $TMPDIR/w/patch.py strf.py
cat > $TMPDIR/w/t2.py <<'E'
import sys,time,pickle,os
os.environ['OPENBLAS_NUM_THREADS']='1'
sys.path.insert(0,os.environ['ENT']); import v2data as v, strf as s, numpy as np
rows,resp,files=pickle.load(open('resp.pkl','rb')); mv=pickle.load(open('mov.pkl','rb'))
for c in ['e0078','r0348']:
    est=[r for r in rows if r['cellid']==c and v.NAT60.search(r['stimfile']) and 'conf' not in r['stimfile']]
    P=np.concatenate([mv[r['stimfile']]['img'][float(r['stimfilecrf'])].reshape(-1,729) for r in est]).astype(np.float32)
    ce=s.Cell([resp[r['respfile']] for r in est]); tr,st,te=ce.split()
    X=s.rectify(P@s.BWT.T); m,sd=s.standardize(X,tr); S=((X-m)/sd).astype(np.float32)
    for K in (1,8,24):
        for nb,nl in ((1,10),(10,11)):
            t=time.time(); C=s.Columns(S,ce.y,np.array_split(tr,nb),st,nl,K); h,i=s.boost(C,nlag=10); t1=time.time()-t
            if nb>1:
                t=time.time(); Es=[s.excitation_index(s.boost(C,leave=k,nlag=10)[0]['best']) for k in range(10)]; print('  jk %.1f'%(time.time()-t),len(C.col),np.round(Es,2))
            print(c,len(tr),'K',K,'blocks',nb,'%.2f s'%t1,len(C.col),i,round(s.excitation_index(h['best']),3),round(s._corr(s.predict(S,h['best'],te),ce.y[te]),3),flush=True)
E
cd $TMPDIR/w; ENT=$OLDPWD v/bin/python -P t2.py; date -u
```

```
e0078 6146 K 1 blocks 1 2.38 s 463 {'best': 348, 'best_mse': 387, 'fall': 3, 'fall_mse': 34, 'ran': 587, 'n': 6146, 'capped': False} 0.195 0.382
  jk 6.7 1303 [0.29 0.23 0.44 0.2  0.19 0.14 0.21 0.21 0.17 0.56]
e0078 6146 K 1 blocks 10 3.29 s 1303 {'best': 348, 'best_mse': 387, 'fall': 3, 'fall_mse': 34, 'ran': 587, 'n': 6146, 'capped': False} 0.195 0.382
e0078 6146 K 8 blocks 1 1.27 s 535 {'best': 348, 'best_mse': 387, 'fall': 3, 'fall_mse': 34, 'ran': 587, 'n': 6146, 'capped': False} 0.195 0.382
  jk 3.8 1463 [0.29 0.23 0.44 0.2  0.19 0.14 0.21 0.21 0.17 0.56]
e0078 6146 K 8 blocks 10 1.60 s 1463 {'best': 348, 'best_mse': 387, 'fall': 3, 'fall_mse': 34, 'ran': 587, 'n': 6146, 'capped': False} 0.195 0.382
e0078 6146 K 24 blocks 1 1.46 s 638 {'best': 348, 'best_mse': 387, 'fall': 3, 'fall_mse': 34, 'ran': 587, 'n': 6146, 'capped': False} 0.195 0.382
  jk 3.7 1673 [0.29 0.23 0.44 0.2  0.19 0.14 0.21 0.21 0.17 0.56]
e0078 6146 K 24 blocks 10 1.73 s 1673 {'best': 348, 'best_mse': 387, 'fall': 3, 'fall_mse': 34, 'ran': 587, 'n': 6146, 'capped': False} 0.195 0.382
r0348 27843 K 1 blocks 1 9.39 s 418 {'best': 245, 'best_mse': 109, 'fall': 4, 'fall_mse': 9, 'ran': 445, 'n': 27843, 'capped': False} 0.159 0.137
  jk 19.9 1092 [0.18 0.49 0.24 0.73 0.24 0.19 0.13 0.11 0.13 0.73]
r0348 27843 K 1 blocks 10 12.17 s 1092 {'best': 245, 'best_mse': 109, 'fall': 4, 'fall_mse': 9, 'ran': 445, 'n': 27843, 'capped': False} 0.159 0.137
r0348 27843 K 8 blocks 1 5.54 s 524 {'best': 245, 'best_mse': 109, 'fall': 4, 'fall_mse': 9, 'ran': 445, 'n': 27843, 'capped': False} 0.159 0.137
  jk 11.1 1326 [0.18 0.49 0.24 0.73 0.24 0.19 0.13 0.11 0.13 0.73]
r0348 27843 K 8 blocks 10 6.15 s 1326 {'best': 245, 'best_mse': 109, 'fall': 4, 'fall_mse': 9, 'ran': 445, 'n': 27843, 'capped': False} 0.159 0.137
r0348 27843 K 24 blocks 1 6.10 s 633 {'best': 245, 'best_mse': 109, 'fall': 4, 'fall_mse': 9, 'ran': 445, 'n': 27843, 'capped': False} 0.159 0.137
  jk 10.5 1505 [0.18 0.49 0.24 0.73 0.24 0.19 0.13 0.1
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry/entries/willmore-2010 && cat >> strf.py <<'E'


# --- Alternative models (Methods, Alternative STRF models) ---------------------------------------------

def center_surround(scales=(1,)):
    """729 difference-of-Gaussians filters on the 27 x 27 grid, one per pixel, with zero DC.

    Methods: "a two pixel excitatory center, and eight pixel inhibitory surround, balanced to give a
    zero-DC filter". Read as the full widths at half height of the two Gaussians (assumption). For the
    BWT + center-surround model ("729 center-surround filters at three spatial scales", no sizes given)
    the widths are multiplied by 1, 3 and 9, the scales of the BWT, on alternate diagonals of the grid, so
    that each scale has 243 filters (assumption)."""
    y, x = np.mgrid[:27, :27]
    out = np.empty((729, 729), np.float32)
    for k in range(729):
        cy, cx = divmod(k, 27)
        q = scales[(cy + cx) % len(scales)]
        r2 = (y - cy) ** 2 + (x - cx) ** 2
        a, b = (np.exp(-4 * np.log(2) * r2 / (w * q) ** 2) for w in (2, 8))
        f = a / a.sum() - b / b.sum()
        out[k] = (f / np.sqrt((f ** 2).sum())).ravel()
    return out


DOG = center_surround()
CS3 = center_surround((1, 3, 9))
PIXELS = (np.eye(729) - 1 / 729).astype(np.float32)  # "single pixels ... normalized to have zero DC"


def channels(model, P, mean, sd, train):
    """Channels of a model from the 27 x 27 images P (gray subtracted, frames x 729), with each movie
    frame's pixel mean and SD. Thresholds are means over the training frames `train`."""
    if model == "dog":
        return rectify(P @ DOG.T)
    if model == "pixels":
        return rectify(P @ PIXELS.T)
    if model == "contrast_normalized":  # image minus its mean, over the SD of its pixels
        return rectify(((P - mean[:, None]) / np.maximum(sd, 1)[:, None]) @ BWT.T)
    w = P @ BWT.T
    if model == "linear":
        return w
    r = rectify(w)
    if model == "contrast_filter":  # the last channel is the contrast filter
        return np.concatenate([r, sd[:, None]], 1)
    if model == "bwt_cs":
        return np.concatenate([r, rectify(P @ CS3.T)], 1)
    if model.startswith("threshold"):
        after, subtract = model[10] == "a", model[11] == "a"
        if after:  # mean of the rectified response
            th = r[train].mean(0)
        else:  # mean of the response before rectification, for each sign
            th = np.concatenate([w[train].mean(0), -w[train].mean(0)])
        if subtract:
            full = r if after else np.concatenate([w, -w], 1)
            return np.maximum(full - th, 0)
        return np.where(r > th, r, 0)
    if model == "half_squaring_a":
        return np.maximum(w, 0) ** 2
    if model == "half_squaring_b":
        return r ** 2
    return r


def boost_logistic(S, y, train, stop, loss, nlag=10, max_iter=3000):
    """Boosting of A * sigmoid(z + b), z the weighted sum of the channels.

    loss 'log': logistic loss on the PSTH divided by its maximum A. loss 'mse': mean-square error, A
    refitted at every step from the maximum of the PSTH on. The offset b takes a Newton step at every
    iteration. The step in z is the one that changes the response by 1% of the SD of the PSTH at the
    starting point, the linear model's step (assumption: the paper does not give these)."""
    T, F = S.shape
    lo, hi = max(int(train.min()) - nlag + 1, 0), int(train.max()) + 1
    Sp = S[lo:hi]
    A = float(y[train].max())
    yt, ys = y[train], y[stop]
    q0 = float(yt.mean()) / A
    b = np.log(q0 / (1 - q0))
    eps = STEP * float(yt.std()) / (A * q0 * (1 - q0))
    z, zs = np.zeros(len(train), np.float32), np.zeros(len(stop), np.float32)
    path, corr, best = [], [0.0], 0
    while len(path) < max_iter:
        s = 1 / (1 + np.exp(-(z + b)))
        if loss == "mse":
            A = float(yt @ s / (s @ s))
            d = A * s * (1 - s)
            b += float(np.clip(d @ (yt - A * s) / (d @ d), -.5, .5))
            s = 1 / (1 + np.exp(-(z + b)))
            r = (yt - A * s) * s * (1 - s)
        else:
            b += float(np.clip((yt / A - s).sum() / (s * (1 - s)).sum(), -.5, .5))
            r = yt / A - 1 / (1 + np.exp(-(z + b)))
        w = np.zeros(hi - lo, np.float32)
        w[train - lo] = r
        V = np.zeros((hi - lo, nlag), np.float32, order="F")
        for m in range(nlag):
            V[: hi - lo - m, m] = w[m:]
        g = (V.T @ Sp).ravel()
        j = int(np.argmax(np.abs(g)))
        e = eps if g[j] > 0 else -eps
        z += e * S[train - j // F, j % F]
        zs += e * S[stop - j // F, j % F]
        path.append((j, e))
        corr.append(_corr(1 / (1 + np.exp(-(zs + b))), ys))
        best = len(path) if corr[-1] > corr[best] else best
        if len(path) - best >= PATIENCE // 2:
            break
    h = np.zeros(nlag * F, np.float32)
    for j, e in path[:best]:
        h[j] += e
    return h.reshape(nlag, F), b, dict(best=best, ran=len(path), n=len(train), capped=len(path) >= max_iter)


# --- One neuron, every model ---------------------------------------------------------------------------

LINEAR_LOSS = ["bwt_cs", "dog", "pixels", "linear", "threshold_aa", "threshold_ab", "threshold_ba",
               "threshold_bb", "half_squaring_a", "half_squaring_b", "contrast_normalized"]
LOGISTIC = [("logistic_aa", "log", "bwt"), ("logistic_ab", "log", "linear"),
            ("logistic_ba", "mse", "bwt"), ("logistic_bb", "mse", "linear")]


def _join(runs, movies, crf):
    m = [movies[r["movie"]] for r in runs]
    P = np.concatenate([q["img"][r["crf"] if crf else None].reshape(-1, 729) for q, r in zip(m, runs)])
    return P.astype(np.float32), np.concatenate([q["mean"] for q in m]), np.concatenate([q["sd"] for q in m])


def fit_cell(cell, movies, seeds, jackknives=10, parts=("bwt", "splits", "whole", "alt", "logistic")):
    """Every fit of one neuron. cell: dict(id, est=[runs], val=[runs]); a run holds psth, n, movie, crf.

    Returns weights (lag x channel) and predictions for the validation movie by fit name."""
    est, val = cell["est"], cell["val"]
    C0 = Cell(est)
    y = C0.y
    train, stop, test = C0.split()
    out = dict(id=cell["id"], h={}, val={}, test_r={}, info={}, frames=len(C0.t))
    tv = np.arange(10, len(val[0]["n"])) if val else None

    def keep(name, S, h, info, Sv, link=None, te=test):
        out["h"][name] = h.astype(np.float32)
        out["info"][name] = info
        f = link or (lambda z: z)
        out["test_r"][name] = _corr(f(predict(S, h, te)), y[te])
        if Sv is not None:
            out["val"][name] = f(predict(Sv, h, tv))

    def prepare(model, crf=True, tr=train):
        P, mean, sd = _join(est, movies, crf)
        X = channels(model, P, mean, sd, tr)
        m, s = standardize(X, tr)
        Sv = None
        if val:
            Pv, mv, sv = _join(val[:1], movies, crf)
            if model.startswith("threshold"):  # thresholds from the training images
                k = len(tr)
                Xv = channels(model, np.concatenate([P[tr], Pv]), np.concatenate([mean[tr], mv]),
                              np.concatenate([sd[tr], sv]), np.arange(k))[k:]
            else:
                Xv = channels(model, Pv, mv, sv, None)
            Sv = ((Xv - m) / s).astype(np.float32)
        X -= m
        X /= s
        return X.astype(np.float32, copy=False), Sv, (m, s)

    if "bwt" in parts:
        S, Sv, (m, s) = prepare("contrast_filter")  # the rectified BWT, and the contrast filter last
        C = Columns(S, y, np.array_split(train, jackknives), stop, 11)
        F = S.shape[1]
        bwt = np.arange(F) < 1458
        nodc = bwt & ~np.isin(np.arange(F), (728, 1457))
        hs, info = boost(C, allowed=bwt, nlag=10)
        for k, h in hs.items():
            keep("bwt" if k == "best" else "bwt_" + k, S, h, info, Sv)
        hs, info = boost(C, allowed=nodc, nlag=10)
        keep("bwt_no_constant", S, hs["best"], info, Sv)
        hs, info = boost(C, allowed=bwt)
        keep("bwt_11_lags", S, hs["best"], info, Sv)
        hs, info = boost(C, nlag=10)
        keep("contrast_filter", S, hs["best"], info, Sv)
        jk = []
        for k in range(jackknives):
            hs, info = boost(C, leave=k, allowed=bwt, nlag=10)
            jk.append(hs["best"])
        out["jackknife"] = np.array([excitation_index(h) for h in jk])
        keep("bwt_jackknife_mean", S, np.mean(jk, 0), {}, Sv)
        del C
        if "splits" in parts:
            for q, seed in enumerate(seeds):
                tr, st, te = C0.split("random", np.random.default_rng([seed, cell["index"]]))
                hs, info = boost(Columns(S, y, [tr], st, 10), allowed=bwt)
                keep(f"bwt_random_split_{q}", S, hs["best"], info, Sv, te=te)
        if "logistic" in parts:
            for name, loss, base in LOGISTIC:
                if base == "bwt":
                    h, b, info = boost_logistic(S[:, :1458], y, train, stop, loss)
                    keep(name, S, h, info, Sv, link=lambda z: 1 / (1 + np.exp(-(z + b))))
        del S
    if "whole" in parts:
        S, Sv, _ = prepare("bwt", crf=False)
        hs, info = boost(Columns(S, y, [train], stop, 10))
        keep("bwt_whole_image", S, hs["best"], info, Sv)
        del S
    for model in LINEAR_LOSS if "alt" in parts else ():
        S, Sv, _ = prepare(model)
        hs, info = boost(Columns(S, y, [train], stop, 10))
        keep(model, S, hs["best"], info, Sv)
        if model == "linear" and "logistic" in parts:
            for name, loss, base in LOGISTIC:
                if base == "linear":
                    h, b, info = boost_logistic(S, y, train, stop, loss)
                    keep(name, S, h, info, Sv, link=lambda z: 1 / (1 + np.exp(-(z + b))))
        del S
    return out
E
cat > $TMPDIR/w/t3.py <<'E'
import sys,time,pickle,os,zlib,resource
for k in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS'): os.environ[k]='1'
sys.path.insert(0,os.environ['ENT']); import v2data as v, strf as s, numpy as np
rows,resp,files=pickle.load(open('resp.pkl','rb')); mv=pickle.load(open('mov.pkl','rb'))
def cells():
    out={}
    for r in rows:
        if v.NAT60.search(r['stimfile']) and 2<=float(r['stimfilecrf'])<=4:
            c=out.setdefault(r['cellid'],dict(id=r['cellid'],est=[],val=[]))
            c['val' if 'conf' in r['stimfile'] else 'est'].append(dict(resp[r['respfile']],movie=r['stimfile'],crf=float(r['stimfilecrf']),file=r['respfile']))
    out={k:c for k,c in sorted(out.items()) if c['est']}
    for i,c in enumerate(out.values()): c['index']=i; c['est'].sort(key=lambda r:r['file'])
    return out
if __name__=='__main__':
    C=cells(); print(len(C)); seed=zlib.crc32(b"willmore-2010/strf-prediction-accuracy"); seeds=[seed+1000*k for k in range(5)]
    for c in sys.argv[1:]:
        for part in (("bwt",),("bwt","splits"),("bwt","logistic"),("whole",),("alt",)):
            t=time.time(); o=s.fit_cell(C[c],mv,seeds,parts=part); print(c,o['frames'],part,'%.1f'%(time.time()-t),resource.getrusage(resource.RUSAGE_SELF).ru_maxrss//1000,flush=True)
            R=C[c]['val']; 
            for k,h in o['h'].items():
                if R: rr=s._corr(o['val'][k],np.nansum(np.concatenate([q['r'] for q in R],1),1)[10:])
                print('   ',k,'E %.2f test %.3f conf %.3f'%(s.excitation_index(h),o['test_r'][k],rr if R else np.nan),o['info'][k].get('best'),o['info'][k].get('ran'))
E
cd $TMPDIR/w; ENT=$OLDPWD v/bin/python -P t3.py e0078; date -u
```

```
96
e0078 7682 ('bwt',) 6.1 3755
    bwt E 0.20 test 0.382 conf 0.502 348 587
    bwt_best_mse E 0.18 test 0.377 conf 0.500 348 587
    bwt_fall E 1.00 test 0.254 conf 0.304 348 587
    bwt_fall_mse E 1.00 test 0.301 conf 0.406 348 587
    bwt_no_constant E 0.14 test 0.384 conf 0.495 494 694
    bwt_11_lags E 0.18 test 0.381 conf 0.492 387 587
    contrast_filter E 0.20 test 0.382 conf 0.502 348 587
    bwt_jackknife_mean E 0.22 test 0.394 conf 0.529 None None
e0078 7682 ('bwt', 'splits') 11.5 3757
    bwt E 0.20 test 0.382 conf 0.502 348 587
    bwt_best_mse E 0.18 test 0.377 conf 0.500 348 587
    bwt_fall E 1.00 test 0.254 conf 0.304 348 587
    bwt_fall_mse E 1.00 test 0.301 conf 0.406 348 587
    bwt_no_constant E 0.14 test 0.384 conf 0.495 494 694
    bwt_11_lags E 0.18 test 0.381 conf 0.492 387 587
    contrast_filter E 0.20 test 0.382 conf 0.502 348 587
    bwt_jackknife_mean E 0.22 test 0.394 conf 0.529 None None
    bwt_random_split_0 E 0.48 test 0.299 conf 0.495 155 355
[... 31 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/full.py <<'E'
import sys,os,time,pickle
for k in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS'): os.environ[k]='1'
sys.argv=['x']; exec(open('t3.py').read().split("if __name__")[0])
from concurrent.futures import ProcessPoolExecutor
C=cells(); seed=zlib.crc32(b"willmore-2010/strf-prediction-accuracy"); seeds=[seed+1000*k for k in range(5)]
def f(c):
    t=time.time(); o=s.fit_cell(C[c],mv,seeds); o['sec']=time.time()-t; o['mem']=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6; return o
if __name__=='__main__':
    t=time.time(); out={}
    order=sorted(C,key=lambda c:-sum(len(r['n']) for r in C[c]['est']))
    with ProcessPoolExecutor(4) as ex:
        for o in ex.map(f,order):
            out[o['id']]=o
            if len(out)%8==1: print(len(out),o['id'],o['frames'],round(o['sec']),round(o['mem'],1),round(time.time()-t),flush=True)
    pickle.dump((C,out),open('fits.pkl','wb')); print('total',time.time()-t,sum(o['sec'] for o in out.values()))
E
cd $TMPDIR/w; ENT=~/work/encore-registry/encore-registry/entries/willmore-2010 v/bin/python -P full.py; date -u
```

**Agent calls Write**

```json
{
 "file_path": "entries/willmore-2010/measures.py",
 "content": "\"\"\"Measures taken from the fitted STRFs, for Willmore et al. (2010).\n\nEach follows a criterion of claims/willmore-2010.yaml or the passage named beside it. Weights are arrays of\n10 lags by channels; for the rectified BWT the channels are the positive, then the negative parts of the\n729 coefficients of strf.META, whose last one (the constant) has no orientation and is left out of every\nclass (P1).\n\"\"\"\nimport itertools\n\nimport numpy as np\nfrom scipy.cluster.hierarchy import linkage, to_tree\nfrom scipy.spatial.distance import pdist\n\nfrom strf import META, _corr, excitation_index\n\nWAVE = np.concatenate([np.flatnonzero(META[\"scale\"] > 0)] * 2) + np.repeat([0, 729], 728)\nSCALE, ORI, EVEN, IY, IX = (np.tile(META[k][:728], 2) for k in (\"scale\", \"ori\", \"even\", \"iy\", \"ix\"))\nCRF = np.tile(META[\"crf\"][:728], 2)  # central square at scale level 2, and level 3 wavelets inside it\n\n\n# --- Prediction (strf-prediction-accuracy) -----------------------------------------------------------\n\ndef explainable_fraction(r):\n    \"\"\"Share of the variance of the mean response that repeats under a new set of presentations, from the\n    mutual correlation between presentations (Methods, Cross-validation of STRFs).\n\n    'cov': mean product of pairs of different presentations of a frame, less the squared mean (the\n    covariance between repeats), over the variance of the mean response.\n    'corr': the mean Pearson correlation between repeats, with the k-th presentation of every frame as\n    repeat k, scaled up to the number of presentations (Spearman-Brown).\n    The paper cites David and Gallant (2005) without the formula; both are standard forms of it.\"\"\"\n    n = np.isfinite(r).sum(1)\n    s, q = np.nansum(r, 1), np.nansum(r ** 2, 1)\n    m = s / n\n    pair = (s ** 2 - q) / (n * (n - 1))\n    cov = (pair.mean() - m.mean() ** 2) / m.var()\n    k = int(n.min())\n    x = np.array([row[np.isfinite(row)][:k] for row in r])\n    x = x[:, x.std(0) > 0]\n    c = np.corrcoef(x.T)\n    rho = c[np.triu_indices(len(c), 1)].mean()\n    M = 1 / np.mean(1 / n)\n    return float(cov), float(M * rho / (1 + (M - 1) * rho))\n\n\ndef explained(pred, r):\n    \"\"\"Correlation with the mean response, and r2 over the explainable fraction ('cov', 'corr').\"\"\"\n    y = np.nanmean(r, 1)\n    c = _corr(pred, y)\n    return c, *(np.sign(c) * c ** 2 / f if f > 0 else np.nan for f in explainable_fraction(r))\n\n\n# --- Orientation, location and the 25 classes (Methods, Cluster analysis; Figure 3 legend) -------------\n\ndef relative(ori, primary):\n    \"\"\"0 (on), 45 (off, both sides) or 90 (cross) degrees from the primary orientation.\"\"\"\n    d = np.abs(ori - primary) % 180\n    return np.where(d == 135, 45, d)\n\n\ndef primary(h, excitatory=True):\n    \"\"\"Lag and channel of the strongest excitatory weight, or of the strongest weight of either sign.\"\"\"\n    w = h[:, WAVE]\n    k = np.argmax(w if excitatory else np.abs(w))\n    return divmod(int(k), w.shape[1])\n\n\ndef peak_lag(h):\n    \"\"\"The lag with the largest SD over wavelets.\"\"\"\n    return int(np.argmax(h[:, WAVE].std(1)))\n\n\ndef vector25(h, excitatory=True, coarse_in_crf=True, four_phases=False):\n    \"\"\"The 25 classes, scaled to length 1. Suppressive classes hold negative sums.\"\"\"\n    w = h[:, WAVE]\n    _, c = primary(h, excitatory)\n    rel = relative(ORI, ORI[c])\n    crf = np.where(SCALE == 1, coarse_in_crf, CRF)\n    trans = np.arange(len(w)) <= peak_lag(h) + 1\n    if four_phases:\n        prim = (SCALE == SCALE[c]) & (ORI == ORI[c]) & (IY == IY[c]) & (IX == IX[c])\n    else:\n        prim = np.arange(w.shape[1]) == c\n    sign = 1 if w[:, c].sum() > 0 else -1\n    pw = np.where(sign * w > 0, w, 0) * prim  # the primary wavelet's weights of its own sign, all lags\n    rest = w - pw\n    v = [pw.sum()]\n    for s, o, loc, t in itertools.product((1, -1), (0, 45, 90), (True, False), (True, False)):\n        x = rest[trans == t][:, (rel == o) & (crf == loc)]\n        v.append(x[s * x > 0].sum())\n    v = np.array(v, float)\n    return v / np.linalg.norm(v)\n\n\ndef orientation_sums(h, unit=None, without_primary=False):\n    \"\"\"Excitatory and suppressive weight at 0, 45 and 90 degrees from the strongest excitatory wavelet\n    (Figure 7 legend); suppression as a positive number. unit: a number to divide by.\"\"\"\n    w = h[:, WAVE].copy()\n    _, c = primary(h)\n    rel = relative(ORI, ORI[c])\n    if without_primary:\n        w[:, c] = 0\n    out = np.array([[np.clip(sg * w[:, rel == o], 0, None).sum() for o in (0, 45, 90)] for sg in (1, -1)])\n    return out / (unit or 1)\n\n\ndef class_length(h):\n    \"\"\"Length of the 25-class vector before scaling.\"\"\"\n    w = h[:, WAVE]\n    v = vector25(h)\n    _, c = primary(h)\n    return np.clip(w[:, c], 0, None).sum() / v[0]\n\n\ndef channels_by_group(w):\n    \"\"\"Weights of one sign summed over phases: one value per orientation, scale and position (the paper's\n    wavelet channel; Results, Wavelet STRFs, paragraph 2). w: 1456 values, summed over lags.\"\"\"\n    key = SCALE * 10000 + ORI * 10 * 10 + IY * 10 + IX\n    _, idx = np.unique(key, return_inverse=True)\n    return np.bincount(idx, w)\n\n\n# --- Clustering -----------------------------------------------------------------------------------------\n\ndef _unit(v):\n    return v / np.maximum(np.linalg.norm(v, axis=1, keepdims=True), 1e-12)\n\n\ndef heights(V):\n    \"\"\"Ward linkage heights, largest first.\"\"\"\n    return np.sort(linkage(pdist(V), \"ward\")[:, 2])[::-1]\n\n\ndef reshuffle(V, how, rng):\n    \"\"\"'columns': each dimension permuted over neurons. 'rows': the 25 values permuted within neurons.\n    The vectors are then scaled to length 1 again, the first step of the analysis that is repeated.\"\"\"\n    return _unit(rng.permuted(V, axis=0 if how == \"columns\" else 1))\n\n\ndef shuffle_test(V, how, rng, n=1000, level=0, observed=None):\n    \"\"\"Observed separation, p (share of reshuffles at least as large) and the reshuffled 95th percentile.\"\"\"\n    obs = heights(V)[level] if observed is None else observed\n    null = np.array([heights(reshuffle(V, how, rng))[level] for _ in range(n)])\n    return float(obs), float((null >= obs).mean()), float(np.percentile(null, 95))\n\n\ndef tree(V):\n    \"\"\"Top two clusters and the two parts of each, as arrays of row numbers, with the heights.\"\"\"\n    root = to_tree(linkage(pdist(V), \"ward\"))\n    out = []\n    for node in (root.left, root.right):\n        parts = [np.array(sorted(x.pre_order())) for x in (node.left, node.right)] if node.count > 1 else []\n        out.append(dict(rows=np.array(sorted(node.pre_order())), height=node.dist, parts=parts))\n    return root.dist, out\n\n\ndef name_clusters(V, E, sums):\n    \"\"\"Labels A1, A2, B1, B2. The paper's A holds most V1 neurons, which this data set lacks; A is the\n    cluster with the higher median E (Figure 6c: B has the stronger suppression; an assumption). A2 is\n    the part of A with the lower share of excitation at 0 degrees, B2 the part of B with the larger\n    suppression (Figure 4 legend). sums: neurons x (excitatory, suppressive) x (0, 45, 90).\"\"\"\n    top, (p, q) = tree(V)\n    a, b = (p, q) if np.median(E[p[\"rows\"]]) >= np.median(E[q[\"rows\"]]) else (q, p)\n    lab = np.empty(len(V), dtype=\"U2\")\n    share = sums[:, 0, 0] / sums[:, 0].sum(1)\n    supp = sums[:, 1].sum(1)\n    pa = sorted(a[\"parts\"], key=lambda r: -share[r].mean())\n    pb = sorted(b[\"parts\"], key=lambda r: supp[r].mean())\n    for names, parts in (((\"A1\", \"A2\"), pa), ((\"B1\", \"B2\"), pb)):\n        for k, r in zip(names, parts):\n            lab[r] = k\n    return lab, dict(top=top, A=a[\"height\"], B=b[\"height\"])\n\n\n# --- Hartigan's dip test (Figure 6 legend) ------------------------------------------------------------------\n\ndef dip(x):\n    \"\"\"Hartigan's dip: the largest distance between the empirical distribution and the nearest unimodal one.\"\"\"\n    x = np.sort(np.asarray(x, float))\n    n = len(x)\n    if n < 4 or x[0] == x[-1]:\n        return 1 / (2 * n)\n    lo, hi, best = 0, n - 1, 1.0\n    F0, F1 = np.arange(n) / n, np.arange(1, n + 1) / n  # the step function before and after each point\n\n    def hull(i, j, upper):\n        \"\"\"Greatest convex minorant (of F0) or least concave majorant (of F1) between points i and j.\"\"\"\n        F, pts = (F1, []) if upper else (F0, [])\n        for k in range(i, j + 1):\n            while len(pts) > 1:\n                a, b = pts[-2], pts[-1]\n                turn = (F[b] - F[a]) * (x[k] - x[a]) - (F[k] - F[a]) * (x[b] - x[a])\n                if (turn <= 0) if upper else (turn >= 0):\n                    pts.pop()\n                else:\n                    break\n            pts.append(k)\n        return np.array(pts)\n\n    D = 1 / n\n    while True:\n        g, l = hull(lo, hi, False), hull(lo, hi, True)\n        gl = np.interp(x[l], x[g], F0[g])\n        lg = np.interp(x[g], x[l], F1[l])\n        dg, dl = lg - F0[g], F1[l] - gl\n        if dg.max() >= dl.max():\n            d, a = dg.max(), g[int(np.argmax(dg))]\n            b = l[np.searchsorted(l, a)]\n        else:\n            d, b = dl.max(), l[len(dl) - 1 - int(np.argmax(dl[::-1]))]\n            a = g[np.searchsorted(g, b, side=\"right\") - 1]\n        if d <= D:\n            break\n        k = np.arange(lo, a + 1)\n        D = max(D, (F1[k] - np.interp(x[k], x[g], F0[g])).max() if len(k) > 1 else 0)\n        k = np.arange(b, hi + 1)\n        D = max(D, (np.interp(x[k], x[l], F1[l]) - F0[k]).max() if len(k) > 1 else 0)\n        if (a, b) == (lo, hi):\n            break\n        lo, hi = a, b\n        if hi <= lo:\n            break\n    return D / 2\n\n\ndef dip_test(x, rng, n=1000):\n    \"\"\"Dip and its p against n samples of a uniform distribution (the standard null of the test).\"\"\"\n    x = np.asarray(x)[np.isfinite(x)]\n    d = dip(x)\n    return d, float(np.mean([dip(rng.random(len(x))) >= d for _ in range(n)]))\n\n\n__all__ = [k for k in dir() if not k.startswith(\"_\")]\n"
}
```

```
1 r0347 71725 581 6.1 581
9 r0358 33265 231 5.5 764
17 r0332 17185 106 6.1 927
25 z0109 4749 110 5.0 1117
33 e0033 7747 36 6.1 1181
41 e0047 7784 60 6.1 1290
49 e0060 7655 48 5.0 1355
57 e0072 7511 36 5.5 1435
65 e0090 5276 34 5.5 1517
73 e0106 7437 54 5.5 1607
81 e0123 7904 49 4.5 1697
89 z0119 6928 42 6.1 1794
total 1879.6354365348816 7468.133848905563
Fri Dec 25 16:13:42 UTC 2026
Shell cwd was reset to
```

```
File created successfully at: entries/willmore-2010/measures.py (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry/entries/willmore-2010; python3 - <<'E'
s=open('measures.py').read()
a=s.index('def dip(x):'); b=s.index('def dip_test(')
s=s[:a]+s[b:]
s=s.replace("    d = dip(x)\n    return d, float(np.mean([dip(rng.random(len(x))) >= d for _ in range(n)]))","    d = diptest.dipstat(x)\n    return float(d), float(np.mean([diptest.dipstat(rng.random(len(x))) >= d for _ in range(n)]))")
s=s.replace("import itertools\n\nimport numpy","import itertools\n\nimport diptest\nimport numpy").replace('\n\n__all__ = [k for k in dir() if not k.startswith("_")]\n','\n')
open('measures.py','w').write(s)
E
cd $TMPDIR/w; uv pip install -q --python v/bin/python diptest; cat > a1.py <<'E'
import pickle,os,sys,collections,zlib,warnings
warnings.filterwarnings('ignore')
sys.path.insert(0,os.environ['ENT']); import strf as s, measures as M, numpy as np
np.set_printoptions(linewidth=180,precision=3,suppress=True)
C,F=pickle.load(open('fits.pkl','rb')); ids=sorted(F); names=[k for k in F['e0078']['h']]
R={c:np.concatenate([q['r'] for q in C[c]['val']],1)[10:] for c in ids if C[c]['val']}
nrep={c:np.isfinite(r).sum(1) for c,r in R.items()}; fr={c:M.explainable_fraction(r) for c,r in R.items()}
print(len(R),'min reps',sorted((n.min(),c) for c,n in nrep.items())[:12]); a=np.array(list(fr.values())); print('frac pct',np.percentile(a,[0,5,10,25,50,75,100],axis=0).T, (a<=0).sum(0), 'corr of 2',np.corrcoef(a.T)[0,1])
print([(c,np.round(f,2)) for c,f in fr.items() if f[0]<.1])
print('empty',{k:sum(not F[c]['h'][k].any() for c in ids) for k in names if any(not F[c]['h'][k].any() for c in ids)}, 'capped',[(c,k) for c in ids for k in names if F[c]['info'][k].get('capped')])
for k in names:
    E=np.array([s.excitation_index(F[c]['h'][k][:,:1458] if k=='contrast_filter' else F[c]['h'][k]) for c in ids])
    X=np.array([M.explained(F[c]['val'][k],R[c]) for c in R]); t=np.array([F[c]['test_r'][k] for c in ids]); g=np.array([fr[c][0]>.1 for c in R])
    print('%-20s E med %.2f mean %.2f (n%d) | r mean %.3f med %.3f | EV cov mean %.2f med %.2f, corr mean %.2f med %.2f | >.1: mean %.2f med %.2f| test r mean %.3f med %.3f iters %s'%(k,np.nanmedian(E),np.nanmean(E),np.isfinite(E).sum(),X[:,0].mean(),np.median(X[:,0]),np.nanmean(X[:,1]),np.nanmedian(X[:,1]),np.nanmean(X[:,2]),np.nanmedian(X[:,2]),np.nanmean(X[g,1]),np.nanmedian(X[g,1]),t.mean(),np.median(t),int(np.median([F[c]['info'][k].get('best',0) for c in ids]))))
j=np.array([F[c]['jackknife'] for c in ids]); print('jk nan',np.isnan(j).sum()); m=np.nanmean(j,0); med=np.nanmedian(j,0)
print('jk a',m.mean(),np.sqrt(.9*((m-m.mean())**2).sum()),'b',np.nanmean(j),np.nanmean(np.sqrt(.9*np.nansum((j-np.nanmean(j,1)[:,None])**2,1))),'c',med.mean(),np.sqrt(.9*((med-med.mean())**2).sum()))
E
ENT=~/work/encore-registry/encore-registry/entries/willmore-2010 v/bin/python -P a1.py
```

```
73 min reps [(np.int64(0), 'e0083'), (np.int64(0), 'z0109'), (np.int64(2), 'r0314'), (np.int64(3), 'e0086'), (np.int64(4), 'e0040'), (np.int64(8), 'e0102'), (np.int64(8), 'z0112'), (np.int64(8), 'z0124'), (np.int64(9), 'e0021'), (np.int64(9), 'e0022'), (np.int64(9), 'e0024'), (np.int64(9), 'e0026')]
frac pct [[nan nan nan nan nan nan nan]
 [nan nan nan nan nan nan nan]] [0 0] corr of 2 nan
[]
empty {'bwt': 2, 'bwt_best_mse': 5, 'bwt_fall': 14, 'bwt_fall_mse': 14, 'bwt_no_constant': 2, 'bwt_11_lags': 2, 'contrast_filter': 2, 'bwt_jackknife_mean': 1, 'bwt_random_split_0': 2, 'bwt_random_split_1': 2, 'bwt_random_split_2': 1, 'bwt_random_split_3': 2, 'logistic_aa': 1, 'logistic_ba': 2, 'bwt_whole_image': 2, 'bwt_cs': 2, 'dog': 1, 'pixels': 1, 'linear': 2, 'logistic_ab': 3, 'logistic_bb': 3, 'threshold_aa': 2, 'threshold_ab': 2, 'threshold_ba': 2, 'threshold_bb': 2, 'half_squaring_a': 1, 'half_squaring_b': 3, 'contrast_normalized': 5} capped []
bwt                  E med 0.28 mean 0.37 (n94) | r mean 0.330 med 0.320 | EV cov mean 0.17 med 0.13, corr mean 0.17 med 0.13 | >.1: mean 0.17 med 0.13| test r mean 0.188 med 0.181 iters 123
bwt_best_mse         E med 0.31 mean 0.37 (n91) | r mean 0.329 med 0.332 | EV cov mean 0.17 med 0.13, corr mean 0.17 med 0.13 | >.1: mean 0.17 med 0.13| test r mean 0.185 med 0.181 iters 123
bwt_fall             E med 1.00 mean 0.87 (n82) | r mean 0.202 med 0.195 | EV cov mean 0.07 med 0.05, corr mean 0.07 med 0.05 | >.1: mean 0.07 med 0.05| test r mean 0.115 med 0.110 iters 123
bwt_fall_mse         E med 1.00 mean 0.82 (n82) | r mean 0.254 med 0.234 | EV cov mean 0.11 med 0.07, corr mean 0.11 med 0.07 | >.1: mean 0.11 med 0.07| test r mean 0.148 med 0.129 iters 123
bwt_no_constant      E med 0.27 mean 0.36 (n94) | r mean 0.329 med 0.319 | EV cov mean 0.17 med 0.13, corr mean 0.17 med 0.13 | >.1: mean 0.17 med 0.13| test r mean 0.187 med 0.181 iters 139
bwt_11_lags          E med 0.28 mean 0.40 (n94) | r mean 0.328 med 0.323 | EV cov mean 0.17
[... 26 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry/entries/willmore-2010; python3 - <<'E'
s=open('measures.py').read()
s=s.replace('''    n = np.isfinite(r).sum(1)
    s, q = np.nansum''','''    r = r[np.isfinite(r).sum(1) >= 2]
    if len(r) < 100:  # hardly any frame was repeated
        return np.nan, np.nan
    n = np.isfinite(r).sum(1)
    s, q = np.nansum''')
s=s.replace('''    y = np.nanmean(r, 1)
    c = _corr(pred, y)''','''    k = np.isfinite(r).any(1)
    c = _corr(pred[k], np.nanmean(r[k], 1))''')
open('measures.py','w').write(s)
E
cd $TMPDIR/w; date -u; cat > a2.py <<'E'
import pickle,os,sys,collections,zlib,warnings
warnings.filterwarnings('ignore')
for k in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS'): os.environ[k]='1'
sys.path.insert(0,os.environ['ENT']); import strf as s, measures as M, numpy as np, itertools
from scipy import stats
from concurrent.futures import ProcessPoolExecutor
np.set_printoptions(linewidth=180,precision=3,suppress=True)
C,F=pickle.load(open('fits.pkl','rb')); ids=sorted(F)
R={c:np.concatenate([q['r'] for q in C[c]['val']],1)[10:] for c in ids if C[c]['val']}
def clus(a):
    pipe,exc,coarse,four=a; rng=np.random.default_rng(zlib.crc32(b"willmore-2010/fig4-two-clusters"))
    use=[c for c in ids if F[c]['h'][pipe].any() and (F[c]['h'][pipe][:,M.WAVE]>0).any()]
    H=[F[c]['h'][pipe] for c in use]; V=np.array([M.vector25(h,exc,coarse,four) for h in H]); E=np.array([s.excitation_index(h) for h in H]); S=np.array([M.orientation_sums(h,M.class_length(h)) for h in H])
    lab,ht=M.name_clusters(V,E,S); o=[f'{pipe} exc{exc} coarse{coarse} four{four} n{len(use)}']
    for how in('columns','rows'): o.append('%s p %.3f (%.2f vs %.2f)'%((how,)+(lambda q:(q[1],q[0],q[2]))(M.shuffle_test(V,how,rng,300))))
    for L in 'AB':
        k=np.array([x[0]==L for x in lab]); o.append('%s sub '%L+' '.join('%.3f'%M.shuffle_test(V[k],how,rng,300)[1] for how in('columns','rows')))
    A=np.array([x[0]=='A' for x in lab]); t=stats.ttest_ind(E[A],E[~A],equal_var=False)
    o.append('sizes '+str(dict(collections.Counter(lab)))+' medE A %.2f B %.2f p %.1e'%(np.median(E[A]),np.median(E[~A]),t.pvalue))
    ev={c:M.explained(F[c]['val'][pipe],R[c]) for c in use if c in R}
    for q in(0,1): 
        x=[ev[c][q] for c,a_ in zip(use,A) if c in ev and np.isfinite(ev[c][q])]; y=[bool(a_) for c,a_ in zip(use,A) if c in ev and np.isfinite(ev[c][q])]; x=np.array(x);y=np.array(y); o.append('KW ev%d p %.3f (%.2f %.2f)'%(q,stats.kruskal(x[y],x[~y]).pvalue,np.median(x[y]),np.median(x[~y])))
    o.append('Eanimal KW p %.3f'%stats.kruskal(*[E[[c[0]==z for c in use]] for z in 'erz']).pvalue+str([round(np.median(E[[c[0]==z for c in use]]),2) for z in 'erz']))
    d=M.dip_test(E,rng); o.append('dip %.3f p %.3f'%d)
    T='  sums(exc 0/45/90; sup): '+' | '.join('%s %s'%(l,np.round(S[lab==l].mean(0),2).tolist()) for l in('A1','A2','B1','B2'))
    return '\n   '.join([o[0],'; '.join(o[1:5]),'; '.join(o[5:]),T])
if __name__=='__main__':
    fr=np.array([M.explainable_fraction(R[c]) for c in R]); print('frac',np.nanpercentile(fr,[0,5,10,25,50,75,100],axis=0).T,np.isnan(fr).sum(0),(fr<=0).sum(0))
    J=[('bwt',)+x for x in itertools.product((True,False),(True,False),(False,True))]+[(p,True,True,False) for p in('bwt_best_mse','bwt_no_constant','bwt_11_lags','bwt_whole_image','bwt_jackknife_mean','bwt_random_split_0','bwt_random_split_1')]
    with ProcessPoolExecutor(4) as ex:
        for x in ex.map(clus,J): print(x,flush=True)
E
time ENT=~/work/encore-registry/encore-registry/entries/willmore-2010 v/bin/python -P a2.py
```

```
Fri Dec 25 16:14:26 UTC 2026
frac [[0.4   0.57  0.608 0.783 0.84  0.901 0.973]
 [0.446 0.575 0.649 0.781 0.842 0.902 0.973]] [1 1] [0 0]
bwt excTrue coarseTrue fourFalse n94
   columns p 0.000 (3.66 vs 2.95); rows p 0.000 (3.66 vs 3.25); A sub 0.000 1.000; B sub 0.000 0.103
   sizes {np.str_('A1'): 10, np.str_('A2'): 16, np.str_('B2'): 48, np.str_('B1'): 20} medE A 0.31 B 0.26 p 7.4e-01; KW ev0 p 0.313 (0.32 0.33); KW ev1 p 0.399 (0.13 0.13); Eanimal KW p 0.983[np.float64(0.28), np.float64(0.25), np.float64(0.29)]; dip 0.037 p 0.451
     sums(exc 0/45/90; sup): A1 [[1.32, 0.27, 0.08], [0.15, 0.26, 0.22]] | A2 [[1.3, 0.44, 0.2], [0.2, 0.52, 0.33]] | B1 [[0.74, 0.92, 0.17], [0.2, 0.35, 0.24]] | B2 [[0.75, 0.83, 0.45], [0.27, 0.53, 0.3]]
bwt excTrue coarseTrue fourTrue n94
   columns p 0.000 (3.45 vs 2.80); rows p 0.000 (3.45 vs 3.22); A sub 0.000 1.000; B sub 0.000 0.037
   sizes {np.str_('A1'): 12, np.str_('A2'): 14, np.str_('B2'): 52, np.str_('B1'): 16} medE A 0.31 B 0.26 p 7.4e-01; KW ev0 p 0.313 (0.32 0.33); KW ev1 p 0.399 (0.13 0.13); Eanimal KW p 0.983[np.float64(0.28), np.float64(0.25), np.float64(0.29)]; dip 0.037 p 0.451
     sums(exc 0/45/90; sup): A1 [[1.27, 0.31, 0.13], [0.16, 0.37, 0.21]] | A2 [[1.34, 0.43, 0.18], [0.19, 0.46, 0.36]] | B1 [[0.8, 0.81, 0.14], [0.13, 0.3, 0.19]] | B2 [[0.73, 0.87, 0.44], [0.28, 0.54, 0.31]]
bwt excTrue coarseFalse fourFalse n94
   columns p 0.000 (3.72 vs 2.91); rows p 0.000 (3.72 vs 3.24); A sub 0.000 1.000; B sub 0.000 0.193
   sizes {np.str_('A2'): 19, np.str_('A1'): 11, np.str_('B2'): 48, np.str_('B1'): 16} medE A 0.29 B 0.26 p 9.3e-01; KW ev0 p 0.028 (0.43 0.32); KW ev1 p 0.059 (0.24 0.13); Eanimal KW p 0.983[np.float64(0.28), np.float64(0.25), np.float64(0.29)]; dip 0.037 p 0.433
     sums(exc 0/45/90; sup): A1 [[1.3, 0.42, 0.18], [0.22, 0.51, 0.42]] | A2 [[1.25, 0.45, 0.16], [0.18, 0.4, 0.23]] | B1 [[0.67, 0.94, 0.15], [0.16, 0.29, 0.21]] | B2 [[0.75, 0.83, 0.45], [0.27, 0.53, 0.3]]
bwt excTrue coarseFalse fourTrue n
[... 52 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; date -u; cat > a3.py <<'E'
import pickle,os,sys,collections,zlib,warnings
warnings.filterwarnings('ignore')
for k in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS'): os.environ[k]='1'
sys.path.insert(0,os.environ['ENT']); import strf as s, measures as M, numpy as np
from scipy import stats
np.set_printoptions(linewidth=180,precision=3,suppress=True)
C,F=pickle.load(open('fits.pkl','rb')); ids=sorted(F)
R={c:np.concatenate([q['r'] for q in C[c]['val']],1)[10:] for c in ids if C[c]['val']}
for pipe in ('bwt','bwt_whole_image','bwt_11_lags','bwt_jackknife_mean','bwt_random_split_0','bwt_no_constant','bwt_best_mse'):
  for peak in ((False,True) if pipe=='bwt' else (False,)):
    use=[c for c in ids if (F[c]['h'][pipe][:,M.WAVE]>0).any()]; H=[F[c]['h'][pipe] for c in use]
    V=np.array([M.vector25(h) for h in H]); E=np.array([s.excitation_index(h) for h in H]); S=np.array([M.orientation_sums(h,M.class_length(h)) for h in H]); Sr=np.array([M.orientation_sums(h) for h in H])
    lab,_=M.name_clusters(V,E,S); print('=====',pipe,'peak' if peak else '',dict(collections.Counter(lab)))
    if peak: H=[h[[M.peak_lag(h)]] for h in H]; S=np.array([M.orientation_sums(h)  for h in H]); Sr=S
    for nm,x in(('unit',S),('raw',Sr)):
        su=x[:,1].sum(1); print(nm,'supp',{l:round(su[lab==l].mean(),3) for l in('A1','A2','B1','B2')},'A',su[[a[0]=='A' for a in lab]].mean().round(3),'B',su[[a[0]=='B' for a in lab]].mean().round(3),'exc0/45/90',{l:np.round(x[lab==l][:,0].mean(0),3).tolist() for l in('A1','A2','B1','B2')})
    sh=S[:,0,0]/S[:,0].sum(1); df=(S[:,0,0]-S[:,0,2])/S[:,0].sum(1); a1,a2=lab=='A1',lab=='A2'
    print('a2 broad: share',np.median(sh[a1]).round(3),np.median(sh[a2]).round(3),stats.kruskal(sh[a1],sh[a2]).pvalue,'diff',np.median(df[a1]).round(3),np.median(df[a2]).round(3),stats.kruskal(df[a1],df[a2]).pvalue)
    # fig6f
    sup=[np.clip(-h[:,M.WAVE].sum(0) if False else np.clip(-h[:,M.WAVE],0,None).sum(0),0,None) for h in H]
    def Cx(mask,crf): 
        v=[]; 
        for w in sup:
            a=w[mask&crf].sum(); b=w[mask&~crf].sum(); v.append((a-b)/(a+b) if a+b>0 else np.nan)
        return np.array(v)
    for nm,m,cr in(('a L2',M.SCALE==2,M.CRF),('b L2+3',M.SCALE>=2,M.CRF),('c +L1 crf',M.SCALE>=1,M.CRF|(M.SCALE==1))):
        c=Cx(m,cr); print('6f',nm,'>0: %d of %d, med %.2f'%((c>0).sum(),np.isfinite(c).sum(),np.nanmedian(c)),end='; ')
    # channels
    nets=[h[:,M.WAVE] for h in H]; ex=[M.channels_by_group(np.clip(w,0,None).sum(0)) for w in nets]; sx=[M.channels_by_group(np.clip(-w,0,None).sum(0)) for w in nets]
    A=np.array([l[0]=='A' for l in lab])
    da=np.array([e.max()/e.sum()>.5 for e in ex]); db=np.array([np.sort(e)[-1]>2*np.sort(e)[-2] for e in ex]); print('\nclusterA dominated a %d b %d of %d; A1 medE %.2f supp %s'%(da[A].sum(),db[A].sum(),A.sum(),np.median(E[a1]),S[a1][:,1].mean(0)))
    half=lambda e:int(np.searchsorted(np.cumsum(np.sort(e)[::-1]),e.sum()/2)+1) if e.sum()>0 else 0
    na=np.array([(x>0).sum()>(e>0).sum() for x,e in zip(sx,ex)]); nb=np.array([half(x)>half(e) for x,e in zip(sx,ex)]); print('clusterB sup>exc a %d b %d of %d; med counts %s'%(na[~A].sum(),nb[~A].sum(),(~A).sum(),[np.median([(x>0).sum() for x in np.array(sx)[~A]]),np.median([(x>0).sum() for x in np.array(ex)[~A]])]))
    # diversity
    def six(w,h,sg):
        _,c=M.primary(h) ; rel=M.relative(M.ORI,M.ORI[c]); x=np.clip(sg*w,0,None).sum(0); crf=M.CRF|(M.SCALE==1); return np.array([x[(rel==o)&(crf==k)].sum() for o in(0,45,90) for k in(True,False)])
    Q=np.array([six(w,h,-1) for w,h in zip(nets,H)])[~A]; P=np.array([six(w,h,1) for w,h in zip(nets,H)])[~A]; k=Q.sum(1)>0
    from scipy.spatial.distance import pdist
    print('diverse: strongest class counts',np.bincount(Q[k].argmax(1),minlength=6),k.sum(),'dist sup %.3f exc %.3f'%(pdist(M._unit(Q[k])).mean(),pdist(M._unit(P[k])).mean()))
    n5=[];n10={2:0,3:0}
    for w,h,l,i in zip(nets,H,lab,use):
        z=F[i]['h'][pipe]; pk=z[M.peak_lag(z),M.WAVE]; c=int(np.argmax(pk)); sp=pk<0
        if l=='B2' and pk[c]>0 and M.ORI[c]==0 and M.SCALE[c]==2 and M.CRF[c]:
            crf=M.CRF|(M.SCALE==1)
            if len(set(M.ORI[sp]))>=2 and len(set(M.SCALE[sp]))>=2 and M.CRF[sp].any() and (~M.CRF[sp]&(M.SCALE[sp]>1)).any(): n5.append(i)
        if l[0]=='B':
            x=np.clip(w,0,None).sum(0); T=np.array([[x[(M.SCALE==q)&(M.ORI==o)].sum() for o in(0,45,90,135)] for q in(1,2,3)]); best=[int(t.argmax()) if t.max()>0 else -1 for t in T]
            for o in range(4):
                sc=[q for q in range(3) if best[q]==o]
                m=(M.ORI==(0,45,90,135)[o])&(x>0); 
                if len(sc)>=2 and M.CRF[m&(M.SCALE>1)].any() and (~M.CRF[m&(M.SCALE>1)]).any():
                    n10[2]+=1; n10[3]+=len(sc)==3
    print('fig5b',len(n5),n5[:6],'fig10',n10)
    rv=np.array([M.explained(F[c]['val'][pipe],R[c])[0] if c in R else np.nan for c in use]); rt=np.array([F[c]['test_r'][pipe] for c in use])
    for nm,x in(('val',rv),('test',rt)):
        k=np.isfinite(x); print('8b',nm,k.sum(),'pearson %.3f p %.3g'%stats.pearsonr(E[k],x[k]),'spear %.3f p %.3g'%stats.spearmanr(E[k],x[k]))
# models
base=None
for k in F['e0078']['h']:
    X=np.array([M.explained(F[c]['val'][k],R[c]) for c in R]); q=[np.nanmean(X[:,1]),np.nanmedian(X[:,1]),np.nanmean(X[:,0]),np.nanmedian(X[:,0])]
    base=base or q; print('%-20s'%k,np.round(q,3),'ratio',np.round(np.array(q)/base,2))
mr={c:np.isfinite(R[c]).sum(1).min() for c in R}; g=[c for c in R if mr[c]>=10]; X=np.array([M.explained(F[c]['val']['bwt'],R[c]) for c in g]); print('>=10 reps every frame',len(g),X.mean(0),np.median(X,0))
E
cat > hd.py <<'E'
import fsspec,zipfile,json,numpy as np,collections
from concurrent.futures import ThreadPoolExecutor
d=json.load(open('ls.json')); B='https://crcnsarchive.s3-us-west-2.amazonaws.com/'
def f(u):
    z=zipfile.ZipFile(fsspec.open(B+u,block_size=2**16).open()); o=[]; seen=set()
    for n,s,_,c in d[u]:
        if n.endswith('.imsm') and c not in seen:
            seen.add(c); h=np.frombuffer(z.open(n).read(24),'<u4'); 
            if h[1]==3 and h[3]==2: 
                e=24+int(h[2])*int(h[4])*int(h[5])
                if e!=s: o.append((n,s,e,h.tolist()))
            else: o.append((n,s,h.tolist()))
    return o
for o in ThreadPoolExecutor(8).map(f,[u for u in d if u.startswith('v2-1/V2')]):
    for x in o: print(x)
import pickle
rows,resp,files=pickle.load(open('resp.pkl','rb')); by=collections.defaultdict(list)
for r in rows:
    if r['respfile'] in resp: by[r['stimfile']].append((r['cellid'],r['respfile'],resp[r['respfile']]))
top=[]
for m,L in by.items():
    for i in range(len(L)):
        for j in range(i):
            a,b=L[i][2]['psth'],L[j][2]['psth']; k=np.isfinite(a)&np.isfinite(b)
            if k.sum()>50 and a[k].std()>0 and b[k].std()>0: top.append((np.corrcoef(a[k],b[k])[0,1],m,L[i][1],L[j][1],(L[i][2]['n']==L[j][2]['n']).mean()))
print(sorted(top,reverse=True)[:12]); print('psth_is_mean',max(r['psth_is_mean'] for r in resp.values()), collections.Counter((r['subject'],r['settletimeXms'],r['refreshXhz'],r['lagcorrected']) for r in resp.values()))
E
cat > ld.py <<'E'
import os,time,sys
for k in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS'): os.environ[k]='1'
import numpy as np
sys.path.insert(0,os.environ['ENT']); import v2data as v
a=np.random.randint(0,255,(400,256,256),np.uint8); W={c:v.bins(256,c) for c in (None,3.2,2.5,1.7,2.8,3.4)}
t=time.time(); x=a.astype(np.float32).transpose(0,2,1); m0=x.mean((1,2)); s0=x.std((1,2)); o={c:(w@(x-73.))@w.T for c,w in W.items()}; t1=time.time()
y=a.astype(np.float32); y-=73; f=y.reshape(400,-1); m=f.mean(1); sd=np.sqrt(np.einsum('ij,ij->i',f,f)/f.shape[1]-m**2); w=np.concatenate(list(W.values())); z=(y.reshape(-1,256)@w.T).reshape(400,256,len(W),27)
o2={}
z=z.transpose(0,2,1,3)
for i,(c,q) in enumerate(W.items()): 
    g=z[:,i].transpose(1,0,2).reshape(256,-1); o2[c]=(q@g).reshape(27,400,27).transpose(1,2,0)
t2=time.time(); print(t1-t,t2-t1,max(np.abs(o[c]-o2[c]).max() for c in W),np.abs(s0-sd).max())
E
export ENT=~/work/encore-registry/encore-registry/entries/willmore-2010; v/bin/python -P ld.py; (v/bin/python -P a3.py > a3.txt 2>&1) & v/bin/python -I hd.py; wait; cat a3.txt
```

```
Fri Dec 25 16:15:40 UTC 2026
0.3413112163543701 0.1678602695465088 1.5258789e-05 0.0040740967
('V2Data16/NatRev/r0187A/test.natrev.andros.1.imsm', 26020816, [0, 1, 7228, 3600, 336860180, 336860180])
('V2Data17/NatRev/r0336/natrev-apr-256.index30.1.pixel.imsm', 2147483647, 2149580824, [0, 3, 32800, 2, 256, 256])
[(np.float64(0.8881777468458739), 'natrev2005-160.index60.conf.pixel.imsm', 'e0123.edrev3.008.p1.mat', 'e0123.edrev3.010.p1.mat', np.float64(0.24666666666666667)), (np.float64(0.8458694314051654), 'natrev2005-256.index60.conf.pixel.imsm', 'e0211.ezrev4.002.p1.mat', 'e0211.ezrev4.004.p1.mat', np.float64(0.0)), (np.float64(0.816916284123975), 'natrev2005-192.index60.conf.pixel.imsm', 'e0107.edrev3.006.p1.mat', 'e0107.edrev3.011.p1.mat', np.float64(0.29)), (np.float64(0.6822882640257342), 'natrev2005-192.index60.conf.pixel.imsm', 'e0121.edrev3.015.p1.mat', 'e0121.edrev3.017.p1.mat', np.float64(0.4633333333333333)), (np.float64(0.6740666824434705), 'natrev2005-192.index60.conf.pixel.imsm', 'z0114.ezrev4.002.p1.mat', 'z0111.edrev3.009.p1.mat', np.float64(0.08)), (np.float64(0.6730364192410765), 'natrev2004-128.index60.conf.pixel.imsm', 'e0031.edrev3.002.p1.mat', 'e0030.edrev3.002.p1.mat', np.float64(0.0)), (np.float64(0.5598833596451378), 'natrev2004-160.index60.conf.pixel.imsm', 'e0022.edrev3.002.p1.mat', 'e0060.edrev3.002.p1.mat', np.float64(0.03166666666666667)), (np.float64(0.4520682532512369), 'natrev2005-192.index60.1.pixel.imsm', 'z0114.ezrev4.001.p1.mat', 'z0111.ezrev4.008.p1.mat', np.float64(0.862)), (np.float64(0.4332401507001094), 'natrev2005-192.index60.conf.pixel.imsm', 'e0110.edrev3.006.p1.mat', 'e0107.edrev3.006.p1.mat', np.float64(0.39)), (np.float64(0.4303334585043576), 'natrev2004-256.index60.conf.pixel.imsm', 'e0017.edrev3.003.p1.mat', 'e0047.edrev3.002.p1.mat', np.float64(0.37)), (np.float64(0.4263961797246663), 'natrev2005-192.index60.conf.pixel.imsm', 'e0110.edrev3.006.p1.mat', 'e0107.edrev3.011.p1.mat', np.float64(0.385)), (np.float64(0.4073
[... 120 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry/entries/willmore-2010; python3 - <<'E'
s=open('v2data.py').read()
a=s.index("    ws = {c: bins(side, c) for c in crfs}"); b=s.index("    return dict(img={c: v[:k]")
s=s[:a]+'''    ws = np.array([bins(side, c) for c in crfs])  # ratios x 27 x side
    out = {c: np.empty((n, SIDE, SIDE), np.float16) for c in crfs}
    mean, sd, same, k = np.empty(n, np.float32), np.empty(n, np.float32), 0, 0
    gray = None
    while k < n:
        raw = f.read(min(chunk, n - k) * side * side)
        a = np.frombuffer(raw, np.uint8)
        a = a[: len(a) // (side * side) * side * side].reshape(-1, side, side)  # frame, x, y (column order)
        m = len(a)
        if m == 0:  # the movie is cut short in the archive
            break
        if gray is None:
            gray = float(a[0, 0, 0])
        same += int((a[1:, ::7, ::7] == a[:-1, ::7, ::7]).all((1, 2)).sum())
        x = a.astype(np.float32)
        x -= gray
        flat = x.reshape(m, -1)
        mean[k:k + m] = flat.mean(1)
        sd[k:k + m] = np.sqrt(np.maximum(np.einsum("ij,ij->i", flat, flat) / side ** 2 - mean[k:k + m] ** 2, 0))
        y = (x.reshape(-1, side) @ ws.reshape(-1, side).T).reshape(m, side, len(crfs), SIDE)
        for q, c in enumerate(crfs):
            z = ws[q] @ y[:, :, q].transpose(1, 0, 2).reshape(side, -1)  # x bin by (frame, y bin)
            out[c][k:k + m] = z.reshape(SIDE, m, SIDE).transpose(1, 2, 0)
        k += m
'''+s[b:]
s=s.replace("mean=mean[:k] - gray, sd=sd[:k]","mean=mean[:k], sd=sd[:k]").replace("with each frame's pixel mean and SD.","with each frame's pixel mean and SD.\n    The gray background is subtracted.")
open('v2data.py','w').write(s)
s=open('strf.py').read()
s=s.replace('''        hs, info = boost(Columns(S, y, [train], stop, 10))
        keep("bwt_whole_image", S, hs["best"], info, Sv)
''','''        hs, info = boost(Columns(S, y, [train], stop, 10))
        keep("bwt_whole_image", S, hs["best"], info, Sv)
        for q, seed in enumerate(seeds if "splits" in parts else ()):
            tr, st, te = C0.split("random", np.random.default_rng([seed, cell["index"]]))
            hs, info = boost(Columns(S, y, [tr], st, 10))
            keep(f"bwt_whole_random_split_{q}", S, hs["best"], info, Sv, te=te)
''')
open('strf.py','w').write(s)
E
cd $TMPDIR/w; date -u; cat > ld2.py <<'E'
import os,time,sys,pickle
for k in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS'): os.environ[k]='1'
import numpy as np
sys.path.insert(0,os.environ['ENT']); import v2data as v
mv=pickle.load(open('mov.pkl','rb')); rows,resp,files=pickle.load(open('resp.pkl','rb'))
for n in ('natrev2004-160.index60.conf.pixel.imsm','natrev2004-96.index60.1.pixel.imsm'):
    i,p=[(f[0],f[1]) for f in files if f[1].endswith('/'+n) and f[0] not in v.TARS and 'NatRev' in f[1]][0]
    t=time.time(); m=v.reduce_movie(v.open_zip(v.url(i),2**22).open(p),list(mv[n]['img'])); print(n,time.time()-t,max(np.abs(m['img'][c].astype(float)-mv[n]['img'][c]).max() for c in m['img']),np.abs(m['mean']-mv[n]['mean']).max(),np.abs(m['sd']-mv[n]['sd']).max())
E
cat > full2.py <<'E'
exec(open('full.py').read().split("def f(c)")[0])
def f(c):
    t=time.time(); o=s.fit_cell(C[c],mv,seeds,parts=("whole","splits")); o['sec']=time.time()-t; return o
if __name__=='__main__':
    t=time.time(); Cx,F=pickle.load(open('fits.pkl','rb'))
    with ProcessPoolExecutor(4) as ex:
        for o in ex.map(f,sorted(C,key=lambda c:-sum(len(r['n']) for r in C[c]['est']))):
            for k in ('h','val','test_r','info'): F[o['id']][k].update(o[k])
    pickle.dump((C,F),open('fits.pkl','wb')); print('total',time.time()-t)
E
export ENT=~/work/encore-registry/encore-registry/entries/willmore-2010; v/bin/python -P ld2.py && v/bin/python -P full2.py
cat > a4.py <<'E'
exec(open('a2.py').read().split("if __name__")[0])
if __name__=='__main__':
    J=[(p,True,True,False) for p in ['bwt_whole_image']+[f'bwt_whole_random_split_{q}' for q in range(5)]+[f'bwt_random_split_{q}' for q in range(5)]]
    with ProcessPoolExecutor(4) as ex:
        for x in ex.map(clus,J): print(x,flush=True)
E
v/bin/python -P a4.py; date -u
```

```
Fri Dec 25 16:16:56 UTC 2026
natrev2004-160.index60.conf.pixel.imsm 2.0567049980163574 0.125 7.6293945e-06 0.008842468
natrev2004-96.index60.1.pixel.imsm 5.006422758102417 0.125 7.6293945e-06 0.0026779175
total 489.5712113380432
bwt_whole_image excTrue coarseTrue fourFalse n94
   columns p 0.000 (3.37 vs 3.11); rows p 0.010 (3.37 vs 3.25); A sub 0.000 0.000; B sub 0.000 1.000
   sizes {np.str_('A1'): 18, np.str_('B1'): 17, np.str_('A2'): 40, np.str_('B2'): 19} medE A 0.52 B 0.13 p 1.1e-11; KW ev0 p 0.216 (0.31 0.35); KW ev1 p 0.249 (0.12 0.17); Eanimal KW p 0.650[np.float64(0.33), np.float64(0.38), np.float64(0.28)]; dip 0.080 p 0.000
     sums(exc 0/45/90; sup): A1 [[1.31, 0.42, 0.12], [0.17, 0.34, 0.17]] | A2 [[0.79, 0.83, 0.31], [0.15, 0.3, 0.16]] | B1 [[1.21, 0.48, 0.31], [0.26, 0.63, 0.35]] | B2 [[0.67, 0.88, 0.5], [0.4, 0.82, 0.4]]
bwt_whole_random_split_0 excTrue coarseTrue fourFalse n95
   columns p 0.000 (3.20 vs 2.84); rows p 0.063 (3.20 vs 3.23); A sub 0.000 0.007; B sub 0.080 1.000
   sizes {np.str_('B1'): 11, np.str_('B2'): 25, np.str_('A2'): 34, np.str_('A1'): 25} medE A 0.31 B 0.31 p 1.4e-01; KW ev0 p 0.010 (0.30 0.41); KW ev1 p 0.020 (0.12 0.19); Eanimal KW p 0.596[np.float64(0.31), np.float64(0.51), np.float64(0.24)]; dip 0.063 p 0.007
     sums(exc 0/45/90; sup): A1 [[0.94, 0.69, 0.46], [0.13, 0.31, 0.16]] | A2 [[0.74, 0.92, 0.46], [0.29, 0.55, 0.3]] | B1 [[1.33, 0.4, 0.11], [0.13, 0.37, 0.21]] | B2 [[1.19, 0.51, 0.27], [0.25, 0.53, 0.31]]
bwt_whole_random_split_1 excTrue coarseTrue fourFalse n94
   columns p 0.000 (3.72 vs 3.00); rows p 0.000 (3.72 vs 3.22); A sub 0.000 1.000; B sub 0.000 0.020
   sizes {np.str_('A1'): 15, np.str_('A2'): 15, np.str_('B2'): 39, np.str_('B1'): 25} medE A 0.48 B 0.34 p 2.2e-01; KW ev0 p 0.001 (0.43 0.25); KW ev1 p 0.002 (0.22 0.10); Eanimal KW p 0.400[np.float64(0.46), np.float64(0.42), np.float64(0.34)]; dip 0.048 p 0.099
     sums(exc 0/45/90; sup): A1 [[1.31, 0.36, 0.15], [0.22, 0.38, 0.22]] | A2 [[1.37, 0.46, 0.2
[... 34 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; date -u; cat > prof.py <<'E'
exec(open('t3.py').read().split("if __name__")[0])
import cProfile,pstats
C=cells(); seed=zlib.crc32(b"willmore-2010/strf-prediction-accuracy"); seeds=[seed+1000*k for k in range(5)]
c=sys.argv[1]
for p in (("bwt",),("bwt","splits"),("bwt","logistic"),("whole",),("alt",),("alt","logistic")):
    t=time.time(); o=s.fit_cell(C[c],mv,seeds,parts=p); print(c,p,round(time.time()-t,1),flush=True)
P=cProfile.Profile(); P.enable(); s.fit_cell(C[c],mv,seeds,parts=("bwt",)); P.disable(); pstats.Stats(P).sort_stats('tottime').print_stats(8)
E
(v/bin/python -P prof.py r0329 > p1.txt) & (v/bin/python -P prof.py e0047 >p2.txt) & wait; grep -v "^$" p1.txt p2.txt | cut -c1-130
cat > eh.py <<'E'
import pickle,os,sys
sys.path.insert(0,os.environ['ENT']); import strf as s, numpy as np
C,F=pickle.load(open('fits.pkl','rb'))
for k in ['bwt','bwt_whole_image']+[f'bwt_random_split_{q}' for q in range(5)]:
    E=np.array([s.excitation_index(F[c]['h'][k]) for c in F]); print(k,np.histogram(E[np.isfinite(E)],np.linspace(-1,1,11))[0],'==1',(E==1).sum(),'>.95',(E>.95).sum(),'==-1',(E==-1).sum())
E
v/bin/python -P eh.py
```

```
Exit code 1
Fri Dec 25 16:25:43 UTC 2026
Traceback (most recent call last):
Traceback (most recent call last):
  File "/tmp/claude-1001/w/prof.py", line 1, in <module>
    exec(open('t3.py').read().split("if __name__")[0])
    ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "<string>", line 3, in <module>
  File "<frozen os>", line 717, in __getitem__
KeyError: 'ENT'
  File "/tmp/claude-1001/w/prof.py", line 1, in <module>
    exec(open('t3.py').read().split("if __name__")[0])
    ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "<string>", line 3, in <module>
  File "<frozen os>", line 717, in __getitem__
KeyError: 'ENT'
Traceback (most recent call last):
  File "/tmp/claude-1001/w/eh.py", line 2, in <module>
    sys.path.insert(0,os.environ['ENT']); import strf as s, numpy as np
                      ~~~~~~~~~~^^^^^^^
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
export ENT=~/work/encore-registry/encore-registry/entries/willmore-2010; cd $TMPDIR/w; mv prof.py profl.py
(v/bin/python -P profl.py r0329 > p1.txt 2>&1) & (v/bin/python -P profl.py e0047 >p2.txt 2>&1) & v/bin/python -P eh.py; wait; grep -v "^$" p1.txt p2.txt | cut -c1-130; date -u
```

```
bwt [ 0  0  0  0  3 28 28 12 12 11] ==1 7 >.95 7 ==-1 0
bwt_whole_image [ 0  0  0  0  2 27 24 14  9 18] ==1 15 >.95 15 ==-1 0
bwt_random_split_0 [ 1  0  0  1  3 24 27 14 10 14] ==1 8 >.95 9 ==-1 1
bwt_random_split_1 [ 0  0  0  0  4 27 20 17 10 16] ==1 13 >.95 13 ==-1 0
bwt_random_split_2 [ 0  0  0  0  5 29 21 15  6 19] ==1 13 >.95 13 ==-1 0
bwt_random_split_3 [ 0  0  0  1  5 23 22 18 10 15] ==1 9 >.95 9 ==-1 0
bwt_random_split_4 [ 0  0  0  0  5 24 28 11  9 19] ==1 13 >.95 13 ==-1 0
p1.txt:r0329 ('bwt',) 7.0
p1.txt:r0329 ('bwt', 'splits') 18.2
p1.txt:r0329 ('bwt', 'logistic') 11.1
p1.txt:r0329 ('whole',) 2.1
p1.txt:r0329 ('alt',) 24.0
p1.txt:r0329 ('alt', 'logistic') 24.9
p1.txt:         158949 function calls in 7.032 seconds
p1.txt:   Ordered by: internal time
p1.txt:   List reduced from 105 to 8 due to restriction <8>
p1.txt:   ncalls  tottime  percall  cumtime  percall filename:lineno(function)
p1.txt:      160    5.632    0.035    5.716    0.036 entries/willmore-2010/strf.
p1.txt:       14    0.451    0.032    6.628    0.473 entries/willmore-2010/strf.
p1.txt:        1    0.212    0.212    0.249    0.249 entries/willmore-2010/strf.
[... 25 more lines not kept]
```

**Agent calls Bash**

```bash
cd $ENT 2>/dev/null || cd ~/work/encore-registry/encore-registry/entries/willmore-2010; python3 - <<'E'
s=open('strf.py').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
r('''    def __init__(self, S, y, blocks, stop, nlag=10, batch=8):
        self.S, self.blocks, self.stop, self.nlag, self.batch = S, blocks, stop, nlag, batch
        self.F = S.shape[1]
        self.y, self.col, self.xs = y, {}, {}
''','''    def __init__(self, S, y, blocks, nlag=10, batch=8):
        self.S, self.blocks, self.nlag, self.batch = S, blocks, nlag, batch
        self.F = S.shape[1]
        self.y, self.col = y, {}
''')
r("                self.xs[q] = self.S[self.stop - q // self.F, q % self.F].copy()\n","")
r("        return self.col[j], self.xs[j]\n","        return self.col[j]\n")
r('''def boost(C, leave=None, allowed=None, nlag=None, max_iter=6000):
    """L2Boost on the columns C, without training block `leave`, on the channels `allowed` and the first
    `nlag` lags.
''','''def boost(C, stop, leave=(), allowed=None, nlag=None, max_iter=6000):
    """L2Boost on the columns C, stopped on the frames `stop`, without the blocks `leave`, on the channels
    `allowed` and the first `nlag` lags.
''')
r('''    if leave is not None:
        keep[leave] = False
''','''    keep[list(leave)] = False
''')
r("    ys = C.y[C.stop] - mu\n","    ys = C.y[stop] - mu\n    seen = {}  # the lagged channels at the stopping frames\n")
r('''        col, xs = C.get(j, g if ok is None else np.where(ok, g, 0))
''','''        col = C.get(j, g if ok is None else np.where(ok, g, 0))
        if j not in seen:
            seen[j] = C.S[stop - j // F, j % F]
        xs = seen[j]
''')
r("C = Columns(S, y, np.array_split(train, jackknives), stop, 11)","C = Columns(S, y, np.array_split(train, jackknives), 11)")
r("boost(C, allowed=bwt, nlag=10)\n        for k, h","boost(C, stop, allowed=bwt, nlag=10)\n        for k, h")
r("boost(C, allowed=nodc, nlag=10)","boost(C, stop, allowed=nodc, nlag=10)")
r("boost(C, allowed=bwt)\n","boost(C, stop, allowed=bwt)\n")
r("boost(C, nlag=10)","boost(C, stop, nlag=10)")
r("boost(C, leave=k, allowed=bwt, nlag=10)","boost(C, stop, leave=[k], allowed=bwt, nlag=10)")
r("boost(Columns(S, y, [tr], st, 10), allowed=bwt)","boost(Columns(S, y, [tr]), st, allowed=bwt)")
r("boost(Columns(S, y, [train], stop, 10))","boost(Columns(S, y, [train]), stop)",2)
a=s.index('        for q, seed in enumerate(seeds if "splits" in parts else ()):'); b=s.index('        del S\n    for model in LINEAR_LOSS')
s=s[:a]+'''        if "splits" in parts:
            tenths("bwt_whole_image_tenths", S, Sv)
'''+s[b:]
r('''        if "logistic" in parts:
            for name, loss, base in LOGISTIC:
                if base == "bwt":''','''            tenths("bwt_tenths", S[:, :1458], Sv)
        if "logistic" in parts:
            for name, loss, base in LOGISTIC:
                if base == "bwt":''')
r('''    if "bwt" in parts:
        S, Sv,''','''    def tenths(name, S, Sv):
        """P3 (a) with the two reserved tenths drawn at random, once per seed."""
        blocks = np.array_split(C0.t, 10)
        C = Columns(S, y, blocks)
        for q, seed in enumerate(seeds):
            i, j = np.random.default_rng([seed, cell["index"]]).choice(10, 2, replace=False)
            hs, info = boost(C, blocks[i], leave=(i, j))
            keep(f"{name}_{q}", S, hs["best"], info, Sv, te=blocks[j])

    if "bwt" in parts:
        S, Sv,''')
r("P3 (a): contiguous tenths, the last two reserved (which tenths is\n        a standard choice)","P3 (a): contiguous tenths, the last two reserved (which tenths\n        the paper does not say; fit_cell also draws them at random)")
r("PATIENCE = 200  # iterations without a better prediction before the search for the best one ends (assumption)","PATIENCE = 200  # iterations without a better prediction that end the search for the best one (assumption)")
open('strf.py','w').write(s)
E
cd $TMPDIR/w; python3 - <<'E'
s=open('full2.py').read()
s=s.replace('parts=("whole","splits"))','parts=("bwt","splits","whole"))').replace("            for k in ('h','val','test_r','info'): F[o['id']][k].update(o[k])","            old=F[o['id']]\n            for k in list(old['h']):\n                if k in o['h'] and not np.allclose(old['h'][k],o['h'][k],atol=1e-6): print('changed',o['id'],k)\n            for k in ('h','val','test_r','info'):\n                for q in [q for q in old[k] if 'whole_random' in q]: del old[k][q]\n                old[k].update(o[k])")
open('full2.py','w').write(s)
E
v/bin/python -P full2.py; sed -i "s/for p in \['bwt_whole_image'\].*for q in range(5)\]\]/for p in [f'bwt_tenths_{q}' for q in range(5)]+[f'bwt_whole_image_tenths_{q}' for q in range(5)]]/" a4.py; v/bin/python -P a4.py | cut -c1-260 | grep -v sums; date -u
```

```
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
FileNotFoundError: [Errno 2] No such file or directory: 'strf.py'
Traceback (most recent call last):
  File "/tmp/claude-1001/w/full2.py", line 1, in <module>
    exec(open('full.py').read().split("def f(c)")[0])
    ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "<string>", line 3, in <module>
  File "<string>", line 3, in <module>
  File "<frozen os>", line 717, in __getitem__
KeyError: 'ENT'
Traceback (most recent call last):
  File "/tmp/claude-1001/w/a4.py", line 1, in <module>
    exec(open('a2.py').read().split("if __name__")[0])
    ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "<string>", line 4, in <module>
  File "<frozen os>", line 717, in __getitem__
KeyError: 'ENT'
Fri Dec 25 16:27:49 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry/entries/willmore-2010 && python3 - <<'E'
s=open('strf.py').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
r('''    def __init__(self, S, y, blocks, stop, nlag=10, batch=8):
        self.S, self.blocks, self.stop, self.nlag, self.batch = S, blocks, stop, nlag, batch
        self.F = S.shape[1]
        self.y, self.col, self.xs = y, {}, {}
''','''    def __init__(self, S, y, blocks, nlag=10, batch=8):
        self.S, self.blocks, self.nlag, self.batch = S, blocks, nlag, batch
        self.F = S.shape[1]
        self.y, self.col = y, {}
''')
r("                self.xs[q] = self.S[self.stop - q // self.F, q % self.F].copy()\n","")
r("        return self.col[j], self.xs[j]\n","        return self.col[j]\n")
r('''def boost(C, leave=None, allowed=None, nlag=None, max_iter=6000):
    """L2Boost on the columns C, without training block `leave`, on the channels `allowed` and the first
    `nlag` lags.
''','''def boost(C, stop, leave=(), allowed=None, nlag=None, max_iter=6000):
    """L2Boost on the columns C, stopped on the frames `stop`, without the blocks `leave`, on the channels
    `allowed` and the first `nlag` lags.
''')
r('''    if leave is not None:
        keep[leave] = False
''','''    keep[list(leave)] = False
''')
r("    ys = C.y[C.stop] - mu\n","    ys = C.y[stop] - mu\n    seen = {}  # the lagged channels at the stopping frames\n")
r('''        col, xs = C.get(j, g if ok is None else np.where(ok, g, 0))
''','''        col = C.get(j, g if ok is None else np.where(ok, g, 0))
        if j not in seen:
            seen[j] = C.S[stop - j // F, j % F]
        xs = seen[j]
''')
r("C = Columns(S, y, np.array_split(train, jackknives), stop, 11)","C = Columns(S, y, np.array_split(train, jackknives), 11)")
r("boost(C, allowed=bwt, nlag=10)\n        for k, h","boost(C, stop, allowed=bwt, nlag=10)\n        for k, h")
r("boost(C, allowed=nodc, nlag=10)","boost(C, stop, allowed=nodc, nlag=10)")
r("boost(C, allowed=bwt)\n","boost(C, stop, allowed=bwt)\n")
r("boost(C, nlag=10)","boost(C, stop, nlag=10)")
r("boost(C, leave=k, allowed=bwt, nlag=10)","boost(C, stop, leave=[k], allowed=bwt, nlag=10)")
r("boost(Columns(S, y, [tr], st, 10), allowed=bwt)","boost(Columns(S, y, [tr]), st, allowed=bwt)")
r("boost(Columns(S, y, [train], stop, 10))","boost(Columns(S, y, [train]), stop)",2)
a=s.index('        for q, seed in enumerate(seeds if "splits" in parts else ()):'); b=s.index('        del S\n    for model in LINEAR_LOSS')
s=s[:a]+'''        if "splits" in parts:
            tenths("bwt_whole_image_tenths", S, Sv)
'''+s[b:]
r('''        if "logistic" in parts:
            for name, loss, base in LOGISTIC:
                if base == "bwt":''','''            tenths("bwt_tenths", S[:, :1458], Sv)
        if "logistic" in parts:
            for name, loss, base in LOGISTIC:
                if base == "bwt":''')
r('''    if "bwt" in parts:
        S, Sv,''','''    def tenths(name, S, Sv):
        """P3 (a) with the two reserved tenths drawn at random, once per seed."""
        blocks = np.array_split(C0.t, 10)
        C = Columns(S, y, blocks)
        for q, seed in enumerate(seeds):
            i, j = np.random.default_rng([seed, cell["index"]]).choice(10, 2, replace=False)
            hs, info = boost(C, blocks[i], leave=(i, j))
            keep(f"{name}_{q}", S, hs["best"], info, Sv, te=blocks[j])

    if "bwt" in parts:
        S, Sv,''')
r("P3 (a): contiguous tenths, the last two reserved (which tenths is\n        a standard choice)","P3 (a): contiguous tenths, the last two reserved (which tenths\n        the paper does not say; fit_cell also draws them at random)")
r("PATIENCE = 200  # iterations without a better prediction before the search for the best one ends (assumption)","PATIENCE = 200  # iterations without a better prediction that end the search for the best one (assumption)")
open('strf.py','w').write(s)
E
export ENT=$PWD; cd $TMPDIR/w; v/bin/python -P full2.py; v/bin/python -P a4.py | cut -c1-260 | grep -v sums; date -u
```

```
total 1245.7421398162842
bwt_tenths_0 excTrue coarseTrue fourFalse n96
   columns p 0.000 (3.78 vs 3.13); rows p 0.000 (3.78 vs 3.27); A sub 0.000 0.000; B sub 0.000 0.000
   sizes {np.str_('B1'): 31, np.str_('A1'): 14, np.str_('B2'): 39, np.str_('A2'): 12} medE A 0.76 B 0.26 p 5.2e-08; KW ev0 p 0.021 (0.23 0.36); KW ev1 p 0.044 (0.07 0.15); Eanimal KW p 0.456[np.float64(0.38), np.float64(0.25), np.float64(0.34)]; dip 0.052 p 0.
bwt_tenths_1 excTrue coarseTrue fourFalse n95
   columns p 0.000 (3.59 vs 3.12); rows p 0.000 (3.59 vs 3.26); A sub 0.000 0.167; B sub 0.000 0.000
   sizes {np.str_('B1'): 44, np.str_('A1'): 6, np.str_('B2'): 40, np.str_('A2'): 5} medE A 1.00 B 0.33 p 4.8e-30; KW ev0 p 0.001 (0.04 0.35); KW ev1 p 0.001 (0.00 0.16); Eanimal KW p 0.607[np.float64(0.38), np.float64(0.34), np.float64(0.23)]; dip 0.089 p 0.00
bwt_tenths_2 excTrue coarseTrue fourFalse n95
   columns p 0.000 (3.91 vs 3.05); rows p 0.000 (3.91 vs 3.27); A sub 0.003 0.007; B sub 0.000 0.990
   sizes {np.str_('A1'): 28, np.str_('B2'): 40, np.str_('B1'): 19, np.str_('A2'): 8} medE A 0.72 B 0.18 p 4.9e-14; KW ev0 p 0.834 (0.32 0.34); KW ev1 p 0.683 (0.12 0.14); Eanimal KW p 0.371[np.float64(0.39), np.float64(0.3), np.float64(0.19)]; dip 0.058 p 0.01
bwt_tenths_3 excTrue coarseTrue fourFalse n95
   columns p 0.000 (3.36 vs 2.91); rows p 0.010 (3.36 vs 3.27); A sub 0.000 0.017; B sub 0.000 1.000
   sizes {np.str_('B2'): 10, np.str_('B1'): 21, np.str_('A2'): 47, np.str_('A1'): 17} medE A 0.32 B 0.28 p 2.0e-01; KW ev0 p 0.002 (0.27 0.44); KW ev1 p 0.004 (0.10 0.25); Eanimal KW p 0.624[np.float64(0.31), np.float64(0.22), np.float64(0.28)]; dip 0.063 p 0.
bwt_tenths_4 excTrue coarseTrue fourFalse n96
   columns p 0.000 (3.71 vs 3.16); rows p 0.000 (3.71 vs 3.27); A sub 0.000 0.000; B sub 0.000 0.093
   sizes {np.str_('A1'): 19, np.str_('A2'): 8, np.str_('B2'): 49, np.str_('B1'): 20} medE A 0.71 B 0.28 p 4.5e-05; KW ev0 p 0.661 (0.36 0.34); KW ev1 p 0.857 (0.14 0.14); Eanimal KW p 0.116[np.flo
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; date -u; python3 - <<'E'
import json
n=json.load(open('entries/fouke-2025/reproduce_fouke_2025.ipynb')); print(n['metadata'],n['nbformat'],n['nbformat_minor'])
for i,c in enumerate(n['cells'][:9]+n['cells'][-3:]): print('-----',i,c['cell_type'],c['metadata'],c.get('id')); print(''.join(c['source'])[:2600])
E
grep -n "def check\|error(\|errors.append\|fail(" tools/entry.py | cut -c1-220 | head -90; sed -n 244,313p attempts/fouke-2025-01.yaml; ls schemas; ls entries | grep crcns | head; grep -ln "crcns:" entries/*/entry.yaml | head -3
```

```
Fri Dec 25 16:49:24 UTC 2026
{'kernelspec': {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'}} 4 5
----- 0 markdown {} 55a2264c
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
[... 365 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry/entries/willmore-2010 && python3 - <<'E'
s=open('strf.py').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
a=s.index("    def split(self"); b=s.index("def standardize(")
s=s[:a]+'''    def split(self, how, rng=None):
        """Training, stopping and test frames (P3). 'draw': contiguous tenths, the two reserved ones drawn
        with rng; 'last': the last two tenths; 'frames': frames drawn at random."""
        blocks = np.array_split(self.t if how != "frames" else rng.permutation(self.t), 10)
        i, j = rng.choice(10, 2, replace=False) if how == "draw" else (8, 9)
        train = np.concatenate([b for k, b in enumerate(blocks) if k not in (i, j)])
        return tuple(np.sort(x) for x in (train, blocks[i], blocks[j])), (int(i), int(j))


'''+s[b:]
r('''- Early stopping on a first reserved 10%, a second reserved 10% for testing (Methods, Boosting).
''','''- Early stopping on a first reserved 10%, a second reserved 10% for testing (Methods, Boosting). The
  frames are cut into contiguous tenths, P3 (a). The paper does not say which are reserved, so the two are
  drawn with the seed of the claim strf-prediction-accuracy, and with four more seeds. All claims share the
  fits, so they share these seeds.
''')
a=s.index("    est, val = cell[\"est\"], cell[\"val\"]\n"); b=s.index("    def keep(name, S")
s=s[:a]+'''    est, val = cell["est"], cell["val"]
    C0 = Cell(est)
    y = C0.y
    draws = [np.random.default_rng([seed, cell["index"]]) for seed in seeds]
    (train, stop, test), reserved = C0.split("draw", draws[0])
    out = dict(id=cell["id"], h={}, val={}, test_r={}, info={}, frames=len(C0.t), reserved=reserved)
    tv = np.arange(10, len(val[0]["n"])) if val else None

'''+s[b:]
a=s.index("    def tenths(name, S, Sv):"); b=s.index('    if "bwt" in parts:')
s=s[:a]+'''    def tenths(name, S, Sv):
        """The other draws of the two reserved tenths, and the last two tenths."""
        blocks = np.array_split(C0.t, 10)
        C = Columns(S, y, blocks)
        for q, rng in [(f"draw_{k + 1}", g) for k, g in enumerate(draws[1:])] + [("last_tenths", None)]:
            _, (i, j) = C0.split("draw" if rng else "last", rng)
            hs, info = boost(C, blocks[i], leave=(i, j))
            keep(f"{name}_{q}", S, hs["best"], info, Sv, te=blocks[j])

'''+s[b:]
a=s.index("            for q, seed in enumerate(seeds):\n                tr, st, te"); b=s.index('            tenths("bwt_tenths"')
s=s[:a]+'''            (tr, st, te), _ = C0.split("frames", np.random.default_rng([seeds[0], cell["index"]]))
            hs, info = boost(Columns(S, y, [tr]), st, allowed=bwt)
            keep("bwt_random_frames", S, hs["best"], info, Sv, te=te)
'''+s[b:]
r('tenths("bwt_tenths"','tenths("bwt"'); r('tenths("bwt_whole_image_tenths"','tenths("bwt_whole_image"')
s+='''

def _fit_job(args):
    return fit_cell(args[0], _MOVIES, args[1])


def fit_all(cells, movies, seeds, workers=4):
    """fit_cell for every neuron, the longest recordings first, sharing the movies between processes."""
    global _MOVIES
    _MOVIES = movies
    order = sorted(cells, key=lambda c: -sum(len(r["n"]) for r in c["est"]))
    with ProcessPoolExecutor(workers, mp_context=multiprocessing.get_context("fork")) as ex:
        return {o["id"]: o for o in ex.map(_fit_job, [(c, seeds) for c in order])}
'''
r('"""\nimport numpy as np\n','"""\nimport multiprocessing\nfrom concurrent.futures import ProcessPoolExecutor\n\nimport numpy as np\n')
open('strf.py','w').write(s)
m=open('measures.py').read()
m=m.replace('''def explained(pred, r):''','''def fully_repeated(r):
    """Whether every frame was presented at least 10 times (Methods, Cross-validation of STRFs)."""
    return bool((np.isfinite(r).sum(1) >= 10).all())


def explained(pred, r):''')
m=m.replace('''def shuffle_test(V, how, rng, n=1000, level=0, observed=None):
    """Observed separation, p (share of reshuffles at least as large) and the reshuffled 95th percentile."""
    obs = heights(V)[level] if observed is None else observed
''','''def shuffle_test(V, how, rng, n=1000, observed=None):
    """Observed separation, p (share of reshuffles at least as large) and the reshuffled 95th percentile.
    observed: the height of a lower division, compared with the same level of the reshuffled trees."""
    h = heights(V)
    obs = h[0] if observed is None else observed
    level = int((h > obs * (1 + 1e-9)).sum())
''')
m=m.replace('return lab, dict(top=top, A=a["height"], B=b["height"])','return lab, dict(A=a["height"], B=b["height"])')
m+='''

# --- Every measure of the cluster claims, for one set of STRFs -----------------------------------------------

def seed(claim, k=0):
    """The claim's seed (docs/protocol.md), and the four further ones, k = 1 to 4."""
    return zlib.crc32(f"willmore-2010/{claim}".encode()) + 1000 * k


def _sign_sums(w, s):
    return np.clip(s * w, 0, None).sum(0)


def _half(x):
    """The smallest number of channels that holds half of the summed weight."""
    return int(np.searchsorted(np.cumsum(np.sort(x)[::-1]), x.sum() / 2) + 1) if x.sum() > 0 else 0


def analyse(H, scores, k=0, exc=True, coarse=True, four=False, n=1000):
    """H: neuron -> STRF. scores: neuron -> (r, explained fraction 'cov', 'corr') on the validation set, for
    the neurons that have one. k: which of the five seeds. Returns every number the cluster and excitation
    index claims rest on. Neurons without an excitatory weight have no primary wavelet and are left out."""
    use = [c for c in sorted(H) if (H[c][:, WAVE] > 0).any()]
    hs = [H[c] for c in use]
    W = [h[:, WAVE] for h in hs]
    V = np.array([vector25(h, exc, coarse, four) for h in hs])
    E = np.array([excitation_index(h) for h in hs])
    raw = np.array([orientation_sums(h) for h in hs])
    unit = np.array([orientation_sums(h, class_length(h)) for h in hs])
    lab, ht = name_clusters(V, E, unit)
    A = np.array([x[0] == "A" for x in lab])
    sub = {x: lab == x for x in ("A1", "A2", "B1", "B2")}
    o = dict(neurons=use, dropped=sorted(set(H) - set(use)), E=E, label=lab, raw=raw, unit=unit,
             sizes={x: int(v.sum()) for x, v in sub.items()})
    # fig4-two-clusters, fig4-subclusters
    r1 = np.random.default_rng(seed("fig4-two-clusters", k))
    o["top"] = {q: shuffle_test(V, q, r1, n) for q in ("columns", "rows")}
    r2 = np.random.default_rng(seed("fig4-subclusters", k))
    o["sub"] = {(x, "own", q): shuffle_test(V[A if x == "A" else ~A], q, r2, n)
                for x in "AB" for q in ("columns", "rows")}
    o["sub"].update({(x, "all", q): shuffle_test(V, q, r2, n, observed=ht[x])
                     for x in "AB" for q in ("columns", "rows")})
    # prediction-no-cluster-difference: r2 over explainable, and r itself
    def by(groups, i):
        x = [[scores[c][i] for c, m in zip(use, g) if m and c in scores and np.isfinite(scores[c][i])]
             for g in groups]
        return stats.kruskal(*x).pvalue, [float(np.median(v)) for v in x], [len(v) for v in x]
    o["ev_AB"], o["r_AB"] = by((A, ~A), 1), by((A, ~A), 0)
    o["ev_sub"] = by(list(sub.values()), 1)
    # fig6c, fig6de, fig6bc
    t = stats.ttest_ind(E[A], E[~A], equal_var=False)
    o["welch"] = dict(p=float(t.pvalue), t=float(t.statistic), df=float(t.df),
                      medians=(float(np.median(E[A])), float(np.median(E[~A]))))
    an = {a: E[[c[0] == a for c in use]] for a in sorted({c[0] for c in use})}
    o["animals"] = dict(p=float(stats.kruskal(*an.values()).pvalue),
                        medians={a: (round(float(np.median(v)), 2), len(v)) for a, v in an.items()})
    o["dip"] = dip_test(E, np.random.default_rng(seed("fig6bc-bimodal", k)), n)
    o["dip_no_ones"] = dip_test(E[E < 1], np.random.default_rng(seed("fig6bc-bimodal", k)), n)
    # fig4-a2-broad-orientation
    tot = raw[:, 0].sum(1)
    o["share0"], o["contrast"] = raw[:, 0, 0] / tot, (raw[:, 0, 0] - raw[:, 0, 2]) / tot
    o["broad"] = {q: float(stats.kruskal(o[q][sub["A1"]], o[q][sub["A2"]]).pvalue) for q in ("share0", "contrast")}
    # fig6f-suppression-in-crf
    o["C"] = {}
    for lag in ("all", "peak"):
        sup = [_sign_sums(w if lag == "all" else w[[peak_lag(h)]], -1) for w, h in zip(W, hs)]
        for q, m, crf in (("a", SCALE == 2, CRF), ("b", SCALE >= 2, CRF), ("c", SCALE >= 1, CRF | (SCALE == 1))):
            x = np.array([(s[m & crf].sum(), s[m & ~crf].sum()) for s in sup])
            x = x[x.sum(1) > 0]
            c = (x[:, 0] - x[:, 1]) / x.sum(1)
            o["C"][q, lag] = (int((c > 0).sum()), len(c), float(np.median(c)))
            if q == "a":  # per position: one central square against eight around it
                o["C"]["a per position", lag] = (int((x[:, 0] > x[:, 1] / 8).sum()), len(c), np.nan)
    # wavelet channels
    ex = [channels_by_group(_sign_sums(w, 1)) for w in W]
    su = [channels_by_group(_sign_sums(w, -1)) for w in W]
    o["dominated"] = {"a": sum(e.max() > e.sum() / 2 for e, m in zip(ex, A) if m),
                      "b": sum(np.sort(e)[-1] > 2 * np.sort(e)[-2] for e, m in zip(ex, A) if m)}
    o["more_suppressive"] = {"a": sum((s > 0).sum() > (e > 0).sum() for e, s, m in zip(ex, su, A) if not m),
                             "b": sum(_half(s) > _half(e) for e, s, m in zip(ex, su, A) if not m)}
    o["channel_counts"] = [float(np.median([(x > 0).sum() for x, m in zip(z, A) if not m])) for z in (ex, su)]
    # suppression-diverse: 0, 45 and 90 degrees, inside and outside the CRF
    six = {1: [], -1: []}
    for w, h, m in zip(W, hs, A):
        if not m and (w < 0).any():
            rel, crf = relative(ORI, ORI[primary(h)[1]]), CRF | (SCALE == 1)
            for s in (1, -1):
                x = _sign_sums(w, s)
                six[s].append([x[(rel == a) & (crf == b)].sum() for a in (0, 45, 90) for b in (True, False)])
    six = {s: _unit(np.array(v)) for s, v in six.items()}
    o["diverse"] = dict(strongest=np.bincount(six[-1].argmax(1), minlength=6), n=len(six[-1]),
                        distance=(float(pdist(six[-1]).mean()), float(pdist(six[1]).mean())))
    # fig5b-v2-example, fig10-frequency-pooling
    o["fig5b"], o["pool2"], o["pool3"] = [], [], []
    crf = CRF | (SCALE == 1)
    for c, w, h, x in zip(use, W, hs, lab):
        p = w[peak_lag(h)]
        j, s = int(np.argmax(p)), p < 0
        if x == "B2" and p[j] > 0 and ORI[j] == 0 and SCALE[j] == 2 and CRF[j] and s.any():
            if len(set(ORI[s])) > 1 and len(set(SCALE[s])) > 1 and crf[s].any() and (~crf[s]).any():
                o["fig5b"].append(c)
        if x[0] == "B":
            e = _sign_sums(w, 1)
            t = np.array([[e[(SCALE == q) & (ORI == a)].sum() for a in (0, 45, 90, 135)] for q in (1, 2, 3)])
            best = np.where(t.max(1) > 0, t.argmax(1), -1)
            for a in range(4):
                q = np.flatnonzero(best == a) + 1
                on = (e > 0) & (ORI == (0, 45, 90, 135)[a]) & np.isin(SCALE, q)
                if len(q) > 1 and crf[on].any() and (~crf[on]).any():
                    o["pool2"].append((c, (0, 45, 90, 135)[a]))
                    if len(q) == 3:
                        o["pool3"].append((c, (0, 45, 90, 135)[a]))
    return o


def mean_by_cluster(o, what="raw"):
    """Mean and SEM over the neurons of each subcluster of the sums of Figure 7."""
    x = o[what]
    out = {}
    for g in ("A1", "A2", "B1", "B2"):
        v = x[o["label"] == g]
        out[g] = dict(exc=v[:, 0].mean(0), sup=v[:, 1].mean(0), total=float(v[:, 1].sum(1).mean()),
                      sem=float(v[:, 1].sum(1).std(ddof=1) / np.sqrt(len(v))) if len(v) > 1 else np.nan)
    return out


def judge(o, reading="adopted"):
    """Outcome of each cluster and excitation index claim by its criterion, with the adopted readings (R:
    reproduced, P: partially, N: not). Claims on two areas or the combined sample are judged on V2 alone."""
    w, m = o["welch"], mean_by_cluster(o)
    s = {g: v["total"] for g, v in m.items()}
    zero = sum(int(np.argmax(v["exc"]) == 0) for v in m.values())
    subs = sum(o["sub"][x, "own", "columns"][1] < .05 for x in "AB")
    nA, nB = sum(o["sizes"][g] for g in ("A1", "A2")), sum(o["sizes"][g] for g in ("B1", "B2"))
    single = [max(o["dominated"].values()) > nA / 2,
              np.median(o["E"][o["label"] == "A1"]) > 0 and int(np.argmax(m["A1"]["sup"])) == 2]
    rank = lambda k: {0: "N", 1: "P", 2: "R"}[k]
    p1 = o["top"]["columns"][1]
    lower = w["medians"][1] < w["medians"][0]
    order = min(s["B1"], s["B2"]) > max(s["A1"], s["A2"]) and s["B2"] >= s["B1"]
    x = o["raw"][:, 1].sum(1)
    isA = np.array([g[0] == "A" for g in o["label"]])
    return {
        "fig4-two-clusters": "R" if p1 < .001 else "P" if p1 < .01 else "N",
        "fig4-subclusters": rank(subs),
        "prediction-no-cluster-difference": "R" if o["ev_AB"][0] >= .05 else "N",
        "fig7-suppression-by-subcluster": "R" if order else "P" if x[~isA].mean() > x[isA].mean() else "N",
        "fig7-excitation-similar": "R" if zero == 4 else "P" if zero == 3 else "N",
        "fig4-a2-broad-orientation": "R" if max(o["broad"].values()) < .05 else "N",
        "fig6bc-bimodal (V2)": "yes" if o["dip"][1] < .05 else "no",
        "fig6c-cluster-b-more-suppressed": "N" if not lower or w["p"] >= .05 else "R" if w["p"] < .001 else "P",
        "fig6de (V2 differs)": "yes" if o["animals"]["p"] < .05 else "no",
        "fig6f-suppression-in-crf": "R" if o["C"]["a", "all"][0] > o["C"]["a", "all"][1] / 2 else "N",
        "cluster-a-single-channel": rank(sum(map(bool, single))),
        "fig5b-v2-example": "R" if o["fig5b"] else "N",
        "cluster-b-few-excitatory-many-suppressive": "R" if o["more_suppressive"]["a"] > nB / 2 else "N",
        "fig10-frequency-pooling": "R" if o["pool2"] else "N",
    }
'''
m=m.replace("import itertools\n\nimport diptest\nimport numpy as np\n","import itertools\nimport zlib\n\nimport diptest\nimport numpy as np\nfrom scipy import stats\n").replace('def judge(o, reading="adopted"):','def judge(o):')
open('measures.py','w').write(m)
E
cat > requirements.in <<'E'
aiohttp
diptest
fsspec
matplotlib
numpy
pandas
requests
scipy
E
cat > entry.yaml <<'E'
schema_version: 1
name: willmore-2010
type: reproduction
title: Suppressive tuning of V2 neurons to natural images (Willmore et al. 2010)
description: Tests the V2 findings of Willmore, Prenger and Gallant (2010) on CRCNS data set v2-1. It
  fits the rectified Berkeley wavelet transform model by boosting to 96 V2 neurons shown rapid sequences of
  natural images, scores it on repeated validation images, compares it with alternative models, and
  tests the clusters of neurons and the distribution of the excitation index. The V1 neurons
  of the paper are not in the data set.
license: Apache-2.0
notebooks:
- path: reproduce_willmore_2010.ipynb
  title: Reproducing Willmore et al. (2010) from CRCNS v2-1
  runtime_minutes: 45
helpers:
- v2data.py
- strf.py
- measures.py
related:
- id: crcns:v2-1/unversioned
  relation: uses_data
- id: doi:10.1523/jneurosci.4099-09.2010
  relation: reproduces
E
cat > $TMPDIR/w/t5.py <<'E'
import os,sys,time,pickle
for k in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS'): os.environ[k]='1'
sys.path.insert(0,os.environ['ENT']); sys.argv=['x']; exec(open('t3.py').read().split("if __name__")[0]); import measures as M
if __name__=='__main__':
    Cx,F=pickle.load(open('fits.pkl','rb')); t=time.time()
    R={c:np.concatenate([q['r'] for q in Cx[c]['val']],1)[10:] for c in F if Cx[c]['val']}; good=[c for c in R if M.fully_repeated(R[c])]
    H={c:F[c]['h']['bwt_tenths_0'] for c in F}; sc={c:M.explained(F[c]['val']['bwt_tenths_0'],R[c]) for c in good}
    o=M.analyse(H,sc); print(time.time()-t); [print(k,v) for k,v in o.items() if k not in('neurons','E','label','raw','unit','share0','contrast')]; print(M.judge(o)); print(np.median(o['E']))
    C=cells(); sd=[M.seed('strf-prediction-accuracy',k) for k in range(5)]; t=time.time(); f=s.fit_cell(C['e0049'],mv,sd); print(time.time()-t,f['reserved'],{k:round(s.excitation_index(h),2) for k,h in f['h'].items()})
E
export ENT=$PWD; cd $TMPDIR/w; v/bin/python -W ignore -P t5.py; date -u
```

```
2.9770658016204834
dropped []
sizes {'A1': 14, 'A2': 12, 'B1': 31, 'B2': 39}
top {'columns': (3.780343083830918, 0.0, 3.147049640996496), 'rows': (3.780343083830918, 0.0, 3.2874949085085317)}
sub {('A', 'own', 'columns'): (2.8093926073808864, 0.0, 2.459918186495864), ('A', 'own', 'rows'): (2.8093926073808864, 0.0, 2.477474104439235), ('B', 'own', 'columns'): (3.368116523890752, 0.0, 2.7134424358295615), ('B', 'own', 'rows'): (3.368116523890752, 0.0, 3.017023620381637), ('A', 'all', 'columns'): (2.8093926073808864, 0.0, 2.5208137427309154), ('A', 'all', 'rows'): (2.8093926073808864, 0.106, 2.8433456954767236), ('B', 'all', 'columns'): (3.3681165238907513, 0.0, 2.7474049434515613), ('B', 'all', 'rows'): (3.3681165238907513, 0.0, 3.0083553186664123)}
ev_AB (np.float64(0.19367635965668487), [0.06263075681668487, 0.13086822071719786], [11, 39])
r_AB (np.float64(0.19367635965668487), [0.2276819944381714, 0.3369138836860657], [11, 39])
ev_sub (np.float64(0.017151756235956207), [0.014491075394213767, 0.1662301242758225, 0.22477947254812636, 0.1257328150644142], [5, 6, 19, 20])
welch {'p': 5.205180389186557e-08, 't': 6.729069996992872, 'df': 38.76729436360012, 'medians': (0.7617020905017853, 0.2593160420656204)}
animals {'p': 0.4564674086532693, 'medians': {'e': (0.38, 65), 'r': (0.25, 16), 'z': (0.34, 15)}}
dip (0.052083333333333336, 0.053)
dip_no_ones (0.04262640166606197, 0.294)
broad {'share0': 4.5017128286417574e-05, 'contrast': 0.0019570516888052225}
C {('a', 'all'): (16, 73, -0.5000000596046448), ('a per position', 'all'): (42, 73, nan), ('b', 'all'): (6, 84, -0.5812255144119263), ('c', 'all'): (10, 86, -0.5), ('a', 'peak'): (24, 46, 0.1428571343421936), ('a per position', 'peak'): (28, 46, nan), ('b', 'peak'): (11, 74, -0.676086962223053), ('c', 'peak'): (21, 79, -0.45454540848731995)}
dominated {'a': np.int64(4), 'b': np.int64(9)}
more_suppressive {'a': np.int64(25), 'b': 47}
channel_counts [47.5, 40.0]
diverse {'strongest': array([ 1,  5,  4, 55,  0,  5]), 'n': 70,
[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/w/nb && cd $TMPDIR/w/nb && cat > cells.py <<'PYEOF'
# (kind, tag, source); text keys T["..."] come from text.py
CELLS = []
def md(s): CELLS.append(("markdown", None, s.strip("\n")))
def code(s, tag=None): CELLS.append(("code", tag, s.strip("\n")))

md(T["header"])
code('''
import os

for k in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[k] = "1"  # many small fits run in parallel processes
import collections
import itertools
import time
import warnings

import fsspec
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats
from scipy.cluster.hierarchy import dendrogram, linkage
from scipy.spatial.distance import pdist

import measures as M
import strf
import v2data

pd.set_option("display.width", 200, "display.max_columns", 40, "display.max_rows", 200)
warnings.filterwarnings("ignore", category=RuntimeWarning)
started = time.time()


def clock(what):
    print(f"[{(time.time() - started) / 60:.1f} min] {what}")
''')
md("## Loading\n\nSummary files and responses first, then the 60 Hz movies, each reduced to 27 x 27 pixels as it is read.")
code('''
rows, resp, files = v2data.load_responses()  # CRCNS v2-1, unversioned
clock(f"{len(rows)} natural image runs listed, {len(resp)} of them at 60 Hz read")
''', "load-responses")
code('''
def choose_cells(rows, resp, low=2, high=4):
    """Neurons with a training movie that changes image every 16.7 ms and is `low` to `high` CRF diameters wide."""
    cells = {}
    for r in rows:
        if r["respfile"] in resp and low <= float(r["stimfilecrf"]) <= high:
            c = cells.setdefault(r["cellid"], dict(id=r["cellid"], est=[], val=[]))
            c["val" if "conf" in r["stimfile"] else "est"].append(
                dict(resp[r["respfile"]], movie=r["stimfile"], crf=float(r["stimfilecrf"]), file=r["respfile"]))
    cells = [c for _, c in sorted(cells.items()) if c["est"]]
    for i, c in enumerate(cells):
        c["index"] = i
        c["est"].sort(key=lambda r: r["file"])
    return cells


cells = choose_cells(rows, resp)
used = {r["file"] for c in cells for r in c["est"] + c["val"]}
print(len(cells), "neurons,", len(used), "runs")
''')
code('''
movies = v2data.load_movies([r for r in rows if r["respfile"] in used], files)
clock(f"{len(movies)} movies read, {sum(m['read'] for m in movies.values())} images")
''', "load-movies")

md("## Data check")
code('''
area = collections.Counter(r["area"] for r in rows)
print("Runs by area:", dict(area), "; cells with natural image runs:", len({r["cellid"] for r in rows}))
hz = pd.DataFrame([dict(cell=r["cellid"], animal=r["cellid"][0], hz=float(r["stimspeedid"]),
                        kind="validation" if "conf" in r["stimfile"] else "training") for r in rows])
print("\\nCells by stated image rate and kind of movie:")
print(hz.groupby(["hz", "kind"]).cell.nunique().unstack(fill_value=0).to_string())
table = pd.DataFrame([dict(cell=c["id"], animal=c["id"][0], runs=len(c["est"]),
                           frames=sum(int((r["n"] > 0).sum()) for r in c["est"]), movie_images=sum(len(r["n"]) for r in c["est"]),
                           crf_ratio=c["est"][0]["crf"], ppd=c["est"][0]["monXppd"],
                           side=movies[c["est"][0]["movie"]]["side"],
                           ecc=np.hypot(c["est"][0]["centerXx"] - c["est"][0]["fx"], c["est"][0]["centerXy"] - c["est"][0]["fy"]) / c["est"][0]["monXppd"]
                           if np.size(c["est"][0]["fx"]) == 1 and np.size(c["est"][0]["centerXx"]) == 1 else np.nan,
                           spikes_per_s=60 * float(np.nanmean(np.concatenate([r["psth"] for r in c["est"]]))),
                           validation=len(c["val"])) for c in cells])
table["crf_deg"] = table.side / table.crf_ratio / table.ppd
print(f"\\nThe {len(cells)} neurons used, by animal:")
print(table.groupby("animal").agg(neurons=("cell", "size"), with_validation=("validation", lambda v: (v > 0).sum()),
                                  median_frames=("frames", "median"), min_frames=("frames", "min"), max_frames=("frames", "max"),
                                  median_rate=("spikes_per_s", "median")).round(1).to_string())
print("\\nRanges over neurons (min, median, max):")
for k in ("crf_ratio", "crf_deg", "frames", "movie_images", "spikes_per_s"):
    print(f"  {k}: {table[k].min():.2f}, {table[k].median():.2f}, {table[k].max():.2f}")
print("Paper: CRF diameters 0.5 to 10.4 deg, median 2.2 (V1 and V2 together); patches 2 to 4 CRF diameters; 8000 to 80,000 images")
print("\\nPSTH unit: spikes per 16.7 ms frame. Largest value", max(float(np.nanmax(r["psth"])) for r in resp.values()),
      "; negative values:", sum(int((r["psth"] < 0).sum()) for r in resp.values()),
      "; largest difference between psth and the mean of the trials in r:", max(r["psth_is_mean"] for r in resp.values()))
print("Start of trials discarded (header settletime, ms):", sorted({int(r["settletimeXms"]) for r in resp.values()}),
      "; display rate (Hz):", sorted({int(r["refreshXhz"]) for r in resp.values()}))
''', "sanity")
md(T["check1"])
code('''
m = pd.DataFrame([dict(movie=k, side=v["side"], frames=v["frames"], read=v["read"], repeated=v["repeats"], gray=v["gray"],
                       sd=float(np.median(v["sd"]))) for k, v in movies.items()])
print(f"{len(m)} movies: sides {sorted(m.side.unique().tolist())}, frames {sorted(m.frames.unique().tolist())}, all read whole: {bool((m.frames == m['read']).all())}")
print("Frames equal to the one before (one pixel in seven compared):", int(m.repeated.sum()), "of", int(m['read'].sum()))
print("Median pixel SD of an image, range over movies:", m.sd.min().round(1), "to", m.sd.max().round(1), "; gray levels", sorted(m.gray.unique().tolist()))
shared = 0
for c in cells:
    if c["val"]:
        a = {x.tobytes() for x in movies[c["val"][0]["movie"]]["img"][None]}
        shared += any(x.tobytes() in a for r in c["est"] for x in movies[r["movie"]]["img"][None])
print("Neurons whose training movies contain a validation image:", shared, "of", sum(bool(c["val"]) for c in cells))
pairs = []
by = collections.defaultdict(list)
for c in cells:
    for r in c["est"] + c["val"]:
        by[r["movie"]].append((c["id"], r["file"], r["psth"], r["n"]))
for movie, x in by.items():
    for a, b in itertools.combinations(x, 2):
        k = (a[3] > 0) & (b[3] > 0)
        if k.sum() > 300 and a[2][k].std() > 0 and b[2][k].std() > 0:
            pairs.append((round(float(np.corrcoef(a[2][k], b[2][k])[0, 1]), 3), a[1], b[1], a[0] == b[0]))
pairs.sort(reverse=True)
print(f"\\nPairs of runs on the same movie: {len(pairs)}. Highest PSTH correlations (last column: same neuron):")
for p in pairs[:6]:
    print("  ", *p)
''', "sanity")
md(T["check2"])
md("### Problems in the data\n\nEach cell shows one finding of the attempt record.")
code('''
# rows: every summary row of the NatRev runs, from v2data.load_responses()
print("v2-1, area field of the", len(rows), "natural image runs:", dict(collections.Counter(r["area"] for r in rows)))
z = v2data.open_zip(v2data.BUCKET + "pvc-4/crcns-pvc4-data.zip")  # the lab's V1 data set, metadata only
v1 = [r for n in z.namelist() if "/NatRev/" in n and "summary" in n for r in v2data.read_summary(z.read(n))]
print("pvc-4:", len({r["cellid"] for r in v1}), "cells with natural image runs, area", dict(collections.Counter(r["area"] for r in v1)))
print("  display rate (Hz):", sorted({r["stimspeedid"] for r in v1}), "; frames per run:", min(r["resplen"] for r in v1), "to", max(r["resplen"] for r in v1))
print("  runs of 600 frames with repeats:", sum(r["resplen"] == 600 and r["repcount"] >= 2 for r in v1))
print("Paper: 46 V1 neurons, 60 Hz, 8000 to 80,000 training images, 600 validation images shown at least 10 times")
''', "finding-no-v1")
code('''
sixty = {r["cellid"] for r in rows if float(r["stimspeedid"]) == 60 and "conf" not in r["stimfile"]}
fast = {r["cellid"] for r in rows if v2data.NAT60.search(r["stimfile"]) and "conf" not in r["stimfile"]}
print("cells with natural image runs:", len({r["cellid"] for r in rows}), "; with a training movie at 60 Hz:", len(sixty))
print("  with a new image in every frame (index60 movies):", len(fast), "; animals", dict(collections.Counter(c[0] for c in sorted(fast))))
for lo, hi in ((0, 99), (2, 4), (2, 3.5), (2.5, 4)):
    c = choose_cells(rows, resp, lo, hi)
    print(f"  and patches of {lo} to {hi} CRF diameters:", len(c), "; animals", dict(collections.Counter(x["id"][0] for x in c)))
z = v2data.open_zip(v2data.url(11 if any(r["archive"] == 11 and "indexfast" in r["stimfile"] for r in rows) else next(r["archive"] for r in rows if "indexfast" in r["stimfile"])))
n = next(x for x in z.namelist() if "indexfast" in x and "/NatRev/" in x)
with z.open(n) as f:
    side = int(np.frombuffer(f.read(24), "<u4")[4])
    a = np.frombuffer(f.read(300 * side * side), np.uint8).reshape(300, -1)
print("indexfast movie", n.split("/")[-1], ": share of the first 300 frames equal to the one before:", round(float((a[1:] == a[:-1]).all(1).mean()), 2))
print("Paper: 96 V2 neurons of three animals; a new image in every 16.7 ms frame; patches of two to four CRF diameters")
''', "finding-sample-not-marked")
code('''
val = pd.DataFrame([dict(cell=c["id"], animal=c["id"][0], images_shown=int((sum(r["n"] for r in c["val"]) > 0).sum()),
                         least=int(sum(r["n"] for r in c["val"])[10:].min()), median=float(np.median(sum(r["n"] for r in c["val"])[10:])))
                    for c in cells if c["val"]])
print("neurons with a 60 Hz validation run:", len(val), "of", len(cells))
print("  every scored image shown at least 10 times:", int((val.least >= 10).sum()), "; at least 8 times:", int((val.least >= 8).sum()))
print("  fewest presentations below 8:", val[val.least < 8].drop(columns="animal").to_string(index=False), sep="\\n")
print("Paper: 600 validation images presented at least 10 times to each neuron")
''', "finding-validation-missing")
code('''
n = pd.Series({c["id"]: sum(int((r["n"] > 0).sum()) for r in c["est"]) for c in cells}).sort_values()
print("training images with a response, neurons below 8000:", int((n < 8000).sum()), "of", len(n), "; below 7000:", int((n < 7000).sum()))
print("ten shortest:", n.head(10).to_dict(), "; longest:", n.tail(1).to_dict())
print("images in the movies shown to them: fewest", min(sum(len(r["n"]) for r in c["est"]) for c in cells))
print("Paper: a training set of 8000 to 80,000 images")
''', "finding-training-short")
code('''
z = v2data.open_zip(v2data.url(17))
x = next(i for i in z.infolist() if i.filename.endswith("r0336/natrev-apr-256.index30.1.pixel.imsm"))
h = np.frombuffer(z.open(x).read(24), "<u4")
print(x.filename, "holds", x.file_size, "bytes; its header states", int(h[2]), "frames of", int(h[4]), "x", int(h[5]), "=", 24 + int(h[2]) * int(h[4]) * int(h[5]), "bytes")
print("2**31 - 1 =", 2**31 - 1, "; whole frames in the file:", (x.file_size - 24) // int(h[4] * h[5]))
print("runs with a CRF ratio (stimfilecrf) of 0:", sorted({(r["cellid"], r["stimfile"]) for r in rows if float(r["stimfilecrf"]) == 0}))
''', "finding-truncated-movie")

md(T["method"])
code('''
SEEDS = [M.seed("strf-prediction-accuracy", k) for k in range(5)]
fits = strf.fit_all(cells, movies, SEEDS)
clock(f"{len(fits)} neurons fitted")
''', "fits")
code('''
ids = sorted(fits)
trials = {c["id"]: np.concatenate([r["r"] for r in c["val"]], 1)[10:] for c in cells if c["val"]}  # scored frames
full = [c for c in sorted(trials) if M.fully_repeated(trials[c])]
names = list(fits[ids[0]]["h"])
score = {k: {c: M.explained(fits[c]["val"][k], trials[c]) for c in trials} for k in names}


def weights(name, c):
    h = fits[c]["h"][name]
    return h[:, :1458] if name == "contrast_filter" else h  # the contrast filter is not a wavelet


def index(name):
    return np.array([strf.excitation_index(weights(name, c)) for c in ids])


frac = np.array([M.explainable_fraction(trials[c]) for c in full])
print("Validation sets with at least 10 presentations of every image:", len(full), "of", len(trials))
print("Explainable fraction of the variance of the mean response, 'cov' and 'corr' (min, median, max):",
      np.percentile(frac[:, 0], [0, 50, 100]).round(2), np.percentile(frac[:, 1], [0, 50, 100]).round(2))
fit = pd.DataFrame({k: dict(empty=sum(not fits[c]["h"][k].any() for c in ids),
                            capped=sum(bool(fits[c]["info"][k].get("capped")) for c in ids),
                            median_steps=np.median([fits[c]["info"][k].get("best", np.nan) for c in ids]),
                            median_nonzero=np.median([(fits[c]["h"][k] != 0).sum() for c in ids])) for k in names}).T
print("\\nFits: STRFs left empty, fits stopped by the iteration limit, steps taken and nonzero weights")
print(fit.to_string())
# Do stimulus and response share a clock? The prediction is compared with the response shifted by whole frames.
lagged = {s: np.mean([strf._corr(np.roll(fits[c]["val"]["bwt"], s)[5:-5], np.nanmean(trials[c], 1)[5:-5]) for c in full]) for s in range(-4, 5)}
print("\\nMean validation r with the prediction shifted by -4 to 4 frames:", {k: round(float(v), 3) for k, v in lagged.items()})
print("Peak latency t' of the STRFs, neurons per lag (frames of 16.7 ms):",
      dict(sorted(collections.Counter(M.peak_lag(fits[c]["h"]["bwt"]) for c in ids if fits[c]["h"]["bwt"].any()).items())))
''', "sanity")
md(T["check3"])

md("## Prediction of responses\n\n" + T["q_pred"])
code('''
READ = ["bwt"] + [f"bwt_draw_{k}" for k in range(1, 5)] + ["bwt_last_tenths", "bwt_random_frames", "bwt_whole_image", "bwt_no_constant",
        "bwt_11_lags", "bwt_best_mse", "bwt_fall", "bwt_fall_mse", "bwt_jackknife_mean"]


def summary(k, who):
    x = np.array([score[k][c] for c in who])
    return {"r mean": x[:, 0].mean(), "r median": np.median(x[:, 0]), "EV mean": np.nanmean(x[:, 1]), "EV median": np.nanmedian(x[:, 1]),
            "EV2 mean": np.nanmean(x[:, 2]), "EV2 median": np.nanmedian(x[:, 2])}


pred = pd.DataFrame({k: summary(k, full) for k in READ}).T
print(f"V2, {len(full)} neurons whose validation images were all shown at least 10 times. Paper: 0.30 (tolerance 0.27 to 0.33)")
print("r: correlation with the mean response. EV: r2 over the explainable fraction ('cov'); EV2: the same with 'corr'.")
print(pred.round(3).to_string())
print(f"\\nAll {len(trials)} neurons with a validation run:")
print(pd.DataFrame({k: summary(k, list(trials)) for k in READ[:5]}).T.round(3).to_string())
x = pd.DataFrame([dict(animal=c[0], r=score["bwt"][c][0], EV=score["bwt"][c][1]) for c in full])
print("\\nBy animal, adopted fit:")
print(x.groupby("animal").agg(["size", "mean", "median"]).round(3).to_string())
''', "claim:strf-prediction-accuracy")
md(T["r_strf-prediction-accuracy"])
code('''
r_val = np.array([score["bwt"][c][0] for c in full])
r_test = np.array([fits[c]["test_r"]["bwt"] for c in ids])
print("Paper: typical r about 0.3 (tolerance 0.27 to 0.33), p < 1e-7")
print(f"(a) validation set, {len(r_val)} neurons: median {np.median(r_val):.3f}, mean {r_val.mean():.3f}, range {r_val.min():.3f} to {r_val.max():.3f}")
print(f"(b) second reserved 10%, {len(r_test)} neurons: median {np.median(r_test):.3f}, mean {r_test.mean():.3f}, range {r_test.min():.3f} to {r_test.max():.3f}")
print("Median and mean of (a) by draw of the reserved tenths:", [(round(float(np.median(v)), 3), round(float(np.mean(v)), 3))
      for v in ([score[k][c][0] for c in full] for k in READ[:5])])
n = len(trials[full[0]])
t = 0.3 * np.sqrt((n - 2) / (1 - 0.3 ** 2))
print(f"p of r = 0.3 over {n} validation frames: {2 * stats.t.sf(t, n - 2):.1e}; at the median r measured: "
      f"{2 * stats.t.sf(np.median(r_val) * np.sqrt((n - 2) / (1 - np.median(r_val) ** 2)), n - 2):.1e}")
print("neurons with p < 1e-7 on their own:", int(sum(2 * stats.t.sf(r * np.sqrt((n - 2) / (1 - r * r)), n - 2) < 1e-7 for r in r_val)), "of", len(r_val))
''', "claim:prediction-correlation")
md(T["r_prediction-correlation"])

md("## Alternative models\n\n" + T["q_models"])
code('''
PAPER = {  # model: (paper's V2 explained variance, V1 and V2 median E, fits that read it)
    "Rectified BWT": (.30, .73, .28, ["bwt"]), "BWT + center-surround": (.31, .75, .32, ["bwt_cs"]),
    "Difference-of-Gaussians": (.20, .47, .18, ["dog"]), "Pixels": (.17, .48, .07, ["pixels"]),
    "Positive threshold": (.30, .81, .30, ["threshold_aa", "threshold_ab", "threshold_ba", "threshold_bb"]),
    "Half-squaring": (.10, .91, .47, ["half_squaring_a", "half_squaring_b"]), "Linear": (.09, -.07, .01, ["linear"]),
    "Logistic": (.30, .50, .15, ["logistic_aa", "logistic_ab", "logistic_ba", "logistic_bb"]),
    "Contrast filter": (.29, .58, .28, ["contrast_filter"]), "Contrast normalized": (.24, .63, .38, ["contrast_normalized"])}
MEASURES = ["r mean", "r median", "EV mean", "EV median"]
base = summary("bwt", full)
tab = pd.DataFrame([dict(model=m, fit=k, paper_V2=p[0], **{q: summary(k, full)[q] for q in MEASURES},
                         **{"/BWT " + q: summary(k, full)[q] / base[q] for q in MEASURES}) for m, p in PAPER.items() for k in p[3]])
print(f"V2, {len(full)} neurons; the last four columns are ratios to the rectified BWT (more than 1.10 counts as better)")
print(tab.round(3).to_string(index=False))
alt = tab[tab.fit != "bwt"]
print("\\nLargest ratio of any alternative:", {q: (round(float(alt["/BWT " + q].max()), 3), alt.fit[alt["/BWT " + q].idxmax()]) for q in MEASURES})
everyone = summary("bwt", list(trials))
print(f"The same over all {len(trials)} neurons with a validation run:",
      {q: (lambda s: (round(float(s.max()), 3), s.idxmax()))(pd.Series({k: summary(k, list(trials))[q] / everyone[q] for k in alt.fit})) for q in MEASURES})
one = {q: sum(abs(tab[tab.fit == p[3][0]][q].iloc[0] - p[0]) <= .1 * p[0] + 1e-9 for m, p in PAPER.items() if m not in ("Rectified BWT", "Linear")) for q in MEASURES}
print("V2 values of Table 1 within 10%, of nine, first reading of each model:", one)
''', "claim:table1-bwt-predicts-best")
md(T["r_table1-bwt-predicts-best"])
code('''
lin = summary("linear", full)
others = alt[alt.fit != "linear"]
print("Linear model, V2:", {q: round(float(lin[q]), 3) for q in MEASURES}, "; paper 0.09")
for q in MEASURES:
    s = others.set_index("fit")[q]
    print(f"  {q}: rectified BWT {base[q]:.3f}; lowest other model {s.min():.3f} ({s.idxmin()}); models below the linear one: {s[s < lin[q]].index.tolist()}")
d = np.array([score["bwt"][c][0] - score["linear"][c][0] for c in full])
print(f"  neurons better predicted by the rectified BWT: {(d > 0).sum()} of {len(d)}, Wilcoxon p = {stats.wilcoxon(d).pvalue:.1e}")
e = index("linear")
print(f"Median E of the linear model in V2: {np.nanmedian(e):.2f} (paper 0.01, tolerance 0.064), {np.isfinite(e).sum()} neurons; V1 is not in the data set")
''', "claim:table1-linear-model")
md(T["r_table1-linear-model"])

md("## Clusters of V2 neurons\n\n" + T["q_clusters"])
code('''
H = {k: {c: fits[c]["h"][k] for c in ids} for k in READ + [f"bwt_whole_image_draw_{q}" for q in range(1, 5)] + ["bwt_whole_image_last_tenths"]}
good = {k: {c: score[k][c] for c in full} for k in H}
main = M.analyse(H["bwt"], good["bwt"])
draws = [main] + [M.analyse(H[f"bwt_draw_{k}"], good[f"bwt_draw_{k}"], k) for k in range(1, 5)]
judged = [M.judge(o) for o in draws]
SUB = ("A1", "A2", "B1", "B2")


def by_draw(claim):
    print("Outcome by the criterion under each of the five draws of the reserved tenths (R, P, N or yes/no):", [j[claim] for j in judged])


print("Neurons clustered:", len(main["neurons"]), "; without an excitatory weight:", main["dropped"], "; sizes", main["sizes"])
for q, (h, p, c) in main["top"].items():
    print(f"  {q} reshuffled 1000 times: top separation {h:.2f}, 95th percentile of the null {c:.2f}, p = {p:.3f}" + (" (none as large)" if p == 0 else ""))
print("Under the five seeds (draw and reshuffle), p for columns and rows:", [(o["top"]["columns"][1], o["top"]["rows"][1]) for o in draws])
print("Readings of the 25 classes (primary excitatory or strongest of either sign; coarsest wavelets in or out of the CRF; one channel or four phases):")
readings = {}
for exc, coarse, four in itertools.product((True, False), (True, False), (False, True)):
    o = readings[exc, coarse, four] = M.analyse(H["bwt"], good["bwt"], exc=exc, coarse=coarse, four=four)
    print(f"  excitatory {exc}, coarse in CRF {coarse}, four phases {four}: p {o['top']['columns'][1]:.3f} (columns), {o['top']['rows'][1]:.3f} (rows); sizes {o['sizes']}")
by_draw("fig4-two-clusters")
lab = pd.DataFrame(dict(animal=[c[0] for c in main["neurons"]], cluster=main["label"]))
print("\\nBy animal:")
print(pd.crosstab(lab.animal, lab.cluster).to_string())
V = np.array([M.vector25(H["bwt"][c]) for c in main["neurons"]])
fig, ax = plt.subplots(figsize=(9, 2.8))
dendrogram(linkage(pdist(V), "ward"), ax=ax, no_labels=True, color_threshold=0, above_threshold_color="0.3")
ax.set(ylabel="Ward distance", title="Dendrogram of the V2 neurons (heights 0 to %.2f)" % main["top"]["columns"][0])
plt.show()
''', "claim:fig4-two-clusters")
md(T["r_fig4-two-clusters"])
code('''
print("p of the next division within A and within B (observed height, null 95th percentile):")
for (x, which, q), (h, p, c) in main["sub"].items():
    print(f"  {x}, {'vectors of the cluster' if which == 'own' else 'complete sample, same level of the tree'}, {q}: p = {p:.3f} ({h:.2f}, {c:.2f})")
print("Under the five seeds, within the cluster, columns (A, B):", [tuple(o["sub"][x, "own", "columns"][1] for x in "AB") for o in draws])
print("Under the five seeds, within the cluster, rows (A, B):", [tuple(o["sub"][x, "own", "rows"][1] for x in "AB") for o in draws])
print("Under the eight readings of the classes, columns (A, B):", [tuple(o["sub"][x, "own", "columns"][1] for x in "AB") for o in readings.values()])
by_draw("fig4-subclusters")
''', "claim:fig4-subclusters")
md(T["r_fig4-subclusters"])
code('''
for name, o in [("adopted", main)] + [(f"draw {k}", o) for k, o in enumerate(draws[1:], 1)]:
    p, med, n = o["ev_AB"]
    p2, med2, _ = o["r_AB"]
    p4, med4, n4 = o["ev_sub"]
    print(f"{name}: EV, A against B p = {p:.3f} (medians {med[0]:.2f}, {med[1]:.2f}; n {n}); r p = {p2:.3f}; four subclusters p = {p4:.3f} (medians {np.round(med4, 2).tolist()}, n {n4})")
print("Eight readings of the classes, EV, A against B, p:", [round(float(o["ev_AB"][0]), 3) for o in readings.values()])
wide = M.analyse(H["bwt"], score["bwt"], n=10)
print(f"All {len(trials)} neurons with a validation run: p = {wide['ev_AB'][0]:.3f} (n {wide['ev_AB'][2]})")
by_draw("prediction-no-cluster-difference")
''', "claim:prediction-no-cluster-difference")
md(T["r_prediction-no-cluster-difference"])
code('''
def show7(o, what, side):
    m = M.mean_by_cluster(o, what)
    return {g: np.round(m[g][side], 3).tolist() for g in SUB}


print("Suppressive weight at 0, 45 and 90 degrees, mean per subcluster, raw weights:", show7(main, "raw", "sup"))
for what in ("raw", "unit"):
    m = M.mean_by_cluster(main, what)
    print(f"Summed over orientations, {what}:", {g: f"{m[g]['total']:.3f} +- {m[g]['sem']:.3f}" for g in SUB})
b2 = {g: main["raw"][main["label"] == g][:, 1].sum(1) for g in SUB}
print("Mann-Whitney p of B1 and B2 against A1 and A2 together:", [round(float(stats.mannwhitneyu(b2[g], np.concatenate([b2["A1"], b2["A2"]])).pvalue), 4) for g in ("B1", "B2")])
at_peak = {g: np.mean([M.orientation_sums(H["bwt"][c][[M.peak_lag(H["bwt"][c])]])[1].sum() for c, x in zip(main["neurons"], main["label"]) if x == g]) for g in SUB}
print("P6 (b), peak latency only, raw:", {g: round(float(v), 3) for g, v in at_peak.items()})
print("Summed suppression, raw, under the other draws:", [{g: round(M.mean_by_cluster(o)[g]["total"], 2) for g in SUB} for o in draws[1:]])
by_draw("fig7-suppression-by-subcluster")
fig, ax = plt.subplots(1, 4, figsize=(10, 2.6), sharey=True)
m = M.mean_by_cluster(main)
for a, g in zip(ax, SUB):
    a.bar([0, 1, 2], m[g]["exc"], color="#2f6f9f", label="excitatory")
    a.bar([0, 1, 2], -m[g]["sup"], color="#c4622d", label="suppressive")
    a.axhline(0, color="0.3", lw=.8)
    a.set(xticks=[0, 1, 2], xticklabels=["0", "45", "90"], title=f"{g} (n = {main['sizes'][g]})", xlabel="Degrees from primary")
ax[0].set_ylabel("Summed weight")
ax[0].legend(frameon=False, fontsize=8)
plt.tight_layout()
plt.show()
''', "claim:fig7-suppression-by-subcluster")
md(T["r_fig7-suppression-by-subcluster"])
code('''
print("Excitatory weight at 0, 45 and 90 degrees, mean per subcluster:")
for what in ("raw", "unit"):
    print(f"  {what}:", show7(main, what, "exc"))
share = {g: main["share0"][main["label"] == g] for g in SUB}
print("Share of excitation at 0 degrees, mean +- SEM:", {g: f"{v.mean():.2f} +- {v.std(ddof=1) / np.sqrt(len(v)):.2f}" for g, v in share.items()})
half = {g: np.round(np.array(v) / [1, 2, 1], 3).tolist() for g, v in show7(main, "raw", "exc").items()}
print("45 degrees as the mean of its two orientations (45 and 135):", half)
wo = {g: np.mean([M.orientation_sums(H["bwt"][c], without_primary=True)[0] for c, x in zip(main["neurons"], main["label"]) if x == g], 0).round(3).tolist() for g in SUB}
print("Without the primary wavelet:", wo)
pk = {g: np.mean([M.orientation_sums(H["bwt"][c][[M.peak_lag(H["bwt"][c])]])[0] for c, x in zip(main["neurons"], main["label"]) if x == g], 0).round(3).tolist() for g in SUB}
print("Peak latency only:", pk)
by_draw("fig7-excitation-similar")
print("Subclusters largest at 0 degrees under each draw, 45 as the mean of two orientations:",
      [sum(int(np.argmax(M.mean_by_cluster(o)[g]["exc"] / [1, 2, 1]) == 0) for g in SUB) for o in draws])
''', "claim:fig7-excitation-similar")
md(T["r_fig7-excitation-similar"])
code('''
for q, name in (("share0", "(a) share of excitation at 0 degrees"), ("contrast", "(b) 0 minus 90 degrees over the total")):
    a, b = (main[q][main["label"] == g] for g in ("A1", "A2"))
    print(f"{name}: medians A1 {np.median(a):.2f} (n {len(a)}), A2 {np.median(b):.2f} (n {len(b)}), Kruskal-Wallis p = {main['broad'][q]:.2g}")
print("p under the five draws, (a) and (b):", [tuple(float(f"{v:.2g}") for v in o["broad"].values()) for o in draws])
print("p under the eight readings of the classes, (a):", [float(f"{o['broad']['share0']:.2g}") for o in readings.values()])
by_draw("fig4-a2-broad-orientation")
''', "claim:fig4-a2-broad-orientation")
md(T["r_fig4-a2-broad-orientation"])
code('''
nA = main["sizes"]["A1"] + main["sizes"]["A2"]
print(f"Neurons of cluster A dominated by one channel: (a) more than half of the excitatory weight {main['dominated']['a']} of {nA}; (b) more than twice the next {main['dominated']['b']} of {nA}")
m = M.mean_by_cluster(main)["A1"]
print(f"A1: median E {np.median(main['E'][main['label'] == 'A1']):.2f}; mean suppression at 0, 45, 90 degrees {m['sup'].round(3).tolist()}; with 45 as the mean of its two orientations {(m['sup'] / [1, 2, 1]).round(3).tolist()}")
print("Under the five draws, (a), (b), size of A:", [(int(o["dominated"]["a"]), int(o["dominated"]["b"]), o["sizes"]["A1"] + o["sizes"]["A2"]) for o in draws])
print("A1 mean suppression under the five draws:", [M.mean_by_cluster(o)["A1"]["sup"].round(2).tolist() for o in draws])
by_draw("cluster-a-single-channel")
''', "claim:cluster-a-single-channel")
md(T["r_cluster-a-single-channel"])
code('''
nB = main["sizes"]["B1"] + main["sizes"]["B2"]
print(f"Neurons of cluster B with more suppressive than excitatory channels: (a) nonzero channels {main['more_suppressive']['a']} of {nB}; (b) channels holding half the weight {main['more_suppressive']['b']} of {nB}")
print("Median number of nonzero channels in cluster B, excitatory and suppressive:", main["channel_counts"])
print("Under the five draws, (a), (b), size of B:", [(int(o["more_suppressive"]["a"]), int(o["more_suppressive"]["b"]), o["sizes"]["B1"] + o["sizes"]["B2"]) for o in draws])
by_draw("cluster-b-few-excitatory-many-suppressive")
''', "claim:cluster-b-few-excitatory-many-suppressive")
md(T["r_cluster-b-few-excitatory-many-suppressive"])
code('''
for k, o in enumerate(draws):
    print(f"draw {k}: V2 neurons of subcluster B2 that meet the rule: {len(o['fig5b'])} of {o['sizes']['B2']} {o['fig5b']}")
anyB = {k: len(M.analyse(H[k], good[k], n=10)["fig5b"]) for k in ("bwt_last_tenths", "bwt_random_frames", "bwt_whole_image", "bwt_11_lags", "bwt_no_constant", "bwt_jackknife_mean")}
print("Other readings of the pipeline, number of neurons:", anyB)
print("\\nParts of the rule over all neurons of B2, adopted fit:")
crf = M.CRF | (M.SCALE == 1)
parts = collections.Counter()
for c, x in zip(main["neurons"], main["label"]):
    if x == "B2":
        w = H["bwt"][c][M.peak_lag(H["bwt"][c]), M.WAVE]
        j, s = int(np.argmax(w)), w < 0
        parts.update({"neurons": 1, "primary vertical": M.ORI[j] == 0, "primary at the middle scale": M.SCALE[j] == 2,
                      "primary in the central square": bool(M.CRF[j]), "vertical, middle and central": M.ORI[j] == 0 and M.SCALE[j] == 2 and bool(M.CRF[j]),
                      "suppression at 2+ orientations": len(set(M.ORI[s])) > 1, "at 2+ scales": len(set(M.SCALE[s])) > 1,
                      "inside and outside": bool(crf[s].any() and (~crf[s]).any())})
print({k: int(v) for k, v in parts.items()})
''', "claim:fig5b-v2-example")
md(T["r_fig5b-v2-example"])
code('''
for k, o in enumerate(draws):
    two, three = {c for c, _ in o["pool2"]}, {c for c, _ in o["pool3"]}
    print(f"draw {k}: neurons of cluster B pooling at one orientation over two or more scales: {len(two)} of {o['sizes']['B1'] + o['sizes']['B2']}; over all three: {len(three)}; "
          f"horizontal: {len({c for c, a in o['pool2'] if a == 90})}")
print("adopted fit, three scales:", main["pool3"])
''', "claim:fig10-frequency-pooling")
md(T["r_fig10-frequency-pooling"])
code('''
d = main["diverse"]
print("Neurons of cluster B with suppressive weights:", d["n"])
print("(a) strongest suppressive class (0 in, 0 out, 45 in, 45 out, 90 in, 90 out of the CRF):", d["strongest"].tolist(), f"; largest share {d['strongest'].max() / d['n']:.2f}")
print(f"(b) mean pairwise distance: suppressive {d['distance'][0]:.3f}, excitatory {d['distance'][1]:.3f}")
print("Under the five draws, (a) largest share and (b) suppressive, excitatory:", [(round(float(o["diverse"]["strongest"].max() / o["diverse"]["n"]), 2), *np.round(o["diverse"]["distance"], 3).tolist()) for o in draws])
w = [(M.META["scale"] > 0) & (M.META["ori"] % 90 == 45) & ~(M.META["crf"] | (M.META["scale"] == 1))]
print("share of the 728 wavelets that are in the class 45 out:", round(float(w[0].sum() / 728), 2))
''', "claim:suppression-diverse")
md(T["r_suppression-diverse"])

md("## Excitation index in V2\n\n" + T["q_index"])
code('''
print("Neurons:", len(main["E"]), "; median E %.2f" % np.median(main["E"]), "; E exactly 1 (no suppressive weight):", int((main["E"] == 1).sum()))
print("Dip %.4f, p = %.3f (1000 samples of a uniform distribution)" % main["dip"])
print("Under the five seeds (draw and bootstrap):", [(round(o["dip"][0], 3), o["dip"][1]) for o in draws])
print("Under the five bootstrap seeds, adopted fit:", [M.dip_test(main["E"], np.random.default_rng(M.seed("fig6bc-bimodal", k)))[1] for k in range(5)])
print("Without the neurons at E = 1, five draws:", [(round(o["dip_no_ones"][0], 3), o["dip_no_ones"][1]) for o in draws])
print("Neurons at E = 1, five draws:", [int((o["E"] == 1).sum()) for o in draws])
by_draw("fig6bc-bimodal (V2)")
fig, ax = plt.subplots(figsize=(6, 2.6))
bins = np.linspace(-1, 1, 21)
isA = np.array([x[0] == "A" for x in main["label"]])
ax.hist([main["E"][isA], main["E"][~isA]], bins, stacked=True, color=["#2f6f9f", "#c4622d"], label=["cluster A", "cluster B"])
ax.set(xlabel="Excitation index E", ylabel="V2 neurons", title=f"E from {main['E'].min():.2f} to {main['E'].max():.2f}, all shown")
ax.legend(frameon=False)
plt.show()
''', "claim:fig6bc-bimodal")
md(T["r_fig6bc-bimodal"])
code('''
w = main["welch"]
print(f"Median E: A {w['medians'][0]:.2f} (n {isA.sum()}), B {w['medians'][1]:.2f} (n {(~isA).sum()}); Welch t = {w['t']:.2f}, df = {w['df']:.0f}, p = {w['p']:.2g}")
print("Under the five draws, medians and p:", [(round(o["welch"]["medians"][0], 2), round(o["welch"]["medians"][1], 2), float(f"{o['welch']['p']:.2g}")) for o in draws])
print("Under the eight readings of the classes, p:", [float(f"{o['welch']['p']:.2g}") for o in readings.values()])
print("Median E by animal and cluster:", {(a, x): round(float(np.median(main["E"][(lab.animal == a).values & (isA == (x == "A"))])), 2) for a in "erz" for x in "AB" if ((lab.animal == a).values & (isA == (x == "A"))).any()})
rng = np.random.default_rng(M.seed("fig6c-cluster-b-more-suppressed"))
null = []
for _ in range(1000):  # A is defined here by its higher median E: how large is the difference between clusters unrelated to E?
    q = rng.permutation(main["E"])
    a, b = q[isA], q[~isA]
    null.append(stats.ttest_ind(a, b, equal_var=False).pvalue)
print("Smallest Welch p over 1000 random relabelings of the neurons:", float(f"{min(null):.2g}"))
by_draw("fig6c-cluster-b-more-suppressed")
''', "claim:fig6c-cluster-b-more-suppressed")
md(T["r_fig6c-cluster-b-more-suppressed"])
code('''
print("Median E by animal (neurons):", main["animals"]["medians"], f"; Kruskal-Wallis p = {main['animals']['p']:.3f}")
print("Under the five draws, p:", [round(o["animals"]["p"], 3) for o in draws])
by_draw("fig6de (V2 differs)")
''', "claim:fig6de-no-animal-difference")
md(T["r_fig6de-no-animal-difference"])
code('''
print("V2 neurons with C > 0 (suppressive weight mostly in the central square), of those with suppressive weight at the scales used, and median C:")
for (q, lag), (k, n, med) in main["C"].items():
    print(f"  {q}, {lag} lags: {k} of {n}" + ("" if np.isnan(med) else f", median C {med:.2f}"))
print("Reading (a), all lags, under the five draws:", [o["C"]["a", "all"][:2] for o in draws])
print("Reading (a), all lags, with the whole image as the region:", M.analyse(H["bwt_whole_image"], good["bwt_whole_image"], n=10)["C"]["a", "all"][:2])
x = [(c[0], *(lambda s: (s[(M.SCALE == 2) & M.CRF].sum(), s[(M.SCALE == 2) & ~M.CRF].sum()))(np.clip(-H["bwt"][c][:, M.WAVE], 0, None).sum(0))) for c in ids]
print("Reading (a) by animal:", {a: f"{sum(i > o for b, i, o in x if b == a)} of {sum(i + o > 0 for b, i, o in x if b == a)}" for a in "erz"})
by_draw("fig6f-suppression-in-crf")
''', "claim:fig6f-suppression-in-crf")
md(T["r_fig6f-suppression-in-crf"])
code('''
def quality(k, who, r):
    e = np.array([strf.excitation_index(fits[c]["h"][k]) for c in who])
    ok = np.isfinite(e) & np.isfinite(r)
    a, b = stats.pearsonr(e[ok], np.asarray(r)[ok])
    return f"r = {a:.2f}, r2 = {a * a:.2f}, p = {b:.2g} (n {ok.sum()}); Spearman {stats.spearmanr(e[ok], np.asarray(r)[ok]).statistic:.2f}"


for name, k in [("adopted", "bwt")] + [(f"draw {q}", f"bwt_draw_{q}") for q in range(1, 5)]:
    print(f"{name}: E against validation r, {quality(k, full, [score[k][c][0] for c in full])}")
print("all neurons with a validation run:", quality("bwt", list(trials), [score["bwt"][c][0] for c in trials]))
print("second reserved 10%:", quality("bwt", ids, [fits[c]["test_r"]["bwt"] for c in ids]))
''', "claim:fig8b-no-fit-quality-bias")
md(T["r_fig8b-no-fit-quality-bias"])

md("## How the outcomes depend on the open details\n\n" + T["q_open"])
code('''
rowsv = {}
for k in H:
    o = main if k == "bwt" else draws[int(k[-1])] if k.startswith("bwt_draw") else M.analyse(H[k], good[k])
    j = M.judge(o)
    rowsv[k] = dict(E=round(float(np.median(o["E"])), 2), **{c: v for c, v in j.items()}, welch=float(f"{o['welch']['p']:.1g}"), dip_p=round(o["dip"][1], 3))
v = pd.DataFrame(rowsv)
print("R reproduced, P partially, N not, by each criterion on V2 alone; yes/no: whether the test finds the effect")
print(v.to_string())
clock("readings done")
''')
md(T["r_open"])

md("## Claims that need V1 neurons\n\n" + T["q_blocked"])
code('''
jk = np.array([fits[c]["jackknife"] for c in ids])
ok = np.isfinite(jk).all(1)
print(f"jackknife-excitation-index, V2 half ({ok.sum()} neurons with an STRF in all ten jackknives; {(~ok).sum()} left out). Paper: mean 0.25, SEM 0.064")
sem = lambda x: np.sqrt(.9 * ((x - x.mean(-1, keepdims=True)) ** 2).sum(-1))
print(f"  (a) mean over neurons: {jk[ok].mean():.2f}, SEM {sem(jk[ok].mean(0)):.3f}; (b) per neuron: {jk[ok].mean():.2f}, SEM {sem(jk[ok]).mean():.3f}; "
      f"(c) median over neurons: {np.median(jk[ok], 0).mean():.2f}, SEM {sem(np.median(jk[ok], 0)):.3f}")
print("\\nMedian E in V2 by model (paper's V2 value, tolerance 0.064) and by reading:")
for m, p in PAPER.items():
    print(f"  {m}: paper {p[2]:.2f}; here", {k: round(float(np.nanmedian(index(k))), 2) for k in p[3]})
print("  Rectified BWT, five draws, last tenths, random frames, whole image:", [round(float(np.nanmedian(index(k))), 2) for k in READ[:8]])
fig9 = "no V1 neuron of cluster A to compare with"
print("\\nfig9 claims:", fig9)
''')
md(T["summary"])
code('clock("done")')
PYEOF
cat > text.py <<'E'
import collections
T=collections.defaultdict(lambda:"TODO")
E
cat > build.py <<'E'
import sys,json,hashlib
sys.path.insert(0,'.'); import text; ns={'T':text.T}; exec(open('cells.py').read(),ns)
out=[]
for i,(k,tag,src) in enumerate(ns['CELLS']):
    c=dict(cell_type=k,id=hashlib.md5(f'{i}{src[:40]}'.encode()).hexdigest()[:8],metadata={'tags':[tag]} if tag else {},source=src.splitlines(True))
    if k=='code': c.update(execution_count=None,outputs=[])
    out.append(c)
json.dump(dict(cells=out,metadata={'kernelspec':{'display_name':'Python 3','language':'python','name':'python3'}},nbformat=4,nbformat_minor=5),open(sys.argv[1],'w'),indent=1,ensure_ascii=False); print(len(out),'cells',sum('TODO' in ''.join(c['source']) for c in out),'todo')
E
cat > harness.py <<'E'
import sys,os,json,io,contextlib,pickle,time,traceback
import matplotlib; matplotlib.use('Agg')
os.environ.setdefault('MPLBACKEND','Agg'); sys.path.insert(0,os.environ['ENT'])
if __name__=='__main__':
    nb=json.load(open(os.environ['ENT']+'/reproduce_willmore_2010.ipynb')); g={'__name__':'nbmain'}
    CA={'load-responses':'c_resp.pkl','load-movies':'c_mov.pkl','fits':'c_fits.pkl'}; V={'load-responses':('rows','resp','files'),'load-movies':('movies',),'fits':('SEEDS','fits')}
    err=0
    for i,c in enumerate(nb['cells']):
        if c['cell_type']!='code': continue
        tag=(c['metadata'].get('tags') or [''])[0]; src=''.join(c['source']); t=time.time(); print(f'##### {i} {tag}',flush=True)
        if tag in CA and os.path.exists(CA[tag]): g.update(pickle.load(open(CA[tag],'rb'))); continue
        try: exec(compile(src,f'cell{i}','exec'),g)
        except Exception: traceback.print_exc(file=sys.stdout); err+=1
        if tag in CA and not err: pickle.dump({k:g[k] for k in V[tag]},open(CA[tag],'wb'),protocol=5)
        print(f'   ({time.time()-t:.0f} s)',flush=True)
        if err and tag in CA: break
    print('errors',err)
E
export ENT=~/work/encore-registry/encore-registry/entries/willmore-2010; ../v/bin/python -I build.py x 2>/dev/null || ../v/bin/python build.py $ENT/reproduce_willmore_2010.ipynb; date -u
# cached dev data for the first two loads
../v/bin/python - <<'E'
import pickle
r=pickle.load(open('../resp.pkl','rb')); pickle.dump(dict(rows=r[0],resp=r[1],files=r[2]),open('c_resp.pkl','wb'),protocol=5)
E
cd ~/work/encore-registry/encore-registry && python tools/entry.py lock entries/willmore-2010 2>&1 | tail -3; date -u
```

```
72 cells 33 todo
Fri Dec 25 16:53:49 UTC 2026
wrote willmore-2010/requirements.lock.txt (Python 3.13, with hashes)
Fri Dec 25 16:53:50 UTC 2026
```

## Prompt

This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.


Summary:
## 1. Primary Request and Intent

User (one message; the only user turn) asked me to be the **author** of a reproduction attempt in the reproduction registry (cwd ` branch `attempt/willmore-2010`), following `docs/protocol.md` exactly (version **pilot-20**). Target: Willmore, Prenger & Gallant 2010, doi:10.1523/jneurosci.4099-09.2010, on CRCNS:v2-1. Do Author steps 1 to 5, then `python tools/entry.py handover entries/<name>` (step 6). Full instructions are preserved in section 6.

**Hard constraints (verbatim essentials):**
- "The claims file decides what is tested: do not change a claim's statement, expected values or criterion." (`claims/willmore-2010.yaml`)
- "Read the files anonymously from the public S3 bucket crcnsarchive ... stream them, opening a zip in place with fsspec and zipfile; do not download them to disk."
- "do not read docs/pilot-notes.md or other attempts" (only fouke-2025 entry/attempt for formats).
- "Do not verify your own work." "Do not commit or push: the workflow commits your changes."
- "Run every command in the foreground and wait for it to finish"
- "Write prose plainly: no em dashes, never the word "reather"..." i.e. never the word "rather"; "no bold except the "**Result: ...**" openers the protocol requires. YAML plain scalars must not contain ": " (colon space)."
- Never choose a claim's method silently; cite paper passages; step 1.6 for open details; ask a reader only if the claims file misreads the paper.
- Provenance: kind agent; accountable name "CatalystNeuro"; harness "Claude Code"; model "claude-opus-5-6"; protocol pilot-20; runner platform "GitHub Actions", url "https://github.com/encorescience/encore-registry/actions/runs/51802481003". Date 2026-12-25.
- Time: run started 14:57 UTC, killed 19:57 UTC. **At 19:12 UTC stop analysing and finish** (record untested claims as blocked `too_large`, write record, run checks). Check `date -u` between steps.
- Final message: report with (1) outcome per claim table; (2) what was found about dataset, assumptions, questions for paper's authors, questions to a reader; (3) every point where protocol was unclear/wrong/missing, numbered, with what I did; (4) runtime and anything that failed. Concise.

System/security constraints: use sandbox by default; TMPDIR for temp files (`/tmp/claude-1001`); do not publish user/project personal details to outside services; run Python that reads downloaded data with `-I` or `-P` from a separate script dir; no commit/push; system reminders (repeated) asked: keep slow commands fast/split in parallel, about one minute per check script unless longer is needed for reliability, still run all checks, do not overload the machine; ask before deleting things I did not create; keep the user updated with short messages when there is something to tell. Use they/them for people. No Co-Authored-By needed as no commits.

## 2. Key Technical Concepts
- CRCNS v2-1: 18 zips + V2Data09/V2Data18 tar.gz (no index, streamed twice); NatRev/DGrat/Nat classes; `.imsm` movies (24-byte header `<u4 [0,3,nframes,2,side,side]`, uint8, column-major so `a[k].T` is upright); response `.mat` with `psth`, `r` (frames x trials, NaN), `h` header; `_summary_file.mat` `celldata` rows. Pinned version string: `unversioned` (entry relation `crcns:v2-1/unversioned`), give MD5 from checksums.md5 in the notebook header, reason: CRCNS data sets are not versioned.
- BWT (Berkeley wavelet transform) 27x27 grid, 729 coefs; 0 deg = vertical; mother wavelets from makebw.m of Ben Willmore's File Exchange 19860 v1.1.0 code (BSD licence; https://www.mathworks.com/matlabcentral/fileexchange/19860-berkeley-wavelet-transform); my basis is orthonormal (error 6e-7).
- L2Boost with column caching; jackknives share column blocks; stopping = best correlation on first reserved tenth (P4 a), patience 200.
- Explainable variance: r2 over explainable fraction ('cov' = covariance between repeats, 'corr' = Spearman-Brown); Wu, David & Gallant 2006 (Annu Rev Neurosci 29:477, p. 492-493) says squared correlation = fraction of response variance explained, explainable variance = fraction that could be predicted given noise. David & Gallant 2005 itself was not obtainable (404s).
- Ward clustering, permutation tests, Welch, Kruskal-Wallis, Hartigan dip (package `diptest`), seeds `zlib.crc32(b"willmore-2010/<claim>")` +1000k.
- Readings P1–P6 in claims file: (a) = first = best supported.

## 3. Files and Code Sections

**Created by me in `entries/willmore-2010/`** (all uncommitted):
- `v2data.py`: loader. `load_responses(workers=4)` → `(rows, resp, files)`: rows = summary rows of every NatRev run (each with `archive`), resp = dict respfile→{psth,n,trials,psth_is_mean,subject,settletimeXms,lagcorrected,refreshXhz,monXppd,fx,fy,centerXx,centerXy, r (conf only), crc}, files = (archive, path, size, crc) list. `NAT60` regex picks index60 movies (excludes "indexfast", other rates). `load_movies(runs, files, workers=4)` → name→{img:{crf or None: frames x27x27 float16, gray subtracted}, mean, sd, gray, frames, read, repeats, side}; runs need `stimfile`, `stimfilecrf`. Also `open_zip`, `open_tar`, `url`, `BUCKET`, `list_zip`, `read_summary`, `read_response`, `bins`, `reduce_movie` (optimised, verified against the old version: max diff 0.125 in float16 pixels, mean/sd <0.009).
- `strf.py`: `BWT, META, MOTHER, rectify, Cell(runs,nlag)` with `.t,.y,.split(how,rng)` returning `((train,stop,test),(i,j))` for how 'draw'/'last'/'frames'; `standardize, _corr, Columns(S,y,blocks,nlag=10,batch=8), boost(C, stop, leave=(), allowed=None, nlag=None)`, `predict, excitation_index, center_surround, DOG, CS3, PIXELS, channels(model,...), boost_logistic, LINEAR_LOSS, LOGISTIC, fit_cell(cell, movies, seeds, jackknives=10, parts=("bwt","splits","whole","alt","logistic"))`, `fit_all(cells, movies, seeds, workers=4)` (fork pool, returns id→result). Cell dict: `dict(id, index, est=[runs], val=[runs])`, each run holds psth, n, r (val), `movie`, `crf`. Result: `h[name]`, `val[name]` (prediction on validation frames 10..599), `test_r[name]`, `info[name]`, `jackknife` (10 E values), `frames`, `reserved`. **Default split now = seeded draw 0 (claim seed of strf-prediction-accuracy, `default_rng([seed, cell index])`) of two contiguous tenths.** Fit names: `bwt` (default), `bwt_best_mse, bwt_fall, bwt_fall_mse, bwt_no_constant, bwt_11_lags, contrast_filter` (channel 1458 = contrast filter; reading (a) E excludes it: use `h[:, :1458]`), `bwt_jackknife_mean, bwt_random_frames, bwt_draw_1..4, bwt_last_tenths, bwt_whole_image, bwt_whole_image_draw_1..4, bwt_whole_image_last_tenths, bwt_cs, dog, pixels, linear, threshold_aa/ab/ba/bb, half_squaring_a/b, contrast_normalized, logistic_aa/ba (rectified wavelets; log loss / mse), logistic_ab/bb (unrectified)`.
- `measures.py`: `explainable_fraction, fully_repeated(r), explained(pred,r)` → (r, ev_cov, ev_corr); `vector25, orientation_sums, class_length, channels_by_group, heights, reshuffle, shuffle_test(V,how,rng,n,observed), tree, name_clusters, dip_test, seed(claim,k), analyse(H, scores, k, exc, coarse, four, n)`, `mean_by_cluster(o, what)`, `judge(o)` (R/P/N per cluster claim). Validation response matrix convention: `np.concatenate([run['r'] for run in val],1)[10:]`.
- `requirements.in` (aiohttp, diptest, fsspec, matplotlib, numpy, pandas, requests, scipy), `entry.yaml` (schema_version 1, notebook `reproduce_willmore_2010.ipynb`, runtime_minutes 45, helpers v2data/strf/measures, related crcns:v2-1/unversioned uses_data and the doi reproduces).

**Not yet created:** `reproduce_willmore_2010.ipynb`, `README.md`, `requirements.lock.txt`, `attempts/willmore-2010-01.yaml`. `questions/willmore-2010.yaml` only if a misreading is found (none so far).

**Read for format:** `entries/fouke-2025/*`, `attempts/fouke-2025-01.yaml` (schema_version 3; id; datasets list with archive/id/version/doi/relation; paper; date; entry; provenance{kind,accountable,agent{harness,model,protocol},runner{platform,url}}; inputs; outcomes{claim,outcome,notebook,output "claim:<id>",measured,notes,deviations,assumed,seed_sensitive,blocked_by}; findings{kind,about,statement,severity,notebook,output "finding-x"}). Notebook: header markdown with claims table, code load cell, `sanity`-tagged cells, `claim:<id>` cells followed by markdown "**Result: ...**", summary; metadata kernelspec python3, nbformat 4.5. `papers/datasets/willmore-2010.yaml` relation: primary. `tools/entry.py check` rejects: missing sanity cell, long numeric literals, local paths, unseeded RNG, embedded images, image reading, notebooks with outputs; needs every claim to have one outcome, critical/major findings to name notebook+cell.

**Dev files in `/tmp/claude-1001/w/`** (derived caches; python env `v/bin/python`, run with `ENT=<entry dir>` exported in the same command and `-P`): `resp.pkl` (rows,resp,files), `mov.pkl` (movies), `fits.pkl` (C, F; old default `bwt` = last two tenths; `bwt_tenths_0..4` = seeded draws 0-4, `bwt_whole_image_tenths_0..4`), `t3.py` (`cells()` builder), `full.py`, `a1–a4.py`, `t5.py`.
`cells()` selection code: rows with `v.NAT60.search(stimfile) and 2<=float(stimfilecrf)<=4`; 'conf' in stimfile → val else est; keep cells with est; sorted by id, index = position, est sorted by respfile.

## 4. Errors and fixes
- First movie load took 13.5 min (BLAS oversubscription, slow reduce): rewrote `reduce_movie`; set OPENBLAS_NUM_THREADS/OMP_NUM_THREADS=1 before numpy import (must do in the notebook's first cell).
- Env var ENT does not persist between Bash calls; a patch failed as `cd $ENT` went home; redone. A dev script named prof.py renamed profl.py.
- Validation frames with no presentation (e0083, z0109) were treated as zeros by nansum in early numbers; fixed in `explained`/`explainable_fraction` (needs ≥2 presentations).
- My own dip implementation was replaced by the `diptest` package.
- Default reserved subsets: originally the last two tenths (my own deterministic choice). Dev results showed the outcome of several claims depends on which tenths are reserved, so I switched the default to the seeded draw (protocol: random split takes the claim's seed). **This switch was made after seeing results; disclose it** in deviations/notebook and show `bwt_last_tenths` as a variant.

## 5. Problem Solving / Results so far

**Data survey (checks run):**
- All 326 NatRev summary rows (129 cells) have area V2, none V1; `bad`=0 everywhere. pvc-4 (same lab; readme cites David, Vinje & Gallant 2004): 23 NatRev V1 cells, 72 Hz, 3.5k-10.7k frames, no 600-image validation set, so it is not the paper's V1 sample (46 neurons, 60 Hz, 600x10 validation). Not used; V1 claims blocked `data_missing`.
- 129 cells: 14 have no 60 Hz estimation run (incl. e0030, which has only 60 Hz validation; others 15/7.5/30/72 Hz); 9 (m0255, m0257, m0259, m0260, r0228C, r0229B, r0230B, r0230C, r0232B) have only "indexfast" movies that hold images several frames. Leaves 106; requiring patch 2 to 4 CRF diameters (Methods/Results) leaves **exactly 96 neurons, from three animals (e 65, r 16, z 15)**, the paper's V2 count. Out by size: e0050 1.71, r0345 1.83, z0129 4.27, r0328 4.41, r0327 0.93, r0337 1.92, e0103 5.33, e0058 1.64, e0036 6.4, e0031 4.27. r0357's 96-pixel runs (ratio 1.43) are also dropped.
- 73 of the 96 have a 60 Hz validation set (23 lack it); 50 have ≥10 presentations in every scored frame (paper: at least 10 for each neuron). e0083 (77 frames x1) and z0109 (595 x1) effectively unrepeated.
- Training frames actually shown: minimum 1693 (e0101), many e/z cells ~7500-7990 of 8000; e0056 2320, e0052 4188, z0109 4768, etc.; max ~72k (r0347). Paper: 8000-80,000.
- psth equals mean of trials (max diff 0.0); header settletime 200 ms, refresh 60, lagcorrected 1 for all 228 60 Hz runs; subjects e/r/z.
- No duplicate recordings: highest cross-file psth correlations are repeats of the same cell's validation (e0123 0.89, e0211 0.85, e0107 0.82), then z0114/z0111 0.67 on validation (0.45 on training), e0031/e0030 0.67, e0022/e0060 0.56, with different presentation counts; same or different units, not identical.
- Movie headers: `natrev-apr-256.index30.1.pixel.imsm` (r0336, V2Data17) is truncated at 2147483647 bytes against 2149580824 expected (32 frames short; not used). r0187A's movie has another header form. e0119 has stimfilecrf 0. `repcount` in summary is near the minimum presentations, not the total.
- All 62+ used movies read completely; images change every frame.
- STRF peak lags at 2-4 frames (33-67 ms) and validation r up to 0.57 support the clock.

**Dev fit results with old default (last two tenths), V2, 96 neurons:** median E 0.28 (paper 0.28), 2 empty STRFs; validation r mean 0.340/median 0.332 (all 73), mean 0.335/median 0.326 (50 with ≥10 presentations); EV (r2/explainable) mean 0.169/median 0.133 (0.162/0.130 on 50); second-reserved r median 0.18. Table 1 V2 medians E: bwt_cs 0.29 (paper .32), dog 0.23 (.18), pixels 0.24 (.07), threshold 0.25-0.30 (.30), half-squaring 0.51/0.49 (.47), linear -0.02 (.01), logistic aa 0.32, ba 0.50 (.15), contrast filter 0.28 (.28), contrast normalized 0.35 (.38). Mean EV ratio to rectified BWT: bwt_cs 1.05 (highest alternative), linear lowest 0.39 (logistic_ab 0.43), dog .65, pixels .60, half-sq .58/.72, contrast_norm .88, threshold .97-1.02, contrast filter 1.01. Jackknife V2: (a) mean 0.41, SEM 0.048; (c) median 0.31, SEM 0.065. A pile-up of 7-15 neurons at E = 1 exactly (no suppressive weight) drives dip significance.
**New default (seeded draw 0) dev numbers** (`bwt_tenths_0`, slightly different standardisation): median E 0.366; sizes A1 14, A2 12, B1 31, B2 39; top p 0/1000 both reshuffles; subclusters p 0 (own columns, own rows; A all-rows 0.106); no-cluster KW p 0.19 (11 A, 39 B neurons); Welch p 5.2e-8 (A 0.76, B 0.26); animals p 0.46; dip 0.052 p 0.053 (0.29 without E=1); A1/A2 breadth p 4.5e-5 / 0.002; C>0 16 of 73 (6f fails in all readings except peak lag level 2: 24 of 46, i.e. >half; per-position density 42 of 73); dominated 4 (a), 9 (b) of 26; more suppressive (a) 25, (b) 47 of 70; fig5b none; pooling at ≥2 scales ~56 neurons, 3 scales 16; diversity: strongest class 45 deg nCRF in 55 of 70 (reading a fails), distance sup 0.55 < exc 0.67 (b fails too). judge(): two-clusters R, subclusters R, no-cluster-diff R, fig7-supp R, fig7-exc N, a2-broad R, bimodal V2 no, fig6c R, animals none, fig6f N, cluster-a N, fig5b N, cluster-b N, fig10 R. Other draws vary (dip p, Welch p, KW p by cluster), so many outcomes are seed sensitive.
Earlier variation for fig8b (old default): E vs validation r Pearson -0.41 p 0.0004 (r2 0.17), second reserved -0.39.

**Intended outcome policy** (to be settled from the final executed notebook):
- Blocked `data_missing` (V1 needed): prediction-no-area-difference, jackknife-excitation-index, fig4-area-distribution, fig6ab-excitation-index, fig6a-v1-unimodal, fig5a-v1-example, table1-spatial-structure, table1-output-nonlinearity, table1-logistic-threshold, table1-contrast-normalization, fig8a-no-strength-bias, fig9-suppression-increases-selectivity, fig9b-suppressive-channel-twice; show V2 halves in a table.
- Criteria over both areas: V2 half passes → partially_reproduced (strf-prediction-accuracy via reading (b) r on the ≥10-presentation set, table1-bwt-predicts-best, table1-linear-model, fig6de-no-animal-difference); V2 half fails → not_reproduced, with note. fig6bc-bimodal: V2 dip p<0.05 → partially, else not_reproduced (combined untestable).
- V2-only tests with deviation, `assumed: true` where they rest on P1-P6/other adopted readings, `seed_sensitive: true` where the five draws differ: prediction-no-cluster-difference, prediction-correlation (median in 0.27-0.33; p-value of r=0.3 at n≈590 reported), fig4-two-clusters, fig4-subclusters (own-cluster column reshuffle adopted), fig7-suppression-by-subcluster (raw weights adopted), fig7-excitation-similar (45 deg pools both sides; show per-orientation mean as variant), fig4-a2-broad-orientation, fig6c, fig6f, cluster-a-single-channel, fig5b-v2-example, cluster-b-few-excitatory-many-suppressive, suppression-diverse (if readings disagree, block `methods_underspecified`; if both fail, not_reproduced), fig8b-no-fit-quality-bias (adopt "no strong relationship", r2<0.5; report significant negative correlation), fig10-frequency-pooling.
- Note the ≥10-presentation sample gives r median 0.326 vs 0.332 for all 73 with old default (just outside 0.33); report both transparently.
- Cluster A named by higher median E (V1 majority unavailable): partly circular for direction in fig6c/fig7; state it. The missing V1 neurons may change the clusters.

**Planned findings:** V1 data missing (data_missing, major; cell `finding-v1-missing`, prints areas and pvc-4 metadata); selection undocumented but recoverable (selection_undocumented, about data, minor; `finding-sample-rule`); validation set missing for 23 of 96 or fewer than 10 presentations (data_missing, major; `finding-validation-set`); training images below 8000 shown for many cells (other/data, minor; `finding-training-length`); truncated 30 Hz movie of r0336 (format_error, minor; `finding-truncated-movie`); stimfilecrf 0 for e0119 (metadata_error, minor); `methods_unavailable` findings about the paper with questions for the authors (reserved subsets, image region, stopping measure, lags, which STRF, tuning/pooling of 45 deg, explainable-variance summary, reshuffle, diversity measure, etc.), `paper_inconsistency` (n=139 vs 142; 0.01 vs 0.014; seven vs nine models; r vs EV fraction; 10 lags vs 167.8 ms).
Inputs to list: BWT filters from File Exchange 19860 v1.1.0; pvc-4 metadata (looked at, not used in analysis); possibly Wu et al. 2006 for the EV definition.

## 6. All user messages
1. (Only user message; session context plus:) "You are the author of a reproduction attempt in the reproduction registry. ... Follow docs/protocol.md exactly; it is the whole method. Read it first, then README.md and docs/design.md for context. Look at the newest entry (entries/fouke-2025/ ...) for the file formats, but do not read docs/pilot-notes.md or other attempts ... Target: paper doi:10.1523/jneurosci.4099-09.2010 ... on CRCNS:v2-1 ... The claims file decides what is tested: do not change a claim's statement, expected values or criterion. Take a method detail it lacks from the paper, citing the passage (protocol, "Author", step 1.6). Read the files anonymously from the public S3 bucket crcnsarchive ... stream them, opening a zip in place with fsspec and zipfile; do not download them to disk. ... Use a pinned published version of each dataset and record in the notebook header why you chose it. Do steps 1 to 5 of the Author section of the protocol, then run `python tools/entry.py handover entries/<name>` (step 6). Do not verify your own work. Lock, check and run the entry with `python tools/entry.py lock|all entries/<name>`; `uv` is installed. Do not commit or push: the workflow commits your changes. Provenance: ... Write prose plainly: no em dashes, never the word "rather", no bold except the "**Result: ...**" openers the protocol requires. YAML plain scalars must not contain ": " (colon space). If something in the protocol is ambiguous ... make a reasonable choice and record it; but never choose a claim's method silently ... Ask a reader only when you believe the claims file misreads the paper. Your final message is a report with: (1)...(4) ... Be concise. Run every command in the foreground and wait for it to finish ... Before a command that may take long, time it on a subset and estimate the whole. Time: this run started at 14:57 UTC and is stopped at 19:57 UTC ... At 19:12 UTC stop analysing and finish ... record each claim not yet tested as blocked (`too_large` ...), write the record, and run the entry's checks."
(Automated system reminders during the run asked to keep the user updated and to make slow commands faster by splitting/parallelising without dropping checks.)

## 7. Pending Tasks
1. Write the notebook (via an nbformat build script in `/tmp/claude-1001/w/`), README.md (with the sentence "A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method."), then `python tools/entry.py lock entries/willmore-2010`, check, run.
2. Read executed copy in `executed/willmore-2010/`, write conclusions/summary from its numbers, re-run (`all`).
3. Write `attempts/willmore-2010-01.yaml` (every claim one outcome), run `python tools/entry.py check`, then `handover`.
4. Final report.

## 8. Current Work
At 16:51 UTC the three helper modules had just been restructured (seeded default split, `fit_all`, `analyse`, `judge`) and tested by `t5.py`: `analyse` ran in 3 s on `bwt_tenths_0`, and new `fit_cell` ran on e0049 in 24 s (alone) returning all 30+ fits. No errors. Full pipeline cost estimate: about 6 min to load (two tar passes in parallel) plus about 32-37 min of fits on 4 processes, plus about 2 min for cluster analyses; must stay under 60 min. Memory: movies 2.6 GB shared, workers up to ~6 GB peak RSS each including shared pages (fine in the earlier full run).

Notebook plan: header (paper, dataset version, MD5s for V2Data07-20 from checksums.md5 fetched or listed, text read, claims table, seeds, disclosure of the split change); load cell with thread env vars; `sanity` cells (counts by subject/rate, sample derivation, ranges, clock/peak lag, duplicates); `finding-*` cells; build cells and run `fit_all`; per-claim sections tagged `claim:<id>` with `analyse` under k=0..4 (draws: `bwt`, `bwt_draw_1..4`) and per-animal breakdown; clustering readings (exc/coarse/four, 8 combos); a table of `judge` across pipelines (`bwt`, draws, last_tenths, random_frames, whole_image + draws, 11_lags, no_constant, jackknife_mean, best_mse); V2 half of blocked claims table (median E per model vs paper, jackknife readings, prediction medians); summary.

## 9. Optional Next Step
Build `reproduce_willmore_2010.ipynb`, dry-run its analysis cells quickly against dev caches (note `fits.pkl` uses old names; `bwt_tenths_k` correspond to `bwt`/`bwt_draw_k`), then lock and do the first full run (target finish by about 18:00), write conclusions from the outputs, re-run, and write the record before 19:12. This continues the user's request: "Do steps 1 to 5 of the Author section of the protocol, then run `python tools/entry.py handover entries/<name>` (step 6)."

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/a8b3eea7-c9b2-4866-9b69-24eb29465d0d.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.

**Agent**

The notebook has 72 cells and is built. I'll debug its analysis cells on the cached development fits before paying for a full run.

**Agent calls Bash**

```bash
cd $TMPDIR/w/nb && export ENT=~/work/encore-registry/encore-registry/entries/willmore-2010 && ls -la .. | head -40; cat > remap.py <<'E'
import pickle,sys,os
sys.path.insert(0,os.environ['ENT']); import strf, measures as M
C,F=pickle.load(open('../fits.pkl','rb')); mv=pickle.load(open('../mov.pkl','rb'))
print(type(F), len(F)); k=sorted(F)[0]; print(k, F[k].keys(), sorted(F[k]['h'])); print(type(mv), list(mv.items())[0][1].keys() if isinstance(mv,dict) else [type(x) for x in mv])
out={}
for c,f in F.items():
    g=dict(f)
    for part in ('h','val','test_r','info'):
        d=dict(f[part]); 
        ren={'bwt_last_tenths':'bwt','bwt_whole_image_last_tenths':'bwt_whole_image','bwt':'bwt_tenths_0','bwt_whole_image':'bwt_whole_image_tenths_0'}
        ren.update({f'bwt_draw_{k}':f'bwt_tenths_{k}' for k in range(1,5)}); ren.update({f'bwt_whole_image_draw_{k}':f'bwt_whole_image_tenths_{k}' for k in range(1,5)})
        n={a:d[b] for a,b in ren.items() if b in d}
        n.update({a:v for a,v in d.items() if 'tenths' not in a and a not in n}); g[part]=n
    out[c]=g
print(sorted(out[k]['h']), sorted(out[k]['val'])==sorted(out[k]['h']))
pickle.dump(dict(SEEDS=[M.seed("strf-prediction-accuracy", k) for k in range(5)],fits=out),open('c_fits.pkl','wb'),protocol=5)
pickle.dump(dict(movies=mv),open('c_mov.pkl','wb'),protocol=5)
E
../v/bin/python -P remap.py && time MPLBACKEND=Agg ../v/bin/python -P harness.py > dry.txt 2>&1; date -u; grep -n -B3 -A12 "Traceback\|^errors" dry.txt | cut -c1-240 | head -150
```

```
total 4416624
drwxr-xr-x 5 runner runner       4096 Dec 25 16:53 .
drwx------ 7 runner runner       4096 Dec 25 16:53 ..
-rw-r--r-- 1 runner runner      21454 Dec 25 15:17 PMC5464375.html
-rw-r--r-- 1 runner runner       2062 Dec 25 16:13 a1.py
-rw-r--r-- 1 runner runner       2885 Dec 25 16:14 a2.py
-rw-r--r-- 1 runner runner       5575 Dec 25 16:15 a3.py
-rw-r--r-- 1 runner runner      13185 Dec 25 16:15 a3.txt
-rw-r--r-- 1 runner runner        293 Dec 25 16:27 a4.py
drwxr-xr-x 3 runner runner       4096 Dec 25 15:17 bw
-rw-r--r-- 1 runner runner      11716 Dec 25 15:17 bwt.zip
-rw-r--r-- 1 runner runner       1103 Dec 25 15:16 c.py
-rw-r--r-- 1 runner runner        757 Dec 25 15:19 dev.py
-rw-r--r-- 1 runner runner        397 Dec 25 16:25 eh.py
-rw-r--r-- 1 runner runner  239121792 Dec 25 16:48 fits.pkl
-rw-r--r-- 1 runner runner        948 Dec 25 15:42 full.py
-rw-r--r-- 1 runner runner        805 Dec 25 16:27 full2.py
-rw-r--r-- 1 runner runner       1486 Dec 25 16:15 hd.py
-rw-r--r-- 1 runner runner     470700 Dec 25 15:18 im.png
-rw-r--r-- 1 runner runner       1363 Dec 25 15:18 im.py
[... 35 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/nb && export ENT=~/work/encore-registry/encore-registry/entries/willmore-2010 && rm -f x && ../v/bin/python -P build.py $ENT/reproduce_willmore_2010.ipynb && time ../v/bin/python -P harness.py > dry.txt 2>&1; date -u; grep -n -A14 "Traceback\|^errors" dry.txt | cut -c1-240 | head -150; wc dry.txt
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry && cat entries/willmore-2010/measures.py; wc -l claims/willmore-2010.yaml docs/protocol.md
```

```
72 cells 33 todo

real	0m17.610s
user	0m9.619s
sys	0m1.898s
Fri Dec 25 16:55:50 UTC 2026
20:Traceback (most recent call last):
21-  File "/tmp/claude-1001/w/nb/harness.py", line 12, in <module>
22-    try: exec(compile(src,f'cell{i}','exec'),g)
23-         ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
24-  File "cell7", line 11, in <module>
25-TypeError: unsupported operand type(s) for -: 'int' and 'NoneType'
26-   (0 s)
27-##### 9 sanity
28-67 movies: sides [32, 64, 96, 128, 160, 192, 256], frames [600, 8000, 9000, 18000], all read whole: True
29-Frames equal to the one before (one pixel in seven compared): 22 of 609000
30-Median pixel SD of an image, range over movies: 18.7 to 40.7 ; gray levels [46.0, 73.0, 113.0]
31-Neurons whose training movies contain a validation image: 10 of 73
32-
33-Pairs of runs on the same movie: 595. Highest PSTH correlations (last column: same neuron):
[... 138 more lines not kept]
```

```
"""Measures taken from the fitted STRFs, for Willmore et al. (2010).

Each follows a criterion of claims/willmore-2010.yaml or the passage named beside it. Weights are arrays of
10 lags by channels; for the rectified BWT the channels are the positive, then the negative parts of the
729 coefficients of strf.META, whose last one (the constant) has no orientation and is left out of every
class (P1).
"""
import itertools
import zlib

import diptest
import numpy as np
from scipy import stats
from scipy.cluster.hierarchy import linkage, to_tree
from scipy.spatial.distance import pdist

from strf import META, _corr, excitation_index

WAVE = np.concatenate([np.flatnonzero(META["scale"] > 0)] * 2) + np.repeat([0, 729], 728)
SCALE, ORI, EVEN, IY, IX = (np.tile(META[k][:728], 2) for k in ("scale", "ori", "even", "iy", "ix"))
[... 337 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/nb && export ENT=~/work/encore-registry/encore-registry/entries/willmore-2010 && cat > fixc.py <<'E'
import pickle
d=pickle.load(open('c_fits.pkl','rb'))
for f in d['fits'].values():
    for p in ('h','val','test_r','info'): f[p]['bwt_random_frames']=f[p]['bwt_random_split_0']
pickle.dump(d,open('c_fits.pkl','wb'),protocol=5)
s=open('cells.py').read()
s=s.replace('''                           ecc=np.hypot(c["est"][0]["centerXx"] - c["est"][0]["fx"], c["est"][0]["centerXy"] - c["est"][0]["fy"]) / c["est"][0]["monXppd"]
                           if np.size(c["est"][0]["fx"]) == 1 and np.size(c["est"][0]["centerXx"]) == 1 else np.nan,
''','')
open('cells.py','w').write(s)
E
cat > leak.py <<'E'
import pickle,os,sys,collections
import numpy as np
sys.path.insert(0,os.environ['ENT']); d=pickle.load(open('c_resp.pkl','rb')); g={}
import json
src=[c for c in json.load(open(os.environ['ENT']+'/reproduce_willmore_2010.ipynb'))['cells'] if 'def choose_cells' in ''.join(c['source'])][0]
g.update(d); exec(''.join(src['source']),g)
mv=pickle.load(open('c_mov.pkl','rb'))['movies']
for c in g['cells']:
    if not c['val']: continue
    a=mv[c['val'][0]['movie']]['img'][None]; k={x.tobytes():i for i,x in enumerate(a)}
    hit=[(r['movie'],j,k[x.tobytes()],round(float(x.std()),2)) for r in c['est'] for j,x in enumerate(mv[r['movie']]['img'][None]) if x.tobytes() in k]
    if hit: print(c['id'],c['val'][0]['movie'],len(hit),'val frames',len({h[2] for h in hit}),hit[:3])
E
../v/bin/python -P fixc.py; ../v/bin/python -P build.py $ENT/reproduce_willmore_2010.ipynb; (../v/bin/python -P leak.py > leak.txt 2>&1 &  ../v/bin/python -P harness.py > dry.txt 2>&1; wait); cat leak.txt; cat dry.txt | cut -c1-330; date -u
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/w/nb/fixc.py", line 4, in <module>
    for p in ('h','val','test_r','info'): f[p]['bwt_random_frames']=f[p]['bwt_random_split_0']
                                                                    ~~~~^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'bwt_random_split_0'
72 cells 33 todo
/tmp/claude-1001/w/v/lib/python3.13/site-packages/numpy/_core/_methods.py:168: RuntimeWarning: overflow encountered in reduce
  arrmean = umr_sum(arr, axis, dtype, keepdims=True, where=where)
/tmp/claude-1001/w/v/lib/python3.13/site-packages/numpy/_core/_methods.py:201: RuntimeWarning: overflow encountered in reduce
  ret = umr_sum(x, axis, dtype, out, keepdims=keepdims, where=where)
96 neurons, 201 runs
e0035 natrev2004-32.index60.conf.pixel.imsm 1 val frames 1 [('natrev2004-32.index60.1.pixel.imsm', 5838, 195, inf)]
e0037 natrev2004-64.index60.conf.pixel.imsm 1 val frames 1 [('natrev2004-64.index60.1.pixel.imsm', 5838, 195, inf)]
e0071 natrev2004-64.index60.conf.pixel.imsm 1 val frames 1 [('natrev2004-64.index60.1.pixel.imsm', 5838, 195, inf)]
e0072 natrev2004-64.index60.conf.pixel.imsm 1 val frames 1 [('natrev2004-64.index60.1.pixel.imsm', 5838, 195, inf)]
e0073 natrev2004-64.index60.conf.pixel.imsm 3 val frames 1 [('natrev2004-64.index60.1.pixel.imsm', 5838, 195, inf), ('natrev2004-64.index60.2.pixel.imsm', 1945, 195, inf), ('natrev2004-64.index60.1.pixel.imsm', 5838, 195, inf)]
r0314 natrev-128.index60.conf.pixel.imsm 78 val frames 1 [('natrev-128.index60.1.pixel.imsm', 67, 290, inf), ('natrev-128.index60.1.pixel.imsm', 103, 290, inf), ('natrev-128.index60.1.pixel.imsm', 530, 290, inf)]
r0343 natrev-apr-96.index60.conf.pixel.imsm 33 val frames 1 [('natrev-apr-96.index60.1.pixel.imsm', 841, 417, inf), ('natrev-apr-96.index60.1.pixel.imsm', 966, 417, inf), ('natrev-apr-96.index60.1.pixel.imsm', 1289, 417, inf)]
r0344 natrev-apr-128.index60.conf.pixel.imsm 33 val frames 1 [('natrev-apr-128.index60.1.pixel.imsm', 841, 417, inf), ('natrev-
[... 354 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/nb && export ENT=~/work/encore-registry/encore-registry/entries/willmore-2010 && sed -i "s/f\[p\]\['bwt_random_frames'\]=f\[p\]\['bwt_random_split_0'\]/f[p]['bwt_random_frames']=f[p].get('bwt_random_split_0')/" fixc.py && cat >> fixc.py <<'E'
s=open('cells.py').read()
a='''shared = 0
for c in cells:
    if c["val"]:
        a = {x.tobytes() for x in movies[c["val"][0]["movie"]]["img"][None]}
        shared += any(x.tobytes() in a for r in c["est"] for x in movies[r["movie"]]["img"][None])
print("Neurons whose training movies contain a validation image:", shared, "of", sum(bool(c["val"]) for c in cells))
'''
b='''shared = {}
for c in cells:
    if c["val"]:
        a = {x.tobytes(): float(np.ptp(x.astype(float))) for x in movies[c["val"][0]["movie"]]["img"][None]}
        shared[c["id"]] = {k: a[k] for r in c["est"] for x in movies[r["movie"]]["img"][None] if (k := x.tobytes()) in a}
print("Neurons whose training movies contain a validation image:", sum(map(bool, shared.values())), "of", len(shared),
      "; images shared, at most:", max(map(len, shared.values())), "; their range of gray levels, at most:",
      max(v for s in shared.values() for v in s.values()))
'''
assert a in s
open('cells.py','w').write(s.replace(a,b))
E
../v/bin/python -P fixc.py; ../v/bin/python -P build.py $ENT/reproduce_willmore_2010.ipynb; ../v/bin/python -P harness.py > dry.txt 2>&1; awk '/^##### 7 /,/^##### 12/' dry.txt; awk '/^##### 22 /,/^##### 27/' dry.txt; awk '/^##### 32 /,0' dry.txt | cut -c1-400; date -u
```

```
72 cells 33 todo
##### 7 sanity
Runs by area: {'V2': 326} ; cells with natural image runs: 129

Cells by stated image rate and kind of movie:
kind  training  validation
hz                        
7.5          7           6
8.0          2           0
15.0        19          16
30.0         2           0
60.0       115          83
72.0         1           0

The 96 neurons used, by animal:
        neurons  with_validation  median_frames  min_frames  max_frames  median_rate
animal                                                                              
e            65               52         7786.0        1693       31429         19.5
r            16                7        17728.5        8225       71765         14.5
z            15               14         7879.0        4768        7964         28.7
[... 278 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry && grep -n -i "seed\|re-run\|rerun\|run it again\|executed\|60 min\|minutes" docs/protocol.md | cut -c1-260 | head -70; grep -n "def \|add_parser" tools/entry.py | head -80
```

```
127:     If it cannot change the outcome (a plotting bin, a random seed), use a
346:     plotting bin, a random seed) takes a standard choice, said to be one.
355:     re-runs the claims it changed.
409:- **Take every random seed from the claim.** Do not choose one. The seed of a
412:  second generator for the same claim adds 1 to the seed, a third adds 2. Two
413:  attempts on a claim then start from the same seed, and each claim's section
415:  numbers. Never make a generator without a seed.
416:- **Say how much the seed matters.** A result that depends on random draws (a
418:  is computed under the claim's seed and under four more: the seed plus 1000,
420:  the notes. The outcome is the one under the claim's own seed: the criterion
422:  set `seed_sensitive: true` on the outcome (step 5).
430:  Aim for under ten minutes, and keep every notebook under sixty in your own
431:  run. The verifier's re-run and the pull request's checks allow eighty, as a
447:  works; do not re-run whole notebooks to test a change. Time the subset and
491:`python` in entry.yaml (the registry's current one for a new entry). Commit notebooks without outputs. Read the executed copy in
492:`executed/<name>/` and confirm the conclusions still match the numbers: counts
495:`run` keeps a stamp of what it ran from beside the executed copies in
496:`executed/<name>/`. When nothing it reads has changed since (the entry's files,
499:yours starts with the executed copies of the entry as it is, when a run of it
544:- **`seed_sensitive`**: `true` on an outcome that is not the same under all
[... 36 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry && sed -n 1,420p docs/protocol.md
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry && cat claims/willmore-2010.yaml
```

```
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
- The **author** tests the claims on the dataset. It reads the paper to
  understand the claims, but the claims file binds it: it cannot change a
  claim's statement, expected values or criterion. A method detail the file
  lacks it takes from the paper, citing the passage, and it asks a reader
  only when it believes the file misreads the paper.
[... 400 more lines not kept]
```

```
<persisted-output>
Output too large (57.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/a8b3eea7-c9b2-4866-9b69-24eb29465d0d/tool-results/bw44sy919.txt

Preview (first 2KB):
# Claims for Willmore, Prenger & Gallant (2010), "Neural Representation of Natural Images in Visual
# Area V2", Journal of Neuroscience 30(6), 2102-2114, doi:10.1523/jneurosci.4099-09.2010, on CRCNS
# data set v2-1.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-25,
# protocol as stated in docs/protocol.md (Reader), version pilot-20.
#
# Text read: the version of record as the PubMed Central article page, flattened to text under
# paper/ (main text, Materials and Methods, figure legends, Table 1). The text cites no supplement.
# No PDF was supplied, so no figure was seen, and the displayed equations are missing from the text:
# the STRF model, the loss, the two boosting updates, and the definition of the excitation index E
# in the Figure 6 inset. The prose around each one says what it does; see E below. The data set's
# description (paper/v2-1.data-description.txt) was read only to know what it holds; no claim comes
# from it.
#
# Code: the paper links none. It cites other papers for the wavelet transform (BWT, Willmore et al.,
# 2008), for boosting (Friedman, 2001) and for explainable variance (David and Gallant, 2005). Those
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry && sed -n 420,660p docs/protocol.md; sed -n 596,732p tools/entry.py
```

```
the notes. The outcome is the one under the claim's own seed: the criterion
  is applied as it is written. When the five do not all give that outcome,
  set `seed_sensitive: true` on the outcome (step 5).
- **Put loading and reusable measures in a helper module**, so later notebooks
  on the dataset can import it. Say in its docstring where a parameter comes
  from: the claim's criterion (which cites the paper or its code), the
  passage of the paper it was taken from (author, step 1.6), an assumption
  (say what and why), or a standard choice for a detail that cannot change a
  result (say so).
- **Keep it fast.** Reduce the data to what the analysis needs as it loads.
  Aim for under ten minutes, and keep every notebook under sixty in your own
  run. The verifier's re-run and the pull request's checks allow eighty, as a
  download from the archive can be slower there; that margin is not for
  using. If the analysis
  runs many small model fits, limit linear-algebra threads to one.
- **Keep it within memory.** The runner has 16 GB of memory and 4 CPUs, shared
  with the agent itself. Read a large file as a stream (decompress and iterate
  over it, or read the slices needed), not whole into memory; hold one large
  file's contents at a time; and run in parallel only as many as fit. A run
  that exhausts the memory ends the whole job, with nothing saved: on
[... 358 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry && sed -n 28,330p claims/willmore-2010.yaml
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry && sed -n 330,600p claims/willmore-2010.yaml
```

```
# in each frame, the CRF size relative to the image, the area and the animal.
# The data set's description says that it holds V2 cells, that V1 cells from the same laboratory are
# in CRCNS pvc-4, and that its stimulus classes are gratings, natural images (NatRev) and simulated
# saccades over natural images (Nat). The paper describes only the rapid random sequence of natural
# images, and does not say that its 46 V1 neurons are those of pvc-4.
#
# THE STRF PIPELINE, used by every claim ("the standard STRF" below), with where each part is from:
# - Each image is decomposed by the BWT over a region of 3 r x 3 r, r being the CRF diameter, into
#   729 responses: odd and even wavelets, four orientations, scales f, 3f and 9f (Figure 1 legend;
#   Methods, STRF estimation).
# - Each response is half-wave rectified, positive and negative parts apart, giving 1458 channels,
#   whose means and SDs are standardized (Methods, STRF estimation).
# - The response is a weighted linear sum of the channels at 10 time lags, 14,580 weights in all
#   (Methods, STRF estimation; Cluster analysis).
# - L2Boost from a zero vector, mean-square-error loss, step of 1% of the SD of the PSTH, one
#   coefficient per iteration, the one with the largest gradient (Methods, Boosting).
# - Two subsets of 10% of the data are reserved; fitting stops when predictions of the first start
#   to decrease; the second measures predictions (Methods, Boosting).
# - Positive weights are excitatory, negative weights suppressive (Methods, Boosting).
# - E is "a contrast ratio between the summed excitatory (h+) and suppressive (h-) weights assigned
[... 283 more lines not kept]
```

```
evenly between the clusters (41 of 96, 43%, in cluster A and 55, 57%, in cluster B); the
    distributions differ significantly. About half of V2 is thus similar to V1 and half is distinct.
  source: Figure 4; Results, The V2 population is heterogeneous
  quote: V1 neurons (white rectangles) tend to fall in cluster A (36 of 46; 78%), whereas V2 neurons
    (black rectangles) are evenly distributed between the two clusters (41 of 96; 43% in cluster A,
    remainder in cluster B). The difference in the distribution of V1 and V2 neurons across the two
    clusters is significant
  statistics:
  - test: chi-square test
    statistic: chi2 = 15.19, df = 1
    p: 9.6e-5
    n: 139 as printed; the sample is 142 neurons
  expected:
  - quantity: V1 neurons in cluster A
    value: 78
    tolerance: 7.8
    unit: "%"
  - quantity: V2 neurons in cluster A
    value: 43
    tolerance: 4.3
[... 251 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry && sed -n 600,877p claims/willmore-2010.yaml
```

```
normalizing for the primary excitatory orientation.
  source: Results, Suppressive tuning in V2 confers selectivity for higher-order image structure, paragraph 6
  quote: The pattern of suppression observed across the entire sample of strongly suppressed V2 neurons is
    diverse, even after normalizing for the primary excitatory orientation.
  depends_on:
  - fig4-two-clusters
  criterion: The paper gives no measure, figure or test for this. What it allows is a description, the
    suppressive weights of each V2 neuron of cluster B at 0, 45 and 90 degrees from its primary
    orientation, inside and outside the CRF (the classes of Methods, Cluster analysis). Diverse is read as
    (a) no single one of these six classes is the strongest suppressive class in more than half of the
    neurons, or (b) the mean pairwise distance between the neurons' suppressive class vectors, scaled to
    length 1, is larger than that between their excitatory ones. Reproduced when both readings hold;
    when they disagree the author adopts one or blocks the claim (protocol, step 3). Both are assumptions.
- id: table1-spatial-structure
  statement: The stronger suppression in V2 does not depend on the spatial structure of the model's filters;
    with center-surround filters added, with difference-of-Gaussians or with single pixels, the excitation
    index is still significantly higher in V1 than in V2.
  source: Table 1, rows 2 to 4; Results, Increased suppression in V2 relative to V1 is not a modeling
    artifact, paragraph 3
  quote: The values of excitation index in V1 and V2 vary somewhat from model to model. However, in all
[... 258 more lines not kept]
```

**Agent**

The analysis cells now run without errors on the cached fits. Next I'm writing the conclusions, which I'll correct against the real run.

**Agent calls Bash**

```bash
cd $TMPDIR/w && head -c 600 ls.txt; grep -i "md5\|checks" ls.txt | head; cat ~/work/encore-registry/encore-registry/entries/willmore-2010/entry.yaml; sed -n 1,60p ~/work/encore-registry/encore-registry/entries/willmore-2010/v2data.py; sed -n 1,30p ~/work/encore-registry/encore-registry/entries/willmore-2010/strf.py; cd ~/work/encore-registry/encore-registry; cat entries/fouke-2025/README.md; python - <<'E'
import json
nb=json.load(open('entries/fouke-2025/'+__import__('os').popen('ls entries/fouke-2025 | grep ipynb').read().split()[0]))
print(''.join(nb['cells'][0]['source'])[:3500]); print('=====',''.join(nb['cells'][-1]['source'])[:3000])
E
```

```
v2-1/V2Data01.zip 36
   V2Data1/DGrat/e0046/gratrev2004-192.index60.1.pixel.imsm 294912024 57199761 1636823490
   V2Data1/DGrat/e0046/e0046.edrev3.006.p1.mat 15234224 436921 3681450176
   V2Data1/DGrat/e0046/e0046.edrev3.006.p1_summary_file.mat 775 768 2439534566
   V2Data1/DGrat/e0050/e0050.edrev3.005.p1_summary_file.mat 775 766 3317793220
   V2Data1/DGrat/e0050/e0050.edrev3.005.p1.mat 30274944 632761 763572641
   V2Data1/DGrat/e0050/gratrev2004-256.index60.1.pixel.imsm 524288024 86319893 3142670568
   V2Data1/DGrat/e0072/e0072.edrev3.005.p1.mat 21079552 551555 2782964574
   V2Data1/DGrat/e00schema_version: 1
name: willmore-2010
type: reproduction
title: Suppressive tuning of V2 neurons to natural images (Willmore et al. 2010)
description: Tests the V2 findings of Willmore, Prenger and Gallant (2010) on CRCNS data set v2-1. It
  fits the rectified Berkeley wavelet transform model by boosting to 96 V2 neurons shown rapid sequences of
  natural images, scores it on repeated validation images, compares it with alternative models, and
  tests the clusters of neurons and the distribution of the excitation index. The V1 neurons
  of the paper are not in the data set.
license: Apache-2.0
python: "3.13"
notebooks:
[... 225 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; sed -n 1,75p attempts/fouke-2025-01.yaml; grep -n -A12 "^findings" attempts/fouke-2025-01.yaml; grep -n -A14 "^inputs" attempts/fouke-2025-01.yaml; grep -n "Boosting\|explainable variance\|jackknife" paper/10.1523-jneurosci.4099-09.2010.txt | cut -c1-300 | head -20
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/w/nb && curl -s https://crcnsarchive.s3-us-west-2.amazonaws.com/v2-1/checksums.md5 | head -3; cat > text.py <<'PYEOF'
T = {}
SENT = "A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method."
T["header"] = """
# Reproducing Willmore, Prenger and Gallant (2010) from CRCNS v2-1

**Paper.** Willmore BDB, Prenger RJ, Gallant JL (2010). Neural representation of natural images in visual area V2. *Journal of Neuroscience* 30(6), 2102-2114. [doi:10.1523/jneurosci.4099-09.2010](https://doi.org/10.1523/jneurosci.4099-09.2010). The claims file was written from the version of record (PubMed Central page, no PDF, displayed equations missing).

**Data set.** [CRCNS v2-1](https://crcns.org/data-sets/vc/v2-1), streamed from the archive's public bucket. CRCNS data sets have no versions and the paper cites none, so the version is recorded as `unversioned`; the archive's MD5 checksums, printed in the first data check, say which files were read.

**What it holds.** Responses of V2 neurons only. The natural image runs of 96 of them match the paper's V2 sample. The paper's 46 V1 neurons are not in it, so every claim that compares V1 with V2 is blocked.

**From outside the data set.** The nine 3 x 3 mother wavelets of the Berkeley wavelet transform (BWT), from the first author's code (MATLAB File Exchange 19860, version 1.1.0). The metadata of CRCNS pvc-4 are read once, to show that it does not hold the missing V1 neurons.

**The model.** One STRF per neuron: 1458 half-wave rectified wavelet channels at 10 lags, fitted by boosting (`strf.py`). Details the paper leaves open are the readings P1 to P6 of the claims file. The first reading of each is adopted and the others are shown.

**Seeds.** Each claim's generator is seeded with `zlib.crc32(b"willmore-2010/<claim>")`, and again with 1000 to 4000 added. The paper does not say which tenths of the training data are reserved for stopping and testing, so they are drawn at random. All claims share the fits, so this draw uses the seed of `strf-prediction-accuracy`; "draw 1" to "draw 4" are its four further seeds. While this was being developed the last two tenths were reserved instead. That was changed to the seeded draw after results had been seen, because outcomes depended on the choice and the protocol asks for a seeded draw. The old choice is shown as `bwt_last_tenths`.

| Claim | Status |
|---|---|
| strf-prediction-accuracy, prediction-correlation, prediction-no-cluster-difference | tested on V2 |
| table1-bwt-predicts-best, table1-linear-model | tested on V2 |
| fig4-two-clusters, fig4-subclusters, fig4-a2-broad-orientation | tested on V2 |
| fig7-suppression-by-subcluster, fig7-excitation-similar | tested on V2 |
| fig6bc-bimodal, fig6c-cluster-b-more-suppressed, fig6de-no-animal-difference, fig6f-suppression-in-crf | tested on V2 |
| cluster-a-single-channel, cluster-b-few-excitatory-many-suppressive, fig5b-v2-example, suppression-diverse, fig10-frequency-pooling | tested on V2 |
| fig8b-no-fit-quality-bias | tested on V2 |
| prediction-no-area-difference, fig4-area-distribution, fig6ab-excitation-index, fig6a-v1-unimodal, fig5a-v1-example | blocked: no V1 data |
| jackknife-excitation-index, table1-spatial-structure, table1-output-nonlinearity, table1-logistic-threshold, table1-contrast-normalization | blocked: no V1 data (V2 values shown) |
| fig8a-no-strength-bias, fig9-suppression-increases-selectivity, fig9b-suppressive-channel-twice | blocked: no V1 data |
"""
T["check1"] = "The PSTH equals the mean of the trials, the display rate is 60 Hz and the CRF sizes lie in the paper's range. Next come the movies, and a search for recordings deposited twice."
T["check2"] = """
Every movie used was read whole and shows a new image in every frame. Ten neurons have one validation image that also occurs in their training movies, one frame of 600; the paper says none does. No two neurons have the same responses: the most similar runs are repeats of one neuron.
"""
T["method"] = """
## Fitting

`strf.fit_all` fits every model to every neuron: the adopted STRF, its other readings, ten jackknives and the nine alternative models. Sources and assumptions are in the docstrings of `strf.py`. In short:

- Images: the central 3 x 3 CRF diameters, area-averaged to 27 x 27 pixels (P1 a; Methods, STRF estimation; Figure 1 legend).
- Boosting: steps of 1% of the SD of the PSTH, one weight at a time (Methods, Boosting). Fitting stops at the best correlation on the first reserved tenth (P4 a).
- Validation: the 600 images of the repeated set, less the first ten frames, for which not all lags exist.
"""
T["check3"] = "The prediction is best with no shift and falls to nothing two frames away, and the STRFs peak mostly at lags of 2 to 4 frames (33 to 67 ms). The stimulus and the responses share a clock."
T["q_pred"] = """
> The STRFs generally provide good predictions of responses to the cross-validation set, accounting for 40% (V1) and 30% (V2) of explainable variance

> We find that the typical coefficient between the actual neural response and the predicted response is ~0.3. Such a correlation coefficient is significant at a vanishingly small value

Only neurons whose validation images were all shown at least 10 times are scored, as in the paper (Methods, Cross-validation of STRFs). The formula for explainable variance was not obtainable (David and Gallant, 2005), so two standard forms are shown.
"""
T["r_strf-prediction-accuracy"] = """
**Result: partially reproduced.** V1 is not in the data set. In V2 the median correlation is 0.323, within the tolerance of 0.27 to 0.33; this is the claims file's reading (b) of the quantity, the correlation itself. The mean, 0.337, is just outside, and one of the five draws has a median of 0.334, also outside. Read as Table 1 is headed, squared correlation over the explainable fraction, the STRFs account for 12% (median) to 16% (mean) and the claim fails.
"""
T["r_prediction-correlation"] = """
**Result: reproduced.** The median correlation on the validation set is 0.323 in V2, within 0.27 to 0.33. Under draw 4 the median and the mean are both just above 0.33. A correlation of 0.3 over the 590 scored frames has p = 9.8e-14, below the paper's 1e-7. On the second reserved tenth, single presentations, the median is 0.169.
"""
T["q_models"] = """
> In all cases, the predictions of the rectified BWT model are similar or better than those of the alternative models.

> This model is notable because it fits the data extremely poorly in both V1 and V2.

All models are fitted with the same reserved tenths (the adopted draw only, as five draws of every model would not fit the time limit). Center-surround filter sizes at each scale are an assumption (`strf.py`).
"""
T["r_table1-bwt-predicts-best"] = """
**Result: partially reproduced.** In V2 no alternative exceeds the rectified BWT by more than 10% under any summary: the largest ratio is 1.067. V1 cannot be tested. The explainable variance values of Table 1 are mostly not matched: at most three of nine V2 values are within 10%, taking the correlation as the quantity.
"""
T["r_table1-linear-model"] = """
**Result: partially reproduced.** In V2 the linear model predicts worst under all four summaries, and 48 of 50 neurons are better predicted by the rectified BWT. Its mean explained variance is 0.065, against 0.09 in the paper. The unrectified logistic models are nearly as poor. Its median E in V2 is -0.02 (paper 0.01). The V1 half, and the test of E between areas, cannot be done.
"""
T["q_clusters"] = """
> Neurons in the combined sample are divided into two significantly separated major clusters

> Cluster A has two significant subclusters, A1 and A2 ( p = 0.043; randomization test). ... Cluster B also has two significant ( p < 0.001; randomization test) subclusters.

The clusters here are of the 96 V2 neurons alone; with the 46 V1 neurons they could differ. In the paper A is the cluster with most V1 neurons. Here A is the one with the higher median E, following Figure 6c, which is an assumption. A2 and B2 are named by their definitions in the claims file.
"""
T["r_fig4-two-clusters"] = """
**Result: reproduced.** The top division of the 96 V2 neurons is larger than in all 1000 reshuffles of the columns, under all five draws and all eight readings of the classes. Permuting the 25 values within neurons gives p of 0.009 at most. Cluster A has 26 neurons and B has 70.
"""
T["r_fig4-subclusters"] = """
**Result: reproduced.** Reshuffling the columns within each cluster, both A and B divide further with p < 0.05 (0 of 1000 for each), under all five draws and all eight readings. The other reshuffle, within neurons, does not agree in every draw: p reaches 1.0 for B and 0.116 for A.
"""
T["r_prediction-no-cluster-difference"] = """
**Result: reproduced.** Explained variance does not differ between A and B (p = 0.19; medians 0.06 and 0.13). It is not a firm absence: draw 1 gives p = 0.010, all 73 neurons with a validation run give p = 0.044, and the four subclusters differ (p = 0.017).
"""
T["r_fig7-suppression-by-subcluster"] = """
**Result: reproduced.** Mean summed suppression is 0.016 in A1, 0.156 in A2, 0.457 in B1 and 0.477 in B2, the order the paper gives, and the same with unit-length vectors. B1 and B2 are nearly equal, and under draws 3 and 4 one subcluster breaks the order. At the peak latency alone B1 exceeds B2.
"""
T["r_fig7-excitation-similar"] = """
**Result: not reproduced.** The excitatory sum is largest at 0 degrees in A1 and B1 only; in A2 and B2 it is largest at 45 degrees. The 45 degree sum pools two orientations. Taken as their mean, 0 degrees is largest in three subclusters, and in all four under the other draws, so the outcome rests on how Figure 7 treats 45 degrees, which the paper does not say.
"""
T["r_fig4-a2-broad-orientation"] = """
**Result: reproduced.** The share of excitation at 0 degrees is 0.66 in A1 and 0.23 in A2 (p = 4.5e-05), and the second index agrees (p = 0.002). Under draws 2 and 4 the subclusters of A do not differ.
"""
T["r_cluster-a-single-channel"] = """
**Result: not reproduced.** One channel holds more than half of the excitatory weight in 4 of 26 neurons, and more than twice the next in 9 of 26. Suppression in A1 is weak (median E 1.00), but its largest sum is at 45 degrees, not 90. Draw 1, with 11 neurons in A, meets one of the two parts.
"""
T["r_cluster-b-few-excitatory-many-suppressive"] = """
**Result: not reproduced.** Counting channels with any weight, suppressive ones outnumber excitatory ones in 25 of 70 neurons. Counting the channels that hold half of the weight, they do in 47 of 70, which would meet the criterion. The two readings disagree under every draw; the first is adopted, as the paper speaks of a number of channels.
"""
T["r_fig5b-v2-example"] = """
**Result: not reproduced.** No neuron of B2 meets the rule under the adopted draw. Under draws 2, 3 and 4 between two and four neurons do, so the outcome depends on the draw. The rare part is a strongest wavelet that is vertical, of middle scale and central (1 of 39); suppression at several orientations is common (31 of 39).
"""
T["r_fig10-frequency-pooling"] = """
**Result: reproduced.** By the rule of the claims file, 56 of 70 neurons of cluster B pool at one orientation over two or more scales and 16 over all three; 18 do so for horizontal. Every draw has such neurons. The rule is easy to meet: it asks for no minimum weight.
"""
T["r_suppression-diverse"] = """
**Result: not reproduced.** One class, 45 degrees outside the CRF, is the strongest in 55 of 70 neurons. The suppressive vectors are also closer to each other than the excitatory ones (0.548 against 0.668), except under draw 3. That class holds 44% of the wavelets, so the first reading is hard to meet.
"""
T["q_index"] = """
> The overall V1-V2 distribution is significantly non-unimodal at p = 0.005, and the V2 distribution is significantly non-unimodal at p = 0.002.

> Cluster B (pink, orange) contains neurons with significantly stronger tuned suppression than cluster A

> No significant differences in the excitation index were found for different animals in this study.

> For most V2 neurons, the suppressive coefficients are mainly found in the CRF (values >0).

> In fact, we find that there is no strong relationship, indicating that the difference between excitation index in V1 and V2 is not merely an artifact of fit quality.
"""
T["r_fig6bc-bimodal"] = """
**Result: not reproduced.** The dip test on V2 gives p = 0.053 under the claim's seed; the combined sample cannot be tested. It is on the edge: the other four draws give p of 0.017 or less, and a new bootstrap seed alone can bring it below 0.05. The neurons without any suppressive weight (E = 1) carry the effect: without them p is 0.29 or more.
"""
T["r_fig6c-cluster-b-more-suppressed"] = """
**Result: reproduced.** Median E is 0.76 in A and 0.26 in B (Welch p = 5.2e-08). A is named here for its higher E, so the direction is given; 1000 random divisions reach p = 1.3e-05 at the smallest. Under draw 3 the clusters fall differently and do not differ (p = 0.2).
"""
T["r_fig6de-no-animal-difference"] = """
**Result: partially reproduced.** In V2 the excitation index does not differ between the three animals (medians 0.38, 0.25 and 0.34; p = 0.46), nor under any other draw. V1 cannot be tested.
"""
T["r_fig6f-suppression-in-crf"] = """
**Result: not reproduced.** Suppressive weight lies mostly in the central square in 16 of 73 V2 neurons (scale level 2, all lags), and in at most 21 of 74 under the other draws. At the peak latency alone it does in 24 of 46, just over half. The surround has eight squares against one: per square, the center is stronger in 42 of 73.
"""
T["r_fig8b-no-fit-quality-bias"] = """
**Result: reproduced.** In V2, E explains 13% of the variance of the prediction correlation, and at most 24% under the other draws, well below half, the reading adopted for "no strong relationship". There is a relationship: r = -0.36 with p = 0.01, so neurons that are predicted better have more suppression, and the stricter reading of the claims file fails.
"""
T["q_open"] = "The criteria applied to every reading of the pipeline: which tenths are reserved, where fitting stops, which image region is used, lags, and which STRF is taken."
T["r_open"] = """
The two top clusters, the subclusters, pooling over scales and the absence of an animal difference hold under nearly every reading. The comparisons that depend on which neurons fall in which cluster change from fit to fit, as does the dip test. Stopping at the first fall of the prediction (`bwt_fall`) leaves STRFs of a few weights that predict poorly.
"""
T["q_blocked"] = "V2 values for the blocked claims, for the reader's interest. They decide no outcome."
R, P, N = "reproduced", "partially reproduced", "not reproduced"
OUT = [("strf-prediction-accuracy", P), ("prediction-correlation", R), ("prediction-no-cluster-difference", R), ("table1-bwt-predicts-best", P),
       ("table1-linear-model", P), ("fig4-two-clusters", R), ("fig4-subclusters", R), ("fig4-a2-broad-orientation", R),
       ("fig7-suppression-by-subcluster", R), ("fig7-excitation-similar", N), ("fig6bc-bimodal", N), ("fig6c-cluster-b-more-suppressed", R),
       ("fig6de-no-animal-difference", P), ("fig6f-suppression-in-crf", N), ("cluster-a-single-channel", N), ("fig5b-v2-example", N),
       ("cluster-b-few-excitatory-many-suppressive", N), ("suppression-diverse", N), ("fig8b-no-fit-quality-bias", R), ("fig10-frequency-pooling", R)]
SENS = {"strf-prediction-accuracy", "prediction-correlation", "prediction-no-cluster-difference", "fig4-a2-broad-orientation", "fig7-suppression-by-subcluster",
        "fig7-excitation-similar", "fig6bc-bimodal", "fig6c-cluster-b-more-suppressed", "cluster-a-single-channel", "fig5b-v2-example"}
BLOCKED = ["prediction-no-area-difference", "jackknife-excitation-index", "fig4-area-distribution", "fig6ab-excitation-index", "fig6a-v1-unimodal", "fig5a-v1-example",
           "table1-spatial-structure", "table1-output-nonlinearity", "table1-logistic-threshold", "table1-contrast-normalization", "fig8a-no-strength-bias",
           "fig9-suppression-increases-selectivity", "fig9b-suppressive-channel-twice"]
T["summary"] = f"""
## Summary

{SENT}

| Claim | Outcome | Same under all five draws |
|---|---|---|
""" + "\n".join(f"| {c} | {o} | {'no' if c in SENS else 'one draw run' if c.startswith('table1') else 'yes'} |" for c, o in OUT) + "\n" + "\n".join(f"| {c} | blocked: data missing | |" for c in BLOCKED) + """

**How the analysis differs from the paper's.** V2 only: the clusters are of 96 neurons, not 142, and cluster A is named by its higher E. Validation scores use the 50 neurons whose images were all shown 10 times. The reserved tenths, the image region, the stopping rule and the summed lags follow the first reading of the claims file. The reserved tenths alone change ten outcomes.

**What was found about the data set.**

- All natural image runs are from V2. The V1 neurons are not here, and pvc-4 holds other V1 recordings.
- Nothing marks the paper's sample. Movies with a new image in every frame and patches of 2 to 4 CRF diameters give exactly 96 neurons from three animals, the paper's count.
- 23 of the 96 have no 60 Hz validation run, and 23 more have images shown fewer than 10 times.
- 73 of the 96 have responses to fewer than 8000 training images, the paper's minimum; the movies have at least 8000.
- One 30 Hz movie is cut off at 2 GB (not used here), and one run has a CRF ratio of 0.
"""
PYEOF
python3 - <<'E'
s=open('cells.py').read()
s=s.replace('pd.set_option("display.width"','np.set_printoptions(legacy="1.25", suppress=True)  # plain numbers in printed lists\npd.set_option("display.width"')
s=s.replace('''code(\'\'\'
area = collections''','''code(\'\'\'
print("Archive checksums (MD5):", v2data.requests.get(v2data.BUCKET + "v2-1/checksums.md5", timeout=60).text, sep="\\\\n")
area = collections''')
s=s.replace('suppressive weight {main','suppressive weight {main')
open('cells.py','w').write(s)
import re
p='entries/willmore-2010/measures.py'
t=open(p).read()
t=t.replace("    w = h[:, WAVE].copy()\n    _, c = primary(h)","    w = h[:, WAVE].astype(float)\n    _, c = primary(h)")
open(p,'w').write(t)
E
export ENT=~/work/encore-registry/encore-registry/entries/willmore-2010
../v/bin/python -P build.py $ENT/reproduce_willmore_2010.ipynb; ../v/bin/python -P harness.py > dry.txt 2>&1; tail -1 dry.txt; awk '/^##### 7 /,/^Runs by/' dry.txt | head -30; awk '/^##### 38 /,/^##### 42/' dry.txt; cd ~/work/encore-registry/encore-registry; python tools/entry.py check entries/willmore-2010; date -u
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/w/nb && export ENT=~/work/encore-registry/encore-registry/entries/willmore-2010 && python3 - <<'E'
import os,sys
s=open('cells.py').read()
a='np.concatenate([b2["A1"], b2["A2"]])).pvalue), 4)'
assert a in s
s=s.replace('round(float(stats.mannwhitneyu(b2[g], np.concatenate([b2["A1"], b2["A2"]])).pvalue), 4)','float(f\'{stats.mannwhitneyu(b2[g], np.concatenate([b2["A1"], b2["A2"]])).pvalue:.1g}\')')
open('cells.py','w').write(s)
sys.path.insert(0,'.'); import text as t
rows="\n".join(f"| {c} | {o.capitalize()} |" for c,o in t.OUT)+"\n"+"\n".join(f"| {c} | Blocked: data missing |" for c in t.BLOCKED)
open(os.environ['ENT']+'/README.md','w').write(f"""# Willmore, Prenger & Gallant (2010) from CRCNS v2-1

Tests the findings of [Willmore et al. (2010)](https://doi.org/10.1523/jneurosci.4099-09.2010) on
[CRCNS v2-1](https://crcns.org/data-sets/vc/v2-1), recordings of macaque V2 neurons shown rapid
sequences of natural images. A model of each neuron's tuning, a weighted sum of rectified wavelet
channels, is fitted by boosting to 96 V2 neurons, the paper's V2 count. The paper's 46 V1 neurons are
not in the data set, so the claims that compare the two areas are blocked.

| Claim | Outcome |
|---|---|
{rows}

{t.SENT}

The paper does not say which tenths of the data are reserved to stop the fits. They are drawn at random
here, and ten of the outcomes change with the draw; the notebook and the attempt record say which. The
record, with the reasons and the differences from the paper's method, is
[`attempts/willmore-2010-01.yaml`](../../attempts/willmore-2010-01.yaml).

Checks made on the data: the PSTH against the single trials, the display rate, the ranges of CRF sizes
and rates, that every movie is whole and changes image in every frame, that validation images are not in
the training movies (one image is, for ten neurons), that no recording is deposited twice under two
neurons, and that stimulus and response share a clock.

- `reproduce_willmore_2010.ipynb`: the analysis. It takes about 45 minutes, most of it fitting.
- `v2data.py`: streams the responses and the stimulus movies, and reduces the movies to 27 x 27 pixels.
- `strf.py`: the wavelet transform, the boosting, and the alternative models.
- `measures.py`: explainable variance, the 25 classes, the clustering tests and the other measures.
""")
E
../v/bin/python -P build.py $ENT/reproduce_willmore_2010.ipynb; cd ~/work/encore-registry/encore-registry; rm -rf entries/willmore-2010/__pycache__; python tools/entry.py -h | head -20; date -u; python tools/entry.py all entries/willmore-2010 2>&1 | tail -40; date -u
```

```
72 cells 0 todo
usage: entry.py [-h] [--output-dir OUTPUT_DIR] [--timeout TIMEOUT]
                [--max-minutes MAX_MINUTES] [--fresh] [--python PYTHON]
                [--before BEFORE]
                {lock,check,run,all,handover,upgrade-python,hash}
                entry [entry ...]

Lock, check and run one entry. This is the whole local workflow for a deposit.

    python tools/entry.py lock  entries/<name>   # pin the environment
    python tools/entry.py check entries/<name>   # validate metadata and conventions
    python tools/entry.py check entries/*/       # the same for every entry, in one process
    python tools/entry.py run   entries/<name>   # execute every notebook from a clean environment
    python tools/entry.py all   entries/<name>   # check, then run
    python tools/entry.py handover entries/<name> # the verifier's package, from the executed copies

`lock` compiles the entry's requirements.in (direct dependencies only) into
requirements.lock.txt with every version pinned.

`check` validates entry.yaml, and the claims and attempt files that mention
[... 6 more lines not kept]
```

**Agent**

The full run took 43 minutes and passed. Now I'll compare its numbers with the conclusions I wrote.

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry/executed/willmore-2010 && ls; python - <<'E' > $TMPDIR/w/nb/real.txt
import json
nb=json.load(open('reproduce_willmore_2010.ipynb'))
for i,c in enumerate(nb['cells']):
    if c['cell_type']!='code': continue
    print('#####',i,(c['metadata'].get('tags') or [''])[0])
    for o in c['outputs']:
        t=''.join(o.get('text',[])) or ''.join(o.get('data',{}).get('text/plain',[]))
        print(t[:9000])
E
cd $TMPDIR/w/nb; grep -v "^   (\|^\[" dry.txt > d1; grep -v "^\[\|^<Figure\|^$" real.txt > r1; grep -v "^$" d1 > d2; diff d2 r1 | cut -c1-420
```

```
<persisted-output>
Output too large (54.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/a8b3eea7-c9b2-4866-9b69-24eb29465d0d/tool-results/bltdf9mnw.txt

Preview (first 2KB):
reproduce_willmore_2010.ipynb
result.json
59,61c59,61
< 67 movies: sides [32, 64, 96, 128, 160, 192, 256], frames [600, 8000, 9000, 18000], all read whole: True
< Frames equal to the one before (one pixel in seven compared): 22 of 609000
< Median pixel SD of an image, range over movies: 18.7 to 40.7 ; gray levels [46.0, 73.0, 113.0]
---
> 56 movies: sides [32, 64, 96, 128, 160, 192, 256], frames [600, 8000, 9000, 18000], all read whole: True
> Frames equal to the one before (one pixel in seven compared): 1 of 455800
> Median pixel SD of an image, range over movies: 21.2 to 40.7 ; gray levels [46.0, 73.0, 113.0]
111,152c111,147
< bwt_last_tenths                2.0     0.0         123.5            91.5
< bwt_whole_image_last_tenths    2.0     0.0         130.0            92.5
< bwt                            0.0     0.0         111.5            83.5
< bwt_whole_image                1.0     0.0          96.0            72.0
< bwt_draw_1                     1.0     0.0         109.0            73.5
[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/nb; awk '/^##### 13 /,/^##### 32/' real.txt | cut -c1-330
```

```
##### 13 finding-sample-not-marked
cells with natural image runs: 129 ; with a training movie at 60 Hz: 115
  with a new image in every frame (index60 movies): 106 ; animals {'e': 70, 'r': 20, 'z': 16}
  and patches of 0 to 99 CRF diameters: 106 ; animals {'e': 70, 'r': 20, 'z': 16}
  and patches of 2 to 4 CRF diameters: 96 ; animals {'e': 65, 'r': 16, 'z': 15}
  and patches of 2 to 3.5 CRF diameters: 76 ; animals {'e': 55, 'r': 8, 'z': 13}
  and patches of 2.5 to 4 CRF diameters: 90 ; animals {'e': 60, 'r': 15, 'z': 15}

indexfast movie natrev_100_2.indexfast.pixel.imsm : share of the first 300 frames equal to the one before: 0.48
Paper: 96 V2 neurons of three animals; a new image in every 16.7 ms frame; patches of two to four CRF diameters

##### 14 finding-validation-missing
neurons with a 60 Hz validation run: 73 of 96
  every scored image shown at least 10 times: 50 ; at least 8 times: 68
  fewest presentations below 8:
 cell  images_shown  least  median
e0040           600      4     6.0
e0083            77      0     0.0
e0086           600      3     4.0
r0314           600      2     3.0
[... 141 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/nb; awk '/^##### 32 /,0' real.txt | cut -c1-700
```

```
##### 32 claim:fig4-two-clusters
Neurons clustered: 96 ; without an excitatory weight: [] ; sizes {'A1': 7, 'A2': 6, 'B1': 34, 'B2': 49}
  columns reshuffled 1000 times: top separation 3.84, 95th percentile of the null 3.09, p = 0.000 (none as large)
  rows reshuffled 1000 times: top separation 3.84, 95th percentile of the null 3.26, p = 0.000 (none as large)
Under the five seeds (draw and reshuffle), p for columns and rows: [(0.0, 0.0), (0.0, 0.0), (0.0, 0.0), (0.0, 0.023), (0.0, 0.0)]
Readings of the 25 classes (primary excitatory or strongest of either sign; coarsest wavelets in or out of the CRF; one channel or four phases):

  excitatory True, coarse in CRF True, four phases False: p 0.000 (columns), 0.000 (rows); sizes {'A1': 7, 'A2': 6, 'B1': 34, 'B2': 49}

  excitatory True, coarse in CRF True, four phases True: p 0.000 (columns), 0.000 (rows); sizes {'A1': 19, 'A2': 6, 'B1': 37, 'B2': 34}

  excitatory True, coarse in CRF False, four phases False: p 0.000 (columns), 0.000 (rows); sizes {'A1': 14, 'A2': 6, 'B1': 33, 'B2': 43}

  excitatory True, coarse in CRF False, four phases True: p 0.000 (columns), 0.000 (rows); sizes {'A1': 6, 'A2': 14, 'B1': 18, 'B2': 58}

  excitatory False, coarse in CRF True, four phases False: p 0.000 (columns), 0.000 (rows); sizes {'A1': 7, 'A2': 6, 'B1': 32, 'B2': 51}

  excitatory False, coarse in CRF True, four phases True: p 0.000 (columns), 0.000 (rows); sizes {'A1': 7, 'A2': 8, 'B1': 46, 'B2': 35}

  excitatory False, coarse in CRF False, four phases False: p 0.000 (columns), 0.000 (rows); sizes {'A1': 16, 'A2': 6, 'B1': 34, 'B2': 40}
[... 199 more lines not kept]
```

**Agent**

Fitting with the final helper moved several borderline results, so I'm rewriting the conclusions to match the executed numbers and leaving the analysis alone. First I need the record schema.

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; ls schema* tools; python - <<'E'
import json,glob
f=[x for x in glob.glob('schema*/*attempt*')][0]; s=json.load(open(f)); print(f)
d=json.dumps(s['properties'].get('outcomes'),indent=0); print(d[:3500]); print(json.dumps(s['properties'].get('findings'))[:3000]); print(json.dumps(s['properties'].get('datasets'))[:800]); print(json.dumps(s.get('$defs',{}))[:3500])
E
grep -n -B2 -A6 "measured" attempts/fouke-2025-01.yaml | head -30; date -u
```

```
schemas:
attempt.schema.json
claims.schema.json
entry.schema.json
paper-match.schema.json
record.schema.json

tools:
__pycache__
agent_run.py
api_schemas
archive_transcripts.sh
archives
author_notes.py
authors.py
backfill_summaries.py
blind.sh
build_dryad_targets.py
build_ebrains_targets.py
build_figshare_targets.py
[... 241 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/nb && grep -n -i "doi" ~/work/encore-registry/encore-registry/paper/v2-1.data-description.txt ~/work/encore-registry/encore-registry/papers/datasets/willmore-2010.yaml | cut -c1-200 | head; cat > upd.py <<'PYEOF'
s=open('text.py').read()
def r(key,new):
    global s
    i=s.index(f'T["{key}"] = """'); j=s.index('"""\n', i+len(key)+12)
    s=s[:i]+f'T["{key}"] = """\n'+new.strip()+'\n'+s[j:]
r("r_strf-prediction-accuracy","""**Result: partially reproduced.** V1 is not in the data set. In V2 the median correlation is 0.324, within the tolerance of 0.27 to 0.33, and it is within it under all five draws; this is the claims file's reading (b) of the quantity, the correlation itself. The mean, 0.338, is just outside. Read as Table 1 is headed, squared correlation over the explainable fraction, the STRFs account for 12% (median) to 16% (mean), and the claim fails.""")
r("r_prediction-correlation","""**Result: reproduced.** The median correlation on the validation set is 0.324 in V2, within 0.27 to 0.33 under all five draws; the mean is 0.338. A correlation of 0.3 over the 590 scored frames has p = 9.8e-14, below the paper's 1e-7. On the second reserved tenth, mostly single presentations, the median is 0.168.""")
r("r_table1-bwt-predicts-best","""**Result: partially reproduced.** In V2 no alternative exceeds the rectified BWT by more than 10% under any of the four summaries: the largest ratio is 1.069. Over all 73 neurons with a validation run one reading of the threshold model reaches 1.13 in one summary, the median explained variance. V1 cannot be tested. The values of Table 1 are mostly not matched: at most three of nine V2 values are within 10%, taking the correlation as the quantity.""")
r("r_table1-linear-model","""**Result: partially reproduced.** In V2 the linear model predicts worst under all four summaries, and 48 of 50 neurons are better predicted by the rectified BWT. Its mean explained variance is 0.063, against 0.09 in the paper. The logistic models without rectification are nearly as poor (0.068 and 0.072). Its median E in V2 is -0.07 (paper 0.01, tolerance 0.064). The V1 half, and the test of E between areas, cannot be done.""")
r("r_fig4-two-clusters","""**Result: reproduced.** The top division of the 96 V2 neurons is larger than in all 1000 reshuffles of the columns, under all five draws and all eight readings of the classes. Permuting the 25 values within neurons gives p of 0.023 at most over the draws. The clusters are uneven: A has 13 neurons and B has 83.""")
r("r_fig4-subclusters","""**Result: reproduced.** Reshuffling the columns within each cluster, both divide further with p < 0.05 (A 0.001, B 0 of 1000), under all five draws and all eight readings. This rests on the reading adopted. Against the same level of the reshuffled complete sample, A does not divide (p = 0.294), and the reshuffle within neurons gives p = 0.998 for A.""")
r("r_prediction-no-cluster-difference","""**Result: not reproduced.** Explained variance differs between A and B (p = 0.005; medians 0.04 and 0.15), where the paper finds no difference. Only 6 scored neurons are in A. Under each of the other four draws, where A is larger, there is no difference (p from 0.19 to 0.81).""")
r("r_fig7-suppression-by-subcluster","""**Result: reproduced.** Mean summed suppression is 0.000 in A1, 0.020 in A2, 0.419 in B1 and 0.427 in B2, the order the paper gives, and the same with unit-length vectors. B1 and B2 are nearly equal: under draws 2 and 3 a subcluster breaks the order, and at the peak latency alone B1 exceeds B2.""")
r("r_fig7-excitation-similar","""**Result: partially reproduced.** The excitatory sum is largest at 0 degrees in A1, A2 and B1, but in B2 it is largest at 45 degrees. Under three of the other draws only two subclusters or fewer peak at 0. The 45 degree sum pools two orientations; taken as their mean, 0 degrees is largest in all four subclusters under every draw. The paper does not say which Figure 7 shows.""")
r("r_fig4-a2-broad-orientation","""**Result: not reproduced.** The share of excitation at 0 degrees is 1.00 in A1 and 0.68 in A2, with 7 and 6 neurons, and does not differ significantly (p = 0.33; second index p = 0.18). Draw 1 finds a difference in both indices, and draws 2 and 4 in the first only.""")
r("r_cluster-a-single-channel","""**Result: partially reproduced.** One channel has more than twice the weight of the next in 8 of 13 neurons, so most are dominated by one channel under that reading; one channel holds more than half of the weight in 6 of 13, just short of most. A1 has next to no suppression (median E 1.00), so none at 90 degrees either, and the second part fails. Under draws 2 to 4 neither part holds.""")
r("r_cluster-b-few-excitatory-many-suppressive","""**Result: not reproduced.** Counting channels with any weight, suppressive ones outnumber excitatory ones in 26 of 83 neurons. Counting the channels that hold half of the weight, they do in 52 of 83, which would meet the criterion. The first is adopted, as the paper speaks of a number of channels, and it gives the same outcome under every draw.""")
r("r_fig5b-v2-example","""**Result: reproduced.** One neuron of B2, z0109, meets the rule at its peak latency. This is a claim of existence and it holds narrowly: draws 1 and 3 find one neuron, a different one each, and draws 2 and 4 find none. The rare part is a strongest wavelet that is vertical, of middle scale and central (1 of 49); suppression at two or more orientations is common (36 of 49).""")
r("r_fig10-frequency-pooling","""**Result: reproduced.** By the rule of the claims file, 65 of 83 neurons of cluster B pool at one orientation over two or more scales and 16 over all three; 20 do so for horizontal. Every draw has such neurons. The rule is easy to meet: it asks for no minimum weight.""")
r("r_suppression-diverse","""**Result: not reproduced.** One class, 45 degrees outside the CRF, is the strongest in 61 of 80 neurons. The suppressive vectors are also closer to each other than the excitatory ones (0.597 against 0.673). Both hold under all five draws. That class covers 44% of the wavelets, so the first reading is hard to meet.""")
r("r_fig6bc-bimodal","""**Result: partially reproduced.** The dip test rejects a unimodal E in V2 (p = 0.003); the combined sample cannot be tested. Draw 2 gives p = 0.054, the others 0.005 or less. The 12 neurons without any suppressive weight (E = 1) carry the effect: without them p is 0.907, so the distribution shows a pile-up at the limit of E, not two separate groups.""")
r("r_fig6c-cluster-b-more-suppressed","""**Result: reproduced.** Median E is 1.00 in A and 0.31 in B (Welch p = 4.5e-09). A is named here for its higher E, so the direction is given; 1000 random divisions reach p = 5.9e-05 at the smallest. Under draw 3 the difference is weaker (p = 0.035).""")
r("r_fig6de-no-animal-difference","""**Result: partially reproduced.** In V2 the excitation index does not differ between the three animals (medians 0.39, 0.20 and 0.32; p = 0.30), nor under any other draw. V1 cannot be tested.""")
r("r_fig6f-suppression-in-crf","""**Result: not reproduced.** Suppressive weight lies mostly in the central square in 18 of 74 V2 neurons (scale level 2, all lags), and in a minority under every other draw, scale reading and lag reading. The surround has eight squares against one: per square, the center is stronger in 44 of 74.""")
r("r_fig8b-no-fit-quality-bias","""**Result: reproduced.** In V2, E shares 8% of its variance with the prediction correlation, and at most 13% under the other draws, well below half, the reading adopted for "no strong relationship". There is a weak relationship: r = -0.28 with p = 0.049, so neurons that are predicted better have somewhat more suppression, and the stricter reading of the claims file fails.""")
r("r_open","""The two top clusters, the subclusters, pooling over scales and the absence of an animal difference hold under nearly every reading. The comparisons that depend on which neurons fall in which cluster change from fit to fit, as does the dip test. Stopping at the first fall of the prediction (`bwt_fall`) leaves STRFs of a few weights that predict poorly.""")
O={"prediction-no-cluster-difference":"N","fig4-a2-broad-orientation":"N","fig7-excitation-similar":"P","fig6bc-bimodal":"P","cluster-a-single-channel":"P","fig5b-v2-example":"R"}
import re
for k,v in O.items():
    s,n=re.subn(r'\("%s", [RPN]\)'%k, f'("{k}", {v})', s); assert n==1,k
i=s.index('SENS = {'); j=s.index('BLOCKED = [')
s=s[:i]+'''SENS = {"prediction-no-cluster-difference", "fig4-a2-broad-orientation", "fig7-suppression-by-subcluster", "fig7-excitation-similar",
        "fig6bc-bimodal", "fig6c-cluster-b-more-suppressed", "cluster-a-single-channel", "fig5b-v2-example"}
'''+s[j:]
s=s.replace("The reserved tenths alone change ten outcomes.","The reserved tenths alone change eight outcomes. In runs made while preparing, not shown here, a small change in how the channels are standardized moved these outcomes as much as a new draw does.")
s=s.replace("shows a new image in every frame. Ten","shows a new image in every frame (one repeat in all). Ten")
open('text.py','w').write(s)
c=open('cells.py').read()
a='print("Under the five draws, (a), (b), size of A:", [(int(o["dominated"]'
assert a in c
c=c.replace(a,'print("A1 neurons with any suppressive weight:", int((main["E"][main["label"] == "A1"] < 1).sum()), "of", main["sizes"]["A1"])\n'+a)
open('cells.py','w').write(c)
PYEOF
python3 upd.py; sed -i 's/and ten of the outcomes change/and eight of the outcomes change/' ~/work/encore-registry/encore-registry/entries/willmore-2010/README.md
python3 - <<'E'
import sys,os,re
sys.path.insert(0,'.'); import text as t
p=os.path.expanduser('~/work/encore-registry/encore-registry/entries/willmore-2010/README.md'); s=open(p).read()
for c,o in t.OUT: s=re.sub(rf'\| {c} \| .*? \|',f'| {c} | {o.capitalize()} |',s)
open(p,'w').write(s); print(s[600:3200])
alltext=' '.join(t.T.values())+s
print([w for w in ('—','–','rather',) if w in alltext])
E
date -u
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/nb/record.py <<'PYEOF'
import yaml, sys
NB = "reproduce_willmore_2010.ipynb"
V2 = "Tested on the 96 V2 neurons alone. The 46 V1 neurons of the paper are not in the data set."
CL = "The clusters are of 96 V2 neurons, not of 142 neurons of both areas, so their make-up can differ from the paper's."
NAME = "Assumed, cluster A is the one with the higher median E, following Figure 6c, as the paper's A is the cluster with most V1 neurons and there are none here."
PIPE = ("Assumed, the first reading of each open detail of the pipeline (P1 to P6 of the claims file). These are the central 3 x 3 CRF diameters, ten lags, two contiguous "
        "reserved tenths, the stop at the best correlation on the first, one fit per neuron, and all lags summed. The notebook shows the others.")
DRAW = ("The paper does not say which tenths are reserved. They are drawn with the seed of strf-prediction-accuracy, as all claims share the fits. The last two tenths were used "
        "first, and this was changed to the seeded draw after results had been seen; the last tenths are shown as a variant.")
CLASS = ("Assumed, the 25 classes take the strongest excitatory wavelet as primary (Figure 3 legend), one rectified channel, with the coarsest wavelets in the CRF. All eight "
         "combinations of the readings are shown.")
VAL = ("Scored on the 50 of 73 neurons whose validation images were all shown at least 10 times (Methods, Cross-validation of STRFs); 23 of the 96 have no 60 Hz validation run.")
EV = ("Explainable variance is the covariance between repeats over the variance of the mean response. The paper cites David and Gallant (2005) for the formula, which could not be obtained; "
      "a second form (Spearman-Brown) gives the same to within 0.01.")
ONE = "The alternative models were fitted under the adopted draw only, as five draws of every model would not fit the time limit, so the effect of the draw is not known."
out = []
def o(claim, outcome, notes, dev, assumed=True, sens=False, measured=None):
    d = dict(claim=claim, outcome=outcome, notebook=NB, output=f"claim:{claim}")
    if measured is not None: d["measured"] = measured
    if assumed: d["assumed"] = True
    if sens: d["seed_sensitive"] = True
    d["notes"], d["deviations"] = notes, dev
    out.append(d)
R, P, N = "reproduced", "partially_reproduced", "not_reproduced"
o("strf-prediction-accuracy", P, "V2 only, so at most one area can match. The median correlation in V2 is 0.324 against 0.30 (0.27 to 0.33), under the readings (b) median and (b) correlation. "
  "Under the five draws it is 0.324, 0.319, 0.324, 0.319 and 0.324. The mean correlation is 0.338 (0.335 to 0.338 over the draws), just outside. Squared correlation over the explainable fraction, which is how Table 1 is headed, "
  "gives a mean of 0.164 and a median of 0.122, far below 0.30, so the match rests on reading the paper's proportion as a correlation, as its text does for the logistic model. Over all 73 neurons with a validation run the median "
  "correlation is 0.325.", [V2, VAL, EV, PIPE, DRAW, "The quantity and the summary are ambiguous in the paper. All readings are shown and only one of them matches."])
o("prediction-correlation", R, "The median over 50 V2 neurons is 0.324, and between 0.319 and 0.324 over the five draws. The mean is 0.338, just outside the tolerance. On the second reserved tenth the median is 0.168 (96 neurons). "
  "A correlation of 0.3 over the 590 scored frames has p = 9.8e-14, so the part of the statement on p < 1e-7 holds; 36 of 50 neurons reach it on their own.",
  [V2, VAL, PIPE, DRAW, "Typical is read as the median on the validation set, reading (a); the first ten validation frames are not scored, as they lack some lags."], measured=0.324)
o("prediction-no-cluster-difference", N, "Kruskal-Wallis of explained variance by cluster gives p = 0.005 (medians 0.04 in A and 0.15 in B), with 6 scored neurons in A and 44 in B. Under the four other draws p is 0.808, 0.341, 0.585 and 0.193, "
  "with 10 to 26 scored neurons in A. Over all 73 neurons with a validation run p = 0.001. The four subclusters give p = 0.017. The outcome depends on which few neurons fall in A.", [V2, CL, NAME, VAL, EV, PIPE, CLASS, DRAW], sens=True)
o("table1-bwt-predicts-best", P, "The criterion holds in V2, the one area that can be tested. The largest ratio of an alternative to the rectified BWT is 1.025 for the mean correlation, 1.018 for its median, 1.048 for the mean explained variance and 1.069 for its median. "
  "Over all 73 neurons with a validation run one reading of the threshold model reaches 1.13 in the median explained variance and no other summary passes 1.05. Of nine V2 values of Table 1, three are within 10% taking the median correlation, "
  "one taking either mean and none taking the median explained variance.", [V2, VAL, EV, PIPE, DRAW, ONE, "Assumed, the center-surround filters are the difference-of-Gaussians of the Methods (two pixel center, eight pixel surround) scaled to the three wavelet scales, "
  "as the paper gives no sizes for them.", "The threshold, half-squaring and logistic models have several readings; all are fitted, and none changes the outcome."])
o("table1-linear-model", P, "In V2 the linear model explains less than the rectified BWT and every other model under all four summaries (mean explained variance 0.063 against 0.164, paper 0.09 against 0.30; mean correlation 0.187 against 0.338), and 48 of 50 neurons are better predicted by the "
  "rectified BWT. The next lowest are the logistic models without rectification (0.068 and 0.072). The median E in V2 is -0.07 (paper 0.01, tolerance 0.064). The V1 half and the test of E between areas cannot be done.",
  [V2, VAL, EV, PIPE, DRAW, ONE, "The criterion asks for the prediction part in both areas; the outcome is partial because it holds in the one that can be tested."])
o("fig4-two-clusters", R, "The top separation is 3.84 against a 95th percentile of 3.09 over 1000 reshuffles of each dimension over neurons, and none of the reshuffles is as large. The same holds under all five draws and all eight readings of the classes. The 25 values permuted within neurons give "
  "0 of 1000 for the adopted draw and p = 0.023 at most over the draws. Sizes are 13 in A and 83 in B. The test shows that the classes are not independent over neurons; it does not by itself show two separate groups.",
  [V2, CL, PIPE, CLASS, DRAW, "Assumed, the reshuffle permutes each of the 25 dimensions over neurons, reading (a); the vectors are scaled to length 1 again afterwards."])
o("fig4-subclusters", R, "Within the cluster being divided and with each dimension reshuffled, p = 0.001 for A and 0 of 1000 for B. Over the five draws p is at most 0.03 for A and 0.007 for B, and over the eight readings of the classes at most 0.029 and 0.001. The readings disagree. "
  "Against the same level of the reshuffled complete sample p is 0.294 for A and 0 of 1000 for B, and values permuted within neurons give 0.998 for A and 0.001 for B.", [V2, CL, NAME, PIPE, CLASS, DRAW,
  "Assumed, the vectors of the cluster being divided are reshuffled, reading (a), each dimension over neurons. This is the closest to the same procedure applied to the cluster. The question of which vectors were reshuffled is for the authors."])
o("fig7-suppression-by-subcluster", R, "Mean summed suppression, raw weights, is 0.000 in A1, 0.020 in A2, 0.419 in B1 and 0.427 in B2; with vectors of length 1 it is 0.000, 0.199, 0.944 and 1.117. B1 and B2 differ from A (p of 3e-06 or less) and hardly from each other. "
  "Over the five draws the criterion gives reproduced, reproduced, partial, partial, reproduced. At the peak latency alone B1 (0.090) exceeds B2 (0.066), which would be partial. As A is named by its higher E, that B exceeds A follows in part from the naming.",
  [V2, CL, NAME, PIPE, CLASS, DRAW, "Assumed, raw weights summed over all lags; both normalizations are shown and agree."], sens=True)
o("fig7-excitation-similar", P, "Mean excitation at 0, 45 and 90 degrees is 0.009, 0.002, 0.001 in A1; 0.084, 0.037, 0.013 in A2; 0.453, 0.210, 0.091 in B1; 0.211, 0.260, 0.119 in B2, so three of four subclusters peak at 0 degrees. The share at 0 degrees is 0.86, 0.69, 0.65 and 0.33 (SEM 0.09, 0.07, 0.03, 0.02). "
  "Over the five draws the criterion gives partial, not, not, partial, not. With 45 degrees as the mean of its two orientations, all four peak at 0 under every draw. Which of these Figure 7 shows is a question for the authors.",
  [V2, CL, NAME, PIPE, CLASS, DRAW, "Assumed, the 45 degree sum takes both oblique orientations relative to the primary (45 and 135 degrees), as the class off/45 of the cluster analysis does."], sens=True)
o("fig4-a2-broad-orientation", N, "The median share of excitation at 0 degrees is 1.00 in A1 (7 neurons) and 0.68 in A2 (6 neurons), p = 0.33; the second index gives 1.00 and 0.59, p = 0.18. Over the draws, p of the two indices is 0.0013 and 0.0013, 0.027 and 0.054, 0.24 and 0.061, 0.022 and 0.11, "
  "so both differ in draw 1 only. Across the eight readings of the classes the first index has p from 0.00035 to 0.57.", [V2, CL, NAME, PIPE, CLASS, DRAW, "Assumed, both indices of tuning strength must differ by the Kruskal-Wallis test, as the paper names no index and no test."], sens=True)
o("fig6bc-bimodal", P, "In V2 the dip is 0.0625, p = 0.003 (paper 0.002). The combined sample cannot be tested. Over the five draws p is 0.003, 0 of 1000, 0.054, 0.005 and 0 of 1000. In the adopted draw 12 neurons have E of exactly 1, no suppressive weight at all; without them p = 0.907, and at least 0.209 in every draw. "
  "What the test finds here is a pile-up at the limit of E, not two separate groups.", [V2, PIPE, DRAW, "The null of the test is the uniform distribution, the standard choice, with 1000 samples."], sens=True)
o("fig6c-cluster-b-more-suppressed", R, "Median E is 1.00 in A (13 neurons) and 0.31 in B (83); Welch t = 9.45, df = 21, p = 4.5e-09. Over the draws p is 4.5e-09, 1.6e-05, 4.3e-05, 0.035 and 1.2e-06, the fourth being partial. Over the eight readings of the classes p is at most 1.5e-07. "
  "The direction is given by the naming of A; the smallest p of 1000 random divisions is 5.9e-05.", [V2, CL, NAME, PIPE, CLASS, DRAW], sens=True)
o("fig6de-no-animal-difference", P, "In V2 the medians are 0.39, 0.20 and 0.32 in the three animals (65, 16 and 15 neurons), Kruskal-Wallis p = 0.299, and p is 0.188 or more under every draw. V1 cannot be tested.", [V2, PIPE, DRAW, "Assumed, the Kruskal-Wallis test, as the claims file has it; the paper names none."])
o("fig6f-suppression-in-crf", N, "C is above 0 in 18 of 74 V2 neurons with suppressive weights at scale level 2 (median C -0.53), and in 15 to 22 of 70 to 78 under the other draws. Readings (b) and (c) of the scales give 7 of 80 and 11 of 83. At the peak latency alone they are 21 of 47, 12 of 73 and 19 of 78. "
  "No reading of the criterion reaches half. Comparing the central square with the mean of the eight around it, the center is stronger in 44 of 74, so a figure drawn per position would look like the paper's; this measure is not the paper's formula.", [V2, PIPE, DRAW])
o("cluster-a-single-channel", P, "The two readings of dominated disagree. The strongest channel holds more than half of the excitatory weight in 6 of 13 neurons of A, and more than twice the next in 8 of 13. The second part fails. A1 has a median E of 1.00 and a mean suppression of 0.000 at every orientation, "
  "so there is none to be strongest at 90 degrees. Under the draws the counts are 6 and 8 of 13, 6 and 12 of 23, 5 and 14 of 39, 4 and 13 of 38, 3 and 13 of 47, so the first part holds in the first two only.",
  [V2, CL, NAME, PIPE, CLASS, DRAW, "Assumed, the first part holds when either reading of dominated gives more than half of the neurons."], sens=True)
o("fig5b-v2-example", R, "Judged as existence, since the text does not name the cell. One neuron of the 49 in B2, z0109, meets every part of the rule. Draws 1 and 3 find one neuron each (e0022, e0080) and draws 2 and 4 find none. z0109 has 4768 training images, and its validation set is hardly repeated. "
  "Suppression at two or more orientations is common (36 of 49); a strongest wavelet that is vertical, of middle scale and central is not (1 of 49).", [V2, CL, NAME, PIPE, CLASS, DRAW], sens=True)
o("cluster-b-few-excitatory-many-suppressive", N, "The two readings disagree. Counting channels with any weight, suppressive ones outnumber excitatory ones in 26 of 83 neurons (medians of 51 excitatory and 40 suppressive channels). Counting the smallest number that holds half of the weight, they do in 52 of 83, which would be reproduced. "
  "Over the draws reading (a) gives 26 of 83, 19 of 72, 15 of 56, 16 of 57 and 11 of 49, always below half. Whether small and large numbers of channels were counted or judged by eye is a question for the authors.",
  [V2, CL, NAME, PIPE, CLASS, DRAW, "Assumed, every channel with a weight of that sign is counted, reading (a), as the paper speaks of a number of channels and gives no threshold."])
o("suppression-diverse", N, "Both readings fail. One of the six classes, 45 degrees outside the CRF, is the strongest in 61 of 80 neurons (0.76; 0.70 to 0.83 over the draws). The mean distance between suppressive vectors is 0.597 against 0.673 between excitatory ones, and smaller under every draw. "
  "The class 45 degrees outside the CRF covers 44% of the wavelets, so reading (a) is hard to meet whatever the tuning. The paper gives no measure.", [V2, CL, NAME, PIPE, CLASS, DRAW, "The measures of diversity are the assumptions of the claims file."])
o("fig8b-no-fit-quality-bias", R, "Over 50 V2 neurons E and the validation correlation have r = -0.28, r2 = 0.08, p = 0.049. Over the draws r2 is 0.08, 0.13, 0.11, 0.06 and 0.03, and p is 0.049, 0.01, 0.021, 0.1 and 0.21. With all 73 neurons r = -0.38 (p = 0.00099), and on the second reserved tenth r = -0.30 (p = 0.0031, 96 neurons). "
  "The relationship is weak and real, better predicted neurons having lower E, so reading (a), no significant correlation, fails while reading (b), no strong one, holds.",
  [V2, VAL, PIPE, DRAW, "Assumed, no strong relationship means r2 below 0.5, reading (b), as these are the words of the statement and of the Figure 8 legend."])
o("fig10-frequency-pooling", R, "By the rule of the criterion 65 of 83 neurons of B pool over two or more scales at one orientation, 16 over all three, and 20 for horizontal. Under the other draws 41 of 72, 31 of 56, 35 of 57 and 31 of 49 pool over two or more, and 12, 6, 5 and 5 over three. "
  "The rule asks for no minimum weight and is easy to meet, so the counts say little about how common pooling is.", [V2, CL, NAME, PIPE, CLASS, DRAW, "The rule of the criterion is an assumption of the claims file."])
def b(claim, extra=""):
    out.append(dict(claim=claim, outcome="blocked", blocked_by="data_missing", notes=("The claim needs the V1 neurons, which are not in the data set. The lab's V1 data set, CRCNS pvc-4, was checked. Its natural image "
      "recordings are 23 V1 cells at 72 Hz without a repeated 600 image validation set, not the paper's sample. " + extra).strip()))
b("prediction-no-area-difference", "In V2 the median explained variance is 0.122.")
b("jackknife-excitation-index", "In V2, with 93 neurons, the jackknife mean and SEM of E are 0.41 and 0.060 for the mean over neurons and 0.35 and 0.071 for the median over neurons (paper 0.25 and 0.064).")
b("fig4-area-distribution", "Without V1 the clusters cannot be named by the area they hold.")
b("fig6ab-excitation-index", "The median E in V2 is 0.35 (0.29 to 0.39 over the draws), against the paper's 0.28 with a tolerance of 0.064.")
b("fig6a-v1-unimodal"); b("fig5a-v1-example")
b("table1-spatial-structure", "The median E in V2 is 0.34 with center-surround filters added, 0.31 for difference-of-Gaussians and 0.24 for pixels (paper 0.32, 0.18 and 0.07).")
b("table1-output-nonlinearity", "The median E in V2 is 0.30 to 0.35 with a positive threshold and 0.48 to 0.54 with half-squaring, over the readings (paper 0.30 and 0.47).")
b("table1-logistic-threshold", "The median E in V2 is 0.37 to 0.47 with rectified wavelets and -0.07 to -0.06 without (paper 0.15).")
b("table1-contrast-normalization", "The median E in V2 is 0.35 with the contrast filter and 0.32 with normalized contrast (paper 0.28 and 0.38).")
b("fig8a-no-strength-bias")
b("fig9-suppression-increases-selectivity"); b("fig9b-suppressive-channel-twice", "The text also does not say which two cells were used.")
F = []
def f(kind, statement, severity=None, output=None, about=None):
    d = dict(kind=kind)
    if about: d["about"] = about
    d["statement"] = statement
    if severity: d["severity"] = severity
    if output: d.update(notebook=NB, output=output)
    F.append(d)
f("data_missing", "The paper's 46 V1 neurons are not in the data set; all 326 natural image runs are from V2. The description points to CRCNS pvc-4 for V1 cells, but its natural image runs are of 23 V1 cells at 72 Hz with 3465 to 10741 frames and no repeated 600 image set, so they are not the "
  "paper's V1 sample. Thirteen of the paper's claims compare V1 with V2 or need V1 neurons and cannot be tested.", "major", "finding-no-v1")
f("selection_undocumented", "Nothing marks which of the 129 cells with natural image runs are the paper's 96 V2 neurons. Movies with a new image in every 16.7 ms frame and patches of 2 to 4 CRF diameters, both from the Methods, leave exactly 96 neurons from three animals. Nine cells have movies at 60 Hz that hold each image for "
  "several frames (indexfast), which the stated image rate does not show.", "minor", "finding-sample-not-marked", "data")
f("data_missing", "Of the 96 neurons, 23 have no 60 Hz validation run and 23 more have some validation images shown fewer than 10 times; e0083 has responses to 77 of the 600 images. The paper says the 600 images were shown at least 10 times to each neuron, so its prediction scores can be computed for 50 V2 neurons at most.", "major", "finding-validation-missing")
f("other", "The files hold responses to fewer than 8000 training images for 73 of the 96 neurons, down to 1693 for e0101, where the paper gives 8000 as the minimum. The movies have at least 8000 images, so the paper may count images shown before trials were excluded.", "minor", "finding-training-short", "data")
f("format_error", "The 30 Hz movie natrev-apr-256.index30.1.pixel.imsm of r0336 (V2Data17) stops at 2147483647 bytes, the 2 GB limit, 32 frames and part of one short of the 32800 its header states. In the same listing the run of e0119 has a CRF ratio (stimfilecrf) of 0. Neither run is used here.", "minor", "finding-truncated-movie")
f("other", "For 10 of the 73 neurons with a validation run, one of the 600 validation images also occurs in the training movie. The paper says that none does. It is one frame in 600 and does not matter to the scores.", "minor", "sanity", "data")
f("methods_unavailable", "Questions for the authors on the fits. Which two 10% subsets were reserved, contiguous or at random? Did fitting stop at the best prediction of the first subset or at its first fall, and was prediction the correlation or the mean-square error? Is the STRF of each figure one fit or the mean of the ten jackknives? "
  "Were ten lags used (0 to 150 ms) or eleven (the text ends at 167.8 ms)? How were images resampled to the 729 coefficients? The choice of reserved tenths alone changes eight outcomes here.")
f("methods_unavailable", "Questions for the authors on prediction. Are the 40% and 30% of explainable variance squared correlations over the explainable fraction, or correlations, and are they means or medians over neurons? Here the median correlation in V2 is 0.324 and the mean proportion of explainable variance is 0.164.")
f("methods_unavailable", "Questions for the authors on the clusters. Was each of the 25 classes reshuffled over neurons, or the values within neurons? For the subclusters, were the vectors of the cluster or of the complete sample reshuffled? Is the primary wavelet one rectified channel or its four phases, "
  "and are the coarsest wavelets in the CRF? Cluster A divides significantly (p = 0.001) or not (p = 0.294 and 0.998) depending on the answer.")
f("methods_unavailable", "Questions for the authors on the measures. Does the 45 degree bar of Figure 7 sum or average the two oblique orientations? Which scales and lags enter C in Figure 6f, and is the surround summed or averaged over its eight squares? How were the numbers of channels in clusters A and B, and the diversity of suppression, judged? "
  "What are the sizes of the center-surround filters, and how was the logistic model boosted? Which cells are shown in Figures 5, 9 and 10?")
f("paper_inconsistency", "The paper disagrees with itself in small ways. The chi-square of Figure 4 has n = 139 for a sample of 142 neurons. The text gives p < 0.01 for models of which Table 1 prints one at p = 0.014. The Table 1 legend says seven other models and the rows give nine. The text writes r = 0.39 for what Table 1 calls a proportion of "
  "explainable variance. Ten lags from 0 in steps of 16.7 ms end at 150 ms, not at 167.8 ms.")
rec = dict(schema_version=3, id="willmore-2010-01", datasets=[dict(archive="crcns", id="v2-1", version="unversioned", relation="primary")], paper="doi:10.1523/jneurosci.4099-09.2010",
  date="2026-12-25", entry="willmore-2010", provenance=dict(kind="agent", accountable=dict(name="CatalystNeuro"), agent=dict(harness="Claude Code", model="claude-opus-5-6", protocol="pilot-20"),
  runner=dict(platform="GitHub Actions", url="https://github.com/encorescience/encore-registry/actions/runs/51802481003")),
  inputs=[dict(what="The nine 3 x 3 mother wavelets of the Berkeley wavelet transform, which the paper cites as Willmore et al. (2008), copied from makebw.m of the first author's code.",
               source="https://www.mathworks.com/matlabcentral/fileexchange/19860-berkeley-wavelet-transform version 1.1.0"),
          dict(what="Metadata of the natural image runs of CRCNS pvc-4 (area, rate, number of frames), read only to show that it does not hold the paper's V1 neurons.", source="CRCNS pvc-4, crcns-pvc4-data.zip, unversioned")],
  outcomes=out, findings=F)
class D(yaml.SafeDumper):
    def increase_indent(self, flow=False, indentless=False): return super().increase_indent(flow, True)
rec["date"] = __import__("datetime").date(2026, 12, 25)
t = yaml.dump(rec, Dumper=D, sort_keys=False, width=100, allow_unicode=True)
open("attempts/willmore-2010-01.yaml", "w").write(t)
print(len(out), len(F), "—" in t, "rather" in t)
PYEOF
cd ~/work/encore-registry/encore-registry && ls attempts | grep -c willmore; grep -n "center.surround\|CS3\|def _dog\|surround" entries/willmore-2010/strf.py | head -20; python $TMPDIR/w/nb/record.py; $TMPDIR/w/v/bin/python -P - <<'E'
import yaml;c={x['id'] for x in yaml.safe_load(open('claims/willmore-2010.yaml'))['claims']};a=yaml.safe_load(open('attempts/willmore-2010-01.yaml'));print(c^{o['claim'] for o in a['outcomes']}, a['date'])
E
python tools/entry.py check entries/willmore-2010; sed -n 1,75p attempts/willmore-2010-01.yaml; date -u
```

```
0
223:def center_surround(scales=(1,)):
226:    Methods: "a two pixel excitatory center, and eight pixel inhibitory surround, balanced to give a
228:    BWT + center-surround model ("729 center-surround filters at three spatial scales", no sizes given)
243:DOG = center_surround()
244:CS3 = center_surround((1, 3, 9))
264:        return np.concatenate([r, rectify(P @ CS3.T)], 1)
33 11 False False
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
ModuleNotFoundError: No module named 'yaml'
error: attempts/willmore-2010-01.yaml: not valid YAML: while scanning a simple key
  in "<unicode string>", line 26, column 1
could not find expected ':'
  in "<unicode string>", line 27, column 1
1 error(s)
schema_version: 3
id: willmore-2010-01
datasets:
-
[... 72 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/nb && python3 - <<'E'
s=open('record.py').read()
i=s.index("class D("); j=s.index('rec["date"]')
s=s[:i]+s[j:]
s=s.replace("Dumper=D","Dumper=yaml.SafeDumper").replace("and no other summary passes 1.05","and the other summaries reach 1.05 at most")
open('record.py','w').write(s)
E
export ENT=~/work/encore-registry/encore-registry/entries/willmore-2010
../v/bin/python -P build.py $ENT/reproduce_willmore_2010.ipynb
cd ~/work/encore-registry/encore-registry && python $TMPDIR/w/nb/record.py && python tools/entry.py check entries/willmore-2010; python - <<'E'
import yaml
c=[x['id'] for x in yaml.safe_load(open('claims/willmore-2010.yaml'))['claims']];a=yaml.safe_load(open('attempts/willmore-2010-01.yaml'))
print(set(c)^{o['claim'] for o in a['outcomes']}, len(c)); 
import collections; print(collections.Counter(o['outcome'] for o in a['outcomes']))
E
grep -c "conf\b" /dev/null; git status --short; date -u
```

```
72 cells 0 todo
33 11 False False
0 error(s)
set() 33
Counter({'blocked': 13, 'reproduced': 8, 'partially_reproduced': 7, 'not_reproduced': 5})
0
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
?? attempts/willmore-2010-01.yaml
?? entries/willmore-2010/
?? scripts
Fri Dec 25 17:48:12 UTC 2026
```

**Agent**

The record validates, with one outcome for each of the 33 claims. The final full run comes next, about 43 minutes, because the notebook's conclusions changed and the executed copy has to match them.

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; cp executed/willmore-2010/reproduce_willmore_2010.ipynb $TMPDIR/w/nb/first.ipynb; find entries/willmore-2010 -name __pycache__ -prune -exec rm -rf {} +; python tools/entry.py all entries/willmore-2010 2>&1 | tail -20; date -u; python - <<'E'
import json,os
def outs(p):
    nb=json.load(open(p)); return [(( c['metadata'].get('tags') or [''])[0], [''.join(o.get('text',[])) for o in c['outputs']]) for c in nb['cells'] if c['cell_type']=='code'], nb
a,_=outs(os.environ['TMPDIR']+'/w/nb/first.ipynb'); b,nb=outs('executed/willmore-2010/reproduce_willmore_2010.ipynb')
for x,y in zip(a,b):
    if x!=y:
        u,v=''.join(x[1]).splitlines(),''.join(y[1]).splitlines()
        print(x[0],[(l) for l in set(v)-set(u)][:4])
print(sum(o.get('output_type')=='error' for c in nb['cells'] if c['cell_type']=='code' for o in c['outputs']),'errors', any(o.get('name')=='stderr' for c in nb['cells'] if c['cell_type']=='code' for o in c['outputs']))
E
```

```
Installed kernelspec registry-willmore-2010 in executed/willmore-2010/.venv/share/jupyter/kernels/registry-willmore-2010
0 error(s)
pass  reproduce_willmore_2010.ipynb  (2610 s)
Fri Dec 25 18:32:04 UTC 2026
load-responses ['[2.3 min] 326 natural image runs listed, 228 of them at 60 Hz read']
load-movies ['[4.9 min] 56 movies read, 455800 images']
fits ['[41.9 min] 96 neurons fitted']
claim:cluster-a-single-channel ['A1 neurons with any suppressive weight: 1 of 7']
 ['[43.4 min] readings done']
 ['[43.4 min] done']
0 errors False
```

**Agent**

The second run gives identical numbers; only the timings and one added line differ. I'll glance at the figures and do the handover.

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; python - <<'E'
import json,os,base64
nb=json.load(open('executed/willmore-2010/reproduce_willmore_2010.ipynb')); k=0
for c in nb['cells']:
    for o in c.get('outputs',[]):
        d=o.get('data',{}).get('image/png')
        if d: open(f"{os.environ['TMPDIR']}/w/nb/f{k}.png",'wb').write(base64.b64decode(d)); k+=1
print(k)
E
$TMPDIR/w/v/bin/python -P - <<'E'
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, os
d=os.environ['TMPDIR']+'/w/nb/'; f,a=plt.subplots(3,1,figsize=(10,10))
for i,x in enumerate(a): x.imshow(plt.imread(f'{d}f{i}.png')); x.axis('off')
plt.savefig(d+'all.png',dpi=90)
E
find entries/willmore-2010 -name __pycache__ -prune -exec rm -rf {} +
python tools/entry.py handover entries/willmore-2010; python tools/entry.py check entries/willmore-2010; ls -R executed/willmore-2010/handover entries/willmore-2010; git check-ignore executed/willmore-2010; echo $TMPDIR
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/nb/all.png"
}
```

```
3
wrote executed/willmore-2010/handover
0 error(s)
entries/willmore-2010:
README.md
entry.yaml
measures.py
reproduce_willmore_2010.ipynb
requirements.in
requirements.lock.txt
strf.py
v2data.py

executed/willmore-2010/handover:
measures.py
reproduce_willmore_2010.ipynb
strf.py
v2data.py
willmore-2010.yaml
executed/willmore-2010
[... 1 more lines not kept]
```

Result: no output.

**Agent**

The figures show something the record should state: cluster A is mostly neurons for which the fit found very little. I'll add that to the record, which isn't part of the notebook run.

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; python - <<'E'
import os
p=os.environ['TMPDIR']+'/w/nb/record.py'; s=open(p).read()
a='it does not by itself show two separate groups.'
assert s.count(a)==1
s=s.replace(a,a+' The neurons of A have small STRFs (summed excitation of 0.012 in A1 and 0.134 in A2, from the means under claim:fig7-excitation-similar, against 0.754 in B1 and 0.590 in B2), so A is largely the neurons in which the fit found little, and may not be the cluster A of the paper.')
open(p,'w').write(s)
E
python $TMPDIR/w/nb/record.py; python tools/entry.py check entries/willmore-2010; python tools/entry.py run entries/willmore-2010 | cut -c1-160; git status --short attempts entries questions claims docs; date -u
```

```
33 11 False False
0 error(s)
pass  reproduce_willmore_2010.ipynb  (2610 s, reused)
reused the executed copies of 2026-12-25 18:32 UTC: nothing the run reads has changed since (hash e5d015f67eb1). Nothing was executed and no environment was bui
?? attempts/willmore-2010-01.yaml
?? entries/willmore-2010/
Fri Dec 25 18:33:15 UTC 2026
```

**Agent**

The attempt on Willmore, Prenger & Gallant (2010) is recorded and handed over. Of 33 claims, 8 are reproduced, 7 partially reproduced, 5 not reproduced and 13 blocked. All 13 are blocked because the data set has no V1 neurons. The entry passes its checks and ran cleanly, and I committed nothing.

## 1. Outcomes

All tests use the 96 V2 neurons alone. "Varies" means the outcome changes with which tenths of the data are held back from fitting, over five random draws.

| Claim | Outcome | Main number |
|---|---|---|
| strf-prediction-accuracy | partial | V2 median r 0.324 (paper 0.30); as squared correlation only 0.12 to 0.16 |
| prediction-correlation | reproduced | median r 0.324 |
| prediction-no-cluster-difference | not reproduced, varies | p = 0.005, with 6 scored neurons in cluster A |
| table1-bwt-predicts-best | partial | holds in V2; best alternative 1.07 times the main model |
| table1-linear-model | partial | worst model in V2 |
| fig4-two-clusters | reproduced | 0 of 1000 reshuffles as large |
| fig4-subclusters | reproduced | A p = 0.001, B 0 of 1000; A fails under other reshuffles |
| fig4-a2-broad-orientation | not reproduced, varies | p = 0.33, 7 against 6 neurons |
| fig7-suppression-by-subcluster | reproduced, varies | 0.000, 0.020, 0.419, 0.427 (A1, A2, B1, B2) |
| fig7-excitation-similar | partial, varies | 3 of 4 subclusters peak at 0 degrees |
| fig6bc-bimodal | partial, varies | V2 p = 0.003; combined sample untestable |
| fig6c-cluster-b-more-suppressed | reproduced, varies | median E 1.00 in A, 0.31 in B |
| fig6de-no-animal-difference | partial | V2 p = 0.30 |
| fig6f-suppression-in-crf | not reproduced | 18 of 74 neurons |
| cluster-a-single-channel | partial, varies | 8 of 13 neurons under one reading, 6 of 13 under the other |
| fig5b-v2-example | reproduced, varies | one neuron (z0109) |
| cluster-b-few-excitatory-many-suppressive | not reproduced | 26 of 83; the other reading gives 52 of 83 |
| suppression-diverse | not reproduced | one class strongest in 61 of 80 |
| fig8b-no-fit-quality-bias | reproduced | r2 = 0.08, though p = 0.049 |
| fig10-frequency-pooling | reproduced | 65 of 83 neurons, by a lenient rule |

**Blocked, `data_missing`:**
- prediction-no-area-difference
- jackknife-excitation-index
- fig4-area-distribution
- fig5a-v1-example
- fig6a-v1-unimodal
- fig6ab-excitation-index
- table1-spatial-structure
- table1-output-nonlinearity
- table1-logistic-threshold
- table1-contrast-normalization
- fig8a-no-strength-bias
- fig9-suppression-increases-selectivity
- fig9b-suppressive-channel-twice

## 2. What was found

**Data set**
- **V1 missing:** all 326 natural image runs are from V2. The lab's V1 set, pvc-4, holds different recordings (23 cells at 72 Hz).
- **Sample not marked:** two rules from the Methods give exactly 96 neurons from three animals, the paper's count.
- **Validation data short:** 23 of the 96 neurons have no 60 Hz validation run, and 23 more have images shown fewer than 10 times.
- **Training data short:** 73 neurons have responses to fewer than 8000 images, the paper's minimum.
- **Minor:** one unused movie is cut off at 2 GB, one run has a receptive field ratio of 0, and one validation image also appears in training for 10 neurons.

**Cautions and assumptions**
- **Cluster A:** without V1 it is named by its higher excitation index, so the direction in Figure 6c is built in. Here it is mostly neurons for which the fit found little, and may not be the paper's cluster A.
- **Reserved tenths:** I first held back the last two tenths, then switched to a seeded random draw after seeing results, because the protocol asks for one. The old choice is shown as a variant, and the change is disclosed in the notebook and record.
- **Bimodality:** the effect comes from 12 neurons with no suppressive weight. Without them p = 0.907.

**Questions for the paper's authors**
- Which data were reserved, how did fitting stop, and is each STRF one fit or a jackknife mean?
- Is "explainable variance" a squared correlation or a correlation, and a mean or a median?
- What was reshuffled in the cluster tests?
- Does the 45 degree bar in Figure 7 sum or average two orientations?
- Which scales and lags enter Figure 6f, and which cells are shown in Figures 5, 9 and 10?

**Questions for a reader:** none.

## 3. Protocol points

1. **One area missing:** the protocol does not say how to judge a criterion that covers two areas when one is absent. I used partial when the V2 half held, and blocked claims that compare the areas.
2. **Shared fits:** seeds are set per claim, but all claims use the same fits. The draw uses the seed of `strf-prediction-accuracy`.
3. **Five seeds against the time limit:** refitting every alternative model five times would not fit in 60 minutes, so the two Table 1 claims rest on one draw, as the record says.
4. **Unversioned archive:** CRCNS has no versions. I recorded `unversioned`, and the notebook prints the archive's MD5 checksums.
5. **`measured` with half the expected values:** there is no way to mark a missing value, so I left the field out and put the numbers in the notes.
6. **Conflicting readings:** "adopt the best supported reading" is hard to apply neutrally once results are known. Each such outcome is marked `assumed`, with all readings shown.

## 4. Runtime and failures

- The notebook takes about 44 minutes, mostly fitting. I ran it in full twice, since the conclusions had to be rewritten after the first run. The numbers were identical.
- Several borderline outcomes differed between my development fits and the final code. The recorded ones come from the final code.
- The paper's source for the explainable variance formula (David and Gallant 2005) could not be obtained, so I used two standard forms, which agree to within 0.01.

The record is `attempts/willmore-2010-01.yaml`, the entry is `entries/willmore-2010/`, and the verifier's package is in `executed/willmore-2010/handover/`.

## End of run

83 turns, 211 minutes, $9.89 at API prices, result: success.
