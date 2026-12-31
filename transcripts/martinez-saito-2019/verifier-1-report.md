**Tally:** the claims file has 32 claims. My outcomes are 19 reproduced, 5 partially reproduced, 7 not reproduced and 1 blocked. "bm" is `behaviour_and_models.ipynb` and "im" is `imaging.ipynb`; the numbers are cell indices.

## A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| transaction-rates | reproduced | S1 and S2 are within tolerance on all four rates, in the order SC > NC > BC (S2: 72.00, 91.72, 76.72, 47.50%; bm 17). |
| first-bids-differ | reproduced | S2 (a) means are 4.94, 5.13 and 6.40, F(2,83) = 9.15, p = 0.0003 (bm 19). All four readings pass. |
| reaction-times-similar | not_reproduced | The criterion defines RT as the CHOICE stage, which gives 3.8, 3.8 and 4.5 s (bm 21). The authors' `rt` column gives 11.20, 11.11 and 11.79 s, matching the paper, but it runs from the lottery screen. See B1. |
| fig1b-sc-bids-decrease | reproduced | S2 by block: −0.0259, p = 4e-5, within ±0.0027 (bm 23). |
| fig1b-bc-bids-increase | reproduced | S2 by block: 0.0853, p ≈ 1e-40, larger in size than the SC slope (bm 23). |
| fig1b-nc-bids-trend | reproduced | S2 by block: −0.0113, p = 0.02, within ±0.0045 (bm 23). |
| fig1c-adjustment-skew | reproduced | S2 skewness is −0.46/+0.24 under (a) and −0.48/+0.23 under (b), and the counts agree (bm 26). In S1 (a) the skew after acceptance is only −0.07. |
| fig1c-adjustment-market-invariant | reproduced | The count pattern holds in all three markets under every reading (bm 28). Skewness after rejection in BC is slightly negative, which does not decide. |
| fig3b-mdi-profit | reproduced | S2: r = 0.524, p = 0.0035, inside the interval (bm 30). |
| table1-dl-beats-rl | reproduced | In S2 all six BICs match within about 0.2 and the order holds (bm 32). With DL densities × 0.1, naive DL (212.7) is worse than all three RL models (bm 33). |
| table1-best-model | reproduced | S2 with M1 has the lowest BIC and all five parameters within tolerance for all five seeds (bm 35). S1 and M2 fail on parameters. |
| dl-compliance-rate | not_reproduced | No reading gets the after-acceptance rate into 71.76–87.70%. The best is 71.71% (S1, reading (a), trial before only), so both conditional rates never pass together (bm 37). See B2. |
| fig3c-compliance-profit | reproduced | S2 reading (a): r = 0.38–0.40, p = 0.03–0.04, inside the interval (bm 39). S1 gives p = 0.065–0.076 for reading (a), and no compliance reading matches the rates first. |
| fig2b-dl-learns-faster | partially_reproduced | The DL bid rises in BC, BC ends highest, and DL's change exceeds RL's. DL profit is below RL's (2.958 against 3.095) for every seed and both subject sets (bm 41), and in 0 of 29 sessions does DL earn more (bm 43). |
| dl-simulation-resembles-human-bids | reproduced (fragile) | Only S1 with the drawn bid gives the pattern, in 4 of 5 seeds including the first (BC 0.0618, SC −0.0608; bm 45). RL never shows it. The S2 readings all fail. SC falls about as fast as BC rises, so "nearly flat" is weakly supported. The committed-script variant shows the pattern clearly. |
| prerecorded-buyers-indistinguishable | blocked (methods_underspecified) | The paper names no measure or test. The data exist, so this is not data_missing. See the archive check below. |
| lottery-no-market-difference | not_reproduced | BC − SC gives an 18-voxel cluster (T = 4.01) with 7 voxels in left MFG. It recurs without unwarping and under M2 (im 34). The evidence is weak: about 4 events per market and six uncorrected contrasts. |
| fig4a-bc-vs-nc-ppc | not_reproduced | There are no supra-threshold SPL voxels in any variant. T at the paper's peaks is 0.06 and 0.05 (im 26). |
| fig4a-sc-vs-nc-ppc | reproduced | A 7-voxel cluster (T = 4.23) at (−30, −45, 48) has 5 voxels in left SPL, under T2 only (im 28). Under P2 it also passes T1. |
| fig4a-ppc-not-value | reproduced (letter of the criterion) | The one parietal region found without PBV, SC − NC left SPL (2 voxels), survives under (a) with 5 and (b) with 2 (im 30). The BC half is empty because there was no effect to preserve. |
| fig4a-other-market-contrasts-null | reproduced | No cluster passes in the four contrasts of the main GLM (im 32). The boxcar variant does produce ROI clusters. |
| fig4b-pbv-ppc | not_reproduced | No left SPL voxels for either sign, M1 or M2, P3 or P4 (im 36). See B5 for the boxcar variant. |
| fig4c-mdi-prefrontal | not_reproduced | No SFG or MFC voxels in either direction under any stick GLM run (im 38). One allowed design was not run, see B3. |
| bms-dl-over-rl | partially_reproduced | The largest exceedance probability for DS is 0.828 (M2, P2, parietal, full), above 0.5 but below 0.858. Only 13 of 72 values exceed 0.5, and the M1 maximum is 0.575 (im 53). The evidence is approximated, see B6. |
| fig5a-ds-striatum | partially_reproduced | Under P2 at FWE, left and right putamen have 48 and 59 voxels. Caudate has none, except 3–4 right voxels under M2 P1 (im 40). |
| fig5a-pseudo-rpe-striatum | partially_reproduced | Right putamen passes FWE (7 voxels, T = 7.02). Right accumbens does not (3.58 against a threshold of 5.92; im 42). |
| fig5a-ort-ds-posterior-putamen | reproduced | M1, P2: left maximum at y = −9, and a right cluster with its putamen maximum at y = −9 (im 44). The right side is borderline: 2 posterior voxels against 6 anterior. |
| fig5a-ort-rpe-ventral-striatum | reproduced | M1, P2: left accumbens 16 and left caudate 24 voxels, in clusters of 10 or more (im 46). |
| fig5b-region-by-signal | reproduced | M1, P2, mask (a): interaction 2.03 in the claimed direction, p = 0.048 under (c) and 0.0009 under (d) (im 49). It is absent under P1. |
| fig5b-ppc-learning-signals | reproduced | M1, P2: DS t = 4.67 and pseudo-RPE t = 4.75 over both spheres (im 51). DS is null under P1. |
| fig6a-accepted-bid-adjustment | partially_reproduced | Under T2, left MFG has 2 voxels and right putamen 1. Left putamen has none (im 55). This is very thin support. |
| fig6b-rejected-bid-adjustment | not_reproduced | The largest T in right putamen is 0.84, or 0.94 without unwarping (im 57). |

