The Howard 2022 attempt is finished and handed over for verification: 23 claims reproduced, 3 partially reproduced, 3 not reproduced and none blocked. The entry check gives 0 errors, the clean run passes, and nothing is committed.

## 1. Outcomes

Both datasets are pinned at 0.220708.1652.

| Claim | Outcome | Main numbers |
|---|---|---|
| metadata-table-link (added by me) | reproduced | 132 of 132 files match one row of the paper's table |
| human-cells-subjects | partially reproduced, assumed | 118 files are 114 cells; 35 patient ids (17 M, 18 F) are 30 people |
| mouse-cells-subjects | partially reproduced | 11 cells match; the 5 mice cannot be identified |
| total-recordings | reproduced | 132 |
| table1-human-condition-counts | reproduced | all 12 counts |
| fig1-region-sex-counts | reproduced | 103, 60, 43, 8, 7 |
| human-age-distribution | reproduced | 40.2 ± 12.0 years, 21 to 59 |
| morphologies-neuromorpho | reproduced | 7 of 7 by one of the code's two lists, 6 of 7 by the other |
| qc-baseline-drift | partially reproduced | 2 of 132 recordings exceed 10 mV |
| stimulus-durations | not reproduced | 82.6% within range (90% needed); 23 files have 1.2 s steps |
| fig2-example-traces | not reproduced | holds in 1 of 3 cells; both human cells first spike at 150 pA, not 100 |
| fig3a, blockers and input resistance | reproduced | 208 against 80.9 MOhm, p = 9.3e-05 |
| fig3b, species and input resistance | reproduced | p = 0.21; rests on four mis-scaled mouse files |
| fig3c, fig3e, blockers and spike width, rate | reproduced | p = 0.265, 0.797 |
| fig3d, species and spike width | reproduced | 2.25 against 1.55 ms, p = 0.036 |
| fig3f, species and rate | reproduced | p = 0.944 |
| fig4a, NMDG and input resistance | reproduced | 266 against 179.5 MOhm, p = 0.024 |
| fig4b, cutting solution and sag | reproduced | p = 0.752 |
| fig4c, example traces | reproduced | 71 against 41 mV |
| fig5a, fig5c, lobe | reproduced | p = 0.249, 0.174 |
| fig5b, fig5d, sex | reproduced | p = 0.189, 0.951 |
| epileptogenic-tissue-by-lobe | not reproduced | 0 of 15 frontal and parietal cells are labelled |
| fig6, age and seizure duration (4 claims) | reproduced | p = 0.92, 0.88, 0.24, 0.35 |

## 2. Dataset, assumptions and questions

**Critical findings (000293)**
- Five patients are deposited under two patient ids each. For one pair, age and sex contradict.
- Four cells are deposited twice, under different patient ids.

**Major findings**
- Four 2018 mouse files have a wrong voltage scale, with spikes peaking at +113 to +163 mV. Without them, human input resistance is higher than mouse (208 against 119 MOhm, p = 0.004), where the paper reports no difference.
- Every file has its own `subject_id`. Human patients can be read from its first part; mice cannot be told apart.
- Layer, resection location, cutting solution, seizure duration and the cell labels are only in the paper's GitHub table. Neither dandiset links to it.

**Minor findings**
- Three recordings that failed the paper's quality control are deposited without a flag.
- 37 files have wrong units or conversion factors, and store the current as a voltage clamp series.
- 94 files are sampled below the stated 20 kHz.

**Assumption:** people are counted by the patient id inside `subject_id`, as the paper's code does.

**Questions for the paper's authors**
1. Was it intended that the code uses different current floors for input resistance, -100 and -500 pA? In Figure 3A they split exactly by solution. With one floor for all cells the effect holds but is smaller (208 against 130, or 153 against 81 MOhm).
2. Which cells are in Figure 6? The legend says L5, but the printed values fit all 81 cells. For L5 alone, sag correlates with age (p = 0.037) and seizure duration (p = 0.048).
3. Are the epileptogenic labels missing from the table for the frontal and parietal cells?
4. Which ids and demographics are right for the five patients, and which mouse does each file come from?
5. What was the gain of the four 2018 mouse recordings?

**Questions for a reader:** none asked.

## 3. Protocol points

1. It does not say whether a count claim means the files deposited or the cells the paper kept. I used the paper's 118, showed both, and marked the main count as an assumption.
2. It is unclear whether labels from the paper's own table call for `with_labels` or `with_inputs`. I used `with_inputs` on 23 claims.
3. The author writes the link claim's criterion after seeing the join, so it is not blind. I said so in the claims file's header.
4. The schema rejects `inferred` on a link claim, which is not documented. I removed the field.
5. The default Python cannot run the paper's IPFX 1.0.3, and the protocol does not cover this. I used Python 3.8 with a few extra version limits.
6. The hand-over removes whole cells that start with "**Result:". This is not in the writing instructions, so I gave each result its own cell.

## 4. Runtime and failures

- The notebook takes about 90 s, and the full check and run about 1 min 45 s.
- The first full run stopped at the check on point 4 above. The attempt record was also invalid YAML at first. Both are fixed.
- After the first clean run I found that my text called the patient ids "subject ids". I corrected it and ran again; no outcome changed.
- `claims_check.py` still reports 3 problems. They are p-values printed only inside the Figure 6 panels, so they are not in the paper's text file.
- NeuroMorpho.org has no versions, so its records are only dated (2026-12-25).
