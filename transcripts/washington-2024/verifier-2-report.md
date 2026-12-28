## Main finding: the text does not describe the run in this notebook

**The conclusions, Summary, README and attempt record describe a different execution from the one whose outputs are printed here.**
- Where I compared them, the N1 and N2 values in the text match the printed ones. Examples are ACC–PCC-RSC in N1 (0.258 and 0.256) and ACC–BG-Hpc-LAC in N2 (0.188 and 0.231).
- Nearly every N3 network value differs, so the difference arises in N3. The likely source is the template, anchoring or coregistration step. I cannot tell whether the cause is the machine or a code change.
- The effect is large. MidCC-Amy, Te-OC-IC and BG-Hpc-LAC are now found. PCC-PPC-RAC, SC-CG-Hpc and MGB-Dien are now lost.
- Seeds are no longer stable either. They find 9, 9, 7, 9 and 6 labels (cell 21), and the worst component match between seeds is 0.64 (cell 19).

## 1. Outcomes

All 40 claims in the claims file have an outcome in the record. The record has 2 reproduced, 12 partially reproduced, 6 not reproduced and 20 blocked.

**I disagree with five outcomes.** On the printed outputs the tally would be 1 reproduced, 10 partial, 6 not reproduced and 23 blocked.

| Claim | Stated | Outputs support | Reason |
|---|---|---|---|
| fig3-pcc-rsc-lapc | reproduced | **not_reproduced** | Z −0.0097, P 0.91, outside tolerance (cell 53). Cell 39 prints "not reproduced". No seed has P < 0.05. |
| fig3-correlation-counts | partial | **not_reproduced** | 21 positive and 10 negative, then 1 and 1 after FDR (cell 41). Positives do not outnumber negatives after FDR. No count is within tolerance. |
| fig3-dmln-auditory-networks | partial | **blocked (other)** | The two pairs that can be read are not significant: PCC-RSC–BG-Hpc-LAC P 0.093 and ACC–BG-Hpc-LAC P 0.17 (cell 90). With the variants added, cell 39 still allows "not reproduced / partial". The rule in cell 38 then blocks it. |
| fig3-left-networks-not-interconnected | not_reproduced | **blocked (other)** | PCC-PPC-RAC is not found. Cell 39 leaves "not reproduced / partial". BG-Hpc-LAC–LAPC is now −0.161, so the ordering could hold. |
| fig3-cgcn-mgb-negative | not_reproduced | **blocked (other)** | Neither network is found in N3. Cell 39 leaves "not reproduced / partial", because N1 has a negative MGB-Dien mean. Full reproduction is excluded. |

**I agree with these outcomes, but the stated basis is wrong or incomplete.**

