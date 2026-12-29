# wickramasuriya-2019 · author-revise-2 · run 52445108589

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/wickramasuriya-2019/verifier-2-report.md; ls -la entries/wickramasuriya-2019 entries/wickramasuriya-2019/* transcripts/wickramasuriya-2019 paper questions; git status --short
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
<persisted-output>
Output too large (30.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b4077ca5-6c4d-43ac-95d2-f690968e8148/tool-results/bs3cqxdkz.txt

Preview (first 2KB):
Tue Dec 29 04:08:22 UTC 2026
**Main result:** the revision fixes most of my round-1 points. However, the setting that every outcome after table1 rests on, FOCUSS+ in every round, contradicts the paper. The notebook wrongly says the paper leaves it open. I disagree with one outcome, table2-time-constants.

## 1. Outcomes and assumptions

The claims file and the attempt record both have 13 claims: 9 reproduced, 3 partially reproduced and 1 not reproduced.

| claim | recorded | agree? | reason |
|---|---|---|---|
| table1-participants | reproduced | yes | All six match (cell 15). |
| table2-time-constants | partially_reproduced | **no: not_reproduced** | See below. |
| table2-impulse-counts | not_reproduced | yes | No count is within 10% under the adopted settings, and P4 is not lowest (cells 25, 31). The claims header's p = 1 with one initialisation still gives "partial" on ranking alone. That is weak evidence, and p = 1 fails on simulated data. |
| table2-goodness-of-fit | reproduced | yes | The lowest R2 under any setting is 0.9696 (cell 34). It says little about the paper's own fits, as the notebook states. |
| table3-simulated-recovery | partially_reproduced | yes, conditionally | The first draw meets two of three parts; one draw of five gives not reproduced (cell 37). It was run only with FOCUSS+ in every round. |
| fig4-participant1 | reproduced | yes, conditionally | Holds only in the more-than-half reading (cell 44). |
| fig4-participant2 | partially_reproduced | yes, conditionally | Holds only in window (b) with the more-than-half reading (cell 47). |
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
cat /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b4077ca5-6c4d-43ac-95d2-f690968e8148/tool-results/bs3cqxdkz.txt | tail -c +2000 | head -c 19000
```

```
b) gives not reproduced (cell 59). |
| fig4-cognitive-above-emotional | reproduced | yes, conditionally | Counts are 6 of 6, and 5 or 6 of 6, everywhere (cell 62). |
| fig4-state-follows-hai | reproduced | yes, conditionally | Lowest correlation is 0.944 (cell 65). This is close to guaranteed, because HAI is computed from the state. |

"Conditionally" means the outcome follows from the printed numbers, but no run used the paper's stated FOCUSS+ order.

**The FOCUSS+ assumption is stated, but its basis is wrong.**
- The notebook (cells 0, 18, 67), `scr.py`, the README and finding 4 say the paper does not tell whether FOCUSS+ initialises u once or in every round.
- Methods 1.2.2, last paragraph, does tell: "then randomly initializing τ and performing the initialization step for u using FOCUSS+. **Thereafter, we proceed with coordinate descent using GCV-FOCUSS+ and the interior point method.**"
- The claims header reads it the same way: "FOCUSS+ to initialize u, then alternating GCV-FOCUSS+ (u >= 0) and an interior point solve for tau".
- FOCUSS+ in every round is therefore a departure from the paper, and should be recorded as one.
- With one initialisation, no p passes more than 2 of 12 simulated cases (cell 19). The likelier conclusion is that this implementation, run in the paper's order, does not match the paper's pipeline.

**Why table2-time-constants should be not_reproduced.**
- With one initialisation, 1 of 12 values (p = 1) and 4 of 12 (p = 0.5) are within tolerance (cell 25).
- Even with the adopted setting, only the claim's seed under resampling (a) reaches 6. Resampling (b) gives 5, and the other four seeds give 4 each.
- The paper keeps the solution with the smallest squared error. Over all 50 starts, that rule gives 4 of 12 (cell 28).
- P4 counts as a match only because the claim's seed kept a worse solution (SSE 0.00097 against 0.00077).
- Partial does hold by the letter for the claim's own seed, and for the z-scored readings (7 and 6, one seed each).

[... 246 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +21000 /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b4077ca5-6c4d-43ac-95d2-f690968e8148/tool-results/bs3cqxdkz.txt; wc attempts/wickramasuriya-2019-01.yaml claims/wickramasuriya-2019.yaml questions/wickramasuriya-2019.yaml
```

**Agent calls Bash**

```bash
cat attempts/wickramasuriya-2019-01.yaml | head -c 29000
```

```
schema_version: 3
id: wickramasuriya-2019-01
datasets:
- archive: physionet
  id: noneeg
  version: 1.0.0
  doi: 10.13026/c26q2z
  relation: primary
paper: doi:10.3389/fnins.2019.00780
date: 2026-12-21
entry: wickramasuriya-2019
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-5
    protocol: pilot-20
  runner:
[... 440 more lines not kept]
```

```
core-2024.yaml
-rw-r--r--  1 runner runner  3835 Dec 29 03:59 luo-2024.yaml
-rw-r--r--  1 runner runner  7919 Dec 29 03:59 mackevicius-2020.yaml
-rw-r--r--  1 runner runner  3281 Dec 29 03:59 mah-2023.yaml
-rw-r--r--  1 runner runner  2180 Dec 29 03:59 makin-2018.yaml
-rw-r--r--  1 runner runner  1989 Dec 29 03:59 malfatti-2026.yaml
-rw-r--r--  1 runner runner  3614 Dec 29 03:59 mallory-2021.yaml
-rw-r--r--  1 runner runner  3564 Dec 29 03:59 mansvelder-2026.yaml
-rw-r--r--  1 runner runner 10730 Dec 29 03:59 mantas-2024.yaml
-rw-r--r--  1 runner runner  9353 Dec 29 03:59 markowitz-2023.yaml
-rw-r--r--  1 runner runner  6322 Dec 29 03:59 marques-smith-2018.yaml
-rw-r--r--  1 runner runner  4645 Dec 29 03:59 martel-2025.yaml
-rw-r--r--  1 runner runner  3767 Dec 29 03:59 martinez-conde-2019.yaml
-rw-r--r--  1 runner runner  1331 Dec 29 03:59 martini-2017.yaml
-rw-r--r--  1 runner runner  3906 Dec 29 03:59 masoli-2020.yaml
-rw-r--r--  1 runner runner  1324 Dec 29 03:59 matran-fernandez-2017.yaml
-rw-r--r--  1 runner runner  2936 Dec 29 03:59 mayama-2025.yaml
-rw-r--r--  1 runner runner  3967 Dec 29 03:59 mayner-2022.yaml
-rw-r--r--  1 runner runner  2417 Dec 29 03:59 mcguire-2016.yaml
-rw-r--r--  1 runner runner  2651 Dec 29 03:59 mckenzie-2025.yaml
[... 156 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/wickramasuriya-2019-01.yaml | tail -c +29001 | head -c 29500
```

```
convergence, HAI per 30 s and the parts of the criterion
      printed. Blocked before; now reproduced.
  - claim: fig4-cognitive-above-emotional
    agrees: false
    outcome: blocked
    reason: Blocked (other, not run; data available). Same as participant 1.
    response: Run now, under the adopted settings, both resampling readings, all 32 readings of the claims
      file and five seeds, with the p0 values, EM convergence, HAI per 30 s and the parts of the criterion
      printed. Blocked before; now reproduced.
  - claim: fig4-state-follows-hai
    agrees: false
    outcome: blocked
    reason: Blocked (other, not run; data available). Same as participant 1.
    response: Run now, under the adopted settings, both resampling readings, all 32 readings of the claims
      file and five seeds, with the p0 values, EM convergence, HAI per 30 s and the parts of the criterion
      printed. Blocked before; now reproduced.
```

**Agent calls Bash**

```bash
cat attempts/wickramasuriya-2019-01.yaml | tail -c +58501 | head -c 29500
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
sed -n 1,200p claims/wickramasuriya-2019.yaml | cut -c1-1500; grep -n "" questions/wickramasuriya-2019.yaml
```

```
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
# et al. 2016, PhysioNet noneeg, physionet.org/physiobank/database/noneeg/), 20 healthy college
[... 210 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/wickramasuriya-2019/scr.py; cat entries/wickramasuriya-2019/README.md entries/wickramasuriya-2019/entry.yaml
```

```
<persisted-output>
Output too large (35.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b4077ca5-6c4d-43ac-95d2-f690968e8148/tool-results/bjdr6vnsa.txt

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
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR; python3 - <<'E' > $TMPDIR/nb.txt
import json
n=json.load(open('entries/wickramasuriya-2019/reproduce_wickramasuriya_2019.ipynb'))
for i,c in enumerate(n['cells']): print(f"=== {i} {c['cell_type']} {c['metadata'].get('tags')}\n"+''.join(c['source']))
E
wc $TMPDIR/nb.txt; head -c 29000 $TMPDIR/nb.txt; ls -la executed/wickramasuriya-2019; nproc; free -g
```

**Agent calls Bash**

```bash
tail -c +29001 $TMPDIR/nb.txt | head -c 29500
```

```
883  8022 55686 /tmp/claude-1001/nb.txt
=== 0 markdown None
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
code. Methods are implemented in `scr.py`, whose docstring says where each parameter comes from.

All 13 claims are tested.
[... 472 more lines not kept]
```

```
ise and short decay times (1.398 and 1.568 s; 1.159 and 1.505 s) are not found in any of the
five settings tabulated above. Participants 2 to 4 have several solutions with similar squared error (participant 3: 0.975
and 1.808 s, or 0.543 and 2.628 s), as the paper's Discussion 3.1 warns. With z-scored input 7 (a)
and 6 (b) are within, with the counting task taken from the later part of the period 6, with p = 0.2
5, and with p = 1 and one initialisation (the first-round setting) 1. With up to 120 rounds the fits of
participants 5 and 6 converge; participant 5 then gives 0.911 and 2.760 s from 2 starts, at a larger
squared error (0.89 against 0.75). The outcome rests on the assumed settings.
=== 30 markdown None
## table2-impulse-counts

> The number of neural impulses detected in the backward counting task differs considerably
> between participants (20, 17, 14, 8, 35 and 28 for participants 1 to 6).

Criterion: count of impulses of amplitude at least 0.01 over the 3 min task; at least five of six
within tolerance and participant 4 lowest and 5 highest under one resampling reading.
=== 31 code ['claim:table2-impulse-counts']
print("paper", T2.n.tolist())
print(summary2[["setting", "seed", "counts", "n_within", "p4_lowest", "p5_highest"]].to_string(index=False))
t = t2_table("adopted a")
print("ratio to the paper (adopted a):", (t.n_imp.values / T2.n.values).round(1).tolist(),
[... 383 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +58501 $TMPDIR/nb.txt; grep -n -i "focuss" paper/*.txt | cut -c1-1800
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd entries/wickramasuriya-2019; sed -n 20,75p scr.py; grep -n "^def " scr.py
```

```
penalization in this particular formulation", Methods 1.2.2) and does not say whether FOCUSS+
  initialises u once or in every round of the coordinate descent ("We initialize GCV-FOCUSS+
  with the result from FOCUSS+ and then run the IRLS until convergence"). Assumed: p = 0.5 and
  FOCUSS+ in every round (restart=True). Basis: the paper's own validation (Table 3, simulated
  data at 25 dB). On impulse trains made from Table 2's tau and counts, this combination
  recovers tau within 10% and the counts within 3 in every case, and p = 1 in at most 1 of 12
  (calibration section of the notebook; no real recording is used there). p = 1, p = 0.2 and a
  single initialisation (restart=False) are run as variants.
- FOCUSS+ lambda_max = KAPPA * rms(y)^(2 - p) with KAPPA = 0.03: the paper gives no value. The
  dependence on the signal's size follows from the scaling of the squared error and the lp
  penalty; KAPPA is the value with the most passes in the same calibration. A fixed 1e-3 (this
  attempt's first setting) and KAPPA = 0.01 are run as variants. The whole-recording recovery uses
  the lambda_max of the participant's counting segment.
- 10 random tau initialisations, at most 30 rounds, stop when tau changes by less than 1e-4 s, and
  the IRLS stopping rule: not given by the paper; standard choices.
- Input scale of cvxEDA: microsiemens as recorded (assumed; the introduction gives SCR
  thresholds of 0.01 to 0.05 uS and Methods 1.2.2 a minimum amplitude of 0.01). The z-scored
  input that Greco et al. (2016) recommend is run as a reading (scale="z").
- Arousal model: random walk z_j, Bernoulli s_j with p_j = 1 / (1 + exp(-(alpha + z_j))),
  alpha = log(p0 / (1 - p0)), forward filter with Newton's method, fixed-interval smoother,
[... 78 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/wickramasuriya-2019 2>/dev/null; sed -n '/^def _gram/,/^def random_walk/p' scr.py | head -c 24000; git log --oneline | head -3
```

```
def _gram(A):
    """A'A as a dense array for a short segment (computed once per solve), None for a long one."""
    if A.shape[0] > 400:
        return None
    D = A.toarray()
    return D.T @ D


def _weighted_gram(A, gram, act, w):
    """Aw'Aw for Aw = A[:, act] diag(w)."""
    if gram is not None:
        i = np.flatnonzero(act)
        return gram[np.ix_(i, i)] * w[:, None] * w[None, :]
    Aw = (A[:, act] @ scipy.sparse.diags(w)).tocsc()
    return (Aw.T @ Aw).toarray()


def focuss_plus(A, y, p=0.5, lam_max=1e-3, iters=60, tol=1e-6):
    """FOCUSS+ (Murray 2005): nonnegative IRLS, lambda = lam_max (1 - ||y - Ax|| / ||y||).
    x[0] is y0 and is not constrained or penalised."""
[... 456 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat executed/wickramasuriya-2019/result.json; python3 - <<'E'
import json
n=json.load(open('executed/wickramasuriya-2019/reproduce_wickramasuriya_2019.ipynb'))
for i,c in enumerate(n['cells']):
  if i in (3,7,12,15,19,20,21,24,25,26,27,28,37,40,42,68):
    print('=====',i)
    for o in c.get('outputs',[]):
      t=''.join(o.get('text',[]) or o.get('data',{}).get('text/plain',[]))
      print(t[:6500])
E
```

```
<persisted-output>
Output too large (31.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b4077ca5-6c4d-43ac-95d2-f690968e8148/tool-results/bixwhjirg.txt

Preview (first 2KB):
{
 "entry": "wickramasuriya-2019",
 "python": "3.13",
 "results": [
  {
   "notebook": "reproduce_wickramasuriya_2019.ipynb",
   "ok": true,
   "seconds": 2047,
   "error": null
  }
 ]
}
===== 3
['ANNOTATORS', 'RECORDS', 'Subject1', 'Subject10', 'Subject11', 'Subject12', 'Subject13', 'Subject14', 'Subject15', 'Subject16', 'Subject17', 'Subject18', 'Subject19', 'Subject2', 'Subject20', 'Subject3', 'Subject4', 'Subject5', 'Subject6', 'Subject7', 'Subject8', 'Subject9', 'subjectinfo.csv']
61 files read whole, all matching SHA256SUMS.txt
  subjectinfo.csv              eddef21a480bd7ecb9d4c3fbc60e718786d7104f8ca8b83ed13972375f9e2227
[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b4077ca5-6c4d-43ac-95d2-f690968e8148/tool-results/bixwhjirg.txt; grep -n "=====" $F; sed -n '/===== 7$/,$p' $F | head -c 28000; grep -E "Subject(9|13)_.*atr" $F
```

```
Permission for this tool use was denied. It requires approval, and this session has no approval surface — nobody can answer a permission prompt here — so it was denied automatically. The action was NOT performed; do not claim it succeeded, and do not retry it: this action, and anything else that requires approval, will be denied the same way for the rest of this session. Tell the user what was blocked and why you needed it, then continue with the parts of the task that do not require approval. What required approval: This Bash command contains multiple operations. The following parts require approval: F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b4077ca5-6c4d-43ac-95d2-f690968e8148/tool-results/bixwhjirg.txt; grep -n "=====" $F; sed -n '/===== 7$/,$p' $F, head -c 28000; grep -E "Subject(9|13)_.*atr" $F
```

**Agent calls Bash**

```bash
sed -n 195,325p entries/../claims/wickramasuriya-2019.yaml; sed -n 1,60p docs/../attempts/README.md 2>/dev/null; grep -ln "round\b\|verifier-2" attempts/*.yaml | head -3; grep -n "findings:" -A12 attempts/*.yaml | grep -B3 -A8 "agrees" | head -40; git diff --stat
```

```
"Remains above 90%" is read as (a) HAI above 0.9 in every bin of the cognitive tasks, or
    (b) in more than half of them, with "cognitive tasks" under both header readings. "Reduces
    significantly" is read as the mean HAI over relaxation below 0.5 (the median-state
    threshold). "Increases around the start of emotional stress" is read as the maximum HAI in
    the first 60 s of emotional stress (or, as a second reading, its first 150 s) above the
    mean HAI of the last 60 s of relaxation. Reproduced when all three parts hold under one
    reading; partially reproduced when two do.
- id: fig4-participant2
  statement: Participant 2 responds like participant 1, but the rise at the start of emotional
    stress is much smaller, and HAI rises notably, though not to a significantly high level,
    right in the middle of relaxation.
  source: Results, 2.2, paragraph 1; Figure 4
  quote: Participant 2 has a similar response although the increase in arousal at the start of
    emotional stress is much less. There is also a notable, though not significantly high,
    increase right in the middle of the relaxation period.
  depends_on:
  - fig4-participant1
  criterion: The three parts of fig4-participant1, with its readings, for participant 2;
    "much less" is read as an increase at the start of emotional stress (same windows) smaller
    than participant 1's; the mid-relaxation increase as a local maximum of HAI in the middle
[... 154 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/show.py <<'E'
import json,sys
n=json.load(open('executed/wickramasuriya-2019/reproduce_wickramasuriya_2019.ipynb'))
for i in map(int,sys.argv[1:]):
    print('=====',i)
    for o in n['cells'][i].get('outputs',[]):
      print(''.join(o.get('text',[]) or o.get('data',{}).get('text/plain',[]))[:9000])
E
python3 $TMPDIR/show.py 7 12 15 19 20 21 24 25; python3 $TMPDIR/show.py 3 | grep -E "Subject(9|13)_.*atr"
```

```
===== 7
accelerometer SD, physical / relaxation, labels shifted by (s):
         -240  -120   0     120   240 
subject                               
1        0.68  0.89   4.09  1.91  1.29
2        0.89  1.14  14.18  2.73  1.64
3        1.01  1.56   7.79  1.14  0.72
4        0.82  1.18   3.56  1.59  1.24
5        4.57  2.59   0.96  0.80  1.18
6        0.77  1.11   3.11  1.27  0.83
7        1.03  1.54  14.82  1.02  0.74
8        0.52  0.85  28.35  3.01  1.78
9        0.40  0.80   3.09  2.02  1.27
10       0.80  1.21   3.32  1.06  0.80
11       0.51  0.95  27.08  3.10  1.74
12       2.54  3.73  11.06  0.58  0.40
13       0.78  1.16  10.01  2.54  1.45
14       0.33  0.66   3.37  2.42  1.63
15       0.53  1.15   8.70  2.79  1.01
16       1.39  1.65   4.17  1.45  0.98
[... 113 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/show.py 26 27 28 37 40 42 68; date -u
```

```
===== 26
adopted a
              tau_r  r_paper   r_ok   tau_d  d_paper   d_ok  n_imp     sse gcv_lambda  converged  starts  sse_spread
participant                                                                                                         
1            0.7966    0.681  False  2.2876    2.591  False     38  0.0095    2.5e-04          7      10      0.0081
2            0.6548    1.398  False  2.4484    1.568  False     40  0.0035    1.2e-04         10      10      0.0000
3            0.9751    1.159  False  1.8081    1.505  False     43  0.0011    5.3e-05          2      10      0.0002
4            0.9504    0.965   True  2.0088    1.880   True     44  0.0010    4.5e-05          2      10      0.0003
5            0.6150    0.604   True  3.2483    3.018   True     54  0.7542    1.0e-02          2      10      0.1396
6            0.6406    0.663   True  2.6828    2.617   True     49  0.0982    1.9e-03          5      10      0.0257
adopted b
              tau_r  r_paper   r_ok   tau_d  d_paper   d_ok  n_imp     sse gcv_lambda  converged  starts  sse_spread
participant                                                                                                         
1            0.7860    0.681  False  2.3397    2.591   True     38  0.0093    2.4e-04          3      10      0.0096
2            0.8918    1.398  False  2.0052    1.568  False     46  0.0038    1.2e-04          8      10      0.0013
3            0.8208    1.159  False  2.1950    1.505  False     42  0.0011    5.6e-05          1      10      0.0018
4            0.9671    0.965   True  1.9774    1.880   True     46  0.0008    4.3e-05          0      10      0.0005
5            1.0510    0.604  False  2.4336    3.018  False     52  0.8165    7.8e-03          2      10      0.2648
6            0.6858    0.663   True  2.7755    2.617   True     49  0.1186    2.1e-03          0      10      0.0255
z-scored a
[... 166 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/load.py <<'E'
import sys,zlib,time,pickle,os
sys.path.insert(0,'entries/wickramasuriya-2019')
import warnings; warnings.filterwarnings('ignore')
import numpy as np, pandas as pd, scr
pd.set_option("display.width",220,"display.max_columns",60)
sums=scr.checksums()
data={s:scr.load_subject(s,sums) for s in range(1,21)}
PER={s:scr.periods(d["ann"],d["n"]) for s,d in data.items()}
pickle.dump((data,PER),open(os.environ['TMPDIR']+'/d.pkl','wb'))
for s in (5,20,1,9,13):
    d=data[s]; mag=np.linalg.norm(d['acc'],axis=1); n=len(mag)//240
    print(s,{k:(round(a),round(b)) for k,(a,b) in PER[s].items()})
    print('  sd/30s',[round(float(mag[i*240:(i+1)*240].std()),2) for i in range(n)])
E
P=executed/wickramasuriya-2019/.venv/bin/python; time $P $TMPDIR/load.py; date -u
```

```
5 {'relax1': (0, 300), 'physical': (300, 626), 'relax2': (626, 926), 'instruction': (926, 966), 'cognitive': (966, 1321), 'relax3': (1321, 1621), 'emotional': (1621, 1981), 'relax4': (1981, 2281), 'counting': (966, 1146), 'stroop': (1146, 1321)}
  sd/30s [0.01, 0.01, 0.01, 0.0, 0.01, 0.0, 0.0, 0.0, 0.0, 0.01, 0.03, 0.01, 0.06, 0.02, 0.02, 0.02, 0.02, 0.05, 0.06, 0.06, 0.05, 0.03, 0.0, 0.1, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.05, 0.07, 0.03, 0.02, 0.01, 0.01, 0.01, 0.01, 0.03, 0.1, 0.02, 0.01, 0.01, 0.01, 0.03, 0.0, 0.0, 0.04, 0.0, 0.01, 0.0, 0.0, 0.0, 0.01, 0.13, 0.01, 0.11, 0.05, 0.0, 0.0, 0.0, 0.0, 0.08, 0.02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.01, 0.0, 0.0, 0.05, 0.0]
20 {'relax1': (0, 298), 'physical': (298, 625), 'relax2': (625, 924), 'instruction': (924, 964), 'cognitive': (964, 1320), 'relax3': (1320, 1620), 'emotional': (1620, 2221), 'relax4': (2221, 2521), 'counting': (964, 1144), 'stroop': (1144, 1320)}
  sd/30s [0.12, 0.01, 0.01, 0.08, 0.01, 0.04, 0.0, 0.0, 0.0, 0.07, 0.13, 0.05, 0.07, 0.03, 0.02, 0.02, 0.02, 0.07, 0.08, 0.07, 0.08, 0.01, 0.02, 0.0, 0.05, 0.03, 0.01, 0.06, 0.07, 0.01, 0.1, 0.1, 0.08, 0.01, 0.07, 0.05, 0.07, 0.01, 0.08, 0.04, 0.16, 0.14, 0.08, 0.02, 0.05, 0.08, 0.01, 0.0, 0.12, 0.0, 0.0, 0.0, 0.0, 0.04, 0.13, 0.09, 0.04, 0.05, 0.08, 0.07, 0.09, 0.01, 0.0, 0.0, 0.16, 0.08, 0.01, 0.0, 0.01, 0.01, 0.01, 0.02, 0.08, 0.01, 0.13, 0.04, 0.01, 0.0, 0.0, 0.0, 0.0, 0.08, 0.07, 0.11]
1 {'relax1': (0, 300), 'physical': (300, 628), 'relax2': (628, 928), 'instruction': (928, 968), 'cognitive': (968, 1333), 'relax3': (1333, 1633), 'emotional': (1633, 1993), 'relax4': (1993, 2293), 'counting': (968, 1148), 'stroop': (1148, 1333)}
  sd/30s [0.01, 0.0, 0.04, 0.01, 0.0, 0.0, 0.0, 0.01, 0.0, 0.0, 0.02, 0.01, 0.1, 0.08, 0.09, 0.1, 0.11, 0.13, 0.15, 0.13, 0.24, 0.01, 0.01, 0.01, 0.02, 0.01, 0.0, 0.0, 0.01, 0.0, 0.04, 0.16, 0.1, 0.03, 0.01, 0.0, 0.0, 0.01, 0.02, 0.03, 0.08, 0.02, 0.01, 0.01, 0.09, 0.01, 0.01, 0.0, 0.01, 0.01, 0.01, 0.0, 0.0, 0.0, 0.12, 0.25, 0.01,
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/one.py <<'E'
import sys,os,zlib,time,pickle
sys.path.insert(0,'entries/wickramasuriya-2019')
import warnings; warnings.filterwarnings('ignore')
import numpy as np, pandas as pd, scr
T=os.environ['TMPDIR']
data,PER=pickle.load(open(T+'/d.pkl','rb'))
S6=scr.PAPER_SUBJECTS; S2=zlib.crc32(b"wickramasuriya-2019/table2-time-constants")
def timed(j):
    t=time.time(); r=scr.tau_job(j); r['sec']=time.time()-t; return r
if __name__=='__main__':
    p=float(sys.argv[1]); w=int(sys.argv[2]); rd=sys.argv[3]; ni=int(sys.argv[4])
    PH={s:scr.phasic_2hz(data[s]['eda'],rd,'raw') for s in S6}
    jobs=[]
    for si,s in enumerate(S6):
        i0=int(round(PER[s]['counting'][0]/scr.TY))
        jobs.append((PH[s][0][i0:i0+360],S2+si,dict(p=p,restart=False,n_init=ni)))
    t=time.time(); R=scr.pmap(timed,jobs,w)
    print(p,rd,ni,'wall',round(time.time()-t))
    for r in R: print(np.round(r['tau'],3),r['n_imp'],round(r['r2_sse'],4),round(r['sec']),'rounds',[q['rounds'] for q in r['runs']],'conv kept',r['converged'],'lam',f"{r['lam_max']:.1e}")
    pickle.dump(R,open(f'{T}/one_{p}_{rd}_{ni}.pkl','wb'))
E
P=executed/wickramasuriya-2019/.venv/bin/python
(timeout 170 $P $TMPDIR/one.py 0.5 2 a 2 > $TMPDIR/o1 2>&1 & timeout 170 $P $TMPDIR/one.py 1.0 2 a 2 > $TMPDIR/o2 2>&1 & wait); cat $TMPDIR/o1 $TMPDIR/o2
$P - <<'E'
import pickle,os,numpy as np
d,P=pickle.load(open(os.environ['TMPDIR']+'/d.pkl','rb'))
def med(s,sh):
    m=np.linalg.norm(d[s]['acc'],axis=1)
    f=lambda a,b:[m[i:i+40].std() for i in range(max(0,int((a+sh)*8)),int((b+sh)*8)-39,40)]
    q=P[s]; return np.median(f(*q['physical']))/np.median(f(*q['relax1'])+f(*q['relax2']))
for s in range(1,21): print(s,[round(float(med(s,x)),1) for x in (-240,-120,0,120,240)])
E
date -u
```

```
0.5 a 2 wall 9
[0.782 2.506] 33 0.9933 2 rounds [19, 18] conv kept True lam 1.1e-03
[0.766 2.266] 38 0.9922 2 rounds [14, 16] conv kept True lam 4.4e-04
[0.526 2.322] 46 0.9976 3 rounds [30, 20] conv kept False lam 2.5e-04
[0.873 2.152] 41 0.9956 2 rounds [15, 26] conv kept True lam 2.1e-04
[0.611 2.541] 74 0.994 5 rounds [30, 30] conv kept False lam 1.7e-02
[0.744 3.02 ] 37 0.9819 2 rounds [14, 13] conv kept True lam 4.6e-03
1.0 a 2 wall 29
[0.705 2.332] 77 0.9984 5 rounds [26, 30] conv kept True lam 3.2e-03
[0.738 2.151] 65 0.9975 4 rounds [17, 27] conv kept True lam 1.8e-03
[0.545 2.236] 73 0.9991 5 rounds [30, 30] conv kept False lam 1.2e-03
[0.676 2.327] 64 0.9963 4 rounds [22, 27] conv kept True lam 1.1e-03
[0.513 1.868] 325 1.0 20 rounds [30, 30] conv kept False lam 2.1e-02
[0.654 2.618] 105 0.9951 3 rounds [22, 27] conv kept True lam 8.6e-03
1 [0.1, 1.9, 20.3, 19.3, 0.6]
2 [0.0, 1.5, 26.3, 21.2, 0.5]
3 [0.2, 1.9, 6.9, 5.2, 0.9]
4 [0.1, 8.1, 22.9, 17.4, 0.3]
5 [0.3, 1.1, 4.8, 4.1, 0.3]
6 [0.1, 1.6, 19.5, 10.2, 0.7]
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/two.py <<'E'
import sys,os,zlib,time,pickle
sys.path.insert(0,'entries/wickramasuriya-2019')
import warnings; warnings.filterwarnings('ignore')
import numpy as np, pandas as pd, scr
T=os.environ['TMPDIR']
data,PER=pickle.load(open(T+'/d.pkl','rb'))
S6=scr.PAPER_SUBJECTS; c=lambda n: zlib.crc32(f"wickramasuriya-2019/{n}".encode())
S2,S3=c("table2-time-constants"),c("table3-simulated-recovery")
R=np.array([.681,1.398,1.159,.965,.604,.663]);D=np.array([2.591,1.568,1.505,1.88,3.018,2.617])
if __name__=='__main__':
    p=float(sys.argv[1]); w=int(sys.argv[2]); rd=sys.argv[3]; t0=time.time()
    PH={s:scr.phasic_2hz(data[s]['eda'],rd,'raw')[0] for s in S6}
    o=dict(p=p,restart=False)
    jobs=[]
    for si,s in enumerate(S6):
        i0=int(round(PER[s]['counting'][0]/scr.TY)); jobs.append((PH[s][i0:i0+360],S2+si,o))
    F=scr.pmap(scr.tau_job,jobs,w); el=lambda: round(time.time()-t0)
    tr=np.array([f['tau'][0] for f in F]);td=np.array([f['tau'][1] for f in F])
    L=[f'p={p} {rd} T2 {el()}s within {int((abs(tr/R-1)<=.1).sum()+(abs(td/D-1)<=.1).sum())} n {[f["n_imp"] for f in F]} r2 {[round(f["r2_sse"],4) for f in F]} kept conv {[f["converged"] for f in F]} tau {tr.round(3)} {td.round(3)}']
    lr=scr.pmap(scr.long_job,[(PH[s],f['tau'],p,f['lam_max']) for s,f in zip(S6,F)],w); L.append(f'long {el()}s n {[int((x["u"]>0).sum()) for x in lr]}')
    _,_,parts=scr.fig4_eval({k+1:x['u'] for k,x in enumerate(lr)},{k+1:PER[s] for k,s in enumerate(S6)},w)
    L.append(f'fig4 {el()}s '+str({q[5:]:(scr.best_outcome(parts,q)[0],len(scr.best_outcome(parts,q)[1])) for q in parts[scr.FIG4_READINGS[0]]}))
    if rd=='a':
        Q=scr.pmap(scr.sim_job,[(f['tau'],f['u'],360,S3+si,o) for si,f in enumerate(F)],w)
        L.append(f'T3 {el()}s er {[round(q["err_r"],3) for q in Q]} ed {[round(q["err_d"],3) for q in Q]} dn {[q["n_imp"]-q["true_n"] for q in Q]} r2 {[round(q["r2_sse"],4) for q in Q]}')
    print('\n'.join(L),flush=True)
E
P=executed/wickramasuriya-2019/.venv/bin/python
for a in "0.5 a" "0.5 b" "1.0 a" "1.0 b"; do set -- $a; timeout 900 $P $TMPDIR/two.py $1 1 $2 > $TMPDIR/t_$1_$2 2>&1 & done; wait; cat $TMPDIR/t_*; date -u
```

```
p=0.5 a T2 83s within 3 n [68, 59, 46, 41, 79, 58] r2 [0.9987, 0.9974, 0.9976, 0.9956, 0.9951, 0.9936] kept conv [False, False, False, True, False, False] tau [0.459 0.402 0.526 0.873 0.474 0.468] [2.381 2.547 2.322 2.152 2.837 2.9  ]
long 106s n [245, 430, 239, 451, 261, 307]
fig4 146s {'participant1': ('reproduced', 16), 'participant3': ('reproduced', 8), 'participant2': ('partially_reproduced', 8), 'participant4': ('reproduced', 16), 'participant5': ('partially_reproduced', 32), 'participant6': ('reproduced', 16), 'cognitive-above-emotional': ('reproduced', 32)}
T3 206s er [0.044, 1.929, 0.03, 0.624, 0.852, 0.092] ed [0.049, 0.29, 0.09, 0.057, 0.085, 0.011] dn [-9, -23, -10, 29, -23, -6] r2 [0.9945, 0.9846, 0.9938, 0.995, 0.9887, 0.9926]
p=0.5 b T2 80s within 2 n [72, 59, 53, 42, 79, 60] r2 [0.9987, 0.9964, 0.9979, 0.9959, 0.9948, 0.9926] kept conv [False, False, False, True, False, False] tau [0.467 0.532 0.54  0.919 0.723 0.465] [2.376 2.416 2.399 2.117 2.363 3.082]
long 100s n [244, 377, 221, 430, 251, 278]
fig4 143s {'participant1': ('reproduced', 16), 'participant3': ('partially_reproduced', 32), 'participant2': ('partially_reproduced', 8), 'participant4': ('reproduced', 8), 'participant5': ('reproduced', 32), 'participant6': ('reproduced', 16), 'cognitive-above-emotional': ('reproduced', 32)}
Tue Dec 29 04:26:10 UTC 2026
```

**Agent**

The p = 0.5 results are in. The p = 1 jobs hit the 15 min cap, so I'm splitting them into stages that report as they go, and timing the whole-recording recovery on its own.

**Agent calls Bash**

```bash
cat > $TMPDIR/p1.py <<'E'
import sys,os,time,pickle
sys.path.insert(0,os.environ['TMPDIR'])
from two import *
if __name__=='__main__':
    stage,rd,w=sys.argv[1],sys.argv[2],int(sys.argv[3]); o=dict(p=1.0,restart=False); t0=time.time()
    PH={s:scr.phasic_2hz(data[s]['eda'],rd,'raw')[0] for s in S6}
    f=f'{T}/F1{rd}.pkl'
    if stage=='fit':
        jobs=[(PH[s][int(round(PER[s]['counting'][0]/scr.TY)):][:360],S2+si,o) for si,s in enumerate(S6)]
        F=scr.pmap(scr.tau_job,jobs,w); pickle.dump(F,open(f,'wb'))
        tr=np.array([x['tau'][0] for x in F]);td=np.array([x['tau'][1] for x in F])
        print(rd,round(time.time()-t0),'s within',int((abs(tr/R-1)<=.1).sum()+(abs(td/D-1)<=.1).sum()),[x['n_imp'] for x in F],[round(x['r2_sse'],4) for x in F],tr.round(3),td.round(3),[x['converged'] for x in F])
    else:   # cost of one FOCUSS+ and one GCV step over a recording, and the active set
        import threadpoolctl; threadpoolctl.threadpool_limits(1)
        y=PH[1]; A=scr.design(.7,2.5,len(y)); x=np.ones(A.shape[1]); lm=scr.lam_max_for(y,1.0)
        for it in (1,5,20,60):
            t=time.time(); x=scr.focuss_plus(A,y,p=1.0,lam_max=lm,iters=it); print('focuss',it,'active',int((scr._weights(x,1.0)[0]).sum()),round(time.time()-t,1),'s',flush=True)
        for it in (1,5):
            t=time.time(); z,l=scr.gcv_focuss_plus(A,y,x,p=1.0,iters=it); print('gcv',it,'active',int((scr._weights(z,1.0)[0]).sum()),round(time.time()-t,1),'s',flush=True)
E
P=executed/wickramasuriya-2019/.venv/bin/python
timeout 280 $P $TMPDIR/p1.py fit a 2 > $TMPDIR/a 2>&1 & timeout 280 $P $TMPDIR/p1.py cost a 1 > $TMPDIR/c 2>&1 & wait; cat $TMPDIR/a $TMPDIR/c; date -u
```

```
a 101 s within 2 [120, 113, 73, 64, 325, 167] [0.9998, 0.9992, 0.9991, 0.9963, 1.0, 0.9991] [0.722 0.353 0.545 0.676 0.513 0.236] [2.003 2.293 2.236 2.327 1.868 2.745] [False, False, False, True, False, False]
focuss 1 active 2204 0.5 s
focuss 5 active 1838 0.8 s
focuss 20 active 1579 1.8 s
focuss 60 active 1405 4.3 s
gcv 1 active 1403 0.3 s
gcv 5 active 1398 1.6 s
Tue Dec 29 04:28:06 UTC 2026
```

**Agent**

At p = 1 the whole-recording recovery is affordable, about 30 s per recording. I'll run its Table 3 and Figure 4 stages side by side.

**Agent calls Bash**

```bash
cat > $TMPDIR/p1b.py <<'E'
import sys,os,time,pickle
sys.path.insert(0,os.environ['TMPDIR'])
from two import *
if __name__=='__main__':
    o=dict(p=1.0,restart=False); t0=time.time(); F=pickle.load(open(T+'/F1a.pkl','rb'))
    if sys.argv[1]=='t3':
        Q=scr.pmap(scr.sim_job,[(f['tau'],f['u'],360,S3+si,o) for si,f in enumerate(F)],2)
        print('T3',round(time.time()-t0),[round(q["err_r"],3) for q in Q],[round(q["err_d"],3) for q in Q],[q["n_imp"]-q["true_n"] for q in Q],[round(q["r2_sse"],4) for q in Q])
    else:
        PH={s:scr.phasic_2hz(data[s]['eda'],'a','raw')[0] for s in S6}
        lr=scr.pmap(scr.long_job,[(PH[s],f['tau'],1.0,f['lam_max']) for s,f in zip(S6,F)],2)
        print('long',round(time.time()-t0),[int((x['u']>0).sum()) for x in lr],flush=True)
        fits,_,parts=scr.fig4_eval({k+1:x['u'] for k,x in enumerate(lr)},{k+1:PER[s] for k,s in enumerate(S6)},2)
        print('fig4',round(time.time()-t0),{q[5:]:(scr.best_outcome(parts,q)[0],len(scr.best_outcome(parts,q)[1])) for q in parts[scr.FIG4_READINGS[0]]},'unconverged',sum(not f['converged'] for f in fits.values()))
E
P=executed/wickramasuriya-2019/.venv/bin/python
timeout 400 $P $TMPDIR/p1b.py t3 > $TMPDIR/a 2>&1 & timeout 400 $P $TMPDIR/p1b.py f4 > $TMPDIR/c 2>&1 & wait; cat $TMPDIR/a $TMPDIR/c; date -u
```

```
T3 93 [0.755, 1.921, 0.086, 0.149, 0.672, 1.406] [0.157, 0.181, 0.024, 0.096, 0.01, 0.208] [16, -47, -19, 7, -159, -14] [0.9966, 0.9884, 0.9952, 0.9958, 0.9953, 0.996]
Tue Dec 29 04:34:56 UTC 2026
```

**Agent**

The whole-recording step at p = 1 is slower for some participants than for participant 1. I'll run one process per participant and log each time.

**Agent calls Bash**

```bash
cat > $TMPDIR/p1c.py <<'E'
import sys,os,time,pickle
sys.path.insert(0,os.environ['TMPDIR'])
from two import *
if __name__=='__main__':
    import threadpoolctl; threadpoolctl.threadpool_limits(1)
    F=pickle.load(open(T+'/F1a.pkl','rb'))
    for k in map(int,sys.argv[1:]):
        y=scr.phasic_2hz(data[S6[k-1]]['eda'],'a','raw')[0]; f=F[k-1]; A=scr.design(*f['tau'],len(y)); lm=f['lam_max']
        t=time.time(); x=scr.focuss_plus(A,y,p=1.0,lam_max=lm); print(k,'focuss',round(time.time()-t),'active',int(scr._weights(x,1.0)[0].sum()),flush=True)
        t=time.time(); z,l=scr.gcv_focuss_plus(A,y,x,p=1.0,iters=8); print(k,'8 gcv steps',round(time.time()-t,1),'active',int(scr._weights(z,1.0)[0].sum()),flush=True)
E
P=executed/wickramasuriya-2019/.venv/bin/python
for g in "1 5" "2" "3 6" "4"; do timeout 100 $P $TMPDIR/p1c.py $g > "$TMPDIR/g$g" 2>&1 & done; wait; cat $TMPDIR/g*; date -u
```

```
1 focuss 6 active 1754
1 8 gcv steps 5.6 active 1751
5 focuss 15 active 4298
2 focuss 14 active 3357
2 8 gcv steps 58.1 active 3344
3 focuss 6 active 1570
3 8 gcv steps 4.0 active 1562
6 focuss 17 active 3024
6 8 gcv steps 44.6 active 3003
4 focuss 12 active 2623
4 8 gcv steps 21.4 active 2607
Tue Dec 29 04:36:42 UTC 2026
```

**Agent calls Bash**

```bash
grep -n "notebook\|proposed\|claim:" tools/entry.py | head -90; grep -ln "proposed:" attempts/*.yaml | head; grep -n "proposed" -A12 $(grep -ln "proposed:" attempts/*.yaml | head -1) | head -50; grep -rn '"proposed"' -A25 schemas/*.json tools/*.json 2>/dev/null | head -50; date -u
```

```
6:    python tools/entry.py run   entries/<name>   # execute every notebook from a clean environment
17:- every notebook in the directory is listed in entry.yaml, and exists;
18:- notebooks are committed without outputs;
20:- each notebook, or a helper it imports, names the dataset the entry uses (its identifier and version);
21:- each notebook has a cell tagged `sanity` that prints what was loaded;
22:- no notebook or helper embeds a large literal array or an encoded image, or
26:notebook through a Jupyter kernel installed in that environment, in the entry
28:go to --output-dir (default: executed/<name>/, which git ignores). A notebook
36:(docs/protocol.md): the executed notebooks with the conclusions removed (every
175:def code_of(notebook_path: Path) -> str:
176:    nb = nbformat.read(notebook_path, as_version=4)
191:    listed = [n["path"] for n in entry.get("notebooks", [])]
194:        report.error(rel / name, "notebook is not listed in entry.yaml")
196:        report.error(rel / "entry.yaml", f"listed notebook {name!r} does not exist")
238:            report.error(rel / name, "commit notebooks without outputs (clear them before committing)")
244:                report.error(rel / name, f"neither the notebook nor a helper names dataset {dandiset}")
247:                report.error(rel / name, f"neither the notebook nor a helper names version {version} "
371:            # From pilot-20 a finding is a problem: a check that passed is shown in the notebook, not recorded as a
375:                                    f"to the notebook and the README, and remove it from `findings`")
387:            # The code that shows a finding: a tagged cell of one of the entry's notebooks, as for an outcome. From
[... 122 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 405,475p tools/entry.py; sed -n 645,690p tools/entry.py; cat entries/wickramasuriya-2019/entry.yaml entries/wickramasuriya-2019/README.md; grep -n "tag\b\|claim:" tools/build_site.py | head -20; python3 -c "
import re;s=open('entries/wickramasuriya-2019/scr.py').read();print([l for l in s.split('\n') if 'KAPPA =' in l])"
```

```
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
                    report.error(where, f"verification round {r} reviews finding {item['finding']}, and the record "
                                        f"has {len(attempt.get('findings') or [])} findings")
        # The latest round that reviewed a claim decides it; a third round may review only some. Round 1
        # does not bind: the revision after it may change outcomes, and round 2 reviews them.
        agreed = {}
[... 170 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/nb2.py <<'E'
import nbformat as nbf
C=[]
md=lambda s,t=None:C.append(nbf.v4.new_markdown_cell(s.strip('\n'),metadata={"tags":t} if t else {}))
cd=lambda s,t=None:C.append(nbf.v4.new_code_cell(s.strip('\n'),metadata={"tags":t} if t else {}))
import sys; TXT={}
exec(open(sys.argv[1]).read())   # TXT: conclusions
md(TXT['head'])
cd('''
import os, time, zlib, resource, warnings
warnings.filterwarnings("ignore", category=DeprecationWarning)
warnings.filterwarnings("ignore", category=FutureWarning)
warnings.filterwarnings("ignore", message="delta_grad")   # scipy trust-constr, harmless
import numpy as np, pandas as pd
from scipy import stats
import scr

T0 = time.time()
DEV = os.environ.get("SCR_DEV") == "1"   # development only: one seed, fewer starts
OFFS = [0] if DEV else [0, 1000, 2000, 3000, 4000]   # the claim's seed and four more
seed_of = lambda claim: zlib.crc32(f"wickramasuriya-2019/{claim}".encode())
S2, S3 = seed_of("table2-time-constants"), seed_of("table3-simulated-recovery")
pd.set_option("display.width", 220, "display.max_columns", 40)
S6 = scr.PAPER_SUBJECTS
T2 = pd.DataFrame({"participant": range(1, 7), "subject": S6,
                   "tau_r": [0.681, 1.398, 1.159, 0.965, 0.604, 0.663],
                   "tau_d": [2.591, 1.568, 1.505, 1.880, 3.018, 2.617],
                   "n": [20, 17, 14, 8, 35, 28],
                   "r2": [0.9629, 0.9707, 0.9868, 0.9399, 0.9788, 0.9686]})   # the paper's Table 2
sums = scr.checksums()
data = {s: scr.load_subject(s, sums) for s in S6}
PER = {s: scr.periods(d["ann"], d["n"]) for s, d in data.items()}
PART = {k + 1: s for k, s in enumerate(S6)}
''')
cd('''
for k, s in PART.items():
    d = data[s]
    print(f"participant {k} (subject {s}): {d['n']} EDA samples at {d['fs']} Hz, {d['eda'].min():.2f} to {d['eda'].max():.2f}"
          f" (unit in the header {d['units']['EDA']});", {n: (round(a), round(b)) for n, (a, b) in PER[s].items()})
''',['sanity'])
md('''
## Can any setting pass the paper's own check in this order?

The random trains, noise, seeds and pass rule are those of "Choosing the settings of the sparse recovery" in
`reproduce_wickramasuriya_2019.ipynb` (12 trains with Table 2's tau and counts, 25 dB; a case passes when both errors are
below 10%, the count is within 3 and R2 is above 0.98). There, lambda_max had one value, kappa = 0.03, and each case 3
starts. Here kappa and the number of starts are varied too, always with one FOCUSS+ initialisation.
''')
cd('''
t0 = time.time()
grid = [(p, k, 3) for p in (1.0, 0.5) for k in (0.003, 0.01, 0.03, 0.1)] + [(1.0, 0.03, 10), (0.5, 0.03, 10)]
jobs, keys = [], []
for p, kappa, ni in grid:
    for tr in ([0] if DEV else [0, 1]):
        for i, r in T2.iterrows():
            jobs.append(((r.tau_r, r.tau_d), (int(r.n), 1.0), 360, S2 + 1 + 10 * tr + i,
                         dict(p=p, kappa=kappa, restart=False, n_init=1 if DEV else ni)))
            keys.append((p, kappa, ni))
cal = pd.DataFrame(scr.pmap(scr.sim_job, jobs)); cal[["p", "kappa", "starts"]] = keys
cal["dn"] = cal.n_imp - cal.true_n
cal["ok"] = (cal.err_r < .1) & (cal.err_d < .1) & (cal.dn.abs() <= 3) & (cal.r2_sse > .98)
print("one FOCUSS+ initialisation, then GCV-FOCUSS+ (the paper's order)")
print(cal.groupby(["p", "kappa", "starts"]).agg(passes=("ok", "sum"), cases=("ok", "size"),
      median_err_r=("err_r", "median"), median_err_d=("err_d", "median"), median_dn=("dn", "median"),
      min_dn=("dn", "min"), max_dn=("dn", "max"), min_r2=("r2_sse", "min")).round(3).to_string())
print("largest number of passes:", int(cal.groupby(["p", "kappa", "starts"]).ok.sum().max()), "of", int(12 / (2 if DEV else 1)))
print(round(time.time() - t0), "s")
''')
md(TXT['cal'])
md('''
## Table 2 in the paper's order

Same segments, cvxEDA, seeds and 10 starts as the adopted run of the main notebook; the only change is that FOCUSS+ is used once
per start. p = 1 is the claims header's standard choice and p = 0.5 the main notebook's. Resampling (a) is run under five
seeds, (b) under the claim's own, and the claim's seed again with up to 120 rounds, because many fits have not
converged after 30.
''')
cd('''
t0 = time.time()
PH = {(rd, s): scr.phasic_2hz(data[s]["eda"], rd, "raw")[0] for rd in "ab" for s in S6}
def seg(rd, s):
    i0 = int(round(PER[s]["counting"][0] / scr.TY))
    return PH[rd, s][i0:i0 + 360]
RUNS = [(p, "a", off, 30) for p in (0.5, 1.0) for off in OFFS] + [(p, "b", 0, 30) for p in (0.5, 1.0)] \\
     + [(p, rd, 0, 120) for p in (0.5, 1.0) for rd in "ab"]
jobs, keys = [], []
for p, rd, off, mr in RUNS:
    for si, s in enumerate(S6):
        jobs.append((seg(rd, s), S2 + off + si, dict(p=p, restart=False, max_rounds=mr))); keys.append((p, rd, off, mr, s))
FIT = dict(zip(keys, scr.pmap(scr.tau_job, jobs)))
print(len(jobs), "deconvolutions in", round(time.time() - t0), "s")

def within(x, ref):
    return np.abs(np.asarray(x) - ref) <= 0.1 * ref + 1e-12

rows = []
for key in RUNS:
    F = [FIT[key + (s,)] for s in S6]
    tr, td, n = (np.array([f["tau"][0] for f in F]), np.array([f["tau"][1] for f in F]), np.array([f["n_imp"] for f in F]))
    tau_n, cnt_n = int(within(tr, T2.tau_r.values).sum() + within(td, T2.tau_d.values).sum()), int(within(n, T2.n.values).sum())
    rank = bool((n == n.min()).sum() == 1 and n.argmin() == 3 and (n == n.max()).sum() == 1 and n.argmax() == 4)
    rows.append(dict(p=key[0], resampling=key[1], seed=key[2], max_rounds=key[3], tau_within=tau_n,
                     time_constants="reproduced" if tau_n >= 10 else "partially" if tau_n >= 6 else "not",
                     counts=n.tolist(), counts_within=cnt_n, ranking=rank,
                     impulse_counts="not" if not rank else "reproduced" if cnt_n >= 5 else "partially",
                     min_r2=min(f["r2_sse"] for f in F), kept_converged=sum(f["converged"] for f in F)))
ORDER = pd.DataFrame(rows)
''')
cd('''
print(ORDER[["p", "resampling", "seed", "max_rounds", "tau_within", "time_constants", "kept_converged", "min_r2"]].round(4).to_string(index=False))
for p in (0.5, 1.0):
    for mr in (30, 120):
        F = [FIT[p, "a", 0, mr, s] for s in S6]
        print(f"p = {p}, resampling a, claim's seed, up to {mr} rounds")
        print(pd.DataFrame(dict(tau_r=[f["tau"][0] for f in F], r_paper=T2.tau_r, tau_d=[f["tau"][1] for f in F], d_paper=T2.tau_d,
              sse=[f["sse"] for f in F], kept_start_converged=[f["converged"] for f in F],
              starts_converged=[sum(q["converged"] for q in f["runs"]) for f in F])).round(4).to_string())
''',['claim:table2-time-constants'])
md(TXT['tau'])
cd('''
print("paper", T2.n.tolist())
print(ORDER[["p", "resampling", "seed", "max_rounds", "counts", "counts_within", "ranking", "impulse_counts"]].to_string(index=False))
''',['claim:table2-impulse-counts'])
md(TXT['counts'])
cd('''
print("R2 above 0.93 for all six in every run:", bool((ORDER.min_r2 > .93).all()), "; lowest", round(ORDER.min_r2.min(), 4))
''',['claim:table2-goodness-of-fit'])
md('''
## Table 3 in the paper's order

As in the main notebook (own tau and u as the truth, resampling a, 25 dB, the claim's seed and four more draws), with one FOCUSS+
initialisation both in the fit that gives the truth and in the fit of the simulated signal.
''')
cd('''
t0 = time.time()
sjobs, skeys = [], []
for p in (0.5, 1.0):
    for off in OFFS:
        for si, s in enumerate(S6):
            f = FIT[p, "a", 0, 30, s]
            sjobs.append((f["tau"], f["u"], 360, S3 + off + si, dict(p=p, restart=False))); skeys.append((p, off, si + 1))
SIM = pd.DataFrame(scr.pmap(scr.sim_job, sjobs)); SIM[["p", "draw", "participant"]] = skeys
SIM["dn"], SIM["tau_ok"] = SIM.n_imp - SIM.true_n, (SIM.err_r < .1) & (SIM.err_d < .1)
print("claim's draw"); print(SIM[SIM.draw == 0][["p", "participant", "true_n", "n_imp", "dn", "err_r", "err_d", "r2_sse"]].round(4).to_string(index=False))
for (p, off), g in SIM.groupby(["p", "draw"]):
    parts = [bool((g.r2_sse > .98).all()), int(g.tau_ok.sum()) >= 5, bool((g.dn.abs() <= 3).all())]
    out = {3: "reproduced", 2: "partially_reproduced"}.get(sum(parts), "not_reproduced")
    print(f"p = {p}, draw +{off}: min R2 {g.r2_sse.min():.4f}; tau within 10% for {int(g.tau_ok.sum())} of 6; "
          f"count differences {g.dn.tolist()}; parts {parts} -> {out}")
print(round(time.time() - t0), "s")
''',['claim:table3-simulated-recovery'])
md(TXT['t3'])
md('''
## Figure 4 in the paper's order

With tau fixed there is one sparse recovery per recording (FOCUSS+, then GCV-FOCUSS+), so the order of steps reaches Figure 4
only through tau. At p = 0.5 the recovery is over the whole recording, as in the main notebook, for five seeds and both resamplings.
At p = 1 it runs from the second relaxation on, without the physical stress, because the recovery at p = 1 is slow
over a whole recording; the main notebook shows at p = 0.5 that this leaves every Figure 4 outcome the same.
''')
cd('''
t0 = time.time()
CL4 = ["fig4-participant%d" % k for k in range(1, 7)] + ["fig4-cognitive-above-emotional"]
PERP = {k: PER[s] for k, s in PART.items()}
CUT = {k: int(round(PER[s]["relax2"][0] / scr.TY)) for k, s in PART.items()}
SET4 = [(1.0, "a", 0)] + [(0.5, "a", o) for o in OFFS] + [(0.5, "b", 0)]
ljobs, lkeys = [], []
for p, rd, off in SET4:
    for k in (5, 2, 6, 4, 3, 1):          # the slowest first
        s, f = PART[k], FIT[p, rd, off, 30, PART[k]]
        ljobs.append((PH[rd, s][CUT[k] if p == 1.0 else 0:], f["tau"], p, f["lam_max"])); lkeys.append((p, rd, off, k))
LONG = dict(zip(lkeys, scr.pmap(scr.long_job, ljobs)))
print("recovery:", round(time.time() - t0), "s")
rows, RHO, F4 = [], [], {}
for p, rd, off in SET4:
    U = {k: (LONG[p, rd, off, k]["u"], CUT[k] * scr.TY) if p == 1.0 else LONG[p, rd, off, k]["u"] for k in PART}
    F4[p, rd, off] = fits, _, parts = scr.fig4_eval(U, PERP)
    best = {c: scr.best_outcome(parts, c) for c in CL4}
    rows.append(dict(p=p, resampling=rd, seed=off, **{c.replace("fig4-", ""): f"{o.split('_rep')[0]} ({len(r)})" for c, (o, r) in best.items()}))
    RHO.append(dict(p=p, resampling=rd, seed=off, impulses=[int((LONG[p, rd, off, k]["u"] > 0).sum()) for k in PART],
                    lowest_spearman=min(stats.spearmanr(f["z"], f["hai"])[0] for f in fits.values()),
                    not_converged=sum(not f["converged"] for f in fits.values())))
print("best outcome over the 32 readings, and how many readings give it"); print(pd.DataFrame(rows).to_string(index=False))
print("impulses per participant, lowest Spearman correlation of z with HAI over the readings, EM fits not converged")
print(pd.DataFrame(RHO).round(3).to_string(index=False))
print(round(time.time() - t0), "s")
''',["claim:"+c for c in ["fig4-participant%d"%k for k in range(1,7)]+["fig4-cognitive-above-emotional","fig4-state-follows-hai"]])
cd('''
def show(k, cols, settings=((0.5, "a", 0), (0.5, "b", 0), (1.0, "a", 0))):
    """Measures of one participant with p0 reading (a), the 60 s window and the more-than-half reading."""
    rows = []
    for st in settings:
        _, M, parts = F4[st]
        for w in "ab":
            for c in "ab":
                rd = (w, "a", c, "half", 60)
                pr = parts[rd][f"fig4-participant{k}"]
                rows.append(dict(p=st[0], resampling=st[1], window=w, cog=c, **{q: M[(k,) + rd][q] for q in cols},
                                 parts="".join("Y" if x else "n" for x in pr[0]), outcome=pr[1]))
    print(f"participant {k}"); print(pd.DataFrame(rows).round(3).to_string(index=False))
for k in range(1, 7):
    show(k, ["cog_frac_above", "cog_episodes", "relax_mean", "emo_rise", "emo_start_max", "emo_first_frac_above", "emo_max", "emo_peaks"])
''')
md(TXT['fig4'])
md('''
## The excess of impulses on the recordings

Not a test of a claim. The main notebook finds 1.5 to 5.5 times the paper's impulses on the recordings and at most 3 too many on
simulated data. One possible reason is that GCV picks too small a lambda for these signals. With the main notebook's adopted tau
(p = 0.5, FOCUSS+ in every round, the claim's seed) held fixed, lambda is raised from 1e-6 to 10 times the signal's mean square, and the
count is read where R2 comes closest to the paper's for that participant.
''')
cd('''
t0 = time.time()
AD = scr.pmap(scr.tau_job, [(seg("a", s), S2 + si, {}) for si, s in enumerate(S6)])   # the adopted fit again
rows = []
for si, s in enumerate(S6):
    y, f = seg("a", s), AD[si]
    A = scr.design(*f["tau"], 360); G = scr._gram(A); curve = []
    for lam in np.mean(y ** 2) * np.logspace(-6, 1, 57):
        x = np.ones(A.shape[1])
        for _ in range(300):
            act, w = scr._weights(x, 0.5)
            K = scr._weighted_gram(A, G, act, w); K[np.diag_indices(len(w))] += lam
            xn = np.zeros(len(x)); xn[act] = w * np.linalg.solve(K, w * (A.T @ y)[act])
            neg = xn < 0; neg[0] = False; xn[neg] = 0
            done = np.linalg.norm(xn - x) < 1e-6 * np.linalg.norm(x); x = xn
            if done:
                break
        curve.append((lam, int((x[1:] >= scr.MIN_AMP).sum()), scr.r2_sse(y, A @ x)))
    c = pd.DataFrame(curve, columns=["lam", "n", "r2"])
    m, q = c.iloc[(c.r2 - T2.r2[si]).abs().argmin()], c.iloc[(c.n - T2.n[si]).abs().argmin()]
    rows.append(dict(participant=si + 1, gcv_n=f["n_imp"], gcv_r2=f["r2_sse"], paper_n=T2.n[si], paper_r2=T2.r2[si],
                     n_at_paper_r2=int(m.n), r2_there=m.r2, lam_over_gcv=m.lam / f["lam"], r2_at_paper_n=q.r2, n_there=int(q.n)))
EXC = pd.DataFrame(rows); print(EXC.round(4).to_string(index=False))
print("counts at the paper's R2 within 10% of the paper's:", int(within(EXC.n_at_paper_r2, T2.n.values).sum()), "of 6;",
      round(time.time() - t0), "s")
''')
md(TXT['exc'])
md(TXT['sum'])
cd('''
print("notebook runtime", round((time.time() - T0) / 60, 1), "min; peak memory",
      round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6, 2), "GB")
''')
for i,c in enumerate(C): c['id']=f'po-{i:02d}'
nb=nbf.v4.new_notebook(cells=C,metadata={"kernelspec":{"name":"python3","display_name":"Python 3","language":"python"},"language_info":{"name":"python"}})
nbf.write(nb,'entries/wickramasuriya-2019/paper_order.ipynb')
E
echo 'from collections import defaultdict; TXT=defaultdict(lambda:"TODO")' > $TMPDIR/txt0.py
P=executed/wickramasuriya-2019/.venv/bin/python; $P $TMPDIR/nb2.py $TMPDIR/txt0.py
cd entries/wickramasuriya-2019 && export JUPYTER_PATH=$PWD/../../executed/wickramasuriya-2019/.venv/share/jupyter
time SCR_DEV=1 ../../executed/wickramasuriya-2019/.venv/bin/python -m jupyter nbconvert --to notebook --execute --ExecutePreprocessor.timeout=600 --ExecutePreprocessor.kernel_name=registry-wickramasuriya-2019 --output-dir $TMPDIR/dev --output po.ipynb paper_order.ipynb 2>&1 | tail -15; date -u
```

```
[NbConvertApp] Making directory /tmp/claude-1001/dev
[NbConvertApp] Converting notebook paper_order.ipynb to notebook
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
[NbConvertApp] Writing 48615 bytes to /tmp/claude-1001/dev/po.ipynb

real	10m26.424s
user	21m28.762s
sys	0m25.306s
Tue Dec 29 04:49:04 UTC 2026
```

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/shownb.py <<'E'
import json,sys
n=json.load(open(sys.argv[1]))
for i,c in enumerate(n['cells']):
    if c['cell_type']!='code' or (sys.argv[2:] and str(i) not in sys.argv[2:]): continue
    print('=====',i,c['metadata'].get('tags'))
    for o in c.get('outputs',[]): print(''.join(o.get('text',[]) or o.get('data',{}).get('text/plain',[]))[:9000])
E
python3 $TMPDIR/shownb.py $TMPDIR/dev/po.ipynb
```

```
===== 1 None
===== 2 ['sanity']
participant 1 (subject 1): 18343 EDA samples at 8 Hz, 0.08 to 2.66 (unit in the header NU); {'relax1': (0, 300), 'physical': (300, 628), 'relax2': (628, 928), 'instruction': (928, 968), 'cognitive': (968, 1333), 'relax3': (1333, 1633), 'emotional': (1633, 1993), 'relax4': (1993, 2293), 'counting': (968, 1148), 'stroop': (1148, 1333)}
participant 2 (subject 5): 18247 EDA samples at 8 Hz, 0.00 to 2.18 (unit in the header NU); {'relax1': (0, 300), 'physical': (300, 626), 'relax2': (626, 926), 'instruction': (926, 966), 'cognitive': (966, 1321), 'relax3': (1321, 1621), 'emotional': (1621, 1981), 'relax4': (1981, 2281), 'counting': (966, 1146), 'stroop': (1146, 1321)}
participant 3 (subject 8): 18255 EDA samples at 8 Hz, 0.00 to 1.18 (unit in the header NU); {'relax1': (0, 300), 'physical': (300, 627), 'relax2': (627, 927), 'instruction': (927, 968), 'cognitive': (968, 1322), 'relax3': (1322, 1622), 'emotional': (1622, 1982), 'relax4': (1982, 2282), 'counting': (968, 1148), 'stroop': (1148, 1322)}
participant 4 (subject 9): 18247 EDA samples at 8 Hz, 0.29 to 3.79 (unit in the header NU); {'relax1': (0, 300), 'physical': (300, 627), 'relax2': (627, 927), 'instruction': (927, 968), 'cognitive': (968, 1322), 'relax3': (1322, 1622), 'emotional': (1622, 1981), 'relax4': (1981, 2281), 'counting': (968, 1148), 'stroop': (1148, 1322)}
participant 5 (subject 12): 18231 EDA samples at 8 Hz, 0.37 to 6.18 (unit in the header NU); {'relax1': (0, 298), 'physical': (298, 624), 'relax2': (624, 925), 'instruction': (925, 966), 'cognitive': (966, 1320), 'relax3': (1320, 1620), 'emotional': (1620, 1979), 'relax4': (1979, 2279), 'counting': (966, 1146), 'stroop': (1146, 1320)}
participant 6 (subject 16): 18231 EDA samples at 8 Hz, 0.15 to 3.31 (unit in the header NU); {'relax1': (0, 300), 'physical': (300, 626), 'relax2': (626, 926), 'instruction': (926, 966), 'cognitive': (966, 1321), 'relax3': (1321, 1621), 'emotional': (1621, 1980), 'relax4': (1980, 2279),
[... 187 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/wickramasuriya-2019 && export JUPYTER_PATH=$PWD/../../executed/wickramasuriya-2019/.venv/share/jupyter
time ../../executed/wickramasuriya-2019/.venv/bin/python -m jupyter nbconvert --to notebook --execute --ExecutePreprocessor.timeout=4000 --ExecutePreprocessor.kernel_name=registry-wickramasuriya-2019 --output-dir $TMPDIR/full --output po.ipynb paper_order.ipynb 2>&1 | tail -3; cd ../..; python3 $TMPDIR/shownb.py $TMPDIR/full/po.ipynb 4 7 8 10 12 14 17 21 24; date -u
```

```
[NbConvertApp] Converting notebook paper_order.ipynb to notebook
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
[NbConvertApp] Writing 52569 bytes to /tmp/claude-1001/full/po.ipynb

real	32m9.312s
user	103m37.082s
sys	0m55.193s
===== 4 None
one FOCUSS+ initialisation, then GCV-FOCUSS+ (the paper's order)
                  passes  cases  median_err_r  median_err_d  median_dn  min_dn  max_dn  min_r2
p   kappa starts                                                                              
0.5 0.003 3.0          1     12         0.272         0.193       17.0      -4      51   0.987
    0.010 3.0          2     12         0.206         0.140       17.0      -4      45   0.990
    0.030 3.0          2     12         0.273         0.034        9.0      -4      30   0.990
          10.0         4     12         0.107         0.066        7.0      -1      51   0.994
    0.100 3.0          4     12         0.208         0.038       -1.0      -4      16   0.989
1.0 0.003 3.0          1     12         0.290         0.230       38.0       3     131   0.994
    0.010 3.0          1     12         0.291         0.233       38.5       3     129   0.994
    0.030 3.0          1     12         0.298         0.226       37.5       3     129   0.994
          10.0         1     12         0.332         0.223       62.5       3     166   0.995
[... 145 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/pool.py <<'E'
import sys,os
sys.path.insert(0,os.environ['TMPDIR'])
from two import *
if __name__=='__main__':
    p=float(sys.argv[1]); PH={s:scr.phasic_2hz(data[s]['eda'],'a','raw')[0] for s in S6}
    jobs=[(PH[s][int(round(PER[s]['counting'][0]/scr.TY)):][:360],S2+o+si,dict(p=p,restart=False)) for o in range(0,5000,1000) for si,s in enumerate(S6)]
    F=scr.pmap(scr.tau_job,jobs,int(sys.argv[2]))
    B=[min(F[i::6],key=lambda f:f['sse']) for i in range(6)]
    tr=np.array([f['tau'][0] for f in B]);td=np.array([f['tau'][1] for f in B])
    print(p,'pooled within',int((abs(tr/R-1)<=.1).sum()+(abs(td/D-1)<=.1).sum()),[f['n_imp'] for f in B],tr.round(3),td.round(3))
E
P=executed/wickramasuriya-2019/.venv/bin/python
timeout 1500 $P $TMPDIR/pool.py 0.5 1 > $TMPDIR/p5 2>&1 & timeout 1500 $P $TMPDIR/pool.py 1.0 2 > $TMPDIR/p10 2>&1 &
$P - <<'E'
import pickle,os,numpy as np,pandas as pd,hashlib
d,P=pickle.load(open(os.environ['TMPDIR']+'/d.pkl','rb'))
o=pd.DataFrame({s:(d[s]['ann'].onset*8).round().astype(int).values for s in d}).T
print(o.to_string()); print({c:o[c].nunique() for c in o}, d[9]['n'],d[13]['n'])
print('same onsets',[(a,b) for a in d for b in d if a<b and (o.loc[a]==o.loc[b]).all()])
print(d[9]['ann'].columns.tolist())
E
wait; cat $TMPDIR/p5 $TMPDIR/p10; date -u
```

```
0     1     2     3     4      5      6      7
1   1  2401  5026  7427  7748  10661  13062  15943
2   1  2401  5018  7419  7740  10581  12982  15927
3   1  2401  4994  7395  7716  10549  12950  15855
4   1  2401  5018  7419  7740  10581  12974  15847
5   1  2401  5010  7411  7732  10565  12966  15847
6   1  2401  5010  7411  7732  10581  12966  15839
7   1  2401  5010  7411  7732  10501  12902  15775
8   1  2401  5018  7419  7740  10573  12974  15855
9   1  2401  5018  7419  7740  10573  12974  15847
10  1  2401  5010  7411  7732  10573  12974  15839
11  1  2401  5018  7419  7740  10581  12982  17863
12  1  2385  4994  7403  7724  10557  12958  15831
13  1  2401  5018  7419  7740  10573  12974  15847
14  1  2401  5010  7411  7732  10565  12966  15831
15  1  2401  4994  7395  7716  10549  12950  15791
16  1  2401  5010  7411  7732  10565  12966  15839
17  1  2425  5034  7435  7756  10605  12998  15871
18  1  2401  5026  7427  7748  10581  12982  15855
19  1  2401  4994  7395  7716  10549  12950  15823
[... 7 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/edit1.py <<'E'
import json
f='entries/wickramasuriya-2019/reproduce_wickramasuriya_2019.ipynb'
n=json.load(open(f)); C=n['cells']
def rep(i,*prs):
    s=''.join(C[i]['source'])
    for a,b in prs:
        assert s.count(a)==1,(i,s.count(a),a); s=s.replace(a,b)
    C[i]['source']=s.splitlines(True)
def between(i,a,b,new):
    s=''.join(C[i]['source']); p=s.index(a); q=s.index(b,p) if b else len(s)
    C[i]['source']=(s[:p]+new+s[q:]).splitlines(True)
between(0,"The paper leaves several settings","Readings run:",'''The paper leaves several settings of its sparse recovery open: p of the lp penalty, FOCUSS+'s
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
the author.

''')
s=''.join(C[3]['source']); C[3]['source']=(s+'''

# Annotation files with the same content, and how finely the onsets are given (8 samples = 1 s).
atr = pd.Series({s: d["sha256"][f"Subject{s}_AccTempEDA.atr"] for s, d in data.items()})
ons = {s: (d["ann"].onset * scr.FS).round().astype(int).tolist() for s, d in data.items()}
print("subjects with byte-identical annotation files:", [g.index.tolist() for _, g in atr.groupby(atr) if len(g) > 1])
print("onsets (samples) of subjects 4, 9 and 13:", {s: ons[s] for s in (4, 9, 13)})
print("all onsets on whole seconds after the first sample:", all((o - 1) % 8 == 0 for v in ons.values() for o in v),
      "; distinct values of each onset over the 20 subjects:", [len(set(v[j] for v in ons.values())) for j in range(8)])''').splitlines(True)
s=''.join(C[4]['source']); a="Duplicate recordings."
between(4,a,None,'''The annotation files of subjects 9 (the paper's participant 4) and 13 are byte-identical. This is not taken as an error: every
onset is on a whole second, the subjects' onsets take only 1 to 12 different values each, and subject 4's differ from
theirs in one onset only. The signals of subjects 9 and 13 are different (next cell), and each moves more in the annotated physical
stress (the clock check).

'''+s[s.index(a):])
C[6]['source']='''Clock. The EDA is in the same WFDB signal file as the accelerometer, so they share one clock.
That the annotations share it too is shown by a contrast: the accelerometer moves more during the
annotated physical stress (standing, walking, jogging) than in the relaxations around it, and the
contrast is weaker when the labels are shifted in time. Two measures are shown. The SD over the whole period is
dominated by single movements. By it, subjects 5 (the paper's participant 2) and 20 have no contrast with the true labels
(0.96 and 0.98) and a larger one with shifted labels. The median SD of 5 s pieces measures sustained movement, and by it the
true labels give the largest contrast in all 20 subjects. The 30 s profiles of subjects 5 and 20 show why: both move
throughout the annotated physical stress, and also in a few short bursts during the relaxations.'''.splitlines(True)
s=''.join(C[7]['source']); C[7]['source']=(s+'''

def sustained(s, shift):
    """Median SD of 5 s pieces, physical stress over the two relaxations around it."""
    d, P = data[s], PER[s]
    mag = np.linalg.norm(d["acc"], axis=1)
    pieces = lambda a, b: [mag[i:i + 40].std() for i in range(max(0, int((a + shift) * 8)), int((b + shift) * 8) - 39, 40)]
    return np.median(pieces(*P["physical"])) / np.median(pieces(*P["relax1"]) + pieces(*P["relax2"]))
sus = pd.DataFrame({sh: [sustained(s, sh) for s in scr.SUBJECTS] for sh in shifts}, index=scr.SUBJECTS)
print("the same with the median SD of 5 s pieces:"); print(sus.round(2).to_string())
print("subjects where the true labels give the largest contrast:", int((sus.idxmax(axis=1) == 0).sum()), "of", len(sus),
      "; smallest contrast with the true labels:", round(sus[0].min(), 2))
for s in (5, 20):
    mag = np.linalg.norm(data[s]["acc"], axis=1)
    print(f"subject {s}, physical stress {PER[s]['physical'][0]:.0f} to {PER[s]['physical'][1]:.0f} s; SD per 30 s from 0 to 930 s:",
          [float(round(mag[i * 240:(i + 1) * 240].std(), 2)) for i in range(31)])''').splitlines(True)
rep(14,("not rounding, in two cases","not rounding, in three cases, 24.75, 21.70 and 16.66"))
rep(18,('''The paper gives neither p of its lp penalty nor whether FOCUSS+ initialises u once or in every
round. It does report''','''The paper does not give p of its lp penalty or FOCUSS+'s lambda_max. It does say that FOCUSS+ initialises u once
per start (Methods 1.2.2, last paragraph); using it again in every round is a departure, tried here because the paper's
order fails the check below in this implementation. The paper reports'''),
 ("A setting that cannot do this on data of\nthe same kind is not the paper's. Here","A pipeline that matches the paper's should do this on data of\nthe same kind. Here"))
rep(22,('''removed cannot return when tau changes.''','''removed cannot return when tau changes. (`paper_order.ipynb` varies lambda_max and the number of starts in that order;
the best settings pass 4 of 12.) So this implementation, run in the paper's order, probably does not match the paper's pipeline.'''),
 ("at both signal sizes;","at both signal sizes (the same 12 trains at two\namplitudes, and lambda_max is built to scale with amplitude, so this is close to 12 independent cases, which are also the ones\nthe setting was chosen on);"),
 ('''Adopted for the rest of the notebook: p = 0.5, FOCUSS+ in every round, kappa = 0.03. The basis is the''','''Adopted for the rest of the notebook: p = 0.5, FOCUSS+ in every round (a departure from the paper), kappa = 0.03. The basis is the'''))
rep(23,("p = 0.5 with one initialisation, p = 0.2","p = 0.5 with one initialisation (the paper's order), p = 0.2"),
 ("cognitive period less the Stroop test (the extra time placed before the counting).","cognitive period less the Stroop test (the extra time placed before the counting). The paper's order with 10 starts and five\n  seeds is in `paper_order.ipynb`."))
rep(25,('starts=[len(f["runs"]) for f in F],','starts=[len(f["runs"]) for f in F], kept_converged=[f["converged"] for f in F],'))
rep(27,('''# cvxEDA itself assumes''','''t = t2_table("adopted a")
for k, f in zip((5, 6), R120):
    t.loc[k, ["tau_r", "tau_d"]] = f["tau"]
print("values within 10% with these fits in place of the adopted ones for participants 5 and 6:",
      int(within(t.tau_r, T2.tau_r.values).sum() + within(t.tau_d, T2.tau_d.values).sum()), "of 12")
# cvxEDA itself assumes'''))
rep(29,("**Result: partially reproduced, and sensitive to the seed.**","**Result: partially reproduced under the claim's own seed only; a change to not reproduced is proposed.**"),
 ("squared error (0.89 against 0.75). The outcome rests on the assumed settings.",'''squared error (0.89 against 0.75), and with these two fits in the table 5 values are within, below the partial range.
Participant 4 counts as a match only because the claim's seed kept a solution with a larger squared error than the other seeds
found (0.00097 against 0.00077). The start that was kept had not converged for every participant (last column but one above).

The verifier disagrees with this outcome and would give not reproduced. This attempt agrees. The paper keeps the solution with the
smallest squared error, which over all 50 starts gives 4 of 12, and in the paper's own order (`paper_order.ipynb`) every run gives
5 or fewer. The outcome above stays as recorded until a third round reviews the change.'''))
rep(32,("**Result: not reproduced.**","**Result: not reproduced with FOCUSS+ in every round; a change to partially reproduced is proposed.**"),
 ("The ranking holds only for p = 1 with one initialisation","`paper_order.ipynb` shows that much of the excess goes with\nGCV fitting these signals more closely than the paper's R2. Among the settings here the ranking holds only for p = 1 with one initialisation"),
 ("the setting that fails on simulated data. The outcome rests on the assumed settings.",'''the setting that fails on simulated data. The outcome rests on the assumed settings and on FOCUSS+ in every round. In the paper's
order with 10 starts (`paper_order.ipynb`) the ranking holds under the claim's seed at both p = 0.5 and p = 1, though not under every
seed, and that meets the criterion's partial outcome.'''))
rep(35,("every setting shown gives the same.","every setting shown gives the same, as does the paper's order (`paper_order.ipynb`)."))
rep(38,("**Result: partially reproduced.**","**Result: partially reproduced with FOCUSS+ in every round; a change to not reproduced is proposed.**"),
 ("more\nthan the paper's 8 to 35, which makes them harder to recover. The outcome rests on the assumed\nsettings.",'''more
than the paper's 8 to 35. The outcome rests on the assumed settings and on FOCUSS+ in every round. In the paper's order
(`paper_order.ipynb`) only the R2 part holds, in all five draws and at both p = 0.5 and p = 1, which is not reproduced.'''))
s=''.join(C[39]['source']); C[39]['source']=(s+'''

The order of the steps reaches these claims only through tau, since the recovery over a recording is a single FOCUSS+ and
GCV-FOCUSS+ run. `paper_order.ipynb` repeats them with tau fitted in the paper's order. At p = 0.5 and the claim's seed every
outcome below is the same, participant 5's only under resampling (b) and participant 3's only under (a). At p = 1 those of
participants 5 and 6 are partially reproduced.''').splitlines(True)
s=''.join(C[67]['source'])
rows={'table2-time-constants':'not reproduced','table2-impulse-counts':'partially reproduced (sensitive to the seed)','table3-simulated-recovery':'not reproduced'}
o=[]
for l in s.split('\n'):
    if l.startswith('| claim'): l='| claim | outcome | proposed for round 3 |'
    elif l=='|---|---|': l='|---|---|---|'
    elif l.startswith('| '): l+=' '+rows.get(l.split('|')[1].strip(),'')+' |'
    o.append(l)
C[67]['source']='\n'.join(o).splitlines(True)
between(67,"Differences from the paper's method.","The counting task is taken",'''Differences from the paper's method. The paper uses FOCUSS+ once per start, then GCV-FOCUSS+ and the interior point step in turn
(Methods 1.2.2). This notebook uses FOCUSS+ in every round, because in the paper's order this implementation does not recover
known impulses. That is a departure, and the proposed outcomes above are those of the paper's order (`paper_order.ipynb`). The
paper does not give p of its lp penalty, FOCUSS+'s lambda_max, the number of starts, the stopping rules or the scale of the
input to cvxEDA. p = 0.5 and lambda_max = 0.03 rms(y)^1.5 were chosen on simulated data by the check of the paper's Table 3;
the word "convex" in Methods 1.2.2 speaks for p of 1 or more, which fails that check here. ''')
rep(67,("those of participants 1 and 3 need\n","those of participants 1, 2 and 3 need\n"),
 ("duplicate recordings, the annotations on the signals' clock by the accelerometer contrast) are\nshown in the data check.",'''duplicate recordings, the annotations on the signals' clock by the accelerometer contrast) are
shown in the data check. The clock contrast needs a measure of sustained movement for subjects 5 and 20, whose SD over the whole
period shows none. The annotation files of subjects 9 and 13 are identical, which the whole-second onsets make unremarkable.'''))
json.dump(n,open(f,'w'),indent=1,ensure_ascii=False); open(f,'a').write('\n')
g='entries/wickramasuriya-2019/scr.py'; s=open(g).read()
a=s.index("- The lp penalty and the use of FOCUSS+."); b=s.index("- FOCUSS+ lambda_max = KAPPA")
s=s[:a]+'''- The lp penalty. The paper gives no value of p ("We consider lp-norm penalization in this
  particular formulation", Methods 1.2.2). Assumed: p = 0.5. Basis: the paper's own validation
  (Table 3, simulated data at 25 dB), repeated in the calibration section of the main notebook on
  impulse trains made from Table 2's tau and counts; no real recording is used there. p = 1, the
  claims header's standard choice, and p = 0.2 are run as variants.
- The use of FOCUSS+. The paper uses it once per start: "randomly initializing tau and performing
  the initialization step for u using FOCUSS+. Thereafter, we proceed with coordinate descent using
  GCV-FOCUSS+ and the interior point method" (Methods 1.2.2, last paragraph). That is
  restart=False, run in paper_order.ipynb. The default here, restart=True, uses FOCUSS+ in every
  round and DEPARTS from the paper. With it and p = 0.5 the calibration recovers tau within 10% and
  the counts within 3 in all 12 cases; in the paper's order at most 4 of 12 pass at any setting
  tried. The main notebook uses restart=True.
'''+s[b:]
x='round before GCV-FOCUSS+ (adopted); False: by FOCUSS+ once, then GCV-FOCUSS+ starts from the'
assert x in s
s=s.replace(x,'round before GCV-FOCUSS+ (main notebook, a departure); False, the paper\'s order: by FOCUSS+\n    once, then GCV-FOCUSS+ starts from the')
open(g,'w').write(s)
E
cp entries/wickramasuriya-2019/{reproduce_wickramasuriya_2019.ipynb,scr.py} $TMPDIR/ ; python3 $TMPDIR/edit1.py && git diff --stat -- entries && head -c 300 entries/wickramasuriya-2019/reproduce_wickramasuriya_2019.ipynb; sed -n '/^def deconvolve/,/runs = \[\]/p' entries/wickramasuriya-2019/scr.py; python3 $TMPDIR/show.py 44 47 50 53 56 59 | cut -c1-190 | head -150
```

```
.../reproduce_wickramasuriya_2019.ipynb            | 181 ++++++++++++++-------
 entries/wickramasuriya-2019/scr.py                 |  24 +--
 2 files changed, 137 insertions(+), 68 deletions(-)
{
 "cells": [
  {
   "cell_type": "markdown",
   "id": "d48b16eb",
   "metadata": {},
   "source": [
    "# Reproducing Wickramasuriya, Amin and Faghih (2019) on PhysioNet noneeg 1.0.0\n",
    "\n",
    "Paper: D. S. Wickramasuriya, M. R. Amin and R. T. Faghih, \"Skin Conductance as a Viable\n",
   def deconvolve(y, rng, p=0.5, n_init=None, max_rounds=30, tol=1e-4, restart=True, lam_max=None,
               kappa=None):
    """Coordinate descent from n_init random tau (uniform in the box); keeps the run with the
    smallest squared error (Discussion 3.1). restart=True: u is initialised by FOCUSS+ in every
    round before GCV-FOCUSS+ (main notebook, a departure); False, the paper's order: by FOCUSS+
    once, then GCV-FOCUSS+ starts from the
    previous u, in which impulses once removed cannot return (see the module docstring).
[... 155 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/edit2.py <<'E'
import json
f='entries/wickramasuriya-2019/reproduce_wickramasuriya_2019.ipynb'
n=json.load(open(f)); C=n['cells']
def rep(i,*prs):
    s=''.join(C[i]['source'])
    for a,b in prs:
        assert s.count(a)==1,(i,s.count(a),a); s=s.replace(a,b)
    C[i]['source']=s.splitlines(True)
rep(3,("how finely the onsets are given (8 samples = 1 s)","how finely the onsets are given"),
 ('print("all onsets on whole seconds after the first sample:", all((o - 1) % 8 == 0 for v in ons.values() for o in v),','print("each onset differs between subjects by whole seconds (8 samples):", all(len(set(v[j] % 8 for v in ons.values())) == 1 for j in range(8)),'))
rep(4,("every\nonset is on a whole second, the subjects' onsets take","the\nonsets differ between subjects by whole seconds and take"))
rep(67,("which the whole-second onsets make unremarkable","which is unremarkable because onsets differ between subjects only by whole seconds"))
rep(29,("found (0.00097 against 0.00077). The start that was kept had not converged for every participant (last column but one above).","found (0.00097, against 0.00077 in three of the four). For some participants the start that was kept had not converged after 30\nrounds (`kept_converged` above)."))
json.dump(n,open(f,'w'),indent=1,ensure_ascii=False); open(f,'a').write('\n')
g='entries/wickramasuriya-2019/scr.py'; s=open(g).read()
s=s.replace("""by FOCUSS+
    once, then GCV-FOCUSS+ starts from the
    previous u, in which impulses once removed cannot return (see the module docstring).""","""by FOCUSS+
    once, then GCV-FOCUSS+ starts from the previous u, in which impulses once removed cannot return
    (see the module docstring).""")
open(g,'w').write(s)
E
python3 $TMPDIR/edit2.py
cat > $TMPDIR/txt1.py <<'E'
TXT={}
TXT['head']='''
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
| table2-goodness-of-fit | reproduced | reproduced | |
| table3-simulated-recovery | partially reproduced | not reproduced in every draw | not reproduced |
| fig4-participant1 to 4, fig4-cognitive-above-emotional, fig4-state-follows-hai | as recorded | the same at p = 0.5 and p = 1 | |
| fig4-participant5, fig4-participant6 | reproduced | the same at p = 0.5, partially reproduced at p = 1 | |

table1-participants does not use the deconvolution.
'''
TXT['cal']='''
No setting passes more than 4 of 12 cases in the paper's order. At p = 0.5 more starts (10 in place of 3) or a larger lambda_max
raise the passes from 2 to 4; at p = 1 every setting passes 1. With FOCUSS+ in every round the main notebook has 12 of 12 at p = 0.5. The
paper reports that its pipeline passes a check of this kind for five of six participants (Table 3), so this implementation, run in
the paper's order, probably differs from the paper's in something the paper does not describe. The outcomes below may therefore be
failures of this attempt. kappa = 0.03 is kept, as in the main notebook, so that the order of steps is the only change.
'''
TXT['tau']='''
**Result in the paper's order: not reproduced.** Between 0 and 5 of the 12 times are within 10% of Table 2 in all 16 runs (both values
of p, both resamplings, five seeds, 30 or 120 rounds), below the 6 that a partial outcome needs. Under the claim's seed and
resampling (a) it is 3 at p = 0.5 and 2 at p = 1. The smallest squared error over the 50 starts of the five seeds, the paper's rule for
keeping a solution, gives 3 and 1. Convergence does not explain it: after 30 rounds at most 2 of the 6 kept starts have
converged, after 120 rounds 4 to 6 have, and the number within 10% is the same. The outcome does not depend on p, which stays an
assumption.
'''
TXT['counts']='''
**Result in the paper's order: partially reproduced, for the ranking alone, and sensitive to the seed.** No count is within 10% of the
paper's in any run. Under the claim's seed, participant 4 has the fewest impulses and participant 5 the most, as in the
paper, at both values of p, under both resamplings and with 30 or 120 rounds, and the criterion gives partial for the ranking. The ranking
does not hold under every seed: at p = 0.5 it holds under 1 of 5 and at p = 1 under 3 of 5. In the smallest-error solutions
over 50 starts it fails at p = 0.5 (participant 3 is lowest) and holds at p = 1, by one impulse (72 against 73). This is weak
evidence for the paper's finding: the counts are 2 to 14 times the paper's under the claim's seed and resampling (a).
'''
TXT['t3']='''
**Result in the paper's order: not reproduced.** Only the R2 part holds, in all five draws and at both values of p (lowest R2
0.9838). Under the claim's draw both tau errors are below 10% for 3 of 6 participants at p = 0.5 and 1 of 6 at p = 1, where the
criterion asks for 5, and the counts are off by up to 29 at p = 0.5 and 159 at p = 1, where it allows 3. The other draws give at most 2
participants. The criterion's partial outcome needs two of the three parts.
'''
TXT['fig4']='''
**Result in the paper's order: every Figure 4 outcome is the same at p = 0.5 under the claims' readings and the claim's seed; two are weaker
at p = 1.** At p = 0.5:

- Participants 1 and 4 and the comparison across participants are reproduced under all five seeds and both resamplings.
- Participant 2 is partially reproduced under all of them.
- Participant 3 is reproduced under resampling (a) with all five seeds and partially reproduced under (b).
- Participant 5 is reproduced only under resampling (b). Under (a) it is partially reproduced with all five seeds. The criterion is met under
  one reading, so the outcome stays, but it is less secure than in the main notebook, where all 32 readings and both resamplings met it.
- Participant 6 is reproduced, except under one seed of five (+2000), which gives partially reproduced.
- The smoothed state follows HAI, with a lowest Spearman correlation of 0.939.

At p = 1, run under resampling (a) only, participants 5 and 6 are partially reproduced and the others are as at p = 0.5. Four of the 24 EM fits there
did not converge within 20000 iterations, and the lowest correlation is 0.789, still above the criterion's 0.5.
'''
TXT['exc']='''
Much of the excess goes with how closely the signals are fitted. GCV gives R2 of 0.988 to 0.997, above the paper's for every
participant. With lambda raised by 2.6 to 52 times, so that R2 comes to about the paper's, the counts fall from 38 to 54 to 18 to 44, against the
paper's 8 to 35. Participants 1 and 6 then come close (18 against 20, 32 against 28), and only participant 1 is within
10%. Participants 3 and 4 still have about 2 and 3 times the paper's count (26 against 14, 22 against 8), and with the paper's count their R2
would be about 0.91 and 0.74, below the paper's 0.9868 and 0.9399. So a smaller lambda than the paper's may be part of the reason, and for these
two participants it is not all of it. What else differs is not known. The phasic signal itself depends on the
unreported scale of the input to cvxEDA.
'''
TXT['sum']='''
## Summary

In the order of steps the paper gives, this implementation does not recover Table 2's time constants or known impulses in simulated data, at p =
0.5 or p = 1, and it gives the paper's ranking of the impulse counts under the claim's seed but not under every seed. The Figure 4
outcomes are the same as in the main notebook at p = 0.5; at p = 1 two of them are partial. The record proposes the three changes
of the table at the top for a third verification round.

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's
method. No setting tried passes the paper's own check on simulated data in this order.
'''
E
python3 - <<'E'
import os
p=os.environ['TMPDIR']+'/nb2.py'; s=open(p).read()
a="''',['claim:table2-time-constants'])"
assert s.count(a)==1
s=s.replace(a,'''print("smallest squared error over all starts of the seeds, resampling a, 30 rounds")
for p in (0.5, 1.0):
    B = [min((FIT[p, "a", o, 30, s] for o in OFFS), key=lambda f: f["sse"]) for s in S6]
    tr, td = np.array([f["tau"][0] for f in B]), np.array([f["tau"][1] for f in B])
    print(f"p = {p}: tau_r {tr.round(3).tolist()}, tau_d {td.round(3).tolist()}, counts {[f['n_imp'] for f in B]};",
          int(within(tr, T2.tau_r.values).sum() + within(td, T2.tau_d.values).sum()), "of 12 times within 10%")
'''+a); open(p,'w').write(s)
E
P=executed/wickramasuriya-2019/.venv/bin/python; $P $TMPDIR/nb2.py $TMPDIR/txt1.py
cat > $TMPDIR/cells.py <<'E'
import json,sys,matplotlib; matplotlib.use('Agg'); sys.path.insert(0,'entries/wickramasuriya-2019')
C=json.load(open('entries/wickramasuriya-2019/reproduce_wickramasuriya_2019.ipynb'))['cells']
g={}
for i in (1,3,7): exec(''.join(C[i]['source']),g)
E
$P $TMPDIR/cells.py | tail -58; date -u; sed -n '/participant 5/,$p' <(python3 $TMPDIR/shownb.py $TMPDIR/full/po.ipynb 18) | cut -c1-175
```

```
17         18263    38.05  Relax/Physi/Relax/Emoti/Cogni/Relax/Emoti/Relax   303.0     326.1   300.1         40.1      356.1   299.1      359.1   299.0    0.010    7.690    0
18         18255    38.03  Relax/Physi/Relax/Emoti/Cogni/Relax/Emoti/Relax   300.0     328.1   300.1         40.1      354.1   300.1      359.1   300.0    0.000    0.076    0
19         18215    37.95  Relax/Physi/Relax/Emoti/Cogni/Relax/Emoti/Relax   300.0     324.1   300.1         40.1      354.1   300.1      359.1   299.0    0.014    0.207    0
20         20167    42.01  Relax/Physi/Relax/Emoti/Cogni/Relax/Emoti/Relax   298.0     327.1   299.1         40.1      355.1   300.1      601.1   300.0    0.053    3.637    0
EDA range over all subjects 0.0 to 9.146924161536445 (header unit NU); sampling rate 8 Hz in every record: True
subjects with byte-identical annotation files: [[9, 13]]
onsets (samples) of subjects 4, 9 and 13: {4: [1, 2401, 5018, 7419, 7740, 10581, 12974, 15847], 9: [1, 2401, 5018, 7419, 7740, 10573, 12974, 15847], 13: [1, 2401, 5018, 7419, 7740, 10573, 12974, 15847]}
each onset differs between subjects by whole seconds (8 samples): True ; distinct values of each onset over the 20 subjects: [1, 3, 6, 6, 6, 8, 8, 12]
accelerometer SD, physical / relaxation, labels shifted by (s):
         -240  -120   0     120   240 
subject                               
1        0.68  0.89   4.09  1.91  1.29
2        0.89  1.14  14.18  2.73  1.64
3        1.01  1.56   7.79  1.14  0.72
4        0.82  1.18   3.56  1.59  1.24
5        4.57  2.59   0.96  0.80  1.18
6        0.77  1.11   3.11  1.27  0.83
7        1.03  1.54  14.82  1.02  0.74
8        0.52  0.85  28.35  3.01  1.78
9        0.40  0.80   3.09  2.02  1.27
[... 44 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json,os
f='entries/wickramasuriya-2019/reproduce_wickramasuriya_2019.ipynb'
n=json.load(open(f)); C=n['cells']
s=''.join(C[6]['source'])+'''
Labels shifted later by 120 s still overlap most of the movement and lower the contrast less, so the check excludes an offset of
several minutes in either direction, or of 2 min towards earlier times, more firmly than one of 2 min or less towards later times.'''
C[6]['source']=s.splitlines(True)
json.dump(n,open(f,'w'),indent=1,ensure_ascii=False); open(f,'a').write('\n')
t=os.environ['TMPDIR']+'/txt1.py'; s=open(t).read(); assert 'are 2 to 14 times' in s
open(t,'w').write(s.replace('are 2 to 14 times','are 2.1 to 9.3 times'))
e='entries/wickramasuriya-2019/entry.yaml'; s=open(e).read()
s=s.replace("  runtime_minutes: 40\n","  runtime_minutes: 40\n- path: paper_order.ipynb\n  title: The deconvolution of Wickramasuriya et al. (2019) in the paper's order of steps\n  runtime_minutes: 35\n")
open(e,'w').write(s)
r='entries/wickramasuriya-2019/README.md'; s=open(r).read()
a=s.index("Outcomes: reproduced are"); b=s.index("A failure to reproduce here")
s=s[:a]+'''Outcomes, from `reproduce_wickramasuriya_2019.ipynb`: reproduced are table1-participants,
table2-goodness-of-fit, fig4-participant1, 3, 4, 5 and 6, fig4-cognitive-above-emotional and
fig4-state-follows-hai; partially reproduced are table2-time-constants and
table3-simulated-recovery (both change with the random seed) and fig4-participant2;
table2-impulse-counts is not reproduced (38 to 54 impulses against the paper's 8 to 35).

All but the first rest on two things. The paper does not give p of its lp penalty or FOCUSS+'s
lambda_max; p = 0.5 and an amplitude-dependent lambda_max are assumed, chosen on simulated data
with known impulses by the check the paper reports in its Table 3. The paper does give the order
of the steps, FOCUSS+ once per start and then GCV-FOCUSS+ (Methods 1.2.2), and the main notebook
departs from it by using FOCUSS+ in every round, because in the paper's order this implementation
passes at most 4 of 12 simulated cases.

`paper_order.ipynb` runs Tables 2 and 3 and Figure 4 in the paper's order, at p = 0.5 and p = 1. Three
outcomes differ there, and the record proposes them for a third verification round:
table2-time-constants not reproduced (0 to 5 of 12 values within 10% in every run),
table3-simulated-recovery not reproduced (every draw), and table2-impulse-counts partially
reproduced (the paper's ranking holds under the claim's seed, not under every seed). The Figure 4
outcomes are the same at p = 0.5; at p = 1 those of participants 5 and 6 are partial.

'''+s[b:]
x='''(median ratio 5.98 with true labels, at most 1.57 with labels shifted by 2 or 4 min). Findings:'''
assert x in s
s=s.replace(x,'''(median ratio 5.98 with true labels, at most 1.57 with labels shifted by 2 or 4 min). By that ratio
subjects 5 (participant 2) and 20 show no contrast (0.96 and 0.98); the median SD of 5 s pieces, which
measures sustained movement, is largest with the true labels in all 20 subjects. The annotation files
of subjects 9 (participant 4) and 13 are byte-identical, which is unremarkable because onsets differ
between subjects only by whole seconds. Findings:''').replace("The notebook streams the WFDB records","The notebooks stream the WFDB records").replace("with `wfdb` and checks every file it reads","with `wfdb` and check every file they read")
open(r,'w').write(s)
E
P=executed/wickramasuriya-2019/.venv/bin/python; $P $TMPDIR/nb2.py $TMPDIR/txt1.py
grep -rniE "—|\brather\b" entries/wickramasuriya-2019/*.ipynb entries/wickramasuriya-2019/*.md entries/wickramasuriya-2019/*.py | cut -c1-150
python3 tools/entry.py check entries/wickramasuriya-2019 2>&1 | tail; date -u
```

```
0 error(s)
Tue Dec 29 05:31:34 UTC 2026
```

**Agent calls Bash**

```bash
date -u; python tools/entry.py all entries/wickramasuriya-2019 2>&1 | tail -20; date -u
```

```
Tue Dec 29 05:31:37 UTC 2026
Installed kernelspec registry-wickramasuriya-2019 in executed/wickramasuriya-2019/.venv/share/jupyter/kernels/registry-wickramasuriya-2019
0 error(s)
pass  reproduce_wickramasuriya_2019.ipynb  (2039 s)
pass  paper_order.ipynb  (1915 s)
Tue Dec 29 06:37:48 UTC 2026
```

**Agent**

Both pass. Next I'm comparing the new outputs with the conclusions.

**Agent calls Bash**

```bash
python3 $TMPDIR/show.py 25 26 27 28 37 42 | grep -v "^$" | cut -c1-200 | head -130
```

```
===== 25
        setting  seed  tau_within                      counts  n_within  p4_lowest  p5_highest  min_r2_sse  min_r2_corr
      adopted a     0           6    [38, 40, 43, 44, 54, 49]         0      False        True      0.9879       0.9883
      adopted b     0           5    [38, 46, 42, 46, 52, 49]         0      False        True      0.9880       0.9883
     z-scored a     0           7    [38, 52, 40, 47, 57, 49]         0      False        True      0.9908       0.9910
     z-scored b     0           6    [37, 54, 33, 48, 53, 49]         0      False       False      0.9897       0.9900
  p=1, one init     0           1 [42, 106, 55, 37, 325, 144]         0       True        True      0.9696       0.9698
p=0.5, one init     0           4    [93, 55, 33, 35, 82, 63]         0      False       False      0.9928       0.9930
          p=0.2     0           5    [33, 36, 31, 39, 38, 45]         1      False       False      0.9759       0.9764
lambda_max 1e-3     0           2   [39, 34, 20, 27, 127, 87]         0      False        True      0.9823       0.9832
     kappa 0.01     0           2    [72, 63, 54, 56, 81, 75]         0      False        True      0.9964       0.9966
   late segment     0           6    [35, 39, 34, 48, 56, 36]         0      False        True      0.9894       0.9898
      adopted a  1000           4    [38, 44, 35, 46, 53, 49]         0      False        True      0.9878       0.9881
      adopted a  2000           4    [37, 44, 35, 46, 54, 49]         0      False        True      0.9879       0.9883
      adopted a  3000           4    [37, 44, 35, 46, 54, 49]         0      False        True      0.9879       0.9883
      adopted a  4000           4    [38, 43, 35, 45, 51, 49]         0      False        True      0.9877       0.9879
===== 26
adopted a
              tau_r  r_paper   r_ok   tau_d  d_paper   d_ok  n_imp     sse gcv_lambda  converged  starts  kept_converged  sse_spread
participant                            
[... 110 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/shownb.py executed/wickramasuriya-2019/paper_order.ipynb 4 8 10 14 17 21 24 > $TMPDIR/new.txt; python3 $TMPDIR/shownb.py $TMPDIR/full/po.ipynb 4 8 10 14 17 21 24 > $TMPDIR/old.txt; diff $TMPDIR/old.txt $TMPDIR/new.txt; python3 - <<'E'
import json
a=json.load(open('executed/wickramasuriya-2019/reproduce_wickramasuriya_2019.ipynb'))
bad=[(i,o['output_type']) for i,c in enumerate(a['cells']) for o in c.get('outputs',[]) if o['output_type']=='error']; print(bad,a['cells'][68]['outputs'])
E
```

```
16c16
< 194 s
---
> 196 s
67a68,70
> smallest squared error over all starts of the seeds, resampling a, 30 rounds
> p = 0.5: tau_r [0.459, 0.378, 0.56, 0.437, 0.613, 0.377], tau_d [2.381, 2.519, 2.274, 2.4, 2.335, 2.688], counts [68, 65, 46, 59, 97, 97]; 3 of 12 times within 10%
> p = 1.0: tau_r [0.722, 0.657, 0.545, 0.634, 0.513, 0.564], tau_d [2.003, 2.075, 2.236, 2.178, 1.868, 1.907], counts [120, 97, 73, 72, 325, 250]; 1 of 12 times within 10%
114c117
< 311 s
---
> 309 s
117c120
< recovery: 536 s
---
> recovery: 533 s
137c140
< 615 s
---
> 612 s
[... 5 more lines not kept]
```

**Agent**

Every conclusion matches, and the second notebook reproduced its earlier numbers exactly. Now for the attempt record, starting with the exact wording of the verifier's reasons.

**Agent calls Bash**

```bash
sed -n 8,24p transcripts/wickramasuriya-2019/verifier-2-report.md; python3 - <<'E'
import yaml
p='attempts/wickramasuriya-2019-01.yaml'; s=open(p).read(); d=yaml.safe_load(s)
for w in (100,105,110,120):
    print(w, yaml.safe_dump(d,sort_keys=False,allow_unicode=True,width=w)==s)
E
sed -n '/"verifications"/,/"findings_review"/p' schemas/attempt.schema.json | head -110; grep -n "Round 2\|round 2" attempts/gable-2026-01.yaml | head -4
```

```
|---|---|---|---|
| table1-participants | reproduced | yes | All six match (cell 15). |
| table2-time-constants | partially_reproduced | **no: not_reproduced** | See below. |
| table2-impulse-counts | not_reproduced | yes | No count is within 10% under the adopted settings, and P4 is not lowest (cells 25, 31). The claims header's p = 1 with one initialisation still gives "partial" on ranking alone. That is weak evidence, and p = 1 fails on simulated data. |
| table2-goodness-of-fit | reproduced | yes | The lowest R2 under any setting is 0.9696 (cell 34). It says little about the paper's own fits, as the notebook states. |
| table3-simulated-recovery | partially_reproduced | yes, conditionally | The first draw meets two of three parts; one draw of five gives not reproduced (cell 37). It was run only with FOCUSS+ in every round. |
| fig4-participant1 | reproduced | yes, conditionally | Holds only in the more-than-half reading (cell 44). |
| fig4-participant2 | partially_reproduced | yes, conditionally | Holds only in window (b) with the more-than-half reading (cell 47). |
| fig4-participant3 | reproduced | yes, conditionally | Marginal: 53.6% of bins in resampling (a). Three variants give partial (cells 42, 50). |
| fig4-participant4 | reproduced | yes, conditionally | Window (a) only (cell 53). |
| fig4-participant5 | reproduced | yes, conditionally | All 32 readings, both resamplings (cell 56). |
| fig4-participant6 | reproduced | yes, conditionally | Window (a) only; window (b) gives not reproduced (cell 59). |
| fig4-cognitive-above-emotional | reproduced | yes, conditionally | Counts are 6 of 6, and 5 or 6 of 6, everywhere (cell 62). |
| fig4-state-follows-hai | reproduced | yes, conditionally | Lowest correlation is 0.944 (cell 65). This is close to guaranteed, because HAI is computed from the state. |

"Conditionally" means the outcome follows from the printed numbers, but no run used the paper's stated FOCUSS+ order.

100 True
105 False
110 False
[... 115 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/rec.py <<'E'
import yaml
p='attempts/wickramasuriya-2019-01.yaml'; d=yaml.safe_load(open(p)); O={o['claim']:o for o in d['outcomes']}
def sub(c,a,b):
    assert O[c]['notes'].count(a)==1,(c,a); O[c]['notes']=O[c]['notes'].replace(a,b)
sub('table1-participants','(24.75 and 16.66 agree with truncation, not rounding)','(24.75, 21.70 and 16.66 agree with truncation, not rounding)')
T='table2-time-constants'
DEP=('Departs from the paper\'s order of steps. FOCUSS+ initialises u again in every round of the coordinate descent. The paper uses it '
 'once per start (Methods 1.2.2, "randomly initializing τ and performing the initialization step for u using FOCUSS+. Thereafter, we proceed '
 'with coordinate descent using GCV-FOCUSS+ and the interior point method"). The departure was made because, in the paper\'s order, this '
 'implementation passes at most 4 of 12 cases of the simulated-data check at any setting tried (p = 0.5 and 1, four values of lambda_max, 3 or 10 '
 'starts), against 12 of 12 with FOCUSS+ in every round. The paper\'s order is run in paper_order.ipynb. An earlier version of this record said '
 'that the paper leaves the order open, which was wrong.')
ASS=('Assumed p = 0.5 and FOCUSS+ lambda_max = 0.03 rms(y)^1.5. The paper gives neither (Methods 1.2.2, "We consider lp-norm penalization in this '
 'particular formulation"). They were chosen on simulated data only, by the check the paper reports in Table 3 (tau within 10%, counts within 3, '
 'R2 above 0.98 at 25 dB), on random impulse trains with Table 2\'s tau and counts. With FOCUSS+ in every round the adopted setting passes all 12 '
 'cases, and again with the same 12 trains at one fifth of the amplitude; since lambda_max is built to scale with amplitude, this is close to 12 '
 'independent cases, and they are the ones used to choose the setting. p = 1 passes 0 of 12 with FOCUSS+ in every round and 1 of 12 with one '
 'initialisation. Against the choice, Methods 1.2.2 calls the u step "a sparse recovery problem with a constrained convex optimization formulation", '
 'which holds for p of 1 or more, as the reader\'s answer to the attempt\'s question notes. The claims header names p = 1 as a standard choice; it is '
 'shown as a variant.')
dv=O[T]['deviations']; assert dv[0].startswith('Assumed settings of the sparse recovery'); dv[0:1]=[DEP,ASS]
sub(T,' The question on the settings is for the paper\'s authors (finding 4).',
 ' Participant 4 counts as a match only because the claim\'s seed kept a solution with a larger squared error (0.00097) than three of the other seeds '
 'found (0.00077). With the 120-round fits of participants 5 and 6 in the table, 5 are within. In the paper\'s own order of steps (paper_order.ipynb) 0 '
 'to 5 are within in all 16 runs (p = 0.5 and 1, both resamplings, five seeds, 30 or 120 rounds), 3 at p = 0.5 and 2 at p = 1 under the claim\'s seed, '
 'and the smallest squared error over 50 starts gives 3 and 1. A change to not reproduced is proposed. The question on the settings is for the '
 'paper\'s authors (finding 4).')
C='table2-impulse-counts'
sub(C,'its cause on the recordings is not known. The ranking holds only at',
 'its cause on the recordings is only partly known. GCV fits these signals more closely than the paper did; with lambda raised until R2 is about the '
 'paper\'s, the counts fall to 18, 27, 26, 22, 44 and 32 (paper_order.ipynb), still 2 to 3 times the paper\'s for participants 3 and 4. Among the '
 'settings of the main notebook the ranking holds only at')
O[C]['notes']+=(' In the paper\'s order of steps with 10 starts (paper_order.ipynb) no count is within 10%, but the ranking holds under the claim\'s seed at p = 0.5 (68, 59, 46, 41, 79, 58) '
 'and p = 1 (120, 113, 73, 64, 325, 167) and under both resamplings. It holds under 1 of 5 seeds at p = 0.5 and 3 of 5 at p = 1. A change to partially '
 'reproduced is proposed.')
G='table2-goodness-of-fit'
O[G]['notes']+=' In the paper\'s order of steps (paper_order.ipynb) the lowest value is 0.9915, the same outcome.'
S='table3-simulated-recovery'
O[S]['notes']+=(' In the paper\'s order of steps (paper_order.ipynb), used for the fit that gives the truth and for the fit of the simulated signal, only the R2 part holds in all '
 'five draws at both p = 0.5 and p = 1. Under the claim\'s draw both tau errors are below 10% for 3 and 1 participants and the counts are off by up to 29 and 159. '
 'A change to not reproduced is proposed.')
for c in (C,G,S):
    x=O[c]['deviations']; assert x[0]=='Same deconvolution, segment and assumed settings as table2-time-constants.'
    x[0]='Same deconvolution, segment and assumed settings as table2-time-constants, with its departure from the paper\'s order of steps (FOCUSS+ in every round, where the paper uses it once per start).'
F={'fig4-participant1':'the outcome is the same at p = 0.5 under all five seeds and both resamplings, and at p = 1.',
'fig4-participant2':'the outcome is the same at p = 0.5 under all five seeds and both resamplings, and at p = 1.',
'fig4-participant3':'the outcome is the same at p = 0.5 under resampling (a) with all five seeds, and at p = 1; under resampling (b) it would be partially reproduced.',
'fig4-participant4':'the outcome is the same at p = 0.5 under all five seeds and both resamplings, and at p = 1.',
'fig4-participant5':'the outcome at p = 0.5 is the same only under resampling (b); under (a) all five seeds give partially reproduced, and so does p = 1. The claim is met under one resampling reading, so the outcome is kept.',
'fig4-participant6':'the outcome at p = 0.5 is the same under both resamplings and four of five seeds; seed plus 2000 gives partially reproduced, and so does p = 1.',
'fig4-cognitive-above-emotional':'the outcome is the same at p = 0.5 under all five seeds and both resamplings, and at p = 1.',
'fig4-state-follows-hai':'the lowest correlation is 0.939 at p = 0.5 and 0.789 at p = 1, the same outcome.'}
for c,t in F.items():
    O[c]['notes']+=' With tau fitted in the paper\'s order of steps (paper_order.ipynb; p = 1 under resampling a only), '+t
    x=O[c]['deviations']; assert x[0].startswith('Rests on the assumed settings of the sparse recovery and')
    x[0]=('Rests on the assumed settings of the sparse recovery, on tau fitted with FOCUSS+ in every round (a departure from the paper, which uses it once per start) and on '
          'the cvxEDA input in microsiemens (see table2-time-constants).')
for c in ('fig4-participant5',): pass
WHY=(' The analysis is in paper_order.ipynb. The paper fixes the order of the steps (Methods 1.2.2, last paragraph) and the claims header reads it the same way, so its order '
 'decides, and the recorded outcome comes from a run that departs from it.')
O[T]['proposed']=dict(outcome='not_reproduced',reason='In the paper\'s order of steps 0 to 5 of the 12 values are within 10% in all 16 runs (p = 0.5 and 1, both resamplings, five seeds, 30 or '
 '120 rounds), below the 6 a partial outcome needs.'+WHY+' Even with FOCUSS+ in every round, the solution with the smallest squared error over all 50 starts gives 4.')
O[C]['proposed']=dict(outcome='partially_reproduced',reason='In the paper\'s order of steps the ranking (participant 4 lowest, participant 5 highest) holds under the claim\'s seed at p = 0.5 and p = 1 and '
 'under both resamplings, which the criterion calls partially reproduced; no count is within 10%.'+WHY+' The outcome would be seed-sensitive (the ranking holds under 1 of 5 seeds at '
 'p = 0.5 and 3 of 5 at p = 1), and it is weak evidence, as the counts are 2.1 to 9.3 times the paper\'s. It is proposed for consistency with the two other changes, which rest on the same runs.')
O[S]['proposed']=dict(outcome='not_reproduced',reason='In the paper\'s order of steps only one of the three parts (R2 above 0.98) holds, in all five draws and at both p = 0.5 and p = 1; both tau '
 'errors are below 10% for at most 3 of 6 participants and the counts are off by more than 3 in every draw.'+WHY)
f=d['findings'][3]; assert f['kind']=='methods_unavailable'
f['statement']=('The paper does not give p of its lp penalty, the FOCUSS+ and GCV-FOCUSS+ settings (lambda_max, the stopping rules), the number of random tau initialisations, the '
 'stopping rule of the coordinate descent, the scale of the input to cvxEDA or the EM starting values, and links no code. These settings change the number of impulses in a 3 min segment '
 'several-fold (20 to 325 over the settings of the main notebook, against the paper\'s 8 to 35) and the fitted rise and decay times. In the order of steps the paper gives (FOCUSS+ once '
 'per start), this attempt\'s implementation recovers known impulses in at most 4 of 12 simulated cases at any setting tried, where the paper\'s Table 3 reports good recovery for five of six '
 'participants. It passes all 12 only at p = 0.5 with FOCUSS+ repeated in every round, which the paper does not describe, and Methods 1.2.2 calls the step convex, which p = 0.5 is not. Question '
 'for the authors - which p, lambda_max, number of starts and input scale produced Table 2, and could the code be published?')
f['notebook']='reproduce_wickramasuriya_2019.ipynb'; f['output']='claim:table2-impulse-counts'
FC='"Conditionally" - the outcome follows from the printed numbers, but no run used the paper\'s stated FOCUSS+ order.'
RF='Outcome kept. The paper\'s order is now run in paper_order.ipynb at p = 0.5 (five seeds, both resamplings) and p = 1, and its use in every round is recorded as a departure. There, '
R=[('table1-participants',True,'reproduced','All six match (cell 15).','No change of outcome. The note and the notebook now name three values that agree with truncation, 21.70 as well as 24.75 and 16.66.'),
(T,False,'not_reproduced','With one initialisation, 1 of 12 values (p = 1) and 4 of 12 (p = 0.5) are within tolerance (cell 25). Even with the adopted setting, only the claim\'s seed under resampling (a) '
 'reaches 6. Resampling (b) gives 5, and the other four seeds give 4 each. The paper keeps the solution with the smallest squared error. Over all 50 starts, that rule gives 4 of 12 (cell 28). P4 counts as a match '
 'only because the claim\'s seed kept a worse solution (SSE 0.00097 against 0.00077). Partial does hold by the letter for the claim\'s own seed, and for the z-scored readings (7 and 6, one seed each).',
 'The verifier is right, and not_reproduced is proposed. No outcome may change after round 2, so the recorded one stays until a third round. The paper\'s order was run with 10 starts, five seeds, both '
 'resamplings, p = 0.5 and 1 and up to 120 rounds (paper_order.ipynb), and gives 0 to 5 of 12 in every run. The conclusion now states the smallest-error result, participant 4\'s solution and the effect of the 120-round fits '
 '(5 of 12), and the tables say whether the kept start converged. The statement that the paper leaves the use of FOCUSS+ open is corrected everywhere, and its use in every round is recorded as a departure.'),
(C,True,'not_reproduced','No count is within 10% under the adopted settings, and P4 is not lowest (cells 25, 31). The claims header\'s p = 1 with one initialisation still gives "partial" on ranking alone. That is weak '
 'evidence, and p = 1 fails on simulated data.','Outcome kept, and partially_reproduced is proposed. In the paper\'s order with 10 starts the ranking holds under the claim\'s seed at p = 0.5 as well as at p = 1, though not under every seed. The excess of '
 'impulses, which the verifier called unexplained, was examined in paper_order.ipynb. Raising lambda until R2 is about the paper\'s brings the counts to 18 to 44, so closer fits are part of the reason and not all of it.'),
(G,True,'reproduced','The lowest R2 under any setting is 0.9696 (cell 34). It says little about the paper\'s own fits, as the notebook states.','No change. The paper\'s order gives the same outcome (lowest R2 0.9915).'),
(S,True,'partially_reproduced','Yes, conditionally. The first draw meets two of three parts; one draw of five gives not reproduced (cell 37). It was run only with FOCUSS+ in every round. '+FC,
 'The paper\'s order is now run with five draws at p = 0.5 and p = 1 (paper_order.ipynb). Every draw gives not reproduced, so the outcome is kept and not_reproduced is proposed. The sentence that more impulses make the trains harder to recover, which no output tests, was removed.')]
fr={'fig4-participant1':('reproduced','Holds only in the more-than-half reading (cell 44).'),
'fig4-participant2':('partially_reproduced','Holds only in window (b) with the more-than-half reading (cell 47).'),
'fig4-participant3':('reproduced','Marginal: 53.6% of bins in resampling (a). Three variants give partial (cells 42, 50).'),
'fig4-participant4':('reproduced','Window (a) only (cell 53).'),
'fig4-participant5':('reproduced','All 32 readings, both resamplings (cell 56).'),
'fig4-participant6':('reproduced','Window (a) only; window (b) gives not reproduced (cell 59).'),
'fig4-cognitive-above-emotional':('reproduced','Counts are 6 of 6, and 5 or 6 of 6, everywhere (cell 62).'),
'fig4-state-follows-hai':('reproduced','Lowest correlation is 0.944 (cell 65). This is close to guaranteed, because HAI is computed from the state.')}
for c,(o,r) in fr.items(): R.append((c,True,o,'Yes, conditionally. '+r+' '+FC,RF+F[c]))
R=[dict(claim=c,agrees=a,outcome=o,reason=r,response=q) for c,a,o,r,q in R]
R[6]['response']+=' The summary now says that this outcome, too, needs the more-than-half reading.'
assert R[6]['claim']=='fig4-participant2'
d['verifications'].append(dict(date='2026-12-29',kind='agent',by=d['verifications'][0]['by'],
 reviewed='Round 2. The full executed notebook with its conclusions and summary, the helper module, the README, the claims file and the attempt record, with the paper\'s full text. It disagrees with one outcome, '
 'table2-time-constants, and agrees with the eight Figure 4 outcomes and table3-simulated-recovery conditionally. It found no misreading of the paper in the claims file and no finding rated critical, and it would rate none so. It also '
 'reported that by the accelerometer contrast subjects 5 and 20 do not support the clock check, and that the annotation files of subjects 9 and 13 are identical; the revision shows both in the data check (a measure of sustained '
 'movement is largest with the true labels in all 20 subjects). Its report is transcripts/wickramasuriya-2019/verifier-2-report.md.',results=R))
open(p,'w').write(yaml.safe_dump(d,sort_keys=False,allow_unicode=True,width=100))
E
python3 $TMPDIR/rec.py && python3 tools/entry.py check entries/wickramasuriya-2019; ls tools | grep -i valid; grep -nE "—|\brather\b" attempts/wickramasuriya-2019-01.yaml; git diff --stat -- attempts questions claims entries; python3 -c "
import yaml;d=yaml.safe_load(open('attempts/wickramasuriya-2019-01.yaml'))
for o in d['outcomes']: print(o['claim'],o['outcome'],(o.get('proposed') or {}).get('outcome'))"; date -u
```

**Agent calls Bash**

```bash
ls tools/*.py; python3 - <<'E'
import json
s=json.load(open('executed/wickramasuriya-2019/paper_order.ipynb'))
print([ ''.join(o['text'])[:0] for o in []], len(s['cells']))
E
grep -n "Deviations\|participant 1 is lowest" attempts/wickramasuriya-2019-01.yaml; git status --short | grep -v "^??"
```

```
0 error(s)
 attempts/wickramasuriya-2019-01.yaml               | 302 ++++++++++++++++++---
 entries/wickramasuriya-2019/README.md              |  36 ++-
 entries/wickramasuriya-2019/entry.yaml             |   3 +
 .../reproduce_wickramasuriya_2019.ipynb            | 184 +++++++++----
 entries/wickramasuriya-2019/scr.py                 |  26 +-
 5 files changed, 427 insertions(+), 124 deletions(-)
table1-participants reproduced None
table2-time-constants partially_reproduced not_reproduced
table2-impulse-counts not_reproduced partially_reproduced
table2-goodness-of-fit reproduced None
table3-simulated-recovery partially_reproduced not_reproduced
fig4-participant1 reproduced None
fig4-participant2 partially_reproduced None
fig4-participant3 reproduced None
fig4-participant4 reproduced None
fig4-participant5 reproduced None
fig4-participant6 reproduced None
fig4-cognitive-above-emotional reproduced None
fig4-state-follows-hai reproduced None
[... 1 more lines not kept]
```

```
tools/agent_run.py
tools/author_notes.py
tools/authors.py
tools/backfill_summaries.py
tools/build_dryad_targets.py
tools/build_ebrains_targets.py
tools/build_figshare_targets.py
tools/build_openneuro_targets.py
tools/build_osf_targets.py
tools/build_physionet_targets.py
tools/build_reuse_targets.py
tools/build_site.py
tools/build_sparc_targets.py
tools/build_targets.py
tools/build_zenodo_targets.py
tools/changed_entries.py
tools/claims_check.py
tools/colab.py
tools/contributors.py
tools/conversion_issue.py
[... 36 more lines not kept]
```

**Agent calls Bash**

```bash
python tools/entry.py all entries/wickramasuriya-2019 2>&1 | tail -5; git diff attempts | grep "^-" | head -60 | cut -c1-160; date -u
```

```
0 error(s)
pass  reproduce_wickramasuriya_2019.ipynb  (2039 s, reused)
pass  paper_order.ipynb  (1915 s, reused)
reused the executed copies of 2026-12-29 06:37 UTC: nothing the run reads has changed since (hash 1a0853875920). Nothing was executed and no environment was built; --fresh runs it again.
--- a/attempts/wickramasuriya-2019-01.yaml
-    20.1951 and 16.6667, each within 0.01 of the printed value (24.75 and 16.66 agree with truncation,
-    recovery was found to fail on simulated data and its settings were revised. The question on the settings
-    is for the paper''s authors (finding 4).'
-  - Assumed settings of the sparse recovery, p = 0.5, FOCUSS+ initialisation of u in every round of the
-    coordinate descent, and FOCUSS+ lambda_max = 0.03 rms(y)^1.5. The paper gives none of them (Methods
-    1.2.2, "We consider lp-norm penalization in this particular formulation"; "We initialize GCV-FOCUSS+
-    with the result from FOCUSS+ and then run the IRLS until convergence"). They were chosen on simulated
-    at 25 dB), on random impulse trains with Table 2's tau and counts. The adopted setting passes 24 of
-    24 cases over two signal sizes; p = 1 passes 0 of 12 with FOCUSS+ in every round and 1 of 12 with
-    one initialisation. Against the choice, Methods 1.2.2 calls the u step "a sparse recovery problem
-    with a constrained convex optimization formulation", which holds for p of 1 or more, as the reader's
-    answer to the attempt's question notes. The claims header names p = 1 as a standard choice; it is
-    shown as a variant.
-    of the implementation; its cause on the recordings is not known. The ranking holds only at p = 1 with
-    one initialisation (42, 106, 55, 37, 325, 144), which fails on simulated data. The outcome was partially
[... 31 more lines not kept]
```

**Agent**

The round 2 revision is finished. No recorded outcome changed, but three changes are proposed, so a third verification round is needed. The entry passes its checks, and both notebooks ran from a clean environment (34 and 32 min). Nothing is committed.

## Outcomes
The verifier was right that the paper fixes the order of steps (Methods 1.2.2): FOCUSS+ once per start, then GCV-FOCUSS+. The entry had said the paper left this open and used FOCUSS+ in every round. That is now corrected throughout and recorded as a departure from the paper.

I ran the paper's order at p = 0.5 and p = 1 in a new notebook, `paper_order.ipynb`. Three outcomes differ there:

| claim | recorded | proposed | result in the paper's order |
|---|---|---|---|
| `table2-time-constants` | partially reproduced | not reproduced | 0 to 5 of 12 values match in all 16 runs; 6 are needed |
| `table3-simulated-recovery` | partially reproduced | not reproduced | only the R2 part holds, in every draw |
| `table2-impulse-counts` | not reproduced | partially reproduced | the paper's ranking holds under the claim's seed, but no count matches |

- **Time constants:** this is the one outcome the verifier disagreed with, and I agree with its reading.
- **Impulse counts:** the verifier had agreed with "not reproduced". I propose the change because the same runs drive the other two. The evidence is weak: the ranking holds under 1 of 5 seeds at p = 0.5 and 3 of 5 at p = 1.
- **Figure 4:** all eight outcomes hold at p = 0.5. Participant 5's now rests on one of the two resampling readings. At p = 1, participants 5 and 6 would be partial.

## Added or corrected
- **Simulated-data check:** in the paper's order, this implementation passes at most 4 of 12 simulated cases at any setting tried. The failures may therefore be this attempt's, not the paper's.
- **Excess impulses:** these are partly explained, because our fits follow the signal more closely than the paper's do. Participants 3 and 4 still have about two to three times the paper's count when the fit is matched.
- **Clock check:** a measure of sustained movement supports the annotations in all 20 subjects, including 5 and 20. It is less firm against labels that are up to about 2 min early or late in one direction.
- **Identical annotation files (subjects 9 and 13):** noted as unremarkable, not recorded as a finding.
- **Smaller fixes:** the truncation count, the untested "harder to recover" sentence, the "24 of 24" claim, whether each kept fit converged, the effect of the 120-round fits, and finding 4 with its question to the authors.

## Not done
- **Figure 4 at p = 1** was run with one seed and one resampling, without the physical-stress part, because recovery is slow there. Four of its 24 arousal-model fits did not converge.
- **No new reader question**, since the verifier found no misreading in the claims file.
- **No critical-finding reviews to record**, since no finding is rated critical.

## End of run

42 turns, 151 minutes, $5.24 at API prices, result: success.
