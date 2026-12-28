# widge-2019 · author-revise-2 · run 51993843865

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; ls -la entries/widge-2019 transcripts/widge-2019 paper questions attempts 2>/dev/null | head -80; cat transcripts/widge-2019/verifier-2-report.md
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

```
Sat Dec 26 19:13:47 UTC 2026
LICENSE
LICENSE-data
README.md
attempts
bunfig.toml
claims
docs
entries
executed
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
[... 175 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la entries/widge-2019 transcripts/widge-2019 paper executed executed/widge-2019 questions/widge* claims/widge*; cat attempts/widge-2019-01.yaml
```

```
<persisted-output>
Output too large (98.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e8c97a20-0a3d-4930-ae80-626f9f9b921f/tool-results/b382o43k5.txt

Preview (first 2KB):
ls: cannot access 'questions/widge*': No such file or directory
-rw-r--r-- 1 runner runner 62416 Dec 26 19:01 claims/widge-2019.yaml

entries/widge-2019:
total 300
drwxr-xr-x   2 runner runner   4096 Dec 26 19:01 .
drwxr-xr-x 581 runner runner  20480 Dec 26 19:01 ..
-rw-r--r--   1 runner runner   3961 Dec 26 19:01 README.md
-rw-r--r--   1 runner runner  34691 Dec 26 19:01 afmsit.py
-rw-r--r--   1 runner runner   1123 Dec 26 19:01 entry.yaml
-rw-r--r--   1 runner runner 130654 Dec 26 19:01 reproduce_widge_2019.ipynb
-rw-r--r--   1 runner runner     76 Dec 26 19:01 requirements.in
-rw-r--r--   1 runner runner 100984 Dec 26 19:01 requirements.lock.txt

executed:
total 12
[... 30 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/widge-2019; cat README.md entry.yaml; wc -l *.py; python3 - <<'E'
import json,glob
for f in glob.glob('*.ipynb'):
    n=json.load(open(f));print(f,len(n['cells']))
    for i,c in enumerate(n['cells']):
        print(f"\n### {i} {c['cell_type']} {c['metadata'].get('tags','')} id={c.get('id')}\n"+''.join(c['source']))
E
```

```
<persisted-output>
Output too large (110.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e8c97a20-0a3d-4930-ae80-626f9f9b921f/tool-results/bsgkhb44a.txt

Preview (first 2KB):
# Widge et al. (2019) from OpenNeuro ds001784

Tests the findings of [Widge et al. (2019)](https://doi.org/10.1038/s41467-019-09557-4) on
[OpenNeuro ds001784](https://openneuro.org/datasets/ds001784/versions/1.1.2), snapshot 1.1.2, which
holds the Multi-Source Interference Task of 14 people with deep brain stimulation of the internal
capsule (ON and OFF), the task EEG and MRI of eight of them and resting EEG of five.

| Claim | Outcome |
|---|---|
| `fig1c-interference-slows-rt` | Reproduced |
| `fig1d-dbs-speeds-rt` | Reproduced |
| `figs1d-no-dbs-interference-interaction` | Reproduced |
| `results-error-rate-unchanged` | Reproduced |
| `figs1a-valence-effect` | Blocked: data missing |
| `figs1b-arousal-effect` | Blocked: data missing |
| `figs1c-model-selection` | Blocked: data missing |
[... 22 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e8c97a20-0a3d-4930-ae80-626f9f9b921f/tool-results/b382o43k5.txt",
 "allow_large": true
}
```

```
1	ls: cannot access 'questions/widge*': No such file or directory
2	-rw-r--r-- 1 runner runner 62416 Dec 26 19:01 claims/widge-2019.yaml
3	
4	entries/widge-2019:
5	total 300
6	drwxr-xr-x   2 runner runner   4096 Dec 26 19:01 .
7	drwxr-xr-x 581 runner runner  20480 Dec 26 19:01 ..
8	-rw-r--r--   1 runner runner   3961 Dec 26 19:01 README.md
9	-rw-r--r--   1 runner runner  34691 Dec 26 19:01 afmsit.py
10	-rw-r--r--   1 runner runner   1123 Dec 26 19:01 entry.yaml
11	-rw-r--r--   1 runner runner 130654 Dec 26 19:01 reproduce_widge_2019.ipynb
12	-rw-r--r--   1 runner runner     76 Dec 26 19:01 requirements.in
13	-rw-r--r--   1 runner runner 100984 Dec 26 19:01 requirements.lock.txt
14	
15	executed:
16	total 12
17	drwxr-xr-x  3 runner runner 4096 Dec 26 19:13 .
18	drwxr-xr-x 21 runner runner 4096 Dec 26 19:13 ..
19	drwxr-xr-x  3 runner runner 4096 Dec 26 18:51 widge-2019
20	
[... 1362 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e8c97a20-0a3d-4930-ae80-626f9f9b921f/tool-results/bsgkhb44a.txt",
 "allow_large": true
}
```

```
1	# Widge et al. (2019) from OpenNeuro ds001784
2	
3	Tests the findings of [Widge et al. (2019)](https://doi.org/10.1038/s41467-019-09557-4) on
4	[OpenNeuro ds001784](https://openneuro.org/datasets/ds001784/versions/1.1.2), snapshot 1.1.2, which
5	holds the Multi-Source Interference Task of 14 people with deep brain stimulation of the internal
6	capsule (ON and OFF), the task EEG and MRI of eight of them and resting EEG of five.
7	
8	| Claim | Outcome |
9	|---|---|
10	| `fig1c-interference-slows-rt` | Reproduced |
11	| `fig1d-dbs-speeds-rt` | Reproduced |
12	| `figs1d-no-dbs-interference-interaction` | Reproduced |
13	| `results-error-rate-unchanged` | Reproduced |
14	| `figs1a-valence-effect` | Blocked: data missing |
15	| `figs1b-arousal-effect` | Blocked: data missing |
16	| `figs1c-model-selection` | Blocked: data missing |
17	| `fig2b-eefrt-press-rate-unchanged` | Blocked: data missing |
18	| `fig2c-eefrt-choice-rt-slower` | Blocked: data missing |
19	| `fig2d-eefrt-every-subject-slower` | Blocked: data missing |
20	| `figs2a-no-practice-effect` | Blocked: data missing |
[... 1141 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "entries/widge-2019/afmsit.py",
 "allow_large": true
}
```

```
1	"""Loading and measures for OpenNeuro ds001784, snapshot 1.1.2 (Widge et al. 2019, doi:10.1038/s41467-019-09557-4).
2	
3	Where the parameters come from. "Criterion" is the claims file, which cites the paper; "code" is
4	github.com/mghneurotherapeutics/EMOTE-afMSIT at 16347125634f584175dcb16427db6a99740319fd.
5	- behavior: exclusions as in the criterion of fig1c-interference-slows-rt (code, Preprocessing, cell 1).
6	- gamma_glmm: maximum likelihood with a random intercept (Methods, Statistical analysis, behavior). The software of the
7	  paper is not named; adaptive quadrature with 11 nodes is a standard choice.
8	- stimulus_epochs, response_epochs: filter, projections, rejection, baseline and windows of code, Preprocessing, cell 15.
9	  The picture-to-MSIT interval is taken as 0.4 s, as there; the triggers give 0.416 s.
10	- head_surfaces, coregister, forward: SUBSTITUTES. The paper's head models and coregistration are not deposited (README of
11	  derivatives/freesurfer). The three shells are made here from the deposited brain.mgz and defaced T1w image, and the digitized
12	  points are fitted to the scalp. Skull at 2 to 8 mm outside the brain mask is an assumption; subject() makes variants of it. Source space (oct-6, patch
13	  statistics) and mesh (ico-4) follow that README; loose 0.2, depth 0.8 and the shrunk covariance follow the Methods.
14	- register_to_caps, cap_deviation: SUBSTITUTE, for sub-01 only, whose fiducials are unusable and whose cap a fit to the scalp turns by 20 degrees.
15	  The rotation comes from the other subjects' caps on a common brain (common_brain). Assumes a cap worn in the usual place.
16	- shrunk_covariance: the "shrunk" method (Methods, EEG source localization) as MNE-Python 0.12, the version the code pins, computes it (mne/cov.py).
17	- source_kernels, template, label_courses: dSPM, SNR 1, normal orientation, mapping to the template with 25 smoothing steps and
18	  pca_flip (Methods, EEG source localization; code, Primary, cell 7, 
[... 404 more lines not kept]
```

**Agent calls Bash**

```bash
cd  date -u; nproc; free -g | head -2; cat executed/widge-2019/result.json executed/widge-2019/.clean-run.json; cat > $TMPDIR/show.py <<'E'
import json,sys
n=json.load(open(sys.argv[1])); want=set(map(int,sys.argv[2].split(',')))
for i,c in enumerate(n['cells']):
    if i in want and c['cell_type']=='code':
        print(f"\n### {i}"); 
        for o in c['outputs']: print(''.join(o.get('text',[])) if 'text' in o else (''.join(o.get('traceback',[])) or ''),end='')
E
python3 $TMPDIR/show.py executed/widge-2019/reproduce_widge_2019.ipynb 3,16,18,38,39,48,51,54,57,60,66,72,75,78,97,106,109,112,131,135
```

```
<persisted-output>
Output too large (42.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e8c97a20-0a3d-4930-ae80-626f9f9b921f/tool-results/bfocl54u3.txt

Preview (first 2KB):
Sat Dec 26 19:14:05 UTC 2026
4
               total        used        free      shared  buff/cache   available
Mem:              15           1          10           0           4          14
{
 "entry": "widge-2019",
 "python": "3.13",
 "results": [
  {
   "notebook": "reproduce_widge_2019.ipynb",
   "ok": true,
   "seconds": 1082,
   "error": null
  }
 ]
}
[... 27 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 1,400p transcripts/widge-2019/author-revise-1.md | cut -c1-600 | grep -n -i -E "minute|memory|rss|killed|subset|dev" | head -40; ls attempts | head -3; python3 - <<'E'
import yaml
c=yaml.safe_load(open('claims/widge-2019.yaml'))
for x in c['claims']:
    if x['id'].startswith(('fig3d','fig3g','figs3','fig3ef','fig4g','figs2cd','figs1-no')): print(x['id'],'\n',x.get('criterion'),'\n')
E
grep -n "round 2\|Round 2" -r attempts/*.yaml | head -3
```

```
102:wc -c docs/protocol.md; wc -l docs/protocol.md; ls attempts | grep widge; ls attempts/widge* claims/widge* executed/*widge* summaries/*widge* 2>/dev/null; cat entries/widge-2019/entry.yaml entries/widge-2019/README.md; nproc; free -g; df -h . $TMPDIR; which python; python --version
264:  deviations:
277:  deviations:
294:  deviations:
307:  deviations:
327:Dataset: [OpenNeuro ds001784](https://openneuro.org/datasets/ds001784/versions/1.1.2), snapshot 1.1.2 ([doi:10.18112/openneuro.ds001784.v1.1.2](https://doi.org/10.18112/openneuro.ds001784.v1.1.2)). The paper cites the dataset without a version. 1.1.2 is the most recent published snapshot, so it is pinned. The files are read from their versioned addresses into memory.
adams-2017-01.yaml
aimon-2019-01.yaml
alasfour-2024-01.yaml
fig3d-dbs-theta-aifg-resp 
 The power measure and regression of fig3c-dbs-theta-aifg-stim on the response-locked epochs, with the same pre-picture baseline (Methods). Reproduced when left aIFG has a positive DBS cluster with corrected p < 0.05 whose limits are within tolerance; partially reproduced when a positive significant cluster overlaps -199 to 120 ms but its limits are not. The tolerance is 50 ms, the shortest cluster the paper keeps, because 10% of these times is only one or two samples of the downsampled power (9.7 ms each). 

fig3ef-dbs-specific-to-theta 
 The power measure and regression of fig3c-dbs-theta-aifg-stim for all 20 labels, three bands and both time-locks. Supplementary Figure 3 marks significant DBS clusters in theta in six labels stimulus-locked (left mCC, pMFG 1, aMFG 2 and aIFG, right rACC and pIFG) and seven response-locked (left mCC, pMFG 1, aMFG 2 and aIFG, right aMFG 1, aIFG and pIFG), against alpha in one (left pMFG 1, response-locked) and beta in two (left pMFG 1, response-locked, and right rACC, stimulus-locked, the latter also in Supplementary Figure 7). Reproduced when theta clusters outnumber alpha and beta clusters together (labels with a DBS cluster a
[... 22 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e8c97a20-0a3d-4930-ae80-626f9f9b921f/tool-results/bfocl54u3.txt",
 "allow_large": true
}
```

