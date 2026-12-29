# wickramasuriya-2019 · author-revise-3 · run 52475801827

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls . entries/wickramasuriya-2019 transcripts/wickramasuriya-2019; cat transcripts/wickramasuriya-2019/verifier-3-report.md; wc docs/protocol.md; ls -R entries/wickramasuriya-2019 | head -80
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
Tue Dec 29 08:24:57 UTC 2026
.:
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
[... 103 more lines not kept]
```

```
Exit code 1
bwrap: Can't get type of source .git/config.worktree.lock: No such file or directory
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

**Agent calls Bash**

```bash
ls attempts | grep wick; ls -R attempts/*wick* executed/*wick* claims/*wick* summaries/*wick* 2>/dev/null; cat attempts/*wick*; cat entries/wickramasuriya-2019/README.md entries/wickramasuriya-2019/entry.yaml
```

```
<persisted-output>
Output too large (50.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/8c7446a0-7e5e-4d4a-9922-ea1406ed450c/tool-results/bwuqzwmkl.txt

Preview (first 2KB):
wickramasuriya-2019-01.yaml
attempts/wickramasuriya-2019-01.yaml
claims/wickramasuriya-2019.yaml

executed/wickramasuriya-2019:
paper_order.ipynb
reproduce_wickramasuriya_2019.ipynb
result.json
schema_version: 3
id: wickramasuriya-2019-01
datasets:
- archive: physionet
  id: noneeg
  version: 1.0.0
  doi: 10.13026/c26q2z
  relation: primary
[... 48 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/wickramasuriya-2019-01.yaml"
}
```

```
1	schema_version: 3
2	id: wickramasuriya-2019-01
3	datasets:
4	- archive: physionet
5	  id: noneeg
6	  version: 1.0.0
7	  doi: 10.13026/c26q2z
8	  relation: primary
9	paper: doi:10.3389/fnins.2019.00780
10	date: 2026-12-21
11	entry: wickramasuriya-2019
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-5
19	    protocol: pilot-20
20	  runner:
[... 668 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/wickramasuriya-2019/README.md entries/wickramasuriya-2019/entry.yaml; cat executed/wickramasuriya-2019/result.json | head -60; git status --short
```

```
# wickramasuriya-2019

Tests Wickramasuriya, Amin and Faghih (2019), doi:10.3389/fnins.2019.00780, on PhysioNet noneeg
1.0.0 (doi:10.13026/c26q2z), the only published version. The notebooks stream the WFDB records
with `wfdb` and check every file they read against the version's SHA256SUMS.txt. `scr.py` holds
the loading, cvxEDA, the FOCUSS+ and GCV-FOCUSS+ deconvolution with the interior-point fit of
the rise and decay times, and the arousal state-space model with the High Arousal Index; its
docstring says where each parameter comes from.

Outcomes, from `reproduce_wickramasuriya_2019.ipynb`: reproduced are table1-participants,
table2-goodness-of-fit, fig4-participant1, 3, 4, 5 and 6, fig4-cognitive-above-emotional and
fig4-state-follows-hai; partially reproduced are table2-time-constants and
table3-simulated-recovery (both change with the random seed) and fig4-participant2;
table2-impulse-counts is not reproduced (38 to 54 impulses against the paper's 8 to 35).

All but the first rest on two things. The paper does not give p of its lp penalty or FOCUSS+'s
lambda_max; p = 0.5 and an amplitude-dependent lambda_max are assumed, chosen on simulated data
with known impulses by the check the paper reports in its Table 3. The paper does give the order
of the steps, FOCUSS+ once per start and then GCV-FOCUSS+ (Methods 1.2.2), and the main notebook
departs from it by using FOCUSS+ in every round, because in the paper's order this implementation
[... 87 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/show.py <<'E'
import json,sys
nb=json.load(open(sys.argv[1]))
sel=None if len(sys.argv)<3 else set(map(int,sys.argv[2].split(',')))
for i,c in enumerate(nb['cells']):
    if sel is not None and i not in sel: continue
    print(f"\n##### {i} {c['cell_type']} id={c.get('id')} tags={c['metadata'].get('tags')}")
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        t=o.get('text') or o.get('data',{}).get('text/plain','')
        print('--- OUT\n'+''.join(t))
E
python -I $TMPDIR/show.py executed/wickramasuriya-2019/paper_order.ipynb
```

```
<persisted-output>
Output too large (48.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/8c7446a0-7e5e-4d4a-9922-ea1406ed450c/tool-results/bp67cotpa.txt

Preview (first 2KB):
##### 0 markdown id=po-00 tags=None
# Wickramasuriya et al. (2019): the deconvolution in the paper's order of steps

Second notebook of the entry, on the same data (PhysioNet `noneeg` 1.0.0, doi:10.13026/c26q2z), the same claims file
(`claims/wickramasuriya-2019.yaml`) and the same helper (`scr.py`). It was added after the second verification round.

The paper fixes the order of its deconvolution (doi:10.3389/fnins.2019.00780, Methods 1.2.2, last paragraph): "randomly initializing
tau and performing the initialization step for u using FOCUSS+. Thereafter, we proceed with coordinate descent using
GCV-FOCUSS+ and the interior point method." The claims header reads it the same way. The main notebook,
`reproduce_wickramasuriya_2019.ipynb`, uses FOCUSS+ again in every round, which departs from the paper. Here Tables 2 and 3 and
Figure 4 are run in the paper's order, FOCUSS+ once per start (`restart=False`), at the two values of p the attempt considers, 0.5
and 1. The paper does not give p. Everything else (cvxEDA, segments, seeds, 10 starts, readings, criteria) is as in the main notebook.

The outcomes in the attempt record are those the second round reviewed, from the main notebook. Where this notebook gives a different
outcome under the claim's criterion, the record proposes the change for a third round.

[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/wickramasuriya-2019/scr.py; cat transcripts/wickramasuriya-2019/author-revise-2-report.md
```

```
<persisted-output>
Output too large (35.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/8c7446a0-7e5e-4d4a-9922-ea1406ed450c/tool-results/bkxky4ncf.txt

Preview (first 2KB):
"""Skin conductance deconvolution and arousal estimation for PhysioNet noneeg 1.0.0.

Loading, cvxEDA, sparse deconvolution of the phasic component (FOCUSS+, GCV-FOCUSS+ and an
interior-point fit of the SCR rise and decay times), and the binary state-space model of
sympathetic arousal with its High Arousal Index (HAI), as in Wickramasuriya, Amin and Faghih
(2019), doi:10.3389/fnins.2019.00780. Section numbers below are that paper's.

Where each parameter comes from:

- Ty = 0.5 s, Tu = 0.25 s, 0.1 <= tau_r <= 1.4, 1.5 <= tau_d <= 6, the 0.01 minimum impulse
  amplitude, FOCUSS+ to initialise u and GCV-FOCUSS+ to finish it, the interior point method
  for tau, random tau initialisations with the smallest squared error kept: paper, Methods
  1.2.2 and Discussion 3.1 (as summarised in the claims file header).
- cvxEDA with the tonic smoothness weight gamma = 0.001 in place of the 0.01 default, other
  settings at their defaults (10 s knots): Discussion 3.1. The cvxEDA code is a transcription of
  Greco et al. (2016)'s published Python function (the QP form).
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
python -I $TMPDIR/show.py executed/wickramasuriya-2019/paper_order.ipynb > $TMPDIR/po.txt; head -c 25000 $TMPDIR/po.txt
```

