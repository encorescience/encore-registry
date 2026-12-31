## A. Outcomes

Everything below uses the claims file's best-supported readings and seed 0. No claim is blocked. The claims file lists 28 claims. My outcomes are 14 reproduced, 6 partially reproduced and 8 not reproduced.

| Claim | Outcome | Reason |
|---|---|---|
| fig3-significant-contact-counts | not_reproduced | Cell 19 gives 345 / 212 / 792 / 272 (Arabic, dots, spoken, beeps). Only Arabic is within 10%, as a count or a fraction. Beeps (272) are below Arabic (345), so the fallback fails too. All seeds and M5 (b) agree. |
| fig3-accuracy-above-chance | reproduced | Cell 22: means 0.547 to 0.643, all p < 1e-90. |
| results-all-four-formats-74 | not_reproduced | Cell 24: 21 contacts (0.9%); 21 to 28 over seeds. M5 (b) gives 69, which matches, but (a) is the adopted reading. |
| fig4a-left-parietal-lingual-highest | not_reproduced | Cell 27: left lingual has 0 of 6 significant contacts, so it has no value. No reading gives "reproduced". |
| fig4a-parietal-bilateral-left-inferior | not_reproduced | Cell 28: right parietal 0 of 75, left inferiorparietal has no value. Fragile: two of five seeds give partial, and M5 (b) gives reproduced. |
| fig4b-top-three-contacts | not_reproduced | Cell 30: all three are sub-83 supramarginal or superior temporal contacts. All readings and seeds agree. |
| fig4-frontoparietotemporal-network | reproduced | Cell 32: 6 frontal, 7 parietal, 7 temporal of 21 (95%). However, 15 of the 21 come from sub-83. |
| fig5a-beeps-temporal-parietal | reproduced | Cell 36: 0.787, 0.772 and 0.732 against a median of 0.726. Right inferior parietal rests on 3 contacts, and two of five seeds give partial. |
| fig5a-6a-left-putamen-best-subcortical | not_reproduced | Cell 38: 0 of 13 left putamen contacts are significant for beeps, and it ranks third for spoken. |
| fig6a-putamen-similar-to-superior-temporal | not_reproduced | Cell 39: 0.719 against 0.910 and 0.897, about 20% lower. |
| fig5b-beeps-top-three-contacts | not_reproduced | Cell 41: all three are left transversetemporal. Counting Heschl's gyrus gives partial. |
| fig5b-beeps-spectral-features | partially_reproduced | Cell 42: all parts hold in one contact only, and there on 2 gamma points. |
| fig6a-spoken-superior-temporal-best | partially_reproduced | Cell 44: both are above the median (0.910, 0.897 against 0.736), but Heschl and bankssts labels rank higher. |
| fig6b-spoken-top-three-contacts | reproduced | Cell 46: true only through the tie rule. 28 contacts tie at 1.000, and 455 of 3,276 choices match. |
| fig6b-spoken-spectral-features | reproduced | Cell 47: high-frequency increases in all tied superior temporal contacts. Theta and alpha are both mostly negative in 12 of 22. |
| fig7a-arabic-regions | reproduced | Cell 50: all five areas are above 0.732. M5 (b) with M8 (b) gives partial. |
| fig7b-arabic-top-three-contacts | not_reproduced | Cell 52: lateral occipital, supramarginal, fusiform. Only one of the three areas is covered. |
| fig7b-arabic-spectral-features | partially_reproduced | Cell 53: seed 0 meets the full criterion. Seeds 1 to 4 and M5 (b) all give partial, because alpha lacks both signs. A strict seed-0 rule would give "reproduced". |
| fig8a-dots-left-parietal-best | partially_reproduced | Cell 56: 0.852, with four labels above it; median 0.725. |
| fig8a-dots-frontal-robust | reproduced | Cell 57: 0.798 and 0.750 against 0.725. M8 (b) gives partial (right 0.720 against 0.721). |
| fig8a-dots-right-parietal-lower | reproduced | Cell 58: 0.728 < 0.759 and 0.572 < 0.575. Adding postcentral reverses both. |
| fig8b-dots-top-three-contacts | partially_reproduced | Cell 60: all three are in or near the superior parietal lobule, but all are left. M5 (b) gives not_reproduced. |
| fig8b-dots-spectral-features | reproduced | Cell 61: alpha 0.00 and beta 0.01 positive, high-frequency 1.00 positive. |
| fig9-theta-to-beta-well-represented | reproduced | Cell 64: 4 to 30 Hz exceeds the rest in all four formats. |
| fig9-auditory-high-frequency-increases | reproduced | Cell 66: the criterion is met, but for beeps no high-frequency point has more than 2 contacts. |
| fig9-theta-beta-direction | not_reproduced | Cell 67: beta is below 0.5 for Arabic, dots and beeps. Spoken beta goes from decrease to increase, the reverse of the paper. |
| fig9-high-frequency-highest-accuracy | reproduced | Cell 69: high-frequency is highest in every format (0.854 to 0.951). |
| fig9-below-30hz-above-chance | reproduced | Cell 70: all bands are above 0.675, which is guaranteed once any significant points exist. |