```
1	Sat Dec 26 19:14:05 UTC 2026
2	4
3	               total        used        free      shared  buff/cache   available
4	Mem:              15           1          10           0           4          14
5	{
6	 "entry": "widge-2019",
7	 "python": "3.13",
8	 "results": [
9	  {
10	   "notebook": "reproduce_widge_2019.ipynb",
11	   "ok": true,
12	   "seconds": 1082,
13	   "error": null
14	  }
15	 ]
16	}
17	{
18	 "entry": "widge-2019",
19	 "hash": "d9c853252217fb30da6edabec6c21bf982ae241eac4ab0b87265e857b89b99d1",
20	 "finished": 1798311080,
[... 542 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/widge-2019/verifier-1-report.md; cat transcripts/widge-2019/author-revise-1-report.md; grep -n -i "zero\b.*masks\|two stretches\|blank" transcripts/widge-2019/author.md | head -20; grep -n -i "seed\|vary\|differ.*processor" transcripts/widge-2019/author-revise-1.md | cut -c1-300 | head -40
```

**Agent calls Bash**

```bash
grep -n -i "2 min\|1 min\|eyes-open\|four subjects\|resting" paper/*.txt | cut -c1-900; cat > $TMPDIR/show2.py <<'E'
E
python3 $TMPDIR/show.py executed/widge-2019/reproduce_widge_2019.ipynb 63,82,91,94,100,103,116,119,122,128 | cut -c1-420
```

```
<persisted-output>
Output too large (73.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e8c97a20-0a3d-4930-ae80-626f9f9b921f/tool-results/b5z2bd51s.txt

Preview (first 2KB):
**Verifier report, round 1: Widge et al. 2019, ds001784 v1.1.2**

The claims file has 39 claims: 32 tested and 7 blocked. My outcomes for the tested claims are 16 reproduced, 6 partially reproduced and 10 not reproduced. "Main" means the power normalization of the Methods, and "code variant" means the authors' normalization.

## A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| fig1c-interference-slows-rt | reproduced | Coefficient 223.9 ms, t 54.6; difference of means 229.1 ms (cell 19). Both are within 224 ± 22.4. |
| fig1d-dbs-speeds-rt | reproduced | Coefficient −36.9 ms, t −9.48, within 34 ± 3.4 (cell 21). The difference of means, −41.0 ms, is outside. |
| figs1d-no-dbs-interference-interaction | reproduced | t −1.68, p 0.092, interval −0.030 to 0.002 (cell 23). The paper prints t −1.68, p 0.093. |
| results-error-rate-unchanged | reproduced | Wrong responses 1.74% and 1.69%, one-sided p 0.477 (cell 25). Counting misses gives p 0.0007, but the criterion needs only one reading. |
| figs1a-valence-effect | blocked: data_missing | No self-reported ratings are deposited. |
| figs1b-arousal-effect | blocked: data_missing | Same reason. |
| figs1c-model-selection | blocked: data_missing | Same reason. The terms without ratings can be examined, but the criterion cannot be completed. |
| fig2b-eefrt-press-rate-unchanged | blocked: data_missing | No EEfRT file in the snapshot. |
[... 6 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n '/^## B/,$p' transcripts/widge-2019/verifier-1-report.md; grep -n -i "2 min\|1 min each" paper/*.txt | grep -o -i ".\{200\}\(2 min\|1 min each\).\{250\}"; grep -n -i "blank\|two stretches\|zeroed\|= 0" transcripts/widge-2019/author.md | cut -c1-300 | head -20; grep -n -i "processor\|differ.*machine\|shrunk" transcripts/widge-2019/author-revise-1.md | cut -c1-400 | head -30
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 $TMPDIR/show.py executed/widge-2019/reproduce_widge_2019.ipynb 63,82,91,94,100,103,116,119,122,128 | cut -c1-420; curl -sS -m 20 -o /dev/null -w "%{http_code}\n" https://raw.githubusercontent.com/mghneurotherapeutics/EMOTE-afMSIT/16347125634f584175dcb16427db6a99740319fd/README.md; git status --short | head; python3 tools/entry.py --help | head -20; ls executed/widge-2019/.venv/bin | grep -i pyth
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/dev $TMPDIR/code && cd $TMPDIR/dev
cat > t.py <<'E'
import sys,time,resource; sys.path.insert(0,"entries/widge-2019")
import afmsit as A, numpy as np, pandas as pd
rng=np.random.default_rng(0); n=2148
df=pd.DataFrame(dict(subject=np.sort(rng.integers(0,8,n)).astype(str),dbs=rng.integers(0,2,n),interference=rng.integers(0,2,n),arousal=rng.random(n),valence=rng.random(n),trial=rng.random(n)))
P={(l,r,b):(np.arange(m)/103.6,rng.normal(size=(n,m)).cumsum(1).astype(np.float32)) for l,m in (("stim",259),("resp",207)) for r in range(20) for b in range(3)}
E={(l,r,"erp"):(np.arange(m)/483,rng.normal(size=(n,m)).cumsum(1).astype(np.float32)) for l,m in (("stim",1208),("resp",967)) for r in range(20)}
for nm,d in (("power",P),("erp",E)):
    t=time.time(); A.run_tests({"k":(d,df,{})},[("k",s) for s in range(4)]); print(nm,"4 tests in parallel:",round(time.time()-t,1),"s",flush=True)
E
executed/widge-2019/.venv/bin/python t.py
cd $TMPDIR/code; B=https://raw.githubusercontent.com/mghneurotherapeutics/EMOTE-afMSIT/16347125634f584175dcb16427db6a99740319fd
curl -sS https://api.github.com/repos/mghneurotherapeutics/EMOTE-afMSIT/git/trees/16347125634f584175dcb16427db6a99740319fd?recursive=1 | python3 -I -c "import json,sys;print([x['path'] for x in json.load(sys.stdin)['tree'] if x['path'].endswith('.ipynb')])"
```

**Agent calls Bash**

```bash
cd  grep -n -i -o ".\{250\}1 min.\{200\}" paper/*.txt; grep -n -i -o ".\{200\}four subjects.\{200\}" paper/*.txt; grep -n "384\|663" -B3 -A3 transcripts/widge-2019/author.md | cut -c1-300 | head -40
```

