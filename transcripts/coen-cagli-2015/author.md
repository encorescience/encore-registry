# coen-cagli-2015 · author · run 49175432463

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat docs/protocol.md; ls; ls entries claims attempts paper
```

```
<persisted-output>
Output too large (72.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3655c171-1436-4955-a452-a75a16746d89/tool-results/b35meqves.txt

Preview (first 2KB):
Sun Dec 13 22:59:52 UTC 2026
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

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3655c171-1436-4955-a452-a75a16746d89/tool-results/b35meqves.txt"
}
```

```
1	Sun Dec 13 22:59:52 UTC 2026
2	# Protocol for an attempt
3	
4	Version: `pilot-20`. Record this version in the attempt's provenance.
5	
6	This is what agents, or people, do to attempt a target and deposit the
7	result. A target is a dataset in a public archive and a paper it names. How
8	each archive's datasets are named, versioned and read is in
9	[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
10	([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.
11	
12	An attempt has three roles, each a separate run with a separate context:
13	
14	- The **reader** reads the paper and writes the claims file: every finding,
15	  and how each is to be tested, taken from the paper. A second reader checks
16	  it against the paper. Readers never see the dataset's data.
17	- The **author** tests the claims on the dataset. It reads the paper to
18	  understand the claims, but the claims file binds it: it cannot change a
19	  claim's statement, expected values or criterion. A method detail the file
20	  lacks it takes from the paper, citing the passage, and it asks a reader
[... 1030 more lines not kept]
```

**Agent calls Bash**

```bash
ls paper entries/fouke-2025 ; cat claims/coen-cagli-2015.yaml; cat papers/datasets/coen-cagli-2015.yaml; cat docs/archives/crcns.md
```

```
<persisted-output>
Output too large (51.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3655c171-1436-4955-a452-a75a16746d89/tool-results/bi32ayw58.txt

Preview (first 2KB):
entries/fouke-2025:
README.md
entry.yaml
omr.py
reproduce_fouke_2025.ipynb
requirements.in
requirements.lock.txt

paper:
10.1038-nn.4128.supp-NIHMS721927-supplement-1.doc
10.1038-nn.4128.supp-NIHMS721927-supplement-2.pdf
10.1038-nn.4128.supp-NIHMS721927-supplement-3.pdf
10.1038-nn.4128.txt
pvc-8.data-description.txt
# Claims for Coen-Cagli, Kohn & Schwartz (2015), "Flexible gating of contextual influences in
# natural vision", Nature Neuroscience 18, 1648-1655, doi:10.1038/nn.4128, on CRCNS data set pvc-8
[... 22 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3655c171-1436-4955-a452-a75a16746d89/tool-results/bi32ayw58.txt"
}
```

```
1	entries/fouke-2025:
2	README.md
3	entry.yaml
4	omr.py
5	reproduce_fouke_2025.ipynb
6	requirements.in
7	requirements.lock.txt
8	
9	paper:
10	10.1038-nn.4128.supp-NIHMS721927-supplement-1.doc
11	10.1038-nn.4128.supp-NIHMS721927-supplement-2.pdf
12	10.1038-nn.4128.supp-NIHMS721927-supplement-3.pdf
13	10.1038-nn.4128.txt
14	pvc-8.data-description.txt
15	# Claims for Coen-Cagli, Kohn & Schwartz (2015), "Flexible gating of contextual influences in
16	# natural vision", Nature Neuroscience 18, 1648-1655, doi:10.1038/nn.4128, on CRCNS data set pvc-8
17	# (doi:10.6080/K0SB43P8).
18	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-13,
19	# protocol as stated in docs/protocol.md (Reader), version pilot-20.
20	#
[... 931 more lines not kept]
```

**Agent calls Bash**

```bash
cat paper/pvc-8.data-description.txt; curl -s "https://crcnsarchive.s3-us-west-2.amazonaws.com/?list-type=2&prefix=pvc-8/" | head -c 5000
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
curl -s "https://crcnsarchive.s3-us-west-2.amazonaws.com/?list-type=2&prefix=pvc-8/" | grep -o '<Key>[^<]*</Key><LastModified>[^<]*</LastModified><ETag>[^<]*</ETag><Checksum[^S]*Size>[0-9]*' | sed 's/<[^>]*>/ /g' | awk '{print $1,$2,$NF}' ; curl -s https://crcnsarchive.s3-us-west-2.amazonaws.com/pvc-8/live/checksums.md5
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
curl -s https://crcnsarchive.s3-us-west-2.amazonaws.com/pvc-8/live/matlab_script/main_LoadAndParse.m; curl -s https://crcnsarchive.s3-us-west-2.amazonaws.com/pvc-8/live/filelist.txt
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
wc -c paper/*; sed -n '1,400p' paper/10.1038-nn.4128.txt | cut -c1-2000 | grep -n -i -E "method|characteriz|inclusion|spontaneous|SD|homogene|filter|cross-valid|oracle|prediction quality|bootstrap" | head -80
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n -E "^(Methods|Online Methods|ONLINE METHODS|Visual stimuli|Characterization|Inclusion|Model|Statistical|Standard normal|Flexible normal|Model fitting|Model comparison|Recording)" paper/10.1038-nn.4128.txt | head -40; awk '{print NR": "length($0)}' paper/10.1038-nn.4128.txt | awk -F': ' '$2>0' | wc -l
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n -i -E "^## |^# |^[A-Z][a-z ]+$" paper/10.1038-nn.4128.txt | head -60
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-nn.4128.txt",
 "offset": 21,
 "limit": 210
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
date -u; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in; cat entries/fouke-2025/README.md | head -50; python -c "import scipy, h5py, fsspec, numpy; print('ok')"; python --version
```

```
Sun Dec 13 23:00:17 UTC 2026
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
[... 50 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && uv venv -q dev && . dev/bin/activate && uv pip install -q numpy scipy h5py fsspec aiohttp requests matplotlib pandas jupyter nbformat nbclient ipykernel 2>&1 | tail -2; python -c "
import fsspec, io
f=fsspec.open('https://crcnsarchive.s3-us-west-2.amazonaws.com/pvc-8/live/data/01.mat',block_size=2**20).open()
print(f.read(128))
"
```

```
b'MATLAB 5.0 MAT-file, Platform: PCWIN64, Created on: Fri Oct 31 12:50:21 2014                                        \x00\x00\x00\x00\x00\x00\x00\x00\x00\x01IM'
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && time python -c "
import fsspec, io, scipy.io as sio, numpy as np, resource
url='https://crcnsarchive.s3-us-west-2.amazonaws.com/pvc-8/live/data/01.mat'
b=fsspec.open(url).open().read()
print(sio.whosmat(io.BytesIO(b)))
m=sio.loadmat(io.BytesIO(b))
for k,v in m.items():
  if k.startswith('__'): continue
  print(k, type(v), getattr(v,'shape',None), getattr(v,'dtype',None))
rt=m['resp_train']; print(rt.dtype, rt.max(), rt.sum())
print('INDCENT', m['INDCENT'].ravel())
print('RF_SPATIAL', m['RF_SPATIAL'][:5]); print('RF_TUNING', m['RF_TUNING'][m['INDCENT'].ravel()==1][:10])
P=m['P_HOMOG']; print(P.shape, np.nanmin(P), np.nanmax(P), np.isnan(P).sum(0)[:10], np.isnan(P).sum(0)[530:545])
im=m['images']; print(im.shape, [im.flat[i].shape for i in [0,1,2,3,540,541,700,955]])
print(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
"
```

```
[('resp_train_blk', (102, 956, 20, 211), 'uint8'), ('RF_SPATIAL', (102, 5), 'double'), ('INDCENT', (102, 1), 'double'), ('resp_train', (102, 956, 20, 106), 'uint8'), ('RF_TUNING', (102, 4), 'double'), ('P_HOMOG', (102, 956), 'double'), ('images', (1, 956), 'cell')]
resp_train_blk <class 'numpy.ndarray'> (102, 956, 20, 211) uint8
RF_SPATIAL <class 'numpy.ndarray'> (102, 5) float64
INDCENT <class 'numpy.ndarray'> (102, 1) uint8
resp_train <class 'numpy.ndarray'> (102, 956, 20, 106) uint8
RF_TUNING <class 'numpy.ndarray'> (102, 4) float64
P_HOMOG <class 'numpy.ndarray'> (102, 956) float64
images <class 'numpy.ndarray'> (1, 956) object
uint8 1 519102
INDCENT [0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 1 1 0 0 1 1 0 0 0 1 1 1 0 0 0 0 0 0 0 0 0
 0 0 0 0 0 0 0 0 0 0 0 0 0 1 0 0 1 1 0 0 1 1 1 0 0 0 0 0 0 0 0 0 0 0 0 0 0
 0 0 0 1 0 0 0 0 0 1 0 0 0 0 0 0 0 1 1 1 1 1 1 1 1 1 1 1]
RF_SPATIAL [[-61.00013126  30.79950946 182.30245151 184.51572256   0.74472523]
 [         nan          nan          nan          nan          nan]
 [         nan          nan          nan          nan          nan]
 [         nan          nan          nan          nan          nan]
 [         nan          nan          nan          nan          nan]]
RF_TUNING [[3. 1. 4. 1.]
 [3. 3. 4. 3.]
 [3. 1. 4. 3.]
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python -c "
import fsspec, io, scipy.io as sio, numpy as np
for s in range(1,11):
  url=f'https://crcnsarchive.s3-us-west-2.amazonaws.com/pvc-8/live/data/{s:02d}.mat'
  m=sio.loadmat(io.BytesIO(fsspec.open(url).open().read()))
  ic=m['INDCENT'].ravel()==1; P=m['P_HOMOG']; RS=m['RF_SPATIAL']; RT=m['RF_TUNING']
  im=m['images'][0]
  # large image extent: count non-gray pixels radius
  big=im[1].astype(float); sm=im[0].astype(float)
  bg=big[0,0]
  def diam(x):
    bg=x[0,0]; r=np.where(np.abs(x[160,:]-bg)>0)[0]; return r.max()-r.min()+1 if len(r) else 0
  print(s, m['resp_train'].shape, m['resp_train_blk'].shape, 'cent',ic.sum(), 'RT nan in cent',np.isnan(RT[ic]).any(1).sum(),'RT nonnan noncent',(~np.isnan(RT[~ic]).any(1)).sum(),
   'Pnat nan frac cent %.3f'%np.isnan(P[ic][:, :540]).mean(), 'Pnat nonnan noncent',(~np.isnan(P[~ic][:,:540])).sum(), 'Pgrat nonnan', (~np.isnan(P[:,540:])).sum(),
   'diam small/large', diam(sm), diam(big), 'bg', sm[0,0], big[0,0], 'RFdist', np.round(np.hypot(RS[ic,0],RS[ic,1]),1)[:8], 'R2', np.round(RS[ic,4],2)[:5])
"
```

```
1 (102, 956, 20, 106) (102, 956, 20, 211) cent 26 RT nan in cent 0 RT nonnan noncent 0 Pnat nan frac cent 0.383 Pnat nonnan noncent 0 Pgrat nonnan 0 diam small/large 49 317 bg 116.0 116.0 RFdist [23.8 27.1 15.8 17.9 22.9 17.1  1.8 18.1] R2 [0.94 0.28 0.84 0.35 0.91]
2 (112, 956, 20, 106) (112, 956, 20, 211) cent 37 RT nan in cent 0 RT nonnan noncent 0 Pnat nan frac cent 0.209 Pnat nonnan noncent 0 Pgrat nonnan 0 diam small/large 49 317 bg 116.0 116.0 RFdist [17.2  2.9 14.  13.8 14.9 10.8 20.1 10.1] R2 [0.88 0.85 0.73 0.38 0.53]
3 (112, 956, 20, 106) (112, 956, 20, 211) cent 34 RT nan in cent 0 RT nonnan noncent 0 Pnat nan frac cent 0.314 Pnat nonnan noncent 0 Pgrat nonnan 0 diam small/large 49 317 bg 116.0 116.0 RFdist [15.7 14.6  2.   5.4 21.2 10.2 21.3 18.4] R2 [0.69 0.81 0.46 0.84 0.53]
4 (105, 956, 20, 106) (105, 956, 20, 211) cent 28 RT nan in cent 0 RT nonnan noncent 0 Pnat nan frac cent 0.257 Pnat nonnan noncent 0 Pgrat nonnan 0 diam small/large 49 317 bg 116.0 116.0 RFdist [18.7  8.7  8.  10.8 17.6 16.9 13.5  3.6] R2 [0.91 0.4  0.43 0.49 0.31]
5 (121, 956, 20, 106) (121, 956, 20, 211) cent 44 RT nan in cent 0 RT nonnan noncent 0 Pnat nan frac cent 0.390 Pnat nonnan noncent 0 Pgrat nonnan 0 diam small/large 49 317 bg 116.0 116.0 RFdist [20.4 11.2  3.4  4.6  3.1 15.9 13.8 15.5] R2 [0.92 0.56 0.87 0.47 0.22]
6 (94, 956, 20, 106) (94, 956, 20, 211) cent 16 RT nan in cent 0 RT nonnan noncent 0 Pnat nan frac cent 0.200 Pnat nonnan noncent 0 Pgrat nonnan 0 diam small/large 49 317 bg 116.0 116.0 RFdist [14.7 17.  10.   7.9 11.4 10.3 17.  15.6] R2 [0.22 0.31 0.76 0.81 0.38]
7 (111, 956, 20, 106) (111, 956, 20, 211) cent 36 RT nan in cent 0 RT nonnan noncent 0 Pnat nan frac cent 0.240 Pnat nonnan noncent 0 Pgrat nonnan 0 diam small/large 49 317 bg 116.0 116.0 RFdist [17.4 19.2 13.7  5.9  3.3 19.3 16.7 13.1] R2 [0.96 0.74 0.77 0.59 0.52]
8 (134, 956, 20, 105) (134, 956, 20, 211) cent 66 RT nan in cent 0 RT nonnan noncent 0 Pnat nan frac cent 0.753 Pnat nonnan noncent 0
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p entries/coen-cagli-2015 && cd $TMPDIR && . dev/bin/activate && python -c "
import fsspec, io, scipy.io as sio, numpy as np
s=1
m=sio.loadmat(io.BytesIO(fsspec.open(f'https://crcnsarchive.s3-us-west-2.amazonaws.com/pvc-8/live/data/{s:02d}.mat').open().read()))
ic=np.where(m['INDCENT'].ravel()==1)[0]
rt=m['resp_train'][ic]; bl=m['resp_train_blk'][ic]
cnt=rt[...,50:].sum(-1).astype(float)+bl[...,:44].sum(-1)
spont=bl[...,-50:].sum(-1)*20.0  # rate
R=cnt*10.0
P=m['P_HOMOG'][ic,:540]
nanS=np.isnan(P[:,0::2]); nanL=np.isnan(P[:,1::2])
print('small/large nan equal', (nanS==nanL).mean())
Rs=R[:,0:540:2]; mR=Rs.mean(2); sdR=Rs.std(2,ddof=1)
sp=spont[:,:540]  # spont after each image
sp_img=sp[:,0::2]
mspont_pool=spont.mean((1,2)); sdspont_pool=spont.std((1,2),ddof=1)
for name,crit in [('pooled spont sd',mR>=mspont_pool[:,None]+sdspont_pool[:,None]),
                  ('per-image spont sd', mR>=sp_img.mean(2)+sp_img.std(2,ddof=1)),
                  ('resp sd pooled spont', mR>=mspont_pool[:,None]+sdR),
                  ('resp sd per-image spont', mR>=sp_img.mean(2)+sdR),
                  ('sem', mR>=mspont_pool[:,None]+sdR/np.sqrt(20))]:
  print(name, 'agree with nonNaN', (crit==~nanS).mean(), 'n pass',crit.sum(), 'nonnan', (~nanS).sum())
print((~nanS).sum(1)); 
"
```

```
small/large nan equal 1.0
pooled spont sd agree with nonNaN 0.7246438746438747 n pass 2723 nonnan 4328
per-image spont sd agree with nonNaN 0.6068376068376068 n pass 5382 nonnan 4328
resp sd pooled spont agree with nonNaN 0.47962962962962963 n pass 675 nonnan 4328
resp sd per-image spont agree with nonNaN 0.350997150997151 n pass 1670 nonnan 4328
sem agree with nonNaN 0.8945868945868946 n pass 4426 nonnan 4328
[211 185 254  84 171 246 132 156 251 150 164 116 267 169 119 171 252 201
  71 231 205 154 154 210   4   0]
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && cat > cache.py <<'EOF'
import fsspec, io, scipy.io as sio, numpy as np
for s in range(1,11):
  m=sio.loadmat(io.BytesIO(fsspec.open(f'https://crcnsarchive.s3-us-west-2.amazonaws.com/pvc-8/live/data/{s:02d}.mat').open().read()))
  rt=m['resp_train']; bl=m['resp_train_blk']
  # counts in 10 ms bins from -? : store per-ms PSTH summed over trials? store counts windows
  T=rt.shape[-1]
  full=np.concatenate([rt,bl],axis=-1)  # 0..T+211 ms
  c50_150=full[...,50:150].sum(-1).astype(np.int16)
  c50_156=full[...,50:156].sum(-1).astype(np.int16)
  spont=bl[...,-50:].sum(-1).astype(np.int16)
  psth=full.sum(2).astype(np.int32)  # neuron x stim x time summed over trials
  imgs=np.stack([x for x in m['images'][0]]).astype(np.uint8) if m['images'][0][0].dtype==np.uint8 else np.stack([x for x in m['images'][0]])
  np.savez_compressed(f'cache{s:02d}.npz', c=c50_150, c106=c50_156, spont=spont, psth=psth, ind=m['INDCENT'].ravel(), rfs=m['RF_SPATIAL'], rft=m['RF_TUNING'], P=m['P_HOMOG'], imgs=imgs, T=T)
  print(s, imgs.dtype, imgs.min(), imgs.max(), flush=True)
EOF
time python cache.py
```

```
1 uint8 0 255
2 uint8 0 255
3 uint8 0 255
4 uint8 0 255
5 uint8 0 255
6 uint8 0 255
7 uint8 0 255
8 uint8 0 255
9 uint8 0 255
10 uint8 0 255

real	1m8.156s
user	0m54.156s
sys	0m4.280s
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python -c "
import numpy as np
from scipy import stats
D={s:np.load(f'cache{s:02d}.npz') for s in range(1,11)}
I1=D[1]['imgs']
tot=0; n4=0; nc=0
for s,d in D.items():
  ic=d['ind']==1; P=d['P'][ic,:540]; nn=(~np.isnan(P[:,0::2])).sum(1)
  same=(d['imgs']==I1).all((1,2))
  tot+=nn.sum(); nc+=ic.sum(); n4+=(nn>=4).sum()
  print(s, 'imgs same as s1:', same[:540].mean(), same[540:].mean(), 'cent',ic.sum(), 'nonnan>=4',(nn>=4).sum(), 'zero', (nn==0).sum(), 'sum', nn.sum())
print('total centered',nc,'with>=4 nonnan',n4,'nonnan pairs',tot)
"
```

```
1 imgs same as s1: 1.0 1.0 cent 26 nonnan>=4 25 zero 1 sum 4328
2 imgs same as s1: 1.0 1.0 cent 37 nonnan>=4 37 zero 0 sum 7901
3 imgs same as s1: 1.0 1.0 cent 34 nonnan>=4 32 zero 2 sum 6298
4 imgs same as s1: 1.0 1.0 cent 28 nonnan>=4 26 zero 2 sum 5616
5 imgs same as s1: 1.0 1.0 cent 44 nonnan>=4 41 zero 3 sum 7243
6 imgs same as s1: 1.0 1.0 cent 16 nonnan>=4 15 zero 1 sum 3458
7 imgs same as s1: 1.0 1.0 cent 36 nonnan>=4 36 zero 0 sum 7383
8 imgs same as s1: 0.5 0.4807692307692308 cent 66 nonnan>=4 45 zero 21 sum 4402
9 imgs same as s1: 0.5 0.4807692307692308 cent 29 nonnan>=4 15 zero 14 sum 1282
10 imgs same as s1: 0.5 0.4807692307692308 cent 76 nonnan>=4 74 zero 2 sum 14724
total centered 392 with>=4 nonnan 346 nonnan pairs 62635
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python -c "
import numpy as np
D={s:np.load(f'cache{s:02d}.npz') for s in range(1,11)}
res={}
for s,d in D.items():
  ic=d['ind']==1; nanS=np.isnan(d['P'][ic,0:540:2])
  sp=d['spont'][ic].astype(float)*20
  for wn,c,dur in [('100',d['c'],0.1),('106',d['c106'],0.106)]:
    R=d['c'][ic].astype(float)/0.1 if wn=='100' else d['c106'][ic].astype(float)/0.106
    Rs=R[:,0:540:2]; mR=Rs.mean(2); sdR=Rs.std(2,ddof=1)
    spn=sp[:,:540]; spp=sp
    for spn_name, mu, sd in [('poolall',spp.mean((1,2))[:,None],spp.std((1,2),ddof=1)[:,None]),
                             ('poolnat',spn.mean((1,2))[:,None],spn.std((1,2),ddof=1)[:,None]),
                             ('img',sp[:,0:540:2].mean(2),sp[:,0:540:2].std(2,ddof=1)),
                             ('imgpair',sp[:,0:540].reshape(sp.shape[0],270,40).mean(2),sp[:,0:540].reshape(sp.shape[0],270,40).std(2,ddof=1))]:
      for sdn,thr in [('spontSD',mu+sd),('respSD',mu+sdR),('spontSD_trialmean',mu+sd/np.sqrt(20)),('respSEM',mu+sdR/np.sqrt(20))]:
        for op in ['>=','>']:
          crit = mR>=thr if op=='>=' else mR>thr
          k=(wn,spn_name,sdn,op); a=res.setdefault(k,[0,0,0]); a[0]+=(crit==~nanS).sum(); a[1]+=crit.size; a[2]+=crit.sum()
for k,v in sorted(res.items(), key=lambda kv:-kv[1][0]/kv[1][1])[:12]: print(k, round(v[0]/v[1],4), v[2])
"
```

```
('106', 'poolall', 'spontSD_trialmean', '>=') 0.844 61072
('106', 'poolall', 'spontSD_trialmean', '>') 0.844 61072
('106', 'poolnat', 'spontSD_trialmean', '>=') 0.8411 60826
('106', 'poolnat', 'spontSD_trialmean', '>') 0.8411 60826
('100', 'poolall', 'spontSD_trialmean', '>=') 0.8374 60573
('100', 'poolall', 'spontSD_trialmean', '>') 0.8374 60573
('100', 'poolnat', 'spontSD_trialmean', '>=') 0.8363 60294
('100', 'poolnat', 'spontSD_trialmean', '>') 0.8363 60294
('106', 'poolall', 'respSEM', '>=') 0.833 62999
('106', 'poolall', 'respSEM', '>') 0.833 62999
('106', 'poolnat', 'respSEM', '>=') 0.8324 62606
('106', 'poolnat', 'respSEM', '>') 0.8324 62606
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python -c "
import numpy as np
D={s:np.load(f'cache{s:02d}.npz') for s in range(1,11)}
d=D[1]; im=d['imgs']
# size gratings: 540+192 .. reshape [4 ph,2 cat,7 sizes,4 ori] F-order
idx=np.arange(224).reshape((4,2,7,4),order='F')+540+192
for cat in [0,1]:
  for sz in range(7):
    x=im[idx[0,cat,sz,0]].astype(float); row=x[160]; nz=np.where(np.abs(row-116)>3)[0]
    print(cat,sz, nz.min() if len(nz) else None, nz.max() if len(nz) else None, 'center val dev', abs(x[160,160]-116), 'inner hole?', np.abs(x[150:170,150:170]-116).max())
# large natural image profile
x=im[1].astype(float); print('large row160 nonbg', np.where(np.abs(x[160]-116)>0)[0][[0,-1]])
x=D[8]['imgs'][1].astype(float); r=np.where(np.abs(x[160]-116)>0)[0]; print('s8 large', r[[0,-1]], x[160, 90:110])
print(D[8]['imgs'].shape)
"
```

```
0 0 152 166 center val dev 5.0 inner hole? 71.0
0 1 103 215 center val dev 5.0 inner hole? 75.0
0 2 148 171 center val dev 81.0 inner hole? 81.0
0 3 68 250 center val dev 81.0 inner hole? 81.0
0 4 138 180 center val dev 5.0 inner hole? 75.0
0 5 10 308 center val dev 5.0 inner hole? 75.0
0 6 125 193 center val dev 81.0 inner hole? 81.0
1 0 138 180 center val dev 5.0 inner hole? 75.0
1 1 10 308 center val dev 5.0 inner hole? 75.0
1 2 125 193 center val dev 81.0 inner hole? 81.0
1 3 152 166 center val dev 5.0 inner hole? 71.0
1 4 103 215 center val dev 5.0 inner hole? 75.0
1 5 148 171 center val dev 81.0 inner hole? 81.0
1 6 68 250 center val dev 81.0 inner hole? 81.0
large row160 nonbg [  1 317]
s8 large [ 97 221] [116. 116. 116. 116. 116. 116. 116.   0.   0.   0.   0.   0.   0.   0.
   0.   0.   0.   0.   0.   0.]
(956, 320, 320)
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python -c "
import numpy as np
for s in [1,8]:
  im=np.load(f'cache{s:02d}.npz')['imgs']
  for nm,sl in [('small',slice(0,540,2)),('large',slice(1,540,2))]:
    u=(np.abs(im[sl].astype(int)-116)>0).any(0); ys,xs=np.where(u); print(s,nm,'union extent x',xs.min(),xs.max(),'diam',xs.max()-xs.min()+1, 'area-equiv diam', 2*np.sqrt(u.sum()/np.pi))
  ext=[]
  for i in range(540,956):
    x=np.abs(im[i].astype(int)-116)>2; ys,xs=np.where(x); 
    hole = not x[155:165,155:165].any()
    ext.append((xs.max()-xs.min()+1 if len(xs) else 0, int(hole)))
  print(s, ext[192:240])
  print(s, ext[0:20], ext[128:140])
"
```

```
1 small union extent x 134 184 diam 51 area-equiv diam 49.968217370901414
1 large union extent x 0 318 diam 319 area-equiv diam 317.9167002543622
1 [(np.int64(17), 0), (np.int64(319), 1), (np.int64(27), 0), (np.int64(319), 1), (np.int64(43), 0), (np.int64(319), 1), (np.int64(71), 0), (np.int64(319), 1), (np.int64(113), 0), (np.int64(319), 1), (np.int64(185), 0), (np.int64(319), 1), (np.int64(299), 0), (np.int64(319), 1), (np.int64(17), 0), (np.int64(319), 1), (np.int64(26), 0), (np.int64(319), 1), (np.int64(43), 0), (np.int64(319), 1), (np.int64(71), 0), (np.int64(319), 1), (np.int64(113), 0), (np.int64(319), 1), (np.int64(185), 0), (np.int64(319), 1), (np.int64(299), 0), (np.int64(319), 1), (np.int64(17), 0), (np.int64(319), 1), (np.int64(27), 0), (np.int64(319), 1), (np.int64(43), 0), (np.int64(319), 1), (np.int64(71), 0), (np.int64(319), 1), (np.int64(113), 0), (np.int64(319), 1), (np.int64(185), 0), (np.int64(319), 1), (np.int64(299), 0), (np.int64(319), 1), (np.int64(17), 0), (np.int64(319), 1), (np.int64(26), 0), (np.int64(319), 1), (np.int64(43), 0), (np.int64(319), 1)]
1 [(np.int64(49), 0), (np.int64(49), 0), (np.int64(49), 0), (np.int64(49), 0), (np.int64(49), 0), (np.int64(49), 0), (np.int64(49), 0), (np.int64(49), 0), (np.int64(49), 0), (np.int64(49), 0), (np.int64(49), 0), (np.int64(49), 0), (np.int64(49), 0), (np.int64(49), 0), (np.int64(49), 0), (np.int64(49), 0), (np.int64(49), 0), (np.int64(49), 0), (np.int64(49), 0), (np.int64(49), 0)] [(np.int64(49), 0), (np.int64(49), 0), (np.int64(49), 0), (np.int64(49), 0), (np.int64(49), 0), (np.int64(49), 0), (np.int64(49), 0), (np.int64(49), 0), (np.int64(49), 0), (np.int64(49), 0), (np.int64(49), 0), (np.int64(49), 0)]
8 small union extent x 134 184 diam 51 area-equiv diam 49.968217370901414
8 large union extent x 97 221 diam 125 area-equiv diam 125.04661070533872
8 [(np.int64(17), 0), (np.int64(17), 0), (np.int64(17), 0), (np.int64(17), 0), (np.int64(319), 1), (np.int64(319), 1), (np.int64(319), 1), (np.int
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python -c "
import numpy as np
for s in [1,8]:
  im=np.load(f'cache{s:02d}.npz')['imgs'][540:].astype(float)-116
  yy,xx=np.mgrid[:320,:320]-160
  out=[]
  for i,x in enumerate(im):
    F=np.fft.fftshift(np.abs(np.fft.fft2(x))); F[160,160]=0
    ky,kx=np.unravel_index(F.argmax(),F.shape); ky-=160; kx-=160
    if ky<0 or (ky==0 and kx<0): ky,kx=-ky,-kx
    f=np.hypot(kx,ky)/320; ori=np.degrees(np.arctan2(ky,kx))%180
    ph=np.degrees(np.angle((x*np.exp(-2j*np.pi*(kx*xx+ky*yy)/320)).sum()))%360
    nz=np.where(np.abs(x)>2); ext=(nz[1].max()-nz[1].min()+1)
    out.append((round(f*48.08,2),round(ori,1),round(ph),ext,int(not (np.abs(x[155:165,155:165])>2).any())))
  for a in [0,1,2,3,4,5,8,16,32,64,127,128,129,132,140,191,192,193,194,195,196,200,207,208,222,223,224,250,415]: print(s,a,out[a])
"
```

```
1 0 (np.float64(0.75), np.float64(0.0), 274, np.int64(49), 0)
1 1 (np.float64(0.15), np.float64(0.0), 1, np.int64(49), 0)
1 2 (np.float64(0.75), np.float64(0.0), 94, np.int64(49), 0)
1 3 (np.float64(0.15), np.float64(0.0), 181, np.int64(49), 0)
1 4 (np.float64(0.64), np.float64(45.0), 274, np.int64(49), 0)
1 5 (np.float64(0.15), np.float64(0.0), 1, np.int64(49), 0)
1 8 (np.float64(0.75), np.float64(90.0), 274, np.int64(49), 0)
1 16 (np.float64(0.75), np.float64(0.0), 274, np.int64(49), 0)
1 32 (np.float64(0.75), np.float64(0.0), 274, np.int64(49), 0)
1 64 (np.float64(1.65), np.float64(0.0), 276, np.int64(49), 0)
1 127 (np.float64(7.22), np.float64(135.0), 180, np.int64(49), 0)
1 128 (np.float64(0.9), np.float64(0.0), 274, np.int64(49), 0)
1 129 (np.float64(1.05), np.float64(0.0), 4, np.int64(49), 0)
1 132 (np.float64(0.91), np.float64(9.5), 274, np.int64(49), 0)
1 140 (np.float64(0.88), np.float64(31.0), 275, np.int64(49), 0)
1 191 (np.float64(1.06), np.float64(171.9), 176, np.int64(49), 0)
1 192 (np.float64(2.25), np.float64(0.0), 282, np.int64(17), 0)
1 193 (np.float64(0.9), np.float64(0.0), 273, np.int64(319), 1)
1 194 (np.float64(1.35), np.float64(0.0), 277, np.int64(27), 0)
1 195 (np.float64(0.9), np.float64(0.0), 273, np.int64(319), 1)
[... 39 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cd $TMPDIR && . dev/bin/activate && python -c "
import numpy as np
a=np.load('cache01.npz')['imgs'][540+192:]; b=np.load('cache08.npz')['imgs'][540+192:]
fa=a.reshape(224,-1); fb=b.reshape(224,-1)
perm=[]
for i in range(224):
  m=np.where((fb==fa[i]).all(1))[0]; perm.append(tuple(m))
print(perm[:20]); print(len(set(p for p in perm if len(p)==1)), sum(len(p)!=1 for p in perm))
for s in range(2,8):
  c=np.load(f'cache{s:02d}.npz')['imgs'][540+192:]; print(s,(c==a).all())
for s in [9,10]:
  c=np.load(f'cache{s:02d}.npz')['imgs'][540+192:]; print(s,(c==b).all())
"
```

```
Sun Dec 13 23:05:19 UTC 2026
[(np.int64(0),), (np.int64(4),), (np.int64(8),), (np.int64(12),), (np.int64(16),), (np.int64(20),), (np.int64(24),), (np.int64(28),), (np.int64(32),), (np.int64(36),), (np.int64(40),), (np.int64(44),), (np.int64(48),), (np.int64(52),), (np.int64(1),), (np.int64(5),), (np.int64(9),), (np.int64(13),), (np.int64(17),), (np.int64(21),)]
224 0
2 True
3 True
4 True
5 True
6 True
7 True
9 True
10 True
Shell cwd was reset to
```

**Agent calls Write**

```json
{
 "file_path": "entries/coen-cagli-2015/pvc8.py",
 "content": "\"\"\"Loading and measures for CRCNS pvc-8 (Kohn & Coen-Cagli 2015), used to test\nCoen-Cagli, Kohn & Schwartz (2015), \"Flexible gating of contextual influences\nin natural vision\", Nature Neuroscience 18, 1648-1655 (doi:10.1038/nn.4128).\n\nWhere each parameter comes from is said beside it:\n  [claim]   the claim's criterion in claims/coen-cagli-2015.yaml\n  [paper]   a passage of the paper (section named), taken under author step 1.6\n  [data]    the data set's description or its script main_LoadAndParse.m\n  [assumed] an assumption, with the reason\n  [standard] a standard choice for a detail that cannot change a result\n\nThe files are streamed from the public S3 bucket into memory (no disk copy).\n\"\"\"\nimport io\nimport zlib\n\nimport fsspec\nimport numpy as np\nimport scipy.io as sio\n\nBASE = \"https://crcnsarchive.s3-us-west-2.amazonaws.com/pvc-8/live/\"\nSESSIONS = list(range(1, 11))\n# [data] \"session 01 from animal 1; 02-07 from animal 2; session 08-10 from animal 3\"\nANIMAL = {1: 1, 2: 2, 3: 2, 4: 2, 5: 2, 6: 2, 7: 2, 8: 3, 9: 3, 10: 3}\nN_NAT = 540            # [data] first 540 images natural, alternating small, large\nPX_PER_DEG = 50 / 1.04  # [paper] Visual stimuli: \"50 pixels (1.04 degrees)\"\n# [paper] Characterization of neuronal responses: \"a window 50 to 150 ms following\n# stimulus onset\"; spontaneous: \"the last 50 ms of the blank screen following each image\".\nRESP_WIN = (50, 150)\nSPONT_MS = 50\n\n\ndef url(name):\n    return BASE + name\n\n\ndef read_mat(session):\n    \"\"\"Stream one session's .mat file into memory and load it.\"\"\"\n    with fsspec.open(url(f\"data/{session:02d}.mat\"), block_size=2**22) as f:\n        buf = f.read()\n    return sio.loadmat(io.BytesIO(buf))\n\n\ndef load_session(session, keep_images=False, psth_bin=10):\n    \"\"\"Reduce one session to what the analyses use.\n\n    Returns a dict with, for every channel of the file:\n      resp   [neuron, stim, trial] spike counts 50-150 ms after onset\n      spont  [neuron, stim, trial] spike counts in the last 50 ms of the blank\n      psth   [neuron, stim, bin] trial-summed counts in `psth_bin` ms bins from onset\n             to the end of the blank (for the clock check)\n      indcent, rf_spatial, rf_tuning, p_homog as in the file\n      images (uint8, [stim, 320, 320]) when keep_images\n    \"\"\"\n    m = read_mat(session)\n    rt = m[\"resp_train\"]\n    bl = m[\"resp_train_blk\"]\n    T = rt.shape[-1]\n    full = np.concatenate([rt, bl], axis=-1)\n    del rt, bl\n    a, b = RESP_WIN\n    resp = full[..., a:b].sum(-1, dtype=np.int16)\n    spont = full[..., -SPONT_MS:].sum(-1, dtype=np.int16)\n    nb = full.shape[-1] // psth_bin\n    psth = full[..., : nb * psth_bin].sum(2, dtype=np.int32).reshape(\n        full.shape[0], full.shape[1], nb, psth_bin).sum(-1)\n    out = dict(session=session, animal=ANIMAL[session], T_stim=T, T_blank=full.shape[-1] - T,\n               resp=resp, spont=spont, psth=psth,\n               indcent=m[\"INDCENT\"].ravel().astype(bool),\n               rf_spatial=m[\"RF_SPATIAL\"], rf_tuning=m[\"RF_TUNING\"], p_homog=m[\"P_HOMOG\"])\n    if keep_images:\n        out[\"images\"] = np.stack(list(m[\"images\"][0])).astype(np.uint8)\n    del full, m\n    return out\n\n\n# ---- grating sets -----------------------------------------------------------\n# [data] main_LoadAndParse.m: after the 540 natural images come 128 gratings for spatial\n# frequency tuning [4 phases, 4 orientations, 8 s.f.], 64 for orientation tuning\n# [4 phases, 16 orientations] and 224 for size tuning [4 phases, 2 categories\n# (1 = circular patch, 2 = annulus), 7 sizes, 4 orientations], in MATLAB (column-major)\n# order. The notebook shows (cell finding-size-order) that in sessions 01-07 the size set\n# is stored as [2 categories, 7 sizes, 4 phases, 4 orientations] instead, by matching its\n# images pixel for pixel with those of sessions 08-10.\nSF_IDX = N_NAT + np.arange(128).reshape((4, 4, 8), order=\"F\")\nORI_IDX = N_NAT + 128 + np.arange(64).reshape((4, 16), order=\"F\")\n\n\ndef size_idx(session):\n    \"\"\"Stimulus indices of the size set as [phase, category, size, orientation].\"\"\"\n    base = N_NAT + 192\n    if ANIMAL[session] == 3:\n        return base + np.arange(224).reshape((4, 2, 7, 4), order=\"F\")\n    k = np.arange(224).reshape((2, 7, 4, 4), order=\"F\")  # [cat, size, phase, ori]\n    return base + k.transpose(2, 0, 1, 3)\n\n\n# [data] main_LoadAndParse.m: xsf = 2.^[-2:.7:3.5] cycles/deg; orientation\n# xori = 90:-11.25:-78.75 deg; sizes round(2.^[-1.56:.7:2.64]*48) pixels.\nSF_CPD = 2.0 ** np.arange(-2, 3.5 + 1e-9, 0.7)\nORI16_DEG = np.arange(90, -78.75 - 1e-9, -11.25)\nSIZE_PX = np.round(2.0 ** np.arange(-1.56, 2.64 + 1e-9, 0.7) * 48)\n\n\n# ---- responses and the response criterion ---------------------------------------\ndef rates(d, neurons):\n    \"\"\"Firing rates (spikes/s): response [n, stim, trial] and spontaneous [n, stim, trial].\"\"\"\n    R = d[\"resp\"][neurons].astype(float) / ((RESP_WIN[1] - RESP_WIN[0]) / 1000)\n    S = d[\"spont\"][neurons].astype(float) / (SPONT_MS / 1000)\n    return R, S\n\n\ndef responsive(R, S, sd=\"spont\", spont=\"pooled\"):\n    \"\"\"Images whose small version drives the neuron [n, 270] (bool).\n\n    [paper] Characterization: \"only those images with R small at least 1 standard\n    deviation above the spontaneous rate\". [claim] fig1-mean-mr: the SD is (a) that of\n    the spontaneous rate across trials (sd=\"spont\") or (b) that of the small-image\n    response across trials (sd=\"resp\"). The spontaneous rate is pooled over every blank of\n    the session (spont=\"pooled\"; one rate per neuron, as the dashed line of Fig. 1a), or\n    taken after that image's own presentations (spont=\"image\"), the header's open question.\n    \"\"\"\n    Rs = R[:, 0:N_NAT:2]\n    m = Rs.mean(-1)\n    if spont == \"pooled\":\n        mu = S.mean((1, 2))[:, None]\n        s_sd = S.std((1, 2), ddof=1)[:, None]\n    else:\n        Si = S[:, 0:N_NAT:2]\n        mu = Si.mean(-1)\n        s_sd = Si.std(-1, ddof=1)\n    thr = mu + (s_sd if sd == \"spont\" else Rs.std(-1, ddof=1))\n    return m >= thr\n\n\ndef mr_matrix(R, zero=\"drop\"):\n    \"\"\"MR = R_large / R_small per neuron and natural image [n, 270].\n\n    [claim] fig1-mean-mr: R_large of 0 is (e) dropped (NaN) or (f) set to one spike in\n    20 trials (0.5 spikes/s at the 100 ms window: 1 / 20 / 0.1 s).\n    \"\"\"\n    Rs = R[:, 0:N_NAT:2].mean(-1)\n    Rl = R[:, 1:N_NAT:2].mean(-1)\n    if zero == \"drop\":\n        Rl = np.where(Rl > 0, Rl, np.nan)\n    else:\n        Rl = np.where(Rl > 0, Rl, 1.0 / R.shape[-1] / ((RESP_WIN[1] - RESP_WIN[0]) / 1000))\n    with np.errstate(divide=\"ignore\", invalid=\"ignore\"):\n        return Rl / Rs\n\n\n# ---- statistics ---------------------------------------------------------------\n# [paper] Statistical analysis: geometric means, tests on logarithms; 68% bootstrap\n# intervals with 10,000 resamples; bootstrap t-tests with 25,000 resamples, paired and\n# one-sided except Figs 6b and 7e (unpaired, two-sided); the null distributions built as\n# the passage describes.\ndef gmean(x):\n    x = np.asarray(x, float)\n    x = x[np.isfinite(x) & (x > 0)]\n    return float(np.exp(np.log(x).mean())) if len(x) else np.nan\n\n\ndef boot_ci_gmean(x, rng, n=10000, level=0.68):\n    lx = np.log(np.asarray(x, float))\n    lx = lx[np.isfinite(lx)]\n    idx = rng.integers(0, len(lx), size=(n, len(lx)))\n    mb = np.exp(lx[idx].mean(1))\n    q = (1 - level) / 2\n    return float(np.quantile(mb, q)), float(np.quantile(mb, 1 - q))\n\n\ndef _t(x):\n    return x.mean(-1) / (x.std(-1, ddof=1) / np.sqrt(x.shape[-1]))\n\n\ndef boot_paired_t(diff, rng, n=25000, alternative=\"less\", chunk=5000):\n    \"\"\"Bootstrap paired t-test of mean(diff) against 0 (Methods, Statistical analysis).\n\n    alternative \"less\": H1 mean < 0; \"greater\": H1 mean > 0; \"two-sided\".\n    \"\"\"\n    d = np.asarray(diff, float)\n    d = d[np.isfinite(d)]\n    t0 = _t(d)\n    c = d - d.mean()\n    ts = []\n    for k in range(0, n, chunk):\n        m = min(chunk, n - k)\n        ts.append(_t(c[rng.integers(0, len(c), size=(m, len(c)))]))\n    ts = np.concatenate(ts)\n    if alternative == \"less\":\n        p = np.mean(ts <= t0)\n    elif alternative == \"greater\":\n        p = np.mean(ts >= t0)\n    else:\n        p = np.mean(np.abs(ts) >= abs(t0))\n    return float(t0), float(p)\n\n\ndef _welch(a, b):\n    return (a.mean(-1) - b.mean(-1)) / np.sqrt(a.var(-1, ddof=1) / a.shape[-1] + b.var(-1, ddof=1) / b.shape[-1])\n\n\ndef boot_unpaired_t(a, b, rng, n=25000, chunk=5000):\n    \"\"\"Bootstrap unpaired two-sided t-test (Methods, Statistical analysis): each sample is\n    centred on its own mean, the two are pooled, and two surrogates are drawn from the pool.\"\"\"\n    a = np.asarray(a, float); b = np.asarray(b, float)\n    t0 = _welch(a, b)\n    pool = np.concatenate([a - a.mean(), b - b.mean()])\n    ts = []\n    for k in range(0, n, chunk):\n        m = min(chunk, n - k)\n        sa = pool[rng.integers(0, len(pool), size=(m, len(a)))]\n        sb = pool[rng.integers(0, len(pool), size=(m, len(b)))]\n        ts.append(_welch(sa, sb))\n    ts = np.concatenate(ts)\n    return float(t0), float(np.mean(np.abs(ts) >= abs(t0)))\n\n\ndef seed(paper_key, claim_id, k=0):\n    \"\"\"[protocol] Seed of a claim's generator: zlib.crc32(b\"<paper>/<claim>\") (+k).\"\"\"\n    return zlib.crc32(f\"{paper_key}/{claim_id}\".encode()) + k\n"
}
```

```
File created successfully at: entries/coen-cagli-2015/pvc8.py (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && cat > mk.py <<'EOF'
import sys, pickle, resource, time
sys.path.insert(0,'entries/coen-cagli-2015')
import pvc8
t=time.time()
for s in pvc8.SESSIONS:
    d=pvc8.load_session(s, keep_images=(s in (1,8)))
    pickle.dump(d, open(f'sess{s:02d}.pkl','wb'), protocol=4)
print(time.time()-t, resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,'GB')
EOF
python mk.py
```

```
24.89431142807007 2.364044 GB
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && cat > sel.py <<'EOF'
import sys, pickle, numpy as np
sys.path.insert(0,'entries/coen-cagli-2015')
import pvc8
D={s:pickle.load(open(f'sess{s:02d}.pkl','rb')) for s in pvc8.SESSIONS}
for s,d in D.items():
    ic=np.where(d['indcent'])[0]
    R,S=pvc8.rates(d,ic)
    dist=np.hypot(d['rf_spatial'][ic,0],d['rf_spatial'][ic,1])
    sidx=pvc8.size_idx(s)
    mR=R.mean(-1)  # n x stim
    ann=mR[:, sidx[:,1,:,:]]  # n x ph x size x ori
    annmax=ann.max(axis=(1,3))  # n x size
    frac=annmax/mR.max(1)[:,None]
    out=[]
    for sd in ['spont','resp']:
        for sp in ['pooled','image']:
            nresp=pvc8.responsive(R,S,sd,sp).sum(1)
            out.append((sd,sp,(nresp>=4).sum()))
    print(s, len(ic), 'dist<9.6px', (dist<0.2*pvc8.PX_PER_DEG).sum(), 'dist<0.2', (dist<0.2).sum(), 'ann43<.15',(frac[:,2]<.15).sum(),'ann71<.15',(frac[:,3]<.15).sum(), out)
EOF
python sel.py
```

```
1 26 dist<9.6px 8 dist<0.2 0 ann43<.15 4 ann71<.15 2 [('spont', 'pooled', np.int64(24)), ('spont', 'image', np.int64(26)), ('resp', 'pooled', np.int64(13)), ('resp', 'image', np.int64(25))]
2 37 dist<9.6px 6 dist<0.2 0 ann43<.15 0 ann71<.15 0 [('spont', 'pooled', np.int64(34)), ('spont', 'image', np.int64(37)), ('resp', 'pooled', np.int64(33)), ('resp', 'image', np.int64(34))]
3 34 dist<9.6px 6 dist<0.2 0 ann43<.15 0 ann71<.15 0 [('spont', 'pooled', np.int64(34)), ('spont', 'image', np.int64(34)), ('resp', 'pooled', np.int64(27)), ('resp', 'image', np.int64(33))]
4 28 dist<9.6px 6 dist<0.2 0 ann43<.15 0 ann71<.15 0 [('spont', 'pooled', np.int64(25)), ('spont', 'image', np.int64(28)), ('resp', 'pooled', np.int64(19)), ('resp', 'image', np.int64(21))]
5 44 dist<9.6px 13 dist<0.2 0 ann43<.15 0 ann71<.15 0 [('spont', 'pooled', np.int64(37)), ('spont', 'image', np.int64(44)), ('resp', 'pooled', np.int64(28)), ('resp', 'image', np.int64(42))]
6 16 dist<9.6px 5 dist<0.2 0 ann43<.15 0 ann71<.15 0 [('spont', 'pooled', np.int64(16)), ('spont', 'image', np.int64(16)), ('resp', 'pooled', np.int64(14)), ('resp', 'image', np.int64(16))]
7 36 dist<9.6px 9 dist<0.2 0 ann43<.15 0 ann71<.15 0 [('spont', 'pooled', np.int64(27)), ('spont', 'image', np.int64(36)), ('resp', 'pooled', np.int64(27)), ('resp', 'image', np.int64(31))]
8 66 dist<9.6px 0 dist<0.2 0 ann43<.15 0 ann71<.15 6 [('spont', 'pooled', np.int64(32)), ('spont', 'image', np.int64(63)), ('resp', 'pooled', np.int64(32)), ('resp', 'image', np.int64(46))]
9 29 dist<9.6px 0 dist<0.2 0 ann43<.15 0 ann71<.15 1 [('spont', 'pooled', np.int64(13)), ('spont', 'image', np.int64(25)), ('resp', 'pooled', np.int64(10)), ('resp', 'image', np.int64(19))]
10 76 dist<9.6px 0 dist<0.2 0 ann43<.15 2 ann71<.15 11 [('spont', 'pooled', np.int64(51)), ('spont', 'image', np.int64(74)), ('resp', 'pooled', np.int64(44)), ('resp', 'image', np.int64(54))]
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && cat > sel2.py <<'EOF'
import sys, pickle, numpy as np
from scipy import stats
sys.path.insert(0,'entries/coen-cagli-2015')
import pvc8
D={s:pickle.load(open(f'sess{s:02d}.pkl','rb')) for s in pvc8.SESSIONS}
tot={}
for s,d in D.items():
    ic=np.where(d['indcent'])[0]
    R,S=pvc8.rates(d,ic)
    Rs=R[:,0:540:2]; m=Rs.mean(-1)
    Sp=S.reshape(len(ic),-1)
    mu=Sp.mean(1)[:,None]; sd=Sp.std(1,ddof=1)[:,None]
    crits={
     'sem_spont': m>=mu+sd/np.sqrt(20),
     'ttest': stats.ttest_ind(Rs, np.broadcast_to(Sp[:,None,:],(len(ic),270,Sp.shape[1])),axis=-1,alternative='greater').pvalue<0.05,
     'above_mean': m>mu,
     'spont_sd': m>=mu+sd,
     'resp_sd': m>=mu+Rs.std(-1,ddof=1),
    }
    for k,c in crits.items():
        for thr in [4]:
            tot[k]=tot.get(k,0)+(c.sum(1)>=thr).sum()
            tot[k+'_cases']=tot.get(k+'_cases',0)+c[c.sum(1)>=thr].sum()
print(tot)
EOF
python sel2.py
```

```
{'sem_spont': np.int64(392), 'sem_spont_cases': np.int64(60573), 'ttest': np.int64(379), 'ttest_cases': np.int64(50690), 'above_mean': np.int64(392), 'above_mean_cases': np.int64(81397), 'spont_sd': np.int64(293), 'spont_sd_cases': np.int64(25830), 'resp_sd': np.int64(247), 'resp_sd_cases': np.int64(16026)}
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && cat > dup.py <<'EOF'
import sys, pickle, numpy as np, hashlib
sys.path.insert(0,'entries/coen-cagli-2015')
import pvc8
D={s:pickle.load(open(f'sess{s:02d}.pkl','rb')) for s in pvc8.SESSIONS}
H={}
X=[];lab=[]
for s,d in D.items():
    for i in np.where(d['indcent'])[0]:
        h=hashlib.md5(d['resp'][i].tobytes()).hexdigest(); H.setdefault(h,[]).append((s,i))
        X.append(d['resp'][i].astype(float).ravel()); lab.append((s,i))
print('exact dup groups', [v for v in H.values() if len(v)>1])
X=np.array(X); X=(X-X.mean(1,keepdims=True)); X/=np.linalg.norm(X,axis=1,keepdims=True)+1e-12
C=X@X.T; np.fill_diagonal(C,0)
iu=np.triu_indices(len(X),1); c=C[iu]
o=np.argsort(-c)[:10]
for k in o: print(lab[iu[0][k]], lab[iu[1][k]], round(c[k],3))
# trial-mean correlation across sessions
EOF
python dup.py
```

```
exact dup groups []
(10, np.int64(5)) (10, np.int64(95)) 0.627
(9, np.int64(31)) (9, np.int64(110)) 0.609
(6, np.int64(34)) (6, np.int64(66)) 0.565
(8, np.int64(69)) (8, np.int64(72)) 0.562
(3, np.int64(91)) (3, np.int64(107)) 0.557
(4, np.int64(2)) (4, np.int64(92)) 0.548
(5, np.int64(17)) (5, np.int64(95)) 0.542
(4, np.int64(64)) (4, np.int64(100)) 0.539
(10, np.int64(16)) (10, np.int64(105)) 0.539
(10, np.int64(35)) (10, np.int64(116)) 0.522
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd paper; which antiword pdftotext catdoc 2>/dev/null; strings -n 30 10.1038-nn.4128.supp-NIHMS721927-supplement-1.doc | head -80
```

```
<persisted-output>
Output too large (43.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3655c171-1436-4955-a452-a75a16746d89/tool-results/bh6ho0s0i.txt

Preview (first 2KB):
 SEQ "FigNum"  \* MERGEFORMAT 
(a) Cross-validated prediction quality, averaged across neurons, for the standard (orange) and flexible (green) models. Each pair of whisker plots corresponds to a distinct constellation of surround filters or instantiation of the normalization model, as explained below. Boxes denote the 25
90th percentile; white line, median; white circle, mean. In all cases, the flexible model out-performed the standard model (p<0.0001). We note that although there was little variation in average performance across different instantiations of surround tuning, we did find that some instantiations performed better than others in each unit. The difference in prediction quality between the best and worst measure was larger than 25% in 63/126 neurons, and larger than 50% in 34/126 of the neurons. However, no definition of the surround consistently performed better than any another. (b) Average MR across all neurons, for images providing weak or strong surround drive (as in main Figure 3b). Conventions as in (a), except white circle indicates geometric mean. In most cases, suppression was not stronger when surround drive was strong vs. weak (p
To test the robustness of our results to other measures of surround drive, we considered the following variations on the model presented in the main manuscript:
(1) Surround strongly tuned for orientation and spatial frequency (denoted 
): The surround was composed of filters matched to those representing the RF, including the same orientation preference (which was fixed across images). In total, this surround used 16 filters, 8 locations x 2 for the quadrature pair at each location.
(2) Surround strongly tuned for orientation but not for spatial frequency (denoted 
...
</persisted-outpu
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n -i -E "phase|F1|annul|isolat|SNR|Figure 6|Figure 7|filter|homogene" /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3655c171-1436-4955-a452-a75a16746d89/tool-results/bh6ho0s0i.txt | cut -c1-600 | head -40
```

```
2:(a) Cross-validated prediction quality, averaged across neurons, for the standard (orange) and flexible (green) models. Each pair of whisker plots corresponds to a distinct constellation of surround filters or instantiation of the normalization model, as explained below. Boxes denote the 25
6:): The surround was composed of filters matched to those representing the RF, including the same orientation preference (which was fixed across images). In total, this surround used 16 filters, 8 locations x 2 for the quadrature pair at each location.
8:): The surround was composed of filters matched to those representing the RF, but with 3 different spatial frequency preferences. In total, this surround used 48 filters, 8 locations x 3 spatial frequencies at each location x 2 for the quadrature pair at each location and spatial frequency.
10:): The surround was composed of filters matched to those representing the RF, but with 4 different orientation preferences. In total, this surround used 64 filters, 8 locations x 4 orientations at each location x 2 for the quadrature pair at each location and orientation.
12:): The surround was composed of filters with 4 different orientations and 3 different spatial frequencies. In total, this surround used 192 filters, 8 locations x 4 orientations at each location x 3 spatial frequencies at each location x 2 for the quadrature pair at each location, orientation, and spatial frequency.
13:(5) Spatially in-homogeneous surround (denoted 
14:): We also considered the possibility that surround suppression was spatially inhomogeneous (Cavanaugh et al. J Neurophysiol 88, 2547-2556 (2002); Walker et al. J Neurosci 19, 10536-10553 (1999)). We used the filters in configuration (3) above, but allowed the gain to vary across spatial locations. The two locations at the ends of the RF (collinear with the RF-preferred orientation) had a gain
20: (Cavanaugh et al. J Neurophysiol 88, 2530-2546 (2002)). We chose this form because it has a minimal number
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && uv pip install -q pyrtools 2>&1 | tail -3; python -c "
import pyrtools as pt, numpy as np, inspect
print(pt.__version__)
print(inspect.signature(pt.pyramids.SteerablePyramidFreq.__init__))
"
```

```
1.2.0
(self, image, height='auto', order=3, twidth=1, is_complex=False)
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && cat > pyr.py <<'EOF'
import pyrtools as pt, numpy as np, time
x=np.zeros((320,320)); x[160,160]=1
for tw in [0.5,1,2,3]:
  p=pt.pyramids.SteerablePyramidFreq(x,height=5,order=3,twidth=tw,is_complex=True)
  for lev in range(5):
    c=p.pyr_coeffs[(lev,0)]
    # filter's frequency response via fft of impulse response (complex), at level resolution
    F=np.abs(np.fft.fftshift(np.fft.fft2(np.real(c))))
    n=c.shape[0]; ky,kx=np.unravel_index(F.argmax(),F.shape)
    f=np.hypot(ky-n//2,kx-n//2)/n/2**lev
    # spatial extent: radius containing 90% of energy of |c|^2
    e=np.abs(c)**2; yy,xx=np.mgrid[:n,:n]; r=np.hypot(yy-n/2,xx-n/2)*2**lev
    o=np.argsort(r.ravel()); cum=np.cumsum(e.ravel()[o])/e.sum(); r90=r.ravel()[o][np.searchsorted(cum,0.9)]
    print('tw',tw,'lev',lev,'shape',c.shape,'peak cyc/px %.4f (1/%.1f)'%(f,1/f if f else 0),'r90 px %.1f'%r90)
im=np.random.rand(320,320)
t=time.time()
for order in [3,7,15]:
  p=pt.pyramids.SteerablePyramidFreq(im,height=5,order=order,twidth=1,is_complex=True)
print('3 pyramids', time.time()-t)
print(sorted(p.pyr_coeffs.keys())[:5])
EOF
python pyr.py
```

```
Exit code 1
tw 0.5 lev 0 shape (320, 320) peak cyc/px 0.3656 (1/2.7) r90 px 2.8
tw 0.5 lev 1 shape (160, 160) peak cyc/px 0.2031 (1/4.9) r90 px 5.7
tw 0.5 lev 2 shape (80, 80) peak cyc/px 0.1062 (1/9.4) r90 px 11.3
tw 0.5 lev 3 shape (40, 40) peak cyc/px 0.0563 (1/17.8) r90 px 24.0
tw 0.5 lev 4 shape (20, 20) peak cyc/px 0.0250 (1/40.0) r90 px 48.0
tw 1 lev 0 shape (320, 320) peak cyc/px 0.2500 (1/4.0) r90 px 2.2
tw 1 lev 1 shape (160, 160) peak cyc/px 0.1250 (1/8.0) r90 px 4.5
tw 1 lev 2 shape (80, 80) peak cyc/px 0.0625 (1/16.0) r90 px 8.9
tw 1 lev 3 shape (40, 40) peak cyc/px 0.0312 (1/32.0) r90 px 17.9
tw 1 lev 4 shape (20, 20) peak cyc/px 0.0156 (1/64.0) r90 px 35.8
tw 2 lev 0 shape (320, 320) peak cyc/px 0.1781 (1/5.6) r90 px 2.2
tw 2 lev 1 shape (160, 160) peak cyc/px 0.0875 (1/11.4) r90 px 4.5
tw 2 lev 2 shape (80, 80) peak cyc/px 0.0437 (1/22.9) r90 px 8.9
tw 2 lev 3 shape (40, 40) peak cyc/px 0.0219 (1/45.7) r90 px 17.9
tw 2 lev 4 shape (20, 20) peak cyc/px 0.0125 (1/80.0) r90 px 35.8
tw 3 lev 0 shape (320, 320) peak cyc/px 0.1250 (1/8.0) r90 px 2.2
tw 3 lev 1 shape (160, 160) peak cyc/px 0.0625 (1/16.0) r90 px 5.7
tw 3 lev 2 shape (80, 80) peak cyc/px 0.0312 (1/32.0) r90 px 11.3
tw 3 lev 3 shape (40, 40) peak cyc/px 0.0156 (1/64.0) r90 px 22.6
[... 7 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cat >> entries/coen-cagli-2015/pvc8.py <<'EOF'


# ---- steerable pyramid filters ---------------------------------------------------
# [data] RF_TUNING holds, per centred neuron, the pyramid parameters of the filters the
# paper's fit chose: (scale, orientation bandwidth, transition width, preferred orientation);
# "orientation bandwidth" 1, 2, 3 = pyramids with 4, 8, 16 orientations; "transition width"
# 1-4 = {0.5, 1, 2, 3} as the last input to buildSCFpyramid. pyrtools' SteerablePyramidFreq
# (is_complex=True) is the Python port of buildSCFpyramid.
# [assumed] "scale" s is the pyramid level counted from 1 at the finest band, as MATLAB's
# spyrBand indexes it (pyrtools level s - 1). With transition width 1-2 this gives peak
# frequencies near 1/8-1/11, 1/16-1/23 and 1/32-1/46 cycles/pixel for s = 2, 3, 4, the
# nearest to the paper's 1/12, 1/24 and 1/48 (Methods, Model fitting) of the readings
# s - 1 and s; the notebook prints the peak frequencies.
# [assumed] preferred orientation k = 1..4 is the pyramid band (k - 1) * (order + 1) / 4,
# i.e. 0, 45, 90, 135 deg in pyramid order (Methods: "preferred orientations of 0, 45, 90,
# or 135 degrees"); the notebook checks this mapping against the mirrored one by how well
# each predicts the small-image responses.
TWIDTH = {1: 0.5, 2: 1.0, 3: 2.0, 4: 3.0}
ORDER = {1: 3, 2: 7, 3: 15}
HEIGHT = 5
# [claim] fig2-standard-model: surround centres at 0.75 filter diameters from the RF
# centre, 0.5 and 0.9 as variants. [standard] filter diameter = twice the radius that
# holds 90% of the filter's energy (a definition the paper does not give).
SURR_DIST = (0.5, 0.75, 0.9)
N_SURR = 8


def _pyr(img, order, tw):
    import pyrtools as pt
    return pt.pyramids.SteerablePyramidFreq(img, height=HEIGHT, order=order, twidth=tw,
                                            is_complex=True).pyr_coeffs


def filter_geometry(order, tw, size=320):
    """Peak frequency (cycles/pixel) and diameter (pixels) of band 0 at each level."""
    x = np.zeros((size, size)); x[size // 2, size // 2] = 1.0
    c = _pyr(x, order, tw)
    out = {}
    for lev in range(HEIGHT):
        b = c[(lev, 0)]
        n = b.shape[0]
        F = np.abs(np.fft.fftshift(np.fft.fft2(np.real(b))))
        ky, kx = np.unravel_index(F.argmax(), F.shape)
        f = np.hypot(ky - n // 2, kx - n // 2) / n / 2 ** lev
        e = np.abs(b) ** 2
        yy, xx = np.mgrid[:n, :n]
        r = np.hypot(yy - n / 2, xx - n / 2).ravel() * 2 ** lev
        o = np.argsort(r)
        cum = np.cumsum(e.ravel()[o]) / e.sum()
        out[lev] = dict(freq=float(f), diam=float(2 * r[o][np.searchsorted(cum, 0.9)]))
    return out


def filter_outputs(images, configs, levels=range(HEIGHT)):
    """Complex quadrature outputs at the image centre and at the surround positions.

    images: [n, 320, 320] uint8; configs: iterable of (bandwidth code, transition code).
    Returns {(bw, tw, lev): dict(center=[n, nb] complex over all nb bands,
                                 surround=[n, len(SURR_DIST), 8, nb] complex)}.
    Surround positions are on a clock face (Methods, Standard normalization model), read
    by bilinear interpolation of the level's coefficient map ([standard]).
    """
    from scipy.ndimage import map_coordinates
    out = {}
    for bw, tw in configs:
        order = ORDER[bw]
        geo = filter_geometry(order, TWIDTH[tw])
        nb = order + 1
        res = {lev: (np.zeros((len(images), nb), complex),
                     np.zeros((len(images), len(SURR_DIST), N_SURR, nb), complex)) for lev in levels}
        ang = np.arange(N_SURR) * 2 * np.pi / N_SURR
        for i, im in enumerate(images):
            c = _pyr(im.astype(float) - 116.0, order, TWIDTH[tw])
            for lev in levels:
                s = 2 ** lev
                ctr = 160 / s
                ys = np.array([[ctr + dd * geo[lev]["diam"] * np.sin(a) / s for a in ang] for dd in SURR_DIST])
                xs = np.array([[ctr + dd * geo[lev]["diam"] * np.cos(a) / s for a in ang] for dd in SURR_DIST])
                for b in range(nb):
                    m = c[(lev, b)]
                    res[lev][0][i, b] = m[int(ctr), int(ctr)]
                    re = map_coordinates(m.real, [ys.ravel(), xs.ravel()], order=1)
                    imv = map_coordinates(m.imag, [ys.ravel(), xs.ravel()], order=1)
                    res[lev][1][i, :, :, b] = (re + 1j * imv).reshape(len(SURR_DIST), N_SURR)
        for lev in levels:
            out[(bw, tw, lev)] = dict(center=res[lev][0], surround=res[lev][1], geo=geo[lev])
    return out
EOF
cd $TMPDIR && . dev/bin/activate && python -c "
import sys,time,pickle; sys.path.insert(0,'entries/coen-cagli-2015')
import pvc8
d=pickle.load(open('sess01.pkl','rb'))
t=time.time(); o=pvc8.filter_outputs(d['images'][:20],[(1,2)]); print('20 imgs 1 cfg',time.time()-t)
for bw in [1,2,3]:
  for tw in [1,2,3,4]:
    g=pvc8.filter_geometry(pvc8.ORDER[bw],pvc8.TWIDTH[tw]); print(bw,tw,[(round(1/g[l]['freq'],1),round(g[l]['diam'],1)) for l in range(5)])
"
```

```
Sun Dec 13 23:09:26 UTC 2026
20 imgs 1 cfg 0.9999063014984131
1 1 [(2.7, 5.7), (4.9, 11.3), (9.4, 22.6), (17.8, 48.0), (40.0, 96.0)]
1 2 [(4.0, 4.5), (8.0, 8.9), (16.0, 17.9), (32.0, 35.8), (64.0, 71.6)]
1 3 [(5.6, 4.5), (11.4, 8.9), (22.9, 17.9), (45.7, 35.8), (80.0, 71.6)]
1 4 [(8.0, 4.5), (16.0, 11.3), (32.0, 22.6), (64.0, 45.3), (106.7, 90.5)]
2 1 [(2.7, 6.3), (4.5, 12.6), (32.0, 25.3), (29.1, 50.6), (35.6, 128.0)]
2 2 [(4.0, 4.5), (8.0, 8.9), (16.0, 17.9), (32.0, 35.8), (64.0, 71.6)]
2 3 [(5.6, 6.0), (11.4, 12.0), (22.9, 24.0), (45.7, 48.0), (80.0, 96.0)]
2 4 [(8.0, 6.3), (16.0, 14.4), (32.0, 28.8), (64.0, 57.7), (106.7, 128.0)]
3 1 [(7.4, 8.2), (4.8, 16.5), (8.9, 33.0), (16.8, 66.0), (40.0, 163.2)]
3 2 [(4.0, 6.3), (8.0, 12.6), (16.0, 25.3), (32.0, 50.6), (64.0, 101.2)]
3 3 [(5.6, 8.0), (11.4, 16.0), (22.9, 32.0), (45.7, 64.0), (80.0, 128.0)]
3 4 [(8.0, 8.9), (16.0, 20.0), (32.0, 40.0), (64.0, 81.6), (106.7, 192.0)]
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && cat > fo.py <<'EOF'
import sys,time,pickle,numpy as np
from multiprocessing import Pool
sys.path.insert(0,'entries/coen-cagli-2015')
import pvc8
d1=pickle.load(open('sess01.pkl','rb')); d8=pickle.load(open('sess08.pkl','rb'))
imgs=np.concatenate([d1['images'][:540], d8['images'][1:540:2]])  # 540 + 270 large(125px)
cfgs=set()
for s in pvc8.SESSIONS:
    d=pickle.load(open(f'sess{s:02d}.pkl','rb'))
    for r in d['rf_tuning'][d['indcent']]: cfgs.add((int(r[1]),int(r[2])))
print(sorted(cfgs), len(cfgs))
def run(c): return pvc8.filter_outputs(imgs,[c])
t=time.time()
with Pool(3) as p: res=p.map(run, sorted(cfgs))
out={}
for r in res: out.update(r)
pickle.dump(out, open('fo.pkl','wb'), protocol=4)
print(time.time()-t)
EOF
python fo.py
```

```
Exit code 1
[(0, 0), (1, 1), (1, 2), (1, 3), (1, 4), (2, 1), (2, 2), (2, 3), (2, 4), (3, 1), (3, 2), (3, 3), (3, 4)] 13
multiprocessing.pool.RemoteTraceback: 
"""
Traceback (most recent call last):
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/multiprocessing/pool.py", line 125, in worker
    result = (True, func(*args, **kwds))
                    ~~~~^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/multiprocessing/pool.py", line 48, in mapstar
    return list(map(*args))
  File "/tmp/claude-1001/fo.py", line 12, in run
    def run(c): return pvc8.filter_outputs(imgs,[c])
                       ~~~~~~~~~~~~~~~~~~~^^^^^^^^^^
  File "entries/coen-cagli-2015/pvc8.py", line 287, in filter_outputs
    order = ORDER[bw]
            ~~~~~^^^^
KeyError: 0
"""

The above exception was the direct cause of the following exception:
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python -c "
import pickle,numpy as np, collections
tot=collections.Counter()
for s in range(1,11):
  d=pickle.load(open(f'sess{s:02d}.pkl','rb')); rt=d['rf_tuning'][d['indcent']]
  z=(rt==0).any(1); print(s, z.sum(), rt[z][:3].tolist(), 'Pnat nonnan for zero-tuning:', (~np.isnan(d['p_homog'][d['indcent']][z][:, :540])).sum())
  for r in rt: tot[tuple(r.astype(int))]+=0; tot['scale%d'%r[0]]+=1; tot['bw%d'%r[1]]+=1; tot['tw%d'%r[2]]+=1; tot['o%d'%r[3]]+=1
print({k:v for k,v in tot.items() if isinstance(k,str)})
"
```

```
1 1 [[0.0, 0.0, 0.0, 0.0]] Pnat nonnan for zero-tuning: 0
2 0 [] Pnat nonnan for zero-tuning: 0
3 2 [[0.0, 0.0, 0.0, 0.0], [0.0, 0.0, 0.0, 0.0]] Pnat nonnan for zero-tuning: 0
4 2 [[0.0, 0.0, 0.0, 0.0], [0.0, 0.0, 0.0, 0.0]] Pnat nonnan for zero-tuning: 0
5 3 [[0.0, 0.0, 0.0, 0.0], [0.0, 0.0, 0.0, 0.0], [0.0, 0.0, 0.0, 0.0]] Pnat nonnan for zero-tuning: 0
6 1 [[0.0, 0.0, 0.0, 0.0]] Pnat nonnan for zero-tuning: 0
7 0 [] Pnat nonnan for zero-tuning: 0
8 21 [[0.0, 0.0, 0.0, 0.0], [0.0, 0.0, 0.0, 0.0], [0.0, 0.0, 0.0, 0.0]] Pnat nonnan for zero-tuning: 0
9 14 [[0.0, 0.0, 0.0, 0.0], [0.0, 0.0, 0.0, 0.0], [0.0, 0.0, 0.0, 0.0]] Pnat nonnan for zero-tuning: 0
10 2 [[0.0, 0.0, 0.0, 0.0], [0.0, 0.0, 0.0, 0.0]] Pnat nonnan for zero-tuning: 0
{'scale3': 192, 'bw1': 243, 'tw4': 186, 'o1': 151, 'bw3': 56, 'o3': 70, 'bw2': 47, 'tw3': 86, 'o2': 62, 'scale4': 126, 'tw2': 45, 'scale2': 28, 'o4': 63, 'tw1': 29, 'scale0': 46, 'bw0': 46, 'tw0': 46, 'o0': 46}
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && sed -i 's/for r in d\[.rf_tuning.\]\[d\[.indcent.\]\]: cfgs.add/for r in d["rf_tuning"][d["indcent"]]:\n        if r[1]>0: cfgs.add/' fo.py && sed -n 8,11p fo.py && python fo.py
```

```
for s in pvc8.SESSIONS:
    d=pickle.load(open(f'sess{s:02d}.pkl','rb'))
    for r in d["rf_tuning"][d["indcent"]]:
        if r[1]>0: cfgs.add((int(r[1]),int(r[2])))
[(1, 1), (1, 2), (1, 3), (1, 4), (2, 1), (2, 2), (2, 3), (2, 4), (3, 1), (3, 2), (3, 3), (3, 4)] 12
151.36944675445557
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cat >> entries/coen-cagli-2015/pvc8.py <<'EOF'


def neuron_energies(fo, tuning, animal, mirror=False, level_offset=1, dist=1):
    """E_RF, E_k, E_s and the surround drive for the 270 small and 270 large images.

    fo: filter_outputs over [the 540 natural images of sessions 01-07, then the 270 large
    images of sessions 08-10 (125 px window)]. tuning: the neuron's RF_TUNING row.
    [paper] Standard normalization model: E_RF is the quadrature energy (square root of the
    sum of squares of the pair) of the RF filter; E_k pools four pairs at 0, 45, 90, 135 deg
    at the RF; E_s pools 8 pairs on a clock face, all at the orientation that dominates the
    image inside the RF. [paper] Supplementary Fig. 1 text: pools are L2 norms ("square
    root of the sum of squared filter outputs"). [claim] fig2-standard-model: the dominant
    orientation is the one of the four with the largest quadrature energy at the RF. [paper]
    Fig. 3 legend: surround drive is the root mean square of the surround filter outputs.
    """
    s, bw, tw, o = (int(v) for v in tuning)
    lev = s - level_offset
    f = fo[(bw, tw, lev)]
    nb = ORDER[bw] + 1
    b4 = np.arange(4) * nb // 4
    k = (o - 1) if not mirror else (-(o - 1)) % 4
    rows_small = np.arange(0, N_NAT, 2)
    rows_large = np.arange(1, N_NAT, 2) if animal != 3 else N_NAT + np.arange(270)
    out = {}
    for name, rows in (("small", rows_small), ("large", rows_large)):
        c = np.abs(f["center"][rows][:, b4])          # [img, 4]
        dom = c.argmax(1)
        sur = np.abs(f["surround"][rows, dist][:, :, b4])  # [img, 8, 4]
        sur_dom = sur[np.arange(len(rows)), :, dom]        # [img, 8]
        out[name] = dict(E_rf=c[:, k], E_k=np.sqrt((c ** 2).sum(1)),
                         E_s=np.sqrt((sur_dom ** 2).sum(1)),
                         drive=np.sqrt((sur_dom ** 2).mean(1)), dom=dom)
    return out
EOF
cd $TMPDIR && . dev/bin/activate && cat > orichk.py <<'EOF'
import sys,pickle,numpy as np
from scipy import stats
sys.path.insert(0,'entries/coen-cagli-2015')
import pvc8
fo=pickle.load(open('fo.pkl','rb'))
res={}
for s in pvc8.SESSIONS:
    d=pickle.load(open(f'sess{s:02d}.pkl','rb'))
    ic=np.where(d['indcent'] & (d['rf_tuning'][:,1]>0))[0]
    R,S=pvc8.rates(d,ic); ms=R[:,0:540:2].mean(-1)
    for j,n in enumerate(ic):
        for mir in [False,True]:
            for lo in [1,0,2]:
                tu=d['rf_tuning'][n]
                if tu[0]-lo<0 or tu[0]-lo>4: continue
                e=pvc8.neuron_energies(fo,tu,d['animal'],mirror=mir,level_offset=lo)
                r=stats.spearmanr(e['small']['E_rf'],ms[j]).statistic
                res.setdefault((mir,lo),[]).append(r)
for k,v in res.items(): print(k, len(v), np.nanmean(v), np.nanmedian(v))
EOF
python orichk.py
```

```
(False, 1) 346 0.22318896110085681 0.23102796817180482
(False, 0) 346 0.19578109008291406 0.20326191303191163
(False, 2) 346 0.1790284139622155 0.18792622337084247
(True, 1) 346 0.16344912173981724 0.16538508709348249
(True, 0) 346 0.1497456380244393 0.15674954047710768
(True, 2) 346 0.1217384535562615 0.10497138503984318
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cat >> entries/coen-cagli-2015/pvc8.py <<'EOF'


# ---- normalization models ----------------------------------------------------------
# [paper] Standard normalization model, eq. (1): R = alpha (E_RF / (sigma + beta E_k +
# gamma E_s))^n. Flexible model: E_s multiplied by a gate, 1 when the image's probability
# of homogeneity exceeds 0.5 and 0 otherwise. [paper] Model fitting: maximum likelihood with
# Gaussian spike-count variability whose variance scales with the mean, which "amounts to
# minimizing the sum of squared errors between the predicted and measured responses,
# weighted by the inverse variances"; the variances are taken from the measured mean
# counts, so the scale factor of the variance cancels from the fit. [standard] a mean
# count of 0 is given the variance of one spike in 20 trials (FLOOR), and parameters are
# fitted in log space from a fixed grid of starts.
FLOOR = 1.0 / 20


def _predict(p, X, kind):
    a, s, b, g, n = np.exp(p[0]), np.exp(p[1]), np.exp(p[2]), np.exp(p[3]), np.exp(p[4])
    Erf, Ek, Es, gate = X
    if kind == "center":
        return a * Erf ** n
    if kind == "nosurround":
        g = 0.0
    return a * (Erf / (s + b * Ek + g * gate * Es)) ** n


def _fit(X, m, kind, starts):
    from scipy.optimize import least_squares
    w = 1.0 / np.sqrt(np.maximum(m, FLOOR) / 20)
    best = None
    for p0 in starts:
        r = least_squares(lambda p: (m - _predict(p, X, kind)) * w, p0, method="trf",
                          x_scale=1.0, max_nfev=400)
        if best is None or r.cost < best.cost:
            best = r
    return best.x, best.cost


def _starts(m):
    lm = np.log(max(m.mean(), 1e-2))
    return [np.array([lm, 0.0, 0.0, g, n]) for g in (-2.0, 0.0) for n in (0.0, 0.7)]


def model_data(e, ms, ml, ps, pl, pairs):
    """Stack small and large images of `pairs` into model inputs.

    e: neuron_energies output; ms, ml: mean counts per trial for small and large images;
    ps, pl: probabilities of homogeneity (small, large). Returns (X, m, pair index).
    """
    Erf = np.concatenate([e["small"]["E_rf"][pairs], e["large"]["E_rf"][pairs]])
    sc = np.median(Erf) if np.median(Erf) > 0 else 1.0  # [standard] scaling, absorbed by sigma
    Ek = np.concatenate([e["small"]["E_k"][pairs], e["large"]["E_k"][pairs]]) / sc
    Es = np.concatenate([e["small"]["E_s"][pairs], e["large"]["E_s"][pairs]]) / sc
    P = np.concatenate([ps[pairs], pl[pairs]])
    m = np.concatenate([ms[pairs], ml[pairs]])
    pid = np.concatenate([np.arange(len(pairs)), np.arange(len(pairs))])
    large = np.concatenate([np.zeros(len(pairs), bool), np.ones(len(pairs), bool)])
    return (Erf / sc, Ek, Es, P), m, pid, large


def cross_validate(X, m, pid, large, kinds, gates, fano):
    """Leave-one-pair-out cross-validation (Methods, Model comparison).

    kinds: {name: (model kind, gate key)}; gates: {gate key: gate array}. For every held-out
    pair the parameters are refit on the other pairs (filters fixed, as in the paper), and
    the held-out responses are scored by the normalized log-likelihood ratio
    (L - L_null) / (L_oracle - L_null), with L_null from the training-set mean.
    Returns, per model, arrays over held-out pairs of the squared-error terms needed for
    every reading: [claim] fig2-standard-model readings (a)/(b) variance factor (fitted
    Fano factor `fano`, or 1), (c)/(d) oracle without or with the sampling error of the
    mean, (e)/(f) scoring the held-out large image only, or both images.
    """
    Erf, Ek, Es, P = X
    npair = pid.max() + 1
    var1 = np.maximum(m, FLOOR) / 20       # variance of the trial mean with factor 1
    full = {}
    for name, (kind, gk) in kinds.items():
        Xk = (Erf, Ek, Es, gates[gk])
        full[name] = _fit(Xk, m, kind, _starts(m))
    out = {name: dict(se_model=np.zeros((npair, 2)), se_null=np.zeros((npair, 2))) for name in kinds}
    for j in range(npair):
        tr = pid != j
        te = ~tr
        mnull = m[tr].mean()
        for name, (kind, gk) in kinds.items():
            Xk = (Erf, Ek, Es, gates[gk])
            Xtr = tuple(x[tr] for x in Xk)
            p, _ = _fit(Xtr, m[tr], kind, [full[name][0]])
            mu = _predict(p, tuple(x[te] for x in Xk), kind)
            order = np.argsort(large[te])  # small first, then large
            out[name]["se_model"][j] = ((m[te] - mu) ** 2 / var1[te])[order]
            out[name]["se_null"][j] = ((m[te] - mnull) ** 2 / var1[te])[order]
    for name in kinds:
        out[name]["params"] = np.exp(full[name][0])
        out[name]["cost_full"] = full[name][1]
    out["fano"] = fano
    return out


def prediction_quality(cv, name, fano=1.0, oracle="plain", score="large", average="pairs"):
    """Prediction quality from cross_validate output under one reading.

    Log-likelihood terms are -se / (2 * fano); the oracle has se 0 ("plain") or the
    expected sampling error of the mean, 1 per response in units of its variance
    ("sampling"). average "pairs": mean over held-out pairs of the per-pair ratio (the
    claim's reading); "pooled": ratio of the summed terms (a variant).
    """
    cols = [1] if score == "large" else [0, 1]
    sm = cv[name]["se_model"][:, cols].sum(1)
    sn = cv[name]["se_null"][:, cols].sum(1)
    Lm, Ln = -sm / (2 * fano), -sn / (2 * fano)
    Lo = np.zeros_like(Lm) if oracle == "plain" else -0.5 * len(cols) * np.ones_like(Lm)
    if average == "pairs":
        with np.errstate(divide="ignore", invalid="ignore"):
            q = (Lm - Ln) / (Lo - Ln)
        return float(np.nanmean(q[np.isfinite(q)]))
    return float((Lm.sum() - Ln.sum()) / (Lo.sum() - Ln.sum()))
EOF
echo ok
```

```
ok
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && cat > mtest.py <<'EOF'
import sys,pickle,numpy as np,time
sys.path.insert(0,'entries/coen-cagli-2015')
import pvc8
fo=pickle.load(open('fo.pkl','rb'))
d=pickle.load(open('sess02.pkl','rb'))
ic=np.where(d['indcent'] & (d['rf_tuning'][:,1]>0))[0]
R,S=pvc8.rates(d,ic)
resp=pvc8.responsive(R,S,'spont','pooled')
C=d['resp'][ic].astype(float)
t0=time.time()
for j in range(6):
    n=ic[j]; P=d['p_homog'][n]
    ps,pl=P[0:540:2],P[1:540:2]
    pairs=np.where(resp[j] & np.isfinite(ps) & np.isfinite(pl))[0]
    ms,ml=C[j,0:540:2].mean(-1),C[j,1:540:2].mean(-1)
    vs=np.concatenate([C[j,0:540:2][pairs].var(-1,ddof=1),C[j,1:540:2][pairs].var(-1,ddof=1)])
    mm=np.concatenate([ms[pairs],ml[pairs]]); fano=vs.sum()/mm.sum()
    e=pvc8.neuron_energies(fo,d['rf_tuning'][n],d['animal'])
    X,m,pid,large=pvc8.model_data(e,ms,ml,ps,pl,pairs)
    gates={'std':np.ones_like(X[3]),'flex':(X[3]>0.5).astype(float)}
    t=time.time()
    cv=pvc8.cross_validate(X,m,pid,large,{'standard':('standard','std'),'flexible':('standard','flex'),'nosurr':('nosurround','std'),'center':('center','std')},gates,fano)
    pq={k:[round(pvc8.prediction_quality(cv,k,fano=f,oracle=o,score=sc,average=a),2) for f in [fano,1] for o in ['plain','sampling'] for sc in ['large','both'] for a in ['pairs','pooled']] for k in ['standard','flexible','nosurr','center']}
    print(len(pairs), 'fano %.2f'%fano, 'time %.1f'%(time.time()-t), 'hom frac %.2f'%(pl[pairs]>0.5).mean())
    for k,v in pq.items(): print('  ',k,v)
print(time.time()-t0)
EOF
python mtest.py
```

```
/tmp/claude-1001/dev/lib/python3.13/site-packages/scipy/optimize/_lsq/trf.py:527: RuntimeWarning: overflow encountered in dot
  cost_new = 0.5 * np.dot(f_new, f_new)
entries/coen-cagli-2015/pvc8.py:361: RuntimeWarning: overflow encountered in power
  return a * Erf ** n
entries/coen-cagli-2015/pvc8.py:424: RuntimeWarning: Mean of empty slice
  mnull = m[tr].mean()
/tmp/claude-1001/dev/lib/python3.13/site-packages/numpy/_core/_methods.py:142: RuntimeWarning: invalid value encountered in scalar divide
  ret = ret.dtype.type(ret / rcount)
entries/coen-cagli-2015/pvc8.py:456: RuntimeWarning: Mean of empty slice
  return float(np.nanmean(q[np.isfinite(q)]))
232 fano 1.11 time 2.0 hom frac 0.91
   standard [-26.24, 0.15, -1.25, 0.15, 0.89, 0.17, -0.88, 0.17, -26.24, 0.15, -1.25, 0.15, -1.54, 0.17, 3.73, 0.17]
   flexible [-24.9, 0.14, -1.24, 0.14, 0.88, 0.16, -0.97, 0.16, -24.9, 0.14, -1.24, 0.14, -1.58, 0.16, 4.17, 0.16]
   nosurr [-17.06, 0.13, -1.09, 0.12, 0.7, 0.15, -1.29, 0.14, -17.06, 0.13, -1.09, 0.12, -1.41, 0.14, 4.72, 0.14]
   center [-17.06, 0.13, -1.09, 0.12, 0.7, 0.15, -1.29, 0.14, -17.06, 0.13, -1.09, 0.12, -1.41, 0.14, 4.72, 0.14]
176 fano 1.12 time 1.5 hom frac 0.96
   standard [-45.99, 0.52, -1.55, 0.39, 0.16, 0.55, 0.68, 0.43, -45.99, 0.52, -1.55, 0.39, -5.62, 0.55, -1.06, 0.42]
   flexible [-47.68, 0.52, -1.6, 0.39, 0.1, 0.55, 0.51, 0.42, -47.68, 0.52, -1.6, 0.39, -5.36, 0.55, -1.12, 0.41]
   nosurr [-45.99, 0.52, -1.55, 0.39, 0.16, 0.55, 0.68, 0.43, -45.99, 0.52, -1.55, 0.39, -5.62, 0.55, -1.06, 0.42]
   center [-69.72, 0.5, -1.91, 0.37, -0.39, 0.53, 2.98, 0.4, -69.72, 0.5, -1.91, 0.37, -4.89, 0.52, -1.24, 0.4]
[... 22 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python -c "
import pickle,numpy as np
for s in [1,2,8,10]:
  d=pickle.load(open(f'sess{s:02d}.pkl','rb')); P=d['p_homog'][d['indcent']][:, :540]
  ps=P[:,0::2]; pl=P[:,1::2]; ok=np.isfinite(ps)
  print(s,'small: frac>0.5 %.2f near0/1(0.1) %.2f'%((ps[ok]>0.5).mean(), ((ps[ok]<0.1)|(ps[ok]>0.9)).mean()), 'large: frac>0.5 %.2f near %.2f'%((pl[ok]>0.5).mean(), ((pl[ok]<0.1)|(pl[ok]>0.9)).mean()), 'corr', np.corrcoef(ps[ok],pl[ok])[0,1], 'small<.25 %.2f'%(ps[ok]<.25).mean(), 'small<.25&large>=.5 %.2f'%((ps[ok]<.25)&(pl[ok]>=.5)).mean())
"
```

```
1 small: frac>0.5 0.72 near0/1(0.1) 0.82 large: frac>0.5 0.91 near 0.86 corr 0.3589062824654093 small<.25 0.24 small<.25&large>=.5 0.19
2 small: frac>0.5 0.67 near0/1(0.1) 0.83 large: frac>0.5 0.89 near 0.87 corr 0.3516814348972112 small<.25 0.30 small<.25&large>=.5 0.23
8 small: frac>0.5 0.48 near0/1(0.1) 0.80 large: frac>0.5 0.80 near 0.78 corr 0.22590686225528064 small<.25 0.47 small<.25&large>=.5 0.35
10 small: frac>0.5 0.68 near0/1(0.1) 0.83 large: frac>0.5 0.90 near 0.87 corr 0.345339672723541 small<.25 0.28 small<.25&large>=.5 0.22
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && cat > hom.py <<'EOF'
import sys,pickle,numpy as np
sys.path.insert(0,'entries/coen-cagli-2015')
import pvc8
for rule in ['paper','script']:
  for sd in ['spont','resp']:
    H=[];T=[]; nh=[];nt=[]
    for s in pvc8.SESSIONS:
        d=pickle.load(open(f'sess{s:02d}.pkl','rb'))
        ic=np.where(d['indcent'] & (d['rf_tuning'][:,1]>0))[0]
        R,S=pvc8.rates(d,ic); ok=pvc8.responsive(R,S,sd,'pooled'); MR=pvc8.mr_matrix(R,'drop')
        P=d['p_homog'][ic]; ps,pl=P[:,0:540:2],P[:,1:540:2]
        for j in range(len(ic)):
            if ok[j].sum()<4: continue
            v=ok[j]&np.isfinite(pl[j])&np.isfinite(MR[j])
            if rule=='paper': h=v&(pl[j]>0.5); t=v&(pl[j]<=0.5)
            else: h=v&(ps[j]<.25)&(pl[j]>=.5); t=v&(ps[j]<.25)&(pl[j]<.5)
            if h.sum()>0 and t.sum()>0:
                H.append(pvc8.gmean(MR[j][h])); T.append(pvc8.gmean(MR[j][t])); nh.append(h.sum()); nt.append(t.sum())
    H=np.array(H);T=np.array(T)
    print(rule, sd, len(H), 'hom %.3f het %.3f'%(pvc8.gmean(H),pvc8.gmean(T)), 'median n hom/het', np.median(nh), np.median(nt))
EOF
python hom.py
```

```
paper spont 219 hom 0.707 het 0.658 median n hom/het 84.0 6.0
paper resp 186 hom 0.719 het 0.688 median n hom/het 56.0 4.0
script spont 175 hom 0.652 het 0.686 median n hom/het 6.0 4.0
script resp 126 hom 0.659 het 0.725 median n hom/het 6.0 3.0
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && sed -i "s/for rule in \['paper','script'\]/for rule in ['smallP','smallP_inv','largeP_inv']/; s/if rule=='paper': h=v&(pl\[j\]>0.5); t=v&(pl\[j\]<=0.5)/if rule=='smallP': h=v\&np.isfinite(ps[j])\&(ps[j]>0.5); t=v\&np.isfinite(ps[j])\&(ps[j]<=0.5)\n            elif rule=='smallP_inv': h=v\&(ps[j]<=0.5); t=v\&(ps[j]>0.5)\n            elif rule=='largeP_inv': h=v\&(pl[j]<=0.5); t=v\&(pl[j]>0.5)/" hom.py && python hom.py
```

```
smallP spont 239 hom 0.669 het 0.650 median n hom/het 39.0 12.0
smallP resp 197 hom 0.694 het 0.686 median n hom/het 30.0 8.0
smallP_inv spont 239 hom 0.650 het 0.669 median n hom/het 12.0 39.0
smallP_inv resp 197 hom 0.686 het 0.694 median n hom/het 8.0 30.0
largeP_inv spont 219 hom 0.658 het 0.707 median n hom/het 6.0 84.0
largeP_inv resp 186 hom 0.688 het 0.719 median n hom/het 4.0 56.0
Shell cwd was reset to
```

**Agent calls Bash**

```bash
date -u; grep -n "def cross_validate" -A 45 entries/coen-cagli-2015/pvc8.py | head -5
```

```
Sun Dec 13 23:16:44 UTC 2026
401:def cross_validate(X, m, pid, large, kinds, gates, fano):
402-    """Leave-one-pair-out cross-validation (Methods, Model comparison).
403-
404-    kinds: {name: (model kind, gate key)}; gates: {gate key: gate array}. For every held-out
405-    pair the parameters are refit on the other pairs (filters fixed, as in the paper), and
```

**Agent calls Bash**

```bash
cd entries/coen-cagli-2015 && python3 - <<'EOF'
src=open('pvc8.py').read()
i=src.index('def model_data(')
j=src.index('def prediction_quality(')
new='''def surround_variants(fo, tuning, animal, rows, dist=1):
    """E_s for the surround variants (1)-(4) of Supplementary Fig. 1 [paper, Supplementary
    Fig. 1 text]: (1) RF orientation and spatial frequency, fixed across images; (2) RF
    orientation, 3 spatial frequencies; (3) RF spatial frequency, 4 orientations; (4) 4
    orientations and 3 spatial frequencies; each an L2 pool over 8 positions.
    [assumed] the 3 spatial frequencies are the RF's pyramid level and its two neighbours,
    each read at 0.75 of its own filter diameter.
    """
    s, bw, tw, o = (int(v) for v in tuning)
    lev = s - 1
    nb = ORDER[bw] + 1
    b4 = np.arange(4) * nb // 4
    k = o - 1
    out = {}
    def pool(levs, bands):
        acc = 0.0
        for L in levs:
            sur = np.abs(fo[(bw, tw, L)]["surround"][rows, dist][:, :, b4[bands]])
            acc = acc + (sur ** 2).sum((1, 2))
        return np.sqrt(acc)
    levs3 = [L for L in (lev - 1, lev, lev + 1) if 0 <= L < HEIGHT]
    out["v1"] = pool([lev], [k])
    out["v2"] = pool(levs3, [k])
    out["v3"] = pool([lev], [0, 1, 2, 3])
    out["v4"] = pool(levs3, [0, 1, 2, 3])
    return out


def cross_validate(models, m, pid, large):
    """Leave-one-pair-out cross-validation (Methods, Model comparison).

    models: {name: (model kind, X)} with X = (E_RF, E_k, E_s, gate) over the stacked small
    and large responses. For every held-out pair the parameters are refit on the other
    pairs (filters fixed, as in the paper), and the held-out responses are scored by the
    normalized log-likelihood ratio (L - L_null) / (L_oracle - L_null), with L_null from the
    training-set mean (see prediction_quality). Returns, per model, the squared-error terms
    over held-out pairs [pair, (small, large)] in units of the factor-1 variance, the full
    fit's parameters and its cost (half the weighted sum of squares).
    """
    npair = pid.max() + 1
    var1 = np.maximum(m, FLOOR) / 20       # variance of the trial mean with factor 1
    out = {}
    for name, (kind, X) in models.items():
        p_full, cost = _fit(X, m, kind, _starts(m))
        se_m = np.zeros((npair, 2)); se_n = np.zeros((npair, 2))
        for j in range(npair):
            tr = pid != j
            te = ~tr
            p, _ = _fit(tuple(x[tr] for x in X), m[tr], kind, [p_full])
            mu = _predict(p, tuple(x[te] for x in X), kind)
            order = np.argsort(large[te])  # small first, then large
            se_m[j] = ((m[te] - mu) ** 2 / var1[te])[order]
            se_n[j] = ((m[te] - m[tr].mean()) ** 2 / var1[te])[order]
        out[name] = dict(se_model=se_m, se_null=se_n, params=np.exp(p_full), cost=cost,
                         pred_full=_predict(p_full, X, kind))
    return out


'''
open('pvc8.py','w').write(src[:i]+new+src[j:])
EOF
grep -n "def " pvc8.py
```

```
33:def url(name):
37:def read_mat(session):
44:def load_session(session, keep_images=False, psth_bin=10):
89:def size_idx(session):
106:def rates(d, neurons):
113:def responsive(R, S, sd="spont", spont="pooled"):
136:def mr_matrix(R, zero="drop"):
157:def gmean(x):
163:def boot_ci_gmean(x, rng, n=10000, level=0.68):
172:def _t(x):
176:def boot_paired_t(diff, rng, n=25000, alternative="less", chunk=5000):
199:def _welch(a, b):
203:def boot_unpaired_t(a, b, rng, n=25000, chunk=5000):
219:def seed(paper_key, claim_id, k=0):
249:def _pyr(img, order, tw):
255:def filter_geometry(order, tw, size=320):
275:def filter_outputs(images, configs, levels=range(HEIGHT)):
311:def neuron_energies(fo, tuning, animal, mirror=False, level_offset=1, dist=1):
357:def _predict(p, X, kind):
367:def _fit(X, m, kind, starts):
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
cat >> pvc8.py <<'EOF'


def image_rows(animal):
    """Rows of the filter_outputs image stack for the 270 small and 270 large images."""
    small = np.arange(0, N_NAT, 2)
    large = np.arange(1, N_NAT, 2) if animal != 3 else N_NAT + np.arange(270)
    return small, large


_FO = None  # filter outputs, set by run_models and inherited by forked workers


def fit_neuron(job):
    """Fit and cross-validate every model of one neuron.

    job: dict(tuning, animal, ms, ml (mean counts per trial for the 270 small and large
    images), ps, pl (probabilities of homogeneity), pairs (image indices used), gate_shuffle,
    gate_bern (random gates over the stacked responses), variants (bool: also run the
    surround variants and distances of Supplementary Fig. 1 and the claim's distance
    variants)).
    Models: standard, flexible (gate P > 0.5 [paper, Flexible normalization model]),
    nosurround (gamma = 0) and center (numerator only) [claim sel-126-modulated,
    supp-fig1-center-model], random gates [claim supp-fig3-random-gating], the probability
    itself as gate [claim supp-fig2a-probabilities-bimodal].
    """
    fo = _FO
    pairs = job["pairs"]
    small, large_rows = image_rows(job["animal"])
    out = {}
    for di, dname in ((1, ""), (0, "_d0.5"), (2, "_d0.9")):
        if dname and not job["variants"]:
            continue
        e = neuron_energies(fo, job["tuning"], job["animal"], dist=di)
        Erf = np.concatenate([e["small"]["E_rf"][pairs], e["large"]["E_rf"][pairs]])
        sc = np.median(Erf) if np.median(Erf) > 0 else 1.0  # [standard] scale, absorbed by sigma
        Ek = np.concatenate([e["small"]["E_k"][pairs], e["large"]["E_k"][pairs]]) / sc
        Es = np.concatenate([e["small"]["E_s"][pairs], e["large"]["E_s"][pairs]]) / sc
        Erf = Erf / sc
        P = np.concatenate([job["ps"][pairs], job["pl"][pairs]])
        m = np.concatenate([job["ms"][pairs], job["ml"][pairs]])
        pid = np.concatenate([np.arange(len(pairs))] * 2)
        lg = np.concatenate([np.zeros(len(pairs), bool), np.ones(len(pairs), bool)])
        one = np.ones_like(P)
        flex = (P > 0.5).astype(float)
        models = {"standard" + dname: ("standard", (Erf, Ek, Es, one)),
                  "flexible" + dname: ("standard", (Erf, Ek, Es, flex))}
        if not dname:
            models.update({
                "nosurround": ("nosurround", (Erf, Ek, Es, one)),
                "center": ("center", (Erf, Ek, Es, one)),
                "random_shuffle": ("standard", (Erf, Ek, Es, job["gate_shuffle"])),
                "random_bern": ("standard", (Erf, Ek, Es, job["gate_bern"])),
                "prob": ("standard", (Erf, Ek, Es, P)),
            })
            if job["variants"]:
                rows = np.concatenate([small[pairs], large_rows[pairs]])
                sv = surround_variants(fo, job["tuning"], job["animal"], rows, dist=di)
                for v, Ev in sv.items():
                    models["standard_" + v] = ("standard", (Erf, Ek, Ev / sc, one))
                    models["flexible_" + v] = ("standard", (Erf, Ek, Ev / sc, flex))
        out.update(cross_validate(models, m, pid, lg))
        if not dname:
            out["_m"] = m
            out["_drive_large"] = e["large"]["drive"]
    return out


def run_models(fo, jobs, processes=3):
    """Run fit_neuron over jobs in forked worker processes (each limited to one BLAS thread)."""
    import multiprocessing as mp
    global _FO
    _FO = fo
    ctx = mp.get_context("fork")
    with ctx.Pool(processes) as pool:
        return pool.map(fit_neuron, jobs, chunksize=1)
EOF
cd $TMPDIR && . dev/bin/activate && cat > mt2.py <<'EOF'
import os; os.environ['OPENBLAS_NUM_THREADS']='1'; os.environ['OMP_NUM_THREADS']='1'
import sys,pickle,numpy as np,time
sys.path.insert(0,'entries/coen-cagli-2015')
import pvc8
fo=pickle.load(open('fo.pkl','rb'))
d=pickle.load(open('sess02.pkl','rb'))
ic=np.where(d['indcent'] & (d['rf_tuning'][:,1]>0))[0]
R,S=pvc8.rates(d,ic); resp=pvc8.responsive(R,S,'spont','pooled')
C=d['resp'][ic].astype(float); rng=np.random.default_rng(0)
jobs=[]
for j in range(6):
    n=ic[j]; P=d['p_homog'][n]; ps,pl=P[0:540:2],P[1:540:2]
    pairs=np.where(resp[j]&np.isfinite(ps)&np.isfinite(pl))[0]
    if len(pairs)<4: continue
    flex=(np.concatenate([ps[pairs],pl[pairs]])>0.5).astype(float)
    jobs.append(dict(tuning=d['rf_tuning'][n],animal=2,ms=C[j,0:540:2].mean(-1),ml=C[j,1:540:2].mean(-1),ps=ps,pl=pl,pairs=pairs,gate_shuffle=rng.permutation(flex),gate_bern=(rng.random(len(flex))<0.5).astype(float),variants=True))
t=time.time(); res=pvc8.run_models(fo,jobs,3); print('time',time.time()-t, 'pairs', [len(j['pairs']) for j in jobs])
for r in res:
    print({k:round(pvc8.prediction_quality(r,k,average='pooled'),2) for k in r if not k.startswith('_')})
EOF
python mt2.py
```

```
entries/coen-cagli-2015/pvc8.py:361: RuntimeWarning: overflow encountered in power
  return a * Erf ** n
entries/coen-cagli-2015/pvc8.py:361: RuntimeWarning: overflow encountered in power
  return a * Erf ** n
/tmp/claude-1001/dev/lib/python3.13/site-packages/scipy/optimize/_lsq/trf.py:527: RuntimeWarning: overflow encountered in dot
  cost_new = 0.5 * np.dot(f_new, f_new)
entries/coen-cagli-2015/pvc8.py:358: RuntimeWarning: overflow encountered in exp
  a, s, b, g, n = np.exp(p[0]), np.exp(p[1]), np.exp(p[2]), np.exp(p[3]), np.exp(p[4])
entries/coen-cagli-2015/pvc8.py:364: RuntimeWarning: invalid value encountered in multiply
  return a * (Erf / (s + b * Ek + g * gate * Es)) ** n
entries/coen-cagli-2015/pvc8.py:364: RuntimeWarning: overflow encountered in multiply
  return a * (Erf / (s + b * Ek + g * gate * Es)) ** n
time 14.34393048286438 pairs [232, 176, 212, 96, 36]
{'standard': 0.15, 'flexible': 0.14, 'nosurround': 0.13, 'center': 0.13, 'random_shuffle': 0.14, 'random_bern': 0.12, 'prob': 0.15, 'standard_v1': 0.13, 'flexible_v1': 0.12, 'standard_v2': 0.13, 'flexible_v2': 0.12, 'standard_v3': 0.14, 'flexible_v3': 0.13, 'standard_v4': 0.16, 'flexible_v4': 0.14, 'standard_d0.5': 0.15, 'flexible_d0.5': 0.14, 'standard_d0.9': 0.15, 'flexible_d0.9': 0.14}
{'standard': 0.52, 'flexible': 0.52, 'nosurround': 0.52, 'center': 0.5, 'random_shuffle': 0.52, 'random_bern': 0.53, 'prob': 0.52, 'standard_v1': 0.52, 'flexible_v1': 0.52, 'standard_v2': 0.52, 'flexible_v2': 0.52, 'standard_v3': 0.52, 'flexible_v3': 0.52, 'standard_v4': 0.52, 'flexible_v4': 0.51, 'standard_d0.5': 0.52, 'flexible_d0.5': 0.52, 'standard_d0.9': 0.52, 'flexible_d0.9': 0.52}
{'standard': 0.51, 'flexible': 0.51, 'nosurround': 0.51, 'center': 0.51, 'random_shuffle': 0.51, 'random_bern': 0.51, 'prob': 0.51, 'standard_v1': 0.51, 'flexible_v1': 0.51, 'standard_v2': 0.51, 'flexible_v2': 0.52, 'standard_v3': 0.51, 'flexible_v3': 0.51, 'standard_v4': 0.57, 'flexible_v4': 0.55, 'standard_d0.5': 0.51, 'flexible_
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/coen-cagli-2015 && python3 - <<'EOF'
src=open('pvc8.py').read()
src=src.replace('''def _predict(p, X, kind):
    a, s, b, g, n = np.exp(p[0]), np.exp(p[1]), np.exp(p[2]), np.exp(p[3]), np.exp(p[4])
    Erf, Ek, Es, gate = X
    if kind == "center":
        return a * Erf ** n
    if kind == "nosurround":
        g = 0.0
    return a * (Erf / (s + b * Ek + g * gate * Es)) ** n''','''def _predict(p, X, kind):
    with np.errstate(over="ignore", invalid="ignore", divide="ignore"):
        a, s, b, g, n = (np.exp(np.clip(v, -50, 50)) for v in p)
        Erf, Ek, Es, gate = X
        if kind == "center":
            mu = a * Erf ** n
        else:
            if kind == "nosurround":
                g = 0.0
            mu = a * (Erf / (s + b * Ek + g * gate * Es)) ** n
    return np.nan_to_num(mu, nan=1e6, posinf=1e6)''')
open('pvc8.py','w').write(src)
EOF
date -u
```

```
Sun Dec 13 23:18:14 UTC 2026
```

**Agent calls Bash**

```bash
python3 - <<'EOF'
src=open('pvc8.py').read()
src=src.replace('''                "random_shuffle": ("standard", (Erf, Ek, Es, job["gate_shuffle"])),
                "random_bern": ("standard", (Erf, Ek, Es, job["gate_bern"])),
                "prob": ("standard", (Erf, Ek, Es, P)),
            })''','''                "prob": ("standard", (Erf, Ek, Es, P)),
            })
            for k, (gs, gb) in enumerate(job["gates_random"]):
                models[f"random_shuffle_s{k}"] = ("standard", (Erf, Ek, Es, gs))
                models[f"random_bern_s{k}"] = ("standard", (Erf, Ek, Es, gb))''')
src=src.replace('''    images), ps, pl (probabilities of homogeneity), pairs (image indices used), gate_shuffle,
    gate_bern (random gates over the stacked responses), variants''','''    images), ps, pl (probabilities of homogeneity), pairs (image indices used), gates_random
    (one (shuffled, Bernoulli) pair of random gates over the stacked responses per seed:
    the claim's seed and the seed plus 1000 to 4000), variants''')
open('pvc8.py','w').write(src)
EOF
cd $TMPDIR && . dev/bin/activate && cat > full.py <<'EOF'
import os; os.environ['OPENBLAS_NUM_THREADS']='1'; os.environ['OMP_NUM_THREADS']='1'
import sys,pickle,numpy as np,time
sys.path.insert(0,'entries/coen-cagli-2015')
import pvc8
fo=pickle.load(open('fo.pkl','rb'))
sd=sys.argv[1]; variants = sd=='spont'
rngs=[np.random.default_rng(pvc8.seed('coen-cagli-2015','supp-fig3-random-gating')+k) for k in (0,1000,2000,3000,4000)]
jobs=[];meta=[]
for s in pvc8.SESSIONS:
    d=pickle.load(open(f'sess{s:02d}.pkl','rb'))
    ic=np.where(d['indcent'])[0]
    R,S=pvc8.rates(d,ic); resp=pvc8.responsive(R,S,sd,'pooled')
    C=d['resp'][ic].astype(float)
    for j,n in enumerate(ic):
        if resp[j].sum()<4 or d['rf_tuning'][n,1]==0: continue
        P=d['p_homog'][n]; ps,pl=P[0:540:2],P[1:540:2]
        pairs=np.where(resp[j]&np.isfinite(ps)&np.isfinite(pl))[0]
        if len(pairs)<4: continue
        flex=(np.concatenate([ps[pairs],pl[pairs]])>0.5).astype(float)
        jobs.append(dict(tuning=d['rf_tuning'][n],animal=d['animal'],ms=C[j,0:540:2].mean(-1),ml=C[j,1:540:2].mean(-1),ps=ps,pl=pl,pairs=pairs,
            gates_random=[(r.permutation(flex),(r.random(len(flex))<0.5).astype(float)) for r in rngs],variants=variants))
        meta.append((s,n))
print(len(jobs))
t=time.time(); res=pvc8.run_models(fo,jobs,3); print('time',time.time()-t)
pickle.dump((meta,jobs,res),open(f'models_{sd}.pkl','wb'))
EOF
(time python full.py spont) 2>&1 | grep -v Warn | tail -5
```

```
time 928.4266743659973

real	15m29.234s
user	46m24.787s
sys	0m0.587s
Shell cwd was reset to
```

**Agent calls Bash**

```bash
date -u; cd $TMPDIR && . dev/bin/activate && cat > insp.py <<'EOF'
import sys,pickle,numpy as np
sys.path.insert(0,'entries/coen-cagli-2015')
import pvc8
meta,jobs,res=pickle.load(open('models_spont.pkl','rb'))
print(len(res))
pq=lambda r,k,**kw: pvc8.prediction_quality(r,k,**kw)
fanos=[]
for j,r in zip(jobs,res):
    pass
for kw in [dict(average='pairs'),dict(average='pooled'),dict(average='pooled',score='both'),dict(average='pooled',oracle='sampling'),dict(average='pooled',oracle='sampling',score='both')]:
    A={k:np.array([pq(r,k,**kw) for r in res]) for k in ['standard','flexible','nosurround','center','prob','random_shuffle_s0','random_bern_s0']}
    sel=np.maximum(A['standard'],A['flexible'])>A['nosurround']
    print(kw, 'n sel',sel.sum(), {k:(round(np.nanmean(v),3), round(np.nanmean(v[sel]),3)) for k,v in A.items()})
EOF
python insp.py
```

```
Sun Dec 13 23:34:03 UTC 2026
271
{'average': 'pairs'} n sel 112 {'standard': (np.float64(-5.312703079867194e+25), np.float64(-179.174)), 'flexible': (np.float64(-4.401607484033007e+25), np.float64(-35828770171473.43)), 'nosurround': (np.float64(-2.6155134812065986e+25), np.float64(-185.887)), 'center': (np.float64(-9.566188754098974e+24), np.float64(-179.05)), 'prob': (np.float64(-3.7570884989494546e+25), np.float64(-183.758)), 'random_shuffle_s0': (np.float64(-2.2161552519834835e+25), np.float64(-8570822.001)), 'random_bern_s0': (np.float64(-2.6155367004117357e+25), np.float64(-182.563))}
{'average': 'pooled'} n sel 197 {'standard': (np.float64(0.396), np.float64(0.402)), 'flexible': (np.float64(-266201800697.21), np.float64(-366196385730.813)), 'nosurround': (np.float64(0.379), np.float64(0.377)), 'center': (np.float64(0.377), np.float64(0.383)), 'prob': (np.float64(0.395), np.float64(0.407)), 'random_shuffle_s0': (np.float64(-379565.937), np.float64(-522144.147)), 'random_bern_s0': (np.float64(0.369), np.float64(0.368))}
{'average': 'pooled', 'score': 'both'} n sel 194 {'standard': (np.float64(0.246), np.float64(0.262)), 'flexible': (np.float64(-493389409190.027), np.float64(-689219226239.75)), 'nosurround': (np.float64(0.213), np.float64(0.212)), 'center': (np.float64(0.211), np.float64(0.22)), 'prob': (np.float64(0.249), np.float64(0.271)), 'random_shuffle_s0': (np.float64(-361237.495), np.float64(-504615.345)), 'random_bern_s0': (np.float64(0.208), np.float64(0.211))}
{'average': 'pooled', 'oracle': 'sampling'} n sel 197 {'standard': (np.float64(0.435), np.float64(0.44)), 'flexible': (np.float64(-277852179060.684), np.float64(-382223048352.662)), 'nosurround': (np.float64(0.416), np.float64(0.411)), 'center': (np.float64(0.414), np.float64(0.419)), 'prob': (np.float64(0.432), np.float64(0.445)), 'random_shuffle_s0': (np.float64(-406524.422), np.float64(-559229.185)), 'random_bern_s0': (np.float64(0.4), np.float64(0.395))}
{'average': 'pooled', 'oracle': 'sampl
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python -c "
import sys,pickle,numpy as np
sys.path.insert(0,'entries/coen-cagli-2015')
import pvc8
meta,jobs,res=pickle.load(open('models_spont.pkl','rb'))
v=np.array([pvc8.prediction_quality(r,'flexible',average='pooled') for r in res])
o=np.argsort(v)[:8]
for i in o:
  r=res[i]; print(round(v[i],2), len(jobs[i]['pairs']), 'std params',np.round(r['standard']['params'],3), 'flex', np.round(r['flexible']['params'],3), 'max se', r['flexible']['se_model'].max())
print((v<-1).sum(), (v<0).sum())
"
```

```
-72140687989049.06 11 std params [1.50022880e+04 0.00000000e+00 0.00000000e+00 4.71642968e+05
 7.70000000e-01] flex [55.198 22.781  0.    92.142  0.945] max se 1.892547297987706e+16
-0.4 16 std params [6.27908000e+02 0.00000000e+00 0.00000000e+00 6.41061243e+18
 1.53000000e-01] flex [1.57400e+00 0.00000e+00 1.58569e+02 3.35374e+02 1.18000e-01] max se 54.20247663813806
-0.2 8 std params [2.29867000e+02 0.00000000e+00 2.94067060e+10 2.21717804e+11
 1.91000000e-01] flex [3.488000e+00 9.319700e+01 0.000000e+00 1.246852e+03 1.400000e-01] max se 98.33851148532155
-0.06 6 std params [5.08000000e+00 2.00000000e-03 5.00000000e-03 9.52553619e+05
 7.50000000e-02] flex [2.78200e+00 0.00000e+00 1.31954e+02 4.99918e+02 7.00000e-02] max se 5.94778516467492
-0.02 17 std params [1.224 0.616 0.886 0.828 0.   ] flex [1.224 0.412 0.301 0.4   0.   ] max se 12.488335896667229
-0.0 18 std params [2.76900000e+00 0.00000000e+00 3.34876922e+08 0.00000000e+00
 9.10000000e-02] flex [1.4140000e+00 1.5625790e+03 0.0000000e+00 1.2495813e+04 1.1400000e-01] max se 25.310444244515484
0.0 45 std params [4.39500000e+00 7.92350588e+16 0.00000000e+00 0.00000000e+00
 6.00000000e-03] flex [4.64700000e+00 7.76515091e+20 2.00000000e-03 0.00000000e+00
 6.00000000e-03] max se 33.44195312913526
0.02 8 std params [6.88850000e+01 0.00000000e+00 0.00000000e+00 1.79366455e+06
 2.61000000e-01] flex [6.88850000e+01 0.00000000e+00 0.00000000e+00 1.79366455e+06
 2.61000000e-01] max se 56.89125405240586
1 6
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd entries/coen-cagli-2015 && python3 - <<'EOF'
src=open('pvc8.py').read()
old='''        r = least_squares(lambda p: (m - _predict(p, X, kind)) * w, p0, method="trf",
                          x_scale=1.0, max_nfev=400)'''
new='''        r = least_squares(lambda p: (m - _predict(p, X, kind)) * w, np.clip(p0, LB, UB),
                          bounds=(LB, UB), method="trf", x_scale=1.0, max_nfev=400)'''
assert old in src
src=src.replace(old,new)
src=src.replace('''FLOOR = 1.0 / 20
''','''FLOOR = 1.0 / 20
# [standard] bounds on the log parameters (alpha, sigma, beta, gamma, n), with the energies
# scaled to the neuron's median E_RF: sigma 0.01-100, beta and gamma 1e-4 to 1e4, n 0.05-6.
# Without a floor on sigma, a fit with sigma = beta = 0 predicts unbounded responses when
# the gate removes the surround term (one neuron gave a prediction quality of -7e13).
LB = np.log([1e-8, 1e-2, 1e-4, 1e-4, 0.05])
UB = np.log([1e8, 1e2, 1e4, 1e4, 6.0])
''')
open('pvc8.py','w').write(src)
EOF
cd $TMPDIR && . dev/bin/activate && python -c "
import sys,pickle,numpy as np
sys.path.insert(0,'entries/coen-cagli-2015')
import pvc8
meta,jobs,res=pickle.load(open('models_spont.pkl','rb'))
fo=pickle.load(open('fo.pkl','rb')); pvc8._FO=fo
v=np.array([pvc8.prediction_quality(r,'flexible',average='pooled') for r in res])
for i in np.argsort(v)[:3]:
  jb=dict(jobs[i]); jb['variants']=False
  r=pvc8.fit_neuron(jb)
  print({k:round(pvc8.prediction_quality(r,k,average='pooled'),3) for k in ['standard','flexible','nosurround','center']}, {k:round(pvc8.prediction_quality(res[i],k,average='pooled'),3) for k in ['standard','flexible','nosurround','center']})
"
```

```
{'standard': 0.427, 'flexible': -8912092037.965, 'nosurround': 0.351, 'center': 0.387} {'standard': 0.421, 'flexible': -72140687989049.06, 'nosurround': 0.312, 'center': 0.324}
{'standard': 0.063, 'flexible': -0.369, 'nosurround': 0.096, 'center': 0.132} {'standard': 0.023, 'flexible': -0.403, 'nosurround': 0.054, 'center': 0.113}
{'standard': -0.08, 'flexible': -0.128, 'nosurround': -0.005, 'center': -1.159} {'standard': -0.073, 'flexible': -0.198, 'nosurround': -0.06, 'center': -1.26}
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd entries/coen-cagli-2015 && python3 - <<'EOF'
src=open('pvc8.py').read()
old='''        se_m = np.zeros((npair, 2)); se_n = np.zeros((npair, 2))'''
new='''        se_m = np.zeros((npair, 2)); se_n = np.zeros((npair, 2))
        blowup = 0'''
src=src.replace(old,new)
old='''            mu = _predict(p, tuple(x[te] for x in X), kind)
'''
new='''            mu = _predict(p, tuple(x[te] for x in X), kind)
            blowup += int((mu > 10 * m.max()).any())
'''
src=src.replace(old,new)
old='''        out[name] = dict(se_model=se_m, se_null=se_n, params=np.exp(p_full), cost=cost,'''
new='''        # a held-out prediction above 10 times the neuron's largest mean count marks the
        # model's cross-validation as failed ([standard]; reported, and left out of means)
        out[name] = dict(se_model=se_m, se_null=se_n, params=np.exp(p_full), cost=cost,
                         failed=blowup > 0,'''
src=src.replace(old,new)
open('pvc8.py','w').write(src)
EOF
grep -n "failed" pvc8.py | head; date -u
```

```
449:        # model's cross-validation as failed ([standard]; reported, and left out of means)
451:                         failed=blowup > 0,
Sun Dec 13 23:34:45 UTC 2026
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python -c "
import fsspec, zipfile
f=fsspec.open('https://crcnsarchive.s3-us-west-2.amazonaws.com/pvc-8/kohn_data.zip',block_size=2**20).open()
z=zipfile.ZipFile(f)
for i in z.infolist(): print(i.filename, i.file_size, i.CRC, i.date_time)
"; python -c "
import fsspec,zlib
for s in [1]:
  b=fsspec.open(f'https://crcnsarchive.s3-us-west-2.amazonaws.com/pvc-8/live/data/{s:02d}.mat').open().read(); print(s, zlib.crc32(b), len(b))
"
```

```
kohn_data/01.mat 25054085 1073474889 (2015, 10, 27, 10, 43, 2)
kohn_data/02.mat 37090433 3035907811 (2015, 10, 27, 10, 43, 0)
kohn_data/03.mat 40734348 141076091 (2015, 10, 27, 10, 43, 0)
kohn_data/04.mat 30563266 2980338106 (2015, 10, 27, 10, 43, 2)
kohn_data/05.mat 32575368 1798297135 (2015, 10, 27, 10, 43, 4)
kohn_data/06.mat 35583670 3634345812 (2015, 10, 27, 10, 43, 6)
kohn_data/07.mat 38271622 1818477715 (2015, 10, 27, 10, 43, 4)
kohn_data/08.mat 27053856 1778408910 (2015, 11, 3, 14, 40, 58)
kohn_data/09.mat 27495754 3847565810 (2015, 11, 3, 14, 41, 16)
kohn_data/10.mat 24426299 844118832 (2015, 11, 3, 14, 41, 30)
kohn_data/Conditions.rtf 33559 3622019304 (2015, 10, 27, 10, 46, 32)
kohn_data/main_LoadAndParse.m 3949 3036173049 (2015, 11, 7, 14, 11, 22)
kohn_data/README.txt 3986 1706169665 (2015, 10, 27, 10, 43, 2)
1 1073474889 25054085
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd entries/coen-cagli-2015 && python3 - <<'EOF'
src=open('pvc8.py').read()
old='''def read_mat(session):
    """Stream one session's .mat file into memory and load it."""
    with fsspec.open(url(f"data/{session:02d}.mat"), block_size=2**22) as f:
        buf = f.read()
    return sio.loadmat(io.BytesIO(buf))
'''
new='''def read_mat(session):
    """Stream one session's .mat file into memory; return it loaded, with its MD5 and CRC-32."""
    import hashlib
    with fsspec.open(url(f"data/{session:02d}.mat"), block_size=2**22) as f:
        buf = f.read()
    return sio.loadmat(io.BytesIO(buf)), hashlib.md5(buf).hexdigest(), zlib.crc32(buf)


def checksums():
    """The data set's checksums.md5 as {path: md5}."""
    with fsspec.open(url("checksums.md5"), "rt") as f:
        return {ln.split()[1]: ln.split()[0] for ln in f if ln.strip()}


def zip_listing():
    """Members of pvc-8/kohn_data.zip with size and CRC-32, read in place over range requests."""
    import zipfile
    with fsspec.open(BASE.replace("live/", "kohn_data.zip"), block_size=2**20) as f:
        return {i.filename: (i.file_size, i.CRC) for i in zipfile.ZipFile(f).infolist()}
'''
src=src.replace(old,new)
src=src.replace('''    m = read_mat(session)
    rt = m["resp_train"]''','''    m, md5, crc = read_mat(session)
    rt = m["resp_train"]''')
src=src.replace('''    out = dict(session=session, animal=ANIMAL[session], T_stim=T,''','''    out = dict(session=session, animal=ANIMAL[session], md5=md5, crc32=crc, T_stim=T,''')
src=src.replace('''    if keep_images:
        out["images"] = np.stack(list(m["images"][0])).astype(np.uint8)''','''    imgs = np.stack(list(m["images"][0])).astype(np.uint8)
    out["image_hash"] = [zlib.crc32(x.tobytes()) for x in imgs]
    if keep_images:
        out["images"] = imgs''')
open('pvc8.py','w').write(src)
EOF
grep -n "image_hash\|md5" pvc8.py | head
```

```
42:    return sio.loadmat(io.BytesIO(buf)), hashlib.md5(buf).hexdigest(), zlib.crc32(buf)
46:    """The data set's checksums.md5 as {path: md5}."""
47:    with fsspec.open(url("checksums.md5"), "rt") as f:
69:    m, md5, crc = read_mat(session)
81:    out = dict(session=session, animal=ANIMAL[session], md5=md5, crc32=crc, T_stim=T, T_blank=full.shape[-1] - T,
86:    out["image_hash"] = [zlib.crc32(x.tobytes()) for x in imgs]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python -c "
import sys,pickle,numpy as np
sys.path.insert(0,'entries/coen-cagli-2015')
import pvc8
d=pickle.load(open('sess08.pkl','rb')); im=d['images'].astype(float)-116
si=pvc8.size_idx(8); sf=pvc8.SF_IDX
for k in range(4):
  a=im[si[1,0,6,k]][136:185,136:185].ravel()
  c=[np.corrcoef(a, im[sf[1,kk,3]][136:185,136:185].ravel())[0,1] for kk in range(4)]
  c2=[np.corrcoef(a, im[sf[p,k,3]][136:185,136:185].ravel())[0,1] for p in range(4)]
  print(k, np.round(c,2), 'phase', np.round(c2,2))
print(pvc8.SF_CPD)
"
```

```
0 [ 0.86  0.29 -0.18  0.28] phase [ 0.    0.86 -0.   -0.86]
1 [ 0.26  0.83  0.26 -0.25] phase [-0.    0.83  0.   -0.83]
2 [-0.18  0.29  0.86  0.28] phase [ 0.    0.86 -0.   -0.86]
3 [ 0.26 -0.25  0.26  0.83] phase [ 0.    0.83 -0.   -0.83]
[0.25       0.4061262  0.65975396 1.07177346 1.74110113 2.82842712
 4.59479342 7.46426393]
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cat >> entries/coen-cagli-2015/pvc8.py <<'EOF'


def grating_sets(Rm, session):
    """Mean responses [n, 956] to the three grating sets of a session, in the canonical layout:
    sf [n, phase, ori(4), sf(8)], ori [n, phase, ori(16)], size [n, phase, cat(2), size(7), ori(4)]."""
    return dict(sf=Rm[:, SF_IDX], ori=Rm[:, ORI_IDX], size=Rm[:, size_idx(session)])


def grating_mr(G, reading="a", phase="mean"):
    """MR for the preferred grating [claim fig1b-grating-correlation].

    The preferred orientation and spatial frequency are those of the largest phase-averaged
    response in the spatial-frequency set (1 deg gratings; as main_LoadAndParse.m finds them).
    reading "a": small = that 1 deg grating, large = the 6.25 deg size-set grating at the
    preferred orientation (1 cyc/deg); "b43" / "b71": small = the size-set grating of 43 px
    (0.89 deg) or 71 px (1.48 deg), large = the 6.25 deg one, both at the preferred orientation.
    phase "mean": responses averaged over the 4 phases; "best": the phase with the largest
    small-grating response. Returns (MR, small response, large response).
    """
    n = G["sf"].shape[0]
    sfm = G["sf"].mean(1).reshape(n, -1)
    k = sfm.argmax(1)
    o, f = np.unravel_index(k, (4, 8))
    ii = np.arange(n)
    if reading == "a":
        small = G["sf"][ii, :, o, f]          # [n, phase]
    else:
        small = G["size"][ii, :, 0, 2 if reading == "b43" else 3, o]
    large = G["size"][ii, :, 0, 6, o]
    if phase == "mean":
        s, l = small.mean(1), large.mean(1)
    else:
        p = small.argmax(1)
        s, l = small[ii, p], large[ii, p]
    with np.errstate(divide="ignore", invalid="ignore"):
        return l / s, s, l


def f1_f0(G):
    """F1/F0 over the 4 phases of the sf-set grating with the largest phase-averaged response
    [paper, Supplementary Fig. 6 legend]. The phases are in 90 deg steps (the notebook shows
    it), so the first harmonic is |sum_k r_k exp(-i pi k / 2)| / 2 and F0 the mean."""
    n = G["sf"].shape[0]
    sfm = G["sf"].mean(1).reshape(n, -1)
    o, f = np.unravel_index(sfm.argmax(1), (4, 8))
    r = G["sf"][np.arange(n), :, o, f]
    f1 = np.abs((r * np.exp(-1j * np.pi * np.arange(4) / 2)).sum(1)) / 2
    with np.errstate(divide="ignore", invalid="ignore"):
        return f1 / r.mean(1)
EOF
date -u
```

```
Sun Dec 13 23:35:50 UTC 2026
```

**Agent calls Write**

```json
{
 "file_path": "/tmp/claude-1001/build_nb.py",
 "content": "import nbformat as nbf, sys\n\ncells = []\n\n\ndef md(s, tags=()):\n    c = nbf.v4.new_markdown_cell(s.strip(\"\\n\"))\n    if tags:\n        c.metadata[\"tags\"] = list(tags)\n    cells.append(c)\n\n\ndef code(s, tags=()):\n    c = nbf.v4.new_code_cell(s.strip(\"\\n\"))\n    if tags:\n        c.metadata[\"tags\"] = list(tags)\n    cells.append(c)\n\n\nmd(r'''\n# Coen-Cagli, Kohn & Schwartz (2015) on CRCNS pvc-8\n\nPaper: R. Coen-Cagli, A. Kohn, O. Schwartz, \"Flexible gating of contextual influences in natural\nvision\", *Nature Neuroscience* 18, 1648-1655 (2015), doi:10.1038/nn.4128. The claims file\n(`claims/coen-cagli-2015.yaml`) was written from the accepted author manuscript (PMC4624479), its\nSupplementary Information and reporting checklist.\n\nData set: CRCNS pvc-8, \"Multi-electrode recordings of anesthetized macaque V1 responses to static\nnatural images and gratings\" (Kohn & Coen-Cagli 2015), doi:10.6080/K0SB43P8, read anonymously from\nthe public bucket `crcnsarchive` (`pvc-8/live/data/01.mat` to `10.mat`), streamed into memory.\n\nVersion: CRCNS data sets are not versioned, so the version is recorded as `unversioned`. The files\nread are the ten session files under `pvc-8/live/data/`, the only published copy of the data\nbesides `pvc-8/kohn_data.zip`; the cell below checks that each streamed file has the MD5 listed\nin the data set's `checksums.md5` and the size and CRC-32 of the same member of `kohn_data.zip`\n(dated October and November 2015, the paper's year), so both copies are the same deposit and\npinning `live/` loses nothing. The MD5 sums of the files read:\n\n| file | MD5 |\n|---|---|\n| data/01.mat | da2639f93a1ac778e8ff6e0747e67853 |\n| data/02.mat | 3af25f9d950d9445d9b6534b05b8b49f |\n| data/03.mat | afae73b9c4e5b76aedee7ae1dfbead9b |\n| data/04.mat | 1f259117eea6ecce1362cbcbc88f6f3c |\n| data/05.mat | 5e550dae6c31749701bb16e1acc5d97f |\n| data/06.mat | 2a6469f275a07caf3c48c95bd11fb6eb |\n| data/07.mat | 6720448e0c5ff1b1cd62095b1cd847f7 |\n| data/08.mat | 2b31ed913332f5a2607b41ec1d00d887 |\n| data/09.mat | 908148cac60e634e331cd5de6caeed6f |\n| data/10.mat | e632c5e92f650240036b1d1920548a5a |\n\nThe data set's own script, `pvc-8/live/matlab_script/main_LoadAndParse.m`, is read for the\nstimulus layout; the helper `pvc8.py` says where each parameter comes from.\n\n| Claim | Tested here |\n|---|---|\n| fig1-mean-mr | tested |\n| fig1b-grating-correlation | tested |\n| fig1c-nmr | tested |\n| fig1c-significant-weaker | tested |\n| sel-126-modulated | tested |\n| fig2-standard-model | tested |\n| fig3a-surround-drive | tested |\n| fig6a-homogeneous-more-suppressive | tested |\n| fig6b-per-neuron | tested |\n| homogeneity-beats-drive | tested |\n| fig3b-drive-within-class | tested |\n| fig5b-flexible-better | tested |\n| fig5b-balanced-tertile | tested |\n| fig7d-same-image-across-neurons | tested |\n| fig7e-per-image | tested |\n| fig7c-example-image | blocked: the example image's index is not given and Figure 7a is not in the text read |\n| supp-table1-robustness | tested in part: the single-unit row needs waveform SNR, which the files lack; the gratings-filter row is supp-fig7 |\n| supp-fig7-grating-filters | blocked: needs the MGSM retrained on an outside image database that is not pinned |\n| supp-fig1-center-model | tested (main model and surround variants 1 to 4; variants 5 to 7 not run) |\n| supp-fig3-random-gating | tested |\n| supp-fig2a-probabilities-bimodal | tested |\n| supp-fig2c-continuous-gating | blocked: the added experiment is not in the data set |\n| supp-fig5-noise-and-scrambling | blocked: the added experiment is not in the data set |\n| supp-fig6-phase-insensitive | tested |\n| supp-modeling-heuristic | blocked: an analytic computation on no data, whose exponents are equations lost from the text |\n''')\n\ncode(r'''\nimport os\nos.environ.setdefault(\"OPENBLAS_NUM_THREADS\", \"1\")\nos.environ.setdefault(\"OMP_NUM_THREADS\", \"1\")\nos.environ.setdefault(\"MKL_NUM_THREADS\", \"1\")\nimport time, resource, warnings\nimport numpy as np\nfrom scipy import stats\nimport pvc8\n\nwarnings.filterwarnings(\"ignore\", category=RuntimeWarning)\nPAPER = \"coen-cagli-2015\"\nT0 = time.time()\n\ndef rng_for(claim, k=0):\n    return np.random.default_rng(pvc8.seed(PAPER, claim, k))\n\ndef fmt_ci(ci):\n    return f\"[{ci[0]:.3f}, {ci[1]:.3f}]\"\n''')\n\ncode(r'''\n# Stream the ten sessions; keep the images of one session per stimulus set (01 and 08).\nck = pvc8.checksums()\nzl = pvc8.zip_listing()\nD = {}\nfor s in pvc8.SESSIONS:\n    d = pvc8.load_session(s, keep_images=s in (1, 8))\n    D[s] = d\n    zsize, zcrc = zl[f\"kohn_data/{s:02d}.mat\"]\n    print(f\"session {s:02d}: md5 {d['md5']} matches checksums.md5: {d['md5'] == ck[f'data/{s:02d}.mat']}; \"\n          f\"CRC-32 equals kohn_data.zip member: {d['crc32'] == zcrc}\")\nprint(f\"loaded in {time.time() - T0:.0f} s; peak memory {resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6:.1f} GB\")\n''')\n\nmd(r'''\n## Data check\n\nWhat the files hold, against the data set's description and the paper. Each check is printed;\nthe problems found have cells of their own, tagged `finding-...`, after this one.\n''')\n\ncode(r'''\nprint(\"session animal channels INDCENT tuning>0 stim trials ms_on ms_blank  large_px  RF_SPATIAL\")\nfor s, d in D.items():\n    ic = d[\"indcent\"]\n    tun = ic & (d[\"rf_tuning\"][:, 1] > 0)\n    imgs = D[1 if d[\"animal\"] != 3 else 8][\"images\"]\n    large = (np.abs(imgs[1:540:2].astype(int) - 116) > 0).any(0)\n    xs = np.where(large.any(0))[0]\n    print(f\"{s:7d} {d['animal']:6d} {len(ic):8d} {ic.sum():7d} {tun.sum():8d} {d['resp'].shape[1]:4d} \"\n          f\"{d['resp'].shape[2]:6d} {d['T_stim']:5d} {d['T_blank']:8d} {xs.max() - xs.min() + 1:9d}  \"\n          f\"{'NaN' if np.isnan(d['rf_spatial'][ic]).all() else 'present'}\")\nsmall = (np.abs(D[1][\"images\"][0:540:2].astype(int) - 116) > 0).any(0)\nxs = np.where(small.any(0))[0]\nprint(\"small window diameter (px):\", xs.max() - xs.min() + 1, \"; paper: 50 px = 1.04 deg\")\nprint(\"spike arrays hold 0/1 per ms:\", all(d[\"psth\"].max() <= d[\"resp\"].shape[2] * 10 for d in D.values()))\nn_cent = sum(d[\"indcent\"].sum() for d in D.values())\nprint(\"centred neurons (INDCENT) in all sessions:\", n_cent)\n# Natural images are the same in every session; gratings too (pixel hashes).\nh1, h8 = D[1][\"image_hash\"], D[8][\"image_hash\"]\nfor s, d in D.items():\n    ref = h1 if d[\"animal\"] != 3 else h8\n    print(f\"session {s:02d}: images identical to session {1 if d['animal'] != 3 else 8:02d}: \"\n          f\"{d['image_hash'] == ref}\", end=\"; \")\nprint()\nprint(\"small natural images identical between animals 1-2 and 3:\", h1[0:540:2] == h8[0:540:2])\nprint(\"spatial-frequency and orientation grating sets identical between animals:\", h1[540:732] == h8[540:732])\n''', tags=[\"sanity\"])\n\ncode(r'''\n# Grating layout: orientation and phase indices of the sets agree (pixel correlation of the\n# central 1 deg of the 6.25 deg size-set grating with the 1 deg, 1.07 cyc/deg sf-set gratings),\n# and the 4 phases are in 90 deg steps.\nim = D[8][\"images\"].astype(float) - 116\nsi8 = pvc8.size_idx(8)\nc = slice(136, 185)\nfor k in range(4):\n    a = im[si8[1, 0, 6, k]][c, c].ravel()\n    co = [np.corrcoef(a, im[pvc8.SF_IDX[1, kk, 3]][c, c].ravel())[0, 1] for kk in range(4)]\n    cp = [np.corrcoef(a, im[pvc8.SF_IDX[p, k, 3]][c, c].ravel())[0, 1] for p in range(4)]\n    print(f\"size-set orientation {k}: corr with sf-set orientations {np.round(co, 2)}; with phases of the same orientation {np.round(cp, 2)}\")\nprint(\"grating spatial frequencies (cyc/deg):\", np.round(pvc8.SF_CPD, 2), \"; sizes (px):\", pvc8.SIZE_PX)\n''', tags=[\"sanity\"])\n\ncode(r'''\n# Clock check: spikes and stimulus share a clock. Per session, the trial-summed PSTH of the\n# centred neurons in 10 ms bins from onset; and a cross-validated contrast: for each neuron the\n# 20 small natural images with the largest response on odd trials versus the 20 smallest, and\n# the difference of their responses on even trials, by bin. The contrast must be ~0 in the\n# first bins (before the response latency) and peak inside the 50-150 ms window.\nprint(\"bins (ms from onset):\", [f\"{10 * b}-{10 * b + 10}\" for b in range(0, 20, 2)])\nfor s, d in D.items():\n    ic = np.where(d[\"indcent\"])[0]\n    ps = d[\"psth\"][ic][:, 0:540:2].astype(float)        # [n, 270, bins], summed over trials\n    # odd/even trials: recompute counts from resp is not possible per bin, so split images instead:\n    # rank images on the 50-150 ms count of odd trials, evaluate the PSTH (all trials) of\n    # held-out ranking is approximated by ranking on half the images' pairs.\n    r_odd = d[\"resp\"][ic][:, 0:540:2, 1::2].sum(-1)\n    best = np.argsort(-r_odd, 1)[:, :20]\n    worst = np.argsort(r_odd, 1)[:, :20]\n    ii = np.arange(len(ic))[:, None]\n    diff = (ps[ii, best].mean(1) - ps[ii, worst].mean(1)).mean(0) / 20 / 0.01  # spikes/s per neuron\n    pop = ps.mean((0, 1)) / 20 / 0.01\n    print(f\"session {s:02d} population rate (sp/s): {np.round(pop[:20:2], 1)}\")\n    print(f\"           best-worst contrast (sp/s): {np.round(diff[:20:2], 1)}\")\n''', tags=[\"sanity\"])\n\nmd(r'''\nThe contrast above ranks images on odd trials but measures them on all trials, so it is not fully\ncross-validated; the cell below repeats it on the 50-150 ms counts, ranked on odd trials and\nmeasured on even trials, and contrasts that window with the 0-40 ms window, where no stimulus\nresponse is expected.\n''')\n\ncode(r'''\nfor s, d in D.items():\n    ic = np.where(d[\"indcent\"])[0]\n    r = d[\"resp\"][ic][:, 0:540:2].astype(float)          # 50-150 ms counts\n    ps = d[\"psth\"][ic][:, 0:540:2].astype(float)\n    early = ps[..., :4].sum(-1)                          # 0-40 ms, summed over trials\n    odd, even = r[..., 1::2].sum(-1), r[..., 0::2].sum(-1)\n    best = np.argsort(-odd, 1)[:, :20]; worst = np.argsort(odd, 1)[:, :20]\n    ii = np.arange(len(ic))[:, None]\n    c_win = (even[ii, best] - even[ii, worst]).mean() / 10 / 0.1\n    c_early = (early[ii, best] - early[ii, worst]).mean() / 20 / 0.04\n    print(f\"session {s:02d}: best-worst on even trials, 50-150 ms {c_win:6.1f} sp/s; 0-40 ms {c_early:5.1f} sp/s\")\n''', tags=[\"sanity\"])\n\nmd(r'''\n### Findings about the data\n''')\n\ncode(r'''\n# finding-size-order: in sessions 01-07 the 224 size-tuning gratings are stored in another order\n# than in sessions 08-10, the order main_LoadAndParse.m assumes ([4 phases, 2 categories,\n# 7 sizes, 4 orientations]). Compare the image at each position.\nh1, h8 = np.array(D[1][\"image_hash\"]), np.array(D[8][\"image_hash\"])\nblk = slice(732, 956)\nprint(\"size-set images equal position by position, session 01 vs 08:\", (h1[blk] == h8[blk]).sum(), \"of 224\")\nprint(\"same set of images:\", sorted(h1[blk]) == sorted(h8[blk]))\nk = np.arange(224).reshape((2, 7, 4, 4), order=\"F\").transpose(2, 0, 1, 3).ravel(order=\"F\")\nprint(\"session 01 equals session 08 once read as [2 categories, 7 sizes, 4 phases, 4 orientations]:\",\n      (h1[732 + k] == h8[blk]).all())\next = lambda x: (lambda c: c.max() - c.min() + 1)(np.where((np.abs(x.astype(int) - 116) > 2).any(0))[0])\nprint(\"diameters (px) of the first 8 size-set images, session 01:\", [ext(D[1]['images'][i]) for i in range(732, 740)])\nprint(\"                                               session 08:\", [ext(D[8]['images'][i]) for i in range(732, 740)])\n''', tags=[\"finding-size-order\"])\n\ncode(r'''\n# finding-large-window: the large natural images of animal 3 (sessions 08-10) are windowed to\n# 125 px, not the 150 px (3.1 deg) the paper gives.\nu = (np.abs(D[8][\"images\"][1:540:2].astype(int) - 116) > 0).any(0)\nxs = np.where(u.any(0))[0]\nprint(\"sessions 08-10 large images, diameter of the union of non-gray pixels:\", xs.max() - xs.min() + 1,\n      \"px =\", round((xs.max() - xs.min() + 1) / pvc8.PX_PER_DEG, 2), \"deg; paper: 150 px, 3.1 deg\")\n''', tags=[\"finding-large-window\"])\n\ncode(r'''\n# finding-timing: stimulus and blank durations in the files against the paper (100 ms, 200 ms).\nfor s, d in D.items():\n    print(f\"session {s:02d}: resp_train {d['T_stim']} ms, resp_train_blk {d['T_blank']} ms\")\n''', tags=[\"finding-timing\"])\n\ncode(r'''\n# finding-tuning-zeros: centred neurons whose RF_TUNING is all zeros (the description says\n# NaN for non-centred neurons only) and whose P_HOMOG is all NaN.\nfor s, d in D.items():\n    ic = np.where(d[\"indcent\"])[0]\n    z = (d[\"rf_tuning\"][ic] == 0).all(1)\n    print(f\"session {s:02d}: centred {len(ic):3d}, RF_TUNING all zero {z.sum():3d}, \"\n          f\"of these with any P_HOMOG value: {(~np.isnan(d['p_homog'][ic][z][:, :540])).any(1).sum()}\")\n''', tags=[\"finding-tuning-zeros\"])\n\ncode(r'''\n# finding-phomog-nan: P_HOMOG is NaN for many natural images of centred, tuned neurons; the\n# description does not say why. Small and large of a pair share the pattern. Compare with the\n# Methods' response criterion under both SD readings.\ntot = agree = {}\nrows = []\nfor sd in (\"spont\", \"resp\"):\n    a = n = nn = 0\n    for s, d in D.items():\n        ic = np.where(d[\"indcent\"] & (d[\"rf_tuning\"][:, 1] > 0))[0]\n        R, S = pvc8.rates(d, ic)\n        ok = pvc8.responsive(R, S, sd, \"pooled\")\n        fin = np.isfinite(d[\"p_homog\"][ic][:, 0:540:2])\n        a += (ok == fin).sum(); n += ok.size; nn += fin.sum()\n    rows.append((sd, a / n, nn, n))\nfor sd, ag, nn, n in rows:\n    print(f\"response criterion with the {sd} SD: agrees with the non-NaN pattern for {ag:.1%} of {n} neuron-image pairs\")\nprint(f\"non-NaN pairs: {rows[0][2]} of {rows[0][3]} ({rows[0][2] / rows[0][3]:.1%})\")\nsame = all((np.isnan(d[\"p_homog\"][d[\"indcent\"]][:, 0:540:2]) == np.isnan(d[\"p_homog\"][d[\"indcent\"]][:, 1:540:2])).all() for d in D.values())\nprint(\"small and large image of each pair NaN together:\", same)\n''', tags=[\"finding-phomog-nan\"])\n\nmd(r'''\n## Neurons, responses and modulation ratios\n\nNeurons: the paper's 207 meet (1) an RF centred on the stimulus and (2) a response above the\nspontaneous rate to at least 4 small images (Methods, Inclusion criteria). The files flag\ncentred, spike-sorted neurons (`INDCENT`), which is taken as criterion (1): the RF positions\nneeded to apply the 0.2 deg rule are absent for animal 3 and the annular-grating rule is not\nreproducible from the description. Criterion (2) uses the image response criterion (R_small at\nleast 1 SD above the spontaneous rate), under each SD reading of fig1-mean-mr. R is the mean rate\n50-150 ms after onset (Methods, Characterization of neuronal responses).\n''')\n\ncode(r'''\nNEU = []\nfor s, d in D.items():\n    ic = np.where(d[\"indcent\"])[0]\n    for n in ic:\n        NEU.append((s, d[\"animal\"], n))\nNEU = np.array(NEU)\nR_all, S_all = [], []\nfor s, d in D.items():\n    R, S = pvc8.rates(d, np.where(d[\"indcent\"])[0])\n    R_all.append(R.astype(np.float32)); S_all.append(S.astype(np.float32))\nR_all = np.concatenate(R_all).astype(float); S_all = np.concatenate(S_all).astype(float)\nTUNED = np.array([D[s][\"rf_tuning\"][n, 1] > 0 for s, a, n in NEU])\nPH = np.stack([D[s][\"p_homog\"][n] for s, a, n in NEU])           # [neuron, 956]\nPS, PL = PH[:, 0:540:2], PH[:, 1:540:2]\nRESP = {sd: pvc8.responsive(R_all, S_all, sd, \"pooled\") for sd in (\"spont\", \"resp\")}\nRESP_IMG = {sd: pvc8.responsive(R_all, S_all, sd, \"image\") for sd in (\"spont\", \"resp\")}\nSEL = {sd: RESP[sd].sum(1) >= 4 for sd in RESP}\nMR = {z: pvc8.mr_matrix(R_all, z) for z in (\"drop\", \"floor\")}\nRm = R_all.mean(-1)\nfor sd in RESP:\n    print(f\"SD reading '{sd}': neurons with >= 4 responsive small images {SEL[sd].sum()} of {len(NEU)} \"\n          f\"(paper 207); neuron-image cases {RESP[sd][SEL[sd]].sum()}; \"\n          f\"with the spontaneous rate per image instead of pooled: {(RESP_IMG[sd].sum(1) >= 4).sum()} neurons\")\n    for a in (1, 2, 3):\n        print(f\"   animal {a}: {SEL[sd][NEU[:, 1] == a].sum()} neurons\")\nprint(\"spontaneous rate (sp/s) over centred neurons: median\", np.round(np.median(S_all.mean((1, 2))), 1),\n      \"range\", np.round(S_all.mean((1, 2)).min(), 1), \"-\", np.round(S_all.mean((1, 2)).max(), 1))\nprint(\"small-image response (sp/s): median\", np.round(np.median(Rm[:, 0:540:2]), 1), \"max\", np.round(Rm.max(), 1))\n''', tags=[\"sanity\"])\n\ncode(r'''\n# finding-neuron-count: the files do not mark the paper's 207 neurons or 126-neuron subset,\n# and the Methods' criteria applied to the centred neurons give other counts.\nprint(\"centred (INDCENT):\", len(NEU), \"; with pyramid tuning (RF_TUNING not zero):\", TUNED.sum())\nfor sd in RESP:\n    print(f\"with >= 4 responsive small images, {sd} SD: {SEL[sd].sum()} neurons, \"\n          f\"{RESP[sd][SEL[sd]].sum()} neuron-image cases (paper: 207 neurons, 38,591 cases)\")\n''', tags=[\"finding-neuron-count\"])\n\n# ---------------- fig1-mean-mr\nmd(r'''\n## fig1-mean-mr\n\n> Enlarging natural images suppresses V1 responses on average; the geometric mean modulation\n> ratio (MR) for images that evoked a measurable response is 0.71 (68% c.i. 0.70 to 0.73) over\n> 207 neurons.\n\nReadings (criterion): SD (a) spontaneous or (b) small-image response; geometric mean (c) over\nneurons of per-neuron geometric means or (d) over pooled cases; R_large of 0 (e) dropped or (f)\nset to 0.5 spikes/s. 68% interval by bootstrap over neurons, or over cases for (d) (10,000).\n''')\n\ncode(r'''\nrng = rng_for(\"fig1-mean-mr\")\nFIG1 = {}\nprint(\"SD     mean     zero   value  68% c.i.         n\")\nfor sd, sdl in ((\"spont\", \"a\"), (\"resp\", \"b\")):\n    sel = SEL[sd]\n    for z, zl in ((\"drop\", \"e\"), (\"floor\", \"f\")):\n        M = np.where(RESP[sd], MR[z], np.nan)[sel]\n        per = np.array([pvc8.gmean(r) for r in M])\n        v = pvc8.gmean(per); ci = pvc8.boot_ci_gmean(per[np.isfinite(per)], rng)\n        FIG1[(sd, \"c\", z)] = v\n        print(f\"({sdl})   (c) neurons ({zl})  {v:.3f}  {fmt_ci(ci)}  {np.isfinite(per).sum()} neurons\")\n        cases = M[np.isfinite(M) & (M > 0)]\n        v2 = pvc8.gmean(cases); ci2 = pvc8.boot_ci_gmean(cases, rng)\n        FIG1[(sd, \"d\", z)] = v2\n        print(f\"({sdl})   (d) cases   ({zl})  {v2:.3f}  {fmt_ci(ci2)}  {len(cases)} cases\")\n# by animal, main reading (a, c, e)\nfor a in (1, 2, 3):\n    m = SEL[\"spont\"] & (NEU[:, 1] == a)\n    per = np.array([pvc8.gmean(r) for r in np.where(RESP[\"spont\"], MR[\"drop\"], np.nan)[m]])\n    print(f\"animal {a}: {m.sum()} neurons, geometric mean MR {pvc8.gmean(per):.3f}\")\nn_zero = (np.where(RESP[\"spont\"], R_all[:, 1:540:2].mean(-1), np.nan)[SEL[\"spont\"]] == 0).sum()\nprint(\"responsive cases with R_large = 0 (spont SD):\", n_zero)\ninside = [k for k, v in FIG1.items() if abs(v - 0.71) <= 0.02]\nprint(\"readings within 0.71 +/- 0.02:\", inside)\n''', tags=[\"claim:fig1-mean-mr\"])\n\n# ---------------- fig1b\nmd(r'''\n## fig1b-grating-correlation\n\n> Across neurons, the mean MR for natural images is correlated with the MR measured with the\n> preferred grating (Spearman rho 0.42, permutation test p < 0.0001).\n\nImage MR per neuron as in fig1-mean-mr (per-neuron geometric mean, R_large 0 dropped; both SD\nreadings). Grating readings (criterion): (a) small = 1 deg grating at the preferred orientation\nand spatial frequency, large = 6.25 deg size-set grating at the preferred orientation; (b) both\nfrom the size set, small 0.89 deg (43 px) or 1.48 deg (71 px); phases averaged or the best phase.\nTwo-tailed permutation test with 10,000 permutations (standard number).\n''')\n\ncode(r'''\nGR = {}\nfor (reading, phase) in [(\"a\", \"mean\"), (\"a\", \"best\"), (\"b43\", \"mean\"), (\"b43\", \"best\"), (\"b71\", \"mean\"), (\"b71\", \"best\")]:\n    mr = np.full(len(NEU), np.nan); sm = mr.copy(); lg = mr.copy()\n    for s in pvc8.SESSIONS:\n        m = NEU[:, 0] == s\n        G = pvc8.grating_sets(Rm[m], s)\n        mr[m], sm[m], lg[m] = pvc8.grating_mr(G, reading, phase)\n    GR[(reading, phase)] = mr\nrng = rng_for(\"fig1b-grating-correlation\")\nFIG1B = {}\nprint(\"SD     grating        n    rho     p(perm, two-tailed)\")\nfor sd in (\"spont\", \"resp\"):\n    img = np.array([pvc8.gmean(r) for r in np.where(RESP[sd], MR[\"drop\"], np.nan)])\n    for key, g in GR.items():\n        ok = SEL[sd] & np.isfinite(img) & np.isfinite(g)\n        rho = stats.spearmanr(img[ok], g[ok]).statistic\n        x, y = stats.rankdata(img[ok]), stats.rankdata(g[ok])\n        null = np.array([np.corrcoef(x, rng.permutation(y))[0, 1] for _ in range(10000)])\n        p = (np.sum(np.abs(null) >= abs(rho)) + 1) / (10000 + 1)\n        FIG1B[(sd, key)] = (rho, p, ok.sum())\n        print(f\"{sd:6s} {key[0]:4s} {key[1]:5s} {ok.sum():5d}  {rho:.3f}  {p:.5f}\")\ng = GR[(\"a\", \"mean\")]\nprint(\"grating MR, reading (a, mean): median\", np.round(np.nanmedian(g[SEL['spont']]), 3),\n      \"range\", np.round(np.nanmin(g[SEL['spont']]), 3), \"-\", np.round(np.nanmax(g[SEL['spont']]), 3),\n      \"; neurons with no grating MR (zero small response):\", (~np.isfinite(g[SEL['spont']])).sum())\nfor a in (1, 2, 3):\n    img = np.array([pvc8.gmean(r) for r in np.where(RESP[\"spont\"], MR[\"drop\"], np.nan)])\n    ok = SEL[\"spont\"] & np.isfinite(img) & np.isfinite(g) & (NEU[:, 1] == a)\n    print(f\"animal {a}: n={ok.sum()}, rho={stats.spearmanr(img[ok], g[ok]).statistic:.3f}\")\nprint(\"readings within 0.42 +/- 0.042 and p < 0.0001:\", [k for k, v in FIG1B.items() if abs(v[0] - 0.42) <= 0.042 and v[1] < 1e-4])\n''', tags=[\"claim:fig1b-grating-correlation\"])\n\n# ---------------- fig1c-nmr\nmd(r'''\n## fig1c-nmr\n\n> Normalized MR (MR divided by the preferred-grating MR) varies widely across images, from about\n> 0.1 to 10, with a geometric mean of 1.48 (c.i. 1.47 to 1.49) over 38,591 neuron and image\n> cases, so suppression by images is typically weaker than by the preferred grating.\n\nCases: every neuron-image pair passing the response criterion among the selected neurons, R_large\n0 dropped or floored, cases without a finite grating MR dropped. Readings of fig1-mean-mr (SD,\nzero) and of fig1b-grating-correlation (grating).\n''')\n\ncode(r'''\nrng = rng_for(\"fig1c-nmr\")\nFIG1C = {}\nprint(\"SD     zero   grating       cases   gmean NMR  68% c.i.          1st-99th pct     min      max\")\nfor sd in (\"spont\", \"resp\"):\n    for z in (\"drop\", \"floor\"):\n        for key, g in GR.items():\n            M = np.where(RESP[sd] & SEL[sd][:, None], MR[z], np.nan) / g[:, None]\n            c = M[np.isfinite(M) & (M > 0)]\n            v = pvc8.gmean(c)\n            FIG1C[(sd, z, key)] = (v, len(c), c.min(), c.max())\n            ci = pvc8.boot_ci_gmean(c, rng, n=2000) if key == (\"a\", \"mean\") else (np.nan, np.nan)\n            print(f\"{sd:6s} {z:6s} {key[0]:4s} {key[1]:5s} {len(c):7d}   {v:.3f}   {fmt_ci(ci)}  \"\n                  f\"{np.percentile(c, 1):.2f}-{np.percentile(c, 99):.2f}   {c.min():.3f}  {c.max():.1f}\")\nok = [k for k, v in FIG1C.items() if abs(v[0] - 1.48) <= 0.01 and abs(v[1] - 38591) <= 3859 and v[2] <= 0.1 and v[3] >= 10]\nprint(\"readings with mean within 1.48 +/- 0.01, count within 38,591 +/- 3,859 and span 0.1-10:\", ok)\n''', tags=[\"claim:fig1c-nmr\"])\n\nmd(r'''\nThe 68% interval is computed with 2,000 resamples for the first grating reading only, to keep the\nrun short (the Methods use 10,000); it is not part of the criterion.\n''')\n\n# ---------------- fig1c-significant\nmd(r'''\n## fig1c-significant-weaker\n\n> When an image's NMR differs significantly from 1, suppression is almost always weaker than\n> with the preferred grating (91.5% of 17,200 such cases).\n\nPer case, the trials of the four responses (image small and large, grating small and large) are\nresampled (10,000 bootstrap samples, the Methods' number for intervals; the per-case test is not\nnamed). Readings: (a) two-sided bootstrap test of log NMR against 0, p = share of resampled log\nNMR whose deviation from the observed value is at least the observed distance from 0; (b) 95%\npercentile interval of log NMR excluding 0. Significance at p < 0.05 (Figure 1c legend).\nMain SD reading (spontaneous), R_large 0 dropped, grating reading (a) with phases averaged; the\nother grating readings are run for the SD reading (a) only.\n''')\n\ncode(r'''\ndef nmr_boot(sd, gkey, rng, B=10000):\n    reading, phase = gkey\n    res = []\n    for s in pvc8.SESSIONS:\n        d = D[s]\n        idx = np.where((NEU[:, 0] == s) & SEL[sd])[0]\n        if len(idx) == 0:\n            continue\n        G = pvc8.grating_sets(Rm[idx], s)\n        n = len(idx)\n        sfm = G[\"sf\"].mean(1).reshape(n, -1)\n        o, f = np.unravel_index(sfm.argmax(1), (4, 8))\n        si = pvc8.size_idx(s)\n        for jj, i in enumerate(idx):\n            if reading == \"a\":\n                gs_i = pvc8.SF_IDX[:, o[jj], f[jj]]\n            else:\n                gs_i = si[:, 0, 2 if reading == \"b43\" else 3, o[jj]]\n            gl_i = si[:, 0, 6, o[jj]]\n            if phase == \"best\":\n                p = Rm[i, gs_i].argmax(); gs_i, gl_i = gs_i[[p]], gl_i[[p]]\n            imgs = np.where(RESP[sd][i])[0]\n            Rs = R_all[i, 2 * imgs]; Rl = R_all[i, 2 * imgs + 1]        # [k, 20]\n            Gs = R_all[i, gs_i].mean(0); Gl = R_all[i, gl_i].mean(0)    # [20], phase-averaged per trial\n            l0s, l0l, g0s, g0l = Rs.mean(1), Rl.mean(1), Gs.mean(), Gl.mean()\n            if g0s <= 0 or g0l <= 0:\n                continue\n            keep = l0l > 0\n            W = [rng.multinomial(20, np.ones(20) / 20, size=B).T / 20 for _ in range(4)]\n            bs, bl = Rs @ W[0], Rl @ W[1]                               # [k, B]\n            gs, gl = Gs @ W[2], Gl @ W[3]                               # [B]\n            with np.errstate(divide=\"ignore\", invalid=\"ignore\"):\n                lb = np.log(bl) - np.log(bs) - np.log(gl) + np.log(gs)\n            l0 = np.log(l0l) - np.log(l0s) - np.log(g0l) + np.log(g0s)\n            lb, l0 = lb[keep], l0[keep]\n            pa = np.mean(np.abs(lb - l0[:, None]) >= np.abs(l0)[:, None], 1)\n            lo, hi = np.nanpercentile(np.where(np.isfinite(lb), lb, np.nan), [2.5, 97.5], axis=1)\n            res.append(np.c_[l0, pa, lo, hi])\n    return np.concatenate(res)\n\nrng = rng_for(\"fig1c-significant-weaker\")\nt = time.time()\nSIGW = {}\nfor sd, gkey in [(\"spont\", (\"a\", \"mean\")), (\"resp\", (\"a\", \"mean\")), (\"spont\", (\"a\", \"best\")),\n                 (\"spont\", (\"b43\", \"mean\")), (\"spont\", (\"b71\", \"mean\"))]:\n    r = nmr_boot(sd, gkey, rng)\n    for lab, sig in ((\"(a) test\", r[:, 1] < 0.05), (\"(b) 95% interval\", (r[:, 2] > 0) | (r[:, 3] < 0))):\n        n = sig.sum(); frac = (r[sig, 0] > 0).mean()\n        SIGW[(sd, gkey, lab)] = (frac, n)\n        print(f\"{sd:6s} {gkey[0]:4s} {gkey[1]:5s} {lab:17s}: {len(r)} cases, {n} significant, \"\n              f\"{frac:.3f} of them with NMR > 1\")\nprint(f\"({time.time() - t:.0f} s)\")\nprint(\"readings with fraction within 0.915 +/- 0.0915 (capped at 1) and count within 17,200 +/- 1,720:\",\n      [k for k, v in SIGW.items() if v[0] >= 0.915 - 0.0915 and abs(v[1] - 17200) <= 1720])\n''', tags=[\"claim:fig1c-significant-weaker\"])\n\n# ---------------- models\nmd(r'''\n## Filters and normalization models\n\nThe models of Figures 2, 3 and 5 need each neuron's filters. The files give them: `RF_TUNING`\nholds, per neuron, the steerable-pyramid parameters the paper's fit chose (data description). The\npyramid is pyrtools' port of `buildSCFpyramid`. Two readings of the parameters are not stated in\nthe description and are checked here against the responses (assumptions, recorded): the pyramid\nlevel of \"scale\", and the direction of the orientation index. For each neuron, the Spearman\ncorrelation between the RF filter's energy for the 270 small images and the neuron's responses to\nthem is computed under each reading; the reading with the higher correlation is used.\n''')\n\ncode(r'''\nimport multiprocessing as mp\nt = time.time()\nimgs = np.concatenate([D[1][\"images\"][:540], D[8][\"images\"][1:540:2]])   # 540 + 270 large of animal 3\ncfgs = sorted({(int(r[1]), int(r[2])) for s, a, n in NEU for r in [D[s][\"rf_tuning\"][n]] if r[1] > 0})\ndef _fo(c):\n    return pvc8.filter_outputs(imgs, [c])\nwith mp.get_context(\"fork\").Pool(3) as pool:\n    FO = {}\n    for r in pool.map(_fo, cfgs):\n        FO.update(r)\nprint(f\"filter outputs for {len(imgs)} images x {len(cfgs)} pyramid configurations in {time.time() - t:.0f} s\")\nfor bw in (1, 2, 3):\n    for tw in (1, 2, 3, 4):\n        g = pvc8.filter_geometry(pvc8.ORDER[bw], pvc8.TWIDTH[tw])\n        print(f\"bandwidth {bw} transition {tw}: level: 1/peak freq (px/cycle), diameter (px) \",\n              {L: (round(1 / g[L]['freq'], 1), round(g[L]['diam'], 1)) for L in range(1, 4)})\n''')\n\ncode(r'''\nchk = {}\nfor s, a, n in NEU:\n    tu = D[s][\"rf_tuning\"][n]\n    if tu[1] == 0:\n        continue\n    i = np.where((NEU[:, 0] == s) & (NEU[:, 2] == n))[0][0]\n    for mir in (False, True):\n        for lo in (1, 0, 2):\n            if not 0 <= tu[0] - lo < pvc8.HEIGHT:\n                continue\n            e = pvc8.neuron_energies(FO, tu, a, mirror=mir, level_offset=lo)\n            chk.setdefault((mir, lo), []).append(stats.spearmanr(e[\"small\"][\"E_rf\"], Rm[i, 0:540:2]).statistic)\nfor (mir, lo), v in chk.items():\n    print(f\"orientation {'mirrored' if mir else 'direct  '}, level = scale - {lo}: {len(v)} neurons, \"\n          f\"mean Spearman r with small-image responses {np.nanmean(v):.3f}\")\nprint(\"scale values:\", {int(k): int(v) for k, v in zip(*np.unique([D[s]['rf_tuning'][n, 0] for s, a, n in NEU if TUNED[np.where((NEU[:, 0] == s) & (NEU[:, 2] == n))[0][0]]], return_counts=True))})\n''', tags=[\"sanity\"])\n\nmd(r'''\nModel fits (Methods, Model fitting and Model comparison; claim fig2-standard-model). Neurons: the\nselected neurons with pyramid tuning; images: those passing the response criterion and having a\nprobability of homogeneity (`P_HOMOG` not NaN; the gate needs it). Both models are fit to the\nsmall and large responses of these images, filters fixed, and cross-validated leaving one pair out.\nThe run covers both SD readings; for the spontaneous SD (the first reading), also the surround\ndistances 0.5 and 0.9 filter diameters, the surround variants 1 to 4 of Supplementary Figure 1,\nthe centre model, the no-surround model, random gates (5 seeds) and the probability gate.\n''')\n\ncode(r'''\ndef jobs_for(sd, variants):\n    rngs = [rng_for(\"supp-fig3-random-gating\", k) for k in (0, 1000, 2000, 3000, 4000)]\n    jobs, idx = [], []\n    for i, (s, a, n) in enumerate(NEU):\n        if not (SEL[sd][i] and TUNED[i]):\n            continue\n        pairs = np.where(RESP[sd][i] & np.isfinite(PS[i]) & np.isfinite(PL[i]))[0]\n        if len(pairs) < 4:\n            continue\n        C = D[s][\"resp\"][n].astype(float)\n        flex = (np.concatenate([PS[i, pairs], PL[i, pairs]]) > 0.5).astype(float)\n        jobs.append(dict(tuning=D[s][\"rf_tuning\"][n], animal=a, ms=C[0:540:2].mean(-1), ml=C[1:540:2].mean(-1),\n                         ps=PS[i], pl=PL[i], pairs=pairs, variants=variants,\n                         gates_random=[(r.permutation(flex), (r.random(len(flex)) < 0.5).astype(float)) for r in rngs]))\n        idx.append(i)\n    return jobs, np.array(idx)\n\nMOD = {}\nfor sd, variants in ((\"spont\", True), (\"resp\", False)):\n    t = time.time()\n    jobs, idx = jobs_for(sd, variants)\n    res = pvc8.run_models(FO, jobs, processes=3)\n    MOD[sd] = dict(idx=idx, res=res, jobs=jobs)\n    nf = {k: sum(r[k][\"failed\"] for r in res) for k in (\"standard\", \"flexible\", \"nosurround\", \"center\")}\n    print(f\"SD '{sd}': {len(jobs)} neurons modelled in {time.time() - t:.0f} s; \"\n          f\"images per neuron median {np.median([len(j['pairs']) for j in jobs]):.0f}; failed cross-validations {nf}\")\nprint(f\"elapsed {time.time() - T0:.0f} s; peak memory {resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6:.1f} GB\")\n''')\n\ncode(r'''\n# Prediction quality under every reading of fig2-standard-model: variance factor (a) fitted Fano\n# factor / (b) 1; oracle (c) plain / (d) with sampling error; scoring (e) large image / (f) both;\n# and the averaging over held-out pairs (per-pair ratio, the criterion's) or pooled (variant).\ndef fano_of(job):\n    p = job[\"pairs\"]\n    return None  # filled below from the data\n\nFANO = {}\nfor sd in MOD:\n    f = []\n    for i, j in zip(MOD[sd][\"idx\"], MOD[sd][\"jobs\"]):\n        s, a, n = NEU[i]\n        C = D[s][\"resp\"][n].astype(float)\n        sub = np.concatenate([C[0:540:2][j[\"pairs\"]], C[1:540:2][j[\"pairs\"]]])\n        f.append(sub.var(1, ddof=1).sum() / max(sub.mean(1).sum(), 1e-9))\n    FANO[sd] = np.array(f)\n    print(f\"SD '{sd}': Fano factor per neuron, median {np.median(FANO[sd]):.2f}, range {FANO[sd].min():.2f}-{FANO[sd].max():.2f}\")\n\nREADINGS = [(v, o, sc, av) for av in (\"pairs\", \"pooled\") for v in (\"fano\", \"one\") for o in (\"plain\", \"sampling\") for sc in (\"large\", \"both\")]\ndef pq_table(sd, name):\n    out = {}\n    for rd in READINGS:\n        v, o, sc, av = rd\n        out[rd] = np.array([pvc8.prediction_quality(r, name, fano=(FANO[sd][k] if v == \"fano\" else 1.0), oracle=o, score=sc, average=av)\n                            for k, r in enumerate(MOD[sd][\"res\"])])\n    return out\nPQ = {sd: {name: pq_table(sd, name) for name in [k for k in MOD[sd][\"res\"][0] if not k.startswith(\"_\")]} for sd in MOD}\nFAILED = {sd: {name: np.array([r[name][\"failed\"] for r in MOD[sd][\"res\"]]) for name in PQ[sd]} for sd in MOD}\n''')\n\n# ---------------- sel-126\nmd(r'''\n## sel-126-modulated\n\n> Of the 207 neurons, 126 show evidence of surround modulation with natural images, their\n> responses being explained better by a model with surround modulation than by one without.\n\nComparison model: eq. (1) with gamma = 0 (the centre model of Supplementary Figure 1 is shown as\na variant). Readings: (a) cross-validated prediction quality of the better of standard and flexible\nabove the no-surround model's; (b) the fitted weighted error on all images lower; (c) likelihood\nratio test, 1 degree of freedom, p < 0.05, with the variance scaled by the Fano factor.\nPrediction quality for (a) under each reading of fig2-standard-model.\n''')\n\ncode(r'''\nSEL126 = {}\nfor sd in MOD:\n    res = MOD[sd][\"res\"]\n    n = len(res)\n    for rd in READINGS:\n        best = np.maximum(PQ[sd][\"standard\"][rd], PQ[sd][\"flexible\"][rd])\n        SEL126[(sd, \"a\", rd)] = best > PQ[sd][\"nosurround\"][rd]\n    cs = np.array([min(r[\"standard\"][\"cost\"], r[\"flexible\"][\"cost\"]) for r in res])\n    cn = np.array([r[\"nosurround\"][\"cost\"] for r in res])\n    SEL126[(sd, \"b\", None)] = cs < cn - 1e-9\n    lr = 2 * (cn - cs) / FANO[sd]\n    SEL126[(sd, \"c\", None)] = stats.chi2.sf(np.maximum(lr, 0), 1) < 0.05\n    cc = np.array([r[\"center\"][\"cost\"] for r in res])\n    SEL126[(sd, \"c-center\", None)] = stats.chi2.sf(np.maximum(2 * (cc - cs) / FANO[sd], 0), 3) < 0.05\n    print(f\"SD '{sd}': {n} modelled neurons\")\n    print(f\"   (a) cross-validated, per reading (variance, oracle, scoring, averaging): \")\n    for rd in READINGS:\n        print(f\"       {rd}: {SEL126[(sd, 'a', rd)].sum()}\")\n    print(f\"   (b) fitted error lower: {SEL126[(sd, 'b', None)].sum()}\")\n    print(f\"   (c) likelihood ratio test p < 0.05: {SEL126[(sd, 'c', None)].sum()}\")\n    print(f\"   variant, against the centre model (3 df) p < 0.05: {SEL126[(sd, 'c-center', None)].sum()}\")\nprint(\"selections within 126 +/- 12.6:\", [(k[0], k[1], k[2]) for k, v in SEL126.items() if abs(v.sum() - 126) <= 12.6])\n''', tags=[\"claim:sel-126-modulated\"])\n\nmd(r'''\nFor the claims that follow, the \"126\" subset is the selection of reading (c) (the likelihood\nratio test) under the spontaneous SD, unless stated; its size is printed. Results under the\nother selections are given for the main numbers.\n''')\n\ncode(r'''\nMAIN_SD = \"spont\"\nMAIN_RD = (\"fano\", \"plain\", \"large\", \"pooled\")\ndef subset(sd=MAIN_SD, rule=(\"c\", None)):\n    return SEL126[(sd, rule[0], rule[1])]\nS126 = subset()\nIDX126 = MOD[MAIN_SD][\"idx\"][S126]\nprint(\"main subset:\", S126.sum(), \"neurons; by animal:\", {a: int((NEU[IDX126, 1] == a).sum()) for a in (1, 2, 3)})\n''')\n\n# ---------------- fig2\nmd(r'''\n## fig2-standard-model\n\n> The standard divisive normalization model, with an image-dependent surround, accounts for only\n> about half of the explainable variance in responses to large images; its mean cross-validated\n> prediction quality is 0.53 (c.i. 0.46 to 0.58).\n\nMean over the subset of the per-neuron prediction quality, under every reading; failed\ncross-validations (a held-out prediction above 10 times the neuron's largest mean count) are left\nout and counted. Distances 0.5 and 0.9 are variants.\n''')\n\ncode(r'''\nrng = rng_for(\"fig2-standard-model\")\ndef pq_summary(sd, name, sel, rd, rng=None):\n    v = PQ[sd][name][rd][sel]\n    ok = np.isfinite(v) & ~FAILED[sd][name][sel]\n    m = v[ok].mean()\n    ci = (np.nan, np.nan)\n    if rng is not None:\n        bb = v[ok][rng.integers(0, ok.sum(), size=(10000, ok.sum()))].mean(1)\n        ci = tuple(np.quantile(bb, [0.16, 0.84]))\n    return m, ci, ok.sum(), (~ok).sum(), np.median(v[ok])\nFIG2 = {}\nfor sd in MOD:\n    for rule in ((\"c\", None), (\"b\", None), (\"a\", MAIN_RD)):\n        sel = subset(sd, rule)\n        for rd in READINGS:\n            m, ci, n, nd, med = pq_summary(sd, \"standard\", sel, rd, rng if rd == MAIN_RD else None)\n            FIG2[(sd, rule[0], rd)] = m\n            if rd == MAIN_RD or rule == (\"c\", None):\n                print(f\"SD {sd:5s} selection {rule[0]} reading {rd}: mean {m:8.3f} {fmt_ci(ci) if rd == MAIN_RD else ''} median {med:.3f} n={n} (dropped {nd})\")\nfor dn in (\"_d0.5\", \"_d0.9\"):\n    m, ci, n, nd, med = pq_summary(\"spont\", \"standard\" + dn, S126, MAIN_RD)\n    print(f\"surround distance {dn[2:]}: mean {m:.3f}, n={n}\")\nv = PQ[MAIN_SD][\"standard\"][MAIN_RD][S126]\nprint(\"range of per-neuron prediction quality (main):\", np.round(np.nanmin(v), 3), \"to\", np.round(np.nanmax(v), 3))\nfor a in (1, 2, 3):\n    m = NEU[IDX126, 1] == a\n    print(f\"animal {a}: mean {np.nanmean(v[m]):.3f} (n={m.sum()})\")\nprint(\"readings within 0.53 +/- 0.07:\", sorted({(k[0], k[1], k[2]) for k, v in FIG2.items() if abs(v - 0.53) <= 0.07}))\n''', tags=[\"claim:fig2-standard-model\"])\n\n# ---------------- fig5b\nmd(r'''\n## fig5b-flexible-better\n\n> The flexible normalization model, which mutes the surround for images inferred heterogeneous,\n> improves cross-validated prediction quality by 32% over the standard model (0.69 against 0.53,\n> p < 0.0001), with no added fitted parameters.\n\nPaired one-sided bootstrap t-test (25,000) of flexible minus standard over the subset.\n''')\n\ncode(r'''\nrng = rng_for(\"fig5b-flexible-better\")\nFIG5 = {}\nfor sd in MOD:\n    for rule in ((\"c\", None), (\"b\", None), (\"a\", MAIN_RD)):\n        sel = subset(sd, rule)\n        for rd in READINGS:\n            a_ = PQ[sd][\"standard\"][rd][sel]; b_ = PQ[sd][\"flexible\"][rd][sel]\n            ok = np.isfinite(a_) & np.isfinite(b_) & ~FAILED[sd][\"standard\"][sel] & ~FAILED[sd][\"flexible\"][sel]\n            if rd == MAIN_RD or rule == (\"c\", None):\n                t_, p = pvc8.boot_paired_t(b_[ok] - a_[ok], rng, alternative=\"greater\")\n            else:\n                p = np.nan\n            FIG5[(sd, rule[0], rd)] = (a_[ok].mean(), b_[ok].mean(), p, ok.sum())\n            if rd == MAIN_RD or rule == (\"c\", None):\n                print(f\"SD {sd:5s} sel {rule[0]} {rd}: standard {a_[ok].mean():8.3f} flexible {b_[ok].mean():8.3f} \"\n                      f\"improvement {b_[ok].mean() / a_[ok].mean() - 1:+.1%} p={p:.4f} n={ok.sum()}\")\nfor dn in (\"_d0.5\", \"_d0.9\"):\n    a_ = PQ[\"spont\"][\"standard\" + dn][MAIN_RD][S126]; b_ = PQ[\"spont\"][\"flexible\" + dn][MAIN_RD][S126]\n    print(f\"distance {dn[2:]}: standard {np.nanmean(a_):.3f} flexible {np.nanmean(b_):.3f}\")\nv = PQ[MAIN_SD][\"flexible\"][MAIN_RD][S126]\nprint(\"flexible per-neuron range:\", np.round(np.nanmin(v), 3), \"to\", np.round(np.nanmax(v), 3),\n      \"; neurons where flexible > standard:\", int((v > PQ[MAIN_SD][\"standard\"][MAIN_RD][S126]).sum()), \"of\", S126.sum())\nprint(\"readings with both means in tolerance and p < 0.0001:\",\n      [k for k, v in FIG5.items() if abs(v[1] - 0.69) <= 0.069 and abs(v[0] - 0.53) <= 0.07 and v[2] < 1e-4])\n''', tags=[\"claim:fig5b-flexible-better\"])\n\n# ---------------- fig3a\nmd(r'''\n## fig3a-surround-drive\n\n> Images giving the strongest surround drive suppress only slightly more than those giving the\n> weakest (mean MR 0.53 against 0.62, p < 0.0001), and images one SD above against one SD below the\n> mean drive do not differ (0.58 for both, p = 0.73).\n\nSurround drive: root mean square of the surround filter outputs for the large image (fig2 filters).\nPer neuron, geometric mean MR of each group of responsive images; geometric mean over the subset;\npaired one-sided bootstrap t-tests on log MR (strong below weak). Splits: median and mean.\n''')\n\ncode(r'''\ndef drive_of(sd, k):\n    return MOD[sd][\"res\"][k][\"_drive_large\"]\n\ndef split_mr(sd, sel_mask, how, cls=None, zero=\"drop\", rule=\"paper\"):\n    \"\"\"Per neuron geometric mean MR for strong and weak drive (and the +/-1 SD groups).\"\"\"\n    out = []\n    for k in np.where(sel_mask)[0]:\n        i = MOD[sd][\"idx\"][k]\n        imgs = MOD[sd][\"jobs\"][k][\"pairs\"]\n        mr = MR[zero][i, imgs]\n        dr = drive_of(sd, k)[imgs]\n        if cls is not None:\n            h = hom_mask(i, imgs, rule)\n            keep = h if cls == \"hom\" else ~h\n            if rule == \"script\":\n                keep &= PS[i, imgs] < 0.25\n        else:\n            keep = np.ones(len(imgs), bool)\n        if how == \"median\":\n            thr = np.median(dr[keep]) if keep.any() else np.nan\n            strong, weak = keep & (dr > thr), keep & (dr <= thr)\n        elif how == \"mean\":\n            thr = dr[keep].mean() if keep.any() else np.nan\n            strong, weak = keep & (dr > thr), keep & (dr <= thr)\n        else:  # +/- 1 SD\n            mu, sdv = dr[keep].mean(), dr[keep].std()\n            strong, weak = keep & (dr > mu + sdv), keep & (dr < mu - sdv)\n        out.append((pvc8.gmean(mr[strong]), pvc8.gmean(mr[weak])))\n    return np.array(out)\n\ndef hom_mask(i, imgs, rule=\"paper\"):\n    # [paper] Flexible normalization model: homogeneous when the probability exceeds 0.5 (the\n    # large image's, which carries the surround); \"script\": main_LoadAndParse.m's rule,\n    # homogeneous when the large image's P >= 0.5 (and the small image's P < 0.25, applied by callers).\n    return PL[i, imgs] > 0.5 if rule == \"paper\" else PL[i, imgs] >= 0.5\n\ndef paired_report(x, rng, label, alt=\"less\"):\n    ok = np.isfinite(x).all(1) & (x > 0).all(1)\n    d = np.log(x[ok, 0]) - np.log(x[ok, 1])\n    t_, p = pvc8.boot_paired_t(d, rng, alternative=alt)\n    g0, g1 = pvc8.gmean(x[ok, 0]), pvc8.gmean(x[ok, 1])\n    print(f\"{label}: {g0:.3f} vs {g1:.3f}, n={ok.sum()} (dropped {(~ok).sum()}), one-sided p={p:.4f}\")\n    return g0, g1, p, ok.sum()\n\nrng = rng_for(\"fig3a-surround-drive\")\nFIG3A = {}\nfor sd in MOD:\n    for rule in ((\"c\", None), (\"b\", None), (\"a\", MAIN_RD)):\n        sel = subset(sd, rule)\n        for how in (\"median\", \"mean\"):\n            FIG3A[(sd, rule[0], how)] = paired_report(split_mr(sd, sel, how), rng, f\"SD {sd} sel {rule[0]} {how} split, strong vs weak\")\n        FIG3A[(sd, rule[0], \"1sd\")] = paired_report(split_mr(sd, sel, \"1sd\"), rng, f\"SD {sd} sel {rule[0]} +1 SD vs -1 SD\")\n''', tags=[\"claim:fig3a-surround-drive\"])\n\n# ---------------- fig6a\nmd(r'''\n## fig6a-homogeneous-more-suppressive\n\n> Across neurons, images inferred homogeneous are more suppressive than those inferred\n> heterogeneous (mean MR 0.47 against 0.62, p < 0.0001).\n\nThe files hold the per-neuron, per-image probability of homogeneity (`P_HOMOG`). Homogeneous: the\nlarge image's probability above 0.5 (Methods). Reading (a) all responsive images; reading (b),\nresampling to natural-image proportions, needs the MGSM run on the training database and is not\nrun (as the criterion allows). Variant: the rule of the data set's script (large P >= 0.5 among\nimages whose small version has P < 0.25), and the small image's probability as the gate.\n''')\n\ncode(r'''\ndef class_mr(sd, sel_mask, rule=\"paper\", zero=\"drop\", which=\"large\"):\n    out = []\n    for k in np.where(sel_mask)[0]:\n        i = MOD[sd][\"idx\"][k]\n        imgs = MOD[sd][\"jobs\"][k][\"pairs\"]\n        mr = MR[zero][i, imgs]\n        if which == \"small\":\n            h = PS[i, imgs] > 0.5; base = np.ones(len(imgs), bool)\n        else:\n            h = hom_mask(i, imgs, rule)\n            base = PS[i, imgs] < 0.25 if rule == \"script\" else np.ones(len(imgs), bool)\n        out.append((pvc8.gmean(mr[base & h]), pvc8.gmean(mr[base & ~h]), (base & h).sum(), (base & ~h).sum()))\n    return np.array(out)\n\nrng = rng_for(\"fig6a-homogeneous-more-suppressive\")\nFIG6A = {}\nfor sd in MOD:\n    for rule in ((\"c\", None), (\"b\", None), (\"a\", MAIN_RD)):\n        sel = subset(sd, rule)\n        for r_, w_ in ((\"paper\", \"large\"), (\"script\", \"large\"), (\"paper\", \"small\")):\n            for z in (\"drop\", \"floor\"):\n                x = class_mr(sd, sel, r_, z, w_)\n                FIG6A[(sd, rule[0], r_, w_, z)] = paired_report(x[:, :2], rng, f\"SD {sd} sel {rule[0]} rule {r_}/{w_} zero {z}: hom vs het\")\nx = class_mr(MAIN_SD, S126)\nprint(\"main: images per neuron homogeneous median\", np.median(x[:, 2]), \", heterogeneous median\", np.median(x[:, 3]),\n      \"; neurons with no heterogeneous image:\", int((x[:, 3] == 0).sum()))\nfor a in (1, 2, 3):\n    m = NEU[IDX126, 1] == a\n    print(f\"animal {a}: hom {pvc8.gmean(x[m, 0]):.3f} het {pvc8.gmean(x[m, 1]):.3f} (n={m.sum()})\")\n# all neurons with homogeneity values, without the 126 selection\nallsel = np.ones(len(MOD[MAIN_SD][\"idx\"]), bool)\nFIG6A_ALL = paired_report(class_mr(MAIN_SD, allsel)[:, :2], rng, \"all modelled neurons, paper rule\")\nprint(\"readings with both means in tolerance and p < 0.0001:\",\n      [k for k, v in FIG6A.items() if abs(v[0] - 0.47) <= 0.047 and abs(v[1] - 0.62) <= 0.062 and v[2] < 1e-4])\n''', tags=[\"claim:fig6a-homogeneous-more-suppressive\"])\n\n# ---------------- fig6b\nmd(r'''\n## fig6b-per-neuron\n\n> The difference between homogeneous and heterogeneous images is significant in 40 of 126 neurons,\n> and among these suppression is stronger for homogeneous images in 80%.\n\nPer neuron, unpaired two-sided bootstrap t-test (25,000) of log MR, homogeneous against\nheterogeneous images, p < 0.05; neurons with fewer than 2 images in a class are not tested.\n''')\n\ncode(r'''\nrng = rng_for(\"fig6b-per-neuron\")\nFIG6B = {}\nfor sd, rule, r_ in [(MAIN_SD, (\"c\", None), \"paper\"), (MAIN_SD, (\"c\", None), \"script\"), (MAIN_SD, (\"b\", None), \"paper\"), (\"resp\", (\"c\", None), \"paper\")]:\n    sel = subset(sd, rule)\n    sig = []; tested = 0\n    for k in np.where(sel)[0]:\n        i = MOD[sd][\"idx\"][k]; imgs = MOD[sd][\"jobs\"][k][\"pairs\"]\n        lm = np.log(MR[\"drop\"][i, imgs])\n        h = hom_mask(i, imgs, r_)\n        base = PS[i, imgs] < 0.25 if r_ == \"script\" else np.ones(len(imgs), bool)\n        a_, b_ = lm[base & h], lm[base & ~h]\n        a_, b_ = a_[np.isfinite(a_)], b_[np.isfinite(b_)]\n        if len(a_) < 2 or len(b_) < 2:\n            continue\n        tested += 1\n        t_, p = pvc8.boot_unpaired_t(a_, b_, rng)\n        if p < 0.05:\n            sig.append(a_.mean() < b_.mean())\n    sig = np.array(sig)\n    FIG6B[(sd, rule[0], r_)] = (len(sig), sig.mean() if len(sig) else np.nan, tested)\n    print(f\"SD {sd} sel {rule[0]} rule {r_}: {sel.sum()} neurons, {tested} testable, {len(sig)} significant, \"\n          f\"{sig.mean() if len(sig) else float('nan'):.2f} of them more suppressed by homogeneous images\")\n''', tags=[\"claim:fig6b-per-neuron\"])\n\n# ---------------- homogeneity-beats-drive\nmd(r'''\n## homogeneity-beats-drive\n\n> The difference in suppression between homogeneous and heterogeneous images (32%) is larger than\n> that between strong and weak surround drive (17%), p = 0.009.\n\nDifferences: MR_het / MR_hom - 1 and MR_weak / MR_strong - 1 from the population geometric means;\nthe test compares, per neuron, log(MR_het / MR_hom) with log(MR_weak / MR_strong), paired one-sided.\n''')\n\ncode(r'''\nrng = rng_for(\"homogeneity-beats-drive\")\nHBD = {}\nfor sd, rule in [(MAIN_SD, (\"c\", None)), (MAIN_SD, (\"b\", None)), (\"resp\", (\"c\", None))]:\n    sel = subset(sd, rule)\n    for how in (\"median\", \"mean\"):\n        for r_ in (\"paper\", \"script\"):\n            hx = class_mr(sd, sel, r_)[:, :2]; dx = split_mr(sd, sel, how)\n            ok = np.isfinite(hx).all(1) & (hx > 0).all(1) & np.isfinite(dx).all(1) & (dx > 0).all(1)\n            dh = np.log(hx[ok, 1]) - np.log(hx[ok, 0]); dd = np.log(dx[ok, 1]) - np.log(dx[ok, 0])\n            t_, p = pvc8.boot_paired_t(dh - dd, rng, alternative=\"greater\")\n            ph = pvc8.gmean(hx[ok, 1]) / pvc8.gmean(hx[ok, 0]) - 1; pd_ = pvc8.gmean(dx[ok, 1]) / pvc8.gmean(dx[ok, 0]) - 1\n            HBD[(sd, rule[0], how, r_)] = (100 * ph, 100 * pd_, p, ok.sum())\n            print(f\"SD {sd} sel {rule[0]} {how} split rule {r_}: homogeneity {100 * ph:+.1f}%, drive {100 * pd_:+.1f}%, p={p:.4f}, n={ok.sum()}\")\n''', tags=[\"claim:homogeneity-beats-drive\"])\n\n# ---------------- fig3b\nmd(r'''\n## fig3b-drive-within-class\n\n> For homogeneous images, strong surround drive suppresses 63% more than weak drive (MR 0.38\n> against 0.62, p < 0.0001); for heterogeneous images drive has little influence (MR 0.68 against\n> 0.58, p = 0.002).\n\nStrong against weak drive within each class; the split made within the class or over all images\n(then intersected with the class), with the median or the mean.\n''')\n\ncode(r'''\ndef split_within(sd, sel, how, cls, within, rule=\"paper\"):\n    out = []\n    for k in np.where(sel)[0]:\n        i = MOD[sd][\"idx\"][k]; imgs = MOD[sd][\"jobs\"][k][\"pairs\"]\n        mr = MR[\"drop\"][i, imgs]; dr = drive_of(sd, k)[imgs]\n        h = hom_mask(i, imgs, rule)\n        keep = h if cls == \"hom\" else ~h\n        if rule == \"script\":\n            keep &= PS[i, imgs] < 0.25\n        ref = keep if within else np.ones(len(imgs), bool)\n        if not ref.any():\n            out.append((np.nan, np.nan)); continue\n        thr = np.median(dr[ref]) if how == \"median\" else dr[ref].mean()\n        out.append((pvc8.gmean(mr[keep & (dr > thr)]), pvc8.gmean(mr[keep & (dr <= thr)])))\n    return np.array(out)\n\nrng = rng_for(\"fig3b-drive-within-class\")\nFIG3B = {}\nfor sd, rule in [(MAIN_SD, (\"c\", None)), (MAIN_SD, (\"b\", None))]:\n    sel = subset(sd, rule)\n    for how in (\"median\", \"mean\"):\n        for within in (True, False):\n            for r_ in (\"paper\", \"script\"):\n                for cls in (\"hom\", \"het\"):\n                    FIG3B[(sd, rule[0], how, within, r_, cls)] = paired_report(\n                        split_within(sd, sel, how, cls, within, r_), rng,\n                        f\"SD {sd} sel {rule[0]} {how} {'within class' if within else 'all images'} rule {r_} {cls}: strong vs weak\")\n''', tags=[\"claim:fig3b-drive-within-class\"])\n\n# ---------------- tertiles\nmd(r'''\n## fig5b-balanced-tertile\n\n> The flexible model's advantage is largest for neurons driven by a balanced mix of homogeneous\n> and heterogeneous images; improvement is 20% (p < 0.0001) and 11% (p = 0.03) in the mostly\n> heterogeneous and mostly homogeneous tertiles, and 100% (0.27 against 0.54, p < 0.0001) in the\n> balanced tertile.\n\nNeurons of the subset sorted by the share of their modelled images inferred homogeneous, cut into\nthree equal tertiles.\n''')\n\ncode(r'''\nrng = rng_for(\"fig5b-balanced-tertile\")\nTERT = {}\nfor sd, rule in [(MAIN_SD, (\"c\", None)), (MAIN_SD, (\"b\", None))]:\n    for rd in (MAIN_RD, (\"fano\", \"plain\", \"large\", \"pairs\")):\n        sel = subset(sd, rule)\n        ks = np.where(sel)[0]\n        share = np.array([(PL[MOD[sd][\"idx\"][k], MOD[sd][\"jobs\"][k][\"pairs\"]] > 0.5).mean() for k in ks])\n        order = ks[np.argsort(share, kind=\"stable\")]\n        thirds = np.array_split(order, 3)\n        for name, part in zip((\"mostly heterogeneous\", \"balanced\", \"mostly homogeneous\"), thirds):\n            a_ = PQ[sd][\"standard\"][rd][part]; b_ = PQ[sd][\"flexible\"][rd][part]\n            ok = np.isfinite(a_) & np.isfinite(b_) & ~FAILED[sd][\"standard\"][part] & ~FAILED[sd][\"flexible\"][part]\n            t_, p = pvc8.boot_paired_t(b_[ok] - a_[ok], rng, alternative=\"greater\")\n            sh = np.array([(PL[MOD[sd][\"idx\"][k], MOD[sd][\"jobs\"][k][\"pairs\"]] > 0.5).mean() for k in part])\n            TERT[(sd, rule[0], rd, name)] = (a_[ok].mean(), b_[ok].mean(), b_[ok].mean() / a_[ok].mean() - 1, p, ok.sum())\n            print(f\"SD {sd} sel {rule[0]} {rd[3]}: {name:21s} share hom {sh.min():.2f}-{sh.max():.2f}: standard {a_[ok].mean():.3f} \"\n                  f\"flexible {b_[ok].mean():.3f} improvement {b_[ok].mean() / a_[ok].mean() - 1:+.1%} p={p:.4f} n={ok.sum()}\")\n''', tags=[\"claim:fig5b-balanced-tertile\"])\n\n# ---------------- fig7d / 7e\nmd(r'''\n## fig7d-same-image-across-neurons\n\n> The same image suppresses more in neurons for which it is inferred homogeneous than in those for\n> which it is inferred heterogeneous (average NMR 1.32 against 1.58, p < 0.0001, 139 images).\n\nPer image, geometric mean NMR over the subset's neurons for which it is homogeneous and over those\nfor which it is heterogeneous (responsive images only); images classified both ways by at least 5%\nof (a) the subset's neurons or (b) the neurons for which the image passes the response criterion.\nPaired one-sided bootstrap t-test over images. NMR with grating reading (a), phases averaged; the\nother grating readings as variants.\n''')\n\ncode(r'''\ndef per_image(sd, sel, gkey=(\"a\", \"mean\"), base=\"a\", rule=\"paper\"):\n    ks = np.where(sel)[0]\n    idx = MOD[sd][\"idx\"][ks]\n    g = GR[gkey][idx]\n    rows = []\n    for img in range(270):\n        h, t_ = [], []\n        n_resp = 0\n        for k, i, gg in zip(ks, idx, g):\n            if not (RESP[sd][i, img] and np.isfinite(PL[i, img])):\n                continue\n            n_resp += 1\n            v = MR[\"drop\"][i, img] / gg\n            if not (np.isfinite(v) and v > 0):\n                continue\n            hm = PL[i, img] > 0.5 if rule == \"paper\" else (PL[i, img] >= 0.5)\n            if rule == \"script\" and not PS[i, img] < 0.25:\n                continue\n            (h if hm else t_).append(np.log(v))\n        denom = len(ks) if base == \"a\" else max(n_resp, 1)\n        rows.append((h, t_, denom))\n    return rows\n\nrng = rng_for(\"fig7d-same-image-across-neurons\")\nFIG7D = {}; ROWS7 = {}\nfor sd, rule in [(MAIN_SD, (\"c\", None)), (MAIN_SD, (\"b\", None))]:\n    for gkey in [(\"a\", \"mean\"), (\"a\", \"best\"), (\"b43\", \"mean\"), (\"b71\", \"mean\")]:\n        for base in (\"a\", \"b\"):\n            for r_ in (\"paper\", \"script\"):\n                if r_ == \"script\" and (gkey != (\"a\", \"mean\") or rule[0] != \"c\"):\n                    continue\n                rows = per_image(sd, subset(sd, rule), gkey, base, r_)\n                keep = [(np.mean(h), np.mean(t_), h, t_) for h, t_, den in rows if len(h) >= 0.05 * den and len(t_) >= 0.05 * den and len(h) and len(t_)]\n                ROWS7[(sd, rule[0], gkey, base, r_)] = keep\n                if not keep:\n                    print(sd, rule[0], gkey, base, r_, \": no image qualifies\"); continue\n                lh = np.array([k[0] for k in keep]); lt = np.array([k[1] for k in keep])\n                t_, p = pvc8.boot_paired_t(lh - lt, rng, alternative=\"less\")\n                FIG7D[(sd, rule[0], gkey, base, r_)] = (np.exp(lh.mean()), np.exp(lt.mean()), p, len(keep))\n                print(f\"SD {sd} sel {rule[0]} grating {gkey} base {base} rule {r_}: {len(keep)} images, \"\n                      f\"NMR hom {np.exp(lh.mean()):.3f} vs het {np.exp(lt.mean()):.3f}, p={p:.4f}\")\nprint(\"readings with all three values in tolerance and p < 0.0001:\",\n      [k for k, v in FIG7D.items() if abs(v[0] - 1.32) <= 0.132 and abs(v[1] - 1.58) <= 0.158 and abs(v[3] - 139) <= 13.9 and v[2] < 1e-4])\n''', tags=[\"claim:fig7d-same-image-across-neurons\"])\n\nmd(r'''\n## fig7e-per-image\n\n> The difference is significant for 30 of 139 images, and for 25 of these 30 (83%) suppression is\n> stronger when the image is inferred homogeneous.\n\nPer image, unpaired two-sided bootstrap t-test (25,000) of log NMR over neurons, p < 0.05; images\nwith fewer than 2 neurons in a class are not tested.\n''')\n\ncode(r'''\nrng = rng_for(\"fig7e-per-image\")\nFIG7E = {}\nfor key in [(MAIN_SD, \"c\", (\"a\", \"mean\"), \"a\", \"paper\"), (MAIN_SD, \"c\", (\"a\", \"mean\"), \"b\", \"paper\"),\n            (MAIN_SD, \"b\", (\"a\", \"mean\"), \"a\", \"paper\"), (MAIN_SD, \"c\", (\"a\", \"mean\"), \"a\", \"script\")]:\n    keep = ROWS7.get(key, [])\n    sig = []; tested = 0\n    for mh, mt, h, t_ in keep:\n        if len(h) < 2 or len(t_) < 2:\n            continue\n        tested += 1\n        tt, p = pvc8.boot_unpaired_t(np.array(h), np.array(t_), rng)\n        if p < 0.05:\n            sig.append(np.mean(h) < np.mean(t_))\n    sig = np.array(sig)\n    FIG7E[key] = (len(sig), sig.mean() if len(sig) else np.nan, tested, len(keep))\n    print(f\"{key}: {len(keep)} images, {tested} testable, {len(sig)} significant, \"\n          f\"{sig.mean() if len(sig) else float('nan'):.2f} more suppressive when homogeneous\")\n''', tags=[\"claim:fig7e-per-image\"])\n\n# ---------------- supp-fig6 (needs 126)\nmd(r'''\n## supp-fig6-phase-insensitive\n\n> Most neurons show little sensitivity to grating phase (low F1/F0), consistent with modeling the\n> RF with a quadrature pair.\n\nF1/F0 over the four phases of the grating with the largest response in the spatial-frequency set,\non the mean rates (a variant subtracts the spontaneous rate first).\n''')\n\ncode(r'''\nF1F0 = np.full(len(NEU), np.nan); F1F0_ev = F1F0.copy()\nfor s in pvc8.SESSIONS:\n    m = NEU[:, 0] == s\n    F1F0[m] = pvc8.f1_f0(pvc8.grating_sets(Rm[m], s))\n    F1F0_ev[m] = pvc8.f1_f0(pvc8.grating_sets(np.maximum(Rm[m] - S_all[m].mean((1, 2))[:, None], 0), s))\nfor lab, sel in ((\"main subset\", np.isin(np.arange(len(NEU)), IDX126)), (\"all selected (spont SD)\", SEL[\"spont\"]),\n                 (\"all selected (resp SD)\", SEL[\"resp\"])):\n    for nm, v in ((\"rates\", F1F0), (\"minus spontaneous\", F1F0_ev)):\n        x = v[sel]; x = x[np.isfinite(x)]\n        print(f\"{lab:24s} {nm:17s}: n={len(x)}, median F1/F0 {np.median(x):.3f}, share below 1 {np.mean(x < 1):.3f}, \"\n              f\"range {x.min():.2f}-{x.max():.2f}\")\n''', tags=[\"claim:supp-fig6-phase-insensitive\"])\n\n# ---------------- supp-table1\nmd(r'''\n## supp-table1-robustness\n\n> The main results hold in subsets of neurons and in the full population; flexible over standard\n> prediction quality, homogeneous over heterogeneous MR and NMR remain significant in the least\n> and most phase-sensitive halves, the well-isolated single units, with filters from gratings, and\n> in all 207 neurons.\n\nRows testable here: the full population (all modelled neurons) and the phase-sensitivity halves\n(median split of F1/F0 in the subset). The single-unit row needs waveform SNR, which the files do\nnot hold; the gratings-filter row is supp-fig7-grating-filters (blocked).\n''')\n\ncode(r'''\nrng = rng_for(\"supp-table1-robustness\")\ndef nmr_test(sd, sel):\n    rows = per_image(sd, sel)\n    keep = [(np.mean(h), np.mean(t_)) for h, t_, den in rows if len(h) >= 0.05 * den and len(t_) >= 0.05 * den and len(h) and len(t_)]\n    if len(keep) < 3:\n        return np.nan, np.nan, np.nan, len(keep)\n    lh = np.array([k[0] for k in keep]); lt = np.array([k[1] for k in keep])\n    return np.exp(lh.mean()), np.exp(lt.mean()), pvc8.boot_paired_t(lh - lt, rng, alternative=\"less\")[1], len(keep)\nTAB = {}\nk126 = np.where(S126)[0]\nf = F1F0[MOD[MAIN_SD][\"idx\"][k126]]\nmed = np.nanmedian(f)\nlow = np.zeros(len(S126), bool); high = low.copy()\nlow[k126[f <= med]] = True; high[k126[f > med]] = True\nfor lab, sel in ((\"full population\", np.ones(len(S126), bool)), (\"least phase-sensitive half\", low), (\"most phase-sensitive half\", high)):\n    a_ = PQ[MAIN_SD][\"standard\"][MAIN_RD][sel]; b_ = PQ[MAIN_SD][\"flexible\"][MAIN_RD][sel]\n    ok = np.isfinite(a_) & np.isfinite(b_) & ~FAILED[MAIN_SD][\"standard\"][sel] & ~FAILED[MAIN_SD][\"flexible\"][sel]\n    p_pq = pvc8.boot_paired_t(b_[ok] - a_[ok], rng, alternative=\"greater\")[1]\n    x = class_mr(MAIN_SD, sel)[:, :2]; okm = np.isfinite(x).all(1) & (x > 0).all(1)\n    p_mr = pvc8.boot_paired_t(np.log(x[okm, 0]) - np.log(x[okm, 1]), rng, alternative=\"less\")[1]\n    n_h, n_t, p_n, n_img = nmr_test(MAIN_SD, sel)\n    TAB[lab] = dict(pq=(b_[ok].mean(), a_[ok].mean(), p_pq), mr=(pvc8.gmean(x[okm, 0]), pvc8.gmean(x[okm, 1]), p_mr), nmr=(n_h, n_t, p_n, n_img))\n    print(f\"{lab:27s} n={sel.sum():3d}: PQ flexible {b_[ok].mean():.3f} standard {a_[ok].mean():.3f} p={p_pq:.4f}; \"\n          f\"MR hom {pvc8.gmean(x[okm, 0]):.3f} het {pvc8.gmean(x[okm, 1]):.3f} p={p_mr:.4f}; \"\n          f\"NMR hom {n_h:.3f} het {n_t:.3f} p={p_n:.4f} ({n_img} images)\")\n''', tags=[\"claim:supp-table1-robustness\"])\n\n# ---------------- supp-fig1\nmd(r'''\n## supp-fig1-center-model\n\n> A center model without normalization predicts responses barely better than the null model (mean\n> prediction quality 0.13, c.i. 0.06 to 0.21), and the flexible model outperforms the standard\n> model for every alternative surround and normalization form tested (p < 0.0001).\n\nCentre model: alpha E_RF^n. Surround variants 1 to 4 (filters) are run; variants 5 to 7\n(location gains, Lp norm, free exponents) are not.\n''')\n\ncode(r'''\nrng = rng_for(\"supp-fig1-center-model\")\nfor rd in (MAIN_RD, (\"fano\", \"sampling\", \"large\", \"pooled\"), (\"fano\", \"plain\", \"both\", \"pooled\"), (\"fano\", \"plain\", \"large\", \"pairs\")):\n    m, ci, n, nd, med = pq_summary(MAIN_SD, \"center\", S126, rd, rng)\n    print(f\"centre model {rd}: mean {m:.3f} 68% c.i. {fmt_ci(ci)} median {med:.3f} n={n} (dropped {nd})\")\nm, ci, n, nd, med = pq_summary(MAIN_SD, \"center\", subset(MAIN_SD, (\"b\", None)), MAIN_RD)\nprint(f\"centre model, selection (b): mean {m:.3f}\")\nSF1 = {}\nfor v in (\"\", \"_v1\", \"_v2\", \"_v3\", \"_v4\"):\n    a_ = PQ[MAIN_SD][\"standard\" + v][MAIN_RD][S126]; b_ = PQ[MAIN_SD][\"flexible\" + v][MAIN_RD][S126]\n    ok = np.isfinite(a_) & np.isfinite(b_) & ~FAILED[MAIN_SD][\"standard\" + v][S126] & ~FAILED[MAIN_SD][\"flexible\" + v][S126]\n    t_, p = pvc8.boot_paired_t(b_[ok] - a_[ok], rng, alternative=\"greater\")\n    SF1[v or \"main\"] = (a_[ok].mean(), b_[ok].mean(), p)\n    print(f\"surround {v or 'main'}: standard {a_[ok].mean():.3f} flexible {b_[ok].mean():.3f} p={p:.4f} n={ok.sum()}\")\n''', tags=[\"claim:supp-fig1-center-model\"])\n\n# ---------------- supp-fig3\nmd(r'''\n## supp-fig3-random-gating\n\n> A flexible model with random inference about homogeneity is no better than the standard model\n> (prediction quality 0.5, c.i. 0.42 to 0.56; p = 0.41).\n\nRandom gates: (a) each neuron's gates shuffled across its images, (b) drawn with probability 0.5.\nPaired one-sided bootstrap t-test of random-gate minus standard prediction quality, p < 0.05 finds\nan effect. Gates drawn under the claim's seed and four more.\n''')\n\ncode(r'''\nSF3 = {}\nfor kind in (\"shuffle\", \"bern\"):\n    for k, sdk in enumerate((0, 1000, 2000, 3000, 4000)):\n        rng = rng_for(\"supp-fig3-random-gating\", sdk + 1)\n        a_ = PQ[MAIN_SD][\"standard\"][MAIN_RD][S126]; b_ = PQ[MAIN_SD][f\"random_{kind}_s{k}\"][MAIN_RD][S126]\n        ok = np.isfinite(a_) & np.isfinite(b_) & ~FAILED[MAIN_SD][\"standard\"][S126] & ~FAILED[MAIN_SD][f\"random_{kind}_s{k}\"][S126]\n        t_, p = pvc8.boot_paired_t(b_[ok] - a_[ok], rng, alternative=\"greater\")\n        bb = b_[ok][rng.integers(0, ok.sum(), size=(10000, ok.sum()))].mean(1)\n        SF3[(kind, sdk)] = (b_[ok].mean(), p)\n        print(f\"{kind:7s} seed +{sdk:4d}: random-gate {b_[ok].mean():.3f} 68% c.i. {fmt_ci(np.quantile(bb, [0.16, 0.84]))} \"\n              f\"standard {a_[ok].mean():.3f} p={p:.4f} n={ok.sum()}\")\n''', tags=[\"claim:supp-fig3-random-gating\"])\n\n# ---------------- supp-fig2a\nmd(r'''\n## supp-fig2a-probabilities-bimodal\n\n> Inferred probabilities of homogeneity for the experimental images are usually near 0 or 1, which\n> justified a binary gate; using the probability itself as the gate did not improve predictions.\n\nOver the subset's modelled neuron-image pairs (large images, and small images as a variant).\n''')\n\ncode(r'''\nrng = rng_for(\"supp-fig2a-probabilities-bimodal\")\npl = np.concatenate([PL[MOD[MAIN_SD][\"idx\"][k], MOD[MAIN_SD][\"jobs\"][k][\"pairs\"]] for k in np.where(S126)[0]])\nps = np.concatenate([PS[MOD[MAIN_SD][\"idx\"][k], MOD[MAIN_SD][\"jobs\"][k][\"pairs\"]] for k in np.where(S126)[0]])\nfor lab, v in ((\"large\", pl), (\"small\", ps)):\n    print(f\"{lab}: {len(v)} pairs; within 0.1 of 0 or 1: {np.mean((v < 0.1) | (v > 0.9)):.3f}; within 0.05: \"\n          f\"{np.mean((v < 0.05) | (v > 0.95)):.3f}; above 0.5: {np.mean(v > 0.5):.3f}\")\nprint(\"histogram of large-image P (10 bins):\", np.histogram(pl, bins=10, range=(0, 1))[0])\na_ = PQ[MAIN_SD][\"flexible\"][MAIN_RD][S126]; b_ = PQ[MAIN_SD][\"prob\"][MAIN_RD][S126]\nok = np.isfinite(a_) & np.isfinite(b_) & ~FAILED[MAIN_SD][\"flexible\"][S126] & ~FAILED[MAIN_SD][\"prob\"][S126]\nt_, p = pvc8.boot_paired_t(b_[ok] - a_[ok], rng, alternative=\"greater\")\nprint(f\"probability gate {b_[ok].mean():.3f} vs binary gate {a_[ok].mean():.3f}, one-sided p={p:.4f}, n={ok.sum()}\")\n''', tags=[\"claim:supp-fig2a-probabilities-bimodal\"])\n\ncode(r'''\nprint(f\"total run time {time.time() - T0:.0f} s; peak memory {resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6:.1f} GB\")\n''')\n\nmd(r'''\n## Summary\n\n(written after the run)\n''')\n\nnb = nbf.v4.new_notebook()\nnb.cells = cells\nnb.metadata[\"kernelspec\"] = {\"name\": \"python3\", \"display_name\": \"Python 3\", \"language\": \"python\"}\nnbf.write(nb, sys.argv[1])\n"
}
```

```
File created successfully at: /tmp/claude-1001/build_nb.py (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd $TMPDIR && python3 - <<'EOF'
p='build_nb.py'; s=open(p).read()
old_start=s.index("# Clock check: spikes and stimulus share a clock.")
old_end=s.index("    print(f\"session {s:02d} population rate")
s=s[:old_start]+'''# Clock check, time course: per session, the trial-summed PSTH of the centred neurons in 10 ms
# bins from onset, and the difference between each neuron's 20 most and 20 least effective small
# images (ranked on the 50-150 ms counts of odd trials). Both should be flat in the first bins,
# before the response latency, and rise inside the 50-150 ms window.
print("bins (ms from onset):", [f"{10 * b}-{10 * b + 10}" for b in range(0, 20, 2)])
for s, d in D.items():
    ic = np.where(d["indcent"])[0]
    ps = d["psth"][ic][:, 0:540:2].astype(float)        # [n, 270, bins], summed over trials
    r_odd = d["resp"][ic][:, 0:540:2, 1::2].sum(-1)
    best = np.argsort(-r_odd, 1)[:, :20]
    worst = np.argsort(r_odd, 1)[:, :20]
    ii = np.arange(len(ic))[:, None]
    diff = (ps[ii, best].mean(1) - ps[ii, worst].mean(1)).mean(0) / 20 / 0.01  # spikes/s per neuron
    pop = ps.mean((0, 1)) / 20 / 0.01
'''+s[old_end:]
s=s.replace('''tot = agree = {}
rows = []''','''rows = []''')
s=s.replace('''def fano_of(job):
    p = job["pairs"]
    return None  # filled below from the data

''','')
s=s.replace('''            lo, hi = np.nanpercentile(np.where(np.isfinite(lb), lb, np.nan), [2.5, 97.5], axis=1)''','''            lo, hi = np.percentile(np.nan_to_num(lb, nan=0.0, posinf=1e3, neginf=-1e3), [2.5, 97.5], axis=1)''')
s=s.replace('''nbf.write(nb, sys.argv[1])''','''if len(sys.argv) > 2 and sys.argv[2] == "test":
    for c in nb.cells:
        if "jobs, idx = jobs_for(sd, variants)" in c.source:
            c.source = c.source.replace("jobs, idx = jobs_for(sd, variants)", "jobs, idx = jobs_for(sd, variants); jobs, idx = jobs[:45], idx[:45]")
nbf.write(nb, sys.argv[1])''')
open(p,'w').write(s)
EOF
. dev/bin/activate && python build_nb.py $TMPDIR/test.ipynb test && python build_nb.py entries/coen-cagli-2015/reproduce_coen_cagli_2015.ipynb && date -u && cd entries/coen-cagli-2015 && (time jupyter nbconvert --to notebook --execute --ExecutePreprocessor.timeout=3000 --output $TMPDIR/test_out.ipynb $TMPDIR/test.ipynb) 2>&1 | tail -15
```

```
Sun Dec 13 23:40:11 UTC 2026
[32m      4[39m os.environ.setdefault([33m"MKL_NUM_THREADS"[39m, [33m"1"[39m)
[32m      5[39m [38;5;28;01mimport[39;00m time, resource, warnings
[32m      6[39m [38;5;28;01mimport[39;00m numpy [38;5;28;01mas[39;00m np
[32m      7[39m [38;5;28;01mfrom[39;00m scipy [38;5;28;01mimport[39;00m stats
[32m----> [39m[32m8[39m [38;5;28;01mimport[39;00m pvc8
[32m      9[39m 
[32m     10[39m warnings.filterwarnings([33m"ignore"[39m, category=RuntimeWarning)
[32m     11[39m PAPER = [33m"coen-cagli-2015"[39m

[31mModuleNotFoundError[39m: No module named 'pvc8'


real	0m3.595s
user	0m3.034s
sys	0m0.190s
```

**Agent calls Bash**

```bash
. $TMPDIR/dev/bin/activate && cp $TMPDIR/test.ipynb ./_test.ipynb && (time jupyter nbconvert --to notebook --execute --ExecutePreprocessor.timeout=3000 --output $TMPDIR/test_out.ipynb _test.ipynb) 2>&1 | tail -25; rm -f _test.ipynb
```

```
[NbConvertApp] Converting notebook _test.ipynb to notebook
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
[NbConvertApp] Writing 153057 bytes to /tmp/claude-1001/test_out.ipynb

real	9m25.722s
user	22m57.198s
sys	0m9.381s
```

**Agent calls Bash**

```bash
cd $TMPDIR && python3 -c "
import json
nb=json.load(open('test_out.ipynb'))
for c in nb['cells']:
  if c['cell_type']!='code': continue
  tags=c['metadata'].get('tags',[])
  out=''.join(''.join(o.get('text','')) if 'text' in o else str(o.get('data',{}).get('text/plain',''))+str(o.get('ename',''))+str(o.get('evalue','')) for o in c['outputs'])
  print('=== ',tags); print(out[:3500])
" > test_out.txt; wc -l test_out.txt; head -c 20000 test_out.txt
```

```
546 test_out.txt
===  []

===  []
session 01: md5 da2639f93a1ac778e8ff6e0747e67853 matches checksums.md5: True; CRC-32 equals kohn_data.zip member: True
session 02: md5 3af25f9d950d9445d9b6534b05b8b49f matches checksums.md5: True; CRC-32 equals kohn_data.zip member: True
session 03: md5 afae73b9c4e5b76aedee7ae1dfbead9b matches checksums.md5: True; CRC-32 equals kohn_data.zip member: True
session 04: md5 1f259117eea6ecce1362cbcbc88f6f3c matches checksums.md5: True; CRC-32 equals kohn_data.zip member: True
session 05: md5 5e550dae6c31749701bb16e1acc5d97f matches checksums.md5: True; CRC-32 equals kohn_data.zip member: True
session 06: md5 2a6469f275a07caf3c48c95bd11fb6eb matches checksums.md5: True; CRC-32 equals kohn_data.zip member: True
session 07: md5 6720448e0c5ff1b1cd62095b1cd847f7 matches checksums.md5: True; CRC-32 equals kohn_data.zip member: True
session 08: md5 2b31ed913332f5a2607b41ec1d00d887 matches checksums.md5: True; CRC-32 equals kohn_data.zip member: True
session 09: md5 908148cac60e634e331cd5de6caeed6f matches checksums.md5: True; CRC-32 equals kohn_data.zip member: True
session 10: md5 e632c5e92f650240036b1d1920548a5a matches checksums.md5: True; CRC-32 equals kohn_data.zip member: True
loaded in 27 s; peak memory 2.9 GB

===  ['sanity']
session animal channels INDCENT tuning>0 stim trials ms_on ms_blank  large_px  RF_SPATIAL
      1      1      102      26       25  956     20   106      211       319  present
      2      2      112      37       37  956     20   106      211       319  present
[... 278 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && sed -n '/claim:fig2-standard-model/,$p' test_out.txt | cut -c1-220
```

```
===  ['claim:fig2-standard-model']
SD spont selection c reading ('fano', 'plain', 'large', 'pairs'): mean -1023.629  median -24.000 n=26 (dropped 0)
SD spont selection c reading ('fano', 'plain', 'both', 'pairs'): mean   -8.867  median -2.281 n=26 (dropped 0)
SD spont selection c reading ('fano', 'sampling', 'large', 'pairs'): mean    1.847  median 0.846 n=26 (dropped 0)
SD spont selection c reading ('fano', 'sampling', 'both', 'pairs'): mean    0.048  median 0.105 n=26 (dropped 0)
SD spont selection c reading ('one', 'plain', 'large', 'pairs'): mean -1023.629  median -24.000 n=26 (dropped 0)
SD spont selection c reading ('one', 'plain', 'both', 'pairs'): mean   -8.867  median -2.281 n=26 (dropped 0)
SD spont selection c reading ('one', 'sampling', 'large', 'pairs'): mean   -1.416  median 0.649 n=26 (dropped 0)
SD spont selection c reading ('one', 'sampling', 'both', 'pairs'): mean   -1.211  median 0.235 n=26 (dropped 0)
SD spont selection c reading ('fano', 'plain', 'large', 'pooled'): mean    0.459 [0.424, 0.493] median 0.492 n=26 (dropped 0)
SD spont selection c reading ('fano', 'plain', 'both', 'pooled'): mean    0.344  median 0.366 n=26 (dropped 0)
SD spont selection c reading ('fano', 'sampling', 'large', 'pooled'): mean    0.500  median 0.550 n=26 (dropped 0)
SD spont selection c reading ('fano', 'sampling', 'both', 'pooled'): mean    0.403  median 0.414 n=26 (dropped 0)
SD spont selection c reading ('one', 'plain', 'large', 'pooled'): mean    0.459  median 0.492 n=26 (dropped 0)
SD spont selection c reading ('one', 'plain', 'both', 'pooled'): mean    0.344  median 0.366 n=26 (dropped 0)
SD spont selection c reading ('one', 'sampling', 'large', 'pooled'): mean    0.493  median 0.534 n=26 (dropped 0)
SD spont selection c reading ('one', 'sampling', 'both', 'pooled'): mean    0.392  median 0.411 n=26 (dropped 0)
SD spont selection b reading ('fano', 'plain', 'large', 'pooled'): mean    0.460 [0.429, 0.491] median 0.490 n=35 (dropped 0)
SD spont selection a read
[... 235 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cd $TMPDIR && . dev/bin/activate && uv pip install -q pypdf 2>&1|tail -1; python -c "
from pypdf import PdfReader
r=PdfReader('paper/10.1038-nn.4128.supp-NIHMS721927-supplement-2.pdf')
t='\n'.join(p.extract_text() for p in r.pages)
i=t.find('Supplementary Modeling 2'); print(len(t)); print(t[t.find('heuristic')-3000:t.find('heuristic')+3000])
" | head -150
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR && python3 - <<'EOF'
p='build_nb.py'; s=open(p).read()
old='''        x, y = stats.rankdata(img[ok]), stats.rankdata(g[ok])
        null = np.array([np.corrcoef(x, rng.permutation(y))[0, 1] for _ in range(10000)])
        p = (np.sum(np.abs(null) >= abs(rho)) + 1) / (10000 + 1)'''
new='''        p = perm_p(img[ok], g[ok], rng)'''
assert old in s; s=s.replace(old,new)
old='''rng = rng_for("fig1b-grating-correlation")
FIG1B = {}'''
new='''def perm_p(a, b, rng, n=100000, chunk=10000):
    """Two-tailed permutation test of Spearman's rho (100,000 permutations, so that p < 0.0001
    can be resolved; the number is not given in the paper)."""
    x = stats.rankdata(a); y = stats.rankdata(b)
    x = (x - x.mean()) / np.linalg.norm(x - x.mean()); y = (y - y.mean()) / np.linalg.norm(y - y.mean())
    r0 = x @ y
    cnt = 0
    for k in range(0, n, chunk):
        perm = np.argsort(rng.random((chunk, len(y))), axis=1)
        cnt += np.sum(np.abs(y[perm] @ x) >= abs(r0) - 1e-12)
    return (cnt + 1) / (n + 1)

rng = rng_for("fig1b-grating-correlation")
FIG1B = {}'''
s=s.replace(old,new)
s=s.replace('''Two-tailed permutation test with 10,000 permutations (standard number).''','''Two-tailed permutation test with 100,000 permutations (the number is not given; 100,000 resolve
p < 0.0001).''')
# finding phomog share, inserted before sel-126 markdown
old='''# ---------------- sel-126'''
s=s.replace("\n# ---------------- sel-126", '''
code(r\'\'\'
# finding-phomog-share: with the files' P_HOMOG and the Methods' threshold (large image P > 0.5),
# nearly every image is homogeneous for every neuron; the paper's Figure 5 sorts neurons from
# mostly heterogeneous to mostly homogeneous image sets.
sh = np.array([(PL[i, j["pairs"]] > 0.5).mean() for i, j in zip(MOD[MAIN_SD]["idx"], MOD[MAIN_SD]["jobs"])])
print(f"modelled neurons: {len(sh)}; share of their images with large-image P > 0.5: median {np.median(sh):.3f}, "
      f"min {sh.min():.3f}, max {sh.max():.3f}; neurons with under half homogeneous: {(sh < 0.5).sum()}")
allp = np.concatenate([PL[i, j["pairs"]] for i, j in zip(MOD[MAIN_SD]["idx"], MOD[MAIN_SD]["jobs"])])
print(f"all modelled neuron-image pairs: {len(allp)}, share with P > 0.5: {np.mean(allp > 0.5):.3f}")
\'\'\', tags=["finding-phomog-share"])

# ---------------- sel-126''',1)
# MAIN_SD defined later than finding cell: move definition earlier -> define MAIN_SD in model cell
s=s.replace('''MOD = {}
for sd, variants in (("spont", True), ("resp", False)):''','''MAIN_SD = "spont"
MOD = {}
for sd, variants in (("spont", True), ("resp", False)):''')
# seed sensitivity cell before total runtime
old='''code(r\'\'\'
print(f"total run time'''
new='''md(r\'\'\'
## Seed sensitivity

The main reading of each claim whose numbers depend on random draws, recomputed with the
generator of the claim's seed plus 1000, 2000, 3000 and 4000 (the claim's own seed is above).
\'\'\')

code(r\'\'\'
def q_paired(x, rng, alt="less"):
    ok = np.isfinite(x).all(1) & (x > 0).all(1)
    return pvc8.boot_paired_t(np.log(x[ok, 0]) - np.log(x[ok, 1]), rng, alternative=alt)[1]
SEEDS = {}
for k in (1000, 2000, 3000, 4000):
    out = {}
    img = np.array([pvc8.gmean(r) for r in np.where(RESP["spont"], MR["drop"], np.nan)])
    g = GR[("a", "mean")]; ok = SEL["spont"] & np.isfinite(img) & np.isfinite(g)
    out["fig1b p"] = perm_p(img[ok], g[ok], rng_for("fig1b-grating-correlation", k))
    r = nmr_boot("spont", ("a", "mean"), rng_for("fig1c-significant-weaker", k))
    sig = r[:, 1] < 0.05
    out["fig1c-significant n, frac"] = (int(sig.sum()), round(float((r[sig, 0] > 0).mean()), 3))
    out["fig3a median p"] = q_paired(split_mr(MAIN_SD, S126, "median"), rng_for("fig3a-surround-drive", k))
    out["fig3a 1SD p"] = q_paired(split_mr(MAIN_SD, S126, "1sd"), rng_for("fig3a-surround-drive", k))
    a_ = PQ[MAIN_SD]["standard"][MAIN_RD][S126]; b_ = PQ[MAIN_SD]["flexible"][MAIN_RD][S126]
    okp = np.isfinite(a_) & np.isfinite(b_) & ~FAILED[MAIN_SD]["standard"][S126] & ~FAILED[MAIN_SD]["flexible"][S126]
    out["fig5b p"] = pvc8.boot_paired_t(b_[okp] - a_[okp], rng_for("fig5b-flexible-better", k), alternative="greater")[1]
    out["fig6a p"] = q_paired(class_mr(MAIN_SD, S126)[:, :2], rng_for("fig6a-homogeneous-more-suppressive", k))
    hx = class_mr(MAIN_SD, S126)[:, :2]; dx = split_mr(MAIN_SD, S126, "median")
    okh = np.isfinite(hx).all(1) & (hx > 0).all(1) & np.isfinite(dx).all(1) & (dx > 0).all(1)
    out["homogeneity-beats-drive p"] = pvc8.boot_paired_t((np.log(hx[okh, 1]) - np.log(hx[okh, 0])) - (np.log(dx[okh, 1]) - np.log(dx[okh, 0])),
                                                          rng_for("homogeneity-beats-drive", k), alternative="greater")[1]
    rng3b = rng_for("fig3b-drive-within-class", k)
    out["fig3b p hom, het"] = (q_paired(split_within(MAIN_SD, S126, "median", "hom", True), rng3b),
                               q_paired(split_within(MAIN_SD, S126, "median", "het", True), rng3b))
    keep = ROWS7[(MAIN_SD, "c", ("a", "mean"), "a", "paper")]
    if keep:
        lh = np.array([q[0] for q in keep]); lt = np.array([q[1] for q in keep])
        out["fig7d p"] = pvc8.boot_paired_t(lh - lt, rng_for("fig7d-same-image-across-neurons", k), alternative="less")[1]
        rng7 = rng_for("fig7e-per-image", k)
        out["fig7e n significant"] = sum(pvc8.boot_unpaired_t(np.array(h), np.array(t_), rng7)[1] < 0.05
                                         for mh, mt, h, t_ in keep if len(h) >= 2 and len(t_) >= 2)
    rng6 = rng_for("fig6b-per-neuron", k); n6 = 0
    for kk in np.where(S126)[0]:
        i = MOD[MAIN_SD]["idx"][kk]; imgs = MOD[MAIN_SD]["jobs"][kk]["pairs"]
        lm = np.log(MR["drop"][i, imgs]); h = hom_mask(i, imgs)
        a6, b6 = lm[h][np.isfinite(lm[h])], lm[~h][np.isfinite(lm[~h])]
        if len(a6) >= 2 and len(b6) >= 2:
            n6 += pvc8.boot_unpaired_t(a6, b6, rng6)[1] < 0.05
    out["fig6b n significant"] = int(n6)
    b2 = PQ[MAIN_SD]["prob"][MAIN_RD][S126]; f2 = PQ[MAIN_SD]["flexible"][MAIN_RD][S126]
    ok2 = np.isfinite(b2) & np.isfinite(f2) & ~FAILED[MAIN_SD]["prob"][S126] & ~FAILED[MAIN_SD]["flexible"][S126]
    out["supp-fig2a p"] = pvc8.boot_paired_t(b2[ok2] - f2[ok2], rng_for("supp-fig2a-probabilities-bimodal", k), alternative="greater")[1]
    rng1 = rng_for("supp-fig1-center-model", k); pv = []
    for v in ("", "_v1", "_v2", "_v3", "_v4"):
        a1 = PQ[MAIN_SD]["standard" + v][MAIN_RD][S126]; b1 = PQ[MAIN_SD]["flexible" + v][MAIN_RD][S126]
        ok1 = np.isfinite(a1) & np.isfinite(b1) & ~FAILED[MAIN_SD]["standard" + v][S126] & ~FAILED[MAIN_SD]["flexible" + v][S126]
        pv.append(round(pvc8.boot_paired_t(b1[ok1] - a1[ok1], rng1, alternative="greater")[1], 4))
    out["supp-fig1 p per surround"] = pv
    SEEDS[k] = out
    print(f"seed +{k}:", {kk: (round(v, 5) if isinstance(v, float) else v) for kk, v in out.items()})
\'\'\')

code(r\'\'\'
print(f"total run time'''
assert old in s; s=s.replace(old,new)
open(p,'w').write(s)
EOF
grep -n "MAIN_SD = " build_nb.py | head
```

```
613:MAIN_SD = "spont"
710:MAIN_SD = "spont"
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd entries/coen-cagli-2015 && cat > requirements.in <<'EOF'
aiohttp
fsspec
numpy
pyrtools
requests
scipy
EOF
cat > entry.yaml <<'EOF'
schema_version: 1
name: coen-cagli-2015
type: reproduction
title: Flexible gating of surround suppression in macaque V1 (Coen-Cagli, Kohn and Schwartz 2015)
description: Tests the findings of Coen-Cagli, Kohn and Schwartz (2015) on CRCNS pvc-8, which holds
  Utah-array recordings from V1 of three anesthetized macaques shown 270 natural images at two sizes
  and static gratings, with the filters and the per-image probabilities of homogeneity of the paper's
  model. It measures surround suppression by natural images, fits the standard and flexible
  normalization models, and compares suppression for images inferred homogeneous and heterogeneous.
  The added experiments with synthetic images (Supplementary Figures 2c and 5) are not in the data set.
license: Apache-2.0
notebooks:
- path: reproduce_coen_cagli_2015.ipynb
  title: Reproducing Coen-Cagli, Kohn and Schwartz (2015) from CRCNS pvc-8
  runtime_minutes: 40
helpers:
- pvc8.py
related:
- id: crcns:pvc-8/unversioned
  relation: uses_data
- id: doi:10.1038/nn.4128
  relation: reproduces
EOF
cd $TMPDIR && . dev/bin/activate && python build_nb.py entries/coen-cagli-2015/reproduce_coen_cagli_2015.ipynb && cd  && sed -n 1,80p tools/entry.py | head -80; python tools/entry.py --help 2>&1 | tail -20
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
[... 80 more lines not kept]
```

**Agent calls Bash**

```bash
sed -i 's|^The files are streamed from the public S3 bucket into memory (no disk copy).|Data set: crcns:pvc-8/unversioned (doi:10.6080/K0SB43P8). The files are streamed from the\npublic S3 bucket into memory (no disk copy).|' entries/coen-cagli-2015/pvc8.py && head -20 entries/coen-cagli-2015/pvc8.py | tail -6 && python tools/entry.py lock entries/coen-cagli-2015 2>&1 | tail -5 && python tools/entry.py check entries/coen-cagli-2015 2>&1 | tail -20
```

```
import io
import zlib

import fsspec
import numpy as np
import scipy.io as sio
wrote coen-cagli-2015/requirements.lock.txt (Python 3.13, with hashes)
0 error(s)
```

**Agent calls Bash**

```bash
grep -n "Data set" entries/coen-cagli-2015/pvc8.py | head -3; grep -c . entries/coen-cagli-2015/requirements.lock.txt; date -u; (time python tools/entry.py run entries/coen-cagli-2015 --max-minutes 70) 2>&1 | tail -15
```

```
12:Data set: crcns:pvc-8/unversioned (doi:10.6080/K0SB43P8). The files are streamed from the
1537
Sun Dec 13 23:51:28 UTC 2026
Installed kernelspec registry-coen-cagli-2015 in executed/coen-cagli-2015/.venv/share/jupyter/kernels/registry-coen-cagli-2015
pass  reproduce_coen_cagli_2015.ipynb  (1551 s)

real	25m51.958s
user	69m48.881s
sys	0m11.360s
```

**Agent calls Bash**

```bash
date -u; ls executed/coen-cagli-2015/; python3 -c "
import json
nb=json.load(open('executed/coen-cagli-2015/reproduce_coen_cagli_2015.ipynb'))
for c in nb['cells']:
  if c['cell_type']!='code': continue
  tags=c['metadata'].get('tags',[])
  out=''.join(''.join(o.get('text','')) if 'text' in o else str(o.get('data',{}).get('text/plain',''))+str(o.get('ename',''))+str(o.get('evalue','')) for o in c['outputs'])
  print('=== ',tags); print(out)
" > $TMPDIR/run1.txt; sed -n '/finding-phomog-share/,/claim:fig3a/p' $TMPDIR/run1.txt | cut -c1-200
```

```
Mon Dec 14 00:17:24 UTC 2026
reproduce_coen_cagli_2015.ipynb
result.json
===  ['finding-phomog-share']
modelled neurons: 271; share of their images with large-image P > 0.5: median 0.938, min 0.538, max 1.000; neurons with under half homogeneous: 0
all modelled neuron-image pairs: 24105, share with P > 0.5: 0.915

===  ['claim:sel-126-modulated']
SD 'spont': 271 modelled neurons
   (a) cross-validated, per reading (variance, oracle, scoring, averaging): 
       ('fano', 'plain', 'large', 'pairs'): 107
       ('fano', 'plain', 'both', 'pairs'): 137
       ('fano', 'sampling', 'large', 'pairs'): 179
       ('fano', 'sampling', 'both', 'pairs'): 167
       ('one', 'plain', 'large', 'pairs'): 107
       ('one', 'plain', 'both', 'pairs'): 137
       ('one', 'sampling', 'large', 'pairs'): 154
       ('one', 'sampling', 'both', 'pairs'): 162
       ('fano', 'plain', 'large', 'pooled'): 154
       ('fano', 'plain', 'both', 'pooled'): 161
[... 123 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '/claim:fig3a/,$p' $TMPDIR/run1.txt | cut -c1-180 | grep -v "^SD spont sel [ab] .*script\|^SD resp sel [ab]" | head -230
```

```
===  ['claim:fig3a-surround-drive']
SD spont sel c median split, strong vs weak: 0.646 vs 0.695, n=147 (dropped 0), one-sided p=0.0000
SD spont sel c mean split, strong vs weak: 0.646 vs 0.690, n=147 (dropped 0), one-sided p=0.0003
SD spont sel c +1 SD vs -1 SD: 0.634 vs 0.698, n=145 (dropped 2), one-sided p=0.0016
SD spont sel b median split, strong vs weak: 0.651 vs 0.694, n=205 (dropped 0), one-sided p=0.0000
SD spont sel b mean split, strong vs weak: 0.647 vs 0.691, n=205 (dropped 0), one-sided p=0.0000
SD spont sel b +1 SD vs -1 SD: 0.636 vs 0.692, n=198 (dropped 7), one-sided p=0.0004
SD spont sel a median split, strong vs weak: 0.653 vs 0.690, n=154 (dropped 0), one-sided p=0.0005
SD spont sel a mean split, strong vs weak: 0.647 vs 0.689, n=154 (dropped 0), one-sided p=0.0010
SD spont sel a +1 SD vs -1 SD: 0.635 vs 0.685, n=151 (dropped 3), one-sided p=0.0149
SD resp sel c median split, strong vs weak: 0.678 vs 0.731, n=122 (dropped 0), one-sided p=0.0000
SD resp sel c mean split, strong vs weak: 0.676 vs 0.735, n=122 (dropped 0), one-sided p=0.0000
SD resp sel c +1 SD vs -1 SD: 0.654 vs 0.747, n=117 (dropped 5), one-sided p=0.0000

===  ['claim:fig6a-homogeneous-more-suppressive']
SD spont sel c rule paper/large zero drop: hom vs het: 0.684 vs 0.672, n=120 (dropped 27), one-sided p=0.7445
SD spont sel c rule paper/large zero floor: hom vs het: 0.681 vs 0.671, n=120 (dropped 27), one-sided p=0.7036
SD spont sel c rule script/large zero drop: hom vs het: 0.647 vs 0.682, n=104 (dropped 43), one-sided p=0.0956
SD spont sel c rule script/large zero floor: hom vs het: 0.647 vs 0.679, n=104 (dropped 43), one-sided p=0.1223
SD spont sel c rule paper/small zero drop: hom vs het: 0.629 vs 0.660, n=134 (dropped 13), one-sided p=0.0497
[... 158 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '/claim:fig1b/,/claim:fig1c-nmr/p;/seed +1000/,/seed +4000/p' $TMPDIR/run1.txt | cut -c1-900 | head -60; grep -A8 "claim:fig1c-significant" $TMPDIR/run1.txt; grep -A3 "spont  drop   a    mean" $TMPDIR/run1.txt | head -3
```

```
===  ['claim:fig1b-grating-correlation']
SD     grating        n    rho     p(perm, two-tailed)
spont  a    mean    293  0.374  0.00001
spont  a    best    293  0.178  0.00213
spont  b43  mean    293  0.169  0.00427
spont  b43  best    293  0.243  0.00004
spont  b71  mean    293  -0.144  0.01311
spont  b71  best    293  0.036  0.54380
resp   a    mean    247  0.317  0.00001
resp   a    best    247  0.234  0.00015
resp   b43  mean    247  0.094  0.13897
resp   b43  best    247  0.172  0.00715
resp   b71  mean    247  -0.117  0.06929
resp   b71  best    247  0.015  0.80834
grating MR, reading (a, mean): median 0.514 range 0.056 - 1.557 ; neurons with no grating MR (zero small response): 0
animal 1: n=24, rho=0.430
animal 2: n=173, rho=0.300
animal 3: n=96, rho=0.355
readings within 0.42 +/- 0.042 and p < 0.0001: []

[... 26 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cat attempts/fouke-2025-01.yaml | head -150; ls schemas
```

```
Mon Dec 14 00:18:22 UTC 2026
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
[... 136 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '150,400p' attempts/fouke-2025-01.yaml | grep -v "^    " | head -80; grep -n "blocked_by\|^findings\|^- kind\|about:\|severity\|output: finding\|assumed\|seed_sensitive\|missing_datasets\|questions" attempts/fouke-2025-01.yaml | head -30
```

```
outcome: not_reproduced
  notebook: reproduce_fouke_2025.ipynb
  output: claim:fig1h-zf-higher-angular-acceleration
  notes: With angular acceleration as the Methods define it, DC are higher than ZF for all nine
  deviations:
  - Follows the Methods' definition (degrees per second squared) on heading resampled to 30 Hz;
  - Heading is taken from the cumulative sum of `f0_vtheta`, as the code does; in DC files it does
- claim: figs1e-dc-respond-less-monocular
  outcome: reproduced
  notebook: reproduce_fouke_2025.ipynb
  output: claim:figs1e-dc-respond-less-monocular
  notes: Species effect F = 23.3, p = 2.5e-06. DC turn less toward the stimulus than ZF for
  deviations:
  - Codes 9 and 11 are assigned as the figure code has them; the stimulus software's conversion
- claim: fig1c-continuous-vs-bouts
  outcome: reproduced
  notebook: reproduce_fouke_2025.ipynb
  output: claim:fig1c-continuous-vs-bouts
  notes: The median-to-mean ratio of instantaneous speed is 0.306 in ZF (25 fish, 0.244 to 0.580)
  deviations:
[... 90 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -c "
import json; s=json.load(open('schemas/attempt.schema.json'))
def show(d,depth=0,path=''):
  if isinstance(d,dict):
    if 'properties' in d: print(path, 'props:', list(d['properties'].keys()), 'required:', d.get('required'))
    for k,v in d.items(): show(v,depth+1,path+'/'+k)
  elif isinstance(d,list):
    for i,v in enumerate(d): show(v,depth+1,path+f'[{i}]')
show(s)
" | head -40; grep -n '"enum"' -A12 schemas/attempt.schema.json | grep -v '^--$' | head -80
```

```
props: ['schema_version', 'id', 'datasets', 'missing_datasets', 'paper', 'date', 'entry', 'deprecated', 'provenance', 'outcomes', 'verifications', 'findings', 'reconciliation', 'inputs', 'findings_review'] required: ['schema_version', 'id', 'datasets', 'paper', 'date', 'provenance', 'outcomes']
/properties/datasets/items props: ['archive', 'id', 'version', 'modified', 'doi', 'relation'] required: ['archive', 'id', 'version', 'relation']
/properties/datasets/items/if props: ['archive'] required: None
/properties/datasets/items/then props: ['id'] required: None
/properties/missing_datasets/items props: ['archive', 'id', 'name', 'why'] required: ['why']
/properties/deprecated props: ['date', 'reason', 'superseded_by'] required: ['date', 'reason']
/properties/provenance props: ['kind', 'accountable', 'agent', 'runner', 'author_notes'] required: ['kind', 'accountable']
/properties/provenance/properties/accountable props: ['name', 'orcid', 'ror'] required: ['name']
/properties/provenance/properties/agent props: ['harness', 'model', 'protocol'] required: ['harness', 'model', 'protocol']
/properties/provenance/properties/runner props: ['platform', 'url'] required: ['platform']
/properties/outcomes/items props: ['claim', 'outcome', 'blocked_by', 'notes', 'notebook', 'output', 'measured', 'deviations', 'assumed', 'seed_sensitive', 'proposed'] required: ['claim', 'outcome']
/properties/outcomes/items/properties/proposed props: ['outcome', 'blocked_by', 'reason'] required: ['outcome', 'reason']
/properties/outcomes/items/allOf[0]/if props: ['outcome'] required: None
/properties/outcomes/items/allOf[1]/if props: ['assumed'] required: ['assumed']
/properties/outcomes/items/allOf[1]/then props: ['deviations', 'outcome'] required: ['deviations']
/properties/verifications/items props: ['date', 'kind', 'by', 'results', 'reviewed', 'findings'] required: ['date', 'kind', 'by', 'results']
/properties/verifications/items/properties/results/items props: ['claim', 'agrees', 'reason', 'resp
[... 91 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && python3 - <<'EOF'
p='build_nb.py'; s=open(p).read()
# fix fig5b distance and range printing
old='''for dn in ("_d0.5", "_d0.9"):
    a_ = PQ["spont"]["standard" + dn][MAIN_RD][S126]; b_ = PQ["spont"]["flexible" + dn][MAIN_RD][S126]
    print(f"distance {dn[2:]}: standard {np.nanmean(a_):.3f} flexible {np.nanmean(b_):.3f}")
v = PQ[MAIN_SD]["flexible"][MAIN_RD][S126]
print("flexible per-neuron range:", np.round(np.nanmin(v), 3), "to", np.round(np.nanmax(v), 3),
      "; neurons where flexible > standard:", int((v > PQ[MAIN_SD]["standard"][MAIN_RD][S126]).sum()), "of", S126.sum())'''
new='''for dn in ("_d0.5", "_d0.9"):
    a_ = PQ["spont"]["standard" + dn][MAIN_RD][S126]; b_ = PQ["spont"]["flexible" + dn][MAIN_RD][S126]
    ok = ~FAILED["spont"]["standard" + dn][S126] & ~FAILED["spont"]["flexible" + dn][S126]
    t_, p = pvc8.boot_paired_t(b_[ok] - a_[ok], rng, alternative="greater")
    print(f"distance {dn[2:]}: standard {a_[ok].mean():.3f} flexible {b_[ok].mean():.3f} p={p:.4f} n={ok.sum()} (failed {(~ok).sum()})")
v = PQ[MAIN_SD]["flexible"][MAIN_RD][S126]; okf = ~FAILED[MAIN_SD]["flexible"][S126]
print("failed flexible cross-validations:", (~okf).sum(), "; flexible per-neuron range without them:", np.round(v[okf].min(), 3), "to", np.round(v[okf].max(), 3),
      "; neurons where flexible > standard:", int((v[okf] > PQ[MAIN_SD]["standard"][MAIN_RD][S126][okf]).sum()), "of", okf.sum())'''
assert old in s; s=s.replace(old,new)
s=s.replace('''if len(sys.argv) > 2 and sys.argv[2] == "test":''','''import results_text
for i in range(len(nb.cells) - 1, -1, -1):
    for t in nb.cells[i].metadata.get("tags", []):
        if t.startswith("claim:") and t[6:] in results_text.RESULTS:
            nb.cells.insert(i + 1, nbf.v4.new_markdown_cell(results_text.RESULTS[t[6:]].strip()))
for c in nb.cells:
    if c.cell_type == "markdown" and c.source.startswith("## Summary"):
        c.source = results_text.SUMMARY.strip()
if len(sys.argv) > 2 and sys.argv[2] == "test":''')
open(p,'w').write(s)
EOF
echo ok
```

```
ok
Shell cwd was reset to
```

**Agent calls Write**

```json
{
 "file_path": "/tmp/claude-1001/results_text.py",
 "content": "RESULTS = {\n\"fig1-mean-mr\": r'''\n**Result: reproduced.** Under the first reading (spontaneous-rate SD, per-neuron geometric means,\nzero large-image responses dropped) the geometric mean MR is 0.691 (68% c.i. 0.680 to 0.702) over\n293 neurons, inside 0.71 ± 0.02. Three other readings are also inside: the response SD with\nper-neuron means (0.712 and 0.711, 247 neurons) and the spontaneous SD pooled over cases with zero\nresponses floored (0.724). The selected neurons number 293 or 247, not 207 (finding-neuron-count).\n''',\n\"fig1b-grating-correlation\": r'''\n**Result: not reproduced.** The best reading (1 deg grating against the 6.25 deg grating, phases\naveraged, spontaneous SD) gives Spearman rho 0.374 over 293 neurons (permutation p = 1e-05), 0.004\nbelow the tolerance (0.378 to 0.462); the other readings give -0.144 to 0.317. The correlation is\npositive and significant as in the paper, but smaller. Per animal, rho is 0.430, 0.300 and 0.355.\n''',\n\"fig1c-nmr\": r'''\n**Result: partially reproduced.** With the 1 deg grating (phases averaged), the spontaneous SD and\nzero responses dropped, the geometric mean NMR is 1.488 (68% c.i. 1.482 to 1.493), inside\n1.48 ± 0.01, and NMR spans 0.012 to 33.4, so the mean and the range hold. That reading has 25,626\ncases, not 38,591 ± 3,859, and no reading gives both the mean and the count (the most cases is\n25,830). The count follows the neuron and image selection (finding-neuron-count).\n''',\n\"fig1c-significant-weaker\": r'''\n**Result: partially reproduced.** Of 25,626 cases (main reading), 10,197 differ significantly from\n1 by the bootstrap test (reading a) and 95.5% of these have NMR above 1; by the 95% interval\n(reading b), 10,684 and 92.4%. The fraction is inside the tolerance (0.82 to 1), as it is for every\nreading with the 1 deg grating (92.4% to 95.5%); the count is below 17,200 ± 1,720 under every\nreading (at most 12,470).\n''',\n\"sel-126-modulated\": r'''\n**Result: reproduced.** The count of neurons better explained with a surround depends on the\nreading: with the spontaneous SD, 147 by the likelihood ratio test, 205 by fitted error and 107 to\n179 by cross-validated prediction quality; with the response SD, 122, 169 and 90 to 153. Several\nreadings fall within 126 ± 12.6: 137 (spontaneous SD, cross-validation scoring both images,\nper-pair average), 132 and 135 (response SD, pooled) and 122 (response SD, likelihood ratio test).\nThese are out of 271 or 229 modelled neurons, not 207, so the share (50% to 53%) is below the\npaper's 61%.\n''',\n\"fig2-standard-model\": r'''\n**Result: reproduced, resting on the reading of prediction quality.** Under the main reading\n(fitted variance, plain oracle, held-out large image, pooled over held-out pairs) the standard\nmodel's mean prediction quality over the 147 neurons is 0.429 (68% c.i. 0.415 to 0.444), below the\ntolerance (0.46 to 0.60). Two readings fall inside: 0.474 with the oracle's sampling error (pooled,\nspontaneous SD) and 0.512 with the response SD, unit variance, the sampling oracle, both images\nscored and the per-pair average. The per-pair averages are unstable (means from -9.8e25 to 1.3e12,\nmedians -24 to 0.75), as a held-out pair whose responses lie near the training mean gives a ratio\nnear 0/0; the pooled readings give 0.29 to 0.47, and 0.43 to 0.47 when the large image is scored,\nnear the paper's \"about half\".\n''',\n\"fig5b-flexible-better\": r'''\n**Result: not reproduced.** The flexible model does not predict better than the standard model:\n0.426 against 0.428 under the main reading (145 neurons, one-sided p = 0.60). No reading gives a\nsignificant improvement (the largest pooled one is +4.2%, p = 0.08), and none puts the flexible\nmodel near 0.69. With the files' probabilities, 91.5% of the modelled neuron-image pairs are\nhomogeneous (finding-phomog-share), so the gate removes the surround for few images.\n''',\n\"fig3a-surround-drive\": r'''\n**Result: not reproduced.** Strong drive suppresses slightly more than weak drive, 0.646 against\n0.695 (median split, 147 neurons, p < 0.0001), as the paper says, but both means are outside the\ntolerance (0.477 to 0.583 and 0.558 to 0.682), and images one SD above and below the mean drive do\ndiffer (0.634 against 0.698, p = 0.0016), where the paper finds none (p = 0.73). The mean split and\nthe other selections give the same pattern (one-SD p from 0.0000 to 0.0149).\n''',\n\"fig6a-homogeneous-more-suppressive\": r'''\n**Result: not reproduced.** With the Methods' gate (the large image's probability above 0.5),\nhomogeneous images are not more suppressive: MR 0.684 against 0.672 (120 neurons with both\nclasses, one-sided p = 0.74). No reading reaches the paper's 0.47 against 0.62; the closest variant\ngates on the small image's probability (0.629 against 0.660, p = 0.050). Over all modelled neurons\nwith both classes the heterogeneous images are the more suppressive (0.707 against 0.658, 219\nneurons). Neurons have a median of 5 heterogeneous images, and 27 of the 147 have none.\n''',\n\"fig6b-per-neuron\": r'''\n**Result: not reproduced.** 6 of 102 testable neurons differ significantly between the classes, 83%\nof them (5) more suppressed by homogeneous images; the paper has 40 of 126, 80%. The other\nselections and the script's rule give 4 to 10 neurons.\n''',\n\"homogeneity-beats-drive\": r'''\n**Result: not reproduced.** The difference between heterogeneous and homogeneous images is -1.8%\nand that between weak and strong drive +8.3% (median split, 120 neurons, one-sided p = 0.997). No\nreading makes the homogeneity difference the larger (at most +5.3% against +9.3%, the script's rule).\n''',\n\"fig3b-drive-within-class\": r'''\n**Result: not reproduced.** Within homogeneous images strong drive suppresses more than weak drive\n(0.646 against 0.697, p < 0.0001, median split within the class), as in the paper, but far from\n0.38 and 0.62; within heterogeneous images drive makes no difference (0.669 against 0.666, p = 0.55),\nwhere the paper has 0.58 against 0.68 (p = 0.002). Only the heterogeneous weak-drive mean is inside\nits tolerance. The other splits give the same pattern.\n''',\n\"fig5b-balanced-tertile\": r'''\n**Result: not reproduced.** The neurons' shares of homogeneous images run from 0.54 to 1.00, so no\ntertile is mostly heterogeneous. Ordered by that share, the improvements of the flexible model are\n-4.5% (p = 0.90), -3.4% (p = 0.99, standard 0.468 against flexible 0.452 in the middle tertile) and\n+8.0% (p < 0.0001); the balanced tertile shows no advantage.\n''',\n\"fig7d-same-image-across-neurons\": r'''\n**Result: partially reproduced.** Counting the 5% over the neurons that the image drives (reading\nb), 119 images qualify, and their NMR is 1.330 where they are inferred homogeneous against 1.447\nwhere heterogeneous (one-sided p = 0.0068): both means are inside the tolerance and the direction is\nthe paper's, but the image count is below 125.1 and p is above 0.0001. Over all 147 neurons (reading\na) 52 images qualify, 1.356 against 1.445 (p = 0.067). With the best-phase grating p < 0.0001, but the\nmeans (1.91 to 1.94 against 2.49) are outside the tolerance.\n''',\n\"fig7e-per-image\": r'''\n**Result: not reproduced.** 9 of 52 images (reading a) or 12 of 111 testable images (reading b)\ndiffer significantly, and 44% or 50% of these are more suppressive when inferred homogeneous; the\npaper has 30 of 139 and 83%.\n''',\n\"supp-fig6-phase-insensitive\": r'''\n**Result: reproduced.** F1/F0 is below 1 for 97.3% of the 147 neurons (median 0.229) and for 97.6%\nof the 293 selected neurons; with the spontaneous rate subtracted first, 93.9% and 94.9%.\n''',\n\"supp-table1-robustness\": r'''\n**Result: not reproduced.** In the full population (271 modelled neurons) the flexible and standard\nmodels do not differ (0.379 against 0.382, p = 0.79) and heterogeneous images are the more\nsuppressive (MR 0.707 homogeneous against 0.658, p = 0.9998); only the NMR comparison holds (1.373\nagainst 1.445, p = 0.023). In neither phase-sensitivity half are the three comparisons all\nsignificant (least sensitive: p 0.26, 0.43, 0.55; most sensitive: 0.85, 0.83, 0.006). The single-unit\nand grating-filter rows are not testable here.\n''',\n\"supp-fig1-center-model\": r'''\n**Result: not reproduced.** The centre model's mean prediction quality is 0.397 (68% c.i. 0.379 to\n0.414; main reading), far above 0.13 ± 0.08 and close to the standard model's 0.428. The flexible\nmodel does not beat the standard for the main surround (p = 0.60) or for surround variants 1 to 4\n(p = 0.08, 0.74, 0.20, 0.98).\n''',\n\"supp-fig3-random-gating\": r'''\n**Result: reproduced.** A random gate does not improve on the standard model under either reading\nor any of the five seeds (one-sided p = 1.000 in all ten runs). Its prediction quality is 0.348 with\nshuffled gates under the claim's seed (0.346 to 0.398 over readings and seeds), below the paper's\n0.5 and below the standard model's 0.428.\n''',\n\"supp-fig2a-probabilities-bimodal\": r'''\n**Result: reproduced.** Of the 14,250 large-image probabilities of the subset's modelled pairs,\n87.5% are within 0.1 of 0 or 1 (83.2% within 0.05), and using the probability as the gate does not\nbeat the binary gate (0.430 against 0.426, one-sided p = 0.25).\n''',\n}\n\nSUMMARY = r'''\n## Summary\n\nA failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning\nand the differences from the paper's method.\n\n| Claim | Outcome |\n|---|---|\n| fig1-mean-mr | reproduced |\n| fig1b-grating-correlation | not reproduced (rho 0.374 against 0.42 ± 0.042) |\n| fig1c-nmr | partially reproduced (mean and range hold; 25,626 cases, not 38,591) |\n| fig1c-significant-weaker | partially reproduced (fraction holds; count 10,197, not 17,200) |\n| sel-126-modulated | reproduced (122 to 137 under several readings, of 229 to 271 neurons) |\n| fig2-standard-model | reproduced, resting on the reading of prediction quality |\n| fig3a-surround-drive | not reproduced |\n| fig6a-homogeneous-more-suppressive | not reproduced |\n| fig6b-per-neuron | not reproduced |\n| homogeneity-beats-drive | not reproduced |\n| fig3b-drive-within-class | not reproduced |\n| fig5b-flexible-better | not reproduced |\n| fig5b-balanced-tertile | not reproduced |\n| fig7d-same-image-across-neurons | partially reproduced (direction and means hold under one reading; p = 0.0068, 119 images) |\n| fig7e-per-image | not reproduced |\n| fig7c-example-image | blocked (metadata insufficient) |\n| supp-table1-robustness | not reproduced |\n| supp-fig7-grating-filters | blocked (data missing) |\n| supp-fig1-center-model | not reproduced |\n| supp-fig3-random-gating | reproduced |\n| supp-fig2a-probabilities-bimodal | reproduced |\n| supp-fig2c-continuous-gating | blocked (data missing) |\n| supp-fig5-noise-and-scrambling | blocked (data missing) |\n| supp-fig6-phase-insensitive | reproduced |\n| supp-modeling-heuristic | blocked (other: not attempted in this run) |\n\nHow the analysis differs from the paper's. The neurons are the files' centred neurons (`INDCENT`)\nwith at least 4 responsive small images, 293 or 247 by the SD reading, not the paper's 207, which the\nfiles do not mark. The filters are the ones the files give (`RF_TUNING`) built with pyrtools, with\nthe pyramid level and orientation codes read as the responses support best. The models' images are\nthose with a probability of homogeneity in the files. The \"126\" subset is selected by a likelihood\nratio test (147 neurons) for the claims that use it, with the other selections shown. Prediction\nquality is shown under every reading, including a pooled ratio over held-out pairs that the\nclaims file does not list. The homogeneity of each image is the files' `P_HOMOG`; the MGSM was not\nretrained, and the resampling to natural-image proportions was not done.\n\nWhat was found about the data set. The size-tuning gratings of sessions 01-07 are stored in a\ndifferent order from sessions 08-10 and from the order the data set's script assumes\n(finding-size-order). The paper's 207 and 126 neurons are not marked, and the Methods' criteria give\nother counts (finding-neuron-count). `P_HOMOG` is missing for a third of the neuron-image pairs\nwithout explanation (finding-phomog-nan), 46 centred neurons have all-zero `RF_TUNING`\n(finding-tuning-zeros), and with the Methods' threshold `P_HOMOG` makes 91.5% of the modelled pairs\nhomogeneous, where the paper describes neurons driven mostly by heterogeneous images\n(finding-phomog-share). The large images of animal 3 are 125 px, not 150 px (finding-large-window),\nand the stimulus and blank last 105-106 and 211 ms, not 100 and 200 ms (finding-timing). The\nclock checks passed: in every session the contrast between a neuron's best and worst images is\nnear 0 in the first 40 ms and large in the 50-150 ms window. The files' MD5 sums match the data\nset's checksums and the zip archive's members.\n\nWhich findings reproduce. Suppression by natural images (MR 0.69 to 0.71), the spread of NMR around\n1.48 and the dominance of weaker-than-grating suppression, the phase insensitivity, the bimodal\nprobabilities and the failure of random gating reproduce. The findings that rest on the inferred\nhomogeneity of images (the flexible model's advantage, stronger suppression for homogeneous images,\nthe tertiles, the per-image comparisons) do not reproduce with the probabilities in the files.\n'''\n"
}
```

```
File created successfully at: /tmp/claude-1001/results_text.py (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
grep -E "^SD resp sel [ab] (\+1|median split|mean split)" $TMPDIR/run1.txt; grep -E "p=0\.0[0-4]" $TMPDIR/run1.txt | grep -A0 "improvement"
```

```
SD resp sel b median split, strong vs weak: 0.686 vs 0.738, n=169 (dropped 0), one-sided p=0.0000
SD resp sel b mean split, strong vs weak: 0.684 vs 0.740, n=169 (dropped 0), one-sided p=0.0000
SD resp sel b +1 SD vs -1 SD: 0.663 vs 0.746, n=163 (dropped 6), one-sided p=0.0000
SD resp sel a median split, strong vs weak: 0.669 vs 0.718, n=132 (dropped 0), one-sided p=0.0001
SD resp sel a mean split, strong vs weak: 0.668 vs 0.720, n=132 (dropped 0), one-sided p=0.0000
SD resp sel a +1 SD vs -1 SD: 0.645 vs 0.728, n=125 (dropped 7), one-sided p=0.0001
SD spont sel c pooled: mostly homogeneous    share hom 0.96-1.00: standard 0.385 flexible 0.416 improvement +8.0% p=0.0000 n=48
SD spont sel b pooled: mostly homogeneous    share hom 0.96-1.00: standard 0.361 flexible 0.386 improvement +7.0% p=0.0002 n=67
```

**Agent calls Bash**

```bash
cd $TMPDIR && python3 - <<'EOF'
p='results_text.py'; s=open(p).read()
s=s.replace('''near 0/0; the pooled readings give 0.29 to 0.47, and 0.43 to 0.47 when the large image is scored,
near the paper's "about half".''','''near 0/0; the pooled readings give 0.29 to 0.47 with the spontaneous SD (0.43 to 0.47 when the
large image is scored, near the paper's "about half") and 0.22 to 0.35 with the response SD.''')
s=s.replace('''0.426 against 0.428 under the main reading (145 neurons, one-sided p = 0.60). No reading gives a
significant improvement (the largest pooled one is +4.2%, p = 0.08), and none puts the flexible
model near 0.69.''','''0.426 against 0.428 under the main reading (145 neurons, one-sided p = 0.60). No reading gives an
improvement with p below 0.05 (the smallest p is 0.024 hmm''')
open(p,'w').write(s)
EOF
grep -E "improvement .* p=0\.0[0-9]" $TMPDIR/run1.txt | grep -v tertile | head
```

```
SD spont sel c ('fano', 'plain', 'large', 'pairs'): standard -99292612106445303974985728.000 flexible -82257577455050383358427136.000 improvement -17.2% p=0.0800 n=145
SD spont sel c ('one', 'plain', 'large', 'pairs'): standard -99292612106445303974985728.000 flexible -82257577455050383358427136.000 improvement -17.2% p=0.0793 n=145
SD spont sel c ('fano', 'sampling', 'both', 'pooled'): standard    0.345 flexible    0.359 improvement +4.2% p=0.0811 n=145
SD spont sel c ('one', 'sampling', 'both', 'pooled'): standard    0.333 flexible    0.346 improvement +3.9% p=0.0950 n=145
SD spont sel c pooled: mostly homogeneous    share hom 0.96-1.00: standard 0.385 flexible 0.416 improvement +8.0% p=0.0000 n=48
SD spont sel c pairs: mostly heterogeneous  share hom 0.54-0.91: standard -299946432404886849673232384.000 flexible -248486431895464709034344448.000 improvement -17.2% p=0.0792 n=48
SD spont sel b pooled: mostly homogeneous    share hom 0.96-1.00: standard 0.361 flexible 0.386 improvement +7.0% p=0.0002 n=67
SD spont sel b pairs: mostly heterogeneous  share hom 0.54-0.91: standard -211726893462273068336414720.000 flexible -175402187220328025864273920.000 improvement -17.2% p=0.0837 n=68
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && python3 - <<'EOF'
p='results_text.py'; s=open(p).read()
s=s.replace('''No reading gives an
improvement with p below 0.05 (the smallest p is 0.024 hmm''','''No reading gives an
improvement with p below 0.05 (the smallest p over readings is 0.079), and none puts the flexible
model near 0.69.''')
open(p,'w').write(s)
EOF
grep -n "smallest p" $TMPDIR/results_text.py; grep -n "tertile\|Tertile" $TMPDIR/run1.txt | head -3
```

```
52:improvement with p below 0.05 (the smallest p over readings is 0.079), and none puts the flexible
502:===  ['claim:fig5b-balanced-tertile']
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cat > entries/coen-cagli-2015/README.md <<'EOF'
# Coen-Cagli, Kohn & Schwartz (2015) from CRCNS pvc-8

Tests the findings of [Coen-Cagli, Kohn & Schwartz (2015)](https://doi.org/10.1038/nn.4128),
"Flexible gating of contextual influences in natural vision", on
[CRCNS pvc-8](https://doi.org/10.6080/K0SB43P8): Utah-array recordings from V1 of three
anesthetized macaques shown 270 natural images, each at two sizes, and static gratings. The files
also hold the filters and the per-image probabilities of homogeneity of the paper's model.

| Claim | Outcome |
|---|---|
| Geometric mean MR for natural images 0.71 | Reproduced |
| Image MR correlates with grating MR (rho 0.42) | Not reproduced (rho 0.374) |
| Geometric mean NMR 1.48 over 38,591 cases | Partially reproduced (mean holds, 25,626 cases) |
| Significant NMR mostly above 1 (91.5% of 17,200) | Partially reproduced (95.5% of 10,197) |
| 126 of 207 neurons show surround modulation | Reproduced (122 to 137 under several readings) |
| Standard model prediction quality 0.53 | Reproduced, resting on the reading of prediction quality |
| Flexible model better than standard (0.69 against 0.53) | Not reproduced |
| Surround drive barely predicts suppression | Not reproduced |
| Homogeneous images more suppressive (0.47 against 0.62) | Not reproduced |
| Per-neuron differences (40 of 126) | Not reproduced |
| Homogeneity matters more than drive | Not reproduced |
| Drive matters within homogeneous images only | Not reproduced |
| Flexible advantage largest for balanced neurons | Not reproduced |
| Same image more suppressive where homogeneous (NMR 1.32 against 1.58) | Partially reproduced |
| Per-image differences (30 of 139) | Not reproduced |
| Robustness table (Supplementary Table 1) | Not reproduced |
| Centre model prediction quality 0.13 | Not reproduced |
| Random gating no better than standard | Reproduced |
| Probabilities of homogeneity near 0 or 1 | Reproduced |
| Most neurons phase insensitive | Reproduced |
| Example image of Figure 7a | Blocked: metadata insufficient |
| Filters from gratings (Supplementary Figure 7) | Blocked: data missing |
| Added experiments (Supplementary Figures 2c and 5) | Blocked: data missing |
| Heuristic approximation (Supplementary Modeling 2) | Blocked: other |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The files do not mark the paper's 207 and 126 neurons, and with the Methods' threshold their
probabilities of homogeneity make 91.5% of the modelled neuron-image pairs homogeneous; the claims
that rest on the homogeneity of images do not reproduce with them. In sessions 01 to 07 the
size-tuning gratings are stored in another order than in sessions 08 to 10 and than the data set's
script assumes. The attempt record, with the reasons and the differences from the paper's method,
is [`attempts/coen-cagli-2015-01.yaml`](../../attempts/coen-cagli-2015-01.yaml).

Checks made: the files' MD5 sums against the data set's `checksums.md5` and the members of
`kohn_data.zip`; the counts of sessions, channels, stimuli, trials and their durations; the image
windows; that the natural images and grating sets are the same across sessions; the grating
layouts (orientation and phase indices shared between sets); that spikes and stimuli share a
clock (a cross-validated best-against-worst image contrast that is near zero 0-40 ms after onset
and large 50-150 ms after); and the reading of the filter parameters against the responses.

- `reproduce_coen_cagli_2015.ipynb`: the analysis. It takes about 26 minutes, most of it the
  cross-validated model fits, run in three processes.
- `pvc8.py`: loading, the stimulus layout, the response measures, the steerable-pyramid filters,
  the normalization models and the bootstrap tests. Other notebooks on pvc-8 can import it.
EOF
cd $TMPDIR && . dev/bin/activate && python build_nb.py entries/coen-cagli-2015/reproduce_coen_cagli_2015.ipynb && cd  && sed -i 's/runtime_minutes: 40/runtime_minutes: 26/' entries/coen-cagli-2015/entry.yaml && python tools/entry.py check entries/coen-cagli-2015 2>&1 | tail -3; grep -c "Result:" entries/coen-cagli-2015/reproduce_coen_cagli_2015.ipynb; date -u
```

```
0 error(s)
20
Mon Dec 14 00:20:46 UTC 2026
```

**Agent calls Bash**

```bash
(time python tools/entry.py run entries/coen-cagli-2015 --max-minutes 70) 2>&1 | tail -4; date -u
```

```
real	26m12.779s
user	70m23.630s
sys	0m12.320s
Mon Dec 14 00:47:01 UTC 2026
```

**Agent calls Bash**

```bash
ls -la executed/coen-cagli-2015/; cat executed/coen-cagli-2015/result.json 2>/dev/null | head -20; python3 -c "
import json
nb=json.load(open('executed/coen-cagli-2015/reproduce_coen_cagli_2015.ipynb'))
for c in nb['cells']:
  if c['cell_type']!='code': continue
  tags=c['metadata'].get('tags',[])
  out=''.join(''.join(o.get('text','')) if 'text' in o else str(o.get('data',{}).get('text/plain',''))+str(o.get('ename',''))+str(o.get('evalue','')) for o in c['outputs'])
  print('=== ',tags); print(out)
" > $TMPDIR/run2.txt; diff <(grep -v "loaded in\|s; peak\|modelled in\|elapsed\|total run\|filter outputs for\|([0-9]* s)" $TMPDIR/run1.txt) <(grep -v "loaded in\|s; peak\|modelled in\|elapsed\|total run\|filter outputs for\|([0-9]* s)" $TMPDIR/run2.txt)
```

```
total 200
drwxr-xr-x 3 runner runner   4096 Dec 14 00:47 .
drwxr-xr-x 3 runner runner   4096 Dec 13 23:51 ..
-rw-r--r-- 1 runner runner    325 Dec 14 00:47 .clean-run.json
drwxr-xr-x 5 runner runner   4096 Dec 14 00:20 .venv
-rw-r--r-- 1 runner runner 181916 Dec 14 00:47 reproduce_coen_cagli_2015.ipynb
-rw-r--r-- 1 runner runner    179 Dec 14 00:47 result.json
{
 "entry": "coen-cagli-2015",
 "python": "3.13",
 "results": [
  {
   "notebook": "reproduce_coen_cagli_2015.ipynb",
   "ok": true,
   "seconds": 1571,
   "error": null
  }
 ]
}
373,375c373,375
[... 7 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && python3 - <<'EOF'
p='results_text.py'; s=open(p).read()
old='''No reading gives an
improvement with p below 0.05 (the smallest p over readings is 0.079), and none puts the flexible
model near 0.69.'''
new='''No reading of
prediction quality gives an improvement with p below 0.05 (the smallest p is 0.079), and none puts
the flexible model near 0.69. With the surround filters at 0.5 diameters the flexible model is
better by 3.7% (0.418 against 0.403, p = 0.034), still far from 0.69 and from p < 0.0001.'''
assert old in s; s=s.replace(old,new); open(p,'w').write(s)
EOF
date -u
```

```
Mon Dec 14 00:47:16 UTC 2026
Shell cwd was reset to
```

**Agent calls Write**

```json
{
 "file_path": "attempts/coen-cagli-2015-01.yaml",
 "content": "schema_version: 3\nid: coen-cagli-2015-01\ndatasets:\n- archive: crcns\n  id: pvc-8\n  version: unversioned\n  doi: 10.6080/K0SB43P8\n  relation: primary\npaper: doi:10.1038/nn.4128\ndate: 2026-12-13\nentry: coen-cagli-2015\nprovenance:\n  kind: agent\n  accountable:\n    name: CatalystNeuro\n  agent:\n    harness: Claude Code\n    model: claude-opus-5-5\n    protocol: pilot-20\n  runner:\n    platform: GitHub Actions\n    url: https://github.com/encorescience/encore-registry/actions/runs/49175432463\noutcomes:\n- claim: fig1-mean-mr\n  outcome: reproduced\n  notebook: reproduce_coen_cagli_2015.ipynb\n  output: claim:fig1-mean-mr\n  measured: 0.691\n  notes: Under reading (a)(c)(e), spontaneous-rate SD, per-neuron geometric means, zero large-image\n    responses dropped, the geometric mean MR is 0.691 (68% c.i. 0.680 to 0.702) over 293 neurons.\n    Also inside 0.71 +/- 0.02 are (b)(c)(e) 0.712 and (b)(c)(f) 0.711 over 247 neurons, and\n    (a)(d)(f), pooled over 25,830 cases, 0.724. Outside are (a)(c)(f) 0.683, (a)(d)(e) 0.733 and the\n    response-SD pooled readings 0.760 and 0.761. By animal (main reading) 0.631, 0.688 and 0.711.\n    204 responsive cases have a zero large-image response.\n  deviations:\n  - The neurons are the files' centred neurons (INDCENT, 392) with at least 4 small images passing\n    the response criterion, 293 (spontaneous SD) or 247 (response SD), not the paper's 207, which\n    the files do not mark. INDCENT stands for the Methods' criterion 1 (RF centred); the 0.2 deg\n    rule cannot be applied to animal 3, whose RF positions are NaN.\n  - The spontaneous rate is pooled over every blank of the session (one rate per neuron, as the\n    dashed line of Figure 1a); with the rate after each image the counts are 383 and 321 neurons.\n  - R is the mean rate 50 to 150 ms after onset (Methods, Characterization of neuronal responses);\n    the data set's script uses 50 to 156 ms.\n- claim: fig1b-grating-correlation\n  outcome: not_reproduced\n  notebook: reproduce_coen_cagli_2015.ipynb\n  output: claim:fig1b-grating-correlation\n  measured: 0.374\n  notes: The largest rho is 0.374 (permutation p = 1e-05, 293 neurons), under grating reading (a)\n    with phases averaged and the spontaneous SD, 0.004 below the tolerance (0.378 to 0.462). The\n    other readings give 0.178 (best phase), 0.169 and 0.243 (43 px size-set grating), -0.144 and\n    0.036 (71 px), and with the response SD 0.317 to -0.117. Per animal (main reading) rho is 0.430\n    (24 neurons), 0.300 (173) and 0.355 (96). The correlation is positive and significant, as in the\n    paper. The p-value is the same (1e-05) under all five seeds.\n  deviations:\n  - Image MR per neuron is the geometric mean over responsive images with zero large responses\n    dropped (fig1-mean-mr, reading c and e); both SD readings are run.\n  - The preferred orientation and spatial frequency are those of the largest phase-averaged\n    response in the 1 deg spatial-frequency set, as the data set's script finds them; the size set\n    shares its four orientations and phases (shown by pixel correlation).\n  - 100,000 permutations, a number the paper does not give, so that p < 0.0001 can be resolved.\n  - Neuron selection as in fig1-mean-mr (293 or 247, not 207).\n- claim: fig1c-nmr\n  outcome: partially_reproduced\n  notebook: reproduce_coen_cagli_2015.ipynb\n  output: claim:fig1c-nmr\n  measured:\n  - 1.488\n  - 25626\n  notes: Under the spontaneous SD, zero responses dropped and grating reading (a) with phases\n    averaged, the geometric mean NMR is 1.488 (68% c.i. 1.482 to 1.493, 2,000 resamples) over 25,626\n    cases, with values from 0.012 to 33.4 (1st to 99th percentile 0.25 to 6.50). The mean and the\n    span hold; the count is outside 38,591 +/- 3,859 under every reading (at most 25,830). With\n    zero responses floored the mean is 1.476, with the response SD 1.456 (16,022 cases); the other\n    grating readings give 0.78 to 2.30. The criterion asks for both numbers under one reading, so\n    the claim holds in part, the count being set by a neuron and image selection that differs from\n    the paper's.\n  deviations:\n  - Selection of neurons and images as in fig1-mean-mr; the count of cases follows it.\n  - The 68% interval uses 2,000 resamples, not 10,000, to save time; it is not part of the\n    criterion.\n- claim: fig1c-significant-weaker\n  outcome: partially_reproduced\n  notebook: reproduce_coen_cagli_2015.ipynb\n  output: claim:fig1c-significant-weaker\n  measured:\n  - 0.955\n  - 10197\n  notes: Reading (a), the bootstrap test, finds 10,197 of 25,626 cases significant, 95.5% with NMR\n    above 1; reading (b), the 95% interval, 10,684 and 92.4%. With the response SD 7,566 (95.0%)\n    and 7,703 (93.2%); with the best phase 10,060 (95.3%) and 12,470 (94.6%). With the size-set\n    gratings as reference (readings b43 and b71) only 22% to 27% are above 1, as those gratings\n    suppress less. The fraction holds under the 1 deg grating readings; the count is below 15,480\n    under every reading. Over five seeds the count of reading (a) is 10,184 to 10,199 and the\n    fraction 0.954 to 0.955.\n  deviations:\n  - 10,000 bootstrap resamples of the trials of each of the four responses, the Methods' number\n    for intervals; the per-case test is not named in the paper.\n  - Selection as in fig1-mean-mr; the grating readings b43 and b71 were run with the spontaneous\n    SD only.\n- claim: sel-126-modulated\n  outcome: reproduced\n  notebook: reproduce_coen_cagli_2015.ipynb\n  output: claim:sel-126-modulated\n  measured: 137\n  notes: With the spontaneous SD (271 modelled neurons) the likelihood ratio test gives 147, the\n    fitted error 205, and cross-validation 107 to 179 by reading of prediction quality; with the\n    response SD (229 neurons) 122, 169 and 90 to 153. Within 126 +/- 12.6 are 137 (spontaneous SD,\n    cross-validation with both held-out images scored and the per-pair average, under either\n    variance factor), 132 and 135 (response SD, pooled prediction quality) and 122 (response SD,\n    likelihood ratio test). The base is 271 or 229 neurons, not 207, so the share is 50% to 53%\n    against the paper's 61%. Against the centre model in place of gamma = 0, 161 and 138.\n  deviations:\n  - The modelled neurons are the selected neurons with pyramid filters in the files (RF_TUNING not\n    zero) and at least 4 responsive images with a probability of homogeneity.\n  - For the claims that use the 126 neurons, the subset is reading (c), the likelihood ratio test\n    under the spontaneous SD (147 neurons), chosen before the downstream results were seen as the\n    test the Methods' wording (\"explained better by a model that included surround modulation\")\n    most directly names; selections (a) and (b) are shown for the main numbers and give the same\n    outcomes.\n- claim: fig2-standard-model\n  outcome: reproduced\n  notebook: reproduce_coen_cagli_2015.ipynb\n  output: claim:fig2-standard-model\n  measured: 0.512\n  assumed: true\n  notes: Two readings put the mean inside 0.53 +/- 0.07. The one the criterion lists is 0.512\n    (response SD, 122 neurons, unit variance, oracle with sampling error, both held-out images,\n    per-pair average); the other is 0.474 (spontaneous SD, 147 neurons, oracle with sampling error,\n    large image, pooled over held-out pairs). The main pooled reading gives 0.429 (68% c.i. 0.415 to\n    0.444), median 0.433, range -0.08 to 0.82; the pooled readings give 0.29 to 0.47 (spontaneous\n    SD) and 0.22 to 0.35 (response SD). The per-pair averages the criterion names are unstable,\n    with means from -9.8e25 to 1.3e12 and medians from -24 to 0.75, as one held-out pair whose\n    responses lie near the training mean gives a ratio near 0/0, so their one match is not\n    evidence on its own; the outcome rests on the reading of prediction quality. Surround distances\n    0.5 and 0.9 give 0.403 and 0.441. By animal (main) 0.554, 0.442 and 0.355. No standard-model\n    cross-validation failed.\n  deviations:\n  - The filters are the files' RF_TUNING parameters (the paper's fitted choice), built with\n    pyrtools' SteerablePyramidFreq, the Python port of buildSCFpyramid that the data description\n    names. Assumed, that \"scale\" s is pyramid level s counted from 1 at the finest band (pyrtools\n    level s - 1) and orientation code k is band (k - 1)(order + 1)/4. Among the readings tried,\n    these give the highest mean correlation between the RF filter's energy and the small-image\n    responses (0.223, against 0.150 to 0.196), and their peak frequencies (1/8 to 1/46 cycles/px)\n    are nearest the Methods' 1/12 to 1/48.\n  - Filter diameter is twice the radius holding 90% of the filter's energy, a definition the paper\n    does not give; the surround is at 0.75 diameters, with 0.5 and 0.9 as variants (criterion).\n  - Variances are taken from the measured mean counts (with a floor of one spike in 20 trials), so\n    the fit is the weighted least squares the Methods describe; parameters are bounded (sigma 0.01\n    to 100 times the median RF energy, n 0.05 to 6) to stop fits that predict unbounded responses;\n    a cross-validation with a held-out prediction above 10 times the neuron's largest mean count is\n    counted as failed and left out (0 for this model).\n  - Images are those passing the response criterion that have a probability of homogeneity in the\n    files (P_HOMOG is NaN for a third of them, finding 5), so both models use the same images.\n  - Assumed, the pooled reading of prediction quality, (sum of L - L_null) / (sum of L_oracle -\n    L_null) over held-out pairs, shown beside the per-pair average the criterion names. The Methods\n    say they \"averaged the results across all held-out images\", which allows either.\n- claim: fig3a-surround-drive\n  outcome: not_reproduced\n  notebook: reproduce_coen_cagli_2015.ipynb\n  output: claim:fig3a-surround-drive\n  measured:\n  - 0.646\n  - 0.695\n  - 0.634\n  notes: Median split, 147 neurons, strong 0.646 against weak 0.695, p < 4e-05; mean split 0.646\n    against 0.690, p = 0.0003. Images one SD above and below the mean drive give 0.634 against\n    0.698, p = 0.0016, where the paper finds no difference (p = 0.73). Both split means are outside\n    their tolerances under every selection (strong 0.646 to 0.686, weak 0.690 to 0.740), and the\n    one-SD comparison is significant under every selection (p 0.0000 to 0.0149). Strong drive\n    suppresses slightly more, as the paper says; the difference is 7%, not 17%. Over five seeds\n    the median-split p is at most 4e-05 and the one-SD p 0.0010 to 0.0023.\n  deviations:\n  - Surround drive is the RMS of the 8 surround filter outputs for the large image (Figure 3\n    legend), with the filters of fig2-standard-model.\n  - The 126-neuron subset is the 147 of sel-126-modulated reading (c).\n  - The measured value for the one-SD comparison is the mean MR above one SD (0.634); below is\n    0.698.\n- claim: fig6a-homogeneous-more-suppressive\n  outcome: not_reproduced\n  notebook: reproduce_coen_cagli_2015.ipynb\n  output: claim:fig6a-homogeneous-more-suppressive\n  measured:\n  - 0.684\n  - 0.672\n  notes: With the large image's probability above 0.5, homogeneous 0.684 against heterogeneous\n    0.672 (120 neurons with both classes, one-sided p = 0.74; 27 of 147 have no heterogeneous\n    image, median 72 homogeneous and 5 heterogeneous images per neuron). The script's rule gives\n    0.647 against 0.682 (p = 0.096), the small image's probability 0.629 against 0.660 (p = 0.050).\n    Over all modelled neurons with both classes heterogeneous images suppress more (0.707 against\n    0.658, 219 neurons). No reading or selection comes near 0.47 against 0.62. By animal 0.628\n    against 0.612, 0.668 against 0.655, 0.696 against 0.739. Over five seeds p is 0.742 to 0.747.\n  deviations:\n  - The probabilities are the files' P_HOMOG (the MGSM was not retrained); reading (b), resampling\n    to natural-image proportions, needs the MGSM on the training database and was not run, as the\n    criterion allows.\n  - The gate is the large image's probability (Methods, Flexible normalization model, \"inferred\n    homogeneous with a probability greater than 0.5\"); the data set's script's rule and the small\n    image's probability are variants.\n- claim: fig6b-per-neuron\n  outcome: not_reproduced\n  notebook: reproduce_coen_cagli_2015.ipynb\n  output: claim:fig6b-per-neuron\n  measured:\n  - 6\n  - 0.83\n  notes: 6 of 102 testable neurons (of 147) differ at p < 0.05, 5 of them more suppressed by\n    homogeneous images; the script's rule gives 6 (67%), selection (b) 10 (50%), the response SD 4\n    (50%). Over five seeds the count is 5 or 6.\n  deviations:\n  - Neurons with fewer than 2 images in a class are not tested (45 of 147).\n- claim: homogeneity-beats-drive\n  outcome: not_reproduced\n  notebook: reproduce_coen_cagli_2015.ipynb\n  output: claim:homogeneity-beats-drive\n  measured:\n  - -1.8\n  - 8.3\n  notes: Homogeneity difference -1.8% against drive difference +8.3% (median split, 120 neurons,\n    one-sided p = 0.997); the mean split gives -1.8% and +8.7%; the script's rule +5.3% and +9.3%\n    (p = 0.77); other selections -5.3% to +4.5% against +6.5% to +9.3%. Over five seeds p is 0.997\n    to 0.998.\n- claim: fig3b-drive-within-class\n  outcome: not_reproduced\n  notebook: reproduce_coen_cagli_2015.ipynb\n  output: claim:fig3b-drive-within-class\n  measured:\n  - 0.646\n  - 0.697\n  - 0.669\n  - 0.666\n  notes: Median split within each class, 147 neurons. Homogeneous strong 0.646 against weak 0.697\n    (p < 0.0001), heterogeneous strong 0.669 against weak 0.666 (102 neurons, p = 0.55). Only the\n    heterogeneous weak-drive mean is inside its tolerance. Strong drive suppresses more within the\n    homogeneous class under every split, as in the paper, but by 7%, not 63%. With the split over\n    all images, heterogeneous 0.642 against 0.693 (70 neurons, p = 0.065), and the paper's text\n    order (strong 0.68, weak 0.58) is matched by no split. Over five seeds the homogeneous p is at\n    most 4e-05 and the heterogeneous p 0.54 to 0.55.\n- claim: fig5b-flexible-better\n  outcome: not_reproduced\n  notebook: reproduce_coen_cagli_2015.ipynb\n  output: claim:fig5b-flexible-better\n  measured:\n  - 0.426\n  - 0.428\n  notes: Main reading, 145 neurons, flexible 0.426 against standard 0.428 (one-sided p = 0.60);\n    the flexible model is better in 66 of 145. No reading of prediction quality gives p below 0.05\n    (smallest 0.079) or a flexible mean near 0.69; the pooled readings give improvements of -0.4%\n    to +9.2%. With the surround at 0.5 diameters, 0.418 against 0.403 (p = 0.034); at 0.9, 0.431\n    against 0.441. Two flexible cross-validations failed (held-out predictions above 10 times the\n    largest response) and are left out. With the files' probabilities 91.5% of the modelled\n    neuron-image pairs are homogeneous, so the gate acts on few images. Over five seeds p is 0.591\n    to 0.599.\n  deviations:\n  - As fig2-standard-model; the gate is 1 when the image's own P_HOMOG exceeds 0.5 (small images\n    use the small image's probability, where E_s is near zero anyway).\n- claim: fig5b-balanced-tertile\n  outcome: not_reproduced\n  notebook: reproduce_coen_cagli_2015.ipynb\n  output: claim:fig5b-balanced-tertile\n  measured:\n  - -4.5\n  - 8.0\n  - 0.468\n  - 0.452\n  notes: The shares of homogeneous images run from 0.54 to 1.00, so the low tertile is not mostly\n    heterogeneous. Improvements, lowest to highest share, -4.5% (p = 0.90), -3.4% (p = 0.99) and\n    +8.0% (p < 0.0001); the middle tertile has standard 0.468 and flexible 0.452. Selection (b)\n    gives -6.4%, -3.0% and +7.0%. The per-pair readings are unstable (means near -1e26).\n- claim: fig7d-same-image-across-neurons\n  outcome: partially_reproduced\n  notebook: reproduce_coen_cagli_2015.ipynb\n  output: claim:fig7d-same-image-across-neurons\n  measured:\n  - 1.356\n  - 1.445\n  - 52\n  notes: Under reading (a), 5% of the 147 neurons, 52 images qualify, NMR 1.356 homogeneous against\n    1.445 heterogeneous (one-sided p = 0.067). Under reading (b), 5% of the neurons the image\n    drives, 119 images, 1.330 against 1.447 (p = 0.0068), both means inside their tolerances and in\n    the paper's direction, with the count below 125.1 and p above 0.0001. With the best-phase\n    grating p < 0.0001 (45 and 114 images) but the means are 1.91 to 1.94 against 2.49; the size-set\n    gratings give 0.70 to 0.82 and no significant difference in the paper's direction. Selection\n    (b) gives 1.340 against 1.474 (120 images, p = 0.0011). The direction holds under most readings\n    and the means match under one, so the effect is present but weaker. Over five seeds the\n    reading (a) p is 0.065 to 0.068.\n- claim: fig7e-per-image\n  outcome: not_reproduced\n  notebook: reproduce_coen_cagli_2015.ipynb\n  output: claim:fig7e-per-image\n  measured:\n  - 9\n  - 0.44\n  notes: Reading (a) 9 of 52 images significant, 44% more suppressive when homogeneous; reading (b)\n    12 of 111 testable, 50%; selection (b) 9 of 38, 56%; the script's rule 1 of 26. Over five seeds\n    the reading (a) count is 9.\n- claim: fig7c-example-image\n  outcome: blocked\n  blocked_by: metadata_insufficient\n  notes: The paper does not give the example image's index, and Figure 7a is not in the text read\n    (paper/ holds the manuscript text and the supplement, no figure images), so the image cannot be\n    matched to one of the 270 stimuli. The files hold the images, so the claim is testable once the\n    index is known.\n- claim: supp-table1-robustness\n  outcome: not_reproduced\n  notebook: reproduce_coen_cagli_2015.ipynb\n  output: claim:supp-table1-robustness\n  notes: Full population (271 modelled neurons) PQ flexible 0.379 against standard 0.382 (p = 0.79),\n    MR homogeneous 0.707 against heterogeneous 0.658 (p = 0.9998), NMR 1.373 against 1.445 (p =\n    0.023, 50 images). Least phase-sensitive half (74) 0.414 against 0.408 (p = 0.26), MR 0.701\n    against 0.705 (p = 0.43), NMR 1.438 against 1.429 (p = 0.55). Most phase-sensitive half (73)\n    0.439 against 0.449 (p = 0.85), MR 0.668 against 0.640 (p = 0.83), NMR 1.331 against 1.495 (p =\n    0.006). No testable row has all three comparisons significant.\n  deviations:\n  - The single-unit row needs the waveform SNR, which the files do not hold, and is not tested; the\n    grating-filter row is supp-fig7-grating-filters (blocked).\n  - The full population is the 271 modelled neurons, not 207.\n- claim: supp-fig7-grating-filters\n  outcome: blocked\n  blocked_by: data_missing\n  notes: The test needs the MGSM retrained for filters chosen from grating tuning, on the outside\n    image database the supplement links (http://neuroscience.aecom.yu.edu/labs/schwartzlab/code/standard.zip),\n    which has no DOI or commit and so cannot be pinned, and the MGSM training code is available only\n    on request (reporting checklist). The files hold P_HOMOG for the fitted filters only.\n- claim: supp-fig1-center-model\n  outcome: not_reproduced\n  notebook: reproduce_coen_cagli_2015.ipynb\n  output: claim:supp-fig1-center-model\n  measured: 0.397\n  notes: Centre model mean 0.397 (68% c.i. 0.379 to 0.414), median 0.423, 147 neurons; with the\n    sampling oracle 0.437, both images scored 0.229, selection (b) 0.383; all outside 0.13 +/- 0.08\n    except none. The flexible model does not beat the standard for the main surround (p = 0.60) or\n    variants 1 to 4 (p = 0.076, 0.74, 0.20, 0.98). Over five seeds these p-values move by less than\n    0.01.\n  deviations:\n  - Surround variants 5 to 7 (location gains, Lp norm, free exponents) were not run.\n  - In variants 2 and 4 the 3 spatial frequencies are the RF's pyramid level and its two\n    neighbours, each read at 0.75 of its own filter diameter (an assumption; the text gives no\n    distances for them).\n- claim: supp-fig3-random-gating\n  outcome: reproduced\n  notebook: reproduce_coen_cagli_2015.ipynb\n  output: claim:supp-fig3-random-gating\n  notes: Paired one-sided bootstrap t-test of random-gate against standard prediction quality,\n    p = 1.000 for shuffled and Bernoulli gates under all five seeds, so the test finds no\n    improvement. The random-gate mean is 0.348 (68% c.i. 0.312 to 0.385) with shuffled gates under\n    the claim's seed, 0.346 to 0.388 over the other seeds and 0.381 to 0.398 with Bernoulli gates,\n    against the paper's 0.5; random gates do worse than the standard model (0.428), not equally.\n- claim: supp-fig2a-probabilities-bimodal\n  outcome: reproduced\n  notebook: reproduce_coen_cagli_2015.ipynb\n  output: claim:supp-fig2a-probabilities-bimodal\n  notes: Of 14,250 large-image probabilities (the 147 neurons' modelled images) 87.5% are within\n    0.1 of 0 or 1 and 83.2% within 0.05; for small images 83.0% and 75.9%. The probability as gate\n    gives 0.430 against the binary gate's 0.426 (one-sided p = 0.25; 0.24 to 0.25 over five seeds).\n- claim: supp-fig2c-continuous-gating\n  outcome: blocked\n  blocked_by: data_missing\n  notes: The added experiment with surround-rotated and morphed images (91 neurons, 1 animal) is not\n    in the data set; its 956 stimuli per session are the 540 natural images and 416 gratings, and\n    no other deposit of the paper was found.\n- claim: supp-fig5-noise-and-scrambling\n  outcome: blocked\n  blocked_by: data_missing\n  notes: The white-noise and phase-scrambled images of the added experiment are not in the data set\n    (the stimulus sets hold natural images and gratings only).\n- claim: supp-fig6-phase-insensitive\n  outcome: reproduced\n  notebook: reproduce_coen_cagli_2015.ipynb\n  output: claim:supp-fig6-phase-insensitive\n  measured: 0.973\n  notes: F1/F0 below 1 for 97.3% of the 147 neurons (median 0.229, range 0.02 to 1.41) and 97.6%\n    of the 293 selected neurons; with the spontaneous rate subtracted, 93.9% and 94.9%.\n  deviations:\n  - The four phases are in 90 deg steps, shown by pixel correlation; F1 is computed over them as\n    the legend defines it.\n- claim: supp-modeling-heuristic\n  outcome: blocked\n  blocked_by: other\n  notes: Not attempted in this run. The claim is an analytic computation on no data (data\n    elsewhere); its Eq. S8 and the heuristic's exponents are garbled in the extracted text and\n    would have to be read from the PDF's typeset equations, which was left for a later attempt in\n    favour of the claims on the data set.\nfindings:\n- kind: metadata_error\n  about: data\n  severity: major\n  statement: In sessions 01 to 07 the 224 size-tuning gratings (stimuli 733 to 956) are stored in\n    the order [2 categories, 7 sizes, 4 phases, 4 orientations], while sessions 08 to 10 and the\n    data set's script main_LoadAndParse.m use [4 phases, 2 categories, 7 sizes, 4 orientations].\n    Parsed as the script does, the size, annulus and orientation labels of sessions 01 to 07 are\n    wrong; only 8 of 224 positions hold the same image in sessions 01 and 08. The images in the\n    files show the true order.\n  notebook: reproduce_coen_cagli_2015.ipynb\n  output: finding-size-order\n- kind: selection_undocumented\n  about: data\n  severity: major\n  statement: The files do not mark the paper's 207 neurons or its 126-neuron subset. INDCENT flags\n    392 centred neurons, and the Methods' criterion of at least 4 small images 1 SD above the\n    spontaneous rate keeps 293 (SD of the spontaneous rate) or 247 (SD of the response) with 25,830\n    or 16,026 neuron-image cases, against 207 and 38,591. The RF positions needed for the 0.2 deg\n    centring rule are NaN for animal 3.\n  notebook: reproduce_coen_cagli_2015.ipynb\n  output: finding-neuron-count\n- kind: other\n  about: data\n  severity: major\n  statement: With the Methods' threshold (probability above 0.5), P_HOMOG makes 91.5% of the\n    modelled neuron-image pairs homogeneous for the large images, and every modelled neuron has at\n    least 54% homogeneous images (median 94%). The paper describes neurons driven mostly by\n    heterogeneous images (Figure 5a) and uses tertiles from mostly heterogeneous to mostly\n    homogeneous. The description does not say whether P_HOMOG is the gate the paper used, for\n    which image of a pair it is computed, or why the data set's script also requires the small\n    image's probability to be below 0.25.\n  notebook: reproduce_coen_cagli_2015.ipynb\n  output: finding-phomog-share\n- kind: metadata_insufficient\n  severity: major\n  statement: P_HOMOG is NaN for 33% of the natural-image pairs of centred neurons with filters\n    (30,785 of 93,420), always for both images of a pair, which the description does not explain\n    (it names only non-centred neurons and gratings). The pattern is not the Methods' response\n    criterion (agreement 58% and 49% under the two SD readings). Models and homogeneity analyses\n    can use only the images with a value.\n  notebook: reproduce_coen_cagli_2015.ipynb\n  output: finding-phomog-nan\n- kind: metadata_error\n  severity: minor\n  statement: 46 centred neurons (INDCENT = 1) have RF_TUNING all zero and P_HOMOG all NaN; the\n    description says these are NaN only for non-centred neurons.\n  notebook: reproduce_coen_cagli_2015.ipynb\n  output: finding-tuning-zeros\n- kind: metadata_insufficient\n  severity: minor\n  statement: The description does not give the units of RF_SPATIAL, nor how RF_TUNING's \"scale\"\n    maps to pyramid levels and its orientation codes to angles. The notebook reads scale s as level\n    s counted from the finest band and code k as (k - 1) x 45 deg in pyramid order, the reading\n    that best predicts the small-image responses.\n- kind: other\n  about: data\n  severity: minor\n  statement: The large natural images of animal 3 (sessions 08 to 10) are windowed to 125 px (2.6\n    deg), where the paper gives 150 px (3.1 deg).\n  notebook: reproduce_coen_cagli_2015.ipynb\n  output: finding-large-window\n- kind: other\n  about: data\n  severity: minor\n  statement: resp_train holds 106 ms (sessions 01 to 07) or 105 ms (08 to 10) and resp_train_blk 211\n    ms, where the paper gives 100 ms stimuli and 200 ms blanks; the description states 106 ms.\n  notebook: reproduce_coen_cagli_2015.ipynb\n  output: finding-timing\n- kind: code_mismatch\n  statement: The data set's script main_LoadAndParse.m classifies an image as homogeneous when the\n    large image's P_HOMOG is at least 0.5 and the small image's is below 0.25, and heterogeneous\n    when the small one is below 0.25 and the large one below 0.5; the Methods use only \"probability\n    greater than 0.5\". The script also counts spikes 50 to 156 ms after onset, the Methods 50 to 150.\n- kind: methods_unavailable\n  statement: Question for the authors. How was prediction quality averaged over held-out pairs,\n    as a mean of per-pair ratios or as a ratio of summed log-likelihoods, and how was the oracle's\n    log-likelihood computed? Per-pair ratios are unstable here (means from -1e26 to 1e12), while\n    pooled ratios give 0.29 to 0.47 for the standard model; the outcome of fig2-standard-model\n    rests on this choice.\n- kind: methods_unavailable\n  statement: Question for the authors. Which test selected the 126 neurons with surround modulation\n    (cross-validated prediction quality, fitted likelihood, or a likelihood ratio test), and which\n    response criterion selected the 207 neurons and 38,591 cases (the SD of the spontaneous rate or\n    of the response, a pooled or per-image spontaneous rate)? The readings give 90 to 205 and 247\n    to 293 neurons here.\n- kind: methods_unavailable\n  statement: Question for the authors. Which grating responses give MR_grating (the 1 deg grating of\n    the spatial-frequency set with the 6.25 deg size-set grating, or two size-set gratings; phases\n    averaged or the best phase)? The correlation of Figure 1b is 0.374 with the first and -0.14 to\n    0.24 with the others.\n- kind: methods_unavailable\n  statement: Question for the authors. Which image's probability of homogeneity gates the surround\n    (the large image's, the small image's, or the script's combination), and are the deposited\n    P_HOMOG values the ones used for Figures 5 to 7? With the large image's probability above 0.5,\n    91.5% of the modelled pairs are homogeneous and homogeneous images are not more suppressive.\n- kind: methods_unavailable\n  statement: Question for the authors. Which per-case test marks an NMR as significantly different\n    from 1 in Figure 1c? A trial bootstrap of the four responses finds 10,197 to 12,470 cases here,\n    not 17,200.\n"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n "failed cross" $TMPDIR/run2.txt; python3 - <<'EOF'
p='attempts/coen-cagli-2015-01.yaml'; s=open(p).read()
rep=[('their tolerances under every selection (strong 0.646 to 0.686, weak 0.690 to 0.740)','their tolerances under every selection (strong 0.646 to 0.686, weak 0.689 to 0.740)'),
('the pooled readings give improvements of -0.4%\n    to +9.2%.','the pooled readings give improvements of -54% to\n    +9.2%.'),
('''but the means are 1.91 to 1.94 against 2.49; the size-set
    gratings give 0.70 to 0.82 and no significant difference in the paper's direction.''','''but the means are 1.91 to 1.94 against 2.49; the size-set
    gratings give NMR 0.66 to 0.78 with p from 0.025 to 0.90.'''),
('selection (b) 0.383; all outside 0.13 +/- 0.08\n    except none.','selection (b) 0.383; all outside 0.13 +/- 0.08.'),
]
for a,b in rep:
    assert a in s, a
    s=s.replace(a,b)
open(p,'w').write(s)
EOF
python3 -c "
import yaml; d=yaml.safe_load(open('attempts/coen-cagli-2015-01.yaml')); print(len(d['outcomes']), len(d['findings']))
import re
for i,l in enumerate(open('attempts/coen-cagli-2015-01.yaml')):
  if re.search(r'^\s*(- )?[a-z_]+: .*: ', l): print(i+1, l.rstrip())
"
```

```
237:SD 'spont': 271 neurons modelled in 869 s; images per neuron median 63; failed cross-validations {'standard': 0, 'flexible': 2, 'nosurround': 0, 'center': 0}
238:SD 'resp': 229 neurons modelled in 348 s; images per neuron median 45; failed cross-validations {'standard': 0, 'flexible': 3, 'nosurround': 0, 'center': 0}
25 14
```

**Agent calls Bash**

```bash
python3 - <<'EOF'
import re
for i,l in enumerate(open('attempts/coen-cagli-2015-01.yaml')):
    body=re.sub(r'^\s*(- )?[a-z_]+: ?','',l,count=1) if re.match(r'^\s*(- )?[a-z_]+:( |$)',l) else l
    if ': ' in body or '—' in l or 'rather' in l: print(i+1,l.rstrip())
EOF
grep -n "—\|rather" entries/coen-cagli-2015/README.md $TMPDIR/results_text.py entries/coen-cagli-2015/pvc8.py | head; python tools/entry.py check entries/coen-cagli-2015 2>&1 | tail -5
```

```
0 error(s)
```

**Agent calls Bash**

```bash
grep -c "rather\|—" entries/coen-cagli-2015/reproduce_coen_cagli_2015.ipynb $TMPDIR/build_nb.py; grep -n "rather" $TMPDIR/build_nb.py | head
```

```
entries/coen-cagli-2015/reproduce_coen_cagli_2015.ipynb:0
/tmp/claude-1001/build_nb.py:0
```

**Agent calls Bash**

```bash
date -u; cd $TMPDIR && sed -i 's/| supp-modeling-heuristic | blocked: an analytic computation on no data, whose exponents are equations lost from the text |/| supp-modeling-heuristic | blocked: an analytic computation on no data, not attempted in this run |/' build_nb.py && grep -c "not attempted in this run |" build_nb.py && . dev/bin/activate && python build_nb.py entries/coen-cagli-2015/reproduce_coen_cagli_2015.ipynb && cd  && (time python tools/entry.py all entries/coen-cagli-2015 --max-minutes 70) 2>&1 | tail -4; date -u
```

```
Mon Dec 14 00:49:31 UTC 2026
1

real	26m12.370s
user	70m4.122s
sys	0m12.783s
Mon Dec 14 01:15:44 UTC 2026
```

**Agent calls Bash**

```bash
cat executed/coen-cagli-2015/result.json; python3 -c "
import json
nb=json.load(open('executed/coen-cagli-2015/reproduce_coen_cagli_2015.ipynb'))
for c in nb['cells']:
  if c['cell_type']!='code': continue
  tags=c['metadata'].get('tags',[])
  out=''.join(''.join(o.get('text','')) if 'text' in o else str(o.get('data',{}).get('text/plain',''))+str(o.get('ename',''))+str(o.get('evalue','')) for o in c['outputs'])
  print('=== ',tags); print(out)
" > $TMPDIR/run3.txt; diff <(grep -v "loaded in\|s; peak\|modelled in\|elapsed\|total run\|filter outputs for\|([0-9]* s)" $TMPDIR/run2.txt) <(grep -v "loaded in\|s; peak\|modelled in\|elapsed\|total run\|filter outputs for\|([0-9]* s)" $TMPDIR/run3.txt) && echo IDENTICAL; python tools/entry.py handover entries/coen-cagli-2015 2>&1 | tail -3; ls executed/coen-cagli-2015/handover
```

```
{
 "entry": "coen-cagli-2015",
 "python": "3.13",
 "results": [
  {
   "notebook": "reproduce_coen_cagli_2015.ipynb",
   "ok": true,
   "seconds": 1564,
   "error": null
  }
 ]
}
IDENTICAL
wrote executed/coen-cagli-2015/handover
coen-cagli-2015.yaml
pvc8.py
reproduce_coen_cagli_2015.ipynb
```

**Agent calls Bash**

```bash
git status --short; date -u
```

```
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
?? attempts/coen-cagli-2015-01.yaml
?? entries/coen-cagli-2015/
?? scripts
Mon Dec 14 01:16:11 UTC 2026
```

**Agent calls Bash**

```bash
ls -la .bashrc .profile .gitconfig .mcp.json .idea .vscode scripts 2>&1 | head -20
```

```
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 13 22:52 .bashrc
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 13 22:52 .gitconfig
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 13 22:52 .idea
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 13 22:52 .mcp.json
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 13 22:52 .profile
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 13 22:52 .vscode
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 13 22:52 scripts
```

**Agent**

## Report: coen-cagli-2015 on CRCNS pvc-8

All steps from 1 to 6 are done. The final notebook run passed in 26 minutes, the entry checks show 0 errors, and the handover package is built. Nothing is committed.

### 1. Outcomes

| Claim | Outcome |
|---|---|
| fig1-mean-mr | reproduced (0.691) |
| fig1b-grating-correlation | not reproduced (rho 0.374; tolerance starts at 0.378) |
| fig1c-nmr | partially reproduced (mean 1.488 holds; 25,626 cases, not 38,591) |
| fig1c-significant-weaker | partially reproduced (95.5% holds; 10,197 cases, not 17,200) |
| sel-126-modulated | reproduced (122 to 137 under several readings) |
| fig2-standard-model | reproduced, rests on an assumption (0.512 and 0.474 under two readings; main reading 0.429) |
| fig3a, fig3b, fig6a, fig6b, homogeneity-beats-drive, fig5b-flexible-better, fig5b-balanced-tertile, fig7e, supp-table1, supp-fig1-center-model | not reproduced |
| fig7d-same-image-across-neurons | partially reproduced (direction and both means hold under one reading; p = 0.0068, 119 images) |
| supp-fig3-random-gating, supp-fig2a, supp-fig6 | reproduced |
| fig7c-example-image | blocked: metadata_insufficient (no image index, and Figure 7a is not in the text) |
| supp-fig7-grating-filters | blocked: data_missing (outside image database cannot be pinned; the model's training code is only available on request) |
| supp-fig2c, supp-fig5 | blocked: data_missing (the added experiments are not in the data set) |
| supp-modeling-heuristic | blocked: other (not attempted in this run) |

No outcome changes across the five seeds.

### 2. Dataset, assumptions and questions

**Version:** recorded as `unversioned`. The files under `live/` match `checksums.md5`, and each one has the same size and CRC-32 as its copy in `kohn_data.zip` (2015).

**Findings about the data:**
- **Size gratings out of order (major):** in sessions 01–07 the 224 size-tuning gratings are stored in a different order from sessions 08–10 and from the order the data set's own script assumes. Only 8 of 224 positions hold the same image.
- **Paper's neurons not marked (major):** the files do not flag the paper's 207 or 126 neurons. The centred-neuron flag (`INDCENT`) marks 392, and the Methods' criteria keep 293 or 247 neurons.
- **Homogeneity values give different classes from the paper (major):** with the paper's 0.5 threshold, `P_HOMOG` makes 91.5% of the modelled neuron-image pairs homogeneous. No neuron is mostly heterogeneous, although the paper describes such neurons. This is why every homogeneity claim fails.
- **Missing homogeneity values (major):** `P_HOMOG` is empty for 33% of image pairs, and the data description does not say why.
- **Minor:**
  - 46 centred neurons have filter parameters (`RF_TUNING`) of all zeros.
  - The RF position and filter parameter codes are not explained.
  - The large images of animal 3 are 125 px, where the paper says 150 px.
  - Stimuli last 105–106 ms and blanks 211 ms, where the paper says 100 and 200 ms.
- **The data set's script disagrees with the Methods:** its homogeneity rule also requires the small image's value below 0.25, and it counts spikes 50–156 ms after onset (Methods: 50–150 ms).

**Assumptions:**
- `INDCENT` stands for the paper's "RF centred" criterion.
- In `RF_TUNING`, "scale" s is pyramid level s−1 and the orientation codes run in the pyramid's order. These readings predict the responses best and match the paper's frequencies.
- Prediction quality is also computed as one ratio over all held-out pairs. The per-pair average the claims file names is numerically unstable here.
- The 126-neuron subset is chosen by a likelihood ratio test (147 neurons).

**Questions for the paper's authors** (recorded as `methods_unavailable` findings):
- How prediction quality was averaged, and how the oracle was computed.
- Which test selected the 126 neurons, and which response criterion selected the 207.
- Which grating responses give the grating modulation ratio used for normalising.
- Which image's homogeneity value gates the surround, and whether the deposited `P_HOMOG` is what the paper used.
- Which per-case test the significance counts in Figure 1c use.

**Questions to a reader:** none.

### 3. Protocol gaps
1. When the claims file lists many readings, "reproduced under any reading" lets a numerically unstable reading decide (fig2). I applied the rule, marked the outcome assumed, and explained this in the notes.
2. Nothing covers a downstream subset when several selection readings match. I chose one before seeing the downstream results and showed the others.
3. The protocol requires every random-draw result under five seeds but does not scale this to dozens of bootstrap tests. I re-ran the main reading of each claim under the four extra seeds.
4. The criteria have no "partially reproduced" clause when only some expected values hold. I used `partially_reproduced` for fig1c-nmr, fig1c-significant-weaker and fig7d and explained why in each.
5. The time rule offers only `too_large` for claims not reached, not for one skipped to save time on the data set's claims. I used `other` for supp-modeling-heuristic.
6. The paper's text under `paper/` has no figure images, so claims that need a figure (fig7c) cannot be tested.

### 4. Runtime and failures
- Notebook: 26 minutes per run, peak memory 5.9 GB. Analysis started 22:56 and ended 01:16 UTC.
- Five flexible-model cross-validations predicted unbounded responses. They are flagged as failed and left out (2 in the main subset).
- No command failed in the final run.

## End of run

89 turns, 137 minutes, $9.54 at API prices, result: success.
