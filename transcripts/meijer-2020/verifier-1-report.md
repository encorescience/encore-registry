## A. Outcomes

Cell numbers refer to `reproduce_meijer_2020.ipynb`, or to `decoding_and_model.ipynb` where marked D. "Main" is the notebook's first-listed reading. Where seeds disagree, I take the outcome most of the five seeds give and say so.

| Claim | Outcome | Reason |
|---|---|---|
| fig1e-multisensory-detection-benefit | reproduced | AV exceeds V (p = 6.4e-5) and A (p = 8.6e-8). The increase is 16.6 points against 16.8 ± 1.9 (cell 22). |
| false-alarm-and-lapse-rates | not_reproduced | Only the false alarm rate (19.8%) is within tolerance. Lapses are 6.5, 11.7 and 4.1%, so 1 of 4 holds (cell 24). |
| figs1a-lapse-rates-similar | reproduced | ANOVA p = 0.22, n = 6 (cell 26). |
| perceptual-thresholds | partially_reproduced | With all trials, no O7 reading fits both. (a, ii) gives A 73.2 dB but V 1.88%; (b, ii) gives V 1.28% but A 74.3 dB. Both fit only with staircase trials alone (1.29%, 73.15 dB), which O7 does not list (cell 28). |
| fig1g-sound-lowers-visual-threshold | partially_reproduced | Threshold is lower (p = 0.008, 6 of 6 mice). Slope p = 0.059 under both readings (cell 30). |
| fig1i-light-lowers-auditory-threshold | partially_reproduced | Threshold is lower (p = 0.014). Slope p = 0.062 (cell 32). |
| figs1b-reaction-times | not_reproduced | Intensity p = 0.15, V–AV p = 0.087; only V–A holds. Adding mouse as a factor makes intensity and V slower than both significant, but then A–AV p = 0.043 (cell 34). |
| fig1m-responsive-fraction | reproduced | 26.3% in V1 and 31.8% in AL, both within tolerance under the best-supported reading (cell 36). |
| fig1m-no-area-difference | reproduced | p = 0.47, and p ≥ 0.32 in all readings (cell 38). |
| responsive-fraction-per-condition | not_reproduced | V p = 0.59 and AV p = 0.29, but A is 1.1% against 0.0%, p = 0.0027. This rests on 6 V1 neurons against none (cell 40). |
| auditory-responsive-neurons | not_reproduced | Main: V1 5.1% or 1.1%, AL 0%; neither area is within tolerance. Reading (a,b,b), which also matches Figure 1M, would give one area (cell 42). |
| figs1h-stable-preferred-direction | not_reproduced | (a) 0.468 and (b) 0.180, neither above half. Shuffled days give 0.478 and 0.185, so trial noise alone prevents a pass (cell 44). |
| fig2a-al-stronger-low-contrast | partially_reproduced | AL mean is higher (0.318 against 0.232), p = 0.74. Medians are equal (cell 46). |
| fig2b-v1-stronger-high-contrast | partially_reproduced | V1 mean is higher (0.561 against 0.389), p = 0.78. Medians are equal (cell 48). |
| fig2e-al-lower-neurometric-threshold | reproduced | Medians are 5.6% in AL and 13.0% in V1, p = 0.004. 16 of 32 readings reach significance (cell 51). |
| hit-rate-same-v1-and-al-sessions | reproduced | Deciding test p = 0.68. Rates 0.696 and 0.685 fit under reading (b) (cell 53). |
| figs2hi-audiovisual-sensitivity | not_reproduced | None of the three tests has p < 0.05 in the main reading: 0.54, 0.49 and a borderline 0.050. Keeping every converged fit gives 0.021 for the threshold (cell 55). |
| fig2f-decoder-beats-single-neurons | reproduced | p = 0.00098 with the decoder lower; every reading has p < 0.05 (cell 57). |
| decoder-al-lower-threshold-than-v1 | partially_reproduced | Medians are 2.65 in AL and 3.12 in V1, p = 0.41 (cell 59). |
| fig2i-no-audiovisual-shift-in-decoders | reproduced | p = 0.81 and 1.0. The test cannot fail here: the smallest possible p is 0.0625 and 0.125. The nine recordings together give p = 0.73 (cell 61). |
| fig2i-audiovisual-shift-in-behavior | reproduced | Lower in 6 of 6 mice, p = 0.031. With subthreshold sound only, 5 of 6, p = 0.062 (cell 63). |
| fig2i-v1-thresholds-above-behavior | reproduced | KW p = 0.036; V1 p = 0.046 and 0.033; AL p ≥ 0.50. Fragile: 10 of 112 readings (cell 65). |
| figs2jm-decoding-worse-in-misses | reproduced | Misses are lower in 4 of 4 cases under all readings (cell 67). |
| figs2g-sound-not-decoded | reproduced | V1 rises 16 points and AL −1, against 54 for behaviour. Both lie below behaviour at the top (52 and 42% against 81%) (cell 69). |
| fig3c-model-weak-input | reproduced | AL 0.199 against V1 0.146 at 5 mV, 10 of 10 runs (D15). |
| fig3d-model-strong-input | reproduced | V1 0.320 against AL 0.273 at 12 mV, 10 of 10 runs (D17). |
| fig4e-separate-modulated-populations | not_reproduced | Overlap is 0.10% against 0.37% joint, p = 0.0025 (p < 0.05 in 3 of 5 seeds). No seed is within 1.6 ± 0.5. The deposited flags would pass (2.09% against 2.10%) (cell 72). |
| fig4h-modulation-same-in-v1-and-al | reproduced | p = 0.75 at high and 0.72 at low contrast. Only 13 AL neurons enter at high contrast; the signed rule gives p = 0.025 there (cell 76). |
| fig4h-modulation-weaker-at-low-contrast | reproduced | p = 1.2e-16 pooled, 3.3e-11 in V1, 3.5e-6 in AL. See B2: mostly a trial-count effect (cell 78). |
| fig4f-modulation-varies-with-contrast | reproduced | ANOVA p = 0.0034 and 0.0012. See B2 (cell 80). |
| fig4f-populations-modulated-at-own-contrast | partially_reproduced | 4–12% (p = 0.023) and 100% hold; 2–4% does not (p = 0.47). None holds with split trials (cell 82). |
| figs3f-v1-populations-modulated-at-own-contrast | partially_reproduced | 2–4%, 100% and both ANOVAs hold; 0–2% has p = 0.18. All bins vanish with split trials (cell 84). |
| fig4g-al-stimulus-type-decoding | not_reproduced | Matching pairs are 55.4% and 53.0% correct, FDR p = 0.14 and 0.23 (cell 86). |
| figs3g-v1-stimulus-type-decoding | not_reproduced | Matching pairs have FDR p = 0.36 (low) and 0.099 (high) (cell 88). |
| fig5a-visual-hit-miss-similar | reproduced | 0.252 and 0.239 SD, both positive, p = 0.81 (cell 90). |
| fig5b-audiovisual-hit-miss-stronger-in-al | partially_reproduced | AL 0.204 against V1 0.105, p = 0.066 (cell 92). |
| fig5e-hit-neuron-count | partially_reproduced | Main selection, O6 c: V1 36.2% (outside), AL 35.8% (within). O6 a has neither. Two of 64 readings match both, using other selections (cell 94). |
| fig5e-more-audiovisual-hit-neurons-in-al | partially_reproduced | 43% against 24%, p = 0.003 and 0.034. The V1 share is outside tolerance (cell 97). |
| fig5e-more-both-hit-neurons-in-al | partially_reproduced | Borderline. Seed +0 gives 33% against 22%, p = 0.11, which is "not". Three of five seeds pass test (a). The V1 share is never within tolerance at O6 a, days pooled (cell 99). |
| fig5e-fewer-visual-hit-neurons-in-al | partially_reproduced | Borderline. The direction and test are robust. Seed +0 meets both shares (56%, 25%), but AL is 18–20% in 3 of 5 seeds (cell 101). |
| fig5f-visual-reportability-stronger-in-v1 | reproduced | 0.651 against 0.613, FDR p = 0.0096, 4 of 5 seeds. Fragile: 59 of 64 readings fail (cell 104). |
| fig5f-audiovisual-reportability-stronger-in-al | reproduced | 0.655 against 0.599, FDR p = 0.020, all seeds (cell 106). |
| fig5f-al-audiovisual-above-visual | not_reproduced | 0.645 against 0.619, p = 0.12. Two of five seeds pass (cell 108). |
| figs5ad-driven-by-enhanced-neurons | not_reproduced | Suppressed neurons at low contrast show a V1–AL difference (FDR p = 0.027). Neither contrast shows the full pattern in enhanced neurons (cell 110). |
| fig5g-av-v-ratio-larger-in-al | reproduced | Medians 1.12 against 0.91, KS p = 0.009, all seeds (cell 112). |
| fig5h-visual-decoding-better-in-v1 | reproduced | All neurons, days joined: V1 leads in 14 of 14 frames before and 15 of 27 during. Strongly reading-dependent (B3) (D7). |
| fig5h-audiovisual-decoding-shifts-to-al | reproduced | V1 leads in 13 of 14 frames before; AL leads 17 to 7 during. The pre-stimulus part vanishes within days (D9). |
| fig5h-al-better-after-offset | reproduced | AL frames outnumber V1 frames for V and AV in every setting (D11). |
| figs5eh-decoding-robust | reproduced | 6 of 6 panels rise, and the visual pre-stimulus sign differs (D13). |
| figs4bd-pupil-same-across-modalities | reproduced | p = 0.95, 0.13 and 0.89 (cell 114). |
| figs4eg-pupil-hits-and-misses | partially_reproduced | V p = 0.74 and AV p = 0.56 hold. A p = 0.22, not below 0.05 (cell 116). |
| figs4hk-results-hold-in-300-ms | not_reproduced | 3 of 8 hold when neurons are selected again, in every variant and seed. Keeping the 500 ms neurons gives 5 of 8, which would be partial (cell 118). |

