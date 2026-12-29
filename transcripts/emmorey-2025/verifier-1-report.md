**Basis.** I read the executed notebook, `deafread.py`, `criteria.py`, the claims file and the paper. I tested the helper functions on synthetic data and queried the archive's file list, `participants` files, `CODING.xlsx`, all 62 `channels.tsv` files and three `events.tsv` files. I did not re-run the notebook or download any EEG.

`docs/protocol.md` is not in the directory. Where readings differ, I took the notebook's adopted reading: eye+scalp 100 uV threshold, left-mastoid reference, 350-550 ms final word, own-control d' with the 1/(2N) correction, and repeated-measures Tukey error. "Fragile" means another named reading gives a different outcome. Cell 111 prints the author's per-claim outcomes, so I saw them. I derived mine from the per-claim cells.

## A. Outcomes

There are 43 claims: 30 reproduced, 3 partially reproduced, 8 not reproduced and 2 blocked.

| Claim | Outcome | Reason |
|---|---|---|
| table1-groups-reading-matched | reproduced | One-tailed p = .105, .074 and .109; all two-tailed p > .14 (cell 14). |
| table3-accuracy | reproduced | 10 of 10 means are within 10% under both control readings (cell 16). |
| fig3-hearing-better-dprime | reproduced, fragile | All four one-tailed p < .05, but double is p = .047. With the log-linear correction it is .051, which gives partial (cell 19). |
| fig3-agreement-dprime-no-group-difference | not_reproduced, fragile | t = 1.70, one-tailed p = .047, against the paper's .34. One of four readings gives p = .057; two-tailed p = .094 (cell 21). |
| dprime-agreement-lowest | reproduced | All six comparisons have p < .0001 in all eight readings (cell 23). |
| dprime-semantic-double-no-difference | not_reproduced, fragile | Deaf word order minus semantic is +0.64, p = .012. Six of eight readings reproduce it (cell 25; B2). |
| dprime-hearing-word-order-highest | reproduced, fragile | Both p < .0001. It fails with pooled controls and independent error (cell 27). |
| table4-reading-dprime-semantic-double-overall | reproduced | All six r are between .56 and .65, p ≤ .0011 (cell 29). |
| table4-reading-dprime-agreement-none | not_reproduced | Hearing r = .452, p = .011; significant in all four readings (cell 31). |
| table4-reading-dprime-word-order-deaf-only | reproduced, very fragile | Deaf r = .628; hearing p = .053. The other three readings give a significant hearing r, so partial (cell 33). |
| fig4-semantic-n400 | reproduced | F(1,60) = 17.43, -0.92 uV; all readings agree (cell 37). |
| fig4-semantic-n400-group-interaction | reproduced | F = 7.80, p = .007; deaf -1.53, hearing -0.30 uV (cell 39). |
| fig4a-semantic-n400-deaf | partially_reproduced | The main effect holds. Violation x Anteriority is p = .092, and no reading makes it significant (cell 41). |
| fig4b-semantic-n400-hearing-trend | not_reproduced, fragile | Laterality p = .036 and Anteriority p = .037. The eye-only threshold gives no significant effect (cell 43). |
| semantic-control-n400-no-group-difference | reproduced, fragile | p = .056 over 15 sites and .176 over nine. Eye-only over 15 sites gives p = .029 (cell 45). |
| fig4b-semantic-p600-hearing-right | reproduced, fragile | Three-way p = .0037; hearing p = .023, right > left. Eye-only fails, p = .22 and .41 (cell 47). |
| fig4a-semantic-p600-deaf-none | reproduced, fragile | Smallest p = .0585. Eye-only gives a significant negative main effect, p = .034 (cell 49). |
| fig4cd-semantic-final-n400 | reproduced | F = 14.84, -1.09 uV; all readings agree (cell 51). |
| fig5-agreement-n400-none | reproduced | Smallest p = .26; all readings agree (cell 53). |
| fig5-agreement-p600-group-interaction | not_reproduced, fragile | F = 3.65, p = .061. The other three readings give p = .046, .021 and .022 (cell 55; B1). |
| fig5b-agreement-p600-hearing | reproduced | F = 7.17, p = .012, +1.00 uV (cell 57). |
| fig5a-agreement-p600-deaf-none | reproduced | Smallest p = .080, -0.11 uV (cell 59). |
| fig5cd-agreement-final-n400 | reproduced, fragile | F = 8.10, p = .006. Eye-only with the left mastoid fails, p = .08 and .10 (cell 61). |
| fig6-double-n400 | reproduced | F = 13.92, p = .0004, -1.30 uV (cell 63). |
| fig6a-double-n400-deaf | reproduced | Main p = .0011; three-way p = .0065; larger at central-posterior sites (cell 65). |
| fig6b-double-n400-hearing | reproduced | Anteriority F = 13.34; central-posterior -1.18, other sites +0.48 uV (cell 67). |
| fig6-double-p600-group-interaction | reproduced | Group x Violation p = .032, hearing more positive; main effect p = .78 (cell 69). |
| fig6a-double-p600-deaf-right-negativity | not_reproduced | The direction matches (right -1.14, left -0.65 uV), but the three-way p = .17. The lowest named reading is p = .051 (cell 71). |
| fig6b-double-p600-hearing-posterior | reproduced, very fragile | Nine sites p = .025; 15 sites all p > .076. The other readings give partial, not reproduced and partial (cell 73). |
| fig6cd-double-final-n400 | reproduced | F = 21.08, -1.37 uV (cell 75). |
| fig7a-word-order-n400-deaf-right | reproduced | Laterality F = 8.42, p = .0022; right -1.15, left -0.43 uV (cell 77). |
| fig7b-word-order-n400-hearing-none | reproduced | Smallest interaction p = .22 (cell 79). |
| fig7-word-order-p600 | reproduced | F = 16.62, +1.39 uV; group interactions all p > .29 (cell 81). |
| fig7a-word-order-p600-deaf | reproduced | F = 9.82, p = .0038, +1.43 uV (cell 83). |
| fig7b-word-order-p600-hearing | partially_reproduced, fragile | Main p = .012; Anteriority p = .13. Eye-only gives p = .028, a full reproduction (cell 85). |
| fig7cd-word-order-final-n400 | reproduced | F = 56.36, -2.17 uV (cell 87). |
| final-word-n400-no-group-difference | reproduced | Smallest p = .125; none significant in any named reading (cell 89). |
| table5-deaf-erp-reading-none | reproduced | All five p > .22 (cell 92). |
| table5-hearing-semantic-n400-reading | not_reproduced | r = .102, p = .59; no reading or variant is significant (cell 94). |
| table5-hearing-p600-reading | partially_reproduced, fragile | Agreement r = .406, p = .023; double r = .342, p = .060. The other three readings reproduce both (cell 96). |
| table5-final-word-reading-none | not_reproduced, fragile | Hearing double r = -.374, p = .038; word order p = .049. Two of eight readings give none, both 350-500 ms with the left mastoid (cell 98). |
| table7-hearing-agreement-p600-predicts-reading | blocked (data_missing) | Every regression in the claim needs years of education, which is absent. |
| table6-7-other-predictors-none | blocked (data_missing) | Same reason. All three blocks include years of education. |

