# Verifier report, round 2: Fuentes-Guerra Toral et al. (2026)

I read both notebooks' code and printed outputs, both helper modules, the claims file, the README, the attempt record and the paper's text. I did not download data or re-run anything. Cells are numbered from 0, `B` for `behaviour.ipynb` and `E` for `eeg.ipynb`.

## 1. Outcomes

I agree with all 13 stated outcomes.

| Claim | Stated outcome | Agree | Basis |
|---|---|---|---|
| `behaviour-eeg-link` | reproduced | yes | 804 trials in all 25; lowest agreement 0.995 (E[9]) |
| `fig2ab-rt-cueing-effect` | reproduced | yes | 676.8, 714.9 and −38.10 ms; χ² = 23.09 (B[6], B[7]) |
| `fig2cd-accuracy-no-cueing-effect` | reproduced | yes, fragile | p = 0.0575; all values within tolerance (B[10]) |
| `accuracy-bayes-factor` | partially reproduced | yes | 0.0514 under (a), 2.0e119 under (b) (B[13]) |
| `fig2ef-drift-rate` | reproduced | yes, **changed from my round 1** | See below |
| `table1-hddm-model-selection` | partially reproduced | yes | Model 2 is highest by 254 to 256; no DIC within 10% (B[23]) |
| `fig3a-animacy-decoding` | partially reproduced | yes, close | 168 to 520 ms; all five seeds partial (E[19]) |
| `fig3a-preprobe-decoding` | not reproduced | yes, borderline | p = 0.0703; all five seeds above 0.05 (E[25]) |
| `suppl-decoding-by-cue-side` | partially reproduced | yes | Three clusters; none of 100 draws within both tolerances (E[28]) |
| `suppl-preprobe-decoding-by-cue-side` | reproduced | yes, seed-dependent | p = 0.0332; 79% of 100 draws significant (E[31]) |
| `fig3b-searchlight-posterior` | reproduced | yes | Both parts hold in every run (E[34]) |
| `fig4b-early-congruency-erp` | reproduced | yes | 136 to 276 ms, p = 0.0165 (E[38]) |
| `fig4b-late-congruency-erp` | reproduced | yes | 544 to 768 ms, p = 0.0070 (E[41]) |

**Drift rate.**
- The criterion requires R-hat below 1.05. HDDM's own sampler reaches 1.11 (B[16]). The new chains print a largest value of 1.05 with none above 1.05 (B[18]).
- I read the added joint moves (`_jump_subjects`). The proposal is fixed, its density ratio is included and the Jacobian is right, so they leave the posterior unchanged.
- The result, −0.3368, is within both tolerances, by 0.004 for the narrower one.
- The sampler was changed after the first outcome was known. The record says so and gives the other result (0.345, partial).

**Assumptions.**
- All seven EEG claims carry `assumed: true`. The eye-component rule, the two rejection rules and Picard are stated and reasonable.
- `fig3b-searchlight-posterior` also rests on the claims file's own measure of "predominantly posterior". The claims file asks for that gap to be recorded as a deviation. It appears only as a question in the notes, so it should be added to `deviations`.
- `seed_sensitive: true` is set only for `suppl-preprobe-decoding-by-cue-side`. It also fits `fig3a-animacy-decoding` (47% of draws reproduce it) and `fig3a-preprobe-decoding` (39% significant).

**Claims file.** Every quote matches the paper's text, and I found no misreading.

## 2. Sentences the outputs do not support

**Bearing on how a conclusion is read**

1. Attempt record, drift response: "With converged chains the 1.2 s cut-off no longer decides it (0.337 with those trials kept)". Those chains are not converged: R-hat reaches 1.45 (B[19], B[25]). Only the coefficient is stable (1.005).
2. Same response: "The converged chains (no R-hat above 1.05) give 0.337 … under five seeds". Only the claim's seed meets that. The other four reach 1.11 to 1.28 (B[19]). The claim's notes and B[21] say this correctly.
3. B[26], "Model 2 has not converged there", and the matching record note. Models 1 and 3 have not converged either: their largest R-hats are 1.15 and 1.39 (B[25]).
4. Record, `suppl-decoding-by-cue-side`: "Decoding within each side holds", and README: "Decoding holds within each cue side". Only the average of the two sides is tested (E[28]). No output shows either side alone.
5. B[8]: "so the paper's 31.21 comes from lme4's estimate of the standard error and not from the trials". No output shows this. With the practice trials χ² is still 22.43 (B[7]), so the gap is unexplained.
6. README and B[27]: with the practice trials the paper's "trial numbers, means and BICs are recovered".
   - The accuracy BIC is recovered exactly. The RT BIC is 162,864.3 against 162,866.42 (B[7]).
   - The paper reports no trial number. The 12,708 to 12,736 range is inferred from its AIC and BIC. Finding 9's "the paper's 12,720 correct trials" has the same fault.
7. README: "each behavioural claim shows both" (with and without practice trials). For Table 1, only model 2 was fitted with them (B[19]), so the model comparison is not shown.
8. Finding 5: the decoding start is "128 to 236 ms" and the preprobe test "comes close to 0.05 under some rules". The stricter first rejection gives 124 ms (E[20]) and p = 0.027 (E[25]), which is below 0.05.

