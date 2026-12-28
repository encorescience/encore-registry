# hubner-2017 · author-revise-1 · run 52126533022

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/hubner-2017/verifier-1-report.md; ls -R entries/hubner-2017 paper questions transcripts/hubner-2017 | head -80; git status --short
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e8f4e416-54e4-40be-89d9-81e2140a761a/tool-results/brqf2upq6.txt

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
Sun Dec 27 15:09:27 UTC 2026
## A. Outcomes

All 25 claims in the claims file are tested and none is blocked. I judged them under the notebook's adopted filters, v offline and iv online, and note where another reading changes the outcome.

| Claim | Outcome | Reason |
|---|---|---|
| fig2-llp-above-chance | reproduced | The lowest subject-averaged AUC over all matrices, sizes, readings and seeds is 51.85% auditory and 58.8% visual (cell 11). It is above 50% everywhere, but only barely for P4 on auditory data. |
| fig2-visual-better-than-auditory | not_reproduced | At 4860 epochs, auditory P2 is about 65.5%, not above 70%. Visual P2 is about 93.7% and P3 is 85 to 92%, not at least 95% (cell 14). Partial needs auditory P1 and P2 both above 70%, and this fails in every reading and seed. Visual is higher than auditory for all four matrices. |
| fig2-naf-ranking | reproduced | The NAFs are 21.78, 38.30, 55.85 and 375.25, which I recomputed. The order holds at 8 of 8 points in both paradigms, all readings and all seeds (cell 16). |
| fig2-llp-needs-more-data | reproduced | Supervised exceeds LLP everywhere (smallest gap 1.03 points) and every curve rises (cell 18). |
| fig2-two-sequences-beat-three | reproduced | P2 minus P3 is 1.0 to 3.8 points auditory and 2.9 to 9.7 visual, and P2 has the lower NAF (cell 20). |
| fig3-n150 | reproduced (depends on filter) | Reading v gives -7.31 uV and 155.4 ms, with the non-target minimum below half (cell 24). Reading iii is partial. Readings i, ii and iv miss both means. |
| fig3-p300 | reproduced (depends on filter) | Reading v gives 1.87 uV and 396.2 ms (cell 26). Readings iii and iv are partial. Readings i and ii fail both. |
| table1-supervised-auc | reproduced | The mean is 97.75% under v. All readings give 94.2 to 97.75%, within 4.75 of 97.5 (cell 28). |
| homogeneity-bootstrap | partially_reproduced | Under v, the paired test on 31 channels finds S4 and S8 targets, and the two-sample tests find none; both are partial. The pair
[... 164 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 45,420p docs/protocol.md
```

```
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

Read the code the paper links to before writing criteria. Say what it holds,
and record the repository and commit read. Where the Methods leave a choice
open and the code settles it, follow the code and say so. Where they disagree,
follow the Methods for the main result and name the code's choice as a
[... 356 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 420,900p docs/protocol.md; ls claims | grep hubner; ls questions | grep hubner; ls attempts 2>/dev/null | head; ls; ls transcripts/hubner-2017
```

```
the notes. The outcome is the one under the claim's own seed: the criterion
  is applied as it is written. When the five do not all give that outcome,
  set `seed_sensitive: true` on the outcome (step 5).
- **Put loading and reusable measures in a helper module**, so later notebooks
  on the dataset can import it. Say in its docstring where a parameter comes
  from: the claim's criterion (which cites the paper or its code), the
  passage of the paper it was taken from (author, step 1.6), an assumption
  (say what and why), or a standard choice for a detail that cannot change a
  result (say so).
- **Keep it fast.** Reduce the data to what the analysis needs as it loads.
  Aim for under ten minutes, and keep every notebook under sixty in your own
  run. The verifier's re-run and the pull request's checks allow eighty, as a
  download from the archive can be slower there; that margin is not for
  using. If the analysis
  runs many small model fits, limit linear-algebra threads to one.
- **Keep it within memory.** The runner has 16 GB of memory and 4 CPUs, shared
  with the agent itself. Read a large file as a stream (decompress and iterate
  over it, or read the slices needed), not whole into memory; hold one large
  file's contents at a time; and run in parallel only as many as fit. A run
  that exhausts the memory ends the whole job, with nothing saved: on
[... 429 more lines not kept]
```

**Agent calls Bash**

```bash
wc entries/hubner-2017/*; cat entries/hubner-2017/entry.yaml; cat entries/hubner-2017/llp.py
```

```
46    317   2447 entries/hubner-2017/README.md
    21    119    905 entries/hubner-2017/entry.yaml
   465   3006  22959 entries/hubner-2017/llp.py
  1358   8558  64593 entries/hubner-2017/reproduce_hubner_2017.ipynb
     7      7     54 entries/hubner-2017/requirements.in
  1584   3186 130010 entries/hubner-2017/requirements.lock.txt
  3481  15193 220968 total
schema_version: 1
name: hubner-2017
type: reproduction
title: Learning from label proportions in a visual ERP speller (Huebner et al. 2017)
description: Tests the findings of Huebner et al. (2017) on Zenodo 5831826, the raw EEG of 13 subjects
  using a visual speller decoded without calibration by learning from label proportions (LLP). It covers
  the evoked responses, supervised classification, homogeneity of the two stimulus sequences, online and
  post hoc spelling, and the comparison with an expectation-maximization decoder. The simulations of
  Figure 2 use the paper's epoched deposit, Zenodo 192684.
license: Apache-2.0
notebooks:
- path: reproduce_hubner_2017.ipynb
  title: Reproducing Huebner et al. (2017) from Zenodo 5831826
[... 473 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/show.py <<'E'
import json,sys
nb=json.load(open(sys.argv[1])); lo,hi=int(sys.argv[2]),int(sys.argv[3])
for i,c in enumerate(nb['cells'][lo:hi],lo):
    print(f"\n#### [{i}] {c['cell_type']} id={c.get('id')} tags={c['metadata'].get('tags')}")
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        t=o.get('text') or o.get('data',{}).get('text/plain') or o.get('traceback')
        if t: print('--> '+''.join(t))
E
ls -la executed executed/hubner-2017 executed/hubner-2017/* | head -40
f=executed/hubner-2017/reproduce_hubner_2017.ipynb; python3 -c "
import json;print(len(json.load(open('$f'))['cells']))"; python3 $TMPDIR/show.py $f 0 24
```

**Agent calls Bash**

```bash
cat attempts/hubner-2017-01.yaml
```

```
<persisted-output>
Output too large (38.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e8f4e416-54e4-40be-89d9-81e2140a761a/tool-results/b92s9tvou.txt

Preview (first 2KB):
-rw-r--r-- 1 runner runner 442575 Dec 27 14:45 executed/hubner-2017/reproduce_hubner_2017.ipynb
-rw-r--r-- 1 runner runner    171 Dec 27 14:45 executed/hubner-2017/result.json

executed:
total 12
drwxr-xr-x  3 runner runner 4096 Dec 27 15:09 .
drwxr-xr-x 21 runner runner 4096 Dec 27 15:09 ..
drwxr-xr-x  3 runner runner 4096 Dec 27 14:45 hubner-2017

executed/hubner-2017:
total 456
drwxr-xr-x 3 runner runner   4096 Dec 27 14:45 .
drwxr-xr-x 3 runner runner   4096 Dec 27 15:09 ..
-rw-r--r-- 1 runner runner    317 Dec 27 14:45 .clean-run.json
drwxr-xr-x 5 runner runner   4096 Dec 27 14:22 .venv
-rw-r--r-- 1 runner runner 442575 Dec 27 14:45 reproduce_hubner_2017.ipynb
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/hubner-2017.yaml | head -330
```

```
<persisted-output>
Output too large (31.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e8f4e416-54e4-40be-89d9-81e2140a761a/tool-results/bdwqdf8c2.txt

Preview (first 2KB):
schema_version: 3
id: hubner-2017-01
datasets:
- archive: zenodo
  id: '5831826'
  version: '5831826'
  doi: 10.5281/zenodo.5831826
  relation: primary
paper: doi:10.1371/journal.pone.0175856
date: 2026-12-27
entry: hubner-2017
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 34 more lines not kept]
```

```
Exit code 1
bwrap: Can't get type of source .git/config.worktree.lock: No such file or directory
```

**Agent calls Bash**

```bash
D=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e8f4e416-54e4-40be-89d9-81e2140a761a/tool-results; tail -c +1900 $D/b92s9tvou.txt | head -c 24000
```

```
uations and figures read from the publisher's copy).
- **Open methods.** The paper does not fix the filter's attenuation, direction or whether 0.5 and 8 Hz are pass-band or stop-band edges. Five readings are run for every claim on the online study. i, ii and iii are the claims file's; iv (forward) and v (forward and backward) take 0.5 to 8 Hz as the pass band. v is adopted for offline analysis and iv for online decoding, as an assumption: the authors' own epochs are zero phase and hold activity above 8 Hz, and only a forward filter can run online. The claims file, written without the data, ranks i first; the outcome under i is given wherever it differs. "dep" is a filter fitted to the authors' epochs, a check and not a reading.

All claims are tested and none is blocked. The five claims on Figure 2 use record 192684; the others use the dataset.

| Claim | Status |
|---|---|
| fig2-llp-above-chance | tested |
| fig2-visual-better-than-auditory | tested |
| fig2-naf-ranking | tested |
| fig2-llp-needs-more-data | tested |
| fig2-two-sequences-beat-three | tested |
| fig3-n150 | tested |
| fig3-p300 | tested |
| table1-supervised-auc | tested |
| homogeneity-bootstrap | tested |
| fig4-s11-sequences-similar | tested |
| fig5ab-reconstructed-means | tested |
| fig5c-mean-convergence | tested |
| fig6a-online-accuracy | tested |
[... 325 more lines not kept]
```

**Agent calls Bash**

```bash
D=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e8f4e416-54e4-40be-89d9-81e2140a761a/tool-results; tail -c +25900 $D/b92s9tvou.txt
```

```
fontsize=8, loc="upper left"); plt.show()
print("plotted range", round(min(curves[(sim_seeds[0], t, "a", "whole")].values.min() for t in ("auditory", "visual")), 1), "to", round(max(v.max() for (q, t), v in sup.items() if q == sim_seeds[0]), 1))
--> <Figure size 1000x380 with 2 Axes>
--> plotted range 52.6 to 99.5


#### [14] markdown id=beffa24f tags=None
### fig2-visual-better-than-auditory

> LLP performs much better on the visual than on the auditory data. On the visual data it is almost perfect for matrices P1 to P3. On the auditory data it still exceeds an AUC of 70% for P1 and P2 when given enough data.

#### [15] code id=71dd12b1 tags=['claim:fig2-visual-better-than-auditory']
for r in READ2:
    for q in sim_seeds:
        a, v = curves[(q, "auditory", *r)][4860], curves[(q, "visual", *r)][4860]
        print(r, "auditory", a.round(1).to_dict(), "visual", v.round(1).to_dict(), "| P1, P2 auditory > 70:", bool(a.P1 > 70), bool(a.P2 > 70), "| visual higher, all four:", bool((v > a).all()), "| visual P1 to P3 at least 95:", [bool(v[m] >= 95) for m in ("P1", "P2", "P3")])
# variants with the first seed: no baseline correction (the files have none), and Fp1 and Fp2 dropped
var = {"no baseline": lambda d: d["raw"], "without Fp1, Fp2": lambda d: (d["raw"] - np.repeat(d["base"], 6, 1))[:, np.repeat([c not in ("Fp1", "Fp2") for c in d["channels"]], 6)]}
for name, f in var.items():
    o = llp.pool(llp.simulate, [(f(SIM[k]), SIM[k]["target"], [sim_seeds[0], k[1], len(k[0])]) for k in SIM])
[... 109 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +2200 attempts/hubner-2017-01.yaml | head -c 28000
```

**Agent calls Bash**

```bash
head -c 29000 claims/hubner-2017.yaml
```

**Agent calls Bash**

```bash
tail -c +29000 claims/hubner-2017.yaml
```

```
first part of the criterion fails. The visual AUC
    is higher than the auditory for all four matrices. On the visual data P1 is 97.8 to 98.0%, P2 93.4
    to 93.8% and P3 85.4 to 91.7%, below the registry's 95% for P2 and P3. Leaving out the baseline correction
    or Fp1 and Fp2 changes nothing. The cause of the lower P2 values was not found.
  deviations:
  - How epochs are shared between sequences is open (claims file); equal sequences and all epochs used
    were both run, each with the assignment drawn over all epochs taken or within each training set. All
    give the same outcome.
  - 20 random assignments are averaged and 8 numbers of epochs from 500 to 4860 are used, both standard
    choices. The files hold 63 EEG channels, where the Methods state 64.
- claim: fig2-naf-ranking
  outcome: reproduced
  notebook: reproduce_hubner_2017.ipynb
  output: claim:fig2-naf-ranking
  measured:
  - 21.78
  - 38.3
  - 55.85
  - 375.25
  notes: NAF 21.78, 38.30, 55.85 and 375.25. The order P1, P2, P3, P4 holds averaged, at 4860 epochs and
[... 408 more lines not kept]
```

```
# Claims for Hübner, Verhoeven, Schmid, Müller, Tangermann & Kindermans (2017), PLoS ONE 12(4)
# e0175856, on Zenodo 5831826 ("Raw EEG Data for: Learning from Label Proportions in
# Brain-Computer Interfaces", version 1.0.0).
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-27, protocol as stated in docs/protocol.md, reader role.
#
# Text read: the version of record as served by Europe PMC (PMC5391120, open access JATS), full
# text with Methods, Results, legends, Table 1 and Discussion
# (paper/10.1371-journal.pone.0175856.txt). The article has no supplement. The stored text drops
# the equations and the figures (among them the mixing matrices and noise amplification factors
# printed inside Figure 2), and no PDF was supplied, so the equations and Figures 2 to 7 were read
# from the publisher's open access copy of the same article (journals.plos.org, 2026-12-27).
# Values said below to be "read from the figure" are readings by eye, except for Figure 6, whose
# coloured squares were counted from the image by a script. Figure 6 draws 62 columns, not 63, in
# both panels, so one of the 63 characters is not shown; counts from it are over 2418 characters
# (62 for each of 39 sentences) and the figure does not say which character is missing.
#
# Data: the paper cites Zenodo 10.5281/zenodo.192684, which its description says holds the
# preprocessed, epoched data of the online study (N = 13), the auditory and visual offline data
# used for the simulations (N = 5), and sequence.mat, "Sequence data necessary for applying LLP to
[... 403 more lines not kept]
```

```
Exit code 1
bwrap: Can't get type of source .git/config.worktree.lock: No such file or directory
```

**Agent calls Bash**

```bash
tail -c +28900 claims/hubner-2017.yaml
```

```
ne-accuracy, the share of
    characters of S4 spelled correctly is at least the average over the 13 subjects. The squares
    counted in Figure 6A give S4 about 95% against 84% on average. The post hoc errors of S4 (none in
    Figure 6B) are reported, and whether S4 is the significant subject in homogeneity-bootstrap is
    stated beside the outcome.
- id: fig6b-post-hoc
  statement: Re-analysing every character with the LLP classifier obtained at the end of its sentence
    gives extremely high performance, with zero or one error for 10 of 13 subjects.
  source: Results, Online spelling performance, paragraph 2; Figure 6B
  quote: The post hoc performance of the LLP is extremely high, showing zero or one error for 10 out
    of 13 subjects
  expected:
    quantity: subjects with at most one post hoc error in their 189 characters
    value: 10
    tolerance: 1
    unit: subjects
  criterion: For each sentence the LLP classifier of the file header trained on all 63 characters
    decodes all 63 again (Results, same paragraph; Methods, Unsupervised post hoc
    classification). Errors are counted per subject over the three sentences, which is what Figure
    6B shows (S3, S8 and S11 have more than one; about 95% correct overall by counting its
[... 135 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c 3500 attempts/hubner-2017-01.yaml; cat transcripts/hubner-2017/author-report.md; cat questions/hubner-2017.yaml 2>/dev/null; sed -n '/fig2-visual-better/,/measured/p' attempts/hubner-2017-01.yaml | head -12
```

```
the labels, the sequences and the online results cannot be read.
  notebook: reproduce_hubner_2017.ipynb
  output: finding-online-outcome-codes
- kind: data_missing
  severity: major
  statement: The online outcome of each character is marked only for S7 to S13 and sentences 2 and 3 of
    S6, 23 of 39 sentences, and two characters of S12 lack it. The symbol selected online is not recorded
    for anyone. The paper's online accuracy of 84.5% cannot be read from the files alone.
  notebook: reproduce_hubner_2017.ipynb
  output: finding-online-outcome-codes
- kind: data_missing
  severity: major
  statement: Runs 5 to 8 of Block 2 of S6 (1904 highlights) have no optical markers. All nine runs of
    that block, five of which have the markers, are in a subfolder, block_without_optical, that the record
    does not mention, so a reader of the top folder misses a whole sentence. Software markers precede
    the optical ones by a median of 59 ms.
  notebook: reproduce_hubner_2017.ipynb
  output: finding-s6-no-optical-markers
- kind: other
  about: data
[... 128 more lines not kept]
```

**Agent calls Bash**

```bash
f=executed/hubner-2017/reproduce_hubner_2017.ipynb; python3 $TMPDIR/show.py $f 24 56 | head -c 28000
```

```
#### [24] code id=09b5e686 tags=['claim:fig2-two-sequences-beat-three']
for r in READ2:
    print(r, {t: [round(float((curves[(q, t, *r)].loc["P2"] - curves[(q, t, *r)].loc["P3"]).mean()), 2) for q in sim_seeds] for t in ("auditory", "visual")}, "P2 minus P3, averaged over the numbers of epochs, five seeds")
print("NAF P2 %.1f, P3 %.1f" % (NAF["P2"], NAF["P3"]))
--> ('a', 'whole') {'auditory': [1.3, 1.37, 1.27, 1.04, 1.53], 'visual': [3.01, 3.11, 3.02, 3.03, 3.0]} P2 minus P3, averaged over the numbers of epochs, five seeds
('a', 'train') {'auditory': [1.37, 1.07, 1.31, 1.5, 1.29], 'visual': [2.98, 2.94, 2.92, 3.11, 3.01]} P2 minus P3, averaged over the numbers of epochs, five seeds
('b', 'whole') {'auditory': [3.49, 3.58, 3.75, 3.55, 3.33], 'visual': [9.39, 9.62, 9.72, 9.64, 9.54]} P2 minus P3, averaged over the numbers of epochs, five seeds
('b', 'train') {'auditory': [3.6, 3.59, 3.58, 3.57, 3.57], 'visual': [9.42, 9.64, 9.35, 9.57, 9.55]} P2 minus P3, averaged over the numbers of epochs, five seeds
NAF P2 38.3, P3 55.9


#### [25] markdown id=03ad2606 tags=None
**Result: reproduced.** P2 has the lower factor (38.3 against 55.9) and the higher AUC in both tasks, by 1 to 4 points on the auditory and 3 to 10 points on the visual data.

#### [26] markdown id=a53cbb64 tags=None
## Evoked responses and supervised classification (Figure 3, Table 1)

#### [27] code id=1b8d4d4c tags=None
def erp(d, k):
    return d["sums"][k].sum((0, 1)) / d["counts"].sum((0, 1))[:, None, None]                   # target, non-target
[... 326 more lines not kept]
```

**Agent calls Bash**

```bash
f=executed/hubner-2017/reproduce_hubner_2017.ipynb; python3 $TMPDIR/show.py $f 24 56 | tail -c +28001 | head -c 29000
```

```
5 -0.6 -5.9 -6.3 -6.1 -5.8 -7. ] (true -7.6) weaker False
iii  sentence 3, against all     : distance [57.  38.2 19.4 13.1  6.3  5.2  3.8] rho -1.00 falls True; O1 and O2 [ 1.5 -0.6 -5.9 -6.3 -6.1 -5.8 -7. ] (true -7.4) weaker False
iv   sentence 1, against sentence: distance [197.  116.7  28.4  21.1  11.3   6.2   5.6] rho -1.00 falls True; O1 and O2 [21.  12.2 -2.7 -4.2 -3.2 -4.7 -4.8] (true -5.0) weaker False
iv   sentence 1, against all     : distance [198.7 118.4  30.2  22.8  12.9   7.4   7.1] rho -1.00 falls True; O1 and O2 [21.  12.2 -2.7 -4.2 -3.2 -4.7 -4.8] (true -4.9) weaker False
iv   sentence 2, against sentence: distance [45.8 18.9 14.9  7.6  5.9  7.8  7.6] rho -0.71 falls True; O1 and O2 [-19.2  -2.   -6.5  -6.7  -5.7  -5.1  -4.4] (true -4.5) weaker True
iv   sentence 2, against all     : distance [45.9 18.4 14.1  6.8  6.2  8.3  8.3] rho -0.71 falls True; O1 and O2 [-19.2  -2.   -6.5  -6.7  -5.7  -5.1  -4.4] (true -4.9) weaker True
iv   sentence 3, against sentence: distance [72.7 37.5 17.3 12.8  6.9  4.7  3.3] rho -1.00 falls True; O1 and O2 [ 6.7  2.4 -3.5 -3.8 -3.4 -3.5 -4.3] (true -5.2) weaker False
iv   sentence 3, against all     : distance [71.4 36.3 16.1 11.8  6.4  4.8  2.9] rho -1.00 falls True; O1 and O2 [ 6.7  2.4 -3.5 -3.8 -3.4 -3.5 -4.3] (true -4.9) weaker False
v    sentence 1, against sentence: distance [291.8 100.7  36.5  35.2  19.9  11.1   8.5] rho -1.00 falls True; O1 and O2 [22.5  4.2 -7.7 -5.6 -6.4 -7.8 -9.1] (true -8.9) weaker False
v    sentence 1, against all     : distance [292.8 101.7  37.6  36.3  20.9  11.9   9.4] rho -1.00 falls True; O1 and O2 [22.5  4.2 -7.7 -5.6 -6.4 -7.8 -9.1] (true -8.9) weaker False; Fz [61.6 21.4 10.1 10.1  6.4  4.7  4.6], Cz [43.2 18.6  9.3  8.6  5.9  4.1  3.8]
v    sentence 2, against sentence: distance [56.5 13.  13.4  8.7  4.3  3.6  3.1] rho -0.96 falls True; O1 and O2 [-22.6 -11.6 -13.3 -11.7  -9.9  -9.2  -9. ] (true -8.6) weaker True
v    sentence 2, against all     : distance [56.8 12.9 12.6  7.9
[... 44 more lines not kept]
```

**Agent calls Bash**

```bash
f=executed/hubner-2017/reproduce_hubner_2017.ipynb; python3 $TMPDIR/show.py $f 56 78 | head -c 29500
```

```
#### [56] markdown id=a1c4aef3 tags=None
### fig6a-online-accuracy

> In online spelling with LLP and no calibration, 84.5% of all characters were spelled correctly, against a chance level of 3%.

#### [57] code id=29cf2135 tags=['claim:fig6a-online-accuracy']
for (k, r), x in mixed.items():
    print(f"{k:4s} ({r}) recorded where held, else recomputed: {100 * x.mean():.1f}%; all recomputed: {100 * right[k, r].mean():.1f}%")
print(f"chance {100 / llp.SELECTABLE.sum():.1f}% ({llp.SELECTABLE.sum()} symbols); adopted (iv, b): {ON.sum()} of {ON.size}; per sentence {100 * ON.mean((0, 2)).round(3)}")
--> i    (a) recorded where held, else recomputed: 84.7%; all recomputed: 87.1%
i    (b) recorded where held, else recomputed: 83.7%; all recomputed: 84.5%
ii   (a) recorded where held, else recomputed: 79.0%; all recomputed: 72.2%
ii   (b) recorded where held, else recomputed: 78.8%; all recomputed: 71.6%
iii  (a) recorded where held, else recomputed: 84.9%; all recomputed: 86.7%
iii  (b) recorded where held, else recomputed: 83.8%; all recomputed: 84.5%
iv   (a) recorded where held, else recomputed: 85.1%; all recomputed: 86.7%
iv   (b) recorded where held, else recomputed: 83.9%; all recomputed: 83.9%
v    (a) recorded where held, else recomputed: 85.2%; all recomputed: 88.3%
v    (b) recorded where held, else recomputed: 84.2%; all recomputed: 85.6%
dep  (a) recorded where held, else recomputed: 85.3%; all recomputed: 88.6%
[... 164 more lines not kept]
```

**Agent calls Bash**

```bash
f=executed/hubner-2017/reproduce_hubner_2017.ipynb; python3 $TMPDIR/show.py $f 56 78 | tail -c +29501; python3 $TMPDIR/show.py $f 78 96 | head -c 20000
```

```
#### [78] code id=728869b5 tags=None
t0 = time.time()
em_seeds = seeds("fig7a-em-dichotomous"); SENT = [(s, b) for s in S for b in (1, 2, 3)]
CONF = [(OFFLINE, True, False), (OFFLINE, False, False), (OFFLINE, True, True)] + [(k, True, False) for k in READINGS if k != OFFLINE]
jobs = []
for k, bias, z in CONF:
    for i, (s, b) in enumerate(SENT):
        x, _, st, y = part(s, b, k)
        jobs.append((x / x.std(0) if z else x, st, y, [[q, i] for q in em_seeds], bias))
o = llp.pool(llp.em_job, jobs, chunksize=2)
EM = {c: np.array(o[i * 39:(i + 1) * 39]).transpose(1, 0, 2) for i, c in enumerate(CONF)}          # seed x sentence x character
LLP = {k: np.array([L[s, b, k]["curve"] for s, b in SENT]) for k in FILTERS}
WHOLE = {k: np.array([L[s, b, k]["whole"] for s, b in SENT]) for k in FILTERS}
SUP = {k: np.array([v[0] for v in llp.pool(llp.auc_job, [(part(s, b, k)[0], part(s, b, k)[3]) for s, b in SENT], chunksize=4)]) for k in READINGS}
name = lambda c: f"{c[0]}, {'bias' if c[1] else 'no bias'}{', features scaled to unit variance' if c[2] else ''}"
print(f"{(time.time() - t0) / 60:.1f} min")
fig, ax = plt.subplots(1, 2, figsize=(10, 3.8), sharey=True, layout="constrained")
for a, c, n, col in ((ax[0], LLP[OFFLINE], "LLP", "#257de0"), (ax[1], EM[CONF[0]][0], "EM, first seed", "#f47230")):
    a.plot(np.arange(1, 64), c.T, color=col, lw=.7, alpha=.45); a.plot(np.arange(1, 64), c.mean(0), color="#1a1a1a", lw=2.2, ls="--", label="mean of 39 sentences")
    a.set(title=n, xlabel="characters", ylim=(0, 101)); a.grid(alpha=.25); a.spines[["top", "right"]].set_visible(False); a.legend(frameon=False, loc="lower right")
[... 182 more lines not kept]
```

**Agent calls Bash**

```bash
f=executed/hubner-2017/reproduce_hubner_2017.ipynb; python3 $TMPDIR/show.py $f 78 96 | tail -c +20001 | head -c 29000; cat entries/hubner-2017/README.md
```

```
# Huebner et al. (2017) from Zenodo 5831826

Tests the findings of [Huebner et al. (2017)](https://doi.org/10.1371/journal.pone.0175856) on
[ZENODO:5831826](https://zenodo.org/records/5831826), the raw EEG of 13 subjects spelling a sentence
three times with a visual speller decoded without calibration by learning from label proportions.
The simulations of Figure 2 use the paper's other deposit, [ZENODO:192684](https://zenodo.org/records/192684).

| Claim | Outcome |
|---|---|
| fig2-llp-above-chance | Reproduced |
| fig2-visual-better-than-auditory | Not reproduced |
| fig2-naf-ranking | Reproduced |
| fig2-llp-needs-more-data | Reproduced |
| fig2-two-sequences-beat-three | Reproduced |
| fig3-n150 | Reproduced, assumed filter |
| fig3-p300 | Reproduced, assumed filter |
| table1-supervised-auc | Reproduced |
| homogeneity-bootstrap | Partially reproduced, assumed test |
| fig4-s11-sequences-similar | Reproduced, assumed filter |
| fig5ab-reconstructed-means | Reproduced, assumed filter |
[... 26 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cd $TMPDIR; curl -s https://zenodo.org/api/records/192684 | python3 -c "
import json,sys;r=json.load(sys.stdin);print(r['metadata']['description'][:3000]);[print(f['key'],f['size']/1e6) for f in r['files']]"
mkdir -p dl && curl -sL -o dl/description.pdf "https://zenodo.org/api/records/192684/files/description.pdf/content"; ls -la dl; pdftotext -layout dl/description.pdf - | head -150
curl -s "https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:10.1371/journal.pone.0033758&format=json" | head -c 900; nproc; lscpu | grep Model
```

**Agent calls Bash**

```bash
cd  grep -n -i -E "EOG|64 channel|63|simulat|artificial" paper/*.txt | cut -c1-900 | head -30; grep -n -i -E "same parameters|Chebyshev|optical" paper/*.txt | cut -c1-900
```

Result: the fetched text is not kept.

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 141,147p paper/*.txt; curl -s "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC3319551/fullTextXML" | sed -e 's/<\/p>/\n\n/g' -e 's/<[^>]*>/ /g' | tr -s ' ' > $TMPDIR/dl/k.txt; wc $TMPDIR/dl/k.txt; grep -n -i -E "zero mean|unit variance|bias|initiali|pairs|normali|preprocess|cap |maximum value|infinity" $TMPDIR/dl/k.txt | cut -c1-1800
```

**Agent calls Bash**

```bash
ls executed/hubner-2017/.venv/bin | head -40; python3 -c "import pypdf" 2>&1; python3 -c "import fitz" 2>&1; which mutool pdftoppm qpdf; cat entries/hubner-2017/requirements.in; which python; python --version
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude/dl/description.pdf"
}
```

Result: the fetched text is not kept.

```
activate
activate.bat
activate.csh
activate.fish
activate.nu
activate.ps1
activate.xsh
activate_this.py
deactivate.bat
debugpy
debugpy-adapter
f2py
fonttools
idna
ipython
ipython3
jsonschema
jupyter
jupyter-dejavu
jupyter-execute
[... 36 more lines not kept]
```

```
File does not exist. Note: your current working directory is
```

**Agent calls Bash**

```bash
echo $TMPDIR; sed -n '110,124p;200,206p' $TMPDIR/dl/k.txt | cut -c1-900; cat > $TMPDIR/pdf.py <<'E'
import re,zlib,sys
d=open(sys.argv[1],'rb').read()
print(d[:10], len(re.findall(rb'/Type\s*/Page\b',d)))
E
python3 -I $TMPDIR/pdf.py $TMPDIR/dl/description.pdf; pip download pypdf --no-deps -d $TMPDIR/pyp -q 2>&1 | tail -2; ls $TMPDIR/pyp
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/dl/description.pdf"
}
```

```
/tmp/claude-1001
 Materials and Methods Preprocessing Preprocessing is an essential part of a BCI system. However, this work focuses on the underlying classifier and not on the preprocessing. For this reason, and in order to reduce computational requirements, preprocessing is kept to a minimum and no subject specific parameters were used in our experiments.

 The EEG is processed character by character, allowing the system to be applied online. The preprocessing consists of the following simple steps:

 Application of a Common Average Reference filter [26] .

 Apply a bandpass filter with lower and upper cutoff frequencies of 0.5 Hz and 15 Hz respectively.

 Normalization of each EEG channel to zero mean and unit variance.

 Dimensionality reduction by subsampling the data by a factor 6. For each of the channels, we retain 10 samples per intensification. These samples are centered at the expected time step of the P300.

 Addition of a bias term to the data.

 These steps yield a 641 and a 101 dimensional feature vector for each intensification on the BCI Competition datasets and the Akimpech dataset respectively. Please note that the bias term is counted as a feature. The incorporation of this bias term into the preprocessing stage simplifies the discussion of the classifier used in this work (see later).
 For completeness we also did an evaluation of classifiers after the entire test set was processed. These classifiers are called RE-OA-US-T and these produce results which are not representative of an online experiment but can shows us whether the classifier has improved or not.

 OA-US: The True Challenge, Spelling Without any Prior Knowledge This final experiment is the most challenging. The classifier starts initially untrained, without any data. To predict a character we add the EEG for that character to the training set and perform 3 EM iterations. After the EM procedure we predict the character. Then we go to the next one, each character increasing the unsupe
[... 6 more lines not kept]
```

```
PDF file read: /tmp/claude-1001/dl/description.pdf (431.1KB)
```

**Agent calls Bash**

```bash
cat > $TMPDIR/patch1.py <<'E'
p='entries/hubner-2017/llp.py'; t=open(p).read()
def rep(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a[:60]); t=t.replace(a,b)
rep('''def load_subject(s, md5):
''','''def count_bias(ep, seq, target, seeds, draws=2000, subsets=20):
    """What the unequal epoch counts of the two sequences do to the paired bootstrapping test (31 channels).

    The mean of fewer epochs is noisier, so it lies farther from any epoch even when both sequences hold the same
    responses. Two checks, neither of them in the paper: (1) the sequence labels are permuted within the class,
    which keeps the counts and makes the sequences homogeneous. It gives a p-value for the observed t (two-sided,
    twice the smaller tail) and how often the test as written rejects at 0.05/13. (2) Both means are taken from
    equally many epochs, none of them tested: p is the median over random subsets. One generator per seed.
    """
    e = ep[:, TIMES >= 0].reshape(len(ep), -1).astype("f4")
    out = {}
    for name, cls in (("target", target), ("non-target", ~target)):
        x, one = e[cls], seq[cls] == 1
        x = x - x.mean(0)                                        # distances do not change; less rounding
        n, n1 = len(x), one.sum()
        n2, sq, c = n - n1, (x ** 2).sum(1), (n1 / (n1 - 1)) ** 2

        def t_values(g):                                         # g: labellings x epochs, True for sequence 1
            m1, m2 = g.astype("f4") @ x / n1, (~g).astype("f4") @ x / n2
            d = c * (sq - 2 * m1 @ x.T + (m1 ** 2).sum(1)[:, None]) - (sq - 2 * m2 @ x.T + (m2 ** 2).sum(1)[:, None])
            mean = (d * g).sum(1) / n1
            return mean / np.sqrt((((d - mean[:, None]) * g) ** 2).sum(1) / (n1 - 1) / n1)

        seen, res = t_values(one[None])[0], []
        limit = stats.t.isf(.05 / 13 / 2, n1 - 1)
        for q in seeds:
            rng = np.random.default_rng(q)
            t = np.concatenate([t_values(rng.permuted(np.tile(one, (100, 1)), axis=1)) for _ in range(draws // 100)])
            tail = min((t <= seen).sum(), (t >= seen).sum())
            p, k = [], min(n1 // 2, n2)
            for _ in range(subsets):
                a = rng.permutation(np.flatnonzero(one))
                m1, m2 = x[a[:k]].mean(0), x[rng.permutation(np.flatnonzero(~one))[:k]].mean(0)
                y = x[a[k:]]
                p.append(stats.ttest_rel(((y - m1) ** 2).sum(1), ((y - m2) ** 2).sum(1)).pvalue)
            res.append((min(1, 2 * (tail + 1) / (draws + 1)), float((np.abs(t) > limit).mean()), float(np.median(p))))
        out[name] = dict(t=float(seen), k=int(k), perm=[r[0] for r in res], false=[r[1] for r in res], matched=[r[2] for r in res])
    return out


def load_subject(s, md5):
''')
rep('''        out["boot"][k] = bootstrap_test(e, seq, target, keep)
''','''        out["boot"][k] = bootstrap_test(e, seq, target, keep)
        if k == OFFLINE:
            base = zlib.crc32(b"hubner-2017/homogeneity-bootstrap")
            out["bias"] = count_bias(e, seq, target, [[base + q, s] for q in (0, 1000, 2000, 3000, 4000)])
            frontal = np.abs(e[:, :, [out["channels"].index(c) for c in ("Fp1", "Fp2")]]).max((1, 2))
            out["blinks"] = 100 * (frontal > 75).mean()
''')
a=t.index('def load_authors_s6():'); b=t.index('def _job(job):')
t=t[:a]+'''def load_authors(s):
    """The authors' own epochs of one online subject (Zenodo 192684, Ss.mat): used to check filter and timing.

    The order of the sequences is that of the raw recordings and the same for all subjects (notebook, data check).
    """
    from scipy.io import loadmat
    for i in range(8):
        try:
            with fsspec.open(URL.format(EPOCHED_RECORD, "online_study_1-7.zip" if s < 8 else "online_study_8-13.zip"),
                             block_size=2**26, skip_instance_cache=True) as f:
                data = zipfile.ZipFile(f).read(f"S{s}.mat")
            break
        except Exception:
            if i == 7:
                raise
            time.sleep(30 + 10 * i)
    epo = loadmat(io.BytesIO(data), variable_names=["epo"])["epo"][0, 0]
    del data
    t, x = epo["t"].ravel().astype(int), np.asarray(epo["x"], "f4").transpose(2, 0, 1)
    ch = [str(c[0]) for c in epo["clab"].ravel()]
    target, stim = epo["y"][0].astype(bool), epo["stimuli"].T.astype(bool)
    del epo
    keep = np.array([c not in ("Fp1", "Fp2") for c in ch])
    seq = 1 + (stim[:, ~SELECTABLE].sum(1) > 0)                 # blanks are highlighted in sequence 2 only
    group = np.arange(len(x)) // N_EV * 2 + ~target
    sums = np.zeros((378,) + x.shape[1:])
    np.add.at(sums, group, x)
    offset = float(np.abs(x[:, t <= 0].mean(1)).max())
    full = np.concatenate([np.zeros_like(x[:, :1]), x], 1)       # the files start at -190 ms, TIMES at -200 ms
    return dict(subject=s, times=t, channels=ch, target=target, stim=stim, seq=seq, offset=offset,
                feat=interval_means(x[:, :, keep], t, INTERVALS), sums=sums.reshape(189, 2, *x.shape[1:]),
                boot=bootstrap_test(full, seq, target, keep))


'''+t[b:]
rep('s6=load_authors_s6)[job[0]]','authors=load_authors)[job[0]]')
rep('''and the authors' epochs of S6."""''','''and the authors' epochs of all 13 subjects."""''')
rep('''for s in range(1, 6)] + [("s6",)]''','''for s in range(1, 6)] + [("authors", s) for s in range(1, 14)]''')
rep('''out[13:23]}, out[23], md5''','''out[13:23]}, dict(enumerate(out[23:], 1)), md5''')
rep('import time\nimport zipfile\n','import time\nimport zipfile\nimport zlib\n')
open(p,'w').write(t)
E
python3 $TMPDIR/patch1.py
cat > $TMPDIR/t1.py <<'E'
import os,sys,time,pickle,resource
for v in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS"): os.environ[v]="1"
sys.path.insert(0,'entries/hubner-2017'); import llp,numpy as np
kind,s=sys.argv[1],int(sys.argv[2]); t=time.time()
if kind=='online':
    md=llp.record_files(llp.RECORD); d=llp.load_subject(s,md[f'subject{s:02d}.zip'])
    print(d['bias'],d['blinks'])
elif kind=='authors':
    d=llp.load_authors(s); print(d['channels'],d['times'][[0,-1]],d['offset'],{k:round(v['paired'],5) for k,v in d['boot'].items()},llp.supervised_auc(d['feat'].astype(float),d['target']))
pickle.dump(d,open(os.environ['TMPDIR']+f'/{kind}{s}.pkl','wb'))
print(kind,s,'min',(time.time()-t)/60,'GB',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
E
PY=executed/hubner-2017/.venv/bin/python
$PY $TMPDIR/t1.py online 4 & $PY $TMPDIR/t1.py authors 4 & wait; date -u
```

```
['C3', 'C4', 'CP1', 'CP2', 'CP5', 'CP6', 'Cz', 'F10', 'F3', 'F4', 'F7', 'F8', 'F9', 'FC1', 'FC2', 'FC5', 'FC6', 'Fp1', 'Fp2', 'Fz', 'O1', 'O2', 'P10', 'P3', 'P4', 'P7', 'P8', 'P9', 'Pz', 'T7', 'T8'] [-190  700] 3.051757857974735e-06 {('target', '29'): np.float64(0.00033), ('target', '31'): np.float64(0.00033), ('non-target', '29'): np.float64(0.29421), ('non-target', '31'): np.float64(0.31478)} (np.float64(99.80881499499384), np.float64(99.80368690686151))
authors 4 min 2.5405152638753257 GB 1.344912
{'target': {'t': -3.4667637125433726, 'k': 756, 'perm': [np.float64(0.00399800099950025), np.float64(0.0029985007496251873), np.float64(0.001999000499750125), np.float64(0.00399800099950025), np.float64(0.0029985007496251873)], 'false': [0.0125, 0.012, 0.008, 0.018, 0.012], 'matched': [0.004445286467671394, 0.0019422736950218678, 0.0016152001917362213, 0.0067465887404978275, 0.0035423864610493183]}, 'non-target': {'t': -0.8674069339608877, 'k': 1890, 'perm': [np.float64(0.0879560219890055), np.float64(0.08495752123938032), np.float64(0.08695652173913043), np.float64(0.09195402298850575), np.float64(0.09095452273863068)], 'false': [0.1385, 0.1395, 0.1275, 0.1265, 0.1375], 'matched': [0.2437625378370285, 0.2606065273284912, 0.3821951150894165, 0.1840408444404602, 0.4606110453605652]}} 0.6613756613756614
online 4 min 2.9677293499310813 GB 2.2077
Sun Dec 27 15:16:09 UTC 2026
```

**Agent calls Bash**

```bash
cat > $TMPDIR/patch2.py <<'E'
p='entries/hubner-2017/llp.py'; t=open(p).read()
def rep(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a[:60]); t=t.replace(a,b)
rep('def em_sentence(x, stim, target, seeds, bias=True, pairs=10, iters=3, cap=1e3):','''def normalise(x, channels):
    """Epochs x (channel * interval): each channel to zero mean and unit variance over the epochs given."""
    z = x.reshape(len(x), channels, -1)
    z = z - z.mean((0, 2), keepdims=True)
    return (z / z.std((0, 2), keepdims=True)).reshape(len(x), -1)


def em_sentence(x, stim, target, seeds, bias=True, norm=None, pairs=10, iters=3, cap=1e3, channels=29):''')
rep('''    x = x.astype(float)
    if bias:
        x = np.hstack([x, np.ones((len(x), 1))])
    d, k = x.shape[1], len(seeds) * pairs * 2''','''    x = x.astype(float)
    if norm == "character":
        x = np.concatenate([normalise(q, channels) for q in np.split(x, N_CHAR)])
    d, k = x.shape[1] + bias, len(seeds) * pairs * 2''')
rep('''    gram = np.zeros((d, d))
''','')
rep('''        xt = x[:t * N_EV]
        new = xt[-N_EV:]
        gram += new.T @ new
        lam, v = np.linalg.eigh(gram)
''','''        xt = x[:t * N_EV]
        if norm == "so far":
            xt = normalise(xt, channels)
        if bias:
            xt = np.hstack([xt, np.ones((len(xt), 1))])
        lam, v = np.linalg.eigh(xt.T @ xt)
''')
open(p,'w').write(t)
E
python3 $TMPDIR/patch2.py
cat > $TMPDIR/t2.py <<'E'
import os,sys,time,pickle
for v in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS"): os.environ[v]="1"
sys.path.insert(0,'entries/hubner-2017'); import llp,numpy as np
d=pickle.load(open(os.environ['TMPDIR']+'/online4.pkl','rb')); i=d['block']==1
x,st,y=d['feat']['v'][i].astype(float),d['stim'][i],d['target'][i]
for bias,norm in ((True,None),(True,'character'),(True,'so far')):
    t=time.time(); a=llp.em_sentence(x,st,y,[1,2,3],bias,norm); dt=time.time()-t
    b=llp.em_sentence(x*(1+1e-13),st,y,[1,2,3],bias,norm)
    print(bias,norm,round(dt,1),'s'); print(' a',a[:,[0,1,2,3,4,9,62]].round(1).tolist()); print(' b',b[:,[0,1,2,3,4,9,62]].round(1).tolist()); print(' max diff per char',np.abs(a-b).max(0)[:14].round(2))
E
PY=executed/hubner-2017/.venv/bin/python
$PY $TMPDIR/t1.py online 8 & $PY $TMPDIR/t1.py online 11 & $PY $TMPDIR/t2.py; wait
```

```
True None 1.3 s
 a [[50.7, 60.1, 75.0, 72.7, 81.6, 100.0, 99.9], [38.6, 68.6, 75.0, 72.7, 81.6, 100.0, 99.9], [62.0, 60.1, 59.7, 76.5, 84.8, 100.0, 99.9]]
 b [[59.0, 56.7, 100.0, 100.0, 100.0, 100.0, 99.9], [55.8, 44.5, 100.0, 100.0, 100.0, 100.0, 99.9], [40.4, 38.1, 45.3, 78.1, 84.8, 100.0, 99.9]]
 max diff per char [2.163e+01 2.407e+01 2.500e+01 2.728e+01 1.835e+01 1.111e+01 2.600e-01
 2.000e-02 0.000e+00 0.000e+00 0.000e+00 0.000e+00 0.000e+00 0.000e+00]
True character 1.3 s
 a [[63.7, 54.9, 64.6, 75.6, 86.8, 100.0, 99.8], [39.2, 51.9, 100.0, 100.0, 100.0, 100.0, 99.8], [45.0, 44.4, 64.6, 75.6, 86.8, 100.0, 99.8]]
 b [[60.1, 62.1, 56.2, 56.2, 86.8, 100.0, 99.8], [60.1, 60.5, 55.7, 56.2, 86.8, 100.0, 99.8], [60.1, 60.5, 55.7, 56.2, 86.8, 100.0, 99.8]]
 max diff per char [20.91 16.17 44.26 43.83 13.15  1.62  0.81  0.08  0.    0.    0.    0.
  0.    0.  ]
True so far 1.6 s
 a [[63.7, 51.6, 52.2, 94.0, 99.8, 100.0, 99.9], [39.2, 51.3, 100.0, 100.0, 100.0, 100.0, 99.9], [45.0, 62.3, 76.1, 75.8, 99.8, 100.0, 99.9]]
 b [[60.1, 55.0, 55.0, 55.4, 96.6, 100.0, 99.9], [60.1, 48.6, 46.3, 91.2, 99.8, 100.0, 99.9], [60.1, 55.0, 47.6, 50.0, 99.8, 100.0, 99.9]]
 max diff per char [2.091e+01 7.330e+00 5.369e+01 3.854e+01 3.250e+00 8.600e-01 2.200e-01
 1.000e-02 0.000e+00 0.000e+00 0.000e+00 0.000e+00 0.000e+00 0.000e+00]
{'target': {'t': -3.1047617354506967, 'k': 756, 'perm': [np.float64(0.015992003998001), np.float64(0.01699150424787606), np.float64(0.012993503248375811), np.float64(0.01899050474762619), np.float64(0.01699150424787606)], 'false': [0.0135, 0.0155, 0.0095, 0.015, 0.0135], 'matched': [0.01669066771864891, 0.035086944699287415, 0.02247869037091732, 0.009339041076600552, 0.005906446371227503]}, 'non-target': {'t': -1.4760750573703858, 'k': 1890, 'perm': [np.float64(0.009995002498750625), np.float64(0.0079960019990005), np.float64(0.0079960019990005), np.float64(0.009995002498750625), np.float64(0.013993003498250875)], 'false': [0.126, 0.1295, 0.1145, 0.1335, 0.125], 
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/patch3.py <<'E'
p='entries/hubner-2017/llp.py'; t=open(p).read()
def rep(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a[:60]); t=t.replace(a,b)
rep('''            beta = 1 / np.maximum((p ** 2 - 2 * p * ey + 1).mean(0), 1e-12)''','''            beta = 1 / np.maximum((p ** 2 - 2 * p * ey + 1).mean(0), 1e-10)''')
rep('''        g = ll.reshape(len(seeds), -1)
        for j, best in enumerate(g.argmax(1)):''','''        for j, best in enumerate(first_best(ll.reshape(len(seeds), -1))):''')
rep('''        win = ll.reshape(-1, 2).argmax(1) + 2''','''        win = first_best(ll.reshape(-1, 2)) + 2''')
rep('''def em_sentence(''','''def first_best(ll, tie=.01):
    """The first candidate, in the order drawn, whose log likelihood is within `tie` of the highest."""
    return (ll >= ll.max(1, keepdims=True) - tie).argmax(1)


def em_sentence(''')
open(p,'w').write(t)
E
python3 $TMPDIR/patch3.py
cat > $TMPDIR/t3.py <<'E'
import os,sys,time,pickle,numpy as np
sys.path.insert(0,'entries/hubner-2017'); import llp
T=os.environ['TMPDIR']; out={}
eps=float(sys.argv[1])
for s in (4,8,11):
    d=pickle.load(open(f'{T}/online{s}.pkl','rb'))
    for b in (1,2,3):
        i=d['block']==b
        for norm in (None,'character','so far'):
            out[s,b,norm]=llp.em_sentence(d['feat']['v'][i].astype(float)*(1+eps),d['stim'][i],d['target'][i],[1,2,3,4,5],True,norm)
pickle.dump(out,open(f'{T}/em_{sys.argv[2]}.pkl','wb'))
E
PY=executed/hubner-2017/.venv/bin/python; export OPENBLAS_NUM_THREADS=1; time ($PY $TMPDIR/t3.py 0 base & $PY $TMPDIR/t3.py 1e-13 pert & OPENBLAS_CORETYPE=Haswell $PY $TMPDIR/t3.py 0 haswell & OPENBLAS_CORETYPE=Sandybridge $PY $TMPDIR/t3.py 0 sandy & wait)
$PY - <<'E'
import pickle,os,numpy as np
T=os.environ['TMPDIR']; L={k:pickle.load(open(f'{T}/em_{k}.pkl','rb')) for k in('base','pert','haswell','sandy')}
for k in ('pert','haswell','sandy'):
    for n in (None,'character','so far'):
        dd=np.array([np.abs(L['base'][q]-L[k][q]) for q in L['base'] if q[2]==n]); print(k,n,'max diff',dd.max().round(3),'curves differing >1:',(dd.max(2)>1).sum(),'of 45; at char 5, 10:',(dd[:,:,4]>1).sum(),(dd[:,:,9]>1).sum())
for q,v in L['base'].items():
    if q[0]!=4: print(q, v[:,[4,9,19,62]].round(0).tolist())
E
```

```
Exit code 1

real	1m19.271s
user	3m44.564s
sys	0m3.318s
Traceback (most recent call last):
  File "<stdin>", line 2, in <module>
FileNotFoundError: [Errno 2] No such file or directory: '/tmp/claude-1001/em_haswell.pkl'
```

**Agent calls Bash**

```bash
ls -la $TMPDIR/*.pkl; free -g | head -2; PY=executed/hubner-2017/.venv/bin/python; export OPENBLAS_NUM_THREADS=1
(OPENBLAS_CORETYPE=Haswell $PY $TMPDIR/t3.py 0 haswell; echo rc $?) & (OPENBLAS_CORETYPE=Zen $PY $TMPDIR/t3.py 0 sandy; echo rc $?) & wait
cat > $TMPDIR/cmp.py <<'E'
import pickle,os,numpy as np
T=os.environ['TMPDIR']; L={k:pickle.load(open(f'{T}/em_{k}.pkl','rb')) for k in('base','pert','haswell','sandy') if os.path.exists(f'{T}/em_{k}.pkl')}
for k in L:
    for n in (None,'character','so far'):
        dd=np.array([np.abs(L['base'][q]-L[k][q]) for q in L['base'] if q[2]==n]); print(k,n,'max diff',dd.max().round(3),'curves differing >1:',(dd.max(2)>1).sum(),'of 45; at char 5, 10:',(dd[:,:,4]>1).sum(),(dd[:,:,9]>1).sum())
for q,v in L['base'].items():
    if q[0]!=4: print(q, v[:,[4,9,19,62]].round(0).tolist())
E
$PY $TMPDIR/cmp.py
```

```
-rw-r--r-- 1 runner runner  18039215 Dec 27 15:15 /tmp/claude-1001/authors4.pkl
-rw-r--r-- 1 runner runner     69340 Dec 27 15:22 /tmp/claude-1001/em_base.pkl
-rw-r--r-- 1 runner runner     69340 Dec 27 15:22 /tmp/claude-1001/em_pert.pkl
-rw-r--r-- 1 runner runner     69340 Dec 27 15:22 /tmp/claude-1001/em_sandy.pkl
-rw-r--r-- 1 runner runner 159713356 Dec 27 15:20 /tmp/claude-1001/online11.pkl
-rw-r--r-- 1 runner runner 159711979 Dec 27 15:16 /tmp/claude-1001/online4.pkl
-rw-r--r-- 1 runner runner 159713382 Dec 27 15:19 /tmp/claude-1001/online8.pkl
               total        used        free      shared  buff/cache   available
Mem:              15           1           9           0           5          14
/bin/bash: line 2:     9 Segmentation fault         (core dumped) OPENBLAS_CORETYPE=Haswell $PY $TMPDIR/t3.py 0 haswell
rc 139
/bin/bash: line 2:    10 Segmentation fault         (core dumped) OPENBLAS_CORETYPE=Zen $PY $TMPDIR/t3.py 0 sandy
rc 139
base None max diff 0.0 curves differing >1: 0 of 45; at char 5, 10: 0 0
base character max diff 0.0 curves differing >1: 0 of 45; at char 5, 10: 0 0
base so far max diff 0.0 curves differing >1: 0 of 45; at char 5, 10: 0 0
pert None max diff 0.09 curves differing >1: 0 of 45; at char 5, 10: 0 0
pert character max diff 0.09 curves differing >1: 0 of 45; at char 5, 10: 0 0
pert so far max diff 0.06 curves differing >1: 0 of 45; at char 5, 10: 0 0
sandy None max diff 0.09 curves differing >1: 0 of 45; at char 5, 10: 0 0
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cat > $TMPDIR/t4.py <<'E'
import os,sys,pickle,numpy as np
sys.path.insert(0,'entries/hubner-2017'); import llp
T=os.environ['TMPDIR']; a=pickle.load(open(T+'/authors4.pkl','rb')); d=pickle.load(open(T+'/online4.pkl','rb'))
print('seq equal',(a['seq']==d['seq']).all(),(a['target']==d['target']).all())
e=a['sums'].sum(0)/np.array([a['target'].sum(),(~a['target']).sum()])[:,None,None]; t=a['times']; o,c=a['channels'].index('O1'),a['channels'].index('Cz')
w=(t>=100)&(t<=200);q=(t>=250)&(t<=500); print('authors',e[0][w,o].min(),t[w][e[0][w,o].argmin()],e[0][q,c].max(),t[q][e[0][q,c].argmax()],'Table1 -9.48 160 -0.25 500')
for k in llp.FILTERS:
    m=d['sums'][k].sum((0,1))/d['counts'].sum((0,1))[:,None,None]; tt=llp.TIMES; w=(tt>=100)&(tt<=200);q=(tt>=250)&(tt<=500)
    print(k,m[0][w,o].min().round(2),tt[w][m[0][w,o].argmin()],m[0][q,c].max().round(2),tt[q][m[0][q,c].argmax()])
for ch in ('29','31'): print(ch,{k[0]:(v['paired'],v['two_sample']) for k,v in a['boot'].items() if k[1]==ch})
E
executed/hubner-2017/.venv/bin/python $TMPDIR/t4.py; grep -n "S6REF\|\"dep\"" entries/hubner-2017/reproduce_hubner_2017.ipynb | cut -c1-160; python tools/entry.py --help | head -30
```

```
Sun Dec 27 15:23:13 UTC 2026
seq equal True True
authors -10.340165524949457 150 0.03505961835315959 500 Table1 -9.48 160 -0.25 500
i -0.71 120 0.87 400
ii 0.04 160 0.08 250
iii -0.3 100 0.74 350
iv -0.8 120 1.81 390
v -0.92 100 1.68 350
dep -1.44 100 2.16 350
29 {'target': (np.float64(0.00032879536554370457), np.float64(0.8724531321527933)), 'non-target': (np.float64(0.2942144404209703), np.float64(0.9939459932906326))}
31 {'target': (np.float64(0.00032694085289995515), np.float64(0.875845238650731)), 'non-target': (np.float64(0.3147821881009212), np.float64(0.9946176629729738))}
66:    "D, SIM, S6REF, MD5 = llp.load_everything()          # Zenodo 5831826 and, for Figure 2 and one check, 192684\n",
185:    "order = [S6REF[\"channels\"].index(c) for c in D[6][\"channels\"]]\n",
186:    "print(\"same symbols and labels:\", (S6REF[\"stim\"] == D[6][\"stim\"]).all(), (S6REF[\"target\"] == D[6][\"target\"]).all())\n",
189:    "    a, b = S6REF[\"sums\"][ch][..., order], D[6][\"sums\"][k][ch].sum(1)[:, :, 1:]\n",
200:    "print(\"share of power above 8 Hz in the summed responses of S6, %: authors' epochs\", round(share(S6REF[\"sums\"][ok][..., order]), 1), {k: round(shar
201:    "f, y = S6REF[\"feat\"].astype(float), S6REF[\"target\"]\n",
usage: entry.py [-h] [--output-dir OUTPUT_DIR] [--timeout TIMEOUT]
                [--max-minutes MAX_MINUTES] [--fresh] [--python PYTHON]
                [--before BEFORE]
[... 26 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/patch4.py <<'E'
import json
# ---- helper
p='entries/hubner-2017/llp.py'; t=open(p).read()
def rep(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a[:70]); t=t.replace(a,b)
rep("pairs=10, iters=3, cap=1e3, channels=29):","pairs=10, iters=3, cap=1e3, channels=29,\n                tie=.01, floor=1e-10):")
rep(".mean(0), 1e-10)",".mean(0), floor)")
rep("ll.reshape(len(seeds), -1))):","ll.reshape(len(seeds), -1), tie)):")
rep("first_best(ll.reshape(-1, 2)) +","first_best(ll.reshape(-1, 2), tie) +")
rep('''    other restarted from its negative; the reported classifier is the one with the highest likelihood.
''','''    other restarted from its negative; the reported classifier is the one with the highest likelihood.

    norm: that paper's preprocessing ends with "Normalization of each EEG channel to zero mean and unit variance",
    the subsampling and the "Addition of a bias term", and "The EEG is processed character by character". "character"
    normalises each channel over the epochs of one character, as that says; "so far" over all epochs up to the
    current character; None leaves the features in uV. No choice uses later epochs. The features given to EM are
    normalised, not the continuous signal (standard choice: the features are what enters the decoder).

    Ties: with one or two characters there are fewer epochs than weights, every start fits its own labels exactly
    and the noise variance goes to zero, so all likelihoods are equal and rounding error would choose. The variance
    has a floor, and among likelihoods within `tie` the first start drawn is taken, so the seed decides (assumption;
    the paper does not mention ties).
''')
rep('''    base = x[:, t <= 0].mean(1)                                # the files are not baseline corrected
''','''    base = x[:, t <= 0].mean(1)                                # the files are not baseline corrected
    names = [str(c[0]) for c in epo["clab"].ravel()]
    y = x[:, (t >= 0) & (t <= 700)] - base[:, None]
    frontal = np.abs(y[:, :, [names.index(c) for c in ("Fp1", "Fp2")]]).max((1, 2))
''')
rep('''channels=[str(c[0]) for c in epo["clab"].ravel()],
                raw=''','''channels=names, blinks=100 * (frontal > 75).mean(),
                raw=''')
rep('from collections','from collections') if 'from collections' in t else None
open(p,'w').write(t)
# ---- notebook
f='entries/hubner-2017/reproduce_hubner_2017.ipynb'; nb=json.load(open(f)); C={c['id']:c for c in nb['cells']}
def r(i,a,b,n=1):
    s=''.join(C[i]['source']); assert s.count(a)==n,(i,s.count(a),a[:60]); C[i]['source']=s.replace(a,b).splitlines(True)
def after(i,new):
    k=next(j for j,c in enumerate(nb['cells']) if c['id']==i); nb['cells'].insert(k+1,new); C[new['id']]=new
def code(id,src,tags=None): return dict(cell_type='code',execution_count=None,id=id,metadata=dict(tags=tags) if tags else {},outputs=[],source=src.splitlines(True))
def md(id,src): return dict(cell_type='markdown',id=id,metadata={},source=src.splitlines(True))
r('1d1024bf','D, SIM, S6REF, MD5 = llp.load_everything()          # Zenodo 5831826 and, for Figure 2 and one check, 192684','D, SIM, REF, MD5 = llp.load_everything()            # Zenodo 5831826 and, for Figure 2 and checks, 192684\nS6REF = REF[6]')
s=''.join(C['ff9915fa']['source'])+'''
print("channels of the simulation data:", len(SIM["visual", 1]["channels"]), SIM["visual", 1]["channels"], "same in all ten files:", all(d["channels"] == SIM["visual", 1]["channels"] for d in SIM.values()))
print("epochs with more than 75 uV at Fp1 or Fp2 (blinks), %: simulation data", {k: round(float(d["blinks"]), 1) for k, d in SIM.items()}, "online study, reading v", {s: round(float(D[s]["blinks"]), 1) for s in S})
print("authors' epochs of the online study, same symbols, labels and sequences as the raw data:", all((REF[s]["stim"] == D[s]["stim"]).all() and (REF[s]["target"] == D[s]["target"]).all() and (REF[s]["seq"] == D[s]["seq"]).all() for s in S), "; largest baseline mean", round(max(REF[s]["offset"] for s in S), 5), "uV")
'''
C['ff9915fa']['source']=s.splitlines(True)
r('71dd12b1','''for name, f in var.items():''','''def regress(d):                                                      # stands in for an EOG regression, as the files hold no EOG
    x = (d["raw"] - np.repeat(d["base"], 6, 1)).reshape(len(d["raw"]), -1, 6).astype(float); i = [d["channels"].index(c) for c in ("Fp1", "Fp2")]
    f = x[:, i].transpose(0, 2, 1).reshape(-1, 2); y = np.delete(x, i, 1); g = y.transpose(0, 2, 1).reshape(len(f), -1)
    return (g - f @ np.linalg.lstsq(f, g, rcond=None)[0]).reshape(len(x), 6, -1).transpose(0, 2, 1).reshape(len(x), -1)
var["Fp1 and Fp2 regressed out of the other channels"] = regress
for name, f in var.items():''')
after('7678c867',md('a0c1e001','''### The authors' own epochs beside Table 1

Record 192684 holds the epochs of all 13 subjects. The same measures on them show whether those epochs, and so their filter, are the ones behind Table 1. This is a check and decides no claim.'''))
after('a0c1e001',code('a0c1e002','''def ref_peaks(s):
    r = REF[s]; t = r["times"]; n = np.array([r["target"].sum(), (~r["target"]).sum()]); e = r["sums"].sum(0) / n[:, None, None]
    o, c = r["channels"].index("O1"), r["channels"].index("Cz"); w, q = (t >= 100) & (t <= 200), (t >= 250) & (t <= 500)
    return [e[0][w, o].min(), t[w][e[0][w, o].argmin()], e[1][w, o].min(), e[0][q, c].max(), t[q][e[0][q, c].argmax()]]
PR = pd.DataFrame([ref_peaks(s) for s in S], index=S, columns=P["v"].columns)
PR["AUC"] = [a[0] for a in llp.pool(llp.auc_job, [(REF[s]["feat"], REF[s]["target"]) for s in S])]
print("authors' epochs and Table 1"); print(PR.join(TABLE1.add_suffix(" paper"))[[c + e for c in TABLE1 for e in ("", " paper")]].round(2).to_string())
print("mean:", PR.mean().round(2).to_dict(), "Table 1:", TABLE1.mean().round(2).to_dict())
print("mean absolute difference from Table 1 over subjects"); print(pd.DataFrame({n: {c: (x[c] - TABLE1[c]).abs().mean() for c in TABLE1} for n, x in [("authors' epochs", PR)] + [(k, P[k].assign(AUC=tab[k])) for k in FILTERS]}).T.round(2).to_string())
def match(s, k):
    a = REF[s]["sums"][..., [REF[s]["channels"].index(c) for c in D[s]["channels"]]]; b = D[s]["sums"][k].sum(1)[:, :, 1:]
    good = np.ones(189, bool) if s != 6 else np.repeat([q[2] > 0 for q in D[6]["info"]], 7)
    return np.corrcoef(a[good].ravel(), b[good].ravel())[0, 1]
print("correlation of the authors' epochs with those cut here, by filter (S6 without its four runs)"); print(pd.DataFrame({k: [match(s, k) for s in S] for k in FILTERS}, index=S).round(3).T.to_string())
''',['finding-authors-filter']))
after('a0c1e002',md('a0c1e003','TBD'))
r('074f1257','''print("p-values, reading v''','''print("the same tests on the authors' own epochs (a check):", {(ch, t): [f"S{s} {c}" for s in S for c in ("target", "non-target") if REF[s]["boot"][c, ch][t] < alpha] for ch in ("29", "31") for t in ("paired", "two_sample")})
print("p-values, reading v''')
s=''.join(C['074f1257']['source'])+'''
# unequal counts: sequence 1 and 2 have 2268 and 756 target epochs, and 3780 and 6048 non-target epochs
print("reading v, 31 channels. t of the paired test; permutation p, share of permuted data the test rejects, and p with equal counts, each as the range over five seeds")
for c in ("target", "non-target"):
    b = {s: D[s]["bias"][c] for s in S}; print(f"{c}, equal counts of {b[1]['k']}")
    print(pd.DataFrame({s: {"t": round(v["t"], 2), "permutation p": f"{min(v['perm']):.4f}-{max(v['perm']):.4f}", "rejected when homogeneous": f"{100 * min(v['false']):.1f}-{100 * max(v['false']):.1f}%", "p, equal counts": f"{min(v['matched']):.4f}-{max(v['matched']):.4f}"} for s, v in b.items()}).T.to_string())
    for key, what in (("perm", "permutation test"), ("matched", "equal counts")):
        print(f"  {what}: significant at 0.05/13, five seeds:", [[s for s in S if b[s][key][q] < alpha] for q in range(5)])
print("mean share of permuted data rejected, against the nominal %.2f%%:" % (100 * alpha), {c: round(100 * np.mean([D[s]["bias"][c]["false"] for s in S]), 1) for c in ("target", "non-target")}, "%")
'''
C['074f1257']['source']=s.splitlines(True)
r('3a7411ee','''    p11 = min(D[11]["boot"][k][c, ch]["paired"] for c in ("target", "non-target") for ch in ("29", "31"))
''','''    p11, q11 = (min(D[11]["boot"][k][c, ch][t] for c in ("target", "non-target") for ch in ("29", "31")) for t in ("paired", "two_sample"))
''')
r('3a7411ee','smallest p of S11, any combination {p11:.4f}")','smallest p of S11 over classes and channels, paired {p11:.4f}, two-sample {q11:.4f}")')
s=''.join(C['8ce2c909']['source'])+'''
o = llp.pool(llp.sentence_job, [(REF[s]["feat"][i], REF[s]["seq"][i], REF[s]["stim"][i], REF[s]["target"][i]) for s in S for i in np.split(np.arange(12852), 3)], chunksize=2)
e = (np.array([q["posthoc"] for q in o]).reshape(13, 3, 63) != ATT).sum((1, 2)); print(f"authors' own epochs (a check): errors per subject {dict(zip(S, e.tolist()))}: at most one in {(e <= 1).sum()}")
print("more than one error in the paper (claims file): S3, S8, S11; here, reading v:", [f"S{s}" for s, n in zip(S, (~x).sum((1, 2))) if n > 1])
'''
C['8ce2c909']['source']=s.splitlines(True)
r('728869b5','CONF = [(OFFLINE, True, False), (OFFLINE, False, False), (OFFLINE, True, True)] + [(k, True, False) for k in READINGS if k != OFFLINE]','''# filter, bias term, normalisation of each channel; the first is adopted
CONF = [(OFFLINE, True, "character"), (OFFLINE, True, "so far"), (OFFLINE, True, None), (OFFLINE, False, None)] + [(k, True, "character") for k in READINGS if k != OFFLINE]''')
r('728869b5','jobs.append((x / x.std(0) if z else x, st, y, [[q, i] for q in em_seeds], bias))','jobs.append((x, st, y, [[q, i] for q in em_seeds], bias, z))')
r('728869b5',"""{', features scaled to unit variance' if c[2] else ''}\"""","""{', channels normalised, ' + c[2] if c[2] else ', not normalised'}\"""")
after('728869b5',md('a0c1e004','''With one or two characters there are fewer epochs than weights. Every start then fits its own labels exactly, all likelihoods are equal, and rounding error would choose among them. Ties are therefore broken by the order in which the starts were drawn. The next cell changes the input by one part in 10^13 and compares the curves, with and without this rule.'''))
after('a0c1e004',code('a0c1e005','''base = jobs[:39]
moved = lambda a, b: [int((np.abs(a - b)[:, :, n - 1] > 1).sum()) for n in (1, 3, 5, 10, 63)]
for what, extra in (("ties broken by draw order", ()), ("ties left to rounding", (10, 3, 1e3, 29, 0, 1e-12))):
    a = EM[CONF[0]].transpose(1, 0, 2) if not extra else np.array(llp.pool(llp.em_job, [j + extra for j in base], chunksize=2))
    b = np.array(llp.pool(llp.em_job, [(j[0].astype(float) * (1 + 1e-13), *j[1:]) + extra for j in base], chunksize=2))
    print(f"{what}: of 195 curves (39 sentences, five seeds), changed by more than 1 point after 1, 3, 5, 10, 63 characters {moved(a, b)}; largest change {np.abs(a - b).max():.2f} points")
'''))
json.dump(nb,open(f,'w'),indent=1,ensure_ascii=False); open(f,'a').write('\n')
E
python3 $TMPDIR/patch4.py && git diff --stat; grep -n "_job(job)\|em_sentence(\*" -A2 entries/hubner-2017/llp.py | tail; grep -n "ensure\|indent" tools/entry.py | head -5
export OPENBLAS_NUM_THREADS=1; time timeout 100 executed/hubner-2017/.venv/bin/python - <<'E'
import sys,os,pickle,numpy as np; sys.path.insert(0,'entries/hubner-2017'); import llp
d=pickle.load(open(os.environ['TMPDIR']+'/online4.pkl','rb')); i=d['block']==1; x=d['feat']['v'][i]
for e in ((),(10,3,1e3,29,0,1e-12)):
    a,b=(llp.em_job((x.astype(float)*(1+z),d['stim'][i],d['target'][i],[1,2],True,'character')+e) for z in (0,1e-13)); print(np.abs(a-b).max())
E
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json,ast
for c in json.load(open('entries/hubner-2017/reproduce_hubner_2017.ipynb'))['cells']:
    if c['cell_type']=='code':
        try: ast.parse(''.join(c['source']))
        except SyntaxError as e: print(c['id'],e)
E
sed -n 1,80p docs/agents/author-revise-1.md 2>/dev/null; ls docs/agents; grep -n "verifications" -A40 schemas/*attempt* | head -120; ls -t attempts | head -400 | xargs -I{} grep -l "^verifications" attempts/{} 2>/dev/null | head -2
```

```
entries/hubner-2017/llp.py                      | 134 +++++++++++++++++++-----
 entries/hubner-2017/reproduce_hubner_2017.ipynb | 108 +++++++++++++++++--
 tools/build_site.py                             |  62 ++++++-----
 tools/site_assets/list.js                       |   2 +-
 4 files changed, 244 insertions(+), 62 deletions(-)
538:def sentence_job(job):
539-    return llp_sentence(*job)
540-
--
542:def em_job(job):
543:    return em_sentence(*job)
544-
545-
546:def auc_job(job):
547-    return supervised_auc(job[0].astype(float), job[1])
680:        {"entry": entry["name"], "python": python_of(entry_dir), "results": results}, indent=1) + "\n")
685:                         "sha256": file_hash(output_dir / r["notebook"])} for r in results]}, indent=1) + "\n")
0.030048076923073097
44.25747863247863

[... 4 more lines not kept]
```

```
answer.md
author-again.md
author-answers.md
author-revise-3.md
author-revise.md
author.md
claims-check.md
claims.md
paper-match.md
reconcile.md
recorder.md
verifier-1.md
verifier-2.md
verifier-3.md
400:    "verifications": {
401-      "type": "array",
402-      "items": {
403-        "type": "object",
404-        "additionalProperties": false,
405-        "required": [
[... 37 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/t5.py <<'E'
import os,sys,time,pickle
for v in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS"): os.environ[v]="1"
sys.path.insert(0,'entries/hubner-2017'); import llp
kind,s=sys.argv[1],int(sys.argv[2]); f=os.environ['TMPDIR']+f'/{kind}{s}.pkl'
if not os.path.exists(f):
    t=time.time()
    if kind=='online': d=llp.load_subject(s,llp.record_files(llp.RECORD)[f'subject{s:02d}.zip'])
    elif kind=='authors': d=llp.load_authors(s)
    else: d=llp.load_offline((kind,s))
    pickle.dump(d,open(f,'wb')); print(kind,s,round((time.time()-t)/60,1),flush=True)
E
(for s in 1 2 3 5 6 7 9 10 12 13; do echo online $s; done; for s in 1 2 3 5 6 7 8 9 10 11 12 13; do echo authors $s; done; for s in 1 2 3 4 5; do echo auditory $s; echo visual $s; done) | xargs -P 4 -L 1 executed/hubner-2017/.venv/bin/python $TMPDIR/t5.py 2>&1 | tail -40; date -u; ls $TMPDIR/*.pkl | wc -l; df -h $TMPDIR | tail -1
```

**Agent calls Bash**

```bash
cat docs/agents/author-revise.md | head -60; sed -n 395,560p schemas/attempt.schema.json 2>/dev/null || ls schemas; sed -n '/^verifications/,/^[a-u]/p' attempts/zhuang-2025-01.yaml | head -60
```

```
^^^^^^^^^^
  File "executed/hubner-2017/.venv/lib/python3.13/site-packages/fsspec/implementations/http.py", line 704, in async_fetch_range
    r.raise_for_status()
    ~~~~~~~~~~~~~~~~~~^^
  File "executed/hubner-2017/.venv/lib/python3.13/site-packages/aiohttp/client_reqrep.py", line 842, in raise_for_status
    raise ClientResponseError(
    ...<5 lines>...
    )
aiohttp.client_exceptions.ClientResponseError: 504, message='Gateway Time-out', url='https://zenodo.org/api/records/5831826'
online 5 3.7
online 3 4.0
online 2 5.1
online 6 4.0
online 7 5.2
online 10 4.1
online 9 5.4
online 12 4.6
authors 1 2.5
authors 3 2.7
authors 2 3.2
[... 23 more lines not kept]
```

```
You are the author of the reproduction attempt `{attempt}` (entry `entries/{entry}`) in the reproduction registry, checked out in the current directory. An independent verifier has reviewed it; its round-{round} report is `{report}`. Follow docs/protocol.md, step 6 ("Hand over for verification") and the rules it refers to.

For each point in the report: fix what it found, or say why not. Add any output it asked for. Where it disagrees with an outcome, either change the outcome and say why, or keep it and record the disagreement. In round 2, no outcome may change: if you find one should, keep the verified outcome and write the change under `proposed` on that outcome (the new `outcome`, `blocked_by` if blocked, and a `reason`), with the analysis behind it shown in the notebook. A third verification round reviews proposed changes. Re-run the entry with `python tools/entry.py all entries/{entry}` and make every conclusion match the new numbers. Record the round under `verifications` in the attempt record: for each claim, whether the verifier agreed, the outcome it would give, its reason in its own words (quote or closely paraphrase the report, do not add to it), and what you changed in reply under `response`. In round 2 the verifier also reviews each finding rated `critical`: record what it said under the round's `findings` (the finding's number in the record's `findings`, from 1, whether it agreed, the severity it would give where it differs, and its reason in its own words). Where it did not agree, change the finding's `severity` to the verifier's, or keep it and record why under `response`. Keep the record's findings in their order and add any new one at the end, so that the numbers still point at the same findings. Do not commit or push: the workflow commits your changes.

The paper's full text is under `paper/`: read it to understand the claims. The claims file, which a reader wrote from the paper and a second reader checked, decides what is tested and how: do not 
[... 230 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
p='entries/hubner-2017/llp.py'; t=open(p).read()
a='''    with fsspec.open(f"https://zenodo.org/api/records/{record}") as f:
        return {q["key"]: q["checksum"].split(":")[1] for q in json.load(f)["files"]}
'''
b='''    for i in range(8):
        try:
            with fsspec.open(f"https://zenodo.org/api/records/{record}", skip_instance_cache=True) as f:
                return {q["key"]: q["checksum"].split(":")[1] for q in json.load(f)["files"]}
        except Exception:                                     # the archive times out now and then
            if i == 7:
                raise
            time.sleep(30 + 10 * i)
'''
assert t.count(a)==1; open(p,'w').write(t.replace(a,b))
E
cat > $TMPDIR/dev.py <<'E'
import os,sys,pickle,json,io,contextlib,time,traceback
T=os.environ['TMPDIR']; sys.path.insert(0,'entries/hubner-2017')
import matplotlib; matplotlib.use('Agg'); import llp
def cached():
    g=lambda k,s: pickle.load(open(f'{T}/{k}{s}.pkl','rb'))
    return {s:g('online',s) for s in range(1,14)},{(k,s):g(k,s) for k in ('auditory','visual') for s in range(1,6)},{s:g('authors',s) for s in range(1,14)},{}
if __name__=='__main__':
    llp.load_everything=cached; skip=set(sys.argv[2:]); G={'__name__':'nb'}
    out=open(sys.argv[1],'w')
    for c in json.load(open('entries/hubner-2017/reproduce_hubner_2017.ipynb'))['cells']:
        if c['cell_type']!='code' or c['id'] in skip: continue
        b=io.StringIO(); t=time.time()
        with contextlib.redirect_stdout(b):
            try: exec(''.join(c['source']),G)
            except Exception: traceback.print_exc(file=b); print('FAILED',c['id'],file=sys.stderr)
        out.write(f"\n#### {c['id']} {c['metadata'].get('tags')} {time.time()-t:.0f}s\n{b.getvalue()}"); out.flush()
E
PY=executed/hubner-2017/.venv/bin/python; $PY $TMPDIR/t5.py online 1; time $PY $TMPDIR/dev.py $TMPDIR/dev.txt; grep "####" $TMPDIR/dev.txt | awk '{print $2,$NF}' | tr '\n' ';'; date -u
```

```
online 1 3.2
entries/hubner-2017/llp.py:469: RuntimeWarning: invalid value encountered in divide
  return (z / z.std((0, 2), keepdims=True)).reshape(len(x), -1)
entries/hubner-2017/llp.py:533: RuntimeWarning: divide by zero encountered in divide
  alpha = np.minimum(d / (u ** 2).sum(0), cap)
entries/hubner-2017/llp.py:469: RuntimeWarning: invalid value encountered in divide
  return (z / z.std((0, 2), keepdims=True)).reshape(len(x), -1)
entries/hubner-2017/llp.py:533: RuntimeWarning: divide by zero encountered in divide
  alpha = np.minimum(d / (u ** 2).sum(0), cap)

real	9m38.898s
user	35m42.536s
sys	0m47.214s
1d1024bf 2s;ff9915fa 0s;b1d4adf2 0s;cbf862aa 0s;25329c5f 1s;6817ae17 100s;9ea70dda 0s;94f7ed87 0s;71dd12b1 66s;24521da6 0s;ba07ae3b 0s;09b5e686 0s;1b8d4d4c 10s;988f434d 0s;e8f4a9f0 0s;c824a300 0s;a0c1e002 3s;ff1c8d5b 0s;074f1257 0s;293aa13a 0s;7ea1b47b 0s;af31f803 0s;e10cdde9 28s;29cf2135 0s;c694e65a 0s;eb252e8f 0s;40534ecf 0s;3a7411ee 0s;8ce2c909 6s;ce7abd12 0s;728869b5 263s;a0c1e005 98s;300ae805 0s;70b4fba1 0s;3b9c6583 0s;c08c1353 0s;090f1b88 0s;54dd9127 0s;Sun Dec 27 16:06:49 UTC 2026
```

**Agent calls Bash**

```bash
cat > $TMPDIR/t6.py <<'E'
import os,pickle,numpy as np
T=os.environ['TMPDIR']
for s in range(1,14):
    d=pickle.load(open(f'{T}/online{s}.pkl','rb')); ch=[c for c in d['channels'] if c not in('Fp1','Fp2')]
    x=d['feat']['v'].reshape(189,68,29,6); sd=x.std((1,3)); bad=np.argwhere(sd<.05)
    flat=(np.abs(x).max((3,))<1e-4).sum((0,1))
    print(s,'flat char x channel',len(bad),{ch[j]:sorted(set((bad[bad[:,1]==j,0]//7+1).tolist())) for j in set(bad[:,1])},'flat epochs',{ch[j]:int(n) for j,n in enumerate(flat) if n}, 'lowest sd',sd.min().round(3))
    if len(bad):
        a=pickle.load(open(f'{T}/authors{s}.pkl','rb')); c2=[c for c in a['channels'] if c not in('Fp1','Fp2')]; y=a['feat'].reshape(189,68,29,6).std((1,3))
        print('   authors sd there',{(int(i),ch[j]):float(y[i,c2.index(ch[j])].round(3)) for i,j in bad[:4]})
E
executed/hubner-2017/.venv/bin/python $TMPDIR/t6.py
awk '/#### ff9915fa/,/#### b1d4/' $TMPDIR/dev.txt | tail -8; awk '/#### 71dd12b1/,/#### 24521/' $TMPDIR/dev.txt | tail -12;  awk '/#### a0c1e002/,/#### ff1c8/' $TMPDIR/dev.txt; awk '/#### 074f1257/,/#### 293aa/' $TMPDIR/dev.txt | tail -48; awk '/#### 3a7411ee/,/#### ce7abd/' $TMPDIR/dev.txt
```

**Agent calls Bash**

```bash
awk '/#### 728869b5/,0' $TMPDIR/dev.txt
```

```
1 flat char x channel 1 {'P9': [16]} flat epochs {'P9': 38} lowest sd 0.047
   authors sd there {(105, 'P9'): 0.007000000216066837}
2 flat char x channel 0 {} flat epochs {} lowest sd 3.112
3 flat char x channel 5 {'O1': [4]} flat epochs {'O1': 340} lowest sd 0.0
   authors sd there {(23, 'O1'): 0.0, (24, 'O1'): 0.0, (25, 'O1'): 0.0, (26, 'O1'): 0.0}
4 flat char x channel 0 {} flat epochs {} lowest sd 2.904
5 flat char x channel 0 {} flat epochs {} lowest sd 3.951
6 flat char x channel 0 {} flat epochs {} lowest sd 3.311
7 flat char x channel 0 {} flat epochs {} lowest sd 3.17
8 flat char x channel 0 {} flat epochs {} lowest sd 2.911
9 flat char x channel 0 {} flat epochs {} lowest sd 4.115
10 flat char x channel 0 {} flat epochs {} lowest sd 3.365
11 flat char x channel 0 {} flat epochs {} lowest sd 3.111
12 flat char x channel 0 {} flat epochs {} lowest sd 2.723
13 flat char x channel 0 {} flat epochs {} lowest sd 2.354
363 .eeg files, 0 with the content of another
root mean square of the features, uV: {1: 9.8, 2: 8.7, 3: 8.6, 4: 7.3, 5: 11.2, 6: 11.6, 7: 8.0, 8: 7.0, 9: 8.1, 10: 8.6, 11: 9.1, 12: 7.6, 13: 10.7}
simulation data: {('auditory', 1): ((4860, 378), 810, (-190, 1200)), ('visual', 1): ((4860, 378), 810, (-190, 700))} same shape for T1 to T5: True
channels of the simulation data: 63 ['Fp1', 'Fp2', 'AF7', 'AF3', 'AF4', 'AF8', 'F9', 'F7', 'F5', 'F3', 'F1', 'Fz', 'F2', 'F4', 'F6', 'F8', 'F10', 'FT7', 'FC5', 'FC3', 'FC1', 'FCz', 'FC2', 'FC4', 'FC6', 'FT8', 'T7', 'C5', 'C3', 'C1', 'Cz', 'C2', 'C4', 'C6', 'T8', 'TP7', 'CP5', 'CP3', 'CP1', 'CPz', 'CP2', 'CP4', 'CP6', 'TP8', 'P9', 'P7', 'P5', 'P3', 'P1', 'Pz', 'P2', 'P4', 'P6', 'P8', 'P10', 'PO7', 'PO5', 'POz', 'PO6', 'PO8', 'O1', 'Oz', 'O2'] same in all ten files: True
epochs with more than 75 uV at Fp1 or Fp2 (blinks), %: simulation data {('auditory', 1): 0.0, ('auditory', 2): 0.1, ('auditory', 3): 0.0, ('auditory', 4): 0.1, ('auditory', 5): 0.1, ('visual', 1): 0.0, ('visual', 2): 0.0, ('visual', 3): 0.0, ('vis
[... 120 more lines not kept]
```

```
#### 728869b5 None 263s
4.4 min
LLP plotted range 63.6 to 97.2
EM, first seed plotted range 33.3 to 100.0

#### a0c1e005 None 98s
ties broken by draw order: of 195 curves (39 sentences, five seeds), changed by more than 1 point after 1, 3, 5, 10, 63 characters [0, 0, 0, 0, 0]; largest change 0.12 points
ties left to rounding: of 195 curves (39 sentences, five seeds), changed by more than 1 point after 1, 3, 5, 10, 63 characters [167, 131, 115, 47, 0]; largest change 74.40 points

#### 300ae805 ['claim:fig7a-llp-steady-improvement'] 0s
epochs so far  i    mean after 1, 5, 20, 63 characters [73.1 78.3 85.2 90. ]; lowest value 64.1; sentences at or below 50% at some point 0
epochs so far  ii   mean after 1, 5, 20, 63 characters [70.9 72.9 79.7 86.1]; lowest value 55.9; sentences at or below 50% at some point 0
epochs so far  iii  mean after 1, 5, 20, 63 characters [73.3 78.6 85.7 90.1]; lowest value 63.5; sentences at or below 50% at some point 0
epochs so far  iv   mean after 1, 5, 20, 63 characters [73.1 78.7 85.6 90.4]; lowest value 62.9; sentences at or below 50% at some point 0
epochs so far  v    mean after 1, 5, 20, 63 characters [74.  79.5 86.2 90.7]; lowest value 63.6; sentences at or below 50% at some point 0
epochs so far  dep  mean after 1, 5, 20, 63 characters [74.3 79.5 86.2 90.6]; lowest value 63.9; sentences at or below 50% at some point 0
whole sentence i    mean after 1, 5, 20, 63 characters [58.5 71.7 84.  90. ]; lowest value 45.7; sentences at or below 50% at some point 4
whole sentence ii   mean after 1, 5, 20, 63 characters [54.6 66.4 77.9 86.1]; lowest value 46.4; sentences at or below 50% at some point 7
whole sentence iii  mean after 1, 5, 20, 63 characters [59.9 72.4 84.  90.1]; lowest value 47.6; sentences at or below 50% at some point 2
whole sentence iv   mean after 1, 5, 20, 63 characters [58.6 71.7 84.1 90.4]; lowest value 44.3; sentences at or below 50% at some point 3
[... 53 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/clip.py <<'E'
import sys,os,re,io,zipfile,numpy as np
sys.path.insert(0,'entries/hubner-2017'); import llp
s=int(sys.argv[1]); z=zipfile.ZipFile(io.BytesIO(llp.fetch('5831826',f'subject{s:02d}.zip')))
out=[]
for n in sorted(z.namelist()):
    if not re.search(r'matrixSpeller_Block\d_Run\d+\.vhdr$',n): continue
    h=z.read(n).decode('utf8','replace'); ch=re.findall(r"^Ch\d+=([^,]*),[^,]*,([\d.]+)",h,re.M)
    raw=np.frombuffer(z.read(n[:-5]+'.eeg'),'<i2').reshape(-1,len(ch))
    for j,(c,g) in enumerate(ch):
        if c.startswith(('x_','EOG')): continue
        x=raw[:,j]; same=np.r_[False,np.diff(x)==0]; e=np.flatnonzero(np.diff(np.r_[0,same.astype(int),0])); L=(e[1::2]-e[::2]) if len(e) else np.array([0])
        long=L[L>=100].sum() if len(L) else 0
        if long: 
            k=np.argmax(L); out.append((s,n.split('_')[-2][5:]+'/'+n.split('Run')[-1][:-5],c,'const s',round(long/1000,1),'of',round(len(x)/1000),'value',x[e[2*k]],'range',x.min(),x.max(),'gain',g))
print(s,len(out)); [print(*o) for o in out[:12]]
E
awk '/#### 074f1257/,/p-values/' $TMPDIR/dev.txt | grep -n "authors"
seq 1 13 | xargs -P 4 -I{} executed/hubner-2017/.venv/bin/python $TMPDIR/clip.py {}; date -u
```

```
27:the same tests on the authors' own epochs (a check): {('29', 'paired'): ['S2 non-target', 'S4 target', 'S8 target', 'S9 target'], ('29', 'two_sample'): [], ('31', 'paired'): ['S2 non-target', 'S4 target', 'S8 target'], ('31', 'two_sample'): []}
2 0
3 2
3 1/3 O1 const s 5.5 of 178 value -32767 range -32767 1212 gain 0.1
3 1/4 O1 const s 133.5 of 178 value -32767 range -32767 -8732 gain 0.1
1 22
1 1/5 Fp1 const s 0.1 of 179 value 32767 range -32767 32767 gain 0.1
1 1/5 Fp2 const s 0.1 of 179 value 32767 range -32370 32767 gain 0.1
1 1/5 C3 const s 0.1 of 179 value 32767 range -29549 32767 gain 0.1
1 1/5 P3 const s 0.1 of 179 value 32767 range -32767 32767 gain 0.1
1 1/5 P4 const s 0.1 of 179 value 32767 range -32767 32767 gain 0.1
1 1/5 O1 const s 0.1 of 179 value 32767 range -32767 32767 gain 0.1
1 1/5 O2 const s 0.2 of 179 value 32767 range -11359 32767 gain 0.1
1 1/5 F7 const s 0.1 of 179 value 32767 range -32767 32767 gain 0.1
1 1/5 T7 const s 0.1 of 179 value 32767 range -32767 32767 gain 0.1
1 1/5 P7 const s 0.1 of 179 value 32767 range -32767 32767 gain 0.1
1 1/5 Fz const s 0.1 of 179 value 32767 range -32767 32767 gain 0.1
1 1/5 Pz const s 0.1 of 179 value 32767 range -32767 32767 gain 0.1
6 16
6 1/2 Fp1 const s 0.1 of 179 value 32767 range -32767 32767 gain 0.1
[... 71 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/patch5.py <<'E'
import json
p='entries/hubner-2017/llp.py'; t=open(p).read()
def rep(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a[:70]); t=t.replace(a,b)
rep('''    return (z / z.std((0, 2), keepdims=True)).reshape(len(x), -1)''','''    sd = z.std((0, 2), keepdims=True)
    return (z / np.where(sd > 1e-6, sd, 1)).reshape(len(x), -1)      # O1 of S3 is flat for seven characters: left at zero''')
rep('''def bootstrap_test(''','''def clipped_seconds(raw, labels, shortest=100):
    """{channel: seconds at the limit of the 16-bit range}, stretches of at least 100 ms, of one 1 kHz recording."""
    out = {}
    for j, c in enumerate(labels):
        e = np.flatnonzero(np.diff(np.r_[0, (np.abs(raw[:, j].astype(int)) >= 32767).astype(int), 0]))
        n = e[1::2] - e[::2]
        if (n >= shortest).any():
            out[c] = float(n[n >= shortest].sum() / 1000)
    return out


def bootstrap_test(''')
rep('''online=online, feat={}''','''online=online, clipped={}, feat={}''')
rep('''        x = (raw - raw[0].astype(float))''','''        out["clipped"][stem.split("matrixSpeller_")[-1]] = clipped_seconds(raw, labels)
        x = (raw - raw[0].astype(float))''')
open(p,'w').write(t)
f='entries/hubner-2017/reproduce_hubner_2017.ipynb'; nb=json.load(open(f))
k=next(j for j,c in enumerate(nb['cells']) if c['id']=='cbf862aa')
src='''# the amplifier stops at +-3276.7 uV (the 16-bit limit at 0.1 uV per unit): stretches of at least 100 ms spent there
clip = pd.DataFrame([(s, r, c, n) for s in S for r, q in D[s]["clipped"].items() for c, n in q.items()], columns=["S", "run", "channel", "seconds"])
print("ten longest, seconds in one run"); print(clip.sort_values("seconds", ascending=False).head(10).round(1).to_string(index=False))
print("seconds summed over channels and runs, by subject:", clip.groupby("S").seconds.sum().round(1).to_dict())
kept = [c for c in D[3]["channels"] if c not in ("Fp1", "Fp2")]; o1 = D[3]["feat"][OFFLINE].reshape(-1, 29, 6)[:, kept.index("O1")]
dead = np.abs(o1).max(1) < 1e-4; print("S3, epochs with a flat O1:", int(dead.sum()), "in characters", sorted(set((D[3]["char"][dead] + 1).tolist())))
good = np.ones(189, bool); good[14:28] = False; i, q = D[3]["channels"].index("O1"), (TIMES >= 100) & (TIMES <= 200)
n150 = lambda m: (D[3]["sums"][OFFLINE][m].sum((0, 1)) / D[3]["counts"][m].sum((0, 1))[:, None, None])[0][q, i].min()
print(f"S3, N150 at O1 with all characters {n150(np.ones(189, bool)):.2f} uV, without runs 3 and 4 of block 1 {n150(good):.2f} uV")
'''
nb['cells'].insert(k+1,dict(cell_type='code',execution_count=None,id='a0c1e006',metadata=dict(tags=['finding-clipped-channels']),outputs=[],source=src.splitlines(True)))
json.dump(nb,open(f,'w'),indent=1,ensure_ascii=False); open(f,'a').write('\n')
E
python3 $TMPDIR/patch5.py
cat > $TMPDIR/clip2.py <<'E'
import sys,os,re,io,zipfile,pickle,numpy as np
sys.path.insert(0,'entries/hubner-2017'); import llp
s=int(sys.argv[1]); z=zipfile.ZipFile(io.BytesIO(llp.fetch('5831826',f'subject{s:02d}.zip'))); out={}
for n in sorted(z.namelist()):
    m=re.search(r'matrixSpeller_(Block\d_Run\d+)\.vhdr$',n)
    if not m: continue
    ch=re.findall(r"^Ch\d+=([^,]*),",z.read(n).decode('utf8','replace'),re.M); e=[j for j,c in enumerate(ch) if not c.startswith(('x_','EOG'))]
    out[m[1]]=llp.clipped_seconds(np.frombuffer(z.read(n[:-5]+'.eeg'),'<i2').reshape(-1,len(ch))[:,e],[ch[j] for j in e])
pickle.dump(out,open(os.environ['TMPDIR']+f'/clip{s}.pkl','wb'))
E
for s in 3 4 5 9; do executed/hubner-2017/.venv/bin/python $TMPDIR/clip2.py $s & done; wait
python3 - <<'E'
import os
p=os.environ['TMPDIR']+'/dev.py'; t=open(p).read()
t=t.replace("return {s:g('online',s) for s in range(1,14)}","return {s:dict(g('online',s),clipped=(g('clip',s) if os.path.exists(f'{T}/clip{s}.pkl') else {})) for s in range(1,14)}")
open(p,'w').write(t)
E
time executed/hubner-2017/.venv/bin/python $TMPDIR/dev.py $TMPDIR/dev2.txt 6817ae17 9ea70dda 94f7ed87 71dd12b1 24521da6 ba07ae3b 09b5e686 a0c1e005 af31f803 300ae805
awk '/#### a0c1e006/,/#### 25329/' $TMPDIR/dev2.txt; for c in 70b4fba1 3b9c6583 c08c1353 090f1b88; do awk "/#### $c/{p=1;print;next} /####/{p=0} p" $TMPDIR/dev2.txt | grep -v "^LLP"; done; date -u
```

```
real	5m13.336s
user	19m28.358s
sys	0m32.986s
#### a0c1e006 ['finding-clipped-channels'] 0s
ten longest, seconds in one run
 S         run channel  seconds
 9 Block1_Run7     Fp1    178.0
 9 Block1_Run8     Fp1    177.9
 3 Block1_Run4      O1    133.5
 9 Block1_Run3     Fp1    119.0
 5 Block3_Run2     P10     21.3
 5 Block3_Run2     Fp1     16.1
 5 Block3_Run2      F4     15.1
 5 Block3_Run2      C4     12.2
 5 Block3_Run2     FC6      7.2
 5 Block3_Run2      Fz      6.9
seconds summed over channels and runs, by subject: {3: 139.0, 4: 4.2, 5: 103.3, 9: 563.5}
S3, epochs with a flat O1: 340 in characters [24, 25, 26, 27, 28]
S3, N150 at O1 with all characters -5.15 uV, without runs 3 and 4 of block 1 -5.38 uV

[... 45 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/patch6.py <<'E'
import json
p='entries/hubner-2017/llp.py'; t=open(p).read()
def rep(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a[:70]); t=t.replace(a,b)
rep('O1 of S3 is flat for seven characters','O1 of S3 is flat for five characters')
rep('- EM decoder: Kindermans et al. 2012 (doi:10.1371/journal.pone.0033758), experiment OA-US.','''- EM decoder: Kindermans et al. 2012 (doi:10.1371/journal.pone.0033758), experiment OA-US, with the channel
  normalisation and the bias term of its Methods, Preprocessing (em_sentence says how, and how ties are broken).''')
rep('''  not a reading of the paper''','''  not a reading of the paper''')
open(p,'w').write(t)
f='entries/hubner-2017/reproduce_hubner_2017.ipynb'; nb=json.load(open(f)); C={c['id']:c for c in nb['cells']}
def r(i,a,b):
    s=''.join(C[i]['source']); assert s.count(a)==1,(i,s.count(a),a[:60]); C[i]['source']=s.replace(a,b).splitlines(True)
def w(i,s): C[i]['source']=s.strip().splitlines(True)
r('b55bf241','and its epochs of S6 to check the filter and the timing.','and its epochs of the 13 online subjects to check the filter, the timing and Table 1. These checks decide no claim.')
r('b55bf241','the outcome under i is given wherever it differs.','the outcome under i is given wherever it differs. The N150 and P300 claims are reproduced only under v, so they depend on this choice.')
r('b55bf241','Loading streams 3.9 GB and 3 GB and takes most of the run time.','Loading streams 3.9 GB and 6.3 GB and takes most of the run time.')
s=''.join(C['9e1733ab']['source']); s=s.replace('\n\n### Problems in the data','''

The simulation files hold 63 EEG channels, where the paper states 64, and no EOG channel. Neither the record nor its description.pdf (read while preparing) says which channel is missing or whether the EOG was regressed out, as the paper's Methods state. Blinks are nearly absent from these files: at most 0.3% of epochs exceed 75 uV at Fp1 or Fp2, against 0.5 to 18.4% in the online study, whose data had no such correction. That is consistent with the regression having been done, and does not prove it.

### Problems in the data'''); assert 'nearly absent' in s; C['9e1733ab']['source']=s.splitlines(True)
r('bccd6b09',"at the software marker plus the subject's median delay.","at the software marker plus the subject's median delay. Table 1's values for S6 therefore appear to rest on misaligned epochs, and are not a clean target.\n\nThe amplifier stops at 3276.7 uV. In S3 the channel O1 stays there for 133.5 s of run 4 of block 1, which leaves 340 epochs flat, and in S9 the channel Fp1, which is not used for the features, does so for three runs. The paper used no artefact removal, so nothing is left out here. Without the two runs affected, the N150 of S3 is -5.38 uV in place of -5.15.")
w('2785815c','''**Result: not reproduced.** LLP is better on the visual than on the auditory data for all four matrices, and P1 exceeds 70% on the auditory data (71 to 73%). P2 does not. It reaches 65 to 66% at 4860 epochs, under every reading, seed and variant, and the criterion's partial outcome needs both. On the visual data P1 reaches 98%, but P2 (93 to 94%) and P3 (85 to 92%) stay below the registry's 95%.

The inputs could contribute to the difference: the files hold 63 channels in place of 64, and do not say whether the EOG was regressed out. Blinks are nearly absent from them (Data check), and regressing Fp1 and Fp2 out of the other channels, as a stand-in for the EOG, does not raise P2 or P3. The cause of the shortfall was not found.''')
w('954a08b6','''**Result: reproduced, resting on an assumption about the filter.** With the adopted reading v the mean N150 is -7.31 uV at 155.4 ms (paper -7.98 uV at 158.46 ms), and the non-target minimum is below half the target's. The paper's words leave the filter open, and the outcome depends on it. Under readings i, ii and iv neither mean is within tolerance (not reproduced), and under iii only the latency is (partially reproduced). Reading i is the one the claims file ranks first. The filter fitted to the authors' epochs gives -9.01 uV, outside the tolerance, so reading v is not shown to be the filter behind Table 1.''')
w('b5db4bd5','''**Result: reproduced, resting on an assumption about the filter.** With reading v the mean P300 is 1.87 uV at 396.2 ms (paper 1.91 uV at 402.31 ms). The outcome depends on the filter. Under readings iii and iv only the latency is within tolerance (partially reproduced), and under i and ii neither value is (not reproduced).''')
w('a0c1e003','''The authors' epochs give a mean N150 of -8.75 uV at 153.9 ms, a mean P300 of 1.90 uV at 385.4 ms and a mean AUC of 97.48%, all within the tolerances of the claims. Subject by subject their AUC is closest to Table 1 (0.11 points on average, 0.35 for reading v), but their N150 is not (0.80 uV on average, 0.84 for v). It is larger than Table 1's in 12 of 13 subjects, while reading v gives a smaller one in 12 of 13. So neither the deposited epochs nor reading v is exactly what Table 1 was computed from.

In all 13 subjects the authors' epochs match the fitted filter "dep" best (correlations 0.981 to 0.990) and, among the readings of the paper, v (0.911 to 0.972). Reading i, forward only, gives 0.419 to 0.558. This supports a filter run in both directions with a pass band beyond 8 Hz for the offline analysis, and leaves its exact edges open.''')
w('e2a9d9c7','''**Result: partially reproduced, resting on assumptions about the test and the filter.** The target test of S4 is significant, as in the paper, and so is the target test of S8 (p = 0.0019), with a paired t-test over all 31 channels and reading v. With 29 channels S2 non-target is significant too, which would be not reproduced. A two-sample t-test finds nothing under any reading, its smallest p with 31 channels and reading v being 0.87, so it cannot be the test that gave the paper its one significant result. On the authors' own epochs the paired test finds the same three with 31 channels and S9 target as a fourth with 29, so the filter does not explain the difference from the paper.

The test is also affected by the unequal counts of the two sequences, a property of the paper's method. The mean of fewer epochs is noisier and lies farther from any epoch. With the sequence labels permuted, so that the sequences are homogeneous, the paired test still rejects at 0.05/13 in 1.7% of target and 11.1% of non-target data sets, against a nominal 0.38%. A paired rejection is therefore weak evidence against homogeneity, and the two-sample p-values near 1 are no evidence for it. With this taken into account S8 is no longer significant in any seed, by permutation or with equal counts. S4 target is borderline (permutation p 0.0020 to 0.0040, significant in 3 of 5 seeds, and the same with equal counts). S2 non-target stays significant by permutation but not with equal counts. These checks are not the paper's test and do not decide the outcome.''')
r('754a12ec','S4 is one of the two significant subjects of homogeneity-bootstrap.','S4 is one of the two significant subjects of homogeneity-bootstrap, in the paired tests only, and the one whose target difference comes closest to surviving the correction for unequal counts.')
r('bb43f683','no significant homogeneity test (smallest p 0.13)','no significant homogeneity test (smallest p 0.13 paired and 0.97 two-sample)')
w('56902634','''**Result: not reproduced.** Post hoc 96.8% of the characters are correct with reading v, so the performance is high, but 8 of 13 subjects have at most one error, where the criterion asks for 9 to 11 and defines no partial outcome. S1 has 2 errors and S2 has 3, besides S3, S8 and S11, which are the paper's exceptions. The count is 5 to 8 over the readings, never within tolerance, and the authors' own epochs give 8 as well, with the same five subjects above one error.''')
w('abd2d76a','''## LLP against EM (Figure 7)

Both decoders are re-run on the stored epochs, with the offline filter. EM is the OA-US procedure of Kindermans et al. (2012); its parameters are in `llp.em_sentence`. Five seeds are run, those of the claim fig7a-em-dichotomous, for all claims on EM.

The paper used "the same parameters as described in [22]". The preprocessing of that reference lists "Normalization of each EEG channel to zero mean and unit variance" just before the "Addition of a bias term to the data", and says that "The EEG is processed character by character". The claims file names the bias term and not the normalisation. The adopted configuration has both, each channel normalised over the epochs of each character (assumption). Normalising over all epochs so far, no normalisation, and no bias term are shown as well. None uses later epochs.''')
C['a0c1e004']['source']='''With one or two characters there are fewer epochs than weights. Every start then fits its own labels exactly, all likelihoods are equal, and rounding error would choose among them. Ties are therefore broken by the order in which the starts were drawn (assumption). The next cell changes the input by one part in 10^13 and compares the curves, with and without this rule. Without it the results depend on the machine: up to 10 characters many curves move by more than a point.'''.splitlines(True)
w('e86825d9','''**Result: reproduced, resting on an assumption about the features given to EM.** After 10 characters 25 to 31 of 39 sentences have an EM AUC of 95% or more while 4 to 7 are still below 70%, so both groups are present in 5 of 5 seeds. The same holds when channels are normalised over all epochs so far, and without the bias term. With a bias term and no normalisation both groups are present in only 1 of 5 seeds, because 1 to 5 sentences are below 70%, which would be partially reproduced. Of the filters, i, iii and iv agree, and under ii fewer than a quarter of the sentences reach 95% (partially reproduced). The sentences that stay low in the first seed are those of S8 and S11, so the late starts go with low signal as well as with the initialisation.''')
w('6f656d03','''**Result: reproduced.** After 5 characters all 39 LLP values are between 66.9 and 91.8% (38 inside 65 to 90%), while EM runs from below 50% to 100% in every seed. Only 1 or 2 sentences are below 50% in the adopted configuration. The other configurations and filters agree, with all parts holding in at least 4 of 5 seeds.''')
w('3255f528','''**Result: reproduced.** After 63 characters EM is above LLP in all 39 sentences in the adopted configuration and in 35 or 36 without the bias term. Its mean is 98.2% against 97.5% for the supervised classifier and 90.7% for LLP. EM is slightly above the supervised classifier and does not just approach it, but EM is scored on the epochs it learned from, and the supervised classifier by cross-validation. Without the bias term the mean is within 4.7 points of the supervised one in 3 of 5 seeds.''')
w('25e19288','''**Result: reproduced.** Over characters 1 to 3 the LLP mean is 76.0% against 60 to 66% for EM, and after 63 characters EM leads, 98.2 to 90.7%. In the adopted configuration EM is above LLP for good from character 3 to 5. All seeds, configurations and filters agree on both parts.''')
r('6e46689a','| fig6b-post-hoc | Partially reproduced |','| fig6b-post-hoc | Not reproduced |')
r('6e46689a','| fig7a-em-dichotomous | Reproduced, seed sensitive |','| fig7a-em-dichotomous | Reproduced, assumed features |')
r('6e46689a','The results under the other readings are shown with each claim.','The results under the other readings are shown with each claim. fig3-n150 and fig3-p300 are reproduced under this reading only.')
r('6e46689a','- The EM decoder was written here from Kindermans et al. (2012), with five seeds.','- The EM decoder was written here from Kindermans et al. (2012), with five seeds. Its channel normalisation is taken from that paper, and ties between starts are broken by draw order (assumptions).\n- The simulations use 63 channels, as deposited, and could not repeat or confirm the EOG regression.')
r('6e46689a','- In the authors\' epoched file','- The amplifier reached its limit in several recordings, most of all O1 of S3 (340 flat epochs) and Fp1 of S9.\n- In the authors\' epoched file')
r('6e46689a','and their supervised AUC is that of Table 1.','and the supervised AUC of those epochs is close to that of Table 1.')
r('6e46689a','about 0.5 to 13 Hz.','about 0.5 to 13 Hz, in all 13 subjects.')
s=''.join(C['6e46689a']['source'])+'\n\n**What was found about the method**\n\n- The bootstrapping test rejects homogeneous data more often than its level says, because the two sequences have unequal numbers of epochs.\n- The EM decoder is not determined by its starts in the first characters, as all likelihoods are then equal.'
C['6e46689a']['source']=s.splitlines(True)
json.dump(nb,open(f,'w'),indent=1,ensure_ascii=False); open(f,'a').write('\n')
p='entries/hubner-2017/README.md'; t=open(p).read()
rep('| fig6b-post-hoc | Partially reproduced |','| fig6b-post-hoc | Not reproduced |'); rep('| fig7a-em-dichotomous | Reproduced, seed sensitive |','| fig7a-em-dichotomous | Reproduced, assumed features |')
rep("the recordings; the timing and filter of the authors' own epochs of S6.","the recordings; time spent at the amplifier's limit; the timing and filter of the authors' own epochs, and\ntheir N150, P300 and AUC beside Table 1.")
open(p,'w').write(t)
p='entries/hubner-2017/entry.yaml'; t=open(p).read(); rep('runtime_minutes: 25','runtime_minutes: 45'); rep('Figure 2 use the paper\'s epoched deposit, Zenodo 192684.','Figure 2 use the paper\'s epoched deposit, Zenodo 192684.'); open(p,'w').write(t)
E
python3 $TMPDIR/patch6.py && awk '/#### 71dd12b1/,/#### 24521/' $TMPDIR/dev.txt | grep -A1 variant | head; python3 - <<'E'
# numbers used in the text that no table shows directly
import re
a=[-11.61,-12.31,-5.64,-10.34,-8.25,-11.92,-9.60,-3.62,-15.25,-12.57,-3.22,-4.66,-4.70]; T=[-9.76,-11.11,-5.63,-9.48,-7.59,-12.17,-7.79,-3.57,-13.25,-12.01,-2.93,-4.35,-4.10]; v=[-8.24,-10.06,-5.15,-8.51,-6.93,-13.26,-6.79,-2.86,-12.08,-11.34,-2.61,-3.81,-3.37]
print(sum(x<y for x,y in zip(a,T)),sum(x>y for x,y in zip(v,T)))
E
grep -n -i "rather\|—" entries/hubner-2017/*.ipynb entries/hubner-2017/*.py | cut -c1-120; python tools/entry.py check entries/hubner-2017 2>&1 | tail -15; date -u
```

```
variant no baseline
m                       P1    P2    P3    P4
--
variant without Fp1, Fp2
m                       P1    P2    P3    P4
--
variant Fp1 and Fp2 regressed out of the other channels
m                       P1    P2    P3    P4
12 12
0 error(s)
Sun Dec 27 16:26:16 UTC 2026
```

**Agent**

The checks pass. Now the one full clean run, streaming everything from Zenodo; I expect 40 to 50 minutes.

**Agent calls Bash**

```bash
date -u; python tools/entry.py all entries/hubner-2017 2>&1 | tail -25; date -u
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json,re,os
nb=json.load(open('executed/hubner-2017/reproduce_hubner_2017.ipynb')); T=os.environ['TMPDIR']
def parse(p):
    d={}
    for b in open(p).read().split('\n#### ')[1:]:
        h,_,x=b.partition('\n'); d[h.split()[0]]=x
    return d
dev=parse(T+'/dev.txt'); d2=parse(T+'/dev2.txt'); dev.update({k:v for k,v in d2.items()})
for c in nb['cells']:
    if c['cell_type']!='code': continue
    o=''.join(''.join(x.get('text',[])) for x in c['outputs'] if x.get('name')=='stdout'); err=[x for x in c['outputs'] if x['output_type']=='error' or x.get('name')=='stderr']
    a=[l for l in o.splitlines() if l.strip()]; b=[l for l in dev.get(c['id'],'').splitlines() if l.strip()]
    diff=[l for l in a if l not in b]
    print(c['id'],len(a),'lines, new/different',len(diff),'ERR '+str(err)[:300] if err else '')
    for l in diff[:6]: print('     ',l[:230])
E
ls -la executed/hubner-2017; cat executed/hubner-2017/result.json
```

```
Sun Dec 27 16:26:23 UTC 2026
Installed kernelspec registry-hubner-2017 in executed/hubner-2017/.venv/share/jupyter/kernels/registry-hubner-2017
0 error(s)
pass  reproduce_hubner_2017.ipynb  (2942 s)
Sun Dec 27 17:15:42 UTC 2026
```

```
1d1024bf 7 lines, new/different 1 
      loaded in 39.2 min
ff9915fa 37 lines, new/different 13 
         subject01.zip 24ab766073e777484dc74592e83b7396
         subject02.zip 2d7ba94cfb8ffb81d499a15fe3c12afd
         subject03.zip a3402104af491c4e54ae9fe210cb3a5e
         subject04.zip 6490cb0441a7cc272912940828ec306f
         subject05.zip 4ab9046c13afe8f721361ec8ccef073a
         subject06.zip 17739017a793b790186d7abc0a2c24c4
b1d4adf2 11 lines, new/different 0 
cbf862aa 13 lines, new/different 0 
a0c1e006 15 lines, new/different 3 
       1 Block2_Run7      P9     24.3
       1 Block1_Run5     FC6     11.1
      seconds summed over channels and runs, by subject: {1: 45.7, 3: 139.0, 4: 4.2, 5: 103.3, 6: 2.0, 7: 1.3, 8: 2.0, 9: 563.5, 11: 0.3}
25329c5f 9 lines, new/different 0 
6817ae17 1 lines, new/different 0 
9ea70dda 78 lines, new/different 0 
94f7ed87 1 lines, new/different 0 
71dd12b1 53 lines, new/different 0 
[... 49 more lines not kept]
```

**Agent**

The clean run passed in 49 minutes, and every claim number is identical to the scratch run, EM included, so the results now repeat exactly. Now the attempt record.

**Agent calls Bash**

```bash
cat > $TMPDIR/rec.py <<'E'
import yaml,re
p='attempts/hubner-2017-01.yaml'; src=open(p).read(); R=yaml.safe_load(src)
O={o['claim']:o for o in R['outcomes']}
def rep(c,k,a,b):
    if k=='deviations':
        n=[i for i,d in enumerate(O[c][k]) if a in d]; assert len(n)==1,(c,a,n); O[c][k][n[0]]=O[c][k][n[0]].replace(a,b)
    else:
        assert O[c][k].count(a)==1,(c,k,a); O[c][k]=O[c][k].replace(a,b)
R['inputs'][0]['what']="The offline auditory and visual epochs of 5 subjects used for the simulations of Figure 2 (offline_auditory.zip, offline_visual.zip), and the authors' own epochs of the 13 subjects of the online study (online_study_1-7.zip, online_study_8-13.zip), used to check the filter, the timing and Table 1. S1.mat was also used while preparing, to fit the \"dep\" filter, and description.pdf was read. This is a dataset the authors deposited for this paper."
R['inputs'][1]['what']='The EM decoder (preprocessing, model, updates, initialisation, experiment OA-US), from the Methods of Kindermans et al. 2012, reference 22 of the paper.'
sim="The files hold 63 EEG channels, where the Methods state 64."
for c in O:
    if c.startswith('fig2-'):
        rep(c,'deviations',sim,"The files hold 63 EEG channels, where the Methods state 64, and no EOG channel. They do not say whether the EOG was regressed out (Methods, Artificial data sets). At most 0.3% of their epochs exceed 75 uV at Fp1 or Fp2, against 0.5 to 18.4% in the online study, which is consistent with the regression having been done.")
rep('fig2-visual-better-than-auditory','notes','P2 93.4 to 93.8%','P2 93.4 to 93.9%')
rep('fig2-visual-better-than-auditory','notes','Leaving out the baseline correction or Fp1 and Fp2 changes nothing. The cause of the lower P2 values was not found.',"Leaving out the baseline correction or Fp1 and Fp2 changes little, and regressing Fp1 and Fp2 out of the other channels does not raise P2 (65.0 to 65.3% and 93.2 to 93.5%). The missing channel and the undocumented EOG regression could contribute. The cause of the lower P2 values was not found.")
O['fig3-n150']['notes']+=" The outcome depends on this choice. The filter fitted to the authors' epochs gives -9.01 uV, outside the tolerance, and the authors' epochs themselves -8.75 uV at 153.9 ms, inside it, so reading v is not shown to be the filter behind Table 1."
O['fig3-p300']['notes']+=" The outcome depends on this choice. The authors' own epochs give 1.90 uV at 385.4 ms."
rep('table1-supervised-auc','notes',"The authors' own epochs of S6 give","The authors' own epochs of all subjects give a mean of 97.48% and differ from Table 1 by 0.11 points per subject on average. Those of S6 give")
O['homogeneity-bootstrap']['notes']+=" On the authors' own epochs the paired test finds S2 non-target, S4 target and S8 target with 31 channels, and S9 target as well with 29. The unequal epoch counts bias the test. With permuted sequence labels it rejects at 0.05/13 in 1.7% of target and 11.1% of non-target data sets (nominal 0.38%). Allowing for this, S8 target is not significant in any of five seeds, by permutation (p 0.013 to 0.019) or with equal counts, and S4 target is in 3 of 5 (permutation p 0.0020 to 0.0040). S2 non-target stays significant by permutation and not with equal counts. The paired rejections and the two-sample p-values near 1 are therefore weak evidence for or against homogeneity. These checks do not decide the outcome."
rep('s11-low-snr','notes','(smallest p 0.13 over channels and classes)','(smallest p over channels and classes 0.13 paired and 0.97 two-sample)')
rep('s4-performs-well-despite-violation','notes','and so is S8 target.','and so is S8 target, both in the paired tests only.')
o=O['fig6b-post-hoc']; o['outcome']='not_reproduced'
rep('fig6b-post-hoc','notes','so the high post hoc performance is there and the count of subjects is lower.',"so the high post hoc performance is there and the count of subjects is lower. The authors' own epochs also give 8, with the same five subjects above one error. The paper's exceptions are S3, S8 and S11.")
o['deviations']=[d for d in o['deviations'] if 'no rule for a partial' not in d]
feat='EM was written from Kindermans et al. 2012 (OA-US), as the paper used "the same parameters as described in [22]" (Comparing LLP to another unsupervised algorithm, paragraph 2). The adopted features have a bias term and each channel normalised over the epochs of each character (assumption). That paper\'s Preprocessing lists "Normalization of each EEG channel to zero mean and unit variance" and "Addition of a bias term to the data", and says "The EEG is processed character by character". The claims file names only the bias term. Normalising over all epochs so far, no normalisation, and no bias term were run with reading v.'
tie='With one or two characters all starts of EM fit exactly and their likelihoods are equal. Ties are broken by the order in which the starts were drawn (assumption), as rounding error would decide otherwise and the result would depend on the machine.'
for c in ('fig7a-em-dichotomous','fig7b-after-five-characters','fig7a-em-beats-llp-at-end','fig7a-llp-and-em-lead-at-different-times'):
    d=O[c]['deviations']; i=[k for k,x in enumerate(d) if x.startswith('EM was written')]; assert len(i)==1; d[i[0]]=feat; d.insert(i[0]+1,tie)
o=O['fig7a-em-dichotomous']; o.pop('seed_sensitive'); 
o['notes']="After 10 characters, reading v, 25 to 31 sentences are at 95% or more and 4, 6, 7, 5 and 4 below 70% under the five seeds, so both groups are present in 5 of 5. They are also in 5 of 5 with channels normalised over all epochs so far, and without a bias term. With a bias term and no normalisation they are in 1 of 5 (1 to 5 sentences below 70%), which would be partially reproduced. The filter readings i, iii and iv give the same outcome, and ii is partially reproduced (1 to 3 sentences at 95% or more). With the first seed the sentences below 70% are of S8 and S11, the subjects with the lowest supervised AUC. Question for the authors. Were the features given to EM normalised per channel, and over which data?"
rep('fig7a-em-dichotomous','deviations',' All readings give the same outcome.','')
items=list(o.items()); o.clear()
for k,v in items:
    if k=='notes': o['assumed']=True
    o[k]=v
O['fig7b-after-five-characters']['notes']="LLP 66.9 to 91.8%, 38 of 39 within 65 to 90%. EM from 39.6 to 49.5% up to 100% over the five seeds, with 1 or 2 sentences below 50% and 19 to 27 at 95% or more; all parts hold in 5 of 5 seeds. They hold in 4 or 5 of 5 for the other configurations and filters."
O['fig7a-em-beats-llp-at-end']['notes']="EM is above LLP in 39 of 39 sentences under all five seeds. Means EM 98.15, LLP 90.72, supervised 97.51%. EM is slightly above the supervised classifier, but it is scored on the epochs it learned from. Without the bias term EM is above LLP in 35 or 36 and its mean is 91.9 to 94.6%, within 4.7 points in 3 of 5 seeds. All filter readings agree."
O['fig7a-llp-and-em-lead-at-different-times']['notes']="Over characters 1 to 3 LLP 76.0% and EM 59.8 to 65.7% over the seeds; after 63 characters LLP 90.7% and EM 98.2%. EM leads for good from character 3 to 5. All seeds, configurations and filters agree."
F=R['findings']
i=[k for k,f in enumerate(F) if f['kind']=='paper_inconsistency']; assert len(i)==1
F[i[0]]['statement']="The authors' epochs of the 13 subjects in Zenodo 192684 are not filtered as the Methods state (0.5 to 8 Hz). They match a zero phase band-pass of about 0.5 to 13 Hz (correlation 0.981 to 0.990), better than any reading of the Methods (at most 0.972). Their AUC is close to Table 1 (0.11 points per subject), but their N150 is larger than Table 1's in 12 of 13 subjects (mean -8.75 against -7.98 uV). Which filter is behind Table 1 and Figures 3 to 5?"
F[i[0]]['output']='finding-authors-filter'
nbk='reproduce_hubner_2017.ipynb'
F+= [dict(kind='other',about='data',severity='minor',statement="Several recordings reach the amplifier's limit of 3276.7 uV, which the record does not mention. The channel O1 of S3 stays there for 133.5 s of run 4 of block 1, so 340 epochs hold no signal at the channel the N150 is measured on, and Fp1 of S9 stays there in runs 3, 7 and 8 of block 1. The constant values show it.",notebook=nbk,output='finding-clipped-channels'),
 dict(kind='other',about='paper',statement="The bootstrapping test compares the distances to two means computed from unequal numbers of epochs (2268 and 756 for targets, 3780 and 6048 for non-targets). A paired t-test then rejects at 0.05/13 in 1.7% of target and 11.1% of non-target data sets whose sequence labels were permuted, against a nominal 0.38%.",notebook=nbk,output='claim:homogeneity-bootstrap'),
 dict(kind='methods_unavailable',statement="Were the features given to the EM decoder in Figure 7 normalised per channel, as in the preprocessing of reference 22, and over which data? The dichotomy after 10 characters is present in 5 of 5 seeds with the normalisation and in 1 of 5 without it. How were ties between starts broken in the first characters, when all fit exactly?"),
 dict(kind='metadata_insufficient',about='paper',statement="The simulation files of Zenodo 192684 hold 63 EEG channels, where the paper states 64, and neither the record nor its description.pdf says which channel is missing or whether the EOG was regressed out. The problem is in record 192684, not in the dataset tested here.",notebook=nbk,output='sanity')]
F[-1]['kind']='other'
no='No change of outcome.'
V=[('fig2-llp-above-chance',1,'reproduced','The lowest subject-averaged AUC over all matrices, sizes, readings and seeds is 51.85% auditory and 58.8% visual (cell 11). It is above 50% everywhere, but only barely for P4 on auditory data.',no+' The deviations now say what the simulation files leave open (channels and EOG).'),
('fig2-visual-better-than-auditory',1,'not_reproduced','At 4860 epochs, auditory P2 is about 65.5%, not above 70%. Visual P2 is about 93.7% and P3 is 85 to 92%, not at least 95% (cell 14). Partial needs auditory P1 and P2 both above 70%, and this fails in every reading and seed. Visual is higher than auditory for all four matrices. Problem 4, the features have 63 channels where the paper says 64, and the notebook never says whether EOG was already regressed out; either could contribute to the shortfall for P2 and P3.',no+' The data check now prints the channel list and the share of epochs with blinks (at most 0.3%, against 0.5 to 18.4% online). description.pdf was read and says neither which channel is missing nor whether the EOG was regressed out. A variant with Fp1 and Fp2 regressed out does not raise P2 or P3. The conclusion states the open inputs.'),
('fig2-naf-ranking',1,'reproduced','The NAFs are 21.78, 38.30, 55.85 and 375.25, which I recomputed. The order holds at 8 of 8 points in both paradigms, all readings and all seeds (cell 16).',no),
('fig2-llp-needs-more-data',1,'reproduced','Supervised exceeds LLP everywhere (smallest gap 1.03 points) and every curve rises (cell 18).',no),
('fig2-two-sequences-beat-three',1,'reproduced','P2 minus P3 is 1.0 to 3.8 points auditory and 2.9 to 9.7 visual, and P2 has the lower NAF (cell 20).',no),
('fig3-n150',1,'reproduced','Depends on the filter. Reading v gives -7.31 uV and 155.4 ms, with the non-target minimum below half (cell 24). Reading iii is partial. Readings i, ii and iv miss both means. Problem 1, the best match to the deposit is "dep" (0.988), and it gives an N150 of -9.01 uV, outside tolerance, so v is not shown to be the filter behind Table 1. The conclusion should state this dependence.',no+' The conclusion and notes state the dependence. N150, P300 and AUC computed from the authors\' epochs of all 13 subjects are now shown beside Table 1. They are within tolerance (N150 -8.75 uV), their AUC nearly equals Table 1 and their N150 does not, so which filter produced Table 1 is still open and is asked of the authors. Reading v is kept, as among the readings of the paper it matches the authors\' epochs best in all 13 subjects.'),
('fig3-p300',1,'reproduced','Depends on the filter. Reading v gives 1.87 uV and 396.2 ms (cell 26). Readings iii and iv are partial. Readings i and ii fail both.',no+' The conclusion states the dependence, and the values from the authors\' epochs are shown (1.90 uV, 385.4 ms).'),
('table1-supervised-auc',1,'reproduced','The mean is 97.75% under v. All readings give 94.2 to 97.75%, within 4.75 of 97.5 (cell 28). Problem 7, Table 1\'s S6 row is not a clean target.',no+' The data check says that Table 1 appears to rest on misaligned epochs for S6. The AUC from the authors\' epochs is shown for all subjects.'),
('homogeneity-bootstrap',1,'partially_reproduced','Under v, the paired test on 31 channels finds S4 and S8 targets, and the two-sample tests find none; both are partial. The paired test on 29 channels finds three, which fails (cell 33). No combination gives S4 alone. Problem 3, the test is biased by unequal counts; a count of paired rejections, or the two-sample p-values near 1, should not be read as clean evidence for or against homogeneity.',no+' Both checks asked for were added, a permutation of the sequence labels and a test with equal counts. The bias is confirmed, at 1.7% (targets) and 11.1% (non-targets) false rejections, smaller for targets than the 67% of the verifier\'s synthetic data. S8 does not survive either check and S4 is borderline. The conclusion says so, and a finding about the test was added.'),
('fig4-s11-sequences-similar',1,'reproduced','The four S11 correlations are 0.931 to 0.980 under v (cell 35). Only reading ii falls below 0.9.',no),
('fig5ab-reconstructed-means',1,'reproduced','S6 under v gives 0.936 for targets and 0.979 for non-targets (cell 38). Reading iv is partial (target 0.874) and reading ii fails.',no),
('fig5c-mean-convergence',1,'reproduced','Sentence 2 only. Under v, sentence 2 has distance rho of -0.96 or -1.00, and O1/O2 goes from -22.6 to -9.0 uV (cell 40). The criterion accepts one reading. In sentences 1 and 3 the negativity does not weaken.',no+' The conclusion and notes already say that the second part holds in one sentence of three.'),
('fig6a-online-accuracy',1,'reproduced','83.9% under (iv, b), and 78.8 to 85.2% over all readings, against 84.5 +/- 8.45. Chance is 3.1%, against the paper\'s 3% (cell 44).',no),
('fig6a-accuracy-after-ramp-up',1,'reproduced','90.2% from character 8 on, against 33.0% for characters 1 to 7 (cell 46).',no),
('fig6a-all-but-s11',1,'reproduced','S11 is at 29.6% and the next lowest is S8 at 73.0%; both are fully recorded online (cell 48).',no),
('s11-low-snr',1,'reproduced','S11 has the lowest AUC (89.21%), the smallest N150 difference (0.30 uV, next 2.81), and no significant homogeneity test (cells 33, 52). Problem 8, "Smallest p of S11, any combination" takes only the paired tests.',no+' The cell now prints the smallest p of the paired and of the two-sample tests.'),
('s4-performs-well-despite-violation',1,'reproduced',"S4 is at 92.1% against a mean of 83.9%, with 0 post hoc errors (cell 50). S4's online selections are entirely recomputed. S4 is significant only in the paired tests, and not alone.",no+' The conclusion and notes now say that S4 is significant in the paired tests only.'),
('fig6b-post-hoc',0,'not_reproduced','8 subjects have at most one error, outside 10 +/- 1. Readings i and ii give 6 and 5; iii, iv and v give 8 (cell 54). The criterion defines no partial outcome. Overall accuracy is high (96.8%).','Outcome changed from partially_reproduced to not_reproduced, as the criterion has only a tolerance. The notebook now names the subjects above one error beside the paper\'s, and shows that the authors\' own epochs give 8 too. The claims file has no per-subject error counts of Figure 6B, so those are not shown.'),
('fig6b-resolves-online-errors',1,'reproduced','73 to 83% of online errors are right post hoc under the adopted online reading, and at least 62% under any reading (cell 56).',no),
('fig7a-llp-steady-improvement',1,'reproduced','The mean goes 74.0, 79.5, 86.2, 90.7% at 1, 5, 20 and 63 characters, with a minimum of 63.6% (cell 60). The whole-sentence reading also passes under v, narrowly (minimum 50.1%).',no),
('fig7a-em-dichotomous',0,'partially_reproduced',"Depends on reading. With v and bias, the claims file's best-supported EM reading, both groups are present in only 1 of 5 seeds, because 3 sentences rather than 4 are below 70% (cell 62). No bias, or bias with scaled features, gives 5 of 5. Problem 2, the normalisation of each channel in Kindermans et al. 2012 is arguably part of \"the same parameters as described in [22]\"; the notebook's version uses future epochs, does not centre, and works per feature rather than per channel.",'The outcome stays reproduced, on a new basis. EM was run again with the normalisation of reference 22, per channel to zero mean and unit variance, over the epochs of each character as that paper describes, and over all epochs so far. Both give 5 of 5 seeds, and the first is adopted as an assumption. With a bias term and no normalisation it is still 1 of 5, and the conclusion says that this would be partially reproduced. The record had said 4 of 5 for that configuration where the executed notebook gave 1 of 5. The cause was found. In the first characters all likelihoods are equal and rounding error chose the start. Ties are now broken by draw order, and a new cell shows that the curves no longer change with rounding.'),
('fig7b-after-five-characters',1,'reproduced','LLP spans 66.9 to 91.8%, inside 58.5 to 99, with 38 of 39 inside 65 to 90. All EM parts hold in 5 of 5 seeds with v and bias (cell 64).',no+' Run again with the normalised features and the tie rule, all parts hold in 5 of 5 seeds.'),
('fig7a-em-beats-llp-at-end',1,'reproduced','EM is above LLP in 39 of 39 sentences. Mean EM is 98.4% against 97.5% supervised (cell 66). EM slightly exceeds supervised rather than "almost reaching" it, but it is scored on its training data.',no+' The mean of EM is now 98.15%, and the conclusion says that EM is slightly above the supervised classifier and is scored on its training data.'),
('fig7a-llp-and-em-lead-at-different-times',1,'reproduced','Characters 1 to 3: LLP 76.0%, EM 56 to 59%. After 63: LLP 90.7%, EM 98.4% (cell 68).',no+' With the normalised features EM is at 60 to 66% over characters 1 to 3 and 98.2% after 63.'),
('optical-markers-improve-auc',1,'partially_reproduced','The gain under v is 0.225 points (0.231% relative), positive but outside 0.5 +/- 0.05 (cell 30). No filter reading falls within tolerance.',no)]
assert sorted(v[0] for v in V)==sorted(O)
R['verifications']=[dict(date='2026-12-27',kind='agent',by='Independent agent (round 1; separate context, did not write the notebook)',reviewed='The handover of the first run, the executed notebook with the conclusions and the summary removed, the helper module and the claims file, with the paper under paper/. The verifier also tested the helper functions on synthetic inputs and read the full text of Kindermans et al. 2012. Cell numbers are those of the handover.',results=[dict(claim=c,agrees=bool(a),outcome=o,reason=q,response=z) for c,a,o,q,z in V])]
class D(yaml.SafeDumper): 
    def increase_indent(self,flow=False,indentless=False): return super().increase_indent(flow,True)
    def ignore_aliases(self,d): return True
open(p,'w').write(yaml.dump(R,Dumper=D,sort_keys=False,allow_unicode=True,width=100))
E
python3 $TMPDIR/rec.py && git diff --stat attempts; python tools/entry.py check entries/hubner-2017; for t in tools/check_attempts.py tools/validate.py; do ls $t 2>/dev/null; done; ls tools | head -60; grep -n "P2': 93.9\|P2': 93" executed/hubner-2017/reproduce_hubner_2017.ipynb | grep -o "'P2': 93.[0-9]" | sort | uniq -c
```

**Agent calls Bash**

```bash
git diff attempts | head -150; git diff --stat; git status --short | head -30; cat papers/datasets/hubner-2017.yaml
```

Result: not kept, because it reads the paper's text.

```
diff --git a/attempts/hubner-2017-01.yaml b/attempts/hubner-2017-01.yaml
index 33d8b15a..db8fb4dc 100644
--- a/attempts/hubner-2017-01.yaml
+++ b/attempts/hubner-2017-01.yaml
@@ -1,507 +1,856 @@
 schema_version: 3
 id: hubner-2017-01
 datasets:
-- archive: zenodo
-  id: '5831826'
-  version: '5831826'
-  doi: 10.5281/zenodo.5831826
-  relation: primary
+-
+archive: zenodo
+id: '5831826'
+version: '5831826'
+doi: 10.5281/zenodo.5831826
+relation: primary
 paper: doi:10.1371/journal.pone.0175856
[... 165 more lines not kept]
```

**Agent**

My custom YAML indentation broke the file. The record had no changes before this session, so I'll rebuild it from HEAD with the standard dumper, and drop "rather" from the paraphrased reasons.

**Agent calls Bash**

```bash
git show HEAD:attempts/hubner-2017-01.yaml > $TMPDIR/orig.yaml && cp $TMPDIR/orig.yaml attempts/hubner-2017-01.yaml
python3 - <<'E'
import os
p=os.environ['TMPDIR']+'/rec.py'; t=open(p).read()
a=t.index('class D('); t=t[:a]+"open(p,'w').write(yaml.safe_dump(R,sort_keys=False,allow_unicode=True,width=100))\n"
for x,y in (('because 3 sentences rather than 4 are','because 3 sentences, not 4, are'),('exceeds supervised rather than "almost reaching" it, but','exceeds supervised and does not just "almost reach" it, but'),('works per feature rather than per channel','works per feature and not per channel')):
    assert t.count(x)==1; t=t.replace(x,y)
open(p,'w').write(t)
E
python3 $TMPDIR/rec.py; python tools/entry.py check entries/hubner-2017; git diff --stat attempts; git diff attempts | grep '^-' | head -60; grep -n -i "rather\|—" attempts/hubner-2017-01.yaml entries/hubner-2017/README.md; python3 -c "
import yaml,collections;r=yaml.safe_load(open('attempts/hubner-2017-01.yaml'));print(collections.Counter(o['outcome'] for o in r['outcomes']),len(r['findings']),[ (f['kind'],f.get('about'),f.get('severity')) for f in r['findings']])"
```

```
0 error(s)
 attempts/hubner-2017-01.yaml | 408 +++++++++++++++++++++++++++++++++++++------
 1 file changed, 350 insertions(+), 58 deletions(-)
--- a/attempts/hubner-2017-01.yaml
-- what: The offline auditory and visual epochs of 5 subjects used for the simulations of Figure 2
-    (offline_auditory.zip, offline_visual.zip), and the authors' own epochs of S6 of the online study
-    (S6.mat in online_study_1-7.zip), used to check the filter and the timing. S1.mat of the same zip
-    was used while preparing, to fit the "dep" filter. This is a dataset the authors deposited for
-    this paper.
-- what: The EM decoder (model, updates, initialisation, experiment OA-US), from the Methods of
-    Kindermans et al. 2012, reference 22 of the paper.
-    choices. The files hold 63 EEG channels, where the Methods state 64.
-    to 93.8% and P3 85.4 to 91.7%, below the registry's 95% for P2 and P3. Leaving out the baseline correction
-    or Fp1 and Fp2 changes nothing. The cause of the lower P2 values was not found.
-    choices. The files hold 63 EEG channels, where the Methods state 64.
-    choices. The files hold 63 EEG channels, where the Methods state 64.
-    choices. The files hold 63 EEG channels, where the Methods state 64.
-    choices. The files hold 63 EEG channels, where the Methods state 64.
-    in both directions?
-    filtered in both directions?
[... 43 more lines not kept]
```

**Agent**

The record validates: 21 reproduced, 2 partially, 2 not reproduced, none blocked. Last, I'm confirming that the executed copy matches the final entry and clearing my scratch files.

**Agent calls Bash**

```bash
python tools/entry.py all entries/hubner-2017 2>&1 | tail -4; python tools/claims_check.py --help 2>&1 | head -3; git diff --quiet HEAD -- claims questions && echo "claims, questions unchanged"; ls tests | head -20; cd $TMPDIR && rm -f online*.pkl authors*.pkl auditory*.pkl visual*.pkl clip*.pkl em_*.pkl clip.py clip2.py dev.py dev*.txt t?.py patch?.py pdf.py show.py cmp.py rec.py orig.yaml && rm -rf dl pyp; date -u
```

```
0 error(s)
pass  reproduce_hubner_2017.ipynb  (2942 s, reused)
reused the executed copies of 2026-12-27 17:15 UTC: nothing the run reads has changed since (hash 82ec9794cc1b). Nothing was executed and no environment was built; --fresh runs it again.
Check a claims file against the full text of its paper.

    python tools/claims_check.py claims/<dandiset>/<doi>.yaml paper/<text>.txt [more texts ...]
claims, questions unchanged
conftest.py
test_build_site.py
test_build_targets.py
test_intake.py
test_notify.py
test_protocol_pin.py
test_publish_site.py
test_readme_row.py
test_replicates.py
test_reuse_targets.py
test_run_requests.py
test_runner.py
Sun Dec 27 17:17:37 UTC 2026
[... 1 more lines not kept]
```

**Agent**

Round 1 is answered. The entry passes `entry.py all` (49 minutes, clean environment), and all 25 claims are still tested: 21 reproduced, 2 partially reproduced and 2 not reproduced. Nothing is committed.

## Outcomes
The verifier disagreed on two claims:

- **`fig6b-post-hoc`: changed from partially to not reproduced.** The criterion defines no partial outcome. The authors' own epochs also give 8 subjects with at most one error, not 10.
- **`fig7a-em-dichotomous`: stays reproduced, now resting on an assumption.** The verifier gave partial.
  - Reference 22 normalises each channel, character by character. With that added, both groups appear in 5 of 5 seeds.
  - With a bias term but no normalisation they appear in 1 of 5, and the conclusion says so.

## An error the verifier did not report
My record said 4 of 5 seeds for that EM claim, but the executed notebook showed 1 of 5. In the first characters every EM start fits perfectly, so rounding error picked the winner and results varied by machine. Ties are now broken by draw order, and a new cell shows the curves no longer move with rounding.

## Added or corrected
- **Filter:** the N150 and P300 conclusions now say they hold only under the adopted filter. N150, P300 and AUC from the authors' epochs of all 13 subjects are shown beside Table 1. AUC matches closely but N150 does not, so the filter behind Table 1 is still unknown.
- **Homogeneity test:** the bias from unequal epoch counts is confirmed. On homogeneous data the test rejects 1.7% of target and 11.1% of non-target sets, against a nominal 0.38%. Allowing for this, S8 is no longer significant and S4 is borderline.
- **Figure 2 inputs:** the channel list, a blink check and a new variant are shown. The shortfall for P2 and P3 remains unexplained.
- **S11:** the printed p-values now cover both forms of the test.
- **Findings:** four new ones. One is about this dataset: the amplifier saturated in several recordings, leaving 340 flat epochs at O1 in S3. I also rewrote the existing finding on the authors' filter to cover all 13 subjects.

## Not done
- **EOG and missing channel:** the deposit's `description.pdf` says neither whether EOG was regressed out nor which channel is missing. The near absence of blinks is only consistent with regression.
- **Figure 6B error counts per subject:** not shown, because the claims file does not give them.
- **Reader questions:** none added. The missing normalisation is an omission in the claims file, not a misreading.

The paper should also be listed on Zenodo 192684; `papers/datasets/hubner-2017.yaml` names only 5831826.

## End of run

49 turns, 128 minutes, $3.95 at API prices, result: success.