```
##### 0 markdown id=po-00 tags=None
# Wickramasuriya et al. (2019): the deconvolution in the paper's order of steps

Second notebook of the entry, on the same data (PhysioNet `noneeg` 1.0.0, doi:10.13026/c26q2z), the same claims file
(`claims/wickramasuriya-2019.yaml`) and the same helper (`scr.py`). It was added after the second verification round.

The paper fixes the order of its deconvolution (doi:10.3389/fnins.2019.00780, Methods 1.2.2, last paragraph): "randomly initializing
tau and performing the initialization step for u using FOCUSS+. Thereafter, we proceed with coordinate descent using
GCV-FOCUSS+ and the interior point method." The claims header reads it the same way. The main notebook,
`reproduce_wickramasuriya_2019.ipynb`, uses FOCUSS+ again in every round, which departs from the paper. Here Tables 2 and 3 and
Figure 4 are run in the paper's order, FOCUSS+ once per start (`restart=False`), at the two values of p the attempt considers, 0.5
and 1. The paper does not give p. Everything else (cvxEDA, segments, seeds, 10 starts, readings, criteria) is as in the main notebook.

The outcomes in the attempt record are those the second round reviewed, from the main notebook. Where this notebook gives a different
outcome under the claim's criterion, the record proposes the change for a third round.

| claim | main notebook | paper's order | proposed |
|---|---|---|---|
| table2-time-constants | partially reproduced | not reproduced in every run | not reproduced |
| table2-impulse-counts | not reproduced | partially reproduced under the claim's seed, sensitive to the seed | partially reproduced |
[... 310 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +25001 $TMPDIR/po.txt
```

**Agent calls Bash**

```bash
head -c 24000 entries/wickramasuriya-2019/scr.py
```

```
values of p (lowest R2
0.9838). Under the claim's draw both tau errors are below 10% for 3 of 6 participants at p = 0.5 and 1 of 6 at p = 1, where the
criterion asks for 5, and the counts are off by up to 29 at p = 0.5 and 159 at p = 1, where it allows 3. The other draws give at most 2
participants. The criterion's partial outcome needs two of the three parts.

##### 16 markdown id=po-16 tags=None
## Figure 4 in the paper's order

With tau fixed there is one sparse recovery per recording (FOCUSS+, then GCV-FOCUSS+), so the order of steps reaches Figure 4
only through tau. At p = 0.5 the recovery is over the whole recording, as in the main notebook, for five seeds and both resamplings.
At p = 1 it runs from the second relaxation on, without the physical stress, because the recovery at p = 1 is slow
over a whole recording; the main notebook shows at p = 0.5 that this leaves every Figure 4 outcome the same.

##### 17 code id=po-17 tags=['claim:fig4-participant1', 'claim:fig4-participant2', 'claim:fig4-participant3', 'claim:fig4-participant4', 'claim:fig4-participant5', 'claim:fig4-participant6', 'claim:fig4-cognitive-above-emotional', 'claim:fig4-state-follows-hai']
t0 = time.time()
CL4 = ["fig4-participant%d" % k for k in range(1, 7)] + ["fig4-cognitive-above-emotional"]
PERP = {k: PER[s] for k, s in PART.items()}
CUT = {k: int(round(PER[s]["relax2"][0] / scr.TY)) for k, s in PART.items()}
SET4 = [(1.0, "a", 0)] + [(0.5, "a", o) for o in OFFS] + [(0.5, "b", 0)]
ljobs, lkeys = [], []
[... 230 more lines not kept]
```

```
"""Skin conductance deconvolution and arousal estimation for PhysioNet noneeg 1.0.0.

Loading, cvxEDA, sparse deconvolution of the phasic component (FOCUSS+, GCV-FOCUSS+ and an
interior-point fit of the SCR rise and decay times), and the binary state-space model of
sympathetic arousal with its High Arousal Index (HAI), as in Wickramasuriya, Amin and Faghih
(2019), doi:10.3389/fnins.2019.00780. Section numbers below are that paper's.

Where each parameter comes from:

- Ty = 0.5 s, Tu = 0.25 s, 0.1 <= tau_r <= 1.4, 1.5 <= tau_d <= 6, the 0.01 minimum impulse
  amplitude, FOCUSS+ to initialise u and GCV-FOCUSS+ to finish it, the interior point method
  for tau, random tau initialisations with the smallest squared error kept: paper, Methods
  1.2.2 and Discussion 3.1 (as summarised in the claims file header).
- cvxEDA with the tonic smoothness weight gamma = 0.001 in place of the 0.01 default, other
  settings at their defaults (10 s knots): Discussion 3.1. The cvxEDA code is a transcription of
  Greco et al. (2016)'s published Python function (the QP form).
- x1(0) = 0 and an estimated initial phasic level y0: Methods 1.2.1. y0 is profiled out by
  least squares at every step (an implementation choice that gives the least-squares y0).
- The lp penalty. The paper gives no value of p ("We consider lp-norm penalization in this
  particular formulation", Methods 1.2.2). Assumed: p = 0.5. Basis: the paper's own validation
[... 521 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json
nb=json.load(open('entries/wickramasuriya-2019/reproduce_wickramasuriya_2019.ipynb'))
for i,c in enumerate(nb['cells']):
    if c['cell_type']=='markdown': print(f'\n##### {i}\n'+''.join(c['source']))
E
```

```
<persisted-output>
Output too large (30.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/8c7446a0-7e5e-4d4a-9922-ea1406ed450c/tool-results/bvzbnpjez.txt

Preview (first 2KB):
##### 0
# Reproducing Wickramasuriya, Amin and Faghih (2019) on PhysioNet noneeg 1.0.0

Paper: D. S. Wickramasuriya, M. R. Amin and R. T. Faghih, "Skin Conductance as a Viable
Alternative for Closing the Deep Brain Stimulation Loop in Neuropsychiatric Disorders",
Frontiers in Neuroscience 13:780 (2019), doi:10.3389/fnins.2019.00780.

Dataset: Non-EEG Dataset for Assessment of Neurological Status, PhysioNet `noneeg`, version
1.0.0, doi:10.13026/c26q2z. This is the only published version; the paper cites the project
without a version (physionet.org/physiobank/database/noneeg/), so 1.0.0 is pinned. The files are
read anonymously from `https://physionet.org/files/noneeg/1.0.0/`, WFDB records with
`wfdb` and `pn_dir="noneeg/1.0.0"`, and every file read is also read whole and checked against
the version's `SHA256SUMS.txt` (the SHA-256 of each file is printed in the data check).

