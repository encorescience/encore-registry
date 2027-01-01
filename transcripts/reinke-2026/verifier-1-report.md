# Verifier report, round 1: Reinke et al. (2026) on ds007172 1.0.0

I counted from the claims file: 58 claims, made up of 57 paper claims and 1 link claim.

| My outcome | Claims |
|---|---|
| reproduced | 36 (link claim included) |
| partially_reproduced | 16 |
| not_reproduced | 5 |
| blocked | 1 |

I apply each criterion under the first reading of every open detail, as the claims file [O] directs, and with the notebook's first seed. "Readings" and "seeds" below give how many of the 16 readings and 5 seeds share the stated outcome. **†** marks claims where at least three of the five seeds give a different outcome.

## A. Outcomes

| Claim | Outcome | Reason (values are measured / paper) |
|---|---|---|
| task-compliance | blocked, data_missing | No response markers exist in the archive (see the end of this section). |
| fig1-typical-most-common | reproduced | 56.1, 60.2 and 73.5% against 55.1, 63.3 and 74.5%, all above 50%. Readings 16/16. |
| fig1-no-group-difference | reproduced | All three p_adj are 0.718. Readings 16/16. |
| fig1-emotional-faces-female-residuals † | not_reproduced | 42.9/28.6% and 66.7/76.2%, residuals -1.08 and 1.10, so no part holds. The four other seeds give partial. |
| fig1-faces-mixed-male-residual | reproduced | 30.0%, residual -2.06, no other group beyond 2. Marginal: readings 8/16, seeds 3/5. |
| fig1-words-no-residual | reproduced | Largest residual is 1.99 against a limit of 2. Readings only 4/16. |
| fig1-words-typical-two-groups | partially_reproduced | Both shares are within tolerance, but right-handed males have p_adj 0.074. Readings 16/16, seeds 3/5. |
| fig1-no-other-group-above-chance | reproduced | Smallest p_adj is 1.000, against the paper's 50% chance level. Readings 16/16. |
| disc-atypical-majority-groups | partially_reproduced | All shares exceed 50%, but left-handed females are 57.1/71.4%. |
| fig2-tfs-most-common | reproduced | 34.7/36.7%, the most common pattern. Readings 10/16. |
| fig2-pattern-distribution | partially_reproduced | 5 of 7 values are within tolerance. |
| fig2-crowding-common | reproduced | Ranks 2 and 3. Readings 16/16. |
| fig2-rtfs-not-rarest | reproduced | 6.1%, and both split patterns are rarer (4.1 and 3.1%). |
| fig2-two-reversals-not-rarer | reproduced | 26.5 and 32.7%, and the second pattern has two reversals. Readings 9/16. |
| disc-language-faces-same-hemisphere | reproduced | 45.9%. |
| disc-faces-emotional-faces-same-hemisphere | partially_reproduced | 79.6% is within tolerance; 20.4/16.3% is outside. |
| disc-emotional-faces-left | reproduced | 43.9/44.9%. Readings 16/16. |
| fig3-two-handedness-no-difference | reproduced | p 0.238, largest residual 1.95. |
| fig3-tfs-share-two-handedness | reproduced | 38.9/42.6% and 29.5/29.5%. |
| table1-left-no-pattern-difference | reproduced | p 0.164. Readings only 5/16; 11 give p below 0.05. |
| table1-right-rtfs-rarer | reproduced | Omnibus p 0.0008; only the three rTFS pairs are significant. |
| fig4-three-handedness-no-difference | reproduced | p 0.503. Readings 16/16. |
| fig4-tfs-share-three-handedness | partially_reproduced | 2 of 3 values are within tolerance, and the left-hander residual is -1.60. |
| fig4-rtfs-least-common | reproduced | 2.5% and 37.0/40.7%, rarest in all three groups. Readings 7/16. |
| table2-left-no-pattern-difference | reproduced | p 0.133. |
| table2-right-rtfs-rarer † | reproduced | Omnibus p 0.011; the three rTFS pairs are at 0.004 to 0.018. Readings 7/16, seeds 2/5. |
| table2-mixed-tfs-over-rtfs † | partially_reproduced | Omnibus p 0.0497 (exact 0.044), TFS/rTFS p_adj 0.136. Seeds give P, N, R, N, N. |
| disc-right-handers-model-order | partially_reproduced | Values are within tolerance, but 1rFS equals 2rFS (30% each), so the order fails. |
| fig5-sex-no-difference | reproduced | p 0.763. Readings 16/16. |
| fig5-shares-by-sex † | reproduced | 4 of 4 values and all conditions hold. Readings 4/16, seeds 2/5. |
| table3-females-pattern-difference | reproduced | p 0.004, pairs 0.004 and 0.031. Readings 16/16, seeds 3/5. |
| table3-males-pattern-difference † | reproduced | p 0.033, only 2rFS/rTFS survives (0.026). Readings 4/16, seeds 1/5. |
| fig6-males-handedness-no-difference | reproduced | p 0.101. |
| fig6-females-handedness-difference | not_reproduced | p 0.254 against 0.036. All readings and seeds agree. |
| fig6-mixed-females-tfs | partially_reproduced | TFS is 57.1/66.7% with residual 2.11; 1rFS is within tolerance with residual -1.40. |
| fig6-males-tfs-by-handedness | reproduced | 3 of 3 values, residual 2.40. Readings 16/16. |
| fig6-males-2rfs-most-common | reproduced | 46.2 and 50.0%. Readings 6/16. |
| table4-right-males-tfs-over-rtfs † | not_reproduced | Omnibus p 0.070. The other seeds give P, R, R, R. |
| table4-mixed-females-tfs-over-rtfs | reproduced | p 0.0035, TFS/rTFS 0.016. |
| table4-other-groups-no-pattern-difference | reproduced | Smallest p is 0.065; no left-handed male shows rTFS. |
| fig7-males-2rfs-left-crowding | partially_reproduced | Values match, but one right- or mixed-handed male shows another 2rFS pattern. |
| fig7-females-2rfs-left-crowding † | partially_reproduced | One mixed-handed female shows emotional faces and language reversed. Three of five seeds reproduce. |
| fig7-language-reversal-most-common-1rfs † | reproduced | 6 of 6 values and both ranks hold. Seeds 2/5. |
| fig7-males-eight-patterns-no-difference | reproduced | p 0.177. |
| fig7-females-eight-patterns-difference | not_reproduced | p 0.139 against 0.007. Seeds 5/5, but 7 of 16 readings reproduce. |
| fig7-females-eight-patterns-residuals | partially_reproduced | 2 of 3 values; only the TFS residual exceeds 2 (2.11). |
| supa-p1-right-handers-right | reproduced | 6 of 6 values and all conditions hold. Readings 4/16. |
| supa-p1-mixed-females-emotional-faces | not_reproduced | 76.2/85.7%, p_adj 0.399 against 0.027. Seeds 5/5. |
| supa-p1-pattern-distribution | partially_reproduced | All-right is the most common; 6 of 8 values. |
| supa-p1-handedness-no-difference | reproduced | p 0.545 and 0.794. |
| supa-p1-males-all-right | partially_reproduced | Shares are within tolerance; only one of three residuals passes. |
| supb-p2p-words-no-lateralization | reproduced | 50.0 and 64.3/71.4%, nothing significant. Readings 8/16. |
| supb-p2p-pattern-distribution | partially_reproduced | 6 of 7 values; language reversed leads and TFS falls. |
| supb-mean-faces-reversal | reproduced | 4 of 4 values; the reversal holds in all three groups. Readings 7/16. |
| supb-mean-mixed-males-unchanged | reproduced | 8 of 8 values. Readings 3/16. |
| supb-mean-pattern-distribution | partially_reproduced | 5 of 7 values; all-left leads at 50.0%. |
| supb-tfs-reduced-by-group | partially_reproduced | TFS falls overall by both measures, but rises in one group by peak-to-peak. |
| link-osf-participants | reproduced | Sex and hand match for 98 of 98; own row is the best match for 94 of 98 (95.9%, limit 95%). |

