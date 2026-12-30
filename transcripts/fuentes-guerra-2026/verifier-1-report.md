# Verifier report, round 1: Fuentes-Guerra Toral et al. (2026)

**Independence:** two author conclusion cells were left in `eeg.ipynb` ([32] and [34], both "Result … reproduced", for the two ERP claims). I read them, so my ERP outcomes are not blind. I based them on the printed output of cells [30] and [33].

**What I did:** I read both notebooks, both helper modules, the claims file and the paper's Methods and Results. I queried the OpenNeuro file list and compared the helpers with the scripts in the paper's OSF project and with HDDM's public source. I ran the helper functions on synthetic data. I did not download the EEG or behavioural data, and I did not re-run the notebooks.

## A. Outcomes

| Claim | My outcome | Reason |
|---|---|---|
| `fig2ab-rt-cueing-effect` | **reproduced** | Means are 676.8 and 714.9 ms and the effect is −38.10 ms, all within tolerance ([6]). χ²(1) = 23.18, p = 1.5e-6, congruent faster ([7]). |
| `fig2cd-accuracy-no-cueing-effect` | **reproduced** (fragile) | χ² = 3.63, p = 0.0569. Accuracies are 0.904 and 0.895 and the effect is 0.0094, all within tolerance ([9]). See B4. |
| `accuracy-bayes-factor` | **partially_reproduced** | Under (a) BF10 = 0.052, outside 0.28 ± 0.028 but below 1/3. Under (b) it is about 1e119 ([11]). A value below 1/10 is conventionally strong evidence for the null, not the "moderate" evidence reported. |
| `fig2ef-drift-rate` | **partially_reproduced** | b = −0.344, HDI −0.401 to −0.291, which excludes zero in the right direction ([13]). It is within 0.051 of −0.315, but 0.344 misses 0.313 ± 0.028 by 0.003. |
| `table1-hddm-model-selection` | **partially_reproduced** | Model 2 is above both others by 228 to 280, so rule (a) picks it ([18]). No DIC is within 10%: last chain −5051, −4771, −5026 against −4078, −3807, −4080. Rule (b) picks model 1 on the last chain and model 3 on all chains. |
| `fig3a-animacy-decoding` | **partially_reproduced** | The positive cluster runs 168 to 520 ms, p = 0.0009 ([18]). The start is 40 ms late against a tolerance of 12.8. All five seeds are partial. |
| `fig3a-preprobe-decoding` | **not_reproduced** | t(24) = 1.894, p = 0.070 smoothed; p = 0.093 unsmoothed ([22]). Every seed, reading and variant gives p > 0.05; the lowest is 0.051. The direction is positive. |
| `suppl-decoding-by-cue-side` | **partially_reproduced** | There are three separate clusters (88–504, 636–836 and 912–1000 ms), all p < 0.03 ([24]). None spans 200 to 1000 ms, under any seed or reading. |
| `suppl-preprobe-decoding-by-cue-side` | **reproduced** (depends on seed) | Main seed: t = 2.260, p = 0.033 smoothed; p = 0.040 unsmoothed ([25]). Two of five seeds fail (p = 0.085 and 0.068). |
| `fig3b-searchlight-posterior` | **reproduced** | (a) The posterior mean is 1.59 against 0.49 elsewhere (×1000). (b) All of the top five are posterior; other seeds and variants give 4 or 5 ([27]). The measure is the claims file's, not the paper's. |
| `fig4b-early-congruency-erp` | **reproduced** | The negative cluster runs 136 to 276 ms, p = 0.0165 ([30]). Both bounds are within tolerance under all three smoothings. It depends on trial rejection (B5). |
| `fig4b-late-congruency-erp` | **reproduced** | The negative cluster runs 544 to 768 ms, p about 0.007 ([30], [33]). Both bounds are within tolerance. Same dependence on trial rejection. |
| `behaviour-eeg-link` | **reproduced** | All 25 participants have 804 trials in both sources and at least 99% agreement. The largest agreement with another participant's table is 0.356 ([9]). |

**Blocked claims:** none. The archive agrees with the notebook: one snapshot (1.0.0), 207 files, 25 participants and no behavioural file.

**Chance level:** the paper tests against zero. Shuffled labels give −0.029 (×100), range −0.175 to 0.131, against 0.333 observed ([19]), so zero is an appropriate reference.

## B. Problems

1. **[affects a conclusion] The drift models do not converge** (`fit_hddm`; [13], [15], [18]).
   - The criterion asks for R-hat below 1.05. The largest values are 1.27, 1.16 and 1.35 for models 2, 1 and 3.
   - About half the participants sit in an implausible mode, with thresholds up to about 10 and nondecision times near 0.1 s ([14]).
   - The DIC depends on the mode: about −4786 normally, about −3358 when started from high thresholds. The DIC comparison with Table 1 is therefore weak.
   - The cueing coefficient itself is stable (R-hat 1.00; −0.344 to −0.350 across starts).

