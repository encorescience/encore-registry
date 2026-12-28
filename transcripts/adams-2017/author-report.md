I've finished steps 1 to 6 for adams-2017. The entry checks and runs cleanly, and the handover package is built in `executed/adams-2017/handover/`. I ran the entry's checks and runs but did not verify the outcomes myself, and nothing is committed.

**(1) Outcomes**

| Claim | Outcome |
|---|---|
| table3-all-participants | reproduced |
| table3-analysis-subset | reproduced, rests on an assumption |
| table7-fig6-group-a | not reproduced (best: 83% accuracy, AUC 0.90, against 100%) |
| fig7-group-a-probabilities | reproduced, but depends on the seed |
| latency-better-than-hold | not reproduced |
| ensemble-better-than-single-models | not reproduced |
| lda-improves-accuracy | not reproduced |
| weight-1-2-optimal | not reproduced |
| individual-features-unreliable | not reproduced (rests on an assumption) |
| group-b-subset | not reproduced (21 or 14 PD, against 12) |
| table8-fig8-group-b | not reproduced (accuracy at most 76%, AUC at most 0.69) |
| fig9-group-b-probabilities | reproduced |
| table9-better-than-clinicians | not reproduced |
| under-400-words-sufficient | not reproduced (rests on an assumption) |
| abstract-two-groups-combined | not reproduced |

- **Group A classification:** every reading the claims file names was run, plus data cleaning both ways (192 combinations per seed). The best results only appear when test participants enter the fitting. Proper 10-fold cross-validation, with the pre-processing inside the folds, gives about chance.
- **The two Welch ANOVAs (fig7, fig9):** they match only when participants are grouped by their predicted class, which is cut from the same probabilities being compared. Grouped by true PD status, the cross-validated probabilities do not differ.

**(2) Dataset, assumptions, questions**
- The 217 users who have both a user file and keystrokes are exactly the paper's Group A. Separately, 10 user files have no keystrokes and 49 keystroke users have no user file.
- 1.9% of keystroke rows are exact repeats of an earlier row, timestamp included (rated major). For one user 80% of rows are repeats.
- The timing columns disagree with each other (rated major). Latency differs from the step between timestamps by 30 ms or more in half the rows, and flight time exceeds latency in 16% of rows. No latency is above 800 ms. Some hold times are 0, negative, or near minus one day.
- Minor issues: the project page says comma-separated (the files are tab-separated) and omits the S hand and SS direction; the dates start in June 2016, not July as the paper says.
- Group B (nqmitcsxpd, the paper's independent test set) has no medication records, so the levodopa filter can't be applied from the data.
- **Assumptions:**
  - A PD participant with an empty Impact field counts as Mild. Table 3's count of 68 Mild participants needs this, and it gives the 53-participant subset exactly.
  - Cleaned rows and the default readings are used where a criterion fixes only O1. This affects individual-features-unreliable and under-400-words-sufficient.
- **Four questions for the paper's author**, recorded as `methods_unavailable` findings:
  - how Table 7 was evaluated, plus the exact form of Eq 2 and the scikit-learn version;
  - whether the keystroke rows were cleaned;
  - how an empty Impact field was treated;
  - how levodopa status was known for Group B, and which subjects were kept.
- I asked a reader nothing; I don't think the claims file misreads the paper.

**(3) Protocol points**
1. **Seeds conflict.** The claims file says seed 0 with seeds 0 to 9 as a variant; the protocol requires crc32 seeds plus 1000 to 4000. I used the protocol's seeds and showed seeds 0 to 9 as a variant for table7-fig6-group-a.
2. **Dependent claims and seeds.** Claims that re-read another claim's run would, by the rule, each get their own seed. I reused table7-fig6-group-a's run and seeds so the comparisons stay paired, and recorded this as a deviation.
3. **No fallback in two criteria.** Several criteria say "under the reading that reproduces table7-fig6-group-a, or under every reading when none does". The ensemble and weight criteria lack the fallback; I applied the same rule to them.
4. **Data cleaning is not a named reading.** The paper says nothing about cleaning and the claims file names no reading for it, yet the raw hold times wreck the skewness and kurtosis features. I added it as an extra reading run both ways, which multiplied the combinations.
5. **No guidance on severity for partial duplication.** The table covers "one recording deposited as two" but not repeated rows within a file. I rated it major.
6. **Outside dataset lacks a variable the criterion reads.** For `data: elsewhere`, the protocol rules out `data_missing` but doesn't cover this case. I tested the claim under the readings the data allow.
7. **2017 defaults can't be installed.** scikit-learn 0.18/0.19 won't install on Python 3.13, so I set those defaults by hand on the current release.

**(4) Runtime and failures**
- The notebook takes 17 minutes on 4 CPUs, with peak memory of 5 GB. The session took about 1 h 55 min.
- Nothing failed. Without LDA, QDA fails to fit in 436 of 480 group fits; the ensemble then averages the other seven models, and this is reported in the lda-improves-accuracy notes.
