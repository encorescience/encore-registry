**Verifier report, round 2: doi:10.3758/s13415-022-01060-6 on ds004711 v1.0.0**

The claims file has 39 claims, and the attempt record gives an outcome for each: 26 reproduced, 11 partially reproduced, 2 not reproduced. Cell indices are zero-based. "S" marks cells of `registration_seed.ipynb`. `docs/protocol.md` was not among my materials, so I rely on your instructions for its rules.

## 1. Outcomes and assumptions

**I agree with all 39 outcomes.** They match the outcomes printed in cell 159. I found no new misreading of the paper in the claims file. The one gap is still that reading E1 does not list the run-means scoring.

These outcomes are the least firm:

| Claim | Outcome | What it rests on |
|---|---|---|
| `table1-permutation` | reproduced | p = 0.044 under the first registration seed and 0.052 under the second (cell 105, S8). The record marks it `seed_sensitive`. |
| `fig6-age-mpfc-delay` | partially reproduced | 2 of 32 under the first seed, 0 of 32 under the second. Nine of 12 reading and mask combinations give none (cell 127, S8). Marked `seed_sensitive`. |
| `fig6-no-age-effect-thalamus` | reproduced | Smallest p is 0.0511. It rests on the 0.2 mask, B2 (a) and the sub-013 rule (cells 148 and 154). |
| `table1-significant-effects` | partially reproduced | The deciding readings meet neither count. The criterion allows "one combination", and 64 of 96 meet one count (cell 102). |
| `fig5-average-and-parametric-similar` | partially reproduced | Conditional on the 0.2 mask (cell 79). |
| `fig5-dd-contrasts-separate` | reproduced | Exactly 12 of 16, the minimum. Four of 12 main-mask combinations are only partial (cell 82). |
| The two "no voxel differs" maps | not reproduced | Four voxels each, also under the second seed. One reading of each gives none (cells 65 and 71). |

**Assumptions.** Six outcomes carry `assumed: true`:
- `figb5-linear-exponential-no-difference`
- `figb5-delay-no-difference`
- `fig5-average-and-parametric-similar`
- `fig5-dd-contrasts-separate`
- `fig6-age-mpfc-delay`
- `fig6-no-age-effect-thalamus`

Each states its assumption, and each is reasonable:
- The deciding readings are those the claims file names or argues for.
- The 0.2 mask is justified by coverage: 0.8 keeps 28% of accumbens voxels (cell 51).
- The sub-013 rule is disclosed as added after results were known. The overlay (cell 45) and the likeness values (-0.02 without the rule, 0.60 with it, cell 46) support it. Leaving the participant out gives the same outcome.

## 2. Text against outputs

**Statements the outputs do not support.** None changes an outcome.

| Where | Text | Output |
|---|---|---|
| Cell 158 | "Three outcomes would change with a choice…" | The paragraph then names **four**: thalamus, permutation, MPFC delay, average with parametric. It also omits `fig5-dd-contrasts-separate`, the two voxelwise maps and `table1-significant-effects`, which also change with the reading. |
| Cell 158 | "the behavior reproduces to the printed digits" | Too strong. Examples: 6.19 against 6.21 (cell 16), r 0.70 against 0.69 and 0.43 against 0.44 (cell 25), 0.873 against 0.88 (cell 32). All are within tolerance. |
| Record, `figb5-delay-no-difference` | "the 0.8 mask 1" | 2 voxels (cells 71 and 154). |
| Cell 72 and record | "FWE p = 0.082" | 0.0811 (cell 71). |
| Cell 66 and record | "FWE p = 0.073" | 0.0737 (cell 65). |
| Cell 60 and record | accumbens "largest t is 4.15" | 4.14 (cells 54, 59 and 154). |
| Cell 63 and record | accumbens "largest t 0.82" | 0.83 (cell 62). |
| Record, `figb5-bart-average-map` | dimmer half "2.03" | 2.02 (cell 54). |
| Cell 116 and record | "Other readings give 6 to 11" | 6 to 12 (cell 115). |
| Cell 125 and record | "Other readings give 2 to 13" | 1 to 13 (cell 124). |
| Cells 140 and 143, and record | "smallest p 0.086" | 0.087 (cells 139 and 142). |
| Record, `fig6-age-nacc-average` | R² 0.0051, effects to -0.146 | 0.0052 and -0.147 (cell 121). |
| README | "Two outcomes change (see below)" | Nothing follows. The passage is above. |