| Claim | Outcome | What the outputs show |
|---|---|---|
| fig2a-fifteen-networks | partial | The peaks are 14.92, 13.36 and 11.21, all outside tolerance (cell 26). |
| results-top-three-midline-bilateral | partial | All three networks are found and pass against LAPC at both thresholds. ACC passes at T-b only narrowly, 0.38 against 0.38 as printed (cell 29). RAPC is untested. |
| figs18-penetrance | not_reproduced | T-a gives 9 of 15 with a minimum of 6 of 8 bats. T-b gives 12 of 15 (cell 32). This rests on reading "seven of nine" as a proportion. Read as "at most two bats missing", T-a would pass. |
| fig3-acc-pcc-rsc-connectivity | reproduced | Z 0.178, P 0.0046 meets the criterion (cell 44). It is fragile: seeds reach Z 0.064 and P 0.20, and N3 without detrending is "not reproduced". This replaces my round-1 disagreement. |
| fig3-acc-lapc-connectivity | partial | Z 0.265, P 0.0061, fails FDR (cell 47). Seeds reach P 0.36. |
| fig3-strongest-correlations | not_reproduced | Neither pair can be read in N3. The outcome comes from the variants (cell 39). |
| fig3-midcc-amy-correlations | not_reproduced | N3 decides this alone: the LAPC pair has Z 0.053, P 0.54 (cell 56). |
| figs23a-seed-pcc-rsc | partial | Average Z is 3.95, with 6 of 8 bats specific (cell 62). |
| figs23b-seed-midcc-amy | partial | N3 decides this alone: 3.61 (S-a) and 3.70 (S-b), 4 of 8 specific, network P 0.062 (cell 65). |
| figs23cd-seed-below-threshold | blocked | The reason is reversed. Te-OC-IC is found (average 1.60, 5 of 8 bats below 2.3). PCC-PPC-RAC is the missing network (cell 91). |
| figs23e-seed-overlap | partial | N3 finds both networks. Overlap 2+3 averages 3.80 to 4.15 in 6 or 7 of 8 bats (cell 68). The other three overlaps need PCC-PPC-RAC. The printed counts are bats at Z ≥ 2.3, not bats specific against the cochlear nucleus. |
| figs24-seed-occipital-control | partial | N3 alone has four of five ROIs agreeing (cell 72). |
| fig4c and fig4d (noise) | partial | The clusters hold, if the 16 s start is accepted. |
| figs31-noise-deactivates-auditory-cortex | partial | The mean is −0.126%, negative in 5 of 6 bats (cell 85). If "seven of eight" is read as "all but one", 5 of 6 would pass, so this now depends on a reading. |

**I agree without reservation on** tables1-tsnr and the other 19 blocked claims. The notes for some of those are stale (section 2).

**Assumptions.**
- Every outcome marked `assumed: true` states its assumptions.
- The rebuilt template, the 0.4 mm ROIs and the 16 s start are reasonable and disclosed.
- The 1.5 mm label rule is much less safe than stated. At 1.0 mm only **1** label is found, not 7 (cell 21).
- The assumption that missing networks come from variants is attached to claims that no longer need it: fig3-midcc-amy, figs23b, figs23e and figs24.

**Claims file.** I found no misreading of the paper that changes an outcome. It gives no equivalents for eight or six bats, which matters for figs18 and figs31.

## 2. Sentences the outputs do not support

**Result conclusions**