2. **[affects a conclusion] The drift outcome turns on the 1.2 s cut-off** ([15]).
   - The cut-off comes from the code; the Methods do not mention it.
   - Keeping those trials gives b = −0.330, which is within both tolerances and would count as reproduced.
   - That variant was run with only 1,500 samples and has R-hat 3.06. It was not run for models 1 and 3.

3. **[affects a conclusion] The analysed trials or model differ from the paper's, and the cause is not found** ([7], [9]).
   - The accuracy BIC is 8580 against the reported 8995. The claims file names this BIC as a check, and it fails.
   - The paper's AIC and BIC for RT imply about 12,722 trials, against 12,596 here.
   - The accuracy test and the Bayes factor may therefore not be on the authors' trials.

4. **[affects a conclusion] The null result for accuracy is fragile** ([9]).
   - p falls below 0.05 when any one of 5 participants is left out, and when three participants are rescored by their keys (p = 0.047).
   - A paired t test gives p = 0.007.
   - The variant that enters the value 11 as a number is not a valid binomial outcome and should be ignored.

5. **[affects a conclusion] The EEG outcomes depend on the stand-in rejection rule** (`outlyingness`, `threshold_for`).
   - With no rejection, `fig3a-animacy-decoding` becomes reproduced (136 to 520 ms). A threshold of 6.5 does the same.
   - With no rejection, both ERP claims become not_reproduced.
   - The rule is reasonable. It is tuned only to the mean trial count, and its split over conditions matches the paper's without being fitted. The paper describes rejection, so I keep the main reading.

6. **[does not affect a conclusion] Some open readings were not run.**
   - The eye-component threshold (0.3 or 0.7) was varied only for the `fig3a` claims, not for the by-side, searchlight or ERP claims.
   - The searchlight was not run at 128 Hz.
   - The first rejection before the ICA (`PRE_Z = 6`) was never varied. It leaves 585 of 804 trials for sub-07.

7. **[does not affect a conclusion] Model 1 undercuts the paper's interpretation** ([18]). When nondecision time is also free, the drift effect disappears (b_v = −0.023, HDI −0.093 to 0.046) and nondecision time carries the effect. This should be reported next to the drift claim.

8. **[does not affect a conclusion] The RT model could not be checked against R** (`glmm_inverse_gaussian`). On synthetic data with a participant SD of 90 ms, the lme4-style objective returned 35 to 42 ms, and its SEs were larger than those of the usual Laplace version. The fixed effect came back near its true value on average. All variants in [7] have p < 1e-5.

9. **[does not affect a conclusion] Catch coding for sub-05** ([9]). Its table codes some catch trials as 2, and the notebook counts these as mismatches. Four of its eight mismatches are only this coding. Real agreement is 800 of 804, not 796, and all eight trials are in the neutral run.

10. **[does not affect a conclusion] Noisy channels for sub-28.** The authors' script lists Fp1, C2 and FT9 as noisy but replaces only FT9. The notebook follows what the script does, without saying so. Fp1 is part of its blink proxy.

**Code checks that passed**
- The decoder matches a naive leave-one-out version exactly, and the test trial is left out of both the means and the covariance.
- Epoch timing and the moving mean are correct.
- The cluster test gave 6.5% false positives in 200 null runs, consistent with 5%.
- The diffusion density matches the analytic choice probabilities and mean decision times.
- The HDDM priors, outlier density and response coding match HDDM's source.
- The neighbour and interpolation lists match the deposited scripts.

**Claims file:** I found no misreading of the paper. Its warning that the reported BF10 of 0.28 does not follow from χ² = 2.12 is right: about 14,000 trials would give about 0.024.

## C. What I could not check

1. **Which components and trials the authors removed.** The lists are not deposited. Running the ERP, by-side and searchlight claims at eye thresholds 0.3 and 0.7 would show whether this matters.
2. **Why the BIC and trial counts differ from the paper's.** Accuracy and RT fits under other trial selections, such as with catch trials included or with the script's own participant grouping, would help.
3. **Whether the drift outcome holds with the 1.2 s trials kept.** This needs the full 10,000-sample run for all three models, with R-hat for each parameter.
4. **Agreement with real lme4 and HDDM.** One reference fit from each package on a shared synthetic dataset would settle it.
5. **How often the by-side preprobe test passes.** Five seeds split 3 to 2. The share of significant results over 100 or more balanced draws, or the test on curves averaged over draws, would show how firm "reproduced" is.
