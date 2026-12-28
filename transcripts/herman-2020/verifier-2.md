# herman-2020 · verifier-2 · run 52199939364

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls -laR . | head -60; wc -c round-1-report.md *.md *.y* *.json *.py 2>/dev/null; cat round-1-report.md
```

```
.:
total 356
drwxr-xr-x 6 runner runner    4096 Dec 28 01:36 .
drwxr-xr-x 9 runner runner    4096 Dec 28 01:36 ..
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 28 01:08 .bash_profile
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 28 01:08 .bashrc
drwxr-xr-x 5 runner runner    4096 Dec 28 01:36 .claude
-rw-r--r-- 1 runner runner       0 Dec 28 01:36 .env
-rw-r--r-- 1 runner runner       0 Dec 28 01:36 .env.development
-rw-r--r-- 1 runner runner       0 Dec 28 01:36 .env.development.local
-rw-r--r-- 1 runner runner       0 Dec 28 01:36 .env.local
-rw-r--r-- 1 runner runner       0 Dec 28 01:36 .env.production
-rw-r--r-- 1 runner runner       0 Dec 28 01:36 .env.production.local
-rw-r--r-- 1 runner runner       0 Dec 28 01:36 .env.test
-rw-r--r-- 1 runner runner       0 Dec 28 01:36 .env.test.local
drwx------ 2 runner runner    4096 Dec 28 01:36 .git
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 28 01:08 .gitconfig
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 28 01:08 .github
-rw-r--r-- 1 runner runner       0 Dec 28 01:36 .gitmodules
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 28 01:08 .idea
[... 107 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "herman-2020-01.yaml"
}
```

**Agent calls Read**

```json
{
 "file_path": "README.md"
}
```

```
1	# herman-2020
2	
3	Tests the claims in `claims/herman-2020.yaml` for Herman, Arcizet and Krauzlis (2020), eLife 9,
4	e53998, on Dryad doi:10.5061/dryad.xd2547dcx, version 79965, the only published version.
5	
6	Dryad files need a token to download, so they are staged before a run in
7	`/tmp/dryad/xd2547dcx/79965/` and read there; `herman.check_dryad_files()` checks each against the
8	SHA-256 of Dryad's public file list.
9	
10	The deposit holds figure source data, not recordings: behavioral counts per session, the two
11	example neurons, per-epoch significance and ROC areas of the independent subpopulations, pooled
12	pairwise correlations and classifier outputs. Every neuronal claim is therefore tested on the
13	paper's own intermediate results. Claims on the continuously isolated neurons, microsaccades,
14	firing rates, within-phase behavior and the comparison of classifier types are blocked
15	(`data_missing`).
16	
17	A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning
18	and the differences from the paper's method.
19	
20	Checks made on the data (notebook, `sanity` cell): file digests; every variable and readme; session
[... 17 more lines not kept]
```

```
1	schema_version: 3
2	id: herman-2020-01
3	datasets:
4	- archive: dryad
5	  id: xd2547dcx
6	  version: "79965"
7	  doi: 10.5061/dryad.xd2547dcx
8	  relation: primary
9	paper: doi:10.7554/elife.53998
10	date: 2026-12-21
11	entry: herman-2020
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-5
19	    protocol: pilot-20
20	  runner:
[... 689 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
nb=json.load(open('reproduce_herman_2020.ipynb'))
for i,c in enumerate(nb['cells']):
    print(f"\n##### CELL {i} {c['cell_type']}")
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        t=''.join(o.get('text',[])) or ''.join(o.get('data',{}).get('text/plain',[]))
        if o['output_type']=='error': t='ERR '+o['evalue']
        print('>>>',t[:7000])
E
```

```
<persisted-output>
Output too large (114.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/8c0f77bd-c746-42ff-b0ed-bd7da69c293b/tool-results/b6umqs5px.txt

Preview (first 2KB):
##### CELL 0 markdown
# Reproducing Herman, Arcizet and Krauzlis (2020) from Dryad doi:10.5061/dryad.xd2547dcx

Paper. Herman JP, Arcizet F, Krauzlis RJ (2020). Attention-related modulation of caudate neurons
depends on superior colliculus activity. eLife 9, e53998. doi:10.7554/elife.53998.

Claims. `claims/herman-2020.yaml`, written from the version of record (Europe PMC, PMC7544506,
JATS full text with every figure legend and figure supplement legend; no PDF).

Dataset. Dryad `DRYAD:xd2547dcx`, version id 79965 (`dryad:xd2547dcx/79965`). Why this version:
the paper cites the dataset by its DOI only, which always resolves to the latest version, and the
Dryad API lists one version, 79965 (published 2020-08-28), so it is both the newest and the one the
paper was published with. The files were staged from Dryad before the run and checked against the
SHA-256 digests of Dryad's public file list; the first code cell repeats that check and prints every
digest.

[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper; wc -c paper/*; cat herman.py
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work--temp-work/8c0f77bd-c746-42ff-b0ed-bd7da69c293b/tool-results/b6umqs5px.txt",
 "limit": 700,
 "allow_large": true
}
```

```
1	
2	##### CELL 0 markdown
3	# Reproducing Herman, Arcizet and Krauzlis (2020) from Dryad doi:10.5061/dryad.xd2547dcx
4	
5	Paper. Herman JP, Arcizet F, Krauzlis RJ (2020). Attention-related modulation of caudate neurons
6	depends on superior colliculus activity. eLife 9, e53998. doi:10.7554/elife.53998.
7	
8	Claims. `claims/herman-2020.yaml`, written from the version of record (Europe PMC, PMC7544506,
9	JATS full text with every figure legend and figure supplement legend; no PDF).
10	
11	Dataset. Dryad `DRYAD:xd2547dcx`, version id 79965 (`dryad:xd2547dcx/79965`). Why this version:
12	the paper cites the dataset by its DOI only, which always resolves to the latest version, and the
13	Dryad API lists one version, 79965 (published 2020-08-28), so it is both the newest and the one the
14	paper was published with. The files were staged from Dryad before the run and checked against the
15	SHA-256 digests of Dryad's public file list; the first code cell repeats that check and prints every
16	digest.
17	
18	What the dataset holds. Source data for the paper's figures, numbered as in the bioRxiv preprint
19	(10.1101/843235v1, which the Dryad record cites for its methods): behavioral counts per session
20	(paper Figure 1), the two example neurons' epoch ROC areas and mean counts (Figure 2), per-epoch
[... 680 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "herman-2020.yaml",
 "allow_large": true
}
```

```
1	# Claims for Herman, Arcizet & Krauzlis (2020), eLife 9, e53998, on Dryad dataset
2	# doi:10.5061/dryad.xd2547dcx.
3	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-21,
4	# protocol pilot-20 as stated in docs/protocol.md.
5	#
6	# Text read: the version of record, from Europe PMC (PMC7544506, open-access JATS flattened to
7	# text), with the Results, Discussion, Materials and methods and the legends of every figure and
8	# figure supplement (Figure 1 supplements 1 to 3, Figure 3 supplements 1 to 4, Figure 4
9	# supplements 1 to 3, Figure 5 supplements 1 and 2, Figure 6 supplements 1 and 2). No PDF was
10	# supplied, so no figure image was read. The paper has no supplement beyond its figure
11	# supplements, and it links no analysis code (all analyses were done in MATLAB; Methods, Data
12	# analysis, paragraph 1). Its Data availability says the Dryad deposit holds "Data for the main
13	# figures".
14	#
15	# Data the paper used. Two adult male rhesus macaques (P and R). 13 sessions of attention task
16	# plus recording plus muscimol inactivation of the superior colliculus (SC): 9 same-side (left SC,
17	# the side of the left caudate head recordings; 5 in P, 4 in R) and 4 opposite-side (right SC; 2
18	# in each). Each session has a before phase (6 to 8 blocks of 68 trials, 408 to 544 trials) and a
19	# during-inactivation phase (8 to 14 blocks, 544 to 952 trials). Task (Methods, Tasks and
20	# stimuli): fixation 250 ms, a cue ring for 200 ms at 10 degrees eccentricity, 500 ms gap, two
[... 1075 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work--temp-work/8c0f77bd-c746-42ff-b0ed-bd7da69c293b/tool-results/b6umqs5px.txt",
 "offset": 700,
 "allow_large": true
}
```

```
700	     as_labelled    11       1       2         0       0.0954           0.0978           0.0       15.0764
701	   phase_swapped    11       1       2         0       0.0954           0.0978           0.0       15.0764
702	     cue_swapped    10       2       1         0       0.0245           0.0584           0.0        9.3576
703	response_swapped     1      11       0         2      -0.0954           0.0978           0.0       15.0764
704	
705	
706	##### CELL 19 markdown
707	**Result: reproduced, under the assumed reading of the labels.** The cue-contra false-alarm rate is
708	higher during inactivation in 11 of 13 sessions, mean change +0.095; 2 rises are significant at
709	p < 0.01 and no session falls significantly. Read as labelled (x as false alarms, phases as
710	labelled) the changes are the same, as the two readings swap both the phase and the response, but
711	the "false-alarm" rates are then 0.48 to 1.0 (finding-behavior-labels). This claim is the one that
712	depends on which label is wrong: with phases as labelled and x counting trials without release, the
713	false-alarm rate falls in 11 of 13 sessions (mean -0.095). That reading conflicts with the trial totals
714	(finding-behavior-labels).
715	
716	##### CELL 20 markdown
717	## fig1f-cue-ipsi-hit-rate-rises
718	
719	> With the cue outside the deficit area (cue-ipsi), hit rate rose during SC inactivation,
[... 1077 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
nb=json.load(open('reproduce_herman_2020.ipynb'))
for i,c in enumerate(nb['cells']):
    print(i,c.get('id'),c['cell_type'],c['metadata'],[o['output_type'] for o in c.get('outputs',[])])
E
grep -nE "blocks|6[–-]8|408|544|bioRxiv|mirror|relative to|flipped|main figures" paper/*.txt | cut -c1-900 | head -40
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
import re,yaml
L=open('paper/10.7554-elife.53998.txt').read().split('\n')
pats=['proportions test','tStat','pairs','skewness','cue-contra\\)','epoch 5','opposite hemifield|contralateral to the recorded|relative to the (recorded|inactivated)','false-alarm','bDT','width param']
seen=set()
for p in pats:
    for i,l in enumerate(L):
        if re.search(p,l) and i not in seen and 55<=i<=420:
            seen.add(i)
for i in sorted(seen): print(i+1,L[i][:6000],'\n')
r=yaml.safe_load(open('herman-2020-01.yaml'))
c=yaml.safe_load(open('herman-2020.yaml'))
from collections import Counter
print(len(c['claims']),len(r['outcomes']),Counter(o['outcome'] for o in r['outcomes']),Counter(f.get('severity') for f in r['findings']))
print([o['claim'] for o in r['outcomes'] if o.get('assumed')])
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work--temp-work/8c0f77bd-c746-42ff-b0ed-bd7da69c293b/tool-results/bm8blkcdx.txt",
 "allow_large": true
}
```

```
1	59 SC inactivation reliably produced spatially specific impairments in attention-task performance ( Figure 1C ; Figure 1—figure supplement 1 ). During each SC inactivation, one of the two stimulus locations was entirely within the area of the visual field affected by muscimol injection ( Figure 1—figure supplement 2 ). Consistent with previous reports (e.g. Zénon and Krauzlis, 2012 ), when the cue was presented inside the inactivation-deficit area of the visual field (cue-contra), hit rate decreased ( Figure 1D ) and false-alarm rate increased ( Figure 1E ) relative to performance before inactivation. When the cue-ring was outside the deficit area (cue-ipsi), hit rate increased ( Figure 1F ) and false-alarm rate showed little change ( Figure 1G ). We quantified the effects of inactivation on performance by comparing hit and false-alarm rates before to during SC inactivation with χ 2 -proportion tests ( Fleiss et al., 2013 ), which confirmed that cue-contra hit rate during SC inactivation was significantly reduced in each session (13/13 sessions; all χ 2 >9.5, all p 0.01). These tests also indicated that cue-ipsi hit rate increased significantly in 5/13 sessions (all χ 2 >7.1, all p < 0.01). 
2	
3	65 Many CDh neurons were robustly modulated by the location of the spatial cue, and these preferences changed during SC inactivation in different ways depending on whether we inactivated SC on the same side of the brain as the CDh recording site or the opposite side. Before inactivation, a ‘continuously isolated’ example neuron showed greater activity for cue presentation in the visual field contralateral to CDh recordings (cue-contra) than the ipsilateral visual field (cue-ipsi), illustrating a cue-contra preference ( Figure 2A ). During same-side SC inactivation, the example neuron instead exhibited a modest cue-ipsi preference which was most apparent immediately preceding the direction-of-motion change ( Figure 2B ; ‘pre-change’ task-epoch). To quantify cue-side prefer
[... 60 more lines not kept]
```

**Agent**

# Verifier report, round 2: herman-2020-01

Counts are taken from the claims file and the attempt record: 25 claims and 25 outcomes. There are 10 reproduced, 5 partially reproduced, 2 not reproduced and 8 blocked. Cell indices are those of the current notebook, counted from 0.

## 1. Outcomes and assumptions

**I agree with all 25 stated outcomes.**

| claim | outcome | basis |
|---|---|---|
| fig1d | reproduced (assumed) | 13/13 fall, 12 significant (cell 15) |
| fig1e | reproduced (assumed) | 11/13 rise, mean +0.095 (cell 18) |
| fig1f | reproduced (assumed) | exactly 5 significant rises, mean +0.12 (cell 21) |
| fig1g | reproduced (assumed) | 1/13 significant, 0.058 < 0.098 (cell 24) |
| methods-unit-counts | partial | 281 matches; the isolated counts are not deposited (cell 27) |
| fig2abcd | partial | 8/9 (cell 30) |
| fig2efgh | partial | before pattern holds; epochs 2 and 5 only during (cell 33) |
| fig3s1 | partial | two of the four regressions run, no epoch effect; the ANOVA cannot be run (cell 36) |
| fig4-independent-proportions | reproduced | 8/8 (cell 39) |
| fig4-logistic-same-side | reproduced | equals the printed tStats; both readings agree (cell 42) |
| fig4-logistic-opposite-side | reproduced (assumed) | reading (b) equals the printed tStats, no term p < 0.05 (cell 45) |
| fig4i | not reproduced | skewness intervals overlap under 5/5 seeds (cell 48) |
| methods-opposite-side-mean-skew | not reproduced | mean intervals overlap under 5/5 seeds (cell 51) |
| fig5-same-side | partial | significant narrowing; both widths out of tolerance (cell 54) |
| fig5-opposite-side | reproduced | width p 0.27–0.33; skewness intervals separate (cell 57) |
| fig6-same-side | reproduced (assumed) | 69.8% to 46.5%, state p = 0.0017 (cell 60) |
| fig6-opposite-side | reproduced (assumed) | 71.2% to 72.2%, smallest p 0.908 (cell 63) |
| methods-behavior-stable-within-phase, fig3ab, fig3s2, fig3cd, fig4s3, fig3s1gh, fig3s1ip, methods-bdt-best-classifier | blocked, data_missing | variables listed in cell 3 |

**Assumptions**

- **Behaviour labels (fig1d to fig1g): stated and reasonable.** Two further points support the assumed reading, and the notebook uses neither:
  - Cell 6 prints median hit rates per reading. Before inactivation, only `phase_swapped` gives similar rates on the two cue sides (0.684 and 0.618). `response_swapped` gives 0.608 and 0.264, and `as_labelled` gives 0.392 and 0.736.
  - Methods paragraph 13 gives 1515 and 2015 classified vectors before, and 2643 and 3086 during. At five epochs per trial that is roughly 300 to 400 trials before and 530 to 620 during, so fewer trials before.
- **Reading (b) as the paper's model (fig4-logistic-opposite-side): stated and well supported.** It gives the paper's statistics for both sides.
- **One-trial binomial size (fig6, both claims): reasonable, but stated only in the record and the helper.**
  - The conclusions (cells 61 and 64), the Summary (cell 65) and the README do not mention it. The Summary marks the other five assumed outcomes but not these two.
  - It could matter most for the opposite-side null result. The real binomial sizes are in the thousands, and no variant with them is shown.

**Claims file.** I found no misreading of the paper that changes an outcome. Two limits remain:
- The fig6-same-side criterion does not judge the last part of its own statement. The record now says so.
- The fig5 criterion offers two readings of the pair counts and misses a third that fits (see section 3).

## 2. Sentences the outputs do not support

**Wrong or overstated**

1. **Record, finding 4:** "Nine of the paper's 25 claimed findings cannot be tested." The record has **eight** blocked claims. Cell 12, the cell the finding names, prints no count.
2. **Cell 37:** "no epoch term and no epoch by state interaction of the logistic regression has p < 0.05 under either reading". Reading (a) has no epoch-by-state term (cell 36), so the interaction is tested under (b) only. The record's fig3s1 note says the same ("under either model reading").
3. **Cell 16:** "some during phases fall below 544". Under the assumed reading, 12 of 13 do; only session 13 (648) does not (cell 6).
4. **Record, fig4i note:** "under the other four seeds (before lower bound -0.0909 to -0.0981 …". The other four give -0.0949 to -0.0981. The value -0.0909 belongs to the claim's seed (cell 48). Cell 49 words this correctly.
5. **README:** "that the significance flags agree with the ROC signs". This holds for column 2 only. Every column 3 (cue-ipsi) flag sits on a ROC area above 0.5 (cell 7).
6. **Record, finding 8:** the statement covers "The figure2 readmes" but describes only the ABCD file.
   - For `figure2_panelsEFGH.mat`, the documented order gives no lower bound above its upper bound, and 9 of 10 ROC areas fall inside the intervals (cell 9).
   - The error is therefore nearly silent in that file, and the finding should say so.
7. **Record, finding 5:** "the files do not explain the difference" in pair counts. The recovered layout does explain most of it (section 3).

**Incomplete**

- **Cells 16 and 65:** these describe the assumption as swapped phase labels only. It also re-reads `x` as correct responses, which decides the direction of fig1e together with the phase swap. The record states both parts.
- **Record finding 5, the fig5 response and the README:** they report the exact match to 85 and 72 opposite-side neurons. They omit that the same-side layouts hold 193 and 188 neurons against 196 and 191 (cell 11).
- **Cell 65 and README:** "every neuronal claim is tested on the paper's own intermediate results". Several neuronal claims are blocked and not tested.
- **README:** it places all data checks in the `sanity` cell (cell 4). The digests are in cell 1, the readmes in cell 3, the G/L panel differences in cell 10 and the correlation order in cell 11.

The other numbers in the conclusions, Summary, README and notes match the outputs, apart from last-digit rounding.

**Round-1 reasons.** The record gives them faithfully, in my words or close condensations, for all 25 claims. Their cell numbers refer to the round-1 notebook and no longer match this one; the record should say so.

## 3. Round-1 points

| point | status |
|---|---|
| B1, behaviour reading | Resolved. The fourth reading is run and the trial-total check is stated. |
| B2, example units' own codes | Resolved. For Figure 2E–H, panel H flags epochs 2 and 5 only, which confirms the outcome. For Figure 2A–D, the codes cannot settle epoch 2, and the reason is shown. |
| B3, pair counts | Resolved. My inference of 5 values per pair was wrong: cell 11 supports 10. Pooling does not explain the width gap (cell 54). |
| B4, narrow failures | Resolved as far as the deposit allows. The cause of the paper's narrower skewness intervals stays open. |
| B5, reading (b) identification | Resolved (cells 42 and 45). |
| B6, estimator and convergence | Resolved. All refits use maximum likelihood, and none failed to converge. |
| B7, fig6 interaction | Resolved. It is flagged in cell 61, the notes and finding 9. |
| B8, helper checks | No action was needed. |
| B9, two boosted-tree sessions | Resolved (cell 60). |

**An addition to B3.** The paper's pair counts are close to twice the recovered pairs, as if each pair were counted once per cue side. I computed this from the cell 11 layouts, taking monkey P's sessions first. Four of the eight per-monkey counts in the Figure 5 supplements match exactly:

| group | recovered pairs × 2 | paper |
|---|---|---|
| same-side before, monkey R | 1506 | 1506 |
| same-side during, monkey P | 2536 | 2536 |
| opposite-side before, monkey R | 296 | 296 |
| opposite-side during, monkey R | 252 | 252 |
| same-side during, monkey R | 1506 | 1506 (needs a label swap, see below) |
| same-side before, monkey P | 2834 | 2774 |
| opposite-side before, monkey P | 2020 | 2006 |
| opposite-side during, monkey P | 1250 | 1216 |

- The monkey R legend prints 1506 for opposite-side before and 296 for same-side during. The totals (4042 and 2302) show that these two are exchanged.
- This confirms the 10-per-pair layout. The remaining mismatch is confined to three monkey P groups.

**What remains that bears on a conclusion**

- **fig6-opposite-side:** the null result rests on the one-trial assumption, which the notebook does not state or vary.
- **fig5-same-side:** the widths are about 4 to 5% below the paper's, unexplained. The outcome is correctly partial.
- **fig4-independent-proportions and the other opposite-side ROC claims:** the direction relative to the recorded caudate depends on whether all opposite-side neurons are mirrored (finding 11). The notes on fig4-independent-proportions say this. The notes on fig4-logistic-opposite-side and methods-opposite-side-mean-skew do not.

## 4. Critical findings

One finding is rated `critical`: **number 1**, the behaviour labels in `figure1_panelsCD.mat`.

- **Does the named cell show it?** Mostly. `finding-behavior-labels` is cell 6. It prints:
  - the rise in 13 of 13 sessions as labelled;
  - foil-change rates of 0.483 to 1.0;
  - more trials in the phase labelled "before" in 11 of 13 sessions;
  - 648 trials in session 13.

  The count of 12 significant sessions and the fall in all 13 under the assumed reading are printed in cell 15, not cell 6.
- **What is inferred.** The outputs show that the documented labels contradict the paper and the Methods' trial limits. That column 5 is the inverted one is an inference. It is well supported, and the finding words it as such ("The data fit…").
- **Is `critical` right?** Yes, for the phase label. An analysis that takes column 5 as documented gets the main behavioural effect reversed, and nothing in the file marks the error.
- **Qualification.** "Nothing in the file shows the inversion" is true of the phase label only. The error in the meaning of `x` is evident from the implausible foil-change rates, and alone I would rate it `minor`.
- **Versions.** The finding gives no `versions` or `fixed_in`. Only one version exists, so there is nothing to check.

**Other ratings.** I would not raise any other finding to `critical` on present evidence. Finding 11 (`major`) comes closest: cell 13 shows one neuron stored with opposite cue preferences in two files. It would merit `critical` if all opposite-side neurons in panels C, D, G and H proved to be mirrored without notice, which the outputs cannot decide.

## End of run

12 turns, 2 minutes, $1.65 at API prices, result: success.