**Archive check for the blocked claim.** The snapshot 1.0.4 listing contains `sourcedata/prerecorded/PrerecordedData.csv` (8,101 bytes), a `.txt` version and 16 `market_VPN_*.txt` files. The data are therefore available, and only the paper's test is missing. The descriptive comparison is possible and was shown (bm 47: 7.67 against 7.47 MU). It cannot decide the claim. The table has 16 columns while the paper describes 32 pilot subjects, so "n = 16" may not be 16 people.

## B. Problems

1. **[affects a conclusion]** Claims file, `reaction-times-similar` (bm 8, 21).
   - The criterion cites the Methods for RT being the CHOICE duration. The Methods describe that stage as self-paced but never define RT.
   - The printed means match lottery screen to confirming press, which includes 7–9 s of fixed and jittered time. The outcome depends entirely on this definition, and the conclusion must say so.

2. **[affects a conclusion]** Claims file and paper, `dl-compliance-rate` (bm 14, 37).
   - The printed 79.73% uses a denominator of 1421. The code's table gives 1133/1521 = 74.49%.
   - Against 74.49%, reading (a) would pass. The failure therefore reflects an apparent error in the paper more than a difference in the data.
   - The authors' own `dl` rule (repeats comply after acceptance but not after rejection) is not among the criterion's readings. It also misses the printed value (71.14–71.71%).

3. **[affects a conclusion]** `analyse()`, im 38, `fig4c-mdi-prefrontal`.
   - The claims file marks what the OUTCOME modulators attach to as open, but only its main reading was run (one pseudo-RPE regressor over all outcomes).
   - Pseudo-RPE correlates 0.82 with acceptance (im 3), so REJ − ACC is estimated after removing most of that difference.
   - In my synthetic design (correlation 0.84), the contrast's standard error was 15.8 with the pooled modulator. It was 8.6 with modulators centred within each outcome, or with none.
   - A REJ − ACC × MDI map from such a GLM is missing, so the null is less secure than it looks.

