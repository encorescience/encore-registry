# spisak-2020 · author-revise-2 · run 53096575408

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/spisak-2020/verifier-2-report.md; ls -R entries/spisak-2020 transcripts/spisak-2020 questions paper | head -80; git log --stat -3 | head -40
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/abc7f243-9cd4-4a7b-843a-5da48d0ac69a/tool-results/biha8usvd.txt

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
Fri Jan  1 06:08:00 UTC 2027
**Verifier report, round 2: Spisak et al. (2020), ds002608 v1.0.2**

The claims file has 28 claims and the attempt record has 28 outcomes: 14 reproduced, 4 partially reproduced, 10 not reproduced. The ids match one to one. The summary table (cell 107) and the README table agree with the record. I re-ran nothing. All checks are against printed outputs, the code, the paper and its supplement.

## 1. Outcomes and assumptions

I agree with all 28 outcomes as the criteria are written.

| Claim | Recorded outcome | Check (cell) |
|---|---|---|
| study1-images-link | reproduced | 41/41 series and 41/41 FD (15) |
| study1-motion-exclusions | not reproduced | 5 excluded, 0.083 mm, 8.07%. Only one of the two means fits (19) |
| study1-pain-sensitivity-range | reproduced | -1.471, 1.547, 2.605 (22) |
| study1-optimal-hyperparameters | not reproduced | K 150, 0.99, 0.05 (27) |
| fig2b-internal-validation | partially reproduced | 0.385, 27.8%, 0.540, p 0.006 and 0.0006 (30) |
| fig2a-learning-curve | reproduced | Test error and gap fall for all five seeds (33) |
| rpn-21-connections | not reproduced | 25, limit 23.1 (37) |
| rpn-four-strongest-connections | not reproduced | Three pairs absent (40) |
| rpn-four-strongest-half-of-variance | not reproduced | No reading in 0.45 to 0.55, for either set of four (43) |
[... 216 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/abc7f243-9cd4-4a7b-843a-5da48d0ac69a/tool-results/biha8usvd.txt"
}
```

```
1	# Protocol for an attempt
2	
3	Version: `pilot-20`. Record this version in the attempt's provenance.
4	
5	This is what agents, or people, do to attempt a target and deposit the
6	result. A target is a dataset in a public archive and a paper it names. How
7	each archive's datasets are named, versioned and read is in
8	[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
9	([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.
10	
11	An attempt has three roles, each a separate run with a separate context:
12	
13	- The **reader** reads the paper and writes the claims file: every finding,
14	  and how each is to be tested, taken from the paper. A second reader checks
15	  it against the paper. Readers never see the dataset's data.
16	- The **author** tests the claims on the dataset. It reads the paper to
17	  understand the claims, but the claims file binds it: it cannot change a
18	  claim's statement, expected values or criterion. A method detail the file
19	  lacks it takes from the paper, citing the passage, and it asks a reader
20	  only when it believes the file misreads the paper.
[... 800 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/spisak-2020-01.yaml; cat questions/spisak-2020.yaml
```

```
Exit code 1
schema_version: 3
id: spisak-2020-01
datasets:
- archive: openneuro
  id: ds002608
  version: 1.0.2
  doi: 10.18112/openneuro.ds002608.v1.0.2
  relation: primary
paper: doi:10.1038/s41467-019-13785-z
date: 2026-12-31
entry: spisak-2020
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-6
    protocol: pilot-20
[... 171 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/spisak-2020/README.md entries/spisak-2020/entry.yaml; ls -la; ls transcripts/spisak-2020; nproc; free -g; df -h .
```

```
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
| Left-out prediction in Study 1, MSE 0.32, 39%, r = 0.63 | Partially reproduced |
| The learning curve suggests the sample was large enough | Reproduced |
| The model keeps 21 of 7503 connections | Not reproduced |
| The four strongest connections | Not reproduced |
| The four explain almost half of the variance | Not reproduced |
| The global grey-matter signal contributes | Not reproduced |
| 16 of 21 connections have bootstrap p < 0.05 | Not reproduced |
[... 143 more lines not kept]
```

**Agent calls Bash**

```bash
wc -l attempts/spisak-2020-01.yaml; sed -n 75,330p attempts/spisak-2020-01.yaml
```

```
755 attempts/spisak-2020-01.yaml
  notebook: reproduce_spisak_2020.ipynb
  output: claim:study1-optimal-hyperparameters
  measured:
  - 150
  - 0.99
  - 0.05
  notes: MSE is 0.385 at the values selected and 0.727 at the paper's. None of the three agrees. On the authors'
    series the Methods' grid gives K 15, ratio 0.1 and alpha 0.01 (MSE 0.3155 against 0.3245 at the paper's values),
    and only the code's short grid gives 25, 0.999 and 0.005. Under the two further registration seeds (registration_seeds.ipynb)
    the grid selects K 10, 0.1, 0.1 and K 180, 0.7, 0.1.
  deviations:
  - FSL and AFNI are not on PyPI, and an entry is installed from a Python lock file only. Their steps (bet, fast,
    flirt BBR, mcflirt, 3dDespike, 3dBandpass) are replaced by the equivalents preproc.py names, and the registration
    to MNI is at 2 mm in place of 1 mm.
  - The 35 participants are those the paper kept, by the authors' own FD. The FD computed here would keep 34,
    shown as a variant.
  - Six CompCor components as in the Methods (fMRI preprocessing). The code has five, shown as a variant.
- claim: fig2b-internal-validation
  outcome: partially_reproduced
[... 237 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 330,900p attempts/spisak-2020-01.yaml; cat transcripts/spisak-2020/author-revise-1-report.md; find executed | head -30
```

```
<persisted-output>
Output too large (30.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/abc7f243-9cd4-4a7b-843a-5da48d0ac69a/tool-results/bc5fgo79d.txt

Preview (first 2KB):
  - 0.455
  - 0.348
  notes: Values are for reading (b), scores centred on the Study 3 mean, with p = 0.027 for MSE and 0.025 for
    r (0.027 to 0.028 and 0.024 to 0.026 over five seeds). Explained variance is out of tolerance (15.05 by scikit-learn's
    form, 10.8 about the Study 3 mean), as is the mean absolute error. Under reading (a) MSE is 0.457 with p =
    0.52, so a match needs the centring. With the code's threshold runs MSE is 0.174, explained variance 16.5%
    and r 0.467. Question for the paper's authors, were the Study 3 scores centred for the numbers printed. This
    tests the authors' processed data, and the model trained on the images has r = -0.12.
  deviations:
  - The paper does not mention the centring of the Study 3 scores. Both readings of the criterion are shown, and
    only (b) matches in part.
  - The 19 participants are reached by counting scrubbed frames as the code does, on series that are already shortened.
    FD alone keeps 22.
- claim: table1-study2-no-confounds
  outcome: not_reproduced
  seed_sensitive: true
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 385,560p attempts/spisak-2020-01.yaml | head -c 22000
```

**Agent calls Bash**

```bash
sed -n 560,755p attempts/spisak-2020-01.yaml | head -c 24000
```

```
and 0.27 for CPT with MPT.
  deviations:
  - Omega total is computed from a one-factor solution written in Python in place of the R package psych.
- claim: suppfig8-shared-component
  outcome: reproduced
  seed_sensitive: true
  notebook: reproduce_spisak_2020.ipynb
  output: claim:suppfig8-shared-component
  measured:
  - 0.745
  - 0.43
  - 0.216
  notes: p of the MPT loading is 0.048 with the criterion's seed 0, and 0.049, 0.052, 0.047 and 0.050 with the
    four further seeds.
- claim: suppfig10-composite-captures-shared-component
  outcome: reproduced
  notebook: reproduce_spisak_2020.ipynb
  output: claim:suppfig10-composite-captures-shared-component
  measured:
  - 0.927
[... 156 more lines not kept]
```

```
- claim: study1-images-link
    agrees: true
    outcome: reproduced
    reason: The best match has the same number for 41/41 series and 41/41 FD traces. Male and female brain volumes
      also fit the table.
    response: No change.
  - claim: study1-motion-exclusions
    agrees: true
    outcome: not_reproduced
    reason: Main excludes 5, not 4. Scrubbed frames average 8.07%, above the 7.81 limit; mean FD 0.083 is in tolerance.
      The authors' FD files give 4, 0.078 and 6.9%, so the failure comes from the mcflirt substitute. The method
      was chosen by comparing three participants with the authors' FD, so it is partly tuned to the target, and
      that comparison is not shown. FSL's public conda channel lists versioned fsl-mcflirt builds. The failure
      should not be read as evidence against the paper.
    response: The cell now shows the FD comparison for the participants looked at (004, 005, 020 and 045; the
      run's transcript shows four) and for the other 37, and the conclusion says that the failure is no evidence
      against the paper. The reason given for the substitutes is corrected; the registry installs an entry from
      a Python lock file only, so the conda builds were not used. The authors' FD files already are mcflirt output
      for all 41.
  - claim: study1-pain-sensitivity-range
[... 176 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/spisak-2020/author-revise-1-report.md; find executed | head -30; cat executed/spisak-2020/*stamp* | head -40; git status --short | head
```

```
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
[... 61 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/spisak-2020; python - <<'E' > $TMPDIR/nb.txt
import json
for f in ['reproduce_spisak_2020.ipynb','registration_seeds.ipynb']:
    nb=json.load(open(f))
    print('#####',f)
    for i,c in enumerate(nb['cells']):
        print(f"=== {i} {c['cell_type']} {c['metadata'].get('tags','')} {c.get('id')}"); print(''.join(c['source']))
E
wc $TMPDIR/nb.txt; echo $TMPDIR; wc -l *.py
```

```
1301 12474 90404 /tmp/claude-1001/nb.txt
/tmp/claude-1001
  440 preproc.py
  564 rpn.py
 1004 total
```

**Agent calls Bash**

```bash
cd  head -c 29000 $TMPDIR/nb.txt
```

```
##### reproduce_spisak_2020.ipynb
=== 0 markdown  c000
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

How the claims are tested, fixed before the first results were seen:
[... 409 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29001 $TMPDIR/nb.txt | head -c 29500
```

```
q[1, 0]:.3f}), r {r_:.3f} (p {p2:.3f}; 95th percentile {q[2, 1]:.3f}, median {q[1, 1]:.3f})")
clock("shuffles with the search")
=== 31 markdown  c031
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
the code's short grid only, as the Methods' grid inside the loop would take 35 times one grid search.
=== 32 markdown  c032
### `fig2a-learning-curve`

[... 381 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +58501 $TMPDIR/nb.txt | head -c 29500
```

```
ficantly associated with any confounder variable.

Source: Table 1, Study 3 rows; Supplementary Table 3; Results, Potential confounds and specificity to pain sensitivity, paragraph 2.
=== 78 code ['claim:table1-study3-no-confounds'] c078
c_ = conf["szeged"].drop("mean FD (beside)")
print("significant at 0.05:", c_.index[c_.p_perm < 0.05].tolist(), "; parametric:", c_.index[c_.p_param < 0.05].tolist(), "; not in the table:", c_.index[c_.n == 0].tolist())
print(conf["szeged"].round(3).to_string())
v = confounders(studies["szeged"]["table"][studies["szeged"]["kept"]], m.predict(studies["szeged"]["X"]), other, "table1-study3-no-confounds", steps=(0,)).drop("mean FD (beside)")
print("Variant, model of the images: significant", v.index[v.p_perm < 0.05].tolist())
=== 79 markdown  c079
**Result: reproduced.** No variable is associated with the predicted score. The largest is days since menses (R2 = 0.338,
n = 10, p = 0.077). Alcohol and education have no values for Study 3, and the paper reports none. With 19 participants
only large effects would be found.
=== 80 markdown  c080
### `table1-studies23-largest-effects`

> In the external samples the predicted score has considerable, though not significant, associations with sex and the MRI to QST delay in Study 2, and with the day of the menstrual cycle in Studies 2 and 3.

Source: Results, Potential confounds and specificity to pain sensitivity, paragraph 2; Table 1.
=== 81 code ['claim:table1-studies23-largest-effects'] c081
[... 423 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +88001 $TMPDIR/nb.txt; ls executed/spisak-2020 -la; cat executed/spisak-2020/.clean-run.json | head -c 1500; sed -n 380,388p attempts/spisak-2020-01.yaml
```

```
under the two seeds, against each other and against the authors' series of the same participant.
=== 4 code ['sanity'] s004
auth = [studies["bochum"]["ts"][i] for i in np.flatnonzero(kept)]
agree = lambda a, b: np.nanmedian(rpn.corr(a.T, b.T))
rows = [dict(id=i, frames=len(s[seeds[0]]), signals=s[seeds[0]].shape[1], between_seeds=agree(s[seeds[0]], s[seeds[1]]),
             **{f"authors, {k}": agree(s[k], b) for k in seeds}) for i, s, b in zip(ids, subjects, auth)]
check = pd.DataFrame(rows)
print("Median over regions of the correlation of the signals (frames x signals: %d x %d)" % (check.frames.iloc[0], check.signals.iloc[0]))
print(check.drop(columns=["frames", "signals"]).round(3).to_string(index=False))
print("\nMedian participant:", check.drop(columns=["id", "frames", "signals"]).median().round(3).to_dict())
=== 5 markdown  s005
## The deciding numbers under each seed

`rpn.key_values` computes them as the main notebook does and `rpn.outcomes_of` applies the criteria. The main notebook prints the same table for
seed 1. The claims on noise and drop-out, the learning curve and the absence of modality bias are not repeated. Nor are the claims that
do not use the registration.
=== 6 code ['registration-seeds'] s006
fds = [s["fd"] for s in subjects]
table = study1[kept].drop(columns=["meanFD", "medianFD", "maxFD", "perc_scrubbed"]).reset_index(drop=True)
table = pd.concat([table, rpn.fd_measures(fds)], axis=1)
[... 48 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; python - <<'E' > $TMPDIR/out.txt
import json
for f in ['reproduce_spisak_2020.ipynb','registration_seeds.ipynb']:
    nb=json.load(open('executed/spisak-2020/'+f))
    print('#####',f)
    for i,c in enumerate(nb['cells']):
        if c['cell_type']!='code': continue
        print(f"=== {i} {c['metadata'].get('tags','')}")
        for o in c['outputs']:
            print(''.join(o.get('text',[])) or ''.join(o.get('data',{}).get('text/plain',[])))
E
wc -c $TMPDIR/out.txt; grep -n "min since" $TMPDIR/out.txt; grep -n "=== 12 \|=== 7 \|=== 8 " -A14 $TMPDIR/out.txt | head -60; grep -n "=== 27" -A60 $TMPDIR/out.txt | head -150
```

```
Fri Jan  1 06:08:36 UTC 2027
74462 /tmp/claude-1001/out.txt
6:[images read and preprocessed: 23.7 min since the start]
247:[grid searches: 28.1 min since the start]
318:[internal validation: 29.5 min since the start]
326:[shuffles with the search: 33.1 min since the start]
349:[learning curves: 35.2 min since the start]
507:[bootstrap: 35.6 min since the start]
842:[pooled tests: 36.2 min since the start]
877:[noise: 38.6 min since the start]
925:[drop-out: 41.5 min since the start]
996:[end: 42.5 min since the start]
1007:[images read and preprocessed: 29.3 min since the start]
1092:[end: 31.4 min since the start]
103:=== 7 ['finding-sidecars']
104-task-rest_bold.json {'Manufacturer': 'Philips', 'SeriesDescription': 't1_mprage_sag_p2_iso_1.0', 'SequenceName': '_tfl3d1_16ns', 'RepetitionTime': 2.5, 'EchoTime': 0.00207, 'InversionTime': 0.9, 'FlipAngle': 9, 'SliceTiming': None}
105-T1w.json {'Manufacturer': 'Philips', 'SeriesDescription': 't1_mprage_sag_p2_iso_1.0', 'SequenceName': '_tfl3d1_16ns', 'RepetitionTime': 2.3, 'EchoTime': 0.00207, 'InversionTime': 0.9, 'FlipAngle': 9, 'SliceTiming': None}
106-Paper, Table 4, Study 1 (Philips): T1 TR 8500 ms, TE 3.9 ms; EPI TR 2500 ms, TE 35 ms, flip 90, interleaved slices.
107-Paper, Table 4, Study 2 (Siemens): T1 TR 2300 ms, TE 2.07 ms.
108-
[... 108 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/spisak-2020/rpn.py | sed -n 150,564p
```

```
def authors_series(paths):
    """Regional series and FD of the authors' own preprocessing; the FD of frame 1 is 0 (connectivity.py)."""
    def one(ts, fd):
        x = pd.read_csv(io.BytesIO(fetch(REPO + ts)), sep="\t").to_numpy(float)
        f = pd.read_csv(io.BytesIO(fetch(REPO + fd)), sep="\t").to_numpy(float).ravel()
        return x, np.r_[0, f]
    got = Parallel(n_jobs=16, prefer="threads")(delayed(one)(a, b) for a, b in zip(paths["ts"], paths["fd"]))
    return [g[0] for g in got], [g[1] for g in got]


# ------------------------------------------------------------------ features and model

def regions():
    """The 123 signals in the authors' column order: the mean grey matter, then MIST parcels by module."""
    order = repo_csv("data/atlas_relabeled.tsv", sep="\t")[["index", "labels", "modules"]]
    names = repo_csv("data/atlas/MIST/Parcel_Information/MIST_122.csv", sep=";").set_index("roi")["name"]
    r = pd.DataFrame(dict(mist=np.r_[0, order["index"]], label=["mean_GM"] + order["labels"].tolist(),
                          module=["mean_GM"] + order["modules"].tolist()))
    r["name"] = ["mean grey-matter signal"] + [names[i] for i in order["index"]]
    return r
[... 393 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "SEEDS\|^def \|more_seeds" -A2 entries/spisak-2020/preproc.py; sed -n 330,440p entries/spisak-2020/preproc.py; grep -n "registration_seeds" $TMPDIR/out.txt; sed -n "$(grep -n '##### registration' $TMPDIR/out.txt | cut -d: -f1),\$p" $TMPDIR/out.txt
```

```
26:SEEDS = (1, 1001, 2001)  # of ANTs; the first, a standard choice, decides the outcomes
27-
28-DATASET, TAG = "ds002608", "1.0.2"  # doi:10.18112/openneuro.ds002608.v1.0.2
--
36:def list_files():
37-    """Files of the pinned snapshot: name, size, id and versioned address."""
38-    q = f'{{ snapshot(datasetId: "{DATASET}", tag: "{TAG}") {{ files(recursive: true) {{ filename size annexed id urls }} }} }}'
--
45:def open_nifti(url):
46-    """A NIfTI image read into memory, in the closest canonical (RAS) orientation."""
47-    b = fetch(url)
--
52:def standard_images():
53-    """The MNI152 template, brain, ventricle mask and MIST parcellation kept in the authors' repository."""
54-    p = dict(head="data/standard/MNI152_T1_2mm.nii.gz", brain="data/standard/MNI152_T1_2mm_brain.nii.gz",
--
62:def to_ants(data, affine):
63-    """An ANTs image (which counts in LPS) from an array and a RAS affine."""
64-    import ants
--
[... 316 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import yaml
c=yaml.safe_load(open('claims/spisak-2020.yaml'))
for k in c['claims']:
    if k['id'] in ('fig2a-learning-curve','rpn-four-strongest-connections','supp-table4-bootstrap-weights','rpn-21-connections','suppfig13-no-modality-bias','suppfig14-robust-to-noise','suppfig15-robust-to-dropout','fig2b-internal-validation','rpn-links-per-node','study1-optimal-hyperparameters','table1-study1-no-confounds','rpn-four-strongest-half-of-variance','rpn-global-signal'): print(k['id'],'\n  ',k.get('expected'),'\n  ',k.get('criterion'),'\n')
E
python - <<'E'
import json,glob
for f in glob.glob('schemas/*attempt*'):
    d=json.load(open(f)) if f.endswith('json') else None
    print(f); 
    if d: 
        print(json.dumps(d['properties']['verifications'],indent=1)[:5000])
E
ls schemas; sed -n 1,400p transcripts/spisak-2020/verifier-1-report.md | grep -n "0.525\|40 \|simul\|30%"
```

```
fig2b-internal-validation 
   [{'quantity': 'mean squared error of the left-out predictions', 'value': 0.316, 'tolerance': 0.032, 'unit': 'a.u. squared'}, {'quantity': 'explained variance', 'value': 39.2, 'tolerance': 3.9, 'unit': '%'}, {'quantity': "Pearson's r of predicted and observed scores", 'value': 0.63, 'tolerance': 0.063}, {'quantity': 'mean absolute error (Supplementary Table 1)', 'value': 0.271, 'tolerance': 0.027, 'unit': 'a.u.'}] 
   Preprocessing, features and score as in the header. Pipeline as in the Methods (Predictive model training and validation) and model.py, RobustScaler, SelectKBest(f_regression), ElasticNet with max_iter 100000. The hyperparameters are those chosen by the leave-one-out grid search over all 35 participants; the pipeline with those values is then refitted in a leave-one-out loop to predict each left-out participant (scripts/predict.py, evaluate_crossval_prediction). So scaling and feature selection are inside the loop, while the choice of hyperparameters is not. The Methods call the grid search itself the internal validation, which agrees with the code. A nested search, which model.py offers and train_model.py switches off, is shown as a variant. If the grid search selects other values than the paper's, the result at the paper's values is shown as a variant too. Explained variance has two readings, (a) 1 - MSE / mean squared deviation of the observed scores from their mean, as model.py prints first; (b) scikit-learn's explained_variance_score, which it also prints. p-values from the mlxtend test of the header, with -MSE, -MAE and r as statistics. Reproduced when MSE, explained variance and r are within tolerance and the permutation p-values of MSE and r are below 0.05; partially reproduced when both p-values are below 0.05 with r positive but a value is out of tolerance; not reproduced otherwise. MAE is reported beside them. 

study1-optimal-hyperparameters 
   [{'quantity': 'number of pre-selected features K', 'value': 25, 'to
[... 164 more lines not kept]
```

**Agent calls Bash**

```bash
cd  P=executed/spisak-2020/.venv/bin/python; ls $P; cd entries/spisak-2020 && timeout 300 ../../$P - <<'E'
import preproc, rpn, json
f=preproc.list_files()
for n in ('README','dataset_description.json','CHANGES'): print('---',n); print(rpn.fetch(f[n]['urls'][0]).decode())
t=rpn.load_table('bochum'); print(t[['ID','Excluded','exclusion_crit']][t.Excluded==1] if 'Excluded' in t else t.columns.tolist())
E
sed -n 1,150p rpn.py; sed -n 1,35p preproc.py; cd ../..; git status --short | grep -v '^??'; grep -n "verifications" -A12 attempts/*.yaml | grep -n "findings:" | head; grep -ln "findings:" attempts/*.yaml | head -0; grep -n "finding:" attempts/*.yaml | head -5
```

```
executed/spisak-2020/.venv/bin/python
--- README
OpenNeuro curator note: This dataset was previously accessible at ds001900. The dataset was reuploaded due to privacy considerations. 

This dataset is referred to as "Study1" in the RPN-signature paper (see below) and was used for the model training and internal validation.

Paper:
T. Spisak et al, Pain-free resting-state functional brain connectivity predicts individual pain sensitivity, under review, 2019.

Webpage: https://spisakt.github.io/RPN-signature
--- dataset_description.json
{
    "Name": "RPN-signature_Study1",
    "License": "CC0",
    "Authors": [
        "Tamas Spisak",
        "Balint Kincses",
        "Frederik Schlitt",
        "Matthias Zunhammer",
        "Tobias Schmidt-Wilcke",
[... 219 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/edit_helper.py <<'E'
p='entries/spisak-2020/rpn.py'; s=open(p).read()
def sub(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
sub('''def key_values(X, y, regs, table, others):''','''def key_values(X, y, regs, table, others, grid=None):''')
sub('''    features of Studies 2 and 3. Permutation seed 0 or the claim's own, as in the main notebook."""''','''    features of Studies 2 and 3; `grid` the result of `grid_predictions(X, y)` if there is one. Permutation seed 0 or
    the claim's own, as in the main notebook."""''')
sub('''    grid = grid_predictions(X, y)
    best, _, mse''','''    grid = grid_predictions(X, y) if grid is None else grid
    best, _, mse''')
sub('''    out["connections"], out["links per node"] = len(w), 2 * len(w) / len(nodes)
''','''    out["connections"], out["links per node"] = len(w), 2 * len(w) / len(nodes)
    out["links per node, without grey matter"] = (2 * len(w) - ((w.a == 0) | (w.b == 0)).sum()) / len(nodes - {0})
''')
sub('''three(near(v["links per node"], 1.2, 0.12), False)''','''three(near(v["links per node"], 1.2, 0.12) or near(v["links per node, without grey matter"], 1.2, 0.12), False)''')
sub('''    present = [v[f"weight {a}-{b}"] for a, b in PAPER_FOUR]
    o["rpn-four-strongest-connections: pairs present"] = sum(x != 0 for x in present)
''','''    got, tol = [v[f"weight {a}-{b}"] for a, b in PAPER_FOUR], (0.11, 0.125, 0.17, 0.13)
    signs = all(np.sign(x) == np.sign(c) for x, c in zip(got, PAPER_FOUR.values()))
    o["rpn-four-strongest-connections"] = three(signs and v["the four are the strongest"] == "yes" and all(near(x, c, t) for x, c, t in zip(got, PAPER_FOUR.values(), tol)), signs)
''')
sub('''    for k, v in zip("abc", share_of(''','''    out["the four are the strongest"] = "yes" if set(w.feature[:4]) == {feature_of(a, b, regs) for a, b in PAPER_FOUR} else "no"
    for k, v in zip("abc", share_of(''')
sub('''# ------------------------------------------------------------------ the image-based claims for one set of features
''','''def noisy_features_r(x, y, form, levels, reps, seed):
    """Mean correlation with noise on the features, and on the prediction (the reference), at each weight.

    Supplementary Note 2, Step 1, as its code does it (criterion of suppfig14, reading b)."""
    f, w, b = form
    rng, x = np.random.RandomState(seed), x[:, f]
    mu, sd = x.mean(0), x.std(0)
    base = x @ w + b
    out, ref = np.empty((len(levels), reps)), np.empty((len(levels), reps))
    for i, lv in enumerate(levels):
        for k in range(reps):
            out[i, k] = np.corrcoef(y, (x + lv * rng.normal(mu, sd, x.shape)) @ w)[0, 1]
            ref[i, k] = np.corrcoef(y, base + lv * rng.normal(base.mean(), base.std(), len(base)))[0, 1]
    return out.mean(1), ref.mean(1)


def dropped_connections_r(x, y, form, seed, reps=50):
    """Mean correlation with 0 to 21 of the model's connections set to zero (criterion of suppfig15, reading b)."""
    f, w, b = form
    rng, x = np.random.RandomState(seed), x[:, f]
    out = np.full((22, reps), np.nan)
    for i in range(min(22, len(f) + 1)):
        for k in range(reps):
            u = w.copy()
            u[rng.choice(len(f), i, replace=False)] = 0
            if u.any():
                out[i, k] = np.corrcoef(y, x @ u)[0, 1]
    return np.nanmean(out, 1)


def last_above(v):
    """The largest number dropped up to which every mean is above 0.206."""
    bad = np.flatnonzero(~(v > 0.206))
    return int(bad[0] - 1) if len(bad) else len(v) - 1


def modality_bias(df, seed, n=1000):
    """Share of simulated scores that correlate less with each threshold than the prediction (Supplementary Note 1, Q4)."""
    rng = np.random.RandomState(seed)
    s, r = df.score.to_numpy(), np.corrcoef(df.score, df.prediction)[0, 1]
    e = rng.normal(size=(n, len(s)))
    c0 = s - s.mean()
    e = e - e.mean(1, keepdims=True)
    e = e - (e @ c0 / (c0 @ c0))[:, None] * c0
    sim = r * e.std(1, ddof=1)[:, None] * s + e * s.std(ddof=1) * np.sqrt(1 - r**2)
    out = {"r with composite": r}
    for k in ("HPT", "CPT", "MPT"):
        obs, null = np.corrcoef(df[k], df.prediction)[0, 1], corr(sim, df[k].to_numpy()[None])
        out[k] = ((null < obs) if k == "CPT" else (null > obs)).mean()
    return out


NOISE_LEVELS = np.linspace(0, 4, 10)  # criterion of suppfig14


def scrubbed_others(studies):
    """Scrubbed series of the participants kept in Studies 2 and 3, one list."""
    return [drop_frames(studies[s]["ts"][i], studies[s]["fd"][i]) for s in ("essen", "szeged") for i in np.flatnonzero(studies[s]["kept"])]


# ------------------------------------------------------------------ the image-based claims for one set of features
''')
sub('''def outcomes_of(v):''','''def more_values(X, y, series, fds, table, studies, grid):
    """The same for the learning curve, the absence of modality bias, noise and drop-out, which `key_values` leaves out.

    `series` and `fds` are those X was computed from. Seeds as in the main notebook's first run of each claim."""
    others, out = pooled_others(studies), {}
    best = best_of(grid, y)[0]
    left = grid[K_GRID.index(best["k"]), L1_GRID.index(best["l1_ratio"]), ALPHA_GRID.index(best["alpha"])]
    m = make_model(**PAPER_PARAMS).fit(X, y)
    form = linear_form(m)
    # modality bias (seed 1 in the criterion)
    first = pd.DataFrame(dict(HPT=table.HPT, CPT=table.CPT, MPT=table.MPT_log_geom, score=table.score, prediction=left))
    df = pd.concat([first] + [o["pool"].assign(prediction=m.predict(o["X"])) for o in others.values()]).dropna()
    for k, v in modality_bias(df, 1).items():
        out["bias, " + (k if k.startswith("r ") else "p of " + k)] = v
    # noise, drop-out and the learning curve
    ser = [drop_frames(s, f) for s, f in zip(series, fds)] + scrubbed_others(studies)
    x = np.vstack([X] + [o["X"] for o in others.values()])
    obs = np.concatenate([np.asarray(y)] + [o["pool"].score.to_numpy() for o in others.values()])
    nodes = np.unique(np.r_[PAIRS[0][form[0]], PAIRS[1][form[0]]])
    jobs = [delayed(learning_curve)(X, y, best, [20, 35], 10, seed("fig2a-learning-curve"))]
    jobs += [delayed(noisy_series_r)(ser, obs, form, NOISE_LEVELS[i], 100, [0, i]) for i in range(1, 10)]
    jobs += [delayed(dropped_regions_r)(ser, obs, form, nodes, i, 50, [0, i]) for i in range(22)]
    got = Parallel(n_jobs=4)(jobs)
    c = got[0]
    out["test error at 20"], out["test error at 35"] = c.test
    out["gap at 20"], out["gap at 35"] = c.test - c.train
    features_, ref = noisy_features_r(x, obs, form, NOISE_LEVELS, 100, 0)
    out["noise, weights above reference, (a) series"] = int((np.array([g.mean() for g in got[1:10]]) > ref[1:]).sum())
    out["noise, weights above reference, (b) features"] = int((features_[1:] > ref[1:]).sum())
    for k, v in (("(a) regions", np.array([np.nanmean(g) for g in got[10:]])), ("(b) connections", dropped_connections_r(x, obs, form, 0))):
        out[f"drop-out, last above 0.206, {k}"], out[f"drop-out, r at 19, {k}"], out[f"drop-out, r at 0, {k}"] = last_above(v), v[19], v[0]
    return out


def more_outcomes(v):
    """The outcome each criterion gives for the numbers of `more_values`."""
    three = lambda full, part: "reproduced" if full else "partially_reproduced" if part else "not_reproduced"
    lower, smaller = v["test error at 35"] < v["test error at 20"], v["gap at 35"] < v["gap at 20"]
    above = max(v[f"noise, weights above reference, {k}"] for k in ("(a) series", "(b) features"))
    # "up to one within tolerance of 19" is up to 18 or more
    drop = any(v[f"drop-out, last above 0.206, {k}"] >= 18 and v[f"drop-out, r at 19, {k}"] < v[f"drop-out, r at 0, {k}"] for k in ("(a) regions", "(b) connections"))
    return {"fig2a-learning-curve": three(lower and smaller, lower or smaller),
            "suppfig13-no-modality-bias": three(all(v[f"bias, p of {k}"] >= 0.05 for k in ("HPT", "CPT", "MPT")), False),
            "suppfig14-robust-to-noise": three(above == 9, above >= 5), "suppfig15-robust-to-dropout": three(drop, False)}


def outcomes_of(v):''')
open(p,'w').write(s)
p='entries/spisak-2020/preproc.py'; s=open(p).read()
sub("SEEDS = (1, 1001, 2001)  # of ANTs; the first, a standard choice, decides the outcomes","SEEDS = (1, 1001, 2001, 3001, 4001)  # of ANTs; the first, a standard choice, decides the outcomes")
open(p,'w').write(s)
E
python $TMPDIR/edit_helper.py; grep -n "choosen\|few participants\|before" entries/spisak-2020/preproc.py | head
cat > $TMPDIR/auth.py <<'E'
import os,sys,time
for v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS"): os.environ[v]="1"
sys.path.insert(0,'entries/spisak-2020')
import preproc, rpn, numpy as np, pandas as pd
import warnings; warnings.filterwarnings("ignore",category=RuntimeWarning)
st=rpn.load_studies(); k=st['bochum']['kept']; y=st['bochum']['table'].score[k].to_numpy(); Xa=st['bochum']['X']
t0=time.time(); g=rpn.grid_predictions(Xa,y); print('grid',time.time()-t0)
short=[20,25,30,35,40,45,50,60,70,80]
# timing and check of helper on authors' series
t0=time.time(); idx=np.flatnonzero(k)
mv=rpn.more_values(Xa,y,[st['bochum']['ts'][i] for i in idx],[st['bochum']['fd'][i] for i in idx],st['bochum']['table'][k].reset_index(drop=True),st,g)
print(pd.Series(mv).to_string()); print(rpn.more_outcomes(mv)); print('more',time.time()-t0,flush=True)
p=g[rpn.K_GRID.index(25),6,1]; print('S1 MAE',np.abs(y-p).mean(),np.median(np.abs(y-p)))
def best(v):
    q=rpn.grid_predictions(Xa,v,ks=short,l1s=[0.999]); b=rpn.best_of(q,v,ks=short,l1s=[0.999])[0]
    q=q[short.index(b["k"]),0,rpn.ALPHA_GRID.index(b["alpha"])]; return ((v-q)**2).mean(),np.corrcoef(v,q)[0,1]
o=best(y); allz=[]
for s in rpn.SEED_STEPS:
    t0=time.time(); rng=np.random.default_rng(rpn.seed("fig2b-internal-validation",1+s))
    z=np.array([best(rng.permutation(y)) for _ in range(100)]); allz.append(z)
    print(s,(1+(z[:,0]<=o[0]).sum())/101,(1+(z[:,1]>=o[1]).sum())/101,time.time()-t0,flush=True)
z=np.concatenate(allz); print('all',(1+(z[:,0]<=o[0]).sum())/501,(1+(z[:,1]>=o[1]).sum())/501,np.percentile(z,[5,50,95],axis=0))
E
date -u; time executed/spisak-2020/.venv/bin/python $TMPDIR/auth.py; date -u
```

```
16:# digit. Both are held to what every x86-64 processor with AVX2 has. This works only if it is set before numpy loads.
297:    the matrix from functional to anatomical world coordinates (RAS), and the cost before and after."""
Fri Jan  1 06:10:13 UTC 2027
grid 38.179404973983765
bias, r with composite                           0.474666
bias, p of HPT                                   0.921000
bias, p of CPT                                   0.658000
bias, p of MPT                                   0.081000
test error at 20                                 0.326269
test error at 35                                 0.099968
gap at 20                                        0.318821
gap at 35                                        0.072499
noise, weights above reference, (a) series       0.000000
noise, weights above reference, (b) features     9.000000
drop-out, last above 0.206, (a) regions         21.000000
drop-out, r at 19, (a) regions                   0.347591
drop-out, r at 0, (a) regions                    0.672051
drop-out, last above 0.206, (b) connections     19.000000
drop-out, r at 19, (b) connections               0.296172
drop-out, r at 0, (b) connections                0.672051
[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
grep -m1 "model name" /proc/cpuinfo; cat > $TMPDIR/two.py <<'E'
import os,sys,time
for v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS"): os.environ[v]="1"
sys.path.insert(0,'entries/spisak-2020')
import preproc, rpn, numpy as np
t=time.time(); regs=rpn.regions(); s=preproc.run_all([4,20],regs.mist.to_numpy()[1:],n_jobs=2)
st=rpn.load_studies()['bochum']; ids=st['table'].ID.tolist()
z=lambda x:(x-x.mean(0))/(x.std(0)+1e-12)
for i,o in zip([4,20],s):
    b=st['ts'][ids.index(i)]; a=o['series']
    print(i,round((z(a)*z(b)).mean(),3),round(np.nanmedian(rpn.corr(a.T,b.T)),3),round(o['fd'].mean(),3),round(o['fd_ls'].mean(),3),{k:(round(v,3) if isinstance(v,float) else v) for k,v in o['info'].items() if k in('gm_voxels','noise_voxels','mni_r','bbr_start','bbr_end','brain_ml')})
print(time.time()-t)
E
executed/spisak-2020/.venv/bin/python $TMPDIR/two.py; grep -nE "^ +(4|20) " $TMPDIR/out.txt | head -4; sed -n 8,20p $TMPDIR/out.txt; grep -n "=== 15" -A3 $TMPDIR/out.txt
```

**Agent calls Bash**

```bash
sed -n "$(grep -n '=== 69' $TMPDIR/out.txt | cut -d: -f1),+55p" $TMPDIR/out.txt; grep -n "median MPT\|=== 106" -A60 $TMPDIR/out.txt | tail -62 | head -70; sed -n 318,330p $TMPDIR/out.txt
```

```
model name	: AMD EPYC 9V45 96-Core Processor
entries/spisak-2020/rpn.py:283: RuntimeWarning: invalid value encountered in divide
  return (x * y).sum(-1) / np.sqrt((x**2).sum(-1) * (y**2).sum(-1))
4 0.838 0.869 0.1 0.124 {'gm_voxels': 24909, 'noise_voxels': 2390, 'mni_r': np.float64(0.849), 'bbr_start': np.float32(0.54298675), 'bbr_end': np.float32(0.3697201), 'brain_ml': 1474.298}
20 0.831 0.85 0.117 0.153 {'gm_voxels': 25765, 'noise_voxels': 3117, 'mni_r': np.float64(0.853), 'bbr_start': np.float32(0.42888173), 'bbr_end': np.float32(0.32122883), 'brain_ml': 1507.122}
73.21734738349915
16:  4   1474.30      24909          2390      0         2   0.85       0.54     0.37       1.13
32: 20   1507.12      25765          3117      0        10   0.85       0.43     0.32       1.13
151:  4 0.899    0.161     0.838        0.084            0.869          0             1 0.869    0.100             0.124       0.092
167: 20 0.943    0.281     0.831        0.096            0.850          0             0 0.818    0.117             0.153       0.112
=== 4 ['sanity']
EPI shapes: {(80, 80, 40, 200): 41}
EPI voxel (mm) and TR (s): {(3.0, 3.0, 3.3, 2.5): 41}
T1 shapes: {(240, 240, 220): 41}
Distinct image checksums: 82 of 82 images
Largest correlation of the grey-matter signal between two participants: 0.42

 id  brain_ml  gm_voxels  noise_voxels  empty  smallest  mni_r  bbr_start  bbr_end  gm_wm_epi
  4   1474.30      24909          2390      0         2   0.85       0.54     0.37       1.13
  5   1606.20      27429          2548      0         4   0.84       0.49     0.37       1.08
[... 7 more lines not kept]
```

```
=== 69 ['claim:fig2c-external-validation-study2']
                      main: model of the authors' series the same, code's thresholds model of the images
MSE                                             0.523666                    0.535374            0.768546
EV_sklearn                                     17.759734                   18.035705          -10.888203
EV                                             11.294965                   13.421886          -30.185893
EV about Study 1 mean                          23.524731                   23.213598           -12.23716
r                                               0.429275                    0.430259              0.0836
MAE                                             0.579125                    0.587939            0.721906
medianAE                                        0.585222                    0.560157            0.694021
p_MSE                                             0.0217                      0.0199              0.5088
p_MSE_range                                0.0184-0.0226               0.0168-0.0214       0.5088-0.5173
p_r                                               0.0037                      0.0036              0.3091
p_r_range                                  0.0033-0.0038               0.0034-0.0040       0.3054-0.3105

=== 72 ['claim:fig2d-external-validation-study3']
                      (a) as in the Methods (b) centred on Study 3 (a) code's thresholds (b) code's thresholds (b) model of the images
MSE                                   0.457                  0.178                 0.444                 0.174                   0.303
EV_sklearn                           15.053                 15.053                16.528                16.528                 -50.402
EV                                 -128.209                 10.821              -124.081                12.254                 -51.315
EV about Study 1 mean               -12.904                 10.854               -12.208           
[... 110 more lines not kept]
```

**Agent**

This machine gives the same values, on an AMD EPYC 9V45. Now the notebook edits.

**Agent calls Bash**

```bash
cat > $TMPDIR/edit_nb.py <<'E'
import json,copy
p='entries/spisak-2020/rpn.py'; s=open(p).read()
a='''learning_curve)(X, y, best, [20, 35], 10,'''; assert s.count(a)==1
s=s.replace(a,'''learning_curve)(X, y, best, LEARNING_SIZES, 10,''')
a='''    c = got[0]
    out["test error at 20"], out["test error at 35"] = c.test
    out["gap at 20"], out["gap at 35"] = c.test - c.train
'''; assert s.count(a)==1
s=s.replace(a,'''    c, gap = got[0], got[0].test - got[0].train
    out["test error at 20"], out["test error at 35"] = c.test.iloc[0], c.test.iloc[-1]
    out["gap at 20"], out["gap at 35"] = gap.iloc[0], gap.iloc[-1]
''')
s=s.replace('''NOISE_LEVELS = np.linspace(0, 4, 10)  # criterion of suppfig14
''','''NOISE_LEVELS = np.linspace(0, 4, 10)  # criterion of suppfig14
LEARNING_SIZES = [20, 22, 24, 26, 28, 30, 32, 34, 35]  # criterion of fig2a
''')
open(p,'w').write(s)

P='entries/spisak-2020/reproduce_spisak_2020.ipynb'
nb=json.load(open(P)); C=nb['cells']
def sub(i,*prs):
    t=''.join(C[i]['source'])
    for a,b in prs:
        assert t.count(a)==1,(i,t.count(a),a); t=t.replace(a,b)
    C[i]['source']=t.splitlines(True)
def cut(i,start,end,new):
    t=''.join(C[i]['source']); a=t.index(start); b=t.index(end,a); C[i]['source']=(t[:a]+new+t[b:]).splitlines(True)

sub(0,("How the claims are tested, fixed before the first results were seen:","How the claims are tested:"))
cut(0,"**Revised after the first verification.**","| Claim | Data |",'''**Revised after the first verification.** The registrations amplify rounding differences. The first version of this analysis,
with the same code and the same seed of ANTs, gave different numbers on two machines. That version is not run here. Three things changed:

- the processor kernels of OpenBLAS and numpy are fixed (`preproc.py`), so that machines should agree;
- to make room for more seeds, the rigid start of the EPI registration uses the T1 at 2 mm in place of 1 mm, and empty space is cropped before segmentation and
  registration;
- two more notebooks, `registration_seeds.ipynb` and `registration_seeds_2.ipynb`, repeat the registrations with four more seeds and apply the criteria to each.

The change of preprocessing moved several outcomes of Study 1. The outcomes below are those of the first seed, and some of them differ under
the other seeds. What the images say about single connections should be read with that in mind.

''')
sub(8,('print("participants.tsv present:"','''for name in ("README", "dataset_description.json"):
    print(f"\\n{name}:\\n" + rpn.fetch(files[name]["urls"][0]).decode().strip())
print("\\nparticipants.tsv present:"'''))
C[9]['source']=(''.join(C[9]['source'])+'''
marked = rpn.load_table("bochum").query("Excluded == 1")  # the authors' table, from their repository
print("Marked as excluded in the authors' table:", dict(zip(marked.ID, marked.exclusion_crit)))
print("Files of the dataset that name an exclusion:", [n for n in ("README", "CHANGES", "dataset_description.json") if b"exclu" in rpn.fetch(files[n]["urls"][0]).lower()])''').splitlines(True)
sub(18,("chosen over exact least squares by comparing FD with the authors' in a few participants, before any exclusion was counted, so","chosen over exact least squares by comparing FD with the authors' in a few participants, so"))
sub(28,('''Only the
short grid in the code, with the ratio fixed at 0.999, gives 25 and 0.005 on those series.''','''The
code's exhaustive grid gives K = 25 and alpha 0.005 there with a ratio of 0.5, and only the code's short grid, with the ratio fixed at 0.999, gives
all three of the paper's values.'''))
cut(30,"def searched_again",'clock("shuffles','''def searched_again(x, yy, steps, rounds=100):
    """p-values that repeat the choice of hyperparameters (short grid) for every shuffle of the scores, by seed and pooled."""
    def best(v):
        g_ = rpn.grid_predictions(x, v, ks=short, l1s=[0.999])
        b_ = rpn.best_of(g_, v, ks=short, l1s=[0.999])[0]
        q = g_[short.index(b_["k"]), 0, rpn.ALPHA_GRID.index(b_["alpha"])]
        return ((v - q) ** 2).mean(), np.corrcoef(v, q)[0, 1]
    seen_, null = best(yy), {}
    for s in steps:
        rng = np.random.default_rng(rpn.seed("fig2b-internal-validation", 1 + s))
        null[s] = np.array([best(rng.permutation(yy)) for _ in range(rounds)])
    if len(steps) > 1:
        null["all"] = np.concatenate(list(null.values()))
    return seen_, null

for name, steps in (("main", (0,)), ("authors' series", rpn.SEED_STEPS)):
    (mse_, r_), null = searched_again(*sets[name], steps)
    print(f"\\n{name}, short grid, search repeated in the shuffles: observed MSE {mse_:.3f}, r {r_:.3f}")
    print(pd.DataFrame({s: {"shuffles": len(v), "p_MSE": (1 + (v[:, 0] <= mse_).sum()) / (len(v) + 1), "p_r": (1 + (v[:, 1] >= r_).sum()) / (len(v) + 1),
                            "MSE, 5th pct": np.percentile(v[:, 0], 5), "MSE, median": np.median(v[:, 0]), "r, 95th pct": np.percentile(v[:, 1], 95), "r, median": np.median(v[:, 1])}
                        for s, v in null.items()}).T.round(3).to_string())
''')
cut(31,"These p-values are too small","The authors' series at the paper's",'''These p-values are too small, and the result from the images is weaker than the outcome suggests. The hyperparameters are
chosen on the same left-out errors that are then reported, as in the paper, and the permutation test does not repeat that choice. When it is
repeated for each of 100 shuffles of the scores, on the code's short grid, shuffled scores are predicted as well as the real ones: that grid gives MSE 0.480 and r 0.325 on
the real scores, with p 0.485 and 0.505. The values reported above come from the larger grid of the Methods, which was not searched again in the shuffles. They too lie inside the range of the
shuffles on the short grid (MSE 0.385 against a 5th percentile of 0.327, r 0.540 against a 95th percentile of 0.637). With the choice inside the loop MSE is 0.678 and r 0.02, and at the
paper's hyperparameters MSE is 0.727 and r -0.01. So the images as preprocessed here give no evidence of prediction beyond what the search itself produces.

''')
sub(31,('''With the search repeated in the shuffles their p is 0.079 for MSE and 0.109 for r, on 100 shuffles. Their''','''With the search repeated in the shuffles their p is 0.079 for MSE and 0.109 for r under the claim's seed, 0.020 to 0.109 and 0.040 to 0.129 over five seeds of
100 shuffles, and 0.058 and 0.080 over all 500. So these two tests disagree on how strong the evidence is once the search is counted. Their'''))
C[72]['source']=(''.join(C[72]['source'])+'''

# the mean absolute errors of Supplementary Table 1 beside the mean and the median of the absolute errors, authors' series
left_ = grids["authors' series"][at(rpn.PAPER_PARAMS)]
errors = {"Study 1": (0.271, np.abs(y - left_).mean(), np.median(np.abs(y - left_)))}
for s, label, paper_, centre in (("essen", "Study 2", 0.553, False), ("szeged", "Study 3, centred", 0.248, True)):
    for which, col in (("Methods' thresholds", "score"), ("code's thresholds", "score_code")):
        e_ = external(s, a, col, centre)
        errors[f"{label}, {which}"] = (paper_, e_["MAE"], e_["medianAE"])
print("\\nAbsolute errors, authors' series:\\n" + pd.DataFrame(errors, index=["paper's MAE", "mean", "median"]).T.round(3).to_string())''').splitlines(True)
sub(73,("threshold runs all values fit (0.174, 16.5%, 0.467).","threshold runs MSE, explained variance and r all fit (0.174, 16.5%, 0.467), and the mean absolute error does not (0.335 against 0.248). The median absolute error there is 0.254."))
sub(95,("The predictions hold in Study 1 (r = 0.56 with the composite) and not in Studies 2 and 3 (0.08 and -0.12), where the","The prediction correlates with the composite at 0.56 in Study 1, which is no more than the search for hyperparameters finds in shuffled scores (`fig2b-internal-validation`), and at 0.08 and -0.12 in Studies 2 and 3, where the"))
cut(97,"def bias(",'print("main, by seed',"bias = rpn.modality_bias\n")
t=''.join(C[97]['source']); C[97]['source']=t.replace("bias = rpn.modality_bias\n","").replace("bias(","rpn.modality_bias(").splitlines(True)
cut(100,"def inputs(n)","data = {n: inputs(n)",'''def inputs(n):
    """Scrubbed series, features and model for the three studies, Study 1 from the images or the authors' series."""
    ser = [rpn.drop_frames(s, f) for s, f in (zip(pick(own, kept), pick(fd_own, kept)) if n == "main" else zip(pick(ts_auth, kept), pick(fd_auth, kept)))]
    return ser + rpn.scrubbed_others(studies), np.vstack([sets[n][0], studies["essen"]["X"], studies["szeged"]["X"]]), rpn.linear_form(fitted[n])

''')
sub(100,("levels = np.linspace(0, 4, 10)","levels = rpn.NOISE_LEVELS"),("noise_features(data[n][1], data[n][2], s)","rpn.noisy_features_r(data[n][1], obs, data[n][2], levels, 100, s)"))
cut(103,"def drop_connections","runs = [","")
sub(103,("drop_connections(data[n][1], data[n][2], s)","rpn.dropped_connections_r(data[n][1], obs, data[n][2], s)"),("{last_above(reg)}","{rpn.last_above(reg)}"),("{last_above(con)}","{rpn.last_above(con)}"))
C[105]['source']='''## The same numbers in the form of the notebooks on the registration seeds

`registration_seeds.ipynb` and `registration_seeds_2.ipynb` repeat the registrations with two more seeds of ANTs each, four in all, and print this table for
each. They cover the claims that use the registration of the images. `rpn.outcomes_of` and `rpn.more_outcomes` apply the criteria. Several criteria have no rule for a partial outcome. For the
bootstrap the criterion has no outcome rule at all beyond its expected value, and the table says whether the count is in tolerance.'''.splitlines(True)
C[106]['source']='''v1 = rpn.key_values(X, y, regs, main_table[kept].reset_index(drop=True), rpn.pooled_others(studies), grid=grids["main"])
v2 = rpn.more_values(X, y, pick(own, kept), pick(fd_own, kept), main_table[kept].reset_index(drop=True), studies, grids["main"])
print("ANTs seed", preproc.SEEDS[0])
print(pd.Series({k: round(float(v), 4) if not isinstance(v, str) else v for k, v in {**v1, **v2}.items()}).to_string())
print()
print(pd.Series({**rpn.outcomes_of(v1), **rpn.more_outcomes(v2)}).to_string())
clock("end")'''.splitlines(True)
sub(107,("`registration_seeds.ipynb` gives the outcomes of the claims on the images under two more seeds of the registration.","`registration_seeds.ipynb` and `registration_seeds_2.ipynb` give the outcomes of the claims that use the registration of the images under four more seeds of it. The attempt\nrecord gives the values under each and marks the outcomes that are not the same under all five."),
 ("What the two routes show together. From the authors' regional series the paper's model, weights and predictions in\nStudies 2 and 3 come out as printed or close to it.","What the two routes show together. From the authors' regional series, at the paper's hyperparameters, the paper's weights and its predictions in\nStudies 2 and 3 come out as printed or close to it. The grid of the Methods does not select those hyperparameters there."),
 ("are others, and the left-out prediction in Study 1 is no better than the same search finds in shuffled scores.","are others, and the left-out prediction in Study 1 is no better than what a search on the code's short grid finds in shuffled scores. The search on the Methods' grid was not repeated in the shuffles."),
 ("- It holds images only. The pain thresholds and every other measure of the paper are missing from it, with no\n  pointer to the repository that has them.","- It holds images only. The pain thresholds and every other measure of the paper are missing from it. Its README names the paper and the\n  project's web page, and does not say that the measures are missing or where they are."),
 ("- The code scrubs the Study 3 series by FD, although the published series are already shortened, and so\n  removes frames at the wrong positions and counts 8 exclusions where FD alone gives 5.","- The code scrubs the Study 3 series by FD, although the published series are already shorter than their FD. Positions in the two then no longer\n  correspond, which suggests that it removes other frames than those with high FD. It counts 8 exclusions where FD alone gives 5."),
 ("code's short grid in 100 shuffles, the authors' own series give p = 0.079 for MSE and 0.109 for r.","code's short grid, the authors' own series give p = 0.079 for MSE and 0.109 for r under the claim's seed and 0.058 and 0.080 over 500 shuffles. A nested search on\n  the same series still predicts (r 0.56, p below 0.001)."))
json.dump(nb,open(P,'w'),indent=1,ensure_ascii=False); open(P,'a').write('\n')

# the notebooks on the registration seeds
P='entries/spisak-2020/registration_seeds.ipynb'; nb=json.load(open(P)); C=nb['cells']
C[0]['source']='''# How much the registration seed matters: Spisak et al. (2020) from OpenNeuro ds002608

Companion of `reproduce_spisak_2020.ipynb`, which tests the claims with the first seed of ANTs (1). ANTs samples voxels at
random in its rigid and affine stages. Here the registrations of each T1 to the template and of each functional image to its
T1 are run again with two more seeds (SEEDSHERE), and the numbers that decide the claims on the images are computed
anew for each. `OTHERNB` does the same for OTHERSEEDS, which makes the five seeds the protocol asks for. They are in two
notebooks because each seed takes about 10 minutes of registration on top of the time to read, realign and segment the images. Nothing else changes. The brain mask and the tissue maps stay
those of the first seed, so this shows a part of the variation that another seed of the whole preprocessing would bring.

Dataset: [OpenNeuro ds002608](https://openneuro.org/datasets/ds002608/versions/1.0.2), snapshot 1.0.2. The tables and the series
of Studies 2 and 3 come from spisakt/RPN-signature at commit e000e38, as in the main notebook. The outcomes of the
record are those of the main notebook. This one decides only which of them are marked as seed sensitive.'''.splitlines(True)
sub(1,("seeds = preproc.SEEDS[1:]","seeds = preproc.SEEDS[SLICE]"))
C[5]['source']='''## The deciding numbers under each seed

`rpn.key_values` and `rpn.more_values` compute them as the main notebook does, and `rpn.outcomes_of` and `rpn.more_outcomes` apply the criteria. The main notebook prints the
same table for seed 1. The claims that do not use the registration are not repeated.'''.splitlines(True)
sub(6,("values = {k: rpn.key_values(X[k], y, regs, table, rpn.pooled_others(studies)) for k in seeds}",'''values, outcomes = {}, {}
for k in seeds:
    g = rpn.grid_predictions(X[k], y)
    v1 = rpn.key_values(X[k], y, regs, table, rpn.pooled_others(studies), grid=g)
    v2 = rpn.more_values(X[k], y, [s[k] for s in subjects], fds, table, studies, g)
    values[k], outcomes[k] = {**v1, **v2}, {**rpn.outcomes_of(v1), **rpn.more_outcomes(v2)}'''))
sub(7,("pd.DataFrame({k: rpn.outcomes_of(d) for k, d in values.items()})","pd.DataFrame(outcomes)"))
base=copy.deepcopy(nb)
def fill(nb,m):
    for c in nb['cells']:
        t=''.join(c['source'])
        for a,b in m.items(): t=t.replace(a,b)
        c['source']=t.splitlines(True)
    return nb
n1=fill(copy.deepcopy(base),{"SEEDSHERE":"1001 and 2001","OTHERNB":"registration_seeds_2.ipynb","OTHERSEEDS":"3001 and 4001","SEEDS[SLICE]":"SEEDS[1:3]"})
n2=fill(copy.deepcopy(base),{"SEEDSHERE":"3001 and 4001","OTHERNB":"registration_seeds.ipynb","OTHERSEEDS":"1001 and 2001","SEEDS[SLICE]":"SEEDS[3:5]"})
for i,c in enumerate(n2['cells']): c['id']=f"t{i:03d}"
for path,n in ((P,n1),(P.replace('seeds.','seeds_2.'),n2)):
    json.dump(n,open(path,'w'),indent=1,ensure_ascii=False); open(path,'a').write('\n')
E
git diff --stat; python $TMPDIR/edit_nb.py && git diff --stat && grep -rn "2000\b" /dev/null; python - <<'E'
import json,ast,glob
for f in glob.glob('entries/spisak-2020/*.ipynb'):
    for i,c in enumerate(json.load(open(f))['cells']):
        if c['cell_type']=='code': ast.parse(''.join(c['source']))
E
grep -n "ALLOWED\|tag\b.*unique\|def check" tools/entry.py | head; grep -n "claim: study1-motion\|exclu" paper/*.txt | head -3
```

Result: not kept, because it reads the paper's text.

**Agent**

Before the one long run, I'll smoke-test all three notebooks with stand-in images and cut-down settings, and update the README.

**Agent calls Bash**

```bash
cat > $TMPDIR/readme.py <<'E'
p='entries/spisak-2020/README.md'; s=open(p).read()
def sub(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
sub('''"Seed sensitive" here means the seed of a permutation test. The registration of the images has a seed too, and
`registration_seeds.ipynb` shows the outcomes of the claims on the images under two more of them.
''','''"Seed sensitive" here means the seed of a permutation test. The registration of the images has a seed too.
`registration_seeds.ipynb` and `registration_seeds_2.ipynb` show the outcomes of the claims that use it under four more
of them, and the attempt record marks those that change.
''')
i=s.index('equivalents that `preproc.py` names. Results'); j=s.index('Checks made on the data')
s=s[:i]+'''equivalents that `preproc.py` names. Results from the images depend on small differences in preprocessing. An earlier
version, not kept here, gave different numbers on two machines with the same code and seed. The processor kernels are now
fixed so that machines should agree.

The authors' regional series are shown beside the images. At the paper's hyperparameters they give the paper's numbers or
come close for most claims. They do not for the choice of hyperparameters by the grid of the Methods, for the share
of variance of the four strongest connections when it is computed as variance (about 0.84), or for noise added to the time series.

'''+s[j:]
sub('''It takes about 50 minutes, half of them to read and preprocess the images.
- `registration_seeds.ipynb`: the claims on the images under two more seeds of the registration, in about 35 minutes.
''','''It takes about 50 minutes, half of them to read and preprocess the images.
- `registration_seeds.ipynb`, `registration_seeds_2.ipynb`: the claims that use the registration of the images, under two more
  seeds of it each, in about 35 minutes each. Nothing else is repeated in them.
''')
open(p,'w').write(s)
p='entries/spisak-2020/entry.yaml'; s=open(p).read()
sub('''  runtime_minutes: 35
''','''  runtime_minutes: 35
- path: registration_seeds_2.ipynb
  title: Two further registration seeds for Spisak et al. (2020)
  runtime_minutes: 35
''')
open(p,'w').write(s)
E
python $TMPDIR/readme.py
cat > $TMPDIR/smoke.py <<'E'
import sys,json,os
which=sys.argv[1]; sys.path.insert(0,'entries/spisak-2020')
for v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS"): os.environ[v]="1"
import matplotlib; matplotlib.use('Agg')
import preproc,rpn,numpy as np
st=rpn.load_studies()['bochum']; AID=st['table'].ID.tolist()
def fake(ids,order,n_jobs=4,more_seeds=()):
    out=[]
    for i in ids:
        j=AID.index(i); rng=np.random.default_rng(i); b=st['ts'][j]; n=lambda: b+.5*b.std(0)*rng.normal(size=b.shape)
        d=dict(fd=st['fd'][j]*1.1,fd_ls=st['fd'][j]*1.3)
        if more_seeds: d.update({k:n() for k in more_seeds})
        else: d.update(series=n(),series5=n(),slice=dict(epi=np.ones((5,5)),wm=np.eye(5)),info=dict(shape=(1,),zooms=(3.,3.,3.,2.5),t1_shape=(1,),brain_ml=1400.+i,gm_voxels=1,noise_voxels=1,empty=0,smallest=1,mni_r=.9,bbr_start=.5,bbr_end=.3,gm_wm_epi=1.))
        out.append(d)
    return out
preproc.run_all=fake
short=[20,25,30,35,40,45,50,60,70,80]
rpn.K_GRID[:]=short; rpn.ALPHA_GRID[:]=[0.005,0.05]; rpn.SEED_STEPS=(0,1000)
rpn.LEARNING_SIZES=[20,35]
g={'__name__':'__main__'}
for i,c in enumerate(json.load(open('entries/spisak-2020/'+which))['cells']):
    if c['cell_type']!='code': continue
    t=''.join(c['source'])
    for a,b in (("rounds=100)","rounds=3)"),("10000, seed)","100, seed)"),("sizes, 10, s)","[20,35], 1, s)"),("SEEDS0 = (0, 1000, 2000, 3000, 4000)","SEEDS0 = (0, 1000)"),("100 if s == 0 else 25","3"),("0, 100)]","0, 3)]"),("rounds=10000","rounds=50"),("range(100)","range(3)"),("data[n][2], nodes[n], i, 50,","data[n][2], nodes[n], i, 2,"),("kept) if n == \"main\"","kept) if n == \"main\"")): t=t.replace(a,b)
    try: 
        if i in (8,9,72,105,106) or 'seeds' in which or i==30: print('=====',i)
        else: sys.stdout=open(os.devnull,'w')
        exec(compile(t,f'cell{i}','exec'),g)
    finally: sys.stdout=sys.__stdout__
print('OK',which)
E
P=executed/spisak-2020/.venv/bin/python; t=$(date +%s)
for n in reproduce_spisak_2020 registration_seeds; do timeout 900 $P -W ignore $TMPDIR/smoke.py $n.ipynb > $TMPDIR/smoke_$n.txt 2>&1 & done; python tools/entry.py check entries/spisak-2020 2>&1 | tail -15; wait; echo $(( $(date +%s)-t )) s; tail -c 9000 $TMPDIR/smoke_reproduce_spisak_2020.txt; tail -n 45 $TMPDIR/smoke_registration_seeds.txt
```

```
0 error(s)
170 s
===== 8
Files that are not images: ['.datalad/.gitattributes', '.datalad/config', '.gitattributes', 'CHANGES', 'README', 'T1w.json', 'dataset_description.json', 'task-rest_bold.json']

README:
OpenNeuro curator note: This dataset was previously accessible at ds001900. The dataset was reuploaded due to privacy considerations. 

This dataset is referred to as "Study1" in the RPN-signature paper (see below) and was used for the model training and internal validation.

Paper:
T. Spisak et al, Pain-free resting-state functional brain connectivity predicts individual pain sensitivity, under review, 2019.

Webpage: https://spisakt.github.io/RPN-signature

dataset_description.json:
{
    "Name": "RPN-signature_Study1",
    "License": "CC0",
    "Authors": [
[... 118 more lines not kept]
```

**Agent**

The seeds notebook passes. The main one stopped only because my smoke settings cut the number of seeds that cell 49 indexes. I'll rerun the remaining cells and skip the slow ones already checked.

**Agent calls Bash**

```bash
python - <<'E'
import os
p=os.environ['TMPDIR']+'/smoke.py'; s=open(p).read()
s=s.replace("    try: \n","    t=t.replace('for k in (0, 5):','for k in (0, 2):')\n    if i==30: t=t[:t.index('def nested')]\n    if i in (5,33): continue\n    try: \n",1)
open(p,'w').write(s)
E
cd  time timeout 600 executed/spisak-2020/.venv/bin/python -W ignore $TMPDIR/smoke.py reproduce_spisak_2020.ipynb > $TMPDIR/s.txt 2>&1; sed -n '/===== 72/,$p' $TMPDIR/s.txt; tail -3 $TMPDIR/s.txt; date -u
```

```
real	1m24.407s
user	3m59.645s
sys	0m8.409s
===== 72
                      (a) as in the Methods (b) centred on Study 3 (a) code's thresholds (b) code's thresholds (b) model of the images
MSE                                   0.457                  0.178                 0.444                 0.174                   0.364
EV_sklearn                           15.053                 15.053                16.528                16.528                 -81.762
EV                                 -128.209                 10.821              -124.081                12.254                 -81.814
EV about Study 1 mean               -12.904                 10.854               -12.208                12.287                 -81.746
r                                     0.455                  0.455                 0.467                 0.467                  -0.065
MAE                                   0.573                  0.348                 0.573                 0.335                   0.491
medianAE                              0.488                    0.3                 0.474                 0.254                    0.32
p_MSE                                0.5167                 0.0273                0.4927                0.0245                  0.5596
p_MSE_range                   0.5118-0.5167          0.0266-0.0273         0.4871-0.4927         0.0232-0.0245           0.5596-0.5621
p_r                                  0.0262                 0.0252                0.0222                0.0212                  0.6027
p_r_range                     0.0262-0.0266          0.0248-0.0252         0.0222-0.0240         0.0212-0.0212           0.6027-0.6053

Series as deposited, not scrubbed a second time, exclusions from FD alone (n = 22), centred: MSE 0.241  EV_sklearn 17.465  r 0.439  p_MSE 0.028  p_r 0.019

Absolute errors, authors' series:
[... 87 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "add_argument\|add_parser\|timeout\|fresh\|stamp\|\.clean-run\|notebook" tools/entry.py | head -90; grep -n "—\|[Rr]ather\b\|two more\|three seeds\|three more\|before the\|before any" entries/spisak-2020/*.{md,ipynb,yaml,py}; git diff entries/spisak-2020/reproduce_spisak_2020.ipynb | grep '^+' | cut -c1-260 | head -150
```

```
6:    python tools/entry.py run   entries/<name>   # execute every notebook from a clean environment
17:- every notebook in the directory is listed in entry.yaml, and exists;
18:- notebooks are committed without outputs;
20:- each notebook, or a helper it imports, names the dataset the entry uses (its identifier and version);
21:- each notebook has a cell tagged `sanity` that prints what was loaded;
22:- no notebook or helper embeds a large literal array or an encoded image, or
25:`run` builds a fresh virtual environment from the lock file and executes each
26:notebook through a Jupyter kernel installed in that environment, in the entry
28:go to --output-dir (default: executed/<name>/, which git ignores). A notebook
30:A run that passes leaves a stamp beside the executed copies (.clean-run.json):
33:so, without executing anything; --fresh executes all the same.
36:(docs/protocol.md): the executed notebooks with the conclusions removed (every
68:STAMP = ".clean-run.json"                 # beside the executed copies: what they were made from (entry_hash)
175:def code_of(notebook_path: Path) -> str:
176:    nb = nbformat.read(notebook_path, as_version=4)
191:    listed = [n["path"] for n in entry.get("notebooks", [])]
194:        report.error(rel / name, "notebook is not listed in entry.yaml")
196:        report.error(rel / "entry.yaml", f"listed notebook {name!r} does not exist")
238:            report.error(rel / name, "commit notebooks without outputs (clear them before committing)")
244:                report.error(rel / name, f"neither the notebook nor a helper names dataset {dandiset}")
[... 152 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cp -r executed/spisak-2020/*.ipynb $TMPDIR/ ; date -u; python tools/entry.py all entries/spisak-2020 2>&1 | tail -30; date -u
```

```
Fri Jan  1 06:25:21 UTC 2027
Installed kernelspec registry-spisak-2020 in executed/spisak-2020/.venv/share/jupyter/kernels/registry-spisak-2020
0 error(s)
pass  reproduce_spisak_2020.ipynb  (2064 s)
pass  registration_seeds.ipynb  (1427 s)
pass  registration_seeds_2.ipynb  (1437 s)
Fri Jan  1 07:47:47 UTC 2027
```

**Agent**

All three pass, in 82 minutes total. Next I'll compare the outputs with the previous run and read the results for the new seeds.

**Agent calls Bash**

```bash
cat > $TMPDIR/cmp.py <<'E'
import json,os,difflib,re
T=os.environ['TMPDIR']
def outs(p):
    d={}
    for i,c in enumerate(json.load(open(p))['cells']):
        if c['cell_type']=='code': d[i]=''.join(''.join(o.get('text',[])) for o in c['outputs'] if o.get('name')=='stdout')
    return d
E='executed/spisak-2020/'
for f in ('reproduce_spisak_2020.ipynb','registration_seeds.ipynb'):
    a,b=outs(T+'/'+f),outs(E+f); print('#####',f)
    for i in b:
        for l in difflib.unified_diff(a.get(i,'').splitlines(),b[i].splitlines(),lineterm='',n=0):
            if 'min since' in l or l.startswith(('---','+++','@@')) : continue
            print(i,l[:230])
for f in ('registration_seeds_2.ipynb',):
    b=outs(E+f); print('#####',f); [print(i,b[i]) for i in b if i!=4]; print(b[4][-200:])
E
python $TMPDIR/cmp.py
```

```
##### reproduce_spisak_2020.ipynb
8 +
8 +README:
8 +OpenNeuro curator note: This dataset was previously accessible at ds001900. The dataset was reuploaded due to privacy considerations. 
8 +
8 +This dataset is referred to as "Study1" in the RPN-signature paper (see below) and was used for the model training and internal validation.
8 +
8 +Paper:
8 +T. Spisak et al, Pain-free resting-state functional brain connectivity predicts individual pain sensitivity, under review, 2019.
8 +
8 +Webpage: https://spisakt.github.io/RPN-signature
8 +
8 +dataset_description.json:
8 +{
8 +    "Name": "RPN-signature_Study1",
8 +    "License": "CC0",
8 +    "Authors": [
8 +        "Tamas Spisak",
8 +        "Balint Kincses",
8 +        "Frederik Schlitt",
[... 384 more lines not kept]
```

**Agent calls Bash**

```bash
ls summaries | grep spisak; cat > $TMPDIR/rec.py <<'E'
import yaml,re,io
P='attempts/spisak-2020-01.yaml'; raw=open(P).read(); R=yaml.safe_load(raw)
class D(yaml.SafeDumper): pass
dump=lambda r: yaml.dump(r,Dumper=D,sort_keys=False,allow_unicode=True,width=115)
import datetime
O={o['claim']:o for o in R['outcomes']}
before={k:o['outcome'] for k,o in O.items()}
S="Under the two further registration seeds (registration_seeds.ipynb)"
def tail(c,new,flag=None):
    n=O[c]['notes']; i=n.find("Under the two further registration seeds")
    if i>=0:
        n=n[:i].rstrip()
    O[c]['notes']=(n+' '+new).strip()
    if flag:
        o=O[c]
        if 'seed_sensitive' not in o:
            items=list(o.items()); o.clear()
            for k,v in items:
                o[k]=v
                if k=='outcome': o['seed_sensitive']=True
N="Under the four further registration seeds (registration_seeds.ipynb and registration_seeds_2.ipynb; 1001, 2001, 3001, 4001)"
tail('study1-optimal-hyperparameters',N+" the grid selects K 10, 0.1, 0.1; K 180, 0.7, 0.1; K 40, 0.1, 0.001; and K 195, 0.5, 0.5, the same outcome.")
O['study1-optimal-hyperparameters']['notes']=O['study1-optimal-hyperparameters']['notes'].replace("and only the code's short grid gives 25, 0.999 and 0.005.","the code's exhaustive grid gives 25, 0.5 and 0.005, and only its short grid gives 25, 0.999 and 0.005.")
n=O['fig2b-internal-validation']['notes']
a="With the search repeated on the code's short grid in 100 shuffles of the scores p is 0.485 for MSE and 0.505 for r, so the images give no evidence of prediction beyond what the search itself finds."
b="with the search repeated in the shuffles p 0.079 and 0.109."
assert a in n and b in n
n=n.replace(a,"With the search repeated on the code's short grid (MSE 0.480, r 0.325) in 100 shuffles of the scores p is 0.485 for MSE and 0.505 for r, so the images give no evidence of prediction beyond what the search itself finds. The Methods' grid was not searched again in the shuffles.")
n=n.replace(b,"with the search repeated in the shuffles p 0.079 and 0.109 under the claim's seed (0.020 to 0.109 and 0.040 to 0.129 over five seeds of 100 shuffles, 0.058 and 0.080 over all 500).")
O['fig2b-internal-validation']['notes']=n
tail('fig2b-internal-validation',N+" MSE is 0.502, 0.376, 0.397 and 0.516, explained variance 5.9, 29.6, 25.6 and 3.3% and r 0.352, 0.563, 0.514 and 0.200. Both p are below 0.05 under the first three, the same outcome, and not under 4001 (p 0.229 and 0.116), which would be not reproduced.",True)
tail('fig2a-learning-curve',N+" the test error goes from 0.191 to 0.228, 0.259 to 0.092, 0.272 to 0.053 and 0.234 to 0.123, and the gap is smaller at 35 each time. The first would be partially reproduced and the others reproduced.",True)
tail('rpn-21-connections',N+" the count is 23, 22, 22 and 21, all within tolerance, which would be reproduced. The outcome recorded is thus that of one registration seed in five.")
tail('rpn-four-strongest-connections',N+" the same single pair is present, with weights of 0.022, 0.005, 0.056 and 0.064.")
tail('rpn-four-strongest-half-of-variance',N+" no reading is within the band either ((a) 0.654 to 0.831, (b) 0.638 to 0.816, (c) 0.322 to 0.359).")
tail('rpn-global-signal',N+" no connection of the signal has a weight either.")
tail('supp-table4-bootstrap-weights',N+" the count is 5, 14, 17 and 11. The 17 under 3001 is within tolerance and would be reproduced by the count.",True)
tail('rpn-links-per-node',N+" the value is 1.070, 1.158, 1.128 and 1.077. The first and the last are just below the band and would be not reproduced.")
tail('fig3-key-nodes',N+" four regions are found each time.")
tail('table1-study1-no-confounds',N+" the variables significant are none, T50, GLX and STAI state, so the first would be reproduced.")
tail('table1-study1-largest-effects',N+" R2 is 0.125, 0.080, 0.190 and 0.002 for menses and 0.021, 0.004, 0.115 and 0.003 for GLX. 3001 gives the same outcome, and the other three would be not reproduced.")
tail('suppfig11-12-prediction-by-modality',N+" none, one, five and none of the six are significant, the same outcome.")
tail('suppfig13-no-modality-bias',N+" all p are above 0.05 (0.089 to 0.875), the same outcome.")
tail('suppfig14-robust-to-noise',N+" the readings are above the reference at 0 and 9 weights each time, the same outcome.")
tail('suppfig15-robust-to-dropout',N+" the mean stays above 0.206 up to 21 regions, and up to 20, 20, 20 and 18 connections, the same outcome.")
d=O['study1-motion-exclusions']['deviations']
for i,x in enumerate(d): 
    d[i]=x.replace(" (004, 005, 020 and 045 were looked at), before exclusions were counted."," (004, 005, 020 and 045 were looked at).")
assert not any('before exclusions' in x for x in d)
O['fig2d-external-validation-study3']['notes']=O['fig2d-external-validation-study3']['notes'].replace("MSE is 0.174, explained variance 16.5% and r 0.467.","MSE is 0.174, explained variance 16.5% and r 0.467, all within tolerance, and the mean absolute error is 0.335, which is not.")
assert '0.335' in O['fig2d-external-validation-study3']['notes']

F=R['findings']
F[0]['statement']=F[0]['statement'].replace("and can be joined by participant number.","and can be joined by participant number. The README names the paper and the project's web page, and does not say that the measures are missing.")
F[1]['severity']='minor'
F[1]['statement']+=" The repetition time of the functional scan is right."
F[3]['statement']="The published Study 3 series are shorter than their FD in all 29 participants, so some frames had already been left out, and the code removes frames by FD position again. Positions in the series and in the FD then no longer correspond, which suggests that frames other than those with high FD are dropped. It counts 8 motion exclusions, where FD alone gives 5. The 19 participants analysed depend on it."
F[5]['output']='claim:fig2d-external-validation-study3'
F[8]['statement']="The permutation test of the internal validation in Study 1 does not repeat the search for hyperparameters, which uses the same left-out errors. With the code's short grid searched again in each of 100 shuffles, the authors' own series give p = 0.079 for MSE and 0.109 for r under the claim's seed, and 0.058 and 0.080 over 500 shuffles of five seeds, where the test as published gives p below 0.001. These p-values rest on few shuffles and the short grid. A nested search on the same series, also on the short grid, still predicts (r 0.561, p 0.0004). The external validation is not affected."

V=R['verifications']; r1={r['claim']:r for r in V[0]['results']}
r1['fig2b-internal-validation']['reason']=r1['fig2b-internal-validation']['reason'].replace("The conclusion should state this.","At the paper's hyperparameters MSE is 0.525, EV 1.7% and p_MSE 0.064. In 40 simulations with random features and a reduced grid, both p were below 0.05 in 30%. The conclusion should state this.")
assert '40 simulations' in r1['fig2b-internal-validation']['reason']
seeds="Outcome kept. Two more registration seeds were run, which makes five. "
rows=[
('study1-images-link',"41/41 series and 41/41 FD (cell 15).","No change."),
('study1-motion-exclusions',"5 excluded, 0.083 mm, 8.07%. Only one of the two means fits (cell 19).","Outcome kept. The remark that the motion estimate was chosen before exclusions were counted is removed, as no output can confirm it."),
('study1-pain-sensitivity-range',"-1.471, 1.547 and 2.605 fit (cell 22).","No change."),
('study1-optimal-hyperparameters',"K 150, 0.99, 0.05 (cell 27). The sentence of cell 28 that only the short grid gives 25 and 0.005 on the authors' series is not supported, as the code's exhaustive grid also gives K 25 and alpha 0.005 there, with ratio 0.5. Only the full triple is unique to the short grid.",seeds+"Cell 28 and the notes now say that the exhaustive grid gives 25, 0.5 and 0.005 and only the short grid all three values."),
('fig2b-internal-validation',"0.385, 27.8%, 0.540, p 0.006 and 0.0006 (cell 30). The sentence of cell 107 that the left-out prediction is no better than the same search finds in shuffled scores should name the grid. The shuffles use the code's short grid (observed MSE 0.480), and the reported 0.385 comes from the Methods' grid. The conclusion still stands, as 0.385 is above the shuffles' 5th percentile (0.327) and r 0.540 is below their 95th (0.637). The p-values of 0.079 and 0.109 for the authors' series rest on 100 shuffles and the short grid, so they are imprecise.","Outcome kept, and marked seed sensitive, as one of two added registration seeds (4001) gives p 0.229 and 0.116, which would be not reproduced. Cells 31 and 107 name the grid. The shuffles for the authors' series were run under five seeds, 500 in all (p 0.058 and 0.080). The Methods' grid was not searched again in the shuffles, as 100 of them would take longer than the limit for a notebook. The two points of round 1 that the reason left out were added there."),
('fig2a-learning-curve',"Test error and gap fall for all five seeds (cell 33). The claim was not repeated under other registration seeds.","Outcome kept. It was repeated under four registration seeds. The test error does not fall under 1001, which would be partially reproduced, so the outcome is marked seed sensitive."),
('rpn-21-connections',"25, limit 23.1 (cell 37). The recorded outcome is in the minority across registration seeds. The other two seeds would be reproduced (23 and 22), and so would every preprocessing variant in cell 37 (21 or 22).",seeds+"They give 22 and 21, so all four further seeds would be reproduced, and the notes say that the outcome is that of one seed in five."),
('rpn-four-strongest-connections',"Three pairs absent (cell 40). The criterion does have a partial rule, against what cell 105 says.",seeds+"Cell 105 is corrected, and the table of cell 106 now applies the criterion's rule."),
('rpn-four-strongest-half-of-variance',"No reading in 0.45 to 0.55, for either set of four (cell 43).",seeds+"The README now says that the readings as variance do not fit with the authors' series either."),
('rpn-global-signal',"No such connection (cell 46).",seeds+"Neither has such a connection."),
('supp-table4-bootstrap-weights',"11, band 14.4 to 17.6 (cell 49).",seeds+"They give 17 and 11. As 17 is within the band, the outcome is marked seed sensitive."),
('rpn-links-per-node',"1.163 (cell 52).",seeds+"They give 1.128 and 1.077. It was already marked seed sensitive."),
('fig3-key-nodes',"4 of 7, no posterior insula (cell 55).",seeds+"Both give four regions."),
('table1-study1-no-confounds',"WDT and T50 (cell 59).",seeds+"They find GLX and STAI state."),
('table1-study1-largest-effects',"0.109 and 0.106, both at least 0.09 (cell 62). The recorded outcome is in the minority across registration seeds, as the other two seeds would be not reproduced.",seeds+"One of them gives the same outcome and the other would be not reproduced, so the outcome stays in the minority, two seeds in five."),
('studies23-pain-sensitivity-range',"All six values fit (cell 66).","No change."),
('fig2c-external-validation-study2',"0.524, 17.8%, 0.429 (cell 69). There is still no image-based external test, because ds002609 was not used.","Outcome kept. The raw images of Study 2 were not processed. That is a new analysis, which no later round would review, and it is left to a new attempt."),
('fig2d-external-validation-study3',"Explained variance 15.05%, limit 15.3, with centring (cell 72). Cell 73 says that all values fit with the code's choice of runs, which is true of the three listed, but the mean absolute error (0.335, expected 0.248 within 0.025) does not fit.","Outcome kept. Cell 73 and the notes now say that the mean absolute error does not fit."),
('table1-study2-no-confounds',"Delay p 0.048, borderline (cell 75).","No change."),
('table1-study3-no-confounds',"Nothing significant (cell 78).","No change."),
('table1-studies23-largest-effects',"All four fit (cell 81).","No change."),
('suppfig6-threshold-correlations',"Values and significance pattern fit (cell 85).","No change."),
('suppfig8-shared-component',"p 0.0481, borderline (cell 88).","No change."),
('suppfig10-composite-captures-shared-component',"All four fit (cell 91).","No change."),
('suppfig11-12-prediction-by-modality',"Two of six significant (cell 94). The assumption that the images supply Study 1 and the model, while Studies 2 and 3 come from the authors' series, is stated and defensible, but it decides the outcome, as the authors' series throughout would be reproduced. The sentence of cell 95 that the predictions hold in Study 1 conflicts with cell 31, which finds no evidence of prediction beyond the search.",seeds+"Neither changes it. Cell 95 now says that the correlation in Study 1 is no more than the search finds in shuffled scores."),
('suppfig13-no-modality-bias',"0.744, 0.263, 0.514 (cell 97). It states the same assumption as suppfig11-12 without the flag, which is acceptable because its outcome is the same either way. The claim was not repeated under other registration seeds.","Outcome kept. It was repeated under four registration seeds, all reproduced."),
('suppfig14-robust-to-noise',"Reading (b) only, 9 of 9 (cell 100). It is reproduced on the images only through the participants the model was fitted to, which is disclosed. The claim was not repeated under other registration seeds.","Outcome kept. It was repeated under four registration seeds, all reproduced. The README now says that noise on the series does not fit with the authors' series either."),
('suppfig15-robust-to-dropout',"Holds through 19, lower at 19 than at none (cell 103). It is reproduced on the images only through the participants the model was fitted to, which is disclosed. The claim was not repeated under other registration seeds.","Outcome kept. It was repeated under four registration seeds, all reproduced."),
]
assert [r[0] for r in rows]==list(O)
V.append(dict(date='2027-01-01',kind='agent',by=V[0]['by'],
 reviewed="Round 2. The full executed notebooks with the conclusions, the helper modules, the claims file, the attempt record and the README, with the paper and its supplement. Nothing was run again. Its report is transcripts/spisak-2020/verifier-2-report.md. Cell numbers are those of the copy it read, and they have not changed. Points not tied to one claim, and the replies. "
 "(Critical findings) No finding is rated critical, and the verifier saw none that should be. It called major right for finding 1 and minor right for finding 3, and would rate finding 2 minor, as the error is evident from the values and no main analysis is blocked or changed. Finding 2 is now minor. "
 "(Registration seeds) The verifier noted that three seeds were run where the protocol asks for five and that four claims on the images were not repeated. registration_seeds_2.ipynb adds two seeds, and both notebooks now cover the learning curve, modality bias, noise and drop-out. Three more outcomes are marked seed sensitive, and none is changed. The brain mask and tissue maps are still those of the first seed. "
 "(Cell 107) The statement that the dataset has no pointer to the repository was not shown. Cell 8 now prints the README and dataset_description.json. They name the project's web page, so the statement was wrong and is corrected. "
 "(Findings 3, 4, 6 and 9) Cell 9 now shows the two participants marked as excluded, finding 4 is worded as an inference, cell 72 prints the absolute errors of all three studies, and finding 9 gives the nested search beside the shuffles. "
 "(README) The sentence that the authors' series give the paper's numbers now names the exceptions. "
 "(Statements about history) Those on what was settled before results were seen and on an earlier run's choice of K were removed from the notebook. Where they stand in the reply to round 1 they are the author's word, which no output can confirm. "
 "Not done, the raw images of Study 2 (ds002609) and the search on the Methods' grid inside the loop or the shuffles. The run for this revision gave the same numbers as the copy reviewed wherever the analysis is the same.",
 results=[dict(claim=c,agrees=True,outcome=O[c]['outcome'],reason=a,response=b) for c,a,b in rows]))
assert before=={o['claim']:o['outcome'] for o in R['outcomes']}
head=raw[:raw.index('schema_version')]
open(P,'w').write(head+dump(R))
E
cp attempts/spisak-2020-01.yaml $TMPDIR/rec_old.yaml
python - <<'E'
import yaml
r=open('attempts/spisak-2020-01.yaml').read(); o=yaml.dump(yaml.safe_load(r),sort_keys=False,allow_unicode=True,width=115)
import difflib; print('roundtrip diff lines',sum(1 for l in difflib.unified_diff(r.splitlines(),o.splitlines()) ))
E
python $TMPDIR/rec.py && git diff --stat && python tools/entry.py all entries/spisak-2020 | tail; grep -n "—\|[Rr]ather\b" attempts/spisak-2020-01.yaml; ls tools | grep -i "valid\|check"; git status --short | grep -v "^?? \.\|^?? [a-z.-]*\(json\|lock\|toml\|yaml\)$"; date -u
```

```
roundtrip diff lines 1013
 attempts/spisak-2020-01.yaml                    | 874 +++++++++++++++---------
 entries/spisak-2020/README.md                   |  19 +-
 entries/spisak-2020/entry.yaml                  |   3 +
 entries/spisak-2020/preproc.py                  |   2 +-
 entries/spisak-2020/registration_seeds.ipynb    |  24 +-
 entries/spisak-2020/reproduce_spisak_2020.ipynb | 177 +++--
 entries/spisak-2020/rpn.py                      | 123 +++-
 7 files changed, 767 insertions(+), 455 deletions(-)
0 error(s)
pass  reproduce_spisak_2020.ipynb  (2064 s, reused)
pass  registration_seeds.ipynb  (1427 s, reused)
pass  registration_seeds_2.ipynb  (1437 s, reused)
reused the executed copies of 2027-01-01 07:47 UTC: nothing the run reads has changed since (hash bf6c81ffbb23). Nothing was executed and no environment was built; --fresh runs it again.
claims_check.py
 M attempts/spisak-2020-01.yaml
 M entries/spisak-2020/README.md
 M entries/spisak-2020/entry.yaml
 M entries/spisak-2020/preproc.py
 M entries/spisak-2020/registration_seeds.ipynb
[... 5 more lines not kept]
```

**Agent**

The checks pass. The record's diff is mostly line-wrapping noise, so I'll match the original wrapping and then do a last consistency check.

**Agent calls Bash**

```bash
cat > $TMPDIR/w.py <<'E'
import yaml,difflib,os
T=os.environ['TMPDIR']; old=open(T+'/rec_old.yaml').read(); R=yaml.safe_load(old)
best=min(((sum(1 for l in difflib.unified_diff(old.splitlines(),yaml.dump(R,sort_keys=False,allow_unicode=True,width=w).splitlines())),w) for w in range(90,125)))
print(best); P='attempts/spisak-2020-01.yaml'; n=yaml.safe_load(open(P))
s=yaml.dump(n,sort_keys=False,allow_unicode=True,width=best[1]); open(P,'w').write(s); assert yaml.safe_load(s)==n
o={x['claim']:x for x in R['outcomes']}
print('outcomes same',all(o[x['claim']]['outcome']==x['outcome'] for x in n['outcomes']),'proposed',[x for x in n['outcomes'] if 'proposed' in x])
import collections; print(collections.Counter(x['outcome'] for x in n['outcomes']),[x['claim'] for x in n['outcomes'] if x.get('seed_sensitive')])
E
python $TMPDIR/w.py; git diff --stat -- attempts; python tools/entry.py check entries/spisak-2020; git diff attempts | grep '^[-+]' | cut -c1-170 | head -130; git status --short claims questions
```

```
(0, 108)
outcomes same True proposed []
Counter({'reproduced': 14, 'not_reproduced': 10, 'partially_reproduced': 4}) ['fig2b-internal-validation', 'fig2a-learning-curve', 'rpn-21-connections', 'supp-table4-bootstrap-weights', 'rpn-links-per-node', 'table1-study1-no-confounds', 'table1-study1-largest-effects', 'table1-study2-no-confounds', 'suppfig8-shared-component']
 attempts/spisak-2020-01.yaml | 327 ++++++++++++++++++++++++++++++++++++-------
 1 file changed, 278 insertions(+), 49 deletions(-)
0 error(s)
--- a/attempts/spisak-2020-01.yaml
+++ b/attempts/spisak-2020-01.yaml
-    authors' in a few participants (004, 005, 020 and 045 were looked at), before exclusions were counted. It
-    is thus partly tuned to the authors' files. The notebook shows the comparison for these four and for the other
-    37.
+    authors' in a few participants (004, 005, 020 and 045 were looked at). It is thus partly tuned to the authors'
+    files. The notebook shows the comparison for these four and for the other 37.
-    and only the code's short grid gives 25, 0.999 and 0.005. Under the two further registration seeds (registration_seeds.ipynb)
-    the grid selects K 10, 0.1, 0.1 and K 180, 0.7, 0.1.
+    the code's exhaustive grid gives 25, 0.5 and 0.005, and only its short grid gives 25, 0.999 and 0.005. Under
+    the four further registration seeds (registration_seeds.ipynb and registration_seeds_2.ipynb; 1001, 2001,
+    3001, 4001) the grid selects K 10, 0.1, 0.1; K 180, 0.7, 0.1; K 40, 0.1, 0.001; and K 195, 0.5, 0.5, the same
+    outcome.
+  seed_sensitive: true
[... 116 more lines not kept]
```

**Agent**

The round-2 revision of `spisak-2020-01` is finished, and no outcome changed. The verifier agreed with all 28, so they stand at 14 reproduced, 4 partially reproduced and 10 not reproduced. I proposed no changes, so no third round is needed.

All three notebooks passed the clean run (34, 24 and 24 minutes), and the entry check reports 0 errors. Wherever the analysis is the same, this run gave exactly the same numbers as the copy the verifier read.

## Added
- **Registration seeds:** a new notebook, `registration_seeds_2.ipynb`, adds two seeds, which makes the five the protocol asks for. Both seed notebooks now also cover the learning curve, modality bias, noise and drop-out.
- **Seed sensitivity:** three more outcomes are now marked `seed_sensitive`:
  - `fig2b-internal-validation` would be not reproduced under one seed.
  - `fig2a-learning-curve` would be partially reproduced under one seed.
  - `supp-table4-bootstrap-weights` has a count within tolerance under one seed.
- **Minority outcomes:** `rpn-21-connections` is recorded as not reproduced, but the other four seeds would all reproduce it. `table1-study1-largest-effects` is partially reproduced under only two of the five.
- **Search repeated in shuffles:** for the authors' series this now uses 500 shuffles over five seeds, giving p = 0.058 for the error and 0.080 for r.
- **Printed evidence:** the notebook now shows the dataset's README, the two excluded participants, and the absolute errors of all three studies.

## Corrected
- All the unsupported sentences the verifier listed in the notebook and README are fixed. One was plainly wrong: the dataset's README does name the project's web page.
- Finding 2 (wrong sidecar files) is now `minor`, as the verifier rated it. Findings 1, 4, 6 and 9 are reworded.
- Claims about what was decided before results were seen are gone from the notebook, because no output can confirm them. My round-1 reply in the record still has one, and the record now says it cannot be confirmed.
- My summary of the verifier's round-1 reason for `fig2b` now includes the two points it had left out.

## Not done
- **Raw images of Study 2 (`ds002609`):** this would be a new analysis that no later round would review, so I left it to a new attempt. There is still no external test based on images.
- **Methods' full grid inside the shuffles or the nested search:** 100 shuffles alone would take over an hour, above the notebook limit.
- **Brain mask and tissue maps:** they still come from the first seed only.
- **Questions for a reader:** none added, as the verifier found no misreading in the claims file.

## End of run

32 turns, 102 minutes, $4.27 at API prices, result: success.
