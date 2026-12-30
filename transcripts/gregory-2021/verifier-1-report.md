**Verifier report, round 1: doi:10.1093/scan/nsab123, OPENNEURO:ds003702 v1.0.2**

The claims file has 30 claims. My outcomes are 24 reproduced, 4 partially reproduced, 2 not reproduced and 0 blocked. Cluster P values are first-seed values of the cluster's own tail, not doubled.

## A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| fig2a-location-no-cue-type-effect | reproduced | Cell 21: p = .332; means .8932 and .9034, within tolerance. |
| fig2a-location-no-validity-effect | reproduced | Cell 21: p = .512; means .8965 and .9001, within tolerance. |
| fig2a-location-interaction | reproduced | Cell 21: F = 8.68, p = .005. Valid minus invalid is +.0066 social and -.0138 non-social, the printed direction. |
| fig2a-location-social-no-validity-effect | reproduced | Cell 21: p = .349; means .8965 and .8899, within tolerance. |
| fig2a-location-nonsocial-worse-valid | reproduced | Cell 21: t = -2.287, p = .027; means .8965 and .9103, within tolerance. |
| fig2b-status-no-cue-type-effect | reproduced | Cell 23: p = .859; means .6735 and .6753, within tolerance. |
| fig2b-status-better-valid | reproduced | Cell 23: F = 5.96, p = .018; means .6848 and .6640, within tolerance. |
| fig2b-status-no-interaction | reproduced | Cell 23: p = .687. |
| supp-location-rt-no-effects | partially_reproduced | Cell 25, reading (a), the mean: no effect (p = .42, .93, .33), but all four means are 1.18 to 1.21 s against about 1.03 s printed. Reading (b), the median, gives 1.029, 1.033, 1.027 and 1.034 s. The criterion judges under (a). |
| supp-status-rt-no-effects | partially_reproduced | Cell 26, reading (a): no effect (p = .19, .63, .38), but the means are 1.65 to 1.70 s, outside tolerance. The median gives all four printed means within tolerance. |
| fig2c-exp2-better-valid | reproduced | Cell 28: F = 33.33; means .6263 and .5816, within tolerance; valid is higher for both cues. |
| supp-exp2-no-cue-type-or-interaction | reproduced | Cell 28: p = .111 and .108; means .5975 and .6104, within tolerance. |
| fig3-encoding-theta-up-alpha-down | partially_reproduced | Cell 34: alpha is below 0 dB in both sets for both cues. Theta is above 0 only posteriorly (+.12, +.20 dB); the anterior means are -.03 and -.06 dB. Theta therefore fails under reading (b), and under (a) if both sets must show it. Only one band holds. |
| fig4a-cue-shift-theta-lower-social | reproduced | Cell 36: P = .0206 pooled and .0222 for the mean of averages, 3.30 to 3.50 s, social lower. Cluster means are below 0 dB for both cues (-.78, -.13). |
| cue-shift-alpha-no-difference | reproduced | Cell 38: smallest P is .083 pooled and .068 for the mean of averages. Alpha is -.86 and -.82 dB. |
| eye-contact-no-difference | reproduced | Cell 39: smallest alpha P is .078; no theta cluster forms. |
| fig4b-encoding-theta-social-lower-valid | reproduced | Cell 41: P = .0122 (.0072 to .0122 over seeds), valid lower (+.05 against +.98 dB). |
| fig4b-encoding-theta-nonsocial-higher-valid | reproduced, fragile | Cell 42: P = .0432 (.0432 to .0476), valid higher (+.38 against -.30 dB). This holds only with one-tail P against .05 (problem 1). |
| encoding-theta-interaction-all-electrodes | reproduced | Cell 46: smallest P is .117, above the printed bound of .10. |
| encoding-theta-topography | reproduced | Cell 44: social has 8 time points and 40 electrodes; non-social has 3 and 8, all in the posterior list. It depends on the fragile claim above. |
| encoding-theta-interaction-occipital | reproduced | Cell 47: P = .030, .023 and .006 for readings (a), (b) and (c), non-social higher. Readings (b) and (c) also pass at .025. |
| fig4c-encoding-alpha-social-lower-valid | reproduced | Cell 49: P = .0004 (at most .0014), valid lower. |
| fig4c-encoding-alpha-nonsocial-lower-valid | reproduced | Cell 50: P = .0004 (at most .0010), valid lower. |
| encoding-alpha-no-interaction | reproduced | Cell 51: smallest P is .141 to .199. That meets the criterion but is below the printed bound (P > .20). |
| probe-no-validity-effect | reproduced | Cell 53: smallest P over the four tests is .114. All trials have values from 5 to 6 s. |
| supp-edan-absent | partially_reproduced | Cell 56, time zero 3.0 s: laterality p = .64 and .47, interaction p = .13 and .11. Cue type is very strong (F = 62.6 and 65.2). |
| supp-adan-cue-type | not_reproduced | Cell 57, 3.0 s: significant in the opposite direction (gaze +.45, stick -.02 uV, p = .0003), under both trial readings. |
| supp-adan-laterality-reversed | not_reproduced | Cell 57, 3.0 s: ipsilateral is more positive (+1.36 against -.93 uV, F = 73.5), under both trial readings. |
| supp-adan-no-interaction | reproduced | Cell 57, 3.0 s: p = .46 and .49. With time zero at 2.5 s it would fail (p = .036 and .031). |
| table1-avatars-humanlike | reproduced | Cell 30: all six means match; p < 1e-10 on all three scales under both test readings. |

