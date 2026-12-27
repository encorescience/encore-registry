# vered-2026 · author-revise-2 · run 52093847251

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; ls -R entries/vered-2026 | head -60; ls transcripts/vered-2026 questions paper; wc docs/protocol.md; cat transcripts/vered-2026/verifier-2-report.md
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/a297949c-d70b-4d52-b189-d77165fafafe/tool-results/b4sddm2d2.txt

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
Sun Dec 27 10:29:36 UTC 2026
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
[... 471 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 40,
 "limit": 420
}
```

```
40	on DANDI and `<archive>-<id>` otherwise ([archives.md](archives.md)). The
41	pipeline is described in [pipeline.md](pipeline.md).
42	
43	## Reader
44	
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
[... 400 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 460,
 "limit": 360
}
```

```
460	   by subject, session and condition, and the ranges and units of every
461	   variable used. State each check of the metadata against the data.
462	3. **One section per tested claim.** Quote the claim. The cells that show the
463	   result carry the tag `claim:<id>`.
464	   - Print the numbers the conclusion rests on; a figure alone is not enough.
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
[... 340 more lines not kept]
```

**Agent calls Bash**

```bash
ls attempts | grep vered; ls -la executed/ | grep -i vered; ls -R executed/vered* summaries 2>/dev/null| grep -i vered; cat attempts/vered-2026*; git log --stat -3 | head -60
```

**Agent calls Bash**

```bash
cat entries/vered-2026/README.md entries/vered-2026/entry.yaml; wc entries/vered-2026/*; cat transcripts/vered-2026/author-revise-1-report.md; sed -n 1,80p tools/entry.py; nproc; free -g; df -h .; ls ~
```

```
# Vered et al. (2026) from OpenNeuro ds007526

Tests the findings of [Vered et al. (2026)](https://doi.org/10.1002/mds.70348) on
[OPENNEURO:ds007526](https://doi.org/10.18112/openneuro.ds007526.v1.0.2), version 1.0.2: raw EEG of 116 patients with
Parkinson's disease and 28 controls, at rest and walking. The paper clusters the patients on spectral, aperiodic and
complexity features and compares the clusters.

| Claim | Outcome | Notebook |
|---|---|---|
| PD older than controls (`table1-pd-older`) | Reproduced | main |
| PD worse on MoCA, CTT1 and CTT2 (`table1-pd-lower-cognition`) | Partially reproduced | main |
| PD walk more slowly (`table1-pd-slower-gait`) | Blocked: data missing |  |
| PD have higher MDS-UPDRS scores (`table1-pd-higher-updrs`) | Reproduced | main |
| UMAP scores better than PCA or no reduction, for all three algorithms (`umap-best-reduction`) | Reproduced | main |
| K-Means: three clusters best, sizes 41, 40, 35 (`kmeans-three-clusters`) | Not reproduced | main |
| GMM: three clusters best, sizes 47, 36, 33 (`gmm-three-clusters`) | Partially reproduced | main |
| DBSCAN: two clusters of 83 and 26, seven noise (`dbscan-two-clusters`) | Not reproduced | main |
| K-Means has the best validity indices (`table-s5-kmeans-best-validity`) | Partially reproduced | robustness |
| K-Means most stable, then DBSCAN, then GMM (`kmeans-most-stable`) | Not reproduced | robustness |
| K-Means and GMM agree most (`model-agreement`) | Partially reproduced | robustness |
[... 219 more lines not kept]
```

```
<persisted-output>
Output too large (83KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/a297949c-d70b-4d52-b189-d77165fafafe/tool-results/byke9d3d1.txt

Preview (first 2KB):
vered-2026-01.yaml
drwxr-xr-x  3 runner runner 4096 Dec 27 10:01 vered-2026
executed/vered-2026:
reproduce_vered_2026.ipynb
robustness_vered_2026.ipynb
schema_version: 3
id: vered-2026-01
datasets:
- archive: openneuro
  id: ds007526
  version: 1.0.2
  doi: 10.18112/openneuro.ds007526.v1.0.2
  relation: primary
paper: doi:10.1002/mds.70348
date: 2026-12-26
entry: vered-2026
[... 38 more lines not kept]
```

**Agent calls Bash**

```bash
cd  ls -la executed/vered-2026 executed/vered-2026/*; cat executed/vered-2026/result.json executed/vered-2026/.clean-run.json; wc attempts/vered-2026-01.yaml; cat questions/vered-2026.yaml; lscpu | head -20
cat > $TMPDIR/dump.py <<'E'
import nbformat,sys
nb=nbformat.read(sys.argv[1],4)
for i,c in enumerate(nb.cells):
    print(f"\n=== [{i}] {c.cell_type} {c.metadata.get('tags','')}")
    print(c.source)
    for o in c.get('outputs',[]):
        if o.output_type=='stream': print('--- out\n'+o.text)
        elif 'data' in o: print('--- out\n'+o.data.get('text/plain',''))
E
python -c "import nbformat"; for n in reproduce robustness; do python $TMPDIR/dump.py executed/vered-2026/${n}_vered_2026.ipynb > $TMPDIR/$n.txt; wc $TMPDIR/$n.txt; done; echo $TMPDIR
```

```
-rw-r--r-- 1 runner runner 259756 Dec 27 09:00 executed/vered-2026/reproduce_vered_2026.ipynb
-rw-r--r-- 1 runner runner    276 Dec 27 10:01 executed/vered-2026/result.json
-rw-r--r-- 1 runner runner  82964 Dec 27 10:01 executed/vered-2026/robustness_vered_2026.ipynb

executed/vered-2026:
total 360
drwxr-xr-x 3 runner runner   4096 Dec 27 10:01 .
drwxr-xr-x 3 runner runner   4096 Dec 27 10:29 ..
-rw-r--r-- 1 runner runner    485 Dec 27 10:01 .clean-run.json
drwxr-xr-x 5 runner runner   4096 Dec 27 08:01 .venv
-rw-r--r-- 1 runner runner 259756 Dec 27 09:00 reproduce_vered_2026.ipynb
-rw-r--r-- 1 runner runner    276 Dec 27 10:01 result.json
-rw-r--r-- 1 runner runner  82964 Dec 27 10:01 robustness_vered_2026.ipynb
{
 "entry": "vered-2026",
 "python": "3.13",
 "results": [
  {
   "notebook": "reproduce_vered_2026.ipynb",
   "ok": true,
[... 55 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 38,420p attempts/vered-2026-01.yaml
```

```
- 60.82
  notes: F = 7.738, p = 0.0061 raw and 0.012 corrected; the paper gives 0.006. SD 9.40 in PD and 7.47
    in HC.
  deviations:
  - 28 controls, where the paper states 30. The paper's own feature table has the same 28.
- claim: table1-pd-lower-cognition
  outcome: partially_reproduced
  notebook: reproduce_vered_2026.ipynb
  output: claim:table1-pd-lower-cognition
  notes: MoCA 25.16 in PD and 27.44 in HC (F = 13.11, p = 0.00041); CTT2 116.8 and 84.85 s (F = 8.36,
    p = 0.0045). CTT1 and the serial-7 count are not in the dataset. Two of three tests hold, which
    the criterion calls partial; the missing one is the only reason, and nothing contradicts the claim.
    The measured values are not listed because two of the six expected ones are missing.
  deviations:
  - 28 controls, where the paper states 30. The paper's own feature table has the same 28.
  - CTT1 not tested.
  - The column ctt is taken as CTT2, because the authors' cluster assignments give the CTT2 means of
    Table S6 on it.
- claim: table1-pd-slower-gait
  outcome: blocked
[... 363 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 420,760p attempts/vered-2026-01.yaml
```

```
notebook: reproduce_vered_2026.ipynb
  output: claim:relative-power-differs
  assumed: true
  notes: Largest corrected p of the eight tests 6e-10 (clusters) and 2e-8 (with HC); eta squared 0.26
    to 0.50. The result is the same for all five random states and all of 0 to 99. The clusters were
    formed from these features, so the test is not independent of them.
  deviations:
  - Preprocessing (M1) is a Python version of the authors' MATLAB toolkit, with MNE's extended infomax
    in place of runica and mne-icalabel in place of ICLabel for MATLAB. All-electrode means agree with
    the paper's feature table (correlation over participants 0.995 or more), and 270 of 277 recordings
    have the same rejected electrodes.
  - 'Assumed: umap-learn 0.5.7. The paper gives no version and its requirements.txt lists umap 0.1.1,
    another package. The authors'' model files (Models/UMAP_*.pkl) hold the attributes of releases 0.5.5
    to 0.5.7, those of the GMM and DBSCAN models lack one that 0.5.8 added, and they were saved with
    scikit-learn 1.6.1 (January 2025), when 0.5.7 was the newest release. Only this version was run
    in the notebooks.'
  - Clusters are those of the final models with random state 42 (M4), named by reading (a) of M5; reading
    (b) gives the same names.
  - 28 controls (23 with a walking recording), where the paper states 30. The paper's own feature table
    has the same 28.
[... 321 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 760,1300p attempts/vered-2026-01.yaml
```

```
in the notebooks.'
  - 100 trials are used, a standard choice named in the criterion, as the paper gives no number.
- claim: importance-stability-similar
  outcome: partially_reproduced
  notebook: robustness_vered_2026.ipynb
  output: claim:importance-stability-similar
  measured:
  - 0.796
  - 0.807
  assumed: true
  notes: 'ARI 0.796 at rest and 0.807 walking, a difference of 0.011 (extra seeds 0.009 to 0.017). Both
    are below the tolerances (0.81 and 0.83 at least) under all five seeds. Question for the authors:
    what do the asterisks of Figure S8 compare, and by which test? In the control, with nothing permuted,
    the ARI is 0.829, so most of the change in assignments is the cost of projecting the data anew through
    UMAP.'
  deviations:
  - Preprocessing (M1) is a Python version of the authors' MATLAB toolkit, with MNE's extended infomax
    in place of runica and mne-icalabel in place of ICLabel for MATLAB. All-electrode means agree with
    the paper's feature table (correlation over participants 0.995 or more), and 270 of 277 recordings
    have the same rejected electrodes.
[... 521 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 1300,1375p attempts/vered-2026-01.yaml; sed -n 1,330p $TMPDIR/reproduce.txt | cut -c1-900
```

```
reason: Eta squared falls from 0.434 to 0.206 (LZC) and from 0.586 to 0.466 (PermEn) (Main 74).
    response: No change.
  - claim: figs7-aperiodic-complexity-global
    agrees: true
    outcome: reproduced
    reason: 6 of 6 combinations hold (Main 76).
    response: No change.
  - claim: importance-higher-sitting
    agrees: true
    outcome: partially_reproduced
    reason: 0.0509 is above 0.0439, but both are out of tolerance (Rob 15). (Problem 2) UMAP returns
      its stored embedding for the original data but re-projects any changed data. Re-projection alone
      costs silhouette. The absolute drops, and so the tolerance checks, mostly reflect the offset.
      The rest-against-walking order is unaffected.
    response: 'Outcome kept. Added the control asked for (nothing permuted, matrix shifted by 0.0001)
      for all five generator seeds, and the drops minus the control: +0.0037 at rest and -0.0033 walking.
      The method text, conclusion, summary and notes now say that the sizes mostly reflect the projection.
      A finding about the paper''s method is added.'
  - claim: importance-stability-similar
    agrees: true
[... 386 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n "^=== \[" $TMPDIR/reproduce.txt | sed -n 25,115p; awk '/^=== \[26\]/{p=1} /^=== \[44\]/{p=0} p' $TMPDIR/reproduce.txt
```

**Agent calls Bash**

```bash
cd  cat $TMPDIR/robustness.txt | cut -c1-2500
```

**Agent calls Bash**

```bash
cd  cat entries/vered-2026/subtypes.py
```

```
339:=== [24] markdown 
354:=== [25] code 
419:=== [26] code 
456:=== [27] markdown 
461:=== [28] markdown 
467:=== [29] markdown 
476:=== [30] code 
528:=== [31] markdown 
533:=== [32] code ['claim:umap-best-reduction']
550:=== [33] markdown 
553:=== [34] markdown 
558:=== [35] code ['claim:kmeans-three-clusters']
592:=== [36] markdown 
595:=== [37] markdown 
600:=== [38] code ['claim:gmm-three-clusters']
673:=== [39] markdown 
678:=== [40] markdown 
683:=== [41] code ['claim:dbscan-two-clusters']
730:=== [42] markdown 
735:=== [43] markdown 
[... 394 more lines not kept]
```

```
<persisted-output>
Output too large (36.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/a297949c-d70b-4d52-b189-d77165fafafe/tool-results/bcsxs1zl5.txt

Preview (first 2KB):
=== [0] markdown 
# Robustness of the clusters of Vered et al. (2026), from OPENNEURO:ds007526

Paper: Vered et al. (2026), Movement Disorders, doi:10.1002/mds.70348. Dataset: OPENNEURO:ds007526, version 1.0.2
(doi:10.18112/openneuro.ds007526.v1.0.2), the newest published version, with the same EEG as the 1.0.0 the paper cites.
The claims come from `claims/vered-2026.yaml`, written from the open access full text, its supplement and the linked code.

This notebook computes the features from the raw EEG again and tests the claims on validity, stability, agreement and
feature importance, which refit the final models many times. The other claims, the data checks and the summary of all
claims are in `reproduce_vered_2026.ipynb`.

| Claim | Tested here |
|---|---|
| PD older than controls (`table1-pd-older`) | in the other notebook |
| PD worse on MoCA, CTT1 and CTT2 (`table1-pd-lower-cognition`) | in the other notebook |
| PD walk more slowly (`table1-pd-slower-gait`) | blocked: data missing |
[... 12 more lines not kept]
```

```
"""Clustering, robustness, clinical tests and claim outcomes for Vered et al. 2026 (see pdeeg.py).

"M1" to "M7" are the method notes in claims/vered-2026.yaml. The functions `outcome_*` apply the
criteria of that file to one set of cluster labels, so that the same rule is used for the labels of
random state 42, of other random states, and for the assignments the authors published.
"""

from __future__ import annotations

import itertools
import warnings

import numpy as np
import pandas as pd
from scipy import stats
from scipy.optimize import linear_sum_assignment
from sklearn.cluster import DBSCAN, KMeans
from sklearn.impute import SimpleImputer
from sklearn.metrics import (adjusted_rand_score, calinski_harabasz_score, davies_bouldin_score,
                             silhouette_score)
[... 485 more lines not kept]
```

**Agent calls Bash**

```bash
awk '/^=== \[2\]/{p=1} p' $TMPDIR/robustness.txt | head -c 24000
```

```
=== [2] code ['sanity']
print("Participants:", people.group.value_counts().to_dict(), "; recordings:", log.condition.value_counts().to_dict())
print("Matrix:", X.shape, "; missing before imputation:", int(X.isna().sum().sum()))
print("All-electrode means (relative power, exponent, LZC, PermEn) over PD patients:")
print(st.participant_means(table, pdeeg.FEATURES).loc[X.index].mean().unstack().to_string())
--- out
Participants: {'PD': 116, 'HC': 28} ; recordings: {'sit': 144, 'walk': 133}
Matrix: (116, 182) ; missing before imputation: 812
All-electrode means (relative power, exponent, LZC, PermEn) over PD patients:
condition   sit  walk
theta     0.298 0.240
alpha     0.415 0.243
beta      0.229 0.364
gamma     0.057 0.153
exponent  1.244 0.667
LZC       0.407 0.454
PermEn    0.934 0.996


=== [3] markdown 
[... 303 more lines not kept]
```

**Agent calls Bash**

```bash
awk '/^=== \[2\]/{p=1} p' $TMPDIR/robustness.txt | tail -c +24001; sed -n 354,418p $TMPDIR/reproduce.txt
```

```
join(f"{k} {v:.4f}" for k, v in o.items()), "; beta first:", o.index[0] == "beta", "; theta and alpha next, in either order:", set(o.index[1:3]) == {"theta", "alpha"})
--- out
generator seed 42: beta 0.0484 > PermEn 0.0457 > theta 0.0455 > alpha 0.0454 > gamma 0.0424 > LZC 0.0405 > exponent 0.0392 ; beta first: True ; theta and alpha next, in either order: False
generator seed 1042: beta 0.0521 > theta 0.0477 > alpha 0.0466 > PermEn 0.0452 > gamma 0.0427 > LZC 0.0421 > exponent 0.0412 ; beta first: True ; theta and alpha next, in either order: True
generator seed 2042: beta 0.0584 > theta 0.0506 > alpha 0.0504 > PermEn 0.0491 > gamma 0.0468 > exponent 0.0457 > LZC 0.0456 ; beta first: True ; theta and alpha next, in either order: True
generator seed 3042: beta 0.0555 > theta 0.0482 > alpha 0.0480 > PermEn 0.0479 > gamma 0.0443 > LZC 0.0435 > exponent 0.0427 ; beta first: True ; theta and alpha next, in either order: True
generator seed 4042: beta 0.0549 > alpha 0.0484 > theta 0.0479 > PermEn 0.0473 > gamma 0.0441 > exponent 0.0441 > LZC 0.0419 ; beta first: True ; theta and alpha next, in either order: True


=== [30] markdown 
**Result: partially reproduced.** Beta comes first with all five seeds. In the main run PermEn is second by a margin far below the standard error, with theta and alpha next. With the four other seeds theta and alpha take the next two places and the claim would be reproduced, so generator seed 42 is not typical. All seven drops are within about 0.008 of the control, and that of beta is 0.0012 above it (standard error 0.0009), so the order is one among very small effects.

=== [31] markdown 
## importance-same-across-regions

> Feature importance is even across cortical regions, with no systematic regional differences (SD of the silhouette drop below 0.001).

=== [32] code ['claim:importance-same-across-regions']
regions = list(pdeeg.REGIONS)
single = [np.flatnonzero((feature == f) & (condition == c) & (region == r)) for c in st.CONDITIONS for 
[... 126 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 743,1110p $TMPDIR/reproduce.txt | cut -c1-1500
```

**Agent calls Bash**

```bash
sed -n 1630,1792p $TMPDIR/reproduce.txt; cd  git status --short | head; grep -n "umap\|numba" entries/vered-2026/requirements.in; sed -n 330,420p entries/vered-2026/pdeeg.py
```

```
=== [44] code 
labels = named["K-Means"]
tests = st.clinical_tests(clinical, labels)
tests_author = st.clinical_tests(clinical, author_labels["K-Means"])
outcome = {"random state 42": st.outcomes_kmeans(labels, means, controls, clinical, table)}
for s in STATES[1:5]:
    outcome[f"random state {s}"] = st.outcomes_kmeans(fits_named[s]["K-Means"], means, controls, clinical, table)
outcome["42, names by reading (b)"] = st.outcomes_kmeans(named_b["K-Means"], means, controls, clinical, table)
outcome["authors' assignments"] = st.outcomes_kmeans(author_labels["K-Means"], means, controls, clinical, table)
spread = pd.DataFrame([st.outcomes_kmeans(fits_named[s]["K-Means"], means, controls, clinical, table) for s in range(100)])

def show(claim):
    print("\nOutcome of the criterion for:")
    for k, o in outcome.items():
        print(f"  {k:26s} {o[claim]}")
    print(f"  random states 0 to 99     {spread[claim].value_counts().to_dict()}")
def show_tests(names):
    c = [k for k in tests if k != "family"]
    print("K-Means clusters, random state 42:"); print(tests.loc[names, c].to_string())
    print("Authors' assignments:"); print(tests_author.loc[names, c].to_string())
[... 348 more lines not kept]
```

```
<persisted-output>
Output too large (37.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/a297949c-d70b-4d52-b189-d77165fafafe/tool-results/bmtp89t47.txt

Preview (first 2KB):
## gmm-neurophysiology

> The GMM clusters show the same ordering of aperiodic exponent and LZC as the K-Means clusters, with PD-0 having the flattest spectrum and highest LZC and PD-1 the steepest spectrum and lowest LZC, in both conditions.

=== [108] code ['claim:gmm-neurophysiology']
cols = [(f, c) for c in st.CONDITIONS for f in ("exponent", "LZC", "PermEn")]
g = st.group_means(means, named["GMM"], controls); ga = st.group_means(means, author_labels["GMM"], controls)
print("random state 42:"); print(g[cols].to_string()); print("authors' assignments:"); print(ga[cols].to_string())
res = {s: st.outcome_gmm_neuro(st.group_means(means, fits_named[s]["GMM"], controls)) for s in STATES}
print("\nrandom state 42:", res[42], "; 1042 to 4042:", [res[s] for s in STATES[1:5]], "; authors' assignments:", st.outcome_gmm_neuro(ga))
print("names by reading (b):", st.outcome_gmm_neuro(st.group_means(means, named_b["GMM"], controls)), "; random states 0 to 99:", pd.Series([res[s] for s in range(100)]).value_counts().to_dict())
--- out
random state 42:
          exponent   LZC PermEn exponent   LZC PermEn
condition      sit   sit    sit     walk  walk   walk
PD-0         0.825 0.435  0.973    0.193 0.500  1.019
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1671,1792p $TMPDIR/reproduce.txt | cut -c1-1200; cd  date -u
```

```
=== [111] code ['claim:dbscan-neurophysiology']
print("random state 42:", sizes(named["DBSCAN"]), st.outcome_dbscan_neuro(means, st.by_size(raw42["DBSCAN"])))
print("random states 1042 to 4042:", [st.outcome_dbscan_neuro(means, st.by_size(fits[s]["DBSCAN"])) for s in STATES[1:5]])
print("random states 0 to 99 (outcome, differences of six in the stated direction):", pd.Series([st.outcome_dbscan_neuro(means, st.by_size(fits[s]["DBSCAN"])) for s in range(100)]).value_counts().to_dict())
for who, l in (("authors' assignments", author_labels["DBSCAN"]), ("variant: best model of the search", refit)):
    l = st.by_size(l); k = l >= 0
    print(f"\n{who}: {sizes(l)}", st.outcome_dbscan_neuro(means, l)); print(means[k].groupby(l[k]).mean()[cols].to_string())
--- out
random state 42: {'PD-0': 116} ('not_reproduced', 0)
random states 1042 to 4042: [('not_reproduced', 0), ('not_reproduced', 0), ('not_reproduced', 0), ('not_reproduced', 0)]
random states 0 to 99 (outcome, differences of six in the stated direction): {('not_reproduced', 0): 100}

authors' assignments: {'noise': 7, 'PD-0': 83, 'PD-1': 26} ('reproduced', 6)
          exponent   LZC PermEn exponent   LZC PermEn
condition      sit   sit    sit     walk  walk   walk
0            1.070 0.424  0.945    0.503 0.474  1.003
1            1.690 0.358  0.914    1.131 0.397  0.980

variant: best model of the search: {'noise': 13, 'PD-0': 43, 'PD-1': 40, 'PD-2': 20} ('not_reproduced', 0)
          exponent   LZC PermEn exponent   LZC PermEn
[... 103 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat entries/vered-2026/requirements.in; sed -n 1,80p entries/vered-2026/pdeeg.py; grep -n "^def \|environ\|thread\|cache\|Pool" entries/vered-2026/pdeeg.py; ls executed/vered-2026/.venv/lib/python3.13/site-packages | head -80; cat transcripts/vered-2026/author-revise-1-report.md | wc -l; grep -rn "max-minutes\|def cmd_run\|timeout" tools/entry.py | head -20
```

```
antropy==0.1.6
fooof==1.1.1
matplotlib==3.9.2
mne==1.10.2
mne-icalabel==0.10.0
numba
numpy==2.2.5
onnxruntime
pandas==2.2.3
scikit-learn==1.6.1
scipy==1.14.1
statsmodels
threadpoolctl
umap-learn==0.5.7
"""Loading, preprocessing, features, clustering and tests for OPENNEURO:ds007526 (Vered et al. 2026).

Vered et al. (2026), Movement Disorders, doi:10.1002/mds.70348. The dataset holds raw 250 Hz EEG
(64 channels and the reference VREF) of 116 PD patients and 28 controls, seated and walking. Files
are streamed from the pinned snapshot into memory; nothing is written to disk.

[... 196 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 73,110p entries/vered-2026/pdeeg.py; sed -n 335,393p entries/vered-2026/pdeeg.py; grep -n -i "umap\|0\.5\.\|0\.6" transcripts/vered-2026/verifier-1-report.md; sed -n 633,735p tools/entry.py
```

```
def fetch(url, tries=4):
    for i in range(tries):
        try:
            return urllib.request.urlopen(url, timeout=180).read()
        except Exception:
            if i == tries - 1:
                raise


def list_files(tag=TAG):
    """Files of a snapshot: {path: {size, id, urls}}; urls[0] is pinned to the snapshot."""
    query = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) '
             '{ filename size annexed directory id urls } } }' % (DATASET, tag))
    req = urllib.request.Request("https://openneuro.org/crn/graphql", json.dumps({"query": query}).encode(),
                                 {"Content-Type": "application/json"})
    files = json.load(urllib.request.urlopen(req, timeout=180))["data"]["snapshot"]["files"]
    return {f["filename"]: f for f in files if not f["directory"]}


def read_text(files, name):
[... 189 more lines not kept]
```

**Agent calls Bash**

```bash
cd  mkdir -p $TMPDIR/w; cat > $TMPDIR/w/exp.py <<'E'
import os,sys,time
sys.path.insert(0,"entries/vered-2026")
import pdeeg, subtypes as st, numpy as np, zlib, hashlib
from threadpoolctl import threadpool_info
def main():
    t=time.time()
    print([ (d.get('architecture'),d['prefix']) for d in threadpool_info()], os.environ.get("NUMBA_CPU_NAME"))
    pub=pdeeg.published_features()
    X=st.feature_matrix(pub).values
    print("prep sha", hashlib.sha1((st.prepare(X).round(6)+0.0).tobytes()).hexdigest()[:12], "raw", hashlib.sha1(st.prepare(X).tobytes()).hexdigest()[:12])
    plan=st.search_plan(np.random.default_rng(zlib.crc32(b"vered-2026/umap-best-reduction")))
    for sp,s in ((st.KM_SPACE,42),(st.DB_SPACE,42),((21,5),7),((8,18),42),((3,10),7)):
        e=st.umap_model(sp,s).fit_transform(st.prepare(X)); print(sp,s,hashlib.sha1(e.tobytes()).hexdigest()[:10], e[0,:3])
    pair={("GMM","UMAP",2):[dict(space=(3,5),covariance_type='diag',reg_covar=3.79269e-05,init_params='k-means++')],("GMM","UMAP",3):[dict(space=(21,5),covariance_type='diag',reg_covar=3.79269e-05,init_params='kmeans')],("DBSCAN","UMAP",0):[dict(space=(8,18),ms=20,eps=.93)]}
    ex=pdeeg.pool()
    states=np.random.default_rng(1).integers(0,2**31-1,len(X))
    r=list(ex.map(st._tune_job,[(X,i,pair,int(states[i]),None) for i in range(len(X))]))
    for k in pair: v=np.array([q[0][k][0] for q in r]); print(k, np.nanmean(v), np.nanmedian(v), np.isnan(v).sum(), v[:4])
    print(time.time()-t)
if __name__=="__main__": main()
E
PY=executed/vered-2026/.venv/bin/python; $PY $TMPDIR/w/exp.py; $PY $TMPDIR/w/exp.py | head -8;  OPENBLAS_CORETYPE=Haswell $PY $TMPDIR/w/exp.py; NUMBA_CPU_NAME=haswell NUMBA_CPU_FEATURES="" $PY $TMPDIR/w/exp.py
```

```
[('Cooperlake', 'libscipy_openblas'), ('SkylakeX', 'libscipy_openblas'), (None, 'libgomp')] None
prep sha 8cbd6f47d151 raw 6420be440f4e
(3, 5) 42 b3dfaa4912 [8.1230345 3.7855525 4.867376 ]
(6, 18) 42 d083a052af [ 2.309516  -2.2576637  4.3656077]
(21, 5) 7 83383dd0aa [7.3616524 7.5621243 1.6167817]
(8, 18) 42 ee5651e68d [11.024439   7.435598   2.0731227]
(3, 10) 7 6f7120ac2f [ 0.48337063 -0.8524656  -6.561362  ]
('GMM', 'UMAP', 2) -4.77096742505424 -4.62115901007833 0 [-4.70594513 -3.44868352 -5.38353361 -4.09437161]
('GMM', 'UMAP', 3) -5.0102833433529685 -4.521935349042463 0 [ 0.60238715  7.0272441  -9.95388576 -9.71996197]
('DBSCAN', 'UMAP', 0) 0.33004831702544773 0.48637573421001434 0 [0.42234308 0.4129476  0.35907602 0.36363518]
52.589109659194946
[('Cooperlake', 'libscipy_openblas'), (None, 'libgomp'), ('SkylakeX', 'libscipy_openblas')] None
prep sha 8cbd6f47d151 raw 6420be440f4e
(3, 5) 42 b3dfaa4912 [8.1230345 3.7855525 4.867376 ]
(6, 18) 42 d083a052af [ 2.309516  -2.2576637  4.3656077]
(21, 5) 7 83383dd0aa [7.3616524 7.5621243 1.6167817]
(8, 18) 42 ee5651e68d [11.024439   7.435598   2.0731227]
(3, 10) 7 6f7120ac2f [ 0.48337063 -0.8524656  -6.561362  ]
('GMM', 'UMAP', 2) -4.77096742505424 -4.62115901007833 0 [-4.70594513 -3.44868352 -5.38353361 -4.09437161]
[('Haswell', 'libscipy_openblas'), (None, 'libgomp'), ('Haswell', 'libscipy_openblas')] None
[... 21 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 111,332p entries/vered-2026/pdeeg.py
```

```
def _fir(x, b):
    """Zero-phase FIR with both ends padded by their end value (firfilt.m)."""
    g = (len(b) - 1) // 2
    padded = np.concatenate([np.repeat(x[:, :1], g, 1), x, np.repeat(x[:, -1:], g, 1)], 1)
    return scipy.signal.oaconvolve(padded, b[None, :], mode="valid", axes=1)


def _lowpass_kernel(order, cutoff):
    n = np.arange(order + 1) - order / 2
    k = 2 * cutoff / FS * np.sinc(2 * cutoff / FS * n) * np.hamming(order + 1)
    return k / k.sum()


def _invert(k):
    k = -k
    k[len(k) // 2] += 1
    return k


def bandpass(x):
[... 202 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/w/prof.py <<'E'
import sys,time,cProfile,pstats
sys.path.insert(0,"entries/vered-2026")
import pdeeg
files=pdeeg.list_files(); people=pdeeg.read_tsv(files,"participants.tsv")
u=[files[f"{p}/eeg/{p}_task-rest_eeg.set"] for p in people.participant_id[60:62]]
t=time.time(); pdeeg.fetch(u[0]["urls"][0]); print("fetch",time.time()-t,u[0]["size"]/1e6,"MB")
job=lambda f:{"subject":"x","condition":"sit","url":f["urls"][0],"size":f["size"]}
pdeeg.process(job(u[0]))
pr=cProfile.Profile(); t=time.time(); pr.enable(); pdeeg.process(job(u[1])); pr.disable(); print("process",time.time()-t)
pstats.Stats(pr).sort_stats("cumulative").print_stats(45)
E
executed/vered-2026/.venv/bin/python $TMPDIR/w/prof.py 2>/dev/null | cut -c1-150
```

```
fetch 0.48647499084472656 15.902168 MB
process 19.059206247329712
         6255948 function calls (6243815 primitive calls) in 33.142 seconds

   Ordered by: cumulative time
   List reduced from 1336 to 45 due to restriction <45>

   ncalls  tottime  percall  cumtime  percall filename:lineno(function)
        1   14.430   14.430   16.464   16.464 executed/vered-2026/.venv/lib/python3.13/site-packages
        1    0.000    0.000   11.461   11.461 <decorator-gen-303>:1(fit)
        1    0.000    0.000   11.461   11.461 executed/vered-2026/.venv/lib/python3.13/site-packages
        1    0.001    0.001   11.399   11.399 executed/vered-2026/.venv/lib/python3.13/site-packages
        1    0.000    0.000   11.393   11.393 executed/vered-2026/.venv/lib/python3.13/site-packages
        1    0.000    0.000   11.135   11.135 <decorator-gen-301>:1(infomax)
        1    8.399    8.399   11.135   11.135 executed/vered-2026/.venv/lib/python3.13/site-packages
        1    0.001    0.001    2.602    2.602 executed/vered-2026/.venv/lib/python3.13/site-packages
        1    0.000    0.000    2.575    2.575 executed/vered-2026/.venv/lib/python3.13/site-packages
        1    0.001    0.001    2.524    2.524 entries/vered-2026/pdeeg.py:282(features)
        1    0.003    0.003    2.145    2.145 executed/vered-2026/.venv/lib/python3.13/site-packages
        1    0.000    0.000    2.123    2.123 executed/vered-2026/.venv/lib/python3.13/site-packages
[... 33 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -i 's/pstats.Stats(pr).sort_stats("cumulative").print_stats(45)/pstats.Stats(pr).strip_dirs().sort_stats("tottime").print_stats(14)/; s/^pdeeg.process(job(u\[0\]))/pdeeg.features(__import__("numpy").random.randn(2,5000))/' $TMPDIR/w/prof.py
executed/vered-2026/.venv/bin/python $TMPDIR/w/prof.py 2>/dev/null | cut -c1-150
SP=executed/vered-2026/.venv/lib/python3.13/site-packages; ls $SP/mne_icalabel/iclabel; sed -n '/^def infomax/,/^def /p' $SP/mne/preprocessing/infomax_.py | sed -n 95,340p
```

```
fetch 0.4706401824951172 15.902168 MB
process 18.743977546691895
         6616821 function calls (6596462 primitive calls) in 32.537 seconds

   Ordered by: internal time
   List reduced from 2898 to 14 due to restriction <14>

   ncalls  tottime  percall  cumtime  percall filename:lineno(function)
        1   14.021   14.021   16.205   16.205 onnxruntime_inference_collection.py:383(run)
        1    8.048    8.048   10.666   10.666 infomax_.py:14(infomax)
   139561    0.979    0.000    0.979    0.000 {method 'reduce' of 'numpy.ufunc' objects}
      854    0.840    0.001    1.253    0.001 _stats_py.py:1037(_moment)
    36494    0.769    0.000    0.844    0.000 funcs.py:17(gaussian_function)
      179    0.751    0.004    0.751    0.004 {method 'partition' of 'numpy.ndarray' objects}
       63    0.571    0.009    1.972    0.031 _utils.py:87(_gdatav4)
    64514    0.430    0.000    0.730    0.000 numeric.py:2337(isclose)
     1091    0.427    0.000    0.427    0.000 {method 'read' of '_ssl._SSLSocket' objects}
     2357    0.331    0.000    0.378    0.000 _decomp_svd.py:13(svd)
      319    0.240    0.001    0.240    0.001 {method 'argsort' of 'numpy.ndarray' objects}
   129024    0.232    0.000    0.519    0.000 _shape_base_impl.py:511(expand_dims)
[... 238 more lines not kept]
```

**Agent calls Bash**

```bash
cd  SP=executed/vered-2026/.venv/lib/python3.13/site-packages; ls $SP/mne_icalabel/iclabel/network; cat $SP/mne_icalabel/iclabel/network/onnx.py | tail -60
cat > $TMPDIR/w/par.py <<'E'
import sys,time,os
sys.path.insert(0,"entries/vered-2026"); sys.path.insert(0,os.path.dirname(__file__))
import pdeeg, hashlib, numpy as np
MODE=sys.argv[1]
def job(a):
    j,mode=a
    if mode!="base":
        import onnxruntime as ort
        if not hasattr(ort,"_o"):
            ort._o=ort.InferenceSession
            def mk(*p,**k):
                o=ort.SessionOptions(); o.intra_op_num_threads=1; o.inter_op_num_threads=1
                return ort._o(*p,sess_options=o,**k)
            ort.InferenceSession=mk
            import mne_icalabel.iclabel.network.onnx as m
            if hasattr(m,"ort"): m.ort.InferenceSession=mk
    return pdeeg.process(j)
if __name__=="__main__":
    files=pdeeg.list_files(); people=pdeeg.read_tsv(files,"participants.tsv")
    u=[files[f"{p}/eeg/{p}_task-rest_eeg.set"] for p in people.participant_id[60:68]]
    ex=pdeeg.pool(4); t=time.time()
    r=list(ex.map(job,[({"subject":"x","condition":"sit","url":f["urls"][0],"size":f["size"]},MODE) for f in u]))
    print(MODE,"wall",round(time.time()-t,1)); print([hashlib.sha1(a.drop(columns=["electrode","condition"]+[c for c in a if a[c].dtype==object and c not in("electrode","condition")]).values.astype(float).tobytes()).hexdigest()[:8] for a,_ in r],[l["removed"] for _,l in r])
E
PY=executed/vered-2026/.venv/bin/python; for m in base one; do $PY $TMPDIR/w/par.py $m 2>&1 | tail -4; done
```

```
__init__.py
__pycache__
assets
onnx.py
torch.py
utils.py
from __future__ import annotations

from importlib.resources import files
from typing import TYPE_CHECKING

import numpy as np
import onnxruntime as ort

from .utils import _format_input

if TYPE_CHECKING:
    from numpy.typing import ArrayLike, NDArray


[... 29 more lines not kept]
```

**Agent**

Extraction is limited by the CPU, and threading changes don't help: the features came out bit-identical and no faster. So I'm profiling the model fits, where work may be repeated.

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/w/prof2.py <<'E'
import sys,time,cProfile,pstats,zlib
sys.path.insert(0,"entries/vered-2026")
import pdeeg, subtypes as st, numpy as np
X=st.feature_matrix(pdeeg.published_features()).values
plan=st.search_plan(np.random.default_rng(zlib.crc32(b"vered-2026/umap-best-reduction")))
which=sys.argv[1]
st.umap_model((3,5),1).fit(st.prepare(X)).transform(st.prepare(X)[:3]+.1)
if which=="tune":
    for key in plan:
        t=time.time(); st._tune_job((X,3,plan,77,[key])); print(key, round(time.time()-t,2))
    f=lambda: st._tune_job((X,3,plan,77,[("GMM","UMAP",3),("DBSCAN","UMAP",0)]))
elif which=="robust": f=lambda: st._robust_job((X,3,[[i,i+500] for i in range(12)],2))
else:
    g=[np.arange(k,k+1) for k in range(60)]
    f=lambda: st._importance_job((X,5,g,[42,1]))
t=time.time(); pr=cProfile.Profile(); pr.enable(); f(); pr.disable(); print(which,time.time()-t)
pstats.Stats(pr).strip_dirs().sort_stats("tottime").print_stats(16)
E
PY=executed/vered-2026/.venv/bin/python; for m in tune robust imp; do $PY $TMPDIR/w/prof2.py $m > $TMPDIR/w/$m.out 2>&1 & done; wait; cut -c1-130 $TMPDIR/w/{tune,robust,imp}.out
```

```
('K-Means', 'vanilla', 2) 0.02
('K-Means', 'PCA', 2) 0.02
('K-Means', 'UMAP', 2) 8.91
('GMM', 'vanilla', 2) 1.23
('GMM', 'PCA', 2) 0.46
('GMM', 'UMAP', 2) 10.06
('K-Means', 'vanilla', 3) 0.0
('K-Means', 'PCA', 3) 0.02
('K-Means', 'UMAP', 3) 8.88
('GMM', 'vanilla', 3) 1.64
('GMM', 'PCA', 3) 0.62
('GMM', 'UMAP', 3) 8.99
('DBSCAN', 'vanilla', 0) 0.08
('DBSCAN', 'PCA', 0) 0.08
('DBSCAN', "PCA (code's grid)", 0) 0.08
('DBSCAN', 'UMAP', 0) 17.48
('DBSCAN', 'vanilla (cosine)', 0) 0.11
('DBSCAN', 'UMAP (cosine)', 0) 16.92
tune 27.7529776096344
         4543826 function calls (4536524 primitive calls) in 27.755 seconds
[... 71 more lines not kept]
```

**Agent calls Bash**

```bash
cd  SP=executed/vered-2026/.venv/lib/python3.13/site-packages; cat $SP/mne_icalabel/iclabel/network/utils.py | tail -50; cat $SP/mne_icalabel/iclabel/label_components.py | tail -45; sed -n '/def transform/,/def inverse_transform/p' $SP/umap/umap_.py | grep -n "pairwise\|_small_data\|dmat" ; sed -n 1991,2060p $SP/sklearn/metrics/pairwise.py
cat > $TMPDIR/w/onnx.py <<'E'
import time,numpy as np,onnxruntime as ort
from importlib.resources import files
f=files("mne_icalabel.iclabel.network")/"assets"/"ICLabelNet.onnx"
from mne_icalabel.iclabel.network.utils import _format_input
from mne_icalabel.iclabel.network.onnx import _format_input_for_onnx
n=60; r=np.random.default_rng(0)
a=_format_input_for_onnx(*_format_input(r.normal(size=(32,32,1,n)).clip(-1,1),r.normal(size=(1,100,1,n)).clip(-1,1),r.normal(size=(1,100,1,n)).clip(-1,1)))
print([x.shape for x in a])
so=ort.SessionOptions(); so.intra_op_num_threads=1
s=ort.InferenceSession(f,sess_options=so); names=("topo","psds","autocorr")
t=time.time(); full=s.run(None,dict(zip(names,a)))[0]; print("full",time.time()-t,full.shape)
for order in ("stride","block"):
  for k in (1,2,5):
    t=time.time(); out=[]
    for c in range(0,n,k):
        cc=np.arange(c,min(c+k,n))
        idx=np.concatenate([cc+n*j for j in range(4)]) if order=="stride" else (cc[:,None]*4+np.arange(4)).ravel()
        out.append(s.run(None,{m:x[idx] for m,x in zip(names,a)})[0])
    o=np.concatenate(out); print(order,k,round(time.time()-t,2),np.array_equal(o,full),np.abs(o-full).max())
E
executed/vered-2026/.venv/bin/python $TMPDIR/w/onnx.py
```

```
from __future__ import annotations

from typing import TYPE_CHECKING

import numpy as np

if TYPE_CHECKING:
    from numpy.typing import ArrayLike, NDArray


def _format_input(
    topo: ArrayLike, psd: ArrayLike, autocorr: ArrayLike
) -> tuple[NDArray, NDArray, NDArray]:
    """Replicate the input formatting in EEGLAB -ICLabel.

    .. code-block:: matlab

       images = cat(4, images, -images, images(:, end:-1:1, :, :), ...
                    -images(:, end:-1:1, :, :));
       psds = repmat(psds, [1 1 1 4]);
[... 144 more lines not kept]
```

**Agent**

ICLabel's network takes 0.35 s on random input but about 8 to 14 s on real recordings. That pattern suggests denormal numbers, so I'm testing on real features.

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/w/onnx2.py <<'E'
import sys,time; sys.path.insert(0,"entries/vered-2026")
import pdeeg, numpy as np, onnxruntime as ort
import mne_icalabel.iclabel.network.onnx as m
real=ort.InferenceSession; keep={}
class Rec:
    def __init__(s,f): s.f=f
    def run(s,o,d):
        for th in (1,4):
          for den in ("0","1"):
            so=ort.SessionOptions(); so.intra_op_num_threads=th; so.add_session_config_entry("session.set_denormal_as_zero",den)
            q=real(s.f,sess_options=so); t=time.time(); r=q.run(o,d); print("threads",th,"denormal_as_zero",den,round(time.time()-t,2)); keep[th,den]=r[0]
        print("equal bits thr", np.array_equal(keep[1,"0"],keep[4,"0"]), "max diff den", np.abs(keep[1,"0"]-keep[1,"1"]).max(), "tiny inputs", {k:int(((np.abs(v)<1.2e-38)&(v!=0)).sum()) for k,v in d.items()}, {k:float(np.isnan(v).sum()) for k,v in d.items()})
        return [keep[4,"0"]]
m.ort.InferenceSession=Rec
files=pdeeg.list_files(); people=pdeeg.read_tsv(files,"participants.tsv")
for p in people.participant_id[60:62]:
    f=files[f"{p}/eeg/{p}_task-rest_eeg.set"]; pdeeg.process({"subject":"x","condition":"sit","url":f["urls"][0],"size":f["size"]})
E
executed/vered-2026/.venv/bin/python $TMPDIR/w/onnx2.py 2>/dev/null
```

```
threads 1 denormal_as_zero 0 0.35
threads 1 denormal_as_zero 1 0.35
threads 4 denormal_as_zero 0 0.19
threads 4 denormal_as_zero 1 0.19
equal bits thr True max diff den 0.0 tiny inputs {'topo': 0, 'psds': 0, 'autocorr': 0} {'topo': 0.0, 'psds': 0.0, 'autocorr': 0.0}
threads 1 denormal_as_zero 0 0.37
threads 1 denormal_as_zero 1 0.37
threads 4 denormal_as_zero 0 0.16
threads 4 denormal_as_zero 1 0.16
equal bits thr True max diff den 0.0 tiny inputs {'topo': 0, 'psds': 0, 'autocorr': 0} {'topo': 0.0, 'psds': 0.0, 'autocorr': 0.0}
```

**Agent calls Bash**

```bash
cd  SP=executed/vered-2026/.venv/lib/python3.13/site-packages; grep -n "pairwise_distances" -B3 -A6 $SP/umap/umap_.py | sed -n 1,140p; grep -n "^def euclidean" -B2 -A14 $SP/umap/distances.py
cat > $TMPDIR/w/pw.py <<'E'
import sys,time; sys.path.insert(0,"entries/vered-2026")
import pdeeg, subtypes as st, numpy as np, numba, umap.umap_ as u
X=st.feature_matrix(pdeeg.published_features()).values
orig=u.pairwise_distances
@numba.njit
def loop(f,a,b):
    out=np.empty((len(a),len(b)))
    for i in range(len(a)):
        for j in range(len(b)): out[i,j]=f(a[i],b[j])
    return out
stat={"n":0,"neq":0}
def fast(A,B=None,metric="euclidean",**k):
    r=orig(A,B,metric=metric,**k)
    if callable(metric) and not k:
        A2=np.ascontiguousarray(A); f=loop(metric,A2,A2 if B is None else np.ascontiguousarray(B)); stat["n"]+=1; stat["neq"]+=not np.array_equal(f,r)
        if stat["n"]<3: print(A.dtype,A.shape,metric,np.abs(f-r).max())
    return r
def quick(A,B=None,metric="euclidean",**k):
    if callable(metric) and not k:
        A2=np.ascontiguousarray(A); return loop(metric,A2,A2 if B is None else np.ascontiguousarray(B))
    return orig(A,B,metric=metric,**k)
g=[np.arange(k,k+1) for k in range(60)]
st._importance_job((X,5,g[:1],[42,1]))
t=time.time(); a=st._importance_job((X,5,g,[42,1])); t1=time.time()-t
u.pairwise_distances=fast; st._importance_job((X,5,g,[42,1])); print(stat)
u.pairwise_distances=quick; t=time.time(); b=st._importance_job((X,5,g,[42,1])); print("before",round(t1,2),"after",round(time.time()-t,2),"identical",a==b)
r=st._robust_job((X,3,[[i,i+500] for i in range(6)],2)); u.pairwise_distances=orig; print("robust identical", r==st._robust_job((X,3,[[i,i+500] for i in range(6)],2)))
E
executed/vered-2026/.venv/bin/python $TMPDIR/w/pw.py 2>&1 | grep -v Warn
```

```
11-from sklearn.base import BaseEstimator
12-from sklearn.utils import check_random_state, check_array
13-from sklearn.utils.validation import check_is_fitted
14:from sklearn.metrics import pairwise_distances
15-from sklearn.preprocessing import normalize
16-from sklearn.neighbors import KDTree
17-from sklearn.decomposition import PCA, TruncatedSVD
18-
19-try:
20-    import joblib
--
2550-        elif X[index].shape[0] < 4096 and not self.force_approximation_algorithm:
2551-            self._small_data = True
2552-            try:
2553:                # sklearn pairwise_distances fails for callable metric on sparse data
2554-                _m = self.metric if self._sparse_data else self._input_distance_func
2555:                dmat = pairwise_distances(X[index], metric=_m, **self._metric_kwds)
2556-            except (ValueError, TypeError) as e:
2557-                # metric is numba.jit'd or not supported by sklearn,
2558-                # fallback to pairwise special
[... 75 more lines not kept]
```

**Agent calls Bash**

```bash
cd  date -u
cat > $TMPDIR/w/ver.py <<'E'
import sys; sys.path.insert(0,"entries/vered-2026"); import pdeeg,re
now=pdeeg.list_files()
for t in ("1.0.0","1.0.1"):
    o=pdeeg.list_files(t)
    same=[f for f in now if f in o and o[f]["id"]==now[f]["id"]]
    print(t,len(o),"eeg.set same",sum(f.endswith("_eeg.set") for f in same),"of",sum(f.endswith("_eeg.set") for f in now),"participants",("participants.tsv" in same),("participants.json" in same),("README.md" in same),"channels",sum(f.endswith("_channels.tsv") for f in same),"not in or differing:",[f for f in now if f not in same][:12], "gone",[f for f in o if f not in now][:5])
    if "README.md" in o: print([l for l in pdeeg.read_text(o,"README.md").splitlines() if re.search("Hoehn|H&Y|contro|HC",l)])
print([l for l in pdeeg.read_text(now,"README.md").splitlines() if re.search("Hoehn|H&Y|ontrols",l)])
E
cat > $TMPDIR/w/pw2.py <<'E'
import sys,time; sys.path.insert(0,"entries/vered-2026")
import pdeeg, subtypes as st, numpy as np, numba, umap.umap_ as u, zlib
X=st.feature_matrix(pdeeg.published_features()).values
orig=u.pairwise_distances
@numba.njit
def loop(f,a,b):
    out=np.empty((len(a),len(b)))
    for i in range(len(a)):
        for j in range(len(b)): out[i,j]=f(a[i],b[j])
    return out
stat=[0,0]
def chk(A,B=None,metric="euclidean",**k):
    r=orig(A,B,metric=metric,**k); f=loop(metric,A,A if B is None else B); stat[0]+=1; stat[1]+=not np.array_equal(f,r); return r
def quick(A,B=None,metric="euclidean",**k): return loop(metric,A,A if B is None else B)
g=[np.arange(k,k+1) for k in range(182)]
u.pairwise_distances=chk
for s in (1,2): st._importance_job((X,5+s,g,[42,s]))
st._robust_job((X,3,[[i,i+500] for i in range(10)],2))
plan=st.search_plan(np.random.default_rng(1)); st._tune_job((X,9,plan,77,[("GMM","UMAP",3),("DBSCAN","UMAP",0)]))
print("calls, differing:",stat)
E
PY=executed/vered-2026/.venv/bin/python; ($PY $TMPDIR/w/ver.py 2>&1 | cut -c1-1500) & ($PY $TMPDIR/w/pw2.py 2>&1 | grep -v Warn) & wait; date -u; grep -n "Hoehn" paper/*.txt | cut -c1-300 | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  sed -i 's/60:68/60:76/; s/pdeeg.pool(4)/pdeeg.pool(int(sys.argv[2]))/' $TMPDIR/w/par.py
for n in 4 6; do echo workers $n; executed/vered-2026/.venv/bin/python $TMPDIR/w/par.py base $n 2>&1 | grep -A1 wall | cut -c1-120; done
```

**Agent calls Bash**

```bash
cd  for n in reproduce robustness; do python - $n <<'E'
import nbformat,sys
nb=nbformat.read(f"entries/vered-2026/{sys.argv[1]}_vered_2026.ipynb",4); ex=nbformat.read(f"executed/vered-2026/{sys.argv[1]}_vered_2026.ipynb",4)
print(sys.argv[1], len(nb.cells), [i for i,(a,b) in enumerate(zip(nb.cells,ex.cells)) if a.source!=b.source])
E
done; sed -n 700,735p tools/entry.py | head -5; grep -n "seed_sensitive" -r schemas/*.json docs/*.md | head; python tools/entry.py check entries/vered-2026 | tail -5; grep -n "verifications" -A60 schemas/attempt*.json | head -120; cat .github/workflows/attempt.yml | grep -n "entry.py"
```

```
workers 4
base wall 121.0
['a13b4dae', '043d0116', '10258218', 'fc332515', '0d0458d9', 'c5827031', '41fde4a6', '570173a1', '6e8432f7', '6440443a',
workers 6
base wall 124.8
['a13b4dae', '043d0116', '10258218', 'fc332515', '0d0458d9', 'c5827031', '41fde4a6', '570173a1', '6e8432f7', '6440443a',
```

```
reproduce 115 []
robustness 35 []
        kept.append(cell)
    nb.cells = kept
    return nb


schemas/attempt.schema.json:313:          "seed_sensitive": {
docs/protocol.md:422:  set `seed_sensitive: true` on the outcome (step 5).
docs/protocol.md:544:- **`seed_sensitive`**: `true` on an outcome that is not the same under all
0 error(s)
400:    "verifications": {
401-      "type": "array",
402-      "items": {
403-        "type": "object",
404-        "additionalProperties": false,
405-        "required": [
406-          "date",
407-          "kind",
408-          "by",
[... 52 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/w/edit.py <<'E'
import nbformat
from nbformat.v4 import new_code_cell, new_markdown_cell
P="entries/vered-2026/reproduce_vered_2026.ipynb"
nb=nbformat.read(P,4); C=nb.cells
def rep(i,a,b,n=1):
    assert C[i].source.count(a)==n,(i,a,C[i].source.count(a)); C[i].source=C[i].source.replace(a,b)
C[8].source+='\nprint("Hoehn and Yahr limit in the README (the paper gives 2 or less):", [l.strip("- ") for l in pdeeg.read_text(files, "README.md").splitlines() if "Yahr" in l])'
rep(38,'print("The two best candidates fitted again on all 116 subsamples with other random states:")\n','print("The two best candidates fitted again on all 116 subsamples with other random states:")\nby_mean = by_median = 0\n')
rep(38,'\nprint(minutes())','''
    by_mean += np.nanmean(v[3]) > np.nanmean(v[2]); by_median += np.nanmedian(v[3]) > np.nanmedian(v[2])
print(f"Refits in which 3 components are higher: by the mean {by_mean} of 4, by the median {by_median} of 4")
print("Searches in which 3 components are higher: main search", bool(np.subtract(*k_scores(tuned, "GMM")) < 0), "; repeated searches", sum(bool(np.subtract(*k_scores(t, "GMM")) < 0) for t in tuned_extra.values()), "of 4")
print(minutes())''')
C[33].source='''**Result: reproduced.** For each algorithm the best pipeline with UMAP has a higher mean score than the best with PCA and the best without reduction. For DBSCAN this holds only because no candidate on PCA or on the unreduced matrix gave a valid solution in the Euclidean search (score -1). With the cosine distance, DBSCAN without reduction scores 0.443, which is above UMAP in the main search. The scores are computed in the reduced space, so they are not on one scale across reductions. The best scores of GMM and DBSCAN on UMAP depend on the processor (see the check above); their distance from PCA and from no reduction is much larger than that.'''
C[39].source='''**Result: partially reproduced.** In the main search the best model with three components has a higher mean log-likelihood than the best with two. The final model gives 31, 40 and 45 patients, outside the tolerances, and so do the four other random states. One of the two parts holds.

The part that holds is not firm. It rests on this one search. When patients are resampled, three components win in most resamples but not in all. In the repeated searches with other seeds, on every eighth patient, two components win in some. When the two best candidates of the main search are fitted again on all 116 subsamples with four other random states, three components do not win reliably. The last lines of the output count the wins, by the mean, which is the criterion's measure, and by the median. These numbers also move with the processor for the same seeds (see the check under "Tuning of the nine pipelines"), so they are given in the output and not repeated here. The whole search was not repeated on all patients with the other seeds, as it would take the notebook over its time limit.'''
rep(42,'What made their embedding wider, the version of UMAP or the machine, cannot be told from here.','''What made their embedding wider, the version of UMAP or the machine, cannot be told from here.

The version matters for how this failure is read. While preparing (not run in this notebook, as one environment holds one version), UMAP 0.6.1 on the authors' feature table gave two DBSCAN clusters like the paper's, and 0.5.5 and 0.5.6 did not. The authors' model files lack attributes that 0.6.1 has, so 0.5.7 is kept as the assumption. The failure may therefore belong to the assumed version and not to the paper.''')
rep(114,"in it: the authors' stored embedding gives two clusters, and every embedding fitted here gives one.","""in it: the authors' stored embedding gives two clusters, and every fit to all patients with the final settings gives one.
  While preparing (not run here), UMAP 0.6.1 gave clusters like the paper's, but the authors' model files do not fit that version. The
  DBSCAN failures may belong to the assumed version and not to the paper.""")
rep(114,"- The choice of three GMM components rests on one search and changes with the seed and the patients.","""- The choice of three GMM components rests on one search. It changes with the seed and the patients, and when the two chosen
  candidates are fitted again with other random states, three components do not win reliably.
- The searches do not give the same scores on every processor, even with the same seeds. UMAP and the linear algebra run code
  compiled for the processor, and small differences in rounding grow into other embeddings. This concerns the GMM and DBSCAN scores in particular.""")
rep(114,"(`fig2b-walking-absolute-same`) | Reproduced |","(`fig2b-walking-absolute-same`) | Reproduced, not robust (see below) |")
rep(114,"(`gmm-three-clusters`) | Partially reproduced |","(`gmm-three-clusters`) | Partially reproduced, not firm (see below) |")
proc=new_code_cell('''# Same seeds, another processor. UMAP (numba) and OpenBLAS run code made for the processor they find. The best candidates of the
# main search are scored again on all 116 subsamples, with the same random states: once as before, once with code for a Haswell processor.
import os, llvmlite.binding
from threadpoolctl import threadpool_info
print("Processor of this run, as numba names it:", llvmlite.binding.get_host_cpu_name(), "; OpenBLAS kernels:", sorted({d["architecture"] for d in threadpool_info() if d.get("architecture")}))
rng = np.random.default_rng(seed_of("umap-best-reduction"))
plan = st.search_plan(rng); states = rng.integers(0, 2**31 - 1, len(X))      # as in tune()
keys = [("K-Means", "UMAP", 2), ("K-Means", "UMAP", 3), ("GMM", "UMAP", 2), ("GMM", "UMAP", 3), ("DBSCAN", "UMAP", 0)]
first = {k: int(np.nanargmax(SCORES[0][k].mean(0))) for k in keys}
jobs = [(X.values, i, {k: [plan[k][first[k]]] for k in keys}, int(states[i]), None) for i in range(len(X))]
again = list(ex.map(st._tune_job, jobs))
haswell = {"NUMBA_CPU_NAME": "haswell", "NUMBA_CPU_FEATURES": "", "OPENBLAS_CORETYPE": "Haswell"}
before = {k: os.environ.get(k) for k in haswell}
os.environ.update(haswell)
with pdeeg.pool() as other:                        # new workers, which read these settings as they start
    moved = list(other.map(st._tune_job, jobs))
for k, v in before.items():
    os.environ.pop(k) if v is None else os.environ.update({k: v})
for k in keys:
    a, b, c = SCORES[0][k][:, first[k]], np.array([r[0][k][0] for r in again]), np.array([r[0][k][0] for r in moved])
    print(f"{k[0]}{', K ' + str(k[2]) if k[2] else ''}: main search {a.mean():.4f}; same workers again {b.mean():.4f} (same value for {int((a == b).sum())} of {len(a)} patients); Haswell code {np.nanmean(c):.4f} (same value for {int((a == c).sum())}), failed fits {int(np.isnan(c).sum())}")
print(minutes())''')
note=new_markdown_cell('''A repeat on one processor and a repeat with code for another one are compared above. Where the second column of counts is below 116, the
score depends on the processor although data, seeds and package versions are the same. The best scores below, and which candidate comes
first, can therefore differ from one machine to the next.''')
vers=new_code_cell('''# Which of the files behind these findings are the same in the earlier versions?
for tag in ("1.0.0", "1.0.1"):
    old = pdeeg.list_files(tag)
    same = [f for f in files if f in old and old[f]["id"] == files[f]["id"]]
    print(f"version {tag}: identical .set files {sum(f.endswith('_eeg.set') for f in same)} of {len(log)}, channels.tsv {sum(f.endswith('_channels.tsv') for f in same)} of {len(log)};",
          "participants.tsv and participants.json identical:", "participants.tsv" in same and "participants.json" in same, "; tables under sourcedata:", sum(f.startswith("sourcedata") for f in old),
          "; README on controls and Hoehn and Yahr:", [l.strip("- ") for l in pdeeg.read_text(old, "README.md").splitlines() if "28 part" in l or "Yahr" in l])''')
for c in (proc,note,vers): c.pop("id",None)
C.insert(31,note); C.insert(31,proc); C.insert(12,vers)
if any("id" in c for c in C[:3]):
    import uuid
    for c in (proc,note,vers): c["id"]=uuid.uuid4().hex[:8]
nbformat.write(nb,P)
P="entries/vered-2026/robustness_vered_2026.ipynb"; nb=nbformat.read(P,4); C=nb.cells
rep(34,"- K-Means and GMM behave much as in the paper. DBSCAN gives one cluster","""- K-Means and GMM have a stability and an agreement within the tolerances of the paper's values, and K-Means separates better than GMM.
  Their validity indices are mostly worse than the paper's: silhouette and Davies-Bouldin index are outside tolerance for K-Means, and
  for GMM the silhouette is 0.374 (paper 0.42) and the Davies-Bouldin index 1.002 (paper 0.80). In the other notebook K-Means scores
  higher with two clusters than with three.
- DBSCAN gives one cluster""")
nbformat.write(nb,P)
P="entries/vered-2026/README.md"; s=open(P).read()
def r(a,b):
    global s; assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
r("the embedding stored in the authors' model file and one on every embedding fitted here.","""the embedding stored in the authors' model file and one in every fit to all patients with the final settings. While preparing (not
run in the notebooks), UMAP 0.6.1 gave clusters like the paper's, though the authors' model files do not fit that version, so the
DBSCAN failures may belong to the assumed version and not to the paper.""")
r("The choice of three GMM components changes with the seed.","""The choice of three GMM components rests on one search, changes with the seed, and does not hold reliably when the two chosen
candidates are fitted again. The scores of the GMM and DBSCAN searches also depend on the processor, even with the same seeds, so a
new run can print other values than those in the attempt record.""")
r("(`fig2b-walking-absolute-same`) | Reproduced |","(`fig2b-walking-absolute-same`) | Reproduced, not robust (see below) |")
r("(`gmm-three-clusters`) | Partially reproduced |","(`gmm-three-clusters`) | Partially reproduced, not firm (see below) |")
r("Each notebook streams all recordings and takes about 70 minutes on four cores.","Each notebook streams all recordings and takes about an hour on four cores.")
open(P,"w").write(s)
E
python $TMPDIR/w/edit.py && python tools/entry.py check entries/vered-2026 | tail -5; git diff --stat; git diff entries/vered-2026/robustness_vered_2026.ipynb | head -40
cat > $TMPDIR/w/cells.py <<'E'
# run the two new cells on the authors' published table as a quick test
import sys,time,zlib; sys.path.insert(0,"entries/vered-2026")
def main():
    import nbformat, pdeeg, subtypes as st, numpy as np, pandas as pd
    nb=nbformat.read("entries/vered-2026/reproduce_vered_2026.ipynb",4); src=[c.source for c in nb.cells]
    files=pdeeg.list_files(); log=range(277)
    g=dict(pdeeg=pdeeg,st=st,np=np,pd=pd,files=files,log=log,minutes=lambda:"[t]")
    exec(next(s for s in src if s.startswith("# Which of the files")),g)
    g["X"]=X=st.feature_matrix(pdeeg.published_features()); g["ex"]=ex=pdeeg.pool()
    g["seed_of"]=lambda c,e=0: zlib.crc32(f"vered-2026/{c}".encode())+e
    rng=np.random.default_rng(g["seed_of"]("umap-best-reduction")); plan=st.search_plan(rng); s=rng.integers(0,2**31-1,len(X))
    keys=[("K-Means","UMAP",2),("K-Means","UMAP",3),("GMM","UMAP",2),("GMM","UMAP",3),("DBSCAN","UMAP",0)]
    p={k:plan[k][:1] for k in keys}; r=list(ex.map(st._tune_job,[(X.values,i,p,int(s[i]),None) for i in range(len(X))]))
    g["SCORES"]={0:{k:np.array([q[0][k] for q in r]) for k in keys}}
    t=time.time(); exec(next(s for s in src if s.startswith("# Same seeds")),g); print("s",time.time()-t)
if __name__=="__main__": main()
E
executed/vered-2026/.venv/bin/python $TMPDIR/w/cells.py 2>&1 | grep -v Warn; date -u
```

```
0 error(s)
 entries/vered-2026/README.md                   | 14 ++--
 entries/vered-2026/reproduce_vered_2026.ipynb  | 99 ++++++++++++++++++++++----
 entries/vered-2026/robustness_vered_2026.ipynb | 12 ++--
 3 files changed, 101 insertions(+), 24 deletions(-)
diff --git a/entries/vered-2026/robustness_vered_2026.ipynb b/entries/vered-2026/robustness_vered_2026.ipynb
index 5168ac98..63acd65c 100644
--- a/entries/vered-2026/robustness_vered_2026.ipynb
+++ b/entries/vered-2026/robustness_vered_2026.ipynb
@@ -329,8 +329,10 @@
   },
   {
    "cell_type": "code",
+   "execution_count": null,
    "id": "c016a",
    "metadata": {},
+   "outputs": [],
    "source": [
     "print(\"Control: nothing permuted, the standardised matrix shifted by 0.0001 and projected by the fitted UMAP\")\n",
     "for s in imp:\n",
[... 35 more lines not kept]
```

**Agent calls Bash**

```bash
cd  for k in reproduce robustness; do d=$TMPDIR/split/$k/vered-2026; mkdir -p $d; cp entries/vered-2026/* $d/ 2>/dev/null; python - $d $k <<'E'
import sys,yaml,pathlib
d,k=sys.argv[1:]; p=pathlib.Path(d)/"entry.yaml"; e=yaml.safe_load(p.read_text()); e["notebooks"]=[n for n in e["notebooks"] if n["path"].startswith(k)]; p.write_text(yaml.safe_dump(e,sort_keys=False))
E
done; ls $TMPDIR/split/*/vered-2026; date -u
python tools/entry.py run $TMPDIR/split/reproduce/vered-2026 --output-dir $TMPDIR/out/reproduce --max-minutes 80; date -u
```

```
/tmp/claude-1001/split/reproduce/vered-2026:
README.md
entry.yaml
pdeeg.py
reproduce_vered_2026.ipynb
requirements.in
requirements.lock.txt
robustness_vered_2026.ipynb
subtypes.py

