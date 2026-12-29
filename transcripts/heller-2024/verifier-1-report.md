## A. Outcomes

`docs/protocol.md` and `docs/archives/` were not in my materials, so I applied the claims file's criteria directly. For a positive claim with open readings, I count it as reproduced if it holds under a reading the claims file allows, and I say when it depends on that reading. Medians are over the notebook's five seeds. "z" is D3 reading (a), z-scored. "Raw" is D3 reading (b), spike counts.

| Claim | Outcome | Reason |
|---|---|---|
| fig1b-psychometric-dependence | reproduced | Means over animals rise 0.146, 0.334, 0.594, 0.858. Inf dB is highest and above 0 in all four animals (cell 15). The -10 dB point rests on two animals; those two alone also rise at each step. |
| fig2bc-a1-discriminable-neurons | not_reproduced | Reading (a) gives 137–142 passive (limit 135.3) and 143–145 active (limit 127.6). Reading (b) fractions of about 0.30 and 0.31 are also out. Only the code variant fits (claim seed 127 and 119) (cell 19). |
| fig2s2-dpeg-discriminable-neurons | not_reproduced | Active is 142–153 under both readings (limit 127.6). Passive has a median of 114 (limit 113.3), just out. The code variant fits (cell 21). |
| fig2d-a1-dprime-change | not_reproduced | 52–54 of 481 against 40±4; reading (b) is 0.116 against 0.083. The code variant gives 37–41 (cell 23). |
| fig2e-dpeg-dprime-change | not_reproduced | 57–64 of 377 against 33±3.3. The code variant gives 29–36 (cell 25). |
| fig2de-bidirectional | reproduced | Both directions occur in both areas (cell 27). This is weak evidence: decreases (A1 11–17, dPEG 11–15) are close to the 12 and 9 expected by chance. |
| fig3bc-a1-general-enhancement | reproduced | All three categories hold under z (a), z (b) and raw (a). Under raw (b), D vs. D fails (p = 0.054–0.081) (cell 31). |
| fig3c-a1-not-selective | reproduced | z: T vs. C against T vs. T has median p = 0.61; against D vs. D, 0.14 (cell 33). With hit and correct reject trials only, the second becomes significant (p = 0.023). |
| fig3c-a1-distractor-smaller-than-target | reproduced, borderline | Direction is right throughout. Raw median p = 0.043; z median p = 0.060 (cell 35). Significance changes with the subsampling seed. |
| fig3e-dpeg-target-catch-enhanced | reproduced | Holds for both D3 readings, both criteria and all seeds (cell 37). |
| fig3f-dpeg-selective-enhancement | reproduced, raw only | Raw: both comparisons have median p = 0.016. z: only D vs. D holds (0.034); T vs. T is 0.077, which alone would be partial (cell 39). |
| fig3s2-dpeg-selective-without-pupil-correction | reproduced, raw only | Raw median p = 0.009 and 0.012. Under z neither holds (0.064 and 0.23) (cell 41). |
| fig3s2-a1-not-selective-without-pupil-correction | reproduced | All z tests have p ≥ 0.14 across seeds (cell 43). |
| fig3s2-larger-gain-without-pupil-correction | reproduced | Every category is larger without correction, in both areas, for all seeds and scalings (cell 45). |
| fig3s1a-pupil-larger-active | reproduced | 0.584 against 0.461, p = 5e-8; the 4 s reading agrees (cell 50). |
| fig3s1b-baseline-pupil-outcome | reproduced | Miss 0.543 < hit 0.581 < false alarm 0.603, p = 2.8e-5 and 2.1e-6. Hit against correct reject p = 0.39 (cell 52). |
| fig3s1c-evoked-pupil-outcome | reproduced | Hit 0.074 exceeds miss 0.036 and false alarm 0.046, p = 5.6e-5 and 9.9e-6. Hit against correct reject p = 0.35 (cell 54). |
| fig4-dpeg-behavior-correlation | reproduced | r = 0.45 (z) and 0.48 (raw), above the null for all seeds (cell 58). It fails with pupil correction and raw counts. n = 40, not 44. |
| fig4-a1-no-behavior-correlation | reproduced | z: r = 0.11–0.24, never above the 97.5th percentile (cell 60). The recomputed-behavior variant contradicts this (r = 0.46), but see B3. |
| fig4s1-choice-above-chance | reproduced by the criterion only | Every window is above 0.5 in both areas (cell 65). The 0.5 chance level is wrong for this estimator; see B1. |
| fig4s1-choice-early-late-same | reproduced | Median p = 0.088 (A1) and 0.58 (dPEG) (cell 67). A1 is fragile: late is higher by 0.047, and one seed gives p = 0.047. |
| fig5s1a-loading-similarity | partially_reproduced | dPEG p = 0.009. A1 has the right direction but p = 0.099. A1 is significant only with targets included (cell 71). |
| fig5s1bc-dimensionality-shared-variance-unchanged | reproduced | The four main p-values are 0.25, 1.0, 0.67 and 0.68 (cell 73). The dimensionality test has little power: 242 of 270 models have one factor. |
| fig5b-a1-alignment-increases | not_reproduced | Reading (a) p = 0.196; reading (b) p = 0.11–0.20 (cell 76). |
| fig5b-dpeg-alignment-unchanged | reproduced, very marginal | p = 0.052, with alignment falling from 0.376 to 0.226; over pairs p = 0.002 (cell 78). Passive alignment is not lower than in A1 (0.333), so "low" is not supported. |
| fig5cd-dpeg-gain-sufficient | partially_reproduced | Raw: condition 1 holds in all seeds, condition 2 in two of five. z: neither holds in four of five seeds (cell 82). The code variant S1 reproduces it. |
| fig5d-only-null-model-worse | not_reproduced | Under the Methods' models the outcome is "fails" in both areas, both scalings and all seeds, because gain only also differs from shared variance (cell 84). S1 mostly holds, except in dPEG raw. |
| fig5s2-a1-covariability-improves-prediction | reproduced | r rises at each step and all three models differ, in both scalings and all seeds (cell 86). |
| fig5s2-dpeg-covariability-no-improvement | not_reproduced | Independent variance differs from shared variance in every main run (z r = 0.54 against 0.94) (cell 88). S1 gives the paper's result under z. |
| fig5s2a-a1-mean-gain-without-covariability | reproduced | Shared minus independent is +0.009 (z), p = 0.10–0.35 (cell 90). |
| choice-gain-sufficient | blocked (methods_underspecified) | The readings disagree in both areas: (a) fails (p ≤ 0.001), (b) holds in all seeds (cell 93). The paper gives no measure to choose between them. |

