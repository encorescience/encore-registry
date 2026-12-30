# lahijanian-2024 · verifier-2 · run 52737605191

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
find . -type f -not -path './.claude/*' | xargs ls -la; cat round-1-report.md; find . -name '*.y*ml' -not -path './.claude/*' | xargs cat; cat README.md
```

```
<persisted-output>
Output too large (108.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/093243f3-3d3d-44f4-af79-3ed756d7e25c/tool-results/bonbg58yg.txt

Preview (first 2KB):
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 30 11:13 ./.bash_profile
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 30 11:13 ./.bashrc
-rw-r--r-- 1 runner runner        0 Dec 30 11:43 ./.env
-rw-r--r-- 1 runner runner        0 Dec 30 11:43 ./.env.development
-rw-r--r-- 1 runner runner        0 Dec 30 11:43 ./.env.development.local
-rw-r--r-- 1 runner runner        0 Dec 30 11:43 ./.env.local
-rw-r--r-- 1 runner runner        0 Dec 30 11:43 ./.env.production
-rw-r--r-- 1 runner runner        0 Dec 30 11:43 ./.env.production.local
-rw-r--r-- 1 runner runner        0 Dec 30 11:43 ./.env.test
-rw-r--r-- 1 runner runner        0 Dec 30 11:43 ./.env.test.local
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 30 11:13 ./.gitconfig
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 30 11:13 ./.github
-rw-r--r-- 1 runner runner        0 Dec 30 11:43 ./.gitmodules
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 30 11:13 ./.idea
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 30 11:13 ./.mcp.json
-rw-r--r-- 1 runner runner        0 Dec 30 11:43 ./.npmrc
[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper *.md *.ipynb; cat round-1-report.md README.md
```

**Agent calls Read**

```json
{
 "file_path": "lahijanian-2024-01.yaml",
 "allow_large": true
}
```

```
1	schema_version: 3
2	id: lahijanian-2024-01
3	datasets:
4	- archive: openneuro
5	  id: ds005048
6	  version: 1.0.1
7	  doi: 10.18112/openneuro.ds005048.v1.0.1
8	  relation: primary
9	paper: doi:10.1038/s41598-024-63727-z
10	date: 2026-12-30
11	entry: lahijanian-2024
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 767 more lines not kept]
```

```
-rw-r--r-- 1 runner runner    6660 Dec 30 11:25 README.md
-rw-r--r-- 1 runner runner 1084551 Dec 30 11:25 reproduce_lahijanian_2024.ipynb
-rw-r--r-- 1 runner runner   11784 Dec 30 11:25 round-1-report.md

paper:
total 396
drwxr-xr-x 2 runner runner   4096 Dec 30 11:43 .
drwxr-xr-x 6 runner runner   4096 Dec 30 11:43 ..
-rw-r--r-- 1 runner runner 317183 Dec 30 11:43 10.1038-s41598-024-63727-z.supp-41598_2024_63727_MOESM1_ESM.pdf
-rw-r--r-- 1 runner runner  74422 Dec 30 11:43 10.1038-s41598-024-63727-z.txt
**Verifier report, round 1: doi:10.1038/s41598-024-63727-z on OpenNeuro ds005048 v1.0.1**

The claims file has 27 claims, and the notebook tests all of them. My outcomes are 18 reproduced, 7 partially reproduced, 2 not reproduced and 0 blocked. "Main" is the notebook's first row: deposited signals, O2a/O3a linear power, filter a.i.w1, O5a, O6a, O7a, O8a. Bracketed numbers are cell indices.

## A. Outcomes

| Claim | My outcome | Reason |
|---|---|---|
| fig1a-psd-peak-40hz | reproduced | [18] The rise is 3.94 dB, t = 6.91, p = 8e-8. The 38–42 Hz maximum is at 40 Hz in the stimulus and 39.45 Hz at rest. All readings agree. |
| fig1b-topography | reproduced | [20] Reading (a) holds, 2.80 against 1.67. Reading (b) fails everywhere: P8 ranks 3rd and P3 13th. |
[... 165 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "lahijanian-2024.yaml",
 "allow_large": true
}
```

```
1	# Claims for Lahijanian, Aghajan & Vahabi (2024), Sci. Rep., "Auditory gamma-band entrainment
2	# enhances default mode network connectivity in dementia patients", doi:10.1038/s41598-024-63727-z,
3	# on OpenNeuro ds005048.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
5	# 2026-12-30, protocol as stated in docs/protocol.md.
6	#
7	# Text read. The full text as served by PubMed Central (PMC11161471, open access JATS), in
8	# paper/10.1038-s41598-024-63727-z.txt, with Methods, legends and Discussion, and the
9	# supplement (MOESM1, PDF, Supplementary Tables 1 and 2). No PDF of the paper was supplied, so
10	# Figures 1 to 4 were read from the image files on the publisher's site. Values said below to be
11	# read from a figure are approximate and are never used as expected values.
12	#
13	# Code read. None. The paper links no analysis code. It names EEGLAB with DIPFIT (Methods, EEG
14	# recording and preprocessing; Source (dipole) localization), BrainNet Viewer, and "Makoto's
15	# preprocessing pipeline" (its reference 62), a public wiki page
16	# (eeglab.ucsd.edu/wiki/Makoto's_preprocessing_pipeline). About the first 200,000 of its 251,513
17	# characters were consulted, through a page summary, for the values in O1; the page is a living
18	# document and may differ from the version the authors used.
19	#
20	# Seen of the dataset. Its title ("40Hz Auditory Entrainment") and the registry's own archive
[... 561 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/d.py <<'E'
import json,sys
nb=json.load(open('reproduce_lahijanian_2024.ipynb'))
o=open('nb_dump.txt','w')
for i,c in enumerate(nb['cells']):
    o.write(f"\n##### [{i}] {c['cell_type']} {c['metadata'] or ''} {c.get('id')}\n"+''.join(c['source'])+'\n')
    for x in c.get('outputs',[]):
        o.write(f"--- out {x['output_type']} {x.get('metadata') or ''}\n")
        t=x.get('text') or x.get('data',{}).get('text/plain') or x.get('traceback') or ''
        o.write(''.join(t)+'\n')
E
python3 $TMPDIR/d.py; wc nb_dump.txt; grep -n '^#####' nb_dump.txt | cut -c1-150
```

```
2864  29382 243731 nb_dump.txt
2:##### [0] markdown  c000
58:##### [1] code {'execution': {'iopub.execute_input': '2026-12-30T11:14:41.918517Z', 'iopub.status.busy': '2026-12-30T11:14:41.918363Z', 'iopub.stat
84:##### [2] markdown  c002
89:##### [3] code {'execution': {'iopub.execute_input': '2026-12-30T11:14:54.894793Z', 'iopub.status.busy': '2026-12-30T11:14:54.894612Z', 'iopub.stat
159:##### [4] code {'execution': {'iopub.execute_input': '2026-12-30T11:14:55.711622Z', 'iopub.status.busy': '2026-12-30T11:14:55.711416Z', 'iopub.sta
204:##### [5] markdown  c005
220:##### [6] code {'execution': {'iopub.execute_input': '2026-12-30T11:14:56.917678Z', 'iopub.status.busy': '2026-12-30T11:14:56.917499Z', 'iopub.sta
297:##### [7] code {'execution': {'iopub.execute_input': '2026-12-30T11:15:06.626650Z', 'iopub.status.busy': '2026-12-30T11:15:06.626338Z', 'iopub.sta
326:##### [8] code {'execution': {'iopub.execute_input': '2026-12-30T11:15:11.494414Z', 'iopub.status.busy': '2026-12-30T11:15:11.494179Z', 'iopub.sta
337:##### [9] code {'execution': {'iopub.execute_input': '2026-12-30T11:15:15.979487Z', 'iopub.status.busy': '2026-12-30T11:15:15.979303Z', 'iopub.sta
350:##### [10] code {'execution': {'iopub.execute_input': '2026-12-30T11:15:22.855773Z', 'iopub.status.busy': '2026-12-30T11:15:22.855610Z', 'iopub.st
375:##### [11] code {'execution': {'iopub.execute_input': '2026-12-30T11:15:30.065649Z', 'iopub.status.busy': '2026-12-30T11:15:30.065484Z', 'iopub.st
396:##### [12] code {'execution': {'iopub.execute_input': '2026-12-30T11:15:41.227898Z', 'iopub.status.busy': '2026-12-30T11:15:41.227636Z', 'iopub.st
404:##### [13] markdown  c013
434:##### [14] code {'execution': {'iopub.execute_input': '2026-12-30T11:15:41.519841Z', 'iopub.status.busy': '2026-12-30T11:15:41.519465Z', 'iopub.st
446:##### [15] code {'execution': {'iopub.execute_input': '2026-12-30T11:22:58.465704Z', 'iopub.status.busy': '2026-12-30T11:22:58.465492Z', 'iopub.st
481:##### [16] code {'execution': {'iopub.e
[... 104 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "nb_dump.txt",
 "limit": 1010,
 "allow_large": true
}
```

```
1	
2	##### [0] markdown  c000
3	# Reproducing Lahijanian et al. (2024) from OpenNeuro ds005048
4	
5	**Paper.** Lahijanian M, Aghajan H, Vahabi Z (2024). Auditory gamma-band entrainment enhances default
6	mode network connectivity in dementia patients. *Scientific Reports* 14, 13153.
7	[doi:10.1038/s41598-024-63727-z](https://doi.org/10.1038/s41598-024-63727-z). The claims file was
8	written from the full text in PubMed Central (PMC11161471) and the supplement.
9	
10	**Dataset.** [OPENNEURO:ds005048](https://openneuro.org/datasets/ds005048/versions/1.0.1), snapshot
11	1.0.1, doi:10.18112/openneuro.ds005048.v1.0.1. The paper cites 1.0.0. The two snapshots hold the
12	same files with the same checksums, apart from `CHANGES` and `dataset_description.json` (shown
13	below), so every result here is also a result on 1.0.0. 1.0.1 is pinned because it is the
14	snapshot this attempt was asked to read and the newest one, and nothing the analysis uses differs.
15	The data check prints the start of the checksum of each recording read.
16	
17	**What it holds.** One preprocessed EEG recording for each of the 35 participants (19 channels,
18	250 Hz), with the ICA decomposition, the fitted dipoles and the event times. The 33 participants of
19	the paper are P1 to P35 without P6 and P13 (Methods, Participants).
20	
[... 990 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "nb_dump.txt",
 "offset": 1010,
 "limit": 900,
 "allow_large": true
}
```

```
1010	
1011	**Claim.** The 40 Hz phase locking value of P2P sites rises significantly from rest to stimulus.
1012	
1013	Source: Results, Entrainment-induced synchronization and connectivity in frontoparietal networks, paragraph 5; Figure 2b, right.
1014	
1015	##### [43] code {'execution': {'iopub.execute_input': '2026-12-30T11:23:05.920971Z', 'iopub.status.busy': '2026-12-30T11:23:05.920782Z', 'iopub.status.idle': '2026-12-30T11:23:05.928834Z', 'shell.execute_reply': '2026-12-30T11:23:05.927917Z'}, 'tags': ['claim:fig2b-p2p-increase']} c041
1016	table = PLV[["cleaning", "filter", "P2P rest", "P2P diff", "P2P t", "P2P p"]].copy()
1017	table["outcome"] = np.where((table["P2P t"] > 0) & (table["P2P p"] < 0.05), "reproduced", "not")
1018	print("paper: t(32) = 3.5254")
1019	print(table.to_string(index=False, float_format="%.4g"))
1020	verdicts(table, 0, "fig2b-p2p-increase")
1021	--- out stream 
1022	paper: t(32) = 3.5254
1023	   cleaning  filter  P2P rest  P2P diff  P2P t    P2P p    outcome
1024	  deposited  a.i.w1    0.3431  0.009781  1.974  0.05704        not
1025	  deposited a.ii.w1    0.3575   0.01371  2.306  0.02775 reproduced
1026	  deposited  b.i.w1    0.3248  0.006802  1.748  0.09007        not
1027	  deposited b.ii.w1    0.3485     0.017  2.709  0.01076 reproduced
1028	  deposited  a.i.w2    0.3717   0.02415  3.415 0.001749 reproduced
1029	   rejected  a.i.w1    0.3973  0.003686 0.8072   0.4255        not
[... 880 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "nb_dump.txt",
 "offset": 1910,
 "allow_large": true
}
```

```
1910	
1911	##### [91] markdown  c087
1912	**Result: reproduced, resting on an assumption.** The slope per trial is -0.0007 for F2F, -0.0023 for F2P and -0.0016 for P2P, none significant (p = 0.57, 0.11, 0.18). No reading finds a rise; the significant slopes that occur are declines, as for F2P over the ten trials of the long sessions (-0.0030, p = 0.0024). The slope test is the claims file's, as the paper names none.
1913	
1914	##### [92] markdown  c088
1915	## Around the stimulus
1916	
1917	Onset-locked time courses, averaged over each participant's trials and then over participants.
1918	
1919	##### [93] code {'execution': {'iopub.execute_input': '2026-12-30T11:23:17.587739Z', 'iopub.status.busy': '2026-12-30T11:23:17.587553Z', 'iopub.status.idle': '2026-12-30T11:23:18.584278Z', 'shell.execute_reply': '2026-12-30T11:23:18.583337Z'}, 'tags': ['onset-locked']} c089
1920	LOCKED = {}
1921	for cleaning, filt, stamp, trials in product(g.CLEANINGS, g.FILTERS, STAMPS, (None, 6)):
1922	    LOCKED[cleaning, filt, stamp, trials] = np.array([g.onset_locked(c, o["n_stim"], stamp, trials) for c, o in zip(course(cleaning, filt), res)])
1923	MAIN4 = (*MAIN, "end", None)
1924	T = g.EPOCH
1925	fig, axes = plt.subplots(2, 3, figsize=(12, 5.6), sharex=True)
1926	who = {"Normal": GROUP == "Normal", "MCI": GROUP == "MCI", "AD": np.char.endswith(GROUP.astype(str), "AD")}
1927	SHADE = {"Normal": "#257de0", "MCI": "#f47230", "AD": "#00b894"}
1928	w = (T >= -8) & (T <= 50)
1929	for k, name in enumerate(g.SETS):
[... 936 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "gamma40.py"
}
```

```
1	"""Loading and measures for the 40 Hz auditory entrainment EEG of OpenNeuro ds005048.
2	
3	Lahijanian, Aghajan & Vahabi (2024), Scientific Reports, doi:10.1038/s41598-024-63727-z.
4	
5	Each participant has one EEGLAB recording: 19 channels at 250 Hz, already preprocessed, in a .fdt
6	(float32 samples) and a .set file (MATLAB 7.3: ICA weights, dipoles, history). Files are streamed
7	into memory from the pinned snapshot; nothing is written to disk.
8	
9	Where the parameters come from. M and O numbers are those of claims/lahijanian-2024.yaml, whose
10	header takes the method from the paper (M) and lists the readings of what it leaves open (O).
11	
12	- Cleaning. `deposited` is the recording as deposited (O1, last sentence). `rejected` subtracts the
13	  ICs whose dipole has a residual variance of 15% or more or lies outside the brain (O1 reading a;
14	  Methods, EEG recording and preprocessing, "rejecting bad dipoles (sources) for further cleaning
15	  the data"). It is run because the deposited signals still hold every IC. "Inside the brain" is
16	  inside the innermost surface of the head model the files name (standard_vol.mat), or at most 1 mm
17	  outside it, and for a pair of symmetric dipoles the first is used; both are the defaults of
18	  EEGLAB's eeg_dipselect.m. That surface leaves out many shallow dipoles 1 to 4 mm outside it, so
19	  `rejected_rv`, a variant of this module, applies the residual variance alone.
20	- Normalisation to zero mean and unit variance per channel over the whole recording (M2).
[... 571 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/c.py <<'E'
import yaml,re,json,collections
a=yaml.safe_load(open('lahijanian-2024-01.yaml'));c=yaml.safe_load(open('lahijanian-2024.yaml'))
ids=[x['id'] for x in c['claims']];O={x['claim']:x for x in a['outcomes']}
print(len(ids),set(ids)==set(O),collections.Counter(x['outcome'] for x in O.values()))
print([f.get('severity') for f in a['findings']])
rd=open('README.md').read();rep=open('round-1-report.md').read()
nb=json.load(open('reproduce_lahijanian_2024.ipynb'));cells=nb['cells']
print('exec',[k.get('execution_count') for k in cells if k['cell_type']=='code'][:60])
summ=''.join(cells[120]['source'])
tags={t:i for i,k in enumerate(cells) for t in k['metadata'].get('tags',[])}
V={x['claim']:x for x in a['verifications'][0]['results']}
norm=lambda s:re.sub(r'\W+',' ',re.sub(r'\[\d+(, ?\d+)*\]|\*','',s)).strip()
for i in ids:
    o=O[i];l=[r for r in rd.splitlines() if f'(`{i}`)' in r][0];s=[r for r in summ.splitlines() if r.startswith(f'| {i} ')][0]
    star='*' in l.split('|')[-2]
    rr=[r for r in rep.splitlines() if r.startswith(f'| {i} ')][0].split('|')
    concl=''.join(cells[tags['claim:'+i]+1]['source'])
    n=re.sub(r'\s*(Question for the authors\..*?\?)|\s*Question for the authors\. The same.*$','',' '.join(o['notes'].split()))
    body=concl.split('**',2)[2]
    print(i,o['outcome'],bool(o.get('assumed')),star,s.split('|')[2:4],l.split('|')[-2],'| reason same',norm(rr[3])==norm(V[i]['reason']),V[i]['outcome']==rr[2].strip(' *'),'| notes==concl',norm(n)==norm(body), tags['claim:'+i], concl[:45])
    if norm(rr[3])!=norm(V[i]['reason']): print('   R:',rr[3],'\n   V:',V[i]['reason'])
    if norm(n)!=norm(body): print('   N:',n,'\n   C:',body)
E
python3 $TMPDIR/c.py
cd paper; grep -n -i -E "identical|P6|P13|further exam|between all sites|within each set|on both sides|bin|undershoot|normaliz|bad dipoles" *.txt | cut -c1-700
```

```
27 True Counter({'reproduced': 18, 'partially_reproduced': 7, 'not_reproduced': 2})
['major', 'minor', 'minor', 'minor', 'minor', 'minor', None, None, None, None, None, None]
exec [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51]
fig1a-psd-peak-40hz reproduced False False [' Reproduced ', ' no ']  Reproduced  | reason same True True | notes==concl True 18 **Result: reproduced.** Power at 40 Hz is 3.9
fig1b-topography reproduced False False [' Reproduced ', ' no ']  Reproduced  | reason same True True | notes==concl True 21 **Result: reproduced.** The eight named chann
discussion-temporal-lower reproduced False False [' Reproduced ', ' no ']  Reproduced  | reason same True True | notes==concl True 24 **Result: reproduced.** T7 and T8 have a mean
fig1c-es-fz-stimulus-vs-rest reproduced False False [' Reproduced ', ' no ']  Reproduced  | reason same True True | notes==concl True 27 **Result: reproduced.** ES at Fz is 3.27 in t
fig1c-es-variability reproduced True True [' Reproduced ', ' yes ']  Reproduced*  | reason same True True | notes==concl True 30 **Result: reproduced, resting on an assumptio
fig2b-rest-f2p-highest reproduced False False [' Reproduced ', ' no ']  Reproduced  | reason same True True | notes==concl True 37 **Result: reproduced.** At rest F2P has a PLV
fig2b-f2p-increase reproduced False False [' Reproduced ', ' no ']  Reproduced  | reason same True True | notes==concl True 40 **Result: reproduced.** F2P PLV rises by 0.06
fig2b-p2p-increase not_reproduced True True [' Not reproduced ', ' yes ']  Not reproduced*  | reason same True True | notes==concl True 43 **Result: not reproduced, resting on an assum
fig2b-f2f-no-increase reproduced False False [' Reproduced ', ' no ']  Reproduced  | reason same True True | notes==concl True 46 **Result: reproduced.** F2F PLV changes by 0.
fig2c-order-of-enhancement rep
[... 34 more lines not kept]
```

**Agent**

**Verifier report, round 2: doi:10.1038/s41598-024-63727-z on OpenNeuro ds005048 v1.0.1**

Counted from the claims file and the attempt record, there are 27 claims and 27 outcomes: 18 reproduced, 7 partially reproduced and 2 not reproduced. Bracketed numbers are notebook cell indices, counted from 0.

## 1. Outcomes and assumptions

**I agree with all 27 stated outcomes.** Each matches the printed main reading and the claims file's rule. The outcome and assumption flags also agree across the attempt record, the summary [120] and the README table.

**Outcomes without `assumed` (10).** This is right for all ten. Every claims-file reading that was run gives the same outcome in [18], [21], [24], [27], [37], [40], [46], [55], [69] and [100].

**Outcomes with `assumed: true` (17).** Each assumption is stated under `deviations`, and each is reasonable:

| Assumption | Comment |
|---|---|
| Passband ±0.5 Hz, order 2, one pass | Follows the claims file. The narrower band fits most printed statistics better [117], and the summary says so. |
| Deposited signals, no dipole rejection | Follows the last sentence of O1. See the note below. |
| ES per trial, 20 s segments | Supported by the Methods wording. |
| IC selection, kernel, atlas, network map | Choices of the claims file, stated as such. |
| Trials in Figure 4b, window stamp, AD grouping | Supported by the legend and the figure layout. |
| Slope test | A choice of the claims file, stated. |

**The signals assumption is described too favourably.**
- O1 says the paper's wording favours rejecting sources. It then says to use already preprocessed recordings as deposited.
- Cell [13] says the main settings "are the readings the claims file names as main, favoured or first". For O1 that is not accurate: the favoured reading is (a), rejection.
- With the main filter, moving to `rejected` changes 7 of the 20 phase locking outcomes [117]:
  - Partial to not reproduced: fig2c-only-40hz, fig4b-f2f-separates-ad, fig4b-group-order.
  - Reproduced to partial: fig2c-theta-alpha-peaks, fig2d-er-f2p-correlation, fig2d-er-p2p-correlation, fig4a-stimulus-above-rest-each-trial.

**Claims file.** I found no place where it misreads the paper.

## 2. Sentences against the printed outputs

The attempt record's notes repeat the notebook's conclusions word for word, apart from the added questions to the authors. The numbers in the "Result" conclusions, the summary and the README are supported, with the exceptions below.

**Not supported, or incomplete**

1. **`findings` 6 (units), cell [10].** "sub-02 is several times smaller than the others (median SD 0.77 against 4 to 9 in those shown)". The cell also shows sub-01 at 2.15, so the range shown is 2.15 to 9.42.
2. **`findings` 6, cell [10].** "channels.tsv gives n/a for the units and type of every channel". The cell prints only the units, and only for sub-01. The type column and the other 34 files are not shown.
3. **`findings` 3 (low-pass), cell [11].** "The eeg.json files list only a 1 Hz high-pass and a 50 Hz notch". The cell reads three of the 35 files. The low-pass itself is shown for all 35.
4. **Summary, cell [120].** "It would make the P2P rise, the 40 Hz peak of Figure 2c, the faster P2P sites and the group order reproduced, and F2P highest throughout partial." This omits fig4b-onset-latency, which moves from not reproduced to partial under the same filter ([97], [117]). It is one of only two failures, so it belongs in the list.
5. **fig4b-f2f-separates-ad, cell [109] and its note.** "The readings differ widely" hides the pattern.
   - Under reading (a) with 17 AD, all 20 deposited rows give partial and all 20 `rejected` rows give not reproduced [108].
   - The cleaning therefore decides the outcome, and the filter does not. The note's question to the authors asks about trials and filter but not about the signals.
6. **fig4a-no-cumulative-effect, cell [91] and its note.** "No reading finds a rise" should read "no significant rise". Some F2P slopes are slightly positive after rejection (0.0002 to 0.0004, p ≥ 0.79) [90].

**Supported, but the evidence is in another cell**
- `findings` 1 cites t = 1.97 and 0.81, which are in [33] and [43], not in the cell it names.
- `findings` 2 cites p = 0.58 and "none of the main measures goes with them". Both come from [119], for six measures in 33 participants.

**My round-1 reasons.** All 27 are in my own words, with only the cell numbers removed, and all 27 outcomes are recorded correctly. One of them was loosely worded by me: "No positive slope in any reading" (fig4a-no-cumulative-effect) should have been "no significant positive slope".

## 3. Round-1 points

| Point | Status |
|---|---|
| B1 filter decides outcomes | Resolved by [117] and the new wording, except for the onset-latency omission (section 2, item 4). |
| B2 cleaning decides outcomes, rank | Mostly resolved. The rank table and random removal [35] show that rank loss alone raises PLV. The P2P t runs from -1.34 to 2.37 under random removal. Section 2, item 5 remains. |
| B3 undershoot test | Resolved. An undershoot appears in both sets in every one of 5,000 chance draws [100], and the conclusion says so. |
| B4 latency uncertainty | Resolved by the bootstrap and chance levels in [97], [100] and [103]. |
| B5 missing spectrum readings | Resolved. All ten readings were run ([52], [55], [58]). |
| B6 reading counts | Resolved. dB rows are counted apart for every claim. |
| B7 forced partials | Resolved [30]. |
| B8 unequal resolution | Resolved. Stated in [13] and [28]. |
| B9 superior frontal region | Resolved. The wide variant gives 1.25 and the same outcome [76]. |
| B10 source baseline | Resolved for the main definition ([74], [76], [79]). |
| B11 dataset inconsistencies | Resolved as far as the data allow ([6], [119]). |

Of the checks I could not make in round 1, these are now settled:
- There are no placeholder dipoles, and all 60 pairs are mirror pairs [6].
- All 35 recordings have rank equal to their IC count, with a reconstruction error of at most 2.3e-7 of the SD [6].

**What remains that bears on a conclusion**
- The dependence of fig4b-f2f-separates-ad on the cleaning is not stated in its conclusion or note.
- The summary does not say that the narrower band turns the onset-latency failure into a partial.
- Cell [13] does not say that O1 names rejection as the reading favoured by the paper's wording.

None of these changes an outcome.

**Smaller remarks, with no effect on an outcome**
- The chance curves in [95] rotate each participant's whole time course, so they still contain misaligned stimulus responses. This can deepen the chance dips, so "at least as deep in 83 to 86%" [101] is not a pure noise level. The main point stands, since my round-1 test on pure smoothed noise also gave undershoots in over 99% of runs.
- "The named regions hold more of the responsive sources than that placement explains" [77] is tested only with the narrow superior frontal region. No chance level is given for the wide variant's 1.25.
- The order in which the main reading was chosen still cannot be shown. The notebook now says this [13].

## 4. Critical findings

**No finding is rated `critical`.** The six data findings are one `major` and five `minor`. The other six carry no severity.

I would not raise any of them to `critical`:
- **Finding 1 (dipoles not rejected), `major`:** right.
  - Cell [6] shows 152 of 619 ICs at 15% residual variance or more, no subtraction step in any history, and full reconstruction in all 35 files.
  - The files themselves reveal the problem through the stored ICs and residual variances, so it does not meet the definition of `critical`.
  - Its last sentences should add that the drop from t = 1.97 to 0.81 may partly reflect rank loss, as [44] says.
- **Findings 2 to 6, `minor`:** right. The wording of findings 3 and 6 needs the corrections in section 2.
- **Versions:** all six list 1.0.0 and 1.0.1. The finding cells read 1.0.1 only. Cell [12] shows that the two versions differ only in `CHANGES` and `dataset_description.json`, which supports both. No `fixed_in` is given.

## End of run

11 turns, 2 minutes, $2.01 at API prices, result: success.