- **Likely cause.** Most of these are last-digit differences, which suggests the text was written from another execution. Cell 0 says the processor instructions are now fixed, so the text should be regenerated from the final outputs.
- **Alignment wording (cell 55).** "Alignment explains little of the weak effect" is stronger than the test allows. The "better aligned" split uses likeness of the functional image near the accumbens, which also depends on signal loss. In the contact sheet (cell 46), sub-124 and sub-139, the two lowest, seem to differ by having less dark signal loss, not by position.
- **Measured values for `fig5-age-covariates`.** The record gives the n = 168 values (-0.227, -0.447, 0.555). Cells 94 and 159 print the pairwise values as "measured" (-0.204, -0.410, 0.555). The outcome rests on the former.

All other Result conclusions, Summary sentences, README statements and notes that can be checked against an output agree with it. The prose of the second notebook also agrees with its outputs.

**My round-1 reasons.** All 39 are in the record in my own words, with the relevant section B points added. Several counts changed between the copy I reviewed and this one:
- accumbens average: 29 to 24
- MPFC linear against exponential: 6 to 7
- null effects: 641 to 646
- negative effects: 101 to 96
- total significant effects: 127 to 122

Only the response for `fig6-age-mpfc-delay` explains this. The others say "No change" or do not mention it.

## 3. Round-1 points

| Point | Status |
|---|---|
| B1, rule added after results | Resolved. Outcomes are shown with the rule off and without sub-013 (cell 154). |
| B2, 0.2 mask | Resolved. Conditional outcomes are named (cells 80, 149 and 155). |
| B3, one registration seed | Largely resolved. A second seed was run on all 175 participants and two outcomes flip. Two seeds were run, not five, and this is disclosed. |
| B4, permutation under other readings | Resolved. p < 0.05 in 96 of 96 combinations with the main mask and 91 of 96 with the 0.8 mask (cell 106). |
| B5, rule for choosing the reading | Resolved (cell 103, notes and deviations). |
| B6, alignment not shown | Largely resolved (cells 45, 46 and 54). Alignment and signal loss in the accumbens are still not cleanly separated. |
| B7, B1c counts | Resolved (cell 156). |
| B8, prose errors | Both resolved (cells 50 and 53). New ones are listed in section 2. |
| B9, unlisted scoring | Resolved in the notebook (cell 8). The record says the gap was put to a reader; I cannot see that file. |
| B10, event timing | Improved by the visual cortex check (cell 49). Still not proven for every run, as the notebook says. |

**What remains that bears on a conclusion:**
1. `table1-permutation` and `fig6-age-mpfc-delay` depend on the registration seed.
2. The thalamus outcome depends on three choices and has a margin of 0.001 in p.
3. The accumbens gap to the paper is unexplained (VOI t = 0.59 here, 8.04 with the paper's values, cell 54). It bears on both BART maps and on `fig6-age-nacc-average`.
4. The effect of replacing SPM12 is unknown without SPM12 output for some participants.

## 4. Critical findings

**No finding is rated `critical`.** I would not raise any to critical.

- **Finding 2 (`pumps_demean_type`, major)** is the nearest candidate. Cell 11 shows what it states: 12.0% agreement, 7,643 missing values and a mean of -2.28. `major` is right, because the missing values, the non-zero mean and the count within each balloon are visible in the column.
- **Finding 1 (skull-stripping, major)** is shown in cell 51: 28%, 59% and 69% kept, and one participant with no accumbens voxel.
- **Findings 3 to 5 (major)** are shown in cell 13, with one exception. The motion statement in finding 3 is shown in cell 42, not in the cell the finding names.

No finding gives `versions` or `fixed_in`.

## 5. Plots

I opened the plots of all claim cells and of the major findings' cells. None contradicts the printed numbers.

**Mislabelled or misleading**
- **Cell 35:** the 1% condition is labelled "difference True", in the plot and in the printed table.
- **Cells 65 and 71:** the maps are at p < 0.001 uncorrected, as titled, but the outcome rests on four corrected voxels that are not marked. The ±15 colour scale makes them indistinguishable from the rest.
- **Cell 94:** the panels show the pairwise r (-0.20 and -0.41), while the outcome rests on n = 168.

**Incomplete**
- **Cells 59 and 62:** the accumbens, the region that fails, is not outlined. In cell 59 the strong striatal activation at y = 12 can be read as the effect being found.
- **Cell 68:** the occipital pole decrease, one of the four effects tested, is not in the slices shown.
- **Cell 76:** the 0.93 correlation and two of the three cross-task pairs are not plotted.
- **Cell 79:** the correlations with linear against exponential, which the criterion also uses, are not plotted.
- **Cell 45:** sub-013 is shown for the BART only, although the rule also applies to its delay discounting run.

**Minor**
- **Cell 51:** the legend covers the tops of some bars, and the region colours are not explained.

**No plot**
- **Cell 13 (findings 3 to 5):** none is needed for missing columns. The motion plot in cell 42 serves finding 3.
