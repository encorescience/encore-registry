## A. Outcomes

I cover all 40 claims in the claims file. N1 is the notebook's main analysis, with rest runs placed by header only. N2 is its variant with a nonlinear step. The claims file asks for nonlinear normalization, and N1 was chosen after both had been seen (cell 14). Where N1 and N2 disagree I say so, and normally give the outcome that does not depend on N1 alone.

| Claim | Outcome | Reason |
|---|---|---|
| fig2a-fifteen-networks | partially_reproduced | ACC and PCC-RSC have the two highest peaks in N1 and N2. Only 9 of 15 labels are found in each. N1 peaks of 13.00, 13.70 and 8.14 are all outside tolerance (cells 17, 20). |
| results-top-three-midline-bilateral | partially_reproduced | In N1 all three are less lateralized and nearer the midline than LAPC under T-a and T-b (cell 22). The required comparison with RAPC cannot be made. |
| results-hippocampus-most-networks | blocked (data_missing) | No region delineations in the archive. |
| results-cingulate-most-cortical | blocked (data_missing) | Same. |
| fig2b-dmln-node-overlap | blocked (data_missing) | Same. |
| figs18-penetrance | not_reproduced | N1 T-a: 8 of 15 networks reached by every bat, with a minimum of 6 of 8 bats. N1 T-b: 12 of 15. N2: 9 with a minimum of 4, or 14. No reading meets both conditions (cell 24). |
| tables1-tsnr | not_reproduced | 46.20 and 46.29 against 139.74 ± 26. Bats keep a similar rank order (rho 0.69) (cell 26). |
| fig3-correlation-counts | not_reproduced | N1: 8 positive and 3 negative, and 0 and 0 after FDR. N2: 19 and 6, then 2 and 0, which would be partial. No count is within tolerance in either (cell 29). |
| fig3-acc-pcc-rsc-connectivity | partially_reproduced | N1 meets the full criterion (Z 0.256, P 0.036). N2 gives Z 0.193, P 0.21, which is only partial. The full result depends on the N1 choice (cell 31). |
| fig3-acc-lapc-connectivity | partially_reproduced | N1: Z 0.258, P 0.0013, fails FDR. N2: Z 0.209, survives FDR, which would be a full reproduction (cell 33). This is the most robust correlation here. |
| fig3-rapc-no-connectivity | blocked (data_missing) | RAPC is not found. The paper says it is lost without Bat 4 (Figure S28), and Bat 4's rest run is absent. |
| fig3-dmln-left-over-right | blocked (data_missing) | The ACC–LAPC half holds. The RAPC half cannot be tested. |
| fig3-strongest-correlations | not_reproduced | N1: Z 0.120 and 0.098, both outside tolerance and not significant, and not the top two (cell 35). |
| fig3-dmln-auditory-networks | partially_reproduced | Testable, not blocked. In N2, BG-Hpc-LAC is found and correlates with PCC-RSC (0.202, P 0.0004) and ACC (0.231, P 0.002), which meets "at least two of four" (cell 63). N1 alone supports one pair with both networks found. |
| fig3-pcc-rsc-lapc | partially_reproduced | N1: Z 0.101, within tolerance, P 0.34. N2: Z 0.280, P 0.027, but outside tolerance (cell 37). |
| fig3-midcc-amy-correlations | not_reproduced | The IC-SC pair has the wrong sign (+0.102), and the LAPC pair has P 0.25 (cell 39). |
| fig3-left-networks-not-interconnected | not_reproduced | PCC-PPC-RAC and LAPC are both found in N1, with Z −0.134 against +0.190 ± 0.17, so full reproduction is excluded. The ordering also fails in N1 and N2, though each needs one forced label (cell 63). |
| fig3-icsc-bghpclac-connectivity | blocked (other) | No version finds both networks. Forced values are about zero (−0.006 and +0.019), which gives no support. |
| fig3-cgcn-mgb-negative | not_reproduced | Testable, not blocked. N2 finds both networks, and their means are positive under reading (a) (+0.236, +0.109) and reading (b) (+0.092, +0.018) (cell 63). |
| figs23a-seed-pcc-rsc | partially_reproduced | Mean Z is 3.59 to 3.96, above 2.83 ± 0.283. Five of 8 bats are specific, and the control mean is below 2.3 (cell 44). |
| figs23b-seed-midcc-amy | partially_reproduced | Mean Z is 2.97 to 3.91, but only 3 or 4 of 8 bats are specific. The networks do correlate in N1 (P 0.017) (cell 46). |
| figs23cd-seed-below-threshold | blocked (other) | No component is labelled Te-OC-IC. Full reproduction is already excluded: PCC-PPC-RAC averages 2.28 against 0.66 ± 0.066 (cell 64). See problem 3. |
| figs23e-seed-overlap | partially_reproduced | Overlap 2+3 is the highest of the four for 0.4 mm ROIs, with means of 3.73 to 3.96, some within tolerance. Only 5 of 8 bats pass (cell 48). |
| figs24-seed-occipital-control | partially_reproduced | Testable. The criterion gives partial when three of five ROIs behave. PCC-RSC (median 9 of 16), overlap 2+3 (9) and PCC-PPC-RAC (5) do; MidCC-Amy (7) does not (cell 50). |
| figs6-s7-s12-lateralized-networks | blocked (data_missing) | No delineations. |
| figs9-s13-homologous-networks | blocked (data_missing) | No delineations, and no RAPC. |
| figs25-auditory-subfields | blocked (data_missing) | No subfield masks. |
| figs26-icsc-pdf | blocked (data_missing) | No subfield masks. |
| figs27-jackknife-eleven-networks | blocked (data_missing) | Eight of the nine runs need Bat 4. In the one available run, Cb-IC-LL, Te-OC-IC, BG-Hpc-LAC and MGB-Dien are not found in N1 (cell 61). |
| figs28-jackknife-unstable-networks | blocked (data_missing) | Same. The one run agrees on all four: RAPC and L-Hpc-MGB absent, IC-SC and PCC-PPC-RAC present (N1). |
| tables3-jackknife-dmln-lapc-robust | blocked (data_missing) | Same. In that run both pairs have P < 0.05 in N1. |
| tables3-acc-lapc-survives-fdr | blocked (data_missing) | Same. In that run the pair fails FDR over 105 pairs in N1 and survives in N2. |
| figs29-jackknife-eight-connections | blocked (data_missing) | Same. |
| fig4c-noise-activation | partially_reproduced | With 16 s of silence first, G-b V-b gives a cluster peaking at (16, −60, 8), P 3.0e-4, reaching both cochlear nucleus ROIs (cell 55). The peak's structure cannot be named. With the start at 0 or 32 s, the claims file's two placements, the direction reverses. |
| fig4d-noise-deactivation | partially_reproduced | With the same timing, G-b V-a gives a lateral cluster (k 3792, P 6.8e-17). Coverage of the three named cortices cannot be shown, and the direction reverses at 0 or 32 s (cell 57). |
| figs30c-deactivation-right-larger | blocked (data_missing) | No delineations. |
| fig4d-networks-overlap-deactivation | blocked (data_missing) | No subfield masks, and no RAPC. |
| figs31-noise-deactivates-auditory-cortex | partially_reproduced | With 16 s of silence first, the circular ROI averages −0.129%, negative in 5 of 6 bats. The left 0.4 mm ROI is negative in 4 of 6 (cell 59). Two of the paper's eight bats have no noise run. |
| figs31-echolocation-activates-auditory-cortex | blocked (data_missing) | No echolocation runs. |
| figs33-epi-noise-below-hearing | blocked (data_missing) | No sound recordings. |

