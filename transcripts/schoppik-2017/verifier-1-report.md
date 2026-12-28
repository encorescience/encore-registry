# Verifier report, round 1: Schoppik et al. 2017

The claims file has 32 claims. The notebook tests 24 and blocks 8.

- **Tested (24):** I judge 23 reproduced and 1 not reproduced.
- **Blocked (8):** I agree with all 8, but text-sparse-fish-niv-collaterals could be partly tested.
- **Weakest reproduced claims:** fig8c-output-saturates-with-inputs, fig7d-mlf-predicts-response, text-no-vertical-component and text-basal-activity-keeps-advantage.

## A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| fig1-labeled-population | blocked (metadata_insufficient) | Stacks of the line exist (cell 11), but they have one channel and no facial-nucleus border in the Kaede-only fish. No count is deposited. |
| fig1-axons-reach-niii-and-niv | blocked (data_missing) | The two-colour KillerRed/isl1 stacks are absent. Midline crossing and the ascending bundle are visible in cell 11; branch endings on motoneurons are not testable. |
| fig2-majority-project-to-niv | reproduced | Cell 20: 27 cells, 23 with and 4 without a nIV collateral. This re-reads the authors' own class column. |
| text-ascending-only | not_reproduced (low confidence) | Cell 22 finds 0 cells with a caudal run over 50 µm, against 2 expected. The two cells over 30 µm (10, 18) are not consistent across ages. |
| fig3-niv-collateral-stable | reproduced | Cell 27: cells 10, 18 and 19 keep their class at 5 and 11 dpf. Cells 18 and 19 are the with/without pair. |
| text-electroporated-niv | blocked (data_missing) | Cell 10 finds no matching file or table entry. |
| fig4-presynaptic-puncta | blocked (data_missing) | Same search; no synaptophysin or retrograde-fill files. |
| fig5b-vestibular-ablation-gain | reproduced | Main reading 96.5 ± 1.4%, within 94.5 ± 3.5. p = 1.2e-4 overall and for each direction (cell 31). |
| text-postlesion-up-down-equal | reproduced | 0.0142 and 0.0133, both within tolerance; rank sum p = 0.80 (cell 33). |
| fig5c-facial-lesion-gain | reproduced (weak) | p = 0.44 with 6 fish (cell 35). One fish changes by −265%, and power is very low. |
| fig5c-facial-lesion-range | reproduced (weak) | p = 0.69 with 6 fish (cell 37). Same power limit. |
| fig5d-nitroreductase-ablation | reproduced | 0.082 against 0.481, p = 0.008; p < 0.05 in all 16 readings (cell 39). |
| fig5d-killerred-ablation | reproduced | 0.047 against 0.295, p = 0.008; it holds with shared siblings too (cell 41). |
| text-saccades-spared | blocked (data_missing) | Only scattered notes; no video of a fish with a vestibular laser lesion (cell 10). |
| fig7a-activation-eyes-down | reproduced | All 8 fish with at least 25 trials at 100 ms have a positive peak (cell 47). Fish 15 (24 trials) agrees; fish 14 has no 100 ms data. Depends on the sign (B1). |
| fig7a-scales-with-duration | reproduced | Spearman p = 0.037 (peak) and rho = 1.0 (peak_trials). The fastest fish reaches 44.6 deg/s against 45 (cell 49). |
| fig7a-controls-no-response | reproduced | 0 of 3 fish respond at 100 ms, and 0 of 11 fish-duration pairs overall (cell 51). |
| fig7b-ablation-abolishes | reproduced | (1) p = 0.002, a 95% decrease; (2) p = 1.0 (cell 53). |
| text-no-vertical-component | reproduced (very weak) | All four vertical measures have p ≥ 0.31 with n = 6 (cell 55). See B5. |
| fig7c-panneuronal-eyes-down | reproduced | 6 of 6 fish positive; the fish with the lobe (−2.59 deg) still peaks at +4.05 (cell 57). Depends on B1. |
| text-panneuronal-smaller | reproduced | 1.33 against 4.46 deg, p = 0.0017. Reading (b) is also lower, p = 0.14 to 0.18 (cell 59). |
| text-sparse-fish-niv-collaterals | blocked (metadata_insufficient) | The counts 27 and 12 match, but only with the code's type changes (cells 62, 71). Collateral status is recorded for fish 126 only. See B6. |
| fig7d-sparse-activation | reproduced | Signed rank: 9 of 12 downward, tolerance 10 ± 1. Size 0.095 (peak) or 0.082 (d), inside 0.23 ± 0.16 (cell 64). |
| fig7d-mlf-predicts-response | reproduced (marginal) | Measure d gives rho = 0.406, p = 0.036; the lower limit is 0.405. The peak reading gives rho = 0.11 (cell 66). |
| fig8c-output-independent-of-population | reproduced | Largest range over sizes 26.8, below the smallest range over inputs, 73.5. Holds in all readings (cell 78). |
| fig8c-output-saturates-with-inputs | reproduced (low confidence) | The main reading meets the letter of the rule: rho = 0.495, p = 0.006, 82.0 > −13.9 (cell 80). Readings disagree; see B2. |
| fig8b-small-population-temporal-structure | reproduced | 29 of 29 input numbers in the main reading, at both bin widths (cell 82). Some other readings are partial. |
| fig8d-larger-population-encodes-better | reproduced | All 36 reading rows pass; R² is 0.153 for 30 neurons and 0.523 for 180 (cell 84). |
| text-basal-activity-keeps-advantage | reproduced (fragile) | Main reading, step window, 1 ms: 0.380 falls to 0.371 and the ordering holds (cell 86). See B7. |
| fig9-early-laser-ablation-swim-bladder | blocked (data_missing) | No counts or images at 144 hpf. |
| text-early-nitroreductase-swim-bladder | blocked (data_missing) | Same. |
| text-late-ablation-swim-bladder-normal | reproduced | I see a bladder in all 17 laser-lesioned, 5 nfsb and 5 KillerRed fish in the cell 43 images. |