**Totals:** 21 reproduced, 2 partially_reproduced, 7 not_reproduced, 1 blocked (31 claims).

**Blocked claim and the archive.** Dryad version 307094 lists two files, `elife2024.zip` and `README.md`, and the digests match cell 0. Hit and miss trials are present, so this is not a data gap. The claim can be computed, and cell 93 does so.

## B. Problems

1. **[affects a conclusion]** `choice_plane` / `choice_probability`, cell 65: leakage between training and test data.
   - The dDR plane is found from all trials, including the held-out one. This follows the authors' script, but it makes 0.5 the wrong chance level.
   - On Poisson noise with no choice signal (20 hits, 12 misses), I got a mean choice probability of 0.65, 0.77 and 0.84 for 10, 30 and 60 neurons. With the plane taken from other trials I got 0.50.
   - The notebook's own shuffle before the plane is found gives 0.705 against 0.736 in A1 (p = 0.005) and 0.709 against 0.728 in dPEG (p = 0.083).
   - "Well above chance" is therefore not shown, and dPEG is not significant for the claim seed. The script-style shuffle (0.50) hides this. Any "reproduced" must carry this caveat.

2. **[affects a conclusion]** Cells 69–90: duplicate units are not removed from the factor analysis.
   - Cell 6 finds nine duplicate pairs (five A1, four dPEG). They are dropped as a variant only for single neurons and decoding.
   - A near-identical pair can capture the first factor. In my synthetic one-factor data, one pair raised the squared weight on those two units from 0.08 to 0.36.
   - Loading similarity, alignment and the simulations all use these fits. The A1 loading result (p = 0.099) and the dPEG alignment result (p = 0.052) are close enough to change.

