# duncan-2009 · author-revise-1 · run 52846682636

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; git log --stat -3 | head -40; ls -R entries/duncan-2009 transcripts/duncan-2009 paper questions | head -80; cat transcripts/duncan-2009/verifier-1-report.md
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/a915e9be-c7e9-4fc5-abc1-23c2633bbd7c/tool-results/b47qe0dp1.txt

Preview (first 2KB):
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
[... 19 more lines not kept]
```

```
Wed Dec 30 21:57:10 UTC 2026
commit 4c0a7f41ae3b93f7f983a5de9974f00a19d7e3a0
Author: github-actions[bot] <github-actions[bot]@users.noreply.github.com>
Date:   Wed Dec 30 21:46:31 2026 +0000

    Agent run on duncan-2009: verifier-1 (success)
    
    Run: https://github.com/encorescience/encore-registry/actions/runs/52837250433
    
    Account: unverified

 .github/ISSUE_TEMPLATE/author-response.yml         |     88 +
 .github/ISSUE_TEMPLATE/outside-attempt.yml         |     39 +
 .github/ISSUE_TEMPLATE/outside-run.yml             |     22 +
 .github/ISSUE_TEMPLATE/run-request.yml             |     54 +
 .github/workflows/attempt.yml                      |     63 +
 .github/workflows/check.yml                        |    246 +
 .github/workflows/colab.yml                        |     80 +
 .github/workflows/intake.yml                       |    117 +
 .github/workflows/manifest.yml                     |     92 +
