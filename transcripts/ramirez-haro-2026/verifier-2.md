# ramirez-haro-2026 · verifier-2 · run 52663749373

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
find . -type f -not -path './.claude/*' | head -50 | xargs ls -la; cat round-1-report.md
```

```
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 30 02:32 ./.bash_profile
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 30 02:32 ./.bashrc
-rw-r--r-- 1 runner runner       0 Dec 30 03:03 ./.env
-rw-r--r-- 1 runner runner       0 Dec 30 03:03 ./.env.development
-rw-r--r-- 1 runner runner       0 Dec 30 03:03 ./.env.development.local
-rw-r--r-- 1 runner runner       0 Dec 30 03:03 ./.env.local
-rw-r--r-- 1 runner runner       0 Dec 30 03:03 ./.env.production
-rw-r--r-- 1 runner runner       0 Dec 30 03:03 ./.env.production.local
-rw-r--r-- 1 runner runner       0 Dec 30 03:03 ./.env.test
-rw-r--r-- 1 runner runner       0 Dec 30 03:03 ./.env.test.local
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 30 02:32 ./.gitconfig
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 30 02:32 ./.github
-rw-r--r-- 1 runner runner       0 Dec 30 03:03 ./.gitmodules
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 30 02:32 ./.idea
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 30 02:32 ./.mcp.json
-rw-r--r-- 1 runner runner       0 Dec 30 03:03 ./.npmrc
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 30 02:32 ./.profile
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 30 02:32 ./.ripgreprc
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 30 02:32 ./.vscode
-rw-r--r-- 1 runner runner       0 Dec 30 03:03 ./.yarnrc
[... 93 more lines not kept]
```

**Agent calls Bash**

```bash
cat ramirez-haro-2026-01.yaml README.md
```

```
<persisted-output>
Output too large (29.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/ba0c62cf-9cf0-4b7d-a531-9557597d55a1/tool-results/br1afrhep.txt

Preview (first 2KB):
schema_version: 3
id: ramirez-haro-2026-01
datasets:
- archive: openneuro
  id: ds009134
  version: 1.0.0
  doi: 10.18112/openneuro.ds009134.v1.0.0
  relation: primary
paper: doi:10.1167/jov.26.8.4
date: 2026-12-29
entry: ramirez-haro-2026
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 38 more lines not kept]
```

**Agent calls Bash**

```bash
cat ramirez-haro-2026.yaml
```

```
# Claims for Ramirez-Haro et al. (2026), "The neural processes of illusory occlusion in object
# recognition", Journal of Vision 26(8):4, doi:10.1167/jov.26.8.4, tested on OPENNEURO:ds009134.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-29,
# protocol as stated in docs/protocol.md (version pilot-20, Reader).
#
# Text read. The published article as served by PubMed Central (PMC13505799, JATS flattened),
# paper/10.1167-jov.26.8.4.txt, main text and Methods. It cites no supplement. No PDF was supplied, so the
# published figures were not seen, only their legends. The authors' notebook (below) holds
# drafts of Figures 3 and 4, which were looked at.
#
# Seen of the dataset: the sentences of its archive description quoted in
# papers/match/openneuro-ds009134.yaml, and that record's remark that it holds raw EEG (28 subject
# folders, 27 events files) and not the two online experiments. No data or file was opened.
#
# Data the paper used.
#   EEG experiment. 29 participants analysed (one more excluded for a technical error; the code names it
#   as subject 22). BioSemi, 64+2 electrodes, 2048 Hz. 360 stimuli, which are 90 grayscale object images
#   (30 objects, 3 exemplars each, in 10 categories, half biological) by partial or full image by aligned or
#   misaligned Kanizsa inducers. 200 ms on, 200 ms off, 24 sequences of 180 stimuli, 12 repetitions of each
#   stimulus. Two to eight targets per sequence (Kanizsa figures without an object) were counted by the
[... 335 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -I - <<'E' > $TMPDIR/nb.txt
import json
nb=json.load(open('reproduce_ramirez_haro_2026.ipynb'))
for i,c in enumerate(nb['cells']):
    print(f"\n=== [{i}] {c['cell_type']} ec={c.get('execution_count')}")
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        print('--- out',o['output_type'])
        if 'text' in o: print(''.join(o['text']))
        elif 'data' in o: print(''.join(o['data'].get('text/plain','')), list(o['data']))
        else: print(o)
E
wc $TMPDIR/nb.txt; head -c 48000 $TMPDIR/nb.txt
```

```
<persisted-output>
Output too large (46.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/ba0c62cf-9cf0-4b7d-a531-9557597d55a1/tool-results/biz14jd13.txt

Preview (first 2KB):
  1464  12756 102628 /tmp/claude-1001/nb.txt

=== [0] markdown ec=None
# Reproducing Ramírez-Haro et al. (2026) from OpenNeuro ds009134

**Paper.** Ramírez-Haro A, Moerel D, Quek GL, Varlet M, Grootswagers T (2026). The neural processes of
illusory occlusion in object recognition. *Journal of Vision* 26(8):4.
[doi:10.1167/jov.26.8.4](https://doi.org/10.1167/jov.26.8.4). The claims file was written from the published
article as served by PubMed Central (PMC13505799), and from the authors' code
(`github.com/Almudena607/illusory-occlusion`, commit 6749109).

**Dataset.** [OpenNeuro ds009134](https://openneuro.org/datasets/ds009134/versions/1.0.0), snapshot 1.0.0,
doi:10.18112/openneuro.ds009134.v1.0.0. The paper cites no version. This is the only published snapshot, so
it is the one pinned. The `id` (checksum) of every file read is printed below.

**What the dataset holds.** Raw BioSemi EEG of the paper's EEG experiment: 28 recordings, 27 of them with an events
[... 23 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +48001 $TMPDIR/nb.txt
```

```
<persisted-output>
Output too large (53.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/ba0c62cf-9cf0-4b7d-a531-9557597d55a1/tool-results/bdt9x2xkw.txt

Preview (first 2KB):
)"] = acc[label, trials, "blocks"]
    return {name: ke.above_chance(a, chance, ms) for name, a in sets.items()}

def show(runs):
    for name, readings in runs.items():
        for reading, found in readings.items():
            print(f"  {name:16s} {reading:6s} onset {ke.onset(found):6.1f} ms; runs:",
                  ", ".join(f"{a:.0f}-{b:.0f}" for a, b, _ in found) or "none")

def style(ax, title, ylabel):
    ax.set_title(title, loc="left", fontsize=10)
    ax.set_ylabel(ylabel)
    ax.axvline(0, color="#bbbbbb", lw=0.8, zorder=0)
    ax.spines[["top", "right"]].set_visible(False)
    ax.set_xlim(-100, 800)

[... 30 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "ramirez-haro-2026-01.yaml"
}
```

```
1	schema_version: 3
2	id: ramirez-haro-2026-01
3	datasets:
4	- archive: openneuro
5	  id: ds009134
6	  version: 1.0.0
7	  doi: 10.18112/openneuro.ds009134.v1.0.0
8	  relation: primary
9	paper: doi:10.1167/jov.26.8.4
10	date: 2026-12-29
11	entry: ramirez-haro-2026
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 312 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "README.md"
}
```

```
1	# Ramírez-Haro, Moerel, Quek, Varlet & Grootswagers (2026) from OpenNeuro ds009134
2	
3	Tests the EEG findings of [Ramírez-Haro et al. (2026)](https://doi.org/10.1167/jov.26.8.4) on
4	[OpenNeuro ds009134](https://openneuro.org/datasets/ds009134/versions/1.0.0), snapshot 1.0.0, the raw EEG of
5	27 participants with events (the paper analyses 29). The two online behavioral experiments are not in it.
6	
7	| Claim | Outcome |
8	|---|---|
9	| Accuracy and reaction times in the two behavioral experiments (four claims) | Blocked: data missing |
10	| Inducer alignment can be decoded from 150 ms | Reproduced (149 ms), pooling partial and full images as the authors' code does |
11	| Category of partial images is above chance from about 100 ms | Partially reproduced: above chance, other onsets |
12	| Object identity of partial images is above chance from about 100 ms | Partially reproduced: above chance from 77 and 86 ms |
13	| Category decoding lasts with aligned inducers and drops with misaligned ones | Reproduced, on an assumed measure |
14	| Object decoding drops before 400 ms in both conditions | Reproduced, on an assumed measure |
15	| No effect of alignment on category decoding | Reproduced, on an assumed threshold and the Methods' 24 folds |
16	| The effect of alignment on object decoding is not sustained | Not reproduced, on an assumed threshold |
17	| Brief advantage of misaligned inducers for objects near 105 ms and after 200 ms | Reproduced |
18	| Objects are decoded about 50 ms before the illusion | Reproduced, on an assumed onset rule |
19	| Object and category decoding peak after the illusion is recognized | Partially reproduced: category only |
20	
[... 24 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 28000 $TMPDIR/nb.txt
```

```
=== [0] markdown ec=None
# Reproducing Ramírez-Haro et al. (2026) from OpenNeuro ds009134

**Paper.** Ramírez-Haro A, Moerel D, Quek GL, Varlet M, Grootswagers T (2026). The neural processes of
illusory occlusion in object recognition. *Journal of Vision* 26(8):4.
[doi:10.1167/jov.26.8.4](https://doi.org/10.1167/jov.26.8.4). The claims file was written from the published
article as served by PubMed Central (PMC13505799), and from the authors' code
(`github.com/Almudena607/illusory-occlusion`, commit 6749109).

**Dataset.** [OpenNeuro ds009134](https://openneuro.org/datasets/ds009134/versions/1.0.0), snapshot 1.0.0,
doi:10.18112/openneuro.ds009134.v1.0.0. The paper cites no version. This is the only published snapshot, so
it is the one pinned. The `id` (checksum) of every file read is printed below.

**What the dataset holds.** Raw BioSemi EEG of the paper's EEG experiment: 28 recordings, 27 of them with an events
table, where the paper analyses 29 participants. One recording (sub-12) is cut short. The two online behavioral
experiments (Figure 2) are not in it.

No random numbers are drawn anywhere in this notebook.

| Claim | Status |
[... 336 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +28001 $TMPDIR/nb.txt | head -c 28000
```

**Agent calls Bash**

```bash
tail -c +56001 $TMPDIR/nb.txt | head -c 25000
```

```
nt("inside and outside 0.5, recombined:  ", (mass * inside + (1 - mass) * outside).round(4))
print("beyond 0.5 only (the paper's test):  ", outside.round(4))
--- out stream
                                                           what  largest difference  SD or mean of the values subject
                           epochs of channel 1, uV, against MNE        6.093100e-05                 50.307312  sub-01
                          epochs of channel 32, uV, against MNE        7.498256e-06                  8.455530  sub-01
                          epochs of channel 48, uV, against MNE        7.623740e-06                  7.490094  sub-01
        accuracy, aligned, all, 8 samples, against scikit-learn        0.000000e+00                  0.499603  sub-01
   accuracy, category, aligned, 8 samples, against scikit-learn        0.000000e+00                  0.501584  sub-01
accuracy, category, misaligned, 8 samples, against scikit-learn        0.000000e+00                  0.497439  sub-01
     accuracy, object, aligned, 8 samples, against scikit-learn        0.000000e+00                  0.032584  sub-01
  accuracy, object, misaligned, 8 samples, against scikit-learn        0.000000e+00                  0.037477  sub-01
                           epochs of channel 1, uV, against MNE        3.051417e-05                 39.362710  sub-12
                          epochs of channel 32, uV, against MNE        7.628793e-06                  9.818519  sub-12
                          epochs of channel 48, uV, against MNE        7.341042e-06                  9.700330  sub-12
        accuracy, aligned, all, 8 samples, against scikit-learn        0.000000e+00                  0.508246  sub-12
   accuracy, category, aligned, 8 samples, against scikit-learn        0.000000e+00                  0.501720  sub-12
accuracy, category, misaligned, 8 samples, against scikit-learn        0.000000e+00                  0.490169  sub-12
     accuracy, object, aligned, 8 samples, against scikit
[... 427 more lines not kept]
```

```
t accuracy {a.mean(0)[post].max():.4f} at {ms[post][a.mean(0)[post].argmax()]:.0f} ms (chance {LEVEL['category']:.4f}); largest Bayes factor {bf[post].max():.3g} at {ms[post][bf[post].argmax()]:.0f} ms")
    show(category_runs[side])
    print(f"  before stimulus onset, main: largest BF {bf[ms < 0].max():.2f}, runs above 2 of 9 samples: {ke.runs(bf > 2, ms, 9, -100, 0) or 'none'}")
    print("  onset by Bayes factor threshold (runs of 9):", {c: ke.onset(ke.runs(bf > c, ms)) for c in (1, 2, 3, 6, 10)})
    narrow = np.sqrt({"aligned": 3, "misaligned": 4}[side])  # the notebook's standard error, see (S)
    print("  curve onset with the notebook's narrower bands:", ke.onset(ke.runs(a.mean(0) - ke.se(a) / narrow > LEVEL["category"], ms)))
    print("  curve onset with the sample standard deviation (n - 1):", ke.onset(ke.curve_runs(a, LEVEL["category"], ms, 1)))
    each = a[:, (ms >= 100) & (ms <= 350)].mean(1)
    print(f"  mean accuracy 100 to 350 ms per participant: {each.min():.4f} to {each.max():.4f}, mean {each.mean():.4f}, above chance in {(each > LEVEL['category']).sum()} of {len(each)}")
--- out stream

category, aligned: largest accuracy 0.5086 at 562 ms (chance 0.5000); largest Bayes factor 24.5 at 562 ms
  main             T1     onset  557.9 ms; runs: 558-570, 637-650
  main             T2     onset    nan ms; runs: none
  main             curve  onset  112.9 ms; runs: 5-14, 113-122, 144-210, 223-255, 297-312, 314-324, 340-365, 437-482, 496-585, 591-605, 607-659, 696-709, 723-754, 759-781, 789-799
  without sub-12   T1     onset  150.9 ms; runs: 151-159, 558-568, 638-646
  without sub-12   T2     onset    nan ms; runs: none
  without sub-12   curve  onset  114.9 ms; runs: 115-124, 147-165, 170-188, 190-210, 224-246, 297-311, 314-323, 342-364, 462-481, 504-585, 591-603, 611-660, 695-708, 722-754, 757-783, 787-799
  unsmoothed       T1     onset    nan ms; runs: none
  unsmoothed       T2     onset    nan ms; runs: none
[... 376 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +81001 $TMPDIR/nb.txt
```

```
ut one participant at a time:", min(loo), "to", max(loo), "samples")

# Longer limits, as variants. The criterion's limit is 9 samples; the paper gives no duration.
LIMITS = (9, 10, 11, 12, 13, 14, 15, 20, 25)
def longest(al, mis, least=3):
    return max([r[2] for r in ke.runs(ke.bf_difference(al, mis) >= least, ms, 1)] or [0])

lengths = {"main": longest(al, mis), "without sub-12": longest(al[keep], mis[keep]),
           "unsmoothed": longest(*(raw_acc["object", s, "sequences"] for s in SIDES)),
           "12 folds (code)": longest(*(acc["object", s, "blocks"] for s in SIDES))}
print("\nIs there a run with BF >= 3, by the shortest run that counts (samples)? The criterion uses 9.")
print(pd.DataFrame({name: {"longest run": n, **{f">= {m}": "yes" if n >= m else "no" for m in LIMITS}} for name, n in lengths.items()}).T.to_string())
print("Leaving out one participant at a time, sets of 26 with such a run:", {m: sum(n >= m for n in loo) for m in LIMITS}, "of", len(loo))
print("Second longest run with BF >= 3, main:", sorted(r[2] for r in ke.runs(d >= 3, ms, 1))[-2], "samples")
--- out stream
main: runs with BF >= 3 for 9 samples: [(98.9, 110.9, 13)]
   largest BF 901.92 at 105 ms, aligned minus misaligned -0.0050; share of samples below 1: 0.94, below 1/3: 0.88
   above 1 at: 98-112, 138, 150-160, 205-209, 212, 218-226, 643, 786-787

--- out stream
[... 248 more lines not kept]
```

**Agent calls Bash**

```bash
cat kanizsa_eeg.py
```

```
"""Load OpenNeuro ds009134 (snapshot 1.0.0), preprocess its EEG, decode it, and compute Bayes factors.

Where each parameter comes from. Letters are the shared methods in the opening comment of
claims/ramirez-haro-2026.yaml, which cites the paper (doi:10.1167/jov.26.8.4) and its code
(github.com/Almudena607/illusory-occlusion at 6749109915937bd66b5042d21cb221cf0eed0e22).

- Preprocessing (P): Methods, "EEG recording and preprocessing". Common average reference, 0.1 to 100 Hz,
  epochs of -100 to 800 ms, baseline -100 to 0 ms, then down-sampling to 1000 Hz. The order (reference,
  filter, epoch, resample), the 64 scalp channels and MNE's default filter and resampling settings
  are those of run_preprocess in eeg/data/functions.py.
- Labels (L): the file name in `stimpath`, as functions.py reads it.
- Decoding (D): Methods, "EEG decoding analyses", and functions.py. Linear discriminant analysis with equal
  priors at each sample, leaving one sequence out, balanced accuracy averaged over folds.
  The pooled covariance is solved directly, which gives the same classifier as scikit-learn's default (SVD)
  solver; `compare_routines` compares the two in three subjects. The average reference makes the 64 channels sum to zero, so one
  channel is dropped before solving; LDA does not change under an invertible linear map of the remaining 63.
- Smoothing (S): centered rolling mean of 10 samples, min_periods 1, from the paper's notebook.
- Bayes factors (B): Methods, "Statistical analysis", and statistics.R. Cauchy prior of width 0.707,
  truncated to the stated interval, against the point null.

[... 425 more lines not kept]
```

**Agent calls Bash**

```bash
fold -s -w 220 paper/*.txt | grep -n -i -E "decod|bayes|sustain|onset|peak|sequence|publicly|osf|github|excluded|women|female|button|count" | head -120
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 -I - <<'E'
import re,os
t=open(os.environ['TMPDIR']+'/nb.txt').read()
s=[int(x) for x in re.findall(r'SHA256E-s(\d+)--',t)]
print(len(s),sum(s)/1e9)
import json
nb=json.load(open('reproduce_ramirez_haro_2026.ipynb'))
for i,c in enumerate(nb['cells']):
    print(i,c.get('id'),c['metadata'], [ (o.get('metadata')) for o in c.get('outputs',[])][:2])
E
```

```
27 24.307138704
0 cell-00 {} []
1 cell-01 {'execution': {'iopub.execute_input': '2026-12-30T02:34:25.144558Z', 'iopub.status.busy': '2026-12-30T02:34:25.144401Z', 'iopub.status.idle': '2026-12-30T02:51:32.912576Z', 'shell.execute_reply': '2026-12-30T02:51:32.911684Z'}} [None, None]
2 cell-02 {} []
3 cell-03 {'execution': {'iopub.execute_input': '2026-12-30T02:51:32.914310Z', 'iopub.status.busy': '2026-12-30T02:51:32.914118Z', 'iopub.status.idle': '2026-12-30T02:51:32.923795Z', 'shell.execute_reply': '2026-12-30T02:51:32.923186Z'}, 'tags': ['sanity']} [None]
4 cell-04 {'execution': {'iopub.execute_input': '2026-12-30T02:51:32.925815Z', 'iopub.status.busy': '2026-12-30T02:51:32.925647Z', 'iopub.status.idle': '2026-12-30T02:51:37.848577Z', 'shell.execute_reply': '2026-12-30T02:51:37.847628Z'}, 'tags': ['sanity']} [None, None]
5 cell-05 {} []
6 cell-06 {'execution': {'iopub.execute_input': '2026-12-30T02:51:37.850366Z', 'iopub.status.busy': '2026-12-30T02:51:37.850191Z', 'iopub.status.idle': '2026-12-30T02:51:38.786668Z', 'shell.execute_reply': '2026-12-30T02:51:38.785635Z'}, 'tags': ['sanity']} [None, None]
7 cell-07 {} []
8 cell-08 {'execution': {'iopub.execute_input': '2026-12-30T02:51:38.788447Z', 'iopub.status.busy': '2026-12-30T02:51:38.788255Z', 'iopub.status.idle': '2026-12-30T02:51:38.833896Z', 'shell.execute_reply': '2026-12-30T02:51:38.833123Z'}, 'tags': ['sanity']} [None]
9 cell-09 {} []
10 c4a08316 {} []
11 5142b333 {'execution': {'iopub.execute_input': '2026-12-30T02:51:38.835979Z', 'iopub.status.busy': '2026-12-30T02:51:38.835807Z', 'iopub.status.idle': '2026-12-30T02:51:39.308261Z', 'shell.execute_reply': '2026-12-30T02:51:39.307433Z'}, 'tags': ['authors-code']} [None]
12 cell-10 {'execution': {'iopub.execute_input': '2026-12-30T02:51:39.310028Z', 'iopub.status.busy': '2026-12-30T02:51:39.309832Z', 'iopub.status.idle': '2026-12-30T02:51:39.373580Z', 'shell.execute_reply': '2026-12-30T02:51:39.372303Z'}, 'tags': ['sanity']} [None]
13 cell-11 {} []
14 cell
[... 35 more lines not kept]
```

**Agent**

Cell numbers are 0-indexed in the current `.ipynb`. They have shifted since round 1: round-1 cells 22, 25, 27 and 31–37 are now 24, 28, 31, 36, 38, 40, 42, 44, 46 and 48.

## 1. Outcomes and assumptions

I agree with all 14 stated outcomes: 6 reproduced, 3 partially reproduced, 1 not reproduced and 4 blocked. I found no place where the claims file misreads the paper.

| Claim | Agree | Basis |
|---|---|---|
| fig2a-exp1-accuracy, fig2a-exp1-rt, fig2b-exp2-accuracy, fig2b-exp2-rt | yes, blocked | No behavioral file in the archive (cell 15) |
| fig3-alignment-decodable | yes, reproduced | 148.9 ms (T1) and 149.9 ms (T2) (cell 24) |
| fig4a-category-above-chance | yes, partially reproduced | T1 557.9 and 189.9 ms; curve 112.9 and 114.9 ms (cell 28) |
| fig4a-object-above-chance | yes, partially reproduced | T1 76.9 and 85.9 ms (cell 31) |
| fig4a-category-time-course | yes, reproduced | Holds under (a) and (b) (cell 36) |
| fig4a-object-time-course | yes, reproduced | Holds under (a) with T2, and under (b) (cell 38) |
| fig4c-category-no-alignment-effect | yes, reproduced | No qualifying run with 24 folds (cell 40) |
| fig4c-object-no-sustained-effect | yes, not reproduced | 13-sample run at 99–111 ms (cell 42) |
| fig4c-object-brief-misaligned-advantage | yes, reproduced | Both windows hold under every reading (cell 44) |
| objects-decoded-before-illusion | yes, reproduced | 72/63 ms (T1) and 72/61 ms (T2) (cell 46) |
| object-category-peak-after-illusion | yes, partially reproduced | Category only (cell 48) |

**Assumptions (`assumed: true`, five claims).** Each is stated in the record and is reasonable.
- **Time courses (two claims):** the measures are the claims file's own, and the record says so.
- **fig4c (two claims):** the rule of BF ≥ 3 for 9 samples comes from the authors' notebook (cell 11). For the object claim the rule decides the outcome, and this is stated.
- **objects-decoded-before-illusion:** the outcome rests on taking onsets from the Bayes factors, and this is stated.

**One point on flagging.** fig3-alignment-decodable is not marked `assumed`, though it depends on two choices the paper does not state: pooling and smoothing. Both are disclosed under `deviations`. The fig4c claims also take their rule from the authors' code and are marked. The author should apply one policy or say why these differ.

## 2. Sentences checked against the outputs

The numbers in the Result conclusions, Summary, README and notes match the outputs, except as follows.

**Not supported, or overstated**
1. **Cell 26:** "Accuracy is low (at most 0.506), as is the evidence in single samples (largest Bayes factor 86.5)." A Bayes factor of 86.5 is not low evidence. The accuracy part is right. The runs above 6 are short (150–171 and 199–209 ms, cell 24), which may be what was meant.
2. **Cell 49, Summary:** "`time_stimon` and `time_stimoff` are on the stimulus computer's clock". Cell 18 shows only that `time_stimon` differs from `onset` by a nearly constant amount per participant. It does not identify the clock and prints nothing for `time_stimoff`. The finding's wording, "consistent with that of the stimulus computer", is better.
3. **README:** "partial against full images can be decoded after onset, and not before, in every participant". Cell 6 tests the pre-stimulus period only at group level. Per participant, it shows that values after onset exceed the largest value before.
4. **README:** "It takes about 24 minutes". Cell 1 prints 17.0 min, and the execution timestamps span about 20 min.
5. **Attempt record, fig4a-object-above-chance:** "so the result agrees with the paper's computation". This holds for the 12-fold variant (84 and 85 ms against 83 and 85). The main aligned onset is 77 ms. Cell 32 has the same wording.

**Incomplete**

6. **Cell 49, Summary:** without smoothing, fig3 "has no run on the Bayes factors". Under the criterion that means *not reproduced*. The Summary, cell 26 and the record's notes should say so, as they do for the other variants.
7. **Cell 29 and the record, fig4a-category-above-chance:** no reading puts either onset in tolerance, which is true. The claims file's narrower-band variant does put the aligned onset in tolerance, at 105.9 ms (misaligned 113.9; cell 28). This is not mentioned. The outcome stays partial.

**Cannot be checked from my materials**
- The reader's answer on the 9-sample limit (cell 43, README, record). The questions file was not supplied.
- The contents of the OSF project and GitHub repository (blocked notes). The claims file says the same.

**Round-1 reasons.** They are in my words, condensed, with no change of meaning. There are two small defects:
- They cite the old cell numbers, which now point to other cells. A note or the mapping above would fix this.
- In objects-decoded-before-illusion, "With the sample SD it is 138.9 ms" has lost its subject, the alignment curve onset.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. "Sustained" is a matter of definition | Resolved (cells 42, 43; README) |
| 2. 12 folds change the category claim | Resolved (cells 40, 41; Summary; README) |
| 3. Partial-only alignment | Resolved, and carried into cells 46 and 48 |
| 4. Curve standard error | Resolved; category and object onsets do not move with n − 1 |
| 5. Early and pre-stimulus runs | Resolved (cell 32) |
| 6. Smaller sample | Disclosed; cannot be fixed |
| 7. Object-name check | Resolved; 30 codes, one name each, biological split confirmed (cell 4) |
| 8. Noisy channels | Disclosed; kept as in the paper |
| Agreement with MNE and scikit-learn | Resolved for three participants (cell 8) |
| Authors' code not shown | Mostly resolved (cell 11); see below |

**What remains that bears on a conclusion**
- **fig3 without smoothing:** the outcome would be not reproduced, and this is not stated (item 6 above).
- **Folds for alignment decoding:** cell 11 prints two `groups` lines inside `run_control_decoding`: line 260 (`blocksequencenumber`) and line 267 (`sequencenumber`). It does not show which one applies to alignment. The record and claims file say it is the sequences. Printing the surrounding branch would settle it. The main outcome follows the Methods' 24 folds either way.
- **Inherent limits:** 27 participants rather than 29, no stated threshold or duration in the paper, and published figures not compared.

## 4. Critical findings

No finding is rated `critical`, and I would not raise any to it.

- **Closest candidate, finding 5 (`time_stimon`, minor):** it concerns a different clock, but the correct `onset` column sits in the same table and exposes the mismatch. Cell 3 shows that all 119,623 events used fall on triggers. I agree with `minor`.
- **Finding 2 (sub-12 cut short, major):** the header and file size disagree, so it is detectable. Cell 14 shows what it states. `major` is acceptable, though no outcome changes without sub-12.

Three non-critical findings state details that their named cells do not print:
- **Finding 1:** that the dataset README mentions two behavioral experiments (cell 15).
- **Finding 5:** anything about `time_stimoff` (cell 18).
- **Finding 6:** that `participants.json` describes `sex` (cell 19 shows only that `gender` is undescribed).

## End of run

15 turns, 1 minutes, $1.10 at API prices, result: success.