Outcomes for the model claims rest on the claims file's preferred combination, tau 1.5 ms with the larger threshold. They should be marked as resting on an assumption.

## B. Problems

1. **[affects a conclusion] The eyes-down sign is assumed and never checked (cells 44, 47, 57, 64).**
   - Cell 7 shows that nose-down tilts give *positive* eye displacement in 17 of 17 fish. A compensatory response to nose-down should be eyes-up.
   - Unless `posSteps` and the light traces (`rawdata`, `resp`) use opposite signs, a positive light response would be eyes-up.
   - The notebook does not mention this conflict. It bears on fig7a-activation, fig7c, fig7d-sparse and the direction in fig7b.
   - The Figure 7A legend supports "positive is eyes-down" for the plot, not for the stored arrays.

2. **[affects a conclusion] The model threshold is not the one the claims file states (`simulate`).**
   - The claims file asks for the 95th percentile of the summed input. The helper uses the population-mean trace times the number of inputs, as in `modelpSam2.m`. This gives a lower threshold.
   - The docstring discloses this, but the literal reading was not run.
   - I ran it with the helper's functions, the cosine profile, 2 spikes/degree, 20 runs per cell and three seeds. Output rises to about 49 by 10 inputs, then stays flat.
   - Spearman rho is 0.31 to 0.32 with p = 0.09 to 0.11, so fig8c-output-saturates **fails its rule**, although the curve looks more asymptotic than the notebook's.
   - At 1 spike/degree it passes (rho = 0.97).
   - fig8c-output-independent still passes. fig8d also passed in an 8-run check.

3. **[affects a conclusion] The main-reading curve in fig8c-output-saturates is not asymptotic (cell 80).** Output peaks at 14 inputs (86.1) and falls to 69.6 at 30. The rule passes because a decline counts as a "slower rise". The notebook's other readings range from "not" (tau 1.5 s, larger) to "partially" (tau 1.5 ms, smaller).

4. **[affects a conclusion] fig7d-mlf rests on a substitution and a narrow margin (`mlf_ratio`, cells 65, 66).**
   - The Methods use an image that *sums* slices. The notebook uses the deposited maximum projections, as the README calls them, and does not say this is a departure.
   - With the table's types and the full-width gap, d gives rho = 0.22, p = 0.26.
   - `peak_200ms` (rho = 0.458) is not a size reading in the claims file and should not support the verdict.

