# hartoyo-2020 · author-revise-1 · run 52208160960

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; ls -R entries/hartoyo-2020 paper questions transcripts/hartoyo-2020 | head -80; cat transcripts/hartoyo-2020/verifier-1-report.md
```

**Agent calls Bash**

```bash
wc docs/protocol.md; cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5a5cfcff-ed1f-44b0-a765-bc6116fb974d/tool-results/bs8k2cpzz.txt

Preview (first 2KB):
  819  8295 50016 docs/protocol.md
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
[... 19 more lines not kept]
```

```
Mon Dec 28 02:32:27 UTC 2026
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
[... 166 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 40,330p docs/protocol.md
```

```
on DANDI and `<archive>-<id>` otherwise ([archives.md](archives.md)). The
pipeline is described in [pipeline.md](pipeline.md).

## Reader

### 1. Get the paper

The workflow puts the paper's full text, and its PDF where there is one, under
`paper/`: the main text, the Methods, and the supplement. Read the text; open
the PDF only to read a figure or a table the text garbles. If the full text is
not there, or lacks the Methods or a supplement the results rest on, stop:
write no claims, and end with a report that names what is missing, so that it
can be supplied. Never write claims from the abstract. Do not copy figures.
Do not look at the dataset's data: its title and description on the archive
are enough to know which paper and which experiments it is meant to hold. A
data descriptor under `paper/` (`<id>.data-description.txt`, the dataset's own
documentation) is a longer description, to be read for that alone; it is not
the paper, and no claim comes from it.

### 2. Read the paper's code
[... 271 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 330,600p docs/protocol.md
```

```
- When the readings give different outcomes, or the paper does not settle
     the detail, you may adopt the choice best supported by the paper, the
     methods it cites, the code it links and the field's standard practice.
     Record it as an assumption: a deviation that says what was assumed and
     why, and `assumed: true` on the outcome. The notebook still shows the
     result under every plausible reading, so that the outcome's dependence
     on the choice can be seen. The outcome stands, marked as resting on the
     assumption.
   - Only when there is no defensible basis for a choice, so that any choice
     would be arbitrary, is the claim blocked as `methods_underspecified`,
     with the result of every reading that was run.
   - In either case the question is for the paper's authors, not a reader,
     so that they can confirm or correct the choice: state it in the claim's
     notes (what is open, the passages that bear on it, how the readings
     differ, and what was assumed), and add a `methods_unavailable` finding
     to the attempt that asks it. A detail that cannot change the outcome (a
     plotting bin, a random seed) takes a standard choice, said to be one.
   - When you believe the claims file misreads the paper (a wrong expected
     value, the wrong panel, a claim that does not say what the paper says),
     do not change the claim. Add a question to `questions/<paper>.yaml`
[... 251 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 600,819p docs/protocol.md
```

```
passed in the newer version is not a finding of its own; it is the
  `fixed_in` of the finding it settles. With several datasets, give such a
  finding the one dataset its versions are of.

  A wrong unit is `minor` however large the factor, because the values show
  it. When a finding lists several problems, rate the worst. When the data
  could not settle whether something is wrong (a clock that could not be
  established, say), rate what was shown, at most `major`.

  A `critical` rating is a public statement about someone's data, so the
  verifier reviews each one in round 2. The revision records what it said
  under that round's `findings`: the finding's number in the record (from 1),
  `agrees`, the `severity` the verifier would give where it differs, and its
  `reason`. Where the verifier did not agree, the revision changes the rating
  to the verifier's, or keeps it and says why under `response`. Findings keep
  their order from then on, and a new one goes at the end. The site presents
  a critical finding as one only when a verifier agreed.

  Attempts made before `pilot-20` could also record a check that passed, as
  a finding rated `none`. Such a finding stays in its record and is not
[... 200 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/hartoyo-2020/README.md entries/hartoyo-2020/entry.yaml; ls attempts | grep hart; ls claims questions summaries executed targets papers| grep -i hart; cat questions/hartoyo-2020.yaml; wc attempts/*hartoyo* entries/hartoyo-2020/*; nproc; free -g
```

```
# Hartoyo, Cadusch, Liley & Hicks (2020) from PhysioNet eegmmidb

Tests the findings of [Hartoyo et al. (2020)](https://doi.org/10.1371/journal.pcbi.1007662) on
[PhysioNet eegmmidb 1.0.0](https://physionet.org/content/eegmmidb/1.0.0/): the eyes-closed and eyes-open EEG spectra of 82
subjects, the refit of the paper's neural population model to each pair, and how the fitted parameters change with alpha
blocking.

| Claim | Outcome |
|---|---|
| link-spectra | Reproduced |
| fig1-djs-values | Reproduced |
| fig1-degrees-of-blocking | Reproduced |
| figa-variability | Reproduced |
| djs-tracks-alpha-blocking | Reproduced |
| fig2-good-fits | Not reproduced (seed sensitive) |
| fig3-pei-distributions | Not reproduced (seed sensitive) |
| fig3-other-distributions | Not reproduced (seed sensitive) |
| fig4-pei-slope | Partially reproduced |
| fig4-no-response | Not reproduced |
| fig4-pee-weak-trend | Partially reproduced |
[... 84 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/hartoyo-2020-01.yaml
```

```
schema_version: 3
id: hartoyo-2020-01
datasets:
- archive: physionet
  id: eegmmidb
  version: 1.0.0
  doi: 10.13026/c28g6p
  relation: primary
paper: doi:10.1371/journal.pcbi.1007662
date: 2026-12-27
entry: hartoyo-2020
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-6
    protocol: pilot-20
  runner:
[... 440 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/hartoyo-2020.yaml
```

```
<persisted-output>
Output too large (32.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5a5cfcff-ed1f-44b0-a765-bc6116fb974d/tool-results/bomc8tm46.txt

Preview (first 2KB):
# Claims for Hartoyo, Cadusch, Liley and Hicks (2020), PLOS Computational Biology,
# doi:10.1371/journal.pcbi.1007662, on PhysioNet eegmmidb.
# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-27, protocol as stated in docs/protocol.md.
#
# Text read: the version of record, open access, as served by PubMed Central (PMC7217488, JATS
# flattened to paper/10.1371-journal.pcbi.1007662.txt), with S1 Appendix (Figs A to D) and the
# response to reviewers (S2). The article PDF was not supplied, and the text does not hold the
# numbers printed inside Figures 1 to 5, so those figures were read from the journal's own page
# (journals.plos.org, figure images g001 to g005). Eq 7 was checked in the journal's XML, because
# the flattened text drops the square root over the 2.
#
# Code read: github.com/cds-swinburne/Hartoyo-et-al-2020-DATA-n-CODE, commit
# 49c4f5bdbeed7697ce507177e29ad7c86cba12a8 (2020-01-21). It holds the Matlab code of the fits and
# of every figure, and the Fig 3 notebook. It does not hold the code that turns EEG into spectra.
# Its data files (the 82 pairs of spectra, the subject indices and the fitted parameter sets) were
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/hartoyo-2020/alphafit.py; ls -R executed/hartoyo-2020 transcripts/hartoyo-2020; cat docs/agents/author-revise*.md | head -80
```

```
<persisted-output>
Output too large (29.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5a5cfcff-ed1f-44b0-a765-bc6116fb974d/tool-results/bzjvrqzpw.txt

Preview (first 2KB):
"""Alpha blocking in the EEG of PhysioNet eegmmidb 1.0.0, and the neural population model of Hartoyo et al. (2020).

Loading of the baseline runs, the spectra and their Jensen-Shannon divergence, the two-state fits by particle swarm
optimization, the parameter responses and their slope on the divergence.

Where the parameters come from. "Paper" is doi:10.1371/journal.pcbi.1007662; "code" is its repository
github.com/cds-swinburne/Hartoyo-et-al-2020-DATA-n-CODE at commit 49c4f5b; "ref 33" is
doi:10.1371/journal.pcbi.1006694 and its repository Hartoyo-et-al-2019-DATA-n-CODE at commit 39cf8c7. The letters are
those of the claims file.
- Spectra [S]: Oz, one minute, 160 Hz, Welch with a 4 s Hamming window and 50% overlap (ref 33, Methods, Spectral
  analysis of EEG data), bins from 2 to 20 Hz (Paper, EEG data), sum of 1. The window is Matlab's (symmetric), the
  language of the code; the choice moves no value by more than 0.1%.
- D_JS [J]: Eqs 10 and 11, natural logarithm.
- Model: Eqs 1 to 7, ranges of Table 1. Fixed points as FindSingularPoints.m finds them: roots between neighbouring
  points of a grid of 2000 values of h_e from -90 to 0 mV, the first stable one is used (CheckSolution.m).
- Fits [F]: Eq 12; swarm of RunPSOJointFitting.m (111 particles, inertia 1.2, factors 2.8 and 1.3, each times a uniform
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
n=json.load(open('entries/hartoyo-2020/reproduce_hartoyo_2020.ipynb'))
for i,c in enumerate(n['cells'][:27]): print(f"\n=====[{i}] {c['cell_type']} {c['metadata'].get('tags')}\n"+''.join(c['source']))
E
```

```
=====[0] markdown None
# Reproducing Hartoyo et al. (2020) from PhysioNet eegmmidb

**Paper.** Hartoyo A, Cadusch PJ, Liley DTJ, Hicks DG (2020). Inferring a simple mechanism for alpha-blocking by fitting a
neural population model to EEG spectra. *PLOS Computational Biology*.
[doi:10.1371/journal.pcbi.1007662](https://doi.org/10.1371/journal.pcbi.1007662). The claims file was written from the
version of record (PMC7217488) with S1 Appendix.

**Dataset.** [PhysioNet eegmmidb](https://physionet.org/content/eegmmidb/1.0.0/), version 1.0.0, DOI 10.13026/c28g6p. The
paper links the dataset without a version, and 1.0.0 is the only published one. The analysis reads runs 1 (eyes open) and 2
(eyes closed) of the 109 subjects. Each file is checked against the SHA-256 in the version's `SHA256SUMS.txt`, and the data
check below prints the SHA-256 of every file read.

**Outside inputs.** The authors' code repository, `cds-swinburne/Hartoyo-et-al-2020-DATA-n-CODE` at commit 49c4f5b, holds the
82 pairs of spectra they fitted and their fitted parameter sets. The spectra test the link claim. The parameter sets are
used only for comparison and decide no outcome. All fits below are made on spectra computed from the dataset.

**Seeds.** All fits start from the seed of claim `fig4-pei-slope`, as the claims share them, and are repeated under that seed
plus 1000, 2000, 3000 and 4000. The draws of the slope use each claim's own seed.

[... 290 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
n=json.load(open('entries/hartoyo-2020/reproduce_hartoyo_2020.ipynb'))
for i,c in enumerate(n['cells']):
  if i>=27: print(f"\n=====[{i}] {c['cell_type']} {c['metadata'].get('tags')}\n"+''.join(c['source']))
E
```

```
<persisted-output>
Output too large (40KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5a5cfcff-ed1f-44b0-a765-bc6116fb974d/tool-results/bybncv8jl.txt

Preview (first 2KB):
=====[27] code None
draw = lambda plus, k: np.random.default_rng(af.seed("fig4-pei-slope", plus)).integers(1, 2**62, size=(82, k))
own = draw(0, 1000)          # the same seeds for every lambda, as in the authors' code
LAM = {"Eq 12, lambda 0.1": .1, "unregularized": 0.}
first, ALL, EXF, OTHER, POOL = {}, {}, {}, {}, {}
for name, lam in LAM.items():
    first[lam] = af.fit_pairs(S, lam, own[:, :100])
    ALL[lam] = af.pooled(first[lam], af.fit_pairs(S, lam, own[:, 100:200]))
    more = af.fit_pairs(S[ex], lam, own[ex, 200:1000])
    EXF[lam] = af.pooled((ALL[lam][0][ex], ALL[lam][1][ex]), more)
    OTHER[lam] = [af.fit_pairs(S, lam, draw(1000 * k, 100)) for k in (1, 2, 3, 4)]
    POOL[lam] = af.pooled(ALL[lam], *OTHER[lam])
    print(name, "fits:", ALL[lam][0].size + more[0].size + sum(o[0].size for o in OTHER[lam]), clock())
CODEPEN = af.fit_pairs(S, .05, own[:, :100])                        # the code's penalty
REF33 = af.fit_pairs(S, .1, own[:, :40], swarm=af.SWARM_REF33)      # the swarm of ref 33
print("code's penalty and ref 33 swarm done", clock())
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
T=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5a5cfcff-ed1f-44b0-a765-bc6116fb974d/tool-results; tail -c +1800 $T/bybncv8jl.txt | head -c 28000
```

```
d)" % (*compare(first[0.], dep_cost0), first[0.][0].size))
print("  code's penalty:       below 100th %.3f, below 10th %.4f (n %d)" % (*compare(CODEPEN, dep_cost), CODEPEN[0].size))
sd = lambda p: af.normalized(p)[..., :23].std(1, ddof=1).mean(0)
rows = {"deposited, unregularized": sd(dep_un), "here, unregularized": sd(af.keep(first[0.])[1]),
        "deposited, regularized": sd(dep_reg), "here, code's penalty": sd(af.keep(CODEPEN)[1])}
t = pd.DataFrame(rows, index=af.NAMES)
print("\nSD over a subject's kept fits, normalized units, mean over subjects (eyes-closed value for the state-distinct parameters):")
print(pd.DataFrame({"9 state-distinct": t.iloc[af.EC].mean(), "14 state-common": t.drop(index=af.DISTINCT).mean()}).round(3).to_string())

=====[29] markdown None
Without a penalty, the fits made here are as good as the deposited ones: the share below the 100th deposited cost is close to
0.10. With the code's penalty, more of the fits made here fall below the deposited costs than the published procedure would
give, and the deposited state-distinct parameters are less spread than the ones found here. The deposited regularized fits
therefore do not look like a sample from the published code. What was done differently is a question for the authors.

=====[30] code ['finding-labels']
def table(par, claim, plus=0):
    """Slope on D_JS with its error, and Spearman correlation of the mean response, for the nine parameters"""
    r, g = af.responses(par), np.random.default_rng(af.seed(claim, plus))
    out = [(*af.slope(r[:, :, k], D, g), af.rho(r[:, :, k].mean(1), D),
[... 431 more lines not kept]
```

**Agent calls Bash**

```bash
T=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5a5cfcff-ed1f-44b0-a765-bc6116fb974d/tool-results; tail -c +29700 $T/bybncv8jl.txt
```

```
c]
    return d.abs().idxmax() == "p_ei" and d["p_ei"] < 0
i25 = af.EXAMPLES.index(25)
fits25 = af.keep(EXF[.1])[1][i25]
cands = {"own seed (best of 1000)": fits25, **{f"seed +{1000 * (k + 1)} (best of 100)": af.keep(OTHER[.1][k])[1][ex[i25]] for k in range(4)},
         "code's penalty (best of 100)": af.keep(CODEPEN)[1][ex[i25]], "deposited best fit": dep_reg[ex[i25]]}
P5 = {}
for n, c in cands.items():
    rank = next(j for j, p in enumerate(c) if perturb(p) is not None)
    P5[n] = c[rank]
    if rank:
        print(f"{n}: the {rank} lowest-cost fit(s) have no stable fixed point after at least one perturbation; the next one is used")
O5 = {k: perturb(p) for k, p in P5.items()}
fig, axes = plt.subplots(1, 9, figsize=(16, 2.4), sharey=True, constrained_layout=True)
for k, ax in enumerate(axes):
    for sign, c, lab in ((1, EO_C, "+3%"), (-1, EC_C, "-3%"), (0, GRAY, "best fit")):
        p = fits25[0].copy()
        p[23 + k] = np.clip(p[23 + k] + sign * .03 * (af.HI - af.LO)[23 + k], af.LO[23 + k], af.HI[23 + k])
        m = af.model_psd(p, True, FINE)
        ax.plot(FINE[al], (m / m[::10].sum())[al], color=c, lw=1.8, label=lab)
[... 161 more lines not kept]
```

**Agent calls Bash**

```bash
T=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5a5cfcff-ed1f-44b0-a765-bc6116fb974d/tool-results; sed -n 30,1000p $T/bzjvrqzpw.txt | head -c 29000
```

```
import hashlib
import io
import math
import os
import re
import time
import zlib
from concurrent.futures import ThreadPoolExecutor

import numpy as np
import requests
import scipy.io
from numba import njit
from scipy.signal import welch, windows
from scipy.stats import spearmanr

SLUG, VERSION = "eegmmidb", "1.0.0"
FILES = f"https://physionet.org/files/{SLUG}/{VERSION}/"
SUMS_SHA256 = "7f5d16957d8ee7bce86cc7ccba0e5994f63f33781607eb3f838392d49311a208"  # of SHA256SUMS.txt, target list
CODE = ("https://raw.githubusercontent.com/cds-swinburne/Hartoyo-et-al-2020-DATA-n-CODE/"
[... 590 more lines not kept]
```

**Agent calls Bash**

```bash
T=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5a5cfcff-ed1f-44b0-a765-bc6116fb974d/tool-results; sed -n 26,1000p $T/bomc8tm46.txt | head -c 29500
```

```
# task). The 82 subjects, from the panel labels of Fig A, are 1, 2, 3, 4, 6, 7, 8, 9, 10, 11, 14,
# 15, 16, 17, 18, 20, 21, 23, 24, 25, 26, 27, 28, 29, 30, 31, 34, 35, 38, 40, 41, 42, 43, 44, 47,
# 48, 50, 52, 54, 55, 56, 57, 59, 60, 61, 62, 64, 65, 66, 70, 71, 72, 74, 75, 76, 77, 78, 79, 80,
# 81, 82, 84, 85, 86, 87, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98, 100, 104, 105, 106, 107, 108,
# 109.
#
# Methods common to the claims (criteria refer to them by letter):
#   [S] Spectra. Oz, one minute at 160 Hz, Welch with a 4 s Hamming window and 50% overlap (ref 33,
#       Methods, Spectral analysis of EEG data), so 0.25 Hz bins. Bins from 2 to 20 Hz, 73 of them
#       (EEG data; ForwardMap.m). Each spectrum is normalized to a total of 1 (EEG data). The text
#       calls this an integral of 1; the code (ShowAlphaRhythmSensitivityToParameters.m) and the
#       PSD axis of Fig 5 show a sum over the 73 bins of 1. The sum is followed, as it sets the
#       scale of the squared error against lambda.
#   [J] D_JS. Eqs 10 and 11, natural logarithm, on the 73 bins, each spectrum scaled to sum 1
#       (ComputeSpectraJSDs.m, KLDiv.m).
#   [F] Fits. The model of Eqs 1 to 7 linearized about a stable fixed point, driven by noise with
#       spectrum 1/f^eta on the excitatory input; 23 parameters, 9 state-distinct and 14
#       state-common, so 32 fitted, uniform starts within the ranges of Table 1. Cost of Eq 12
#       with lambda = 0.1 (0 for the unregularized fits); the model spectrum is scaled to the data
#       by least squares. Particle swarm optimization with 1000 seeds per subject, the 100 with
[... 415 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
n=json.load(open('executed/hartoyo-2020/reproduce_hartoyo_2020.ipynb'))
for i,c in enumerate(n['cells']):
  if c['cell_type']!='code': continue
  o=''.join(''.join(x.get('text','')) for x in c['outputs'] if 'text' in x)
  if i==3: o=o[:2500]
  print(f"\n=====[{i}] {c['metadata'].get('tags')}\n"+o)
E
cat executed/hartoyo-2020/result.json; date -u
```

```
<persisted-output>
Output too large (37.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5a5cfcff-ed1f-44b0-a765-bc6116fb974d/tool-results/be42ivo5f.txt

Preview (first 2KB):
=====[1] None
loaded 218 runs of eegmmidb 1.0.0, SHA-256 of each file as in SHA256SUMS.txt; 82 subjects of Fig A [0.6 min]


=====[3] ['sanity']
subjects 109 ; runs {1: 109, 2: 109}
rate: {160.0: 218}
seconds: {61.0: 213, 60.0: 5}
unit: {'uV': 218}
channels: {64: 218}
digital: {(-8092.0, 8092.0): 216, (-4096.0, 4096.0): 2}
codes: {'T0': 216, 'T0 T1': 2}
runs of 60 s: ['S014R01', 'S051R01', 'S069R01', 'S097R02', 'S109R01']
Oz in microvolts, SD over a run (min, median, max): [7.6, 40.3, 268.8] ; smallest and largest sample -655.0 804.0
mains line: 183 of 218 runs have a peak more than 5 times its surroundings between 40 and 78 Hz, at 60.0 to 60.0 Hz; the others are too weak to check
alpha share larger in run 2 than in run 1: 103 of 109 subjects, 79 of the 82
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "timeout\|minutes\|CELL\|def \|notebooks" tools/entry.py | head -120; cat questions/README.md | head -60; grep -n "verifications" -A60 schemas/attempt*.json | head -120; ls attempts | xargs -I{} grep -l "^verifications" attempts/{} | head -3
```

```
18:- notebooks are committed without outputs;
29:that takes longer than --max-minutes fails, even if it ran without error.
36:(docs/protocol.md): the executed notebooks with the conclusions removed (every
80:    def __init__(self):
83:    def error(self, where, message: str) -> None:
88:def dataset_id(record: dict) -> str | None:
97:def dataset_ids(record: dict) -> list[str]:
102:def claims_paths() -> list[Path]:
108:def claims_target(data: dict) -> tuple:
113:def lookup(index: dict, attempt: dict):
122:def schema(name: str) -> Draft202012Validator:
133:def _parsed(text: str):
141:def _schema_errors(text: str, schema_name: str) -> tuple[str, ...]:
147:def load(report: Report, path: Path):
155:def validate(report: Report, path: Path, schema_name: str) -> dict | None:
164:def _plain(value):
175:def code_of(notebook_path: Path) -> str:
182:def check(entry_dir: Path) -> Report:
191:    listed = [n["path"] for n in entry.get("notebooks", [])]
238:            report.error(rel / name, "commit notebooks without outputs (clear them before committing)")
[... 112 more lines not kept]
```

**Agent calls Bash**

```bash
ls -a ~ .venv* 2>/dev/null | head -50; which uv python; tail -60 transcripts/hartoyo-2020/author-report.md; grep -n "uv \|venv\|python " transcripts/hartoyo-2020/author.md | head -30
```

```
/home/runner:
.
..
.bash_aliases
.bash_login
.bash_logout
.bash_profile
.bashrc
.bunfig.toml
.cache
.cargo
.claude
.claude-custom-oauth.json
.claude-local-oauth.json
.claude-staging-oauth.json
.claude.json
.composer
.config
.docker
.dotnet
[... 115 more lines not kept]
```

**Agent calls Bash**

```bash
T=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5a5cfcff-ed1f-44b0-a765-bc6116fb974d/tool-results; python3 - <<E
s=open("$T/be42ivo5f.txt").read()
i=s.index('=====[5]'); print(s[i:i+28500])
E
```

```
=====[5] ['finding-zero-tail']
run length in s: {61.0: 213, 60.0: 5}
samples at the end of a run in which all 64 channels are zero: {0: 3, 16: 1, 80: 1, 112: 13, 128: 169, 136: 2, 144: 29}
runs with such a tail: 215 of 218, median 0.80 s
first zero sample, in s, earliest: 59.5


=====[6] ['finding-s089']
 subject  run codes           digital       sd
      89    1 T0 T1 (-4096.0, 4096.0) 7.573494
      89    2 T0 T1 (-4096.0, 4096.0) 9.167821
S089R01 annotations (onset, duration, code): [('0', '0.1', 'T0'), ('0.1', '60.05', 'T1')] ; S090: [('0', '60.2', 'T0')]
S089R02 annotations (onset, duration, code): [('0', '0.1', 'T0'), ('0.1', '60.05', 'T1')] ; S090: [('0', '60.2', 'T0')]
SD of Oz, mean of the two runs: subject 89 8.4 microvolts, rank 1 of 109 from the smallest; median 41.7


=====[8] None
spectra (82, 2, 73) (subjects, EC and EO, bins)


[... 324 more lines not kept]
```

**Agent calls Bash**

```bash
T=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5a5cfcff-ed1f-44b0-a765-bc6116fb974d/tool-results; python3 - <<E
s=open("$T/be42ivo5f.txt").read()
i=s.index('=====[5]'); print(s[i+28500:])
E
sed -n 175,260p tools/entry.py; sed -n 595,735p tools/entry.py
```

```
41769    0.125
p_ei         -0.20563        -0.40063    0.250
eta          -0.00193        -0.02009    0.000

own seed (best of 1000)        (a) largest p_ee, p_ei -0.2056 -> False; (b) largest p_ee, p_ei -0.4006 -> False
seed +1000 (best of 100)       (a) largest p_ee, p_ei -0.0556 -> False; (b) largest p_ee, p_ei -0.2575 -> False
seed +2000 (best of 100)       (a) largest p_ei, p_ei -0.2312 -> True; (b) largest p_ei, p_ei -0.4523 -> True
seed +3000 (best of 100)       (a) largest p_ee, p_ei -0.0960 -> False; (b) largest p_ee, p_ei -0.2827 -> False
seed +4000 (best of 100)       (a) largest p_ee, p_ei -0.0571 -> False; (b) largest p_ee, p_ei -0.2115 -> False
code's penalty (best of 100)   (a) largest p_ee, p_ei -0.0428 -> False; (b) largest p_ee, p_ei -0.1855 -> False
deposited best fit             (a) largest p_ei, p_ei -0.0614 -> True; (b) largest p_ei, p_ei -0.2404 -> True

of the 100 kept fits, 87 stay stable under all perturbations; p_ei largest and lowering: (a) 34, (b) 34, both 34
which parameter is largest, (a): {'p_ee': 43, 'p_ei': 34, 'gamma_e': 4, 'Gamma_e': 4, 'Gamma_i': 2}


=====[69] ['claim:fig5-pee-reversed']
own seed (best of 1000)        a: p_ee +0.2273, p_ei -0.2056, raises and lowers True, met False; b: p_ee +0.4177, p_ei -0.4006, raises and lowers True, met False
seed +1000 (best of 100)       a: p_ee +0.1433, p_ei -0.0556, raises and lowers True, met False; b: p_ee +0.4120, p_ei -0.2575, raises and lowers True, met False
seed +2000 (best of 100)       a: p_ee +0.0517, p_ei -0.2312, raises and lowers True, met True; b: p_ee +0.2263, p_ei -0.4523, raises and lowers True, met True
[... 292 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && uv venv -q --python 3.13 v && . v/bin/activate && uv pip install -q -r entries/hartoyo-2020/requirements.lock.txt pyyaml jsonschema 2>&1 | tail -3; ls; date -u; lscpu | grep Model; cat entries/hartoyo-2020/requirements.in
```

```
-home-runner-work--temp
-home-runner-work-encore-registry-encore-registry
bash-edit-diff
plugin-tool-staging
v
Mon Dec 28 02:33:02 UTC 2026
Model name:                              AMD EPYC 7763 64-Core Processor
Model:                                   1
matplotlib
numba
numpy
pandas
requests
scipy
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && mkdir -p work && cat > work/base.py <<'E'
import sys,time,os,numpy as np
R='entries/hartoyo-2020'
sys.path.insert(0,R); sys.dont_write_bytecode=True
import alphafit as af
D_=os.path.dirname(__file__)
FIG_A = "1-4 6-11 14-18 20 21 23-31 34 35 38 40-44 47 48 50 52 54-57 59-62 64-66 70-72 74-82 84-87 89-98 100 104-109"
SUBJ = [s for part in FIG_A.split() for s in range(int(part.split("-")[0]), int(part.split("-")[-1]) + 1)]
ex = [SUBJ.index(s) for s in af.EXAMPLES]
p=D_+'/S.npy'
if not os.path.exists(p):
    rec=af.load_baselines(SUBJ)
    np.save(p,np.array([[af.spectrum_of(rec[s, r]["oz"]) for r in (2, 1)] for s in SUBJ]))
S=np.load(p); D=np.array([af.djs(*x) for x in S])
draw = lambda plus, k: np.random.default_rng(af.seed("fig4-pei-slope", plus)).integers(1, 2**62, size=(82, k))
own=draw(0,1000)
E
cat > work/time.py <<'E'
from base import *
af.fit_pairs(S[:1],.1,own[:1,:4])
for lam in (0.,.05,.1,.5):
    t=time.time(); f=af.fit_pairs(S,lam,own[:,300:308]); print(lam,82*8,'fits',round(time.time()-t,1),'s ->',round((time.time()-t)*125/60,1),'min per 82000',flush=True)
E
v/bin/python work/time.py; date -u
```

```
0.0 656 fits 8.8 s -> 18.3 min per 82000
0.05 656 fits 27.3 s -> 56.9 min per 82000
0.1 656 fits 26.2 s -> 54.6 min per 82000
0.5 656 fits 22.9 s -> 47.8 min per 82000
Mon Dec 28 02:35:12 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
uptime; ps aux --sort=-%cpu | head -5 | cut -c1-150; cat > $TMPDIR/work/t2.py <<'E'
from base import *
af.fit_pairs(S[:1],.1,own[:1,:4])
for r in range(2):
    t=time.time(); c0=time.process_time(); f=af.fit_pairs(S,.1,own[:,300:304]); w=time.time()-t; print(round(w,1),'s wall',round((time.process_time()-c0)/w,2),'cores',round(w/328*1000,1),'ms/fit',flush=True)
E
$TMPDIR/v/bin/python $TMPDIR/work/t2.py; grep -n "EPYC\|Xeon\|min\]" transcripts/hartoyo-2020/author.md | head -20
```

```
02:35:17 up 15 min,  0 users,  load average: 3.76, 1.76, 0.80
USER         PID %CPU %MEM    VSZ   RSS TTY      STAT START   TIME COMMAND
runner         2 40.0  0.0  10624  6332 ?        S    02:35   0:00 /bin/bash -c exec 3<&- || exit 126; source /home/runner/.claude/shell-snapshots/sna
runner         5  0.0  0.0   9964  4176 ?        R    02:35   0:00 ps aux --sort=-%cpu
runner         6  0.0  0.0  17596  7632 ?        S    02:35   0:00 head -5
runner         7  0.0  0.0  17536  7604 ?        S    02:35   0:00 cut -c1-150
13.0 s wall 3.94 cores 39.7 ms/fit
13.4 s wall 3.82 cores 40.7 ms/fit
265:cd $TMPDIR; uv venv -q --python 3.13 v && . v/bin/activate && uv pip install -q numpy scipy numba matplotlib pandas pyedflib h5py ipykernel nbformat pyyaml jsonschema requests 2>&1 | tail -3; lscpu | grep -E "Model name|Flags|MHz|L2" | cut -c1-2000 | tr ' ' '\n' | grep -E "avx|fma|Xeon|EPYC|^[0-9]" | tr '\n' ' '; mkdir -p work; cat > work/a.py <<'E'
326:Xeon(R) 6975P-C fma avx 3dnowprefetch avx2 avx512f avx512dq avx512ifma avx512cd avx512bw avx512vl avx_vnni avx512_bf16 avx512vbmi avx512_vbmi2 avx512_vnni avx512_bitalg avx512_vpopcntdq avx512_fp16 4 regularized_normalized_paramsets.mat {'normalized_paramsets': ((82, 100, 32), dtype('<f8'))}
2631:clock = lambda: f"[{(time.time() - T0) / 60:.1f} min]"
3304:loaded 218 runs of eegmmidb 1.0.0, SHA-256 of each file as in SHA256SUMS.txt; 82 subjects of Fig A [0.6 min]
3595:Eq 12, lambda 0.1 fits: 53200 [22.9 min]
3668:< loaded 218 runs of eegmmidb 1.0.0, SHA-256 of each file as in SHA256SUMS.txt; 82 subjects of Fig A [0.6 min]
3670:> loaded 218 runs of eegmmidb 1.0.0, SHA-256 of each file as in SHA256SUMS.txt; 82 subjects of Fig A [0.7 min]
3672:< Eq 12, lambda 0.1 fits: 53200 [22.9 min]
3674:< unregularized fits: 53200 [29.9 min]
3676:< code's penalty and ref 33 swarm done [34.2 min]
3678:> Eq 12, lambda 0.1 fits: 53200 [0.8 min]
3679:> unregularized fits: 53200 [0.8 min]
[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/work && cat > nb.py <<'E'
import sys,re,time,types,numpy as np
from base import *
src=open(R+'/alphafit.py').read()
ref=None
for nb in (16,8,4,24):
    m=types.ModuleType('m%d'%nb); m.__file__='x'
    s=src.replace('STEP, NB, H2000 = 90 / 128, 16,','STEP, NB, H2000 = 90 / 128, %d,'%nb)
    open(f'{D_}/af{nb}.py','w').write(s); m=__import__(f'af{nb}')
    m.fit_pairs(S[:1],.1,own[:1,:4])
    t=time.time(); f=m.fit_pairs(S,.1,own[:,300:302]); w=time.time()-t
    if ref is None: ref=f
    print(nb,round(w/164*1000,1),'ms/fit; identical',np.array_equal(ref[0],f[0]) and np.array_equal(ref[1],f[1]),flush=True)
E
../v/bin/python nb.py
```

```
16 42.2 ms/fit; identical True
8 38.9 ms/fit; identical True
4 38.0 ms/fit; identical True
24 41.7 ms/fit; identical True
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/work && rm -f af*.py nb.py t2.py time.py && cat > fc.py <<'E'
from base import *
def cached(name, lam, seeds, spec, swarm=af.SWARM_2020, chunk=50):
    """fits by blocks of seeds, each block kept on disk"""
    out=[]
    for a in range(0,seeds.shape[1],chunk):
        q=f'{D_}/c_{name}_{a}.npz'
        if not os.path.exists(q):
            f=af.fit_pairs(spec,lam,seeds[:,a:a+chunk],swarm=swarm); np.savez(q,c=f[0],p=f[1])
        z=np.load(q); out.append((z['c'],z['p']))
    return af.pooled(*out)
err=lambda f,S_=S: np.array([af.misfit(f[1][i,0],S_[i]) for i in range(len(S_))])
E
cat > j1.py <<'E'
from fc import *
t=time.time()
f0=cached('l0',0.,own[:,:200],S); print('l0',time.time()-t,flush=True)
f5=cached('l5',.5,own[:,:100],S); print('l5',time.time()-t,flush=True)
k=af.keep(f0); U=np.array([[af.misfit(p,S[i]) for p in k[1][i]] for i in range(82)]); Q=np.quantile(U,.84)
c=f5[0][:,0]; e=err(f5)
print('Q',Q,'median err',np.median(e),'n err<=Q',(e<=Q).sum(),'n cost<=Q',(c<=Q).sum(),'unreg best>Q',(U[:,0]>Q).sum())
E
../v/bin/python j1.py; date -u
```

```
l0 222.08809876441956
l5 510.313937664032
Q 0.0022616375294102634 median err 0.0026858401546422995 n err<=Q 29 n cost<=Q 15 unreg best>Q 10
Mon Dec 28 02:46:05 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/work && cat > j2.py <<'E'
from fc import *
import sys
top=int(sys.argv[1]); t=time.time()
f0=cached('l0',0.,own[:,:200],S); f5=cached('l5',.5,own[:,:100],S)
k=af.keep(f0); U=np.array([[af.misfit(p,S[i]) for p in k[1][i]] for i in range(82)]); Q=np.quantile(U,.84)
low=f5[0][:,0]<=Q; high=(U[:,0]>Q)&~low; und=np.flatnonzero(~low&~high)
print('below',low.sum(),'above',high.sum(),'open',len(und))
e=err(f5)
for n in range(200,top+1,100):
    m=cached('l5u',.5,own[und,100:n],S[und]); g=af.pooled((f5[0][und],f5[1][und]),m)
    e2=e.copy(); e2[und]=err(g,S[und])
    print(n,'err<=Q',(e2<=Q).sum(),'median',np.median(e2).round(6),'cost<=Q among open',(g[0][:,0]<=Q).sum(),round(time.time()-t),flush=True)
E
../v/bin/python j2.py 400; date -u
```

**Agent calls Bash**

```bash
cd  sed -n 260,475p tools/entry.py; sed -n 460,520p schemas/attempt.schema.json 2>/dev/null || ls schemas; cat schemas/entry*.json | grep -n "notebooks" -A25; ls schemas; grep -L "" /dev/null; ls questions/*.yaml | tail -1 | xargs cat | head -30
```

```
below 15 above 10 open 57
200 err<=Q 32 median 0.00255 cost<=Q among open 0 207
300 err<=Q 32 median 0.002459 cost<=Q among open 1 408
400 err<=Q 36 median 0.002418 cost<=Q among open 3 609
Mon Dec 28 02:56:50 UTC 2026
Shell cwd was reset to
```

```
claims_checked[claims_target(data)] = max((str(c.get("date") or "") for c in data.get("checks") or []),
                                                  default="")
        kinds_by_target[claims_target(data)] = {
            c["id"]: c.get("data", "dataset") for c in data.get("claims", [])}
        labels_used[claims_target(data)] = any(
            c.get("data") == "with_labels" for c in data.get("claims", []))
        for c in data.get("claims", []):
            for other in c.get("depends_on", []):
                if other not in ids:
                    report.error(path.relative_to(ROOT), f"claim {c['id']!r} depends on {other!r}, which is not in the file")
    mine = [p for p in sorted((ROOT / "attempts").glob("*.yaml"))
            if isinstance(load(Report(), p), dict) and load(Report(), p).get("entry") == entry["name"]]
    for path in sorted((ROOT / "attempts").glob("*.yaml")):
        attempt = load(report, path)
        if not isinstance(attempt, dict) or attempt.get("entry") != entry["name"]:
            continue
        validate(report, path, "attempt")
        where = path.relative_to(ROOT)
        # The entry streams the versions of its latest attempt; earlier attempts keep the versions they used.
        for used in attempt.get("datasets") or ([attempt["dataset"]] if attempt.get("dataset") else []):
[... 340 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/work && ../v/bin/python j2.py 700; date -u
```

**Agent calls Bash**

```bash
grep -n -i "lambda\|λ\|84%\|seeds\|label\|Γ\|γ" paper/10.1371-journal.pcbi.1007662.txt | cut -c1-600 | head -60; head -60 attempts/aimon-2019-01.yaml | head -5; grep -n "^verifications" -A25 attempts/adams-2017-01.yaml; ls questions | xargs -I{} true; git log --oneline | head -3; git status --short | head
```

```
below 15 above 10 open 57
200 err<=Q 32 median 0.00255 cost<=Q among open 0 2
300 err<=Q 32 median 0.002459 cost<=Q among open 1 2
400 err<=Q 36 median 0.002418 cost<=Q among open 3 2
500 err<=Q 38 median 0.002355 cost<=Q among open 6 207
600 err<=Q 39 median 0.002326 cost<=Q among open 7 410
700 err<=Q 39 median 0.002314 cost<=Q among open 7 613
Mon Dec 28 03:07:12 UTC 2026
Shell cwd was reset to
```

Result: not kept, because it reads the paper's text.

**Agent**

At 700 seeds, 39 of 82 subjects are below the error limit and 42 are needed, so reading (b) really is close. I'm finishing it out to 1000 seeds.

**Agent calls Bash**

```bash
cd $TMPDIR/work && ../v/bin/python j2.py 1000; date -u
```

```
below 15 above 10 open 57
200 err<=Q 32 median 0.00255 cost<=Q among open 0 2
300 err<=Q 32 median 0.002459 cost<=Q among open 1 2
400 err<=Q 36 median 0.002418 cost<=Q among open 3 2
500 err<=Q 38 median 0.002355 cost<=Q among open 6 2
600 err<=Q 39 median 0.002326 cost<=Q among open 7 2
700 err<=Q 39 median 0.002314 cost<=Q among open 7 2
800 err<=Q 39 median 0.002314 cost<=Q among open 8 208
900 err<=Q 38 median 0.002314 cost<=Q among open 9 412
1000 err<=Q 40 median 0.002293 cost<=Q among open 9 612
Mon Dec 28 03:17:31 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/work && cat > j3.py <<'E'
from fc import *
f0=cached('l0',0.,own[:,:200],S)
mis=lambda f:np.array([[af.misfit(p,S[i]) for p in f[1][i]] for i in range(82)])
U=mis(af.keep(f0)); Q=np.quantile(U,.84)
o=[cached(f'l0s{k}',0.,draw(1000*k,100),S) for k in (1,2,3,4)]
print('Q200',Q,'Q600',np.quantile(mis(af.keep(af.pooled(f0,*o))),.84),'100-seed sets',[round(np.quantile(mis(af.keep(x)),.84),6) for x in o])
f5=cached('l5',.5,own[:,:100],S)
low=f5[0][:,0]<=Q; high=(U[:,0]>Q)&~low; und=np.flatnonzero(~low&~high)
g=af.pooled((f5[0][und],f5[1][und]),cached('l5u',.5,own[und,100:1000],S[und]))
e=err(f5); E=np.array([[af.misfit(g[1][a,j],S[i]) for j in range(60)] for a,i in enumerate(und)])
e2=e.copy(); e2[und]=E[:,0]; print('high errs min',e[high].min(), 'low max',e[low].max(), np.sort(e2)[37:46])
r=np.random.default_rng(af.seed('figd-optimal-lambda',2)); meds=[]
for b in range(2000):
    x=e.copy(); first=r.integers(0,1000,(len(und),1000)).min(1); x[und]=E[np.arange(len(und)),np.minimum(first,59)]; meds.append(np.median(x))
meds=np.array(meds); print('bootstrap median 95%',np.quantile(meds,[.025,.5,.975]),'share <=Q',(meds<=Q).mean())
E
../v/bin/python j3.py; date -u
```

```
Q200 0.0022616375294102634 Q600 0.002263189503333297 100-seed sets [np.float64(0.002291), np.float64(0.00226), np.float64(0.002242), np.float64(0.002272)]
high errs min 0.003036604994222319 low max 0.0018828994486779498 [0.00213611 0.0021412  0.00223637 0.00228576 0.0023008  0.00231133
 0.00231716 0.00233583 0.00237511]
bootstrap median 95% [0.00222212 0.00230898 0.00239048] share <=Q 0.1155
Mon Dec 28 03:25:19 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
python3 - <<'E'
p='entries/hartoyo-2020/alphafit.py'; s=open(p).read()
def r(a,b):
    global s; assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r("language of the code; the choice moves no value by more than 0.1%.","language of the code; the choice moves D_JS by at most 0.2%.")
r("EXAMPLES = [34, 25, 66, 80, 54]\n",'''EXAMPLES = [34, 25, 66, 80, 54]
# The 82 subjects, from the panel labels of S1 Appendix, Fig A
FIG_A = "1-4 6-11 14-18 20 21 23-31 34 35 38 40-44 47 48 50 52 54-57 59-62 64-66 70-72 74-82 84-87 89-98 100 104-109"
SUBJECTS = [s for part in FIG_A.split() for s in range(int(part.split("-")[0]), int(part.split("-")[-1]) + 1)]
''')
r('''def ranked(cost, par):''','''def fit_seeds(plus, k):
    """k seeds for each of the 82 subjects, from the seed of claim fig4-pei-slope plus `plus`. The claims on the joint
    fits share them, and every lambda uses the same ones, as in the authors' code."""
    return np.random.default_rng(seed("fig4-pei-slope", plus)).integers(1, 2**62, size=(len(SUBJECTS), k))


def ranked(cost, par):''')
r('''def cost_of(par, pair, lam):''','''def misfits(fits, spectra):
    """misfit of every fit, (subjects, fits)"""
    return np.array([[misfit(p, pair) for p in par] for par, pair in zip(fits[1], spectra)])


def cost_of(par, pair, lam):''')
open(p,'w').write(s)
E
cat > $TMPDIR/work/nbtools.py <<'E'
import json,sys,copy,re
R='entries/hartoyo-2020/'
def cell(kind,src,tags=None,id=None):
    c={'cell_type':kind,'metadata':({'tags':tags} if tags else {}),'source':src.strip('\n').splitlines(True)}
    if kind=='code': c.update(execution_count=None,outputs=[])
    return c
def sub(src,*pairs):
    for a,b in pairs:
        assert a in src,a
        src=src.replace(a,b)
    return src
def save(path,cells,meta):
    for i,c in enumerate(cells): c['id']=f'c{i:02d}'
    json.dump({'cells':cells,'metadata':meta,'nbformat':4,'nbformat_minor':5},open(path,'w'),indent=1,ensure_ascii=False); open(path,'a').write('\n')
E
cp entries/hartoyo-2020/reproduce_hartoyo_2020.ipynb $TMPDIR/work/orig.ipynb
cat > $TMPDIR/work/buildB.py <<'E'
from nbtools import *
import os
n=json.load(open(os.path.dirname(os.path.abspath(__file__))+'/orig.ipynb')); O=[''.join(c['source']) for c in n['cells']]; T=[c['metadata'].get('tags') for c in n['cells']]
md=lambda s:cell('markdown',s); co=lambda s,t=None:cell('code',s,t)
exec(open(os.path.dirname(os.path.abspath(__file__))+'/textB.py').read())
C=[md(HEAD),co('''import time

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

import alphafit as af

T0 = time.time()
clock = lambda: f"[{(time.time() - T0) / 60:.1f} min]"
pd.set_option("display.width", 200)
pd.set_option("display.max_columns", 40)
plt.rcParams.update({"axes.spines.top": False, "axes.spines.right": False, "font.size": 9, "axes.grid": True,
                     "grid.color": "#efefef", "axes.axisbelow": True, "figure.facecolor": "white"})
EC_C, EO_C, GRAY = "#257de0", "#f47230", "#666666"'''),
md('''## Data check

Runs 1 (eyes open) and 2 (eyes closed) of the five example subjects of Fig 1, in order of D_JS. The checks of the whole dataset
are in `reproduce_hartoyo_2020.ipynb`.'''),
co('''records = af.load_baselines(af.EXAMPLES)
S = np.array([[af.spectrum_of(records[s, r]["oz"]) for r in (2, 1)] for s in af.EXAMPLES])
D = np.array([af.djs(*p) for p in S])
rows = [af.SUBJECTS.index(s) for s in af.EXAMPLES]   # the place of the five among the 82
ex = list(range(5))
for s, d in zip(af.EXAMPLES, D):
    a, b = (records[s, r] for r in (2, 1))
    print(f"subject {s}: {a['seconds']:.0f} and {b['seconds']:.0f} s (EC, EO), {a['rate']:.0f} Hz, {a['unit']}, "
          f"SD {a['oz'].std():.1f} and {b['oz'].std():.1f}, D_JS {d:.4f}")
dep_spec = af.deposited("82x2x73_alpha_blocking_spectra.mat")[rows]
dep_reg = af.deposited("82x100x32_regularized_best_paramsets.mat")[rows]
print("largest difference from the deposited spectra:", f"{np.abs(S - dep_spec).max():.1e}")''',['sanity']),
md('''## The fits

1000 fits per subject and seed, the best 100 kept, as [F] of the claims file says. The code's penalty is half of Eq 12's (shown in
`reproduce_hartoyo_2020.ipynb`), so it is run as lambda 0.05 in Eq 12, with the same 1000 starting seeds.'''),
co('''EXF, OTHER = {}, {}
for name, lam in {"Eq 12, lambda 0.1": .1, "unregularized": 0.}.items():
    EXF[lam] = af.fit_pairs(S, lam, af.fit_seeds(0, 1000)[rows])
    OTHER[lam] = [af.fit_pairs(S, lam, af.fit_seeds(1000 * k, 1000)[rows]) for k in (1, 2, 3, 4)]
    print(name, "done", clock())
CODEPEN = af.fit_pairs(S, .05, af.fit_seeds(0, 1000)[rows])
print("code's penalty done", clock())
for n, f in {"own seed": EXF[.1], **{f"seed +{1000 * (k + 1)}": f for k, f in enumerate(OTHER[.1])}, "code's penalty": CODEPEN}.items():
    print(f"{n:15} lowest cost per subject", f[0][:, 0].round(6), "100th", f[0][:, 99].round(6))''')]
C+=[md(O[32]),co(sub(O[33],('"own seed (1000 fits)"','"own seed"'),(' (100 fits)"]','"]'),('best(first[0.])','best(EXF[0.])')),T[33]),md(R2),
 md(O[35]),co(sub(O[36],('"own seed (best 100 of 1000)": af','"own seed": af'),('sets3["own seed (best 100 of 1000)"]','sets3["own seed"]'),(' (best 10 of 100)"]','"]')),T[36]),md(R3),
 md(O[38]),co(O[39],T[39]),md(R3B),
 md(O[65]),co(sub(O[66],('"own seed (best of 1000)"','"own seed"'),(' (best of 100)"','"'),
   ('print("which parameter is largest','print(f"counting the {100 - len(K5)} unstable ones as not meeting it: (a) {sum(most(o, \'(a) peak PSD\') for o in K5)} of 100")\nprint("which parameter is largest')),T[66]),md(R5),
 md(O[68]),co(O[69],T[69]),md(R5B),
 md(O[71]),co(O[72],T[72]),md(R5C),
 md(O[74]),co(sub(O[75],('S[SUBJ.index(s), 1]','S[af.EXAMPLES.index(s), 1]'),
   ('[("swarm of the 2020 code", af.SWARM_2020, 0)]','[("swarm of the 2020 code", af.SWARM_2020, p) for p in (0, 1000, 2000, 3000, 4000)]')),T[75]),md(RG),
 co('print("notebook run time", clock())')]
save(R+'best_fits_five_subjects.ipynb',C,n['metadata'])
E
cat > $TMPDIR/work/textB.py <<'E'
HEAD=R2=R3=R3B=R5=R5B=R5C=RG='x'
E
cat > $TMPDIR/work/dev.py <<'E'
"""run a notebook's code cells with a per-fit disk cache"""
import sys,os,json,hashlib,pickle,time
D_=os.path.dirname(os.path.abspath(__file__)); R='entries/hartoyo-2020'
sys.path.insert(0,R); sys.dont_write_bytecode=True
import matplotlib; matplotlib.use('Agg')
import numpy as np, alphafit as af
real=af.fit_pairs
def fp(spec,lam,seeds,swarm=af.SWARM_2020):
    parts=[]
    for a in range(0,seeds.shape[1],250):
        s=seeds[:,a:a+250]; h=hashlib.sha1(np.ascontiguousarray(spec).tobytes()+repr((lam,sorted(swarm.items()))).encode()+np.ascontiguousarray(s).tobytes()).hexdigest()
        q=f'{D_}/k_{h}.npz'
        if not os.path.exists(q):
            f=real(spec,lam,s,swarm); np.savez(q,c=f[0],p=f[1])
        z=np.load(q); parts.append((z['c'],z['p']))
    return af.pooled(*parts)
af.fit_pairs=fp
realS=af.fit_single
def fs(spec,eta,seeds,swarm):
    h=hashlib.sha1(np.ascontiguousarray(spec).tobytes()+repr((eta,sorted(swarm.items()))).encode()+np.ascontiguousarray(seeds).tobytes()).hexdigest(); q=f'{D_}/s_{h}.npz'
    if not os.path.exists(q):
        f=realS(spec,eta,seeds,swarm); np.savez(q,c=f[0],p=f[1])
    z=np.load(q); return z['c'],z['p']
af.fit_single=fs
if __name__=='__main__':
    g={'__name__':'x'}; nb=json.load(open(sys.argv[1])); stop=int(sys.argv[2]) if len(sys.argv)>2 else 999
    for i,c in enumerate(nb['cells'][:stop]):
        if c['cell_type']=='code':
            print(f'==[{i}]',flush=True); exec(compile(''.join(c['source']),f'cell{i}','exec'),g)
E
cd $TMPDIR/work && python3 buildB.py && timeout 900 ../v/bin/python dev.py $OLDPWD/entries/hartoyo-2020/best_fits_five_subjects.ipynb 6; date -u
```

```
==[1]
==[3]
subject 34: 61 and 61 s (EC, EO), 160 Hz, uV, SD 38.6 and 66.3, D_JS 0.0136
subject 25: 61 and 61 s (EC, EO), 160 Hz, uV, SD 29.8 and 26.4, D_JS 0.0432
subject 66: 61 and 61 s (EC, EO), 160 Hz, uV, SD 40.6 and 29.7, D_JS 0.0813
subject 80: 61 and 61 s (EC, EO), 160 Hz, uV, SD 38.5 and 28.4, D_JS 0.1914
subject 54: 61 and 61 s (EC, EO), 160 Hz, uV, SD 82.0 and 38.4, D_JS 0.2583
input 82x2x73_alpha_blocking_spectra.mat: sha256 cbaac6f27ce8ad49e041ed11647afaa14225b9a84d6493671b55f47f7d948fdb
input 82x100x32_regularized_best_paramsets.mat: sha256 68f3796481f23482f6951a5e2940de5ea55701031aa140f24900dd3723da53ca
largest difference from the deposited spectra: 1.7e-16
==[5]
Mon Dec 28 03:41:09 UTC 2026
Shell cwd was reset to
```

**Agent**

The first 15 minutes covered part of the fits, and those are cached. I'm continuing them, and will write the other two notebooks once they finish.

**Agent calls Bash**

```bash
cd $TMPDIR/work && timeout 1500 ../v/bin/python dev.py entries/hartoyo-2020/best_fits_five_subjects.ipynb > outB.txt 2>&1; tail -n +12 outB.txt | cut -c1-900; date -u
```

**Agent calls Bash**

```bash
cd $TMPDIR/work && cat > buildAC.py <<'E'
from nbtools import *
import os
W=os.path.dirname(os.path.abspath(__file__))
n=json.load(open(W+'/orig.ipynb')); O=[''.join(c['source']) for c in n['cells']]; T=[c['metadata'].get('tags') for c in n['cells']]
md=lambda s:cell('markdown',s); co=lambda s,t=None:cell('code',s,t)
exec(open(W+'/textA.py').read())
cells=[]
for i,(s,t,c) in enumerate(zip(O,T,n['cells'])):
    if 32<=i<=40 or 62<=i<=64: continue
    if 65<=i<=76:
        if i==65:
            cells+=[md(A_SEEDS),co('''U = af.misfits(af.keep(ALL[0.]), S)
print(f"84% quantile of the unregularized errors: own seed, best 20 of 200 {np.quantile(U, .84):.6f}; "
      f"five seeds pooled, best 60 of 600 {np.quantile(af.misfits(af.keep(POOL[0.]), S), .84):.6f}")
error = lambda f: np.median(af.misfits((None, f[1][:, :1]), S))
print("median error at lambda 0.1, own seed: 100 seeds %.6f, 200 seeds %.6f; 600 seeds, five sets pooled: %.6f" %
      (error(first[.1]), error(ALL[.1]), error(POOL[.1])))
print(f"median error with the code's penalty at its lambda 0.1 (0.05 in Eq 12), 100 seeds: {error(CODEPEN):.6f}")
print("other seeds, 100 fits per subject:")
for k, (r, u) in enumerate(zip(OTHER[.1], OTHER[0.])):
    q, e = np.quantile(af.misfits(af.keep(u), S), .84), error(r)
    print(f"  seed +{1000 * (k + 1)}: median error at 0.1 {e:.6f}, quantile {q:.6f} -> 0.1 {'passes' if e <= q else 'fails'}")''')]
        continue
    if i==1:
        a=s.index('# The 82 subjects'); b=s.index('ex = [')
        s=s[:a]+'SUBJ = af.SUBJECTS   # the 82 subjects of S1 Appendix, Fig A\n'+s[b:]
    if i==25:
        s=sub(s,('dep_reg = af.deposited(','''odd = np.flatnonzero((a > 1) != (b > 1))
print("the sets classed differently: plain port", a[odd], ", engine", b[odd], "(1e18 no fixed point, 1e17 unstable)")
ok = (a < 1) & (b < 1)
print(f"valid sets whose cost differs by more than 1e-6 of it: {(np.abs(a / b - 1)[ok] > 1e-6).sum()} of {ok.sum()}")
dep_reg = af.deposited('''))
        s+='''
best = np.array([af.reference_cost(p[0], dep_spec[i], .05) / q for i, (p, q) in enumerate(zip(dep_reg, dep_cost[:, 0]))])
print(f"engine against the plain port at the deposited best fit of each of the 82 subjects: largest relative difference {np.abs(best - 1).max():.1e}")'''
    if i==27:
        s='''own = af.fit_seeds(0, 200)          # the same seeds for every lambda, as in the authors' code
LAM = {"Eq 12, lambda 0.1": .1, "unregularized": 0.}
first, ALL, OTHER, POOL = {}, {}, {}, {}
for name, lam in LAM.items():
    first[lam] = af.fit_pairs(S, lam, own[:, :100])
    ALL[lam] = af.pooled(first[lam], af.fit_pairs(S, lam, own[:, 100:]))
    OTHER[lam] = [af.fit_pairs(S, lam, af.fit_seeds(1000 * k, 100)) for k in (1, 2, 3, 4)]
    POOL[lam] = af.pooled(ALL[lam], *OTHER[lam])
    print(name, "fits:", POOL[lam][0].size, clock())
'''+s[s.index('CODEPEN ='):]
        s=sub(s,('first[lam]','first[lam]'))
    if i==48: s=sub(s,('    low = np.argsort(D) < 0\n',''))
    if i in TXT: s=TXT[i]
    cells.append(cell(c['cell_type'],s,t))
save(R+'reproduce_hartoyo_2020.ipynb',cells,n['metadata'])
C=[md(CHEAD),co('''import time

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

import alphafit as af

T0 = time.time()
clock = lambda: f"[{(time.time() - T0) / 60:.1f} min]"
plt.rcParams.update({"axes.spines.top": False, "axes.spines.right": False, "font.size": 9, "axes.grid": True,
                     "grid.color": "#efefef", "axes.axisbelow": True, "figure.facecolor": "white"})
EC_C, EO_C, GRAY = "#257de0", "#f47230", "#666666"'''),
md('''## Data check

Runs 1 (eyes open) and 2 (eyes closed) of the 82 subjects. The checks of the whole dataset are in `reproduce_hartoyo_2020.ipynb`.'''),
co('''records = af.load_baselines(af.SUBJECTS)
S = np.array([[af.spectrum_of(records[s, r]["oz"]) for r in (2, 1)] for s in af.SUBJECTS])
print(f"{af.SLUG} {af.VERSION}: {len(records)} runs of {len(S)} subjects, rates {set(v['rate'] for v in records.values())}, "
      f"units {set(v['unit'] for v in records.values())}, lengths in s {sorted(set(v['seconds'] for v in records.values()))}")
print("spectra", S.shape, "each summing to", S.sum(2).min().round(6), "to", S.sum(2).max().round(6))
dep_spec = af.deposited("82x2x73_alpha_blocking_spectra.mat")
print("largest difference from the deposited spectra:", f"{np.abs(S - dep_spec).max():.1e}", clock())''',['sanity']),
md(O[62]),md(C_SCAN),
co('''GRID = [1e-5, 5e-5, 1e-4, 5e-4, 1e-3, 5e-3, 1e-2, 5e-2, .1, .5, 1, 5, 10, 50, 100, 500, 1000, 5000, 1e4]
SEEDS = {.05: 25, .1: 100, .25: 25, .5: 100, 1: 25}          # fits per subject; 12 at every other lambda
own = af.fit_seeds(0, 1000)                                  # the same seeds at every lambda, as in the authors' code
UN = af.fit_pairs(S, 0., own[:, :200])
FD = {lam: af.fit_pairs(S, lam, own[:, :SEEDS.get(lam, 12)]) for lam in GRID + [.25]}
print("scan done", clock())
best_error = lambda f, pairs=S: af.misfits((None, f[1][:, :1]), pairs)[:, 0]
U = af.misfits(af.keep(UN), S)
Q, QB = np.quantile(U, .84), np.quantile(U[:, 0], .84)
E = {lam: np.median(best_error(f)) for lam, f in FD.items()}
print(f"unregularized errors: median {np.median(U):.6f}, 84% quantile over all kept fits {Q:.6f}; over the best fit per subject {QB:.6f}")
print(pd.DataFrame({"lambda": GRID, "fits per subject": [FD[g][0].shape[1] for g in GRID], "median error": [E[g] for g in GRID],
                    "below quantile": [E[g] <= Q for g in GRID], "below, best only": [E[g] <= QB for g in GRID]}).to_string(index=False))
rule = lambda q: max((g for g in GRID if E[g] <= q), default=None)
print("(a) rule gives", rule(Q), "; with the best-fit quantile", rule(QB), "; error at the largest lambda exceeds that at the smallest:", E[1e4] > E[1e-5])
print("code's penalty (its lambda is twice that of Eq 12): median error at the code's 0.1", round(E[.05], 6), "0.5", round(E[.25], 6), "1", round(E[.5], 6),
      "-> largest that passes", max((c for c, l in ((.1, .05), (.5, .25), (1, .5)) if E[l] <= Q), default=None))
fig, ax = plt.subplots(figsize=(6, 3.2))
ax.semilogx(GRID, [E[g] for g in GRID], "-o", color=EC_C, lw=2, ms=5, label="median error, regularized")
for q, c in ((.16, "#bbbbbb"), (.5, GRAY), (.84, EO_C)):
    ax.axhline(np.quantile(U, q), color=c, lw=1.5, label=f"{q:.0%} quantile, unregularized")
ax.set(xlabel="lambda", ylabel="Squared error", ylim=(0, None))
ax.legend(frameon=False, fontsize=8)
plt.show()''',['claim:figd-optimal-lambda']),
md(C_B),
co('''e100, cost = best_error(FD[.5]), FD[.5][0][:, 0]
below = cost <= Q                              # the error is part of the cost, and the lowest cost cannot rise with more seeds
above = (U[:, 0] > Q) & ~below                 # over the limit even in the best unregularized fit
open_ = np.flatnonzero(~below & ~above)
print(f"lambda 0.5 after 100 seeds: {below.sum()} subjects below the limit for good, {above.sum()} taken as above it, {len(open_)} open; "
      f"smallest error of those taken as above {e100[above].min():.6f}")
def median_error(f):
    e = e100.copy()
    e[open_] = best_error(f, S[open_])
    return e
run = (FD[.5][0][open_], FD[.5][1][open_])
for a in range(100, 1000, 100):
    run = af.pooled(run, af.fit_pairs(S[open_], .5, own[open_, a:a + 100]))
    e = median_error(run)
    print(f"{a + 100:5} seeds: median error {np.median(e):.6f}, at or below the limit {(e <= Q).sum()} of 82 subjects")
print(f"(b) 1000 seeds, lambda 0.5: median error {np.median(e):.6f}, limit {Q:.6f}, ratio {np.median(e) / Q:.3f} -> 0.5 {'passes' if np.median(e) <= Q else 'fails'}; "
      f"0.1 with 100 seeds {E[.1]:.6f} -> {'passes' if E[.1] <= Q else 'fails'}", clock())''',['figd-1000-seeds']),
co('''# How firm is that: 1000 seeds drawn with replacement from the 1000 of each open subject
top = af.misfits((None, run[1][:, :60]), S[open_])
rng = np.random.default_rng(af.seed("figd-optimal-lambda", 1))
meds = []
for _ in range(2000):
    e = e100.copy()
    lowest = rng.integers(0, 1000, (len(open_), 1000)).min(1)      # rank by cost of the best fit drawn
    e[open_] = top[np.arange(len(open_)), np.minimum(lowest, 59)]
    meds.append(np.median(e))
print("median error at lambda 0.5 over 2000 resamples, 2.5%, 50% and 97.5%:", np.quantile(meds, [.025, .5, .975]).round(6),
      f"; at or below the limit in {np.mean(np.array(meds) <= Q):.1%}")
print("notebook run time", clock())'''),
md(C_RES)]
save(R+'choice_of_lambda.ipynb',C,n['metadata'])
E
cat > textA.py <<'E'
A_SEEDS=CHEAD=C_SCAN=C_B=C_RES='x'
TXT={}
E
python3 buildAC.py && cat > prime.py <<'E'
import hashlib,numpy as np
from fc import *
def put(spec,lam,s,f):
    h=hashlib.sha1(np.ascontiguousarray(spec).tobytes()+repr((lam,sorted(af.SWARM_2020.items()))).encode()+np.ascontiguousarray(s).tobytes()).hexdigest()
    np.savez(f'{D_}/k_{h}.npz',c=f[0],p=f[1])
f0=cached('l0',0.,own[:,:200],S); put(S,0.,own[:,:200],f0)
f5=cached('l5',.5,own[:,:100],S); put(S,.5,own[:,:100],f5)
k=af.keep(f0); U=af.misfits(k,S); Q=np.quantile(U,.84)
low=f5[0][:,0]<=Q; high=(U[:,0]>Q)&~low; und=np.flatnonzero(~low&~high)
for a in range(100,1000,100):
    l=[]
    for b in (a-100,a-50):
        z=np.load(f'{D_}/c_l5u_{b}.npz'); l.append((z['c'],z['p']))
    put(S[und],.5,own[und,a:a+100],af.pooled(*l))
E
../v/bin/python prime.py; ../v/bin/python - <<'E'
import numpy as np,sys
sys.path.insert(0,'.')
from fc import *
z=draw(0,1000); print((z==af.fit_seeds(0,1000)).all(), (draw(0,200)==z[:,:200]).all())
E
date -u
```

```
Eq 12, lambda 0.1 done [4.8 min]
unregularized done [10.9 min]
code's penalty done [14.6 min]
own seed        lowest cost per subject [0.00076  0.002018 0.002209 0.001023 0.002795] 100th [0.000919 0.002436 0.002912 0.003507 0.005355]
seed +1000      lowest cost per subject [0.000759 0.001962 0.002013 0.001185 0.002792] 100th [0.000935 0.002451 0.002905 0.003431 0.005258]
seed +2000      lowest cost per subject [0.000757 0.001845 0.002126 0.001171 0.002616] 100th [0.000911 0.0025   0.002899 0.003468 0.005302]
seed +3000      lowest cost per subject [0.000757 0.001979 0.002037 0.001025 0.002529] 100th [0.000927 0.002448 0.002939 0.003508 0.005226]
seed +4000      lowest cost per subject [0.000755 0.00197  0.002009 0.001068 0.002526] 100th [0.000908 0.002467 0.002924 0.003445 0.00526 ]
code's penalty  lowest cost per subject [0.000762 0.001759 0.001707 0.001076 0.002645] 100th [0.000914 0.002147 0.002434 0.002725 0.004478]
==[7]
Share of the 73 bins in which the regularized spectrum lies between the quantiles:
                34 EC  34 EO  25 EC  25 EO  66 EC  66 EO  80 EC  80 EO  54 EC  54 EO  pooled
own seed         0.51   0.51   0.56   0.59   0.38   0.52   0.41   0.49   0.29   0.62    0.49
seed +1000       0.53   0.51   0.58   0.62   0.53   0.51   0.42   0.58   0.12   0.56    0.50
seed +2000       0.74   0.49   0.58   0.60   0.53   0.56   0.40   0.62   0.23   1.00    0.58
seed +3000       1.00   0.49   0.74   0.55   0.42   1.00   0.48   0.66   0.19   0.85    0.64
seed +4000       0.52   0.51   0.56   0.55   0.52   0.86   0.33   0.56   0.25   0.67    0.53
code's penalty   0.51   0.49   0.97   0.96   0.82   0.63   0.19   0.85   0.19   0.59    0.62
(a) pooled share above 0.5: {'own seed': False, 'seed +1000': False, 'seed +2000': True, 'seed +3000': True, 'seed +4000': True, "code's penalty": True}
(b) above 0.5 in each of the ten: {'own seed': False, 'seed +1000': False, 'seed +2000': False, 'seed +3000': False, 'seed +4000': False, "code's penalty": False}
[... 116 more lines not kept]
```

```
True False
Mon Dec 28 04:02:05 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/work && cat > j4.py <<'E'
from fc import *
f0=cached('l0',0.,own[:,:200],S); f5=cached('l5',.5,own[:,:100],S)
U=af.misfits(af.keep(f0),S); Q=np.quantile(U,.84); e=err(f5)
low=f5[0][:,0]<=Q; high=(U[:,0]>Q)&~low; und=np.flatnonzero(~low&~high)
ff=[(f5[0][und],f5[1][und])]; path=[e[und]/Q]
for b in range(100,1000,100):
    ff.append(cached('l5u',.5,own[und,100:b+100],S[und])); g=af.pooled(ff[0],ff[-1]); path.append(err(g,S[und])/Q)
P=np.array(path)
for i in np.argsort(P[0]): print(SUBJ[und[i]],P[:,i].round(2), 'unreg/Q',round(U[und[i],0]/Q,2))
print('drop from 100 to 1000 seeds, largest ratio', (P[0]/P[-1]).max())
E
../v/bin/python j4.py; date -u
```

```
81 [0.58 1.28 0.94 0.94 0.68 0.68 0.68 0.68 0.68 0.68] unreg/Q 0.43
7 [0.62 0.62 0.62 0.62 0.82 0.82 0.71 0.71 0.71 0.71] unreg/Q 0.35
70 [0.69 0.69 0.69 0.72 0.72 0.72 0.72 0.72 0.72 0.72] unreg/Q 0.47
72 [0.76 0.76 0.76 0.82 0.59 0.59 0.59 0.59 0.59 0.59] unreg/Q 0.26
43 [0.79 0.76 0.84 0.84 0.84 0.84 0.84 0.84 0.84 0.84] unreg/Q 0.31
21 [0.8  0.8  0.8  0.79 0.79 0.79 0.79 0.79 0.79 0.79] unreg/Q 0.37
4 [0.81 0.81 0.81 0.81 0.81 0.81 0.81 0.81 0.53 0.53] unreg/Q 0.4
105 [0.81 0.8  0.8  0.8  0.8  0.8  0.8  0.8  0.8  0.8 ] unreg/Q 0.54
42 [0.84 0.84 0.84 0.84 0.77 0.77 0.77 0.75 0.71 0.71] unreg/Q 0.48
64 [0.85 0.85 0.85 0.85 0.85 0.85 0.85 0.85 0.85 0.85] unreg/Q 0.32
23 [0.87 0.55 0.55 0.55 0.51 0.51 0.51 0.51 0.51 0.39] unreg/Q 0.18
74 [0.88 0.88 0.88 0.88 0.88 0.88 0.88 0.88 0.88 0.88] unreg/Q 0.31
77 [0.91 0.91 0.91 0.91 0.91 0.91 0.91 0.91 0.91 0.91] unreg/Q 0.73
25 [0.99 0.99 0.99 0.94 0.94 0.95 0.95 0.95 0.95 0.95] unreg/Q 0.61
62 [1.   0.91 0.91 0.91 0.91 0.91 0.91 0.91 0.91 0.91] unreg/Q 0.53
107 [1.01 1.01 1.01 1.01 1.01 1.01 1.01 1.01 1.01 1.01] unreg/Q 0.74
26 [1.04 1.03 1.03 1.03 1.03 1.03 1.03 1.03 1.03 1.03] unreg/Q 0.41
41 [1.04 1.04 1.04 0.75 0.75 0.75 0.6  0.6  0.6  0.6 ] unreg/Q 0.32
44 [1.05 1.05 1.05 1.05 1.05 1.05 1.05 1.05 1.05 1.05] unreg/Q 0.74
47 [1.08 1.08 1.08 1.08 1.08 1.08 1.02 1.02 1.02 1.02] unreg/Q 0.65
[... 40 more lines not kept]
```

**Agent**

No shortcut is safe there: subjects at twice the limit after 100 seeds still crossed it later. Before choosing what to cut, I'm checking how the workflow uses the executed copies.

**Agent calls Bash**

```bash
grep -n "entry.py\|executed\|reuse\|\.run\|timeout" .github/workflows/attempt.yml .github/workflows/*.yml | cut -c1-260 | sort -u | head -70; sed -n 735,800p tools/entry.py; grep -n "^STAMP\|^RUN_VERSION\|^HARNESS\|REUSE_DAYS" tools/entry.py
```

```
.github/workflows/check.yml:157:      # is explained), is reused: the same key and the same paths as there.
.github/workflows/check.yml:161:          rm -rf "executed/${{ matrix.entry }}"
.github/workflows/check.yml:162:          echo "hash=$(python tools/entry.py hash "entries/${{ matrix.entry }}")" >> "$GITHUB_OUTPUT"
.github/workflows/check.yml:164:      - name: The executed copies of a clean run of this entry as it is, if there was one
.github/workflows/check.yml:169:            executed/${{ matrix.entry }}
.github/workflows/check.yml:170:            !executed/${{ matrix.entry }}/.venv
.github/workflows/check.yml:172:          # With no run of the entry as it is, the newest clean run of it: `entry.py run` keeps its outputs only when
.github/workflows/check.yml:177:        run: python tools/entry.py run "entries/${{ matrix.entry }}" --max-minutes 120 --timeout 7200
.github/workflows/check.yml:179:      - name: Keep the executed copies for the next clean run of this entry
.github/workflows/check.yml:184:            executed/${{ matrix.entry }}
.github/workflows/check.yml:185:            !executed/${{ matrix.entry }}/.venv
.github/workflows/check.yml:188:      - name: Keep the executed notebooks
.github/workflows/check.yml:192:          name: executed-${{ matrix.entry }}
.github/workflows/check.yml:194:            executed/${{ matrix.entry }}/*.ipynb
.github/workflows/check.yml:195:            executed/${{ matrix.entry }}/result.json
.github/workflows/check.yml:198:    # Keep the executed notebooks of this run, rendered to HTML, on the
.github/workflows/check.yml:199:    # `executed` branch. Only for main: a pull request's code is not trusted
.github/workflows/check.yml:207:      group: executed-branch
.github/workflows/check.yml:219:          pattern: executed-*
.github/workflows/check.yml:225:          for dir in artifacts/executed-*/; do
[... 88 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/work && cat > textB.py <<'E'
HEAD='''# Hartoyo et al. (2020): best fits of the five example subjects

Second notebook of the entry. It tests the claims that rest on the five subjects of Fig 1 (34, 25, 66, 80 and 54): the best fits
(Fig 2), the posterior distributions (Fig 3), the sensitivity of the alpha rhythm (Fig 5) and the posterior of gamma_i in the
eyes-open data. The dataset, its checks and the claims on all 82 subjects are in `reproduce_hartoyo_2020.ipynb`, the choice of lambda in
`choice_of_lambda.ipynb`. The analysis is split so that each notebook runs in under an hour.

**Paper.** [doi:10.1371/journal.pcbi.1007662](https://doi.org/10.1371/journal.pcbi.1007662), version of record (PMC7217488) with S1
Appendix. **Dataset.** [PhysioNet eegmmidb 1.0.0](https://physionet.org/content/eegmmidb/1.0.0/), runs 1 and 2.

**Seeds.** The joint fits start from the seed of claim `fig4-pei-slope`, as the claims share them, and are repeated under that seed plus
1000, 2000, 3000 and 4000. Every seed has the paper's 1000 fits per subject, with the best 100 kept, and so has the variant with
the penalty of the authors' code. The outcome is the one under the claim's own seed.

| Claim | Data | Status |
|---|---|---|
| fig2-good-fits | dataset | tested |
| fig3-pei-distributions | dataset | tested |
| fig3-other-distributions | dataset | tested |
| fig5-pei-most-sensitive | dataset | tested |
| fig5-pee-reversed | dataset | tested |
| fig5-gamma-frequency | dataset | tested |
| gamma-i-identifiable-eyes-open | dataset | tested |'''
R2='''**Result: not reproduced, by a small margin.** Under the claim's own seed the regularized spectrum lies between the quantiles in 49% of
the bins pooled over the ten spectra, just under the half that the criterion asks for, and in more than half of the bins in six of the
ten. The outcome depends on the seed: the pooled share is 0.49, 0.50, 0.58, 0.64 and 0.53, and reading (a) holds for three of the five.
With the penalty of the authors' code it is 0.62 and reading (a) holds. No set of fits meets reading (b). The unregularized fits
follow the data closely (correlation 0.88 to 0.997).'''
R3='''**Result: not reproduced.** Under the claim's own seed the p_ei response does not rise at each step (0.000, 0.019, 0.033, 0.023, 0.034),
and p_ee has a larger mean size (0.025 against 0.022). The outcome depends on the seed: +1000 reproduces the claim, +4000 does in part, and
+2000 and +3000 do not. With the penalty of the authors' code, and in their deposited fits, both parts hold.'''
R3B='''**Result: not reproduced.** The other seven parameters all have smaller mean responses than p_ee, as the paper says, under every seed. But
p_ee is not smaller than p_ei under the claim's own seed (0.025 against 0.022) nor under three of the four others; seed +1000 reproduces the
claim by a hair (0.0232 against 0.0234). With the penalty of the authors' code the claim is met.'''
R5='''**Result: not reproduced under the claim's own seed, which is the exception.** In its best fit p_ei is second: the change in peak PSD is
-0.206 for p_ei and 0.227 for p_ee, and the band power gives the same order, so the claim fails under both readings. In the best fits of
the four other seeds, with the code's penalty and in the deposited best fit, p_ei is the largest under both readings and raising it lowers
alpha, as the paper says. Raising p_ei lowers alpha in all seven. The result depends on which of many near-equal fits is taken: among the
87 kept fits of the own seed that stay stable, p_ei is the largest in 34 and p_ee in 43.

A kept fit that has no stable fixed point after one of the perturbations is skipped. The paper and its code do not say what is done
then, so this is an assumption made here. It leaves out 13 of the 100 kept fits, and the lowest-cost fit of seed +1000. The best fit of the
own seed is stable, so the outcome does not rest on it.'''
R5B='''**Result: not reproduced.** In the best fit of the claim's own seed raising p_ee raises the alpha peak and lowering it lowers the peak, but
the effect is larger, not smaller, than that of p_ei (0.227 against 0.206 in peak PSD, 0.418 against 0.401 in band power). The outcome depends on
the seed: +1000 and +3000 meet the claim, and under +2000 and +4000 the sign is not reversed. The code's penalty and the deposited best
fit meet it, and so do 36% of the kept, stable fits.'''
R5C='''**Result: reproduced under the claim's own seed, but not firmly.** In its best fit gamma_e and gamma_i move the peak by 0.675 and 0.650 Hz
against 0.250 Hz for p_ei, and change the band power less. Of the four other seeds one reproduces the claim, one does in part and two do not, and
with the code's penalty it is not reproduced. The band power part holds throughout; it is the frequency part that fails, as p_ei moves the
peak as much in those fits. Of the 87 kept, stable fits, 54 meet the criterion for both rate constants and 23 for one.'''
RG='''**Result: partially reproduced.** Under reading (b), with eta fitted, gamma_i has the largest divergence of the 22 parameters in subject
25 (2.00) and a small one in subject 80 (0.35), as the paper says. Under reading (a), without eta, it is again the largest in subject 25 (1.62)
but larger still in subject 80 (1.85), where the model has to imitate a falling spectrum with no alpha peak. All five seeds agree.

The swarm is that of ref 33, an assumption. With the swarm of the 2020 code reading (a) passes for all five seeds, but only just: 1.61 to 1.62
in subject 25 against 1.47 to 1.57 in subject 80. A gap that small does not separate a sharply peaked posterior from one like the prior, so
these passes are not taken as support for the claim.'''
E
cat > textA.py <<'E'
A_SEEDS='''## The other seeds for the choice of lambda

The choice of lambda (claim `figd-optimal-lambda`) is tested in `choice_of_lambda.ipynb`. The fits made here at lambda 0.1 and 0 show how it
depends on the seed and on the number of fits.'''
CHEAD='''# Hartoyo et al. (2020): the choice of lambda

Third notebook of the entry. It tests claim `figd-optimal-lambda` under both readings of the number of seeds. The dataset, its checks and the
other claims are in `reproduce_hartoyo_2020.ipynb` and `best_fits_five_subjects.ipynb`. The analysis is split so that each notebook runs in
under an hour.

**Paper.** [doi:10.1371/journal.pcbi.1007662](https://doi.org/10.1371/journal.pcbi.1007662), version of record (PMC7217488) with S1
Appendix. **Dataset.** [PhysioNet eegmmidb 1.0.0](https://physionet.org/content/eegmmidb/1.0.0/), runs 1 and 2 of the 82 subjects.

**Seeds.** The fits start from the seed of claim `fig4-pei-slope`, which the claims on the joint fits share.

| Claim | Data | Status |
|---|---|---|
| figd-optimal-lambda | dataset | tested |'''
C_SCAN='''### Reading (a), 100 seeds

Only lambda 0.1 and 0.5, the two values on either side of the limit, have the 100 seeds of reading (a). Lambda 0.05 and 1 have 25 and the other
values 12. The unregularized limit comes from 200 seeds with the best 20 kept, the kept share of the paper.'''
C_B='''### Reading (b), 1000 seeds

More seeds can only lower the best cost, so the question is whether the median error at lambda 0.5 falls to the limit by 1000 seeds. The rule
needs only the side of the limit each subject is on, so two groups are left at 100 seeds: subjects whose lowest cost is already below the limit
(their error, a part of the cost, stays below it), and subjects whose best unregularized fit is above it (a penalty does not improve the
error). The rest are run to 1000 seeds. Lambda 0.1 passes with 100 seeds; `reproduce_hartoyo_2020.ipynb` shows its error with 600.'''
C_RES='''**Result: reproduced, under both readings.** (a) With 100 seeds the largest lambda whose median error is below the 84% quantile of the
unregularized errors (0.002262) is 0.1 (0.002229; 0.002686 at 0.5), and the error rises in an S shape from 0.0015 to 0.0066. (b) With 1000
seeds the median error at 0.5 falls to 0.002293, still above the limit, so the rule gives 0.1 again.

Reading (b) is close to a tie. The error at 0.5 is 1.4% above the limit, 40 of the 82 subjects are at or below the limit, and 12% of the resamples
pass, which would make the rule give 0.5 and the outcome partial under (b). With the quantile taken over the best fit per subject (0.002171) the
error at 0.1 (0.002229) is above the limit. With the code's penalty the rule also gives 0.1 on the code's scale.'''
def edit(i,*p): TXT[i]=sub(O[i],*p)
TXT={}
h=O[0]
a=h.index('**Seeds.**')
three='''**Notebooks.** The analysis is split so that each notebook runs in under an hour. This one holds the data checks, the claims on the
spectra, and those on the parameter responses of all 82 subjects. `best_fits_five_subjects.ipynb` holds the claims on the five example
subjects, and `choice_of_lambda.ipynb` the choice of lambda.

**Seeds.** All joint fits start from the seed of claim `fig4-pei-slope`, as the claims share them, and are repeated under that seed
plus 1000, 2000, 3000 and 4000. The draws of the slope use each claim's own seed.

**Size of the fits.** The paper made 1000 fits per subject and kept the best 100. For the 82 subjects the claim's own seed has 200 fits per
subject (best 20) and each other seed 100 (best 10); the five sets pooled have 600 (best 60). The kept share is 10% throughout. The five
example subjects have the full 1000 under every seed, in their own notebook.

'''
B_=['fig2-good-fits','fig3-pei-distributions','fig3-other-distributions','fig5-pei-most-sensitive','fig5-pee-reversed','fig5-gamma-frequency','gamma-i-identifiable-eyes-open']
def nbof(c): return 'best_fits_five_subjects' if c in B_ else 'choice_of_lambda' if c.startswith('figd') else 'reproduce_hartoyo_2020'
tab='| Claim | Data | Status | Notebook |\n|---|---|---|---|\n'
for l in h.splitlines():
    if l.startswith('| ') and l.endswith('tested |'): tab+=l+' `'+nbof(l.split('|')[1].strip())+'` |\n'
TXT[0]=h[:a]+three+tab+'\nNo claim is blocked.'
edit(7,('All four readings are computed. The fits\nuse the first of each.','All four combinations are computed, but only two\nare distinct: the 61st second is too short for another Welch window, so 60 s and the whole run give the same spectra. The fits use the\nfirst of each.'))
edit(26,('The engine gives the cost of the authors\' code.','''The engine gives the cost of the authors' code for all but a few of the 3000 random sets: one is classed differently, and the cost differs by
more than one part in a million in the number of sets printed above. At the 82 deposited best fits the two agree.'''),
 ('The next cell runs the fits. Each seed set of 100 fits per\nsubject keeps its best 10; the claim\'s own seed has 200 per subject (best 20), and 1000 (best 100) for the five example\nsubjects.',
  'The next cell runs the fits. Each seed set of 100 fits per\nsubject keeps its best 10; the claim\'s own seed has 200 per subject (best 20).'))
edit(43,('The five seeds give 0.089 to 0.116.','The five seeds give 0.089 to 0.116, and the 600 pooled fits 0.107.'),("The code's penalty gives 0.262 and the","The code's penalty gives 0.262, also partially reproduced, and the"))
TXT[46]='''**Result: not reproduced.** The slopes of tau_e, tau_i and eta are within 10% of the p_ei slope, but that of Gamma_e is -0.038, over the
limit of 0.011. It is within two errors of zero (error 0.033), so the variant on errors holds. All five seeds give the same outcome. The
limit is small because the p_ei slope is small here. With the penalty of the authors' code the limit is 0.026 and Gamma_e is -0.055, also not reproduced.

The label matters. The deposited fits fail this claim too under the printed labels (Gamma_e -0.063 against 0.058) and meet it when gamma_e takes
the place of Gamma_e. The fits made here fail it either way (gamma_e -0.021).'''
edit(49,('All five seeds give the same outcome.','All five seeds give the same outcome, and so does the penalty of the\nauthors\' code (slope -0.135).'))
edit(52,("With the code's penalty p_ei exceeds seven of eight.","With the code's penalty p_ei exceeds seven of eight, all but gamma_i, and two of the three slopes are within\ntolerance, so the claim is still not reproduced."))
edit(58,('With the labels of the code all nine match.','With the labels of the code all nine match, and the deposited fits\nbehave in the same way (seven of nine with the printed labels, nine with those of the code). So the outcome is partial only because of the labels.'))
edit(61,("The code's penalty gives 0.913 and the deposited fits 1.174.","The code's penalty gives 0.913, also partially reproduced, and the deposited fits 1.174."))
OUT={'fig5-pei-most-sensitive':'Not reproduced (seed sensitive)','fig5-pee-reversed':'Not reproduced (seed sensitive)'}
CP={'fig2-good-fits':'Reproduced (reading (a))','fig3-pei-distributions':'Reproduced','fig3-other-distributions':'Reproduced','fig4-pei-slope':'Partially reproduced',
'fig4-no-response':'Not reproduced','fig4-pee-weak-trend':'Partially reproduced','fig4-pei-dominant':'Not reproduced','figb-unregularized':'Reproduced','figc-manhattan-distance':'Partially reproduced',
'figd-optimal-lambda':'Reproduced','fig5-pei-most-sensitive':'Reproduced','fig5-pee-reversed':'Reproduced','fig5-gamma-frequency':'Not reproduced'}
s=O[77]; rows=[l for l in s.splitlines() if l.startswith('| ') and not l.startswith('| Claim')]
t='| Claim | Outcome | With the penalty of the authors\' code |\n|---|---|---|\n'
for l in rows:
    c,o=[x.strip() for x in l.strip('|').split('|')]
    t+=f"| {c} | {OUT.get(c,o)} | {CP.get(c,'no penalty involved')} |\n"
TXT[77]='## Summary\n\n'+t+'''
A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the
paper's method.

**The data.** The dataset gives the spectra the authors fitted, to rounding error, and every result on the spectra is reproduced.
The unregularized fits also agree with the deposited ones. The results on regularized fits are weaker than the paper's: p_ei still rises
with alpha blocking, with a slope of 0.11 in place of 0.58, and it does not stand apart from p_ee.

**Where the difference comes from.** Part of it is the penalty. The authors' code applies half the penalty of Eq 12, and with
the code's penalty the slope is 0.26 and six of the outcomes above change. The rest lies in the fits. The deposited regularized fits reach
higher costs than the published code finds here, and their state-distinct parameters are less spread.

**How firm the outcomes on the five example subjects are.** They rest on one best fit, or on the fits of five subjects, and differ between seeds even with
1000 fits each (`best_fits_five_subjects.ipynb`). For `fig5-pei-most-sensitive` the claim's own seed is the only one of five that does not
reproduce the paper.

**Differences from the paper's method.**
- Eq 12 is used as printed; the code's penalty is shown beside it.
- Fewer fits per subject for the 82 subjects (see the header), with the same 10% kept.
- The swarm is that of the 2020 code; that of ref 33 is a variant.
- Lambda is scanned with 100 seeds per subject at 0.1 and 0.5, 25 at 0.05 and 1, and 12 at the others; 0.5 is also run to 1000 seeds.
- In the Fig 5 claims, a fit with no stable fixed point after a perturbation is skipped, an assumption.

'''+s[s.index('**Found about the dataset.**'):]
E
python3 buildB.py && python3 buildAC.py && cat > prime2.py <<'E'
from dev import *
from base import S
o=af.fit_seeds(0,1000)
for l in (.05,.25): 
    f=fp(S,l,o[:,:25]); print(l,np.median(af.misfits((None,f[1][:,:1]),S)),flush=True)
E
../v/bin/python prime2.py
python3 - <<'E'
s=open('dev.py').read()
s=s.replace("            f=real(spec,lam,s,swarm); np","            if os.environ.get('SMOKE'):\n                f=real(spec,lam,s[:,:2],swarm); k=s.shape[1]//2+1; parts.append((np.tile(f[0],(1,k))[:,:s.shape[1]],np.tile(f[1],(1,k,1))[:,:s.shape[1]])); continue\n            f=real(spec,lam,s,swarm); np")
open('dev.py','w').write(s)
E
date -u; E=entries/hartoyo-2020; SMOKE=1 ../v/bin/python dev.py $E/choice_of_lambda.ipynb; date -u
```

```
0.05 0.0020821224007557104
0.25 0.0026687560769356137
Mon Dec 28 04:07:32 UTC 2026
==[1]
==[3]
eegmmidb 1.0.0: 164 runs of 82 subjects, rates {np.float64(160.0)}, units {'uV'}, lengths in s [60.0, 61.0]
spectra (82, 2, 73) each summing to 1.0 to 1.0
input 82x2x73_alpha_blocking_spectra.mat: sha256 cbaac6f27ce8ad49e041ed11647afaa14225b9a84d6493671b55f47f7d948fdb
largest difference from the deposited spectra: 2.5e-16 [0.3 min]
==[6]
scan done [1.7 min]
unregularized errors: median 0.001412, 84% quantile over all kept fits 0.002262; over the best fit per subject 0.002171
     lambda  fits per subject  median error  below quantile  below, best only
    0.00001                12      0.001780            True              True
    0.00005                12      0.001763            True              True
    0.00010                12      0.001816            True              True
    0.00050                12      0.001754            True              True
    0.00100                12      0.001855            True              True
    0.00500                12      0.001883            True              True
    0.01000                12      0.002006            True              True
[... 31 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/work && sed -i 's/and 12% of the resamples/and 11% of the resamples/' textA.py && sed -i 's/as p_ei moves the$/as p_ei moves the/; s/^peak as much in those fits\./peak as much or more in those fits./' textB.py && grep -n "as much or more" textB.py; python3 buildB.py; python3 buildAC.py; E=entries/hartoyo-2020; time SMOKE=1 ../v/bin/python dev.py $E/reproduce_hartoyo_2020.ipynb > outA.txt 2>&1; grep -n "==\[17\]\|==\[2[0-9]\]" outA.txt | head; python3 - <<'E'
s=open('outA.txt').read()
i=s.index('3000 uniform'); print(s[i:i+2600]); print(s[-1700:])
E
python3 - <<'E'
import json
n=json.load(open('entries/hartoyo-2020/reproduce_hartoyo_2020.ipynb'))
for i in (0,7,26,len(n['cells'])-3,len(n['cells'])-2): print(i,''.join(n['cells'][i]['source'])[:4500],'\n----')
E
```

```
51:peak as much or more in those fits. Of the 87 kept, stable fits, 54 meet the criterion for both rate constants and 23 for one.'''

real	2m57.741s
user	8m36.392s
sys	0m7.813s
67:==[22]
73:==[25]
87:==[27]
94:==[28]
3000 uniform parameter sets: no fixed point 133 , unstable 821 , valid 2046
sets the engine and the plain port of the code class differently: 1 ; largest relative difference of the cost 3.7e-02
the sets classed differently: plain port [0.06831056] , engine [1.e+18] (1e18 no fixed point, 1e17 unstable)
valid sets whose cost differs by more than 1e-6 of it: 2 of 2045
input 82x100x32_regularized_best_paramsets.mat: sha256 68f3796481f23482f6951a5e2940de5ea55701031aa140f24900dd3723da53ca
input 82x100x32_unregularized_best_paramsets.mat: sha256 b3eff7c0ef36bb35842aa8da01687c2920bd465b1676b7241cbb35f3b3de2a34

The authors' deposited fits, stored in order of cost. Share of neighbours in order when the cost is recomputed here:
  regularized, penalty of Eq 12 with lambda 0.025: 0.532
  regularized, penalty of Eq 12 with lambda 0.05: 1.000
  regularized, penalty of Eq 12 with lambda 0.1: 0.532
[... 185 more lines not kept]
```

**Agent**

Smoke tests pass for the two notebooks with new code. Next: put exact numbers in one sentence, update `entry.yaml` and the README, run the entry check, then start the first real run.

**Agent calls Bash**

```bash
cd $TMPDIR/work && python3 - <<'E'
s=open('textA.py').read()
a=s.index("'''The engine gives the cost of the authors' code for all but"); b=s.index("the two agree.'''",a)+len("the two agree.'''")
s=s[:a]+"""'''The engine gives the cost of the authors' code for all but a few of the 3000 random sets. One set is classed differently (the plain
port finds a stable solution and the engine no fixed point), and the cost differs by more than one part in a million in 2 of 2045 valid sets. At the
82 deposited best fits the two agree to 2.4e-08.'''"""+s[b:]
open('textA.py','w').write(s)
E
python3 buildAC.py; cd  && python3 - <<'E'
p='entries/hartoyo-2020/entry.yaml'; s=open(p).read()
a=s.index('- path: reproduce'); b=s.index('helpers:')
s=s[:a]+'''- path: reproduce_hartoyo_2020.ipynb
  title: Reproducing Hartoyo et al. (2020) from PhysioNet eegmmidb
  runtime_minutes: 54
- path: best_fits_five_subjects.ipynb
  title: Best fits of the five example subjects (Figs 2, 3 and 5)
  runtime_minutes: 33
- path: choice_of_lambda.ipynb
  title: The choice of the regularization parameter lambda
  runtime_minutes: 55
'''+s[b:]
open(p,'w').write(s)
p='entries/hartoyo-2020/README.md'; s=open(p).read()
def r(a,b):
    global s; assert s.count(a)==1,a; s=s.replace(a,b)
r('| fig5-pei-most-sensitive | Partially reproduced (seed sensitive) |','| fig5-pei-most-sensitive | Not reproduced (seed sensitive) |')
r('| fig5-pee-reversed | Partially reproduced (seed sensitive) |','| fig5-pee-reversed | Not reproduced (seed sensitive) |')
r('authors\' deposited fits give 0.58 by the same calculation.\n','''authors' deposited fits give 0.58 by the same calculation.

The outcomes marked seed sensitive rest on the best fits of one or five subjects and change between seeds even with the paper's 1000
fits. For `fig5-pei-most-sensitive` the claim's own seed is the only one of five that does not reproduce the paper. With the penalty of the
authors' code, half of the one Eq 12 states, six outcomes change; the notebooks' summary lists them.
''')
a=s.index('- `reproduce_hartoyo_2020.ipynb`')
s=s[:a]+'''- `reproduce_hartoyo_2020.ipynb`: the data checks, the claims on the spectra and on the parameter responses of the 82 subjects, and the
  summary of all claims. About 55 minutes on 4 CPUs, nearly all of it model fits.
- `best_fits_five_subjects.ipynb`: the claims on the five example subjects (Figs 2, 3 and 5) and on gamma_i in the eyes-open data. About
  35 minutes.
- `choice_of_lambda.ipynb`: the choice of the regularization parameter, with 100 and 1000 seeds. About 55 minutes.
- `alphafit.py`: loading the baseline runs, spectra, D_JS, the model and its fits, responses and slopes. Other notebooks can import
  it.
'''
open(p,'w').write(s)
p='attempts/hartoyo-2020-01.yaml'; s=open(p).read()
B=['fig2-good-fits','fig3-pei-distributions','fig3-other-distributions','fig5-pei-most-sensitive','fig5-pee-reversed','fig5-gamma-frequency','gamma-i-identifiable-eyes-open']
for c in B+['figd-optimal-lambda']:
    a=s.index(f'- claim: {c}\n'); b=s.index('notebook: ',a)
    s=s[:b]+'notebook: '+('choice_of_lambda' if 'figd' in c else 'best_fits_five_subjects')+s[b+len('notebook: reproduce_hartoyo_2020'):]
open(p,'w').write(s)
E
python tools/entry.py check entries/hartoyo-2020
cat > $TMPDIR/work/one.sh <<'E'
#!/bin/bash
# run one notebook of the entry through tools/entry.py, from a copy of the entry that lists only that notebook
cd 
X=$TMPDIR/one/$1/hartoyo-2020; rm -rf $X; mkdir -p $X; cp entries/hartoyo-2020/{alphafit.py,requirements.in,requirements.lock.txt} entries/hartoyo-2020/$1.ipynb $X/
$TMPDIR/v/bin/python - $1 $X <<'P'
import sys,yaml
e=yaml.safe_load(open('entries/hartoyo-2020/entry.yaml')); e['notebooks']=[n for n in e['notebooks'] if n['path']==sys.argv[1]+'.ipynb']; yaml.safe_dump(e,open(sys.argv[2]+'/entry.yaml','w'))
P
python tools/entry.py run $X --output-dir $TMPDIR/one/$1/out --max-minutes 75 --timeout 4500
E
chmod +x $TMPDIR/work/one.sh; date -u; $TMPDIR/work/one.sh best_fits_five_subjects; date -u
```

```
0 error(s)
Mon Dec 28 04:13:00 UTC 2026
Installed kernelspec registry-hartoyo-2020 in /tmp/claude-1001/one/best_fits_five_subjects/out/.venv/share/jupyter/kernels/registry-hartoyo-2020
pass  best_fits_five_subjects.ipynb  (2074 s)
Mon Dec 28 04:47:38 UTC 2026
```

**Agent calls Bash**

```bash
cd $TMPDIR/work && python3 - <<'E'
import json,os
T=os.environ['TMPDIR']
n=json.load(open(T+'/one/best_fits_five_subjects/out/best_fits_five_subjects.ipynb'))
o=''.join(''.join(x.get('text','')) for c in n['cells'] if c['cell_type']=='code' for x in c['outputs'])
import re
f=lambda s:[l for l in s.splitlines() if l.strip() and 'min]' not in l and not l.startswith('==[')]
a,b=f(o),f(open('outB.txt').read()); print(len(a),len(b),'differing lines:',[ (x,y) for x,y in zip(a,b) if x!=y][:5]); print([l for l in o.splitlines() if 'min]' in l])
E
mkdir -p code && cd code && B=https://raw.githubusercontent.com/cds-swinburne/Hartoyo-et-al-2020-DATA-n-CODE/49c4f5bdbeed7697ce507177e29ad7c86cba12a8; curl -s "https://api.github.com/repos/cds-swinburne/Hartoyo-et-al-2020-DATA-n-CODE/git/trees/49c4f5bdbeed7697ce507177e29ad7c86cba12a8?recursive=1" | grep '"path"' | grep -i "sensit\|forward\|CheckSol"; for p in $(curl -s "https://api.github.com/repos/cds-swinburne/Hartoyo-et-al-2020-DATA-n-CODE/git/trees/49c4f5bdbeed7697ce507177e29ad7c86cba12a8?recursive=1" | grep '"path"' | grep -i "ShowAlphaRhythm\|ForwardMap" | cut -d'"' -f4 | sed 's/ /%20/g'); do echo "=== $p"; curl -s "$B/$p" | cut -c1-200 | head -90; done
```

Result: the fetched text is not kept.

**Agent**

The executed output matches the development run line for line. One last look at `VerifySolution`, which that code calls.

**Agent calls Bash**

```bash
cd $TMPDIR/work/code; B=https://raw.githubusercontent.com/cds-swinburne/Hartoyo-et-al-2020-DATA-n-CODE/49c4f5bdbeed7697ce507177e29ad7c86cba12a8; curl -s "https://api.github.com/repos/cds-swinburne/Hartoyo-et-al-2020-DATA-n-CODE/git/trees/49c4f5bdbeed7697ce507177e29ad7c86cba12a8?recursive=1" | grep '"path"'; curl -s $B/VerifySolution.m | head -120; echo ======; curl -s $B/ShowAlphaRhythmSensitivityToParameters.m | sed -n '95,190p'
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/work && python3 - <<'E'
s=open('textB.py').read()
a=s.index('A kept fit that has no stable'); b=s.index("own seed is stable, so the outcome does not rest on it.'''",a)
s=s[:a]+'''A kept fit that has no stable fixed point after one of the perturbations is skipped. This is an assumption made here. The paper does not
mention the case, and the authors' code (ShowAlphaRhythmSensitivityToParameters.m, VerifySolution.m) uses only the lowest-cost fit and draws its
spectrum without acting on the stability test. The model is linearized about a stable fixed point, so a spectrum about an unstable one has no
meaning in it. The rule leaves out 13 of the 100 kept fits, and the lowest-cost fit of seed +1000. The best fit of the '''+s[b:]
open('textB.py','w').write(s)
E
python3 buildB.py; date -u; ./one.sh choice_of_lambda; date -u
```

**Agent calls Bash**

```bash
cat > $TMPDIR/work/record.py <<'E'
import yaml,re,datetime
p='attempts/hartoyo-2020-01.yaml'; d=yaml.safe_load(open(p))
O={o['claim']:o for o in d['outcomes']}
def setn(c,t): O[c]['notes']=' '.join(t.split())
def rep(c,a,b):
    assert a in O[c]['notes'],(c,a); O[c]['notes']=O[c]['notes'].replace(a,b)
five=['fig2-good-fits','fig3-pei-distributions','fig3-other-distributions','fig5-pei-most-sensitive','fig5-pee-reversed','fig5-gamma-frequency']
for c in O:
    if 'deviations' in O[c]: O[c]['deviations']=list(O[c]['deviations'])
for c in five:
    dv=O[c]['deviations']; assert dv[0].startswith("The claim's own seed has the paper's 1000"); dv.pop(0)
setn('fig2-good-fits','''The regularized best fit lies between the quantiles in 49% of the bins pooled over the ten spectra, and in more than half of
the bins in six of the ten, so neither reading holds, the pooled one by a small margin. Over the five seeds, 1000 fits each, the pooled share is
0.49, 0.50, 0.58, 0.64 and 0.53. Reading (a), which the criterion takes as the better supported, holds under seeds +2000, +3000 and +4000, and reading (b) under
none. With the code's penalty the pooled share is 0.62 and reading (a) holds. The unregularized fits correlate with the data at 0.88 to 0.997, so the
statement's part on good fits holds.''')
setn('fig3-pei-distributions','''Mean p_ei responses in order of D_JS 0.000, 0.019, 0.033, 0.023 and 0.034, not rising at each step. Mean size over the five
subjects 0.022 for p_ei and 0.025 for p_ee. Of the other seeds, 1000 fits each, +1000 reproduces the claim, +4000 does in part (the rise holds), and +2000 and +3000 do not.
The mean size of p_ei over the five seeds is 0.022, 0.023, 0.024, 0.020 and 0.021. With the code's penalty (0.048 for p_ei) and in the authors' deposited fits both parts hold.''')
setn('fig3-other-distributions','''All seven other parameters have a smaller mean absolute response than p_ee (0.025), under every seed, but p_ee is not smaller
than p_ei (0.022). The first comparison is required for a partial outcome too, as the criterion's "that" is read to cover both; if it covers the seven only, the outcome would be
partial. Over the five seeds, 1000 fits each, p_ee has 0.025, 0.023, 0.026, 0.027 and 0.023. Seed +1000 meets the claim by a hair (0.0232 for p_ee, 0.0234 for p_ei) and the
three others do not. With the code's penalty the claim is met (0.035 against 0.048).''')
rep('fig4-pei-slope','0.109, 0.089, 0.107, 0.116 and 0.102.','0.109, 0.089, 0.107, 0.116 and 0.102, and 0.107 from the 600 fits pooled.')
rep('fig4-pei-slope',"the code's penalty 0.262 +/- 0.061, with","the code's penalty 0.262 +/- 0.061 (the same outcome), with")
rep('fig4-no-response','with the same outcome. With the swarm',"with the same outcome. The deposited fits also fail the claim under the printed labels (Gamma_e -0.063 against a limit of 0.058) and meet it with those of the code. With the code's penalty Gamma_e is -0.055 against a limit of 0.026, not reproduced. With the swarm")
rep('fig4-pee-weak-trend',"With the code's penalty -0.135.","With the code's penalty -0.135 and the same outcome.")
rep('fig4-pei-dominant','all but gamma_i.','all but gamma_i, and two of the three expected slopes are within tolerance, so the claim is not reproduced either.')
rep('figb-slopes','with the labels of the code all nine match.','with the labels of the code all nine match, and the deposited fits behave in the same way. The outcome is partial only because of the labels, on which a reader is asked (questions/hartoyo-2020.yaml).')
rep('figc-manhattan-distance',"With the code's penalty 0.913,","With the code's penalty 0.913 (the same outcome),")
setn('figd-optimal-lambda','''Reading (a), 100 seeds. The 84% quantile of the unregularized errors is 0.002262; the median error is 0.002229 at lambda 0.1 and
0.002686 at 0.5, so the rule gives 0.1, and the error rises from 0.0015 at the smallest lambda to 0.0066 at the largest. The four other seeds also pass at 0.1
(errors 0.00202 to 0.00219). Reading (b), 1000 seeds. The median error at 0.5 falls to 0.002293, still 1.4% above the quantile, with 40 of the 82 subjects at or below it, so the
rule gives 0.1 again. This is close to a tie, as 0.5 passes in 11% of 2000 resamples of the seeds, which would make the rule give 0.5 and reading (b) partial. The quantile is the same with 600 unregularized fits
per subject (0.002263). With the quantile over the best fit per subject (0.002171) the error at 0.1 is above it. With the code's penalty the rule gives 0.1 on the code's scale.''')
dv=O['figd-optimal-lambda']['deviations']
O['figd-optimal-lambda']['deviations']=[
 "Reading (a) has 100 seeds per subject at lambda 0.1 and 0.5 only, the values on either side of the limit; 25 at 0.05 and 1, and 12 at the others, whose errors lie far from the limit.",
 "Reading (b) was run at lambda 0.5 only. Subjects whose side of the limit is settled after 100 seeds (25 of 82, by the lowest cost already below it or the best unregularized fit above it) were not run further. At 0.1 the error passes with 100 seeds and is 0.00196 with 600.",
 "The unregularized quantile comes from 200 seeds per subject (best 20).",
 "The four other seeds were run at lambda 0 and 0.1 only."]+dv[3:]
skip="A fit with no stable fixed point after one of the perturbations is skipped, an assumption made here. The paper does not mention the case, and the authors' code uses only the lowest-cost fit and does not act on its stability test. It leaves out 13 of the 100 kept fits and the lowest-cost fit of seed +1000; the best fit of the own seed is stable, so the outcome does not rest on it."
setn('fig5-pei-most-sensitive','''Raising p_ei lowers the alpha magnitude in every set of fits. In the lowest-cost fit p_ei is second in size, -0.206 against 0.227 for
p_ee in peak PSD and -0.40 against 0.42 in band power, so the claim fails under both readings. The own seed is the exception. Under the four other seeds, 1000 fits each, with
the code's penalty and in the deposited best fit, p_ei is largest under both readings and the claim is reproduced (peak PSD changes of -0.89, -0.05, -0.29 and -0.30 for seeds +1000 to +4000). Of the 100 kept fits 87 stay stable under all
perturbations; p_ei is largest in 34 of them and p_ee in 43.''')
setn('fig5-pee-reversed','''In the lowest-cost fit raising p_ee raises the alpha magnitude and lowering it lowers it, but the effect is larger, not smaller, than that of p_ei
(0.227 against 0.206 in peak PSD, 0.42 against 0.40 in band power). Of the other seeds, 1000 fits each, +1000 and +3000 meet the claim, and under +2000 and +4000 the sign is not reversed (-0.004 for both in peak PSD). The code's penalty and the deposited best fit
meet the claim. It is met by 36% of the kept, stable fits.''')
setn('fig5-gamma-frequency','''Change of the peak frequency between the two perturbations 0.675 Hz for gamma_e, 0.650 for gamma_i and 0.250 for p_ei; change of band power 0.28, 0.07
and 0.40. The other seeds, 1000 fits each, give partially reproduced (+1000), not reproduced (+2000), reproduced (+3000) and not reproduced (+4000), and the code's penalty not reproduced. The band power part holds in all of them; the frequency part
fails where p_ei moves the peak as much or more. Of the 87 kept, stable fits 54 meet the criterion for both rate constants, 23 for one and 10 for none.''')
for c in ('fig5-pei-most-sensitive','fig5-pee-reversed'):
    O[c]['outcome']='not_reproduced'
    O[c]['deviations']=[x for x in O[c]['deviations'] if not x.startswith(('The criterion names no partial','Under seed +4000'))]
for c in five[3:]: O[c]['deviations'].append(skip)
rep('gamma-i-identifiable-eyes-open','With the swarm of the 2020 code reading (a) also holds, narrowly (1.61 against 1.55), and the claim would be reproduced.',
 'With the swarm of the 2020 code reading (a) passes for all five seeds by a small margin (1.61 to 1.62 in subject 25 against 1.47 to 1.57 in subject 80), too small to be taken as support for the claim.')
# findings
F=d['findings']
assert F[6]['statement'].startswith('The number of seeds per lambda')
F[6]['statement']+=' Both give 0.1 here, but with 1000 the error at lambda 0.5 is only 1.4% above the limit.'
if len(F)==7: F.append(dict(kind='methods_unavailable',statement="Fig 5 rests on the best fit of subject 25, and neither the paper nor the code says what is done when a perturbed fit has no stable fixed point. The code computes the stability of the solution and does not act on it. Here such fits are skipped (13 of the 100 best). Question for the authors, how should they be treated."))
# round 1
rows={}
for l in open('transcripts/hartoyo-2020/verifier-1-report.md'):
    m=re.match(r'\| ([a-z0-9-]+) \| ([^|]+) \| (.+) \|$',l.strip())
    if m and m[1] in O: rows[m[1]]=(m[2],m[3])
assert set(rows)==set(O)
common="The code's penalty is now shown beside the outcome in the result, the notes and the summary table (point 1)."
N={
'link-spectra':'No change to the outcome. The notebook now says that the 60 s and whole-run readings are the same here, so two of the four are distinct (point 9), and lists how the engine and the plain port differ (point 10). At the 82 deposited best fits they agree to 2.4e-08.',
'fig1-djs-values':'No change.','fig1-degrees-of-blocking':'No change.','figa-variability':'No change.','djs-tracks-alpha-blocking':'No change.',
'fig2-good-fits':"No change to the outcome. The other four seeds and the code's penalty now have 1000 fits like the own seed (point 7). The pooled share is 0.49 to 0.64 over the seeds and passes reading (a) in three of five, and is 0.62 with the code's penalty. The outcome stays marked seed sensitive.",
'fig3-pei-distributions':"No change to the outcome. With 1000 fits for every seed and for the code's penalty (point 7), one other seed reproduces the claim, one does in part and two do not, and the code's penalty reproduces it in full, not in part.",
'fig3-other-distributions':"No change to the outcome. With 1000 fits for every seed (point 7) one other seed meets the criterion by a hair and three do not. "+common,
'fig4-pei-slope':'No change to the outcome. '+common+' The slope from the 600 pooled fits, 0.107, is given (point 6).',
'fig4-no-response':"No change to the outcome. "+common+" The result now says that the authors' deposited fits also fail under the printed labels (point 2).",
'fig4-pee-weak-trend':'No change to the outcome. '+common,
'fig4-pei-dominant':'No change to the outcome. '+common,
'figb-unregularized':'No change.',
'figb-slopes':'No change to the outcome. The result now says that it is partial only because of the labels, and the question whether the claims file should account for the exchange is put to a reader in questions/hartoyo-2020.yaml (point 2).',
'figc-manhattan-distance':'No change to the outcome. '+common,
'figd-optimal-lambda':'Reading (b) is now run with 1000 seeds at lambda 0.5 (point 3), in a notebook of its own. The median error there is 0.002293 against a quantile of 0.002262, so the rule gives 0.1 under both readings and the outcome stands. The notes say that this is close to a tie. The number of seeds at each lambda is now stated correctly (point 4).',
'fig5-pei-most-sensitive':"Changed from partially reproduced to not reproduced. The criterion defines no partial outcome and the claim fails under both of its readings. The four other seeds now have 1000 fits each (point 7), and all four reproduce the claim, as does the code's penalty, so the notes say that the own seed is the exception. The rule for unstable fits is stated as an assumption (point 8).",
'fig5-pee-reversed':'Changed from partially reproduced to not reproduced. The criterion defines no partial outcome and the claim fails under both of its readings. With 1000 fits for every seed (point 7) two other seeds meet it and in two the sign is not reversed. The rule for unstable fits is stated as an assumption (point 8).',
'fig5-gamma-frequency':"No change to the outcome, which stays marked seed sensitive. With 1000 fits for every seed (point 7) one other seed reproduces the claim, one does in part and two do not, and the code's penalty does not. The rule for unstable fits is stated as an assumption (point 8).",
'gamma-i-identifiable-eyes-open':'No change to the outcome. The 2020 swarm now has all five seeds (point 5). Reading (a) passes in each by 0.04 to 0.15, and the result says that this is too small to count as support.',
}
d['verifications']=[dict(date=datetime.date(2026,12,28),kind='agent',by='Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)',
 reviewed="Round 1. The first executed notebook with the conclusion cells and the summary removed, the helper module alphafit.py and the claims file, with the paper's full text. The verifier ran its own fits on the 82 deposited spectra and did not download the dataset or re-run the notebook. Its report is transcripts/hartoyo-2020/verifier-1-report.md.",
 results=[])]
for c in O:
    o,r=rows[c]; o=o.split(',')[0].strip()
    d['verifications'][0]['results'].append(dict(claim=c,agrees=not c in('fig5-pei-most-sensitive','fig5-pee-reversed'),outcome=o,reason=(r if not c.startswith('figd') else 'Reproduced, under reading (a) only. '+r),response=N[c]))
class Dm(yaml.SafeDumper):
    def increase_indent(self,flow=False,indentless=False): return super().increase_indent(flow,True)
    def ignore_aliases(self,x): return True
yaml.dump(d,open(p,'w'),Dumper=Dm,sort_keys=False,allow_unicode=True,width=105)
yaml.dump(dict(paper=d['paper'],questions=[dict(claim='figb-slopes',asked=datetime.date(2026,12,28),
 question="Should the expected values of the gamma and Gamma slopes keep the labels printed in S1 Appendix, Fig B, and in Fig 4, or be exchanged (gamma_e with Gamma_e, gamma_i with Gamma_i), and should the opening comment's list of places where the paper and its code disagree name the exchange? The claims file copies the printed labels correctly. The verifier of round 1 reports that it does so without noting that the labels appear to be exchanged in the paper. The same question bears on fig4-no-response and fig4-pei-dominant.",
 passage="S1 Appendix, Fig B, prints 0.0038 for gamma_e, 0.47 for gamma_i, 0.88 for Gamma_e and 0.49 for Gamma_i. Fig 4 prints -0.063 for gamma_e, 0.13 for gamma_i, 0.0095 for Gamma_e and 0.065 for Gamma_i, and its legend lists Gamma_e among the parameters with essentially zero response. In the code's README and RunPSOJointFitting.m the state-distinct parameters are in the order tau_e, tau_i, gamma_e, gamma_i, Gamma_e, Gamma_i, p_ee, p_ei, eta.",
 why="In the order of the code, the authors' deposited fits give 0.0096, 0.065, -0.063 and 0.128 for gamma_e, gamma_i, Gamma_e and Gamma_i in Fig 4, which are the printed numbers under the other symbol. With the labels exchanged figb-slopes would be reproduced (nine of nine slopes in place of seven). The outcomes of fig4-no-response and fig4-pei-dominant would not change.")]),
 open('questions/hartoyo-2020.yaml','w'),Dumper=Dm,sort_keys=False,allow_unicode=True,width=100)
E
cp attempts/hartoyo-2020-01.yaml $TMPDIR/work/record_before.yaml; $TMPDIR/v/bin/python $TMPDIR/work/record.py && python tools/entry.py check entries/hartoyo-2020; git diff --stat; grep -n $'\u2014\|rather' attempts/hartoyo-2020-01.yaml questions/hartoyo-2020.yaml entries/hartoyo-2020/README.md entries/hartoyo-2020/*.ipynb entries/hartoyo-2020/alphafit.py; date -u
```

```
Mon Dec 28 04:48:07 UTC 2026
Installed kernelspec registry-hartoyo-2020 in /tmp/claude-1001/one/choice_of_lambda/out/.venv/share/jupyter/kernels/registry-hartoyo-2020
pass  choice_of_lambda.ipynb  (3337 s)
Mon Dec 28 05:43:48 UTC 2026
Shell cwd was reset to
```

```
error: attempts/hartoyo-2020-01.yaml: not valid YAML: while scanning a simple key
  in "<unicode string>", line 27, column 1
could not find expected ':'
  in "<unicode string>", line 28, column 1
1 error(s)
 attempts/hartoyo-2020-01.yaml                     | 1102 ++++++++++++---------
 entries/hartoyo-2020/README.md                    |   14 +-
 entries/hartoyo-2020/alphafit.py                  |   16 +-
 entries/hartoyo-2020/entry.yaml                   |    8 +-
 entries/hartoyo-2020/reproduce_hartoyo_2020.ipynb |  980 +++++-------------
 5 files changed, 953 insertions(+), 1167 deletions(-)
Mon Dec 28 05:44:02 UTC 2026
```

**Agent**

The lambda notebook passed in 56 minutes. I'm fixing the YAML dump and comparing the lambda numbers with the text before starting the main notebook.

**Agent calls Bash**

```bash
sed -i '/def increase_indent/d' $TMPDIR/work/record.py && cp $TMPDIR/work/record_before.yaml attempts/hartoyo-2020-01.yaml && $TMPDIR/v/bin/python $TMPDIR/work/record.py && python tools/entry.py check entries/hartoyo-2020; grep -n $'\u2014\|rather' attempts/hartoyo-2020-01.yaml questions/hartoyo-2020.yaml entries/hartoyo-2020/README.md entries/hartoyo-2020/*.ipynb entries/hartoyo-2020/alphafit.py; $TMPDIR/v/bin/python - <<'E'
import json,os
n=json.load(open(os.environ['TMPDIR']+'/one/choice_of_lambda/out/choice_of_lambda.ipynb'))
for c in n['cells']:
    if c['cell_type']=='code':
        for x in c['outputs']: print(''.join(x.get('text','')),end='')
print(''.join(n['cells'][-1]['source']))
E
date -u
```

```
0 error(s)
eegmmidb 1.0.0: 164 runs of 82 subjects, rates {np.float64(160.0)}, units {'uV'}, lengths in s [60.0, 61.0]
spectra (82, 2, 73) each summing to 1.0 to 1.0
input 82x2x73_alpha_blocking_spectra.mat: sha256 cbaac6f27ce8ad49e041ed11647afaa14225b9a84d6493671b55f47f7d948fdb
largest difference from the deposited spectra: 2.5e-16 [0.2 min]
scan done [25.0 min]
unregularized errors: median 0.001412, 84% quantile over all kept fits 0.002262; over the best fit per subject 0.002171
     lambda  fits per subject  median error  below quantile  below, best only
    0.00001                12      0.001456            True              True
    0.00005                12      0.001438            True              True
    0.00010                12      0.001428            True              True
    0.00050                12      0.001402            True              True
    0.00100                12      0.001467            True              True
    0.00500                12      0.001612            True              True
    0.01000                12      0.001719            True              True
    0.05000                25      0.002082            True              True
    0.10000               100      0.002229            True             False
    0.50000               100      0.002686           False             False
    1.00000                25      0.003512           False             False
    5.00000                12      0.006066           False             False
[... 31 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; $TMPDIR/work/one.sh reproduce_hartoyo_2020; date -u
```

```
Mon Dec 28 05:44:26 UTC 2026
Installed kernelspec registry-hartoyo-2020 in /tmp/claude-1001/one/reproduce_hartoyo_2020/out/.venv/share/jupyter/kernels/registry-hartoyo-2020
pass  reproduce_hartoyo_2020.ipynb  (3158 s)
Mon Dec 28 06:37:07 UTC 2026
```

**Agent**

All three notebooks pass. I'm comparing the main notebook with the round-1 executed copy, confirming that executed and committed sources match, and putting the executed copies in place.

**Agent calls Bash**

```bash
python3 - <<'E'
import json,os,shutil,difflib
T=os.environ['TMPDIR']; E='entries/hartoyo-2020/'; X='executed/hartoyo-2020/'
out=lambda p:[l for c in json.load(open(p))['cells'] if c['cell_type']=='code' for x in c['outputs'] for l in ''.join(x.get('text','')).splitlines()]
old=set(l.strip() for l in out(X+'reproduce_hartoyo_2020.ipynb'))
new=out(T+'/one/reproduce_hartoyo_2020/out/reproduce_hartoyo_2020.ipynb')
print('LINES NOT IN THE ROUND-1 COPY'); [print(' ',l[:230]) for l in new if l.strip() and l.strip() not in old]
res=[]
for n in ('reproduce_hartoyo_2020','best_fits_five_subjects','choice_of_lambda'):
    a=json.load(open(E+n+'.ipynb'));p=f'{T}/one/{n}/out/{n}.ipynb'; b=json.load(open(p))
    s=lambda c:''.join(c['source'])
    assert len(a['cells'])==len(b['cells'])
    code=all(s(x)==s(y) for x,y in zip(a['cells'],b['cells']) if x['cell_type']=='code')
    md=[i for i,(x,y) in enumerate(zip(a['cells'],b['cells'])) if s(x)!=s(y)]
    print(n,'code identical',code,'; cells whose text differs',md)
    assert code
    for i in md: assert a['cells'][i]['cell_type']=='markdown'; b['cells'][i]['source']=a['cells'][i]['source']
    json.dump(b,open(X+n+'.ipynb','w'),indent=1,ensure_ascii=False)
    r=json.load(open(f'{T}/one/{n}/out/result.json')); res+=r['results']
json.dump({'entry':'hartoyo-2020','python':'3.13','results':res},open(X+'result.json','w'),indent=1); print(res)
E
ls -a executed/hartoyo-2020; cmp entries/hartoyo-2020/alphafit.py $TMPDIR/one/best_fits_five_subjects/hartoyo-2020/alphafit.py && echo helper same; git check-ignore executed; python tools/entry.py check entries/hartoyo-2020; python tools/entry.py handover entries/hartoyo-2020; git status --short | grep -v '^?? \.'; date -u
```

**Agent calls Bash**

```bash
$TMPDIR/v/bin/python - <<'E'
import yaml
d=yaml.safe_load(open('attempts/hartoyo-2020-01.yaml')); r=open('entries/hartoyo-2020/README.md').read()
W={'reproduced':'Reproduced','not_reproduced':'Not reproduced','partially_reproduced':'Partially reproduced'}
import json
nb=''.join(''.join(c['source']) for c in json.load(open('entries/hartoyo-2020/reproduce_hartoyo_2020.ipynb'))['cells'])
for o,v in zip(d['outcomes'],d['verifications'][0]['results']):
    l=f"| {o['claim']} | {W[o['outcome']]}"
    print(o['claim'],o['outcome'],o.get('seed_sensitive'),o.get('assumed'),o['notebook'],'| verifier',v['agrees'],v['outcome'],'| ok',l in r,l in nb, v['outcome']==o['outcome'])
print(d['verifications'][0]['results'][15]); print(d['findings'][-1])
E
git diff attempts/hartoyo-2020-01.yaml | grep '^-' | head -60 | cut -c1-160; ls tests | head; date -u
```

```
LINES NOT IN THE ROUND-1 COPY
  loaded 218 runs of eegmmidb 1.0.0, SHA-256 of each file as in SHA256SUMS.txt; 82 subjects of Fig A [0.3 min]
  the sets classed differently: plain port [0.06831056] , engine [1.e+18] (1e18 no fixed point, 1e17 unstable)
  valid sets whose cost differs by more than 1e-6 of it: 2 of 2045
  engine against the plain port at the deposited best fit of each of the 82 subjects: largest relative difference 2.4e-08
  Eq 12, lambda 0.1 fits: 49200 [33.4 min]
  unregularized fits: 49200 [44.2 min]
  code's penalty and ref 33 swarm done [51.2 min]
  Eq 12, own seed: fits that found no valid solution 0 of 16400; cost, median of kept 0.00324, of all 0.00501
  unregularized, own seed: fits that found no valid solution 0 of 16400; cost, median of kept 0.00144, of all 0.00220
  code's penalty: fits that found no valid solution 0 of 8200; cost, median of kept 0.00282, of all 0.00423
    unregularized:        below 100th 0.097, below 10th 0.0146 (n 8200)
    code's penalty:       below 100th 0.139, below 10th 0.0394 (n 8200)
  here, unregularized                  0.387            0.431
  here, code's penalty                 0.374            0.478
  range of the mean responses: -0.071 to 0.091
  seed own             slope 0.098 +/- 0.037, Spearman 0.56 -> partially reproduced
  own seed             slope 0.098 +/- 0.037, Spearman 0.56 -> partially reproduced
  five seeds pooled    slope 0.100 +/- 0.037, Spearman 0.57 -> partially reproduced
  code's penalty       slope 0.234 +/- 0.067, Spearman 0.47 -> partially reproduced
[... 89 more lines not kept]
```

```
link-spectra reproduced None None reproduce_hartoyo_2020.ipynb | verifier True reproduced | ok True True True
fig1-djs-values reproduced None None reproduce_hartoyo_2020.ipynb | verifier True reproduced | ok True True True
fig1-degrees-of-blocking reproduced None None reproduce_hartoyo_2020.ipynb | verifier True reproduced | ok True True True
figa-variability reproduced None None reproduce_hartoyo_2020.ipynb | verifier True reproduced | ok True True True
djs-tracks-alpha-blocking reproduced None None reproduce_hartoyo_2020.ipynb | verifier True reproduced | ok True True True
fig2-good-fits not_reproduced True None best_fits_five_subjects.ipynb | verifier True not_reproduced | ok True True True
fig3-pei-distributions not_reproduced True None best_fits_five_subjects.ipynb | verifier True not_reproduced | ok True True True
fig3-other-distributions not_reproduced True None best_fits_five_subjects.ipynb | verifier True not_reproduced | ok True True True
fig4-pei-slope partially_reproduced None None reproduce_hartoyo_2020.ipynb | verifier True partially_reproduced | ok True True True
fig4-no-response not_reproduced None None reproduce_hartoyo_2020.ipynb | verifier True not_reproduced | ok True True True
fig4-pee-weak-trend partially_reproduced None None reproduce_hartoyo_2020.ipynb | verifier True partially_reproduced | ok True True True
fig4-pei-dominant not_reproduced None None reproduce_hartoyo_2020.ipynb | verifier True not_reproduced | ok True True True
figb-unregularized reproduced None None reproduce_hartoyo_2020.ipynb | verifier True reproduced | ok True True True
figb-slopes partially_reproduced None None reproduce_hartoyo_2020.ipynb | verifier True partially_reproduced | ok True True True
figc-manhattan-distance partially_reproduced None None reproduce_hartoyo_2020.ipynb | verifier True partially_reproduced | ok True True True
figd-optimal-lambda reproduced None None choice_of_lambda.ipynb | verifier True reproduced | ok True True True
fig5-pei-most-sensitive no
[... 76 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
n=json.load(open('executed/hartoyo-2020/reproduce_hartoyo_2020.ipynb'))
import re
for i,c in enumerate(n['cells']):
    if i<26: continue
    if c['cell_type']=='markdown':
        s=''.join(c['source'])
        if '**Result' in s or i in(26,29,31): print(f'--[{i}] MD',s)
    else:
        t=''.join(''.join(x.get('text','')) for x in c['outputs']); 
        if i not in (29,): print(f'--[{i}] OUT',t[:3900])
E
```

```
--[26] MD The engine gives the cost of the authors' code for all but a few of the 3000 random sets. One set is classed differently (the plain
port finds a stable solution and the engine no fixed point), and the cost differs by more than one part in a million in 2 of 2045 valid sets. At the
82 deposited best fits the two agree to 2.4e-08. The deposited regularized fits are in exact order of cost only with lambda
0.05 in Eq 12, so the code's lambda of 0.1 is half the penalty Eq 12 states. The next cell runs the fits. Each seed set of 100 fits per
subject keeps its best 10; the claim's own seed has 200 per subject (best 20).
--[27] OUT Eq 12, lambda 0.1 fits: 49200 [33.4 min]
unregularized fits: 49200 [44.2 min]
code's penalty and ref 33 swarm done [51.2 min]
Eq 12, own seed: fits that found no valid solution 0 of 16400; cost, median of kept 0.00324, of all 0.00501
unregularized, own seed: fits that found no valid solution 0 of 16400; cost, median of kept 0.00144, of all 0.00220
code's penalty: fits that found no valid solution 0 of 8200; cost, median of kept 0.00282, of all 0.00423

--[28] OUT Share of this attempt's fits with a cost below that of the deposited fits. The deposited sets are the best 100 of 1000,
so fits by the same procedure fall below the 100th with probability 0.10 and below the 10th with probability 0.01.
  unregularized:        below 100th 0.097, below 10th 0.0146 (n 8200)
  code's penalty:       below 100th 0.139, below 10th 0.0394 (n 8200)

SD over a subject's kept fits, normalized units, mean over subjects (eyes-closed value for the state-distinct parameters):
                          9 state-distinct  14 state-common
deposited, unregularized             0.397            0.442
[... 177 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/work && cat >> textA.py <<'E'
def redo(i,*p): TXT[i]=sub(TXT.get(i,O[i]),*p)
redo(0,('The draws of the slope use each claim\'s own seed.','''The draws of the slope use each claim's own seed. The
seeds of the fits are drawn as one array of subjects by fits, 82 x 200 for the own seed in this notebook and 82 x 1000 in the two others, so the own-seed
fits here are other draws than those there, and than those of the first version of this notebook, which took the first 200 columns of the larger array.'''))
redo(43,('0.109 +/- 0.038, Spearman 0.49','0.098 +/- 0.037, Spearman 0.56'),('about a fifth of','about a sixth of'),('pooled fits 0.107','pooled fits 0.100'),('gives 0.262','gives 0.234'),('gives 0.049','gives 0.045'))
TXT[46]='''**Result: not reproduced.** The slopes of tau_e, tau_i and eta are within 10% of the p_ei slope, but that of Gamma_e is -0.040, over the
limit of 0.010. It is within two errors of zero (error 0.032), so the variant on errors holds. All five seeds give the same outcome. The
limit is small because the p_ei slope is small here. With the penalty of the authors' code Gamma_e is -0.014 against a limit of 0.023, and the claim is
reproduced; the swarm of ref 33 also meets it.

The label matters. The deposited fits fail this claim under the printed labels (Gamma_e -0.063 against 0.058) and meet it when gamma_e takes
the place of Gamma_e. The fits made here with the claim's own seed fail it either way (gamma_e -0.011 against 0.0098), and with the code's penalty they fail it with the
labels of the code (gamma_e -0.027).'''
redo(49,('(-0.108 +/- 0.032)','(-0.101 +/- 0.031)'),('is -0.51 in the lower half and -0.07 in the upper half. The trend is weaker than\nthat of p_ei only by a hair (Spearman -0.48 against 0.49).',
 'is -0.53 in the lower half and -0.14 in the upper half. Reading (b)\ndoes not, as the slope is no smaller in size than that of p_ei (0.101 against 0.098). The trend is weaker than that of p_ei (Spearman -0.41 against 0.56).'),('(slope -0.135)','(slope -0.142)'))
redo(52,('Gamma_e (-0.038) and p_ee (-0.108)','Gamma_e (-0.040) and p_ee (-0.101)'),('p_ei exceeds seven of eight, all but gamma_i, and','p_ei exceeds six of eight, all but gamma_i and p_ee, and'))
redo(55,('are 0.34 to 0.82 in normalized units, with it 0.001\nor less','are 0.35 to 0.86 in normalized units, with it 0.003\nor less'))
redo(61,('(Spearman 0.93), with a slope of 0.553 +/- 0.037','(Spearman 0.91), with a slope of 0.538 +/- 0.033'),('0.523 to 0.553','0.523 to 0.549'),('gives 0.913','gives 0.910'))
redo(77,('| fig4-no-response | Not reproduced | Not reproduced |','| fig4-no-response | Not reproduced | Reproduced |'),('with a slope of 0.11 in place','with a slope of 0.10 in place'),('slope is 0.26 and six of','slope is 0.23 and seven of'))
E
python3 buildAC.py && cd  && python3 - <<'E'
import json
for f in ('reproduce_hartoyo_2020','choice_of_lambda'):
    a=json.load(open(f'entries/hartoyo-2020/{f}.ipynb')); p=f'executed/hartoyo-2020/{f}.ipynb'; b=json.load(open(p)); ch=[]
    assert len(a['cells'])==len(b['cells'])
    for i,(x,y) in enumerate(zip(a['cells'],b['cells'])):
        if ''.join(x['source'])!=''.join(y['source']): assert x['cell_type']=='markdown'; y['source']=x['source']; ch.append(i)
    json.dump(b,open(p,'w'),indent=1,ensure_ascii=False); print(f,'markdown updated in cells',ch)
p='entries/hartoyo-2020/README.md'; s=open(p).read()
for a,b in (('alpha blocking of 0.11, and 0.26 with','alpha blocking of 0.10, and 0.23 with'),('six outcomes change','seven outcomes change')):
    assert a in s,a; s=s.replace(a,b)
open(p,'w').write(s)
E
cat > $TMPDIR/work/record2.py <<'E'
import yaml
exec(open(__import__('os').environ['TMPDIR']+'/work/record.py').read().split('\nclass Dm')[0])
same='The outcome is the same. '
setn('fig4-pei-slope','''Slope 0.098 +/- 0.037, Spearman 0.56 (p = 5.1e-08). The increase holds under both readings; the slope is about a sixth of the paper's. Over the five seeds 0.098, 0.089,
0.107, 0.116 and 0.102, and 0.100 from the 600 fits pooled. With the code's penalty 0.234 +/- 0.067 (the same outcome), with the swarm of ref 33 0.045 +/- 0.020. The authors' deposited fits give 0.579 +/- 0.078
by the same calculation, so the difference lies in the regularized fits.'''); O['fig4-pei-slope']['measured']=0.098
setn('fig4-no-response','''Slopes of tau_e 0.0009, tau_i -0.0026, eta -0.0004 and Gamma_e -0.040, against a limit of 0.0098 (10% of the p_ei slope). Gamma_e is over the limit under all five seeds (-0.040 to -0.065).
All four slopes are within two errors of zero. The limit is small because the p_ei slope is small. With the labels of the authors' code gamma_e takes the place of Gamma_e (-0.011), with the same outcome. The deposited fits also
fail the claim under the printed labels (Gamma_e -0.063 against a limit of 0.058) and meet it with those of the code. With the code's penalty (Gamma_e -0.014 against 0.023) and with the swarm of ref 33 the four slopes are within the limit.''')
setn('fig4-pee-weak-trend','''Slope -0.101 +/- 0.031, outside the tolerance. Reading (a) holds (Spearman -0.53 in the lower half of D_JS, -0.14 in the upper); reading (b) does not (0.101 against 0.098 for p_ei). The trend is weaker than that of p_ei
(-0.41 against 0.56). Over the five seeds the slope is -0.101, -0.081, -0.092, -0.100 and -0.087, with the same outcome. With the code's penalty -0.142 and the same outcome.'''); O['fig4-pee-weak-trend']['measured']=-0.101
setn('fig4-pei-dominant','''The p_ei slope (0.098) exceeds five of the other eight by more than the two errors added, not gamma_i (0.071), Gamma_e (-0.040) and p_ee (-0.101). None of the three expected slopes is within tolerance (two of three with the labels of the
authors' code). The other seeds give 4, 5, 6 and 5 of eight and the same outcome. With the code's penalty p_ei exceeds six of eight, all but gamma_i and p_ee, and two of the three expected slopes are within tolerance, so the claim is not reproduced either.'''); O['fig4-pei-dominant']['measured']=[-0.011,0.071,0.008]
setn('figb-unregularized','''For all nine parameters the median interquartile range and the slope error are larger without regularization, under all five seeds and with the code's penalty. Interquartile ranges 0.35 to 0.86 without and at most 0.003 with
regularization. Spearman correlations with D_JS without regularization -0.36 to 0.41.''')
O['figb-slopes']['measured']=[-1.322,-0.639,0.928,0.567,-0.175,0.468,-1.074,1.603,2.353]
rep('figb-slopes','gamma_e (0.78, paper','gamma_e (0.93, paper'); rep('figb-slopes','Gamma_e (-0.13, paper','Gamma_e (-0.18, paper'); rep('figb-slopes','from -1.29 to -1.09 for tau_e, 1.61 to 1.95 for p_ei and 2.08 to 2.32 for eta','from -1.32 to -1.09 for tau_e, 1.60 to 1.95 for p_ei and 2.08 to 2.35 for eta')
setn('figc-manhattan-distance','''Slope 0.538 +/- 0.033, Spearman 0.91; the increase holds under both readings and the slope is outside tolerance. Over the five seeds 0.538, 0.523, 0.527, 0.549 and 0.523. With the code's penalty 0.910 (the same outcome), from the deposited
fits 1.174.'''); O['figc-manhattan-distance']['measured']=0.538
rep('figd-optimal-lambda','(0.002263)','(0.002268)')
F[4]['statement']=F[4]['statement'].replace('13.2%','13.9%').replace('3.4% a lower','3.9% a lower').replace('9.7% and 1.6%','9.7% and 1.5%').replace('(SD 0.25 against 0.38)','(SD 0.25 against 0.37)').replace('0.26 from fits by the code','0.23 from fits by the code')
for x in ('13.9%','3.9%','1.5%','0.37)','0.23 from'): assert x in F[4]['statement'],x
D2="The own-seed fits for the 82 subjects start from an 82 by 200 array of seeds. Those of the other two notebooks, and of round 1, come from an 82 by 1000 array, so the draws differ though the claim's seed is the same."
six=['fig4-pei-slope','fig4-no-response','fig4-pee-weak-trend','fig4-pei-dominant','figb-unregularized','figb-slopes','figc-manhattan-distance']
for c in six: O[c]['deviations'].append(D2)
ch=" The seeds of the own-seed fits are now drawn as an 82 by 200 array, an unplanned effect of moving the draw into the helper, so the numbers differ from those the verifier saw "
extra={'fig4-pei-slope':"(slope 0.098, was 0.109; code's penalty 0.234, was 0.262). The outcome is the same.",
'fig4-no-response':"(Gamma_e -0.040, was -0.038). The outcome is the same, but with the code's penalty the claim is now reproduced (Gamma_e -0.014), where the first run gave not reproduced (-0.055).",
'fig4-pee-weak-trend':"(slope -0.101, was -0.108). Reading (b), which held by a hair, now fails by a hair. Reading (a) and the outcome are the same.",
'fig4-pei-dominant':"(p_ei 0.098, was 0.109, still 5 of 8; code's penalty 6 of 8, was 7). The outcome is the same.",
'figb-unregularized':"(interquartile ranges 0.35 to 0.86, was 0.34 to 0.82). The outcome is the same.",
'figb-slopes':"(still 7 of 9, and 9 of 9 with the labels exchanged). The outcome is the same.",
'figc-manhattan-distance':"(slope 0.538, was 0.553). The outcome is the same."}
for r in d['verifications'][0]['results']:
    if r['claim'] in extra: r['response']+=ch+extra[r['claim']]
    if r['claim']=='fig4-pei-slope': r['response']=r['response'].replace('pooled fits, 0.107,','pooled fits, 0.100,')
class Dm(yaml.SafeDumper):
    def ignore_aliases(self,x): return True
yaml.dump(d,open(p,'w'),Dumper=Dm,sort_keys=False,allow_unicode=True,width=105)
E
cp $TMPDIR/work/record_before.yaml attempts/hartoyo-2020-01.yaml; $TMPDIR/v/bin/python $TMPDIR/work/record2.py && python tools/entry.py check entries/hartoyo-2020; python tools/entry.py handover entries/hartoyo-2020
grep -n "0\.109\|0\.262\|0\.553\|0\.913\|-0\.108\|0\.049" attempts/hartoyo-2020-01.yaml entries/hartoyo-2020/README.md entries/hartoyo-2020/*.ipynb | cut -c1-220; grep -n $'\u2014\|rather' attempts/hartoyo-2020-01.yaml questions/hartoyo-2020.yaml entries/hartoyo-2020/{README.md,*.ipynb,alphafit.py}; ls -la executed/hartoyo-2020/.clean-run.json; date -u
```

```
reproduce_hartoyo_2020 markdown updated in cells [0, 34, 37, 40, 43, 46, 52, 55]
choice_of_lambda markdown updated in cells []
0 error(s)
wrote executed/hartoyo-2020/handover
attempts/hartoyo-2020-01.yaml:556:    reason: 'Cell 34: slope 0.109 ± 0.038 against 0.58 ± 0.077, Spearman 0.49. The increase holds under both
attempts/hartoyo-2020-01.yaml:557:      readings, but the size is about five times too small. It is 0.262 with the code''s penalty.'
attempts/hartoyo-2020-01.yaml:561:      draw into the helper, so the numbers differ from those the verifier saw (slope 0.098, was 0.109; code's
attempts/hartoyo-2020-01.yaml:562:      penalty 0.234, was 0.262). The outcome is the same.
attempts/hartoyo-2020-01.yaml:577:    reason: 'Cell 38: slope -0.108 ± 0.032 is outside tolerance but negative by more than its error, and (a)
attempts/hartoyo-2020-01.yaml:582:      saw (slope -0.101, was -0.108). Reading (b), which held by a hair, now fails by a hair. Reading (a) and
attempts/hartoyo-2020-01.yaml:587:    reason: 'Cell 40: p_ei exceeds only 5 of 8 parameters by the margin, and p_ee is equal in size (-0.108
attempts/hartoyo-2020-01.yaml:588:      against 0.109). Dominance fails for every seed, the pooled fits and the code''s penalty.'
attempts/hartoyo-2020-01.yaml:592:      saw (p_ei 0.098, was 0.109, still 5 of 8; code's penalty 6 of 8, was 7). The outcome is the same.
attempts/hartoyo-2020-01.yaml:614:    reason: 'Cell 46: slope 0.553 ± 0.037 against 1.2 ± 0.09, Spearman 0.93.'
attempts/hartoyo-2020-01.yaml:618:      saw (slope 0.538, was 0.553). The outcome is the same.
-rw-r--r-- 1 runner runner 319 Dec 28 01:33 executed/hartoyo-2020/.clean-run.json
Mon Dec 28 06:40:03 UTC 2026
```

**Agent**

The revision is finished and `entry.py check` gives 0 errors. Two fig5 outcomes changed, but I did not run `entry.py all` as you asked, and a mistake of mine moved some numbers in the main notebook. Both need round 2's attention.

## Outcomes changed
`fig5-pei-most-sensitive` and `fig5-pee-reversed` go from partially reproduced to **not reproduced**, as the verifier judged. Their criteria define no partial outcome, and both fail under every reading. The verifier agreed with the other 18, which stand.

## Added or corrected
- **Choice of lambda (point 3):** with 1000 seeds at lambda 0.5, the median error is 0.002293 against a limit of 0.002262. The rule therefore gives 0.1 under both readings. It is close: 11% of resamples would pass 0.5.
- **Equal seed comparisons (point 7):** all five seeds and the code's penalty now have 1000 fits for the five example subjects. For `fig5-pei-most-sensitive`, the claim's own seed is the only one of five that fails, and the notes say so.
- **Code's penalty (point 1):** it is now shown beside every regularized claim. Under it, seven outcomes would differ.
- **`gamma_i` (point 5):** the 2020 swarm now has all five seeds. It passes each time by a small margin, which I don't count as support.
- **Smaller points (2, 4, 6, 8, 9, 10):** text and outputs are corrected. Skipping unstable fits is now stated as an assumption, with a new finding asking the authors about it.
- **Exchanged labels (point 2):** I put a question to a reader in `questions/hartoyo-2020.yaml`. The claims file does copy the printed labels correctly.

## For round 2 to check
- **Seed draws changed by mistake:** in the main notebook I drew the own-seed starting values from a differently shaped array. The `p_ei` slope is now 0.098 (was 0.109), or 0.234 with the code's penalty (was 0.262). No recorded outcome changed, but with the code's penalty `fig4-no-response` now passes. There was no time to rerun it with the old draws; the record gives old and new values.
- **`entry.py all` not run:** this runner is slower, so I split the entry into three notebooks. Together they take about 143 minutes, over the 120-minute limit for one command. I ran each through `entry.py run` from a temporary copy; they passed in 53, 35 and 56 minutes. There is no valid clean-run stamp, so the next run will execute everything.
- **Text edited after the runs:** I changed explanatory text in two notebooks and copied it into the executed versions. The code is identical.

## Not done
- **1000 fits for all 82 subjects:** too long for the time limit. They keep 200 for the own seed and 100 for each other seed.
- **Lambda 0.1 at 1000 seeds:** not run, because it already passes with 100 seeds and with 600.

## End of run

50 turns, 248 minutes, $4.68 at API prices, result: success.