**Blocked claims, checked on the archive.** Snapshot 1.0.1 has 320 files. Outside the subject folders there are only the README, `CHANGES`, the description, the `participants` files, the events JSON, the stimulus lists, `CODING.xlsx` and repository files. `participants.tsv` has `Highest_degree` but no years of education, and I found no other file that would hold it. No part of either claim can be tested as the criteria are written. The degree-to-years regression in cell 101 is correctly labelled as not a test.

## B. Problems

1. **[affects a conclusion] Choice of artifact reading (cells 0 and 9, `calibrate`).**
   - Eye+scalp at 100 uV rejects 8.1% of deaf and 8.8% of hearing trials. That is the reverse of the paper's group order (9.3% and 7.8%).
   - Eye-only at 70 uV gives 9.6% and 7.5%, much closer to the only quantitative evidence in the paper.
   - The text reason for eye+scalp ("including eye movements and blinks") is defensible, but the notebook does not mention the mismatch.
   - Under eye-only with the left mastoid, nine outcomes change:
     - Better: fig4b-semantic-n400-hearing-trend, fig5-agreement-p600-group-interaction, fig7b-word-order-p600-hearing, table5-hearing-p600-reading.
     - Worse: semantic-control-n400-no-group-difference (15 sites), fig4b-semantic-p600-hearing-right, fig4a-semantic-p600-deaf-none, fig5cd-agreement-final-n400, fig6b-double-p600-hearing-posterior.
   - These nine should be reported as depending on the reading.

