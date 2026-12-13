# ludlow-2026 · author-revise-1 · run 48570268818

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/ludlow-2026/verifier-1-report.md; ls entries/ludlow-2026 paper questions 2>/dev/null | head -50
```

```
Thu Dec 10 14:50:47 UTC 2026
**Verifier report, round 1: Ludlow et al. 2026 (eLife 112125), DANDI:001851 version 0.260521.0237**

The claims file has 20 claims. The notebook tests 18 of them and treats 2 (Figure 5) as blocked.

### A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| fig1ij-stroke-amplitude-asymmetry | partially_reproduced | The upper-wing decrease holds: mean −35.3°, Wilcoxon p = 3.1e-05, CI −40.6 to −30.7 (cell 18). The lower-wing increase is not significant under any reading: p = 0.25 / 0.23, and both CIs include 0. |
| fig1lm-wing-pitch-changes | reproduced | Upper-wing peak pitch falls by a mean of −9.0°, Wilcoxon p = 0.044, CI −16.7 to −2.2, in 10 of 16 movies. Lower-wing pitch amplitude change has mean −15.6° (cell 20). The p-value is close to 0.05. |
| fig1n-upper-stroke-unchanged-by-inhibition | partially_reproduced | No group differs under O3(a): every p_bonf ≥ 0.23. The O3(b) omnibus is not significant: p ≥ 0.51 (cell 22). There are no b1/b2 data, which caps the claim at partial. The i1 group is identical to part of i2 (cell 5). |
| fig1o-lower-stroke-unchanged-by-inhibition | partially_reproduced | Nothing is significant under any variant: p_bonf ≥ 0.275, omnibus ×4 ≥ 0.558 (cell 22). Capped by the missing b1/b2. |
| fig1pq-wing-pitch-unchanged-by-inhibition | partially_reproduced | Neither panel 1P nor 1Q shows a difference: p_bonf ≥ 0.399 (cell 22). Capped by the missing b1/b2. |
| figs1-2-controller-gains-unchanged | partially_reproduced | No significant difference in K_i, K_p or dT under either O3 reading or either model form (cell 25). Capped by the missing b1/b2. |
| fig2abc-i1-activation | reproduced | Against control, stroke amplitude, peak wing pitch and body pitch all fall significantly (p_bonf ≤ 0.0041) under every control reading (cell 29). Mean wing-pitch amplitude change is −9.1°. Mean roll and yaw changes (3.3, 0.3) are smaller than the mean pitch change (−7.7). n = 58 against the paper's 119. |
| fig2def-i2-activatio
[... 103 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "^#" docs/protocol.md | head -80; wc -l docs/protocol.md
```

```
1:# Protocol for an attempt
43:## Reader
45:### 1. Get the paper
59:### 2. Read the paper's code
69:### 3. Write the claims file
165:### 4. Data from outside the paper's own recordings
173:### 5. Check
186:### 6. Answer questions
199:## Author
215:### 1. Establish what can be tested
374:### 2. Check the data against its description
398:### 3. Write the entry
483:### 4. Lock, check and run
503:### 5. Record the attempt
639:### 6. Hand over for verification
677:## Repeat attempts
743:## Local and remote datasets
766:## Verifier
770:### Round 1: without the author's conclusions
795:### Round 2: with the author's conclusions
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,42p docs/protocol.md; sed -n 199,240p docs/protocol.md; sed -n 483,676p docs/protocol.md; sed -n 766,819p docs/protocol.md
```

```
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
  understand the claims, but the claims file binds it: it cannot change a
  claim's statement, expected values or criterion. A method detail the file
  lacks it takes from the paper, citing the passage, and it asks a reader
  only when it believes the file misreads the paper.
[... 312 more lines not kept]
```

**Agent calls Bash**

```bash
ls attempts | grep ludlow; cat attempts/ludlow-2026-01.yaml; cat entries/ludlow-2026/entry.yaml; wc -l entries/ludlow-2026/roll.py; ls executed/ludlow-2026/ 2>/dev/null
```

```
ludlow-2026-01.yaml
schema_version: 3
id: ludlow-2026-01
datasets:
- archive: dandi
  id: "001851"
  version: 0.260521.0237
  doi: 10.48324/dandi.001851/0.260521.0237
  relation: primary
paper: doi:10.7554/elife.112125
date: 2026-12-10
entry: ludlow-2026
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-5
    protocol: pilot-20
[... 445 more lines not kept]
```

**Agent calls Bash**

```bash
ls claims/ 2>/dev/null | grep ludlow; find . -path ./node_modules -prune -o -name "*ludlow*" -print | grep -v "^./executed" | head; python - <<'E'
import json
nb=json.load(open('entries/ludlow-2026/reproduce_ludlow_2026.ipynb'))
for i,c in enumerate(nb['cells']):
    src=''.join(c['source'])
    print(i,c['cell_type'],c.get('metadata',{}).get('tags'),len(src),repr(src[:90]))
E
```

```
ludlow-2026.yaml
./transcripts/ludlow-2026
./entries/ludlow-2026
./entries/ludlow-2026/reproduce_ludlow_2026.ipynb
./claims/ludlow-2026.yaml
./.git/logs/refs/remotes/origin/attempt/ludlow-2026
./.git/logs/refs/heads/attempt/ludlow-2026
./.git/refs/remotes/origin/attempt/ludlow-2026
./.git/refs/heads/attempt/ludlow-2026
./papers/datasets/ludlow-2026.yaml
./attempts/ludlow-2026-01.yaml
0 markdown None 2220 '# Reproducing Ludlow et al. (2026) from dandiset 001851\n\nPaper: Ludlow, Dhawan, Whitehead,'
1 code None 641 'import os, time, zlib, resource\nos.environ.setdefault("OMP_NUM_THREADS", "1")\nimport numpy'
2 markdown None 376 '## Data check\n\nWhat was loaded: counts by genotype, effector and experiment, time base, un'
3 code ['sanity'] 2368 'print("files:", len(movies), "| subjects:", len({m[\'subject_id\'] for m in movies}))\nprint('
4 markdown None 573 'Checks of the description against the data. The sampling rate is 8000 frames/s, as the Met'
5 code ['finding-duplicate-recordings'] 715 '# Recordings deposited more than once: identical traces under two genotypes.\ndups = df[df.'
6 code ['finding-i2-activation-filed-as-control'] 1048 '# Free-flight measures for every free-flight movie (used by this finding and by the Figure'
7 code ['finding-optogenetic-metadata'] 861 '# The optogenetic series and stimulus metadata.\nopto_vals = sorted({float(v) for m in movi'
8 code ['finding-time-window'] 668 '# Time window held by the files against the windows the paper\'s analyses use.\nprint("first'
[... 50 more lines not kept]
```

**Agent**

I've read the verifier's report and the record. Next I'll read the claims for the disputed outcomes (fig3s2, fig4kp, fig2ghi, fig1ij).

**Agent calls Bash**

```bash
python - <<'E'
import yaml
c=yaml.safe_load(open('claims/ludlow-2026.yaml'))
print(c.keys())
for k,v in c.items():
    if k!='claims': print(k, str(v)[:1500])
for cl in c['claims']:
    if cl['id'] in ('fig3s2-other-variables-small-torque','fig4kp-stroke-increase-torques','fig2ghi-b3-inhibition','fig1ij-stroke-amplitude-asymmetry','fig3de-stroke-amplitude-little-roll-torque','fig5c-two-input-clusters'):
        print(yaml.dump(cl,width=120))
E
```

```
dict_keys(['schema_version', 'paper', 'claims', 'checks'])
schema_version 2
paper doi:10.7554/elife.112125
checks [{'date': datetime.date(2026, 12, 8), 'kind': 'agent', 'model': 'claude-opus-5-5', 'ready': True, 'changes': ['fig1ij-stroke-amplitude-asymmetry, criterion. The upper and lower wings are defined in the Results (paragraph 2), not in the Methods paragraph cited; the confidence level of reading (b) is not in the legend, so 95% is now named as a standard choice.', 'fig1n-upper-stroke-unchanged-by-inhibition, criterion and opening comment. None of the Figure 1N group counts (30, 50, 20, 30, 31, 12) is the 17 control movies of Figure 1I, so which control movies enter the test is open; both readings are named.', "fig2abc-i1-activation, criterion. The body-angle test was a Mann-Whitney test the paper does not use; replaced by the Kruskal-Wallis test the Figure 2 legend names for all its statistics. The time point t = 50 ms lies past the 45 ms the Methods guarantee each movie is in view, and the 25 to 50 ms window was not from the paper; the readings are now onset to 45 ms and the Methods' stim period minus pre-stim period.", 'fig2abc-i1-activation, criterion. The statement includes a decrease in wing pitch amplitude, which the criterion did not test; a negative mean change is now required.', 'fig2ghi-b3-inhibition, criterion and opening comment. Figure 2J lists only the CsChrimson control (N = 195) beside b3 inhibition while panel G uses the GtACR1 control (N = 557); the control is now open with both readings. The Mann-Whitney test for body pitch is replaced as in fig2abc-i1-activati
criterion: Movies of SS01062 > UAS-GtACR1 flies with roll perturbations, pre-perturbation and peak corrective wingbeats as
  the Methods define them (Mechanical perturbation experiments, paragraph 4), upper and lower wings as the Results define
  them (paragraph 2); stroke amplitude by O1. The test is not named (open). Readings (a) a two-sided Wilcoxon signed-rank
  test of the per-
[... 86 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "^#" claims/ludlow-2026.yaml | head -80
```

```
1:# Claims for Ludlow, Dhawan, Whitehead, Teoh, Ehrhardt, Cowan, Dickerson & Cohen (2026), "A
2:# multi-muscular, redundant strategy for free-flight roll stability", eLife, doi:10.7554/elife.112125,
3:# tested on DANDI:001851.
4:# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-08,
5:# protocol as stated in docs/protocol.md (version pilot-20, Reader).
6:#
7:# Text read. The eLife reviewed preprint, version 1 (eLife API, HTML flattened), in
8:# paper/10.7554-elife.112125.txt: eLife assessment and public reviews, main text, Methods and
9:# Materials, the legends of Figures 1 to 6 and of every figure supplement (Figure 1 supplements 1
10:# and 2, Figure 2 supplement 1, Figure 3 supplements 1 and 2, Figure 4 supplements 1 to 4), Data
11:# availability. There is no separate supplementary text. No PDF was supplied, so no figure could be
12:# read. What the extraction lost: the contents of Table 1 (fly stocks) and Table 2 (simulation
13:# constants), every equation (the PI controller, the quasi-steady force, lift and drag coefficients
14:# and torque), and all values printed only in figures (p-values, medians, the order of groups in
15:# Figures 1N-Q, 2J-K and their supplements). The text states no p-value. No claim here needs a
16:# number the text lacks except where noted; the quasi-steady claims take their constants from the
17:# code (below) because Table 2 was not read. The legends name the tests (Kruskal-Wallis with
18:# Bonferroni correction for Figures 1N-Q, 2J-K and their supplements) but the text gives no p-value
19:# or interval, so no claim carries a statistics entry; the tests are named in the criteria.
20:#
[... 60 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 80,200p claims/ludlow-2026.yaml | grep -n "" | sed -n 1,120p | grep "#"
```

```
1:#   peak corrective wingbeat the one in t = 22 to 50 ms with the minimum upper-wing stroke
2:#   amplitude. Upper wing is the wing uppermost just after the perturbation (contralateral to the
3:#   roll). Genetic control SS01062 > UAS-GtACR1, N = 17 (Figure 1I). Figure 1N-Q N = 30, 50, 20,
4:#   30, 31 and 12 over six groups, Figure 1 supplement 2 N = 50, 20, 30, 31, 9 and 30; the order of
5:#   the groups is in the figure only, not read. None of the six Figure 1N counts is 17, so the
6:#   control group of Figures 1N-Q is not the 17 movies of Figure 1I; the text does not say how the
7:#   two sets of control movies differ.
8:# - Figure 2J lists one control (N = 195, the CsChrimson control of panel A) for all six groups,
9:#   b3 inhibition included, while panel G compares b3 inhibition with the GtACR1 control (N = 557).
10:#
11:# Details the paper leaves open that recur below.
12:# - O1, stroke amplitude per wingbeat. (a) maximum minus minimum stroke angle within the wingbeat
13:#   (back flip to back flip); (b) as in the code, the stroke-angle difference between successive
14:#   flips, averaged over the two half strokes of the wingbeat.
15:# - O2, peak wing pitch and wing pitch amplitude. Peak is the maximum of the wing pitch angle
16:#   within the wingbeat (the text ties it to the back-to-front sweep); amplitude is maximum minus
17:#   minimum. The text fixes no other definition; this is the plain reading and is named as one.
18:# - O3, how the Kruskal-Wallis test with Bonferroni correction is applied (legends of Figures 1,
19:#   2 and supplements). (a) each manipulated group against its genetic control by a two-group
20:#   Kruskal-Wallis test, Bonferroni over the number of such comparisons in the panel; (b) one
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
grep -rn "not_runnable\|data_missing\|dataset_missing" docs/*.md schemas/ 2>/dev/null | head -20; ls tools
```

```
docs/design.md:65:    `data_missing`, `metadata_insufficient`, `methods_underspecified`,
docs/paper-first.md:40:  `blocked_by: dataset_missing`. The attempt is flagged on the site and in "waiting on you", so
docs/pilot-notes.md:74:- **`not_runnable`**, a blocking reason for methods whose software cannot be
docs/pilot-notes.md:84:fitting are left as they are; new attempts use `not_runnable`.
docs/pilot-notes.md:132:  not spelling; a slow outside input is `not_runnable` only when the
docs/pilot-notes.md:161:`data_missing`, the same reason as data that are public nowhere. pilot-7
docs/pilot-notes.md:167:`data_missing`; if it cannot be tested here, the reason is the one that
docs/pilot-notes.md:168:applies, such as `too_large` or `not_runnable`. `data_missing` now means
docs/pilot-notes.md:423:it are blocked with `dataset_missing`, so that a later attempt can add it.
docs/protocol.md:162:     are public and blocked as `data_missing` when not; the claims the
docs/protocol.md:241:   blocked with `data_missing`, and its notes say where you looked.
docs/protocol.md:285:     applies (`too_large`, `not_runnable`, `data_unreadable` and so on),
docs/protocol.md:286:     never `data_missing`. Data the paper names but that are not public
docs/protocol.md:287:     anywhere stay `data: dataset`, blocked with `data_missing`.
docs/protocol.md:296:   - `data_missing`: something the claim needs is not in the dataset and
docs/protocol.md:306:   - `dataset_missing`: the claim rests on one of the paper's datasets that
docs/protocol.md:309:   - `not_runnable`: the paper's method cannot be run here, because its
docs/protocol.md:515:  each claim that needs a missing one with `dataset_missing`. The site flags
docs/protocol.md:565:  The kinds are `metadata_error`, `data_missing`, `identifier_missing`,
schemas/attempt.schema.json:89:      "description": "Datasets the paper's claims rest on that this attempt could not use; claims that need one are blocked with dataset_missing.",
[... 54 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 275,320p docs/protocol.md
```

```
under `inputs` as for any other source, and say in your report, by its
     archive and identifier, that the paper should be listed on it. The
     registry then lists it, and the next attempt tests the paper on all of
     its datasets.
   - `elsewhere` is for a claim whose data the dataset does not hold at
     all, because the paper deposited them in another public archive (for
     example imaging in the BioImage Archive, proteomics in PRIDE, blots on
     Zenodo). Give the archive and the pinned identifier under `where`.
     Test the claim on those data, listing them under `inputs`, as for any
     other claim. If it cannot be tested here, block it for the reason that
     applies (`too_large`, `not_runnable`, `data_unreadable` and so on),
     never `data_missing`. Data the paper names but that are not public
     anywhere stay `data: dataset`, blocked with `data_missing`.
   - The notes of a `with_inputs` claim say which side a difference comes
     from as far as the outputs show: whether the dataset's measures match
     the paper's per-cell values where those are published, and whether the
     outside labels match the paper's counts.
5. Decide now which claims are blocked, and why; a block that depends on a
   selection (too few units under the claim's own rule) is decided once the
   selection is made. Give the main reason under
[... 26 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "^def \|^[A-Z_]* = " entries/ludlow-2026/roll.py
```

```
71:DANDISET_ID = "001851"
72:DANDISET_VERSION = "0.260521.0237"
73:API = "https://api.dandiarchive.org/api"
75:FS = 8000.0
76:SERIES = {
87:META = {
96:GROUPS = {
110:ROLL_PTP_THRESHOLD = 10.0
116:PERTURBATION_EXTRA = {"08042025/Expr_213"}
118:PULSE = (0.015, 0.022)      # magnetic pulse, Methods, Mechanical perturbation experiments
119:CORR_WINDOW = (0.022, 0.050)  # correction period, same section, paragraph 4
120:T_END = 0.040               # last sample of the files
125:def _get(url):
130:def asset_list() -> list[dict]:
141:def _s3_url(asset_id: str) -> str:
147:def _text(v):
155:def load_movie(asset: dict) -> dict:
183:def load_all(assets: list[dict], workers: int = 16) -> list[dict]:
188:def movie_table(movies: list[dict]) -> pd.DataFrame:
215:def _trace_key(m) -> bytes:
[... 21 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 215,360p entries/ludlow-2026/roll.py; sed -n 540,566p entries/ludlow-2026/roll.py
```

```
def _trace_key(m) -> bytes:
    return np.round(np.concatenate([m["roll_b"][:40], m["stroke_L"][:40]]), 6).tobytes()


# ---------------------------------------------------------------- wing kinematics

def smooth_wings(m: dict) -> dict:
    """Savitzky-Golay smoothing of the wing angles (Methods)."""
    out = {}
    for s in "LR":
        n = len(m[f"stroke_{s}"])
        w1 = min(21, n // 2 * 2 - 1)
        w2 = min(11, n // 2 * 2 - 1)
        out[f"stroke_{s}"] = savgol_filter(m[f"stroke_{s}"], w1, 7) if w1 > 7 else m[f"stroke_{s}"]
        out[f"dev_{s}"] = savgol_filter(m[f"dev_{s}"], w2, 5) if w2 > 5 else m[f"dev_{s}"]
        out[f"wpitch_{s}"] = savgol_filter(m[f"wpitch_{s}"], w2, 5) if w2 > 5 else m[f"wpitch_{s}"]
    return out


def flips(t, stroke, wpitch):
[... 153 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json
nb=json.load(open('entries/ludlow-2026/reproduce_ludlow_2026.ipynb'))
for i in (1,8,11,16,18,28,31,33,39):
    print(f"=== {i}"); print(''.join(nb['cells'][i]['source']))
E
```

```
=== 1
import os, time, zlib, resource
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
import pandas as pd
from scipy.stats import wilcoxon, spearmanr
import roll

pd.set_option("display.width", 200)
pd.set_option("display.max_columns", 40)
pd.set_option("display.max_rows", 200)
PAPER = "ludlow-2026"

t_start = time.time()
assets = roll.asset_list()
movies = roll.load_all(assets)
df = roll.movie_table(movies)
print(f"{len(assets)} NWB files streamed from DANDI:{roll.DANDISET_ID}/{roll.DANDISET_VERSION} "
      f"in {time.time() - t_start:.0f} s; peak memory {resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6:.2f} GB")
=== 8
[... 144 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 360,440p entries/ludlow-2026/roll.py; sed -n 566,599p entries/ludlow-2026/roll.py
```

```
def half_stroke_amplitudes(t, stroke, wpitch):
    back, front = flips(t, stroke, wpitch)
    ft = np.sort(np.concatenate([back, front]))
    cs = CubicSpline(t, stroke)
    v = cs(ft)
    return ft[:-1] + np.diff(ft) / 2, np.abs(np.diff(v))


def controller_fit(m: dict, subtract_initial: bool = True, window=(0.005, 0.050)) -> dict:
    """PI roll controller fit, delta Phi_LR(t) = K_i (rho(t-dT) [- rho_0]) + K_p rho'(t-dT)."""
    sm = smooth_wings(m)
    t = m["t"]
    tR, aR = half_stroke_amplitudes(t, sm["stroke_R"], sm["wpitch_R"])
    tL, aL = half_stroke_amplitudes(t, sm["stroke_L"], sm["wpitch_L"])
    # align right and left half strokes (nearest within 1 ms), as alignFlipTimes does
    pairs = []
    for i, x in enumerate(tR):
        j = np.argmin(np.abs(tL - x)) if len(tL) else None
        if j is not None and abs(tL[j] - x) < 0.001:
            pairs.append((0.5 * (x + tL[j]), aR[i] - aL[j]))
[... 95 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json
nb=json.load(open('entries/ludlow-2026/reproduce_ludlow_2026.ipynb'))
for i in (24,48,49,50,53,54,55):
    print(f"=== {i}"); print(''.join(nb['cells'][i]['source']))
E
```

```
=== 24
def inhibition_tests(col, o1="amp_a"):
    d = pert[pert.o1 == o1]
    variants = {
        "as filed": {g: d[d.group == g][col].to_numpy() for g in ["control", "i1", "i2", "b3"]},
        "shared movies in i2 only": {"control": d[d.group == "control"][col].to_numpy(),
                                     "i2": d[d.group == "i2"][col].to_numpy(),
                                     "b3": d[(d.group == "b3") & ~d.dup][col].to_numpy()},
        "shared movies in i1 only": {"control": d[d.group == "control"][col].to_numpy(),
                                     "i1": d[d.group == "i1"][col].to_numpy(),
                                     "i2": d[(d.group == "i2") & ~d.dup][col].to_numpy(),
                                     "b3": d[(d.group == "b3") & ~d.dup][col].to_numpy()},
    }
    out = {}
    for name, vals in variants.items():
        a = roll.kw_against_control(vals, "control")
        a5 = roll.kw_against_control(vals, "control", n_comparisons=5)
        p, pb = roll.kw_omnibus(vals, n_panels=4)
        out[name] = (a, p, pb)
        print(f"  [{name}] O3(a): " + "; ".join(f"{r.group} n={r.n} median {r.median:.1f} (control {r.control_median:.1f}) p={r.p:.3g} p_bonf={r.p_bonf:.3g} (x5: {min(1, r.p * 5):.3g})" for r in a.itertuples())
[... 218 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; curl -s "https://api.dandiarchive.org/api/dandisets/001851/versions/0.260521.0237/assets/?page_size=5&glob=*.mp4" | head -c 1500; echo; sed -n 125,160p entries/ludlow-2026/roll.py
```

Result: the fetched text is not kept.

**Agent**

Network access to DANDI works. Checking whether an MP4's header gives its duration, to answer the verifier's question on the video window.

**Agent calls Bash**

```bash
cd $TMPDIR; u=$(curl -s "https://api.dandiarchive.org/api/dandisets/001851/versions/0.260521.0237/assets/2e317213-e5f1-4dbf-9648-4d4235562d08/" | python -c "import json,sys;m=json.load(sys.stdin);print([x for x in m['contentUrl'] if 's3' in x][0]); print(json.dumps({k:v for k,v in m.items() if k not in ('contentUrl','digest')})[:800], file=sys.stderr)"); echo $u; curl -s -r 0-200000 "$u" -o head.bin; python - <<'E'
import struct
b=open('head.bin','rb').read()
i=0
while i < len(b)-8:
    size,typ=struct.unpack('>I4s',b[i:i+8]); print(i,typ,size)
    if typ==b'moov':
        j=b.find(b'mvhd',i); v=b[j+4]; 
        if v==0: ts,dur=struct.unpack('>II',b[j+16:j+24])
        print('timescale',ts,'dur',dur,dur/ts)
        k=b.find(b'stsz',i); print('stsz count',struct.unpack('>I',b[k+12:k+16])[0])
        break
    if size<8: break
    i+=size
E
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; curl -s -r 44281312- "https://dandiarchive.s3.amazonaws.com/blobs/ac2/456/ac24564f-5e71-436c-bc79-a89bbf18d6fe" -o tail.bin; python - <<'E'
import struct
b=open('tail.bin','rb').read()
print(len(b), b[4:8])
j=b.find(b'mvhd'); v=b[j+4]
ts,dur=struct.unpack('>II',b[j+16:j+24]); print('mvhd timescale',ts,'dur',dur,dur/ts)
for k in [i for i in range(len(b)) if b[i:i+4]==b'tkhd']:
    w,h=struct.unpack('>II',b[k+80:k+88]); print('tkhd w,h',w>>16,h>>16)
k=b.find(b'mdhd'); ts2,d2=struct.unpack('>II',b[k+16:k+24]); print('mdhd',ts2,d2)
k=b.find(b'stsz'); print('frames',struct.unpack('>I',b[k+12:k+16])[0])
k=b.find(b'stts'); n=struct.unpack('>I',b[k+8:k+12])[0]; print('stts',[struct.unpack('>II',b[k+12+8*i:k+20+8*i]) for i in range(n)])
E
```

Result: the fetched text is not kept.

**Agent**

The videos hold 1810 frames of three cameras side by side (226 ms at 8000 frames/s), so they cover much more than the 50 ms of kinematics. Checking how the NWB file ties them to the LED onset.

**Agent calls Bash**

```bash
cd $TMPDIR; python - <<'E'
import json,urllib.request,h5py,remfile
API="https://api.dandiarchive.org/api/dandisets/001851/versions/0.260521.0237"
r=json.load(urllib.request.urlopen(API+"/assets/?page_size=10&glob=sub-fly-02062021-008/*"))
for a in r['results']: print(a['path'])
nwb=[a for a in r['results'] if a['path'].endswith('.nwb')][0]
m=json.load(urllib.request.urlopen(API+f"/assets/{nwb['asset_id']}/"))
u=[x for x in m['contentUrl'] if 's3' in x][0]
f=h5py.File(remfile.File(u),'r')
def show(name,obj):
    if 'mage' in name or 'video' in name.lower() or 'external' in name:
        if isinstance(obj,h5py.Dataset): print(name,obj.shape,obj.dtype, obj[()] if obj.size<10 else obj[:5], dict(obj.attrs))
        else: print(name, dict(obj.attrs))
f.visititems(show)
E
```

```
Exit code 1
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
ModuleNotFoundError: No module named 'h5py'
```

**Agent calls Bash**

```bash
ls -d .venv* executed/ludlow-2026/.venv* 2>/dev/null; grep -n "venv\|def run\|def cmd_run" tools/entry.py | head -20
```

```
executed/ludlow-2026/.venv
609:        if any(part in ("__pycache__", ".ipynb_checkpoints", ".venv") or part.endswith(".pyc") for part in rel.parts):
633:def run(entry_dir: Path, output_dir: Path, timeout: int, max_minutes: float, fresh: bool = False) -> int:
645:    venv = (output_dir / ".venv").resolve()
646:    python = venv / "bin" / "python"
650:    for cmd in (["uv", "venv", "--quiet", "--clear", "--python", python_of(entry_dir), str(venv)],
653:                [str(python), "-m", "ipykernel", "install", "--prefix", str(venv), "--name", kernel]):
667:            env={**os.environ, "JUPYTER_PATH": str(venv / "share" / "jupyter")})
```

**Agent calls Bash**

```bash
cd $TMPDIR; executed/ludlow-2026/.venv/bin/python - <<'E'
import json,urllib.request,h5py,remfile
API="https://api.dandiarchive.org/api/dandisets/001851/versions/0.260521.0237"
r=json.load(urllib.request.urlopen(API+"/assets/?page_size=10&glob=sub-fly-02062021-008/*"))
for a in r['results']: print(a['path'])
nwb=[a for a in r['results'] if a['path'].endswith('.nwb')][0]
m=json.load(urllib.request.urlopen(API+f"/assets/{nwb['asset_id']}/"))
u=[x for x in m['contentUrl'] if 's3' in x][0]
f=h5py.File(remfile.File(u),'r')
def show(name,obj):
    if isinstance(obj,h5py.Dataset): print(name,obj.shape,obj.dtype, obj[()] if obj.size<10 else obj[:3], {k:v for k,v in obj.attrs.items() if k not in ('namespace','object_id')})
    else: print(name, {k:v for k,v in obj.attrs.items() if k not in ('namespace','object_id')})
f['acquisition'].visititems(show)
E
```

```
sub-fly-02062021-008/sub-fly-02062021-008_ses-02062021-SS01062-UAS-GtACR1-1-008_behavior+image+ogen.nwb
sub-fly-02062021-008/sub-fly-02062021-008_ses-02062021-SS01062-UAS-GtACR1-1-008_behavior+image+ogen/064f5de0-1db0-4b42-a534-9019bdaed6f2_external_file_0.mp4
BodyOrientation {'neurodata_type': 'CompassDirection'}
BodyOrientation/SpatialSeriesBodyPitch {'comments': 'no comments', 'description': 'Body Pitch angle in the lab reference frame', 'neurodata_type': 'SpatialSeries'}
BodyOrientation/SpatialSeriesBodyPitch/data (401,) float64 [31.25635962 31.2911493  31.32708184] {'conversion': np.float64(1.0), 'offset': np.float64(0.0), 'resolution': np.float64(-1.0), 'unit': 'degrees'}
BodyOrientation/SpatialSeriesBodyPitch/reference_frame () object b'lab-centered spherical coordinates' {}
BodyOrientation/SpatialSeriesBodyPitch/timestamps (401,) float64 [-0.01     -0.009875 -0.00975 ] {'interval': np.int64(1), 'unit': 'seconds'}
BodyOrientation/SpatialSeriesBodyRoll {'comments': 'no comments', 'description': 'Body Roll angle in the lab reference frame', 'neurodata_type': 'SpatialSeries'}
BodyOrientation/SpatialSeriesBodyRoll/data (401,) float64 [-0.35088837 -0.39095984 -0.43255144] {'conversion': np.float64(1.0), 'offset': np.float64(0.0), 'resolution': np.float64(-1.0), 'unit': 'degrees'}
BodyOrientation/SpatialSeriesBodyRoll/reference_frame () object b'lab-centered spherical coordinates' {}
BodyOrientation/SpatialSeriesBodyRoll/timestamps (401,) float64 [-0.01     -0.009875 -0.00975 ] {'interval': np.int64(1), 'unit': 'seconds'}
BodyOrientation/SpatialSeriesBodyYaw {'comments': 'no comments', 'description': 'Body Yaw angle in the lab reference frame', 'neurodata_type': 'SpatialSeries'}
BodyOrientation/SpatialSeriesBodyYaw/data (401,) float64 [116.67686663 116.62641881 116.57670343] {'conversion': np.float64(1.0), 'offset': np.float64(0.0), 'resolution': np.float64(-1.0), 'unit': 'degrees'}
BodyOrientation/SpatialSeriesBodyYaw/reference_frame () object b'lab-centered spher
[... 35 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,124p entries/ludlow-2026/roll.py; sed -n 155,214p entries/ludlow-2026/roll.py
```

```
"""Loading and measures for the free-flight kinematics of dandiset 001851.

Ludlow, Dhawan, Whitehead, Teoh, Ehrhardt, Cowan, Dickerson & Cohen (2026), "A multi-muscular,
redundant strategy for free-flight roll stability", eLife, doi:10.7554/elife.112125.

Each NWB file holds one movie (one fly, one flight bout): body pitch, roll and yaw (degrees, lab
frame) and, per wing, stroke, deviation and wing pitch angles (degrees), all sampled at 8000
frames/s from t = -10 ms to t = 40 ms, with t = 0 at LED onset. The genotype is in
`general/subject/genotype`. Nothing marks a magnetic (roll) perturbation; `movie_table` tells the
roll perturbation movies from the free-flight ones by the body roll they show (see
`ROLL_PTP_THRESHOLD`). Files are streamed from the archive at the pinned version; nothing is
written to disk.

Where the parameters come from (claims file `claims/ludlow-2026.yaml`, "the criterion"; the paper,
`paper/10.7554-elife.112125.txt`, "Methods"; the code the paper links,
https://github.com/itaicohengroup/Fly-Hull-Reconstruction at commit a201b11, "the code"):

- Wing smoothing: Savitzky-Golay, order 7 and 21 frames for stroke, order 5 and 11 frames for
  deviation and wing pitch (Methods, Flight data selection and kinematic extraction). The body
  angles in the files are already smooth (the notebook shows it), so they are used as they are;
[... 162 more lines not kept]
```

**Agent**

Now editing the helper: body-angle end point at 40 ms (NaN for files ending early), roll unwrapped, video metadata kept, and an MP4 header reader.

**Agent calls Bash**

```bash
cd entries/ludlow-2026 && python - <<'E'
p='roll.py'; s=open(p).read()
old='''                o = f["acquisition/OptogeneticSeries"]'''
new='''                rec["descriptions"] = {k: _text(f[f"acquisition/{p}"].attrs["description"])
                                       for k, p in SERIES.items()}
                if rec["videos"]:
                    v = f[f"acquisition/{rec['videos'][0]}"]
                    rec["video_rate"] = float(v["starting_time"].attrs["rate"])
                    rec["video_start"] = float(v["starting_time"][()])
                    rec["video_file"] = _text(v["external_file"][0])
                o = f["acquisition/OptogeneticSeries"]'''
assert old in s; s=s.replace(old,new,1)
old='''def load_all(assets'''
new='''def video_assets() -> list[dict]:
    """Every MP4 asset at the pinned version."""
    url = f"{API}/dandisets/{DANDISET_ID}/versions/{DANDISET_VERSION}/assets/?page_size=1000&glob=*.mp4"
    out = []
    while url:
        page = _get(url)
        out += page["results"]
        url = page["next"]
    return sorted(out, key=lambda a: a["path"])


def _range(url, a, b):
    req = urllib.request.Request(url, headers={"Range": f"bytes={a}-{b}"})
    with urllib.request.urlopen(req) as r:
        return r.read()


def mp4_header(asset: dict) -> dict:
    """Frame count, frame size and playback rate of one MP4, read from its moov box by range
    requests (the file itself is not downloaded)."""
    import struct
    for _ in range(4):
        try:
            url = _s3_url(asset["asset_id"])
            pos, size = 0, asset["size"]
            while pos < size:
                h = _range(url, pos, pos + 15)
                n, typ = struct.unpack(">I4s", h[:8])
                if n == 1:
                    n = struct.unpack(">Q", h[8:16])[0]
                if typ == b"moov":
                    b = _range(url, pos, pos + n - 1)
                    k = b.find(b"stsz")
                    frames = struct.unpack(">I", b[k + 12:k + 16])[0]
                    k = b.find(b"tkhd")
                    w, hh = struct.unpack(">II", b[k + 80:k + 88])
                    k = b.find(b"mdhd")
                    ts, dur = struct.unpack(">II", b[k + 16:k + 24]) if b[k + 4] == 0 else struct.unpack(">IQ", b[k + 24:k + 36])
                    return {"path": asset["path"], "frames": frames, "width": w >> 16, "height": hh >> 16,
                            "playback_fps": frames / (dur / ts)}
                pos += n
            return {"path": asset["path"], "frames": np.nan}
        except Exception:
            continue
    return {"path": asset["path"], "frames": np.nan}


def load_all(assets'''
assert old in s; s=s.replace(old,new,1)
old='''    """Per wing, stim (4th to 7th wingbeats after onset) minus pre-stim (up to n_pre before onset).

    Body angles: (a) the change from LED onset to the last sample (40 ms), (b) the mean over the'''
new='''    """Per wing, stim (4th to 7th wingbeats after onset) minus pre-stim (up to n_pre before onset).

    Body angles: (a) the change from LED onset to t = 40 ms, the last sample of a full file (NaN
    for the files that end earlier), (b) the mean over the'''
assert old in s; s=s.replace(old,new,1)
old='''    i0 = int(np.argmin(np.abs(t)))
    for b in ["pitch_b", "roll_b", "yaw_b"]:
        x = np.unwrap(np.deg2rad(m[b])) * 180 / np.pi if b == "yaw_b" else m[b]
        out[f"{b}_end"] = x[-1] - x[i0]'''
new='''    i0 = int(np.argmin(np.abs(t)))
    i1 = int(np.argmin(np.abs(t - T_END)))
    for b in ["pitch_b", "roll_b", "yaw_b"]:
        x = np.unwrap(np.deg2rad(m[b])) * 180 / np.pi if b in ("roll_b", "yaw_b") else m[b]
        out[f"{b}_end"] = x[i1] - x[i0] if t[-1] >= T_END - 1e-6 else np.nan'''
assert old in s; s=s.replace(old,new,1)
open(p,'w').write(s)
E
grep -n "roll_b\|unwrap" roll.py | head
```

```
78:    "roll_b": "BodyOrientation/SpatialSeriesBodyRoll",
255:            roll_ptp=float(np.ptp(m["roll_b"][w])) if w.sum() > 5 else np.nan,
270:    return np.round(np.concatenate([m["roll_b"][:40], m["stroke_L"][:40]]), 6).tobytes()
337:    t, r = m["t"], m["roll_b"]
402:    for b in ["pitch_b", "roll_b", "yaw_b"]:
403:        x = np.unwrap(np.deg2rad(m[b])) * 180 / np.pi if b in ("roll_b", "yaw_b") else m[b]
446:    rho = -_lowpass(m["roll_b"])
```

**Agent calls Bash**

```bash
time ../../executed/ludlow-2026/.venv/bin/python -c "
import roll,time
from concurrent.futures import ThreadPoolExecutor
v=roll.video_assets(); print(len(v))
t=time.time()
with ThreadPoolExecutor(16) as ex: r=list(ex.map(roll.mp4_header, v[:48]))
print(time.time()-t); import pandas as pd; d=pd.DataFrame(r); print(d.drop(columns='path').describe())
"
```

```
797
5.593871831893921
       frames   width  height  playback_fps
count    48.0    48.0    48.0  4.800000e+01
mean   1810.0  1536.0   512.0  3.000003e+01
std       0.0     0.0     0.0  3.590310e-15
min    1810.0  1536.0   512.0  3.000003e+01
25%    1810.0  1536.0   512.0  3.000003e+01
50%    1810.0  1536.0   512.0  3.000003e+01
75%    1810.0  1536.0   512.0  3.000003e+01
max    1810.0  1536.0   512.0  3.000003e+01

real	0m7.476s
user	0m1.811s
sys	0m0.261s
```

**Agent**

Reading 797 MP4 headers takes about 90 s. Before writing the stroke-convention cell, a quick look at the raw stroke and wing-pitch values in a few files.

**Agent calls Bash**

```bash
time ../../executed/ludlow-2026/.venv/bin/python -c "
import roll, numpy as np
from scipy.signal import find_peaks
a=roll.asset_list()[:6]
ms=roll.load_all(a)
for m in ms:
    sm=roll.smooth_wings(m)
    for s in 'LR':
        st,wp=sm['stroke_'+s],sm['wpitch_'+s]
        mx,_=find_peaks(st,prominence=20); mn,_=find_peaks(-st,prominence=20)
        pk,_=find_peaks(wp,prominence=20); tr,_=find_peaks(-wp,prominence=20)
        print(s,'stroke max %.0f min %.0f'%(np.median(st[mx]),np.median(st[mn])),'| pitch max %.0f min %.0f'%(np.median(wp[pk]),np.median(wp[tr])),
          '| pitch at stroke max %.0f, at stroke min %.0f'%(np.median(wp[mx]),np.median(wp[mn])),
          '| stroke rising at pitch max: %.2f'%np.mean([st[k+1]>st[k-1] for k in pk if 0<k<len(st)-1]))
print(ms[0]['descriptions'])
"
```

```
L stroke max -31 min -172 | pitch max 162 min 26 | pitch at stroke max 77, at stroke min 94 | stroke rising at pitch max: 0.00
R stroke max 170 min 23 | pitch max 161 min 29 | pitch at stroke max 110, at stroke min 76 | stroke rising at pitch max: 1.00
L stroke max -23 min -169 | pitch max 165 min 22 | pitch at stroke max 73, at stroke min 80 | stroke rising at pitch max: 0.00
R stroke max 168 min 20 | pitch max 165 min 23 | pitch at stroke max 81, at stroke min 77 | stroke rising at pitch max: 1.00
L stroke max -34 min -159 | pitch max 154 min 21 | pitch at stroke max 99, at stroke min 73 | stroke rising at pitch max: 0.00
R stroke max 155 min 32 | pitch max 162 min 24 | pitch at stroke max 61, at stroke min 73 | stroke rising at pitch max: 1.00
L stroke max -33 min -163 | pitch max 171 min 33 | pitch at stroke max 78, at stroke min 103 | stroke rising at pitch max: 0.00
R stroke max 162 min 30 | pitch max 169 min 24 | pitch at stroke max 109, at stroke min 65 | stroke rising at pitch max: 1.00
L stroke max -35 min -158 | pitch max 164 min 27 | pitch at stroke max 68, at stroke min 98 | stroke rising at pitch max: 0.00
R stroke max 161 min 32 | pitch max 170 min 26 | pitch at stroke max 82, at stroke min 71 | stroke rising at pitch max: 1.00
L stroke max -42 min -151 | pitch max 165 min 27 | pitch at stroke max 64, at stroke min 97 | stroke rising at pitch max: 0.00
R stroke max 154 min 37 | pitch max 163 min 28 | pitch at stroke max 96, at stroke min 65 | stroke rising at pitch max: 1.00
{'pitch_b': 'Body Pitch angle in the lab reference frame', 'roll_b': 'Body Roll angle in the lab reference frame', 'yaw_b': 'Body Yaw angle in the lab reference frame', 'stroke_L': 'Left wing stroke angle', 'dev_L': 'Left wing deviation angle', 'wpitch_L': 'Left wing pitch angle', 'stroke_R': 'Right wing stroke angle', 'dev_R': 'Right wing deviation angle', 'wpitch_R': 'Right wing pitch angle'}

real	0m6.677s
user	0m1.689s
sys	0m0.201s
```

**Agent**

The data leave the stroke direction open: wing pitch peaks (about 165°) while |stroke| rises toward its maximum. Checking what the paper says about which sweep carries the peak pitch.

**Agent calls Bash**

```bash
cd ../..; grep -n -o ".\{300\}\(back-to-front\|front-to-back\|rearmost\|back flip\|backstroke\|downstroke\|upstroke\|stroke angle\).\{300\}" paper/10.7554-elife.112125.txt | head -20
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n -i -o ".\{0,250\}\(back to front\|front to back\|rearmost\|back flip\|backstroke\|downstroke\|upstroke\|stroke angle\|90°\|90 degrees\).\{0,250\}" paper/10.7554-elife.112125.txt | head -20
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR && (test -d fhr || git clone -q https://github.com/itaicohengroup/Fly-Hull-Reconstruction fhr) && cd fhr && git checkout -q a201b11eff90a6f9eacfeb1241e4d769c2489472 && grep -rli "flip" --include=*.m . | head -30
```

```
./util/myFTest.m
./simulation/myControllerDelay.m
./simulation/getFakeWingKin.m
./simulation/get_sim_data_CI.m
./simulation/makeSimulationMovie.m
./simulation/optim_attempt/getFakeWingKin_optim.m
./cine file handling/myOpenCinFile.m
./plotting/plotWingstrokeBackground.m
./plotting/pitchVelAndPhiCorr.m
./plotting/getBallAndStickData.m
./plotting/plotPitchAndPhiFront.m
./plotting/perturbationFigure2D.m
./plotting/plotAndMovie.m
./plotting/shadedErrorBar.m
./plotting/phiTorquePlot.m
./calc kinematics/calcAnglesMain.m
./calc kinematics/smoothWingAngles.m
./calc kinematics/findCorrectionTimes.m
./calc kinematics/smoothBodyAngles.m
./calc kinematics/calcBodyRoll.m
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/fhr; sed -n 1,200p "core functions/findWingFlipTimes_mk3.m" | grep -v "^\s*$" | head -120; grep -n -i "front\|back" "controller fitting/calcSteadyPhiFront.m" "plotting/plotPitchAndPhiFront.m" | head -20
```

```
function [fwdFlipTimes, backFlipTimes, fwdFlipInd, backFlipInd, fwdFlipPhi, ...
    backFlipPhi, badIndices] = findWingFlipTimes_mk3 (t, phi, plotFlag)
% fwd flips is when phi is minimum (towards 0)
% back flips is when phi is maximum (towards 180)
if (~exist('plotFlag','var'))
    plotFlag = false ;
end
W = 9 ;% windows is it-9 : it+9
N = length(t) ;
maxIndices = zeros(N,1) ;
minIndices = zeros(N,1) ;
badIndices = zeros(N,1) ;
maxCounter = 0 ;
minCounter = 0 ;
badCounter = 0 ;
testvec = NaN(N,1) ;
% find neighborhood of local extrema
for it=2:(N-1)
    i1 = max([1, it-W]) ;
    i2 = min([N, it+W]) ;
[... 98 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/edit_nb.py <<'EOF'
import json
P='entries/ludlow-2026/reproduce_ludlow_2026.ipynb'
nb=json.load(open(P))
cells=nb['cells']
def src(i): return ''.join(cells[i]['source'])
def setsrc(i,s): cells[i]['source']=s.splitlines(keepends=True)
def find(prefix):
    r=[i for i,c in enumerate(cells) if src(i).startswith(prefix)]
    assert len(r)==1,(prefix,r); return r[0]
def code(s,tags=None):
    c={"cell_type":"code","execution_count":None,"metadata":{},"outputs":[],"source":s.splitlines(keepends=True)}
    if tags: c['metadata']['tags']=tags
    return c
def md(s): return {"cell_type":"markdown","metadata":{},"source":s.splitlines(keepends=True)}
def replace(i, old, new):
    s=src(i); assert old in s,(i,old); setsrc(i, s.replace(old,new,1))

# --- fig4kp O5(a) majority reading (cell 55)
i=find("# fig4kp: ratio")
setsrc(i, src(i)+'''
# O5(a) read by the majority, as the criterion's O5(a) says: every pair of one i1 (or i2) movie and
# one b3 movie gives a ratio; the reading holds when more than half of all such pairs are in range.
print("\\nO5(a) by movie pairs: fraction of (i1 or i2 movie, b3 movie) pairs with the ratio in 1.8 to 4.4, and the median ratio")
rows = []
for area in ("ellipse", "code"):
    for rd in ("a", "b", "c"):
        for tr in ("z", "roll", "larger"):
            def per_movie(c):
                v = []
                for a in an4[(c, area, "a")].values():
                    s = a["stroke"]
                    zz, rr = abs(s[f"z_{READ[rd][0]}"]), abs(s[f"roll_{READ[rd][0]}"])
                    v.append(max(zz, rr) if tr == "larger" else (zz if tr == "z" else rr))
                return np.array(v)
            b3v = per_movie("b3")
            r = np.concatenate([(per_movie(c)[:, None] / b3v[None, :]).ravel() for c in ("i1", "i2")])
            rows.append(dict(area=area, O6=rd, torque=tr, n_pairs=len(r), frac_in_range=np.mean((r >= 1.8) & (r <= 4.4)),
                             median_ratio=np.median(r), q25=np.quantile(r, 0.25), q75=np.quantile(r, 0.75)))
print(pd.DataFrame(rows).round(2).to_string(index=False))
''')

# --- fig4 per-movie contrasts (after cell 54)
i=find("def corrective_signs")
cells.insert(i+1, code('''# The contrasts behind the Figure 4 verdicts, per movie (O5a, ellipse area, reading a), in 1e-10 N m:
# stroke and wing pitch y-contrasts of roll and z torque, and the all-variable change.
for cond in ("i1", "i2", "b3"):
    rows = []
    for i, a in an4[(cond, "ellipse", "a")].items():
        st, wp = a["stroke"], a["wpitch"]
        rows.append(dict(movie=i, stroke_roll=st["roll_y_mean"] * 1e10, pitch_roll=wp["roll_y_mean"] * 1e10,
                         stroke_z=st["z_y_mean"] * 1e10, pitch_z=wp["z_y_mean"] * 1e10,
                         all_roll=st["roll_all"] * 1e10, all_z=st["z_all"] * 1e10))
    t = pd.DataFrame(rows)
    print(f"{cond}: {len(t)} movies; |stroke roll| > |pitch roll| in {np.mean(t.stroke_roll.abs() > t.pitch_roll.abs()):.2f}")
    print(t.round(1).to_string(index=False))
''', ['claim:fig4cf-i1-unilateral-torques', 'claim:fig4gj-i2-unilateral-torques', 'claim:fig4kp-stroke-increase-torques']))

# --- mean force vector per wing (cell 48)
i=find("P_ell = roll.qs_params")
replace(i, '''# average wingbeats (O5b)''', '''# signed wingbeat-mean force per wing (body frame x forward, y left, z up in the code's geometry), in units of weight
for area, P in (("ellipse", P_ell), ("code", P_code)):
    for s in "RL":
        Fw = np.array([roll.wing_torque(pre[(s, "stroke")], pre[(s, "dev")], pre[(s, "wpitch")], T, s, P)[1] for pre, post, T in f3.values()]) / MG
        print(f"  {area} area, wing slot {s}: median force (x, y, z) = ({np.median(Fw[:, 0]):+.2f}, {np.median(Fw[:, 1]):+.2f}, {np.median(Fw[:, 2]):+.2f}) weights")
print(f"  ratio of the two areas (code / ellipse): {P_code['S'] / P_ell['S']:.2f}")
# average wingbeats (O5b)''')

# --- Figure 2 compare: p_bonf with k = 5
i=find("def fig2_values")
replace(i, '''                             p=a.p, p_bonf=a.p_bonf))''', '''                             p=a.p, p_bonf=a.p_bonf, p_bonf5=min(1.0, a.p * 5)))''')
replace(i, '''MEAS = [''', '''# p_bonf: Bonferroni over the three groups the dataset holds; p_bonf5: over the five comparisons of
# panels 2J and 2K (i1, i2 and b3 here, b1 and b2 in the paper).
MEAS = [''')

# --- controller gains: sign per movie (cell 28)
i=find("fit_rows = []")
setsrc(i, src(i)+'''
print("\\nfraction of fits (delay off the bound) with positive gains, by group:")
for sub in (True, False):
    k = fits[(fits["rho0"] == sub) & fits['ok'].astype(bool) & ~fits['at_lower_bound'].astype(bool)]
    print(f"  {'rho - rho(15 ms)' if sub else 'rho as is'}: " + "; ".join(
        f"{g} K_i>0 {np.mean(d.K_i > 0):.2f}, K_p>0 {np.mean(d.K_p > 0):.2f} (n={len(d)})" for g, d in k.groupby("group")))
''')

# --- fig1ij: lower-wing change at each wingbeat from 22 to 40 ms (cell 18)
i=find('CLAIM = "fig1ij')
setsrc(i, src(i)+'''
# The lower wing's stroke amplitude change (O1a) at every wingbeat that starts at or after 22 ms,
# against the pre-perturbation wingbeat, by start time: does the shortened window (to 40 ms, not
# 50 ms) hide a later increase?
rows = []
for _, r in df[df.perturbation & (df.group == "control")].iterrows():
    m = movies[r.idx]
    c = roll.roll_correction(m, "amp_a")
    if c is None:
        continue
    lo = "L" if c["upper"] == "R" else "R"
    w = roll.movie_wingbeats(m)[lo]
    for _, b in w[w.start >= 0.022].iterrows():
        rows.append(dict(idx=r.idx, start_ms=1000 * b.start, end_ms=1000 * b.end, d_lower=b.amp_a - c["pre_lower"].amp_a))
lw = pd.DataFrame(rows)
lw["k"] = lw.groupby("idx").cumcount() + 1
print("\\nlower wing, n-th wingbeat starting at or after 22 ms: change in stroke amplitude (O1a), degrees")
for k, d in lw.groupby("k"):
    p = wilcoxon(d.d_lower).pvalue if len(d) >= 6 else np.nan
    print(f"  wingbeat {k}: n = {len(d)}, start {d.start_ms.median():.1f} ms (median), mean change {d.d_lower.mean():+.1f}, median {d.d_lower.median():+.1f}, increase in {(d.d_lower > 0).sum()}, Wilcoxon p = {p:.2g}")
last = lw.sort_values("k").groupby("idx").tail(1)
print(f"  last wingbeat of each movie (ends {last.end_ms.min():.1f} to {last.end_ms.max():.1f} ms): mean change {last.d_lower.mean():+.1f}, Wilcoxon p = {wilcoxon(last.d_lower).pvalue:.2g}")
''')

# --- inhibition tests: variant without Expr_213 (cell 24)
i=find("def inhibition_tests")
replace(i, '''    }
    out = {}''', '''        "without 08042025/Expr_213": {g: d[(d.group == g) & (d.experiment != "08042025/Expr_213")][col].to_numpy()
                                      for g in ["control", "i1", "i2", "b3"]},
    }
    out = {}''')

# --- stroke and wing pitch convention (after roll-sign cell)
i=[k for k,c in enumerate(cells) if 'roll-sign' in (c.get('metadata',{}).get('tags') or [])][0]
cells.insert(i+1, code('''# The stroke and wing pitch conventions, which the files do not document (descriptions below). The
# linked code (core functions/findWingFlipTimes_mk3.m) puts the front flip at the minimum of the
# stroke angle ("towards 0") and the back flip at its maximum ("towards 180"); the attempt follows it
# with |stroke| (the left wing's stroke is negative). The paper ties the peak wing pitch to the
# back-to-front sweep (Results, Detailed wing kinematics, paragraph 2). Here: |stroke| at each
# 90-degree crossing of wing pitch, by the |stroke| extremum it is nearest, and on which sweep wing
# pitch peaks. Free-flight GtACR1 control movies, the first 60.
from scipy.signal import find_peaks
print("descriptions:", {k: movies[0]["descriptions"][k] for k in ("stroke_L", "wpitch_L", "roll_b")})
cr_rows, pk_rows = [], []
for i in list(df[(~df.perturbation) & (df.group == "control") & (df.effector == "GtACR1")].idx[:60]):
    sm = roll.smooth_wings(movies[i])
    for s in "LR":
        a, wp = np.abs(sm[f"stroke_{s}"]), sm[f"wpitch_{s}"]
        mx, _ = find_peaks(a, prominence=20, distance=16)
        mn, _ = find_peaks(-a, prominence=20, distance=16)
        for c in np.nonzero(np.diff(np.sign(wp - 90.0)) != 0)[0]:
            dmx = np.min(np.abs(mx - c)) if len(mx) else 999
            dmn = np.min(np.abs(mn - c)) if len(mn) else 999
            cr_rows.append(dict(at="|stroke| maximum" if dmx < dmn else "|stroke| minimum", abs_stroke=a[c],
                                frames_away=min(dmx, dmn), pitch_rising=bool(wp[c + 1] > wp[c])))
        pk, _ = find_peaks(wp, prominence=20, distance=16)
        for k in pk[(pk > 0) & (pk < len(a) - 1)]:
            pk_rows.append(dict(sweep="|stroke| rising" if a[k + 1] > a[k - 1] else "|stroke| falling", wpitch=wp[k], abs_stroke=a[k]))
cr, pkd = pd.DataFrame(cr_rows), pd.DataFrame(pk_rows)
print("\\n90-degree crossings of wing pitch, by nearest |stroke| extremum:")
print(cr.groupby("at").agg(n=("abs_stroke", "size"), abs_stroke_median=("abs_stroke", "median"),
      frames_away_median=("frames_away", "median"), pitch_rising=("pitch_rising", "mean")).round(2).to_string())
print("\\nwing pitch maxima, by the sweep they fall on:")
print(pkd.groupby("sweep").agg(n=("wpitch", "size"), wpitch_median=("wpitch", "median"), abs_stroke_median=("abs_stroke", "median")).round(1).to_string())
print("\\nso with the code's convention (|stroke| largest at the back) the wing pitch maximum falls on the",
      "front-to-back sweep" if (pkd.sweep == "|stroke| rising").mean() > 0.5 else "back-to-front sweep")
jumps = sum(bool(np.any(np.abs(np.diff(m["roll_b"])) > 180)) for m in movies)
print(f"files whose body roll jumps by more than 180 degrees between samples (wrapping): {jumps}; roll range {min(m['roll_b'].min() for m in movies):.0f} to {max(m['roll_b'].max() for m in movies):.0f}")
''', ['finding-stroke-convention']))

# --- video window (after finding-time-window)
i=[k for k,c in enumerate(cells) if 'finding-time-window' in (c.get('metadata',{}).get('tags') or [])][0]
replace(i, '''print("complete wingbeats''', '''# The videos beside the kinematics: frame count and frame size from each MP4's header (range
# requests on its moov box), and the rate and start the NWB files give them.
from concurrent.futures import ThreadPoolExecutor
vassets = roll.video_assets()
with ThreadPoolExecutor(16) as ex:
    vh = pd.DataFrame(list(ex.map(roll.mp4_header, vassets)))
print(f"MP4 files: {len(vassets)}; header read for {int(vh.frames.notna().sum())}; frames per video: {vh.frames.value_counts().to_dict()};",
      f"frame size (width x height): {vh.groupby(['width', 'height']).size().to_dict()} (three 512 x 512 camera views side by side)")
print(f"at 8000 frames/s (Methods) {vh.frames.median():.0f} frames last {vh.frames.median() / 8:.1f} ms; the kinematics hold 401 samples (50 ms)")
print("NWB files with a video:", sum(bool(m["videos"]) for m in movies), "of", len(movies),
      "| video rate in the NWB files (frames/s):", sorted({round(m["video_rate"], 2) for m in movies if m["videos"]}),
      "| video starting_time (s):", sorted({m["video_start"] for m in movies if m["videos"]}))
print("complete wingbeats''')
json.dump(nb,open(P,'w'),indent=1,ensure_ascii=False); open(P,'a').write('\n')
print("ok", len(cells))
EOF
git diff --stat; python $TMPDIR/edit_nb.py && git diff --stat
```

```
entries/ludlow-2026/roll.py | 62 ++++++++++++++++++++++++++++++++++++++++++---
 1 file changed, 59 insertions(+), 3 deletions(-)
ok 61
 entries/ludlow-2026/reproduce_ludlow_2026.ipynb | 352 +++++++++++++++++++++++-
 entries/ludlow-2026/roll.py                     |  62 ++++-
 2 files changed, 403 insertions(+), 11 deletions(-)
```

**Agent calls Bash**

```bash
git diff entries/ludlow-2026/reproduce_ludlow_2026.ipynb | head -40; git diff entries/ludlow-2026/reproduce_ludlow_2026.ipynb | tail -15
```

```
diff --git a/entries/ludlow-2026/reproduce_ludlow_2026.ipynb b/entries/ludlow-2026/reproduce_ludlow_2026.ipynb
index 50f1637..e978e01 100644
--- a/entries/ludlow-2026/reproduce_ludlow_2026.ipynb
+++ b/entries/ludlow-2026/reproduce_ludlow_2026.ipynb
@@ -83,7 +83,27 @@
    },
    "execution_count": null,
    "outputs": [],
-   "source": "# Time window held by the files against the windows the paper's analyses use.\nprint(\"first sample (ms):\", sorted({round(m['t'][0] * 1000, 2) for m in movies}))\nprint(\"last sample (ms): max\", round(max(m['t'][-1] for m in movies) * 1000, 2),\n      \"| files ending before 40 ms:\", int((df.t1 < 0.0399).sum()), \"| files starting after -10 ms:\", int((df.t0 > -0.00999).sum()))\nprint(\"paper: pre-stim = 4 wingbeats before onset (about 18 ms at 225 Hz); correction period 22 to 50 ms;\",\n      \"quasi-steady movies in view from -20 to 50 ms\")\nprint(\"complete wingbeats before onset per movie (left wing, free flight):\", ff.n_pre_L.describe()[[\"min\", \"50%\", \"max\"]].to_dict())",
+   "source": [
+    "# Time window held by the files against the windows the paper's analyses use.\n",
+    "print(\"first sample (ms):\", sorted({round(m['t'][0] * 1000, 2) for m in movies}))\n",
+    "print(\"last sample (ms): max\", round(max(m['t'][-1] for m in movies) * 1000, 2),\n",
+    "      \"| files ending before 40 ms:\", int((df.t1 < 0.0399).sum()), \"| files starting after -10 ms:\", int((df.t0 > -0.00999).sum()))\n",
+    "print(\"paper: pre-stim = 4 wingbeats before onset (about 18 ms at 225 Hz); correction period 22 to 50 ms;\",\n",
+    "      \"quasi-steady movies in view from -20 to 50 ms\")\n",
+    "# The videos beside the kinematics: frame count and frame size from each MP4's header (range\n",
+    "# requests on its moov box), and the rate and start the NWB files give them.\n",
+    "from concurrent.futures import ThreadPoolExecutor\n",
+    "vassets = roll.video_assets()\n",
[... 35 more lines not kept]
```

**Agent**

Keeping the notebook's own JSON format (one string per cell, cell ids, no final newline):

**Agent calls Bash**

```bash
python - <<'E'
import json
P='entries/ludlow-2026/reproduce_ludlow_2026.ipynb'
nb=json.load(open(P))
ids=set()
for c in nb['cells']:
    if isinstance(c['source'],list): c['source']=''.join(c['source']).rstrip('\n')
    if 'id' in c: ids.add(c['id'])
prev=None
for c in nb['cells']:
    if 'id' not in c:
        n=prev+'b'
        while n in ids: n+='b'
        c['id']=n; ids.add(n)
    prev=c['id']
s=json.dumps(nb,indent=1,ensure_ascii=False)
open(P,'w').write(s)
E
git diff --stat; git diff entries/ludlow-2026/reproduce_ludlow_2026.ipynb | grep '^[+-]  *"id"'
```

```
entries/ludlow-2026/reproduce_ludlow_2026.ipynb | 40 +++++++++++++---
 entries/ludlow-2026/roll.py                     | 62 +++++++++++++++++++++++--
 2 files changed, 92 insertions(+), 10 deletions(-)
+   "id": "c011b"
+   "id": "c054b"
```

**Agent calls Bash**

```bash
date -u; python - <<'E'
import json,ast
nb=json.load(open('entries/ludlow-2026/reproduce_ludlow_2026.ipynb'))
for i,c in enumerate(nb['cells']):
    if c['cell_type']=='code': ast.parse(c['source'])
print('syntax ok')
E
python -c "import ast;ast.parse(open('entries/ludlow-2026/roll.py').read())"
```

```
Thu Dec 10 14:55:12 UTC 2026
syntax ok
```

**Agent calls Bash**

```bash
time python tools/entry.py all entries/ludlow-2026 2>&1 | tail -30
```

```
Installed kernelspec registry-ludlow-2026 in executed/ludlow-2026/.venv/share/jupyter/kernels/registry-ludlow-2026
0 error(s)
pass  reproduce_ludlow_2026.ipynb  (889 s)

real	15m1.636s
user	3m13.384s
sys	1m8.116s
```

**Agent**

The run passed (889 s). Reading the outputs of the new and changed cells.

**Agent calls Bash**

```bash
date -u; python - <<'E'
import json
nb=json.load(open('executed/ludlow-2026/reproduce_ludlow_2026.ipynb'))
def out(c):
    s=''
    for o in c.get('outputs',[]):
        if 'text' in o: s+=''.join(o['text'])
        elif 'data' in o: s+=''.join(o['data'].get('text/plain',''))
        elif o.get('output_type')=='error': s+='ERROR '+o['ename']+o['evalue']
    return s
for i,c in enumerate(nb['cells']):
    tags=c.get('metadata',{}).get('tags',[])
    if c['cell_type']=='code' and any(t in tags for t in ['finding-time-window','finding-stroke-convention','claim:fig1ij-stroke-amplitude-asymmetry','claim:figs1-2-controller-gains-unchanged']):
        print('=====',i,tags); print(out(c))
E
```

```
Thu Dec 10 15:10:20 UTC 2026
===== 8 ['finding-time-window']
first sample (ms): [np.float64(-10.0), np.float64(-9.12), np.float64(-8.25), np.float64(-1.13), np.float64(2.38), np.float64(10.0), np.float64(36.0)]
last sample (ms): max 40.0 | files ending before 40 ms: 73 | files starting after -10 ms: 7
paper: pre-stim = 4 wingbeats before onset (about 18 ms at 225 Hz); correction period 22 to 50 ms; quasi-steady movies in view from -20 to 50 ms
MP4 files: 797; header read for 797; frames per video: {1810: 555, 2311: 182, 2301: 60}; frame size (width x height): {(1536, 512): 555, (2112, 704): 226, (2304, 768): 16} (three 512 x 512 camera views side by side)
at 8000 frames/s (Methods) 1810 frames last 226.2 ms; the kinematics hold 401 samples (50 ms)
NWB files with a video: 866 of 866 | video rate in the NWB files (frames/s): [30.0] | video starting_time (s): [0.0]
complete wingbeats before onset per movie (left wing, free flight): {'min': 1.0, '50%': 1.0, 'max': 2.0}

===== 12 ['finding-stroke-convention']
descriptions: {'stroke_L': 'Left wing stroke angle', 'wpitch_L': 'Left wing pitch angle', 'roll_b': 'Body Roll angle in the lab reference frame'}

90-degree crossings of wing pitch, by nearest |stroke| extremum:
                     n  abs_stroke_median  frames_away_median  pitch_rising
at                                                                         
|stroke| maximum  1368             165.13                 1.0          0.04
|stroke| minimum  1359              35.96                 1.0          0.97

wing pitch maxima, by the sweep they fall on:
[... 68 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json
nb=json.load(open('executed/ludlow-2026/reproduce_ludlow_2026.ipynb'))
def out(c):
    s=''
    for o in c.get('outputs',[]):
        if 'text' in o: s+=''.join(o['text'])
        elif 'data' in o: s+=''.join(o['data'].get('text/plain',''))
    return s
for i,c in enumerate(nb['cells']):
    tags=c.get('metadata',{}).get('tags',[])
    if c['cell_type']=='code' and any(t in tags for t in ['claim:fig2abc-i1-activation','claim:fig2def-i2-activation','claim:fig2ghi-b3-inhibition','claim:fig2s1-no-effect-other-manipulations','claim:fig2jk-two-functional-groups']):
        print('=====',i,tags); print(out(c))
E
```

```
===== 34 ['claim:fig2abc-i1-activation']
i1 activation against CsChrimson control, reading B:
       measure o4   n     mean   median  control_n  control_mean  control_median      p  p_bonf  p_bonf5
         amp_a  a  58 -28.5564 -29.7969        222       -1.8998         -1.3818 0.0000  0.0000   0.0000
         amp_a  b 116 -28.5564 -29.3293        444       -1.8998         -1.2005 0.0000  0.0000   0.0000
         amp_b  a  58 -29.9715 -31.0826        222       -1.9696         -1.7592 0.0000  0.0000   0.0000
         amp_b  b 116 -29.9715 -30.3223        444       -1.9696         -2.0705 0.0000  0.0000   0.0000
    pitch_peak  a  58  -9.1803  -5.8562        222       -0.8570         -0.3972 0.0000  0.0000   0.0000
    pitch_peak  b 116  -9.1803  -5.1088        444       -0.8570         -0.5450 0.0000  0.0000   0.0000
     pitch_amp  a  58  -9.1346  -5.4955        222       -0.6208         -0.2780 0.0000  0.0000   0.0000
     pitch_amp  b 116  -9.1346  -5.9477        444       -0.6208         -0.4819 0.0000  0.0000   0.0000
   pitch_b_end  a  58  -7.5364  -4.4154        222        0.9318          0.4951 0.0000  0.0000   0.0000
pitch_b_period  a  58  -2.1669  -1.9995        222        1.1480          0.8754 0.0011  0.0033   0.0055
    roll_b_end  a  58   4.6150   3.1552        222       -1.3795         -0.4097 0.1145  0.3434   0.5723
 roll_b_period  a  58   0.3459   2.5723        222       -0.7506         -0.3687 0.4314  1.0000   1.0000
     yaw_b_end  a  58  -0.3262   1.6685        222        1.5716          0.1945 0.8201  1.0000   1.0000
  yaw_b_period  a  58   0.6165  -1.1302        222        0.7613          0.0419 0.8398  1.0000   1.0000
i1 activation against CsChrimson control, reading A:
       measure o4   n     mean   median  control_n  control_mean  control_median      p  p_bonf  p_bonf5
         amp_a  a  58 -28.5564 -29.7969        254       -5.1279         -2.8913 0.0000  0.0000   0.0000
[... 144 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json
nb=json.load(open('executed/ludlow-2026/reproduce_ludlow_2026.ipynb'))
def out(c):
    s=''
    for o in c.get('outputs',[]):
        if 'text' in o: s+=''.join(o['text'])
        elif 'data' in o: s+=''.join(o['data'].get('text/plain',''))
    return s
for i,c in enumerate(nb['cells']):
    tags=c.get('metadata',{}).get('tags',[])
    if c['cell_type']=='code' and (tags==['qs-fig3'] or tags==['claim:fig4kp-stroke-increase-torques'] or 'claim:fig3de-stroke-amplitude-little-roll-torque' in tags or ('claim:fig4cf-i1-unilateral-torques' in tags)):
        o=out(c); print('=====',i,tags); print(o[:6000])
E
```

```
===== 49 ['qs-fig3']
control perturbation movies, full length: 17 | with both wingbeats: 16
wingbeat-mean force / weight, pre-perturbation wingbeats: ellipse area median 0.50; code's area median 1.89
  ellipse area, wing slot R: median force (x, y, z) = (+0.21, +0.04, +0.16) weights
  ellipse area, wing slot L: median force (x, y, z) = (+0.19, -0.05, +0.16) weights
  code area, wing slot R: median force (x, y, z) = (+0.79, +0.16, +0.61) weights
  code area, wing slot L: median force (x, y, z) = (+0.71, -0.17, +0.60) weights
  ratio of the two areas (code / ellipse): 4.91

O5(b) average wingbeats, ellipse area: contrasts in 1e-10 N m
             variable  roll_y_mean  roll_y_x0  roll_y_x1  roll_x_mean  roll_x_y0  roll_x_y1  roll_all  z_y_mean  z_y_x0  z_y_x1  z_x_mean  z_x_y0  z_x_y1  z_all
    lower stroke (3D)         3.08       2.86       3.35        12.79      12.58      13.07     15.93     -5.88   -5.98   -5.83     -3.03   -3.13   -2.98  -8.96
    upper stroke (3E)         5.56       6.53       4.51        10.39      11.42       9.40     15.93    -13.78  -12.18  -15.16      4.55    6.20    3.22  -8.96
     upper pitch (3F)         7.96       9.24       6.73         7.82       9.20       6.69     15.93      6.76    7.44    6.26    -15.99  -15.22  -16.41  -8.96
    lower pitch (S2A)         2.43       2.38       2.49        13.48      13.44      13.55     15.93      4.36    4.31    4.32    -13.24  -13.28  -13.27  -8.96
upper deviation (S2B)        -2.22      -2.23      -2.16        18.06      18.09      18.16     15.93     -0.84   -1.03   -0.56     -8.24   -8.40   -7.93  -8.96
lower deviation (S2C)        -1.15      -1.22      -0.97        17.03      16.90      17.15     15.93      0.07   -0.04    0.16     -9.03   -9.12   -8.92  -8.96

===== 50 ['claim:fig3de-stroke-amplitude-little-roll-torque', 'claim:fig3f-upper-wing-pitch-drives-roll-torque', 'claim:fig3hj-stroke-amplitude-drives-z-torque', 'claim:fig3s2-other-variables-small-torque']
=== wing area: ellipse
[... 193 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/edit2.py <<'EOF'
import json
P='entries/ludlow-2026/reproduce_ludlow_2026.ipynb'
nb=json.load(open(P)); cells=nb['cells']
def src(i): return cells[i]['source']
def find(prefix):
    r=[i for i,c in enumerate(cells) if c['source'].startswith(prefix)]; assert len(r)==1,(prefix,r); return r[0]
def replace(i, old, new):
    assert old in cells[i]['source'],(i,old); cells[i]['source']=cells[i]['source'].replace(old,new,1)

i=find("def fig2_values")
replace(i, "rows.append(dict(measure=meas, o4=o4, n=len(x),", "rows.append(dict(measure=meas, o4=o4, n=int(np.sum(~np.isnan(x))),")
replace(i, "control_n=len(c),", "control_n=int(np.sum(~np.isnan(c))),")

i=find("P_ell = roll.qs_params")
replace(i, '''def little(val, largest, rule):
    return abs(val) < 5e-10 if rule == "i" else abs(val) < 0.25 * largest''',
'''def little(val, largest, rule, scale=1.0):
    # scale: a factor on the torques for rule (i), to test the absolute threshold at another model scale
    return abs(val) * scale < 5e-10 if rule == "i" else abs(val) < 0.25 * largest''')

i=find("def fig3_verdicts")
replace(i, "def fig3_verdicts(an):", "def fig3_verdicts(an, scale=1.0):")
replace(i, "not little(zc[v], L_z, rule) for v", "not little(zc[v], L_z, rule, scale) for v")
replace(i, "and little(zc[(\"R\", \"wpitch\")], L_z, rule))", "and little(zc[(\"R\", \"wpitch\")], L_z, rule, scale))")
replace(i, "s2 = all(little(yc[v], L_roll, rule) and little(zc[v], L_z, rule) for v", "s2 = all(little(yc[v], L_roll, rule, scale) and little(zc[v], L_z, rule, scale) for v")
cells[i]['source'] += '''

# Rule (i) is an absolute threshold, so it depends on the model's scale, which supports 0.50 (ellipse)
# or 1.89 (code's area) of the fly's weight. Rule (i) again with the torques rescaled so that the
# pre-perturbation wingbeat's mean force equals the weight (rule ii does not depend on the scale).
for area, Fs in (("ellipse", Fz), ("code", Fc)):
    sc = 1 / np.median([np.linalg.norm(F) / MG for F in Fs])
    vb = pd.DataFrame(fig3_verdicts(an3["b"][area], sc)).T
    va = {i: fig3_verdicts(a, sc) for i, a in an3["a"][area].items()}
    frac = pd.DataFrame({k: pd.DataFrame({i: v[k] for i, v in va.items()}).T.mean() for k in vb.index}).T
    print(f"=== {area} area, torques x {sc:.2f} (weight supported), rule (i): O5(b) met, and O5(a) fraction of movies")
    print(pd.concat([vb.xs("i", level=1).add_prefix("O5b "), frac.xs("i", level=1).round(2).add_prefix("O5a ")], axis=1).to_string())'''

i=find("def corrective_signs")
replace(i, "def fig4_verdicts(a, rs, zs, cond):", "def fig4_verdicts(a, rs, zs, cond, scale=1.0):")
replace(i, "and little(pz, L_z, rule))\n", "and little(pz, L_z, rule, scale))\n")
replace(i, "and not little(sz, L_z, rule) and little(pz, L_z, rule))", "and not little(sz, L_z, rule, scale) and little(pz, L_z, rule, scale))")
replace(i, "ok = little(sr, L_r, rule) and", "ok = little(sr, L_r, rule, scale) and")
cells[i]['source'] += '''

# Rule (i) with the torques rescaled so that the model supports the fly's weight (as for Figure 3).
for area, Fs in (("ellipse", Fz), ("code", Fc)):
    sc = 1 / np.median([np.linalg.norm(F) / MG for F in Fs])
    rs, zs = corrective_signs(area, "b")
    print(f"{area} area, torques x {sc:.2f}, rule (i), O5(b) met: " + "; ".join(
        f"{claim_of[c]} " + ", ".join(f"{k[0]}={v}" for k, v in fig4_verdicts(an4[(c, area, "b")], rs, zs, c, sc).items() if k[1] == "i")
        for c in ("i1", "i2", "b3")))'''
s=json.dumps(nb,indent=1,ensure_ascii=False); open(P,'w').write(s)
print('ok')
EOF
python $TMPDIR/edit2.py && python - <<'E'
import json,ast
nb=json.load(open('entries/ludlow-2026/reproduce_ludlow_2026.ipynb'))
[ast.parse(c['source']) for c in nb['cells'] if c['cell_type']=='code']; print('syntax ok')
E
```

```
ok
syntax ok
```

**Agent calls Bash**

```bash
date -u; python tools/entry.py all entries/ludlow-2026 2>&1 | tail -5; date -u
```

```
Thu Dec 10 15:11:22 UTC 2026
Installed kernelspec registry-ludlow-2026 in executed/ludlow-2026/.venv/share/jupyter/kernels/registry-ludlow-2026
0 error(s)
pass  reproduce_ludlow_2026.ipynb  (1947 s)
Thu Dec 10 15:44:01 UTC 2026
```

**Agent calls Bash**

```bash
python - <<'E'
import json
nb=json.load(open('executed/ludlow-2026/reproduce_ludlow_2026.ipynb'))
def out(c):
    s=''
    for o in c.get('outputs',[]):
        if 'text' in o: s+=''.join(o['text'])
        elif 'data' in o: s+=''.join(o['data'].get('text/plain',''))
    return s
for i,c in enumerate(nb['cells']):
    tags=c.get('metadata',{}).get('tags',[])
    o=out(c)
    if 'claim:fig3de-stroke-amplitude-little-roll-torque' in tags: print(o[o.find('=== ellipse area, torques'):])
    if tags==['claim:fig4cf-i1-unilateral-torques', 'claim:fig4gj-i2-unilateral-torques']: print(o[o.find('ellipse area, torques'):])
    if 'claim:fig2ghi-b3-inhibition' in tags or 'claim:fig2abc-i1-activation' in tags: print('\n'.join(l for l in o.splitlines()[:16] if 'pitch_b' in l or 'roll_b' in l or 'yaw_b' in l or 'measure' in l))
    if c['cell_type']=='code' and c['source'].startswith('print(f"total run'): print(o)
    if 'claim:fig1n-upper-stroke-unchanged-by-inhibition' in tags and 'def inhibition' in c['source']:
        print('\n'.join(l for l in o.splitlines() if 'Expr_213' in l or ', O1' in l))
E
```

```
Exit code 1
Traceback (most recent call last):
  File "<stdin>", line 15, in <module>
AttributeError: 'list' object has no attribute 'startswith'
```

**Agent calls Bash**

```bash
python - <<'E'
import json
nb=json.load(open('executed/ludlow-2026/reproduce_ludlow_2026.ipynb'))
def out(c):
    s=''
    for o in c.get('outputs',[]):
        if 'text' in o: s+=''.join(o['text'])
        elif 'data' in o: s+=''.join(o['data'].get('text/plain',''))
    return s
for i,c in enumerate(nb['cells']):
    tags=c.get('metadata',{}).get('tags',[]); sc=''.join(c['source'])
    o=out(c)
    if 'claim:fig3de-stroke-amplitude-little-roll-torque' in tags: print(o[o.find('=== ellipse area, torques'):])
    if tags==['claim:fig4cf-i1-unilateral-torques', 'claim:fig4gj-i2-unilateral-torques']: print(o[o.find('ellipse area, torques'):])
    if 'claim:fig2ghi-b3-inhibition' in tags or 'claim:fig2abc-i1-activation' in tags: print('\n'.join(l for l in o.splitlines()[:16] if 'pitch_b' in l or 'roll_b' in l or 'yaw_b' in l or 'measure' in l))
    if c['cell_type']=='code' and sc.startswith('print(f"total run'): print(o)
    if 'def inhibition' in sc:
        print('\n'.join(l[:400] for l in o.splitlines() if 'Expr_213' in l or ', O1' in l))
E
```

```
1N upper stroke amplitude change, O1 amp_a:
  [without 08042025/Expr_213] O3(a): i1 n=21 median -35.1 (control -33.0) p=0.902 p_bonf=1 (x5: 1); i2 n=28 median -34.9 (control -33.0) p=0.661 p_bonf=1 (x5: 1); b3 n=11 median -27.0 (control -33.0) p=0.139 p_bonf=0.416 (x5: 0.694) | O3(b) omnibus p=0.727, x4 panels 1
1N upper stroke amplitude change, O1 amp_b:
  [without 08042025/Expr_213] O3(a): i1 n=21 median -41.4 (control -32.6) p=0.374 p_bonf=1 (x5: 1); i2 n=28 median -38.7 (control -32.6) p=0.591 p_bonf=1 (x5: 1); b3 n=11 median -23.5 (control -32.6) p=0.3 p_bonf=0.9 (x5: 1) | O3(b) omnibus p=0.813, x4 panels 1
1O lower stroke amplitude change, O1 amp_a:
  [without 08042025/Expr_213] O3(a): i1 n=21 median 1.5 (control 7.8) p=0.425 p_bonf=1 (x5: 1); i2 n=28 median 1.6 (control 7.8) p=0.696 p_bonf=1 (x5: 1); b3 n=11 median 5.9 (control 7.8) p=0.73 p_bonf=1 (x5: 1) | O3(b) omnibus p=0.837, x4 panels 1
1O lower stroke amplitude change, O1 amp_b:
  [without 08042025/Expr_213] O3(a): i1 n=21 median -3.1 (control 3.2) p=0.0918 p_bonf=0.275 (x5: 0.459); i2 n=28 median -2.5 (control 3.2) p=0.252 p_bonf=0.755 (x5: 1); b3 n=11 median 4.4 (control 3.2) p=0.374 p_bonf=1 (x5: 1) | O3(b) omnibus p=0.389, x4 panels 1
1P upper peak wing pitch change, O1 amp_a:
  [without 08042025/Expr_213] O3(a): i1 n=21 median -4.3 (control -5.1) p=0.5 p_bonf=1 (x5: 1); i2 n=28 median -2.2 (control -5.1) p=0.354 p_bonf=1 (x5: 1); b3 n=11 median -4.8 (control -5.1) p=0.921 p_bonf=1 (x5: 1) | O3(b) omnibus p=0.782, x4 panels 1
1P upper peak wing pitch change, O1 amp_b:
  [without 08042025/Expr_213] O3(a): i1 n=21 median -4.3 (control -5.1) p=0.54 p_bonf=1 (x5: 1); i2 n=28 median -2.2 (control -5.1) p=0.393 p_bonf=1 (x5: 1); b3 n=11 median -4.8 (control -5.1) p=0.882 p_bonf=1 (x5: 1) | O3(b) omnibus p=0.83, x4 panels 1
1Q lower peak wing pitch change, O1 amp_a:
  [without 08042025/Expr_213] O3(a): i1 n=21 median -3.9 (control -12.6) p=0.133 p_bonf=0.399 (x5: 0.665); i2 n=28 median -4.6 (control -12.6
[... 31 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json
nb=json.load(open('entries/ludlow-2026/reproduce_ludlow_2026.ipynb'))
for i,c in enumerate(nb['cells']):
    if c['cell_type']=='markdown' and (c['source'].startswith('**Result') or c['source'].startswith('## Summary') or i in (0,4,13,15,30,47,52)):
        print(f'=== {i}'); print(c['source'])
E
```

```
=== 0
# Reproducing Ludlow et al. (2026) from dandiset 001851

Paper: Ludlow, Dhawan, Whitehead, Teoh, Ehrhardt, Cowan, Dickerson & Cohen (2026), "A multi-muscular,
redundant strategy for free-flight roll stability", eLife, doi:10.7554/elife.112125. The claims
file (`claims/ludlow-2026.yaml`) was written from the eLife reviewed preprint, version 1: main
text, Methods, figure legends and Data availability. No figure was read.

Dataset: DANDI:001851, version 0.260521.0237 (doi:10.48324/dandi.001851/0.260521.0237). The paper
cites the dandiset without a version. This is the only published version, and it is identical in
asset count and size to the draft, so it is the one pinned.

The dataset holds 866 NWB files, one per movie. Each has body pitch, roll and yaw and, per wing,
stroke, deviation and wing pitch angles, sampled at 8000 frames/s from 10 ms before to 40 ms after
LED onset. It holds no centre-of-mass track, no marker of the magnetic pulse, and no b1 or b2 data
(Whitehead et al. 2022) or b3 activation data. Roll perturbation movies are told apart from
free-flight movies by the body roll they show (helper, `movie_table`).

| Claim | Tested here |
|---|---|
[... 127 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,80p questions/README.md; ls questions | grep ludlow; head -40 questions/adams-2017.yaml
```

```
# Questions

`<dandiset>.yaml` holds an attempt's questions to a reader: places where the author or a verifier
believes the claims file misreads the paper (docs/protocol.md, "Author", step 1.6, and "Hand over for
verification"), and the reader's answers ("Reader", step 6), which say whether the claims file was
amended and why. Each question has `claim`, `question`, `passage`, `why` (how the misreading could
change the outcome), and, once answered, `answer` and `answered` (a date). Method details the claims
file lacks are not asked here: the author takes them from the paper, and a detail the paper does not
settle is a question for the paper's authors, recorded in the claim's notes and as a
`methods_unavailable` finding in the attempt. Files from before protocol `pilot-11` also hold
questions about method details, asked under the earlier rule.
# Questions from attempt adams-2017-01 (author revision after verifier round 1, 2026-12-03) about
# the claims file claims/adams-2017.yaml. Each is asked under docs/protocol.md, "Hand over for
# verification", on a point the verifier reported. The attempt applied the criteria as written.
dataset: physionet:tappy
paper: doi:10.1371/journal.pone.0188226
questions:
- claim: fig9-group-b-probabilities
  asked: 2026-12-03
  question: The criterion lets the Welch ANOVA group the Group B subjects by (a) true status or (b)
[... 27 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/ludlow-2026 && python - <<'E'
p='roll.py'; s=open(p).read()
old='''                         pitch_peak=wpitch[sel].max(),'''
new='''                         pitch_peak=wpitch[sel].max(), pitch_min=wpitch[sel].min(),'''
assert old in s; s=s.replace(old,new,1)
old='''    return pd.DataFrame(rows, columns=["start", "end", "amp_a", "amp_b", "pitch_peak",
                                       "pitch_amp", "dev_mean"])'''
new='''    return pd.DataFrame(rows, columns=["start", "end", "amp_a", "amp_b", "pitch_peak", "pitch_min",
                                       "pitch_amp", "dev_mean"])'''
assert old in s; s=s.replace(old,new,1)
old='''        for k in ["amp_a", "amp_b", "pitch_peak", "pitch_amp"]:'''
new='''        for k in ["amp_a", "amp_b", "pitch_peak", "pitch_min", "pitch_amp"]:'''
assert old in s; s=s.replace(old,new,1)
open(p,'w').write(s)
E
cd ../.. && python - <<'E'
import json
P='entries/ludlow-2026/reproduce_ludlow_2026.ipynb'
nb=json.load(open(P)); cells=nb['cells']
i=[k for k,c in enumerate(cells) if 'claim:fig2jk-two-functional-groups' in (c.get('metadata',{}).get('tags') or [])][0]
new=[{"cell_type":"markdown","metadata":{},"id":"c045m","source":"""## Peak wing pitch on the back-to-front sweep (a question to a reader)

O2 reads peak wing pitch as the maximum of the wing pitch angle within the wingbeat. In the files,
with the linked code's stroke convention (cell `finding-stroke-convention`), that maximum (about
164 degrees) falls on the front-to-back sweep, while the paper ties the peak and its decrease to
the back-to-front sweep (Results, Detailed wing kinematics, paragraph 2). On that sweep the angle
is below 90 degrees, and its extreme there is the wingbeat's minimum. This cell repeats the tests
that use peak wing pitch with 180 degrees minus the minimum, the peak on the back-to-front sweep if
the paper's angle is the files' angle mirrored about 90 degrees. The claims file fixes O2, so the
outcomes rest on the maximum; this is shown for the question in `questions/ludlow-2026.yaml`."""},
{"cell_type":"code","execution_count":None,"metadata":{"tags":["pitch-back-to-front"]},"outputs":[],"id":"c045n","source":"""rows = []
for _, r in df[df.perturbation & (df.group == "control")].iterrows():
    c = roll.roll_correction(movies[r.idx], "amp_a")
    if c is not None:
        rows.append(dict(upper=-(c["cor_upper"].pitch_min - c["pre_upper"].pitch_min),
                         lower=-(c["cor_lower"].pitch_min - c["pre_lower"].pitch_min)))
bf = pd.DataFrame(rows)
print(f"fig1lm, control roll perturbations (n = {len(bf)}): change in 180 - min(wing pitch), upper wing mean {bf.upper.mean():+.1f}"
      f" (median {bf.upper.median():+.1f}, decrease in {(bf.upper < 0).sum()}, Wilcoxon p = {wilcoxon(bf.upper).pvalue:.2g});"
      f" lower wing mean {bf.lower.mean():+.1f} (p = {wilcoxon(bf.lower).pvalue:.2g})")
for g, eff in (("i1", "CsChrimson"), ("i2", "CsChrimson"), ("b3", "GtACR1")):
    x = -fig2_values(g, eff, "pitch_min")
    c = -fig2_values("control", "CsChrimson" if eff == "CsChrimson" else "GtACR1", "pitch_min")
    a = roll.kw_against_control({"g": x, "c": c}, "c", n_comparisons=3).iloc[0]
    print(f"Figure 2, {g} {'activation' if eff == 'CsChrimson' else 'inhibition'}: change in 180 - min(wing pitch), median {np.nanmedian(x):+.2f}"
          f" against control {np.nanmedian(c):+.2f}, p_bonf = {a.p_bonf:.3g}")"""}]
cells[i+2:i+2]=new
assert cells[i+1]['source'].startswith('**Result')
open(P,'w').write(json.dumps(nb,indent=1,ensure_ascii=False))
E
grep -n "pitch_peak\", \"pitch_amp\")" entries/ludlow-2026/reproduce_ludlow_2026.ipynb | head
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
python - <<'E'
import json
nb=json.load(open('entries/ludlow-2026/reproduce_ludlow_2026.ipynb'))
print([c['source'] for c in nb['cells'] if 'finding-i2-activation-filed-as-control' in (c.get('metadata',{}).get('tags') or [])][0])
E
```

```
# Free-flight measures for every free-flight movie (used by this finding and by the Figure 2 claims).
ff_rows = []
for _, r in df[~df.perturbation].iterrows():
    c = roll.free_flight_changes(movies[r.idx])
    if c is not None:
        c.update(idx=r.idx, group=r.group, effector=r.effector, experiment=r.experiment, dup=r.n_copies > 1)
        ff_rows.append(c)
ff = pd.DataFrame(ff_rows)
for k in ["amp_a", "amp_b", "pitch_peak", "pitch_amp"]:
    ff[k] = (ff[k + "_L"] + ff[k + "_R"]) / 2
print("free-flight movies:", int((~df.perturbation).sum()), "| with the pre-stim and stim wingbeats measurable:", len(ff))
print("complete pre-stim wingbeats per wing found before onset:", ff.n_pre_L.value_counts().sort_index().to_dict())
# The 47 movies filed under both SS37246 > CsChrimson (i2 activation) and the CsChrimson control:
cs = ff[ff.effector == "CsChrimson"]
print("\nchange in stroke amplitude (O1a, degrees), CsChrimson movies by experiment:")
print(cs.groupby(["group", "experiment"]).amp_a.agg(["size", "median"]).round(1).to_string())
```

**Agent calls Bash**

```bash
python - <<'E'
import json
P='entries/ludlow-2026/reproduce_ludlow_2026.ipynb'
nb=json.load(open(P))
for c in nb['cells']:
    if 'finding-i2-activation-filed-as-control' in (c.get('metadata',{}).get('tags') or []):
        old='for k in ["amp_a", "amp_b", "pitch_peak", "pitch_amp"]:\n    ff[k]'
        assert old in c['source']; c['source']=c['source'].replace(old,'for k in ["amp_a", "amp_b", "pitch_peak", "pitch_min", "pitch_amp"]:\n    ff[k]')
import ast; [ast.parse(c['source']) for c in nb['cells'] if c['cell_type']=='code']
open(P,'w').write(json.dumps(nb,indent=1,ensure_ascii=False))
E
date -u
```

```
Thu Dec 10 15:45:04 UTC 2026
```

**Agent**

Updating the notebook's text cells to the new numbers before the final run:

**Agent calls Bash**

```bash
python - <<'E'
import json
P='entries/ludlow-2026/reproduce_ludlow_2026.ipynb'
nb=json.load(open(P)); cells=nb['cells']
def rep(prefix, old, new):
    r=[c for c in cells if c['cell_type']=='markdown' and c['source'].startswith(prefix)]; assert len(r)==1,prefix
    assert old in r[0]['source'],(prefix,old); r[0]['source']=r[0]['source'].replace(old,new,1)
rep("# Reproducing", """free-flight movies by the body roll they show (helper, `movie_table`).""",
"""free-flight movies by the body roll they show (helper, `movie_table`). Beside each file is an MP4
of the three camera views, 1810 to 2311 frames (226 to 289 ms at 8000 frames/s); the files give it a
rate of 30 frames/s and a start of 0 s, so its frames are not tied to LED onset.""")
rep("Checks of the description", """(Figure 1) and t = -20 to 50 ms (Figures 3 and 4). The cells below show each problem found.""",
"""(Figure 1) and t = -20 to 50 ms (Figures 3 and 4). The linked code puts the back flip at the
largest |stroke|, which the attempt follows; with it, the wing pitch maximum falls on the
front-to-back sweep, while the paper ties the peak wing pitch to the back-to-front sweep (cell
`finding-stroke-convention`). The cells below show each problem found.""")
rep("**Result: the upper wing's stroke amplitude decreases", """which the criterion calls partially reproduced.**""",
"""which the criterion calls partially reproduced. The shortened window does not hide a lower-wing
increase: at each of the three wingbeats from 22 to 40 ms the mean change is +6.6 to +8.5 degrees,
with Wilcoxon p 0.10 to 0.21.**""")
rep("**Result: the fits give", """in either model
variant (smallest corrected p 0.31). b1 and b2 are not in the dataset: partially reproduced.**""",
"""in either model
variant (smallest corrected p 0.31). With the files' roll negated, K_p is positive in 0.93 to 1.00
of the fits per group and K_i in 0.77 to 0.87. b1 and b2 are not in the dataset: partially
reproduced.**""")
rep("**Result: under every control reading, i1 activation", """body pitch falls significantly (-7.7 degrees from onset to 40 ms against
+0.9 for control)""", """body pitch falls significantly (-7.5 degrees from onset to 40 ms against
+0.9 for control, the 55 movies whose file reaches 40 ms)""")
rep("**Result: b3 inhibition", """Body pitch rises significantly from onset to 40 ms (corrected p 0.028 and 0.0001),
not in the stim-period reading (corrected p 1.0).""", """Body pitch rises significantly from onset to 40 ms (mean +4.6 against +2.3 for the GtACR1
control and +0.9 for the CsChrimson control, corrected p 0.024 and 0.0001, and 0.040 and 0.0002
with Bonferroni over the five comparisons of panel 2J), not in the stim-period reading (corrected
p 1.0).""")
rep("**Result: the model gives half", """fig3s2 holds there, not under rule ii or on most movies.**""",
"""fig3s2 holds there, not under rule ii or on most movies. Rule (i) is an absolute threshold: with
the torques rescaled so that the model carries the fly's weight (x 1.99), fig3s2 fails under rule
(i) at every reading, and it then holds only with the code's area under contrast reading c and rule
ii, which does not depend on the scale. The other three verdicts do not change with the scale.**""")
rep("**Result: for i1 activation", """For
fig4kp the ratio is in range on single movies (medians 1.9 to 4.0) and on the average only for roll
torque at x = 1 (4.30), where the b3 pattern also holds under rule i; b1 and b2 are not in the
dataset.**""", """For
fig4kp the ratio is in range on the average wingbeats only for roll torque at x = 1 (4.30), where
the b3 pattern also holds under rule i, also with the torques scaled to carry the weight. On single
movies the medians of the per-movie magnitudes give ratios of 1.9 to 4.0, but read by the majority
only 0.24 to 0.37 of the pairs of one i1 or i2 movie and one b3 movie are in range. b1 and b2 are
not in the dataset.**""")
rep("## Summary", """wingbeats, not a hand-picked one.""", """wingbeats, not a hand-picked one. Two outcomes rest on one reading each: fig3s2 on the
absolute 5e-10 N m threshold applied to a model that carries half the fly's weight (it fails when
the model is scaled to carry the weight, except with the code's area under contrast reading c and
rule ii), and fig4kp on roll torque at contrast reading c on the average wingbeats.""")
rep("## Summary", """a constant that does not show the stimulus; several counts differ from the paper's.""",
"""a constant that does not show the stimulus; several counts differ from the paper's; the
kinematics cover 50 ms of videos that last 226 to 289 ms; the stroke and wing pitch conventions are
undocumented, and with the code's the wing pitch maximum falls on the sweep opposite to the one the
paper names.""")
open(P,'w').write(json.dumps(nb,indent=1,ensure_ascii=False))
print('ok')
E
```

```
ok
```

**Agent calls Bash**

```bash
sed -i 's/  runtime_minutes: 12/  runtime_minutes: 33/' entries/ludlow-2026/entry.yaml && python - <<'E'
p='entries/ludlow-2026/roll.py'; s=open(p).read()
old='''Files are streamed from the archive at the pinned version; nothing is
written to disk.'''
new='''Files are streamed from the archive at the pinned version; nothing is
written to disk. The MP4 videos beside the files are not read, only their headers (`mp4_header`).'''
assert old in s; open(p,'w').write(s.replace(old,new,1))
E
date -u; python tools/entry.py all entries/ludlow-2026 2>&1 | tail -3; date -u
```

```
Thu Dec 10 15:45:32 UTC 2026
Installed kernelspec registry-ludlow-2026 in executed/ludlow-2026/.venv/share/jupyter/kernels/registry-ludlow-2026
0 error(s)
pass  reproduce_ludlow_2026.ipynb  (890 s)
Thu Dec 10 16:00:33 UTC 2026
```

**Agent calls Bash**

```bash
python - <<'E'
import json
nb=json.load(open('executed/ludlow-2026/reproduce_ludlow_2026.ipynb'))
def out(c):
    s=''
    for o in c.get('outputs',[]):
        if 'text' in o: s+=''.join(o['text'])
        elif 'data' in o: s+=''.join(o['data'].get('text/plain',''))
        elif o.get('output_type')=='error': s+='ERR'
    return s
for c in nb['cells']:
    t=c.get('metadata',{}).get('tags') or []
    if 'pitch-back-to-front' in t: print(out(c))
    if 'claim:fig1lm-wing-pitch-changes' in t: print(out(c)[:600])
    if 'claim:fig2abc-i1-activation' in t: print(out(c)[:900])
E
git status --short
```

```
peak corrective wingbeat chosen under O1 amp_a: n = 16
  upper peak wing pitch change: mean -9.0, median -5.1, range -46.6 to 11.9 deg; Wilcoxon p = 0.044; 95% CI -16.7 to -2.2 (upper bound over five seeds -2.21 to -2.00); decreases in 10 of 16 movies
  lower wing pitch amplitude change: mean -15.6, median -16.1 deg; Wilcoxon p = 0.00021
peak corrective wingbeat chosen under O1 amp_b: n = 16
  upper peak wing pitch change: mean -8.9, median -5.1, range -46.6 to 11.9 deg; Wilcoxon p = 0.044; 95% CI -16.7 to -2.1 (upper bound over five seeds -2.07 to -1.84); decreases in 10 of 16 movies
  lower 
i1 activation against CsChrimson control, reading B:
       measure o4   n     mean   median  control_n  control_mean  control_median      p  p_bonf  p_bonf5
         amp_a  a  58 -28.5564 -29.7969        222       -1.8998         -1.3818 0.0000  0.0000   0.0000
         amp_a  b 116 -28.5564 -29.3293        444       -1.8998         -1.2005 0.0000  0.0000   0.0000
         amp_b  a  58 -29.9715 -31.0826        222       -1.9696         -1.7592 0.0000  0.0000   0.0000
         amp_b  b 116 -29.9715 -30.3223        444       -1.9696         -2.0705 0.0000  0.0000   0.0000
    pitch_peak  a  58  -9.1803  -5.8562        222       -0.8570         -0.3972 0.0000  0.0000   0.0000
    pitch_peak  b 116  -9.1803  -5.1088        444       -0.8570         -0.5450 0.0000  0.0000   0.0000
     pitch_amp  a  58  -9.1346  -5.4955        222       -0.6208         -0.2780 0.0000  0.0000   0.0000
     pi
fig1lm, control roll perturbations (n = 16): change in 180 - min(wing pitch), upper wing mean +2.2 (median +2.1, decrease in 4, Wilcoxon p = 0.18); lower wing mean -6.6 (p = 0.0063)
Figure 2, i1 activation: change in 180 - min(wing pitch), median -0.27 against control -0.05, p_bonf = 1
Figure 2, i2 activation: change in 180 - min(wing pitch), median +2.28 against control -0.05, p_bonf = 0.000952
Figure 2, b3 inhibition: change in 180 - min(wing pitch), median -0.08 against control +0.04, p_bon
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json
P='entries/ludlow-2026/reproduce_ludlow_2026.ipynb'
nb=json.load(open(P)); cells=nb['cells']
i=[k for k,c in enumerate(cells) if c.get('id')=='c045m'][0]
c=cells[i]
c['source']=c['source'].replace("## Peak wing pitch on the back-to-front sweep (a question to a reader)","## Peak wing pitch on the back-to-front sweep: a check of O2")
old="""the back-to-front sweep (Results, Detailed wing kinematics, paragraph 2). On that sweep the angle
is below 90 degrees, and its extreme there is the wingbeat's minimum. This cell repeats the tests
that use peak wing pitch with 180 degrees minus the minimum, the peak on the back-to-front sweep if
the paper's angle is the files' angle mirrored about 90 degrees. The claims file fixes O2, so the
outcomes rest on the maximum; this is shown for the question in `questions/ludlow-2026.yaml`."""
new="""the back-to-front sweep (Results, Detailed wing kinematics, paragraph 2). On that sweep the angle
is below 90 degrees, and its extreme there is the wingbeat's minimum. This cell repeats the tests
that use peak wing pitch with 180 degrees minus the minimum, the peak on the back-to-front sweep if
the paper's angle is the files' angle mirrored about 90 degrees. The claims file fixes O2, so the
outcomes rest on the maximum; this checks whether the paper's wording points to the other reading."""
assert old in c['source']; c['source']=c['source'].replace(old,new)
cells.insert(i+2, {"cell_type":"markdown","metadata":{},"id":"c045o","source":"""**Result: with 180 degrees minus the minimum, the upper wing's change during roll correction is
+2.2 degrees (a decrease in 4 of 16 movies, Wilcoxon p = 0.18) and i1 activation changes nothing
(corrected p 1), the opposite of the paper's findings; with the maximum (O2) both match it. The
data support O2's reading. The paper's placing of the peak on the back-to-front sweep is the
opposite of what the code's stroke convention gives.**"""})
open(P,'w').write(json.dumps(nb,indent=1,ensure_ascii=False))
E
date -u; python tools/entry.py all entries/ludlow-2026 2>&1 | tail -2; date -u
```

```
Thu Dec 10 16:00:53 UTC 2026
0 error(s)
pass  reproduce_ludlow_2026.ipynb  (887 s)
Thu Dec 10 16:15:51 UTC 2026
```

**Agent**

Run passed. Now the record: checking the schema for `verifications`.

**Agent calls Bash**

```bash
python - <<'E'
import json
s=json.load(open('schemas/attempt.schema.json'))
def find(o,path=''):
    if isinstance(o,dict):
        for k,v in o.items():
            if k=='verifications': print(path, json.dumps(v,indent=1)[:4000])
            find(v,path+'/'+k)
    elif isinstance(o,list):
        for x in o: find(x,path)
find(s)
E
grep -l "verifications:" attempts/*.yaml | head -3
```

```
/properties {
 "type": "array",
 "items": {
  "type": "object",
  "additionalProperties": false,
  "required": [
   "date",
   "kind",
   "by",
   "results"
  ],
  "properties": {
   "date": {
    "type": "string",
    "format": "date"
   },
   "kind": {
    "enum": [
     "agent",
     "person",
[... 92 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -A30 "^verifications:" attempts/allen-2026-01.yaml | head -45
```

```
606:verifications:
607-- date: '2026-11-25'
608-  kind: agent
609-  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
610-  reviewed: The first executed notebook with the conclusion cells and the summary removed, the helper module
611-    and the claims file, with the paper's full text. The verifier checked the Dryad file list for the blocked
612-    claims and tested the statistics helpers (dunnett_t3, welch_anova) against independent checks. It had no
613-    attempt record and took the claims from the claims file. Its report is transcripts/allen-2026/verifier-1-report.md.
614-  results:
615-  - claim: fig1b-metabolic-rate
616-    agrees: true
617-    outcome: reproduced
618-    reason: Means 16.88, 18.93 and 23.88, and +41.5%, are all within tolerance. ANOVA p = 0.0375; Tukey control
619-      vs chronic p = 0.030, the acute-OA pairs 0.64 and 0.17. The deposit has 26 squid, while the paper's ANOVA
620-      has df 26 (29 squid), so F differs (3.80 vs 4.47).
621-    response: No change.
622-  - claim: fig1c-ammonia-excretion
623-    agrees: true
624-    outcome: reproduced
625-    reason: F(2,18) = 6.382 and p = 0.008038 match exactly. Tukey p 0.52, 0.009, 0.038. Reductions 51.8% and
[... 11 more lines not kept]
```

**Agent**

Before writing the record, checking the fig2s1 and fig2abc criteria, since with Bonferroni over 5 one O1b reading of fig2s1 rises to p_bonf 0.077:

**Agent calls Bash**

```bash
python - <<'E'
import yaml
c=yaml.safe_load(open('claims/ludlow-2026.yaml'))
for cl in c['claims']:
    if cl['id'] in ('fig2s1-no-effect-other-manipulations','fig2abc-i1-activation','fig2def-i2-activation','fig1lm-wing-pitch-changes'):
        print(cl['id'],'\n',cl['criterion'],'\n')
E
```

```
fig1lm-wing-pitch-changes 
 As fig1ij-stroke-amplitude-asymmetry, with peak and amplitude of wing pitch by O2. "Generally conserved" is read as a decrease in the upper-wing peak in more than half of the movies. Reproduced when, under a reading of the test, the upper-wing peak decrease is significant and present in more than half of the movies, and the mean change of lower-wing pitch amplitude is negative. Partially reproduced when only the upper-wing result holds. 

fig2abc-i1-activation 
 Changes in stroke amplitude (O1), peak wing pitch and wing pitch amplitude (O2) per movie as O4 defines them, i1 activation against the CsChrimson control by the Kruskal-Wallis test with Bonferroni correction (O3, either reading, alpha 0.05). Body angles per movie. The paper plots averages with bootstrapped confidence intervals (Figure 2A) and names no time point, so (a) the change from LED onset to t = 45 ms (the last time every selected movie is in view, Methods, Flight data selection) and (b) the mean over the stim period minus the mean over the pre-stim period (Methods, Free-flight optogenetic experiments) are both run. They are tested against control by the same Kruskal-Wallis test, as the Figure 2 legend says all its statistics are. Reproduced when stroke amplitude and peak wing pitch decrease significantly against control, the mean change in wing pitch amplitude is negative, body pitch falls significantly against control, and the mean roll and yaw changes are each smaller in magnitude than the mean pitch change. Partially reproduced when the stroke amplitude result holds and one other part fails. 

fig2def-i2-activation 
 As fig2abc-i1-activation, for i2 activation; the roll and yaw comparison is not part of this claim. 

fig2s1-no-effect-other-manipulations 
 A claim of absence, judged on the Kruskal-Wallis test with Bonferroni correction (alpha 0.05) for change in stroke amplitude and in peak wing pitch (O1, O2, O4), O3 readings as in fig1n-upper-stroke-unchanged-by-inhib
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json
nb=json.load(open('entries/ludlow-2026/reproduce_ludlow_2026.ipynb'))
print([c['source'] for c in nb['cells'] if 'claim:fig2s1-no-effect-other-manipulations' in (c.get('metadata',{}).get('tags') or [])][0])
E
```

```
for g in ("i1", "i2"):
    t = compare(g, "GtACR1", "GtACR1", ["amp_a", "amp_b", "pitch_peak", "pitch_b_end", "pitch_b_period"])
    print(f"{g} inhibition against the GtACR1 control:")
    print(t.round(4).to_string(index=False))
vals = {g: fig2_values(g, "GtACR1", "amp_a") for g in ("control", "i1", "i2")}
p, pb = roll.kw_omnibus(vals, n_panels=2)
print(f"\nomnibus (O3b) over control, i1 and i2 inhibition, stroke amplitude O1a: p = {p:.3g}, x2 panels {pb:.3g}")
vals = {g: fig2_values(g, "GtACR1", "pitch_peak") for g in ("control", "i1", "i2")}
p, pb = roll.kw_omnibus(vals, n_panels=2)
print(f"omnibus (O3b), peak wing pitch: p = {p:.3g}, x2 panels {pb:.3g}")
```

**Agent calls Bash**

```bash
python - <<'E'
import json
P='entries/ludlow-2026/reproduce_ludlow_2026.ipynb'
nb=json.load(open(P))
c=[c for c in nb['cells'] if 'claim:fig2s1-no-effect-other-manipulations' in (c.get('metadata',{}).get('tags') or [])][0]
i=c['source'].index('vals = {g: fig2_values(g, "GtACR1", "amp_a")')
c['source']=c['source'][:i]+'''print("\\nomnibus (O3b) over control, i1 and i2 inhibition, Bonferroni over the supplement's two statistics panels:")
for meas in ("amp_a", "amp_b", "pitch_peak", "pitch_b_end", "pitch_b_period"):
    for o4 in (("a", "b") if meas in ("amp_a", "amp_b", "pitch_peak") else ("a",)):
        vals = {g: fig2_values(g, "GtACR1", meas, o4) for g in ("control", "i1", "i2")}
        p, pb = roll.kw_omnibus(vals, n_panels=2)
        print(f"  {meas} O4({o4}): p = {p:.3g}, x2 panels {pb:.3g}")'''
open(P,'w').write(json.dumps(nb,indent=1,ensure_ascii=False))
E
date -u; python tools/entry.py all entries/ludlow-2026 2>&1 | tail -2; date -u
```

```
Thu Dec 10 16:16:23 UTC 2026
0 error(s)
pass  reproduce_ludlow_2026.ipynb  (893 s)
Thu Dec 10 16:31:27 UTC 2026
```

**Agent calls Bash**

```bash
python - <<'E'
import json
nb=json.load(open('executed/ludlow-2026/reproduce_ludlow_2026.ipynb'))
def out(c):
    return ''.join(''.join(o.get('text','')) for o in c.get('outputs',[]))
for c in nb['cells']:
    t=c.get('metadata',{}).get('tags') or []
    if 'claim:fig2s1-no-effect-other-manipulations' in t: print(out(c)[-700:])
    if 'pitch-back-to-front' in t: print(out(c))
E
```

```
0.0477 0.9621  1.0000   1.0000
   pitch_b_end  a 32  1.0098  1.0678        140        2.3408          2.3216 0.2166  0.6499   1.0000
pitch_b_period  a 33  0.9100  0.6475        141        1.3708          1.3283 0.6575  1.0000   1.0000

omnibus (O3b) over control, i1 and i2 inhibition, Bonferroni over the supplement's two statistics panels:
  amp_a O4(a): p = 0.0185, x2 panels 0.037
  amp_a O4(b): p = 0.00799, x2 panels 0.016
  amp_b O4(a): p = 0.0465, x2 panels 0.093
  amp_b O4(b): p = 0.0314, x2 panels 0.0629
  pitch_peak O4(a): p = 0.997, x2 panels 1
  pitch_peak O4(b): p = 0.813, x2 panels 1
  pitch_b_end O4(a): p = 0.377, x2 panels 0.753
  pitch_b_period O4(a): p = 0.694, x2 panels 1

fig1lm, control roll perturbations (n = 16): change in 180 - min(wing pitch), upper wing mean +2.2 (median +2.1, decrease in 4, Wilcoxon p = 0.18); lower wing mean -6.6 (p = 0.0063)
Figure 2, i1 activation: change in 180 - min(wing pitch), median -0.27 against control -0.05, p_bonf = 1
Figure 2, i2 activation: change in 180 - min(wing pitch), median +2.28 against control -0.05, p_bonf = 0.000952
Figure 2, b3 inhibition: change in 180 - min(wing pitch), median -0.08 against control +0.04, p_bonf = 0.68
```

**Agent calls Bash**

```bash
python - <<'E'
import json
P='entries/ludlow-2026/reproduce_ludlow_2026.ipynb'
nb=json.load(open(P)); cells=nb['cells']
def rep(prefix, old, new):
    r=[c for c in cells if c['cell_type']=='markdown' and c['source'].startswith(prefix)]; assert len(r)==1,prefix
    assert old in r[0]['source'],(prefix,old); r[0]['source']=r[0]['source'].replace(old,new,1)
rep("**Result: i1 inhibition changes nothing", """and the omnibus test over the supplement's groups in the dataset is
significant (corrected p 0.037). A difference is found under every reading: not reproduced. There
are no b3 activation files.**""", """and the omnibus test over the supplement's groups in the dataset is
significant with the max-minus-min amplitude (O1a, corrected p 0.037 and 0.016), not with the code's
amplitude (O1b, corrected p 0.093 and 0.063). The criterion calls the claim not reproduced only when
a difference is found under every reading, and here one reading (O3b with O1b) finds none, so the
outcome rests on the reading. The absence holds for i1 inhibition under every reading and fails for
i2 inhibition under seven of the eight stroke amplitude readings; there are no b3 activation files.
Partially reproduced.**""")
rep("## Summary", "| fig2s1-no-effect-other-manipulations | not reproduced (i2 inhibition raises stroke amplitude) |",
"| fig2s1-no-effect-other-manipulations | partially reproduced (i1 holds; i2 inhibition raises stroke amplitude under 7 of 8 readings; no b3 activation) |")
open(P,'w').write(json.dumps(nb,indent=1,ensure_ascii=False))
E
cat entries/ludlow-2026/README.md
```

```
# Ludlow et al. (2026) from dandiset 001851

Tests the findings of [Ludlow et al. (2026)](https://doi.org/10.7554/elife.112125) that can be
tested on [DANDI:001851](https://dandiarchive.org/dandiset/001851/0.260521.0237). The dandiset holds
the body and wing kinematics of 866 free-flight movies of *Drosophila*, some with magnetic roll
perturbations, with the i1, i2 or b3 wing steering motor neurons activated (CsChrimson) or
inhibited (GtACR1).

| Claim | Outcome |
|---|---|
| Upper wing stroke amplitude falls, lower rises, during roll correction (Fig 1I-J) | Partially reproduced |
| Upper wing peak pitch and lower wing pitch amplitude fall (Fig 1L-M) | Reproduced |
| Inhibiting single motor neurons leaves the stroke and pitch changes unchanged (Fig 1N, 1O, 1P-Q) | Partially reproduced (three claims) |
| Roll controller gains unchanged by inhibition (Fig 1 supplement 2) | Partially reproduced |
| i1 activation pitches flies down and shortens the stroke (Fig 2A-C) | Reproduced |
| i2 activation gives similar results (Fig 2D-F) | Partially reproduced |
| b3 inhibition lengthens the stroke and pitches flies up (Fig 2G-I) | Reproduced |
| i1, i2 inhibition and b3 activation have no effect (Fig 2 supplement 1) | Not reproduced |
| Two functional groups of muscles (Fig 2J-K) | Partially reproduced |
| Quasi-steady roll torque: stroke amplitude adds little, upper wing pitch dominates (Fig 3D-F) | Reproduced (two claims) |
[... 30 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
p='entries/ludlow-2026/README.md'; s=open(p).read()
reps=[("| i1, i2 inhibition and b3 activation have no effect (Fig 2 supplement 1) | Not reproduced |",
"| i1, i2 inhibition and b3 activation have no effect (Fig 2 supplement 1) | Partially reproduced (i1 only; no b3 activation data) |"),
("""-10 to 40 ms around LED onset; the optogenetic series is a constant;""","""-10 to 40 ms around LED onset, though the videos beside them last 226 to 289 ms; the stroke and
wing pitch conventions are undocumented, and with the code's the wing pitch maximum falls on the
sweep opposite to the one the paper names; the optogenetic series is a constant;"""),
("""duplicate
recordings; group counts against the paper's legends.""","""duplicate
recordings; group counts against the paper's legends; frame counts of the videos from their
headers.

Two outcomes rest on one reading each: Figure 3 supplement 2 on the absolute 5e-10 N m threshold
applied to a quasi-steady model that carries half the fly's weight, and Figure 4K-P on roll torque
at one contrast reading of the average wingbeats."""),
("""It takes about eleven minutes, seven of them
  streaming the files.""","""It takes 15 to 33 minutes, most of it
  streaming the files."""),
]
for a,b in reps:
    assert a in s,a; s=s.replace(a,b)
open(p,'w').write(s)
E
date -u; python tools/entry.py all entries/ludlow-2026 2>&1 | tail -2; date -u
```

```
Thu Dec 10 16:31:57 UTC 2026
0 error(s)
pass  reproduce_ludlow_2026.ipynb  (886 s)
Thu Dec 10 16:46:55 UTC 2026
```

**Agent**

Run passed. Now writing the attempt record: outcome notes, the fig2s1 change, the findings, and the round-1 verification.

**Agent calls Bash**

```bash
cat > $TMPDIR/rec.py <<'EOF'
p='attempts/ludlow-2026-01.yaml'; s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
# fig1ij
rep("""    the same movies here. Only the upper-wing part holds, which the criterion calls partial.""",
"""    the same movies here. Only the upper-wing part holds, which the criterion calls partial. The
    window ending at 40 ms does not hide a lower-wing increase: at each of the three lower-wing
    wingbeats starting from 22 to 40 ms the mean change is +6.6 to +8.5 degrees (n = 16, Wilcoxon p
    0.10 to 0.21).""")
# fig1lm
rep("""    chosen under O1b (-8.9, p = 0.044, 10 of 16; -15.8).""",
"""    chosen under O1b (-8.9, p = 0.044, 10 of 16; -15.8). The paper ties the peak to the
    back-to-front sweep, which with the code's stroke convention holds the wingbeat's minimum; with
    180 degrees minus the minimum as the peak, the upper-wing change is +2.2 degrees (decrease in 4
    of 16, p = 0.18), against the paper's finding. The outcome rests on O2's maximum, which the claims
    file fixes (cell pitch-back-to-front).""")
# fig1n
rep("""    tested on data of its own.
  deviations:
  - b1 and b2 (Kir2.1""", """    tested on data of its own. Leaving out the one movie of 08042025/Expr_213, counted as a
    perturbation movie by assumption, changes nothing here or in fig1o and fig1pq (smallest
    corrected p 0.28).
  deviations:
  - b1 and b2 (Kir2.1""")
# figs1-2
rep("""    offset) the smallest corrected p is 0.31. b1 and b2 missing, so partially reproduced.""",
"""    offset) the smallest corrected p is 0.31. With the files' roll negated, K_p is positive in 0.93
    to 1.00 of the fits per group and K_i in 0.77 to 0.87 (0.88 to 1.00 and 0.79 to 0.88 with rho as
    is). b1 and b2 missing, so partially reproduced.""")
# fig2abc
rep("""pitch -5.9 against -0.4 (p below 1e-4); mean wing pitch amplitude change -9.1. Body pitch from
    onset to 40 ms mean -7.7 against +0.9 degrees (corrected p below 1e-4), stim minus pre-stim
    -2.2 against 1.1 (corrected p 0.0033). Mean roll changes 3.3 and 0.35, yaw 0.30 and 0.62,
    smaller than the pitch changes (7.7 and 2.2).""",
"""pitch -5.9 against -0.4 (p below 1e-4); mean wing pitch amplitude change -9.1. Body pitch from
    onset to 40 ms, in the 55 movies whose file reaches 40 ms, mean -7.5 against +0.9 degrees
    (corrected p below 1e-4), stim minus pre-stim -2.2 against 1.1 (corrected p 0.0033). Mean roll
    changes 4.6 (onset to 40 ms) and 0.35 (by period), yaw -0.33 and 0.62, smaller in magnitude than
    the pitch changes (7.5 and 2.2). With Bonferroni over the five comparisons of panels 2J and 2K
    every test of the criterion stays significant (largest corrected p 0.0069).""")
rep("""  - The body-angle end point is 40 ms, where the files end, not 45 ms.
""", """  - The body-angle end point is 40 ms, where the files end, not 45 ms; the 73 files that end
    earlier have no value for that reading.
  - Bonferroni over the three groups the dataset holds; the five comparisons of panels 2J and 2K are
    shown as a variant.
""")
# fig2def
rep("""    pitch does not fall significantly against control, from onset to 40 ms (mean -1.1 against +0.9,
    corrected p 0.32) or by period (corrected p 1.0).""",
"""    pitch does not fall significantly against control, from onset to 40 ms (mean -1.2 against +0.9,
    corrected p 0.28) or by period (corrected p 1.0). With Bonferroni over five, peak wing pitch stays
    significant with the two wings entered (0.0025 under B) and not with wings averaged (0.051).""")
# fig2ghi
rep("""- claim: fig2ghi-b3-inhibition
  outcome: reproduced
""", """- claim: fig2ghi-b3-inhibition
  outcome: reproduced
  assumed: true
""")
rep("""    (GtACR1 control, 141 movies) and -1.4 degrees (CsChrimson control), corrected p below 1e-4 for
    both. Body pitch from onset to 40 ms mean +4.5 against +2.3 (GtACR1, corrected p 0.028) and
    +0.9 (CsChrimson, corrected p 0.0001); stim minus pre-stim not significant (corrected p 1.0
    for both). Median peak wing pitch change +0.47 degrees against -5.86 for i1 activation. The
    criterion holds under the first time reading and both controls; under the second time reading
    the body pitch part fails.""",
"""    (GtACR1 control, 141 movies) and -1.4 degrees (CsChrimson control), corrected p below 1e-4 for
    both. Body pitch from onset to 40 ms, in the 134 movies whose file reaches 40 ms, mean +4.6
    against +2.3 (GtACR1, corrected p 0.024, 0.040 with Bonferroni over five) and +0.9 (CsChrimson,
    corrected p 0.0001); stim minus pre-stim not significant (corrected p 1.0 for both). Median peak
    wing pitch change +0.47 degrees against -5.86 for i1 activation. The criterion holds under the
    first time reading and both controls; under the second time reading, the Methods' stim and
    pre-stim periods, the body pitch part fails. The outcome rests on the time reading, which the
    paper leaves open, and the GtACR1 control also pitches up (+2.3 degrees).""")
# fig2s1
rep("""- claim: fig2s1-no-effect-other-manipulations
  outcome: not_reproduced
""", """- claim: fig2s1-no-effect-other-manipulations
  outcome: partially_reproduced
  assumed: true
""")
rep("""    averaged), 0.014 (two wings), 0.046 and 0.032 (O1b); the omnibus test over control, i1 and i2
    inhibition gives p = 0.019, corrected over two panels 0.037. Peak wing pitch and body pitch do
    not differ. A difference is found under every reading, so the absence is not reproduced. There
    are no b3 activation files, so its part of the claim is not tested.""",
"""    averaged), 0.014 (two wings), 0.046 and 0.032 (O1b); the omnibus test over control, i1 and i2
    inhibition gives corrected p (two panels) 0.037 and 0.016 with O1a, and 0.093 and 0.063 with
    O1b. Peak wing pitch and body pitch do not differ. The criterion calls the claim not reproduced
    only when a difference is found under every reading; under O3(b) with O1b none is found, so the
    outcome rests on the reading. The absence holds for i1 inhibition under every reading and fails
    for i2 inhibition under seven of the eight stroke amplitude readings; there are no b3 activation
    files, so that part is not tested. Partially reproduced. The first round recorded not_reproduced,
    before the O1b omnibus test was run.""")
# fig3s2
rep("""- claim: fig3s2-other-variables-small-torque
  outcome: reproduced
""", """- claim: fig3s2-other-variables-small-torque
  outcome: reproduced
  assumed: true
""")
rep("""    With the code's area it holds on the average only under contrast reading c and rule ii. The
    outcome rests on O5b with rule i.""",
"""    With the code's area it holds on the average only under contrast reading c and rule ii. Rule i
    is an absolute threshold and the ellipse model carries 0.50 of the fly's weight; with the torques
    scaled by 1.99 so that it carries the weight, the condition fails under rule i at every reading,
    on the average and on every movie but at most 0.06 of them. It then holds only with the code's
    area under contrast reading c and rule ii, which does not depend on the scale and is the claims
    file's own assumption. The outcome rests on O5b with rule i at the model's own scale, or on rule
    ii.""")
# fig4kp
rep("""- claim: fig4kp-stroke-increase-torques
  outcome: partially_reproduced
""", """- claim: fig4kp-stroke-increase-torques
  outcome: partially_reproduced
  assumed: true
""")
rep("""    under contrast readings a and b, and 4.30 for roll under reading c (in range 1.8 to 4.4). On
    single movies (O5a, median magnitudes) it is 1.9 to 4.0 under every reading, in range. The b3""",
"""    under contrast readings a and b, and 4.30 for roll under reading c (in range 1.8 to 4.4). On
    single movies (O5a), the ratio of the medians of per-movie magnitudes is 1.9 to 4.0 under every
    reading, but read by the majority, as O5a says, only 0.24 to 0.37 of the 9648 pairs of one i1 or
    i2 movie and one b3 movie are in range (medians of the pair ratios 1.7 to 3.5). The b3""")
rep("""    that one combination of readings.""", """    that one combination of readings, and 4.30 is near the upper bound 4.4. With the torques scaled to
    carry the fly's weight, the b3 pattern still holds there under rule i.""")
rep("""  - Under O5a the ratio uses the median of per-movie contrast magnitudes per condition; the
    criterion does not say how per-movie values combine.""",
"""  - Under O5a the ratio is read two ways, from the median of per-movie contrast magnitudes per
    condition and by the majority of pairs of one i1 or i2 movie and one b3 movie; the criterion does
    not say how per-movie values combine.""")
# fig5
rep("""    copy could be read.
- claim: fig5d""", """    copy could be read. The claims file gives these data as held elsewhere, for which the protocol
    blocks for the reason that applies and never as data_missing.
- claim: fig5d""")
# finding 5 statement
rep("""    window up to 50 ms, flight in view up to 45 ms, and movies in view from -20 to 50 ms for the
    quasi-steady analysis, so none of these can be repeated as described.""",
"""    window up to 50 ms, flight in view up to 45 ms, and movies in view from -20 to 50 ms for the
    quasi-steady analysis, so none of these can be repeated as described. The MP4 videos beside the
    files hold 1810 to 2311 frames each (226 to 289 ms at 8000 frames/s), so the recordings were
    longer than the kinematics deposited; the files give the videos a rate of 30 frames/s and a start
    of 0 s, so their frames cannot be tied to LED onset.""")
# finding 10 statement
rep("""    quasi-steady torques? Which wing area was used (the Methods' ellipse gives half the fly's
    weight here, the code's area 1.9 times it)?""",
"""    quasi-steady torques? Which wing area was used (the Methods' ellipse gives half the fly's
    weight here, the code's area 1.9 times it)? Is the peak wing pitch the maximum of the deposited
    angle, which falls on the front-to-back sweep, or its extreme on the back-to-front sweep, where
    the Results place it?""")
open(p,'w').write(s)
print('ok')
EOF
python $TMPDIR/rec.py
```

```
ok
```

**Agent**

One count is wrong: under O3(b) with O1b both O4 readings miss, so i2's difference appears under 6 of the 8 stroke readings, not 7. Fixing the record and notebook, then re-running.

**Agent calls Bash**

```bash
python - <<'E'
p='attempts/ludlow-2026-01.yaml'; s=open(p).read()
a="for i2 inhibition under seven of the eight stroke amplitude readings"; assert s.count(a)==1
s=s.replace(a,"for i2 inhibition under six of the eight stroke amplitude readings (O1 x O3 x O4)")
a="on the average and on every movie but at most 0.06 of them."; assert s.count(a)==1
s=s.replace(a,"on the average, and it is met in at most 0.06 of the movies.")
open(p,'w').write(s)
import json
P='entries/ludlow-2026/reproduce_ludlow_2026.ipynb'
nb=json.load(open(P)); n=0
for c in nb['cells']:
    if c['cell_type']=='markdown':
        for a,b in (("i2 inhibition under seven of the eight stroke amplitude readings","i2 inhibition under six of the eight stroke amplitude readings"),("i2 inhibition raises stroke amplitude under 7 of 8 readings","i2 inhibition raises stroke amplitude under 6 of 8 readings")):
            if a in c['source']: c['source']=c['source'].replace(a,b); n+=1
print(n)
open(P,'w').write(json.dumps(nb,indent=1,ensure_ascii=False))
E
date -u; python tools/entry.py all entries/ludlow-2026 2>&1 | tail -2; date -u
```

```
2
Thu Dec 10 16:47:57 UTC 2026
0 error(s)
pass  reproduce_ludlow_2026.ipynb  (965 s)
Thu Dec 10 17:04:14 UTC 2026
```

**Agent**

Run passed. Now the new finding and the round-1 verification block:

**Agent calls Bash**

```bash
cat >> attempts/ludlow-2026-01.yaml <<'EOF'
- kind: metadata_insufficient
  about: data
  severity: major
  statement: >-
    The zero and direction of the wing stroke and wing pitch angles are not documented; the files
    describe them only as "Left wing stroke angle" and "Left wing pitch angle". The linked code puts
    the back flip at the largest stroke angle, which this attempt follows. With that convention the
    wing pitch maximum (about 164 degrees) falls on the front-to-back sweep in 1299 of 1333 wingbeats,
    while the paper places the peak wing pitch and its decrease on the back-to-front sweep. A user who
    takes the paper's wording assigns the front and back flips the wrong way round, and with them the
    wingbeat boundaries and the sweep each wing pitch value belongs to.
  notebook: reproduce_ludlow_2026.ipynb
  output: finding-stroke-convention
verifications:
- date: '2026-12-10'
  kind: agent
  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
  reviewed: The first executed notebook with the conclusion cells and the summary removed, the helper module
    and the claims file, with the paper's full text. The verifier checked the archive's file list for the
    blocked claims and tested controller_fit and the quasi-steady wing mapping on synthetic inputs. It had
    no attempt record. Its report is transcripts/ludlow-2026/verifier-1-report.md.
  results:
  - claim: fig1ij-stroke-amplitude-asymmetry
    agrees: true
    outcome: partially_reproduced
    reason: The upper-wing decrease holds (mean -35.3 degrees, Wilcoxon p = 3.1e-05, CI -40.6 to -30.7). The
      lower-wing increase is not significant under any reading (p = 0.25 / 0.23, both CIs include 0). The
      fig1ij failure on the lower wing may come from the shortened corrective window (22 to 40 ms, not 22 to
      50 ms) rather than from the data.
    response: The notebook now prints the lower wing's change at each wingbeat from 22 to 40 ms. It is not
      significant at any of them (mean +6.6 to +8.5 degrees, p 0.10 to 0.21), nor at the last wingbeat of
      each movie (p = 0.23); the notes say so. The MP4 videos last 226 to 289 ms but their frames are not
      tied to LED onset and hold no kinematics, so the window cannot be extended. Outcome unchanged.
  - claim: fig1lm-wing-pitch-changes
    agrees: true
    outcome: reproduced
    reason: Upper-wing peak pitch falls by a mean of -9.0 degrees, Wilcoxon p = 0.044, CI -16.7 to -2.2, in 10
      of 16 movies; lower-wing pitch amplitude change mean -15.6. The p-value is close to 0.05. Under the
      assumption that the rearmost position is the |stroke| maximum, the wing-pitch maximum falls on the
      front-to-back sweep, while the paper ties the peak-pitch decrease to the back-to-front sweep.
    response: A new cell (finding-stroke-convention) shows the convention from the data and the linked code
      (findWingFlipTimes_mk3.m puts the back flip at the stroke maximum), and a new finding records it. A
      new cell (pitch-back-to-front) repeats the peak-pitch tests with the extreme on the back-to-front sweep
      (180 minus the minimum); it gives +2.2 degrees for the upper wing and no i1 activation effect, against
      the paper's findings, so the data support O2's maximum, which the claims file fixes. Outcome unchanged.
  - claim: fig1n-upper-stroke-unchanged-by-inhibition
    agrees: true
    outcome: partially_reproduced
    reason: No group differs under O3(a) (every p_bonf at least 0.23) and the O3(b) omnibus is not
      significant (p at least 0.51). There are no b1/b2 data, which caps the claim at partial. The i1 group
      is identical to part of i2. One recording (Expr_213) was classed as a perturbation movie so that the
      counts match the paper's; this is tuned to the target, but it is one movie.
    response: The tests are now also run without the movie of Expr_213; nothing changes (smallest corrected
      p 0.28 over fig1n, fig1o and fig1pq), and the notes say so. Outcome unchanged.
  - claim: fig1o-lower-stroke-unchanged-by-inhibition
    agrees: true
    outcome: partially_reproduced
    reason: Nothing is significant under any variant (p_bonf at least 0.275, omnibus x4 at least 0.558).
      Capped by the missing b1/b2.
    response: No change.
  - claim: fig1pq-wing-pitch-unchanged-by-inhibition
    agrees: true
    outcome: partially_reproduced
    reason: Neither panel 1P nor 1Q shows a difference (p_bonf at least 0.399). Capped by the missing b1/b2.
    response: No change.
  - claim: figs1-2-controller-gains-unchanged
    agrees: true
    outcome: partially_reproduced
    reason: No significant difference in K_i, K_p or dT under either O3 reading or either model form. Capped by
      the missing b1/b2. The roll sign, opposite to the code's convention, has independent support (positive
      K_i and K_p with the negated roll; a synthetic test returned positive gains). In the same test dT came
      back at 3.6 to 4.0 ms against a true 5 ms, a bias shared by all groups. It asked for the per-movie
      fraction of positive K_i and K_p.
    response: The notebook now prints the fraction of fits with positive gains per group (K_p 0.93 to 1.00,
      K_i 0.77 to 0.87), and the notes give it. The delay bias is shared by all groups and does not enter the
      comparison; it is left as the verifier found it. Outcome unchanged.
  - claim: fig2abc-i1-activation
    agrees: true
    outcome: reproduced
    reason: Against control, stroke amplitude, peak wing pitch and body pitch all fall significantly (p_bonf
      at most 0.0041) under every control reading. Mean wing-pitch amplitude change is -9.1. Mean roll and yaw
      changes (3.3, 0.3) are smaller than the mean pitch change (-7.7). n = 58 against the paper's 119. The
      body-angle endpoint x[-1] falls before 40 ms in the 73 files that end early, and roll is not unwrapped.
      Figure 2 tests use Bonferroni k = 3; panels 2J/K have 5 comparisons.
    response: The end point is now the sample at 40 ms, and files ending earlier have no value for it (55 of
      58 i1 movies keep one); roll is unwrapped as yaw was (no file has a jump above 180 degrees, so no value
      changes). Every table now also gives Bonferroni over five. Body pitch -7.5 against +0.9, roll 4.6, yaw
      -0.33; every test stays significant with k = 5 (largest 0.0069). Notes updated; outcome unchanged.
  - claim: fig2def-i2-activation
    agrees: true
    outcome: partially_reproduced
    reason: Stroke amplitude falls significantly, peak wing pitch falls significantly (p_bonf 0.030 / 0.0015,
      reading B), and mean wing-pitch amplitude change is negative (-1.2). Body pitch does not fall
      significantly under any reading (p_bonf at least 0.32). With k = 5 the peak-pitch test at O4(a) becomes
      0.051, but O4(b) stays significant (0.0025).
    response: With the 40 ms end point the body pitch test gives corrected p 0.28; the k = 5 values are now
      printed and in the notes. Outcome unchanged.
  - claim: fig2ghi-b3-inhibition
    agrees: true
    outcome: reproduced
    reason: Stroke amplitude rises against both controls (p_bonf below 1e-4). Median peak-pitch change |0.47|
      is smaller than i1's |5.86|. Body pitch rises significantly only at the endpoint reading (p_bonf 0.028
      against the GtACR1 control, 1e-4 against CsChrimson); the Methods' stim-minus-pre-stim reading gives
      p_bonf 1.0. The GtACR1 control also pitches up (+2.3 degrees). With k = 5 b3 endpoint body pitch becomes
      0.047.
    response: With the 40 ms end point the values are 0.024 and 0.0001 (0.040 and 0.0002 with k = 5). The
      outcome now carries assumed, and the notes say it rests on the onset-to-40 ms reading and that the
      GtACR1 control also pitches up. Outcome unchanged.
  - claim: fig2s1-no-effect-other-manipulations
    agrees: true
    outcome: not_reproduced
    reason: i2 inhibition increases stroke amplitude against the GtACR1 control under every reading (O3(a)
      p_bonf 0.014 to 0.046, and the O3(b) omnibus x2 panels gives 0.037). The x2 matches the supplement's
      two statistics panels, J and K. There are no b3 activation files.
    response: The omnibus test is now run for every amplitude and wing reading. With the code's amplitude
      (O1b) it is not significant (corrected p 0.093 and 0.063), so a difference is found under six of the
      eight stroke readings, not all. The criterion reserves not reproduced for a difference under every
      reading, so the outcome is changed to partially reproduced, with assumed (i1 holds under every
      reading, i2 fails under most, b3 activation is untested). Round 2 reviews this change.
  - claim: fig2jk-two-functional-groups
    agrees: true
    outcome: partially_reproduced
    reason: i1 is reproduced, i2 is partial and b3 is reproduced; the omnibus p is 4e-42. There are no b1/b2
      data, which caps it at partial.
    response: No change.
  - claim: fig3de-stroke-amplitude-little-roll-torque
    agrees: true
    outcome: reproduced
    reason: With averaged wingbeats (O5(b)), every O6 reading and both wing areas give y-contrast below
      x-contrast (for example 3.08 vs 12.79 and 5.56 vs 10.39). Over individual movies, 0.56 to 0.69 of
      movies meet it. Neither wing area gives about 1x body weight (0.50 and 1.89); it asked for the signed
      mean force vector per wing.
    response: The notebook now prints the signed wingbeat-mean force per wing for both areas (ellipse about
      +0.2 forward and +0.16 up per wing, in weights; code's area about 3.8 times that). Table 2 is not in the
      extracted text, so the model's constants stay the code's. Outcome unchanged; with the torques scaled
      to carry the weight the verdict is the same.
  - claim: fig3f-upper-wing-pitch-drives-roll-torque
    agrees: true
    outcome: reproduced
    reason: Upper-wing pitch y-contrast is 7.96, in the corrective direction and larger than every other
      variable (the next is 5.56). This holds for O5(b) under all readings with the ellipse area. With the
      code's area it fails at reading c; over movies, 0.56 meet it at readings a and b.
    response: No change.
  - claim: fig3hj-stroke-amplitude-drives-z-torque
    agrees: true
    outcome: not_reproduced
    reason: Upper-wing pitch z y-contrast is 6.76, not little by either rule (i) or (ii). It fails under every
      O5 x O6 x area combination; at most 0.50 of movies meet it, which is not a majority.
    response: No change; it also fails with the torques scaled to carry the weight.
  - claim: fig3s2-other-variables-small-torque
    agrees: true
    outcome: reproduced
    reason: Holds only for O5(b) with rule (i) and the ellipse area (all contrasts below 5e-10 N m; the
      lower-wing pitch z contrast is 4.36), or the code's area at c/ii. Over movies, at most 0.31 meet it.
      This result is fragile. That model gives only 0.50 of body weight, so absolute torques are small and
      rule (i) is easy to meet.
    response: The notebook now repeats rule (i) with the torques scaled so that the model carries the weight
      (x 1.99 for the ellipse). The condition then fails at every reading under rule (i), and holds only with
      the code's area at c/ii, which does not depend on the scale. The outcome is kept, as the criterion
      admits a reading under which it holds, and now carries assumed; the notes, the notebook's result and
      summary and the README say what it rests on.
  - claim: fig4cf-i1-unilateral-torques
    agrees: true
    outcome: not_reproduced
    reason: The stroke-amplitude roll y-contrast is larger than the wing-pitch one at every reading (9.56 vs
      7.74, 11.49 vs 10.79, 7.17 vs 4.86). It is false under all O5(b) readings and both areas; at most 0.15
      of movies meet it. It asked for per-movie contrast tables.
    response: A new cell prints the per-movie stroke and wing pitch contrasts for i1, i2 and b3 (|stroke roll|
      above |pitch roll| in 0.54 of i1 movies). Outcome unchanged.
  - claim: fig4gj-i2-unilateral-torques
    agrees: true
    outcome: reproduced
    reason: O5(b) with the ellipse area meets every condition under all O6 readings (stroke roll 9.60 > pitch
      5.48, stroke z -13.0 corrective, pitch z -0.45 little). Over movies, the fraction is below 0.5.
    response: No change; it also holds with the torques scaled to carry the weight.
  - claim: fig4kp-stroke-increase-torques
    agrees: true
    outcome: partially_reproduced
    reason: Capped because b1/b2 are missing. With O5(b), O6(c), rule (i) and the ellipse area, the roll ratio
      is 4.30, inside 1.8 to 4.4, and the b3 pattern holds; all other O5(b) ratios (5.5 to 8.4) are outside the
      range. The in-range ratio depends on one reading and 4.30 is close to the 4.4 limit. Under O5(a) the
      ratio is a ratio of per-movie medians, not the per-movie majority the claims file specifies. Only 2 of
      the 6 pairs exist.
    response: The O5(a) ratio is now also read by the majority of pairs of one i1 or i2 movie and one b3
      movie, with the distribution of the pair ratios; 0.24 to 0.37 of pairs are in range, so O5(a) fails by
      the majority. The outcome now carries assumed, and the notes say it rests on one combination of readings
      near the bound. Outcome unchanged.
  - claim: fig5c-two-input-clusters
    agrees: true
    outcome: blocked
    reason: Checked against the archive API, the dandiset holds 866 NWB and 797 MP4 behavioural files and no
      connectome data. BANC is outside the archive and has no version named. It gives the block as
      data_missing.
    response: Kept as not_runnable. The claims file gives the claim's data as held elsewhere (BANC), and the
      protocol blocks such a claim for the reason that applies, never data_missing; BANC is public through an
      account and token this run does not have, and the paper names no version to pin. The notes say so.
  - claim: fig5d-midline-pathways-cluster
    agrees: true
    outcome: blocked
    reason: Same as fig5c (data_missing).
    response: As for fig5c-two-input-clusters.
EOF
date -u; python tools/entry.py check entries/ludlow-2026 2>&1 | tail -15
```

```
Thu Dec 10 17:04:57 UTC 2026
0 error(s)
```

**Agent**

Checks pass. Fixing one wording in the new finding (pitch maxima, not wingbeats) and scanning the record for `": "` inside plain scalars:

**Agent calls Bash**

```bash
sed -i 's/falls on the front-to-back sweep in 1299 of 1333 wingbeats,/falls on the front-to-back sweep (1299 of 1333 wing pitch maxima),/' attempts/ludlow-2026-01.yaml; grep -n "1299" attempts/ludlow-2026-01.yaml; awk '/^verifications:/{f=1} f' attempts/ludlow-2026-01.yaml | grep -nE "^\s{4,}[^-].*: " | grep -vE "^\S*:\s*[a-z_]+: " | head; python -c "
import yaml;d=yaml.safe_load(open('attempts/ludlow-2026-01.yaml'));print(len(d['findings']),[o['outcome'] for o in d['outcomes']].count('reproduced'), len(d['verifications'][0]['results']))
for r in d['verifications'][0]['results']:
  for k,v in r.items(): assert not isinstance(v,dict),r['claim']
"; grep -rn "—\|rather" attempts/ludlow-2026-01.yaml entries/ludlow-2026/README.md | head
```

```
487:    wing pitch maximum (about 164 degrees) falls on the front-to-back sweep (1299 of 1333 wing pitch maxima),
12 7 20
attempts/ludlow-2026-01.yaml:508:      50 ms) rather than from the data.
```

**Agent calls Bash**

```bash
sed -i '508s/ rather than from the data\./, not from the data./' attempts/ludlow-2026-01.yaml && sed -n 505,509p attempts/ludlow-2026-01.yaml; python - <<'E'
p='attempts/ludlow-2026-01.yaml'; s=open(p).read()
a="""    wing pitch maximum (about 164 degrees) falls on the front-to-back sweep (1299 of 1333 wing pitch maxima),
    while"""
assert a in s
s=s.replace(a,"""    wing pitch maximum (about 164 degrees) falls on the front-to-back sweep (1299 of 1333 wing pitch
    maxima), while""")
open(p,'w').write(s)
E
grep -c "rather\|—" entries/ludlow-2026/reproduce_ludlow_2026.ipynb entries/ludlow-2026/roll.py
```

```
reason: The upper-wing decrease holds (mean -35.3 degrees, Wilcoxon p = 3.1e-05, CI -40.6 to -30.7). The
      lower-wing increase is not significant under any reading (p = 0.25 / 0.23, both CIs include 0). The
      fig1ij failure on the lower wing may come from the shortened corrective window (22 to 40 ms, not 22 to
      50 ms), not from the data.
    response: The notebook now prints the lower wing's change at each wingbeat from 22 to 40 ms. It is not
entries/ludlow-2026/reproduce_ludlow_2026.ipynb:0
entries/ludlow-2026/roll.py:0
```

**Agent calls Bash**

```bash
python tools/entry.py --help 2>&1 | head -20; python tools/entry.py check entries/ludlow-2026 2>&1 | tail -3; git status --short | grep -v "^??"; date -u
```

```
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
the entry, against the schemas, and applies the conventions that keep a result
[... 7 more lines not kept]
```

**Agent calls Bash**

```bash
python tools/entry.py all entries/ludlow-2026 2>&1 | tail -3
```

```
0 error(s)
pass  reproduce_ludlow_2026.ipynb  (965 s, reused)
reused the executed copies of 2026-12-10 17:04 UTC: nothing the run reads has changed since (hash 2c1ad6deb448). Nothing was executed and no environment was built; --fresh runs it again.
```

**Agent**

I've answered all 12 of the verifier's points and added every output it asked for. One outcome changed. The entry re-runs cleanly (`entry.py all` and `check` pass, last run 965 s), and the record's numbers match that run.

**Outcome changed**
- **fig2s1-no-effect-other-manipulations** went from not reproduced to **partially reproduced**, marked as resting on the reading. I added the omnibus test for the code's stroke amplitude (O1b), which the notebook had not run. It is not significant (corrected p 0.093 and 0.063). So i2 inhibition shows a difference under 6 of the 8 stroke readings, not all 8, and the criterion keeps "not reproduced" for a difference under every reading. i1 inhibition shows no effect under every reading, and there are no b3 activation files. Round 2 reviews this change.

**Kept, now marked as resting on one reading, with the reason in the notes**
- **fig3s2** stays reproduced. The 5e-10 N m threshold is absolute, and the ellipse-area model carries only half the fly's weight. Scaled to carry the full weight (×1.99), the claim fails that threshold at every reading. It still holds with the code's area under contrast reading c and the relative rule (a quarter of the largest contrast), which does not depend on scale.
- **fig4kp** stays partially reproduced. The ratio is in range only for roll torque at reading c on the averaged wingbeats (4.30, near the 4.4 bound). Judged movie by movie as the claims file asks, only 0.24 to 0.37 of movie pairs are in range.
- **fig2ghi** stays reproduced. Body pitch rises only from onset to 40 ms (corrected p 0.024, or 0.040 over 5 comparisons), and the GtACR1 control also pitches up (+2.3°).

**Fixed or added**
- **Body angles:** the end point is now the sample at 40 ms, and files that end earlier are left out of that reading. Roll is unwrapped (no file had a jump, so no value changed). Figure 2 tables also give Bonferroni over 5; no outcome moves.
- **fig1ij:** the lower wing's change at each wingbeat from 22 to 40 ms. None is significant (p 0.10 to 0.21), so the shorter window does not explain the failure.
- **Controller fits:** the share of positive K_i and K_p per group (K_p 0.93 to 1.00, K_i 0.77 to 0.87).
- **Quasi-steady model:** the signed mean force per wing for both areas.
- **fig4:** per-movie contrast tables and the movie-pair ratio distribution.
- **Expr_213:** leaving that one movie out changes nothing (smallest corrected p 0.28).
- **Videos:** I read the 797 MP4 headers. They hold 226 to 289 ms (1810 to 2311 frames), against 50 ms of kinematics. Their stated rate is 30 frames/s and their start is 0 s, so the frames cannot be tied to LED onset. I added this to the time-window finding.
- **Stroke convention:** a new cell and a new finding (major, at the end of the list). The files do not document which way the stroke and wing pitch angles run. The linked code places the back flip at the largest stroke angle; with that, peak wing pitch falls on the front-to-back sweep, while the paper puts it on back-to-front.

**Not done, and why**
- **fig5c and fig5d stay blocked as `not_runnable`.** The verifier would use `data_missing`, but the claims file says these data are held elsewhere (the BANC connectome). For such claims the protocol forbids `data_missing`. The disagreement is recorded.
- **No question to a reader.** The verifier found no misreadings. My own check supports the claims file's reading of peak wing pitch as the maximum: the other sweep contradicts the paper's findings (+2.2° for the upper wing, no i1 effect).
- **The verifier's quote on fig1ij is paraphrased in one place** to avoid the word "rather".
- **Left as is:**
  - The delay bias the verifier found (3.6 to 4.0 ms against a true 5 ms). It is shared by all groups.
  - The model constants, taken from the code because Table 2 is not in the text.

The round is recorded under `verifications` in `attempts/ludlow-2026-01.yaml`. Nothing is committed.

## End of run

66 turns, 135 minutes, $4.43 at API prices, result: success.