Claims: `claims/wickramasuriya-2019.yaml`, written from the version of record (Europe PMC,
PMC6692489, flattened JATS; no supplement; equations missing from the text). The paper links no
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/wickramasuriya-2019.yaml | head -330; ls schemas tools; cat questions/*wick* summaries/*wick* 2>/dev/null
```

```
Exit code 1
# Claims for Wickramasuriya, Amin and Faghih (2019), Frontiers in Neuroscience,
# doi:10.3389/fnins.2019.00780, on PhysioNet noneeg.
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"),
# 2026-12-08, protocol pilot-20 as stated in docs/protocol.md.
#
# Text read: the version of record, open access, as served by Europe PMC (PMC6692489, JATS
# flattened to paper/10.3389-fnins.2019.00780.txt). Introduction, Materials and Methods,
# Results, Discussion, Tables 1 to 3 and the figure legends. The paper has no supplement. No
# PDF was supplied, so Figures 2 to 4 were not seen, only their legends and the sentences
# that cite them. The equations (1) to (20) and the HAI definition are missing from the
# flattened text; the prose around them names the model (two first-order ODEs driven by a
# sparse impulse train; a random-walk state with a sigmoid Bernoulli observation, after Smith
# et al. 2004) and the steps, and that prose is what the criteria use.
#
# Code read: the paper links no code. The FOCUSS+ and GCV-FOCUSS+ settings, the p of the
# lp-norm, the number of random initializations of tau and the stopping rule of the
# coordinate descent are not given.
#
# Data the paper used: the Non-EEG Dataset for Assessment of Neurological Status (Birjandtalab
[... 149 more lines not kept]
```

**Agent calls Bash**

```bash
F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/8c7446a0-7e5e-4d4a-9922-ea1406ed450c/tool-results/bvzbnpjez.txt; tail -c +1500 $F | head -c 17000
```

```
|

The paper leaves several settings of its sparse recovery open: p of the lp penalty, FOCUSS+'s
lambda_max, the number of starts, the stopping rules and the scale of the input to cvxEDA. They change the number
of impulses several-fold. It does give the order of the steps (Methods 1.2.2): "randomly initializing tau and
performing the initialization step for u using FOCUSS+. Thereafter, we proceed with coordinate descent using
GCV-FOCUSS+ and the interior point method", so FOCUSS+ is used once per start.

**This notebook departs from that order.** It uses p = 0.5, FOCUSS+ again in every round, and lambda_max =
0.03 rms(y)^1.5, chosen on simulated data alone (section "Choosing the settings of the sparse recovery") by the check
the paper reports in Table 3. With one FOCUSS+ initialisation this implementation does not pass that check at any setting
tried. An earlier version of this notebook said that the paper leaves the order open; that was wrong. The outcomes below are
the ones the second verification round reviewed, and they rest on the departure and on the assumed p and lambda_max. The
second notebook, `paper_order.ipynb`, runs Tables 2 and 3 and Figure 4 in the paper's order. There, three outcomes differ,
and the record proposes them for a third round: table2-time-constants and table3-simulated-recovery not reproduced, and
table2-impulse-counts partially reproduced.

On p, Methods 1.2.2 calls the u step "a sparse recovery problem with a constrained convex optimization formulation", and
an lp penalty is convex only for p of 1 or more, which speaks against p = 0.5; the claims header names p = 1 as a standard
choice. A reader's answer to this attempt's question (`questions/wickramasuriya-2019.yaml`) notes the same and leaves p to
[... 217 more lines not kept]
```

**Agent calls Bash**

```bash
F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/8c7446a0-7e5e-4d4a-9922-ea1406ed450c/tool-results/bvzbnpjez.txt; tail -c +18500 $F
```

```
ding; cognitive tasks (a)
counting and Stroop, (b) with the instruction period; "remains above 90%" as all bins or more than
half; the start of emotional stress as 60 or 150 s: 32 readings, each run under both resampling
readings of the adopted setting. A claim is met when it holds under any one of these readings.
Relaxation is the period between the cognitive tasks and emotional stress.

Variants, which do not decide an outcome: the z-scored input, p = 0.2, a fixed lambda_max of 1e-3,
the late segment for tau, and the recovery run only from the second relaxation on ("We excluded data from this portion
of the experiment", Methods 1.1, on the physical stress). The rejected p = 1 is not run over the
whole recordings: it finds too many impulses on simulated data and is slow there.

The order of the steps reaches these claims only through tau, since the recovery over a recording is a single FOCUSS+ and
GCV-FOCUSS+ run. `paper_order.ipynb` repeats them with tau fitted in the paper's order. At p = 0.5 and the claim's seed every
outcome below is the same, participant 5's only under resampling (b) and participant 3's only under (a). At p = 1 those of
participants 5 and 6 are partially reproduced.

##### 43
## fig4-participant1

> For participant 1, HAI stays above 90% during the cognitive tasks, drops during relaxation, and
[... 177 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -A75 'id: table2-time' claims/wickramasuriya-2019.yaml; sed -n 1,400p schemas/attempt.schema.json | grep -n -A25 'seed_sensitive\|"measured"\|"proposed"'; grep -n 'proposed\|verif\|measured' tools/entry.py | head -60
```

```
99:- id: table2-time-constants
100-  statement: The SCR rise and decay times estimated for participants 1 to 6 are tau_r 0.681,
101-    1.398, 1.159, 0.965, 0.604, 0.663 s and tau_d 2.591, 1.568, 1.505, 1.880, 3.018, 2.617 s,
102-    varying between subjects.
103-  source: Results, 2.1 Skin Conductance Deconvolution, paragraph 1; Table 2
104-  quote: The number of detected impulses and the estimated SCR rise and decay times τ r and τ d
105-    are given in Table 2 .
106-  depends_on:
107-  - table1-participants
108-  expected:
109-  - {quantity: tau_r participant 1, value: 0.681, tolerance: 0.0681, unit: s}
110-  - {quantity: tau_r participant 2, value: 1.398, tolerance: 0.1398, unit: s}
111-  - {quantity: tau_r participant 3, value: 1.159, tolerance: 0.1159, unit: s}
112-  - {quantity: tau_r participant 4, value: 0.965, tolerance: 0.0965, unit: s}
113-  - {quantity: tau_r participant 5, value: 0.604, tolerance: 0.0604, unit: s}
114-  - {quantity: tau_r participant 6, value: 0.663, tolerance: 0.0663, unit: s}
115-  - {quantity: tau_d participant 1, value: 2.591, tolerance: 0.2591, unit: s}
116-  - {quantity: tau_d participant 2, value: 1.568, tolerance: 0.1568, unit: s}
117-  - {quantity: tau_d participant 3, value: 1.505, tolerance: 0.1505, unit: s}
118-  - {quantity: tau_d participant 4, value: 1.88, tolerance: 0.188, unit: s}
[... 124 more lines not kept]
```

**Agent calls Bash**

```bash
python -I $TMPDIR/show.py executed/wickramasuriya-2019/reproduce_wickramasuriya_2019.ipynb > $TMPDIR/main.txt; grep -n '^#####' $TMPDIR/main.txt; awk '/^##### 25 /,/^##### 38 /' $TMPDIR/main.txt | head -c 28000
```

```
<persisted-output>
Output too large (30.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/8c7446a0-7e5e-4d4a-9922-ea1406ed450c/tool-results/bm9e630s8.txt

Preview (first 2KB):
2:##### 0 markdown id=d48b16eb tags=None
55:##### 1 code id=d785be75 tags=None
82:##### 2 markdown id=5d2b5ab7 tags=None
88:##### 3 code id=0c2f4394 tags=['sanity']
226:##### 4 markdown id=e85bb6cf tags=None
245:##### 5 code id=c579103a tags=['sanity']
267:##### 6 markdown id=86706c6c tags=None
279:##### 7 code id=1fc6ecc3 tags=['sanity']
366:##### 8 markdown id=f2311b09 tags=None
369:##### 9 code id=dc9c4d9d tags=['finding-eda-unit']
379:##### 10 code id=6e9e9c7c tags=['finding-period-labels']
398:##### 11 markdown id=5700a8a1 tags=None
403:##### 12 code id=174255ad tags=None
440:##### 13 code id=e130c86c tags=['finding-emotional-duration']
468:##### 14 markdown id=8cfd5890 tags=None
479:##### 15 code id=76445090 tags=['claim:table1-participants']
[... 26 more lines not kept]
```

**Agent**

The verifier agreed with all three changes. Next I'm checking the points it raised against the paper and the printed outputs, then I'll edit.

**Agent calls Bash**

```bash
grep -n -o -i '.\{500\}run the IRLS until.\{300\}' paper/*.txt; echo ----; grep -n -o '.\{200\}randomly initializing.\{700\}' paper/*.txt; echo; grep -n -o '.\{200\}0\.01.\{200\}' paper/*.txt; sed -n 782,1031p $TMPDIR/main.txt | cut -c1-230
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
date -u; python tools/entry.py --help | head -40; sed -n 395,460p tools/entry.py; ls executed/wickramasuriya-2019 -la; git check-ignore executed; grep -rn "wickramasuriya" --include=*.yaml --include=*.md --include=*.json -l . 2>/dev/null | grep -v node_modules | head -20
```

```
Tue Dec 29 08:25:44 UTC 2026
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
[... 116 more lines not kept]
```

**Agent**

The record's points check out, so I'm applying the changes. The `claim:` tags the verifier couldn't find do exist in `paper_order.ipynb`, as cell metadata, so the record can point there.

**Agent calls Bash**

```bash
cat > $TMPDIR/rec.py <<'E'
import yaml,sys
P='attempts/wickramasuriya-2019-01.yaml'
raw=open(P).read(); d=yaml.safe_load(raw)
dump=lambda d: yaml.safe_dump(d,sort_keys=False,allow_unicode=True,width=100)
print('roundtrip identical:',dump(d)==raw)
O={o['claim']:o for o in d['outcomes']}
PO='paper_order.ipynb'
def setnew(claim,outcome,seed,measured,notes,devs):
    o=O[claim]; assert o['proposed']['outcome']==outcome
    n=dict(claim=claim,outcome=outcome,assumed=True)
    if seed: n['seed_sensitive']=True
    n.update(notebook=PO,output='claim:'+claim)
    if measured: n['measured']=measured
    n.update(notes=notes,deviations=devs)
    d['outcomes'][d['outcomes'].index(o)]=n
setnew('table2-time-constants','not_reproduced',False,
 [0.4587,0.4021,0.5260,0.8733,0.4738,0.4679,2.3808,2.5474,2.3222,2.1517,2.8374,2.8998],
 "Measured values are in the paper's order of steps (FOCUSS+ once per start) with p = 0.5, resampling (a), the claim's own seed "
 "and 30 rounds. Of the 12 times 3 are within 10% of Table 2 (tau_d of participants 1 and 5, tau_r of participant 4), and at p = 1 "
 "2 are; the criterion asks for 6 for a partial outcome. In all 16 runs (p = 0.5 and 1, both resamplings, five seeds, 30 or 120 "
 "rounds) 0 to 5 are within. Under the five seeds with resampling (a) the numbers are 3, 2, 3, 2 and 5 at p = 0.5 and 2, 1, 2, 0 "
 "and 1 at p = 1, so the outcome is the same under every seed. The smallest squared error over the 50 starts of the five seeds "
 "gives 3 and 1. After 30 rounds at most 2 of the 6 kept starts have converged, after 120 rounds 4 to 6 have, and the number within "
 "10% stays the same. The failure may belong to this implementation and not to the paper, since in this order it passes at most 4 of "
 "12 cases of the simulated-data check at any setting tried. With FOCUSS+ in every round (reproduce_wickramasuriya_2019.ipynb, a "
 "departure from the paper) 6 are within under the claim's seed with resampling (a), 5 with (b) and 4 under each other seed, and "
 "the smallest squared error over 50 starts gives 4. The outcome recorded before the third verification round, partially "
 "reproduced, came from that run. The z-scored cvxEDA input gave 7 and 6 there and the later counting segment 6; neither was "
 "run in the paper's order, which is a gap. The question on the settings is for the paper's authors (finding 4).",
 ["FOCUSS+ initialises u once per start, then GCV-FOCUSS+ and the interior point step alternate, as Methods 1.2.2, last paragraph, "
  "gives it (\"randomly initializing τ and performing the initialization step for u using FOCUSS+. Thereafter, we proceed with "
  "coordinate descent using GCV-FOCUSS+ and the interior point method\") and as the claims header reads it. An earlier paragraph of "
  "the same section, on the u step (\"We initialize GCV-FOCUSS+ with the result from FOCUSS+ and then run the IRLS until "
  "convergence\"), could, read alone, allow FOCUSS+ in every round. The main notebook does that, because in the paper's order this "
  "implementation passes at most 4 of 12 cases of the simulated-data check (p = 0.5 and 1, four values of lambda_max, 3 or 10 "
  "starts), against 12 of 12 with FOCUSS+ in every round.",
  "Assumed p = 0.5 and FOCUSS+ lambda_max = 0.03 rms(y)^1.5. The paper gives neither (Methods 1.2.2, \"We consider lp-norm "
  "penalization in this particular formulation\"). They were chosen on simulated data only, by the check the paper reports in Table 3 "
  "(tau within 10%, counts within 3, R2 above 0.98 at 25 dB), on random impulse trains with Table 2's tau and counts, with FOCUSS+ "
  "in every round, where p = 0.5 passes 12 of 12 and p = 1 none. In the paper's order p = 0.5 passes 4 of 12 with 10 starts and p = 1 "
  "passes 1. Against the choice, Methods 1.2.2 calls the u step \"a sparse recovery problem with a constrained convex optimization "
  "formulation\", which holds for p of 1 or more, and the claims header names p = 1 as a standard choice. p = 1 is therefore run too, "
  "with the same outcome.",
  "Assumed that the EDA enters cvxEDA in microsiemens as recorded. The paper does not say how the input was scaled (Discussion 3.1, "
  "the parameter \"depends on how the data is scaled in reality\"); the introduction gives SCR thresholds of 0.01 to 0.05 uS and "
  "Methods 1.2.2 a minimum impulse amplitude of 0.01. The z-scored input that Greco et al. (2016) recommend was run only with "
  "FOCUSS+ in every round, not in the paper's order.",
  "The backward counting task is taken as the first 180 s of the CognitiveStress annotation, which covers counting and Stroop "
  "together (346 to 364 s). Methods 1.1 says subjects \"had to count backwards in 7's beginning at 2,485 for 3 min and then perform "
  "the Stroop test\". The wrist movement rises at 180 to 210 s in all six recordings, which is consistent with this. A segment that "
  "starts 300 s before the end of the period was run only with FOCUSS+ in every round.",
  O['table2-time-constants']['deviations'][4],
  "The IRLS stopping rule is a choice. FOCUSS+ runs at most 60 steps and GCV-FOCUSS+ at most 100 in the first u step of a start and "
  "at most 30 in each later round, each stopping when the relative change is below 1e-6, where the paper says \"until convergence\" "
  "(Methods 1.2.2). No output shows the effect of the limits.",
  "Impulses below the 0.01 minimum amplitude are removed after every u step, where the paper says \"We finally constrain the minimum "
  "amplitude\" (Methods 1.2.2), which can mean once at the end. In the paper's order an impulse once removed cannot return. No "
  "output shows the effect of this choice.",
  "The pruning of IRLS entries below 1e-6, 10 random starts uniform in the box and a coordinate-descent stop when tau changes by less "
  "than 1e-4 s (at most 30 rounds, 120 in a check) are choices; the paper gives none of them.",
  O['table2-time-constants']['deviations'][6]])
same=("Same deconvolution, segment and assumed settings as table2-time-constants, in the paper's order of steps, with the same "
      "choices for the IRLS limits and the 0.01 minimum amplitude.")
setnew('table2-impulse-counts','partially_reproduced',True,[68,59,46,41,79,58],
 "The outcome shows agreement on which participants have the fewest and the most impulses, not on the counts, and it is weak "
 "evidence. In the paper's order of steps, under the claim's seed with resampling (a), the counts are 68, 59, 46, 41, 79 and 58 at p = "
 "0.5 (the measured values) and 120, 113, 73, 64, 325 and 167 at p = 1, 2.1 to 9.3 times the paper's 20, 17, 14, 8, 35 and 28. Over "
 "all 16 runs the ratio is 1.6 to 10.1, and no count is within 10% in any of them. Participant 4 is lowest and participant 5 highest "
 "under the claim's seed at both p, under both resamplings and with 30 or 120 rounds, which the criterion calls partially "
 "reproduced. The ranking depends on the seed. At p = 0.5 it holds under 1 of 5 seeds; the others give 39, 49, 49, 59, 87, 60; 33, "
 "54, 43, 57, 85, 97; 32, 47, 46, 50, 84, 88; and 55, 65, 44, 45, 97, 72. At p = 1 it holds under 3 of 5; the others give 99, 99, 75, "
 "69, 330, 191 (holds); 61, 97, 70, 73, 327, 270 (fails); 75, 94, 71, 72, 323, 255 (fails); and 132, 117, 73, 66, 352, 250 (holds). "
 "In the smallest-error solutions over 50 starts it fails at p = 0.5 (participant 3 is lowest) and holds at p = 1 by one impulse (72 "
 "against 73). The main notebook's own run of this order at p = 0.5, with 5 starts and other random starts, also fails it (93, 55, "
 "33, 35, 82, 63). With FOCUSS+ in every round, the main notebook's departure from the paper, the counts are 38, 40, 43, 44, 54 and "
 "49 and participant 1 is lowest, which was recorded as not reproduced before the third verification round. The z-scored input was not "
 "run in the paper's order. GCV fits these signals more closely than the paper did; in the main notebook's fits, raising lambda until "
 "R2 is about the paper's brings the counts to 18, 27, 26, 22, 44 and 32, still 2 to 3 times the paper's for participants 3 and 4.",
 [same])
setnew('table3-simulated-recovery','not_reproduced',False,None,
 "In the paper's order of steps, used for the fit that gives the truth and for the fit of the simulated signal, only one of the three "
 "parts (R2 above 0.98) holds, in all five noise draws at both p = 0.5 and p = 1, and a partial outcome needs two. In the first draw "
 "(the claim's seed), which decides, both tau errors are below 10% for 3 of 6 participants at p = 0.5 and 1 of 6 at p = 1, where 5 are "
 "needed, and the counts are off by up to 29 and 159, where 3 is allowed. The other draws give 1, 1, 2 and 2 participants at p = 0.5 "
 "and 0, 0, 0 and 1 at p = 1, and every draw has a count off by more than 3. The lowest R2 is 0.9838. The truth is this attempt's own "
 "fit, as the criterion requires; only 1 of the 6 kept fits had converged after 30 rounds at each p, and the trains hold 41 to 79 "
 "impulses at p = 0.5 and 64 to 325 at p = 1, against the paper's 8 to 35. The five draws vary the noise and the starts, not the "
 "truth, and the test was run only with resampling (a) and truth fits of 30 rounds. The failure may belong to this implementation "
 "and not to the paper, since in this order it passes at most 4 of 12 simulated cases with Table 2's tau and counts at any setting "
 "tried. With FOCUSS+ in every round (reproduce_wickramasuriya_2019.ipynb, a departure from the paper) two parts hold in the first "
 "draw and in three of the four others, which was recorded as partially reproduced before the third verification round.",
 [same, O['table3-simulated-recovery']['deviations'][1]])
g=O['table2-goodness-of-fit']
g['deviations'][0]=("Same segment and assumed settings as table2-time-constants, but the values are from the main notebook, which departs from "
 "the paper's order of steps (FOCUSS+ in every round, where the paper uses it once per start) because this implementation then passes "
 "the simulated-data check.")
R=lambda c,o,r,s: dict(claim=c,agrees=True,outcome=o,reason=r,response=s)
d['verifications'].append(dict(date='2026-12-29',kind='agent',by=d['verifications'][1]['by'],
 reviewed="Round 3. The three proposed changes of outcome and the analysis behind them in paper_order.ipynb, with the helper module, the "
 "claims file, the attempt record and the paper's full text. The verifier did not re-run anything; it read the code and recomputed the "
 "tallies from the printed values. It agrees with all three, weakly for table2-impulse-counts. It found that the paper's order was not "
 "selected for agreement with the paper, and no misreading of the paper in the claims file that affects these claims. It asked that two "
 "implementation choices be listed (the limit of 30 GCV-FOCUSS+ steps after the first round and the 0.01 cut in every round), which the "
 "deviations, the notebook and the helper now do. It qualified its round-2 wording on the order of steps, since an earlier paragraph "
 "of Methods 1.2.2 read alone could allow FOCUSS+ in every round; the record now quotes it. Its report is "
 "transcripts/wickramasuriya-2019/verifier-3-report.md.",
 results=[
 R('table2-time-constants','not_reproduced',"Between 0 and 5 of the 12 values are within 10% in all 16 runs (cell 8), and partial needs 6. Under "
   "the claim's seed with resampling (a), 3 are within at p = 0.5 and 2 at p = 1. The smallest squared error over 50 starts gives 3 and 1. "
   "The z-scored cvxEDA input was not run in the paper's order. The header does not list it as a reading, so this does not block the "
   "change, but the record should state the gap.",
   "Outcome changed to not_reproduced. The measured values, notebook and output now come from paper_order.ipynb, whose cells carry the "
   "claim tags. The notes and deviations state that the z-scored input and the later counting segment were not run in the paper's order. "
   "The seed_sensitive flag is removed, as the outcome is the same under all five seeds."),
 R('table2-impulse-counts','partially_reproduced',"Yes, weakly. No count is within 10% in any run. Participant 4 is lowest and participant 5 "
   "highest under the claim's seed, at both p values and both resamplings (cell 10). The criterion calls that partial. It must be marked "
   "seed-sensitive. This outcome shows agreement on which participants are lowest and highest, not on the counts. The outcome note should "
   "say so.",
   "Outcome changed to partially_reproduced and marked seed_sensitive. The notes open with what the outcome does and does not show, and "
   "now give the counts under every seed, the ratio over all 16 runs (1.6 to 10.1) and the main notebook's run of this order with 5 "
   "starts, which fails the ranking."),
 R('table3-simulated-recovery','not_reproduced',"Only the R2 part holds, in all five draws at both p values (cell 14), and partial needs two "
   "parts. In the deciding first draw, both tau errors are below 10% for 3 of 6 participants (p = 0.5) and 1 of 6 (p = 1). Counts are off "
   "by up to 29 and 159. The five draws vary the noise and the starts, not the truth. The test was run only with resampling (a) and "
   "30-round truth fits.",
   "Outcome changed to not_reproduced, from paper_order.ipynb. The notes state the limits the verifier names (own fits as the truth, 1 "
   "of 6 converged, one resampling, draws that do not vary the truth). The seed_sensitive flag is removed, as every draw gives the same "
   "outcome.")]))
# tidy the counts note: seeds in order
n=next(o for o in d['outcomes'] if o['claim']=='table2-impulse-counts')
a,b=n['notes'].index('At p = 0.5 it holds under 1'),n['notes'].index('In the smallest-error')
n['notes']=n['notes'][:a]+("At p = 0.5 it holds under the claim's seed only; the seeds plus 1000, 2000, 3000 and 4000 give (39, 49, 49, 59, "
 "87, 60), (33, 54, 43, 57, 85, 97), (32, 47, 46, 50, 84, 88) and (55, 65, 44, 45, 97, 72). At p = 1 it holds under 3 of 5 seeds; the "
 "four others give (99, 99, 75, 69, 330, 191), which holds, (61, 97, 70, 73, 327, 270) and (75, 94, 71, 72, 323, 255), which fail, and "
 "(132, 117, 73, 66, 352, 250), which holds. ")+n['notes'][b:]
open(P,'w').write(dump(d))
E
python $TMPDIR/rec.py; git diff --stat; git diff attempts | grep '^[-+]' | cut -c1-60 | head -30; head -c 300 entries/wickramasuriya-2019/paper_order.ipynb; grep -n '"id"' entries/wickramasuriya-2019/reproduce_wickramasuriya_2019.ipynb | tail -2; sed -n 60,75p entries/wickramasuriya-2019/scr.py; grep -n "propos\|third round\|IRLS stopping" entries/wickramasuriya-2019/*.{py,ipynb,md} | cut -c1-220
```

```
roundtrip identical: True
 attempts/wickramasuriya-2019-01.yaml | 279 ++++++------
 tools/api_schemas/common.schema.json |  10 +-
 tools/backfill_summaries.py          |   2 +-
 tools/build_site.py                  | 821 ++++++++++++++++++++++++-----------
 tools/runner/chain.sh                |  10 +-
 tools/site_assets/app.css            |  47 +-
 tools/site_assets/list.js            |  31 +-
 7 files changed, 779 insertions(+), 421 deletions(-)
--- a/attempts/wickramasuriya-2019-01.yaml
+++ b/attempts/wickramasuriya-2019-01.yaml
-  outcome: partially_reproduced
+  outcome: not_reproduced
-  seed_sensitive: true
-  notebook: reproduce_wickramasuriya_2019.ipynb
+  notebook: paper_order.ipynb
-  - 0.797
-  - 0.655
-  - 0.975
-  - 0.95
[... 58 more lines not kept]
```

**Agent**

Record done. Now the notebooks, helper docstring and README.

**Agent calls Bash**

```bash
cat > $TMPDIR/nb.py <<'E'
import json
E='entries/wickramasuriya-2019/'
def load(f):
    raw=open(E+f).read(); nb=json.loads(raw)
    d=json.dumps(nb,indent=1,ensure_ascii=False)+('\n' if raw.endswith('\n') else '')
    assert d==raw,f
    return nb,raw.endswith('\n')
def save(f,nb,nl): open(E+f,'w').write(json.dumps(nb,indent=1,ensure_ascii=False)+('\n' if nl else ''))
def edit(nb,i,pairs):
    c=nb['cells'][i]; s=''.join(c['source'])
    for a,b in pairs:
        assert s.count(a)==1,(i,a[:60],s.count(a)); s=s.replace(a,b)
    c['source']=s.splitlines(keepends=True)
def cut(nb,i,start,end,new):
    s=''.join(nb['cells'][i]['source']); a=s.index(start); b=s.index(end,a) if end else len(s)
    edit(nb,i,[(s[a:b],new)])

nb,nl=load('paper_order.ipynb')
cut(nb,0,'Second notebook of the entry',None,"""Second notebook of the entry, on the same data (PhysioNet `noneeg` 1.0.0, doi:10.13026/c26q2z), the same claims file
(`claims/wickramasuriya-2019.yaml`) and the same helper (`scr.py`). It was added after the second verification round. After the third
round it decides three claims: table2-time-constants, table2-impulse-counts and table3-simulated-recovery.

The paper gives the order of its deconvolution (doi:10.3389/fnins.2019.00780, Methods 1.2.2, last paragraph): "randomly initializing
tau and performing the initialization step for u using FOCUSS+. Thereafter, we proceed with coordinate descent using
GCV-FOCUSS+ and the interior point method." The claims header reads it the same way. An earlier paragraph of the same section, on the
u step, says "We initialize GCV-FOCUSS+ with the result from FOCUSS+ and then run the IRLS until convergence", which, read alone, could
allow FOCUSS+ in every round. The last paragraph is the more explicit and is followed here. The main notebook,
`reproduce_wickramasuriya_2019.ipynb`, uses FOCUSS+ again in every round, which departs from it. Here Tables 2 and 3 and
Figure 4 are run in the paper's order, FOCUSS+ once per start (`restart=False`), at the two values of p the attempt considers, 0.5
and 1. The paper does not give p. Everything else (cvxEDA, segments, seeds, 10 starts, readings, criteria) is as in the main notebook.

Two choices of the helper bear on this order, and no output here shows the effect of either. After the first round GCV-FOCUSS+ runs at
most 30 steps (100 in the first round), where the paper says "until convergence". Impulses below 0.01 are removed in every round, where
the paper says "finally"; an impulse once removed cannot return.

| claim | main notebook (FOCUSS+ in every round) | paper's order | outcome in the record |
|---|---|---|---|
| table2-time-constants | partially reproduced under the claim's seed | not reproduced in every run | not reproduced |
| table2-impulse-counts | not reproduced | partially reproduced under the claim's seed, sensitive to the seed | partially reproduced |
| table2-goodness-of-fit | reproduced | reproduced | reproduced |
| table3-simulated-recovery | partially reproduced | not reproduced in every draw | not reproduced |
| fig4-participant1, 3, 4, fig4-cognitive-above-emotional, fig4-state-follows-hai | reproduced | the same at p = 0.5 and p = 1 | reproduced |
| fig4-participant2 | partially reproduced | the same at p = 0.5 and p = 1 | partially reproduced |
| fig4-participant5, fig4-participant6 | reproduced | the same at p = 0.5, partially reproduced at p = 1 | reproduced |

table1-participants does not use the deconvolution. The outcomes of table2-goodness-of-fit and of Figure 4 are those of the main notebook.""")
edit(nb,6,[("## Table 2 in the paper's order\n","""## Table 2 in the paper's order: table2-time-constants, table2-impulse-counts, table2-goodness-of-fit

> table2-time-constants: The SCR rise and decay times estimated for participants 1 to 6 are tau_r 0.681, 1.398, 1.159, 0.965, 0.604,
> 0.663 s and tau_d 2.591, 1.568, 1.505, 1.880, 3.018, 2.617 s, varying between subjects.

Criterion: at least 10 of the 12 values within 10% under one resampling reading, partial for 6 to 9.

> table2-impulse-counts: The number of neural impulses detected in the backward counting task differs considerably between
> participants (20, 17, 14, 8, 35 and 28 for participants 1 to 6).

Criterion: at least five of six counts within 10%, with participant 4 lowest and participant 5 highest, under one resampling reading;
partial when the ranking holds and fewer counts are within.
""")])
edit(nb,9,[("**Result in the paper's order: not reproduced.**","**Result: not reproduced.**"),
 ("The outcome does not depend on p, which stays an\nassumption.","""The outcome does not depend on p, which stays an
assumption, or on the seed. The z-scored input to cvxEDA and the later counting segment, which the main notebook runs with FOCUSS+ in
every round (7 and 6 of 12, and 6), were not run in this order. The failure may belong to this implementation, which passes at most 4 of
12 simulated cases in this order.""")])
edit(nb,11,[("**Result in the paper's order: partially reproduced, for the ranking alone, and sensitive to the seed.**","**Result: partially reproduced, for the ranking alone, and sensitive to the seed.**"),
 ("by one impulse (72 against 73). This is weak\nevidence for the paper's finding: the counts are 2.1 to 9.3 times the paper's under the claim's seed and resampling (a).",
"""by one impulse (72 against 73). The main notebook's
run of this order at p = 0.5, with 5 starts and other random starts, fails it too (93, 55, 33, 35, 82, 63).

The result shows agreement on which participants have the fewest and the most impulses, not on the counts, and is weak evidence for the
paper's finding: the counts are 2.1 to 9.3 times the paper's under the claim's seed and resampling (a), and 1.6 to 10.1 times over all 16 runs.""")])
edit(nb,13,[("## Table 3 in the paper's order\n","""## Table 3 in the paper's order: table3-simulated-recovery

> On phasic signals simulated from each participant's estimated tau and u with 25 dB SNR Gaussian noise, deconvolution fits with R2
> above 0.98, recovers tau_r and tau_d with errors below 10% for five participants (participant 4 has about 18% and 20%) and
> recovers nearly all impulses (count differences of 1 to 3).

Criterion: R2 above 0.98 for all six, both tau errors below 10% for at least five, every count within 3; partial when two of the three
hold. The first draw decides.
""")])
edit(nb,15,[("**Result in the paper's order: not reproduced.**","**Result: not reproduced.**"),
 ("The criterion's partial outcome needs two of the three parts.","""The criterion's partial outcome needs two of the three parts.

The truth is this attempt's own fit, as the criterion requires. Only 1 of the 6 kept fits had converged at each p, and the trains hold 41 to 79
impulses at p = 0.5 and 64 to 325 at p = 1, against the paper's 8 to 35. The five draws vary the noise and the starts, not the truth, and
only resampling (a) and truth fits of 30 rounds were used. The failure may belong to this implementation, which passes at most 4 of 12
simulated cases with Table 2's own tau and counts in this order.""")])
edit(nb,23,[("The record proposes the three changes\nof the table at the top for a third verification round.","""The third verification
round agreed with the three outcomes that differ from the main notebook's, and the record now has them (table at the top).""")])
save('paper_order.ipynb',nb,nl)

nb,nl=load('reproduce_wickramasuriya_2019.ipynb')
s=''.join(nb['cells'][0]['source'])
edit(nb,0,[("GCV-FOCUSS+ and the interior point method\", so FOCUSS+ is used once per start.","""GCV-FOCUSS+ and the interior point method", so FOCUSS+ is used once per start. (An earlier paragraph of the section, "We initialize
GCV-FOCUSS+ with the result from FOCUSS+ and then run the IRLS until convergence", read alone, could allow it in every round.)""")])
cut(nb,0,"An earlier version of this notebook said","On p, Methods 1.2.2","""The second notebook, `paper_order.ipynb`,
runs Tables 2 and 3 and Figure 4 in the paper's order. There, three outcomes differ, and after the third verification round the
record takes those three from it: table2-time-constants and table3-simulated-recovery not reproduced, and table2-impulse-counts
partially reproduced. The results for these three claims below are kept as the variant with FOCUSS+ in every round and do not decide
their outcomes. The other outcomes are this notebook's, and all but table1-participants rest on the departure and on the assumed p and
lambda_max.

""")
edit(nb,29,[("**Result: partially reproduced under the claim's own seed only; a change to not reproduced is proposed.** Under the claim's own seed, 6 of the 12\ntimes",
"**Result: not reproduced, as decided in the paper's order of steps (`paper_order.ipynb`, 0 to 5 of 12 in every run).** The results here, with\nFOCUSS+ in every round, are a variant. Under the claim's own seed, 6 of the 12 times")])
cut(nb,29,"The verifier disagrees",None,"""The variant would be partially reproduced under the claim's seed, and that was the recorded outcome until the third verification round.
The paper keeps the solution with the smallest squared error, which over all 50 starts gives 4 of 12 even here. The z-scored input and the later
counting segment were not run in the paper's order.""")
edit(nb,32,[("**Result: not reproduced with FOCUSS+ in every round; a change to partially reproduced is proposed.** The counts are",
"**Result: partially reproduced, for the ranking alone, as decided in the paper's order of steps (`paper_order.ipynb`).** The results here,\nwith FOCUSS+ in every round, are a variant and would be not reproduced. The counts are"),
 ("The outcome rests on the assumed settings and on FOCUSS+ in every round. In the paper's","In the paper's"),
 ("though not under every\nseed, and that meets the criterion's partial outcome.","though not under every\nseed, and that meets the criterion's partial outcome. It shows agreement on which participants are lowest and highest, not on the\ncounts. The run of that order here, with 5 starts (p = 0.5, one initialisation: 93, 55, 33, 35, 82, 63), fails the ranking.")])
edit(nb,38,[("**Result: partially reproduced with FOCUSS+ in every round; a change to not reproduced is proposed.** In the first draw",
"**Result: not reproduced, as decided in the paper's order of steps (`paper_order.ipynb`).** The results here, with FOCUSS+ in every round, are a\nvariant and would be partially reproduced. In the first draw"),
 ("The outcome rests on the assumed settings and on FOCUSS+ in every round. In the paper's order","In the paper's order")])
edit(nb,67,[("| claim | outcome | proposed for round 3 |","| claim | outcome | decided in |")])
s=''.join(nb['cells'][67]['source']); out=[]
new={"table2-time-constants":"not reproduced (rests on assumptions)","table2-impulse-counts":"partially reproduced (ranking alone; rests on assumptions, sensitive to the seed)","table3-simulated-recovery":"not reproduced (rests on assumptions)"}
for l in s.split('\n'):
    if l.startswith('| ') and not l.startswith('| claim'):
        c=[x.strip() for x in l.strip('|').split('|')]
        l=f"| {c[0]} | {new.get(c[0],c[1])} | {'`paper_order.ipynb`' if c[0] in new else 'this notebook'} |"
    out.append(l)
nb['cells'][67]['source']='\n'.join(out).splitlines(keepends=True)
edit(nb,67,[("A failure to reproduce here may be","""Of the 13 claims, 9 are reproduced, 2 partially reproduced and 2 not reproduced. With FOCUSS+ in every round, as in this notebook, the three
claims decided in `paper_order.ipynb` would be partially reproduced (table2-time-constants, table3-simulated-recovery) and not reproduced
(table2-impulse-counts).

A failure to reproduce here may be"""),
 ("reasoning and the differences from the paper's method.\n","reasoning and the differences from the paper's method. In the paper's order of steps this implementation passes at most 4 of 12 cases of\nthe simulated-data check at any setting tried, so both outcomes of not reproduced may belong to it.\n"),
 ("That is a departure, and the proposed outcomes above are those of the paper's order (`paper_order.ipynb`).",
  "That is a departure, and the three outcomes above that depend on it are taken from the paper's order (`paper_order.ipynb`).\nGCV-FOCUSS+ runs at most 100 steps in the first u step of a start and, in the paper's order, 30 in later rounds, where the paper says \"until convergence\", and\nimpulses below 0.01 are removed in every round, where the paper says \"finally\"; the effect of these two choices was not measured."),
 ("prove it, and taking the later part of the period gives the same three Table 2 outcomes.","prove it. With FOCUSS+ in every round, taking the later part of the period gives the same three Table 2 results; it was not run in the\npaper's order, and neither was the z-scored input.")])
save('reproduce_wickramasuriya_2019.ipynb',nb,nl)

p=E+'scr.py'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
r("tried. The main notebook uses restart=True.\n","""tried. The main notebook uses restart=True. An earlier paragraph of Methods 1.2.2, on the u step
  ("We initialize GCV-FOCUSS+ with the result from FOCUSS+ and then run the IRLS until
  convergence"), read alone, could allow FOCUSS+ in every round.
""")
r("the IRLS stopping rule: not given by the paper; standard choices.\n","""the IRLS stopping rule: not given by the paper; standard choices. The IRLS stops at a relative
  change below 1e-6 or after 60 steps (FOCUSS+), 100 steps (GCV-FOCUSS+ after FOCUSS+) or 30 steps
  (GCV-FOCUSS+ started from the previous u, the later rounds of the paper's order). The paper says
  "until convergence" (Methods 1.2.2); the effect of the limits was not measured.
- Impulses below 0.01 are removed after every u step. The paper says "We finally constrain the
  minimum amplitude" (Methods 1.2.2), which can mean once at the end; the effect was not measured.
""")
open(p,'w').write(s)

p=E+'README.md'; s=open(p).read()
a,b=s.index('Outcomes, from'),s.index('A failure to reproduce here')
s=s[:a]+"""Of the 13 claims, 9 are reproduced, 2 partially reproduced and 2 not reproduced.

- Reproduced: table1-participants, table2-goodness-of-fit, fig4-participant1, 3, 4, 5 and 6,
  fig4-cognitive-above-emotional and fig4-state-follows-hai (`reproduce_wickramasuriya_2019.ipynb`).
- Partially reproduced: fig4-participant2 (same notebook), and table2-impulse-counts
  (`paper_order.ipynb`). The latter agrees with the paper on which participants have the fewest and
  the most impulses, not on the counts, which are 1.6 to 10.1 times the paper's, and the ranking does
  not hold under every random seed.
- Not reproduced (`paper_order.ipynb`): table2-time-constants (0 to 5 of 12 values within 10% in
  every run) and table3-simulated-recovery (one of three parts holds, in every draw).

All but the first rest on assumed settings. The paper does not give p of its lp penalty or FOCUSS+'s
lambda_max; p = 0.5 and an amplitude-dependent lambda_max are assumed, chosen on simulated data
with known impulses by the check the paper reports in its Table 3. p = 1 is run too.

The two notebooks differ in the order of the steps. The paper uses FOCUSS+ once per start and then
GCV-FOCUSS+ (Methods 1.2.2, last paragraph). `paper_order.ipynb` follows this and decides the three
Table 2 and 3 claims named above, as the third verification round agreed. The main notebook departs
from it by using FOCUSS+ in every round, because in the paper's order this implementation passes at
most 4 of 12 simulated cases; both outcomes of not reproduced may therefore belong to the
implementation. With FOCUSS+ in every round the three claims would be partially reproduced (time
constants, simulated recovery) and not reproduced (impulse counts). The Figure 4 outcomes, from the main notebook,
are the same in the paper's order at p = 0.5; at p = 1 those of participants 5 and 6 are partial.

Two choices were not tested: GCV-FOCUSS+ stops after at most 30 steps in the later rounds of the
paper's order (the paper says "until convergence"), and impulses below 0.01 are removed in every
round (the paper says "finally"). The z-scored cvxEDA input and a later counting segment were run
only with FOCUSS+ in every round.

"""+s[b:]
open(p,'w').write(s)
E
python $TMPDIR/nb.py && python tools/entry.py check entries/wickramasuriya-2019; git diff entries | grep '^+' | grep -n -i '—\|rather'; grep -n -i '—\|rather' attempts/wick*; git diff entries/wickramasuriya-2019/reproduce_wickramasuriya_2019.ipynb | grep '^[-+]'; grep -rn "propos\|third round" entries/wickramasuriya-2019
```

```
Exit code 1
0 error(s)
--- a/entries/wickramasuriya-2019/reproduce_wickramasuriya_2019.ipynb
+++ b/entries/wickramasuriya-2019/reproduce_wickramasuriya_2019.ipynb
-    "GCV-FOCUSS+ and the interior point method\", so FOCUSS+ is used once per start.\n",
+    "GCV-FOCUSS+ and the interior point method\", so FOCUSS+ is used once per start. (An earlier paragraph of the section, \"We initialize\n",
+    "GCV-FOCUSS+ with the result from FOCUSS+ and then run the IRLS until convergence\", read alone, could allow it in every round.)\n",
-    "tried. An earlier version of this notebook said that the paper leaves the order open; that was wrong. The outcomes below are\n",
-    "the ones the second verification round reviewed, and they rest on the departure and on the assumed p and lambda_max. The\n",
-    "second notebook, `paper_order.ipynb`, runs Tables 2 and 3 and Figure 4 in the paper's order. There, three outcomes differ,\n",
-    "and the record proposes them for a third round: table2-time-constants and table3-simulated-recovery not reproduced, and\n",
-    "table2-impulse-counts partially reproduced.\n",
+    "tried. The second notebook, `paper_order.ipynb`,\n",
+    "runs Tables 2 and 3 and Figure 4 in the paper's order. There, three outcomes differ, and after the third verification round the\n",
+    "record takes those three from it: table2-time-constants and table3-simulated-recovery not reproduced, and table2-impulse-counts\n",
+    "partially reproduced. The results for these three claims below are kept as the variant with FOCUSS+ in every round and do not decide\n",
+    "their outcomes. The other outcomes are this notebook's, and all but table1-participants rest on the departure and on the assumed p and\n",
+    "lambda_max.\n",
-    "**Result: partially reproduced under the claim's own seed only; a change to not reproduced is proposed.** Under the claim's own seed, 6 of the 12\n",
-    "times are within 10% of Table 2 with resampling (a): tau_r and tau_d of par
[... 63 more lines not kept]
```

**Agent**

That `scr.py` change was my own docstring edit. I'm fixing one imprecise sentence, then doing the full run (about 50 minutes, based on the last one).

**Agent calls Bash**

```bash
python - <<'E'
p='entries/wickramasuriya-2019/reproduce_wickramasuriya_2019.ipynb'
s=open(p).read(); a="the three outcomes above that depend on it are taken from"
assert s.count(a)==1
open(p,'w').write(s.replace(a,"the three outcomes that it changes under the claims' own seeds are taken from"))
E
date -u; python tools/entry.py all entries/wickramasuriya-2019 2>&1 | tail -30; date -u
```

```
Tue Dec 29 08:27:44 UTC 2026
Installed kernelspec registry-wickramasuriya-2019 in executed/wickramasuriya-2019/.venv/share/jupyter/kernels/registry-wickramasuriya-2019
0 error(s)
pass  reproduce_wickramasuriya_2019.ipynb  (1757 s)
pass  paper_order.ipynb  (1724 s)
Tue Dec 29 09:25:56 UTC 2026
```

**Agent**

Both notebooks passed. Now I'm checking that the new outputs match the numbers in the record and the prose.

**Agent calls Bash**

```bash
python -I $TMPDIR/show.py executed/wickramasuriya-2019/paper_order.ipynb > $TMPDIR/po2.txt & python -I $TMPDIR/show.py executed/wickramasuriya-2019/reproduce_wickramasuriya_2019.ipynb > $TMPDIR/main2.txt & wait
python - <<'E'
import os,re
t=os.environ['TMPDIR']
def outs(f):
    keep=[];on=False
    for l in open(f'{t}/{f}'):
        if l.startswith('##### '): on=False
        if on: keep.append(l)
        if l.startswith('--- OUT'): on=True
    return keep
import difflib
for a,b in (('po.txt','po2.txt'),('main.txt','main2.txt')):
    print(a); print(''.join(l for l in difflib.unified_diff(outs(a),outs(b),n=0) if l[0] in '+-')[:3000])
E
python tools/entry.py check entries/wickramasuriya-2019
python - <<'E'
import yaml,subprocess,collections
P='attempts/wickramasuriya-2019-01.yaml'
n=yaml.safe_load(open(P)); o=yaml.safe_load(subprocess.check_output(['git','show','HEAD:'+P]))
print(collections.Counter(x['outcome'] for x in n['outcomes']))
for a,b in zip(o['outcomes'],n['outcomes']):
    if a!=b: print(b['claim'],a['outcome'],'->',b['outcome'],'fields changed',[k for k in {**a,**b} if a.get(k)!=b.get(k)])
print('proposed left',[x['claim'] for x in n['outcomes'] if 'proposed' in x], 'rounds',len(n['verifications']), 'findings same',o['findings']==n['findings'], 'rounds1-2 same',o['verifications']==n['verifications'][:2])
E
git status --short; date -u
```

```
po.txt
--- 
+++ 
-142 s
-
-
-96 deconvolutions in 491 s
+171 s
+
+
+96 deconvolutions in 604 s
-0.5          5.0      79     56  -23 0.8518 0.0850  0.9887
+0.5          5.0      79     56  -23 0.8518 0.0849  0.9887
-217 s
-
-
-recovery: 348 s
+271 s
+
+
[... 85 more lines not kept]
```

**Agent**

Round 3 is applied. The verifier agreed with all three proposed changes, so three outcomes changed and no proposals still stand.

| claim | before | now |
|---|---|---|
| `table2-time-constants` | partially reproduced | **not reproduced** |
| `table2-impulse-counts` | not reproduced | **partially reproduced**, sensitive to the seed |
| `table3-simulated-recovery` | partially reproduced | **not reproduced** |

- **`table2-time-constants`:** 0 to 5 of the 12 values are within 10% in all 16 runs, and a partial outcome needs 6.
- **`table2-impulse-counts`:** the verifier agreed only weakly. The ranking of participants matches the paper under the claim's seed, but not under every seed. The counts themselves are 1.6 to 10.1 times the paper's.
- **`table3-simulated-recovery`:** only the R2 part of the criterion holds, in every draw, and a partial outcome needs two of the three parts.

The record now has 9 claims reproduced, 2 partially reproduced and 2 not reproduced; the other ten outcomes are unchanged.

**Record**
- The three claims now take their values, notes and cells from `paper_order.ipynb`, which follows the paper's order of steps.
- I removed the seed-sensitive flag from `table2-time-constants` and `table3-simulated-recovery`, because every seed or draw gives the same outcome.
- I reworded one deviation of `table2-goodness-of-fit`, because it referred to the old description of `table2-time-constants`.
- Round 3 is recorded under `verifications` with one result for each of the three claims.
- The notebooks, README and helper docstring match the record.

**Limits now stated**
- Both "not reproduced" outcomes may be failures of this implementation. In the paper's order it passes at most 4 of 12 simulated cases.
- The effects of the 30-step limit on GCV-FOCUSS+ in later rounds and of removing impulses below 0.01 in every round were not measured.
- The z-scored input and the later counting segment were not run in the paper's order.

**Checks:** the full re-run passed for both notebooks (29 minutes each) and the entry check gives 0 errors. The new outputs match the previous run apart from timings and a few small numerical differences, none of which affects an outcome. Nothing was committed or pushed.

## End of run

24 turns, 61 minutes, $1.81 at API prices, result: success.
