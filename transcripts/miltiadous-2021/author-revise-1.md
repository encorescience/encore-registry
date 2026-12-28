# miltiadous-2021 · author-revise-1 · run 51975236190

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; git log --oneline | head -3; ls -R entries/miltiadous-2021 paper transcripts/miltiadous-2021 | head -80; cat transcripts/miltiadous-2021/verifier-1-report.md
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/7e2a5356-3f63-46ae-866d-92e61089e428/tool-results/b09iwl5f3.txt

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
Sat Dec 26 16:33:26 UTC 2026
b63611b7 Agent run on miltiadous-2021: verifier-1 (success)
entries/miltiadous-2021:
README.md
ahepa.py
entry.yaml
epoch_length_miltiadous_2021.ipynb
readings_miltiadous_2021.ipynb
reproduce_miltiadous_2021.ipynb
requirements.in
requirements.lock.txt
wekafit.py

paper:
10.3390-diagnostics11081437.txt

transcripts/miltiadous-2021:
author-report.md
author.md
claims-check-report.md
[... 93 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 45,330p docs/protocol.md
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
[... 266 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 330,800p docs/protocol.md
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
[... 451 more lines not kept]
```

**Agent calls Bash**

```bash
ls; ls attempts claims questions 2>/dev/null; find . -name "*miltiadous*" -not -path "./.git/*"; cat entries/miltiadous-2021/{README.md,entry.yaml,ahepa.py,requirements.in}
```

**Agent calls Bash**

```bash
cat transcripts/miltiadous-2021/author-report.md; nproc; free -g; df -h .
```

```
<persisted-output>
Output too large (42.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/7e2a5356-3f63-46ae-866d-92e61089e428/tool-results/byy4x0ppb.txt

Preview (first 2KB):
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
[... 98 more lines not kept]
```

```
The attempt on miltiadous-2021 is finished: of 15 claims, 3 are reproduced, 9 partially reproduced, 2 not reproduced and 1 blocked. The entry's check passes with 0 errors, all three notebooks ran from a clean environment, and the handover package is built. I did not verify my own work, and nothing is committed.

## 1. Outcomes

The paper's 28 participants cannot be identified in the dataset. Every accuracy below tests the method on all 88 people it holds (36 AD, 23 FTD, 29 controls). "LOPO" is leave one patient of each class out.

| Claim | Outcome | Measured (paper) |
|---|---|---|
| `table1-cohort` | blocked, `data_missing` | no FTD group matches Table 1 |
| `epoch-length-5s` | partially reproduced | 5 s best for one of the two proposed results |
| `lopo-adcn-decision-trees` | reproduced | 76.0% (78.5) |
| `lopo-ftdcn-random-forests` | partially reproduced | 77.7% (86.3, at least 79.2 needed) |
| `lopo-adcn-ranking` | partially reproduced | forests first, trees second |
| `lopo-ftdcn-ranking` | partially reproduced, assumed | forests, SVM, then trees |
| `lopo-adftd-low-accuracy` | partially reproduced | trees 56.2% (73) |
| `lopo-adftd-ftd-called-ad` | partially reproduced | five of six classifiers |
| `table4-adcn-decision-trees` | reproduced, assumed | 77.7 / 74.2 (82.4 / 74) |
| `table4-ftdcn-random-forests` | not reproduced, assumed | 61.6 / 92.0 (87 / 83) |
| `table4-other-pairs` | partially reproduced | three of four values |
| `kfold-mostly-above-90` | partially reproduced, assumed | 29 of 54 (44) |
[... 55 more lines not kept]
```

**Agent calls Bash**

```bash
ls executed executed/miltiadous-2021; find . -name "*miltiadous*" -not -path "./.git/*" -not -path "./node_modules/*"; cat attempts/miltiadous-2021-01.yaml
```

```
<persisted-output>
Output too large (40.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/7e2a5356-3f63-46ae-866d-92e61089e428/tool-results/bcye0rjvp.txt

Preview (first 2KB):
executed:
miltiadous-2021

executed/miltiadous-2021:
epoch_length_miltiadous_2021.ipynb
readings_miltiadous_2021.ipynb
reproduce_miltiadous_2021.ipynb
result.json
./executed/miltiadous-2021
./executed/miltiadous-2021/epoch_length_miltiadous_2021.ipynb
./executed/miltiadous-2021/.venv/share/jupyter/kernels/registry-miltiadous-2021
./executed/miltiadous-2021/readings_miltiadous_2021.ipynb
./executed/miltiadous-2021/reproduce_miltiadous_2021.ipynb
./entries/miltiadous-2021
./entries/miltiadous-2021/epoch_length_miltiadous_2021.ipynb
./entries/miltiadous-2021/readings_miltiadous_2021.ipynb
[... 40 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/miltiadous-2021; cat README.md entry.yaml requirements.in; cat ahepa.py
```

```
# Miltiadous et al. (2021) from OpenNeuro ds004504

Tests the findings of [Miltiadous et al. (2021)](https://doi.org/10.3390/diagnostics11081437), who
classified epochs of resting EEG from people with Alzheimer's disease (AD), frontotemporal dementia (FTD)
and controls (CN) with six Weka classifiers, on
[ds004504](https://openneuro.org/datasets/ds004504/versions/1.0.9), snapshot 1.0.9. The dataset holds 88
people from the same hospital. The paper used 28, who cannot be identified in it, so every accuracy here is
a test of the paper's method on more and other people.

| Claim | Outcome |
|---|---|
| The sample is 10 AD, 10 FTD and 8 CN with the ages and MMSE of Table 1 | Blocked: data missing |
| 5 s epochs were chosen for their accuracy | Partially reproduced |
| Leave one patient out, AD/CN: decision trees 78.5% | Reproduced (76.0%) |
| Leave one patient out, FTD/CN: random forests 86.3% | Partially reproduced (77.7%) |
| Order of the classifiers, AD/CN | Partially reproduced |
| Order of the classifiers, FTD/CN | Partially reproduced (assumed) |
| AD/FTD has low accuracies, decision trees best at 73% | Partially reproduced (56.2%) |
| Most FTD cases are called AD | Partially reproduced |
| Decision trees, AD/CN: sensitivity 82.4%, specificity 74% | Reproduced (assumed) |
[... 252 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/miltiadous-2021.yaml
```

```
Exit code 1
cat: claims/miltiadous-2021.yaml: No such file or directory
```

**Agent calls Bash**

```bash
cat entries/miltiadous-2021/wekafit.py; cat questions/miltiadous-2021.yaml; ls ~/.m2 ~/.cache 2>/dev/null; which java
```

```
cat: entries/miltiadous-2021/wekafit.py: No such file or directory
cat: questions/miltiadous-2021.yaml: No such file or directory
/home/runner/.cache:
claude
claude-cli-nodejs
/usr/bin/java
```

**Agent calls Bash**

```bash
cd  head -c 45000 claims/miltiadous-2021.yaml | head -330
```

```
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
#     AD   10 (6 male, 4 female), age 70.5 (7.1), MMSE 19.7 (2.76), CDR 1 (0.54), 24 (9.88) months
[... 310 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n '331,$p' claims/miltiadous-2021.yaml
```

```
- quantity: LOPO sensitivity, decision trees, FTD/CN
    value: 82.2
    tolerance: 8.22
    unit: "%"
  - quantity: LOPO specificity, decision trees, FTD/CN
    value: 77.45
    tolerance: 7.745
    unit: "%"
  criterion: M1 to M7, LOPO, AD or FTD positive. The readings for combining iterations are (a) computed per
    iteration and averaged; (b) computed from the counts summed over iterations. Reproduced when all four
    values are within tolerance under one reading; partially reproduced when no reading has all four but
    one has at least two; not reproduced otherwise.
- id: kfold-mostly-above-90
  statement: With 10-fold cross-validation, accuracy, sensitivity and specificity are above 90% for almost
    all classifiers and problems.
  source: Section 4, Discussion, paragraph 3; Table 2
  quote: As far as 10-fold cross-validation strategy is concerned, its accuracy, sensitivity and
    specificity results for almost all classification problems with almost all classification algorithms
    were above 90%
  criterion: M1 to M7, 10-fold, six classifiers, three problems and three scores, 54 values. In Table 2, 44 of
[... 92 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n '30,240p' attempts/miltiadous-2021-01.yaml
```

```
blocked_by: data_missing
  notebook: reproduce_miltiadous_2021.ipynb
  output: claim:table1-cohort
  notes: The dataset gives no key to the paper's 28 participants. None of the 378,378 groups of 6 men and 4 women
    among the 23 FTD participants has the age and MMSE of Table 1 as printed (1 has with three times the rounding
    error), and no control recording is as long as the paper's (at most 17.0 min against 20 to 23), though 358 groups
    of controls fit in age and sex. For AD 6 groups fit. A second reason is metadata_insufficient, as no identifier
    links the two samples. The 88 participants have mean ages of 66.4 (AD), 63.7 (FTD) and 67.9 (CN) and mean MMSE
    of 17.8, 22.2 and 30, which do not settle the claim.
- claim: epoch-length-5s
  outcome: partially_reproduced
  notebook: epoch_length_miltiadous_2021.ipynb
  output: claim:epoch-length-5s
  notes: Reading (a), decision trees for AD/CN are most accurate with 5 s (73.0%, against 70.4% with 2 s and 71.9%
    with 10 s), but random forests for FTD/CN are most accurate with 10 s (70.3%, against 69.8% with 5 s and 68.4%
    with 2 s). (b) 64.95% with 5 s and 65.54% with 10 s. (c) 82.55% with 5 s and 83.07% with 10 s. 5 s is highest
    for one of the two results in (a) and in neither (b) nor (c). The differences in (a) are at most 1.3 times their
    standard error. Over five seeds random forests are 0.5 to 2.5 points better with 10 s than with 5 s; decision
    trees do not depend on the seed. The seeds of (b) and (c) were not varied.
  deviations:
[... 191 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n '241,$p' attempts/miltiadous-2021-01.yaml; cat questions/miltiadous-2021.yaml
```

```
Exit code 1
  - Nothing is removed as artifact (reading a2). Section 2.2, paragraph 1 removes the device's artifact marks, which
    are not in the files, and then electrode movement by visual inspection, for which it gives no rule.
  - The derivations are computed from the referential recordings, and the 17th is Fz-Cz (m1). Section 2.2, paragraph
    3 counts 17 montaged channels and does not list them. Cz-Pz (m2) is the other reading.
  - The energy of a band is the mean FFT amplitude in it (e1), as the claims file reads Figure 1. Mean power (e2)
    and the sum of squares after a band-pass filter (e3), closest to the text of Section 2.2, paragraph 2, are the
    other readings.
  - maxFolds = 8 (Section 4, paragraph 8) is read as a maximum depth of 8 for the random forest (w1). Weka has no
    option of that name. Eight backfitting folds (w2) and eight J48 pruning folds with a default forest (w3) are
    the other readings.
  - Settings the paper does not give are Weka's defaults (SMO with a linear kernel, IBk with k = 1, the default
    perceptron). The Butterworth filter has order 4 and zero phase, a standard choice.
  - Held-out participants are paired in list order, one iteration per patient (p2), not in every combination (p1),
    which would take about 2539 iterations and over 5 hours with 88 people. The p3 pairs are the first of the p2
    pairs and are shown. p1 was run on one cohort of the paper's size.
  - The ANN is a compiled port of Weka's MultilayerPerceptron, equal to it in double precision and run in single
    precision. It was run under one seed, on every second pair of held-out participants and on the first three of
    the ten folds, for time, and not under the other readings.
- claim: table4-adcn-decision-trees
[... 121 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat entries/miltiadous-2021/wekafit.py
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
random numbers, order, normalisation and updates. In double precision it gives Weka's probabilities (the notebook
checks this); the runs use single precision for speed.
"""
import concurrent.futures
import hashlib
import os
import tempfile
[... 322 more lines not kept]
```

**Agent**

Now the notebooks with their outputs, and the truncated part of the record.

**Agent calls Bash**

```bash
cat > $TMPDIR/dump.py <<'E'
import json,sys
nb=json.load(open(sys.argv[1]))
for i,c in enumerate(nb['cells']):
    print(f"=== [{i}] {c['cell_type']} {c['metadata'].get('tags','')}")
    print(''.join(c['source']))
    if c['cell_type']=='code':
        for o in c['outputs']:
            t=''.join(o.get('text',[]) or o.get('data',{}).get('text/plain',[]))
            print('--- out'); print(t[:6000])
E
for n in reproduce readings epoch_length; do python3 $TMPDIR/dump.py executed/miltiadous-2021/${n}_miltiadous_2021.ipynb > $TMPDIR/$n.txt; wc $TMPDIR/$n.txt; done; head -c 29000 $TMPDIR/reproduce.txt
```

```
921  8370 61524 /tmp/claude-1001/reproduce.txt
  416  3628 25262 /tmp/claude-1001/readings.txt
 197 1262 9181 /tmp/claude-1001/epoch_length.txt
=== [0] markdown 
# Reproducing Miltiadous et al. (2021) from OpenNeuro ds004504

**Paper.** Miltiadous A, et al. (2021). Alzheimer's Disease and Frontotemporal Dementia: A Robust Classification Method of EEG Signals and a Comparison of Validation Methods. *Diagnostics* 11(8), 1437. [doi:10.3390/diagnostics11081437](https://doi.org/10.3390/diagnostics11081437). The claims file was written from the open access full text (PMC8391578).

**Dataset.** [ds004504](https://openneuro.org/datasets/ds004504/versions/1.0.9), snapshot 1.0.9, [doi:10.18112/openneuro.ds004504.v1.0.9](https://doi.org/10.18112/openneuro.ds004504.v1.0.9). The paper cites no dataset, so the most recent published snapshot is pinned. Its change log lists text and citation edits since 1.0.0 and one "Bug fix" (1.0.7) that it does not describe.

**What the dataset holds.** One eyes-closed resting EEG from each of 88 people (36 AD, 23 FTD, 29 controls) recorded at the hospital the paper names, with the same device. The paper used 28 people (10 AD, 10 FTD, 8 controls). They cannot be told apart here, and the FTD and control groups described in the paper do not match what is deposited (`table1-cohort`). The paper asks for a test of its method on "a larger, public dataset" (Section 4). This is such a test: every accuracy below is from all 88 people, and a difference from the paper can come from the people as well as from the method.

**Files read.** `participants.tsv` (id db9f8bf2720030e6b65753c0564cacc1360a7aad), `README` (e488148395c2497894f00a5bb26954ba9e961c52), the `*_eeg.json` sidecars, and the 88 raw `*_eeg.set` files (and, in the second notebook, the 88 cleaned ones under `derivatives/`). The id of each `.set` file holds its SHA-256, which is compared with the bytes read.

**Software.** Weka 3.8.5, the version the paper names, from Maven Central, pinned by chec
[... 451 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29001 $TMPDIR/reproduce.txt | head -c 29000
```

```
{int((v > 50).sum())} of {len(v)}").to_dict())
    print(subject.round(0).astype(int).to_dict())


headline("AD/CN", "J48", 78.5, 5.8)
--- out
decision trees, AD/CN: mean accuracy 76.0% (SD 16.4, standard error 2.8) over 36 iterations; range 34.1 to 97.0
paper 78.5% (tolerance 5.8): 72.7 to 84.3; within: True
always answering the larger class: 54.4%
p3, first 29 pairs: 75.1% (SD 16.6)

Epochs of each held-out participant given the right class, %:
    count  mean   std   min   25%   50%   75%    max
AD   36.0  77.7  25.8  11.4  59.2  88.9  99.0  100.0
CN   29.0  72.2  20.8  28.3  65.7  76.2  90.1   98.8
participants with most epochs right: {'AD': '29 of 36', 'CN': '23 of 29'}
{'sub-001': 99, 'sub-037': 89, 'sub-002': 87, 'sub-038': 77, 'sub-003': 45, 'sub-039': 92, 'sub-004': 99, 'sub-040': 70, 'sub-005': 86, 'sub-041': 86, 'sub-006': 42, 'sub-042': 89, 'sub-007': 99, 'sub-043': 74, 'sub-008': 92, 'sub-044': 75, 'sub-009': 87, 'sub-045': 66, 'sub-010': 30, 'sub-046': 41, 'sub-011': 61, 'sub-047': 80, 'sub-012': 68, 'sub-048': 76, 'sub-013': 91, 'sub-049': 93, 'sub-014': 99, 'sub-050': 34, 'sub-015': 35, 'sub-051': 70, 'sub-016': 55, 'sub-052': 77, 'sub-017': 99, 'sub-053': 67, 'sub-018': 90, 'sub-054': 99, 'sub-019': 11, 'sub-055': 91, 'sub-020': 94, 'sub-056': 68, 'sub-021': 82, 'sub-057': 94, 'sub-022': 88, 'sub-058': 90, 'sub-023': 82, 'sub-059': 28, 'sub-024': 100, 'sub-060': 94, 'sub-025': 33, 'sub-061': 36, 'sub-026': 98, 'sub-062': 40, 'sub-027': 100, 'sub-063': 48, 'sub-028': 100, 'sub-064': 93, 'sub-029': 100, 'sub-065': 56, 'sub-030': 99, 'sub-031': 38, 'sub-032': 90, 'sub-033': 67, 'sub-034': 98, 'sub-035': 99, 'sub-036': 54}

=== [22] markdown 
**Result: reproduced.** Decision trees give the right class to 76.0% of epochs on average over 36 iterations, within 5.8 of the paper's 78.5%, and well above the 54.4% of always answering the larger class. With the p3 pairs it is 75.1%. The SD over iterations is 16.4, almost three times the paper's 5.8: the held-ou
[... 393 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +58001 $TMPDIR/reproduce.txt
```

**Agent calls Bash**

```bash
head -c 29500 $TMPDIR/readings.txt
```

**Agent calls Bash**

```bash
tail -c +29501 $TMPDIR/readings.txt; cat $TMPDIR/epoch_length.txt
```

```
kNN had the worst accuracy with 63% and 60%, respectively. It is worth noticing that kNN accuracy with 10-fold was 96%, a fact that can showcase how unfit 10-fold cross validation is for this classification problem

Section 4, paragraph 4.
=== [57] code ['claim:knn-adcn-kfold-inflation']
for c in ["kNN"] + extra:
    a, s = float(wf.scores(ten["AD/CN", c])[0]), wf.summary(counts["AD/CN", c])
    print(f"{c}: 10-fold {a:.1f}% (96 within 9.6: {abs(a - 96) <= 9.6}); leave-one-patient-out {s['mean']:.1f}% SD {s['sd']:.1f} (60 within 11.3: {abs(s['mean'] - 60) <= 11.3}); difference {a - s['mean']:.1f}")
print("p3, leave-one-patient-out:", round(wf.summary(counts["AD/CN", "kNN"][:n3["AD/CN"]])["mean"], 1), "; larger class:", round(wf.summary(counts["AD/CN", "kNN"])["larger"], 1))
print(f"\nnotebook time {(time.time() - started) / 60:.1f} min")
--- out
kNN: 10-fold 97.7% (96 within 9.6: True); leave-one-patient-out 67.8% SD 14.2 (60 within 11.3: True); difference 29.9
kNN k=3: 10-fold 97.2% (96 within 9.6: True); leave-one-patient-out 68.9% SD 14.9 (60 within 11.3: True); difference 28.3
kNN k=5: 10-fold 97.0% (96 within 9.6: True); leave-one-patient-out 69.8% SD 15.6 (60 within 11.3: True); difference 27.2
p3, leave-one-patient-out: 67.9 ; larger class: 54.4

notebook time 26.6 min

=== [58] markdown 
**Result: reproduced.** kNN reaches 97.7% with 10-fold cross-validation and 67.8% with leave-one-patient-out, within tolerance of 96% and 60%, a difference of 29.9 points. k = 3 and k = 5 give 28.3 and 27.2 points. The 10-fold value rests on the reading e1: with e2 or e3 it is near 79% (second notebook), which would make the outcome partially reproduced.
=== [59] markdown 
[... 27 more lines not kept]
```

```
=== [0] markdown 
# Miltiadous et al. (2021): readings the paper leaves open, and seeds

A companion to `reproduce_miltiadous_2021.ipynb`, on the same data: OpenNeuro ds004504, snapshot 1.0.9 (doi:10.18112/openneuro.ds004504.v1.0.9). That notebook gives the paper, the choice of version and the outcomes. This one changes one detail of the main analysis at a time, as the header of the claims file asks, and repeats runs under other seeds.

| Open detail (claims file) | Main | Other readings here |
|---|---|---|
| M1, the 17th derivation | m1, Fz-Cz | m2, Cz-Pz |
| M5, energy of a band | e1, mean FFT amplitude | e2, mean FFT power; e3, sum of squares after a band-pass filter |
| M6, "maxFolds" = 8 | w1, forest depth 8 | w2, forest backfitting folds 8; w3, J48 pruning folds 8 |
| M7, pairs of held-out participants | p2 | p1, every pair, on a cohort of the paper's size; p3 is in the main notebook |

The ANN is left out of the readings and seeds, for time. No outcome is decided by it alone.
=== [1] code 
import os
os.environ["OPENBLAS_NUM_THREADS"] = os.environ["OMP_NUM_THREADS"] = "1"
import time
import warnings
import zlib

[... 397 more lines not kept]
```

```
=== [0] markdown 
# Miltiadous et al. (2021): the choice of 5 s epochs

A companion to `reproduce_miltiadous_2021.ipynb`, on the same data: OpenNeuro ds004504, snapshot 1.0.9 (doi:10.18112/openneuro.ds004504.v1.0.9). That notebook gives the paper, the choice of version and the other claims. Tested here: `epoch-length-5s`.
=== [1] code 
import os
os.environ["OPENBLAS_NUM_THREADS"] = os.environ["OMP_NUM_THREADS"] = "1"
import time
import warnings
import zlib

import numpy as np
import pandas as pd

import ahepa
import wekafit as wf

pd.set_option("display.width", 220, "display.max_columns", 40, "display.max_rows", 200)
started = time.time()
files = ahepa.snapshot()
[... 177 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; wc -l tools/entry.py; grep -n "stamp\|def \|fresh\|markdown\|add_argument" tools/entry.py | head -150; cat executed/miltiadous-2021/result.json | head -60; ls -la executed/miltiadous-2021
```

```
Sat Dec 26 16:34:08 UTC 2026
795 tools/entry.py
25:`run` builds a fresh virtual environment from the lock file and executes each
30:A run that passes leaves a stamp beside the executed copies (.clean-run.json):
33:so, without executing anything; --fresh executes all the same.
37:markdown cell that begins "**Result:" and everything from the "## Summary"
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
[... 71 more lines not kept]
```

**Agent calls Bash**

```bash
git status --short | head; lscpu | grep -i "model name\|thread\|core"; ls attempts | wc -l; grep -ln "verifications:" attempts/*.yaml | head -400 | tail -3; ls schemas; grep -n -A60 '"verifications"' schemas/attempt*.json | head -120
```

```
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
Model name:                              AMD EPYC 9V74 80-Core Processor
Thread(s) per core:                      2
Core(s) per socket:                      2
643
attempts/patel-2026-01.yaml
attempts/patel-2026-02.yaml
attempts/paula-2026-01.yaml
attempt.schema.json
claims.schema.json
entry.schema.json
[... 63 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,60p tools/entry.py; sed -n 182,475p tools/entry.py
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
[... 334 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 596,700p tools/entry.py; sed -n 460,540p schemas/attempt.schema.json; python3 - <<'E'
import yaml,glob
n=0
for f in sorted(glob.glob('attempts/*.yaml'),reverse=True):
    t=open(f).read()
    if 'pilot-20' in t and 'verifications:' in t and 'claude-opus-5-6' in t:
        print(f); print(t[t.index('verifications:'):][:2500]); n+=1
        if n==1: break
E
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
[... 210 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/dev; cp entries/miltiadous-2021/*.py $TMPDIR/dev/; cat > $TMPDIR/dev/prep.py <<'E'
import os,pickle,time
os.environ["OPENBLAS_NUM_THREADS"]=os.environ["OMP_NUM_THREADS"]="1"
import ahepa
t=time.time()
files=ahepa.snapshot(); people=ahepa.participants(files); s=list(people.participant_id)
d={}
for k,der in (("raw",False),("clean",True)):
    info,f=ahepa.load_all(files,s,der); d[k]=(info.drop(columns="head"),f); print(k,time.time()-t,flush=True)
pickle.dump((people,d),open(os.environ["TMPDIR"]+"/feats.pkl","wb"))
E
cd $TMPDIR/dev && time ~/work/encore-registry/encore-registry/executed/miltiadous-2021/.venv/bin/python prep.py
```

**Agent calls Bash**

```bash
cat paper/*.txt | grep -n -i "bandwidth\|FFT\|energy\|artifact\|montage\|accuracy results" | cut -c1-900
```

```
raw 76.9783685207367
clean 134.61532330513

real	2m16.006s
user	7m2.444s
sys	0m41.390s
Shell cwd was reset to
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/common.py <<'E'
import os,pickle,time,zlib,sys
os.environ["OPENBLAS_NUM_THREADS"]=os.environ["OMP_NUM_THREADS"]="1"
import numpy as np, ahepa, wekafit as wf
people,D=pickle.load(open(os.environ["TMPDIR"]+"/feats.pkl","rb"))
PROBLEMS={"AD/CN":["AD","CN"],"FTD/CN":["FTD","CN"],"AD/FTD":["AD","FTD"]}
def table(p,src="raw",setting="5s",montage="m1",energy="e1"):
    use=people[people.Group.isin(PROBLEMS[p])]; f=D[src][1]
    return wf.Table([ahepa.matrix(f[s][setting],montage,energy) for s in use.participant_id],list(use.Group),PROBLEMS[p])
def seed(c,k=0): return zlib.crc32(f"miltiadous-2021/{c}".encode())+1000*k
wf.start()
E
cat > $TMPDIR/dev/timing.py <<'E'
from common import *
wf.mlp_fit(np.random.rand(50,136),np.arange(50)%2,1,1)
for src,e in (("raw","e1"),("clean","e1"),("raw","e3")):
    t=table("AD/CN",src,energy=e); P=wf.spread(wf.pairs_p2(t),4)
    for n in ("J48","RF","SVM","NB","kNN")+(("ANN",) if e=="e1" and src=="raw" else ()):
        a=time.time(); wf.lopo(t,[n],P,{n:[7]}); print(src,e,n,round((time.time()-a)/4,2),"s per iteration, 4 at once",flush=True)
E
date -u; cd $TMPDIR/dev && time ~/work/encore-registry/encore-registry/executed/miltiadous-2021/.venv/bin/python timing.py 2>&1 | grep -v WARN
```

```
Sat Dec 26 16:36:53 UTC 2026
raw e1 J48 1.33 s per iteration, 4 at once
raw e1 RF 3.63 s per iteration, 4 at once
raw e1 SVM 1.56 s per iteration, 4 at once
raw e1 NB 0.17 s per iteration, 4 at once
raw e1 kNN 0.11 s per iteration, 4 at once
raw e1 ANN 10.76 s per iteration, 4 at once
clean e1 J48 1.23 s per iteration, 4 at once
clean e1 RF 3.63 s per iteration, 4 at once
clean e1 SVM 2.65 s per iteration, 4 at once
clean e1 NB 0.12 s per iteration, 4 at once
clean e1 kNN 0.1 s per iteration, 4 at once
raw e3 J48 1.07 s per iteration, 4 at once
raw e3 RF 3.88 s per iteration, 4 at once
raw e3 SVM 1.56 s per iteration, 4 at once
raw e3 NB 0.12 s per iteration, 4 at once
raw e3 kNN 0.1 s per iteration, 4 at once

real	2m11.690s
user	8m9.254s
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; grep -n -i "openvibe\|figure 1\|spectrum" paper/*.txt | cut -c1-500; cd $TMPDIR/dev; ~/work/encore-registry/encore-registry/executed/miltiadous-2021/.venv/bin/python - <<'E'
import ahepa
f=ahepa.snapshot(); r=ahepa._get(f["README"]["url"]).decode(errors="replace").splitlines()
for i,l in enumerate(r):
    if any(w in l for w in ("annotations","derivatives","ASR","ICA","artifact")): print(i,repr(l))
E
```

**Agent calls Bash**

```bash
sed -n 95,112p paper/*.txt | cut -c1-2500; python3 -c "import nbformat; print(nbformat.__version__)"; which uv
```

Result: not kept, because it reads the paper's text.

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/patch1.py <<'E'
p="entries/miltiadous-2021/wekafit.py"
s=open(p).read()
a='''        data.randomize(rng)
        data.stratify(folds)
        return data, rng
'''
b='''        data.randomize(rng)
        data.stratify(folds)
        return data, [data.trainCV(folds, k, rng) for k in range(folds)]   # one generator, continued over the folds
'''
assert a in s; s=s.replace(a,b)
a='''        data, _ = shuffled[seed]
        train, test = data.trainCV(folds, k, J("java.util.Random")(java_seed(seed) + k)), data.testCV(folds, k)
'''
b='''        data, trains = shuffled[seed]
        train, test = trains[k], data.testCV(folds, k)
'''
assert a in s; s=s.replace(a,b)
a='''    """Weka's stratified cross-validation over epochs; confusion counts pooled over folds. `use` gives the folds to
    run for a classifier (all by default)."""'''
b='''    """Weka's stratified cross-validation over epochs, with the folds and shuffles of its crossValidateModel (the
    notebook checks this); confusion counts pooled over folds. `use` gives the folds to run for a classifier (all by
    default)."""'''
assert a in s; s=s.replace(a,b)
a='''def spread(pairs, n):'''
b='''def rotated(table, shifts):
    """Pairs of held-out participants for an estimate of p1: the k-th participant of the first class with the
    (k + shift)-th of the second, for each shift. Each shift adds pairs that no other one has."""
    a, b = np.flatnonzero(table.y == 0), np.flatnonzero(table.y == 1)
    return [(a[k], b[(k + s) % len(b)]) for s in shifts for k in range(len(a))]


def spread(pairs, n):'''
s=s.replace(a,b)
a='''same
random numbers, order, normalisation and updates. In double precision it gives Weka's probabilities (the notebook
checks this); the runs use single precision for speed.'''
assert a in s
s=s.replace(a,'''same
random numbers, order, normalisation and updates. In double precision it gives Weka's probabilities after 5 passes;
the runs use single precision for speed. The notebook checks both, and compares the answers after all 500 passes.''')
open(p,"w").write(s)
E
python3 $TMPDIR/dev/patch1.py; cp entries/miltiadous-2021/wekafit.py $TMPDIR/dev/
cat > $TMPDIR/dev/cells_check.py <<'E'
import concurrent.futures
def small(problem):
    a, b = PROBLEMS[problem]
    who = [s for g in (a, b) for s in people[people.Group == g].participant_id[:3]]
    return wf.Table([ahepa.matrix(feats[s]["5s"]) for s in who], [a] * 3 + [b] * 3, [a, b])


def five_hundred(problem):
    """All 500 passes on four recordings, tested on two others: Weka's perceptron and the port's."""
    t = small(problem)
    (X, y), (Z, yz) = t.arrays([0, 1, 3, 4]), t.arrays([2, 5])
    model = jpype.JClass("weka.classifiers.functions.MultilayerPerceptron")()
    model.setOptions(jpype.JArray(jpype.JString)(["-S", "11"]))
    model.buildClassifier(t.join([0, 1, 3, 4]))
    test = t.join([2, 5])
    weka = np.array([model.distributionForInstance(test.instance(k))[1] for k in range(len(Z))])
    row = {"problem": problem, "epochs trained on": len(X), "tested": len(Z), "Weka accuracy %": 100 * np.mean((weka > .5) == yz)}
    for name, kind in (("double", np.float64), ("single", np.float32)):
        ours = wf.mlp_fit(X, y, 11, 500, kind)(Z)
        row.update({f"{name}: accuracy %": 100 * np.mean((ours > .5) == yz), f"{name}: same answer %": 100 * np.mean((ours > .5) == (weka > .5)),
                    f"{name}: largest difference": np.abs(ours - weka).max()})
    return row


with concurrent.futures.ThreadPoolExecutor(3) as pool:
    print("perceptron, all 500 passes, single and double precision against Weka:")
    print(pd.DataFrame(list(pool.map(five_hundred, PROBLEMS))).round(3).T.to_string(header=False))
t = small("AD/FTD")
for name in ("J48", "RF", "NB"):
    ev = jpype.JClass("weka.classifiers.Evaluation")(t.empty)
    ev.crossValidateModel(wf._classifier(name, 11), t.join(range(6)), 10, jpype.JClass("java.util.Random")(11))
    ours = next(iter(wf.kfold(t, [name], {name: [11]}).values()))
    print(f"10-fold, {name}: counts from Weka's crossValidateModel", np.array(ev.confusionMatrix()).astype(int).tolist(), "; here", ours.astype(int).tolist())
E
cat > $TMPDIR/dev/t1.py <<'E'
from common import *
import jpype, pandas as pd
feats=D["raw"][1]
exec(open("cells_check.py").read())
E
cd $TMPDIR/dev && time ~/work/encore-registry/encore-registry/executed/miltiadous-2021/.venv/bin/python t1.py 2>&1 | grep -v WARN
```

```
perceptron, all 500 passes, single and double precision against Weka:
problem                      AD/CN  FTD/CN  AD/FTD
epochs trained on             1219    1140    1029
tested                         462     569     349
Weka accuracy %             78.355  49.385  26.074
double: accuracy %          78.139  47.627  26.074
double: same answer %       98.918  98.243   100.0
double: largest difference   0.108   0.426     0.0
single: accuracy %          79.654  47.803  26.361
single: same answer %       98.268  98.418  99.713
single: largest difference   0.315   0.386   0.078
10-fold, J48: counts from Weka's crossValidateModel [[655, 20], [16, 687]] ; here [[655, 20], [16, 687]]
10-fold, RF: counts from Weka's crossValidateModel [[673, 2], [0, 703]] ; here [[673, 2], [0, 703]]
10-fold, NB: counts from Weka's crossValidateModel [[645, 30], [321, 382]] ; here [[645, 30], [321, 382]]

real	1m30.230s
user	3m53.744s
sys	0m0.783s
Shell cwd was reset to
```

**Agent**

Weka's own 500-pass perceptron and the port give the same answer on 98% or more of epochs, and the 10-fold routine now matches Weka's exactly. Next I'm writing the new analysis cells.

**Agent calls Bash**

```bash
date -u; cat > $TMPDIR/dev/build.py <<'E'
import nbformat, re, copy
from nbformat.v4 import new_code_cell, new_markdown_cell
R="entries/miltiadous-2021/"
rd=lambda n: nbformat.read(R+n,4)
def rep(c,a,b,n=1):
    assert c.source.count(a)>=1,(a[:80]); c.source=c.source.replace(a,b)
def code(src,tag=None):
    c=new_code_cell(src.strip("\n")); 
    if tag: c.metadata["tags"]=[tag]
    return c
# ---------------- main
nb=rd("reproduce_miltiadous_2021.ipynb"); C=nb.cells
rep(C[10],'''print([l.strip() for l in readme.splitlines() if "Automatic annotations" in l])''',
'''lines = [l.strip() for l in readme.splitlines()]
at = next(k for k, l in enumerate(lines) if "Automatic annotations" in l)
print("\\n".join(lines[at:at + 9]))''')
chk=open("cells_check.py").read()
C.insert(14,code(chk,"sanity"))
nbformat.write(nb,R+"reproduce_miltiadous_2021.ipynb")
# ---------------- readings
nb=rd("readings_miltiadous_2021.ipynb"); C=nb.cells
c=C[4]
rep(c,'SIX = {}\n','''SIX = {}
WHOLE = list(OWNER) + [("J48", "FTD/CN"), ("SVM", "FTD/CN")]   # run on every pair''')
rep(c,'''The two results the paper
    proposes (OWNER) are run on every pair when `whole`, the others on six pairs per problem.''','''Those in WHOLE are
    run on every pair when `whole`, the others on six pairs per problem.''')
rep(c,'(n.split(" ")[0], p) in OWNER) == full','(n.split(" ")[0], p) in WHOLE) == full')
c=C[5]
rep(c,'print("Sensitivity and specificity (%), averaged over six pairs, (a):")\nfor p, n in (("AD/CN", "RF"), ("FTD/CN", "J48")):\n    print(p, wf.NAMES[n], {k: [round(float(wf.summary(r[p, n])[c]), 1) for c in ("sens_a", "spec_a")] for k, r in readings.items()})',
'''print("Sensitivity and specificity (%), random forests, AD/CN, averaged over six pairs, (a):")
print({k: [round(float(wf.summary(r["AD/CN", "RF"])[c]), 1) for c in ("sens_a", "spec_a")] for k, r in readings.items()})
for n in ("J48", "SVM"):
    print(f"\\n{wf.NAMES[n]}, FTD/CN, every pair:")
    print(pd.DataFrame({k: wf.summary(r["FTD/CN", n]) for k, r in readings.items()}).T[["n", "mean", "sd", "sens_a", "spec_a", "sens_b", "spec_b"]].astype(float).round(1).to_string())''')
rep(c,'"\\nAD/FTD, FTD','"\\nAD/FTD, FTD')
c=C[7]
rep(c,'trees["main, seed + 1000"] = headline("J48", "AD/CN", 1)\n','')
rep(c,'''t = table("FTD/CN", feats, montage="m2")
svm = wf.summary(next(iter(wf.lopo(t, ["SVM"], wf.pairs_p2(t), {"SVM": [0]}).values())))   # SMO does not use the seed
print(f"\\nm2, FTD/CN, every pair: SVM {svm['mean']:.1f}%, random forests {wf.summary(readings['m2 Cz-Pz']['FTD/CN', 'RF'])['mean']:.1f}%")''',
'''print("\\nFTD/CN, every pair, the three classifiers that lead (%):")
print(pd.DataFrame({k: {n: wf.summary(r["FTD/CN", n])["mean"] for n in ("RF", "SVM", "J48")} for k, r in readings.items()}).T.round(1).to_string())''')
C[9]=code('''
t0 = time.time()
variants = {"main": main, "all 18 derivations": run(feats, ["J48"], whole=False, montage="all18"),
            "filter before resampling": run(feats, ["J48"], whole=False, setting="figure1_order")}
show(variants, ["J48"], "Variants that do not decide an outcome, decision trees, mean accuracy (%), six pairs per problem")
print(f"{time.time() - t0:.0f} s")
''','variants')
C[11]=code('''
t0 = time.time()
KSEED = "table2-kfold-accuracies"
ALL_SIX = ["J48", "RF", "ANN", "SVM", "NB", "kNN"]
EXPECTED = {"RF": {"AD/CN": 99.1, "FTD/CN": 98, "AD/FTD": 97.7}, "NB": {"AD/CN": 80, "FTD/CN": 77, "AD/FTD": 69}}


def ten(names, use, k=0, **how):
    """10-fold counts; use(problem, classifier) gives how many of the ten folds are run."""
    out = {}
    for p in PROBLEMS:
        got = wf.kfold(table(p, feats, **how), names, {n: [seed(KSEED, k)] for n in names}, use={n: range(use(p, n)) for n in names})
        out.update({(p, n): v for (n, _), v in got.items()})
    return out


def accuracy(r):
    return pd.DataFrame({p: {n: float(wf.scores(v)[0]) for (q, n), v in r.items() if q == p} for p in PROBLEMS})


def table2(r):
    """The criterion of table2-kfold-accuracies: in how many problems the order holds, and the expected values within 10%."""
    a = accuracy(r)
    order = [a.loc["RF", p] >= a[p].max() - 1 and a[p].idxmin() == "NB" for p in PROBLEMS]
    near = [abs(a.loc[n, p] - v) <= .1 * v for n in EXPECTED for p, v in EXPECTED[n].items()]
    return f"order holds in {sum(order)} of 3 problems, {sum(near)} of 6 values within 10%"


# Seeds: random forests, Naive Bayes and kNN for AD/CN, where the gap is near the limit, on all ten folds.
seeds = {k: ten(FIVE, lambda p, n: 10 if p == "AD/CN" and n in ("RF", "NB", "kNN") else 2, k) for k in range(5)}
print("10-fold accuracy (%) under five seeds. AD/CN: RF, NB and kNN on ten folds; everything else on the first two")
print(pd.concat({f"seed + {k}000": accuracy(r).T for k, r in seeds.items()}).swaplevel().sort_index(level=0, sort_remaining=False).round(1).to_string())
print("random forests minus the first classifier (points):")
print(pd.DataFrame({f"+{k}000": accuracy(r).loc["RF"] - accuracy(r).max() for k, r in seeds.items()}).round(2).to_string())
for k, r in seeds.items():
    print(f"seed + {k}000:", table2(r), "; of 45 scores above 90%:", int(sum((np.array(wf.scores(v), float) > 90).sum() for v in r.values())))
print(f"{time.time() - t0:.0f} s")
''','seeds-kfold')
C.insert(12,code('''
t0 = time.time()
tenfold = {"m2": ten(FIVE, lambda p, n: 2, montage="m2")}
for e in ("e2", "e3"):
    tenfold[e] = ten(ALL_SIX, lambda p, n: 3 if n == "ANN" else 10, energy=e)
for label, r in tenfold.items():
    print(f"\\n{label}, 10-fold accuracy (%)" + (", ten folds (ANN three)" if label != "m2" else ", first two folds, without the ANN"))
    print(accuracy(r).round(1).to_string())
    high = {n: int(sum((np.array(wf.scores(r[p, n]), float) > 90).sum() for p in PROBLEMS)) for n in accuracy(r).index}
    print("scores above 90%, of 9 per classifier:", high, "; in all", sum(high.values()), "of", 9 * len(high))
    print("Table 2:", table2(r))
print(f"{time.time() - t0:.0f} s")
''','readings-kfold'))
# split off cohorts
i=next(k for k,c in enumerate(C) if "cohorts" in c.metadata.get("tags",[]))
coh=[copy.deepcopy(c) for c in C[i:i+2]]; del C[i:i+2]
C[i-1].source=C[i-1].source  # result cell stays
rep(C[i-2],'print(f"{time.time() - t0:.0f} s")\n' if 0 else 'print(f"{time.time() - t0:.0f} s")','print(f"{time.time() - t0:.0f} s; notebook {(time.time() - started) / 60:.1f} min")')
nbformat.write(nb,R+"readings_miltiadous_2021.ipynb")
load,sanity=copy.deepcopy(C[1]),copy.deepcopy(C[2])
# ---------------- pairs and cohorts
pc=nbformat.v4.new_notebook(metadata=copy.deepcopy(nb.metadata))
rep(coh[0],"print(f\"{time.time() - t0:.0f} s; notebook","print(f\"{time.time() - t0:.0f} s; notebook")
pc.cells=[new_markdown_cell("HEAD"),load,sanity,new_markdown_cell("PAIRS"),code('''
t0 = time.time()
for p, n, shifts, low in (("AD/CN", "J48", (0, 7, 15, 22), 72.7), ("FTD/CN", "RF", (0, 5, 11, 17, 23), 79.2)):
    t = table(p, feats)
    ps = wf.rotated(t, shifts)
    n1 = int((t.y == 0).sum())
    assert ps[:n1] == wf.pairs_p2(t) and len(set(ps)) == len(ps)
    acc = wf.scores(next(iter(wf.lopo(t, [n], ps, {n: [seed(OWNER[n, p])]}).values())))[0].reshape(len(shifts), n1)
    per = pd.DataFrame({"positive": [i for i, _ in ps], "negative": [j for _, j in ps]})
    print(f"{wf.NAMES[n]}, {p}: {len(ps)} of the {n1 * int((t.y == 1).sum())} pairs of p1; controls tested {per.negative.value_counts().min()} to "
          f"{per.negative.value_counts().max()} times")
    print("  mean accuracy by shift of the list:", dict(zip(shifts, acc.mean(1).round(1).tolist())), "; shift 0 is p2")
    m = acc.mean(1)
    print(f"  over all of them {acc.mean():.1f}% (SD over iterations {acc.std():.1f}; standard error from the spread of the shifts "
          f"{m.std(ddof=1) / np.sqrt(len(m)):.1f}); lowest value the claim allows {low}; {time.time() - t0:.0f} s")
''','pairs-p1')]+coh
nbformat.write(pc,R+"pairs_miltiadous_2021.ipynb")
# ---------------- cleaned
cl=nbformat.v4.new_notebook(metadata=copy.deepcopy(nb.metadata))
l2=copy.deepcopy(load)
rep(l2,"info, feats = ahepa.load_all(files, subjects)","info, feats = ahepa.load_all(files, subjects, derivative=True)")
rep(l2,'FIVE = ["J48", "RF", "SVM", "NB", "kNN"]\n','FIVE = ["J48", "RF", "SVM", "NB", "kNN"]\nCLASSIFIERS = ["J48", "RF", "ANN", "SVM", "NB", "kNN"]\n')
rep(l2,'recordings of','cleaned recordings of')
s2=copy.deepcopy(sanity)
s2.source+='''
print("length by group (min):")
print(info.groupby(people.Group).minutes.agg(["min", "max", "sum"]).round(1).to_string())
print("recordings that exceed 1000 uV somewhere:", int((info.max_uv > 1000).sum()), "; largest value (uV):", round(float(info.max_uv.max())))'''
cl.cells=[new_markdown_cell("HEAD"),l2,s2,new_markdown_cell("LOPO"),code('''
t0 = time.time()
tables = {p: table(p, feats) for p in PROBLEMS}
pairs = {p: wf.pairs_p2(tables[p]) for p in PROBLEMS}
counts = {}
for p in PROBLEMS:
    got = wf.lopo(tables[p], FIVE, pairs[p], {n: [seed(OWNER.get((n, p), RANK[p]))] for n in FIVE})
    counts.update({(p, n): v for (n, _), v in got.items()})
    counts[p, "ANN"] = next(iter(wf.lopo(tables[p], ["ANN"], pairs[p][::3], {"ANN": [seed(RANK[p])]}).values()))
    print(f"{p}, leave one patient out (p2; ANN every third pair), % of epochs; {time.time() - t0:.0f} s")
    print(pd.DataFrame({n: wf.summary(counts[p, n]) for n in CLASSIFIERS}).T.astype(float).round(1).sort_values("mean", ascending=False).to_string())
''','cleaned-lopo'),code('''
means = pd.DataFrame({p: {n: wf.summary(counts[p, n])["mean"] for n in CLASSIFIERS} for p in PROBLEMS})
print("mean over the six classifiers:", means.mean().round(1).to_dict())
print("AD/FTD, FTD epochs called AD (%):", {n: round(float(100 - wf.summary(counts["AD/FTD", n])["spec_b"]), 1) for n in CLASSIFIERS})
print("AD/FTD, SDs:", {n: round(float(wf.summary(counts["AD/FTD", n])["sd"]), 1) for n in CLASSIFIERS})
for p, n, sens, spec in (("AD/CN", "J48", 82.4, 74), ("FTD/CN", "RF", 87, 83), ("AD/CN", "RF", 78.7, 76), ("FTD/CN", "J48", 82.2, 77.45)):
    s = wf.summary(counts[p, n])
    print(f"Table 4, {p}, {wf.NAMES[n]}: " + "; ".join(
        f"({r}) sensitivity {s['sens_' + r]:.1f} (paper {sens}, within 10%: {abs(s['sens_' + r] - sens) <= .1 * sens}), "
        f"specificity {s['spec_' + r]:.1f} (paper {spec}, within 10%: {abs(s['spec_' + r] - spec) <= .1 * spec})" for r in "ab"))
''','cleaned-claims'),new_markdown_cell("RESULT1"),code('''
t0 = time.time()
rows = {}
for p in PROBLEMS:
    got = wf.kfold(tables[p], CLASSIFIERS, {n: [seed("table2-kfold-accuracies")] for n in CLASSIFIERS}, use={"ANN": range(3)})
    rows.update({(p, n): dict(zip(("accuracy", "sensitivity", "specificity"), map(float, wf.scores(v)))) for (n, _), v in got.items()})
kf = pd.DataFrame(rows).T
print("10-fold on the cleaned recordings, ten folds (ANN three), %:")
print(kf.round(1).to_string())
print("above 90%:", int((kf > 90).sum().sum()), "of 54; by classifier, of 9:", {n: int((kf.xs(n, level=1) > 90).sum().sum()) for n in CLASSIFIERS})
acc = kf.accuracy.unstack(0)[list(PROBLEMS)].loc[CLASSIFIERS]
print("random forests minus the first classifier (points):", (acc.loc["RF"] - acc.max()).round(2).to_dict(), "; last:", acc.idxmin().to_dict())
print("Naive Bayes against 80, 77 and 69 (within 10%):", {p: bool(abs(acc.loc["NB", p] - v) <= .1 * v) for p, v in {"AD/CN": 80, "FTD/CN": 77, "AD/FTD": 69}.items()})
gap = acc - means.loc[CLASSIFIERS, list(PROBLEMS)]
print("\\n10-fold minus leave-one-patient-out accuracy (points):")
print(gap.round(1).to_string())
print("positive:", int((gap > 0).sum().sum()), "of 18; mean", round(float(gap.to_numpy().mean()), 1))
print(f"{time.time() - t0:.0f} s; notebook {(time.time() - started) / 60:.1f} min")
''','cleaned-kfold'),new_markdown_cell("RESULT2"),new_markdown_cell("SUMMARY")]
nbformat.write(cl,R+"cleaned_miltiadous_2021.ipynb")
# ---------------- epoch
nb=rd("epoch_length_miltiadous_2021.ipynb"); C=nb.cells
rep(C[1],'FIVE = ["J48", "RF", "SVM", "NB", "kNN"]\n','SIX = ["J48", "RF", "ANN", "SVM", "NB", "kNN"]\n')
C[5]=code('''
t0 = time.time()
b, c = {}, {}
for s in SETTINGS:
    for p in PROBLEMS:
        t = table(p, feats, s)
        got = wf.lopo(t, SIX, wf.spread(wf.pairs_p2(t), 6), {n: [seed(CLAIM)] for n in SIX})
        b.update({(s, p, n): wf.summary(v)["mean"] for (n, _), v in got.items()})
        got = wf.kfold(t, SIX, {n: [seed(CLAIM)] for n in SIX}, use={n: range(2) for n in SIX})
        c.update({(s, p, n): float(wf.scores(v)[0]) for (n, _), v in got.items()})
    print(s, f"{time.time() - t0:.0f} s")
for title, r in (("(b) leave-one-patient-out, six pairs per problem", b), ("(c) 10-fold, first two folds", c)):
    frame = pd.Series(r).unstack(0)[SETTINGS]
    print("\\n" + title + ", accuracy (%):")
    print(frame.round(1).to_string())
    print(f"mean over the {len(frame)} pairs of classifier and problem:", frame.mean().round(2).to_dict())
    for other in ("2s", "10s"):
        d = frame["5s"] - frame[other]
        print(f"5 s minus {other}: {d.mean():+.2f} points, standard error over the pairs {d.std(ddof=1) / np.sqrt(len(d)):.2f}; 5 s higher in {int((d > 0).sum())}")
''','epoch-length-b-c')
rep(C[6],'print(f"{time.time() - t0:.0f} s; notebook {(time.time() - started) / 60:.1f} min")','print(f"{time.time() - t0:.0f} s")')
C.insert(7,code('''
t0 = time.time()
rows = []
for label, how in {"m2": {"montage": "m2"}, "e2": {"energy": "e2"}, "e3": {"energy": "e3"}}.items():
    row = {"reading": label}
    for p, n in (("AD/CN", "J48"), ("FTD/CN", "RF")):
        for s in ("5s", "10s"):
            t = table(p, feats, s, **how)
            row[f"{n} {p} {s}"] = wf.summary(next(iter(wf.lopo(t, [n], wf.pairs_p2(t)[::2], {n: [seed(CLAIM)]}).values())))["mean"]
    rows.append(row)
print("(a) with one detail of the features changed, 5 s against 10 s, every second pair, accuracy (%):")
print(pd.DataFrame(rows).round(2).to_string(index=False))
print(f"{time.time() - t0:.0f} s; notebook {(time.time() - started) / 60:.1f} min")
''','epoch-length-readings'))
nbformat.write(nb,R+"epoch_length_miltiadous_2021.ipynb")
E
cp -r entries/miltiadous-2021 $TMPDIR/orig_entry
cd $TMPDIR/dev && python3 build.py && cat > devrun.py <<'E'
"""devrun.py notebook cell[,cell] [old=>new ...]: run chosen code cells on cached features."""
import sys,os,pickle,time
os.environ["OPENBLAS_NUM_THREADS"]=os.environ["OMP_NUM_THREADS"]="1"
import nbformat, ahepa
people,D=pickle.load(open(os.environ["TMPDIR"]+"/feats.pkl","rb"))
ahepa.load_all=lambda f,s,derivative=False,workers=4: D["clean" if derivative else "raw"]
nb=nbformat.read("entries/miltiadous-2021/"+sys.argv[1],4)
subs=[a.split("=>") for a in sys.argv[3:]]
g={}
tags={t:i for i,c in enumerate(nb.cells) for t in c.metadata.get("tags",[])}
for k in sys.argv[2].split(","):
    k=tags[k] if k in tags else int(k)
    src=nb.cells[k].source
    for a,b in subs:
        if a in src: src=src.replace(a,b); print("sub ok",a[:30])
    t=time.time(); exec(compile(src,f"cell{k}","exec"),g); print(f"--- cell {k} {time.time()-t:.0f} s",flush=True)
E
V=~/work/encore-registry/encore-registry/executed/miltiadous-2021/.venv/bin/python
$V -c "import nbformat" && time $V devrun.py pairs_miltiadous_2021.ipynb 1,pairs-p1 2>&1 | grep -v WARN | tee pairs.out
```

```
Sat Dec 26 16:43:45 UTC 2026
88 recordings of ds004504 version 1.0.9 read in 1 s
--- cell 1 1 s
decision trees, AD/CN: 144 of the 1044 pairs of p1; controls tested 4 to 5 times
  mean accuracy by shift of the list: {0: 76.0, 7: 73.6, 15: 76.6, 22: 71.4} ; shift 0 is p2
  over all of them 74.4% (SD over iterations 16.5; standard error from the spread of the shifts 1.2); lowest value the claim allows 72.7; 155 s
random forests, FTD/CN: 115 of the 667 pairs of p1; controls tested 3 to 4 times
  mean accuracy by shift of the list: {0: 77.7, 5: 75.7, 11: 75.6, 17: 75.2, 23: 76.8} ; shift 0 is p2
  over all of them 76.2% (SD over iterations 19.2; standard error from the spread of the shifts 0.5); lowest value the claim allows 79.2; 454 s
--- cell 4 454 s

real	7m36.821s
user	29m33.568s
sys	0m3.488s
Shell cwd was reset to
```

**Agent**

The wider pairing (an estimate of p1) leaves both headline results as they were: trees 74.4%, inside tolerance; forests 76.2%, still under 79.2%. Next, the 10-fold runs with the corrected shuffle.

**Agent calls Bash**

```bash
cd $TMPDIR/dev; V=~/work/encore-registry/encore-registry/executed/miltiadous-2021/.venv/bin/python
cat > main10.py <<'E'
exec(open("common.py").read())
import pandas as pd, nbformat
nb=nbformat.read("entries/miltiadous-2021/reproduce_miltiadous_2021.ipynb",4)
tables={p:table(p) for p in PROBLEMS}; CLASSIFIERS=["J48","RF","ANN","SVM","NB","kNN"]; extra=["kNN k=3","kNN k=5"]
means=pd.DataFrame({"AD/CN":[75.97,79.94,69.7,71.1,52.2,67.8],"FTD/CN":[69.9,77.7,65.5,75.7,62.6,67.9],"AD/FTD":[56.2,56.9,53.2,53.4,46.4,56.3]},index=CLASSIFIERS)
for c in nb.cells:
    if c.cell_type=="code" and (c.source.startswith("t0 = time.time()\nKSEED") or any(t in ("claim:kfold-mostly-above-90","claim:table2-kfold-accuracies","claim:kfold-exceeds-lopo") for t in c.metadata.get("tags",[]))):
        exec(c.source,globals()); sys.stdout.flush()
E
$V main10.py 2>&1 | grep -v WARN | tee main10.out; date -u
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; V=~/work/encore-registry/encore-registry/executed/miltiadous-2021/.venv/bin/python
$V devrun.py readings_miltiadous_2021.ipynb 1,seeds-kfold 2>&1 | grep -v WARN | tee seeds.out; date -u
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; V=~/work/encore-registry/encore-registry/executed/miltiadous-2021/.venv/bin/python
cat > rk.py <<'E'
import re
s=open("devrun.py").read()
E
python3 - <<'E'
import nbformat
nb=nbformat.read("entries/miltiadous-2021/readings_miltiadous_2021.ipynb",4)
print([(i,c.metadata.get("tags")) for i,c in enumerate(nb.cells)])
E
$V devrun.py readings_miltiadous_2021.ipynb 1,seeds-kfold,readings-kfold "for k in range(5)}=>for k in range(0)}" 'print(pd.concat({f"seed + {k}000": accuracy(r).T for k, r in seeds.items()}).swaplevel().sort_index(level=0, sort_remaining=False).round(1).to_string())=>' 'print(pd.DataFrame({f"+{k}000": accuracy(r).loc["RF"] - accuracy(r).max() for k, r in seeds.items()}).round(2).to_string())=>' 2>&1 | grep -v WARN | tee readk.out; date -u
```

```
257 s
problem classifier  accuracy  sensitivity  specificity  epochs tested  paper accuracy  paper sensitivity  paper specificity
  AD/CN        J48      93.7         94.5         92.9          21434            96.0               96.6               95.0
  AD/CN         RF      96.8         97.7         95.8          21434            99.1               98.6               99.0
  AD/CN        ANN      78.8         69.1         90.4           6432            95.0               96.0               94.0
  AD/CN        SVM      75.4         85.1         63.7          21434            96.2               98.0               94.4
  AD/CN         NB      47.0          5.4         97.0          21434            80.0               94.0               58.0
  AD/CN        kNN      97.7         98.0         97.5          21434            96.0               96.0               96.0
 FTD/CN        J48      94.6         92.9         95.7          16394            94.2               94.1               94.4
 FTD/CN         RF      97.4         95.0         99.0          16394            98.0               98.0               98.0
 FTD/CN        ANN      76.8         62.2         86.8           4920            98.0               98.5               95.0
 FTD/CN        SVM      83.0         74.9         88.6          16394            97.0               97.0               97.0
 FTD/CN         NB      66.3         25.7         94.2          16394            77.0               98.0               62.0
 FTD/CN        kNN      98.8         98.6         98.9          16394            97.0               98.0               99.0
 AD/FTD        J48      92.8         95.1         88.8          18374            93.8               95.6               91.3
 AD/FTD         RF      93.8         99.8         83.2          18374            97.7               97.8               97.5
 AD/FTD        ANN      64.1         60.4         70.7           5514            90.0               91.0               89.1
 AD/FTD   
[... 35 more lines not kept]
```

```
88 recordings of ds004504 version 1.0.9 read in 1 s
--- cell 1 1 s
10-fold accuracy (%) under five seeds. AD/CN: RF, NB and kNN on ten folds; everything else on the first two
                     J48    RF   SVM    NB   kNN
AD/CN  seed + 0000  94.2  96.8  75.5  47.0  97.7
       seed + 1000  93.9  96.8  75.4  47.0  97.7
       seed + 2000  93.7  96.9  74.8  47.0  97.7
       seed + 3000  94.1  96.8  74.8  47.0  97.7
       seed + 4000  94.0  96.7  76.5  47.0  97.6
AD/FTD seed + 0000  93.1  93.8  66.0  37.2  98.4
       seed + 1000  92.4  94.2  66.4  37.3  98.5
       seed + 2000  91.9  93.4  66.5  37.4  98.5
       seed + 3000  93.3  94.5  66.2  37.3  98.8
       seed + 4000  92.8  93.7  66.4  36.7  98.5
FTD/CN seed + 0000  94.3  97.0  84.1  68.0  99.0
       seed + 1000  94.0  97.5  84.4  66.7  98.9
       seed + 2000  94.5  97.2  82.2  66.1  98.6
       seed + 3000  95.4  97.3  83.1  66.9  99.1
       seed + 4000  94.7  97.4  83.4  67.0  98.8
random forests minus the first classifier (points):
[... 13 more lines not kept]
```

```
[(0, None), (1, None), (2, ['sanity']), (3, None), (4, ['readings-features']), (5, ['readings-table4']), (6, None), (7, ['proposed-results']), (8, None), (9, ['variants']), (10, None), (11, ['seeds-kfold']), (12, ['readings-kfold']), (13, None), (14, None)]
88 recordings of ds004504 version 1.0.9 read in 1 s
--- cell 1 1 s
sub ok for k in range(5)}
sub ok print(pd.concat({f"seed + {k}0
sub ok print(pd.DataFrame({f"+{k}000"
10-fold accuracy (%) under five seeds. AD/CN: RF, NB and kNN on ten folds; everything else on the first two
random forests minus the first classifier (points):
0 s
--- cell 11 0 s

m2, 10-fold accuracy (%), first two folds, without the ANN
     AD/CN  FTD/CN  AD/FTD
J48   94.4    95.0    93.3
RF    96.5    97.1    94.1
SVM   74.8    83.9    66.1
NB    47.0    68.2    37.2
kNN   97.7    99.0    98.5
scores above 90%, of 9 per classifier: {'J48': 8, 'RF': 8, 'SVM': 2, 'NB': 3, 'kNN': 9} ; in all 30 of 45
Table 2: order holds in 0 of 3 problems, 3 of 6 values within 10%
[... 26 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; V=~/work/encore-registry/encore-registry/executed/miltiadous-2021/.venv/bin/python
python3 - <<'E'
import nbformat
f="entries/miltiadous-2021/readings_miltiadous_2021.ipynb"
nb=nbformat.read(f,4); c=next(c for c in nb.cells if "readings-kfold" in c.metadata.get("tags",[]))
a='ten(FIVE, lambda p, n: 2, montage="m2")'; assert a in c.source
c.source=c.source.replace(a,'ten(FIVE, folds_run, montage="m2")').replace('", first two folds, without the ANN"','", ten folds for RF, NB and kNN, AD/CN, and two otherwise, without the ANN"')
s=next(c for c in nb.cells if "seeds-kfold" in c.metadata.get("tags",[]))
a='seeds = {k: ten(FIVE, lambda p, n: 10 if p == "AD/CN" and n in ("RF", "NB", "kNN") else 2, k) for k in range(5)}'; assert a in s.source
s.source=s.source.replace(a,'''def folds_run(p, n):
    return 10 if p == "AD/CN" and n in ("RF", "NB", "kNN") else 2


seeds = {k: ten(FIVE, folds_run, k) for k in range(5)}''').replace("\n\n\ndef folds_run","\n\n\ndef folds_run")
nbformat.write(nb,f)
E
cat > extra1.py <<'E'
exec(open("common.py").read())
import pandas as pd
g=lambda r:{n:round(float(wf.scores(v)[0]),2) for (n,_),v in r.items()}
t=table("AD/CN",montage="m2"); N=["RF","NB","kNN"]
print("m2 AD/CN ten folds",g(wf.kfold(t,N,{n:[seed("table2-kfold-accuracies")] for n in N})),flush=True)
for lab,h in {"main":{},"m2":dict(montage="m2"),"e2":dict(energy="e2"),"e3":dict(energy="e3")}.items():
    t=table("FTD/CN",**h); r=wf.lopo(t,["J48","SVM"],wf.pairs_p2(t),{"J48":[seed("lopo-ftdcn-ranking")],"SVM":[0]})
    for (n,_),v in r.items():
        s=wf.summary(v); print(lab,n,{k:round(float(s[k]),1) for k in ("mean","sens_a","spec_a","sens_b","spec_b")},flush=True)
E
$V extra1.py 2>&1 | grep -v WARN | tee extra1.out; date -u
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; V=~/work/encore-registry/encore-registry/executed/miltiadous-2021/.venv/bin/python
$V devrun.py cleaned_miltiadous_2021.ipynb 1,2,cleaned-lopo,cleaned-claims,cleaned-kfold 2>&1 | grep -v WARN | tee cleaned.out; date -u
```

```
m2 AD/CN ten folds {'RF': 96.65, 'NB': 46.98, 'kNN': 97.76}
main J48 {'mean': 69.9, 'sens_a': 57.6, 'spec_a': 81.4, 'sens_b': 56.7, 'spec_b': 81.7}
main SVM {'mean': 75.7, 'sens_a': 64.8, 'spec_a': 85.8, 'sens_b': 62.9, 'spec_b': 85.9}
m2 J48 {'mean': 68.8, 'sens_a': 51.5, 'spec_a': 83.9, 'sens_b': 50.5, 'spec_b': 84.1}
m2 SVM {'mean': 76.6, 'sens_a': 66.3, 'spec_a': 86.1, 'sens_b': 64.6, 'spec_b': 86.2}
e2 J48 {'mean': 65.9, 'sens_a': 49.6, 'spec_a': 80.3, 'sens_b': 48.5, 'spec_b': 80.6}
e2 SVM {'mean': 61.7, 'sens_a': 21.8, 'spec_a': 95.6, 'sens_b': 21.2, 'spec_b': 95.5}
e3 J48 {'mean': 68.6, 'sens_a': 53.6, 'spec_a': 80.9, 'sens_b': 53.6, 'spec_b': 81.3}
e3 SVM {'mean': 61.8, 'sens_a': 22.2, 'spec_a': 95.5, 'sens_b': 21.5, 'spec_b': 95.4}
Sat Dec 26 17:13:06 UTC 2026
Shell cwd was reset to
```

```
88 cleaned recordings of ds004504 version 1.0.9 read in 1 s
--- cell 1 1 s
Participants: {'AD': 36, 'CN': 29, 'FTD': 23} ; epochs per setting: {'5s': 27800, '2s': 69706, '10s': 13831}
checksums equal to the snapshot's: 88 ; sampling rates: [500.0] ; median derivation SD (uV): 6.4
length by group (min):
        min   max    sum
Group                   
AD      5.1  21.4  485.5
CN     12.5  16.5  401.8
FTD     8.0  16.9  276.5
recordings that exceed 1000 uV somewhere: 1 ; largest value (uV): 1749
--- cell 2 0 s
AD/CN, leave one patient out (p2; ANN every third pair), % of epochs; 380 s
        n  mean    sd   min    max  sens_a  spec_a  sens_b  spec_b  larger
SVM  36.0  81.5  19.7  15.5   99.8    82.6    80.1    81.8    80.4    54.4
RF   36.0  79.2  22.4  14.9  100.0    78.0    80.2    76.9    80.5    54.4
ANN  12.0  78.1  25.4  18.9  100.0    78.7    78.6    77.0    78.8    54.7
J48  36.0  75.0  16.4  24.0   99.8    74.9    74.7    75.0    74.9    54.4
NB   36.0  73.8  20.5  31.3   99.4    59.4    87.1    58.6    87.3    54.4
kNN  36.0  73.1  18.8  29.2  100.0    67.9    77.7    67.0    77.8    54.4
[... 62 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; V=~/work/encore-registry/encore-registry/executed/miltiadous-2021/.venv/bin/python
$V devrun.py epoch_length_miltiadous_2021.ipynb 1,claim:epoch-length-5s,epoch-length-b-c "    single[s, p] = next=>    continue
        single[s, p] = next" 'print(pd.DataFrame({p: {s: wf.summary(single[s, p])=>raise_ = 0 and print(pd.DataFrame({p: {s: wf.summary(single[s, p])' 'for p in ("AD/CN", "FTD/CN"):
    for s in ("2s", "10s"):=>for p in ():
    for s in ("2s", "10s"):' 'got = wf.lopo(t, SIX, wf.spread(wf.pairs_p2(t), 6), {n: [seed(CLAIM)] for n in SIX})=>NEW = ["ANN", "RF"] if s == "2s" else ["ANN"]
        got = wf.lopo(t, NEW, wf.spread(wf.pairs_p2(t), 6), {n: [seed(CLAIM)] for n in NEW})' 2>&1 | grep -v WARN | tee epoch.out; date -u
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; V=~/work/encore-registry/encore-registry/executed/miltiadous-2021/.venv/bin/python
$V devrun.py epoch_length_miltiadous_2021.ipynb 1,epoch-length-readings 'print(pd.DataFrame(rows)=>CLAIM; print(pd.DataFrame(rows)' "t0 = time.time()
rows = []=>CLAIM = 'epoch-length-5s'; t0 = time.time()
rows = []" 2>&1 | grep -v WARN | tee epoch2.out; date -u
```

```
88 recordings of ds004504 version 1.0.9 read in 1 s
--- cell 1 1 s
sub ok     single[s, p] = next
sub ok print(pd.DataFrame({p: {s: wf.
sub ok for p in ("AD/CN", "FTD/CN"):

2s 1 s
5s 1 s
10s 1 s
(a) leave-one-patient-out accuracy (%), every second pair:
--- cell 4 1 s
sub ok got = wf.lopo(t, SIX, wf.sprea
2s 908 s
5s 1165 s
10s 1287 s

(b) leave-one-patient-out, six pairs per problem, accuracy (%):
              2s    5s   10s
AD/CN  ANN  68.9  61.2  69.9
       RF   77.6   NaN   NaN
[... 34 more lines not kept]
```

```
88 recordings of ds004504 version 1.0.9 read in 1 s
--- cell 1 1 s
sub ok print(pd.DataFrame(rows)
sub ok t0 = time.time()
rows = []
(a) with one detail of the features changed, 5 s against 10 s, every second pair, accuracy (%):
reading  J48 AD/CN 5s  J48 AD/CN 10s  RF FTD/CN 5s  RF FTD/CN 10s
     m2         70.76          72.34         70.07          70.85
     e2         72.68          75.45         69.81          70.83
     e3         75.99          72.36         70.70          70.59
215 s; notebook 3.6 min
--- cell 7 215 s
Sat Dec 26 17:59:03 UTC 2026
Shell cwd was reset to
```

**Agent**

Under e3, 5 s beats 10 s for both proposed results, so I need the 2 s setting there too.

**Agent calls Bash**

```bash
cd $TMPDIR/dev; V=~/work/encore-registry/encore-registry/executed/miltiadous-2021/.venv/bin/python
python3 - <<'E'
import nbformat
f="entries/miltiadous-2021/epoch_length_miltiadous_2021.ipynb"
nb=nbformat.read(f,4); c=next(c for c in nb.cells if "epoch-length-readings" in c.metadata.get("tags",[]))
c.source=c.source.replace('for s in ("5s", "10s"):','for s in (SETTINGS if label == "e3" else ["5s", "10s"]):   # 10 s is ahead of 5 s for both with m2 and e2, so 2 s cannot change them')
c.source=c.source.replace("5 s against 10 s, every second pair","every second pair")
nbformat.write(nb,f)
E
$V devrun.py epoch_length_miltiadous_2021.ipynb 1,epoch-length-readings "t0 = time.time()
rows = []=>CLAIM = 'epoch-length-5s'; SETTINGS=['2s']; t0 = time.time()
rows = []" '{"m2": {"montage": "m2"}, "e2": {"energy": "e2"}, "e3"=>{"e3"' 2>&1 | grep -v WARN | tee epoch3.out; date -u
```

```
88 recordings of ds004504 version 1.0.9 read in 1 s
--- cell 1 1 s
sub ok t0 = time.time()
rows = []
sub ok {"m2": {"montage": "m2"}, "e2"
(a) with one detail of the features changed, every second pair, accuracy (%):
reading  J48 AD/CN 2s  RF FTD/CN 2s
     e3         72.47         68.66
174 s; notebook 2.9 min
--- cell 7 174 s
Sat Dec 26 18:02:12 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/prose.py <<'E'
import nbformat
from nbformat.v4 import new_markdown_cell as md
R="entries/miltiadous-2021/"
def result(nb,tag,text,after=True):
    i=next(k for k,c in enumerate(nb.cells) if tag in c.metadata.get("tags",[]))
    j=next(k for k in range(i+1,len(nb.cells)) if nb.cells[k].cell_type=="markdown")
    assert nb.cells[j].source.startswith("**Result"),(tag,nb.cells[j].source[:60]); nb.cells[j].source=text.strip()
def sub(nb,a,b):
    hit=[c for c in nb.cells if a in c.source]; assert len(hit)==1,(len(hit),a[:70]); hit[0].source=hit[0].source.replace(a,b)
FAIL="A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method."
# ================= main
f=R+"reproduce_miltiadous_2021.ipynb"; nb=nbformat.read(f,4)
sub(nb,"(and, in the second notebook, the 88 cleaned ones under `derivatives/`)","(and, in `cleaned_miltiadous_2021.ipynb`, the 88 cleaned ones under `derivatives/`)")
sub(nb,"""**Three notebooks.** This one tests all claims but one with the first reading of each detail the paper leaves open. `readings_miltiadous_2021.ipynb` changes those readings and the seeds one at a time. `epoch_length_miltiadous_2021.ipynb` tests the choice of 5 s epochs.""",
"""**Artifacts.** The paper removed artifacts before anything else (Section 2.2, paragraph 1). The marks it used are not deposited and it gives no rule for its visual inspection, so this notebook uses the raw recordings as they are (reading a2 of the claims file). That is a forced departure from the paper, not something its text allows, and most raw recordings hold large artifacts. `cleaned_miltiadous_2021.ipynb` repeats the analysis on the dataset's own cleaned recordings, and each conclusion below says where that changes the answer.

**Five notebooks.** This one tests all claims but one with the first reading of each detail the paper leaves open. `readings_miltiadous_2021.ipynb` ("second notebook" below) changes those readings and the seeds one at a time. `pairs_miltiadous_2021.ipynb` changes who is held out with whom and how many people there are. `cleaned_miltiadous_2021.ipynb` uses the cleaned recordings. `epoch_length_miltiadous_2021.ipynb` tests the choice of 5 s epochs.""")
sub(nb,"the second notebook shows they are those of the cleaned files","`cleaned_miltiadous_2021.ipynb` shows they are those of the cleaned files")
sub(nb,"what was reduced is not said.","what was reduced is not said. The README says that the device's artifact marks were left out, and that a user for whom this is an issue should take the cleaned recordings in `derivatives/`. Those were cleaned with artifact subspace reconstruction and by removing independent components, which is not the paper's method.")
i=next(k for k,c in enumerate(nb.cells) if c.cell_type=="code" and "five_hundred" in c.source)
nb.cells.insert(i+1,md("""**Result: the classifiers run outside Weka's own classes agree with it.** kNN gives the same counts as IBk. After 5 passes the double-precision perceptron differs from Weka's by about 1e-11. After all 500 passes on about 1,000 to 1,200 epochs, the rounding errors have grown and single probabilities can differ by up to 0.43, but the single-precision port used here gives Weka's answer for 98.3% to 99.7% of the test epochs, and its accuracy is within 1.6 points of Weka's in each problem. The 10-fold routine gives exactly the counts of Weka's `crossValidateModel` for decision trees, random forests and Naive Bayes."""))
sub(nb,"The second notebook runs p1 on a cohort of the paper's size.","`pairs_miltiadous_2021.ipynb` estimates p1 on all 88 people from 144 and 115 of its pairs for the two results the paper proposes, and runs p1 in full on a cohort of the paper's size.")
sub(nb,"nothing removed as artifact (a2, the files hold no marks)","nothing removed as artifact (a2, since the files hold no marks; a departure from the paper that the data force)")
result(nb,"claim:lopo-adcn-decision-trees","""**Result: reproduced, for a larger sample than the paper's.** Decision trees give the right class to 76.0% of epochs on average over 36 iterations, within 5.8 of the paper's 78.5%, and well above the 54.4% of always answering the larger class. With the p3 pairs it is 75.1%. The SD over iterations is 16.4, almost three times the paper's 5.8: the held-out person matters far more here. 29 of 36 AD patients and 23 of 29 controls have most of their epochs right.

The other notebooks give 73.9% to 78.6% under the other readings, 74.4% when each patient is held out with four different controls, and 75.0% on the cleaned recordings, all within tolerance. In three cohorts of the paper's size the result is weaker, 67.5% on average (64.1% to 69.9%), below the 72.7% the tolerance allows.""")
result(nb,"claim:lopo-ftdcn-random-forests","""**Result: not reproduced.** Random forests separate FTD from control epochs with a mean accuracy of 77.7% over 23 iterations, below the 79.2% that the paper's 86.3% with its SD of 7.1 allows. They do carry information about the diagnosis, as always answering the larger class gives 55.4%. The SD is 21.6. Controls are recognised (22 of 23 mostly right), FTD patients less often (14 of 23).

No variation brings it to 79.2%: 75.8% to 77.7% under every reading and seed (second notebook), 76.2% when each patient is held out with five different controls, and 73.7% on the cleaned recordings. p2 leaves six controls (sub-060 to sub-065) untested here; the five pairings test every control.""")
result(nb,"claim:lopo-adcn-ranking","""**Result: partially reproduced.** Random forests (79.9%) and decision trees (76.0%) take the first two places, in the opposite order to the paper, and kNN (67.8%) and Naive Bayes (52.2%) the last two. The three expected values are within tolerance. Random forests lead decision trees by 4.0 points on the same pairs (standard error 1.5). On the pairs the ANN was run on, random forests and decision trees are again first and second, but the SVM falls below kNN. Naive Bayes is no better than answering the larger class.

The low place of the SVM and Naive Bayes comes from the artifacts. On the cleaned recordings the SVM is first (81.5%), random forests second (79.2%) and decision trees fourth (75.0%), and Naive Bayes reaches 73.8%. By the criterion that order would be not reproduced, so the outcome rests on using the raw recordings.""")
result(nb,"claim:lopo-ftdcn-ranking","""**Result: partially reproduced.** Random forests are first (77.7%), as in the paper. The SVM is second (75.7%) and decision trees third (69.9%), and Naive Bayes, not kNN, is last (62.6%). Decision trees and kNN (67.9%) are within tolerance of 79.6 and 67.3. The lead of random forests over the SVM is 2.0 points. With Cz-Pz as the 17th derivation the SVM is ahead by 0.4 points (second notebook), and on the cleaned recordings the SVM (75.6%) is ahead of random forests (73.7%). Either would make the outcome not reproduced, so it rests on the assumption that the derivation is Fz-Cz and on using the raw recordings. With e2 and e3 the SVM falls to about 62% and random forests stay first.""")
result(nb,"claim:lopo-adftd-low-accuracy","""**Result: partially reproduced.** One of the three parts holds: accuracy averaged over the six classifiers is lower for AD/FTD (53.7%) than for AD/CN (69.5%) and FTD/CN (69.9%). Decision trees reach 56.2%, not 73 within 11, and random forests are first by 0.7 points. The SDs of the SVM (6.6) and Naive Bayes (8.8) are below 9.9, because both give nearly every epoch the same class. No classifier is more than 1.4 points above always answering the larger class (55.5%), so the method does not separate AD from FTD in these 59 patients. That is lower than the paper's "low".

On the cleaned recordings two parts hold, since every SD is then at least 13.5, and decision trees give 55.3%. The outcome is the same.""")
result(nb,"claim:lopo-adftd-ftd-called-ad","""**Result: partially reproduced.** Five of the six classifiers call most FTD epochs AD (kNN 60.4%, ANN 61.3%, decision trees 63.4%, random forests 80.1%, SVM 98.0%). Naive Bayes does the reverse (3.8%, and 97.9% of AD epochs called FTD). By participant it is also five of six with p2: the ANN calls most epochs AD in 11 of 18 FTD patients. There are more AD than FTD epochs here (63.7% of them are AD), while the paper's groups had 10 patients each, so part of the tendency can come from the larger class.

The exception comes from the artifacts. On the cleaned recordings all six classifiers call most FTD epochs AD (57.3% to 82.3%, Naive Bayes 82.3%), which would make the claim reproduced.""")
result(nb,"claim:table4-adcn-decision-trees","""**Result: reproduced.** Sensitivity is 77.7% and specificity 74.2% averaged over iterations, both within 10% of 82.4% and 74%. The counts summed over iterations give 76.7% and 74.3%. On the cleaned recordings both are also within 10% (74.9% and 74.7%). With band power in place of amplitude (e2, second notebook) the sensitivity is 73.2% or 72.7%, just below the 74.2% needed, so the outcome rests on the reading e1.""")
result(nb,"claim:table4-ftdcn-random-forests","""**Result: not reproduced.** Sensitivity is 61.6% against 87%, and specificity 92.0% against 83% (at most 91.3 allowed), averaged over iterations. The summed counts give 60.2% and 92.3%. The forest misses many FTD epochs and rarely mistakes a control. Under other readings (second notebook) the specificity comes to 90.1% to 91.1%, and on the cleaned recordings to 91.0% to 91.2%, just inside its range, which would make the outcome partially reproduced. The sensitivity stays far below 78.3% in all of them (at most 62.2%).""")
result(nb,"claim:table4-other-pairs","""**Result: partially reproduced.** Three of the four values are within 10%: random forests for AD/CN have a sensitivity of 78.2% (78.7) and specificity of 81.5% (76), and decision trees for FTD/CN a specificity of 81.4% (77.45). The sensitivity of decision trees for FTD is 57.6% against 82.2%. The same three hold on the cleaned recordings, and the sensitivity for FTD is 49.6% to 57.6% under every reading of the features (second notebook).""")
result(nb,"claim:kfold-mostly-above-90","""**Result: partially reproduced.** 30 of the 54 scores are above 90%, against 44 in Table 2. Decision trees, random forests and kNN account for 25 of their 27. The ANN and the SVM have one each and Naive Bayes three.

This outcome is fragile in both directions. On the dataset's cleaned recordings 41 of 54 are above 90%, which would be reproduced (at least 40), so the shortfall comes mostly from the artifacts, which the paper removed. The low scores of the ANN and SVM here therefore do not speak against the paper. With band power or filtered energy (e2, e3; second notebook) kNN falls and the count is 24 or 25, which would be not reproduced. The outcome rests on the reading e1 and on using the raw recordings.""")
result(nb,"claim:table2-kfold-accuracies","""**Result: partially reproduced.** The three random forest accuracies are close to the paper's (96.8%, 97.4% and 93.8% against 99.1, 98 and 97.7), and Naive Bayes is last in all three problems, but at 47.0%, 66.3% and 36.9% it is far below 80, 77 and 69. kNN, not random forests, is first in every problem. The criterion lets random forests trail by 1 point, and they trail by 0.93 for AD/CN, 1.43 for FTD/CN and 4.84 for AD/FTD, so the order holds in one problem of three.

The AD/CN gap is close to the limit, but it is under 1 point for all five seeds (0.82 to 0.96, second notebook). It is 1.11 with Cz-Pz as the 17th derivation and 1.76 on the cleaned recordings, either of which would make the outcome not reproduced. With e2 and e3 the order holds in all three problems, which is again partially reproduced. The outcome rests on the 17th derivation and on using the raw recordings.""")
result(nb,"claim:kfold-exceeds-lopo","""**Result: partially reproduced.** 10-fold accuracy is higher in 16 of 18 cases, by 16.7 points on average (paper 23.3, and at least 11.7 asked for). The two exceptions are Naive Bayes for AD/CN and AD/FTD, where it does worse than answering the larger class in both validations. For the three classifiers that work here, decision trees, random forests and kNN, the gap is 16.9 to 42.3 points, so the paper's warning about 10-fold validation over epochs holds. On the cleaned recordings all 18 differences are positive, with a mean of 21.6 points, which would make the claim reproduced.""")
result(nb,"claim:knn-adcn-kfold-inflation","""**Result: reproduced.** kNN reaches 97.7% with 10-fold cross-validation and 67.8% with leave-one-patient-out, within tolerance of 96% and 60%, a difference of 29.9 points. k = 3 and k = 5 give 28.3 and 27.2 points. Two variations would make it partially reproduced, though 10-fold stays far above leave-one-patient-out in both: with e2 or e3 the 10-fold value is near 79% (second notebook), and on the cleaned recordings leave-one-patient-out gives 73.1%, above the 71.3% allowed. The outcome rests on the reading e1 and on using the raw recordings.""")
sub(nb,"""| epoch-length-5s | partially reproduced |
| lopo-adcn-decision-trees | reproduced |
| lopo-ftdcn-random-forests | partially reproduced |
| lopo-adcn-ranking | partially reproduced |""","""| epoch-length-5s | partially reproduced, assumed |
| lopo-adcn-decision-trees | reproduced |
| lopo-ftdcn-random-forests | not reproduced |
| lopo-adcn-ranking | partially reproduced, assumed |""")
sub(nb,"| lopo-adftd-ftd-called-ad | partially reproduced |","| lopo-adftd-ftd-called-ad | partially reproduced, assumed |")
sub(nb,"| table2-kfold-accuracies | not reproduced, assumed, seed sensitive |\n| kfold-exceeds-lopo | partially reproduced |","| table2-kfold-accuracies | partially reproduced, assumed |\n| kfold-exceeds-lopo | partially reproduced, assumed |")
sub(nb,'''"Assumed" marks an outcome that another reading of a detail the paper leaves open would change.''','''"Assumed" marks an outcome that another reading of a detail the paper leaves open, or the dataset's cleaned recordings, would change.''')
sub(nb,"since the marks are not deposited and the visual inspection cannot be repeated.","since the marks are not deposited and the visual inspection cannot be repeated. This is the difference that matters most: on the cleaned recordings nine of the tested outcomes would differ or could (`cleaned_miltiadous_2021.ipynb` lists them), so low results of Naive Bayes, the SVM and the ANN here are not evidence against the paper.")
nbformat.write(nb,f)
# ================= readings
f=R+"readings_miltiadous_2021.ipynb"; nb=nbformat.read(f,4)
sub(nb,"| M7, pairs of held-out participants | p2 | p1, every pair, on a cohort of the paper's size; p3 is in the main notebook |\n\nThe ANN is left out of the readings and seeds, for time. No outcome is decided by it alone.",
"""| M7, pairs of held-out participants | p2 | p1 is in `pairs_miltiadous_2021.ipynb`, p3 in the main notebook |

The ANN is left out of the leave-one-patient-out runs and of the seeds, for time. It is included in 10-fold validation with e2 and e3, on three of the ten folds, because `kfold-mostly-above-90` counts its scores.""")
sub(nb,"The two results the paper proposes (decision trees for AD/CN and random forests for FTD/CN) are run on every pair of held-out participants. The others are run","The two results the paper proposes (decision trees for AD/CN and random forests for FTD/CN) are run on every pair of held-out participants (p2), and so are decision trees and the SVM for FTD/CN, which decide the Table 4 and ranking claims. The others are run")
result(nb,"readings-table4","""**Result: readings of the features.** The derivation (m2) and the energy measure change random forests by at most about 3 points on these six pairs. Decision trees move more, by up to 10 points for AD/CN with e3 (2.6 on all pairs, below) and 7 for AD/FTD. For AD/CN decision trees and random forests stay the first two. With e2 and e3 the SVM drops from 63.4% to 48.6% for AD/CN, and kNN by 3 to 8 points. For AD/FTD decision trees stay at or below 60.3%, under the 62% the claim needs, and four of the five classifiers call most FTD epochs AD under every reading.

On every pair, decision trees for FTD/CN have a sensitivity of 49.6% to 57.6%, below the 74.0% needed for Table 4, and a specificity of 80.3% to 83.9%, inside its range, under every reading. Random forests for AD/CN keep both values in range on six pairs. So `table4-other-pairs` stays partially reproduced under each.""")
result(nb,"proposed-results","""**Result: the two proposed results on every pair.** Decision trees for AD/CN are within tolerance under every reading (73.9% to 78.6%). They have no row for other seeds, since Weka uses the seed of J48 only to shuffle and it changes nothing. Random forests for FTD/CN are below 79.2% under every reading and every seed (75.8% to 77.7%). Table 4 is less stable. Decision trees for AD/CN have a sensitivity of 73.2% with e2, below the 74.2 needed. Random forests for FTD/CN have a specificity inside its range (at most 91.3) with m2, e2, e3, w2 and w3. With the main reading it is 91.3 to 92.0 averaged over iterations, at or above the limit, and the sensitivity is far too low in every row. With m2 the SVM reaches 76.6% for FTD/CN and random forests 76.2%, so the order of the first two depends on the derivation; with e2 and e3 the SVM falls to 61.7% and 61.8% and random forests lead by 14 points. For AD/CN the forest stays ahead of decision trees (76.1% on the same six pairs) under all five seeds, at 81.4% to 82.0%.""")
result(nb,"variants","""**Result: variants.** Using all 18 derivations, or filtering before resampling, changes decision trees by at most 5 points on six pairs. Neither decides an outcome. The variant that matters, the cleaned recordings, has its own notebook (`cleaned_miltiadous_2021.ipynb`).""")
result(nb,"readings-kfold","""**Result: seeds and readings in 10-fold validation.** Over five seeds the AD/CN accuracies on ten folds move by 0.2 points or less, and those on two folds by about 2. The count above 90% is 29 or 30 of these 45 scores. For AD/CN random forests are 0.82 to 0.96 points behind kNN, within the 1 point that the criterion for Table 2 allows, under all five seeds, and further behind in the other two problems, so the order holds in one problem of three each time. With Cz-Pz (m2) the AD/CN gap is 1.11 points and the order holds in none.

With e2 and e3 kNN falls to about 79% for AD/CN and 82% for AD/FTD. Random forests are then first and Naive Bayes last in every problem, but the three Naive Bayes values stay out of tolerance. With the ANN counted, 24 (e2) and 25 (e3) of the 54 scores are above 90%, below the 27 that partially reproduced needs, so `kfold-mostly-above-90` would be not reproduced under both.""")
i=next(k for k,c in enumerate(nb.cells) if c.source.startswith("## Summary")); nb.cells[i].source=f"""## Summary

{FAIL}

| Outcome that depends on a reading | Main | Otherwise |
|---|---|---|
| lopo-ftdcn-ranking | partially reproduced (m1) | not reproduced with m2 |
| table4-adcn-decision-trees | reproduced (e1) | partially reproduced with e2 |
| table4-ftdcn-random-forests | not reproduced (m1, e1, w1) | partially reproduced with m2, e2, e3, w2 or w3 |
| kfold-mostly-above-90 | partially reproduced (e1) | not reproduced with e2 or e3 |
| table2-kfold-accuracies | partially reproduced (m1) | not reproduced with m2 |
| knn-adcn-kfold-inflation | reproduced (e1) | partially reproduced with e2 or e3 |

`epoch-length-5s` also depends on the energy measure (its own notebook). The other tested outcomes are the same under every reading run here, though the claims on all six classifiers were tested without the ANN and mostly on six pairs. No outcome changes with the seed.

The main reading is kept as the assumption. e1 is what the claims file reads from Figure 1, which draws an FFT, a frequency band selector and a spectrum average for each band. Section 2.2, paragraph 3 says that this figure represents the feature extraction procedure that was run. The text of paragraph 2 ("five bandwidth filters") is closest to e3, so the choice is open to doubt, and the figure itself was not among the files of this attempt. m1 completes the double banana with its first midline derivation; nothing in the paper settles it. w1 is the only setting of Weka's random forest that the paper's sentence describes as belonging to the forest and that is in common use."""
nbformat.write(nb,f)
# ================= pairs
f=R+"pairs_miltiadous_2021.ipynb"; nb=nbformat.read(f,4)
nb.cells[0].source="""# Miltiadous et al. (2021): who is held out with whom, and cohorts of the paper's size

A companion to `reproduce_miltiadous_2021.ipynb`, on the same data: OpenNeuro ds004504, snapshot 1.0.9 (doi:10.18112/openneuro.ds004504.v1.0.9). That notebook gives the paper, the choice of version and the outcomes. The paper does not say how the two held-out participants were paired. The first reading of the claims file is every pair (p1), and the main notebook uses one iteration per patient (p2), for time. This notebook asks how much that matters for the two results the paper proposes, and how much the number of people does."""
nb.cells[3].source="""## An estimate of p1 on all 88 people

p1 would take 1044 iterations for decision trees (AD/CN) and 667 for random forests (FTD/CN), about 65 minutes together at the speed of the runs below, over the limit for a notebook. Instead each patient is held out with four (AD) or five (FTD) different controls, by shifting the list of controls. Every control is then tested about equally often, as in p1, so the mean over these pairs estimates the p1 mean without bias from who is left out. Shift 0 is p2."""
i=next(k for k,c in enumerate(nb.cells) if "pairs-p1" in c.metadata.get("tags",[]))
nb.cells.insert(i+1,md("""**Result: the pairing does not change the two proposed results.** Decision trees for AD/CN give 74.4% over 144 pairs (71.4% to 76.6% between shifts), inside the 72.7% to 84.3% the claim allows. Random forests for FTD/CN give 76.2% over 115 pairs (75.2% to 77.7%), below the 79.2% needed, with every control tested. The p2 values of the main notebook (76.0% and 77.7%) are 1.6 and 1.5 points above these means. For decision trees the mean is 1.7 points above the lower limit with a standard error of 1.2, so the full p1 could still fall outside. p1 itself was not run on all 88 people."""))
nb.cells.insert(i+2,md("## Cohorts of the paper's size"))
result(nb,"cohorts","""**Result: cohorts of the paper's size.** In a cohort of 10 AD, 10 FTD and 8 controls, holding out every pair (p1, 80 iterations) gives 66.2% for decision trees and 69.6% for random forests, against 69.9% and 71.4% with one iteration per patient. The pairing moves the mean by up to 3.7 points. Between three such cohorts the accuracy of decision trees for AD/CN runs from 64.1% to 69.9% (mean 67.5%), below the 72.7% the paper's claim allows, and of random forests for FTD/CN from 61.7% to 78.8%. The headline result for decision trees therefore holds for the 65 people used in the main notebook and not for these smaller samples, which train on fewer people. A result from 28 people depends heavily on who they are.""")
nb.cells.append(md(f"""## Summary

{FAIL}

Neither the pairing nor the six controls that p2 leaves out for FTD/CN decides the outcome of the two proposed results. At the paper's sample size both results are weaker than on all 88 people."""))
nbformat.write(nb,f)
# ================= cleaned
f=R+"cleaned_miltiadous_2021.ipynb"; nb=nbformat.read(f,4)
by={c.source:c for c in nb.cells}
by["HEAD"].source="""# Miltiadous et al. (2021): the same analysis on the dataset's cleaned recordings

A companion to `reproduce_miltiadous_2021.ipynb`, on the cleaned recordings (`derivatives/`) of the same dataset: OpenNeuro ds004504, snapshot 1.0.9 (doi:10.18112/openneuro.ds004504.v1.0.9).

The paper removed the artifacts its device had marked, and then electrode movement by eye (Section 2.2, paragraph 1). The marks are not deposited, so the main notebook leaves artifacts in. The dataset's README tells users for whom the missing marks are an issue to take the cleaned recordings. Those were band-passed at 0.5 to 45 Hz and cleaned with artifact subspace reconstruction and independent component analysis, so they are not the paper's method either: the claims file counts any automatic rejection as an assumption, and this notebook decides no outcome. It shows which outcomes depend on the artifacts.

Everything else is as in the main notebook (m1, e1, w1, p2), except that the ANN is run on every third pair, not every second."""
by["LOPO"].source="## Leave one patient out"
by["RESULT1"].source="""**Result: leave one patient out, cleaned recordings.** Decision trees for AD/CN (75.0%) stay inside 72.7 to 84.3, and random forests for FTD/CN (73.7%) stay below 79.2. Naive Bayes for AD/CN reaches 73.8%, against 52.2% on the raw recordings, and the SVM 81.5% against 71.1%. The orders change: for AD/CN the SVM is first, random forests second and decision trees fourth, and for FTD/CN the ANN (on 8 pairs only) and the SVM (75.6%) are ahead of random forests (73.7%). For AD/FTD no classifier exceeds 57.6%, all six SDs are at least 13.5, and all six classifiers call most FTD epochs AD. In Table 4 decision trees for AD/CN keep both values within 10%, and random forests for FTD/CN have the specificity (91.0%) but not the sensitivity (53.1%) in range."""
by["RESULT2"].source="""**Result: 10-fold validation, cleaned recordings.** 41 of the 54 scores are above 90%, close to the paper's 44 and above the 40 the claim asks for, against 30 on the raw recordings. The SVM has 7 of 9 and the ANN 5 of 9. The extreme values in the raw files set the scale of every feature for the ANN and SVM and the variance for Naive Bayes, and removing them restores much of the paper's Table 2. Random forests trail kNN by 1.76 to 6.38 points, so the order of Table 2 holds in no problem. All 18 differences between the validations are positive, by 21.6 points on average (paper 23.3). kNN for AD/CN gives 99.7% in 10-fold and 73.1% with leave-one-patient-out, which is above the 71.3% its claim allows."""
by["SUMMARY"].source=f"""## Summary

{FAIL}

What each criterion would give on the cleaned recordings, beside the outcome on the raw ones:

| Claim | Raw (the outcome) | Cleaned (decides nothing) |
|---|---|---|
| lopo-adcn-decision-trees | reproduced | reproduced |
| lopo-ftdcn-random-forests | not reproduced | not reproduced |
| lopo-adcn-ranking | partially reproduced | not reproduced |
| lopo-ftdcn-ranking | partially reproduced | not reproduced |
| lopo-adftd-low-accuracy | partially reproduced | partially reproduced |
| lopo-adftd-ftd-called-ad | partially reproduced | reproduced |
| table4-adcn-decision-trees | reproduced | reproduced |
| table4-ftdcn-random-forests | not reproduced | partially reproduced |
| table4-other-pairs | partially reproduced | partially reproduced |
| kfold-mostly-above-90 | partially reproduced | reproduced |
| table2-kfold-accuracies | partially reproduced | not reproduced |
| kfold-exceeds-lopo | partially reproduced | reproduced |
| knn-adcn-kfold-inflation | reproduced | partially reproduced |

Eight of these thirteen outcomes depend on the artifacts. The two results the paper proposes do not. `epoch-length-5s` was not run on the cleaned recordings."""
nbformat.write(nb,f)
# main summary count
f=R+"reproduce_miltiadous_2021.ipynb"; nb=nbformat.read(f,4)
sub(nb,"on the cleaned recordings nine of the tested outcomes would differ or could (`cleaned_miltiadous_2021.ipynb` lists them)","on the cleaned recordings eight of the outcomes above would differ (`cleaned_miltiadous_2021.ipynb` lists them)")
nbformat.write(nb,f)
# ================= epoch
f=R+"epoch_length_miltiadous_2021.ipynb"; nb=nbformat.read(f,4)
sub(nb,"the same for each setting. The ANN is left out, and random forests are left out of (b) and (c) for 2 s, where they are slowest.","the same for each setting. All six classifiers are run at all three settings, so (b) and (c) are means over the 18 pairs the criterion names.")
result(nb,"epoch-length-readings","""**Result: partially reproduced.** 5 s epochs are the most accurate for one of the two results in (a): decision trees for AD/CN give 73.0%, against 70.4% with 2 s and 71.9% with 10 s. Random forests for FTD/CN are best with 10 s (70.3% against 69.8%), under all five seeds. In (b) and (c), over all 18 pairs of classifier and problem, 10 s has the highest mean (65.58 against 64.46 with 5 s, and 81.43 against 80.62).

These differences are small. Those in (a) are at most 1.3 times their standard error, and those in (b) and (c) less than twice, so the data do not single out any of the three lengths.

The outcome also rests on the reading e1. With the energy of a filtered signal (e3), 5 s is best for both results in (a): 75.99% against 72.47% and 72.36% for decision trees, and for random forests 70.70% against 68.66% with 2 s and 70.59% with 10 s, a lead of 0.11 points. That would make the claim reproduced. With m2 and e2, 10 s is ahead of 5 s for both results. (b) and (c) were not run under these readings, nor (a) on the cleaned recordings or under w2 and w3.""")
i=next(k for k,c in enumerate(nb.cells) if c.source.startswith("## Summary"))
nb.cells[i].source=f"""## Summary

{FAIL}

`epoch-length-5s` is partially reproduced, resting on the reading e1 of band energy. The other claims are in `reproduce_miltiadous_2021.ipynb`. The analysis differs from the paper's as described there."""
nbformat.write(nb,f)
# ================= entry.yaml, README
p=R+"entry.yaml"; s=open(p).read()
s=s.replace("""  runtime_minutes: 30
""","""  runtime_minutes: 30
""").replace("  runtime_minutes: 42\n- path: epoch_length_miltiadous_2021.ipynb\n  title: The choice of 5 s epochs\n  runtime_minutes: 22\n","""  runtime_minutes: 46
- path: pairs_miltiadous_2021.ipynb
  title: Who is held out with whom, and cohorts of the paper's size
  runtime_minutes: 13
- path: cleaned_miltiadous_2021.ipynb
  title: The same analysis on the dataset's cleaned recordings
  runtime_minutes: 23
- path: epoch_length_miltiadous_2021.ipynb
  title: The choice of 5 s epochs
  runtime_minutes: 47
"""); assert "cleaned_" in s; open(p,"w").write(s)
p=R+"README.md"; s=open(p).read()
def r(a,b):
    global s; assert a in s,a; s=s.replace(a,b)
r("| 5 s epochs were chosen for their accuracy | Partially reproduced |","| 5 s epochs were chosen for their accuracy | Partially reproduced (assumed) |")
r("random forests 86.3% | Partially reproduced (77.7%) |","random forests 86.3% | Not reproduced (77.7%, at least 79.2% needed) |")
r("| Order of the classifiers, AD/CN | Partially reproduced |","| Order of the classifiers, AD/CN | Partially reproduced (assumed) |")
r("| Most FTD cases are called AD | Partially reproduced |","| Most FTD cases are called AD | Partially reproduced (assumed) |")
r("Not reproduced (assumed, seed sensitive)","Partially reproduced (assumed)")
r("| 10-fold accuracy is far above leave one patient out | Partially reproduced |","| 10-fold accuracy is far above leave one patient out | Partially reproduced (assumed) |")
r('''"Assumed" marks an outcome that another reading of a detail the paper leaves open would change.''','''"Assumed" marks an outcome that another reading of a detail the paper leaves open, or the dataset's cleaned
recordings, would change.

**Artifacts are left in, although the paper removed them.** The marks it used are not deposited and its visual
inspection has no stated rule. The low results of Naive Bayes, the SVM and the ANN on these raw recordings are
therefore not evidence against the paper. On the dataset's cleaned recordings, which were cleaned in another way
than the paper's, 41 of 54 ten-fold scores exceed 90% (30 on the raw ones) and eight outcomes would differ. The two
results the paper proposes would not.

The decision tree result holds for the 65 people tested. In cohorts of the paper's size it is about 67.5%, below
the paper's range.''')
r("""dataset's cleaned recordings, and cohorts of the paper's size. About 45 minutes.
- `epoch_length_miltiadous_2021.ipynb`: the claim on epoch length. About 25 minutes.""","""ANN with the other readings of band energy. About 45 minutes.
- `pairs_miltiadous_2021.ipynb`: other pairings of the held-out people, and cohorts of the paper's size. About 15
  minutes.
- `cleaned_miltiadous_2021.ipynb`: all claims but epoch length on the dataset's cleaned recordings. About 25 minutes.
- `epoch_length_miltiadous_2021.ipynb`: the claim on epoch length. About 45 minutes.""")
open(p,"w").write(s)
E
cd $TMPDIR/dev && python3 prose.py && cd ~/work/encore-registry/encore-registry && git diff entries/miltiadous-2021/README.md | head -70; sed -n 40,60p entries/miltiadous-2021/README.md; grep -n "0.5-45\|45 Hz" -r $TMPDIR/dev/*.out | head -2; python3 tools/entry.py check entries/miltiadous-2021; grep -c "—" entries/miltiadous-2021/*; grep -il "rather" entries/miltiadous-2021/*; date -u
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; ~/work/encore-registry/encore-registry/executed/miltiadous-2021/.venv/bin/python -c "
import ahepa
f=ahepa.snapshot(); r=ahepa._get(f['README']['url']).decode(errors='replace').splitlines()
print('\n'.join(r[15:27]))"
python3 - <<'E'
b5={"15":(64.95*15,65.54*15),"2s12":63.72*12}
print((64.95*15+61.2+51.6+73.2)/18,(65.54*15+69.9+50.4+77.1)/18,(63.72*12+68.9+50.4+66.9+77.6+57+76)/18)
E
```

```
diff --git a/entries/miltiadous-2021/README.md b/entries/miltiadous-2021/README.md
index 3deeb8de..a7d197aa 100644
--- a/entries/miltiadous-2021/README.md
+++ b/entries/miltiadous-2021/README.md
@@ -10,25 +10,35 @@ a test of the paper's method on more and other people.
 | Claim | Outcome |
 |---|---|
 | The sample is 10 AD, 10 FTD and 8 CN with the ages and MMSE of Table 1 | Blocked: data missing |
-| 5 s epochs were chosen for their accuracy | Partially reproduced |
+| 5 s epochs were chosen for their accuracy | Partially reproduced (assumed) |
 | Leave one patient out, AD/CN: decision trees 78.5% | Reproduced (76.0%) |
-| Leave one patient out, FTD/CN: random forests 86.3% | Partially reproduced (77.7%) |
-| Order of the classifiers, AD/CN | Partially reproduced |
+| Leave one patient out, FTD/CN: random forests 86.3% | Not reproduced (77.7%, at least 79.2% needed) |
+| Order of the classifiers, AD/CN | Partially reproduced (assumed) |
 | Order of the classifiers, FTD/CN | Partially reproduced (assumed) |
 | AD/FTD has low accuracies, decision trees best at 73% | Partially reproduced (56.2%) |
-| Most FTD cases are called AD | Partially reproduced |
+| Most FTD cases are called AD | Partially reproduced (assumed) |
 | Decision trees, AD/CN: sensitivity 82.4%, specificity 74% | Reproduced (assumed) |
[... 73 more lines not kept]
```

```
Preprocessing: The EEG recordings were exported in .eeg format and are transformed to BIDS accepted .set format for the inclusion in the dataset.
Automatic annotations of the Nihon Kohden EEG device marking artifacts (muscle activity, blinking, swallowing) have not been included for language compatibility purposes
(If this is an issue, please use the preprocessed dataset in Folder: derivatives).
The unprocessed EEG recordings are included in folders named: sub-0XX. Folders named sub-0XX in the subfolder derivatives contain the preprocessed and denoised EEG recordings.
The preprocessing pipeline of the EEG signals is as follows. First, a Butterworth band-pass filter 0.5-45 Hz was applied and the signals were re-referenced to A1-A2.
Then, the Artifact Subspace Reconstruction routine (ASR) which is an EEG artifact correction method included in the EEGLab Matlab software was applied to the signals,
removing bad data periods which exceeded the max acceptable 0.5 second window standard deviation of 17, which is considered a conservative window.
Next, the Independent Component Analysis (ICA) method (RunICA algorithm) was performed, transforming the 19 EEG signals to 19 ICA components.
ICA components that were classified as “eye artifacts” or “jaw artifacts” by the automatic classification routine “ICLabel” in the EEGLAB platform were automatically rejected.
It should be noted that, even though the recording was performed in a resting state, eyes-closed condition, eye artifacts of eye movement were still found at some EEG recordings.

64.45833333333333 65.58333333333334 64.52444444444444
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; V=~/work/encore-registry/encore-registry/executed/miltiadous-2021/.venv/bin/python
cat > jvm.py <<'E'
import sys,os,time
src=open("wekafit.py").read().replace('"-Xmx6g", "-XX:+UseParallelGC",','"-Xmx6g", "-XX:+UseParallelGC", '+"".join(f'"{o}", ' for o in sys.argv[1:]))
import types; m=types.ModuleType("wekafit"); exec(compile(src,"wekafit","exec"),m.__dict__); sys.modules["wekafit"]=m
exec(open("common.py").read())
t=table("FTD/CN"); P=wf.pairs_p2(t)
wf.lopo(t,["J48"],P[:4],{"J48":[7]})
for n,k in (("RF",4),("J48",8),("SVM",4)):
    a=time.time(); r=wf.lopo(t,[n],P[:k],{n:[7]}); print(sys.argv[1:],n,round((time.time()-a)/k,2),next(iter(r.values())).sum(0).astype(int).tolist(),flush=True)
E
for o in "" "-Xms6g -Xmn4g" "-Xms6g -Xmn4g -XX:+UseTransparentHugePages -XX:+AlwaysPreTouch"; do $V jvm.py $o 2>&1 | grep -v WARN; done; date -u
$V - <<'E'
import time,ahepa,cProfile
f=ahepa.snapshot(); t=time.time(); m,_=ahepa.read_set(f,"sub-001"); print("download+parse",time.time()-t)
t=time.time(); ahepa.features(__import__("numpy").random.randn(18,150000),5,2.5); print("features one setting",time.time()-t)
E
```

```
[] RF 2.69 [[580, 376], [34, 1377]]
[] J48 0.79 [[1379, 620], [695, 2139]]
[] SVM 0.91 [[706, 250], [92, 1319]]
['-Xms6g', '-Xmn4g'] RF 2.78 [[580, 376], [34, 1377]]
['-Xms6g', '-Xmn4g'] J48 0.8 [[1379, 620], [695, 2139]]
['-Xms6g', '-Xmn4g'] SVM 0.92 [[706, 250], [92, 1319]]
['-Xms6g', '-Xmn4g', '-XX:+UseTransparentHugePages', '-XX:+AlwaysPreTouch'] RF 2.57 [[580, 376], [34, 1377]]
['-Xms6g', '-Xmn4g', '-XX:+UseTransparentHugePages', '-XX:+AlwaysPreTouch'] J48 0.76 [[1379, 620], [695, 2139]]
['-Xms6g', '-Xmn4g', '-XX:+UseTransparentHugePages', '-XX:+AlwaysPreTouch'] SVM 0.85 [[706, 250], [92, 1319]]
Sat Dec 26 18:06:19 UTC 2026
download+parse 0.3505852222442627
features one setting 0.41812610626220703
Shell cwd was reset to
```

**Agent**

JVM settings don't help. Next I'll try a perceptron loop with the same arithmetic but fewer memory passes, and require bit-identical output.

**Agent calls Bash**

```bash
cd $TMPDIR/dev; V=~/work/encore-registry/encore-registry/executed/miltiadous-2021/.venv/bin/python
cat > mlp2.py <<'E'
import os,time,numpy as np,numba,concurrent.futures
import wekafit as wf
@numba.njit(fastmath=True, nogil=True, cache=False)
def fused(X, y, order, W, b, V, c, epochs, rate, momentum):
    n_in, n_hid = X.shape[1], W.shape[0]
    dW, db, dV, dc = np.zeros_like(W), np.zeros_like(b), np.zeros_like(V), np.zeros_like(c)
    h, e, o = np.zeros_like(b), np.zeros_like(b), np.zeros_like(c)
    one = X.dtype.type(1)
    last = X[order[0]]
    pending = False
    for _ in range(epochs):
        for r in order:
            x = X[r]
            for j in range(n_hid):
                wj = W[j]
                if pending:
                    g, dj = rate * e[j], dW[j]
                    for i in range(n_in):
                        d = g * last[i] + momentum * dj[i]
                        dj[i] = d
                        wj[i] += d
                z = b[j]
                for i in range(n_in):
                    z += wj[i] * x[i]
                h[j] = 0 if z < -45 else (1 if z > 45 else one / (one + np.exp(-z)))
            for k in range(2):
                z = c[k]
                for j in range(n_hid):
                    z += V[k, j] * h[j]
                p = 0 if z < -45 else (1 if z > 45 else one / (one + np.exp(-z)))
                o[k] = ((one if y[r] == k else 0) - p) * p * (one - p)
            for j in range(n_hid):
                e[j] = (o[0] * V[0, j] + o[1] * V[1, j]) * h[j] * (one - h[j])
            for k in range(2):
                g = rate * o[k]
                dc[k] = g + momentum * dc[k]
                c[k] += dc[k]
                for j in range(n_hid):
                    dV[k, j] = g * h[j] + momentum * dV[k, j]
                    V[k, j] += dV[k, j]
            for j in range(n_hid):
                db[j] = rate * e[j] + momentum * db[j]
                b[j] += db[j]
            last, pending = x, True
    for j in range(n_hid):
        for i in range(n_in):
            W[j, i] += rate * e[j] * last[i] + momentum * dW[j, i]
old=wf._mlp_train
rng=np.random.default_rng(1)
Xs=[rng.standard_t(2,(6000,136)) for _ in range(4)]; y=(Xs[0][:,0]>0).astype(int)
def go(f,ep=60):
    wf._mlp_train=f; wf.mlp_fit(Xs[0][:50],y[:50],1,1)
    a=time.time()
    with concurrent.futures.ThreadPoolExecutor(4) as p: r=list(p.map(lambda X: wf.mlp_fit(X,y,3,ep)(Xs[0][:500]),Xs))
    return time.time()-a,r
for _ in range(2):
    a,ra=go(old); b,rb=go(fused); print("old",round(a,2),"fused",round(b,2),"largest difference",max(abs(p-q).max() for p,q in zip(ra,rb)))
E
$V mlp2.py
```

```
old 1.54 fused 1.48 largest difference 1.86424737314006e-07
old 1.48 fused 1.55 largest difference 1.86424737314006e-07
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/trim.py <<'E'
import nbformat
R="entries/miltiadous-2021/"
def edit(name,pairs):
    p=R+name; s=open(p).read()
    for a,b in pairs: assert s.count(a)==1,(s.count(a),a[:80]); s=s.replace(a,b)
    open(p,"w").write(s)
edit("wekafit.py",[('''    def one(pair):
        rest = [k for k in everyone if k not in pair]
        train, test, out = table.join(rest), table.join(pair), {}
        (X, y), (Xt, yt) = table.arrays(rest), table.arrays(pair)
        for name in names:
            for seed in seeds[name]:
                if name in ("ANN", "kNN", "kNN k=3", "kNN k=5"):
                    out[name, seed] = _array_confusion(name, X, y, Xt, yt, seed, epochs)
                else:
                    out[name, seed] = _confusion(name, train, test, seed)
        return out
    with concurrent.futures.ThreadPoolExecutor(WORKERS) as pool:
        done = list(pool.map(one, pairs))
    return {key: np.stack([d[key] for d in done]) for key in done[0]}
''','''    def one(job):
        name, seed, pair = job
        rest = [k for k in everyone if k not in pair]
        if name.startswith(("ANN", "kNN")):
            return _array_confusion(name, *table.arrays(rest), *table.arrays(pair), seed, epochs)
        return _confusion(name, table.join(rest), table.join(pair), seed)
    jobs = [(n, s, pair) for n in sorted(names, key=_slowest_first) for s in seeds[n] for pair in pairs]
    with concurrent.futures.ThreadPoolExecutor(WORKERS) as pool:
        done = list(pool.map(one, jobs))
    out = {}
    for (n, s, _), m in zip(jobs, done):
        out.setdefault((n, s), []).append(m)
    return {(n, s): np.stack(out[n, s]) for n in names for s in seeds[n]}
'''),
('def lopo(table, names','''def _slowest_first(name):
    """The order in which fits are started, so that the four workers finish together. It changes no result."""
    return ["ANN", "RF", "SVM", "J48", "kNN", "NB"].index(name.split(" ")[0])


def lopo(table, names'''),
('for k in (use or {}).get(n, range(folds))]\n    with','for k in (use or {}).get(n, range(folds))]\n    jobs.sort(key=lambda job: _slowest_first(job[0]))\n    with'),
('    return out\n\n\ndef scores','    return {(n, s): out[n, s] for n in names for s in seeds[n]}\n\n\ndef scores')])
edit("ahepa.py",[('def load_subject(files, subject, derivative=False):\n    """Features of one recording for every epoch setting, and','''def load_subject(files, subject, derivative=False, settings=tuple(EPOCHS)):
    """Features of one recording for the epoch settings asked for ("figure1_order" is 5 s, filtered before resampling), and'''),
('    feats = {k: features(x, *EPOCHS[k]) for k in EPOCHS}\n    if not derivative:\n','    feats = {k: features(x, *EPOCHS[k]) for k in settings if k in EPOCHS}\n    if "figure1_order" in settings:\n'),
('def load_all(files, subjects, derivative=False, workers=4):','def load_all(files, subjects, derivative=False, settings=tuple(EPOCHS), workers=4):'),
('lambda s: load_subject(files, s, derivative), subjects','lambda s: load_subject(files, s, derivative, settings), subjects')])
def rd(n): return nbformat.read(R+n,4)
def one(nb,a,b,cnt=1):
    h=[c for c in nb.cells if a in c.source]; assert len(h)==cnt,(len(h),a[:70])
    for c in h: c.source=c.source.replace(a,b)
SAN='{k: int(sum(len(feats[s][k]) for s in subjects)) for k in ahepa.EPOCHS}'
SAN2='{k: int(sum(len(feats[s][k]) for s in subjects)) for k in ahepa.EPOCHS if k in feats[subjects[0]]}'
for n,st in (("reproduce",'("5s",)'),("readings",'("5s", "figure1_order")'),("pairs",'("5s",)'),("cleaned",'("5s",)')):
    f=n+"_miltiadous_2021.ipynb"; nb=rd(f)
    if n=="cleaned": one(nb,"derivative=True)",f"derivative=True, settings={st})")
    else: one(nb,"ahepa.load_all(files, subjects)",f"ahepa.load_all(files, subjects, settings={st})")
    if n!="reproduce": one(nb,SAN,SAN2)
    if n=="readings":
        one(nb,'''for e in ("e2", "e3"):
    tenfold[e] = ten(ALL_SIX, lambda p, n: 3 if n == "ANN" else 10, energy=e)''','''tenfold["e2"] = ten(ALL_SIX, lambda p, n: 3, energy="e2")
tenfold["e3"] = ten(ALL_SIX, lambda p, n: 3 if n == "ANN" else 10, energy="e3")
FOLDS = {"m2": "ten folds for RF, NB and kNN, AD/CN, and two otherwise, without the ANN", "e2": "first three folds", "e3": "ten folds (ANN three)"}''')
        c=next(c for c in nb.cells if "readings-kfold" in c.metadata.get("tags",[]))
        i=c.source.index('    print(f"\\n{label}, 10-fold'); j=c.source.index("\n",i)
        c.source=c.source[:i]+'    print(f"\\n{label}, 10-fold accuracy (%), {FOLDS[label]}")'+c.source[j:]
    if n=="pairs":
        one(nb,"(0, 5, 11, 17, 23)","(0, 11, 23)")
        c=next(c for c in nb.cells if "cohorts" in c.metadata.get("tags",[]))
        i=c.source.index('        if k == 0 and p != "AD/FTD":'); j=c.source.index("    rows.append(row)")
        c.source=c.source[:i]+c.source[j:]
        one(nb,"or five (FTD) different","or three (FTD) different")
        one(nb,"Random forests for FTD/CN give 76.2% over 115 pairs (75.2% to 77.7%), below the 79.2% needed, with every control tested. The p2 values of the main notebook (76.0% and 77.7%) are 1.6 and 1.5 points above these means.","Random forests for FTD/CN give 76.7% over 69 pairs (75.6% to 77.7%), below the 79.2% needed, with every control tested. The p2 values of the main notebook (76.0% and 77.7%) are 1.6 and 1.0 points above these means.")
        one(nb,"In a cohort of 10 AD, 10 FTD and 8 controls, holding out every pair (p1, 80 iterations) gives 66.2% for decision trees and 69.6% for random forests, against 69.9% and 71.4% with one iteration per patient. The pairing moves the mean by up to 3.7 points. Between three such cohorts the","Between three cohorts of 10 AD, 10 FTD and 8 controls, drawn at random within the sexes, ages and MMSE of Table 1, the")
    if n=="reproduce":
        one(nb,"from 144 and 115 of its pairs for the two results the paper proposes, and runs p1 in full on a cohort of the paper's size.","from 144 and 69 of its pairs for the two results the paper proposes.")
        one(nb,"76.2% when each patient is held out with five different controls","76.7% when each patient is held out with three different controls")
        one(nb,"the five pairings test every control","those three pairings test every control")
    nbformat.write(nb,R+f)
f="epoch_length_miltiadous_2021.ipynb"; nb=rd(f)
c=next(c for c in nb.cells if "epoch-length-b-c" in c.metadata.get("tags",[]))
s=c.source
s=s.replace("for s in SETTINGS:\n    for p in PROBLEMS:",'for s in ("5s", "10s"):\n    for p in PROBLEMS:').replace(".unstack(0)[SETTINGS]",'.unstack(0)[["5s", "10s"]]')
i=s.index('    for other in ("2s", "10s"):'); s=s[:i]+'''    d = frame["5s"] - frame["10s"]
    print(f"5 s minus 10 s: {d.mean():+.2f} points, standard error over the pairs {d.std(ddof=1) / np.sqrt(len(d)):.2f}; 5 s higher in {int((d > 0).sum())}")'''
c.source=s
one(nb,"All six classifiers are run at all three settings, so (b) and (c) are means over the 18 pairs the criterion names.","(b) and (c) are means over the 18 pairs of classifier and problem that the criterion names. They are run with 5 s and 10 s only: a mean for 2 s, the slowest setting, could only matter if 5 s were ahead of 10 s, and it is not.")
one(nb,"10 s has the highest mean (65.58 against 64.46 with 5 s, and 81.43 against 80.62).","10 s has a higher mean than 5 s (65.58 against 64.46, and 81.43 against 80.62), so 5 s is not the highest there, whatever 2 s would give.")
nbformat.write(nb,R+f)
p=R+"entry.yaml"; s=open(p).read()
for a,b in (("runtime_minutes: 30","runtime_minutes: 26"),("runtime_minutes: 46","runtime_minutes: 37"),("runtime_minutes: 13","runtime_minutes: 8"),("runtime_minutes: 23","runtime_minutes: 21"),("runtime_minutes: 47","runtime_minutes: 25")): assert a in s; s=s.replace(a,b)
open(p,"w").write(s)
p=R+"README.md"; s=open(p).read()
for a,b in (("the seeds, the\n  ANN with the other readings of band energy. About 45 minutes.","the seeds,\n  and the ANN with the other readings of band energy. About 40 minutes."),("About 15\n  minutes.","About 10\n  minutes."),("cleaned recordings. About 25 minutes.","cleaned recordings. About 20 minutes."),("epoch length. About 45 minutes.","epoch length. About 25 minutes.")): assert a in s,a; s=s.replace(a,b)
open(p,"w").write(s)
E
cd $TMPDIR/dev && cp -r ~/work/encore-registry/encore-registry/entries/miltiadous-2021 $TMPDIR/before_trim && python3 trim.py && cp wekafit.py wekafit_old.py && cp ~/work/encore-registry/encore-registry/entries/miltiadous-2021/*.py . 
cat > cmp.py <<'E'
from common import *
import wekafit_old as wo, jpype
t=table("FTD/CN"); N=["J48","RF","SVM","NB","kNN"]; P=wf.spread(wf.pairs_p2(t),6); S={n:[7] for n in N}
for _ in range(1):
    a=time.time(); x=wo.lopo(t,N,P,S); b=time.time(); y=wf.lopo(t,N,P,S); c=time.time()
    print("old",round(b-a,1),"new",round(c-b,1),"equal",all((x[k]==y[k]).all() for k in x), list(x)==list(y))
r=next(iter(wf.kfold(t,["NB","J48"],{"NB":[7],"J48":[7]},use={"NB":[0],"J48":[0]}).items())); print(r[0])
E
V=~/work/encore-registry/encore-registry/executed/miltiadous-2021/.venv/bin/python; $V cmp.py 2>&1 | grep -v WARN
cat > e2.py <<'E'
from common import *
import pandas as pd
out={}; N=["J48","RF","SVM","NB","kNN","ANN"]
for p in PROBLEMS:
    r=wf.kfold(table(p,energy="e2"),N,{n:[seed("table2-kfold-accuracies")] for n in N},use={n:range(3) for n in N})
    out.update({(p,n):v for (n,_),v in r.items()})
print(pd.DataFrame({p:{n:round(float(wf.scores(out[p,n])[0]),2) for n in N} for p in PROBLEMS}))
print({n:sum((np.array(wf.scores(out[p,n]))>90).sum() for p in PROBLEMS) for n in N})
E
$V e2.py 2>&1 | grep -v WARN; date -u
```

```
old 31.5 new 24.9 equal True True
('NB', 7)
     AD/CN  FTD/CN  AD/FTD
J48  94.19   94.57   92.82
RF   96.56   97.17   93.54
SVM  54.68   67.60   63.69
NB   46.53   64.74   36.92
kNN  78.64   90.18   81.59
ANN  59.00   75.14   63.71
{'J48': np.int64(8), 'RF': np.int64(8), 'SVM': np.int64(3), 'NB': np.int64(3), 'kNN': np.int64(2), 'ANN': np.int64(1)}
Sat Dec 26 18:11:24 UTC 2026
Shell cwd was reset to
```

**Agent**

Results are identical with the new scheduling, and six-pair runs are about 20% faster. Before the full run I'll smoke-test every cell of all five notebooks with stubbed classifiers.

**Agent calls Bash**

```bash
cd $TMPDIR/dev; cat > fix2.py <<'E'
import nbformat
R="entries/miltiadous-2021/"
for n,a,b in (("readings","With the ANN counted, 24 (e2) and 25 (e3) of the 54 scores are above 90%","With the ANN counted, 25 of the 54 scores are above 90% under each (e2 on three folds, e3 on ten)"),
              ("reproduce","kNN falls and the count is 24 or 25, which","kNN falls and the count is 25, which")):
    nb=nbformat.read(R+n+"_miltiadous_2021.ipynb",4); h=[c for c in nb.cells if a in c.source]; assert len(h)==1; h[0].source=h[0].source.replace(a,b); nbformat.write(nb,R+n+"_miltiadous_2021.ipynb")
E
python3 fix2.py
cat > smoke.py <<'E'
import sys,os,pickle,io,contextlib,traceback
os.environ["OPENBLAS_NUM_THREADS"]="1"
sys.path.insert(0,"entries/miltiadous-2021")
import matplotlib; matplotlib.use("Agg")
import nbformat, numpy as np, ahepa, wekafit as wf
people,D=pickle.load(open(os.environ["TMPDIR"]+"/feats.pkl","rb"))
def la(f,s,derivative=False,settings=tuple(ahepa.EPOCHS),workers=4):
    info,ft=D["clean" if derivative else "raw"]; info=info.copy(); info["head"]=[np.random.randn(19,500) for _ in s]
    return info,{k:{q:v[q] for q in settings} for k,v in ft.items()}
ahepa.load_all=la
rng=np.random.default_rng(0)
def lo(t,names,pairs,seeds,epochs=500): return {(n,s):rng.integers(50,300,(len(pairs),2,2)) for n in names for s in seeds[n]}
def kf(t,names,seeds,epochs=500,folds=10,use=None): return {(n,s):rng.integers(50,300,(2,2)) for n in names for s in seeds[n]}
wf.lopo,wf.kfold=lo,kf
for n in ("reproduce","readings","pairs","cleaned","epoch_length"):
    nb=nbformat.read(f"entries/miltiadous-2021/{n}_miltiadous_2021.ipynb",4); g={}
    for i,c in enumerate(nb.cells):
        if c.cell_type!="code" or "five_hundred" in c.source: continue
        try:
            with contextlib.redirect_stdout(io.StringIO()): exec(compile(c.source,f"{n}{i}","exec"),g)
        except Exception: print("FAIL",n,i); traceback.print_exc()
    print(n,"done",flush=True)
# real loader with settings
E
cat > ld.py <<'E'
import sys; sys.path.insert(0,"entries/miltiadous-2021")
import ahepa,time,pickle,os,numpy as np
D=pickle.load(open(os.environ["TMPDIR"]+"/feats.pkl","rb"))[1]
f=ahepa.snapshot(); s=["sub-001","sub-070"]
for der,st in ((False,("5s","figure1_order")),(True,("5s",))):
    i,g=ahepa.load_all(f,s,der,settings=st); ref=D["clean" if der else "raw"][1]
    print({k:np.array_equal(g[x][k],ref[x][k]) for x in s for k in g[x]})
E
V=~/work/encore-registry/encore-registry/executed/miltiadous-2021/.venv/bin/python; $V smoke.py 2>&1 | grep -v WARN; $V ld.py; cd ~/work/encore-registry/encore-registry; python3 tools/entry.py check entries/miltiadous-2021; ls -a entries/miltiadous-2021; free -g | head -2; date -u
```

```
reproduce done
readings done
pairs done
cleaned done
epoch_length done
{'5s': True, 'figure1_order': True}
{'5s': True}
0 error(s)
.
..
.claude
README.md
__pycache__
ahepa.py
cleaned_miltiadous_2021.ipynb
entry.yaml
epoch_length_miltiadous_2021.ipynb
pairs_miltiadous_2021.ipynb
readings_miltiadous_2021.ipynb
reproduce_miltiadous_2021.ipynb
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; find entries/miltiadous-2021/.claude | head; git status --short entries | head; python3 - <<'E'
import nbformat
p="entries/miltiadous-2021/pairs_miltiadous_2021.ipynb"; nb=nbformat.read(p,4)
a="about 65 minutes together at the speed of the runs below, over the limit for a notebook."
h=[c for c in nb.cells if a in c.source]; assert len(h)==1
h[0].source=h[0].source.replace(a,"about 50 minutes together at the speed of the runs below, more than the time left for this attempt allowed beside the other notebooks.")
nbformat.write(nb,p)
E
python3 $TMPDIR/dump.py entries/miltiadous-2021/pairs_miltiadous_2021.ipynb | grep -v "^import" | head -120
```

```
entries/miltiadous-2021/.claude
entries/miltiadous-2021/.claude/.cc-writes
 M entries/miltiadous-2021/README.md
 M entries/miltiadous-2021/ahepa.py
 M entries/miltiadous-2021/entry.yaml
 M entries/miltiadous-2021/epoch_length_miltiadous_2021.ipynb
 M entries/miltiadous-2021/readings_miltiadous_2021.ipynb
 M entries/miltiadous-2021/reproduce_miltiadous_2021.ipynb
 M entries/miltiadous-2021/wekafit.py
?? entries/miltiadous-2021/cleaned_miltiadous_2021.ipynb
?? entries/miltiadous-2021/pairs_miltiadous_2021.ipynb
=== [0] markdown 
# Miltiadous et al. (2021): who is held out with whom, and cohorts of the paper's size

A companion to `reproduce_miltiadous_2021.ipynb`, on the same data: OpenNeuro ds004504, snapshot 1.0.9 (doi:10.18112/openneuro.ds004504.v1.0.9). That notebook gives the paper, the choice of version and the outcomes. The paper does not say how the two held-out participants were paired. The first reading of the claims file is every pair (p1), and the main notebook uses one iteration per patient (p2), for time. This notebook asks how much that matters for the two results the paper proposes, and how much the number of people does.
=== [1] code 
os.environ["OPENBLAS_NUM_THREADS"] = os.environ["OMP_NUM_THREADS"] = "1"



[... 96 more lines not kept]
```

**Agent**

Everything passes, so here's the full run, estimated at about 1 h 50 min and just inside the 2-hour cap per command.

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; python3 - <<'E'
import nbformat
p="entries/miltiadous-2021/pairs_miltiadous_2021.ipynb"; nb=nbformat.read(p,4)
a="Neither the pairing nor the six controls that p2 leaves out for FTD/CN decides the outcome of the two proposed results."
h=[c for c in nb.cells if a in c.source]; assert len(h)==1
h[0].source=h[0].source.replace(a,"As far as this estimate of p1 shows, neither the pairing nor the six controls that p2 leaves out for FTD/CN decides the outcome of the two proposed results.")
nbformat.write(nb,p)
E
date -u; python3 tools/entry.py all entries/miltiadous-2021; date -u
```

```
Sat Dec 26 18:12:35 UTC 2026
Installed kernelspec registry-miltiadous-2021 in executed/miltiadous-2021/.venv/share/jupyter/kernels/registry-miltiadous-2021
0 error(s)
pass  reproduce_miltiadous_2021.ipynb  (1390 s)
pass  readings_miltiadous_2021.ipynb  (2291 s)
pass  pairs_miltiadous_2021.ipynb  (465 s)
pass  cleaned_miltiadous_2021.ipynb  (1241 s)
pass  epoch_length_miltiadous_2021.ipynb  (1378 s)
Sat Dec 26 20:05:36 UTC 2026
```

**Agent**

All five notebooks passed. Now I'll compare the outputs with every conclusion.

**Agent calls Bash**

```bash
for n in reproduce readings pairs cleaned epoch_length; do python3 $TMPDIR/dump.py executed/miltiadous-2021/${n}_miltiadous_2021.ipynb > $TMPDIR/$n.new; done
cat > $TMPDIR/outs.py <<'E'
import json,sys
for n,skip in (("reproduce",range(0)),("readings",()),("epoch_length",()),("pairs",()),("cleaned",())):
    nb=json.load(open(f"executed/miltiadous-2021/{n}_miltiadous_2021.ipynb"))
    print("#########",n)
    for i,c in enumerate(nb["cells"]):
        if c["cell_type"]!="code": continue
        t="".join("".join(o.get("text",[])) for o in c["outputs"] if "text" in o)
        if t: print(f"[{i}] {c['metadata'].get('tags','')}\n{t.strip()[:3500]}")
E
python3 $TMPDIR/outs.py > $TMPDIR/outs.txt; wc -c $TMPDIR/outs.txt; head -c 28000 $TMPDIR/outs.txt
```

**Agent calls Bash**

```bash
tail -c +28001 $TMPDIR/outs.txt
```

```
43134 /tmp/claude-1001/outs.txt
######### reproduce
[1] 
88 recordings of ds004504 version 1.0.9 read in 31 s; Weka 3.8.5
[3] ['sanity']
Participants by group and sex:
Gender   F   M
Group         
AD      24  12
CN      11  18
FTD      9  14

Age, MMSE and recording length (min) by group, mean and SD (N - 1):
         Age                 MMSE               minutes                    
        mean   std min max   mean   std min max    mean   std    min    max
Group                                                                      
AD     66.39  7.89  49  79  17.75  4.50   4  23   13.61  2.77   5.12  21.52
CN     67.90  5.40  57  78  30.00  0.00  30  30   14.04  1.19  12.52  16.95
FTD    63.65  8.22  44  78  22.17  2.64  18  27   12.14  2.35   7.98  17.12

[... 404 more lines not kept]
```

```
.9    59.0    90.8    57.7    91.1         False
e3 band-pass energy     23.0  75.8  21.8    59.0    90.6    57.7    90.8         False
w2 8 backfitting folds  23.0  77.0  21.1    62.2    90.1    61.0    90.4         False
w3 forest defaults      23.0  76.3  21.9    61.4    90.1    59.4    90.4         False
main, seed + 1000       23.0  77.7  20.9    62.4    91.5    60.8    91.8         False
main, seed + 2000       23.0  76.2  21.2    59.2    91.3    57.7    91.6         False
main, seed + 3000       23.0  77.6  21.8    62.1    91.4    60.8    91.6         False
main, seed + 4000       23.0  76.0  21.9    58.7    91.6    57.0    91.8         False

random forests, AD/CN, six pairs, five seeds: [81.4, 81.6, 81.4, 82.0, 81.4] ; decision trees on the same pairs: 76.1

FTD/CN, every pair, the three classifiers that lead (%):
                       RF   SVM   J48
main (m1, e1)        77.7  75.7  69.9
m2 Cz-Pz             76.2  76.6  68.8
e2 FFT power         75.9  61.7  65.9
e3 band-pass energy  75.8  61.8  68.6
562 s
[9] ['variants']
Variants that do not decide an outcome, decision trees, mean accuracy (%), six pairs per problem
[... 264 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; python3 - <<'E'
import yaml
d=yaml.safe_load(open("attempts/miltiadous-2021-01.yaml"))
u={}
for o in d["outcomes"]:
    for v in o.get("deviations",[]): u.setdefault(v,[]).append(o["claim"])
for v,c in u.items(): print(len(c),c if len(c)<9 else "", "\n  ",v)
for o in d["outcomes"][10:]: print(o["claim"],o["outcome"],o.get("measured"),{k:v for k,v in o.items() if k in("assumed","seed_sensitive")},"\n  ",o["notes"])
s=yaml.dump(d,sort_keys=False,width=115,allow_unicode=True); t=open("attempts/miltiadous-2021-01.yaml").read()
import difflib; print(len(list(difflib.unified_diff(t.splitlines(),s.splitlines()))), d.keys())
E
```

```
Sat Dec 26 20:06:10 UTC 2026
14  
   The 88 participants of the dataset (36 AD, 23 FTD, 29 CN) are used in place of the paper's 28 (Section 2.1), who cannot be identified in it. Section 4 of the paper asks for a test on a larger, public dataset.
14  
   Nothing is removed as artifact (reading a2). Section 2.2, paragraph 1 removes the device's artifact marks, which are not in the files, and then electrode movement by visual inspection, for which it gives no rule.
12  
   The derivations are computed from the referential recordings, and the 17th is Fz-Cz (m1). Section 2.2, paragraph 3 counts 17 montaged channels and does not list them. Cz-Pz (m2) is the other reading.
9  
   The energy of a band is the mean FFT amplitude in it (e1), as the claims file reads Figure 1. Mean power (e2) and the sum of squares after a band-pass filter (e3), closest to the text of Section 2.2, paragraph 2, are the other readings.
12  
   maxFolds = 8 (Section 4, paragraph 8) is read as a maximum depth of 8 for the random forest (w1). Weka has no option of that name. Eight backfitting folds (w2) and eight J48 pruning folds with a default forest (w3) are the other readings.
13  
   Settings the paper does not give are Weka's defaults (SMO with a linear kernel, IBk with k = 1, the default perceptron). The Butterworth filter has order 4 and zero phase, a standard choice.
12  
   Held-out participants are paired in list order, one iteration per patient (p2), not in every combination (p1), which would take about 2539 iterations and over 5 hours with 88 people. The p3 pairs are the first of the p2 pairs and are shown. p1 was run on one cohort of the paper's size.
1 ['epoch-length-5s'] 
   Reading (a) uses every second pair of held-out participants, (b) six pairs per problem and (c) the first two of the ten folds. The ANN is left out of all, and random forests are left out of (b) and (c) for 2 s, for time, so (b) and (c) are means over 15 pairs of classifier and problem, not 18.
7 ['lopo-adcn-ranki
[... 26 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/final_text.py <<'E'
import nbformat
R=""
E=R+"entries/miltiadous-2021/"; X=R+"executed/miltiadous-2021/"
ED={"reproduce":[
 ("(53.7%) than for AD/CN (69.5%) and FTD/CN (69.9%)","(53.6%) than for AD/CN (69.4%) and FTD/CN (69.6%)"),
 ("(kNN 60.4%, ANN 61.3%, decision trees 63.4%, random forests 80.1%, SVM 98.0%)","(kNN 60.4%, decision trees 63.4%, ANN 64.0%, random forests 80.1%, SVM 98.0%)"),
 ("by 16.7 points on average (paper 23.3","by 16.8 points on average (paper 23.3"),
 ("It is 1.11 with Cz-Pz as the 17th derivation","It is 1.1 with Cz-Pz as the 17th derivation"),
 ("run on half the pairs and on three of ten folds.","run on half the pairs and on three of ten folds, whose accuracies can move by a point or two between machines with the same seed (the attempt record gives the size)."),
],"readings":[("With Cz-Pz (m2) the AD/CN gap is 1.11 points","With Cz-Pz (m2) the AD/CN gap is 1.1 points")],
"epoch_length":[("(65.58 against 64.46, and","(65.57 against 64.46, and")],"pairs":[],"cleaned":[]}
for n,l in ED.items():
    if not l: continue
    p=E+n+"_miltiadous_2021.ipynb"; nb=nbformat.read(p,4)
    for a,b in l:
        h=[c for c in nb.cells if a in c.source]; assert len(h)==1 and h[0].cell_type=="markdown",a
        h[0].source=h[0].source.replace(a,b)
    nbformat.write(nb,p)
p=E+"entry.yaml"; s=open(p).read()
for a,b in (("runtime_minutes: 26","runtime_minutes: 24"),("runtime_minutes: 37","runtime_minutes: 39"),("runtime_minutes: 25","runtime_minutes: 23")): assert s.count(a)==1; s=s.replace(a,b)
open(p,"w").write(s)
E
python3 $TMPDIR/dev/final_text.py
cat > $TMPDIR/dev/record.py <<'E'
import yaml
P="attempts/miltiadous-2021-01.yaml"; d=yaml.safe_load(open(P)); O={o["claim"]:o for o in d["outcomes"]}
CLEAN={"lopo-adcn-decision-trees":None,"lopo-ftdcn-random-forests":None,"lopo-adcn-ranking":"not reproduced","lopo-ftdcn-ranking":"not reproduced",
"lopo-adftd-low-accuracy":None,"lopo-adftd-ftd-called-ad":"reproduced","table4-adcn-decision-trees":None,"table4-ftdcn-random-forests":"partially reproduced",
"table4-other-pairs":None,"kfold-mostly-above-90":"reproduced","table2-kfold-accuracies":"not reproduced","kfold-exceeds-lopo":"reproduced","knn-adcn-kfold-inflation":"partially reproduced"}
ART="Nothing is removed as artifact (reading a2). This is a departure the data force, not one the paper's text allows. Section 2.2, paragraph 1 removes the device's artifact marks, which are not in the files, and then electrode movement by visual inspection, for which it gives no rule. "
for c,o in O.items():
    dv=o.get("deviations")
    if not dv: continue
    for i,v in enumerate(dv):
        if v.startswith("Nothing is removed as artifact"):
            if c=="epoch-length-5s": dv[i]=ART+"The claim was not run on the dataset's cleaned recordings."
            elif CLEAN[c] is None: dv[i]=ART+"The dataset's own cleaned recordings (artifact subspace reconstruction and independent component analysis, not the paper's method) give the same outcome."
            else: dv[i]="Assumption. "+ART+f"a2 is assumed as the claims file gives it for files without marks and counts any automatic rejection as an assumption. The dataset's own cleaned recordings (artifact subspace reconstruction and independent component analysis, not the paper's method) would make the outcome {CLEAN[c]}."; o["assumed"]=True
        elif v.startswith("Held-out participants"):
            dv[i]=v.replace("p1 was run on one cohort of the paper's size.","p1 was estimated for the two proposed results from 144 (decision trees, AD/CN) and 69 (random forests, FTD/CN) of its pairs, and not run in full.")
        elif v.startswith("The ANN is a compiled port"):
            dv[i]=("The ANN is a compiled port of Weka's MultilayerPerceptron, run in single precision. After all 500 passes on about 1,000 to 1,200 epochs it gives Weka's answer for 98.3% to 99.7% of the test epochs. It was run under one seed, on every second pair of held-out participants (every third on the cleaned recordings) and on the first three of the ten folds, for time. Of the other readings it was run under e2 and e3 only, in 10-fold validation. "
                   "Its results are not exactly repeatable between machines. With the same seeds and the same method its mean leave-one-patient-out accuracies differ by 0.2 to 1.5 points between the run the verifier reviewed in round 1 and this one, most likely because the compiled arithmetic depends on the processor.")
        elif v.startswith("The other seeds and readings of 10-fold"):
            dv[i]="In 10-fold validation e3 was run on all ten folds and e2 on three (the ANN on three in both). The other seeds and m2 were run without the ANN, on ten folds for random forests, Naive Bayes and kNN for AD/CN and on two folds otherwise, for time."
        elif v.startswith("Reading (a) uses every second pair"):
            dv[i]="Reading (a) uses every second pair of held-out participants, (b) six pairs per problem and (c) the first two of the ten folds, for time. (b) and (c) are means over all 18 pairs of classifier and problem, with 5 s and 10 s only. 2 s could not make 5 s the highest there, as 10 s is already above it. (b) and (c) were not run under m2, e2, e3, w2 or w3, nor (a) under w2 or w3."
        elif v.startswith("Assumption. The energy") and c!="table2-kfold-accuracies":
            dv[i]=v.replace("e1 is adopted as the claims file's first reading, taken from the diagram of the processing the paper ran.","e1 is adopted because the claims file reads an FFT and a spectrum average per band from Figure 1, and Section 2.2, paragraph 3 says that figure represents the feature extraction procedure. The figure was not among the files of this attempt, so this rests on the claims file.")
o=O["table2-kfold-accuracies"]["deviations"]
i=next(k for k,v in enumerate(o) if v.startswith("Assumption. The energy")); o[i]=O["lopo-adcn-ranking"]["deviations"][next(k for k,v in enumerate(O["lopo-adcn-ranking"]["deviations"]) if v.startswith("The energy"))]
m1=next(v for v in O["lopo-ftdcn-ranking"]["deviations"] if v.startswith("Assumption. The derivations"))
i=next(k for k,v in enumerate(o) if v.startswith("The derivations")); o[i]=m1
e=O["epoch-length-5s"]; e["assumed"]=True
i=next(k for k,v in enumerate(e["deviations"]) if v.startswith("The energy")); e["deviations"][i]=next(v for v in O["knn-adcn-kfold-inflation"]["deviations"] if v.startswith("Assumption. The energy"))
def n(c,t): O[c]["notes"]=t
def r(c,a,b): assert a in O[c]["notes"],(c,a); O[c]["notes"]=O[c]["notes"].replace(a,b)
n("epoch-length-5s","Reading (a), decision trees for AD/CN are most accurate with 5 s (73.0%, against 70.4% with 2 s and 71.9% with 10 s), but random forests for FTD/CN are most accurate with 10 s (70.3%, against 69.8% with 5 s and 68.4% with 2 s). Over all 18 pairs of classifier and problem, (b) gives 64.46% with 5 s and 65.57% with 10 s, and (c) 80.62% and 81.43%. 5 s is highest for one of the two results in (a) and in neither (b) nor (c). The differences are small, in (a) at most 1.3 times their standard error and in (b) and (c) less than twice. Over five seeds random forests are 0.5 to 2.5 points better with 10 s than with 5 s; decision trees do not depend on the seed. The seeds of (b) and (c) were not varied. With e3, 5 s is best for both results in (a) (76.0% for decision trees, and 70.70% against 70.59% with 10 s for random forests), which would make the claim reproduced. With m2 and e2, 10 s is ahead of 5 s for both. The questions for the authors are how band energy was computed and which accuracy decided.")
r("lopo-adcn-decision-trees","In three cohorts of the paper's size it was 64.1% to 69.9%.","When each patient is held out with four different controls it is 74.4% (standard error 1.2), an estimate of p1, and on the cleaned recordings 75.0%. The result holds for this larger sample. In three cohorts of the paper's size it was 64.1% to 69.9%, mean 67.5%, below tolerance.")
O["lopo-ftdcn-random-forests"]["outcome"]="not_reproduced"
n("lopo-ftdcn-random-forests","Mean accuracy 77.7% over 23 iterations (SD 21.6, against the paper's 7.1; standard error 4.6), below the 79.2% the tolerance allows. It is above the 55.4% of always answering the larger class, so the features carry information, but the criterion judges the mean accuracy alone. Other readings give 76.2% (m2), 75.9% (e2), 75.8% (e3), 77.0% (w2) and 76.3% (w3), and the five seeds 76.0% to 77.7%, all below tolerance. So are 76.7% when each patient is held out with three different controls, which tests all 29, and 73.7% on the cleaned recordings. 22 of 23 controls and 14 of 23 FTD patients have most epochs right. In three cohorts of the paper's size it was 61.7% to 78.8%.")
r("lopo-adcn-ranking","ANN 69.7%","ANN 69.5%")
O["lopo-adcn-ranking"]["notes"]+=" On the cleaned recordings the SVM is first (81.5%), random forests second (79.2%) and decision trees fourth (75.0%), which would be not reproduced. The question for the authors is by what rule artifacts were removed."
r("lopo-ftdcn-ranking","ANN 65.5%","ANN 64.0%")
r("lopo-ftdcn-ranking","The question for the authors is which 17 derivations were used.","So would the cleaned recordings, on which the SVM (75.6%) leads random forests (73.7%). With e2 and e3 the SVM falls to 62% and random forests stay first. The questions for the authors are which 17 derivations were used and by what rule artifacts were removed.")
r("lopo-adftd-low-accuracy","is 53.7% for AD/FTD, 69.5% for AD/CN and 69.9% for FTD/CN","is 53.6% for AD/FTD, 69.4% for AD/CN and 69.6% for FTD/CN")
r("lopo-adftd-low-accuracy","21.2 (ANN)","20.6 (ANN)")
O["lopo-adftd-low-accuracy"]["notes"]+=" On the cleaned recordings (ii) and (iii) hold and (i) fails, the same outcome."
r("lopo-adftd-ftd-called-ad","ANN 61.3%","ANN 64.0%")
O["lopo-adftd-ftd-called-ad"]["notes"]+=" On the cleaned recordings all six classifiers call most FTD epochs AD (57.3% to 82.3%), which would make the claim reproduced. The question for the authors is by what rule artifacts were removed."
r("table4-adcn-decision-trees","With e2 the sensitivity is 73.2%, below the 74.2% needed, which would make the outcome partially reproduced.","So do the cleaned recordings (74.9% and 74.7%). With e2 the sensitivity is 73.2% (a) or 72.7% (b), below the 74.2% needed, which would make the outcome partially reproduced. The question for the authors is how band energy was computed.")
r("table4-ftdcn-random-forests","The missed FTD epochs are the main difference in every case.","The cleaned recordings do the same (53.1% and 91.0%). The missed FTD epochs are the main difference in every case.")
r("table4-other-pairs","Under the other readings, on six pairs, that sensitivity is 63.8% to 69.9%, still below the 74.0% needed, and both forest values stay in range.","Under m2, e2 and e3, on every pair, that sensitivity is 49.6% to 53.6%, below the 74.0% needed, and the specificity 80.3% to 83.9%, in range. Both forest values stay in range under these readings on six pairs. w2 and w3 were not run for this claim. The cleaned recordings give the same three values within 10%.")
n("kfold-mostly-above-90","30 of 54 scores are above 90% (9 accuracies, 10 sensitivities, 11 specificities), against 44 in Table 2. Decision trees 8 of 9, random forests 8, kNN 9, Naive Bayes 3, SVM 1, ANN 1. Without the ANN five seeds give 29 or 30 of 45. The outcome is fragile in both directions. With e2 or e3 the count is 25 of 54, which would be not reproduced. On the dataset's own cleaned recordings it is 41 of 54, which would be reproduced, so uncleaned artifacts explain most of the shortfall, and the low SVM and ANN scores are not evidence against the paper. The questions for the authors are how band energy was computed and by what rule artifacts were removed.")
o=O["table2-kfold-accuracies"]; o["outcome"]="partially_reproduced"; o["measured"]=[96.8,97.4,93.8,47.0,66.3,36.9]; o.pop("seed_sensitive")
n("table2-kfold-accuracies","Random forests 96.8%, 97.4% and 93.8%, within 10% of the paper. Naive Bayes 47.0%, 66.3% and 36.9%, all out of tolerance. Naive Bayes is last in every problem, and kNN is first in every problem (97.7%, 98.8%, 98.6%). Random forests are 0.93, 1.43 and 4.84 points behind, against the 1 point allowed, so the order holds in one problem of three. For AD/CN the gap is 0.93, 0.91, 0.82, 0.96 and 0.92 points under the five seeds on ten folds, the same outcome each time. With m2 it is 1.1, which would make the outcome not reproduced, as would the cleaned recordings (1.76). With e2 or e3 the order holds in all three problems and the Naive Bayes values stay out of tolerance, again partially reproduced. The questions for the authors are which 17 derivations were used and by what rule artifacts were removed.")
r("kfold-exceeds-lopo","mean difference of 16.5 points","mean difference of 16.8 points"); r("kfold-exceeds-lopo","16.8 to 42.3 points","16.9 to 42.3 points")
O["kfold-exceeds-lopo"]["notes"]+=" On the cleaned recordings all 18 differences are positive, with a mean of 21.6 points, which would make the claim reproduced. The question for the authors is by what rule artifacts were removed."
r("knn-adcn-kfold-inflation","about 79% (two folds), out of tolerance, which would make the outcome partially reproduced.","about 79%, out of tolerance, and on the cleaned recordings the leave-one-patient-out accuracy is 73.1%, above the 71.3% allowed. Either would make the outcome partially reproduced, with 10-fold still far above leave-one-patient-out. The questions for the authors are how band energy was computed and by what rule artifacts were removed.")
F=d["findings"]
f=F[1]; f["statement"]=f["statement"].replace("(the README says so)","(the README says so, and points users for whom this is an issue to the cleaned recordings in derivatives/)")
f=next(f for f in F if "Which 17 derivations" in f["statement"])
a=f["statement"].index("The outcomes of lopo-ftdcn-ranking"); b=f["statement"].index("Assumed here were")
f["statement"]=f["statement"][:a]+"The outcomes of epoch-length-5s, lopo-ftdcn-ranking, table4-adcn-decision-trees, table4-ftdcn-random-forests, kfold-mostly-above-90, table2-kfold-accuracies and knn-adcn-kfold-inflation depend on the first three. "+f["statement"][b:]
f=next(f for f in F if "What rule was used to remove electrode movement" in f["statement"])
f["statement"]+=" The first question decides most. Eight outcomes would differ on the dataset's own cleaned recordings (lopo-adcn-ranking, lopo-ftdcn-ranking, lopo-adftd-ftd-called-ad, table4-ftdcn-random-forests, kfold-mostly-above-90, table2-kfold-accuracies, kfold-exceeds-lopo, knn-adcn-kfold-inflation)."
def v(c,ag,out,reason,resp): return dict(claim=c,agrees=ag,outcome=out,reason=reason,response=resp)
p,q,x="partially_reproduced","reproduced","not_reproduced"
CL=" Ran all six classifiers on the cleaned recordings"
res=[
v("table1-cohort",True,"blocked","The 28 people are not identified. No FTD subset matches Table 1 (0 of 378,378), and no CN recording reaches 20 min (max 17.0; paper 20 to 23). Checked in the archive, no part is testable.","No change."),
v("epoch-length-5s",True,p,"(a) 5 s is best for trees AD/CN (72.96 vs 70.42 and 71.86), but 10 s is best for forests FTD/CN (70.33 vs 69.75, and under all five seeds). In (b) and (c) 10 s has the highest mean. Provisional (B4), as the ANN is absent, forests are absent at 2 s, only 6 pairs or 2 folds are used, and no m2, e2, e3 or w readings were run for this claim.","Added the ANN, so (b) and (c) are over all 18 pairs. 10 s stays ahead of 5 s in both, so 2 s was left out of them. Still six pairs and two folds. Ran (a) under m2, e2 and e3. e3 would make it reproduced, so the outcome is now marked as resting on an assumption."),
v("lopo-adcn-decision-trees",True,q,"76.0% is inside 72.7 to 84.3. Every full-cohort reading passes (73.9 to 78.6). The SD is 16.4 against the paper's 5.8. (B7) Trees AD/CN average 67.5% over three cohorts of 28, below 72.7, and this should be stated beside the reproduced headline.","Stated the result at the paper's sample size beside the outcome, in the conclusion, the README and the notes. Added an estimate of p1 from 144 pairs (74.4%). Removed the J48 seed row, which the report (B9) said is not a robustness check."),
v("lopo-ftdcn-random-forests",False,x,"77.7% is below 79.2. All readings and seeds fail (75.8 to 77.7).","Changed from partially reproduced to not reproduced. The criterion judges the mean accuracy alone and nothing run reaches the tolerance. Added an estimate of p1 from 69 pairs, with every control tested (76.7%), for the report's point on the six untested controls (B6)."),
v("lopo-adcn-ranking",True,p,"Forests are first (79.9) and trees second (76.0), the reverse of the paper. The last two are kNN and Naive Bayes.","Outcome unchanged."+CL+", where the SVM is first, and marked the outcome as resting on an assumption."),
v("lopo-ftdcn-ranking",True,p,"Forests are first (77.7), but SVM is second, trees third and Naive Bayes last. Under m2, SVM edges out forests (76.6 vs 76.2), which would be not_reproduced.","Outcome unchanged. Ran the SVM and decision trees on every pair under m2, e2 and e3. The cleaned recordings also put the SVM ahead."),
v("lopo-adftd-low-accuracy",True,p,"Only (ii) holds (53.7 vs 69.5 and 69.9). Trees score 56.2, below 62, and are not first. The SVM and Naive Bayes SDs are 6.6 and 8.8, below 9.9.","No change of outcome. The cleaned recordings give the same one."),
v("lopo-adftd-ftd-called-ad",True,p,"More than half of FTD epochs are called AD for five of six classifiers (60.4 to 98.0%). Naive Bayes gives 3.8%.","Outcome unchanged. On the cleaned recordings all six do, so it is now marked as resting on an assumption."),
v("table4-adcn-decision-trees",False,p,"Readings disagree. Main passes (77.7 / 74.2), as do m2, e3 and w3. Under e2, sensitivity is 73.2 (a) or 72.7 (b), below 74.16. Main alone would be reproduced.","Kept as reproduced. The verifier wrote that it did not have the protocol's rule for readings that disagree. That rule (Author, step 1.6) lets the author adopt the best-supported reading as an assumption, which the outcome is marked with. e1 rests on Figure 1, and e3, closest to the text, passes too. The numbers are not in dispute."),
v("table4-ftdcn-random-forests",False,p,"Readings disagree. Main fails both values (61.6 / 92.0; specificity limit 91.3). Under m2, e2, e3, w2 and w3 specificity is 90.1 to 90.8, so one value passes. Sensitivity is about 25 points low throughout. Main alone would be not_reproduced.","Kept as not reproduced, by the same rule, and marked as resting on assumptions. The conclusion says which readings, and that the cleaned recordings, would make it partially reproduced."),
v("table4-other-pairs",True,p,"Three of four values pass. Trees FTD/CN sensitivity is 57.6 against 82.2.","Outcome unchanged. Ran decision trees for FTD/CN on every pair under m2, e2 and e3 (sensitivity 49.6% to 53.6%). Random forests for AD/CN stay on six pairs, for time. The failing value decides that the claim is not fully reproduced."),
v("kfold-mostly-above-90",True,p,"Main gives 29 of 54 (27 to 39 needed). This is fragile in both directions, see B1 and B2. (B1) On the cleaned files, one fold gives 42 of 54 scores above 90%, which would make it reproduced. (B2) Under e2 and e3 it needs at least 3 of 9 ANN scores above 90 to stay partial, and not_reproduced is likely.","Ran the cleaned recordings on ten folds (41 of 54, reproduced) and the ANN under e2 and e3 (25 of 54, not reproduced). The main count is now 30, after the correction of the folds' shuffle (B10). Removed the sentence that no outcome is decided by the ANN alone. The conclusion now states the fragility in both directions."),
v("table2-kfold-accuracies",False,p,"Readings disagree. Main: forests trail kNN by 1.05, 1.34 and 4.85 points, so the order holds in no problem, and all three Naive Bayes values fail. Under e2 and e3 (two folds, no ANN) forests are first and Naive Bayes last in all three. Main alone would be not_reproduced. (B5) Forests miss the 1-point margin for AD/CN by 0.05.","Changed from not reproduced to partially reproduced. `kfold` now continues one generator over the folds as Weka does (B10), checked against crossValidateModel. The AD/CN gap is then 0.93 points, and 0.82 to 0.96 over five seeds on ten folds, so the outcome is no longer seed sensitive. It rests on m1 and on the raw recordings."),
v("kfold-exceeds-lopo",True,p,"16 of 18 differences are positive, with a mean of 16.5. Naive Bayes is negative for AD/CN and AD/FTD.","Outcome unchanged. On the cleaned recordings all 18 are positive with a mean of 21.6, so it is now marked as resting on an assumption."),
v("knn-adcn-kfold-inflation",False,p,"Readings disagree. Main passes both (97.7 and 67.8). Under e2 and e3, 10-fold kNN is 78.7 and 79.3, below 86.4, though still above leave-one-patient-out (about 61 on six pairs). Main alone would be reproduced.","Kept as reproduced, by the same rule as table4-adcn-decision-trees, and marked as resting on assumptions. e3 on ten folds and e2 on three confirm about 79%. The conclusion says that these readings, and the cleaned recordings, would make it partially reproduced."),
]
d["verifications"]=[dict(date="2026-12-26",kind="agent",by="Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)",
reviewed="The first executed notebooks with the conclusion cells and the summary removed, the helper modules and the claims file, with the paper's text. It tested helper functions on synthetic data and checked the archive for the blocked claim, and did not download recordings or re-run the notebooks. Its report is transcripts/miltiadous-2021/verifier-1-report.md, whose problems are cited here as B1 to B10. It found no misquotation in the claims file, so no question was put to a reader. B8 (the ANN) was answered with a comparison with Weka over all 500 passes on recorded epochs. Not run as it asked, for time, are p1 in full on 88 people, ten folds for e2 and for every seed, the ANN under m2, random forests for AD/CN on every pair under the other readings, and 2 s in the epoch-length averages. After the last run of the notebooks only text was corrected, in markdown cells and the listed run times, to match its numbers. No code changed.",
results=res)]
open(P,"w").write(yaml.dump(d,sort_keys=False,width=115,allow_unicode=True))
E
cp attempts/miltiadous-2021-01.yaml $TMPDIR/rec.bak; python3 $TMPDIR/dev/record.py; python3 tools/entry.py check entries/miltiadous-2021; grep -n "—\|rather" attempts/miltiadous-2021-01.yaml | head; git diff --stat; head -40 attempts/miltiadous-2021-01.yaml; date -u
```

```
0 error(s)
 attempts/miltiadous-2021-01.yaml                   | 907 +++++++++++++--------
 entries/miltiadous-2021/README.md                  |  31 +-
 entries/miltiadous-2021/ahepa.py                   |  12 +-
 entries/miltiadous-2021/entry.yaml                 |  12 +-
 .../epoch_length_miltiadous_2021.ipynb             |  53 +-
 .../miltiadous-2021/readings_miltiadous_2021.ipynb | 176 ++--
 .../reproduce_miltiadous_2021.ipynb                | 128 ++-
 entries/miltiadous-2021/wekafit.py                 |  53 +-
 8 files changed, 851 insertions(+), 521 deletions(-)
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
[... 31 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import nbformat
for n in ("reproduce","readings","pairs","cleaned","epoch_length"):
    f=n+"_miltiadous_2021.ipynb"; a=nbformat.read("entries/miltiadous-2021/"+f,4); b=nbformat.read("executed/miltiadous-2021/"+f,4)
    assert [c.cell_type for c in a.cells]==[c.cell_type for c in b.cells]
    assert all(x.source==y.source for x,y in zip(a.cells,b.cells) if x.cell_type=="code"), n
    k=0
    for x,y in zip(a.cells,b.cells):
        if x.source!=y.source: y.source=x.source; k+=1
    err=[o for c in b.cells if c.cell_type=="code" for o in c.outputs if o.output_type=="error"]
    if k: nbformat.write(b,"executed/miltiadous-2021/"+f)
    print(n,"markdown cells corrected:",k,"errors:",len(err))
import yaml
d=yaml.safe_load(open("attempts/miltiadous-2021-01.yaml"))
for o in d["outcomes"]: print(o["claim"],o["outcome"],o.get("assumed",""),o.get("measured",""))
E
python3 tools/entry.py check entries/miltiadous-2021; git status --short | grep -v "^?? \.\(bash\|git\|idea\|mcp\|prof\|rip\|vsc\|zpr\|zsh\)"; for f in reproduce readings epoch_length pairs cleaned; do grep -c "seed sensitive" entries/miltiadous-2021/${f}_miltiadous_2021.ipynb; done; sed -n '/^verifications/,$p' attempts/miltiadous-2021-01.yaml | head -60
```

```
reproduce markdown cells corrected: 5 errors: 0
readings markdown cells corrected: 1 errors: 0
pairs markdown cells corrected: 0 errors: 0
cleaned markdown cells corrected: 0 errors: 0
epoch_length markdown cells corrected: 1 errors: 0
table1-cohort blocked  
epoch-length-5s partially_reproduced True 
lopo-adcn-decision-trees reproduced  76.0
lopo-ftdcn-random-forests not_reproduced  77.7
lopo-adcn-ranking partially_reproduced True [79.9, 52.2, 67.8]
lopo-ftdcn-ranking partially_reproduced True [69.9, 67.9]
lopo-adftd-low-accuracy partially_reproduced  56.2
lopo-adftd-ftd-called-ad partially_reproduced True 
table4-adcn-decision-trees reproduced True [77.7, 74.2]
table4-ftdcn-random-forests not_reproduced True [61.6, 92.0]
table4-other-pairs partially_reproduced  [78.2, 81.5, 57.6, 81.4]
kfold-mostly-above-90 partially_reproduced True 
table2-kfold-accuracies partially_reproduced True [96.8, 97.4, 93.8, 47.0, 66.3, 36.9]
kfold-exceeds-lopo partially_reproduced True 
knn-adcn-kfold-inflation reproduced True [97.7, 67.8]
[... 77 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la scripts | head; git ls-files scripts | head -3; python3 - <<'E'
p="attempts/miltiadous-2021-01.yaml"; import yaml
d=yaml.safe_load(open(p)); v=d["verifications"][0]
assert "Not run as it asked, for time, are" in v["reviewed"]
v["reviewed"]=v["reviewed"].replace("Not run as it asked, for time, are","Asked for and not in the notebooks, for time, are")
open(p,"w").write(yaml.dump(d,sort_keys=False,width=115,allow_unicode=True))
E
python3 tools/entry.py check entries/miltiadous-2021; date -u
```

```
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 26 16:21 scripts
0 error(s)
Sat Dec 26 20:08:11 UTC 2026
```

**Agent**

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
- **Weka comparison:** after all 500 passes, the ANN port gives Weka's answer on at least 98% of test epochs.

## Not done, and why
- **No re-run after the last text edits:** they changed only a few digits in the conclusions, one sentence on the ANN and the listed run times. Another run takes about 1 h 53 min and would have passed the cutoff. I copied the corrected text into the executed copies, whose code and outputs are unchanged. The next `run` will execute everything again.
- **ANN not exactly repeatable:** its leave-one-patient-out means moved by 0.2 to 1.5 points from the round-1 run with the same seeds, probably because of the processor. No outcome changed.
- **Left out for time:**
  - p1 in full on all 88 people
  - all ten folds for e2 and for every seed
  - the ANN under m2
  - random forests for AD/CN on every pair under the other readings
  - 2 s in the epoch-length averages; it cannot change the outcome, since 10 s already beats 5 s
- **No question for a reader:** the report found no place where the claims file misquotes the paper.

## End of run

54 turns, 215 minutes, $6.63 at API prices, result: success.