**An omission that matters**

The paper says the practice block was "without retro-cues". The practice trials therefore had no cue to be congruent or incongruent with. This is the strongest reason to leave them out, and it makes finding 9 more serious. Neither the notebook nor the record mentions it.

**Record notes that do not match this run's printed values**

They look like values from an earlier run. No outcome changes.

| Claim | Record | Printed |
|---|---|---|
| `fig3a-animacy-decoding` | 48% of draws (also in the response); t = 3.57 | 47% (E[21]); 3.56 (E[20]) |
| `fig3a-preprobe-decoding` | t = 1.896, p = 0.0701; 1.754, 0.0922 | 1.894, 0.0703; 1.752, 0.0925 (E[25]) |
| same, seeds and z 10 | 0.124, 0.100; 0.101 | 0.1246, 0.1008; 0.1017 |
| `suppl-decoding-by-cue-side` | p = 0.0076, 0.0275 | 0.0075, 0.0274 (E[28]) |
| `suppl-preprobe-decoding-by-cue-side` | p = 0.0331, 0.0402 | 0.0332, 0.0401 (E[31]) |
| `fig3b-searchlight-posterior` | 1.595, p = 0.034; range 1.468 to 1.745, other up to 0.580; p = 0.086, 0.235 | 1.592, 0.035; 1.466 to 1.742, 0.579; 0.087, 0.237 (E[34]) |
| `fig4b-late-congruency-erp` | p = 0.0069 | 0.0070 (E[41]) |

**Smaller points**
- E[26] gives the seeds' p as "0.070 to 0.124"; the largest is 0.1246.
- E[32], "Other components give p of 0.035 to 0.050", is true of the smoothed curves only. Unsmoothed, the 0.3 eye threshold gives p = 0.062 (E[31]). The smoothed 0.0500 sits on the boundary and cannot be judged as printed.
- README run times are "about forty minutes" and "about twenty-five minutes, most of it reading the recordings". The cell timestamps give about 24 and 12 minutes, with 5.5 minutes for reading (E[12]).
- B[0] and the record say the code agreed with real HDDM and lme4 fits outside the notebook. No output shows this.

The other "**Result:" sentences and both Summary tables match the outputs.

**My round-1 reasons in the record.** They are given in my words, shortened, with two faults:
- Under `table1-hddm-model-selection`, "(C3) Whether the outcome holds with the 1.2 s trials kept" was written about the drift outcome, not Table 1.
- Under `fig2ef-drift-rate`, Problem 2 leaves out its main content: keeping those trials gave −0.330, which would have counted as reproduced.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. Drift models do not converge | Resolved for the main fits of all three models (B[18], B[23]) |
| 2. 1.2 s cut-off | Partly resolved; all three models were run, none converged |
| 3. Trials differ from the paper's | Resolved: practice trials of participants 31 to 35 |
| 4. Fragile accuracy null | Resolved: stated plainly, and the invalid variant is gone |
| 5. Dependence on the rejection rule | Reported fully; cannot be removed without the authors' lists |
| 6. Readings not run | Resolved, except no first rejection (explained) and the searchlight under the stricter one (stated) |
| 7. Model 1 undercuts the drift claim | Resolved: stated with both claims |
| 8. RT model unchecked against R | Partly resolved: the AIC is within 2.1 of the paper's, but χ² is not matched |
| 9. Catch coding, sub-05 | Resolved (E[9]) |
| 10. Noisy channels, sub-28 | Resolved (E[11], E[12]) |
| C5. Share of significant draws | Resolved (E[31]) |

**What remains that bears on a conclusion**
- **`fig2ef-drift-rate`:** the outcome depends on the sampler and lies 0.004 inside the bound.
- **`table1-hddm-model-selection`:** the order of the DICs reverses when the 1.2 s trials are kept, in fits that did not converge. The gap of about 1,100 from the paper's DICs is unexplained.
- **`fig3a-animacy-decoding` and `fig3a-preprobe-decoding`:** both outcomes are those of the claim's seed. Curves averaged over 100 draws would give "reproduced" for both (128 to 504 ms; p = 0.046 smoothed, though 0.058 unsmoothed). The notes say so, and this should stay visible beside the outcomes.
- **Both ERP claims:** they need the most extreme trials removed. They hold at thresholds from 5 to 15 and fail at 30 and above (E[38]).

## 4. Critical findings

No finding is rated `critical`, and I would not raise any to it. The outputs show no mislabelled, duplicated or misaligned recordings: there are 25 distinct checksums and trigger sequences (E[3]), the trial tables match (E[9]), and cue side is decodable after the cue in all 25 participants (E[16]).

The ratings given are right: `major` for findings 1 and 2, and `minor` for findings 3 and 4. Their cells show what they state, with two notes on finding 1:
- Code 255 occurring three times in every recording is shown in E[3], not in the cell it names (E[5]).
- E[5] finds the word "neutral" in the README or sidecars and does not explain it. A line on where it occurs would close the point.