**Chance level.** The notebook uses the paper's level: p = 0.5, 40 observations, threshold 0.675.

## B. Problems

1. **[affects a conclusion] `claim_tests.dots_left_parietal(lobes=True)`, cell 56.** This is a bug.
   - The left parietal value is the maximum label (0.852), while the other lobes are pooled means.
   - On synthetic data it returned "reproduced" where the pooled comparison gives "not_reproduced".
   - The correct left value is 0.759. That still beats left temporal (0.745) without postcentral.
   - With postcentral, right parietal is 0.762 (cell 58), so the printed "reproduced" is wrong for that reading.
   - The seed and M5 (b) lines of this form are unverified. The adopted outcome (partial) is unchanged, but "reproduced under the lobe reading" cannot be stated as printed.

2. **[affects a conclusion] M11 decides seven outcomes.** The adopted cluster test comes from an older script. The final code's Figure 9 uses reading (c), |image| > 0.025. Preferring (a) is defensible from the Methods, but it must be stated as an assumption. Under (c), with M5 (a):

   | Claim | Outcome under (c) |
   |---|---|
   | fig9-theta-to-beta-well-represented | not_reproduced |
   | fig8b-dots-spectral-features | not_reproduced |
   | fig5b-beeps-spectral-features | not_reproduced |
   | fig9-auditory-high-frequency-increases | partial |
   | fig9-high-frequency-highest-accuracy | partial |
   | fig6b-spoken-spectral-features | partial |
   | fig7b-arabic-spectral-features | partial |

3. **[affects a conclusion] Seed dependence, cells 28, 36, 42 and 53.** The outcome changes with the seed for fig4a-parietal-bilateral, fig5a-beeps, fig5b-spectral and fig7b-spectral. For fig7b-spectral, seed 0 is the outlier.

4. **[affects a conclusion] Postcentral, cell 58.** The claims file names no best-supported reading of the parietal lobe for fig8a-dots-right-parietal-lower. The all-contact difference is 0.003 (Mann-Whitney p = 0.98). "Reproduced" here means only the sign of a negligible difference.

5. **[does not affect a conclusion] Time zero of sounds, cells 33 to 47 and 67.** The end of the sound follows the Results sentence on beeps and the code's "Cue", so I accept it.
   - The onset variant fits the paper much better: 28.3% beeps and 40.4% spoken, against 30.4% and 37.5%.
   - It would change four outcomes: counts to partial, putamen-best to reproduced, beeps top three to reproduced, theta-beta direction to partial.
   - The conclusions should say so. The Figure 4 claims were not shown under this variant.

6. **[does not affect a conclusion] M8 (a) favours large areas, `Results.area`.** An area takes the maximum over its labels and is compared with the median label. A lobe with many labels passes almost automatically. This comes from the claims file and weakens fig7a and fig8a-dots-frontal-robust.