[... 192 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 45
}
```

```
45	### 1. Get the paper
46	
47	The workflow puts the paper's full text, and its PDF where there is one, under
48	`paper/`: the main text, the Methods, and the supplement. Read the text; open
49	the PDF only to read a figure or a table the text garbles. If the full text is
50	not there, or lacks the Methods or a supplement the results rest on, stop:
51	write no claims, and end with a report that names what is missing, so that it
52	can be supplied. Never write claims from the abstract. Do not copy figures.
53	Do not look at the dataset's data: its title and description on the archive
54	are enough to know which paper and which experiments it is meant to hold. A
55	data descriptor under `paper/` (`<id>.data-description.txt`, the dataset's own
56	documentation) is a longer description, to be read for that alone; it is not
57	the paper, and no claim comes from it.
58	
59	### 2. Read the paper's code
60	
61	Read the code the paper links to before writing criteria. Say what it holds,
62	and record the repository and commit read. Where the Methods leave a choice
63	open and the code settles it, follow the code and say so. Where they disagree,
64	follow the Methods for the main result and name the code's choice as a
[... 756 more lines not kept]
```

**Agent calls Bash**

```bash
wc attempts/duncan-2009-01.yaml claims/duncan-2009.yaml entries/duncan-2009/*; cat attempts/duncan-2009-01.yaml
```

```
<persisted-output>
Output too large (40.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/a915e9be-c7e9-4fc5-abc1-23c2633bbd7c/tool-results/bjh12hhhn.txt

Preview (first 2KB):
   666   6338  40662 attempts/duncan-2009-01.yaml
   783   7270  45756 claims/duncan-2009.yaml
    53    407   3305 entries/duncan-2009/README.md
    22    123    921 entries/duncan-2009/entry.yaml
  1128   7212  56273 entries/duncan-2009/localiser.py
  1874   9977  81320 entries/duncan-2009/reproduce_duncan_2009.ipynb
     9      9     77 entries/duncan-2009/requirements.in
  1511   3031 117004 entries/duncan-2009/requirements.lock.txt
  6046  34367 345318 total
schema_version: 3
id: duncan-2009-01
datasets:
- archive: openneuro
  id: ds000107
  version: '00001'
  doi: 10.18112/openneuro.ds000107.v00001
[... 34 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/duncan-2009-01.yaml",
 "offset": 30
}
```

```
30	  source: https://templateflow.s3.amazonaws.com/tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-01_atlas-HOCPA_desc-th0_dseg.nii.gz,
31	    version id oRHEgz_dcZG2deHa4iM8SKR4J8vlI.J6
32	outcomes:
33	- claim: behav-accuracy
34	  outcome: reproduced
35	  notebook: reproduce_duncan_2009.ipynb
36	  output: claim:behav-accuracy
37	  measured:
38	  - 0.833
39	  - 0.011
40	  notes: The hit rate is 0.833 (0.791 +/- 0.079) and the false alarm rate 0.0110 (0.011 +/- 0.0011), over
41	    45 subjects. The two readings of which press belongs to which trial give the same assignment for every
42	    trial. Hit rates run from 0.51 to 0.98 over subjects.
43	  deviations:
44	  - The 45 subjects with responses in both runs are used. The paper had 39. sub-41's second run is cut
45	    off after 339 of 384 trials.
46	- claim: behav-dprime-category
47	  outcome: reproduced
48	  notebook: reproduce_duncan_2009.ipynb
49	  output: claim:behav-dprime-category
[... 618 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "entries/duncan-2009/localiser.py"
}
```

```
1	"""Loading and analysis of OPENNEURO:ds000107 (snapshot 00001) for Duncan et al. (2009).
2	
3	FSL 4.0, which the paper used, cannot be installed from a Python lock file, so its steps are written
4	here after the publications the paper cites and FSL's documentation. Each parameter's source is given
5	where it is set: M1 to M7 are the shared methods in the opening comment of claims/duncan-2009.yaml
6	(which cite the paper); "standard choice" marks a detail that the paper leaves open and that is not
7	expected to change an outcome; the open details that could change one are run under every reading.
8	
9	Nothing is written to disk except the small temporary transform files ANTs makes itself.
10	"""
11	import gzip
12	import hashlib
13	import io
14	import os
15	import struct
16	import time
17	import zlib
18	from concurrent.futures import ProcessPoolExecutor
19	
20	os.environ.setdefault("ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS", "1")
[... 1109 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/duncan-2009.yaml | head -c 24000; ls executed/duncan-2009 questions | grep -i -A3 -B3 dunc; ls -la executed/duncan-2009; cat entries/duncan-2009/README.md entries/duncan-2009/entry.yaml
```

```
# Claims for Duncan et al. (2009), "Consistency and variability in
# functional localisers", NeuroImage, doi:10.1016/j.neuroimage.2009.03.014.
#
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-30,
# protocol as stated in docs/protocol.md.
#
# Text read: the full text as served by PubMed Central (PMC2686646, JATS flattened), with the
# Methods, Tables 1 to 3 and all figure legends. The text cites no supplement. No PDF was
# supplied and the figure images could not be fetched, so what only the images show was not
# read: the bar heights of Figure 2D and which pairs carry its asterisk, and in Figure 3 the
# mean ratios at Z > 2.3 and Z > 3.09 and the white numbers of included subjects. No claim
# gives a value for these. The dataset was not looked at beyond its title on OpenNeuro, "Word
# and object processing".
#
# Code: the paper links no analysis code. It names FSL 4.0 and Freesurfer, third-party tools.
# None was read, so nothing below is settled by code.
#
# Data the paper used
# - 45 healthy, right-handed, monolingual English speakers (23 M, 22 F; 19 to 38 years, mean 25).
#   The paper reports no exclusions from the imaging analyses. If the dataset holds another
[... 482 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c 22500 claims/duncan-2009.yaml
```

```
0 lie in the occipito-temporal sulcus, 18 on the
    crest of the posterior fusiform gyrus and 7 on the crest of the inferior temporal gyrus.
  source: Results, Inter-subject variability, paragraph 1; Figure 2C, left
  quote: the majority of peaks ( n = 20) falling within the occipito-temporal sulcus. Another 18 were
    located on the crest of the posterior fusiform gyrus and 7 were in on the crest of the inferior
    temporal gyrus
  expected:
  - quantity: peaks in the occipito-temporal sulcus
    value: 20
    tolerance: 2
    unit: subjects
  - quantity: peaks on the posterior fusiform gyrus
    value: 18
    tolerance: 1.8
    unit: subjects
  - quantity: peaks on the inferior temporal gyrus
    value: 7
    tolerance: 0.7
    unit: subjects
  criterion: Each peak of inter-words-all-have-peak is placed relative to that subject's own
[... 366 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dump.py <<'E'
import json,sys
nb=json.load(open(sys.argv[1]));a,b=int(sys.argv[2]),int(sys.argv[3])
for i,c in enumerate(nb['cells'][a:b],a):
    print(f"\n#### [{i}] {c['cell_type']} {c['metadata'].get('tags','')}\n"+''.join(c['source']))
    for o in c.get('outputs',[]):
        t=''.join(o.get('text',o.get('data',{}).get('text/plain',[])))
        print('---OUT\n'+t[:5000])
E
python3 $TMPDIR/dump.py executed/duncan-2009/reproduce_duncan_2009.ipynb 0 21 > $TMPDIR/a.txt
python3 $TMPDIR/dump.py executed/duncan-2009/reproduce_duncan_2009.ipynb 21 60 > $TMPDIR/b.txt
python3 $TMPDIR/dump.py executed/duncan-2009/reproduce_duncan_2009.ipynb 60 120 > $TMPDIR/c.txt
wc $TMPDIR/?.txt; ls $TMPDIR
```

```
432  3583 29046 /tmp/claude-1001/a.txt
  413  3294 23240 /tmp/claude-1001/b.txt
  570  5123 37557 /tmp/claude-1001/c.txt
 1415 12000 89843 total
-home-runner-work--temp
-home-runner-work-encore-registry-encore-registry
a.txt
b.txt
bash-edit-diff
c.txt
dump.py
plugin-tool-staging
```

**Agent calls Bash**

```bash
head -c 29500 $TMPDIR/a.txt
```

```
#### [0] markdown 
# Reproducing Duncan et al. (2009) from OPENNEURO:ds000107

Paper. Duncan KJ, Pattamadilok C, Knierim I, Devlin JT (2009). Consistency and variability in functional
localisers. *NeuroImage* 46, 1018 to 1026.
[doi:10.1016/j.neuroimage.2009.03.014](https://doi.org/10.1016/j.neuroimage.2009.03.014). The claims file was
written from the full text served by PubMed Central (PMC2686646).

Dataset. [OPENNEURO:ds000107](https://openneuro.org/datasets/ds000107/versions/00001), snapshot 00001,
[doi:10.18112/openneuro.ds000107.v00001](https://doi.org/10.18112/openneuro.ds000107.v00001). The paper predates
the archive and cites no version. 00001 is the newest snapshot; the only other one has a hash for a tag
(58054c33cce88d000ca33620) and was made three minutes earlier. Every file is read from the address the
archive's API gives for this snapshot and checked against the checksum in its `id`; the ids are printed below.

What is tested. 49 subjects, two localiser runs and one T1 scan each; the paper reports 45 subjects.

Method. The paper used FSL 4.0, which cannot be installed from a Python lock file. Its steps are written out
in `localiser.py`: discard two images, realign, smooth at 6 mm, prewhitened GLM with a double gamma response and
motion covariates, 12-DOF affine to the MNI-152 template, fixed effects over runs, FLAME stage 1 over subjects.
ANTs does the registration; the tissue segmentation is the algorithm the paper cites (Zhang et al. 2001). No result rests on a random number;
[... 411 more lines not kept]
```

**Agent calls Bash**

```bash
cat $TMPDIR/b.txt
```

**Agent calls Bash**

```bash
head -c 29000 $TMPDIR/c.txt
```

```
#### [21] code ['finding-responses']
import localiser as loc
files = loc.list_files()
t = loc.behaviour(files)
n = t.groupby(["sub", "run"]).pressed.sum().unstack()
print("Runs without any response:", [f"{s} run {r}" for s in n.index for r in (1, 2) if n.loc[s, r] == 0], "; sub-43 has no response columns")
print("Subjects with responses in both runs:", int((n > 0).all(axis=1).sum()), "of 49 (paper: 39 of 45)")
print("participants.tsv in the snapshot:", "participants.tsv" in files)
---OUT
Runs without any response: ['sub-03 run 2', 'sub-09 run 1', 'sub-09 run 2', 'sub-29 run 2'] ; sub-43 has no response columns
Subjects with responses in both runs: 45 of 49 (paper: 39 of 45)
participants.tsv in the snapshot: False


#### [22] markdown 
## Behaviour

The 45 subjects with responses in both runs. sub-41's second run lacks its last 45 trials.

#### [23] markdown 
[... 392 more lines not kept]
```

```
#### [60] code ['claim:words-over-consonants-group-only']
res = verdict["words-over-consonants-group-only"][1]
print("group peak in the ventral mask: Z = %.2f at %s" % (main["ventral"]["words_consonants"]["z"], main["ventral"]["words_consonants"]["xyz"].astype(int)))
print(pd.DataFrame(res, columns=["threshold", "group active", "subjects without, words>consonants", "subjects without, words>fixation", "reading (a) holds", "R words>consonants", "reading (b) holds", "outcome"]).to_string(index=False))
print("R for words > fixation:", np.nanmean(main["ventral"]["R"], 0).round(2))
print("Outcomes over the 24 readings, by threshold:", {t: dict(collections.Counter(j["a"]["words-over-consonants-group-only"][1][i][-1] for j in judged[:24])) for i, t in enumerate(loc.THRESHOLDS)})
---OUT
group peak in the ventral mask: Z = 5.23 at [-42 -45 -18]
 threshold  group active  subjects without, words>consonants  subjects without, words>fixation  reading (a) holds  R words>consonants  reading (b) holds    outcome
      1.64          True                                   1                                 0               True                0.10               True reproduced
      2.30          True                                  14                                 0               True                0.05               True reproduced
      3.09          True                                  20                                 0               True                0.02               True reproduced
      4.00          True                                  39                                 1              False                0.00               True reproduced
      5.00          True                                  46                                 1              False                0.00               True reproduced
R for words > fixation: [0.7  0.62 0.52 0.41 0.27]
Outcomes over the 24 readings, by threshold: {1.64: {'reproduced': 24}, 2.3: {'reproduced': 24}, 3.09: {'reproduced': 
[... 433 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29000 $TMPDIR/c.txt; cat executed/duncan-2009/*.json executed/duncan-2009/.clean-run.json; nproc; free -g|head -2
```

```
smaller run's voxels common to both falls from 0.91 to 0.71 and from 0.93 to 0.63, and the centers of the two runs' voxels move apart, from 1.8 to 4.0 mm and from 1.5 to 5.5 mm. Both measures give this under all 24 readings.

#### [110] markdown 
### fig3b-contiguous-lowest-threshold

> With regions defined as the active voxels contiguous with the peak and within 9 mm of it, overlap is again highest at the lowest threshold, with mean consistency ratios of 0.50 for words and 0.45 for objects.

Results, Intra-subject variability, paragraph 3; Figure 3B.

#### [111] code ['claim:fig3b-contiguous-lowest-threshold']
print("Mean consistency ratio of the contiguous region at Z > 1.64, words and objects")
summary("fig3b-contiguous-lowest-threshold", m7=True, m6=True)
print(pd.DataFrame({(n, k): f(main[n]["C"]) for n in ("ventral", "lateral") for k, f in (("mean", lambda r: np.nanmean(r, 0)), ("SEM", sem))}, index=loc.THRESHOLDS).round(3).to_string())
---OUT
Mean consistency ratio of the contiguous region at Z > 1.64, words and objects
ADOPTED: reproduced [0.434, 0.518]
  reproduced: 48 readings, values from [0.434, 0.415] to [0.556, 0.518]
  M7 ('cluster', True, 26) M6a reproduced [0.434, 0.518] M6b reproduced [0.434, 0.518]
  M7 ('cluster', True, 6) M6a reproduced [0.435, 0.518] M6b reproduced [0.435, 0.518]
  M7 ('cluster', False, 26) M6a reproduced [0.41 , 0.478] M6b reproduced [0.41 , 0.478]
[... 129 more lines not kept]
```

**Agent**

I've read the report, the record and the notebook. Next I'm checking what the archive and the paper can settle: header times, sub-43's events and the Destrieux atlas.

**Agent calls Bash**

```bash
date -u; python3 $TMPDIR/dump.py executed/duncan-2009/reproduce_duncan_2009.ipynb 119 140; ls transcripts/duncan-2009; ls questions | head -3; cat questions/README.md | head -40; git status --short | head; grep -n -i "contiguous\|counterbal\|high-pass\|lost\|segment\|Freesurfer\|occipito-temporal sulcus" paper/*.txt | cut -c1-900
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd entries/duncan-2009; PY=$(ls -d ../../executed/duncan-2009/.venv/bin/python); $PY --version
cat > $TMPDIR/hdr.py <<'E'
import sys; sys.path.insert(0,'.')
import localiser as loc, collections, zlib, nibabel as nib, numpy as np, requests
from concurrent.futures import ThreadPoolExecutor
files=loc.list_files()
def h(f):
    r=requests.get(files[f]["urls"][0],headers={"Range":"bytes=0-65535"},timeout=60)
    c=r.content; s=10; 
    if c[3]&8: s=c.index(b"\0",s)+1
    mt=int.from_bytes(c[4:8],'little'); name=c[10:s]
    raw=zlib.decompressobj(-15).decompress(c[s:])[:400]
    H=nib.Nifti1Header(raw[:348],check=False)
    return f,mt,name,H,raw[348:352]
fs=[f for f in files if f.endswith("nii.gz")]
with ThreadPoolExecutor(16) as p: R=list(p.map(h,fs))
for k in ("descrip","aux_file","db_name","intent_name","session_error","regular","toffset","extents"):
    for kind in ("bold","T1w"):
        print(kind,k,collections.Counter(str(r[3][k]) for r in R if kind in r[0]).most_common(5))
print("gz mtime",collections.Counter(r[1] for r in R).most_common(5)); print(collections.Counter(r[2] for r in R).most_common(3)); print("ext",collections.Counter(r[4] for r in R))
for f in ("sub-43/func/sub-43_task-onebacktask_run-01_events.tsv","sub-43/func/sub-43_task-onebacktask_run-02_events.tsv"):
    d=loc.read_events(files[f]); print(f); print(d[["onset","trial_type"]].iloc[[0,1,2,3,16,17,383,384,385,386,767]].to_string())
    e=d.onset.values; print("negative steps in file order:",[(i,e[i],e[i+1]) for i in np.where(np.diff(e)<0)[0]][:20])
print(requests.get(files["README"]["urls"][0]).text[:1500]); print(requests.get(files["CHANGES"]["urls"][0]).text[:800])
E
$PY $TMPDIR/hdr.py
curl -s "https://templateflow.s3.amazonaws.com/?list-type=2&prefix=tpl-fsaverage/&max-keys=1000" | grep -o "<Key>[^<]*164k[^<]*" | head -60; curl -s "https://templateflow.s3.amazonaws.com/?list-type=2&prefix=tpl-fsaverage/&max-keys=1000" | grep -o "<Key>[^<]*" | grep -v 164k | head -40
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
PY=../../executed/duncan-2009/.venv/bin/python
for n in tpl-fsaverage_hemi-L_den-164k_atlas-Destrieux2009_dseg.label.gii $(curl -s "https://templateflow.s3.amazonaws.com/?list-type=2&prefix=tpl-fsaverage/tpl-fsaverage_hemi-L_den-164k&max-keys=1000" | grep -o "<Key>[^<]*surf.gii" | sed 's/<Key>tpl-fsaverage.//'); do echo $n; curl -sI "https://templateflow.s3.amazonaws.com/tpl-fsaverage/$n" | grep -i "version-id\|content-length"; done
curl -s https://templateflow.s3.amazonaws.com/tpl-fsaverage/docs/atlases/Destrieux2009.md | head -30
cat > $TMPDIR/t1.py <<'E'
import sys; sys.path.insert(0,'.')
import localiser as loc, numpy as np, nibabel as nib, time, collections
from scipy.spatial import cKDTree
B="https://templateflow.s3.amazonaws.com/tpl-fsaverage/tpl-fsaverage_hemi-L_den-164k_"
g=lambda n: nib.GiftiImage.from_bytes(loc._get(B+n))
lab=g("atlas-Destrieux2009_dseg.label.gii"); key=lab.darrays[0].data; names={l.key:l.label for l in lab.labeltable.labels}
print(names)
S={}
for s in ("white","pial"):
    for v in (f"{s}.surf.gii",f"desc-std_{s}.surf.gii"):
        try: im=g(v); S[s]=im.darrays[0].data; print(v, im.darrays[0].coordsys.dataspace, S[s].min(0),S[s].max(0)); break
        except Exception as e: print(v,"no",e)
M=np.array([[0.9975,-0.0073,0.0176,-0.0429],[0.0146,1.0009,-0.0024,1.5496],[-0.0130,-0.0093,0.9971,1.1840],[0,0,0,1]])
T=loc.Template()
mid=nib.affines.apply_affine(M,(S["white"]+S["pial"])/2)
raw=(S["white"]+S["pial"])/2
gm=loc.segment(T.head*T.mask,T.mask,T.affine)
for n,p in (("mni305",raw),("->152",mid)):
    b=np.all([(p[:,i]>=-56+0*i if i==0 else p[:,i]>=(-90 if i==1 else -30)) for i in range(3)],0)&(p[:,0]<-30)&(p[:,1]<-45)&(p[:,2]<4)
    v=loc.sample(gm,T.affine,p[b]); print(n,b.sum(),"GM>.5 share",(v>.5).mean(),"mean",v.mean()); 
box=np.all([(mid[:,i]>=lo)&(mid[:,i]<=hi) for i,(lo,hi) in enumerate(loc.BOXES["ventral"])],0)
print(collections.Counter(names[k] for k in key[box]).most_common())
tree=cKDTree(mid); d,i=tree.query([[-42,-50,-20],[-43,-51,-15]]); print(d,[names[k] for k in key[i]])
E
$PY $TMPDIR/t1.py
```

**Agent calls Bash**

```bash
PY=../../executed/duncan-2009/.venv/bin/python
cat > $TMPDIR/s43.py <<'E'
import sys; sys.path.insert(0,'.')
import localiser as loc, numpy as np, collections
files=loc.list_files(); model=loc.template_events(files)
def chain(e,m,start):
    on,cond=e.onset.values,e.condition.values; keep=[];last=None
    for k,c in enumerate(m.condition):
        gap=0 if last is None else m.onset.iloc[k]-m.onset.iloc[k-1]
        target=start if last is None else last+gap
        ok=np.where((cond==c)&(np.abs(on-target)<(0.05 if last is None else 1.8 if gap>5 else .6))&~np.isin(np.arange(len(on)),keep))[0]
        if len(ok)==0: break
        keep.append(ok[np.argmin(np.abs(on[ok]-target))]); last=on[keep[-1]]
    return e.iloc[keep]
E={r:loc.read_events(files[loc.events_name("sub-43",r)]) for r in (1,2)}
P={}
for r in (1,2):
    for q in (1,2):
        for s in E[r].onset:
            c=chain(E[r],model[q],s)
            if len(c)==384: P[r,q,s]=c; print("file",r,"list",q,"start",s,"end",c.onset.max())
for r in (1,2):
    im,d,_,_=loc.read_bold(files[loc.bold_name("sub-43",r)]); n=d.shape[3]; d=d[...,2:]
    mask=loc.brain_mask_epi(d.mean(-1)); d,mo=loc.realign(d,mask); Y=loc.smooth(d,mask)[mask].astype(float)
    for k,c in P.items():
        p=loc.clock_profile(Y,c,n,mo,loc.SHIFTS); print("images",r,"pass",k,"best",p.max().round(3),loc.SHIFTS[p.argmax()],p.round(2))
    for q in (1,2):
        p=loc.clock_profile(Y,model[q],n,mo,loc.SHIFTS); print("images",r,"sub-01 list",q,p.max().round(3),loc.SHIFTS[p.argmax()])
E
$PY $TMPDIR/s43.py; date -u
```

Result: the fetched text is not kept.

```
file 1 list 1 start 0.0 end 485.9
file 2 list 2 start 0.0 end 486.7
images 1 pass (1, 1, 0.0) best 0.436 -1.5 [0.07 0.1  0.16 0.23 0.31 0.39 0.43 0.44 0.39 0.32 0.24 0.17 0.12 0.08
 0.07 0.06 0.07]
images 1 pass (2, 2, 0.0) best 0.318 -3.0 [0.04 0.06 0.1  0.17 0.24 0.29 0.32 0.3  0.25 0.19 0.13 0.08 0.05 0.05
 0.05 0.07 0.08]
images 1 sub-01 list 1 0.406 6.0
images 1 sub-01 list 2 0.263 6.0
images 2 pass (1, 1, 0.0) best 0.192 -4.5 [0.11 0.13 0.15 0.17 0.19 0.19 0.18 0.16 0.13 0.11 0.1  0.09 0.09 0.1
 0.11 0.12 0.12]
images 2 pass (2, 2, 0.0) best 0.358 -4.5 [0.14 0.19 0.24 0.3  0.34 0.36 0.35 0.31 0.26 0.21 0.15 0.12 0.1  0.09
 0.09 0.1  0.11]
images 2 sub-01 list 1 0.32 3.0
images 2 sub-01 list 2 0.493 3.0
Wed Dec 30 21:59:29 UTC 2026
```

**Agent calls Bash**

```bash
PY=../../executed/duncan-2009/.venv/bin/python
cat > $TMPDIR/s43b.py <<'E'
import sys; sys.path.insert(0,'.')
import localiser as loc, numpy as np, pandas as pd
files=loc.list_files(); model=loc.template_events(files)
for r in (1,2):
    e=loc.read_events(files[loc.events_name("sub-43",r)])
    k,_=loc.repair_events(e,model[r]); rest=e.drop(k.index)
    print("\nRUN",r,"dt pass:",np.diff(k.onset).round(1)[:20],"rest n",len(rest))
    for n,x in (("model",model[r]),("pass0",k),("rest",rest)):
        b=loc.blocks(x); print(n,len(b),[(c[:2],round(a,1),round(z-a,1)) for c,a,z in b][:40])
E
$PY $TMPDIR/s43b.py
```

```
RUN 1 dt pass: [1.  1.  1.1 1.  1.  1.  1.  1.1 1.  1.  1.  1.  1.1 1.  1.  1.  1.  1.1
 1.  1. ] rest n 384
model 24 [('wo', np.float64(0.0), np.float64(16.3)), ('co', np.float64(16.3), np.float64(16.3)), ('ob', np.float64(32.8), np.float64(16.3)), ('sc', np.float64(49.2), np.float64(16.5)), ('ob', np.float64(81.0), np.float64(16.4)), ('wo', np.float64(97.4), np.float64(16.3)), ('sc', np.float64(113.7), np.float64(16.6)), ('co', np.float64(130.3), np.float64(16.3)), ('sc', np.float64(162.0), np.float64(16.6)), ('ob', np.float64(178.6), np.float64(16.3)), ('co', np.float64(194.9), np.float64(16.3)), ('wo', np.float64(211.2), np.float64(16.3)), ('co', np.float64(243.0), np.float64(16.3)), ('sc', np.float64(259.3), np.float64(16.5)), ('wo', np.float64(275.9), np.float64(16.2)), ('ob', np.float64(292.2), np.float64(16.3)), ('wo', np.float64(324.0), np.float64(16.2)), ('ob', np.float64(340.3), np.float64(16.3)), ('co', np.float64(356.7), np.float64(16.3)), ('sc', np.float64(373.0), np.float64(16.5)), ('sc', np.float64(405.0), np.float64(16.5)), ('wo', np.float64(421.5), np.float64(16.3)), ('co', np.float64(437.9), np.float64(16.2)), ('ob', np.float64(454.1), np.float64(16.4))]
pass0 24 [('wo', np.float64(0.0), np.float64(16.3)), ('co', np.float64(16.3), np.float64(16.3)), ('ob', np.float64(32.8), np.float64(17.8)), ('sc', np.float64(50.6), np.float64(16.6)), ('ob', np.float64(84.1), np.float64(17.9)), ('wo', np.float64(102.0), np.float64(16.3)), ('sc', np.float64(118.3), np.float64(16.6)), ('co', np.float64(134.9), np.float64(16.3)), ('sc', np.float64(168.0), np.float64(16.6)), ('ob', np.float64(184.7), np.float64(17.6)), ('co', np.float64(202.4), np.float64(16.3)), ('wo', np.float64(218.7), np.float64(16.3)), ('co', np.float64(252.0), np.float64(16.3)), ('sc', np.float64(268.3), np.float64(16.6)), ('wo', np.float64(284.9), np.float64(16.3)), ('ob', np.float64(301.4), np.float64(17.7)), ('wo', np.float64(335.7), np.float64(16.3)), ('ob', np.float64(352.3), np.float64(17
[... 7 more lines not kept]
```

**Agent calls Bash**

```bash
PY=../../executed/duncan-2009/.venv/bin/python
cat > $TMPDIR/s43c.py <<'E'
import sys; sys.path.insert(0,'.')
import localiser as loc, numpy as np
from concurrent.futures import ProcessPoolExecutor
files=loc.list_files(); model=loc.template_events(files)
sh=np.arange(-15,15.1,1.0)
def job(a):
    sub,r=a
    im,d,_,_=loc.read_bold(files[loc.bold_name(sub,r)]); n=d.shape[3]; d=d[...,2:]
    mask=loc.brain_mask_epi(d.mean(-1)); d,mo=loc.realign(d,mask); Y=loc.smooth(d,mask)[mask].astype(float)
    c={("sub-01 list",q):model[q] for q in (1,2)}
    if sub=="sub-43":
        for q in (1,2):
            e=loc.read_events(files[loc.events_name(sub,q)]); k,_=loc.repair_events(e,model[q]); x=e.drop(k.index).copy(); x["onset"]-=x.onset.min()
            c["pass0",q]=k; c["other pass, rezeroed",q]=x
    else: 
        for q in (1,2): c["own",q]=loc.read_events(files[loc.events_name(sub,q)])
    return [(sub,"images",r,n,k,round(p.max(),3),sh[p.argmax()]) for k,v in c.items() for p in [loc.clock_profile(Y,v,n,mo,sh)]]
with ProcessPoolExecutor(4) as p:
    for q in p.map(job,[("sub-43",1),("sub-43",2),("sub-19",1),("sub-02",1)]): print(*q,sep="\n")
E
time $PY $TMPDIR/s43c.py; date -u
```

```
('sub-43', 'images', 1, 165, ('sub-01 list', 1), np.float64(0.406), np.float64(5.0))
('sub-43', 'images', 1, 165, ('sub-01 list', 2), np.float64(0.265), np.float64(5.0))
('sub-43', 'images', 1, 165, ('pass0', 1), np.float64(0.44), np.float64(-2.0))
('sub-43', 'images', 1, 165, ('other pass, rezeroed', 1), np.float64(0.53), np.float64(1.0))
('sub-43', 'images', 1, 165, ('pass0', 2), np.float64(0.318), np.float64(-3.0))
('sub-43', 'images', 1, 165, ('other pass, rezeroed', 2), np.float64(0.307), np.float64(3.0))
('sub-43', 'images', 2, 165, ('sub-01 list', 1), np.float64(0.319), np.float64(3.0))
('sub-43', 'images', 2, 165, ('sub-01 list', 2), np.float64(0.493), np.float64(3.0))
('sub-43', 'images', 2, 165, ('pass0', 1), np.float64(0.188), np.float64(-5.0))
('sub-43', 'images', 2, 165, ('other pass, rezeroed', 1), np.float64(0.256), np.float64(-1.0))
('sub-43', 'images', 2, 165, ('pass0', 2), np.float64(0.359), np.float64(-4.0))
('sub-43', 'images', 2, 165, ('other pass, rezeroed', 2), np.float64(0.522), np.float64(1.0))
('sub-19', 'images', 1, 165, ('sub-01 list', 1), np.float64(0.49), np.float64(1.0))
('sub-19', 'images', 1, 165, ('sub-01 list', 2), np.float64(0.326), np.float64(1.0))
('sub-19', 'images', 1, 165, ('own', 1), np.float64(0.492), np.float64(1.0))
('sub-19', 'images', 1, 165, ('own', 2), np.float64(0.327), np.float64(1.0))
('sub-02', 'images', 1, 165, ('sub-01 list', 1), np.float64(0.325), np.float64(-1.0))
('sub-02', 'images', 1, 165, ('sub-01 list', 2), np.float64(0.22), np.float64(-1.0))
('sub-02', 'images', 1, 165, ('own', 1), np.float64(0.367), np.float64(-2.0))
('sub-02', 'images', 1, 165, ('own', 2), np.float64(0.207), np.float64(-8.0))
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/edit.py <<'E'
p='localiser.py'; s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:80]); s=s.replace(a,b)
r('''from scipy import ndimage, special, stats
''','''from scipy import ndimage, special, stats
from scipy.spatial import cKDTree
''')
# --- sub-43
r('''    sub-43's files hold two overlapping passes of the list; the pass that starts at onset 0 is taken out
    by following the list's known order of conditions. sub-41's run 2 stops after 339 trials; the later
    ones are added with the list's conditions and sub-01's onsets.
    """
    if len(events) > 384:
''','''    sub-43's files hold two overlapping passes of the list. The pass that starts at onset 0 is found by following
    the list's known order of conditions; the rows left over are the other pass, whose onsets are counted
    from its own first trial. The other pass is used, as it fits the images of both runs better (the
    notebook's cell finding-broken-events shows both). sub-41's run 2 stops after 339 trials; the later
    ones are added with the list's conditions and sub-01's onsets.
    """
    if len(events) > 384:
        first, other = split_passes(events, model)
        return other, f"{len(events)} rows, {len(other)} kept: the pass that does not start at 0, set to its own start"
    if len(events) < 384:
        rest = model.iloc[len(events):].copy()
        rest["onset"] += events.onset.iloc[-1] - model.onset.iloc[len(events) - 1]
        rest["rt"] = np.nan
        return pd.concat([events, rest]), f"{len(events)} rows, {len(rest)} added from the list"
    return events, "as deposited"


def split_passes(events, model):
    """The two passes in an events file of sub-43: the one from onset 0, and the rest from its own start."""
    if True:
''')
r('''            if len(ok) == 0:
                return events.iloc[keep], f"chain broke after {len(keep)} trials"
            keep''','''            assert len(ok), f"no trial fits the list after {len(keep)} trials"
            keep''')
r('''        return events.iloc[keep], f"{len(events)} rows, the pass from onset 0 kept"
    if len(events) < 384:
        rest = model.iloc[len(events):].copy()
        rest["onset"] += events.onset.iloc[-1] - model.onset.iloc[len(events) - 1]
        rest["rt"] = np.nan
        return pd.concat([events, rest]), f"{len(events)} rows, {len(rest)} added from the list"
    return events, "as deposited"
''','''        other = events.drop(events.index[keep]).copy()
        other["onset"] -= other.onset.min()
        return events.iloc[keep], other
''')
a=s.index("    if True:\n"); b=s.index("def clock_profile")
s=s[:a]+"\n".join(l[4:] if l.startswith("        ") else l for l in s[a:b].split("\n")[1:])+s[b:]
# --- atlas
r('''    """Harvard-Oxford labels at the ROI voxels after a nonlinear fit of the template to the subject's scan.

    An automatic gyral labelling of the subject's own scan in standard space, in place of FreeSurfer's.
    """''','''    """Harvard-Oxford labels at the ROI voxels after a nonlinear fit of the template to the subject's scan, and
    the template coordinates (mm) that the fit gives each of these voxels, for the surface atlases.

    An automatic gyral labelling of the subject's own scan in standard space, in place of FreeSurfer's.
    """''')
r('''                                interpolator="nearestNeighbor").numpy()
''','''                                interpolator="nearestNeighbor").numpy()
    there = [ants.apply_transforms(ref, _to_ants(at[:, i].reshape(tb.shape), aff), r["fwdtransforms"]).numpy().reshape(-1)
             for i in range(3)]
''')
r('''    return lab.reshape(-1).astype(np.int16)
''','''    return lab.reshape(-1).astype(np.int16), np.stack(there, 1).astype(np.float32)
''')
r('''    out["atlas"] = warp_atlas(anat, template)
''','''    if one["own_t1"]:
        out["atlas"], out["template_xyz"] = warp_atlas(anat, template)
    else:                                   # no scan of the subject's own: the template's labels, not fitted
        out["atlas"] = sample(template.atlas, template.atlas_affine, ROI_XYZ, order=0).astype(np.int16)
        out["template_xyz"] = ROI_XYZ.astype(np.float32)
''')
r('''# The box that holds both masks, in 1 mm''','''# FreeSurfer's average surface and its two labellings of it, from TemplateFlow's versioned bucket.
FSAVERAGE = "https://templateflow.s3.amazonaws.com/tpl-fsaverage/tpl-fsaverage_hemi-L_den-164k_"
FSAVERAGE_FILES = {"white": ("white.surf.gii", "AA_medONXBi0Hdml4a6rvtCcbwgkO5p1"),
                   "pial": ("pial.surf.gii", "MypxH_gR5jc8Wxr0Ird.LfegEiTWP207"),
                   "destrieux": ("atlas-Destrieux2009_dseg.label.gii", "EtkuI3BUzlhTtYD7QgvLEEU66BSAUexm"),
                   "desikan": ("atlas-Desikan2006_seg-aparc_desc-original_dseg.label.gii", "@DESIKAN@")}
# FreeSurfer's published matrix from fsaverage (MNI-305) to MNI-152 coordinates (its wiki, CoordinateSystems)
MNI305_TO_152 = np.array([[0.9975, -0.0073, 0.0176, -0.0429], [0.0146, 1.0009, -0.0024, 1.5496],
                          [-0.0130, -0.0093, 0.9971, 1.1840], [0, 0, 0, 1]])


class Surface:
    """Left hemisphere of fsaverage, midway between its white and pial surfaces, in MNI-152 mm, with FreeSurfer's
    sulcal and gyral labels (Destrieux et al. 2010) and its gyral ones (Desikan et al. 2006)."""

    def __init__(self):
        g = {k: nib.GiftiImage.from_bytes(_get(f"{FSAVERAGE}{name}?versionId={v}")) for k, (name, v) in FSAVERAGE_FILES.items()}
        self.xyz = nib.affines.apply_affine(MNI305_TO_152, (g["white"].darrays[0].data + g["pial"].darrays[0].data) / 2)
        self.labels = {}
        for k in ("destrieux", "desikan"):
            names = {q.key: q.label for q in g[k].labeltable.labels}
            self.labels[k] = np.array([names[q] for q in g[k].darrays[0].data])

    def nearest(self, xyz, atlas, among=None):
        """Label of the surface point nearest each coordinate, among all labels or a few; and its distance."""
        keep = np.ones(len(self.xyz), bool) if among is None else np.isin(self.labels[atlas], among)
        d, i = cKDTree(self.xyz[keep]).query(xyz)
        return self.labels[atlas][keep][i], d


# The box that holds both masks, in 1 mm''')
# --- planes for overlays
r('''    out = {"sides": sides, "own_t1"''','''    planes = [sample(mean, im.affine, nib.affines.apply_affine(to_epi, p.reshape(-1, 3))).reshape(p.shape[:2]) for p in PLANES]
    out = {"planes": planes, "sides": sides, "own_t1"''')
r('''SHIFTS = np.arange(-12, 13, 1.5)
''','''SHIFTS = np.arange(-12, 13, 1.5)
# Two planes of standard space through the regions, for looking at the alignment: z = -16 and x = -42, 2 mm
PLANES = [np.stack(np.meshgrid(np.arange(-90, 91, 2.0), np.arange(-126, 91, 2.0), [-16.0], indexing="ij"), -1)[:, :, 0],
          np.stack(np.meshgrid([-42.0], np.arange(-126, 91, 2.0), np.arange(-72, 109, 2.0), indexing="ij"), -1)[0]]
''')
# --- outline with label 23
r('''    if outline == "gyri":
        m &= np.isin(sample(template.atlas, template.atlas_affine, ROI_XYZ, order=0), NAMED[name])
''','''    if outline != "box":
        codes = NAMED[name] + ((23,) if outline == "gyri+23" else ())
        m &= np.isin(sample(template.atlas, template.atlas_affine, ROI_XYZ, order=0), codes)
''')
r('''GM_LEVEL = 0.2 ''','''# Outline "gyri+23" adds the inferior lateral occipital region to the ventral mask. The lateral mask always has it. The
# atlas ends the inferior temporal gyrus where this region starts, so the outline above leaves out the hindmost part
# of the ventral box on its lateral side. Raised by the verifier; run as a variant, outside the 24 readings.
GM_LEVEL = 0.2 ''')
r('''REGION_CONTRAST = {"ventral": "words"''','''OUTLINE_VARIANT = [(f, v, "gyri+23", g) for f in ("hp100", "none") for v in (1, 2) for g in ("template", "mean", "own")]
REGION_CONTRAST = {"ventral": "words"''')
# --- rescaled study
r('''        self.run_z, self.fe, self.fe_z = {}, {}, {}
        for f in FILTERS:
''','''        self.levels()

    def levels(self):
        """Z of each run and the fixed effects of each subject, from the maps."""
        self.run_z, self.fe, self.fe_z = {}, {}, {}
        for f in self.maps:
''')
r('''    def masks(self, name, reading):''','''    def rescaled(self, f, factor=1.0, dof_lost=0.0):
        """A copy with one filter's maps, whose first level standard errors are multiplied by `factor` (one per
        contrast) and whose degrees of freedom are lowered by `dof_lost`, as if the filter had used them up."""
        import copy
        new = copy.copy(self)
        dof = self.dof[f] - dof_lost
        maps = self.maps[f].copy()
        maps[:, :, 1] *= np.square(factor) * (self.dof[f] / dof)[:, :, None, None]
        new.maps, new.dof = {f: maps}, {f: dof}
        new.levels()
        return new

    def masks(self, name, reading):''')
# --- leave four out
s+='''

def leave_four_out(m):
    """{claim: share of all choices of 45 of the 49 subjects that would reproduce it}, for one result of measure().

    Every one of the 211,876 choices is taken, so nothing is drawn at random. Only claims about individuals are covered;
    the group peak is that of all 49 subjects. The rules are those of judge(), M6 reading (a).
    """
    from itertools import combinations
    V, L, n = m["ventral"], m["lateral"], m["n"]
    out4 = np.array(list(combinations(range(n), n - 45)))
    total = lambda x: np.nansum(x) - np.nansum(np.asarray(x, float)[out4], 1)
    mean = lambda x: total(x) / total(np.isfinite(x))
    near = lambda x, e, t: np.abs(x - e) <= t + 1e-9
    sd = lambda x: np.sqrt((total((x - x.mean()) ** 2) - total(x - x.mean()) ** 2 / 45) / 44)
    res = {}
    s = [sd(V["peak_xyz"][:, i]) for i in range(3)]
    res["inter-words-rostrocaudal-spread"] = near(s[0], 5, .5) & near(s[1], 7, .7) & near(s[2], 5, .5) & (s[1] > s[0]) & (s[1] > s[2])
    w, o = [mean(V[k]) for k in ("to_group", "to_printed")], [mean(L[k]) for k in ("to_group", "to_printed")]
    res["inter-words-distance-to-group"] = near(w[0], 15.2, 1.5) | near(w[1], 15.2, 1.5)
    res["inter-objects-distance-to-group"] = (near(o[0], 9.2, 1) & (o[0] < w[0])) | (near(o[1], 9.2, 1) & (o[1] < w[1]))
    res["intra-peak-distance"] = near(mean(V["run_distance"]), 7.4, .74) & near(mean(L["run_distance"]), 8.3, .83)
    res["intra-peaks-same-place"] = np.any([near(total(V[k] <= 3), 17, 1.7) & near(total(L[k] <= 3), 11, 1.1) for k in ("run_distance", "run_offset")], 0)
    res["intra-peaks-far-apart"] = near(total(V["run_distance"] > 12), 12, 1.2) & near(total(L["run_distance"] > 12), 12, 1.2)
    rv, rl, cv, cl = ([mean(q[k][:, t]) for t in range(5)] for q, k in ((V, "R"), (L, "R"), (V, "C"), (L, "C")))
    top = lambda r: np.all([r[0] > x for x in r[1:]], 0)
    res["fig3a-overlap-lowest-threshold"] = near(rv[0], .64, .059) & near(rl[0], .60, .078) & top(rv) & top(rl)
    res["fig3a-overlap-falls-with-threshold"] = np.all([np.diff(r, axis=0) < 0 for r in (rv, rl)], (0, 1))
    three = [[(a + b) / 2 for a, b in zip(rv, rl)], rv, rl]
    res["fig3a-overlap-highest-thresholds"] = np.any([near(r[3], .30, .098) & near(r[4], .21, .098) for r in three], 0)
    none = lambda q, how: ~getattr(q["V"][:, :, 4] > 0, how)(1)
    res["froi-missing-at-highest-threshold"] = np.any([near(total(none(V, h)), 8, .8) & near(total(none(L, h)), 18, 1.8) for h in ("any", "all")], 0)
    res["fig3b-contiguous-lowest-threshold"] = near(cv[0], .50, .098) & near(cl[0], .45, .098) & top(cv) & top(cl)
    res["fig3b-contiguous-highest-threshold"] = near(cv[4], .27, .098) & near(cl[4], .21, .118) & (cv[4] < cv[0]) & (cl[4] < cl[0])
    return {k: float(np.mean(v)) for k, v in res.items()}
'''
open(p,'w').write(s)
E
cp localiser.py $TMPDIR/localiser_orig.py; python3 $TMPDIR/edit.py
v=$(curl -sI "https://templateflow.s3.amazonaws.com/tpl-fsaverage/tpl-fsaverage_hemi-L_den-164k_atlas-Desikan2006_seg-aparc_desc-original_dseg.label.gii" | grep -i version-id | tr -d '\r' | awk '{print $2}'); echo "$v"; sed -i "s|@DESIKAN@|$v|" localiser.py
sed -n '/^def repair_events/,/^def clock_profile/p' localiser.py
cat > $TMPDIR/t2.py <<'E'
import sys; sys.path.insert(0,'.')
import localiser as loc, numpy as np, time, collections
files=loc.list_files(); T=loc.Template(); model=loc.template_events(files); S=loc.Surface()
from concurrent.futures import ProcessPoolExecutor
if __name__=="__main__":
    with ProcessPoolExecutor(4) as p: R=list(p.map(loc.process_subject,[(files,s,T,model) for s in ("sub-01","sub-21","sub-43","sub-08")]))
    for r in R:
        t=r["template_xyz"]; print(r["sub"],r["seconds"],[x["events"] for x in r["runs"]],[(x["clock"].max().round(3),loc.SHIFTS[x["clock"].argmax()]) for x in r["runs"]],"move",np.linalg.norm(t-loc.ROI_XYZ,axis=1).mean().round(2), "HO agree",(loc.sample(T.atlas,T.atlas_affine,t,0)==r["atlas"]).mean().round(3))
    import pickle; pickle.dump(R,open(sys.argv[1],"wb"))
    print(np.unique(S.labels["desikan"]))
E
time ../../executed/duncan-2009/.venv/bin/python $TMPDIR/t2.py $TMPDIR/four.pkl; date -u
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
sed -i 's/np.array(\[names\[q\] for q in g\[k\]/np.array([names.get(q, "none") for q in g[k]/' localiser.py
time ../../executed/duncan-2009/.venv/bin/python $TMPDIR/t2.py $TMPDIR/four.pkl; date -u
```

```
sub-01 (112.61803150177002, 41.07034087181091) ['as deposited', 'as deposited'] [(np.float64(0.445), np.float64(-1.5)), (np.float64(0.421), np.float64(-1.5))] move 0.73 HO agree 1.0
sub-21 (115.22324275970459, 9.888350009918213) ['as deposited', 'as deposited'] [(np.float64(0.559), np.float64(-1.5)), (np.float64(0.545), np.float64(-1.5))] move 0.0 HO agree 1.0
sub-43 (114.75506258010864, 41.19355916976929) ['768 rows, 384 kept: the pass that does not start at 0, set to its own start', '768 rows, 384 kept: the pass that does not start at 0, set to its own start'] [(np.float64(0.53), np.float64(1.5)), (np.float64(0.516), np.float64(0.0))] move 1.23 HO agree 1.0
sub-08 (116.45552635192871, 40.8512065410614) ['as deposited', 'as deposited'] [(np.float64(0.529), np.float64(0.0)), (np.float64(0.458), np.float64(0.0))] move 1.08 HO agree 1.0
['bankssts' 'caudalanteriorcingulate' 'caudalmiddlefrontal' 'cuneus'
 'entorhinal' 'frontalpole' 'fusiform' 'inferiorparietal'
 'inferiortemporal' 'insula' 'isthmuscingulate' 'lateraloccipital'
 'lateralorbitofrontal' 'lingual' 'medialorbitofrontal' 'middletemporal'
 'none' 'paracentral' 'parahippocampal' 'parsopercularis' 'parsorbitalis'
 'parstriangularis' 'pericalcarine' 'postcentral' 'posteriorcingulate'
 'precentral' 'precuneus' 'rostralanteriorcingulate'
 'rostralmiddlefrontal' 'superiorfrontal' 'superiorparietal'
 'superiortemporal' 'supramarginal' 'temporalpole' 'transversetemporal'
 'unknown']

real	2m0.304s
user	7m19.015s
sys	0m10.635s
Wed Dec 30 22:03:27 UTC 2026
[This command modified 1 file you've previously read: localiser.py. Call Read before editing.]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/load.py <<'E'
import sys,time,pickle,resource; sys.path.insert(0,'.')
import localiser as loc
if __name__=="__main__":
    t=time.time(); r=loc.load_all(); pickle.dump(r,open(sys.argv[1],"wb"),protocol=5)
    print(len(r[2]),(time.time()-t)/60,"min; GB",resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
E
time ../../executed/duncan-2009/.venv/bin/python $TMPDIR/load.py $TMPDIR/all.pkl; date -u
```

**Agent calls Bash**

```bash
sleep 20; cat >> localiser.py <<'E'


def read_header(record):
    """The NIfTI header at the start of a .nii.gz file, from its first 64 kB."""
    content = _get(record["urls"][0], {"Range": "bytes=0-65535"})
    start = 10
    if content[3] & 8:
        start = content.index(b"\0", start) + 1
    return nib.Nifti1Header(zlib.decompressobj(-15).decompress(content[start:])[:348], check=False)
E
cat > $TMPDIR/nbedit.py <<'E'
import json
P='reproduce_duncan_2009.ipynb'; nb=json.load(open(P)); C=nb['cells']; assert len(C)==127
src=lambda i:''.join(C[i]['source'])
def put(i,s): C[i]['source']=s.splitlines(keepends=True)
def rep(i,a,b):
    s=src(i); assert s.count(a)==1,(i,s.count(a),a[:70]); put(i,s.replace(a,b))
rep(4,'print("Best shift of the events against the images, all runs:"','''odd = [(r["sub"], k + 1, float(loc.SHIFTS[max(x["clock"], x["clock_other"], key=max).argmax()])) for r in results for k, x in enumerate(r["runs"])]
print("Runs (subject, run, s) whose best shift is neither -1.5 nor 0:", [o for o in odd if o[2] not in (-1.5, 0.0)])
print("Best shift of the events against the images, all runs:"''')
rep(6,'''# How the first level behaves on noise: autoregressive (coefficient 0.4), from one seeded generator
n = 163
e = np.random''','''outside = {n: [int((loc.region(n, "box", v, template) & ~loc.region(n, "gyri", v, template) & (study.gm["template"] >= loc.GM_LEVEL)).sum()) for v in (1, 2)] for n in loc.BOXES}
print("Voxels that the outline 'box' adds to 'gyri' once the grey matter limit is applied (1 mm, 2 mm):", outside)
new = loc.region("ventral", "gyri+23", 1, template) & ~loc.region("ventral", "gyri", 1, template)
print("Ventral box voxels in the inferior lateral occipital region (label 23), which 'gyri' leaves out:", int(new.sum()), "; of them grey matter:", int((new & (study.gm["template"] >= loc.GM_LEVEL)).sum()))

# How the first level behaves on noise: autoregressive (coefficient 0.4) and white, from one seeded generator
n = 163
white = np.random''')
rep(6,'''normal(size=(4000, n + 50))
''','''normal(size=(4000, n + 50))
e = white.copy()
''')
s=src(6); k=s.index('for name, H in (("no filter"'); put(6,s[:k]+'''noise_sd, dof_lost = {}, {}
for f, H in (("none", np.eye(n)), ("hp100", loc.highpass_matrix(n))):
    dof_lost[f] = max(np.trace(np.eye(n) - H) - 1, 0)         # the mean is counted already
    for kind, x in (("autoregressive", e), ("white", white)):
        b_, v_, dof = loc.film(x[:, 50:] @ H.T, H @ X, np.ones((20, 20, 10), bool), C)
        z = loc.t_to_z(b_ / np.sqrt(v_), dof)
        if kind == "autoregressive":
            noise_sd[f] = z.std(0)
        print(f"Noise, {kind}, filter {f}: SD of Z over contrasts {z.std(0).min():.2f} to {z.std(0).max():.2f} (1 is exact); share above 1.64 {np.mean(z > 1.64):.3f} (0.05)")
print("Degrees of freedom the filter uses, not taken off in the main analysis:", {f: round(float(x), 1) for f, x in dof_lost.items()}, "of", dof)
''')
rep(11,'''print(f"\\nOther {len(rest)} runs''','''close = rest.assign(margin=rest.own - rest.other).nsmallest(4, "margin")
print("\\nSmallest margins among the runs left as they are:")
print(close.round(3).to_string(index=False))
print(f"\\nOther {len(rest)} runs''')
rep(15,'''print({r["sub"]: [x["events"]''','''model = loc.template_events(files)
for r in (1, 2):
    im, d, _, _ = loc.read_bold(files[loc.bold_name("sub-43", r)])
    n_vols, d = d.shape[3], d[..., 2:]
    mask = loc.brain_mask_epi(d.mean(-1))
    d, motion = loc.realign(d, mask)
    Y = loc.smooth(d, mask)[mask].astype(float)
    print(f"\\nsub-43 images of run {r}: variance explained, by shift of the events ({loc.SHIFTS[0]} to {loc.SHIFTS[-1]} s in steps of 1.5)")
    for q in (r, 3 - r):
        raw = loc.read_events(files[loc.events_name("sub-43", q)])
        for name, ev in zip(("the pass from onset 0", "the other pass, set to its own start"), loc.split_passes(raw, model[q])):
            p = loc.clock_profile(Y, ev, n_vols, motion, loc.SHIFTS)
            print(f"   events file {q}, {name}: best {p.max():.2f} at {loc.SHIFTS[p.argmax()]:+.1f} s;", p.round(2))
print()
print({r["sub"]: [x["events"]''')
s=src(19); put(19,s+'''
from concurrent.futures import ThreadPoolExecutor
images = sorted(f for f in files if f.endswith("nii.gz"))
with ThreadPoolExecutor(8) as pool:
    heads = list(pool.map(lambda f: loc.read_header(files[f]), images))
print("\\nText and time fields of the", len(heads), "image headers:", {k: sorted({str(np.asarray(h[k]).item()) for h in heads}) for k in ("descrip", "aux_file", "db_name", "intent_name", "toffset", "session_error")})
''')
rep(24,'''print("Trials whose response''','''print("Latest recorded reaction time %.0f ms, and shortest time to the next stimulus %.0f ms" % (act.rt.max(), 1000 * act.groupby(["sub", "run"]).onset.diff().min()))
print("Trials whose response''')
rep(39,'''(loc.MAIN, {"ols": True})]
''','''(loc.MAIN, {"ols": True})] + [(r, {}) for r in loc.OUTLINE_VARIANT]
''')
s=src(39); k=s.index('nums = lambda'); put(39,s[:k]+'''


def voxel_anova(reading, name, swap_subs=(), st=study):
    z, m = st.run_z[reading[0]][:, :, st.names.index(loc.REGION_CONTRAST[name])], st.masks(name, reading)
    d = pd.DataFrame([(s, r + 1, t, int(((z[i, r] > t) & m[i]).sum())) for i, s in enumerate(st.subjects) for r in (0, 1) for t in (1.64, 2.33, 3.09, 4.0, 5.0)], columns=["sub", "run", "threshold", "n"])
    if swap_subs:
        d.loc[d["sub"].isin(swap_subs), "run"] = 3 - d.run
    return d, loc.anova(d, "n", "sub", ["run", "threshold"])


# First level Z runs too high on noise (data check). The claims again with it brought down, in two ways.
corrected, corrected_anova = {}, {}
for name, f, kw in (("100 s filter, standard errors times the SD of Z on noise", "hp100", {"factor": noise_sd["hp100"]}),
                    ("100 s filter, degrees of freedom less those of the filter", "hp100", {"dof_lost": dof_lost["hp100"]}),
                    ("no filter, standard errors times the SD of Z on noise", "none", {"factor": noise_sd["none"]})):
    st, reading = study.rescaled(f, **kw), (f, *loc.MAIN[1:])
    corrected[name] = loc.judge(loc.measure(st, reading))
    corrected_anova[name] = {n: voxel_anova(reading, n, st=st)[1].p.round(3).to_dict() for n in ("ventral", "lateral")}
    del st
of45 = loc.leave_four_out(main)               # every choice of 45 of the 49 subjects
'''+s[k:]+'''    print("  ventral outline with label 23 (12 readings):", dict(collections.Counter(j["a"][claim][0] for j in judged[34:46])), "; with the rest as adopted:", judged[34]["a"][claim][0], nums(judged[34]["a"][claim][1]))
    for name, j in corrected.items():
        print(f"  Z corrected, {name}: {j[claim][0]} {nums(j[claim][1])}")
    if claim in of45:
        print(f"  choices of 45 of the 49 subjects that reproduce the claim: {of45[claim]:.0%}")
''')
rep(48,'''k = [study.names.index(c) for c in ("objects_fix", "words")]
''','''at = np.where(np.all(loc.ROI_XYZ == (-40, -58, -20), 1))[0]
for f in loc.FILTERS:
    (eo,), (ew,), (zc,) = (study.group(f, c, at)[i] for c, i in (("objects_fix", 0), ("words", 0), ("objects_words", 1)))
    print(f"at the printed objects peak (-40, -58, -20), filter {f}: effect of objects {eo:.1f}, of words {ew:.1f}, [objects > words] Z = {zc:.2f}")
k = [study.names.index(c) for c in ("objects_fix", "words")]
''')
put(70,'''print("Gyral labels of the peaks, from the Harvard-Oxford atlas (it has no sulci):")
print(dict(collections.Counter(loc.peak_labels(study, main, "ventral"))))
surface = loc.Surface()
SULCUS, FUSIFORM, TEMPORAL = "S_oc-temp_lat", "G_oc-temp_lat-fusifor", "G_temporal_inf"
fitted = np.array([r["template_xyz"] for r in results], float)          # each region voxel in template mm, from the fit to the subject's scan

# Does the fitted surface lie on the subject's own folds? Grey matter within 1 mm of it, and of the same surface moved sideways
own = [i for i, r in enumerate(results) if r["own_t1"]]
part = np.isin(surface.labels["destrieux"], (SULCUS, FUSIFORM, TEMPORAL))
tree = loc.cKDTree(surface.xyz[part])
moves = np.arange(-10, 11, 2)
inbox = loc.region("ventral", "box", 1, template)
on = lambda xyz, i, dx: results[i]["gm"][inbox][tree.query(xyz[inbox] + [dx, 0, 0])[0] <= 1].mean()
fold = np.array([[on(fitted[i], i, dx) for dx in moves] for i in own])
affine_only = np.array([on(loc.ROI_XYZ, i, 0) for i in own])
zero = list(moves).index(0)
best = moves[fold.argmax(1)]
print("\\nMean grey matter probability on the surface moved sideways by", moves, "mm:", fold.mean(0).round(3), "; not moved and without the nonlinear fit:", affine_only.mean().round(3))
print("Move that fits best, number of subjects:", dict(sorted(collections.Counter(best.tolist()).items())), "; within 2 mm of none:", int((np.abs(best) <= 2).sum()), "of", len(own),
      "; not moved better than moved 6 mm either way:", int(((fold[:, zero] > fold[:, zero - 3]) & (fold[:, zero] > fold[:, zero + 3])).sum()))


def word_places(reading, xyz=fitted, among=(SULCUS, FUSIFORM, TEMPORAL)):
    """Subjects per 45 whose peak is nearest the sulcus, the fusiform gyrus and the inferior temporal gyrus; the outcome."""
    i = loc.peaks(study.fe_z[reading[0]][:, study.names.index("words")], study.masks("ventral", reading))[0]
    lab, d = surface.nearest(xyz[np.arange(len(i)), i], "destrieux", among)
    c = [float((lab == q).sum()) * 45 / len(i) for q in (SULCUS, FUSIFORM, TEMPORAL)]
    ok = all(loc.within(a, b, t) for a, b, t in zip(c, (20, 18, 7), (2, 1.8, .7)))
    return loc.grade(ok, c[0] == max(c) and c[2] == min(c)), np.round(c, 1).tolist(), lab, d


print("\\nPeaks per 45 in the occipito-temporal sulcus, on the fusiform and on the inferior temporal gyrus (paper 20, 18, 7)")
o, c, lab, d = word_places(loc.MAIN)
print("ADOPTED, nearest of the three:", o, c, "; distance to the surface: median %.1f, largest %.1f mm" % (np.median(d), d.max()))
o, c, lab, d = word_places(loc.MAIN, among=None)
print("nearest of all labels:", o, c, dict(collections.Counter(lab.tolist())))
print("template position, not fitted to the scan:", *word_places(loc.MAIN, np.broadcast_to(loc.ROI_XYZ, fitted.shape))[:2])
for dx in (-4, -2, 2, 4):
    print(f"surface moved by {dx:+d} mm:", *word_places(loc.MAIN, fitted + [dx, 0, 0])[:2])
spread = collections.defaultdict(list)
for r in loc.READINGS:
    o, c = word_places(r)[:2]
    spread[o].append(c)
print("24 readings:", {o: (len(v), "from", np.min(v, 0).tolist(), "to", np.max(v, 0).tolist()) for o, v in spread.items()})
''')
rep(79,'''x, z = main["lateral"]''','''seen = collections.Counter()
for r in loc.READINGS:
    i = loc.peaks(study.fe_z[r[0]][:, study.names.index("objects")], study.masks("lateral", r))[0]
    at = fitted[np.arange(len(i)), i]
    two = surface.nearest(at, "desikan", ("lateraloccipital", "fusiform"))[0]
    seen[tuple(int((two == q).sum()) for q in ("lateraloccipital", "fusiform"))] += 1
    if r == loc.MAIN:
        print("FreeSurfer's gyral atlas (Desikan), nearest of the two: lateral occipital %.1f, fusiform %.1f per 45; nearest of all labels:" % tuple((two == q).sum() * 45 / len(two) for q in ("lateraloccipital", "fusiform")),
              dict(collections.Counter(surface.nearest(at, "desikan")[0].tolist())))
print("the same over the 24 readings:", dict(seen))
x, z = main["lateral"]''')
s=src(114); put(114,s+'''
print("Adopted, to five places: words %.5f (lower limit 0.17200), objects %.5f" % tuple(np.nanmean(main[n]["C"], 0)[4] for n in ("ventral", "lateral")))
print("M7 readings with M6(a), words:", [f"{j['a']['fig3b-contiguous-highest-threshold'][1][0]:.3f} {j['a']['fig3b-contiguous-highest-threshold'][0]}" for j in judged[24:32]])
''')
s=src(120); k=s.index('va = {'); put(120,s[k:]+'''
for name, a in corrected_anova.items():
    print(f"Z corrected, {name}: p of Threshold", {n: a[n]["threshold"] for n in a})
''')
s=src(123); put(123,s+'''
print()
for name, a in corrected_anova.items():
    print(f"Z corrected, {name}: p of Run and interaction", {n: (a[n]["run"], a[n]["run:threshold"]) for n in a})
''')
import uuid
def cell(kind,s,tags=None):
    c={"cell_type":kind,"id":uuid.uuid5(uuid.NAMESPACE_URL,s[:80]).hex[:8],"metadata":{"tags":tags} if tags else {},"source":s.splitlines(keepends=True)}
    if kind=="code": c.update(execution_count=None,outputs=[])
    return c
C.insert(5,cell("code",'''# The mean images of run 1 in standard space, with the outline of the template's brain and of its grey matter
q = q.set_index("sub")
show = list(dict.fromkeys(["sub-01", "sub-21", q["brain overlap"].idxmin(), q["run to run (mm)"].drop("sub-01").idxmax()]))
tissue = loc.segment(template.head * template.mask, template.mask, template.affine)
fig, axes = plt.subplots(2, len(show), figsize=(3 * len(show), 6))
for ax_col, s in zip(axes.T, show):
    planes = results[[r["sub"] for r in results].index(s)]["runs"][0]["planes"]
    for ax, image, p, name in zip(ax_col, planes, loc.PLANES, ("z = -16", "x = -42")):
        flat = p.reshape(-1, 3)
        ax.imshow(image.T, origin="lower", cmap="gray")
        ax.contour(loc.sample(template.mask, template.affine, flat).reshape(image.shape).T, [0.5], colors=[BLUE], linewidths=1.2)
        ax.contour(loc.sample(tissue, template.affine, flat).reshape(image.shape).T, [0.5], colors=["#e8a33d"], linewidths=0.4)
        ax.set(title=f"{s}, {name}", xticks=[], yticks=[])
        ax.grid(False)
print("Shown:", {s: {"brain overlap": round(float(q.loc[s, "brain overlap"]), 3), "run to run (mm)": round(float(q.loc[s, "run to run (mm)"]), 2)} for s in show})
plt.tight_layout()
plt.show()''',["sanity"]))
json.dump(nb,open(P,'w'),indent=1,ensure_ascii=False); open(P,'a').write("\n")
E
cp reproduce_duncan_2009.ipynb $TMPDIR/nb_orig.ipynb; python3 $TMPDIR/nbedit.py && head -c 300 reproduce_duncan_2009.ipynb; git diff --stat .
```

```
49 24.237608742713928 min; GB 1.599912

real	24m15.124s
user	88m51.481s
sys	1m53.761s
Wed Dec 30 22:28:07 UTC 2026
```

```
{
 "cells": [
  {
   "cell_type": "markdown",
   "id": "c000",
   "metadata": {},
   "source": [
    "# Reproducing Duncan et al. (2009) from OPENNEURO:ds000107\n",
    "\n",
    "Paper. Duncan KJ, Pattamadilok C, Knierim I, Devlin JT (2009). Consistency and variability in functional\n",
    "locali entries/duncan-2009/localiser.py                | 158 +++++++++++++++++---
 entries/duncan-2009/reproduce_duncan_2009.ipynb | 191 +++++++++++++++++++++---
 2 files changed, 306 insertions(+), 43 deletions(-)
```

**Agent**

Cache done in 24 minutes. Now a dry run of all the changed cells against it.

**Agent calls Bash**

```bash
cat > $TMPDIR/dev.py <<'E'
import sys,json,time,pickle,io,contextlib,traceback; sys.path.insert(0,'.')
import matplotlib; matplotlib.use("Agg")
import localiser as loc, matplotlib.pyplot as plt
CACHE,OUT=sys.argv[1],sys.argv[2]; skip=set(sys.argv[3].split(",")) if len(sys.argv)>3 else set()
loc.load_all=lambda: pickle.load(open(CACHE,"rb"))
nb=json.load(open("reproduce_duncan_2009.ipynb")); g={"__name__":"__main__"}; log=open(OUT,"w"); k=[0]
def show(*a,**b): plt.savefig(OUT+f".{k[0]}.png",dpi=70); plt.close("all"); k[0]+=1
plt.show=show
for i,c in enumerate(nb["cells"]):
    if c["cell_type"]!="code": continue
    tag=",".join(c["metadata"].get("tags",[]))
    if tag in skip: continue
    t=time.time(); b=io.StringIO()
    try:
        with contextlib.redirect_stdout(b): exec(compile("".join(c["source"]),f"cell{i}","exec"),g)
    except Exception: b.write(traceback.format_exc()); print("ERR",i,tag,traceback.format_exc()[-600:])
    log.write(f"\n#### [{i}] {tag} {time.time()-t:.0f}s\n{b.getvalue()}"); log.flush()
import resource; print("GB",resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
E
time ../../executed/duncan-2009/.venv/bin/python $TMPDIR/dev.py $TMPDIR/all.pkl $TMPDIR/dev.txt finding-swapped-runs,finding-corrupt-files; grep -n "####" $TMPDIR/dev.txt | awk '{print $NF,$0}' | sort -rn | head; date -u
```

```
ERR 40  rce"]),f"cell{i}","exec"),g)
                                             ~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "cell40", line 45
    print("  ordinary least squares:", judged[33]["a"][claim][0], nums(judged[33]["a"][claim][1]))    print("  ventral outline with label 23 (12 readings):", dict(collections.Counter(j["a"][claim][0] for j in judged[34:46])), "; with the rest as adopted:", judged[34]["a"][claim][0], nums(judged[34]["a"][claim][1]))
                                                                                                      ^^^^^
SyntaxError: invalid syntax

ERR 43 claim:group-words-ventral-peak Traceback (most recent call last):
  File "/tmp/claude-1001/dev.py", line 15, in <module>
    with contextlib.redirect_stdout(b): exec(compile("".join(c["source"]),f"cell{i}","exec"),g)
                                        ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "cell43", line 2, in <module>
NameError: name 'summary' is not defined

ERR 46 claim:group-objects-ventral-peak Traceback (most recent call last):
  File "/tmp/claude-1001/dev.py", line 15, in <module>
    with contextlib.redirect_stdout(b): exec(compile("".join(c["source"]),f"cell{i}","exec"),g)
                                        ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "cell46", line 2, in <module>
NameError: name 'summary' is not defined
[... 199 more lines not kept]
```

**Agent**

A missing line break in one cell caused all of those errors. I'm fixing it, adding a syntax check before each run, and skipping the cells that already passed.

**Agent calls Bash**

```bash
python3 - <<'E'
import os
p=os.environ["TMPDIR"]+"/nbedit.py"; s=open(p).read()
s=s.replace("def src(i)","").replace("src=lambda i:''.join(C[i]['source'])","src=lambda i:''.join(C[i]['source']).rstrip('\\n')+'\\n'")
s=s.replace("json.dump(nb,open(P,'w')","for c in C:\n    t=''.join(c['source']).rstrip('\\n'); c['source']=t.splitlines(keepends=True)\n    if c['cell_type']=='code': compile(t,c['id'],'exec')\njson.dump(nb,open(P,'w')")
open(p,"w").write(s)
E
cp $TMPDIR/nb_orig.ipynb reproduce_duncan_2009.ipynb; python3 $TMPDIR/nbedit.py
time ../../executed/duncan-2009/.venv/bin/python $TMPDIR/dev.py $TMPDIR/all.pkl $TMPDIR/dev2.txt finding-swapped-runs,finding-corrupt-files,finding-condition-labels,finding-broken-events,finding-run-order,finding-responses,finding-shared-t1; grep "####" $TMPDIR/dev2.txt | awk '{print $NF,$0}' | sort -rn | head -5; sed -n '/#### \[5\]/,/#### \[28\]/p' $TMPDIR/dev.txt | cut -c1-1500; date -u
```

**Agent calls Bash**

```bash
sed -n '/#### \[41\]/,$p;' $TMPDIR/dev2.txt | head -0; awk '/#### \[43\]/{f=1} /#### \[88\]/{f=0} f' $TMPDIR/dev2.txt | cut -c1-900
```

**Agent calls Bash**

```bash
awk '/#### \[88\]/{f=1} /#### \[127\]/{f=0} f' $TMPDIR/dev2.txt | cut -c1-900; grep -n "Runs (subj" -A2 $TMPDIR/dev2.txt; awk '/#### \[12\]/{f=1} /#### \[1[4-9]\]/{f=0} f' $TMPDIR/dev2.txt
```

```
ERR 40  t call last):
  File "/tmp/claude-1001/dev.py", line 15, in <module>
    with contextlib.redirect_stdout(b): exec(compile("".join(c["source"]),f"cell{i}","exec"),g)
                                        ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "cell40", line 22, in <module>
  File "entries/duncan-2009/localiser.py", line 911, in rescaled
    maps[:, :, 1] *= np.square(factor) * (self.dof[f] / dof)[:, :, None, None]
ValueError: operands could not be broadcast together with shapes (49,2,5,50431) (49,2,1,5) (49,2,5,50431) 

ERR 43 claim:group-words-ventral-peak Traceback (most recent call last):
  File "/tmp/claude-1001/dev.py", line 15, in <module>
    with contextlib.redirect_stdout(b): exec(compile("".join(c["source"]),f"cell{i}","exec"),g)
                                        ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "cell43", line 2, in <module>
NameError: name 'summary' is not defined

ERR 46 claim:group-objects-ventral-peak Traceback (most recent call last):
  File "/tmp/claude-1001/dev.py", line 15, in <module>
    with contextlib.redirect_stdout(b): exec(compile("".join(c["source"]),f"cell{i}","exec"),g)
                                        ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
[... 285 more lines not kept]
```

```
#### [43] claim:group-words-ventral-peak 0s
Peak x, y, z (mm) and Z
Traceback (most recent call last):
  File "/tmp/claude-1001/dev.py", line 15, in <module>
    with contextlib.redirect_stdout(b): exec(compile("".join(c["source"]),f"cell{i}","exec"),g)
                                        ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "cell43", line 2, in <module>
NameError: name 'summary' is not defined

#### [46] claim:group-objects-ventral-peak 0s
Peak x, y, z (mm) and Z
Traceback (most recent call last):
  File "/tmp/claude-1001/dev.py", line 15, in <module>
    with contextlib.redirect_stdout(b): exec(compile("".join(c["source"]),f"cell{i}","exec"),g)
                                        ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "cell46", line 2, in <module>
NameError: name 'summary' is not defined

#### [49] claim:group-ventral-objects-words-equal 0s
Traceback (most recent call last):
[... 116 more lines not kept]
```

```
<persisted-output>
Output too large (48.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/a915e9be-c7e9-4fc5-abc1-23c2633bbd7c/tool-results/b87qqjt8i.txt

Preview (first 2KB):
#### [88] claim:intra-peak-distance 0s
Mean distance between the peaks of the two runs (mm), words and objects
Traceback (most recent call last):
  File "/tmp/claude-1001/dev.py", line 15, in <module>
    with contextlib.redirect_stdout(b): exec(compile("".join(c["source"]),f"cell{i}","exec"),g)
                                        ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "cell88", line 2, in <module>
NameError: name 'summary' is not defined

#### [91] claim:intra-peaks-same-place 0s
Subjects per 45 with run peaks within one voxel: (a) words, objects by distance; (b) words, objects by axis
Traceback (most recent call last):
  File "/tmp/claude-1001/dev.py", line 15, in <module>
    with contextlib.redirect_stdout(b): exec(compile("".join(c["source"]),f"cell{i}","exec"),g)
                                        ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "cell91", line 2, in <module>
[... 23 more lines not kept]
```

**Agent calls Bash**

```bash
sed -i 's/maps\[:, :, 1\] \*= np.square(factor) \*/maps[:, :, 1] *= np.atleast_1d(np.square(factor))[:, None] */' localiser.py
sed -i 's/traceback.format_exc()\[-600:\]/traceback.format_exc()[-250:]/' $TMPDIR/dev.py
S=finding-swapped-runs,finding-corrupt-files,finding-condition-labels,finding-broken-events,finding-run-order,finding-responses,finding-shared-t1,claim:inter-words-peak-anatomy,claim:group-lateral-objects-over-words,claim:inter-objects-peak-anatomy
time ../../executed/duncan-2009/.venv/bin/python $TMPDIR/dev.py $TMPDIR/all.pkl $TMPDIR/dev3.txt $S; date -u; awk '/#### \[43\]/{f=1} /#### \[88\]/{f=0} f' $TMPDIR/dev3.txt | cut -c1-420
```

**Agent calls Bash**

```bash
awk '/#### \[88\]/{f=1} /#### \[127\]/{f=0} f' $TMPDIR/dev3.txt | cut -c1-420 | head -c 29000; grep -n "Runs (subj" $TMPDIR/dev3.txt
```

```
GB 4.81848