5. **[affects a conclusion] text-no-vertical-component has little power and uses other fish (cell 55, `eye_track`).**
   - None of the six videos is from the ten Figure 7A fish. Genotypes and flash durations are not printed.
   - Six fish can reach p < 0.05 only if all move the same way.
   - The two trackers disagree in sign for the strongest responder, fish 108 (box −2.6 µm, iris +8.4 µm).
   - `eye_track` was not validated on a known displacement.

6. **[affects a conclusion] text-sparse-fish-niv-collaterals was blocked without examining the images (cells 71, 72).** The README says the analysis MIPs "were used to make the calls as to where they projected". Cell 61 already loads a MIP for every fish in the table. They were neither shown nor assessed.

7. **[affects a conclusion] text-basal-activity depends on the window and bin.** In the main model with presynaptic basal activity, R² falls only for the step window at 1 ms. It rises in the other three combinations, which are "partially".

8. **[affects a conclusion] text-ascending-only uses the author's own geometry and thresholds (cell 22).**
   - The 30, 50 and 75 µm limits and the 8 and 40 µm bands have no source.
   - The method was not tested on a trace with a known descending branch.
   - The 34 `.traces` files are parsed by the helper but never used. They could show untransferred branches.

9. **[does not affect a conclusion] The longest-flash reading of fig7d-sparse was not run.** The claims file asks for it. Cell 64 only prints that fish 51, 52, 56 and 57 have a 250 ms flash.

10. **[does not affect a conclusion] Trial-start alignment is unproven for four of the twelve sparse fish (115, 117, 124, 126).** Cell 18 says their group's responses are too small to show it. Light also starts about 0.06 s into the "after" window, and the `shift` argument is never used. This dilutes d slightly, which matters for the 0.406 against 0.405 margin in fig7d-mlf.

11. **[does not affect a conclusion] The facial group has 6 fish, not 5, and most have small ranges.** Cell 37 shows five of six with a pre-lesion range under 10 degrees, the paper's exclusion limit for lesioned fish. The notebook does not comment on this.

12. **[does not affect a conclusion] `step_gains` ignores direction.** It takes the absolute eye position. In my synthetic test, an eye moving the wrong way got the same gain (0.306) as a correct one, and pure noise gave a positive gain. This inflates post-lesion gains, so it works against fig5b.

13. **[does not affect a conclusion] The 25-trial rule is not met in fig7b.** Only 1 of 10 fish before and 0 of 10 after have 25 accepted trials. Cell 53 prints this without discussing it.

14. **[does not affect a conclusion] The fig7a Spearman p = 0.037 is a t approximation on 5 points.** The exact value is 0.083 for `peak`. `peak_trials` passes exactly (0.017). The 45 deg/s match is one fish, not the median (18.2).

15. **[does not affect a conclusion] The geometric check in cell 20 does not separate the two classes.** Cells without a collateral also pass within 0.6 to 11.1 µm of a nIV soma. The notebook does not say so, and fig2 rests on the authors' labels alone.

16. **[does not affect a conclusion] The bladder contrast ratio has no uninflated control (cell 43).** The verdict rests on looking at the images, taken shortly before the post-ablation recordings.

17. **[does not affect a conclusion] One KillerRed sibling (recording 29) has no note of light exposure.** Cell 8 does say "nine of the ten".

I found no misreading of the paper in the claims file that changes an outcome.

## C. What I could not check

- **Archive contents.** Zenodo's API lists only the four archives, `Code.zip` and the README; sizes and MD5s match the helper. I relied on cell 10 for what is absent inside. A full folder listing would help.
- **Eye-angle sign.** Needed: raw torsion for one fish with both tilt and light recordings, or video frames beside the trace, plus the deposited code lines that set the sign.
- **Deposited code.** Fish lists, the absolute-value step, the threshold and the MLF box layout are attributed to it, but only a few lines are printed. Printing the cited lines would settle this.
- **Threshold with the recorded profile.** I had no `ratefn.mat`, so B2 uses the cosine profile. Needed: the grid with the percentile taken over each neuron's summed input.
- **MLF brightness from summed slices.** Needed: sum projections from raw stacks, if deposited for these fish.
- **Collaterals in the 12 sparse fish.** Needed: their MIPs displayed.
- **Descending axons.** Needed: plots of all 27 traces and the paths in the `.traces` files.
- **Vertical movement.** Needed: genotype and flash duration per video, and a synthetic-shift test of `eye_track`.
