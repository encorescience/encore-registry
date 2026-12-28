# even-chen-2019 · claims-check · run 48792481975

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls paper/ | grep -i even; cat claims/even-chen-2019.yaml; grep -n -A40 "Reader" docs/protocol.md | head -120
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f5889c16-3815-4f81-8c44-60c769c82f50/tool-results/b1mtfnm34.txt"
}
```

```
1	# Claims for Even-Chen, Sheffer, Vyas, Ryu & Shenoy (2019), PLoS Comput Biol 15(2), e1006808,
2	# on dandiset 000121.
3	# Written by an agent (model claude-opus-5-5, Claude Code, runner GitHub Actions), 2026-12-11,
4	# protocol pilot-20 (docs/protocol.md, Reader).
5	#
6	# Text read: the version of record as served by Europe PMC (PMC6402694, open access JATS,
7	# flattened to paper/10.1371-journal.pcbi.1006808.txt): Introduction, Materials and methods,
8	# Results, Discussion and the legends of Figs 1 to 4. The paper has no supplement (the PMC record
9	# says so, and the text cites none). No PDF was available; no figure had to be read, as every
10	# claim below rests on a sentence of the text or a legend.
11	#
12	# Code: the paper links no analysis code. It names scikit-learn for the SVMs (Methods,
13	# Classification with support vector machines). Its Data Availability statement points to
14	# http://www.stanford.edu/~shenoy/Data/Even-ChenEtAlPLoSCompBio2019.zip; the dandiset is taken
15	# to be the public deposit of the same recordings.
16	#
17	# Data the paper used (Materials and methods, Experimental design and Neural recording).
18	# - Two rhesus monkeys, J and R, instructed-delay center-out-and-back reaches. Target acceptance
19	#   window a 2 cm box, hold 500 ms, delays uniform 300 to 700 ms (J) and 400 to 900 ms (R); 10% of
20	#   trials had no delay and were removed from the analysis; trials failed after 5 s.
[... 633 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 83,200p docs/protocol.md; ls paper/; python tools/claims_check.py claims/even-chen-2019.yaml paper/10.1371-journal.pcbi.1006808.txt
```

Result: not kept, because it reads the paper's text.

**Agent**

Checker passes. Now the paper text.

**Agent calls Bash**

```bash
wc -l paper/*.txt; cat paper/10.1371-journal.pcbi.1006808.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd paper; fold -w 2000 -s 10.1371-journal.pcbi.1006808.txt | sed -n '1,400p' | grep -v '^\s*$' | awk '{print NR": "$0}' > $TMPDIR/p.txt; wc -c $TMPDIR/p.txt; head -c 36000 $TMPDIR/p.txt | tail -c 34000
```

```
<persisted-output>
Output too large (33.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f5889c16-3815-4f81-8c44-60c769c82f50/tool-results/bed86mnxu.txt

Preview (first 2KB):
72208 /tmp/claude-1001/p.txt
uration Writing – review & editing 3 http://orcid.org/0000-0002-4607-7447 Ryu Stephen I. Resources Writing – review & editing 4 Shenoy Krishna V. Conceptualization Data curation Funding acquisition Resources Supervision Writing – review & editing 1 3 5 6 7 8 
8: 1 Department of Electrical Engineering, Stanford University, Stanford, CA, United States of America 2 Department of Computer Science, Stanford University, Stanford, CA, United States of America 3 Department of Bioengineering, Stanford University, Stanford, CA, United States of America 4 Department of Neurosurgery, Palo Alto Medical Foundation, Palo Alto, CA, United States of America 5 Department of Neurobiology, Stanford University, Stanford, CA, United States of America 6 The Bio-X Program, Stanford University, Stanford, CA, United States of America 7 The Stanford Neurosciences Institute, Stanford University, Stanford, CA, United States of America 8 Howard Hughes Medical Institute, Stanford University, Stanford, CA, United States of America Haith Adrian M Editor Johns Hopkins University, UNITED STATES KVS is a consultant for Neuralink Corp. and is on the scientific advisory board for CTRL-Labs Inc., MIND-X Inc., Inscopix Inc. and Heal Inc. These entities did not support this work. * E-mail: [removed: an e-mail address] 2 2019 22 2 2019 15 2 328945 e1006808 7 6 2018 21 1 2019 22 02 2019 17 03 2019 28 02 2026 © 2019 Even-Chen et al 2019 Even-Chen et al https://creativecommons.org/licenses/by/4.0/ This is an open access article distributed under the terms of the Creative Commons Attribution License , which permits unrestricted use, distribution, and reproduction in any medium, provided the original author and source are credited. Voluntary movements are widely c
[... 2 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f5889c16-3815-4f81-8c44-60c769c82f50/tool-results/bed86mnxu.txt"
}
```

```
1	72208 /tmp/claude-1001/p.txt
2	uration Writing – review & editing 3 http://orcid.org/0000-0002-4607-7447 Ryu Stephen I. Resources Writing – review & editing 4 Shenoy Krishna V. Conceptualization Data curation Funding acquisition Resources Supervision Writing – review & editing 1 3 5 6 7 8 
3	8: 1 Department of Electrical Engineering, Stanford University, Stanford, CA, United States of America 2 Department of Computer Science, Stanford University, Stanford, CA, United States of America 3 Department of Bioengineering, Stanford University, Stanford, CA, United States of America 4 Department of Neurosurgery, Palo Alto Medical Foundation, Palo Alto, CA, United States of America 5 Department of Neurobiology, Stanford University, Stanford, CA, United States of America 6 The Bio-X Program, Stanford University, Stanford, CA, United States of America 7 The Stanford Neurosciences Institute, Stanford University, Stanford, CA, United States of America 8 Howard Hughes Medical Institute, Stanford University, Stanford, CA, United States of America Haith Adrian M Editor Johns Hopkins University, UNITED STATES KVS is a consultant for Neuralink Corp. and is on the scientific advisory board for CTRL-Labs Inc., MIND-X Inc., Inscopix Inc. and Heal Inc. These entities did not support this work. * E-mail: [removed: an e-mail address] 2 2019 22 2 2019 15 2 328945 e1006808 7 6 2018 21 1 2019 22 02 2019 17 03 2019 28 02 2026 © 2019 Even-Chen et al 2019 Even-Chen et al https://creativecommons.org/licenses/by/4.0/ This is an open access article distributed under the terms of the Creative Commons Attribution License , which permits unrestricted use, distribution, and reproduction in any medium, provided the original author and source are credited. Voluntary movements are widely considered to be planned before they are executed. Recent studies have hypothesized that neural activity in motor cortex during preparation acts as an ‘initial condition’ which seeds the proceeding neural dynamics. Here, we studi
[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '20,60p' $TMPDIR/p.txt | head -c 30000
```

```
20: neural state is correlated with max speed for reaches to same distance (data combined across horizontal and vertical configurations). Regression was fit for each reach distance separately, confirming that this axis encodes speed independent of target distance. We first oriented the space with respect to the x , y position of the target by defining a ‘spatial plane’. To define the ‘spatial plane’ ( Fig 2a bottom row, gray plane) which reflects the x , y position of the target, we used linear regression on the top PCs (6 for J, 5 for R; see Methods ) to yield two orthogonal axes, x neural , and y neural . Thus, x neural , and y neural are each just a linear combination of the top PCs ( Fig 2b ). The spatial plane captures a large percentage of the overall variance of the trial-averaged neural responses for the ring, horizontal, vertical, and 3-rings tasks: 66.8%, 64.4%, 47.7%, and 68.2% (monkey J), 33.7%, 30.7%, 31.0%, 30.1% (monkey R) for each task, respectively ( p < 1e-4 for both monkeys). The difference between the monkeys is likely a result of the array quality difference (see Methods ). Interestingly, at target onset, the neural states projected onto this plane start at the center of this plane, start to diverge after 50 ms (R: 75 ms), and converge to the steady neural states after J: 300 ms, R: 400ms ( Fig 2c ). It is worth noting that reach direction and distance are encoded together as x , y coordinates, rather than in orthogonal subspaces. This joint encoding was not simply a consequence of the method of constructing this subspace (regressing to x , y ); even when the population activity is regressed only to a unit vector in the target direction (without distance information), the resulting neural states are structured nearly identically to the structure in Fig 2a . To show that the neural state on the spatial plane is predictive of the upcoming reach and is not merely a result of the visual stimuli, we examined the relationship between the neural states
[... 14 more lines not kept]
```

**Agent**

The checker passes and I've read the full paper. Now I'll make the edits I can support from the text.

**Agent calls Bash**

```bash
cd .. && python - <<'EOF'
p='claims/even-chen-2019.yaml'
s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1, a
    s=s.replace(a,b)
rep("""#   (912). A further 2237 3-rings trials were held out for SVM hyperparameter searches.""",
"""#   (912). SVM hyperparameter searches used a held-out dataset of 2237 3-rings trials; the paper
#   does not say whether these are among the counts above.""")
rep("""    with a delay; (c) successful center-out trials with or without a delay. Reproduced when all
    four counts are within tolerance under one reading.""",
"""    with a delay; (c) successful center-out trials with or without a delay; (d) any of (a) to (c)
    counting the return reaches to the center as trials too, as the task is center-out-and-back.
    Reproduced when all four counts are within tolerance under one reading.""")
rep("""    conditions of the monkey; (c) of the variance within the top PCs. The test behind p < 1e-4 is
    not named (O7); the reading used is a permutation test that shuffles target labels across
    trials, refits the plane and recomputes the share (10000 shuffles, so p < 1e-4 means no
    shuffle reaches the observed share). Reproduced when all eight values are within tolerance
    under one reading and the permutation p is below 1e-4 for each monkey.""",
"""    conditions of the monkey; (c) of the variance within the top PCs. The test behind p < 1e-4 is
    not named and its null is not given (O7). Readings are (a) a permutation test that shuffles
    target labels across trials, refits the plane and recomputes the share; (b) the share in the
    fitted plane against the shares of random 2-D planes in the same space. Each uses 10000
    draws, so p < 1e-4 means no draw reaches the observed share. Reproduced when all eight values
    are within tolerance under one reading of the share and p is below 1e-4 for each monkey under
    one reading of the test.""")
rep("""  statistics:
  - about: speed axis against maximum speed, per distance
    p: 0.05
    p_relation: "<"
    n: 12 distances per monkey
  expected:
  - {quantity: J distances""","""  expected:
  - {quantity: J distances""")
rep("""    as in (a). Pearson correlation, all trials of all tasks.""",
"""    as in (a). The correlation test is not named (O7); readings are Pearson and Spearman, all
    trials of all tasks.""")
rep("""    angular error decreases from the 4 cm to the 12 cm ring in both; not reproduced when the ANOVA
    finds a difference (p < 0.05) in either.""",
"""    angular error decreases from the 4 cm to the 12 cm ring in J (the text gives the decrease for
    Fig 4c, which shows monkey J only; R is reported); not reproduced when the ANOVA finds a
    difference (p < 0.05) in either.""")
rep("""    What the distance error is compared with is not said; readings are (a) the arc errors of each
    ring separately, restricted as in arc-error-distance-independent; (b) the arc errors of the
    three rings pooled. Reproduced when the distance error is lower with p < 0.05 in both monkeys
    under one reading.""",
"""    What the distance error is compared with is not said; readings are (a) the arc errors of each
    ring separately, restricted as in arc-error-distance-independent, the distance error lower
    than each ring's; (b) the arc errors of the three rings pooled. The text names no monkey and
    Fig 4 shows monkey J only. Reproduced when the distance error is lower with p < 0.05 in J
    under one reading; R is reported.""")
s=s.rstrip('\n')+'\n'
open(p,'w').write(s)
EOF
grep -n "^checks" claims/even-chen-2019.yaml
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
cd .. && cat >> claims/even-chen-2019.yaml <<'EOF'
checks:
- date: 2026-12-11
  kind: agent
  model: claude-opus-5-5
  ready: true
  changes:
  - speed-axis-within-distance, removed the statistics entry; p < 0.05 there is the threshold used to count distances (11 of 12), a method and not a result.
  - spatial-plane-variance, the permutation test was given as the only test though the paper names no test or null; it is now one of two named readings, with random planes as the other.
  - r-trial-counts and j-sessions-complete, added the reading that counts return reaches, since the Methods describe center-out-and-back reaches and do not say which trials are counted.
  - distance-error-below-direction, the criterion required the result in both monkeys; the text names no monkey and Fig 4 shows monkey J only, so J decides and R is reported. Reading (a) now says the distance error must be lower than each ring's.
  - arc-error-distance-independent, the decrease of angular error was required in both monkeys; the text gives it for Fig 4c, monkey J only, so it is now required in J and reported for R. The F test p > .05 stays required in both, as the text says.
  - distance-after-speed, Pearson was given as the test though the paper names none; Spearman added as a reading.
  - opening comment, the 2237 held-out 3-rings trials were called further trials; the paper does not say whether they are among the reported counts.
  - open, arc-error-distance-independent and projected-distance-error-matches-direction are claims of absence whose test is only partly fixed (which F test; whether the arc errors are restricted to the 4 cm ring's range as in the Fig 4d inset). The criteria judge the restricted one-way ANOVA and Welch t-test and show the others; the paper cannot settle this.
  - open, the thresholds for "nearly identically", "nearly orthogonal", "most conditions", divergence and convergence times, and the reach time and movement onset definitions are not in the paper; the criteria name readings for each, as recorded.
EOF
python tools/claims_check.py claims/even-chen-2019.yaml paper/10.1371-journal.pcbi.1006808.txt; git status --short
```

Result: not kept, because it reads the paper's text.

**Agent**

The file is ready for an attempt. I made seven corrections and left two problems open that the paper cannot settle.

**Checker:** `claims/even-chen-2019.yaml: 24 claims, 24 quotes, 18 statistical values, 0 problems`. The first run also reported 0 problems, with 19 statistical values; the one fewer is the entry removed below.

**Changes, by claim:**
- **speed-axis-within-distance:** I removed the statistics entry. The p < 0.05 there is the threshold used to count distances (11 of 12), so it is a method, not a result.
- **spatial-plane-variance:** The paper never names the test behind p < 1e-4, but the file presented a made-up permutation test as the only one. That test is now one of two named readings; the other compares the fitted plane with random 2-D planes.
- **r-trial-counts and j-sessions-complete:** The task is center-out-and-back, and the paper doesn't say which trials it counts. I added a reading that counts the return reaches.
- **distance-error-below-direction:** The criterion required the result in both monkeys, but the text names no monkey and Fig 4 shows monkey J only. J now decides and R is reported. Reading (a) now says the distance error must be lower than each ring's error.
- **arc-error-distance-independent:** The paper gives the drop in angular error only for Fig 4c, which is monkey J. That part is now required in J only. The F test (p > .05) is still required in both monkeys, as the text says.
- **distance-after-speed:** The file named Pearson as the test, though the paper names none. I added Spearman as a second reading.
- **Opening comment:** It called the 2237 held-out 3-rings trials "further" trials. The paper doesn't say whether they are part of the reported counts, so I made the wording neutral.

**Open:**
- **Two claims that something is absent** (arc-error-distance-independent, projected-distance-error-matches-direction). The paper doesn't fix the test: it doesn't say which F test, or whether the arc errors are limited to the range possible on the 4 cm ring (as in the Fig 4d inset). The criteria judge the limited one-way ANOVA and the Welch t-test, and show the alternatives.
- **Thresholds the paper doesn't give.** These are "nearly identically", "nearly orthogonal", "most conditions", the divergence and convergence times, reach time and movement onset. Each criterion names its readings and calls them open.

All other statements, sources, statistics, expected values and tolerances match the paper. Each of the paper's main findings has a claim, and every claim comes from this paper.

I changed only `claims/even-chen-2019.yaml` and did not commit. Some untracked dotfiles (`.bashrc` and similar) appeared in the repo root during the run. I didn't touch them.

## End of run

10 turns, 2 minutes, $0.80 at API prices, result: success.
