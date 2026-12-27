## 1. Outcomes and assumptions

The claims file has 25 claims and the attempt record has 25 outcomes: 21 reproduced, 2 partially reproduced, 2 not reproduced. **I agree with all 25 as stated.** Three need a qualification:

- **homogeneity-bootstrap (partially reproduced).** This holds only for the paired test on 31 channels under readings iv and v, for the paired test on 29 channels under iv, or for any two-sample test.
  - With the paired test, readings i and ii miss S4, and iii gives three hits. By the criterion these are all not reproduced (cell 46).
  - The outcome therefore depends on the filter as well as the test. The Summary and README label says only "assumed test".
- **fig7a-em-dichotomous (reproduced).** I now agree, conditionally.
  - I re-checked Kindermans et al. 2012. It lists "Normalization of each EEG channel to zero mean and unit variance", then the bias term, and says the EEG is processed character by character.
  - The adopted features are not one of the claims file's two readings. Its best-supported reading (b) gives 1 of 5 seeds, and its reading (a) gives 5 of 5 (cell 89).
  - The margin is thin: two of the five seeds have exactly 4 sentences below 70%, the minimum allowed.
- **fig3-n150 (reproduced).** Only reading v passes. The authors' own epochs also fall within tolerance (-8.75 uV, 153.9 ms, cell 39), which supports the outcome independently of v.

**Assumptions (`assumed: true`, 9 outcomes)**

| Assumption | Outcomes | Stated | Reasonable |
|---|---|---|---|
| Filter reading v | fig3-n150, fig3-p300, fig4-s11, fig5ab, fig5c, s11-low-snr | Yes | Yes. It matches the authors' epochs best of the five readings in all 13 subjects (cell 39), but is not shown to be the paper's filter |
| Paired test, 31 channels, reading v | homogeneity-bootstrap | Yes, but the outcomes under i, ii and iii are not named | Yes |
| Scoring on the epochs so far | fig7a-llp-steady-improvement | Yes | Yes. Under v the whole-sentence scoring also passes (lowest 50.1%) |
| EM normalisation and tie rule | fig7a-em-dichotomous | Yes. The record does not say that the features, not the continuous signal, are normalised; `llp.py` does | Yes |

The outcomes without the flag do not change across the filter readings. I found no place where the claims file misreads the paper's text. I could not check its figure readings.

## 2. Sentences against the outputs

**Not supported, or contradicted**

1. **Cell 40:** "Subject by subject their AUC is closest to Table 1 (0.11 points on average, 0.35 for reading v), but their N150 is not (0.80 uV on average, 0.84 for v)."
   - Cell 39 shows 0.80 is the smallest N150 amplitude difference of all rows, so the authors' epochs are closest there too. The difference is systematic, not larger.
2. **Record, fig2-llp-above-chance:** "51.9 to 52.6% over the four readings and five seeds".
   - Cell 12 includes 52.84, so the range is 51.9 to 52.8%.
3. **Record, homogeneity-bootstrap:** "With 29 channels S2 non-target (p = 0.0013)".
   - Cell 46 shows that this test is significant but prints p-values for 31 channels only. The value 0.0013 appears nowhere.
4. **Cell 0:** "the outcome under i is given wherever it differs."
   - It is not given for homogeneity-bootstrap. Neither cell 47 nor the record says that i is not reproduced there.
5. **Cell 9:** "Without the two runs affected".
   - Cell 7 shows the flat O1 epochs in run 4 only (characters 24 to 28). No output shows run 3 affected.

**Overstated or incomplete**

6. **Cell 47:** "so the filter does not explain the difference from the paper."
   - Cell 40 says the deposited epochs are not exactly what Table 1 was computed from. The outputs support only "no filter tried here explains it".
7. **Cell 47 and record, permutation check.** Both name S2 non-target as surviving. Neither mentions that S7 non-target is also significant by permutation in 2 of 5 seeds (cell 46).
   - The equal-count check also tests fewer epochs, so part of the lost significance may be lost power. This is not said.