| Cell | Quoted text | Printed output |
|---|---|---|
| 27 | "in reversed order (12.71 and 15.56). ACC is within tolerance" | 13.36 and 14.92; ACC is outside 11.7 ± 1.17 (26) |
| 27 | "MidCC-Amy is not one of them"; "The single posterior midline component…"; "(r 0.69 and 0.52)" | MidCC-Amy is found as a separate component. PCC-RSC has r 0.57 and −0.11 with the two N1 components (21, 22) |
| 27 | "7 to 10 of 15" | 7 to 11 (21) |
| 30 | "LAPC (1.8 mm)"; "0.36 and 0.32 against 0.75"; "ACC is not (0.40 against 0.30)"; "MidCC-Amy and RAPC were not found" | 3.0 mm; 0.34 and 0.33 against 1.00; ACC passes; MidCC-Amy is found (29) |
| 33 | "10 components (threshold 2) or 11 (threshold 1)"; "only 3 of 8 bats"; "All nine labelled networks are reached by at least 7 of 8, so the failure lies in components that match no network" | 9 or 12; minimum 6; LAPC itself is at 6 (32) |
| 42 | "26 positive and 4 negative … 1 and 0"; "outnumber negative ones at both levels"; "8 have both networks here, and four…"; "from 8 to 26" | 21 and 10, 1 and 1; false after FDR; 5 have both, and one is significant; 8 to 29 (41) |
| 45 | "Z 0.351 and P 0.030"; "may blend"; "two variants do not find PCC-RSC-IC-Hpc"; "Z is 0.049"; "about half of the runs" | 0.178 and 0.0046; two components; one variant (N2); 0.178; 3 of 8 (44, 88) |
| 48 | "Z 0.248 and P 0.0043"; "survives FDR in three of the variants" | 0.265 and 0.0061; two variants (47) |
| 51 | "ACC with PCC-PPC-RAC is positive and significant (Z 0.171, P 0.0053)… which decides the claim" | PCC-PPC-RAC is not found; the forced value is 0.058, P 0.46 (50) |
| 54 | "**Result: reproduced.** Z 0.139 and P 0.0405"; "met in the main analysis and nowhere else" | −0.0097, P 0.91; met nowhere (53) |
| 57 | "MidCC-Amy was not found in the main analysis"; "not significant in any of them (P 0.053 to 0.25)" | It is found; N3 without detrending has P 0.0206 (56) |
| 63 | "5 of 8 bats pass"; "3.90"; "1.21 … 0.28" | 6 of 8; 3.95; 1.17 and 0.33 (62) |
| 66 | "MidCC-Amy was not found in the main analysis"; "3.90"; "peaks where the main analysis has PCC-RSC-IC-Hpc" | It is found; 3.80; (2, −36, 40) against (2, −38, 38), next to it but not the same place, and MidCC-Amy itself is at (2, −34, 42) (65, 22) |
| 70 | "The main analysis has no MidCC-Amy" | It is found (68) |
| 73 | "PCC-PPC-RAC for none"; "needs a network the main analysis did not find"; "Te-OC-IC was found nowhere" | PCC-PPC-RAC is not found; MidCC-Amy and Te-OC-IC are found, and both agree with the paper (72) |
| 80 | "P 2.1e-5"; "7.1 … P 1.8e-4"; "P 6.6e-4" | 1.9e-5; 7.2, 1.5e-4; 7.0e-4. A third cluster at (−12, −2, 56), k 614, P 4.1e-5, is not mentioned (78) |
| 83 | "T 6.9 at (54, 0, 14), P 3.8e-16"; "12%" | 7.0 at (52, 0, 12), 2.4e-16; 13% (82) |
| 86 | "-0.148%), in 4 of 6 bats"; "-0.025%, 3 of 6 bats"; "4 of 6 is short of it under any reading" | −0.126%, 5 of 6; −0.028%, 4 of 6; the last sentence no longer applies (85) |
| 89 | "PCC-RSC-IC-Hpc with PCC-PPC-RAC … (Z 0.249, P 0.0029)" | Not found; forced value −0.041, P 0.16 (90) |
| 89 | "PCC-PPC-RAC with LAPC is negative (Z -0.153, P 0.040)" | Not found; forced value **+0.147** (90) |
| 89 | "MGB-Dien has a positive mean under both readings (0.144 and 0.051)" | Not found; forced means are negative (−0.171 and −0.036) (90) |
| 89 | "none finds Te-OC-IC"; "PCC-PPC-RAC averages 1.56" | Te-OC-IC is found; the forced value is −1.41 (91) |

**Method text**
- Cell 38: "It would block `fig3-left-networks-not-interconnected` and `fig3-cgcn-mgb-negative`, and would change no other outcome." The adopted reading now blocks both of them, and fig3-dmln-auditory-networks too.
- Cell 12: the noise runs "are in the authors' template space". Cell 14 says no normalization can be seen in them.
- Cell 18 does not mention that Bat 9's coregistration spread is NaN (cell 17), or that the nonlinear step did not improve sub-14 (0.802 to 0.796, cell 16).

**Summary (cell 92) and README**
- Table rows with stale values or reasons:
  - fig2a's 9 labels is still correct, but it is a different nine.
  - The rows for results-top-three, figs18, the counts, ACC–PCC-RSC, ACC–LAPC, strongest correlations, dmln-auditory, PCC-RSC–LAPC, midcc-amy, left networks, cgcn-mgb, figs23a, figs23b, figs23cd, figs23e, figs24 and figs31 are wrong.