**Blocked claim, checked on the archive.** I read all unfiltered `events.tsv` files for the three tasks.
- Besides the README's stimulus codes, they hold only 99999 (new segment) and 10001 to 10003 (amplifier comments).
- The file list has no behavioural file, and the README lists no response code.
- No part of the claim can be tested.

## B. Problems

1. **[affects a conclusion] Many outcomes depend on the random seed.** (cells 16 and 19, `show`)
   - The outcome changes across the five seeds in 24 of 56 criteria. In the eight claims marked †, most seeds disagree with the reported seed.
   - The clearest cases are table4-right-males (N, against P, R, R, R), table3-males (R, against four P), fig1-emotional-faces-female-residuals (N, against four P) and table2-mixed (P, N, R, N, N).
   - These should be reported as undetermined at this precision, not as firm successes or failures.

2. **[affects a conclusion] Many outcomes rest on the assumed main reading.** (cell 19)
   - The 16 readings disagree for 38 of 56 criteria.
   - Fewer than half of them support the reported outcome for these 11 claims:
     - fig1-words-no-residual
     - table1-left-no-pattern-difference
     - fig4-rtfs-least-common
     - table2-right-rtfs-rarer
     - fig5-shares-by-sex
     - table3-males-pattern-difference
     - fig6-males-2rfs-most-common
     - table4-right-males-tfs-over-rtfs
     - supa-p1-right-handers-right
     - supb-mean-faces-reversal
     - supb-mean-mixed-males-unchanged
   - The claims file allows this, but each conclusion must say so.