## B. Problems

1. **[affects a conclusion] Tail of the cluster P (cells 0 and 42, `cluster_test`).**
   - The notebook holds one-tail P against .05 and states this as an assumption. The non-social theta effect depends on it, and so does the topography claim. At .025 per tail, which the notebook says the script's `cfg.alpha` sets, P = .043 fails.
   - I think the assumption is reasonable as the paper's reading. The undoubled values (.0122, .0432, .0206) closely match the printed .012, .044 and .023.
   - It is not a two-sided 5% test. In my null simulations of `cluster_test` (300 data sets), about 10% passed at .05 and about 5% at .025. The write-up should say so.

2. **[affects a conclusion] Neighbour settings for the same claim (cells 31 and 42).**
   - With no minimum of neighbours, reading (a) of E4, the non-social effect gives P = .068. The notebook follows the script's minimum of 2, as the claims file directs.
   - The deposited `neighbours.mat` gives PO5 and PO6 no neighbours, yet the paper's own cluster lists both. The deposited file is therefore probably not the one used. The notebook discloses this and runs a variant (P = .030).

3. **[affects a conclusion] Reaction-time criterion (claims file; cells 25 and 26).** The claims file judges on the mean because the paper mentions no median. The printed means and s.d. match per-participant medians and not means. Under reading (b) both claims would be reproduced. The mismatch looks like an unreported summary choice in the paper, and the note should say so.

4. **[affects a conclusion] Time zero of the paper's ERP (cells 56 to 58).**
   - The supplement states a baseline before the cue shift, which is 3.0 s, so judging at 3.0 s is right.
   - Supplementary Figure 5, which I viewed, has its peak near 1500 ms and its stick trough near 780 ms. That matches the notebook's 2.5 s curves and not its 3.0 s curves. The paper's ERP windows therefore very probably fell 500 ms too early, before the shift.
   - The 2.5 s variant restores the direction of both ADAN main effects. It does not match fully: laterality F is 25 to 34 against 63.7, and the interaction is significant.
   - The 2.5 s variant was chosen after comparison with the paper's results. It should stay a variant.

5. **[does not affect a conclusion] Filter leakage (cells 15 and 16).** The two-pass filter spreads item-evoked eye signals back before 3.5 s. The authors' cleaned epochs differ by validity at 3.3 to 3.5 s (p = 7e-7). The ADAN window therefore contains ocular and post-item signal, and the ADAN results should not be read as attention effects.

6. **[does not affect a conclusion] Wavelet smear (`wavelet_matrix`, cell 36).** At 3 Hz the kernel reaches ±0.48 s. The cue-shift theta cluster at 3.30 to 3.50 s therefore includes activity after item onset. The paper's method has the same limit.

7. **[does not affect a conclusion] Wrong condition codes (cell 9).** Seven first stick trials have a wrong condition code in the EEG, and three of them have the wrong validity. They are reported, but no corrected run is shown. One trial in each of three participants is negligible.

8. **[does not affect a conclusion] Truncated blocks (cell 10).** Subs 02, 07 and 36 have cut-off blocks, and sub-20 has a trial with s.d. 322 uV. All are kept, as in the authors' 47. No run without them is shown.

9. **[does not affect a conclusion] Cue direction (cell 7).** The EEG direction column is not compared directly with the behaviour table's `Gaze`. The dataset README defines the column as the code uses it, and the eye signal in cell 15 supports the labels.

**Checks that passed**
- `wavelet_matrix` and `decibel` recover synthetic tones and a 6 dB step.
- `anova_2x2` matches a direct sum-of-squares calculation.
- `erp_means` assigns ipsilateral and contralateral correctly.
- `cluster_test` finds an injected cluster with the right sign and electrodes.
- Every reported result derives from loaded data. Printed values are typed in only for comparison.
- There is no training and test split, so leakage does not arise. The paper states no chance level for a selection.

**Blocked claims:** the notebook blocks none, and I agree. The archive's file list shows 502 files, 47 `data_ica.mat` files, 98 trial tables and the `code/` scripts, as the notebook says.

I found no place where the claims file misreads the paper. Problem 3 concerns a choice the paper leaves open.

## C. What I could not check

- **What the authors' scripts say.** I saw only their names and sizes. The settings attributed to them are unconfirmed: `cfg.alpha = 0.025`, `nonparametric_common`, `minnbchan = 2`, pooling of trials, and the 19 occipital electrodes. Printing the relevant script lines would settle this.
- **The ERP time zero in the authors' code.** Printing any ERP or `ft_timelockbaseline` lines, or stating that there are none, would confirm or refute problem 4.
- **Agreement with FieldTrip itself.** I tested the reimplementation on synthetic data only. One participant's power or one cluster test run in FieldTrip would let me compare.
- **Effect of the three miscoded trials, the truncated participants and the high-variance trials.** The four encoding tests rerun without them would show it.
- **The OSF inputs.** I did not download them. I relied on the checksum test in `read_osf` and the printed output. Printing the ratings read-me would confirm the scale items in cell 30.
- **The main-text figure images.** They were not supplied, so Figures 2 to 4 were checked from their legends only.