**Archive check.** I queried OpenNeuro for the 1.0.2 file list and README.
- The archive holds eight rest runs (none for Bat 4) and six noise runs (none for Bats 3, 7 and 9).
- It has no events files, echolocation runs, masks, template or sound files.
- ds005229, the accession the paper cites, refuses public access.
- The notebook's missing-data statements are therefore correct. Its blocks for networks that "did not emerge" are a separate matter (problem 2).

## B. Problems

1. **[affects a conclusion] N1 leaves out a required step and was chosen after seeing results (cells 14–16).**
   - The paper and claims file specify nonlinear normalization. N1 has none.
   - Its justification, that this is "the state in which the authors deposited their normalized noise runs", is not shown. Those files are described as "spm - realigned".
   - The notebook's own shifts suggest the bats are not aligned: up to 10.9 scaled mm (about 1.1 mm) front to back for rest runs, and −6.4 to +5.6 for noise runs (cell 15).
   - A rest run matching its own bat's noise run also fits a shared scanner position.
   - The choice changes the results for ACC–PCC-RSC, ACC–LAPC, the correlation counts and which networks are found.

2. **[affects a conclusion] Four claims are called blocked although the notebook's own outputs bear on them (cells 0, 50, 63).**
   - `fig3-dmln-auditory-networks` and `fig3-cgcn-mgb-negative` can be judged in N2.
   - `figs24-seed-occipital-control` already meets its partial criterion.
   - `fig3-left-networks-not-interconnected` already fails for a pair found in N1.
   - BG-Hpc-LAC and MGB-Dien are among the paper's eleven networks that survive without Bat 4. Their absence in N1 is a failed match, not missing data.