- "2 are reproduced, 12 are partially reproduced, 6 are not reproduced" does not follow from these outputs.
- Summary: "the variants 7 to 10" should be 7 to 11.
- Summary and README: the "two reproduced claims" resting on a component that "may blend" two networks is no longer supported.
- Summary: "For seven claims a network … is taken from the variants", and the matching README sentence, is no longer true. The claims that still lack a network are strongest correlations, dmln-auditory, left networks, cgcn-mgb, icsc-bghpclac and figs23cd, plus the RAPC claims.
- README: "about 24 minutes" against 1085 s, or 18 minutes, printed.

**Attempt record notes**
- The notes repeat the errors above. The `measured` values are stale for figs18, the counts, ACC–PCC-RSC, ACC–LAPC, PCC-RSC–LAPC and figs23a.
- Further unsupported statements:
  - fig2a: "All five seeds give the same labels", and the label limits of 1.0 and 2.0 mm giving "7 and 9" (they give 1 and 9). The second also appears in the shared deviations.
  - Counts: "Four seeds give the same counts" (three do).
  - "Five seeds agree" for ACC–PCC-RSC and ACC–LAPC.
  - PCC-RSC–LAPC: "Five seeds give P 0.0399 to 0.0405".
  - RAPC: "peaks 8.6 mm" away (6.2 mm).
  - figs27: "seven of them among the paper's eleven" and the four networks named as missing. Eight are found; SC-CG-Hpc, MGB-Dien and CG-CN-LL are missing. PCC-RSC is not found in all eight stand-in runs.
  - figs28: "PCC-PPC-RAC present" (absent).
  - tables3-acc-lapc: survives FDR over 55 pairs (cell 88 prints "none").
  - tables3-jackknife: 0.351 and 0.248 (0.178 and 0.265).
  - figs30c: 3485 and 2768 voxels (3555 and 2781).
  - fig3-icsc-bghpclac: "Neither IC-SC nor BG-Hpc-LAC" (BG-Hpc-LAC is found).
- The tSNR notes are correct.

**My round-1 reasons.** All 40 are recorded in my own words with the right outcomes. The problem titles added after them are also mine. Many of the author's *responses* are stale, for example that MidCC-Amy is "no longer found", that no N3 component meets the Te-OC-IC rule, and that ACC–LAPC survives FDR over 55 pairs.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. Normalization omitted | Method resolved: N3 follows the paper's route. Its results are not stable between executions. |
| 2. Claims wrongly blocked | Resolved in method by a stated rule. Applied to these outputs, the rule blocks three of the four again. figs24 stays testable. |
| 3. Labelling and Te-OC-IC | Resolved. Mirrored peaks are allowed, distances are shown, and Te-OC-IC is found at 1.0 mm. |
| 4. Distance limit | Shown, but the reported sensitivity is wrong. **Open.** |
| 5. Timing chosen after the fact | Disclosed. It remains an assumption the three noise claims rest on. |
| 6. Cluster P at T = 1 | Resolved (cell 79). The 21% false-positive rate for G-a at V-a is printed but not mentioned. |
| 7. Seeds in N1 only | Resolved. |
| 8. ROI size | Resolved by disclosure. |
| 9. Auditory ROI | Resolved by disclosure. |
| 10. Double smoothing | Resolved (cell 13). |
| 11. Voxelwise detrending | Resolved. |
| 12. tSNR gap | Disclosed and still unexplained. |

**What remains that bears on a conclusion**
1. Text, record and outputs must come from one execution. Every N3 number and the five outcomes above need correcting.
2. N3 must be shown to repeat. Saving the template and transforms, or repeating the registration and reporting the spread, would do it. Until then every N3 network outcome depends on the run.
3. Seed instability must be reported per seed, including which seeds lose which networks.
4. The 1.0 mm result (1 label) must be stated.
5. The equivalents of "seven of nine" and "seven of eight" need stating for figs18 and figs31.

## 4. Critical findings

No finding is rated `critical`. There are six `major` and one `minor` data findings; the rest concern the paper and carry no severity.