Result: the fetched text is not kept.

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n -i -o ".\{0,300\}1 min.\{0,300\}" paper/*.txt | cut -c1-700; grep -n -i -o ".\{0,200\}in four subjects.\{0,200\}" paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/code; curl -sS -m 40 -o prep.json https://raw.githubusercontent.com/mghneurotherapeutics/EMOTE-afMSIT/16347125634f584175dcb16427db6a99740319fd/notebooks/afMSIT_Preprocessing.ipynb; python3 -I - prep.json <<'E'
import json,sys,re
n=json.load(open(sys.argv[1])); cells=n.get('cells') or n['worksheets'][0]['cells']; k=0
for i,c in enumerate(cells):
    s=''.join(c.get('source') or c.get('input') or [])
    if re.search(r'384|663|mask|blank|_data\[.*= ?0',s):
        print('## cell',i,c['cell_type']); L=s.split('\n')
        for j,l in enumerate(L):
            if re.search(r'384|663|mask|blank|_data\[.*= ?0',l): print(j,l[:200])
E
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd entries/widge-2019 && python3 - <<'E'
p='afmsit.py'; s=open(p).read()
def r(a,b,c=1):
    global s; assert s.count(a)==c,(a,s.count(a)); s=s.replace(a,b)
r('''    in the rank space, and the other registration. The variants are kept in half precision (steps below 0.01 dB and 0.004 dSPM)."""''','''    in the rank space, and the other registration. The variants are kept in half precision (steps below 0.01 dB and 0.004 dSPM).
    'first registration main mesh' is the other registration on the shells of 'main', so that it differs from 'main' in the registration alone."""''')
r('''    M=reg["M"]; fine=forward(reg["info"],anat["src"],reg["S"],M)     # first, as it needs most memory''','''    M=reg["M"]; fine=forward(reg["info"],anat["src"],reg["S"],M); other=None if first is None else forward(reg["info"],anat["src"],reg["S"],first)     # first, as they need most memory''')
r('''    Y=courses(k[0]); out["unmapped"]''','''    if other is not None: Y=courses(source_kernels(ep,mne.pick_channels_forward(other,n,ordered=True),anat)[25]); out["first registration main mesh"]=dict(methods=measures(*Y),erp=lowpass(*Y)); del other
    Y=courses(k[0]); out["unmapped"]''')
open(p,'w').write(s)
import json
p='reproduce_widge_2019.ipynb'; n=json.load(open(p)); C={c['id']:c for c in n['cells']}
def e(i,a,b):
    s=''.join(C[i]['source']); assert s.count(a)==1,(i,a,s.count(a)); C[i]['source']=s.replace(a,b).splitlines(keepends=True)
# --- section 4 code
e('cell-034','half = lambda m: (lambda o: o[m] if m in o else o["coarse"])     # only sub-01 has a first registration','half = lambda m: (lambda o: o[m] if m in o else o["main" if m == MAIN1 else "coarse"])     # only sub-01 has a first registration; the others keep the model it is compared with')
e('cell-034','name = lambda r:','MAIN1 = "first registration main mesh"\nname = lambda r:')
e('cell-034','for m in ["unmapped"]+A.HEADS: data','for m in ["unmapped", MAIN1]+A.HEADS: data')
e('cell-034','for m in ["main", "unmapped"]+A.HEADS]','for m in ["main", "unmapped", MAIN1]+A.HEADS]')
e('cell-034','"fcz 10000": []}; VARSEED = {k: A.seeds(c)[0] for k, c in OWN.items()}','"fcz 10000": []}')
e('cell-034','TESTS["power code"], TESTS["fz code"] = TESTS["power"], TESTS["fz"];','FAMILY = {k: list(TESTS[k]) for k in OWN}; FIVE = ["no ratings", MAIN1]; TESTS.update({k: FAMILY[k.split()[0]] for k in data if k.split(" ", 1)[-1] in ["code"]+FIVE})     # these have five seeds, as the main analysis\n')
e('cell-034','def seed(k, i=0): return VARSEED[k.split()[0]] if k not in TESTS and k not in MANY else A.seeds(OWN[k.split()[0]])[i]','SHIFT = 0\ndef seed(k, i=0): return A.seeds(OWN[k.split()[0]])[i+SHIFT]      # a variant has the seed of the main analysis of the same claim')
e('cell-034','[(k, seed(k)) for k in data if k not in TESTS and k not in MANY]','[(k, A.seeds(c)[0]) for k in data if k not in TESTS and k not in MANY for c in FAMILY[k.split()[0]]]')
e('cell-034','ALT = A.HEADS+["unmapped",','ALT = A.HEADS+[MAIN1, "unmapped",')
# --- five seeds shown in the claims at issue
e('cell-047','print("code normalization, five seeds:", [judge("power code", i) for i in range(5)])','print("code normalization, five seeds:", [judge("power code", i) for i in range(5)])\nfor v in FIVE: print(v, "| corrected p of the cluster at the response, five seeds:", [clusters(f"power {v}", i).query("term == \'dbs\' and label == @AI and band == \'theta\' and lock == \'resp\' and start < -0.15 and end > 0").q.round(3).tolist() for i in range(5)], [judge(f"power {v}", i)[1] for i in range(5)])')
e('cell-050','keep("fig3ef-','[print(v, "five seeds:", [counts(f"power {v}", i) for i in range(5)]) for v in FIVE]; keep("fig3ef-')
e('cell-053','keep("figs3-','[print(v, "five seeds:", [left(f"power {v}", i) for i in range(5)]) for v in FIVE]; keep("figs3-')
e('cell-062','keep("fig3g-','[print(v, "five seeds:", [timing(f"power {v}", i) for i in range(5)]) for v in FIVE]; keep("fig3g-')
e('cell-093','keep("fig4g-','[print(v, "seed", i, *judge(f"erp {v}", i)) for v in FIVE for i in range(5)]; keep("fig4g-')
e('cell-102','keep("fig3g-dbs','[print(v, "seed", i, {k: len(x) for k, x in judge(f"power {v}", f"erp {v}", i)[0].items()}, judge(f"power {v}", f"erp {v}", i)[1]) for v in FIVE for i in range(5)]\nkeep("fig3g-dbs')
e('cell-105','keep("figs1-no','[print(v, "| corrected p of the smallest, evoked potentials, five seeds:", [clusters(f"erp {v}", i).query("term == @T").q.min().round(3) for i in range(5)]) for v in FIVE]\nkeep("figs1-no')
e('cell-068','print("   per subject (','print("   subjects whose non-phase-locked increase is larger than the size of the phase-locked change:", sum(x[0][:, w].mean() > abs((x[1]-x[0])[:, w].mean()) for x in [10*np.log10(subj[s]["phase"][way][1].mean(1)) for s in A.EEG]), "of 8"); print("   per subject (')
e('cell-125b','"first registration": "first reg",','"first registration": "first reg", MAIN1: "first main",')
s=''.join(C['cell-125b']['source'])
s+='''
print("\\nOutcome under each of the five seeds of the claim, for the analyses run under all five:")
rows = {}
for claim, (f, own) in J.items():
    if not own: continue
    OWN.update(own); rows[claim] = {}
    for v in ["", "code"]+FIVE:
        o = []
        for SHIFT in range(5): o.append(C1[f(v)])
        rows[claim][v or "main"] = " ".join(o)
SHIFT = 0; print(pd.DataFrame(rows).T.rename(columns={MAIN1: "first registration, main mesh"}).to_string())'''
C['cell-125b']['source']=s.splitlines(keepends=True)
json.dump(n,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')
E
git diff --stat .; sed -n 1,12p reproduce_widge_2019.ipynb | cut -c1-200
```

```
entries/widge-2019/afmsit.py                  |  6 ++--
 entries/widge-2019/reproduce_widge_2019.ipynb | 44 ++++++++++++++++++---------
 2 files changed, 34 insertions(+), 16 deletions(-)
{
 "cells": [
  {
   "cell_type": "markdown",
   "id": "cell-000",
   "metadata": {},
   "source": [
    "# Reproducing Widge et al. (2019) from OpenNeuro ds001784\n",
    "\n",
    "Paper: Widge, Zorowitz, Basu, Paulk, Cash, Eskandar, Deckersbach, Miller and Dougherty (2019), *Deep brain stimulation of the internal capsule enhances human cognitive control and prefrontal cort
    "\n",
    "Dataset: [OpenNeuro ds001784](https://openneuro.org/datasets/ds001784/versions/1.1.2), snapshot 1.1.2 ([doi:10.18112/openneuro.ds001784.v1.1.2](https://doi.org/10.18112/openneuro.ds001784.v1.1.2)
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/run.py <<'E'
import json,sys,io,traceback,contextlib,time,pickle,os,resource
import matplotlib; matplotlib.use("Agg")
E=os.environ["ENTRY"]; O=os.environ["OUT"]; sys.path.insert(0,E)
n=json.load(open(E+"/reproduce_widge_2019.ipynb")); G=globals(); fails=[]
for i,c in enumerate(n["cells"]):
    if c["cell_type"]!="code": continue
    b=io.StringIO(); t=time.time()
    with contextlib.redirect_stdout(b):
        try: exec(compile("".join(c["source"]),f"cell{i}","exec"),G)
        except Exception: b.write(traceback.format_exc()); fails.append(i)
    open(f"{O}/{i:03d}.txt","w").write(b.getvalue()); print(i,c["id"],round(time.time()-t,1),"s",file=sys.stderr,flush=True)
    if fails and i<=38: break
    if c["id"]=="cell-034": pickle.dump(res,open(O+"/res.pkl","wb"))
print("FAILED:",fails,"maxrss GB",resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
E
mkdir -p $TMPDIR/dev/out; R= date -u
cd $TMPDIR/dev && ENTRY=$R/entries/widge-2019 OUT=$TMPDIR/dev/out $R/executed/widge-2019/.venv/bin/python run.py 2>&1 | grep -v " 0\.[0-9] s"; date -u
```

**Agent calls Bash**

```bash
cd  grep -n "verifications" -A60 schemas/attempt*.json | head -110; ls schemas questions | head -30; python3 - <<'E'
import yaml
# an example of a round-2 record
d=yaml.safe_load(open('attempts/adams-2017-01.yaml'))
v=d['verifications'][1]; print({k:(x if k!='results' else x[:2]) for k,x in v.items()})
E
grep -n "wrap\|width" tools/*.py | head
```

```
Exit code 143
Command timed out after 1h 0m 0s
Sat Dec 26 19:16:34 UTC 2026
```

```
400:    "verifications": {
401-      "type": "array",
402-      "items": {
403-        "type": "object",
404-        "additionalProperties": false,
405-        "required": [
406-          "date",
407-          "kind",
408-          "by",
409-          "results"
410-        ],
411-        "properties": {
412-          "date": {
413-            "type": "string",
414-            "format": "date"
415-          },
416-          "kind": {
417-            "enum": [
418-              "agent",
419-              "person",
[... 82 more lines not kept]
```

**Agent**

The run hit the one-hour limit where I expected about 26 minutes. I'll find out why before running it again.

**Agent calls Bash**

```bash
date -u; ls -la --time-sort=yes $TMPDIR/dev/out 2>/dev/null || ls -lat $TMPDIR/dev/out; ps aux --sort=-rss | head -8 | cut -c1-150; free -g | head -3; cat $TMPDIR/dev/out/003.txt; uptime
```

```
Sat Dec 26 20:16:38 UTC 2026
total 20
-rw-r--r-- 1 runner runner 11856 Dec 26 19:16 002.txt
drwxr-xr-x 2 runner runner  4096 Dec 26 19:16 .
drwxr-xr-x 3 runner runner  4096 Dec 26 19:16 ..
USER         PID %CPU %MEM    VSZ   RSS TTY      STAT START   TIME COMMAND
runner         9  0.0  0.0  17536  7716 ?        S    20:16   0:00 cut -c1-150
runner         8  0.0  0.0  17596  7508 ?        S    20:16   0:00 head -8
runner         2 33.3  0.0  10624  6292 ?        S    20:16   0:00 /bin/bash -c exec 3<&- || exit 126; source /home/runner/.claude/shell-snapshots/sna
runner         7  0.0  0.0   9964  4116 ?        R    20:16   0:00 ps aux --sort=-rss
               total        used        free      shared  buff/cache   available
Mem:              15           1          10           0           4          14
Swap:              2           0           2
cat: /tmp/claude-1001/dev/out/003.txt: No such file or directory
 20:16:38 up  1:15,  0 users,  load average: 12.32, 13.43, 13.19
```

**Agent calls Bash**

```bash
df -h $TMPDIR | tail -1; cat > $TMPDIR/dev/run.py <<'E'
# stage 1: cells up to cell-003 (subjects), saved; stage 2: the rest from the saved state
import os
for v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS"): os.environ[v]="1"
os.environ["MPLBACKEND"]="Agg"
import json,sys,io,traceback,contextlib,time,pickle,resource
STAGE=sys.argv[1]; E=os.environ["ENTRY"]; O=os.environ["OUT"]; sys.path.insert(0,E)
n=json.load(open(E+"/reproduce_widge_2019.ipynb")); G=globals(); fails=[]; KEEP=["subj","regs","first","caps_first","caps","centre"]
for i,c in enumerate(n["cells"]):
    if c["cell_type"]!="code": continue
    if c["id"]=="cell-003" and STAGE=="2":
        G.update(pickle.load(open(O+"/state.pkl","rb"))); continue
    b=io.StringIO(); t=time.time()
    with contextlib.redirect_stdout(b):
        try: exec(compile("".join(c["source"]),f"cell{i}","exec"),G)
        except Exception: b.write(traceback.format_exc()); fails.append(i)
    open(f"{O}/{i:03d}.txt","w").write(b.getvalue())
    if time.time()-t>5: print(i,c["id"],round(time.time()-t,1),"s",flush=True)
    if fails and i<=38: break
    if c["id"]=="cell-003": pickle.dump({k:G[k] for k in KEEP},open(O+"/state.pkl","wb"),protocol=5); break
    if c["id"]=="cell-034": pickle.dump(res,open(O+"/res.pkl","wb"))
print("stage",STAGE,"FAILED:",fails,"maxrss GB",resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
E
cat > $TMPDIR/dev/smoke.py <<'E'
import os
for v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS"): os.environ[v]="1"
import sys,time; sys.path.insert(0,os.environ["ENTRY"]); import afmsit as A
t=time.time()
with A.pool(4) as ex: an=list(ex.map(A.anatomy,A.EEG[:4])); print("anatomy x4",round(time.time()-t),flush=True); rg=list(ex.map(A.register,A.EEG[:4])); print("register x4",round(time.time()-t),flush=True)
E
export ENTRY=$PWD/entries/widge-2019 OUT=$TMPDIR/dev/out; cd $TMPDIR/dev; time timeout 240 $ENTRY/../../executed/widge-2019/.venv/bin/python smoke.py
```

```
/dev/root       145G   61G   84G  42% /tmp/claude-1001
anatomy x4 10
register x4 14

real	0m15.048s
user	0m13.918s
sys	0m2.127s
Shell cwd was reset to
```

**Agent**

Speed is back to normal: 15 s for the part that was hanging. Stage 1 should take about 10 minutes, and I've capped it at 18.

**Agent calls Bash**

```bash
export ENTRY=$PWD/entries/widge-2019 OUT=$TMPDIR/dev/out; cd $TMPDIR/dev; timeout 1080 $ENTRY/../../executed/widge-2019/.venv/bin/python run.py 1; ls -la out; cat out/003.txt; date -u
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
s=json.load(open('schemas/attempt.schema.json')) if __import__('os').path.exists('schemas/attempt.schema.json') else None
import glob; print(glob.glob('schemas/*'))
if s: print(json.dumps(s['properties']['verifications']['items']['properties'].get('findings'),indent=1)[:1500]); print(json.dumps(s['properties']['findings'],indent=1)[:2500])
E
grep -n "round 2\|latest\|proposed" tools/entry.py | head -30; tail -5 $TMPDIR/../nonexistent 2>/dev/null; head -20 questions/README.md
```

```
2 cell-002 5.8 s
3 cell-003 632.2 s
stage 1 FAILED: [] maxrss GB 4.726028
total 3727008
drwxr-xr-x 2 runner runner       4096 Dec 26 20:27 .
drwxr-xr-x 3 runner runner       4096 Dec 26 20:16 ..
-rw-r--r-- 1 runner runner      11856 Dec 26 20:17 002.txt
-rw-r--r-- 1 runner runner         21 Dec 26 20:27 003.txt
-rw-r--r-- 1 runner runner 3816427142 Dec 26 20:28 state.pkl
minutes so far: 10.6
Sat Dec 26 20:28:04 UTC 2026
Shell cwd was reset to
```

```
['schemas/paper-match.schema.json', 'schemas/entry.schema.json', 'schemas/record.schema.json', 'schemas/attempt.schema.json', 'schemas/claims.schema.json']
{
 "description": "From protocol pilot-18, in round 2: what the verifier said of each finding the record rates `critical` (docs/protocol.md, the attempt record).",
 "type": "array",
 "items": {
  "type": "object",
  "additionalProperties": false,
  "required": [
   "finding",
   "agrees"
  ],
  "properties": {
   "finding": {
    "description": "The finding's number in this record's `findings`, from 1.",
    "type": "integer",
    "minimum": 1
   },
   "agrees": {
    "description": "Whether the verifier agreed that the outputs show the finding and that it is critical.",
    "type": "boolean"
[... 97 more lines not kept]
```

**Agent calls Bash**

```bash
export ENTRY=$PWD/entries/widge-2019 OUT=$TMPDIR/dev/out; cd $TMPDIR/dev; timeout 1800 $ENTRY/../../executed/widge-2019/.venv/bin/python run.py 2; date -u
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/lab.py <<'E'
import os
for v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS"): os.environ[v]="1"
import sys,time,collections; sys.path.insert(0,os.environ["ENTRY"]); import afmsit as A, numpy as np
from concurrent.futures import ThreadPoolExecutor
t=time.time(); L=sorted(n for n in A.files() if n.endswith(".label")); print(len(L), collections.Counter(n.split("/")[2] for n in L)); print(sorted({n.split("/")[-1] for n in L}))
def zero(n): x=np.loadtxt(A.io.StringIO(A.read(n).decode()),skiprows=2,ndmin=2); return bool((x[:,1:4]==0).all())
with ThreadPoolExecutor(8) as ex: Z=dict(zip(L,ex.map(zero,L)))
print(sum(Z.values()),"of",len(L),"all zero; not zero:",[n for n in L if not Z[n]],round(time.time()-t))
E
ENTRY=$PWD/entries/widge-2019 executed/widge-2019/.venv/bin/python $TMPDIR/dev/lab.py
```

```
2 cell-002 5.6 s
Traceback (most recent call last):
  File "/tmp/claude-1001/dev/run.py", line 16, in <module>
    open(f"{O}/{i:03d}.txt","w").write(b.getvalue())
                                       ^^^^^^^^^^
  File "executed/widge-2019/.venv/lib/python3.13/site-packages/pandas/core/generic.py", line 6434, in __getattr__
    return object.__getattribute__(self, name)
           ~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^
AttributeError: 'DataFrame' object has no attribute 'getvalue'. Did you mean: '_get_value'?
Sat Dec 26 20:28:20 UTC 2026
Shell cwd was reset to
```

```
160 Counter({'sub-01': 20, 'sub-02': 20, 'sub-03': 20, 'sub-04': 20, 'sub-05': 20, 'sub-11': 20, 'sub-13': 20, 'sub-14': 20})
['dacc-lh.label', 'dacc-rh.label', 'dlpfc_1-lh.label', 'dlpfc_1-rh.label', 'dlpfc_2-lh.label', 'dlpfc_2-rh.label', 'dlpfc_3-lh.label', 'dlpfc_3-rh.label', 'dlpfc_4-lh.label', 'dlpfc_4-rh.label', 'dlpfc_5-lh.label', 'dlpfc_5-rh.label', 'dlpfc_6-lh.label', 'dlpfc_6-rh.label', 'dmpfc-lh.label', 'dmpfc-rh.label', 'pcc-lh.label', 'pcc-rh.label', 'racc-lh.label', 'racc-rh.label']
142 of 160 all zero; not zero: ['derivatives/freesurfer/sub-01/anat/label/dacc-lh.label', 'derivatives/freesurfer/sub-01/anat/label/dacc-rh.label', 'derivatives/freesurfer/sub-01/anat/label/dlpfc_1-lh.label', 'derivatives/freesurfer/sub-01/anat/label/dlpfc_1-rh.label', 'derivatives/freesurfer/sub-01/anat/label/dlpfc_2-lh.label', 'derivatives/freesurfer/sub-01/anat/label/dlpfc_2-rh.label', 'derivatives/freesurfer/sub-01/anat/label/dlpfc_3-lh.label', 'derivatives/freesurfer/sub-01/anat/label/dlpfc_3-rh.label', 'derivatives/freesurfer/sub-01/anat/label/dlpfc_4-lh.label', 'derivatives/freesurfer/sub-01/anat/label/dlpfc_4-rh.label', 'derivatives/freesurfer/sub-01/anat/label/dlpfc_5-lh.label', 'derivatives/freesurfer/sub-01/anat/label/dlpfc_5-rh.label', 'derivatives/freesurfer/sub-01/anat/label/dlpfc_6-lh.label', 'derivatives/freesurfer/sub-01/anat/label/dlpfc_6-rh.label', 'derivatives/freesurfer/sub-01/anat/label/pcc-lh.label', 'derivatives/freesurfer/sub-01/anat/label/pcc-rh.label', 'derivatives/freesurfer/sub-01/anat/label/racc-lh.label', 'derivatives/freesurfer/sub-01/anat/label/racc-rh.label'] 5
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
p='entries/widge-2019/reproduce_widge_2019.ipynb'; n=json.load(open(p)); C={c['id']:c for c in n['cells']}
C['cell-015']['source']='''# Coordinates in all the label files: files whose coordinates are all zero, by subject; the vertex numbers are valid.
from concurrent.futures import ThreadPoolExecutor
L = sorted(n for n in A.files() if n.endswith(".label")); table = lambda n: np.loadtxt(A.io.StringIO(A.read(n).decode()), skiprows=2, ndmin=2)
with ThreadPoolExecutor(8) as ex: zero = pd.Series(list(ex.map(lambda n: bool((table(n)[:, 1:4] == 0).all()), L)), L)
print(int(zero.sum()), "of", len(zero), "files; by subject:", zero.groupby(zero.index.str.extract(r"(sub-\\d+)")[0].to_numpy()).sum().to_dict()); print("example with coordinates, first row:", table(zero.index[~zero][0])[0].tolist(), "| without:", table(zero.index[zero][-1])[0].tolist())'''.splitlines(keepends=True)
json.dump(n,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')
p=__import__('os').environ['TMPDIR']+'/dev/run.py'; s=open(p).read()
s=s.replace('G=globals()','G={"__name__":"__main__"}'); open(p,'w').write(s)
E
export ENTRY=$PWD/entries/widge-2019 OUT=$TMPDIR/dev/out; cd $TMPDIR/dev; timeout 2100 $ENTRY/../../executed/widge-2019/.venv/bin/python run.py 2; date -u; grep -l Traceback out/*.txt
```

```
35 cell-031 13.3 s
stage 2 FAILED: [38] maxrss GB 3.954204
Sat Dec 26 20:29:17 UTC 2026
out/038.txt
Shell cwd was reset to
```

**Agent calls Bash**

```bash
tail -5 $TMPDIR/dev/out/038.txt; cat $TMPDIR/dev/out/016.txt; python3 - <<'E'
import json
n=json.load(open('entries/widge-2019/reproduce_widge_2019.ipynb'))
print(''.join([c for c in n['cells'] if c['id']=='cell-034'][0]['source'])[1700:4600])
E
```

```
try: exec(compile("".join(c["source"]),f"cell{i}","exec"),G)
              ~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "cell38", line 18
    MANY = {"power 10000": TESTS["power"][1:4], "erp 10000": TESTS["erp"][2:], "fz 10000": TESTS["fz"], "fcz 10000": []}
IndentationError: unexpected indent
142 of 160 files; by subject: {'sub-01': 2, 'sub-02': 20, 'sub-03': 20, 'sub-04': 20, 'sub-05': 20, 'sub-11': 20, 'sub-13': 20, 'sub-14': 20}
example with coordinates, first row: [100765.0, -3.373, -5.417, 65.051, 0.0] | without: [117864.0, 0.0, 0.0, 0.0, 0.0]
ta[k], {**opt[k], **o}
OWN = {"power": "fig3c-dbs-theta-aifg-stim", "erp": "fig4c-dacc-erp-interference", "fz": "figs4a-dbs-theta-fz", "fcz": "figs5ab-interference-erp-fcz"}   # the claim whose seeds a cell uses
TESTS = {"power": [OWN["power"], "fig3d-dbs-theta-aifg-resp", "fig3ef-dbs-specific-to-theta", "figs1-no-eeg-dbs-interference-interaction", "figs7-interference-alpha-beta-timing"], "erp": [OWN["erp"], "fig4ef-no-dbs-effect-on-erp", "fig4g-interference-arousal-only", "figs1-no-eeg-dbs-interference-interaction"], "fz": [OWN["fz"], "figs4a-no-interference-theta-fz"], "fcz": [OWN["fcz"], "figs5cd-dbs-erp-fcz"]}
FAMILY = {k: list(TESTS[k]) for k in OWN}; FIVE = ["no ratings", MAIN1]; TESTS.update({k: FAMILY[k.split()[0]] for k in data if k.split(" ", 1)[-1] in ["code"]+FIVE})     # these have five seeds, as the main analysis
 MANY = {"power 10000": TESTS["power"][1:4], "erp 10000": TESTS["erp"][2:], "fz 10000": TESTS["fz"], "fcz 10000": []}
SHIFT = 0
def seed(k, i=0): return A.seeds(OWN[k.split()[0]])[i+SHIFT]      # a variant has the seed of the main analysis of the same claim
jobs = [(k, A.seeds(c)[0]) for k, v in MANY.items() for c in v] + [(k, s) for k in TESTS for c in TESTS[k] for s in A.seeds(c)] + [(k, A.seeds(c)[0]) for k in data if k not in TESTS and k not in MANY for c in FAMILY[k.split()[0]]]
res = A.run_tests({k: (v, df, opt[k]) for k, v in data.items()}, jobs)
def clusters(k, i=0):
    """Cluste
[... 11 more lines not kept]
```

**Agent**

A stray space from my edit. I'll fix it, compile every cell, then do a dry run with 25 permutations so any other code error shows up in about a minute and not after the long run.

**Agent calls Bash**

```bash
python3 - <<'E'
import json,os
p='entries/widge-2019/reproduce_widge_2019.ipynb'; n=json.load(open(p))
for c in n['cells']:
    if c['id']=='cell-034': c['source']=''.join(c['source']).replace('\n MANY =','\nMANY =').splitlines(keepends=True)
    if c['cell_type']=='code': compile(''.join(c['source']),c['id'],'exec')
json.dump(n,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')
p=os.environ['TMPDIR']+'/dev/run.py'; s=open(p).read()
s=s.replace('fails=[];','fails=[]; import afmsit as A0\nif os.environ.get("FAST"): _o=A0.cluster_test; A0.cluster_test=lambda *a,**k:_o(*a,**{**k,"n_perm":25})\n',1); open(p,'w').write(s)
E
mkdir -p $TMPDIR/dev/fast; ln -sf ../out/state.pkl $TMPDIR/dev/fast/state.pkl
export FAST=1 ENTRY=$PWD/entries/widge-2019 OUT=$TMPDIR/dev/fast; cd $TMPDIR/dev; timeout 900 $ENTRY/../../executed/widge-2019/.venv/bin/python run.py 2; date -u; grep -l Traceback fast/*.txt; tail -60 fast/131.txt
```

```
Exit code 1
  File "/tmp/claude-1001/dev/run.py", line 9
    KEEP=["subj","regs","first","caps_first","caps","centre"]
IndentationError: unexpected indent
Sat Dec 26 20:29:28 UTC 2026
grep: fast/*.txt: No such file or directory
tail: cannot open 'fast/131.txt' for reading: No such file or directory
```

**Agent calls Bash**

```bash
sed -i 's/^ KEEP=/KEEP=/' $TMPDIR/dev/run.py
export FAST=1 ENTRY=$PWD/entries/widge-2019 OUT=$TMPDIR/dev/fast; cd $TMPDIR/dev; timeout 900 $ENTRY/../../executed/widge-2019/.venv/bin/python run.py 2; date -u; grep -l Traceback fast/*.txt; tail -60 fast/131.txt
```

```
Exit code 1
35 cell-031 13.3 s
38 cell-034 56.0 s
Traceback (most recent call last):
  File "/tmp/claude-1001/dev/run.py", line 22, in <module>
    if c["id"]=="cell-034": pickle.dump(res,open(O+"/res.pkl","wb"))
                                        ^^^
NameError: name 'res' is not defined
Sat Dec 26 20:31:09 UTC 2026
tail: cannot open 'fast/131.txt' for reading: No such file or directory
```

**Agent**

The cluster-test cell runs cleanly. The remaining error is in my driver's save line, so I'll fix that and continue the dry run through the later cells.

**Agent calls Bash**

```bash
sed -i 's/pickle.dump(res,/pickle.dump(G["res"],/' $TMPDIR/dev/run.py
export FAST=1 ENTRY=$PWD/entries/widge-2019 OUT=$TMPDIR/dev/fast; cd $TMPDIR/dev; timeout 900 $ENTRY/../../executed/widge-2019/.venv/bin/python run.py 2; date -u; grep -l Traceback fast/*.txt; tail -60 fast/131.txt; for i in 051 057 072 106; do echo "== $i"; tail -8 fast/$i.txt | cut -c1-500; done
```

```
35 cell-031 13.3 s
38 cell-034 56.7 s
81 cell-077 63.9 s
stage 2 FAILED: [] maxrss GB 8.435096
Sat Dec 26 20:34:04 UTC 2026
                                          main code 10000 coarse thin skull thick skull scalp front back rank cov first reg first main unmapped no sub-01 no ratings
fig3cd-task-theta-aifg                       R    .            .          .           .     .     .    .        .         .          .        .         .          .
fig3c-dbs-theta-aifg-stim                    N    .            .          .           .     .     .    .        .         .          .        .         .          .
fig3d-dbs-theta-aifg-resp                    N    .     .      .          .           .     .     .    .        .         .          .        .         .          .
fig3ef-dbs-specific-to-theta                 N    .     .      .          .           .     .     .    .        .         .          .        .         .          .
figs3-dbs-theta-left-favored                 N    .     .      .          .           .     .     .    .        .         .          .        .         .          .
discussion-dbs-theta-medial-lateral          N    .     .      .          .           .     .     .    .        .         .          .        .         .          .
results-aifg-largest-theta-effects           P    .            .          .           .     .     .    .        .         .          .        .         .          .
fig3g-theta-cluster-timing                   N    .     .      .          .           .     .     .    .        .         .          .        .         .          .
figs4a-dbs-theta-fz                          P    .     .      .          .           .     .     .    .        .         .          .        .         .          .
figs4a-no-interference-theta-fz              N    R     .      .          .           .     .     .    .        .         .          .        .         R          .
fig4c-dacc-erp-interference                  N    .          
[... 66 more lines not kept]
```

**Agent calls Bash**

```bash
unset FAST; export ENTRY=$PWD/entries/widge-2019 OUT=$TMPDIR/dev/out; cd $TMPDIR/dev; timeout 2100 $ENTRY/../../executed/widge-2019/.venv/bin/python run.py 2; date -u; grep -l Traceback out/*.txt; cat out/131.txt; grep -A12 "five seeds" out/051.txt; for i in 054 057 066 ; do echo "== $i"; cat out/$i.txt | sed 's/np.float64(\([-0-9.a-z]*\))/\1/g; s/np.int64(\([0-9]*\))/\1/g'; done
```

```
2 cell-002 6.0 s
35 cell-031 13.4 s
38 cell-034 884.5 s
81 cell-077 16.6 s
stage 2 FAILED: [] maxrss GB 8.435668
Sat Dec 26 20:50:05 UTC 2026
                                          main code 10000 coarse thin skull thick skull scalp front back rank cov first reg first main unmapped no sub-01 no ratings
fig3cd-task-theta-aifg                       R    .            .          .           .     .     .    .        .         .          .        .         .          .
fig3c-dbs-theta-aifg-stim                    P    .            .          .           .     .     .    .        .         .          .        N         N          .
fig3d-dbs-theta-aifg-resp                    R    .     .      .          .           .     .     P    .        .         .          .        N         N          .
fig3ef-dbs-specific-to-theta                 P    R     .      .          .           .     .     N    R        .         .          .        N         N          .
figs3-dbs-theta-left-favored                 R    .     .      N          N           .     N     .    .        .         N          N        N         P          .
discussion-dbs-theta-medial-lateral          R    P     .      .          .           .     .     .    .        .         .          .        .         P          .
results-aifg-largest-theta-effects           P    .            .          .           .     .     .    .        .         .          .        .         .          .
fig3g-theta-cluster-timing                   R    .     .      .          .           .     .     P    P        .         .          .        N         N          .
figs4a-dbs-theta-fz                          P    .     .      .          .           .     .     .    .        .         .          .        .         .          .
figs4a-no-interference-theta-fz              N    R     .      .          .           .     .     .    .        .         .          .        .         R          .
fig4c-dacc-erp-interference                
[... 138 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev/out; cl(){ sed 's/np.float64(\([-0-9.a-z]*\))/\1/g; s/np.int64(\([0-9]*\))/\1/g' $1.txt; }; echo "=48"; cl 048 | grep -A3 -E "^power (first|coarse|thin|thick|scalp|cap|rank|no)" | cut -c1-140; for i in 060 097 106 109; do echo "=== $i"; cl $i | cut -c1-330; done
```

```
=48
power coarse
   left aIFG     theta stim    365 to   674 ms  mass   115.7  p 0.002  q 0.022
    (0.4249869563155151, 0.42694893460267636, 'partially reproduced')
power thin skull
   left aIFG     theta stim    365 to   722 ms  mass   128.6  p 0.002  q 0.021
    (0.4913911682398141, 0.4936597056343443, 'partially reproduced')
power thick skull
   left aIFG     theta stim    374 to   722 ms  mass   128.7  p 0.001  q 0.014
    (0.4781103258549543, 0.4803175514280107, 'partially reproduced')
power scalp threshold
   left aIFG     theta stim    374 to   693 ms  mass   119.4  p 0.002  q 0.017
    (0.4382677987003749, 0.44029108880900997, 'partially reproduced')
power cap to front
   left aIFG     theta stim    384 to   674 ms  mass    86.5  p 0.004  q 0.032
    (0.3984252715457954, 0.4002646261900091, 'partially reproduced')
power cap to back
   left aIFG     theta stim    326 to   683 ms  mass   123.6  p 0.001  q 0.013
    (0.4913911682398141, 0.4936597056343443, 'partially reproduced')
power rank covariance
[... 177 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev/out; cl(){ sed 's/np.float64(\([-0-9.a-z]*\))/\1/g; s/np.int64(\([0-9]*\))/\1/g' $1.txt; }; cl 075 | grep -E "fz "; cl 078 | grep -E "^fz (no|with|10|code)"; for i in 091 100 103 112 119 122; do echo "=== $i"; cl $i | cut -c1-230; done; echo "== 094"; cl 094 | grep -E "^(DBS|erp)" | cut -c1-60; cl 094 | grep "^erp rank\|^erp cap to back" ; cl 116 | grep power | cut -c1-200; cl 128 | cut -c1-120; cat 016.txt
```

```
fz code [('stim', -186, 268, 0.0), ('stim', 529, 722, 0.019), ('resp', -701, -295, 0.0)] [] partially reproduced
fz without sub-01 [('resp', -566, -305, 0.018)] [] partially reproduced
fz no ratings [('stim', -12, 268, 0.024), ('resp', -720, -286, 0.0)] [('alpha', 'resp', -459, -305)] partially reproduced
fz 10000 [('stim', -12, 268, 0.027), ('resp', -720, -286, 0.0)] [('alpha', 'resp', -459, -305)] partially reproduced
fz code seed 0 | theta clusters with corrected p < 0.05: 0 | smallest theta p 0.06 corrected 0.06
fz code seed 1 | theta clusters with corrected p < 0.05: 0 | smallest theta p 0.063 corrected 0.063
fz code seed 2 | theta clusters with corrected p < 0.05: 0 | smallest theta p 0.05 corrected 0.05
fz code seed 3 | theta clusters with corrected p < 0.05: 0 | smallest theta p 0.059 corrected 0.059
fz code seed 4 | theta clusters with corrected p < 0.05: 0 | smallest theta p 0.046 corrected 0.061
fz 10000 seed 0 | theta clusters with corrected p < 0.05: 1 | smallest theta p 0.025 corrected 0.034
fz without sub-01 seed 0 | theta clusters with corrected p < 0.05: 0 | smallest theta p 0.084 corrected 0.126
fz no ratings seed 0 | theta clusters with corrected p < 0.05: 1 | smallest theta p 0.015 corrected 0.02
fz code:
=== 091
left dACC, corrected p < 0.05, five seeds:
   {'interference': [], 'dbs': [('stim', 1237, 1415)]} not reproduced
   {'interference': [], 'dbs': []} not reproduced
   {'interference': [], 'dbs': []} not reproduced
   {'interference': [], 'dbs': [('stim', 1237, 1415)]} not reproduced
   {'interference': [], 'dbs': [('stim', 1237, 1415)]} not reproduced
[... 174 more lines not kept]
```

**Agent calls Bash**

```bash
grep -c . $TMPDIR/dev/out/002.txt; grep -E "T1w|task-rest|\.white|participants" $TMPDIR/dev/out/002.txt | awk '{print $2}' | sort | tr '\n' ' '; cat > $TMPDIR/dev/text.py <<'E'
import json
p='entries/widge-2019/reproduce_widge_2019.ipynb'; n=json.load(open(p)); C={c['id']:c for c in n['cells']}
def e(i,a,b):
    s=''.join(C[i]['source']); assert s.count(a)==1,(i,a[:60],s.count(a)); C[i]['source']=s.replace(a,b).splitlines(keepends=True)
def tail(i,a,b):    # replace from a to the end of the cell
    s=''.join(C[i]['source']); assert s.count(a)==1,(i,a[:60]); C[i]['source']=(s[:s.index(a)]+b).splitlines(keepends=True)
e('cell-000','The dataset holds the behavior of all 14, the task EEG and MRI of eight and resting EEG of five.','The dataset holds the behavior of all 14, the anatomical MRI of ten, the task EEG and FreeSurfer files of eight and resting EEG of five.')
e('cell-033','(seen while preparing this version, not shown here), so that a first version of this notebook gave different clusters on different machines.','(seen while preparing this version, and not shown by any output here).')
e('cell-033','''The variants use the first seed of one claim per family (`fig3c-dbs-theta-aifg-stim`, `fig4c-dacc-erp-interference`, `figs4a-dbs-theta-fz`, `figs5ab-interference-erp-fcz`), except `code` and `10000`, which use the seeds of the claims:
''','''Each variant is run under the first seed of the claim it is shown for, the seed that decides the outcome of the main analysis, so that a difference between the two comes from the variant and not from another seed. `code`, `no ratings` and `first registration main mesh` are run under all five seeds of each claim. A result near a threshold can still differ by chance under any one seed.
''')
e('cell-033','`first registration`: sub-01 fitted to the scalp alone.','`first registration`: sub-01 fitted to the scalp alone. Compare it with `coarse`.\n- `first registration main mesh`: the same registration on the mesh of the main analysis, so that it differs from the main analysis in the registration of sub-01 alone.')
e('cell-048','Of the eight variants on the coarser mesh three give it (thicker skull, other scalp threshold, first registration) and five do not, and it is not significant without the mapping to the template, without sub-01 or without the ratings either, so the result is fragile.','''Without the ratings the corrected p is the same as in the main analysis under each of the five seeds. With sub-01 registered by the scalp alone it is 0.024 to 0.053, significant under four seeds. Of the eight variants on the coarser mesh seven give the cluster within tolerance (p = 0.017 to 0.049), and with the caps turned to the front it ends at 62 ms, which would be partial. It is not significant without the mapping to the template or without sub-01, so the result is close to the threshold and rests on that subject.''')
e('cell-051','The default coarser head model would also meet the criterion (8, 2 and 1), and turning the cap to the front or leaving out sub-01 would fail it (11, 7 and 7, and 2, 2 and 3).','Of the other variants only the caps turned to the back would meet the criterion (10, 0 and 2). The caps turned to the front (13, 7 and 6), no mapping to the template (3, 2 and 2) and leaving out sub-01 (1, 3 and 5) would fail it. Without the ratings the outcome is the same under four of the five seeds, and one (9, 2 and 1) would be reproduced.')
tail('cell-054','With sub-01 registered by the scalp alone','The result depends on the registration of sub-01. With this subject registered by the scalp alone and nothing else changed, the share is 45.6%, and 45.6 to 52.9% over the five seeds, above one half in one of them. It is also below one half with the default coarser head model (47.8%), the thinner skull (49.4%), another scalp threshold (46.6%) and without the mapping (44.0%). Without the ratings it is 57.4%, and 48.0 to 61.7% over the five seeds. Without sub-01 only one label, on the left, has a cluster.')
tail('cell-057',"With the normalization of the paper's code","With the normalization of the paper's code no cingulate label has a cluster, which would be partial, and the same holds under four of its five seeds. Without sub-01 only left pMFG 1 has one, which would be partial as well.")
tail('cell-063','Turning the cap by 10 degrees','Turning the cap by 10 degrees to the front or back puts the first share out of tolerance (89.0 and 90.3%). Leaving out the ratings gives the same shares as the main analysis (86.0 and 88.9%). Without sub-01, and without the mapping to the template, there is no stimulus-locked cluster to measure.')
tail('cell-069','The non-phase-locked part is the larger in 7','The non-phase-locked increase is larger than the size of the phase-locked change in 6 of the 8 subjects. In sub-05 there is no increase (0.00 dB), and in sub-02 there is a decrease of 0.65 dB.')
e('cell-075','(smallest corrected p 0.168)','(smallest corrected p 0.126)')
e('cell-076','where the paper says at least 2 minutes, so','where the Methods say at least 2 minutes in one place (resting-state data) and 1 minute each with eyes open and closed in another (Experimental protocol), so')
e('cell-078','The paper says that five subjects had at least 2 min with DBS ON and OFF.','The paper says "at least 2 min" of eyes-open data per state in one place and "1 min each of eyes-open and eyes-closed" after each task block in another.')
e('cell-091','every variant has some (3 to 17)','every variant has some (6 to 18)')
tail('cell-094','Four of the five seeds give them','''Left mCC and left SFG have a cluster under four of the five seeds, right mCC under the first only, and one seed gives none. With 10,000 permutations none is significant, which would be not reproduced. The result also depends on the registration of sub-01. With this subject registered by the scalp alone and nothing else changed, no midline label has a cluster under four of the five seeds, and left mCC has one under the other. The thicker skull, another scalp threshold, the caps turned to the back, the covariance shrunk in the rank space and no mapping to the template give none either. The default coarser head model and the thinner skull give clusters in dACC and mCC, not in SFG. With the caps turned to the front and without sub-01 all three midline labels have a cluster. Leaving out the ratings gives the same outcome under each seed.''')
e('cell-100','Without the ratings the outcome is the same, and without sub-01 only one of the two time-locks has a cluster.','Without the ratings and without sub-01 the outcome is the same.')
tail('cell-103','Of the variants only the covariance','No variant changes the outcome, as DBS has evoked potential clusters under each of them (in 1 to 7 labels). The interference clusters depend on the registration of sub-01. With this subject registered by the scalp alone and nothing else changed, there are none under four of the five seeds. As the evoked potentials depend on the substitute head models, the failure cannot be assigned to the paper.')
tail('cell-106','Three variants have such a cluster','Five variants have such a cluster under the first seed (the default coarser head model, the thicker skull, another scalp threshold, the caps turned to the front and the covariance shrunk in the rank space), so the absence is close to the threshold.')
e('cell-109','where all 6 clusters are inside','where all 4 clusters are inside')
e('cell-119','which would be reproduced.','which would be reproduced; the same holds under four of the five seeds of the cluster test that sets the window.')
C['cell-125a']['source']='''## 9. How the outcomes depend on the choices

Every claim on the regressions, judged under each variant of section 4 with the first seed of that claim, as in the main analysis (R reproduced, P partially reproduced, N not reproduced; a dot where the variant gives the outcome of the main analysis). The `code` column has the power normalization of the paper's code, and `10000` the main analysis with 10,000 permutations, run for the claims whose outcome changes with the seed and those that share their tests. `first reg` is the first registration of sub-01 on the coarser mesh, to be compared with `coarse`, and `first main` the same on the mesh of the main analysis. `without sub-01` and `no ratings` change the regressions only, so the clinical correlations use all subjects there. A variant that does not touch the test of a claim repeats the main analysis. The second table gives the outcome under each of the five seeds, for the analyses run under all five. The main analysis under the first seed decides the outcomes.'''.splitlines(keepends=True)
C['cell-125c']['source']='''What the tables show:

- **Power normalization.** With the version of the paper's code, `fig3ef-dbs-specific-to-theta`, `figs4a-no-interference-theta-fz`, `figs6-theta-rt-correlation` and `fig5d-theta-response-auc` would be reproduced, and `discussion-dbs-theta-medial-lateral` only in part. For the last two of these that rest on seeds, `fig5d-theta-response-auc` and `discussion-dbs-theta-medial-lateral`, this holds under four of the five.
- **Permutations.** With 10,000 permutations, of the claims run, only `fig4g-interference-arousal-only` changes. Its interference clusters are then not significant.
- **Ratings.** Leaving the norms out changes no outcome under the first seed. Over the five seeds it differs from the main analysis under the same seed twice, in `fig3ef-dbs-specific-to-theta` (one seed, reproduced) and `figs3-dbs-theta-left-favored` (one seed, not reproduced), both near a limit.
- **Registration of sub-01.** With nothing else changed (`first main`), the first registration changes `figs3-dbs-theta-left-favored` and `fig4g-interference-arousal-only`, both to not reproduced, under the first seed and under four of the five. These two outcomes rest on the corrected registration.
- **Head models and other registrations.** No variant of the head model, the registration or the covariance changes `fig3cd-task-theta-aifg`, `fig3c-dbs-theta-aifg-stim`, `discussion-dbs-theta-medial-lateral`, `results-aifg-largest-theta-effects`, `fig4ef-no-dbs-effect-on-erp`, `fig3g-dbs-separate-from-interference`, `figs6-theta-rt-correlation`, `fig5c-theta-madrs-correlation` or `fig5d-theta-response-auc`. At least one changes `fig3d-dbs-theta-aifg-resp`, `fig3ef-dbs-specific-to-theta`, `figs3-dbs-theta-left-favored`, `fig3g-theta-cluster-timing`, `fig4c-dacc-erp-interference`, `fig4g-interference-arousal-only`, `figs1-no-eeg-dbs-interference-interaction` and `figs7-interference-alpha-beta-timing`.
- **sub-01.** Without this subject left aIFG has no significant DBS theta cluster, although the difference has the same sign in the other seven. The DBS theta results in left aIFG rest on it to a large part.'''.replace('For the last two of these that rest on seeds, `fig5d-theta-response-auc` and `discussion-dbs-theta-medial-lateral`, this holds under four of the five.','For `fig5d-theta-response-auc` and `discussion-dbs-theta-medial-lateral` this holds under four of the five seeds.').splitlines(keepends=True)
e('cell-127',"a fit to the scalp alone turns it by 20 degrees.","a fit to the scalp alone turns it by 20 degrees. The outcomes of `figs3-dbs-theta-left-favored` and `fig4g-interference-arousal-only` rest on this choice (section 9).")
e('cell-127','label files without coordinates and resting recordings shorter than stated.','label files without coordinates, and resting recordings of 61 to 106 s where the paper gives two different lengths.')
json.dump(n,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')
E
python3 $TMPDIR/dev/text.py && grep -n "—\| rather" entries/widge-2019/*.ipynb entries/widge-2019/*.py | head; date -u
```

```
117
derivatives/freesurfer/sub-01/anat/surf/lh.white derivatives/freesurfer/sub-01/anat/surf/rh.white derivatives/freesurfer/sub-02/anat/surf/lh.white derivatives/freesurfer/sub-02/anat/surf/rh.white derivatives/freesurfer/sub-03/anat/surf/lh.white derivatives/freesurfer/sub-03/anat/surf/rh.white derivatives/freesurfer/sub-04/anat/surf/lh.white derivatives/freesurfer/sub-04/anat/surf/rh.white derivatives/freesurfer/sub-05/anat/surf/lh.white derivatives/freesurfer/sub-05/anat/surf/rh.white derivatives/freesurfer/sub-11/anat/surf/lh.white derivatives/freesurfer/sub-11/anat/surf/rh.white derivatives/freesurfer/sub-13/anat/surf/lh.white derivatives/freesurfer/sub-13/anat/surf/rh.white derivatives/freesurfer/sub-14/anat/surf/lh.white derivatives/freesurfer/sub-14/anat/surf/rh.white participants.tsv sub-01/anat/sub-01_T1w.nii.gz sub-01/eeg/sub-01_task-rest_acq-dbsoff_channels.tsv sub-01/eeg/sub-01_task-rest_acq-dbsoff_eeg.fif sub-01/eeg/sub-01_task-rest_acq-dbson_channels.tsv sub-01/eeg/sub-01_task-rest_acq-dbson_eeg.fif sub-02/anat/sub-02_T1w.nii.gz sub-02/eeg/sub-02_task-rest_acq-dbsoff_channels.tsv sub-02/eeg/sub-02_task-rest_acq-dbsoff_eeg.fif sub-02/eeg/sub-02_task-rest_acq-dbson_channels.tsv sub-02/eeg/sub-02_task-rest_acq-dbson_eeg.fif sub-03/anat/sub-03_T1w.nii.gz sub-04/anat/sub-04_T1w.nii.gz sub-04/eeg/sub-04_task-rest_acq-dbsoff_channels.tsv sub-04/eeg/sub-04_task-rest_acq-dbsoff_eeg.fif sub-04/eeg/sub-04_task-rest_acq-dbson_channels.tsv sub-04/eeg/sub-04_task-rest_acq-dbson_eeg.fif sub-05/anat/sub-05_T1w.nii.gz sub-09/anat/sub-09_T1w.nii.gz sub-09/eeg/sub-09_task-rest_acq-dbsoff_channels.tsv sub-09/eeg/sub-09_task-rest_acq-dbsoff_eeg.fif sub-09/eeg/sub-09_task-rest_acq-dbson_channels.tsv sub-09/eeg/sub-09_task-rest_acq-dbson_eeg.fif sub-11/anat/sub-11_T1w.nii.gz sub-12/anat/sub-12_T1w.nii.gz sub-13/anat/sub-13_T1w.nii.gz sub-14/anat/sub-14_T1w.nii.gz sub-14/eeg/sub-14_task-rest_acq-dbsoff_channels.tsv sub-14/eeg/sub-14_task-rest_acq-dbsoff_eeg.fif sub-14/eeg/s
[... 1 more lines not kept]
```

**Agent**

Text is in place. Next, the README and `entry.yaml`, then the full clean run (about 29 minutes). I'll write the attempt record alongside it.

**Agent calls Bash**

```bash
python3 - <<'E'
p='entries/widge-2019/README.md'; s=open(p).read()
def r(a,b):
    global s; assert s.count(a)==1,a; s=s.replace(a,b)
r('capsule (ON and OFF), the task EEG and MRI of eight of them and resting EEG of five.','capsule (ON and OFF), the anatomical MRI of ten of them, the task EEG and FreeSurfer files of eight and\nresting EEG of five.')
r("help of the other subjects' caps, because its fiducials are unusable. The reasons","help of the other subjects' caps, because its fiducials are unusable, and the outcomes of\n`figs3-dbs-theta-left-favored` and `fig4g-interference-arousal-only` rest on that choice. The reasons")
r('It takes about 40 minutes.','It takes about 30 minutes.')
open(p,'w').write(s)
p='entries/widge-2019/entry.yaml'; s=open(p).read()
r('(ON and OFF), the task EEG and MRI of eight of them and resting EEG of five.','(ON and OFF), the anatomical MRI of ten of them, the task EEG and FreeSurfer files of eight and resting EEG of five.')
r('runtime_minutes: 40','runtime_minutes: 30'); open(p,'w').write(s)
E
date -u; timeout 3400 python3 tools/entry.py all entries/widge-2019 2>&1 | tail -25; date -u
```

**Agent calls Bash**

```bash
cp attempts/widge-2019-01.yaml $TMPDIR/dev/record0.yaml; cat > $TMPDIR/dev/record.py <<'E'
import yaml,json,re,os
P='attempts/widge-2019-01.yaml'; d=yaml.safe_load(open(os.environ['TMPDIR']+'/dev/record0.yaml'))
nb=json.load(open('entries/widge-2019/reproduce_widge_2019.ipynb')); K={}; cur=None
for c in nb['cells']:
    s=''.join(c['source'])
    for t in c['metadata'].get('tags',[]):
        if t.startswith('claim:'): cur=t[6:]
    if c['cell_type']=='markdown' and s.startswith('**Result:'): K[cur]=re.sub(r'^\*\*Result:.*?\*\* ','',s)
O={o['claim']:o for o in d['outcomes']}; changed=[]
for k,o in O.items():
    if k not in K: continue
    old=o['notes']; i=old.find(' Open question. '); new=K[k]+(old[i:] if i>=0 else '')
    if new!=old: changed.append(k); o['notes']=new
print('notes changed:',changed)
# deviations
n1=n2=0
for o in d['outcomes']:
    L=o.get('deviations',[])
    for i,x in enumerate(L):
        a='because the function of version 1.13 gave results that differed between processors. Both were decided from the caps and the covariance alone, before their effect on the claims was seen. The first registration is shown as a variant.'
        if a in x:
            L[i]=x.replace(a,'because the function of version 1.13 gave results that differed between processors. Both were decided from the caps and the covariance alone, before their effect on the claims was seen. No output shows this order or the difference between processors. The first registration is shown as a variant, on the coarser mesh and on that of the main analysis.'); n1+=1
        if 'where the paper says at least 2 min, so 54' in x:
            L[i]=x.replace('where the paper says at least 2 min, so','where the Methods say at least 2 min in one place and 1 min each with eyes open and closed in another, so'); n2+=1
print(n1,n2)
F=d['findings']
def f(i,a,b): assert a in F[i-1]['statement'],(i,a); F[i-1]['statement']=F[i-1]['statement'].replace(a,b)
f(3,'turns its cap to the back by 20 degrees.','turns its cap to the back by 20 degrees (shown in the cell tagged registration).')
f(7,"The paper's preprocessing code masks two stretches of about this length in total.","The paper's preprocessing code (Preprocessing, cell 7, read and not run here) sets two stretches of one recording to zero, 384 to 394 s and 663 to 669 s, which are 16 s in total.")
F[7]['statement']='Of the 160 FreeSurfer label files, 142 have zero in place of all vertex coordinates. The other 18 are all of sub-01. The vertex numbers are valid, so tools that read coordinates fail and tools that read vertices work.'
x=F[8]; x.update(kind='paper_inconsistency',statement='The paper gives two lengths for the resting recordings, "at least 2 min of eyes-open resting-state data with DBS ON and OFF" (Methods, resting-state data) and "1 min each of eyes-open and eyes-closed resting data just after each task block" (Methods, Experimental protocol). The deposited recordings last 61 to 106 s, which fits the second. Five of the ten give fewer than the 60 epochs of 1 s without artifacts that the paper cut.'); x.pop('severity',None)
f(10,'and the correlations with response time have the paper\'s sign.',"and the correlations with response time have the paper's sign. One claim moves away from the paper, discussion-dbs-theta-medial-lateral, which would hold in part, as no cingulate label then has a DBS theta cluster.")
# round 1: what the verifier found missing in the record, and the replies it found unsupported
V=d['verifications'][0]; V['reviewed']+=' The verifier also read the small behavior and participants tables and tested the helper functions on synthetic data.'
P6=" (Problem 6) The EEG regressions use the published norms in place of the subjects' own ratings, and there is no variant without ratings for the EEG."
A6=' The notebook now says that the norms stand in for the ratings and shows a variant without them.'
R1={r['claim']:r for r in V['results']}
for k,o in O.items():
    if k not in('fig1c-interference-slows-rt','fig1d-dbs-speeds-rt','figs1d-no-dbs-interference-interaction') and any('Valence and arousal enter the model' in x for x in o.get('deviations',[])) and 'Problem 6' not in R1[k]['reason']:
        R1[k]['reason']+=P6
        if 'ratings' not in R1[k]['response']: R1[k]['response']+=A6
N=' The run of the first registration shown then was on the coarser mesh, so this reply was not supported by the outputs; round 2 has the run that supports it.'
for k in('figs3-dbs-theta-left-favored','fig4g-interference-arousal-only','fig3g-dbs-separate-from-interference'): R1[k]['response']+=N
# round 2
AG="Agrees. The outcome follows from the claim's criterion and the printed output."
R={k:[AG,'No change.'] for k in O}
S=' (Point 2a) The variants use the first seed of fig3c-dbs-theta-aifg-stim and the main result another seed, so effects of the seed are reported as effects of a variant.'
SR=' Each variant now runs under the first seed of the claim it is compared with, and the variant without ratings and the first registration on the main mesh under all five.'
def q(k,reason=None,resp=None):
    if reason: R[k][0]=reason
    if resp: R[k][1]=resp
q('fig1c-interference-slows-rt',AG+' (Round-1 point B9) Mostly resolved. Also leaving out trials after a miss gives 243 excluded, against 247 in the paper.','No change. The remaining four trials stay unexplained, and finding 11 asks the authors.')
q('fig3cd-task-theta-aifg','Agrees. The assumption, that the sentence is about all trials together, is stated and reasonable. The paper\'s own OFF curve dips below zero, which supports it.')
q('fig3c-dbs-theta-aifg-stim',AG+' The DBS theta result in left aIFG depends on sub-01. Without this subject there is no stimulus-locked cluster (cell 48), and the notebook says this.','No change of outcome. Added the first registration of sub-01 on the main mesh (365 to 664 ms, 41% of the period).')
q('fig3d-dbs-theta-aifg-resp','Agrees. It passes in 3 of 5 seeds, and corrected p is 0.039 with 10,000 permutations (cell 51). It is correctly marked seed sensitive.'+S+' "It is not significant without the ratings either" is unsupported, as the main analysis also fails under that seed (corrected p 0.056).','No change of outcome.'+SR+' Without the ratings the corrected p is the same as in the main analysis under every seed, and the sentence is corrected. Seven of the eight variants on the coarser mesh now give the cluster within tolerance, where three did under the other seed.')
q('fig3ef-dbs-specific-to-theta',AG+S,'No change of outcome.'+SR+' The default coarser head model no longer meets the criterion (10, 3 and 1), so that sentence is corrected.')
q('figs3-dbs-theta-left-favored','Agrees. It holds under all five seeds, with a lowest left share of 50.1% (cell 57).'+S+' Under the seed of the variants the main clusters give 50.5%. (Point 2b) The change of outcome is credited to the registration of sub-01 without support. The noise covariance changed in the same round, and on the coarse mesh the correction moves the share from 48.5% to 50.0%, both not reproduced. The first version gave 45.4%, not 48.5%.','No change of outcome.'+SR+' The run on the main mesh that changes the registration alone gives a left share of 45.6%, against 57.4% with the corrected one, and is above one half in one of five seeds. It has the new covariance and is close to the 45.4% of the first version, so the change of outcome does come from the registration. The conclusion and the Summary now say that the outcome rests on it, and the sentence on the first version is removed.')
q('discussion-dbs-theta-medial-lateral',AG+S,'No change of outcome.'+SR+" The conclusion now says that the partial outcome with the code's normalization holds under four of the five seeds.")
q('results-aifg-largest-theta-effects','Agrees. The assumption, that the task effect is measured from 0 to 400 ms, is stated and reasonable. The outcome is the same in every variant.')
q('fig3g-theta-cluster-timing',AG+S+' "Leaving out the ratings does so for the second (99.5%)" is unsupported, as the main clusters under the same seed imply about 99.5% as well. The shift comes from the seed.','No change of outcome.'+SR+' Without the ratings the shares are those of the main analysis (86.0 and 88.9%), and the sentence is corrected.')
q('figs2cd-theta-non-phase-locked',AG+' (Point 2c) "The larger in 7 of the 8 subjects" holds for absolute size only. By the criterion\'s comparison, an increase, it is 6 of 8, because sub-02 shows a decrease of 0.65 dB (cell 72).','No change of outcome. The count is now printed by the criterion\'s comparison, and the conclusion gives 6 of 8.')
q('figs4a-no-interference-theta-fz',resp='No change of outcome. The variants now use this claim\'s seed, so the smallest corrected p without sub-01 is 0.126 and not 0.168.')
q('figs4b-resting-theta-unchanged',AG+' (Point 2c, finding 9) The Methods also say "1 min each of eyes-open and eyes-closed", which fits recordings of 61 to 106 s.','No change of outcome. The section on the resting state, the deviation and finding 9 now give both lengths.')
q('figs4c-resting-theta-per-subject','Agrees. The assumption, that a change means p < 0.05 over a subject\'s epochs, is stated and reasonable. It decides the outcome, because the 1 dB reading gives the paper\'s counts, and the notes say so.')
q('fig3g-dbs-separate-from-interference',AG+' (Point 2b) "With the corrected registration interference has midline clusters" is not supported. Cell 106 shows the opposite on the coarse mesh, 2 labels with the first registration and 0 with the corrected one. Failures on source evoked potentials still cannot be assigned to the paper, and the notebook says this.','No change of outcome.'+SR+' On the main mesh, with the registration alone changed, interference has no evoked potential cluster under four of the five seeds with the first registration and has some under four of the five with the corrected one. Under this claim\'s seeds the coarser mesh agrees (none, against 3 labels). The covariance shrunk in the rank space, which would have been reproduced under the other seed, is not under this one, and the conclusion is corrected.')
q('figs1-no-eeg-dbs-interference-interaction','Agrees. It fails in 3 of 5 seeds. The claim\'s first seed (0.060) and 10,000 permutations (0.068) support the outcome (cell 109).','No change of outcome.'+SR+' Five variants now have a cluster under the first seed, where three had one under the other, and the conclusion says that the absence is close to the threshold.')
q('fig4c-dacc-erp-interference',AG+' Failures on source evoked potentials still cannot be assigned to the paper, and the notebook says this.','No change of outcome. Added the first registration of sub-01 on the main mesh, which has no interference cluster in left dACC.')
q('fig4ef-no-dbs-effect-on-erp',AG+' Failures on source evoked potentials still cannot be assigned to the paper. The notebook says this in its Summary.','No change of outcome.'+SR+' Every variant still has DBS clusters (6 to 18).')
q('fig4g-interference-arousal-only','Agrees. This is right under the protocol\'s seed rule, but it is the weakest outcome. The 10,000-permutation run gives not reproduced (cell 97), and the notes say so. (Point 2b) The change of outcome is credited to the registration of sub-01 without support. On the coarse mesh the first registration has clusters in left and right mCC (partial) and the corrected one has none (not reproduced). (Point 2c) "Four of the five seeds give them" is true of left mCC and left SFG only. Right mCC appears under the first seed only.','No change of outcome.'+SR+' On the main mesh, with the registration alone changed, the first registration gives not reproduced under four of the five seeds and the corrected one partial under four of the five, so the change of outcome does come from the registration. Under this claim\'s seed the coarser mesh shows the same direction. The conclusion and the Summary now say that the outcome rests on it, and the sentence on the seeds is corrected.')
q('figs5cd-dbs-erp-fcz',resp='No change of outcome. Under this claim\'s seed both time-locks keep a cluster without sub-01, and the conclusion is corrected.')
q('figs7-interference-alpha-beta-timing','Agrees. The outcome rests on a rule this attempt added. The rule is now stated, and so is the strict reading (not reproduced).','No change of outcome. The variants now use this claim\'s seed, and the count with the caps turned to the back is corrected (4 clusters).')
q('fig5d-theta-response-auc',resp="No change of outcome. The conclusion now says that the match with the code's normalization holds under four of the five seeds.")
for k in('figs1a-valence-effect','figs1b-arousal-effect','figs1c-model-selection','fig2b-eefrt-press-rate-unchanged','fig2c-eefrt-choice-rt-slower','fig2d-eefrt-every-subject-slower','figs2a-no-practice-effect'): R[k][0]='Agrees with the stated outcome, blocked.'
for k in R: assert k in O,k
d['verifications']=[V,dict(date='2026-12-26',kind='agent',by=V['by'],reviewed='''Round 2. The full executed notebook after the round-1 revision, with its conclusions and summary, the README, the claims file and the attempt record. The verifier did not run the notebook. It agrees with all 39 outcomes, finds the three assumptions stated and reasonable, and found no misreading of the paper in the claims file that bears on an outcome, so there is no question for a reader. No finding is rated critical and the verifier would raise none to critical, so the round has no findings to record. It says that finding 3 is correctly major. The points on single claims are under the claims below, and these are answered here. On findings, finding 3 now names the cell that shows the 20-degree turn. Finding 8 rested on 24 of the label files and now covers all 160. Finding 9 cited one of two lengths the paper gives for the resting recordings, and "data_missing" was doubtful as its kind; it is now an inconsistency of the paper. Finding 10 now also names the claim that moves away from the paper. Finding 7 now cites the place in the paper's code. On the text, the README and the notebook now say that the MRI is of ten subjects and the README gives the run time measured. Section 9 of the notebook is rewritten on variants that use the seed of each claim, and no longer says that the ratings change two outcomes. The verifier noted two omissions in the record of round 1, which are now added there. It could not check from the outputs that the changes of round 1 were decided before their effect on the claims was seen, nor that MNE-Python 1.13 differs between processors, and the deviations now say that no output shows these.''',results=[dict(claim=k,agrees=True,outcome=O[k]['outcome'],reason=R[k][0],response=R[k][1]) for k in O])]
class D(yaml.SafeDumper): pass
yaml.safe_dump(d,open(P,'w'),sort_keys=False,allow_unicode=True,width=110)
t=open(P).read(); print('emdash' if '—' in t else 'ok', 'rather' in t, len(R))
E
python3 $TMPDIR/dev/record.py; git diff --stat attempts; python3 - <<'E'
import yaml
a=yaml.safe_load(open('attempts/widge-2019-01.yaml'))
for r in a['verifications'][0]['results'][11:14]: print(r)
E
```

```
Sat Dec 26 20:52:06 UTC 2026
Installed kernelspec registry-widge-2019 in executed/widge-2019/.venv/share/jupyter/kernels/registry-widge-2019
0 error(s)
pass  reproduce_widge_2019.ipynb  (1612 s)
Sat Dec 26 21:19:13 UTC 2026
```

```
notes changed: ['fig3d-dbs-theta-aifg-resp', 'fig3ef-dbs-specific-to-theta', 'figs3-dbs-theta-left-favored', 'discussion-dbs-theta-medial-lateral', 'fig3g-theta-cluster-timing', 'figs2cd-theta-non-phase-locked', 'figs4a-no-interference-theta-fz', 'fig3g-dbs-separate-from-interference', 'figs1-no-eeg-dbs-interference-interaction', 'fig4ef-no-dbs-effect-on-erp', 'fig4g-interference-arousal-only', 'figs5cd-dbs-erp-fcz', 'figs7-interference-alpha-beta-timing', 'fig5d-theta-response-auc']
20 1
ok False 39
 attempts/widge-2019-01.yaml | 1858 +++++++++++++++++++++++++------------------
 1 file changed, 1102 insertions(+), 756 deletions(-)
{'claim': 'fig3ab-task-theta-peak-fz', 'agrees': True, 'outcome': 'partially_reproduced', 'reason': 'Fz is above baseline (2.44 and 2.37 dB) but ranks 3 of 46 in both windows. The maxima, AF1 and AFz, are next to Fz.', 'response': 'No change.'}
{'claim': 'fig3cd-task-theta-aifg', 'agrees': True, 'outcome': 'reproduced', 'reason': "With all trials, power is above baseline at 100% of samples. OFF alone dips to -0.07 dB at 8 to 27 ms. This rests on reading (a), which the claims file favors. (Problem 6) The EEG regressions use the published norms in place of the subjects' own ratings, and there is no variant without ratings for the EEG.", 'response': 'No change of outcome. With the corrected registration of sub-01, OFF is below zero at seven samples and not three. The notebook now says that the norms stand in for the ratings and shows a variant without them.'}
{'claim': 'fig3c-dbs-theta-aifg-stim', 'agrees': True, 'outcome': 'partially_reproduced', 'reason': "One cluster, 365 to 664 ms, covers 41% of the period under all five seeds. The code variant covers 82%. Both are below 90%. (Problem 2) Skull thickness, scalp threshold and registration were never varied. (Problem 3) No cluster result was run without sub-01, which has the largest left aIFG theta change. (Problem 6) The EEG regressions use the published norms in place of the subjects' own
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import os
p=os.environ['TMPDIR']+'/dev/record.py'; s=open(p).read()
a="'figs1d-no-dbs-interference-interaction') and any("; assert s.count(a)==1
s=s.replace(a,"'figs1d-no-dbs-interference-interaction','fig3cd-task-theta-aifg','results-aifg-largest-theta-effects','figs6-theta-rt-correlation') and any(")
a="q('discussion-dbs-theta-medial-lateral',AG+S,"; assert s.count(a)==1
s=s.replace(a,"q('discussion-dbs-theta-medial-lateral',None,"); open(p,'w').write(s)
E
python3 $TMPDIR/dev/record.py
python3 - <<'E'
import json,os,re
n=json.load(open('executed/widge-2019/reproduce_widge_2019.ipynb')); src=json.load(open('entries/widge-2019/reproduce_widge_2019.ipynb')); O=os.environ['TMPDIR']+'/dev/out/'
assert [''.join(c['source']) for c in n['cells']]==[''.join(c['source']) for c in src['cells']]
for i,c in enumerate(n['cells']):
    if c['cell_type']!='code': continue
    t=''.join(''.join(o.get('text',[])) for o in c['outputs'] if o['output_type']=='stream'); d=open(f'{O}{i:03d}.txt').read()
    if t.strip()!=d.strip(): print('DIFF',i,[(a[:150],b[:150]) for a,b in zip(t.split('\n'),d.split('\n')) if a!=b][:3])
    if any(o['output_type']=='error' for o in c['outputs']): print('ERROR',i)
print('compared')
E
cat executed/widge-2019/result.json; python3 tools/entry.py check entries/widge-2019; ls tests | head; ls tools/*check* ; python3 tools/claims_check.py --help 2>&1 | head -5; git status --short | grep -v "^?? \.\|^?? n-\|^?? ov"
```

**Agent calls Bash**

```bash
python3 - <<'E'
import yaml
d=yaml.safe_load(open('attempts/widge-2019-01.yaml')); import collections
print(collections.Counter(o['outcome'] for o in d['outcomes']))
for o in d['outcomes']:
    if o['claim'] in('fig3d-dbs-theta-aifg-resp','figs3-dbs-theta-left-favored','fig4g-interference-arousal-only','fig3g-dbs-separate-from-interference','fig3g-theta-cluster-timing','figs2cd-theta-non-phase-locked','results-aifg-largest-theta-effects'): print('\n',o['claim'],o['outcome'],o.get('seed_sensitive'),'\n ',o['notes'])
old=yaml.safe_load(open(__import__('os').environ['TMPDIR']+'/dev/record0.yaml')); print([o['claim'] for o,p in zip(d['outcomes'],old['outcomes']) if (o['outcome'],o.get('measured'))!=(p['outcome'],p.get('measured'))])
for i,f in enumerate(d['findings'],1): print(i,f['kind'],f.get('severity'),f['statement'][:110])
E
```

```
notes changed: ['fig3d-dbs-theta-aifg-resp', 'fig3ef-dbs-specific-to-theta', 'figs3-dbs-theta-left-favored', 'discussion-dbs-theta-medial-lateral', 'fig3g-theta-cluster-timing', 'figs2cd-theta-non-phase-locked', 'figs4a-no-interference-theta-fz', 'fig3g-dbs-separate-from-interference', 'figs1-no-eeg-dbs-interference-interaction', 'fig4ef-no-dbs-effect-on-erp', 'fig4g-interference-arousal-only', 'figs5cd-dbs-erp-fcz', 'figs7-interference-alpha-beta-timing', 'fig5d-theta-response-auc']
20 1
ok False 39
DIFF 3 [('minutes so far: 10.9', 'minutes so far: 10.6')]
DIFF 38 [('minutes so far: 26.4', 'minutes so far: 15.5')]
DIFF 135 [('minutes in all: 26.8', 'minutes in all: 15.9')]
compared
{
 "entry": "widge-2019",
 "python": "3.13",
 "results": [
  {
   "notebook": "reproduce_widge_2019.ipynb",
   "ok": true,
   "seconds": 1612,
   "error": null
  }
 ]
}
0 error(s)
[... 22 more lines not kept]
```

```
Counter({'reproduced': 17, 'not_reproduced': 8, 'blocked': 7, 'partially_reproduced': 7})

 fig3d-dbs-theta-aifg-resp reproduced True 
  Left aIFG has a positive DBS theta cluster from -179 to 91 ms around the response, within 50 ms of the paper's limits, with corrected p = 0.042. The p-value is close to the threshold. Under the claim's five seeds it is 0.042, 0.036, 0.031, 0.051 and 0.056, so the last two give no significant cluster, and with 10,000 permutations it is 0.039. The code's normalization gives the cluster under all five seeds (-189 to 101 ms, p = 0.016 to 0.035). Without the ratings the corrected p is the same as in the main analysis under each of the five seeds. With sub-01 registered by the scalp alone it is 0.024 to 0.053, significant under four seeds. Of the eight variants on the coarser mesh seven give the cluster within tolerance (p = 0.017 to 0.049), and with the caps turned to the front it ends at 62 ms, which would be partial. It is not significant without the mapping to the template or without sub-01, so the result is close to the threshold and rests on that subject.

 figs3-dbs-theta-left-favored reproduced None 
  Six labels have a DBS theta cluster, three of them on the right, and the left labels hold 57.4% of the summed duration, above the half the criterion asks for. The five seeds give 57.4, 61.7, 50.1, 53.6 and 51.1%, and 10,000 permutations 53.6%, so the margin is small. With the normalization of the paper's code the left share is 86.7 to 92.7%. The result depends on the registration of sub-01. With this subject registered by the scalp alone and nothing else changed, the share is 45.6%, and 45.6 to 52.9% over the five seeds, above one half in one of them. It is also below one half with the default coarser head model (47.8%), the thinner skull (49.4%), another scalp threshold (46.6%) and without the mapping (44.0%). Without the ratings it is 57.4%, and 48.0 to 61.7% over the five seeds. Without sub-01 only one label, on the left, has a 
[... 32 more lines not kept]
```

**Agent calls Bash**

```bash
rm -rf $TMPDIR/dev $TMPDIR/code $TMPDIR/show.py $TMPDIR/show2.py; git status --short | grep "^ M\|^A\|^D"; git log --oneline | head -2; grep -c "—" attempts/widge-2019-01.yaml entries/widge-2019/README.md entries/widge-2019/entry.yaml; date -u
```

```
M attempts/widge-2019-01.yaml
 M entries/widge-2019/README.md
 M entries/widge-2019/afmsit.py
 M entries/widge-2019/entry.yaml
 M entries/widge-2019/reproduce_widge_2019.ipynb
05a95fba Agent run on widge-2019: verifier-2 (success)
attempts/widge-2019-01.yaml:0
entries/widge-2019/README.md:0
entries/widge-2019/entry.yaml:0
Sat Dec 26 21:19:47 UTC 2026
```

**Agent**

Round 2 is answered for `widge-2019-01`: no outcome changed and none is proposed for change. The counts stay at 17 reproduced, 7 partially reproduced, 8 not reproduced and 7 blocked. The final clean run passed in 27 minutes and the entry check gives 0 errors. Nothing is committed or pushed.

**Added to the analysis**
- **Seeds:** every variant now runs under the first seed of the claim it is compared with. This removes the mix-up of seed and variant effects the verifier found (2a).
- **Ratings:** leaving them out changes no outcome under the first seed, so the old statement that it changed two outcomes is gone. Across all five seeds it differs from the main analysis twice, once each in `fig3ef` and `figs3`.
- **Registration of sub-01:** I ran the first registration on the main mesh with nothing else changed, under five seeds. It gives not reproduced for both `figs3` and `fig4g` under four of the five seeds.
    - The registration does account for the outcome changes made in round 1, although the outputs shown then did not support that.
    - The notebook and README now say that these two outcomes rest on the corrected registration.

**Corrected**
- **Conclusions and notes:** 14 were rewritten to match the new numbers, along with section 9 and the Summary. For example, `figs2cd` now says 6 of 8 subjects, not 7.
- **Findings:**
    - Finding 3 names the cell that shows the 20-degree turn.
    - Finding 7 cites the place in the paper's code, which I checked.
    - Finding 8 covers all 160 label files, of which 142 have zero coordinates.
    - Finding 9 is now an inconsistency in the paper, which gives two lengths for the resting recordings.
    - Finding 10 names the claim that moves away from the paper.
- **Record:** round 2 is entered for all 39 claims, and the two omissions the verifier noted in round 1 are filled in.
- **README:** the MRI count (ten subjects) and the run time are fixed.

**Not done, and why**
- **Reader questions:** none were added, because the verifier found no misreading that bears on an outcome.
- **Critical findings:** none are recorded, because no finding is rated critical.
- **Two statements the outputs cannot show:** these are when the round-1 changes were decided, and that MNE-Python 1.13 differs between processors. The record now says so.
- **Other variants:** the head-model, mapping and without-sub-01 variants run under one seed per claim only. Five seeds for every variant would have brought the notebook to an estimated 45 minutes or more.

## End of run

42 turns, 126 minutes, $5.82 at API prices, result: success.