3. **[does not affect a conclusion]** `load_site`, used by `behavior_from_trials`: catch trials can be mislabeled.
   - The Methods say every catch trial ends with a pure-tone reminder target. `tars` is sorted with the catch first, so a later `TAR_…InfdB` epoch overwrites the catch label. The authors' loader keeps the catch.
   - If the reminders are in the epoch table, the recomputed false alarm rates are wrong. The recomputed-behavior variants in cells 58 and 60, including the A1 r = 0.46, should not be used as evidence until this is fixed.
   - The main results use deposited d-prime and are not touched.

4. **[does not affect a conclusion]** Cells 19 and 21: the variant using the Methods' z-scored d-prime reports only medians and a correlation, not counts of significant neurons. All four Figure 2 counts miss their tolerance, so the paper's stated definition should have been counted too.

5. **[does not affect a conclusion]** Cells 19–25: the count mismatch comes from Methods against code, not from the data. `neuron_tests` matches the deposited d-primes to 3e-15, and the deposited table gives 128/119/37 (A1) and 103/116/31 (dPEG). The conclusion should say so.

6. **[does not affect a conclusion]** Cell 0 against cell 93: the claim is labeled "Blocked" but is fully run under both readings. Reading (a) is also uninformative. The simulated values use 2000 draws per class, and even the shared variance model exceeds the recorded value by 0.08–0.10.

7. **[does not affect a conclusion]** `alignment`, cells 76 and 78: the exact `fig5b.py` combination is never run. That is the active axis for both states, projected on the plane, with catch uncorrected, the first listed factor and pairs as samples. The paper's p < 0.001 is therefore not traced.

8. **[does not affect a conclusion]** Seeds: the claims file says the median over seeds is used, but most cells lead with the claim seed. The two differ for fig3c-a1-distractor-smaller-than-target under z (0.054 against 0.060) and for fig2s2 passive (113 in, 114 out).

9. **[does not affect a conclusion]** Sample sizes: 36 pupil sites against 39, and 40 dPEG pairs against 44. The first is printed in cell 10. The second is never discussed, though the authors' cached decoding also gives 40.

10. **[does not affect a conclusion]** Claims file: I found no misreading that changes an outcome, and all quotes match the paper. Two omissions matter: the reminder target after each catch (B3), and that shuffling after the plane is found does not correct for the leakage (B1).

**Checks that passed:**
- `loo_choice` equals a brute-force version exactly.
- `dprime` recovers a known value (1.01 for 1).
- The Methods null gives false positive rates of about 5–7% on matched data.
- Recomputed decoding correlates at 0.995 or more with the cached results.

## C. What I could not check

- **Raw data:** I did not open it, as instructed. Loading, epoch alignment and the 0.75 s pupil shift rest on the printed checks.
- **Protocol rules:** I could not see how the protocol combines conflicting readings. This matters most for fig3f, fig3s2-dpeg, fig3c-a1-distractor-smaller-than-target and fig5cd.
- **Duplicates in the factor analysis:** cells 71–90 rerun without the duplicate units would settle B2.
- **Reminder targets:** the number of trials holding both a catch and a target epoch, by outcome, with `n_target` and `n_catch` per site, would settle B3.
- **Choice above true chance:** choice probability with the plane refitted without the held-out trial would settle B1.
- **Trial start:** a printout confirming that the first distractor begins at the start of each trial would verify the "early" windows.
- **Figure 2 variant:** counts of significant neurons under the z-scored d-prime.
- **Figure 5B:** the p-value from the exact `fig5b.py` combination.
