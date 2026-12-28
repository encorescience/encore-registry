## 1. Outcomes and assumptions

The claims file and the attempt record both hold 20 claims and 20 outcomes. I agree with all 20 outcomes. I checked them against the printed outputs, and did not re-run any notebook. Cells are in `reproduce_hartoyo_2020` (R), `best_fits_five_subjects` (B) and `choice_of_lambda` (L).

| Claim | Outcome in the record | Agree | Evidence |
|---|---|---|---|
| link-spectra | reproduced | yes | R10: 82 of 82 within 10%, largest spectral difference 2.5e-16 |
| fig1-djs-values | reproduced | yes | R13: all five match to four decimals |
| fig1-degrees-of-blocking | reproduced | yes | R16: 1.02, 0.65, 0.30; both readings pass |
| figa-variability | reproduced | yes | R19: 0.00898 to 0.3119 |
| djs-tracks-alpha-blocking | reproduced | yes | R22: rho 0.975, p 5.1e-54 |
| fig2-good-fits | not_reproduced | yes, borderline | B7: pooled 0.49; reading (a) holds in 3 of 5 seeds |
| fig3-pei-distributions | not_reproduced | yes | B10: falls from 0.0327 to 0.0232; p_ee is largest |
| fig3-other-distributions | not_reproduced | yes | B13: p_ee 0.0249 exceeds p_ei 0.0218 |
| fig4-pei-slope | partially_reproduced | yes | R33: 0.098 ± 0.037, rho 0.56 |
| fig4-no-response | not_reproduced | yes | R36: Gamma_e -0.040 against a limit of 0.0098 |
| fig4-pee-weak-trend | partially_reproduced | yes | R39: -0.101 ± 0.031; (a) holds, (b) fails |
| fig4-pei-dominant | not_reproduced | yes | R42: exceeds 5 of 8; 0 of 3 expected slopes match |
| figb-unregularized | reproduced | yes | R45: 9 of 9 for every seed |
| figb-slopes | partially_reproduced | yes | R48: 7 of 9 |
| figc-manhattan-distance | partially_reproduced | yes | R51: 0.538 ± 0.033, rho 0.91 |
| figd-optimal-lambda | reproduced | yes, near a tie under (b) | L6 and L8: 0.1 under both readings |
| fig5-pei-most-sensitive | not_reproduced | yes | B16: p_ee largest under both readings |
| fig5-pee-reversed | not_reproduced | yes | B19: 0.227 against 0.206 |
| fig5-gamma-frequency | reproduced | yes, fragile | B22: 2 of 5 seeds reproduce it |
| gamma-i-identifiable-eyes-open | partially_reproduced | yes, by judgement | B25: (b) holds, (a) fails |

**Assumptions**
- Only gamma-i-identifiable-eyes-open has `assumed: true`. The assumption, the swarm of ref 33, is stated and reasonable, because the sentence tested refers to that study.
- The outcome depends on it. With the 2020 swarm, B25 prints "both readings: True" for all five seeds, so the criterion as written would give reproduced. The notes give the numbers and call the margin too small, but do not say this. The margin is the author's addition, not the criterion's. I agree with the judgement.
- The rule that skips unstable perturbed fits is now stated and reasonable. The own-seed outcomes do not rest on it, so they need no `assumed` flag.
- The reading of "that" in fig3-other-distributions is stated, with the alternative outcome (partial).

**Claims file against the paper:** I found no misreading. It uses the gamma and Gamma labels as Fig 4 and Fig B print them, which conflict with the authors' code (section 3).

## 2. Sentences the outputs do not support

**Affecting how a conclusion reads**

1. **Record, deviations of nine outcomes:** "The ref 33 swarm is run as a variant."
   - This is false for fig2-good-fits, fig3-pei-distributions, fig3-other-distributions, figb-unregularized, figb-slopes, figd-optimal-lambda and the three fig5 claims.
   - R27 runs that swarm for joint fits only at lambda 0.1 on the 82 subjects. It is used in R33, R36, R39, R42 and R51. B and L never run it for joint fits.
2. **Record, figb-slopes, and R49:** "The outcome is partial only because of the labels" / "So the outcome is partial only because of the labels."
   - This is true for the own seed. In R48, seeds +1000 and +2000 reach only 8 of 9 with the code's labels and stay partial, because eta is also outside tolerance.
   - Neither text says so.
3. **Record, fig2-good-fits:** "so the statement's part on good fits holds."
   - The criterion asks for the share of bins with the data between the quantiles, as a non-decisive number. B7 prints 0.48 pooled, and 0.25 to 0.68 by spectrum.
   - The note and B8 leave this out and cite only the correlation. The paper gives no limit, so "holds" is not established.
4. **R37 and the R55 table, fig4-no-response with the code's penalty:** "the claim is reproduced" / "Reproduced".
   - R36 supports this for the present draw, from 100 fits per subject.
   - The record's own round-1 response says the first draw gave not reproduced (Gamma_e -0.055, now -0.014). R37, R55 and the outcome notes do not mention that instability.
   - "Seven outcomes change" (README, R55) therefore depends on the draw.