No claim is treated as blocked. The archive lists exactly the nine .mat files used, plus two code files and two PDFs. That is 6 mice, with no further recordings and no `experimental-methods_info.json`.

## B. Problems

1. **[affects a conclusion] Hit-neuron rule (cells 93–112).**
   - The criterion of fig5e-hit-neuron-count says the matching reading comes first in the dependent claims.
   - The notebook records O6 c for the count but uses O6 a in the dependent claims. It justifies this with "No reading gives both of the paper's fractions".
   - Cell 94 contradicts that: selection (b,a,b) with days a and O6 c, and selection (a,a,b) with days b and O6 c, both give "reproduced".
   - Outcomes of the dependent claims under those two readings are never printed separately. Several are fragile, so they could change.

2. **[affects a conclusion] The modulated populations are near chance, and the notebook does not say so (cells 72–88).**
   - The rule passes 5% of unmodulated neurons. In AL it passes 13 of 391 (3.3%) at high and 21 of 391 (5.4%) at low contrast. V1 at low contrast is 5.9%. Only V1 at high contrast (10.2%) exceeds chance.
   - The paper has about 14–15% in AL.
   - The Figure 4F, 4G and 4H claims therefore describe mostly false positives selected on the trials they are measured on.
   - For fig4h-weaker, shuffled labels already give a mean index of 0.263 (high) and 0.152 (low), against 0.285 and 0.162 observed. The difference mainly reflects 22 against 53 trials.
   - For fig4f-varies, unmodulated neurons also vary over the bins (0.385, 0.394, 0.221, 0.242).
   - These "reproduced" outcomes meet the criteria but are not evidence of the effects.