8. **Cell 9:** "Table 1's values for S6 therefore appear to rest on misaligned epochs."
   - The AUC supports this. The P300 latency does not: 250 ms in the authors' epochs, 470 in Table 1 and 480 here (cells 33, 39). Finding 6 has the same gap. The sentence should be limited to the AUC.
9. **Record, filter deviation (repeated):** "The authors' own epochs … have 6.0% of their power (1 to 13 Hz) above 8 Hz, where a stop band from 8 Hz leaves 0.0 to 0.1%."
   - Cell 8 measured this in S6 only. Adopted reading v leaves just 0.8%, which is not mentioned.
10. **Finding 14:** "in 5 of 5 seeds with the normalisation and in 1 of 5 without it".
    - Without normalisation and without the bias term it is also 5 of 5 (cell 89).
11. **Cell 90:** "so the late starts go with low signal as well as with the initialisation."
    - Subjects are printed for the first seed only: one sentence of S8 and three of S11.
12. **Cell 87:** "touch 50% or less early on."
    - The counts are right, but when this happens is not printed.
13. **Cell 50:** "In other subjects some non-target correlations are lower".
    - One target correlation is also below 0.9 (S9 at Cz, 0.893, cell 49).
14. **Summary and finding 7:** "about 0.5 to 13 Hz".
    - No output prints this. I computed it from the "dep" parameters and it is right at -6 dB (0.47 to 13.3 Hz).

The other "Result:" conclusions, the Summary, the README and the remaining notes match the outputs, apart from the "assumed test" label in section 1.

**My round-1 reasons.** All 25 are in the record, close to my wording and with the correct agree or disagree flag. Relevant problems are merged into the reasons in shortened form. Two parts of problem 1 are missing: that v was adopted over the claims file's best-supported reading i, and that v is -6 dB at 0.5 and 8 Hz. Problems 5 and 9 have no entry, but neither affects a conclusion and the record covers both elsewhere.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. Filter choice | Resolved as disclosure. The dependence is stated and the authors' epochs are compared for all 13 subjects. The true filter remains open |
| 2. EM features | Resolved. Normalisation is per channel, centred, and uses no later epochs |
| 3. Unequal counts in the homogeneity test | Resolved, apart from items 6 and 7 above. On synthetic data the new function's t agrees with the test as written. The measured false-rejection rates (1.7% and 11.1%) replace my synthetic 67% |
| 4. Simulation inputs | Resolved as far as the files allow. The missing channel and the EOG regression remain unknown |
| 5. Mixed online outcomes | Resolved; stated |
| 6. fig5c in one sentence of three | Resolved; stated |
| 7. S6 markers | Resolved, apart from item 8 above |
| 8. Label of the S11 p-value | Resolved (cell 73) |
| 9. Stimulus asynchrony | Resolved; reported |
| fig6b-post-hoc outcome | Resolved; now not reproduced. The authors' own epochs also give 8 subjects (cell 76) |

**What remains and bears on a conclusion**

- homogeneity-bootstrap: state that it is not reproduced under i, ii and iii with the paired test, and add the filter to the label.
- fig3-n150 and fig3-p300: these still depend on an unconfirmed filter.
- fig7a-em-dichotomous: this still depends on the normalisation, or on omitting the bias term.
- fig2-visual-better-than-auditory: the cause of the low P2 and P3 values is unknown.

Items 1 to 3 and 5 are text corrections that change no outcome.

## 4. Critical findings

**No finding is rated `critical`.** The record has 15 findings: 3 major, 4 minor and 8 without a severity. None gives `versions` or `fixed_in`.

I would not raise any finding about this dataset to critical. The missing optical markers (3), the undescribed codes (1), the missing online outcomes (2) and the clipped channels (12) can all be seen in the files.

Finding 6 (four S6 runs cut 60 ms early in the authors' epochs) is the kind of silent timing error that would be critical for record 192684. Cell 8 shows the shift: the best match is at 60 ms in those runs and at 0 ms in the others. The finding correctly says the problem is not in the dataset tested here, so leaving it unrated is acceptable.