**Affecting a finding or minor wording**

5. **Record, finding 1:** "The paper's spectra are not affected."
   - No output shows this. R5 puts the earliest zero at 59.5 s, inside the 60 s used. From the tail lengths, that must be one of the five 60 s runs in R3.
   - Three of those five (S014R01, S097R02, S109R01) belong to the 82 subjects. The notebook does not print which run it is. Any effect would be small.
6. **Record, finding 2, and R55:** "a range of 4096 in place of 8092 microvolts" / "a header range of 4096 in place of 8092 microvolts".
   - R3 and R6 print the digital range (`dmin`, `dmax` in `alphafit.py:101`), which is not in microvolts. The physical range is not printed.
7. **R55:** "The swarm is that of the 2020 code; that of ref 33 is a variant." For gamma-i-identifiable-eyes-open it is the reverse (B25, B26).
8. **README:** "The outcomes marked seed sensitive rest on the best fits of one or five subjects." The two fig3 claims rest on the 100 kept fits of each subject (B10, B13). R55 words this correctly.
9. **README run times:** "About 55 minutes", "About 35 minutes" and "About 55 minutes". The outputs print 45.2 (R56), 29.5 (B27) and 47.4 (L9).
10. **"The claim's own seed" (B8, B11, B14, B17, B20, B23):** the fits use the seed of fig4-pei-slope. The B0 header and the record disclose this. The deviation "the draws of the slope use the claim's own seed" does not apply to the claims in B or L, which compute no slope.
11. **B26:** "where the model has to imitate a falling spectrum with no alpha peak" is an explanation that no output tests.

All other numbers in the Result conclusions, Summary, README and notes match the outputs.

**My round-1 reasons:** 19 of 20 are verbatim. For figd-optimal-lambda, the words "Reproduced, under reading (a) only" were moved from my outcome column into the reason, which is faithful. I cannot check the first-run numbers in the responses that my round-1 report does not contain.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. Penalty | Resolved. The code's penalty is shown beside each regularized outcome in R55. See item 4 above. |
| 2. Exchanged labels | Resolved as reporting, and put to a reader. The questions file was not supplied to me. |
| 3. Lambda scan, reading (b) | Resolved for the own seed: 1000 seeds at 0.5 give 0.002293 against 0.002262 (L8). |
| 4. "100 seeds" wording | Resolved (L5, record). |
| 5. Swarm for gamma_i | Resolved: five seeds each (B25). |
| 6. Fewer fits than [F] | Resolved as disclosure; pooled slope 0.100 (R33). |
| 7. Unequal seed comparisons | Resolved: 1000 fits for every seed and for the code's penalty (B5). |
| 8. Unstable fits | Resolved: stated as an assumption (B17). |
| 9. Identical readings | Resolved (R7, R11). |
| 10. Engine against reference | Resolved: 2 of 2045 valid sets differ, and 2.4e-08 at the deposited best fits (R25). |

**What remains that bears on a conclusion**
- **figd-optimal-lambda, reading (b):** the result is a near tie, and the record says so. Two details make 0.5 look slightly less likely to pass than it is.
  - Ten subjects were fixed as above the limit using the best of only 200 unregularized fits (L8). This is a heuristic, not a bound.
  - The resamples in L9 can never find a better fit than those already found, so 11% is probably an underestimate.
- **figb-slopes and fig4-no-response:** both depend on the label question. With the code's labels, figb-slopes would be reproduced for the own seed. fig4-no-response would still fail (gamma_e -0.0106 against 0.0098), and would also fail with the code's penalty and the ref 33 swarm (R36). The notes omit those last two.
- **Seed-sensitive outcomes:** fig2-good-fits and the fig3 and fig5 claims turn on one seed. For fig5-pei-most-sensitive, four of five seeds reproduce the paper. One of them, +1000, does so with its second-lowest-cost fit under the skip rule (B16), and the README and R55 do not say this.
- **Size of the ref 33 variant:** it has 40 fits per subject with 4 kept (R27). No text states this, although the fig4 notes cite the variant.

## 4. Critical findings

No finding is rated `critical`. Findings 1 and 2 are rated `minor`; findings 3 to 8 concern the paper, its code or its methods and have no severity. None gives `versions` or `fixed_in`.

- **Finding 1 (zero tails):** R5 shows the counts, the 0.80 s median and the 59.5 s earliest zero. `minor` is right, since the zeros are evident in the signal. The last sentence is unsupported (item 5).
- **Finding 2 (subject 89):** R6 shows the T1 annotations, the 4096 range and the smallest amplitude (SD 8.4 against a median of 41.7). R3 shows that all other runs are T0 only. `minor` is right, because the header and annotations reveal the problem. The unit is wrong (item 6).

I see no finding that should be raised to `critical`.
