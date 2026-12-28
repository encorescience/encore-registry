# huang-2017 · verifier-2 · run 49190864772

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  ls -la; ls paper docs 2>/dev/null; cat round-1-report.md
```

```
total 268
drwxr-xr-x 6 runner runner    4096 Dec 14 01:50 .
drwxr-xr-x 8 runner runner    4096 Dec 14 01:50 ..
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 14 01:18 .bash_profile
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 14 01:18 .bashrc
drwxr-xr-x 5 runner runner    4096 Dec 14 01:50 .claude
-rw-r--r-- 1 runner runner       0 Dec 14 01:50 .env
-rw-r--r-- 1 runner runner       0 Dec 14 01:50 .env.development
-rw-r--r-- 1 runner runner       0 Dec 14 01:50 .env.development.local
-rw-r--r-- 1 runner runner       0 Dec 14 01:50 .env.local
-rw-r--r-- 1 runner runner       0 Dec 14 01:50 .env.production
-rw-r--r-- 1 runner runner       0 Dec 14 01:50 .env.production.local
-rw-r--r-- 1 runner runner       0 Dec 14 01:50 .env.test
-rw-r--r-- 1 runner runner       0 Dec 14 01:50 .env.test.local
drwx------ 2 runner runner    4096 Dec 14 01:50 .git
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 14 01:18 .gitconfig
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 14 01:18 .github
-rw-r--r-- 1 runner runner       0 Dec 14 01:50 .gitmodules
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 14 01:18 .idea
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 14 01:18 .mcp.json
[... 87 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat README.md; diff huang-2017.yaml huang-2017-01.yaml | head -50; wc -l *.yaml
```

```
# Huang, Liu et al. (2017) from CRCNS tes-1

Tests the findings of [Huang, Liu et al. (2017)](https://doi.org/10.7554/eLife.18834) that can be
tested on [CRCNS tes-1](https://doi.org/10.6080/K0XW4GQ1). The data set holds one fitted voltage
per intracranial electrode at 1 mA, the electrode coordinates, and the MRI and head segmentation
of each subject (one per montage for P014). The raw recordings, per-session values, DTI and the
alternative models are not in it.

| Claim | Outcome |
|---|---|
| 1205 of 1380 electrodes usable, per-subject counts | Reproduced |
| Depth fields as strong as cortical (SD 0.059 and 0.065 V/m) | Reproduced (current release) |
| Literature conductivities give close magnitudes (slopes) | Partially reproduced |
| Other subjects' models predict worse than the own model | Reproduced (pairs in MNI coordinates, not in voxel coordinates) |
| Figure 3: linearity, frequency, stability (three claims) | Blocked: data missing |
| Truncated FOV, CSF, three-layer skull, DTI (four claims) | Blocked: data missing (a truncated-FOV variant on 9 montages is shown) |
| Claims on individually optimized conductivities (14 claims) | Blocked: too large |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.
[... 81 more lines not kept]
```

**Agent calls Bash**

```bash
cd  head -c 3000 huang-2017.yaml; echo ----; head -c 3000 huang-2017-01.yaml
```

```
# Claims for Huang, Liu, Lafon, Friedman, Dayan, Wang, Bikson, Doyle, Devinsky & Parra (2017),
# eLife 6:e18834, "Measurements and models of electric fields in the in vivo human brain during
# transcranial electric stimulation", doi:10.7554/elife.18834, on CRCNS data set tes-1
# (doi:10.6080/K0XW4GQ1).
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-13,
# protocol as stated in docs/protocol.md (Reader), version pilot-20.
#
# Text read: the version of record (PMC5370189, open access), JATS XML flattened to text under
# paper/: main text, Materials and methods, the legends of Figures 1 to 9, of Figure 8, figure
# supplement 1 and of Figure 5, source data 1 (animations), and Table 1. The paper has no other
# supplementary file. No PDF was supplied. The text of the Figure 2 legend lacks its panel A (the
# P014 montages), so the positions of the P014 montages B to D are not given in words.
# The published correction (eLife 2018, doi:10.7554/eLife.35178) was not supplied and was not
# read. The data set's descriptor says its voltages were updated to follow that correction, so
# numbers recorded here are those of the original version of record and may differ from the
# corrected ones. The descriptor (paper/tes-1.data-description.txt) was read only to know what
# the data set holds; no claim comes from it.
#
# Code: the paper links no analysis code. Models were built with SPM8, ScanIP v4.2 and Abaqus
# v6.11 and fitted with Matlab's Pattern Search (Methods, Computational current-flow models).
[... 82 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 60,507p huang-2017-01.yaml
```

```
was not saved. It is not part of the entry and no number from it is used. With the literature conductivities
    (not this claim's model) the voltage correlations are 0.78 to 0.99 (reproduce_huang_2017.ipynb, finding-polarity).
- claim: fig5e-p03-field-correlation
  outcome: blocked
  blocked_by: too_large
  notes: 'Needs the optimized-conductivity model of P03; blocked as voltage-correlation. The pair count, which needs
    only the recordings, is within 45 +- 4.5 under one reading: 48 pairs with pairs chosen in MNI coordinates, each
    electrode with its pair. Pairs in voxel coordinates give 69 (each electrode with its pair) or 38 (each pair
    once), and MNI pairs counted once 25 (reproduce_huang_2017.ipynb, claim:fig5e-p03-field-correlation).'
- claim: field-correlation-per-subject
  outcome: blocked
  blocked_by: too_large
  notes: Needs the optimized and median-conductivity models; blocked as voltage-correlation; the run-time estimate
    is in the notes of voltage-correlation.
- claim: fig5fg-pooled-correlation
  outcome: blocked
  blocked_by: too_large
  notes: 'Needs the optimized models; blocked as voltage-correlation. The pair counts, from the recordings alone
    (reproduce_huang_2017.ipynb, claim:fig5fg-pooled-correlation): no reading puts the cortical count within 405
    +- 40.5 (135 to 591 over the pair readings and the two P014 readings; 453 with voxel pairs, each electrode with
[... 428 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 50,200p huang-2017.yaml
```

```
# t(89) the 90 cross-subject comparisons. Literature conductivities (S/m) are GM 0.276, WM
# 0.126, CSF 1.65, skull 0.01, scalp 0.465, air 2.5e-14, gel 0.3, electrode 5.9e7, spongiosa
# 0.02865, compacta 0.0064, drain and electrode strips below 1e-14 (Methods, Conductivity
# optimization). Optimal conductivities minimize Equation 1 (mean square error of mean-subtracted
# projected fields) over scalp, skull and brain conductivity with CSF fixed at 1.65 and GM/WM fixed
# at 2.19, by Pattern Search stopped after 300 evaluations, on the realistic model (RM).
#
# Details the paper leaves open, used in several criteria. (1) Sidedness of the t-tests is not
# stated, but the reported pairs fix it: two-sided p for t(12) = 2.36, 1.51, 1.78, 1.72 and 2.35 is
# 0.036, 0.157, 0.100, 0.111 and 0.037, for t(10) = 6.17 and 2.63 it is 1.1e-4 and 0.025, and for
# t(89) = 5.60 it is 2.4e-7, all matching the printed p; one-sided values do not. The exception is
# t(12) = 4.39, printed p = 10^-4, whose two-sided p is 9e-4 (one-sided 4e-4). (2) Whether t-tests on
# correlations use r or Fisher's z of r; both readings are named. (3) Which inter-electrode
# distance divides the voltage difference, the localized coordinates or the nominal spacing (10 mm
# grids and strips, 5 mm depth); both readings are named. (4) Whether each electrode contributes
# its own pair, so mutual closest pairs count twice, or each pair counts once; both are named
# (the reported N of 45 for P03, against 118 usable electrodes, may help decide). (5) Whether the
# data set's original or "Corrected" files are used; the paper's results predate the correction,
# so the original files are the main reading and the corrected files a variant. (6) Pattern
# Search starting point and bounds; literature values as the start is the standard choice, named
[... 131 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n "id: " huang-2017.yaml | head -40; awk '/id: fig5fg-pooled/,/id: fig6a/' huang-2017.yaml; awk '/id: fig7-literature/,/id: optimal-cond/' huang-2017.yaml; awk '/id: individual-anatomy/,/id: csf-matters/' huang-2017.yaml
```

```
74:- id: electrode-counts
98:- id: fig3a-linear-with-intensity
111:- id: fig3b-frequency-drop
128:- id: fig3c-stability
143:- id: voltage-correlation
161:- id: fig5e-p03-field-correlation
185:- id: field-correlation-per-subject
208:- id: fig5fg-pooled-correlation
249:- id: depth-fields-as-strong
271:- id: fig6a-max-field-midline
289:- id: p014-lateral-montages
311:- id: max-field-08-at-2ma
335:- id: prediction-error-maxima
357:- id: fig6c-deep-field
375:- id: fig7-literature-slopes
397:- id: optimal-conductivities
429:- id: median-better-distribution
444:- id: median-magnitude-not-different
459:- id: individual-anatomy-matters
479:- id: extended-fov-better
[... 134 more lines not kept]
```

**Agent**

Read the record and claims; now extracting notebook outputs.

**Agent calls Bash**

```bash
cd  python3 - <<'E' > $TMPDIR/nb.txt
import json
nb=json.load(open('reproduce_huang_2017.ipynb'))
for i,c in enumerate(nb['cells']):
    print(f"=== CELL {i} [{c['cell_type']}] id={c.get('id')} tags={c.get('metadata',{}).get('tags')}")
    src=''.join(c['source'])
    print(src if c['cell_type']=='markdown' else src[:1500])
    for o in c.get('outputs',[]):
        if 'text' in o: print('--OUT--\n'+''.join(o['text']))
        elif 'data' in o and 'text/plain' in o['data']: print('--OUT--\n'+''.join(o['data']['text/plain'])[:3000])
        elif o.get('output_type')=='error': print('--ERR--',o['ename'],o['evalue'])
E
wc -l $TMPDIR/nb.txt; grep -n "=== CELL" $TMPDIR/nb.txt
```

```
1440 /tmp/claude-1001/nb.txt
1:=== CELL 0 [markdown] id=50f9eaa4 tags=None
61:=== CELL 1 [code] id=872ed279 tags=None
81:=== CELL 2 [markdown] id=afa5210b tags=None
87:=== CELL 3 [code] id=0d6ae19a tags=['sanity']
124:=== CELL 4 [code] id=fb954263 tags=['sanity']
165:=== CELL 5 [code] id=98f3bb64 tags=['sanity']
206:=== CELL 6 [markdown] id=c4a34720 tags=None
209:=== CELL 7 [code] id=b93cec3b tags=['sanity']
282:=== CELL 8 [markdown] id=6141ad01 tags=None
287:=== CELL 9 [code] id=5b457ca9 tags=['finding-p014-montage-labels']
310:=== CELL 10 [markdown] id=2c6983dd tags=None
316:=== CELL 11 [code] id=2f19d189 tags=['finding-voxel-units']
331:=== CELL 12 [markdown] id=4c0dd997 tags=None
335:=== CELL 13 [code] id=45cad142 tags=['sanity']
369:=== CELL 14 [markdown] id=eb7fec7c tags=None
376:=== CELL 15 [code] id=72f056b7 tags=['sanity']
411:=== CELL 16 [markdown] id=48dd6ac3 tags=None
416:=== CELL 17 [code] id=8b6f444e tags=['finding-release-scale']
434:=== CELL 18 [markdown] id=044048af tags=None
[... 31 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "limit": 700
}
```

```
1	=== CELL 0 [markdown] id=50f9eaa4 tags=None
2	# Reproducing Huang, Liu et al. (2017) from CRCNS tes-1: recordings and literature-conductivity models
3	
4	**Paper.** Huang Y, Liu AA, Lafon B, Friedman D, Dayan M, Wang X, Bikson M, Doyle WK, Devinsky O,
5	Parra LC (2017). Measurements and models of electric fields in the in vivo human brain during
6	transcranial electric stimulation. *eLife* 6:e18834.
7	[doi:10.7554/eLife.18834](https://doi.org/10.7554/eLife.18834). The claims file
8	(`claims/huang-2017.yaml`) was written from the version of record (PMC5370189), main text,
9	Methods, legends and Table 1. The published correction (doi:10.7554/eLife.35178) was not read.
10	
11	**Data set.** CRCNS tes-1, [doi:10.6080/K0XW4GQ1](https://doi.org/10.6080/K0XW4GQ1), read from
12	the public bucket `crcnsarchive` under `tes-1/live/`. CRCNS data sets are not versioned
13	(`docs/archives/crcns.md`); the version is recorded as `unversioned`, with the MD5 sums of the
14	files read from the data set's `checksums.md5`:
15	
16	| File | MD5 | What it is |
17	|---|---|---|
18	| `live/data.tar.gz` | 16f7c143bc706d521345f3066f09ffa4 | current release (descriptor version 0.92) |
19	| `live/old/data.tar.gz` | 3c3ebe296126c3163f9af1c4f1d457f3 | the earlier release CRCNS keeps under `old/` |
20	
[... 680 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "offset": 700,
 "limit": 370
}
```

```
700	    return pd.DataFrame({"montage": m, "E": tes.projected(d.v, p), "depth": p.depth.values})
701	
702	rows, paircounts = [], {}
703	for rel in ("current", "old"):
704	    for coords, divide, count in READINGS:
705	        allE = pd.concat([measured_pairs(m, coords, divide, count, rel) for m in tes.MONTAGES])
706	        paircounts[(coords, divide, count)] = allE
707	        for p14 in ("P014B", "P014 all four"):
708	            sel = allE[allE.montage.isin(tes.MONTAGES[:9] + (["P014B"] if p14 == "P014B" else ["P014A", "P014B", "P014C", "P014D"]))].copy()
709	            for sub in (False, True):
710	                x = sel.copy()
711	                if sub:
712	                    x["E"] = x.E - x.groupby("montage").E.transform("mean")
713	                sc, sd = x.E[~x.depth].std(), x.E[x.depth].std()
714	                rows.append({"release": rel, "coords": coords, "divide": divide, "count": count, "P014": p14, "mean subtracted": sub,
715	                             "N cortical": int((~x.depth).sum()), "N depth": int(x.depth.sum()),
716	                             "SD cortical": round(sc, 4), "SD depth": round(sd, 4), "depth/cortical": round(sd / sc, 2),
717	                             "both within tolerance": bool(abs(sc - 0.059) <= 0.0059 and abs(sd - 0.065) <= 0.0065)})
718	sdtab = pd.DataFrame(rows)
719	print(sdtab.to_string(index=
[... 350 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n -i -E "correct|version|half|factor|0\.9|change" paper/tes-1.data-description.txt | head -40; grep -n -i -E "0\.059|correction|slope|s = 0\.72|t \(89\)|co-regist|normaliz" paper/10.7554-elife.18834.txt | head -30
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "offset": 1066,
 "limit": 380
}
```

```
1066	=== CELL 39 [markdown] id=58a6b7cb tags=None
1067	## individual-anatomy-matters
1068	
1069	> Predicting a subject's recordings with other subjects' models at co-registered electrode
1070	> locations gives significantly worse correlations than the subject's own model.
1071	
1072	For each of the ten subjects (P014 with its mid-line montage P014B) and each of the nine others,
1073	the other subject's literature-conductivity model is read at the subject's electrodes carried
1074	through MNI space; r of projected fields; difference from the own-model r; one-sample two-sided
1075	t-test of the 90 differences. The data set gives each electrode's MNI and voxel coordinates but
1076	not the normalization, so an affine from voxel to MNI coordinates is fitted to each subject's
1077	electrodes and inverted to place the other subject's electrodes in this model (assumption). The
1078	fit drops electrodes more than three times the median residual off and is repeated (a standard
1079	robust fit). The cell below shows how well this places electrodes: the residuals, and how close
1080	the co-registered electrodes land to the other subject's brain compared with the subject's own
1081	electrodes in its own model. The two readings of the criterion (nearest brain node to the MNI
1082	coordinate; projected field from the voltages at the nearest nodes) are the same computation
1083	here. The own model is read at the electrodes' own voxel coordinates (the criterion's own-model
1084	r); as a control for the registration error, it is also read after the same round trip through
1085	MNI space, so that both sides pass through a fitted affine. The test is run on r and, as the
[... 356 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n -i -E "millim|in mm|\(mm\)" paper/tes-1.data-description.txt | head; grep -n -o -i -E ".{100}all relevant measurement.{80}" paper/10.7554-elife.18834.txt; grep -n -o -i -E ".{150}co-registered.{150}" paper/10.7554-elife.18834.txt | head -3
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  grep -n -o -i -E ".{120}publicly available.{60}" paper/10.7554-elife.18834.txt | head; grep -n -i -E "def pairs" -A40 tes.py | head -60
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  grep -n -o -i -E ".{100}(relevant|make.{0,20}available|data.{0,30}available).{80}" paper/10.7554-elife.18834.txt | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  grep -rn -i "relevant" paper/ | head
```

Result: not kept, because it reads the paper's text.

**Agent**

**Verifier report, round 2: Huang, Liu et al. 2017 (eLife 6:e18834) on CRCNS tes-1**

The claims file has 25 claims, and the attempt record has 25 outcomes:
- 4 tested: 3 reproduced and 1 partially reproduced;
- 7 blocked because the data are missing (`data_missing`);
- 14 blocked as too large to run (`too_large`).

### 1. Outcomes

| Claim | Agree? | Comment |
|---|---|---|
| electrode-counts | yes | Cell 26: every per-subject count and both totals (1205 of 1380) match, under all three P014 readings and in both releases. |
| fig3a, fig3b, fig3c | yes | Cell 19: no file holds per-current, per-frequency or per-session values. |
| voltage-correlation and the 13 other `too_large` claims | yes | I accept the author's reading of the protocol for `too_large`. Some of the run-time figures behind the estimate are not in the outputs (section 2). |
| fig5e-p03-field-correlation | yes (blocked) | Cell 33: the P03 count is 48 with MNI pairs counted per electrode, which is within 45 ± 4.5. |
| fig5fg-pooled-correlation | yes (blocked) | Cell 33: no reading gives a cortical count within 405 ± 40.5. |
| depth-fields-as-strong | yes | Cell 29: 0.0593 and 0.0658 V/m on the current release; 5 of 32 readings pass, 0 on the earlier release. The outcome depends on which release is used, but that choice is not marked `assumed: true`. It is stated as a deviation and the data support it. Cell 36 adds independent support the record does not cite: the model slopes are about 0.8 on the current release and about 0.4 on the earlier one, against the paper's 0.83 and 0.68. |
| fig7-literature-slopes | yes, now | I said not_reproduced in round 1. With the release settled, cell 36 shows both means within tolerance in all 48 current-release rows, while P03 (0.848 to 1.095) is out in every row. The criterion defines only "reproduced", so partially reproduced is a fair use of the protocol. It rests on the substitute voxel model and on the sign set from the data; both are stated. |
| individual-anatomy-matters | yes, with a caveat | Cell 41: with MNI pairs, t(89) = 3.11 to 3.92. The registration-matched control still passes there (p = 0.021 to 0.027). `assumed: true` is set and the registration assumption is stated and reasonable. Caveat in section 3. |
| extended-fov-better | yes (blocked) | Cell 44: the occipital pad lies 52 to 100% below the original field of view in six subjects. The 9-montage variant is correctly kept out of the outcome. |
| csf-matters-for-magnitude, three-layer-skull-no-gain, dti-no-advantage | yes | None of these data are in the data set. |

### 2. Text the printed outputs do not support

- **Solve times.** The record (voltage-correlation notes) says "One solve … takes 21 to 52 s (… the model cell)", and cell 47 says "20 to 53 s at 1 mm (printed above)". Cell 20 prints 16 s (P010) to 42 s; cell 21 prints 48 s, at a tighter tolerance. The other run-time figures in cell 47 and the record are not in any output: "89 in 4.5 min on P03", and the capped notebook that "ran for 100 minutes". The conclusion does not change.
- **Run time.** The README says "about 30 minutes"; cell 48 prints a total of 18.9 min.
- **Finding 4.** It says "Nine claims cannot be tested for that reason", but the record has 7 `data_missing` outcomes.
- **Cell 14.** "the claims below show that it does not change the results" (counting voxel coordinates from 0). This is shown only for fig7 (cells 36–37), and there P09's r_E moves from 0.789 to 0.875. It is not run for individual-anatomy-matters.
- **Cell 31 and the depth-fields notes.** "Dividing by the nominal spacing gives a depth SD of 0.054 to 0.058" is true only for voxel pairs. With MNI pairs the depth SD is 0.042 to 0.051 (cell 29). Minor.
- **Cell 0.** "…and are twice the earlier release's under every reading" reads as if it were the paper's SDs. Cell 29 supports it only as current-release SDs being twice the earlier ones. Minor wording.
- **extended-fov notes.** "P04 has none": cell 44 shows 11 columns. Minor.
- **Helper module, not the notebook.** The `tes.pairs` docstring says the strict radius test is "shown not to matter"; no output shows this.
- **Finding 7** (the unmarked pasted voxels) names no notebook or output, although cell 44 shows the edge of the field of view.

Everything else checks against the outputs: the remaining "**Result:" sentences (cells 27, 34, 38, 42, 46), the Summary (cell 49), the README table and the record's notes.

The record states my round-1 reasons faithfully, mostly in my own words.

### 3. Round-1 points

**Resolved:**
- **1 (nominal pairing).** `tes.pairs` now takes the closest electrode within the radius and divides by the nominal spacing only in that reading. The divisor no longer changes the counts (cells 29 and 33).
- **2 (release).** The current release is the pinned one and both releases are shown. This is settled as far as the data allow; the correction notice is still unread.
- **3 (registration).** The affine is now fitted robustly, the landing check is printed, and the matched control is run for every reading (cells 40–41).
- **4 (pair counts).** Cell 33 checks them.
- **8 (variants).** The Corrected and base-0 variants are now carried through to the three fig7 numbers (cell 36).
- **Section C, extended-fov.** Checked (cell 44).

**Not changed, accepted:** problem 5 (`too_large`); the author's response cites the protocol.

**Still open, bearing on a conclusion:**
- **No single pair reading reproduces both tested claims that depend on the pair reading.**
  - depth-fields-as-strong passes only with pairs chosen in voxel coordinates (cell 29).
  - individual-anatomy-matters passes only with pairs chosen in MNI coordinates (cell 41).
  - The paper's pair counts do not decide between them. The voxel reading that reproduces the SDs gives P03 N = 69 against 45, and a cortical N of 453 against 405 (cell 33).
  - Each outcome meets its criterion's "one reading" rule, but both are fragile and neither the record nor the Summary says they rest on opposite readings.
- **individual-anatomy-matters rests on few pairs.** The MNI reading uses 376 pairs in total, against 629 with voxel pairs (cell 33). Some subjects have very few: 14 for P07 and 23 for P04 (cell 41). Every reading is also weaker than the paper's t(89) = 5.60, which the record does state.
- **The release choice is inferred, not documented.** The correction text has not been read, and the version of record predates it. That the version of record matches the post-correction release is plausible but unexplained.

### 4. Critical findings

No finding in the attempt record's `findings` is rated `critical`.

Finding 6 (the release scale) gives `versions`. Cells 4 and 17 show what it states in each version it names: both `old/data.tar.gz` and `old/HuangLiu2016dataset.zip` hold exactly half the voltages of `live/data.tar.gz`, in all 17 tables. It gives no `fixed_in`. `major` is the right rating: the pinned current release is correct by the evidence, and the descriptor does record that the data were updated.

## End of run

16 turns, 2 minutes, $1.23 at API prices, result: success.
