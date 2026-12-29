# panichello-2024 · verifier-2 · run 52103925642

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls -laR . | head -60; cat round-1-report.md; wc -c *
```

```
Exit code 1
.:
total 532
drwxr-xr-x 6 runner runner    4096 Dec 27 14:48 .
drwxr-xr-x 9 runner runner    4096 Dec 27 14:48 ..
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 27 11:47 .bash_profile
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 27 11:47 .bashrc
drwxr-xr-x 5 runner runner    4096 Dec 27 14:48 .claude
-rw-r--r-- 1 runner runner       0 Dec 27 14:48 .env
-rw-r--r-- 1 runner runner       0 Dec 27 14:48 .env.development
-rw-r--r-- 1 runner runner       0 Dec 27 14:48 .env.development.local
-rw-r--r-- 1 runner runner       0 Dec 27 14:48 .env.local
-rw-r--r-- 1 runner runner       0 Dec 27 14:48 .env.production
-rw-r--r-- 1 runner runner       0 Dec 27 14:48 .env.production.local
-rw-r--r-- 1 runner runner       0 Dec 27 14:48 .env.test
-rw-r--r-- 1 runner runner       0 Dec 27 14:48 .env.test.local
drwx------ 2 runner runner    4096 Dec 27 14:48 .git
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 27 11:47 .gitconfig
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 27 11:47 .github
-rw-r--r-- 1 runner runner       0 Dec 27 14:48 .gitmodules
[... 121 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 9500 round-1-report.md | tail -c 7800
```

```
f 25 sessions, P ≤ 4.2e-6. The criterion accepts a larger count, but the paper has 19. |
| edfig5b-component-modes | reproduced | Reading (b) is within tolerance in all five seeds (lower mode 0.461 to 0.484, bound 0.46). Reading (a) fails in seeds 1, 3 and 4. O11 (b) fails (upper mode 0.999). Monkey A's lower mode is 0.358. |
| edfig5-gaussian-mixture | reproduced | 24 or 25 of 25 sessions with free and equal variances. |
| fig4b-states-per-trial | partially_reproduced | At O4 (a), On is 2.29 (within), and Off is 3.02 or 4.28 (both outside 3.37 to 4.11). At O4 (b) with O2 (a), Off is 4.08 (within) and On is 1.42 (outside). No combination gives both. |
| fig4c-state-durations | not_reproduced | On 165.0 or 142.0 ms (needs ≥ 173.2). Off 102 to 126 ms (needs ≥ 131.5). Only the added "all SGD" variant reaches either range, and it is not a claims-file reading. |
| confidently-incorrect-rare | partially_reproduced | 0.048 and 0.063 per trial, outside 0.11 ± 0.011, but rarer than On and Off. |
| edfig2b-state-predicts-accuracy | blocked (data_missing) | No task or fixation offset, and the rasters end at 1,450 ms. |
| edfig2c-state-predicts-reaction-time | blocked (data_missing) | No reaction time, task or fixation offset. |
| edfig6a-off-states-carry-no-code | reproduced | At O2 (a), the judged reading, On to On is 0.678 (P = 4.3e-5) and no other pairing is above 0.5 significantly. Off to Off is significantly below chance (0.447, P = 0.0009). O2 (b) would be partial, since both cross pairings are above 0.5. |
| edfig6b-no-lfp-phase-relation | blocked (data_missing) | No LFP. |
| edfig6c-background-noise | blocked (data_missing) | No raw action potential band. |
| fig4d-tuning-by-state | reproduced | Interaction P is effectively 0. Peak to trough is 0.249 On and 0.031 Off, null subtracted. 2,346 of 8,225 units are left out. |
| fig4d-variance-explained | not_reproduced | The closest is reading (c), O2 (a): 8.75% and 1.17%, ratio 7.5. Off is outside 0.63 to 0.77 and the rati
[... 53 more lines not kept]
```

**Agent calls Bash**

```bash
cat README.md; head -5 panichello-2024.yaml panichello-2024-01.yaml; ls -la paper node_modules .claude/agents
```

```
# Panichello et al. (2024) from Dryad kkwh70sct

Tests the findings of [Panichello et al. (2024)](https://doi.org/10.1038/s41586-024-08139-9) on
[Dryad kkwh70sct](https://doi.org/10.5061/dryad.kkwh70sct), version 475316. It holds spike rasters of 8,225
prefrontal units from three monkeys in 25 sessions of a spatial working memory task. Of 44 claims,
20 are reproduced, 8 partially reproduced, 7 not reproduced and 9 blocked.

| Claim | Outcome |
|---|---|
| In 25 sessions the recordings gave 8,225 single and multi-units, a mean of 329 per session (`recording-yield`) | Reproduced |
| All three monkeys performed the MTS and MGS tasks well, and incorrect trials were rare (`fig1b-performance`) | Partially reproduced |
| On average 44% of the units in a session have cue-specific activity in the memory delay (`delay-selective-units`) | Reproduced |
| Units selective to several task components tend to lie closer together than units selective to only one (`edfig1-functional-class-distance`) | Blocked, data missing |
| Across sessions, the accuracy of decoding the cue location from its opposite is above chance throughout the memory delay (`fig2c-accuracy-across-sessions`) | Reproduced |
| In each session, mean decoding accuracy over the memory delay is above chance, ranging from 59 to 89% across sessions (`fig2c-accuracy-each-session`) | Reproduced |
| Decoding accuracy over the memory delay is similar across the eight cue locations, 67 to 74%, and above chance at each (`fig2d-accuracy-by-location`) | Reproduced |
| In each monkey, decoder confidence is related to reaction time on correct trials (`edfig2a-confidence-reaction-time`) | Blocked, data missing |
| On single trials decoder confidence does not persist through the memory delay; it lapses to chance, often several times, in every session (`fig3-confidence-lapses`) | Partially reproduced |
| Decoder confidence in the memory delay is not affected by microsaccades, including those directed to the cued location (`edfig4-mic
[... 79 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 28000 panichello-2024-01.yaml
```

```
schema_version: 3
id: panichello-2024-01
datasets:
- archive: dryad
  id: kkwh70sct
  version: '475316'
  doi: 10.5061/dryad.kkwh70sct
  relation: primary
paper: doi:10.1038/s41586-024-08139-9
date: 2026-12-27
entry: panichello-2024
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-6
    protocol: pilot-20
  runner:
[... 420 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +28001 panichello-2024-01.yaml | head -c 28000
```

```
ssions. O11 (b), the converged fit, covers 14 sessions, for time. In 11 of
    them (halves of 100 units or fewer) it is the same as the default, and in the other three (221017,
    221025 and 240214) no unit has a value in every cell of the tuning functions, so Fig 4d is in effect
    not tested under O11 (b) above 100 units.
  - In sessions or halves of 100 units or fewer, where the default solver is the converged fit, shuffled
    fits leave out five trials per location at a time and stop at a looser gradient, for time.
  assumed: true
- claim: ccg-prevalence
  outcome: reproduced
  notebook: reproduce_ensembles.ipynb
  output: claim:ccg-prevalence
  measured:
  - 47340
  - 1.19
  - 11937
  notes: 'Counting pairs with a significant CCG at one or more locations, under O6 (b) and O5 (a), gives
    47,340 pairs per session (paper 52,314), 1.19% of them (1.36%) and 11,937 in all (12,740), each within
    tolerance. The pairs are those with both units above 1 Hz at one or more locations. No other combination
    of readings has all three. Counted per location, the base readings give 0.284% and 2,160, far below
    the paper. O5 (a) and O6 (a) give 1.89% and 14,836 at one or more locations, and 0.63% and 1,407 for
[... 395 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +56001 panichello-2024-01.yaml
```

```
below time in either. What settings were used,
    and was noise subtracted?
- kind: methods_unavailable
  about: paper
  statement: How the two held-out halves of units were joined for the population rates of Fig 4e is not
    described, and the code for them is not in the repository. On rates are not above baseline here (P
    = 0.20), and rise in monkey H only. How were the rates normalised and joined?
- kind: methods_unavailable
  about: paper
  statement: For the ratio of 2.5 in Fig 6d the order of averaging over locations and sessions, the pairs
    in the denominator, and the treatment of sessions with no pair both selective and connected are not
    described. How was it computed?
- kind: methods_unavailable
  about: paper
  statement: Extended Data Fig 9 groups locations 1 to 4 and 5 to 8, and the text does not define the
    numbering. The task code numbers them from 0 degrees and the data files from -135 degrees. Rates differ
    within both groups here under either. Which numbering, and which normalisation, was used?
- kind: methods_unavailable
  about: paper
  statement: The example session of Fig 5d (z = 2.85) is not named, so the value cannot be checked. Which
[... 360 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import re
s=open('round-1-report.md').read()
i=s.find('4. **[affects'); print(s[i:i+4500])
E
cat > $TMPDIR/d.py <<'E'
import json,sys
nb=json.load(open(sys.argv[1]));mode=sys.argv[2]
for i,c in enumerate(nb['cells']):
    src=''.join(c['source'])
    print(f"\n##### [{i}] {c['cell_type']} id={c.get('id')} meta={ {k:v for k,v in c['metadata'].items() if k in('tags','name','label')} }")
    if c['cell_type']=='markdown' or mode=='all': print(src)
    for o in c.get('outputs',[]):
        t=''.join(o.get('text',[])) or ''.join(o.get('data',{}).get('text/plain',[]))
        print('>>>OUT',o['output_type'],{k:v for k,v in o.get('metadata',{}).items()},t, list(o.get('data',{}).keys()))
E
for n in decoding split ensembles; do python3 $TMPDIR/d.py reproduce_$n.ipynb out > $TMPDIR/$n.txt; python3 $TMPDIR/d.py reproduce_$n.ipynb all > $TMPDIR/$n.all.txt; done; wc -c $TMPDIR/*.txt; grep -o '"image/png"' *.ipynb | sort | uniq -c
```

```
4. **[affects a conclusion]** *Decoding cell 13 and ensembles cell 7, missing readings.*
   - The header opens O11 for every claim that uses DECODER. O11 (b) was run for states on only five sessions, all above 100 units.
   - It was not run at all for SPLIT (fig4d, fig4e, edfig7 tuning), cross-state, cross-temporal or On/Off Manhattan claims. O1 (b) was not run for these either.
   - In the subset, O11 (b) cuts On states to 0.09 per trial, so it could change these outcomes.

5. **[affects a conclusion]** *Decoding cell 13, SPLIT.* One random halving and one seed are used, although other decoder claims use five. fig4d-variance-explained depends on a small Off value (1.17 against an upper bound of 0.77), and fig4e has large opposite effects by monkey (A -5.68, H +3.41). The spread over halvings is unknown.

6. **[affects a conclusion]** *Decoding cell 17.* fig1b is judged per task, but only a bound is available. Counting `target_break` as an error is the author's choice. It moves monkey H's bound at q = 0.45 from 0.765 to 0.704, across the 0.73 threshold.

7. **[does not affect a conclusion]** *Added "all SGD" variant (decoding cell 13, `is_converged`).* It is not a reading of O11 and is labelled as an addition. It should not be used to upgrade fig4c, fig4d-variance-explained (ratio 13.4) or any other claim, nor to overturn fig5f-manhattan-on (P = 0.038).

8. **[does not affect a conclusion]** *`decode`, `group=5`.* In sessions of 100 units or fewer, shuffled fits leave out five trials per location, while real fits leave out one. The stated error of 0.009 at `tol=1e-2` is not shown in any output.

9. **[does not affect a conclusion]** *`signrank`.* The docstring says MATLAB's approximation has a continuity correction. The paper's 1.2e-5 for 25 of 25 sessions matches the uncorrected formula (1.23e-5); the helper gives 1.31e-5. The effect on P is too small to move any outcome.

10. **[does not affect a conclusion]** *`monkey_of`.* The date blocks fit the 10, 8 and 7 ses
[... 26 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 29000 $TMPDIR/decoding.txt
```

```
##### [0] markdown id=e40cd771 meta={}
# Panichello et al. (2024) from DRYAD kkwh70sct: decoding and states

**Paper.** Panichello MF, Jonikaitis D, Oh YJ, Zhu S, Trepka EB, Moore T (2024). Intermittent rate coding
and cue-specific ensembles support working memory. *Nature*.
[doi:10.1038/s41586-024-08139-9](https://doi.org/10.1038/s41586-024-08139-9). The claims file
(`claims/panichello-2024.yaml`) was written from the version of record in PubMed Central (PMC11634780),
with the Methods, the Extended Data legends and the Peer Review File.

**Dataset.** DRYAD kkwh70sct ([doi:10.5061/dryad.kkwh70sct](https://doi.org/10.5061/dryad.kkwh70sct)),
version 475316, published 2026-11-23. The paper cites the dataset without a version, so the newest published
one is used. The earlier published version (313111, 2024-08-27) lists the same 25 session files, each 391 to
1,822 bytes smaller and with another digest, and a shorter README; its contents were not read, so what changed
is not shown here, and a change in the data cannot be excluded as a cause of a mismatch with the paper.
The files were read in place, and their SHA-256 digests, printed in the decoding notebook's data check, are
those of Dryad's file list.

**What the dataset holds.** Per session: 1 ms spike rasters from 500 ms before to 1,450 ms after the cue for
every sorted unit, the cue location, whether the trial was correct, and its stop condition. It holds no task
label, fixation offset, reaction time, eye position, LFP, action potential band or unit depth.
[... 355 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29001 $TMPDIR/decoding.txt | head -c 29000
```

```
meta={}
**Result: reproduced.** Mean accuracy over sessions lies between 0.661 and 0.814 over the delay and is above 0.5 with P < 0.001 at all 91 time points (largest P 1.6e-05). The same holds under all five seeds and under O1 (b) and O11 (b).

##### [28] markdown id=09b9db5e meta={}
## fig2c-accuracy-each-session

> In each session, mean decoding accuracy over the memory delay is above chance, ranging from 59 to 89% across sessions.

##### [29] code id=81997be7 meta={'tags': ['claim:fig2c-accuracy-each-session']}
>>>OUT stream {} seed 0   range 55.5 to 88.0%; (a) over trials: largest P 4.6e-07, 25 of 25 below 0.001; (b) over time points: largest P 4.4e-16, 25 of 25
   per session: {'210921': 77.7, '210927': 74.1, '210929': 77.1, '211001': 72.1, '211006': 64.1, '211007': 70.4, '211008': 60.1, '211011': 62.5, '211013': 61.8, '211015': 64.4, '221017': 78.5, '221019': 79.5, '221020': 72.9, '221021': 88.0, '221024': 86.9, '221025': 69.4, '221026': 68.0, '221027': 73.8, '240208': 68.7, '240209': 69.5, '240214': 62.6, '240215': 71.2, '240216': 72.4, '240221': 55.5, '240222': 69.5} 
   by monkey A 0.684, H 0.771, J 0.670
seed 1   range 56.0 to 88.1%; (a) over trials: largest P 2.4e-08, 25 of 25 below 0.001; (b) over time points: largest P 1.6e-16, 25 of 25
seed 2   range 55.5 to 88.0%; (a) over trials: largest P 3.5e-07, 25 of 25 below 0.001; (b) over time points: largest P 2.6e-16, 25 of 25
 []
>>>OUT stream {} seed 3   range 56.0 to 88.1%; (a) over trials: largest P 2e-08, 25 of 25 below 0.001; (b) over time points: largest P 1.4e-16, 25 of 25
seed 4   range 56.2 to 88.0%; (a) over trials: largest P 1.2e-08, 25 of 25 below 0.001; (b) over time points: largest P 2.6e-16, 25 of 25
 []
>>>OUT stream {} O1 (b)   range 55.0 to 87.9%; (a) over trials: largest P 2.9e-06, 25 of 25 below 0.001; (b) over time points: largest P 1.2e-15, 25 of 25
 []
[... 323 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +58001 $TMPDIR/decoding.txt
```

```
xplain 53.8, 18.3 and 21.3% of the trial-averaged variance with 20 components, and 2.50, 0.81 and 0.92% with single-trial noise in the denominator. The paper has 29.3, 9.3 and 4.5%. Cue comes first in both, but the interaction is not smaller than time.

##### [64] markdown id=c26d881e meta={}
## edfig10bc-dpca-first-component

> In 21 of 25 sessions the leading dPCA component carries the cue in a time-invariant way; in the other 4 it is a cue-invariant ramp and the second component carries the cue.

##### [65] code id=39409851 meta={'tags': ['claim:edfig10bc-dpca-first-component']}
>>>OUT stream {} sessions whose leading component belongs to:  {np.str_('cue'): 20, np.str_('time'): 5, np.str_('interaction'): 0}
the same with all components: {np.str_('cue'): 20, np.str_('time'): 5, np.str_('interaction'): 0}
sessions led by another marginalisation, with their first two components (share of variance):
   221017 (monkey H, session 1): [(np.str_('time'), 36.4), (np.str_('cue'), 16.5)]
   221026 (monkey H, session 7): [(np.str_('time'), 20.2), (np.str_('cue'), 19.7)]
   240209 (monkey J, session 2): [(np.str_('time'), 42.5), (np.str_('cue'), 17.6)]
   240215 (monkey J, session 4): [(np.str_('time'), 18.1), (np.str_('cue'), 15.6)]
   240222 (monkey J, session 7): [(np.str_('time'), 35.9), (np.str_('cue'), 11.1)]
share of the first component: 13.8 to 59.3% of trial-averaged variance (Fig R4B: 5.9 to 52.3%); with noise in the denominator 0.3 to 8.1%
 []

##### [66] markdown id=cc3318f5 meta={}
[... 74 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 29500 $TMPDIR/split.txt
```

```
##### [0] markdown id=rev10003 meta={}
# Panichello et al. (2024) from DRYAD kkwh70sct: held-out units, tuning and rates

**Paper.** Panichello MF, Jonikaitis D, Oh YJ, Zhu S, Trepka EB, Moore T (2024). Intermittent rate coding
and cue-specific ensembles support working memory. *Nature*.
[doi:10.1038/s41586-024-08139-9](https://doi.org/10.1038/s41586-024-08139-9). The claims file
(`claims/panichello-2024.yaml`) was written from the version of record in PubMed Central (PMC11634780),
with the Methods, the Extended Data legends and the Peer Review File.

**Dataset.** DRYAD kkwh70sct ([doi:10.5061/dryad.kkwh70sct](https://doi.org/10.5061/dryad.kkwh70sct)),
version 475316, published 2026-11-23. The paper cites the dataset without a version, so the newest published
one is used. The earlier published version (313111, 2024-08-27) lists the same 25 session files, each 391 to
1,822 bytes smaller and with another digest, and a shorter README; its contents were not read, so what changed
is not shown here, and a change in the data cannot be excluded as a cause of a mismatch with the paper.
The files were read in place, and their SHA-256 digests, printed in the decoding notebook's data check, are
those of Dryad's file list.

**What the dataset holds.** Per session: 1 ms spike rasters from 500 ms before to 1,450 ms after the cue for
every sorted unit, the cue location, whether the trial was correct, and its stop condition. It holds no task
label, fixation offset, reaction time, eye position, LFP, action potential band or unit depth.
[... 334 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29501 $TMPDIR/split.txt | head -c 29500
```

```
s present in monkey H (-3.47) and is reversed in A (5.24).

##### [27] code id=rev10030 meta={}
>>>OUT stream {} minutes: 66.3
 []

##### [28] markdown id=rev10031 meta={}
## Summary

| Claim | Outcome |
|---|---|
| fig4d-tuning-by-state | Reproduced |
| fig4d-variance-explained | Not reproduced |
| edfig7-tuning-each-monkey | Reproduced |
| fig4e-on-rates-above-baseline | Not reproduced |
| fig4e-off-rates-at-baseline | Reproduced |
| fig4e-off-below-on | Not reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 29500 $TMPDIR/ensembles.txt
```

```
##### [0] markdown id=d4f6cd35 meta={}
# Panichello et al. (2024) from DRYAD kkwh70sct: functional connections and cue-specific ensembles

**Paper.** Panichello MF, Jonikaitis D, Oh YJ, Zhu S, Trepka EB, Moore T (2024). Intermittent rate coding
and cue-specific ensembles support working memory. *Nature*.
[doi:10.1038/s41586-024-08139-9](https://doi.org/10.1038/s41586-024-08139-9). The claims file
(`claims/panichello-2024.yaml`) was written from the version of record in PubMed Central (PMC11634780),
with the Methods, the Extended Data legends and the Peer Review File.

**Dataset.** DRYAD kkwh70sct ([doi:10.5061/dryad.kkwh70sct](https://doi.org/10.5061/dryad.kkwh70sct)),
version 475316, published 2026-11-23. The paper cites the dataset without a version, so the newest published
one is used. The earlier published version (313111, 2024-08-27) lists the same 25 session files, each 391 to
1,822 bytes smaller and with another digest, and a shorter README; its contents were not read, so what changed
is not shown here, and a change in the data cannot be excluded as a cause of a mismatch with the paper.
The files were read in place, and their SHA-256 digests, printed in the decoding notebook's data check, are
those of Dryad's file list.

**Method.** CCG, MANHATTAN and STATES are the methods of the claims file's header, and O1 to O11 the details it
lists as open. Reading (a) of each is the base. The decoding notebook (`reproduce_decoding.ipynb`) and
`reproduce_split.ipynb` test the other claims. The first holds the full data check and the list of blocked claims.
[... 317 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29501 $TMPDIR/ensembles.txt | head -c 29500
```

```
, 0.361, 0.313, 0.328, 0.516, 0.433, 0.32] -> 0.3072 to 0.3075
   221021 [0.139, 0.177, 0.246, 0.255, 0.224, 0.199, 0.262, 0.258] -> 0.1395 to 0.1399
   221024 [0.059, 0.093, 0.204, 0.368, 0.288, 0.157, 0.313, 0.317] -> 0.0585 to 0.0589
   221025 [0.422, 0.316, 0.391, 0.481, 0.46, 0.494, 0.512, 0.419] -> 0.316 to 0.3164
   221026 [0.309, 0.439, 0.567, 0.468, 0.495, 0.55, 0.418, 0.557] -> 0.3091 to 0.3093
   221027 [0.376, 0.429, 0.573, 0.508, 0.391, 0.51, 0.318, 0.4] -> 0.318 to 0.3183
   240208 [0.476, 0.561, 0.288, 0.493, 0.461, 0.411, 0.384, 0.515] -> 0.2878 to 0.2885
   240209 [0.288, 0.562, 0.401, 0.552, 0.431, 0.433, 0.408, 0.531] -> 0.2884 to 0.2887
   240214 [0.469, 0.628, 0.406, 0.477, 0.542, 0.599, 0.485, 0.304] -> 0.3042 to 0.3046
   240215 [0.261, 0.654, 0.404, 0.503, 0.52, 0.528, 0.302, 0.441] -> 0.2613 to 0.2615
   240216 [0.389, 0.323, 0.421, 0.721, 0.477, 0.288, 0.267, 0.607] -> 0.2669 to 0.2679
   240221 [0.541, 0.609, 0.587, 0.594, 0.67, 0.587, 0.625, 0.406] -> 0.4057 to 0.4062
   240222 [0.312, 0.587, 0.479, 0.414, 0.44, 0.601, 0.429, 0.457] -> 0.3121 to 0.3123
 []

##### [22] markdown id=c5e92984 meta={}
**Result: reproduced.** During Off states the ensembles differ between locations more than shuffles do, with a mean z of 8.75, above zero in 24 of 25 sessions (P = 1.4e-05; paper P = 2.5e-05). With the time in Off states matched between locations the mean z is 4.14, above zero in 20 of 25 sessions (P = 0.00073), so unequal time does not account for all of the effect. The matched graphs hold fewer data, which also lowers z, so how much of the fall is due to unequal time is not shown.

##### [23] markdown id=50147faf meta={}
## edfig7-manhattan-each-monkey
[... 286 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +59001 $TMPDIR/ensembles.txt
```

```
>>>OUT stream {} O5 (a) O6 (a) (b) O8 (a): (i) pooled [37.2, 48.1, 0.9]; (ii) mean over sessions [48.0, 43.3, 1.3]
O5 (a) O6 (a) (b) O8 (b): (i) pooled [43.0, 67.3, 1.2]; (ii) mean over sessions [57.0, 61.7, 2.0]
O5 (a) O6 (b) (a) O8 (a): (i) pooled [37.2, 50.9, 1.3]; (ii) mean over sessions [48.0, 43.9, 1.7]
O5 (a) O6 (b) (a) O8 (b): (i) pooled [42.3, 64.5, 1.6]; (ii) mean over sessions [55.5, 55.9, 2.4]
 []
>>>OUT stream {} O5 (a) O6 (b) (b) O8 (a): (i) pooled [37.2, 50.5, 1.2]; (ii) mean over sessions [48.0, 43.6, 1.6]
O5 (a) O6 (b) (b) O8 (b): (i) pooled [42.3, 64.0, 1.5]; (ii) mean over sessions [55.5, 55.5, 2.3]
O5 (a) O6 (c) (a) O8 (a): (i) pooled [37.2, 52.8, 1.5]; (ii) mean over sessions [48.0, 48.3, 1.7]
O5 (a) O6 (c) (a) O8 (b): (i) pooled [43.4, 72.2, 2.0]; (ii) mean over sessions [57.1, 66.8, 2.6]
 []
>>>OUT stream {} O5 (a) O6 (c) (b) O8 (a): (i) pooled [37.2, 52.5, 1.3]; (ii) mean over sessions [48.0, 48.1, 1.6]
O5 (a) O6 (c) (b) O8 (b): (i) pooled [43.4, 71.8, 1.8]; (ii) mean over sessions [57.1, 66.5, 2.4]
O5 (b) O6 (a) (a) O8 (a): (i) pooled [37.2, 50.7, 1.2]; (ii) mean over sessions [48.0, 46.5, 1.7]
O5 (b) O6 (a) (a) O8 (b): (i) pooled [43.0, 70.9, 1.7]; (ii) mean over sessions [57.0, 66.3, 2.6]
 []
>>>OUT stream {} O5 (b) O6 (a) (b) O8 (a): (i) pooled [37.2, 50.3, 1.1]; (ii) mean over sessions [48.0, 46.3, 1.5]
O5 (b) O6 (a) (b) O8 (b): (i) pooled [43.0, 70.4, 1.5]; (ii) mean over sessions [57.0, 65.9, 2.3]
O5 (b) O6 (b) (a) O8 (a): (i) pooled [37.2, 52.6, 1.6]; (ii) mean over sessions [48.0, 46.2, 2.1]
O5 (b) O6 (b) (a) O8 (b): (i) pooled [42.3, 66.7, 2.0]; (ii) mean over sessions [55.5, 58.9, 2.8]
 []
[... 46 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 29000 panichello-2024.yaml
```

```
# Claims for Panichello, Jonikaitis, Oh, Zhu, Trepka and Moore (2024), Nature, "Intermittent rate
# coding and cue-specific ensembles support working memory", tested on DRYAD kkwh70sct.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
# protocol as stated in docs/protocol.md (Reader).
#
# Text read: the version of record from PubMed Central (PMC11634780, JATS flattened to
# paper/10.1038-s41586-024-08139-9.txt), with main text, Methods, Extended Data legends, the
# Reporting Summary and the Peer Review File. No PDF of the article was available, so the plots of
# Figs 1 to 6 were not seen. The Peer Review File PDF reprints panels of Extended Data Figs 2, 4,
# 5, 6, 7 and 10 as Figs R2 to R15; pages 11, 14 to 19, 21, 27 and 28 were viewed. A value called
# "read off the plot" below is approximate and is context, never a target.
# Of the dataset, only the title was read for its content; the registry's own listing of the target
# also showed its file count, total size, file format and the name of one file. No file was opened,
# and nothing below rests on that listing.
#
# Code read: https://github.com/panichem/SingleTrialDynamics, commit 06492ac. It holds functions,
# not scripts that make the figures: task/taskCode.m (the MGS task), clust/clusterMassOneSampZ.m
# (On states), bmm/ (beta mixtures) and ccgs/ (CCGs and jitter). The classifier, tuning, population
# rate, regression, dPCA, Manhattan distance and joint selectivity code is not there.
#
[... 410 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29001 panichello-2024.yaml | head -c 29000
```

```
ate (On 1, Off 0) immediately
    after fixation offset, with cue location and task as co-regressors; coefficients are averaged over
    a monkey's sessions, with a bootstrap over sessions (Extended Data Fig 2c legend). O2 and O9 are
    open. Trials are the correct ones (Data preprocessing). Reproduced when the mean coefficient is
    negative and the 95% bootstrap interval is below zero in all three monkeys; partially reproduced
    when that holds in two. Read off the plot in Peer Review File Fig R5, the coefficients are about
    -37 (A), -15 (H) and -12 ms (J).
- id: edfig6a-off-states-carry-no-code
  statement: Decoders trained on Off states do not decode held-out Off states above chance; only
    decoders trained and tested on On states do.
  source: Results, Coordinated, intermittent rate-coding of memoranda, paragraph 1; Extended Data Fig.
    6a; Peer Review File, page 18
  quote: classifiers trained only on Off states and tested on held-out Off states did not perform
    reliably above chance (Extended Data Fig. 6a ), suggesting that Off states reflect time periods
    with no reliable information
  criterion: As DECODER, with only trials labelled Off (or On) at a time point entering the training
    set or held out as test; test confidence averaged over 500 to 1,400 ms, per session (Classification
    of cue location, cross-state). The test is not named for this panel; SIGN-RANK over sessions
    against 0.5, the paper's test for other session means, is used. The finding for Off is a claim of
    absence. Reproduced when training and testing on On is significantly above 0.5 and the other three
[... 462 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +58001 panichello-2024.yaml; python3 - <<'E'
import yaml,collections
a=yaml.safe_load(open('panichello-2024-01.yaml'));c=yaml.safe_load(open('panichello-2024.yaml'))
print(collections.Counter(o['outcome'] for o in a['outcomes']),len(a['outcomes']),len(c['claims']))
print({x['id'] for x in c['claims']}^{o['claim'] for o in a['outcomes']})
print([(o['claim'],o.get('assumed')) for o in a['outcomes'] if o['outcome']!='blocked'])
print(collections.Counter(f.get('severity') for f in a['findings']),len(a['findings']))
E
```

```
an average of 1.4 ± 0.2% of neuronal pairs exhibited significant CCGs to
    that cue location during memory delay
  depends_on:
  - ccg-prevalence
  expected:
  - quantity: pairs jointly selective for a given cue location
    value: 1.47
    tolerance: 0.4
    unit: percent
  - quantity: pairs with a significant CCG for a given cue location
    value: 1.4
    tolerance: 0.2
    unit: percent
  criterion: A unit is selective when a one-way ANOVA of its rate from 0 to 400 ms after cue on cue
    location has P < 0.05, and it prefers the location of its greatest mean rate; a pair is jointly
    selective when both prefer the same location (Joint selectivity). Percentages are per location,
    averaged over the eight and over sessions. Reproduced when both are within tolerance, partially
    reproduced when one is, under one reading of O5, O6 and O8, the last read here for pairs, (a) all
    pairs of the session or (b) pairs of units above 1 Hz.
- id: fig6d-joint-selectivity-connectivity
[... 79 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 29500 wmstates.py
```

```
"""Loading and measures for Panichello et al. (2024), DRYAD kkwh70sct, version 475316.

Every parameter comes from the claims file (claims/panichello-2024.yaml), whose header defines
RATES, DECODER, STATES, SPLIT, CCG and MANHATTAN from the paper's Methods and its code
(github.com/panichem/SingleTrialDynamics, commit 06492ac). O1 to O11 are the open details it lists.
Choices made here are marked "assumption" or "standard choice".
"""
import glob
import os
import zlib
from pathlib import Path

import numba as nb
import numpy as np
import scipy.io
from scipy import stats

DATASET, VERSION = "kkwh70sct", "475316"
DATA = str(Path("/tmp") / "dryad" / DATASET / VERSION)            # where the registry stages the pinned version
PAPER = "panichello-2024"
[... 728 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29501 wmstates.py; cat ensembles.py
```

```
einsum("ts,tsu->tu", m.astype(np.float32), z) for m in (on, off)], 2)
    n = np.stack([on.sum(1), off.sum(1)], 1).astype(float)

    def curves(c):
        S = np.stack([sums[c == k].sum(0) for k in range(1, 9)])
        N = np.stack([n[c == k].sum(0) for k in range(1, 9)])
        with np.errstate(invalid="ignore", divide="ignore"):
            f = (S / N[:, None]).transpose(1, 0, 2)
        best = np.argmax(np.nan_to_num(f.sum(2), nan=-np.inf), 1)
        shift = (best[:, None] + np.arange(8)) % 8
        return np.take_along_axis(f, shift[:, :, None], 1)
    true = curves(cue)
    zero = np.mean([curves(rng.permutation(cue)) for _ in range(null)], 0)
    return true, true - zero


def rm_anova(f):
    """Location x state interaction of a two-way repeated measures ANOVA; units x 8 x 2, no gaps."""
    n, a, b = f.shape
    g = f.mean()
[... 658 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; grep -n -A32 "^##### \[20\]" decoding.all.txt; python3 -I - <<'E'
import re
t=open('/tmp/claude-1001/decoding.txt').read()
import collections
d=collections.defaultdict(list)
for m in re.finditer(r"(\d{6}) \{'correct': (\d+), 'incorrect': (\d+), 'target_break': (\d+), 'fix_break': (\d+)",t):
    n,c,i,tb,f=m.groups();c,i,tb,f=map(int,(c,i,tb,f));d[n[:2]].append((c/(c+i+tb),c/(c+i),c/(c+i+tb+f),c,i+tb))
for k,v in d.items():
    print(k,len(v),'mean',[round(sum(x[j] for x in v)/len(v),4) for j in range(3)],'min',[round(min(x[j] for x in v),4) for j in range(3)],'pooled',round(sum(x[3] for x in v)/sum(x[3]+x[4] for x in v),4))
E
grep -n -A75 "^##### \[8\]" ensembles.all.txt | head -130
```

```
491:##### [20] code id=f77d32dc meta={'tags': ['claim:fig1b-performance']}
492-t = info.assign(wrong=info.incorrect + info.target_break)
493-t["a: completed"] = t.correct / (t.correct + t.wrong)
494-t["a, target_break left out"] = t.correct / (t.correct + t.incorrect)
495-t["b: with fixation breaks"] = t.correct / (t.correct + t.wrong + t.fix_break)
496-cols = ["a: completed", "a, target_break left out", "b: with fixation breaks"]
497-print("target_break, as the README defines it, ends a trial in its response period without reward, so (a) counts it as an error")
498-print("proportion correct, both tasks pooled; mean over each monkey's sessions, then the lowest session")
499-print(t.groupby("monkey")[cols].mean().round(3).to_string())
500-print(t.groupby("monkey")[cols].min().round(3).to_string())
501-print("\nIf a share q of the completed trials belongs to one task, that task's proportion correct is at least 1 - (1 - pooled) / q:")
502-for q in (0.5, 0.45, 0.4):
503-    low = 1 - (1 - t[cols]) / q
504-    print(f"  q = {q}:", low.groupby(t.monkey).mean().round(3).to_dict("index"))
505->>>OUT stream {} target_break, as the README defines it, ends a trial in its response period without reward, so (a) counts it as an error
506-proportion correct, both tasks pooled; mean over each monkey's sessions, then the lowest session
507-        a: completed  a, target_break left out  b: with fixation breaks
508-monkey                                                                 
509-A              0.950                     0.953                    0.912
510-H              0.867                     0.894                    0.721
[... 93 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; for r in 13; do grep -n -A95 "^##### \[$r\]" decoding.all.txt | head -110; done; grep -n -A85 "^##### \[5\]" split.all.txt | head -130; grep -n -A45 "^##### \[6\]" split.all.txt
```

```
320:##### [13] code id=7b405ea8 meta={}
321-O2 = {"a": "O2 (a)", "b": "O2 (b)"}
322-
323-
324-def states_of(z, cue, seed, want=None, **options):
325-    """STATES: labels under both readings of O2, and the confidence with real labels."""
326-    want = np.ones(len(cue), bool) if want is None else want
327-    conf = W.decode(z, cue, seed, W.NSHUF, want=want, **options)[want]
328-    return {"a": W.label_states(conf)[0], "b": W.label_states(conf, two_sided=True)[0]}, conf[:, 0].copy()
329-
330-
331-def preferred(conf, cue):
332-    """The cue location with the greatest mean confidence over the delay (Population firing rates)."""
333-    m = conf[:, D].mean(1)
334-    return 1 + int(np.argmax([m[cue == k].mean() for k in range(1, 9)]))
335-
336-
337-def analyse(path, number):
338-    d = W.load(path)
339-    ok = d["correct"]
[... 209 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; grep -n -A25 "^##### \[10\]" ensembles.all.txt|head -40; grep -n -A25 "^##### \[41\]" decoding.all.txt | head -34; cd - >/dev/null; grep -n -i -E "480|1 ?Hz|population firing|pre-?cue|held-out|normali[sz]ed" paper/*.txt | cut -c1-700 | head -30
```

Result: not kept, because it reads the paper's text.

**Agent**

# Verification report, round 2: doi:10.1038/s41586-024-08139-9, DRYAD kkwh70sct v475316

The claims file has 44 claims. The attempt record has 44 outcomes with matching ids: 20 reproduced, 8 partially_reproduced, 7 not_reproduced and 9 blocked. I did not re-run anything.

## 1. Outcomes and assumptions

**I agree with all 44 outcomes.** Two moved to my round-1 outcome (fig1b-performance, ccg-prevalence). On one I now accept the author's outcome (fig3-confidence-lapses).

| Claim | Outcome | Comment |
|---|---|---|
| recording-yield | reproduced: agree | It relies on the 1,000-spike exclusion having been applied before deposit. This is stated in the deviations but not flagged `assumed: true`. I would flag it. |
| fig1b-performance | partially_reproduced: agree | The files do not show that both of H's tasks reach 0.73. The criterion defines no partial outcome, but this one is explained. One note is wrong (section 2). |
| fig3-confidence-lapses | partially_reproduced: accept (round 1: reproduced) | The criterion says to run both O2 readings and names no deciding one. O2 (b) meets it. O2 (a) fails in one session, which read literally is not_reproduced. A partial outcome is a fair summary, and the record states the conflict. |
| edfig5b-component-modes | reproduced: agree, fragile | Seed 0 passes under both readings. Of the other four seeds, only three pass under (b) and none under (a) (section 2). |
| fig4b-states-per-trial, fig4c-state-durations, confidently-incorrect-rare | partial, not, partial: agree | The outcomes hold in every combination of O2 and O4 shown. |
| edfig6a-off-states-carry-no-code | reproduced: agree | O2 (a) is set by the criterion. O2 (b) would be partial. |
| fig4d-tuning-by-state, edfig7-tuning-each-monkey | reproduced: agree | Seed 1 and O1 (b) confirm both. |
| fig4d-variance-explained | not_reproduced: agree | O1 (b) comes closest in all 25 sessions (8.45 and 0.82, ratio 10.3). The 11.2 under O11 (b) covers 14 sessions, and declining to use it is reasonable. |
| fig4e (3 claims) | not, reproduced, not: agree | All five seeds agree, as do O1 (b) and O11 (b). |
| ccg-prevalence | reproduced: agree | 47,340 pairs, 1.19% and 11,937 are all within tolerance under one combination, as the criterion allows. |
| fig5f-manhattan-delay | reproduced: agree | O6 (b) weakens it to P between 0.0058 and 0.065. |
| fig5f-manhattan-on, edfig9b-matched-on | reproduced: agree, weak | P = 0.12 and 0.10 with 25 shuffles. O5 (b) reverses both. |
| fig5f-manhattan-off | reproduced: agree | It also holds with time matched (P = 0.00073). |
| edfig7-manhattan-each-monkey | partially_reproduced: agree | H is significant during On states, also with time matched. |
| edfig9b-matched-delay-and-off | reproduced: agree | The location groups are not rate-matched here, and the record says so. |
| 9 blocked claims | agree | Eight are data_missing. fig5d-example-session is metadata_insufficient. |
| All others | agree | Reasons as in round 1. |

**Assumptions**
- Every outcome flagged `assumed: true` states its assumptions, and they are reasonable. The main ones are O2 (a), one label shuffle kept over time, O11 (a), O5 to O7 (a), monkeys assigned by date, and a task share of at least 40%.
- fig6b-cross-temporal-generalization and edfig5-gaussian-mixture were run only under O11 (a). The deviations say so, but neither is flagged `assumed`.

**Claims file.** I found no misreading of the paper that changes a test.

## 2. Text against the printed outputs

**Not supported by the outputs**

1. Record, fig1b notes: "Averaged over sessions, as the criterion words it, reading (a) gives 0.937, 0.809 and 0.974."
   - Decoding cell 20 prints these as each monkey's lowest session.
   - The session averages are 0.950, 0.867 and 0.982, the values the note gives first. The outcome does not change.
2. Record, edfig5b notes, against decoding cell 41:
   - "Under (b) all five seeds stay within tolerance (upper 0.684 to 0.692, lower 0.461 to 0.484)." Seed 1 prints 0.456, below the 0.46 bound. The range is 0.456 to 0.485.
   - "Under (a) the lower mode falls to 0.442 under seeds 1 and 3 and 0.454 under seed 4, outside it." The cell prints 0.437 (seed 1), 0.452 (seed 2), 0.435 (seed 3) and 0.459 (seed 4). All four are outside, including seed 2, which the note omits.
   - My round-1 reason and the response "The notes give these values" rest on the earlier run.
3. README run times: "About 25 minutes on four cores", "About 42 minutes", "About 37 minutes". The notebooks print 35.5 (decoding cell 70), 66.3 (split cell 27) and 62.5 minutes (ensembles cell 44).
4. Record, finding 12 (Fig 4e): On rates "rise in monkey H only". Split cell 17 also prints a small positive mean for J (+0.23 s.d.). No test per monkey is printed.
5. Statements with no output behind them:
   - fig4d-tuning notes: left-out units are "mostly from halves with few On states". No count per half is printed.
   - Ensembles cell 6: the explanation of the two round-1 mismatches (a single spike at that location). Only the 120 of 120 is printed (cell 5).

**Small mismatches between the text and the re-executed outputs.** None changes an outcome.

| Where | Text | Printed |
|---|---|---|
| edfig5b conclusion (decoding cell 42) and notes | lower mode 0.475 (a), 0.484 (b) | 0.477, 0.485 (cell 41) |
| edfig5b notes, by monkey | A 0.787 and 0.358; J 0.591 | 0.789 and 0.364; 0.589 |
| edfig5b notes, O11 (b) | lower mode 0.363 | 0.342 (a), 0.362 (b) |
| fig4c notes, O11 (b) | 15.6 and 116.8 ms | 15.8 and 116.7 (cell 50) |
| fig4c notes, seeds | up to 166.7 ms | 166.6 |
| fig4d conclusion (split cell 9) and notes | F = 425.7; 1,759.0 | 425.8; 1,759.1 (cell 8) |
| edfig7-tuning conclusion (split cell 15) and notes | P 1.6e-107 | 1.4e-107 (cell 14) |
| fig4e-on notes, O11 (b) | -4.36 | -4.41, from 19 sessions (cell 17) |
| fig4e-off-below-on notes, O11 (b) | 3.90, P = 0.00063 | 3.94, P = 0.000539, from 19 sessions (cell 25) |
| fig4e-off-below-on notes, Hz | 0.888 | 0.887 (cell 19) |
| fig5f-off conclusion (ensembles cell 22), notes, finding 9 | 8.75; matched 4.14 | 8.74; 4.17 (cell 21) |
| fig5f-off notes, matched O6 (b) | P = 0.0017 | 0.0016 |
| fig5f-on notes, monkey J | -5.01 | -5.02 (cell 18) |
| edfig9b Off conclusion (ensembles cell 31) and notes | 5.12; matched 2.43 | 5.11; 2.45 (cell 30) |
| edfig9b-on notes and response | matched P = 0.13; A 4.27, H 14.53, J -3.59 | 0.14; 4.28, 14.52, -3.58 (cell 33) |

The text seems to come from an earlier execution, so the seeds do not give identical numbers on re-execution. The record should be updated from this run, or say that the last digits vary.

**Omissions**
- The fig4e notes give 24 sessions. Seeds 1 and 2 have 23, seed 3 has 25 and O11 (b) has 19.
- The edfig7-manhattan notes do not say that monkey A is also significant during On states under O5 (b) (P = 0.0098, ensembles cell 24).

**What checks out**
- All other "Result" sentences match their outputs.
- The outcome tables in the three Summaries and the README match the record. The Summary prose is supported.

**My round-1 reasons.** They are reported faithfully, close to my wording, with the relevant problem numbers attached. The two `agrees: false` entries (fig1b, fig3) are consistent with my report. For ccg-prevalence, `agrees: true` beside "may be fully reproduced" is fair.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. CCG pair count | Resolved: 47,340 printed |
| 2. Shuffles and pair cap | Partly: On has 25 shuffles; delay and Off keep 12, variants 4, and the 25,000-pair cap stays |
| 3. Time in state | Resolved by the time-matched control |
| 4. Missing O1 (b) and O11 (b) | Partly: done for fig4e; O1 (b) done for fig4d |
| 5. One halving | Resolved for fig4e (five seeds); partly for fig4d (two seeds) |
| 6. fig1b bound | Resolved |
| 7. "All SGD" variant | Resolved: removed |
| 8. Five-trial shortcut | Resolved: checked in one session (On 0.82 to 0.85 against 0.90 per trial) |
| 9. Signed-rank correction | Resolved |
| 10. 480-unit conflict | Resolved: disclosed and added as a finding |
| 11. Dataset version | Resolved as a disclosure; the older version is still unread |
| 12. Session 240214 | Resolved: 21.3% falls to 6.6% with drift removed |
| 13. CCG mismatches | Resolved: 120 of 120 |
| 14. NaN session | Resolved: 221020 named |

**What remains that bears on a conclusion**
- **O11 (b) for states.** Above 100 units it leaves almost no On states (0.09 per trial). It was not run for the cross-state, cross-temporal or On and Off Manhattan claims. For Fig 4d it is in effect untested above 100 units. All claims about On states therefore depend on the default solver.
- **fig4d-variance-explained.** It is close to the partial threshold under O1 (b) (10.3 against 10.8), with only two halvings run.
- **On-state Manhattan claims.** The absence depends on O5 (a). The mean z is large (7.13 and 5.35), and the pair cap lowers z.
- **Off-state Manhattan claim.** The time-matched control supports an effect beyond unequal time. Firing rates still differ between locations and were not controlled.
- **edfig5b.** It passes or fails by seed, as above.

## 4. Critical findings

No finding is rated `critical`. Of the 18 findings, 1 is `major`, 4 are `minor` and 13 about the paper have no severity. None gives `versions` or `fixed_in`.

I would not raise any of them to critical:
- **Finding 1, missing variables (major):** right. Decoding cell 8 shows it, and it blocks eight claims.
- **Finding 2, no subject named (minor):** right. Decoding cell 10 shows it.
- **Finding 3, no fixation breaks in 2024 (minor):** right. Decoding cell 9 shows it.
- **Finding 4, units without spikes (minor):** right. Decoding cell 11 shows it.
- **Finding 18, 480 units (minor):** right. Decoding cell 10 shows the only 480-unit file is 221019 and that no 2021 session exceeds 160 units. The files assign no monkey, so this does not show data filed under the wrong subject.

## End of run

24 turns, 2 minutes, $2.09 at API prices, result: success.
