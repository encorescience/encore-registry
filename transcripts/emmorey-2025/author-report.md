The attempt on emmorey-2025 is finished: 41 of the 43 claims were tested and 2 are blocked. The entry passes its checks and runs from a clean environment. The verifier's package is built, and I have not verified my own work or committed anything.

## 1. Outcomes

30 claims were reproduced, 3 partially reproduced, 8 not reproduced and 2 blocked. An asterisk marks an outcome that rests on an assumption, because the readings of the method the claims file allows disagree.

| Claim | Outcome |
|---|---|
| table1-groups-reading-matched | reproduced |
| table3-accuracy (all ten means within 10%) | reproduced |
| fig3-hearing-better-dprime | reproduced* |
| fig3-agreement-dprime-no-group-difference | not reproduced* (one-tailed p = 0.047) |
| dprime-agreement-lowest | reproduced |
| dprime-semantic-double-no-difference | not reproduced* |
| dprime-hearing-word-order-highest | reproduced* |
| table4-reading-dprime-semantic-double-overall | reproduced |
| table4-reading-dprime-agreement-none | not reproduced (hearing r = .45) |
| table4-reading-dprime-word-order-deaf-only | reproduced* |
| fig4-semantic-n400 | reproduced |
| fig4-semantic-n400-group-interaction | reproduced |
| fig4a-semantic-n400-deaf | partially reproduced |
| fig4b-semantic-n400-hearing-trend | not reproduced* |
| semantic-control-n400-no-group-difference | reproduced* (p = 0.056) |
| fig4b-semantic-p600-hearing-right | reproduced* |
| fig4a-semantic-p600-deaf-none | reproduced* |
| fig4cd-semantic-final-n400 | reproduced |
| fig5-agreement-n400-none | reproduced |
| fig5-agreement-p600-group-interaction | not reproduced* (p = 0.061; the other three readings give p < 0.05) |
| fig5b-agreement-p600-hearing | reproduced |
| fig5a-agreement-p600-deaf-none | reproduced |
| fig5cd-agreement-final-n400 | reproduced* |
| fig6-double-n400 | reproduced |
| fig6a-double-n400-deaf | reproduced |
| fig6b-double-n400-hearing | reproduced |
| fig6-double-p600-group-interaction | reproduced |
| fig6a-double-p600-deaf-right-negativity | not reproduced |
| fig6b-double-p600-hearing-posterior | reproduced* |
| fig6cd-double-final-n400 | reproduced |
| fig7a-word-order-n400-deaf-right | reproduced |
| fig7b-word-order-n400-hearing-none | reproduced |
| fig7-word-order-p600 | reproduced |
| fig7a-word-order-p600-deaf | reproduced |
| fig7b-word-order-p600-hearing | partially reproduced* |
| fig7cd-word-order-final-n400 | reproduced |
| final-word-n400-no-group-difference | reproduced |
| table5-deaf-erp-reading-none | reproduced |
| table5-hearing-semantic-n400-reading | not reproduced (r = .10, paper .37) |
| table5-hearing-p600-reading | partially reproduced* |
| table5-final-word-reading-none | not reproduced* |
| table7-hearing-agreement-p600-predicts-reading | blocked: data missing |
| table6-7-other-predictors-none | blocked: data missing |

## 2. Dataset, assumptions and questions

**Dataset findings**
- **Contents:** it holds the paper's 62 participants. Ages, sex, handedness and accuracy match the paper, and the event codes match the EEG. Snapshots 1.0.0 and 1.0.1 differ only in two text files.
- **Years of education missing (major):** the regressions need it, and only the highest degree is given.
- **EEG is not raw (major):** the files' history shows a 0.01 to 30 Hz filter applied before deposit. The JSON sidecars say 0.1 to 30 Hz.
- **ASL-SRT scores differ (major):** the deaf group's mean is 13.7 (maximum 20), where the paper gives 23.6.
- **Minor problems:**
  - The event and score descriptions are empty.
  - 188 of 136,580 events have undefined codes.
  - The four excluded participants are not mentioned.
  - Two deaf-group means differ slightly from Table 1.
- **Not settled:** the word response comes 56 ms late in sub-10 and 40 ms late in sub-16. This could be a constant offset or a slow response. Both are kept.

**Assumptions**
- Artifacts are found with a 100 µV threshold on the eye and scalp channels.
- The left mastoid stays the reference.
- The final-word window is 350 to 550 ms.
- d' uses each violation type's own control sentences and the 1/(2N) correction.
- The Tukey tests use repeated-measures error. I settled this one, and the use of the 15 ANOVA sites for the control-word comparison, after seeing the results; the notebook says so.

**Questions for the paper's authors**
- How were artifacts found, and were the data re-referenced?
- How was d' calculated, were the t-tests one-tailed, and which ANOVA is behind the Tukey tests?
- Which final-word window was used?

I asked a reader nothing.

## 3. Protocol points

1. **Which reading to adopt:** the protocol does not say when to choose it if the readings may differ. I fixed most choices before computing any d' or ERP comparison, and disclosed the two exceptions.
2. **Absence claims:** the protocol says the rule for several readings does not apply to them, but here the paper's own test is underspecified. I ran every reading and adopted one as an assumption.
3. **`assumed` when all readings agree:** the artifact threshold is still not the paper's. I left `assumed` off and recorded a deviation.
4. **Blocked claims with a possible stand-in:** the protocol does not cover this. I blocked the regressions and showed a fit with years guessed from the degree, labelled as not a test.
5. **Clock check:** the protocol's examples do not fit word-by-word EEG. I used the response to each word by thirds of the session, and blinks after the cross that permits them.
6. **Checksums in the notebook header:** 189 are too many for the header, so a cell prints them.
7. **`.set` files:** the filter history sits at the end of a large file. I read byte ranges of the pinned address.

## 4. Runtime and failures

The notebook takes about 90 seconds and streams about 8.6 GB. The whole run took about 30 minutes. No notebook run failed. A few of my own scripts crashed during development and were fixed.

The sandbox left an empty `.claude` folder in `entries/emmorey-2025/`. Git does not list it, so it should not be committed.
