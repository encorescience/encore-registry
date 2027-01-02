# callaghan-2014 · author-revise-2 · run 53294576130

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/callaghan-2014/verifier-2-report.md; ls -la entries/callaghan-2014 transcripts/callaghan-2014 questions records* paper 2>/dev/null; wc docs/protocol.md
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (52.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/eb431db5-ba85-40c0-b1eb-b590c2ae0f06/tool-results/b4u0cs7nd.txt

Preview (first 2KB):
# Protocol for an attempt

Version: `pilot-21`. Record this version in the attempt's provenance.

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
<persisted-output>
Output too large (36.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/eb431db5-ba85-40c0-b1eb-b590c2ae0f06/tool-results/bldummivg.txt

Preview (first 2KB):
Sat Jan  2 12:22:35 UTC 2027
# Verifier report, round 2

`docs/protocol.md` was again not in my directory. I rely on the author's account of its rule for readings that disagree: adopt the best supported reading as an assumption.

## 1. Outcomes and assumptions

The claims file and the attempt record both hold 42 claims, with matching ids. The record has 26 reproduced, 8 partially reproduced, 3 not reproduced and 5 blocked. I agree with all 42 outcomes, including the two I disputed in round 1:

- **hippocampus-no-r2s-increase:** the outcome is now `not_reproduced`, which is what the criterion gives. One WM-mask voxel has t 6.18 against a limit of 4.98 (cell 114).
- **genu-not-splenium:** I now accept `reproduced`, conditional on the assumption below.

I found no place where the claims file misreads the paper.

**Outcomes with `assumed: true`.** All three assumptions are stated.

[... 11 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "transcripts/callaghan-2014/verifier-2-report.md"
}
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md"
}
```

```
1	# Verifier report, round 2
2	
3	`docs/protocol.md` was again not in my directory. I rely on the author's account of its rule for readings that disagree: adopt the best supported reading as an assumption.
4	
5	## 1. Outcomes and assumptions
6	
7	The claims file and the attempt record both hold 42 claims, with matching ids. The record has 26 reproduced, 8 partially reproduced, 3 not reproduced and 5 blocked. I agree with all 42 outcomes, including the two I disputed in round 1:
8	
9	- **hippocampus-no-r2s-increase:** the outcome is now `not_reproduced`, which is what the criterion gives. One WM-mask voxel has t 6.18 against a limit of 4.98 (cell 114).
10	- **genu-not-splenium:** I now accept `reproduced`, conditional on the assumption below.
11	
12	I found no place where the claims file misreads the paper.
13	
14	**Outcomes with `assumed: true`.** All three assumptions are stated.
15	
16	| Claim | Is the assumption reasonable? |
17	|---|---|
18	| genu-not-splenium | Yes, with a reservation. Both outlines agree at 5, 10 and 15 mm (cell 84). However, the 15 mm limit was set after the results were seen, and the first significant voxels lie at 16 mm (MT) and 17 mm (R1). At 20 mm both outlines give `not_reproduced`. The record discloses this. |
19	| fig6-r2s-decrease | Acceptable, but weaker. The paper itself reports R2* decreases in the callosum, and there are none within 15 mm of the midline (cell 57). This counts against the assumption for this claim. The record does say that the two claims pull in opposite directions. |
20	| scanner-no-effect-maps | Yes. The recorded TIV is the better supported regressor. See section 3, point 1, for a second dependence that is not stated. |
[... 84 more lines not kept]
```

```
1	# Protocol for an attempt
2	
3	Version: `pilot-21`. Record this version in the attempt's provenance.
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
[... 860 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la entries/callaghan-2014 entries/callaghan-2014/* transcripts/callaghan-2014 questions paper | head -120; git status --short; find . -name "*callaghan*" -not -path "./.git/*"; nproc; free -g; df -h .
```

```
-rw-r--r-- 1 runner runner   3296 Jan  2 12:03 entries/callaghan-2014/README.md
-rw-r--r-- 1 runner runner    901 Jan  2 12:03 entries/callaghan-2014/entry.yaml
-rw-r--r-- 1 runner runner  20350 Jan  2 12:03 entries/callaghan-2014/mpm.py
-rw-r--r-- 1 runner runner 142053 Jan  2 12:03 entries/callaghan-2014/reproduce_callaghan_2014.ipynb
-rw-r--r-- 1 runner runner     59 Jan  2 12:03 entries/callaghan-2014/requirements.in
-rw-r--r-- 1 runner runner  83462 Jan  2 12:03 entries/callaghan-2014/requirements.lock.txt

entries/callaghan-2014:
total 296
drwxr-xr-x   2 runner runner   4096 Jan  2 12:03 .
drwxr-xr-x 809 runner runner  32768 Jan  2 12:03 ..
-rw-r--r--   1 runner runner   3296 Jan  2 12:03 README.md
-rw-r--r--   1 runner runner    901 Jan  2 12:03 entry.yaml
-rw-r--r--   1 runner runner  20350 Jan  2 12:03 mpm.py
-rw-r--r--   1 runner runner 142053 Jan  2 12:03 reproduce_callaghan_2014.ipynb
-rw-r--r--   1 runner runner     59 Jan  2 12:03 requirements.in
-rw-r--r--   1 runner runner  83462 Jan  2 12:03 requirements.lock.txt

paper:
total 60
[... 126 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/callaghan-2014/mpm.py entries/callaghan-2014/README.md entries/callaghan-2014/entry.yaml; ls -la executed/callaghan-2014
```

```
"""Loading, SPM-style statistics and regions for OpenNeuro ds005851 (Callaghan et al. 2014).

Every file is read into memory from the snapshot's pinned addresses; nothing is written to disk.

Where the parameters come from (M1 to M7 are the shared methods in claims/callaghan-2014.yaml, which
cite the paper's Methods):

- Maps (M1): the dataset's tissue-weighted maps (``VBQ_TWsmooth``) for the four parameters, and its
  Jacobian-modulated GM maps, smoothed here at 6 mm FWHM, for the VBM.
- Model (M2): age, gender, total intracranial volume, scanner, and a constant (a standard choice).
- Tests (M3): voxel-wise p < 0.05 after family-wise correction by Gaussian random field theory "as
  implemented in SPM" (Methods, SPM analysis in the brain). The formulas are SPM's published ones: the
  roughness of the normalised residuals (Kiebel et al. 1999), resel counts and Euler characteristic
  densities (Worsley et al. 1996), and the lower of the random field and the Bonferroni thresholds.
  SPM8 estimates roughness from at most 64 residual images; all 138 are used here.
- Masks (M4): the dataset's GM and WM masks; ``average_tissue`` allows them to be rebuilt.
- Regions (M5): AAL; Talairach Daemon labels for the red nucleus, the substantia nigra and the lobes of
  white matter (the source of the WFU toolbox's labels); the JHU ICBM-DTI-81 and the Juelich atlases for tracts.
"""

[... 505 more lines not kept]
```

**Agent calls Bash**

```bash
wc attempts/callaghan-2014-01.yaml; python3 - <<'E'
import json
nb=json.load(open('executed/callaghan-2014/reproduce_callaghan_2014.ipynb'))
src=json.load(open('entries/callaghan-2014/reproduce_callaghan_2014.ipynb'))
print(len(nb['cells']),len(src['cells']))
import os
d=os.environ.get('TMPDIR')
f=open(d+'/nb.txt','w')
for i,c in enumerate(nb['cells']):
    s=f"\n##### CELL {i} {c['cell_type']} {c['metadata'].get('tags')}\n"+''.join(c['source'])
    for o in c.get('outputs',[]):
        if 'text' in o: s+='\n--- OUT\n'+''.join(o['text'])
        elif 'data' in o: s+='\n--- DATA '+','.join(o['data'])+' '+''.join(o['data'].get('text/plain',''))[:300]
    f.write(s+'\n')
f.close();print(d)
E
wc $TMPDIR/nb.txt
```

```
1104 10285 66972 attempts/callaghan-2014-01.yaml
132 132
/tmp/claude-1001
  2282  26304 189919 /tmp/claude-1001/nb.txt
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "limit": 760,
 "allow_large": true
}
```

```
1	
2	##### CELL 0 markdown None
3	# Age-related differences in quantitative MRI (Callaghan et al. 2014) from OpenNeuro ds005851
4	
5	**Paper.** Callaghan et al. (2014), *Widespread age-related differences in the human brain microstructure revealed by quantitative magnetic resonance imaging*, Neurobiology of Aging, [doi:10.1016/j.neurobiolaging.2014.02.008](https://doi.org/10.1016/j.neurobiolaging.2014.02.008).
6	
7	**Dataset.** [OPENNEURO:ds005851](https://openneuro.org/datasets/ds005851/versions/1.0.1), snapshot 1.0.1, doi:10.18112/openneuro.ds005851.v1.0.1. The paper cites no version. This is the newest published one; the only other snapshot, 1.0.0, has the same images and participants (shown in the data check). The files are read into memory from the snapshot's pinned addresses. Each person's files are named by the functions of `mpm.py`; the cell below prints the checksums of the files shared by all people.
8	
9	**Text.** The claims file was written from the open access article in PubMed Central (PMC4024196), with the legends of the supplementary figures. The figure images were not available.
10	
11	**What is in the dataset.** For each of the 138 people, the four parameter maps in MNI space with tissue-weighted smoothing at 3 mm, the same maps unsmoothed, the modulated tissue maps and the Dartel flow fields, with the group's GM and WM masks and the age, sex, intracranial volume and scanner of each person. There are no raw data and nothing of the spinal cord.
12	
13	**Claims.** 37 are tested and 5 are blocked.
14	
15	| Claim | Tested |
16	|---|---|
17	| `all-aal-areas-affected` | yes |
18	| `fig3-gm-atrophy` | yes |
19	| `thalamus-atrophy-with-mt-decrease` | yes |
20	| `table1-r2s-khalil` | yes |
[... 740 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "offset": 761,
 "limit": 760,
 "allow_large": true
}
```

```
761	 (b)   (b) mean           (a) GM-masked      12     12          0.71           0.90 reproduced
762	 (b)   (b) mean          (b) all voxels      17     17          0.73           0.96 reproduced
763	 (b)   (b) mean variant: normalized map      17     17          0.63           0.98 reproduced
764	-> every reading gives: reproduced
765	                    paper's ratio  ratio here
766	Pallidum (Khalil)            0.86        0.93
767	Putamen (Khalil)             0.88        0.87
768	Caudate (Khalil)             0.89        0.92
769	Thalamus (Khalil)            0.90        0.96
770	Pallidum_L (Peran)           0.76        0.86
771	Pallidum_R (Peran)           0.76        0.87
772	Putamen_L (Peran)            0.82        0.84
773	Putamen_R (Peran)            0.79        0.81
774	Caudate_L (Peran)            0.72        0.74
775	Caudate_R (Peran)            0.76        0.79
776	Thalamus_L (Peran)           0.86        0.93
777	Thalamus_R (Peran)           0.83        0.89
778	SN_L (Peran)                 0.76        0.77
779	SN_R (Peran)                 0.75        0.77
780	RN_L (Peran)                 0.59        0.80
[... 740 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "offset": 1521,
 "allow_large": true
}
```

```
1521	
1522	Discussion, paragraph 2; Figure 7 (axial slice z = +10) and Figure 9 (axial slice z = +11). Paper: "Significant demyelination manifesting as reductions in both MT ( Fig. 7 , axial slice, z = +10) and R 1 ( Fig. 9 , axial slice, z = +11) can be seen in the genu but not in the splenium"
1523	
1524	##### CELL 84 code ['claim:genu-not-splenium']
1525	rows = []
1526	for tiv in DESIGN:
1527	    for nm, cc in (("JHU", ST["JHU"]), ("mean MT map", CC_MT)):
1528	        res, ok = {}, 0
1529	        for p, z in (("MT", 10), ("R1", 11)):
1530	            s, t, b = sig(p, -1, "WM", tiv, "each 0.05"), vol(p, "t", "WM", tiv), vol(p, "beta", "WM", tiv)
1531	            at = ZV == z; gz, sz = (s & cc["genu"] & at).sum(), (s & cc["splenium"] & at).sum(); ok += gz > 0 and sz == 0
1532	            res.update({p + "_genu": gz, p + "_splenium": sz, p + "_splenium_of": (cc["splenium"] & at & MASK["WM"]).sum(), p + "_whole": f"{(s & cc['genu']).sum()} / {(s & cc['splenium']).sum()}", p + "_spl_slope": f"{np.nanmean(b[cc['splenium'] & MASK['WM']]):.5f}", p + "_spl_min_t": round(float(np.nanmin(t[cc["splenium"] & at])), 2)})
1533	        rows.append(dict(TIV=tiv, callosum=nm, **res, outcome=[N_, P_, R_][ok]))
1534	print("Significant voxels in the cited slices (z = +10 for MT, +11 for R1), and in the whole genu / splenium"); d = table(rows)
1535	for p, z in (("MT", 10), ("R1", 11)):
1536	    hit = sig(p, -1, "WM", *MAIN) & ST["JHU"]["splenium"] & (ZV == z)
1537	    print(f"{p}: significant voxels of the JHU splenium in the slice lie at |x| {abs(XV[hit]).min()} to {abs(XV[hit]).max()} mm; within a given distance of the midline:", {f"{q} mm": int((hit & (abs(XV) <= q)).sum()) for q in (5, 10, 15, 20, 25)})
1538	rows = []
1539	for (o, w), cc in {**CC_CUT, **{(f"mean MT map, level {l}", 5): mpm.callosum_from_mt(MT_MEAN, l) for l in (1.4, 1.6)}}.items():
1540	    q = {p: [int((sig(p, -1, "WM", *MAIN) & cc[k] & (ZV == z)).sum()) for k in ("genu", "splenium")] for p, z in (("MT", 10), ("R
[... 743 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/callaghan-2014-01.yaml",
 "allow_large": true
}
```

```
1	schema_version: 3
2	id: callaghan-2014-01
3	datasets:
4	- archive: openneuro
5	  id: ds005851
6	  version: 1.0.1
7	  doi: 10.18112/openneuro.ds005851.v1.0.1
8	  relation: primary
9	paper: doi:10.1016/j.neurobiolaging.2014.02.008
10	date: 2027-01-02
11	entry: callaghan-2014
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-21
20	  runner:
[... 1085 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; python3 - <<'E'
import yaml
c=yaml.safe_load(open('claims/callaghan-2014.yaml'))
print({k:(v if k!='claims' else '') for k,v in c.items()})
for q in c['claims']:
    if q['id'] in ('scanner-no-effect-maps','fig6-r2s-decrease','fig7-mt-decrease-white-matter','genu-not-splenium','fig4-r2s-increase-cortex','scanner-negligible','demyelination-with-iron-only-red-nucleus','head-position-related-to-age','all-aal-areas-affected'):
        print('\n',q['id'],'\n',q['criterion'],q.get('expected'))
E
head -90 claims/callaghan-2014.yaml; grep -n -i "smooth\|residual\|SPM8\|head position\|C2\b" paper/*.txt | cut -c1-500 | head -30
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 1,60p tools/entry.py; grep -n "def \|findings\|memory" tools/entry.py | head -80; ls questions/callaghan-2014.yaml; python3 - <<'E'
import json,base64,os
nb=json.load(open('executed/callaghan-2014/reproduce_callaghan_2014.ipynb'))
d=os.environ['TMPDIR']+'/old';os.makedirs(d,exist_ok=True)
for i,c in enumerate(nb['cells']):
    for k,o in enumerate(c.get('outputs',[])):
        if 'image/png' in o.get('data',{}): open(f'{d}/{i}_{k}.png','wb').write(base64.b64decode(o['data']['image/png']))
E
ls $TMPDIR/old; cat executed/callaghan-2014/.clean-run.json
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
[... 141 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/old/28_1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/old/84_2.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/old/57_1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/old/51_1.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
date -u; python3 - <<'E'
import json
s=json.load(open('schemas/attempt.schema.json')) if __import__('os').path.exists('schemas/attempt.schema.json') else None
print(json.dumps(s['properties']['verifications'],indent=1)[:5000]) if s else print(__import__('glob').glob('**/*attempt*schema*',recursive=True))
E
which uv; git diff --stat; grep -n "ok_\|closer" entries/callaghan-2014/*.ipynb | head
```

```
Sat Jan  2 12:23:30 UTC 2027
{
 "type": "array",
 "items": {
  "type": "object",
  "additionalProperties": false,
  "required": [
   "date",
   "kind",
   "by",
   "results"
  ],
  "properties": {
   "date": {
    "type": "string",
    "format": "date"
   },
   "kind": {
    "enum": [
     "agent",
[... 91 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/callaghan-2014; cat > $TMPDIR/t.py <<'E'
import sys,time,zlib; sys.path.insert(0,'.')
import numpy as np, mpm
t=time.time()
F=mpm.list_files(); P=mpm.participants(F); S=list(P.participant_id)
r=mpm.fetch(F["README.md"]["urls"][0]).decode(); print([l for l in r.split("\n") if "raw" in l.lower()])
print(P.head(12))
W=mpm.read_image(F,"derivatives/atlas-WM_space-MNI_mask.nii.gz")[0]>0
Y,fl,_=mpm.load_maps(F,S,"PD","WM",np.flatnonzero(W)); print(time.time()-t)
X=mpm.design(P)
for lab,n in (("all",None),("64",64)):
    f=mpm.Fit(Y,fl,X,n); print(lab,(f.t_scanner**2).max(),f.threshold(sides=2)**2,f.fwhm,time.time()-t,flush=True)
for k in range(5):
    p=np.random.default_rng(zlib.crc32(b"callaghan-2014/scanner-no-effect-maps")+1000*k).permutation(138)
    f=mpm.Fit(Y[p],fl,X[p],64); print(k,(f.t_scanner**2).max(),f.threshold(sides=2)**2,time.time()-t,flush=True)
E
../../executed/callaghan-2014/.venv/bin/python $TMPDIR/t.py; date -u
```

```
['Note that there is NO raw data provided (for ethical reasons).']
   participant_id  age sex       TIV scanner
0            S001   73   F  1.548105    trio
1            S002   25   F  1.536985    trio
2            S003   74   M  1.808995  quatro
3            S004   22   F  1.543584  quatro
4            S005   66   M  1.820333    trio
5            S006   22   M  1.535367  quatro
6            S007   64   F  1.606342  quatro
7            S008   68   M  1.500805    trio
8            S009   67   F  1.559913    trio
9            S010   24   M  1.754235    trio
10           S011   64   F  1.658903    trio
11           S012   22   F  1.640746  quatro
20.502466440200806
all 28.22234809472742 28.209885131901885 [6.31011941 6.46910855 6.04948949] 24.724583625793457
64 28.22234809472742 28.09189941797612 [6.3944587  6.59506706 6.15383553] 27.350685834884644
0 28.22234809472706 28.22299964472541 28.85338258743286
1 28.222348094726776 28.180643409285846 30.355804204940796
2 28.22234809472448 28.295210912426853 31.856011390686035
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/edit.py <<'E'
import json
P='entries/callaghan-2014/'
N=P+'reproduce_callaghan_2014.ipynb'
import subprocess
nb=json.loads(subprocess.check_output(['git','show','HEAD:entries/callaghan-2014/reproduce_callaghan_2014.ipynb'],cwd=P))
C=nb['cells']
def sub(i,*prs):
    s=''.join(C[i]['source'])
    for a,b in prs:
        assert s.count(a)==1,(i,s.count(a),a[:80]); s=s.replace(a,b)
    C[i]['source']=s.splitlines(keepends=True)
def app(i,t): C[i]['source']=(''.join(C[i]['source']).rstrip('\n')+'\n'+t.strip('\n')).splitlines(keepends=True)

sub(0,("Nothing here depends on random draws.","No outcome depends on random draws. One check does, the order of people in the smoothness estimate of `scanner-no-effect-maps`, and it is shown for five seeds."))
# 12 cord
app(12,'''
print("The dataset's README on raw data:", [q.strip() for q in mpm.fetch(FILES["README.md"]["urls"][0]).decode().split("\\n") if "raw" in q.lower()])
v100 = mpm.list_files("1.0.0"); print("Snapshot 1.0.0: files with such a name", [n for n in v100 if any(k in n.lower() for k in ("cord", "spin", "c2"))], "| files whose content or presence differs from 1.0.1:", sorted(n for n in {*FILES, *v100} if v100.get(n, {}).get("id") != FILES.get(n, {}).get("id")))
''')
# 17
sub(17,('fig, ax = plt.subplots(figsize=(13, 2.6))','fig, ax = plt.subplots(figsize=(16, 4), layout="constrained")'),
 ('ax.set(yticks=range(6), yticklabels=pct.columns, xlabel="AAL area, in atlas order", title=','ax.set_xticks(range(len(pct)), pct.index, rotation=90, fontsize=6); miss_ = list(pct.index[(pct == 0).all(axis=1)])\nfor n_ in miss_: ax.get_xticklabels()[list(pct.index).index(n_)].set(color="#D55E00", fontweight="bold", fontsize=9)\nax.set(yticks=range(6), yticklabels=pct.columns, xlabel="AAL area, in atlas order (orange: no significant voxel)", title='),
 ('print("Areas without a significant GM voxel under the other resampling:", [v for k, v in AAL_NAMES.items() if not (anyv & (alt == k)).any()])',
  'anyw = anyv | (sum(sig(p, s, "WM", *MAIN).astype(int) for p, s in (("MT", -1), ("R1", -1), ("R2s", 1), ("R2s", -1), ("PD", 1), ("PD", -1))) > 0)\nprint("Areas without a significant voxel under the other resampling:", {lab: [v for k, v in AAL_NAMES.items() if not (m & (alt == k)).any()] for lab, m in (("(a) GM-masked", anyv), ("(b) GM or WM mask", anyw))})'))
# 45 chart
app(45,'''
s = sig("R2s", 1, "GM", *MAIN); q = {**{l: pc(s, AAL_LOBE[l]) for l in LOBES}, "Precentral gyrus": np.mean([pc(s, A_MASK["Precentral_" + h]) for h in "LR"]), "Precentral and\\nsuppl. motor": np.mean([pc(s, A_MASK["Precentral_" + h] | A_MASK["Supp_Motor_Area_" + h]) for h in "LR"])}
fig, ax = plt.subplots(figsize=(6.5, 2.8)); b = ax.bar(list(q), list(q.values()), color=["#0072B2"] * 4 + ["#D55E00"] * 2); ax.bar_label(b, fmt="%.1f", fontsize=8); ax.margins(y=.15); ax.tick_params(axis="x", labelsize=8)
ax.set(ylabel="% of GM-masked voxels", title="Share with an R2* increase: lobes (blue), motor cortex (orange)"); plt.show()
''')
# 51
sub(51,('        v = np.sort(keep[k]); v = v if v.size < 3000 else v[:: v.size // 1500]\n','        v = np.sort(keep[k]); step = 1 if v.size < 3000 else v.size // 1500; names.append(k[1] + ("" if step == 1 else f"\\n(every {step}th of {v.size}, and the 20 largest)")); v = v if step == 1 else np.r_[v[:: step], v[-20:]]\n'),
 ('ks = [k for k in keep if k[0] == MAIN]','ks = [k for k in keep if k[0] == MAIN]; names = []'),('yticklabels=[k[1] for k in ks]','yticklabels=names'))
# 57
s=''.join(C[57]['source']); k=s.index('fig, ax = plt.subplots(1, 4'); C[57]['source']=s[:k].splitlines(keepends=True)
app(57,'''
cst = ST["Juelich+JHU"]["CST_L"] | ST["Juelich+JHU"]["CST_R"]; far = abs(XV) > 15; orad, sof = s["OR_L"] | s["OR_R"], s["SOF_L"] | s["SOF_R"]
print("R2* decrease voxels drawn: JHU callosum within 15 mm", int((dn & cc & ~far).sum()), "and beyond", int((dn & cc & far).sum()), "| Juelich corticospinal tract", int((dn & cst).sum()))
fig, ax = plt.subplots(1, 4, figsize=(14, 4.6)); cuts = [best_z(dn & cc), ("z", 21), best_z(dn & VENTRAL["(a)"]), best_z(dn & cst)]
mpm.slices(ax, MT_MEAN, [("corticospinal tract (Juelich)", "#009E73", cst & ~dn), ("optic radiation (JHU)", "#F0E442", orad & ~dn), ("SOF (JHU)", "#CC79A7", sof & ~dn), ("callosum (JHU)", "#56B4E9", cc & ~dn & ~sof), ("R2* decrease", "#0000FF", dn & ~cc & ~cst), ("R2* decrease inside the callosum or the corticospinal tract", "#D55E00", dn & (cc | cst))], cuts)
for a in ax: [a.axvline(q, color="w", ls=":", lw=1) for q in (-15, 15)]
fig.suptitle("Where R2* decreases with age, and the places the claim names (dotted: 15 mm from the midline)", fontsize=10); plt.show()
''')
# 63
s=''.join(C[63]['source']); k=s.index('s = sig("MT", -1, "WM", *MAIN); fig, ax'); C[63]['source']=s[:k].splitlines(keepends=True)
app(63,'''
s = sig("MT", -1, "WM", *MAIN); fig, ax = plt.subplots(1, 4, figsize=(14, 4.6)); q = {"optic radiation (JHU)": ("#F0E442", ST["JHU"]["OR_L"] | ST["JHU"]["OR_R"]), "genu and body (JHU)": ("#CC79A7", ST["JHU"]["genu"] | ST["JHU"]["body"]), "corticospinal tract (Juelich)": ("#009E73", ST["Juelich+JHU"]["CST_L"] | ST["Juelich+JHU"]["CST_R"])}
cuts = [("z", 10), ("z", 28), ("x", 4), ("y", -20)]; mpm.slices(ax, MT_MEAN, [("MT decreases with age in WM (FWE 0.05)", "#0072B2", s)], cuts, legend=False)
for lab, (c, m) in q.items(): mpm.outlines(ax, m, c, cuts)
fig.legend(handles=[plt.Line2D([], [], color="#0072B2", lw=6, label="MT decreases with age in WM (FWE 0.05)"), *[plt.Line2D([], [], color=c, label=lab) for lab, (c, _) in q.items()]], loc="lower center", ncol=4, fontsize=8, frameon=False)
fig.suptitle("MT decrease in white matter and the tracts the claim names", fontsize=10); plt.show()
fig, ax = plt.subplots(1, 2, figsize=(9, 2.9), sharey=True)
for a, (ln, L) in zip(ax, WM_LOBES.items()):
    n = [int((s & L[l]).sum()) for l in LOBES]; v = [100 * k_ / (MASK["WM"] & L[l]).sum() for k_, l in zip(n, LOBES)]
    b = a.bar(LOBES, v, color=["#D55E00", "#D55E00", "#0072B2", "#0072B2"]); a.bar_label(b, [f"{x:.1f}%\\n{k_} voxels" for x, k_ in zip(v, n)], fontsize=7); a.set_title(f"Lobes: {ln}", fontsize=9)
ax[0].set(ylabel="% of WM-masked voxels", ylim=(0, 22)); fig.suptitle("Share of each lobe with an MT decrease (the claim needs both orange bars above both blue ones)", fontsize=9); plt.tight_layout(); plt.show()
''')
# 84
s=''.join(C[84]['source']); k=s.index('fig, ax = plt.subplots(1, 4, figsize=(14, 4.4))'); C[84]['source']=s[:k].splitlines(keepends=True)
app(84,'''
fig, ax = plt.subplots(1, 4, figsize=(15, 5.2)); k = 0
for nm, cj in (("JHU outline", ST["JHU"]), ("drawn on the mean MT map", CC_MT)):
    for p, z in (("MT", 10), ("R1", 11)):
        s, g, sp = sig(p, -1, "WM", *MAIN), cj["genu"], cj["splenium"]
        mpm.slices([ax[k]], MT_MEAN, [("decrease elsewhere", "#0072B2", s & ~g & ~sp), ("genu, no decrease", "#F0E442", g & ~s), ("genu, decrease", "#009E73", g & s), ("splenium, no decrease", "#56B4E9", sp & ~s), ("splenium, decrease", "#D55E00", sp & s)], [("z", z)], legend=k == 0)
        n_ = s & sp & (ZV == z); ax[k].set_title(f"{p}, z = +{z}, {nm}\\nsplenium: {n_.sum()} voxels with a decrease,\\n{(n_ & (abs(XV) <= 15)).sum()} within 15 mm", fontsize=9)
        ax[k].set(xlim=(-50, 50), ylim=(-75, 50)); [ax[k].axvline(q, color="w", ls=":", lw=1) for q in (-15, 15)]; k += 1
fig.suptitle("Decreases in the genu and splenium, in the slices the paper cites (dotted: 15 mm from the midline)"); plt.show()
''')
sub(87,('"percent of each structure\'s tested voxels:"','"percent of each structure\'s voxels in the GM or WM mask:"'))
# 102
s=''.join(C[102]['source']); k=s.index('fig, ax = plt.subplots(figsize=(8, 2.8))'); C[102]['source']=s[:k].splitlines(keepends=True)
app(102,'''
fig, ax = plt.subplots(1, 2, figsize=(11, 3.2), width_ratios=(3, 2), layout="constrained")
for a, v, c, lim, lab, t_ in ((ax[0], d_.head(12), "#0072B2", 10, "10%", "Decrease, 12 highest areas"), (ax[1], u.head(8), "#D55E00", 1.2, "paper's bound, 1.2%", "Increase, 8 highest areas (own scale)")):
    b = a.bar(range(len(v)), v, color=c); a.bar_label(b, fmt="%.1f" if lim == 10 else "%.2f", fontsize=7); a.axhline(lim, color="k", ls=":", label=lab); a.set_xticks(range(len(v)), v.index, rotation=55, ha="right", fontsize=7); a.set_title(t_, fontsize=9); a.legend(fontsize=7); a.margins(y=.12)
ax[0].set_ylabel("% of GM-masked voxels"); fig.suptitle("GM voxels with a significant PD* change", fontsize=10); plt.show()
''')
# 111
sub(111,('print("Where the other voxels lie (AAL areas):", n.head(10).to_dict(), "| outside AAL:", int((b & (AAL == 0)).sum()))',
'''e_ = b & ~RN; n = pd.Series({v: int((e_ & m).sum()) for v, m in A_MASK.items()}).sort_values(ascending=False); print("Where the other voxels lie (AAL areas):", n.head(10).to_dict(), "| these ten together:", n.head(10).sum(), "of", int(e_.sum()), "| outside AAL:", int((e_ & (AAL == 0)).sum()), "| both effects outside AAL with the red nucleus counted:", int((b & (AAL == 0)).sum()))
GRP = {"Occipital lobe": AAL_LOBE["Occipital"], "Temporal lobe": AAL_LOBE["Temporal"], "Parietal lobe": AAL_LOBE["Parietal"], "Frontal lobe": AAL_LOBE["Frontal"], "Cerebellum and vermis": np.isin(AAL, [k for k, v in AAL_NAMES.items() if v.startswith(("Cerebellum", "Vermis"))]), "Caudate, putamen, pallidum, thalamus": BOTH("Caudate") | BOTH("Putamen") | BOTH("Pallidum") | BOTH("Thalamus")}
g_ = pd.Series({k: int((e_ & m).sum()) for k, m in GRP.items()}); g_["Other AAL areas"] = int((e_ & (AAL > 0)).sum()) - g_.sum(); g_["Outside AAL"] = int((e_ & (AAL == 0)).sum()); print("By group:", g_.to_dict(), "| sum", g_.sum())
g_ = g_.sort_values()'''),
 ('n = pd.Series({v: int((b & m).sum()) for v, m in A_MASK.items()}).sort_values(ascending=False)\n','\n'))
s=''.join(C[111]['source']).replace('; \n','\n').replace('*MAIN) \n','*MAIN)\n'); C[111]['source']=s.splitlines(keepends=True)
app(111,'''
fig, ax = plt.subplots(figsize=(7, 3)); q = pd.concat([pd.Series({"Red nucleus": int((b & RN).sum())}), g_]); v = ax.barh(q.index, q, color=["#56B4E9"] + ["#D55E00"] * len(g_)); ax.bar_label(v, fontsize=8); ax.margins(x=.1)
ax.set(xlabel="voxels with an MT decrease and an R2* increase", title="Where both effects occur (the claim expects the red nucleus only)"); ax.title.set_fontsize(10); plt.tight_layout(); plt.show()
''')
# 114
sub(114,('bins = np.linspace(-6, 7, 66)\n','\n'),('ax[0].hist(v, bins,','h_ = height("R2s", c, *MAIN); ax[0].hist(v, h_ + .2 * np.arange(-60, 11),'),('fig, ax = plt.subplots(1, 2, figsize=(9, 3.4)); ','fig, ax = plt.subplots(1, 2, figsize=(9, 3.4))    # the bins start at each mask\'s limit, so no bar crosses it'),('ax[0].set(xlabel="t for','ax[0].set(xlim=(-6, 7), xlabel="t for'))
# 126
s=''.join(C[126]['source']); k=s.index('fig, ax = plt.subplots(figsize=(6, 2.8))'); C[126]['source']=s[:k].splitlines(keepends=True)
app(126,'''
# The limit depends on the smoothness estimate. All 138 residual images are used here; SPM8 takes at most 64, evenly spaced in the order of the model.
SEED = zlib.crc32(b"callaghan-2014/scanner-no-effect-maps"); KEYS = [(p, c) for p in PARAMS for c in MASK] + [("VBM", "GM")]
def limit64(job):
    """F limit of scanner from 64 residual images, with the people in the order of participants.tsv or shuffled (seed)."""
    (p, c), tiv, seed = job; o = np.arange(len(SUBS)) if seed is None else np.random.default_rng(seed).permutation(len(SUBS))
    return mpm.Fit(Y[p, c] if seed is None else Y[p, c][o], KEPT[p, c], DESIGN[tiv][o], nres=64).threshold(0.05, sides=2) ** 2
jobs = [(k, "recorded", None) for k in KEYS] + [(("PD", "WM"), "sum", None)] + [(("PD", "WM"), t, SEED + 1000 * j) for t in DESIGN for j in range(5)]
with ThreadPoolExecutor(2) as ex: L64 = dict(zip(jobs, ex.map(limit64, jobs)))
print("\\nF limit of scanner from all 138 residual images and from 64 in file order (recorded TIV)")
print(pd.DataFrame([dict(map=p, mask=c, peakF=SC[p, c, "recorded"][0]["peakF"], limit_138=SC[p, c, "recorded"][0]["F_thr"], limit_64=L64[(p, c), "recorded", None], voxels_138=SC[p, c, "recorded"][0]["voxels"], voxels_64=int((FIT[p, c, "recorded"].t_scanner ** 2 > L64[(p, c), "recorded", None]).sum())) for p, c in KEYS]).round(3).to_string(index=False))
rows = []
for t in DESIGN:
    f2 = FIT["PD", "WM", t].t_scanner ** 2; lims = {"138 images": SC["PD", "WM", t][0]["F_thr"], "64 images, file order": L64[("PD", "WM"), t, None], **{f"64 images, shuffled order {j + 1}": L64[("PD", "WM"), t, SEED + 1000 * j] for j in range(5)}}
    rows += [dict(TIV=t, smoothness_from=k, peakF=round(f2.max(), 3), limit=round(h, 3), voxels=int((f2 > h).sum())) for k, h in lims.items()]
D64 = pd.DataFrame(rows); print("\\nPD* in WM, by TIV and by the residual images used"); print(D64.to_string(index=False))
fig, ax = plt.subplots(1, 2, figsize=(12, 3.4), layout="constrained"); x = np.arange(4); pk, lm = [[SC[k + ("recorded",)][0][w] for k in Q] for w in ("peakF", "F_thr")]
ax[0].bar(x, pk, color="#0072B2", label="peak F of scanner"); ax[0].scatter(x, lm, marker="_", s=1600, color="k", lw=2); ax[0].plot([], [], "k-", lw=2, label="FWE 0.05 limit"); [ax[0].text(i, 1, f"peak {a:.2f}\\nlimit {b:.2f}", ha="center", color="w", fontsize=8) for i, (a, b) in enumerate(zip(pk, lm))]
ax[0].set(xticks=x, xticklabels=[" ".join(k) for k in Q], ylabel="F", ylim=(0, 42), title="Peak F where the paper finds no voxel"); ax[0].legend(fontsize=7, loc="upper right")
g = D64[D64.TIV == "recorded"]; yy = np.arange(len(g))[::-1]; ax[1].plot(g.limit, yy, "ko", label="limit"); [ax[1].text(v + .008, i, f"{v:.3f}", va="center", fontsize=8) for v, i in zip(g.limit, yy)]
for t, c, ls in (("recorded", "#D55E00", "-"), ("sum", "#009E73", "--")): v = (FIT["PD", "WM", t].t_scanner ** 2).max(); ax[1].axvline(v, color=c, ls=ls, label=f"peak F, {t} TIV: {v:.3f}")
ax[1].set(yticks=yy, yticklabels=g.smoothness_from, xlabel="F (axis cut to show the margin)", title="PD* in WM: a voxel counts when its F is right of the dot"); ax[1].margins(x=.15, y=.1); ax[1].legend(fontsize=7, loc="best"); plt.show()
''')
# 129
sub(129,('mm; people within 5 mm of 0 on every axis:", int((abs(tr).max(1) < 5).sum()))','mm; people within 5 mm of 0 on every axis:", int((abs(tr).max(1) < 5).sum()), "and on each axis:", (abs(tr) < 5).sum(0).tolist())'),
 ('print(f"Total {(time.time() - T0) / 60:.1f} min")','import resource\nprint(f"Total {(time.time() - T0) / 60:.1f} min; peak memory {resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6:.1f} GB")'))
exec(open(__import__('os').environ['TMPDIR']+'/text.py').read()) if __import__('os').path.exists(__import__('os').environ['TMPDIR']+'/text.py') else None
json.dump(nb,open(N,'w'),indent=1,ensure_ascii=False); open(N,'a').write('\n')
E
git show HEAD:entries/callaghan-2014/reproduce_callaghan_2014.ipynb | head -c 300; python3 - <<'E'
P='entries/callaghan-2014/mpm.py'
s=open(P).read()
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
r("  SPM8 estimates roughness from at most 64 residual images; all 138 are used here.\n","  SPM8 estimates roughness from at most 64 residual images; all 138 are used here, and the notebook shows\n  the limits with 64 as well.\n")
r('''            ax.set_title(f"{d} = {mm:+d} mm", fontsize=9)''' if 0 else '''def slices(axes, bg, layers, cuts, legend=True):''','''def outlines(axes, mask, colour, cuts):
    """Draw the edge of a volume over the slices that ``slices`` drew with the same cuts."""
    x, y, z = xyz()
    for ax, (d, mm) in zip(np.ravel(axes), cuts):
        i = {"x": 90 - mm, "y": mm + 126, "z": mm + 72}[d]
        m, h, v = {"x": (mask[i].T, y, z), "y": (mask[:, i].T, x, z), "z": (mask[:, :, i].T, x, y)}[d]
        if m.any():
            ax.contour(h, v, m.astype(float), [0.5], colors=[colour], linewidths=1)


def slices(axes, bg, layers, cuts, legend=True):''')
open(P,'w').write(s)
E
python3 $TMPDIR/edit.py && git diff --stat
cat > $TMPDIR/dev.py <<'E'
import sys,os,json,pickle,time
T=os.environ['TMPDIR']; E='entries/callaghan-2014'
sys.path.insert(0,E)
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
C=json.load(open(E+'/reproduce_callaghan_2014.ipynb'))['cells']; G={'__name__':'x'}; cur=[0,0]
def show():
    for n in plt.get_fignums(): plt.figure(n).savefig(f'{T}/new/{cur[0]}_{cur[1]}.png',bbox_inches='tight',dpi=100); cur[1]+=1
    plt.close('all')
os.makedirs(T+'/new',exist_ok=True); plt.show=show
K=('FLAT','AVG','VOL','Y','KEPT','LEFT_OUT','TIV_SUM','DESIGN','PARAMS','FIT')
def go(i):
    cur[:]=[i,0]; t=time.time(); print(f'\n##### {i}',flush=True); exec(compile(''.join(C[i]['source']),f'cell{i}','exec'),G); print(f'[{time.time()-t:.0f}s]',flush=True)
go(2)
if os.path.exists(T+'/st.pkl'): G.update(pickle.load(open(T+'/st.pkl','rb')))
else: go(3); pickle.dump({k:G[k] for k in K},open(T+'/st.pkl','wb'),protocol=5)
go(4)
for i in map(int,sys.argv[1:]): go(i)
E
cd ~/work/encore-registry/encore-registry/entries/callaghan-2014; time ../../executed/callaghan-2014/.venv/bin/python $TMPDIR/dev.py 12 17 51 57 102 2>&1 | tail -150; ls -la $TMPDIR/st.pkl $TMPDIR/new; df -h $TMPDIR | tail -1
```

```
{
 "cells": [
  {
   "cell_type": "markdown",
   "id": "cell-000",
   "metadata": {},
   "source": [
    "# Age-related differences in quantitative MRI (Callaghan et al. 2014) from OpenNeuro ds005851\n",
    "\n",
    "**Paper.** Callaghan et al. (2014), *Widespread age-related differences in the hu entries/callaghan-2014/mpm.py                      |  13 ++-
 .../callaghan-2014/reproduce_callaghan_2014.ipynb  | 108 +++++++++++++++------
 2 files changed, 90 insertions(+), 31 deletions(-)

##### 2
participants.tsv ee3a14b3e3f3eb8dcba5d135d62c867490a6c3c1
derivatives/atlas-GM_space-MNI_mask.nii.gz SHA256E-s204079--90bdfd48564b11f376ccb0efec20b54fbe7cc9ec2c2210f55ccbee350ed99e19.nii.gz
derivatives/atlas-WM_space-MNI_mask.nii.gz SHA256E-s132885--14247d36bac2ab0384310cd07ee35c7ea5672fc49d838fc6c6a8329e263fc108.nii.gz
derivatives/atlas-MTsat_space-MNI_res-high_desc-mean.nii.gz SHA256E-s8023416--1842369a169143e53ceefc877aaec9433ad616465985b9f1c7858b3dc114fa78.nii.gz
2368 files in the snapshot; 138 participants
[3s]
[... 129 more lines not kept]
```

**Agent**

The state is cached now, so the remaining cells can be tested quickly. I'll use a slimmer cache for one group so both groups fit in memory side by side.

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry/entries/callaghan-2014; PY=../../executed/callaghan-2014/.venv/bin/python
$PY - <<'E'
import pickle,os,sys
sys.path.insert(0,'.')
T=os.environ['TMPDIR']; d=pickle.load(open(T+'/st.pkl','rb')); d['Y']={k:v for k,v in d['Y'].items() if k[0]=='R2s'}; pickle.dump(d,open(T+'/st2.pkl','wb'),protocol=5)
E
sed -i "s#T+'/st.pkl'#T+'/'+os.environ.get('ST','st.pkl')#g" $TMPDIR/dev.py
python3 - <<'E'
import json,os
T=os.environ['TMPDIR']
# cell 28 depends on TAL only plus Y R2s; para and alt come from cells 20 and 17
E
(ST=st2.pkl timeout 900 $PY $TMPDIR/dev.py 20 45 63 84 93 102 17 28 111 114 > $TMPDIR/b.log 2>&1; echo B $? ) &
(ST=st.pkl timeout 900 $PY $TMPDIR/dev.py 14 123 126 129 > $TMPDIR/a.log 2>&1; echo A $?) &
time wait; grep -n "#####\|^\[\|Error" $TMPDIR/a.log $TMPDIR/b.log; sed -n '/##### 126/,$p' $TMPDIR/a.log; sed -n '/##### 102/,/##### 17/p;/##### 111/,$p' $TMPDIR/b.log
```

```
A 1
B 0

real	1m34.994s
user	1m32.216s
sys	0m7.034s
/tmp/claude-1001/a.log:2:##### 2
/tmp/claude-1001/a.log:8:[3s]
/tmp/claude-1001/a.log:10:##### 4
/tmp/claude-1001/a.log:12:[11s]
/tmp/claude-1001/a.log:14:##### 14
/tmp/claude-1001/a.log:21:    cur[:]=[i,0]; t=time.time(); print(f'\n##### {i}',flush=True); exec(compile(''.join(C[i]['source']),f'cell{i}','exec'),G); print(f'[{time.time()-t:.0f}s]',flush=True)
/tmp/claude-1001/a.log:24:NameError: name 'json' is not defined. Did you forget to import 'json'?
/tmp/claude-1001/b.log:2:##### 2
/tmp/claude-1001/b.log:8:[3s]
/tmp/claude-1001/b.log:10:##### 4
/tmp/claude-1001/b.log:12:[11s]
/tmp/claude-1001/b.log:14:##### 20
/tmp/claude-1001/b.log:23:[1s]
/tmp/claude-1001/b.log:25:##### 45
[... 74 more lines not kept]
```

**Agent**

As I suspected, 146 of the 604 voxels the old cell counted as outside AAL are the red nucleus itself, so the correct figure is 458. I'll run the scanner group and look at the new plots.

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry/entries/callaghan-2014; ST=st.pkl ../../executed/callaghan-2014/.venv/bin/python $TMPDIR/dev.py 13 14 123 126 129 > $TMPDIR/a.log 2>&1; sed -n '/##### 126/,$p' $TMPDIR/a.log
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/new/17_0.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/new/45_1.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/new/51_0.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/new/57_0.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/new/63_0.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/new/63_1.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/new/84_0.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/new/102_0.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/new/111_1.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/new/114_0.png"
}
```

```
(Bash completed with no output)
```

Result: no output.

Result: no output.

Result: no output.

Result: no output.

Result: no output.

Result: no output.

Result: no output.

Result: no output.

Result: no output.

Result: no output.

**Agent calls Bash**

```bash
tail -30 $TMPDIR/a.log; date -u
```

```
##### 2
participants.tsv ee3a14b3e3f3eb8dcba5d135d62c867490a6c3c1
derivatives/atlas-GM_space-MNI_mask.nii.gz SHA256E-s204079--90bdfd48564b11f376ccb0efec20b54fbe7cc9ec2c2210f55ccbee350ed99e19.nii.gz
derivatives/atlas-WM_space-MNI_mask.nii.gz SHA256E-s132885--14247d36bac2ab0384310cd07ee35c7ea5672fc49d838fc6c6a8329e263fc108.nii.gz
derivatives/atlas-MTsat_space-MNI_res-high_desc-mean.nii.gz SHA256E-s8023416--1842369a169143e53ceefc877aaec9433ad616465985b9f1c7858b3dc114fa78.nii.gz
2368 files in the snapshot; 138 participants
[3s]

##### 4
{'JHU': {'genu': 8851, 'body': 13711, 'splenium': 12729, 'CST_L': 7400, 'CST_R': 7394, 'stem_L': 1370, 'stem_R': 1362, 'OR_L': 3978, 'OR_R': 3972, 'SOF_L': 507, 'SOF_R': 507}, 'Juelich+MT': {'genu': 1675, 'splenium': 2220, 'body': 2485, 'CST_R': 26846, 'CST_L': 28884, 'OR_R': 31593, 'OR_L': 32828, 'SOF_R': 1349, 'SOF_L': 1602}, 'Juelich+JHU': {'genu': 8851, 'body': 13711, 'splenium': 12729, 'CST_R': 26846, 'CST_L': 28884, 'OR_R': 31593, 'OR_L': 32828, 'SOF_R': 1349, 'SOF_L': 1602}}
[10s]

##### 13
Voxel with higher probability, on average over the subjects in the study, to be white matter than frey matter or CSF and with a priori probability higher than .2 to be GM.
Traceback (most recent call last):
  File "/tmp/claude-1001/dev.py", line 17, in <module>
    for i in map(int,sys.argv[1:]): go(i)
                                    ~~^^^
  File "/tmp/claude-1001/dev.py", line 12, in go
    cur[:]=[i,0]; t=time.time(); print(f'\n##### {i}',flush=True); exec(compile(''.join(C[i]['source']),f'cell{i}','exec'),G); print(f'[{time.time()-t:.0f}s]',flush=True)
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry/entries/callaghan-2014; sed -i "s/G={'__name__':'x'}/G={'__name__':'x','json':json}/" $TMPDIR/dev.py
python3 - <<'E'
import os
p=os.environ['TMPDIR']+'/edit.py'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
r('"Precentral gyrus": np.mean','"Precentral\\\\ngyrus": np.mean'.replace('\\\\\\\\','\\\\'))
r('''for a in ax: [a.axvline(q, color="w", ls=":", lw=1) for q in (-15, 15)]
fig.suptitle("Where R2*''','''for a in ax: [a.axvline(q, color="w", ls=":", lw=1) for q in (-15, 15)]
for a, xl, yl in zip(ax, ((-50, 50), (-50, 50), (-50, 50), (-60, 60)), ((-75, 50), (-75, 50), (-40, 75), (-75, 50))): a.set(xlim=xl, ylim=yl)
fig.suptitle("Where R2*''')
r('within 15 mm", fontsize=9)\n        ax[k].set(xlim','within 15 mm", fontsize=8)\n        ax[k].set(xlim')
open(p,'w').write(s)
E
python3 $TMPDIR/edit.py
(ST=st2.pkl ../../executed/callaghan-2014/.venv/bin/python $TMPDIR/dev.py 20 45 57 84 > $TMPDIR/b2.log 2>&1; echo B $?) &
(ST=st.pkl ../../executed/callaghan-2014/.venv/bin/python $TMPDIR/dev.py 14 123 126 129 > $TMPDIR/a.log 2>&1; echo A $?) &
wait; sed -n '/##### 126/,$p' $TMPDIR/a.log
```

```
B 0
A 0
##### 126
     TIV                         MT GM                         PD WM                         R1 WM                        VBM GM              outcome
recorded 0 (peak F 29.55, limit 30.60) 1 (peak F 28.22, limit 28.21) 0 (peak F 23.05, limit 25.94) 0 (peak F 16.89, limit 25.69) partially_reproduced
     sum 0 (peak F 29.62, limit 30.60) 0 (peak F 28.17, limit 28.21) 0 (peak F 23.09, limit 25.94) 0 (peak F 17.08, limit 25.69)           reproduced
-> the readings differ: {'partially_reproduced': np.int64(1), 'reproduced': np.int64(1)}
PD* in WM: peak F 28.222, limit 28.210 at MNI [(18, -25, 46)]

F limit of scanner from all 138 residual images and from 64 in file order (recorded TIV)
map mask  peakF  limit_138  limit_64  voxels_138  voxels_64
 MT   GM 29.552     30.603    30.380           0          0
 MT   WM 36.485     26.653    26.540         326        340
 R1   GM 55.529     30.162    29.875         112        118
 R1   WM 23.052     25.944    25.830           0          0
R2s   GM 31.498     30.210    29.832           2          2
R2s   WM 24.997     26.634    26.485           0          0
 PD   GM 33.321     29.802    29.545          28         35
 PD   WM 28.222     28.210    28.092           1          1
VBM   GM 16.887     25.695    25.735           0          0
[... 34 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/new/126_0.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/new/57_0.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/new/45_1.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; grep -n -i "corpus callosum\|genu" paper/*.txt | cut -c1-900; ls attempts | wc -l; for f in attempts/*.yaml; do c=$(grep -c "^  reviewed:" $f); [ "$c" -ge 2 ] && echo $f; done | tail -3; cat docs/agents/author-revise-2.md 2>/dev/null | head -60
```

Result: not kept, because it reads the paper's text.

**Agent**

Plots now show what they should. I'll tidy the labels on the margin plot, then write the text corrections to the notebook and the record from a single source so they can't drift apart.

**Agent calls Bash**

```bash
cat > $TMPDIR/pairs.py <<'E'
# (cell index, claim or None, [(old, new)]): applied to the conclusion cell and to the record's notes alike
PAIRS=[
(18,'all-aal-areas-affected',[("and vermis 10 is missed as well.","and vermis 10 is missed as well, whether its GM-masked voxels or all its tested voxels are counted.")]),
(34,'table1-r2s-peran',[("The outline of the red nucleus does not explain that gap. Moved","No outline tried explains that gap, and it remains open, since the WFU toolbox's own outline could not be tried. Moved")]),
(58,'fig6-r2s-decrease',[("neither outline of the callosum has a voxel with a decrease.","neither outline of the callosum has a voxel with a decrease. The paper does report decreases in the callosum, so this counts against the assumption for this claim.")]),
(85,'genu-not-splenium',[("A cut at 20 mm already includes some under both outlines.","A cut at 20 mm already includes some under both outlines and would give not reproduced. The limit of 15 mm was set after these results were seen, and the first significant voxels lie just beyond it, at 16 mm for MT and 17 mm for R1.")]),
(88,'fig9-r1-decrease',[("72.1 and 66.6% of the JHU optic radiation and 23.0% of the genu are significant,","Of their voxels in the GM or WM mask, 72.1 and 66.6% of the JHU optic radiation and 23.0% of the genu are significant,")]),
(112,'demyelination-with-iron-only-red-nucleus',[("They lie mostly in the inferior temporal, calcarine and lingual cortex, the right caudate and the cerebellum.","Of these, 921 lie in the occipital lobe, 458 outside the AAL areas, 438 in the temporal lobe, 348 in the basal ganglia and thalamus, 331 in the cerebellum and 112 in the parietal lobe.")]),
(127,'scanner-no-effect-maps',[("With intracranial volume summed from the tissue maps it has none (peak 28.17) and the claim would be reproduced, so this outcome rests on a margin of 0.012 in F. Question for the paper's authors. Is the TIV of participants.tsv the regressor of the paper's model?",
 "Without that voxel the claim would be reproduced, so the outcome rests on a margin of 0.012 in F, and two choices can move it. The first is intracranial volume. Summed from the tissue maps, it gives a peak of 28.174 and no voxel. The second is the smoothness estimate that sets the limit. It uses all 138 residual images here, where SPM8 takes at most 64. With 64 images in the order of participants.tsv the limit is 28.092, and the voxel is significant with either volume. With the people in five shuffled orders the limit runs from 28.124 to 28.295, and with the recorded volume the voxel is significant in three of the five. The other three analyses have no voxel with 64 images in file order either. Question for the paper's authors. Is the TIV of participants.tsv the regressor of the paper's model, and in what order were the people entered?")]),
(130,'head-position-related-to-age',[("Measuring from the centre of the brain gives the same.","Measuring from the centre of the brain gives the same. In a third variant, the scanner's origin expressed in the head, y is not related to age either (p = 0.13), and the outcome is the same."),
 ("but the translations are spread widely (SD 7.1 mm in y and 12.7 mm in z) and none is near 0, so the origins were not moved to the anterior commissure by hand. Such a move would change y and z and not the rotation.",
  "but nobody has a translation within 5 mm of 0 on all three axes, and y is at least 13.4 mm in everyone. Origins moved to the anterior commissure by hand would put all three near 0, so this was not done. Such a move would change y and z and not the rotation.")]),
]
E
cat > $TMPDIR/text.py <<'E'
G_={}; exec(open(__import__('os').environ['TMPDIR']+'/pairs.py').read(),G_)
for i,_,p in G_['PAIRS']: sub(i,*p)
sub(29,("The red nucleus label lies on the bright nucleus of this cohort's R2* map, and the two ways of placing the labels in MNI space nearly coincide.",
"The red nucleus label lies on the bright nucleus of this cohort's R2* map, and the two ways of placing it in MNI space nearly coincide. The substantia nigra label fits less well. At z = -9 mm it is a small patch to the side of the bright tissue, and the other transform places it nearer the midline and further forward. At z = -12 mm the brightest tissue lies in front of it. Its values depend little on this, 24.55 and 24.16 per second as used and 25.35 and 24.56 with the other transform."))
sub(5,("- The red nucleus and substantia nigra are FSL's","- The smoothness behind each threshold is estimated from all 138 residual images, where SPM8 takes at most 64. `scanner-no-effect-maps`, whose outcome has the smallest margin, shows the limits with 64.\n- The red nucleus and substantia nigra are FSL's"))
sub(131,("they lie on the matching structures of this cohort's R2* map, but were not compared with the WFU toolbox's file.","on this cohort's R2* map the red nucleus label lies on the nucleus, while the substantia nigra label lies partly beside the brightest tissue. Neither was compared with the WFU toolbox's file."),
("with the roughness of the residuals taken from all 138 people.","with the roughness of the residuals taken from all 138 people where SPM8 takes at most 64."))
E
python3 - <<'E'
import os
p=os.environ['TMPDIR']+'/edit.py'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
r('[ax[1].text(v + .008, i, f"{v:.3f}", va="center", fontsize=8)','[ax[1].text(v, i + .15, f"{v:.3f}", ha="center", va="bottom", fontsize=8)')
r('ax[1].margins(x=.15, y=.1); ax[1].legend(fontsize=7, loc="best")','ax[1].set(xlim=(28.06, 28.42), ylim=(-.5, 6.7)); ax[1].legend(fontsize=7, loc="lower right")')
open(p,'w').write(s)
E
python3 $TMPDIR/edit.py
sed -i 's/^  runtime_minutes: 6/  runtime_minutes: 9/' entries/callaghan-2014/entry.yaml
sed -i 's/It takes about six minutes and 8 GB of memory\./It takes about nine minutes and 9 GB of memory./' entries/callaghan-2014/README.md
git diff entries/callaghan-2014/entry.yaml entries/callaghan-2014/README.md | grep '^[+-]'
python3 -c "import ruamel.yaml" ; python3 -c "
import yaml,difflib
s=open('attempts/callaghan-2014-01.yaml').read(); d=yaml.safe_load(s)
for w in (95,100,105): 
  o=yaml.safe_dump(d,sort_keys=False,width=w,allow_unicode=True); print(w,sum(1 for l in difflib.unified_diff(s.splitlines(),o.splitlines(),n=0)))"
python3 tools/entry.py check entries/callaghan-2014; date -u
```

```
--- a/entries/callaghan-2014/README.md
+++ b/entries/callaghan-2014/README.md
-- `reproduce_callaghan_2014.ipynb`: the analysis. It takes about six minutes and 8 GB of memory.
+- `reproduce_callaghan_2014.ipynb`: the analysis. It takes about nine minutes and 9 GB of memory.
--- a/entries/callaghan-2014/entry.yaml
+++ b/entries/callaghan-2014/entry.yaml
-  runtime_minutes: 6
+  runtime_minutes: 9
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import ruamel.yaml
ModuleNotFoundError: No module named 'ruamel'
95 1206
100 436
105 1223
0 error(s)
Sat Jan  2 12:35:40 UTC 2027
```

**Agent**

Now the full clean run (about 9 minutes, and it can't be split), with the record written in parallel.

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; python tools/entry.py all entries/callaghan-2014 2>&1 | tail -15; date -u
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; ls transcripts/callaghan-2014; git log -1 --format='%ad %B' ; cat > $TMPDIR/rec.py <<'E'
import yaml,os,subprocess
R='attempts/callaghan-2014-01.yaml'; d=yaml.safe_load(subprocess.check_output(['git','show','HEAD:'+R]))
G={}; exec(open(os.environ['TMPDIR']+'/pairs.py').read(),G)
O={o['claim']:o for o in d['outcomes']}
for _,c,p in G['PAIRS']:
    for a,b in p:
        n=O[c]['notes']; assert n.count(a)==1,(c,a); O[c]['notes']=n.replace(a,b)
def dev(a,b,want):
    k=0
    for o in d['outcomes']:
        for i,x in enumerate(o.get('deviations',[])):
            if a in x: o['deviations'][i]=x.replace(a,b); k+=1
    assert k==want,(k,a)
dev("The labels lie on the matching structures of this cohort's mean R2* map. They were not compared with the WFU file.","On this cohort's mean R2* map the red nucleus label lies on the nucleus, while the substantia nigra label lies partly beside the brightest tissue. Neither was compared with the WFU file.",7)
RATE="the rates near the midline are the closer to the paper's for the splenium and for the JHU genu. They are not for the genu drawn on the mean MT map, whose rate is 0.00212 within 5 mm and comes within tolerance only when cut at 30 mm, 0.00209 (mt-genu-faster-than-splenium)."
dev("the rates found near the midline are the closer to the paper's (mt-genu-faster-than-splenium).",RATE,2)
dev("The paper places the splenium next to its comparison of rates, and","The paper reports R2* decreases in the callosum and none is found within 15 mm, which counts against this for the present claim. In its favour, the paper places the splenium next to its comparison of rates, and",1)
O['scanner-no-effect-maps']['deviations'].append("Assumed that the limit follows from the smoothness of all 138 residual images. SPM8 takes at most 64, evenly spaced in the order in which the people were entered, and the paper does not give that order. The limits from 64 images are shown, in file order and in five orders shuffled with the claim's seeds. The outcome itself rests on no random draw.")
F=d['findings']
def fs(i,a,b): assert F[i]['statement'].count(a)==1,a; F[i]['statement']=F[i]['statement'].replace(a,b)
fs(0,"The five findings of the paper on the cord cannot be tested.","The five findings of the paper on the cord cannot be tested. Snapshot 1.0.0 differs from 1.0.1 only in CHANGES, dataset_description.json and README.md, as this cell and the sanity cell show.")
fs(8,"The paper does not say how total intracranial volume was obtained. Whether PD* in white matter has a voxel that differs between scanners depends on it, by a margin of 0.012 in F. Question for the authors. Is the TIV of participants.tsv the regressor of the paper's model?",
 "The paper does not say how total intracranial volume was obtained, nor in what order the people were entered in the model, which decides the 64 residual images SPM8 takes for its smoothness estimate. Whether PD* in white matter has a voxel that differs between scanners depends on both, by a margin of 0.012 in F. The limit is 28.210 with all 138 images and 28.092 to 28.295 with 64, against a peak of 28.222 with the recorded volume and 28.174 with the summed one. Questions for the authors. Is the TIV of participants.tsv the regressor of the paper's model, and in what order were the people entered?")
v=d['verifications'][0]; v['reviewed']+=" The cell numbers in its reasons are those of that first notebook and do not match the present one."
ALL="I agree with all 42 outcomes."
SN="The red nucleus and substantia nigra labels \"lie on the matching structures\". The plot in cell 28 supports this for the red nucleus. For the substantia nigra it is overstated."
SNR="Reworded the deviation on the labels. The red nucleus label lies on the nucleus and the substantia nigra label partly beside the brightest tissue."
THIN="The single-voxel rows are thinned without saying so, and the largest values are missing."
THR="The plot now says that the single voxels are thinned and includes the 20 largest."
Q={
'all-aal-areas-affected':('Cell 18: "vermis 10 is missed as well". Cell 17 tests this in GM-masked voxels only, not for reading (b), GM or WM. In the plot the areas are numbered, not named, so the missing Vermis_1_2 cannot be found.',
 "Cell 17 now tests the other resampling under reading (b) too, and vermis 10 is missed there as well. The plot names every area and marks Vermis_1_2."),
'table1-r2s-peran':("The red nucleus gap is unexplained. The WFU outline could still differ, but partial would stand unless the other misses also changed. "+SN,
 "The notes now say that no outline tried explains the gap and that it remains open. "+SNR+" Cell 29 no longer says that the two transforms coincide for the substantia nigra."),
'table1-r2s-ordidge':(SN,SNR+" Cell 29 gives the values under both transforms, which differ little."),
'table1-r2s-lower-than-literature':(SN,SNR),'fig4-r2s-increase-deep-nuclei':(SN,SNR),'fig10a-pd-decrease':(SN,SNR),
'fig4-r2s-increase-cortex':("There is no chart of the motor cortex share against the lobes.","Added the chart."),
'r2s-increase-rate-range':(THIN+" In cell 51 the plot ends near 0.40, while the printed maximum is 0.4352.",THR+" "+SNR),
'mt-decrease-rate-range':(THIN,THR),'r1-decrease-rate-range':(THIN,THR),
'fig6-r2s-decrease':("The assumption is acceptable, but weaker. The paper itself reports R2* decreases in the callosum, and there are none within 15 mm of the midline (cell 57). This counts against the assumption for this claim. The callosum, the 15 mm limit and the corticospinal tract are not drawn, though they decide the outcome.",
 "The notes and the deviation now say that the absence within 15 mm counts against the assumption. The argument from the rates is corrected, since it does not hold for the genu drawn on the mean MT map. The plot now draws the callosum, the 15 mm limit and the corticospinal tract, and marks the decreases inside them."),
'fig7-mt-decrease-white-matter':("Every fig7 reading now gives partial (cell 63). There is no chart of the share by lobe, which is the part that fails. The tracts are not outlined.",
 "Added a chart of the share and count by lobe for both readings of the lobes, and outlined the tracts on the map."),
'mt-genu-faster-than-splenium':('"The rates found near the midline are the closer to the paper\'s" is true for the splenium, and for the JHU genu. It is false for the genu drawn on the MT map. Its rate is 0.00212 at 5 mm but 0.00209 at 30 mm, the only cut within tolerance of 0.0019 (cell 81).',
 "No change to this claim. The sentence is corrected in the two claims that used it, fig6-r2s-decrease and genu-not-splenium."),
'genu-not-splenium':("I now accept `reproduced`, conditional on the assumption. It is reasonable, with a reservation. Both outlines agree at 5, 10 and 15 mm (cell 84). However, the 15 mm limit was set after the results were seen, and the first significant voxels lie at 16 mm (MT) and 17 mm (R1). At 20 mm both outlines give `not_reproduced`. In the plot, significant voxels inside the JHU splenium cannot be told from those outside it, and that is the deciding point.",
 "The notes now state the reservation in full. The argument from the rates is limited to the splenium and the JHU genu. The plot is enlarged and gives decreases inside the splenium, inside the genu and elsewhere their own colours, with the counts within 15 mm."),
'fig9-r1-decrease':('Cell 87 prints "percent of each structure\'s tested voxels", but the code divides by the masked voxels. Cell 88 does not repeat the label.',
 "The label now says voxels in the GM or WM mask, and so does the conclusion. The numbers are unchanged."),
'suppfig4-pd-grey-matter':("The increases (at most 0.72%) are practically invisible on an axis reaching 95%. They need their own panel.","The increases now have their own panel with the paper's bound of 1.2%."),
'demyelination-with-iron-only-red-nucleus':("The other voxels \"lie mostly in\" the named areas. Of the ten areas printed, the named ones hold 1449 of 2759 voxels (53%). Another 604 lie outside AAL, which is not mentioned (cell 111). There is no chart of where the 2759 voxels outside the red nucleus lie. "+SN,
 "The conclusion now gives the counts by lobe and structure, which add up to 2759 in the cell, and a chart shows them. The 604 voxels printed as outside AAL included the 146 of the red nucleus, which the cell did not say. Without them 458 lie outside AAL, and the cell now prints both. "+SNR),
'hippocampus-no-r2s-increase':("The outcome is now `not_reproduced`, which is what the criterion gives. One WM-mask voxel has t 6.18 against a limit of 4.98 (cell 114). In the plot, the last GM bar crosses the GM limit line, although the highest GM t is 5.23 and the limit is 5.33. This is an effect of bin width.",
 "The bins now start at each mask's limit, so that no bar crosses it."),
'scanner-no-effect-maps':("The recorded TIV is the better supported regressor. The outcome rests on a margin of 0.012 in F, which the record attributes only to the TIV. The limit also depends on the smoothness estimate. That uses all 138 residual images, where SPM8 uses at most 64. The PD* WM excess of 0.012 cannot be seen in the plot, and the plot does not give the number.",
 "Added the limits from 64 residual images. In the order of participants.tsv the PD* WM limit is 28.092 and the voxel is significant with either intracranial volume, so SPM8's own setting supports the outcome. In five shuffled orders the limit runs from 28.124 to 28.295 and, with the recorded volume, two of the five leave no voxel. The notes, a deviation and finding 9 now state this dependence. The plot prints the numbers and has a panel for the margin. No change of outcome is proposed."),
'head-position-related-to-age':('"The translations are spread widely and none is near 0". Cell 129 shows only that nobody is within 5 mm of 0 on all three axes at once. Only y stays away from 0 (minimum 13.4 mm). "Measuring from the centre of the brain gives the same." This is true, but the third variant is left out. With the scanner origin expressed in the head, y is not related to age either (p = 0.13, cell 129). The outcome does not change.',
 "Both sentences are corrected. The notes now say that nobody is within 5 mm of 0 on all three axes and that y is at least 13.4 mm in everyone, and give the third variant."),
}
CORD=("The notes say what the README of the dataset states about raw data. No notebook output prints it. I confirmed it in round 1.","The cell on the spinal cord now prints the README's sentence, and the same check of file names for snapshot 1.0.0.")
res=[]
for r in v['results']:
    c=r['claim']; o=O[c]['outcome']; a,b=Q.get(c,(None,None))
    if c.startswith('spinal-cord'): a,b=CORD
    res.append(dict(claim=c,agrees=True,outcome=o,reason=ALL+(' '+a if a else ''),response=b or 'No change.'))
assert set(Q)<={r['claim'] for r in res} and len(res)==42
d['verifications'].append(dict(date='2027-01-02',kind='agent',by=v['by'],reviewed="The full executed notebook after the first revision, the helper module, the claims file, the README and this record. The verifier compared the outcomes, the conclusions and the summary with the printed outputs, opened all 40 plots, and reviewed the severity of the findings. No finding is rated critical, and it saw none that should be. It reported no place where the claims file misreads the paper. It did not have the protocol text or the paper's figures.",results=res))
s=yaml.safe_dump(d,sort_keys=False,width=100,allow_unicode=True); open(R+'.tmp','w').write(s); os.replace(R+'.tmp',R)
E
python3 $TMPDIR/rec.py && git diff --stat && grep -n "—\|rather" attempts/callaghan-2014-01.yaml entries/callaghan-2014/{README.md,mpm.py,reproduce_callaghan_2014.ipynb}
```

```
Installed kernelspec registry-callaghan-2014 in executed/callaghan-2014/.venv/share/jupyter/kernels/registry-callaghan-2014
0 error(s)
pass  reproduce_callaghan_2014.ipynb  (465 s)
Sat Jan  2 12:43:56 UTC 2027
```

```
Exit code 1
author-report.md
author-revise-1-report.md
author-revise-1.md
author.md
claims-check-report.md
claims-check.md
claims-report.md
claims.md
verifier-1-report.md
verifier-1.md
verifier-2-report.md
verifier-2.md
Sat Jan 2 12:01:38 2027 +0000 Agent run on callaghan-2014: verifier-2 (success)

Run: https://github.com/encorescience/encore-registry/actions/runs/53291044816

Account: unverified

 attempts/callaghan-2014-01.yaml                    | 744 +++++++++++++++------
[... 5 more lines not kept]
```

**Agent**

Clean run passed in 465 s. Now I'll diff all printed outputs against the previous executed copy, check the conclusions against the record, and look at the final versions of the plots.

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; sed -i 's/reviewed="The full executed notebook after the first revision, /reviewed="The full executed notebook after the first revision, in GitHub Actions run 53291044816, with /' $TMPDIR/rec.py; python3 $TMPDIR/rec.py
python3 - <<'E'
import json,os,difflib,base64,yaml
T=os.environ['TMPDIR']
nb=json.load(open('executed/callaghan-2014/reproduce_callaghan_2014.ipynb'))['cells']
os.makedirs(T+'/fin',exist_ok=True); L=[]
for i,c in enumerate(nb):
    s=f"\n##### CELL {i} {c['cell_type']} {c['metadata'].get('tags')}\n"+''.join(c['source']); 
    for k,o in enumerate(c.get('outputs',[])):
        if 'text' in o: s+='\n--- OUT\n'+''.join(o['text'])
        elif 'data' in o:
            s+='\n--- DATA'
            if 'image/png' in o['data']: open(f'{T}/fin/{i}_{k}.png','wb').write(base64.b64decode(o['data']['image/png']))
        if o.get('output_type')=='error' or o.get('name')=='stderr': print('!!',i,o)
    L.append(s)
def outs(t): 
    r=[];on=False
    for l in t.split('\n'):
        if l.startswith('--- OUT'): on=True;continue
        if l.startswith(('--- DATA','##### CELL')): on=False;continue
        if on and l.strip(): r.append(l)
    return r
a=outs(open(T+'/nb.txt').read()); b=outs('\n'.join(L))
for l in difflib.unified_diff(a,b,n=0,lineterm=''): print(l[:330])
d=yaml.safe_load(open('attempts/callaghan-2014-01.yaml'))
res={}
import re
cur=None
for c in nb:
    s=''.join(c['source'])
    if c['cell_type']=='markdown' and s.startswith('## '): cur=s.split('\n')[0][3:].strip()
    if s.startswith('**Result'): res[cur]=s.split('**',2)[2].strip()
for o in d['outcomes']:
    if o['claim'] in res and not o['notes'].startswith(res[o['claim']]): print('MISMATCH',o['claim'])
print(len(res),[ (r['claim']) for r in d['verifications'][1]['results'] if r['agrees'] is not True])
E
python tools/entry.py check entries/callaghan-2014; ls tools | grep -i claims; git status --short | grep -v '^??'
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/new/75_0.png"
}
```

```
--- 
+++ 
@@ -6 +6 @@
-4.6 min
+4.4 min
@@ -42,0 +43,2 @@
+The dataset's README on raw data: ['Note that there is NO raw data provided (for ethical reasons).']
+Snapshot 1.0.0: files with such a name [] | files whose content or presence differs from 1.0.1: ['CHANGES', 'README.md', 'dataset_description.json']
@@ -60 +62 @@
-Areas without a significant GM voxel under the other resampling: ['Vermis_1_2', 'Vermis_10']
+Areas without a significant voxel under the other resampling: {'(a) GM-masked': ['Vermis_1_2', 'Vermis_10'], '(b) GM or WM mask': ['Vermis_1_2', 'Vermis_10']}
@@ -282,0 +285 @@
+R2* decrease voxels drawn: JHU callosum within 15 mm 0 and beyond 149 | Juelich corticospinal tract 35
@@ -468,3 +471,3 @@
-JHU percent of each structure's tested voxels: {'genu': np.float64(23.0), 'body': np.float64(18.4), 'splenium': np.float64(3.4), 'CST_L': np.float64(0.0), 'CST_R': np.float64(0.0), 'stem_L': np.float64(0.0), 'stem_R': np.float64(0.0), 'OR_L': np.float64(72.1), 'OR_R': np.float64(66.6), 'SOF_L': np.float64(3.4), 'SOF_R': np.floa
-Juelich+MT percent of each structure's tested voxels: {'genu': np.float64(3.8), 'splenium': np.float64(1.8), 'body': np.float64(5.5), 'CST_R': np.float64(0.9), 'CST_L': np.float64(0.3), 'OR_R': np.float64(7.1), 'OR_L': np.float64(8.6), 'SOF_R': np.float64(11.3), 'SOF_L': np.float64(18.2)}
-Juelich+JHU percent of each structure's tested voxels: {'genu': np.float64(23.0), 'body': np.float64(18.4), 'splenium': np.float64(3.4), 'CST_R': np.float64(0.9), 'CST_L': np.float64(0.3), 'OR_R': np.float64(7.1), 'OR_L': np.float64(8.6), 'SOF_R': np.float64(11.3), 'SOF_L': np.float64(18.2)}
+JHU percent of each structure's voxels in the GM or WM mask: {'genu': np.float64(23.0), 'body': np.float64(18.4), 'splenium': np.float64(3.4), 'CST_L': np.float64(0.0), 'CST_R': np.float64(0.0), 'stem_L': np.float64(0.0), 'stem_R': np.float64(0.0), 'OR_L': np.float64(72.1), 'OR_R': np.float64(66.6), 'SOF_L': np.float64(3.4), 'S
+Juelich+MT percent of each struc
[... 47 more lines not kept]
```

```
File does not exist. Note: your current working directory is
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; sed -n 596,632p tools/entry.py; ls $TMPDIR/fin | tr '\n' ' '
```

```
def file_hash(path: Path) -> str:
    import hashlib
    return hashlib.sha256(path.read_bytes()).hexdigest()


def entry_hash(entry_dir: Path) -> str:
    """A hash of everything a run of the entry's notebooks reads from the repository: every file of the entry (its
    notebooks, helpers, lock and entry.yaml, which names the Python and the dataset versions), the packages `run`
    adds, and RUN_VERSION. Two runs from the same hash execute the same code on the same data versions."""
    import hashlib
    h = hashlib.sha256(f"run {RUN_VERSION}; harness {' '.join(HARNESS)}; python {python_of(entry_dir)}\n".encode())
    for path in sorted(p for p in entry_dir.rglob("*") if p.is_file()):
        rel = path.relative_to(entry_dir)
        if any(part in ("__pycache__", ".ipynb_checkpoints", ".venv") or part.endswith(".pyc") for part in rel.parts):
            continue
        h.update(f"{rel.as_posix()}\0{file_hash(path)}\n".encode())
    return h.hexdigest()


def reusable(entry_dir: Path, output_dir: Path, max_minutes: float) -> dict | None:
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/fin; ../../../home/runner/x 2>/dev/null; ~/work/encore-registry/encore-registry/executed/callaghan-2014/.venv/bin/python - <<'E'
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, glob,re
def m(pre,out):
    fs=[sorted(glob.glob(f'{p}_*.png')) for p in pre]; fs=[f for g in fs for f in g]; ims=[plt.imread(f) for f in fs]
    fig,ax=plt.subplots(len(ims),1,figsize=(13,sum(i.shape[0]/i.shape[1]*13 for i in ims)),height_ratios=[i.shape[0]/i.shape[1] for i in ims])
    for a,i,f in zip(ax,ims,fs): a.imshow(i); a.axis('off'); a.set_title(f,fontsize=7)
    fig.tight_layout(); fig.savefig(out,dpi=90)
m([75,90,126],'m1.png'); m([84,57],'m2.png')
E
```

```
Shell cwd was reset to
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fin/m1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fin/m2.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fin/17_4.png"
}
```

Result: no output.

**Agent**

All plots are readable and agree with the printed numbers. I'll put the measured cost in the README and do the final clean run.

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; sed -i 's/about nine minutes and 9 GB of memory/about eight minutes and up to 12 GB of memory/' entries/callaghan-2014/README.md; sed -i 's/runtime_minutes: 9/runtime_minutes: 8/' entries/callaghan-2014/entry.yaml
cp executed/callaghan-2014/reproduce_callaghan_2014.ipynb $TMPDIR/prev.ipynb
python tools/entry.py all entries/callaghan-2014 2>&1 | tail -4
python3 - <<'E'
import json,os,difflib
def t(p): return [l for c in json.load(open(p))['cells'] for o in c.get('outputs',[]) for l in ''.join(o.get('text',[])).split('\n') if l.strip()]
print('\n'.join(l[:200] for l in difflib.unified_diff(t(os.environ['TMPDIR']+'/prev.ipynb'),t('executed/callaghan-2014/reproduce_callaghan_2014.ipynb'),n=0,lineterm='')))
E
python tools/entry.py check entries/callaghan-2014; rm -f $TMPDIR/st.pkl $TMPDIR/st2.pkl $TMPDIR/prev.ipynb; git status --short | grep -v '^??'; date -u
```

```
Installed kernelspec registry-callaghan-2014 in executed/callaghan-2014/.venv/share/jupyter/kernels/registry-callaghan-2014
0 error(s)
pass  reproduce_callaghan_2014.ipynb  (477 s)
--- 
+++ 
@@ -6 +6 @@
-4.4 min
+4.6 min
@@ -693 +693 @@
-Total 7.6 min; peak memory 11.9 GB
+Total 7.8 min; peak memory 11.5 GB
0 error(s)
 M attempts/callaghan-2014-01.yaml
 M entries/callaghan-2014/README.md
 M entries/callaghan-2014/entry.yaml
 M entries/callaghan-2014/mpm.py
 M entries/callaghan-2014/reproduce_callaghan_2014.ipynb
Sat Jan  2 12:53:11 UTC 2027
```

**Agent**

# Round 2 revision of `callaghan-2014-01`

## Outcomes
**No outcome changed, and no change is proposed.** The record stays at 26 reproduced, 8 partially reproduced, 3 not reproduced and 5 blocked. The verifier agreed with all 42 and rated no finding `critical`. The entry passes its checks and a clean run (477 s). Every number printed before is the same, apart from the corrected count below.

## The open question: `scanner-no-effect-maps`
The outcome rests on one PD* white matter voxel, with F = 28.222 against a limit of 28.210. The verifier pointed out that the limit also depends on how many residual images set the smoothness; SPM8 uses at most 64, and we use all 138.

| Residual images used | Limit | Voxel significant? |
|---|---|---|
| All 138 | 28.210 | Yes with the recorded brain volume, no with the summed one |
| 64, file order (SPM8's rule) | 28.092 | Yes with either volume |
| 64, five shuffled orders | 28.124 to 28.295 | Yes in 3 of 5 with the recorded volume |

SPM8's own rule, applied in file order, therefore supports the partial outcome. The paper does not give the order of people, so this is now stated as an assumption and added to finding 9 as a question for the authors.

## Corrected
- **Red nucleus claim:** the old cell counted 604 voxels outside the AAL atlas, and the verifier repeated that figure. It included the 146 voxels of the red nucleus itself, so the right number is 458. The notes now give counts by lobe and structure.
- **Callosum assumption:** the argument from the rates is limited to where it holds. The notes for `fig6-r2s-decrease` and `genu-not-splenium` now state the evidence against the assumption.
- **Other wording:** I corrected the text on the substantia nigra label, head position, vermis 10 and one mislabelled percentage.
- **Run cost:** the README said six minutes and 8 GB. Measured, it is about eight minutes and up to 12 GB, close to the protocol's 12 GB limit.

## Added
- **Plots:** I redrew or added every plot the verifier listed and looked at each one.
- **Spinal cord finding:** its cell now prints the README's sentence on raw data and the same check for snapshot 1.0.0.
- **Record:** round 2 is entered for all 42 claims. A note says that round 1's cell numbers refer to the first notebook.

## Not done
- **WFU atlas comparison:** no pinned public copy was found earlier, so the red nucleus gap in Table 1 stays unexplained.
- **Callosum extent:** only the paper's authors can settle how far from the midline it was taken.
- **Reader question:** none was added, because the verifier found no misreading in the claims file.
- **Protocol text and figures:** the verifier again lacked `docs/protocol.md` and the paper's figures. I can't supply either from this run.

## End of run

50 turns, 31 minutes, $3.54 at API prices, result: success.
