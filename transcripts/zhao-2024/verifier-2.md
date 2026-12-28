# zhao-2024 · verifier-2 · run 51038436899

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls -laR . | grep -v '^total' | head -80; wc -c $(find . -type f -size +0 | head -50)
```

```
.:
drwxr-xr-x 6 runner runner    4096 Dec 22 10:56 .
drwxr-xr-x 8 runner runner    4096 Dec 22 10:56 ..
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 22 10:49 .bash_profile
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 22 10:49 .bashrc
drwxr-xr-x 5 runner runner    4096 Dec 22 10:56 .claude
-rw-r--r-- 1 runner runner       0 Dec 22 10:56 .env
-rw-r--r-- 1 runner runner       0 Dec 22 10:56 .env.development
-rw-r--r-- 1 runner runner       0 Dec 22 10:56 .env.development.local
-rw-r--r-- 1 runner runner       0 Dec 22 10:56 .env.local
-rw-r--r-- 1 runner runner       0 Dec 22 10:56 .env.production
-rw-r--r-- 1 runner runner       0 Dec 22 10:56 .env.production.local
-rw-r--r-- 1 runner runner       0 Dec 22 10:56 .env.test
-rw-r--r-- 1 runner runner       0 Dec 22 10:56 .env.test.local
drwx------ 2 runner runner    4096 Dec 22 10:56 .git
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 22 10:49 .gitconfig
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 22 10:49 .github
-rw-r--r-- 1 runner runner       0 Dec 22 10:56 .gitmodules
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 22 10:49 .idea
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 22 10:49 .mcp.json
[... 67 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "round-1-report.md"
}
```

```
1	**Independent outcomes for the 35 claims in the claims file:** 30 reproduced, 1 partially reproduced, 2 not reproduced, 2 blocked. Every "reproduced" means the paper's statistics hold on its deposited figure values. The steps from recordings to those values were not tested.
2	
3	## A. Outcomes
4	
5	| Claim | Outcome | Reason |
6	|---|---|---|
7	| fig1bc-relabelling-likelihood | reproduced | Means rise for nose and neck. Frames p = 3.7e-10 and 1.1e-40; segments p = 0.0093 and 0.0024 (cell 20). |
8	| tables12-example-hmm | reproduced | Row 4 (animal 1795) matches all nine values within 10% (cell 22). |
9	| fig2a-same-state-highest | reproduced | The same state is highest in 15/15 sessions for each state. All relevant Tukey p ≈ 0 under both readings; 1→1 mean is 0.985 (cell 24). |
10	| fig2a-states23-less-persistent | reproduced | Means 0.985, 0.851, 0.906; ANOVA p = 1.4e-14; both pairs against state 1 p < 1e-7 (cell 26). |
11	| fig2-dwell-times | not_reproduced | At the deposit's 5 s step, reading (a) gives 361, 36.8 and 57.3 s. The order holds, but no value is within tolerance, which "partial" requires. Reading (b) is available for one session only (cell 28). |
12	| fig2a-2to3-over-3to2 | reproduced | 0.142 against 0.069; p = 1.2e-5 (a) and 3.7e-11 (b) (cell 30). |
13	| fig2b-output-symbols | reproduced | State 2 Hi/Lo is 0.737, and every pattern condition holds (cell 32). |
14	| fig2b-animal-1777-lohi | reproduced | 0.625 against 0.294 and 0.169; ANOVA p = 5.5e-5, both Tukey pairs p < 0.001, t test p = 4.5e-5 (cell 34). |
15	| fig3bcd-example-overlap | reproduced | By time, 94.9, 86.3 and 83.8%, recomputed from epochs (cell 36). By epoch count it fails (60 to 65%), but one reading suffices. |
16	| fig3e-overlap-five-sessions | reproduced | Means 89.3, 84.7 and 86.7%; p = 0.5431 (cell 38). State 3 is uncertain, see B1. |
17	| fig3f-time-in-states | reproduced | 54.5, 15.0 and 30.4%; ANOVA p = 4.8e-12; all pairs p < 0.001 (cell 40). The printed p is 1.9e-13. |
18	| 
[... 66 more lines not kept]
```

**Agent calls Bash**

```bash
cat README.md; cat zhao-2024-01.yaml | head -c 60000
```

```
<persisted-output>
Output too large (60KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/e67393ab-fdd6-4625-9a71-f7d5484d62ff/tool-results/b9l3zfvf6.txt

Preview (first 2KB):
# Zhao et al. (2024) from Dryad sxksn039m

Tests the findings of [Zhao et al. (2024)](https://doi.org/10.1038/s42003-024-06531-9) on
[doi:10.5061/dryad.sxksn039m](https://doi.org/10.5061/dryad.sxksn039m) (version id 281305). The dataset holds the values
behind each figure and not the recordings, so the entry runs the paper's statistics again on the paper's per-session
values. It does not check how those values were made from the LFP, accelerometer and video.

| Claim | Outcome |
|---|---|
| fig1bc-relabelling-likelihood | Reproduced |
| tables12-example-hmm | Reproduced |
| fig2a-same-state-highest | Reproduced |
| fig2a-states23-less-persistent | Reproduced |
| fig2-dwell-times | Not reproduced, on an assumption |
| fig2a-2to3-over-3to2 | Reproduced |
| fig2b-output-symbols | Reproduced |
[... 26 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -I - <<'E' > $TMPDIR/nb.txt
import json
nb=json.load(open('reproduce_zhao_2024.ipynb'))
for i,c in enumerate(nb['cells']):
    print(f"\n=== [{i}] {c['cell_type']}")
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        t=o.get('text') or o.get('data',{}).get('text/plain') or o.get('traceback') or ''
        print('--- OUT', o.get('name',o['output_type'])); print(''.join(t))
E
wc $TMPDIR/nb.txt; echo $TMPDIR
```

```
1976  17163 122273 /tmp/claude-1001/nb.txt
/tmp/claude-1001
```

**Agent calls Read**

```json
{
 "file_path": "zhao-2024.yaml"
}
```

```
1	# Claims for Zhao et al. (2024), "Mediodorsal thalamus and ventral pallidum contribute to
2	# subcortical regulation of the default mode network", Communications Biology,
3	# doi:10.1038/s42003-024-06531-9.
4	#
5	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
6	# 2026-12-22, protocol as stated in docs/protocol.md. No data or files of the dataset were
7	# looked at, only its title and description on the archive.
8	#
9	# Text read: the version of record as served by Europe PMC (PMC11263694, open access JATS), main
10	# text with Methods, figure legends and Tables 1 and 2. There is no PDF under paper/, so Figures 2
11	# to 7 were viewed as images on the publisher's page, for axes, marked pairs and panel labels. The
12	# only supplementary file is the Reporting Summary (MOESM1), also read there. The Correction of
13	# 8 August 2024 (doi:10.1038/s42003-024-06651-2) adds a grant number and changes no result.
14	#
15	# Code: none. The paper links no code; the Reporting Summary says only that all data were analysed
16	# with Matlab R2021b, and that the data are at doi:10.5061/dryad.sxksn039m. The one toolbox named
17	# with a role in the Granger analysis is MVGC, and in the circular statistics CircStat.
18	#
19	# Data the paper used. Three adult tree shrews (T. belangeri), numbered 1777, 1795 and 2172 in the
20	# figures, recorded in a 3 m3 home cage for 5 to 6 h per session; 15 sessions in all. (The
[... 789 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "zhao-2024-01.yaml",
 "allow_large": true
}
```

```
1	schema_version: 3
2	id: zhao-2024-01
3	datasets:
4	- archive: dryad
5	  id: sxksn039m
6	  version: '281305'
7	  doi: 10.5061/dryad.sxksn039m
8	  relation: primary
9	paper: doi:10.1038/s42003-024-06531-9
10	date: 2026-12-22
11	entry: zhao-2024
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 921 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "README.md"
}
```

```
1	# Zhao et al. (2024) from Dryad sxksn039m
2	
3	Tests the findings of [Zhao et al. (2024)](https://doi.org/10.1038/s42003-024-06531-9) on
4	[doi:10.5061/dryad.sxksn039m](https://doi.org/10.5061/dryad.sxksn039m) (version id 281305). The dataset holds the values
5	behind each figure and not the recordings, so the entry runs the paper's statistics again on the paper's per-session
6	values. It does not check how those values were made from the LFP, accelerometer and video.
7	
8	| Claim | Outcome |
9	|---|---|
10	| fig1bc-relabelling-likelihood | Reproduced |
11	| tables12-example-hmm | Reproduced |
12	| fig2a-same-state-highest | Reproduced |
13	| fig2a-states23-less-persistent | Reproduced |
14	| fig2-dwell-times | Not reproduced, on an assumption |
15	| fig2a-2to3-over-3to2 | Reproduced |
16	| fig2b-output-symbols | Reproduced |
17	| fig2b-animal-1777-lohi | Reproduced |
18	| fig3bcd-example-overlap | Reproduced |
19	| fig3e-overlap-five-sessions | Reproduced, on an assumption |
20	| fig3f-time-in-states | Reproduced |
[... 38 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "allow_large": true
}
```

```
1	
2	=== [0] markdown
3	# Reproducing Zhao et al. (2024) from Dryad sxksn039m
4	
5	**Paper.** Zhao et al. (2024). Mediodorsal thalamus and ventral pallidum contribute to
6	subcortical regulation of the default mode network. *Communications Biology*.
7	[doi:10.1038/s42003-024-06531-9](https://doi.org/10.1038/s42003-024-06531-9). The claims file was written from the
8	version of record (PMC11263694).
9	
10	**Dataset.** [doi:10.5061/dryad.sxksn039m](https://doi.org/10.5061/dryad.sxksn039m), version id 281305 (version number 3,
11	published 2024-03-01). The paper cites the DOI and no version, and this is the only version the archive lists publicly.
12	
13	**What it holds.** The values behind each figure panel, one MATLAB file per panel. The LFP, accelerometer and video
14	recordings are not in it, apart from a 3 h extract of the two movement signals and 0.38 s of LFP. So the tests below
15	re-run the paper's statistics on the paper's own per-session values. They check that the values support the findings.
16	They do not check the steps from the recordings to those values (tracking, HMM fit, spectra, Granger causality,
17	coupling), and the open readings of those steps in the claims file cannot be run on the sessions. One step can be tried in
18	part: an HMM is fitted to the 3 h extract under `tables12-example-hmm`, without the full-session medians that set its thresholds.
19	
20	Random numbers are drawn only for the starts of that trial fit, seeded from the claim. It decides no outcome.
[... 1957 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "treeshrew.py"
}
```

```
1	"""Load the figure source data of Zhao et al. (2024) (Dryad sxksn039m) and run the paper's statistics on them.
2	
3	The dataset holds one MATLAB file per figure panel, with the values the panel shows. The raw LFP, the accelerometer
4	and the video tracking are not in it, apart from a 3 h extract of the two movement signals. Every function here takes
5	those per-session (or per-epoch) values as they are deposited.
6	
7	Where each choice comes from:
8	- Test names: Results, figure legends and "Statistical analyses reproducibility" of the paper, as cited in the
9	  criteria of claims/zhao-2024.yaml.
10	- Post hoc tests: the paper names none. Tukey's test is the standard choice the criteria state (the default of
11	  Matlab's multcompare). For the repeated-measures ANOVA it is applied as Matlab does for a repeated-measures model,
12	  to paired differences with their own standard error.
13	- Circular Median test: a port of circ_cmtest.m and circ_median.m of CircStat, the toolbox the Methods name
14	  (github.com/circstat/circstat-matlab, commit 302acc161d33bdb5c432243b946b178d88c361b8).
15	- Behaviour codes 1 to 7: not described in the dataset's README. The order is that of `mean_Gamma` in the README
16	  entry for Fig5B, and it is checked in the notebook against `mean_Gamma` and `epo_n`.
17	- HMM step: 10 video frames, read off the epoch edges of Fig3A and Fig1G (checked in the notebook), at the 2 frames
18	  per second of the Methods.
19	- Trial HMM fit (hmm_fit, viterbi): three states, four symbols, maximum likelihood and the Viterbi sequence (Methods,
20	  Hidden Markov model). Baum-Welch with 20 random starts is a standard choice. It decides no outcome.
[... 262 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/c.py <<'E'
import json,yaml,re,collections
nb=json.load(open('reproduce_zhao_2024.ipynb'))
r=yaml.safe_load(open('zhao-2024-01.yaml'));c=yaml.safe_load(open('zhao-2024.yaml'))
ids=[x['id'] for x in c['claims']];o={x['claim']:x for x in r['outcomes']}
print(len(ids),len(o),set(ids)^set(o),collections.Counter(x['outcome'] for x in r['outcomes']),[k for k in o if o[k].get('assumed')])
for i,x in enumerate(r['findings'],1): print(i,x['kind'],x.get('severity'),x.get('output'),x.get('versions'),x.get('fixed_in'))
for i,x in enumerate(nb['cells']):
    m=x['metadata']; 
    if m.get('tags') or m.get('execution') or x.get('id'): print(i,x.get('id'),m.get('tags'),{k:v[11:19] for k,v in m.get('execution',{}).items()})
print({k:v for k,v in nb['metadata'].items()})
# reasons vs round 1
rep=open('round-1-report.md').read(); norm=lambda s:re.sub(r'\s+',' ',s.replace('**','')).strip()
rp=norm(rep)
for x in r['verifications'][0]['results']:
    row=[l for l in rep.splitlines() if l.startswith('| '+x['claim']+' |')][0].split('|')
    a=norm(row[3]); 
    if not norm(x['reason']).startswith(a) : print('DIFF',x['claim'],a,'##',x['reason'])
    for s in re.split(r'(?<=[.?]) (?=[A-Z`(])',norm(x['reason'])):
        s2=re.sub(r'^\((Problem \d+|Section C|Code checks)\) ?','',s)
        if s2 and s2 not in rp: print('  not verbatim:',x['claim'],'|',s2)
    if row[2].strip().split(' ')[0]!=x['outcome']: print('OUT',x['claim'])
import numpy as np
m=np.array([361.1,36.8,57.3])/5
for s in (5.8,5.85,5.9,5.94,6): print(s,(m*s).round(1),abs(m*s-[398,47,72])<=[31,6,5])
E
python3 -I $TMPDIR/c.py
```

```
Exit code 1
35 35 set() Counter({'reproduced': 30, 'not_reproduced': 2, 'blocked': 2, 'partially_reproduced': 1}) ['fig2-dwell-times', 'fig3e-overlap-five-sessions', 'fig4g-gamma-gc-directions', 'discussion-gc-md-vp-asymmetry', 'fig6bc-delta-sleep', 'fig7f-coupling-strength', 'discussion-coupling-strength-sleep-similar']
1 data_missing major finding-no-recordings None None
2 metadata_error critical finding-gc-direction-labels None None
3 metadata_error major finding-sd-is-sem None None
4 other minor finding-overlap-unclassified None None
5 metadata_insufficient minor finding-behaviour-codes None None
6 metadata_error minor finding-readme-dimensions None None
7 identifier_missing minor finding-gc-direction-labels None None
8 other minor finding-high-delta-example None None
9 other minor finding-psd-first-bin None None
10 methods_unavailable None None None None
11 methods_unavailable None None None None
12 methods_unavailable None None None None
13 paper_inconsistency None None None None
14 paper_inconsistency None None None None
15 paper_inconsistency None None None None
16 paper_inconsistency None None None None
17 methods_unavailable None None None None
18 methods_unavailable None None None None
[... 113 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i -E "Table [12]|S\.E\.M|SEM|standard dev|s\.d\.|error bar|Warren|bimodal|same as \(|Data availab|dryad|dwell|conditional|MVGC|ANOVA|Circular Median|sampl(e|ing) rate|fps|downsampl" paper/*.txt | cut -c1-1800
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n '30,110p;187,196p;198,215p' paper/*.txt | cut -c1-2500; python3 -I -c "
m=[361.1/5,36.8/5,57.3/5]
for s in (5.8,5.84,5.85,5.9,5.94,5.95,6): print(s,[(round(a*s,1),abs(a*s-p)<=t) for a,p,t in zip(m,(398,47,72),(31,6,5))])
from math import comb
# conditional distribution of the median-test table with margins 15/15
P=[comb(15,k)**2/comb(30,15) for k in range(16)]
for d in (11,12): print(d, 2*sum(P[d:]))
x=[.4375]; "
sed -n '125p' paper/*.txt | cut -c1700-4500; sed -n '157,160p' paper/*.txt | cut -c1-3500
```

Result: not kept, because it reads the paper's text.

**Agent**

**Counts from the claims file and the record:** 35 claims and 35 outcomes. These are 30 reproduced, 1 partially reproduced, 2 not reproduced and 2 blocked. Seven outcomes carry `assumed: true`. The README and Summary tables match the record.

## 1. Outcomes and assumptions

I agree with all 35 stated outcomes. "Reproduced" means the paper's statistics hold on the deposited figure values. The steps from recordings to those values remain untested, and the record says so.

| Outcome resting on an assumption | Stated? | Reasonable? |
|---|---|---|
| fig2-dwell-times (dwell = step/(1-p)) | yes | Yes. "Yielding" supports it, and the 5 s step comes from the data (cell 8). The failure is shown for reading (a) only, and the record says so. |
| fig3e-overlap-five-sessions (other four state 3 values stand) | yes, with the 6.1-point margin | Yes, but it cannot be checked. The example's own error, 8.9 points, exceeds the margin. |
| fig4g-gamma-gc-directions (Fig4G labels right) | yes | Yes, but the case is stated one-sidedly (section 3, item 1). |
| discussion-gc-md-vp-asymmetry (same) | yes | Same point. The result also comes from one animal, which is stated. |
| fig6bc-delta-sleep (active values pooled, paired) | yes | Yes. The pairs are not independent, which is stated. One active value per session also gives p ≤ 0.00082 in every area. |
| fig7f-coupling-strength (no sphericity correction) | yes | Yes. The corrected interaction, p = 0.055, is given. |
| discussion-coupling-strength-sleep-similar (one-way test within a state) | yes | Yes. It is the criterion's own choice, and the corrected p (0.0018) agrees. |

I found no other outcome that needs the flag. I found no misreading of the paper in the claims file that changes an outcome.

## 2. Sentences checked against the outputs

The numbers in the "Result" cells, the notes, the Summary and the README match the printed outputs. These sentences are not supported, or go too far:

1. **Finding 11:** "Only a paired test that pools DMN and exploration values, using each sleep value twice, gives it in every area."
   - This is false. In cell 99 the paired test on the mean of the two active states gives p = 0.00014, 2e-7, 5e-8 and 0.00082, all below 0.01.
   - Cell 100 says "the only one of the four", which is correct.
2. **Cell 38:** "No single step gives all three", and **finding 10:** "no single step gives all three."
   - This holds for the exact means but not within the printed spreads, which are the criterion's tolerance.
   - Scaling the means in cell 37, any step from about 5.85 to 5.94 s puts all three within tolerance. At 5.9 s they are 426, 43 and 68 s.
   - The outcome stands. The deposit shows 5 s, and no whole number of 0.5 s frames falls in that range.
   - The Summary (cell 132) says the dwell times "do not follow from the deposited transition matrices". It should add "at the 5 s step".
3. **Cell 7:** "The files agree with each other wherever two of them hold the same quantity."
   - The notebook contradicts this. Fig4F and Fig4G disagree on directions (cell 12), and Fig3E and Fig3A disagree on state 3 (92.69 against 83.81%, cell 15).
   - The Fig6D share is not among those in Fig6F (cell 18).
4. **Cell 7:** "No two sessions are duplicates", and the README's "duplicate sessions".
   - Only the Fig3F time shares were compared (cell 4). The Fig4, Fig6 and Fig7 rows were not.
5. **Cell 121 and the sleep-angle notes:** "The Circular Median test is conservative with 15 angles per group."
   - No output shows this. It comes from my round-1 simulation and should be attributed or computed.
   - The Fisher p (0.027) does not offset the point, since on these counts Fisher's test is no less conservative.
6. **Finding 5:** "No file or README entry gives a unit" and "which the README calls power".
   - The named cell (16) prints nothing on units.
   - Cell 5 shows that the README calls the Fig5C values "average gamma amplitude".
7. **Finding 7** names the cell `finding-gc-direction-labels` (cell 12).
   - That cell supports only the point about the Granger rows. The block of weak coupling rows is in cell 6.
8. **Finding 15:** "The legend of Fig. 6 and the Methods give the bimodality coefficient of 0.83".
   - Only the legend gives the value. The Methods name the test and the epochs.
   - The Summary's "is that of all epochs" holds only with the small-sample correction (0.834, against 0.858 without, cell 102).
9. **Cell 9:** "Every epoch in both files starts and ends on a multiple of 10 frames."
   - Cell 8 prints no end frames for Fig1G. This is trivial.

**My round-1 reasons.** They are in my own words, apart from two edits:
- In both Granger direction claims, "The argument for Fig4G is reasonable" drops my reasons without marking the cut.
- The `circ_cmtest` sentence is lightly reworded.

Neither edit changes the meaning. The record does not say that I marked problems 1 and 2 as affecting a conclusion.

## 3. Round-1 points

**Resolved**

| Point | Where |
|---|---|
| 1, unclassified time in Fig3E | margin and assumption stated, cells 15, 52, 53 |
| 2, Granger labels | assumption and reversed result stated, cells 12, 13, 78, 79, 84, 85 |
| 3, non-independent pairs | cells 99, 100 |
| 4, sphericity | cells 111, 112 |
| 5, dwell-time reading (b) | cells 37, 38 |
| 6, the 89.5% session and the pooled reading | cells 18, 105, 106 |
| 7, conditioning on V1 | cells 13, 78, 81, 87 and finding 17 |
| 8, animal order | cells 6, 7 |
| 9, frequency axis | cells 19, 20 |
| 10, trial HMM fit | cells 28, 29 |
| 11, differing p values | cells 55, 56, 69, 70 |
| Section C, README passages | cell 5 |
| Section C, check of the CircStat port | cells 117, 120, against scipy and not the toolbox itself |

**Remaining, bearing on a conclusion**

1. **fig4g-gamma-gc-directions and discussion-gc-md-vp-asymmetry.** Cell 13 lists two supports for the Fig4G labels and omits evidence against them.
   - The claims file says the printed Fig. 4f arrows for AC-VP and AC-MD point the way Fig4F's labels do.
   - Only finding 2 mentions this. It belongs in cell 13 and in both outcomes' deviations.
   - The outcomes can stay as they are.
2. **fig3e-overlap-five-sessions.** The unclassified share of the other four sessions is not deposited, so only the authors can settle it.
3. **fig2-dwell-times.** Reading (b) is untested for 14 sessions, so this too needs the authors.

The sentences in section 2 need correcting but change no outcome.

## 4. Critical findings

One finding is rated `critical`: **number 2**, the opposite Granger directions in the README for Fig4F and Fig4G.

- **Named cell:** `finding-gc-direction-labels` is cell 12, and it shows the core of the finding.
  - The six Fig4F averages equal the means of Fig4G rows 7 to 15 only with every direction reversed (largest gap 7e-18).
  - The value 0.0425 is AC>VP in Fig4F and VP>AC in Fig4G.
  - The column-order check is printed too: Fig4G's list follows it, and Fig4F's does only once reversed.
- **Not shown by the outputs:** the MVGC storage convention, which is cited from source code, and the printed Fig. 4f arrows, which come from the claims file. The README's two lists are printed in cell 5.
- **Versions:** the finding gives no `versions` or `fixed_in`, so there is nothing to check.
- **Rating:** I agree with `critical`.
  - One list has every direction reversed, and neither the README nor the files flag it. Anyone using that list as given gets every direction wrong.
  - The conflict appears only when the averages are recomputed from nine particular rows.
  - Which list is wrong is an inference, and the finding rightly says "likelier". If it is Fig4F's, the damage is limited to 12 averages. If it is Fig4G's, it reaches the per-session values and two outcomes.

## End of run

13 turns, 2 minutes, $1.73 at API prices, result: success.
