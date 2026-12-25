# itti-2006 · author-revise-2 · run 51705319652

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls . entries/itti-2006 transcripts/itti-2006 paper questions; cat transcripts/itti-2006/verifier-2-report.md; wc docs/protocol.md entries/itti-2006/*
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b4346778-cb33-4f95-b779-24330bc4dcbc/tool-results/b49kx3p43.txt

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
Fri Dec 25 02:09:40 UTC 2026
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
[... 471 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 38,330p docs/protocol.md
```

```
and the datasets it is tested on are listed in `papers/datasets/<paper>.yaml`
([paper-first.md](paper-first.md)). A dataset's folder name is its identifier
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
[... 273 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 331,600p docs/protocol.md
```

```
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
     (`claim`, `question`, the passage of the paper, and why the misreading
[... 250 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 601,819p docs/protocol.md
```

```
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
  shown with the problems.
[... 199 more lines not kept]
```

**Agent calls Bash**

```bash
git status --short; ls -R attempts/itti-2006* executed/itti-2006* claims/itti-2006* 2>/dev/null | head -30; cat entries/itti-2006/README.md entries/itti-2006/entry.yaml; cat questions/itti-2006.yaml; cat transcripts/itti-2006/author-revise-1-report.md
```

```
M tools/api_schemas/common.schema.json
 M tools/build_site.py
 M tools/site_assets/app.css
?? .bash_profile
?? .bashrc
?? .gitconfig
?? .idea
?? .mcp.json
?? .profile
?? .ripgreprc
?? .vscode
?? .zprofile
?? .zshrc
?? scripts
attempts/itti-2006-01.yaml
claims/itti-2006.yaml

executed/itti-2006:
readings_itti_2006.ipynb
reproduce_itti_2006.ipynb
[... 128 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/itti-2006.yaml
```

```
<persisted-output>
Output too large (41.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b4346778-cb33-4f95-b779-24330bc4dcbc/tool-results/bd643vt18.txt

Preview (first 2KB):
# Claims for Itti (2006), Visual Cognition 14(4-8):959-984, on CRCNS eye-1.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-22,
# protocol as stated in docs/protocol.md. The writer did not look at the dataset's data or files;
# only its description on crcns.org (paper/eye-1.data-description.txt) was read.
#
# Text read: the version of record, as a text extraction of the publisher's PDF (PyMuPDF). The
# extraction garbles "<" (as "B/"), ">=" (as "]/"), minus, degree and multiplication signs, so
# Tables 1 and 2 and Figures 1, 3, 4 and 5 were read from the rendered PDF pages. The paper has
# and cites no supplement.
#
# Code read: none. The paper links no code. It describes the model in outline and refers to Itti
# et al. (1998, 2003), Itti & Koch (2000, 2001a, 2001b) for the implementation; those papers were
# not supplied and were not read.
#
# Data the paper used (Methods, Human eye movement experiments).
# - A subset of a larger set of 50 clips and eight subjects, each watching some of the clips, with
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/itti-2006-01.yaml
```

```
<persisted-output>
Output too large (65.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b4346778-cb33-4f95-b779-24330bc4dcbc/tool-results/bxyxcijss.txt

Preview (first 2KB):
schema_version: 3
id: itti-2006-01
datasets:
- archive: crcns
  id: eye-1
  version: unversioned
  doi: 10.6080/K0TD9V7F
  relation: primary
paper: doi:10.1080/13506280500195672
date: 2026-12-22
entry: itti-2006
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 32 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dump.py <<'E'
import json,sys
nb=json.load(open(sys.argv[1])); a=int(sys.argv[2]);b=int(sys.argv[3])
for i,c in enumerate(nb['cells'][a:b],a):
    print(f"\n##### [{i}] {c['cell_type']} {c['metadata'].get('tags','')}"); print(''.join(c['source']))
    for o in c.get('outputs',[]):
        t=''.join(o.get('text',[])) or ''.join(o.get('data',{}).get('text/plain',[]))
        print('--- OUT'); print(t[:6000])
E
python3 $TMPDIR/dump.py executed/itti-2006/reproduce_itti_2006.ipynb 0 27
```

```
<persisted-output>
Output too large (38.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b4346778-cb33-4f95-b779-24330bc4dcbc/tool-results/biojdexwl.txt

Preview (first 2KB):
##### [0] markdown 
# Reproducing Itti (2006) from CRCNS eye-1

**Paper.** Itti L (2006). Quantitative modelling of perceptual salience at human eye position. *Visual
Cognition* 14(4-8):959-984. [doi:10.1080/13506280500195672](https://doi.org/10.1080/13506280500195672). The
claims file was written from the version of record, and this attempt read the same text.

**Data set.** [CRCNS eye-1](https://crcns.org/data-sets/eye/eye-1), doi:10.6080/K0TD9V7F. The archive gives
no versions, so it is pinned as `unversioned`; there is no other version to compare with. The MD5 sums of the
four archives, from the bucket's own list, are printed in the data check.

**What it holds for this paper.** The 50 clips and all 235 eye traces of the experiment. It does not say which
15 clips and 45 traces the paper used.

**Outside inputs.** (1) The author's copy of the paper, archived by the Wayback Machine, embeds the photograph
of Figure 3 at its full 2048 x 1400 pixels. The third model variant (S.F) needs it. The file is checked against
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/dump.py executed/itti-2006/reproduce_itti_2006.ipynb 27 60
```

```
<persisted-output>
Output too large (43.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b4346778-cb33-4f95-b779-24330bc4dcbc/tool-results/bgn9swymm.txt

Preview (first 2KB):
##### [27] markdown 
## Claims on the salience scores

##### [28] markdown 
### table1-nsnf-salience

> With the raw video clips as input (no shifting, no foveation), observers gaze at locations with model-predicted salience above average, with a score of 87.51% against 99.97% for random locations.

Source: Results, paragraph on the first model variant; Table 1, NS.NF, row Salience.

##### [29] code ['claim:table1-nsnf-salience']
v, claim = "NS.NF", "table1-nsnf-salience"
f = lambda s: f"human {s[v]['human'][0]:.2f}, random {s[v]['random'][0]:.2f}, human below random in {t_(s[v]['test'][0])}"
print("paper: human {}".format(paper[v][0]))
by_seed(claim, f, "own")
print()
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/dump.py executed/itti-2006/reproduce_itti_2006.ipynb 60 100
```

**Agent calls Bash**

```bash
python3 $TMPDIR/dump.py executed/itti-2006/readings_itti_2006.ipynb 0 100; cat executed/itti-2006/result.json | head -c 2500
```

```
<persisted-output>
Output too large (34.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b4346778-cb33-4f95-b779-24330bc4dcbc/tool-results/bvffhi74w.txt

Preview (first 2KB):
##### [60] code ['claim:salience-better-than-each-feature']
claim = "salience-better-than-each-feature"
f = M.NUMBERS[claim]
readings(claim, f)

q = {o: [np.mean([x for k, x in M.per_trace(main, traces, "NS.NF", column=c).items() if k[1] == o]) for c in S.MAIN] for o in four}
print("\nby observer, salience and best feature:", {o: (round(float(x[0]), 1), round(float(min(x[1:])), 1)) for o, x in q.items()})
--- OUT
main: A, R, half diagonal, frame refresh             reproduced             salience 83.24, best feature 93.02; margin in NS.F and S.F +8.90, +18.99
[valid] b: blinks left out                           reproduced             salience 83.02, best feature 92.85; margin in NS.F and S.F +8.78, +18.69
[border] b: gaze in the border left out              reproduced             salience 82.47, best feature 92.77; margin in NS.F and S.F +9.57, +18.92
[feature maps] b: features integrated                reproduced             salience 83.24, best feature 86.87; margin in NS.F and S.F +0.97, -4.39
[implementation] M: 12 features, equal weight        reproduced             salience 80.92, best feature 91.98; margin in NS.F and S.F +10.41, +19.91
[implementation] T: competition across categories    reproduced             salience 85.72, best feature 93.02; margin in NS.F and S.F +5.91, +15.00
[clips] a: selection B                               reproduced             salience 84.23, best feature 92.94; margin in NS.F and S.F +7.52, +17.79
[clips] b, in part: 31 clips, 93 traces              reproduced             salience 86.68, best feature 94.45; margin in NS.F and S.F +7.31, +18.72
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/itti-2006/measures.py; sed -n 1,140p entries/itti-2006/salience.py
```

```
##### [0] markdown 
# Itti (2006): readings of the foveation, the refresh, the onset and the photograph

The second notebook of this entry. `reproduce_itti_2006.ipynb` tests the claims under the main setting: the coarsest level of
the foveation is reached at half the diagonal of the input (400 pixels in NS.F, 640 in S.F), the input follows the eye once per video frame, and the photograph is used
at its printed brightness. This notebook repeats the criteria with those choices changed, and with the clip starting at another sample of the trace. It uses the same data (CRCNS eye-1,
`unversioned`, doi:10.6080/K0TD9V7F), the same selection A of clips, and for each claim the same random locations.

No outcome is decided here. The tables show how far each outcome depends on the choice.

##### [1] code ['sanity']
import collections
import time

import numpy as np

import measures as M
import salience as S

started = time.time()
[... 254 more lines not kept]
```

```
"""Statistics of the scores from salience.py, following the criteria of claims/itti-2006.yaml.

A set of scores is {(variant, clip, observer): result of salience.score_clip}. Status codes of the traces
(data set's README): 0 fixation, 1 saccade, 2 and 3 the same during a blink, 4 smooth pursuit, 5 loss of
tracking. The tests are those of the claims file: two-sided sign
test over samples with ties dropped, and one-way ANOVA over samples. Bins of Figure 5: 0.25 wide, centred on
0 to 1.5 (claims file).
"""
import numpy as np
from salience import CATS, sign_test

VARIANTS = ("NS.NF", "NS.F", "S.F")
NAMES = ("salience",) + CATS


def valid(status, blinks=True):
    """Samples counted as valid: not lost tracking; with blinks=False also not blinks."""
    return (status != 5) & (blinks | ((status != 2) & (status != 3)))


[... 418 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/dump.py executed/itti-2006/reproduce_itti_2006.ipynb 1 12 | cut -c1-900 | head -c 29000
```

```
##### [1] code 
import time

import matplotlib.pyplot as plt
import numpy as np

import measures as M
import salience as S

started = time.time()
t_ = lambda t: f"{t[0]:.3f} of {t[2]}, p {t[1]:.1e}"          # a sign test
clock = lambda: f"[{(time.time() - started) / 60:.1f} min]"
z = S.open_zip(1)
frames = S.clip_frames(z)
loaded = S.load_traces()
traces = {k: v[1] for k, v in loaded.items()}
print("crcns:eye-1/unversioned:", len(frames), "clips,", len(traces), "traces", clock())
--- OUT
crcns:eye-1/unversioned: 50 clips, 235 traces [0.1 min]

[... 200 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/dump.py executed/itti-2006/reproduce_itti_2006.ipynb 12 31 | head -c 29500
```

```
##### [12] code ['claim:valid-sample-count']
count = collections.Counter(o for _, o in traces)
four = tuple(sorted(sorted(count, key=count.get)[-4:]))
found = S.candidate_selections(frames, traces, four)
draw = S.rng("valid-sample-count").permutation(len(found))
A, B = found[draw[0]], found[draw[1]]
pairs = lambda sel: [(c, o) for c in sel for o in S.first_three(traces, c, four)]
print("clips by category (frames, traces of the four observers kept):")
for c in S.CATEGORIES:
    print(f"  {c}: " + ", ".join(f"{k[len(c):] or k} ({frames[k]}, {len(S.first_three(traces, k, four))})" for k in sorted(frames) if S.category(k) == c))
print("four most-watching observers:", four, {o: count[o] for o in four})
print("selections with 13,770 frames, shortest 309 and longest 2083:", len(found))
for n, sel in (("A (main)", A), ("B", B)):
    print(f"\nselection {n}: {', '.join(sel)}\n  frames {sum(frames[c] for c in sel)}, traces {len(pairs(sel))}")
def samples(sel, onset, blinks):
    return sum(int(M.valid(traces[p][onset:onset + S.n_samples(traces[p], onset, frames[p[0]]), 3], blinks).sum()) for p in pairs(sel))
print("\nvalid samples (paper 324,036, tolerance 32,404), over all", len(found), "selections")
for onset in (260, 270, 289):
    for blinks in (True, False):
        n = [samples(sel, onset, blinks) for sel in found]
[... 427 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/dump.py executed/itti-2006/reproduce_itti_2006.ipynb 31 48 | head -c 29500
```

```
##### [31] markdown 
### table1-nsf-salience

> With a foveation filter around the current eye position, the salience score for observers is 81.85%, while the random score stays close to 100%.

Source: Results, paragraph on the second model variant; Table 1, NS.F, row Salience.

##### [32] code ['claim:table1-nsf-salience']
v, claim = "NS.F", "table1-nsf-salience"
f = lambda s: f"human {s[v]['human'][0]:.2f}, random {s[v]['random'][0]:.2f}, human below random in {t_(s[v]['test'][0])}"
print("paper: human {}".format(paper[v][0]))
by_seed(claim, f, "own")
print()
readings(claim, f)
each = M.per_trace(main, traces, v)
print("\nby observer:", {o: round(float(np.mean([x for k, x in each.items() if k[1] == o])), 1) for o in four}, "(means of trace means)")
print("by clip:", {c: round(float(np.mean([x for k, x in each.items() if k[0] == c])), 1) for c in A})
print("traces with a mean below 100%:", sum(x < 100 for x in each.values()), "of", len(each))
b4 = np.concatenate([r["border4"][M.valid(traces[k[1:]][270:270 + len(r["human"]), 3])] for k, r in main.items() if k[0] == v])
print(f"with a border of four map pixels: human {100 * np.nanmean(b4):.2f}")
[... 329 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/dump.py executed/itti-2006/reproduce_itti_2006.ipynb 48 60 | head -c 29500
```

```
##### [48] markdown 
**Result: partially reproduced.** Under reading (a) (i), each of the 45 traces predicted by three other observers with summed blobs, the
human score is 76.34% against 99.99% at random, lower in 84.4% of untied samples (p below 1e-300). The order and test hold; the score is 24
points above the paper's 52.21% (tolerance 4.78). The readings on both selections and on all clips give 70.43 to 79.77%, so none is
near. The random score is within tolerance under all five seeds (99.96 to 100.02%). A score near the paper's needs wider blobs than the 0.7
degrees it states: 53.84% at 2.0 degrees, within tolerance, against 61.40% at 1.4 and 47.93% at 2.8. Why
the paper's score is so much lower is not resolved.

##### [49] markdown 
### all-variants-between-humans-and-chance

> All three variants score between the human-derived model and chance, and the most realistic one lies about half-way between them.

Source: Discussion, paragraph 4; Table 1.

##### [50] code ['claim:all-variants-between-humans-and-chance']
claim = "all-variants-between-humans-and-chance"
f = M.NUMBERS[claim]
readings(claim, lambda s: f"human-derived {hd:.2f}; " + f(s) + f"; fraction {(100 - s['S.F']['human'][0]) / (100 - hd):.3f} (paper 0.476)")

[... 184 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/dump.py executed/itti-2006/reproduce_itti_2006.ipynb 60 75 | head -c 29500
```

**Agent calls Bash**

```bash
python3 $TMPDIR/dump.py executed/itti-2006/reproduce_itti_2006.ipynb 75 100 | head -c 29900
```

```
##### [60] code ['claim:salience-better-than-each-feature']
claim = "salience-better-than-each-feature"
f = M.NUMBERS[claim]
readings(claim, f)

q = {o: [np.mean([x for k, x in M.per_trace(main, traces, "NS.NF", column=c).items() if k[1] == o]) for c in S.MAIN] for o in four}
print("\nby observer, salience and best feature:", {o: (round(float(x[0]), 1), round(float(min(x[1:])), 1)) for o, x in q.items()})
--- OUT
main: A, R, half diagonal, frame refresh             reproduced             salience 83.24, best feature 93.02; margin in NS.F and S.F +8.90, +18.99
[valid] b: blinks left out                           reproduced             salience 83.02, best feature 92.85; margin in NS.F and S.F +8.78, +18.69
[border] b: gaze in the border left out              reproduced             salience 82.47, best feature 92.77; margin in NS.F and S.F +9.57, +18.92
[feature maps] b: features integrated                reproduced             salience 83.24, best feature 86.87; margin in NS.F and S.F +0.97, -4.39
[implementation] M: 12 features, equal weight        reproduced             salience 80.92, best feature 91.98; margin in NS.F and S.F +10.41, +19.91
[implementation] T: competition across categories    reproduced             salience 85.72, best feature 93.02; margin in NS.F and S.F +5.91, +15.00
[clips] a: selection B                               reproduced             salience 84.23, best feature 92.94; margin in NS.F and S.F +7.52, +17.79
[clips] b, in part: 31 clips, 93 traces              reproduced             salience 86.68, best feature 94.45; margin in NS.F and S.F +7.31, +18.72
[clips] b: all 235 traces, NS.NF only                reproduced             salience 86.34, best feature 93.77; margin in NS.F and S.F 

--- OUT

[... 147 more lines not kept]
```

```
##### [75] markdown 
### table2-variant-affects-human-scores

> Model variant has a highly significant effect on the human scores for salience and for each of the five features.

Source: Results, paragraph introducing Table 2; Table 2, column ANOVA, Human.

##### [76] code ['claim:table2-variant-affects-human-scores']
claim = "table2-variant-affects-human-scores"
f = M.NUMBERS[claim]
readings(claim, f)

from scipy import stats
print("\npaper: F salience 9,803.86, colour 1,015.15, flicker 11,275.84, intensity 32.17, orientation 5,761.22, motion 2,194.56")
print("variant, never the outcome: ANOVA on the 45 trace means, F (p):", {L[k]: "{:.2f} ({:.1e})".format(*stats.f_oneway(
      *[list(M.per_trace(main, traces, v, column=S.MAIN[k]).values()) for v in M.VARIANTS])) for k in range(6)})
--- OUT
main: A, R, half diagonal, frame refresh             reproduced             F salience 31193, colour 361, flicker 14067, intensity 246, orientation 4941, motion 3111; largest p 1.8e-107
[valid] b: blinks left out                           reproduced             F salience 28791, colour 307, flicker 13483, intensity 231, orientation 4623, motion 3015; largest p 3.9e-101
[border] b: gaze in the border left out              reproduced             F salience 26477, colour 552, flicker 12885, intensity 104, orientation 4351, motion 2706; largest p 4.7e-46
[... 258 more lines not kept]
```

**Agent**

Now the record and the relevant parts of the claims file.

**Agent calls Bash**

```bash
sed -n 25,330p attempts/itti-2006-01.yaml
```

```
3 and 4 used to check the start of the clip, the foveation and the model. They are embedded in the author's
    copy of the paper.
  source: https://web.archive.org/web/20060530174300id_/http://ilab.usc.edu:80/publications/doc/Itti06vc.pdf,
    SHA-256 3e22910941aa4e0230892345fb5d32d601935c721ea4b133531f4c8e7bee5eee
- what: Filter details that the paper and its references leave open, read from the source code of the iLab
    Neuromorphic Vision Toolkit. No code of it is run.
  source: https://github.com/mezl/saliency at commit 2d930acb36611264761c2f93f11ed1d98db43d19
outcomes:
- claim: valid-sample-count
  outcome: reproduced
  notebook: reproduce_itti_2006.ipynb
  output: claim:valid-sample-count
  measured:
  - 320469
  - 13770
  notes: Nineteen selections follow the paper's rule with exactly 13,770 frames, a shortest clip of 309 and
    a longest of 2083 frames. Selection A gives 320,469 valid samples and selection B 321,230, against 324,036
    in the paper (tolerance 32,404). Over all 19 selections, three starts of the clip and both readings of
    "valid", the count is 292,566 to 322,007, always within tolerance. The paper's own selection cannot be
    told from the other candidates. Question for the paper's authors, which 15 clips and 45 traces were used,
[... 286 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 331,620p attempts/itti-2006-01.yaml
```

**Agent calls Bash**

```bash
sed -n 621,1000p attempts/itti-2006-01.yaml
```

```
notebook: reproduce_itti_2006.ipynb
  output: claim:salience-better-than-each-feature
  assumed: true
  notes: In NS.NF salience scores 83.24% and the best feature, motion, 93.02%. All readings and all 19 selections
    agree, and so does each observer. The margin is 8.90 points in NS.F and 18.99 in S.F. Part of it is the
    temporal integration that only the salience map has. With the features integrated in the same way, the
    best NS.NF feature is at 86.87%, the NS.F margin is 0.97 points, and in S.F a feature is 4.39 points better
    than salience.
  deviations:
  - Assumed, how features combine. The Methods add 12 feature maps; the cited Itti et al. (1998) first sums
    each category into a map that competes again. The latter (R) is the main reading because its map matches
    Figure 4a better (correlation 0.906 against 0.741). The Methods taken literally (M) and a further competition
    across categories (T, Figure 1 legend) are shown.
  - Assumed, filter details that the paper, Itti et al. (1998) and Itti & Koch (2001b) leave open (pyramid
    kernels, colour opponency, motion and flicker detectors, division of a category by its number of maps)
    are those of the iLab Neuromorphic Vision Toolkit, which the paper does not cite.
  - Selection A of 19 that fit the paper's counts, drawn with a seed before any score was computed. The criterion
    is applied to all 19, with the same outcome.
  - '[feature maps] a, the sum of a category''s maps as it enters the saliency map. The integrated maps (b)
    give the same outcome.'
[... 270 more lines not kept]
```

```
At 0.8 and 0.5 of the brightness, on 300 frames of one trace per clip, no outcome changes.
- claim: all-variants-between-humans-and-chance
  outcome: not_reproduced
  notebook: reproduce_itti_2006.ipynb
  output: claim:all-variants-between-humans-and-chance
  measured: 1.537
  assumed: true
  notes: The human-derived map scores 76.34% here, and S.F scores 63.63%, better than the map. NS.NF (83.24%)
    and NS.F (77.06%) lie between the map and chance. The fraction is 1.537 against 0.476. The lowest human-derived
    score of any reading, 70.43%, is still above the highest S.F score of any reading or selection, 68.76%,
    so no combination puts S.F between them. All 19 selections, each with its own human-derived score, agree.
    Both ends differ from the paper. The human-derived map predicts worse than printed and S.F better. This
    claim uses the photograph, an outside input; the gaze and the clips are the data set's.
  deviations:
  - Assumed, how features combine. The Methods add 12 feature maps; the cited Itti et al. (1998) first sums
    each category into a map that competes again. The latter (R) is the main reading because its map matches
    Figure 4a better (correlation 0.906 against 0.741). The Methods taken literally (M) and a further competition
    across categories (T, Figure 1 legend) are shown.
  - Assumed, filter details that the paper, Itti et al. (1998) and Itti & Koch (2001b) leave open (pyramid
    kernels, colour opponency, motion and flicker detectors, division of a category by its number of maps)
[... 260 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 25,175p claims/itti-2006.yaml; grep -n -A45 'id: intensity-least' claims/itti-2006.yaml; ls schemas; grep -n -A40 '"proposed"' schemas/*attempt*.json | head -90
```

```
#   place. Methods, paragraph 1, has eight observers watching the 15 clips and, two sentences on,
#   stimuli presented to four subjects; the abstract has three observers, the number per clip.
# - Display 640 x 480 pixels, 28 x 21 degrees, at 80 cm, 33.185 ms per frame. Task: follow the
#   main actors and actions. Eye position at 240 Hz (ISCAN RK-464), nine-point calibration every
#   five clips. The tracker started with a fixation cross that blinked for 1206 ms before the clip.
# - Three traces per clip over 13,770 frames at 240 Hz come to about 329,000 samples (arithmetic
#   of this reader), so about 98.5% were valid.
#
# Common method (the criteria say "the common method" for this). Each part is from the paper.
# - Model (Methods, Baseline model). 12 features in five categories (colour, flicker, intensity,
#   orientation, motion); dyadic pyramids with nine levels; centre scales 2, 3, 4 and
#   centre-surround differences 3, 4, so six maps per feature and 72 in all; spatial competition
#   within each feature and scale, then within each feature across scales, by one iteration of the
#   method of Itti & Koch (2001b); maps summed into a saliency map at scale 4 (40 x 30 for 640 x 480
#   input) of leaky integrators, time constant 500 ms, simulated in steps of 0.1 ms.
# - Variants. NS.NF, raw frames. NS.F, each frame foveated at the current eye position by
#   interpolating across four levels of a Gaussian pyramid (9 x 9 kernel), the level being K times
#   the 3/4-chamfer distance to a disc of 2 degrees diameter at the eye (Methods, Foveation,
#   equations 1 and 2). S.F, the frame pasted into the screen area of a 2048 x 1400 photograph of
#   the room and monitor, cropped to 1024 x 768 centred at the eye, then foveated (Methods, Input
[... 223 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i 'proposed\|latest\|round' tools/entry.py | head -40; grep -rl 'proposed:' attempts | head; sed -n 330,860p entries/itti-2006/salience.py
```

```
35:`handover` builds what a verifier is given in its first round
278:        # The entry streams the versions of its latest attempt; earlier attempts keep the versions they used.
340:        # by listing none: the latest attempt names each note that was there when it was made (docs/protocol.md,
397:            # As for an outcome, only the latest attempt's cells are checked against the entry as it is now.
416:        # A verification round's review of a finding points at the finding by its number in the record.
420:                    report.error(where, f"verification round {r} reviews finding {item['finding']}, and the record "
422:        # The latest round that reviewed a claim decides it; a third round may review only some. Round 1
423:        # does not bind: the revision after it may change outcomes, and round 2 reviews them.
431:            # and when it is tested the archive is an input. Only the latest attempt is held to this: the
447:                                    f"verification agreed with {verified!r}; record the change under `proposed`, "
448:                                    "and verify it in another round")
449:            # Only the latest attempt is held to the claims file as it is now: a later reading of the paper may
460:            # The entry is the latest attempt's: a repeat attempt writes a new one in its place, so an earlier
668:        seconds = round(time.time() - started)
683:            "entry": entry["name"], "hash": entry_hash(entry_dir), "finished": round(time.time()),
692:    """The notebook without the author's conclusions, for a verifier's first round."""
attempts/wimmer-2023-01.yaml
attempts/prakash-2022-01.yaml
attempts/gonzalez-cabrera-2026-01.yaml
attempts/silkuniene-2025-04.yaml
[... 537 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; sed -n 400,475p tools/entry.py; sed -n 560,690p tools/entry.py; sed -n 1000,1030p attempts/itti-2006-01.yaml; for f in $(grep -l 'proposed:' attempts/*.yaml | head -40); do python3 - $f <<'E'
import yaml,sys
d=yaml.safe_load(open(sys.argv[1]))
for o in d['outcomes']:
    if 'proposed' in o:
        v=[(i+1,r['agrees'],r.get('outcome')) for i,x in enumerate(d['verifications']) for r in x['results'] if r['claim']==o['claim']]
        print(sys.argv[1],o['claim'],o['outcome'],'->',o['proposed']['outcome'],v)
E
done
```

**Agent calls Bash**

```bash
grep -n -i -E 'integrator|leaky|constant|foveat.*scale|interpolat|eye-?cent|retinotop|world|slightly' paper/10.1080-13506280500195672.txt | cut -c1-260 | head -60; nproc; free -g | head -2; ls ~/.cache 2>/dev/null; ls -a executed/itti-2006; which uv
```

```
Fri Dec 25 02:11:08 UTC 2026
                    report.error(where, f"finding {n}: notebook {shown!r} is not in the entry")
                elif shown in present and tag:
                    cells = nbformat.read(entry_dir / shown, as_version=4).cells
                    if not any(tag in c.metadata.get("tags", []) for c in cells):
                        report.error(where, f"finding {n}: no cell tagged {tag!r} in {shown}")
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
[... 209 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 425,440p paper/*.txt; sed -n 795,840p paper/*.txt; ls executed/itti-2006/.venv/bin | head -30; ls executed/itti-2006/.venv/bin/python && executed/itti-2006/.venv/bin/python -c "import av,cv2,numba,nbformat;print('ok')"
mkdir -p $TMPDIR/dev; echo $TMPDIR; df -h $TMPDIR | tail -1
cat > $TMPDIR/dev/cache.py <<'E'
import sys, os, pickle, hashlib, time
sys.path.insert(0, os.environ["ENTRY"])
import salience as S, numpy as np
D = os.path.dirname(os.path.abspath(__file__))
real = S.run_set
def run_set(pairs, traces, frames, photo, draws, variants=tuple(S.OWN), workers=4, **kw):
    """cache per variant"""
    out = {}
    for v in variants:
        kv = dict(kw)
        if v == "NS.NF": kv.pop("reach", None)
        else: kv.setdefault("reach", 400)
        tag = [v, list(pairs), sorted(kv.items()), None if v != "S.F" else hashlib.md5(photo.tobytes()).hexdigest(),
               hashlib.md5(b"".join(np.ascontiguousarray(draws[(v,)+tuple(p)][:, ::5 if draws[(v,)+tuple(p)].shape[1]==25 else 1]).tobytes() for p in pairs)).hexdigest(),
               hashlib.md5(b"".join(traces[tuple(p)].tobytes() for p in pairs)).hexdigest(), draws[(v,)+tuple(pairs[0])].shape[1]]
        f = f"{D}/{hashlib.md5(repr(tag).encode()).hexdigest()}.pkl"
        if os.path.exists(f):
            out.update(pickle.load(open(f, "rb")))
        else:
            t = time.time(); r = real(pairs, traces, frames, photo, draws, (v,), workers, **kv)
            pickle.dump(r, open(f + ".tmp", "wb"), protocol=4); os.replace(f + ".tmp", f)
            print(f"   computed {v} {len(pairs)} traces {kv} in {(time.time()-t)/60:.1f} min", flush=True)
            out.update(r)
    return out
S.run_set = run_set
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/prep.py <<'E'
import cache, collections, time, sys, json, os
import numpy as np, salience as S, measures as M
def setup():
    frames = S.clip_frames(S.open_zip(1)); traces = {k: v[1] for k, v in S.load_traces().items()}
    count = collections.Counter(o for _, o in traces); four = tuple(sorted(sorted(count, key=count.get)[-4:]))
    found = S.candidate_selections(frames, traces, four)
    d = S.rng("valid-sample-count").permutation(len(found)); A, B = found[d[0]], found[d[1]]
    pairs = lambda sel: [(c, o) for c in sel for o in S.first_three(traces, c, four)]
    union = sorted({c for sel in found for c in sel})
    more = [p for p in pairs(union) if p[0] not in A]
    rest = [p for p in sorted(traces) if p not in set(pairs(A)) | set(more)]
    photo = S.clean_photo(S.figure_images([S.PHOTO_XREF])[S.PHOTO_XREF])
    return frames, traces, four, found, A, B, pairs, more, rest, photo
E
cat > $TMPDIR/dev/c1.py <<'E'
from prep import *
if __name__ == "__main__":
    t=time.time()
    frames, traces, four, found, A, B, pairs, more, rest, photo = setup()
    draws5 = S.random_draws([(pairs(A), 5), (more, 5), (rest, 1)], traces)
    draws1 = S.random_draws([(pairs(A), 1)], traces)
    P = pairs(A)
    what = sys.argv[1]
    if what == "main":
        R = S.run_set(P, traces, frames, photo, draws5)
    if what == "sf640":
        R = S.run_set(P, traces, frames, photo, draws1, ("NS.NF",)) | S.run_set(P, traces, frames, photo, draws1, ("NS.F","S.F"), reach=640)
    if what == "sf530":
        R = S.run_set(P, traces, frames, photo, draws1, ("NS.NF",)) | S.run_set(P, traces, frames, photo, draws1, ("NS.F","S.F"), reach=530)
    s = M.summary(M.pool(R, traces)); M.show(s, what); print(M.outcomes(s, 76.34)); print((time.time()-t)/60)
E
cd $TMPDIR/dev && export ENTRY=entries/itti-2006 && time $OLDPWD/executed/itti-2006/.venv/bin/python c1.py sf640; date -u
```

```
computed NS.NF 45 traces {} in 1.5 min
   computed NS.F 45 traces {'reach': 640} in 5.6 min
   computed S.F 45 traces {'reach': 640} in 13.4 min
sf640
              NS.NF human   random  share<        p   NS.F human   random  share<        p    S.F human   random  share<        p
salience            83.24    99.98   0.687  0.0e+00        79.27   100.01   0.723  0.0e+00        63.63   100.03   0.811  0.0e+00
colour              95.30   100.03   0.651  0.0e+00        95.45   100.01   0.645  0.0e+00        96.52   100.03   0.604  0.0e+00
flicker             93.66   100.01   0.717  0.0e+00        88.48   100.04   0.810  0.0e+00        82.62    99.98   0.792  0.0e+00
intensity           95.81   100.03   0.606  0.0e+00        95.64   100.05   0.612  0.0e+00        94.62    99.99   0.631  0.0e+00
orientation         95.11    99.93   0.622  0.0e+00        92.69   100.00   0.656  0.0e+00        88.93    99.98   0.678  0.0e+00
motion              93.02   100.00   0.722  0.0e+00        92.16   100.04   0.739  0.0e+00        88.42    99.98   0.736  0.0e+00
NS.F below NS.NF: salience 0.804 (p 0.0e+00); colour 0.437 (p 0.0e+00); flicker 0.748 (p 0.0e+00); intensity 0.676 (p 0.0e+00); orientation 0.602 (p 0.0e+00); motion 0.724 (p 0.0e+00)
S.F below NS.NF: salience 0.710 (p 0.0e+00); colour 0.391 (p 0.0e+00); flicker 0.514 (p 3.0e-59); intensity 0.456 (p 0.0e+00); orientation 0.481 (p 1.4e-105); motion 0.411 (p 0.0e+00)
S.F below NS.F: salience 0.661 (p 0.0e+00); colour 0.401 (p 0.0e+00); flicker 0.457 (p 0.0e+00); intensity 0.451 (p 0.0e+00); orientation 0.456 (p 0.0e+00); motion 0.401 (p 0.0e+00)
ANOVA human: salience F 33726.75 (p 0.0e+00); colour F 354.32 (p 1.5e-154); flicker F 14116.06 (p 0.0e+00); intensity F 275.90 (p 1.6e-120); orientation F 4967.61 (p 0.0e+00); motion F 3523.66 (p 0.0e+00)
ANOVA random: salience F 0.65 (p 5.2e-01); colour F 0.19 (p 8.3e-01); flicker F 1.23 (p 2.9e-01); intensity F 0.63 (p 5.3e-01); orientation F 0.63 (p 5.3e-01); motion F 1.45 (p 2.3e-01
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/q.py <<'E'
from prep import *
if __name__ == "__main__":
    frames, traces, four, found, A, B, pairs, more, rest, photo = setup()
    draws1 = S.random_draws([(pairs(A), 1)], traces); P=pairs(A)
    R = S.run_set(P, traces, frames, photo, draws1, ("NS.NF",)) | S.run_set(P, traces, frames, photo, draws1, ("NS.F","S.F"), reach=640)
    one = {(c, S.first_three(traces, c, four)[i % 3]) for i, c in enumerate(A)}
    f=M.NUMBERS["intensity-least-affected"]
    for n,r in (("45",R),("one",{k:v for k,v in R.items() if k[1:] in one}),("300",S.first_frames({k:v for k,v in R.items() if k[1:] in one},300))):
        print(n, f(M.summary(M.pool(r,traces))))
    for i in range(3):
        o={(c, S.first_three(traces, c, four)[(i+j) % 3]) for j, c in enumerate(A)}
        print(i, f(M.summary(M.pool({k:v for k,v in R.items() if k[1:] in o},traces))))
E
cd $TMPDIR/dev; time $OLDPWD/executed/itti-2006/.venv/bin/python q.py; grep -A8 '^intensity-least' <(python3 $TMPDIR/dump.py $OLDPWD/executed/itti-2006/readings_itti_2006.ipynb 5 6) ; python3 - <<'E'
import json,os
nb=json.load(open('executed/itti-2006/readings_itti_2006.ipynb'))
for c in nb['cells'][5:6]:
    print(''.join(''.join(o.get('text',[])) for o in c['outputs'])[6000:])
E
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/dev/q.py", line 1, in <module>
    from prep import *
  File "/tmp/claude-1001/dev/prep.py", line 1, in <module>
    import cache, collections, time, sys, json, os
  File "/tmp/claude-1001/dev/cache.py", line 2, in <module>
    sys.path.insert(0, os.environ["ENTRY"])
                       ~~~~~~~~~~^^^^^^^^^
  File "<frozen os>", line 717, in __getitem__
KeyError: 'ENTRY'

real	0m0.035s
user	0m0.032s
sys	0m0.003s
uced         random NS.NF 100.160, NS.F 99.939, S.F 100.027
400 px, one trace per clip, 300 frames               not_reproduced         random NS.NF 100.072, NS.F 99.987, S.F 99.714
[onset]: 260 samples dropped (header), same frames   not_reproduced         random NS.NF 100.084, NS.F 99.951, S.F 99.714
[onset]: 289 samples dropped (paper), same frames    not_reproduced         random NS.NF 100.087, NS.F 100.015, S.F 99.692
[levels]: five levels at 530 px, same frames         not_reproduced         random NS.NF 100.072, NS.F 99.989, S.F 99.715
[photograph] at 0.8 of its brightness, same frames   not_reproduced         random NS.NF 100.072, NS.F 99.987, S.F 99.727
[... 183 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; export ENTRY=entries/itti-2006; time executed/itti-2006/.venv/bin/python q.py; date -u
```

```
45 order by F: intensity 276 < colour 354 < motion 3524 < orientation 4968 < flicker 14116
one order by F: colour 45 < intensity 83 < motion 1198 < orientation 1257 < flicker 5321
300 order by F: colour 3 < intensity 32 < orientation 398 < motion 563 < flicker 2828
0 order by F: colour 45 < intensity 83 < motion 1198 < orientation 1257 < flicker 5321
1 order by F: colour 101 < intensity 113 < motion 958 < orientation 1716 < flicker 5372
2 order by F: intensity 82 < colour 245 < motion 1386 < orientation 2063 < flicker 3573

real	0m15.229s
user	0m4.506s
sys	0m0.592s
Fri Dec 25 02:33:14 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; cat > prof.py <<'E'
import sys,os; sys.path.insert(0,os.environ["ENTRY"])
import time, cProfile, pstats, numpy as np, salience as S
rng=np.random.default_rng(0)
import cv2
fr=[cv2.GaussianBlur(rng.integers(0,255,(480,640,3),dtype=np.uint8),(0,0),3) for _ in range(6)]
ph=cv2.GaussianBlur(rng.integers(0,255,(1400,2048,3),dtype=np.uint8),(0,0),3)
f=S.Foveator(1024,768,400); m=S.Model(1024,768)
v=S.embed(fr[0],ph,(300,200)); f(v,512,384); m.step(v); m.step(v)
def go():
    for k in range(20):
        m.step(f(S.embed(fr[k%6],ph,(300+k,200)),512,384))
t=time.time(); go(); print("ms/frame",(time.time()-t)/20*1e3)
t=time.time(); [f(v,512,384) for _ in range(20)]; print("fov ms",(time.time()-t)/20*1e3)
t=time.time(); [m.step(v) for _ in range(20)]; print("model ms",(time.time()-t)/20*1e3)
p=cProfile.Profile(); p.runcall(go); pstats.Stats(p).sort_stats("tottime").print_stats(16)
E
executed/itti-2006/.venv/bin/python prof.py; sed -n 225,330p $ENTRY/salience.py
```

```
Exit code 2
Traceback (most recent call last):
  File "/tmp/claude-1001/dev/prof.py", line 1, in <module>
    import sys,os; sys.path.insert(0,os.environ["ENTRY"])
                                     ~~~~~~~~~~^^^^^^^^^
  File "<frozen os>", line 717, in __getitem__
KeyError: 'ENTRY'
sed: can't read /salience.py: No such file or directory
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/env.sh <<'E'
R=
export ENTRY=$R/entries/itti-2006; PY=$R/executed/itti-2006/.venv/bin/python
cd /tmp/claude-1001/dev
E
. $TMPDIR/dev/env.sh; $PY prof.py; sed -n 225,330p $ENTRY/salience.py
```

```
ms/frame 48.090291023254395
fov ms 13.362586498260498
model ms 30.131423473358154
         13962 function calls in 0.954 seconds

   Ordered by: internal time
   List reduced from 48 to 16 due to restriction <16>

   ncalls  tottime  percall  cumtime  percall filename:lineno(function)
       20    0.252    0.013    0.609    0.030 entries/itti-2006/salience.py:386(step)
       80    0.161    0.002    0.161    0.002 entries/itti-2006/salience.py:277(gauss_pyr)
      240    0.143    0.001    0.144    0.001 entries/itti-2006/salience.py:376(_six)
       20    0.119    0.006    0.252    0.013 entries/itti-2006/salience.py:437(__call__)
       60    0.066    0.001    0.066    0.001 {sepFilter2D}
       20    0.045    0.002    0.045    0.002 executed/itti-2006/.venv/lib/python3.13/site-packages/numpy/_core/numeric.py:323(full)
      120    0.039    0.000    0.043    0.000 entries/itti-2006/salience.py:366(compete)
       20    0.039    0.002    0.091    0.005 entries/itti-2006/salience.py:825(embed)
      220    0.031    0.000    0.031    0.000 {method 'copy' of 'numpy.ndarray' objects}
       80    0.026    0.000    0.026    0.000 executed/itti-2006/.venv/lib/python3.13/site-packages/numpy/_core/shape_base.py:378(stack)
       60    0.021    0.000    0.021    0.000 {warpAffine}
[... 113 more lines not kept]
```

**Agent calls Bash**

```bash
. $TMPDIR/dev/env.sh; $PY c1.py main; date -u
```

**Agent calls Bash**

```bash
. $TMPDIR/dev/env.sh; $PY c1.py sf530; date -u
```

```
computed NS.NF 45 traces {} in 1.5 min
   computed NS.F 45 traces {'reach': 400} in 5.6 min
   computed S.F 45 traces {'reach': 400} in 13.5 min
main
              NS.NF human   random  share<        p   NS.F human   random  share<        p    S.F human   random  share<        p
salience            83.24    99.98   0.687  0.0e+00        77.06   100.00   0.742  0.0e+00        56.33   100.04   0.849  0.0e+00
colour              95.30   100.03   0.651  0.0e+00        95.43   100.01   0.646  0.0e+00        96.49   100.03   0.605  0.0e+00
flicker             93.66   100.01   0.717  0.0e+00        85.96   100.04   0.837  0.0e+00        78.00    99.98   0.825  0.0e+00
intensity           95.81   100.03   0.606  0.0e+00        95.45   100.05   0.617  0.0e+00        94.15    99.99   0.642  0.0e+00
orientation         95.11    99.93   0.622  0.0e+00        90.69    99.99   0.683  0.0e+00        86.72   100.00   0.692  0.0e+00
motion              93.02   100.00   0.722  0.0e+00        91.30   100.05   0.751  0.0e+00        85.62    99.98   0.765  0.0e+00
NS.F below NS.NF: salience 0.825 (p 0.0e+00); colour 0.462 (p 0.0e+00); flicker 0.775 (p 0.0e+00); intensity 0.672 (p 0.0e+00); orientation 0.635 (p 0.0e+00); motion 0.728 (p 0.0e+00)
S.F below NS.NF: salience 0.781 (p 0.0e+00); colour 0.383 (p 0.0e+00); flicker 0.585 (p 0.0e+00); intensity 0.463 (p 0.0e+00); orientation 0.511 (p 3.8e-37); motion 0.469 (p 1.2e-269)
S.F below NS.F: salience 0.713 (p 0.0e+00); colour 0.387 (p 0.0e+00); flicker 0.503 (p 4.1e-04); intensity 0.453 (p 0.0e+00); orientation 0.461 (p 0.0e+00); motion 0.445 (p 0.0e+00)
ANOVA human: salience F 61487.20 (p 0.0e+00); colour F 338.75 (p 8.6e-148); flicker F 25360.20 (p 0.0e+00); intensity F 498.41 (p 4.5e-217); orientation F 8071.15 (p 0.0e+00); motion F 8245.82 (p 0.0e+00)
ANOVA random: salience F 0.91 (p 4.0e-01); colour F 0.10 (p 9.0e-01); flicker F 1.13 (p 3.2e-01); intensity F 0.57 (p 5.7e-01); orientation F 0.45 (p 6.4e-01); motion F 1.88 (p 1.5e-01)
[... 5 more lines not kept]
```

```
computed NS.F 45 traces {'reach': 530} in 5.7 min
   computed S.F 45 traces {'reach': 530} in 13.5 min
sf530
              NS.NF human   random  share<        p   NS.F human   random  share<        p    S.F human   random  share<        p
salience            83.24    99.98   0.687  0.0e+00        78.51   100.01   0.729  0.0e+00        61.06   100.04   0.825  0.0e+00
colour              95.30   100.03   0.651  0.0e+00        95.45   100.01   0.645  0.0e+00        96.53   100.03   0.604  0.0e+00
flicker             93.66   100.01   0.717  0.0e+00        87.58   100.04   0.820  0.0e+00        80.95    99.98   0.804  0.0e+00
intensity           95.81   100.03   0.606  0.0e+00        95.59   100.05   0.614  0.0e+00        94.50    99.99   0.633  0.0e+00
orientation         95.11    99.93   0.622  0.0e+00        92.00    99.99   0.665  0.0e+00        88.10    99.99   0.683  0.0e+00
motion              93.02   100.00   0.722  0.0e+00        91.90   100.04   0.743  0.0e+00        87.56    99.98   0.746  0.0e+00
NS.F below NS.NF: salience 0.810 (p 0.0e+00); colour 0.447 (p 0.0e+00); flicker 0.757 (p 0.0e+00); intensity 0.673 (p 0.0e+00); orientation 0.614 (p 0.0e+00); motion 0.728 (p 0.0e+00)
S.F below NS.NF: salience 0.737 (p 0.0e+00); colour 0.386 (p 0.0e+00); flicker 0.541 (p 0.0e+00); intensity 0.458 (p 0.0e+00); orientation 0.492 (p 7.7e-21); motion 0.428 (p 0.0e+00)
S.F below NS.F: salience 0.679 (p 0.0e+00); colour 0.395 (p 0.0e+00); flicker 0.474 (p 1.8e-187); intensity 0.451 (p 0.0e+00); orientation 0.459 (p 0.0e+00); motion 0.413 (p 0.0e+00)
ANOVA human: salience F 42480.34 (p 0.0e+00); colour F 360.93 (p 2.0e-157); flicker F 17851.95 (p 0.0e+00); intensity F 324.24 (p 1.7e-141); orientation F 6044.37 (p 0.0e+00); motion F 4804.44 (p 0.0e+00)
ANOVA random: salience F 0.68 (p 5.0e-01); colour F 0.18 (p 8.4e-01); flicker F 1.09 (p 3.4e-01); intensity F 0.61 (p 5.4e-01); orientation F 0.51 (p 6.0e-01); motion F 1.76 (p 1.7e-01)
tails (human, random; share 0 to 0.75, s
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
. $TMPDIR/dev/env.sh; cat > c2.py <<'E'
from prep import *
if __name__ == "__main__":
    t=time.time()
    frames, traces, four, found, A, B, pairs, more, rest, photo = setup()
    d = S.random_draws([(pairs(A), 1), (more, 1)], traces); P = pairs(A)
    one = [(c, S.first_three(traces, c, four)[i % 3]) for i, c in enumerate(A)]
    other = {p: traces[one[(i + 1) % len(one)]] for i, p in enumerate(one)}
    S.run_set(one, other, frames, photo, d, limit=300, reach=530); print("control", (time.time()-t)/60, flush=True)
    for g in (0.8, 0.5): S.run_set(one, traces, frames, (photo*g).astype(np.uint8), d, ("S.F",), limit=300, reach=530)
    print("dark", (time.time()-t)/60, flush=True)
    S.run_set(more, traces, frames, photo, d, reach=530); print((time.time()-t)/60)
E
$PY c2.py; date -u
```

```
computed NS.NF 15 traces {'limit': 300} in 0.6 min
   computed NS.F 15 traces {'limit': 300, 'reach': 530} in 0.7 min
   computed S.F 15 traces {'limit': 300, 'reach': 530} in 1.5 min
control 2.9167001446088157
   computed S.F 15 traces {'limit': 300, 'reach': 530} in 1.5 min
   computed S.F 15 traces {'limit': 300, 'reach': 530} in 1.5 min
dark 5.9680842638015745
   computed NS.NF 48 traces {} in 1.5 min
   computed NS.F 48 traces {'reach': 530} in 6.1 min
   computed S.F 48 traces {'reach': 530} in 15.0 min
28.607808911800383
Fri Dec 25 03:43:21 UTC 2026
Shell cwd was reset to
```

**Agent**

All the long inputs are cached. Next I'm restructuring the notebooks' code, then I'll execute it against the cache to check it and read off the numbers.

**Agent calls Bash**

```bash
. $TMPDIR/dev/env.sh; mkdir -p bak; cp $ENTRY/* bak/ 2>/dev/null; cp $R/attempts/itti-2006-01.yaml bak/
cat > edit_code.py <<'E'
import json, os, copy
E=os.environ["ENTRY"]
def load(n): return json.load(open(f"{E}/{n}"))
def save(nb,n): json.dump(nb,open(f"{E}/{n}","w"),indent=1,ensure_ascii=False); open(f"{E}/{n}","a").write("\n")
def src(c): return "".join(c["source"])
def put(c,s): c["source"]=s.splitlines(True)
def rep(c,a,b,n=1):
    s=src(c); assert s.count(a)>=1,(a,s[:300]); put(c,s.replace(a,b))
# --- salience.py
p=f"{E}/salience.py"; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
i=s.index("- Foveation: paper, eq. 1-2"); j=s.index("- S.F: paper, Figure 3 and Input shifting")
s=s[:i]+"""- Foveation: paper, eq. 1-2 (9 x 9 Gaussian pyramid, 3/4-chamfer distance to a 2 degree disc, linear
  interpolation between levels). `reach` is the distance at which the coarsest level is used, so K is
  (levels - 1) / reach. The paper gives no value and speaks of "a scaling constant". ASSUMPTION (main
  setting, reach=530): one constant for both variants, reading (b) of the claims file's [K]. The view printed
  in Figure 4b (640 pixels wide) fits 400 best and those of Figure 3 (1024 wide) fit 600 to 800; of the claims
  file's two readings, 400 and 530, the second has the smaller misfit to the two figures together. 400 and 640
  pixels in both variants, and 400 in NS.F with 640 in S.F (half the diagonal of each input), are readings.
"""+s[j:]
r("  1024 x 768 centred at the eye). ASSUMPTION:","  1024 x 768 centred at the eye). ASSUMPTION: the leaky integrators stay in the coordinates of the view, so\n  they move with the eye (the paper has \"an eye-centred representation\" and speaks of \"smearing of the\n  saliency map during saccades\"; it does not say in which frame the integrators are). ASSUMPTION:")
r("draws, onset=270, reach=None, levels=4,","draws, onset=270, reach=530, levels=4,")
r("    reach = reach or np.hypot(W, H) / 2                          # half the diagonal: 400 (NS.F) and 640 (S.F)\n","")
r("def model_maps(frames, eyes=None, photo=None, reach=400):","def model_maps(frames, eyes=None, photo=None, reach=530):")
open(p,"w").write(s)
# --- first notebook
n1="reproduce_itti_2006.ipynb"; nb=load(n1); c=nb["cells"]
rep(c[9],"for reach in (400, 640):","for reach in (400, 530, 640):")
rep(c[9],"for (k, x, y, _), v in zip(shown, (321, 323, 325, 327)):","fig3 = []\nfor (k, x, y, _), v in zip(shown, (321, 323, 325, 327)):")
rep(c[9],"""        print(f"{k:5d} {levels:6d} \"""","""        fig3 += [e] if levels == 4 else []
        print(f"{k:5d} {levels:6d} \"""")
s9=src(c[9]); s9=s9.replace("""    e = [S.panel_misfit(""","""    e = [S.panel_misfit(""")
a=s9.index("    print(f\"Fig. 4b"); s9=s9[:a]+"    fig4 = e if levels == 4 else fig4\n"+s9[a:]
a=s9.index('print("half the diagonal'); s9=s9[:a]+'''one_k = {"the two figures weighted equally": (np.mean(fig3, 0) + fig4) / 2, "the five views weighted equally": (np.sum(fig3, 0) + fig4) / 5}
print("one constant for both figures, four levels, mean misfit")
for n, e in one_k.items():
    print(f"  {n:34s}" + " ".join(f"{q:6.2f}" for q in e), "best", reaches[int(np.argmin(e))])
'''+s9[a:]
put(c[9],s9)
s23=src(c[23]).replace("main: A, R, half diagonal, frame refresh","main: A, R, 530 px, frame refresh"); put(c[23],s23)
rep(c[82],"print()\nfor o in four:","""third = lambda i: {(c, S.first_three(traces, c, four)[(i + j) % 3]) for j, c in enumerate(A)}
print("\\nselection A, one trace per clip (three ways to take it, the first being that of the second notebook)")
for i in range(3):
    print(" ", f(M.summary(M.pool({k: r for k, r in main.items() if k[1:] in third(i)}, traces))))
print()
for o in four:""")
rep(c[79],'print("\\nselection B, five seeds")\nfor k in range(5):\n    s = M.summary(M.pool(of(B), traces, draw=M.draw_of(claim), seed=k))\n','print("\\nselection B, five seeds")\nfor k in range(5):\n    s = M.summary(M.pool(of(B), traces, draw=M.draw_of(claim), seed=k))\n')
rep(c[69],'print("traces with a lower mean intensity','print("largest p over the 19 selections:", max(sel_table.summary(n)["NS.F", "NS.NF"][3][1] for n in sel_table.settings))\nprint("traces with a lower mean intensity')
save(nb,n1)
# --- second notebook
n2="readings_itti_2006.ipynb"; nb=load(n2); c=nb["cells"]
rep(c[1],"draws = S.random_draws([(pairs, 1)], traces)","draws = S.random_draws([(pairs, 1)], traces)\n")
put(c[3],'''run = lambda vs, photo=photo, **kw: S.run_set(one, traces, frames, photo, draws, vs, **kw)
base = run(M.VARIANTS, reach=400, limit=300)
main = run(("NS.F", "S.F"), limit=300)                                           # 530 pixels, the main setting
print("four levels, 400 and 530 px", clock())
lev5 = run(("NS.F", "S.F"), levels=5, limit=300)
dark = {g: run(("S.F",), photo=(photo * g).astype(np.uint8), limit=300) for g in (0.8, 0.5)}
print("five levels, darker photograph, 530 px", clock())
onset = {n: run(M.VARIANTS, reach=400, onset=n, limit=300) for n in (260, 289)}
print("onsets, 400 px", clock())
hz = run(M.VARIANTS, reach=400, refresh="sample", limit=160)
print("240 Hz, 400 px", clock())''')
s4=src(c[4]); a=s4.index("human = M.human_scores")
put(c[4],'''B300, B160, H160 = S.first_frames(base, 300), S.first_frames(base, 160), S.first_frames(hz, 160)
raw = {k: r for k, r in B300.items() if k[0] == "NS.NF"}
M300 = {**raw, **S.first_frames(main, 300)}
settings = {
    "530 px (main setting), 300 frames": (M300, {}),
    "[levels]: five levels, 530 px, 300 frames": ({**raw, **S.first_frames(lev5, 300)}, {}),
    "[photograph] at 0.8, 530 px, 300 frames": ({**M300, **S.first_frames(dark[0.8], 300)}, {}),
    "[photograph] at 0.5, 530 px, 300 frames": ({**M300, **S.first_frames(dark[0.5], 300)}, {}),
    "[K] a: 400 px, 300 frames": (B300, {}),
    "[onset]: 260 samples dropped (header), 400 px": (S.first_frames(onset[260], 300), dict(onset=260)),
    "[onset]: 289 samples dropped (paper), 400 px": (S.first_frames(onset[289], 300), dict(onset=289)),
    "[K] a: 400 px, 160 frames": (B160, {}),
    "[refresh] a: 240 Hz, 400 px, 160 frames": (H160, {}),
}
'''+s4[a:])
rep(c[8],"{n[:24]:24s}","{n:40s}")
save(nb,n2)
# --- third notebook
nb3={k:copy.deepcopy(v) for k,v in nb.items() if k!="cells"}
def md(t): return dict(cell_type="markdown",metadata={},source=t.splitlines(True))
def code(t,tag=None): return dict(cell_type="code",metadata={"tags":[tag]} if tag else {},execution_count=None,outputs=[],source=t.splitlines(True))
s1=src(c[1])
cells=[md("HEAD"),code(s1,"sanity"),md("RUNS"),
code('''run = lambda vs, **kw: S.run_set(pairs, traces, frames, photo, draws, vs, **kw)
raw = run(("NS.NF",))
sets = {}
for reach in (400, 640):
    sets[reach] = run(("NS.F", "S.F"), reach=reach)
    print(reach, "px in NS.F and S.F", clock())
only = lambda R, v: {k: r for k, r in R.items() if k[0] == v}
short = lambda R: {k: r for k, r in R.items() if k[1:] in set(one)}'''),
code('''full = {
    "[K] a: one constant, 400 px": {**raw, **sets[400]},
    "one constant, 640 px": {**raw, **sets[640]},
    "half the diagonal: 400 px in NS.F, 640 in S.F": {**raw, **only(sets[400], "NS.F"), **only(sets[640], "S.F")},
}
settings = {n: (R, {}) for n, R in full.items()} | {n + "; 15 traces": (short(R), {}) for n, R in full.items()}
human = M.human_scores(M.human_tasks(A, traces, four), traces, frames)[0]
table = M.Readings(settings, traces, 100 * np.nanmean(np.concatenate(human)))
print("samples per setting:", {n: len(M.pool(R, traces, **kw)["NS.F"][0]) for n, (R, kw) in settings.items()})
print(f"human-derived score, reading (a) (i): {table.hd:.2f}\\n")
table.matrix(M.NUMBERS)''',"foveation-matrix"),
code('''f = M.NUMBERS["intensity-least-affected"]
table.show("intensity-least-affected", f)
for n, R in full.items():
    print("\\n" + n)
    for o in four:
        print("  observer", o, f(M.summary(M.pool(R, traces, keep=lambda c, q: q == o))))
    s = table.summary(n)
    print("  mean human score, intensity:", ", ".join(f"{v} {s[v]['human'][3]:.2f}" for v in M.VARIANTS),
          "; colour:", ", ".join(f"{v} {s[v]['human'][1]:.2f}" for v in M.VARIANTS))''',"foveation-intensity"),
code('''for claim, f in M.NUMBERS.items():
    print(claim)
    table.show(claim, f)
    print()
print(clock())''',"foveation-numbers"),md("TEXT")]
nb3["cells"]=cells
if nb["nbformat_minor"]>=5:
    for i,x in enumerate(cells): x["id"]=f"fov-{i}"
save(nb3,"foveation_itti_2006.ipynb")
E
python3 edit_code.py && cd $R && git diff --stat -- entries; grep -n "reach" entries/itti-2006/salience.py | head -40
cat > $TMPDIR/dev/ex.py <<'E'
"""run a notebook's code cells against the cache; print outputs"""
import sys, json, os, io, contextlib
import matplotlib; matplotlib.use("Agg")
if __name__ == "__main__":
    import cache, salience as S, measures as M
    rd = S.random_draws; S.random_draws = lambda g, t, **k: rd([(p, 1) for p, _ in g], t, **k)
    rs = S.run_set
    def rset(pairs, *a, **k):
        if len(pairs) > 60: print("SKIPPED", len(pairs)); return {}
        if len(a) >= 5 and a[4] == ("NS.NF",): pass
        return rs(pairs, *a, **{**k} if "reach" in k else {**k, "reach": 530})
    S.run_set = rset
    # seeds other than the first are not in the cache: give the first
    pool = M.pool
    def p2(*a, **k): k["seed"] = 0; return pool(*a, **k)
    M.pool = p2
    nb = json.load(open(os.path.join(os.environ["ENTRY"], sys.argv[1]))); skip = set(map(int, sys.argv[2].split(","))) if len(sys.argv) > 2 else set()
    g = {"__name__": "nb"}
    for i, c in enumerate(nb["cells"]):
        if c["cell_type"] == "code" and i not in skip:
            print(f"\n##### [{i}]", flush=True)
            try: exec(compile("".join(c["source"]), f"cell{i}", "exec"), g)
            except Exception:
                import traceback; traceback.print_exc()
E
```

```
entries/itti-2006/readings_itti_2006.ipynb  | 57 +++++++++++++----------------
 entries/itti-2006/reproduce_itti_2006.ipynb | 16 +++++++-
 entries/itti-2006/salience.py               | 19 +++++-----
 3 files changed, 49 insertions(+), 43 deletions(-)
34:  interpolation between levels). `reach` is the distance at which the coarsest level is used, so K is
35:  (levels - 1) / reach. The paper gives no value and speaks of "a scaling constant". ASSUMPTION (main
36:  setting, reach=530): one constant for both variants, reading (b) of the claims file's [K]. The view printed
429:    """Paper, equations 1 and 2. `reach`: distance in pixels at which the coarsest level is used."""
431:    def __init__(self, w, h, reach, levels=4):
437:        self.s = np.minimum(d * ((levels - 1) / reach), levels - 1).astype(np.float32)
548:def score_clip(clip, variant, traces, nframes, draws, onset=270, reach=530, levels=4, refresh="frame",
561:            out.update(score_clip(clip, variant, {o: traces[o]}, nframes, {o: draws[o]}, onset, reach, levels,
567:    fov = None if variant == "NS.NF" else Foveator(W, H, reach, levels)
810:def model_maps(frames, eyes=None, photo=None, reach=530):
815:    fov = None if eyes is None else Foveator(w, h, reach)
849:def view_misfit(view, frame, photo, eye, reach, levels):
851:    f = Foveator(1024, 768, reach, levels)(embed(frame, photo, eye), 512, 384).astype(float)
859:def panel_misfit(view, frame, eye, reach, levels):
863:    return rms_after_fit(view.astype(float), Foveator(640, 480, reach, levels)(frame, *eye).astype(float), ok & ~marks(view))
```

**Agent calls Bash**

```bash
. $TMPDIR/dev/env.sh; python3 - <<'E'
s=open('cache.py').read()
s=s.replace('''        f = f"{D}/{hashlib.md5(repr(tag).encode()).hexdigest()}.pkl"
''','''        f = f"{D}/{hashlib.md5(repr(tag).encode()).hexdigest()}.pkl"
        alt = f"{D}/{hashlib.md5(repr(tag[:-1] + [25]).encode()).hexdigest()}.pkl"
        if not os.path.exists(f) and os.path.exists(alt): f = alt
''')
open('cache.py','w').write(s)
E
cat > m300.py <<'E'
from prep import *
if __name__ == "__main__":
    frames, traces, four, found, A, B, pairs, more, rest, photo = setup()
    d = S.random_draws([(pairs(A), 1), (more, 1)], traces); P = pairs(A)
    one = [(c, S.first_three(traces, c, four)[i % 3]) for i, c in enumerate(A)]
    R = S.run_set(P, traces, frames, photo, d, reach=530)
    B1 = S.first_frames({k: r for k, r in R.items() if k[1:] in set(one)}, 300)
    st = {"530": (B1, {})}
    for g in (0.8, 0.5):
        q = S.run_set(one, traces, frames, (photo*g).astype(np.uint8), d, ("S.F",), limit=300, reach=530)
        st[f"dark {g}"] = ({**B1, **S.first_frames(q, 300)}, {})
    T = M.Readings(st, traces, 76.34)
    T.matrix(M.NUMBERS)
    for c, f in M.NUMBERS.items(): print(c); T.show(c, f)
E
($PY ex.py reproduce_itti_2006.ipynb > o1.txt 2>&1; $PY ex.py foveation_itti_2006.ipynb > o3.txt 2>&1) & ($PY m300.py > o2.txt 2>&1) & wait; date -u; grep -n -i 'error\|SKIPPED\|computed' o*.txt; cat o3.txt | cut -c1-420; cat o2.txt | cut -c1-330
```

```
<persisted-output>
Output too large (32.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b4346778-cb33-4f95-b779-24330bc4dcbc/tool-results/b9urn5sbn.txt

Preview (first 2KB):
Fri Dec 25 03:49:32 UTC 2026
o1.txt:124:SKIPPED 142
o1.txt:280:standard error of a mean over the samples if they were independent: [0.036 0.036 0.044]

##### [1]
50 clips, 235 traces; frames in selection A: 13770
selection A: beverly03, beverly06, gamecube04, gamecube23, monica03, monica05, saccadetest, standard03, standard05, tv-ads01, tv-ads02, tv-news05, tv-news09, tv-sports02, tv-sports05 ; 45 traces, 15 in the shorter runs [0.1 min]

##### [3]
400 px in NS.F and S.F [0.1 min]
640 px in NS.F and S.F [0.1 min]

##### [4]
samples per setting: {'[K] a: one constant, 400 px': 320469, 'one constant, 640 px': 320469, 'half the diagonal: 400 px in NS.F, 640 in S.F': 320469, '[K] a: one constant, 400 px; 15 traces': 107029, 'one constant, 640 px; 15 traces': 107029, 'half the diagonal: 400 px in NS.F, 640 in S.F; 15 traces': 107029}
human-derived score, reading (a) (i): 76.34

[... 23 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; sed -n 28,58p o3.txt | cut -c1-260; grep -A7 -E '^(table1-(random|sf|nsf|features)|shifting-feat|table2-variant-affects|fig5)' o3.txt | grep -v '15 traces' | cut -c1-420; echo =====; sed -n 1,24p o2.txt; grep -A4 -E '^(table1-(random|sf|nsf)|table2-variant-aff|intensity)' o2.txt | cut -c1-260
```

```
all-variants-between-humans-and-chance       N  N  N  N  N  N
fig5-human-tail-towards-zero                 R  R  R  R  R  R
table1-features-above-chance                 P  P  P  P  P  P
salience-better-than-each-feature            R  R  R  R  R  R
salience-better-than-intensity               R  R  R  R  R  R
foveation-improves-flicker-orientation       R  R  R  R  R  R
foveation-intensity-unchanged                N  N  N  N  N  N
shifting-feature-changes                     P  P  P  P  P  P
table2-variant-affects-human-scores          R  R  R  R  R  R
table2-variant-barely-affects-random         R  R  R  R  R  R
intensity-least-affected                     N  R  R  N  N  N

##### [5]
[K] a: one constant, 400 px                          not_reproduced         order by F: colour 339 < intensity 498 < orientation 8071 < motion 8246 < flicker 25360
one constant, 640 px                                 reproduced             order by F: intensity 276 < colour 354 < motion 3524 < orientation 4968 < flicker 14116
half the diagonal: 400 px in NS.F, 640 in S.F        reproduced             order by F: intensity 246 < colour 361 < motion 3111 < orientation 4941 < flicker 14067
[K] a: one constant, 400 px; 15 traces               not_reproduced         order by F: colour 40 < intensity 153 < orientation 2187 < motion 2817 < flicker 9420
one constant, 640 px; 15 traces                      not_reproduced         order by F: colour 45 < intensity 83 < motion 1198 < orientation 1257 < flicker 5321
half the diagonal: 400 px in NS.F, 640 in S.F; 15 traces not_reproduced         order by F: colour 47 < intensity 74 < motion 1062 < orientation 1296 < flicker 5280

[... 136 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; sed -n 40,75p o1.txt | cut -c1-300; sed -n 118,232p o1.txt | cut -c1-600
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; sed -n 233,520p o1.txt | grep -v '^seed + [1-4]' | cut -c1-430
```

```
correlation of the NS.NF map at frame 18 with Figure 4a, T: 0.936
the same for NS.F and Figure 4b, coarsest level at 400 px: M 0.740, R 0.864, T 0.894
the same for NS.F and Figure 4b, coarsest level at 530 px: M 0.734, R 0.875, T 0.909
the same for NS.F and Figure 4b, coarsest level at 640 px: M 0.729, R 0.879, T 0.916
the same for S.F and Figure 4c, coarsest level at 400 px: M 0.730, R 0.803, T 0.811
the same for S.F and Figure 4c, coarsest level at 530 px: M 0.749, R 0.825, T 0.835
the same for S.F and Figure 4c, coarsest level at 640 px: M 0.756, R 0.836, T 0.851

misfit of the foveated view to Figures 3 and 4b (grey levels) by the distance in pixels at which the coarsest level is used
frame  levels   300    400    530    600    700    800   1000
    3      4  16.89  13.13   9.80   8.67   7.86   7.76   8.73 best 800
    3      5  21.82  17.03  13.21  11.72   9.90   8.67   7.74 best 1000
   14      4  14.79  11.56   8.90   8.39   8.49   9.08  10.77 best 600
   14      5  21.19  16.54  11.88  10.31   8.96   8.39   8.75 best 800
   23      4  17.23  14.34  10.83   9.71   9.03   9.15  10.61 best 700
   23      5  24.15  20.36  15.11  12.99  10.94   9.71   9.01 best 1000
   38      4  16.02  13.47  10.44   9.56   9.36   9.89  11.64 best 700
   38      5  23.19  20.22  14.85  12.54  10.53   9.56   9.57 best 800
Fig. 4b   4  10.13   7.86   8.74   9.90  11.58  13.09  15.62 best 400
Fig. 4b   5  15.87  10.90   7.87   7.82   8.66   9.90  12.35 best 600
[... 132 more lines not kept]
```

```
<persisted-output>
Output too large (32.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b4346778-cb33-4f95-b779-24330bc4dcbc/tool-results/bgyqogl5j.txt

Preview (first 2KB):
main: A, R, 530 px, frame refresh                    partially_reproduced   human 78.51, random 100.01, human below random in 0.729 of 319660, p 0.0e+00
[valid] b: blinks left out                           partially_reproduced   human 78.35, random 99.99, human below random in 0.732 of 295533, p 0.0e+00
[border] b: gaze in the border left out              partially_reproduced   human 77.78, random 100.01, human below random in 0.740 of 309371, p 0.0e+00
[feature maps] b: features integrated                partially_reproduced   human 78.51, random 100.00, human below random in 0.729 of 319660, p 0.0e+00
[implementation] M: 12 features, equal weight        partially_reproduced   human 76.98, random 100.00, human below random in 0.730 of 319935, p 0.0e+00
[implementation] T: competition across categories    reproduced             human 81.37, random 100.00, human below random in 0.730 of 316593, p 0.0e+00
[clips] a: selection B                               partially_reproduced   human 79.01, random 100.01, human below random in 0.738 of 320445, p 0.0e+00
[clips] b, in part: 31 clips, 93 traces              reproduced             human 81.17, random 100.01, human below random in 0.716 of 676746, p 0.0e+00

by observer: {'CZ': 76.4, 'JA': 78.3, 'JZ': 78.7, 'RC': 82.9} (means of trace means)
by clip: {'beverly03': 71.7, 'beverly06': 70.0, 'gamecube04': 75.1, 'gamecube23': 60.5, 'monica03': 78.2, 'monica05': 85.9, 'saccadetest': 54.1, 'standard03': 87.7, 'standard05': 77.0, 'tv-ads01': 90.1, 'tv-ads02': 83.9, 'tv-news05': 85.1, 'tv-news09': 87.6, 'tv-sports02': 89.7, 'tv-sports05': 85.0}
traces with a mean below 100%: 45 of 45
with a border of four map pixels: human 78.87

##### [35]
paper: human 77.24
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; sed -n 252,420p o1.txt | grep -v '^seed + [1-4]' | cut -c1-400 | head -c 24000
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; sed -n 420,620p o1.txt | grep -v '^seed + [1-4]' | cut -c1-400 | head -c 25000; date -u
```

```
main: A, R, 530 px, frame refresh                    partially_reproduced   human 61.06, random 100.04, human below random in 0.825 of 319880, p 0.0e+00
[valid] b: blinks left out                           partially_reproduced   human 60.85, random 100.02, human below random in 0.826 of 295704, p 0.0e+00
[border] b: gaze in the border left out              partially_reproduced   human 61.64, random 100.04, human below random in 0.822 of 309523, p 0.0e+00
[feature maps] b: features integrated                partially_reproduced   human 61.06, random 100.04, human below random in 0.825 of 319880, p 0.0e+00
[implementation] M: 12 features, equal weight        partially_reproduced   human 60.56, random 100.05, human below random in 0.818 of 320037, p 0.0e+00
[implementation] T: competition across categories    partially_reproduced   human 64.92, random 100.03, human below random in 0.820 of 319165, p 0.0e+00
[clips] a: selection B                               partially_reproduced   human 62.08, random 100.03, human below random in 0.816 of 320684, p 0.0e+00
[clips] b, in part: 31 clips, 93 traces              partially_reproduced   human 62.52, random 99.99, human below random in 0.811 of 677305, p 0.0e+00

by observer: {'CZ': 55.1, 'JA': 59.6, 'JZ': 61.8, 'RC': 61.0} (means of trace means)
by clip: {'beverly03': 47.5, 'beverly06': 49.5, 'gamecube04': 72.1, 'gamecube23': 46.4, 'monica03': 61.3, 'monica05': 61.8, 'saccadetest': 33.1, 'standard03': 75.8, 'standard05': 59.9, 'tv-ads01': 78.5, 'tv-ads02': 57.7, 'tv-news05': 60.5, 'tv-news09': 51.7, 'tv-sports02': 60.2, 'tv-sports05': 71.9}
traces with a mean below 100%: 45 of 45
with a border of four map pixels: human 59.56

##### [38]
seed + 0: reproduced             random NS.NF 100.023, NS.F 100.015, S.F 99.933

features, claim's seed: {'NS.NF': {'colour': '100.08', 'flicker': '100.03', 'intensity': '100.03', 'orientation': '99.94', 'motion': '99.99'}, 'NS.F': {'colour': '100.02', 'flicker': '99.99', 'intensity': '99.97
[... 134 more lines not kept]
```

```
##### [60]
main: A, R, 530 px, frame refresh                    reproduced             salience 83.24, best feature 93.02; margin in NS.F and S.F +9.07, +19.89
[valid] b: blinks left out                           reproduced             salience 83.02, best feature 92.85; margin in NS.F and S.F +8.98, +19.56
[border] b: gaze in the border left out              reproduced             salience 82.47, best feature 92.77; margin in NS.F and S.F +9.70, +19.83
[feature maps] b: features integrated                reproduced             salience 83.24, best feature 86.87; margin in NS.F and S.F +1.41, -4.82
[implementation] M: 12 features, equal weight        reproduced             salience 80.92, best feature 91.98; margin in NS.F and S.F +10.60, +20.39
[implementation] T: competition across categories    reproduced             salience 85.72, best feature 93.02; margin in NS.F and S.F +6.22, +16.03
[clips] a: selection B                               reproduced             salience 84.23, best feature 92.94; margin in NS.F and S.F +7.66, +18.81
[clips] b, in part: 31 clips, 93 traces              reproduced             salience 86.68, best feature 94.45; margin in NS.F and S.F +7.46, +19.75
[clips] b: all 235 traces, NS.NF only                reproduced             salience 86.68, best feature 94.45; margin in NS.F and S.F 

by observer, salience and best feature: {'CZ': (81.3, 90.5), 'JA': (82.4, 89.5), 'JZ': (84.0, 91.9), 'RC': (89.1, 95.0)}

##### [63]
main: A, R, 530 px, frame refresh                    reproduced             intensity minus salience NS.NF +12.57, NS.F +17.08, S.F +33.44
[valid] b: blinks left out                           reproduced             intensity minus salience NS.NF +12.77, NS.F +17.21, S.F +33.63
[border] b: gaze in the border left out              reproduced             intensity minus salience NS.NF +13.11, NS.F +17.58, S.F +33.03
[feature maps] b: features integrated                reproduced             intensity minus salience NS.NF +11
[... 149 more lines not kept]
```

**Agent calls Bash**

```bash
. $TMPDIR/dev/env.sh; cat > text.py <<'E'
import json, os, re
from edit_code import E, load, save, put, src
E
cat > text.py <<'E'
import json, os
E=os.environ["ENTRY"]
load=lambda n: json.load(open(f"{E}/{n}"))
def save(nb,n): json.dump(nb,open(f"{E}/{n}","w"),indent=1,ensure_ascii=False); open(f"{E}/{n}","a").write("\n")
src=lambda c:"".join(c["source"])
def put(i,s): c[i]["source"]=s.strip("\n").splitlines(True)
def rep(i,*prs):
    s=src(c[i])
    for a,b in prs:
        assert s.count(a)==1,(i,s.count(a),a); s=s.replace(a,b)
    put(i,s)
n="reproduce_itti_2006.ipynb"; nb=load(n); c=nb["cells"]
s=src(c[0]); a=s.index("**Second notebook.**"); b=s.index("| Claim | Data | Status |")
put(0,s[:a]+"""**Other notebooks.** `foveation_itti_2006.ipynb` repeats the criteria on the same 45 traces with other choices for the foveation constant.
`readings_itti_2006.ipynb` does so on shorter runs for the pyramid levels, the refresh, the onset and the brightness of the photograph. No outcome is
decided in either.

"""+s[b:])
put(10,"""
With four levels, the view printed in Figure 4b (640 pixels wide, as NS.F) fits best when the coarsest level is reached at 400 pixels, and the views of
Figure 3 (1024 wide, as S.F) fit best at 600 to 800. No single distance is best for both figures. The maps printed in Figures 4b and 4c fit slightly
better at 530 and 640 pixels than at 400.

The paper has one constant K (equation 2, "a scaling constant"), so the main setting uses one distance for both variants. It is 530 pixels, reading (b) of
the claims file's [K]. This is an assumption. Of the distances tried, 530 has the smallest misfit when the two figures weigh the same, and 600 when the
five views do; 400, reading (a), is worse under both weightings. This is the third setting this notebook has had. The first was 400 pixels in both
variants. The second, half the diagonal of the input, was 400 in NS.F and 640 in S.F, which is two constants. Both changes were made after scores were known.
400 and 640 pixels in both variants, and the two-constant setting, are run on the same 45 traces in `foveation_itti_2006.ipynb`. One outcome depends on the
choice, intensity-least-affected.

`R` fits the three printed maps better than `M`, and `T` fits slightly better than `R`. `T` stays a reading, as the Methods describe no such step.
""")
s=src(c[17]); a=s.index("The input is updated once")
put(17,s[:a]+"""The input is updated once per video frame (the claims file's [refresh] b), and the coarsest level of the foveation is reached at 530 pixels from the
disc in both variants. S.F uses the photograph at its printed brightness: the paper says the one used was slightly darker, not by how much. The rectangle
drawn on it is filled in, and beyond its edge the view is grey. In S.F the leaky integrators stay in the coordinates of the view, so they move with the
eye. This is an assumption: the paper speaks of "an eye-centred representation" and of "smearing of the saliency map during saccades", and does not say
in which frame the integrators are.
""")
put(19,"""
### The other readings

The open details that the claims file names are changed one at a time: here the valid samples, the border, the feature maps, the implementation and the
clips, and in the other two notebooks the foveation constant, the pyramid levels, the refresh, the onset and the photograph. Every clip that occurs in
one of the 19 selections is scored in all three variants (31 clips, 93 traces). All 235 traces are scored in NS.NF only: NS.F and S.F need one run of the
model per trace, not per clip, which would not fit the time limit.
""")
put(33,"""
**Result: partially reproduced.** With foveation the human score is 78.51% against 100.01% at random, lower in 72.9% of untied samples and
in all 45 trace means. It is 3.3 points below the paper's 81.85%, outside the tolerance of 1.82. The outcome depends on the model: with the competition across
categories (T), which fits the printed maps slightly better than R, the score is 81.37%, within tolerance. It also depends on the clips: 10 of the 19 selections
are within tolerance, as are the 31 clips together (81.17%). Selection A was drawn before any score was computed. The other foveation constants, in
`foveation_itti_2006.ipynb`, give 77.06% (400 pixels) and 79.27% (640), both outside.
""")
put(36,"""
**Result: partially reproduced.** With shifted, embedded and foveated input the human score is 61.06% against 100.04% at random, lower in 82.5%
of untied samples and in all 45 trace means. The order and test hold, and the score is 16.2 points below the paper's 77.24% (tolerance 2.28).
No reading comes near: those here give 60.56 to 64.92%, and the 19 selections 59.13 to 65.90%. The other foveation constants give 56.33% (400 pixels)
and 63.63% (640) in `foveation_itti_2006.ipynb`. A darker photograph moves the score by less than one point in `readings_itti_2006.ipynb`. The cause of the low
score is not found. The map of S.F fits Figure 4c less well (correlation 0.825) than that of NS.NF fits Figure 4a (0.906), so part of the difference may lie in how the
embedded input is processed.
""")
put(39,"""
**Result: reproduced.** Under the claim's seed the random scores are 100.023, 100.015 and 99.933% for NS.NF, NS.F and S.F, all
within 0.1 points of the paper's 99.97, 100.05 and 99.94%. The outcome depends on the seed: under the seed plus 1000, NS.NF is at 100.074%, 0.104 from
the paper's value. Every row above uses the claim's own draw. All readings here are within tolerance, and 2 of the 19 selections are not. The runs of
15 traces in the other notebooks are not either, as they have a third of the samples or fewer. The score at uniformly random places is 100% on average by construction,
so this claim checks the sampling and the size of its noise and not the model: the standard error is about 0.04 points, and the tolerance is 0.1.
""")
put(42,"""
**Result: reproduced.** Foveation lowers the human score by 4.72 points (83.24 to 78.51%; the paper has 5.66), with NS.F lower in
81.0% of untied samples (p below 1e-300), in all 45 trace means and for every observer. All readings here agree (3.94 to 5.52 points), and so do all 19 selections. The
control limits what this means: with gaze taken from another clip, foveation lowers the score by 4.18 points, against 5.22 with the
right gaze on the same frames. Most of the gain is therefore not a better match to where people looked in that clip.
""")
put(45,"""
**Result: reproduced.** The scores are ordered as in the paper, 83.24, 78.51 and 61.06%. S.F is lower than NS.NF in 73.7% and than
NS.F in 67.9% of untied samples (p below 1e-300), and than each in all 45 trace means. All readings here and all 19 selections agree. The step from NS.F to S.F is
17.5 points, against 4.6 in the paper. The control limits what this means: with gaze from another clip, S.F is still 11.11 points below NS.F, against 20.46
with the right gaze, and 15.29 points below NS.NF, against 25.68. More than half of the gain over NS.NF comes with gaze that has nothing to do with the clip.
""")
put(51,"""
**Result: not reproduced.** The human-derived map scores 76.34% here, and S.F scores 61.06%, better than the map. NS.NF
(83.24%) and NS.F (78.51%) lie between the map and chance. The fraction is 1.646 against 0.476. The lowest human-derived score of any reading,
70.43%, is still above the highest S.F score of any reading or selection here, 65.90%, so no combination puts S.F between them. All 19 selections, each with its own
human-derived score, give the same outcome. Both ends differ from the paper: the human-derived map predicts worse than printed and S.F better.
""")
put(54,"""
**Result: reproduced.** The share of human samples in the bins from 0 to 75% is 0.441, 0.506 and 0.731 in NS.NF, NS.F and S.F,
against 0.186, 0.183 and 0.228 for random samples. The difference grows, 0.255, 0.323 and 0.503, and random samples are more concentrated
at 100% in each variant (0.592, 0.594 and 0.421 against 0.447, 0.406 and 0.210). All readings here and all 19 selections agree. The control limits what this
means: with gaze from another clip the difference is smaller but also grows, 0.104, 0.178 and 0.279, against 0.261, 0.335 and 0.572 on the same frames with the right gaze.
""")
put(58,"""
**Result: partially reproduced.** All 15 human scores are below the random ones, each with p below 1e-10 and with 60 to 82% of untied
samples on that side. Three of the 15 are within tolerance of Table 1 (flicker in NS.NF; flicker and motion in NS.F), so the
values do not match. All readings here and all 19 selections agree. In `readings_itti_2006.ipynb` the 240 Hz refresh gives an NS.F motion score above chance, but that run
cannot test motion: the video does not change between most of its inputs, so the motion map is empty or driven by the moving fovea. It is given no weight.
""")
put(61,"""
**Result: reproduced.** In NS.NF salience scores 83.24% and the best feature, motion, 93.02%. All readings and all 19 selections agree, and so
does each observer. The margin is 9.07 points in NS.F and 19.89 in S.F. Part of it is the temporal integration that only the salience map
has: with the features integrated in the same way, the best NS.NF feature is at 86.87%, the NS.F margin is 1.41 points, and in S.F a
feature is 4.82 points better than salience.
""")
rep(64,("12.57, 18.39 and 30.99","12.57, 17.08 and 33.44"))
put(67,"""
**Result: reproduced.** Foveation lowers the flicker score by 6.08 and the orientation score by 3.11 points (75.7 and 61.4%
of untied samples lower, p below 1e-300), against changes of +0.14 for colour, -0.22 for intensity and -1.13 for motion. The paper has 6.58
and 6.78 points against at most 1.72. All readings here and all 19 selections agree. The 240 Hz refresh in `readings_itti_2006.ipynb` differs, by a motion score that run
cannot measure (see table1-features-above-chance), and is given no weight.
""")
put(70,"""
**Result: not reproduced.** The mean intensity score changes little, by -0.22 points (95.81 to 95.59%), where the paper has -0.36.
But NS.F is lower in 67.3% of untied samples and in 43 of 45 trace means, and the sign test gives p below 1e-300, where the
paper prints p at or above 0.1. Every reading above gives p below 1e-300, and so does each of the 19 selections. With about 320,000 samples the test detects any consistent
shift, however small.
""")
put(73,"""
**Result: partially reproduced.** From NS.F to S.F flicker improves by 6.63 and motion by 4.34 points, and colour becomes worse by 1.08, as in the
paper in sign (2.72, 1.90 and 2.41). Intensity and orientation improve, by 1.08 and 3.90 points, where the paper has them slightly worse. For flicker and motion most
samples are higher in S.F (52.6 and 58.7% of untied ones), so the two improvements are changes of the mean and not of most samples. All readings here and all 19 selections give
the same outcome.
""")
put(77,"""
**Result: reproduced.** The variant has an effect on salience (F = 42,480) and on each feature (F from 324 for intensity to
17,852 for flicker), the largest p being 2e-141. All readings on whole clips and all 19 selections agree. The runs of 160 and 300 frames in `readings_itti_2006.ipynb` have
about a tenth of the samples or fewer and miss the bound for a feature, with and without a changed reading, so this comes from the subset. The samples are not
independent: on the 45 trace means, salience, flicker and orientation differ (p = 4e-16, 6e-07 and 0.01), and colour, intensity and motion do not (p = 0.58, 0.65 and 0.05).
""")
put(80,"""
**Result: reproduced.** Under the claim's seed no feature is affected (p from 0.49 to 0.96), and each F is far below the human one.
Every reading and all 19 selections give the same outcome under that seed. Another draw can give the other outcome by chance: the five seeds on selections A and B
are printed above, with the number of the 25 draws on A in which a feature has p below 0.05, against 5.7 expected for five tests. The claim is therefore
marked as sensitive to the seed. The random scores are expected to show no effect of the variant, because their mean is 100% by construction.
""")
put(83,"""
**Result: reproduced, and fragile.** Intensity is the least affected feature (F = 324) and colour the second (361), with the other three above 4,800.
The two are close, where the paper has colour far above intensity (1,015 and 32), so "a far second" does not hold here. What the order depends on:

- **The foveation constant.** On the same 45 traces, one constant of 530 pixels (above) or 640 pixels gives the paper's order, and 400 pixels gives the reverse
  (colour 339, intensity 498). Two constants, 400 in NS.F and 640 in S.F, give the paper's order. The runs at 400 and 640 are in `foveation_itti_2006.ipynb`.
- **The clips.** 11 of the 19 selections give the paper's order and 8 the reverse, as do the 31 clips together (colour 137, intensity 988).
- **The traces.** With one trace per clip, two of the three ways to take it give the reverse at 530 pixels. The first of them is the only run at 530 pixels that
  the earlier version of these notebooks had. Two of the four observers, JZ and RC, give the reverse.
- **The feature maps.** Read after temporal integration, colour is lowest.

The first version of this notebook used 400 pixels in both variants and recorded the claim as not reproduced. The second used the two constants and recorded it
as reproduced. The verifier objected that the paper has one constant, and would record it as not reproduced. The constant is now one, chosen by its fit to
Figures 3 and 4b together, and the outcome stays reproduced. That intensity and colour are the two least affected features holds under every reading and selection.
""")
s=src(c[86]); 
def r86(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
a=s.index("The paper's main finding holds here"); b=s.index("**How the analysis differs")
s=s[:a]+"""The paper's main finding holds here: the score at gaze improves from the raw clips to foveated and to shifted and embedded input, in all 45 traces at each step.
The size of the last step does not, nor does the place of the model relative to human observers. The control with gaze from another
clip shows that much of the improvement does not depend on where people looked in that clip. Over the 19 selections of clips, four outcomes change:
table1-nsnf-salience, table1-nsf-salience and intensity-least-affected with the clips, and table1-random-at-chance with the noise of the draw.
intensity-least-affected also depends on the foveation constant, and is reversed at 400 pixels.

"""+s[b:]
r86("taken from the laboratory's later toolkit, and","taken from the laboratory's toolkit (iNVT), which the paper does not cite, and")
r86("""chosen on the map printed in Figure 4a.""","""chosen on the map printed in Figure 4a. `T` fits
  that map better still (0.936 against 0.906) and is a reading.""")
a=s.index("- The coarsest level of the foveation"); b=s.index("- The input follows the eye once")
s=s[:a]+"""- The paper gives no foveation constant. One is assumed for both variants, with the coarsest level at 530 pixels, which fits Figures 3 and 4b together better
  than 400. It was chosen after scores were known. 400 and 640 pixels, and a two-constant setting, are in `foveation_itti_2006.ipynb`.
- In S.F the leaky integrators move with the eye. The paper does not say in which frame they are.
"""+s[b:]
r86("run on a subset in the second notebook, and","run on a subset in `readings_itti_2006.ipynb`, and")
r86("the brightness are in the second notebook.","the brightness are in `readings_itti_2006.ipynb`.")
put(86,s)
save(nb,n)
left=[(i,l) for i,x in enumerate(c) for l in src(x).split("\n") if "second notebook" in l or "half the diagonal" in l.lower() or "rather" in l or "—" in l]
print(left)

n="readings_itti_2006.ipynb"; nb=load(n); c=nb["cells"]
put(0,"""
# Itti (2006): readings of the pyramid levels, the photograph, the refresh and the onset

Another notebook of this entry. `reproduce_itti_2006.ipynb` tests the claims under the main setting: the coarsest level of
the foveation is reached at 530 pixels in both NS.F and S.F, the input follows the eye once per video frame, and the photograph is used
at its printed brightness. This notebook repeats the criteria with those choices changed, and with the clip starting at another sample of the trace. It uses the same data (CRCNS eye-1,
`unversioned`, doi:10.6080/K0TD9V7F), the same selection A of clips, and for each claim the same random locations. The foveation constant has its own notebook,
`foveation_itti_2006.ipynb`.

No outcome is decided here. The tables show how far each outcome depends on the choice.
""")
put(2,"""
## The runs

These runs use one trace per clip and its first 300 frames. The 240 Hz refresh, which costs eight times as much as the frame refresh, uses the first 160. Each reading is
compared with a run on the same frames of the same traces at the same foveation constant: 530 pixels, the main setting, for the levels and the photograph, and 400 pixels, the
claims file's [K] a, for the onset and the refresh.
""")
put(6,"""
### What the numbers show

- **Pyramid levels.** With five levels at 530 pixels, NS.F scores 76.09% and S.F 52.32%, against 77.64 and 57.18% with four. No outcome changes.
- **Photograph.** At 0.8 and 0.5 of the printed brightness S.F scores 57.55 and 58.00%, against 57.18% on the same frames. No outcome changes against that run, and brightness does
  not explain the low score.
- **Onset.** Dropping 260 or 289 samples in place of 270 changes no outcome against the same frames at 400 pixels.
- **Short runs.** With 160 or 300 frames per trace, table1-random-at-chance and table2-variant-affects-human-scores miss their bounds with and without a changed reading, and
  with 300 frames intensity-least-affected is not reproduced at 530 pixels either (colour 3, intensity 37). These differ from the outcomes on the 45 whole traces. They come from the subset
  of the samples, so these runs show what a reading changes and not what the outcome is.
""")
save(nb,n)
print([(i,l) for i,x in enumerate(c) for l in src(x).split("\n") if "first notebook" in l or "main setting" in l])

n="foveation_itti_2006.ipynb"; nb=load(n); c=nb["cells"]
put(0,"""
# Itti (2006): the foveation constant

Another notebook of this entry. The paper's equation 2 has one scaling constant K and gives no value. `reproduce_itti_2006.ipynb` tests the claims with the coarsest level of
the foveation reached at 530 pixels from the 2 degree disc in both NS.F and S.F. This notebook repeats the criteria on the same 45 traces (CRCNS eye-1, `unversioned`,
doi:10.6080/K0TD9V7F, selection A), with the same random locations, under three other settings:

- 400 pixels in both variants, the claims file's reading (a), the best fit to Figure 4b;
- 640 pixels in both variants, in the range that fits Figure 3 (600 to 800 pixels). It is beyond the 600 pixels that the claims file reads from Figure 2;
- 400 pixels in NS.F and 640 in S.F, half the diagonal of each input. This fits each figure best but is two constants, which the paper does not have.

No outcome is decided here.
""")
put(2,"""
## The runs

NS.NF has no foveation and is run once. The last three settings of the table are the same runs cut to one trace per clip (15 traces), to show what such a subset can tell.
""")
put(7,"""
### What the numbers show

- **One outcome depends on the constant.** intensity-least-affected is not reproduced at 400 pixels (colour 339, intensity 498) and reproduced at 640 (intensity 276, colour 354)
  and with two constants (intensity 246, colour 361). At 530 pixels, in the first notebook, intensity has 324 and colour 361. The F of intensity falls as the distance grows, because
  the S.F intensity score moves towards that of NS.NF, while the F of colour hardly changes.
- **A third of the traces is not enough to tell.** With one trace per clip, intensity-least-affected is not reproduced under any of the settings, also where the 45 traces give the
  paper's order. The earlier run at 530 pixels had only these 15 traces.
- **The salience scores.** NS.F scores 77.06% at 400 pixels and 79.27% at 640, below the tolerance of table1-nsf-salience, which starts at 80.03%. S.F scores 56.33% and 63.63%,
  against 77.24% in the paper.
- **All other claims** have the same outcome on the 45 traces under the three settings as at 530 pixels.
""")
save(nb,n)
E
python3 text.py; sed -n 60,75p o3.txt | cut -c1-200
python3 $TMPDIR/dump.py $ENTRY/readings_itti_2006.ipynb 7 10; python3 $TMPDIR/dump.py $ENTRY/reproduce_itti_2006.ipynb 7 9 | head -30
```

```
[(9, 'print("half the diagonal of the input:", int(np.hypot(640, 480) / 2), "pixels in NS.F and Figure 4b,", int(np.hypot(1024, 768) / 2), "in S.F and Figure 3")'), (10, 'variants. The second, half the diagonal of the input, was 400 in NS.F and 640 in S.F, which is two constants. Both changes were made after scores were known.'), (82, 'print("\\nselection A, one trace per clip (three ways to take it, the first being that of the second notebook)")')]
[(0, 'Another notebook of this entry. `reproduce_itti_2006.ipynb` tests the claims under the main setting: the coarsest level of'), (1, 'A = found[S.rng("valid-sample-count").permutation(len(found))[0]]                # selection A of the first notebook'), (2, 'compared with a run on the same frames of the same traces at the same foveation constant: 530 pixels, the main setting, for the levels and the photograph, and 400 pixels, the'), (3, 'main = run(("NS.F", "S.F"), limit=300)                                           # 530 pixels, the main setting'), (4, '    "530 px (main setting), 300 frames": (M300, {}),')]
  mean human score, intensity: NS.NF 95.81, NS.F 95.64, S.F 94.62 ; colour: NS.NF 95.30, NS.F 95.45, S.F 96.52

half the diagonal: 400 px in NS.F, 640 in S.F
  observer CZ order by F: intensity 65 < colour 212 < motion 1104 < orientation 1657 < flicker 4159
  observer JA order by F: intensity 22 < colour 122 < motion 310 < orientation 1403 < flicker 2981
  observer JZ order by F: colour 95 < intensity 99 < orientation 969 < motion 989 < flicker 3957
  observer RC order by F: colour 3 < intensity 103 < motion 912 < orientation 1187 < flicker 3134
  mean human score, intensity: NS.NF 95.81, NS.F 95.45, S.F 94.62 ; colour: NS.NF 95.30, NS.F 95.43, S.F 96.52

##### [6]
table1-nsnf-salience
[K] a: one constant, 400 px                          partially_reproduced   human 83.24, random 99.98, human below random in 0.687 of 319463, p 0.0e+00
one constant, 640 px                                 partially_reproduced   hu
[... 39 more lines not kept]
```

**Agent calls Bash**

```bash
. $TMPDIR/dev/env.sh; python3 - <<'E'
import json,os
E=os.environ["ENTRY"]
def edit(f,prs):
    s=open(f).read()
    for a,b in prs:
        assert s.count(a)==1,(f,s.count(a),a); s=s.replace(a,b)
    open(f,"w").write(s)
nbp=f"{E}/reproduce_itti_2006.ipynb"; nb=json.load(open(nbp)); c=nb["cells"]
def rep(i,a,b):
    s="".join(c[i]["source"]); assert s.count(a)==1,(i,a); c[i]["source"]=s.replace(a,b).splitlines(True)
rep(10,"The maps printed in Figures 4b and 4c fit slightly\nbetter at 530 and 640 pixels than at 400.","With `R` and `T`, the maps printed in\nFigures 4b and 4c fit slightly better at 530 and 640 pixels than at 400.")
rep(8,"foveation constant to Figure 4b.","foveation constant to Figure 4b. The fit of one constant to both figures was added after the second round.")
rep(82,"the first being that of the second notebook","the first being that of the other notebooks")
json.dump(nb,open(nbp,"w"),indent=1,ensure_ascii=False); open(nbp,"a").write("\n")
edit(f"{E}/README.md",[
("Foveation improves the score in every trace, and shifting improves it further in 43 of 45.","Foveation improves the score in every one of the 45 traces, and so does shifting."),
("and every open detail named by the claims file is run as a reading. The foveation constant is not given in the\npaper; the one used fits its Figures 3 and 4b.","and the open details named by the claims file are run as readings. All 235 traces are run only on the raw clips,\nand some readings only on short runs. The paper has one foveation constant and does not give it. The one used puts the coarsest\nlevel at 530 pixels from the fovea in both variants, a compromise: Figure 4b fits 400 pixels best and Figure 3 fits 600 to 800. The first version\nof this entry used 400 pixels, and the second 400 on the foveated clips and 640 on the shifted ones. Both changes were made after scores were known."),
("Two outcomes depend on the clips: the score on raw clips, and the feature least affected\nby variant, which also depends on the foveation constant.","Three outcomes depend on the clips: the scores on raw and on\nfoveated clips, and the feature least affected by variant. The last also depends on the foveation constant: it is not reproduced with 400 pixels.\nThe two claims on random scores depend on the random draw."),
("- `reproduce_itti_2006.ipynb`: the analysis. It takes about 52 minutes on four processors, nearly all of it running the model.\n","- `reproduce_itti_2006.ipynb`: the analysis. It takes just under an hour on four processors, nearly all of it running the model.\n- `foveation_itti_2006.ipynb`: the same criteria on the same traces with other foveation constants. It decides no outcome.\n"),
("- `readings_itti_2006.ipynb`: the same criteria with other choices for the foveation constant, the refresh, the onset and the\n  brightness of the photograph (about 55 minutes). It decides no outcome.","- `readings_itti_2006.ipynb`: the same criteria on short runs with other choices for the pyramid levels, the refresh, the onset and the\n  brightness of the photograph. It decides no outcome. Each notebook prints the time it took."),
])
edit(f"{E}/entry.yaml",[
("  runtime_minutes: 52\n- path: readings_itti_2006.ipynb\n  title: Itti (2006), readings of the foveation, the refresh, the onset and the photograph\n  runtime_minutes: 55","  runtime_minutes: 58\n- path: foveation_itti_2006.ipynb\n  title: Itti (2006), other values of the foveation constant\n  runtime_minutes: 42\n- path: readings_itti_2006.ipynb\n  title: Itti (2006), readings of the pyramid levels, the photograph, the refresh and the onset\n  runtime_minutes: 28")])
E
cat $ENTRY/README.md | sed -n 34,75p; cd $R; python tools/entry.py check entries/itti-2006 2>&1 | tail -15; for n in entries/itti-2006/*.ipynb; do executed/itti-2006/.venv/bin/python - $n <<'E'
import sys,nbformat; nbformat.validate(nbformat.read(sys.argv[1],4)); print("valid",sys.argv[1])
E
done; grep -rnE '\brather\b|—' entries/itti-2006/*.{md,py,ipynb,yaml}; date -u
```

**Agent calls Bash**

```bash
. $TMPDIR/dev/env.sh; cat > smoke2.py <<'E'
# the short-run notebook's own calls on 2 traces and a few frames, uncached, to catch code errors before the full run
import json, os, sys
sys.path.insert(0, os.environ["ENTRY"])
if __name__ == "__main__":
    import salience as S
    real = S.run_set
    S.run_set = lambda pairs, *a, **k: real(sorted(pairs, key=lambda p: p[0] != "standard03")[:2], *a, **{**k, "limit": 12})
    S.first_frames.__defaults__
    ff = S.first_frames; S.first_frames = lambda R, n: ff(R, 12)
    g = {"__name__": "nb"}
    for i, c in enumerate(json.load(open(os.environ["ENTRY"] + "/readings_itti_2006.ipynb"))["cells"]):
        if c["cell_type"] == "code":
            src = "".join(c["source"])
            print("#####", i, flush=True); exec(compile(src, f"c{i}", "exec"), g)
E
time timeout 300 $PY smoke2.py 2>&1 | cut -c1-200 | head -60; ls ~/.cache/uv 2>/dev/null | head -3; date -u
```

```
Foveation improves the score in every one of the 45 traces, and so does shifting. The scores do not match in size, and the human-derived map predicts
gaze less well than the paper reports. A control with gaze recorded on another clip shows that much of the improvement from
foveation and shifting does not depend on where people looked in that clip.

The model is written anew from the paper and the papers it cites. Details they leave open are assumptions, listed with their
source in `salience.py`, and the open details named by the claims file are run as readings. All 235 traces are run only on the raw clips,
and some readings only on short runs. The paper has one foveation constant and does not give it. The one used puts the coarsest
level at 530 pixels from the fovea in both variants, a compromise: Figure 4b fits 400 pixels best and Figure 3 fits 600 to 800. The first version
of this entry used 400 pixels, and the second 400 on the foveated clips and 640 on the shifted ones. Both changes were made after scores were known. The paper does not list its 15 clips: 19 selections fit its counts. The outcomes are those of one of
them, drawn with a seed, and the criteria are applied to all 19. Three outcomes depend on the clips: the scores on raw and on
foveated clips, and the feature least affected by variant. The last also depends on the foveation constant: it is not reproduced with 400 pixels.
The two claims on random scores depend on the random draw.

Checks of the data against their description: file headers, sampling rate against clip length, status codes, ranges, frame counts,
duplicate traces, and the start of the clip in a trace, which was compared with the eye positions shown in the paper's Figure 3.

The photograph that S.F needs is embedded in the author's copy of the paper, read from the Wayback Machine and checked by its hash.
The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/itti-2006-01.yaml`](../../attempts/itti-2
[... 12 more lines not kept]
```

```
##### 1
50 clips, 235 traces; frames in selection A: 13770
selection A: beverly03, beverly06, gamecube04, gamecube23, monica03, monica05, saccadetest, standard03, standard05, tv-ads01, tv-ads02, tv-news05, tv-news09, tv-sports02, tv-sports05 ; 45 traces, 15 i
##### 3
four levels, 400 and 530 px [2.2 min]
five levels, darker photograph, 530 px [2.2 min]
onsets, 400 px [2.3 min]
240 Hz, 400 px [2.4 min]
##### 4
samples per setting: {'530 px (main setting), 300 frames': 192, '[levels]: five levels, 530 px, 300 frames': 192, '[photograph] at 0.8, 530 px, 300 frames': 192, '[photograph] at 0.5, 530 px, 300 fram
human-derived score, reading (a) (i): 76.34

R reproduced, P partially reproduced, N not reproduced, - not testable in that run
   1 530 px (main setting), 300 frames
   2 [levels]: five levels, 530 px, 300 frames
   3 [photograph] at 0.8, 530 px, 300 frames
   4 [photograph] at 0.5, 530 px, 300 frames
   5 [K] a: 400 px, 300 frames
   6 [onset]: 260 samples dropped (header), 400 px
   7 [onset]: 289 samples dropped (paper), 400 px
[... 46 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,75p tools/entry.py; grep -n 'add_argument' tools/entry.py; tail -60 tools/entry.py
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
[... 123 more lines not kept]
```

**Agent calls Bash**

```bash
. $TMPDIR/dev/env.sh; sed -n 188,226p $ENTRY/salience.py; cat > opt.py <<'E'
import sys,os; sys.path.insert(0,os.environ["ENTRY"])
import time, numpy as np, salience as S, cv2, numba as nb
F32=np.float32
@nb.njit(fastmath=True)
def blend2(up, s):
    n,h,w=up.shape[:3]
    out=np.empty((h,w,3),np.uint8)
    for j in range(h):
        r=s[j]; o=out[j]
        for i in range(w):
            l=min(int(r[i]),n-2)
            f=r[i]-F32(l); g=F32(1)-f
            a=up[l,j,i]; b=up[l+1,j,i]
            for q in range(3): o[i,q]=np.uint8(F32(0.5)+g*a[q]+f*b[q])
    return out
rng=np.random.default_rng(0)
movie=[]
for k,f in enumerate(S.decode(S.read_clip("standard03"))):
    movie.append(f)
    if k>40: break
ph=cv2.GaussianBlur(rng.integers(0,255,(1400,2048,3),dtype=np.uint8),(0,0),2)
def ups(self,rgb):
    up=np.empty((self.n,)+rgb.shape,np.uint8); up[0]=rgb; p=rgb
    for k in range(1,self.n):
        p=cv2.sepFilter2D(p,-1,S.K9,S.K9,borderType=cv2.BORDER_REPLICATE)[::2,::2].copy()
        cv2.warpAffine(p,np.array([[0.5**k,0,0],[0,0.5**k,0]]),(self.w,self.h),dst=up[k],flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE)
    return up
bad=tot=0; ta=tb=tu=0
for reach in (400,530,640):
    for W,H in ((640,480),(1024,768)):
        f=S.Foveator(W,H,reach)
        for k in range(0,40,4):
            img=movie[k] if W==640 else S.embed(movie[k],ph,(100+12*k,240))
            ex,ey=(100+12*k,200) if W==640 else (512,384)
            a=f(img,ex,ey); u=ups(f,img); s=f.s[H-ey:2*H-ey,W-ex:2*W-ex]
            b=blend2(u,s); bad+=int((a!=b).sum()); tot+=a.size
            if W>640:
                t=time.time(); f(img,ex,ey); ta+=time.time()-t; t=time.time(); u=ups(f,img); tu+=time.time()-t; t=time.time(); blend2(u,s); tb+=time.time()-t
print("differing",bad,"of",tot,"ms old",ta/30*1e3,"new ups",tu/30*1e3,"blend",tb/30*1e3)
E
$PY opt.py
```

```
pairs = [[q for q in itertools.combinations([k for k in frames if category(k) == c], 2)
              if all(lo <= frames[k] <= hi and len(first_three(traces, k, observers)) == 3 for k in q)] for c in cats]
    n = lambda ps: sum(frames[k] for q in ps for k in q)         # noqa: E731
    left = collections.defaultdict(list)
    for ps in itertools.product(*pairs[:3]):
        left[n(ps)].append(ps)
    out = []
    for qs in itertools.product(*pairs[3:]):
        for ps in left.get(total - frames["saccadetest"] - n(qs), ()):
            c = [k for q in ps + qs for k in q]
            if min(frames[k] for k in c) == lo and max(frames[k] for k in c) == hi:
                out.append(tuple(sorted(c + ["saccadetest"])))
    return sorted(out)


# ------------------------------------------------------------------ filters
F32 = nb.float32


@nb.njit(fastmath=True, cache=False)
[... 21 more lines not kept]
```

**Agent calls Bash**

```bash
. $TMPDIR/dev/env.sh; cat > prof2.py <<'E'
import sys,os; sys.path.insert(0,os.environ["ENTRY"])
import time, cProfile, pstats, numpy as np, salience as S, cv2
if __name__=="__main__":
    fr=S.clip_frames(S.open_zip(1)); tr={k:v[1] for k,v in S.load_traces().items()}
    rng=np.random.default_rng(0); ph=cv2.GaussianBlur(rng.integers(0,255,(1400,2048,3),dtype=np.uint8),(0,0),2)
    t=tr["standard03","CZ"]; d={"CZ":rng.random((len(t),5),dtype=np.float32)}
    go=lambda n: S.score_clip("standard03","S.F",{"CZ":t},fr["standard03"],d,photo=ph,limit=n)
    go(3)
    a=time.time(); go(100); print("1 proc ms/frame",(time.time()-a)*10)
    p=cProfile.Profile(); p.runcall(go,100); pstats.Stats(p).sort_stats("tottime").print_stats(12)
E
$PY prof2.py | cut -c1-150; for i in 1 2 3 4; do $PY prof2.py | grep '1 proc' & done; wait; lscpu | grep -E 'Model name|Thread|Core|L2|L3'; date -u
```

```
1 proc ms/frame 46.27853870391846
         86210 function calls (86209 primitive calls) in 5.079 seconds

   Ordered by: internal time
   List reduced from 115 to 12 due to restriction <12>

   ncalls  tottime  percall  cumtime  percall filename:lineno(function)
      100    1.253    0.013    3.019    0.030 entries/itti-2006/salience.py:388(step)
      400    0.805    0.002    0.808    0.002 entries/itti-2006/salience.py:279(gauss_pyr)
     1200    0.706    0.001    0.712    0.001 entries/itti-2006/salience.py:378(_six)
      100    0.592    0.006    1.319    0.013 entries/itti-2006/salience.py:439(__call__)
      2/1    0.412    0.206    4.273    4.273 /tmp/claude-1001/dev/prof2.py:7(<lambda>)
      300    0.343    0.001    0.343    0.001 {sepFilter2D}
      600    0.200    0.000    0.216    0.000 entries/itti-2006/salience.py:368(compete)
      400    0.164    0.000    0.166    0.000 executed/itti-2006/.venv/lib/python3.13/site-packages/
     1017    0.124    0.000    0.124    0.000 {method 'copy' of 'numpy.ndarray' objects}
        1    0.121    0.121    0.124    0.124 entries/itti-2006/salience.py:431(__init__)
      300    0.113    0.000    0.113    0.000 {warpAffine}
      102    0.062    0.001    0.093    0.001 entries/itti-2006/salience.py:130(decode)

[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
. $TMPDIR/dev/env.sh; python3 - <<'E'
import json,os
E=os.environ["ENTRY"]; f=f"{E}/readings_itti_2006.ipynb"; nb=json.load(open(f)); c=nb["cells"]
def put(i,s): c[i]["source"]=s.strip("\n").splitlines(True)
src=lambda i:"".join(c[i]["source"])
put(3,'''N = 120                                                                          # frames per trace
run = lambda vs, photo=photo, **kw: S.run_set(one, traces, frames, photo, draws, vs, limit=N, **kw)
base = run(M.VARIANTS)                                                           # the main setting
lev5 = run(("NS.F", "S.F"), levels=5)
dark = {g: run(("S.F",), photo=(photo * g).astype(np.uint8)) for g in (0.8, 0.5)}
print("main setting, five levels, darker photograph", clock())
onset = {n: run(M.VARIANTS, onset=n) for n in (260, 289)}
print("onsets", clock())
hz = run(M.VARIANTS, refresh="sample")
print("240 Hz", clock())''')
s=src(4); a=s.index("human = M.human_scores")
put(4,'''cut = lambda R: S.first_frames(R, N)
B, H = cut(base), cut(hz)
settings = {
    "main setting": (B, {}),
    "[levels]: five levels": ({**B, **cut(lev5)}, {}),
    "[photograph] at 0.8 of its brightness": ({**B, **cut(dark[0.8])}, {}),
    "[photograph] at 0.5 of its brightness": ({**B, **cut(dark[0.5])}, {}),
    "[onset]: 260 samples dropped (header)": (cut(onset[260]), dict(onset=260)),
    "[onset]: 289 samples dropped (paper)": (cut(onset[289]), dict(onset=289)),
    "[refresh] a: 240 Hz in all variants": (H, {}),
}
'''+s[a:])
s=src(8)
s=s.replace("B160","B").replace("H160","H").replace("first 160 frames","first 120 frames").replace("for n in list(settings)[-2:]:","for n in (\"main setting\", \"[refresh] a: 240 Hz in all variants\"):")
put(8,s)
json.dump(nb,open(f,"w"),indent=1,ensure_ascii=False); open(f,"a").write("\n")
E
cat > ex2.py <<'E'
import json,os,sys
sys.path.insert(0,os.environ["ENTRY"])
if __name__=="__main__":
    g={"__name__":"nb"}
    for i,c in enumerate(json.load(open(os.environ["ENTRY"]+"/readings_itti_2006.ipynb"))["cells"]):
        if c["cell_type"]=="code": print("#####",i,flush=True); exec(compile("".join(c["source"]),f"c{i}","exec"),g)
E
date -u; $PY ex2.py > o2n.txt 2>&1; date -u; cut -c1-330 o2n.txt | head -150
```

```
Fri Dec 25 03:57:08 UTC 2026
Fri Dec 25 04:13:30 UTC 2026
##### 1
50 clips, 235 traces; frames in selection A: 13770
selection A: beverly03, beverly06, gamecube04, gamecube23, monica03, monica05, saccadetest, standard03, standard05, tv-ads01, tv-ads02, tv-news05, tv-news09, tv-sports02, tv-sports05 ; 45 traces, 15 in the shorter runs [2.9 min]
##### 3
main setting, five levels, darker photograph [6.3 min]
onsets [8.3 min]
240 Hz [16.2 min]
##### 4
samples per setting: {'main setting': 13917, '[levels]: five levels': 13917, '[photograph] at 0.8 of its brightness': 13917, '[photograph] at 0.5 of its brightness': 13917, '[onset]: 260 samples dropped (header)': 13918, '[onset]: 289 samples dropped (paper)': 13891, '[refresh] a: 240 Hz in all variants': 13917}
human-derived score, reading (a) (i): 76.34

R reproduced, P partially reproduced, N not reproduced, - not testable in that run
   1 main setting
   2 [levels]: five levels
   3 [photograph] at 0.8 of its brightness
   4 [photograph] at 0.5 of its brightness
   5 [onset]: 260 samples dropped (header)
   6 [onset]: 289 samples dropped (paper)
[... 133 more lines not kept]
```

**Agent calls Bash**

```bash
. $TMPDIR/dev/env.sh; sed -n '150,$p' o2n.txt | cut -c1-260; grep -n '160\|300 frames\|second notebook\|first notebook' <(python3 $TMPDIR/dump.py $ENTRY/reproduce_itti_2006.ipynb 0 90; python3 $TMPDIR/dump.py $ENTRY/foveation_itti_2006.ipynb 0 9; python3 $TMPDIR/dump.py $ENTRY/readings_itti_2006.ipynb 0 9) | cut -c1-250
```

```
[photograph] at 0.8 of its brightness                not_reproduced         change -0.23, NS.F lower in 0.715 of 13768, p 0.0e+00
[photograph] at 0.5 of its brightness                not_reproduced         change -0.23, NS.F lower in 0.715 of 13768, p 0.0e+00
[onset]: 260 samples dropped (header)                not_reproduced         change -0.23, NS.F lower in 0.712 of 13776, p 0.0e+00
[onset]: 289 samples dropped (paper)                 not_reproduced         change -0.23, NS.F lower in 0.715 of 13737, p 0.0e+00
[refresh] a: 240 Hz in all variants                  not_reproduced         change -0.23, NS.F lower in 0.715 of 13768, p 0.0e+00

shifting-feature-changes
main setting                                         partially_reproduced   S.F minus NS.F (share of samples lower): colour -0.79 (0.446, p 2e-37), flicker -9.64 (0.514, p 9e-04), intensity +0.73 (0.415, p 2e-88), orientation -1.64 (0.450, p 5e-32), motion -6.
[levels]: five levels                                partially_reproduced   S.F minus NS.F (share of samples lower): colour -0.85 (0.433, p 6e-56), flicker -11.47 (0.545, p 1e-25), intensity +0.62 (0.415, p 3e-88), orientation -1.84 (0.436, p 6e-52), motion -7
[photograph] at 0.8 of its brightness                partially_reproduced   S.F minus NS.F (share of samples lower): colour -0.78 (0.447, p 9e-36), flicker -9.75 (0.516, p 3e-04), intensity +0.81 (0.404, p 5e-115), orientation -0.44 (0.447, p 6e-36), motion -6
[photograph] at 0.5 of its brightness                partially_reproduced   S.F minus NS.F (share of samples lower): colour -0.78 (0.455, p 3e-26), flicker -9.85 (0.518, p 2e-05), intensity +0.80 (0.419, p 2e-82), orientation -0.11 (0.448, p 9e-35), motion -7.
[onset]: 260 samples dropped (header)                partially_reproduced   S.F minus NS.F (share of samples lower): colour -0.84 (0.437, p 3e-49), flicker -10.57 (0.531, p 9e-13), intensity +0.53 (0.420, p 3e-79), orientation -1.68 (0.451, p 1e-30), motion -6
[onset]: 289 sample
[... 55 more lines not kept]
```

**Agent calls Bash**

```bash
. $TMPDIR/dev/env.sh; python3 - <<'E'
import json,os
E=os.environ["ENTRY"]
def save(nb,f): json.dump(nb,open(f,"w"),indent=1,ensure_ascii=False); open(f,"a").write("\n")
f=f"{E}/readings_itti_2006.ipynb"; nb=json.load(open(f)); c=nb["cells"]
def put(i,s): c[i]["source"]=s.strip("\n").splitlines(True)
def rep(i,*prs):
    s="".join(c[i]["source"])
    for a,b in prs:
        assert s.count(a)==1,(i,s.count(a),a); s=s.replace(a,b)
    c[i]["source"]=s.splitlines(True)
put(2,"""
## The runs

These runs use one trace per clip and its first 120 video frames, about 4% of the samples of the main analysis. Each reading changes one thing in the main setting, and is
compared with the main setting on the same frames of the same traces.
""")
put(6,"""
### What the numbers show

- **Pyramid levels.** With five levels NS.F scores 76.57% and S.F 58.47%, against 78.35 and 63.78% with four. No outcome changes.
- **Photograph.** At 0.8 and 0.5 of the printed brightness S.F scores 64.45 and 65.23%, against 63.78% on the same frames. No outcome changes against that run, and brightness does
  not explain the low score.
- **Onset.** Dropping 260 samples in place of 270 changes no outcome. Dropping 289 changes one, table1-random-at-chance, which rests on differences of 0.1 points
  that so few samples cannot settle.
- **Refresh.** At 240 Hz four outcomes differ from the main setting on the same frames. NS.F scores 80.24% against 78.35%, which is just within the tolerance of table1-nsf-salience.
  Two rest on the motion score and are discussed below. In table2-variant-barely-affects-random no feature has p below 0.05, but the random F of intensity (2.29) exceeds
  the human one, which is only about 2 on these few samples.
- **Short runs.** With 120 frames per trace, table1-random-at-chance and table2-variant-affects-human-scores miss their bounds in the main setting too. This comes from the number of samples.
  A run of this size shows what a reading changes, and not what an outcome is.
""")
rep(9,("16,878 of 19,125 samples (88%), against 1,219 (6%)","12,661 of 14,340 samples (88%), against 964 (7%)"),("5,271 and 5,273 samples","4,028 and 4,030 samples"),
 ("101.12%","101.08%"),("and partially reproduced for foveation","and for foveation"),("at most 0.21 points","at most 0.25 points"),("by at most 3.2, with","by at most 3.5, with"))
save(nb,f)
f=f"{E}/reproduce_itti_2006.ipynb"; nb=json.load(open(f)); c=nb["cells"]
rep(33,("""`foveation_itti_2006.ipynb`, give 77.06% (400 pixels) and 79.27% (640), both outside.""","""`foveation_itti_2006.ipynb`, give 77.06% (400 pixels) and 79.27% (640), both outside. On the short runs of `readings_itti_2006.ipynb` the 240 Hz refresh gives 80.24%, just within
tolerance, against 78.35% on the same frames here."""))
rep(36,("by less than one point in `readings","by less than two points in `readings"))
rep(77,("The runs of 160 and 300 frames in `readings_itti_2006.ipynb` have\nabout a tenth of the samples or fewer","The runs of 120 frames in `readings_itti_2006.ipynb` have\nabout 4% of the samples"))
save(nb,f)
f=f"{E}/foveation_itti_2006.ipynb"; nb=json.load(open(f)); c=nb["cells"]
rep(7,("in the first notebook, intensity","in `reproduce_itti_2006.ipynb`, intensity")); save(nb,f)
s=open(f"{E}/entry.yaml").read(); s=s.replace("runtime_minutes: 28","runtime_minutes: 17"); open(f"{E}/entry.yaml","w").write(s)
E
cd $R; python tools/entry.py check entries/itti-2006; grep -nE '[Rr]ather|—' entries/itti-2006/*.ipynb; date -u
```

```
0 error(s)
Fri Dec 25 04:14:20 UTC 2026
```

**Agent**

Text is final and the checks pass. Starting the clean execution of all three notebooks. This is the long one, about 110 minutes, and it has to run serially from a fresh environment.

**Agent calls Bash**

```bash
python tools/entry.py all entries/itti-2006; date -u
```

```
Installed kernelspec registry-itti-2006 in executed/itti-2006/.venv/share/jupyter/kernels/registry-itti-2006
0 error(s)
pass  reproduce_itti_2006.ipynb  (3337 s)
pass  foveation_itti_2006.ipynb  (2400 s)
pass  readings_itti_2006.ipynb  (815 s)
Fri Dec 25 06:03:59 UTC 2026
```

**Agent**

All three notebooks passed (56, 40 and 14 minutes). Next I'm checking the clean outputs against the text and collecting the per-seed values for the record.

**Agent calls Bash**

```bash
. $TMPDIR/dev/env.sh; X=$R/executed/itti-2006
cat > outs.py <<'E'
import json,sys
nb=json.load(open(sys.argv[1]))
for i,c in enumerate(nb["cells"]):
    if c["cell_type"]=="code":
        print(f"\n##### [{i}]"); print("".join("".join(o.get("text",[])) for o in c["outputs"]))
E
$PY outs.py $X/reproduce_itti_2006.ipynb > f1.txt; $PY outs.py $X/foveation_itti_2006.ipynb > f3.txt; $PY outs.py $X/readings_itti_2006.ipynb > f2.txt
strip(){ grep -vE '^\s*$|min\]' $1 | sed 's/ of [0-9]*, p.*//'; }
echo "== diff NB1"; diff <(strip o1.txt) <(strip f1.txt) | grep '^[<>]' | grep -v 'seed +' | cut -c1-210 | head -60
echo "== diff NB3"; diff <(strip o3.txt) <(strip f3.txt) | cut -c1-200 | head; echo "== diff NB2"; diff <(strip o2n.txt | sed 's/^##### \([0-9]*\)$/##### [\1]/') <(strip f2.txt) | cut -c1-200| head
echo; grep -E '^seed \+' f1.txt | cut -c1-330; grep -n 'all 25\|draws in which' f1.txt; tail -3 f1.txt
```

```
== diff NB1
< SKIPPED 142
< samples per setting: {'main: A, R, 530 px, frame refresh': 320469, '[valid] b: blinks left out': 296268, '[border] b: gaze in the border left out': 310111, '[feature maps] b: features integrated': 320469, '[i
> samples per setting: {'main: A, R, 530 px, frame refresh': 320469, '[valid] b: blinks left out': 296268, '[border] b: gaze in the border left out': 310111, '[feature maps] b: features integrated': 320469, '[i
< [clips] b: all 235 traces, NS.NF only                reproduced             human 86.68, random 100.00, human below random in 0.663
> [clips] b: all 235 traces, NS.NF only                reproduced             human 86.34, random 100.12, human below random in 0.666
< all 25 draws of the main run: mean [100.002 100.015 100.001] SD [0.046 0.018 0.048] range [99.957 99.989 99.933] [100.081 100.041 100.068]
< draws in which all three are within 0.1 points of the paper's values: 20 of 25
> all 25 draws of the main run: mean [100.016 100.    100.   ] SD [0.039 0.043 0.043] range [99.957 99.902 99.908] [100.081 100.126 100.077]
> draws in which all three are within 0.1 points of the paper's values: 17 of 25
< [clips] b: all 235 traces, NS.NF only                reproduced             salience 86.68, best feature 94.45; margin in NS.F and S.F 
> [clips] b: all 235 traces, NS.NF only                reproduced             salience 86.34, best feature 93.77; margin in NS.F and S.F 
< all 25 draws of the main run: at least one feature with p < 0.05 in 10 ; expected by chance for five tests 5.7
> all 25 draws of the main run: at least one feature with p < 0.05 in 5 ; expected by chance for five tests 5.7
< selection A, one trace per clip (three ways to take it, the first being that of the second notebook)
> selection A, one trace per clip (three ways to take it, the first being that of the other notebooks)
== diff NB3
== diff NB2

seed + 0: partially_reproduced   human 83.24, random 99.98, human below random in 0.687 of 319463, p 0.0e+00
[... 45 more lines not kept]
```

**Agent calls Bash**

```bash
. $TMPDIR/dev/env.sh; cat > rec.py <<'E'
import yaml, os
R=os.environ["ENTRY"].split("/entries/")[0]; F=f"{R}/attempts/itti-2006-01.yaml"
raw=open(f"{R}/../../../../../tmp/claude-1001/dev/bak/itti-2006-01.yaml").read() if False else open("bak/itti-2006-01.yaml").read()
d=yaml.safe_load(raw)
dump=lambda x: yaml.safe_dump(x,sort_keys=False,width=110,allow_unicode=True)
print("round trip identical:", dump(d)==raw)
O={o["claim"]:o for o in d["outcomes"]}
RT=("Assumed, how features combine. The Methods add 12 feature maps; the cited Itti et al. (1998) first sums each category into a map that "
 "competes again. The latter (R) is the main reading because its map matches Figure 4a better (correlation 0.906 against 0.741). The Methods taken "
 "literally (M) and a further competition across categories (T, Figure 1 legend) are shown. T fits Figure 4a better still (0.936), and stays a reading "
 "because the Methods describe no such step.")
KT=("Assumed, [K]. One constant for both variants, as equation 2 has, with the coarsest level at 530 pixels from the disc, reading (b) of the claims file. "
 "The paper gives no value. The view printed in Figure 4b fits 400 best and those of Figure 3 fit 600 to 800. Of the distances tried, 530 has the smallest "
 "misfit to the two figures weighted equally (9.37 grey levels, against 10.50 at 400). It is the third setting used, after 400 in both variants and 400 in NS.F "
 "with 640 in S.F, and was chosen after scores were known. 400 and 640 in both variants, and the two constants, are run on the same 45 traces in "
 "foveation_itti_2006.ipynb")
RF=("[refresh] b. The input follows the eye once per video frame (Figure 4 legend, 'before processing each frame'). The 240 Hz refresh is run in all three "
 "variants on the first 120 frames of one trace per clip")
PH=("Assumed, [photograph]. It is the one embedded in the author's PDF, at its printed brightness, with the drawn rectangle filled in; beyond its edge the view is "
 "grey. The paper says the one used was slightly darker. At 0.8 and 0.5 of the brightness, on the first 120 frames of one trace per clip at the main setting, the outcome is that "
 "of the same frames at the printed brightness.")
IN=("Assumed, the leaky integrators of S.F stay in the coordinates of the shifted view, so they move with the eye. The paper speaks of 'an eye-centred representation' "
 "(Input shifting and embedding) and of 'smearing of the saliency map during saccades', and does not say in which frame the integrators are. The other reading was not run.")
same=", with the same outcome."
Kt={"table1-nsf-salience":". They give 77.06% at 400 pixels and 79.27% at 640, the same outcome.",
 "table1-sf-salience":". They give 56.33% at 400 pixels and 63.63% at 640, the same outcome.",
 "intensity-least-affected":". 400 pixels in both gives not reproduced (colour 339, intensity 498). 640 in both (intensity 276, colour 354) and the two constants (intensity 246, colour 361) give reproduced."}
Rt={"table1-random-at-chance":". It misses the tolerance for S.F, as the main setting does on the same frames.",
 "table1-nsf-salience":". It gives 80.24%, just within the tolerance, against 78.35% in the main setting on the same frames.",
 "table1-sf-salience":". It gives 60.32%, against 63.78% in the main setting on the same frames, the same outcome.",
 "table1-features-above-chance":". There NS.F motion scores 101.08%, above chance. That is not a test of motion in the video, as the map is empty or driven by the moving fovea between video frames, and is given no weight.",
 "foveation-improves-flicker-orientation":". It gives not reproduced through the same motion score, which is given no weight.",
 "table2-variant-affects-human-scores":". It misses the bound for some features, as the main setting does on the same frames.",
 "table2-variant-barely-affects-random":". It gives not reproduced on those few samples. No feature has p below 0.05, but the random F of intensity (2.29) is above the human one (about 2).",
 "intensity-least-affected":". It gives the paper's order, as the main setting does on the same frames."}
for n,o in O.items():
    dv=[]
    for x in o.get("deviations",[]):
        if x.startswith("Assumed, how features"): x=RT
        elif x.startswith("Assumed, [K]"): x=KT+Kt.get(n,same)
        elif x.startswith("[refresh] b"): x=RF+Rt.get(n,same)
        elif x.startswith("Assumed, [photograph]"): dv.append(PH); x=IN
        elif x.startswith("Selection A of 19") and n=="table1-nsf-salience": x=x.replace("The criterion is applied to all 19, with the same outcome.","The criterion is applied to all 19. 10 give reproduced and 9 partially reproduced."); assert "10 give" in x
        elif x.startswith("Selection A of 19") and n=="intensity-least-affected": x=x.replace("14 give reproduced and 5 not","11 give reproduced and 8 not"); assert "11 give" in x
        elif n=="intensity-least-affected" and "(b) give not reproduced" in x: x=x.replace("colour 72, intensity 1,515","colour 84, intensity 1,836"); assert "1,836" in x
        dv.append(x)
    if "deviations" in o: o["deviations"]=dv
ph=" This claim uses the photograph, an outside input; the gaze and the clips are the data set's."
N=lambda c,t: O[c].__setitem__("notes",t)
O["table1-random-at-chance"]["measured"]=[100.023,100.015,99.933]
N("table1-random-at-chance","Under the claim's seed the random scores are 100.023, 100.015 and 99.933% for NS.NF, NS.F and S.F, all within 0.1 points of the paper's 99.97, 100.05 and 99.94%. One of the five seeds gives 100.074% for NS.NF, 0.104 from the paper's value, so the outcome depends on the seed; 17 of all 25 draws are within tolerance. By seed (claim's, +1000 to +4000), NS.NF 100.023, 100.074, 99.970, 99.982, 100.038; NS.F 100.015, 100.051, 100.054, 99.998, 99.981; S.F 99.933, 99.987, 99.984, 100.034, 99.989. The score at uniformly random places is 100% on average by construction, so the claim checks the sampling and the size of its noise and not the model. The standard error is about 0.04 points. Every reading uses this claim's own draw; those on the 45 whole traces are within tolerance."+ph)
O["table1-nsf-salience"]["measured"]=78.51
N("table1-nsf-salience","With foveation the human score is 78.51% against 100.01% at random, lower in 72.9% of untied samples and in all 45 trace means. It is 3.3 points below the paper's 81.85%, outside the tolerance of 1.82. The outcome depends on the model and on the clips. With the competition across categories (T) it is 81.37%, and on 10 of the 19 selections (77.35 to 81.27% over all 19) and on the 31 clips together (81.17%) it is within tolerance. Selection A was drawn before any score was computed. 400 and 640 pixels for the coarsest level give 77.06 and 79.27%, both outside. The five seeds agree. Random score by seed 100.01, 100.01, 100.13, 99.97, 99.98. Question for the paper's authors, what was the value of K?")
O["table1-sf-salience"]["measured"]=61.06
N("table1-sf-salience","With shifted, embedded and foveated input the human score is 61.06% against 100.04% at random, lower in 82.5% of untied samples and in all 45 trace means. The order and test hold, and the score is 16.2 points below the paper's 77.24% (tolerance 2.28). No reading comes near. On the 45 traces they give 56.33% (coarsest level at 400 pixels) to 64.92% (competition across categories), and the 19 selections 59.13 to 65.90%. A darker photograph moves the score by less than two points (63.78, 64.45 and 65.23% at 1, 0.8 and 0.5 of its brightness, on 120 frames of one trace per clip). The cause of the low score is not found. The map at frame 18 fits Figure 4c with a correlation of 0.825, against 0.906 for NS.NF and Figure 4a."+ph+" NS.NF and NS.F, which need no outside input, also score below the paper's values, by less. Random score by seed 100.04, 100.05, 99.94, 100.01, 99.99. Question for the paper's authors, what was the value of K, how dark was the photograph, and were the integrators in eye or in screen coordinates?")
N("foveation-improves-salience","Foveation lowers the human score by 4.72 points (83.24 to 78.51%; the paper has 5.66), with NS.F lower in 81.0% of untied samples (p below 1e-300), in all 45 trace means and for every observer. All readings on the 45 traces agree (3.94 to 6.18 points), and so do all 19 selections. The control bears on what this means. With gaze taken from another clip, foveation lowers the score by 4.18 points, against 5.22 with the right gaze on the same frames. Most of the gain is therefore not a better match to where people looked.")
N("shifting-improves-salience","The scores are ordered as in the paper, 83.24, 78.51 and 61.06%. S.F is lower than NS.NF in 73.7% and than NS.F in 67.9% of untied samples (p below 1e-300), and than each in all 45 trace means. All readings and all 19 selections agree. The step from NS.F to S.F is 17.5 points, against 4.6 in the paper. The control limits what this means. With gaze from another clip, S.F is still 11.11 points below NS.F, against 20.46 with the right gaze, and 15.29 below NS.NF, against 25.68, so more than half of the gain over NS.NF does not depend on where people looked in that clip."+ph)
O["table1-features-above-chance"]["measured"]=[95.3,93.66,95.81,95.11,93.02,95.45,87.58,95.59,92.0,91.9,96.53,80.95,94.5,88.1,87.56]
N("table1-features-above-chance","All 15 human scores are below the random ones, each with p below 1e-10 and with 60 to 82% of untied samples on that side. Three of the 15 are within tolerance of Table 1 (flicker in NS.NF; flicker and motion in NS.F), so the values do not match. The five seeds, all 19 selections and all readings agree but the 240 Hz refresh on the first 120 frames, where NS.F motion scores 101.08% at gaze. That run cannot test motion. The video does not change between most of its inputs, and the motion map has no score in 88% of the samples in NS.NF and 28% in NS.F and S.F. It is given no weight."+ph)
N("salience-better-than-each-feature","In NS.NF salience scores 83.24% and the best feature, motion, 93.02%. All readings and all 19 selections agree, and so does each observer. The margin is 9.07 points in NS.F and 19.89 in S.F. Part of it is the temporal integration that only the salience map has. With the features integrated in the same way, the best NS.NF feature is at 86.87%, the NS.F margin is 1.41 points, and in S.F a feature is 4.82 points better than salience.")
N("salience-better-than-intensity",O["salience-better-than-intensity"]["notes"].replace("12.57, 18.39 and 30.99","12.57, 17.08 and 33.44"))
N("foveation-improves-flicker-orientation","Foveation lowers the flicker score by 6.08 and the orientation score by 3.11 points (75.7 and 61.4% of untied samples lower, p below 1e-300), against changes of +0.14 for colour, -0.22 for intensity and -1.13 for motion. The paper has 6.58 and 6.78 points against at most 1.72. All 19 selections and all readings agree but the 240 Hz refresh on the first 120 frames, where motion worsens by 6.15 points. That run cannot test motion, as its motion map is empty or driven by the moving fovea between video frames, and is given no weight.")
N("foveation-intensity-unchanged","The mean intensity score changes little, by -0.22 points (95.81 to 95.59%), where the paper has -0.36. But NS.F is lower in 67.3% of untied samples and in 43 of 45 trace means, and the sign test gives p below 1e-300, where the paper prints p at or above 0.1. Every reading on whole clips and each of the 19 selections gives p below 1e-300. With about 320,000 samples the test detects any consistent shift, however small.")
N("shifting-feature-changes","From NS.F to S.F flicker improves by 6.63 and motion by 4.34 points, and colour becomes worse by 1.08, with the paper's signs (2.72, 1.90 and 2.41). Intensity and orientation improve, by 1.08 and 3.90 points, where the paper has them slightly worse. For flicker and motion most samples are higher in S.F (52.6 and 58.7% of untied ones), so the two improvements are changes of the mean and not of most samples. All readings and all 19 selections give the same outcome."+ph)
N("table2-variant-affects-human-scores","The variant has an effect on salience (F = 42,480) and on each feature (F from 324 for intensity to 17,852 for flicker), the largest p being 2e-141. All readings on whole clips and all 19 selections agree. The runs cut to 120 frames have about 4% of the samples and miss the bound for a feature, with and without a changed reading, so this comes from the subset. The samples are not independent. On the 45 trace means, salience, flicker and orientation differ (p = 4e-16, 6e-07 and 0.01), and colour, intensity and motion do not (p = 0.58, 0.65 and 0.05)."+ph)
x=O["table2-variant-barely-affects-random"]
x["notes"]=("Under the claim's seed no feature is affected (p from 0.49 to 0.96) and salience is not either (F = 0.26, p = 0.77); each F is far below the human one. On selection A the other four seeds agree. The outcome is marked as sensitive to the seed because of other draws. On selection B the seed plus 1000 gives not reproduced (motion F = 4.54, p = 0.01), and 5 of the 25 draws on selection A have a feature with p below 0.05, against 5.7 expected by chance for five tests. The random scores behave as if the variant had no effect, as the construction of the score implies. Under the claim's seed every reading on whole clips and all 19 selections agree."+ph+" The claim's statement gives salience a slight effect (F = 3.82); here F by seed is 0.26, 1.98, 1.66, 0.04, 0.82. F by seed for the feature with the largest F is 0.72, 2.32, 1.88, 1.80, 2.09.")
o2={}
for k,v in x.items():
    o2[k]=v
    if k=="assumed": o2["seed_sensitive"]=True
d["outcomes"][d["outcomes"].index(x)]=o2; O[o2["claim"]]=o2
N("intensity-least-affected","Intensity is the least affected feature (F = 324) and colour the second (361), with the other three above 4,800. The verifier disagrees with this outcome and would record not reproduced. The result is fragile. On the same 45 traces it holds with one foveation constant of 530 or 640 pixels and with 400 pixels in NS.F and 640 in S.F, and is reversed with one constant of 400 (colour 339, intensity 498). 11 of the 19 selections give the paper's order and 8 the reverse, as do the 31 clips together (colour 137, intensity 988), the features read after temporal integration, two of the four observers (JZ and RC), and two of the three ways to take one trace per clip. The constant has changed twice after scores were known. The first version used 400 in both variants (not reproduced), the second two constants (reproduced), and this one a single constant that fits Figures 3 and 4b together best of those tried. The two F values are close here, where the paper has 32 and 1,015, so \"a far second\" does not hold. That intensity and colour are the two least affected features holds under every reading and selection."+ph+" Question for the paper's authors, what was the value of K, and which clips were used?")
N("fig5-human-tail-towards-zero","The share of human samples in the bins from 0 to 75% is 0.441, 0.506 and 0.731 in NS.NF, NS.F and S.F, against 0.186, 0.183 and 0.228 for random samples. The difference grows, 0.255, 0.323 and 0.503, and random samples are more concentrated at 100% in each variant (0.592, 0.594 and 0.421 against 0.447, 0.406 and 0.210). All readings, all 19 selections and the five seeds agree. In the control with gaze from another clip the difference is smaller but also grows (0.104, 0.178 and 0.279, against 0.261, 0.335 and 0.572 with the right gaze on the same frames), so part of the growth does not depend on where people looked."+ph)
O["all-variants-between-humans-and-chance"]["measured"]=1.646
N("all-variants-between-humans-and-chance","The human-derived map scores 76.34% here, and S.F scores 61.06%, better than the map. NS.NF (83.24%) and NS.F (78.51%) lie between the map and chance. The fraction is 1.646 against 0.476. The lowest human-derived score of any reading, 70.43%, is still above the highest S.F score of any reading or selection, 65.90%, so no combination puts S.F between them. All 19 selections, each with its own human-derived score, agree. Both ends differ from the paper. The human-derived map predicts worse than printed and S.F better, and the cause of neither is known."+ph)
fi=d["findings"]
fi[2]["statement"]="Neither the paper nor the data set says which 15 clips and 45 traces were analysed. Nineteen selections follow the paper's rule and have its counts. Three claims change outcome with the clips (table1-nsnf-salience, within tolerance in 4 of the 19, table1-nsf-salience, within it in 10, and intensity-least-affected, reproduced in 11). Question for the authors, which clips and observers were they?"
fi[3]["statement"]="The foveation constant K is not given. With four levels, the view printed in Figure 4b (640 pixels wide) fits best when the coarsest level is reached at 400 pixels from the disc, and those of Figure 3 (1024 wide) at 600 to 800, so no single distance is best for both figures although equation 2 has one constant. The outcome of intensity-least-affected depends on it. Question for the authors, what was K, and was it the same for the 640 and the 1024 pixel wide input?"
fi[8]["statement"]="The paper reads the gain from foveation and shifting as better agreement with human gaze. With gaze recorded on another clip, on the first 300 frames of each clip, foveation still improves the score by 4.18 points (5.22 with the right gaze) and shifting by a further 11.11 (20.46). Much of the gain comes from putting detail and the centre of the map at the eye, whatever the eye looks at. The paper reports no such control."
fi.append(dict(kind="methods_unavailable",statement="The paper does not say in which frame of reference the leaky integrators of the saliency map are when the input is shifted to the eye. It speaks of an eye-centred representation, which this attempt follows. Question for the authors, did the map move with the eye, or was it kept in the coordinates of the screen?"))
r1={x["claim"]:x for x in d["verifications"][0]["results"]}
r1["intensity-least-affected"]["response"]="Outcome changed to reproduced. The verifier had asked for a run of NS.F with a larger foveation distance, as a check. The author also changed the main setting, to 400 pixels in NS.F and 640 in S.F, which the verifier had not asked for; with it selection A gives intensity 246 and colour 361. All 19 selections were scored, and 14 gave the paper's order and 5 the reverse. The conclusion called the result fragile and showed the readings that reverse it."
C="The main setting now has one foveation constant, 530 pixels in both variants. "
V=[("valid-sample-count",1,"reproduced","Agrees (cell 12).","No change."),
("gaze-stays-inside-display",1,"not_reproduced","Agrees (cell 15). The finding on it is shown there, with 2,947 of 1,729,489 samples overall and 1,140 in selection A.","No change."),
("table1-three-humans-predict-one",1,"partially_reproduced","Agrees (cell 47). The cause of the high human-derived score (76.34 against 52.21) is unknown. 2.0 degree blobs give 53.84.","No change. The cause is still not found, and the record says so."),
("table1-random-at-chance",1,"reproduced","Agrees, seed-sensitive as stated. 4 of 5 seeds and 17 of 25 draws (cell 38). The [refresh] deviation says \"as the main setting does on the same frames\", but those short runs use 400 pixels in both variants.",C+"The short runs now use the main setting, so the sentence holds. The scores are 100.023, 100.015 and 99.933%, and the seed counts are the same. Outcome unchanged."),
("table1-nsnf-salience",1,"partially_reproduced","Agrees. 4 of 19 selections are within tolerance (cells 25, 29).","No change, as this variant has no foveation. The deviation now says that T fits Figure 4a better than R."),
("table1-nsf-salience",1,"partially_reproduced","Agrees. Only T is within tolerance (cell 32). \"Which Figure 4b does not support\" is true of the foveated view, but the saliency map in the same figure fits slightly better at 640 than at 400 (0.879 against 0.864), which is not mentioned. That T fits better than R (0.936 against 0.906) matters here, as the claim is reproduced under T.",C+"The score is 78.51%, still outside tolerance. The sentence on Figure 4b is gone, and the fits of the maps at 400, 530 and 640 pixels are stated. The notes give T's better fit in the deviation, and say that 10 of the 19 selections are now within tolerance. NS.F at 700 pixels is no longer run. Outcome unchanged."),
("table1-sf-salience",1,"partially_reproduced","Agrees (cell 35). Brightness was varied only at 400 pixels, never at the main setting. Eye-centred integrators appear only as a question to the authors and should be listed as an assumption. The cause of the low score is unknown.",C+"The score is 61.06%. The photograph was darkened at the main setting (63.78, 64.45 and 65.23% on 120 frames), and the integrators are listed as an assumption. The cause of the low score is still not found. Outcome unchanged."),
("foveation-improves-salience",1,"reproduced","Agrees (cell 41).",C+"The gain is 4.72 points, and 4.18 of 5.22 in the control. Outcome unchanged."),
("shifting-improves-salience",1,"reproduced","Agrees (cell 44).",C+"The step is 17.5 points and holds in all 45 traces. Outcome unchanged."),
("table1-features-above-chance",1,"partially_reproduced","Agrees. 4 of 15 within tolerance (cell 57). \"60 to 84% of untied samples\" in cell 58 is not supported; cell 57 gives at most 0.834.",C+"3 of 15 are within tolerance. The conclusion says 60 to 82%, which is what the cell now prints. Outcome unchanged."),
("salience-better-than-each-feature",1,"reproduced","Agrees (cell 60).","The NS.F and S.F margins are updated. Outcome unchanged."),
("salience-better-than-intensity",1,"reproduced","Agrees (cell 63).","The NS.F and S.F margins are updated. Outcome unchanged."),
("foveation-improves-flicker-orientation",1,"reproduced","Agrees (cell 66).",C+"The changes are 6.08 and 3.11 points. Outcome unchanged."),
("foveation-intensity-unchanged",1,"not_reproduced","Agrees (cell 69). \"No reading and no selection gives a p near 0.1\" is not shown. For most selections only the outcome is printed, which shows p < 0.1 and not how far below.","The cell now prints the largest p over the 19 selections, which is below 1e-300, and the sentence says that. Outcome unchanged."),
("shifting-feature-changes",1,"partially_reproduced","Agrees (cell 72).",C+"The signs are the same. Outcome unchanged."),
("table2-variant-affects-human-scores",1,"reproduced","Agrees (cell 76). The [refresh] deviation says \"as the main setting does on the same frames\", but those short runs use 400 pixels in both variants.","The short runs now use the main setting, so the sentence holds. Outcome unchanged."),
("table2-variant-barely-affects-random",1,"reproduced","Agrees, but it should be marked seed-sensitive (cell 79). Selection B at seed + 1000 prints not reproduced (motion F 4.58, p .01), and 7 of 25 draws on A have a feature below .05. The record gives the 7 of 25, but not the selection B failure.","Marked seed-sensitive, and the notes give the selection B failure (motion F 4.54, p 0.01 in the new run) and the 5 of 25 draws. The conclusion no longer says that everything agrees. Outcome unchanged."),
("intensity-least-affected",0,"not_reproduced","The claims file says K \"is one constant\", as in the paper's equation 2. The new main setting uses 400 pixels in NS.F and 640 in S.F, so it is two constants and neither of the file's readings. Under both of the file's readings the outcome is not reproduced (400 pixels, colour 339 and intensity 498; 530 pixels, one trace per clip, colour 46 and intensity 98). The setting was changed after the 400-pixel scores were known, and this is the only outcome it flipped. I would record \"not reproduced, fragile\", with the half-diagonal setting as a reading. There is evidence the other way. Figure 3 favours a larger distance in S.F, and a single constant at 640 pixels, never combined, is estimated to give the paper's order. The response of round 1 misstates the request, which was for a check and not for a new main setting.",
 "Outcome kept, and the disagreement is recorded. The two constants are gone from the main setting, which now has one, 530 pixels, reading (b) of the claims file. The verifier could see 530 pixels only on one trace per clip. On all 45 traces it gives the paper's order (intensity 324, colour 361), and so does 640 in both variants (276 and 354). One trace per clip gives the reverse at 530, at 640 and with the two constants, so it was the subset and not the constant. Only 400 pixels reverses the order on the 45 traces, and it fits Figures 3 and 4b together less well than 530. No change of outcome is proposed for this reason. The verifier's point that the setting changed after scores were known holds for this change too, and the conclusion, README and notes say so. They also say that 8 of the 19 selections give the reverse. The response of round 1 is corrected."),
("fig5-human-tail-towards-zero",1,"reproduced","Agrees (cell 53).","The numbers are updated. Outcome unchanged."),
("all-variants-between-humans-and-chance",1,"not_reproduced","Agrees (cells 47, 50). It rests on the low S.F score and the high human-derived score, whose causes are unknown, and the record says so.","The fraction is 1.646. Outcome unchanged."),
("saccade-transients-seldom-in-saliency-map",1,"blocked","Agrees. There is no method in the paper.","No change.")]
assert [v[0] for v in V if v] and {v[0] for v in V}==set(O) and len(V)==21
d["verifications"].append(dict(date="2026-12-25",kind="agent",by=d["verifications"][0]["by"],
 reviewed="Round 2. The full executed notebooks with their conclusions, the helper modules, the README, the claims file and the attempt record, with the paper's full text. Its report is transcripts/itti-2006/verifier-2-report.md. It agreed with 20 of the 21 outcomes. No finding is rated critical, and it would raise none to it. It also listed sentences that the outputs did not support; each was corrected or removed.",
 results=[dict(claim=a,agrees=bool(b),outcome=c,reason=r,response=s) for a,b,c,r,s in V],
 findings=[dict(finding=1,agrees=True,reason="Cell 6 shows it. It rests on one trace of one clip. minor is right, because the README gives the correct sample and the shift is 42 ms."),
  dict(finding=2,agrees=True,reason="Cell 15 shows it. minor is right, because the values show it and the README warns of it.")]))
open(F,"w").write(dump(d))
# question for the reader
Q=f"{R}/questions/itti-2006.yaml"; q=open(Q).read()
head=q[:q.index("dataset:")]; y=yaml.safe_load(q); k=y["questions"][0]
k["question"]="The opening comment's [K] says that K is one constant and gives two readings, the coarsest pyramid level reached at 400 or at 530 pixels from the disc, both measured on the drawing of Figure 2, with an upper limit of about 600 pixels. Is that limit one the paper supports? The foveated views printed in Figure 3 (S.F, 1024 x 768 pixels) fit a coarsest level reached at 600 to 800 pixels. The foveated frame of Figure 4b (NS.F, 640 x 480 pixels) fits 400. Should [K] name about 640 pixels as a further reading, still as one constant for both variants, or give the distance as a fraction of the input's size (half the diagonal is 400 and 640 pixels)?"
k["why"]="The verifier reported in round 1 that the [K] readings, measured on the schematic Figure 2, look doubtful, and in round 2 that \"one constant\" is a correct reading while the upper limit of about 600 pixels is doubtful, because the Figure 3 views fit best at 600 to 800. All claims that use NS.F or S.F depend on it. On the attempt's selection of clips intensity-least-affected is reproduced with one constant of 530 or 640 pixels and not reproduced with 400, and the S.F salience score is 56.33, 61.06 and 63.63% at 400, 530 and 640. The attempt uses 530 pixels in both variants as an assumption and shows the others."
head=head.rstrip("\n").replace("on a point the\n# verifier reported (problem 2 of its report).","on a point the\n# verifier reported (problem 2 of its report). Revised after verifier round 2, 2026-12-25.")+"\n"
open(Q,"w").write(head+dump(y))
E
python3 rec.py && cd $R && python tools/entry.py check entries/itti-2006; git diff --stat; grep -nE '\b[Rr]ather\b|—' attempts/itti-2006-01.yaml questions/itti-2006.yaml entries/itti-2006/* | cut -c1-120; head -8 questions/itti-2006.yaml; date -u
```

```
round trip identical: False
0 error(s)
 attempts/itti-2006-01.yaml                  | 1390 ++++++++++++++++-----------
 entries/itti-2006/README.md                 |   20 +-
 entries/itti-2006/entry.yaml                |    9 +-
 entries/itti-2006/readings_itti_2006.ipynb  |   96 +-
 entries/itti-2006/reproduce_itti_2006.ipynb |  203 ++--
 entries/itti-2006/salience.py               |   19 +-
 questions/itti-2006.yaml                    |   26 +-
 tools/api_schemas/common.schema.json        |    6 +-
 tools/build_site.py                         |  151 ++-
 tools/site_assets/app.css                   |    9 +-
 10 files changed, 1096 insertions(+), 833 deletions(-)
grep: entries/itti-2006/__pycache__: Is a directory
# Questions from attempt itti-2006-01 (author revision after verifier round 1, 2026-12-23) about the claims
# file claims/itti-2006.yaml, asked under docs/protocol.md, "Hand over for verification", on a point the
# verifier reported (problem 2 of its report). Revised after verifier round 2, 2026-12-25.
dataset: crcns:eye-1
paper: doi:10.1080/13506280500195672
questions:
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
cd  git ls-files entries/itti-2006 | grep -c pycache; ls entries/itti-2006/__pycache__; rm -r entries/itti-2006/__pycache__
sed -i 's/^\(.*\)One trace per$/&/' attempts/itti-2006-01.yaml
python3 - <<'E'
import re,yaml,json
f="attempts/itti-2006-01.yaml"; d=yaml.safe_load(open(f))
r=[x for x in d["verifications"][1]["results"] if x["claim"]=="intensity-least-affected"][0]
a="One trace per clip gives the reverse at 530, at 640 and with the two constants, so it was the subset and not the constant."
assert a in r["response"]
r["response"]=r["response"].replace(a,"The same 15 traces give the reverse at 640 and with the two constants as well, so the earlier result at 530 came from the subset.")
open(f,"w").write(yaml.safe_dump(d,sort_keys=False,width=110,allow_unicode=True))
o={x["claim"]:x for x in d["outcomes"]}
import collections; print(collections.Counter(x["outcome"] for x in d["outcomes"]), len(d["findings"]), [k for k,x in o.items() if x.get("seed_sensitive")], [k for k,x in o.items() if "proposed" in x])
E
python tools/entry.py all entries/itti-2006; git status --short | grep -v '^?? \.'; date -u
```

```
0
measures.cpython-313.pyc
salience.cpython-313.pyc
Counter({'reproduced': 11, 'partially_reproduced': 6, 'not_reproduced': 3, 'blocked': 1}) 10 ['table1-random-at-chance', 'table2-variant-barely-affects-random'] []
0 error(s)
pass  reproduce_itti_2006.ipynb  (3337 s, reused)
pass  foveation_itti_2006.ipynb  (2400 s, reused)
pass  readings_itti_2006.ipynb  (815 s, reused)
reused the executed copies of 2026-12-25 06:04 UTC: nothing the run reads has changed since (hash 7e3bf0a57a7d). Nothing was executed and no environment was built; --fresh runs it again.
 M attempts/itti-2006-01.yaml
 M entries/itti-2006/README.md
 M entries/itti-2006/entry.yaml
 M entries/itti-2006/readings_itti_2006.ipynb
 M entries/itti-2006/reproduce_itti_2006.ipynb
 M entries/itti-2006/salience.py
 M questions/itti-2006.yaml
 M tools/api_schemas/common.schema.json
 M tools/build_site.py
 M tools/site_assets/app.css
?? entries/itti-2006/foveation_itti_2006.ipynb
[... 3 more lines not kept]
```

**Agent**

The round-2 revision of `itti-2006-01` is done. No outcome changed, and I propose no changes. `python tools/entry.py all entries/itti-2006` passes with 0 errors; the three notebooks took 56, 40 and 14 minutes. Nothing is committed.

## Outcomes
The tally is still 11 reproduced, 6 partially reproduced, 3 not reproduced and 1 blocked. The verifier agreed with 20 of the 21.

**`intensity-least-affected` stays reproduced, against the verifier, who would record "not reproduced".** The disagreement is recorded.
- **The objection was right:** the paper has one foveation constant and my main setting used two. It is now 530 pixels in both variants, which is the claims file's reading (b). Of the distances tried, it fits Figures 3 and 4b best when the two figures are weighted equally.
- **New evidence:** the verifier could only see the 530-pixel reading on 15 traces, where the order is reversed. On all 45 traces, 530 gives the paper's order (intensity 324, colour 361), and so does 640. Only 400 reverses it.
- **Still fragile:** 8 of the 19 clip selections give the reverse order. This is also the second time I changed the constant after seeing scores; the README, notebook and record all say so.

## Added or corrected
- **Scores:** the new setting moves the foveated score to 78.51% and the shifted score to 61.06%. `table1-nsf-salience` now depends on the clips, with 10 of 19 selections within tolerance.
- **New notebook:** `foveation_itti_2006.ipynb` runs the other constants on the same 45 traces.
- **Seed sensitivity:** `table2-variant-barely-affects-random` is now marked seed-sensitive, and the selection B failure is reported.
- **Short readings:** the photograph, onset, pyramid-level and 240 Hz runs now use the main setting.
- **Assumptions and findings:** the eye-centred integrators are listed as an assumption, with a new finding that asks the authors about them.
- **Text:** the unsupported sentences are corrected or removed, including my round-1 response that misstated the verifier's request.
- **Reader question:** the open question on the foveation constant now asks about the claims file's 600-pixel limit.

## Not done
- **Unexplained scores:** I did not find why the shifted score is so low or the human-derived score so high.
- **Shorter runs:** to fit the time limit, the short readings use 120 frames per trace (previously 160 or 300), and the 700-pixel run was dropped.
- **All 235 traces:** these are still scored only on the raw clips.
- **Screen-centred integrators:** this alternative was not run.

The changes under `tools/` were there before I started, and I left them alone.

## End of run

56 turns, 237 minutes, $7.54 at API prices, result: success.