/tmp/claude-1001/split/robustness/vered-2026:
README.md
entry.yaml
pdeeg.py
reproduce_vered_2026.ipynb
requirements.in
requirements.lock.txt
robustness_vered_2026.ipynb
subtypes.py
Sun Dec 27 10:52:16 UTC 2026
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python $TMPDIR/dump.py $TMPDIR/out/reproduce/reproduce_vered_2026.ipynb > $TMPDIR/new_main.txt; diff $TMPDIR/reproduce.txt $TMPDIR/new_main.txt | grep -v "^[<>] === \|^---\|^[0-9,]*[acd][0-9,]*$" | cut -c1-900; grep -n "TODO\|Error" $TMPDIR/new_main.txt | head; awk '/^=== \[(34|41)\]/{p=1} /^=== \[(36|43)\]/{p=0} p' $TMPDIR/new_main.txt | grep -v "^print\|^for" | tail -75
```

```
< [35.7 min] 277 recordings of 144 participants; 15781 electrode rows
> [33.8 min] 277 recordings of 144 participants; 15781 electrode rows
> print("Hoehn and Yahr limit in the README (the paper gives 2 or less):", [l.strip("- ") for l in pdeeg.read_text(files, "README.md").splitlines() if "Yahr" in l])
> --- out
> Hoehn and Yahr limit in the README (the paper gives 2 or less): ['Hoehn & Yahr stage ≤ 3']
> 
> # Which of the files behind these findings are the same in the earlier versions?
> for tag in ("1.0.0", "1.0.1"):
>     old = pdeeg.list_files(tag)
>     same = [f for f in files if f in old and old[f]["id"] == files[f]["id"]]
>     print(f"version {tag}: identical .set files {sum(f.endswith('_eeg.set') for f in same)} of {len(log)}, channels.tsv {sum(f.endswith('_channels.tsv') for f in same)} of {len(log)};",
>           "participants.tsv and participants.json identical:", "participants.tsv" in same and "participants.json" in same, "; tables under sourcedata:", sum(f.startswith("sourcedata") for f in old),
>           "; README on controls and Hoehn and Yahr:", [l.strip("- ") for l in pdeeg.read_text(old, "README.md").splitlines() if "28 part" in l or "Yahr" in l])
> --- out
> version 1.0.0: identical .set files 277 of 277, channels.tsv 277 of 277; participants.tsv and participants.json identical: True ; tables under sourcedata: 0 ; README on controls and Hoehn and Yahr: ['**Healthy controls (HC):** 28 participants', 'Hoehn & Yahr stage ≤ 3']
> 
> --- out
> version 1.0.1: identical .set files 277 of 277, channels.tsv 277 of 277; participants.tsv and participants.json identical: True ; tables under sourcedata: 0 ; README on controls and Hoehn and Yahr: ['**Healthy controls (HC):** 28 participants', 'Hoehn & Yahr stage ≤ 3']
> 
> 
[... 247 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/w/edit2.py <<'E'
import nbformat
P="entries/vered-2026/reproduce_vered_2026.ipynb"
nb=nbformat.read(P,4)
def rep(key,a,b):
    c=[c for c in nb.cells if c.cell_type=="markdown" and a in c.source]; assert len(c)==1,(a,len(c)); c[0].source=c[0].source.replace(a,b)
c=next(c for c in nb.cells if c.source.startswith("**Result: partially reproduced.** In the main search the best model with three"))
c.source='''**Result: partially reproduced.** In the main search the best model with three components has a higher mean log-likelihood than the best with two. The final model gives 31, 40 and 45 patients, outside the tolerances, and so do the four other random states. One of the two parts holds.

The part that holds is not firm. When patients are resampled, three components win in most resamples but not in all. In the repeated searches with other seeds, on every eighth patient, two components win in some; the last line of the output gives the count.

The choice also depends on the processor, for the same seeds (see the check under "Tuning of the nine pipelines"). This notebook was run on two kinds of processor, and the output above is one of these two cases:

- The best model with three components has UMAP with 15 components and 20 neighbours, and a mean of -2.60 against -4.71 for two. Its median over patients is much higher than its mean, as a few patients have very low values. Fitted again on all 116 subsamples with four other random states, three components win each time.
- The best model with three components has UMAP with 21 components and 5 neighbours, and a mean of -3.49 against -4.71. Fitted again in the same way, two components win by the mean in three of four runs, and three components win by the median in three of four.

So three components win the main search in both cases, and whether they win again depends on the candidate that was picked. The whole search was not repeated on all patients with the other seeds, as it would take the notebook over its time limit.'''
rep(0,"""It changes with the seed and the patients, and when the two chosen
  candidates are fitted again with other random states, three components do not win reliably.""","""It changes with the seed and the patients. Whether three
  components win again when the two chosen candidates are refitted depends on the candidate picked, which changes with the processor.""")
nbformat.write(nb,P)
P="entries/vered-2026/README.md"; s=open(P).read()
a="""changes with the seed, and does not hold reliably when the two chosen
candidates are fitted again. The scores of the GMM and DBSCAN searches also depend on the processor, even with the same seeds, so a
new run can print other values than those in the attempt record."""
assert a in s
s=s.replace(a,"""and changes with the seed. The scores of the GMM and DBSCAN searches also
depend on the processor, even with the same seeds, so a new run can print other values than those in the attempt record. On one kind of
processor three components also win when the two chosen candidates are fitted again; on another, two components win three times in four.""")
s=s.replace("rests on one search, and changes","rests on one search and changes")
open(P,"w").write(s)
E
python $TMPDIR/w/edit2.py; grep -n -A8 "Some outcomes are not firm" entries/vered-2026/README.md; cp entries/vered-2026/reproduce_vered_2026.ipynb $TMPDIR/split/reproduce/vered-2026/
python - <<'E'
import yaml
s=open("attempts/vered-2026-01.yaml").read(); d=yaml.safe_load(s)
for w in (98,99,100,101,102,110):
    print(w, yaml.safe_dump(d,sort_keys=False,width=w,allow_unicode=True)==s)
print(len(d["verifications"]), [k for k in d["verifications"][0]], s.count("—"), "date", repr(d["verifications"][0]["date"]))
E
cat attempts/$(grep -l "Round 2" attempts/*.yaml | head -1 | xargs basename) | grep -n "Round 2" -B4 -A12 | head -40
```

```
65:Some outcomes are not firm. The absence of a difference in absolute power during walking rests on three extreme recordings.
66-The choice of three GMM components rests on one search and changes with the seed. The scores of the GMM and DBSCAN searches also
67-depend on the processor, even with the same seeds, so a new run can print other values than those in the attempt record. On one kind of
68-processor three components also win when the two chosen candidates are fitted again; on another, two components win three times in four. The permutation importance is mostly the cost of projecting changed
69-data through UMAP, which is there with nothing permuted.
70-
71-The attempt record, with the reasons and the differences from the paper's method, is
72-[`attempts/vered-2026-01.yaml`](../../attempts/vered-2026-01.yaml).
73-
98 True
99 False
100 False
101 False
102 False
110 False
1 ['date', 'kind', 'by', 'reviewed', 'results'] 0 date '2026-12-27'
560-      unchanged.
561-- date: '2026-12-03'
562-  kind: agent
563-  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
cd  date -u; python tools/entry.py run $TMPDIR/split/robustness/vered-2026 --output-dir $TMPDIR/out/robustness --max-minutes 80; date -u
python $TMPDIR/dump.py $TMPDIR/out/robustness/robustness_vered_2026.ipynb > $TMPDIR/new_rob.txt; diff $TMPDIR/robustness.txt $TMPDIR/new_rob.txt | grep "^[<>]" | cut -c1-500
```

```
Sun Dec 27 11:53:55 UTC 2026
Installed kernelspec registry-vered-2026 in /tmp/claude-1001/out/robustness/.venv/share/jupyter/kernels/registry-vered-2026
pass  robustness_vered_2026.ipynb  (3490 s)
Sun Dec 27 12:52:12 UTC 2026
< [35.1 min] 277 recordings
> [33.3 min] 277 recordings
< [36.6 min]
> [35.1 min]
< [44.9 min]
> [43.5 min]
< [48.1 min]
> [46.8 min]
< DBSCAN                 0.995 0.072           0.003     580
> DBSCAN                 0.998 0.041           0.002     580
< seed + 0: K-Means 0.743, DBSCAN 0.995, GMM 0.623; K-Means highest False; order K-Means, DBSCAN, GMM False; within tolerance [True, False, True]
> seed + 0: K-Means 0.743, DBSCAN 0.998, GMM 0.623; K-Means highest False; order K-Means, DBSCAN, GMM False; within tolerance [True, False, True]
< seed + 2000: K-Means 0.730, DBSCAN 1.000, GMM 0.646; K-Means highest False; order K-Means, DBSCAN, GMM False; within tolerance [True, False, True]
> seed + 2000: K-Means 0.730, DBSCAN 0.991, GMM 0.646; K-Means highest False; order K-Means, DBSCAN, GMM False; within tolerance [True, False, True]
< DBSCAN trials with ARI exactly 1: 99.5% ; copies that both gave a single cluster without noise count as ARI 1
> DBSCAN trials with ARI exactly 1: 99.8% ; copies that both gave a single cluster without noise count as ARI 1
[... 14 more lines not kept]
```

**Agent**

Both notebooks passed. The robustness numbers also match the first author run (DBSCAN stability 0.998). It is 0.995 on the other processor. Now I'm updating the attempt record.

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/w/rec.py <<'E'
import yaml,re
P="attempts/vered-2026-01.yaml"; d=yaml.safe_load(open(P).read()); O={o["claim"]:o for o in d["outcomes"]}
def rep(o,a,b,k="notes"):
    assert o[k].count(a)==1,(a,o[k].count(a)); o[k]=o[k].replace(a,b)
OTHER="The copy read in verification round 2 was run on another kind of processor"
u=O["umap-best-reduction"]
rep(u,"and with UMAP -0.438.","and with UMAP -0.438. "+OTHER+", with the same seeds, and gave -3.494 for GMM (24 failed candidates with three components), 0.410 for DBSCAN and -0.329 for its cosine variant with UMAP; the order of the reductions is the same.")
rep(u,"the K-Means scores were 0.492 to 0.494 and the best GMM scores 4.6 to 28.0","the best K-Means scores were 0.492 to 0.494 and the best GMM scores 8.1 to 28.0 (0.491 to 0.494 and 7.9 to 27.1 on the other processor)")
g=O["gmm-three-clusters"]
g["notes"]=("Best mean log-likelihood -2.60 with three components (SD over patients 23.9) and -4.71 with two. Final sizes 31, 40 and 45, outside tolerance, as with all four other random states and 99 of 100 random states 0 to 99. "
"BIC, the code's criterion, is lower for the best three-component model (-3861 against 972). With the extra seeds, on every eighth left-out patient, three is higher in one of four (two against three components 13.6 and 9.9, 11.7 and -2.8, 4.6 and 0.5, 8.1 and 28.0), and the outcome would be not reproduced in the other three. "
"The part that holds is not firm. The median over patients is 6.77 with three components and -4.66 with two, and 79 of 116 patients have the higher value with three, but the mean with three hangs on a few very low values. Three components win in 73% of 2000 bootstrap resamples of the patients. The two best candidates of the main search, fitted again on all 116 subsamples with four other random states, give three components the higher mean each time (-0.12 to -3.52 with one failed fit, against -4.72 to -4.86). "
"The scores depend on the processor, for the same seeds. "+OTHER+". There another candidate with three components came first, with -3.49 (SD 6.0, median -2.99, higher in 71 of 116 patients, BIC 96) against -4.71. Three components won in 82% of the resamples and in two of the four extra searches (13.7 and 4.9, 13.2 and 1.0, 7.1 and 7.9, 3.6 and 27.1), so the outcome would be not reproduced under two extra seeds. Fitted again with four other random states, two components won by the mean in three of four (three components -4.34 to -5.50, two -4.72 to -4.86) and three components won by the median in three of four. The outcome is the same on both.")
b=O["dbscan-two-clusters"]
rep(b,"two clusters with 61 noise patients","two clusters with 61 noise patients (55 on the other processor, see gmm-three-clusters)")
rep(b,"43, 41 and 20 with 12 noise patients","43, 41 and 20 with 12 noise patients (43, 40 and 20 with 13 on the other processor)")
rep(b,"but the authors' model files lack attributes that 0.6.1 has.","but the authors' model files lack attributes that 0.6.1 has. The verifier ran 0.5.9.post2 on the published feature table in round 1 and got one DBSCAN cluster every time. The failure may belong to the assumed version and not to the paper.")
k=O["kmeans-most-stable"]
rep(k,"for which two copies agree trivially.","for which two copies agree trivially. On the other processor (see gmm-three-clusters) DBSCAN has 0.995 (standard error 0.003, extra seeds all 1.000), with K-Means and GMM unchanged.")
rep(O["clusters-differ-moca"],"All five random states give not reproduced;","All five random states give not reproduced, so the outcome is not marked seed_sensitive, which covers those five only. It does depend on the random state:")
rep(O["dbscan-neurophysiology"],"and every embedding fitted here gives one","and every fit to all patients with the final settings gives one")
for c in O.values():
    for i,x in enumerate(c.get("deviations",[])):
        if x.startswith("DBSCAN has 5 trials"): c["deviations"][i]=x.replace("standard error 0.002","standard error 0.002 to 0.003")
d["findings"].append({"kind":"other","statement":"The published procedure does not give the same clusters on every machine, although it fixes the random state. UMAP and the linear algebra run code made for the processor. With the same data, seeds and package versions, code for a Haswell processor changed the silhouette of the best K-Means model with two clusters in 39 of 116 subsamples, the log-likelihood of the best GMM with three components in all 116 and the DBSCAN score in 65. The paper does not say on which system the models were fitted.","about":"paper"})
v=d["verifications"][0]
i=v["reviewed"].index("How the revision was run."); v["reviewed"]=v["reviewed"][:i]+("How the revision was run. The author's clean run of the whole entry was cut off by a two-hour limit on one command after the main notebook, and the robustness notebook was then run on features kept from the same day. A clean run of both notebooks from the raw EEG was made afterwards, and its copies are the ones round 2 read. It ran on another kind of processor, and the GMM and DBSCAN results in it differ from those the text was written from (DBSCAN stability 0.995 and not 0.998, for example).")
R={r["claim"]:r for r in v["results"]}
R["dbscan-two-clusters"]["reason"]+=" I ran 0.5.7 and 0.5.9.post2 on the published table with seven seeds. Cluster sizes and ARIs were identical, and DBSCAN gave one cluster every time."
rep(R["gmm-three-clusters"],"(three components win each time)","(three components win each time; both numbers are from the run on the author's processor, see round 2)","response")
reason={
"gmm-three-clusters":"Three components still win the main search (-3.494 vs -4.712). Sizes 31/40/45 fail (Main 38). The support is weaker than the text says. On refitting the two chosen candidates, two components win by the mean in three of four runs, so \"three components win each time\" is contradicted. The right checks were added and \"not firm\" is correct, but the numbers are stale and one check is misreported.",
"umap-best-reduction":"UMAP is ahead for all three algorithms. DBSCAN scores 0.410 vs -1 and -1 (Main 32). The text gives 0.435 for UMAP; printed 0.410.",
"kmeans-most-stable":"DBSCAN 0.995, K-Means 0.743, GMM 0.623 (Rob 10). DBSCAN 0.998, in both measured and the notes, should be 0.995. Its standard error of 0.002 should be 0.003. The extra seeds are all 1.000.",
"dbscan-clinical-profile":"One cluster under every random state (Main 64). This is the change I asked for.",
"dbscan-two-clusters":"I agree with the outcome. 61 noise patients at eps 0.8 should be 55, and the best search model should be 43, 40 and 20 with 13 noise (Main 41). The stored-embedding test (77/28/11 noise, Main 41) shows that the failure arises in the UMAP fit. The version question remains open. Mention in Main 42 or the Summary that UMAP 0.6.1 reportedly gave clusters like the paper's.",
"clusters-differ-moca":"I agree with the outcome. It does not carry the seed_sensitive flag, although 67 of 100 random states reverse the outcome (Main 55). If the flag covers only the five named seeds, the record should say so.",
"dbscan-neurophysiology":"I agree with the outcome. \"One on every embedding fitted here\" is too strong. \"Every full-cohort fit with the final settings\" would be correct.",
"fig2b-walking-absolute-same":"I agree with the outcome. Absolute power during walking not robust is resolved (Main 84, 85). The README and Summary tables still say only \"Reproduced\", but the text below them qualifies it.",
"clusters-differ-ctt2":"I agree with the outcome. That ctt is CTT2 is well supported. The authors' labels give 115.271, 138.366 and 92.988 s (Main 58), which match Table S6.",
"table-s5-kmeans-best-validity":"I agree with the outcome. \"K-Means and GMM behave much as in the paper\" (Rob 34) is too generous. GMM's silhouette (0.374) and Davies-Bouldin index (1.002) are both outside tolerance (Rob 5), and K-Means prefers two clusters (Main 35).",
"importance-higher-sitting":"I agree with the outcome. The constant offset in the permutation importance is resolved. The control drop is 0.0471 (Rob 17). It is disclosed in the conclusions, Summary, README and a finding.",
}
resp={
"gmm-three-clusters":"Outcome kept. The numbers in the text were those of the author's run, and the copy the verifier read ran on another kind of processor, where another GMM candidate came first. This revision's run gives the author's first numbers again, so three components win all four refits in it, and one of four in the verifier's copy. The conclusion and the notes now give both cases, the output counts the wins, and a new check scores the best candidates again with code for another processor. One range in the notes was wrong and is corrected (-0.12 to -3.52, not -0.78 to -3.52).",
"umap-best-reduction":"No change of outcome. The conclusion no longer gives the DBSCAN score of UMAP, which depends on the processor, and says that the best GMM and DBSCAN scores do. The notes give the values of both runs. The range of GMM scores under the extra seeds is corrected to 8.1 to 28.0.",
"kmeans-most-stable":"No change of outcome. This revision's run gives 0.998 again (standard error 0.002, extra seeds 0.991 to 1.000), so the measured value stays, and the notes give the values of the verifier's copy beside it.",
"dbscan-two-clusters":"No change of outcome. This revision's run gives 61 noise patients and 43, 41 and 20 with 12 noise; the notes give the values of both runs. The conclusion and the summary now say that UMAP 0.6.1 gave clusters like the paper's in a trial not run in the notebook, and that the failure may belong to the assumed version. The verifier's own run of 0.5.9.post2 is added to the notes and to round 1.",
"clusters-differ-moca":"The flag covers the five seeds of the protocol only, and the notes now say so.",
"dbscan-neurophysiology":"The wording is changed as proposed in the notes, the README and the summary.",
"fig2b-walking-absolute-same":"The tables of the README and the summary now say \"Reproduced, not robust\".",
"table-s5-kmeans-best-validity":"The summary of the robustness notebook now says which values are outside tolerance, and that K-Means scores higher with two clusters.",
}
res=[]
for o in d["outcomes"]:
    c=o["claim"]; res.append({"claim":c,"agrees":True,"outcome":o["outcome"],"reason":reason.get(c,"I agree with all 46 outcomes, applying the criteria to the numbers now printed."),"response":resp.get(c,"No change.")})
d["verifications"].append({"date":"2026-12-27","kind":"agent","by":v["by"],"reviewed":
"Round 2. The two full executed notebooks after the round-1 revision, with conclusions and summaries, the helper modules, the claims file, the attempt record, the README and the paper's text. Its report is transcripts/vered-2026/verifier-2-report.md. It agreed with all 46 outcomes and found the assumptions stated and reasonable. It found no misreading of the paper in the claims file, so no question was asked. No finding is rated critical, and it would not raise any to critical, so the round has no findings to record. "
"Its main point was that the text on the GMM and DBSCAN searches gave other numbers than the notebooks it read. The cause is the processor. Those copies were run on another kind of processor than the author's, and this revision's run gives the author's first numbers again. The notebook now shows the dependence, by scoring the best candidates again on the same processor (all values the same) and with code for a Haswell processor, and a finding is added. "
"Its other points. The Hoehn and Yahr limit of the README is now printed, and a new cell compares the files behind the findings in versions 1.0.0 and 1.0.1. The trials with UMAP 0.5.5, 0.5.6 and 0.6.1 are still not run in the notebook, as one environment holds one version, and the text says so. The run description of round 1 is corrected. "
"How this revision was run. A clean run of the whole entry takes about two hours, the limit on one command, so the entry's runner (tools/entry.py run) was used on each notebook apart, from the raw EEG and in a fresh environment from the lock file (61 and 58 minutes). After the run only text cells of the main notebook were changed, in the GMM conclusion and the summary.","results":res})
open(P,"w").write(yaml.safe_dump(d,sort_keys=False,width=98,allow_unicode=True))
# README wrap
P="entries/vered-2026/README.md"; s=open(P).read()
i=s.index("Some outcomes are not firm."); j=s.index("\n\n",i); import textwrap
s=s[:i]+textwrap.fill(" ".join(s[i:j].split()),125)+s[j:]
i=s.index("The features computed here agree"); j=s.index("\n\n",i); s=s[:i]+textwrap.fill(" ".join(s[i:j].split()),125)+s[j:]
open(P,"w").write(s)
P="entries/vered-2026/entry.yaml"; s=open(P).read(); s=s.replace("runtime_minutes: 70","runtime_minutes: 61").replace("runtime_minutes: 75","runtime_minutes: 58"); open(P,"w").write(s)
E
python $TMPDIR/w/rec.py && grep -n "4.6 to\|same value for" $TMPDIR/new_main.txt | tail -5
# executed copies: code identical, then carry over the text cells
python - <<'E'
import nbformat,os,shutil
T=os.environ["TMPDIR"]
for n in ("reproduce","robustness"):
    f=f"{n}_vered_2026.ipynb"; a=nbformat.read(f"entries/vered-2026/{f}",4); b=nbformat.read(f"{T}/out/{n}/{f}",4)
    assert len(a.cells)==len(b.cells) and all(x.source==y.source for x,y in zip(a.cells,b.cells) if x.cell_type=="code")
    ch=[i for i,(x,y) in enumerate(zip(a.cells,b.cells)) if x.source!=y.source]; print(n,"text cells changed after the run:",ch)
    for i in ch: b.cells[i].source=a.cells[i].source
    os.makedirs("executed/vered-2026",exist_ok=True); nbformat.write(b,f"executed/vered-2026/{f}")
E
python tools/entry.py check entries/vered-2026; git diff --stat; git status --short | head; grep -rn "—\|\brather\b" entries/vered-2026/*.md entries/vered-2026/*.ipynb attempts/vered-2026-01.yaml | head; sed -n 58,78p entries/vered-2026/README.md; date -u
```

```
576:GMM, K 2: main search -4.7119; same workers again -4.7119 (same value for 116 of 116 patients); Haswell code -4.7119 (same value for 116), failed fits 0
577:GMM, K 3: main search -2.5978; same workers again -2.5978 (same value for 116 of 116 patients); Haswell code -2.1395 (same value for 0), failed fits 0
578:DBSCAN: main search 0.4349; same workers again 0.4349 (same value for 116 of 116 patients); Haswell code 0.4224 (same value for 51), failed fits 0
1491:print("Allowed: rest 0.756 to 0.924, 1.476 to 1.804, 1.152 to 1.408; walking 0.333 to 0.407, 0.945 to 1.155, 0.513 to 0.627")
1512:Allowed: rest 0.756 to 0.924, 1.476 to 1.804, 1.152 to 1.408; walking 0.333 to 0.407, 0.945 to 1.155, 0.513 to 0.627
reproduce text cells changed after the run: [42, 117]
robustness text cells changed after the run: []
0 error(s)
 attempts/vered-2026-01.yaml                    | 388 ++++++++++++++++++++++---
 entries/vered-2026/README.md                   |  21 +-
 entries/vered-2026/entry.yaml                  |   4 +-
 entries/vered-2026/reproduce_vered_2026.ipynb  | 106 ++++++-
 entries/vered-2026/robustness_vered_2026.ipynb |  12 +-
 5 files changed, 463 insertions(+), 68 deletions(-)
 M attempts/vered-2026-01.yaml
 M entries/vered-2026/README.md
 M entries/vered-2026/entry.yaml
 M entries/vered-2026/reproduce_vered_2026.ipynb
 M entries/vered-2026/robustness_vered_2026.ipynb
?? .bash_profile
[... 26 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'E'
import yaml,nbformat
P="attempts/vered-2026-01.yaml"; d=yaml.safe_load(open(P).read())
o=next(o for o in d["outcomes"] if o["claim"]=="umap-best-reduction"); assert "8.1 to 28.0" in o["notes"]; o["notes"]=o["notes"].replace("8.1 to 28.0","4.6 to 28.0")
r=next(r for r in d["verifications"][1]["results"] if r["claim"]=="umap-best-reduction"); a=" The range of GMM scores under the extra seeds is corrected to 8.1 to 28.0."; assert a in r["response"]; r["response"]=r["response"].replace(a,"")
open(P,"w").write(yaml.safe_dump(d,sort_keys=False,width=98,allow_unicode=True))
a='This notebook was run on two kinds of processor, and the output above is one of these two cases:'
b='While preparing, this notebook was run on two kinds of processor, with the two results below. The output above shows which candidate was picked in the present run.'
c='So three components win the main search in both cases'
for f in ("entries/vered-2026/","executed/vered-2026/"):
    f+="reproduce_vered_2026.ipynb"; nb=nbformat.read(f,4); x=nb.cells[42]; assert a in x.source and c in x.source; x.source=x.source.replace(a,b); nbformat.write(nb,f)
# consistency: outcomes unchanged against HEAD
import subprocess
h=yaml.safe_load(subprocess.run(["git","show","HEAD:"+P],capture_output=True,text=True).stdout)
f=lambda d:[(o["claim"],o["outcome"],o.get("measured"),o.get("seed_sensitive")) for o in d["outcomes"]]
print("outcomes, measured, flags unchanged:",f(h)==f(d),"; findings in order:",h["findings"]==d["findings"][:len(h["findings"])],len(d["findings"]),"; round 2 results:",len(d["verifications"][1]["results"]))
from collections import Counter; print(Counter(o["outcome"] for o in d["outcomes"]))
E
python tools/entry.py check entries/vered-2026; ls tests | head; git status --short | grep "^ M"; sed -n '/^=== \[42\]/,/^=== \[43\]/p' <(python $TMPDIR/dump.py executed/vered-2026/reproduce_vered_2026.ipynb) | head -20; date -u
```

```
outcomes, measured, flags unchanged: True ; findings in order: True 22 ; round 2 results: 46
Counter({'reproduced': 18, 'partially_reproduced': 12, 'blocked': 10, 'not_reproduced': 6})
0 error(s)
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
 M attempts/vered-2026-01.yaml
 M entries/vered-2026/README.md
 M entries/vered-2026/entry.yaml
 M entries/vered-2026/reproduce_vered_2026.ipynb
 M entries/vered-2026/robustness_vered_2026.ipynb
=== [42] markdown 
**Result: partially reproduced.** In the main search the best model with three components has a higher mean log-likelihood than the best with two. The final model gives 31, 40 and 45 patients, outside the tolerances, and so do the four other random states. One of the two parts holds.
[... 12 more lines not kept]
```

**Agent**

The round-2 revision is finished, but I did not run `python tools/entry.py all`. Each notebook did get a clean run from the raw EEG, and the entry check gives 0 errors.

## Outcomes
No outcome changed and none is proposed for change. The verifier agreed with all 46: 18 reproduced, 12 partially reproduced, 6 not reproduced and 10 blocked.

## Why the numbers disagreed
The mismatch on the GMM and DBSCAN searches comes from the processor. My run gives the original numbers again, while the copy the verifier read appears to have run on another kind of processor.

| Result | This run | Verifier's copy |
|---|---|---|
| Best GMM score, three components | -2.60 | -3.49 |
| DBSCAN score on UMAP | 0.435 | 0.410 |
| DBSCAN stability | 0.998 | 0.995 |
| Refits won by three GMM components (by the mean) | 4 of 4 | 1 of 4 |

I therefore kept the measured values and added the verifier's copy's values beside them, instead of replacing them as the report asked.

## Added or corrected
- **Processor check:** a new cell scores the best models again. On the same processor every value repeats. With code for another processor many change, including all 116 scores of the best three-component GMM. I added this as finding 22, about the paper.
- **GMM conclusion:** it now gives both cases plainly. One wrong range in the notes is corrected (-0.12 to -3.52).
- **UMAP version:** the notebook, summary and README now say that UMAP 0.6.1 gave clusters like the paper's in a trial not run in the notebook. The DBSCAN failures may therefore belong to the assumed version.
- **Data findings:** the notebook now prints the Hoehn and Yahr limit and compares the files with versions 1.0.0 and 1.0.1.
- **Wording:** I fixed the overstatements the verifier quoted, the round-1 run description, and the note on what `seed_sensitive` covers for MoCA.
- **Record:** round 2 is entered for all 46 claims. No finding is rated critical, so there was none to review.

## Not done
- **Single full run:** it takes about two hours, which is the limit on one command. I used `tools/entry.py run` on each notebook separately (61 and 58 minutes), so there is no valid clean-run stamp.
- **Text edited after the run:** I changed two text cells of the main notebook afterwards and copied them into the executed copy. All code cells are identical to what ran.
- **Run time:** the main notebook is one minute over the 60-minute target, so a full run needs `--max-minutes 80`.
- **Other UMAP versions:** still not run in the notebooks, because one environment holds one version.
- **Reader questions:** none, as the verifier found no misreading of the paper.

A new run on another processor may print different GMM and DBSCAN scores. The notebook text and the record say so.

## End of run

41 turns, 145 minutes, $5.15 at API prices, result: success.