3. **[affects a conclusion] Figure 5H depends on the reading (D7, D9).**
   - For visual trials, all neurons with days joined gives reproduced, responsive neurons with days joined partial, all neurons within days "not" with the sign reversed, and responsive neurons within days reproduced.
   - Using all neurons as main is the author's choice. The reason given (groups of 50 in Figure S5G) is reasonable, but the claims file lists responsive neurons first.
   - With days joined, the decoder can use day-to-day drift together with changing hit rates. The V1 lead before the stimulus disappears within days when all neurons are used.
   - With recordings as observations, p is 0.09 and 0.60 for visual trials and 0.80 and 0.47 for audiovisual trials (before and during).

4. **[affects a conclusion] Staircase-only fits (cell 28).** This is an extra variant that O7 does not list. Counting it would turn perceptual-thresholds from partial into reproduced. The curves of Figure 1F run to 100%.

5. **[affects a conclusion] Seed dependence (cells 72, 99, 101, 104, 108, 110).** Outcomes flip between seeds for fig4e (its test), both-hit, visual-hit, fig5f-visual, fig5f-AL and figs5ad. A single-seed outcome should not be stated firmly.

6. **[affects a conclusion] Unstated decoder choice (`presence_decoder`, `type_decoding`).** Decoders use trials of all three directions for every neuron, although M4 defines a neuron's visual response by its preferred direction. Modulated neurons are selected on preferred-direction trials only, which dilutes the decoding in Figures 4G and S3G. This is neither listed as an assumption nor varied.