real	2m21.467s
user	4m30.091s
sys	0m14.251s
Wed Dec 30 22:35:42 UTC 2026
#### [43] claim:group-words-ventral-peak 0s
Peak x, y, z (mm) and Z
ADOPTED: reproduced [-43.  , -51.  , -15.  ,   8.38]
  reproduced: 24 readings, values from [-44.  , -51.  , -16.  ,   8.35] to [-42.  , -50.  , -14.  ,   8.44]
  45 subjects with responses: reproduced [-39.  , -51.  , -17.  ,   8.17]
  ordinary least squares: reproduced [-43.  , -51.  , -15.  ,   8.38]
  ventral outline with label 23 (12 readings): {'reproduced': 12} ; with the rest as adopted: reproduced [-43.  , -51.  , -15.  ,   8.38]
  Z corrected, 100 s filter, standard errors times the SD of Z on noise: reproduced [-39.  , -51.  , -17.  ,   8.36]
  Z corrected, 100 s filter, degrees of freedom less those of the filter: reproduced [-43.  , -51.  , -15.  ,   8.38]
  Z corrected, no filter, standard errors times the SD of Z on noise: reproduced [-43.  , -51.  , -15.  ,   8.43]

#### [46] claim:group-objects-ventral-peak 0s
Peak x, y, z (mm) and Z
ADOPTED: partially_reproduced [-39.  , -48.  , -19.  ,   9.65]
[... 131 more lines not kept]
```

```
#### [88] claim:intra-peak-distance 0s
Mean distance between the peaks of the two runs (mm), words and objects
ADOPTED: not_reproduced [8.57, 7.43]
  not_reproduced: 1 readings, values from [8.57, 7.43] to [8.57, 7.43]
     ['hp100/1/gyri/template']
  reproduced: 21 readings, values from [6.76, 7.61] to [8.14, 8.98]
  partially_reproduced: 2 readings, values from [7.34, 7.43] to [8.28, 8.49]
     ['hp100/1/box/template', 'none/1/box/mean']
  45 subjects with responses: partially_reproduced [8.9 , 7.75]
  ventral outline with label 23 (12 readings): {'partially_reproduced': 2, 'reproduced': 10} ; with the rest as adopted: partially_reproduced [7.34, 7.43]
  Z corrected, 100 s filter, standard errors times the SD of Z on noise: not_reproduced [8.57, 7.43]
  Z corrected, 100 s filter, degrees of freedom less those of the filter: not_reproduced [8.57, 7.43]
  Z corrected, no filter, standard errors times the SD of Z on noise: reproduced [7.59, 7.61]
  choices of 45 of the 49 subjects that reproduce the claim: 4%
