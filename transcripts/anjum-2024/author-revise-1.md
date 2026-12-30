# anjum-2024 · author-revise-1 · run 52594340238

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/anjum-2024/verifier-1-report.md; ls -la entries/anjum-2024 questions paper transcripts/anjum-2024 .; git diff | head -50
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/382a8884-7193-4211-8f47-11ab881f9775/tool-results/bge3h12qk.txt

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
<persisted-output>
Output too large (41.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/382a8884-7193-4211-8f47-11ab881f9775/tool-results/bsoddbtlk.txt

Preview (first 2KB):
Tue Dec 29 19:34:03 UTC 2026
## A. Outcomes

I used the setting the notebook fixes in advance: seed 0, S-a, H-a, V-a. The claims file has 38 claims; 29 are tested and 9 are blocked.

| Claim | Outcome | Reason |
|---|---|---|
| methods-impairment-counts | reproduced | 53, 11 and median 26, all exact (cell 15). |
| table1-moca-lower-in-pd | reproduced | 24.31 against 26.67, p = 0.00023 (cell 17). |
| table1-nih-lower-in-pd | blocked (data_missing) | No NIH-Toolbox scores in the archive. |
| fig2a-beta-power | partially_reproduced | P4 is the top electrode. S-a gives 0.324, just below the 0.333 bound, with p = 6e-5. S-b gives 0.366, which would be reproduced (B2). |
| fig2a-alpha-power | reproduced | P2 is the top electrode: 0.290 (S-a) and 0.286 (S-b), both p < 0.001. |
| fig2a-gamma-power | reproduced | C4 is the top electrode: 0.258 and 0.250, p about 0.002. |
| fig2a-delta-power | reproduced | P2 is the top electrode: 0.244 and 0.249, p < 0.003. |
| fig2a-theta-power | not_reproduced | At F5, S-a gives -0.154, p = 0.062. S-b gives -0.170, p = 0.039, which would be reproduced (B2). |
| fig2b-alpha-theta-ratio | reproduced | P4 is the top electrode at 0.362, p = 6e-6; 51 of 60 electrodes are significant. |
[... 6 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/382a8884-7193-4211-8f47-11ab881f9775/tool-results/bsoddbtlk.txt",
 "allow_large": true
}
```

```
1	Tue Dec 29 19:34:03 UTC 2026
2	## A. Outcomes
3	
4	I used the setting the notebook fixes in advance: seed 0, S-a, H-a, V-a. The claims file has 38 claims; 29 are tested and 9 are blocked.
5	
6	| Claim | Outcome | Reason |
7	|---|---|---|
8	| methods-impairment-counts | reproduced | 53, 11 and median 26, all exact (cell 15). |
9	| table1-moca-lower-in-pd | reproduced | 24.31 against 26.67, p = 0.00023 (cell 17). |
10	| table1-nih-lower-in-pd | blocked (data_missing) | No NIH-Toolbox scores in the archive. |
11	| fig2a-beta-power | partially_reproduced | P4 is the top electrode. S-a gives 0.324, just below the 0.333 bound, with p = 6e-5. S-b gives 0.366, which would be reproduced (B2). |
12	| fig2a-alpha-power | reproduced | P2 is the top electrode: 0.290 (S-a) and 0.286 (S-b), both p < 0.001. |
13	| fig2a-gamma-power | reproduced | C4 is the top electrode: 0.258 and 0.250, p about 0.002. |
14	| fig2a-delta-power | reproduced | P2 is the top electrode: 0.244 and 0.249, p < 0.003. |
15	| fig2a-theta-power | not_reproduced | At F5, S-a gives -0.154, p = 0.062. S-b gives -0.170, p = 0.039, which would be reproduced (B2). |
16	| fig2b-alpha-theta-ratio | reproduced | P4 is the top electrode at 0.362, p = 6e-6; 51 of 60 electrodes are significant. |
17	| fig2c-single-electrode-leapd | partially_reproduced | 7 of the 8 named electrodes exceed 0.369 (F4 is 0.326, rank 57), and 5 are in the best eight. All ten settings give partial. |
18	| fig2d-frequency-ranges | partially_reproduced | 6 of 8 fall on their side. This is fragile: H-b gives 5, and the other H-a seeds give 5, 3, 7 and 6. |
19	| fig2e-spectral-differences | reproduced | The LPC peak is at 9.55 Hz (impaired) and 10.75 Hz (normal). The raw density is higher in the normal group at 19 of 19 bins. |
20	| fig2f-theta-alpha-frequency | partially_reproduced | Slope 1.035 (a) and 1.036 (b), above the 0.99 bound, p about 1.5e-6; 4 participants left out. |
[... 581 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "allow_large": true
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
ls attempts | grep anjum; ls claims | grep anjum; ls questions/anjum-2024.yaml; ls -R executed | head -40; cat attempts/anjum-2024-01.yaml entries/anjum-2024/entry.yaml entries/anjum-2024/README.md; ls papers/author-notes | grep anjum; nproc; free -g
```

```
<persisted-output>
Output too large (34.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/382a8884-7193-4211-8f47-11ab881f9775/tool-results/b0dkhc5xq.txt

Preview (first 2KB):
anjum-2024-01.yaml
anjum-2024.yaml
ls: cannot access 'questions/anjum-2024.yaml': No such file or directory
executed:
anjum-2024

executed/anjum-2024:
reproduce_anjum_2024.ipynb
result.json
schema_version: 3
id: anjum-2024-01
datasets:
- archive: openneuro
  id: ds004584
  version: 1.0.0
  doi: 10.18112/openneuro.ds004584.v1.0.0
[... 45 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/anjum-2024.yaml | head -c 30000
```

```
# Claims for Anjum et al. (2024), "Resting-state EEG
# measures cognitive impairment in Parkinson's disease", npj Parkinson's Disease,
# doi:10.1038/s41531-023-00602-0, tested on OpenNeuro ds004584.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-29,
# protocol as stated in docs/protocol.md (version pilot-20, Reader).
#
# Text read. The version of record as served by PubMed Central (PMC10764756, open access JATS), main
# text, Methods, legends and tables, in paper/10.1038-s41531-023-00602-0.txt; and the supplement
# (Supplementary Tables 1 and 2, Supplementary Figures 1 to 3, legend and one frame of Supplementary
# Video 1) in the PDF beside it. No PDF of the main text was supplied, so the images of Figures 2 and
# 3 were read from PMC's open access bucket (pmc-oa-opendata, PMC10764756.1). The Reporting Summary was
# read there by the checker; it repeats the Methods and adds that no data were excluded. The video
# itself was not read; no claim rests on it. The reference list is empty in the text.
#
# Code. The paper's Code availability names https://github.com/MDFahimAnjum and
# http://narayanan.lab.uiowa.edu. On 2026-12-29 neither gave the code of this paper. None of the
# GitHub account's repositories holds LEAPD code, and the lab site's link for this paper
# (bit.ly/CogPDEEG, a Dropbox zip) says the file was deleted. The same lab page links the code of the
# group's 2020 LEAPD paper ("Linear predictive coding distinguishes spectral EEG features of
# Parkinson's disease"; bit.ly/2QD3N7j, "Data and Code.zip", folder "sharable code", MATLAB files dated
[... 465 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/anjum-2024/leapd.py; cat transcripts/anjum-2024/author-report.md
```

```
<persisted-output>
Output too large (30.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/382a8884-7193-4211-8f47-11ab881f9775/tool-results/bnm7u2pif.txt

Preview (first 2KB):
"""Loading OpenNeuro ds004584 (snapshot 1.0.0) and the measures of Anjum et al. (2024).

Where each choice comes from. The letters are those of the header of claims/anjum-2024.yaml. "The
2020 code" is the MATLAB code of the group's 2020 LEAPD paper (bit.ly/2QD3N7j, folder "sharable
code"), used where this paper is silent, as the claims file says.

- 60 electrodes, energy normalization, FFT line-noise removal: E. The replacement of the bins of 57 to
  63, 177 to 183 and 197 to 203 Hz by their neighbours follows lpf_smooth_x4.m.
- Welch spectrum (600-sample Hamming window, 300 overlap, 600-point FFT, no detrending, as MATLAB's
  pwelch) and trapezoidal band power: S.
- Butterworth bandpass, butter(6, band) as second-order sections run forward and backward
  (create_filter.m, FilterDataNewGeneralized.m), and Burg's LPC: L.
- Class subspaces, distances and index: L, equations 2 to 6 of the paper, read as the text has them.
- Folds are stratified by class: V. How participants are dealt to folds is a standard choice.
- Spearman partial correlation given age, two-sided p from t with N - 3 degrees of freedom: R.
"""
[... 27 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 25,330p attempts/anjum-2024-01.yaml
```

```
code"), read for the filter form, the replacement of line-noise bins, Burg's estimator, the Welch
    settings, the band integration and the limits of the parameter search, as the claims file directs.
  source: https://bit.ly/2QD3N7j ("Data and Code.zip", files dated 2019 and 2020, no commit or DOI)
outcomes:
- claim: methods-impairment-counts
  outcome: reproduced
  notebook: reproduce_anjum_2024.ipynb
  output: claim:methods-impairment-counts
  measured:
  - 53
  - 11
  - 26
  notes: 53 PD participants and 11 controls have MoCA below 26, the median of all 149 is 26, and the ranges
    are 22 to 30 (controls) and 9 to 30 (PD), all as printed.
- claim: table1-moca-lower-in-pd
  outcome: reproduced
  notebook: reproduce_anjum_2024.ipynb
  output: claim:table1-moca-lower-in-pd
  measured:
  - 24.31
[... 286 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 331,1000p attempts/anjum-2024-01.yaml; cat entries/anjum-2024/entry.yaml entries/anjum-2024/README.md
```

```
outcome: blocked
  blocked_by: data_missing
  notes: Needs the NIH-Toolbox scores (PVT, PCPST, DCCST, FICAT, PSMT). participants.tsv has age, sex,
    MoCA and UPDRS only, and no other file of the snapshot holds scores. The lab site's link for this
    paper (bit.ly/CogPDEEG) says the file was deleted. Two later OpenNeuro datasets of the group that
    could be opened (ds008875, ds007020) list no scores, and a third (ds008768) could not be opened.
- claim: table2-detection-all
  outcome: partially_reproduced
  notebook: reproduce_anjum_2024.ipynb
  output: claim:table2-detection-all
  measured:
  - 0.847
  - 76.95
  - 85.65
  - 70.41
  notes: Mean of the three schemes, AUC 0.847, accuracy 76.95%, sensitivity 85.65%, specificity 70.41%
    (tolerance from 73.03%); rank-sum p = 6e-13, impaired lower. Over the five seeds (H-a) AUC is 0.835
    to 0.863, accuracy 72.5 to 78.0%, sensitivity 85.6 to 93.5% and specificity 61.5 to 70.4%, the same
    outcome each time, as is H-b. With the mean of odds of the 2020 code all four are within tolerance
    (0.862, 79.6%, 76.6%, 81.9%). With the search inside each of ten outer folds the AUC is 0.62 and accuracy
[... 273 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 38,300p entries/anjum-2024/leapd.py
```

```
FM = {"contract", "reassoc", "nsz", "arcp"}
PAD = 36                                                      # filtfilt's 3 x filter order


# ---------------------------------------------------------------- loading
def list_files():
    q = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) '
         '{ filename size annexed id urls } } }' % (DATASET, TAG))
    r = requests.post("https://openneuro.org/crn/graphql", json={"query": q}, timeout=120)
    r.raise_for_status()
    return {f["filename"]: f for f in r.json()["data"]["snapshot"]["files"]}


def fetch(files, name):
    for k in range(5):
        try:
            r = requests.get(files[name]["urls"][0], timeout=120)
            r.raise_for_status()
            assert len(r.content) == files[name]["size"]
            return r.content
[... 243 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 300,700p entries/anjum-2024/leapd.py; cat transcripts/anjum-2024/author-report.md
```

```
return A


# ---------------------------------------------------------------- L, index and cross-validation
@nb.njit(fastmath=FM, error_model="numpy")
def _dot(a, b):
    s = 0.0
    for i in range(a.shape[0]):
        s += a[i] * b[i]
    return s


@nb.njit(error_model="numpy")
def components(V):
    """principal directions (rows, largest variance first) of centred data V [K, participant]:
    Householder QR, then one-sided Jacobi on the triangular factor; V is overwritten"""
    K, n = V.shape
    R = np.zeros((K, K))
    for q in range(K):
        v = V[q, q:]
[... 433 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +30000 claims/anjum-2024.yaml | head -c 28000
```

```
the best spectral feature but outside tolerance. The variants named in L, H and G are
    shown.
- id: results-leapd-stronger-than-beta
  statement: >-
    The LEAPD index correlates with MoCA about twice as strongly as the best spectral feature, beta power
    at P4 (rho = 0.68 against 0.37), and significantly so.
  source: Results, Correlation of EEG spectral features and LEAPD with cognitive measures, paragraph 3
  quote: >-
    MoCA score correlations with LEAPD indices were two times higher and significantly stronger than those
    from spectral analyses (LEAPD vs. beta power from P4: z = −4.4, p value = <0.001; rho = 0.68 vs. 0.37).
  statistics:
  - test: test of the difference between two correlations (not named)
    statistic: z = -4.4
    p: 0.001
    p_relation: "<"
    n: 149 participants
  depends_on:
  - table2-leapd-moca
  - fig2a-beta-power
  criterion: >-
[... 585 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dump.py <<'E'
import json,sys
nb=json.load(open(sys.argv[1]))
a,b=int(sys.argv[2]),int(sys.argv[3])
out=len(sys.argv)>4
for i,c in enumerate(nb['cells'][a:b],a):
    print(f"=== {i} {c['cell_type']} {c.get('id')} {c['metadata'].get('tags','')}")
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        t=''.join(o.get('text',[])) or ''.join(o.get('data',{}).get('text/plain',[])) or str(o.get('traceback',''))
        print('--- out'); print(t)
E
N=executed/anjum-2024/reproduce_anjum_2024.ipynb
cat executed/anjum-2024/result.json; python3 $TMPDIR/dump.py $N 0 16; date -u
```

```
{
 "entry": "anjum-2024",
 "python": "3.13",
 "results": [
  {
   "notebook": "reproduce_anjum_2024.ipynb",
   "ok": true,
   "seconds": 3332,
   "error": null
  }
 ]
}
=== 0 markdown cell-000 
# Reproducing Anjum et al. (2024) from OpenNeuro ds004584

**Paper.** Anjum MF and colleagues (2024). Resting-state EEG measures cognitive impairment in Parkinson's disease. *npj Parkinson's Disease*. [doi:10.1038/s41531-023-00602-0](https://doi.org/10.1038/s41531-023-00602-0). The claims file was written from the version of record (PubMed Central, PMC10764756) with its supplement.

**Dataset.** [OPENNEURO:ds004584](https://openneuro.org/datasets/ds004584/versions/1.0.0), "Rest eyes open", snapshot 1.0.0, doi:10.18112/openneuro.ds004584.v1.0.0. The paper names the dataset without a version. Snapshot 1.0.0 is the only published one, so it is pinned. Files are read into memory at the addresses the archive gives for that snapshot; the cell after the loading cell prints their identifiers.

**What the dataset holds.** Resting EEG with eyes open of 149 participants (100 with Parkinson's disease, PD, and 49 controls), with age, sex, MoCA and UPDRS. It lacks the NIH-Toolbox scores, disease duration, levodopa dose and depression scores, and the 32 out-of-sample participants.
[... 315 more lines not kept]
```

**Agent calls Bash**

```bash
N=executed/anjum-2024/reproduce_anjum_2024.ipynb; python3 $TMPDIR/dump.py $N 16 38
```

```
=== 16 markdown cell-016 
**Result: reproduced.** 53 of 100 PD participants and 11 of 49 controls score below 26, the median is 26, and
the ranges are 22 to 30 and 9 to 30.
=== 17 markdown cell-017 
### table1-moca-lower-in-pd

> MoCA scores are lower in PD participants (24.31, SD 4.02) than in controls (26.67, SD 1.86).
=== 18 code cell-018 ['claim:table1-moca-lower-in-pd']
print("PD", ms(MOCA[PD_]), "| controls", ms(MOCA[~PD_]))
u = stats.mannwhitneyu(MOCA[PD_], MOCA[~PD_], alternative="two-sided")
print("two-sided rank-sum p =", f"{u.pvalue:.2g}", "| share of PD-control pairs with the PD score lower (ties half):", round(1 - u.statistic / (PD_.sum() * (~PD_).sum()), 3))
--- out
PD 24.31 +- 4.02 | controls 26.67 +- 1.86
two-sided rank-sum p = 0.00023 | share of PD-control pairs with the PD score lower (ties half): 0.685

=== 19 markdown cell-019 
**Result: reproduced.** MoCA is 24.31 in PD and 26.67 in controls, rank-sum p = 0.00023.
=== 20 markdown cell-020 
## Spectral power (Figure 2a and 2b)

[... 109 more lines not kept]
```

**Agent calls Bash**

```bash
N=executed/anjum-2024/reproduce_anjum_2024.ipynb; python3 $TMPDIR/dump.py $N 38 52
```

```
=== 38 code cell-038 ['claim:fig2b-alpha-theta-ratio']
LR = {r: np.log(POW[r][..., 2] / POW[r][..., 1]) for r in POW}
M = rho_map(LR["S-a"]); sig = (M[:, 1] < .05) & (M[:, 0] > 0)
print("P4 rho", M[CI["P4"], 0].round(3), "p", f"{M[CI['P4'], 1]:.2g}", "| highest", CH[M[:, 0].argmax()], "| positive with p < 0.05 at", sig.sum(), "of 60")
print("not significant:", [c for c, s in zip(CH, sig) if not s], "| same ratio under S-b:", np.allclose(LR["S-a"], LR["S-b"]))
print("P4 by group: PD", np.round(rho_map(LR["S-a"], PD_)[CI["P4"]], 4), "controls", np.round(rho_map(LR["S-a"], ~PD_)[CI["P4"]], 4))
--- out
P4 rho 0.362 p 6.1e-06 | highest P4 | positive with p < 0.05 at 51 of 60
not significant: ['AF3', 'AF4', 'AF7', 'AF8', 'AFz', 'F6', 'F8', 'Fp1', 'Fp2'] | same ratio under S-b: True

--- out
P4 by group: PD [3.808e-01 1.000e-04] controls [0.2159 0.1406]

=== 39 markdown cell-039 
**Result: reproduced.** Rho at P4 is 0.362, the highest of all electrodes, and 51 of 60 electrodes are
significant. The nine that are not are all frontal.
=== 40 markdown cell-040 
## Single-electrode LEAPD (Figure 2c to 2f)

### fig2c-single-electrode-leapd
[... 212 more lines not kept]
```

**Agent calls Bash**

```bash
N=executed/anjum-2024/reproduce_anjum_2024.ipynb; python3 $TMPDIR/dump.py $N 52 100
```

```
<persisted-output>
Output too large (72KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/382a8884-7193-4211-8f47-11ab881f9775/tool-results/bvsc2p6jk.txt

Preview (first 2KB):
=== 52 markdown cell-052 
### fig2f-beta-amplitude

> The amplitude of the beta (13 to 25 Hz) oscillation captured by LPC at P8 rises with MoCA score (slope 10.64).
=== 53 code cell-053 ['claim:fig2f-beta-amplitude']
PKB, POB = modes(13, 25); rows = []
for name, x in (("(a) peak height, unit noise", PKB[:, 1]), ("(a) peak height, fitted noise", PKB[:, 1] * VARN), ("(a) root of the height, unit noise", np.sqrt(PKB[:, 1])), ("(a) root of the height, fitted noise", np.sqrt(PKB[:, 1] * VARN)),
                ("(b) residue, unit noise", POB[:, 1]), ("(b) residue, fitted noise", POB[:, 1] * np.sqrt(VARN))):
    for g, m in GROUPS.items():
        d = slope(x, m); rho = L.partial_spearman(x[m][np.isfinite(x[m])], MOCA[m][np.isfinite(x[m])], [AGE[m][np.isfinite(x[m])]]) if d["n"] > 10 else (np.nan, np.nan)
        rows.append(dict(reading=name, group=g, **d, slope_per_sd=d["slope"] * np.nanstd(x[m]), age_adjusted_rho=rho[0], outcome="" if g != "all" else "reproduced" if d["slope"] > 0 and d["p"] < .05 else "not_reproduced"))
verdicts(rows)
--- out
                             reading   group   n  left_out     slope         p       r     x_min     x_max  slope_per_sd  age_adjusted_rho    outcome
         (a) peak height, unit noise     all 149         0  7.73e-12  0.002529  0.2457 9.292e+10 8.307e+11        0.8896            0.2332 reproduced
         (a) peak height, unit noise      PD 100         0  9.13e-12   0.02278  0.2276 9.292e+10 7.728e+11        0.9112            0.1487           
[... 5 more lines not kept]
```

**Agent**

I've read the verifier's report, the protocol, the record and the first half of the notebook. I'm reading the rest before planning fixes. The verifier disagrees with no outcome so far.

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/382a8884-7193-4211-8f47-11ab881f9775/tool-results/bvsc2p6jk.txt",
 "allow_large": true,
 "offset": 14
}
```

```
14	                             reading   group   n  left_out     slope         p       r     x_min     x_max  slope_per_sd  age_adjusted_rho    outcome
15	         (a) peak height, unit noise     all 149         0  7.73e-12  0.002529  0.2457 9.292e+10 8.307e+11        0.8896            0.2332 reproduced
16	         (a) peak height, unit noise      PD 100         0  9.13e-12   0.02278  0.2276 9.292e+10 7.728e+11        0.9112            0.1487           
17	         (a) peak height, unit noise control  49         0 2.515e-12    0.2054  0.1841 1.015e+11 8.307e+11        0.3397            0.2205           
18	       (a) peak height, fitted noise     all 149         0    0.2358   0.01612  0.1969   0.01604     17.85        0.7128            0.2296 reproduced
19	       (a) peak height, fitted noise      PD 100         0    0.3279   0.04951   0.197   0.01604     11.83        0.7887            0.1977           
20	       (a) peak height, fitted noise control  49         0    0.0374    0.5946 0.07791    0.2251     17.85        0.1437            0.1445           
21	  (a) root of the height, unit noise     all 149         0 9.419e-06 0.0008306   0.271 3.048e+05 9.114e+05        0.9812            0.2332 reproduced
22	  (a) root of the height, unit noise      PD 100         0 1.043e-05   0.01404  0.2449 3.048e+05 8.791e+05        0.9808            0.1487           
23	  (a) root of the height, unit noise control  49         0 3.386e-06    0.1436   0.212 3.186e+05 9.114e+05        0.3912            0.2205           
24	(a) root of the height, fitted noise     all 149         0      1.01  0.006931  0.2203    0.1266     4.224        0.7979            0.2296 reproduced
25	(a) root of the height, fitted noise      PD 100         0     1.099   0.04675  0.1994    0.1266      3.44        0.7983            0.1977           
26	(a) root of the height, fitted noise control  49         0    0.1949    0.5377 0.09018    0.4745     4.224        0.1664            0.1445           
27	        
[... 794 more lines not kept]
```

**Agent calls Bash**

```bash
cat schemas/attempt* | python3 -c "
import sys;s=sys.stdin.read();i=s.find('verifications');print(s[max(0,i-200):i+4500])"; ls schemas; grep -ln "verifications:" attempts/*.yaml | tail -3; f=$(grep -ln "verifications:" attempts/*.yaml | tail -1); grep -n -A45 "^verifications" $f; cat questions/README.md; python3 -c "
import re;s=open('paper/10.1038-s41531-023-00602-0.txt').read()
i=s.find('Butterworth')
for m in re.finditer('Butterworth|normaliz|cost function|line noise|partialcorr|LEAPD performance|power',s): print(m.start(), s[max(0,m.start()-250):m.start()+350].replace('\n',' '));print('--')" | grep -v '^--$' | cut -c1-900 | head -60
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
date -u; lscpu | grep -E "Model name|Flags|L2|L3|Thread|^CPU\(s\)" | cut -c1-200; lscpu | grep -o avx512f; grep -n -i -E "create_filter|filtfilt|avx|processor|rounding|fastmath|another machine" transcripts/anjum-2024/author.md | cut -c1-400 | head -50; ls executed/anjum-2024 -la; which uv python3.13; sed -n 1,60p tools/entry.py | head -80; ls ~/.cache 2>/dev/null
```

```
Tue Dec 29 19:35:16 UTC 2026
CPU(s):                                  4
Model name:                              Intel(R) Xeon(R) 6973P-C
Thread(s) per core:                      2
CPU(s) scaling MHz:                      147%
Flags:                                   fpu vme de pse tsc msr pae mce cx8 apic sep mtrr pge mca cmov pat pse36 clflush mmx fxsr sse sse2 ss ht syscall nx pdpe1gb rdtscp lm constant_tsc rep_good nopl
L2 cache:                                4 MiB (2 instances)
L3 cache:                                480 MiB (1 instance)
avx512f
346:python setf.py; lscpu | egrep "Model name|Thread|L2|L3|Flags" | cut -c1-200; lscpu | grep -o avx512f
471:@nb.njit(fastmath={'contract','reassoc','nsz','arcp'},boundscheck=False,error_model='numpy')
496:@nb.njit(fastmath={'contract','reassoc','nsz','arcp'},error_model='numpy')
501:@nb.njit(fastmath={'contract','reassoc','nsz','arcp'},error_model='numpy')
553:    y=signal.sosfiltfilt(S[i],x[59],padtype='odd',padlen=36);print(b[i],np.abs(burg(y,10)-r[59,i]).max(),np.abs(burg(y,10)-r[59,i]).round(9)[[1,3,5,7,9]], abs(ac[59,i,0]/(y@y)-1))
633:@njit(fastmath=FM,error_model='numpy')
671:@nb.njit(fastmath=FM,error_model='numpy')
762:@nb.njit(fastmath=FM,error_model='numpy')
784:@nb.njit(fastmath=FM,error_model='numpy')
796:@nb.njit(fastmath=FM,error_model='numpy')
808:@nb.njit(fastmath=FM,error_model='numpy')
[... 91 more lines not kept]
```

**Agent calls Bash**

```bash
N=executed/anjum-2024/reproduce_anjum_2024.ipynb; python3 $TMPDIR/dump.py $N 99 112; f=$(grep -ln "verifications:" attempts/*.yaml | tail -1); echo $f; grep -n -A40 "^verifications" $f | cut -c1-700; python3 - <<'E'
import json,glob
s=json.load(open(glob.glob('schemas/attempt*')[0]))
print(json.dumps(s['properties']['verifications'])[:5000])
E
```

```
=== 99 markdown cell-099 
### fig3e-truncation

> Performance rises gradually with the length of EEG used, from AUC 0.65, rho 0.33 and 65.77% accuracy with 10% of each recording (16 s on average) to AUC 0.75, rho 0.5 and 72.48% with 40% (1 min).

The recordings are cut from their end and preprocessed after the cut; electrodes and parameters stay as chosen on the full recordings.
=== 100 code cell-100 
t = time.time()
FRACS = np.round(np.arange(.1, 1.001, .05), 2)
PAIRS = sorted({(int(q.chan), int(q.band)) for s in SETS for q in TOP[s].itertuples()})
RT = L.encode_truncated(RAW, [(c, L.BANDS[b]) for c, b in PAIRS], FRACS)
full = np.stack([R[:, c, b] for c, b in PAIRS], 1)
print(len(PAIRS), "pairs of electrode and band at", len(FRACS), "lengths in", round((time.time() - t) / 60, 1), "min; at full length the coefficients equal those above to", f"{np.abs(RT[-1] - full)[..., :6].max():.1g}", "(orders up to 6),", f"{np.abs(RT[-1] - full).max():.1g} (all)")
def cut_coef(s, j):
    As = np.zeros((8, N, L.KMAX))
    for e, q in enumerate(TOP[s].itertuples()): As[e, :, :q.K] = L.lpc_matrix(RT[j][:, PAIRS.index((q.chan, q.band))].copy(), int(q.K))
    return As
--- out
34 pairs of electrode and band at 19 lengths in 2.8 min; at full length the coefficients equal those above to 0 (orders up to 6), 0 (all)

[... 206 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -E "def |fresh|timeout|--" tools/entry.py | head -80; git log --oneline | head; git status --short | head
```

```
25:`run` builds a fresh virtual environment from the lock file and executes each
28:go to --output-dir (default: executed/<name>/, which git ignores). A notebook
29:that takes longer than --max-minutes fails, even if it ran without error.
33:so, without executing anything; --fresh executes all the same.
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
180:# --- check --------------------------------------------------------------------
182:def check(entry_dir: Path) -> Report:
[... 47 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/w; echo $TMPDIR; cd entries/anjum-2024; cat > $TMPDIR/w/t1.py <<'E'
import sys; sys.path.insert(0,'entries/anjum-2024')
import leapd as L, numpy as np, time, pickle, os
f=L.list_files(); P=L.participants(f)
t=time.time(); info,ch,raw=L.load_all(f,P.participant_id); print('load',time.time()-t)
import joblib if False else None
E
sed -i '$d' $TMPDIR/w/t1.py
cat >> $TMPDIR/w/t1.py <<'E'
np.save(os.environ['TMPDIR']+'/w/ch.npy',ch)
pickle.dump((info,ch,raw,P),open(os.environ['TMPDIR']+'/w/raw.pkl','wb'))
X=L.prep(raw[0]); L.encode(X[:, :5000],L.BANDS[:8])
t=time.time(); r,a=L.encode(X,L.BANDS[::8]); print(X.shape,'51 bands',time.time()-t)
E
PY=executed/anjum-2024/.venv/bin/python; ls -la $PY; $PY $TMPDIR/w/t1.py; cd ../..; df -h . | tail -1
```

**Agent calls Bash**

```bash
sed -n 995,1135p transcripts/anjum-2024/author.md | cut -c1-3000; mkdir -p $TMPDIR/code2020; cd $TMPDIR/code2020 && curl -sSLI "https://bit.ly/2QD3N7j" | head -30
```

```
/tmp/claude-1001
lrwxrwxrwx 1 runner runner 54 Dec 29 17:45 executed/anjum-2024/.venv/bin/python -> /opt/hostedtoolcache/Python/3.13.18/x64/bin/python3.13
load 33.029677629470825
(60, 140829) 51 bands 3.7675986289978027
/dev/root       145G   64G   81G  45%
```

Result: the fetched text is not kept.

**Agent**

Next, two independent jobs in parallel: fetching the relevant 2020 filter code, and testing whether the encoding can go faster without changing its arithmetic.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/getcode.py <<'E'
import io,os,zipfile,requests
u="https://www.dropbox.com/scl/fi/lghvbni8j2fkcftu8bhrc/Data-and-Code.zip?rlkey=u2uvhy8emjamdloofcv2d6sap&dl=1"
class F(io.RawIOBase):
    def __init__(s):
        s.p=0;s.S=requests.Session();r=s.S.get(u,headers={'Range':'bytes=0-1'},timeout=40);s.u=r.url;s.n=int(r.headers['content-range'].split('/')[1]);s.c={}
    def seekable(s):return True
    def readable(s):return True
    def tell(s):return s.p
    def seek(s,o,w=0): s.p=[0,s.p,s.n][w]+o;return s.p
    def blk(s,i):
        if i not in s.c:
            B=2**18;h={'Range':f'bytes={i*B}-{min(s.n,(i+1)*B)-1}'}
            r=s.S.get(s.u,headers=h,timeout=40)
            if r.status_code!=206: r=s.S.get(u,headers=h,timeout=40);s.u=r.url
            assert r.status_code==206
            s.c[i]=r.content
        return s.c[i]
    def read(s,k=-1):
        if k<0:k=s.n-s.p
        k=min(k,s.n-s.p);B=2**18;o=b''
        while len(o)<k:
            q=s.p//B;d=s.blk(q)[s.p-q*B:][:k-len(o)];o+=d;s.p+=len(d)
        return o
z=zipfile.ZipFile(F());n=[i for i in z.infolist() if i.filename.endswith('.m') and i.filename.startswith('sharable')]
for i in n:
    b=i.filename.split('/')[-1]
    if b in('create_filter.m','FilterDataNewGeneralized.m','YWcalculateGeneralized.m','psd_signal.m','display_psdB.m','hyperparameter_finder.m'):
        print('\n=====',i.filename); 
        if 'Best Channel' in i.filename or 'Fig 1' in i.filename or b=='create_filter.m': print(z.read(i).decode('latin1')[:4000])
E
(cd $TMPDIR/w && timeout 100 $OLDPWD/executed/anjum-2024/.venv/bin/python -I getcode.py > code.txt 2>&1; wc code.txt) &
cat > $TMPDIR/w/t2.py <<'E'
import sys,os; E='entries/anjum-2024'
src=open(E+'/leapd.py').read()
old="""            for l in range(min(L, C - g * L)):
                c = g * L + l
                for t in range(T):
                    y[t] = buf[PAD + t, l]
                _autocorr(y, ac[c, b])
                _burg(y, Y[h, 1], Y[h, 2], refl[c, b])"""
new="""            lanes = min(L, C - g * L)
            for i in range(0, T, 256):                        # transposed in blocks that stay in the cache
                for l in range(lanes):
                    for t in range(i, min(i + 256, T)):
                        out[l, t] = buf[PAD + t, l]
            for l in range(lanes):
                c = g * L + l
                _autocorr(out[l], ac[c, b])
                _burg(out[l], Y[h, 1], Y[h, 2], refl[c, b])"""
assert old in src
s2=src.replace(old,new).replace("buf = W[h]; y = Y[h, 0]","buf = W[h]; out = O[h]").replace("    Y = np.empty((nt, 3, T))","    Y = np.empty((nt, 3, T)); O = np.empty((nt, L, T))")
strict=s2.replace('FM = {"contract", "reassoc", "nsz", "arcp"}','FM = False')
D=os.environ['TMPDIR']+'/w/'
open(D+'l0.py','w').write(src);open(D+'l1.py','w').write(s2);open(D+'l2.py','w').write(strict)
sys.path.insert(0,D)
import l0,l1,l2,numpy as np,time,pickle
raw=pickle.load(open(D+'raw.pkl','rb'))[2]
X=l0.prep(raw[0][:, :80000]); B=l0.BANDS[::8]; R={}
for n,m in (('orig',l0),('block',l1),('strict',l2)):
    m.encode(X[:, :4000],B[:4]); t=time.time(); R[n]=m.encode(X,B); print(n,round(time.time()-t,2))
for L_ in (8,12,40):
    r=np.empty((60,len(B),10));a=np.empty((60,len(B),11)); t=time.time(); l1._extract(np.ascontiguousarray(X),l1.design(B),r,a,L_,4); print('lanes',L_,round(time.time()-t,2), np.abs(r-R['block'][0]).max())
print('block same',np.abs(R['orig'][0]-R['block'][0]).max()); d=np.abs(R['orig'][0]-R['strict'][0]); print('strict vs fast by order',d.max((0,1)))
i=np.argsort(-d.max((0,2)))[:12]; print([(B[j],float(d[:,j].max().round(4))) for j in i])
E
sleep 0; executed/anjum-2024/.venv/bin/python $TMPDIR/w/t2.py; wait; cat $TMPDIR/w/code.txt
```

```
620  1179 14719 code.txt
orig 1.96
block 2.12
strict 2.64
lanes 8 2.37 0.0
lanes 12 2.06 0.0
lanes 40 2.1 0.0
block same 0.0
strict vs fast by order [3.96349620e-14 3.77475828e-15 3.88578059e-15 3.77475828e-15
 2.88657986e-15 3.55271368e-15 7.67830244e-13 3.19444471e-11
 6.74144169e-08 4.71504796e-05]
[((2, 7), 0.0), ((4, 10), 0.0), ((3, 12), 0.0), ((11, 16), 0.0), ((9, 15), 0.0), ((2, 15), 0.0), ((18, 23), 0.0), ((6, 17), 0.0), ((14, 21), 0.0), ((5, 17), 0.0), ((10, 19), 0.0), ((7, 18), 0.0)]

===== sharable code/Best Channel Selection OptVer/Code/create_filter.m
function [sos,g]=create_filter(Fs,filtr)

start_f=filtr(1,2);
if(size(filtr,1)==1 || filtr(2,3)==1)
    stop_f= Fs/2-.6;
else
[... 612 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/t3.py <<'E'
import sys,os; D=os.environ['TMPDIR']+'/w/'; sys.path.insert(0,D)
if len(sys.argv)>1:
    import llvmlite.binding as ll
    f=ll.get_host_cpu_features().flatten(); os.environ['NUMBA_CPU_FEATURES']=f+',-prefer-256-bit'; os.environ['NUMBA_CPU_NAME']=ll.get_host_cpu_name()
import l0,numpy as np,time,pickle,numba as nb
raw=pickle.load(open(D+'raw.pkl','rb'))[2]
X=l0.prep(raw[0][:, :80000]); B=l0.BANDS[::8]
@nb.njit(parallel=True)
def onlyf(xi,S,W):
    for w in nb.prange(3*len(S)): 
        h=nb.get_thread_id(); l0._filtfilt(xi[w%3],S[w//3],W[h],np.empty((6,20)),np.empty((6,20)))
@nb.njit(parallel=True)
def onlyb(X,n,out):
    T=X.shape[1]
    for w in nb.prange(60*n): l0._burg(X[w%60],np.empty(T),np.empty(T),out[w])
@nb.njit(parallel=True)
def onlya(X,n,out):
    for w in nb.prange(60*n): l0._autocorr(X[w%60],out[w])
xi=np.stack([X[g*20:g*20+20].T.copy() for g in range(3)]); S=l0.design(B); W=np.empty((4,X.shape[1]+72,20)); o=np.empty((60*51,10)); a=np.empty((60*51,11))
onlyf(xi[:,:500],S[:1],np.empty((4,572,20))); onlyb(X[:,:500],1,o); onlya(X[:,:500],1,a); l0.encode(X[:,:500],B[:2])
for n,f in (('filter',lambda:onlyf(xi,S,W)),('burg',lambda:onlyb(X,51,o)),('autocorr',lambda:onlya(X,51,a)),('all',lambda:l0.encode(X,B))):
    t=time.time(); f(); print(n,round(time.time()-t,2))
E
P=executed/anjum-2024/.venv/bin/python; $P $TMPDIR/w/t3.py; echo AVX512; $P $TMPDIR/w/t3.py 1
```

```
filter 2.13
burg 1.51
autocorr 1.49
all 1.91
AVX512
filter 2.23
burg 1.44
autocorr 1.52
all 2.15
```

**Agent**

Those timings are contaminated: the warm-up used a different array layout, so each function was recompiled inside its timer. Measuring again properly.

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -i 's/onlyf(xi\[:,:500\],S\[:1\],np.empty((4,572,20)))/onlyf(xi,S[:1],W)/; s/onlyb(X\[:,:500\],1,o); onlya(X\[:,:500\],1,a); l0.encode(X\[:,:500\],B\[:2\])/onlyb(X,1,o); onlya(X,1,a); l0.encode(X,B[:1])/; s/S=l0.design(B)/S=l0.design(B).copy()/' t3.py
P=$OLDPWD/executed/anjum-2024/.venv/bin/python; $P t3.py; echo AVX512; $P t3.py 1
```

```
filter 0.66
burg 0.68
autocorr 0.63
all 1.89
AVX512
filter 0.76
burg 0.63
autocorr 0.6
all 2.14
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/mk.py <<'E'
import re
E='entries/anjum-2024/leapd.py'
s=open(E).read()
a=s.index('@nb.njit(fastmath=FM, error_model="numpy")\ndef _sums'); b=s.index('@nb.njit(error_model="numpy")\ndef _burg')
s=s[:a]+'''@nb.njit(error_model="numpy")
def _dots(f, b, p, q, r):
    """sums of f*b, f*f and b*b, in 32 partial sums each, added in a fixed order"""
    p[:] = 0; q[:] = 0; r[:] = 0
    n = f.shape[0]
    e = n - n % 32
    for j in range(0, e, 32):
        u = f[j:j + 32]; w = b[j:j + 32]
        for i in range(32):
            p[i] += u[i] * w[i]
            q[i] += u[i] * u[i]
            r[i] += w[i] * w[i]
    for i in range(n - e):
        p[i] += f[e + i] * b[e + i]
        q[i] += f[e + i] * f[e + i]
        r[i] += b[e + i] * b[e + i]
    x = 0.0; y = 0.0; z = 0.0
    for i in range(32):
        x += p[i]; y += q[i]; z += r[i]
    return x, y + z


'''+s[b:]
s=s.replace('''    f[:] = y; b[:] = y
    num, den = _sums(f[1:], b[:T - 1])''','''    s1 = np.empty(32); s2 = np.empty(32); s3 = np.empty(32)
    f[:] = y; b[:] = y
    num, den = _dots(f[1:], b[:T - 1], s1, s2, s3)''').replace("_sums(f[m + j:m + e], b[j - 1:e - 1])","_dots(f[m + j:m + e], b[j - 1:e - 1], s1, s2, s3)")
a=s.index('@nb.njit(fastmath=FM, error_model="numpy")\ndef _autocorr'); b=s.index('@nb.njit(parallel=True, error_model="numpy")\ndef _extract(')
s=s[:a]+'''@nb.njit(error_model="numpy")
def _dot32(a, b, p):
    p[:] = 0
    n = a.shape[0]
    e = n - n % 32
    for j in range(0, e, 32):
        u = a[j:j + 32]; w = b[j:j + 32]
        for i in range(32):
            p[i] += u[i] * w[i]
    for i in range(n - e):
        p[i] += a[e + i] * b[e + i]
    s = 0.0
    for i in range(32):
        s += p[i]
    return s


@nb.njit(error_model="numpy")
def _autocorr(y, out):
    T = y.shape[0]
    p = np.empty(32)
    out[:] = 0
    for i in range(0, T, 1024):
        for m in range(KMAX + 1):
            e = min(i + 1024, T - m)
            if e > i:
                out[m] += _dot32(y[i:e], y[i + m:e + m], p)


'''+s[b:]
s=s.replace('fastmath=FM, ','').replace('FM = {"contract", "reassoc", "nsz", "arcp"}\n','')
import os
open(os.environ['TMPDIR']+'/w/l3.py','w').write(s)
E
cat > $TMPDIR/w/t4.py <<'E'
import sys,os; D=os.environ['TMPDIR']+'/w/'; sys.path.insert(0,D)
import l0,l3,numpy as np,time,pickle,hashlib
raw=pickle.load(open(D+'raw.pkl','rb'))[2]
X=l0.prep(raw[0][:, :80000]); B=l0.BANDS[::8]; R={}
for n,m in (('orig',l0),('new',l3)):
    m.encode(X,B[:1])
    for _ in range(2): t=time.time(); R[n]=m.encode(X,B); print(n,round(time.time()-t,2))
print('refl diff by order',np.abs(R['orig'][0]-R['new'][0]).max((0,1))); print('ac rel',np.abs(R['orig'][1]/R['new'][1]-1).max())
print(hashlib.sha256(X.tobytes()).hexdigest()[:12],hashlib.sha256(R['new'][0].tobytes()).hexdigest()[:16])
E
cd $TMPDIR/w; P=$OLDPWD/executed/anjum-2024/.venv/bin/python; $P mk.py; $P t4.py; echo 'as an AVX2 (haswell) processor'; NUMBA_CPU_NAME=haswell NUMBA_CPU_FEATURES= $P t4.py | tail -1
```

```
orig 1.89
orig 1.88
new 2.42
new 2.34
refl diff by order [3.10862447e-15 3.33066907e-15 3.88578059e-15 3.99680289e-15
 3.10862447e-15 5.66213743e-15 5.82089932e-13 3.22758487e-11
 6.78287067e-08 4.74581852e-05]
ac rel 1.5169421274663364e-11
0e9c993e7cd7 1a3a78fd7d95f82e
as an AVX2 (haswell) processor
0e9c993e7cd7 1a3a78fd7d95f82e
Shell cwd was reset to
```

**Agent**

Bit-identical output under both processor targets, so that problem is fixable. It is slower, though, so I'm looking at which part costs and whether allowing FMA alone keeps it identical.

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed 's/@nb.njit(error_model="numpy", cache=False)/@nb.njit(fastmath={"contract"}, error_model="numpy")/; s/@nb.njit(error_model="numpy")/@nb.njit(fastmath={"contract"}, error_model="numpy")/' l3.py > l4.py; grep -c contract l4.py
cat > t5.py <<'E'
import sys,os; D=os.environ['TMPDIR']+'/w/'; sys.path.insert(0,D)
import importlib,numpy as np,time,pickle,numba as nb,hashlib
raw=pickle.load(open(D+'raw.pkl','rb'))[2]
l=importlib.import_module(sys.argv[1])
X=l.prep(raw[0][:, :80000]); B=l.BANDS[::8]
fi,bu,au=l._filtfilt,l._burg,l._autocorr
@nb.njit(parallel=True)
def onlyf(xi,S,W):
    for w in nb.prange(3*len(S)): 
        h=nb.get_thread_id(); fi(xi[w%3],S[w//3],W[h],np.empty((6,20)),np.empty((6,20)))
@nb.njit(parallel=True)
def onlyb(X,n,out):
    T=X.shape[1]
    for w in nb.prange(60*n): bu(X[w%60],np.empty(T),np.empty(T),out[w])
@nb.njit(parallel=True)
def onlya(X,n,out):
    for w in nb.prange(60*n): au(X[w%60],out[w])
xi=np.stack([X[g*20:g*20+20].T.copy() for g in range(3)]); S=l.design(B).copy(); W=np.empty((4,X.shape[1]+72,20)); o=np.empty((60*51,10)); a=np.empty((60*51,11))
onlyf(xi,S[:1],W); onlyb(X,1,o); onlya(X,1,a); l.encode(X,B[:1])
for n,f in (('filter',lambda:onlyf(xi,S,W)),('burg',lambda:onlyb(X,51,o)),('autocorr',lambda:onlya(X,51,a)),('all',lambda:l.encode(X,B))):
    t=time.time(); r=f(); print(n,round(time.time()-t,2),end=' ')
print(hashlib.sha256(r[0].tobytes()).hexdigest()[:16])
E
P=$OLDPWD/executed/anjum-2024/.venv/bin/python; $P t5.py l3; $P t5.py l4;  NUMBA_CPU_NAME=haswell NUMBA_CPU_FEATURES= $P t5.py l4; NUMBA_CPU_NAME=znver3 NUMBA_CPU_FEATURES= $P t5.py l4
```

```
11
filter 0.7 burg 0.96 autocorr 0.42 all 2.36 1a3a78fd7d95f82e
filter 0.69 burg 0.86 autocorr 0.4 all 2.17 d3e4389431e6de04
filter 0.64 burg 0.84 autocorr 0.59 all 2.34 d3e4389431e6de04
filter 0.62 burg 0.88 autocorr 0.6 all 2.4 d3e4389431e6de04
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/mk2.py <<'E'
import os
D=os.environ['TMPDIR']+'/w/'
s=open(D+'l4.py').read()
s=s.replace('''@nb.njit(parallel=True, error_model="numpy")
def _search(''','''@nb.njit(fastmath={"contract"}, error_model="numpy")
def _eigen(S, P):
    """eigenvectors (rows of P, largest eigenvalue first) of the symmetric matrix S by Jacobi's method; S is overwritten"""
    K = S.shape[0]
    P[:] = 0
    for i in range(K):
        P[i, i] = 1
    for sweep in range(30):
        big = 0.0
        for i in range(K - 1):
            for j in range(i + 1, K):
                x = S[i, j]
                o = x * x / (S[i, i] * S[j, j])
                big = max(big, o)
                if o < 1e-32:
                    continue
                z = (S[j, j] - S[i, i]) / (2 * x)
                t = 1 / (abs(z) + np.sqrt(1 + z * z))
                if z < 0:
                    t = -t
                c = 1 / np.sqrt(1 + t * t); w = c * t
                a = S[i, i] - t * x; b = S[j, j] + t * x
                for d in range(K):
                    p = S[i, d]; q = S[j, d]
                    S[i, d] = c * p - w * q
                    S[j, d] = w * p + c * q
                for d in range(K):
                    S[d, i] = S[i, d]; S[d, j] = S[j, d]
                S[i, i] = a; S[j, j] = b; S[i, j] = 0.0; S[j, i] = 0.0
                for d in range(K):
                    p = P[i, d]; q = P[j, d]
                    P[i, d] = c * p - w * q
                    P[j, d] = w * p + c * q
        if big < 1e-18:                                       # convergence is quadratic
            break
    for i in range(K - 1):                                    # sort
        m = i
        for j in range(i + 1, K):
            if S[j, j] > S[m, m]:
                m = j
        if m != i:
            x = S[i, i]; S[i, i] = S[m, m]; S[m, m] = x
            for d in range(K):
                x = P[i, d]; P[i, d] = P[m, d]; P[m, d] = x


@nb.njit(fastmath={"contract"}, error_model="numpy")
def cv_index_fast(A, low, fold, nf, d, S, M, cnt, C, P, m):
    """cv_index from the scatter matrices of each class and fold (used in the search only)"""
    N, K = A.shape
    S[:, :, :K, :K] = 0; M[:, :, :K] = 0; cnt[:] = 0
    g = np.empty(K)
    for k in range(K):
        x = 0.0
        for i in range(N):
            x += A[i, k]
        g[k] = x / N
        for i in range(N):
            A[i, k] -= g[k]
    for i in range(N):
        c = 0 if low[i] else 1; v = fold[i]
        for t in (v, nf):                                     # its fold, and the total
            cnt[c, t] += 1
            for p in range(K):
                x = A[i, p]; M[c, t, p] += x
                for q in range(K):
                    S[c, t, p, q] += x * A[i, q]
    for c in range(2):
        for v in range(nf):
            n = cnt[c, nf] - cnt[c, v]
            for p in range(K):
                m[p] = (M[c, nf, p] - M[c, v, p]) / n
            for p in range(K):
                for q in range(K):
                    C[p, q] = S[c, nf, p, q] - S[c, v, p, q] - n * m[p] * m[q]
            _eigen(C[:K, :K], P[:K, :K])
            for i in range(N):
                if fold[i] == v:
                    s = 0.0
                    for q in range(K - 1, 0, -1):
                        x = 0.0
                        for k in range(K):
                            x += P[q, k] * (A[i, k] - m[k])
                        s += x * x
                        d[c, i, q - 1] = s


@nb.njit(parallel=True, error_model="numpy")
def _search(''')
s=s.replace('''        r = np.empty(N)
        for K in range(2, KMAX + 1):
            I = cv_index(lpc_matrix(R[:, c, b], K), low, fold)
''','''        r = np.empty(N); nf = fold.max() + 1
        S = np.empty((2, nf + 1, KMAX, KMAX)); M = np.empty((2, nf + 1, KMAX)); cnt = np.empty((2, nf + 1))
        C2 = np.empty((KMAX, KMAX)); Q = np.empty((KMAX, KMAX)); mm = np.empty(KMAX); d = np.empty((2, N, KMAX))
        for K in range(2, KMAX + 1):
            cv_index_fast(lpc_matrix(R[:, c, b], K), low, fold, nf, d, S, M, cnt, C2, Q, mm)
            I = np.sqrt(d[0]); I = I / (I + np.sqrt(d[1]))
''')
open(D+'l5.py','w').write(s)
E
cat > $TMPDIR/w/t6.py <<'E'
import sys,os; D=os.environ['TMPDIR']+'/w/'; sys.path.insert(0,D)
import l4,l5,numpy as np,time,pickle
info,ch,raw,P=pickle.load(open(D+'raw.pkl','rb'))
c=[list(ch).index(x) for x in ['P8','CP1','P4','F4']]; B=l4.BANDS
f=D+'Rsmall.npy'
if not os.path.exists(f):
    t=time.time(); np.save(f,np.stack([l4.encode(l4.prep(x[c]),B)[0] for x in raw])); print('enc',time.time()-t)
R=np.load(f); print(R.shape)
M,A,low=P.MOCA.to_numpy(float),P.AGE.to_numpy(float),P.impaired.to_numpy()
fold=l4.stratified_folds(low,10,np.random.default_rng(0)); out={}
for n,m in (('qr',l4),('scatter',l5)):
    m.search(R[:,:,:2],M,A,low,fold); t=time.time(); out[n]=m.search(R,M,A,low,fold)[0]; print(n,round(time.time()-t,2),'s for 4 electrodes; x15 =',round(15*(time.time()-t),1))
a,b=out['qr'],out['scatter']; k=np.isfinite(a); e=np.where(k,np.abs(np.where(k,a-b,0)),0)
print('diff rho: max by K',e.max((0,1,3)).round(5),'share >1e-6',np.mean(e[k]>1e-6))
print(l4.best(a)); print(l5.best(b))
E
cd $TMPDIR/w; P=$OLDPWD/executed/anjum-2024/.venv/bin/python; $P mk2.py; $P t6.py
```

```
/tmp/claude-1001/w/t6.py:13: RuntimeWarning: invalid value encountered in subtract
  a,b=out['qr'],out['scatter']; k=np.isfinite(a); e=np.where(k,np.abs(np.where(k,a-b,0)),0)
enc 243.83804321289062
(149, 4, 406, 10)
qr 4.94 s for 4 electrodes; x15 = 74.1
scatter 5.2 s for 4 electrodes; x15 = 78.0
diff rho: max by K [0.      0.      0.      0.00072 0.03781 0.29939 0.44957 0.48324 0.42064] share >1e-6 0.3265188834154351
        rho  band   K  n
0  0.377128   303   9  4
1  0.443560   146  10  3
2  0.468237   320   7  4
3  0.320504   121   7  1
        rho  band   K  n
0  0.395402   298  10  6
1  0.443560   146  10  3
2  0.468237   320   7  4
3  0.320504   121   7  1
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/t7.py <<'E'
import sys,os; D=os.environ['TMPDIR']+'/w/'; sys.path.insert(0,D)
s=open(D+'l4.py').read()
assert 'if off < 1e-14:' in s
s=s.replace('        if off < 1e-14:\n','        if off < 1e-8:                                        # convergence is quadratic\n')
a=s.index('@nb.njit(fastmath={"contract"}, error_model="numpy")\ndef _dot('); b=s.index('@nb.njit(fastmath={"contract"}, error_model="numpy")\ndef components(')
s=s[:a]+'''@nb.njit(fastmath={"contract"}, error_model="numpy")
def _dot(a, b):
    """a fixed order of addition (eight partial sums), so that the result does not depend on the processor"""
    n = a.shape[0]
    p0 = p1 = p2 = p3 = p4 = p5 = p6 = p7 = 0.0
    e = n - n % 8
    for i in range(0, e, 8):
        x = a[i:i + 8]; y = b[i:i + 8]
        p0 += x[0] * y[0]; p1 += x[1] * y[1]; p2 += x[2] * y[2]; p3 += x[3] * y[3]
        p4 += x[4] * y[4]; p5 += x[5] * y[5]; p6 += x[6] * y[6]; p7 += x[7] * y[7]
    s = ((p0 + p4) + (p2 + p6)) + ((p1 + p5) + (p3 + p7))
    for i in range(e, n):
        s += a[i] * b[i]
    return s


'''+s[b:]
open(D+'l6.py','w').write(s)
import l0,l4,l6,numpy as np,time,pickle
info,ch,raw,P=pickle.load(open(D+'raw.pkl','rb')); R=np.load(D+'Rsmall.npy')
M,A,low=P.MOCA.to_numpy(float),P.AGE.to_numpy(float),P.impaired.to_numpy()
fold=l0.stratified_folds(low,10,np.random.default_rng(0)); out={}
for n,m in (('orig',l0),('contract',l4),('early stop',l6)):
    m.search(R[:,:,:2].copy(),M,A,low,fold); t=time.time(); out[n]=m.search(R,M,A,low,fold)[0]; print(n,round(time.time()-t,2),'s; x15 =',round(15*(time.time()-t),1))
a=out['orig']
for n in ('contract','early stop'):
    b=out[n]; k=np.isfinite(a); e=np.abs(a[k]-b[k]); print(n,'max diff rho',e.max(),'share>1e-9',np.mean(e>1e-9))
    print(l0.best(b).to_string())
E
cd $TMPDIR/w; P=$OLDPWD/executed/anjum-2024/.venv/bin/python; $P t7.py; date -u
```

```
orig 0.7 s; x15 = 10.5
contract 0.76 s; x15 = 11.4
early stop 0.92 s; x15 = 13.7
contract max diff rho 0.003089538600597911 share>1e-9 0.016023535851122057
        rho  band   K  n
0  0.377128   303   9  4
1  0.443560   146  10  3
2  0.468237   320   7  4
3  0.320504   121   7  1
early stop max diff rho 0.0054521309025646475 share>1e-9 0.015147783251231527
        rho  band   K  n
0  0.377128   303   9  4
1  0.443560   146  10  3
2  0.468237   320   7  4
3  0.320504   121   7  1
Tue Dec 29 19:47:56 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/mk3.py <<'E'
import os
D=os.environ['TMPDIR']+'/w/'
s=open(D+'l4.py').read()
s=s.replace('        if off < 1e-14:\n','        if off < 1e-8:                                        # convergence is quadratic\n')
s=s.replace('''@nb.njit(parallel=True, error_model="numpy")
def _search(''','''LANES = 12                                                    # at least the number of folds, a multiple of 4


@nb.njit(fastmath={"contract"}, error_model="numpy")
def _dist2_folds(A, rows, fold, nf, d, V, R, m, P):
    """_dist2 for every fold of one class at once: rows are the members of the class, each lane leaves out
    one fold, and d[i, q - 1] gets the squared distance of participant i to the subspace of its own fold.
    The same Householder QR and one-sided Jacobi as in components, done side by side."""
    N, K = A.shape; n = len(rows)
    s = np.empty(LANES); h = np.empty(LANES); g = np.empty(LANES)
    aa = np.empty(LANES); bb = np.empty(LANES); ab = np.empty(LANES); co = np.empty(LANES); si = np.empty(LANES)
    cnt = np.zeros(LANES)
    for i in range(n):
        for l in range(LANES):
            cnt[l] += fold[rows[i]] != l
    for k in range(K):
        mk = m[k]; mk[:] = 0
        for i in range(n):
            x = A[rows[i], k]; f = fold[rows[i]]
            for l in range(LANES):
                mk[l] += x
            mk[f] -= x
        # the fold's own sum is taken again without the left-out rows, so that nothing is lost by subtraction
        for l in range(nf):
            x = 0.0
            for i in range(n):
                if fold[rows[i]] != l:
                    x += A[rows[i], k]
            mk[l] = x
        for l in range(LANES):
            mk[l] /= cnt[l]
        for i in range(n):
            x = A[rows[i], k]; v = V[k, i]
            for l in range(LANES):
                v[l] = x - mk[l]
            v[fold[rows[i]]] = 0.0
    R[:K, :K] = 0
    for q in range(K):
        s[:] = 0
        for i in range(q, n):
            v = V[q, i]
            for l in range(LANES):
                s[l] += v[l] * v[l]
        v = V[q, q]; r = R[q, q]
        for l in range(LANES):
            x = np.sqrt(s[l])
            x = -x if v[l] > 0 else x
            r[l] = x
            h[l] = 2 * x * (x - v[l])
            v[l] -= x
        for k in range(q + 1, K):
            g[:] = 0
            for i in range(q, n):
                v = V[q, i]; u = V[k, i]
                for l in range(LANES):
                    g[l] += v[l] * u[l]
            for l in range(LANES):
                g[l] = 2 * g[l] / h[l]
            for i in range(q, n):
                v = V[q, i]; u = V[k, i]
                for l in range(LANES):
                    u[l] -= g[l] * v[l]
            R[q, k] = V[k, q]
    for sweep in range(30):
        off = 0.0
        for i in range(K - 1):
            for j in range(i + 1, K):
                aa[:] = 0; bb[:] = 0; ab[:] = 0
                for k in range(K):
                    x = R[i, k]; y = R[j, k]
                    for l in range(LANES):
                        aa[l] += x[l] * x[l]; bb[l] += y[l] * y[l]; ab[l] += x[l] * y[l]
                for l in range(LANES):
                    o = abs(ab[l]) / np.sqrt(aa[l] * bb[l])
                    g[l] = o
                    e = 2 * ab[l] if ab[l] != 0 else 1e-300
                    z = (bb[l] - aa[l]) / e
                    z = min(max(z, -1e150), 1e150)
                    t = 1 / (abs(z) + np.sqrt(1 + z * z))
                    t = -t if z < 0 else t
                    c = 1 / np.sqrt(1 + t * t)
                    co[l] = c; si[l] = c * t
                for l in range(LANES):
                    off = max(off, g[l])
                for k in range(K):
                    x = R[i, k]; y = R[j, k]
                    for l in range(LANES):
                        p = x[l]; q_ = y[l]
                        x[l] = co[l] * p - si[l] * q_
                        y[l] = si[l] * p + co[l] * q_
        if off < 1e-8:
            break
    sv = np.empty(K)
    for f in range(nf):
        for i in range(K):
            x = 0.0
            for k in range(K):
                x += R[i, k, f] * R[i, k, f]
            sv[i] = np.sqrt(x)
        o = np.argsort(-sv)
        for i in range(K):
            for k in range(K):
                P[f, i, k] = R[o[i], k, f] / sv[o[i]]
    for i in range(N):
        f = fold[i]; x = 0.0
        for k in range(K):
            s[k] = A[i, k] - m[k, f]
        for q in range(K - 1, 0, -1):
            c = 0.0
            for k in range(K):
                c += P[f, q, k] * s[k]
            x += c * c
            d[i, q - 1] = x


@nb.njit(parallel=True, error_model="numpy")
def _search(''')
s=s.replace('''        r = np.empty(N)
        for K in range(2, KMAX + 1):
            I = cv_index(lpc_matrix(R[:, c, b], K), low, fold)
''','''        r = np.empty(N); nf = fold.max() + 1
        V = np.empty((KMAX, N, LANES)); Q = np.empty((KMAX, KMAX, LANES)); m = np.empty((KMAX, LANES))
        P = np.empty((LANES, KMAX, KMAX)); d = np.empty((2, N, KMAX))
        for K in range(2, KMAX + 1):
            A = lpc_matrix(R[:, c, b], K)
            for g in range(2):
                _dist2_folds(A, np.flatnonzero(low == (g == 0)), fold, nf, d[g], V, Q, m, P)
            I = np.sqrt(d[0]); I = I / (I + np.sqrt(d[1]))
''')
# means: simple form
a=s.index("        mk = m[k]; mk[:] = 0\n"); b=s.index("        for l in range(LANES):\n            mk[l] /= cnt[l]")
s=s[:a]+'''        mk = m[k]
        for l in range(LANES):
            x = 0.0
            for i in range(n):
                if fold[rows[i]] != l:
                    x += A[rows[i], k]
            mk[l] = x
'''+s[b:]
open(D+'l7.py','w').write(s)
E
cd $TMPDIR/w; sed -i "s/^s=open(D+'l4.py').read()$/s=''/; /^assert/d; /^s=s.replace('        if off/d" t7.py
python3 - <<'E'
import os
p=os.environ['TMPDIR']+'/w/t7.py'; s=open(p).read()
i=s.index("s=''"); j=s.index("import l0,l4,l6")
s=s[:i]+s[j:].replace('l0,l4,l6','l0,l4,l7').replace("('early stop',l6)","('lanes',l7)").replace("'contract','early stop'","'contract','lanes'")
s+='''
b=out['lanes'];e=np.where(np.isfinite(a),np.abs(np.nan_to_num(a,neginf=0)-np.nan_to_num(b,neginf=0)),0);print('max by K',e.max((0,1,3)).round(6)); i=np.argsort(-e.max((0,2,3)))[:8]; print([(l0.BANDS[j],e[:,j].max().round(5)) for j in i])
'''
open(p,'w').write(s)
E
P=$OLDPWD/executed/anjum-2024/.venv/bin/python; $P mk3.py; $P t7.py
```

```
orig 0.73 s; x15 = 11.0
contract 0.75 s; x15 = 11.2
lanes 0.74 s; x15 = 11.1
contract max diff rho 0.003089538600597911 share>1e-9 0.016023535851122057
        rho  band   K  n
0  0.377128   303   9  4
1  0.443560   146  10  3
2  0.468237   320   7  4
3  0.320504   121   7  1
lanes max diff rho 0.00657770534630505 share>1e-9 0.01562671045429666
        rho  band   K  n
0  0.377128   303   9  4
1  0.443560   146  10  3
2  0.468237   320   7  4
3  0.320504   121   7  1
max by K [0.       0.       0.       0.       0.       0.000185 0.000567 0.002896
 0.006578]
[((2, 7), np.float64(0.00658)), ((4, 9), np.float64(0.00311)), ((2, 8), np.float64(0.0029)), ((6, 11), np.float64(0.00262)), ((4, 10), np.float64(0.00222)), ((3, 9), np.float64(0.00221)), ((4, 12), np.float64(0.00207)), ((3, 8), np.float64(0.00197))]
Shell cwd was reset to
```

**Agent**

Correct, but no faster, so the bottleneck is somewhere else. A quick single-thread breakdown will show where.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/t8.py <<'E'
import sys,os; D=os.environ['TMPDIR']+'/w/'; sys.path.insert(0,D)
import l4,l7,numpy as np,time,pickle,numba as nb
P=pickle.load(open(D+'raw.pkl','rb'))[3]; R=np.load(D+'Rsmall.npy'); low=P.impaired.to_numpy()
fold=l4.stratified_folds(low,10,np.random.default_rng(0))
As={K:l4.lpc_matrix(R[:,0,200].copy(),K) for K in range(2,11)}
N=149; rows=[np.flatnonzero(low==(g==0)) for g in range(2)]
W=[np.empty((10,N,12)),np.empty((10,10,12)),np.empty((10,12)),np.empty((12,10,10)),np.empty((2,N,10))]
def tm(f,n=200):
    f(); t=time.perf_counter()
    for _ in range(n): f()
    return round((time.perf_counter()-t)/n*1e6,1)
@nb.njit
def srt(x,n):
    r=0
    for _ in range(n): r+=np.argsort(x)[0]
    return r
@nb.njit
def lp(R,n):
    for _ in range(n): l4.lpc_matrix(R,10)
for K in (2,4,6,8,10):
    def lanes():
        for g in range(2): l7._dist2_folds(As[K],rows[g],fold,10,W[4][g],W[0],W[1],W[2],W[3])
    print(K,'orig us',tm(lambda:l4.cv_index(As[K],low,fold)),'lanes us',tm(lanes))
x=np.random.default_rng(0).random(149); print('argsort us',tm(lambda:srt(x,100))/100, 'lpc',tm(lambda:lp(R[:,0,200].copy(),10))/10)
E
cd $TMPDIR/w; $OLDPWD/executed/anjum-2024/.venv/bin/python t8.py
```

```
2 orig us 27.2 lanes us 16.5
4 orig us 54.2 lanes us 37.3
6 orig us 93.6 lanes us 70.5
8 orig us 139.5 lanes us 130.3
10 orig us 214.9 lanes us 183.2
argsort us 1.537 lpc 30.52
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > mk4.py <<'E'
import os
D=os.environ['TMPDIR']+'/w/'; s=open(D+'l7.py').read()
a=s.index("                for l in range(LANES):\n                    o = abs(ab[l])"); b=s.index("                for k in range(K):\n                    x = R[i, k]; y = R[j, k]\n                    for l in range(LANES):\n                        p = x[l]")
s=s[:a]+'''                for l in range(LANES):
                    g[l] = ab[l] * ab[l] / (aa[l] * bb[l])
                    z = (bb[l] - aa[l]) / (2 * ab[l] + 1e-300)
                    t = np.copysign(1 / (np.abs(z) + np.sqrt(1 + z * z)), z)
                    c = 1 / np.sqrt(1 + t * t)
                    co[l] = c; si[l] = c * t
                for l in range(LANES):
                    if g[l] > off:
                        off = g[l]
'''+s[b:]
s=s.replace("        if off < 1e-8:\n            break\n    sv","        if off < 1e-16:                                       # squared cosine; convergence is quadratic\n            break\n    sv")
# means via lanes with weights
a=s.index("        mk = m[k]\n        for l in range(LANES):\n            x = 0.0"); b=s.index("        for l in range(LANES):\n            mk[l] /= cnt[l]")
s=s[:a]+'''        mk = m[k]; mk[:] = 0
        for i in range(n):
            x = A[rows[i], k]; w = V[K - 1, i]; f = fold[rows[i]]
            for l in range(LANES):
                w[l] = x
            w[f] = 0.0
            for l in range(LANES):
                mk[l] += w[l]
'''+s[b:]
open(D+'l8.py','w').write(s)
E
P=$OLDPWD/executed/anjum-2024/.venv/bin/python; $P mk4.py
sed 's/l7/l8/g' t8.py > t9.py; $P t9.py; sed 's/l7/l8/g' t7.py > t10.py; $P t10.py | grep -E "x15|max"; date -u
```

```
2 orig us 27.1 lanes us 13.8
4 orig us 47.3 lanes us 30.3
6 orig us 82.1 lanes us 58.3
8 orig us 122.4 lanes us 103.9
10 orig us 192.9 lanes us 168.0
argsort us 1.4380000000000002 lpc 30.7
orig 0.68 s; x15 = 10.2
contract 0.74 s; x15 = 11.1
lanes 0.73 s; x15 = 11.0
contract max diff rho 0.003089538600597911 share>1e-9 0.016023535851122057
lanes max diff rho 0.00657770534630505 share>1e-9 0.01562671045429666
max by K [0.       0.       0.       0.       0.       0.000185 0.000567 0.002896
Tue Dec 29 19:50:33 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > mk5.py <<'E'
import os
D=os.environ['TMPDIR']+'/w/'; s=open(D+'l4.py').read()
s=s.replace('        if off < 1e-14:\n','        if off < 1e-8:                                        # convergence is quadratic\n')
# order of the filter as an argument; autocorrelations only on request
s=s.replace('''def design(bands):
    """butter(6, band) as six sections g (1 - z^-2) / (1 + a1 z^-1 + a2 z^-2): rows g, a1, a2"""
    S = np.zeros((len(bands), 6, 3))''','''def design(bands, order=6):
    """butter(order, band) as sections g (1 - z^-2) / (1 + a1 z^-1 + a2 z^-2): rows g, a1, a2. As in the
    2020 code (create_filter.m: "[z,p,k] = butter(Order,Ws); [sos,g] = zp2sos(z,p,k);", Order = 6), the
    sections come from the poles, never from the transfer function, and a band has 2 x order poles."""
    S = np.zeros((len(bands), order, 3))''').replace('signal.butter(6, b, "bandpass", fs=FS, output="zpk")','signal.butter(order, b, "bandpass", fs=FS, output="zpk")').replace("np.full(6, k ** (1 / 6))","np.full(order, k ** (1 / order))")
s=s.replace("    N = T + 2 * PAD\n    for i in range(PAD):","    N = T + 2 * PAD; J = s.shape[0]\n    for i in range(PAD):").replace("for q in range(6):  ","for q in range(J):  ").replace("            for q in range(6):\n                g = s[q, 0]","            for q in range(J):\n                g = s[q, 0]")
s=s.replace("def _extract(X, S, refl, ac, L, nt):","def _extract(X, S, refl, ac, L, nt, want_ac):").replace("                _autocorr(y, ac[c, b])\n","                if want_ac:\n                    _autocorr(y, ac[c, b])\n")
a=s.index("def encode(X, bands):"); b=s.index("def yule_walker(ac):")
s=s[:a]+'''def encode(X, bands, order=6, autocorr=False):
    """Burg reflection coefficients [channel, band, 10] and, if asked for, autocorrelations [channel, band, 11]"""
    refl = np.empty((len(X), len(bands), KMAX))
    ac = np.empty((len(X), len(bands), KMAX + 1)) if autocorr else np.empty((1, 1, 1))
    _extract(np.ascontiguousarray(X), design(bands, order), refl, ac, min(20, len(X)), 4, autocorr)
    return (refl, ac) if autocorr else refl


'''+s[b:]
open(D+'l9.py','w').write(s)
E
cat > t11.py <<'E'
import sys,os; D=os.environ['TMPDIR']+'/w/'; sys.path.insert(0,D)
import l0,l9,numpy as np,time,pickle
info,ch,raw,P=pickle.load(open(D+'raw.pkl','rb')); R=np.load(D+'Rsmall.npy')
M,A,low=P.MOCA.to_numpy(float),P.AGE.to_numpy(float),P.impaired.to_numpy(); fold=l0.stratified_folds(low,10,np.random.default_rng(0))
l9.search(R[:,:,:2].copy(),M,A,low,fold)
for _ in range(3): t=time.time(); l9.search(R,M,A,low,fold); print('search x15',round(15*(time.time()-t),1))
X=l9.prep(raw[0]); l9.encode(X,l9.BANDS[:1]); s=0;n=0
for i in (3,40,80,120):
    t=time.time(); x=l9.prep(raw[i]); r=l9.encode(x,l9.BANDS[i%8::8]); s+=time.time()-t; n+=x.shape[1]*len(range(i%8,406,8))
tot=sum(x.shape[1] for x in raw)*406
print('encode all, min',round(s/n*tot/60,1))
r,a=l9.encode(X[:, :80000],l9.BANDS[::40],autocorr=True); r0,a0=l0.encode(X[:, :80000],l0.BANDS[::40]); print(np.abs(r-r0)[...,:7].max(),np.abs(a/a0-1).max())
t=time.time(); l9.encode(X[:, :80000],l9.BANDS[::8],3); print('order 3',time.time()-t)
from scipy import signal
for o in (3,6):
    S=l9.design([(2,29)],o)[0]; w,h=signal.freqz_sos(np.column_stack([S[:,0],0*S[:,0],-S[:,0],np.ones(o),S[:,1],S[:,2]]),fs=500); w2,h2=signal.freqz_sos(signal.butter(o,(2,29),'bandpass',fs=500,output='sos'),fs=500); print(o,np.abs(h-h2).max())
E
P=$OLDPWD/executed/anjum-2024/.venv/bin/python; $P mk5.py; $P t11.py
```

```
Exit code 1
search x15 12.8
search x15 12.7
search x15 11.7
encode all, min 37.8
3.7969627442180354e-14 8.548717289613705e-15
Traceback (most recent call last):
  File "/tmp/claude-1001/w/t11.py", line 13, in <module>
    t=time.time(); l9.encode(X[:, :80000],l9.BANDS[::8],3); print('order 3',time.time()-t)
                   ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/claude-1001/w/l9.py", line 299, in encode
    _extract(np.ascontiguousarray(X), design(bands, order), refl, ac, min(20, len(X)), 4, autocorr)
                                      ~~~~~~^^^^^^^^^^^^^^
  File "/tmp/claude-1001/w/l9.py", line 149, in design
    S[i] = np.column_stack([np.full(order, k ** (1 / order)), -2 * p.real, np.abs(p) ** 2])
           ~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "executed/anjum-2024/.venv/lib/python3.13/site-packages/numpy/lib/_shape_base_impl.py", line 648, in column_stack
    return _nx.concatenate(arrays, 1)
           ~~~~~~~~~~~~~~~^^^^^^^^^^^
ValueError: all the input array dimensions except for the concatenation axis must match exactly, but along dimension 0, the array at index 0 has size 3 and the array at index 1 has size 2
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > mk6.py <<'E'
import os
D=os.environ['TMPDIR']+'/w/'; E='entries/anjum-2024/leapd.py'
s=open(E).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
rep('''os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numba as nb''','''os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
if platform.machine() in ("x86_64", "AMD64"):                 # the same machine code on every x86-64 processor
    os.environ["NUMBA_CPU_NAME"] = "haswell"                  # (AVX2 and FMA), see "Rounding" above
    os.environ["NUMBA_CPU_FEATURES"] = ""
import numba as nb''')
rep("import os\n\n","import os\nimport platform\n\n")
rep('        if off < 1e-14:\n','        if off < 1e-8:                                        # convergence is quadratic\n')
a=s.index("def design(bands):"); b=s.index('@nb.njit(fastmath=FM, error_model="numpy", cache=False)')
s=s[:a]+'''def design(bands, order=6):
    """butter(order, band) as sections g (1 - z^-2) / (1 + a1 z^-1 + a2 z^-2): rows g, a1, a2. As in
    create_filter.m of the 2020 code ("[z,p,k] = butter(Order,Ws); [sos,g] = zp2sos(z,p,k);", Order = 6), the
    sections come from the poles and not from the transfer function; the band-pass has 2 x order poles."""
    S = np.zeros((len(bands), order, 3))
    for i, b in enumerate(bands):
        _, p, k = signal.butter(order, b, "bandpass", fs=FS, output="zpk")
        c = p[p.imag > 1e-12]
        c = c[np.argsort(np.abs(c))]
        real = np.sort(p[np.abs(p.imag) <= 1e-12].real)       # a wide band of odd order has two real poles
        a1 = np.concatenate([-(real[::2] + real[1::2]), -2 * c.real])
        a2 = np.concatenate([real[::2] * real[1::2], np.abs(c) ** 2])
        S[i] = np.column_stack([np.full(order, k ** (1 / order)), a1, a2])
    return S


'''+s[b:]
rep("    N = T + 2 * PAD\n    for i in range(PAD):","    N = T + 2 * PAD\n    J = s.shape[0]\n    for i in range(PAD):")
rep("        for q in range(6):                                    # steady","        for q in range(J):                                    # steady")
rep("            for q in range(6):\n                g = s[q, 0]","            for q in range(J):\n                g = s[q, 0]")
a=s.index('@nb.njit(fastmath=FM, error_model="numpy")\ndef _autocorr'); b=s.index('@nb.njit(parallel=True, error_model="numpy")\ndef _extract(')
s=s[:a]+'''@nb.njit(fastmath=FM, error_model="numpy")
def _dot(a, b):
    s = 0.0
    for i in range(a.shape[0]):
        s += a[i] * b[i]
    return s


@nb.njit(error_model="numpy")
def _autocorr(y, out):
    T = y.shape[0]
    out[:] = 0
    for i in range(0, T, 1024):
        for m in range(KMAX + 1):
            e = min(i + 1024, T - m)
            if e > i:
                out[m] += _dot(y[i:e], y[i + m:e + m])


'''+s[b:]
rep('''@nb.njit(fastmath=FM, error_model="numpy")
def _dot(a, b):
    s = 0.0
    for i in range(a.shape[0]):
        s += a[i] * b[i]
    return s


@nb.njit(error_model="numpy")
def components''','''@nb.njit(error_model="numpy")
def components''')
rep("def _extract(X, S, refl, ac, L, nt):","def _extract(X, S, refl, ac, L, nt, want_ac):")
rep("                _autocorr(y, ac[c, b])\n","                if want_ac:\n                    _autocorr(y, ac[c, b])\n")
rep("z1 = np.empty((6, L)); z2 = np.empty((6, L))","z1 = np.empty((S.shape[1], L)); z2 = np.empty((S.shape[1], L))")
a=s.index("def encode(X, bands):"); b=s.index("def yule_walker(ac):")
s=s[:a]+'''def encode(X, bands, order=6, autocorr=False):
    """Burg reflection coefficients [channel, band, 10] and, if asked for, autocorrelations [channel, band, 11]"""
    refl = np.empty((len(X), len(bands), KMAX))
    ac = np.empty((len(X), len(bands), KMAX + 1)) if autocorr else np.empty((1, 1, 1))
    _extract(np.ascontiguousarray(X), design(bands, order), refl, ac, min(20, len(X)), 4, autocorr)
    return (refl, ac) if autocorr else refl


'''+s[b:]
open(D+'n1.py','w').write(s)
E
sed "s/l9/n1/g; s/^search.*//" t11.py > t12.py; cat >> t12.py <<'E'
import hashlib
print('X',hashlib.sha256(X.tobytes()).hexdigest()[:12],'refl',hashlib.sha256(r.tobytes()).hexdigest()[:12])
E
P=$OLDPWD/executed/anjum-2024/.venv/bin/python; $P mk6.py && $P t12.py && $P - <<'E'
import os; os.environ["NPY_DISABLE_CPU_FEATURES"]="AVX512F AVX512CD AVX512_SKX AVX512_CLX AVX512_CNL AVX512_ICL AVX512_SPR"
import sys; sys.path.insert(0,os.environ['TMPDIR']+'/w')
import n1,pickle,hashlib
raw=pickle.load(open(os.environ['TMPDIR']+'/w/raw.pkl','rb'))[2]; X=n1.prep(raw[0]); print('X without AVX512 in numpy',hashlib.sha256(X.tobytes()).hexdigest()[:12])
E
date -u
```

```
search x15 10.0
search x15 10.3
search x15 10.1
encode all, min 31.0
0.0 0.0
order 3 1.333153486251831
3 2.4987341985208774e-13
6 3.4904748014082827e-13
X 2865e81ced17 refl 3b0a98970434
X without AVX512 in numpy 2865e81ced17
Tue Dec 29 19:53:02 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > mk7.py <<'E'
import os
D=os.environ['TMPDIR']+'/w/'; s=open(D+'n1.py').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
rep('''@nb.njit(error_model="numpy")
def components''','''@nb.njit(fastmath=FM, error_model="numpy")
def _axpy(u, g, v):
    for i in range(u.shape[0]):
        u[i] -= g * v[i]


@nb.njit(fastmath=FM, error_model="numpy")
def _sum(a):
    s = 0.0
    for i in range(a.shape[0]):
        s += a[i]
    return s


@nb.njit(error_model="numpy")
def components''')
rep('''                for i in range(n - q):
                    u[i] -= g * v[i]
''','''                _axpy(u, g, v)
''')
rep('''@nb.njit(parallel=True, error_model="numpy")
def _search(R, low, fold, zs, za, zsa, outA, outB):
    """zs, za: standardized ranks of score and age; zsa: their correlation"""
''','''@nb.njit(error_model="numpy")
def _cv_sorted(A, cut, I, buf, d):
    """cv_index for coefficients A [K, participant] sorted by class (impaired first) and then by fold;
    cut[c, v] is where fold v of class c starts. The same steps as _dist2, on slices"""
    K, N = A.shape; nf = cut.shape[1] - 1
    m = np.empty(K)
    for c in range(2):
        a = cut[c, 0]; b = cut[c, nf]
        for v in range(nf):
            s = cut[c, v]; e = cut[c, v + 1]; n = (b - a) - (e - s)
            V = buf[:K * n].reshape((K, n))
            for k in range(K):
                V[k, :s - a] = A[k, a:s]; V[k, s - a:] = A[k, e:b]
                m[k] = _sum(V[k]) / n
                V[k] -= m[k]
            P = components(V)
            for g in range(2):
                for i in range(cut[g, v], cut[g, v + 1]):
                    x = 0.0
                    for q in range(K - 1, 0, -1):
                        y = 0.0
                        for k in range(K):
                            y += P[q, k] * (A[k, i] - m[k])
                        x += y * y
                        d[c, q - 1, i] = x
    for q in range(K - 1):
        for i in range(N):
            x = np.sqrt(d[0, q, i])
            I[q, i] = x / (x + np.sqrt(d[1, q, i]))


@nb.njit(parallel=True, error_model="numpy")
def _search(R, cut, zs, za, zsa, outA, outB):
    """R, zs, za in the order of _cv_sorted; zs, za: standardized ranks of score and age; zsa: their correlation"""
''')
rep('''        r = np.empty(N)
        for K in range(2, KMAX + 1):
            I = cv_index(lpc_matrix(R[:, c, b], K), low, fold)
            for n in range(K - 1):
                o = np.argsort(I[:, n])
''','''        r = np.empty(N); buf = np.empty(KMAX * N); d = np.empty((2, KMAX, N)); I = np.empty((KMAX, N))
        for K in range(2, KMAX + 1):
            _cv_sorted(lpc_matrix(R[:, c, b], K).T.copy(), cut, I, buf, d)
            for n in range(K - 1):
                o = np.argsort(I[n])
''')
rep('''    _search(R, np.asarray(low), fold, z[0], z[1], float(z[0] @ z[1]), A, B)
''','''    low = np.asarray(low); o = np.lexsort((fold, ~low)); nf = fold.max() + 1
    n = np.stack([np.bincount(fold[low == c], minlength=nf) for c in (True, False)])
    cut = np.zeros((2, nf + 1), int); cut[:, 1:] = np.cumsum(n, 1); cut[1] += low.sum()
    _search(R[o], cut, z[0][o], z[1][o], float(z[0] @ z[1]), A, B)
''')
open(D+'n2.py','w').write(s)
E
cat > t13.py <<'E'
import sys,os; D=os.environ['TMPDIR']+'/w/'; sys.path.insert(0,D)
import n2,n1,numpy as np,time,pickle
info,ch,raw,P=pickle.load(open(D+'raw.pkl','rb')); R=np.load(D+'Rsmall.npy')
M,A,low=P.MOCA.to_numpy(float),P.AGE.to_numpy(float),P.impaired.to_numpy(); fold=n1.stratified_folds(low,10,np.random.default_rng(0)); o={}
for n,m in (('n1',n1),('n2',n2)):
    m.search(R[:,:,:2].copy(),M,A,low,fold)
    for _ in range(3): t=time.time(); o[n]=m.search(R,M,A,low,fold); print(n,'x15',round(15*(time.time()-t),1))
for j in (0,1):
    a,b=o['n1'][j],o['n2'][j]; k=np.isfinite(a); e=np.where(k,np.abs(np.where(k,a,0)-np.where(k,b,0)),0); print('max diff by K',e.max((0,1,3)).round(6),'share>1e-9',np.mean(e[k]>1e-9)); print(n1.best(a).equals(n2.best(b)))
E
P=$OLDPWD/executed/anjum-2024/.venv/bin/python; $P mk7.py && $P t13.py; date -u
```

```
n1 x15 11.4
n1 x15 10.7
n1 x15 10.0
n2 x15 9.3
n2 x15 9.1
n2 x15 10.7
max diff by K [0.00000e+00 0.00000e+00 0.00000e+00 2.65000e-04 7.26000e-04 1.75240e-02
 5.42910e-02 3.40619e-01 3.37623e-01] share>1e-9 0.1142583470169677
False
max diff by K [0.00000e+00 0.00000e+00 0.00000e+00 2.94000e-04 7.22000e-04 1.45720e-02
 4.66810e-02 3.20606e-01 3.58284e-01] share>1e-9 0.11119321291735085
False
Tue Dec 29 19:53:56 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > mk8.py <<'E'
import os
D=os.environ['TMPDIR']+'/w/'
for i,o in (('n1','n3'),('n2','n4')):
    s=open(D+i+'.py').read()
    s=s.replace('''    N, K = A.shape
    d = np.empty((2, N, K - 1))
''','''    N, K = A.shape
    A = centred(A)
    d = np.empty((2, N, K - 1))
''')
    assert s.count('A = centred(A)')==2
    s=s.replace('''@nb.njit(error_model="numpy")
def cv_index(''','''@nb.njit(error_model="numpy")
def centred(A):
    """A less its mean over participants. Distances do not change, and the fold means then lose no digits
    against the spread along the smallest components, which for high orders is close to rounding"""
    B = np.empty_like(A)
    for k in range(A.shape[1]):
        s = 0.0
        for i in range(A.shape[0]):
            s += A[i, k]
        s /= A.shape[0]
        for i in range(A.shape[0]):
            B[i, k] = A[i, k] - s
    return B


@nb.njit(error_model="numpy")
def cv_index(''')
    s=s.replace("_cv_sorted(lpc_matrix(R[:, c, b], K).T.copy()","_cv_sorted(centred(lpc_matrix(R[:, c, b], K)).T.copy()")
    open(D+o+'.py','w').write(s)
E
sed 's/n2/n4/g; s/n1/n3/g' t13.py > t14.py
cat >> t14.py <<'E'
print(n3.best(o['n3'][0])); print(n4.best(o['n4'][0]))
# other sources of rounding: participants in another order
p=np.random.default_rng(1).permutation(149); q=n4.search(R[p],M[p],A[p],low[p],fold[p])[0]; a=o['n4'][0]; k=np.isfinite(a); d=np.abs(a[k]-q[k]); print('permuted: max',d.max(),'share>1e-6',np.mean(d>1e-6),'>0.01',np.mean(d>.01)); print(n4.best(q))
r2=R*(1+1e-15*np.random.default_rng(2).choice([-1,1],R.shape)); q=n4.search(r2,M,A,low,fold)[0]; d=np.abs(a[k]-q[k]); print('last digit of the coefficients changed: max',d.max(),'share>0.01',np.mean(d>.01)); print(n4.best(q))
E
P=$OLDPWD/executed/anjum-2024/.venv/bin/python; $P mk8.py && $P t14.py; date -u
```

```
n3 x15 10.3
n3 x15 10.5
n3 x15 10.2
n4 x15 10.4
n4 x15 9.9
n4 x15 9.4
max diff by K [0.0000e+00 0.0000e+00 0.0000e+00 0.0000e+00 0.0000e+00 8.2000e-05
 3.4300e-04 4.3960e-03 2.2418e-02] share>1e-9 0.014874110563765737
False
max diff by K [0.       0.       0.       0.       0.       0.       0.000301 0.005363
 0.018233] share>1e-9 0.014094143404488233
False
        rho  band   K  n
0  0.377128   303   9  4
1  0.443560   146  10  3
2  0.468237   320   7  4
3  0.320504   121   7  1
        rho  band   K  n
0  0.377128   303   9  4
1  0.443560   146  10  3
[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > c5.py <<'E'
import pickle,os,numpy as np
from scipy import signal
info,ch,raw,P=pickle.load(open(os.environ['TMPDIR']+'/w/raw.pkl','rb')); ch=list(ch)
z=[x[ch.index('Cz'),2000:60000].astype(float) for x in raw]
def top(D,n=5):
    D=np.stack(D); C=np.corrcoef(D); C[np.tril_indices(len(C))]=0; o=np.argsort(-np.abs(C).ravel())[:n]
    return [(P.participant_id[i//149],P.participant_id[i%149],round(C.ravel()[i],3)) for i in o],C
a,C=top([np.diff(x[::4]) for x in z]); print('as in notebook',a)
i,j=np.unravel_index(np.abs(C).argmax(),C.shape)
for lo,hi in ((1,45),(1,55),(55,65),(65,124)):
    s=signal.butter(4,(lo,hi),'bandpass',fs=500,output='sos'); a,c=top([signal.sosfiltfilt(s,x) for x in z],3); print(lo,hi,'that pair',round(c[i,j],3),'top',a)
for q in (i,j,0,50):
    f,p=signal.welch(z[q],500,nperseg=1000); print(P.participant_id[q],P.EEG[q],'sd',z[q].std().round(1),'peak above 20 Hz',f[f>20][p[f>20].argmax()],'share of 55-65 Hz in >1Hz power',round(p[(f>=55)&(f<=65)].sum()/p[f>1].sum(),3), 'share in differenced 125Hz', )
# across lags, up to 2 s, 1-45 Hz
s=signal.butter(4,(1,45),'bandpass',fs=500,output='sos'); Y=np.stack([signal.sosfiltfilt(s,x)[::4] for x in z]); Y-=Y.mean(1,keepdims=True); Y/=np.sqrt((Y**2).sum(1,keepdims=True))
import scipy.fft as sf
F=sf.rfft(Y,2*Y.shape[1],axis=1); m=np.zeros((149,149))
for q in range(149): m[q]=np.abs(sf.irfft(F[q].conj()*F,axis=1)).max(1)
np.fill_diagonal(m,0); u=np.unravel_index(m.argmax(),m.shape); print('any lag, 1-45 Hz: max',m.max().round(3),[P.participant_id[k] for k in u],'that pair',m[i,j].round(3))
E
P=$OLDPWD/executed/anjum-2024/.venv/bin/python; $P c5.py; date -u
```

```
as in notebook [('sub-121', 'sub-133', np.float64(-0.671)), ('sub-080', 'sub-113', np.float64(0.668)), ('sub-046', 'sub-121', np.float64(0.65)), ('sub-060', 'sub-089', np.float64(-0.649)), ('sub-060', 'sub-121', np.float64(0.642))]
1 45 that pair -0.029 top [('sub-068', 'sub-087', np.float64(0.108)), ('sub-005', 'sub-040', np.float64(-0.093)), ('sub-009', 'sub-040', np.float64(0.084))]
1 55 that pair -0.176 top [('sub-121', 'sub-133', np.float64(-0.176)), ('sub-144', 'sub-149', np.float64(-0.163)), ('sub-060', 'sub-121', np.float64(0.153))]
55 65 that pair -0.78 top [('sub-080', 'sub-113', np.float64(0.924)), ('sub-030', 'sub-035', np.float64(-0.898)), ('sub-013', 'sub-127', np.float64(-0.872))]
65 124 that pair -0.193 top [('sub-089', 'sub-121', np.float64(-0.307)), ('sub-144', 'sub-149', np.float64(-0.276)), ('sub-014', 'sub-121', np.float64(-0.273))]
sub-121 Control1211 sd 4.1 peak above 20 Hz 60.0 share of 55-65 Hz in >1Hz power 0.901 share in differenced 125Hz
sub-133 Control1331 sd 15.2 peak above 20 Hz 60.0 share of 55-65 Hz in >1Hz power 0.397 share in differenced 125Hz
sub-001 PD1001 sd 44.1 peak above 20 Hz 60.0 share of 55-65 Hz in >1Hz power 0.047 share in differenced 125Hz
sub-051 PD1501 sd 14.1 peak above 20 Hz 60.0 share of 55-65 Hz in >1Hz power 0.049 share in differenced 125Hz
any lag, 1-45 Hz: max 0.724 ['sub-087', 'sub-040'] that pair 0.061
Tue Dec 29 19:55:31 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > c6.py <<'E'
import pickle,os,time,numpy as np, scipy.fft as sf
from scipy import signal
info,ch,raw,P=pickle.load(open(os.environ['TMPDIR']+'/w/raw.pkl','rb')); ch=list(ch); t=time.time()
s=signal.butter(4,(1,45),'bandpass',fs=500,output='sos'); n=max(x.shape[1] for x in raw)//4+1; Y=np.zeros((149,n))
for i,x in enumerate(raw):
    y=signal.sosfiltfilt(s,x[ch.index('Cz')].astype(float))[::4]; q=5*1.4826*np.median(np.abs(y)); y=np.clip(y,-q,q); Y[i,:len(y)]=y/np.sqrt(y@y)
F=sf.rfft(Y,sf.next_fast_len(2*n),axis=1).astype(np.complex64); m=np.zeros((149,149))
for q in range(148): m[q,q+1:]=np.abs(sf.irfft(F[q].conj()*F[q+1:],axis=1,workers=4)).max(1)
o=np.argsort(-m.ravel())[:4]; print([(P.participant_id[i//149],P.participant_id[i%149],m.ravel()[i].round(3)) for i in o],round(time.time()-t),'s')
# what a 30 s overlap would give
Z=Y.copy(); y=raw[10][ch.index('Cz')]
a=Y[10].copy(); b=np.roll(Y[20],0); b[5000:5000+3750]=a[1000:1000+3750]*np.std(b[:9000])/np.std(a[:9000]); b/=np.sqrt(b@b); print('30 s copied from one into another:',np.abs(sf.irfft(sf.rfft(a,2*n).conj()*sf.rfft(b,2*n))).max().round(3))
import sys; sys.path.insert(0,os.environ['TMPDIR']+'/w'); import n3
bad=[]
for B in n3.BANDS:
    b,a=signal.butter(6,B,'bandpass',fs=500)
    if np.abs(np.roots(a)).max()>=1: bad.append(B)
print('tf unstable',len(bad),bad[:60])
b3=[B for B in n3.BANDS if np.abs(np.roots(signal.butter(3,B,'bandpass',fs=500)[1])).max()>=1]; print('order3 unstable',len(b3))
# response error of the tf form
f=np.arange(1,40,.25); e=[]
for B in n3.BANDS:
    b,a=signal.butter(6,B,'bandpass',fs=500); h=np.abs(signal.freqz(b,a,f,fs=500)[1]); g=np.abs(signal.freqz_sos(signal.butter(6,B,'bandpass',fs=500,output='sos'),f,fs=500)[1]); e.append(np.abs(h-g).max())
print('tf response off by >1% in',np.sum(np.array(e)>.01),'of 406')
# sub-087 left out, spectra
M,A,low=P.MOCA.to_numpy(float),P.AGE.to_numpy(float),P.impaired.to_numpy(); PS=[]
for x in raw: f_,p=n3.welch(n3.prep(x[[ch.index(c) for c in ('P4','P2','C4','F5')]])); PS.append(p)
PS=np.stack(PS); k=(P.participant_id!='sub-087').to_numpy(); print('sub-087 MoCA',M[~k])
for r in (False,True):
    bp=n3.band_power(f_,PS,r)
    print(r,[(c,b,tuple(np.round(n3.partial_spearman(bp[kk,i,j],M[kk],[A[kk]]),4) for kk in (k|True,k))) for c,b,i,j in (('P4','beta',0,3),('P2','alpha',1,2),('C4','gamma',2,4),('P2','delta',1,0),('F5','theta',3,1))])
E
P=$OLDPWD/executed/anjum-2024/.venv/bin/python; $P c6.py; date -u
```

```
[('sub-040', 'sub-087', np.float64(0.195)), ('sub-087', 'sub-095', np.float64(0.175)), ('sub-040', 'sub-095', np.float64(0.145)), ('sub-115', 'sub-135', np.float64(0.125))] 3 s
30 s copied from one into another: 0.184
tf unstable 53 [(2, 7), (2, 8), (2, 9), (2, 10), (2, 11), (2, 12), (2, 13), (2, 14), (2, 15), (2, 16), (2, 17), (2, 18), (2, 19), (2, 20), (2, 21), (2, 22), (2, 23), (2, 24), (2, 25), (2, 26), (2, 28), (2, 30), (3, 8), (3, 9), (3, 10), (3, 11), (3, 12), (3, 13), (3, 15), (3, 16), (3, 18), (3, 19), (4, 9), (4, 10), (4, 11), (4, 12), (4, 13), (4, 14), (4, 15), (5, 10), (5, 11), (5, 12), (5, 13), (5, 14), (6, 11), (6, 12), (6, 15), (7, 12), (7, 13), (8, 13), (8, 14), (9, 14), (10, 15)]
order3 unstable 0
tf response off by >1% in 127 of 406
sub-087 MoCA [26.]
False [('P4', 'beta', (array([3.242e-01, 1.000e-04]), array([3.248e-01, 1.000e-04]))), ('P2', 'alpha', (array([0.2902, 0.0003]), array([0.2911, 0.0003]))), ('C4', 'gamma', (array([0.2578, 0.0016]), array([0.2576, 0.0016]))), ('P2', 'delta', (array([0.2441, 0.0028]), array([0.2442, 0.0029]))), ('F5', 'theta', (array([-0.1537,  0.0621]), array([-0.1567,  0.058 ])))]
True [('P4', 'beta', (array([0.3664, 0.    ]), array([0.3676, 0.    ]))), ('P2', 'alpha', (array([0.2864, 0.0004]), array([0.2874, 0.0004]))), ('C4', 'gamma', (array([0.2501, 0.0022]), array([0.2502, 0.0022]))), ('P2', 'delta', (array([0.2489, 0.0023]), array([0.2491, 0.0023]))), ('F5', 'theta', (array([-0.1701,  0.0387]), array([-0.1731,  0.0361])))]
Tue Dec 29 19:55:58 UTC 2026
Shell cwd was reset to
```

**Agent**

Everything in the report can now be addressed. I'm writing the helper and the notebook changes, then a dry run on heavily shortened recordings.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/fin.py <<'E'
import os
D=os.environ['TMPDIR']+'/w/'; s=open(D+'n3.py').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
rep('''- Butterworth bandpass, butter(6, band) as second-order sections run forward and backward
  (create_filter.m, FilterDataNewGeneralized.m), and Burg's LPC: L.
''','''- Butterworth bandpass, butter(6, band) as second-order sections run forward and backward, and Burg's LPC: L.
  create_filter.m has "Order=6; ... [z,p,k] = butter(Order,Ws); [sos,g] = zp2sos(z,p,k);" and
  FilterDataNewGeneralized.m "M1=filtfilt(sos,g,double(M1));", so the code uses sections, not the transfer
  function, and a filter of 12 poles applied twice. The paper says "6th order"; butter(3, band), which has
  6 poles, is run in filter_checks.ipynb.
''')
rep('''- Spearman partial correlation given age, two-sided p from t with N - 3 degrees of freedom: R.
''','''- Spearman partial correlation given age, two-sided p from t with N - 3 degrees of freedom: R.

Rounding. LPC of order 7 to 10 in a narrow band is close to rounding precision, so for some combinations of
the search the last digit matters. The compiled code is therefore made for one instruction set (AVX2 with
FMA) on every x86-64 processor, which gives the same numbers on each, and the coefficients are centred before
the fold means are taken. The notebook shows what a change in the last digit does.
''')
rep('''    """for every participant: Burg reflection coefficients, autocorrelations and Welch spectra
    (after E), and the Welch spectra after E with the mean removed first (a variant)"""
    R, C, P, D = [], [], [], []''','''    """for every participant: Burg reflection coefficients and Welch spectra (after E), and the Welch
    spectra after E with the mean removed first (a variant)"""
    R, P, D = [], [], []''')
rep("        r, c = encode(X, bands)\n        f, p = welch(X)\n        R.append(r); C.append(c); P.append(p)","        f, p = welch(X)\n        R.append(encode(X, bands)); P.append(p)")
rep("return np.stack(R), np.stack(C), f, np.stack(P), np.stack(D)","return np.stack(R), f, np.stack(P), np.stack(D)")
open('entries/anjum-2024/leapd.py','w').write(s)
E
python3 $TMPDIR/w/fin.py
cat > $TMPDIR/w/ednb.py <<'E'
import nbformat
p='entries/anjum-2024/reproduce_anjum_2024.ipynb'; nb=nbformat.read(p,4); C={c.id:c for c in nb.cells}
def rep(i,a,b,n=1):
    c=C[f'cell-{i:03d}']; assert c.source.count(a)==n,(i,c.source.count(a),a); c.source=c.source.replace(a,b)
# B5
rep(4,'''print("distinct data files by checksum:", len(set(sums)), "| highest correlation of two recordings (Cz, differenced):", round(np.abs(C).max(), 3))
''','''i, j = np.unravel_index(np.abs(C).argmax(), C.shape)
print("distinct data files by checksum:", len(set(sums)), "| highest correlation of two recordings (Cz, differenced):", round(C[i, j], 3), "for", P.participant_id[i], "and", P.participant_id[j])
''')
new=nbformat.v4.new_code_cell('''# is any recording, or a part of one, deposited twice? the pair above by frequency, then all pairs at every lag
from scipy import signal
import scipy.fft as sfft
cz = [x[CI["Cz"]].astype(float) for x in RAW]
def bandpass(x, lo, hi): return signal.sosfiltfilt(signal.butter(4, (lo, hi), "bandpass", fs=500, output="sos"), x)
print(P.participant_id[i], "and", P.participant_id[j], "at Cz, samples 2000 to 60000:")
for lo, hi in ((1, 45), (55, 65)): print(f"  correlation from {lo} to {hi} Hz: {np.corrcoef(bandpass(cz[i][2000:60000], lo, hi), bandpass(cz[j][2000:60000], lo, hi))[0, 1]:.3f}")
for q in (i, j):
    f, p = signal.welch(cz[q], 500, nperseg=1000); print(f"  {P.participant_id[q]}: share of the power above 1 Hz that lies in 55 to 65 Hz: {p[(f >= 55) & (f <= 65)].sum() / p[f > 1].sum():.2f}")
z = np.stack([bandpass(x[2000:60000], 1, 45)[::4] for x in cz]); c = np.corrcoef(z); np.fill_diagonal(c, 0); print("highest correlation of any two recordings, 1 to 45 Hz, same samples:", np.abs(c).max().round(3))
n = max(map(len, cz)) // 4 + 1; Y = np.zeros((N, n))
for q, x in enumerate(cz):                                    # 5 to 45 Hz, clipped so that single transients do not dominate
    y = bandpass(x, 5, 45)[::4]; lim = 5 * 1.4826 * np.median(np.abs(y)); y = np.clip(y, -lim, lim); Y[q, :len(y)] = y / np.sqrt(y @ y)
F = sfft.rfft(Y, sfft.next_fast_len(2 * n), axis=1); top = np.zeros((N, N))
for q in range(N - 1): top[q, q + 1:] = np.abs(sfft.irfft(F[q].conj() * F[q + 1:], axis=1, workers=4)).max(1)
q = np.unravel_index(top.argmax(), top.shape); print("highest at any lag, 5 to 45 Hz, whole recordings:", top.max().round(3), "for", P.participant_id[q[0]], "and", P.participant_id[q[1]])
a, b = Y[10], Y[20].copy(); b[5000:8750] = a[1000:4750]; b /= np.sqrt(b @ b)
print("for comparison, 30 s of one recording copied into another gives", np.abs(sfft.irfft(sfft.rfft(a, 2 * n).conj() * sfft.rfft(b, 2 * n))).max().round(3))''')
new.id='cell-004b'
rep(9,"Burg's LPC up to order 10. This is the long step (about 40 minutes).","Burg's LPC up to order 10. This is the long step (about 30 minutes).")
rep(10,"R, AC, FREQ, PSD, PSD_DM","R, FREQ, PSD, PSD_DM")
rep(11,"decides is seed 0 with H-a. Variants (Yule-Walker LPC; the paper's electrodes and bands) use the first seed.","decides is seed 0 with H-a. A variant with the paper's electrodes and bands uses the first seed. Yule-Walker LPC, a filter of lower order\nand narrower bands are run on the paper's eight electrodes in `filter_checks.ipynb`.")
rep(12,'''        RYW = L.yule_walker(AC)
        VAR["Yule-Walker LPC"] = pack(L.best(L.search(RYW, MOCA, AGE, LOW, fold)[0]))
''','')
rep(13,'def coeffs(prm, name=None): return L.coefficients(RYW if name == "Yule-Walker LPC" else R, prm)\ndef held_out(prm, low, k, name=None, combine=L.geo_mean):\n    As = coeffs(prm, name); g','def coeffs(prm): return L.coefficients(R, prm)\ndef held_out(prm, low, k, combine=L.geo_mean):\n    As = coeffs(prm); g')
rep(13,"held_out(v.head(8), LOW, 0, n)","held_out(v.head(8), LOW, 0)")
rep(13,'''        o[f"mean {v}"] = (o["LOOCV"] + o[f"5-fold {v}"] + o[f"10-fold {v}"]) / 3
    return pd.DataFrame(o).T''','''        o[f"mean {v}"] = (o["LOOCV"] + o[f"5-fold {v}"] + o[f"10-fold {v}"]) / 3
    d = pd.DataFrame(o).T; d.loc[d.index != "LOOCV", ["p", "plin", "Flin", "pquad", "Fquad"]] = np.nan   # a p-value of pooled or averaged rounds means nothing
    return d''')
rep(13,'print(d.to_string(index=False, float_format=lambda x: f"{x:.4g}")); return d','print(d.to_string(index=False, float_format=lambda x: f"{x:.4g}"))')
chk_md=nbformat.v4.new_markdown_cell('''### How far the search depends on rounding and on one extreme recording

The reflection coefficients are changed in their last digit and the search is repeated with the first seed. Then the search is repeated
without sub-087, whose recording is about 150 times larger than the typical one. Neither decides an outcome.'''); chk_md.id='cell-013a'
chk=nbformat.v4.new_code_cell('''fold = L.stratified_folds(LOW, 10, rng(F2C)); g = rng(F2C, 0, 2)
B = L.search(R * (1 + 2.0 ** -52 * g.choice([-1, 1], R.shape)), MOCA, AGE, LOW, fold)[0]
ok = np.isfinite(RHO0); d = np.where(ok, np.abs(np.where(ok, B, 0) - np.where(ok, RHO0, 0)), 0); a_, b_ = L.best(RHO0), L.best(B); same = (a_[["band", "K", "n"]] == b_[["band", "K", "n"]]).all(axis=1)
print("last digit changed: share of combinations whose rho moves by more than 0.01, by order K:", {int(K): round(float((d[:, :, j][ok[:, :, j]] > .01).mean()), 4) for j, K in enumerate(L.KS)}, "| largest change", d.max().round(3))
t_ = pack(b_); i = L.geo_mean(L.loocv(coeffs(t_.head(8)), t_.head(8), LOW))[0]
print("electrodes that keep their band, K and n:", int(same.sum()), "of 60 | best eight:", list(t_.name[:8]), "| LOOCV rho", round(L.partial_spearman(i, MOCA, [AGE])[0], 3), "AUC", round(L.auc(i, LOW), 3), "| unchanged data:", list(TOP[MAIN].name), RES[MAIN, "all"].rho["LOOCV"].round(3), RES[MAIN, "all"].auc["LOOCV"].round(3))
k = (P.participant_id != "sub-087").to_numpy()
t_ = pack(L.best(L.search(R[k], MOCA[k], AGE[k], LOW[k], fold[k])[0])); As = L.coefficients(R[k], t_.head(8)); i = L.geo_mean(L.loocv(As, t_.head(8), LOW[k]))[0]
print("without sub-087 (MoCA", MOCA[~k][0], "): best eight", list(t_.name[:8]), "| named electrodes above 0.369:", int((t_.set_index("name").rho[NAMED] > .369).sum()), "| LOOCV rho", round(L.partial_spearman(i, MOCA[k], [AGE[k]])[0], 3), "AUC", round(L.auc(i, LOW[k]), 3))
for r in (False, True):
    b = L.band_power(FREQ, PSD, r); print("  S-b" if r else "  S-a", "| ".join(f"{n} at {e}: rho {q[0]:.3f}, p {q[1]:.2g} " for n, e, j in (("beta", "P4", 3), ("alpha", "P2", 2), ("gamma", "C4", 4), ("delta", "P2", 0), ("theta", "F5", 1)) for q in [L.partial_spearman(b[k][:, CI[e], j], MOCA[k], [AGE[k]])]))'''); chk.id='cell-013b'
# fig2c: null
rep(41,'''v = VAR["Yule-Walker LPC"].set_index("name").rho; print("Yule-Walker variant: named above 0.369:", int((v[NAMED] > .369).sum()), "| best eight:", list(VAR["Yule-Walker LPC"].name[:8]))
''','')
s=C['cell-041'].source; a=s.index("g = rng(F2C, 0, 1); null = []"); C['cell-041'].source=s[:a]+'''g = rng(F2C, 0, 1); null = []; SHUFFLES = 60
def combined(i, sc, low):
    """measures of a combined leave-one-out index, and its advantage over beta power at P4"""
    a, b = L.partial_spearman(i, sc, [AGE])[0], L.partial_spearman(POW["S-a"][:, CI["P4"], 3], sc, [AGE])[0]; l1, l2 = L.regression(i, sc, 1), L.regression(i, sc, 2)
    return dict(loocv_rho=a, rho_less_beta=a - abs(b), auc=L.auc(i, low), accuracy=L.detection(i, low)["acc"], R2_linear=l1["R2"], R2_quadratic=l2["R2"], LR_quadratic=2 * (l2["ll"] - l1["ll"]))
for _ in range(SHUFFLES):
    sc = MOCA[g.permutation(N)]; low = sc < 26; tab = pack(L.best(L.search(R, sc, AGE, low, L.stratified_folds(low, 10, g))[0])); i = L.geo_mean(L.loocv(L.coefficients(R, tab.head(8)), tab.head(8), low))[0]
    null.append(dict(median_electrode_rho=tab.rho.median(), eighth_best=tab.rho[7], best=tab.rho[0], **combined(i, sc, low)))
NULL = pd.DataFrame(null); TRUE = pd.Series(dict(median_electrode_rho=t_.rho.median(), eighth_best=t_.rho[7], best=t_.rho[0], **combined(LOO[MAIN], MOCA, LOW)))
NP = (1 + (NULL >= TRUE).sum()) / (1 + SHUFFLES)              # one-sided p against the search-matched null
print(f"\\nsearch repeated on {SHUFFLES} shuffles of the scores (true scores, null, and p for the true value being as high by chance):")
print(pd.DataFrame(dict(true=TRUE, null_mean=NULL.mean(), null_sd=NULL.std(), null_min=NULL.min(), null_max=NULL.max(), p=NP)).round(3).to_string())'''
# the null needs POW: defined later, so define band power before
rep(47,'''VARN = AC[:, p8, b29, 0] * np.prod(1 - K7 ** 2, 1)                    # Burg's noise variance, up to a common factor''','''AC0 = np.array([L.encode(L.prep(x[[p8]]), [(2, 29)], autocorr=True)[1][0, 0, 0] for x in RAW])       # energy of the filtered series
VARN = AC0 * np.prod(1 - K7 ** 2, 1)                                   # Burg's noise variance, up to a common factor''')
s=C['cell-056'].source; a=s.index('print("\\nreference: with shuffled scores'); C['cell-056'].source=s[:a]+'''print("\\nreference: with shuffled scores and the search repeated on them, LOOCV rho of the combined index:", NULL.loocv_rho.round(2).tolist())
print("true scores", round(TRUE.loocv_rho, 3), "| null mean", NULL.loocv_rho.mean().round(3), "| p", NP.loocv_rho.round(3))
# the parameters were chosen on the participants they are tested on; here the whole search is repeated inside each of ten outer folds
nested = []
for k in range(3):
    g = rng(T2, k, 1); outer = L.stratified_folds(LOW, 10, g); nest = np.empty(N)
    for v in range(10):
        tr = outer != v; tab = pack(L.best(L.search(R[tr], MOCA[tr], AGE[tr], LOW[tr], L.stratified_folds(LOW[tr], 10, g))[0])).head(8); As = L.coefficients(R, tab)
        nest[~tr] = L.geo_mean(np.stack([L.cv_index(As[j, :, :q.K].copy(), LOW, np.where(tr, 1, 0))[:, q.n - 1] for j, q in enumerate(tab.itertuples())]))[~tr]
    r = L.partial_spearman(nest, MOCA, [AGE]); nested.append(dict(split=k, rho=r[0], p=r[1], **L.detection(nest, LOW)))
print("\\nnot the paper's procedure: search inside each outer fold, three outer splits (calling everyone normal gives", round(100 * np.mean(~LOW), 1), "% accuracy)"); NESTED = pd.DataFrame(nested); verdicts(nested); print("means:", NESTED[["rho", "auc", "acc"]].mean().round(3).to_dict())'''
rep(56,"fn(s, v)","fn(s, v)") if 'fn(s, v)' in C['cell-056'].source else None
# claims built on the index: print the matched null beside
for i,k,t in ((59,"rho_less_beta","rho of LEAPD less that of beta power"),(70,"R2_linear","R2 of the linear model"),(73,"LR_quadratic","likelihood ratio of the quadratic model"),(82,"auc","AUC")):
    C[f'cell-{i:03d}'].source+=f'''
print("search-matched null (search repeated on {{}} shuffles), {t}: true {{:.3f}}, null mean {{:.3f}}, range {{:.3f}} to {{:.3f}}, p {{:.2f}}".format(SHUFFLES, TRUE.{k}, NULL.{k}.mean(), NULL.{k}.min(), NULL.{k}.max(), NP.{k}))'''
rep(59,"verdicts(rows)","verdicts(rows)")
C['cell-082'].source+='''
print("the same for accuracy: true {:.1f}, null mean {:.1f}, p {:.2f}".format(TRUE.accuracy, NULL.accuracy.mean(), NP.accuracy), "| search inside the outer folds: AUC", NESTED.auc.round(2).tolist(), "accuracy", NESTED.acc.round(1).tolist())'''
rep(53,"verdicts(rows)","verdicts(rows)")
out=[]
for c in nb.cells:
    out.append(c)
    if c.id=='cell-004': out.append(new)
    if c.id=='cell-013': out+= [chk_md,chk]
nb.cells=out
nbformat.write(nb,p)
E
cp entries/anjum-2024/reproduce_anjum_2024.ipynb $TMPDIR/w/orig.ipynb; executed/anjum-2024/.venv/bin/python $TMPDIR/w/ednb.py || python3 $TMPDIR/w/ednb.py; git diff --stat; sed -n 182,300p tools/entry.py | grep -n -i "tag\|sanity\|notebook" | head -20
```

```
entries/anjum-2024/leapd.py                   | 110 +++++++++++++--------
 entries/anjum-2024/reproduce_anjum_2024.ipynb | 131 ++++++++++++++++++++------
 tools/runner/chain.sh                         |   9 +-
 3 files changed, 182 insertions(+), 68 deletions(-)
10:    listed = [n["path"] for n in entry.get("notebooks", [])]
13:        report.error(rel / name, "notebook is not listed in entry.yaml")
15:        report.error(rel / "entry.yaml", f"listed notebook {name!r} does not exist")
57:            report.error(rel / name, "commit notebooks without outputs (clear them before committing)")
58:        if not any("sanity" in c.metadata.get("tags", []) for c in nb.cells if c.cell_type == "code"):
59:            report.error(rel / name, "no code cell tagged `sanity` (the data check; see docs/protocol.md)")
63:                report.error(rel / name, f"neither the notebook nor a helper names dataset {dandiset}")
66:                report.error(rel / name, f"neither the notebook nor a helper names version {version} "
[This command modified 1 file you've previously read: entries/anjum-2024/leapd.py. Call Read before editing.]
```

**Agent**

Now the second notebook: filter order, narrower bands and Yule-Walker on the paper's eight electrodes.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/nb2.py <<'E'
import nbformat as nf
p='entries/anjum-2024/filter_checks.ipynb'; nb=nf.v4.new_notebook(); nb.metadata=nf.read('entries/anjum-2024/reproduce_anjum_2024.ipynb',4).metadata
cells=[]
def md(s): cells.append(nf.v4.new_markdown_cell(s))
def code(s,tag=None):
    c=nf.v4.new_code_cell(s)
    if tag: c.metadata['tags']=[tag]
    cells.append(c)
md('''# Anjum et al. (2024): does the LEAPD search depend on the filter, the narrowest band and the LPC estimator?

A check beside `reproduce_anjum_2024.ipynb`, added after the first verification round. It decides no outcome.

**Paper and dataset.** [doi:10.1038/s41531-023-00602-0](https://doi.org/10.1038/s41531-023-00602-0), tested on [OPENNEURO:ds004584](https://openneuro.org/datasets/ds004584/versions/1.0.0), snapshot 1.0.0. The claims file was written from the version of record.

**What is open.** The paper says "6th order" Butterworth and gives neither the narrowest band nor the LPC estimator. The main notebook follows the group's 2020 code: `butter(6, band)`, which has 12 poles, bands wider than 4 Hz, and Burg's method. Here the search is repeated with `butter(3, band)`, which has 6 poles, with bands down to 2 Hz wide, and with the Yule-Walker estimator.

**Limits.** To keep the run short, only the eight electrodes named in the paper are encoded. fig2c-single-electrode-leapd can be judged in part (how many named electrodes reach 0.369, not their rank) and fig2d-frequency-ranges in full. The combined index is that of the paper's eight electrodes, not of the best eight found here.''')
code('''import time, zlib
import leapd as L
import numpy as np, pandas as pd
from scipy import signal
pd.set_option("display.width", 190); pd.set_option("display.max_columns", 30)
CLOCK = time.time()
FILES = L.list_files(); P = L.participants(FILES)
INFO, CH, RAW = L.load_all(FILES, P.participant_id)
NAMED = ["P8", "PO7", "CP1", "CP2", "P6", "O2", "P4", "F4"]
RAW = [x[[CH.index(c) for c in NAMED]] for x in RAW]
MOCA, AGE, LOW = P.MOCA.to_numpy(float), P.AGE.to_numpy(float), P.impaired.to_numpy(); N = len(P)''')
code('''MIN = np.array([x.shape[1] for x in RAW]) / 30000
print(N, "participants:", (P.GROUP == "PD").sum(), "PD,", (P.GROUP == "Control").sum(), "controls;", LOW.sum(), "with MoCA below 26 | electrodes", NAMED)
print("MoCA", MOCA.min(), "to", MOCA.max(), "| age", AGE.min(), "to", AGE.max(), "years | sampling rate", {i["srate"] for i in INFO}, "Hz | length", MIN.min().round(2), "to", MIN.max().round(2), "min | non-finite samples", sum(int((~np.isfinite(x)).sum()) for x in RAW))''','sanity')
md('''## The transfer-function form of the filter

The 2020 code builds the filter from its poles as second-order sections (`create_filter.m`: "[z,p,k] = butter(Order,Ws); [sos,g] = zp2sos(z,p,k);", with Order = 6), and `leapd.py` does the same. The transfer-function form, `[b,a] = butter(6, band)`, is not what that code uses. This cell shows for which of the 406 bands SciPy's version of that form fails.''')
code('''f = np.arange(1, 40, .25); rows = []
for order in (6, 3):
    bad, off = [], 0
    for band in L.BANDS:
        b, a = signal.butter(order, band, "bandpass", fs=500); s = signal.butter(order, band, "bandpass", fs=500, output="sos")
        if np.abs(np.roots(a)).max() >= 1: bad.append(band)
        off += np.abs(np.abs(signal.freqz(b, a, f, fs=500)[1]) - np.abs(signal.freqz_sos(s, f, fs=500)[1])).max() > .01
    rows.append((order, 2 * order, len(bad), int(off), max((b[0] for b in bad), default=None), max((b[1] for b in bad), default=None)))
print(pd.DataFrame(rows, columns=["butter order", "poles", "unstable bands of 406", "gain off by more than 0.01", "highest lower edge, unstable", "highest upper edge, unstable"]).to_string(index=False))''')
md('''## The search under each filter, band limit and estimator''')
code('''ALL = [(lo, hi) for lo in range(2, 35) for hi in range(lo + 2, 35)]; WIDE = np.array([hi - lo > 4 for lo, hi in ALL])
assert [b for b, w in zip(ALL, WIDE) if w] == L.BANDS
t = time.time(); R6, AC, R3 = [], [], []
for x in RAW:
    X = L.prep(x); r, c = L.encode(X, ALL, 6, True); R6.append(r); AC.append(c); R3.append(L.encode(X, ALL, 3))
R6, R3, YW = np.stack(R6), np.stack(R3), L.yule_walker(np.stack(AC)); print(len(ALL), "bands of 2 Hz and wider,", WIDE.sum(), "wider than 4 Hz;", round((time.time() - t) / 60, 1), "min")
SETTINGS = {"butter(6), over 4 Hz, Burg (main)": (R6[:, :, WIDE], L.BANDS), "butter(6), 2 Hz and over, Burg": (R6, ALL), "butter(3), over 4 Hz, Burg": (R3[:, :, WIDE], L.BANDS),
            "butter(3), 2 Hz and over, Burg": (R3, ALL), "butter(6), over 4 Hz, Yule-Walker": (YW[:, :, WIDE], L.BANDS)}''')
code('''def seed(claim, k=0): return zlib.crc32(f"anjum-2024/{claim}".encode()) + 1000 * k
BROAD, LOWF = ["P6", "CP1", "CP2", "P8"], ["PO7", "O2", "P4", "F4"]; rows, first = [], {}
for name, (R, bands) in SETTINGS.items():
    for k in range(5):
        fold = L.stratified_folds(LOW, 10, np.random.default_rng(seed("fig2c-single-electrode-leapd", k)))
        for h, rho in zip(("H-a", "H-b"), L.search(R, MOCA, AGE, LOW, fold)):
            t_ = L.best(rho); t_["chan"] = range(8); t_["name"] = NAMED; t_["lo"] = [bands[b][0] for b in t_.band]; t_["hi"] = [bands[b][1] for b in t_.band]; q = t_.set_index("name")
            i = L.geo_mean(L.loocv(L.coefficients(R, t_), t_, LOW))[0]; side = sum(q.hi[c] > 20 for c in BROAD) + sum(q.hi[c] <= 20 for c in LOWF); d = L.detection(i, LOW)
            rows.append(dict(setting=name, H=h, seed=k, named_above_0369=int((t_.rho > .369).sum()), median_rho=t_.rho.median(), on_their_side=side, loocv_rho=L.partial_spearman(i, MOCA, [AGE])[0], auc=d["auc"], acc=d["acc"]))
            if k == 0 and h == "H-a": first[name] = q
T = pd.DataFrame(rows); T["fig2d"] = np.where(T.on_their_side == 8, "reproduced", np.where(T.on_their_side >= 6, "partially_reproduced", "not_reproduced"))
print(T.to_string(index=False, float_format="%.3f"))''','check-filter-and-bands')
code('''print("first seed and range over the five seeds:")
for (s, h), g in T.groupby(["setting", "H"], sort=False):
    print(f"{s:36s} {h}", " | ".join(f"{c} {g[c].iloc[0]:.3g} ({g[c].min():.3g} to {g[c].max():.3g})" for c in ("named_above_0369", "on_their_side", "loocv_rho", "auc", "acc")))
print("\\nbest band (Hz), K and n of each named electrode, first seed, H-a:")
print(pd.DataFrame({s: [f"{int(q.lo[c])}-{int(q.hi[c])} K{int(q.K[c])} n{int(q.n[c])} {q.rho[c]:.3f}" for c in NAMED] for s, q in first.items()}, index=NAMED).T.to_string())
print("\\nwhole notebook:", round((time.time() - CLOCK) / 60, 1), "min")''')
md('RESULTPLACEHOLDER')
nb.cells=cells
for i,c in enumerate(cells): c.id=f'cell-{i:03d}'
nf.write(nb,p)
E
executed/anjum-2024/.venv/bin/python $TMPDIR/w/nb2.py
cat > $TMPDIR/w/dry.py <<'E'
# dry run: every code cell of a notebook, recordings cut to 8 s, fewer shuffles
import sys,os,time,nbformat,matplotlib; matplotlib.use('Agg')
sys.path.insert(0,'entries/anjum-2024'); import leapd as L, pickle
o=L.load_all
info,ch,raw,P=pickle.load(open(os.environ['TMPDIR']+'/w/raw.pkl','rb'))
def fake(*a,**k): return info,list(ch),raw
L.load_all=fake
nb=nbformat.read(sys.argv[1],4); g={'__name__':'x'}; full=sys.argv[2].split(',') if len(sys.argv)>2 else []
for c in nb.cells:
    if c.cell_type!='code' or 'finding' in str(c.metadata.get('tags')): continue
    t=time.time(); s=c.source.replace('SHUFFLES = 60','SHUFFLES = 2').replace('for k in range(3):','for k in range(1):').replace('for k in range(5):','for k in range(2):').replace('subs]','subs]')
    print('=====',c.id,flush=True)
    try: exec(compile(s,c.id,'exec'),g)
    except Exception:
        import traceback; traceback.print_exc(); print('STOP'); break
    print('  --',round(time.time()-t,1),'s',flush=True)
    if c.id=='cell-004b' or (c.id=='cell-002' and 'filter' in sys.argv[1]): g['RAW']=[x[:,:4000].copy() for x in g['RAW']]
E
time executed/anjum-2024/.venv/bin/python $TMPDIR/w/dry.py entries/anjum-2024/filter_checks.ipynb 2>&1 | cut -c1-260 | tail -90; date -u
```

```
===== cell-001
  -- 0.7 s
===== cell-002
149 participants: 100 PD, 49 controls; 64 with MoCA below 26 | electrodes ['P8', 'PO7', 'CP1', 'CP2', 'P6', 'O2', 'P4', 'F4']
MoCA 9.0 to 30.0 | age 48.0 to 86.0 years | sampling rate {500.0} Hz | length 2.01 to 5.71 min | non-finite samples 0
  -- 0.1 s
===== cell-004
 butter order  poles  unstable bands of 406  gain off by more than 0.01  highest lower edge, unstable  highest upper edge, unstable
            6     12                     53                         127                          10.0                          30.0
            3      6                      0                           0                           NaN                           NaN
  -- 0.9 s
===== cell-006
496 bands of 2 Hz and wider, 406 wider than 4 Hz; 0.6 min
  -- 36.8 s
===== cell-007
                          setting   H  seed  named_above_0369  median_rho  on_their_side  loocv_rho   auc    acc                fig2d
butter(6), over 4 Hz, Burg (main) H-a     0                 4       0.369              2      0.672 0.856 71.141       not_reproduced
butter(6), over 4 Hz, Burg (main) H-b     0                 3       0.359              2      0.613 0.820 68.456       not_reproduced
butter(6), over 4 Hz, Burg (main) H-a     1                 2       0.344              2      0.629 0.822 75.839       not_reproduced
butter(6), over 4 Hz, Burg (main) H-b     1                 2       0.353              2      0.657 0.835 75.168       not_reproduced
[... 45 more lines not kept]
```

**Agent**

The second notebook works. Now the dry run of the main one, on 8-second recordings with fewer shuffles and seeds.

**Agent calls Bash**

```bash
time executed/anjum-2024/.venv/bin/python $TMPDIR/w/dry.py entries/anjum-2024/reproduce_anjum_2024.ipynb > $TMPDIR/w/dry1.txt 2>&1; grep -n -E "STOP|Error|Traceback|-- [0-9]{2,}" $TMPDIR/w/dry1.txt; awk '/=== cell-004b/,/=== cell-010/' $TMPDIR/w/dry1.txt | cut -c1-250; awk '/=== cell-013b/,/=== cell-015/' $TMPDIR/w/dry1.txt| cut -c1-400; awk '/=== cell-041/,/=== cell-044/' $TMPDIR/w/dry1.txt | tail -22; awk '/=== cell-056/,/=== cell-062/' $TMPDIR/w/dry1.txt| tail -32 | cut -c1-250; date -u
```

```
real	4m30.516s
user	15m10.624s
sys	0m4.909s
42:  -- 68.8 s
45:  -- 28.9 s
48:  -- 11.8 s
55:  -- 29.2 s
162:  -- 20.8 s
257:  -- 95.3 s
403:Traceback (most recent call last):
409:KeyError: ((2, 'H-a'), 'all')
410:STOP
===== cell-004b
sub-121 and sub-133 at Cz, samples 2000 to 60000:
  correlation from 1 to 45 Hz: -0.029
  correlation from 55 to 65 Hz: -0.780
  sub-121: share of the power above 1 Hz that lies in 55 to 65 Hz: 0.90
  sub-133: share of the power above 1 Hz that lies in 55 to 65 Hz: 0.39
highest correlation of any two recordings, 1 to 45 Hz, same samples: 0.108
highest at any lag, 5 to 45 Hz, whole recordings: 0.13 for sub-115 and sub-135
[... 66 more lines not kept]
```

**Agent**

The only stop came from my two-seed shortcut (a later cell needs all five seeds). I'm dry-running the remaining cells without the slow blocks, and registering the new notebook at the same time.

**Agent calls Bash**

```bash
python3 - <<'E'
import os
p='entries/anjum-2024/entry.yaml'; s=open(p).read()
s=s.replace('''  runtime_minutes: 50
''','''  runtime_minutes: 55
- path: filter_checks.ipynb
  title: How the LEAPD search depends on the filter order, the narrowest band and the LPC estimator
  runtime_minutes: 12
'''); open(p,'w').write(s)
d=os.environ['TMPDIR']+'/w/'; s=open(d+'dry.py').read()
s=s.replace("print('=====',c.id,flush=True)","print('=====',c.id,flush=True)\n    if c.id in ('cell-004b','cell-013b'): continue\n    s=s.replace('for k in range(5))','for k in range(2))')\n    if c.id=='cell-056': s=s[:s.index('# the parameters were chosen')]+'NESTED=pd.DataFrame(dict(auc=[.5],acc=[50.]))'\n    if c.id=='cell-041': s=s.replace('SHUFFLES = 2','SHUFFLES = 1')\n    s=s.replace('range(100)','range(10)').replace('count=100','count=10')")
s=s.replace("if c.id=='cell-004b' or","if c.id=='cell-004' or"); s=s.replace("    if c.id in ('cell-004b','cell-013b'): continue\n","    if c.id in ('cell-004b','cell-013b'): continue\n",1)
open(d+'dry2.py','w').write(s)
E
(python3 tools/entry.py check entries/anjum-2024 2>&1 | tail -15) & 
executed/anjum-2024/.venv/bin/python $TMPDIR/w/dry2.py entries/anjum-2024/reproduce_anjum_2024.ipynb > $TMPDIR/w/dry2.txt 2>&1; wait; grep -n -E "STOP|Error|Traceback|-- [0-9]{2,}" $TMPDIR/w/dry2.txt; tail -5 $TMPDIR/w/dry2.txt | cut -c1-300; date -u
```

```
0 error(s)
33:  -- 69.4 s
36:  -- 28.6 s
39:  -- 11.2 s
147:  -- 18.9 s
3 s
  -- 2.7 s
===== cell-106
whole notebook: 2.4 min
  -- 0.0 s
Tue Dec 29 20:06:05 UTC 2026
```

**Agent calls Bash**

```bash
date -u; python3 tools/entry.py run entries/anjum-2024 --max-minutes 80 2>&1 | tail -8; cat executed/anjum-2024/result.json; date -u
```

```
Tue Dec 29 20:06:10 UTC 2026
Installed kernelspec registry-anjum-2024 in executed/anjum-2024/.venv/share/jupyter/kernels/registry-anjum-2024
pass  reproduce_anjum_2024.ipynb  (3054 s)
pass  filter_checks.ipynb  (650 s)
{
 "entry": "anjum-2024",
 "python": "3.13",
 "results": [
  {
   "notebook": "reproduce_anjum_2024.ipynb",
   "ok": true,
   "seconds": 3054,
   "error": null
  },
  {
   "notebook": "filter_checks.ipynb",
   "ok": true,
   "seconds": 650,
   "error": null
  }
[... 3 more lines not kept]
```

**Agent**

Both notebooks pass, at 51 and 11 minutes. Now reading every number the text depends on.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/show.py <<'E'
import json,sys
nb=json.load(open(sys.argv[1])); ids=sys.argv[2:]
for c in nb['cells']:
    if c['cell_type']=='code' and (not ids or c['id'].replace('cell-','') in ids):
        print('=====',c['id'])
        for o in c.get('outputs',[]):
            print(''.join(o.get('text',[])),end='')
E
N=executed/anjum-2024/reproduce_anjum_2024.ipynb
python3 $TMPDIR/w/show.py $N 004b 010 012 013 013b 041 044 056 | cut -c1-330
```

```
===== cell-004b
sub-121 and sub-133 at Cz, samples 2000 to 60000:
  correlation from 1 to 45 Hz: -0.029
  correlation from 55 to 65 Hz: -0.780
  sub-121: share of the power above 1 Hz that lies in 55 to 65 Hz: 0.90
  sub-133: share of the power above 1 Hz that lies in 55 to 65 Hz: 0.39
highest correlation of any two recordings, 1 to 45 Hz, same samples: 0.108
highest at any lag, 5 to 45 Hz, whole recordings: 0.13 for sub-115 and sub-135
for comparison, 30 s of one recording copied into another gives 0.173
===== cell-010
25 recordings encoded
50 recordings encoded
75 recordings encoded
100 recordings encoded
125 recordings encoded
(149, 60, 406, 10) reflection coefficients in 29.4 min; |k| < 1 everywhere: True | non-finite: 0
===== cell-012
406 bands, 45 pairs of K and n, 18270 combinations per electrode; 59 s
===== cell-013
held-out indices and their statistics: 14 s
[... 122 more lines not kept]
```

**Agent calls Bash**

```bash
N=executed/anjum-2024/reproduce_anjum_2024.ipynb
python3 $TMPDIR/w/show.py $N 023 035 047 050 053 059 062 065 067 070 073 076 | grep -v "^  *PD\|zzz" | cut -c1-260
```

```
===== cell-023
          reading    rho         p  paper              outcome highest  rho_highest  electrodes_p05  rho_PD  rho_control
              S-a 0.3242 5.814e-05   0.37 partially_reproduced      P4       0.3242              29  0.3317       0.1789
              S-b 0.3664 4.661e-06   0.37           reproduced      P4       0.3664              34  0.3719       0.1909
S-a, mean removed 0.3003 0.0002087   0.37 partially_reproduced      P4       0.3003              27  0.3096       0.1546
S-b, mean removed 0.3458 1.673e-05   0.37           reproduced      P4       0.3458              34  0.3528       0.1834
ten strongest electrodes, S-a: P4 0.32, P2 0.29, C4 0.27, CP5 0.26, Oz 0.26, P6 0.25, PO8 0.25, CP2 0.25, CP4 0.24, P8 0.23
===== cell-035
          reading     rho       p  paper        outcome highest  rho_highest  electrodes_p05  rho_PD  rho_control
              S-a -0.1537 0.06214  -0.17 not_reproduced      F5      -0.1537               0 -0.1163     0.002401
              S-b -0.1701 0.03872  -0.17     reproduced      F5      -0.1701               1 -0.1107      -0.0976
S-a, mean removed -0.1558 0.05859  -0.17 not_reproduced      F5      -0.1558               0 -0.1174    -0.006891
S-b, mean removed  -0.172 0.03664  -0.17     reproduced      F5       -0.172               1 -0.1122      -0.1016
ten strongest electrodes, S-a: F5 -0.15, TP7 -0.15, F3 -0.13, TP9 -0.13, F4 -0.13, AF3 -0.12, T7 -0.12, FC1 -0.12, C1 -0.12, P1 -0.12
===== cell-047
all | impaired 64 normal 85 
               means  alpha_peak_impaired  alpha_peak_normal  beta_peak_impaired  beta_peak_normal raw_normal_higher_13_29                                                                   raw_normal_higher_at    outcome
      dB, unit noise                 9.55              10.75               21.80             21.55                19 of 19 2 2 3 4 8 9 10 11 12 12 13 14 15 16 17 18 18 19 20 21 22 22 23 24 25 26 27 28 28 29 30 reproduced
    dB, fitted noise                 9.55          
[... 204 more lines not kept]
```

**Agent calls Bash**

```bash
N=executed/anjum-2024/reproduce_anjum_2024.ipynb
python3 $TMPDIR/w/show.py $N 079 082 085 088 091 094 097 100 101 104 106 | cut -c1-300
```

```
===== cell-079
 seed   H  median_p_linear  median_p_quadratic  share_p05_linear  share_p05_quadratic  median_R2_linear  median_R2_quadratic  unshuffled_R2_linear    outcome
    0 H-a           0.4354              0.4119              0.05                 0.06          0.004144              0.01209                 0.345 reproduced
    0 H-b            0.398              0.4347              0.06                 0.08          0.004867              0.01135                0.3341 reproduced
    1 H-a           0.5602              0.5333              0.06                 0.08          0.002314             0.008576                0.3211 reproduced
    1 H-b           0.4943              0.4955              0.05                 0.08          0.003184             0.009572                0.3311 reproduced
    2 H-a           0.5212              0.4949              0.04                 0.02          0.002807             0.009591                0.3774 reproduced
    2 H-b           0.4821              0.5206              0.04                 0.01          0.003367             0.008903                0.3421 reproduced
    3 H-a           0.5428              0.5336              0.05                 0.09          0.002525             0.008568                0.3786 reproduced
    3 H-b           0.5696              0.5239              0.04                 0.02          0.002205             0.008815                0.3465 reproduced
    4 H-a           0.5252              0.4463              0.07                 0.08          0.002754              0.01099                0.3417 reproduced
    4 H-b           0.4371              0.4804              0.08                 0.09          0.004113                 0.01                0.3747 reproduced
===== cell-082
               auc     acc    sens    spec
LOOCV        0.845  77.852  85.938  71.765
5-fold V-a   0.847  76.201  85.438  69.247
10-fold V-a  0.850  76.805  85.562  70.212
mean V-a     0.847  76.953  85.646  70.408
5-fold V-b   0.84
[... 175 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/w/show.py executed/anjum-2024/filter_checks.ipynb | cut -c1-260; ls executed/anjum-2024
```

```
===== cell-001
===== cell-002
149 participants: 100 PD, 49 controls; 64 with MoCA below 26 | electrodes ['P8', 'PO7', 'CP1', 'CP2', 'P6', 'O2', 'P4', 'F4']
MoCA 9.0 to 30.0 | age 48.0 to 86.0 years | sampling rate {500.0} Hz | length 2.01 to 5.71 min | non-finite samples 0
===== cell-004
 butter order  poles  unstable bands of 406  gain off by more than 0.01  highest lower edge, unstable  highest upper edge, unstable
            6     12                     53                         127                          10.0                          30.0
            3      6                      0                           0                           NaN                           NaN
===== cell-006
496 bands of 2 Hz and wider, 406 wider than 4 Hz; 9.3 min
===== cell-007
                          setting   H  seed  named_above_0369  median_rho  on_their_side  loocv_rho   auc    acc                fig2d
butter(6), over 4 Hz, Burg (main) H-a     0                 7       0.392              6      0.650 0.851 75.168 partially_reproduced
butter(6), over 4 Hz, Burg (main) H-b     0                 7       0.413              5      0.613 0.849 75.168       not_reproduced
butter(6), over 4 Hz, Burg (main) H-a     1                 6       0.395              5      0.657 0.859 75.168       not_reproduced
butter(6), over 4 Hz, Burg (main) H-b     1                 6       0.412              6      0.641 0.862 76.510 partially_reproduced
butter(6), over 4 Hz, Burg (main) H-a     2                 6       0.393              3      0.707 0.885 75.168       not_reproduced
butter(6), over 4 Hz, Burg (main) H-b     2                 6       0.408              4      0.589 0.827 69.799       not_reproduced
butter(6), over 4 Hz, Burg (main) H-a     3                 6       0.396              7      0.621 0.856 77.181 partially_reproduced
butter(6), over 4 Hz, Burg (main) H-b     3                 7       0.413              5      0.578 0.836 69.128       not_reproduced
[... 67 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; grep -o -i -E ".{300}Butterworth.{300}" paper/*.txt | head -3; python3 - <<'E'
import yaml,collections
p='attempts/anjum-2024-01.yaml'; s=open(p).read(); d=yaml.safe_load(s)
for w in (100,105,110):
    print(w, yaml.dump(d,sort_keys=False,allow_unicode=True,width=w)==s)
print(collections.Counter(o['outcome'] for o in d['outcomes']))
E
python3 $TMPDIR/w/show.py executed/anjum-2024/reproduce_anjum_2024.ipynb 004 | head -9 | cut -c1-200; python3 $TMPDIR/dump.py entries/anjum-2024/reproduce_anjum_2024.ipynb 5 7 | head -12
```

Result: not kept, because it reads the paper's text.

**Agent**

The YAML round-trips exactly. Writing the notebook text from the printed numbers now.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/text.py <<'E'
import nbformat as nf
p='entries/anjum-2024/reproduce_anjum_2024.ipynb'; nb=nf.read(p,4); C={c.id:c for c in nb.cells}
def rep(i,a,b):
    c=C[f'cell-{i}']; assert c.source.count(a)==1,(i,c.source.count(a),a); c.source=c.source.replace(a,b)
def put(i,s): assert C[f'cell-{i}'].source.startswith('**Result'); C[f'cell-{i}'].source=s
rep('005','There is one signal per participant and no trials','''No recording
is deposited twice, in whole or in a part of 30 s or more. The highest correlation in the first check (0.67 in size, sub-121 and
sub-133) is shared 60 Hz line noise. It is -0.03 between 1 and 45 Hz, and 90% of the power of sub-121 at Cz lies near 60 Hz. At any
lag no two recordings correlate above 0.13, where 30 s copied from one into another would give 0.17.

There is one signal per participant and no trials''')
put('024','''**Result: partially reproduced.** MoCA rises with beta power, most strongly at P4, as in the paper. Rho is
0.324 under the deciding reading S-a, just under the tolerance (0.333), and 0.366 under S-b, which matches the
printed 0.37. The outcome rests on the choice of S-a, which was fixed before the data were seen and is kept. The
five printed correlations are all closer to S-b, so the paper probably divided each spectrum by its total power,
and with that step this claim is reproduced.''')
put('036','''**Result: not reproduced under the deciding reading.** Rho at F5 is -0.154 with p = 0.062 (S-a), within the
tolerance and not significant. Under S-b it is -0.170 with p = 0.039, the paper's values. The outcome rests on
the choice of S-a, which was fixed before the data were seen and is kept. The paper probably used S-b, and with it
this claim is reproduced.''')
put('042','''**Result: partially reproduced.** Seven of the eight named electrodes reach a rho above 0.369 and F4 does not
(0.326), and five are among the best eight. All five seeds and both readings give the same outcome. Most of the size
of these values comes from taking the best of 18,270 combinations, since the same search on shuffled scores gives a
median electrode 0.326 and an eighth best of 0.359 on average. The true scores give 0.356 and 0.392, more than any of the 60
shuffles (p = 0.016), so single electrodes do carry some relation with MoCA.''')
put('045','''**Result: partially reproduced.** Six of the eight electrodes fall on their side of 20 Hz under H-a, and five
under H-b, which would not be reproduced, so the outcome rests on the choice of H-a. It also depends on the random
split, with 6, 5, 3, 7 and 6 electrodes on their side over the five seeds. At P6, CP2 and F4 the best band above
20 Hz and the best below it differ by about 0.01 in rho, so which one is chosen there is mostly noise.''')
put('057','''**Result: reproduced, by the paper's procedure.** The mean rho over the three schemes is 0.656 and LOOCV gives
0.656, within the tolerances of 0.68 and 0.70, and so it is under all five seeds with H-a (H-b falls short
under three). This is not evidence that the combined index measures cognition. The same procedure on shuffled scores,
with the search repeated on them, gives 0.60 to 0.75 (mean 0.666 over 60 shuffles), so the true value is no better
than chance once the search is counted (p = 0.61). With the search kept inside the training folds, rho is 0.20 to
0.23 over three outer splits (p = 0.004 to 0.013).''')
put('060','''**Result: reproduced, by the paper's procedure.** The LEAPD correlation is 2.0 times that of beta power (0.656
against 0.324), with p < 0.001 by both tests (z = 4.37 and 3.85). The two are not compared on equal terms, because
the LEAPD parameters were chosen on the same participants and beta power has none to choose. With shuffled scores
and the search repeated, LEAPD exceeds beta power by 0.42 to 0.74 in rho, more than the 0.33 of the true scores in
every one of 60 shuffles. The advantage is therefore no evidence for LEAPD.''')
put('063','''**Result: not reproduced under the deciding reading.** The index correlates with MoCA in both groups (0.598 in
PD, 0.645 in controls, both p < 0.001 in LOOCV), but controls are not lower. The outcome is fragile. Under H-b, the
plain Spearman correlation that the Methods name in the cost function, controls are lower (0.594 and 0.517) and the
claim is partially reproduced. Under H-a controls are lower for two of the five seeds. The parameters were chosen on
these participants, so neither correlation is evidence of a relation with cognition (see table2-leapd-moca).''')
put('071','''**Result: partially reproduced.** Both regressions are significant, but R2 is 0.345 (linear) and 0.406
(quadratic), just below the tolerances, and it is higher in controls than in PD, not lower. One of the five
seeds meets every part. With the search repeated on shuffled scores the linear R2 is 0.335 on average, so the true
one is no better than chance once the search is counted (p = 0.38).''')
put('074','''**Result: reproduced, by the paper's procedure.** The likelihood ratio is 14.3 with p = 0.00015 in favour of the
quadratic model. One of five seeds gives p = 0.00101, just above the threshold. The curve is a product of the
procedure too, since shuffled scores with the search repeated give a mean ratio of 21.5.''')
put('083','''**Result: partially reproduced.** AUC (0.847), accuracy (76.95%) and sensitivity (85.65%) are within
tolerance, and the index is lower in impaired participants (p = 6e-13). Specificity (70.41%) is below it. All
seeds and readings agree. With the 2020 code's way of combining electrodes, all four are within tolerance. The
parameters were chosen on the same participants. With the search repeated on shuffled scores the AUC is 0.80 to 0.91
(mean 0.844), so the true 0.845 is no better than chance once the search is counted (p = 0.49; accuracy, p = 0.07).
With the search inside the outer folds the AUC is 0.61 to 0.63 and accuracy 53.0 to 58.4%, where calling everyone
normal gives 57.0%.''')
put('086','''**Result: reproduced.** The AUC is 0.680 for the ratio and 0.605 (S-a) or 0.634 (S-b) for beta power, both
below the 0.845 of LEAPD. The advantage of LEAPD is that of an index whose parameters were chosen on the same
participants (see table2-detection-all).''')
put('089','''**Result: partially reproduced, and very fragile.** The pattern of the paper holds, with higher accuracy and
specificity and lower AUC and sensitivity in controls, but only five of the eight values are within tolerance. The AUC
in controls is lower by only 0.01. The pattern holds under none of the four other seeds with H-a, and in 4 of the 10
settings of seed and reading, so little rests on it.''')
put('095','''**Result: partially reproduced.** With balanced groups AUC (0.829) and accuracy (77.3%) are within tolerance
and close to those of all participants, and specificity (69.8%) is below it. Both readings and all seeds with
H-a agree. The parameters are still those chosen on all participants.''')
# section after the new check
c=nf.v4.new_markdown_cell('''The filter and LPC of the highest orders work close to rounding precision. A change in the last digit moves the rho of 1.0% of the
combinations of order 9 and of 2.9% of those of order 10 by more than 0.01, and by up to 0.44. Here no electrode changes its choice. The code
of the first round was compiled for the processor at hand, and two runs of it on different processors (not run here) differed at the second
seed; `leapd.py` now uses the same machine code on every x86-64 processor.

Without sub-087 the best eight electrodes change in three places (FC3, FT8 for C2, P6), seven named electrodes stay above 0.369, and the
combined index gives 0.638 in place of 0.656. The spectral correlations at the named electrodes move by at most 0.004. No outcome
of a claim shown here would change.'''); c.id='cell-013c'
nb.cells.insert([x.id for x in nb.cells].index('cell-013b')+1,c)
rep('000','Where a detail has several readings, all are shown and the one the claims file marks as best supported decides (S-a, H-a, V-a).','''Where a detail has several readings, all are shown and the one the claims file marks as best supported decides (S-a, H-a, V-a).

**A second notebook.** `filter_checks.ipynb` repeats the search on the paper's eight electrodes with a filter of lower order, narrower bands and Yule-Walker LPC. It decides no outcome.''')
s=C['cell-107']
rep('107','''so these are the paper's recordings and scores. The LEAPD''','''so these are the paper's recordings and scores, and the paper probably divided each spectrum by its total power. With that step fig2a-beta-power and fig2a-theta-power are reproduced. S-a was fixed as the deciding reading before the data were seen, and it still decides. The LEAPD''')
a=s.source.index('**What they do not say.**'); b=s.source.index('**Differences from the paper')
s.source=s.source[:a]+'''**What they do not say.** The LEAPD electrodes and parameters are chosen on the participants that test them, as in the paper. With the search repeated on 60 shuffles of the scores, the same procedure gives a combined rho of 0.60 to 0.75 and an AUC of 0.80 to 0.91. The true scores give 0.656 and 0.845, no better than chance once the search is counted (p = 0.61 and 0.49). With the search kept inside the training folds they give a rho of 0.20 to 0.23 and an accuracy no better than about that of calling everyone normal. A reproduced claim on the combined index, its advantage over beta power and its detection of impairment included, means that the paper's procedure gives the paper's number. It is not evidence that the index measures cognition. The paper's shuffled controls keep the parameters fixed, so reproducing them does not rule this out. Two results do point to a real relation, though a weaker one. The search finds higher single-electrode correlations on the true scores than on any of the 60 shuffles, and the nested rho is above zero. The out-of-sample test of the paper, which bears on this, cannot be repeated without its 32 participants.

**What is fragile.** table2-detection-pd-and-controls holds its pattern in one of five seeds. table2-moca-pd-and-controls and fig2d-frequency-ranges change with the seed and with the reading of the search (H-a or H-b). The Methods word the cost function as Spearman's rho without the age adjustment, which favours H-b, and describe LEAPD performance as age-adjusted, which favours H-a.

'''+s.source[b:]
rep('107','The filter form, Burg','''The form and order of the filter, Burg''')
rep('107','- The random splits of the paper are not known.','''- "6th order" is read as in the 2020 code, `butter(6, band)`, which has 12 poles. `filter_checks.ipynb` shows `butter(3, band)`, narrower bands and Yule-Walker LPC on the paper's eight electrodes. The size of the correlations stays, and the bands chosen change.
- The search-matched null has 60 shuffles, not the 100 the verifier suggested, to keep the notebook under an hour.
- The random splits of the paper are not known.''')
rep('107','- The recording of sub-087 is about 150 times larger than the typical one, unmarked.','- The recording of sub-087 is about 150 times larger than the typical one, unmarked. Leaving it out changes little.')
nf.write(nb,p)
q='entries/anjum-2024/filter_checks.ipynb'; nb=nf.read(q,4)
nb.cells[-1].source='''**Result: the size of the correlations does not depend on these choices, and the bands chosen do.** With the first seed and H-a,
7 of the 8 named electrodes reach 0.369 with the main setting, 7 with bands down to 2 Hz, 8 with `butter(3)` (with either band limit) and 6 with
Yule-Walker. The combined index of these eight electrodes gives a LOOCV rho of 0.60 to 0.67. As in the main notebook, its parameters are
chosen on the participants that test it.

The number of electrodes on their side of 20 Hz is 6 with the main setting, 6 with narrower bands, 5 and 4 with `butter(3)` and 3 with
Yule-Walker. fig2d-frequency-ranges would therefore not be reproduced with `butter(3)` or Yule-Walker. For fig2c-single-electrode-leapd,
`butter(3)` brings F4 to 0.420, and all eight electrodes reach the bound. Their rank among all 60 is not tested here.

In the transfer-function form, which the 2020 code does not use, SciPy's `butter(6, band)` is unstable in 53 of the 406 bands and its gain is
off by more than 0.01 in 127. `butter(3, band)` has no such band. If this paper's code used that form, its search over the low bands
would differ from the one here.'''
nf.write(nb,q)
E
executed/anjum-2024/.venv/bin/python $TMPDIR/w/text.py && grep -n -i -E "\brather\b|—" entries/anjum-2024/*.ipynb entries/anjum-2024/leapd.py | cut -c1-200; python3 tools/entry.py check entries/anjum-2024 | tail -3; grep -o "off by.*" $TMPDIR/w/text.py | head -2
```

```
0 error(s)
off by more than 0.01 in 127. `butter(3, band)` has no such band. If this paper's code used that form, its search over the low bands
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/fix.py <<'E'
import nbformat as nf
p='entries/anjum-2024/reproduce_anjum_2024.ipynb'; nb=nf.read(p,4); C={c.id:c for c in nb.cells}
def rep(i,a,b):
    c=C[f'cell-{i}']; assert c.source.count(a)==1,(i,a); c.source=c.source.replace(a,b)
rep('024','''The
five printed correlations are all closer to S-b, so the paper probably divided each spectrum by its total power,''','''Under
S-b all five printed correlations are met to within 0.004, so the paper probably divided each spectrum by its total power,''')
rep('013c','change in three places (FC3, FT8 for C2, P6)','change in two places (FC3 and FT8 for C2 and P6)')
rep('013c','was compiled for the processor at hand, and two runs of it on different processors (not run here) differed at the second\nseed;','was compiled for the processor at hand, and two runs of it (not run here) gave different numbers at the second\nseed;')
nf.write(nb,p)
q='entries/anjum-2024/README.md'; s=open(q).read()
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
r('''The LEAPD electrodes and parameters are chosen on the participants that test them, as in the paper. In this
attempt the same procedure gives a similar correlation on shuffled scores when the search is repeated on them
(rho 0.60 to 0.72, against 0.656), and 0.22 on the true scores when the search is kept inside the training
folds. A reproduced LEAPD claim means that the paper's procedure gives the paper's number.
''','''The LEAPD electrodes and parameters are chosen on the participants that test them, as in the paper. In this
attempt the same procedure gives a similar correlation on shuffled scores when the search is repeated on them
(rho 0.60 to 0.75 over 60 shuffles, against 0.656; p = 0.61), and 0.20 to 0.23 on the true scores when the search
is kept inside the training folds. A reproduced claim on the combined index, its advantage over beta power and its
detection of impairment included, means that the paper's procedure gives the paper's number. It is not evidence that
the index measures cognition.

The two outcomes of Figure 2a that are not "reproduced" rest on the reading of band power fixed before the data were
seen (S-a). The paper probably divided each spectrum by its total power (S-b), and with that step both are reproduced.
''')
r('''names against participants.tsv; no repeated recordings, by checksum and by correlation; and group sizes, sex,''','''names against participants.tsv; no recording deposited twice, in whole or in a part of 30 s or more, by checksum
and by correlation at every lag; and group sizes, sex,''')
r('It takes about 50 minutes, most of it filtering and encoding every\n  electrode in 406 frequency bands.','It takes about 50 minutes, most of it filtering and encoding every\n  electrode in 406 frequency bands, and repeating the search on shuffled scores.\n- `filter_checks.ipynb`: the search on the paper\'s eight electrodes with a filter of lower order, narrower bands and\n  Yule-Walker LPC. It takes about 11 minutes and decides no outcome.')
r('its parameter search and cross-validation, and the statistics.','its parameter search and cross-validation, and the statistics. Its compiled code is the same on every x86-64\n  processor, because the highest LPC orders work close to rounding precision.')
open(q,'w').write(s)
E
executed/anjum-2024/.venv/bin/python $TMPDIR/w/fix.py && cp -r executed/anjum-2024/*.ipynb $TMPDIR/w/ && python3 tools/entry.py check entries/anjum-2024 | tail -1; date -u
```

```
0 error(s)
Tue Dec 29 21:09:55 UTC 2026
```

**Agent**

One last read of the edited summary before the confirming run, since any later edit would force another hour.

**Agent calls Bash**

```bash
python3 $TMPDIR/dump.py entries/anjum-2024/reproduce_anjum_2024.ipynb 0 1 | sed -n 1,20p; python3 - <<'E'
import json
nb=json.load(open('entries/anjum-2024/reproduce_anjum_2024.ipynb'))
for c in nb['cells']:
    if c['id'] in('cell-005','cell-009','cell-011','cell-013a','cell-013c','cell-107'): t=''.join(c['source']); print('##',c['id']); print(t if c['id']!='cell-107' else t[t.index('Of 38'):])
E
sed -n 48,100p entries/anjum-2024/README.md; sed -n 1,35p entries/anjum-2024/leapd.py
```

```
=== 0 markdown cell-000 
# Reproducing Anjum et al. (2024) from OpenNeuro ds004584

**Paper.** Anjum MF and colleagues (2024). Resting-state EEG measures cognitive impairment in Parkinson's disease. *npj Parkinson's Disease*. [doi:10.1038/s41531-023-00602-0](https://doi.org/10.1038/s41531-023-00602-0). The claims file was written from the version of record (PubMed Central, PMC10764756) with its supplement.

**Dataset.** [OPENNEURO:ds004584](https://openneuro.org/datasets/ds004584/versions/1.0.0), "Rest eyes open", snapshot 1.0.0, doi:10.18112/openneuro.ds004584.v1.0.0. The paper names the dataset without a version. Snapshot 1.0.0 is the only published one, so it is pinned. Files are read into memory at the addresses the archive gives for that snapshot; the cell after the loading cell prints their identifiers.

**What the dataset holds.** Resting EEG with eyes open of 149 participants (100 with Parkinson's disease, PD, and 49 controls), with age, sex, MoCA and UPDRS. It lacks the NIH-Toolbox scores, disease duration, levodopa dose and depression scores, and the 32 out-of-sample participants.

**Method.** The letters (E, S, R, L, H, G, V, D, Q, X) are those of the header of the claims file, which gives the source of each choice. Where the paper is silent, the claims file follows the code of the group's 2020 LEAPD paper; its code files were read for the details named in `leapd.py`, and none of its data. Where a detail has several readings, all are shown and the one the claims file marks as best supported decides (S-a, H-a, V-a).

**A second notebook.** `filter_checks.ipynb` repeats the search on the paper's eight electrodes with a filter of lower order, narrower bands and Yule-Walker LPC. It decides no outcome.

**Random numbers.** Every generator is seeded from its claim, and each result that draws random numbers is shown for the claim's seed and four more. For claims on the combined index the five seeds also change the split of the parameter search.

| Claim | Status
[... 131 more lines not kept]
```

**Agent**

One softening is needed: the overlap check is a single-electrode test, so it shows "no sign of" duplicates and isn't proof. With that fixed, I'm starting the required `entry.py all`, about an hour.

**Agent calls Bash**

```bash
python3 - <<'E'
import nbformat as nf
p='entries/anjum-2024/reproduce_anjum_2024.ipynb'; nb=nf.read(p,4); C={c.id:c for c in nb.cells}
def rep(i,a,b):
    c=C[f'cell-{i}']; assert c.source.count(a)==1,(i,a); c.source=c.source.replace(a,b)
rep('005','No recording\nis deposited twice, in whole or in a part of 30 s or more.','There is no\nsign at Cz that a recording, or a part of about 30 s or more of one, is deposited twice.')
rep('107','holds its pattern in one of five seeds.','holds its pattern in one of five seeds with H-a, and in 4 of the 10 settings of seed and reading.')
nf.write(nb,p)
q='entries/anjum-2024/README.md'; s=open(q).read(); a='''no recording deposited twice, in whole or in a part of 30 s or more, by checksum
and by correlation at every lag;'''; assert a in s
open(q,'w').write(s.replace(a,'''no sign of a recording deposited twice, in whole or in part, by checksum and by
correlation at every lag (Cz);'''))
E
date -u; python3 tools/entry.py all entries/anjum-2024 2>&1 | tail -6; cat executed/anjum-2024/result.json | tr -d '\n'; date -u
```

```
Tue Dec 29 21:10:22 UTC 2026
Installed kernelspec registry-anjum-2024 in executed/anjum-2024/.venv/share/jupyter/kernels/registry-anjum-2024
0 error(s)
pass  reproduce_anjum_2024.ipynb  (3121 s)
pass  filter_checks.ipynb  (650 s)
{ "entry": "anjum-2024", "python": "3.13", "results": [  {   "notebook": "reproduce_anjum_2024.ipynb",   "ok": true,   "seconds": 3121,   "error": null  },  {   "notebook": "filter_checks.ipynb",   "ok": true,   "seconds": 650,   "error": null  } ]}Tue Dec 29 22:13:30 UTC 2026
```

**Agent**

Both pass. I'm checking that the two full runs match, and how the outputs line up with the values already in the record.

**Agent calls Bash**

```bash
for n in reproduce_anjum_2024 filter_checks; do python3 $TMPDIR/w/show.py $TMPDIR/w/$n.ipynb > $TMPDIR/w/a.txt; python3 $TMPDIR/w/show.py executed/anjum-2024/$n.ipynb > $TMPDIR/w/b.txt; echo "== $n"; diff $TMPDIR/w/a.txt $TMPDIR/w/b.txt; done
python3 tools/entry.py handover entries/anjum-2024 | tail -2
python3 $TMPDIR/w/show.py executed/anjum-2024/reproduce_anjum_2024.ipynb 026 029 032 038 | grep -v "^ten" | cut -c1-170; grep -n -B1 -A6 "with_labels\|code2020" /dev/null; git status --short | grep -v "^??"; git status --short --ignored entries executed questions attempts | head
```

```
== reproduce_anjum_2024
2c2
< 149 participants, 60 electrodes, loaded in 33 s
---
> 149 participants, 60 electrodes, loaded in 34 s
56c56
< (149, 60, 406, 10) reflection coefficients in 29.4 min; |k| < 1 everywhere: True | non-finite: 0
---
> (149, 60, 406, 10) reflection coefficients in 30.2 min; |k| < 1 everywhere: True | non-finite: 0
58c58
< 406 bands, 45 pairs of K and n, 18270 combinations per electrode; 59 s
---
> 406 bands, 45 pairs of K and n, 18270 combinations per electrode; 61 s
60c60
< held-out indices and their statistics: 14 s
---
> held-out indices and their statistics: 15 s
574c574
< 33 pairs of electrode and band at 19 lengths in 2.5 min; at full length the coefficients equal those above to 0 (orders up to 6), 0 (all)
---
[... 41 more lines not kept]
```

**Agent**

The two full runs agree on every printed result; only the timings differ. Now the record: updating the numbers and notes, then adding the verification round from the report's own wording.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/rec.py <<'E'
import yaml,re
p='attempts/anjum-2024-01.yaml'; d=yaml.safe_load(open(p)); O={o['claim']:o for o in d['outcomes']}
def rep(c,a,b):
    n=O[c]['notes']; assert n.count(a)==1,(c,n.count(a),a); O[c]['notes']=n.replace(a,b)
SB=' The reading was fixed before the data were seen and is kept, but the paper probably used S-b, and with S-b this claim is reproduced.'
for c in('fig2a-beta-power','fig2a-theta-power'):
    rep(c,' Question for the authors.',SB+' Question for the authors.')
NULL='with the search repeated on 60 shuffles of the scores'
rep('fig2c-single-electrode-leapd','''The search takes the best of 18,270 combinations per electrode, and ten searches on shuffled scores give a median electrode rho of 0.32 to 0.34 and an eighth best of 0.34 to 0.37, against 0.356 and 0.392 on the true scores.''','''The search takes the best of 18,270 combinations per electrode, so most of the size of these values comes from the search. Sixty searches on shuffled scores give a median electrode rho of 0.31 to 0.35 and an eighth best of 0.34 to 0.38. The true scores give 0.356 and 0.392, above all sixty (p = 0.016), so single electrodes do carry some relation with MoCA. In filter_checks.ipynb, with butter(3, band) in place of butter(6, band), all eight named electrodes reach 0.369 (F4 0.420) under the claim's seed and H-a; their rank among all 60 was not tested, so whether the outcome would change is not known. With Yule-Walker LPC six do. Without sub-087 seven do.''')
O['fig2c-single-electrode-leapd']['deviations'].append('"6th order" is read as in the group\'s 2020 code, butter(6, band), which has 12 poles, as the claims file says. butter(3, band), which has 6, is shown for the eight named electrodes.')
rep('fig2d-frequency-ranges','(P6 0.384 above and 0.392 below).','(P6 0.384 above and 0.392 below, CP2 0.380 and 0.369, F4 0.319 and 0.326), so the band chosen there is mostly noise. In filter_checks.ipynb, under the claim\'s seed and H-a, 6 electrodes are on their side with bands down to 2 Hz wide, 5 with butter(3, band) and 3 with Yule-Walker LPC, so the claim would not be reproduced with the last two.')
t=O['table2-leapd-moca']['notes']; a=t.index('LOOCV variants'); O['table2-leapd-moca']['notes']=t[:a]+'''LOOCV variants, 0.604 with the paper's electrodes and bands, 0.674 with the mean of odds of the 2020 code, 0.638 without sub-087. On the paper's eight electrodes with their own search (filter_checks.ipynb), 0.650 with the main setting, 0.641 with bands down to 2 Hz, 0.672 with butter(3, band) and 0.597 with Yule-Walker LPC. The correlation is not evidence that the combined index measures cognition, because electrodes, bands, K and n are chosen on the participants that test them. When the scores are shuffled and the search is repeated on the shuffled scores, the same procedure gives LOOCV rho of 0.60 to 0.75 (60 shuffles, mean 0.666), so the true value is no better than chance once the search is counted (p = 0.61). When the search is repeated inside each of ten outer folds, the held-out rho is 0.233, 0.217 and 0.203 over three outer splits (p = 0.004 to 0.013) and the AUC 0.61 to 0.63. Both are this attempt's checks, not the paper's analysis, and the paper's own answer to them, the 32 out-of-sample participants, is not in the dataset. Question for the authors. What do the search and the index give when scores are shuffled before the search?'''
rep('results-leapd-stronger-than-beta','Beta power at P4 involves no fitted parameters, so the two are not compared on equal terms.','Beta power at P4 involves no fitted parameters, so the two are not compared on equal terms. With shuffled scores and the search repeated, LEAPD exceeds beta power by 0.42 to 0.74 in rho, more than the 0.33 of the true scores in all 60 shuffles, so the advantage is no evidence for LEAPD.')
rep('table2-moca-pd-and-controls','controls are lower only under the last two.','controls are lower only under the last two (partially reproduced). H-b gives partially reproduced under four seeds and reproduced under the seed plus 3000.')
rep('supptable2-shuffled-moca','rho is 0.60 to 0.72 (table2-leapd-moca)','rho is 0.60 to 0.75 (table2-leapd-moca)')
rep('table2-regression-fit','see table2-leapd-moca for what the same procedure gives on shuffled scores.','with the search repeated on 60 shuffles of the scores the linear R2 is 0.335 on average, no lower than the true one by more than chance (p = 0.38).')
O['results-quadratic-better']['notes']+=' With the search repeated on 60 shuffles of the scores the likelihood ratio is 21.5 on average, so the curve is a product of the procedure too.'
t=O['table2-detection-all']['notes']; a=t.index('With the search inside each'); O['table2-detection-all']['notes']=t[:a]+'''With the search repeated on 60 shuffles of the scores the LOOCV AUC is 0.80 to 0.91 (mean 0.844) and accuracy 73.2% on average, against 0.845 and 77.9% on the true scores (p = 0.49 and 0.07). With the search inside each of ten outer folds the AUC is 0.61 to 0.63 and accuracy 53.0 to 58.4% over three outer splits, where calling everyone normal gives 57.0% (table2-leapd-moca). The detection is therefore not evidence that the index measures cognition.'''
rep('fig3c-spectral-auc','at least 0.834 over all seeds and both searches)','at least 0.835 over all seeds and both searches)')
O['fig3c-spectral-auc']['notes']+=' The advantage of LEAPD is that of an index whose parameters were chosen on the same participants (table2-detection-all).'
rep('table2-detection-pd-and-controls','under H-b it holds under three of five.','under H-b it holds under three of five, so in 4 of 10 settings in all. The AUC in controls is lower by only 0.01.')
rep('supptable2-shuffled-detection','the AUC is 0.81 to 0.88 (fig2c-single-electrode-leapd)','the AUC is 0.80 to 0.91 (table2-detection-all)')
rep('fig3e-number-of-electrodes','the gain in rho is 21, 17, 13, 16 and 5%','the gain in rho is 21, 19, 13, 16 and 5%')
F=d['findings']
def f(i,a,b):
    s=F[i-1]['statement']; assert s.count(a)==1,(i,a); F[i-1]['statement']=s.replace(a,b)
f(3,'as no units are given.','as no units are given. Leaving it out moves the band-power correlations tested here by at most 0.004.')
f(7,'against 0.37 and -0.17 printed.','against 0.37 and -0.17 printed. All five printed correlations are met to within 0.004 with it, so the paper probably did this.')
f(8,'the step of the bands and the LPC estimator?','the step and the narrowest width of the bands and the LPC estimator? Is the "6th order" filter butter(6, band), with 12 poles, or butter(3, band), with 6, and was it applied as second-order sections or as a transfer function, which is unstable in SciPy for 53 of the 406 bands?')
f(9,'0.60 to 0.72 on shuffled scores when the search is repeated on them (0.656 on the true scores), and 0.22 on the true scores','0.60 to 0.75 on shuffled scores when the search is repeated on them (60 shuffles; 0.656 on the true scores, p = 0.61), and 0.20 to 0.23 on the true scores')
f(9,'do not by themselves show that the index measures cognition.','do not by themselves show that the index measures cognition. Single electrodes do better on the true scores than on any of the shuffles, so a weaker relation may be there.')
# ---- verification, round 1
R=open('transcripts/anjum-2024/verifier-1-report.md').read(); T={}
for m in re.finditer(r'^\| ([a-z0-9-]+) \| ([a-z_]+)(?: \(([a-z_]+)\))? \| (.*) \|$',R,re.M): T[m[1]]=(m[2],m[4])
assert set(T)==set(O),set(O)^set(T)
B1='(Problem 1) The reproduced LEAPD-MoCA correlation is no better than chance once the search is counted. Repeating the whole search on shuffled scores gives a combined LOOCV rho of 0.60 to 0.72 (mean 0.662) and an AUC of 0.81 to 0.88 (mean 0.836). Putting the search inside outer folds gives rho 0.22, AUC 0.62 and accuracy 53.7%. This follows the paper\'s procedure, so the criterion outcomes stand. They must not be read as evidence that LEAPD indexes cognition. The same applies to every claim built on the combined index, including its advantage over beta power and the detection claims.'
B1s='(Problem 1) The paper\'s randomization test keeps the parameters fixed, so it cannot detect this. "Reproduced" on the shuffled claims does not rule out overfitting.'
B2='(Problem 2) The reading labelled best supported for spectra (S-a) decides two outcomes against the evidence. S-b would make both reproduced. The preset rule should stand, since switching now would be choosing by outcome. The conclusion should say that the paper probably used S-b.'
B4='(Problem 4) H-a as the best supported reading is debatable. The Methods word the cost function as "Spearman\'s rho correlation" with no age adjustment.'
X={
'methods-impairment-counts':('(Problem 5, does not affect a conclusion) Two recordings correlate at 0.671 at Cz after differencing. The notebook neither names the pair nor explains it. Shared line noise is possible, but distinct checksums do not exclude overlapping data.','No change to the claim. On problem 5, the data check now names the pair (sub-121 and sub-133) and shows that the correlation is line noise. It is -0.03 from 1 to 45 Hz and -0.78 from 55 to 65 Hz, and 90% of the power of sub-121 at Cz lies in 55 to 65 Hz. All pairs are also compared at every lag. The highest correlation is 0.13, where 30 s copied from one recording into another would give 0.17.'),
'fig2a-beta-power':(B2,'Outcome kept, as the verifier advises. The conclusion, the summary, the README and the notes now say that the paper probably used S-b and that the claim is reproduced with it.'),
'fig2a-theta-power':(B2,'Outcome kept, as the verifier advises. The conclusion, the summary, the README and the notes now say that the paper probably used S-b and that the claim is reproduced with it.'),
'fig2c-single-electrode-leapd':('(Problem 6, does not affect a conclusion) The helper uses second-order sections. SciPy\'s transfer-function form of butter(6, band) was unstable for 2-7, 4-9, 3-10 and 2-17 Hz. The helper\'s choice is the sound one, but the notebook does not mention the issue. "6th order" could also mean butter(3, band), which was not run. (Problem 8, does not affect a conclusion) sub-087 has a median electrode SD of 3366, against a typical 23. Keeping it follows the paper, but its influence is not shown.','Outcome kept. On problem 6, create_filter.m of the 2020 code has "[z,p,k] = butter(Order,Ws); [sos,g] = zp2sos(z,p,k);" with Order = 6, so that code uses sections and a filter of 12 poles, as the helper does; leapd.py now quotes the lines. A new notebook, filter_checks.ipynb, counts the bands where the transfer function fails (53 of 406) and repeats the search with butter(3, band), with bands down to 2 Hz wide and with Yule-Walker LPC, on the eight named electrodes only, to keep it short. The Yule-Walker variant of the main notebook, which covered all 60 electrodes, moved there. On problem 8, a new cell repeats the search without sub-087, which leaves seven named electrodes above 0.369. The conclusion now says that the true scores do better than all 60 searches on shuffled scores.'),
'fig2d-frequency-ranges':('(Problem 3) At P6, CP2 and F4, the best bands above and below 20 Hz differ by about 0.01 in rho, so the chosen band is mostly noise. '+B4+' At seed 0, H-b would change fig2d to not_reproduced.','Outcome kept, resting on H-a as the claims file marks it. The conclusion now gives the count for each seed, says that the choice of band is mostly noise at these three electrodes, and says that H-b would not reproduce it. filter_checks.ipynb adds that butter(3, band) and Yule-Walker LPC would not either. The values read by eye from Figure 2d, which the verifier could not check, come from the claims file and were not checked again.'),
'table2-leapd-moca':(B1+' The null uses 10 shuffles and the nested estimate one split. That is enough for the direction, not for a precise p. (Problem 7, does not affect a conclusion) The p-values in the "mean" rows, and those pooled over 100 rounds, have no inferential meaning.','Outcome kept. The null now has 60 full searches and gives a p for each measure (rho 0.61, AUC 0.49), and the nested estimate has three outer splits (rho 0.20 to 0.23). The verifier asked for at least 100 shuffles; 60 is what fits in a notebook of under an hour. The conclusion, the summary and the README say that the correlation is not evidence that the index measures cognition. The p-values of pooled and averaged rounds are no longer printed.'),
'results-leapd-stronger-than-beta':(B1,'Outcome kept. The advantage over beta power is now computed for each shuffle too. It is larger than the true one in all 60, and the conclusion says that it is no evidence for LEAPD.'),
'table2-moca-pd-and-controls':('(Problem 3) H-a gives not_reproduced for seeds 0, 1 and 2, and partial for seeds 3 and 4. '+B4+' At seed 0, H-b would change table2-moca-pd-and-controls to partial.','Outcome kept, resting on H-a as the claims file marks it, and marked as depending on the seed. The conclusion now calls it fragile and gives the result under H-b and over the seeds.'),
'supptable2-shuffled-moca':(B1s,'No change of outcome. The conclusion and the summary say that this control does not cover the choice of the parameters.'),
'table2-regression-fit':('','Outcome kept. The R2 of the search-matched null is now shown (mean 0.335, p = 0.38), and the conclusion names it.'),
'results-quadratic-better':('','Outcome kept, marked as depending on the seed. The likelihood ratio of the search-matched null is now shown (mean 21.5, against 14.3).'),
'supptable2-shuffled-regression':(B1s,'No change.'),
'table2-detection-all':(B1,'Outcome kept. The search-matched null is shown for the AUC (p = 0.49) and accuracy (p = 0.07), and the nested results for three splits, and the conclusion states them. Found while revising. The kept copy of the first round\'s run gave an accuracy of 70.6% under the seed plus 1000, which is not reproduced, where the record said that every seed agrees. The highest LPC orders work close to rounding precision, and the compiled code depended on the processor. It is now the same on every x86-64 processor, a new cell shows what a change in the last digit does, and two full runs of the revised entry agree in every result. All five seeds give this outcome in both.'),
'fig3c-spectral-auc':(B1,'Outcome kept. The conclusion now says that the parameters of LEAPD were chosen on the same participants.'),
'table2-detection-pd-and-controls':('(Problem 3) The claimed pattern holds in only one of five H-a seeds, the deciding one, and in 4 of 10 settings. At seed 0 the control AUC is lower by only 0.01.','Outcome kept, as the claim\'s own seed decides, and marked as depending on the seed. The conclusion now calls it very fragile and gives these counts.'),
'supptable2-shuffled-detection':(B1s,'No change of outcome.'),
'fig2e-spectral-differences':('','No change. The values read by eye from Figure 2e, which the verifier could not check, come from the claims file and were not checked again.'),
'fig3e-number-of-electrodes':('','No change of outcome. The notes give the gain for each seed from the new run (21, 19, 13, 16 and 5%). The values read by eye from Figure 3e, which the verifier could not check, come from the claims file and were not checked again.'),
}
res=[]
for o in d['outcomes']:
    c=o['claim']; v,r=T[c]
    if r=='As above.': r='As above. The 32 participants are not in the archive.'
    r=re.sub(r' ?\((?:see )?B\d(?:, B\d)*\)','',r).replace(' See B1.','').replace('`','')
    e,resp=X.get(c,('','No change.'))
    if v=='blocked': r+=' All nine blocks are justified.'
    if e: r+=' '+e
    x=dict(claim=c,agrees=v==o['outcome'],outcome=v,reason=r.replace(': ',', '),response=resp); res.append(x)
print('agrees:',sum(x['agrees'] for x in res),'of',len(res))
d['verifications']=[dict(date='2026-12-29',kind='agent',by='Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)',
 reviewed='The first executed notebook with the conclusion cells and the summary removed, the helper module and the claims file, with the paper\'s full text. The verifier tested the helper functions on synthetic inputs and looked at the archive\'s file list for the blocked claims. It did not run the notebook again or download any EEG. Its report is transcripts/anjum-2024/verifier-1-report.md.',results=res)]
s=yaml.dump(d,sort_keys=False,allow_unicode=True,width=100); open(p,'w').write(s)
import itertools
def walk(x):
    if isinstance(x,dict): [walk(v) for v in x.values()]
    elif isinstance(x,list): [walk(v) for v in x]
    elif isinstance(x,str) and (': ' in x or '—' in x or re.search(r'\brather\b',x,re.I)): print('STYLE',x[:160])
walk(d)
E
cp attempts/anjum-2024-01.yaml $TMPDIR/w/rec0.yaml; python3 $TMPDIR/w/rec.py && python3 tools/entry.py check entries/anjum-2024 | tail -4; sed -n '/^verifications/,$p' attempts/anjum-2024-01.yaml | head -150
```

```
agrees: 38 of 38
0 error(s)
verifications:
- date: '2026-12-29'
  kind: agent
  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
  reviewed: The first executed notebook with the conclusion cells and the summary removed, the helper
    module and the claims file, with the paper's full text. The verifier tested the helper functions on
    synthetic inputs and looked at the archive's file list for the blocked claims. It did not run the
    notebook again or download any EEG. Its report is transcripts/anjum-2024/verifier-1-report.md.
  results:
  - claim: methods-impairment-counts
    agrees: true
    outcome: reproduced
    reason: 53, 11 and median 26, all exact (cell 15). (Problem 5, does not affect a conclusion) Two recordings
      correlate at 0.671 at Cz after differencing. The notebook neither names the pair nor explains it.
      Shared line noise is possible, but distinct checksums do not exclude overlapping data.
    response: No change to the claim. On problem 5, the data check now names the pair (sub-121 and sub-133)
      and shows that the correlation is line noise. It is -0.03 from 1 to 45 Hz and -0.78 from 55 to 65
      Hz, and 90% of the power of sub-121 at Cz lies in 55 to 65 Hz. All pairs are also compared at every
[... 132 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import yaml,os
p='attempts/anjum-2024-01.yaml'; d=yaml.safe_load(open(p)); O={o['claim']:o for o in d['outcomes']}
def r(o,k,a,b):
    assert o[k].count(a)==1,a; o[k]=o[k].replace(a,b)
r(O['table2-regression-fit'],'notes','no lower than the true one by more than chance (p = 0.38).','so the true one is no better than chance once the search is counted (p = 0.38).')
v={x['claim']:x for x in d['verifications'][0]['results']}['table2-detection-all']
r(v,'response','The highest LPC orders work close to rounding precision, and the compiled code depended on the processor. It is now the same','The likely cause is rounding, since the highest LPC orders work close to its limit and the compiled code depended on the processor. The code is now the same')
open(p,'w').write(yaml.dump(d,sort_keys=False,allow_unicode=True,width=100))
o=yaml.safe_load(open(os.environ['TMPDIR']+'/w/rec0.yaml'))
print('outcomes unchanged:',[(a['claim'],a['outcome'],a.get('assumed'),a.get('seed_sensitive'),a.get('measured')) for a in o['outcomes']]==[(a['claim'],a['outcome'],a.get('assumed'),a.get('seed_sensitive'),a.get('measured')) for a in d['outcomes']], '| findings order:',[f['kind'] for f in o['findings']]==[f['kind'] for f in d['findings']], '| critical:',sum(f.get('severity')=='critical' for f in d['findings']))
E
python3 tools/entry.py check entries/anjum-2024 | tail -2; python3 tools/entry.py run entries/anjum-2024 | tail -2; ls executed/anjum-2024/handover; git status --short | grep -v "^?? \.\|^?? scripts"; date -u
```

```
outcomes unchanged: True | findings order: True | critical: 0
0 error(s)
pass  filter_checks.ipynb  (650 s, reused)
reused the executed copies of 2026-12-29 22:13 UTC: nothing the run reads has changed since (hash 45931f6e6591). Nothing was executed and no environment was built; --fresh runs it again.
anjum-2024.yaml
filter_checks.ipynb
leapd.py
reproduce_anjum_2024.ipynb
 M attempts/anjum-2024-01.yaml
 M entries/anjum-2024/README.md
 M entries/anjum-2024/entry.yaml
 M entries/anjum-2024/leapd.py
 M entries/anjum-2024/reproduce_anjum_2024.ipynb
 M tools/runner/chain.sh
?? entries/anjum-2024/filter_checks.ipynb
Tue Dec 29 22:15:47 UTC 2026
```

**Agent**

Round 1 is answered for `anjum-2024-01`, and no outcome changed. The verifier's outcomes match the record on all 38 claims: 17 reproduced, 9 partially reproduced, 3 not reproduced and 9 blocked. `entry.py all` passes with 0 errors, and a second full run gave the same results. Nothing is committed.

## Main result
The combined LEAPD index is no better than chance once its parameter search is counted. I repeated the full search on 60 shuffles of the scores:

| Measure | True scores | Shuffled scores | p |
|---|---|---|---|
| Correlation with MoCA (leave-one-out) | 0.656 | 0.60 to 0.75 | 0.61 |
| AUC | 0.845 | 0.80 to 0.91 | 0.49 |

- **Search kept inside the training folds:** the correlation is 0.20 to 0.23 over three splits.
- **Advantage over beta power:** it was larger in all 60 shuffles than with the true scores.
- **Single electrodes:** these do beat every shuffle (p = 0.016), so a weaker real relation may exist.
- **Where it is stated:** the conclusions, README and record now say that a reproduced LEAPD claim matches the paper's number but is not evidence that the index measures cognition.

## Added or corrected, by problem number
- **Spectral reading (2):** the text now says the paper probably divided each spectrum by its total power. With that step, the beta and theta claims would be reproduced. The preset reading still decides, as the verifier advised.
- **Fragile outcomes (3, 4):** the conclusions now give the results by seed and by search reading.
- **The 0.671 correlation (5):** it is 60 Hz line noise shared by sub-121 and sub-133. There is no sign of a duplicated recording.
- **Filter (6):** the group's 2020 code uses the same filter form as ours. A new notebook, `filter_checks.ipynb`, tries a lower filter order, narrower bands and another LPC estimator. Correlations stay similar, but the chosen bands change.
- **p-values (7):** those of pooled and averaged rounds are no longer printed.
- **sub-087 (8):** leaving it out lowers the combined correlation to 0.638 and changes none of the outcomes rechecked.

## A problem I found myself
A kept copy of the round-1 run disagreed with the record on `table2-detection-all` at one seed. The likely cause is processor-dependent rounding. The code now compiles identically on every x86-64 processor, and all five seeds agree.

## Not done
- **100 shuffles:** I ran 60, because 100 would risk passing the notebook's one-hour limit.
- **Filter and estimator checks:** these cover only the paper's eight electrodes, to keep the run short. The Yule-Walker variant used to cover all 60.
- **Values read by eye from Figures 2 and 3:** not rechecked.
- **Reader questions:** none, as the verifier found no clear misreading of the paper.
- **`critical` findings:** the record has none, so round 2 has none to review.

## End of run

57 turns, 162 minutes, $11.47 at API prices, result: success.