7. **[does not affect a conclusion] Epileptogenic contacts are not mentioned.** The linked `params.py` lists them in `EXCLUDE_CH`, and the removal step in code 09 is commented out.
   - The list includes sub-83 LHESCHL2-8, LSTG-PHIP1-14, LPLAN-INS3-8 and LOFC1-12, and sub-72 LHSESH6-8.
   - Several are among the notebook's best contacts for beeps and spoken numbers.
   - Neither the claims file nor the notebook mentions this. The paper reports no exclusion, so keeping them is correct, but it should be disclosed.

8. **[does not affect a conclusion] Few contacts behind the high-frequency results, cells 66 and 69.** Arabic, dots and beeps have at most 2, 3 and 2 contacts at any 70 to 150 Hz point. The "highest accuracy" result in those formats rests on a handful of contacts.

9. **[does not affect a conclusion] The 40-observation threshold is slightly lenient.** On pure noise with this classifier I found 1.8%, 1.9%, 1.5% and 0.8% of contacts above 0.675 for 20, 25, 30 and 37 trials per class. Cell 19 prints 0.83%. This is far below the observed rates.

10. **[does not affect a conclusion] M5 (b) overlaps auditory stimulus windows.** The unrepeated 2 s baseline starts about 0.4 s after the previous stimulus ends (cell 13 gives a 2.43 s gap). The auditory stimulus window runs to 1 s after the sound. Some samples can therefore carry both labels in neighbouring trials. This is a further reason to prefer (a), and the notebook does not say it.

11. **[does not affect a conclusion] "Fewer contacts than other regions", cell 56.** Left parietal has 143 contacts and right parietal 75, so the paper's remark holds only against frontal and temporal lobes.

**What I checked and found sound**
- `classify` matches scikit-learn's PCA plus SVC exactly, including the coefficient image. PCA is fitted on training folds only, so I found no leakage in the main analysis.
- `Spectrogram` matches MNE's Morlet power (r > 0.9999 at every frequency).
- Both cluster tests give the same masks as MNE.
- Labelling, normalisation, last-fold storage and the "Cue" shift match the linked code.
- The event-time corrections are reasonable. After correction, the auditory response peaks 0.13 to 0.54 s after sound onset in all 12 participants. Without the 1.1 s correction it falls before the sound in the seven affected ones.
- The archive API confirms one snapshot (1.0.0), 13 participants and a 36 MB recording for sub-80. Leaving sub-80 out is justified.

**Claims file.** I found no misreading of the paper that changes a criterion. Gaps are the missing note on `EXCLUDE_CH` (7) and the unnamed best reading for postcentral (4).

## C. What I could not check

- **The lobe form of the dots claim.** Needed: pooled means for all six lobes, with and without postcentral, for M5 (a) and (b) and all seeds.
- **Influence of single participants.** Sub-83 dominates the all-format results. Needed: the region claims with sub-83 left out.
- **Influence of the epileptogenic contacts.** Needed: counts, region ranks and top contacts without the `EXCLUDE_CH` list.
- **Figure 4 claims with sounds timed from onset.** Needed: one output line per claim.
- **Trial rejection.** Only 9 of 2,191 trials are rejected, at thresholds of 1.3 to 8 mV. Needed: the distribution of peak-to-peak amplitudes per participant. The paper gives no rejection count to compare with.
- **Clock offsets for sub-72, 73, 78, 79, 82 and 83.** These have no photodiode sample in the behaviour table. The auditory response supports them only to roughly 0.1 to 0.3 s. Needed: the spread of photodiode steps per trial.
- **Files not supplied.** `docs/protocol.md`, `docs/archives/` and `questions/rockhill-2024.yaml` were not in my directory. I could not check the notebook's statement that a reader confirmed time zero.
- **The published figures.** They were not supplied, so contact names and region colours could not be compared.
