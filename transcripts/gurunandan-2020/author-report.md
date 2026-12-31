The attempt on gurunandan-2020 is finished and handed over: 18 claims reproduced, 6 partially reproduced, 4 not reproduced and 4 blocked. The entry passes its checks and ran from a clean environment, and I have not verified my own work. One data problem matters most: the after-training English scores in ds003545 look corrupted.

## 1. Outcomes

An asterisk marks an outcome that depends on which laterality indices (LIs) are left out or which subjects are used (`assumed: true`, 10 claims).

| Claim | Outcome |
|---|---|
| exp1-ln-proficiency | Reproduced (52.67 and 88.13) |
| exp1-groups-matched | Reproduced; IQ is not in the data |
| exp2-ln-proficiency | Not reproduced (58.00 to 60.84, p = 0.32); the scores look faulty |
| exp1-accuracy-interaction, exp2-accuracy-language-modality | Reproduced |
| exp1-rt-language, exp2-rt-training, exp1-fluency-interaction, exp2-fluency-language | Blocked, `data_missing` |
| fig2a-modality-differences* | Partial; reading against speech p = 0.077 |
| fig2b-modality-differences | Reproduced; printed W values matched exactly |
| fig2a-comprehension-variable-production-left* | Not reproduced; the range falls short of the bounds |
| fig2b-comprehension-variable-production-left* | Reproduced |
| l1-laterality-differs-between-experiments | Reproduced |
| fig3a-l1-ln-correlation-reverses | Reproduced |
| fig3b-l1-ln-correlation-reverses* | Not reproduced; production r is -0.07 after training |
| fig3a-q-reading-speech-production*, fig3b-q-reading-speech-production* | Reproduced |
| fig4a-ldi-increase*, fig4b-ldi-increase* | Reproduced, on the absolute L1 to Ln difference |
| fig4a-d-reading-speech-production, fig4b-d-reading-speech-production | Partial; the order holds, the sizes do not |
| exp2-hemisphere-switches | Partial; 7, 4 and 1 switches, where the paper has none in production |
| exp2-dissociation-maintained | Partial; 13 of 17 pairs |
| fig5ia-comprehension-production-differ, fig5ib-comprehension-production-differ | Reproduced |
| fig5ia-comprehension-production-dissociate | Partial; the rise is 5702% or 2008%, not 1042% |
| fig5ib-comprehension-production-dissociate* | Reproduced (43.6%), only with the robust ellipse fit |
| fig5iia-reading-speech-same, fig5iib-reading-speech-same | Reproduced |
| fig5iia-reading-speech-converge* | Reproduced (89.6%), only with the robust ellipse fit |
| fig5iib-reading-speech-converge | Not reproduced; distances grow after training |

## 2. Datasets, assumptions and questions

**Findings about the data**
- **Critical:** in ds003545, `Ln_ses-02` is 46 for each of the last eight subjects. Without them the increase in English is significant (p = 0.00046).
- **Major:** there are no response times, fluency scores or IQ in the files. In ds003545, 11 functional runs are missing for four subjects who have LIs. Several events files are missing, empty or cut short.
- **Minor:**
  - Three LI outlier marks in ds003542 do not follow the authors' own 2 SD rule.
  - Wrong responses and missing responses are coded the same.
  - The final samples are not labelled.
  - Some ages, sexes and one course level differ from the paper.

**Assumptions**
- I used the LIs the authors deposited and did not recompute them from the images.
- I left out the LIs marked yellow, because the datasets' README says the authors did; the paper does not mention this. The notebook shows every LI-based claim under five selections.
- I identified the final samples from which subjects have LIs. The counts match the paper, and Experiment II also matches Table 1 except the after-training score.

**Questions for the paper's authors**
1. Which LIs were left out, and by what rule?
2. Which test is the "MANOVA"? Its printed F values match a rank-based ANOVA-type statistic.
3. How were the ellipses in Figure 5 fitted?
4. What is the divisor of Cohen's d in Figure 4, and is d taken on the signed index?

I asked no questions of a reader.

## 3. Protocol points

1. **Exclusion rule found only in the dataset's README.** The protocol lists the paper and its code as method sources. I used the README, cited it, and marked an outcome as assumed where it changes the result.
2. **Several selections of the data.** The rule that any matching reading counts covers readings the criterion names, not data selections. I judged on one main selection and showed the others.
3. **Faulty column.** It is unclear whether a claim that fails on visibly bad data is `not_reproduced` or `blocked`. I used `not_reproduced` and explained why.
4. **`measured` when no reading matches.** The protocol covers only the case where several match. I gave the first reading listed.
5. **Finding cells.** They should load only what they need, but also be short. Mine need the notebook's loading cell first.
6. **File ids in the header.** With 364 comprehension events files, I printed the ids of the main files and one checksum over the rest.
7. **Wording in fig2a-comprehension-variable-production-left.** "Lower SD" does not say whether languages are pooled. I show both, and the outcome is the same on the main selection.

## 4. Runtime and failures

The notebook takes 23 seconds. The session ran from about 12:57 to 13:09 UTC. Early scripts had a few coding errors, all fixed; the final run had none. After it I corrected two sentences in the attempt record and re-ran only the check, which passes.