3. **[affects a conclusion] The main rejection rule departs from the cited wording.** (`process`)
   - I read the cited preprint, section 2.5. It says that an epoch with more than four bad channels was rejected, which is the "literal" reading.
   - The notebook takes `AutoReject(n_interpolate=[4])` as main and states this as an assumption.
   - I find it reasonable. The literal rule leaves 21 people at or below 100 epochs, and the main reading is the closest to the authors' amplitudes (cell 23).
   - It still matters: fig7-females-eight-patterns-difference reproduces under the literal rule (p 0.024).

4. **[affects a conclusion] A "not reproduced" here is not evidence against the paper's analysis.**
   - On the authors' own OSF amplitudes, all 56 criteria reproduce.
   - Only 85 of 98 participants keep their pattern in the raw reprocessing. Those who switch have almost no asymmetry (cell 21).
   - The failures therefore show that a threshold-free classification is sensitive to preprocessing. The conclusions should say this.

5. **[does not affect a conclusion] sub-084 is kept with 87 epochs in the words task.** (cells 17 and 18) The paper requires more than 100. Keeping this participant is stated and gives the paper's sample of 98, but no result without them is shown.

6. **[does not affect a conclusion] sub-099 is excluded because it is missing from the OSF table.** (cells 5 and 6) The claims file (O5) asks for the participant who fails the epoch rule. sub-099 was never processed, so its epoch count is not reported. Its 29 channels at 1000 Hz and missing Fp1 support the choice.

7. **[does not affect a conclusion] The response check looks at filtered events.** (cell 9, `read_events`) Values of 9999 and above are dropped before the codes are counted, so a high response code would have been hidden. I checked the unfiltered files and there is none.

8. **[does not affect a conclusion] The link claim passes narrowly.** (cell 28) With 93 matches instead of 94 it would be partial. The author wrote the 95% limit, and I cannot tell whether it was set before the result. sub-015 correlates 0.37 with its own row and is not explained. The match on sex and hand is complete.

9. **[does not affect a conclusion] The text on the grand average is too strong for the words task.** (cells 25 and 26) The P1 maximum lies at the window's edge (130 ms) on both sides, and the right N1 minimum at 220 ms. Peak-to-peak values for words may partly be edge values, which concerns the Supplement B peak-to-peak claims. The local-peak reading covers this.

10. **[does not affect a conclusion] The one-participant tolerance is loose for rare patterns.** (claims file) In fig7-language-reversal, 0.0% of mixed-handed females counts as matching a printed 4.8%.

11. **[does not affect a conclusion] The claims file leaves out one open detail.** The preprint says that peaks were detected "semi-automatically". O2 covers only automatic definitions. The notebook states this as an assumption.

**Checks that passed**
- **Quotes:** every quote in the claims file is in the paper or its supplements. I found no misreading of the paper, and the disagreements listed in its header are fair.
- **Expected values:** `EXPECTED` equals the claims file for every claim.
- **Statistics:** I ran `criteria.py` on the counts of Table 5. It returned the printed chi-square values, V, residuals and binomial p-values for the main-text claims it covers. The exception is table2-mixed, where the simulated pairwise p was 0.056 with my seed against the printed 0.040. That is simulation noise around a borderline value.
- **Helper functions:** `measures`, `right_side`, `holm` and `chi_ind` behave correctly on synthetic input.
- **Swapped face labels:** the correction is well supported by the 35% against 20% share of female faces and by the target response (cell 10).
- **Handedness groups:** reading (a) gives all six printed sizes (cell 7).
- **Leakage and units:** nothing is trained and tested, so leakage does not arise. Units are consistent with the authors' table.

## C. What I could not check

1. **The raw preprocessing itself.** I did not download recordings or run `process`. A saved table of amplitudes per participant, task and electrode for each seed and reading would let me recompute every class.
2. **How close each participant is to switching sides.** A list of right-minus-left values with their spread over seeds would show which participants decide each fragile claim.
3. **Preprocessing seed against simulation seed.** `show` changes both together. Running the five simulation seeds on fixed classes would separate them.
4. **The effect of sub-084.** All criteria with 97 participants would settle it.
5. **sub-099 as the "bad data quality" case.** Its epoch count under the same pipeline would settle it.
6. **The OSF table.** I did not open it. The EHI scores, the match with the authors' labels and the comparison amplitudes are taken from the notebook's outputs.
7. **The supplementary figures.** I checked the supplements' text but not the values that the claims file reads from their figures.
8. **`docs/protocol.md`.** It was not among my files, so I could not check the seed rule or how disagreement between seeds should be handled.
