I tested all 19 of the paper's claims plus one link claim I added: 18 are reproduced, 2 partially reproduced and none blocked. The entry passes its checks (0 errors), runs from a clean environment, and the handover package is built.

## 1. Outcomes

| Claim | Outcome | Measured (paper) |
|---|---|---|
| sex-table-link (added by me) | reproduced | 18 of 18 rows match; 12 males |
| table1-cohort | reproduced | every median matches with the code's definitions |
| cleaning-fractions | **partially reproduced** | 0.021, 0.023, 0.650% (0.02, 0.02, 0.5%) |
| rr-count | reproduced | 2726 (2726) |
| detrending-r2 | reproduced | 0.975 (0.97) |
| sdrr-points | reproduced | 22 (22) |
| table2-model1-best | reproduced | AIC 3179, 3855, 3475 (3179, 3855, 3477) on all windows |
| fig3-hr-aligns | reproduced | all three patterns visible |
| model1-pooled-coefficients | reproduced | 1324.9 ms, 19.60 beats/min (1325, 19.6) |
| table3-tau-vo2max | reproduced | -0.598 (-0.60), absolute VO2max only |
| table3-tau-map | reproduced | -0.620 (-0.62) |
| table3-tau-pvt1 | reproduced | -0.527 (-0.53) |
| table3-tau-pvt2 | reproduced | -0.470 (-0.47) |
| table3-tau-peakhr | reproduced | -0.027, p = 0.91 (-0.03, p = 0.91) |
| table3-tau-hrr | reproduced | 0.505 (0.51) |
| table3-b-no-linear | reproduced | 0 of 6 significant |
| b-rank-correlation | **partially reproduced** | 0.60, 0.64, 0.58, 0.54 (0.6, 0.6, 0.64, 0.64); PVT2 is out of tolerance |
| males-tau-correlations | reproduced | -0.676, -0.656 (-0.68, -0.66) |
| fig4-sensitivity-order0 | reproduced | 23 of 26 sizes significant (22) |
| s1fig-other-orders | reproduced | order 2 has the fewest for every index |

## 2. Findings, assumptions and questions

**Dataset, major**
- There is no sex column. The page says 10 males and 8 females, but the authors' repository has 12 and 6.
- In participants 1, 2, 3 and 16, VO2 runs 3 to 19 s later against the heartbeats than in the authors' repository copy. The data don't show which copy is right.

**Dataset, minor**
- 1,148 RR values are blank (participants 11 and 17). The time column gives them back exactly.
- VO2 is labelled mL/min but holds L/min.
- RR moves in 4 ms steps, not 1 ms.
- Rest before effort lasts about 3 min, not 5.
- Five RR values are unmarked recording gaps of 5 to 30 s.

**Paper**
- The VO2max correlation holds only for absolute VO2max. Per kg, the unit used in Table 1, r = -0.09 (p = 0.71).
- The male count, one p-value and one rank correlation are inconsistent within the paper.
- The cleaning passes and the peak definitions differ between the Methods and the code.

**Assumptions:** no outcome is marked as resting on one.

**Question for the authors:** did the analysis by sex cover only the four main indices, or all of Table 3? In the second case, tau also correlates with heart rate recovery in males (p = 0.02), and the claim would not hold.

**Questions to a reader:** none.

## 3. Protocol points

1. **Claims that are mostly testable on the dataset:** the protocol has no label for a claim where one value needs outside data. I marked `table1-cohort` as `with_inputs`, which moves it out of the dataset's own count.
2. **Editing the claims file:** it doesn't say whether the author may change `data` and `depends_on`. I changed only those fields on `table1-cohort` and `males-tau-correlations`, and added the link claim.
3. **Repairing data from within the dataset:** this isn't covered. I restored the blank RR values, recorded it as a deviation, and showed the result with those beats dropped.
4. **Default 10% tolerance on coarsely rounded values:** 0.0231% rounds to the printed 0.02% but fails. I applied the criterion as written; step 3 is out of tolerance anyway.
5. **Severity when two copies of the data disagree:** the table has no case for this. I used "major", the cap for unsettled problems.
6. **Methods that exist only as an R package:** there is no guidance. I ported doremi to Python and listed it as an input. I also ran the authors' R code outside the entry as a check; tau agreed within 0.002 beats/min.

## 4. Runtime and failures

- The notebook takes 50 s, and the whole attempt took about 20 minutes.
- Nothing failed in the entry. While preparing, the CRAN release of doremi crashed on a logging line, so I followed its GitHub version, which differs only there.
- Sandbox placeholder files (`.bashrc`, `.mcp.json`, `scripts` and others) show as untracked in git. The workflow should stage files by name: `entries/mongin-2022/`, `attempts/mongin-2022-01.yaml` and `claims/mongin-2022.yaml`.