2. **[affects a conclusion] Tukey error term chosen after results were seen (cells 0 and 25).** The notebook says this itself. Repeated-measures error is the sounder choice, but under the adopted d' it alone decides dprime-semantic-double-no-difference: p = .012 against .115 with independent error.

3. **[affects a conclusion] Threshold-level results from the d' readings (cells 19, 21, 33).** Three outcomes rest on p = .047, .047 and .053 and change with the correction for extreme rates. That correction touches 29 of 62 word order hit rates (cell 17). For table4-reading-dprime-word-order-deaf-only, the adopted reading is the only one of four that reproduces the claim.

4. **[does not affect a conclusion] ANOVA site choice for the control words, also made after results were seen (cells 0 and 45).** Under the adopted threshold both site sets reproduce the claim.

5. **[does not affect a conclusion, as far as shown] Late responses in sub-10 and sub-16 (cells 7 and 8).** Their word responses are 56 and 40 ms late. The notebook leaves the cause open and keeps both, but runs no variant without them or with the shift corrected. Both are deaf participants, so results such as the agreement P600 interaction (p = .061) could move.

6. **[does not affect a conclusion] Right mastoid not screened (`keep`, `averages`).** Channel A2 is in neither artifact channel set, yet half of it is subtracted in the average-mastoid reading. Artifacts there would enter that reading unchecked.

7. **[does not affect a conclusion] Few trials at the final word (cell 9).** The threshold is calibrated on the critical word only. Final-word rejection reaches 67%, leaving as few as 6 trials in a condition. The notebook gives the counts but tests no minimum.

8. **[does not affect a conclusion] The deposited EEG is already filtered (cell 105).** The file history shows a 0.01-30 Hz band-pass, while the sidecar says 0.1-30 Hz. So "no high-pass" is not strictly true of any reading. This appears only in the dataset-problems section, not with the method.

9. **[does not affect a conclusion] Differences from the paper that are printed without comment.**
   - Group ANOVA, word order N400: Violation x Laterality p = .0014, where the paper reports no word order effects (p > .186) (cell 77).
   - Deaf word order P600: site interactions p = .035 and .026, where the paper has all p > .07 (cell 83).
   - Hearing double P600 over nine sites: Anteriority p = .020, where the paper has p > .08 (cell 73).

10. **[does not affect a conclusion] "Near chance" is not assessed (cell 21).** The paper calls agreement detection near chance. The notebook's d' is 0.79 (deaf) and 1.27 (hearing), with no comparison to zero. The criterion does not require one.

**Checks that passed**
- **ANOVA:** the group terms and Greenhouse-Geisser p values match an independent calculation. The notebook itself checked only the within-group ANOVA.
- **Other helpers:** independent-error Tukey matches scipy, and d', the window means and the filter behave as documented (half amplitude at 15 Hz).
- **Channels and codes:** the hard-coded channel order matches all 62 `channels.tsv` files. `CODING.xlsx` confirms the critical and final word codes, the response codes and the condition codes.
- **Criteria:** the functions in `criteria.py` follow the claims file.
- **Leakage:** there is no training/test split, so it does not apply.
- **Claims file:** I found no misreading of the paper that changes a test.

## C. What I could not check

- **The rule for differing readings.** `docs/protocol.md` and the attempt record were not supplied, so I could not confirm that "adopted reading decides" is the protocol's rule.
- **When the choices were made.** The notebook says most readings were fixed before any comparison was seen. A dated record of those choices would show it.
- **The effect of sub-10 and sub-16.** A variant without them, or shifted by 56 and 40 ms, would settle B5.
- **Sites in the prefrontal and frontal rows.** Figure 2 was not available, so FP1/FPz/FP2 and F3/Fz/F4 remain an assumption. A run with F7/F8 as the frontal lateral sites would show whether it matters.
- **Mastoid quality.** Rejection rates with A2 included would settle B6.
- **Low-trial participants.** Final-word results with a minimum trial count would settle B7.
- **EEG amplitudes and rejection rates.** I took these from the notebook's outputs and did not recompute them.
