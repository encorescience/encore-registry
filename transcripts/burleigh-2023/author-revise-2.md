# burleigh-2023 · author-revise-2 · run 53210300875

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/burleigh-2023/verifier-2-report.md; ls -R entries/burleigh-2023 paper transcripts questions | head -80; wc docs/protocol.md
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (52.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b964fc67-725c-4cd1-ab23-501baba45062/tool-results/bk9x0dgap.txt

Preview (first 2KB):
# Protocol for an attempt

Version: `pilot-21`. Record this version in the attempt's provenance.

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
Fri Jan  1 22:44:54 UTC 2027
# Round 2 verification, burleigh-2023-01

I read the notebook's code and printed outputs and opened its plots. I did not re-run it or download the data. I did not re-read the paper this round, so the check for misreadings rests on round 1. Round 1 found none in the claims file that changes an outcome.

## 1. Outcomes and assumptions

**I agree with all 55 outcomes.** Counted from the claims file and the attempt record, they are 37 reproduced, 5 partially reproduced, 10 not reproduced and 3 blocked. The README, the Summary table (cell 213) and the Result cells give the same outcomes.

**All 21 assumed outcomes have a stated and reasonable assumption**: 1 fear, 13 SCR, 2 ROI, 2 whole-brain and 3 MVPA.

Four SCR outcomes changed since round 1, and I agree with each:

| Claim | Round 1 → now | Basis |
|---|---|---|
| scr-imagery-acquisition | partial → reproduced | Means 0.3145 and 0.1799, just above the lower bounds of 0.305 and 0.178 |
| scr-visual-acquisition | reproduced → partial | No criterion reading has both means in tolerance |
| scr-other-pairs-not-different | reproduced → partial | One of nine pairs at p = 0.040 |
| scr-bayes-acquisition | not reproduced → partial | BF10 3.03 and 3.45, just above the bound of 3 |

[... 178 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 120,480p docs/protocol.md
```

```
- Methods come from the paper, never from the author. Every part of a
     criterion's method (the selection, the measure, the test, windows,
     bins, thresholds, what a measure is compared with) is taken from the
     Methods, the figure legends, the supplement, or the code the paper
     links, and the criterion says which. Search all of them before
     treating a detail as open.
   - A detail none of them fixes is recorded as a deviation that says so.
     If it cannot change the outcome (a plotting bin, a random seed), use a
     standard choice and say that it is one. If it could change the outcome
     (how folds are formed, what a measure is compared with, how a penalty
     is chosen), the criterion names the readings the paper's text allows,
     before the analysis, and the notebook runs each of them. The outcome is
     the one they all give; when they give different outcomes, the author
     adopts the reading the paper best supports, as an assumption, or blocks
     the claim as `methods_underspecified` when no choice is defensible
     (author, step 1.6), with every result shown. An outcome that rests on a
     choice the paper does not make is marked as resting on an assumption.
   - For a claim of absence ("no difference", "did not change"), the
     criterion names the test and threshold the paper used. The claim is
     reproduced when that test does not find the effect and not reproduced
[... 341 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 480,879p docs/protocol.md
```

```
outside the axes.
   - When cells or trials come from several animals, break the result down by
     animal, or by session when there is one subject.
   - When a threshold or criterion is a choice, show how the result changes
     with it. Give every number its null or reference where the conclusion
     compares it with chance.
   - Report how much was dropped: units, trials, features, and fits that
     failed, did not converge or had nothing to fit.
   - Quote a bound or an effect size for every variant you show, not only the
     main one.
   - End with a short conclusion beginning "**Result: ...**". Every sentence
     in it must be backed by a number printed above it. Analyses run outside
     the notebook, while preparing, may be mentioned as not run here, but
     never decide an outcome or supply a number in the record.
4. **Summary.** A table of all claims and outcomes, how the analysis differs
   from the paper's, and what was found about the dataset.

**Plots.** A plot is there to let a reader see the result or the problem
without working through the code. Draw one for each tested claim and for each
`critical` or `major` finding about the data, unless a plot would add nothing.
[... 380 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/burleigh-2023/README.md entries/burleigh-2023/entry.yaml; ls -la entries/burleigh-2023 transcripts/burleigh-2023; find . -name "*burleigh*" -not -path "./.git/*"; grep -l burleigh-2023-01 -r . --include=*.yaml --include=*.md --exclude-dir=.git| head; cat questions/burleigh-2023.yaml; ls ~ /mnt 2>/dev/null; df -h . | tail -1; nproc; free -g|head -2
```

```
# Burleigh, Jiang & Greening (2023) from OpenNeuro ds004393

Tests the findings of [Burleigh et al. (2023)](https://doi.org/10.1093/scan/nsac063) on [OpenNeuro
ds004393](https://openneuro.org/datasets/ds004393/versions/1.0.4), version 1.0.4, which holds fMRI,
skin conductance and ratings of 31 people conditioned to viewed and to imagined stimuli.

37 claims are reproduced, 5 partially reproduced, 10 not reproduced and 3 blocked. 21 outcomes rest
on an assumption about a method the paper leaves open.

| Claim | Outcome |
|---|---|
| fear-three-way-interaction | reproduced |
| fear-percept-by-phase | reproduced |
| fear-cs-main-effect | reproduced |
| fear-imagery-acquisition | reproduced |
| fear-visual-acquisition | reproduced |
| fear-imagery-to-view-generalization | reproduced |
| fear-view-to-imagery-generalization | reproduced |
| fear-visual-phase-view-vs-imagine | reproduced |
| fear-imagery-phase-imagine-above-view | reproduced |
[... 145 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/show.py <<'E'
import json,sys
nb=json.load(open(sys.argv[1])); a,b=int(sys.argv[2]),int(sys.argv[3])
lim=int(sys.argv[4]) if len(sys.argv)>4 else 3500
for i,c in enumerate(nb['cells'][a:b],a):
    print(f"\n##### {i} {c['cell_type']} {c['metadata'].get('tags','')}"); print(''.join(c['source']))
    for o in c.get('outputs',[]):
        t=''.join(o.get('text',[])) or ''.join(o.get('data',{}).get('text/plain',[])); print('>>>',t[:lim], '[PNG]' if 'image/png' in o.get('data',{}) else '')
E
python3 $TMPDIR/show.py executed/burleigh-2023/reproduce_burleigh_2023.ipynb 0 24 > $TMPDIR/a.txt; python3 $TMPDIR/show.py executed/burleigh-2023/reproduce_burleigh_2023.ipynb 24 90 >$TMPDIR/b.txt;python3 $TMPDIR/show.py executed/burleigh-2023/reproduce_burleigh_2023.ipynb 90 140 >$TMPDIR/c.txt;python3 $TMPDIR/show.py executed/burleigh-2023/reproduce_burleigh_2023.ipynb 140 176 >$TMPDIR/d.txt;python3 $TMPDIR/show.py executed/burleigh-2023/reproduce_burleigh_2023.ipynb 176 220 >$TMPDIR/e.txt; wc -c $TMPDIR/?.txt attempts/burleigh-2023-01.yaml; head -c 50000 $TMPDIR/a.txt
```

**Agent calls Bash**

```bash
cat entries/burleigh-2023/burleigh.py
```

```
<persisted-output>
Output too large (43.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b964fc67-725c-4cd1-ab23-501baba45062/tool-results/bmet6gkzv.txt

Preview (first 2KB):
 43971 /tmp/claude-1001/a.txt
 42575 /tmp/claude-1001/b.txt
 66176 /tmp/claude-1001/c.txt
 47591 /tmp/claude-1001/d.txt
 40519 /tmp/claude-1001/e.txt
126007 attempts/burleigh-2023-01.yaml
366839 total

##### 0 markdown 
# Reproducing Burleigh et al. (2023) from OpenNeuro ds004393

Paper. Burleigh L, Jiang X, Greening SG (2023). Fear in the mind's eye: the neural correlates of differential fear acquisition to imagined conditioned stimuli. Social Cognitive and Affective Neuroscience. [doi:10.1093/scan/nsac063](https://doi.org/10.1093/scan/nsac063).

Dataset. [OpenNeuro ds004393](https://openneuro.org/datasets/ds004393/versions/1.0.4), version 1.0.4, [doi:10.18112/openneuro.ds004393.v1.0.4](https://doi.org/10.18112/openneuro.ds004393.v1.0.4). The paper cites version 1.0.0. That version has no `participants.tsv`, which holds the ratings and the phase order that the 21 ratings claims need. The recordings and events are the same files in both (compared in the data check), so the newest version is used.

Claims. From `claims/burleigh-2023.yaml`, written from the full text in PubMed Central (PMC10036874) and its supplement. 52 claims are tested and 3 are blocked.
[... 5 more lines not kept]
```

```
<persisted-output>
Output too large (31.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b964fc67-725c-4cd1-ab23-501baba45062/tool-results/bcb5911v2.txt

Preview (first 2KB):
"""Loading and measures for OpenNeuro ds004393 (Burleigh et al. 2023, doi:10.1093/scan/nsac063).

Everything is read into memory from the addresses OpenNeuro gives for snapshot 1.0.4. Where a choice
comes from is said at each function: "claims file" means the criterion or Method R, S, F or M of
claims/burleigh-2023.yaml, which cites the paper; "data" means what the files themselves show.
"""
import gzip
import hashlib
import io
import json
import re
import time
import urllib.error
import urllib.request
import zlib
from concurrent.futures import ThreadPoolExecutor
[... 30 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 29000 $TMPDIR/a.txt
```

```
##### 0 markdown 
# Reproducing Burleigh et al. (2023) from OpenNeuro ds004393

Paper. Burleigh L, Jiang X, Greening SG (2023). Fear in the mind's eye: the neural correlates of differential fear acquisition to imagined conditioned stimuli. Social Cognitive and Affective Neuroscience. [doi:10.1093/scan/nsac063](https://doi.org/10.1093/scan/nsac063).

Dataset. [OpenNeuro ds004393](https://openneuro.org/datasets/ds004393/versions/1.0.4), version 1.0.4, [doi:10.18112/openneuro.ds004393.v1.0.4](https://doi.org/10.18112/openneuro.ds004393.v1.0.4). The paper cites version 1.0.0. That version has no `participants.tsv`, which holds the ratings and the phase order that the 21 ratings claims need. The recordings and events are the same files in both (compared in the data check), so the newest version is used.

Claims. From `claims/burleigh-2023.yaml`, written from the full text in PubMed Central (PMC10036874) and its supplement. 52 claims are tested and 3 are blocked.

Outside inputs. The right anterior insula (aIn) map is the overlap map of Greening et al. (2022), [NeuroVault collection 5138](https://neurovault.org/collections/5138/), image 437564. The MNI152 template, its brain mask and the Harvard-Oxford atlas are from TemplateFlow (tpl-MNI152NLin6Asym).

Method. Burleigh et al. (2022, doi:10.1177/09567976221086513) and Greening et al. (2022, doi:10.1038/s41598-022-05019-y), which the paper cites for its paradigm, mask and methods, are used where the paper leaves a step open. The claims file gives each method and the readings the paper allows. The main reading comes first and the others are run around it. Rows marked "shown" are extra checks that decide nothing. FSL is not a Python package, and PyMVPA 2.6.5 on PyPI does not build in a clean environment, so `feat_lite.py` and `burleigh.py` hold their steps, and say where each parameter comes from.

| Claim | Data | Status |
|---|---|---|
| fear-three-way-interaction | dataset | tested |
| fear-percept-by-phase | dataset | te
[... 400 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29001 $TMPDIR/a.txt
```

```
check that.

##### 15 code ['sanity']
def sequence(s, t, source):
    """The 72 trigger groups of a person's phase, from the SCR file or from the events file."""
    out = []
    for r in range(1, 7):
        if source == "events":
            e = b.run_events(ev, s, t, r, recovered=False)
            out += [0] * 12 if e is None else [b.TRIGGER_GROUP[c] for c in e.trial_type]
        else:
            o = next((o for o in scr if (o["sub"], o["task"], o["run"]) == (s, t, r)), None)
            out += list(o["group"]) if o is not None and len(o["group"]) == 12 else [-1] * 12
    return np.array(out)
missing = [(s, t) for s in people.index for t in b.PHASES if (n_trials[s, t] == 8).all()]
for s, t in missing:
    own_seq = sequence(s, t, "scr")
    if (own_seq < 0).all():
        print(f"sub-{s:02d} {t}: no SCR file, so nothing to match")
        continue
[... 174 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 29000 $TMPDIR/b.txt
```

```
##### 24 code ['finding-scr-triggers']
# The SCR sidecar calls six columns unused; four of them are triggers.
o = next(x for x in scr if (x["sub"], x["task"], x["run"]) == (1, "ImAcq", 1))
e = ev[(ev["sub"] == 1) & (ev.task == "ImAcq") & (ev.run == 1)]
print(b.get(files["sub-01/func/sub-01_task-ImAcq_run-01_recording-scr_physio.json"]["urls"][0]).decode().replace("\n", " ")[:330])
print(pd.DataFrame(dict(cue=o["cue"].round(2), trigger_column=o["group"] + 1, onset=e.onset.round(2).values, code=e.trial_type.values,
                        meaning=[b.CODES[c] for c in e.trial_type])).to_string(index=False))
print("Column 7 rises at", o["shock"].round(2), "s, 4 s after the onsets of code 1")
>>> {     "SamplingFrequency": 2000,      "Type": "Fear in the Mind's Eye - EDA",      "Columns": [         "scr",          "unused channels",          "unused channels",          "unused channels",          "unused channels",          "unused channels",          "unused channels"     ],      "StartTime": 0,      "scr": {         "U
   cue  trigger_column  onset  code     meaning
  2.04               5   4.03     5 imagine CS-
 20.05               3  22.05     1   CS+ shock
 38.08               5  40.08     4    view CS-
 56.10               4  58.10     3 imagine CS+
 74.11               5  76.11     5 imagine CS-
 92.13               4  94.13     2    view CS+
110.15               4 112.14     3 imagine CS+
128.16               4 130.16     2    view CS+
146.18               3 148.18     1   CS+ shock
164.21               5 166.21     5 imagine CS-
[... 448 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29001 $TMPDIR/b.txt
```

```
537 0.0897 -0.3150
   all 31    imagine CS+, visual phase against view CS+, imagery phase 31  3.0000  2.6129  0.3871  1.1843 0.2456  0.2127
   all 31     imagine CS-, visual phase against view CS-, visual phase 31  1.7742  1.9355 -0.1613 -1.3056 0.2016 -0.2345
   all 31    view CS-, visual phase against imagine CS-, imagery phase 31  1.9355  1.9677 -0.0323 -0.1260 0.9006 -0.0226
   all 31 imagine CS-, imagery phase against imagine CS-, visual phase 31  1.9677  1.7742  0.1935  0.7567 0.4551  0.1359
 
>>> <Figure size 700x385 with 1 Axes> [PNG]

##### 71 markdown 
**Result: reproduced.** None of the five pairs differs. The smallest p is 0.16 (conditioned CS+, visual against imagery phase, -0.59 points), and the other four differences are between -0.04 and 0.33 points. With all 31 people the smallest p is 0.090.

##### 72 markdown 
### fear-full-sample

> With all 31 participants, the ANOVA on self-reported fear leads to the same inferences as with the 27.

Results, Self-report ratings of fear, paragraph 1; Supplementary 2.2.4, table of ANOVA results with all participants.

##### 73 code ['claim:fear-full-sample']
a = fear["all 31"].copy()
[... 216 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 29000 $TMPDIR/c.txt
```

```
##### 90 markdown 
**Result: reproduced.** None of the six pairs has p below 0.05. The smallest are 0.056 (imagery phase, CS+ 0.44 above CS-) and 0.075 (CS-, imagery against visual phase), the paper's values. The CS- of the imagery phase is the lower of the two (4.67 against 5.19), as in Table S2 and not as the text says.

##### 91 markdown 
### vividness-no-effects

> Imagery vividness does not depend on CS type, phase or their interaction.

Results, Self-report ratings of imagery effort and vividness, paragraph 2; Supplementary 2.3.

##### 92 code ['claim:vividness-no-effects']
for k, p in readings.items():
    print(k)
    print(b.within_anova(square(p, "vivid"), ["CS type", "phase"]).round(4).to_string())
    print("means:", p[[c for c in S2 if "vivid" in c]].mean().round(2).to_dict(), "\n")
plot_pairs([("ImAcq_vivid_Cspi", "ImAcq_vivid_Csmi"), ("VisAcq_vivid_Cspi", "VisAcq_vivid_Csmi"), ("ImAcq_vivid_Cspi", "VisAcq_vivid_Cspi"), ("ImAcq_vivid_Csmi", "VisAcq_vivid_Csmi")], "Imagery vividness, 27 people")
>>> 27 people
                      F  df       p  contrast
effect                                       
CS type          0.0536  26  0.8187   -0.0370
[... 327 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29001 $TMPDIR/c.txt | head -c 29000
```

```
lse None)
            a.errorbar(i * 2.4 + k + .35, x.mean(), x.std() / len(x) ** .5 * 2.07, fmt="o", color=INK, ms=4)
            a.plot(i * 2.4 + k + .5, S7[f"{t} {v} {c}"][0], "_", color=GREEN, ms=12, mew=2, label="paper's mean" if i + k == 0 else None)
    a.set(xticks=[.5, 2.9], xticklabels=["imagine", "view"], title=f"SCR, {name} phase (n = {m[t + ' view CS+'].notna().sum()})")
ax[0].set_ylabel("Mean SCR (√µS)")
ax[1].legend(*ax[0].get_legend_handles_labels(), fontsize=7.5, loc="upper left", bbox_to_anchor=(1, 1))
fig.tight_layout()
plt.show()
print("Largest value plotted", round(m.max().max(), 2), "; none is outside the axes")
>>>                                                   reading  n       F      p  conditioned  other  imagine_minus_view_imagery  imagine_minus_view_visual
main: epoch onset, first and last CS- out, root per trial 21  6.8494 0.0165       0.0812 0.0297                      0.0178                    -0.0634
                                     S1 (b): from the cue 21  0.4809 0.4960       0.0410 0.0204                      0.0058                    -0.0194
                          S2 (b): first and last CS- kept 21  9.7129 0.0054       0.0786 0.0222                      0.0205                    -0.0558
                                 S3 (b): root of the mean 21  5.5636 0.0286       0.1234 0.0341                      0.0273                    -0.1067
                                  the same, forwards only 21 10.4993 0.0041       0.0898 0.0193                      0.0179                    -0.0613
                                             50 ms median 21  6.8570 0.0165       0.0916 0.0273                      0.0192                    -0.0658
                                               unfiltered 21  1.5961 0.2210       0.0516 0.0232                      0.0078                    -0.0434
                                              10 ms means 21  5.7664 0.0262       0.0878 0.0268                      0.0189                    -0.
[... 288 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +58001 $TMPDIR/c.txt
```

```
S3 (b): root of the mean ImAcq imagine CS+ against VisAcq imagine CS+ 21  0.3939  0.2252  0.1687  3.8361 0.0010  0.8371
                                  the same, forwards only ImAcq imagine CS+ against VisAcq imagine CS+ 21  0.2938  0.1964  0.0973  2.7855 0.0114  0.6078
                                             50 ms median ImAcq imagine CS+ against VisAcq imagine CS+ 21  0.2343  0.1177  0.1166  3.4717 0.0024  0.7576
                                               unfiltered ImAcq imagine CS+ against VisAcq imagine CS+ 21  1.0275  1.0277 -0.0003 -0.0024 0.9981 -0.0005
                                              10 ms means ImAcq imagine CS+ against VisAcq imagine CS+ 21  0.3689  0.2807  0.0883  2.0233 0.0566  0.4415
                                            low-pass 5 Hz ImAcq imagine CS+ against VisAcq imagine CS+ 21  0.2427  0.1247  0.1181  3.5711 0.0019  0.7793
                                            low-pass 1 Hz ImAcq imagine CS+ against VisAcq imagine CS+ 21  0.2130  0.1093  0.1037  3.0835 0.0059  0.6729
                                          1 s moving mean ImAcq imagine CS+ against VisAcq imagine CS+ 21  0.2052  0.1069  0.0983  2.8995 0.0089  0.6327
                              with the two recovered sets ImAcq imagine CS+ against VisAcq imagine CS+ 23  0.3133  0.1453  0.1681  2.9702 0.0071  0.6193
                                        everyone with SCR ImAcq imagine CS+ against VisAcq imagine CS+ 24  0.2459  0.1498  0.0961  3.2037 0.0039  0.6540
 
>>> <Figure size 700x165 with 1 Axes> [PNG]

##### 133 markdown 
**Result: reproduced.** The difference is 0.116, t(20) = 3.66, p = 0.0015, and S2 (b) and S3 (b) agree. From the cue, S1 (b), p is 0.086. Without a filter there is no difference (p = 0.998), and with 10 ms means p is 0.057. The other filters give 0.011 or less. This outcome rests on an assumption (see the record).

##### 134 markdown 
### scr-other-pairs-not-different

> The other pairs of conditions do not differ in SCR. In particu
[... 83 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 29000 $TMPDIR/d.txt
```

```
##### 140 markdown 
### scr-bayes-acquisition

> Bayes factors give strong evidence for a differential SCR acquired to imagined stimuli (BF10 of 12.56) and substantial evidence for one acquired to viewed stimuli (8.54).

Results, Bayes analysis SCR data, paragraph 1; Supplementary 2.5.6.

##### 141 code ['claim:scr-bayes-acquisition']
d = scr_pairs([('ImAcq imagine CS+', 'ImAcq imagine CS-'), ('VisAcq view CS+', 'VisAcq view CS-')])
d["BF10"] = [b.bf10(t, n) for t, n in zip(d.t, d.n)]
d["paper"] = [12.56, 8.54] * (len(d) // 2)
show(d[["people", "test", "n", "t", "BF10", "paper"]])
fig, ax = plt.subplots(figsize=(6, 1.9))
for i, v in enumerate([12.56, 8.54]):
    ax.plot([v * .9, v * 1.1], [i, i], color=ORANGE, lw=9, alpha=.5, label="paper, 10% either way" if i == 0 else None)
    q = d.iloc[i::2]
    ax.scatter(q["BF10"][1:4], [i - .15] * 3, color=BLUE, s=30, label="other readings" if i == 0 else None)
    ax.scatter(q["BF10"][:1], [i + .15], color=INK, s=50, label="main reading" if i == 0 else None)
ax.axvline(3, color=GREY, lw=1, ls="--")
ax.set(xscale="log", ylim=(-.5, 1.6), yticks=[0, 1], yticklabels=[s.split(" against")[0] for s in d.test[:2]], xlabel="BF10 (log scale; dashed: the criterion's bound)", title="Bayes factors, SCR to CS+ against CS-")
[... 329 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29001 $TMPDIR/d.txt
```

```
ain maps

##### 164 code 
def slices(g, cuts, title, peaks=()):
    """Axial slices of the group z map (significant clusters in color) on the template; printed peaks as crosses."""
    fig, ax = plt.subplots(1, len(cuts), figsize=(2.2 * len(cuts), 2.9))
    sig = np.zeros(g["z"].shape, bool)
    for c in b.significant(g):
        sig |= c["voxels"]
    step = np.sign(space.affine[0, 0])
    for a, z in zip(np.atleast_1d(ax), cuts):
        k = space.voxel((0, 0, z))[2]
        bg, zz = (np.where(space.brain, space.t1, np.nan)[:, :, k], np.where(sig, g["z"], np.nan)[:, :, k])
        ext = (-91, 91, -127, 91)
        turn = (lambda q: q.T) if step > 0 else (lambda q: q[::-1].T)
        a.imshow(turn(bg), origin="lower", cmap="gray", extent=ext)
        im = a.imshow(turn(np.where(g["mask"], 0, 1)[:, :, k].astype(float) * np.where(space.brain[:, :, k], 1, np.nan)), origin="lower", cmap="Blues", alpha=.25, extent=ext, vmin=0, vmax=1)
        im = a.imshow(turn(zz), origin="lower", cmap="YlOrRd", vmin=1.5, vmax=4.5, extent=ext)
        for p in peaks:
            if abs(p[2] - z) <= 6:
[... 179 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 29000 $TMPDIR/e.txt
```

```
##### 176 markdown 
**Result: reproduced.** There is no significant cluster. The largest has 405 voxels (P = 0.64), where 1333 would be needed. The other readings have none either.

##### 177 markdown 
### no-difference-visual-vs-imagery-acquisition

> Differential activity (CS+ against CS-) does not differ significantly between visual acquisition and imagery acquisition.

Results, Differences in differential activity for visual acquisition vs imagery acquisition.

##### 178 code ['claim:no-difference-visual-vs-imagery-acquisition']
g = {}
for sign, name in ((1, "visual above imagery acquisition"), (-1, "imagery above visual acquisition")):
    print(name, ", whole brain:")
    g[name] = table("VisAcq", "view", sign=sign, minus=("ImAcq", "imagine"))["main model"]
    print(name, ", right aIn ROI (variant):")
    table("VisAcq", "view", sign=sign, minus=("ImAcq", "imagine"), roi=space.ain)
fig, ax = plt.subplots(1, 2, figsize=(8, 2.4), sharey=True)
for a, (n, x) in zip(ax, g.items()):
    a.bar(range(1, 11), ([c["size"] for c in x["clusters"]] + [0] * 10)[:10], color=BLUE, width=.7)
[... 363 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29001 $TMPDIR/e.txt
```

```
0.870            0 of 4
 
>>> <Figure size 700x340 with 1 Axes> [PNG]

##### 208 markdown 
No amygdala result is below 0.05 under any reading. In the insula the trained-on-imagery results sit on either side of it, at P = 0.067 and 0.022, and both cross it under one or more other readings. Moving the ROI by 1 mm, a plausible error of registration, moves accuracy by up to 1.7 points. The first stays above 0.05 in all six directions, and the second crosses it in three of six.

The first version of this section said that earlier versions of the pipeline had changed no outcome. That was not shown, and it is withdrawn. This table takes its place. One cause of differences between runs was found and removed. When all training trials of a person are at the cost bound, the classifier's offset is fixed only to a range, and a rounding error could move it from the middle, where LIBSVM puts it, to one end. Noise of 0.001 SD now moves the accuracy by 0.4 points at most.

##### 209 markdown 
## Blocked claims

habituation-imagery-conjunction. The habituation runs have BOLD files for all 31 people, but no events file is named for them. Trial types are known only for the eight person-phases whose habituation events are filed as acquisition events, three people in the imagery phase (sub-29, 30, 31) and five in the visual phase (sub-24, 26, 28, 31, 32). Only sub-31 has both, and the conjunction needs both phases in a group. The onsets are the same in all 54 such files, so for the other people only the trial types are missing. Some of these people share an order (sub-30 and sub-31 in the imagery phase, sub-31 and sub-32 in the visual phase, and sub-26 visual with sub-29 imagery), but that cannot fill the gaps, as sub-26 and sub-28 have the same acquisition order in the imagery phase and different habituation orders in the visual phase. SCR was recorded in the acquisition runs only, so there are no triggers for these runs. A map of three and five people would be possible and would not be
[... 111 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; f=attempts/burleigh-2023-01.yaml; grep -n "^[a-z_]*:" $f; grep -n "^verifications" $f; awk '/^findings:/,0' $f | head -c 29000
```

```
Fri Jan  1 22:45:21 UTC 2027
1:schema_version: 3
2:id: burleigh-2023-01
3:datasets:
9:paper: doi:10.1093/scan/nsac063
10:date: 2027-01-01
11:entry: burleigh-2023
12:provenance:
23:inputs:
30:outcomes:
1071:findings:
1240:verifications:
1240:verifications:
findings:
- kind: metadata_error
  about: data
  severity: critical
  statement: Two SCR files hold another run's recording. sub-03 ImAcq run 2 is identical to run 3, and
    sub-14 VisAcq run 3 is identical to run 4. The shock triggers in them are at the other run's times.
    The recordings that belong under those names are not in the dataset.
[... 455 more lines not kept]
```

**Agent calls Bash**

```bash
f=attempts/burleigh-2023-01.yaml; awk '/^verifications:/,0' $f | head -c 29500
```

```
verifications:
- date: '2027-01-01'
  kind: agent
  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
  reviewed: The first executed notebook with the conclusion cells and the summary removed, the helper
    modules and the claims file, with the paper's full text. The verifier had no attempt record. It read
    the archive's file list, README and CHANGES files, the small events files and the run-01 BOLD sidecars,
    and did not re-run the notebook. Its report is transcripts/burleigh-2023/verifier-1-report.md. The
    attempt changed afterwards, as each response says.
  results:
  - claim: fear-three-way-interaction
    agrees: true
    outcome: reproduced
    reason: 'F(1,26)=7.24, p=.012; all 31: p=.004. Conditioned differences 2.70 and 2.04, against 1.44
      and 1.30. (Problem 7) The 27 people were found by fitting Table S2, not from SCR quality, so agreement
      with the printed rating means is partly built in. The F, t, order and Bayes results do not enter
      the fit directly, and they also match.'
    response: No change to the test. The notebook now says that the agreement of the means is built in,
      and a new table of each person's shock response and noise shows that the SCR supports the choice
      in part.
[... 394 more lines not kept]
```

**Agent calls Bash**

```bash
f=attempts/burleigh-2023-01.yaml; head -c 29000 $f
```

```
schema_version: 3
id: burleigh-2023-01
datasets:
- archive: openneuro
  id: ds004393
  version: 1.0.4
  doi: 10.18112/openneuro.ds004393.v1.0.4
  relation: primary
paper: doi:10.1093/scan/nsac063
date: 2027-01-01
entry: burleigh-2023
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-6
    protocol: pilot-21
  runner:
[... 438 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,400p entries/burleigh-2023/burleigh.py | head -c 29500
```

```
"""Loading and measures for OpenNeuro ds004393 (Burleigh et al. 2023, doi:10.1093/scan/nsac063).

Everything is read into memory from the addresses OpenNeuro gives for snapshot 1.0.4. Where a choice
comes from is said at each function: "claims file" means the criterion or Method R, S, F or M of
claims/burleigh-2023.yaml, which cites the paper; "data" means what the files themselves show.
"""
import gzip
import hashlib
import io
import json
import re
import time
import urllib.error
import urllib.request
import zlib
from concurrent.futures import ThreadPoolExecutor

import nibabel as nib
import numba as nb
import numpy as np
[... 380 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/burleigh-2023/verifier-1-report.md; cat transcripts/burleigh-2023/author-revise-1-report.md; ls attempts | head -5; grep -ln "^- round: 2" attempts/*.yaml | head -3; git status --short | head
```

```
## Verifier report, round 1: burleigh-2023 (ds004393 v1.0.4)

My tally over the 55 claims in the claims file is 38 reproduced, 3 partially reproduced, 11 not reproduced and 3 blocked.

"(A)" marks an outcome that rests on an assumption, because readings differ or because of the SCR filter. All SCR outcomes are (A).

### A. Outcomes

**Ratings** (27 people; cells 24–68)

| Claim | Outcome | Reason |
|---|---|---|
| fear-three-way-interaction | reproduced | F(1,26)=7.24, p=.012; all 31: p=.004. Conditioned differences 2.70 and 2.04, against 1.44 and 1.30. |
| fear-percept-by-phase | reproduced | F=17.56, p=.0003; all 31: p<.001. Direction correct. |
| fear-cs-main-effect | reproduced | F=39.90, p<.001; same in all 31. |
| fear-imagery-acquisition | reproduced | t=6.11; means 4.52 and 1.81. |
| fear-visual-acquisition | reproduced | t=4.79; means 3.93 and 1.89. |
| fear-imagery-to-view-generalization | reproduced | t=3.54; means 2.81 and 1.37. |
| fear-view-to-imagery-generalization | reproduced | t=3.51; means 3.15 and 1.85. |
| fear-visual-phase-view-vs-imagine | reproduced | p=.0523 in the 27, who decide. All 31 give p=.019. |
[... 180 more lines not kept]
```

**Agent**

I've read the report, the notebook and most of the record. One statement I need to check first is that the filter was chosen before its results were seen. The round 1 transcript should settle it.

**Agent calls Bash**

```bash
cd transcripts/burleigh-2023; grep -n -i "butterworth\|band-pass\|bandpass\|median filter\|PMC13021123\|PMC8770773\|before its results\|before seeing" author-revise-1.md | cut -c1-420 | head -80
```

```
1030: "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC8770773/",
1048: "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC13021123/",
1074: "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC13021123/",
1075: "prompt": "Copy verbatim, in full and without splitting, the whole paragraph that contains \"band-pass filter\". Also copy the sentences about who was excluded as non-responders or noisy, and about the auditory cue and which onset (cue or CS) the SCR is measured from."
1103:mkdir -p $TMPDIR/lit; cd $TMPDIR/lit; for p in PMC8770773 PMC13021123; do curl -sS -m 50 -A research-client -o $p.xml "https://www.ebi.ac.uk/europepmc/webservices/rest/$p/fullTextXML"; ls -l $p.xml; sed 's/<[^>]*>/ /g' $p.xml | tr -s ' \n' ' ' > $p.txt; done
1104:grep -o -i ".\{300\}\(band-pass\|low-pass\|filter employing\).\{400\}" *.txt | head -8
1105:echo ----; grep -o -i ".\{500\}0\.02.\{300\}" PMC8770773.txt | head -3
1106:echo ----; grep -o -i ".\{250\}\(motion param\|motion regress\|temporal deriv\|motion correction\|normali[sz]ed\|z-scor\|univariate signal\|functional space\|PyMVPA\).\{300\}" PMC8770773.txt | head -14
1118:cd  (curl -sS -m 55 -A research-client -o $TMPDIR/lit/g.xml "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8770773/fullTextXML"; ls -l $TMPDIR/lit/g.xml) &
1127:# preprocessed with a band-pass filter employing a first-order Butterworth filter and cutoff frequencies of 5 Hz and
1130:BAND = "band-pass 0.01 to 5 Hz"
1137:        sos = signal.butter(1, (.01, f), "bandpass", fs=SCR_HZ, output="sos")
1138:        sig[BAND if f == 5 else f"band-pass 0.01 to {f:g} Hz"] = signal.sosfiltfilt(sos, x)[::20], 100
1257:# smoothed with a median filter over 50 samples" at 1 kHz, but scored other windows. It is shown: 50 ms here too.
1346:band-pass 0.01 to 0.5 Hz     shock med 1.267 quiet med -0.001 quiet>.02 25% auc 0.950
1347:band-pass 0.01 to 1 Hz       shock med 1.357 quiet med -0.000 quiet>.02 26% auc 0.951
1348:band-pass 0.01 to 10 Hz      shock med 1.489 quiet med 0.011 q
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
f=attempts/burleigh-2023-01.yaml; python3 - <<'E'
import yaml
d=yaml.safe_load(open('attempts/burleigh-2023-01.yaml'))
for o in d['outcomes'][29:]:
    print('\n##',o['claim'],o['outcome'],o.get('blocked_by'),o.get('assumed'),o.get('measured'),o.get('seed_sensitive'));print(o.get('notes'));
    for x in o.get('deviations',[]): print('  -',x[:260])
r=d['verifications'][0]; print({k:v for k,v in r.items() if k!='results'}); 
for x in r['results'][-13:]: print(x)
E
```

```
Exit code 1
Traceback (most recent call last):
  File "<stdin>", line 2, in <module>
FileNotFoundError: [Errno 2] No such file or directory: 'attempts/burleigh-2023-01.yaml'
```

**Agent calls Bash**

```bash
sed -n 401,700p entries/burleigh-2023/burleigh.py; grep -n "verifications\|findings" -A25 tools/entry.py | grep -n "agrees\|round\|finding\|reviewed" | head -40; grep -l "severity: critical" attempts/*.yaml | xargs grep -l "^  findings:" | head -3
```

```
sed: can't read entries/burleigh-2023/burleigh.py: No such file or directory
grep: tools/entry.py: No such file or directory
grep: attempts/*.yaml: No such file or directory
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json,base64,os
nb=json.load(open('executed/burleigh-2023/reproduce_burleigh_2023.ipynb'))
d=os.environ['TMPDIR']+'/old'; os.makedirs(d,exist_ok=True)
for i,c in enumerate(nb['cells']):
    for k,o in enumerate(c.get('outputs',[])):
        if 'image/png' in o.get('data',{}): open(f'{d}/{i}_{k}.png','wb').write(base64.b64decode(o['data']['image/png']))
print(os.listdir(d))
E
ls executed/burleigh-2023; git check-ignore executed
```

```
Exit code 1
Traceback (most recent call last):
  File "<stdin>", line 2, in <module>
FileNotFoundError: [Errno 2] No such file or directory: 'executed/burleigh-2023/reproduce_burleigh_2023.ipynb'
ls: cannot access 'executed/burleigh-2023': No such file or directory
```

**Agent**

The `cd` persisted, so I'm going back to the repo root and rerunning those.

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import yaml
d=yaml.safe_load(open('attempts/burleigh-2023-01.yaml'))
for o in d['outcomes'][29:]:
    print('\n##',o['claim'],o['outcome'],o.get('blocked_by'),o.get('assumed'),o.get('measured'),o.get('seed_sensitive'));print(o.get('notes'));
    for x in o.get('deviations',[]): print('  -',x[:200])
r=d['verifications'][0]; print({k:v for k,v in r.items() if k!='results'}); 
for x in r['results'][-13:]: print(x)
E
```

```
<persisted-output>
Output too large (41.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b964fc67-725c-4cd1-ab23-501baba45062/tool-results/bve0zlask.txt

Preview (first 2KB):
## scr-imagined-csplus-between-phases reproduced None True None None
The difference is 0.116, t(20) = 3.66, p = 0.0015, and S2 (b) and S3 (b) agree. From the cue, S1 (b), p is 0.086. Without a filter there is no difference (p = 0.998), and with 10 ms means p is 0.057. The other filters give 0.011 or less. For the authors, was the SCR filtered as in Burleigh et al. (2022) before the peaks were taken.
  - SCR filter, assumed. The paper names none (SCR collection and analysis). The stored signal has scanner noise so large that the unfiltered peak measure follows the noise. The filter is taken from Burle
  - 21 to 23 of the paper's 27 people. sub-30, sub-31 and sub-32 have no SCR files, and the acquisition events are missing for sub-24 and sub-26 (visual phase) and sub-29 (imagery phase).
  - Two runs are left out because their SCR files hold another run (sub-03 imagery run 2, sub-14 visual run 3), and sub-25 imagery run 1 is missing. In four joined files the last 12 trials are used, which
  - The paper does not name the four people it leaves out, and neither does the dataset. They are taken to be sub-05, sub-07, sub-19 and sub-28, the only four whose removal gives all 32 means and SDs of S

## scr-other-pairs-not-different partially_reproduced None True None None
One of the nine pairs differs in the main reading, the imagined CS- between phases (0.045 larger in the imagery phase, p = 0.040). The conditioned CS+ does not differ between phases (-0.012, p = 0.75). The next smallest p is 0.056, for the generalized CS+ (-0.087). Under S3 (b) two pairs have p below 0.05 (0.038 and 0.018), under S1 (b) and S2 (b) none. Nine tests without a correction make one such p likely by chance. For the authors, was the SCR filtered as in Burleigh et al. (20
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 401,700p entries/burleigh-2023/burleigh.py; grep -n "agrees\|\"findings\"\|'findings'" tools/*.py | head -40; for f in $(grep -l "severity: critical" attempts/*.yaml); do python3 - $f <<'E'
import yaml,sys
d=yaml.safe_load(open(sys.argv[1]))
v=d.get('verifications',[])
if len(v)>1 and v[1].get('findings'):
    print(sys.argv[1], {k:x for k,x in v[1].items() if k!='results'}); print(v[1]['results'][0])
E
done | head -c 6000
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import json,base64,os
nb=json.load(open('executed/burleigh-2023/reproduce_burleigh_2023.ipynb'))
d=os.environ['TMPDIR']+'/old'; os.makedirs(d,exist_ok=True)
for i,c in enumerate(nb['cells']):
    for k,o in enumerate(c.get('outputs',[])):
        if 'image/png' in o.get('data',{}): open(f'{d}/{i}_{k}.png','wb').write(base64.b64decode(o['data']['image/png']))
print(sorted(os.listdir(d)))
E
ls executed/burleigh-2023; git check-ignore executed; sed -n 1020,1125p transcripts/burleigh-2023/author-revise-1.md | cut -c1-2500
```

**Agent calls Bash**

```bash
cd  sed -n 1225,1400p transcripts/burleigh-2023/author-revise-1.md | cut -c1-1800
```

```
<persisted-output>
Output too large (35.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b964fc67-725c-4cd1-ab23-501baba45062/tool-results/b5n9r5is8.txt

Preview (first 2KB):
            look = sample_view(mean, np.linalg.inv(im.affine) @ G)
        else:
            to_run = ref.fit(mean, start=np.linalg.inv(im.affine) @ ref_affine)
        A = to_run @ np.linalg.inv(ref_affine) @ G         # template mm to this run's voxels
        sigma = fl.FWHM / 2.3548 / fl.VOX
        weight = ndi.gaussian_filter(mask.astype("f4"), sigma)[mask]
        Y = np.stack([ndi.gaussian_filter(np.where(mask, D[..., k], 0), sigma)[mask] / weight for k in range(T)])
        Y *= 10000 / Y.mean()                              # grand-mean scaling
        level = Y.mean(0)
        H = fl.highpass_matrix(T, fl.HP_SIGMA / fl.TR).astype("f4")
        Y = H @ (Y - level)
        onsets, tt = ev[run].onset.values, ev[run].trial_type.values
        motion = H @ (par - par.mean(0))
        cover = fl.sample(mask, A, mm)
        valid &= cover > .5
        for m in MODELS:
[... 23 more lines not kept]
```

````
['102_1.png', '105_1.png', '108_1.png', '10_1.png', '111_1.png', '114_1.png', '117_1.png', '120_1.png', '123_1.png', '126_1.png', '129_1.png', '132_1.png', '135_2.png', '138_1.png', '141_1.png', '144_1.png', '149_3.png', '152_3.png', '155_3.png', '158_3.png', '15_3.png', '161_5.png', '166_2.png', '169_2.png', '172_3.png', '175_2.png', '178_5.png', '183_4.png', '186_4.png', '189_4.png', '18_1.png', '192_4.png', '195_5.png', '198_5.png', '19_1.png', '201_5.png', '204_5.png', '207_1.png', '20_1.png', '21_1.png', '33_1.png', '43_1.png', '46_1.png', '49_1.png', '52_1.png', '55_1.png', '58_1.png', '61_1.png', '64_1.png', '67_1.png', '70_1.png', '73_1.png', '76_1.png', '79_1.png', '82_1.png', '86_1.png', '89_1.png', '8_0.png', '8_1.png', '92_1.png', '95_1.png', '98_1.png']
reproduce_burleigh_2023.ipynb
result.json
executed
Result: the fetched text is not kept.

**Agent**

1 Hz looks like common practice for SCR recorded in the scanner with BIOPAC equipment. I'll confirm that in the source texts before citing it.

**Agent calls WebFetch**

```json
{
 "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC8770773/",
 "prompt": "Quote verbatim every sentence on how skin conductance (SCR) was recorded and processed, including any filter, smoothing, resampling or software. Say explicitly if no filter is named. Also quote sentences on noisy SCR exclusions."
}
```

**Agent calls WebFetch**
[... 90 more lines not kept]
````

````
```bash
cd  grep -rn "verifications" docs/agents/author-revise* 2>/dev/null | head; ls docs/agents; grep -n "def check\|agrees\|outcome_" tools/entry.py | head -40; python tools/entry.py check entries/burleigh-2023 | tail -5; python3 - <<'E'
import json
nb=json.load(open("entries/burleigh-2023/reproduce_burleigh_2023.ipynb"))
print(nb['metadata'],nb['nbformat'],nb['nbformat_minor'],nb['cells'][5].keys())
E
```

```
motion correction parameters, and motion censoring regressors for any volume with &gt; 0.9 mm framewise displacement 104 using the fsl_motion_outliers function. As noted previously we also modelled CS+ reinforced (i.e., shock) trials and the first and last CS− trials as two separate regressors that were not used in higher-level analyses (they were modelled similar to the conditions of interest). A second-level analysis was performed in order to combine contrast estimates from the first level separately for each experimental phase (e.g., the conditioning phase) for each participant. This was completed using a fixed effect
motion correction parameters, and motion censoring regressors (the same as described in the main level 1 analysis). Functional retinotopic localizer At the end of day two, all participants completed two functional retinotopic localizer runs: one polar angle, and one eccentricity run 112 , 113 . Both functional localizers involved a flickering checkerboard (5 Hz), the polar angel localizer used a rotating wedge and the eccentricity localizer used an expanded annulus. Each localizer run involved ten cycles, with 25 fMRI volumes per cycle (volumes were 1.2 s). The maximum visual angle reach by both the wedge and the annulus

 that a classifier trained to discriminate between visual objects such as line patches or letters, can be used to quantify participants degree of visual imagery 33 , 34 , 63 or the focus of their visual attention 85 , 119 , 120 . For the conditioning phase, we used MVCC to identify whether when participants were asked to
[... 163 more lines not kept]
````

**Agent calls Bash**

```bash
sed -n 1125,1224p transcripts/burleigh-2023/author-revise-1.md | cut -c1-1500; grep -n "low-pass 5 Hz\|5 Hz" transcripts/burleigh-2023/verifier-1-report.md | head
```

```
'''# The paper names no filter. Burleigh et al. (2022, doi:10.1177/09567976221086513), its experiment with the same
# trial structure, recorder and scoring rule, does ("Skin conductance monitoring"): "The whole time series was
# preprocessed with a band-pass filter employing a first-order Butterworth filter and cutoff frequencies of 5 Hz and
# 0.01 Hz, respectively ... Finally, the size of the time-series signal was reduced to 100 Hz." It is the assumed
# filter. It does not say if the filter ran forwards only, so both are kept: forwards and backwards is the main one.
BAND = "band-pass 0.01 to 5 Hz"
FILTERS = (BAND, "the same, forwards only", "none", "10 ms means", "low-pass 5 Hz", "low-pass 1 Hz", "1 s moving mean")
UPPER = (.5, 1, 2, 3, 5, 10, 20)      # upper cut-offs tried, Hz, with everything else as in BAND
''')
rep('''           "1 s moving mean": (np.convolve(y, np.ones(100) / 100, "same"), 100), "above 1 Hz only": (fast, SCR_HZ)}
''','''           "1 s moving mean": (np.convolve(y, np.ones(100) / 100, "same"), 100), "above 1 Hz only": (fast, SCR_HZ)}
    for f in UPPER:
        sos = signal.butter(1, (.01, f), "bandpass", fs=SCR_HZ, output="sos")
        sig[BAND if f == 5 else f"band-pass 0.01 to {f:g} Hz"] = signal.sosfiltfilt(sos, x)[::20], 100
        if f == 5:
            sig["the same, forwards only"] = signal.sosfilt(sos, x - x[:SCR_HZ].mean())[::20], 100
''')
rep('''                row[name, onset] = s[a + hz:a + 6 * hz].max() - s[a:a + hz].mean()      # claims file, Method S
''','''                row[name, onset] = s[a + hz:a + 6 * hz].max() - s[a:a + hz].mean()      # claims file, Method S
            # the same measure from the shock (4 s after the epoch onset), and in the quiet end of each trial
[... 81 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 27000 /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b964fc67-725c-4cd1-ab23-501baba45062/tool-results/bve0zlask.txt
```

```
## scr-imagined-csplus-between-phases reproduced None True None None
The difference is 0.116, t(20) = 3.66, p = 0.0015, and S2 (b) and S3 (b) agree. From the cue, S1 (b), p is 0.086. Without a filter there is no difference (p = 0.998), and with 10 ms means p is 0.057. The other filters give 0.011 or less. For the authors, was the SCR filtered as in Burleigh et al. (2022) before the peaks were taken.
  - SCR filter, assumed. The paper names none (SCR collection and analysis). The stored signal has scanner noise so large that the unfiltered peak measure follows the noise. The filter is taken from Burle
  - 21 to 23 of the paper's 27 people. sub-30, sub-31 and sub-32 have no SCR files, and the acquisition events are missing for sub-24 and sub-26 (visual phase) and sub-29 (imagery phase).
  - Two runs are left out because their SCR files hold another run (sub-03 imagery run 2, sub-14 visual run 3), and sub-25 imagery run 1 is missing. In four joined files the last 12 trials are used, which
  - The paper does not name the four people it leaves out, and neither does the dataset. They are taken to be sub-05, sub-07, sub-19 and sub-28, the only four whose removal gives all 32 means and SDs of S

## scr-other-pairs-not-different partially_reproduced None True None None
One of the nine pairs differs in the main reading, the imagined CS- between phases (0.045 larger in the imagery phase, p = 0.040). The conditioned CS+ does not differ between phases (-0.012, p = 0.75). The next smallest p is 0.056, for the generalized CS+ (-0.087). Under S3 (b) two pairs have p below 0.05 (0.038 and 0.018), under S1 (b) and S2 (b) none. Nine tests without a correction make one such p likely by chance. For the authors, was the SCR filtered as in Burleigh et al. (2022) before the peaks were taken.
  - SCR filter, assumed. The paper names none (SCR collection and analysis). The stored signal has scanner noise so large that the unfiltered peak measure follows the noise. The filter is taken from Bu
[... 160 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +27001 /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b964fc67-725c-4cd1-ab23-501baba45062/tool-results/bve0zlask.txt | cut -c1-900
```

```
s (smallest P = 0.38), nor does the ROI moved by 1 mm (0.29) or the choice of voxels by positive difference, as in Greening et al. (2022) (0.19).
  - FSL's steps are written again in Python (feat_lite.py), as FSL cannot be installed in the locked environment. This covers motion correction, smoothing, high-pass filter, prewhitening, fixed effects, F
  - 31 of the 32 T1 images cannot be downloaded, so each person's mean EPI is registered straight to the template with 12 parameters.
  - No slice-timing correction, as the files do not give the slice order.
  - 24 of the paper's 31 people. The acquisition events of the others are not in the dataset.
  - The SVM is a linear C-SVM written in numba with PyMVPA's default cost, as PyMVPA 2.6.5 on PyPI does not build in a clean environment. Kernel and cost are not stated in the paper (M4).
  - In the files the doubled CS- trials of the visual phase, and the first and last trials that are set aside, are imagined, where the paper says viewed. The set-aside trials are therefore imagine CS- tri

## mvpa-amygdala-no-visual-to-imagery-acquisition reproduced None None None None
Mean accuracy is 51.56%, P = 0.23 (five seeds 0.226 to 0.237). No reading finds classification above chance (smallest P = 0.093). None of the four amygdala tests does here, so this absence is no sign of the contrast between tests that the paper reports.
  - FSL's steps are written again in Python (feat_lite.py), as FSL cannot be installed in the locked environment. This covers motion correction, smoothing, high-pass filter, prewhitening, fixed effects, F
  - 31 of the 32 T1 images cannot be downloaded, so each person's mean EPI is registered straight to the template with 12 parameters.
  - No slice-timing correction, as the files do not give the slice order.
  - 24 of the paper's 31 people. The acquisition events of the others are not in the dataset.
  - The SVM is a linear C-SVM written in numba with PyMVPA's default cost, as PyMVPA 2.6.5 on PyPI does not bui
[... 41 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 29000 /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b964fc67-725c-4cd1-ab23-501baba45062/tool-results/b5n9r5is8.txt
```

```
look = sample_view(mean, np.linalg.inv(im.affine) @ G)
        else:
            to_run = ref.fit(mean, start=np.linalg.inv(im.affine) @ ref_affine)
        A = to_run @ np.linalg.inv(ref_affine) @ G         # template mm to this run's voxels
        sigma = fl.FWHM / 2.3548 / fl.VOX
        weight = ndi.gaussian_filter(mask.astype("f4"), sigma)[mask]
        Y = np.stack([ndi.gaussian_filter(np.where(mask, D[..., k], 0), sigma)[mask] / weight for k in range(T)])
        Y *= 10000 / Y.mean()                              # grand-mean scaling
        level = Y.mean(0)
        H = fl.highpass_matrix(T, fl.HP_SIGMA / fl.TR).astype("f4")
        Y = H @ (Y - level)
        onsets, tt = ev[run].onset.values, ev[run].trial_type.values
        motion = H @ (par - par.mean(0))
        cover = fl.sample(mask, A, mm)
        valid &= cover > .5
        for m in MODELS:
            X = H @ design(onsets, tt, T, m, motion)
            C = np.array([c + [0] * (X.shape[1] - 6) for c in CONTRASTS.values()], float)
            pe = np.linalg.pinv(X) @ Y
            W, nf = fl.whitening(Y - X @ pe, mask)
[... 430 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "^[a-z_A-Z]*=\|^def \|^import\|cmap\|for lbl" entries/burleigh-2023/feat_lite.py | head -40; which python python3 uv; ls $TMPDIR; python tools/entry.py --help | tail -20; grep -n "def cmd_\|timeout\|fresh\|stamp" tools/entry.py | head -40; grep -n "em dash\|rather" tools/*.py | head
```

```
17:import math
19:import numba as nb
20:import numpy as np
21:import SimpleITK as sitk
36:def _trilinear(v, M, pts, out):
64:def sample(vol, M, pts):
71:def _rotation(p):
125:def brain_mask(mean):
140:def _to_itk(a, affine):
150:def register(epi, mask, affine, template, template_mask, template_affine):
199:def highpass_matrix(T, sigma):
209:def _hrf(dt):
218:def regressor(onsets, duration, T, dt=.05, derivative=False):
231:def whitening(R, mask, smooth=1.3):
248:def gls(Y, X, C, W, nf):
267:def _flame(Y, S, ng):
306:def _outliers(Y, S, B, iterations=60):
356:def group_mean(Y, S, outliers=True, grid=45):
381:def smoothness(residuals, mask):
399:def cluster_p(k, z, volume, dlh):
[... 60 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import yaml
d=yaml.safe_load(open('claims/burleigh-2023.yaml'))
print({k:(v if k!='claims' else len(v)) for k,v in d.items() if k not in('checks',)}.__str__()[:9000])
for c in d['claims']:
    if c['id'].startswith('scr') : print('\n#',c['id'],'\n ',c.get('criterion'),c.get('expected'))
E
```

```
{'schema_version': 2, 'paper': 'doi:10.1093/scan/nsac063', 'claims': 55}

# scr-three-way-interaction 
  Method S. Reproduced when the three-way interaction has p < 0.05 and the CS+ minus CS- difference is larger for the conditioned modality than for the other (0.16 and 0.16 against 0.04 and 0.02 from Table S7). Readings S1 to S3, run by changing one detail of the main reading at a time. The outcome is the one all give; where they differ the main reading decides and the outcome is marked as resting on an assumption. None

# scr-percept-by-phase 
  Method S. Reproduced when the interaction has p < 0.05 and imagining minus viewing is larger in the imagery phase than in the visual phase (the direction is from Table S7). Readings as in scr-three-way-interaction. None

# scr-cs-main-effect 
  Method S. Reproduced when the main effect of CS type has p < 0.05 with CS+ above CS-. Readings as in scr-three-way-interaction. The effects the text calls not significant (percept, phase, CS by percept, CS by phase) are reported with it. None

# scr-imagery-acquisition 
  Method S. The test is judged as in scr-three-way-interaction, and holds when p < 0.05 with CS+ larger. Reproduced when the test holds and both means are within tolerance under at least one reading. Partially reproduced when the test holds and no reading puts both means within tolerance. [{'quantity': 'mean SCR imagining CS+, imagery phase', 'value': 0.38, 'tolerance': 0.075, 'unit': 'square root of microsiemens'}, {'quantity': 'mean SCR imagining CS-, imagery phase', 'value': 0.22, 'tolerance': 0.042, 'unit': 'square root of microsiemens'}]

# scr-visual-acquisition 
  Method S. Judged as scr-imagery-acquisition. [{'quantity': 'mean SCR viewing CS+, visual phase', 'value': 0.36, 'tolerance': 0.067, 'unit': 'square root of microsiemens'}, {'quantity': 'mean SCR viewing CS-, visual phase', 'value': 0.2, 'tolerance': 0.033, 'unit': 'square root of microsiemens'}]

# scr-no-imagery-to-view-generalization 
  A claim of 
[... 21 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/w; PY=executed/burleigh-2023/.venv/bin/python; ls $PY || (uv venv -q --python 3.13 $TMPDIR/venv && uv pip install -q --python $TMPDIR/venv/bin/python -r entries/burleigh-2023/requirements.lock.txt && echo built); ls -a executed/burleigh-2023
cat > $TMPDIR/w/lit.sh <<'E'
mkdir -p $TMPDIR/lit
for p in PMC8770773 PMC13021123; do curl -sS -m 50 -A research-client -o $TMPDIR/lit/$p.xml "https://www.ebi.ac.uk/europepmc/webservices/rest/$p/fullTextXML"; ls -l $TMPDIR/lit/$p.xml; done
sed 's/<[^>]*>/ /g' $TMPDIR/lit/PMC13021123.xml | tr -s ' \n' ' ' | grep -o -i ".\{120\}band-pass filter.\{300\}" | head -3
sed 's/<[^>]*>/ /g' $TMPDIR/lit/PMC8770773.xml | tr -s ' \n' ' ' | grep -o -i ".\{120\}median filter.\{200\}" | head -3
curl -sS -m 50 -A research-client -H 'Content-Type: application/json' -d '{"query":"{ dataset(id: \"ds004393\") { snapshots { tag created } } }"}' https://openneuro.org/crn/graphql
E
bash $TMPDIR/w/lit.sh
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/lit; grep -o "<ref id[^>]*>.\{0,1500\}" PMC13021123.xml | sed 's/<[^>]*>/ /g' | grep -i "^.\{0,30\}B[au][cs]h" | cut -c1-400
python3 - <<'E'
import re
s=open('PMC13021123.xml').read(); t=re.sub(r'\s+',' ',re.sub('<[^>]*>',' ',s))
for k in ('Bush , K','Bush KA','Bach DR','Bach , D','Bach D'):
    for m in re.finditer(k,t): print(k,':',t[m.start():m.start()+320],'\n')
E
for q in 'TITLE:"Time-series analysis for rapid event-related skin conductance responses"' 'AUTH:"Bush KA" AND PUB_YEAR:2018 AND "skin conductance"' 'AUTH:"Bush K" AND AUTH:"Kilts C" AND PUB_YEAR:2018'; do curl -sS -m 40 -A research-client -G --data-urlencode "query=$q" --data "format=json&pageSize=8" https://www.ebi.ac.uk/europepmc/webservices/rest/search | python3 -c "
import json,sys
for r in json.load(sys.stdin)['resultList']['result']: print(r.get('pmcid'),r.get('pubYear'),r['title'][:130],r.get('isOpenAccess'))"; echo; done
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/load.py <<'E'
import os,sys,pickle,time
os.environ["OMP_NUM_THREADS"]="1";os.environ["OPENBLAS_NUM_THREADS"]="1"
sys.path.insert(0,"entries/burleigh-2023")
import burleigh as b, multiprocessing as mp
from concurrent.futures import ProcessPoolExecutor
if __name__=="__main__":
    files=b.snapshot(); ev=b.events(files); people=b.participants(files)
    J=[(s,t,r,files[b.scr_name(s,t,r)]["urls"][0], b.run_events(ev,s,t,r) if s!=27 else None) for s in range(1,33) for t in b.PHASES for r in range(1,7) if b.scr_name(s,t,r) in files]
    with ProcessPoolExecutor(4,mp_context=mp.get_context("spawn")) as ex: scr=list(ex.map(b.scr_run,J,chunksize=4))
    pickle.dump((files,ev,people,scr),open(os.environ["TMPDIR"]+"/w/scr.pkl","wb")); print(len(scr))
E
cat > $TMPDIR/w/joined.py <<'E'
import pickle,os,sys,numpy as np
sys.path.insert(0,"entries/burleigh-2023"); import burleigh as b
files,ev,people,scr=pickle.load(open(os.environ["TMPDIR"]+"/w/scr.pkl","rb"))
nm=lambda o:f"sub-{o['sub']:02d} {o['task']} run {o['run']}"
g={}
for o in scr: g.setdefault(o['start'],[]).append(nm(o))
print([v for v in g.values() if len(v)>1])
# which file does each segment of a joined file equal?
for o in scr:
    if o['seconds']>300:
        for k in range(len(o['cue'])//12):
            c=o['cue'][12*k]
            rel=np.diff(o['cue'][12*k:12*k+12])
            best=[]
            for q in scr:
                if q is o: continue
                for j in range(len(q['cue'])//12):
                    d=int(round((c-q['cue'][12*j])*20)); n0=int(q['cue'][12*j]*20)
                    a=o['trace'][n0+d:n0+d+4000]; z=q['trace'][n0:n0+4000]; n=min(len(a),len(z))
                    if n>3000: best.append((float(np.abs(a[:n]-z[:n]).max()),float(np.corrcoef(a[:n],z[:n])[0,1]),nm(q),j))
            best.sort(); print(nm(o),'segment',k,'start',round(c,1),best[:2])
print('no segment matches events:',[nm(o) for o in scr if o['segment'] is None])
E
PY=executed/burleigh-2023/.venv/bin/python; $PY $TMPDIR/w/load.py && $PY $TMPDIR/w/joined.py
```

Result: the fetched text is not kept.

```
335
executed/burleigh-2023/.venv/lib/python3.13/site-packages/numpy/lib/_function_base_impl.py:3037: RuntimeWarning: invalid value encountered in divide
  c /= stddev[:, None]
executed/burleigh-2023/.venv/lib/python3.13/site-packages/numpy/lib/_function_base_impl.py:3038: RuntimeWarning: invalid value encountered in divide
  c /= stddev[None, :]
[['sub-03 ImAcq run 2', 'sub-03 ImAcq run 3'], ['sub-08 VisAcq run 3', 'sub-08 VisAcq run 4'], ['sub-12 VisAcq run 5', 'sub-23 ImAcq run 2', 'sub-23 ImAcq run 3'], ['sub-14 VisAcq run 3', 'sub-14 VisAcq run 4']]
sub-08 VisAcq run 4 segment 0 start 2.0 [(0.0, 1.0, 'sub-08 VisAcq run 3', 0), (1.4783782958984375, 0.7063972188507274, 'sub-12 VisAcq run 3', 0)]
sub-08 VisAcq run 4 segment 1 start 223.2 [(1.1835023164749146, 0.34719812995697186, 'sub-12 VisAcq run 4', 0), (1.401504635810852, 0.5206133818457127, 'sub-08 VisAcq run 5', 0)]
sub-12 VisAcq run 5 segment 0 start 2.0 [(0.0, nan, 'sub-23 ImAcq run 2', 0), (0.0, nan, 'sub-23 ImAcq run 3', 0)]
sub-12 VisAcq run 5 segment 1 start 225.3 [(1.4336090087890625, 0.24274953850826533, 'sub-27 VisAcq run 4', 0), (1.484649419784546, 0.1840476639327722, 'sub-27 VisAcq run 5', 0)]
sub-23 ImAcq run 2 segment 0 start 2.0 [(0.0, nan, 'sub-12 VisAcq run 5', 0), (0.0, nan, 'sub-23 ImAcq run 3', 0)]
sub-23 ImAcq run 2 segment 1 start 233.4 [(1.0333099365234375, 0.34021854689349057, 'sub-23 ImAcq run 4', 0), (1.4033355712890625, 0.3865537427616774, 'sub-23 ImAcq run 6', 0)]
sub-23 ImAcq run 3 segment 0 start 2.0 [(0.0, nan, 'sub-12 VisAcq run 5', 0), (0.0, nan, 'sub-23 ImAcq run 2', 0)]
sub-23 ImAcq run 3 segment 1 start 233.4 [(0.0, nan, 'sub-12 VisAcq run 5', 0), (0.0, nan, 'sub-23 ImAcq run 2', 0)]
sub-23 ImAcq run 3 segment 2 start 461.1 [(1.622955322265625, -0.5243543350496042, 'sub-23 ImAcq run 2', 1), (1.74786376953125, -0.505913616793178, 'sub-23 ImAcq run 5', 0)]
no segment matches events: ['sub-03 ImAcq run 2', 'sub-14 VisAcq run 3', 'sub-24 VisAcq run 1', 'sub-24 VisAcq run 2', 'su
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/flat.py <<'E'
import pickle,os,sys,numpy as np
sys.path.insert(0,"entries/burleigh-2023"); import burleigh as b
files,ev,people,scr=pickle.load(open(os.environ["TMPDIR"]+"/w/scr.pkl","rb"))
nm=lambda o:f"sub-{o['sub']:02d} {o['task']} run {o['run']}"
def flat(x):   # longest stretch without change, 20 Hz copy
    c=np.flatnonzero(np.diff(np.r_[1,(np.diff(x)!=0).astype(int),1])); e=np.flatnonzero(np.r_[True,np.diff(x)!=0,True]); d=np.diff(e); i=d.argmax(); return d[i]/20,e[i]/20,x[e[i]]
for o in scr:
    d,s,v=flat(o['trace'])
    if d>2: print(nm(o),f"flat {d:.1f}s from {s:.1f}s at {v:.4f}; file {o['seconds']:.0f}s")
S={nm(o):o for o in scr}
seqs={}
for (s,t,r),e in ev.groupby(['sub','task','run']):
    if len(e)==12: seqs.setdefault(tuple(b.TRIGGER_GROUP[c] for c in e.trial_type),[]).append(f"sub-{s:02d} {t} run {r}")
for o in scr:
    if o['seconds']>300:
        for k in range(len(o['cue'])//12):
            i=int(o['cue'][12*k]*20); x=o['trace'][i:i+4300]
            m=seqs.get(tuple(o['group'][12*k:12*k+12]),[])
            own=[q for q in m if q.startswith(f"sub-{o['sub']:02d} {o['task']}")]
            print(nm(o),'seg',k,'cue',round(o['cue'][12*k],1),'to',round(o['cue'][12*k+11],1),'signal sd',x.std().round(4),'range',x.min().round(3),x.max().round(3),'own-person runs with this sequence',own,len(m))
            for q in own:
                if q in S and q!=nm(o): print('    ',q,S[q]['seconds'],'cue diff max',np.abs((o['cue'][12*k:12*k+12]-o['cue'][12*k])-(S[q]['cue'][:12]-S[q]['cue'][0])).max().round(4))
# where are sequences of the two missing runs?
for s,t,r in((3,'ImAcq',2),(14,'VisAcq',3)):
    w=tuple(b.TRIGGER_GROUP[c] for c in ev[(ev['sub']==s)&(ev.task==t)&(ev.run==r)].trial_type)
    print(s,t,r,'files with a segment of this order:',[(nm(o),j//12,o['segment']) for o in scr for j in range(0,len(o['cue'])-11,12) if tuple(o['group'][j:j+12])==w], 'events files with it:',seqs[w])
print('unusual cue counts',[(nm(o),len(o['cue'])) for o in scr if len(o['cue'])!=12])
E
executed/burleigh-2023/.venv/bin/python $TMPDIR/w/flat.py
```

```
sub-12 VisAcq run 5 flat 223.3s from 0.0s at 1.5396; file 446s
sub-20 ImAcq run 1 flat 2.2s from 28.6s at 49.9756; file 222s
sub-20 ImAcq run 2 flat 4.0s from 138.1s at 49.9756; file 221s
sub-23 ImAcq run 2 flat 231.4s from 0.0s at 1.5396; file 459s
sub-23 ImAcq run 3 flat 459.1s from 0.0s at 1.5396; file 686s
sub-08 VisAcq run 4 seg 0 cue 2.0 to 200.3 signal sd 0.5733 range 0.62 4.551 own-person runs with this sequence ['sub-08 VisAcq run 3'] 20
     sub-08 VisAcq run 3 221.189 cue diff max 0.0
sub-08 VisAcq run 4 seg 1 cue 223.2 to 421.5 signal sd 0.1299 range 1.451 4.191 own-person runs with this sequence ['sub-08 VisAcq run 4'] 9
sub-12 VisAcq run 5 seg 0 cue 2.0 to 200.3 signal sd 0.0 range 1.54 1.54 own-person runs with this sequence ['sub-12 VisAcq run 4'] 9
     sub-12 VisAcq run 4 223.3015 cue diff max 0.0
sub-12 VisAcq run 5 seg 1 cue 225.3 to 423.6 signal sd 0.4804 range 2.637 5.46 own-person runs with this sequence ['sub-12 VisAcq run 5'] 7
sub-23 ImAcq run 2 seg 0 cue 2.0 to 200.3 signal sd 0.0 range 1.54 1.54 own-person runs with this sequence ['sub-23 ImAcq run 1'] 16
     sub-23 ImAcq run 1 231.407 cue diff max 0.0
sub-23 ImAcq run 2 seg 1 cue 233.4 to 431.7 signal sd 0.4075 range 13.442 14.838 own-person runs with this sequence ['sub-23 ImAcq run 2'] 7
sub-23 ImAcq run 3 seg 0 cue 2.0 to 200.3 signal sd 0.0 range 1.54 1.54 own-person runs with this sequence ['sub-23 ImAcq run 1'] 16
     sub-23 ImAcq run 1 231.407 cue diff max 0.0
sub-23 ImAcq run 3 seg 1 cue 233.4 to 431.7 signal sd 0.0 range 1.54 1.54 own-person runs with this sequence ['sub-23 ImAcq run 2'] 7
     sub-23 ImAcq run 2 459.051 cue diff max 0.019
sub-23 ImAcq run 3 seg 2 cue 461.1 to 659.4 signal sd 0.5643 range 13.192 15.551 own-person runs with this sequence ['sub-23 ImAcq run 3'] 7
3 ImAcq 2 files with a segment of this order: [('sub-04 ImAcq run 2', 0, 0), ('sub-17 ImAcq run 2', 0, 0), ('sub-23 ImAcq run 2', 1, 1), ('sub-23 ImAcq run 3', 1, 2), ('sub-25 ImAcq run 2', 0, 0), ('sub
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/lit; for p in PMC2772899 PMC6194055 PMC6036171; do (curl -sS -m 50 -A research-client -o $p.xml "https://www.ebi.ac.uk/europepmc/webservices/rest/$p/fullTextXML") & done; wait; for p in PMC2772899 PMC6194055 PMC6036171 PMC13021123; do echo "== $p $(wc -c <$p.xml)"; sed 's/<[^>]*>/ /g' $p.xml | tr -s ' \n\t' ' ' | grep -o -i ".\{250\}\(butterworth\|bidirectional\|unidirectional\|zero-phase\|filtfilt\|forward and\).\{300\}" | head -6; done
python3 - <<'E'
import re
t=re.sub(r'\s+',' ',re.sub('<[^>]*>',' ',open('PMC13021123.xml').read()))
for m in re.finditer(r'Bush (G|K|, )',t): print(t[m.start():m.start()+260],'\n')
E
cd - >/dev/null
```

**Agent calls Bash**

```bash
grep -n -i "scr\b\|skin conductance" paper/*.txt | grep -i "consistent with\|collect\|filter\|previous\|analys" | cut -c1-900 | head; grep -n "S1\b\|S4\|filter" claims/burleigh-2023.yaml | cut -c1-600 | head -20
```

Result: the fetched text is not kept.

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cp entries/burleigh-2023/burleigh.py $TMPDIR/w/burleigh_old.py
python3 - <<'E'
p="entries/burleigh-2023/burleigh.py"; s=open(p).read()
def rep(a,b_,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:80]); s=s.replace(a,b_)
rep('''# filter. It does not say if the filter ran forwards only, so both are kept: forwards and backwards is the main one.
BAND = "band-pass 0.01 to 5 Hz"
''','''# filter. It does not say if the filter ran forwards only. The source it cites for the filter does (Bush et al. 2018,
# doi:10.1038/s41598-018-33621-6, Methods): "a first-order, unidirectional Butterworth band-pass filter (5 Hz low pass and
# 0.033 Hz high pass) was applied in this analysis rather than the bi-directional filter used in previous work", after
# "zero-centering". Forwards and backwards (BAND) was the main reading when round 2 verified the outcomes, so it still
# decides them. Forwards only (FORWARD) is the better supported one, and is proposed for a third round (see the notebook).
BAND = "band-pass 0.01 to 5 Hz"
FORWARD = "the same, forwards only"
# A forwards filter needs a starting level. FORWARD takes off the mean of the first second. Bush et al. (2018) took off
# that of the first 10 ms in their earlier pipeline (doi:10.3389/fnhum.2018.00262). Both, and none, are compared.
STARTS = {FORWARD: 1., "forwards only, less the first 10 ms": .01, "forwards only, nothing taken off": 0.}
''')
rep('''UPPER = (.5, 1, 2, 3, 5, 10, 20)      # upper cut-offs tried, Hz, with everything else as in BAND
''','''UPPER = (.5, 1, 2, 3, 5, 10, 20)      # upper cut-offs tried, Hz, with everything else as in BAND or FORWARD


def band(upper, forwards=False):
    """Name of the band-pass with this upper cut-off, run both ways or forwards only."""
    if upper == 5:
        return FORWARD if forwards else BAND
    return f"band-pass 0.01 to {upper:g} Hz" + (", forwards only" if forwards else "")
''')
rep('''    gabor = cue[seg[-1]:seg[-1] + 12] + 2 * SCR_HZ         # the Gabor or imagery epoch starts 2 s after the cue (data)
''','''    if seg[-1] and CROP:                                   # a joined file: keep this run only, so that no filter runs over
        cut = cue[seg[-1]] - 2 * SCR_HZ                    # the jump between recordings (the first cue is 2 s into a run)
        x, cue = x[cut:], cue - cut
    gabor = cue[seg[-1]:seg[-1] + 12] + 2 * SCR_HZ         # the Gabor or imagery epoch starts 2 s after the cue (data)
''')
rep('''        sig[BAND if f == 5 else f"band-pass 0.01 to {f:g} Hz"] = signal.sosfiltfilt(sos, x)[::20], 100
        if f == 5:
            sig["the same, forwards only"] = signal.sosfilt(sos, x - x[:SCR_HZ].mean())[::20], 100
''','''        sig[band(f)] = signal.sosfiltfilt(sos, x)[::20], 100
        for name, head in STARTS.items() if f == 5 else ((band(f, True), 1.),):
            sig[name] = signal.sosfilt(sos, x - (x[:int(head * SCR_HZ)].mean() if head else 0))[::20], 100
''')
rep('SCR_HZ = 2000\n','SCR_HZ = 2000\nimport os\nCROP = os.environ.get("CROP", "1") == "1"\n')
open(p,"w").write(s)
E
sed 's#/w/scr.pkl#/w/scr_"+os.environ.get("CROP","1")+".pkl#' $TMPDIR/w/load.py > $TMPDIR/w/load2.py
cat > $TMPDIR/w/judge.py <<'E'
import pickle,os,sys,numpy as np,pandas as pd
sys.path.insert(0,"entries/burleigh-2023"); import burleigh as b
pd.set_option("display.width",250,"display.max_columns",60)
def load(c):
    files,ev,people,scr=pickle.load(open(os.environ["TMPDIR"]+f"/w/scr_{c}.pkl","rb")); return people,pd.DataFrame([r for o in scr if o["trials"] for r in o["trials"]])
def stats_(T,people,f,**k):
    m=b.scr_cells(T,f,**k); q=m.dropna()
    x=np.stack([np.stack([q[[f"{t} {c} CS+",f"{t} {c} CS-"]].values for c in("imagine","view")],-1) for t in("ImAcq","VisAcq")],-1)
    a=b.within_anova(x,["CS","pc","ph"]).p; P=lambda u,v:b.paired(m[u],m[v])
    pr=dict(imA=P("ImAcq imagine CS+","ImAcq imagine CS-"),viA=P("VisAcq view CS+","VisAcq view CS-"),i2v=P("ImAcq view CS+","ImAcq view CS-"),v2i=P("VisAcq imagine CS+","VisAcq imagine CS-"),cgI=P("ImAcq imagine CS+","ImAcq view CS+"),cgV=P("VisAcq view CS+","VisAcq imagine CS+"),imP=P("ImAcq imagine CS+","VisAcq imagine CS+"))
    nine=[('VisAcq view CS+','ImAcq imagine CS+'),('VisAcq imagine CS+','ImAcq view CS+'),('VisAcq view CS+','ImAcq view CS+'),('VisAcq view CS-','VisAcq imagine CS-'),('ImAcq imagine CS-','ImAcq view CS-'),('VisAcq imagine CS-','ImAcq view CS-'),('VisAcq view CS-','ImAcq view CS-'),('ImAcq imagine CS-','VisAcq imagine CS-'),('VisAcq view CS-','ImAcq imagine CS-')]
    pn=sorted(P(*z)["p"] for z in nine)
    o=[]
    for t in("ImAcq","VisAcq"):
        z=m[[c for c in m if c.startswith(t)]].dropna(); o+=list(b.order_anova(np.stack([z[[f"{t} {c} CS+",f"{t} {c} CS-"]].values for c in("imagine","view")],-1),people.order[z.index].values).p)
    d={"3way":a["CS x pc x ph"],"pxph":a["pc x ph"],"CS":a["CS"],**{k_:v["p"] for k_,v in pr.items()},"n9a":pn[0],"n9b":pn[1],"ord":min(o)}
    for k_ in("imA","viA"): d[k_+"+"],d[k_+"-"],d["BF"+k_]=pr[k_]["mean_a"],pr[k_]["mean_b"],b.bf10(pr[k_]["t"],pr[k_]["n"])
    for k_ in("i2v","v2i"): d["BF01"+k_]=1/b.bf10(pr[k_]["t"],pr[k_]["n"])
    return d
if __name__=="__main__":
    for c in "01":
        people,T=load(c); R={}
        for f in (b.BAND,*b.STARTS): R[f[:30]]=stats_(T,people,f)
        for f in (b.BAND,b.FORWARD):
            for n,k in {"S1b":dict(onset="cue"),"S2b":dict(drop_ends=False),"S3b":dict(root_first=False)}.items(): R[("F " if f==b.FORWARD else "B ")+n]=stats_(T,people,f,**k)
        print("CROP",c); print(pd.DataFrame(R).T.round(4).to_string())
E
PY=executed/burleigh-2023/.venv/bin/python
CROP=0 $PY $TMPDIR/w/load2.py & CROP=1 $PY $TMPDIR/w/load2.py & wait; $PY $TMPDIR/w/judge.py; date -u
```

**Agent calls Bash**

```bash
cd $TMPDIR/lit; python3 - <<'E'
import re
for p in ("PMC6194055","PMC6036171"):
    s=open(p+".xml").read(); t=re.sub(r'\s+',' ',re.sub('<[^>]*>',' ',s))
    print(p,re.findall(r'pub-id-type="doi">([^<]*)',s)[:1])
    for m in re.finditer(r'(unidirectional|zeroing of initial|bi-directional Butter)',t): print(t[max(0,m.start()-900):m.start()+500],'\n--')
E
cd - > /dev/null
```

```
335
335
CROP 0
                                  3way    pxph      CS     imA     viA     i2v     v2i     cgI     cgV     imP     n9a     n9b     ord    imA+    imA-   BFimA    viA+    viA-    BFviA  BF01i2v  BF01v2i
band-pass 0.01 to 5 Hz          0.0165  0.0014  0.0070  0.0179  0.0155  0.0400  0.7298  0.1052  0.0040  0.0015  0.0402  0.0562  0.1659  0.3145  0.1799  3.0312  0.2752  0.1534   3.4511   0.6343   4.2421
the same, forwards only         0.0041  0.0021  0.0068  0.0127  0.0060  0.0752  0.9391  0.0745  0.0020  0.0114  0.1819  0.2392  0.1024  0.3499  0.2200  4.0321  0.3372  0.2031   7.7007   1.0396   4.4726
forwards only, less the first   0.0045  0.0023  0.0066  0.0125  0.0062  0.0750  0.9001  0.0747  0.0022  0.0114  0.1832  0.2476  0.1048  0.3503  0.2202  4.0847  0.3369  0.2033   7.4765   1.0373   4.4520
forwards only, nothing taken o  0.0215  0.0030  0.0052  0.0205  0.0081  0.0386  0.5714  0.1166  0.0027  0.0131  0.1361  0.1447  0.0994  0.3022  0.1918  2.7057  0.2858  0.1673   5.9376   0.6171   3.8620
B S1b                           0.4960  0.1542  0.0183  0.0486  0.0177  0.2075  0.7549  0.2748  0.0577  0.0858  0.2799  0.3170  0.1640  0.2448  0.1837  1.3516  0.2149  0.1536   3.0968   2.1746   4.2856
B S2b                           0.0054  0.0009  0.0154  0.0254  0.0155  0.0400  0.5684  0.1052  0.0040  0.0015  0.0562  0.2252  0.1588  0.3145  0.1861  2.2745  0.2752  0.1534   3.4511   0.6343   3.8530
B S3b                           0.0286  0.0001  0.0026  0.0066  0.0017  0.0522  0.9105  0.0641  0.0002  0.0010  0.0185  0.0382  0.3126  0.4519  0.2990  6.9234  0.4318  0.2544  22.9309   0.7827   4.4585
F S1b                           0.2594  0.1697  0.0081  0.0664  0.0036  0.2514  0.7600  0.2259  0.0157  0.3495  0.4002  0.5541  0.2552  0.2859  0.2246  1.0586  0.2822  0.2035  11.8955   2.4718   4.2937
F S2b                           0.0024  0.0010  0.0054  0.0128  0.0060  0.0752  0.8889  0.0745  0.0020  0.0114  0.1819  0.2392  0.1256  0.3499  0.2177  3.9867  0.3372 
[... 14 more lines not kept]
```

```
PMC6194055 ['10.1038/s41598-018-33621-6']
tifacts by re-including a 24-dimensional motion model 45 , 46 . This process resulted in a series of whole-brain activation maps, one map for each image stimulus. These maps were then subsequently compressed to low-dimension according to Gram-Schmidt orthogonalization 47 . Skin Conductance Response (SCR) Acquisition, Preprocessing, and Beta-Series Construction We recorded the psychophysiological measure of skin conductance via a BIOPAC MP150 Data Acquisition System (BIOPAC Systems Inc., Goleta, CA) in combination with the AcqKnowledge software platform and the EDA100C-MRI module. Electrodes were applied to each participant’s left hand; see Bush et al . 7 for placement details. SCR signal was filtered according to a previously validated processing pipeline 48 – 50 , which involved median filtering, zero-centering, band-pass filtering, down sampling, and z-scoring 7 . Note, a first-order, unidirectional Butterworth band-pass filter (5 Hz low pass and 0.033 Hz high pass) was applied in this analysis rather than the bi-directional filter used in previous work. Also note that half of the SCR data for three subjects (1 of 2 runs each) was excluded from analysis (comprising 7.9% of the total SCR data) due to data corruption or the absence of a measurable SCR. These exclusions fall far below typical exclusions rates observed in studies involving SCR measurements 51 . From this data, we 
--
PMC6036171 ['10.3389/fnhum.2018.00262']
thysmogram was placed on the left index finger. The respiration belt was fit over the xiphoid process. All physiological signals were sampled at 2000 Hz. Skin Conductance Response (SCR) Preprocessing Nonlinear signal drift and phasic nuisance artifacts are common in SCR data due to subject motion, individual variability in physiological properties (Lykken and Venables, 1971 ), and background electromagnetic field instability (Lagopoulos et al., 2005 ). To minimize the effect of these artifacts on stimulus-ev
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
grep -rn "proposed" tools/*.py schema* docs/*.md docs/agents/*.md .github 2>/dev/null | cut -c1-260 | head -30; grep -rln "^  proposed:" attempts | head -3; f=$(grep -rl "^  proposed:\|^    proposed:" attempts | head -1); [ -n "$f" ] && grep -n -A12 "proposed:" $f | head -40; ls
```

```
tools/agent_run.py:6:    python tools/agent_run.py proposals ROLE PAPER        # "true" if the attempt has proposed changes
tools/agent_run.py:16:author-revise-3, the third round that settles changes proposed after the second. A repeat attempt
tools/agent_run.py:367:    """The claims of the paper's latest attempt that carry a proposed change of outcome."""
tools/agent_run.py:369:    return [o["claim"] for o in (found[0]["outcomes"] if found else []) if o.get("proposed")]
tools/build_site.py:454:                "proposed": o.get("proposed"),
tools/build_site.py:2159:    if o.get("proposed"):
tools/build_site.py:2160:        tags += (f'<span class="tag">change to {e(OUTCOMES[o["proposed"]["outcome"]][0].lower())} '
tools/build_site.py:2161:                 f'proposed</span>')
tools/build_site.py:2163:    if o.get("proposed"):
tools/build_site.py:2165:                  f'{e(OUTCOMES[o["proposed"]["outcome"]][0].lower())}. {e(squash(o["proposed"]["reason"]))}</p>')
tools/build_site.py:4352:     "it agrees with each outcome. The author revises once more. Any change of outcome proposed after this goes to a "
tools/entry.py:447:                                    f"verification agreed with {verified!r}; record the change under `proposed`, "
tools/replicates.py:10:revision committed, and its third when the second left proposed changes (as chain.sh decides). One still going is
tools/replicates.py:55:    return "author-revise-3" in done or not any(o.get("proposed") for o in rec["outcomes"])
schemas/attempt.schema.json:317:          "proposed": {
schemas/claims.schema.json:3:  "title": "Claims proposed for one target (a dataset and one of its papers)",
docs/design.md:215:claims/<dandiset>/<doi-slug>.yaml the claims proposed for one target
docs/design.md:280:Each has a proposed default, used until decided otherwise.
docs/outside-runs.md:27:5. **verifier-3, author-revise-3**: a third round, when the second revision proposed changes of outcome.
docs/pilot-notes.md:65:  with; the 
[... 56 more lines not kept]
```

**Agent calls Bash**

```bash
executed/burleigh-2023/.venv/bin/python - <<'E'
import os
from matplotlib import image as I, pyplot as plt
d=os.environ['TMPDIR']+'/old/'
fig,ax=plt.subplots(4,2,figsize=(17,15))
for a,n in zip(ax.ravel(),['105_1','76_1','21_1','138_1','161_5','166_2','169_2','172_3']):
    a.imshow(I.imread(d+n+'.png')); a.axis('off'); a.set_title(n)
fig.tight_layout(); fig.savefig(d+'sheet.png',dpi=80)
E
echo $TMPDIR
```

```
/tmp/claude-1001
```

**Agent calls Bash**

```bash
sed -n 300,350p schemas/attempt.schema.json; grep -n "about\b.*data\|must\|versions\|severity" tools/entry.py | head -40; grep -n '"findings"' -A40 schemas/attempt.schema.json | grep -n "finding\|agrees\|severity\|required" | head
```

```
},
          "deviations": {
            "description": "How the test differed from the paper's method or data, e.g. one session of four, or a substituted model.",
            "type": "array",
            "items": {
              "type": "string",
              "minLength": 1
            }
          },
          "assumed": {
            "description": "True when the outcome rests on an assumption about a method the paper leaves open: a choice the paper best supports, stated in a deviation that says what was assumed and why (docs/protocol.md, Author, step 1.6).",
            "type": "boolean"
          },
          "seed_sensitive": {
            "type": "boolean",
            "description": "True when the outcome is not the same under all five seeds the protocol asks for (docs/protocol.md, Author, step 3)."
          },
          "proposed": {
            "description": "A change of outcome found after the last verification round, held until a further round agrees with it.",
            "type": "object",
[... 72 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/old/sheet.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/old/8_0.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/old/98_1.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
python3 - <<'E'
p="entries/burleigh-2023/burleigh.py"; s=open(p).read()
def rep(a,b_,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:80]); s=s.replace(a,b_)
rep('import os\nCROP = os.environ.get("CROP", "1") == "1"\n','')
rep('if seg[-1] and CROP:      ','if seg[-1]:               ')
rep('''def crossclassify(pairs, rng''','''def _choose(X, y, select, top):
    """Voxels used: all, or the `top` of a signal taken from the training trials only (claims file, M3)."""
    if not select:
        return np.arange(X.shape[1])
    d = X[y > 0].mean(0) - X[y < 0].mean(0)
    s = {"difference": np.abs(d), "positive difference": d, "size of mean": np.abs(X.mean(0))}[select]
    return np.argsort(-s, kind="stable")[:top]


def offset_ends(pairs, select=None, top=300):
    """What the classifier's offset does when every training trial is at the cost bound. It is then fixed only to a
    range, of which LIBSVM takes the middle. Returns how many people this holds for, and the group mean accuracy
    with the offset in the middle and at the lower and the upper end of the range for those people."""
    acc, bound = [], 0
    for (X, y), (Xt, yt) in pairs:
        keep = _choose(X, y, select, top)
        K, Kt, C = kernels(X[:, keep], Xt[:, keep])
        w, mid = _svm(K, y, C)
        a = w * y
        ends = [mid, mid, mid]
        if ((a < 1e-10 * C) | (a > C * (1 - 1e-10))).all():
            bound += 1
            v = y - K @ w                                  # -y times the gradient, as in _svm
            up = ((y > 0) & (a < C / 2)) | ((y < 0) & (a > C / 2))
            ends = [mid, *sorted((v[up].max(), v[~up].min()))]
        acc.append([((Kt @ w + e > 0) == (yt > 0)).mean() for e in ends])
    return bound, np.mean(acc, 0)


def crossclassify(pairs, rng''')
rep('''        if select:
            d = X[y > 0].mean(0) - X[y < 0].mean(0)
            s = {"difference": np.abs(d), "positive difference": d, "size of mean": np.abs(X.mean(0))}[select]
            keep = np.argsort(-s, kind="stable")[:top]
            X, Xt = X[:, keep], Xt[:, keep]
''','''        keep = _choose(X, y, select, top)
        X, Xt = X[:, keep], Xt[:, keep]
''')
open(p,"w").write(s)
E
git diff --stat; cat > $TMPDIR/w/img.py <<'E'
import os,sys,pickle,time
os.environ["OMP_NUM_THREADS"]="1";os.environ["OPENBLAS_NUM_THREADS"]="1"
sys.path.insert(0,"entries/burleigh-2023")
import burleigh as b, multiprocessing as mp
from concurrent.futures import ProcessPoolExecutor
if __name__=="__main__":
    t0=time.time(); files=b.snapshot(); ev=b.events(files); sp=b.Space(); J=[]
    for s in (1,2,3,4,8,9,10,11):
        m=[]
        for t in b.PHASES:
            e={r:b.run_events(ev,s,t,r) for r in (1,2)}; m.append((s,t,[(r,files[b.bold_name(s,t,r)]["urls"][0]) for r in e],e,sp))
        J.append(m)
    with ProcessPoolExecutor(4,mp_context=mp.get_context("spawn")) as ex: R=[r for p in ex.map(b.process_person,J) for r in p]
    pickle.dump(R,open(os.environ["TMPDIR"]+"/w/img.pkl","wb")); print(len(R),time.time()-t0)
E
PY=executed/burleigh-2023/.venv/bin/python; $PY $TMPDIR/w/img.py & $PY $TMPDIR/w/load.py & wait; date -u
```

```
entries/burleigh-2023/burleigh.py | 64 +++++++++++++++++++++++++++++++++------
 1 file changed, 54 insertions(+), 10 deletions(-)
335
16 137.28712463378906
Fri Jan  1 22:53:37 UTC 2027
```

**Agent**

Now the notebook edits. I'm scripting them against the committed version so they can be repeated.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/edit_nb.py <<'E'
import json, subprocess, hashlib
P = "entries/burleigh-2023/reproduce_burleigh_2023.ipynb"
nb = json.loads(subprocess.check_output(["git", "show", "HEAD:" + P])); C = nb["cells"]
src = lambda i: "".join(C[i]["source"])
def put(i, s): C[i]["source"] = s.strip("\n").splitlines(True)
def rep(i, a, b, n=1):
    s = src(i); assert s.count(a) == n, (i, s.count(a), a[:90]); put(i, s.replace(a, b))
new = []                                       # (after index, type, tags, source)
def add(i, kind, source, tags=()): new.append((i, kind, list(tags), source))

# ---------------------------------------------------------------- data check
rep(0, "are used where the paper leaves a step open.", "are used where the paper leaves a step open. Bush et al. (2018, doi:10.1038/s41598-018-33621-6), which Burleigh et al. (2022) cite for their SCR filter, gives the direction it was run in.")
rep(5, '''"mm; mean framewise displacement, median", round(qc.mean_fd_mm.median(), 3), "mm")''', '''"mm; mean framewise displacement, median", round(qc.mean_fd_mm.median(), 3), "mm")
worst = qc.sort_values("max_shift_mm", ascending=False).head(3)
print("Largest shifts:", "; ".join(f"sub-{q['sub']:02d} {q.task} run {q.run}, {q.max_shift_mm:.2f} mm" for _, q in worst.iterrows()))''')
rep(9, "Every mean EPI lines up with the template's brain outline at both levels, apart from the signal loss above the sinuses, and no person-phase is misplaced (Dice 0.89 to 0.94).",
    "The mean EPIs follow the template's brain outline at both levels, apart from the signal loss above the sinuses, and none is grossly misplaced (Dice 0.89 to 0.94). Two look slightly tilted against the outline, sub-10 in the visual phase (Dice 0.92) and sub-32 in the imagery phase (0.93), so a high Dice does not rule out an error of a few degrees.")
rep(17, "Each cell shows one problem and can be run alone after the first code cell and the loading cell.", "Each cell shows one problem and can be run alone after the first code cell, the loading cell and the data check that follows it.")

# ---------------------------------------------------------------- findings
put(20, '''
# Two SCR files hold another run's recording
name_of = lambda o: f"sub-{o['sub']:02d} {o['task']} run {o['run']}"
def scr_file(s, t, r):
    return next(o for o in scr if (o["sub"], o["task"], o["run"]) == (s, t, r))
for s, t, r, other in ((3, "ImAcq", 2, 3), (14, "VisAcq", 3, 4)):
    a, c = scr_file(s, t, r), scr_file(s, t, other)
    n = min(len(a["trace"]), len(c["trace"]))
    due = {k: (q.onset[q.trial_type == 1] + 4).round(1).tolist() for k in (r, other) for q in [ev[(ev["sub"] == s) & (ev.task == t) & (ev.run == k)]]}
    print(f"sub-{s:02d} {t} run {r} against run {other}: largest difference {np.abs(a['trace'][:n] - c['trace'][:n]).max():.6f} microsiemens over {n / 20:.0f} s;",
          "shocks in the file at", a["shock"].round(1).tolist(), f"s; events files (onset + 4 s): run {r} {due[r]}, run {other} {due[other]}")
# Is the missing recording under another name? Its 12 trials would have the order of the run's events.
for s, t, r in ((3, "ImAcq", 2), (14, "VisAcq", 3)):
    want = [b.TRIGGER_GROUP[c] for c in ev[(ev["sub"] == s) & (ev.task == t) & (ev.run == r)].trial_type]
    hit = [(o, j // 12) for o in scr for j in range(0, len(o["cue"]) - 11, 12) if list(o["group"][j:j + 12]) == want]
    print(f"Trial order of sub-{s:02d} {t} run {r}: in files of sub-{s:02d}:", [name_of(o) for o, k in hit if o["sub"] == s] or "none",
          "; of other people, each of whom has this order in the events of the same run:", [name_of(o) for o, k in hit if o["sub"] != s])
groups = {}
for o in scr:
    groups.setdefault(o["start"], []).append(o)
print("Files whose first 30 s are identical:")
for g in groups.values():
    if len(g) > 1:
        x = g[0]["trace"][:600]
        print("  ", " = ".join(name_of(o) for o in g), f"; standard deviation of these 30 s {x.std():.4f} microsiemens" + (f", a flat line at {x[0]:.4f} (see the next cell)" if x.std() == 0 else ""))
fig, axes = plt.subplots(2, 1, figsize=(8, 4.6))
for ax, (s, t, r, other, good) in zip(axes, ((3, "ImAcq", 2, 3, 4), (14, "VisAcq", 3, 4, 5))):
    for k, col, lw, name in ((other, GREY, 5, f"run {other}"), (r, ORANGE, 1.2, f"file of run {r} (identical to run {other})"), (good, BLUE, 1, f"run {good}, for reference")):
        o = scr_file(s, t, k)
        ax.plot(np.arange(len(o["trace"])) / 20, o["trace"], color=col, lw=lw, label=name)
    ax.set(xlabel="Time (s)", ylabel="Skin conductance (µS)", title=f"sub-{s:02d}, {b.PHASES[t]} phase: the SCR file of run {r} holds run {other}")
    ax.legend(fontsize=7.5, loc="upper left", bbox_to_anchor=(1, 1))
fig.tight_layout()
plt.show()
''')
put(21, '''
# Four SCR files are longer than one run. Their last part is the named run; what is in front of it?
name_of = lambda o: f"sub-{o['sub']:02d} {o['task']} run {o['run']}"
long, parts = [o for o in scr if o["seconds"] > 300], {}
for o in long:
    print(f"{name_of(o)}: {o['seconds']:.0f} s, {len(o['cue'])} trials; this run's events match trials {12 * o['segment'] + 1} to {12 * o['segment'] + 12}")
    edge = [0, *[c - 2 for c in o["cue"][12::12]], o["seconds"]]          # a run's first cue comes 2 s into it
    for k, (lo, hi) in enumerate(zip(edge, edge[1:])):
        x, order_ = o["trace"][int(lo * 20):int(hi * 20) - 1], list(o["group"][12 * k:12 * k + 12])
        mine = [r for r in range(1, 7) if [b.TRIGGER_GROUP[c] for c in ev[(ev["sub"] == o["sub"]) & (ev.task == o["task"]) & (ev.run == r)].trial_type] == order_]
        text = f"   part {k + 1}, {lo:.0f} to {hi:.0f} s: triggers in the order of this person's run {mine}; SD of the signal {x.std():.4f} microsiemens"
        if x.std() == 0:
            text += f", a flat line at {x[0]:.4f}"
        elif k < o["segment"]:
            y = next(q for q in scr if (q["sub"], q["task"], q["run"]) == (o["sub"], o["task"], mine[0]))["trace"]
            n = min(len(x), len(y))
            text += f"; largest difference from the file of run {mine[0]} {np.abs(x[:n] - y[:n]).max():.6f} over {n / 20:.0f} s"
        parts[name_of(o), k] = (lo, hi, "this run" if k == o["segment"] else "flat line" if x.std() == 0 else f"copy of run {mine[0]}")
        print(text)
print("All other files:", round(min(o["seconds"] for o in scr)), "to", round(max(o["seconds"] for o in scr if o["seconds"] < 300)), "s")
normal = next(o for o in scr if (o["sub"], o["task"], o["run"]) == (1, "ImAcq", 2))
fig, axes = plt.subplots(5, 1, figsize=(8, 6.4), sharex=True)
for ax, o in zip(axes, [normal] + long):
    x, sec = o["trace"], np.arange(len(o["trace"])) / 20
    for lo, hi, what in [v for (n, k), v in parts.items() if n == name_of(o)] or [(0, o["seconds"], "this run")]:
        m = (sec >= lo) & (sec < hi)
        ax.plot(sec[m], x[m], color=BLUE if what == "this run" else ORANGE, lw=1.2)
        ax.text((lo + hi) / 2, .97, what, transform=ax.get_xaxis_transform(), ha="center", va="top", fontsize=7.5, color=INK)
    ax.plot(o["cue"], [0] * len(o["cue"]), "|", color=INK, ms=7, transform=ax.get_xaxis_transform(), clip_on=False)
    ax.margins(y=.3)
    ax.set_title(name_of(o) + (", a normal file" if o is normal else ""), loc="left", fontsize=8)
axes[2].set_ylabel("Skin conductance (µS)")
axes[-1].set_xlabel("Time in file (s). Blue: the run the file is named for; orange: what comes before it; ticks: trial cues")
fig.tight_layout()
plt.show()
''')
add(26, "code", '''
# Slices and volumes of every BOLD file, against the paper. A table; a plot would add nothing.
print(shape.groupby(["kind", "slices", "volumes"]).agg(files=("sub", "size"), people=("sub", "nunique")).to_string())
print("The person with 38 slices:", sorted({f"sub-{s:02d}" for s in shape[shape.slices == 38]["sub"]}))
print("Paper: 76 slices; 73 volumes (habituation) and 109 (acquisition), including three dummy volumes")
''', ["finding-bold-shape"])
rep(25, '''print("Columns of the events files:"''', '''old_readme = b.get(b.snapshot("1.0.0")["README"]["urls"][0]).decode()
print("In version 1.0.0: participants.tsv", "participants.tsv" in b.snapshot("1.0.0"), "; the README has the line on session 1:", "For session 1 runs" in old_readme,
      ", the shock and orientation columns:", "shock: 1" in old_readme and "Orientation:" in old_readme, ", the line on dummy volumes:", "dummy volumes should be removed" in old_readme)
print("Columns of the events files:"''')

# ---------------------------------------------------------------- ratings
rep(31, "def show(d):", '''def effect_plot(values, title, xlabel, mean_label="mean, 95% interval"):
    """One row per entry of `values` {label: each person's value}, with the mean and its 95% interval."""
    fig, ax = plt.subplots(figsize=(7, .55 * len(values) + 1.1))
    for i, v in enumerate(values.values()):
        v = np.asarray(v)
        n = pd.Series(v).round(3).value_counts()
        ax.scatter(n.index, [i] * len(n), s=n.values * 14, color=BLUE, alpha=.5)
        ax.errorbar(v.mean(), i - .3, xerr=stats.t.ppf(.975, len(v) - 1) * v.std(ddof=1) / len(v) ** .5, fmt="o", color=ORANGE, ms=5, label=mean_label if i == 0 else None)
    ax.axvline(0, color=GREY, lw=1)
    ax.set(yticks=range(len(values)), yticklabels=list(values), ylim=(-.7, len(values) - .4), xlabel=xlabel, title=title)
    ax.tick_params(axis="y", labelsize=7.5)
    ax.legend(fontsize=7.5, loc="upper left", bbox_to_anchor=(1, 1))
    fig.tight_layout()
    plt.show()
def show(d):''')
put(36, src(36) + '''
x = cube(kept)
effect_plot({f"{n} phase:\\nimagine minus view": (x[:, :, 0, i] - x[:, :, 1, i]).mean(1) for i, n in enumerate(b.PHASES.values())},
            "Fear of imagined against viewed stimuli, 27 people", "Each person's difference in rating, mean over CS+ and CS-")
''')
put(39, src(39) + '''
x = cube(kept)
effect_plot({"CS+ minus CS-,\\nall conditions": (x[:, 0] - x[:, 1]).mean((1, 2)), **{f"{v}, {n} phase": x[:, 0, j, i] - x[:, 1, j, i] for i, n in enumerate(b.PHASES.values()) for j, v in enumerate(("imagine", "view"))}},
            "Fear of the CS+ against the CS-, 27 people", "Each person's difference in rating (top four rows: by condition; bottom: the tested mean)")
''')
put(76, '''
def order_plot(tables, title):
    """p of the terms with phase order, log axis. `tables` is {sample or reading: {phase: table}}; the first is filled."""
    fig, ax = plt.subplots(figsize=(7, 2.9))
    for j, (k, tab) in enumerate(tables.items()):
        for (ph, a), col, dy in zip(tab.items(), (ORANGE, BLUE), (.14, -.14)):
            y = np.arange(4) + dy + (.1 if j == 0 else -.06)
            ax.scatter(a.p, y, color=col if j == 0 else "white", edgecolor=col, s=36, label=f"{ph}, {k}", zorder=3)
            for p, q in zip(a.p, y):
                if p < .12:
                    right = p >= .05
                    ax.annotate(f"{p:.4f}", (p, q), xytext=(7 if right else -7, 0), textcoords="offset points", fontsize=7.5, va="center", ha="left" if right else "right")
    ax.axvline(.05, color=INK, lw=1, ls="--", label="0.05")
    ax.set(xscale="log", xlim=(.03, 1.15), ylim=(-.5, 3.6), yticks=range(4), yticklabels=a.index, xlabel="p (log scale)", title=title)
    log_ticks(ax, [.03, .05, .1, .2, .5, 1])
    ax.legend(fontsize=7.5, loc="upper left", bbox_to_anchor=(1, 1))
    fig.tight_layout()
    plt.show()
tabs = {}
for k, p in readings.items():
    tabs[k] = {f"{name} phase": b.order_anova(cube(p)[..., i], p.order.values) for i, name in enumerate(b.PHASES.values())}
    print(k, p.order.value_counts().to_dict())
    print(pd.concat(tabs[k]).round(4).to_string(), "\\n")
order_plot(tabs, "Terms with phase order, fear ratings (filled: the 27, who decide; open: all 31)")
''')

# ---------------------------------------------------------------- SCR: filters
rep(97, "The published filter replaces it as the main reading, and was chosen before its results were seen.", '''The published filter replaces it as the main reading. No output can show when a choice was made. The round 1 transcript (`transcripts/burleigh-2023/author-revise-1.md`) has the filter written into the helper before its results were first computed. The results of a 5 Hz low-pass, a close relative, were already known from the first version.

Burleigh et al. (2022) do not say whether the filter ran forwards only or in both directions. Their sentence cites Bush et al. (2018, [doi:10.1038/s41598-018-33621-6](https://doi.org/10.1038/s41598-018-33621-6)) for the filter, and that paper does say (section "Skin Conductance Response (SCR) Acquisition, Preprocessing, and Beta-Series Construction"): "a first-order, unidirectional Butterworth band-pass filter (5 Hz low pass and 0.033 Hz high pass) was applied in this analysis rather than the bi-directional filter used in previous work". This was read only in the last revision, when the results of both directions were known. The main reading below runs the filter in both directions, as it did when the outcomes were verified. What changes when it runs forwards only is shown after the SCR claims, in "The direction of the filter", and proposed there.

The quotations can be checked in the full texts, [PMC13021123](https://pmc.ncbi.nlm.nih.gov/articles/PMC13021123/) (Burleigh et al. 2022, "Skin conductance monitoring"), [PMC6194055](https://pmc.ncbi.nlm.nih.gov/articles/PMC6194055/) (Bush et al. 2018) and [PMC8770773](https://pmc.ncbi.nlm.nih.gov/articles/PMC8770773/) (Greening et al. 2022, whose median filter and first-level model are used as variants).''')
rep(98, '''ax[1].loglog(f[1:]''', '''low = float((d[i0:i1] - d[i0:i1].mean()).min())
ax[0].annotate(f"shock artifact, cut off\\nhere, goes down to {low:.1f}", (26.5, -2.8), xytext=(34, -2.7), fontsize=7.5, va="center", arrowprops=dict(arrowstyle="->", color=INK, lw=.8))
ax[1].loglog(f[1:]''')
rep(103, "sub-19 is the clear non-responder, as its shock windows lie below its quiet ones (area 0.000), and sub-07", "sub-19 has no normal response to the shock. Its windows after the shock all lie below its quiet ones (area 0.000, median -0.120 microsiemens), which is a consistent small fall, where no response at all would give an area of 0.5. sub-07")
rep(103, "sub-05 is fifth in noise and responds to the shock, and sub-14 and sub-04, which are noisier, are kept.", "sub-05 is fifth in noise and responds to the shock, and three people who are noisier, sub-14, sub-04 and sub-13, are kept.")
rep(104, '''main = list(cells)[0]''', '''main = list(cells)[0]
NINE = [('VisAcq view CS+', 'ImAcq imagine CS+'), ('VisAcq imagine CS+', 'ImAcq view CS+'), ('VisAcq view CS+', 'ImAcq view CS+'), ('VisAcq view CS-', 'VisAcq imagine CS-'), ('ImAcq imagine CS-', 'ImAcq view CS-'), ('VisAcq imagine CS-', 'ImAcq view CS-'), ('VisAcq view CS-', 'ImAcq view CS-'), ('ImAcq imagine CS-', 'VisAcq imagine CS-'), ('VisAcq view CS-', 'ImAcq imagine CS-')]''')
rep(104, "def scr_pairs(pairs):", '''def order_terms(m):
    """The eight terms with phase order, {phase: table}."""
    tab = {}
    for t, name in b.PHASES.items():
        q = m[[c for c in m if c.startswith(t)]].dropna()
        tab[f"{name} phase"] = b.order_anova(np.stack([q[[f"{t} {c} CS+", f"{t} {c} CS-"]].values for c in ("imagine", "view")], -1), people.order[q.index].values)
    return tab
def reading_plot(d, title, means=None):
    """p of each reading, one marker per pair, and with `means` (the paper's value and tolerance of each mean) the means too."""
    rows, tests = list(dict.fromkeys(d.people)), list(dict.fromkeys(d.test))
    fig, ax = plt.subplots(1, 2 if means else 1, figsize=(9 if means else 6.5, 3.3), sharey=True, squeeze=False)
    a = ax[0, 0]
    for t, mark in zip(tests, "os"):
        q = d[d.test == t].set_index("people").p.reindex(rows)
        a.scatter(q, range(len(rows)), s=42, marker=mark, color=[ORANGE] + [BLUE] * 3 + [GREY] * (len(rows) - 4), label=t.replace(" against", "\\nagainst"))
    a.axvline(.05, color=INK, lw=1, ls="--")
    a.set(xscale="log", yticks=range(len(rows)), yticklabels=[r.split(":")[0] for r in rows], xlabel="p (dashed: 0.05)", title=title)
    log_ticks(a, [.0001, .0003, .001, .003, .01, .03, .1, .3, 1])
    a.tick_params(axis="y", labelsize=7.5)
    a.invert_yaxis()
    if means:
        for (v, tol), col, c, mark in zip(means, (ORANGE, BLUE), ("mean_a", "mean_b"), "os"):
            ax[0, 1].axvspan(v - tol, v + tol, color=col, alpha=.18)
            x = d[c].values
            ax[0, 1].scatter(x, range(len(rows)), s=30, marker=mark, color=col, label=d.test[0].split(" against ")["mean_a mean_b".split().index(c)])
        ax[0, 1].set(xlim=(0, .55), xlabel="Mean SCR (√µS)", title="Means (bands: paper's value and tolerance)")
        ax[0, 1].legend(fontsize=7.5, loc="upper left", bbox_to_anchor=(1, 1))
        off = [r for r, x in zip(rows, d.mean_a) if x > .55]
        print("Outside the axis of the means panel:", off or "none")
    if len(tests) > 1:
        a.legend(fontsize=7, loc="upper left", bbox_to_anchor=(1, 1))
    print("By reading. Orange: the main one; blue: the criterion's others; grey: shown only.")
    fig.tight_layout()
    plt.show()
def scr_pairs(pairs):''')
put(105, '''
# Every p of the 13 SCR claims, and the Bayes factors, against the two open details of the filter: its upper cut-off and its direction
TESTS = {"three-way": "CS type x percept x phase", "percept x phase": "percept x phase", "CS type": "CS type",
         "imagine CS+ / CS-, imagery": ("ImAcq imagine CS+", "ImAcq imagine CS-"), "view CS+ / CS-, visual": ("VisAcq view CS+", "VisAcq view CS-"),
         "view CS+ / CS-, imagery": ("ImAcq view CS+", "ImAcq view CS-"), "imagine CS+ / CS-, visual": ("VisAcq imagine CS+", "VisAcq imagine CS-"),
         "imagine / view CS+, imagery": ("ImAcq imagine CS+", "ImAcq view CS+"), "view / imagine CS+, visual": ("VisAcq view CS+", "VisAcq imagine CS+"),
         "imagine CS+, imagery / visual": ("ImAcq imagine CS+", "VisAcq imagine CS+"),
         **{f"other pair: {x.replace('Acq', '')} / {y.replace('Acq', '')}": (x, y) for x, y in NINE}}
FACTORS = {"BF10 imagine CS+ / CS-, imagery": ("ImAcq imagine CS+", "ImAcq imagine CS-", 1), "BF10 view CS+ / CS-, visual": ("VisAcq view CS+", "VisAcq view CS-", 1),
           "BF01 view CS+ / CS-, imagery": ("ImAcq view CS+", "ImAcq view CS-", -1), "BF01 imagine CS+ / CS-, visual": ("VisAcq imagine CS+", "VisAcq imagine CS-", -1)}
def all_tests(m):
    a = b.within_anova(scr_cube(m)[1], ["CS type", "percept", "phase"]).p
    out = {k: a[v] if isinstance(v, str) else b.paired(m[v[0]], m[v[1]])["p"] for k, v in TESTS.items()}
    return {**out, **{f"{term}, {ph}": p for ph, q in order_terms(m).items() for term, p in q.p.items()}}
def all_factors(m):
    return {k: b.bf10(*(b.paired(m[x], m[y])[q] for q in "tn")) ** s for k, (x, y, s) in FACTORS.items()}
WAYS = {False: "both directions (main reading)", True: "forwards only"}
at = {(w, u): b.scr_cells(trials, b.band(u, w)) for w in WAYS for u in b.UPPER}
sweep = {w: pd.DataFrame({u: all_tests(at[w, u]) for u in b.UPPER}) for w in WAYS}
factor = {w: pd.DataFrame({u: all_factors(at[w, u]) for u in b.UPPER}) for w in WAYS}
for w, label in WAYS.items():
    print(f"Filter run in {label}. p of each test, then the Bayes factors, by upper cut-off (Hz):" if not w else f"Filter run {label}:")
    print(pd.concat([sweep[w], factor[w]]).round(4).to_string())
    s = sweep[w]
    print("Tests on the same side of 0.05 at every cut-off:", int(((s < .05).all(axis=1) | (s >= .05).all(axis=1)).sum()), "of", len(s), "\\n")
side = (sweep[False][5] < .05) != (sweep[True][5] < .05)
print("At 5 Hz, tests on the other side of 0.05 when the filter runs forwards only:", {k: f"{sweep[False][5][k]:.4f} to {sweep[True][5][k]:.4f}" for k in side.index[side]})
both = pd.concat(sweep, axis=1)
cross = [k for k in both.index if both.loc[k].min() < .05 <= both.loc[k].max()]
look = dict(zip(cross, zip(("#f47230", "#257de0", "#00b894", "#8e44ad", "#b8860b", "#c0392b", "#191919", "#5f9ea0"), "osD^vP*X")))
assert len(cross) <= len(look) or len(cross) <= 8
fig, axes = plt.subplots(1, 2, figsize=(11, 3.9), sharey=True)
for ax, (w, label) in zip(axes, WAYS.items()):
    for k, row in sweep[w].iterrows():
        if k not in cross:
            ax.plot(row.index, row, color="#d5d5d0", lw=1, zorder=1)
    for k, (col, mark) in look.items():
        ax.plot(b.UPPER, sweep[w].loc[k], color=col, marker=mark, ms=5, lw=1.6, label=k, zorder=3)
    ax.axhline(.05, color=INK, lw=1, ls="--")
    ax.axvline(5, color=GREY, lw=1, ls=":")
    ax.set(xscale="log", yscale="log", xticks=b.UPPER, xticklabels=[f"{u:g}" for u in b.UPPER], xlabel="Upper cut-off (Hz); dotted: the published one", title=f"Filter run {'in ' if not w else ''}{label}")
    ax.minorticks_off()
axes[0].set_ylabel("p (dashed: 0.05)")
axes[1].legend(fontsize=7.5, loc="upper left", bbox_to_anchor=(1, 1), title="Tests that cross 0.05\\n(grey: the others)", title_fontsize=8)
fig.tight_layout()
plt.show()
''')

# ---------------------------------------------------------------- SCR claims: a plot by reading
def by_reading(i, title, means=""):
    s = src(i); line = "show(scr_pairs(pairs))"; assert s.count(line) == 1, i
    put(i, s.replace(line, "d = scr_pairs(pairs)\nshow(d)") + f'\nreading_plot(d, "{title}"{means})\n')
by_reading(117, "Imagine CS+ against CS-", ", [(.38, .075), (.22, .042)]")
by_reading(120, "View CS+ against CS-", ", [(.36, .067), (.20, .033)]")
by_reading(123, "View CS+ against CS-")
by_reading(126, "Imagine CS+ against CS-")
by_reading(129, "CS+, conditioned against other modality")
by_reading(132, "Imagined CS+, imagery against visual phase")
s = src(135); s = "pairs = NINE\n" + s.split("\n", 1)[1]
put(135, s + '''
n_low = d[d.p < .05].groupby("people", sort=False).size()
print("Pairs with p < 0.05, by reading:", {k.split(":")[0]: int(n_low.get(k, 0)) for k in dict.fromkeys(d.people)})
print(f"Chance that at least one of nine independent tests has p < 0.05 when nothing differs: {100 * (1 - .95 ** 9):.0f}%")
fig, ax = plt.subplots(figsize=(7.5, 3.6))
for i, t in enumerate(dict.fromkeys(d.test)):
    q = d[d.test == t]
    kind = np.r_[0, [1] * 3, [2] * (len(q) - 4)]
    for z, (k, col, mark, size, dy) in enumerate(((2, GREY, "^", 20, .2), (1, BLUE, "o", 24, 0), (0, ORANGE, "D", 50, 0))):
        ax.scatter(q.p[kind == k], [i + dy] * int((kind == k).sum()), color=col, marker=mark, s=size, zorder=z + 2, label=("main reading", "the criterion's other readings", "other filters, recovered sets,\\neveryone with SCR")[k] if i == 0 else None)
    f = q[q.people == b.FORWARD].p
    ax.scatter(f, [i + .2], facecolor="none", edgecolor=INK, marker="o", s=70, zorder=6, label="ringed: filter run forwards only" if i == 0 else None)
ax.axvline(.05, color=INK, lw=1, ls="--")
ax.set(xscale="log", yticks=range(9), yticklabels=[t.replace("Acq", "").replace(" against ", " / ") for t in dict.fromkeys(d.test)], xlabel="p (dashed: 0.05)", title="The nine other pairs, by reading")
log_ticks(ax, [.01, .02, .05, .1, .2, .5, 1])
ax.tick_params(axis="y", labelsize=7.5)
ax.invert_yaxis()
ax.legend(fontsize=7.5, loc="upper left", bbox_to_anchor=(1, 1))
fig.tight_layout()
plt.show()
''')
put(138, '''
tabs = {k: order_terms(m) for k, m in {**cells, **shown}.items()}
print(main)
print(pd.concat(tabs[main]).round(4).to_string())
for k, tab in tabs.items():
    if k != main:
        d = pd.concat(tab)
        print(f"{k}: smallest p {d.p.min():.3f} ({' '.join(d.p.idxmin())})")
order_plot({"main reading": tabs[main], "forwards only": tabs[b.FORWARD]}, "Terms with phase order, SCR (filled: main reading; open: forwards only)")
''')

# ---------------------------------------------------------------- SCR: direction of the filter
add(145, "markdown", '''
### The direction of the filter, and four changes of outcome proposed

The main reading runs the 0.01 to 5 Hz filter forwards and backwards. Burleigh et al. (2022) do not give the direction, and the source they cite for the filter, Bush et al. (2018), ran it forwards only ("unidirectional", quoted at the start of this part). So forwards only is the better supported choice. The outcomes above are those that the second verification round agreed with, and they stay until a third round has reviewed the change.

The cell applies each claim's criterion in code, with readings S1 to S3, to both directions. A forwards filter also needs a starting level, because the recording does not begin at zero. Bush et al. (2018) name "zero-centering" before the filter and give no detail. An earlier paper of theirs ([doi:10.3389/fnhum.2018.00262](https://doi.org/10.3389/fnhum.2018.00262)) takes off the mean of the first 10 ms, as this "prevents signal distortion" by the filter. Here the mean of the first second is taken off. The first 10 ms, and nothing, are run too.
''')
add(145, "code", '''
# Each SCR claim's outcome, by its criterion, for each direction and starting level of the filter
RULES = {"main": {}, "S1 (b)": dict(onset="cue"), "S2 (b)": dict(drop_ends=False), "S3 (b)": dict(root_first=False)}
WANT = {"scr-imagery-acquisition": ((.38, .075), (.22, .042)), "scr-visual-acquisition": ((.36, .067), (.20, .033)), "scr-bayes-acquisition": ((12.56, 1.26), (8.54, .85)), "scr-bayes-generalization": ((2.65, .27), (2.49, .25))}
inside = lambda got, want: all(abs(g - v) <= tol for g, (v, tol) in zip(got, want))
def judge(filt):
    """{claim: (outcome, the numbers it rests on)} under the criteria of the claims file. Where readings differ the main one decides."""
    R = {k: b.scr_cells(trials, filt, **v) for k, v in RULES.items()}
    pair = lambda k, x, y: b.paired(R[k][x], R[k][y])
    m, out = R["main"], {}
    i, x = scr_cube(m)
    a, d = b.within_anova(x, ["CS type", "percept", "phase"]), (x[:, 0] - x[:, 1]).mean(0)
    yes = lambda ok: "reproduced" if ok else "not_reproduced"
    p = a.p["CS type x percept x phase"]
    out["scr-three-way-interaction"] = yes(p < .05 and d[0, 0] + d[1, 1] > d[1, 0] + d[0, 1]), f"p {p:.4f}"
    out["scr-percept-by-phase"] = yes(a.p["percept x phase"] < .05 and a.contrast["percept x phase"] > 0), f"p {a.p['percept x phase']:.4f}"
    out["scr-cs-main-effect"] = yes(a.p["CS type"] < .05 and a.contrast["CS type"] > 0), f"p {a.p['CS type']:.4f}"
    for c, pr in (("scr-imagery-acquisition", ("ImAcq imagine CS+", "ImAcq imagine CS-")), ("scr-visual-acquisition", ("VisAcq view CS+", "VisAcq view CS-"))):
        r = {k: pair(k, *pr) for k in R}
        ok = [k for k, q in r.items() if inside((q["mean_a"], q["mean_b"]), WANT[c])]
        holds = r["main"]["p"] < .05 and r["main"]["diff"] > 0
        out[c] = ("reproduced" if holds and ok else "partially_reproduced" if holds else "not_reproduced"), f"p {r['main']['p']:.4f}, means {r['main']['mean_a']:.3f} and {r['main']['mean_b']:.3f}, both in tolerance under {ok or 'no reading'}"
    for c, pr in (("scr-no-imagery-to-view-generalization", ("ImAcq view CS+", "ImAcq view CS-")), ("scr-no-view-to-imagery-generalization", ("VisAcq imagine CS+", "VisAcq imagine CS-"))):
        q = pair("main", *pr)
        out[c] = yes(q["p"] >= .05), f"p {q['p']:.4f}, difference {q['diff']:.3f}, d {q['d']:.2f}"
    q = [pair("main", "ImAcq imagine CS+", "ImAcq view CS+"), pair("main", "VisAcq view CS+", "VisAcq imagine CS+")]
    n = sum(z["p"] < .05 and z["diff"] > 0 for z in q)
    out["scr-conditioned-above-generalized-within-phase"] = ("not_reproduced", "partially_reproduced", "reproduced")[n], f"p {q[0]['p']:.4f} and {q[1]['p']:.4f}"
    q = pair("main", "ImAcq imagine CS+", "VisAcq imagine CS+")
    out["scr-imagined-csplus-between-phases"] = yes(q["p"] < .05 and q["diff"] > 0), f"p {q['p']:.4f}"
    q = [pair("main", *z)["p"] for z in NINE]
    n = sum(z < .05 for z in q)
    out["scr-other-pairs-not-different"] = ("reproduced" if n == 0 else "partially_reproduced" if n <= 2 and q[0] >= .05 else "not_reproduced"), f"{n} of 9 below 0.05, smallest p {min(q):.4f}"
    q = pd.concat(order_terms(m)).p.min()
    out["scr-no-order-effect"] = yes(q >= .05), f"smallest p {q:.4f}"
    for c, prs, s, bound in (("scr-bayes-acquisition", (("ImAcq imagine CS+", "ImAcq imagine CS-"), ("VisAcq view CS+", "VisAcq view CS-")), 1, 3),
                             ("scr-bayes-generalization", (("ImAcq view CS+", "ImAcq view CS-"), ("VisAcq imagine CS+", "VisAcq imagine CS-")), -1, 1)):
        r = {k: [b.bf10(pair(k, *z)["t"], pair(k, *z)["n"]) ** s for z in prs] for k in R}
        ok = [k for k, v in r.items() if inside(v, WANT[c])]
        out[c] = ("reproduced" if ok else "partially_reproduced" if min(r["main"]) > bound else "not_reproduced"), f"{r['main'][0]:.2f} and {r['main'][1]:.2f}, both in tolerance under {ok or 'no reading'}"
    return out
verdict = {k: judge(f) for k, f in {"both directions (main)": b.BAND, "forwards only, less the first second": b.FORWARD, **{k: k for k in b.STARTS if k != b.FORWARD}}.items()}
first, forward = list(verdict)[:2]
changed = [c for c in verdict[first] if verdict[first][c][0] != verdict[forward][c][0]]
for c in verdict[first]:
    print(c + ("   <- changes, proposed" if c in changed else ""))
    for k, v in verdict.items():
        print(f"     {k:38s} {v[c][0]:21s} {v[c][1]}")
print("\\nClaims whose outcome changes when the filter runs forwards only:", changed)
for k in list(verdict)[2:]:
    print(f"The same four changes under '{k}':", {c: verdict[k][c][0] == verdict[forward][c][0] for c in changed})
lev = pd.Series([abs(o["trace"][:20].mean()) for o in scr if o["trials"]])
print(f"Level of the recordings in their first second: median {lev.median():.1f} microsiemens, {lev.min():.1f} to {lev.max():.1f}. A filter started without removing it sees a step of that size.")
print("\\nForwards only, every reading:")
for c, prs in (("view CS+ / CS-, visual phase", ("VisAcq view CS+", "VisAcq view CS-")), ("view CS+ / CS-, imagery phase", ("ImAcq view CS+", "ImAcq view CS-"))):
    for k, v in RULES.items():
        q = b.scr_cells(trials, b.FORWARD, **v)
        q = b.paired(q[prs[0]], q[prs[1]])
        print(f"   {c}, {k}: means {q['mean_a']:.3f} and {q['mean_b']:.3f}, t({q['n'] - 1}) = {q['t']:.2f}, p = {q['p']:.4f}, BF01 {1 / b.bf10(q['t'], q['n']):.2f}")
fig, axes = plt.subplots(1, 4, figsize=(12.5, 2.9), sharey=True)
fl_ = {first: b.BAND, forward: b.FORWARD, **{k: k for k in list(verdict)[2:]}}
for i, (k, f) in enumerate(fl_.items()):
    m, col = b.scr_cells(trials, f), (INK, ORANGE, GREY, GREY)[i]
    v, g = b.paired(m["VisAcq view CS+"], m["VisAcq view CS-"]), b.paired(m["ImAcq view CS+"], m["ImAcq view CS-"])
    axes[0].plot([v["mean_a"], v["mean_b"]], [i, i], "o", color=col)
    axes[1].plot(g["p"], i, "o", color=col)
    axes[2].plot(min(b.paired(m[x], m[y])["p"] for x, y in NINE), i, "o", color=col)
    axes[3].plot(1 / b.bf10(g["t"], g["n"]), i, "o", color=col)
for v, tol in WANT["scr-visual-acquisition"]:
    axes[0].axvspan(v - tol, v + tol, color=BLUE, alpha=.2)
axes[0].set(xlim=(.1, .45), xlabel="Mean SCR (√µS); bands: tolerance", title="visual-acquisition:\\nmeans of CS- and CS+")
for a, x, t in ((axes[1], .05, "no-imagery-to-view:\\np"), (axes[2], .05, "other-pairs:\\nsmallest p of nine")):
    a.axvline(x, color=INK, lw=1, ls="--")
    a.set(xlim=(0, .25), xlabel="p (dashed: 0.05)", title=t)
axes[3].axvline(1, color=INK, lw=1, ls="--")
axes[3].set(xlim=(.4, 1.3), xlabel="BF01 (dashed: the bound of 1)", title="bayes-generalization:\\nfirst Bayes factor")
axes[0].set(yticks=range(4), yticklabels=["both directions\\n(main)", "forwards, less the\\nfirst second", "forwards, less the\\nfirst 10 ms", "forwards, nothing\\ntaken off"], ylim=(3.5, -.5))
axes[0].tick_params(axis="y", labelsize=7.5)
fig.suptitle("The four SCR outcomes that depend on the direction of the filter", fontsize=10)
fig.tight_layout()
plt.show()
''', ["sanity", "proposed-scr-filter-direction"])
add(145, "markdown", "@@PROPOSAL@@")

# ---------------------------------------------------------------- imaging
rep(147, '''def roi_plot(task, contrast, g, title):
    v = roi_values(task, contrast)
    zz = g["z"][g["mask"]]
    fig, ax = plt.subplots(1, 2, figsize=(8, 2.6), width_ratios=[1, 1.3])''', '''def roi_plot(task, contrast, maps, title):
    v = roi_values(task, contrast)
    g = maps["main model"]
    zz = g["z"][g["mask"]]
    fig, ax = plt.subplots(1, 3, figsize=(12, 2.8), width_ratios=[1, 1.2, 1.5])''')
rep(147, '''    ax[1].legend(fontsize=7.5, loc="upper left", bbox_to_anchor=(1, 1))
    fig.tight_layout()
    plt.show()
''', '''    ax[1].legend(fontsize=7.5, loc="upper right")
    top = {k: float(m["z"][m["mask"]].max()) for k, m in maps.items()}
    ax[2].scatter(top.values(), range(len(top)), s=40, color=[ORANGE] + [BLUE] * 3 + [GREY] * (len(top) - 4))
    ax[2].axvline(fl.Z_THRESHOLD, color=ORANGE, lw=2)
    for i, (k, m) in enumerate(maps.items()):
        ax[2].annotate(f"{sum(c['size'] for c in b.significant(m))} voxels", (top[k], i), xytext=(7, 0), textcoords="offset points", va="center", fontsize=7.5)
    ax[2].set(yticks=range(len(top)), yticklabels=list(top), xlim=(min(0, min(top.values()) - .2), max(4.9, max(top.values()) + .9)), xlabel="Highest group z in the ROI (line: 2.3)", title="By reading, with voxels in significant clusters")
    ax[2].tick_params(axis="y", labelsize=7.5)
    ax[2].invert_yaxis()
    fig.tight_layout()
    plt.show()
''')
for i in (149, 152, 155, 158):
    rep(i, 'g["main model"], "', 'g, "')
rep(149, '''print("Whole brain, main model:", brief(b.group_map(results, space, "ImAcq", "imagine")))''', '''whole = b.group_map(results, space, "ImAcq", "imagine")
print("Whole brain, main model:", brief(whole))
inside_roi = sum(int((c["voxels"] & space.ain).sum()) for c in b.significant(whole))
print(f"Voxels of the ROI that lie in a significant whole-brain cluster: {inside_roi} of {int(space.ain.sum())}")''')
rep(161, '''    g = table(t, c, sign=-1, roi=space.ain)["main model"]''', '''    maps = table(t, c, sign=-1, roi=space.ain)
    g = maps["main model"]
    ax.scatter([m["z"][m["mask"]].max() for k, m in maps.items() if k != "main model"], [i - .33] * (len(maps) - 1), marker="v", s=16, color=GREY, label="highest z, each other reading" if i == 0 else None)''')
rep(161, '''ax.set(yticks=range(4), ''', '''ax.set(ylim=(-.6, 3.5), yticks=range(4), ''')
rep(161, '''figsize=(6, 2.2)''', '''figsize=(7, 2.7)''')
rep(164, '''cmap="YlOrRd", vmin=1.5, vmax=4.5, extent=ext)''', '''cmap="autumn_r", vmin=fl.Z_THRESHOLD, vmax=4.5, extent=ext)''')
rep(164, '''        a.set_title(f"z = {z} mm", fontsize=8)
''', '''        a.text(-88, 0, "L", fontsize=8, color=INK, va="center", ha="right")
        a.text(88, 0, "R", fontsize=8, color=INK, va="center", ha="left")
        a.set_title(f"z = {z} mm", fontsize=8)
''')
rep(164, '''    fig.colorbar(im, ax=ax, shrink=.6, label="z")
    fig.suptitle(title, fontsize=9)
''', '''    fig.colorbar(im, ax=ax, shrink=.6, label="z (from the 2.3 threshold)")
    fig.suptitle(title, fontsize=9)
    marks = [plt.Line2D([], [], marker="s", ls="", color="#ff8000", label="significant cluster, this attempt"), plt.Line2D([], [], marker="x", ls="", color=GREEN, mew=2, ms=8, label="peak printed in the paper, within 6 mm of the slice"),
             plt.Line2D([], [], marker="s", ls="", color="#9fb6cf", label="brain not covered in everyone")]
    fig.legend(handles=marks, loc="lower center", ncol=3, fontsize=7.5)
''')

# ---------------------------------------------------------------- cross-classification
rep(181, "mvpa[claim] = dict(main=m,", "mvpa[claim] = dict(main=m, offset=b.offset_ends(data, select),")
rep(207, '''fig, ax = plt.subplots(figsize=(7, 3.4))''', '''far = {c: max((abs(r["mean"] - v["main"]["mean"]), k) for k, r in v["moved"].items()) for c, v in mvpa.items()}
print("Largest change of accuracy with the ROI moved, points:", {c.replace("mvpa-", ""): f"{100 * x:.1f} ({k})" for c, (x, k) in far.items()}, "; over all", round(100 * max(x for x, _ in far.values()), 1))
wide = {c: max(abs(x - v["main"]["mean"]) for x in v["jitter"]) for c, v in mvpa.items()}
print("Largest change with noise of 0.001 SD, points:", round(100 * max(wide.values()), 2))
print("\\nThe classifier's offset when all of a person's training trials are at the cost bound: people it holds for, and mean accuracy (%) with the offset in the middle of its range (used) and at either end")
print(pd.DataFrame([dict(claim=c.replace("mvpa-", ""), people=f"{v['offset'][0]} of {len(v['main']['acc'])}", middle=100 * v["offset"][1][0], lower_end=100 * v["offset"][1][1], upper_end=100 * v["offset"][1][2]) for c, v in mvpa.items()]).round(2).to_string(index=False))
fig, ax = plt.subplots(figsize=(7, 3.4))''')

# ---------------------------------------------------------------- texts that do not wait for the run
rep(6, "The largest head shift, 16.9 mm, is in one run of sub-05.", "@@SHIFT@@")
rep(136, "Under S3 (b) two pairs have p below 0.05 (0.038 and 0.018), under S1 (b) and S2 (b) none. Nine tests without a correction make one such p likely by chance.",
    "Under S3 (b) two pairs have p below 0.05 (0.038 and 0.018), under S1 (b) and S2 (b) none. Of the rows that are only shown, the one with the two recovered sets has a pair below 0.05, and no other filter has one, the published filter run forwards only among them (smallest p 0.18), so this outcome rests on the direction of the filter. Nine independent tests without a correction would give at least one such p in 37% of cases when nothing differs.")
rep(146, "They decide nothing.", "They decide nothing.\n\nInside the ROI the cluster test is lenient. The region is so small that a single voxel above z = 2.3 is already significant (the printed \"smallest significant cluster\" is 1), so the test there asks whether any voxel passes z = 2.3.")
json.dump([nb, new], open(__import__("os").environ["TMPDIR"] + "/w/nb_stage.json", "w"))
E
cat > $TMPDIR/w/texts.py <<'E'
TEXT = {}
E
cat > $TMPDIR/w/finish.py <<'E'
import json, os, sys, re
T=os.environ["TMPDIR"]+"/w/"; sys.path.insert(0,T)
from texts import TEXT, REPS
nb,new=json.load(open(T+"nb_stage.json")); C=nb["cells"]
get=lambda c:"".join(c["source"])
for i,a,b_ in REPS:
    s=get(C[i]); assert s.count(a)==1,(i,s.count(a),a[:90]); C[i]["source"]=s.replace(a,b_).splitlines(True)
import hashlib
at={}
for i,k,tags,s in new: at.setdefault(i,[]).append((k,tags,s))
out=[]
for i,c in enumerate(C):
    out.append(c)
    for n,(k,tags,s) in enumerate(at.get(i,[])):
        d=dict(cell_type=k,id=hashlib.md5(f"r2-{i}-{n}".encode()).hexdigest()[:8],metadata={"tags":tags} if tags else {},source=s.strip("\n").splitlines(True))
        if k=="code": d.update(execution_count=None,outputs=[])
        out.append(d)
for c in out:
    s=get(c)
    for k,v in TEXT.items(): s=s.replace("@@"+k+"@@",v)
    if c["cell_type"]=="markdown" and "@@" in s: print("UNFILLED",re.findall("@@.*?@@",s))
    assert "\u2014" not in s and not re.search(r"\brather\b",s.replace("rather than the bi-directional filter","")),s[:80]
    c["source"]=s.splitlines(True)
nb["cells"]=out
json.dump(nb,open("entries/burleigh-2023/reproduce_burleigh_2023.ipynb","w"),indent=1,ensure_ascii=False); open("entries/burleigh-2023/reproduce_burleigh_2023.ipynb","a").write("\n"); print(len(out),"cells")
E
echo 'REPS=[]' >> $TMPDIR/w/texts.py
python3 $TMPDIR/w/edit_nb.py && python3 $TMPDIR/w/finish.py
```

```
UNFILLED ['@@SHIFT@@']
UNFILLED ['@@PROPOSAL@@']
218 cells
```

**Agent**

The verbatim quote contains a word the style rules ban, so I'll shorten it and paraphrase the rest. Then I'll dev-run every changed cell on real SCR data plus the imaging subset.

**Agent calls Bash**

```bash
python3 - <<'E'
import os
T=os.environ["TMPDIR"]+"/w/"
p=T+"edit_nb.py"; s=open(p).read()
a='was applied in this analysis rather than the bi-directional filter used in previous work". This was read'
assert s.count(a)==1; s=s.replace(a,'was applied in this analysis", in place of the two-way filter of their earlier work. This was read'); open(p,"w").write(s)
p="entries/burleigh-2023/burleigh.py"; s=open(p).read()
a='''# 0.033 Hz high pass) was applied in this analysis rather than the bi-directional filter used in previous work", after
# "zero-centering".'''
assert s.count(a)==1; s=s.replace(a,'''# 0.033 Hz high pass) was applied in this analysis", in place of the two-way filter of their earlier work, after
# "zero-centering".'''); open(p,"w").write(s)
E
sed -i 's/.replace("rather than the bi-directional filter","")//' $TMPDIR/w/finish.py
cat > $TMPDIR/w/dev.py <<'E'
import json,os,sys,pickle,time,traceback,io,contextlib
os.environ["OMP_NUM_THREADS"]="1";os.environ["OPENBLAS_NUM_THREADS"]="1"
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
sys.path.insert(0,"entries/burleigh-2023"); T=os.environ["TMPDIR"]+"/w/"
nb=json.load(open("entries/burleigh-2023/reproduce_burleigh_2023.ipynb")); part=sys.argv[1]; G={"__name__":"dev"}
os.makedirs(T+"fig",exist_ok=True); cur=[0,0]
def show(*a,**k):
    for n in plt.get_fignums(): plt.figure(n).savefig(f"{T}fig/{cur[0]}_{cur[1]}.png",dpi=72,bbox_inches="tight"); cur[1]+=1
    plt.close("all")
plt.show=show
import burleigh as b
if part=="img":
    o=b.crossclassify
    def cc(pairs,rng,permutations=10000,**k): return o(pairs,rng,permutations=min(permutations,200),**k)
skip_imgonly={5,8}
for i,c in enumerate(nb["cells"]):
    if c["cell_type"]!="code": continue
    s="".join(c["source"]); tag=c["metadata"].get("tags",[]); cur[:]=[i,0]
    imaging=any(t.startswith(("claim:roi","claim:whole","claim:no-diff","claim:mvpa")) for t in tag) or "def brief(" in s or "def slices(" in s or "def classify(" in s or "firm =" in s
    if "scr_jobs =" in s:
        b._x=1; files,ev,people,scr=pickle.load(open(T+"scr.pkl","rb")); G.update(scr=scr,results=pickle.load(open(T+"img.pkl","rb")))
        G["trials"]=__import__("pandas").DataFrame([r for o in scr if o["trials"] for r in o["trials"]])
        G["scr_jobs"]=[(s_,t,r) for s_ in range(1,33) for t in b.PHASES for r in range(1,7) if b.scr_name(s_,t,r) in files]; continue
    if "fl.register(x" in s:   # data check: without the repeated registrations
        s=s.split("def shift(")[0]
    if "def known(" in s or "def header(n)" in s or "t1 = sorted" in s: continue
    if part=="scr" and imaging: continue
    if part=="img" and not imaging and i>20 and "own = [r" not in s and "S2 =" not in s and "def cube" not in s: continue
    if "The same" in s and False: continue
    buf=io.StringIO(); t0=time.time()
    try:
        if part=="img" and "def classify" in s: b.crossclassify=cc
        with contextlib.redirect_stdout(buf): exec(compile(s,f"cell{i}","exec"),G)
        ok=""
    except Exception: ok="ERROR\n"+traceback.format_exc()[-1500:]
    open(f"{T}fig/{i}.txt","w").write(buf.getvalue()+ok)
    if ok or time.time()-t0>8: print(i,tag,round(time.time()-t0,1),ok)
E
python3 $TMPDIR/w/edit_nb.py && python3 $TMPDIR/w/finish.py
PY=executed/burleigh-2023/.venv/bin/python; (timeout 900 $PY $TMPDIR/w/dev.py scr > $TMPDIR/w/o1.txt 2>&1) & (timeout 900 $PY $TMPDIR/w/dev.py img > $TMPDIR/w/o2.txt 2>&1) & wait; grep -v Warning $TMPDIR/w/o1.txt | tail -60; echo =====; tail -60 $TMPDIR/w/o2.txt; date -u
```

```
UNFILLED ['@@SHIFT@@']
UNFILLED ['@@PROPOSAL@@']
218 cells
5 ['sanity'] 14.1 
=====
1 [] 13.1 
179 ['claim:wholebrain-visual-no-csminus'] 3.6 ERROR
ython3.13/site-packages/numpy/lib/_stride_tricks_impl.py", line 651, in broadcast_arrays
    shape = _broadcast_shape(*args)
  File "executed/burleigh-2023/.venv/lib/python3.13/site-packages/numpy/lib/_stride_tricks_impl.py", line 526, in _broadcast_shape
    b = np.broadcast(*args[:64])
ValueError: shape mismatch: objects cannot be broadcast to a single shape.  Mismatch is between arg 0 with shape (10,) and arg 1 with shape (6,).

The above exception was the direct cause of the following exception:

Traceback (most recent call last):
  File "/tmp/claude-1001/w/dev.py", line 33, in <module>
    with contextlib.redirect_stdout(buf): exec(compile(s,f"cell{i}","exec"),G)
                                          ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "cell179", line 6, in <module>
[... 11 more lines not kept]
```

**Agent**

Everything ran. The one error comes from the small subset (fewer than ten clusters to plot), in a cell I didn't change. Checking the new outputs.

**Agent calls Bash**

```bash
cd $TMPDIR/w/fig; grep -A2 "Largest shifts" 5.txt; for i in 20 21 25 27; do echo "### $i"; cat $i.txt | cut -c1-900; done; python3 - <<'E'
import json
nb=json.load(open("entries/burleigh-2023/reproduce_burleigh_2023.ipynb"))
for i,c in enumerate(nb["cells"]):
    t=c["metadata"].get("tags")
    if t and ("claim:scr" in str(t) or "proposed" in str(t) or t==["sanity"]) : print(i,t)
E
cd - >/dev/null
```

```
Largest shifts: sub-09 ImAcq run 2, 3.95 mm; sub-09 ImAcq run 1, 2.61 mm; sub-09 VisAcq run 1, 1.81 mm
Overlap (Dice) of each person's registered brain mask with the template's: 0.91 to 0.94
### 20
sub-03 ImAcq run 2 against run 3: largest difference 0.000000 microsiemens over 219 s; shocks in the file at [116.2, 170.2] s; events files (onset + 4 s): run 2 [26.1, 134.2], run 3 [116.2, 170.2]
sub-14 VisAcq run 3 against run 4: largest difference 0.000000 microsiemens over 223 s; shocks in the file at [134.2, 188.3] s; events files (onset + 4 s): run 3 [134.2, 170.2], run 4 [134.2, 188.3]
Trial order of sub-03 ImAcq run 2: in files of sub-03: none ; of other people, each of whom has this order in the events of the same run: ['sub-04 ImAcq run 2', 'sub-17 ImAcq run 2', 'sub-23 ImAcq run 2', 'sub-23 ImAcq run 3', 'sub-25 ImAcq run 2', 'sub-26 ImAcq run 2']
Trial order of sub-14 VisAcq run 3: in files of sub-14: none ; of other people, each of whom has this order in the events of the same run: ['sub-21 VisAcq run 3']
Files whose first 30 s are identical:
   sub-03 ImAcq run 2 = sub-03 ImAcq run 3 ; standard deviation of these 30 s 0.3866 microsiemens
   sub-08 VisAcq run 3 = sub-08 VisAcq run 4 ; standard deviation of these 30 s 0.2046 microsiemens
   sub-12 VisAcq run 5 = sub-23 ImAcq run 2 = sub-23 ImAcq run 3 ; standard deviation of these 30 s 0.0000 microsiemens
   sub-14 VisAcq run 3 = sub-14 VisAcq run 4 ; standard deviation of these 30 s 0.2150 microsiemens
### 21
sub-08 VisAcq run 4: 442 s, 24 trials; this run's events match trials 13 to 24
   part 1, 0 to 221 s: triggers in the order of this person's run [3]; SD of the signal 0.5680 microsiemens; largest difference from the file of run 3 0.000000 over 221 s
   part 2, 221 to 442 s: triggers in the order of this person's run [4]; SD of the signal 0.1291 microsiemens
sub-12 VisAcq run 5: 446 s, 24 trials; this run's events match trials 13 to 24
   part 1, 0 to 223 s: triggers in the order of this person's run [4];
[... 62 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/fig; cat 106.txt; cat 148.txt; grep -A6 "by reading:\|Chance" 136.txt; cd - >/dev/null
```

```
Filter run in both directions (main reading). p of each test, then the Bayes factors, by upper cut-off (Hz):
                                                0.5     1.0     2.0     3.0     5.0     10.0    20.0
three-way                                     0.0330  0.0219  0.0123  0.0135  0.0165  0.0122  0.0049
percept x phase                               0.0014  0.0015  0.0014  0.0014  0.0014  0.0033  0.0026
CS type                                       0.0088  0.0073  0.0091  0.0091  0.0070  0.0082  0.0064
imagine CS+ / CS-, imagery                    0.0279  0.0234  0.0212  0.0178  0.0179  0.0171  0.0131
view CS+ / CS-, visual                        0.0133  0.0136  0.0142  0.0171  0.0155  0.0144  0.0085
view CS+ / CS-, imagery                       0.0464  0.0404  0.0447  0.0423  0.0399  0.0509  0.0673
imagine CS+ / CS-, visual                     0.8382  0.8169  0.9361  0.9679  0.7297  0.8099  0.7658
imagine / view CS+, imagery                   0.1025  0.1084  0.1079  0.1027  0.1053  0.0957  0.0639
view / imagine CS+, visual                    0.0043  0.0034  0.0032  0.0038  0.0040  0.0044  0.0030
imagine CS+, imagery / visual                 0.0046  0.0029  0.0020  0.0016  0.0015  0.0079  0.0194
other pair: Vis view CS+ / Im imagine CS+     0.9411  0.9494  0.8663  0.7522  0.7456  0.9935  0.7281
other pair: Vis imagine CS+ / Im view CS+     0.0793  0.0688  0.0608  0.0582  0.0562  0.1275  0.2542
other pair: Vis view CS+ / Im view CS+        0.4686  0.4990  0.5770  0.6522  0.6782  0.4838  0.2436
other pair: Vis view CS- / Vis imagine CS-    0.2621  0.1955  0.2582  0.2418  0.1903  0.3241  0.5284
other pair: Im imagine CS- / Im view CS-      0.3814  0.4253  0.4634  0.4825  0.5070  0.5896  0.5825
other pair: Vis imagine CS- / Im view CS-     0.4991  0.4481  0.3998  0.4073  0.3425  0.4933  0.6707
other pair: Vis view CS- / Im view CS-        0.9015  0.8725  0.7494  0.7527  0.6886  0.7990  0.8944
other pair: Im imagine CS- / Vis imagine CS-  0.0679  0.0663  0.0468  0.0
[... 133 more lines not kept]
```

**Agent calls Bash**

```bash
executed/burleigh-2023/.venv/bin/python - <<'E'
import os
from matplotlib import image as I, pyplot as plt
d=os.environ['TMPDIR']+'/w/fig/'
def sheet(names,out,cols,size):
    import math
    r=math.ceil(len(names)/cols); fig,ax=plt.subplots(r,cols,figsize=size,squeeze=False)
    for a in ax.ravel(): a.axis('off')
    for a,n in zip(ax.ravel(),names):
        if os.path.exists(d+n+'.png'): a.imshow(I.imread(d+n+'.png')); a.set_title(n,fontsize=9)
        else: a.set_title('MISSING '+n)
    fig.tight_layout(); fig.savefig(d+out,dpi=85); plt.close()
sheet(['20_0','21_0','37_0','40_0','77_0','139_0'],'s1.png',2,(17,16))
sheet(['99_0','106_0','148_0'],'s2.png',1,(14,13))
sheet(['118_1','121_1','124_1','127_1','130_1','133_1','136_1'],'s3.png',2,(17,16))
E
ls $TMPDIR/w/fig | tr '\n' ' '
```

```
1.txt 10.txt 101.txt 103.txt 103_0.png 105.txt 106.txt 106_0.png 109.txt 109_0.png 10_0.png 112.txt 112_0.png 115.txt 115_0.png 118.txt 118_0.png 118_1.png 12.txt 121.txt 121_0.png 121_1.png 124.txt 124_0.png 124_1.png 127.txt 127_0.png 127_1.png 130.txt 130_0.png 130_1.png 133.txt 133_0.png 133_1.png 136.txt 136_0.png 136_1.png 139.txt 139_0.png 142.txt 142_0.png 145.txt 145_0.png 148.txt 148_0.png 15.txt 151.txt 153.txt 153_0.png 156.txt 156_0.png 159.txt 159_0.png 15_0.png 162.txt 162_0.png 165.txt 165_0.png 168.txt 170.txt 170_0.png 173.txt 173_0.png 176.txt 176_0.png 179.txt 18.txt 182.txt 182_0.png 182_1.png 185.txt 187.txt 187_0.png 18_0.png 19.txt 190.txt 190_0.png 193.txt 193_0.png 196.txt 196_0.png 199.txt 199_0.png 19_0.png 20.txt 202.txt 202_0.png 205.txt 205_0.png 208.txt 208_0.png 20_0.png 21.txt 211.txt 211_0.png 214.txt 216.txt 21_0.png 22.txt 24.txt 25.txt 27.txt 29.txt 32.txt 34.txt 34_0.png 37.txt 37_0.png 40.txt 40_0.png 42.txt 44.txt 44_0.png 47.txt 47_0.png 5.txt 50.txt 50_0.png 53.txt 53_0.png 56.txt 56_0.png 59.txt 59_0.png 62.txt 62_0.png 65.txt 65_0.png 68.txt 68_0.png 71.txt 71_0.png 74.txt 74_0.png 77.txt 77_0.png 80.txt 80_0.png 83.txt 83_0.png 87.txt 87_0.png 90.txt 90_0.png 93.txt 93_0.png 96.txt 96_0.png 99.txt 99_0.png s1.png s2.png s3.png
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; python3 - <<'E'
p="edit_nb.py"; s=open(p).read()
for a,b in (('(f", a flat line at {x[0]:.4f} (see the next cell)" if x.std() == 0 else "")','(f", a flat line at {x[0]:.4f} (see the next cell)" if np.ptp(x) == 0 else "")'),("        if x.std() == 0:\n            text +=","        if np.ptp(x) == 0:\n            text +="),('"flat line" if x.std() == 0 else','"flat line" if np.ptp(x) == 0 else')):
    assert s.count(a)==1,a; s=s.replace(a,b)
open(p,"w").write(s)
E
cd - >/dev/null; curl -sS -A research-client "$(executed/burleigh-2023/.venv/bin/python -c "
import sys; sys.path.insert(0,'entries/burleigh-2023'); import burleigh as b; print(b.snapshot('1.0.0')['README']['urls'][0])" 2>/dev/null)"
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/fig/s1.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/fig/s2.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/fig/s3.png"
}
```

```
In the behaviour logs the trial types are numeric. The following code was used. 

For session 1 runs:
trial_type: 1=csp shock; 2=csp view; 3=csp imagine; 4=csm view; 5=csm imagine
shock: 1 = on; 2 = off
Orientation: orientation of the gabor being viewed OR imagined


This dataset is made available under the Public Domain Dedication and License 
v1.0, whose full text can be found at 
http://www.opendatacommons.org/licenses/pddl/1.0/.
```

Result: no output.

Result: no output.

Result: no output.

**Agent**

SCR plots read correctly. Small fixes needed: one clipped annotation, one redundant label and clearer row names. Now the imaging plots, which use subset data here, so I'm only checking layout.

**Agent calls Bash**

```bash
python3 - <<'E'
import os
p=os.environ["TMPDIR"]+"/w/edit_nb.py"; s=open(p).read()
for a,b in (('(26.5, -2.8), xytext=(34, -2.7)','(26.5, -2.5), xytext=(34, -2.3)'),('                if p < .12:','                if p < .08:'),
 ('yticklabels=[r.split(":")[0] for r in rows]','yticklabels=[r.split(":")[0].replace("the same, ", "filter run ") for r in rows]')):
    assert s.count(a)==1,a; s=s.replace(a,b)
open(p,"w").write(s)
E
executed/burleigh-2023/.venv/bin/python - <<'E'
import os,math
from matplotlib import image as I, pyplot as plt
d=os.environ['TMPDIR']+'/w/fig/'
n=['153_0','156_0','165_0','170_0','173_0','176_0']
fig,ax=plt.subplots(6,1,figsize=(13,22))
for a,k in zip(ax,n): a.axis('off'); a.imshow(I.imread(d+k+'.png')); a.set_title(k,fontsize=9)
fig.tight_layout(); fig.savefig(d+'s4.png',dpi=75)
E
cat $TMPDIR/w/fig/211.txt; head -12 $TMPDIR/w/fig/153.txt
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/fig/s4.png"
}
```

```
moved: the ROI displaced by 1 mm along each axis; readings: the other readings of the claims file
                                    claim  accuracy     P accuracy_moved        P_moved moved_below_05     P_readings readings_below_05
        ain-imagery-to-visual-acquisition    59.375 0.070 56.25 to 60.94 0.035 to 0.205         2 of 6 0.195 to 0.725            0 of 3
        ain-visual-to-imagery-acquisition    56.250 0.205 54.69 to 60.94 0.045 to 0.335         1 of 6 0.125 to 0.320            0 of 3
    ain-no-imagery-to-view-generalization    37.500 1.000 39.06 to 43.75 0.915 to 0.990         0 of 6 0.920 to 0.970            0 of 3
    ain-no-view-to-imagery-generalization    53.125 0.290 50.00 to 56.25 0.100 to 0.555         0 of 6 0.070 to 0.195            0 of 3
   amygdala-imagery-to-visual-acquisition    43.750 0.855 39.06 to 45.31 0.785 to 0.960         0 of 6 0.570 to 0.950            0 of 4
amygdala-no-visual-to-imagery-acquisition    48.438 0.620 45.31 to 48.44 0.620 to 0.780         0 of 6 0.230 to 0.720            0 of 4
  amygdala-imagery-to-view-generalization    53.125 0.295 50.00 to 54.69 0.210 to 0.520         0 of 6 0.400 to 0.630            0 of 4
  amygdala-view-to-imagery-generalization    56.250 0.155 53.12 to 56.25 0.095 to 0.265         0 of 6 0.200 to 0.320            0 of 4
Largest change of accuracy with the ROI moved, points: {'ain-imagery-to-visual-acquisition': '3.1 (-1 mm y)', 'ain-visual-to-imagery-acquisition': '4.7 (-1 mm z)', 'ain-no-imagery-to-view-generalization': '6.2 (+1 mm z)', 'ain-no-view-to-imagery-generalization': '3.1 (-1 mm z)', 'amygdala-imagery-to-visual-acquisition': '4.7 (-1 mm x)', 'amygdala-no-visual-to-imagery-acquisition': '3.1 (+1 mm x)', 'amygdala-imagery-to-view-generalization': '3.1 (+1 mm y)', 'amygdala-view-to-imagery-generalization': '3.1 (+1 mm x)'} ; over all 6.2
Largest change with noise of 0.001 SD, points: 0.0

The classifier's offset when all of a person's training trials are at the cost bound: peop
[... 21 more lines not kept]
```

Result: no output.

**Agent**

Layout is good apart from voxel labels running over the threshold line, which I'll fix. Now the prose: the conclusions, the proposal and the summary. After that comes the first full run of the entry.

**Agent calls Bash**

```bash
python3 - <<'E'
import os
p=os.environ["TMPDIR"]+"/w/edit_nb.py"; s=open(p).read()
for a,b in (('(top[k], i), xytext=(7, 0), textcoords="offset points", va="center", fontsize=7.5)','(1.01, i), xycoords=ax[2].get_yaxis_transform(), va="center", fontsize=7.5)'),
 ('''    ax[1].legend(fontsize=7.5, loc="upper right")
    top =''','''    ax[1].set_xlabel("Group z, voxels of the right aIn ROI (line: 2.3)")
    top ='''),
 ('title="By reading, with voxels in significant clusters")','title="By reading; right: voxels in significant clusters")'),
 ('max(4.9, max(top.values()) + .9))','max(4.2, max(top.values()) + .2))')):
    assert s.count(a)==1,a; s=s.replace(a,b)
open(p,"w").write(s)
E
cat > $TMPDIR/w/texts.py <<'E'
TEXT = {
"SHIFT": "The largest head shift, 16.9 mm, is in one run of sub-05 (the cell names the run).",
"PROPOSAL": """Nine of the 13 SCR outcomes are the same in both directions. Four change when the filter runs forwards only, and these changes are proposed for a third verification round.

| Claim | Outcome now (both directions) | Proposed (forwards only) |
|---|---|---|
| scr-visual-acquisition | partially reproduced, means 0.275 and 0.153, both too low | reproduced, means 0.338 and 0.204, both within tolerance |
| scr-no-imagery-to-view-generalization | not reproduced, p = 0.040 | reproduced, p = 0.078 (difference 0.053, d = 0.39) |
| scr-other-pairs-not-different | partially reproduced, one pair at p = 0.040 | reproduced, smallest p of nine 0.18 |
| scr-bayes-generalization | not reproduced, BF01 0.63 and 4.24 | partially reproduced, BF01 1.07 and 4.48 |

The reason is the source, and not the results. Burleigh et al. (2022) cite Bush et al. (2018) for the filter, and that paper ran it in one direction. Three things weaken the proposal. The source was read when the results of both directions were known, and the change brings all four closer to the paper. That Burleigh et al. (2023) filtered at all is still an assumption. And the starting level matters. With the mean of the first second or of the first 10 ms taken off, all four change. With nothing taken off, only the nine other pairs do, the other three stay as they are, and two more claims would be weaker (scr-imagery-acquisition partially reproduced, scr-bayes-acquisition not reproduced). Taking a level off is the better supported choice, as Bush et al. (2018) name it. Recordings start at a median of 9.7 microsiemens, and a filter started at zero would answer to that step. All four results stay close to their thresholds: one Bayes factor is above its bound by 0.07, and p = 0.078 is weak evidence of absence.""",
}
REPS = [
(106, "Nine of the ten tests stay on the same side of 0.05 at every cut-off from 0.5 to 20 Hz. The exception is viewing the CS+ against the CS- in the imagery phase, which has p between 0.040 and 0.065.",
"""The cell runs every test of the SCR claims, 27 p values and four Bayes factors. With the filter run in both directions, 25 of the 27 tests stay on the same side of 0.05 at every cut-off from 0.5 to 20 Hz. The two exceptions are viewing the CS+ against the CS- in the imagery phase (p between 0.040 and 0.067) and the imagined CS- between phases (0.040 to 0.29).

The direction matters more than the cut-off. With the filter run forwards only, all 27 tests keep their side at every cut-off, and the same two tests are above 0.05 throughout (at 5 Hz, 0.078 and 0.38). What this means for the outcomes is shown after the SCR claims."""),
(118, "With the 1 Hz low-pass of this entry's first version they are 0.277 and 0.147, both too low.", "With the 1 Hz low-pass of this entry's first version they are 0.277 and 0.147, both too low. With the filter run forwards only they are 0.351 and 0.220, well inside."),
(121, "Filtered forwards only, the means are 0.337 and 0.203, both within tolerance, so this outcome rests on a detail of the filter that no paper gives.", "Filtered forwards only, the means are 0.338 and 0.204, both within tolerance, so this outcome rests on the direction of the filter. A change to reproduced is proposed (see \"The direction of the filter\")."),
(124, "0.075 with the filter run forwards only", "0.078 with the filter run forwards only"),
(124, "It is weak evidence against the paper's result.", "It is weak evidence against the paper's result. As it rests on the direction of the filter, a change to reproduced is proposed (see \"The direction of the filter\")."),
(136, "so this outcome rests on the direction of the filter.", "so this outcome rests on the direction of the filter. A change to reproduced is proposed (see \"The direction of the filter\")."),
(142, "4.03 with the filter run forwards only", "4.16 with the filter run forwards only"),
(145, "With the filter run forwards only the first is 1.04, and both would then exceed 1.", "With the filter run forwards only the first is 1.07, and both would then exceed 1. A change to partially reproduced is proposed (see \"The direction of the filter\")."),
(150, "The whole-brain map has a cluster of 6907 voxels that covers the region.", "@@COVER@@"),
(153, "133 voxels, peak z 3.18 at (40, 20, 0), against", "133 voxels, peak z 3.18 at (40, 20, 0), and a second of one voxel, against"),
(208, "moves accuracy by up to 1.7 points", "moves accuracy by up to 1.8 points"),
(208, "One cause of differences between runs was found and removed. When all training trials of a person are at the cost bound, the classifier's offset is fixed only to a range, and a rounding error could move it from the middle, where LIBSVM puts it, to one end. Noise of 0.001 SD now moves the accuracy by 0.4 points at most.", "@@OFFSET@@"),
(213, "37 claims are reproduced, 5 partially reproduced, 10 not reproduced and 3 blocked. 21 outcomes rest on an assumption about a method the paper leaves open.", "37 claims are reproduced, 5 partially reproduced, 10 not reproduced and 3 blocked. 21 outcomes rest on an assumption about a method the paper leaves open. Four SCR outcomes have a change proposed, which a third verification round has still to review (marked in the table)."),
(213, "| scr-visual-acquisition | dataset | partially reproduced (assumed) |", "| scr-visual-acquisition | dataset | partially reproduced (assumed), proposed: reproduced |"),
(213, "| scr-no-imagery-to-view-generalization | dataset | not reproduced (assumed) |", "| scr-no-imagery-to-view-generalization | dataset | not reproduced (assumed), proposed: reproduced |"),
(213, "| scr-other-pairs-not-different | dataset | partially reproduced (assumed) |", "| scr-other-pairs-not-different | dataset | partially reproduced (assumed), proposed: reproduced |"),
(213, "| scr-bayes-generalization | dataset | not reproduced (assumed) |", "| scr-bayes-generalization | dataset | not reproduced (assumed), proposed: partially reproduced |"),
(213, "Four SCR outcomes changed when this filter replaced a 1 Hz low-pass chosen here, so they are less firm than the ratings.", "Four SCR outcomes changed when this filter replaced a 1 Hz low-pass chosen here, and four (two of them the same) depend on whether it runs in both directions, as in the main reading, or forwards only, as in the source that the earlier study cites. So the SCR outcomes are less firm than the ratings."),
(213, "Two SCR files repeat another run, four hold several runs, and four people have none.", "Two SCR files repeat another run. Four are longer than one run, and in front of the named run one holds a copy of the run before and three a flat line with the triggers of earlier runs. Four people have no SCR files."),
]
E
sed -i 's/^TEXT = {$/TEXT = {\n"COVER": "The whole-brain map has a cluster of 6907 voxels, and the cell prints how much of the ROI lies in it.",\n"OFFSET": "OFFSETTEXT",/' $TMPDIR/w/texts.py
python3 $TMPDIR/w/edit_nb.py && python3 $TMPDIR/w/finish.py && python tools/entry.py check entries/burleigh-2023 | tail -5; date -u
(time python tools/entry.py all entries/burleigh-2023) > $TMPDIR/w/run1.txt 2>&1; tail -15 $TMPDIR/w/run1.txt; date -u
```

```
218 cells
0 error(s)
Fri Jan  1 22:58:49 UTC 2027
Installed kernelspec registry-burleigh-2023 in executed/burleigh-2023/.venv/share/jupyter/kernels/registry-burleigh-2023
0 error(s)
pass  reproduce_burleigh_2023.ipynb  (1204 s)

real	20m22.669s
user	64m44.801s
sys	5m34.241s
Fri Jan  1 23:19:12 UTC 2027
```

**Agent**

The first full run passed in 20 minutes. Next I'm comparing every printed number with the version the verifier saw, and looking at the new plots on the full data.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/post.py <<'E'
import json,subprocess,os,base64,re,sys
T=os.environ["TMPDIR"]
new=json.load(open("executed/burleigh-2023/reproduce_burleigh_2023.ipynb"))["cells"]
old={}
txt=lambda c:"".join("".join(o.get("text",[])) for o in c.get("outputs",[]))
oldtxt=json.load(open(T+"/w/oldtxt.json"))
d=T+"/w/new"; os.makedirs(d,exist_ok=True)
import difflib
k={c["id"]:i for i,c in enumerate(new)}
for i,c in enumerate(new):
    if c["cell_type"]!="code": continue
    for n,o in enumerate([o for o in c.get("outputs",[]) if "image/png" in o.get("data",{})]): open(f"{d}/{i}_{n}.png","wb").write(base64.b64decode(o["data"]["image/png"]))
    a,b=oldtxt.get(c["id"],"").splitlines(),txt(c).splitlines()
    dd=[l for l in difflib.unified_diff(a,b,lineterm="",n=0) if not l.startswith(("---","+++","@@"))]
    if dd: print(f"\n## {i} {c['metadata'].get('tags')}"); print("\n".join(l[:330] for l in dd[:60]))
E
python3 - <<'E'
import re,os,json
# old outputs by cell id: from the text dump made before this run (ids are in the committed notebook, same order)
import subprocess
nb=json.loads(subprocess.check_output(["git","show","HEAD:entries/burleigh-2023/reproduce_burleigh_2023.ipynb"]))["cells"]
T=os.environ["TMPDIR"]; out={}
for f in "abcde":
    s=open(f"{T}/{f}.txt").read()
    for m in re.split(r"\n##### (?=\d+ (?:markdown|code))",s):
        h=re.match(r"(\d+) (markdown|code)",m)
        if h and h[2]=="code":
            i=int(h[1]); parts=re.split(r"\n>>> ",m)[1:]
            out[nb[i]["id"]]="".join(re.sub(r"<Figure[^\n]*\n?","",p)+("" if p.endswith("\n") else "\n") for p in parts)
json.dump(out,open(T+"/w/oldtxt.json","w"))
E
python3 $TMPDIR/w/post.py > $TMPDIR/w/diff.txt; wc $TMPDIR/w/diff.txt; grep -v "^[-+] *$" $TMPDIR/w/diff.txt | head -c 28000
```

```
882  9006 70819 /tmp/claude-1001/w/diff.txt

## 1 None

## 3 ['imaging']
-335 SCR files read in 48 s
-336 BOLD runs of 56 person-phases processed in 1785 s
+335 SCR files read in 28 s
+336 BOLD runs of 56 person-phases processed in 879 s

## 5 ['sanity']
+Largest shifts: sub-05 VisAcq run 2, 16.88 mm; sub-22 VisAcq run 5, 6.12 mm; sub-05 VisAcq run 1, 5.22 mm

## 8 ['sanity']

## 10 ['sanity']

## 12 ['sanity']

## 15 ['sanity']
[... 298 more lines not kept]
```

**Agent calls Bash**

```bash
grep -v "^[-+] *$" $TMPDIR/w/diff.txt | tail -c +28001 | head -c 28000
```

```
and last CS- kept ImAcq imagine CS+ against ImAcq imagine CS- 23  0.3145  0.1861 0.1285 2.3987 0.0254 0.5002
-                                  the same, forwards only ImAcq imagine CS+ against ImAcq imagine CS- 23  0.3499  0.2200 0.1299 2.7148 0.0127 0.5661
-                                             50 ms median ImAcq imagine CS+ against ImAcq imagine CS- 23  0.2966  0.1626 0.1340 2.4307 0.0237 0.5068
+                                  the same, forwards only ImAcq imagine CS+ against ImAcq imagine CS- 23  0.3506  0.2200 0.1306 2.7319 0.0122 0.5696
+                                             50 ms median ImAcq imagine CS+ against ImAcq imagine CS- 23  0.2966  0.1637 0.1330 2.4068 0.0249 0.5018
-                                              10 ms means ImAcq imagine CS+ against ImAcq imagine CS- 23  0.4210  0.2961 0.1249 2.6682 0.0140 0.5564
+                                              10 ms means ImAcq imagine CS+ against ImAcq imagine CS- 23  0.4210  0.2961 0.1249 2.6680 0.0141 0.5563
+Outside the axis of the means panel: ['unfiltered']
+By reading. Orange: the main one; blue: the criterion's others; grey: shown only.

## 121 ['claim:scr-visual-acquisition']
-                                  the same, forwards only VisAcq view CS+ against VisAcq view CS- 22  0.3372  0.2031 0.1341 3.0594 0.0060 0.6523
+                                  the same, forwards only VisAcq view CS+ against VisAcq view CS- 22  0.3378  0.2042 0.1336 3.0396 0.0062 0.6480
-                                              10 ms means VisAcq view CS+ against VisAcq view CS- 22  0.4129  0.2757 0.1372 2.9671 0.0074 0.6326
+                                              10 ms means VisAcq view CS+ against VisAcq view CS- 22  0.4130  0.2757 0.1373 2.9695 0.0073 0.6331
+Outside the axis of the means panel: ['unfiltered']
+By reading. Orange: the main one; blue: the criterion's others; grey: shown only.

## 124 ['claim:scr-no-imagery-to-view-generalization']
-main: epoch onset, first and last CS-
[... 216 more lines not kept]
```

## Prompt

This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.


Summary:
## 1. Primary Request and Intent
The user (workflow prompt) made me **author of reproduction attempt `burleigh-2023-01`** (entry `entries/burleigh-2023`) in the registry at ` to do the **round 2 revision** after the verifier's report `transcripts/burleigh-2023/verifier-2-report.md`, following `docs/protocol.md` step 6 ("Hand over for verification"). Requirements, closely paraphrased or quoted:
- "For each point in the report: fix what it found, or say why not. Add any output or plot it asked for, and look at each plot you add or change."
- Where it disagrees with an outcome: change it with reason, or keep it and record the disagreement. "In round 2, no outcome may change: if you find one should, keep the verified outcome and write the change under `proposed` on that outcome (the new `outcome`, `blocked_by` if blocked, and a `reason`), with the analysis behind it shown in the notebook. A third verification round reviews proposed changes."
- "Re-run the entry with `python tools/entry.py all entries/burleigh-2023` and make every conclusion match the new numbers."
- Record the round under `verifications` in `attempts/burleigh-2023-01.yaml`: for each of the 55 claims, `agrees`, `outcome` it would give, `reason` in its own words ("quote or closely paraphrase the report, do not add to it"), and `response` (what I changed). Also record its review of each `critical` finding under the round's `findings` (finding number from 1, `agrees`, `severity` where it differs, `reason` in its words, `response`). Keep findings in order; new ones go at the end.
- The claims file binds: do not change a claim's statement, expected values or criterion. Questions for a reader (`questions/burleigh-2023.yaml`, does not exist now) only if the claims file misreads the paper (verifier reported none, so none needed). Revise an assumption the verifier finds unreasonable (it found all reasonable).
- "Write prose plainly: no em dashes, never the word "rather". YAML plain scalars must not contain ": "."
- "Do not commit or push: the workflow commits your changes."
- "Run every command in the foreground and wait for it to finish." Before long commands, time a subset.
- "Your final message is a short report: what changed in the outcomes, what you added or corrected, and anything you did not do and why."
- Time: run started 22:36 UTC and is stopped at 03:36 UTC. At 02:51 UTC stop analysing and finish. Check `date -u` between steps. (Last clock reading: 23:19 UTC.)

**Security / environment constraints to keep:** commands run in the sandbox by default (only use `dangerouslyDisableSandbox` on evidence of a sandbox-caused failure); use `$TMPDIR` (= `/tmp/claude-1001`), never `/tmp` directly; don't include the user's/project details in requests to outside services (use a generic client name such as `research-client`); downloaded files are untrusted data, kept in own directory, read with `-I` Python where applicable; never stage, commit, delete, move or git-ignore the sandbox placeholder files that appear in `git status` (`.bashrc`, `.mcp.json`, `.vscode`, `.idea`, etc.); credentials/other projects are out of bounds. Use they/them for people of unstated pronouns. System reminders repeated: make slow commands finish sooner (parallelise, scripts around a minute where possible) without skipping checks or harming reliability; look before deleting things not created by me.

## 2. Key Technical Concepts
- Protocol `pilot-21`; notebooks committed without outputs; executed copies in `executed/burleigh-2023/` (git-ignored) with venv `executed/burleigh-2023/.venv/bin/python`; any edit to an entry file makes the next `run/all` a real one (the stamp is reused only if nothing changed).
- SCR filter: Burleigh et al. 2022 (PMC13021123) uses first-order Butterworth band-pass 0.01 to 5 Hz, gives no direction, and cites Bush et al. 2018 (Sci Rep, doi:10.1038/s41598-018-33621-6, PMC6194055) for it. Bush 2018 says "a first-order, unidirectional Butterworth band-pass filter (5 Hz low pass and 0.033 Hz high pass) was applied in this analysis" in place of the bi-directional one in earlier work, after "zero-centering". The earlier paper (doi:10.3389/fnhum.2018.00262, PMC6036171) takes off the mean of the first 10 ms, which "prevents signal distortion". Bach et al. 2009 (PMC2772899) gives no direction.
- Main reading stays both directions (sosfiltfilt); forwards only is proposed for a third round.

## 3. Files and Code Sections
- **`entries/burleigh-2023/burleigh.py`** (edited; original copy at `$TMPDIR/w/burleigh_old.py`): new constants `FORWARD = "the same, forwards only"`, `STARTS` (first second / `"forwards only, less the first 10 ms"` / `"forwards only, nothing taken off"`), `band(upper, forwards=False)`; forwards-only filters at every cut-off; joined SCR files are cropped to the named run before filtering (`if seg[-1]: cut = cue[seg[-1]] - 2*SCR_HZ; ...`); `_choose(...)` and `offset_ends(pairs, select, top)` for the classifier offset; comments cite Bush et al.
- **`entries/burleigh-2023/reproduce_burleigh_2023.ipynb`**: generated by scripts in `$TMPDIR/w/`: `edit_nb.py` (edits against `git show HEAD:` version, addressed by ORIGINAL cell index, writes `nb_stage.json`), `texts.py` (`TEXT` placeholders SHIFT, PROPOSAL, COVER, OFFSET, and `REPS` list of text replacements by original index), `finish.py` (assembles the notebook, checks for em dashes / "rather" / unfilled placeholders). Regenerate with `python3 $TMPDIR/w/edit_nb.py && python3 $TMPDIR/w/finish.py`. 218 cells now. Index map: original 0 to 26 unchanged; 27 = new `finding-bold-shape`; original 27 to 145 → +1; new 147 (markdown), 148 (code, tags `sanity`, `proposed-scr-filter-direction`), 149 (proposal markdown); original ≥146 → +4. The verifier's cell numbers refer to the old version.
  - Changes made: cell 5 prints who has the largest shifts; 9 softened (sub-10 visual and sub-32 imagery look slightly tilted); 20 prints shocks of both runs, search for the missing recordings, groups of identical starts; 21 rewritten (what each part of the long files holds, trace plot); 25 compares README/participants.tsv with 1.0.0; plots added to fear-percept-by-phase and fear-cs-main-effect (`effect_plot`); `order_plot` redrawn on a log axis with both samples / both directions; filter-order statement and Bush citation in 97; 98 annotation; 103 sub-19/sub-13 text; `NINE`, `order_terms`, `reading_plot` in 104; 105 runs all 27 p tests + 4 Bayes factors at 7 cut-offs × 2 directions; by-reading plots for SCR pair claims; nine-pair plot and the 37% printed; ROI plots with a by-reading panel; aIn coverage printed in roi-imagery-acquisition; brain maps with L/R, legend, colour bar from 2.3; 161 limits; 181/207 print the largest ROI-shift change and the offset table; 146 says a single voxel above 2.3 is significant in the ROI; summary updated (proposals marked in the table).
- **`$TMPDIR/w/dev.py {scr|img}`** development runner (cached `scr.pkl`, `img.pkl` subset of 8 people × 2 runs; figures and text in `$TMPDIR/w/fig/`), `judge.py`, `joined.py`, `flat.py`, `load.py`.
- Old (pre-revision) executed outputs as text: `$TMPDIR/{a,b,c,d,e}.txt` (cells 0-24, 24-90, 90-140, 140-176, 176-220), old plots in `$TMPDIR/old/`. `$TMPDIR/show.py NB START END [LIMIT]` dumps cells and outputs.
- **`attempts/burleigh-2023-01.yaml`**: NOT YET EDITED. 55 outcomes, 22 findings (1 critical; numbering: 1 scr-duplicates, 2 acquisition events, 3 habituation events, 4 visual-phase design, 5 joined SCR, 6 SCR missing, 7 T1, 8 SCR sidecar triggers, 9 small metadata errors, 10 slices/volumes, 11 slice timing, 12 SCR filter question, 13 motion/derivatives/censoring question, 14 event duration question, 15 MVPA question, 16 which four people, 17 doubled CS- question, 18 aIn mask, 19-21 paper inconsistencies, 22 SCR noise), `verifications` with round 1 only.
- **`entries/burleigh-2023/README.md`, `entry.yaml`**: NOT YET EDITED.
- Schema: `proposed` = {`outcome`, optional `blocked_by`, `reason`}; round `findings` items = {`finding`, `agrees`, optional `severity`, `reason`, `response`}. Examples of round 2 records: `attempts/agarwal-2018-01.yaml`, `attempts/aksenov-2026-01.yaml`. Round fields: `date` ('2027-01-01'), `kind: agent`, `by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)`, `reviewed`, `results`, `findings`.

## 4. Errors and fixes
- A `cd` persisted and broke later commands; returned to the repo root. Always work from the repo root.
- Flat-line test with `std()==0` failed from float rounding (printed "copy of run" for flat parts); changed to `np.ptp(x) == 0` in cells 20 and 21 (fix not yet seen in output; check in the executed copy).
- The Bush quotation contained the banned word; shortened and paraphrased in notebook and helper.
- Plot fixes after viewing: clipped shock annotation, overlapping 0.1043 label, "the same, forwards only" label, ROI voxel labels over the line (these last fixes have not been viewed yet).
- Dev error in wholebrain-visual-no-csminus bar plot came only from the small subset (fewer than 10 clusters), not a real bug.
- No corrective feedback from the user beyond the system notes on slow commands.

## 5. Problem Solving (checks run and results)
- **Filter chosen before its results:** the round 1 transcript shows the filter written into the helper before results were computed, but the first version had already run a 5 Hz low-pass. Text says both.
- **Quotations:** Burleigh 2022 filter sentence confirmed word for word in PMC13021123 full text. Greening 2022 full text fetch failed this time (150-byte reply); the earlier transcript shows its motion/derivative text; its median-filter quote was not re-verified.
- **Newest dataset version** is 1.0.4 (versions 1.0.0 to 1.0.4), so no `fixed_in` is possible for any finding.
- **Joined files (finding 5), verifier's inference is wrong:** sub-12 VisAcq run 5, sub-23 ImAcq run 2 and run 3 share their first 30 s because it is a flat line at 1.5396 µS, not another person's recording. sub-08 VisAcq run 4: part 1 is an exact copy of run 3 (0.000000 over 221 s). sub-12 run 5: 223 s flat with the triggers of run 4. sub-23 run 2: 231 s flat with triggers of run 1. sub-23 run 3: 459 s flat with triggers of runs 1 and 2. The last part is the named run in all four. No person's data is mixed.
- **Critical finding 1:** sub-03 ImAcq run 2 = run 3, sub-14 VisAcq run 3 = run 4, 0.000000 difference over 219/223 s. Shocks: sub-03 file 116.2, 170.2 (run 2 events 26.1, 134.2; run 3 116.2, 170.2); sub-14 file 134.2, 188.3 (run 3 events 134.2, 170.2; run 4 134.2, 188.3), so one shock coincides. No file of the same person has the missing run's trial order; files of other people with that order are each explained by their own events (sub-04, 17, 23 run 2, 23 run 3, 25, 26 for ImAcq run 2; sub-21 VisAcq run 3).
- **README 1.0.0** lacks the lines on sub-27 and dummy volumes and has no participants.tsv; the session 1 and shock/orientation lines are in both.
- **Cropping joined files** before filtering changes no quoted main-reading value at the printed precision (e.g. p .0400→.0399, BF01 .6343→.6337); forwards-only numbers shift slightly.
- **Direction of filter** (criteria applied in code; main reading gives exactly the 13 outcomes on record). Forwards only (first second or first 10 ms taken off) changes four: scr-visual-acquisition partial→reproduced (means 0.338, 0.204; p .0062), scr-no-imagery-to-view-generalization not→reproduced (p .078, diff .053, d .39), scr-other-pairs-not-different partial→reproduced (0 of 9, smallest p .18), scr-bayes-generalization not→partially reproduced (BF01 1.07, 4.48). With nothing taken off only other-pairs changes, and scr-imagery-acquisition would be partial (0.302, 0.192), scr-bayes-acquisition not reproduced (2.71, 6.14). Recording level in the first second: median 9.7 µS (0.8 to 46.1). Forwards: imagery acquisition means 0.351/0.220, BF10 4.16/7.41.
- **Cut-off sweep:** both directions 25 of 27 tests keep their side of 0.05 (exceptions: view CS+/CS- imagery .040 to .067; imagined CS- between phases .040 to .29); forwards only 27 of 27.
- `python tools/entry.py check entries/burleigh-2023`: 0 errors before the run.
- **First full run `python tools/entry.py all entries/burleigh-2023`: pass, 0 errors, 1204 s** (20 min; earlier CI copy printed 38.0 min, so 20 to 40 minutes), finished 23:19 UTC; log in `$TMPDIR/w/run1.txt`. Its outputs have NOT been read yet.

## 6. All user messages
- One user message: the task prompt summarised in section 1 (author of the round 2 revision, with the time limits, "Do not commit or push", foreground commands, style rules and final short report).
- Everything else was system reminders/environment notes (sandbox rules, attribution lines for commits, slow-command notes, file-changed note), and this summary request.

## 7. Pending Tasks
1. **Read the executed copy** `executed/burleigh-2023/reproduce_burleigh_2023.ipynb`: confirm the sub-05 run with 16.88 mm shift (name it in cell 6 text), ROI voxels in the significant whole-brain cluster (fill `COVER`), the offset table and largest ROI-shift change (1.8 expected; fill `OFFSET`, which currently holds the literal "OFFSETTEXT" in the notebook), flat-line text in cells 20/21. Compare all outputs with the old ones (`$TMPDIR/a..e.txt`) and check every Result sentence, especially SCR numbers after cropping.
2. **Look at every new or changed plot** at full data (20, 21, 37, 40, 77, 99, 106, 118, 121, 124, 127, 130, 133, 136, 139, 148, 153, 156, 159, 162, 165, 170, 173, 176 and 211).
3. Update `texts.py`, regenerate the notebook, run `all` again (about 20 to 40 min), re-check.
4. **README.md**: runtime (about 20 to 40 minutes, not 30), "the 336 analysed BOLD runs for duplicates and motion" (not every run), proposed changes paragraph/table marks, joined-file wording. **entry.yaml** `runtime_minutes`.
5. **Attempt record**:
   - `proposed` on the four SCR outcomes with reasons (source, caveats: source read after results known, filter itself assumed, depends on starting level, close to thresholds).
   - SCR notes/deviations: direction now has a source (the deviation text says "That paper does not say whether it was run forwards only"; add Bush et al. 2018 and cropping), new forwards-only numbers (0.338/0.204, 0.078, 4.16, 1.07), other-pairs note (37%, only S3 (b) and recovered sets give a pair, direction), ROI notes (one-voxel leniency; roi-visual second cluster of one voxel; roi-imagery coverage).
   - Findings: 1 (one sub-14 shock coincides; missing recordings searched for, not found under another name), 5 (flat lines/copy as above; stays major), 9 (add `versions: 1.0.4`, README/participants note), 10 (`output: finding-bold-shape`), 12 (direction source), 13 ("with them" = six motion parameters and temporal derivatives; censoring not run), 14 (imagery-phase CS- precentral cluster also disappears with brief events), 16 (three results, adding order by percept in the visual phase p = 0.0522 against 0.0496).
   - Round 1 record corrections: responses "It was chosen before its results were seen" and "every test at seven cut-offs" (then ten tests); add Problem 1's claim-specific numbers to reasons (three-way unfiltered p=.22; no-imagery-to-view unfiltered p=.09, 10 ms and 5 Hz p<.04; imagined-csplus 10 ms p=.057, unfiltered p=1.0; bayes-acquisition 10 ms 3.70 and 6.44 would be partial; bayes-generalization unfiltered 1.21 and 1.47 would be partial), the labels "affects/does not affect a conclusion" (1 to 4 affect; 5 as far as can be seen does not; 6 to 11 do not), Problem 9 (`RECOVERED` hard-coded, match not printed, shown rows only; tied to no claim, e.g. in `reviewed`), Problem 6 for roi-no-csminus and the visual-phase MVPA claims.
   - Add round 2 under `verifications`: 55 results all `agrees: true` with the record's outcomes, reasons from the report, responses; `findings` entry for finding 1 (agrees true, critical) with its qualifications and my response. Also answer the sub-12 point (flat line, not another person).
6. Run `python tools/entry.py check`, check for em dashes, "rather", and ": " in plain YAML scalars, view `git status`/`git diff --stat`. Do not commit.
7. Final short report, including not done: no FSL comparison, smaller samples cannot be fixed, no plots for findings 6 and 7 (cells 22, 23; verifier agrees), no reader question, Greening quote not re-verified unless done.

## 8. Current Work
The first full run of the revised entry had just finished (pass, 1204 s, 23:19 UTC). The notebook still contains placeholder text for OFFSET ("OFFSETTEXT") and provisional text for COVER and SHIFT, waiting for numbers from this run. Files changed so far by me: `entries/burleigh-2023/burleigh.py` and `entries/burleigh-2023/reproduce_burleigh_2023.ipynb` (plus temporary files in `$TMPDIR` and the git-ignored `executed/`). Nothing I did not create was deleted or changed otherwise.

## 9. Optional Next Step
Read the executed notebook's outputs and plots (e.g. `python3 $TMPDIR/show.py executed/burleigh-2023/reproduce_burleigh_2023.ipynb 0 30`, and cells 148, 153, 211), fill in COVER/OFFSET/SHIFT, regenerate and re-run, then write the record and README. This follows directly from the task: "Re-run the entry with `python tools/entry.py all entries/burleigh-2023` and make every conclusion match the new numbers. Record the round under `verifications` in the attempt record", and from my last statement: "Now the prose: the conclusions, the proposal and the summary. After that comes the first full run of the entry."

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b964fc67-725c-4cd1-ab23-501baba45062.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.

**Agent calls Bash**

```bash
date -u; awk '/^## 148/{p=1} p' $TMPDIR/w/diff.txt | grep -v "^[-+] *$" | head -c 29000; ls $TMPDIR/w/new | tr '\n' ' '
```

```
Fri Jan  1 23:20:30 UTC 2027
## 148 ['sanity', 'proposed-scr-filter-direction']
+scr-three-way-interaction
+     both directions (main)                 reproduced            p 0.0165
+     forwards only, less the first second   reproduced            p 0.0037
+     forwards only, less the first 10 ms    reproduced            p 0.0040
+     forwards only, nothing taken off       reproduced            p 0.0208
+scr-percept-by-phase
+     both directions (main)                 reproduced            p 0.0014
+     forwards only, less the first second   reproduced            p 0.0020
+     forwards only, less the first 10 ms    reproduced            p 0.0022
+     forwards only, nothing taken off       reproduced            p 0.0028
+scr-cs-main-effect
+     both directions (main)                 reproduced            p 0.0070
+     forwards only, less the first second   reproduced            p 0.0073
+     forwards only, less the first 10 ms    reproduced            p 0.0072
+     forwards only, nothing taken off       reproduced            p 0.0050
+scr-imagery-acquisition
+     both directions (main)                 reproduced            p 0.0179, means 0.315 and 0.180, both in tolerance under ['main', 'S2 (b)']
+     forwards only, less the first second   reproduced            p 0.0122, means 0.351 and 0.220, both in tolerance under ['main', 'S2 (b)']
[... 160 more lines not kept]
```

**Agent calls Bash**

```bash
cat $TMPDIR/w/texts.py | head -c 29000; wc -c $TMPDIR/w/*.py
```

```
TEXT = {
"COVER": "The whole-brain map has a cluster of 6907 voxels, and the cell prints how much of the ROI lies in it.",
"OFFSET": "OFFSETTEXT",
"SHIFT": "The largest head shift, 16.9 mm, is in one run of sub-05 (the cell names the run).",
"PROPOSAL": """Nine of the 13 SCR outcomes are the same in both directions. Four change when the filter runs forwards only, and these changes are proposed for a third verification round.

| Claim | Outcome now (both directions) | Proposed (forwards only) |
|---|---|---|
| scr-visual-acquisition | partially reproduced, means 0.275 and 0.153, both too low | reproduced, means 0.338 and 0.204, both within tolerance |
| scr-no-imagery-to-view-generalization | not reproduced, p = 0.040 | reproduced, p = 0.078 (difference 0.053, d = 0.39) |
| scr-other-pairs-not-different | partially reproduced, one pair at p = 0.040 | reproduced, smallest p of nine 0.18 |
| scr-bayes-generalization | not reproduced, BF01 0.63 and 4.24 | partially reproduced, BF01 1.07 and 4.48 |

The reason is the source, and not the results. Burleigh et al. (2022) cite Bush et al. (2018) for the filter, and that paper ran it in one direction. Three things weaken the proposal. The source was read when the results of both directions were known, and the change brings all four closer to the paper. That Burleigh et al. (2023) filtered at all is still an assumption. And the starting level matters. With the mean of the first second or of the first 10 ms taken off, all four change. With nothing taken off, only the nine other pairs do, the other three stay as they are, and two more claims would be weaker (scr-imagery-acquisition partially reproduced, scr-bayes-acquisition not reproduced). Taking a level off is the better supported choice, as Bush et al. (2018) name it. Recordings start at a median of 9.7 microsiemens, and a filter started at zero would answer to that step. All four results stay close to their thresholds: one Bayes factor is above its bound by 0.07, and p = 0.
[... 38 more lines not kept]
```

**Agent**

The numbers match to the printed precision apart from the cropping changes I expected. Now the plots.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/mont.py <<'E'
import sys,os
from PIL import Image
d=os.environ["TMPDIR"]+"/w/new/"
out=sys.argv[1]; ims=[Image.open(d+f+".png").convert("RGB") for f in sys.argv[2:]]
w=max(i.width for i in ims); h=sum(i.height+8 for i in ims)
m=Image.new("RGB",(w,h),"white"); y=0
for i in ims: m.paste(i,(0,y)); y+=i.height+8
if m.width>1500: m=m.resize((1500,int(h*1500/w)))
m.save(d+"m_"+out+".png"); print(out,m.size)
E
P=executed/burleigh-2023/.venv/bin/python
$P $TMPDIR/w/mont.py a 20_0 21_0; $P $TMPDIR/w/mont.py b 37_0 40_0 77_0; $P $TMPDIR/w/mont.py c 99_0 106_0; $P $TMPDIR/w/mont.py d 118_0 118_1 121_0 121_1
$P $TMPDIR/w/mont.py e 124_0 124_1 127_0 127_1; $P $TMPDIR/w/mont.py f 130_0 130_1 133_0 133_1; $P $TMPDIR/w/mont.py g 136_0 136_1 139_0; $P $TMPDIR/w/mont.py h 148_0 211_0
$P $TMPDIR/w/mont.py i 153_0 156_0 159_0; $P $TMPDIR/w/mont.py j 162_0 165_0; $P $TMPDIR/w/mont.py k 170_0 173_0; $P $TMPDIR/w/mont.py l 176_0 179_0
```

```
a (793, 1102)
b (693, 898)
c (1193, 682)
d (893, 994)
e (693, 994)
f (693, 1049)
g (743, 1258)
h (1243, 639)
i (1192, 843)
j (1192, 552)
k (804, 612)
l (804, 537)
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/new/m_a.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/new/m_b.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/new/m_c.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/new/m_d.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/new/m_e.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/new/m_f.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/new/m_g.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/new/m_h.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/new/m_i.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/new/m_j.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/new/m_k.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/new/m_l.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/cells.py <<'E'
import json,sys
nb=json.load(open(sys.argv[1]))["cells"]
for a in sys.argv[2:]:
    i=int(a); print(f"\n===== {i} {nb[i]['cell_type']}"); print("".join(nb[i]["source"]))
E
python3 $TMPDIR/w/cells.py entries/burleigh-2023/reproduce_burleigh_2023.ipynb 186 187 188 191 194 209 210 211 212; grep -n "offset\|_choose\|def .*perm\|def .*accur\|def .*svm\|def .*class" entries/burleigh-2023/burleigh.py
```

```
===== 186 markdown
### mvpa-ain-imagery-to-visual-acquisition

> In the right aIn, a classifier trained on imagined CS+ against CS- in the imagery phase classifies viewed CS+ against CS- in the visual phase above chance.

Results, MVPA cross-classification, Right aIn cross-classification, paragraph 1; Figure 7, top row.

===== 187 code
classify("mvpa-ain-imagery-to-visual-acquisition", "imagery-to-visual-acquisition", "aIn")

===== 188 markdown
**Result: not reproduced.** Mean accuracy is 53.47%, P = 0.067 (five seeds 0.061 to 0.067), short of the criterion, where the paper has P < 0.001. One model per trial gives 52.78% (P = 0.12) and t values 53.12% (P = 0.080). Without scaling, M2 (c), it is 54.34%, P = 0.020, which would pass. With the ROI moved by 1 mm P is 0.068 to 0.131. The effect is in the paper's direction, and 12 of 24 people are above 50%. This outcome rests on an assumption (see the record).

===== 191 markdown
**Result: not reproduced.** Mean accuracy is 52.08%, P = 0.20 (five seeds 0.198 to 0.214), where the paper has P = 0.018. No reading passes (smallest P = 0.12), nor does the ROI moved by 1 mm (smallest 0.061).

===== 194 markdown
**Result: not reproduced.** Mean accuracy is 53.87%, P = 0.022 (five seeds 0.022 to 0.030), so the paper's test finds classification above chance, where the paper has P = 0.093. One model per trial agrees (P = 0.035), as do the voxels of each person's functional space (P = 0.012). With t values (51.79%, P = 0.18) and without scaling (51.64%, P = 0.21) it does not. With the ROI moved by 1 mm P is 0.024 to 0.065, above 0.05 in three of six directions. The difference from the paper is small and depends on a detail the paper does not give. This outcome rests on an assumption (see the record).

===== 209 markdown
[... 52 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 505,665p entries/burleigh-2023/burleigh.py; python3 - <<'E'
import json
nb=json.load(open("entries/burleigh-2023/reproduce_burleigh_2023.ipynb"))["cells"]
for i,c in enumerate(nb):
    s="".join(c["source"])
    if "offset_ends" in s or "def classify" in s: print(i); print(s)
E
```

```
np.where(valid[:, None], 1 / sums[m][1], 0).astype("f4"))
    on = fl.sample(ref_mask, np.linalg.inv(ref_affine) @ G, mm) > .5
    warped = ref_mask.sum() * fl.VOX ** 3 * abs(np.linalg.det(np.linalg.inv(G)[:3, :3])) / 8      # in 2 mm voxels
    return dict(sub=sub, task=task, fe=fe, valid=valid, trials=trials, qc=qc, occ=np.mean(box, 0), fir=fir, grid=grid, look=look,
                dice=2 * on.sum() / (len(mm) + warped),
                seconds=time.time() - began)


# ---------------------------------------------------------------- cross-classification
@nb.njit(cache=False)
def _svm(K, y, C):
    """C-SVM on a precomputed kernel (maximal violating pair, as in LIBSVM). Returns alpha * y and the offset."""
    n = len(y)
    a, g = np.zeros(n), -np.ones(n)
    up = lo = 0.0
    for _ in range(5000):
        i = j = -1
        up, lo = -np.inf, np.inf
        for k in range(n):
            v = -y[k] * g[k]
[... 194 more lines not kept]
```

**Agent calls Bash**

```bash
cp entries/burleigh-2023/burleigh.py $TMPDIR/w/burleigh_mid.py
grep -n "offset" $TMPDIR/w/edit_nb.py | cut -c1-900
python3 - <<'E'
p="entries/burleigh-2023/burleigh.py"; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r('''def _svm(K, y, C):
    """C-SVM on a precomputed kernel (maximal violating pair, as in LIBSVM). Returns alpha * y and the offset."""''',
'''def _svm(K, y, C):
    """C-SVM on a precomputed kernel (maximal violating pair, as in LIBSVM). Returns alpha * y, the offset, and how
    far the offset can move to either side without loss. That is zero unless every vector is at a bound: the offset
    is then fixed only to a range, of which LIBSVM takes the middle."""''')
r("    return a * y, (up + lo) / 2\n","    free = ((a > 0) & (a < C)).any()\n    return a * y, (up + lo) / 2, 0.0 if free else max(0.0, (lo - up) / 2)\n")
r('''def _accuracies(K, Kt, Y, yt, C):
    out = np.empty(len(Y))
    for p in nb.prange(len(Y)):
        w, b = _svm(K, Y[p], C)
''','''def _accuracies(K, Kt, Y, yt, C, end):
    out = np.empty(len(Y))
    for p in nb.prange(len(Y)):
        w, mid, slack = _svm(K, Y[p], C)
        b = mid + end * slack
''')
i=s.index("def offset_ends("); j=s.index("def crossclassify("); s=s[:i]+s[j:]
r("select=None, top=300):\n    \"\"\"Train on the first","select=None, top=300, end=0):\n    \"\"\"Train on the first")
r("labels and a bootstrap over people (claims file, Method M; Stelzer et al. 2013).\"\"\"\n    acc, null = [], []",
  "labels and a bootstrap over people (claims file, Method M; Stelzer et al. 2013). `end` = -1 or 1 puts the offset at\n    the lower or upper end of its range where it has one, for the real and the permuted labels alike; `ranges` counts\n    the people it has one for with the real labels.\"\"\"\n    acc, null, ranges = [], [], 0")
r("acc.append(_accuracies(K, Kt, y[None], yt, C)[0])","ranges += _svm(K, y, C)[2] > 0\n        acc.append(_accuracies(K, Kt, y[None], yt, C, end)[0])")
r("(permutations, 1)), axis=1), yt, C))","(permutations, 1)), axis=1), yt, C, end))")
r("return dict(acc=acc, mean=acc.mean())","return dict(acc=acc, mean=acc.mean(), ranges=ranges)")
r("return dict(acc=acc, mean=acc.mean(), p=","return dict(acc=acc, mean=acc.mean(), ranges=ranges, p=")
open(p,"w").write(s)
E
cat > $TMPDIR/w/tsvm.py <<'E'
import sys,importlib.util,numpy as np
sys.path.insert(0,"entries/burleigh-2023")
def L(p,n):
    sp=importlib.util.spec_from_file_location(n,p); m=importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
import os
o=L(os.environ["TMPDIR"]+"/w/burleigh_mid.py","o"); n=L("entries/burleigh-2023/burleigh.py","n")
g=np.random.default_rng(1); y=np.r_[np.ones(12),-np.ones(12)]
D=[((g.normal(size=(24,40))+.1*y[:,None]*(k%2),y),(g.normal(size=(24,40)),y)) for k in range(24)]
a=o.crossclassify(D,np.random.default_rng(0),500); print("old",a["mean"],a["p"],o.offset_ends(D))
for e in (0,-1,1):
    r=n.crossclassify(D,np.random.default_rng(0),500,end=e); print(e,r["mean"],r["p"],r["ranges"],r["null_mean"])
E
executed/burleigh-2023/.venv/bin/python $TMPDIR/w/tsvm.py
```

```
140:                    ax.annotate(f"{p:.4f}", (p, q), xytext=(7 if right else -7, 0), textcoords="offset points", fontsize=7.5, va="center", ha="left" if right else "right")
437:rep(181, "mvpa[claim] = dict(main=m,", "mvpa[claim] = dict(main=m, offset=b.offset_ends(data, select),")
442:print("\\nThe classifier's offset when all of a person's training trials are at the cost bound: people it holds for, and mean accuracy (%) with the offset in the middle of its range (used) and at either end")
443:print(pd.DataFrame([dict(claim=c.replace("mvpa-", ""), people=f"{v['offset'][0]} of {len(v['main']['acc'])}", middle=100 * v["offset"][1][0], lower_end=100 * v["offset"][1][1], upper_end=100 * v["offset"][1][2]) for c, v in mvpa.items()]).round(2).to_string(index=False))
old 0.5052083333333334 0.424 (0, array([0.50520833, 0.50520833, 0.50520833]))
0 0.5052083333333334 0.424 0 0.5004756944444445
-1 0.5052083333333334 0.424 0 0.5004791666666667
1 0.5052083333333334 0.424 0 0.5004756944444445
```

**Agent**

Same results as before with the middle offset, but no synthetic person hit the bound. I need data that does.

**Agent calls Bash**

```bash
sed -i 's/^D=.*/D=[((g.normal(size=(24,40))*.5+1.5*g.normal(size=(24,1))+.02*y[:,None],y),(g.normal(size=(24,40))*.5+.1*y[:,None]+1.5*g.normal(size=(24,1)),y)) for k in range(24)]/' $TMPDIR/w/tsvm.py
executed/burleigh-2023/.venv/bin/python $TMPDIR/w/tsvm.py
python3 - <<'E'
import os
p=os.environ["TMPDIR"]+"/w/edit_nb.py"; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r("offset=b.offset_ends(data, select),","ends={e: b.crossclassify(data, np.random.default_rng(start), select=select, end=e) for e in (-1, 1)},")
r("people it holds for, and mean accuracy (%) with the offset in the middle of its range (used) and at either end","people it holds for, and mean accuracy (%) and P with the offset in the middle of its range (used) and at either end, for the real and the permuted labels alike")
i=s.index("print(pd.DataFrame([dict(claim=c.replace"); j=s.index("\n",i)
s=s[:i]+'''print(pd.DataFrame([dict(claim=c.replace("mvpa-", ""), people=f"{v['main']['ranges']} of {len(v['main']['acc'])}", **{f"{n}_{q}": f"{100 * r['mean']:.2f}, {r['p']:.3f}" for n, q, r in [("middle", "(used)", v["main"]), ("lower", "end", v["ends"][-1]), ("upper", "end", v["ends"][1])]}) for c, v in mvpa.items()]).to_string(index=False))'''+s[j:]
open(p,"w").write(s)
p=os.environ["TMPDIR"]+"/w/texts.py"; s=open(p).read()
r("The whole-brain map has a cluster of 6907 voxels, and the cell prints how much of the ROI lies in it.","The whole-brain map has a cluster of 6907 voxels, and 224 of the ROI's 304 voxels lie in a significant cluster of that map.")
open(p,"w").write(s)
E
python3 $TMPDIR/w/edit_nb.py && python3 $TMPDIR/w/finish.py; python3 $TMPDIR/w/cells.py entries/burleigh-2023/reproduce_burleigh_2023.ipynb 6 21 153 | head -80; date -u
```

```
old 0.4913194444444445 0.662 (5, array([0.49131944, 0.49305556, 0.47916667]))
0 0.4913194444444445 0.662 5 0.49937847222222226
-1 0.4930555555555555 0.628 5 0.49945138888888885
1 0.4791666666666667 0.868 5 0.49939236111111107
218 cells

===== 6 markdown
The counts agree with the paper for people (31), gender (17 females) and mean age (24.31). The youngest is 17, where the paper says 18. BOLD files have 36 slices and 112 or 76 volumes, where the paper says 76 slices and 109 or 73 volumes with the dummies. Ratings are 1 to 7 with none missing. SCR values run from -50 to +50 microsiemens, which looks like the recorder's range. Acquisition events exist for 28 people in the imagery phase, 26 in the visual phase and 24 in both.

The largest head shift, 16.9 mm, is in one run of sub-05 (the cell names the run). sub-05 is kept, as the paper keeps all 31 people in the imaging. Four registrations repeated on slightly noisy images move by 0.05 mm or less. The head of sub-16 is low next to the template (0.73 of its height) in both phases, which were registered separately.

Next, the clock of the events and the meaning of the trial codes, from the visual response.

===== 21 code
# Four SCR files are longer than one run. Their last part is the named run; what is in front of it?
name_of = lambda o: f"sub-{o['sub']:02d} {o['task']} run {o['run']}"
long, parts = [o for o in scr if o["seconds"] > 300], {}
for o in long:
    print(f"{name_of(o)}: {o['seconds']:.0f} s, {len(o['cue'])} trials; this run's events match trials {12 * o['segment'] + 1} to {12 * o['segment'] + 12}")
    edge = [0, *[c - 2 for c in o["cue"][12::12]], o["seconds"]]          # a run's first cue comes 2 s into it
[... 39 more lines not kept]
```

**Agent calls Bash**

```bash
sed -i 's/is in one run of sub-05 (the cell names the run)/is in run 2 of the visual phase of sub-05/' $TMPDIR/w/texts.py; python3 $TMPDIR/w/edit_nb.py && python3 $TMPDIR/w/finish.py && python tools/entry.py all entries/burleigh-2023 > $TMPDIR/w/run2.txt 2>&1; tail -5 $TMPDIR/w/run2.txt; date -u
```

**Agent calls Bash**

```bash
wc transcripts/burleigh-2023/verifier-2-report.md attempts/burleigh-2023-01.yaml; head -c 29500 transcripts/burleigh-2023/verifier-2-report.md
```

**Agent calls Bash**

```bash
tail -c +29501 transcripts/burleigh-2023/verifier-2-report.md | head -c 29500
```

**Agent calls Bash**

```bash
head -c 29500 attempts/burleigh-2023-01.yaml
```

**Agent calls Bash**

```bash
tail -c +29501 attempts/burleigh-2023-01.yaml | head -c 29500
```

**Agent calls Bash**

```bash
tail -c +59001 attempts/burleigh-2023-01.yaml | head -c 29500
```

```
218 cells
Installed kernelspec registry-burleigh-2023 in executed/burleigh-2023/.venv/share/jupyter/kernels/registry-burleigh-2023
0 error(s)
pass  reproduce_burleigh_2023.ipynb  (1263 s)
Fri Jan  1 23:43:09 UTC 2027
```

```
115   1478   8481 transcripts/burleigh-2023/verifier-2-report.md
  1813  19743 126007 attempts/burleigh-2023-01.yaml
  1928  21221 134488 total
# Round 2 verification, burleigh-2023-01

I read the notebook's code and printed outputs and opened its plots. I did not re-run it or download the data. I did not re-read the paper this round, so the check for misreadings rests on round 1. Round 1 found none in the claims file that changes an outcome.

## 1. Outcomes and assumptions

**I agree with all 55 outcomes.** Counted from the claims file and the attempt record, they are 37 reproduced, 5 partially reproduced, 10 not reproduced and 3 blocked. The README, the Summary table (cell 213) and the Result cells give the same outcomes.

**All 21 assumed outcomes have a stated and reasonable assumption**: 1 fear, 13 SCR, 2 ROI, 2 whole-brain and 3 MVPA.

Four SCR outcomes changed since round 1, and I agree with each:

| Claim | Round 1 → now | Basis |
|---|---|---|
| scr-imagery-acquisition | partial → reproduced | Means 0.3145 and 0.1799, just above the lower bounds of 0.305 and 0.178 |
| scr-visual-acquisition | reproduced → partial | No criterion reading has both means in tolerance |
| scr-other-pairs-not-different | reproduced → partial | One of nine pairs at p = 0.040 |
[... 98 more lines not kept]
```

```
schema_version: 3
id: burleigh-2023-01
datasets:
- archive: openneuro
  id: ds004393
  version: 1.0.4
  doi: 10.18112/openneuro.ds004393.v1.0.4
  relation: primary
paper: doi:10.1093/scan/nsac063
date: 2027-01-01
entry: burleigh-2023
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-6
    protocol: pilot-21
  runner:
[... 444 more lines not kept]
```

```
the paper's direction, and 12 of 24 people are above 50%. For the
    authors, how were the trial estimates normalized before classification.
  deviations:
  - FSL's steps are written again in Python (feat_lite.py), as FSL cannot be installed in the locked environment.
    This covers motion correction, smoothing, high-pass filter, prewhitening, fixed effects, FLAME, outlier
    de-weighting and cluster inference. BET is replaced by an intensity threshold.
  - 31 of the 32 T1 images cannot be downloaded, so each person's mean EPI is registered straight to the
    template with 12 parameters.
  - No slice-timing correction, as the files do not give the slice order.
  - 24 of the paper's 31 people. The acquisition events of the others are not in the dataset.
  - The SVM is a linear C-SVM written in numba with PyMVPA's default cost, as PyMVPA 2.6.5 on PyPI does
    not build in a clean environment. Kernel and cost are not stated in the paper (M4).
  - In the files the doubled CS- trials of the visual phase, and the first and last trials that are set
    aside, are imagined, where the paper says viewed. The set-aside trials are therefore imagine CS- trials
    in both phases. This leaves the equal trial numbers per condition that the paper asks for. The claims
    file (F4) sets aside viewed ones, as the paper's text implies, and the files have only two of those
    per run.
  - The right aIn map is not printed or linked in the paper. It is taken to be the right cluster (304
    voxels) of the overlap map that Greening et al. (2022) deposited on NeuroVault, which has the size
    they print and holds all five Table 1 peaks.
[... 429 more lines not kept]
```

```
ered as in Burleigh
    et al. (2022) before the peaks were taken.
  deviations:
  - SCR filter, assumed. The paper names none (SCR collection and analysis). The stored signal has scanner
    noise so large that the unfiltered peak measure follows the noise. The filter is taken from Burleigh
    et al. (2022, doi:10.1177/09567976221086513), which the paper cites for the same paradigm and which
    has the same recorder, windows, criterion and square root (Skin conductance monitoring, "a band-pass
    filter employing a first-order Butterworth filter and cutoff frequencies of 5 Hz and 0.01 Hz", then
    reduced to 100 Hz). That paper does not say whether it was run forwards only. It is run forwards and
    backwards, and forwards only is shown, with the unfiltered signal and five other filters.
  - 21 to 23 of the paper's 27 people. sub-30, sub-31 and sub-32 have no SCR files, and the acquisition
    events are missing for sub-24 and sub-26 (visual phase) and sub-29 (imagery phase).
  - Two runs are left out because their SCR files hold another run (sub-03 imagery run 2, sub-14 visual
    run 3), and sub-25 imagery run 1 is missing. In four joined files the last 12 trials are used, which
    match the named run's events.
  - The paper does not name the four people it leaves out, and neither does the dataset. They are taken
    to be sub-05, sub-07, sub-19 and sub-28, the only four whose removal gives all 32 means and SDs of
    Supplementary Table S2 (the next best set of four gives 22).
- claim: scr-imagined-csplus-between-phases
  outcome: reproduced
[... 372 more lines not kept]
```

```
(Bash completed with no output)
```

**Agent**

The second full run passed. Next I'll read the offset table and the rest of the round 1 record.

**Agent calls Bash**

```bash
python3 $TMPDIR/w/post.py > $TMPDIR/w/diff2.txt; awk '/^## 20 /{p=1} /^## 22 /{p=0} /^## 153/{p=1} /^## 156/{p=0} /^## 211/{p=1} p' $TMPDIR/w/diff2.txt | grep '^+\|^#'; diff $TMPDIR/w/diff.txt $TMPDIR/w/diff2.txt | grep '^[<>]' | cut -c1-260 | head -70
```

```
## 20 ['finding-scr-duplicates']
+sub-03 ImAcq run 2 against run 3: largest difference 0.000000 microsiemens over 219 s; shocks in the file at [116.2, 170.2] s; events files (onset + 4 s): run 2 [26.1, 134.2], run 3 [116.2, 170.2]
+sub-14 VisAcq run 3 against run 4: largest difference 0.000000 microsiemens over 223 s; shocks in the file at [134.2, 188.3] s; events files (onset + 4 s): run 3 [134.2, 170.2], run 4 [134.2, 188.3]
+Trial order of sub-03 ImAcq run 2: in files of sub-03: none ; of other people, each of whom has this order in the events of the same run: ['sub-04 ImAcq run 2', 'sub-17 ImAcq run 2', 'sub-23 ImAcq run 2', 'sub-23 ImAcq run 3', 'sub-25 ImAcq run 2', 'sub-26 ImAcq run 2']
+Trial order of sub-14 VisAcq run 3: in files of sub-14: none ; of other people, each of whom has this order in the events of the same run: ['sub-21 VisAcq run 3']
+Files whose first 30 s are identical:
+   sub-03 ImAcq run 2 = sub-03 ImAcq run 3 ; standard deviation of these 30 s 0.3866 microsiemens
+   sub-08 VisAcq run 3 = sub-08 VisAcq run 4 ; standard deviation of these 30 s 0.2046 microsiemens
+   sub-12 VisAcq run 5 = sub-23 ImAcq run 2 = sub-23 ImAcq run 3 ; standard deviation of these 30 s 0.0000 microsiemens, a flat line at 1.5396 (see the next cell)
+   sub-14 VisAcq run 3 = sub-14 VisAcq run 4 ; standard deviation of these 30 s 0.2150 microsiemens
## 21 ['finding-scr-joined']
+   part 1, 0 to 221 s: triggers in the order of this person's run [3]; SD of the signal 0.5680 microsiemens; largest difference from the file of run 3 0.000000 over 221 s
+   part 2, 221 to 442 s: triggers in the order of this person's run [4]; SD of the signal 0.1291 microsiemens
+   part 1, 0 to 223 s: triggers in the order of this person's run [4]; SD of the signal 0.0000 microsiemens, a flat line at 1.5396
+   part 2, 223 to 446 s: triggers in the order of this person's run [5]; SD of the signal 0.5013 microsiemens
+   part 1, 0 to 231 s: triggers in the order of this person's run [1]; SD
[... 49 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +88501 attempts/burleigh-2023-01.yaml | head -c 29000
```

```
the SCR supports the choice
      in part.
  - claim: fear-view-to-imagery-generalization
    agrees: true
    outcome: reproduced
    reason: t=3.51; means 3.15 and 1.85. (Problem 7) The 27 people were found by fitting Table S2, not
      from SCR quality, so agreement with the printed rating means is partly built in. The F, t, order
      and Bayes results do not enter the fit directly, and they also match.
    response: No change to the test. The notebook now says that the agreement of the means is built in,
      and a new table of each person's shock response and noise shows that the SCR supports the choice
      in part.
  - claim: fear-visual-phase-view-vs-imagine
    agrees: true
    outcome: reproduced
    reason: p=.0523 in the 27, who decide. All 31 give p=.019. (Problem 7) The 27 people were found by
      fitting Table S2, not from SCR quality, so agreement with the printed rating means is partly built
      in. The F, t, order and Bayes results do not enter the fit directly, and they also match.
    response: No change to the test. The notebook now says that the agreement of the means is built in,
      and a new table of each person's shock response and noise shows that the SCR supports the choice
      in part.
[... 377 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +117501 attempts/burleigh-2023-01.yaml; cat transcripts/burleigh-2023/verifier-1-report.md | head -c 22000
```

```
rce this.
    response: Every person's mean EPI is now shown in template space with the brain and region outlines,
      and the registration and motion steps are tested on known displacements. FSL cannot be installed
      in the entry's locked environment, so no run through FEAT was made, and the notebook says so. Outcome
      and values unchanged. The deviation now says that it departs from F4 and why.
  - claim: mvpa-ain-imagery-to-visual-acquisition
    agrees: true
    outcome: not_reproduced
    reason: 53.47%, P=.066. M2 (c) gives P=.020. (Problem 3) MVPA results near threshold are fragile;
      the statement that no outcome changed is not shown in any output. (Problem 2) Smaller samples than
      the paper, from missing files. (Problem 10) The M5 variant samples a standard-space grid, not each
      person's functional space.
    response: The statement about earlier versions is withdrawn. New outputs are the result with the ROI
      moved by 1 mm in six directions, with small noise added, and a table of all eight tests. A rounding
      fault in the classifier's offset was found and corrected. Outcome unchanged (P = 0.067, and 0.068
      to 0.131 with the ROI moved). The accuracies and P values in the text now match the executed copy,
      where some came from an earlier run. M5 now uses each person's own functional voxels.
  - claim: mvpa-ain-visual-to-imagery-acquisition
    agrees: true
    outcome: not_reproduced
[... 243 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/burleigh-2023/README.md entries/burleigh-2023/entry.yaml; python3 $TMPDIR/w/cells.py entries/burleigh-2023/reproduce_burleigh_2023.ipynb 20 97 149 161 167 | grep -v "^ *#" | tail -60; grep -n "proposed" -A12 attempts/agarwal-2018-01.yaml | head -50; git diff HEAD --stat
```

```
# Burleigh, Jiang & Greening (2023) from OpenNeuro ds004393

Tests the findings of [Burleigh et al. (2023)](https://doi.org/10.1093/scan/nsac063) on [OpenNeuro
ds004393](https://openneuro.org/datasets/ds004393/versions/1.0.4), version 1.0.4, which holds fMRI,
skin conductance and ratings of 31 people conditioned to viewed and to imagined stimuli.

37 claims are reproduced, 5 partially reproduced, 10 not reproduced and 3 blocked. 21 outcomes rest
on an assumption about a method the paper leaves open.

| Claim | Outcome |
|---|---|
| fear-three-way-interaction | reproduced |
| fear-percept-by-phase | reproduced |
| fear-cs-main-effect | reproduced |
| fear-imagery-acquisition | reproduced |
| fear-visual-acquisition | reproduced |
| fear-imagery-to-view-generalization | reproduced |
| fear-view-to-imagery-generalization | reproduced |
| fear-visual-phase-view-vs-imagine | reproduced |
| fear-imagery-phase-imagine-above-view | reproduced |
[... 147 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import os
p=os.environ["TMPDIR"]+"/w/texts.py"; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:60]); s=s.replace(a,b)
r('"OFFSET": "OFFSETTEXT",','''"OFFSET": """One cause of differences between runs was found and removed. When all training trials of a person are at the cost bound, the classifier's offset is fixed only to a range. LIBSVM, which PyMVPA uses, takes the middle, and a rounding error could move it to one end.

The second table shows what this does. It holds for two people in each of the two trained-on-imagery tests in the insula, and for nobody in the other six. With the offset at the lower or the upper end, for the real and the permuted labels alike, the first test has 54.17% (P = 0.035) or 53.65% (P = 0.055), where the middle gives 53.47% (P = 0.067). The second has 53.72% (P = 0.025) or 54.17% (P = 0.015), where the middle gives 53.87% (P = 0.022). So the first test also crosses 0.05 on this convention, in two people of 24. The middle is kept, as in LIBSVM. Noise of 0.001 SD now moves the accuracy by 0.4 points at most.""",''')
r("All four results stay close to their thresholds: one Bayes factor is above its bound by 0.07, and p = 0.078 is weak evidence of absence.","Two of the four would stay close to a threshold: one Bayes factor is above its bound by 0.07, and p = 0.078 is weak evidence of absence.")
r("REPS = [",'''REPS = [
(184, "With the ROI moved by 1 mm P is 0.068 to 0.131.", "With the ROI moved by 1 mm P is 0.068 to 0.131. With the classifier's offset at the lower end of its range in two people, where LIBSVM takes the middle, it is 0.035 (see \\"How firm the cross-classification outcomes are\\")."),''')
open(p,"w").write(s)
E
python3 $TMPDIR/w/edit_nb.py && python3 $TMPDIR/w/finish.py
N=entries/burleigh-2023/reproduce_burleigh_2023.ipynb
python3 - <<'E'
import json,re
for f in ["entries/burleigh-2023/reproduce_burleigh_2023.ipynb"]:
    for i,c in enumerate(json.load(open(f))["cells"]):
        s="".join(c["source"])
        for w in ["—","rather","OFFSETTEXT","@@","most likely","best guess"]:
            if re.search(w,s): print(i,w)
E
python3 $TMPDIR/w/cells.py $N 188 212 217; python3 $TMPDIR/w/cells.py $N 98 100 102 104 107 119 125 137 146 150 151 154 157 160 169 172; python3 $TMPDIR/show.py executed/burleigh-2023/reproduce_burleigh_2023.ipynb 18 19 | head -60
```

```
218 cells

===== 188 markdown
**Result: not reproduced.** Mean accuracy is 53.47%, P = 0.067 (five seeds 0.061 to 0.067), short of the criterion, where the paper has P < 0.001. One model per trial gives 52.78% (P = 0.12) and t values 53.12% (P = 0.080). Without scaling, M2 (c), it is 54.34%, P = 0.020, which would pass. With the ROI moved by 1 mm P is 0.068 to 0.131. With the classifier's offset at the lower end of its range in two people, where LIBSVM takes the middle, it is 0.035 (see "How firm the cross-classification outcomes are"). The effect is in the paper's direction, and 12 of 24 people are above 50%. This outcome rests on an assumption (see the record).

===== 212 markdown
No amygdala result is below 0.05 under any reading. In the insula the trained-on-imagery results sit on either side of it, at P = 0.067 and 0.022, and both cross it under one or more other readings. Moving the ROI by 1 mm, a plausible error of registration, moves accuracy by up to 1.8 points. The first stays above 0.05 in all six directions, and the second crosses it in three of six.

The first version of this section said that earlier versions of the pipeline had changed no outcome. That was not shown, and it is withdrawn. This table takes its place. One cause of differences between runs was found and removed. When all training trials of a person are at the cost bound, the classifier's offset is fixed only to a range. LIBSVM, which PyMVPA uses, takes the middle, and a rounding error could move it to one end.

The second table shows what this does. It holds for two people in each of the two trained-on-imagery tests in the insula, and for nobody in the other six. With the offset at the lower or the upper end, for the real and the permuted labels alike, the first test has 54.17% (P = 0.035) or 53.65% (P = 0.055), where the middle gives 53.47% (P = 0.067). The second has 53.72% (P = 0.025) or 54.17% (P = 0.015), where the middle gives 53.87% (P = 0.022). So the first test also crosses 0.05 
[... 217 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "rename\|'NINE'\|Nine tests\|imagery-to-visual\|precentral cluster" entries/burleigh-2023/*.ipynb | cut -c1-200 | head; sed -n '/^## .*[Hh]and over/,/^## [^H]/p' docs/protocol.md | head -60; grep -n "proposed" -B2 -A6 docs/*.md schema*/* 2>/dev/null | head -60; python3 $TMPDIR/show.py executed/burleigh-2023/reproduce_burleigh_2023.ipynb 99 101 | tail -40; python3 $TMPDIR/show.py executed/burleigh-2023/reproduce_burleigh_2023.ipynb 109 110 | tail -24
```

````
66:    "| mvpa-ain-imagery-to-visual-acquisition | with inputs | tested |\n",
70:    "| mvpa-amygdala-imagery-to-visual-acquisition | dataset | tested |\n",
563:    "print(per.groupby(\"task\").agg([\"min\", \"max\"]).rename(columns=b.CODES).to_string())\n",
3347:    "ROUTES = {\"imagery-to-visual-acquisition\": ((\"ImAcq\", \"imagine\"), (\"VisAcq\", \"view\")), \"visual-to-imagery-acquisition\": ((\"VisAcq\", \"view\"), (\"ImAcq\", \"imagine\")),\n",
3407:    "### mvpa-ain-imagery-to-visual-acquisition\n",
3419:     "claim:mvpa-ain-imagery-to-visual-acquisition"
3423:    "classify(\"mvpa-ain-imagery-to-visual-acquisition\", \"imagery-to-visual-acquisition\", \"aIn\")"
3543:    "### mvpa-amygdala-imagery-to-visual-acquisition\n",
3555:     "claim:mvpa-amygdala-imagery-to-visual-acquisition"
3559:    "classify(\"mvpa-amygdala-imagery-to-visual-acquisition\", \"imagery-to-visual-acquisition\", \"amygdala\")"
docs/design.md-213-```
docs/design.md-214-targets/dandisets.json            generated queue
docs/design.md:215:claims/<dandiset>/<doi-slug>.yaml the claims proposed for one target
docs/design.md-216-attempts/<id>.yaml                one record per attempt, including failures
docs/design.md-217-entries/<slug>/                   notebooks, entry.yaml, lock files, helpers
docs/design.md-218-reports/<dandiset>.json           generated per-dandiset roll-up
docs/design.md-219-schemas/                          JSON Schemas for the files above
docs/design.md-220-tools/                            queue builder, checks, harness
docs/design.md-221-```
--
[... 113 more lines not kept]
````

**Agent**

The text matches the outputs. Before I write the record, I'll check what the protocol and schema say about round 2 entries, and whether the finding 2 numbers are printed.

**Agent calls Bash**

```bash
grep -n "Hand over\|verifications\|\`findings\`\|proposed\|deviations" docs/protocol.md | head -40; awk '/Hand over for verification/{n=NR} {l[NR]=$0} END{}' docs/protocol.md; L=$(grep -n "^## .*Hand over" docs/protocol.md | cut -d: -f1); sed -n "${L},$((L+110))p" docs/protocol.md; grep -n "72" $TMPDIR/b.txt $TMPDIR/a.txt | grep -i "trial\|trigger\|match" | head; python3 - <<'E'
import json,glob
for f in glob.glob("schemas/*attempt*"):
    d=json.load(open(f)); s=json.dumps(d)
    def find(o,k,p=""):
        if isinstance(o,dict):
            for a,b in o.items():
                if a==k: print(f,p,json.dumps(b)[:1500])
                find(b,k,p+"/"+a)
        elif isinstance(o,list):
            for i,b in enumerate(o): find(b,k,p+f"[{i}]")
    find(d,"proposed"); find(d,"verifications")
E
```

```
190:not say what the paper says (author, step 1.6, and "Hand over for
234:   version too, and record which versions have it (step 5, `findings`): a
586:- **`deviations`**: every way the test differed from the paper's method or
602:- **`proposed`**: on an outcome, a change of outcome found after the last
603:  verification round, with its `reason` (see "Hand over for verification").
606:- **`findings`**: the problems the attempt found, whatever the outcomes.
665:  under that round's `findings`: the finding's number in the record (from 1),
695:### 6. Hand over for verification
715:`verifications`, saying what was reviewed. Give the verifier's reasons in its
727:the change under `proposed` on that outcome, with the analysis behind it in
729:proposed changes, and `author-revise-3` applies those it agreed with and
871:### Round 3: proposed changes
873:Run only when the final revision proposed changes of outcome. Review each
875:with the proposed outcome. Nothing else is reviewed.
sed: -e expression #1, char 1: unknown command: `,'
/tmp/claude-1001/a.txt:422:    """The 72 trigger groups of a person's phase, from the SCR file or from the events file."""
/tmp/claude-1001/a.txt:439:    print(f"sub-{s:02d} {t}: trials with the same trigger group, of 72: best sub-{hit.index[0]:02d} {hit.iloc[0]}, next sub-{hit.index[1]:02d} {hit.iloc[1]}, median of the others {hit.iloc[1:].median():.0f}")
/tmp/claude-1001/a.txt:457:>>> sub-24 VisAcq: trials with the same trigger group, of 72: best sub-05 43, next sub-01 42, median of the others 32
/tmp/claude-1001/a.txt:459:>>> sub-26 VisAcq: trials with the same trigger group, of 72: best sub-19 72, next sub-13 40, median of the others 38
/tmp/claude-1001/a.txt:462:>>> sub-29 ImAcq: trials with the same trigger group, of 72: best sub-18 72, next sub-03 42, median of the others 36
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
P=executed/burleigh-2023/.venv/bin/python; for p in python3 $P; do $p -c "import yaml;print(yaml.__version__)"; done
python3 - <<'E'
import yaml
t=open("attempts/burleigh-2023-01.yaml").read(); d=yaml.safe_load(t)
for w in (100,102,80,110):
    for ind in (0,):
        o=yaml.safe_dump(d,sort_keys=False,allow_unicode=True,width=w,default_flow_style=False)
        print(w,o==t,len(o),len(t))
        if w==100 and o!=t:
            import difflib; print("\n".join(list(difflib.unified_diff(t.splitlines(),o.splitlines(),lineterm="",n=0))[:12]))
E
grep -rn "safe_dump\|yaml.dump" tools/*.py | head
python3 - <<'E'
import yaml
for a in ["agarwal-2018-01","aksenov-2026-01"]:
    d=yaml.safe_load(open(f"attempts/{a}.yaml")); v=d["verifications"][1]
    print({k:(x if k not in("results",) else x[:2]) for k,x in v.items()})
E
python3 $TMPDIR/show.py executed/burleigh-2023/reproduce_burleigh_2023.ipynb 11 18 | grep -n "sub-26\|72" | head
```

```
6.0.5
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import yaml;print(yaml.__version__)
    ^^^^^^^^^^^
ModuleNotFoundError: No module named 'yaml'
100 True 125995 125995
102 False 125955 125995
80 False 127229 125995
110 False 125621 125995
tools/author_notes.py:105:    path(key).write_text(yaml.safe_dump(body, sort_keys=False, allow_unicode=True, width=100))
tools/author_notes.py:114:        print(yaml.safe_dump({"notes": load(paper_records.resolve(argv[1]))}, sort_keys=False, allow_unicode=True))
tools/authors.py:96:                   + yaml.safe_dump({"schema_version": 1, "papers": dict(sorted(known.items()))}, sort_keys=False,
tools/build_reuse_targets.py:146:                            + yaml.safe_dump(body, sort_keys=False, width=100, allow_unicode=True))
tools/build_reuse_targets.py:153:    reuse_path.write_text(HEADER + yaml.safe_dump({"schema_version": 1, "papers": listed}, sort_keys=False,
tools/contributors.py:143:                   + yaml.safe_dump({"schema_version": 1, "datasets": dict(sorted(known.items()))}, sort_keys=False,
tools/institutions.py:187:                   + yaml.safe_dump({"schema_version": 1, "institutions": institutions,
tools/journals.py:93:                   + yaml.safe_dump({"schema_version": 1, "papers": dict(sorted(known.items()))}, sort_keys=False, allow_unicode=True))
tools/migrate_paper_first.py:262:            + yaml.safe_dump({"schema_version": 1, **body}, sort_keys=False, width=100))
tools/migrate_paper_first.py:266:        + yaml.safe_dump({"schema_version": 1, "attempts": p["ids"], "entries": p["entries"],
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 660,760p docs/protocol.md; sed -n 845,880p docs/protocol.md; sed -n 560,606p docs/protocol.md; grep -n "proposed\|\"findings\"\|README" tools/entry.py | head -40; python3 tools/entry.py check entries/burleigh-2023 | tail -5; date -u
```

```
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

  Attempts made before `pilot-21` were not asked for plots.

  Attempts made before `pilot-20` could also record a check that passed, as
  a finding rated `none`. Such a finding stays in its record and is not
  shown with the problems.

  Attempts made before `pilot-19` were not asked for a finding's code or
  versions, and a finding without `versions` is about the version its attempt
[... 176 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
p="entries/burleigh-2023/README.md"; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:60]); s=s.replace(a,b)
r("on an assumption about a method the paper leaves open.\n","on an assumption about a method the paper leaves open. Four skin conductance outcomes have a change\nproposed, marked in the table, which a third verification round has still to review. They depend on\nwhether the filter runs in both directions, as in the main reading, or forwards only, as in the source\nthat the group's earlier study cites for it.\n")
r("| scr-visual-acquisition | partially reproduced (assumed) |","| scr-visual-acquisition | partially reproduced (assumed), proposed: reproduced |")
r("| scr-no-imagery-to-view-generalization | not reproduced (assumed) |","| scr-no-imagery-to-view-generalization | not reproduced (assumed), proposed: reproduced |")
r("| scr-other-pairs-not-different | partially reproduced (assumed) |","| scr-other-pairs-not-different | partially reproduced (assumed), proposed: reproduced |")
r("| scr-bayes-generalization | not reproduced (assumed) |","| scr-bayes-generalization | not reproduced (assumed), proposed: partially reproduced |")
r("every BOLD run for duplicates and motion, every SCR file","the 336 BOLD runs analysed (of 768) for duplicates and motion, every SCR file")
r("It takes about 30 minutes, most","It takes about 20 to 40 minutes, most")
open(p,"w").write(s)
p="entries/burleigh-2023/entry.yaml"; s=open(p).read(); r("runtime_minutes: 30","runtime_minutes: 40"); open(p,"w").write(s)
E
git diff entries/burleigh-2023/README.md | grep '^[+-]' | head -40
python tools/entry.py all entries/burleigh-2023 > $TMPDIR/w/run3.txt 2>&1; tail -4 $TMPDIR/w/run3.txt; date -u
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/record.py <<'E'
import yaml,re,subprocess
P="attempts/burleigh-2023-01.yaml"
d=yaml.safe_load(subprocess.check_output(["git","show","HEAD:"+P]))      # always from the committed record, so it can be run again
O={o["claim"]:o for o in d["outcomes"]}; F=d["findings"]; R1=d["verifications"][0]
def sub(o,k,a,b):
    assert o[k].count(a)==1,(k,a,o[k].count(a)); o[k]=o[k].replace(a,b)
SCR=[c for c in O if c.startswith("scr-")]; ROI=[c for c in O if c.startswith("roi-")]; MV=[c for c in O if c.startswith("mvpa-")]
WB=[c for c in O if c.startswith("wholebrain")]+["no-difference-visual-vs-imagery-acquisition"]
# ---- outcomes
for c in SCR:
    v=O[c]["deviations"]; i=next(i for i,x in enumerate(v) if x.startswith("SCR filter, assumed"))
    a="That paper does not say whether it was run forwards only. It is run forwards and backwards, and forwards only is shown, with the unfiltered signal and five other filters."
    assert a in v[i]
    v[i]=v[i].replace(a,"That paper does not give the direction. It cites Bush et al. (2018, doi:10.1038/s41598-018-33621-6) for the filter, who ran it in one direction (Skin Conductance Response (SCR) Acquisition, Preprocessing, and Beta-Series Construction). The main reading runs it forwards and backwards, as it did when the outcomes were verified, and forwards only is shown, with the unfiltered signal and five other filters.")
    i=next(i for i,x in enumerate(v) if x.startswith("Two runs are left out")); assert v[i].endswith("match the named run's events.")
    v[i]+=" Those files are cut to these trials before filtering."
sub(O["scr-three-way-interaction"],"notes","(p = 0.005 and 0.029)","(p = 0.005 and 0.029)")
sub(O["scr-imagery-acquisition"],"notes","they are 0.277 and 0.147, both too low.","they are 0.277 and 0.147, both too low. With the filter run forwards only they are 0.351 and 0.220, well inside.")
sub(O["scr-visual-acquisition"],"notes","the means are 0.337 and 0.203, both within tolerance, so this outcome rests on a detail of the filter that no paper gives.","the means are 0.338 and 0.204, both within tolerance, so this outcome rests on the direction of the filter, and a change is proposed.")
sub(O["scr-no-imagery-to-view-generalization"],"notes","0.075 with the filter run forwards only","0.078 with the filter run forwards only")
sub(O["scr-no-imagery-to-view-generalization"],"notes","It is weak evidence against the paper's result.","It is weak evidence against the paper's result. As it rests on the direction of the filter, a change is proposed.")
sub(O["scr-other-pairs-not-different"],"notes","Nine tests without a correction make one such p likely by chance.","Of the rows that are only shown, the one with the two recovered sets has a pair below 0.05 and no other filter has one. With the filter run forwards only the smallest p is 0.18, so this outcome rests on the direction of the filter, and a change is proposed. Nine independent tests without a correction would give at least one such p in 37% of cases when nothing differs.")
sub(O["scr-bayes-acquisition"],"notes","4.03 with the filter run forwards only","4.16 with the filter run forwards only")
sub(O["scr-bayes-generalization"],"notes","the first is 1.04, and both would then exceed 1.","the first is 1.07, and both would then exceed 1, so a change is proposed.")
ONE=" In this ROI a single voxel above z = 2.3 is already significant, so the test asks whether any voxel passes."
sub(O["roi-imagery-acquisition"],"notes","The whole-brain map has a cluster of 6907 voxels that covers the region.","The whole-brain map has a cluster of 6907 voxels, and 224 of the ROI's 304 voxels lie in a significant cluster of that map."+ONE)
sub(O["roi-visual-acquisition"],"notes","133 voxels, peak z 3.18 at (40, 20, 0),","133 voxels, peak z 3.18 at (40, 20, 0), and a second of one voxel,")
sub(O["roi-visual-acquisition"],"notes","so the outcome rests on the 4 s epochs.","so the outcome rests on the 4 s epochs."+ONE)
sub(O["roi-imagery-to-view-generalization"],"notes","this claim would be reproduced.","this claim would be reproduced."+ONE)
O["roi-view-to-imagery-generalization"]["notes"]+=ONE
O["roi-no-csminus-above-csplus"]["notes"]+=ONE
sub(O["mvpa-ain-imagery-to-visual-acquisition"],"notes","P is 0.068 to 0.131.","P is 0.068 to 0.131. In two people every training trial is at the cost bound, and the classifier's offset is then fixed only to a range. LIBSVM takes the middle, which is used. At the lower end P is 0.035, which would pass, and at the upper end 0.055.")
sub(O["mvpa-ain-no-imagery-to-view-generalization"],"notes","above 0.05 in three of six directions.","above 0.05 in three of six directions. With the classifier's offset at either end of its range in two people, where LIBSVM takes the middle, P is 0.025 and 0.015.")
WHY=" The reason for the change is the source. Burleigh et al. (2022) cite Bush et al. (2018) for the filter, and that paper ran it in one direction. Against it, the source was read when the results of both directions were known, that this paper filtered at all is an assumption, and the result depends on the level taken off before filtering."
def prop(c,out,why): 
    o=O[c]; k=list(o); o["proposed"]=dict(outcome=out,reason=why)
prop("scr-visual-acquisition","reproduced","With the filter run forwards only the test holds (p = 0.0062) and the means are 0.338 and 0.204, both within the tolerances around 0.36 and 0.20."+WHY+" With the mean of the first second or of the first 10 ms taken off, both means are within tolerance. With nothing taken off they are 0.286 and 0.167 and the outcome stays partially_reproduced. The analysis is the cell tagged proposed-scr-filter-direction.")
prop("scr-no-imagery-to-view-generalization","reproduced","With the filter run forwards only the paper's test finds no difference (0.053, p = 0.078, d = 0.39), as in the paper. This would be weak evidence of absence."+WHY+" With the mean of the first second or of the first 10 ms taken off, p is 0.078. With nothing taken off it is 0.039 and the outcome stays not_reproduced. The analysis is the cell tagged proposed-scr-filter-direction.")
prop("scr-other-pairs-not-different","reproduced","With the filter run forwards only none of the nine pairs has p below 0.05 (smallest 0.18)."+WHY.replace(", and the result depends on the level taken off before filtering.",".").replace("known, that","known, and that")+" This one does not depend on the level taken off before filtering (smallest p 0.14 with nothing taken off). The analysis is the cell tagged proposed-scr-filter-direction.")
prop("scr-bayes-generalization","partially_reproduced","With the filter run forwards only both Bayes factors exceed 1 (BF01 1.07 and 4.48), the first only just, and neither reading has both within tolerance of 2.65 and 2.49."+WHY+" With the mean of the first second or of the first 10 ms taken off, both exceed 1. With nothing taken off the first is below 1 and the outcome stays not_reproduced. The analysis is the cell tagged proposed-scr-filter-direction.")
# ---- findings
f=F[0]; sub(f,"statement","The shock triggers in them are at the other run's times. The recordings that belong under those names are not in the dataset.","The shock triggers in them are at the other run's times (one of the two in the sub-14 file, at 134.2 s, falls at the same time in both runs). No other file of these two people has the missing runs' trial order, and each file of another person with that order is explained by that person's own events, so the recordings that belong under those names were not found in the dataset.")
f=F[4]; sub(f,"statement","An analysis that starts at the top of the file reads another run.","What stands before it is an exact copy of the run 3 file in sub-08, and in the other three a flat line at 1.5396 microsiemens with the triggers of earlier runs of the same person. An analysis that starts at the top of the file reads the wrong run or no signal.")
f=F[8]; sub(f,"statement","where the event times already start after them.","where the event times already start after them. In version 1.0.0 there is no participants.tsv, and the README has no line on dummy volumes.")
F[8]={**{k:f[k] for k in("kind","about","severity","statement")},"versions":["1.0.4"],**{k:f[k] for k in("notebook","output")}}
F[9]["output"]="finding-bold-shape"
sub(F[11],"statement","Was it run forwards only or in both directions.","Was it run forwards only or in both directions. Burleigh et al. (2022) cite Bush et al. (2018) for it, who ran it in one direction, and four outcomes here depend on this.")
sub(F[12],"statement","With them more of the paper's maps are found here,","With motion parameters, alone or with temporal derivatives, more of the paper's maps are found here (censoring was not run),")
sub(F[13],"statement","The results in the visual phase hold with 4 s epochs and not with brief events.","The results in the visual phase, and the left precentral cluster for the CS- in the imagery phase, are found with 4 s epochs and not with brief events.")
sub(F[15],"statement","Two results on the ratings (generalized CS-, viewed against imagined CS+ in the visual phase) differ between the 27 and all 31.","Three results on the ratings differ between the 27 and all 31 (generalized CS-, viewed against imagined CS+ in the visual phase, and order by percept in the visual phase, p = 0.0522 against 0.0496).")
# ---- round 1: what round 2 found missing or wrong in how it is recorded
L={1:"affects a conclusion",2:"affects a conclusion",3:"affects a conclusion",4:"affects a conclusion",5:"does not affect a conclusion, as far as can be seen",**{n:"does not affect a conclusion" for n in range(6,12)}}
R={r["claim"]:r for r in R1["results"]}
P1="but the cutoff has no source."
extra={"scr-three-way-interaction":"Unfiltered p=.22.","scr-no-imagery-to-view-generalization":"Unfiltered p=.09; 10 ms and 5 Hz p<.04.","scr-imagined-csplus-between-phases":"10 ms p=.057, unfiltered p=1.0.","scr-bayes-acquisition":"10 ms gives 3.70 and 6.44, which would be partial.","scr-bayes-generalization":"Unfiltered gives 1.21 and 1.47, which would be partial."}
for c,t in extra.items(): sub(R[c],"reason",P1,P1+" "+t)
for c,r in R.items():
    if (c in MV and "visual" in c or c in MV and "view-to-imagery" in c or c=="roi-no-csminus-above-csplus"):
        assert any(x.startswith("In the files the doubled CS-") for x in O[c]["deviations"]),c
        r["reason"]+=" (Problem 6) The set-aside trials of the visual phase are imagine CS- trials, where the claims file says view CS-; the files force this."
        r["response"]+=" The deviation says that the set-aside trials depart from F4 and why."
    r["reason"]=re.sub(r"\(Problem (\d+)\)",lambda m:f"(Problem {m[1]}, {L[int(m[1])]})",r["reason"])
    if c in SCR:
        sub(r,"response","It was chosen before its results were seen.","It was written into the helper before its own results were computed, when those of a 5 Hz low-pass were already known.")
        sub(r,"response","every test at seven cut-offs","ten of the tests at seven cut-offs")
sub(R["scr-no-imagery-to-view-generalization"],"response","It is the one test that crosses 0.05 among the cut-offs","Of these ten it is the one test that crosses 0.05 among the cut-offs")
R1["reviewed"]+=" One problem is tied to no claim. (Problem 9, does not affect a conclusion) RECOVERED is hard-coded, the claimed 72-of-72 trigger match is not printed, and the triggers cannot separate view from imagine. It is used only in shown rows. In reply, the notebook prints the match of each person's triggers with everyone else's and the occipital response of the two recovered sets."
# ---- round 2
rep="The verifier agrees with all 55 outcomes."
S3="(Part 1) The assumption is stated and reasonable. (Part 3) Problem 1 is mostly resolved. The filter now has a source, but its direction and its use in this paper are unknown. Problem 2, smaller samples than the paper's, cannot be resolved from the files. (Part 2) That the filter was chosen before its results were seen is not shown by any output, and the quotations could not be checked."
S4=" (Part 2) Cell 105 says every SCR test is run against the cut-off, and it runs 10 tests. It leaves out the nine other pairs, the order terms and the Bayes factors. Filter direction matters more than the cut-off."
SA="The direction now has a source. Burleigh et al. (2022) cite Bush et al. (2018) for the filter, who ran it in one direction, and the notebook quotes this. All 13 criteria are applied to both directions, with three starting levels, and every SCR test (27 p values and four Bayes factors) is run at seven cut-offs in both directions. The notebook now says that no output can show when the filter was chosen, and what was known then. The quotation of the filter in Burleigh et al. (2022) was checked against the full text, and links are given. That this paper used the filter stays an assumption, and the smaller sample cannot be helped."
PL=" (Part 5) The SCR pairs show only the main reading, and a plot by reading would help, as the outcome depends on the other readings."
PA=" A plot by reading is added."
I3="(Part 3) Problem 5 is partly resolved. Registration and motion are shown and tested (cell 8), but not compared with FSL. Problem 2, smaller samples than the paper's, cannot be resolved from the files."
IA="FSL cannot be installed in the entry's locked environment, so the comparison with FSL is still not made, and the deviations say so. The smaller sample cannot be helped."
RP=" (Part 2) The smallest significant ROI cluster is one voxel, so the ROI test passes on any voxel above z = 2.3, and the text should say so."
RA=" The section and the notes now say that one voxel is enough."
RG=" (Part 5) Only the main reading is plotted, and a plot by reading would help."
M3="(Part 3) Problem 3 is resolved. Problem 2, smaller samples than the paper's, cannot be resolved from the files. (Part 2) The largest ROI shift moves accuracy by 1.8 points, not 1.7, and the rounding fault in the classifier offset is described but not shown."
MA="The text now says 1.8, and the cell prints the largest change for each test. A new table gives accuracy and P with the offset in the middle of its range and at either end, for the real and the permuted labels alike."
AS="(Part 1) The assumption is stated and reasonable. "
spec={}
spec["fear-three-way-interaction"]=("(Part 2) On the choice of the 27, cell 103 calls sub-19 the clear non-responder. An area of 0.000 with a median of -0.120 is a consistent drop, since no response would be 0.5. The cell also omits sub-13, who is noisier than the excluded sub-05 and was kept.","Both points are corrected. The cell says that sub-19 shows a consistent small fall, and names the three people who are noisier than sub-05 and are kept (sub-14, sub-04 and sub-13).")
spec["fear-percept-by-phase"]=("(Part 5) The claim has no plot, though cell 33 shows the same data.","A plot of each person's difference in each phase is added.")
spec["fear-cs-main-effect"]=("(Part 5) The claim has no plot, though cell 33 shows the same data.","A plot of each person's difference by condition and over all conditions is added.")
spec["fear-generalized-csminus"]=("(Part 1) The assumption is stated and reasonable.","No change.")
spec["fear-no-order-effect"]=("(Part 5) In the plot of cell 76 the point at p = 0.0522 sits on the 0.05 line, so its side cannot be read, and the result of the 31 people, which falls on the other side, is not plotted. Some markers are cut off at the edge. (Part 2) Finding 16 counts two results that differ between the 27 and all 31, and this is a third (p = 0.0522 against 0.0496).","The plot has a log axis, shows both samples and prints the two values next to their points, and no marker is cut off. Finding 16 now counts three results.")
NUM={c:"" for c in SCR}
def scr(c,r="",a="",order4=False,pair=False):
    spec[c]=(S3+(S4 if order4 else "")+(" "+r if r else "")+(PL if pair else ""),"Outcome unchanged. "+(a+" " if a else "")+SA+(PA if pair else ""))
scr("scr-three-way-interaction"); scr("scr-percept-by-phase"); scr("scr-cs-main-effect")
scr("scr-imagery-acquisition","(Part 1) Changed from partial to reproduced since round 1, and the verifier agrees. The means are 0.3145 and 0.1799, just above the lower bounds of 0.305 and 0.178.","Forwards only it is reproduced too, with means of 0.351 and 0.220.",pair=True)
scr("scr-visual-acquisition","(Part 1) Changed from reproduced to partial since round 1, and the verifier agrees. No criterion reading has both means in tolerance. (Part 3) Filter direction bears on it. Forwards only it would be reproduced (0.337 and 0.203).","A change to reproduced is proposed for a third round.",pair=True)
scr("scr-no-imagery-to-view-generalization","(Part 1) It sits close to the threshold (p = 0.040). (Part 3) Filter direction bears on it. Forwards only it would be reproduced (p = 0.075). (Part 5) In the plot of cell 105 two lines end at almost the same point (0.0645 and 0.0638) and share a colour, so it does not show which one crosses 0.05.","A change to reproduced is proposed for a third round. The plot of the cut-offs is redrawn, with the two tests that cross 0.05 in colour and named and the others in grey.",pair=True)
scr("scr-no-view-to-imagery-generalization",pair=True)
scr("scr-conditioned-above-generalized-within-phase",pair=True)
scr("scr-imagined-csplus-between-phases",pair=True)
scr("scr-other-pairs-not-different","(Part 1) Changed from reproduced to partial since round 1, and the verifier agrees. One of nine pairs is at p = 0.040. (Part 2) \"Nine tests without a correction make one such p likely by chance\" is not supported. For nine independent tests the chance is about 37%. The text also omits that only the main filter, S3 (b) and the recovered-sets row give a pair below 0.05. (Part 3) Filter direction bears on it, and the note does not mention it. Forwards only it would be reproduced (no pair below 0.05).","The sentence is replaced with the chance of 37%, which the cell prints. The notes now list which rows give a pair below 0.05 and say that the outcome rests on the direction. A change to reproduced is proposed for a third round. A plot of all nine pairs under every reading is added.",order4=True)
scr("scr-no-order-effect","(Part 5) Some markers in the plot of cell 138 are cut off at the edge.","The plot has a log axis, shows both directions, and no marker is cut off.",order4=True)
scr("scr-bayes-acquisition","(Part 1) Changed from not reproduced to partial since round 1, and the verifier agrees. BF10 is 3.03 and 3.45, just above the bound of 3.","Forwards only it is partially reproduced too (4.16 and 7.41).",order4=True)
scr("scr-bayes-generalization","(Part 3) Filter direction bears on it. Forwards only it would be partial (BF01 1.04 and 4.47).","A change to partially_reproduced is proposed for a third round.",order4=True)
def img(c,r="",a="",asm=False,roi=False,rg=False):
    spec[c]=((AS if asm else "")+I3+(" "+r if r else "")+(RP if roi else "")+(RG if rg else ""),"Outcome unchanged. "+(a+" " if a else "")+IA+(RA if roi else "")+(" A panel by reading is added." if rg else ""))
img("roi-imagery-acquisition","(Part 2) Cell 150 says the whole-brain cluster \"covers the region\", but no ROI coverage is printed.","The cell prints the coverage, 224 of 304 voxels, and the text gives it.",roi=True,rg=True)
img("roi-visual-acquisition",asm=True,roi=True,rg=True)
img("roi-imagery-to-view-generalization","(Part 3) Motion regressors affect it.","The notes already say that it would be reproduced with motion regressors. The paper does not say whether they were used, and this stays a question to the authors.",asm=True,roi=True,rg=True)
img("roi-view-to-imagery-generalization",roi=True,rg=True)
img("roi-no-csminus-above-csplus","(Part 5) Some markers in the plot of cell 161 are cut off at the edge. (Part 2) The record of round 1 omits Problem 6 for this claim.","The plot's limits are widened and the other readings are added to it. Problem 6 is added to the record of round 1.",roi=True)
MP="(Part 5) The green crosses (the paper's peaks) and left and right are explained only in the printed text, and the colour bar starts below the z = 2.3 threshold."
MQ="The brain maps now have a legend, left and right marks and a colour bar that starts at 2.3."
img("wholebrain-imagery-acquisition",MP,MQ)
img("wholebrain-imagery-csminus-precentral",MP+" (Part 2) Finding 14 mentions brief events only for the visual phase, and this cluster also disappears with them (cell 169).",MQ+" Finding 14 now names this cluster.",asm=True)
img("wholebrain-visual-acquisition",MP+" (Part 3) Motion regressors affect it. (Part 2) Finding 13's \"with them\" includes censoring, which was not run.",MQ+" Finding 13 now says that censoring was not run. Whether the paper used motion regressors stays a question to the authors.",asm=True)
img("wholebrain-visual-no-csminus"); img("no-difference-visual-vs-imagery-acquisition")
def mv(c,r="",a="",asm=False):
    six=c in MV and ("visual" in c or "view-to-imagery" in c)
    spec[c]=((AS if asm else "")+M3+(" "+r if r else "")+(" The record of round 1 omits Problem 6 for this claim." if six else ""),"Outcome unchanged. "+MA+(" "+a if a else "")+(" Problem 6 is added to the record of round 1." if six else ""))
NO="For this test no person's offset is open, so it makes no difference."
mv("mvpa-ain-imagery-to-visual-acquisition","(Part 1) It sits close to the threshold (P = 0.067). (Part 3) It crosses 0.05 under other readings.","This test depends on it in two people. P is 0.035 with the offset at the lower end and 0.055 at the upper end. The middle is what LIBSVM uses and is kept, and the notes give these values.",asm=True)
mv("mvpa-ain-visual-to-imagery-acquisition",a=NO)
mv("mvpa-ain-no-imagery-to-view-generalization","(Part 1) It sits close to the threshold (P = 0.022). (Part 3) It crosses 0.05 under other readings and in three of six 1 mm ROI shifts (cell 207).","In two people the offset is open, and P is 0.025 and 0.015 at the ends of its range, so this does not change the result. The notes give these values.",asm=True)
mv("mvpa-ain-no-view-to-imagery-generalization",a=NO,asm=True)
for c in MV:
    if "amygdala" in c: mv(c,a=NO)
GEN="The Result sentence and the notes match the outputs."
res=[]
for o in d["outcomes"]:
    c=o["claim"]; r,a=spec.get(c,(None,None))
    if r is None: r,a=GEN,"No change."
    elif not a.startswith("Outcome unchanged") and a!="No change.": a="Outcome unchanged. "+a
    res.append(dict(claim=c,agrees=True,outcome=o["outcome"],reason=rep+" "+r,response=a))
rev=("Round 2. The full executed notebook after the first revision, with its conclusions and summary, its plots, the README, the attempt record, the helper modules and the claims file. The verifier did not re-run the notebook or download the data, and did not read the paper again, so its check for misreadings rests on round 1. It agrees with all 55 outcomes and finds all 21 assumptions stated and reasonable. Of the round 1 points it finds 3, 4 and 6 to 11 resolved, 1 mostly and 5 partly resolved, and 2 not resolvable from the files. Its report is transcripts/burleigh-2023/verifier-2-report.md. "
"Points of it that are tied to no claim, with the reply to each. The README gives about 30 minutes where the cell prints 38.0, and says every BOLD run was checked where cell 5 covers the 336 analysed runs. Both are corrected. The notebook does not print who has the largest head shift. It now does (sub-05, visual phase run 2, 16.88 mm). \"Every mean EPI lines up\" is a little strong for sub-10 visual and sub-32 imagery, which look slightly tilted. The text now says so. Finding 5 may be incomplete, as the first 30 s of sub-12 visual run 5 match a file that must belong to another person. The matching files are now printed (sub-23 imagery runs 2 and 3), and they match because all three start with the same flat line at 1.5396 microsiemens, so no one's recording is in another person's file. The finding and the plot now say what stands before the named run in each file. Finding 9 gives no versions, and finding 10 names an output shared by 12 cells. Both are corrected. In cell 98 the axis cuts off the shock artifact. The plot now says so. Cells 22 and 23 have no plot, and the verifier agrees that one would add little. None is added. The record of round 1 omitted some numbers, the labels of problems that do not affect a conclusion, Problem 9 and Problem 6 for some claims. They are added. The quotation from Greening et al. (2022) could not be checked by the verifier, and its full text GREENING.")
d["verifications"].append(dict(date="2027-01-01",kind="agent",by=R1["by"],reviewed=rev,results=res,
 findings=[dict(finding=1,agrees=True,
  reason="Cell 20 shows that sub-03 imagery run 2 equals run 3 and sub-14 visual run 3 equals run 4. The largest difference is 0.000000 microsiemens over 219 and 223 s. That the shock triggers are at the other run's times is shown with one qualification. In sub-14 one of the two shocks (134.2 s) falls at the same time in both runs. \"The recordings that belong under those names are not in the dataset\" is inferred, not printed. Versions 1.0.0 and 1.0.4 are supported by cell 5, and no fixed_in is given. The verifier agrees with critical. The data are wrong and nothing in the files says so.",
  response="Rating kept. The statement now gives the qualification for sub-14. The cell now searches every SCR file for the trial order of the two missing recordings. No other file of the same person has it, and each file of another person with that order is explained by that person's own events. The statement says that they were not found, and how this was looked for. No fixed_in is given, as 1.0.4 is the newest version.")]))
import os
g=os.environ.get("GREENING","could not be fetched again in this revision either, so that quotation rests on the round 1 reading of it")
d["verifications"][1]["reviewed"]=d["verifications"][1]["reviewed"].replace("GREENING",g)
open(P,"w").write(yaml.safe_dump(d,sort_keys=False,allow_unicode=True,width=100,default_flow_style=False))
t=open(P).read(); print(len(t),"—" in t,re.findall(r".{30}\brather\b.{20}",t))
print({k:sum(1 for c in spec if c in v) for k,v in dict(SCR=SCR,ROI=ROI,WB=WB,MV=MV).items()})
E
python3 $TMPDIR/w/record.py && git diff --stat
mkdir -p $TMPDIR/green; curl -s -m 40 -A "research-client" -o $TMPDIR/green/g.xml -w "%{http_code} %{size_download}\n" https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8770773/fullTextXML; curl -s -m 40 -L -A "research-client" -o $TMPDIR/green/g.html -w "%{http_code} %{size_download}\n" "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8770773&rettype=xml"; grep -o "[^.]*median filter[^.]*\." $TMPDIR/green/g.* | head -3 | cut -c1-500; grep -n -i "greening" $TMPDIR/w/texts.py $TMPDIR/w/edit_nb.py | cut -c1-300 | head; python3 $TMPDIR/w/cells.py entries/burleigh-2023/reproduce_burleigh_2023.ipynb 98 | grep -i -o "[^.]*median filter[^.]*\."; grep -n -o "median filter[^.\"]*" entries/burleigh-2023/burleigh.py entries/burleigh-2023/reproduce_burleigh_2023.ipynb | head
```

```
--- a/entries/burleigh-2023/README.md
+++ b/entries/burleigh-2023/README.md
-on an assumption about a method the paper leaves open.
+on an assumption about a method the paper leaves open. Four skin conductance outcomes have a change
+proposed, marked in the table, which a third verification round has still to review. They depend on
+whether the filter runs in both directions, as in the main reading, or forwards only, as in the source
+that the group's earlier study cites for it.
-| scr-visual-acquisition | partially reproduced (assumed) |
-| scr-no-imagery-to-view-generalization | not reproduced (assumed) |
+| scr-visual-acquisition | partially reproduced (assumed), proposed: reproduced |
+| scr-no-imagery-to-view-generalization | not reproduced (assumed), proposed: reproduced |
-| scr-other-pairs-not-different | partially reproduced (assumed) |
+| scr-other-pairs-not-different | partially reproduced (assumed), proposed: reproduced |
-| scr-bayes-generalization | not reproduced (assumed) |
+| scr-bayes-generalization | not reproduced (assumed), proposed: partially reproduced |
-response and the same triggers, every BOLD run for duplicates and motion, every SCR file for
+response and the same triggers, the 336 BOLD runs analysed (of 768) for duplicates and motion, every SCR file for
-- `reproduce_burleigh_2023.ipynb`: the analysis. It takes about 30 minutes, most of it reading and
+- `reproduce_burleigh_2023.ipynb`: the analysis. It takes about 20 to 40 minutes, most of it reading and
Installed kernelspec registry-burleigh-2023 in executed/burleigh-2023/.venv/share/jupyter/kernels/registry-burleigh-2023
[... 3 more lines not kept]
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
python3 $TMPDIR/w/post.py > $TMPDIR/w/diff3.txt; diff $TMPDIR/w/diff2.txt $TMPDIR/w/diff3.txt | cut -c1-200
for w in "0\.9" "six motion\|motion parameters\|temporal derivative"; do grep -o "[^.>]*\($w\)[^.<]*[.<]" $TMPDIR/green/g.xml | head -5 | cut -c1-400; done
python3 - <<'E'
import os
p=os.environ["TMPDIR"]+"/w/record.py"; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:50]); s=s.replace(a,b)
r("and neither reading has both within tolerance of 2.65 and 2.49","and they are not both within tolerance of 2.65 and 2.49")
r("could not be checked by the verifier, and its full text GREENING.","could not be checked by the verifier. It was read again in the full text in this revision (\\\"a median filter over 50 samples\\\") and stands.")
i=s.index("import os\ng=os"); j=s.index("open(P,\"w\")"); s=s[:i]+s[j:]
open(p,"w").write(s)
p="entries/burleigh-2023/README.md"; t=open(p).read()
a=t.index("Checks made on the data."); b=t.index("The attempt record, with")
import textwrap
t=t[:a]+textwrap.fill(" ".join(t[a:b].split()),100,break_long_words=False,break_on_hyphens=False)+"\n\n"+t[b:]
open(p,"w").write(t)
E
python3 $TMPDIR/w/record.py; python tools/entry.py check entries/burleigh-2023 | tail; grep -n "stamp\|hash" tools/entry.py | head -20
python3 - <<'E'
import yaml,collections
d=yaml.safe_load(open("attempts/burleigh-2023-01.yaml")); import subprocess
o=yaml.safe_load(subprocess.check_output(["git","show","HEAD:attempts/burleigh-2023-01.yaml"]))
print(collections.Counter(x["outcome"] for x in d["outcomes"]), [(a["claim"]) for a,b in zip(d["outcomes"],o["outcomes"]) if a["outcome"]!=b["outcome"] or a.get("measured")!=b.get("measured")])
for x in d["outcomes"]:
    if "proposed" in x: print(x["claim"],x["proposed"],"\n")
v=d["verifications"][1]; print(len(v["results"])); print(v["reviewed"],"\n"); print(v["findings"])
for c in ["fear-no-order-effect","scr-other-pairs-not-different","scr-three-way-interaction","roi-imagery-acquisition","mvpa-ain-imagery-to-visual-acquisition","mvpa-amygdala-view-to-imagery-generalization","habituation-imagery-conjunction"]:
    print(next(r for r in v["results"] if r["claim"]==c),"\n")
E
```

```
10,11c10,11
< +335 SCR files read in 28 s
< +336 BOLD runs of 56 person-phases processed in 928 s
---
> +335 SCR files read in 27 s
> +336 BOLD runs of 56 person-phases processed in 904 s
882c882
< +Notebook time 20.9 minutes
---
> +Notebook time 20.5 minutes
 = 0.95, and in the imagine condition, <
 = 0.93.
 = 0.90, and <
 = 0.999.
 Next, the SCR peak was calculated by taking the maximum SCR response from 1 to 8 s and subtracting the minimum SCR value from 0 to 0.99 s on a trial-by-trial basis, and any response less than 0.
 We included a model for the temporal derivative of each condition of interest.
 We also included several nuisance regressors including six motion correction parameters, and motion censoring regressors for any volume with &gt; 0.
, Visit 1: (‘view’ CS+) − (‘imagine’ CS+)); Visit 2: (‘view’ CS+) −  (‘down-regulate’ CS+)]; our physiological regressor, which was the time-series of the right aIn extracted from the preprocessed and filtered data supplied to our initial first-level analyses (with no convolution, no temporal derivative and no temporal filtering); and the critical PPI regressor, which is modelled as the interactio
 No temporal derivative or temporal filtering was applied to the PPI regressor.
 Our PPI modelled also included nuisance regressors which included one regressor reflecting the shared variance of the two PPI conditions of interest [Visit 1: (‘view’ CS+) + (‘imagine’ CS+)); Visit 2: (‘view’ CS+) + (‘down-regulate’ CS+)], all the other conditions, six motion correction parameters, and motion censoring regressors (the same as described in the main level 1 analysis).
[... 49 more lines not kept]
```

**Agent**

Numbers are identical between runs, and the record passes its check. I rewrapped one README paragraph after the run, so I need to know whether that invalidates the run's stamp.

**Agent calls Bash**

```bash
sed -n 601,635p tools/entry.py; python3 - <<'E'
import sys,json; sys.path.insert(0,"tools"); import entry; from pathlib import Path
s=json.load(open("executed/burleigh-2023/.clean-run.json")); print(s["hash"]==entry.entry_hash(Path("entries/burleigh-2023")))
E
git diff entries/burleigh-2023/README.md | tail -32; grep -n "" entries/burleigh-2023/README.md | awk 'length>115' | head; git status --short | head -20
```

```
def entry_hash(entry_dir: Path) -> str:
    """A hash of everything a run of the entry's notebooks reads from the repository: every file of the entry (its
    notebooks, helpers, lock and entry.yaml, which names the Python and the dataset versions), the packages `run`
    adds, and RUN_VERSION. Two runs from the same hash execute the same code on the same data versions."""
    import hashlib
    h = hashlib.sha256(f"run {RUN_VERSION}; harness {' '.join(HARNESS)}; python {python_of(entry_dir)}\n".encode())
    for path in sorted(p for p in entry_dir.rglob("*") if p.is_file()):
        rel = path.relative_to(entry_dir)
        if any(part in ("__pycache__", ".ipynb_checkpoints", ".venv") or part.endswith(".pyc") for part in rel.parts):
            continue
        h.update(f"{rel.as_posix()}\0{file_hash(path)}\n".encode())
    return h.hexdigest()


def reusable(entry_dir: Path, output_dir: Path, max_minutes: float) -> dict | None:
    """The stamp of executed copies that a run now would only make again: made from this hash, each copy still as
    the run left it, each within the time limit asked for now, and not older than REUSE_DAYS. Else None."""
    try:
        stamp = json.loads((output_dir / STAMP).read_text())
        entry = yaml.safe_load((entry_dir / "entry.yaml").read_text())
[... 64 more lines not kept]
```

**Agent**

The README is part of the hash and the rewrap was cosmetic. Putting its line breaks back to the text the run used keeps the stamp valid without another 20-minute run.

**Agent calls Bash**

```bash
python3 - <<'E'
p="entries/burleigh-2023/README.md"; t=open(p).read()
a=t.index("Checks made on the data."); b=t.index("The attempt record, with")
t=t[:a]+"""Checks made on the data. The trial codes were checked against the occipital response to viewed
stimuli and against the trigger channels of the SCR files, the event clock against the occipital
response and the same triggers, the 336 BOLD runs analysed (of 768) for duplicates and motion, every SCR file for
duplicates, length, noise and the response to the shock, the registration of every person and the recovery
of known displacements, and the files of version 1.0.4 against version 1.0.0. The problems found are
in the record.

"""+t[b:]
open(p,"w").write(t)
E
python tools/entry.py all entries/burleigh-2023 2>&1 | tail -4
ls -la scripts | head; git diff --check | head
python3 - <<'E'
import json,re
nb=json.load(open("entries/burleigh-2023/reproduce_burleigh_2023.ipynb")); print("outputs left:",sum(bool(c.get("outputs")) for c in nb["cells"]))
for f in ["entries/burleigh-2023/README.md","entries/burleigh-2023/burleigh.py","attempts/burleigh-2023-01.yaml","entries/burleigh-2023/reproduce_burleigh_2023.ipynb"]:
    t=open(f).read(); print(f,"—" in t,len(re.findall(r"\brather\b",t)))
ex=json.load(open("executed/burleigh-2023/reproduce_burleigh_2023.ipynb")); print("errors:",sum(o.get("output_type")=="error" for c in ex["cells"] for o in c.get("outputs",[])), "same source:",[c["source"] for c in ex["cells"]]==[c["source"] for c in nb["cells"]])
E
date -u
```

```
0 error(s)
pass  reproduce_burleigh_2023.ipynb  (1236 s, reused)
reused the executed copies of 2027-01-02 00:05 UTC: nothing the run reads has changed since (hash 4ead95372802). Nothing was executed and no environment was built; --fresh runs it again.
crw-rw-rw- 1 nobody nogroup 1, 3 Jan  1 22:35 scripts
outputs left: 0
entries/burleigh-2023/README.md False 0
entries/burleigh-2023/burleigh.py False 0
attempts/burleigh-2023-01.yaml False 0
entries/burleigh-2023/reproduce_burleigh_2023.ipynb False 0
errors: 0 same source: True
Sat Jan  2 00:06:42 UTC 2027
```

**Agent**

The round 2 revision of `burleigh-2023-01` is finished. The final full run passed with 0 errors in 21 minutes, and nothing has been committed or pushed.

## Outcomes
All 55 verified outcomes stay as they were: 37 reproduced, 5 partially reproduced, 10 not reproduced and 3 blocked. Four skin conductance (SCR) outcomes now carry a `proposed` change, so a third verification round is needed:

| Claim | Now | Proposed |
|---|---|---|
| `scr-visual-acquisition` | partially reproduced | reproduced |
| `scr-no-imagery-to-view-generalization` | not reproduced | reproduced |
| `scr-other-pairs-not-different` | partially reproduced | reproduced |
| `scr-bayes-generalization` | not reproduced | partially reproduced |

- **Reason:** the group's earlier study cites Bush et al. (2018) for its filter, and that paper ran it in one direction only. The main analysis here runs it in both.
- **Caveats, stated in the notebook and the record:**
  - I read that source when the results for both directions were already known.
  - It is still an assumption that this paper filtered its signal at all.
  - Three of the four changes depend on subtracting the starting level before filtering.

## Added or corrected
- **SCR tests:** every test now runs at seven cut-offs in both filter directions.
- **Critical finding (two SCR files that hold another run):** the rating is kept. The notebook now searches every SCR file for the two missing recordings and does not find them.
- **Joined SCR files:** the verifier inferred that sub-12's file begins with another person's recording. It does not: the files match because they start with the same flat line.
- **Insula classifier, imagery to visual:** P is 0.067, but 0.035 if the classifier's offset is set differently for two people. I kept the standard LIBSVM setting, and the notes now say this.
- **Plots:** the ones the verifier asked for are added or redrawn, and I looked at each.
- **Text and record:** I corrected the sentences the verifier found unsupported, several findings and the README. I also filled the gaps it found in the round 1 record.

## Not done
- **Comparison with FSL:** it cannot be installed in the locked environment.
- **Sample sizes:** they stay smaller than the paper's because files are missing from the dataset.
- **Plots for the missing SCR and T1 files:** none added, as the verifier agreed they would add little.
- **Questions for a reader:** none raised, as the verifier reported no misreading of the paper. It did not re-read the paper this round.

## End of run

107 turns, 82 minutes, $7.77 at API prices, result: success.