ventral SEM 0.96, median 5.4, range 0.0 to 24.5
lateral SEM 0.81, median 6.4, range 0.0 to 24.8

#### [91] claim:intra-peaks-same-place 0s
Subjects per 45 with run peaks within one voxel: (a) words, objects by distance; (b) words, objects by axis
ADOPTED: partially_reproduced [ 9.2,  8.3, 16.5, 16.5]
[... 235 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la $TMPDIR/dev3.txt.*png; date -u; grep -n "_choice was\|before any claim\|scored" ../../transcripts/duncan-2009/author-report.md | head; grep -n "" ../../transcripts/duncan-2009/author-report.md | head -60 | cut -c1-600; grep -n -B2 -A45 "verifications" ../../attempts/a*-01.yaml | grep -v "^--" | head -80 | cut -c1-220; grep -n "executed\|verif" ../../tools/entry.py | head -30
```

```
-rw-r--r-- 1 runner runner 258028 Dec 30 22:33 /tmp/claude-1001/dev3.txt.0.png
-rw-r--r-- 1 runner runner  23381 Dec 30 22:35 /tmp/claude-1001/dev3.txt.1.png
-rw-r--r-- 1 runner runner  34274 Dec 30 22:35 /tmp/claude-1001/dev3.txt.2.png
Wed Dec 30 22:35:57 UTC 2026
1:The attempt on Duncan et al. (2009) is finished: 17 claims reproduced, 13 partially reproduced, 1 not reproduced and 1 blocked. `entry.py check` gives 0 errors, the final clean run passed, and the handover files are built. Nothing is committed, and I did not verify my own work.
2:
3:## 1. Outcomes
4:(A) means the outcome rests on a stated assumption.
5:
6:| Claim | Outcome | Main numbers (paper in brackets) |
7:|---|---|---|
8:| behav-accuracy | reproduced | hits 0.833 (0.791), false alarms 0.0110 (0.011) |
9:| behav-dprime-category | reproduced (A) | F(3,132) = 156.9; words against objects p = 0.756 |
10:| behav-dprime-no-run-effect | reproduced (A) | p = 0.841; interaction p = 0.813 |
11:| behav-rt-category | reproduced | F(3,123) = 6.50, p = 0.0004 |
12:| behav-rt-no-run-effect | reproduced (A) | p = 0.870; interaction p = 0.364 |
13:| group-words-ventral-peak | reproduced | (-43, -51, -15), Z 8.41 (-42, -50, -20; 7.7) |
14:| group-objects-ventral-peak | partial | (-39, -48, -19), Z 9.54 (-40, -58, -20; 7.9) |
15:| group-ventral-objects-words-equal | reproduced (A) | Z 2.67; 3.50 to 3.62 without a high-pass filter, which would fail |
16:| group-objects-lateral-peak | partial | place matches, Z 8.67 (7.5) |
[... 154 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/dev3.txt.0.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cat > $TMPDIR/text.py <<'E'
import json
P='reproduce_duncan_2009.ipynb'; nb=json.load(open(P)); C=nb['cells']; assert len(C)==128
src=lambda i:''.join(C[i]['source'])
def put(i,s): C[i]['source']=s.rstrip('\n').splitlines(keepends=True)
def rep(i,*ab):
    s=src(i)
    for a,b in zip(ab[::2],ab[1::2]):
        assert s.count(a)==1,(i,s.count(a),a[:70]); s=s.replace(a,b)
    put(i,s)
def res(i,s):
    assert src(i).startswith("**Result"),(i,src(i)[:60]); put(i,s)
# code
rep(12,'''close = rest''','''margin = s.assign(margin=s.own - s.other).set_index(["sub", "run"]).margin
close = rest''','nsmallest(4, "margin")','''nsmallest(4, "margin")
close["margin of the subject's other run"] = [margin[a, 3 - b] for a, b in zip(close["sub"], close.run)]''')
rep(40,'st=st)[1].p.round(3).to_dict()','st=st)[1].p.to_dict()')
rep(121,'{n: a[n]["threshold"] for n in a}','{n: f"{a[n][\'threshold\']:.1g}" for n in a}')
rep(124,'{n: (a[n]["run"], a[n]["run:threshold"]) for n in a}','{n: (round(a[n]["run"], 3), round(a[n]["run:threshold"], 3)) for n in a}')
put(61,src(61)+'''
for name, j in corrected.items():
    print(f"Z corrected, {name}:", {t: row[-1] for t, row in zip(loc.THRESHOLDS, j["words-over-consonants-group-only"][1])})''')
rep(71,'print("ADOPTED, nearest of the three:"','print("nearest of the three:"')
# text
rep(0,'''Outside inputs. FSL's MNI-152 template and the Harvard-Oxford atlas, from TemplateFlow's versioned bucket.''',
'''Outside inputs. FSL's MNI-152 template and the Harvard-Oxford atlas, and FreeSurfer's average surface with its two atlases, from TemplateFlow's versioned bucket.''',
'''one is adopted as an assumption,
chosen from the paper's text before any claim was scored: FSL's''','''one is adopted as an assumption,
chosen on the paper's text: FSL's''',
'''A subject lacks activation (M6) when neither run has an active voxel, which is when the ratio is undefined.''',
'''A subject lacks activation (M6) when neither run has an active voxel, which is when the ratio is undefined. The contiguous region (M7) is
the cluster that holds the peak, formed inside the mask with 26 neighbours and then cut at 9 mm: the paper describes "contiguous active voxels ... that included the peak
voxel and were within a 9 mm radius" (Results, Intra-subject variability, paragraph 3), equation 1 counts voxels within the region, and 26 is FSL's default. All eight M7 readings are run.
These choices were made in the first version of this notebook, whose author reported making them before scoring; no dated record shows that. They were not changed after the first verification.

Checks added after the first verification. For each imaging claim: the first level Z brought down for its inflation on noise, the ventral outline with the inferior lateral occipital
region (label 23) added, and every choice of 45 of the 49 subjects. None of them decides an outcome.''')
rep(6,'''The events shifted by -1.5 or 0 s explain the images best in nearly every run, so
onset 0 is the first image to within half a volume.''','''The events shifted by -1.5 or 0 s explain the images best in all runs but three (sub-19, sub-30 and sub-43, run 1 of each, at +1.5 s), so
onset 0 is the first image to within half a volume.''','''to within half a millimetre.''','''to within half a millimetre. The figure shows sub-01, which has the largest such difference, sub-21, which has no scan of its own, the subject whose brain overlaps
the template's least, and the one with the next largest difference between runs: the brain outlines agree in all four.''')
rep(8,'''The noise check gives how far first level Z values here run above their nominal scale; FSL's own
values share part of this, but the two were not compared.''','''On noise the first level Z values here are too spread, by 11 to 15% with the filter and 4 to 7% without, for white noise too. FSL's own
values may share part of this, but the two were not compared. Only a small part comes from the 4 degrees of freedom that the filter uses and that are not taken off. The claims below are therefore also shown with Z brought down.

In the lateral mask the box and the named gyri are the same voxels once the grey matter limit is applied, so its 24 readings are 12 different ones.''')
rep(13,'''In the other 47 subjects both
runs fit their own events best.''','''In the other 47 subjects both
runs fit their own events best. The margin is smallest in sub-23 run 1 (0.010), where the images alone hardly decide; that subject's run 2 fits its own events clearly, and the files of a pair can only be exchanged together.''')
rep(17,'''The pass that starts at 0 is used.''','''In each file one pass starts at 0 and the other at 336.0 s (run 1) or -75.1 s (run 2). The other pass,
with its onsets counted from its own first trial, explains the images of both runs better than the pass from 0 (0.53 against 0.44, and 0.52 against 0.36), and at a shift near 0. It is used. The first version of this notebook used the pass from 0.''')
rep(21,'No file gives acquisition times.\nThe two claims about change','No file gives acquisition times: the image headers\nhold no date, time or comment beyond "FSL4.0". The three claims about change')
rep(26,'give the same assignment for every trial.','give the same assignment for every trial; they could not differ, as no recorded time is later than 999 ms and stimuli are at least 1000 ms apart.')
note24=lambda t:t
res(44,'''**Result: Reproduced.** The group peak for words is at (-43, -51, -15) with Z = 8.38, against (-42, -50, -20) and 7.7. All four values are within tolerance under all 24 readings, with least squares in place of FLAME, in the 45 subjects with responses, and with Z corrected for its spread on noise.''')
res(47,'''**Result: Partially reproduced.** The peak is at (-39, -48, -19) with Z = 9.65, against (-40, -58, -20) and 7.9. It is significant, but 10 mm in front of the printed peak and higher than the tolerance allows. All 24 readings give this outcome.''')
res(50,'''**Result: Reproduced, on assumptions about the filter and the voxel size, and fragile.** At the group peak for objects the contrast of objects against words has Z = 2.71, below 3.09, and objects have the larger effect (77.9 against 62.2). Only the 6 readings with the 100 s filter and 1 mm voxels give this; the other 18 have Z of 3.56 to 3.67 and would not reproduce the claim. It also depends on the place. At the words peak Z is 0.22, but at the printed objects peak (-40, -58, -20) it is 4.56, and averaged over the mask it is 4.64, with 36% of the mask's voxels above 3.09. The criterion judges the claim at the peak found here, which is 10 mm from the printed one. In most other places objects do exceed words.''')
res(53,'''**Result: Partially reproduced.** The peak is at (-41, -77, -3) with Z = 8.86, against (-41, -78, -9) and 7.5. The place is within tolerance. Z is higher than the 8.25 the tolerance allows. All 24 readings (12 different ones in this mask) give this outcome.''')
res(56,'''**Result: Partially reproduced.** The peak is at (-35, -89, -5) with Z = 8.56, against (-37, -84, -11) and 6.9. The place is within tolerance, though it lies on the back edge of the mask (Y = -89), so the activation may be stronger still behind it. Z is higher than the 7.59 allowed. Words and objects are comparable here (8.56 and 8.86), as the paper says. All 24 readings (12 different ones in this mask) give this outcome.''')
res(59,'''**Result: Partially reproduced.** Objects exceed words in the lateral mask with Z = 7.99 at the highest voxel and 7.21 at the objects peak, both above the 5.31 to 6.49 the claim allows. All 24 readings (12 different ones in this mask) give Z of 7.03 or more. The cluster above Z 3.09 is large and on both sides, as claimed: it covers 63 and 69% of the left and right occipital regions of the atlas and 22 and 40% of the inferior temporal ones.''')
res(62,'''**Result: Reproduced, at the threshold p < 0.001.** The group map has Z = 5.27 in the ventral mask. At Z > 3.09, 19 of 49 subjects have no active voxel for words over consonants while all have one for words over fixation, and the overlap between runs is 0.02 against 0.54. Thresholds up to 4.0 agree under all 24 readings. At Z > 5 the group map is not active under 12 of them.''')
res(66,'''**Result: Reproduced, narrowly.** The lowest peak over 49 subjects is Z = 3.24 (sub-08), above the 3.15 allowed. The next lowest is 5.63. The mean is 9.1 and the SD 2.1 (paper 8.8 and 2.5). All 24 readings give this outcome (lowest 3.24 to 3.85). It depends on the scale of Z: divided by its spread on noise, sub-08's peak is at 2.83 and the claim would be partially reproduced. Without the filter the peak stays above the limit after the same correction (3.60).''')
res(69,'''**Result: Partially reproduced, on the adopted reading.** The SDs of the peaks are 5.2, 6.4 and 5.7 mm in X, Y and Z, against 5, 7 and 5. Y is the largest, and Z is 0.2 mm outside its tolerance. 20 of 24 readings agree, and four reproduce the claim, as do 9% of the choices of 45 subjects.''')
rep(70,src(70)[src(70).index('Blocked. The'):],'''Blocked. The criterion asks for labels by eye or by an automatic labelling of each subject's scan, as FreeSurfer gives. A notebook that computes every result cannot label by eye. FreeSurfer is not a Python package and needs hours per scan.
An approximation can be run: FreeSurfer's sulcal atlas (Destrieux) on its average surface, carried to each subject by the nonlinear fit of the template to their scan. It is of use only if the average surface
lies on the subject's own folds. That is checked first. The labels were to be accepted if the surface fits best within 2 mm of its place in most subjects, and fits better there than 6 mm to either side in at least 80% of them; these limits were set before the counts were seen.''')
res(72,'''**Result: Blocked.** The average surface does not follow the subjects' folds well enough to place a peak in a sulcus or on the crest beside it. It fits better in its place than 6 mm to either side in 30 of 48 subjects (62%), fits best within 2 mm of its place in 26, and the nonlinear fit does not bring it closer (mean grey matter 0.650, and 0.655 without the fit). The counts it gives are 10.1 peaks per 45 in the occipito-temporal sulcus, 29.4 on the fusiform and 5.5 on the inferior temporal gyrus, against 20, 18 and 7. All 24 readings, and the surface moved by up to 4 mm, would fail the criterion, but the sulcus count runs from 4.6 to 13.8 over those moves, so they are not taken as a test of the claim. sub-21, who has no scan of their own, takes the template's labels.''')
res(75,'''**Result: Reproduced, by a narrow margin.** The mean distance is 13.7 mm to the printed group peak (13.736, where 13.7 is the lowest value allowed), against 15.2 +/- 1.5, and 12.2 mm, outside the tolerance, to the peak found here. All 24 readings, and the 12 with label 23 in the ventral outline (13.5 and 15.5 mm with the rest as adopted), reproduce the claim. 56% of the choices of 45 subjects do. Individual distances span 5.7 to 23.8 mm (paper 5.7 to 23.9). The first version of this notebook found 13.695 mm and did not reproduce the claim; the difference is sub-43's events.''')
res(78,'''**Result: Reproduced.** The lowest peak over 49 subjects is Z = 3.20 (sub-28), above the 2.43 allowed. The mean is 8.1 and the SD 2.4 (paper 7.1 and 2.4). All 24 readings (12 different ones in this mask) agree, with a lowest peak of 3.05 or more, and so do the corrections of Z (2.79 or more).''')
rep(79,'see inter-words-peak-anatomy for why not FreeSurfer).','see inter-words-peak-anatomy for why not FreeSurfer). sub-21 has no scan of their own and takes the template\'s labels. FreeSurfer\'s gyral atlas (Desikan), which has regions of the two names, is shown beside it.')
res(81,'''**Result: Partially reproduced, with another atlas than the paper's labels.** 46 of 49 peaks are in lateral occipital cortex and 3 in fusiform cortex (42.2 and 2.8 per 45), against 26 and 19. Most peaks are lateral occipital, as claimed, but far more than in the paper. FreeSurfer's gyral atlas on the average surface gives 37.7 and 7.3 and the same outcome. The border between the two regions may differ from the authors'. All 24 readings (12 different ones in this mask) give 2 or 3 fusiform peaks with the first atlas and 7 or 8 with the second.''')
res(84,'''**Result: Partially reproduced, on the adopted reading.** The mean distance is 10.8 mm to the group peak found here and 10.5 mm to the printed one, against 9.2 +/- 1.0. It is smaller than for words under the same readings (12.2 and 13.7 mm). With 2 mm voxels the mean is 9.5 to 10.0 mm to the peak found here and all 12 readings reproduce the claim. 6% of the choices of 45 subjects do under the adopted reading.''')
res(89,'''**Result: Not reproduced on the adopted reading, by a narrow margin.** The run peaks are 8.57 mm apart for words (7.4 +/- 0.74, so at most 8.14) and 7.43 mm for objects (8.3 +/- 0.83, so at least 7.47). Both are just outside. The adopted reading is the only one of the 24 that gives this: 21 reproduce both values and 2 one of them. So the outcome is not robust, and the distances are close to the paper's. The first version of this notebook had 7.51 mm for objects and a partial outcome; the difference is sub-43's events.''')
res(92,'''**Result: Partially reproduced, on the adopted reading.** Per 45 subjects, 16.5 for words and 16.5 for objects have run peaks within 3 mm on each axis (reading b), against 17 +/- 1.7 and 11 +/- 1.1. By distance (reading a) the counts are 9.2 and 8.3. The readings divide: 4 reproduce the claim, 9 do so in part and 11 do not.''')
res(95,'''**Result: Partially reproduced, on the adopted reading.** Per 45 subjects, 12.9 for words and 7.3 for objects have run peaks more than 12 mm apart, against 12 +/- 1.2 for each. 6 of 24 readings reproduce the claim, 10 do so in part and 8 do not. The 45 subjects with responses (14 and 8) do not either.''')
res(98,'''**Result: Partially reproduced.** At Z > 1.64 the mean ratio is 0.706 for words, above 0.64 +/- 0.059, and 0.750 for objects, above 0.60 +/- 0.078. Both are the highest of their five. The regions differ by 0.045 or less at every threshold. All readings give this outcome, and no choice of 45 subjects reproduces the claim. With Z divided by its spread on noise the ratios are 0.678 and 0.717, and the outcome is the same.''')
res(101,'''**Result: Reproduced, on an assumption about who is excluded.** The mean ratio falls at every step, from 0.706 to 0.284 for words and from 0.750 to 0.280 for objects. This holds in all 24 readings when subjects without activation in either run are excluded. When those without it in one run are excluded too, it holds in the 12 readings with the filter, and in the 12 without there is a rise at one step for one region.''')
res(104,'''**Result: Reproduced, on an assumption about who is excluded.** For objects the ratio is 0.381 at Z > 4 (0.30 +/- 0.098, so within 0.398) and 0.280 at Z > 5 (0.21 +/- 0.098). The mean of the two regions is 0.401 and 0.282, just outside at Z > 4. The sentence does not say which region it is about, and one reading is enough. All 24 readings agree when subjects without activation in either run are excluded, and 88% of the choices of 45 subjects do. When those without it in one run are excluded too, the ratios for objects are 0.426 and 0.360 and the claim is not reproduced. With Z divided by its spread on noise the mean of the regions is 0.317 and 0.218.''')
res(107,'''**Result: Partially reproduced.** No voxel exceeds Z 5 in either run in 2.8 of 45 subjects for words and 11.9 for objects. In at least one run it is 12.9 and 19.3, of which the second is within tolerance of the paper's 18. The paper has 8 and 18, between the two readings. More subjects lack a region for objects than for words, and none does at Z > 1.64. All 24 readings give this outcome. The counts depend on the scale of Z: divided by its spread on noise, it gives 8.3 and 19.3 with no voxel in either run, which would reproduce the claim.''')
res(110,'''**Result: Reproduced.** From Z > 1.64 to Z > 5 the voxels active per run fall to 13% for words and 15% for objects. In subjects active in both runs, the share of the smaller run's voxels common to both falls from 0.91 to 0.72 and from 0.93 to 0.61, and the centers of the two runs' voxels move apart, from 1.8 to 4.0 mm and from 1.6 to 5.5 mm. Both measures give this under all 24 readings.''')
res(113,'''**Result: Reproduced.** The mean ratio of the contiguous region at Z > 1.64 is 0.441 for words (0.50 +/- 0.098) and 0.528 for objects (0.45 +/- 0.098), each the highest of its five. All readings of the masks, of the exclusion and of the contiguous region agree.''')
res(116,'''**Result: Reproduced, on the adopted reading.** At Z > 5 the ratio of the contiguous region is 0.186 for words (0.27 +/- 0.098, so at least 0.172) and 0.224 for objects (0.21 +/- 0.118), both below their values at Z > 1.64. All eight readings of the contiguous region agree, and 36 of 48 readings of masks and exclusion. The 12 that give a partial outcome have 2 mm voxels and leave out subjects without activation in one run. The value for words is low: with Z divided by its spread on noise it is 0.126, and the claim would be partially reproduced.''')
res(119,'''**Result: Partially reproduced.** Both methods have their highest ratio at Z > 1.64 and a lower one at Z > 5 in both regions, so they agree in quality. They differ by 0.265 for words and 0.223 for objects at Z > 1.64, more than the 0.165 allowed, and by 0.097 and 0.055 at Z > 5. All readings give this outcome.''')
res(122,'''**Result: Reproduced.** Threshold has F(4,192) = 446.5 for words and 328.3 for objects, with p of 1.2e-84 or less. Every reading gives p below 1e-73. The number of voxels cannot rise with the threshold, so this result was to be expected.''')
res(125,'''**Result: Reproduced, on an assumption about run order.** Run has p = 0.293 for words and 0.654 for objects, and Run by Threshold p = 0.670 and 0.060. No reading gives a p below 0.060, and neither does the correction of Z. The interaction for objects is close to 0.05. For words run 2 has fewer active voxels at every threshold (241 fewer of about 3000 at Z > 2.33), for objects the sign varies. If run number follows the stimulus list and not time, this compares the lists.''')
s=src(126)
for a,b in (("| inter-words-distance-to-group | Not reproduced (assumption) |","| inter-words-distance-to-group | Reproduced |"),("| inter-objects-all-have-peak | Reproduced (assumption) |","| inter-objects-all-have-peak | Reproduced |"),("| intra-peak-distance | Partially reproduced (assumption) |","| intra-peak-distance | Not reproduced (assumption) |"),
  ("are 0.7 to 2.0 higher here than printed.","""are 0.7 to 2.1 higher here than printed.

What the outcomes rest on: First level Z values are 11 to 15% too spread on noise. Brought down by that, inter-words-all-have-peak and fig3b-contiguous-highest-threshold would be partially reproduced
and froi-missing-at-highest-threshold reproduced. Two outcomes turn on hundredths of a millimetre: inter-words-distance-to-group is just inside its tolerance, and intra-peak-distance just outside, where 21 of
24 readings reproduce it. group-ventral-objects-words-equal holds in 6 of 24 readings and at two of the four places looked at. The three claims of no change between runs assume that run 1 came first."""),
  ("sub-43's events files hold two overlapping passes and no responses,","sub-43's events files hold two overlapping passes and no responses, and the pass that starts at 0 is not the one that fits the images;"),
  (" and sub-41's second one is cut off."," sub-41's second one is cut off.")):
    assert s.count(a)==1,a; s=s.replace(a,b)
put(126,s)
for c in C:
    if c['cell_type']=='code': compile(''.join(c['source']),c['id'],'exec')
json.dump(nb,open(P,'w'),indent=1,ensure_ascii=False); open(P,'a').write("\n")
E
cp $TMPDIR/nb_orig.ipynb reproduce_duncan_2009.ipynb && python3 $TMPDIR/nbedit.py && python3 $TMPDIR/text.py && echo ok
python3 - <<'E'
import re
for p in ("README.md","entry.yaml"):
    s=open(p).read()
    for a,b in (("| inter-words-distance-to-group | Not reproduced (assumption) |","| inter-words-distance-to-group | Reproduced |"),("| inter-objects-all-have-peak | Reproduced (assumption) |","| inter-objects-all-have-peak | Reproduced |"),("| intra-peak-distance | Partially reproduced (assumption) |","| intra-peak-distance | Not reproduced (assumption) |"),
      ("It takes about 36 minutes on four cores","It takes 30 to 45 minutes on four cores"),("runs, and the first level on simulated noise.","runs (with images of four subjects), the image headers for acquisition times, and the first level on simulated noise."),("runtime_minutes: 36","runtime_minutes: 45")):
        s=s.replace(a,b)
    open(p,"w").write(s)
E
git diff --stat .; grep -n "Not reproduced\|30 to 45\|headers\|runtime" README.md entry.yaml; grep -n "—\| rather" README.md reproduce_duncan_2009.ipynb localiser.py | head; date -u
```

```
ok
 entries/duncan-2009/README.md                   |  10 +-
 entries/duncan-2009/entry.yaml                  |   2 +-
 entries/duncan-2009/localiser.py                | 158 ++++++++++--
 entries/duncan-2009/reproduce_duncan_2009.ipynb | 310 ++++++++++++++++++------
 4 files changed, 384 insertions(+), 96 deletions(-)
README.md:28:| intra-peak-distance | Not reproduced (assumption) |
README.md:46:runs (with images of four subjects), the image headers for acquisition times, and the first level on simulated noise. The problems found are in the attempt record,
README.md:50:- `reproduce_duncan_2009.ipynb`: the analysis. It takes 30 to 45 minutes on four cores, most of it the
entry.yaml:15:  runtime_minutes: 45
Wed Dec 30 22:37:07 UTC 2026
```

**Agent calls Bash**

```bash
S=finding-swapped-runs,finding-corrupt-files,finding-condition-labels,finding-broken-events,finding-run-order,finding-responses,finding-shared-t1,claim:group-lateral-objects-over-words,claim:inter-objects-peak-anatomy
time ../../executed/duncan-2009/.venv/bin/python $TMPDIR/dev.py $TMPDIR/all.pkl $TMPDIR/dev4.txt $S; awk '/#### \[12\]/{f=1} /#### \[2[0-9]\]/{f=0} f' $TMPDIR/dev4.txt; grep -n "Z corrected.*{\|^nearest of the three" $TMPDIR/dev4.txt; diff <(sed 's/ [0-9]*s$//' $TMPDIR/dev3.txt) <(sed 's/ [0-9]*s$//' $TMPDIR/dev4.txt) | head -60 | cut -c1-250
```

**Agent calls Bash**

```bash
sed -n 400,455p ../../tools/entry.py; ls ../../schema* ../../schemas 2>/dev/null; grep -rn "reviewed\|\"response\"\|agrees" ../../schema*/attempt* | head; ls ../../questions | grep -c .; grep -n "verifications" -A6 ../../docs/*.md | head -20; which python3; python3 -c "import yaml; print(yaml.__version__)"
```

```
GB 4.818612

real	2m42.898s
user	4m49.869s
sys	0m13.917s
#### [12] sanity 0s
Runs better explained by the other run's events:    sub  run  own  other  swapped
sub-42    1 0.23   0.55     True
sub-42    2 0.28   0.51     True
sub-49    1 0.30   0.59     True
sub-49    2 0.34   0.54     True

Smallest margins among the runs left as they are:
   sub  run   own  other  swapped  margin  margin of the subject's other run
sub-23    1 0.353  0.343    False   0.010                              0.204
sub-07    1 0.387  0.307    False   0.080                              0.200
sub-11    1 0.510  0.417    False   0.093                              0.119
sub-44    2 0.573  0.469    False   0.104                              0.117

Other 94 runs: own minus other, smallest 0.010, median 0.212
[... 57 more lines not kept]
```

```
report.error(where, f"finding {n}: notebook {shown!r} is not in the entry")
                elif shown in present and tag:
                    cells = nbformat.read(entry_dir / shown, as_version=4).cells
                    if not any(tag in c.metadata.get("tags", []) for c in cells):
                        report.error(where, f"finding {n}: no cell tagged {tag!r} in {shown}")
        # A later review of an earlier attempt's findings (`findings_review`) rates those about the data, each once,
        # by its number in the record; an attempt that rates its own findings (pilot-18 on) has no such review.
        seen = set()
        for item in (attempt.get("findings_review") or {}).get("findings") or []:
            number, its = item["finding"], attempt.get("findings") or []
            if number > len(its) or number in seen:
                report.error(where, f"`findings_review` names finding {number} " + ("twice" if number in seen else
                                    f"and the record has {len(its)} findings"))
            elif its[number - 1].get("severity"):
                report.error(where, f"`findings_review` rates finding {number}, which the attempt rated itself")
            seen.add(number)
        # A verification round's review of a finding points at the finding by its number in the record.
        for r, rnd in enumerate(attempt.get("verifications") or [], 1):
            for item in rnd.get("findings") or []:
                if item["finding"] > len(attempt.get("findings") or []):
[... 81 more lines not kept]
```

**Agent**

The outputs are stable between runs. The entry check reads the record, so I'll update that before the final run.

**Agent calls Bash**

```bash
cat > $TMPDIR/small.py <<'E'
P='reproduce_duncan_2009.ipynb'; s=open(P).read()
for a,b in (("No reading gives a p below 0.060, and neither does the correction of Z. The interaction for objects is close to 0.05.","The lowest p of any reading is 0.060, and correcting Z does not lower it. That interaction, for objects, is close to 0.05."),
            ("Thresholds up to 4.0 agree under all 24 readings.","Thresholds up to 4.0 agree under all 24 readings, and with Z corrected.")):
    assert s.count(a)==1; s=s.replace(a,b)
open(P,'w').write(s)
E
python3 $TMPDIR/small.py
cat > $TMPDIR/rec.py <<'E'
import yaml
P='../../attempts/duncan-2009-01.yaml'; d=yaml.safe_load(open(P))
O={o['claim']:o for o in d['outcomes']}
d['inputs'].append({'what':"FreeSurfer's average surface (fsaverage, left white and pial surfaces) and its Destrieux and Desikan labels, for approximate sulcal and gyral labels of the individual peaks. FreeSurfer is the tool the criterion names; the labels bring in no measurements.",
 'source':"https://templateflow.s3.amazonaws.com/tpl-fsaverage/, files tpl-fsaverage_hemi-L_den-164k_white.surf.gii (version id AA_medONXBi0Hdml4a6rvtCcbwgkO5p1), _pial.surf.gii (MypxH_gR5jc8Wxr0Ird.LfegEiTWP207), _atlas-Destrieux2009_dseg.label.gii (EtkuI3BUzlhTtYD7QgvLEEU66BSAUexm) and _atlas-Desikan2006_seg-aparc_desc-original_dseg.label.gii (2imFnYak.24iOxhT3.MIDo2USOv9aXKK)"})
for o in d['outcomes']:
    dv=[]
    for x in o.get('deviations',[]):
        if x.startswith('FSL 4.0 is replaced'):
            x="FSL 4.0 is replaced by its published algorithms written in Python, with ANTs for registration (localiser.py). First level Z values on simulated noise are 11 to 15% too spread with the filter and 4 to 7% without, so absolute Z values and counts above a threshold are approximate. The notebook shows each imaging claim with Z brought down for this."
        if x.startswith('All 49 subjects of the dataset are used'):
            x="All 49 subjects of the dataset are used. The paper reports 45 and does not say which. For sub-43, whose events files hold two passes, the pass that fits the images better is used, set to its own start."
        x=x.replace("The choice was made from the paper before any claim was scored. All 24 combinations are shown.","The choice was made on the paper's text. The first author run reported making it before scoring, and no dated record shows that. All 24 combinations are shown.")
        dv.append(x)
    if dv: o['deviations']=dv
M12=[x for x in O['inter-words-distance-to-group']['deviations'] if x.startswith('Assumed where')][0]
def up(c,notes=None,**k):
    o=O[c]
    if notes: o['notes']=notes
    o.update(k)
def drop_assumption(c):
    o=O[c]; o.pop('assumed'); o['deviations']=[x for x in o['deviations'] if not x.startswith('Assumed')]
o=O['behav-accuracy']; o['notes']=o['notes'].replace("give the same assignment for every trial.","give the same assignment for every trial, and could not differ, as no recorded time is later than 999 ms.")
up('group-words-ventral-peak',"The group peak for words is at (-43, -51, -15) with Z = 8.38, against (-42, -50, -20) and 7.7. All four values are within tolerance under all 24 readings, with least squares in place of FLAME, in the 45 subjects with responses, and with Z corrected for its spread on noise.",measured=[-43,-51,-15,8.38])
up('group-objects-ventral-peak',"The peak is at (-39, -48, -19) with Z = 9.65, against (-40, -58, -20) and 7.9. It is significant, but 10 mm in front of the printed peak and higher than the tolerance allows. All 24 readings give this outcome.",measured=[-39,-48,-19,9.65])
up('group-ventral-objects-words-equal',"At the group peak for objects the contrast of objects against words has Z = 2.71, below 3.09, and objects have the larger effect (77.9 against 62.2). The outcome is fragile. Only the 6 readings with the 100 s filter and 1 mm voxels give it; the other 18 have Z of 3.56 to 3.67 and would not reproduce the claim. It also depends on the place. At the words peak Z is 0.22, but at the printed objects peak (-40, -58, -20) it is 4.56, over the mask's mean 4.64, and 36% of the mask's voxels exceed 3.09. The criterion judges it at the peak found here, 10 mm from the printed one. Question for the authors: what test gave no significant difference, and where in the region?")
up('group-objects-lateral-peak',"The peak is at (-41, -77, -3) with Z = 8.86, against (-41, -78, -9) and 7.5. The place is within tolerance. Z is higher than the 8.25 the tolerance allows. All 24 readings (12 different ones in the lateral mask, where both outlines hold the same voxels) give this outcome.",measured=[-41,-77,-3,8.86])
up('group-words-lateral-peak',"The peak is at (-35, -89, -5) with Z = 8.56, against (-37, -84, -11) and 6.9. The place is within tolerance, though it lies on the back edge of the mask (Y = -89). Z is higher than the 7.59 allowed. Words and objects are comparable here (8.56 and 8.86), as the paper says. All 24 readings (12 different ones in the lateral mask) give this outcome.")
up('group-lateral-objects-over-words',"Objects exceed words in the lateral mask with Z = 7.99 at the highest voxel and 7.21 at the objects peak, both above the 5.31 to 6.49 the claim allows. All 24 readings (12 different ones in the lateral mask) give Z of 7.03 or more. The cluster above Z 3.09 is large and on both sides, as claimed: it covers 63 and 69% of the left and right occipital regions of the atlas and 22 and 40% of the inferior temporal ones.",measured=7.99)
up('words-over-consonants-group-only',"The group map has Z = 5.27 in the ventral mask. At Z > 3.09, 19 of 49 subjects have no active voxel for words over consonants while all have one for words over fixation, and the overlap between runs is 0.02 against 0.54. Thresholds up to 4.0 agree under all 24 readings, and with Z corrected for its spread on noise. At Z > 5 the group map is not active under 12 of them. The open details of the method are put to the authors in the findings.")
up('inter-words-all-have-peak',"The lowest peak over 49 subjects is Z = 3.24 (sub-08), above the 3.15 allowed. The next lowest is 5.63. The mean is 9.1 and the SD 2.1 (paper 8.8 and 2.5). All 24 readings give this outcome (lowest 3.24 to 3.85). It depends on the scale of Z: divided by its spread on noise, sub-08's peak is at 2.83 and the claim would be partially reproduced. Without the filter the peak stays above the limit after the same correction (3.60).")
up('inter-words-rostrocaudal-spread',"The SDs of the peaks are 5.2, 6.4 and 5.7 mm in X, Y and Z, against 5, 7 and 5. Y is the largest, and Z is 0.2 mm outside its tolerance. 20 of 24 readings agree, and four reproduce the claim, as do 9% of the choices of 45 of the 49 subjects. The open details of the method are put to the authors in the findings.",measured=[5.19,6.44,5.66])
up('inter-words-peak-anatomy',"The criterion asks for each peak's place by eye or by an automatic sulcal and gyral labelling of the subject's scan, such as FreeSurfer's. A notebook that computes every result cannot label by eye. FreeSurfer is not a Python package, cannot be locked in the entry's environment and needs hours per scan. An approximation was run: FreeSurfer's sulcal atlas (Destrieux) on its average surface, fitted to each scan. The surface does not follow the subjects' folds well enough to tell a sulcus from the crest beside it. It fits better in its place than 6 mm to either side in 30 of 48 subjects (62%, where 80% was asked), and the nonlinear fit does not bring it closer. Its counts are 10.1, 29.4 and 5.5 per 45, against 20, 18 and 7. All 24 readings would fail the criterion, but moving the surface by up to 4 mm takes the sulcus count from 4.6 to 13.8, so they are not taken as a test.")
O['inter-words-peak-anatomy']['deviations'].append("The approximate counts use an average surface in place of a surface made from each subject's scan. sub-21, who has no scan of their own, takes the template's labels.")
up('inter-words-distance-to-group',"The mean distance is 13.736 mm to the printed group peak, just above the 13.7 mm that the tolerance allows, and 12.2 mm, outside it, to the one found here, against 15.2 +/- 1.5. All 24 readings and the 12 with the inferior lateral occipital region added to the ventral outline (13.5 and 15.5 mm with the rest as adopted) reproduce the claim, and 56% of the choices of 45 of the 49 subjects do. Individual distances span 5.7 to 23.8 mm (paper 5.7 to 23.9). The first version had 13.695 mm and was not reproduced; the change comes from sub-43's events. Question for the authors: what was the drawn outline of the ventral mask, and which image was segmented for grey matter? Methods, Regions-of-interest, gives only its limits and the 20% rule.",outcome='reproduced')
O['inter-words-distance-to-group']['measured']=13.736
drop_assumption('inter-words-distance-to-group')
up('inter-objects-all-have-peak',"The lowest peak over 49 subjects is Z = 3.20 (sub-28), above the 2.43 allowed. The mean is 8.1 and the SD 2.4 (paper 7.1 and 2.4). All 24 readings (12 different ones in the lateral mask) agree, with a lowest peak of 3.05 or more, and so do the corrections of Z for its spread on noise (2.79 or more).")
drop_assumption('inter-objects-all-have-peak')
up('inter-objects-peak-anatomy',"46 of 49 peaks are in lateral occipital cortex and 3 in fusiform cortex (42.2 and 2.8 per 45), against 26 and 19. Most peaks are lateral occipital, as claimed, but far more than in the paper. FreeSurfer's gyral atlas (Desikan) on the average surface gives 37.7 and 7.3 and the same outcome. The border between the two regions may differ from the authors'. All 24 readings (12 different ones in the lateral mask) give 2 or 3 fusiform peaks. The authors are asked in the findings how the peaks were labelled.")
O['inter-objects-peak-anatomy']['deviations'].append("sub-21, who has no scan of their own, takes the template's labels.")
up('inter-objects-distance-to-group',"The mean distance is 10.8 mm to the group peak found here and 10.5 mm to the printed one, against 9.2 +/- 1.0. It is smaller than for words under the same readings (12.2 and 13.7 mm). With 2 mm voxels the mean is 9.5 to 10.0 mm to the peak found here and all 12 readings reproduce the claim. The open details of the method are put to the authors in the findings.")
up('intra-peak-distance',"The run peaks are 8.57 mm apart for words (7.4 +/- 0.74, so at most 8.14) and 7.43 mm for objects (8.3 +/- 0.83, so at least 7.47). Both are just outside. The outcome is not robust: the adopted reading is the only one of the 24 that gives it, 21 reproduce both values and 2 one of them. 4% of the choices of 45 of the 49 subjects reproduce the claim under the adopted reading. The first version had 7.51 mm for objects and a partial outcome; the change comes from sub-43's events. The open details of the method are put to the authors in the findings.",outcome='not_reproduced',measured=[8.57,7.43])
up('intra-peaks-same-place',"Per 45 subjects, 16.5 for words and 16.5 for objects have run peaks within 3 mm on each axis (reading b), against 17 +/- 1.7 and 11 +/- 1.1. By distance (reading a) the counts are 9.2 and 8.3. The readings divide: 4 reproduce the claim, 9 do so in part and 11 do not. The open details of the method are put to the authors in the findings.",measured=[16.5,16.5])
up('intra-peaks-far-apart',"Per 45 subjects, 12.9 for words and 7.3 for objects have run peaks more than 12 mm apart, against 12 +/- 1.2 for each. 6 of 24 readings reproduce the claim, 10 do so in part and 8 do not. The 45 subjects with responses (14 and 8) do not either. The open details of the method are put to the authors in the findings.",measured=[12.9,7.3])
up('fig3a-overlap-lowest-threshold',"At Z > 1.64 the mean ratio is 0.706 for words, above 0.64 +/- 0.059, and 0.750 for objects, above 0.60 +/- 0.078. Both are the highest of their five. The regions differ by 0.045 or less at every threshold. All readings give this outcome, also with Z divided by its spread on noise (0.678 and 0.717).",measured=[0.706,0.75])
up('fig3a-overlap-falls-with-threshold',"The mean ratio falls at every step, from 0.706 to 0.284 for words and from 0.750 to 0.280 for objects. This holds in all 24 readings when subjects without activation in either run are excluded. When those without it in one run are excluded too, it holds in the 12 readings with the filter, and the 12 without have a rise at one step for one region. The open details of the method are put to the authors in the findings.")
up('fig3a-overlap-highest-thresholds',"For objects (reading c) the ratio is 0.381 at Z > 4 (0.30 +/- 0.098, so within 0.398) and 0.280 at Z > 5 (0.21 +/- 0.098). The mean of the two regions (reading a) is 0.401 and 0.282, just outside at Z > 4, and words (reading b) 0.421 and 0.284. All 24 readings agree when subjects without activation in either run are excluded. When those without it in one run are excluded too, the ratios for objects are 0.426 and 0.360 and the claim is not reproduced. Question for the authors: was a subject excluded at a threshold when one run lacked active voxels, or only when both did? The legend of Figure 3 says only that subjects were excluded \"due to lack of activation at that threshold\".",measured=[0.381,0.28])
o=O['fig3a-overlap-highest-thresholds']; o['deviations']=[x.replace("The mean of the two regions is recorded.","The values recorded are those for objects, the reading that matches.") for x in o['deviations']]
up('froi-missing-at-highest-threshold',"No voxel exceeds Z 5 in either run in 2.8 of 45 subjects for words and 11.9 for objects. In at least one run it is 12.9 and 19.3, of which the second is within tolerance. The paper has 8 and 18, between the two readings. More subjects lack a region for objects than for words, and none does at Z > 1.64. All 24 readings give this outcome. The counts depend on the scale of Z: divided by its spread on noise, it gives 8.3 and 19.3 with no voxel in either run, which would reproduce the claim.",measured=[2.8,11.9])
up('fig4-fewer-and-separate-voxels',"From Z > 1.64 to Z > 5 the voxels active per run fall to 13% for words and 15% for objects. In subjects active in both runs, the share of the smaller run's voxels common to both falls from 0.91 to 0.72 and from 0.93 to 0.61, and the centers of the two runs' voxels move apart, from 1.8 to 4.0 mm and from 1.6 to 5.5 mm. Both measures give this under all 24 readings.")
up('fig3b-contiguous-lowest-threshold',"The mean ratio of the contiguous region at Z > 1.64 is 0.441 for words (0.50 +/- 0.098) and 0.528 for objects (0.45 +/- 0.098), each the highest of its five. All readings of the masks, of the exclusion and of the contiguous region agree.",measured=[0.441,0.528])
up('fig3b-contiguous-highest-threshold',"At Z > 5 the ratio of the contiguous region is 0.186 for words (0.27 +/- 0.098, so at least 0.172) and 0.224 for objects (0.21 +/- 0.118), both below their values at Z > 1.64. All eight readings of the contiguous region agree, and 36 of 48 readings of masks and exclusion; the other 12, with 2 mm voxels and subjects without activation in one run excluded, are partial. With Z divided by its spread on noise the value for words is 0.126 and the claim would be partially reproduced. The open details of the method are put to the authors in the findings.",measured=[0.186,0.224])
o=O['fig3b-contiguous-highest-threshold']; o['deviations']=[x.replace("The paper leaves these open. All eight readings are shown.","The paper says \"contiguous active voxels ... that included the peak voxel and were within a 9 mm radius\" (Results, Intra-subject variability, paragraph 3) and leaves these open. All eight readings are shown and agree.") for x in o['deviations']]
up('fig3b-similar-to-fig3a',O['fig3b-similar-to-fig3a']['notes'].replace("0.099 and 0.055","0.097 and 0.055"))
up('active-voxels-threshold-effect',"Threshold has F(4,192) = 446.5 for words and 328.3 for objects, with p of 1.2e-84 or less. Every reading gives p below 1e-73. The number of voxels cannot rise with the threshold, so this result was to be expected.")
up('active-voxels-no-run-effect',"Run has p = 0.293 for words and 0.654 for objects, and Run by Threshold p = 0.670 and 0.060. The lowest p of any reading is 0.060, for the interaction for objects, and correcting Z for its spread on noise does not lower it. For words run 2 has fewer active voxels at every threshold (241 fewer of about 3000 at Z > 2.33), for objects the sign varies. If the runs are numbered by list and not by time, this compares the lists. Question for the authors: were the lists counterbalanced over runs, and which run did each subject do first?")
F=d['findings']
F[1]['statement']=F[1]['statement'].replace("against 0.23 to 0.34","against 0.22 to 0.34"); assert "0.22 to 0.34" in F[1]['statement']
F[3]['statement']="sub-43's two events files hold 768 rows each, two overlapping passes of the list with onsets from -75.1 to 815.7 s, and have no stimulus or response columns. The pass that starts at 0 is not the one that fits the images. The other pass, set to its own start, explains more of their variance in both runs (0.53 against 0.44, and 0.52 against 0.36). sub-41's run 2 events file stops after 339 of 384 trials in the middle of a word."
F[5]['statement']=F[5]['statement'].replace("No file gives acquisition times,","No file gives acquisition times, and the image headers hold none,"); assert "headers" in F[5]['statement']
F[8]['statement']=F[8]['statement'].replace("The outcomes of eight claims","The outcomes of seven claims")
# the round
rows={}
for l in open('../../transcripts/duncan-2009/verifier-1-report.md'):
    p=[x.strip() for x in l.strip().strip('|').split('|')]
    if len(p)==3 and p[0] in O: rows[p[0]]=p[1:]
assert len(rows)==32
extra={
'behav-dprime-no-run-effect':"Run order is unverified. \"Run\" may mean list, not time. All three no-run-effect claims depend on this.",
'inter-words-distance-to-group':"It misses by 0.005 mm. The adopted ventral outline leaves out Harvard-Oxford label 23 (inferior lateral occipital). A \"not reproduced\" conclusion must say it is not robust.",
'inter-words-all-have-peak':"Dividing sub-08's 3.24 by 1.14 gives about 2.8, which would make inter-words-all-have-peak partial. The no-filter readings lessen this concern.",
'group-ventral-objects-words-equal':"The mask-mean variant gives Z = 4.60, and 36% of mask voxels exceed 3.09. The test voxel is 10 mm from the printed peak, and the contrast at the printed peak is not shown.",
'inter-words-peak-anatomy':"The same TemplateFlow bucket the notebook reads serves the Destrieux 2009 atlas on fsaverage, with surfaces. An approximate test was therefore possible, though it would not be FreeSurfer on each subject's scan.",
'fig3b-contiguous-highest-threshold':"The adopted M7 reading is not declared as an assumption. This choice decides fig3b-contiguous-highest-threshold.",
'inter-objects-peak-anatomy':"sub-21's gyral label uses sub-16's anatomy. One peak cannot change 46 against 3."}
order="No change of outcome. The image headers of all 147 images are now printed. They hold no date or time, so run order stays unknown. "
new="No change of outcome. The numbers are new, as sub-43's events were corrected."
R={
'behav-accuracy':"No change. The notebook now says that the two response windows cannot differ.",
'behav-dprime-category':"No change.",'behav-rt-category':"No change.",
'behav-dprime-no-run-effect':order+"The outcome is marked as resting on the assumption that run 1 came first, and the text now says that three claims depend on it.",
'behav-rt-no-run-effect':order+"The outcome stays marked as resting on that assumption.",
'active-voxels-no-run-effect':order+"The conclusion now says that the test may compare the lists. With sub-43's events corrected the smallest p is 0.060.",
'group-words-ventral-peak':new,'group-objects-ventral-peak':new,
'group-objects-lateral-peak':new+" The text says that the lateral mask has 12 different readings, not 24.",
'group-words-lateral-peak':new+" The text says that the peak is on the edge of the mask, and that this mask has 12 different readings.",
'group-lateral-objects-over-words':new,
'group-ventral-objects-words-equal':"No change of outcome, as the criterion places the test at the peak found here. The contrast at the printed peak is added: Z = 4.56 with the filter and 4.71 without. With sub-43's events corrected, the readings with 2 mm voxels no longer reproduce the claim, so 6 of 24 do. The conclusion calls the outcome fragile and says that objects exceed words in most other places.",
'words-over-consonants-group-only':new+" The outcome with Z corrected for its spread on noise is added and is the same at p < 0.001.",
'inter-words-all-have-peak':"No change of outcome. The claim is now shown with Z divided by its spread on noise, where the lowest peak is 2.83 and the claim partial, and with the degrees of freedom lowered for the filter, where it is 3.20 and reproduced. Without the filter it is 3.60 after the first correction. The conclusion says so.",
'inter-words-rostrocaudal-spread':new+" Four readings, not two, now reproduce the claim.",
'inter-words-peak-anatomy':"Kept blocked. The approximate test with the Destrieux atlas was run. A check made before the counts were read showed that the average surface does not follow the subjects' folds closely enough, so the counts (10.1, 29.4 and 5.5 per 45) are shown and not used. The reason for the block now says this.",
'inter-words-distance-to-group':"Changed to reproduced, by a narrow margin. In answer to the point on sub-43's events, both passes in its files were compared with the images, and the pass used before was the wrong one. With the other, the mean distance to the printed peak is 13.736 mm, and all 24 readings reproduce the claim. The outline with label 23 was run and gives 15.5 mm. The tolerance of 1.5 stays as the claims file has it; the 1.52 of its rule does not matter now. 56% of the choices of 45 subjects reproduce the claim.",
'inter-objects-all-have-peak':"No change of outcome. With sub-43's events corrected all 24 readings agree, so the outcome no longer rests on an assumption.",
'inter-objects-peak-anatomy':"No change of outcome. sub-21 now takes the template's labels, and this is stated. FreeSurfer's gyral atlas is added as a variant (37.7 and 7.3 per 45) and gives the same outcome.",
'inter-objects-distance-to-group':new,
'intra-peak-distance':"Changed to not reproduced, by a narrow margin. With sub-43's events corrected, objects are at 7.43 mm, just under the lowest value allowed (7.47), and words at 8.57 mm stay outside. The adopted reading was kept, although 21 of 24 readings reproduce the claim, and the conclusion says that the outcome is not robust.",
'intra-peaks-same-place':new,'intra-peaks-far-apart':new,
'fig3a-overlap-lowest-threshold':new+" Words are now outside the tolerance too, and both ratios stay the highest of their five.",
'fig3a-overlap-falls-with-threshold':new+" 12 of 48 readings are now partial.",
'fig3a-overlap-highest-thresholds':"No change of outcome. With sub-43's events corrected the mean of the regions is 0.401 at Z > 4, just outside, and the reading that matches is the one for objects (0.381 and 0.280).",
'froi-missing-at-highest-threshold':"No change of outcome. The effect of the inflated Z is now shown: divided by its spread on noise, it gives 8.3 and 19.3, which would reproduce the claim.",
'fig4-fewer-and-separate-voxels':new,'fig3b-contiguous-lowest-threshold':new,
'fig3b-contiguous-highest-threshold':"No change of outcome. The reading of the contiguous region is declared in the notebook's header, with the passage it rests on. With sub-43's events corrected the value for words is 0.186, and all eight readings agree under the adopted exclusion.",
'fig3b-similar-to-fig3a':new,'active-voxels-threshold-effect':new}
results=[]
for c,o in O.items():
    v,why=rows[c]
    out=v.split(',')[0].split(' (')[0].strip()
    assert out in('reproduced','partially_reproduced','not_reproduced','blocked'),v
    tail=v[len(out):].strip(' ,')
    reason=why+(" "+extra[c] if c in extra else "")
    if tail: reason=f"Given as \"{v}\". "+reason
    results.append({'claim':c,'agrees':True,'outcome':out,'reason':reason,'response':R[c]})
d['verifications']=[{'date':'2026-12-30','kind':'agent','by':'Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)',
'reviewed':"Round 1. The first executed notebook with the conclusion cells and the summary removed, the helper module, the claims file and the paper. The verifier tested helper functions on synthetic input and did not download the dataset or re-run the notebook; segment, register and warp_atlas were not tested. Its report is transcripts/duncan-2009/verifier-1-report.md, and its cell numbers are those of the notebook it was given. It gave the same outcome as the record for all 32 claims. In reply, the check it asked for on sub-43's events (problem 8) showed that the wrong one of two passes had been used. Correcting this changed the outcomes of inter-words-distance-to-group and intra-peak-distance, and most imaging numbers slightly. Added output: each imaging claim with Z corrected for its spread on noise (problem 4), with label 23 in the ventral outline (problem 2) and over all choices of 45 of the 49 subjects, images of the registration of four subjects, the image header fields, and the runs that the timing checks single out. Not done: the order of the runs and the time at which the adopted reading was chosen cannot be shown from any file, and the text now says so. The verifier found no misreading of the paper in the claims file, so no question was added for a reader.",
'results':results}]
yaml.safe_dump(d,open(P,'w'),sort_keys=False,width=105,allow_unicode=True)
import collections; print(collections.Counter(o['outcome'] for o in d['outcomes']))
E
cp ../../attempts/duncan-2009-01.yaml $TMPDIR/rec_orig.yaml; python3 $TMPDIR/rec.py; git diff --stat ../../attempts; grep -n "—\|\brather\b" ../../attempts/duncan-2009-01.yaml | head; sed -n '/^findings/,/^verif/p' ../../attempts/duncan-2009-01.yaml | grep -n "seven claims" ; cd ../..; git status --short | grep -v '^??'; python3 tools/entry.py check entries/duncan-2009 2>&1 | tail -15; date -u
```

```
Counter({'reproduced': 18, 'partially_reproduced': 12, 'blocked': 1, 'not_reproduced': 1})
 attempts/duncan-2009-01.yaml | 989 ++++++++++++++++++++++++++++---------------
 1 file changed, 646 insertions(+), 343 deletions(-)
66:    seven claims depend on them. Question for the authors: what were they?'
 M attempts/duncan-2009-01.yaml
 M entries/duncan-2009/README.md
 M entries/duncan-2009/entry.yaml
 M entries/duncan-2009/localiser.py
 M entries/duncan-2009/reproduce_duncan_2009.ipynb
0 error(s)
Wed Dec 30 22:41:28 UTC 2026
```

**Agent**

The record and the entry pass the check with 0 errors. Now the clean full run the task requires. It'll take about 30 to 45 minutes and can't be shortened without testing something else.

**Agent calls Bash**

```bash
time python3 tools/entry.py all entries/duncan-2009 2>&1 | tail -25; date -u
```

```
Installed kernelspec registry-duncan-2009 in executed/duncan-2009/.venv/share/jupyter/kernels/registry-duncan-2009
0 error(s)
pass  reproduce_duncan_2009.ipynb  (2201 s)

real	37m4.246s
user	127m2.324s
sys	2m10.056s
Wed Dec 30 23:18:39 UTC 2026
```

**Agent**

The clean run passed in 37 minutes. I'm checking its outputs against the ones I wrote the conclusions from, and every recorded outcome against the notebook, summary and README.

**Agent calls Bash**

```bash
cat > $TMPDIR/cmp.py <<'E'
import json,os,re,yaml
T=os.environ["TMPDIR"]
nb=json.load(open("executed/duncan-2009/reproduce_duncan_2009.ipynb"))
norm=lambda s:[re.sub(r"\s+"," ",l).strip() for l in s.splitlines() if l.strip()]
dev={}
for f in ("dev.txt","dev2.txt","dev3.txt","dev4.txt"):
    for b in re.split(r"\n#### ",open(f"{T}/{f}").read())[1:]:
        m=re.match(r"\[(\d+)\]",b); body=b.split("\n",1)[1]
        if "Traceback" not in body: dev[int(m[1])]=norm(body)
for i,c in enumerate(nb["cells"]):
    if c["cell_type"]!="code": continue
    if any(o["output_type"]=="error" for o in c["outputs"]): print("ERROR",i)
    err=[o for o in c["outputs"] if o.get("name")=="stderr"]
    if err: print("stderr",i,"".join(err[0]["text"])[:200])
    out=norm("".join("".join(o["text"]) for o in c["outputs"] if o.get("name")=="stdout"))
    a,b=set(out),set(dev.get(i,[]))
    if a!=b and i in dev: print(i,c["metadata"].get("tags"),"new:",[x[:230] for x in a-b][:4],"old:",[x[:230] for x in b-a][:4])
    if i not in dev: print("no dev copy",i,c["metadata"].get("tags")); print("\n".join(out[:12]))
d=yaml.safe_load(open("attempts/duncan-2009-01.yaml")); W={"reproduced":"Reproduced","partially_reproduced":"Partially reproduced","not_reproduced":"Not reproduced","blocked":"Blocked"}
readme=open("entries/duncan-2009/README.md").read(); summ="".join(nb["cells"][126]["source"])
C=nb["cells"]
for o in d["outcomes"]:
    w=W[o["outcome"]]; tail=", not runnable" if w=="Blocked" else " (assumption)" if o.get("assumed") else ""
    row=f"| {o['claim']} | {w}{tail} |"
    for n,s in (("readme",readme),("summary",summ)):
        if row not in s: print("MISMATCH",n,row)
    i=[k for k,c in enumerate(C) if f"claim:{o['claim']}" in c["metadata"].get("tags",[])][-1]
    r="".join(C[i+1]["source"])
    if not r.startswith(f"**Result: {w}"): print("RESULT?",o["claim"],r[:80])
print("done")
E
python3 $TMPDIR/cmp.py; python3 tools/entry.py check entries/duncan-2009 | tail -3; git status --short | grep -v '^??'; grep -c "" questions/duncan-2009.yaml 2>/dev/null; date -u
```

```
1 None new: ['49 subjects from ds000107, snapshot 00001, in 31.9 min'] old: ['49 subjects from ds000107, snapshot 00001, in 0.0 min']
no dev copy 11 ['finding-swapped-runs']
sub-42 images of run 1: variance explained by events of run 1 0.23 (best shift +4.5 s), by events of run 2 0.55 (-1.5 s)
sub-42 images of run 2: variance explained by events of run 2 0.28 (best shift -4.5 s), by events of run 1 0.51 (+0.0 s)
sub-49 images of run 1: variance explained by events of run 1 0.30 (best shift +1.5 s), by events of run 2 0.59 (-1.5 s)
sub-49 images of run 2: variance explained by events of run 2 0.34 (best shift -4.5 s), by events of run 1 0.54 (-1.5 s)
sub-44 images of run 1: variance explained by events of run 1 0.56 (best shift +0.0 s), by events of run 2 0.45 (+0.0 s)
sub-44 images of run 2: variance explained by events of run 2 0.57 (best shift +0.0 s), by events of run 1 0.47 (+0.0 s)
no dev copy 18 ['finding-corrupt-files']
sub-13/func/sub-13_task-onebacktask_run-01_bold.nii.gz MD5E-s31729468--6f3fb83af5d09a08fbf76f7a7c27cc1c.nii.gz
gzip CRC matches: False ; values -32767 to 30720 ; impossible values at (x, y, z, volume): [[1, 31, 34, 133], [1, 47, 34, 133], [3, 31, 34, 133], [4, 31, 34, 133]] 13 in all
sub-18/func/sub-18_task-onebacktask_run-02_bold.nii.gz MD5E-s32387666--36382d4bc8e2da31526077f5e00c8049.nii.gz
gzip CRC matches: False ; values 0 to 2355 ; impossible values at (x, y, z, volume): [] 0 in all
sub-14/func/sub-14_task-onebacktask_run-01_bold.nii.gz MD5E-s31431331--1ad7273ab2213618352d9b0527fa6331.nii.gz
gzip CRC matches: True ; values 0 to 2219 ; impossible values at (x, y, z, volume): [] 0 in all
127 None new: ['Whole notebook: 36.6 min'] old: ['Whole notebook: 2.7 min']
done
0 error(s)
 M attempts/duncan-2009-01.yaml
 M entries/duncan-2009/README.md
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import yaml
P='attempts/duncan-2009-01.yaml'; d=yaml.safe_load(open(P))
f=d['findings'][1]; assert "0.22 to 0.34" in f['statement']; f['statement']=f['statement'].replace("0.22 to 0.34","0.23 to 0.34")
r=[x for x in d['verifications'][0]['results'] if x['claim']=='inter-words-peak-anatomy'][0]
a="A check made before the counts were read showed that"; assert a in r['response']
r['response']=r['response'].replace(a,"A check whose limits were set before the counts were seen showed that")
yaml.safe_dump(d,open(P,'w'),sort_keys=False,width=105,allow_unicode=True)
E
python3 tools/entry.py check entries/duncan-2009 | tail -2; git diff attempts | grep '^[-+].*\(sub-42 and\|0.23 to\)'; sed -n '/^verifications/,/behav-dprime-category/p' attempts/duncan-2009-01.yaml | head -50; git status --short | grep -v '^??'
```

```
0 error(s)
-    d' changes by -0.014 from run 1 to run 2. The other treatments, and numbering the runs of sub-42 and
+    by -0.014 from run 1 to run 2. The other treatments, and numbering the runs of sub-42 and sub-49 as their
-    change by -1.0 ms from run 1 to run 2. Numbering the runs of sub-42 and sub-49 as their images gives
+    change by -1.0 ms from run 1 to run 2. Numbering the runs of sub-42 and sub-49 as their images gives p
-    variance of the best voxels, against 0.23 to 0.34). In the other 47 subjects both runs fit their own
+    of the best voxels, against 0.23 to 0.34). In the other 47 subjects both runs fit their own events best.
verifications:
- date: '2026-12-30'
  kind: agent
  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
  reviewed: 'Round 1. The first executed notebook with the conclusion cells and the summary removed, the helper
    module, the claims file and the paper. The verifier tested helper functions on synthetic input and did
    not download the dataset or re-run the notebook; segment, register and warp_atlas were not tested. Its
    report is transcripts/duncan-2009/verifier-1-report.md, and its cell numbers are those of the notebook
    it was given. It gave the same outcome as the record for all 32 claims. In reply, the check it asked for
    on sub-43''s events (problem 8) showed that the wrong one of two passes had been used. Correcting this
    changed the outcomes of inter-words-distance-to-group and intra-peak-distance, and most imaging numbers
    slightly. Added output: each imaging claim with Z corrected for its spread on noise (problem 4), with label
    23 in the ventral outline (problem 2) and over all choices of 45 of the 49 subjects, images of the registration
[... 16 more lines not kept]
```

**Agent**

The round 1 revision of `duncan-2009-01` is finished. The count is now 18 claims reproduced, 12 partially reproduced, 1 not reproduced and 1 blocked. The clean run of the entry passed in 37 minutes, `entry.py check` gives 0 errors, and nothing is committed.

## Outcomes that changed
The verifier agreed with all 32 outcomes. Following up its question about sub-43's event timing (problem 8) showed an error of mine: that subject's events files hold two overlapping passes, and I had used the wrong one. The other pass explains the images better in both runs (0.53 against 0.44, and 0.52 against 0.36). Correcting it shifted most imaging numbers slightly and moved two borderline claims:

| Claim | Before | Now | Why |
|---|---|---|---|
| `inter-words-distance-to-group` | not reproduced | reproduced | 13.736 mm, where the lower limit is 13.7; all 24 readings agree |
| `intra-peak-distance` | partially reproduced | not reproduced | 8.57 and 7.43 mm, both just outside tolerance |

Neither is robust. For `intra-peak-distance`, 21 of the 24 readings reproduce the claim. I kept the reading adopted at the start so as not to pick one after seeing the results.

## Added or corrected
- **Inflated Z values:** each imaging claim is also shown with Z corrected for its excess spread on noise. This would make `inter-words-all-have-peak` and `fig3b-contiguous-highest-threshold` partial, and `froi-missing-at-highest-threshold` reproduced.
- **Objects against words in the ventral region:** the contrast at the printed peak is Z = 4.56, and only 6 of 24 readings now reproduce the claim. The outcome stays reproduced because the criterion tests it at the peak found here, but the text calls it fragile.
- **Peak anatomy for words:** I ran the approximate sulcal atlas test the verifier pointed to. The atlas surface did not follow the subjects' own folds well enough, so the claim stays blocked, with the counts shown.
- **Other checks:**
  - the ventral mask with the region the verifier named (label 23) added;
  - every choice of 45 of the 49 subjects;
  - registration images for four subjects;
  - image header fields;
  - the runs singled out by the timing checks.
- **Assumptions and labels:** the contiguous-region reading is now declared, the text says three claims depend on run order, and sub-21 no longer takes labels from sub-16's scan.

## Not done
- **Run order:** it is still unknown, because the image headers hold no dates or times. The three claims of no change between runs still assume run 1 came first.
- **When the adopted reading was chosen:** no dated record shows it was fixed before scoring, and the text now says so.
- **Questions for a reader:** none added, as the verifier found no misreading of the paper. The rounding of the 1.5 mm tolerance no longer affects the outcome.

## End of run

39 turns, 82 minutes, $4.43 at API prices, result: success.