4. **[affects a conclusion]** Clock check, im 22–23.
   - The best shift is −1 volume in 24 of 27 subjects and 0 in the other three. That is a consistent offset, not scatter around zero.
   - It could be a fast motor response, or a constant offset such as one discarded volume. The notebook assumes the first logged pulse is volume 1 and never compares pulse and volume counts.
   - No GLM was rerun with onsets shifted by −1 TR. This matters most for the null results (fig4a BC − NC, fig4b, fig4c, fig6b).

5. **[affects a conclusion]** Boxcar variants, im 28, 32, 36.
   - Boxcars change several results: left SPL for CHOICE_PBV has 15 voxels in clusters of 10 or more (T = 4.66), SC − NC becomes bilateral, and the "no other contrasts" claim fails.
   - The paper says boxcars gave "no additional effects". They are only a variant in the claims file, so my outcomes stand, but the conclusions for fig4b and the null contrasts should report this.

6. **[affects a conclusion]** `lev|…` in `analyse()`, `bms()`, im 53.
   - SPM's Bayesian estimation is replaced by −n/2·log(RSS) on smoothed data. This is disclosed, but its effect is not checked.
   - Summing over spatially correlated voxels overstates each subject's evidence. Dividing by voxel count changes the M1 P2 striatum value from 0.575 to 0.81–0.84, or 0.87–0.89 without unwarping, which falls inside the tolerance.
   - The voxelwise mean uses every fourth voxel, which is not stated.

7. **[affects a conclusion]** `dl-simulation-resembles-human-bids`, bm 45. The outcome turns on a BC − SC margin of about 0.001 MU per trial, smaller than the seed-to-seed variation in one of five runs. It should be reported as fragile.

8. **[does not affect a conclusion]** `preprocess()`. The paper's EPI bias-field correction is omitted and not disclosed. Slice timing is done before realignment and unwarping, the reverse of the paper's listed order; that is stated only in the module docstring.

9. **[does not affect a conclusion]** `READOUT`, im 10–11. The fit picks −45 ms, the edge of the range, in all three test subjects, but −30 ms is used. This is disclosed, and the deciding results hold without unwarping.

10. **[does not affect a conclusion]** `noorth` variant. For market and REJ − ACC contrasts it spans the same model space as the main GLM, so its identical output (im 26, 28, 36) is not independent support.

11. **[does not affect a conclusion]** `Group.B`, P3. The scaling uses the root mean square of within-subject SDs, not the pooled SD over all trials. It can only move the borderline p = 0.048 in fig5b, and p = 0.0009 under (d) is far from the limit.

12. **[does not affect a conclusion]** Region rule. The paper's caudate peaks for DS lie in white matter in the atlas (im 40), so the label rule could not credit them. T there is 4.61 and 5.34, below the FWE threshold of 5.95 anyway.

13. **[does not affect a conclusion]** im 60 says no imaging outcome depends on the random start. The seed table covers M1 only, with P2 only for the learning signals.

**Checks that passed**
- **Models:** the DL densities integrate to 1, RL probabilities sum to 1, the preferred-bid update is correct, and parameters are recovered from simulated data.
- **fMRI helpers:** slice timing, orthogonalization, first-level betas and the limiting cases of `bms()` behave as expected.
- **FWE threshold:** it gave 0 false positives in 60 null maps, so it is not too lenient.
- **Code constants:** the initial bids, `fp[15]` and the hop settings match the linked code.
- **Leakage:** I found no training/test leakage. The fits are in-sample by design.

## C. What I could not check

- **Protocol and archive pages:** `docs/protocol.md` and `docs/archives/` were not among my files. I followed the task text and queried OpenNeuro's public API. The attempt record was also absent, so counts come from the claims file alone.
- **Clock alignment:** a per-subject count of logged scanner pulses against volumes, and the key contrasts with onsets shifted by −1 TR, would settle B4.
- **fig4c:** the MDI regression on REJ − ACC from a GLM without outcome modulators, and from one with modulators centred within each outcome, would settle B3.
- **Slider onset:** `t_scale` is reconstructed from task timing and not logged. A per-subject distribution of `t_scale` minus the lottery screen, against the programmed 5–7 s jitter, would let me verify the CHOICE regressors.
- **Preprocessing quality:** no registration overlays or group-mean EPI are shown. A mean normalized EPI with SPL and striatum outlines would help judge the null parietal results.
- **Fidelity to SPM12:** the Python pipeline was not compared with SPM output. One subject's T map from both would show how close it is.
- **Paper's masks and figures:** the striatal masks are not deposited and no article figures were supplied, so the atlas stand-ins in fig5b and the model comparison cannot be verified.
