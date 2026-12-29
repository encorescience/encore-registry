# hassall-2022 · author-revise-1 · run 52479555411

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/hassall-2022/verifier-1-report.md; ls -R entries/hassall-2022 | head -80; ls paper questions transcripts/hassall-2022; wc docs/protocol.md
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/cc9ca185-8f8f-4151-8df0-0bf8c811100b/tool-results/bmnxy672c.txt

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
Tue Dec 29 08:27:20 UTC 2026
## A. Outcomes

The claims file has 35 claims. By my outcomes, 27 are tested (19 reproduced, 7 partially reproduced, 1 not reproduced) and 8 are blocked.

For perception I adopt P2, the code's reading. The notebook's P2 variance inflation factors match SI Fig. 9: a cue peak of about 6.5, a flat probe curve, a scaled peak of about 6.9, and steps near 33% and 49% of the interval. P1 rises at 100% and the figure does not. Seed 1 decides each outcome.

| Claim | Outcome | Reason |
|---|---|---|
| fig1-simulation-unmixing | reproduced | r = 0.996, 0.998 and 0.987. The cue-locked average correlates −0.06 with the scaled wave (cell 17). |
| fig2a-production-intervals | reproduced | Reading (a) gives 0.807, 1.634 and 2.319 s, all within tolerance. Reading (b) passes only for long. One reading is enough. |
| fig2b-perception-judgements | reproduced | All 15 means are within 0.005 points of SI Table 3, and the order holds in all three conditions. |
| sifig3-erp-ramping | reproduced | Short is the most negative and all means are below 0, in both tasks and both windows (cell 23). |
| fig3a-scaled-component-production | reproduced | The P3 cluster spans 39.1–86.7%, is negative, and has p < 0.001. It holds under all five seeds. |
| fig3b-scaled-component-perception | partially_reproduced | P2: the FC1 cluster spans 50.9–100%, so its start is outside 42 ± 4.2. Three of the other four seeds reproduce it. P1: no FC1 cluster at alpha 0.01, but other spatial clusters qualify. |
| fig3ab-scaled-negative-central | reproduced (P2) | The lowest channel is FCz in production and Cz in perception. Under P1 the lowest is F4, which gives partial. |
| fig3ab-topographies-distinct | partially_reproduced (P2) | Both measures hold for one of four fixed maps (the perception cue). Under P1 they hold for none, which gives not_reproduced. |
| fig3-model-fit-production | reproduced | t = −3.27 (mean error) and −3.06 (summed error), against −3.97 in the paper. See B1. |
| fi
[... 475 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 45,
 "limit": 420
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
[... 400 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 465
}
```

```
465	   - Give the range of every plotted quantity, or say how many points fall
466	     outside the axes.
467	   - When cells or trials come from several animals, break the result down by
468	     animal, or by session when there is one subject.
469	   - When a threshold or criterion is a choice, show how the result changes
470	     with it. Give every number its null or reference where the conclusion
471	     compares it with chance.
472	   - Report how much was dropped: units, trials, features, and fits that
473	     failed, did not converge or had nothing to fit.
474	   - Quote a bound or an effect size for every variant you show, not only the
475	     main one.
476	   - End with a short conclusion beginning "**Result: ...**". Every sentence
477	     in it must be backed by a number printed above it. Analyses run outside
478	     the notebook, while preparing, may be mentioned as not run here, but
479	     never decide an outcome or supply a number in the record.
480	4. **Summary.** A table of all claims and outcomes, how the analysis differs
481	   from the paper's, and what was found about the dataset.
482	
483	### 4. Lock, check and run
484	
[... 336 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/hassall-2022/README.md; wc entries/hassall-2022/*; find registry attempts -name '*hassall*' 2>/dev/null; git ls-files | grep -i hassall; cat transcripts/hassall-2022/author-report.md
```

```
# Hassall, Harley, Kolling & Hunt (2022) from OpenNeuro ds004200

Tests the findings of [Hassall et al. (2022)](https://doi.org/10.1073/pnas.2214638119), who describe an EEG component that
stretches and compresses with the length of an interval. Production and perception of intervals are tested on
[OpenNeuro ds004200](https://openneuro.org/datasets/ds004200/versions/1.0.1) (20 participants), and decision making on
[OpenNeuro ds002734](https://openneuro.org/datasets/ds002734/versions/1.0.2) (18 participants), which the paper reuses. The
prediction task is in Dryad (doi:10.5061/dryad.5vb8h), whose files cannot be downloaded without an account.

| Claim | Outcome |
|---|---|
| The regression recovers simulated components that an average obscures | Reproduced |
| Produced intervals of 0.807, 1.634 and 2.319 s | Reproduced |
| Perception judgements follow the distance from the target | Reproduced |
| Conventional averages ramp differently for short, medium and long | Reproduced |
| Production: scaled component, 36 to 87% of the interval | Reproduced |
| Perception: scaled component, 42 to 100% of the interval | Partially reproduced (depends on the seed) |
| Production and perception: negative and central | Reproduced (rests on an assumption) |
| Production and perception: scalp maps distinct from the fixed components | Partially reproduced (rests on an assumption) |
| Production: the scaled component improves the fit | Reproduced |
| Perception: the scaled component improves the fit | Reproduced |
[... 152 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/hassall-2022-01.yaml
```

```
<persisted-output>
Output too large (37.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/cc9ca185-8f8f-4151-8df0-0bf8c811100b/tool-results/bm2bd3w5l.txt

Preview (first 2KB):
schema_version: 3
id: hassall-2022-01
datasets:
- archive: openneuro
  id: ds004200
  version: 1.0.1
  doi: 10.18112/openneuro.ds004200.v1.0.1
  relation: primary
paper: doi:10.1073/pnas.2214638119
date: '2026-12-29'
entry: hassall-2022
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 29 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/hassall-2022/temporal_scaling.py
```

```
<persisted-output>
Output too large (38.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/cc9ca185-8f8f-4151-8df0-0bf8c811100b/tool-results/b1gzxlg8o.txt

Preview (first 2KB):
"""Loading, preprocessing, the simulation and the measures of Hassall et al. (2022), PNAS, "Temporal scaling of human
scalp-recorded potentials", for OpenNeuro ds004200 (production and perception tasks) and ds002734
(decision-making task).

Where the parameters come from. "Criterion" is claims/hassall-2022.yaml (its header and each claim's criterion,
which cite the paper's Methods and code). "Code" is https://github.com/chassall/temporalscaling at commit
8d7b8a4c3eadeb6776aebe0b50c8a7953b139a7a, with the file named. The MATLAB functions the code calls (EEGLAB's
pop_resample, pop_eegfiltnew, pop_reref, runica and ICLabel, and imresize) are written out here in Python, or taken from
mne-icalabel (the ICLabel network and its features). Departures from them are stated where they occur.
"""

from __future__ import annotations

import io
import json
import time
[... 25 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/hassall-2022; cat entry.yaml; python3 - <<'E'
import json
nb=json.load(open('decision_making.ipynb'))
for i,c in enumerate(nb['cells']): print(f"=== {i} {c['cell_type']} {c['metadata'].get('tags','')} id={c.get('id')}\n"+''.join(c['source']))
E
```

```
schema_version: 1
name: hassall-2022
type: reproduction
title: Temporal scaling of human scalp-recorded potentials (Hassall et al. 2022)
description: Tests the findings of Hassall, Harley, Kolling and Hunt (2022) on OpenNeuro ds004200,
  the EEG and behaviour of 20 participants in a temporal production and a temporal perception
  task, and on ds002734, the decision-making EEG the paper reuses. It rebuilds the EEG
  preprocessing and the regression with fixed-time and scaled-time components, and tests the
  scaled component, its fit, its scaling index and its principal components. The prediction task,
  in Dryad, could not be downloaded.
license: Apache-2.0
python: "3.13"
notebooks:
- path: reproduce_hassall_2022.ipynb
  title: Reproducing Hassall et al. (2022) from OpenNeuro ds004200, production and perception
  runtime_minutes: 12
- path: decision_making.ipynb
  title: Reproducing Hassall et al. (2022), the decision-making task from OpenNeuro ds002734
  runtime_minutes: 3
helpers:
[... 331 more lines not kept]
```

**Agent**

The working directory is now the entry folder. I'll read the files that were cut off.

**Agent calls Bash**

```bash
cd  sed -n 30,330p attempts/hassall-2022-01.yaml
```

```
source: https://github.com/chassall/temporalscaling at commit 8d7b8a4c3eadeb6776aebe0b50c8a7953b139a7a
- what: The ICLabel network, as distributed with the Python package mne-icalabel (version pinned in requirements.lock.txt),
    used to classify independent components.
  source: https://github.com/mne-tools/mne-icalabel at release v0.10.0
outcomes:
- claim: fig1-simulation-unmixing
  outcome: reproduced
  notebook: reproduce_hassall_2022.ipynb
  output: claim:fig1-simulation-unmixing
  notes: Correlations of the estimates with the waveforms put in are 0.996 (cue), 0.998 (response) and
    0.987 (scaled). The conventional average correlates with the scaled wave at -0.060. Over five seeds
    the scaled correlation is 0.985 to 0.987 and that of the average -0.062 to -0.059. With five times
    the noise the scaled correlation is 0.80.
  deviations:
  - The noise is drawn by numpy, not MATLAB. The rest follows simulate_eeg.m ("standard").
- claim: fig2a-production-intervals
  outcome: reproduced
  notebook: reproduce_hassall_2022.ipynb
  output: claim:fig2a-production-intervals
  measured:
[... 281 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 330,900p attempts/hassall-2022-01.yaml
```

```
- claim: fig4d-scaling-index-decision
  outcome: reproduced
  notebook: decision_making.ipynb
  output: claim:fig4d-scaling-index-decision
  notes: Median split, formula (a) 0.564 against -0.433, t(17) = 5.94, p = 1.6e-05, d = 1.40, and (b)
    0.616 against 0.155, t(17) = 8.48, p = 1.6e-07, d = 2.00. The paper has t = 5.45, d = 1.29. The code's
    split at 0.765 s gives t = 3.52 (a) and 7.36 (b).
  deviations:
  - The 18 participants are those listed in task4_dm/analysis_01_dm_rerp.m. The dataset has EEG of 22,
    and the paper does not say how they were chosen.
  - Channel names come from task4_dm/electrode_info.elp, as the dataset gives none.
  - The code that prepared this task's EEG and marked its artifacts is not in the paper's repository.
    Artifacts are marked as for the other tasks, per run, after the re-referencing and the filter, the
    order in which the Methods describe the steps.
  - The code's function for the index (myrsquare) is not in the repository, so two formulas are run, as
    the criterion asks. Question for the paper's authors, which formula was used?
- claim: fig4-original-is-mixture
  outcome: reproduced
  notebook: reproduce_hassall_2022.ipynb
  output: claim:fig4-original-is-mixture
[... 280 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 38,400p entries/hassall-2022/temporal_scaling.py
```

```
PROBE_TIMES = [[0.512, 0.64, 0.8, 1, 1.25], [1.056, 1.32, 1.65, 2.0625, 2.5781],
               [1.6, 2, 2.5, 3.125, 3.9063]]        # s (SI Table 1; analysis_05_rerps.m)
LAMBDAS_METHODS = [0.001, 0.01, 0, 1, 10, 100, 1000, 10000, 100000]     # Methods, Regression ERPs
LAMBDAS_CODE = LAMBDAS_METHODS + [1e6, 1e7]                             # analysis_05_rerps.m
N_SCALED = 330                                      # Methods, Regression ERPs (production, perception)
N_SCALED_DM = 153                                   # Methods, Regression ERPs (decision making)
STIM = np.arange(-40, 161)                          # -200 to 800 ms, 201 points as in analysis_05_rerps.m
RESP = np.arange(-160, 41)                          # -800 to 200 ms
SCALE_POINTS = 500                                  # 2.5 s, the longest interval (Methods, Scaling index)
DM_SUBJECTS = [f"sub-{i:02d}" for i in (2, 3, 4, 5, 6, 7, 8, 10, 11, 12, 13, 14, 15, 16, 18, 19, 20, 21)]
# the participants listed in task4_dm/analysis_01_dm_rerp.m


def seeds(claim: str) -> list[int]:
    """The claim's own seed, then the four extra ones (docs/protocol.md, "Write the entry")."""
    base = zlib.crc32(f"{PAPER_KEY}/{claim}".encode())
    return [base + 1000 * k for k in range(5)]


# --- reading ------------------------------------------------------------------------------------------------------
[... 343 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 400,770p entries/hassall-2022/temporal_scaling.py
```

```
err[:, i] += yy - 2 * (b * Bt).sum(0) + (b * (Gt @ b)).sum(0)
            except np.linalg.LinAlgError:
                err[:, i] = np.inf
    k = len(LAMBDAS_METHODS)
    lam = [LAMBDAS_METHODS[i] for i in err[:, :k].argmin(1)]
    beta = np.linalg.solve(G + lam[0] * P, B)
    beta_f = np.linalg.solve(G[:402, :402] + lam[0] * penalty(402, [201]), B[:402])
    fixed = np.asarray(A[:, :402].sum(1)).ravel() > 0
    full = ((Y - A @ beta)[fixed] ** 2).sum(0)
    only = ((Y - A[:, :402] @ beta_f)[fixed] ** 2).sum(0)
    return {"beta": beta.astype(np.float32), "lambda": lam, "lambda_code": [LAMBDAS_CODE[i] for i in err.argmin(1)],
            "sse_full": full, "sse_fixed": only, "n_error": int(fixed.sum()), "n_samples": n,
            "removed": 1 - n / active.sum()}


# --- epochs --------------------------------------------------------------------------------------------------------

def epochs(x: np.ndarray, at: np.ndarray, start: int, stop: int) -> np.ndarray:
    return np.stack([x[:, a + start:a + stop] for a in at])

[... 350 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/hassall-2022; python3 - > $TMPDIR/nb.txt <<'E'
import json
nb=json.load(open('reproduce_hassall_2022.ipynb'))
for i,c in enumerate(nb['cells']): print(f"=== {i} {c['cell_type']} {c['metadata'].get('tags','')}\n"+''.join(c['source']))
E
wc $TMPDIR/nb.txt; echo $TMPDIR; head -c 28000 $TMPDIR/nb.txt
```

```
1031  9744 71140 /tmp/claude-1001/nb.txt
/tmp/claude-1001
=== 0 markdown 
# Reproducing Hassall et al. (2022) from OpenNeuro ds004200: production and perception

Paper. Hassall CD, Harley J, Kolling N, Hunt LT (2022). Temporal scaling of human scalp-recorded potentials. *PNAS*.
[doi:10.1073/pnas.2214638119](https://doi.org/10.1073/pnas.2214638119). The claims were written from the full text in PubMed
Central (PMC9618087) and the SI Appendix.

Dataset. [OpenNeuro ds004200](https://openneuro.org/datasets/ds004200/versions/1.0.1), version 1.0.1
(doi:10.18112/openneuro.ds004200.v1.0.1). The paper cites 1.0.0. Version 1.0.1 is the newest and the one the registry asked for.
The two differ in `CHANGES` and `dataset_description.json` only (the author list was added), which the data check below shows, so
the data are the ones the paper cites.

What the dataset holds. EEG (37 channels, 1,000 Hz) and behaviour of 20 participants who did a temporal production and a
temporal perception task in one session. The paper's other two tasks are elsewhere: decision making in OpenNeuro ds002734, tested
in `decision_making.ipynb`, and prediction in Dryad 5vb8h, whose files could not be downloaded (shown there).

Method. `temporal_scaling.py` holds the preprocessing and the measures, written from the Methods and from the paper's code
(github.com/chassall/temporalscaling, commit 8d7b8a4). The steps are resampling to 200 Hz, filters of 0.1 to 20 Hz and 48 to 52 Hz,
[... 377 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +27800 $TMPDIR/nb.txt | head -c 28000
```

```
The cluster test is run once here for the claims below: the baselined scaled component of the 20 participants, 1,000 sign flips,
the claim's own seed for the flips. Draw k uses seed k of the claim for the flips and draw k of the pipeline (ICA order and
cross-validation folds).
=== 29 code 
nb = ts.neighbours(ch)
CLAIM = {"production": "fig3a-scaled-component-production", "P1": "fig3b-scaled-component-perception", "P2": "fig3b-scaled-component-perception"}
print("Clusters:", {CENTRE[n]: nb[CENTRE[n]] for n in ("production", "P1")})


def one_test(job):
    reading, k, alpha = job
    return ts.cluster_test(component(DRAWS[k], reading, "scaled"), ch, nb, alpha, ts.seeds(CLAIM[reading])[k])


jobs = [(n, k, ALPHA[n]) for n in READINGS for k in range(5)] + [(n, 0, 0.05) for n in READINGS]
with ProcessPoolExecutor(4) as pool:
    TESTS = dict(zip(jobs, pool.map(one_test, jobs)))


def percent(extent, n=ts.N_SCALED):
[... 402 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +55700 $TMPDIR/nb.txt
```

```
for e in "abc"})
by_draw("fig5d", lambda k: "reproduced" if all(ts.rm_anova(scores(k, e))["p"] < 0.05 and (np.diff(scores(k, e).mean(0)) < 0).all() for e in "abc") else "not all three readings")
fig, ax = plt.subplots(figsize=(6, 2.8), constrained_layout=True)
for j, (e, colour) in enumerate(zip("abc", (BLUE, ORANGE, AQUA))):
    m, h = ts.mean_ci(scores(0, e))
    ax.errorbar(np.arange(3) + 0.07 * (j - 1), m, h, color=colour, marker="o", label=f"({e}), {len(ELECTRODES[e])} electrodes in the PCA")
ax.plot(np.arange(3) + 0.15, [11.56, -1.06, -11.50], "D", color=INK, ms=5, label="paper, SI Table 6")
ax.axhline(0, color="#c2c2c2", lw=1); ax.set(xticks=range(3), xticklabels=["early", "on time", "late"], title="PC2 score by response-time bin, mean and 95% CI"); ax.legend(fontsize=8)
plt.show()
=== 61 markdown 
**Result: reproduced.** The PC2 score falls from early to on time to late under all three readings of the electrodes: (a) 13.12, -5.02,
-12.60, F(2, 38) = 10.18, p = 0.00029; (b) 9.91, -4.79, -10.40, F = 8.10, p = 0.0012; (c) 6.48, -7.76, -9.14, F = 5.20, p = 0.01. The
paper has 11.56, -1.06, -11.50 and F = 6.18, p = 0.005. Over the five draws the largest p is 0.0103.
=== 62 markdown 
### fig5-pc1-pc2-shapes

> In the scaled-only EEG of the production task, the first principal component has the shape of the scaled-time component and the
> second that of its temporal derivative, in each of the three intervals. (Results, paragraph 5; SI Fig. 4, top row)
=== 63 code ['claim:fig5-pc1-pc2-shapes']
def shapes(k, e, i):
[... 198 more lines not kept]
```

**Agent calls Bash**

```bash
cd  date -u; wc claims/hassall-2022.yaml; head -c 29000 claims/hassall-2022.yaml
```

```
Tue Dec 29 08:27:38 UTC 2026
  918  9746 62639 claims/hassall-2022.yaml
# Claims for Hassall et al. (2022), PNAS, "Temporal scaling of human scalp-recorded
# potentials", doi:10.1073/pnas.2214638119, on OpenNeuro ds004200.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-29, protocol as stated in docs/protocol.md.
#
# Text read: the published article as served by PubMed Central (PMC9618087, open access JATS):
# main text, figure legends and Methods; and the SI Appendix (PDF, 11 pages: Supplementary Tables
# 1 to 8 and Supplementary Figures 1 to 9). The main figures themselves were not supplied, only
# their legends. The SI is in the PDF only, so claims_check.py, run on the main text alone, lists
# the confidence intervals of the SI tables as "confirm by reading"; they were checked against text
# extracted from the PDF. "SI Table" and "SI Fig." below mean the SI Appendix.
#
# Code read: https://github.com/chassall/temporalscaling (the paper's link), commit
# 8d7b8a4c3eadeb6776aebe0b50c8a7953b139a7a. MATLAB: simulations/, statsandfigures/,
# task1-2_productionperception/ (this dataset), task3_prediction/ and task4_dm/. File names below
# are from task1-2_productionperception/ and statsandfigures/ unless said otherwise. The code calls
# production "do" and perception "judge". It lacks the function myrsquare, which computes the
# scaling index.
[... 430 more lines not kept]
```

**Agent calls Bash**

```bash
cd  tail -c +29000 claims/hassall-2022.yaml | head -c 29500; ls executed 2>/dev/null; ls executed/hassall-2022 2>/dev/null; nproc; free -g | head -2; cat docs/agents/author-revise-1.md 2>/dev/null; ls docs docs/agents
```

```
<persisted-output>
Output too large (29.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/cc9ca185-8f8f-4151-8df0-0bf8c811100b/tool-results/b80agoord.txt

Preview (first 2KB):
 production cue 84 to
    124 ms and response 0 to 40 ms, perception cue and probe 84 to 124 ms, and for the scaled
    component the significant windows. Baselines as in the header. The measure is open, and two are
    run. (a) The spatial correlation over the 32 channels of a task's scaled map with each of its
    fixed maps is lower than the correlation between the scaled maps of the two tasks. (b) The
    channel of largest absolute voltage of the scaled map differs from that of each fixed map.
    Reproduced when both hold for all four fixed maps; partially reproduced when they hold for some.
    Perception is run under P1 and P2 (header).
- id: fig3cd-scaled-negative-central
  statement: The scaled-time components of the prediction and decision-making tasks share a negative
    polarity and a central scalp distribution.
  source: Results, paragraph 3 ("In all four tasks"); Figure 3C and 3D, right column
  quote: The observed scaled-time components shared a common polarity (negative) and scalp
    distribution (central).
  data: elsewhere
  where: Dryad doi:10.5061/dryad.5vb8h (prediction); OpenNeuro ds002734 version 1.0.2, doi:10.18112/openneuro.ds002734.v1.0.2 (decision making)
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +31500 claims/hassall-2022.yaml | head -c 19000
```

```
and (b) given there, over
    the channels of each task (for (a), the channels both tasks have). Windows and baselines from
    figures_f3_sf5_sf6_sf7_rerps.m and task4_dm/analysis_01_dm_rerp.m. Windows are prediction cue 350
    to 550 ms and target -60 to 135 ms, decision-making cue 455 to 610 ms and decision -25 to 65 ms,
    and the significant windows for the scaled components. Baselines are -200 to 0 ms for the cue, -800
    to -600 ms for the target and -800 to -750 ms for the decision. Reproduced when both measures
    hold for all four fixed maps; partially reproduced when they hold for some.
- id: fig3-model-fit-production
  statement: In the production task a model with a scaled-time component fits the EEG better than a
    model with fixed-time components only.
  source: Results, paragraph 3 ("In all four tasks"); SI Table 8
  quote: For each task, including a scaled-time component improved model fit compared with a model with
    fixed-time components only ... t (19) = −3.97, P < 0.001, Cohen’s d = −0.89
  statistics:
  - about: error of the full model minus that of the fixed-only model
    test: t test (one sample on the paired differences, as in the code)
    statistic: t(19) = -3.97, Cohen's d = -0.89
    p: 0.001
    p_relation: "<"
    n: 20 participants
[... 263 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +50000 claims/hassall-2022.yaml; ls executed 2>/dev/null; ls -la executed/hassall-2022 2>/dev/null; nproc; free -g | head -2; ls docs docs/agents; cat papers/datasets/hassall-2022.yaml; git status --short | head
```

```
rance: 1.82, unit: "%"}
  - {quantity: "variance explained by PC1, long", value: 89.68, tolerance: 3.13, unit: "%"}
  - {quantity: "variance explained by PC2, long", value: 4.23, tolerance: 1.32, unit: "%"}
  criterion: The mean over participants of the variance explained in the PCA of
    fig5d-pc2-response-time. The number depends on how many electrodes enter the PCA, where the
    paper gives more than one account (readings a to c there). Reproduced when all six values are
    within tolerance under one of them, partially reproduced when the three PC1 values are.
- id: sifig4-pc2-shifts-latency
  statement: In the production task, adding the second principal component to the first moves the peak
    of the scaled-time activity earlier and subtracting it moves the peak later.
  source: SI Fig. 4, bottom row; Results, paragraph 5
  quote: Crucially, adding or subtracting the second principal component captures variation in the
    latency of the scaled-time component ( SI Appendix , Fig. 4 ).
  depends_on:
  - fig5-pc1-pc2-shapes
  criterion: From the PCA of fig5d-pc2-response-time, the mean PC1 projection plus a multiple of the
    mean PC2 loading, both smoothed with a 25-point moving mean (Methods, PCA;
    analysis_06_pca.m). The multiples are the average minimum and maximum PC2 score of each
    interval, computed here, and also the paper's own ranges (-21 to 15 short, -41 to 38 medium, -40
    to 55 long). The code takes the PC1 projection as the mean, and the PC2 scores as the minimum and
[... 204 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/agents/author-revise*.md 2>/dev/null | head -80; grep -ln "verifications:" attempts/*.yaml | head -3; grep -n "verif\|proposed" -r tools/*.py schema* 2>/dev/null | head -60; tail -60 transcripts/hassall-2022/author.md | cut -c1-600
```

```
You are the author of the reproduction attempt `{attempt}` (entry `entries/{entry}`) in the reproduction registry, checked out in the current directory. The verifier has reviewed the changes you proposed after round 2; its round-3 report is `{report}`. Follow docs/protocol.md, step 6.

For each proposed change the verifier agreed with, set the claim's `outcome` (and `blocked_by`) to the proposed one and remove `proposed`. For each it did not agree with, keep the outcome and leave `proposed` with the verifier's view added to its reason. Change nothing else in the outcomes. Update the notebook's conclusions and summary, the entry README and the attempt notes to match, re-run with `python tools/entry.py all entries/{entry}`, and record round 3 under `verifications` with one result for each claim the verifier reviewed: whether it agreed, the outcome it would give, its reason in its own words, and your response. Do not commit or push: the workflow commits your changes.

Write prose plainly: no em dashes, never the word "rather". YAML plain scalars must not contain ": ".

Your final message is a short report of which outcomes changed and which proposals stand.

Run every command in the foreground and wait for it to finish: the run ends when you stop, and anything still running is lost. Before a command that may take long, time it on a subset and estimate the whole (docs/protocol.md, "Develop on a subset").
You are the author of the reproduction attempt `{attempt}` (entry `entries/{entry}`) in the reproduction registry, checked out in the current directory. An independent verifier has reviewed it; its round-{round} report is `{report}`. Follow docs/protocol.md, step 6 ("Hand over for verification") and the rules it refers to.

For each point in the report: fix what it found, or say why not. Add any output it asked for. Where it disagrees with an outcome, either change the outcome and say why, or keep it and record the disagreement. In round 2, no outcome may change: if you
[... 129 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/code && cd $TMPDIR/code && B=https://raw.githubusercontent.com/chassall/temporalscaling/8d7b8a4c3eadeb6776aebe0b50c8a7953b139a7a
curl -s "https://api.github.com/repos/chassall/temporalscaling/git/trees/8d7b8a4c3eadeb6776aebe0b50c8a7953b139a7a?recursive=1" | python3 -c "
import json,sys
for t in json.load(sys.stdin)['tree']: print(t['path'],t.get('size'))" | grep -v "private/.*ft_\|uf_toolbox" | head -120
for f in task1-2_productionperception/analysis_03_prep.m task1-2_productionperception/analysis_05_rerps.m task1-2_productionperception/analysis_06_pca.m task4_dm/analysis_04_sf_and_beh.m task4_dm/analysis_02_dm_pca.m task4_dm/analysis_01_dm_rerp.m statsandfigures/figures_sf9_VIF.m statsandfigures/figures_f3_sf5_sf6_sf7_rerps.m statsandfigures/figures_f5_pca.m; do curl -sfO $B/$f || echo fail $f; done; ls -la
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd  mkdir -p $TMPDIR/si; pdftoppm -r 110 -png paper/*.pdf $TMPDIR/si/p 2>&1 | head; ls $TMPDIR/si; python3 - > $TMPDIR/out.txt <<'E'
import json
for f in ('reproduce_hassall_2022','decision_making'):
    nb=json.load(open(f'executed/hassall-2022/{f}.ipynb'))
    for i,c in enumerate(nb['cells']):
        if c['cell_type']!='code': continue
        print('=====',f,i)
        for o in c['outputs']:
            print(''.join(o.get('text',[]))if 'text' in o else '')
E
wc $TMPDIR/out.txt; head -c 1500 $TMPDIR/out.txt; grep -n "=====" $TMPDIR/out.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/code; sed -n 1,260p analysis_06_pca.m
```

```
% Run PCA on residual EEG
% Also does figures - may move this to a separate script
%
% Project: Temporal Scaling
% Other m-files required: EEGLAB, subtightplot.m, makefigure.m

% Author: Cameron Hassall, Department of psychiatry, University of Oxford
% email address: [removed: an e-mail address]
% Website: http://www.cameronhassall.com
% March 2020; Last revision: 12-Jul-2022

close all; clear all; clc; rng(41); % for reproducibility

% Set data and results folders (change as needed)
dataFolder = '[removed: a home directory path]/OneDrive - Nexus365/Projects/2020_EEG_TimeEstimationTS_Hassall/task1-2_productionperception/data';
resultsFolder = '[removed: a home directory path]/OneDrive - Nexus365/Projects/2020_EEG_TimeEstimationTS_Hassall/results';

% Analysis settings: 'full', 'fixed', or 'scaled'
whichAnalysis = 'scaled'; % 'full' EEG, 'fixed' only (scaled regressed out), 'scaled' only (fixed regressed out)

[... 242 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; cat analysis_05_rerps.m
```

```
% Load preprocessed EEG and make regression ERPs (rERPs)
%
% Project: Temporal Scaling
% Other m-files required: EEGLAB, basicrap.m, pinv_reg.m

% Author: Cameron Hassall, Department of psychiatry, University of Oxford
% email address: [removed: an e-mail address]
% Website: http://www.cameronhassall.com
% March 2020; Last revision: 12-Jul-2022

close all; clear all; clc; rng(41); % for reproducibility

% Set data and results folders (change as needed)
dataFolder = '[removed: a home directory path]/OneDrive - Nexus365/Projects/2020_EEG_TimeEstimationTS_Hassall/task1-2_productionperception/data';
resultsFolder = '[removed: a home directory path]/OneDrive - Nexus365/Projects/2020_EEG_TimeEstimationTS_Hassall/results';

% Task flag ('production' or 'perception')
whichTask = 'perception';
probeTimes = [0.512 0.64 0.8 1 1.25; 1.056 1.32 1.65 2.0625 2.5781; 1.6 2 2.5 3.125 3.9063];
subconditions = {'very early','early','on time','late','very late'};
[... 492 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; cat figures_sf9_VIF.m analysis_04_sf_and_beh.m analysis_03_prep.m; grep -n "ciA\|Artifact\|artifact\|/ *length\|tinv" figures_f3_sf5_sf6_sf7_rerps.m | head -40; grep -n -i "NFPz\|FPz" analysis_0*.m; which mutool gs convert; python3 -c "import fitz"
```

```
Exit code 1
% Supplementary Figure 9, Variance Inflation Factor
%
% Other m-files required: subtightplot, plot_settings

% Author: Cameron Hassall, Department of Psychiatry, University of Oxford
% email address: [removed: an e-mail address]
% Website: http://www.cameronhassall.com
% 25-Aug-2022

% Other files neededed: unfold toolbox

init_unfold(); % Needed for uf_vif;
close all; clear all; clc;

resultsFolder = '[removed: a home directory path]/OneDrive - Nexus365/Projects/2020_EEG_TimeEstimationTS_Hassall/results';
tiffFolder = '[removed: a home directory path]/OneDrive - Nexus365/Projects/2020_EEG_TimeEstimationTS_Hassall/figures/tiffs';
tiffRes = '-r600';
whichTask = 'dm';

[... 222 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 20,122p $TMPDIR/out.txt; sed -n 359,480p $TMPDIR/out.txt; sed -n 547,560p $TMPDIR/out.txt; sed -n 716,812p $TMPDIR/out.txt; sed -n 1037,1050p $TMPDIR/out.txt
```

```
sub-14  1000.0        37     49.2    Common   18.2                180                180               2         57              4/360
sub-15  1000.0        37     46.6    Common   17.4                180                180               2         63             27/360
sub-16  1000.0        37     49.3    Common   19.9                180                180               1         57             23/360
sub-17  1000.0        37     43.2    Common   15.2                180                180               2         58              5/360
sub-18  1000.0        37     49.2    Common   18.0                180                180               2         58              2/360
sub-19  1000.0        37     39.7    Common   32.0                180                180               1         58              4/360
sub-20  1000.0        37     48.3    Common   27.2                180                180               1         58              1/360

sd_uV: median over the 32 channels of the SD of the cleaned EEG, windows with artifacts left out

Behaviour, all rows: 7080 (block 1 to 3 production, 4 to 6 perception; short, medium, long)
       rows  participants  RT_min  RT_median  RT_max
block                                               
1      1180            20   0.003      0.780  64.011
2      1180            20   0.002      1.618  45.534
3      1180            20   0.002      2.343  15.504
4      1180            20     NaN        NaN     NaN
5      1180            20     NaN        NaN     NaN
6      1180            20     NaN        NaN     NaN

[... 326 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; sed -n 255,430p analysis_06_pca.m; echo ------; sed -n 40,130p analysis_04_sf_and_beh.m; echo -----; sed -n 20,140p analysis_02_dm_pca.m
```

```
for b = 1:nQuantiles+1
        theseTrials = theseCategories == b;
        
        for c = 1:3
            thisEEG = eEEG{c};
            badTrials = find_artifacts(thisEEG);
            binAverages{c,b} = mean(thisEEG.data(pcaChannels,:,theseTrials(:,c)' & ~badTrials),3);
            allBinAverages{iParticipant,c,b} = mean(thisEEG.data(pcaChannels,:,theseTrials(:,c)' & ~badTrials),3);
            binCount{c,b} = sum(theseTrials(:,c));
        end
        
    end
    
    % Do PCA
    pcaScores = [];
    pcaCoeff = {};
    pcaScore = {};
    for c = 1:3
        
        pcaData = [];
[... 371 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n "PCA\|principal\|Table 5\|variance" paper/*.txt | cut -c1-1500 | head -30; ls executed/hassall-2022/.venv/bin | head -40; executed/hassall-2022/.venv/bin/python -c "import pypdf" ; python3 -c "import pypdf; print('pypdf')"; which uv pip node
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  sed -n 1,80p tools/entry.py; grep -n "def check\|verifications\|agrees\|needs_verif" tools/entry.py | head -40; sed -n '/^verifications/,$p' attempts/adams-2017-01.yaml | head -70; cat questions/README.md; head -50 questions/adams-2017.yaml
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
[... 181 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; uv venv -q pdfenv && uv pip install -q --python pdfenv/bin/python pymupdf && pdfenv/bin/python - <<'E'
import fitz,glob
d=fitz.open(glob.glob('paper/*.pdf')[0])
for i,p in enumerate(d):
    t=p.get_text()
    print(i,t[:100].replace('\n',' '))
    p.get_pixmap(dpi=170).save(f'si/p{i+1}.png')
E
sed -n 95,200p code/analysis_01_dm_rerp.m; sed -n 60,140p transcripts/hassall-2022/verifier-1.md | cut -c1-400 | head -20
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/dev $TMPDIR/cache; cat > $TMPDIR/dev/cache.py <<'E'
import sys,time,resource; sys.path.insert(0,'entries/hassall-2022')
import temporal_scaling as ts, numpy as np, os
from concurrent.futures import ProcessPoolExecutor
C=os.environ['TMPDIR']+'/cache/'
files=ts.snapshot(); seed=ts.seeds("fig3a-scaled-component-production")[0]
def go(s):
    from threadpoolctl import threadpool_limits
    with threadpool_limits(1):
        d=ts.load_filtered(files,s); beh=ts.read_beh(files,s); tr=ts.trials(d,beh)
        rng=np.random.default_rng(seed); 
        c=ts.clean(d,int(rng.integers(2**32)))
        np.savez(C+s,x=c['data'].astype('f4'),x0=d['data'].astype('f4'),ch=d['channels'],theta=d['theta'],radius=d['radius'],
          **{f'{t}_{k}':v for t in tr for k,v in tr[t].items()},p_eye=c['p_eye'])
    return s,resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
if __name__=='__main__':
    t=time.time()
    with ProcessPoolExecutor(4) as p:
        for r in p.map(go,ts.SUBJECTS): print(r,round(time.time()-t),flush=True)
E
cd  time executed/hassall-2022/.venv/bin/python $TMPDIR/dev/cache.py; ls -la $TMPDIR/cache | head -5; df -h $TMPDIR | tail -1
```

```
[0;93m2026-12-29 08:29:00.852039823 [W:onnxruntime:Default, device_discovery.cc:95 GetPciBusId] Skipping pci_bus_id for PCI path at "/sys/devices/LNXSYSTM:00/LNXSYBUS:00/ACPI0004:00/MSFT1000:00/5620e0c7-8062-4dce-aeb7-520c7ef76171" because filename "5620e0c7-8062-4dce-aeb7-520c7ef76171" did not match expected pattern of [0-9a-f]+:[0-9a-f]+:[0-9a-f]+[.][0-9a-f]+[m
[0;93m2026-12-29 08:29:04.800851910 [W:onnxruntime:Default, device_discovery.cc:95 GetPciBusId] Skipping pci_bus_id for PCI path at "/sys/devices/LNXSYSTM:00/LNXSYBUS:00/ACPI0004:00/MSFT1000:00/5620e0c7-8062-4dce-aeb7-520c7ef76171" because filename "5620e0c7-8062-4dce-aeb7-520c7ef76171" did not match expected pattern of [0-9a-f]+:[0-9a-f]+:[0-9a-f]+[.][0-9a-f]+[m
[0;93m2026-12-29 08:29:06.541799243 [W:onnxruntime:Default, device_discovery.cc:95 GetPciBusId] Skipping pci_bus_id for PCI path at "/sys/devices/LNXSYSTM:00/LNXSYBUS:00/ACPI0004:00/MSFT1000:00/5620e0c7-8062-4dce-aeb7-520c7ef76171" because filename "5620e0c7-8062-4dce-aeb7-520c7ef76171" did not match expected pattern of [0-9a-f]+:[0-9a-f]+:[0-9a-f]+[.][0-9a-f]+[m
[0;93m2026-12-29 08:29:06.560366831 [W:onnxruntime:Default, device_discovery.cc:95 GetPciBusId] Skipping pci_bus_id for PCI path at "/sys/devices/LNXSYSTM:00/LNXSYBUS:00/ACPI0004:00/MSFT1000:00/5620e0c7-8062-4dce-aeb7-520c7ef76171" because filename "5620e0c7-8062-4dce-aeb7-520c7ef76171" did not match expected pattern of [0-9a-f]+:[0-9a-f]+:[0-9a-f]+[.][0-9a-f]+[m
('sub-01', 1027276) 32
('sub-02', 847372) 32
('sub-03', 1084592) 32
('sub-04', 1065712) 32
('sub-05', 1384228) 49
('sub-06', 1183860) 52
('sub-07', 1147620) 56
('sub-08', 1177412) 56
('sub-09', 1384228) 105
('sub-10', 1183860) 105
('sub-11', 1477924) 105
('sub-12', 1373784) 105
('sub-13', 1183860) 105
('sub-14', 1422208) 105
('sub-15', 1477924) 108
('sub-16', 1418828) 129
[... 14 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/si/p11.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/si/p6.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/pca.py <<'E'
import sys,time,os; sys.path.insert(0,'entries/hassall-2022')
import temporal_scaling as ts, numpy as np
from concurrent.futures import ProcessPoolExecutor
C=os.environ['TMPDIR']+'/cache/'
EL={"a":["FC1","FCz","FC2","Cz","CP1","CPz","CP2"],"b":["P3","CP5","CP1"],"c":None}
def pcs(y,z,ch,trim=True,base=(0,17),art=True):
    cue,end,cond,rt=z['production_cue'],z['production_end'],z['production_cond'],z['production_beh_s']
    out=np.zeros((3,3,2)); n=np.zeros((3,3))
    for k,T in enumerate(ts.TARGETS):
        s=cond==k; ep=ts.epochs(y,cue[s],0,round(T*200)); ep=ep-ep[:,:,base[0]:base[1]].mean(2,keepdims=True)
        r=rt[s]; ok=(r>=.2)&(r<=5)
        if art: ok&=~ts.find_artifacts(ep)
        b=ts.rt_bins(r[ok]); m=np.stack([ep[ok][b==q].mean(0) for q in range(3)]); n[k]=[(b==q).sum() for q in range(3)]
        for j,e in enumerate('abc'):
            i=range(len(ch)) if e=='c' else [ch.index(c) for c in EL[e]]
            out[k,j]=ts.pca_uncentred(np.concatenate([m[q][i] for q in range(3)]))[2]
    return out,n
def go(s):
    from threadpoolctl import threadpool_limits
    with threadpool_limits(1):
        z=np.load(C+s+'.npz'); ch=list(z['ch']); res={}
        cue,end=z['production_cue'],z['production_end']
        rt=(end-cue)/200
        for name in ('x','x0'):
            x=z[name].astype(float); X=ts.design(x.shape[1],cue,end,end,330,False)
            slow=np.zeros(x.shape[1],bool)
            for a,b in zip(cue[(rt<.2)|(rt>5)],end[(rt<.2)|(rt>5)]): slow[a-40:b+41]=True
            bad=ts.basicrap(x)|slow
            use=(np.asarray(abs(X).sum(1)).ravel()>0)&~bad
            A=X[use];G=(A.T@A).toarray();B=A.T@x[:,use].T
            for lam in (1e4,) if name=='x0' else (1e3,1e4,1e5,1e6):
                beta=np.linalg.solve(G+lam*ts.penalty(732,[201,402]),B)
                y=x-(X[:,:402]@beta[:402]).T
                res[name,lam],n=pcs(y,z,ch)
                if lam==1e4:
                    res[name,'pred']=pcs((X[:,402:]@beta[402:]).T,z,ch,art=False)[0]
                    res[name,'fixed']=pcs(x-(X[:,402:]@beta[402:]).T,z,ch)[0]
                    res[name,'full']=pcs(x,z,ch)[0]
                    res[name,'noart']=pcs(y,z,ch,art=False)[0]
                    res[name,'avgref']=pcs(y-y.mean(0),z,ch)[0]
                    if name=='x': res['n']=n
        v=lambda c,e:ts.vif(ts.design(x.shape[1],c,e,e,330,False))
        k=(rt>=.2)&(rt<=5)
        res['vif']=v(cue,end); res['vif_trim']=v(cue[k],end[k])
    return res
if __name__=='__main__':
    t=time.time()
    with ProcessPoolExecutor(4) as p: R=list(p.map(go,ts.SUBJECTS))
    import pickle; pickle.dump(R,open(C+'pca.pkl','wb'))
    for k in R[0]:
        if k=='n': print('n',np.array([r['n'] for r in R]).min((0)),np.array([r['n'] for r in R]).mean(0).round(1)); continue
        if str(k).startswith('vif'):
            m=np.mean([r[k] for r in R],0); print(k,m.max().round(2),[m[a:b].max().round(2) for a,b in((0,201),(201,402),(402,732))],[r[k].max().round(1) for r in R]); continue
        a=np.array([r[k] for r in R]); print(k,'PC1 abc x short med long',a.mean(0)[...,0].T.round(1).tolist(),'PC2',a.mean(0)[...,1].T.round(1).tolist())
    print(time.time()-t)
E
cd  time executed/hassall-2022/.venv/bin/python $TMPDIR/dev/pca.py
```

```
Exit code 1
concurrent.futures.process._RemoteTraceback: 
"""
Traceback (most recent call last):
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/concurrent/futures/process.py", line 255, in _process_worker
    r = call_item.fn(*call_item.args, **call_item.kwargs)
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/concurrent/futures/process.py", line 204, in _process_chunk
    return [fn(*args) for args in chunk]
            ~~^^^^^^^
  File "/tmp/claude-1001/dev/pca.py", line 34, in go
    res[name,lam],n=pcs(y,z,ch)
                    ~~~^^^^^^^^
  File "/tmp/claude-1001/dev/pca.py", line 13, in pcs
    b=ts.rt_bins(r[ok]); m=np.stack([ep[ok][b==q].mean(0) for q in range(3)]); n[k]=[(b==q).sum() for q in range(3)]
  File "entries/hassall-2022/temporal_scaling.py", line 437, in rt_bins
    return np.searchsorted(np.quantile(rt, [1 / 3, 2 / 3], method="hazen"), rt, side="left")
                           ~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "executed/hassall-2022/.venv/lib/python3.13/site-packages/numpy/lib/_function_base_impl.py", line 4509, in quantile
    return _quantile_unchecked(
        a, q, axis, out, overwrite_input, method, keepdims, weights, weak_q)
[... 45 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import os
p=os.environ['TMPDIR']+'/dev/pca.py'; s=open(p).read()
s=s.replace("        b=ts.rt_bins(r[ok]);","        if ok.sum()<9: out[k]=np.nan; continue\n        b=ts.rt_bins(r[ok]);")
s=s.replace("a.mean(0)","np.nanmean(a,0)")
s=s.replace("    out=np.zeros((3,3,2)); n","    out=np.zeros((3,3,3)); n")
s=s.replace("            out[k,j]=ts.pca_uncentred(np.concatenate([m[q][i] for q in range(3)]))[2]","            c_,s_,v_=ts.pca_uncentred(np.concatenate([m[q][i] for q in range(3)])); out[k,j]=[*v_,(s_[:,0].mean()*c_[:,0]).min()]")
s=s.replace("np.nanmean(a,0)[...,1].T.round(1).tolist())","np.nanmean(a,0)[...,1].T.round(1).tolist(),'PC1 proj min uV',np.nanmean(a,0)[...,2].T.round(1).tolist(), 'nan',int(np.isnan(a[:,:,0,0]).sum()))")
open(p,'w').write(s)
E
time executed/hassall-2022/.venv/bin/python $TMPDIR/dev/pca.py
```

```
('x', 1000.0) PC1 abc x short med long [[82.1, 80.7, 81.9], [84.3, 81.8, 83.7], [82.0, 81.3, 83.1]] PC2 [[10.1, 10.5, 9.4], [8.9, 10.1, 9.0], [7.7, 8.3, 6.8]] PC1 proj min uV [[-5.7, -6.9, -8.3], [-5.7, -6.7, -8.2], [-4.0, -4.7, -5.6]] nan 0
('x', 10000.0) PC1 abc x short med long [[79.1, 78.6, 80.1], [80.2, 77.9, 81.2], [75.2, 75.6, 78.3]] PC2 [[11.8, 11.8, 10.4], [11.4, 12.5, 10.4], [10.4, 10.3, 8.5]] PC1 proj min uV [[-4.9, -5.8, -7.4], [-4.5, -5.1, -6.9], [-3.3, -3.8, -4.9]] nan 0
('x', 'pred') PC1 abc x short med long [[86.2, 88.1, 87.6], [88.5, 89.2, 88.5], [87.9, 88.1, 86.4]] PC2 [[10.4, 8.6, 8.7], [8.6, 8.0, 8.5], [8.0, 8.1, 9.2]] PC1 proj min uV [[-4.6, -4.9, -5.0], [-4.3, -4.5, -4.7], [-3.1, -3.2, -3.3]] nan 0
('x', 'fixed') PC1 abc x short med long [[75.6, 77.1, 73.4], [73.4, 74.2, 73.2], [70.7, 73.6, 68.7]] PC2 [[16.1, 11.7, 13.9], [17.0, 14.3, 14.3], [15.2, 10.4, 12.8]] PC1 proj min uV [[-5.8, -4.9, -5.2], [-4.4, -3.9, -4.2], [-4.1, -3.4, -3.5]] nan 0
('x', 'full') PC1 abc x short med long [[86.2, 82.1, 82.1], [83.9, 81.0, 84.1], [81.3, 77.4, 78.3]] PC2 [[9.0, 10.1, 10.0], [9.5, 11.0, 9.1], [8.6, 9.4, 8.9]] PC1 proj min uV [[-8.1, -8.1, -9.2], [-6.9, -7.0, -8.3], [-5.7, -5.6, -6.3]] nan 0
('x', 'noart') PC1 abc x short med long [[80.6, 79.5, 79.9], [80.2, 78.3, 79.9], [77.4, 76.7, 79.6]] PC2 [[11.2, 11.6, 10.3], [11.4, 12.5, 11.3], [9.5, 10.3, 8.0]] PC1 proj min uV [[-5.1, -6.5, -7.1], [-4.5, -5.2, -6.3], [-3.5, -4.2, -4.5]] nan 0
('x', 'avgref') PC1 abc x short med long [[77.8, 79.2, 81.1], [71.7, 73.0, 79.3], [71.5, 71.5, 77.3]] PC2 [[9.1, 9.0, 8.3], [11.5, 12.4, 9.4], [8.6, 9.5, 7.7]] PC1 proj min uV [[-1.6, -2.1, -2.2], [-1.2, -1.5, -2.0], [-0.0, -0.0, -0.0]] nan 0
n [[13. 14. 13.]
 [13. 13. 13.]
 [13. 14. 13.]] [[19.2 19.  19.2]
 [18.8 18.7 18.8]
 [18.6 18.5 18.6]]
('x', 100000.0) PC1 abc x short med long [[75.0, 72.7, 75.8], [72.5, 70.6, 75.9], [68.1, 67.1, 72.0]] PC2 [[14.8, 15.6, 13.0], [15.3, 17.0, 13.4], [13.3, 14.0, 10.9]] PC1 proj min uV [[-
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/pca2.py <<'E'
from pca import *
def go2(s):
    from threadpoolctl import threadpool_limits
    with threadpool_limits(1):
        z=np.load(C+s+'.npz'); ch=list(z['ch']); res={}
        cue,end=z['production_cue'],z['production_end']; rt=(end-cue)/200
        x=z['x'].astype(float); X=ts.design(x.shape[1],cue,end,end,330,False)
        slow=np.zeros(x.shape[1],bool)
        for a,b in zip(cue[(rt<.2)|(rt>5)],end[(rt<.2)|(rt>5)]): slow[a-40:b+41]=True
        bad=ts.basicrap(x)|slow; act=np.asarray(abs(X).sum(1)).ravel()>0
        for nm,b_ in (('bad',bad),('nobad',slow)):
            A=X[act&~b_];G=(A.T@A).toarray();B=A.T@x[:,act&~b_].T
            for lam in (0.001,1,100,300,1000,1e4):
                beta=np.linalg.solve(G+lam*ts.penalty(732,[201,402]),B)
                y=x-(X[:,:402]@beta[:402]).T
                res[nm,lam]=pcs(y,z,ch)[0]
        v=lambda k:ts.vif(ts.design(x.shape[1],cue[k],end[k],end[k],330,False)).max() if k.sum() else np.nan
        res['v']=[v(rt>-1),v(rt>=.2),v(rt<=5),v((rt>=.2)&(rt<=5)),v(rt<=10),v(rt<=20)]
    return res
if __name__=='__main__':
    with ProcessPoolExecutor(4) as p: R=list(p.map(go2,ts.SUBJECTS))
    for k in R[0]:
        a=np.array([r[k] for r in R])
        if k=='v': print('max vif: all, >=.2, <=5, both, <=10, <=20',a.mean(0).round(2)); print(a.round(1)); continue
        print(k,'PC1',a.mean(0)[...,0].T.round(1).tolist(),'PC2',a.mean(0)[...,1].T.round(1).tolist(),'min',a.mean(0)[...,2].T.round(1).tolist())
E
cd  time executed/hassall-2022/.venv/bin/python $TMPDIR/dev/pca2.py
```

```
('bad', 0.001) PC1 [[85.8, 84.2, 86.7], [88.3, 87.2, 86.9], [88.8, 87.9, 89.3]] PC2 [[7.9, 9.0, 6.8], [6.4, 7.1, 7.0], [5.0, 5.8, 4.5]] min [[-8.3, -9.9, -10.9], [-8.7, -10.0, -11.3], [-6.2, -6.9, -7.5]]
('bad', 1) PC1 [[85.8, 84.1, 86.6], [88.3, 87.1, 86.9], [88.7, 87.8, 89.2]] PC2 [[7.9, 9.0, 6.8], [6.4, 7.1, 7.0], [5.0, 5.8, 4.5]] min [[-8.3, -9.8, -10.9], [-8.7, -10.0, -11.2], [-6.1, -6.9, -7.5]]
('bad', 100) PC1 [[84.7, 82.5, 84.5], [87.0, 85.3, 85.5], [86.4, 85.4, 86.8]] PC2 [[8.6, 9.8, 8.1], [7.3, 8.1, 7.9], [5.9, 6.8, 5.5]] min [[-6.9, -8.3, -9.5], [-7.2, -8.3, -9.6], [-5.0, -5.7, -6.5]]
('bad', 300) PC1 [[83.6, 81.6, 83.3], [85.9, 83.9, 84.7], [84.7, 83.7, 85.3]] PC2 [[9.2, 10.1, 8.7], [7.9, 9.0, 8.3], [6.7, 7.4, 6.0]] min [[-6.3, -7.7, -8.9], [-6.5, -7.6, -9.0], [-4.5, -5.3, -6.1]]
('bad', 1000) PC1 [[82.1, 80.7, 81.9], [84.3, 81.8, 83.7], [82.0, 81.3, 83.1]] PC2 [[10.1, 10.5, 9.4], [8.9, 10.1, 9.0], [7.7, 8.3, 6.8]] min [[-5.7, -6.9, -8.3], [-5.7, -6.7, -8.2], [-4.0, -4.7, -5.6]]
('bad', 10000.0) PC1 [[79.1, 78.6, 80.1], [80.2, 77.9, 81.2], [75.2, 75.6, 78.3]] PC2 [[11.8, 11.8, 10.4], [11.4, 12.5, 10.4], [10.4, 10.3, 8.5]] min [[-4.9, -5.8, -7.4], [-4.5, -5.1, -6.9], [-3.3, -3.8, -4.9]]
('nobad', 0.001) PC1 [[nan, nan, nan], [nan, nan, nan], [nan, nan, nan]] PC2 [[nan, nan, nan], [nan, nan, nan], [nan, nan, nan]] min [[nan, nan, nan], [nan, nan, nan], [nan, nan, nan]]
('nobad', 1) PC1 [[nan, nan, nan], [nan, nan, nan], [nan, nan, nan]] PC2 [[nan, nan, nan], [nan, nan, nan], [nan, nan, nan]] min [[nan, nan, nan], [nan, nan, nan], [nan, nan, nan]]
('nobad', 100) PC1 [[85.0, 84.2, 85.3], [85.0, 85.4, 86.7], [87.4, 87.2, 87.9]] PC2 [[8.1, 8.9, 7.6], [8.3, 8.2, 6.8], [5.7, 5.8, 5.0]] min [[-6.9, -8.6, -9.8], [-6.8, -8.2, -9.8], [-5.0, -5.9, -6.6]]
('nobad', 300) PC1 [[84.8, 83.0, 84.3], [84.5, 84.4, 86.2], [85.9, 85.5, 86.5]] PC2 [[8.2, 9.7, 8.2], [8.7, 8.6, 7.3], [6.3, 6.6, 5.7]] min [[-6.4, -8.0, -9.2], [-6.0, -7.5, -9.2], [-4.6, -5.4, -6.2]]
('nobad', 1000)
[... 26 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/pca3.py <<'E'
from pca import *
def go3(s):
    from threadpoolctl import threadpool_limits
    with threadpool_limits(1):
        z=np.load(C+s+'.npz'); ch=list(z['ch']); res={}
        cue,end,cond,rtb=z['production_cue'],z['production_end'],z['production_cond'],z['production_beh_s']; rt=(end-cue)/200
        x=z['x'].astype(float); X=ts.design(x.shape[1],cue,end,end,330,False)
        slow=np.zeros(x.shape[1],bool)
        for a,b in zip(cue[(rt<.2)|(rt>5)],end[(rt<.2)|(rt>5)]): slow[a-40:b+41]=True
        bad=ts.basicrap(x)|slow; act=np.asarray(abs(X).sum(1)).ravel()>0
        A=X[act&~bad];G=(A.T@A).toarray();B=A.T@x[:,act&~bad].T
        for lam in (0,1e4):
            beta=np.linalg.solve(G+lam*ts.penalty(732,[201,402]),B)
            y=x-(X[:,:402]@beta[:402]).T; f=x-(X[:,402:]@beta[402:]).T
            res[lam,'var']=pcs(y,z,ch)[0]
            sc=np.zeros((3,3,3)); rg=np.zeros((3,3,2))
            for k,T in enumerate(ts.TARGETS):
                m_=cond==k; ep=ts.epochs(y,cue[m_],0,round(T*200)); ep=ep-ep[:,:,:17].mean(2,keepdims=True); r=rtb[m_]
                ok=(r>=.2)&(r<=5)&~ts.find_artifacts(ep); b=ts.rt_bins(r[ok]); m=np.stack([ep[ok][b==q].mean(0) for q in range(3)])
                for j,e in enumerate('abc'):
                    i=list(range(32)) if e=='c' else [ch.index(c) for c in EL[e]]
                    s_=ts.pca_uncentred(np.concatenate([m[q][i] for q in range(3)]))[1][:,1]; rg[k,j]=s_.min(),s_.max()
                    s_=s_.reshape(3,-1); sc[k,j]=s_[:,ch.index('P3')] if e=='c' else s_.mean(1)
            res[lam,'score']=sc.mean(0); res[lam,'range']=rg
            cz=ch.index('Cz'); w={n:ts.stretched_means(v,cue,end,cond,500,cz,3)[0] for n,v in (('f',f),('o',x),('s',y))}
            res[lam,'si']=np.array([[ts.scaling_index(w[n],q) for n in 'fos'] for q in 'ab'])
    return res
if __name__=='__main__':
    with ProcessPoolExecutor(4) as p: R=list(p.map(go3,ts.SUBJECTS))
    for lam in (0,1e4):
        g=lambda k:np.array([r[lam,k] for r in R])
        print('LAMBDA',lam); v=g('var')
        for j,e in enumerate('abc'):
            print(e,'var',v.mean(0)[:,j,:2].round(2).tolist(),'ci',ts.mean_ci(v)[1][:,j,:2].round(2).tolist())
            s=g('score')[:,j]; m,h=ts.mean_ci(s); a=ts.rm_anova(s); print('  score',m.round(2),(m-h).round(2),(m+h).round(2),'F',round(a['F'],2),'p',round(a['p'],4),'eta',round(a['eta_p'],2),round(a['eta_g'],2)); print('  range',g('range').mean(0)[:,j].round(0).tolist())
        for q in (0,1): d=g('si')[:,q]; r=ts.paired(d[:,2],d[:,0]); print('  SI','ab'[q],d.mean(0).round(3),'t',round(r['t'],2),'d',round(r['d'],2))
E
cd  time executed/hassall-2022/.venv/bin/python $TMPDIR/dev/pca3.py
```

```
LAMBDA 0
a var [[85.77, 7.95], [84.18, 8.99], [86.69, 6.8]] ci [[4.96, 2.89], [7.33, 4.61], [6.01, 3.39]]
  score [14.02 -6.85 -9.56] [  4.08 -13.38 -20.69] [23.97 -0.32  1.57] F 7.79 p 0.0015 eta 0.29 0.22
  range [[-27.0, 25.0], [-46.0, 46.0], [-58.0, 55.0]]
b var [[88.29, 6.4], [87.17, 7.12], [86.94, 6.99]] ci [[5.28, 2.69], [5.24, 3.09], [7.11, 4.19]]
  score [11.26 -7.23 -9.1 ] [  0.52 -13.52 -18.79] [22.   -0.94  0.58] F 6.0 p 0.0054 eta 0.24 0.19
  range [[-23.0, 23.0], [-42.0, 39.0], [-55.0, 46.0]]
c var [[88.75, 4.96], [87.88, 5.77], [89.26, 4.5]] ci [[3.17, 1.48], [4.37, 2.79], [3.57, 1.78]]
  score [ 11.11  -6.47 -10.72] [  1.03 -15.51 -21.63] [21.19  2.56  0.18] F 6.85 p 0.0029 eta 0.27 0.17
  range [[-31.0, 35.0], [-59.0, 58.0], [-73.0, 72.0]]
  SI a [-0.219 -0.028  0.594] t 4.36 d 0.97
  SI b [0.408 0.442 0.7  ] t 3.95 d 0.88
LAMBDA 10000.0
a var [[79.14, 11.77], [78.62, 11.76], [80.11, 10.4]] ci [[5.75, 2.95], [6.94, 3.78], [6.69, 3.56]]
  score [ 13.63  -5.07 -11.85] [  2.92 -11.66 -20.51] [24.33  1.52 -3.18] F 9.88 p 0.0004 eta 0.34 0.26
  range [[-21.0, 21.0], [-41.0, 33.0], [-50.0, 52.0]]
b var [[80.24, 11.42], [77.86, 12.46], [81.23, 10.4]] ci [[4.96, 2.66], [6.53, 4.11], [7.0, 4.09]]
  score [10.07 -4.74 -9.91] [  0.34 -10.69 -17.68] [19.79  1.2  -2.14] F 7.75 p 0.0015 eta 0.29 0.21
  range [[-18.0, 18.0], [-37.0, 28.0], [-45.0, 45.0]]
c var [[75.21, 10.36], [75.61, 10.33], [78.28, 8.49]] ci [[6.01, 2.36], [5.85, 2.89], [5.84, 2.31]]
[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/cv.py <<'E'
import sys,time,os; sys.path.insert(0,'entries/hassall-2022')
import temporal_scaling as ts, numpy as np
from concurrent.futures import ProcessPoolExecutor
C=os.environ['TMPDIR']+'/cache/'
def held(x,X,use,lam,fold):
    A,Y=X[use],x[:,use].T; p=A.shape[1]; fixed=np.asarray(A[:,:402].sum(1)).ravel()>0
    G,B=(A.T@A).toarray(),A.T@Y; P,Pf=ts.penalty(p,[201,402]),ts.penalty(402,[201]); e=np.zeros((2,Y.shape[1]))
    for f in range(10):
        t=fold==f; At,Yt=A[t],Y[t]; Gt,Bt=(At.T@At).toarray(),At.T@Yt; k=t&fixed
        b=np.linalg.solve(G-Gt+lam*P,B-Bt); bf=np.linalg.solve((G-Gt)[:402,:402]+lam*Pf,(B-Bt)[:402])
        e[0]+=((Y[k]-A[k]@b)**2).sum(0); e[1]+=((Y[k]-A[k][:,:402]@bf)**2).sum(0)
    return e.mean(1)
def ins(x,X,use,lam):
    A,Y=X[use],x[:,use].T; fixed=np.asarray(A[:,:402].sum(1)).ravel()>0
    G,B=(A.T@A).toarray(),A.T@Y
    b=np.linalg.solve(G+lam*ts.penalty(X.shape[1],[201,402]),B); bf=np.linalg.solve(G[:402,:402]+lam*ts.penalty(402,[201]),B[:402])
    return np.array([((Y-A@b)[fixed]**2).sum(0).mean(),((Y-A[:,:402]@bf)[fixed]**2).sum(0).mean()]),b,bf
def go(s):
    from threadpoolctl import threadpool_limits
    with threadpool_limits(1):
        z=np.load(C+s+'.npz'); ch=list(z['ch']); x=z['x'].astype(float); n=x.shape[1]; res={}; noisy=ts.basicrap(x); cz=ch.index('Cz')
        for nm,task,cut in (('production','production',False),('P1','perception',False),('P2','perception',True)):
            cue,end,cond=(z[f'{task}_{k}'] for k in('cue','end','cond')); span=cue+np.round(np.array(ts.TARGETS)*200).astype(int)[cond] if cut else end
            X=ts.design(n,cue,end,span,330,cut); rt=(end-cue)/200; bad=noisy.copy()
            for a,b in zip(cue[(rt<.2)|(rt>5)],end[(rt<.2)|(rt>5)]): bad[a-40:b+41]=True
            use=(np.asarray(abs(X).sum(1)).ravel()>0)&~bad; m=use.sum(); rng=np.random.default_rng(1); lam=1e4
            fr=rng.permutation(m)%10; fb=np.arange(m)*10//m
            def ev(y):
                e,b,bf=ins(y,X,use,lam); si=[ts.scaling_index(ts.stretched_means(v,cue,end,cond,500,cz,3)[0],q) for q in 'ab' for v in (y-(X[:,402:]@b[402:]).T,y,y-(X[:,:402]@b[:402]).T)]
                return np.r_[e,held(y,X,use,lam,fr),held(y,X,use,lam,fb),si],bf
            res[nm,'real'],bf=ev(x)
            fit=(X[:,:402]@bf).T; r=x-fit; r[:,bad]=0; F=np.fft.rfft(r,axis=1); ph=np.exp(1j*rng.uniform(0,2*np.pi,F.shape[1])); 
            res[nm,'null'],_=ev(fit+np.fft.irfft(F*ph,n,axis=1))
    return res
if __name__=='__main__':
    with ProcessPoolExecutor(4) as p: R=list(p.map(go,ts.SUBJECTS))
    for k in R[0]:
        a=np.array([r[k] for r in R]); print(k)
        for i,l in ((0,'in-sample'),(2,'random folds'),(4,'contiguous')):
            r=ts.paired(a[:,i],a[:,i+1]); print('  ',l,'t',round(r['t'],2),'p',round(r['p'],5),'lower in',(a[:,i]<a[:,i+1]).sum(),'red% med',np.median(100*(1-a[:,i]/a[:,i+1])).round(3),'range',(100*(1-a[:,i]/a[:,i+1])).min().round(3),(100*(1-a[:,i]/a[:,i+1])).max().round(3))
        for q in (0,1):
            v=a[:,6+3*q:9+3*q]; r=ts.paired(v[:,2],v[:,0]); print('   SI','ab'[q],np.nanmean(v,0).round(3),'t',round(r['t'],2),'p',round(r['p'],4), 'median',np.nanmedian(v,0).round(3))
E
cat > $TMPDIR/dev/dm.py <<'E'
from cv import *
files=ts.snapshot(ts.DM_DATASET,ts.DM_VERSION); names=ts.dm_channels()
def go(s):
    from threadpoolctl import threadpool_limits
    with threadpool_limits(1):
        d=ts.load_dm(files,s,names); x,cue,end,ch=d['data'],d['cue'],d['end'],d['channels']; n=x.shape[1]
        X=ts.design(n,cue,end,end,153,False); use=(np.asarray(abs(X).sum(1)).ravel()>0)&~d['bad']; m=use.sum(); rng=np.random.default_rng(1); lam=1e4
        fr=rng.permutation(m)%10; fb=np.arange(m)*10//m; rt=(end-cue)/200; late=(rt>np.median(rt)); pts=round(rt[late].mean()*200); code=((end-cue+1)/200>.765).astype(int)
        W=ts.imresize_matrix(62,64,'cubic'); c1=ch.index('C1')
        def ev(y):
            e,b,bf=ins(y,X,use,lam); f,s_=y-(X[:,402:]@b[402:]).T,y-(X[:,:402]@b[:402]).T
            si=[ts.scaling_index(ts.stretched_means(v,cue,end,late.astype(int),pts,c1,2)[0],q) for q in 'ab' for v in (f,y,s_)]
            return np.r_[e,held(y,X,use,lam,fr),held(y,X,use,lam,fb),si],bf,f,s_
        r0,bf,f,s_=ev(x)
        out={'real':r0,'row':[(ch[i],round(w,2)) for i,w in enumerate(W[34]) if abs(w)>.005]}
        fit=(X[:,:402]@bf).T; r=x-fit; r[:,d['bad']]=0; F=np.fft.rfft(r,axis=1); ph=np.exp(1j*rng.uniform(0,2*np.pi,F.shape[1]))
        out['null']=ev(fit+np.fft.irfft(F*ph,n,axis=1))[0]
        for nm,g,L in(('median',late.astype(int),pts),('code',code,153)):
            out['mis',nm]=np.array([[ts.scaling_index(w,q) for w in (ts.stretched_means(W@f,cue,end,g,L,34,2)[0],ts.stretched_means(d['before'],cue,end,g,L,c1,2)[0],ts.stretched_means(x,cue,end,g,L,c1,2)[0],ts.stretched_means(W@s_,cue,end,g,L,34,2)[0])] for q in 'ab'])
    return out
if __name__=='__main__':
    with ProcessPoolExecutor(4) as p: R=list(p.map(go,ts.DM_SUBJECTS))
    print(R[0]['row'])
    for k in ('real','null'):
        a=np.array([r[k] for r in R]); print(k)
        for i,l in ((0,'in-sample'),(2,'random folds'),(4,'contiguous')):
            r=ts.paired(a[:,i],a[:,i+1]); print('  ',l,'t',round(r['t'],2),'p',round(r['p'],5),'lower in',(a[:,i]<a[:,i+1]).sum(),'red% med',np.median(100*(1-a[:,i]/a[:,i+1])).round(3))
        for q in (0,1):
            v=a[:,6+3*q:9+3*q]; r=ts.paired(v[:,2],v[:,0]); print('   SI','ab'[q],v.mean(0).round(3),'t',round(r['t'],2),'p',round(r['p'],4))
    for nm in ('median','code'):
        a=np.array([r['mis',nm] for r in R])
        for q in (0,1): r=ts.paired(a[:,q,3],a[:,q,0]); print(nm,'ab'[q],'fixed, orig before, orig reref, scaled',a.mean(0)[q].round(3),'t',round(r['t'],2),'d',round(r['d'],2))
E
cd  P=executed/hassall-2022/.venv/bin/python; time $P $TMPDIR/dev/cv.py; time $P $TMPDIR/dev/dm.py
```

```
('production', 'real')
   in-sample t -3.06 p 0.00638 lower in 20 red% med 0.245 range 0.079 1.475
   random folds t -2.14 p 0.0456 lower in 19 red% med 0.136 range -0.041 1.375
   contiguous t -0.2 p 0.84024 lower in 7 red% med -0.081 range -0.305 1.246
   SI a [-0.908 -0.028  0.321] t 5.63 p 0.0 median [-1.016  0.442  0.339]
   SI b [0.172 0.442 0.483] t 3.68 p 0.0016 median [0.087 0.538 0.4  ]
('production', 'null')
   in-sample t -5.75 p 2e-05 lower in 20 red% med 0.17 range 0.081 0.731
   random folds t -3.15 p 0.00531 lower in 16 red% med 0.063 range -0.025 0.628
   contiguous t 3.34 p 0.00347 lower in 2 red% med -0.212 range -0.429 0.197
   SI a [-0.268 -0.365 -0.022] t 1.06 p 0.304 median [-0.015  0.006 -0.036]
   SI b [0.334 0.324 0.286] t -0.7 p 0.4954 median [0.33  0.38  0.132]
('P1', 'real')
   in-sample t -6.77 p 0.0 lower in 19 red% med 0.33 range -0.129 0.686
   random folds t -5.13 p 6e-05 lower in 19 red% med 0.223 range -0.237 0.579
   contiguous t 2.31 p 0.03252 lower in 7 red% med -0.101 range -0.68 0.367
   SI a [-0.613 -0.406  0.087] t 2.78 p 0.0119 median [-0.288 -0.114  0.169]
   SI b [0.285 0.289 0.432] t 2.6 p 0.0176 median [0.179 0.301 0.398]
('P1', 'null')
   in-sample t -4.87 p 0.00011 lower in 19 red% med 0.256 range -0.063 0.424
[... 41 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/hassall-2022; python3 - <<'E'
p='temporal_scaling.py'; s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
rep('''    y = x - mix[:, eye] @ (unmix[eye] @ x)
    return {"data": y, "n_eye": len(eye), "ica_steps": steps, "ica_change": change, "ica_epochs_dropped": int(bad.sum()),
            "ica_epochs": len(bad), "p_eye": np.sort(p[:, 2])[::-1][:4]}
''','''    y = x - mix[:, eye] @ (unmix[eye] @ x)
    kept = np.setdiff1d(np.arange(len(p)), eye)
    removed = [{"p": p[i], "map": mix[:, i] / mix[np.abs(mix[:, i]).argmax(), i], "peak": s["channels"][np.abs(mix[:, i]).argmax()]}
               for i in eye[np.argsort(-p[eye, 2])]]
    return {"data": y, "n_eye": len(eye), "ica_steps": steps, "ica_change": change, "ica_epochs_dropped": int(bad.sum()),
            "ica_epochs": len(bad), "removed": removed, "p_eye_kept": float(p[kept, 2].max())}
''')
rep('''def glm(x: np.ndarray, X: sp.csr_matrix, bad: np.ndarray, cv_channels: list[int], rng) -> dict:
    """Fit''','''def glm(x: np.ndarray, X: sp.csr_matrix, bad: np.ndarray, cv_channels: list[int], rng, free: bool = False) -> dict:
    """Fit''')
rep('''samples where a fixed regressor is active."""
    active''','''samples where a fixed regressor is active. With free, the weights without a penalty as well (a variant)."""
    active''')
rep('''    return {"beta": beta.astype(np.float32), "lambda": lam,''','''    extra = {"beta_free": np.linalg.solve(G, B)} if free else {}
    return {**extra, "beta": beta.astype(np.float32), "lambda": lam,''')
rep('''# --- epochs ---''','''def surrogate(x: np.ndarray, X: sp.csr_matrix, use: np.ndarray, bad: np.ndarray, beta_fixed: np.ndarray, rng) -> np.ndarray:
    """EEG with no scaled component: the fitted fixed-only model plus its residual with the phases of its spectrum drawn
    at random, the same for all channels, which keeps the noise's spectrum and its correlation between channels."""
    fit = (X[:, :402] @ beta_fixed).T
    noise = x - fit
    noise[:, bad] = 0
    f = np.fft.rfft(noise, axis=1)
    f *= np.exp(1j * rng.uniform(0, 2 * np.pi, f.shape[1]))
    return fit + np.fft.irfft(f, x.shape[1], axis=1)


def fit_check(x, X, bad, lam, index, seed_list) -> dict:
    """What the comparison of errors and the scaling index give beyond overfitting (the registry's check, not the
    paper's). Summed squared errors, mean over channels, of the full and the fixed-only model, with the penalty lam: on the
    data fitted ("in"), and on held-out tenths of the samples, drawn at random ("random", as in the paper's
    cross-validation) or contiguous in time ("blocks"). The same for one surrogate without a scaled component per seed,
    with index(fixed-only EEG, scaled-only EEG) of each."""
    from scipy.linalg import cho_factor, cho_solve, lu_factor, lu_solve
    use = (np.asarray(abs(X).sum(1)).ravel() > 0) & ~bad
    A = X[use]
    n, p = A.shape
    fixed = np.asarray(A[:, :402].sum(1)).ravel() > 0
    P, Pf, G = penalty(p, [201, 402]), penalty(402, [201]), (A.T @ A).toarray()
    solvers = lambda g: (lu_factor(g + lam * P), lu_factor(g[:402, :402] + lam * Pf))
    whole, F = solvers(G), A[fixed]
    folds = {"random": np.random.default_rng(seed_list[0]).permutation(n) % 10, "blocks": np.arange(n) * 10 // n}
    parts = {}
    for name, fold in folds.items():
        parts[name] = []
        for k in range(10):
            t = fold == k
            At = A[t]
            parts[name].append((t, t & fixed, At, A[t & fixed], solvers(G - (At.T @ At).toarray())))

    def errors(Y, AT, full, only):
        return np.array([((Y - AT @ full) ** 2).sum(0).mean(), ((Y - AT[:, :402] @ only) ** 2).sum(0).mean()])

    def run(y, names):
        Y = y[:, use].T
        B = A.T @ Y
        b, bf = lu_solve(whole[0], B), lu_solve(whole[1], B[:402])
        out = {"in": errors(Y[fixed], F, b, bf)}
        for name in names:
            out[name] = 0
            for t, k, At, Ak, (full, only) in parts[name]:
                C = B - At.T @ Y[t]
                out[name] = out[name] + errors(Y[k], Ak, lu_solve(full, C), lu_solve(only, C[:402]))
        return out, b, bf
    real, _, bf = run(x, ("random", "blocks"))
    null = []
    for seed in seed_list:
        y = surrogate(x, X, use, bad, bf, np.random.default_rng(seed))
        r, b, _ = run(y, ("blocks",))
        r["index"] = index(y - (X[:, 402:] @ b[402:]).T, y - (X[:, :402] @ b[:402]).T)
        null.append(r)
    return {"real": real, "null": null}


# --- epochs ---''')
rep("cho_factor, cho_solve, lu_factor","lu_factor")
a=s.index('        if name == "production":\n            g["bins"]'); b=s.index('        out[name] = g\n    return out')
s=s[:a]+'''        if name == "production":
            r = t["beh_s"]
            g.update(pca_bins(scaled_only, cue, cond, r))
            free = pca_bins(x - (X[:, :402] @ g.pop("beta_free")[:402]).T, cue, cond, r)          # a variant, no penalty
            g["bins_free"], g["mean_free"] = free["bins"], free["mean"]
            if first:                                                     # more variants, for the cause of a difference
                g["bins_kept"] = pca_bins(scaled_only, cue, cond, r, reject=False)["bins"]
                x0 = s["data"]
                h = glm(x0, X, basicrap(x0) | slow, [fcz], np.random.default_rng(seed))
                g["bins_no_ica"] = pca_bins(x0 - (X[:, :402] @ h["beta"][:402].astype(float)).T, cue, cond, r, reject=False)["bins"]
                ok = {"both limits": (rt >= 0.2) & (rt <= 5), "up to 5 s": rt <= 5, "up to 10 s": rt <= 10}
                g["vif_without"] = {k: vif(design(n, cue[v], end[v], end[v], N_SCALED, False)) for k, v in ok.items()}
        if first:
            wave = lambda y: stretched_means(y, cue, end, cond, SCALE_POINTS, cz, 3)[0]
            g["check"] = fit_check(x, X, noisy | slow, g["lambda"][0],
                                   lambda f, y: [[scaling_index(wave(v), q) for v in (f, y)] for q in "ab"],
                                   [k + 1 for k in seeds("fig3-model-fit-" + task)])
'''+s[b:]
rep('''        g = glm(x, X, noisy | slow, [fcz], rng)
''','''        g = glm(x, X, noisy | slow, [fcz], rng, free=name == "production")
''')
rep('''def pca_uncentred(''','''def pca_bins(y, cue, cond, r, reject: bool = True) -> dict:
    """Averages of three response-time bins per electrode and interval, cue to target time, baseline 0 to 80 ms (criterion
    of fig5d-pc2-response-time), with the variant without a baseline, the mean over trials, the trials dropped, and the
    size and mean response time of the bins. Without reject, epochs with artifacts are kept (a variant)."""
    g = {"bins": {}, "bins_raw": {}, "mean": {}, "pca_dropped": [], "bin_rt": [], "bin_n": []}
    for k, target in enumerate(TARGETS):
        sel = cond == k
        raw = epochs(y, cue[sel], 0, round(target * FS))
        ep = raw - raw[:, :, :17].mean(2, keepdims=True)              # 0 to 80 ms after the cue
        q = r[sel]
        ok = (q >= 0.2) & (q <= 5)
        if reject:
            ok &= ~find_artifacts(ep)
        b = rt_bins(q[ok])
        g["bins"][k] = np.stack([ep[ok][b == i].mean(0) for i in range(3)]).astype(np.float32)
        g["bins_raw"][k] = np.stack([raw[ok][b == i].mean(0) for i in range(3)]).astype(np.float32)
        g["mean"][k] = ep[ok].mean(0).astype(np.float32)
        g["pca_dropped"].append(int((~ok).sum()))
        g["bin_rt"].append([q[ok][b == i].mean() for i in range(3)])
        g["bin_n"].append([int((b == i).sum()) for i in range(3)])
    return g


def pca_uncentred(''')
# decision making
rep('''        for kind, y in kinds.items():
            g[f"sf/{kind}"], g[f"sf_dropped/{kind}"] = stretched_means(y, cue, end, half, points, c1, 2)
''','''        # The code resizes every epoch to 64 rows and reads row 35. Its regressed EEG has 62 channels, so that row is not C1.
        rows = imresize_matrix(len(ch), 64, "cubic")
        g["row_35"] = {ch[i]: float(w) for i, w in enumerate(rows[34]) if abs(w) > 0.001}
        for kind in ("fixed", "scaled"):
            y = rows @ kinds[kind]
            g[f"sf/{kind}_row"], _ = stretched_means(y, cue, end, half, points, 34, 2)
            g[f"sf_code/{kind}_row"], _ = stretched_means(y, cue, end, code_split, 153, 34, 2)
        wave = lambda y: stretched_means(y, cue, end, half, points, c1, 2)[0]
        g["check"] = fit_check(x, X, s["bad"], g["lambda"][0], lambda f, y: [[scaling_index(wave(v), q) for v in (f, y)] for q in "ab"],
                               [k + 1 for k in seeds("fig3-model-fit-decision")])
        for kind, y in kinds.items():
            g[f"sf/{kind}"], g[f"sf_dropped/{kind}"] = stretched_means(y, cue, end, half, points, c1, 2)
''')
open(p,'w').write(s)
E
cd ../..; cat > $TMPDIR/dev/t1.py <<'E'
import sys,time,resource; sys.path.insert(0,'entries/hassall-2022')
import temporal_scaling as ts
t=time.time()
if sys.argv[1]=='dm':
    r=ts.process_dm((ts.snapshot(ts.DM_DATASET,ts.DM_VERSION),'sub-02',ts.dm_channels(),ts.seeds("fig3d-scaled-component-decision"))); print(r['row_35'],r['check'])
else:
    r=ts.process((ts.snapshot(),sys.argv[1],ts.seeds("fig3a-scaled-component-production")[:2]))[0]; print(r['production']['check'],r['production']['bin_n'],r['removed'][0]['p'],r['p_eye_kept'],[ts.pca_uncentred(__import__('numpy').concatenate(list(r['production']['bins_free'][k])))[2] for k in range(3)])
print(round(time.time()-t),'s',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,'GB')
E
P=executed/hassall-2022/.venv/bin/python; ($P $TMPDIR/dev/t1.py dm 2>/dev/null >$TMPDIR/a1 & $P $TMPDIR/dev/t1.py sub-05 2>/dev/null >$TMPDIR/a2 & $P $TMPDIR/dev/t1.py sub-12 >$TMPDIR/a3 2>&1 & wait); cat $TMPDIR/a1 $TMPDIR/a2; tail -c 1500 $TMPDIR/a3; date -u
```

```
{'CP6': -0.0028133392333984375, 'F1': 0.05055427551269531, 'F2': 0.9854564666748047, 'C1': -0.03319740295410156} {'real': {'in': array([5284296.36887678, 5290888.04781649]), 'random': array([5295832.9151012, 5299289.8836619]), 'blocks': array([5325599.20679894, 5321524.58177999])}, 'null': [{'in': array([5541900.5114564 , 5547952.39781151]), 'blocks': array([5581445.2165906 , 5577240.73161193]), 'index': [[-0.4429383845729402, -0.8731987192922233], [0.006035145793451602, 0.06912950230230697]]}, {'in': array([5602927.89407141, 5610498.39647314]), 'blocks': array([5643113.02340958, 5640558.84494127]), 'index': [[-1.2016622925358345, 0.2960598902961238], [0.11734082961793256, 0.3287079116393502]]}, {'in': array([5562434.88405582, 5567174.73308076]), 'blocks': array([5605787.79197338, 5598986.6319808 ]), 'index': [[-0.5524761235048519, 0.19624690454041116], [0.04981809320432637, 0.3334318916794605]]}, {'in': array([5550634.49252124, 5556798.69967275]), 'blocks': array([5592992.86815025, 5588277.76678699]), 'index': [[-0.7216127877493179, -0.4739342558495263], [0.0001555833114831556, 0.05041203166233863]]}, {'in': array([5596637.29802089, 5604458.24697492]), 'blocks': array([5640652.36376203, 5635996.69619681]), 'index': [[-1.8001588163522637, -0.3857081801356175], [0.45945016486882906, 0.017127469801680707]]}]}
44 s 2.0044 GB
{'real': {'in': array([17089215.92521831, 17145365.27214133]), 'random': array([17140756.93197612, 17177619.13279269]), 'blocks': array([17254556.81161454, 17253316.5518996 ])}, 'null': [{'in': array([22289135.47256967, 22336672.75674822]), 'blocks': array([22462134.66543405, 22453467.13631897]), 'index': [[0.13002458380536436, 0.27863201402323573], [0.5629857118360295, 0.30780252374785194]]}, {'in': array([20806958.09563842, 20832637.62282272]), 'blocks': array([20971045.03433835, 20939126.15565224]), 'index': [[0.04746532329669739, 0.29514059891338723], [0.45520099327335295, 0.3005548345133222]]}, {'in': array([21318016.18441556, 21349542.7724754
[... 6 more lines not kept]
```

**Agent**

The checks take about 100 s per participant, which is more than they should. I'll profile them.

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/prof.py <<'E'
import sys,os,time,cProfile,pstats; sys.path.insert(0,'entries/hassall-2022')
import temporal_scaling as ts, numpy as np
from threadpoolctl import threadpool_limits
z=np.load(os.environ['TMPDIR']+'/cache/sub-05.npz'); ch=list(z['ch']); x=z['x'].astype(float); n=x.shape[1]
cue,end,cond=(z['production_'+k] for k in('cue','end','cond'))
with threadpool_limits(1):
    X=ts.design(n,cue,end,end,330,False); bad=ts.basicrap(x)
    w=lambda y:ts.stretched_means(y,cue,end,cond,500,ch.index('Cz'),3)[0]
    f=lambda:ts.fit_check(x,X,bad,1e4,lambda a,b:[[ts.scaling_index(w(v),q) for v in (a,b)] for q in 'ab'],[1,2])
    p=cProfile.Profile(); p.enable(); f(); p.disable(); print(n); pstats.Stats(p).sort_stats('tottime').print_stats(14)
E
executed/hassall-2022/.venv/bin/python $TMPDIR/dev/prof.py | cut -c1-150
```

```
571080
         64605 function calls (64565 primitive calls) in 9.982 seconds

   Ordered by: internal time
   List reduced from 230 to 14 due to restriction <14>

   ncalls  tottime  percall  cumtime  percall filename:lineno(function)
        4    7.890    1.973    7.890    1.973 executed/hassall-2022/.venv/lib/python3.13/site-packag
        8    0.421    0.053    0.938    0.117 entries/hassall-2022/temporal_scaling.py:483(stretched
        1    0.287    0.287    9.982    9.982 entries/hassall-2022/temporal_scaling.py:430(fit_check
        2    0.285    0.143    8.188    4.094 entries/hassall-2022/temporal_scaling.py:419(surrogate
       42    0.226    0.005    0.230    0.005 executed/hassall-2022/.venv/lib/python3.13/site-packag
     1440    0.180    0.000    0.180    0.000 entries/hassall-2022/temporal_scaling.py:314(h)
     1440    0.084    0.000    0.416    0.000 entries/hassall-2022/temporal_scaling.py:308(imresize_
     2022    0.076    0.000    0.076    0.000 {method 'reduce' of 'numpy.ufunc' objects}
       86    0.073    0.001    0.074    0.001 executed/hassall-2022/.venv/lib/python3.13/site-packag
     1440    0.068    0.000    0.068    0.000 {method 'at' of 'numpy.ufunc' objects}
       92    0.053    0.001    0.053    0.001 {built-in method scipy.sparse._sparsetools.csr_matvecs}
     1644    0.048    0.000    0.048    0.000 {built-in method numpy.zeros}
        3    0.045    0.015    0.227    0.076 entries/hassall-2022/temporal_scaling.py:456(run)
[... 1 more lines not kept]
```

**Agent**

Nearly all of that time is FFTs of awkward lengths. Padding to a fast length fixes it.

**Agent calls Bash**

```bash
cd  python3 - <<'E'
p='entries/hassall-2022/temporal_scaling.py'; s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
rep('''    f = np.fft.rfft(noise, axis=1)
    f *= np.exp(1j * rng.uniform(0, 2 * np.pi, f.shape[1]))
    return fit + np.fft.irfft(f, x.shape[1], axis=1)''','''    m = next_fast_len(x.shape[1], real=True)                 # padded with zeros to a length the transform is fast at
    f = np.fft.rfft(noise, m, axis=1)
    f *= np.exp(1j * rng.uniform(0, 2 * np.pi, f.shape[1]))
    return fit + np.fft.irfft(f, m, axis=1)[:, :x.shape[1]]''')
rep("from numba import njit\n","from numba import njit\nfrom scipy.fft import next_fast_len\n")
rep('''            wave = lambda y: stretched_means(y, cue, end, cond, SCALE_POINTS, cz, 3)[0]
            g["check"] = fit_check(x, X, noisy | slow, g["lambda"][0],
                                   lambda f, y: [[scaling_index(wave(v), q) for v in (f, y)] for q in "ab"],
''','''            def index(*signals):
                w = [stretched_means(y, cue, end, cond, SCALE_POINTS, cz, 3)[0] for y in signals]
                return [[scaling_index(v, q) for v in w] for q in "ab"]
            g["check"] = fit_check(x, X, noisy | slow, g["lambda"][0], index,
''')
rep('''        wave = lambda y: stretched_means(y, cue, end, half, points, c1, 2)[0]
        g["check"] = fit_check(x, X, s["bad"], g["lambda"][0], lambda f, y: [[scaling_index(wave(v), q) for v in (f, y)] for q in "ab"],
''','''
        def index(*signals):
            w = [stretched_means(y, cue, end, half, points, c1, 2)[0] for y in signals]
            return [[scaling_index(v, q) for v in w] for q in "ab"]
        g["check"] = fit_check(x, X, s["bad"], g["lambda"][0], index,
''')
open(p,'w').write(s)
E
P=executed/hassall-2022/.venv/bin/python; ($P $TMPDIR/dev/t1.py dm 2>/dev/null >$TMPDIR/a1 & $P $TMPDIR/dev/t1.py sub-05 2>/dev/null >$TMPDIR/a2 & wait); tail -1 $TMPDIR/a1;tail -1 $TMPDIR/a2
# cache all participants' results for notebook development
cat > $TMPDIR/dev/res.py <<'E'
import sys,os,pickle; sys.path.insert(0,'entries/hassall-2022')
import temporal_scaling as ts
from concurrent.futures import ProcessPoolExecutor
if __name__=='__main__':
    a=ts.snapshot(); b=ts.snapshot(ts.DM_DATASET,ts.DM_VERSION); nm=ts.dm_channels()
    print('ok')
E
date -u
```

```
32 s 2.177732 GB
59 s 1.97858 GB
Tue Dec 29 08:43:48 UTC 2026
```

**Agent calls Bash**

```bash
cd  grep -o "[^.]*10\.16%[^.]*\.[^.]*\.[^.]*\.[^.]*\." paper/*.txt | head; grep -o ".\{200\}5\.56%.\{120\}" paper/*.txt
python3 - <<'E'
p='entries/hassall-2022/temporal_scaling.py'; s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
rep('fits = [glm(x, X, s["bad"], cv, np.random.default_rng(seed)) for seed in seed_list]','fits = [glm(x, X, s["bad"], cv, np.random.default_rng(seed), free=(k == 0)) for k, seed in enumerate(seed_list)]')
rep('''        g["pca_dropped"], g["bin_rt"] = int(bad.sum()), [rt[b == q].mean() for q in range(3)]
    return g''','''        g["pca_dropped"], g["bin_rt"] = int(bad.sum()), [rt[b == q].mean() for q in range(3)]
        ep = epochs(x - (X[:, :402] @ g.pop("beta_free")[:402]).T, cue, 0, 160)                  # a variant, no penalty
        ok = ~find_artifacts(ep)
        g["bins_free"] = np.stack([ep[ok & (b == q)].mean(0) for q in range(3)]).astype(np.float32)
    return g''')
open(p,'w').write(s)
E
cat > $TMPDIR/dev/edit1.py <<'E'
import json,uuid
P='entries/hassall-2022/reproduce_hassall_2022.ipynb'
nb=json.load(open(P)); C=nb['cells']; assert len(C)==75
src=lambda i:''.join(C[i]['source'])
def put(i,s): C[i]['source']=s.splitlines(True)
def rep(i,a,b):
    s=src(i); assert s.count(a)==1,(i,s.count(a),a); put(i,s.replace(a,b))
new={}
def after(i,kind,s,tags=()):
    c={'cell_type':kind,'id':'cell-r1-%02d'%sum(map(len,new.values())),'metadata':{'tags':list(tags)} if tags else {},'source':s.strip('\n').splitlines(True)}
    if kind=='code': c.update(execution_count=None,outputs=[])
    new.setdefault(i,[]).append(c)

rep(6,'''print("\\nPenalty chosen''','''print("The paper's script divides the SD by n, not by its square root (figures_f3_sf5_sf6_sf7_rerps.m, ciA). Half-widths that way:",
      {n: round(float(ts.mean_ci(np.array([100 * r[n]["removed"] for r in R]))[1] / np.sqrt(20)), 2) for n in READINGS}, "; paper 1.26 and 1.36")
print("\\nPenalty chosen''')
after(6,'code','''
CLASSES = ["brain", "muscle", "eye", "heart", "line", "channel", "other"]
rows = [{"participant": r["sub"], "component": k + 1, "largest at": c["peak"], **dict(zip(CLASSES, c["p"])), "largest P(eye) kept": r["p_eye_kept"] if k == 0 else np.nan}
        for r in R for k, c in enumerate(r["removed"])]
print("Components removed in draw 1, with ICLabel's class probabilities, and the largest probability of 'eye' among those kept:")
print(pd.DataFrame(rows).round(2).to_string(index=False, na_rep=""))
print("\\nEpochs left out of the ICA training for artifacts, over 10% of the total:",
      {r["sub"]: f"{r['ica_epochs_dropped']} of {r['ica_epochs']}" for r in R if r["ica_epochs_dropped"] > 0.1 * r["ica_epochs"]})
place = mne.create_info(ch, ts.FS, "eeg").set_montage("standard_1005")
fig, ax = plt.subplots(4, 10, figsize=(11, 5), constrained_layout=True)
for a in ax.flat:
    a.axis("off")
for a, (sub, c) in zip(ax.flat, [(r["sub"], c) for r in R for c in r["removed"]]):
    mne.viz.plot_topomap(c["map"], place, axes=a, show=False, cmap="RdBu_r", vlim=(-1, 1), contours=0)
    a.set_title(f"{sub}, {c['p'][2]:.2f}", fontsize=8)
fig.suptitle("Maps of the removed components, scaled to a largest value of 1; title: P(eye)", fontsize=10)
plt.show()
''',['sanity'])

rep(29,'ts.seeds(CLAIM[reading])[k])','ts.seeds(CLAIM[reading])[k if k < 5 else 0])')
after(29,'markdown','''
### Which reading of the perception regressor is adopted

The Methods let the scaled regressor in perception run from cue to probe (P1), the code from cue to target time, cut at the probe
(P2). Both are run in every section. Where they give different outcomes, one has to be adopted. SI Fig. 9 can tell them apart,
because the variance inflation factor (VIF) depends only on the design matrix, so on event times and the reading, and not on the EEG.
''')
after(29,'code','''
def vif_mean(n):
    return np.mean([r[n]["vif"] for r in R], 0)


rows = []
for n in ("P1", "P2"):
    v = vif_mean(n)
    cue, probe, scaled = v[:201], v[201:402], v[402:]
    steps = np.abs(np.median(np.lib.stride_tricks.sliding_window_view(scaled, 9), 1)[9:] - np.median(np.lib.stride_tricks.sliding_window_view(scaled, 9), 1)[:-9])
    steps[:20] = 0                                                           # leave out the fall after the cue
    first = int(steps.argmax()); rest = steps.copy(); rest[max(0, first - 15):first + 16] = 0
    rows.append({"reading": READINGS[n], "cue, peak": cue.max(), "probe, largest": probe.max(), "scaled, first point": scaled[0], "scaled, last point": scaled[-1],
                 "two largest steps of the scaled curve (%)": sorted(round((k + 9) / 3.3) for k in (first, int(rest.argmax())))})
print("Mean VIF in perception:"); print(pd.DataFrame(rows).round(2).to_string(index=False))
print("SI Fig. 9, perception, read by eye: cue peak about 6.5, probe flat near 1, scaled about 6.9 at the first point and near 1 at the last, steps near 33 and 49%")
fig, ax = plt.subplots(1, 3, figsize=(11, 2.6), sharey=True, constrained_layout=True)
for n, colour in (("P1", ORANGE), ("P2", AQUA)):
    v = vif_mean(n)
    for a, x, y in zip(ax, (ts.STIM * 5, ts.RESP * 5, np.arange(1, 331) / 3.3), (v[:201], v[201:402], v[402:])):
        a.plot(x, y, color=colour, lw=1.5, label=READINGS[n])
for a, title, x in zip(ax, ("cue", "probe", "scaled"), ("ms", "ms", "% of the interval")):
    a.set(title=f"Mean VIF, {title} columns", xlabel=x, ylim=(0, None))
ax[0].legend(fontsize=8); plt.show()
''')
after(29,'markdown','@@ADOPT@@')

after(43,'markdown','''
Two checks of what this comparison can show. They are the registry's, not the paper's, and decide no outcome. The full model has 330
more columns, and its error is measured on the data it was fitted to. So the same comparison is made (1) on held-out tenths of the
samples, drawn at random as in the paper's cross-validation or contiguous in time, and (2) on surrogate EEG that has no scaled
component: the fitted fixed-only model plus its residual with randomised phases, one surrogate per participant and seed.
''')
after(43,'code','''
def errors(n, kind, split, k=0):
    """Full and fixed-only errors per participant, for the EEG or for surrogate k."""
    return np.array([(r[n]["check"]["real"] if kind == "real" else r[n]["check"]["null"][k])[split] for r in R]).T


SPLITS = {"in": "data fitted", "random": "held out, random samples", "blocks": "held out, contiguous tenths"}
rows = []
for n in READINGS:
    for split, label in SPLITS.items():
        f, o = errors(n, "real", split)
        rows.append({"task": n, "data": "EEG", "error on": label, "full against fixed-only": t_line(ts.paired(f, o)), "lower in": f"{(f < o).sum()} of 20", "median reduction (%)": np.median(100 * (1 - f / o))})
    for split in ("in", "blocks"):
        f, o = errors(n, "null", split)
        rows.append({"task": n, "data": "no scaled component", "error on": SPLITS[split], "full against fixed-only": t_line(ts.paired(f, o)), "lower in": f"{(f < o).sum()} of 20", "median reduction (%)": np.median(100 * (1 - f / o))})
print(pd.DataFrame(rows).round(3).to_string(index=False))
print("\\nSurrogates 1 to 5, t of full against fixed-only:")
for n in READINGS:
    print(f"  {n}:", {SPLITS[s]: [round(ts.paired(*errors(n, "null", s, k))["t"], 2) for k in range(5)] for s in ("in", "blocks")})
print("\\nReduction of the held-out error (contiguous tenths, %), EEG minus the mean of the participant's five surrogates:")
for n in READINGS:
    gain = lambda e: 100 * (1 - e[0] / e[1])
    d = ts.paired(gain(errors(n, "real", "blocks")), np.mean([gain(errors(n, "null", "blocks", k)) for k in range(5)], 0))
    print(f"  {n}: mean {d['mean']:.3f}, {t_line(d)}")
''')
after(43,'markdown','@@FITCHECK@@')

rep(49,'''print("The significant cluster includes the last point of the interval:", {n: reaches_end(0, n) for n in READINGS})
''','''print("The significant cluster includes the last point of the interval:", {n: reaches_end(0, n) for n in READINGS})
print("Its extent (%) at the alpha of the task and at 0.05 in all:",
      {n: (percent(TESTS[n, 0, ALPHA[n]][CENTRE[n]]["extent"]), percent(TESTS[n, 0, 0.05][CENTRE[n]]["extent"])) for n in READINGS})
end = {n: component(R, n, "scaled")[:, ch.index(CENTRE[n]), -17:].mean(1) for n in READINGS}
print("Scaled component over the last 5% of the interval (uV), at P3 in production and FC1 in perception:",
      {n: f"{v.mean():.2f}, {t_line(ts.paired(v))}" for n, v in end.items()})
''')

after(52,'markdown','''
The same surrogates, which have no scaled component, show what each formula gives when there is nothing to find (the registry's
check).
''')
after(52,'code','''
for n in READINGS:
    for j, f in enumerate("ab"):
        v = np.array([[c["index"][j] for c in r[n]["check"]["null"]] for r in R])            # participants, surrogates, (fixed-only, scaled-only)
        t = [ts.paired(v[:, k, 1], v[:, k, 0]) for k in range(5)]
        print(f"{n} {FORMULA[f]}, no scaled component: fixed-only {v[..., 0].mean():.3f}, scaled-only {v[..., 1].mean():.3f}; t in surrogates 1 to 5",
              [round(r["t"], 2) for r in t], "; claimed difference found (t > 0, p < 0.05) in", sum(r["t"] > 0 and r["p"] < 0.05 for r in t), "of 5")
''')

rep(58,'''def scores(k, e):
    """PC2 scores averaged over the intervals: (participants, bins)."""
    s = np.stack([c["score"][..., 1] for c in PCAS[k, e]])''','''FREE = {(k, e): pca(DRAWS[k], e, "bins_free") for k in range(5) for e in "abc"}      # a variant: the regression without a penalty


def scores(k, e, source=PCAS):
    """PC2 scores averaged over the intervals: (participants, bins)."""
    s = np.stack([c["score"][..., 1] for c in source[k, e]])''')
rep(58,'''print("Mean response time of the bins (s):"''','''sizes = np.array([r["production"]["bin_n"] for r in R])                       # participants, intervals, bins
print("Trials per bin: mean", sizes.mean().round(1), "; smallest and largest by participant:", {r["sub"]: f"{x.min()}-{x.max()}" for r, x in zip(R, sizes)})
print("Mean response time of the bins (s):"''')
rep(60,'''print("\\nEarly minus late score''','''for e in "abc":                                                               # a variant
    m, h = ts.mean_ci(scores(0, e, FREE)); a = ts.rm_anova(scores(0, e, FREE))
    print(f"variant, regression without a penalty, ({e}): " + ", ".join(f"{x:.2f} [{x - y:.2f}, {x + y:.2f}]" for x, y in zip(m, h)) + f"; F = {a['F']:.2f}, p = {a['p']:.2g}, {a['eta_p']:.2f}, {a['eta_g']:.2f}")
print("\\nEarly minus late score''')
put(65,src(65).split('Three variants look')[0]+'''Variants look for the cause of the difference: no baseline before the PCA, electrodes averaged before the PCA, the participants
recorded in 2020 and in 2022 apart, sub-11 and sub-12 left out (their ICA was trained on few epochs), epochs with artifacts kept, no
ICA (epochs with artifacts kept, as eye movements would leave some participants without trials), and the regression without its penalty.
''')
rep(66,'''print("\\nPC1 per participant''','''without = [i for i, s in enumerate(ts.SUBJECTS) if s not in ("sub-11", "sub-12")]
for e in "abc":
    kept, no_ica = (np.stack([c["var"].mean(0) for c in pca(R, e, b)]).round(1).tolist() for b in ("bins_kept", "bins_no_ica"))
    print(f"  ({e}) without sub-11 and sub-12 {variance(0, e)[:, without].mean(1).round(1).tolist()}; epochs with artifacts kept {kept}; no ICA, artifacts kept {no_ica}")
free = lambda k, e: np.stack([c["var"] for c in FREE[k, e]])
print("\\nThe regression without a penalty, PC1 and PC2 (%), mean +/- 95% CI half-width:")
for e in "abc":
    m, h = free(0, e).mean(1), np.stack([ts.mean_ci(v)[1] for v in free(0, e)])
    print(f"  ({e}) " + "; ".join(f"{c} {x[0]:.2f} +/- {y[0]:.2f}, {x[1]:.2f} +/- {y[1]:.2f}" for c, x, y in zip(ts.CONDITIONS, m, h)),
          "; within tolerance:", (np.abs(m - expected) <= tolerance).tolist())
print("  paper's half-widths:", tolerance.tolist())
print("  values of 6 within tolerance, draws 1 to 5:", {e: [int((np.abs(free(k, e).mean(1) - expected) <= tolerance).sum()) for k in range(5)] for e in "abc"})
print("  largest amplitude of the PC1 projection, all rows of the PCA (uV; SI Fig. 4 shows about -8, -9 and -10):",
      {name: {e: [round(float((c["score"][..., 0].mean((1, 2))[:, None] * c["load"][..., 0]).mean(0).min()), 1) for c in p[0, e]] for e in "abc"} for name, p in (("penalty", PCAS), ("no penalty", FREE))})
print("\\nPC1 per participant''')
rep(72,'''fig, ax = plt.subplots''','''out = {k: np.array([r["production"]["vif_without"][k] for r in R]) for k in R[0]["production"]["vif_without"]}
print("\\nProduction, peak VIF of the cue, response and scaled columns (SI Fig. 9, read by eye: about 8.5, 8.5 and 8):")
peaks = lambda v: [round(float(v[a:b].max()), 2) for a, b in ((0, 201), (201, 402), (402, 732))]
print("  all trials", peaks(vif_outcome("production")[1]), "; response times left out,", {k: peaks(v.mean(0)) for k, v in out.items()})
print("  largest per participant:"); table({"all trials": [r["production"]["vif"].max() for r in R], **{k: v.max(1) for k, v in out.items()}, "trials left out, both limits": [r["production"]["n_rt_out"] for r in R]}, digits=1)
fig, ax = plt.subplots''')
after(73,'markdown','''
## Sensitivity: participants whose ICA is in doubt

The ICA of sub-11 and sub-12 was trained on few epochs, and some ICA runs of sub-03 and sub-11 stopped before converging. The
outcomes are given again without them, under the rules and the seed used above (a variant that decides nothing).
''')
after(73,'code','''
GROUPS = {"without sub-11 and sub-12": ("sub-11", "sub-12"), "without sub-03, sub-11 and sub-12": ("sub-03", "sub-11", "sub-12")}
for k, left_out in enumerate(GROUPS.values(), 5):
    DRAWS.append([r for r in R if r["sub"] not in left_out])
    PCAS.update({(k, e): pca(DRAWS[k], e) for e in "abc"})
more = [(n, k, a) for k in (5, 6) for n, a in [*ALPHA.items(), ("production", 0.05), ("P2", 0.05)]]
with ProcessPoolExecutor(4) as pool:
    TESTS.update(zip(more, pool.map(one_test, more)))
rows = {}
for name, k in (("all 20 (above)", 0), *zip(GROUPS, (5, 6))):
    d = DRAWS[k]
    rows[name] = {
        "sifig3 outcome": ramp_outcome(k),
        "fig3a cluster (%)": percent(TESTS["production", k, 0.001]["P3"]["extent"]), "fig3a outcome": cluster_outcome(TESTS["production", k, 0.001], "P3", "production"),
        "fig3b cluster, P2 (%)": percent(TESTS["P2", k, 0.01]["FC1"]["extent"]), "fig3b outcome, P2": cluster_outcome(TESTS["P2", k, 0.01], "FC1", "P2"),
        "fig3b outcome, P1": cluster_outcome(TESTS["P1", k, 0.01], "FC1", "P1"),
        "fig3ab negative, central, P2": central_outcome(k, "P2"), "fig3ab distinct, P2": distinct_outcome(k, "P2"),
        **{f"model fit, {n}, t (sum)": round(ts.paired(*fit(d, n)["(b) sum over samples"])["t"], 2) for n in READINGS}, "model fit holds": all(fit_ok(k, n) for n in READINGS),
        **{f"negative scaled mean, {n}": f"{(single(d, n) < 0).sum()} of {len(d)}" for n in READINGS},
        "fig3-preprobe, P2": preprobe(k, "P2")[0],
        **{f"scaling index, {n}, t (a), (b)": [round(ts.paired(index(d, n, "scaled", f), index(d, n, "fixed", f))["t"], 2) for f in "ab"] for n in READINGS},
        "scaling index holds": all(better(k, n, f) for n in READINGS for f in "ab"),
        "original between, production and P2": all(between(k, n, f)[0] for n in ("production", "P2") for f in "ab"),
        "fig5d p (a), (b), (c)": [round(ts.rm_anova(scores(k, e))["p"], 4) for e in "abc"], "PC2 cases of 18": int(held(k)[:, 1].sum()),
        "PC1 variance (a), (b), (c) (%)": [round(float(variance(k, e)[..., 0].mean()), 1) for e in "abc"], "sitable5 outcome": variance_outcome(k),
        "sifig4, legend's reading, intervals of 3": sum(shift(k, "b", i, "P3", True)[2] for i in range(3)),
    }
del DRAWS[5:]
print(pd.DataFrame(rows).to_string())
''')
after(73,'markdown','@@SENS@@')
out=[]
for i,c in enumerate(C): out.append(c); out+=new.get(i,[])
nb['cells']=out
json.dump(nb,open(P,'w'),indent=1,ensure_ascii=False); open(P,'a').write('\n')
E
git diff --stat; python3 $TMPDIR/dev/edit1.py; tail -c 20 entries/hassall-2022/reproduce_hassall_2022.ipynb | xxd | tail -2; git show HEAD:entries/hassall-2022/reproduce_hassall_2022.ipynb | head -30
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/edit2.py <<'E'
import json
P='entries/hassall-2022/decision_making.ipynb'
nb=json.load(open(P)); C=nb['cells']; assert len(C)==29
src=lambda i:''.join(C[i]['source'])
def put(i,s): C[i]['source']=s.splitlines(True)
def rep(i,a,b):
    s=src(i); assert s.count(a)==1,(i,s.count(a),a); put(i,s.replace(a,b))
new={}
def after(i,kind,s,tags=()):
    c={'cell_type':kind,'id':'cell-r1-%02d'%sum(map(len,new.values())),'metadata':{'tags':list(tags)} if tags else {},'source':s.strip('\n').splitlines(True)}
    if kind=='code': c.update(execution_count=None,outputs=[])
    new.setdefault(i,[]).append(c)
rep(3,'''cue = np.stack''','''print(f"The paper's script divides the SD by n, not by its square root. Half-width that way: {h / np.sqrt(len(R)):.2f} (paper 0.57)")
cue = np.stack''')
after(12,'markdown','''
Two checks of what this comparison can show, as in `reproduce_hassall_2022.ipynb`: the error on held-out samples, and the same test on
surrogate EEG without a scaled component. They are the registry's and decide no outcome.
''')
after(12,'code','''
def errors(kind, split, k=0):
    """Full and fixed-only errors per participant, for the EEG or for surrogate k."""
    return np.array([(r["check"]["real"] if kind == "real" else r["check"]["null"][k])[split] for r in R]).T


SPLITS = {"in": "data fitted", "random": "held out, random samples", "blocks": "held out, contiguous tenths"}
for kind, splits in (("real", ("in", "random", "blocks")), ("null", ("in", "blocks"))):
    for split in splits:
        f, o = errors(kind, split)
        print(f"{'EEG' if kind == 'real' else 'no scaled component'}, {SPLITS[split]}: {t_line(ts.paired(f, o))}; lower in {(f < o).sum()} of 18; median reduction {np.median(100 * (1 - f / o)):.3f}%")
print("Surrogates 1 to 5, t:", {SPLITS[s]: [round(ts.paired(*errors("null", s, k))["t"], 2) for k in range(5)] for s in ("in", "blocks")})
gain = lambda e: 100 * (1 - e[0] / e[1])
d = ts.paired(gain(errors("real", "blocks")), np.mean([gain(errors("null", "blocks", k)) for k in range(5)], 0))
print(f"Reduction of the held-out error (contiguous tenths, %), EEG minus the mean of the participant's surrogates: mean {d['mean']:.3f}, {t_line(d)}")
''')
after(12,'markdown','@@FITCHECK@@')
rep(15,'''print("\\nPer participant, median split:")''','''print("\\nSurrogate EEG without a scaled component, median split:")
for j, f in enumerate("ab"):
    v = np.array([[c["index"][j] for c in r["check"]["null"]] for r in R])
    t = [ts.paired(v[:, k, 1], v[:, k, 0]) for k in range(5)]
    print(f"  {FORMULA[f]}: fixed-only {v[..., 0].mean():.3f}, scaled-only {v[..., 1].mean():.3f}; t in surrogates 1 to 5", [round(r["t"], 2) for r in t],
          "; claimed difference found (t > 0, p < 0.05) in", sum(r["t"] > 0 and r["p"] < 0.05 for r in t), "of 5")
print("\\nThe channel the code reads. It resizes the epochs to 64 rows and takes row 35. For the 62-channel fixed-only and scaled-only EEG that row is made of",
      {k: round(v, 3) for k, v in R[0]["row_35"].items()})
for split, label in (("sf", "median split"), ("sf_code", "split at 0.765 s")):
    for f in "ab":
        a, b = index("scaled_row", f, split), index("fixed_row", f, split)
        print(f"  that row, {label}, {FORMULA[f]}: fixed-only {b.mean():.3f}, scaled-only {a.mean():.3f}; {t_line(ts.paired(a, b))}")
print("\\nPer participant, median split:")''')
rep(18,'''o, x = index''','''print("\\nFixed-only and scaled-only from the row the code reads (close to F2), original at C1:")
for split, label in (("sf", "median split"), ("sf_code", "split at 0.765 s")):
    for kind, what in (("original", "re-referenced"), ("original_code", "before re-referencing")):
        for f in "ab":
            v = [index(k, f, split).mean() for k in ("fixed_row", kind, "scaled_row")]
            print(f"  {label}, original {what}, {FORMULA[f]}: {v[0]:.3f}, {v[1]:.3f}, {v[2]:.3f}; between: {v[0] < v[1] < v[2]}")
o, x = index''')
rep(21,'''print("\\nMean response time of the bins''','''print("\\nVariant, the regression without a penalty (which matches the paper's variance in production):")
for e, chosen in ELECTRODES.items():
    i = [ch.index(c) for c in chosen]
    parts = [ts.pca_uncentred(np.concatenate([r["bins_free"][q][i] for q in range(3)]).astype(float)) for r in R]
    z = np.stack([p[1][:, 1].reshape(3, len(i)) for p in parts])
    z = z.mean(2) if e == "a" else z[:, :, chosen.index("Cz")]
    a, m = ts.rm_anova(z), np.mean([p[2] for p in parts], 0)
    print(f"  ({e}) PC2 score " + ", ".join(f"{x:.2f}" for x in z.mean(0)) + f"; F = {a['F']:.2f}, p = {a['p']:.3f}; PC1 and PC2 explain {m[0]:.2f} and {m[1]:.2f}%")
print("\\nMean response time of the bins''')
rep(26,'''shown = [i''','''standard = [i for i, c in enumerate(ch) if c != "NFPz"]
print("Without NFPz, which has no standard position and no neighbours in the template: largest absolute voltage at",
      {k: ch[standard[int(np.abs(v[standard]).argmax())]] for k, v in maps.items()}, "; r with the scaled map",
      {k: round(float(np.corrcoef(scaled[standard], maps[k][standard])[0, 1]), 2) for k in ("cue", "decision")})
shown = [i''')
out=[]
for i,c in enumerate(C): out.append(c); out+=new.get(i,[])
nb['cells']=out
json.dump(nb,open(P,'w'),indent=1,ensure_ascii=False); open(P,'a').write('\n')
E
cd  python3 $TMPDIR/dev/edit2.py; git diff --stat
cat > $TMPDIR/dev/run.py <<'E'
# run a notebook's code cells with the per-participant results cached
import json,sys,os,pickle,re,time
os.chdir('entries/hassall-2022'); sys.path.insert(0,'.')
import matplotlib; matplotlib.use('Agg')
f,cache=sys.argv[1],sys.argv[2]; nb=json.load(open(f)); g={'__name__':'__main__'}
for i,c in enumerate(nb['cells']):
    if c['cell_type']!='code': continue
    s=''.join(c['source'])
    if i==1:
        a=s.index('with ProcessPoolExecutor(4) as pool:\n'); b=s.index('\n',s.index('pool.map(',a))
        blk=s[a:b]; v=blk.split('\n')[1].split('=')[0].strip()
        s=s[:a]+f"import os,pickle\nif os.path.exists({cache!r}): {v}=pickle.load(open({cache!r},'rb'))\nelse:\n    "+blk.replace('\n','\n    ')+f"\n    pickle.dump({v},open({cache!r},'wb'))"+s[b:]
    print('=====',i,c['metadata'].get('tags',''),flush=True); t=time.time()
    exec(compile(s,f'cell{i}','exec'),g); g['plt'].close('all')
    if time.time()-t>10: print('[took %.0f s]'%(time.time()-t))
E
P=$PWD/executed/hassall-2022/.venv/bin/python; date -u; time $P $TMPDIR/dev/run.py decision_making.ipynb $TMPDIR/dm.pkl > $TMPDIR/dm.txt 2>$TMPDIR/dm.err; tail -3 $TMPDIR/dm.err; cat $TMPDIR/dm.txt | grep -v "^sub-"
```

```
entries/hassall-2022/decision_making.ipynb        |  71 ++++++
 entries/hassall-2022/reproduce_hassall_2022.ipynb | 257 +++++++++++++++++++++-
 entries/hassall-2022/temporal_scaling.py          | 146 ++++++++++--
 3 files changed, 449 insertions(+), 25 deletions(-)
Tue Dec 29 08:45:17 UTC 2026

real	3m21.815s
user	7m59.086s
sys	1m15.335s
===== 1 
18 participants of ds002734 version 1.0.2 in 3.1 min
[took 185 s]
===== 3 ['sanity']
Participants with EEG in the dataset: 22 ; analysed: 18
        runs  rate (Hz)  channels  minutes  missing samples  last decision before the end (s)  trials  RT min (s)  RT mean (s)  RT max (s)  samples removed (%)  epochs dropped, PCA

Samples removed before the GLM: 6.20% [3.65, 8.76] (Methods: 5.56%)
The paper's script divides the SD by n, not by its square root. Half-width that way: 0.60 (paper 0.57)

Cue component, power over the 62 channels relative to its largest value, mean over participants, by time after the cue (ms):
[... 104 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/hassall-2022; P=$PWD/../../executed/hassall-2022/.venv/bin/python; time $P $TMPDIR/dev/run.py reproduce_hassall_2022.ipynb $TMPDIR/nb1.pkl > $TMPDIR/nb1.txt 2>$TMPDIR/nb1.err; grep -v onnx $TMPDIR/nb1.err | tail -5; grep -n "=====\|took" $TMPDIR/nb1.txt | tail -60; date -u
```

```
real	13m44.547s
user	49m7.250s
sys	2m2.184s
    obj = _ForkingPickler.dumps(obj)
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/multiprocessing/reduction.py", line 51, in dumps
    cls(buf, protocol).dump(obj)
    ~~~~~~~~~~~~~~~~~~~~~~~^^^^^
_pickle.PicklingError: Can't pickle <function one_test at 0x7f34a42213a0>: attribute lookup one_test on __main__ failed
1:===== 1 
3:[took 818 s]
4:===== 2 
5:===== 4 ['sanity']
51:===== 5 ['sanity']
100:===== 6 ['sanity']
121:===== 7 ['sanity']
164:===== 10 ['finding-event-labels']
225:===== 11 ['finding-no-event-files']
228:===== 12 ['finding-judgement-levels']
239:===== 13 ['finding-participant-ages']
265:===== 14 ['finding-sub-02-trials']
[... 8 more lines not kept]
```

**Agent**

That error comes from my dev runner (pickling from a namespace that isn't `__main__`), not the notebook. The computation is cached, so the rerun will be quick.

**Agent calls Bash**

```bash
sed -i "s/g={'__name__':'__main__'}/g=globals()/; s/^for i,c in enumerate/for _i,_c in enumerate/; s/if c\['cell_type'\]/if _c['cell_type']/; s/s=''.join(c\['source'\])/_s=''.join(_c['source'])/; s/^    if i==1:/    if _i==1:/" $TMPDIR/dev/run.py
python3 - <<'E'
import os,re
p=os.environ['TMPDIR']+'/dev/run.py'
s=open(p).read(); h,t=s.split("    if _i==1:\n"); body,rest=t.split("    print('====='")
body=re.sub(r'\b(s|a|b|blk|v)\b(?!\')',r'_\1',body); body=body.replace("else:\\n    \"","else:\\n    \"")
rest="    print('====='"+rest
rest=rest.replace("=====',i,c[","=====',_i,_c[").replace("t=time.time()","_t=time.time()").replace("compile(s,f'cell{i}'","compile(_s,f'cell{_i}'").replace("time.time()-t","time.time()-_t").replace("),g); g['plt']","),globals()); globals()['plt']")
open(p,'w').write(h+"    if _i==1:\n"+body+rest)
E
tail -14 $TMPDIR/dev/run.py
P=../../executed/hassall-2022/.venv/bin/python; time $P $TMPDIR/dev/run.py reproduce_hassall_2022.ipynb $TMPDIR/nb1.pkl > $TMPDIR/nb1.txt 2>$TMPDIR/nb1.err; tail -3 $TMPDIR/nb1.err; grep "took" $TMPDIR/nb1.txt; sed -n '/===== 6 /,/===== 10 /p' $TMPDIR/nb1.txt
```

```
import json,sys,os,pickle,re,time
os.chdir('entries/hassall-2022'); sys.path.insert(0,'.')
import matplotlib; matplotlib.use('Agg')
f,cache=sys.argv[1],sys.argv[2]; nb=json.load(open(f)); g=globals()
for _i,_c in enumerate(nb['cells']):
    if _c['cell_type']!='code': continue
    _s=''.join(_c['source'])
    if _i==1:
        _a=_s.index('with ProcessPoolExecutor(4) as pool:\n'); _b=_s.index('\n',_s.index('pool.map(',_a))
        _blk=_s[_a:_b]; _v=_blk.split('\n')[1].split('=')[0].strip()
        _s=_s[:_a]+f"import os,pickle\nif os.path.exists({cache!r}): {_v}=pickle.load(open({cache!r},'rb'))\nelse:\n    "+_blk.replace('\n','\n    ')+f"\n    pickle.dump({_v},open({cache!r},'wb'))"+_s[_b:]
    print('=====',_i,_c['metadata'].get('tags',''),flush=True); _t=time.time()
    exec(compile(_s,f'cell{_i}','exec'),globals()); globals()['plt'].close('all')
    if time.time()-_t>10: print('[took %.0f s]'%(time.time()-_t))

real	0m38.179s
user	1m54.856s
sys	0m1.499s
[took 15 s]
===== 6 ['sanity']
[... 64 more lines not kept]
```

**Agent calls Bash**

```bash
F=$TMPDIR/nb1.txt; g(){ sed -n "/===== $1 /,/===== /p" $F | grep -v "^sub-"; }; grep -n "=====" $F | cut -d= -f6- | tr '\n' ';'; for i in 32 45 49 57 62 66 ; do g $i; done; awk '/===== (72|75|78|81|82|84) /{p=1} /===== (69) /{p=0} p' $F | grep -v "^sub-"
```

```
1 ; 2 ; 4 ['sanity']; 5 ['sanity']; 6 ['sanity']; 7 ['sanity']; 10 ['finding-event-labels']; 11 ['finding-no-event-files']; 12 ['finding-judgement-levels']; 13 ['finding-participant-ages']; 14 ['finding-sub-02-trials']; 15 ['finding-eeg-metadata']; 16 ['finding-sub-12-stray-event']; 18 ['claim:fig1-simulation-unmixing']; 21 ['claim:fig2a-production-intervals']; 24 ['claim:fig2b-perception-judgements']; 27 ['claim:sifig3-erp-ramping']; 30 ; 32 ; 35 ['claim:fig3a-scaled-component-production']; 38 ['claim:fig3b-scaled-component-perception']; 41 ['claim:fig3ab-scaled-negative-central']; 44 ['claim:fig3ab-topographies-distinct']; 47 ['claim:fig3-model-fit-production', 'claim:fig3-model-fit-perception']; 49 ; 53 ['claim:sifig5-6-single-subject']; 56 ['claim:fig3-preprobe-fixed-vs-scaled']; 59 ['claim:fig4a-scaling-index-production', 'claim:fig4b-scaling-index-perception']; 61 ; 64 ['claim:fig4-original-is-mixture']; 67 ; 69 ['claim:fig5d-pc2-response-time']; 72 ['claim:fig5-pc1-pc2-shapes']; 75 ['claim:sitable5-pca-variance-production']; 78 ['claim:sifig4-pc2-shifts-latency']; 81 ['claim:sifig9-vif-low']; 84 ;===== 32 
Mean VIF in perception:
                           reading  cue, peak  probe, largest  scaled, first point  scaled, last point two largest steps of the scaled curve (%)
perception, cue to probe (Methods)       5.35            5.35                 5.50                5.50                                  [92, 97]
  perception, cue to target (code)       6.48            1.08                 6.89                1.07                                  [32, 49]
SI Fig. 9, perception, read by eye: cue peak about 6.5, probe flat near 1, scaled about 6.9 at the first point and near 1 at the last, steps near 33 and 49%
===== 35 ['claim:fig3a-scaled-component-production']
===== 49 
      task                data                    error on               full against fixed-only lower in  median reduction (%)
production                 EEG                 data fitted  t(
[... 165 more lines not kept]
```

**Agent calls Bash**

```bash
F=$TMPDIR/nb1.txt; awk '/=====/{p=0} /fig5d-pc2|fig3-preprobe/{p=1} p' $F | grep -v "^sub-"; sed -n '/largest per participant:/,/^===/p' $F; cp $F $TMPDIR/nb1_new.txt; python3 - <<'E'
# compare with the earlier executed outputs: lines that disappeared
import os
t=os.environ['TMPDIR']; new=set(open(t+'/nb1.txt').read().split('\n'))|set(open(t+'/dm.txt').read().split('\n'))
for l in open(t+'/out.txt').read().split('\n'):
    if l not in new and not l.startswith('====='): print('GONE',l[:160])
E
```

```
===== 56 ['claim:fig3-preprobe-fixed-vs-scaled']
The significant cluster includes the last point of the interval: {'production': False, 'P1': False, 'P2': True}
Its extent (%) at the alpha of the task and at 0.05 in all: {'production': ([39.1, 86.7], [13.0, 100.0]), 'P1': (None, [50.6, 75.8]), 'P2': ([50.9, 100.0], [35.5, 100.0])}
Scaled component over the last 5% of the interval (uV), at P3 in production and FC1 in perception: {'production': '-2.64, t(19) = -2.72, p = 0.014, d = -0.61', 'P1': '0.89, t(19) = 0.71, p = 0.49, d = 0.16', 'P2': '-4.06, t(19) = -4.30, p = 0.00039, d = -0.96'}

Response- or probe-locked fixed component at FCz, (a) -200 to 0 ms (uV): production -2.80, P1 -2.02, P2 -0.29
  absolute value, production against P1: 3.09 and 2.78, t(19) = 0.50, p = 0.62, d = 0.11; signed values: t(19) = -0.92, p = 0.37, d = -0.21
  absolute value, production against P2: 3.09 and 0.79, t(19) = 5.10, p = 6.3e-05, d = 1.14; signed values: t(19) = -4.39, p = 0.00031, d = -0.98

Response- or probe-locked fixed component at FCz, (b) -100 to 0 ms (uV): production -3.44, P1 -2.72, P2 -0.45
  absolute value, production against P1: 3.59 and 3.28, t(19) = 0.43, p = 0.67, d = 0.10; signed values: t(19) = -0.85, p = 0.41, d = -0.19
  absolute value, production against P2: 3.59 and 0.87, t(19) = 5.44, p = 3e-05, d = 1.22; signed values: t(19) = -5.39, p = 3.4e-05, d = -1.20

Per participant, -200 to 0 ms (uV):
        production    P1    P2

P1: (fixed part, scaled part) holds, draws 1 to 5: [(False, False), (False, False), (False, False), (False, False), (False, False)]

fig3-preprobe with P1, outcome under each of the five seeds: ['not_reproduced', 'not_reproduced', 'not_reproduced', 'not_reproduced', 'not_reproduced']

[... 58 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '/===== 61 /,/===== 64/p' $TMPDIR/nb1.txt; cd  sed -n '/^findings:/,$p' attempts/hassall-2022-01.yaml | grep -n "kind:"; ls schema* */*.schema.json 2>/dev/null; python3 - <<'E'
import json,glob
for f in glob.glob('**/attempt*.json',recursive=True):
    if '.venv' in f: continue
    s=json.load(open(f)); print(f); t=json.dumps(s['properties'].get('verifications'))+json.dumps(s.get('$defs',{}).get('verification','')) ; print(t[:3000]); print(json.dumps(s['properties']['findings'])[:1500])
E
sed -n 405,440p tools/entry.py; head -12 questions/laquitaine-2024.yaml; grep -h "^dataset:" questions/*.yaml | grep openneuro | head -3
```

```
===== 61 
production (a) 1 - SSE/SST, no scaled component: fixed-only -0.329, scaled-only -0.155; t in surrogates 1 to 5 [2.85, 1.67, -0.57, -0.52, 0.99] ; claimed difference found (t > 0, p < 0.05) in 1 of 5
production (b) squared correlation, no scaled component: fixed-only 0.293, scaled-only 0.245; t in surrogates 1 to 5 [1.05, -0.3, -2.48, -1.45, -0.33] ; claimed difference found (t > 0, p < 0.05) in 0 of 5
P1 (a) 1 - SSE/SST, no scaled component: fixed-only -0.879, scaled-only -0.060; t in surrogates 1 to 5 [3.02, 2.98, 3.56, 3.43, 4.57] ; claimed difference found (t > 0, p < 0.05) in 5 of 5
P1 (b) squared correlation, no scaled component: fixed-only 0.272, scaled-only 0.275; t in surrogates 1 to 5 [0.16, -0.28, -0.89, 0.19, 1.33] ; claimed difference found (t > 0, p < 0.05) in 0 of 5
P2 (a) 1 - SSE/SST, no scaled component: fixed-only -0.743, scaled-only -0.428; t in surrogates 1 to 5 [2.04, 0.08, 0.77, 1.89, 1.68] ; claimed difference found (t > 0, p < 0.05) in 0 of 5
P2 (b) squared correlation, no scaled component: fixed-only 0.222, scaled-only 0.158; t in surrogates 1 to 5 [-0.8, -1.63, -2.53, -0.54, -0.2] ; claimed difference found (t > 0, p < 0.05) in 0 of 5
===== 64 ['claim:fig4-original-is-mixture']
2:- kind: metadata_error
18:- kind: metadata_insufficient
28:- kind: metadata_error
38:- kind: other
50:- kind: data_missing
60:- kind: metadata_error
73:- kind: other
83:- kind: code_mismatch
89:- kind: methods_unavailable
94:- kind: paper_inconsistency
100:- kind: methods_unavailable
106:- kind: methods_unavailable
[... 70 more lines not kept]
```

**Agent**

Now the prose: each conclusion gets matched to the printed numbers.

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/prose1.py <<'E'
import json
P='entries/hassall-2022/reproduce_hassall_2022.ipynb'
nb=json.load(open(P)); C=nb['cells']
src=lambda c:''.join(c['source'])
def rep(a,b):
    hit=[c for c in C if c['cell_type']=='markdown' and a in src(c)]
    assert len(hit)==1 and src(hit[0]).count(a)==1,(len(hit),a)
    hit[0]['source']=src(hit[0]).replace(a,b).splitlines(True)
rep('''- The share of samples removed (9.67% and 4.7%) is close to the paper's 10.16% and 3.75%, and the penalty is 10,000 in 18 of 20
  participants in production, as in SI Table 7. In perception it is 10,000 in 19 of 20, where the paper has all 20.
- ICA stopped at its limit of 512 steps in 4 of 100 runs, in sub-03 and sub-11. These runs are kept, as in the paper's software.''',
'''- The share of samples removed (9.67% and 4.7%) is close to the paper's 10.16% and 3.75%. The intervals differ: 5.62 here against
  1.26 in the paper for production. The paper's script divides the SD by n where a confidence interval takes the square root of n.
  Computed its way, production agrees (1.26 and 1.26) and perception does not (0.57 against 1.36), so the samples removed in
  perception vary less between participants here than in the paper.
- The penalty is 10,000 in 18 of 20 participants in production, as in SI Table 7. In perception it is 10,000 in 19 of 20, where the
  paper has all 20.
- ICA stopped at its limit of 512 steps in 4 of 100 runs, in sub-03 and sub-11. These runs are kept, as in the paper's software.
- The ICA of sub-11 was trained on 84 of its 360 epochs and that of sub-12 on 187, as the rest had artifacts. In every other
  participant at least 90% were used. The section "Sensitivity" gives the outcomes without these participants.
- Every participant has one removed component with a probability of "eye" of 0.92 or more, largest at Fp1 or Fp2. Others are removed
  at 0.48 to 0.98. The largest probability kept is 0.44. The rule (most probable class) is the code's. Whether EEGLAB would remove the
  same components was not checked, as it was not run.''')
rep('@@ADOPT@@','''**P2 is adopted where the two readings disagree.** Under P2 the VIF has the features of SI Fig. 9: a cue peak of 6.48 (figure about
6.5), a flat probe curve (at most 1.08), a first scaled point of 6.89 (about 6.9), no rise at the end (1.07), and steps at 32 and 49% of
the interval. Under P1 the probe and the end of the scaled curve rise to 5.35 and 5.50, which the figure does not show. So the design
behind the paper's figure is P2, the code's, although the Methods describe P1. This is an assumption about the printed EEG results,
and it decides four outcomes: fig3ab-scaled-negative-central, fig3ab-topographies-distinct, fig3-preprobe-fixed-vs-scaled and
fig4-original-is-mixture. P1 is shown for each.''')
rep('''100%, longer, as the Methods say.''','''100%, longer, as the Methods say. The end of the cluster depends on two participants: without sub-11 and sub-12, whose ICA is in doubt,
it spans 36.7 to 76.1%, which would be a partial reproduction (section "Sensitivity").''')
rep('''51.2 and 42.7%, so three of the five draws meet the paper's extent and two do not.''','''51.2 and 42.7%, so three of the five draws meet the paper's extent and two do not. The outcome is on the border between partial and full
reproduction, and the claim's own seed decides it.''')
rep('''lowest channel is F4, so the claim would hold in part. The five draws agree under each reading. P2 is adopted because the paper's SI
Fig. 9 fits it and the paper's FC1 cluster appears only with it.''','''lowest channel is F4, so the claim would hold in part. The five draws agree under each reading. P2 is adopted because only it gives
the VIF of the paper's SI Fig. 9 (shown above), and the paper's FC1 cluster appears at alpha 0.01 only with it.''')
rep('''draws agree. The scaled maps are not very distinct from the fixed maps by these measures.''','''draws agree. The scaled maps are not very distinct from the fixed maps by these measures. Without sub-11 and sub-12 no fixed map passes
both, which would be not reproduced (section "Sensitivity").''')
rep('''larger (t = -3.97, d = -0.89). The reduction is small, 0.08 to 1.48% of the error, and it is measured on the data used for the fit.''','''larger (t = -3.97, d = -0.89). The reduction is small, 0.08 to 1.48% of the error, and it is measured on the data used for the fit, as
in the paper. The outcome follows the criterion. It is not evidence for a scaled component, as the check below shows.''')
rep('''in all five draws for both tasks.''','''in all five draws for both tasks. The same reservation applies.''')
rep('@@FITCHECK@@','''The paper's comparison cannot fail in practice. On surrogate EEG without a scaled component the full model also has the lower error on
the data fitted, in at least 19 of 20 participants, with t from -4.80 to -7.69 over tasks, readings and surrogates, and a median
reduction of 0.13 to 0.25%, against 0.22 to 0.33% in the EEG. On held-out random samples the full model stays ahead in the EEG
(t = -2.22 to -5.10), but neighbouring samples then fall on both sides of the split. On held-out contiguous tenths it is not ahead:
t = -0.22 in production and 0.83 in perception under P2, and it is worse under P1 (t = 2.37). It does lose less there than on the
surrogates (by 0.223, 0.202 and 0.155 points of the error; p = 0.0042, 0.0022 and 0.027), which is some evidence that the scaled
columns capture signal, too little to pay for 330 more columns.''')
rep('''outcome depends wholly on the reading of the regressor. The statement's "almost no fixed-time activity" is what P2 gives.''','''outcome depends wholly on the reading of the regressor. The statement's "almost no fixed-time activity" is what P2 gives.

The scaled part compares clusters found at different alphas, 0.001 in production and 0.01 in perception, as in the paper. At alpha 0.05
in both, the production cluster also reaches 100% (13.0 to 100%), and the contrast is gone. The scaled component over the last 5% of the
interval is below zero in production too (-2.64 uV at P3, p = 0.014; perception under P2 -4.06 uV at FC1, p = 0.00039). "Little scaled
contribution" before the response is therefore a matter of the threshold, while the difference in fixed-time activity is not.''')
rep('''2.41 (b), with p from 0.0038 to 0.026 (paper t = 2.63, d = 0.59). Over the five draws the largest p is 0.033 (P1, formula b).''','''2.41 (b), with p from 0.0038 to 0.026 (paper t = 2.63, d = 0.59). Over the five draws the largest p is 0.033 (P1, formula b). The result
is not robust to the participants: without sub-11 and sub-12 formula (b) gives t = 2.13 (P1) and 1.96 (P2) with 18 participants, below
the 2.11 needed under P2.

The support rests on formula (b). On surrogate EEG without a scaled component, formula (a) finds the claimed difference in 5 of 5
surrogates under P1 and in 1 of 5 in production, while formula (b) never does.''')
s=[c for c in C if '@@SENS@@' in src(c)][0]
rep('''-12.60, F(2, 38) = 10.18, p = 0.00029; (b) 9.91, -4.79, -10.40, F = 8.10, p = 0.0012; (c) 6.48, -7.76, -9.14, F = 5.20, p = 0.01. The
paper has 11.56, -1.06, -11.50 and F = 6.18, p = 0.005. Over the five draws the largest p is 0.0103.''','''-12.60, F(2, 38) = 10.18, p = 0.00029; (b) 9.91, -4.79, -10.40, F = 8.10, p = 0.0012; (c) 6.48, -7.76, -9.14, F = 5.20, p = 0.01. The
paper has 11.56, -1.06, -11.50 and F = 6.18, p = 0.005. Over the five draws the largest p is 0.0103. The effect is also there when the
regression has no penalty (F = 7.79, 6.00 and 6.85), the variant that explains the paper's variances below.''')
rep('''taking either half of the participants give 65.8 to 83.8% for PC1, so none of them explains the difference. The same function gives the
paper's values in the decision-making task (`decision_making.ipynb`), so the difference is likely to lie in the data that enter the
PCA. The first component is still dominant.''','''taking either half of the participants give 65.8 to 83.8% for PC1. Leaving out sub-11 and sub-12, keeping epochs with artifacts and
skipping the ICA give 75.5 to 84.9%. None of these explains the difference. The bins hold about 19 trials, 13 at least.

The penalty of the regression does explain it. With the fixed-time components estimated without a penalty and all 32 channels in the
PCA (reading c, the code's), PC1 and PC2 explain 88.75 and 4.96, 87.88 and 5.77, and 89.26 and 4.50%, all six within tolerance of the
paper (89.20 and 4.54, 88.84 and 5.03, 89.68 and 4.23) and in all five draws. With the other electrodes PC2 stays too large. This
suggests that the values of SI Table 5 come from a regression without the penalty the Methods describe. In decision making the penalised
regression gives the paper's values and the other does not (`decision_making.ipynb`). The outcome stays as it is, because the criterion,
like the Methods, takes the penalised regression. What was done is a question for the paper's authors.''')
rep('''the draw: under the reading of the legend it holds in 2, 2, 3, 2 and 2 intervals.''','''the draw: under the reading of the legend it holds in 2, 2, 3, 2 and 2 intervals. This is a borderline outcome: it turns on one sample of
5 ms, and one draw of five would give a full reproduction.''')
rep('''paper's SI Fig. 9 for perception. In 5 participants a column reaches 10 or more in production (largest 11.8).''','''paper's SI Fig. 9 for perception. In 5 participants a column reaches 10 or more in production (largest 11.8).

In production the peaks (7.59, 7.57 and 7.16) are lower than in SI Fig. 9 (about 8.5, 8.5 and 8). The few very long response times do
this: they lower the VIF of sub-12, sub-14 and sub-15 to 2.3 to 2.9. Without response times over 10 s the peaks are 8.25, 8.24 and
7.77, and without those over 5 s 8.91, 8.91 and 8.35, on either side of the figure. The paper's design matrix may have left out some of
these trials. The code read here builds it from all of them. Under every one of these choices the mean stays below 10.''')
rep('@@SENS@@','''Most outcomes stay without these participants. Three claims would get a lower one, and the notes of each say so:

- fig3a-scaled-component-production: the cluster ends at 76.1% (without two) or 54.8% (without three), short of the paper's 87%, which would be partial.
- fig3ab-topographies-distinct: no fixed map passes both measures, which would be not reproduced.
- fig4b-scaling-index-perception: the difference stays positive under every reading, with t from 1.93 to 3.53, and is no longer significant under all of them.

Two or three fewer participants also mean less power, so this shows how much these results lean on them, not that they are wrong. The
paper analyses all 20, so the outcomes above are those of all 20. The variance of PC1 does not move (76 to 81%).''')
rep('''| fig3b-scaled-component-perception | dataset | partially reproduced (depends on the seed) |''','''| fig3b-scaled-component-perception | dataset | partially reproduced (borderline, depends on the seed) |''')
rep('''partially reproduced (assumes the SI legend; depends on the seed) |''','''partially reproduced (assumes the SI legend; borderline, depends on the seed) |''')
rep('''- The Methods, the SI Fig. 4 legend and the code name different electrodes for the PCA. All three are run.
''','''- The Methods, the SI Fig. 4 legend and the code name different electrodes for the PCA. All three are run.

What the checks added after the first verification round show.

- The comparison of model errors (fig3-model-fit) also favours the full model on EEG without a scaled component, and on held-out
  contiguous data the full model is not better. Its outcomes follow the criterion and are not evidence for a scaled component.
- Formula (a) of the scaling index can favour the scaled-only EEG when there is no scaled component, formula (b) did not in this dataset.
- The paper's PCA variances in production (SI Table 5) come out when the regression has no penalty.
- fig3a, fig3ab-topographies-distinct and fig4b would get a lower outcome without the participants whose ICA is in doubt.
''')
assert not any('@@' in src(c) for c in C)
json.dump(nb,open(P,'w'),indent=1,ensure_ascii=False); open(P,'a').write('\n')

P='entries/hassall-2022/decision_making.ipynb'
nb=json.load(open(P)); C=nb['cells']
rep('''- The share of samples removed, 6.20%, is close to the 5.56% of the Methods.''','''- The share of samples removed, 6.20%, is close to the 5.56% of the Methods. The interval is wider, because the paper's script divides the
  SD by n and not by its square root. Computed its way, the half-width is 0.60 (paper 0.57).''')
rep('''d = -1.83), and as a mean t(17) = -7.46. It is lower in all 18 participants, by 0.08 to 0.60%, on the data used for the fit.''','''d = -1.83), and as a mean t(17) = -7.46. It is lower in all 18 participants, by 0.08 to 0.60%, on the data used for the fit. The outcome
follows the criterion. It is not evidence for a scaled component, as the check below shows.''')
rep('@@FITCHECK@@','''On surrogate EEG without a scaled component the full model also has the lower error on the data fitted, in all 18 participants
(t = -9.91 to -19.03 over five surrogates), so the paper's comparison cannot fail in practice. On held-out contiguous tenths the full
model is not better in the EEG (t = -0.57, lower in 8 of 18). It loses less there than on the surrogates (by 0.118 points of the error,
t(17) = 4.92, p = 0.00013), which is some evidence that the scaled columns capture signal.''')
rep('''The code's split gives t = 3.52 and 7.36.''','''The code's split gives t = 3.52 and 7.36.

Part of this difference comes without scaling. On surrogate EEG with no scaled component the scaled-only index is also higher, with
t = 2.46 to 3.67 for (a) and 1.91 to 5.25 for (b), significant in 5 and 4 of 5 surrogates. The EEG gives larger values than any of them
(5.94 and 8.48).

The code does not read C1 for these two signals. `analysis_04_sf_and_beh.m` resizes every epoch to 64 rows and takes row 35, "C1". The
fixed-only and scaled-only EEG have 62 channels, so that row is F2 (weight 0.985), while in the original EEG with 64 channels it is C1.
With that row the claim holds as well, t(17) = 5.03 (a) and 5.30, d = 1.25 (b), close to the paper's 5.45 and 1.29. The criterion names
C1, which is used here.''')
rep('''splits, but the signals compared then have different references.''','''splits, but the signals compared then have different references. In the code they also come from different channels (F2 and C1, see above).
With all of the code's choices the order holds under both formulas and both splits. With its row alone, and the original re-referenced, it
holds with (a) and not with (b), again one formula of two.

The criterion asks for both formulas and does not say what one alone gives. It is called partial here because the protocol calls a result
that holds only in part partially reproduced. Read strictly it would be not reproduced.''')
rep('''With the 18 central electrodes (a, the Methods) it is not: 4.32, 1.23 and -1.75, F(2, 34) = 2.24, p = 0.122. The criterion asks for both.''','''With the 18 central electrodes (a, the Methods) it is not: 4.32, 1.23 and -1.75, F(2, 34) = 2.24, p = 0.122. The criterion asks for both
and does not say what one alone gives. It is called partial because the effect holds only in part. Read strictly it would be not
reproduced.''')
rep('''80.44 and 10.41% with the 18, within tolerance under both.''','''80.44 and 10.41% with the 18, within tolerance under both. Without the penalty in the regression they would be 66.08 and 23.24%, and 70.68
and 20.03%, so in this task the paper's values fit the penalised regression, unlike in production.''')
rep('''the central set, and its peak channel differs from those of the cue map (Pz) and the decision map (NFPz). The prediction halves of the two
joint claims are missing, so they stay blocked.''','''the central set. Its peak channel differs from those of the cue map (Pz) and the decision map (NFPz). NFPz has no standard position and no
neighbours in the template. Without it the decision map peaks at Pz, which also differs.

The two joint claims stay blocked, although their decision-making halves can be computed. Each depends on
fig3c-scaled-component-prediction, which is blocked, and the protocol blocks a claim that depends on a blocked claim. The criterion of
fig3cd-scaled-negative-central gives a partial reproduction when the finding "holds in one task". That describes a test of both tasks in
which one fails. Here the other task is unknown: decision making passes, so the claim would be reproduced or partially reproduced, and
which of the two depends on the data that could not be read. For fig3cd-topographies-distinct, measure (b) holds for both
decision-making maps, and measure (a) needs the prediction map.''')
rep('''the code uses Pz; both choose 10,000 for everyone.''','''the code uses Pz; both choose 10,000 for everyone. The scaling index is read at C1, where the code in effect reads F2 for the fixed-only and
scaled-only EEG.

The comparison of model errors, and in part the scaling index, also come out as claimed on EEG without a scaled component, so their
outcomes are weak evidence for one.''') if any('the code uses Pz; both choose 10,000 for everyone.' in src(c) for c in C) else rep('''where the code uses Pz; both choose 10,000 for
everyone.''','')
json.dump(nb,open(P,'w'),indent=1,ensure_ascii=False); open(P,'a').write('\n')
E
python3 $TMPDIR/dev/prose1.py && git diff --stat; python3 -c "
from scipy import stats" 2>/dev/null; executed/hassall-2022/.venv/bin/python -c "
from scipy import stats
print(stats.t.ppf(.975,17), [2*stats.t.sf(x,17) for x in (2.13,1.96,2.36)],[2*stats.t.sf(x,16) for x in (2.01,1.93)])"; grep -n "both choose" -A2 entries/hassall-2022/decision_making.ipynb
```

```
entries/hassall-2022/decision_making.ipynb        | 122 +++++++-
 entries/hassall-2022/reproduce_hassall_2022.ipynb | 359 ++++++++++++++++++++--
 entries/hassall-2022/temporal_scaling.py          | 146 +++++++--
 3 files changed, 573 insertions(+), 54 deletions(-)
2.1098155778333156 [np.float64(0.048077897876245036), np.float64(0.06659815502831898), np.float64(0.030490507267562368)] [np.float64(0.061603181407171415), np.float64(0.0715304611260387)]
644:    "them is not published. The penalty is chosen at FCz as in the Methods, where the code uses Pz; both choose 10,000 for everyone. The scaling index is read at C1, where the code in effect reads F2 for the fixed-only and\n",
645-    "scaled-only EEG.\n",
646-    "\n",
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/prose2.py <<'E'
import json
def edit(P,pairs):
    nb=json.load(open(P))
    for a,b in pairs:
        hit=[c for c in nb['cells'] if c['cell_type']=='markdown' and a in ''.join(c['source'])]; assert len(hit)==1,(len(hit),a)
        hit[0]['source']=''.join(hit[0]['source']).replace(a,b).splitlines(True)
    json.dump(nb,open(P,'w'),indent=1,ensure_ascii=False); open(P,'a').write('\n')
edit('entries/hassall-2022/reproduce_hassall_2022.ipynb',[
('''The paper's comparison cannot fail in practice. On surrogate EEG without a scaled component the full model also has the lower error on
the data fitted, in at least 19 of 20 participants, with t from -4.80 to -7.69 over tasks, readings and surrogates, and a median
reduction of 0.13 to 0.25%, against 0.22 to 0.33% in the EEG.''','''The paper's comparison comes out in favour of the full model whether or not there is a scaled component. On surrogate EEG without one
the full model also has the lower error on the data fitted, with t from -4.80 to -7.69 over tasks, readings and surrogates. In the first
surrogate it is lower in 19 or 20 of 20 participants, with a median reduction of 0.13 to 0.25%, against 0.22 to 0.33% in the EEG.'''),
('''is not robust to the participants: without sub-11 and sub-12 formula (b) gives t = 2.13 (P1) and 1.96 (P2) with 18 participants, below
the 2.11 needed under P2.''','''leans on two participants: without sub-11 and sub-12 formula (b) gives t = 2.13 under P1 and 1.96 under P2, and the second is no longer
significant (section "Sensitivity").''')])
edit('entries/hassall-2022/decision_making.ipynb',[
('''On surrogate EEG without a scaled component the full model also has the lower error on the data fitted, in all 18 participants
(t = -9.91 to -19.03 over five surrogates), so the paper's comparison cannot fail in practice.''','''On surrogate EEG without a scaled component the full model also has the lower error on the data fitted (t = -9.91 to -19.03 over five
surrogates, lower in 18 of 18 participants in the first). So the paper's comparison comes out in favour of the full model whether or not
there is a scaled component.''')])
p='entries/hassall-2022/README.md'; s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
rep('Partially reproduced (depends on the seed) |','Partially reproduced (borderline, depends on the seed) |')
rep('Partially reproduced (rests on an assumption, depends on the seed) |','Partially reproduced (borderline, rests on an assumption, depends on the seed) |')
rep('''code that it ends at the target time. Both are shown, and the code's is adopted where they disagree.
''','''code that it ends at the target time. Both are shown, and the code's is adopted where they disagree, because only it gives the variance
inflation of the paper's SI Fig. 9. The first notebook shows the comparison.

What the reproduced outcomes do and do not show:

- The better fit of the model with a scaled component is measured on the data used for the fit. The same test also favours that model
  on surrogate EEG without a scaled component, and on held-out contiguous data it is not better. These outcomes follow the paper's test
  and are not evidence for a scaled component. In decision making the scaling index, too, is higher for scaled-only EEG in most surrogates.
- The variances of SI Table 5 for production, not reproduced with the regression the Methods describe, come out within tolerance when the
  regression has no penalty.
- The ICA of sub-11 and sub-12 was trained on few epochs. Without them the production cluster, the distinct scalp maps and the scaling
  index in perception would get a lower outcome.
''')
rep('It takes about 12 minutes, most of it ICA, which is run\n  five times per participant.','It takes about 15 minutes, most of it ICA, which is run\n  five times per participant, and the checks on surrogate EEG.')
open(p,'w').write(s)
p='entries/hassall-2022/entry.yaml'; s=open(p).read(); rep('runtime_minutes: 12','runtime_minutes: 15'); rep('runtime_minutes: 3','runtime_minutes: 4'); open(p,'w').write(s)
E
python3 $TMPDIR/dev/prose2.py; sed -i 's/It takes about three minutes/It takes about four minutes/' entries/hassall-2022/README.md
grep -n "Trials per bin" $TMPDIR/nb1.txt; grep -rn "rather\|—" entries/hassall-2022/*.md entries/hassall-2022/*.py entries/hassall-2022/*.ipynb | head
(python3 tools/entry.py check entries/hassall-2022 2>&1 | tail -20); python3 - <<'E'
import json
s=json.load(open('schemas/attempt.schema.json')); 
def find(o,k,p=''):
    if isinstance(o,dict):
        for a,b in o.items():
            if a==k: print(p,json.dumps(b)[:2500]); 
            find(b,k,p+'/'+a)
find(s,'verifications')
E
date -u
```

```
696:Trials per bin: mean 18.8 ; smallest and largest by participant: {'sub-01': '19-20', 'sub-02': '13-14', 'sub-03': '20-20', 'sub-04': '19-20', 'sub-05': '19-20', 'sub-06': '20-20', 'sub-07': '18-20', 'sub-08': '20-20', 'sub-09': '19-20', 'sub-10': '18-20', 'sub-11': '18-19', 'sub-12': '17-19', 'sub-13': '17-20', 'sub-14': '17-19', 'sub-15': '17-19', 'sub-16': '13-18', 'sub-17': '19-20', 'sub-18': '19-20', 'sub-19': '17-20', 'sub-20': '19-20'}
0 error(s)
/properties {"type": "array", "items": {"type": "object", "additionalProperties": false, "required": ["date", "kind", "by", "results"], "properties": {"date": {"type": "string", "format": "date"}, "kind": {"enum": ["agent", "person", "paper_author"]}, "by": {"type": "string"}, "results": {"type": "array", "items": {"type": "object", "additionalProperties": false, "required": ["claim", "agrees"], "properties": {"claim": {"type": "string"}, "agrees": {"type": "boolean"}, "reason": {"description": "The verifier's reason, in its own words.", "type": "string"}, "response": {"description": "What the author changed or replied, kept apart from the verifier's reason.", "type": "string"}, "outcome": {"description": "The outcome the verifier would give.", "enum": ["reproduced", "partially_reproduced", "not_reproduced", "blocked"]}}}}, "reviewed": {"description": "What was reviewed, e.g. a commit, when the attempt changed afterwards.", "type": "string"}, "findings": {"description": "From protocol pilot-18, in round 2: what the verifier said of each finding the record rates `critical` (docs/protocol.md, the attempt record).", "type": "array", "items": {"type": "object", "additionalProperties": false, "required": ["finding", "agrees"], "properties": {"finding": {"description": "The finding's number in this record's `findings`, from 1.", "type": "integer", "minimum": 1}, "agrees": {"description": "Whether the verifier agreed that the outputs show the finding and that it is critical.", "type": "boolean"}, "severity": {"descriptio
[... 1 more lines not kept]
```

**Agent**

The entry check passes. One unused variant field to drop, then the required clean run, which takes about 18 minutes because every participant's ICA is recomputed from the archive.

**Agent calls Bash**

```bash
sed -i 's/g\["bins_free"\], g\["mean_free"\] = free\["bins"\], free\["mean"\]/g["bins_free"] = free["bins"]/' entries/hassall-2022/temporal_scaling.py; grep -n 'bins_free' entries/hassall-2022/temporal_scaling.py; uvx -q ruff check --select F entries/hassall-2022/temporal_scaling.py 2>&1 | tail -5; free -g | sed -n 2p; time python tools/entry.py all entries/hassall-2022 2>&1 | grep -v onnx | tail -15; date -u
```

```
620:            g["bins_free"] = free["bins"]
831:        g["bins_free"] = np.stack([ep[ok & (b == q)].mean(0) for q in range(3)]).astype(np.float32)
All checks passed!
Mem:              15           1           8           0           6          14
Installed kernelspec registry-hassall-2022 in executed/hassall-2022/.venv/share/jupyter/kernels/registry-hassall-2022
0 error(s)
pass  reproduce_hassall_2022.ipynb  (876 s)
pass  decision_making.ipynb  (208 s)

real	18m25.435s
user	57m58.904s
sys	3m26.786s
Tue Dec 29 09:23:42 UTC 2026
[This command modified 1 file you've previously read: entries/hassall-2022/temporal_scaling.py. Call Read before editing.]
```

**Agent**

The clean run passes. Next I'll check that its outputs match the ones I wrote the conclusions from, then look at the new figures.

**Agent calls Bash**

```bash
python3 - <<'E'
import json,os,base64
t=os.environ['TMPDIR']; dev=set(open(t+'/nb1.txt').read().split('\n'))|set(open(t+'/dm.txt').read().split('\n'))
for f in ('reproduce_hassall_2022','decision_making'):
    nb=json.load(open(f'executed/hassall-2022/{f}.ipynb'))
    for i,c in enumerate(nb['cells']):
        for o in c.get('outputs',[]):
            for l in ''.join(o.get('text',[])).split('\n'):
                if l not in dev: print(f[:6],i,'DIFF',l[:200])
            if o.get('output_type')=='error': print('ERR',i)
            if (f[0],i) in (('r',7),('r',32)) and 'data' in o and 'image/png' in o['data']: open(f'{t}/fig{i}.png','wb').write(base64.b64decode(o['data']['image/png']))
E
ls $TMPDIR/*.png
```

```
reprod 1 DIFF [0;93m2026-12-29 09:06:06.519659034 [W:onnxruntime:Default, device_discovery.cc:95 GetPciBusId] Skipping pci_bus_id for PCI path at "/sys/devices/LNXSYSTM:00/LNXSYBUS:00/ACPI0004:00/MSFT1000:00/5620e
reprod 1 DIFF [0;93m2026-12-29 09:06:15.158489426 [W:onnxruntime:Default, device_discovery.cc:95 GetPciBusId] Skipping pci_bus_id for PCI path at "/sys/devices/LNXSYSTM:00/LNXSYBUS:00/ACPI0004:00/MSFT1000:00/5620e
reprod 1 DIFF [0;93m2026-12-29 09:06:17.221590460 [W:onnxruntime:Default, device_discovery.cc:95 GetPciBusId] Skipping pci_bus_id for PCI path at "/sys/devices/LNXSYSTM:00/LNXSYBUS:00/ACPI0004:00/MSFT1000:00/5620e
reprod 1 DIFF [0;93m2026-12-29 09:07:03.489800346 [W:onnxruntime:Default, device_discovery.cc:95 GetPciBusId] Skipping pci_bus_id for PCI path at "/sys/devices/LNXSYSTM:00/LNXSYBUS:00/ACPI0004:00/MSFT1000:00/5620e
reprod 1 DIFF 20 participants of ds004200 version 1.0.1, 5 draws each, in 13.8 min
/tmp/claude-1001/fig32.png
/tmp/claude-1001/fig7.png
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/record.py <<'E'
import re,yaml,io
P='attempts/hassall-2022-01.yaml'; d=yaml.safe_load(open(P)); O={o['claim']:o for o in d['outcomes']}
def add(c,t): O[c]['notes']=O[c]['notes'].rstrip()+' '+t
def dev(c,t): O[c].setdefault('deviations',[]).append(t)
NULL=("Checks added after round 1 (not the paper's). On surrogate EEG without a scaled component the full model also has the lower error on the data fitted, ")
add('fig3-model-fit-production',NULL+"t = -4.85 to -7.69 over five surrogates. On held-out contiguous tenths of the EEG the full model is not better, t(19) = -0.22, p = 0.83, though it loses less than on the surrogates (p = 0.0042). On held-out random samples t = -2.22. The outcome follows the criterion and is not evidence for a scaled component.")
add('fig3-model-fit-perception',NULL+"t = -4.80 to -7.27 over both readings and five surrogates. On held-out contiguous tenths of the EEG the full model is not better, t(19) = 2.37 (P1, worse) and 0.83 (P2), though it loses less than on the surrogates (p = 0.0022 and 0.027). On held-out random samples t = -5.10 and -3.30. The outcome follows the criterion and is not evidence for a scaled component.")
add('fig3-model-fit-decision',NULL+"t = -9.91 to -19.03 over five surrogates. On held-out contiguous tenths of the EEG the full model is not better, t(17) = -0.57, p = 0.57, though it loses less than on the surrogates (p = 0.00013). On held-out random samples t = -6.44. The outcome follows the criterion and is not evidence for a scaled component.")
add('fig3a-scaled-component-production',"Without sub-11 and sub-12, whose ICA was trained on 84 and 187 of 360 epochs, the cluster spans 36.7 to 76.1%, and without sub-03 as well 38.5 to 54.8%, which would be a partial reproduction.")
add('fig3b-scaled-component-perception',"The outcome is borderline between partial and full reproduction.")
O['fig3ab-scaled-negative-central']['notes']=O['fig3ab-scaled-negative-central']['notes']
add('fig3ab-topographies-distinct',"Without sub-11 and sub-12 no fixed map passes both measures under P2, which would be not reproduced.")
add('fig3-preprobe-fixed-vs-scaled',"The scaled part compares clusters at alpha 0.001 (production) and 0.01 (perception), as in the paper. At alpha 0.05 the production cluster also reaches 100%, and the contrast is gone. The scaled component over the last 5% of the interval is below zero in both (-2.64 uV, p = 0.014, and -4.06 uV, p = 0.00039).")
add('fig4a-scaling-index-production',"On surrogate EEG without a scaled component formula (a) finds the difference in 1 of 5 surrogates and (b) in none.")
add('fig4b-scaling-index-perception',"On surrogate EEG without a scaled component formula (a) finds the difference in 5 of 5 surrogates under P1 and in none under P2, and (b) in none, so the support rests on (b). Without sub-11 and sub-12, (b) gives t = 2.13 under P1 and 1.96 under P2, the second not significant, so the criterion would not be met.")
add('fig4d-scaling-index-decision',"On surrogate EEG without a scaled component the scaled-only index is also higher, significantly in 5 of 5 surrogates with (a), t = 2.46 to 3.67, and 4 of 5 with (b), t = 1.91 to 5.25, so part of the difference comes without scaling. The code reads row 35 of epochs resized to 64 rows, which in the 62-channel fixed-only and scaled-only EEG is F2 (weight 0.985) and not C1. With that row t(17) = 5.03 (a) and 5.30, d = 1.25 (b). Asked of a reader in questions/hassall-2022.yaml.")
C1="The index is read at C1, which the criterion names. The code in effect reads F2 for the fixed-only and scaled-only EEG (62 channels resized to 64 rows, row 35, task4_dm/analysis_04_sf_and_beh.m). Shown as a variant."
dev('fig4d-scaling-index-decision',C1); dev('fig4d-original-is-mixture-decision',C1)
add('fig4d-original-is-mixture-decision',"With the row the code reads for the other two signals (F2), the original re-referenced lies between them with (a) and not with (b), and before re-referencing with both, which are all of the code's choices. The channel is asked of a reader in questions/hassall-2022.yaml. The criterion asks for both formulas and defines no partial outcome. Partial is given because the result holds in part, and a strict reading would give not reproduced.")
add('fig5e-pc2-decision-time',"The criterion asks for both readings and defines no partial outcome. Partial is given because the effect holds in part, and a strict reading would give not reproduced.")
add('sitable5-pca-variance-decision',"Without a penalty in the regression the values are 70.68 and 20.03% (a) and 66.08 and 23.24% (b), so here the paper's values fit the penalised regression.")
n=O['sitable5-pca-variance-production']['notes']
a=n.index('The same function gives'); 
O['sitable5-pca-variance-production']['notes']=n[:a].rstrip()+(" Leaving out sub-11 and sub-12, keeping epochs with artifacts or skipping the ICA gives 75.5 to 84.9%. With the regression run without its penalty and all 32 channels in the PCA (the code's reading), PC1 and PC2 are 88.75 and 4.96, 87.88 and 5.77, and 89.26 and 4.50%, all six within tolerance in all five draws."
 " So SI Table 5 seems to come from a regression without the penalty the Methods describe. The criterion takes the penalised regression, so the outcome stands. In decision making the penalised regression gives the paper's values. The PC2 effect of fig5d-pc2-response-time agrees with the paper with and without the penalty. Question for the paper's authors, was the regression behind SI Table 5 in production run without a penalty?")
add('fig5d-pc2-response-time',"With the regression run without a penalty F = 7.79, 6.00 and 6.85.")
add('sifig4-pc2-shifts-latency',"The outcome is borderline, as it turns on one sample of 5 ms.")
add('sifig9-vif-low',"The production peaks (7.59, 7.57, 7.16) are lower than those of SI Fig. 9 (about 8.5, 8.5 and 8, read by eye) because of a few very long response times. Without those over 10 s they are 8.25, 8.24 and 7.77, and without those over 5 s 8.91, 8.91 and 8.35.")
J=" Kept blocked because the claim depends on a blocked claim (protocol, author, step 1.5). "
add('fig3cd-scaled-negative-central',J.strip()+" The criterion's partial outcome, \"holds in one task\", is read as a test of both tasks in which one fails. As decision making passes, the claim would be reproduced or partially reproduced, and which one depends on the data that could not be read.")
O['fig3cd-topographies-distinct']['notes']=O['fig3cd-topographies-distinct']['notes'].replace("Shown in the notebook, not an outcome.","NFPz has no standard position, and without it the decision map peaks at Pz, which also differs. Shown in the notebook, not an outcome.")
add('fig3cd-topographies-distinct',J.strip()+" Measure (b) holds for both decision-making maps, and measure (a) needs the prediction map.")
old="because SI Fig. 9 shows no rise of the variance inflation at the end of the perception interval, which only P2 gives, and because the paper's cluster around FC1 appears only with it."
newt="because only P2 gives the variance inflation of SI Fig. 9 (cue peak 6.48 here and about 6.5 in the figure, a flat probe curve, no rise at the end, steps at 32 and 49% of the interval, shown in the notebook), and because the paper's cluster around FC1 appears at alpha 0.01 only with it."
k=0
for o in d['outcomes']:
    for i,x in enumerate(o.get('deviations',[])):
        if old in x: o['deviations'][i]=x.replace(old,newt); k+=1
assert k==4,k
F=d['findings']
F[10]['statement']=("Question to the authors. Which electrodes and rows entered the PCA and SI Fig. 4, and was the production regression behind them run without a penalty? With the penalised regression of the Methods none of the three accounts gives the 89% of variance of SI Table 5 for PC1 (75 to 81% here). "
 "Without a penalty and with all 32 channels, as in the code, all six values of the table come out within tolerance. In decision making the penalised regression gives the printed values and the other does not.")
F+= [
 {'kind':'other','about':'paper','statement':"The comparison of model errors (SI Table 8) is made on the data used for the fit, and the full model has 330 more columns (153 in decision making). The same test favours the full model on surrogate EEG without a scaled component (t = -4.80 to -7.69 in production and perception, -9.91 to -19.03 in decision making). On held-out contiguous tenths of the EEG the full model is not better in any task."},
 {'kind':'code_mismatch','about':'paper','statement':"task4_dm/analysis_04_sf_and_beh.m takes row 35, commented as C1, after resizing every epoch to 64 rows. The fixed-only and scaled-only EEG have 62 channels, so for them that row is F2, while for the original EEG with 64 channels it is C1. The decision-making scaling indices of Figure 4 thus seem to compare two channels. The difference between scaled-only and fixed-only holds at both."},
 {'kind':'code_mismatch','about':'paper','statement':"The 95% confidence intervals of the share of samples removed (Methods) are computed in figures_f3_sf5_sf6_sf7_rerps.m with the SD divided by n, not by its square root, so they are too narrow by a factor of about 4.5 for 20 participants. The production interval here is 9.67 +/- 5.62%, and 1.26 the script's way, as printed."},
 {'kind':'other','about':'paper','statement':"Read as 1 minus SSE/SST, the scaling index can be higher for scaled-only than for fixed-only EEG without any scaled component. Surrogate EEG without one gives a significant difference in 5 of 5 surrogates in perception with the regressor from cue to probe, and in decision making in 5 of 5, there also in 4 of 5 with the squared correlation."},
]
# --- verification round 1
V={}
def v(c,o,r,s): V[c]={'claim':c,'agrees':True,'outcome':o,'reason':r,'response':s}
R,Q,N,B='reproduced','partially_reproduced','not_reproduced','blocked'
v('fig1-simulation-unmixing',R,"r = 0.996, 0.998 and 0.987. The cue-locked average correlates -0.06 with the scaled wave (cell 17).","No change.")
v('fig2a-production-intervals',R,"Reading (a) gives 0.807, 1.634 and 2.319 s, all within tolerance. Reading (b) passes only for long. One reading is enough.","No change.")
v('fig2b-perception-judgements',R,"All 15 means are within 0.005 points of SI Table 3, and the order holds in all three conditions.","No change.")
v('sifig3-erp-ramping',R,"Short is the most negative and all means are below 0, in both tasks and both windows (cell 23). (Problem 8) ICA training dropped 276 of 360 epochs in sub-11 and 173 of 360 in sub-12, and no analysis without these participants is shown.","Added a list of the removed components with their maps and class probabilities, and a section that gives the outcomes without sub-11 and sub-12, and without sub-03 as well. This claim holds without them.")
v('fig3a-scaled-component-production',R,"The P3 cluster spans 39.1-86.7%, is negative, and has p < 0.001. It holds under all five seeds.","No change of outcome. The new section without the participants of problem 8 shows the cluster ending at 76.1% without sub-11 and sub-12, which would be partial. The result text and the notes say so.")
v('fig3b-scaled-component-perception',Q,"P2, the FC1 cluster spans 50.9-100%, so its start is outside 42 +/- 4.2. Three of the other four seeds reproduce it. P1, no FC1 cluster at alpha 0.01, but other spatial clusters qualify. (Problem 9) It should be described as borderline.","Described as borderline in the result, the summary, the README and the notes.")
v('fig3ab-scaled-negative-central',R,"P2. The lowest channel is FCz in production and Cz in perception. Under P1 the lowest is F4, which gives partial. (Problem 3) The choice between P1 and P2 decides the outcome. P2 is well supported, but the notebook never makes the comparison with SI Fig. 9 that justifies it.","Added a section that compares the variance inflation under P1 and P2 with SI Fig. 9 and states that P2 is adopted, before the claims that rest on it. The deviation cites it.")
v('fig3ab-topographies-distinct',Q,"P2. Both measures hold for one of four fixed maps (the perception cue). Under P1 they hold for none, which gives not_reproduced. (Problem 3) The choice between P1 and P2 decides the outcome.","As for fig3ab-scaled-negative-central. The new section on participants shows that without sub-11 and sub-12 no fixed map passes, which is now in the notes.")
FIT="(Problem 1) The model-fit test can hardly fail, as the error is in-sample and the full model has 330 (or 153) extra columns. The full model had the lower error in all synthetic datasets with no scaled signal. The outcomes stand, but they are not evidence for a scaled component. The notebook should say so."
FR="The notebook now says so. Added the errors on held-out random samples and on held-out contiguous tenths, and the same test on surrogate EEG without a scaled component. The surrogates pass the paper's test, and on contiguous held-out data the full model is not better. Recorded as finding 16."
v('fig3-model-fit-production',R,"t = -3.27 (mean error) and -3.06 (summed error), against -3.97 in the paper. "+FIT,FR)
v('fig3-model-fit-perception',R,"P1, t = -6.93 and -6.83. P2, -4.16 and -4.31. The paper has -5.09. "+FIT,FR)
v('sifig5-6-single-subject',R,"Negative in 17 of 20 (production) and 16 of 20 (P2) or 14 of 20 (P1).","No change.")
v('fig3-preprobe-fixed-vs-scaled',R,"P2. Both parts hold under P2 and neither under P1. (Problem 4) The scaled part compares production at alpha 0.001 with perception at 0.01. At alpha 0.05 the production cluster also reaches 100%, so the contrast depends partly on the thresholds.","The section now prints the clusters at both alphas and the scaled component over the last 5% of the interval, and the result and the notes say that the scaled part depends on the thresholds. The choice of P2 is justified in the new section on SI Fig. 9.")
v('fig4a-scaling-index-production',R,"Formula (a) t = 5.61, formula (b) t = 3.38. The paper has 2.95. (Problem 5) Formula (a) favours scaled-only data even without scaling, so the support rests mainly on formula (b), which passes.","Added both formulas on surrogate EEG without a scaled component. In production (a) finds the difference in 1 of 5 surrogates and (b) in none. The result text and the notes say this.")
v('fig4b-scaling-index-perception',R,"All four combinations have p between 0.004 and 0.026. (Problem 5) Formula (a) favours scaled-only data even without scaling, so the support rests mainly on formula (b), which passes.","Added both formulas on surrogate EEG. Under P1 (a) finds the difference in 5 of 5 surrogates and (b) in none, and the text says that the support rests on (b). The notes also say that without sub-11 and sub-12 the criterion would not be met.")
v('fig4-original-is-mixture',R,"P2. The original index lies between the other two under both formulas. P1 with formula (b) fails (0.289 against 0.298), which gives partial. (Problem 3) The choice between P1 and P2 decides the outcome.","As for fig3ab-scaled-negative-central.")
v('fig5d-pc2-response-time',R,"F = 10.18, 8.10 and 5.20, all p <= 0.01. Scores fall from early to late in all three electrode readings.","No change of outcome. The number of trials per bin and the result with the regression run without a penalty are now shown.")
v('fig5-pc1-pc2-shapes',Q,"PC1 holds in 18 of 18 cases, PC2 in 15 of 18. The failures are in reading (b), medium and long.","No change.")
v('sitable5-pca-variance-production',N,"PC1 is 75-81% against about 89%, and PC2 is 9-13% against 4-5%. No value is within tolerance in any reading. (Problem 7) The gap is unexplained and probably specific to production. The largest production VIF is also lower than in SI Fig. 9. This is worth tracing.","Traced. Added every output asked for (without sub-11 and sub-12, without ICA, trials per bin, VIF without the outlying response times), none of which closes the gap in variance. Running the regression without its penalty does. With all channels all six values are then within tolerance. The outcome stays, as the criterion takes the penalised regression. The question to the authors in finding 11 now asks this. The lower VIF comes from a few very long response times.")
v('sifig4-pc2-shifts-latency',Q,"It fails for reading (b), P3 rows, own range, medium (-PC2 peak at 1200 ms against 1205 ms). With all PCA rows only, seed 1 reproduces it. (Problem 9) It should be described as borderline.","Described as borderline in the result, the summary, the README and the notes.")
v('sifig9-vif-low',R,"All 732 columns have a mean VIF below 10 in every reading. (Problem 7) The largest production VIF is lower than in SI Fig. 9 (7.6 against about 8.5, read by eye), although perception matches.","Added the production VIF per participant, with and without the outlying response times. Without those over 10 s the peak is 8.25, and without those over 5 s 8.91.")
v('fig2d-decision-time',R,"762.8 ms [712.6, 812.9].","No change.")
v('fig3d-scaled-component-decision',R,"The Cz cluster spans 37.9-53.6%, is negative, and has pooled p = 0.0038. With the maximum over clusters as null, p = 0.064.","No change.")
v('fig3-model-fit-decision',R,"t = -8.29 and -7.46, against -7.77. "+FIT,FR)
v('fig4d-scaling-index-decision',R,"t = 5.94 and 8.48. (Problem 10) The code resizes the 62-channel fixed-only and scaled-only epochs to 64 rows and then takes row 35, which is F2, not C1. The paper's indices thus seem to compare different channels. Neither the claims file nor the notebook notes it.","Checked in the code and confirmed. The index with that row is now shown (t = 5.03 and 5.30), a deviation and finding 17 record it, and questions/hassall-2022.yaml asks a reader. The surrogates also show the difference in most cases, which the result text says.")
v('fig4d-original-is-mixture-decision',Q,"Formula (b) holds. Formula (a) fails (original -0.508, fixed-only -0.433). It holds under both only with the original EEG before re-referencing. The criterion defines no partial outcome. Read strictly it would be not_reproduced. (Problem 10) The channel mismatch also bears on this claim.","Kept as partial, as the verifier gives it, because the result holds in part. The result and the notes now say that a strict reading would give not reproduced. The order with the row the code reads is shown.")
v('fig5e-pc2-decision-time',Q,"Reading (b) gives F = 4.03, p = 0.027, close to the paper. Reading (a), from the Methods, gives p = 0.122. The criterion defines no partial outcome. Read strictly it would be not_reproduced.","Kept as partial, as the verifier gives it, because the effect holds in part. The result and the notes now say that a strict reading would give not reproduced.")
v('sitable5-pca-variance-decision',R,"80.44 and 10.41%, or 78.48 and 9.70%. Both readings are within tolerance.","No change of outcome. The variant without a penalty is shown, and it does not match here.")
DR="Needs the Dryad files. Dryad's API lists version 18939 with its EEG files, and anonymous downloads of the behavioural data and the subjects table both returned HTTP 401"
for c in ('sifig3c-prediction-erp-ramping','fig3c-scaled-component-prediction','fig3-model-fit-prediction','fig4c-scaling-index-prediction'): v(c,B,DR+".","No change.")
v('fig2c-prediction-reaction-times',B,DR+", so even the reaction times cannot be read.","No change.")
v('sifig9-vif-high-prediction',B,DR+". The prediction VIF could be approximated from a synthetic design with 700 and 1,300 ms intervals, but that would not be a test on the data.","No change. The synthetic design is not run, for the reason the verifier gives.")
v('fig3cd-scaled-negative-central',B,"The prediction half is missing. (Problem 2) The criterion gives partial when the finding \"holds in one task\". The decision-making half holds (Cz -1.60 uV, lowest at C1). The author should either report partial or explain why a joint claim stays blocked.","Kept blocked, and the notebook and the notes now explain why. The claim depends on a blocked claim, which the protocol blocks, and with one task passing and the other unknown it could be reproduced or partially reproduced.")
v('fig3cd-topographies-distinct',B,"The prediction half is missing. (Problem 2) Measure (b) holds for both decision-making maps, but measure (a) needs the prediction map. (Problem 11) The decision map peaks at NFPz, a channel with no standard position or template neighbours, so measure (b) for that map may reflect one odd channel.","Kept blocked, with the reason given. The maps are now also compared without NFPz. The decision map then peaks at Pz, which still differs from the scaled map.")
assert set(V)==set(O) and all(V[c]['outcome']==O[c]['outcome'] for c in O),[c for c in O if c not in V]
d['verifications']=[{'date':'2026-12-29','kind':'agent','by':'Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)',
 'reviewed':"Round 1. The executed notebooks with the conclusion cells and the summaries removed, the helper module temporal_scaling.py and the claims file, with the paper's full text. The verifier tested functions of the helper on synthetic data, compared them with the paper's code and checked the Dryad file list. It had no attempt record. Its report is transcripts/hassall-2022/verifier-1-report.md.",
 'results':[V[o['claim']] for o in d['outcomes']]}]
top=list(d); d={k:d[k] for k in ([x for x in top if x not in('findings','verifications')]+['findings','verifications'])}
class D(yaml.SafeDumper):
    def increase_indent(self,flow=False,indentless=False): return super().increase_indent(flow,True)
old=open(P).read(); new=yaml.dump(d,Dumper=D,sort_keys=False,allow_unicode=True,width=100)
open(P,'w').write(new)
E
cp attempts/hassall-2022-01.yaml $TMPDIR/rec.bak; executed/hassall-2022/.venv/bin/python -c "import yaml" 2>/dev/null; python3 $TMPDIR/dev/record.py && git diff --stat attempts && grep -n "[a-z]: .*: " attempts/hassall-2022-01.yaml | head; grep -n "rather\|—" attempts/hassall-2022-01.yaml
cat > questions/hassall-2022.yaml <<'E'
# Questions from attempt hassall-2022-01 (author revision after verifier round 1, 2026-12-29) about
# the claims file claims/hassall-2022.yaml. Asked under docs/protocol.md, "Hand over for
# verification", on a point the verifier reported. The attempt applied the criteria as written.
dataset: openneuro:ds004200
paper: doi:10.1073/pnas.2214638119
questions:
- claim: fig4d-scaling-index-decision
  asked: 2026-12-29
  question: The criterion takes the scaling index at C1 and cites the code for it. The code names C1 in
    a comment, but does it read C1 for all three signals? It resizes every epoch to 64 rows and takes
    row 35. The fixed-only and scaled-only EEG have 62 channels (TP7 and TP8 are dropped after
    re-referencing), so for them row 35 is F2 (weight 0.985). Only for the original EEG with 64
    channels is it C1. Should the criteria of this claim and of fig4d-original-is-mixture-decision say
    so, and should the code's row be a reading or a variant next to C1?
  passage: task4_dm/analysis_04_sf_and_beh.m, "iElectrode = 35; % C1, where the scaled signal was
    maximal" and "imresize(fixedEpoch,[64,dmPnts(1)])"; task4_dm/analysis_01_dm_rerp.m, "nElectrodes
    = 62" with doReref. The Methods (Scaling index) name no channel.
  why: For this claim the outcome is the same with either channel, t(17) = 5.94 and 8.48 at C1 and
    5.03 and 5.30 with the code's row, for formulas (a) and (b). For
    fig4d-original-is-mixture-decision the channel changes which formula passes. At C1 the
    re-referenced original lies between the other two with (b) only, and with the code's row with (a)
    only. With the code's row and the original before re-referencing, as in the code, both pass, which
    would make that claim reproduced.
E
python3 tools/entry.py check entries/hassall-2022 | tail -5; date -u
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig7.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig32.png"
}
```

```
attempts/hassall-2022-01.yaml | 1671 ++++++++++++++++++++++++++---------------
 1 file changed, 1052 insertions(+), 619 deletions(-)
error: attempts/hassall-2022-01.yaml: not valid YAML: while scanning a simple key
  in "<unicode string>", line 27, column 1
could not find expected ':'
  in "<unicode string>", line 28, column 1
1 error(s)
Tue Dec 29 09:25:08 UTC 2026
```

Result: no output.

Result: no output.

**Agent calls Bash**

```bash
cp $TMPDIR/rec.bak attempts/hassall-2022-01.yaml; sed -i '/^class D/,/^    def increase/d; s/Dumper=D,/Dumper=yaml.SafeDumper,/' $TMPDIR/dev/record.py; python3 $TMPDIR/dev/record.py && git diff --stat attempts && python3 tools/entry.py check entries/hassall-2022 | tail -5
git diff attempts | grep "^-" | head -60; grep -n "rather\|—" attempts/hassall-2022-01.yaml questions/hassall-2022.yaml entries/hassall-2022/*.ipynb entries/hassall-2022/README.md
python3 - <<'E'
import yaml
a=yaml.safe_load(open('attempts/hassall-2022-01.yaml')); b=yaml.safe_load(open(__import__('os').environ['TMPDIR']+'/rec.bak'))
print([ (x['claim']) for x,y in zip(a['outcomes'],b['outcomes']) if x['outcome']!=y['outcome'] or x.get('measured')!=y.get('measured')],len(a['findings']),len(b['findings']),len(a['verifications'][0]['results']))
for i in (10,15,16,17,18): print(i+1,a['findings'][i]['kind'],a['findings'][i]['statement'][:90])
from collections import Counter; print(Counter(o['outcome'] for o in a['outcomes']))
E
grep -rn "': ' \| : " questions/hassall-2022.yaml | head -3; python3 tools/entry.py run entries/hassall-2022 2>&1 | tail -3; ls tests 2>/dev/null | head; git status --short | grep -v "^??"; git status --short questions
```

```
attempts/hassall-2022-01.yaml | 429 ++++++++++++++++++++++++++++++++++++++----
 1 file changed, 391 insertions(+), 38 deletions(-)
0 error(s)
--- a/attempts/hassall-2022-01.yaml
-    At alpha 0.05 it spans 13.0 to 100%.
-    the target time (code)?
-    the interval from cue to probe (P1). P2 is adopted because SI Fig. 9 shows no rise of the variance
-    inflation at the end of the perception interval, which only P2 gives, and because the paper's cluster
-    around FC1 appears only with it. P1 is shown.
-    scaled regressor in perception end at the probe (Methods) or at the target time (code)?
-    the interval from cue to probe (P1). P2 is adopted because SI Fig. 9 shows no rise of the variance
-    inflation at the end of the perception interval, which only P2 gives, and because the paper's cluster
-    around FC1 appears only with it. P1 is shown.
-    lowest at C1, in the central set (shown in the notebook, not an outcome).
-    NFPz). Shown in the notebook, not an outcome.
-    1.48%, on the data used for the fit. t over five draws is -3.09 to -3.06 (sum).
-    t = -5.09, d = -1.14). Mean error t(19) = -6.93 and -4.16. Holds in all five draws under both.
-    participant under all five fold partitions, so the seed does not matter.
-    end at the probe (Methods) or at the target time (code)?
-    the interval from cue to probe (P1). P2 is adopted because SI Fig. 9 shows no rise of the variance
[... 50 more lines not kept]
```

**Agent**

One bookkeeping point: the report's opening count (19 reproduced, 7 partial) doesn't match its own table (20 and 6). I followed the table, and I'll say so in the record.

**Agent calls Bash**

```bash
python3 - <<'E'
import yaml
P='attempts/hassall-2022-01.yaml'; d=yaml.safe_load(open(P)); r=d['verifications'][0]
r['reviewed']+=" Its opening count (19 reproduced, 7 partially reproduced) differs from its table of claims (20 and 6), and the table is recorded here."
open(P,'w').write(yaml.dump(d,Dumper=yaml.SafeDumper,sort_keys=False,allow_unicode=True,width=100))
E
python3 tools/entry.py check entries/hassall-2022 | tail -2; rm -rf $TMPDIR/cache $TMPDIR/*.pkl $TMPDIR/pdfenv; sed -n '/^verifications/,$p' attempts/hassall-2022-01.yaml | head -40; git diff --stat; date -u
```

```
Permission for this tool use was denied. It requires approval, and this session has no approval surface — nobody can answer a permission prompt here — so it was denied automatically. The action was NOT performed; do not claim it succeeded, and do not retry it: this action, and anything else that requires approval, will be denied the same way for the rest of this session. Tell the user what was blocked and why you needed it, then continue with the parts of the task that do not require approval. What required approval: Dangerous rm operation detected in `rm -rf $TMPDIR/cache $TMPDIR/*.pkl $TMPDIR/pdfenv`. The target '$TMPDIR/*.pkl' is a shell variable expansion: when $TMPDIR is unset or empty it becomes `/`, `/*` or a top-level path. This requires explicit approval and cannot be auto-allowed by permission rules.

This check does not fire on a target that cannot expand to the filesystem root: use a literal absolute path: $TMPDIR is normally set, so a guard on it would not stop this rm. Dangerous rm operation on possibly-empty variable path: $TMPDIR/*.pkl in `rm -rf $TMPDIR/cache $TMPDIR/*.pkl $TMPDIR/pdfenv` (use a literal path: $TMPDIR is normally set, so a guard would not stop this)
```

**Agent**

The cleanup of my temp files was denied, so I'm leaving them where they are, outside the repository. The record edit was in the same command, so it didn't run either. I'll do that part on its own.

**Agent calls Bash**

```bash
python3 - <<'E'
import yaml
P='attempts/hassall-2022-01.yaml'; d=yaml.safe_load(open(P)); r=d['verifications'][0]
r['reviewed']+=" Its opening count (19 reproduced, 7 partially reproduced) differs from its table of claims (20 and 6), and the table is recorded here."
open(P,'w').write(yaml.dump(d,Dumper=yaml.SafeDumper,sort_keys=False,allow_unicode=True,width=100))
E
python3 tools/entry.py check entries/hassall-2022 | tail -2; sed -n '/^verifications/,$p' attempts/hassall-2022-01.yaml | head -32; git diff --stat; date -u
```

```
0 error(s)
verifications:
- date: '2026-12-29'
  kind: agent
  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
  reviewed: Round 1. The executed notebooks with the conclusion cells and the summaries removed, the helper
    module temporal_scaling.py and the claims file, with the paper's full text. The verifier tested functions
    of the helper on synthetic data, compared them with the paper's code and checked the Dryad file list.
    It had no attempt record. Its report is transcripts/hassall-2022/verifier-1-report.md. Its opening
    count (19 reproduced, 7 partially reproduced) differs from its table of claims (20 and 6), and the
    table is recorded here.
  results:
  - claim: fig1-simulation-unmixing
    agrees: true
    outcome: reproduced
    reason: r = 0.996, 0.998 and 0.987. The cue-locked average correlates -0.06 with the scaled wave (cell
      17).
    response: No change.
  - claim: fig2a-production-intervals
    agrees: true
[... 21 more lines not kept]
```

**Agent**

Round 1 of `hassall-2022-01` is answered and recorded, and no outcome changed: 20 claims are reproduced, 6 partially reproduced, 1 not reproduced and 8 blocked. The entry re-ran from a clean environment (15 and 3.5 minutes) and passes its checks. All earlier numbers came out the same.

The verifier's table agrees with every outcome. Its opening count (19 reproduced, 7 partial) does not match that table, so I recorded the table.

## What the new analyses show
- **Model fit (point 1):** the verifier is right that this test can hardly fail. It also favours the model with a scaled component on surrogate EEG that has none. On held-out contiguous data that model is not better in any task. The three outcomes follow the paper's test, and the text now says they are not evidence for a scaled component.
- **PCA variance gap (point 7):** this is explained. With no penalty in the regression and all 32 channels in the PCA, all six production values of SI Table 5 fall within tolerance. The claim stays not reproduced, because the criterion uses the penalised regression. The question to the authors now asks about this.
- **Low production variance inflation (point 7):** a few very long response times cause it.
- **Channel mismatch (point 10):** confirmed in the paper's code, which reads F2, not C1, for two of the three decision-making signals. The scaling-index claim holds either way.
- **Scaling index (point 5):** formula (a) can favour scaled-only EEG when nothing is scaled. In decision making, formula (b) does too, in 4 of 5 surrogates.
- **ICA of sub-11 and sub-12 (point 8):** without these two participants, `fig3a`, `fig3ab-topographies-distinct` and `fig4b` would get a lower outcome. Their notes say so.

## Other corrections
- **P1 or P2 (point 3):** the notebook now compares both readings with SI Fig. 9 before the claims that depend on the choice. Only P2 matches the figure.
- **Pre-probe claim (point 4):** its scaled part depends on the thresholds; at alpha 0.05 in both tasks the contrast disappears.
- **Smaller points (6, 9, 11):**
  - The paper's intervals for removed samples divide the SD by n.
  - `fig3b` and `sifig4` are described as borderline.
  - The decision map is also shown without NFPz.
- **Added to the record:** four findings about the paper (16 to 19), a reworded finding 11, and one question for a reader on the channel mismatch in `questions/hassall-2022.yaml`.

## Kept as it was
- **Joint claims (point 2):** both `fig3cd` claims stay blocked, because they depend on a blocked claim. The notebook explains why "partial" does not apply.
- **Partial outcomes:** `fig4d-original-is-mixture-decision` and `fig5e` stay partial, as in the verifier's table. The text notes that a strict reading would give not reproduced.

## Not done
- ICA and ICLabel were not compared with EEGLAB itself. The removed components are listed with their maps and class probabilities instead.
- The verifier's synthetic design for the prediction task was not run, since it would not test the data.
- Deleting my temporary files outside the repository was denied, so they remain in the temp directory.

## End of run

59 turns, 59 minutes, $5.40 at API prices, result: success.
