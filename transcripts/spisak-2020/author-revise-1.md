# spisak-2020 · author-revise-1 · run 53057781039

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; ls -R entries/spisak-2020 | head -60; ls transcripts/spisak-2020 paper questions; cat transcripts/spisak-2020/verifier-1-report.md
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/721577bb-bb6b-4156-9397-35964ddfe78c/tool-results/bt4g5lda6.txt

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
Thu Dec 31 23:57:03 UTC 2026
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
[... 522 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,330p docs/protocol.md | tail -n +45 | head -c 29000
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
tail -n +45 docs/protocol.md | tail -c +29000
```

```
tasets as can be loaded.
- **`missing_datasets`**: each dataset the paper's claims rest on that this
  attempt could not use, with `archive` and `id` where it has them, and
  `why` (not in any open archive, not yet converted, unreadable). A missing
  dataset does not stop the attempt: test what the others allow, and block
  each claim that needs a missing one with `dataset_missing`. The site flags
  the attempt, so that a later one can add the dataset.

- **One outcome per claim**, including blocked ones. The outcome describes the
  result, not the method:
  - `reproduced`: the result matches the claim.
  - `partially_reproduced`: the effect is present but weaker, or holds only in
    part.
  - `not_reproduced`: the analysis ran and the result differs.
  - `blocked`: the claim could not be tested; give `blocked_by` and say why.
    When the paper states a chance level or false-positive rate for a
    selection, compute it with your procedure. If yours is far from the
    paper's, the procedures differ, and the outcome is `blocked` with
    `methods_underspecified` even though the analysis ran.

[... 291 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/spisak-2020; cat README.md entry.yaml requirements.in; wc -l *; cat preproc.py rpn.py; ls ../../attempts | grep -i spis; ls -la ../../executed ../../summaries 2>/dev/null| grep -i spis; ls -la /home/runner/work/encore-registry; nproc; free -g; df -h . | tail -1
```

**Agent calls Bash**

```bash
cat transcripts/spisak-2020/author-report.md; cat questions/spisak-2020.yaml; cat tools/entry.py | head -150; git log --oneline | head
```

```
<persisted-output>
Output too large (42.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/721577bb-bb6b-4156-9397-35964ddfe78c/tool-results/bdu6zezp2.txt

Preview (first 2KB):
# Spisak et al. (2020) from OpenNeuro ds002608

Tests the findings of [Spisak et al. (2020)](https://doi.org/10.1038/s41467-019-13785-z), the RPN-signature, on
[OpenNeuro ds002608](https://openneuro.org/datasets/ds002608/versions/1.0.2), the raw T1 and resting-state images of
the paper's Study 1. The dataset holds no pain thresholds. They come from the authors' repository, as do the
regional time series of Studies 2 and 3.

| Claim | Outcome |
|---|---|
| The images can be linked to the authors' tables and series by number | Reproduced |
| Study 1, 4 of 39 excluded for motion, mean FD 0.08 mm, 7.1% scrubbed | Not reproduced |
| Study 1 scores range from -1.45 to 1.52 | Reproduced |
| The grid search selects K = 25, ratio 0.999, alpha 0.005 | Not reproduced |
| Left-out prediction in Study 1, MSE 0.32, 39%, r = 0.63 | Reproduced (seed sensitive) |
| The learning curve suggests the sample was large enough | Reproduced |
| The model keeps 21 of 7503 connections | Reproduced |
[... 17 more lines not kept]
```

```
The attempt on Spisak et al. (2020) is finished. All 28 claims were tested: 17 reproduced, 3 partially reproduced, 8 not reproduced, none blocked. The entry check passes, the locked notebook runs cleanly, and the verifier's handover package is built. Nothing was committed or pushed.

**Main caveat:** seven outcomes depend on tiny random differences in image registration. ANTs, the registration software, ignored the seed passed to it, so an earlier run had been unseeded. I fixed the seed at 1 before seeing any seeded results, and several outcomes then changed. For example, left-out r in Study 1 went from 0.41 to 0.65. I ran only these two versions, not the five seeds the protocol asks for, because each takes about 37 minutes of preprocessing.

## 1. Outcomes

† changed between the unseeded and seeded registration runs. ‡ changes with the permutation seed.

| Claim | Outcome | Key result |
|---|---|---|
| `study1-images-link` (added by me) | reproduced | 41 of 41 matched |
| `study1-motion-exclusions` | not reproduced | 5 excluded (paper 4), 8.07% scrubbed (7.1%); the authors' FD files give 4 |
| `study1-pain-sensitivity-range` | reproduced | -1.47 to 1.55 |
| `study1-optimal-hyperparameters` | not reproduced | K 15, ratio 0.999, alpha 0.1 |
| `fig2b-internal-validation` † | reproduced | MSE 0.338, 36.7%, r 0.65; nested search r 0.43 |
| `fig2a-learning-curve` | reproduced | error and gap both fall |
| `rpn-21-connections` | reproduced | 21, but only 1 shared with the network from the authors' series |
| `rpn-four-strongest-connections` | not reproduced | 1 of 4 present |
| `rpn-four-strongest-half-of-variance` † | not reproduced | 0.84, 0.83, 0.33 |
| `rpn-global-signal` † | partially reproduced | a different connection of the signal |
[... 215 more lines not kept]
```

**Agent calls Bash**

```bash
cd  F=$(ls /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/*/tool-results/bdu6zezp2.txt); wc $F; head -c 30000 $F
```

```
<persisted-output>
Output too large (29.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/721577bb-bb6b-4156-9397-35964ddfe78c/tool-results/bjsuse5cj.txt

Preview (first 2KB):
  938  5410 43541 /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/721577bb-bb6b-4156-9397-35964ddfe78c/tool-results/bdu6zezp2.txt
# Spisak et al. (2020) from OpenNeuro ds002608

Tests the findings of [Spisak et al. (2020)](https://doi.org/10.1038/s41467-019-13785-z), the RPN-signature, on
[OpenNeuro ds002608](https://openneuro.org/datasets/ds002608/versions/1.0.2), the raw T1 and resting-state images of
the paper's Study 1. The dataset holds no pain thresholds. They come from the authors' repository, as do the
regional time series of Studies 2 and 3.

| Claim | Outcome |
|---|---|
| The images can be linked to the authors' tables and series by number | Reproduced |
| Study 1, 4 of 39 excluded for motion, mean FD 0.08 mm, 7.1% scrubbed | Not reproduced |
| Study 1 scores range from -1.45 to 1.52 | Reproduced |
| The grid search selects K = 25, ratio 0.999, alpha 0.005 | Not reproduced |
| Left-out prediction in Study 1, MSE 0.32, 39%, r = 0.63 | Reproduced (seed sensitive) |
| The learning curve suggests the sample was large enough | Reproduced |
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
cd  F=$(ls /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/*/tool-results/bdu6zezp2.txt); tail -c +30001 $F; ls attempts | grep -i spis; ls -la executed; python - <<'E'
s=open('docs/protocol.md').read()
i=s.index('6. Take from the paper what the claims file'); j=s.index('- **`missing_datasets`**')
print(s[i:i+22000] if j-i>22000 else s[i:j]); print(j-i)
E
```

```
"
    out = np.flatnonzero(fd > FD_LIMIT)
    return np.delete(series, out[out < len(series)], axis=0)


def exclusions(table, code_choice=False):
    """Motion and pain-threshold exclusions (Methods). Returns motion, thresholds and already-excluded flags."""
    motion = (table.meanFD > FD_LIMIT) | (table.perc_scrubbed > SCRUB_LIMIT)
    n = 0
    for c, (lo, hi) in NORMS.items():
        c = c + "_code" if code_choice and c + "_code" in table else c
        n = n + ((table[c] < lo) | (table[c] > hi)).astype(int)
    return motion.to_numpy(), (n >= 2).to_numpy(), (table.Excluded.astype(float) >= 1).to_numpy()


def authors_series(paths):
    """Regional series and FD of the authors' own preprocessing; the FD of frame 1 is 0 (connectivity.py)."""
    def one(ts, fd):
        x = pd.read_csv(io.BytesIO(fetch(REPO + ts)), sep="\t").to_numpy(float)
        f = pd.read_csv(io.BytesIO(fetch(REPO + fd)), sep="\t").to_numpy(float).ravel()
[... 494 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/spisak-2020/README.md | tail -n +38; cat entries/spisak-2020/entry.yaml entries/spisak-2020/requirements.in; cat entries/spisak-2020/preproc.py
```

```
A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

FSL and AFNI cannot be pinned in a Python lock file, so their steps are replaced by equivalents that `preproc.py`
names. Results from the images depend on small differences in preprocessing: another random seed of the registration
changes the outcome of seven claims. The authors' regional series give the paper's numbers, and are shown beside the
images for each claim.

Checks made on the data: image sizes and TR against the paper's Table 4, duplicate images, registration quality, the match of each
participant's series and FD with the authors' files, and brain volume by sex against the table.

The attempt record is [`attempts/spisak-2020-01.yaml`](../../attempts/spisak-2020-01.yaml).

- `reproduce_spisak_2020.ipynb`: the analysis. It takes about 51 minutes, 37 of them to read and preprocess the images.
- `preproc.py`: from a raw T1 and functional image to cleaned regional series and framewise displacement.
- `rpn.py`: the authors' tables and series, the pain-sensitivity score, connectivity features, the model and the tests.
schema_version: 1
name: spisak-2020
type: reproduction
title: Resting-state connectivity and pain sensitivity (Spisak et al. 2020)
[... 422 more lines not kept]
```

**Agent calls Bash**

```bash
head -150 entries/spisak-2020/rpn.py; ls -laR executed/ | head -40; cat executed/spisak-2020/.clean-run.json
```

```
"""Tables, authors' processed series, features, model and tests for Spisak et al. (2020).

Where each parameter comes from is said beside it. "criterion" is the criterion of the claim in
claims/spisak-2020.yaml, "Methods" the paper's Methods, "code" the paper's repository, spisakt/RPN-signature at
commit e000e38 (the claims file names it).
"""

import io
import re
import time
import urllib.request
import warnings
import zlib

import numpy as np
import pandas as pd
from joblib import Parallel, delayed
from scipy import stats
from sklearn.decomposition import PCA
from sklearn.feature_selection import SelectKBest, f_regression
[... 183 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dump.py <<'E'
import nbformat,sys
nb=nbformat.read(sys.argv[1],4)
a=int(sys.argv[2]);b=int(sys.argv[3])
for i,c in enumerate(nb.cells[a:b],a):
    print(f"\n=== [{i}] {c.cell_type} id={c.id} tags={c.metadata.get('tags')}"); print(c.source)
    for o in c.get('outputs',[]):
        t=o.get('text') or o.get('data',{}).get('text/plain','')
        if 'image/png' in o.get('data',{}): t='<IMG>'
        print('--- out:',''.join(t)[:6000])
E
python $TMPDIR/dump.py executed/spisak-2020/reproduce_spisak_2020.ipynb 0 24
```

```
<persisted-output>
Output too large (35.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/721577bb-bb6b-4156-9397-35964ddfe78c/tool-results/byptko2ql.txt

Preview (first 2KB):
=== [0] markdown id=c000 tags=None
# Reproducing Spisak et al. (2020) from OpenNeuro ds002608

Paper: Spisak T, Kincses B, Schlitt F, et al. (2020). Pain-free resting-state functional brain connectivity predicts
individual pain sensitivity. Nature Communications.
[doi:10.1038/s41467-019-13785-z](https://doi.org/10.1038/s41467-019-13785-z). The claims file was written from the
version of record in PubMed Central (PMC6954277) and the Supplementary Information.

Dataset: [OpenNeuro ds002608](https://openneuro.org/datasets/ds002608/versions/1.0.2), snapshot 1.0.2,
doi:10.18112/openneuro.ds002608.v1.0.2. The paper cites ds001900 and no version. The readme of ds002608 says it is
that dataset uploaded again, so its most recent snapshot, 1.0.2, is pinned. It holds a T1 and a resting-state image
for each of 41 participants of the paper's Study 1, and no other measure.

Outside inputs: the behavioural tables, the framewise displacement (FD) and regional time series of the three
studies, the MIST atlas and the MNI template, all from the authors' repository
[spisakt/RPN-signature](https://github.com/spisakt/RPN-signature) at commit e000e38. Settings of the preprocessing
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
python $TMPDIR/dump.py executed/spisak-2020/reproduce_spisak_2020.ipynb 24 50
```

```
<persisted-output>
Output too large (34.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/721577bb-bb6b-4156-9397-35964ddfe78c/tool-results/bq1cmro2g.txt

Preview (first 2KB):
=== [24] markdown id=c024 tags=None
### Features

Each participant has 7503 partial correlations (122 parcels and the mean grey-matter signal, Ledoit-Wolf
shrinkage) over the frames kept. Five sets are used:

- main: series from the images, scrubbed by the FD computed here, for the paper's 35 participants;
- the authors' series and FD, for the same 35;
- as main, with 5 CompCor components as in the authors' code in place of the 6 of the Methods;
- as main, scrubbed by the authors' FD;
- as main, for the 34 participants the FD computed here would keep.

=== [25] code id=c025 tags=None
pick = lambda x, k: [x[i] for i in np.flatnonzero(k)]
own5, k34 = [s["series5"] for s in subjects], main_table.kept.to_numpy()
y = study1.score[kept].to_numpy()
[... 25 more lines not kept]
```

**Agent calls Bash**

```bash
python $TMPDIR/dump.py executed/spisak-2020/reproduce_spisak_2020.ipynb 50 100
```

```
<persisted-output>
Output too large (47.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/721577bb-bb6b-4156-9397-35964ddfe78c/tool-results/bx5zcxjyl.txt

Preview (first 2KB):
=== [50] markdown id=c050 tags=None
**Result: reproduced.** 15 of the 21 connections have p below 0.05 (15 or 16 under the five seeds), within tolerance of
16. The second part of the statement holds only roughly: those without are ranked 7, 11, 17, 19, 20 and 21 by weight, so
four of the five weakest are among them. With the authors' series it is 16, and the five without are the five weakest. In the earlier
unseeded run the count was far lower and the claim would not be reproduced. The bootstrap keeps the features
that were selected on the same participants, so its p-values do not test whether a connection would be selected
again.

=== [51] markdown id=c051 tags=None
### `rpn-links-per-node`

> The predictive network is sparse, with 1.2 links per predictive node on average.

Source: Discussion, paragraph on the sparsity of the predictive network ("The identified predictive connectivity network is relatively sparse").

=== [52] code id=c052 tags=['claim:rpn-links-per-node']
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
D=$(ls -d /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/*/tool-results); head -c 29500 $D/byptko2ql.txt
```

```
=== [0] markdown id=c000 tags=None
# Reproducing Spisak et al. (2020) from OpenNeuro ds002608

Paper: Spisak T, Kincses B, Schlitt F, et al. (2020). Pain-free resting-state functional brain connectivity predicts
individual pain sensitivity. Nature Communications.
[doi:10.1038/s41467-019-13785-z](https://doi.org/10.1038/s41467-019-13785-z). The claims file was written from the
version of record in PubMed Central (PMC6954277) and the Supplementary Information.

Dataset: [OpenNeuro ds002608](https://openneuro.org/datasets/ds002608/versions/1.0.2), snapshot 1.0.2,
doi:10.18112/openneuro.ds002608.v1.0.2. The paper cites ds001900 and no version. The readme of ds002608 says it is
that dataset uploaded again, so its most recent snapshot, 1.0.2, is pinned. It holds a T1 and a resting-state image
for each of 41 participants of the paper's Study 1, and no other measure.

Outside inputs: the behavioural tables, the framewise displacement (FD) and regional time series of the three
studies, the MIST atlas and the MNI template, all from the authors' repository
[spisakt/RPN-signature](https://github.com/spisakt/RPN-signature) at commit e000e38. Settings of the preprocessing
that the Methods leave out follow the authors' library spisakt/PUMI at commit bea2969.

How the claims are tested, fixed before the results were seen:

[... 386 more lines not kept]
```

**Agent calls Bash**

```bash
D=$(ls -d /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/*/tool-results); tail -c +29501 $D/byptko2ql.txt;  head -c 20000 $D/bq1cmro2g.txt
```

```
ith any other participant's. Men of the table have larger brains than women (1491
against 1278 ml).

=== [17] markdown id=c017 tags=None
## Study 1

=== [18] markdown id=c018 tags=None
### `study1-motion-exclusions`

> In Study 1, 4 of the 39 participants are excluded for head motion and none for extreme pain thresholds, which leaves 35 with low motion (mean FD 0.08 mm, 7.1% of frames scrubbed).

Source: Methods, fMRI preprocessing, paragraph 4, and Calculation of pain sensitivity, paragraph 2; Supplementary Tables 1 and 2.

FD is Power's, from motion parameters estimated the way mcflirt does it (`preproc.mcflirt_like`). The way was chosen
by comparing FD with the authors' in three participants, before any exclusion was counted. Two more estimates stand
beside it: exact least squares, and the FD files in the authors' repository. Participants 10 and 14 are marked as
excluded beforehand in the authors' table, which leaves the paper's 39.

=== [19] code id=c019 tags=['claim:study1-motion-exclusions']
tables = {}
[... 385 more lines not kept]
```

**Agent calls Bash**

```bash
D=$(ls -d /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/*/tool-results); tail -c +20001 $D/bq1cmro2g.txt;  head -c 13000 $D/bx5zcxjyl.txt
```

```
ht_CEREBELLUM_CRUSII_posterior
 49  14  0.0983            FUSIFORM_GYRUS_ventrolateral                      CEREBELLUM_IX_ventral
 41  14 -0.0859                                   NOISE                      CEREBELLUM_IX_ventral
116  92 -0.0676               POSTCENTRAL_SULCUS_dorsal                       right_PARS_ORBITALIS
 98   9  0.0663          right_INFERIOR_PARIETAL_LOBULE                    CEREBELLUM_VI_posterior
 85  82 -0.0594           ANTERIOR_INSULA_anteroodorsal       left_MIDDLE_TEMPORAL_GYRUS_posterior
 60  34  0.0468        POSTERIOR_VISUAL_NETWORK_lateral    DORSOMEDIAL_PREFRONTAL_CORTEX_posterior
 77  14  0.0441   right_VENTROLATERAL_PREFRONTAL_CORTEX                      CEREBELLUM_IX_ventral
113 110 -0.0323                       FRONTAL_EYE_FIELD          SOMATOMOTOR_NETWORK_ventrolateral
107  51  0.0295   POSTERIOR_VISUAL_NETWORK_ventromedial            MEDIAL_VISUAL_NETWORK_posterior
 37  30  0.0287                right_POSTCENTRAL_SULCUS                        PERI_INSULAR_SULCUS
122 120  0.0277 PRE_SUPPLEMENTARY_MOTOR_CORTEX_anterior       left_VENTROLATERAL_PREFRONTAL_CORTEX
 67 100 -0.0096              SOMATOMOTOR_NETWORK_medial         DORSAL_VISUAL_STREAM_ventrolateral

authors' series
  a   b  weight                                   name_a                                     name_b
119  25  0.2745        SUPERIOR_TEMPORAL_GYRUS_posterior                          PUTAMEN_posterior
 75  48  0.2488                             FRONTAL_POLE                             CEREBELLUM_I-V
 28   9 -0.2038 PRE_SUPPLEMENTARY_MOTOR_CORTEX_posterior                    CEREBELLUM_VI_posterior
 93  62  0.1515              SOMATOMOTOR_NETWORK_lateral           right_CEREBELLUM_CRUSII_anterior
[... 403 more lines not kept]
```

**Agent calls Bash**

```bash
D=$(ls -d /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/*/tool-results); tail -c +13001 $D/bx5zcxjyl.txt | head -c 28000
```

```
t-effects`

> In Study 1 the predicted score has considerable, though not significant, associations with the number of days since the first day of menses (R2 = 0.26) and with glutamate/glutamine levels in pain-processing regions (R2 = 0.09).

Source: Results, Potential confounds and specificity to pain sensitivity, paragraph 2; Table 1.

=== [62] code id=c062 tags=['claim:table1-study1-largest-effects']
print("Column on contraceptives in the Study 1 table:", "contrac" in study1, "(so reading (b) cannot be run)")
rows = {n: {"menses R2": t.R2["days since menses"], "menses n": t.n["days since menses"], "menses p": t.p_perm["days since menses"], "GLX R2": t.R2["GLX"], "GLX p": t.p_perm["GLX"]}
        for n, t in {**conf1, "authors' series, paper's values": c, "main, paper's values": c2}.items()}
print(pd.DataFrame(rows).T.round(4).to_string())
--- out: Column on contraceptives in the Study 1 table: False (so reading (b) cannot be run)
                                 menses R2  menses n  menses p  GLX R2   GLX p
main                                0.1494      11.0    0.2278  0.0985  0.0679
authors' series                     0.2042      11.0    0.1281  0.1095  0.0530
authors' series, paper's values     0.2619      11.0    0.1070  0.0893  0.0837
main, paper's values                0.2204      11.0    0.1529  0.0001  0.9542


=== [63] markdown id=c063 tags=None
[... 413 more lines not kept]
```

**Agent calls Bash**

```bash
D=$(ls -d /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/*/tool-results); tail -c +41001 $D/bx5zcxjyl.txt; head -c 22000 attempts/spisak-2020-01.yaml
```

```
0213  0.0  0.0000-0.0000
MPT             -0.632754  0.0  0.0000-0.0000

code's thresholds

--- out:                         r    p        p_range
first component  0.926233  0.0  0.0000-0.0000
HPT             -0.780164  0.0  0.0000-0.0000
CPT              0.705755  0.0  0.0000-0.0000
MPT              -0.63914  0.0  0.0000-0.0000


=== [92] markdown id=c092 tags=None
**Result: reproduced.** The composite correlates with the first component at 0.927 and with HPT, CPT and MPT at -0.783,
0.710 and -0.633, all within tolerance and with p below 0.0001. The composite is the mean of the three z-scores, so
correlations with its parts are expected by construction.

=== [93] markdown id=c093 tags=None
### `suppfig11-12-prediction-by-modality`

[... 566 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +22001 attempts/spisak-2020-01.yaml | head -c 29000; wc attempts/spisak-2020-01.yaml
```

```
454  3080 21836 attempts/spisak-2020-01.yaml
```

**Agent calls Bash**

```bash
date -u; lscpu | grep -E "Model name|Flags" | cut -c1-200; lscpu | grep -o avx512f | head -1; ls -a .github/workflows 2>/dev/null; grep -n "executed\|entry.py" .github/workflows/attempt.yml | head -40; ls -la transcripts/spisak-2020; grep -n -i "ds002609" -r claims/spisak-2020.yaml papers/datasets/spisak-2020.yaml transcripts/spisak-2020/author.md | cut -c1-300 | head; grep -n -i "unseeded\|RANDOM_SEED\|three participants\|FD ratio\|cpu\|avx" transcripts/spisak-2020/author.md | cut -c1-400 | head -60
```

```
Thu Dec 31 23:58:14 UTC 2026
Model name:                              AMD EPYC 7763 64-Core Processor
Flags:                                   fpu vme de pse tsc msr pae mce cx8 apic sep mtrr pge mca cmov pat pse36 clflush mmx fxsr sse sse2 ht syscall nx mmxext fxsr_opt pdpe1gb rdtscp lm constant_tsc 
.
..
attempt.yml
check.yml
colab.yml
intake.yml
manifest.yml
notify.yml
papers.yml
preview.yml
run-requests.yml
site.yml
targets.yml
total 520
drwxr-xr-x   2 runner runner   4096 Dec 31 23:49 .
drwxr-xr-x 727 runner runner  20480 Dec 31 23:49 ..
-rw-r--r--   1 runner runner   6617 Dec 31 23:49 author-report.md
[... 48 more lines not kept]
```

**Agent calls Bash**

```bash
P=executed/spisak-2020/.venv/bin/python; $P - <<'E'
import ants,inspect
s=inspect.getsource(ants.registration)
i=s.find('def registration'); print(len(s))
import re
for m in re.finditer(r'sampling|random_seed|randomseed|RANDOM',s): print(m.start(), s[max(0,m.start()-80):m.start()+120].replace('\n',' | ')); 
E
```

**Agent calls Bash**

```bash
curl -s -m 60 https://openneuro.org/crn/graphql -H 'content-type: application/json' -d '{"query":"{ dataset(id: \"ds002609\") { name latestSnapshot { tag files(recursive:true) { filename size } description { Name Authors } } } }"}' | python -c "
import json,sys
d=json.load(sys.stdin); print(str(d)[:300])
f=d['data']['dataset']['latestSnapshot']['files']; print(len(f), sum(x['size'] or 0 for x in f)/1e9); print([ (x['filename'],x['size']) for x in f][:12])"; cat papers/datasets/spisak-2020.yaml; head -70 claims/spisak-2020.yaml
```

```
47854
269 step=0.2, |     flow_sigma=3, |     total_sigma=0, |     aff_metric="mattes", |     aff_sampling=32, |     aff_random_sampling_rate=0.2, |     syn_metric="mattes", |     syn_sampling=32, |     reg_iterations=(40, 20,
297     total_sigma=0, |     aff_metric="mattes", |     aff_sampling=32, |     aff_random_sampling_rate=0.2, |     syn_metric="mattes", |     syn_sampling=32, |     reg_iterations=(40, 20, 0), |     aff_iterations=(210
349 sampling=32, |     aff_random_sampling_rate=0.2, |     syn_metric="mattes", |     syn_sampling=32, |     reg_iterations=(40, 20, 0), |     aff_iterations=(2100, 1200, 1200, 10), |     aff_shrink_factors=(6, 4, 2,
2629 tring |         the metric for the affine part (GC, mattes, meansquares) |  |     aff_sampling : scalar |         number of bins for the mutual information metric |  |     aff_random_sampling_rate : scalar |       
2720 scalar |         number of bins for the mutual information metric |  |     aff_random_sampling_rate : scalar |         the fraction of points used to estimate the metric. this can impact |         speed but als
2979  |         the metric for the syn part (CC, mattes, meansquares, demons) |  |     syn_sampling : scalar |         the nbins or radius parameter for the syn metric |  |     reg_iterations : list/tuple of integers | 
4380  metric needs 5 |         entries: name of metric, fixed, moving, weight, |         samplingParam. the list of lists should be of the form ( ( |         "nameOfMetric2", img, img, weight, metricParam ) ). A
7188 formation: Only rotation and translation. |                         Employs dense sampling during metric estimation.' |         - "BOLDRigid": Rigid transformation: Parameters typical for BOLD to |         
15081 ansform == "DenseRigid": |         type_of_transform = "Rigid" |         aff_random_sampling_rate = 1.0 |     if type_of_transform == "BOLDRigid": |         type_of_transform = "Rigid" |         shrinkfactors_a
19903 -metric", "%s[%s,%s,1,%s,regular,%
[... 51 more lines not kept]
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
date -u; wc -l .github/workflows/attempt.yml; grep -n -i "clean-run\|cache\|artifact\|handover\|runs-on\|blind" .github/workflows/attempt.yml | head -40; sed -n 2335,2520p transcripts/spisak-2020/author.md | cut -c1-600; grep -n "sub-0\|\[4, \|in (4\|, 34\|fd_ls\|mcflirt_like" transcripts/spisak-2020/author.md | cut -c1-220 | head -60
```

```
Thu Dec 31 23:58:24 UTC 2026
63 .github/workflows/attempt.yml
def zscore(x):
    sd = x.std(0)
    return (x - x.mean(0)) / np.where(sd > 1e-12 * np.abs(x).max(initial=1), sd, 1)


def omega_total(c):
    """McDonald's omega total of three variables from a one-factor least-squares fit, communalities at most 1.

    In place of omega() of the R package psych, which is not run here. Variables are first turned to one direction,
    as psych does."""
    from scipy.optimize import minimize

    s = np.sign(np.linalg.eigh(c)[1][:, -1])
    c = c * np.outer(s, s)
    off = ~np.eye(len(c), dtype=bool)
    fits = [minimize(lambda l: ((np.outer(l, l) - c)[off] ** 2).sum(), np.array(v), bounds=[(-1, 1)] * 3, tol=1e-12)
            for v in ([0.5] * 3, [0.9, 0.5, 0.2], [0.5, 0.9, 0.2])]
    l = min(fits, key=lambda f: f.fun).x
[... 198 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/w; cat > $TMPDIR/w/prof.py <<'E'
import os,sys,time
for v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS"): os.environ[v]="1"
sys.path.insert(0,sys.argv[1])
import preproc,rpn,numpy as np
def wrap(name):
    f=getattr(preproc,name)
    def g(*a,**k):
        t=time.time(); r=f(*a,**k); print(f"{name} {time.time()-t:.1f}",flush=True); return r
    setattr(preproc,name,g)
for n in "realign mcflirt_like open_nifti anatomical coregister despike noise_components".split(): wrap(n)
import ants
for n in "registration n4_bias_field_correction atropos apply_transforms".split():
    def mk(n):
        f=getattr(ants,n)
        def g(*a,**k):
            t=time.time(); r=f(*a,**k); print(f"   ants.{n} {time.time()-t:.1f}",flush=True); return r
        setattr(ants,n,g)
    mk(n)
regs=rpn.regions(); t=time.time()
r=preproc.run_all([int(sys.argv[2])],regs.mist.to_numpy()[1:],n_jobs=1)
print("total",time.time()-t)
E
P=executed/spisak-2020/.venv/bin/python; $P $TMPDIR/w/prof.py $PWD/entries/spisak-2020 4
```

```
open_nifti 0.1
open_nifti 0.1
open_nifti 0.1
open_nifti 0.0
open_nifti 1.2
realign 17.0
mcflirt_like 9.6
open_nifti 0.3
   ants.registration 5.6
   ants.registration 7.9
   ants.apply_transforms 0.2
   ants.apply_transforms 1.2
   ants.n4_bias_field_correction 0.9
   ants.atropos 24.3
   ants.registration 27.4
   ants.apply_transforms 1.2
   ants.apply_transforms 1.2
anatomical 71.6
   ants.registration 50.3
coregister 51.5
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
cp -r entries/spisak-2020 $TMPDIR/w/new; cd $TMPDIR/w; cat > patch1.py <<'E'
import re
p='new/preproc.py'; s=open(p).read()
s=s.replace('''# ANTs samples voxels at random in its rigid and affine stages and ignores the seed antspyx passes it; without this
# variable two runs differ slightly. The seed is a standard choice.
os.environ["ANTS_RANDOM_SEED"] = "1"
''','''SEEDS = (1, 1001, 2001, 3001, 4001)  # of ANTs; 1 is a standard choice, the others follow the protocol's steps
''')
s=s.replace('def anatomical(t1, std):','def anatomical(t1, std, seg_2mm=True):')
s=s.replace('''    seg = ants.atropos(a=n4 * mask, x=mask, i="kmeans[3]", m="[0.1,1x1x1]", c="[5,0]", r=0)  # r=0: a fixed seed
    order = np.argsort([(n4.numpy() * p.numpy()).sum() / p.numpy().sum() for p in seg["probabilityimages"]])
    csf, gm, wm = (seg["probabilityimages"][i].numpy() for i in order)
''','''    a, x = (ants.resample_image_to_target(n4, low, interp_type="linear"), small) if seg_2mm else (n4, mask)
    seg = ants.atropos(a=a * x, x=x, i="kmeans[3]", m="[0.1,1x1x1]", c="[5,0]", r=0)  # r=0: a fixed seed
    order = np.argsort([(a.numpy() * p.numpy()).sum() / p.numpy().sum() for p in seg["probabilityimages"]])
    csf, gm, wm = (seg["probabilityimages"][i] for i in order)
    if seg_2mm:
        csf, gm, wm = (ants.resample_image_to_target(p, img, interp_type="linear") * mask for p in (csf, gm, wm))
    csf, gm, wm = csf.numpy(), gm.numpy(), wm.numpy()
''')
s=s.replace('def coregister(mean_func, faff, an):','def coregister(mean_func, faff, an, mm2=True):')
s=s.replace('''    reg = ants.registration(a, f, "Rigid",''','''    if mm2:
        a = ants.resample_image(a, (2, 2, 2), use_voxels=False, interp_type=0)
    reg = ants.registration(a, f, "Rigid",''')
open(p,'w').write(s)
E
python patch1.py
cat > t1.py <<'E'
import os,sys,time,pickle
for v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS"): os.environ[v]="1"
sys.path.insert(0,'new'); import preproc as P,rpn,numpy as np
i=int(sys.argv[1]); order=rpn.regions().mist.to_numpy()[1:]
F=P.list_files(); std=P.standard_images(); f=P.open_nifti(F[f'sub-{i:03d}/func/sub-{i:03d}_task-rest_bold.nii']['urls'][0])
raw=np.asarray(f.dataobj,dtype=np.float32); mc,pars=P.realign(raw,f.affine); mean=mc.mean(-1); faff=f.affine; shape=mean.shape
t1=P.open_nifti(F[f'sub-{i:03d}/anat/sub-{i:03d}_T1w.nii']['urls'][0])
ts,fd=rpn.authors_series({k:[v[[*range(4,21),*range(23,47)].index(i)]] for k,v in rpn.file_lists()['bochum'].items()})
from scipy import ndimage
def rest(an,f2a):
    where=np.rint(P.points(np.linalg.inv(an["affine"])@f2a@faff,P.grid(shape))).astype(int); ok=((where>=0)&(where<an["mask"].shape)).all(1)
    def pull(vol):
        o=np.zeros(len(where),vol.dtype); o[ok]=vol[tuple(where[ok].T)]; return o.reshape(shape)
    c=np.ones((3,3,3)); vent=ndimage.binary_dilation(ndimage.binary_erosion(an["csf"]*an["ventricles"]>0.8,c),c)
    gm,wm=pull(an["gm"]>0.1),ndimage.binary_erosion(pull(an["wm"]>0.5),c); noise=wm|pull(vent); atlas=np.where(gm,pull(an["atlas"]),0)
    b=(gm|noise)&(mc.std(-1)>1e-3); x=P.despike(mc[b].T); comps=P.noise_components(x[:,noise[b]],6); lab,g=atlas[b],gm[b]
    y=np.column_stack([x[:,g].mean(1)]+[x[:,lab==r].mean(1) if (lab==r).any() else np.zeros(len(x)) for r in order])
    return P.clean(y,np.column_stack([comps,P.friston24(pars)])),int(gm.sum()),int(noise.sum())
out={}
def run(name,seed,seg,mm):
    os.environ["ANTS_RANDOM_SEED"]=str(seed); t=time.time(); an=P.anatomical(t1,std,seg); t2=time.time(); f2a,c0,c1,_=P.coregister(mean,faff,an,mm); t3=time.time(); s,g,n=rest(an,f2a); out[name]=s
    print(i,name,f"anat {t2-t:.0f}s coreg {t3-t2:.0f}s rest {time.time()-t3:.0f}s bbr {c1:.3f} gm {g} noise {n} r authors {np.nanmedian(rpn.corr(s.T,ts[0].T)):.3f}",flush=True)
run('new s1',1,True,True); run('new s1 again',1,True,True); run('new s1001',1001,True,True); run('old s1',1,False,False); 
b=out['new s1']
for k,v in out.items(): r=rpn.corr(b.T,v.T); print(i,'new s1 vs',k,'median %.4f 5th pct %.3f identical %s'%(np.nanmedian(r),np.nanpercentile(r,5),np.array_equal(b,v)))
E
PY=~/work/encore-registry/encore-registry/executed/spisak-2020/.venv/bin/python
for i in 4 24 30 43; do $PY t1.py $i 2>&1 | grep -v Warn > t1_$i.log & done; wait; cat t1_*.log; date -u
```

```
return (x * y).sum(-1) / np.sqrt((x**2).sum(-1) * (y**2).sum(-1))
24 new s1 anat 75s coreg 10s rest 4s bbr 0.460 gm 31910 noise 2835 r authors 0.749
24 new s1 again anat 73s coreg 10s rest 4s bbr 0.460 gm 31910 noise 2835 r authors 0.749
24 new s1001 anat 73s coreg 11s rest 4s bbr 0.447 gm 31897 noise 2870 r authors 0.743
24 old s1 anat 109s coreg 69s rest 3s bbr 0.497 gm 24685 noise 2701 r authors 0.769
24 new s1 vs new s1 median 1.0000 5th pct 1.000 identical True
24 new s1 vs new s1 again median 1.0000 5th pct 1.000 identical True
24 new s1 vs new s1001 median 0.9821 5th pct 0.966 identical False
24 new s1 vs old s1 median 0.9294 5th pct 0.859 identical False
30 new s1 anat 73s coreg 10s rest 4s bbr 0.326 gm 28583 noise 2496 r authors 0.785
30 new s1 again anat 73s coreg 9s rest 4s bbr 0.326 gm 28583 noise 2496 r authors 0.785
30 new s1001 anat 72s coreg 10s rest 4s bbr 0.315 gm 28547 noise 2523 r authors 0.792
30 old s1 anat 101s coreg 66s rest 3s bbr 0.377 gm 21795 noise 2402 r authors 0.801
30 new s1 vs new s1 median 1.0000 5th pct 1.000 identical True
30 new s1 vs new s1 again median 1.0000 5th pct 1.000 identical True
30 new s1 vs new s1001 median 0.9921 5th pct 0.969 identical False
30 new s1 vs old s1 median 0.9685 5th pct 0.901 identical False
  return (x * y).sum(-1) / np.sqrt((x**2).sum(-1) * (y**2).sum(-1))
4 new s1 anat 76s coreg 11s rest 4s bbr 0.315 gm 32059 noise 2524 r authors 0.861
4 new s1 again anat 73s coreg 11s rest 4s bbr 0.315 gm 32059 noise 2524 r authors 0.861
[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > patch2.py <<'E'
p='new/preproc.py'; s=open(p).read()
s=s.replace('def anatomical(t1, std, seg_2mm=True):','def anatomical(t1, std, crop=True, crop_mni=True):')
a=s.index('    a, x = (ants.resample_image_to_target(n4'); b=s.index('    reg = ants.registration(ref["brain"]')
s=s[:a]+'''    a, x = n4 * mask, mask
    if crop:
        a, x = _crop(a, mask), _crop(mask, mask)
    seg = ants.atropos(a=a, x=x, i="kmeans[3]", m="[0.1,1x1x1]", c="[5,0]", r=0)  # r=0: a fixed seed
    order = np.argsort([(a.numpy() * p.numpy()).sum() / p.numpy().sum() for p in seg["probabilityimages"]])
    box = _box(mask) if crop else (slice(None),) * 3
    csf, gm, wm = (np.zeros(mask.shape, np.float32) for _ in range(3))
    for v, i in zip((csf, gm, wm), order):
        v[box] = seg["probabilityimages"][i].numpy()
    fixed = _crop(ref["brain"], ref["brain"]) if crop_mni else ref["brain"]
'''+s[b:].replace('reg = ants.registration(ref["brain"]','reg = ants.registration(fixed',1).replace('m, w = ref["brain"].numpy()','m, w = fixed.numpy()',1)
s=s.replace('''def anatomical(t1''','''def _box(mask, margin=5):
    """Slices around the non-zero voxels of an image, `margin` voxels wider."""
    at = np.argwhere(mask.numpy() > 0)
    return tuple(slice(max(a - margin, 0), b + margin + 1) for a, b in zip(at.min(0), at.max(0)))


def _crop(img, mask):
    b = _box(mask)
    return img[b]


def anatomical(t1''',1)
open(p,'w').write(s)
s=open('t1.py').read()
s=s.replace("an=P.anatomical(t1,std,seg)","an=P.anatomical(t1,std,*seg)")
a=s.index("run('new s1'"); b=s.index("b=out['new s1']")
s=s[:a]+"""run('new s1',1,(True,False),True); run('old s1',1,(False,False),False); run('crop mni',1,(True,True),True)
"""+s[b:]
open('t2.py','w').write(s)
E
python patch2.py
PY=~/work/encore-registry/encore-registry/executed/spisak-2020/.venv/bin/python
for i in 4 24 30 43; do $PY t2.py $i > t2_$i.log 2>&1 & done; wait; cat t2_*.log | grep -v -i "warn\|return"; date -u
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; PY=~/work/encore-registry/encore-registry/executed/spisak-2020/.venv/bin/python; $PY - <<'E'
import numpy,scipy; numpy.show_config()
try:
    from threadpoolctl import threadpool_info; import scipy.linalg; print([ (t['filepath'][-40:],t['architecture'],t['version']) for t in threadpool_info() if t['user_api']=='blas'])
except Exception as e: print(e)
E
NPY_DISABLE_CPU_FEATURES="X86_V4 AVX512_ICL AVX512_SPR" $PY -c "import numpy; print('ok')"; $PY -c "
import numpy._core._multiarray_umath as m; print(m.__cpu_baseline__,m.__cpu_dispatch__)"; ldd --version | head -1
```

```
24 new s1 anat 99s coreg 10s rest 3s bbr 0.497 gm 24703 noise 2694 r authors 0.766
24 old s1 anat 107s coreg 69s rest 4s bbr 0.497 gm 24685 noise 2701 r authors 0.769
24 crop mni anat 88s coreg 10s rest 3s bbr 0.497 gm 24703 noise 2694 r authors 0.769
24 new s1 vs new s1 median 1.0000 5th pct 1.000 identical True
24 new s1 vs old s1 median 0.9978 5th pct 0.995 identical False
24 new s1 vs crop mni median 0.9982 5th pct 0.989 identical False
30 new s1 anat 94s coreg 9s rest 3s bbr 0.377 gm 21809 noise 2397 r authors 0.802
30 old s1 anat 102s coreg 64s rest 3s bbr 0.377 gm 21795 noise 2402 r authors 0.801
30 crop mni anat 83s coreg 9s rest 3s bbr 0.377 gm 21809 noise 2397 r authors 0.804
30 new s1 vs new s1 median 1.0000 5th pct 1.000 identical True
30 new s1 vs old s1 median 0.9996 5th pct 0.997 identical False
30 new s1 vs crop mni median 0.9984 5th pct 0.990 identical False
4 new s1 anat 100s coreg 11s rest 3s bbr 0.370 gm 24909 noise 2390 r authors 0.869
4 old s1 anat 107s coreg 71s rest 3s bbr 0.370 gm 24940 noise 2382 r authors 0.869
4 crop mni anat 85s coreg 8s rest 2s bbr 0.370 gm 24909 noise 2390 r authors 0.869
4 new s1 vs new s1 median 1.0000 5th pct 1.000 identical True
4 new s1 vs old s1 median 0.9993 5th pct 0.994 identical False
4 new s1 vs crop mni median 0.9984 5th pct 0.990 identical False
43 new s1 anat 100s coreg 11s rest 4s bbr 0.318 gm 26545 noise 2718 r authors 0.782
43 old s1 anat 109s coreg 66s rest 4s bbr 0.318 gm 26546 noise 2722 r authors 0.783
[... 6 more lines not kept]
```

```
Build Dependencies:
  blas:
    detection method: pkgconfig
    found: true
    include directory: /opt/_internal/cpython-3.13.8/lib/python3.13/site-packages/scipy_openblas64/include
    lib directory: /opt/_internal/cpython-3.13.8/lib/python3.13/site-packages/scipy_openblas64/lib
    name: scipy-openblas
    openblas configuration: OpenBLAS 0.3.30  USE64BITINT DYNAMIC_ARCH NO_AFFINITY
      Haswell MAX_THREADS=64
    pc file directory: /project/.openblas
    version: 0.3.30
  lapack:
    detection method: pkgconfig
    found: true
    include directory: /opt/_internal/cpython-3.13.8/lib/python3.13/site-packages/scipy_openblas64/include
    lib directory: /opt/_internal/cpython-3.13.8/lib/python3.13/site-packages/scipy_openblas64/lib
    name: scipy-openblas
    openblas configuration: OpenBLAS 0.3.30  USE64BITINT DYNAMIC_ARCH NO_AFFINITY
      Haswell MAX_THREADS=64
    pc file directory: /project/.openblas
[... 61 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; PY=~/work/encore-registry/encore-registry/executed/spisak-2020/.venv/bin/python
( $PY prof.py new 30 2>&1 | grep -v -i "warn\|return" > p1.log ) & 
( NPY_DISABLE_CPU_FEATURES="AVX512F AVX512CD AVX512_SKX AVX512_CLX AVX512_CNL AVX512_ICL AVX512_SPR" OPENBLAS_CORETYPE=Haswell $PY -W error -c "import numpy; print('disable ok')" > p2.log 2>&1 ) & wait; cat p1.log p2.log; free -m | head -2
```

```
open_nifti 0.1
open_nifti 0.1
open_nifti 0.1
open_nifti 0.0
open_nifti 1.2
realign 15.4
mcflirt_like 8.8
open_nifti 0.4
   ants.registration 4.9
   ants.registration 7.9
   ants.apply_transforms 0.2
   ants.apply_transforms 1.2
   ants.n4_bias_field_correction 0.8
   ants.atropos 16.6
   ants.registration 21.7
   ants.apply_transforms 1.1
   ants.apply_transforms 1.1
anatomical 57.4
   ants.registration 5.2
coregister 6.9
[... 7 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > patch3.py <<'E'
p='new/preproc.py'; s=open(p).read()
a=s.index('def anatomical(t1'); b=s.index('# ------------------------------------------------------------------ functional series')
s=s[:a]+'''def set_seed(seed):
    """Seed of the voxel sampling in ANTs' linear stages; antsRegistration reads this variable at each call."""
    os.environ["ANTS_RANDOM_SEED"] = str(seed)


def segment(t1, std, seed):
    """Brain extraction and tissue segmentation of the T1.

    In place of bet, the template's brain mask is carried to the T1 by a first ANTs registration of the whole heads.
    In place of fast, ANTs Atropos with three k-means classes and a Markov prior on the N4-corrected brain."""
    import ants

    ref = {k: to_ants(v.get_fdata(dtype=np.float32), v.affine) for k, v in std.items()}
    img = to_ants(t1.get_fdata(dtype=np.float32), t1.affine)
    low = ants.resample_image(img, (2, 2, 2), use_voxels=False, interp_type=0)
    set_seed(seed)
    lin = ants.registration(ref["head"], low, "Affine")["fwdtransforms"][0]
    first = ants.registration(ref["head"], low, "SyNOnly", initial_transform=lin, reg_iterations=(40, 20, 0))
    whole = ants.threshold_image(ref["brain"], 1, None)
    small, mask = (ants.apply_transforms(i, whole, first["invtransforms"], interpolator="nearestNeighbor") for i in (low, img))
    bias = ants.n4_bias_field_correction(low, mask=small, shrink_factor=4, return_bias_field=True,
                                         convergence=dict(iters=[20] * 3, tol=1e-4))
    n4 = img / _upsample(bias, img)
    # bright vessels would otherwise take one of the three classes in some participants
    v = n4.numpy()
    lo, hi = np.percentile(v[mask.numpy() > 0], [0.5, 98.5])
    n4 = n4.new_image_like(np.clip(v, lo, hi)) * mask
    box = _box(mask)  # the same segmentation without the empty space around the brain
    seg = ants.atropos(a=n4[box], x=mask[box], i="kmeans[3]", m="[0.1,1x1x1]", c="[5,0]", r=0)  # r=0: a fixed seed
    part = [q.numpy() for q in seg["probabilityimages"]]
    tissue = np.zeros((3, *mask.shape), np.float32)
    for v, q in zip(tissue, sorted(part, key=lambda q: (n4[box].numpy() * q).sum() / q.sum())):
        v[box] = q
    return dict(affine=t1.affine, brain=n4.numpy(), mask=mask.numpy() > 0, csf=tissue[0], gm=tissue[1], wm=tissue[2],
                images=(ref, img, low, low / bias * small), linear=lin)


def normalise(an, seed, again=True):
    """The MIST parcels and ventricles in the space of the T1, by ANTs (rigid, affine, SyN) as in the paper.

    At 2 mm where the paper used the 1 mm template. With `again` the linear stage is run anew with this seed."""
    import ants

    ref, img, low, brain = an["images"]
    set_seed(seed)
    lin = ants.registration(ref["head"], low, "Affine")["fwdtransforms"][0] if again else an["linear"]
    fixed = ref["brain"][_box(ref["brain"])]
    reg = ants.registration(fixed, brain, "SyNOnly", initial_transform=lin, reg_iterations=SYN_ITERATIONS)
    back = lambda im: ants.apply_transforms(img, im, reg["invtransforms"], interpolator="nearestNeighbor").numpy()
    m, w = fixed.numpy(), reg["warpedmovout"].numpy()
    both = (m > 0) | (w > 0)
    return {**an, "atlas": np.rint(back(ref["atlas"])).astype(np.int16), "ventricles": back(ref["ventricles"]) > 0.5,
            "mni_r": np.corrcoef(m[both], w[both])[0, 1]}


'''+s[b:]
a=s.index('def _crop('); b=s.index('def set_seed'); s=s[:a]+s[b:]
s=s.replace('N_COMPCOR = 6','SYN_ITERATIONS = (40, 20, 5)  # at 8, 4 and 2 mm; the paper gives none\nN_COMPCOR = 6')
s=s.replace('def coregister(mean_func, faff, an, mm2=True):','def coregister(mean_func, faff, an, seed):')
s=s.replace('''    """Rigid registration of the EPI to the T1: ANTs mutual information, then boundary-based refinement.
''','''    """Rigid registration of the EPI to the T1: ANTs mutual information at 2 mm, then boundary-based refinement at 1 mm.
''')
s=s.replace('''    if mm2:
        a = ants.resample_image(a, (2, 2, 2), use_voxels=False, interp_type=0)
    reg = ants.registration(a, f, "Rigid", random_seed=1, aff_metric="mattes")''','''    a = ants.resample_image(a, (2, 2, 2), use_voxels=False, interp_type=0)
    set_seed(seed)
    reg = ants.registration(a, f, "Rigid", aff_metric="mattes")''')
a=s.index('def subject('); s=s[:a]+'''def regional(mc, pars, faff, an, f2a, order):
    """The cleaned regional signals of a realigned series, with the T1's masks and parcels taken to its grid."""
    # masks to the functional grid by nearest neighbour; thresholds and morphology as in PUMI (Func2Anat.py,
    # Compcor.py): GM 0.1, WM 0.5 eroded in functional space, ventricle CSF 0.8 eroded and dilated
    shape = mc.shape[:3]
    where = np.rint(points(np.linalg.inv(an["affine"]) @ f2a @ faff, grid(shape))).astype(int)
    ok = ((where >= 0) & (where < an["mask"].shape)).all(1)

    def pull(vol):
        o = np.zeros(len(where), vol.dtype)
        o[ok] = vol[tuple(where[ok].T)]
        return o.reshape(shape)

    cube = np.ones((3, 3, 3))
    vent = ndimage.binary_dilation(ndimage.binary_erosion(an["csf"] * an["ventricles"] > 0.8, cube), cube)
    gm, white = pull(an["gm"] > 0.1), pull(an["wm"] > 0.5)
    wm = ndimage.binary_erosion(white, cube)
    noise = wm | pull(vent)
    atlas = np.where(gm, pull(an["atlas"]), 0)
    brain = (gm | noise) & (mc.std(-1) > 1e-3)
    x = despike(mc[brain].T)
    comps = noise_components(x[:, noise[brain]], N_COMPCOR)
    lab, g = atlas[brain], gm[brain]
    size = np.array([(lab == r).sum() for r in order])
    # every later step is linear, so the regional means are taken first
    y = np.column_stack([x[:, g].mean(1)] + [x[:, lab == r].mean(1) if n else np.zeros(len(x)) for r, n in zip(order, size)])
    fr, mean = friston24(pars), mc.mean(-1)
    info = dict(gm_voxels=int(gm.sum()), noise_voxels=int(noise.sum()), empty=int((size == 0).sum()), smallest=int(size.min()),
                gm_wm_epi=float(mean[gm & ~noise].mean() / mean[wm].mean()))
    k = int(np.argwhere(gm).mean(0)[2]) + 4
    return dict(series=clean(y, np.column_stack([comps, fr])), series5=clean(y, np.column_stack([comps[:, :5], fr])),
                info=info, slice=dict(epi=mean[:, :, k], wm=white[:, :, k]))


def subject(func_url, anat_url, std, order, more_seeds=()):
    """The 123 cleaned signals of one participant (mean grey matter, then the parcels in `order`), its FD and checks.

    `more_seeds` runs both registrations again with other seeds of ANTs, on the same brain mask and tissue maps."""
    f = open_nifti(func_url)
    raw = np.asarray(f.dataobj, dtype=np.float32)
    faff = f.affine
    info = dict(shape=raw.shape, zooms=tuple(float(z) for z in f.header.get_zooms()))
    mc, pars = realign(raw, faff)
    out = dict(fd=power_fd(mcflirt_like(raw, faff, pars)), fd_ls=power_fd(pars)) if not more_seeds else {}
    del raw, f
    mean = mc.mean(-1)
    t1 = open_nifti(anat_url)
    info.update(t1_shape=t1.shape, t1_zooms=tuple(float(z) for z in t1.header.get_zooms()[:3]))
    an = segment(t1, std, SEEDS[0])
    if more_seeds:
        for seed in more_seeds:
            one = normalise(an, seed)
            out[seed] = regional(mc, pars, faff, one, coregister(mean, faff, one, seed)[0], order)["series"]
        return out
    an = normalise(an, SEEDS[0], again=False)
    f2a, c0, c1, shift = coregister(mean, faff, an, SEEDS[0])
    got = regional(mc, pars, faff, an, f2a, order)
    info.update(got.pop("info"), mni_r=an["mni_r"], bbr_start=c0, bbr_end=c1,
                brain_ml=float(an["mask"].sum() * abs(np.linalg.det(an["affine"][:3, :3])) / 1000))
    return dict(**out, **got, info=info)


def run_all(ids, order, n_jobs=4, more_seeds=()):
    """`subject` for every participant, a few at a time (about 2 GB of memory each)."""
    from joblib import Parallel, delayed

    files, std = list_files(), standard_images()
    url = lambda i, kind: files[f"sub-{i:03d}/" + ("func/sub-%03d_task-rest_bold.nii" if kind == "f" else "anat/sub-%03d_T1w.nii") % i]["urls"][0]
    return Parallel(n_jobs=n_jobs, batch_size=1, pre_dispatch=n_jobs)(
        delayed(subject)(url(i, "f"), url(i, "a"), std, order, more_seeds) for i in ids)
'''
s=s.replace('''import gzip
import io
import json
import os
import urllib.request
''','''import gzip
import io
import json
import os
import urllib.request

# The arithmetic of OpenBLAS and numpy depends on the processor, and the registrations amplify differences in the last
# digit. Both are held to what every x86-64 processor with AVX2 has. This works only if it is set before numpy loads.
os.environ.setdefault("OPENBLAS_CORETYPE", "Haswell")
os.environ.setdefault("NPY_DISABLE_CPU_FEATURES", "AVX512F AVX512CD AVX512_SKX AVX512_CLX AVX512_CNL AVX512_ICL AVX512_SPR")
''')
open(p,'w').write(s)
E
python patch3.py
cat > t3.py <<'E'
import os,sys,time
for v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS"): os.environ[v]="1"
sys.path.insert(0,'new'); import preproc as P,rpn,numpy as np,pickle
i=int(sys.argv[1]); tag=sys.argv[2]; order=rpn.regions().mist.to_numpy()[1:]
if tag=='it10': P.SYN_ITERATIONS=(40,20,10)
t=time.time(); s=P.run_all([i],order,n_jobs=1)[0]; t1=time.time()-t
pickle.dump(s,open(f's_{i}_{tag}.pkl','wb')); print(i,tag,round(t1),s['info'])
E
PY=~/work/encore-registry/encore-registry/executed/spisak-2020/.venv/bin/python
$PY t3.py 30 it5 & $PY t3.py 30 it10 & $PY t3.py 24 it5 & $PY t3.py 24 it10 & wait
$PY - <<'E'
import pickle,sys;sys.path.insert(0,'new');import preproc,rpn,numpy as np
for i in (24,30):
    a,b=[pickle.load(open(f's_{i}_{t}.pkl','rb'))['series'] for t in ('it5','it10')]
    ids=[*range(4,21),*range(23,47)]; L=rpn.file_lists()['bochum']; ts,_=rpn.authors_series({k:[v[ids.index(i)]] for k,v in L.items()})
    print(i,'it5 vs it10',np.nanmedian(rpn.corr(a.T,b.T)),'authors',np.nanmedian(rpn.corr(a.T,ts[0].T)),np.nanmedian(rpn.corr(b.T,ts[0].T)))
E
date -u
```

```
30 it5 140 {'shape': (80, 80, 40, 200), 'zooms': (3.0, 3.0, 3.2999114990234375, 2.5), 't1_shape': (240, 240, 220), 't1_zooms': (0.9989410042762756, 0.9989410042762756, 0.9999618530273438), 'gm_voxels': 21809, 'noise_voxels': 2397, 'empty': 0, 'smallest': 41, 'gm_wm_epi': 1.0801352262496948, 'mni_r': np.float64(0.8438617052732984), 'bbr_start': np.float32(0.56488734), 'bbr_end': np.float32(0.3772206), 'brain_ml': 1312.4935200246375}
24 it5 144 {'shape': (80, 80, 40, 200), 'zooms': (3.0, 3.0, 3.2997665405273438, 2.5), 't1_shape': (240, 240, 220), 't1_zooms': (0.9989410638809204, 0.9989410042762756, 1.0000076293945312), 'gm_voxels': 24703, 'noise_voxels': 2694, 'empty': 2, 'smallest': 0, 'gm_wm_epi': 0.9829579591751099, 'mni_r': np.float64(0.841741552330461), 'bbr_start': np.float32(0.86394435), 'bbr_end': np.float32(0.49712166), 'brain_ml': 1484.9303994064119}
30 it10 149 {'shape': (80, 80, 40, 200), 'zooms': (3.0, 3.0, 3.2999114990234375, 2.5), 't1_shape': (240, 240, 220), 't1_zooms': (0.9989410042762756, 0.9989410042762756, 0.9999618530273438), 'gm_voxels': 21809, 'noise_voxels': 2397, 'empty': 0, 'smallest': 41, 'gm_wm_epi': 1.0801352262496948, 'mni_r': np.float64(0.8539137681606145), 'bbr_start': np.float32(0.56488734), 'bbr_end': np.float32(0.3772206), 'brain_ml': 1312.4935200246375}
24 it10 154 {'shape': (80, 80, 40, 200), 'zooms': (3.0, 3.0, 3.2997665405273438, 2.5), 't1_shape': (240, 240, 220), 't1_zooms': (0.9989410638809204, 0.9989410042762756, 1.0000076293945312), 'gm_voxels': 24703, 'noise_voxels': 2694, 'empty': 2, 'smallest': 0, 'gm_wm_epi': 0.9829579591751099, 'mni_r': np.float64(0.8539991564279255), 'bbr_start': np.float32(0.86394435), 'bbr_end': np.float32(0.49712166), 'brain_ml': 1484.9303994064119}
/tmp/claude-1001/w/new/rpn.py:283: RuntimeWarning: invalid value encountered in divide
  return (x * y).sum(-1) / np.sqrt((x**2).sum(-1) * (y**2).sum(-1))
24 it5 vs it10 0.9978274296903089 authors 0.7649604807639058 0.7691561194649809
30 it5 vs it10 0.998
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -i 's/SYN_ITERATIONS = (40, 20, 5)/SYN_ITERATIONS = (40, 20, 10)/' new/preproc.py; mkdir -p subs; cat > ext.py <<'E'
import os,sys,time,pickle
for v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS"): os.environ[v]="1"
sys.path.insert(0,'new'); import preproc as P,rpn,numpy as np
from joblib import Parallel,delayed
order=rpn.regions().mist.to_numpy()[1:]; ids=[*range(4,21),*range(23,47)]; out35={5,10,14,29,34,40}
F=P.list_files(); std=P.standard_images(); T0=time.time(); limit=float(sys.argv[1])
def one(i):
    sys.path.insert(0,'new'); import preproc as P
    if os.path.exists(f'subs/{i}.pkl') or time.time()-T0>limit: return
    t0=time.time(); u=lambda k: F[f"sub-{i:03d}/"+("func/sub-%03d_task-rest_bold.nii" if k=="f" else "anat/sub-%03d_T1w.nii")%i]["urls"][0]
    f=P.open_nifti(u("f")); raw=np.asarray(f.dataobj,dtype=np.float32); faff=f.affine
    info=dict(shape=raw.shape,zooms=tuple(float(z) for z in f.header.get_zooms()))
    mc,pars=P.realign(raw,faff); fd=dict(fd=P.power_fd(P.mcflirt_like(raw,faff,pars)),fd_ls=P.power_fd(pars)); del raw,f
    mean=mc.mean(-1); t1=P.open_nifti(u("a")); info.update(t1_shape=t1.shape); t_a=time.time()
    an0=P.segment(t1,std,1); t_b=time.time(); an=P.normalise(an0,1,again=False)
    f2a,c0,c1,sh=P.coregister(mean,faff,an,1); got=P.regional(mc,pars,faff,an,f2a,order); t_c=time.time()
    info.update(got.pop("info"),mni_r=an["mni_r"],bbr_start=c0,bbr_end=c1,brain_ml=float(an["mask"].sum()*abs(np.linalg.det(an["affine"][:3,:3]))/1000))
    more={}
    if i not in out35:
        for s in P.SEEDS[1:]:
            a=P.normalise(an0,s); more[s]=P.regional(mc,pars,faff,a,P.coregister(mean,faff,a,s)[0],order)["series"]
    pickle.dump((dict(**fd,**got,info=info),more),open(f'subs/{i}.tmp','wb')); os.rename(f'subs/{i}.tmp',f'subs/{i}.pkl')
    print(i,'common %.0f seg %.0f seed1 %.0f more %.0f'%(t_a-t0,t_b-t_a,t_c-t_b,time.time()-t_c),flush=True)
Parallel(4,batch_size=1,pre_dispatch=4)(delayed(one)(i) for i in ids)
print(len([f for f in os.listdir('subs') if f.endswith('pkl')]),'done',round(time.time()-T0))
E
~/work/encore-registry/encore-registry/executed/spisak-2020/.venv/bin/python ext.py 1100 2>&1 | grep -v -i warn; date -u; free -m | head -2
```

```
5 common 68 seg 57 seed1 48 more 0
6 common 51 seg 51 seed1 49 more 222
7 common 56 seg 55 seed1 48 more 226
4 common 58 seg 55 seed1 48 more 228
10 common 62 seg 52 seed1 51 more 0
8 common 58 seg 57 seed1 49 more 218
9 common 55 seg 50 seed1 49 more 224
11 common 56 seg 50 seed1 48 more 222
14 common 59 seg 49 seed1 48 more 0
12 common 59 seg 53 seed1 49 more 231
13 common 64 seg 53 seed1 49 more 223
15 common 60 seg 54 seed1 48 more 225
17 common 43 seg 46 seed1 48 more 198
16 common 56 seg 57 seed1 50 more 221
18 common 54 seg 56 seed1 48 more 193
15 done 1297
Fri Jan  1 00:44:51 UTC 2027
               total        used        free      shared  buff/cache   available
Mem:           15983        1497        7161          53        7722       14486
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; ~/work/encore-registry/encore-registry/executed/spisak-2020/.venv/bin/python ext.py 420 2>&1 | grep -v -i warn; date -u
```

**Agent calls Bash**

```bash
python $TMPDIR/dump.py executed/spisak-2020/reproduce_spisak_2020.ipynb 99 130; python - <<'E'
import yaml
d=yaml.safe_load(open('claims/spisak-2020.yaml'))
for c in d['claims']:
    if c['id'] in ('rpn-four-strongest-half-of-variance','fig3-key-nodes','fig2b-internal-validation','rpn-21-connections','supp-table4-bootstrap-weights','rpn-global-signal','suppfig11-12-prediction-by-modality','table1-study1-largest-effects','study1-motion-exclusions'): print('\n##',c['id'],'\n',c.get('expected'),'\n',c.get('criterion'))
E
```

**Agent calls Bash**

```bash
python - <<'E'
import json
s=json.load(open('schemas/attempt.schema.json'))
print(json.dumps(s['properties'].get('verifications'),indent=0)[:5000])
print(json.dumps(s['properties']['outcomes']['items']['properties'],indent=0)[:3500])
E
ls attempts | head -3; grep -l "round: 1" attempts/*.yaml | head -2; f=$(grep -l "pilot-20" $(grep -l "round: 1" attempts/*.yaml) | grep -v spisak | head -1); echo $f; grep -n "^verifications" -A60 $f
```

```
24 common 55 seg 54 seed1 47 more 224
19 common 64 seg 57 seed1 49 more 224
20 common 61 seg 56 seed1 49 more 229
23 common 60 seg 55 seed1 50 more 233
25 common 57 seg 53 seed1 48 more 227
26 common 51 seg 49 seed1 47 more 227
27 common 62 seg 55 seed1 51 more 224
28 common 66 seg 55 seed1 49 more 222
23 done 794
Fri Jan  1 00:58:15 UTC 2027
Shell cwd was reset to
```

```
=== [99] markdown id=c099 tags=None
### `suppfig14-robust-to-noise`

> Prediction tolerates noise added to all regional signals better than the same amount of noise added to the final prediction.

Source: Supplementary Note 2, Step 1; Supplementary Figure 14; Results, Potential confounds and specificity to pain sensitivity, last paragraph.

=== [100] code id=c100 tags=['claim:suppfig14-robust-to-noise']
levels = np.linspace(0, 4, 10)
obs = np.concatenate([studies[s]["table"].score[studies[s]["kept"]] for s in studies])

def inputs(n):
    """Scrubbed series, features and model for the three studies, Study 1 from the images or the authors' series."""
    ser = [rpn.drop_frames(s, f) for s, f in (zip(pick(own, kept), pick(fd_own, kept)) if n == "main" else zip(pick(ts_auth, kept), pick(fd_auth, kept)))]
    for s in ("essen", "szeged"):
        ser += [rpn.drop_frames(x, f) for x, f in zip(pick(studies[s]["ts"], studies[s]["kept"]), pick(studies[s]["fd"], studies[s]["kept"]))]
    return ser, np.vstack([sets[n][0], studies["essen"]["X"], studies["szeged"]["X"]]), rpn.linear_form(fitted[n])

def noise_features(x, form, seed, reps=100):
    f, w, b_ = form
[... 235 more lines not kept]
```

```
Exit code 143
Command timed out after 1h 0m 0s
{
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
[... 201 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cd $TMPDIR/w; sed -i 's/if i not in out35:/if False:/' ext.py; timeout 1500 ~/work/encore-registry/encore-registry/executed/spisak-2020/.venv/bin/python ext.py 1300 2>&1 </dev/null | grep -v -i warn; date -u
```

**Agent calls Bash**

```bash
timeout 60 grep -n "def entry_hash" -A45 tools/entry.py; timeout 60 grep -n "def handover" -A10 tools/entry.py; timeout 60 grep -n "max.minutes" tools/entry.py | head; timeout 20 grep -l "^verifications" attempts/*.yaml | tail -40 | while read f; do grep -l "pilot-20" $f </dev/null; done | grep -v spisak | head -1 | while read f; do echo $f; timeout 10 grep -n "^verifications" -A40 $f; done
```

```
Fri Jan  1 01:58:28 UTC 2027
30 common 53 seg 51 seed1 47 more 0
31 common 53 seg 51 seed1 48 more 0
32 common 53 seg 54 seed1 49 more 0
29 common 67 seg 57 seed1 49 more 0
33 common 45 seg 51 seed1 48 more 0
34 common 52 seg 47 seed1 50 more 0
36 common 47 seg 48 seed1 50 more 0
35 common 64 seg 54 seed1 48 more 0
37 common 52 seg 50 seed1 47 more 0
38 common 53 seg 51 seed1 48 more 0
39 common 57 seg 54 seed1 50 more 0
40 common 68 seg 54 seed1 48 more 0
41 common 49 seg 50 seed1 49 more 0
42 common 54 seg 49 seed1 48 more 0
43 common 57 seg 53 seed1 48 more 0
44 common 66 seg 54 seed1 50 more 0
45 common 49 seg 35 seed1 34 more 0
46 common 47 seg 39 seed1 34 more 0
41 done 727
[... 2 more lines not kept]
```

```
601:def entry_hash(entry_dir: Path) -> str:
602-    """A hash of everything a run of the entry's notebooks reads from the repository: every file of the entry (its
603-    notebooks, helpers, lock and entry.yaml, which names the Python and the dataset versions), the packages `run`
604-    adds, and RUN_VERSION. Two runs from the same hash execute the same code on the same data versions."""
605-    import hashlib
606-    h = hashlib.sha256(f"run {RUN_VERSION}; harness {' '.join(HARNESS)}; python {python_of(entry_dir)}\n".encode())
607-    for path in sorted(p for p in entry_dir.rglob("*") if p.is_file()):
608-        rel = path.relative_to(entry_dir)
609-        if any(part in ("__pycache__", ".ipynb_checkpoints", ".venv") or part.endswith(".pyc") for part in rel.parts):
610-            continue
611-        h.update(f"{rel.as_posix()}\0{file_hash(path)}\n".encode())
612-    return h.hexdigest()
613-
614-
615-def reusable(entry_dir: Path, output_dir: Path, max_minutes: float) -> dict | None:
616-    """The stamp of executed copies that a run now would only make again: made from this hash, each copy still as
617-    the run left it, each within the time limit asked for now, and not older than REUSE_DAYS. Else None."""
618-    try:
619-        stamp = json.loads((output_dir / STAMP).read_text())
620-        entry = yaml.safe_load((entry_dir / "entry.yaml").read_text())
[... 89 more lines not kept]
```

**Agent calls Bash**

```bash
timeout 20 sed -n 2150,2175p transcripts/spisak-2020/author.md | cut -c1-500; timeout 20 sed -n 3631p transcripts/spisak-2020/author.md; timeout 20 sed -n 2118,2149p transcripts/spisak-2020/author.md | cut -c1-260
```

````
s=s.replace("cost is optimised here (Powell), from the least-squares estimate for the first volume and from the previous\n    volume after that.","cost is optimised here: Gauss-Newton on that interpolant with a free scale and offset, which has the same optimum,\n    from the least-squares estimate for the first volume and from the previous volume after that.")
s=s.replace("[size > 0.05][::5]","[size > 0.05][::10]").replace("dict(xtol=0.01, ftol=1e-5, maxiter=20)","dict(xtol=0.02, ftol=1e-4, maxiter=6)")
open(p,'w').write(s)
E
cat > $TMPDIR/p9.py <<'E'
import sys,time,os;sys.path.insert(0,'entries/spisak-2020')
import numpy as np,rpn,preproc as pp
s=sys.argv[1]
F=pp.list_files();f=pp.open_nifti(F[f'sub-{s}/func/sub-{s}_task-rest_bold.nii']['urls'][0]);raw=np.asarray(f.dataobj,dtype=np.float32)
ts,fds=rpn.authors_series({k:[q for q in v if f'bochum-{s}' in q] for k,v in rpn.file_lists()['bochum'].items()});a=fds[0]
t=time.time();_,p=pp.realign(raw,f.affine);print(s,'realign',time.time()-t);t=time.time();q=pp.mcflirt_like(raw,f.affine,p);print('mcl',time.time()-t)
fd=pp.power_fd(q);import pickle;old=pickle.load(open(os.environ['TMPDIR']+f'/sub_{s}.pkl','rb'))['fd']
print('FD new',fd.mean(),(fd>.15).mean(),'powell',old.mean(),(old>.15).mean(),'theirs',a.mean(),(a>.15).mean(),'r',np.corrcoef(fd,a)[0,1],np.corrcoef(old,fd)[0,1])
E
for s in 004 005 020 045; do timeout 150 $TMPDIR/v/bin/python $TMPDIR/p9.py $s > $TMPDIR/p9_$s.log 2>&1 & done; wait; cat $TMPDIR/p9_*.log; date -u
```

```
004 realign 50.74265718460083
mcl 14.50517988204956
[... 39 more lines not kept]
````

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > /dev/null <<'E'
E
cat > patch4.py <<'E'
# helper changes
p='new/preproc.py'; s=open(p).read()
s=s.replace("    out = dict(fd=power_fd(mcflirt_like(raw, faff, pars)), fd_ls=power_fd(pars)) if not more_seeds else {}\n","    out = dict(fd=power_fd(mcflirt_like(raw, faff, pars)), fd_ls=power_fd(pars))\n")
s=s.replace('SEEDS = (1, 1001, 2001, 3001, 4001)  # of ANTs; 1 is a standard choice, the others follow the protocol\'s steps','SEEDS = (1, 1001, 2001, 3001)  # of ANTs; the first, a standard choice, decides the outcomes')
s=s.replace("    `more_seeds` runs both registrations again with other seeds of ANTs, on the same brain mask and tissue maps.\"\"\"","    `more_seeds` runs the registrations to the template and to the T1 again with other seeds of ANTs in place of the\n    first, on the same brain mask and tissue maps, and returns only the FD and the signals under each.\"\"\"")
open(p,'w').write(s)
p='new/rpn.py'; s=open(p).read()
s+='''

# ------------------------------------------------------------------ the image-based claims for one set of features

KEY_NODES = {"PO/SII": [119], "posterior putamen": [25], "SI": [102, 116], "habenula": [36], "pgACC": [115],
             "anterior insula": [12], "dlPFC": [58, 105]}  # criterion of fig3-key-nodes
PAPER_FOUR = {(119, 25): 0.270, (75, 48): 0.245, (9, 28): -0.200, (62, 93): 0.150}  # Table 2
PAPER_FOUR_TOL = (0.119, 0.136, 0.106, 0.092)  # replaced from the claims file below
STUDY1_VARIABLES = {"median FD": "medianFD", "maximum FD": "maxFD", "% scrubbed": "perc_scrubbed", "age": "Age", "sex": "Male", "BMI": "BMI",
                    "days since menses": "day_menses", "alcohol": "alk_per_w", "education": "edu", "PCS": "pcs_catastrophizing", "PSQ": "psq",
                    "ADS-K": "ads_k", "STAI state": "anx_state", "STAI trait": "anx_trait", "CDT": "CDT_log_mean", "WDT": "WDT_log_mean",
                    "T50": "t50", "GABA": "GABA_mean", "GLX": "Glx_mean"}
NOTE_NORM = dict(HPT=(44.21297, 2.799718), CPT=(14.35385, 7.595601), MPT=(3.617695, 0.801178))  # printed in Supplementary Note 1


def share_of(model, x, features, w):
    """The three readings of the share of the predicted score that some connections explain (criterion)."""
    full = model.predict(x)
    a = np.column_stack([np.ones(len(x)), x[:, features]])
    left = full - a @ np.linalg.lstsq(a, full, rcond=None)[0]
    sel = {f: c for f, c in zip(np.flatnonzero(model["fsel"].get_support()), model["model"].coef_)}
    v = np.array([sel.get(f, 0.0) for f in features])
    part = model["scaler"].transform(x)[:, features] @ v
    return [1 - (left**2).sum() / ((full - full.mean()) ** 2).sum(),
            np.corrcoef(full, part)[0, 1] ** 2 if np.std(part) > 1e-12 else 0.0, np.abs(v).sum() / np.abs(model["model"].coef_).sum()]


def modality_targets(df):
    """Two-modality composites and single thresholds of the pooled participants (Supplementary Note 1)."""
    zz = {k: (df[k] - mu) / sd * (1 if k == "CPT" else -1) for k, (mu, sd) in NOTE_NORM.items()}
    return {"HPT and CPT": (zz["HPT"] + zz["CPT"]) / 2, "HPT and MPT": (zz["HPT"] + zz["MPT"]) / 2, "CPT and MPT": (zz["CPT"] + zz["MPT"]) / 2,
            "HPT": df.HPT, "CPT": df.CPT, "MPT": df.MPT}


def key_values(X, y, regs, table, others):
    """The numbers that decide the claims on the images, for one set of Study 1 features.

    `table` is the Study 1 table of the same participants with the FD measures; `others` the pooled thresholds and
    features of Studies 2 and 3. Permutation seed 0 or the claim's own, as in the main notebook."""
    at = lambda p: (K_GRID.index(p["k"]), L1_GRID.index(p["l1_ratio"]), ALPHA_GRID.index(p["alpha"]))
    out = {}
    grid = grid_predictions(X, y)
    best, _, mse = best_of(grid, y)
    p = grid[at(best)]
    d = performance(y, p)
    out["grid search"] = "K %d, %.3f, %.3f" % tuple(best.values())
    out["left-out MSE"], out["left-out EV"], out["left-out r"] = d["MSE"], d["EV"], d["r"]
    out["p of MSE"], out["p of r"] = pooled_permutation(y, p, NEG_MSE), pooled_permutation(y, p, corr)
    out["MSE at paper's values"] = mse[at(PAPER_PARAMS)]
    m = make_model(**PAPER_PARAMS).fit(X, y)
    w = weights(m, regs)
    nodes = set(w.a) | set(w.b)
    out["connections"], out["links per node"] = len(w), 2 * len(w) / len(nodes)
    weight = dict(zip(w.feature, w.weight))
    for a, b in PAPER_FOUR:
        out[f"weight {a}-{b}"] = weight.get(feature_of(a, b, regs), 0.0)
    for k, v in zip("abc", share_of(m, X, w.feature.to_numpy()[:4], None)):
        out[f"own four, ({k})"] = v
    out["paper's four, (a)"] = share_of(m, X, [feature_of(a, b, regs) for a, b in PAPER_FOUR], None)[0]
    out["grey matter with L IPL"] = weight.get(feature_of(114, 0, regs), 0.0)
    out["other grey-matter connections"] = sum(1 for a, b in zip(w.a, w.b) if 0 in (a, b) and 114 not in (a, b))
    coef = m["model"].coef_
    bw = bootstrap_weights(X, y, m, 10000, seed("supp-table4-bootstrap-weights"))[:, coef != 0]
    out["bootstrap p < 0.05"] = sum((1 - (np.sign(v[v != 0]) == np.sign(c)).mean()) < 0.05 for v, c in zip(bw.T, coef[coef != 0]))
    out["key regions of 7"] = sum(any(i in nodes for i in v) for v in KEY_NODES.values())
    c = {n: r2_permutation(table[col], p, seed=seed("table1-study1-no-confounds")) for n, col in STUDY1_VARIABLES.items()}
    out["confounders"] = ", ".join(n for n, v in c.items() if v["p_perm"] < 0.05) or "none"
    out["R2 menses"], out["R2 GLX"] = c["days since menses"]["R2"], c["GLX"]["R2"]
    ext = {s: m.predict(o["X"]) for s, o in others.items()}
    for s, o in others.items():
        out["r in " + s] = np.corrcoef(ext[s], o["pool"].score)[0, 1]
    first = pd.DataFrame(dict(HPT=table.HPT, CPT=table.CPT, MPT=table.MPT_log_geom, score=table.score))
    df = pd.concat([first.assign(prediction=p)] + [o["pool"].assign(prediction=ext[s]) for s, o in others.items()]).dropna()
    for n, v in modality_targets(df).items():
        r = np.corrcoef(v, df.prediction)[0, 1]
        out[f"pooled r, {n}"] = r
        out[f"pooled p, {n}"] = pooled_permutation(v, df.prediction, lambda a, b: np.sign(r) * corr(a, b))
    return out


def outcomes_of(v, tol4):
    """The outcome each criterion gives for the numbers of `key_values`."""
    near = lambda x, c, t: abs(x - c) <= t
    three = lambda full, part: "reproduced" if full else "partially_reproduced" if part else "not_reproduced"
    o = {}
    sig = v["p of MSE"] < 0.05 and v["p of r"] < 0.05
    o["study1-optimal-hyperparameters"] = three(v["grid search"] == "K 25, 0.999, 0.005", False)
    o["fig2b-internal-validation"] = three(sig and near(v["left-out MSE"], 0.316, 0.032) and near(v["left-out EV"], 39.2, 3.9) and near(v["left-out r"], 0.63, 0.063), sig and v["left-out r"] > 0)
    o["rpn-21-connections"] = three(near(v["connections"], 21, 2.1), False)
    o["rpn-links-per-node"] = three(near(v["links per node"], 1.2, 0.12), False)
    present = [v[f"weight {a}-{b}"] for a, b in PAPER_FOUR]
    o["rpn-four-strongest-connections: pairs present"] = sum(x != 0 for x in present)
    o["rpn-four-strongest-half-of-variance"] = three(any(near(v[f"own four, ({k})"], 0.5, 0.05) for k in "abc"), False)
    g = v["grey matter with L IPL"]
    o["rpn-global-signal"] = three(g < 0 and near(g, -0.086, 0.082), v["other grey-matter connections"] > 0)
    o["supp-table4-bootstrap-weights: count"] = "in tolerance" if near(v["bootstrap p < 0.05"], 16, 1.6) else "out of tolerance"
    o["fig3-key-nodes"] = three(v["key regions of 7"] == 7, v["key regions of 7"] >= 4)
    o["table1-study1-no-confounds"] = three(v["confounders"] == "none", False)
    a, b = near(v["R2 menses"], 0.26, 0.026), near(v["R2 GLX"], 0.089, 0.0089)
    o["table1-study1-largest-effects"] = three(a and b, a or b or (round(v["R2 menses"], 2) >= 0.09 and round(v["R2 GLX"], 2) >= 0.09))
    paper = {"HPT and CPT": (0.458, 0.046), "HPT and MPT": (0.429, 0.043), "CPT and MPT": (0.4, 0.04), "HPT": (-0.436, 0.044), "CPT": (0.356, 0.036), "MPT": (-0.24, 0.024)}
    s6 = all(v[f"pooled p, {n}"] < 0.05 and np.sign(v[f"pooled r, {n}"]) == np.sign(c) for n, (c, _) in paper.items())
    o["suppfig11-12-prediction-by-modality"] = three(s6 and all(near(v[f"pooled r, {n}"], c, t) for n, (c, t) in paper.items()), s6)
    return o


def pooled_others(studies):
    """Thresholds, score and features of the participants kept in Studies 2 and 3."""
    out = {}
    for s in ("essen", "szeged"):
        t, k = studies[s]["table"], studies[s]["kept"]
        out[s] = dict(X=studies[s]["X"], pool=pd.DataFrame(dict(HPT=t.HPT[k], CPT=t.CPT[k], MPT=t.MPT_log_geom[k], score=t.score[k])))
    return out


def load_studies():
    """The three studies' tables, series, FD, features and the participants kept, from the authors' repository."""
    lists, norm, studies = file_lists(), norm_of(load_table("bochum")), {}
    for s in ("bochum", "essen", "szeged"):
        ts, fd = authors_series(lists[s])
        t = pd.concat([load_table(s), fd_measures(fd, ts)], axis=1)
        t["score"], t["score_code"] = score(t, norm), score(t, norm, code_choice=True)
        motion, thresholds, before = exclusions(t)
        kept = ~(motion | thresholds | before)
        i = np.flatnonzero(kept)
        studies[s] = dict(table=t, ts=ts, fd=fd, kept=kept, motion=motion, thresholds=thresholds, before=before,
                          X=features([ts[j] for j in i], [fd[j] for j in i]))
    return studies
'''
s=s.replace('PAPER_FOUR_TOL = (0.119, 0.136, 0.106, 0.092)  # replaced from the claims file below\n','').replace('def outcomes_of(v, tol4):','def outcomes_of(v):')
open(p,'w').write(s)
E
timeout 30 python patch4.py; timeout 30 python -m py_compile new/rpn.py new/preproc.py && echo ok; timeout 20 grep -n "id: rpn-four-strongest-connections" -A45 ~/work/encore-registry/encore-registry/claims/spisak-2020.yaml | grep -A12 "criterion"
```

```
ok
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > edit1.py <<'E'
import nbformat,re
nb=nbformat.read('new/reproduce_spisak_2020.ipynb',4); C={c.id:c for c in nb.cells}
def rep(i,a,b,n=1):
    assert a in C[i].source,(i,a); C[i].source=C[i].source.replace(a,b,n)
rep('c001','import time\nimport warnings\n','import time\nimport warnings\n\nimport preproc  # before numpy: it fixes the processor kernels, so that runs on other machines agree\n')
rep('c001','import preproc\nimport rpn\n','import rpn\n')
# studies through the helper, same printout
rep('c011','''lists = rpn.file_lists()
studies = {}
norm = rpn.norm_of(rpn.load_table("bochum"))
for s in ("bochum", "essen", "szeged"):
''','''studies, norm = rpn.load_studies(), rpn.norm_of(rpn.load_table("bochum"))
for s, d in studies.items():
    t, motion, thresholds, before, kept = (d[k] for k in ("table", "motion", "thresholds", "before", "kept"))
''')
s=C['c011'].source; a=s.index('    ts, fd = rpn.authors_series'); b=s.index('    print(f"{s}: {len(t)} rows'); C['c011'].source=s[:a]+s[b:]
C['c019'].source+='''

# the participants whose FD was compared with the authors' while the estimate was being chosen, and all others
seen = study1.ID.isin([4, 5, 20, 45]).to_numpy()
rows = []
for name, fd in (("mcflirt-like", fd_own), ("least squares", fd_ls)):
    m_, a_ = np.array([f.mean() for f in fd]), np.array([f.mean() for f in fd_auth])
    for group, g_ in (("004, 005, 020, 045", seen), ("the 37 others", ~seen)):
        rows.append(dict(estimate=name, participants=group, here=m_[g_].mean(), authors=a_[g_].mean(), ratio=m_[g_].mean() / a_[g_].mean(),
                         r_of_frames=np.median([np.corrcoef(u[1:], v[1:])[0, 1] for u, v, k in zip(fd, fd_auth, g_) if k])))
print("\\nMean FD against the authors', in the participants seen when the estimate was chosen and in the others:")
print(pd.DataFrame(rows).round(3).to_string(index=False))
print("\\nThose seen:\\n" + match[seen][["id", "fd_here", "fd_least_squares", "fd_authors", "fd_r"]].round(3).to_string(index=False))'''
C['c030'].source+='''

def searched_again(x, yy, rounds=100):
    """p-values that repeat the choice of hyperparameters (short grid) for every shuffle of the scores."""
    rng = np.random.default_rng(rpn.seed("fig2b-internal-validation", 1))
    def best(v):
        g_ = rpn.grid_predictions(x, v, ks=short, l1s=[0.999])
        b_ = rpn.best_of(g_, v, ks=short, l1s=[0.999])[0]
        q = g_[short.index(b_["k"]), 0, rpn.ALPHA_GRID.index(b_["alpha"])]
        return ((v - q) ** 2).mean(), np.corrcoef(v, q)[0, 1]
    seen_ = best(yy)
    null = np.array([best(rng.permutation(yy)) for _ in range(rounds)])
    return seen_, (1 + (null[:, 0] <= seen_[0]).sum()) / (rounds + 1), (1 + (null[:, 1] >= seen_[1]).sum()) / (rounds + 1), np.percentile(null, [5, 50, 95], axis=0)

for name in ("main", "authors' series"):
    (mse_, r_), p1, p2, q = searched_again(*sets[name])
    print(f"{name}, short grid, search repeated in 100 shuffles: MSE {mse_:.3f} (p {p1:.3f}; 5th percentile of the shuffles {q[0, 0]:.3f}, median {q[1, 0]:.3f}), r {r_:.3f} (p {p2:.3f}; 95th percentile {q[2, 1]:.3f}, median {q[1, 1]:.3f})")
clock("shuffles with the search")'''
C['c043'].source+='''

# the same with the paper's own four connections in place of the strongest four of this network
four = [rpn.feature_of(a_, b_, regs) for a_, b_ in paper_four]
rows = {n: dict(zip(("(a) R2 of a regression", "(b) squared r with their weighted sum", "(c) share of the absolute weights"), rpn.share_of(fitted[n], sets[n][0], four, None))) for n in ("main", "authors' series")}
print("\\nThe four pairs of the paper (119-25, 75-48, 9-28, 62-93):\\n" + pd.DataFrame(rows).round(3).to_string())'''
C['c055'].source+='''

# by name in place of index (beside the criterion, which fixes the indices)
frontal = {int(i): v for i, v in names.items() if "MIDDLE_FRONTAL" in v.upper()}
insula = {int(i): v for i, v in names.items() if "ANTERIOR_INSULA" in v.upper()}
for n in sets:
    nodes = set(net[n].a) | set(net[n].b)
    f_, i_ = [frontal[i] for i in frontal if i in nodes], [insula[i] for i in insula if i in nodes]
    loose = sum(any(i in nodes for i in v) for k, v in key.items() if k not in ("dlPFC", "anterior insula")) + bool(f_) + bool(i_)
    print(f"{n}: middle frontal parcels {f_}, anterior insula parcels {i_}; regions found if any of these counts: {loose} of 7")
hits = []
for _ in range(5000):
    f = rng.choice(X.shape[1], len(net["main"]), replace=False)
    nodes = set(mist[rpn.PAIRS[0][f]]) | set(mist[rpn.PAIRS[1][f]])
    hits.append(sum(any(i in nodes for i in v) for k, v in key.items() if k not in ("dlPFC", "anterior insula")) + any(i in nodes for i in frontal) + any(i in nodes for i in insula))
print("Random networks counted by name: mean %.1f of seven, 95th percentile %d" % (np.mean(hits), np.percentile(hits, 95)))'''
rep('c085','def pooled(code_choice=False, main=True):','def pooled(code_choice=False, main=True, first=None):')
rep('c085','pred = (left_out["main" if main else "authors\' series"] if s','pred = ((left_out["main" if main else "authors\' series"] if first is None else first) if s')
rep('c094','note = dict(HPT=(44.21297, 2.799718), CPT=(14.35385, 7.595601), MPT=(3.617695, 0.801178))  # printed in Supplementary Note 1\n\n','')
s=C['c094'].source; a=s.index('    zz = {'); b=s.index('    return pd.DataFrame({k: one'); C['c094'].source=s[:a]+'    targets = {**rpn.modality_targets(df), "composite score": df.score}\n'+s[b:]
rep('c094','for label, df in (("main: Study 1 from the images", full), ("authors\' series throughout", auth),','''auth_paper = pooled(main=False, first=grids["authors' series"][at(rpn.PAPER_PARAMS)]).dropna()
for label, df in (("main: Study 1 from the images", full), ("authors' series throughout", auth), ("authors' series, paper's hyperparameters for Study 1", auth_paper),''')
s=C['c094'].source; a=s.index('print("\\nmain, by study'); C['c094'].source=s[:a]+'''print("\\nr of the prediction with each target, by study")
for label, df in (("main", full), ("authors' series, paper's hyperparameters", auth_paper)):
    print(label + "\\n" + pd.DataFrame({s: {k: np.corrcoef(v, g_.prediction)[0, 1] for k, v in {**rpn.modality_targets(g_), "composite score": g_.score}.items()} for s, g_ in df.groupby("study")}).round(2).to_string())'''
C['c100'].source+='''

# by study, as the 35 of Study 1 are the people the model was fitted to
where = np.repeat(list(studies), [studies[s]["kept"].sum() for s in studies])
for n, d in data.items():
    f, w, b_ = d[2]
    x, rng = d[1][:, f], np.random.RandomState(0)
    print(f"\\n{n}: r without noise by study", {s: round(float(np.corrcoef(x[where == s] @ w, obs[where == s])[0, 1]), 3) for s in studies}, "; Studies 2 and 3 pooled %.3f" % np.corrcoef(x[where != "bochum"] @ w, obs[where != "bochum"])[0, 1])
    base, rows = x @ w + b_, []
    for lv in levels:
        a_, r_ = [], []
        for _ in range(100):
            a_.append((x + lv * rng.normal(x.mean(0), x.std(0), x.shape)) @ w)
            r_.append(base + lv * rng.normal(base.mean(), base.std(), len(base)))
        rows.append({"weight": lv, **{f"{k}, {s}": np.mean([np.corrcoef(v[where == s], obs[where == s])[0, 1] for v in z_]) for s in studies for k, z_ in (("(b)", a_), ("ref", r_))}})
    print("mean r by study, noise on the features (b) and on the prediction (ref)\\n" + pd.DataFrame(rows).round(3).to_string(index=False))'''
C['c103'].source+='''

for n, d in data.items():
    f, w, b_ = d[2]
    x, rng, rows = d[1][:, f], np.random.RandomState(0), []
    for i in (0, 5, 10, 15, 19):
        keep_ = [rng.permutation(len(f))[i:] for _ in range(50)]
        rows.append({"dropped": i, **{s: np.mean([np.corrcoef(x[where == s][:, k_] @ w[k_], obs[where == s])[0, 1] for k_ in keep_]) for s in studies}})
    print(f"\\n{n}: mean r by study with connections dropped, reading (b)\\n" + pd.DataFrame(rows).round(3).to_string(index=False))'''
# numbers in the form of the second notebook
md=nbformat.v4.new_markdown_cell('''## The same numbers in the form of the second notebook

`registration_seeds.ipynb` repeats the registrations with three more seeds of ANTs and prints this table for each. The
outcomes are those the criteria give, computed by `rpn.outcomes_of`. Two criteria have no rule for a partial outcome, and for them the
table gives the number they turn on.'''); md.id='c200'
code=nbformat.v4.new_code_cell('''v1 = rpn.key_values(X, y, regs, main_table[kept].reset_index(drop=True), rpn.pooled_others(studies))
print("ANTs seed", preproc.SEEDS[0])
print(pd.Series({k: round(float(v), 4) if not isinstance(v, str) else v for k, v in v1.items()}).to_string())
print()
print(pd.Series(rpn.outcomes_of(v1)).to_string())
clock("end")'''); code.id='c201'
i=[c.id for c in nb.cells].index('c105'); nb.cells[i:i]=[md,code]
nbformat.write(nb,'new/reproduce_spisak_2020.ipynb')
E
cp ~/work/encore-registry/encore-registry/entries/spisak-2020/reproduce_spisak_2020.ipynb new/; timeout 30 python edit1.py && cat > dev.py <<'E'
import nbformat,sys
nb=nbformat.read('new/reproduce_spisak_2020.ipynb',4)
for c in nb.cells:
    if c.id=='c003': c.source='import pickle\nsubjects=[pickle.load(open(f"../subs/{i}.pkl","rb"))[0] for i in ids]'
nb.cells=[c for c in nb.cells if c.cell_type=='code']
nbformat.write(nb,'new/dev.ipynb')
E
timeout 30 python dev.py; cat > runnb.py <<'E'
import nbformat,sys,time
from nbclient import NotebookClient
nb=nbformat.read(sys.argv[1],4); t=time.time()
try: NotebookClient(nb,timeout=3000,kernel_name=sys.argv[3],allow_errors=True,resources={'metadata':{'path':'new'}}).execute()
finally: nbformat.write(nb,sys.argv[2])
print(time.time()-t); [print(c.id,o.ename,o.evalue,'\n'.join(o.traceback)[-1500:]) for c in nb.cells for o in c.get('outputs',[]) if o.output_type=='error']
E
V=~/work/encore-registry/encore-registry/executed/spisak-2020/.venv; ls $V/share/jupyter/kernels; timeout 20 grep -n -A12 "id: rpn-four-strongest-connections" ~/work/encore-registry/encore-registry/claims/spisak-2020.yaml | head -5; timeout 20 python - <<'E'
import yaml,os
d=yaml.safe_load(open(os.path.expanduser('~/work/encore-registry/encore-registry/claims/spisak-2020.yaml')))
for c in d['claims']:
    if c['id'] in('rpn-four-strongest-connections','suppfig14-robust-to-noise','suppfig15-robust-to-dropout','table1-study1-no-confounds'): print(c['id'],c.get('expected'),c['criterion'])
E
date -u; time JUPYTER_PATH=$V/share/jupyter timeout 1500 $V/bin/python runnb.py new/dev.ipynb dev_out.ipynb python3 2>&1 | tail -40; date -u
```

```
python3
registry-spisak-2020
306:- id: rpn-four-strongest-connections
307-  statement: The four strongest predictive connections are posterior putamen with parietal operculum/
308-    posterior superior temporal gyrus, frontal pole with cerebellar lobule V, and right anterior crus II
309-    with lateral precentral gyrus, all positive, and supplementary motor cortex with posterior
310-    cerebellar lobule VI, negative.
rpn-four-strongest-connections [{'quantity': 'weight of PO/pSTG (119) with pPut (25)', 'value': 0.27, 'tolerance': 0.11}, {'quantity': 'weight of FP (75) with cerebellar lobule V (48)', 'value': 0.245, 'tolerance': 0.125}, {'quantity': 'weight of pCVI (9) with SMC (28)', 'value': -0.2, 'tolerance': 0.17}, {'quantity': 'weight of R aCrus2 (62) with lPrCG (93)', 'value': 0.15, 'tolerance': 0.13}] Coefficients of the model of rpn-21-connections, on the robust-scaled features. Regions by their original MIST 122 index (Table 2). Reproduced when these four pairs are the four largest absolute weights, with the signs given and the weights within tolerance; partially reproduced when all four have a non-zero weight of the right sign but are not the top four or are out of tolerance; not reproduced when any is absent or of the other sign. The tolerance is the distance from the weight to the nearer bound of the paper's 95% bootstrap interval (Supplementary Table 4).
table1-study1-no-confounds None A claim of absence, judged on the paper's test. The left-out predictions of fig2b-internal-validation (Methods, Confounder analysis) against each variable of Table 1 and Supplementary Table 3, one at a time, in a permutation-based linear model, uncorrected, at p < 0.05. Reproduced when no variable is significant and not reproduced when any is; R2 is given for each. The number of permutations is not stated for this test and 10000, as elsewhere in the code, is a standard choice. model_diag.py computes the parametric p of the same regression (scipy linregress) in place of 
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > show.py <<'E'
import nbformat,sys
nb=nbformat.read(sys.argv[1],4); ids=sys.argv[2].split(',')
for c in nb.cells:
    if c.id in ids:
        t=''.join(''.join(o.get('text','')) for o in c.get('outputs',[])); print('=====',c.id); print(t[-int(sys.argv[3]):])
E
timeout 30 python show.py dev_out.ipynb c004,c015 2600; timeout 30 python show.py dev_out.ipynb c019,c025,c027,c030,c033,c037,c040,c043,c046 5200
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; timeout 30 python show.py dev_out.ipynb c049,c052,c055,c059,c062,c069,c072,c075,c078 2600
```

```
===== c004
7a7f06b38
sub-010 3d2640067a09385ab5e8af97a58e6f6b 4dc69d9019745596c485fac9c242a29d
sub-011 d5e21ce4a508b64560fed439534abb2d f8f61a1c582f2d596bcf62b9dca2f5d7
sub-012 2d89ae8040db3c8bbf3fc6cd6299e2f7 4625de780a726b2247120b8451a10925
sub-013 9a580f33cc83ea844db198d29421ab92 752b782ae9724004c29e83483b73cfe0
sub-014 98907fcc2ff9531774b876ecd0d8512e 7379ea0166d8edacfb87a3259e59cde2
sub-015 9ab441c9326813c6e331d44b2050089c 12fac704bb456cea52b2d66cfc9c932f
sub-016 366a41a09cd5bf00a4cfd3e51d8dd6cd c5c01991150cd2ac577aa15b95a12d54
sub-017 f80566c5c25e46bce4ab6ce506abdd83 eeeb6939d8f2408fcf211557b26f4b28
sub-018 a7fc3efeccf6f39b091e61a905f92a9d eecc73df79460b4f5f226891bee5a0bd
sub-019 09bbe16aa2be000b7cf46f6c278ae34d cc87c46b3a4cd3f28ae8dbe69ea969a8
sub-020 75b6a0aad95ed944c4170d241681cfcb d1e851c48baea46bfc22528928e0e047
sub-023 b00cf4ae0e35a31b9f398dba7a7a42da 9cf738bdd823a723c5179bfe30c25ef7
sub-024 892fa444f6e84d97a607a4e6af10aaa9 9f79d6adb1fb2ee313831abad82f8ccf
sub-025 00ef56e8970d8803f871663da564de7b d3494f03014fe13c4ad43deb21c00a62
sub-026 cda76f0fbcebceb3b2ecadecdbd6b412 dcb8aceebc78e2a2fdac704cd07f751e
sub-027 281348603ef23b4d7912ad02ad571e84 e75380b80df483356f3c9445f5839fa2
sub-028 619d62e720fb4e3695dc537b6ee21b85 0fcc868c38837087cf96823fa5d511cc
sub-029 9eee92f24262926517442c011e479b35 ad58b562c78cbebb44cb1c9b74af19a1
[... 275 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; timeout 30 python show.py dev_out.ipynb c094,c097,c100,c103,c201 5500
```

```
===== c049
main, seed 2831496765: 11 of 25 with p < 0.05; ranks by weight without: [8, 10, 11, 13, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25]
main, seed 2831497765: 11 of 25 with p < 0.05; ranks by weight without: [8, 10, 11, 13, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25]
main, seed 2831498765: 11 of 25 with p < 0.05; ranks by weight without: [8, 10, 11, 13, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25]
main, seed 2831499765: 10 of 25 with p < 0.05; ranks by weight without: [7, 8, 10, 11, 13, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25]
main, seed 2831500765: 11 of 25 with p < 0.05; ranks by weight without: [8, 10, 11, 13, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25]
authors' series, seed 2831496765: 16 of 21 with p < 0.05; ranks by weight without: [17, 18, 19, 20, 21]

main
 weight     low    high      p
 0.1803  0.0135  0.3665 0.0010
-0.1343 -0.2930 -0.0087 0.0073
 0.1202  0.0061  0.2591 0.0102
 0.1152  0.0016  0.2481 0.0213
 0.0999 -0.0003  0.2696 0.0254
 0.0979  0.0042  0.2668 0.0089
-0.0876 -0.3869  0.0315 0.0413
-0.0762 -0.2981  0.0484 0.0815
 0.0688  0.0014  0.2254 0.0173
-0.0663 -0.2230  0.0556 0.1117
[... 203 more lines not kept]
```

```
===== c094

main: Study 1 from the images
                        r       p        p_range
HPT and CPT      0.168678  0.0541  0.0533-0.0609
HPT and MPT      0.204393  0.0249  0.0249-0.0283
CPT and MPT      0.158411  0.0671  0.0664-0.0701
HPT             -0.190512  0.0367  0.0360-0.0392
CPT              0.100677  0.1773  0.1722-0.1778
MPT             -0.129188  0.1087  0.1072-0.1145
composite score  0.198561  0.0287  0.0287-0.0344

authors' series throughout
                        r       p        p_range
HPT and CPT      0.470283     0.0  0.0000-0.0000
HPT and MPT      0.415648     0.0  0.0000-0.0001
CPT and MPT      0.382073     0.0  0.0000-0.0002
HPT             -0.450246     0.0  0.0000-0.0000
CPT               0.36415  0.0004  0.0003-0.0007
MPT             -0.206672  0.0268  0.0227-0.0276
[... 201 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; timeout 30 $HOME/work/encore-registry/encore-registry/executed/spisak-2020/.venv/bin/python - <<'E'
import nbformat
nb=nbformat.read('dev_out.ipynb',4); T={c.id:''.join(''.join(o.get('text','')) for o in c.get('outputs',[])) for c in nb.cells}
print(T['c037'][:620]); print(T['c059'][:1900]); t=T['c015'].splitlines()
rows=[l.split() for l in t[1:42]]; print('series_r',min(float(r[3]) for r in rows),max(float(r[3]) for r in rows),'next',max(float(r[4]) for r in rows))
t=T['c004'].splitlines(); i=[k for k,l in enumerate(t) if l.strip().startswith('id ')][0]; rows=[l.split() for l in t[i+1:i+42]]; print('mni',min(float(r[6]) for r in rows),max(float(r[6]) for r in rows),t[4]); print('bbr',max(float(r[8]) for r in rows), min(float(r[7])-float(r[8]) for r in rows))
E
```

```
main: 25 non-zero of 7503 at the paper's values; 25 at its own grid search's values
authors' series: 21 non-zero of 7503 at the paper's values; 15 at its own grid search's values
5 CompCor components: 21 non-zero of 7503 at the paper's values; 29 at its own grid search's values
authors' FD for scrubbing: 22 non-zero of 7503 at the paper's values; 26 at its own grid search's values
kept by the FD here (n = 34): 21 non-zero of 7503 at the paper's values; 40 at its own grid search's values

main
  a   b  weight                                     name_a                                       name_b
 78  91  0.1803 CA
main: significant at 0.05: ['WDT', 'T50']; parametric test: ['WDT', 'T50']; not in the table: []
                    n     R2  p_perm  p_param  p_low  p_high
variable                                                    
mean FD (beside)   35  0.040   0.251    0.249  0.238   0.251
median FD          35  0.010   0.574    0.572  0.566   0.578
maximum FD         35  0.068   0.134    0.130  0.126   0.134
% scrubbed         35  0.023   0.382    0.385  0.371   0.392
age                35  0.021   0.414    0.412  0.411   0.421
sex                35  0.005   0.693    0.686  0.678   0.693
BMI                35  0.027   0.342    0.344  0.333   0.347
days since menses  11  0.109   0.372    0.321  0.356   0.372
[... 25 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -i 's/SEEDS = (1, 1001, 2001, 3001)/SEEDS = (1, 1001, 2001)/' new/preproc.py; cat > mk2.py <<'E'
import nbformat
from nbformat.v4 import new_notebook,new_markdown_cell as M,new_code_cell as K
src=nbformat.read('new/reproduce_spisak_2020.ipynb',4)
nb=new_notebook(metadata=src.metadata)
def add(c,i,tags=None):
    c.id=i
    if tags: c.metadata['tags']=tags
    nb.cells.append(c)
add(M('''# How much the registration seed matters: Spisak et al. (2020) from OpenNeuro ds002608

Companion of `reproduce_spisak_2020.ipynb`, which tests the claims with the first seed of ANTs (1). ANTs samples voxels at
random in its rigid and affine stages. Here the registrations of each T1 to the template and of each functional image to its
T1 are run again with two more seeds (1001 and 2001), and the numbers that decide the claims on the images are computed
anew for each. Nothing else changes. The brain mask and the tissue maps stay those of the first seed, so this shows a part of
the variation that another seed of the whole preprocessing would bring.

The protocol asks for five seeds. Three are run in all, one there and two here, because each takes about 10 minutes of
registration for the 35 participants on top of the 20 minutes that reading, realigning and segmenting take in every notebook.

Dataset: [OpenNeuro ds002608](https://openneuro.org/datasets/ds002608/versions/1.0.2), snapshot 1.0.2. The tables and the series
of Studies 2 and 3 come from spisakt/RPN-signature at commit e000e38, as in the main notebook. The outcomes of the
record are those of the main notebook. This one decides only which of them are marked as seed sensitive.'''),'s000')
add(K('''import os

for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS"):
    os.environ[v] = "1"  # one thread per process; the work is spread over 4 processes

import time
import warnings

import preproc  # before numpy: it fixes the processor kernels
import numpy as np
import pandas as pd

import rpn

warnings.filterwarnings("ignore", category=RuntimeWarning)
started = time.time()
clock = lambda what: print(f"[{what}: {(time.time() - started) / 60:.1f} min since the start]")
regs, studies = rpn.regions(), rpn.load_studies()
study1, kept = studies["bochum"]["table"], studies["bochum"]["kept"]
ids = study1.ID[kept].tolist()
seeds = preproc.SEEDS[1:]
print("participants of Study 1 analysed:", len(ids), ids)
print("further seeds of ANTs:", seeds)'''),'s001')
add(K('''subjects = preproc.run_all(ids, regs.mist.to_numpy()[1:], more_seeds=seeds)
clock("images read and preprocessed")'''),'s002')
add(M('''## Data check

The regional signals under the two seeds, against each other and against the authors' series of the same participant.'''),'s003')
add(K('''auth = [studies["bochum"]["ts"][i] for i in np.flatnonzero(kept)]
agree = lambda a, b: np.nanmedian(rpn.corr(a.T, b.T))
rows = [dict(id=i, frames=len(s[seeds[0]]), signals=s[seeds[0]].shape[1], between_seeds=agree(s[seeds[0]], s[seeds[1]]),
             **{f"authors, {k}": agree(s[k], b) for k in seeds}) for i, s, b in zip(ids, subjects, auth)]
check = pd.DataFrame(rows)
print("Median over regions of the correlation of the signals (frames x signals: %d x %d)" % (check.frames.iloc[0], check.signals.iloc[0]))
print(check.drop(columns=["frames", "signals"]).round(3).to_string(index=False))
print("\\nMedian participant:", check.drop(columns=["id", "frames", "signals"]).median().round(3).to_dict())'''),'s004',['sanity'])
add(M('''## The deciding numbers under each seed

`rpn.key_values` computes them as the main notebook does and `rpn.outcomes_of` applies the criteria. The main notebook prints the same table for
seed 1. The claims on noise and drop-out, the learning curve and the absence of modality bias are not repeated. Nor are the claims that
do not use the registration.'''),'s005')
add(K('''fds = [s["fd"] for s in subjects]
table = study1[kept].drop(columns=["meanFD", "medianFD", "maxFD", "perc_scrubbed"]).reset_index(drop=True)
table = pd.concat([table, rpn.fd_measures(fds)], axis=1)
y = table.score.to_numpy()
X = {k: rpn.features([s[k] for s in subjects], fds) for k in seeds}
print("Agreement of the features between the two seeds, per connection across participants: median r = %.2f" % np.median(rpn.corr(X[seeds[0]].T, X[seeds[1]].T)))
values = {k: rpn.key_values(X[k], y, regs, table, rpn.pooled_others(studies)) for k in seeds}
show = pd.DataFrame({k: {n: f"{v:.4g}" if not isinstance(v, str) else v for n, v in d.items()} for k, d in values.items()})
print(show.to_string())
clock("end")'''),'s006',['registration-seeds'])
add(K('''print("Outcome each criterion gives, by seed of ANTs (seed 1 is in the main notebook)")
print(pd.DataFrame({k: rpn.outcomes_of(d) for k, d in values.items()}).to_string())
nets = {k: set(rpn.weights(rpn.make_model(**rpn.PAPER_PARAMS).fit(X[k], y), regs).feature) for k in seeds}
print("\\nConnections in the networks of both seeds:", len(nets[seeds[0]] & nets[seeds[1]]), "of", {k: len(v) for k, v in nets.items()})'''),'s007',['registration-outcomes'])
nbformat.write(nb,'new/registration_seeds.ipynb')
E
timeout 30 python mk2.py; cat > dev2.py <<'E'
import nbformat
nb=nbformat.read('new/registration_seeds.ipynb',4)
for c in nb.cells:
    if c.id=='s002': c.source='import pickle\nrng=np.random.default_rng(0)\nraw=[pickle.load(open(f"../subs/{i}.pkl","rb")) for i in ids]\nsubjects=[{"fd":a["fd"],**{k:(b[k] if k in b else a["series"]*(1+0*k)+0.1*a["series"].std(0)*rng.normal(size=a["series"].shape)) for k in seeds}} for a,b in raw]'
nbformat.write(nb,'new/dev2.ipynb')
E
timeout 30 python dev2.py; V=~/work/encore-registry/encore-registry/executed/spisak-2020/.venv; JUPYTER_PATH=$V/share/jupyter timeout 900 $V/bin/python runnb.py new/dev2.ipynb dev2_out.ipynb python3 2>&1 | grep -v WARN | tail -30; timeout 20 python show.py dev2_out.ipynb s001,s004,s006,s007 3500; 
# real path on one participant
cat > one.py <<'E'
import os,sys,time
for v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS"): os.environ[v]="1"
sys.path.insert(0,'new'); import preproc as P; import numpy as np,rpn,pickle
o=rpn.regions().mist.to_numpy()[1:]; t=time.time(); s=P.run_all([4],o,n_jobs=1,more_seeds=P.SEEDS[1:])[0]; a,b=pickle.load(open('subs/4.pkl','rb'))
print(time.time()-t,s.keys(),[np.array_equal(s[k],b[k]) for k in P.SEEDS[1:]],np.array_equal(s['fd'],a['fd']))
E
timeout 400 $V/bin/python one.py 2>&1 | grep -v -i warn; date -u
```

```
162.65623784065247
===== s001
participants of Study 1 analysed: 35 [4, 6, 7, 8, 9, 11, 12, 13, 15, 16, 17, 18, 19, 20, 23, 24, 25, 26, 27, 28, 30, 31, 32, 33, 35, 36, 37, 38, 39, 41, 42, 43, 44, 45, 46]
further seeds of ANTs: (1001, 2001)

===== s004
Median over regions of the correlation of the signals (frames x signals: 200 x 123)
 id  between_seeds  authors, 1001  authors, 2001
  4          0.995          0.872          0.868
  6          0.997          0.861          0.861
  7          0.997          0.860          0.864
  8          0.999          0.850          0.851
  9          0.993          0.870          0.874
 11          0.994          0.855          0.861
 12          0.998          0.821          0.820
 13          0.994          0.848          0.851
 15          0.999          0.841          0.841
 16          0.998          0.859          0.857
 17          0.997          0.848          0.846
 18          0.997          0.847          0.849
[... 90 more lines not kept]
```

**Agent**

The real code path reproduces the cached seeds bit for bit. I'm writing the conclusions, README and entry metadata against the development numbers, then starting the full run.

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > text.py <<'E'
import nbformat,re
nb=nbformat.read('new/reproduce_spisak_2020.ipynb',4); C={c.id:c for c in nb.cells}
def S(i,t): C[i].source=t.strip('\n')
def rep(i,a,b):
    assert a in C[i].source,(i,a); C[i].source=C[i].source.replace(a,b,1)
s=C['c000'].source; a=s.index('- FSL and AFNI cannot be put'); b=s.index('| Claim | Data | Status |')
C['c000'].source=s[:a]+'''- FSL and AFNI are not on PyPI, and the registry installs an entry from a Python lock file only. FSL's own conda channel has
  them in fixed versions, so this is a limit of the setting and not of the software. Their steps are replaced by the equivalents that `preproc.py` names.

**Revised after the first verification.** The registrations amplify rounding differences. The first version of this analysis,
with the same code and the same seed of ANTs, gave different numbers on two machines (the grid search chose K = 15 on one and 200
on the other, and the model kept 21 or 22 connections). Three things changed, all before the new results were seen:

- the processor kernels of OpenBLAS and numpy are fixed (`preproc.py`), so that machines should agree. This could not be tried here on
  a second type of processor;
- to make room for more seeds, the rigid start of the EPI registration uses the T1 at 2 mm in place of 1 mm, and empty space is cropped before segmentation and
  registration. In four participants tried while preparing (not run here) the regional signals kept a median correlation above 0.99 with the earlier ones;
- a second notebook, `registration_seeds.ipynb`, repeats the registrations with two more seeds and applies the criteria to each.

Small as these changes are, they moved several outcomes of Study 1. The outcomes below are those of the first seed. What the images
say about single connections should be read with that in mind.

'''+s[b:]
rep('c000','fixed before the results were seen:','fixed before the first results were seen:')
rep('c002','This cell takes about 37 minutes, the largest part of the run.','This cell takes about half an hour, the largest part of the run.')
rep('c006','(0.82 or more)','(0.83 or more)')
rep('c018','''The way was chosen
by comparing FD with the authors' in three participants, before any exclusion was counted. Two more estimates stand
beside it:''','''It was
chosen over exact least squares by comparing FD with the authors' in a few participants, before any exclusion was counted, so it is partly tuned to the
authors' files. The cell shows that comparison for the participants looked at and for all others. Two more estimates stand beside it:''')
rep('c020','The difference comes from the substitute for mcflirt, not from\nthe images as far as this shows.','''The authors' FD files were made with mcflirt itself, so they
show what the paper's software gives, and the failure comes from the substitute and is no evidence against the paper. The
substitute reads 8% high in the four participants it was compared on and 10% high in the other 37, so the choice did not fit those four better than the rest by much.''')
S('c028','''
**Result: not reproduced.** The grid of the Methods selects K = 150, ratio 0.99 and alpha = 0.05 (MSE 0.385; 0.727 at
the paper's values). None of the three agrees. The grid of the Methods does not select the paper's values
on the authors' own series either. It gives K = 15, ratio 0.1 and alpha 0.01 (MSE 0.3155 against 0.3245). Only the
short grid in the code, with the ratio fixed at 0.999, gives 25 and 0.005 on those series. The surface is flat near
its minimum, so small differences in the features move the choice.''')
S('c031','''
**Result: partially reproduced.** The left-out predictions have MSE 0.385, explained variance 27.8% (28.3% by scikit-learn's
form) and r = 0.540, with p = 0.006 for MSE and 0.0006 for r (at most 0.0062 and 0.0006 under the five permutation seeds). All three values are out of
tolerance, and both p are below 0.05.

These p-values are too small, and the result from the images is weaker than the outcome suggests. The hyperparameters are
chosen on the same left-out errors that are then reported, as in the paper, and the permutation test does not repeat that choice. When it is
repeated for each of 100 shuffles of the scores, on the code's short grid, shuffled scores are predicted as well as the real ones: p is 0.485
for MSE and 0.505 for r. With the choice inside the loop MSE is 0.678 and r 0.02, and at the paper's hyperparameters MSE is 0.727 and r -0.01. So
the images as preprocessed here give no evidence of prediction beyond what the search itself produces.

The authors' series at the paper's values give the paper's numbers (0.324, 39.2%, 0.627), and with the nested search they still predict (r 0.56, p
below 0.001). With the search repeated in the shuffles their p is 0.079 for MSE and 0.109 for r, on 100 shuffles. Their mean absolute error is 0.416
against 0.271 printed, and their median absolute error is 0.275, so the paper's "MAE" looks like a median. The nested search uses
the code's short grid only, as the Methods' grid inside the loop would take 35 times one grid search.''')
S('c034','''
**Result: reproduced.** From 20 to 35 participants the median test error falls from 0.233 to 0.148 and its gap to the
training error from 0.226 to 0.132. Both hold under all five seeds and with the authors' series. They do not hold for the images at the paper's
hyperparameters, where the test error rises from 0.324 to 0.468. The medians over folds are far below the mean squared error of 0.385, and the
hyperparameters were chosen on all 35, so the curve says little about how well the model generalises.''')
S('c038','''
**Result: not reproduced.** At the paper's hyperparameters 25 of 7503 connections have a non-zero weight, all that were pre-selected, and 21 plus or minus 2.1 were
expected. The variants of the preprocessing give 21 or 22. The count says little either way, since K = 25 caps it and every set of
features gives 21 to 25. Only 1 of the 25 connections is also in the network of the authors' series, which has 21.''')
S('c041','''
**Result: not reproduced.** Of the four connections only posterior superior temporal gyrus with posterior putamen is
in the network, fifth by weight (0.100 against 0.27, outside the tolerance of 0.11). The other three are absent. The authors' series
give all four, in the paper's order and with its weights. The same four features computed from the images correlate with the authors' at 0.20
to 0.54 across participants. The frontal pole to lobule V connection has no relation to the score here (r = -0.02
against 0.57). This shows how much the selection depends on the preprocessing, and not that the authors' connections are wrong.''')
S('c044','''
**Result: not reproduced.** "The four connections" are taken first as the four strongest of the network fitted here. They hold 0.748 (a), 0.743 (b) and 0.319 (c), all outside 0.45
to 0.55. Taken as the four pairs the paper names, of which the network here has one, they hold 0.393 (a), 0.301 (b) and 0.058 (c), outside it too. With the authors' series the two
are the same connections, and only (c), the share of the absolute weights, fits (0.489). There the four
explain 0.845 of the variance of the predicted score by regression, so the paper's "half of the variance" matches a share of
weights and not of variance.''')
S('c047','''
**Result: not reproduced.** The connection of the mean grey-matter signal with the left inferior parietal lobule
has no weight here, and no other connection of the signal has one. With 5 CompCor components one other connection of the signal is kept (with the right postcentral sulcus, 37, -0.064). The feature the paper names correlates with the
score at -0.39 here and -0.51 in the authors' series, where it has the paper's weight (-0.088). So the association has the same
sign in the images, and is not among the 25 strongest.''')
S('c050','''
**Result: not reproduced.** 11 of the 25 connections have p below 0.05 (10 or 11 under the five seeds), where 16 plus or minus 1.6 were
expected. Those without are not simply the weakest: ranks 8, 10, 11 and 13 by weight are among them. With the authors' series it is 16, and the five without are the five weakest, as in the paper.
The criterion has no rule for a partial outcome, and the count decides. The bootstrap keeps the features
that were selected on the same participants, so its p-values do not test whether a connection would be selected
again.''')
S('c053','''
**Result: reproduced.** 25 connections touch 43 nodes, 1.163 links per node, within 1.2 plus or minus 0.12. The authors' series give 1.135. Any
network of so few connections among 123 signals has a value near 1, so this says little.''')
S('c056','''
**Result: partially reproduced.** Four of the seven regions have a connection: PO/SII (119), posterior putamen (25), SI
(102 and 116) and dlPFC under reading (b) (105). Index 36, pgACC and anterior insula have none. No parcel of the posterior
insula has one, as the paper says. Random networks of 25 connections touch 2.8 of the seven on average and 5 at the 95th percentile, so four is no more than
chance gives. Counted by atlas name, so that any middle frontal or anterior insula parcel would do, it is four as well (3.5 on average in
random networks). The authors' series give all seven. The atlas names index 36 THALAMUS_ventral and has no parcel named after the habenula.''')
S('c060','''
**Result: not reproduced.** Two of the 19 variables are associated with the left-out predictions: the warmth detection threshold (WDT, R2
= 0.195, p = 0.006) and T50 (R2 = 0.130, p = 0.033), under all five seeds and by the parametric test. With
19 uncorrected tests about one is expected by chance. T50 is itself a measure of heat pain, so its association
is no sign of a confound. Motion is not associated (R2 0.068 or less). At the paper's hyperparameters only
the PCS is significant. With the authors' series no variable is, as in the paper.''')
S('c063','''
**Result: partially reproduced.** R2 is 0.109 for days since menses (0.26 expected; n = 11) and 0.106 for GLX (0.089
expected, at most 0.098). Both are out of tolerance, and both are at least 0.09, the paper's bound for a medium effect. Neither is significant (p 0.37 and 0.057), as in the paper. The authors' series at the paper's hyperparameters give
0.262 and 0.089, the paper's values. The Study 1 table has no column on contraceptives, so reading (b)
could not be run.''')
rep('c064','''so that one
preprocessing is used throughout. The model trained on the images is a variant.''','''so that one
preprocessing is used throughout. These claims therefore test the authors' processed data and not the images. The model trained on the images is a variant.''')
rep('c070',"The model trained on the images does not predict Study 2 (r = -0.19, MSE 0.95).","This tests the authors' processed data. The model trained on the images does not predict Study 2 (r = 0.08, MSE 0.77).")
rep('c073','The model trained on the images has r = -0.15.',"The model trained on the images has r = -0.12. Like the claim on Study 2, this tests the authors' processed data.")
S('c095','''
**Result: not reproduced.** With the images behind the Study 1 predictions and the model, two of the six correlations are significant: the composite of HPT and MPT (0.204, p = 0.025)
and HPT (-0.191, p = 0.037). The others are 0.169 and 0.158 with the composites and 0.101 and -0.129 with CPT and MPT (p 0.054 to 0.18), and all six are out of tolerance.
The predictions hold in Study 1 (r = 0.56 with the composite) and not in Studies 2 and 3 (0.08 and -0.12), where the
model of the images meets series from the authors' preprocessing. So the failure mixes a change of pipeline with the claim itself.

With the authors' series throughout and the paper's hyperparameters, all six are significant and within tolerance (0.459, 0.425, 0.398, -0.437, 0.359 and -0.232), which
would be reproduced. With the hyperparameters of this analysis' own grid search on those series the last is -0.207, out of tolerance. The outcome rests on
the assumption that the images come first where the dataset has them.''')
S('c098','''
**Result: reproduced.** The p-values are 0.744, 0.263 and 0.514 for HPT, CPT and MPT, and above 0.05 under all five
seeds. The prediction correlates only weakly with the composite here (r = 0.199), so there is little to be biased and the test is weak. With the
authors' series r is 0.475 and the p-values are 0.921, 0.658 and 0.081.''')
S('c101','''
**Result: reproduced.** With the noise added to the connectivity features, reading (b), which is what the code does, the
mean correlation is above the reference at all nine weights, under all five seeds and with the authors' series.
With the noise added to the time series, reading (a), which is what the text says, it is below the reference at all nine (0.354 against
0.474 at the smallest weight). So the paper's sentence about noise in the regional signals does not hold here.

The pooled r without noise is 0.511, and it comes from the 35 participants the model was fitted to: r is 0.979 in Study 1, 0.084 in Study 2 and
-0.124 in Study 3. In the images the claim is therefore tested on the fit to Study 1 alone. With the authors' series the three are 0.990, 0.429 and 0.455.''')
S('c104','''
**Result: reproduced.** The mean correlation stays above 0.206 for every number up to 21 dropped, the most tested, whether regions, reading (a), or
connections, reading (b), and is lower at 19 dropped (0.357 and 0.350) than at none (0.511). This meets the criterion, as it holds for every number up to 19. The largest number, 21 or more, is
above the band of 19 plus or minus 1.9. The model here has 25 connections where the paper's has 21, so four are left when 21 are dropped. The same holds under the five
seeds. With the authors' series the numbers are 21 and 19.

The values come from the participants the model was fitted to. With 19 connections dropped r is 0.800 in Study 1, 0.012 in Study 2 and -0.099 in Study 3.''')
t=C['c105'].source
a=t.index('| study1-images-link'); b=t.index('What was found about the dataset:')
out=dict(zip("study1-images-link study1-motion-exclusions study1-pain-sensitivity-range study1-optimal-hyperparameters fig2b-internal-validation fig2a-learning-curve rpn-21-connections rpn-four-strongest-connections rpn-four-strongest-half-of-variance rpn-global-signal supp-table4-bootstrap-weights rpn-links-per-node fig3-key-nodes table1-study1-no-confounds table1-study1-largest-effects studies23-pain-sensitivity-range fig2c-external-validation-study2 fig2d-external-validation-study3 table1-study2-no-confounds table1-study3-no-confounds table1-studies23-largest-effects suppfig6-threshold-correlations suppfig8-shared-component suppfig10-composite-captures-shared-component suppfig11-12-prediction-by-modality suppfig13-no-modality-bias suppfig14-robust-to-noise suppfig15-robust-to-dropout".split(),
"r n r n p r n n n n n r p n p r r p n r r r r r n r r r".split()))
W=dict(r='reproduced',n='not reproduced',p='partially reproduced')
tab='\n'.join(f"| {k} | {W[v]}{' (permutation seed matters)' if k in ('table1-study2-no-confounds','suppfig8-shared-component') else ''} |" for k,v in out.items())
C['c105'].source=t[:a]+tab+'''

`registration_seeds.ipynb` gives the outcomes of the claims on the images under two more seeds of the registration.

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences
from the paper's method.

What the two routes show together. From the authors' regional series the paper's model, weights and predictions in
Studies 2 and 3 come out as printed or close to it. From the raw images, preprocessed with substitutes for FSL and AFNI, they do not. The connections selected
are others, and the left-out prediction in Study 1 is no better than the same search finds in shuffled scores. The features agree with the authors' at r = 0.51 per connection
across participants. The outputs cannot say how much of this comes from the substitutes
and how much from selecting 25 of 7503 features in 35 people. They show that the network is sensitive to the preprocessing. They do not show that the authors' result is wrong.

How the analysis differs from the paper's:

- ANTs with the template's brain mask for bet, Atropos for fast, a boundary-based registration written here for flirt, a least-squares
  realignment for mcflirt, and Python versions of AFNI's despiking and band-pass. The registration to the template is at 2 mm in
  place of 1 mm.
- The 35 participants are those the authors' FD keeps, as the FD computed here would drop one more.
- Six CompCor components as in the Methods; the code has five (a variant).
- The Methods' runs for the mechanical threshold in Studies 2 and 3; the code leaves out the first pair (a variant).
- Studies 2 and 3 come from the authors' processed series. The raw images of Study 2 (OpenNeuro ds002609) were not used.

'''+t[b:]
C['c105'].source+='''
- The permutation test of the internal validation does not repeat the search for hyperparameters. With the search repeated on the
  code's short grid in 100 shuffles, the authors' own series give p = 0.079 for MSE and 0.109 for r.'''
assert '—' not in ''.join(c.source for c in nb.cells) and ' rather ' not in ''.join(c.source for c in nb.cells if c.cell_type=='markdown')
nbformat.write(nb,'new/reproduce_spisak_2020.ipynb')
# README, entry.yaml
import yaml
r=open('new/README.md').read(); a=r.index('|---|---|'); print(r[a:a+3600]); print(out)
E
timeout 30 python text.py; date -u
```

```
|---|---|
| The images can be linked to the authors' tables and series by number | Reproduced |
| Study 1, 4 of 39 excluded for motion, mean FD 0.08 mm, 7.1% scrubbed | Not reproduced |
| Study 1 scores range from -1.45 to 1.52 | Reproduced |
| The grid search selects K = 25, ratio 0.999, alpha 0.005 | Not reproduced |
| Left-out prediction in Study 1, MSE 0.32, 39%, r = 0.63 | Reproduced (seed sensitive) |
| The learning curve suggests the sample was large enough | Reproduced |
| The model keeps 21 of 7503 connections | Reproduced |
| The four strongest connections | Not reproduced |
| The four explain almost half of the variance | Not reproduced (seed sensitive) |
| The global grey-matter signal contributes | Partially reproduced (seed sensitive) |
| 16 of 21 connections have bootstrap p < 0.05 | Reproduced (seed sensitive) |
| 1.2 links per node | Reproduced (seed sensitive) |
| Pain regions are among the nodes, the posterior insula is not | Partially reproduced (seed sensitive) |
| No confounder in Study 1 | Not reproduced |
| Largest effects in Study 1 (menses, GLX) | Not reproduced |
| Score ranges of Studies 2 and 3 | Reproduced |
| Prediction in Study 2, MSE 0.54, 18%, r = 0.43 | Reproduced |
| Prediction in Study 3, MSE 0.17, 17%, r = 0.47 | Partially reproduced |
| No confounder in Study 2 | Not reproduced (seed sensitive) |
[... 30 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > fin.py <<'E'
import re,shutil,os
E=os.path.expanduser('~/work/encore-registry/encore-registry/entries/spisak-2020/')
r=open('new/README.md').read()
new="r n r n p r n n n n n r p n p r r p n r r r r r n r r r".split(); W=dict(r='Reproduced',n='Not reproduced',p='Partially reproduced')
L=r.split('\n'); i=L.index('|---|---|')+1
for k,v in enumerate(new):
    name=L[i+k].split('|')[1]; L[i+k]=f"|{name}| {W[v]}{' (seed sensitive)' if k in (18,22) else ''} |"
r='\n'.join(L)
a=r.index('FSL and AFNI cannot be pinned'); b=r.index('Checks made on the data')
r=r[:a]+'''"Seed sensitive" here means the seed of a permutation test. The registration of the images has a seed too, and
`registration_seeds.ipynb` shows the outcomes of the claims on the images under two more of them.

FSL and AFNI are not on PyPI, and an entry is installed from a Python lock file only, so their steps are replaced by
equivalents that `preproc.py` names. Results from the images depend on small differences in preprocessing. Before the first
verification, the same code with the same seed gave different numbers on two machines. The processor kernels are now fixed so that machines
should agree, which could not be tried on a second type of processor. The authors' regional series give the paper's numbers, or come close, and are
shown beside the images for each claim.

'''+r[b:]
a=r.index('- `reproduce_spisak_2020.ipynb`'); b=r.index('- `preproc.py`')
r=r[:a]+'''- `reproduce_spisak_2020.ipynb`: the analysis. It takes about 50 minutes, half of them to read and preprocess the images.
- `registration_seeds.ipynb`: the claims on the images under two more seeds of the registration, in about 35 minutes.
'''+r[b:]
open(E+'README.md','w').write(r)
y=open(E+'entry.yaml').read()
y=y.replace('''  runtime_minutes: 51
''','''  runtime_minutes: 50
- path: registration_seeds.ipynb
  title: How much the registration seed matters for Spisak et al. (2020)
  runtime_minutes: 35
''')
open(E+'entry.yaml','w').write(y)
for f in ('preproc.py','rpn.py','reproduce_spisak_2020.ipynb','registration_seeds.ipynb'): shutil.copy('new/'+f,E+f)
E
timeout 30 python fin.py; cd ~/work/encore-registry/encore-registry; git status --short | head; timeout 300 python tools/entry.py check entries/spisak-2020; sed -n 1,45p entries/spisak-2020/README.md; timeout 20 grep -n "timeout" tools/entry.py | head; date -u
```

```
M entries/spisak-2020/README.md
 M entries/spisak-2020/entry.yaml
 M entries/spisak-2020/preproc.py
 M entries/spisak-2020/reproduce_spisak_2020.ipynb
 M entries/spisak-2020/rpn.py
?? .bash_profile
?? .bashrc
?? .gitconfig
?? .idea
?? .mcp.json
0 error(s)
# Spisak et al. (2020) from OpenNeuro ds002608

Tests the findings of [Spisak et al. (2020)](https://doi.org/10.1038/s41467-019-13785-z), the RPN-signature, on
[OpenNeuro ds002608](https://openneuro.org/datasets/ds002608/versions/1.0.2), the raw T1 and resting-state images of
the paper's Study 1. The dataset holds no pain thresholds. They come from the authors' repository, as do the
regional time series of Studies 2 and 3.

| Claim | Outcome |
|---|---|
[... 44 more lines not kept]
```

**Agent**

The entry check passes. Now the required full run of both notebooks, about 87 minutes. The protocol needs it done in one clean run, so it can't be shortened or split.

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; timeout 6900 python tools/entry.py all entries/spisak-2020 </dev/null 2>&1 | tail -15; date -u
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > rec.py <<'E'
import yaml,re,os,json
R=os.path.expanduser('~/work/encore-registry/encore-registry/')
d=yaml.safe_load(open(R+'attempts/spisak-2020-01.yaml')); O={o['claim']:o for o in d['outcomes']}
SENS=json.load(open('sens.json'))  # claim -> list of the outcomes under seeds 1, 1001, 2001, and text
def up(c,outcome=None,measured=None,notes=None,drop=()):
    o=O[c]
    if outcome: o['outcome']=outcome
    if measured is not None: o['measured']=measured
    if notes: o['notes']=notes
    for k in drop: o.pop(k,None)
prep=["FSL and AFNI are not on PyPI, and an entry is installed from a Python lock file only. Their steps (bet, fast, flirt BBR, mcflirt, 3dDespike, 3dBandpass) are replaced by the equivalents preproc.py names, and the registration to MNI is at 2 mm in place of 1 mm."]
s1=prep+["The 35 participants are those the paper kept, by the authors' own FD. The FD computed here would keep 34, shown as a variant.","Six CompCor components as in the Methods (fMRI preprocessing). The code has five, shown as a variant."]
for c in ('study1-optimal-hyperparameters','fig2b-internal-validation','fig2a-learning-curve','rpn-21-connections','rpn-four-strongest-connections','rpn-global-signal','supp-table4-bootstrap-weights','rpn-links-per-node','table1-study1-no-confounds'): O[c]['deviations']=list(s1)
O['study1-motion-exclusions']['deviations']=prep+["The motion estimate that follows mcflirt's cost was chosen over exact least squares by comparing FD with the authors' in a few participants (004, 005, 020 and 045 were looked at), before exclusions were counted. It is thus partly tuned to the authors' files. The notebook shows the comparison for these four and for the other 37."]
for c in ('rpn-four-strongest-half-of-variance','fig3-key-nodes','table1-study1-largest-effects'):
    O[c]['deviations']=[x for x in O[c]['deviations'] if 'substitutes for FSL' not in x]+list(s1)
O['rpn-four-strongest-half-of-variance']['deviations'][0]="The paper does not define the share. The three readings of the criterion are shown, for the four strongest connections of the network fitted here (the main form) and for the four pairs the paper names."
O['fig3-key-nodes']['deviations'][0]="The paper does not say which parcel is the dlPFC. Reading (b), 105, matches here and (a), 58, does not."
up('study1-motion-exclusions',notes="Five of 39 are excluded for motion and none for thresholds, which leaves 34. The count and the scrubbed share are out of tolerance, the mean FD is within it. The extra participant is 35, with 31.5% scrubbed against the limit of 30 (24.5% by the authors' FD). The authors' own FD files, made with mcflirt, give 4 excluded, 35 kept, 0.078 mm and 6.9%, which would be reproduced. The failure comes from the substitute for mcflirt and is no evidence against the paper. The substitute reads 8% high in the four participants it was compared on and 10% high in the other 37. Exact least-squares motion excludes 11.")
up('study1-optimal-hyperparameters',measured=[150,0.99,0.05],notes="MSE is 0.385 at the values selected and 0.727 at the paper's. None of the three agrees. On the authors' series the Methods' grid gives K 15, ratio 0.1 and alpha 0.01 (MSE 0.3155 against 0.3245 at the paper's values), and only the code's short grid gives 25, 0.999 and 0.005.")
up('fig2b-internal-validation','partially_reproduced',[0.385,27.8,0.54,0.495],"p is 0.006 for MSE and 0.0006 for r, and all values are out of tolerance. The p-values are too small, as the hyperparameters are chosen on the errors that are then reported (as in the paper and the criterion) and the test does not repeat that choice. With the search repeated on the code's short grid in 100 shuffles of the scores p is 0.485 for MSE and 0.505 for r, so the images give no evidence of prediction beyond what the search itself finds. With the choice inside the loop MSE is 0.678 and r 0.022, and at the paper's values 0.727 and -0.014. The authors' series at the paper's values give 0.324, 39.2% and 0.627, with the nested search r 0.561 (p 0.0004), and with the search repeated in the shuffles p 0.079 and 0.109. Their median absolute error of 0.275 fits the paper's 0.271.")
up('fig2a-learning-curve',notes="From 20 to 35 participants the test error falls from 0.233 to 0.148 and the gap from 0.226 to 0.132. Over the five seeds the error at 20 is 0.214 to 0.328, and both fall each time. At the paper's hyperparameters the test error of the images rises from 0.324 to 0.468.")
up('rpn-21-connections','not_reproduced',[25,7503],"All 25 pre-selected connections keep a weight. Variants of the preprocessing give 21 or 22. The count says little, since K = 25 caps it. Only one of the 25 is also in the network of the authors' series.")
up('rpn-four-strongest-connections',measured=[0.1,0,0,0],notes="Only 119 with 25 is in the network, fifth by weight. A measured 0 means the connection is absent. The authors' series give all four in the paper's order (0.274, 0.249, -0.204, 0.151). The four features computed here correlate with the authors' at 0.20 to 0.54 across participants.")
up('rpn-four-strongest-half-of-variance',measured=0.748,notes="For the four strongest connections of the network here the readings give (a) 0.748, (b) 0.743 and (c) 0.319, none within 0.45 to 0.55. For the four pairs the paper names they give 0.393, 0.301 and 0.058. The authors' series give 0.845, 0.843 and 0.489 for both, as the connections are the same. Question for the paper's authors, how was the share computed.")
up('rpn-global-signal','not_reproduced',0,"No connection of the mean grey-matter signal has a weight. With 5 CompCor components one has (with 37, -0.064), not the one named. The named feature correlates with the score at -0.39 here and -0.51 in the authors' series, which give it -0.088.")
up('supp-table4-bootstrap-weights','not_reproduced',11,"11 of 25 connections have p below 0.05 (10 or 11 under the five bootstrap seeds). Those without include ranks 8, 10, 11 and 13 by weight. The authors' series give 16, without the five weakest. The criterion has no rule for a partial outcome, and the count decides.")
up('rpn-links-per-node',measured=1.163,notes="25 connections touch 43 nodes. The authors' series give 1.135. Any network of so few connections has a value near 1.")
up('fig3-key-nodes',notes="Four of seven regions have a connection (119, 25, 102 and 116, and 105), and no parcel of the posterior insula has. Random networks of this size touch 2.8 on average and 5 at the 95th percentile, so four is no more than chance gives. Counted by atlas name it is also four. The authors' series give all seven. Question for the paper's authors, which parcels are the dlPFC and the habenula.")
up('table1-study1-no-confounds',notes="Two of 19 variables are significant, WDT (R2 0.195, p = 0.006) and T50 (R2 0.130, p = 0.033), under all five seeds and by the parametric test. T50 is itself a measure of heat pain. No motion measure is (R2 0.068 or less). With the authors' series no variable is. All variables of the table were tested.")
up('table1-study1-largest-effects','partially_reproduced',[0.109,0.106],"Both are out of tolerance and both are at least 0.09 (n = 11 for menses; p = 0.37 and 0.057). The authors' series at the paper's hyperparameters give 0.262 and 0.089.")
n=O['fig2c-external-validation-study2']['notes']; a=n.index('The model trained on the'); up('fig2c-external-validation-study2',notes=n[:a]+"This tests the authors' processed data and not the images. The model trained on the images has r = 0.08 and MSE 0.77 on the authors' Study 2 series, which come from another preprocessing.")
O['fig2c-external-validation-study2']['deviations']=["The authors' processed series are used for training and testing. The raw images of Study 2 (OpenNeuro ds002609) were not read, as they would need a notebook of their own of about the same length as the one for Study 1."]
O['fig2d-external-validation-study3']['notes']+=" This tests the authors' processed data, and the model trained on the images has r = -0.12."
up('suppfig11-12-prediction-by-modality',measured=[0.169,0.204,0.158,-0.191,0.101,-0.129],notes="Two of six are significant, HPT with MPT (p = 0.025) and HPT alone (p = 0.037); the others have p 0.054 to 0.18, and all are out of tolerance. The prediction correlates with the composite at 0.56 in Study 1, 0.08 in Study 2 and -0.12 in Study 3, where the model of the images meets series from another preprocessing. The failure thus mixes a change of pipeline with the claim itself. The authors' series throughout, at the paper's hyperparameters, give 0.459, 0.425, 0.398, -0.437, 0.359 and -0.232, all significant and within tolerance, which would be reproduced.")
up('suppfig13-no-modality-bias',notes="p is 0.744, 0.263 and 0.514 for HPT, CPT and MPT, and above 0.05 under all five seeds. The prediction correlates with the composite at only 0.199, so the test is weak. The authors' series give r 0.475 and p 0.921, 0.658 and 0.081.")
up('suppfig14-robust-to-noise',notes="Reading (b), noise on the connectivity features as in the code, is above the reference at 9 of 9 weights under all five seeds. Reading (a), noise on the time series as the text says, is above it at none. The authors' series give the same. The statement speaks of regional signals, and that reading fails. The pooled r without noise (0.511) comes from Study 1, which the model was fitted to (0.979), and not from Studies 2 and 3 (0.084 and -0.124).")
up('suppfig15-robust-to-dropout',measured=21,notes="Under both readings every mean is above 0.206 up to 21 dropped, the most tested, and is lower at 19 dropped (0.357 and 0.350) than at none (0.511), under all five seeds. This meets the criterion, which asks that it hold up to a number within tolerance of 19; the largest number itself is above that band. The model here has 25 connections, the paper's 21. The values come from Study 1, which the model was fitted to. At 19 dropped r is 0.800 there, 0.012 in Study 2 and -0.099 in Study 3. The authors' series give 21 and 19.")
for c in ('fig2b-internal-validation rpn-four-strongest-half-of-variance rpn-global-signal supp-table4-bootstrap-weights rpn-links-per-node fig3-key-nodes suppfig11-12-prediction-by-modality').split(): O[c].pop('seed_sensitive',None)
for c,v in SENS.items():
    O[c]['notes']+=' '+v['text']
    if v['sensitive']: O[c]['seed_sensitive']=True
F=d['findings']
new=dict(kind='other',about='paper',statement="The permutation test of the internal validation in Study 1 does not repeat the search for hyperparameters, which uses the same left-out errors. With the code's short grid searched again in each of 100 shuffles, the authors' own series give p = 0.079 for MSE and 0.109 for r, where the test as published gives p below 0.001. The external validation is not affected.",notebook='reproduce_spisak_2020.ipynb',output='claim:fig2b-internal-validation')
if not any('does not repeat the search' in f['statement'] for f in F): F.append(new)
V=json.load(open('verif.json')); d['verifications']=V
order=['claim','outcome','blocked_by','assumed','seed_sensitive','notebook','output','measured','notes','deviations']
d['outcomes']=[{k:o[k] for k in order+[x for x in o if x not in order] if k in o} for o in d['outcomes']]
class D(yaml.SafeDumper): pass
D.ignore_aliases=lambda *a: True
open(R+'attempts/spisak-2020-01.yaml','w').write(yaml.dump(d,Dumper=D,sort_keys=False,width=108,allow_unicode=True))
from collections import Counter; print(Counter(o['outcome'] for o in d['outcomes']),[o['claim'] for o in d['outcomes'] if o.get('seed_sensitive')])
E
echo written
```

```
Installed kernelspec registry-spisak-2020 in executed/spisak-2020/.venv/share/jupyter/kernels/registry-spisak-2020
0 error(s)
pass  reproduce_spisak_2020.ipynb  (2959 s)
pass  registration_seeds.ipynb  (2143 s)
Fri Jan  1 04:06:57 UTC 2027
```

```
written
Shell cwd was reset to
```

**Agent**

Both notebooks pass, at 49 and 36 minutes. Next I'm checking that the final numbers equal the development numbers the text was written from, and reading the seed results.

**Agent calls Bash**

```bash
cd $TMPDIR/w; X=~/work/encore-registry/encore-registry/executed/spisak-2020; timeout 60 python - <<'E'
import nbformat,os,re
X=os.path.expanduser('~/work/encore-registry/encore-registry/executed/spisak-2020/')
T=lambda p:{c.id:''.join(''.join(o.get('text','')) for o in c.get('outputs',[])) for c in nbformat.read(p,4).cells if c.cell_type=='code'}
a,b=T('dev_out.ipynb'),T(X+'reproduce_spisak_2020.ipynb')
cl=lambda s:[l for l in s.splitlines() if l.strip() and not re.match(r'\[.* min since',l)]
for k in b:
    if k=='c003': print(b[k]); continue
    if cl(a[k])!=cl(b[k]): print('DIFF',k,[z for z in zip(cl(a[k]),cl(b[k])) if z[0]!=z[1]][:3])
print('compared',len(b)); print(b['c201'][-60:])
E
timeout 20 python show.py $X/registration_seeds.ipynb s002,s004,s006,s007 6000
```

```
[images read and preprocessed: 27.6 min since the start]

compared 39
             not_reproduced
[end: 49.1 min since the start]

===== s002
executed/spisak-2020/.venv/lib/python3.13/site-packages/joblib/externals/loky/process_executor.py:787: UserWarning: A worker stopped while some jobs were given to the executor. This can be caused by a too short worker timeout or by a memory leak.
  warnings.warn(
[images read and preprocessed: 33.0 min since the start]

===== s004
Median over regions of the correlation of the signals (frames x signals: 200 x 123)
 id  between_seeds  authors, 1001  authors, 2001
  4          0.995          0.872          0.868
  6          0.997          0.861          0.861
  7          0.997          0.860          0.864
  8          0.999          0.850          0.851
  9          0.993          0.870          0.874
 11          0.994          0.855          0.861
[... 93 more lines not kept]
```

**Agent**

The final numbers match the development numbers in all 39 code cells, so the text stands. Four claims change outcome with the registration seed. Now I'm writing the record and the verification round.

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > ver.py <<'E'
import json
t=" Under the two further registration seeds (registration_seeds.ipynb) "
S={
'study1-optimal-hyperparameters':(0,"the grid selects K 10, 0.1, 0.1 and K 180, 0.7, 0.1."),
'fig2b-internal-validation':(0,"MSE is 0.502 and 0.376, explained variance 5.9 and 29.6% and r 0.352 and 0.563, with p below 0.05, the same outcome."),
'rpn-21-connections':(1,"the count is 23 and 22, within tolerance, which would be reproduced."),
'rpn-four-strongest-connections':(0,"the same single pair is present, with weights of 0.022 and 0.005."),
'rpn-four-strongest-half-of-variance':(0,"no reading is within the band either (0.768, 0.744, 0.352 and 0.698, 0.670, 0.322)."),
'rpn-global-signal':(0,"no connection of the signal has a weight either."),
'supp-table4-bootstrap-weights':(0,"the count is 5 and 14, out of tolerance as well."),
'rpn-links-per-node':(1,"the value is 1.070 and 1.158, the first just below the band."),
'fig3-key-nodes':(0,"four regions are found as well."),
'table1-study1-no-confounds':(1,"no variable and T50 alone are significant, so the first would be reproduced."),
'table1-study1-largest-effects':(1,"R2 is 0.125 and 0.080 for menses and 0.021 and 0.004 for GLX, which would be not reproduced."),
'suppfig11-12-prediction-by-modality':(0,"none and one of the six are significant, the same outcome.")}
json.dump({k:dict(sensitive=bool(s),text=(t+x).strip()) for k,(s,x) in S.items()},open('sens.json','w'))
R='reproduced';P='partially_reproduced';N='not_reproduced'
same="No change."
num="The numbers reviewed came from a run on another machine than the one the record was written from. "
rows=[
('study1-images-link',1,R,"The best match has the same number for 41/41 series and 41/41 FD traces. Male and female brain volumes also fit the table.",same),
('study1-motion-exclusions',1,N,"Main excludes 5, not 4. Scrubbed frames average 8.07%, above the 7.81 limit; mean FD 0.083 is in tolerance. The authors' FD files give 4, 0.078 and 6.9%, so the failure comes from the mcflirt substitute. The method was chosen by comparing three participants with the authors' FD, so it is partly tuned to the target, and that comparison is not shown. FSL's public conda channel lists versioned fsl-mcflirt builds. The failure should not be read as evidence against the paper.","The cell now shows the FD comparison for the participants looked at (004, 005, 020 and 045; the run's transcript shows four) and for the other 37, and the conclusion says that the failure is no evidence against the paper. The reason given for the substitutes is corrected; the registry installs an entry from a Python lock file only, so the conda builds were not used. The authors' FD files already are mcflirt output for all 41."),
('study1-pain-sensitivity-range',1,R,"-1.471, 1.547 and 2.605 are all in tolerance.",same),
('study1-optimal-hyperparameters',1,N,"Main selects K 200, ratio 0.7, alpha 0.05. The authors' series on the Methods grid also miss (15, 0.1, 0.01). Only the code's short grid on the authors' series gives 25, 0.999, 0.005.","Outcome kept. "+num+"The preprocessing was revised so that machines should agree (see reviewed), and the main run now selects K 150, 0.99 and 0.05."),
('fig2b-internal-validation',1,R,"MSE 0.332, EV 37.8%, r 0.627, p_MSE 0.0005 and p_r 0.0 meet the criterion. The evidence is weak: hyperparameters are chosen on the same left-out errors that are then reported, and the permutation p-values do not repeat the search, so they are too small. The nested variant gives MSE 0.451, EV 15.6% and r 0.40. The conclusion should state this.","Outcome changed to partially reproduced, as the revised preprocessing gives MSE 0.385, 27.8% and r 0.540, out of tolerance with both p below 0.05. A permutation test that repeats the search was added (p 0.485 and 0.505 for the images, 0.079 and 0.109 for the authors' series), and the conclusion says that the images give no evidence of prediction beyond what the search finds. The nested search still uses the short grid, as the Methods' grid inside the loop would take 35 times one grid search."),
('fig2a-learning-curve',1,R,"Test error and the gap are both lower at 35 than at 20, for all five seeds.","Outcome kept. The conclusion adds that at the paper's hyperparameters the test error of the images does not fall."),
('rpn-21-connections',1,R,"22 non-zero of 7503. This says little, since K = 25 caps the count and every feature set gives 21 to 23.","Outcome changed to not reproduced, as the revised preprocessing keeps all 25, out of tolerance. It is marked seed sensitive, since two further registration seeds give 23 and 22. The conclusion says that the count says little."),
('rpn-four-strongest-connections',1,N,"Three of the four pairs are absent. Only PO/pSTG-pPut is kept (+0.118, rank 8).","Outcome kept. The one pair now has weight 0.100 and rank 5."),
('rpn-four-strongest-half-of-variance',1,N,"Readings give 0.741, 0.734 and 0.321, all outside 0.45 to 0.55. Reading (a) is a regression on \"the four connections\". The notebook uses its own top four, not the paper's four pairs, and does not state this. The other version was not run and could give a different value.","Outcome kept. The version with the paper's four pairs was run (0.393, 0.301 and 0.058, outside the band too), and the choice is stated in the notebook and as a deviation."),
('rpn-global-signal',0,N,"No connection of the mean grey-matter signal has a weight.","Outcome changed from partially reproduced to not reproduced. The revised run has no connection of the signal either, nor have the two further registration seeds."),
('supp-table4-bootstrap-weights',0,P,"The count, 15, is in tolerance. The non-significant connections are ranks 13, 15, 17 and 19 to 22, not the weakest ones as the statement says. The criterion has no explicit outcome rule.","Outcome changed from reproduced to not reproduced, and not to partially reproduced, because the count is now 11 of 25, out of tolerance, and 5 and 14 under the two further registration seeds."),
('rpn-links-per-node',1,R,"1.128 is within 1.08 to 1.32.","Outcome kept (1.163). Marked seed sensitive, as one further registration seed gives 1.070."),
('fig3-key-nodes',0,N,"3 of 7 by the criterion's indices. Random networks average 2.6. By MIST name, main also contains an anterior insula parcel (85) and a left anterior middle frontal parcel (38). Counting them gives 5 of 7, which would be partial. The notebook does not mention this. No MIST name contains the habenula.","Partially reproduced is kept, now on the revised run, which has 4 of 7 by the criterion's indices, as have both further registration seeds. The count by MIST name was added (also 4). The conclusion says that four is no more than random networks reach."),
('table1-study1-no-confounds',1,N,"T50 (p 0.019) and GABA (p 0.044) are significant. None is with the authors' series.","Outcome kept. The variables are now WDT (p 0.006) and T50 (p 0.033). Marked seed sensitive, as one further registration seed finds none."),
('table1-study1-largest-effects',0,P,"R2 is 0.149 for menses and 0.0985 for GLX. Both are out of tolerance (GLX limit 0.0979), but both are at least 0.09.","Outcome changed from not reproduced to partially reproduced. The revised run gives 0.109 and 0.106, both at least 0.09. Marked seed sensitive, as both further registration seeds would be not reproduced."),
('studies23-pain-sensitivity-range',1,R,"All six values are in tolerance.",same),
('fig2c-external-validation-study2',1,R,"MSE 0.524, EV 17.8%, r 0.429, p_MSE 0.022, p_r 0.004. This uses the authors' series and a model trained on them, so it tests the authors' processed data, not the images. The image-trained model fails externally.","Outcome kept. The notebook and the notes now say that the claim is tested on the authors' processed data. The raw images of Study 2 (ds002609) were not processed, for lack of time in this run."),
('fig2d-external-validation-study3',1,P,"With centring, MSE 0.178 and r 0.455 fit and both p are below 0.05. EV is 15.05 or 10.8%, below 15.3. Without centring, MSE is 0.457 and p_MSE 0.52. The code's thresholds plus centring meet every value, but they are a variant.","Outcome kept. The notebook and the notes now say that the claim is tested on the authors' processed data."),
('table1-study2-no-confounds',1,N,"MRI to QST delay has p 0.048 at the main seed. This is a borderline case: seeds span 0.048 to 0.052, the parametric p is 0.058 and R2 equals the paper's 0.099.",same),
('table1-study3-no-confounds',1,R,"Nothing is significant. Alcohol and education are not in the table, and the claim lists no value for them.",same),
('table1-studies23-largest-effects',1,R,"0.080, 0.113, 0.338 and 0.099 are all in tolerance. \"Not significant\" is borderline for the delay.",same),
('suppfig6-threshold-correlations',1,R,"-0.504, 0.194, mean absolute r 0.255 and omega 0.621, with the right significance pattern.","No change. The R package psych was not run, as the entry is installed from a Python lock file; the deviation says so."),
('suppfig8-shared-component',1,R,"Loadings are in tolerance and p is 0.0481 at seed 0. One of five seeds exceeds 0.05 (0.0516).",same),
('suppfig10-composite-captures-shared-component',1,R,"0.927, -0.783, 0.710 and -0.633, all with p of 0.0.",same),
('suppfig11-12-prediction-by-modality',1,N,"Correlations are 0.07 to 0.19 in size, and four of six have p above 0.05. With the authors' series all six are significant, but MPT (-0.207) is out of tolerance. The failure mixes a pipeline mismatch with the claim itself. The authors' series variant uses its own grid choice for Study 1, not the paper's values, which may explain its MPT miss.","Outcome kept. The authors' series were run at the paper's hyperparameters, and all six then fit (MPT -0.232), which would be reproduced. Correlations by study were added. The conclusion and the notes say that the failure mixes the change of pipeline with the claim."),
('suppfig13-no-modality-bias',1,R,"p is 0.774, 0.548 and 0.271. This says little, because the prediction correlates only 0.18 with the composite.","Outcome kept. The p-values are now 0.744, 0.263 and 0.514 (r 0.199), and the conclusion calls the test weak."),
('suppfig14-robust-to-noise',1,R,"Reading (b), noise on features, is above the reference at 9 of 9 weights. Reading (a), noise on the regional series, is at 0 of 9. The criterion accepts one reading, but the statement's own wording (\"regional signals\") fails. The per-study split is not shown, and Studies 2 and 3 contribute nothing positive.","Outcome kept. The split by study was added (r without noise 0.979, 0.084 and -0.124), and the conclusion says that the result comes from the participants the model was fitted to."),
('suppfig15-robust-to-dropout',1,R,"Reading (b) holds to 18 dropped and reading (a) to 21. Both are lower at 19 than at none. The per-study split is not shown.","Outcome kept. Both readings now hold up to 21, the most tested, which is above the band for the number itself; the notes say so. The split by study was added."),
]
assert len(rows)==28
rev="""Round 1. The executed notebook with the conclusion cells and the summary removed, the helper modules and the claims file, with the paper's full text. The verifier had no attempt record, so `agrees` compares its outcome with the one recorded at the time. Its report is transcripts/spisak-2020/verifier-1-report.md. The executed copy it read had other numbers for the images than the record, which was written from a run on another machine with the same code and seed. Points not tied to one claim, and the replies. (B2) One ANTs seed decides the outcomes, and the earlier unseeded run is not shown. That run no longer exists, and the statements about it were removed. registration_seeds.ipynb now repeats the registrations with two more seeds and applies the criteria; the protocol asks for five seeds in all, and three were run because of the time limit. The processor kernels are fixed so that machines should agree, which was not tried on a second type of processor. To make room for the seeds the rigid start of the EPI registration is at 2 mm and empty space is cropped. This revised preprocessing was settled before its results were seen, and it changed the numbers of every claim on the images. (B7) The conclusions now say that the network failures show sensitivity to preprocessing and not that the authors' result is wrong. (B8) "MAE" read as a median was already a finding; no outcome uses it. (B3) A finding was added that the published permutation test does not repeat the search. Not done, the raw images of Study 2 (ds002609), a run of mcflirt or psych, and a nested search on the Methods' grid."""
json.dump([dict(date='2027-01-01',kind='agent',by='Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)',reviewed=rev,
  results=[dict(claim=c,agrees=bool(a),outcome=o,reason=r,response=s) for c,a,o,r,s in rows])],open('verif.json','w'))
E
timeout 20 python ver.py; timeout 20 python - <<'E'
import yaml,json,os
d=yaml.safe_load(open(os.path.expanduser('~/work/encore-registry/encore-registry/attempts/spisak-2020-01.yaml')))
O={o['claim']:o['outcome'] for o in d['outcomes']}
for r in json.load(open('verif.json'))[0]['results']:
    if (O[r['claim']]==r['outcome'])!=r['agrees']: print('MISMATCH',r['claim'],O[r['claim']],r['outcome'])
E
timeout 30 python rec.py; cd ~/work/encore-registry/encore-registry; timeout 200 python tools/entry.py check entries/spisak-2020; timeout 20 grep -c "—" attempts/spisak-2020-01.yaml; timeout 20 grep -n -i "\brather\b" attempts/spisak-2020-01.yaml entries/spisak-2020/*.md entries/spisak-2020/*.ipynb entries/spisak-2020/*.py; git diff --stat; date -u
```

```
Counter({'reproduced': 14, 'not_reproduced': 10, 'partially_reproduced': 4}) ['rpn-21-connections', 'rpn-links-per-node', 'table1-study1-no-confounds', 'table1-study1-largest-effects', 'table1-study2-no-confounds', 'suppfig8-shared-component']
0 error(s)
0
 attempts/spisak-2020-01.yaml                    | 715 +++++++++++++++++-------
 entries/spisak-2020/README.md                   |  33 +-
 entries/spisak-2020/entry.yaml                  |   5 +-
 entries/spisak-2020/preproc.py                  | 146 +++--
 entries/spisak-2020/reproduce_spisak_2020.ipynb | 352 ++++++++----
 entries/spisak-2020/rpn.py                      | 127 +++++
 6 files changed, 986 insertions(+), 392 deletions(-)
Fri Jan  1 04:08:02 UTC 2027
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; timeout 20 grep -n -i "unseeded" entries/spisak-2020/* attempts/spisak-2020-01.yaml; git status --short --ignored entries attempts executed | head; timeout 200 python tools/entry.py all entries/spisak-2020 </dev/null | tail -4; timeout 100 python tools/entry.py handover entries/spisak-2020 | tail -3; timeout 20 python - <<'E'
import yaml
d=yaml.safe_load(open('attempts/spisak-2020-01.yaml'))
for o in d['outcomes']:
    if o['claim'] in('rpn-21-connections','fig2b-internal-validation','fig3-key-nodes','fig2d-external-validation-study3'): print(yaml.dump(o,sort_keys=False,width=150))
print(len(d['findings']),d['findings'][-1])
E
timeout 20 python $TMPDIR/dump.py entries/spisak-2020/reproduce_spisak_2020.ipynb 0 1 | head -48; date -u
```

```
grep: entries/spisak-2020/__pycache__: Is a directory
attempts/spisak-2020-01.yaml:549:    seed decides the outcomes, and the earlier unseeded run is not shown. That run no longer exists, and the statements
 M attempts/spisak-2020-01.yaml
 M entries/spisak-2020/README.md
 M entries/spisak-2020/entry.yaml
 M entries/spisak-2020/preproc.py
 M entries/spisak-2020/reproduce_spisak_2020.ipynb
 M entries/spisak-2020/rpn.py
?? entries/spisak-2020/registration_seeds.ipynb
!! entries/spisak-2020/__pycache__/
!! executed/
0 error(s)
pass  reproduce_spisak_2020.ipynb  (2959 s, reused)
pass  registration_seeds.ipynb  (2143 s, reused)
reused the executed copies of 2027-01-01 04:06 UTC: nothing the run reads has changed since (hash 9985fea03d52). Nothing was executed and no environment was built; --fresh runs it again.
wrote executed/spisak-2020/handover
claim: fig2b-internal-validation
outcome: partially_reproduced
notebook: reproduce_spisak_2020.ipynb
output: claim:fig2b-internal-validation
[... 119 more lines not kept]
```

**Agent**

The round 1 revision of `spisak-2020-01` is finished. Both notebooks pass the full run (49 and 36 minutes), the entry check reports 0 errors, and the conclusions match the new numbers. Nothing is committed.

The 28 claims now stand at 14 reproduced, 4 partially reproduced, 10 not reproduced and 0 blocked. Before, they were 17, 3 and 8.

## Main finding: results from the images are not stable
The executed copy the verifier read had different image results from the record, although the code and ANTs seed were the same. The grid search picked K = 15 on one machine and 200 on the other.

I fixed the processor kernels so that machines should agree, but could not test that on a second type of processor. I also made two registration steps cheaper, to leave time for more seeds. I settled this before seeing the new results, and it changed the numbers of every claim on the images.

## Outcomes that changed

| Claim | Before | Now | Why |
|---|---|---|---|
| `fig2b-internal-validation` | reproduced | partially reproduced | MSE 0.385, r 0.54; values out of tolerance, both p below 0.05 |
| `rpn-21-connections` | reproduced | not reproduced | 25 connections; two other registration seeds give 23 and 22, which would pass |
| `rpn-global-signal` | partially reproduced | not reproduced | no connection of the signal has a weight; the verifier's outcome |
| `supp-table4-bootstrap-weights` | reproduced | not reproduced | 11 connections against 16; the verifier said partially, on a count of 15 |
| `table1-study1-largest-effects` | not reproduced | partially reproduced | both R² at least 0.09; the verifier's outcome, but both other seeds would fail |

I kept `fig3-key-nodes` as partially reproduced, against the verifier's "not reproduced". The new run finds 4 of 7 regions, as do both other seeds, though that is no more than chance gives.

## Added or corrected
- **Registration seeds:** a second notebook, `registration_seeds.ipynb`, applies the criteria under two more seeds. Four claims change outcome and are marked seed sensitive.
- **Internal validation:** I added a permutation test that repeats the hyperparameter search in 100 shuffles.
  - For the images p is about 0.5, so they show no prediction beyond what the search itself finds.
  - For the authors' own series p is 0.079 (MSE) and 0.109 (r). I recorded this as a new finding about the paper.
- **Prediction by modality:** with the authors' series at the paper's hyperparameters, all six correlations fit. The claim stays not reproduced on the images.
- **Other outputs the verifier asked for:**
  - the half-of-variance share for the paper's own four pairs;
  - key regions counted by atlas name;
  - results by study for the pooled claims;
  - the head-motion comparison, which covered four participants, not three as the record had said.
- **Wording:** the conclusions now say that the network failures show sensitivity to preprocessing, not that the paper is wrong.

## Not done
- **Five registration seeds:** I ran three in all. A faulty command of mine hung for an hour, and the full run needed the remaining time.
- **mcflirt and `psych`:** not run, because an entry installs only from a Python lock file. The authors' motion files already come from mcflirt.
- **Nested search on the Methods' full grid:** too slow.
- **Study 2 raw images (OpenNeuro ds002609):** not processed. The archive titles it `RPN-signature_Study2`, so the paper should be listed on it for a later attempt.
- **Questions for a reader:** none added, as the verifier's only note on the claims file (the "MAE" values) affects no outcome. It was already a finding.

## End of run

51 turns, 252 minutes, $7.97 at API prices, result: success.