7. **[does not affect a conclusion] Index scale (cell 76).**
   - The d' index gives 0.73 and 0.44 for modulated AL neurons. The claims file reads about 0.25 and 0.14 from Figure 4H.
   - The contrast ratio (O5 b) gives 0.16 and 0.13, which is closer.
   - The notebook never compares these, and the result weakens the claims file's preference for O5 a. The Figure 4 outcomes are the same under O5 b.

8. **[does not affect a conclusion] Direction by mean, test by rank (`area_test`, cells 46–55).** The "partial" outcomes of fig2a and fig2b rest on means pulled by a few neurons. For example, sub3 AL averages 0.693 with n = 17. By ranks there is no direction (P = 0.51 and 0.49).

9. **[does not affect a conclusion] Early licks (cell 118).** 20% of hits have a lick before 300 ms and 58% before 500 ms. The claim says the 300 ms window "precludes almost all licks". The notebook prints this without comment.

10. **[does not affect a conclusion] Inferred days (`infer_days`).** Days are cut to a preset range of 3 to 6, and some cuts are weak: sub6 V1 has 0.08–0.18 across days against 0.05–0.09 within. The assumption is stated. It enters the main results through z-scoring in Figures 5A and 5B and the pupil, where the criterion says "over the recording".

11. **[does not affect a conclusion] Wrong description (cell 29).** The text says visual trials take the audiovisual range. The code does the reverse (`limits=u.range`).

12. **[does not affect a conclusion] Reduced runs (D13).** The random forest uses 6 frames and 10 groups, and logistic regression 100 groups. Both are stated.

**Checks that passed**
- On synthetic data, `dprime`, the AUC and `gauss_loo` match direct computation.
- `neurometric` recovers a planted threshold (5.3 for a true 5).
- `simulate` follows `trial.m` line by line at the pinned commit, and my own run gives the same values.
- I found no misreading of the paper in the claims file that changes a test.

## C. What I could not check

- **Dependent Figure 5 claims under the two matching readings of fig5e-hit-neuron-count.** A per-reading outcome table in cells 97–112, not only tallies, would settle B1.
- **Whether preferred-direction decoding changes Figures 2F–2I, 4G and S3G.** This needs a run with per-direction likelihoods.
- **Whether the inferred days are right.** The files hold no day marker. Repeating the day-based results with other plausible cuts would show how sensitive they are.
- **Whether the pre-stimulus decoding is day drift.** A decoder given only the day label, or labels shuffled within days, would show it.
- **The meaning of `NeuronSelect`, `ModFull`, `ModThreshold`, `DPv` and `DPav`.** The data descriptor does not define them. They come close to several of the paper's percentages, so the authors' rules may differ from those tested.
- **Raw loading, block detection and trial alignment.** I checked these only through the printed outputs, since I did not download the data.
