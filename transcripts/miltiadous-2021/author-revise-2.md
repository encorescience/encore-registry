# miltiadous-2021 · author-revise-2 · run 52019800678

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/miltiadous-2021/verifier-2-report.md; ls -la entries/miltiadous-2021 transcripts/miltiadous-2021 paper questions | head -80
```

**Agent calls Bash**

```bash
wc docs/protocol.md; cat docs/protocol.md
```

**Agent calls Bash**

```bash
cd entries/miltiadous-2021; git ls-files; cat *.yaml
```

```
<persisted-output>
Output too large (48.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e9b07d54-fd59-4bdd-8be0-c23495c8e684/tool-results/bsoeu8gl5.txt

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
Sat Dec 26 22:52:10 UTC 2026
## 1. Outcomes

`docs/protocol.md` was again not among my files. Where readings disagree, I rely on the author's quotation of the rule (Author, step 1.6): the best-supported reading may be adopted as a stated assumption.

| Claim | Stated outcome | Agree? | Assumption |
|---|---|---|---|
| table1-cohort | blocked | Yes | None |
| epoch-length-5s | partially_reproduced | Yes | e1 is stated and reasonable. **m1 should be marked too, see below.** |
| lopo-adcn-decision-trees | reproduced | Yes (76.0) | None needed |
| lopo-ftdcn-random-forests | not_reproduced | Yes (77.7) | None needed |
| lopo-adcn-ranking | partially_reproduced | Yes | a2 stated, reasonable |
| lopo-ftdcn-ranking | partially_reproduced | Yes | a2 and m1 stated. m1 is admitted to be arbitrary. |
| lopo-adftd-low-accuracy | partially_reproduced | Yes | None needed |
| lopo-adftd-ftd-called-ad | partially_reproduced | Yes | a2 stated, reasonable |
| table4-adcn-decision-trees | reproduced | Yes, given the quoted rule | e1 stated. e3, closest to the text, also passes. |
| table4-ftdcn-random-forests | not_reproduced | Yes, given the quoted rule | a2, m1, e1 and w1 stated, but m1 has no reason here. m2, e2, e3, w2, w3 and the cleaned files each give partial. |
| table4-other-pairs | partially_reproduced | Yes | None needed |
| kfold-mostly-above-90 | partially_reproduced | Yes (31 of 54 printed) | e1 is valid (25 of 54 with e2 or e3). **The stated effect of a2 is not supported, see section 2.** |
| table2-kfold-accuracies | partially_reproduced | Yes | a2 and m1 stated. The AD/CN margin is 0.93 against 1. |
[... 161 more lines not kept]
```

```
README.md
ahepa.py
cleaned_miltiadous_2021.ipynb
entry.yaml
epoch_length_miltiadous_2021.ipynb
pairs_miltiadous_2021.ipynb
readings_miltiadous_2021.ipynb
reproduce_miltiadous_2021.ipynb
requirements.in
requirements.lock.txt
wekafit.py
schema_version: 1
name: miltiadous-2021
type: reproduction
title: Classifying Alzheimer's disease and frontotemporal dementia from resting EEG (Miltiadous et al. 2021)
description: Tests the classification results of Miltiadous et al. (2021) on OpenNeuro ds004504, which holds
  the eyes-closed EEG of 36 people with Alzheimer's disease, 23 with frontotemporal dementia and 29 controls.
  It computes the paper's eight features per bipolar channel in 5 s epochs, runs its six classifiers in Weka
  3.8.5, and compares 10-fold cross-validation over epochs with leaving one patient of each class out. The
  paper's own 28 participants cannot be identified in the dataset.
[... 26 more lines not kept]
```

**Agent calls Bash**

```bash
cd ../..; sed -n 280,560p docs/protocol.md
```

```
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
   `blocked_by` and any others in the notes:
   - `data_missing`: something the claim needs is not in the dataset and
     not public anywhere else, or for an outside input, not public. When the
     paper deposited it in another public archive, the claim is
     `data: elsewhere` instead (step 4).
[... 261 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 560,819p docs/protocol.md; git ls-files | grep -i miltiadous; nproc; free -g|head -2
```

```
on the dataset's page. A mismatch between the files and the paper is about
    the data: it is what a user of the dataset needs to know.
  - **the paper** (`about: paper`): the paper, its methods or its published
    code, with nothing wrong in the files. These are on the paper's page.

  The kinds are `metadata_error`, `data_missing`, `identifier_missing`,
  `format_error` (files that break their own format, such as unsorted spike
  times) and `metadata_insufficient` (a variable without a description or a
  needed mapping), which are about the data; `methods_unavailable`,
  `code_mismatch` (published code that disagrees with the paper or the data)
  and `paper_inconsistency` (the paper disagrees with itself), which are
  about the paper; and `selection_undocumented` and `other`, which can be
  either, so give `about` for these two. In an attempt on several datasets,
  give each finding about the data its `datasets` (their folders, as in the
  claims file).

  Give each finding about the data its `severity`: how much it harms someone
  who uses the dataset. Rate what the finding shows, not how much work it
  took to find.

[... 270 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat $(git ls-files | grep -i miltiadous | grep attempts)
```

```
<persisted-output>
Output too large (61.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e9b07d54-fd59-4bdd-8be0-c23495c8e684/tool-results/bepd3o7yj.txt

Preview (first 2KB):
schema_version: 3
id: miltiadous-2021-01
datasets:
- archive: openneuro
  id: ds004504
  version: 1.0.9
  doi: 10.18112/openneuro.ds004504.v1.0.9
  relation: primary
paper: doi:10.3390/diagnostics11081437
date: 2026-12-26
entry: miltiadous-2021
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 30 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 38,330p attempts/miltiadous-2021-01.yaml
```

```
30, which do not settle the claim.
- claim: epoch-length-5s
  outcome: partially_reproduced
  notebook: epoch_length_miltiadous_2021.ipynb
  output: claim:epoch-length-5s
  notes: Reading (a), decision trees for AD/CN are most accurate with 5 s (73.0%, against 70.4% with 2 s and 71.9% with
    10 s), but random forests for FTD/CN are most accurate with 10 s (70.3%, against 69.8% with 5 s and 68.4% with 2
    s). Over all 18 pairs of classifier and problem, (b) gives 64.46% with 5 s and 65.57% with 10 s, and (c) 80.62% and
    81.43%. 5 s is highest for one of the two results in (a) and in neither (b) nor (c). The differences are small, in
    (a) at most 1.3 times their standard error and in (b) and (c) less than twice. Over five seeds random forests are
    0.5 to 2.5 points better with 10 s than with 5 s; decision trees do not depend on the seed. The seeds of (b) and
    (c) were not varied. With e3, 5 s is best for both results in (a) (76.0% for decision trees, and 70.70% against 70.59%
    with 10 s for random forests), which would make the claim reproduced. With m2 and e2, 10 s is ahead of 5 s for both.
    The questions for the authors are how band energy was computed and which accuracy decided.
  deviations:
  - The 88 participants of the dataset (36 AD, 23 FTD, 29 CN) are used in place of the paper's 28 (Section 2.1), who
    cannot be identified in it. Section 4 of the paper asks for a test on a larger, public dataset.
  - Nothing is removed as artifact (reading a2). This is a departure the data force, not one the paper's text allows.
    Section 2.2, paragraph 1 removes the device's artifact marks, which are not in the files, and then electrode movement
    by visual inspection, for which it gives no rule. The claim was not run on the dataset's cleaned recordings.
[... 273 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 331,600p attempts/miltiadous-2021-01.yaml
```

```
other readings. e1 is adopted because the claims file reads an FFT and a spectrum average per band from Figure 1,
    and Section 2.2, paragraph 3 says that figure represents the feature extraction procedure. The figure was not among
    the files of this attempt, so this rests on the claims file.
  - maxFolds = 8 (Section 4, paragraph 8) is read as a maximum depth of 8 for the random forest (w1). Weka has no option
    of that name. Eight backfitting folds (w2) and eight J48 pruning folds with a default forest (w3) are the other readings.
  - Settings the paper does not give are Weka's defaults (SMO with a linear kernel, IBk with k = 1, the default perceptron).
    The Butterworth filter has order 4 and zero phase, a standard choice.
  - Held-out participants are paired in list order, one iteration per patient (p2), not in every combination (p1), which
    would take about 2539 iterations and over 5 hours with 88 people. The p3 pairs are the first of the p2 pairs and
    are shown. p1 was estimated for the two proposed results from 144 (decision trees, AD/CN) and 69 (random forests,
    FTD/CN) of its pairs, and not run in full.
- claim: table4-ftdcn-random-forests
  outcome: not_reproduced
  notebook: reproduce_miltiadous_2021.ipynb
  output: claim:table4-ftdcn-random-forests
  measured:
  - 61.6
  - 92.0
  assumed: true
  notes: Reading (a) gives sensitivity 61.6% and specificity 92.0%, reading (b) 60.2% and 92.3%, against 78.3 to 95.7
[... 250 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 601,1000p attempts/miltiadous-2021-01.yaml; ls executed/miltiadous-2021 executed/miltiadous-2021/*
```

```
output: finding-readme
  statement: The README says the deposited montage uses Cz as the common reference. The files and sidecars give A1 and
    A2, and channel Cz is not flat, so Cz is not the reference of the deposited signals.
- kind: metadata_error
  severity: minor
  notebook: reproduce_miltiadous_2021.ipynb
  output: finding-original-names
  statement: In sub-083 the subject field inside the raw file is F6908 and the original file name is F6098_reduced.edf.
    One of the two is a typing error, and the files do not say which.
- kind: metadata_insufficient
  severity: minor
  notebook: reproduce_miltiadous_2021.ipynb
  output: finding-original-names
  statement: Every raw file was made from an original named *_reduced.edf. The README calls the raw recordings unprocessed
    and does not say what was reduced (length, channels or something else).
- kind: methods_unavailable
  statement: Questions for the paper's authors. Which 17 derivations of the double banana were used (Section 2.2, paragraph
    3)? Was the energy of a band the mean of the FFT amplitude, the mean of the FFT power, or the sum of squares of a
    band-pass filtered signal (Section 2.2, paragraph 2, and Figure 1)? Which Weka option is the maxFolds setting of
    the random forest (Section 4, paragraph 8)? How were the held-out patients paired, and in how many iterations (Section
[... 155 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/miltiadous-2021/wekafit.py; cat executed/miltiadous-2021/result.json; cat entries/miltiadous-2021/README.md
```

```
"""Weka's classifiers and the paper's two validations, for the claims of Miltiadous et al. (2021).

The classifiers are Weka 3.8.5's own (Section 2.2, paragraph 3 names that version), run in a Java virtual machine
inside this process. The jars come from Maven Central, checked by SHA-256; the Java runtime is the jdk4py package.

M6 of the claims file (settings of Section 4, paragraph 8; everything else is Weka's default, an assumption):
  J48   reduced error pruning (-R), 3 folds; w3 gives it the 8 folds
  RF    100 trees; w1 maximum depth 8, w2 8 backfitting folds, w3 defaults
  ANN   MultilayerPerceptron: 69 hidden units, rate 0.3, momentum 0.2, 500 passes
  SVM   SMO, linear kernel, C = 1. NB, NaiveBayes. kNN, IBk with k = 1 (3 and 5 are variants).

kNN is computed here as IBk does it (`knn_guess`), and checked against IBk in the notebook, because it is faster.
Weka's MultilayerPerceptron needs about 20 minutes per fit here, so `mlp_fit` is a compiled port of it: same
random numbers, order, normalisation and updates. In double precision it gives Weka's probabilities after 5 passes;
the runs use single precision for speed. The notebook checks both, and compares the answers after all 500 passes.
"""
import concurrent.futures
import hashlib
import os
import tempfile
[... 429 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/show.py <<'E'
import json,sys
nb=json.load(open(sys.argv[1])); outs=sys.argv[2]=='1'
sel=set(map(int,sys.argv[3].split(','))) if len(sys.argv)>3 else None
for i,c in enumerate(nb['cells']):
    if sel and i not in sel: continue
    print(f"\n##### [{i}] {c['cell_type']} {c['metadata'].get('tags','')}")
    print(''.join(c['source']))
    if outs:
        for o in c.get('outputs',[]):
            t=''.join(o.get('text',[])) or ''.join(o.get('data',{}).get('text/plain',[]))
            print('---OUT\n'+t)
E
for n in cleaned epoch_length; do echo "=== $n"; python3 $TMPDIR/show.py executed/miltiadous-2021/${n}_miltiadous_2021.ipynb 1; done
```

```
=== cleaned

##### [0] markdown 
# Miltiadous et al. (2021): the same analysis on the dataset's cleaned recordings

A companion to `reproduce_miltiadous_2021.ipynb`, on the cleaned recordings (`derivatives/`) of the same dataset: OpenNeuro ds004504, snapshot 1.0.9 (doi:10.18112/openneuro.ds004504.v1.0.9).

The paper removed the artifacts its device had marked, and then electrode movement by eye (Section 2.2, paragraph 1). The marks are not deposited, so the main notebook leaves artifacts in. The dataset's README tells users for whom the missing marks are an issue to take the cleaned recordings. Those were band-passed at 0.5 to 45 Hz and cleaned with artifact subspace reconstruction and independent component analysis, so they are not the paper's method either: the claims file counts any automatic rejection as an assumption, and this notebook decides no outcome. It shows which outcomes depend on the artifacts.

Everything else is as in the main notebook (m1, e1, w1, p2), except that the ANN is run on every third pair, not every second.

##### [1] code 
import os
os.environ["OPENBLAS_NUM_THREADS"] = os.environ["OMP_NUM_THREADS"] = "1"
import time
import warnings
import zlib

import numpy as np
import pandas as pd
[... 444 more lines not kept]
```

**Agent calls Bash**

```bash
for n in readings pairs; do echo "=== $n"; python3 $TMPDIR/show.py executed/miltiadous-2021/${n}_miltiadous_2021.ipynb 1; done
```

```
<persisted-output>
Output too large (32.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e9b07d54-fd59-4bdd-8be0-c23495c8e684/tool-results/b8cgrwsne.txt

Preview (first 2KB):
=== readings

##### [0] markdown 
# Miltiadous et al. (2021): readings the paper leaves open, and seeds

A companion to `reproduce_miltiadous_2021.ipynb`, on the same data: OpenNeuro ds004504, snapshot 1.0.9 (doi:10.18112/openneuro.ds004504.v1.0.9). That notebook gives the paper, the choice of version and the outcomes. This one changes one detail of the main analysis at a time, as the header of the claims file asks, and repeats runs under other seeds.

| Open detail (claims file) | Main | Other readings here |
|---|---|---|
| M1, the 17th derivation | m1, Fz-Cz | m2, Cz-Pz |
| M5, energy of a band | e1, mean FFT amplitude | e2, mean FFT power; e3, sum of squares after a band-pass filter |
| M6, "maxFolds" = 8 | w1, forest depth 8 | w2, forest backfitting folds 8; w3, J48 pruning folds 8 |
| M7, pairs of held-out participants | p2 | p1 is in `pairs_miltiadous_2021.ipynb`, p3 in the main notebook |

The ANN is left out of the leave-one-patient-out runs and of the seeds, for time. It is included in 10-fold validation with e2 and e3, on three of the ten folds, because `kfold-mostly-above-90` counts its scores.

[... 30 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/show.py executed/miltiadous-2021/reproduce_miltiadous_2021.ipynb 1 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27
```

**Agent calls Bash**

```bash
python3 $TMPDIR/show.py executed/miltiadous-2021/reproduce_miltiadous_2021.ipynb 1 $(seq -s, 28 70)
```

```
<persisted-output>
Output too large (38.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e9b07d54-fd59-4bdd-8be0-c23495c8e684/tool-results/bx0fovn00.txt

Preview (first 2KB):
##### [0] markdown 
# Reproducing Miltiadous et al. (2021) from OpenNeuro ds004504

**Paper.** Miltiadous A, et al. (2021). Alzheimer's Disease and Frontotemporal Dementia: A Robust Classification Method of EEG Signals and a Comparison of Validation Methods. *Diagnostics* 11(8), 1437. [doi:10.3390/diagnostics11081437](https://doi.org/10.3390/diagnostics11081437). The claims file was written from the open access full text (PMC8391578).

**Dataset.** [ds004504](https://openneuro.org/datasets/ds004504/versions/1.0.9), snapshot 1.0.9, [doi:10.18112/openneuro.ds004504.v1.0.9](https://doi.org/10.18112/openneuro.ds004504.v1.0.9). The paper cites no dataset, so the most recent published snapshot is pinned. Its change log lists text and citation edits since 1.0.0 and one "Bug fix" (1.0.7) that it does not describe.

**What the dataset holds.** One eyes-closed resting EEG from each of 88 people (36 AD, 23 FTD, 29 controls) recorded at the hospital the paper names, with the same device. The paper used 28 people (10 AD, 10 FTD, 8 controls). They cannot be told apart here, and the FTD and control groups described in the paper do not match what is deposited (`table1-cohort`). The paper asks for a test of its method on "a larger, public dataset" (Section 4). This is such a test: every accuracy below is from all 88 people, and a difference from the paper can come from the people as well as from the method.

**Files read.** `participants.tsv` (id db9f8bf2720030e6b65753c0564cacc1360a7aad), `README` (e488148395c2497894f00a5bb26954ba9e961c52), the `*_eeg.json` sidecars, and the 88 raw `*_eeg.set` files (and, in `cleaned_miltiadous_2021.ipynb`, the 88 cleaned ones under `derivatives/`). The id of each `.set` file holds its SHA-256, which is compared with th
[... 5 more lines not kept]
```

```
<persisted-output>
Output too large (29.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e9b07d54-fd59-4bdd-8be0-c23495c8e684/tool-results/bweu4uziv.txt

Preview (first 2KB):
##### [28] markdown 
## Order of the classifiers, AD against controls

`lopo-adcn-ranking`

> The best classification algorithm for AD/CN classification was decision trees ... The random forests was second-best with 77% accuracy and 7.1 SD. Naïve Bayes and kNN had the worst accuracy with 63% and 60%, respectively

Section 4, paragraph 4; Table 3. The ANN was run on every second pair, so all six are also compared on those pairs.

##### [29] code ['claim:lopo-adcn-ranking']
def ranking(p):
    print("all pairs (ANN: every second pair)")
    print(lopo_table(p).sort_values("mean", ascending=False)[["n", "mean", "sd", "paper", "paper_sd", "larger"]].to_string())
    half = {c: wf.scores(counts[p, c] if c == "ANN" else counts[p, c][::2])[0] for c in CLASSIFIERS}
    print("\nsame pairs as the ANN:", {c: round(float(v.mean()), 1) for c, v in sorted(half.items(), key=lambda kv: -kv[1].mean())})
    third = {c: round(float(wf.scores(counts[p, c][:n3[p]])[0].mean()), 1) for c in CLASSIFIERS if c != "ANN"}
[... 22 more lines not kept]
```

**Agent calls Bash**

```bash
D=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e9b07d54-fd59-4bdd-8be0-c23495c8e684/tool-results; cp $D/b8cgrwsne.txt $TMPDIR/r.txt; cp $D/bx0fovn00.txt $TMPDIR/m1.txt; cp $D/bweu4uziv.txt $TMPDIR/m2.txt; tail -c +2000 $TMPDIR/r.txt | head -c 29000 | head -c 28500
```

```
return zlib.crc32(f"miltiadous-2021/{claim}".encode()) + 1000 * k


def table(problem, source, setting="5s", montage="m1", energy="e1", members=None):
    use = people[people.Group.isin(PROBLEMS[problem])]
    if members is not None:
        use = use[use.participant_id.isin(members)]
    return wf.Table([ahepa.matrix(source[s][setting], montage, energy) for s in use.participant_id],
                    list(use.Group), PROBLEMS[problem])


print(f"{len(info)} recordings of {ahepa.DATASET} version {ahepa.VERSION} read in {time.time() - started:.0f} s")
---OUT
88 recordings of ds004504 version 1.0.9 read in 58 s


##### [2] code ['sanity']
print("Participants:", people.Group.value_counts().to_dict(), "; epochs per setting:",
      {k: int(sum(len(feats[s][k]) for s in subjects)) for k in ahepa.EPOCHS if k in feats[subjects[0]]})
print("checksums equal to the snapshot's:", int(info.checksum_ok.sum()), "; sampling rates:", info.srate.unique().tolist(),
[... 466 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +2000 $TMPDIR/m2.txt | head -c 28500
```

**Agent calls Bash**

```bash
tail -c +2000 $TMPDIR/m1.txt | head -c 28000
```

```
: 52.1}
kNN with k = 3 and 5: [68.9, 69.8]
RF minus decision trees, same pairs: +4.0 points, standard error 1.5
SVM minus decision trees, same pairs: -4.9 points, standard error 3.6
NB minus decision trees, same pairs: -23.7 points, standard error 2.7
kNN minus decision trees, same pairs: -8.2 points, standard error 1.8


##### [30] markdown 
**Result: partially reproduced.** Random forests (79.9%) and decision trees (76.0%) take the first two places, in the opposite order to the paper, and kNN (67.8%) and Naive Bayes (52.2%) the last two. The three expected values are within tolerance. Random forests lead decision trees by 4.0 points on the same pairs (standard error 1.5). On the pairs the ANN was run on, random forests and decision trees are again first and second, but the SVM falls below kNN. Naive Bayes is no better than answering the larger class.

The low place of the SVM and Naive Bayes comes from the artifacts. On the cleaned recordings the SVM is first (81.5%), random forests second (79.2%) and decision trees fourth (75.0%), and Naive Bayes reaches 73.8%. By the criterion that order would be not reproduced, so the outcome rests on using the raw recordings.

##### [31] markdown 
## Order of the classifiers, FTD against controls

`lopo-ftdcn-ranking`

> The best classification algorithm for FTD/CN classification was random forests ... Second-best was decision trees with 79.6% accuracy and 11.2 SD. Worst accuracy was again achieved by kNN algorithm at 69.7%

[... 402 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +30000 $TMPDIR/m1.txt; echo; echo =======R; tail -c +30400 $TMPDIR/r.txt
```

```
sed are not deposited and it gives no rule for its visual inspection, so this notebook uses the raw recordings as they are (reading a2 of the claims file). That is a forced departure from the paper, not something its text allows, and most raw recordings hold large artifacts. `cleaned_miltiadous_2021.ipynb` repeats the analysis on the dataset's own cleaned recordings, and each conclusion below says where that changes the answer.

**Five notebooks.** This one tests all claims but one with the first reading of each detail the paper leaves open. `readings_miltiadous_2021.ipynb` ("second notebook" below) changes those readings and the seeds one at a time. `pairs_miltiadous_2021.ipynb` changes who is held out with whom and how many people there are. `cleaned_miltiadous_2021.ipynb` uses the cleaned recordings. `epoch_length_miltiadous_2021.ipynb` tests the choice of 5 s epochs.

| Claim | Status |
|---|---|
| table1-cohort | blocked: data missing |
| epoch-length-5s | tested, in `epoch_length_miltiadous_2021.ipynb` |
| lopo-adcn-decision-trees, lopo-ftdcn-random-forests | tested |
| lopo-adcn-ranking, lopo-ftdcn-ranking | tested |
| lopo-adftd-low-accuracy, lopo-adftd-ftd-called-ad | tested |
| table4-adcn-decision-trees, table4-ftdcn-random-forests, table4-other-pairs | tested |
| kfold-mostly-above-90, table2-kfold-accuracies, kfold-exceeds-lopo, knn-adcn-kfold-inflation | tested |

##### [1] code 
import os
os.environ["OPENBLAS_NUM_THREADS"] = os.environ["OMP_NUM_THREADS"] = "1"
import time
import warnings
import zlib
[... 426 more lines not kept]
```

```
lw=1, label="larger class")
    ax.set_xticks(range(6), CLASSIFIERS)
    ax.set_title(p)
    ax.set_ylim(0, 101)
axes[0].set_ylabel("accuracy (% of epochs)")
axes[0].legend(fontsize=7, loc="lower left")
plt.tight_layout()
plt.show()
print("Range of all plotted accuracies:", round(min(wf.scores(v)[0].min() for v in counts.values()), 1), "to",
      round(max(wf.scores(v)[0].max() for v in counts.values()), 1))
---OUT
<Figure size 1200x360 with 3 Axes>
---OUT
Range of all plotted accuracies: 7.5 to 99.7


##### [19] markdown 
## The paper's 28 participants

`table1-cohort`
[... 179 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cat claims/miltiadous-2021.yaml | cut -c1-1500
```

```
Sat Dec 26 22:53:01 UTC 2026
# Claims for Miltiadous et al. (2021), "Alzheimer's Disease and Frontotemporal Dementia: A Robust
# Classification Method of EEG Signals and a Comparison of Validation Methods", Diagnostics 11(8),
# 1437, doi:10.3390/diagnostics11081437, on OpenNeuro ds004504.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
# protocol as stated in docs/protocol.md.
#
# Text read: the open access full text served by Europe PMC (PMC8391578, JATS flattened to text):
# main text, Methods, Tables 1 to 5 and legends. The paper names no supplement. The flattened text
# drops Equations 1 to 4 and the two figures, so these were read from the same article's XML at
# Europe PMC and its images at PubMed Central. Equation 1 is accuracy = (TP + TN) / all, Equation 2
# sensitivity = TP / (TP + FN), Equation 3 specificity = TN / (TN + FP), and Equation 4 the standard
# deviation (SD) with divisor N, not N - 1. Figure 1 is the OpenViBE processing diagram, Figure 2
# the TP, TN, FP, FN table.
# Code: none linked. The Data Availability Statement says "Not applicable". Neither the OpenViBE
# scenario, the Python scripts nor the Weka files are public according to the paper.
#
# Data the paper used (Section 2.1, Table 1; values in brackets are SD).
# - 28 participants from the 2nd Department of Neurology, AHEPA General University Hospital of
#   Thessaloniki, one resting-state EEG each, seated, relaxed, eyes closed.
[... 423 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/miltiadous-2021/ahepa.py; lscpu | egrep 'Model name|Flags' | cut -c1-1800
```

```
"""Loading and features for OpenNeuro ds004504, for the claims of Miltiadous et al. (2021).

M1 to M7 are the method items in the header of claims/miltiadous-2021.yaml, which cites the paper for each.

- MONTAGE (M1): the double banana of Section 2.1, computed from the referential recordings the dataset holds (a
  difference of two channels does not depend on their common reference). Section 2.2 counts 17 channels
  and does not list them. Readings: m1, the 16 lateral derivations and Fz-Cz; m2, the 16 and Cz-Pz.
- FS_OUT, BAND (M3): 500 to 250 Hz, then a Butterworth band-pass of 0.5 to 48 Hz (Section 2.2, paragraph 1).
  ORDER = 4 and zero phase are standard choices; the paper gives neither.
- EPOCHS (M4): 5 s with 2.5 s overlap; 2 s with 1 s and 10 s with 5 s were also tried (Section 2.2, paragraph 2).
- BANDS and features (M5): mean, variance, interquartile range and five band energies (Section 2.2, paragraph 2).
  How energy is computed is open. e1, mean FFT amplitude in the band; e2, mean FFT power in the band; e3, sum
  of squares after a band-pass filter of the band (same order, zero phase).
- Artifacts (M2): the raw recordings carry no marks, so nothing is removed (a2). The dataset's own cleaned
  recordings (derivatives/) are a variant.
"""
import concurrent.futures
import hashlib
import io
import itertools
[... 173 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i "a2\b\|e1\b\|misread\|misquot\|claims file" transcripts/miltiadous-2021/verifier-1-report.md | cut -c1-700; grep -n "def \|add_argument\|parallel\|timeout" tools/entry.py | head -80; ls questions | grep milt; grep -n "findings\|proposed" attempts/*.yaml | grep -B1 -A1 "proposed" | head
```

```
3:`docs/protocol.md` and `docs/archives/` were not among my files, so I could not read the protocol's rule for readings that disagree. Where the readings give different outcomes I use `partially_reproduced` and say so. "Main" means the first readings (m1, a2, e1, w1) with p2 pairing. All results come from 88 people, not the paper's 28.
7:| table1-cohort | blocked (data_missing) | The 28 people are not identified. No FTD subset matches Table 1 (0 of 378,378), and no CN recording reaches 20 min (max 17.0; paper 20 to 23). |
28:   - Reading a2 is a forced departure from the paper, not something its text allows. 67 of 88 raw files exceed 1000 µV.
38:3. **[affects a conclusion] Band energy (e1, e2, e3) changes 10-fold outcomes** (readings cells 4, 6 and 8).
40:   - The text (Section 2.2, five filters, then energy) is closest to e3, yet e1 is main. The claims file's own check raises this.
52:6. **[does not affect a conclusion] p2 replaces p1, the claims file's first reading** (main cell 13).
73:- The claims file's Table 2 to 4 values and its count of 44 of 54 match the paper. I found no misquotation, only the a2 and e1 issues above.
79:- **Figure 1, and Equations 1 to 4:** they are missing from the supplied text, so e1, e2 and the filter order drawn in the figure rest on the claims file.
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
[... 39 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 596,732p tools/entry.py; cat entries/miltiadous-2021/requirements.in; which uv; grep -n "def \|em dash\|rather\|—" tools/entry.py | grep -in "rather\|—" | head
```

```
def file_hash(path: Path) -> str:
    import hashlib
    return hashlib.sha256(path.read_bytes()).hexdigest()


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
[... 125 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,60p transcripts/miltiadous-2021/author-revise-1-report.md; git status --short; ls ~/.cache 2>/dev/null; python3 -c "import numba" ; df -h . | tail -1; echo $TMPDIR
```

```
The round-1 revision is finished and the entry's check passes with 0 errors. Two outcomes changed, and I kept three that the verifier disputed. All five notebooks ran clean, but I corrected some text afterwards, so the clean-run stamp is out of date.

## Outcomes
The tally is now 3 reproduced, 9 partially reproduced, 2 not reproduced and 1 blocked.

**Changed, as the verifier judged:**
- **`lopo-ftdcn-random-forests`:** partially → not reproduced. It gives 77.7% where at least 79.2% is needed, and no reading, seed, pairing or cleaned recording reaches that.
- **`table2-kfold-accuracies`:** not → partially reproduced. The 10-fold routine now shuffles exactly as Weka does. Forests trail kNN for AD/CN by 0.93 points, and by less than the allowed 1 point under all five seeds.

**Kept, with the disagreement recorded:** `table4-adcn-decision-trees`, `table4-ftdcn-random-forests` and `knn-adcn-kfold-inflation`. The verifier did not have the protocol's rule that lets an author adopt the best-supported reading as an assumption. All three are marked as assumed.

**Newly marked as assumed:** `epoch-length-5s`, `lopo-adcn-ranking`, `lopo-adftd-ftd-called-ad` and `kfold-exceeds-lopo`.

## Added or corrected
- **Cleaned recordings (new notebook):** all six classifiers were run on the dataset's own cleaned files. Eight outcomes would differ there, but the paper's two proposed results would not. The README and conclusions now say so prominently.
- **ANN with the other energy readings:** `kfold-mostly-above-90` would be not reproduced under e2 and e3 (25 of 54 scores above 90%).
- **Epoch length:** the averages now cover all 18 classifier and problem pairs, and 10 s stays ahead of 5 s. Under e3 the claim would be reproduced.
- **Pairing and sample size (new notebook):** p1 is estimated from 144 and 69 of its pairs. The weaker result at the paper's sample size (67.5%) now stands beside the headline.
- **Weka comparison:** after all 500 passes, the ANN port gives Weka's answer on at l
[... 30 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && uv venv --quiet --python 3.13 venv && uv pip install --quiet --python venv/bin/python -r ~/work/encore-registry/encore-registry/entries/miltiadous-2021/requirements.lock.txt && mkdir -p dev && cp ~/work/encore-registry/encore-registry/entries/miltiadous-2021/*.py dev/
cd dev; cat > prep.py <<'E'
import sys,pickle,time,numpy as np
import ahepa
t=time.time(); files=ahepa.snapshot(); people=ahepa.participants(files); subs=list(people.participant_id)
info,feats=ahepa.load_all(files,subs); pickle.dump((people,info,feats),open('raw.pkl','wb')); print(time.time()-t)
info,feats=ahepa.load_all(files,subs,derivative=True,settings=("5s",)); pickle.dump((people,info,feats),open('clean.pkl','wb')); print(time.time()-t)
E
../venv/bin/python prep.py; ls -la *.pkl
cat > det.py <<'E'
import time,pickle,hashlib,numpy as np
import wekafit as wf, ahepa, numba
print(numba.config.CPU_NAME, numba.config.CPU_FEATURES)
people,info,feats=pickle.load(open('raw.pkl','rb'))
use=[s for s,g in zip(people.participant_id,people.Group) if g!='AD'][:40]
X=np.concatenate([ahepa.matrix(feats[s]['5s']) for s in use]); g=dict(zip(people.participant_id,people.Group))
y=np.concatenate([np.full(len(feats[s]['5s']),int(g[s]=='CN')) for s in use])
wf.mlp_fit(X[:100],y[:100],3,1)
t=time.time(); p=wf.mlp_fit(X,y,3,100)(X); print(len(X),time.time()-t,hashlib.md5(p.astype('f4').tobytes()).hexdigest(),(p>.5).mean())
E
P=../venv/bin/python
$P det.py; for c in "haswell +avx2,+fma" "znver3 +avx2,+fma" "nehalem +sse4.2"; do set -- $c; NUMBA_CPU_NAME=$1 NUMBA_CPU_FEATURES=$2 $P det.py; done; date -u
```

```
80.85135412216187
121.71030926704407
-rw-r--r-- 1 runner runner  75426589 Dec 26 22:55 clean.pkl
-rw-r--r-- 1 runner runner 295133921 Dec 26 22:54 raw.pkl
None None
12760 3.367340564727783 5cc71ba3de03872f60478cdf1912edac 0.9106583072100314
haswell +avx2,+fma
12760 3.0017991065979004 5cc71ba3de03872f60478cdf1912edac 0.9106583072100314
znver3 +avx2,+fma
12760 2.9601454734802246 5cc71ba3de03872f60478cdf1912edac 0.9106583072100314
nehalem +sse4.2
12760 4.446299314498901 bb16b881ccd92b186d34c888cddb8aeb 0.9033699059561129
Sat Dec 26 22:55:57 UTC 2026
Shell cwd was reset to
```

**Agent**

Pinning the compiler target to AVX2/FMA costs no speed, and the target clearly changes the results. Next I'm checking that the features and the full pipeline don't vary with the processor either.

**Agent calls Bash**

```bash
cd $TMPDIR/dev; P=../venv/bin/python
$P - <<'E'
import re
s=open('wekafit.py').read()
s=s.replace('''import jdk4py
import jpype
import numba
import numpy as np
''','''# The perceptron is compiled for one fixed instruction set (AVX2 with FMA, which every current x86 server has), not for
# the processor it happens to run on. Its sums are vectorised, so their rounding depends on the instructions, and after
# 500 passes that moved accuracies by points between machines. Numba reads these two settings when it is imported.
os.environ["NUMBA_CPU_NAME"], os.environ["NUMBA_CPU_FEATURES"] = "haswell", "+avx2,+fma"

import jdk4py
import jpype
import numba
import numpy as np
''')
s=s.replace('''compares the answers after all 500 passes.
"""''','''compares the answers after all 500 passes.
It is compiled for a fixed instruction set, so that the same seeds give the same numbers on another x86 processor.
"""''')
open('wekafit.py','w').write(s)
E
cat > feat.py <<'E'
import ahepa,hashlib,numpy as np
f=ahepa.snapshot(); h=hashlib.md5(); h64=hashlib.md5()
import wekafit as wf
Xs=[]
for s in ("sub-001","sub-040","sub-070","sub-085"):
    _,x=ahepa.load_subject(f,s,settings=("5s",)); m=ahepa.matrix(x["5s"]); Xs.append(m); h64.update(m.tobytes())
X=np.concatenate(Xs); y=np.concatenate([np.full(len(m),k%2) for k,m in enumerate(Xs)])
p=wf.mlp_fit(X,y,3,500)(X)
print("feat64",h64.hexdigest()[:8],"mlp",hashlib.md5(p.astype('f4').tobytes()).hexdigest()[:8], np.show_config and len(np._core._multiarray_umath.__cpu_dispatch__))
E
$P -c "import numpy._core._multiarray_umath as m;print([k for k,v in m.__cpu_features__.items() if v], m.__cpu_dispatch__)"
$P feat.py & 
OPENBLAS_CORETYPE=Haswell NPY_DISABLE_CPU_FEATURES="$($P -c "
import numpy._core._multiarray_umath as m
print(' '.join(k for k in m.__cpu_dispatch__ if m.__cpu_features__.get(k) and ('512' in k or k in('X86_V4',))))")" $P feat.py &
OPENBLAS_CORETYPE=Haswell NPY_DISABLE_CPU_FEATURES="$($P -c "
import numpy._core._multiarray_umath as m
print(' '.join(k for k in m.__cpu_dispatch__ if m.__cpu_features__.get(k)))")" $P feat.py & wait
grep -c . ~/work/encore-registry/encore-registry/entries/miltiadous-2021/wekafit.py
```

```
['MMX', 'SSE', 'SSE2', 'SSE3', 'SSSE3', 'SSE41', 'POPCNT', 'SSE42', 'X86_V2', 'AVX', 'F16C', 'FMA3', 'AVX2', 'LAHF', 'CX16', 'MOVBE', 'BMI', 'BMI2', 'LZCNT', 'GFNI', 'VPCLMULQDQ', 'VAES', 'X86_V3', 'AVX512F', 'AVX512CD', 'AVX512VPOPCNTDQ', 'AVX512VL', 'AVX512BW', 'AVX512DQ', 'AVX512VNNI', 'AVX512IFMA', 'AVX512VBMI', 'AVX512VBMI2', 'AVX512BITALG', 'AVX512_SKX', 'X86_V4', 'AVX512_CLX', 'AVX512_CNL', 'AVX512_ICL'] ['X86_V3', 'X86_V4', 'AVX512_ICL', 'AVX512_SPR']
feat64 efd3138c mlp 0421a4c9 4
feat64 efd3138c mlp 0421a4c9 4
feat64 eee0d266 mlp 0421a4c9 4
300
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; cat > ann.py <<'E'
import os; os.environ["OPENBLAS_NUM_THREADS"]=os.environ["OMP_NUM_THREADS"]="1"
import sys,pickle,time,zlib,numpy as np
import ahepa, wekafit as wf
wf.start()
P={"AD/CN":["AD","CN"],"FTD/CN":["FTD","CN"],"AD/FTD":["AD","FTD"]}
RANK={"AD/CN":"lopo-adcn-ranking","FTD/CN":"lopo-ftdcn-ranking","AD/FTD":"lopo-adftd-low-accuracy"}
sd=lambda c,k=0: zlib.crc32(f"miltiadous-2021/{c}".encode())+1000*k
D={}
def table(src,p,s="5s",m="m1",e="e1"):
    if src not in D: D[src]=pickle.load(open(src+'.pkl','rb'))
    people,_,f=D[src]; u=people[people.Group.isin(P[p])]
    return wf.Table([ahepa.matrix(f[x][s],m,e) for x in u.participant_id],list(u.Group),P[p])
R={}
def put(k,v): R[k]=v; pickle.dump(R,open(sys.argv[1]+'.res','wb')); print(k,np.round([float(x) for x in (wf.scores(v) if v.ndim==2 else wf.scores(v.sum(0)))],2),round(time.time()-t0),flush=True)
t0=time.time()
one=lambda g: next(iter(g.values()))
w=sys.argv[1]
if w=='main':
    for p in P:
        t=table('raw',p); put(('lopo',p),one(wf.lopo(t,["ANN"],wf.pairs_p2(t)[::2],{"ANN":[sd(RANK[p])]})))
        put(('k',p),one(wf.kfold(t,["ANN"],{"ANN":[sd("table2-kfold-accuracies")]},use={"ANN":range(3)})))
if w=='cleaned':
    for p in P:
        t=table('clean',p); put(('lopo',p),one(wf.lopo(t,["ANN"],wf.pairs_p2(t)[::3],{"ANN":[sd(RANK[p])]})))
        for (_,s),v in wf.kfold(t,["ANN"],{"ANN":[sd("table2-kfold-accuracies",k) for k in range(5)]},use={"ANN":range(3)}).items(): put(('k',p,s-sd("table2-kfold-accuracies")),v)
if w=='other':
    for e in ("e2","e3"):
        for p in P: put((e,p),one(wf.kfold(table('raw',p,e=e),["ANN"],{"ANN":[sd("table2-kfold-accuracies")]},use={"ANN":range(3)})))
if w=='epoch':
    for s in ("5s","10s"):
        for p in P:
            t=table('raw',p,s); c="epoch-length-5s"
            put(('b',s,p),one(wf.lopo(t,["ANN"],wf.spread(wf.pairs_p2(t),6),{"ANN":[sd(c)]})))
            put(('c',s,p),one(wf.kfold(t,["ANN"],{"ANN":[sd(c)]},use={"ANN":range(2)})))
if w=='seed':
    t=table('raw','FTD/CN')
    for k in (0,2): 
        v=one(wf.lopo(t,["RF"],wf.pairs_p2(t),{"RF":[sd("lopo-ftdcn-random-forests",k)]})); s=wf.summary(v); put(('rf',k),v); print({a:round(float(b),4) for a,b in s.items()})
E
P=../venv/bin/python; for w in seed main; do $P ann.py $w 2>&1 | grep -v WARN; done; date -u
```

```
('rf', 0) [77.4  60.16 92.27] 68
{'n': 23.0, 'mean': 77.6709, 'sd': 21.5783, 'min': 8.7302, 'max': 99.7139, 'sens_a': 61.5766, 'spec_a': 92.0407, 'sens_b': 60.162, 'spec_b': 92.2659, 'larger': 55.399}
('rf', 2) [75.87 57.67 91.57] 134
{'n': 23.0, 'mean': 76.175, 'sd': 21.1669, 'min': 11.9048, 'max': 99.8569, 'sens_a': 59.1869, 'spec_a': 91.3162, 'sens_b': 57.6721, 'spec_b': 91.5675, 'larger': 55.399}
('lopo', 'AD/CN') [69.51 71.98 67.22] 234
('k', 'AD/CN') [78.62 68.63 90.65] 270
('lopo', 'FTD/CN') [64.73 61.07 68.01] 390
('k', 'FTD/CN') [79.67 58.07 94.48] 421
('lopo', 'AD/FTD') [52.97 66.21 38.66] 610
('k', 'AD/FTD') [63.22 58.3  71.86] 641
Sat Dec 26 23:09:38 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; $P true; sed -i "s/^    for p in P:\n        t=table('clean'/&/" ann.py
cat >> ann.py <<'E'
KS="table2-kfold-accuracies"
if w.startswith('cs'):
    p=list(P)[int(w[2])]; t=table('clean',p)
    for (_,s),v in wf.kfold(t,["ANN"],{"ANN":[sd(KS,k) for k in range(5)]},use={"ANN":range(3)}).items(): put(('k',p,s-sd(KS)),v)
if w=='spot':
    put('e2 AD/CN',one(wf.kfold(table('raw','AD/CN',e='e2'),["ANN"],{"ANN":[sd(KS)]},use={"ANN":range(3)})))
    for s in ("5s","10s"): put(('c',s,'FTD/CN'),one(wf.kfold(table('raw','FTD/CN',s),["ANN"],{"ANN":[sd("epoch-length-5s")]},use={"ANN":range(2)})))
    put('b 10s FTD/CN',np.stack([one(wf.lopo(table('raw','FTD/CN','10s'),["ANN"],wf.spread(wf.pairs_p2(table('raw','FTD/CN','10s')),6),{"ANN":[sd("epoch-length-5s")]}))])[0])
E
for w in cs0 cs1 cs2 spot; do ../venv/bin/python ann.py $w 2>&1 | grep -v WARN > $w.log & done; wait; cat cs?.log spot.log; date -u
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; grep -rn "485\|13402\|minutes\b" <(cd $TMPDIR/dev && ../venv/bin/python -c "
import ahepa
f=ahepa.snapshot(); print(ahepa._get(f['README']['url']).decode(errors='replace'))") | cut -c1-600; sed -n 182,475p tools/entry.py | grep -n "error(\|warn" | cut -c1-200
```

```
('k', 'AD/CN', 0) [88.57 94.71 81.15] 719
('k', 'AD/CN', 1000) [92.37 88.91 96.56] 719
('k', 'AD/CN', 2000) [92.86 92.41 93.4 ] 719
('k', 'AD/CN', 3000) [90.58 93.04 87.61] 719
('k', 'AD/CN', 4000) [92.47 91.01 94.24] 719
('k', 'FTD/CN', 0) [88.69 94.09 84.97] 697
('k', 'FTD/CN', 1000) [92.31 92.63 92.09] 697
('k', 'FTD/CN', 2000) [88.93 91.97 86.84] 697
('k', 'FTD/CN', 3000) [92.49 93.24 91.98] 697
('k', 'FTD/CN', 4000) [85.07 76.43 91.01] 697
('k', 'AD/FTD', 0) [80.59 92.73 59.24] 655
('k', 'AD/FTD', 1000) [81.01 95.   56.44] 655
('k', 'AD/FTD', 2000) [86.26 94.34 72.07] 655
('k', 'AD/FTD', 3000) [88.97 95.63 77.28] 655
('k', 'AD/FTD', 4000) [77.34 77.99 76.21] 655
e2 AD/CN [59.   65.56 51.11] 171
('c', '5s', 'FTD/CN') [76.74 58.85 89.  ] 300
('c', '10s', 'FTD/CN') [71.63 85.8  61.96] 359
b 10s FTD/CN [81.92 92.88 72.79] 498
Sat Dec 26 23:21:54 UTC 2026
[... 1 more lines not kept]
```

```
14:Each recording lasted approximately 13.5 minutes for AD group (min=5.1, max=21.3), 12 minutes for FTD group (min=7.9, max=16.9) and 13.8 for CN group (min=12.5, max=16.5).
15:In total, 485.5 minutes of AD, 276.5 minutes of FTD and 402 minutes of CN recordings were collected and are included in the dataset.
8:        report.error(rel / "entry.yaml", f"name {entry.get('name')!r} must match the directory name")
13:        report.error(rel / name, "notebook is not listed in entry.yaml")
15:        report.error(rel / "entry.yaml", f"listed notebook {name!r} does not exist")
19:            report.error(rel / "entry.yaml", f"listed helper {name!r} does not exist")
23:        report.error(rel, "no requirements.in")
25:        report.error(rel, "no requirements.lock.txt; run `tools/entry.py lock`")
29:            report.error(rel / "requirements.lock.txt", f"locked for Python {locked_for.group(1)}, but entry.yaml "
36:                report.error(rel / "requirements.lock.txt", f"{name} is required but not locked; re-run lock")
47:            report.error(rel / "entry.yaml", "an orientation or reproduction entry must relate to a dataset")
50:                report.error(rel / "entry.yaml", f"pin the version of dataset {d}, as {archives[d]}:{d}/<version>")
57:            report.error(rel / name, "commit notebooks without outputs (clear them before committing)")
59:            report.error(rel / name, "no code cell tagged `sanity` (the data check; see docs/protocol.md)")
63:                report.error(rel / name, f"neither the notebook nor a helper names dataset {dandiset}")
66:                report.error(rel / name, f"neither the notebook nor a helper names version {version} "
88:                    report.error(path.relative_to(ROOT), f"claim {c['id']!r} depends on {other!r}, which is not in the file")
102:                report.error(where, f"dataset {used.get('id')} version {version!r} differs from {pinned!r} in entry.yaml")
108:                report.error(where, f"re
[... 32 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry/entries/miltiadous-2021; cp $TMPDIR/dev/wekafit.py wekafit.py; git diff --stat
cat > $TMPDIR/edit.py <<'E'
import json,sys
def load(n): return json.load(open(n))
def save(n,nb): open(n,'w').write(json.dumps(nb,indent=1,ensure_ascii=False)+"\n")
raw={n:open(n).read() for n in ()}
def sub(n,pairs):
    nb=load(n)
    for i,old,new in pairs:
        s=''.join(nb['cells'][i]['source']); assert s.count(old)==1,(n,i,old[:60],s.count(old))
        nb['cells'][i]['source']=s.replace(old,new).splitlines(True)
    return nb
M='reproduce_miltiadous_2021.ipynb'
nb=sub(M,[
(3,'''epochs = pd.Series({s: len(feats''','''in_sidecar = {s: ahepa.read_json(files, f"{s}/eeg/{s}_task-eyesclosed_eeg.json")["RecordingDuration"] for s in subjects}
apart = pd.Series({s: abs(in_sidecar[s] - minutes[s] * 60) for s in subjects})
print("all sidecars: durations within 1 s of the file's:", int((apart <= 1).sum()), "of", len(apart), "; largest difference (s):", round(float(apart.max()), 2))
epochs = pd.Series({s: len(feats'''),
(8,'''or "Each recording lasted" in l or''','''or "Each recording lasted" in l or "In total" in l or'''),
(11,"`cleaned_miltiadous_2021.ipynb` shows they are those of the cleaned files.","and a total of 485.5 against 490.1 min for AD); `cleaned_miltiadous_2021.ipynb` shows they are those of the cleaned files."),
(11,"(AD maximum 21.3 against 21.5 min);","(AD maximum 21.3 against 21.5 min,"),
(15,"can differ by up to 0.43","can differ by up to 0.44"),
(15,"gives Weka's answer for 98.3% to 99.7% of the test epochs, and its accuracy is within 1.6 points of Weka's in each problem.","gives Weka's answer for 98.1% to 99.4% of the test epochs, and its accuracy is within 2 points of Weka's in each problem (furthest for FTD/CN, 47.5% against 49.4%). The port is compiled for a fixed instruction set, so the same seeds give the same numbers on another x86 processor."),
(30,"decision trees fourth (75.0%), and Naive Bayes reaches 73.8%","decision trees third (75.0%), and Naive Bayes reaches 73.8%"),
(36,"(53.6%) than for AD/CN (69.4%) and FTD/CN (69.6%)","(53.7%) than for AD/CN (69.5%) and FTD/CN (69.9%)"),
(39,"ANN 64.0%, random forests 80.1%","ANN 61.3%, random forests 80.1%"),
(50,'''print("above 85%:"''','''others = int((kf[kf.classifier != "ANN"][["accuracy", "sensitivity", "specificity"]] > 90).sum().sum())
print("without the ANN:", others, f"of 45, so whatever the ANN gives the count is {others} to {others + 9} of 54 (partially reproduced is 27 to 39)")
print("above 85%:"'''),
(51,"30 of the 54 scores are above 90%, against 44 in Table 2. Decision trees, random forests and kNN account for 25 of their 27. The ANN and the SVM have one each and Naive Bayes three.","31 of the 54 scores are above 90%, against 44 in Table 2. Decision trees, random forests and kNN account for 25 of their 27. The ANN has two, the SVM one and Naive Bayes three. The outcome does not depend on the ANN, as the other five classifiers give 29."),
(51,"""This outcome is fragile in both directions. On the dataset's cleaned recordings 41 of 54 are above 90%, which would be reproduced (at least 40), so the shortfall comes mostly from the artifacts, which the paper removed.""","""This outcome is sensitive to the choices made. On the dataset's cleaned recordings 39 of 54 are above 90%, one below the 40 that reproduced needs. That is again partially reproduced, but it is at the limit: with four other seeds of the ANN alone the count is 40 to 42, which would be reproduced. So most of the shortfall from the paper's 44 goes away with the artifacts, which the paper removed."""),
(51,"kNN falls and the count is 25, which would be not reproduced. The outcome rests on the reading e1 and on using the raw recordings.","kNN falls and the count is 25, which would be not reproduced. The outcome rests on the reading e1, and it is close to changing on the cleaned recordings."),
(61,"on the cleaned recordings eight of the outcomes above would differ (`cleaned_miltiadous_2021.ipynb` lists them)","on the cleaned recordings seven of the outcomes above would differ, and an eighth, `kfold-mostly-above-90`, comes to the limit of its criterion (`cleaned_miltiadous_2021.ipynb` lists them)"),
(61,"run on half the pairs and on three of ten folds, whose accuracies can move by a point or two between machines with the same seed (the attempt record gives the size).","run on half the pairs and on three of ten folds, under one seed here. Its results depend on small changes: with other seeds its 10-fold accuracies on the cleaned recordings move by 4 to 12 points (`cleaned_miltiadous_2021.ipynb`). That is enough to move the count there across its limit, but it cannot change the count on the raw recordings enough to change that outcome."),
(61,"which another","which another") if False else (61,"**How the analysis differs","**How the analysis differs"),
]); save(M,nb)
R='readings_miltiadous_2021.ipynb'
nb=sub(R,[
(7,'''proposed("RF", "FTD/CN", 79.2, 93.4, forest)\n''','''proposed("RF", "FTD/CN", 79.2, 93.4, forest)
fine = pd.DataFrame({k: {"spec_a": wf.summary(v)["spec_a"], "spec_b": wf.summary(v)["spec_b"]} for k, v in forest.items()}).T
fine["(a) in range"], fine["(b) in range"] = fine.spec_a <= 83 * 1.1, fine.spec_b <= 83 * 1.1
print("\\nspecificity to three decimals, against the upper limit of Table 4, 83 plus 10% (91.3):")
print(fine.round(3).to_string())
'''),
(8,"With the main reading it is 91.3 to 92.0 averaged over iterations, at or above the limit, and the sensitivity is far too low in every row.","With the main reading it is above the limit under all five seeds, though under seed + 2000 only by 0.016 points (91.316, against 92.041 under the claim's seed), so the seed does not change that outcome but comes close. The sensitivity is far too low in every row."),
(13,"below the 27 that partially reproduced needs, so `kfold-mostly-above-90` would be not reproduced under both.","below the 27 that partially reproduced needs, so `kfold-mostly-above-90` would be not reproduced under both. The ANN has one of the 25 and was run under one seed; it would need three to change that."),
(14,"`epoch-length-5s` also depends on the energy measure (its own notebook).","`epoch-length-5s` also depends on the energy measure and on the derivation (its own notebook)."),
(14,"No outcome changes with the seed.","No outcome changes under the five seeds run here, which leave out the ANN. The closest is `table4-ftdcn-random-forests`, where one seed puts the specificity 0.016 points above the limit."),
(14,"m1 completes the double banana with its first midline derivation; nothing in the paper settles it.","m1 completes the double banana with its first midline derivation, and is the claims file's first reading; nothing in the paper settles it."),
]); save(R,nb)
C='cleaned_miltiadous_2021.ipynb'
nb=sub(C,[
(6,"random forests second and decision trees fourth,","random forests second and decision trees third,"),
(7,'''print(f"{time.time() - t0:.0f} s; notebook {(time.time() - started) / 60:.1f} min")''','''print(f"{time.time() - t0:.0f} s")'''),
(8,"41 of the 54 scores are above 90%, close to the paper's 44 and above the 40 the claim asks for, against 30 on the raw recordings. The SVM has 7 of 9 and the ANN 5 of 9.","39 of the 54 scores are above 90%, against 31 on the raw recordings and 44 in the paper. Reproduced needs 40, so by the criterion this is partially reproduced, as on the raw recordings, but it is at the limit. The other five classifiers have 36, and the ANN 3 of 9 under the claim's seed and 4 to 6 under four other seeds, which gives 40 to 42 in all and would be reproduced. The ANN's accuracy moves by 4 to 12 points between seeds. The SVM has 7 of 9."),
(9,"| kfold-mostly-above-90 | partially reproduced | reproduced |","| kfold-mostly-above-90 | partially reproduced | partially reproduced, at the limit (reproduced with four other seeds of the ANN) |"),
(9,"Eight of these thirteen outcomes depend on the artifacts. The two","Seven of these thirteen outcomes would differ on the cleaned recordings, and `kfold-mostly-above-90` is at its limit there. The two"),
])
cell={"cell_type":"code","execution_count":None,"metadata":{"tags":["cleaned-kfold-ann-seeds"]},"outputs":[],"source":'''# The count above 90% is next to its limit of 40, so the ANN, the classifier that varies most, is run under all five seeds.
t0 = time.time()
rest = int((kf.drop(index="ANN", level=1) > 90).sum().sum())
rows = {k: {} for k in range(5)}
for p in PROBLEMS:
    got = wf.kfold(tables[p], ["ANN"], {"ANN": [seed("table2-kfold-accuracies", k) for k in range(5)]}, use={"ANN": range(3)})
    for k in range(5):
        rows[k][p] = np.array(wf.scores(got["ANN", seed("table2-kfold-accuracies", k)]), float)
print("ANN, first three folds, accuracy (%) and scores above 90% under five seeds; the other five classifiers under the claim's seed:")
print(pd.DataFrame({f"+{k}000": {**{p: r[p][0] for p in PROBLEMS}, "ANN above 90%, of 9": sum((v > 90).sum() for v in r.values()),
                                 "all six, of 54": rest + sum((v > 90).sum() for v in r.values())} for k, r in rows.items()}).T.round(1).to_string())
print("the other five classifiers:", rest, "of 45")
print(f"{time.time() - t0:.0f} s; notebook {(time.time() - started) / 60:.1f} min")'''.splitlines(True)}
if 'id' in nb['cells'][7]: cell['id']='cleaned-ann-seeds'
nb['cells'].insert(8,cell); save(C,nb)
L='epoch_length_miltiadous_2021.ipynb'
nb=sub(L,[
(8,"(65.57 against 64.46, and 81.43 against 80.62)","(65.89 against 64.39, and 81.21 against 80.58)"),
(8,"The outcome also rests on the reading e1.","The outcome also rests on the readings e1 and m1."),
(8,"With m2 and e2, 10 s is ahead of 5 s for both results. (b) and (c) were not run under these readings, nor (a)","With m2 and with e2, 10 s is ahead of 5 s for both results (72.34% against 70.76% and 70.85% against 70.07% with m2; 75.45% against 72.68% and 70.83% against 69.81% with e2). Reading (a) then gives neither result, which would make the claim not reproduced unless 5 s were the highest in (b) or (c). (b) and (c) were not run under m2, e2 or e3, for time, so this was not settled. The readings therefore point both ways. (a) was also not run"),
(9,"resting on the reading e1 of band energy.","resting on the reading e1 of band energy and on Fz-Cz as the 17th derivation (m1)."),
]); save(L,nb)
E
for f in *.ipynb; do cp $f $TMPDIR/bak_$f; done
python3 - <<'E'
import json,glob
for n in glob.glob('*.ipynb'):
    s=open(n).read(); nb=json.loads(s)
    for k in (dict(indent=1,ensure_ascii=False),dict(indent=1,ensure_ascii=True)):
        print(n,json.dumps(nb,**k)+"\n"==s, nb['nbformat_minor'],'id' in nb['cells'][0])
E
python3 $TMPDIR/edit.py && git diff --stat && grep -n "41 of\|[Ee]ight\|30 of\|fourth\|64\.0\|69\.4" *.ipynb README.md
python3 $TMPDIR/show.py reproduce_miltiadous_2021.ipynb 0 11; python3 $TMPDIR/show.py epoch_length_miltiadous_2021.ipynb 0 8
```

```
entries/miltiadous-2021/wekafit.py | 6 ++++++
 1 file changed, 6 insertions(+)
epoch_length_miltiadous_2021.ipynb True 5 True
epoch_length_miltiadous_2021.ipynb True 5 True
pairs_miltiadous_2021.ipynb True 5 True
pairs_miltiadous_2021.ipynb True 5 True
readings_miltiadous_2021.ipynb True 5 True
readings_miltiadous_2021.ipynb True 5 True
cleaned_miltiadous_2021.ipynb True 5 True
cleaned_miltiadous_2021.ipynb True 5 True
reproduce_miltiadous_2021.ipynb True 5 True
reproduce_miltiadous_2021.ipynb False 5 True
 .../miltiadous-2021/cleaned_miltiadous_2021.ipynb  | 36 +++++++++++++++++++---
 .../epoch_length_miltiadous_2021.ipynb             |  6 ++--
 .../miltiadous-2021/readings_miltiadous_2021.ipynb | 12 +++++---
 .../reproduce_miltiadous_2021.ipynb                | 23 ++++++++------
 entries/miltiadous-2021/wekafit.py                 |  6 ++++
 5 files changed, 62 insertions(+), 21 deletions(-)
readings_miltiadous_2021.ipynb:342:    "**Result: seeds and readings in 10-fold validation.** Over five seeds the AD/CN accuracies on ten folds move by 0.2 points or less, and those on two folds by about 2. The count above 90% is 29 or 30 of these 45 scores. For AD/CN random forests are 0.82 to 0.96 points behind kNN, within the 1 point that the criterion for Table 2 allows, under all five seeds, and further behind in the other two problems, so the order holds in one problem of three each time. With Cz-Pz (m2) the AD/CN gap is 1.1 points and the order holds in none.\n",
reproduce_miltiadous_2021.ipynb:455:    "> Ten of them were from AD patients, ten from FTD patients, and eight were from healthy age-matched adults that formed the \"control\" group (CN). The mean ages were 70.5, 67.5, and 68.5 for the AD, FTD, and CN groups, respectively\n",
[... 12 more lines not kept]
```

**Agent**

Before committing to the long run, I'm smoke-testing every code cell with stubbed classifiers, and updating the README and run times.

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry/entries/miltiadous-2021
python3 - <<'E'
s=open('README.md').read()
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
r('''than the paper's, 41 of 54 ten-fold scores exceed 90% (30 on the raw ones) and eight outcomes would differ. The two
results the paper proposes would not.''','''than the paper's, 39 of 54 ten-fold scores exceed 90% (31 on the raw ones) and seven outcomes would differ. An eighth,
"almost all 10-fold scores are above 90%", is at its limit there: it needs 40, and four other seeds of the ANN give 40 to
42. The two results the paper proposes would not differ.''')
r("Checks made on the data: checksums, sampling rate, channels, recording lengths against the sidecars and the\nREADME,","Checks made on the data: checksums, sampling rate, channels, recording lengths against all 88 sidecars and against the\nREADME,")
r("recordings. About 20 minutes.","recordings, and the ANN's\n  10-fold count there under five seeds. About 35 minutes.")
r("epoch length. About 25 minutes.","epoch length. About 30 minutes.")
r("readings of band energy. About 40 minutes.","readings of band energy. About 45 minutes.")
open('README.md','w').write(s)
e=open('entry.yaml').read()
for a,b in ((24,27),(39,45),(8,10),(21,34),(23,28)):
    assert e.count(f"runtime_minutes: {a}\n")==1,a; e=e.replace(f"runtime_minutes: {a}\n",f"runtime_minutes: X{b}\n")
open('entry.yaml','w').write(e.replace(": X",": "))
E
cat > $TMPDIR/dev/smoke.py <<'E'
import json,sys,os
os.environ["MPLBACKEND"]="Agg"
d=sys.argv[1]; n=sys.argv[2]; sys.path.insert(0,d)
import numpy as np, ahepa, wekafit as wf
rng=np.random.default_rng(0)
f=lambda: rng.integers(50,200,(2,2)).astype(float)
wf.lopo=lambda t,names,pairs,seeds,epochs=500:{(a,s):np.stack([f() for _ in pairs]) for a in names for s in seeds[a]}
real=wf.kfold
wf.kfold=lambda t,names,seeds,epochs=500,folds=10,use=None:{(a,s):f()*(10 if rng.random()>.5 else 1) for a in names for s in seeds[a]}
g={}
for i,c in enumerate(json.load(open(f"{d}/{n}"))['cells']):
    if c['cell_type']=='code':
        if n.startswith('repro') and i in (13,14): continue
        print(f"--[{i}]"); exec(''.join(c['source']),g)
print("SMOKE OK")
E
for n in reproduce readings cleaned pairs epoch_length; do (cd $TMPDIR && venv/bin/python dev/smoke.py ~/work/encore-registry/encore-registry/entries/miltiadous-2021 ${n}_miltiadous_2021.ipynb > dev/$n.smoke 2>&1) & done; wait
rm -rf __pycache__; tail -n 4 $TMPDIR/dev/*.smoke; grep -n "all sidecars\|In total\|whatever the ANN" $TMPDIR/dev/reproduce.smoke | cut -c1-900; grep -A14 "three decimals" $TMPDIR/dev/readings.smoke; grep -A9 "under five seeds; the" $TMPDIR/dev/cleaned.smoke; date -u
```

```
==> /tmp/claude-1001/dev/cleaned.smoke <==
+4000   42.0    39.9    36.6                  0.0             0.0
the other five classifiers: 0 of 45
0 s; notebook 3.1 min
SMOKE OK

==> /tmp/claude-1001/dev/epoch_length.smoke <==
     e2         53.94          53.57         52.03          48.83           NaN           NaN
     e3         50.58          49.22         52.29          54.64         48.33         49.44
1 s; notebook 4.2 min
SMOKE OK

==> /tmp/claude-1001/dev/pairs.smoke <==
2       50.8  57.2  48.9  55.8  53.9   49.0  47.8  49.7  49.0  50.6   49.1  49.4  51.2  51.4  54.3
mean: {('AD/CN', 'J48'): 51.0, ('AD/CN', 'RF'): 52.9, ('AD/CN', 'SVM'): 48.5, ('AD/CN', 'NB'): 52.6, ('AD/CN', 'kNN'): 53.4, ('FTD/CN', 'J48'): 48.8, ('FTD/CN', 'RF'): 47.5, ('FTD/CN', 'SVM'): 50.7, ('FTD/CN', 'NB'): 48.4, ('FTD/CN', 'kNN'): 50.8, ('AD/FTD', 'J48'): 49.9, ('AD/FTD', 'RF'): 48.4, ('AD/FTD', 'SVM'): 49.2, ('AD/FTD', 'NB'): 49.9, ('AD/FTD', 'kNN'): 52.6}
1 s; notebook 3.1 min
SMOKE OK

==> /tmp/claude-1001/dev/readings.smoke <==
scores above 90%, of 9 per classifier: {'J48': 0, 'RF': 0, 'ANN': 0, 'SVM': 0, 'NB': 0, 'kNN': 0} ; in all 0 of 54
[... 38 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; setsid nohup sh -c 'sleep 25; date > '$TMPDIR'/alive' >/dev/null 2>&1 & sleep 1; echo started; cd ~/work/encore-registry/encore-registry; python3 tools/entry.py check entries/miltiadous-2021 | tail -5
```

**Agent calls Bash**

```bash
sleep 30; cat $TMPDIR/alive; pgrep -af "sleep 25"; date -u
```

```
started
0 error(s)
```

```
cat: /tmp/claude-1001/alive: No such file or directory
2 /bin/bash -c exec 3<&- || exit 126; source /home/runner/.claude/shell-snapshots/snapshot-bash-oheknqkbmakl.sh 2>/dev/null || true && export TMPDIR=/tmp/claude-1001 && \builtin shopt -u extglob failglob 2>/dev/null || true && { \builtin unalias -- 'which'; \builtin unset -f -- 'which'; } >/dev/null 2>&1 || true && { \builtin unalias -- 'unsetenv'; \builtin unset -f -- 'unsetenv'; } >/dev/null 2>&1 || true && { 'eval' 'case ":${LD_LIBRARY_PATH:-/}:" in *[:\;[:cntrl:]][!/]*) __cc_lib_rest="${LD_LIBRARY_PATH}:"; __cc_lib_kept=; __cc_lib_drop=; while :; do case "$__cc_lib_rest" in '"'"''"'"') break;; esac; __cc_lib_size=${#__cc_lib_rest}; __cc_lib_entry="${__cc_lib_rest%%[:;[:cntrl:]]*}"; __cc_lib_rest="${__cc_lib_rest#"$__cc_lib_entry"?}"; case $((${#__cc_lib_rest} < __cc_lib_size)) in 0*) __cc_lib_drop=1; break;; esac; case "$__cc_lib_entry" in /*|'"'"'$ORIGIN'"'"'|'"'"'$ORIGIN/'"'"'*|'"'"'${ORIGIN}'"'"'|'"'"'${ORIGIN}/'"'"'*) __cc_lib_kept="${__cc_lib_kept:+${__cc_lib_kept}:}$__cc_lib_entry";; *) __cc_lib_drop=1;; esac; done; case "$__cc_lib_drop" in '"'"''"'"') ;; *) ( LD_LIBRARY_PATH= ) 2>/dev/null && LD_LIBRARY_PATH="${__cc_lib_kept:-/dev/null/none}";; esac; unset -v __cc_lib_rest __cc_lib_kept __cc_lib_entry __cc_lib_size __cc_lib_drop;; esac' 2>/dev/null || :; } && { { \builtin test -x /home/runner/.claude/rm-guard/b1cbc5f347543a03701354923cd95344/rm && PATH="/bin:${PATH-}" /home/runner/.claude/rm-guard/b1cbc5f347543a03701354923cd95344/rm -f >/dev/null && \builtin test -x /bin/sh && \builtin export PATH=/home/runner/.claude/rm-guard/b1cbc5f347543a03701354923cd95344"${PATH:+:$PATH}" && \builtin shopt -s checkhash; } 2>/dev/null || :; } && eval 'sleep 30; cat $TMPDIR/alive; pgrep -af "sleep 25"; date -u' < /dev/null && pwd -P >| /tmp/claude-1001/cwd-0a72
Sat Dec 26 23:28:23 UTC 2026
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; python3 - <<'E'
n='entries/miltiadous-2021/cleaned_miltiadous_2021.ipynb'; s=open(n).read()
import json
nb=json.loads(s); c=nb['cells'][8]; t=''.join(c['source'])
def r(a,b):
    global t
    assert t.count(a)==1,a; t=t.replace(a,b)
r('rows = {k: {} for k in range(5)}\n','rows = {k: {} for k in range(5)}   # seed + 0000 is the run above\n')
r('for k in range(5)]}, use={"ANN": range(3)})\n    for k in range(5):\n','for k in range(1, 5)]}, use={"ANN": range(3)})\n    rows[0][p] = kf.loc[(p, "ANN")].to_numpy(float)\n    for k in range(1, 5):\n')
c['source']=t.splitlines(True); open(n,'w').write(json.dumps(nb,indent=1,ensure_ascii=False)+"\n"); print(t)
E
(cd $TMPDIR && venv/bin/python dev/smoke.py ~/work/encore-registry/encore-registry/entries/miltiadous-2021 cleaned_miltiadous_2021.ipynb | tail -12); rm -rf entries/miltiadous-2021/__pycache__
for part in A B; do d=$TMPDIR/part$part/miltiadous-2021; mkdir -p $d; cp -r entries/miltiadous-2021/. $d/; done
python3 - <<'E'
import yaml,os
for part,keep in (("A",("reproduce","readings","pairs")),("B",("cleaned","epoch"))):
    p=f"{os.environ['TMPDIR']}/part{part}/miltiadous-2021/entry.yaml"; e=yaml.safe_load(open(p)); e["notebooks"]=[n for n in e["notebooks"] if n["path"].startswith(keep)]; yaml.safe_dump(e,open(p,"w")); print(part,[n["path"] for n in e["notebooks"]])
E
sed -n 732,795p tools/entry.py; date -u
```

```
# The count above 90% is next to its limit of 40, so the ANN, the classifier that varies most, is run under all five seeds.
t0 = time.time()
rest = int((kf.drop(index="ANN", level=1) > 90).sum().sum())
rows = {k: {} for k in range(5)}   # seed + 0000 is the run above
for p in PROBLEMS:
    got = wf.kfold(tables[p], ["ANN"], {"ANN": [seed("table2-kfold-accuracies", k) for k in range(1, 5)]}, use={"ANN": range(3)})
    rows[0][p] = kf.loc[(p, "ANN")].to_numpy(float)
    for k in range(1, 5):
        rows[k][p] = np.array(wf.scores(got["ANN", seed("table2-kfold-accuracies", k)]), float)
print("ANN, first three folds, accuracy (%) and scores above 90% under five seeds; the other five classifiers under the claim's seed:")
print(pd.DataFrame({f"+{k}000": {**{p: r[p][0] for p in PROBLEMS}, "ANN above 90%, of 9": sum((v > 90).sum() for v in r.values()),
                                 "all six, of 54": rest + sum((v > 90).sum() for v in r.values())} for k, r in rows.items()}).T.round(1).to_string())
print("the other five classifiers:", rest, "of 45")
print(f"{time.time() - t0:.0f} s; notebook {(time.time() - started) / 60:.1f} min")
0 s
--[8]
ANN, first three folds, accuracy (%) and scores above 90% under five seeds; the other five classifiers under the claim's seed:
       AD/CN  FTD/CN  AD/FTD  ANN above 90%, of 9  all six, of 54
+0000   60.3    49.4    67.7                  0.0             0.0
+1000   38.6    42.0    64.0                  0.0             0.0
[... 73 more lines not kept]
```

**Agent**

Updating the record first, so everything is consistent before the long run.

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; cat > $TMPDIR/rec.py <<'E'
import yaml,sys
F='attempts/miltiadous-2021-01.yaml'; src=open(F).read(); d=yaml.safe_load(src)
dump=lambda d: yaml.safe_dump(d,sort_keys=False,allow_unicode=True,width=120)
print('roundtrip identical:',dump(d)==src)
O={o['claim']:o for o in d['outcomes']}
def r(c,a,b,key='notes'):
    assert O[c][key].count(a)==1,(c,a); O[c][key]=O[c][key].replace(a,b)
def dev(c,a,b):
    hit=[i for i,x in enumerate(O[c]['deviations']) if a in x]; assert len(hit)==1,(c,a,hit)
    O[c]['deviations'][hit[0]]=O[c]['deviations'][hit[0]].replace(a,b)
# epoch length
r('epoch-length-5s','(b) gives 64.46% with 5 s and 65.57% with 10 s, and (c) 80.62% and 81.43%','(b) gives 64.39% with 5 s and 65.89% with 10 s, and (c) 80.58% and 81.21%')
r('epoch-length-5s','With m2 and e2, 10 s is ahead of 5 s for both. The questions for the authors are how band energy was computed and which accuracy decided.',
 'With m2 (72.3% against 70.8%, and 70.9% against 70.1%) and with e2 (75.5% against 72.7%, and 70.8% against 69.8%), 10 s is ahead of 5 s for both. Reading (a) then gives neither result, which would make the claim not reproduced unless 5 s were the highest in (b) or (c), and those were not run under m2 or e2. The questions for the authors are how band energy was computed, which 17 derivations were used and which accuracy decided.')
dev('epoch-length-5s','The derivations are computed from','Assumption. The derivations are computed from')
M1=' Fz-Cz is assumed because it is the first midline derivation of the double banana and the first reading of the claims file; nothing in the paper settles it.'
dev('epoch-length-5s','Cz-Pz (m2) is the other reading.','Cz-Pz (m2) is the other reading.'+M1)
dev('table4-ftdcn-random-forests','Cz-Pz (m2) is the other reading.','Cz-Pz (m2) is the other reading.'+M1)
# trees
r('lopo-adcn-decision-trees','it is 74.4% (standard error 1.2), an estimate of p1, and on','it is 74.4% (standard error 1.2), an estimate of p1. The four pairings behind that mean give 71.4% to 76.6%, and the lowest is below 72.7%, so p1 in full could fall outside tolerance. It is 75.0% on')
r('lopo-adcn-decision-trees','75.0% on the cleaned recordings 75.0%.','75.0% on the cleaned recordings.')
r('lopo-adcn-ranking','ANN 69.5%','ANN 69.7%')
r('lopo-adcn-ranking','decision trees fourth (75.0%)','decision trees third (75.0%)')
r('lopo-ftdcn-ranking','ANN 64.0% (every second pair)','ANN 65.5% (every second pair)')
r('lopo-adftd-low-accuracy','53.6% for AD/FTD, 69.4% for AD/CN and 69.6% for FTD/CN','53.7% for AD/FTD, 69.5% for AD/CN and 69.9% for FTD/CN')
r('lopo-adftd-low-accuracy','20.6 (ANN)','21.2 (ANN)')
r('lopo-adftd-ftd-called-ad','ANN 64.0%','ANN 61.3%')
r('table4-ftdcn-random-forests','Neither value is within tolerance under any of the five seeds.','Neither value is within tolerance under any of the five seeds. The specificity under reading (a) is 92.0%, 91.5%, 91.3%, 91.4% and 91.6%. The third is 91.316%, 0.016 points above the limit of 91.3, so the outcome comes close to partially reproduced under that seed.')
k='kfold-mostly-above-90'
r(k,'30 of 54 scores are above 90% (9 accuracies, 10 sensitivities, 11 specificities)','31 of 54 scores are above 90% (9 accuracies, 10 sensitivities, 12 specificities)')
r(k,'SVM 1, ANN 1. Without the ANN five seeds give 29 or 30 of 45.','SVM 1, ANN 2. Without the ANN five seeds give 29 or 30 of 45, so nothing the ANN gives can bring the count out of 27 to 39.')
r(k,'The outcome is fragile in both directions. With e2 or e3','With e2 or e3')
r(k,"it is 41 of 54, which would be reproduced, so uncleaned artifacts explain most of the shortfall, and","it is 39 of 54, one below the 40 needed for reproduced. That is partially reproduced again, but at the limit, as four other seeds of the ANN alone give 40 to 42. Uncleaned artifacts therefore explain most of the shortfall, and")
dev(k,'would make the outcome reproduced.',"give the same outcome under the claim's seed (39 of 54) and would make it reproduced under four other seeds of the ANN (40 to 42).")
old_ann=[x for x in O[k]['deviations'] if x.startswith('The ANN is a compiled port')][0]
new_ann=("The ANN is a compiled port of Weka's MultilayerPerceptron, run in single precision. After all 500 passes on about 1,000 to 1,200 epochs it gives Weka's answer for 98.1% to 99.4% of the test epochs. "
 "It was run on every second pair of held-out participants (every third on the cleaned recordings) and on the first three of the ten folds, for time, and under one seed, except in 10-fold validation on the cleaned recordings, where five seeds were run. "
 "Of the other readings it was run under e2 and e3 only, in 10-fold validation. Its results depend on small changes. Over the five seeds its 10-fold accuracies on the cleaned recordings move by 4 to 12 points. "
 "In the runs reviewed in rounds 1 and 2 it was compiled for whichever processor ran it, and the same seeds gave different numbers on different machines. It is now compiled for one fixed instruction set, which gives the same numbers on other x86 processors.")
for o in d['outcomes']:
    if 'deviations' in o: o['deviations']=[new_ann if x==old_ann else x for x in o['deviations']]
fd=d['findings']
def f(n,a,b):
    assert fd[n]['statement'].count(a)==1,a; fd[n]['statement']=fd[n]['statement'].replace(a,b)
f(1,"do much worse on the raw files than on the cleaned ones in derivatives/.","do much worse on the raw files than on the cleaned ones in derivatives/ (shown by the 10-fold tables of cleaned_miltiadous_2021.ipynb, cell cleaned-kfold, and of reproduce_miltiadous_2021.ipynb).")
f(2,"(AD maximum 21.3 against 21.5 min, total 485.5 against 490.1 min)","(for AD, maximum 21.3 against 21.5 min and total 485.5 against 490.1 min; the lengths of the cleaned files are in the sanity cell of cleaned_miltiadous_2021.ipynb)")
n=[i for i,x in enumerate(fd) if 'Eight outcomes would differ' in x['statement']][0]
f(n,"Eight outcomes would differ","Seven outcomes would differ"); f(n,"table4-ftdcn-random-forests, kfold-mostly-above-90, table2","table4-ftdcn-random-forests, table2")
f(n,"knn-adcn-kfold-inflation).","knn-adcn-kfold-inflation), and kfold-mostly-above-90 comes to the limit of its criterion there.")
print('eighth finding is number',n+1)
v1=d['verifications'][0]
def rv(a,b):
    assert v1['reviewed'].count(a)==1,a; v1['reviewed']=v1['reviewed'].replace(a,b)
rv("It found no misquotation in the claims file, so no question was put to a reader.","It found no misquotation in the claims file, only the issues it raised on a2 (a forced departure from the paper, not something its text allows) and e1 (the text is closest to e3). Neither is a misreading by the claims file, so no question was put to a reader.")
rv("and 2 s in the epoch-length averages.","and 2 s in the epoch-length averages. The ANN on the cleaned recordings used every third pair and three of the ten folds.")
rv("to match its numbers. No code changed.","to match its numbers, and no code changed. Round 2 found that this text did not match the outputs it was given for the ANN.")
R1={x['claim']:x for x in v1['results']}
def rr(c,a,b):
    assert R1[c]['response'].count(a)==1,a; R1[c]['response']=R1[c]['response'].replace(a,b)
rr(k,"(41 of 54, reproduced)","(39 of 54, just short of reproduced; this reply first gave 41, from another run of the ANN)")
rr(k,"The main count is now 30,","The main count is now 31,"); rr(k,"The conclusion now states the fragility in both directions.","The conclusion states what the readings and the cleaned recordings do to the count.")
A='Yes. '
res=[
('table1-cohort','blocked','The verifier agrees and names no assumption.','No change.'),
('epoch-length-5s','partially_reproduced','e1 is stated and reasonable. m1 should be marked too. In epoch cell 7, 10 s beats 5 s for both results under m2 and under e2. Reading (a) then gives neither result, so the claim would be not_reproduced unless (b) or (c) favoured 5 s. Those were not run under m2 or e2. The conclusion and the notes report the numbers but never state this consequence.',
 'Marked m1 as an assumption, with its reason. The conclusion, the summary and the notes now say that m2 and e2 point to not reproduced and that (b) and (c), not run under them for time, could still change that. Corrected the four means of (b) and (c).'),
('lopo-adcn-decision-trees','reproduced','Agrees (76.0), with no assumption needed. One of the four shifts gives 71.4, below 72.7. The pairs notebook discloses the range and the risk for full p1. The record gives only the mean and its standard error.','Added the range of the four pairings and the risk for p1 in full to the notes.'),
('lopo-ftdcn-random-forests','not_reproduced','Agrees (77.7), with no assumption needed.','No change.'),
('lopo-adcn-ranking','partially_reproduced','a2 is stated and reasonable. The text calls decision trees fourth on the cleaned AD/CN recordings and they are third, still not reproduced. The record gives the ANN 69.5% where 69.7% is printed.','Corrected both, in the notebooks and the notes.'),
('lopo-ftdcn-ranking','partially_reproduced','a2 and m1 are stated. m1 is admitted to be arbitrary. The record gives the ANN 64.0% where 65.5% is printed.','Corrected the ANN value. m1 is kept as an assumption. It is the first reading of the claims file, and the notes say that m2 would make the outcome not reproduced.'),
('lopo-adftd-low-accuracy','partially_reproduced','Agrees, with no assumption needed. The text gives means of 53.6, 69.4 and 69.6 where 53.7, 69.5 and 69.9 are printed, and an ANN SD of 20.6 where 21.2 is printed.','Corrected the means and the SD.'),
('lopo-adftd-ftd-called-ad','partially_reproduced','a2 is stated and reasonable. The text gives the ANN 64.0% where 61.3% is printed.','Corrected the ANN value.'),
('table4-adcn-decision-trees','reproduced','Agrees, given the quoted rule. e1 is stated. e3, closest to the text, also passes.','No change.'),
('table4-ftdcn-random-forests','not_reproduced','Agrees, given the quoted rule. a2, m1, e1 and w1 are stated, but m1 has no reason here. m2, e2, e3, w2, w3 and the cleaned files each give partial. Seed +2000 prints a specificity of 91.3 against a limit of 91.3. One decimal cannot show which side it falls on. If inside, that seed gives partially reproduced.',
 'Gave the reason for m1. The second notebook now prints the specificity to three decimals. Under seed +2000 it is 91.316, outside the limit of 91.3, so all five seeds give not reproduced, and the text says how close that seed comes.'),
('table4-other-pairs','partially_reproduced','Agrees, with no assumption needed.','No change.'),
(k,'partially_reproduced','Agrees (31 of 54 printed). e1 is valid (25 of 54 with e2 or e3). The stated effect of a2 is not supported. Cleaned cell 7 prints 39 of 54, with 3 of 9 for the ANN. The criterion needs 40, so the cleaned files give partially reproduced, not reproduced. The cleaned count is 39 in one run and 41 in another, on either side of the limit. The honest statement is that it sits at the limit and depends on the ANN run.',
 'Corrected the count to 39 and the number of outcomes that differ to seven in every notebook, the README and this record. Found the cause of the two counts, which is that the ANN was compiled for the processor it ran on, and fixed the instruction set. Added the ANN under five seeds on the cleaned recordings, which gives 39 to 42 of 54, so the text says that the count is at the limit there. The raw count is corrected to 31, and the notebook prints that the ANN cannot change that outcome.'),
('table2-kfold-accuracies','partially_reproduced','a2 and m1 are stated. The AD/CN margin is 0.93 against 1.','No change.'),
('kfold-exceeds-lopo','partially_reproduced','a2 is stated and reasonable.','No change.'),
('knn-adcn-kfold-inflation','reproduced','Agrees, given the quoted rule. a2 and e1 are stated. e2, e3 and the cleaned files each give partial.','No change.'),
]
res[0]=('table1-cohort','blocked','Agrees with blocked. No assumption.','No change.')
d['verifications']=d['verifications'][:1]+[{'date':'2026-12-26','kind':'agent','by':v1['by'],
 'reviewed':("The full executed notebooks of the round-1 revision with their conclusions, the helper modules, the claims file, the README and this record, with the paper's text. It did not download recordings or re-run the notebooks. "
 "Its report is transcripts/miltiadous-2021/verifier-2-report.md. It agreed with all 15 outcomes and found no place where the claims file misreads the paper, so no question was put to a reader. No finding is rated critical, and it would not raise any to it, so there are no findings to list for this round. "
 "Its main problem was that the ANN-dependent text described a different run from the one printed. In reply the ANN was made repeatable between processors, every number it named was corrected, and no outcome was changed or proposed. "
 "Also added are the ANN under five seeds in 10-fold validation on the cleaned recordings, the specificities of random forests for FTD/CN to three decimals, the recording lengths against all 88 sidecars, and the README's total recording lengths. "
 "Its remaining points are answered here. The wording on how far the ANN repeats now gives its spread over seeds in 10-fold validation, and the findings on artifacts and on the README name the cells that show their details. "
 "Not run, for time, are (b) and (c) of the epoch-length claim under m2 and e2, and the ANN under other seeds outside the cleaned 10-fold runs."),
 'results':[{'claim':c,'agrees':True,'outcome':o,'reason':a,'response':b} for c,o,a,b in res]}]
assert len(res)==15 and all(O[c]['outcome']==o for c,o,_,_ in res)
out=dump(d); open(F,'w').write(out)
import re; print('dash/rather:',re.findall(r'—|\brather\b',out))
E
python3 $TMPDIR/rec.py && git diff attempts | grep '^[-+]' | cut -c1-160 | head -60; python3 tools/entry.py check entries/miltiadous-2021; grep -n "—\|rather" entries/miltiadous-2021/*.{ipynb,md,py,yaml}|cut -c1-150; date -u
```

```
roundtrip identical: False
eighth finding is number 8
dash/rather: []
--- a/attempts/miltiadous-2021-01.yaml
+++ b/attempts/miltiadous-2021-01.yaml
-  notes: The dataset gives no key to the paper's 28 participants. None of the 378,378 groups of 6 men and 4 women among
-    the 23 FTD participants has the age and MMSE of Table 1 as printed (1 has with three times the rounding error), and
-    no control recording is as long as the paper's (at most 17.0 min against 20 to 23), though 358 groups of controls
-    fit in age and sex. For AD 6 groups fit. A second reason is metadata_insufficient, as no identifier links the two
-    samples. The 88 participants have mean ages of 66.4 (AD), 63.7 (FTD) and 67.9 (CN) and mean MMSE of 17.8, 22.2 and
-    30, which do not settle the claim.
+  notes: The dataset gives no key to the paper's 28 participants. None of the 378,378 groups of 6 men and 4 women among the
+    23 FTD participants has the age and MMSE of Table 1 as printed (1 has with three times the rounding error), and no control
+    recording is as long as the paper's (at most 17.0 min against 20 to 23), though 358 groups of controls fit in age and
+    sex. For AD 6 groups fit. A second reason is metadata_insufficient, as no identifier links the two samples. The 88 participants
+    have mean ages of 66.4 (AD), 63.7 (FTD) and 67.9 (CN) and mean MMSE of 17.8, 22.2 and 30, which do not settle the claim.
-  notes: Reading (a), decision trees for AD/CN are most accurate with 5 s (73.0%, against 70.4% with 2 s and 71.9% with
-    10 s), but random forests for FTD/CN are most accurate with 10 s (70.3%, against 69.8% with 5 s and 68.4% with 2
-    s). Over all 18 pairs of classifier and problem, (b) gives 64.46% with 5 s and 65.57% with 10 s, and (c) 80.62% and
-    81.43%. 5 s is highest for one of the two results in (a) and in neither (b) nor (c). The differences are small, in
[... 45 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; git show HEAD:attempts/miltiadous-2021-01.yaml > $TMPDIR/orig.yaml; python3 - <<'E'
import yaml,os
s=open(os.environ['TMPDIR']+'/orig.yaml').read(); d=yaml.safe_load(s)
import difflib
for w in range(110,125):
    o=yaml.safe_dump(d,sort_keys=False,allow_unicode=True,width=w); print(w,o==s,sum(a!=b for a,b in zip(o.splitlines(),s.splitlines())))
E
cp $TMPDIR/orig.yaml attempts/miltiadous-2021-01.yaml
python3 - <<'E'
import os
p=os.environ['TMPDIR']+'/rec.py'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
r("and the same seeds gave different numbers on different machines. It is now compiled for one fixed instruction set, which gives the same numbers on other x86 processors.","and the same seeds gave different numbers in different runs. It is now compiled for one fixed instruction set, so that other x86 processors should give the same numbers. This was checked by switching instruction sets on one machine, not on a second one.")
r(" It did not download recordings or re-run the notebooks. \"\n \"Its report"," \"\n \"Its report") if False else r("with the paper's text. It did not download recordings or re-run the notebooks. ","with the paper's text. ")
r("Found the cause of the two counts, which is that the ANN was compiled for the processor it ran on, and fixed the instruction set.","The two counts most likely come from the ANN being compiled for the processor it ran on, so its instruction set is now fixed.")
r("In reply the ANN was made repeatable between processors,","In reply the ANN was compiled for a fixed instruction set,")
open(p,'w').write(s)
for q in ('entries/miltiadous-2021/reproduce_miltiadous_2021.ipynb',):
    t=open(q).read(); a="so the same seeds give the same numbers on another x86 processor."; assert t.count(a)==1
    open(q,'w').write(t.replace(a,"so that the same seeds give the same numbers on another x86 processor."))
E
cp entries/miltiadous-2021/reproduce_miltiadous_2021.ipynb $TMPDIR/partA/miltiadous-2021/
```

```
110 False 725
111 False 726
112 False 717
113 False 713
114 False 711
115 True 0
116 False 678
117 False 683
118 False 687
119 False 705
120 False 700
121 False 700
122 False 702
123 False 686
124 False 686
```

**Agent**

Width 115 reproduces the file's formatting exactly, so the diff stays readable. Applying the record edits and starting part A of the full run.

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; sed -i 's/width=120/width=115/' $TMPDIR/rec.py && python3 $TMPDIR/rec.py && git diff --stat && python3 tools/entry.py check entries/miltiadous-2021 && date -u && python3 tools/entry.py run $TMPDIR/partA/miltiadous-2021 --output-dir $TMPDIR/outA --fresh; date -u
```

```
roundtrip identical: True
eighth finding is number 8
dash/rather: []
 attempts/miltiadous-2021-01.yaml                   | 311 +++++++++++++++------
 entries/miltiadous-2021/README.md                  |  14 +-
 .../miltiadous-2021/cleaned_miltiadous_2021.ipynb  |  37 ++-
 entries/miltiadous-2021/entry.yaml                 |  10 +-
 .../epoch_length_miltiadous_2021.ipynb             |   6 +-
 .../miltiadous-2021/readings_miltiadous_2021.ipynb |  12 +-
 .../reproduce_miltiadous_2021.ipynb                |  23 +-
 entries/miltiadous-2021/wekafit.py                 |   6 +
 8 files changed, 302 insertions(+), 117 deletions(-)
0 error(s)
Sat Dec 26 23:31:08 UTC 2026
Installed kernelspec registry-miltiadous-2021 in /tmp/claude-1001/outA/.venv/share/jupyter/kernels/registry-miltiadous-2021
pass  reproduce_miltiadous_2021.ipynb  (1576 s)
pass  readings_miltiadous_2021.ipynb  (2481 s)
pass  pairs_miltiadous_2021.ipynb  (516 s)
Sun Dec 27 00:47:27 UTC 2026
[This command modified 1 file you've previously read: attempts/miltiadous-2021-01.yaml. Call Read before editing.]
```

**Agent**

Part A passed in 76 minutes. I'll diff its outputs against the ones the verifier saw, then run part B.

**Agent calls Bash**

```bash
cd $TMPDIR; cat > cmp.py <<'E'
import json,sys,re,difflib
def outs(n):
    r={}
    for c in json.load(open(n))['cells']:
        if c['cell_type']=='code':
            k=(''.join(c['metadata'].get('tags',[])) or 'untagged')
            while k in r: k+="'"
            r[k]=''.join(''.join(o.get('text',[])) for o in c['outputs'] if o.get('name')!='stderr')
    return r
a,b=outs(sys.argv[1]),outs(sys.argv[2])
for k in b:
    for l in difflib.unified_diff(a.get(k,'').splitlines(),b[k].splitlines(),lineterm='',n=0):
        if l[:2] in('--','++','@@') or re.search(r'\d s$|\d s;|\bmin$|read in| in \d+ s',l): continue
        print(k,'|',l[:230])
E
X=~/work/encore-registry/encore-registry/executed/miltiadous-2021
for n in reproduce readings pairs; do echo "== $n"; python3 cmp.py $X/${n}_miltiadous_2021.ipynb outA/${n}_miltiadous_2021.ipynb; done
```

```
== reproduce
sanity | +all sidecars: durations within 1 s of the file's: 88 of 88 ; largest difference (s): 0.0
finding-readme | -['Concerning the AD groups, no dementia-related comorbidities have been reported. The average MMSE for the AD group was 17.75 (sd=4.5), for the FTD group was 22.17 (sd=8.22) and for the CN group was 30.', 'The recording montages 
finding-readme | +['Concerning the AD groups, no dementia-related comorbidities have been reported. The average MMSE for the AD group was 17.75 (sd=4.5), for the FTD group was 22.17 (sd=8.22) and for the CN group was 30.', 'The recording montages 
claim:kfold-mostly-above-90 | +without the ANN: 29 of 45, so whatever the ANN gives the count is 29 to 38 of 54 (partially reproduced is 27 to 39)
== readings
proposed-results | +specificity to three decimals, against the upper limit of Table 4, 83 plus 10% (91.3):
proposed-results | +                        spec_a  spec_b  (a) in range  (b) in range
proposed-results | +main (m1, e1)           92.041  92.266         False         False
proposed-results | +m2 Cz-Pz                90.371  90.649          True          True
proposed-results | +e2 FFT power            90.807  91.063          True          True
proposed-results | +e3 band-pass energy     90.579  90.843          True          True
proposed-results | +w2 8 backfitting folds  90.148  90.404          True          True
proposed-results | +w3 forest defaults      90.149  90.404          True          True
proposed-results | +main, seed + 1000       91.534  91.774         False         False
proposed-results | +main, seed + 2000       91.316  91.568         False         False
proposed-results | +main, seed + 3000       91.357  91.606         False         False
proposed-results | +main, seed + 4000       91.565  91.826         False         False
proposed-results | +
== pairs
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; python3 tools/entry.py run $TMPDIR/partB/miltiadous-2021 --output-dir $TMPDIR/outB --fresh; for n in cleaned epoch_length; do echo "== $n"; python3 $TMPDIR/cmp.py executed/miltiadous-2021/${n}_miltiadous_2021.ipynb $TMPDIR/outB/${n}_miltiadous_2021.ipynb; done; date -u
```

```
Installed kernelspec registry-miltiadous-2021 in /tmp/claude-1001/outB/.venv/share/jupyter/kernels/registry-miltiadous-2021
pass  cleaned_miltiadous_2021.ipynb  (2060 s)
pass  epoch_length_miltiadous_2021.ipynb  (1535 s)
== cleaned
cleaned-kfold-ann-seeds | +ANN, first three folds, accuracy (%) and scores above 90% under five seeds; the other five classifiers under the claim's seed:
cleaned-kfold-ann-seeds | +       AD/CN  FTD/CN  AD/FTD  ANN above 90%, of 9  all six, of 54
cleaned-kfold-ann-seeds | +the other five classifiers: 36 of 45
== epoch_length
Sun Dec 27 01:47:37 UTC 2026
```

**Agent**

Every existing number reproduced exactly, and the new outputs are in. Now I'm confirming that the ANN seed table and the source files match what was run, then putting the executed copies in place.

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; python3 $TMPDIR/show.py $TMPDIR/outB/cleaned_miltiadous_2021.ipynb 1 8,9,10 | grep -v "^$" | tail -45 | cut -c1-1200
rm -rf entries/miltiadous-2021/__pycache__
for p in A B; do diff -rq entries/miltiadous-2021 $TMPDIR/part$p/miltiadous-2021; done
X=executed/miltiadous-2021; ls -a $X; cp $TMPDIR/outA/*.ipynb $TMPDIR/outB/*.ipynb $X/
python3 - <<'E'
import json,os
t=os.environ['TMPDIR']; a,b=(json.load(open(f"{t}/out{p}/result.json")) for p in "AB"); assert a["python"]==b["python"]
a["results"]+=b["results"]; open("executed/miltiadous-2021/result.json","w").write(json.dumps(a,indent=1)+"\n"); print([(r["notebook"],r["ok"],r["seconds"]) for r in a["results"]])
E
grep -h "same answer\|accuracy %\|largest difference" <(python3 $TMPDIR/show.py $X/reproduce_miltiadous_2021.ipynb 1 14) | tail -8
git status --short; python3 tools/entry.py check entries/miltiadous-2021; date -u
```

```
t0 = time.time()
rest = int((kf.drop(index="ANN", level=1) > 90).sum().sum())
rows = {k: {} for k in range(5)}   # seed + 0000 is the run above
for p in PROBLEMS:
    got = wf.kfold(tables[p], ["ANN"], {"ANN": [seed("table2-kfold-accuracies", k) for k in range(1, 5)]}, use={"ANN": range(3)})
    rows[0][p] = kf.loc[(p, "ANN")].to_numpy(float)
    for k in range(1, 5):
        rows[k][p] = np.array(wf.scores(got["ANN", seed("table2-kfold-accuracies", k)]), float)
print("ANN, first three folds, accuracy (%) and scores above 90% under five seeds; the other five classifiers under the claim's seed:")
print(pd.DataFrame({f"+{k}000": {**{p: r[p][0] for p in PROBLEMS}, "ANN above 90%, of 9": sum((v > 90).sum() for v in r.values()),
                                 "all six, of 54": rest + sum((v > 90).sum() for v in r.values())} for k, r in rows.items()}).T.round(1).to_string())
print("the other five classifiers:", rest, "of 45")
print(f"{time.time() - t0:.0f} s; notebook {(time.time() - started) / 60:.1f} min")
---OUT
ANN, first three folds, accuracy (%) and scores above 90% under five seeds; the other five classifiers under the claim's seed:
       AD/CN  FTD/CN  AD/FTD  ANN above 90%, of 9  all six, of 54
+0000   88.6    88.7    80.6                  3.0            39.0
+1000   92.4    92.3    81.0                  6.0            42.0
+2000   92.9    88.9    86.3                  5.0            41.0
+3000   90.6    92.5    89.0                  6.0            42.0
[... 70 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; python3 - <<'E'
import yaml
F='attempts/miltiadous-2021-01.yaml'; d=yaml.safe_load(open(F))
v=d['verifications'][1]; v['reviewed']+=(" The notebooks were re-run in full after the last change to them, with the entry's locked environment, in two runs of tools/entry.py (three notebooks, then two), because one run of all five is longer than a single command may last here. Every number printed in round 2 came out the same.")
open(F,'w').write(yaml.safe_dump(d,sort_keys=False,allow_unicode=True,width=115))
print(len(d['outcomes']),len(d['findings']),[len(x['results']) for x in d['verifications']])
import collections; print(collections.Counter(o['outcome'] for o in d['outcomes']))
E
python3 tools/entry.py check entries/miltiadous-2021; grep -n "—\|\brather\b" attempts/miltiadous-2021-01.yaml; sed -n '/^- date/,$p' attempts/miltiadous-2021-01.yaml | tail -120 | head -60; date -u
```

```
15 9 [15, 15]
Counter({'partially_reproduced': 9, 'reproduced': 3, 'not_reproduced': 2, 'blocked': 1})
0 error(s)
    agrees: false
    outcome: partially_reproduced
    reason: Readings disagree. Main passes both (97.7 and 67.8). Under e2 and e3, 10-fold kNN is 78.7 and 79.3, below
      86.4, though still above leave-one-patient-out (about 61 on six pairs). Main alone would be reproduced.
    response: Kept as reproduced, by the same rule as table4-adcn-decision-trees, and marked as resting on assumptions.
      e3 on ten folds and e2 on three confirm about 79%. The conclusion says that these readings, and the cleaned recordings,
      would make it partially reproduced.
- date: '2026-12-26'
  kind: agent
  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
  reviewed: The full executed notebooks of the round-1 revision with their conclusions, the helper modules, the claims
    file, the README and this record, with the paper's text. Its report is transcripts/miltiadous-2021/verifier-2-report.md.
    It agreed with all 15 outcomes and found no place where the claims file misreads the paper, so no question was put
    to a reader. No finding is rated critical, and it would not raise any to it, so there are no findings to list for
    this round. Its main problem was that the ANN-dependent text described a different run from the one printed. In reply
    the ANN was compiled for a fixed instruction set, every number it named was corrected, and no outcome was changed
    or proposed. Also added are the ANN under five seeds in 10-fold validation on the cleaned recordings, the specificities
[... 44 more lines not kept]
```

**Agent**

The round-2 revision is finished. No outcome changed and none is proposed for a third round, since the verifier agreed with all 15. The tally stays at 3 reproduced, 9 partially reproduced, 2 not reproduced and 1 blocked. The entry's check passes with 0 errors, and nothing is committed.

## Corrected
- **ANN numbers:** the text described a different run from the one printed, most likely because the ANN was compiled for whichever processor ran it. It is now compiled for one fixed instruction set. The re-run gave every number the verifier saw, and all the values it listed are corrected.
- **Cleaned recordings:** the 10-fold count is 39 of 54, not 41, so seven outcomes would differ there, not eight. I added the ANN under four more seeds, which give 40 to 42 against the 40 needed. The text now says this claim sits at the limit there.
- **`kfold-mostly-above-90` on the raw recordings:** the count is 31, not 30. The notebook now prints that the ANN cannot change this outcome.
- **`epoch-length-5s`:** the 17th derivation (m1) is now marked as an assumption. The text says that m2 and e2 point to not reproduced, unless the averages in (b) or (c) favour 5 s.
- **`table4-ftdcn-random-forests`:** the seed +2000 specificity is 91.316, just above the 91.3 limit. No seed changes the outcome, and the text says how close that one comes. m1 now has a stated reason here.
- **Smaller points:**
  - Recording lengths are checked against all 88 sidecars.
  - The README's total recording lengths are printed.
  - The record gives the 71.4% to 76.6% range over pairings for decision trees.
  - The two gaps in the round-1 note are filled.

## Not done, and why
- **`entry.py all` as one command:** the five notebooks take about 2 h 16 min and one command here is limited to 2 h. I ran them all with the entry's own `run` command in two parts and copied the results into `executed/`. There is no valid clean-run stamp, so the next `run` will execute everything again.
- **Epoch-length averages (b) and (c) under m2 and e2:** these would add about 34 minutes and push that notebook to about the one-hour limit. The gap is stated in the text.
- **ANN under other seeds** outside the cleaned 10-fold runs, for time.
- **ANN on a second machine:** I checked repeatability only by switching instruction sets on this one.
- **Reader questions and critical findings:** the verifier found no misreading in the claims file, and no finding is rated critical, so there was nothing to add for either.

## End of run

41 turns, 176 minutes, $4.61 at API prices, result: success.