3. **[affects a conclusion] Labelling uses only a single peak, and probably mislabels a component (`assign_labels`, `found`, cells 17–18).**
   - Component 11, reported as "L-Hpc-MGB (not found)", is a two-sided arch that resembles Te-OC-IC in Figure S10, not the one-sided L-Hpc-MGB of Figure S11.
   - Its peak, mirrored, is 14.5 scaled mm from the Te-OC-IC position, inside the 15 limit. Only BG was allowed a mirrored peak.
   - Its correlation with PCC-RSC (0.347, P 0.0026) resembles the paper's PCC-RSC–Te-OC-IC value (0.260).
   - Component 12, labelled CG-CN-LL, is also an arch and lacks the ventral extension of Figure S15.
   - This bears on `figs23cd`, `figs24`, `figs27` and `fig3-cgcn-mgb-negative`.

4. **[affects a conclusion] The 15 scaled mm limit is the attempt's own.** It is disclosed, but at 10 the N1 count drops from 9 to 5 (cell 17). In N2, IC-SC misses at 17.1.

5. **[affects a conclusion] The direction of the noise response rests on a timing chosen after the fact (cells 51–53).**
   - The 16 s start is not one of the claims file's two placements. It was tested after those had reversed the paper's result, which the notebook discloses.
   - The evidence is real but modest: 9.9 log units over a start at 0, with Bat 4 giving most of the midbrain gain.
   - In my simulations with a midbrain-like signal, `timing_fit` picked the right start in 84 to 90% of cases.

6. **[affects a conclusion] Cluster P values at height T = 1 are not valid (`cluster_table`, V-b, cells 55, 57).**
   - On smooth pure noise, I found a "significant" cluster in 59% of runs at df 200 and 63% at df 5.
   - At p < 0.001, the rates were about 3% at df 200 and 13% at df 5.
   - P of 3e-4 or lower at T = 1 was rare in noise (about 0.1%), so the G-b V-b result is not simply noise. The G-a V-b value of 3.0e-3 is weak.
   - V-b is a reading the claims file allows, but the notebook gives no warning.

7. **[affects a conclusion] The seed claims were run in N1 only (cells 40–50).** ACC–MidCC-Amy correlates in N1 (P 0.017) but not in N2 (P 0.29, MidCC-Amy not found there), so `figs23b` may depend on normalization.

8. **[does not affect a conclusion] ROI size is ambiguous (cells 42–48).** Both 0.4 mm and 4 mm of tissue were run. With 4 mm, overlap 2+3 is no longer the highest, but its mean stays above 2.3, so the outcome is still partial.

9. **[does not affect a conclusion] The auditory ROIs in cell 59 are partly the author's own.** The claims file gives the subfields or a sphere at the contrast peak inside auditory cortex. The notebook uses the BG-Hpc-LAC peak and a hand-drawn lateral box. The peak at (52, −6, 14) is not shown to lie in auditory cortex.

10. **[does not affect a conclusion] The noise runs may be smoothed twice (`first_level`).** The paper smooths during normalization. The notebook calls these runs normalized, then smooths them again without checking.

11. **[does not affect a conclusion] Detrending is applied to component time courses, not voxels (`fnc`).** The paper describes voxelwise detrending. The difference is not stated as an assumption.

12. **[does not affect a conclusion] The tSNR gap is not explained (cell 26).** Values are about a third of the paper's. Smoothing raises the mean only to 77.

**Helper checks.** On synthetic data, `bh`, `detrend3`, `group_ica`, `fnc` and `seed_z` gave correct results. I found no hard-coded results. Paper values appear only as comparisons and label positions. No claim involves training and test data.

**Claims file.** I found no misreading that changes an outcome. For `figs31`, "at least seven of eight bats" has no stated equivalent for six bats.

## C. What I could not check

- **Whether the noise runs are normalized to the template.** Full headers (`sform`, `qform`) for rest and noise runs, and an overlay of the noise-run means, would show it.
- **Whether component 11 or 12 is Te-OC-IC.** Spatial maps of all components beside Figures S1–S15, and a table of every component's distance to every label with mirrored peaks, would help. So would seed results for component 11.
- **Seed results under N2.** Rerunning cells 44–50 on the N2 series would show whether they hold.
- **Whether (16, −60, 8) is inferior colliculus, and which cortices the deactivation covers.** This needs the authors' delineations. Cluster overlays on a T2 image would help in part.
- **The hand-read peak positions.** I compared most of the supplement's network figures by eye, but did not remeasure coordinates. The scaling used should be shown.
- **Realignment, SyN registration and the first-level fit on real data.** I read this code but did not run it, as instructed.
- **FDR over the 55 pairs of the 11 stable networks in the run without Bat 4.** The notebook does not print it.
