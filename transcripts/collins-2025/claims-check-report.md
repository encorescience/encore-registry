**Result:** `claims/collins-2025.yaml: 34 claims, 34 quotes, 105 statistical values, 0 problems`. The file is **ready** for an attempt (`ready: true`).

I checked every claim against the full text and supplement. Statements, sources, printed values and tolerances match the paper, each main finding has a claim, and none comes from elsewhere. I also recomputed p-values from the printed F and t statistics, and ANOVAs from the printed means and SEMs.

**Changes, by claim**
- **`table1-vdrn-cfos-increase`**: the criterion now says the printed Tukey p-values (0.0382, 0.0017) cannot both be pooled treatment comparisons. With F(2,31) = 3.672, no pair can go below 0.028. The outcome rule is unchanged.
- **`table1-mrn-cfos-reduced-by-continued-paroxetine`**: comparisons within day 2 are now a second allowed reading. They give about 0.046 and 0.013, close to the printed 0.0458 and 0.0126. The pooled reading gives 0.025 and 0.019.
- **`fig2a-vglut3-tph2-mostly-ventral-drn`**: I removed a second way to reproduce the claim (a higher proportion in ventral DRN), because the paper says "majority". That proportion is now only reported.
- **`fig4-vdg-increase-day2`**: noted that the Fig. 4 legend defines only `** p<0.01`, so the printed 0.0477 is not a marked comparison.
- **`fig1c-cfos-in-tph2-and-non-tph2-neurons`**: added the missing "not reproduced" outcome.
- **Header**: the list of slips now points to the vDRN and MRN Tukey values.

**Still open**
- **vDRN c-Fos:** no reading tried gives the printed Tukey values. Data matching Table 1 would probably give "partially reproduced".
- **Rebuilt F values:** they are mostly 15 to 35% above the printed ones for vDRN TPH2, Table 2 and Supplementary Table 3, with no explanation in the paper. For vDRN TPH2, the rebuilt p is about 0.02 against the printed 0.0556, so that claim of absence is close to the threshold.
- **Main figures:** they were not supplied, so the marked comparisons and the family of the day-specific post-hoc tests could not be read.
- **PLC p = 0.0445:** its label contradicts its own sentence.
- **Day 5 DRN claim:** the sentence before the quoted one is garbled in the paper, so the comparison group stays open.
- **Outlier threshold and sums of squares:** the paper gives neither. The file uses Q = 1% and type III, attributed to GraphPad, which I did not check against its documentation.

I committed and pushed nothing.
