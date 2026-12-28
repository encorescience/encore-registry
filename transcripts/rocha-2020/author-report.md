All 26 claims were tested on PhysioNet maternal-visceral-adipose 1.0.0: 21 reproduced, 5 partially reproduced, none not reproduced and none blocked. The entry passes `entry.py all` (0 errors, the notebook runs in 14 s) and the verifier's package is built in `executed/rocha-2020/handover/`. Nothing is committed.

## 1. Outcome per claim

| Claim | Outcome |
|---|---|
| cohort-size, gdm-incidence, gdm-obese-share, table1-bmi-groups, sample-description | reproduced |
| table1-groups-similar, birth-weight-by-bmi, gdm-by-bmi | reproduced (no test finds a difference, as the claims state) |
| table1-past-pregnancies | partially: medians are 2, 1, 2 and Kruskal-Wallis p = 0.005, but the pairwise pattern is a, a, b where the paper has a, b, a |
| fasting-glucose-by-bmi | reproduced only under ANOVA with Tukey (p = 0.049, lowest vs highest 0.046); under Kruskal-Wallis it fails (p = 0.056) |
| c-section-by-bmi | partially: the two-group test is significant (p = 0.047), the three-group test is not (p = 0.119); 9 C-sections where Table 1 has 8 in the BMI < 25 group |
| vat-by-bmi-group | partially: the values match, but the lowest and middle groups do not differ (p 0.07 to 0.14) |
| vat-obese-nonobese, roc-optimum-45 (44.7 mm, AUC 0.769) | reproduced |
| vat-gdm | partially: the means and the test match, but the SD of VAT without GDM is 14.3 mm where the paper has 11.4 |
| total-45-or, threshold-45-better-than-47, accuracy-45, table2-total-performance | reproduced; the crude OR is 13.40 (2.94 to 61.11), as printed |
| nonobese-45-or, nonobese-47-or, table2-nonobese-performance | reproduced; the ORs are 16.63 and 14.38, as printed |
| obese-not-significant, table2-obese-performance, bmi-or | reproduced |
| vat-vs-bmi | partially: the accuracy gap is 2.8 points, over the criterion's limit of 2.4 |

## 2. Dataset, assumptions and questions

The dataset is one CSV of 133 women with every variable the claims need, plus a legend file. Ethnicity is in the CSV even though the project description does not list it. Both files match their SHA-256 checksums. The two readings of the obesity cut-off and of the threshold direction give identical groups, because no BMI lies in [30.0, 30.1) and no VAT value is exactly 45 or 47 mm. No step uses random numbers.

Findings about the data, all rated minor:
- **Missing BMI:** woman 217 has no BMI, but the paper counted her as obese. With her counted obese, the obese rows of Table 2 and the BMI row match the paper to the decimal.
- **Previous diabetes:** woman 253 is recorded with previous diabetes, which the paper lists as an exclusion criterion. She is also counted with GDM.
- **Late inclusion:** woman 81 is recorded at 31+5 weeks at inclusion, past the 20-week limit.
- **Three values differ from the paper:** the middle BMI group's mean age (24.8 against 27.7 years), the C-section count in the lowest BMI group (9 against 8), and the SD of VAT without GDM (14.3 against 11.4 mm).

Findings about the paper:
- **Paper inconsistency:** the 47 mm rows of Table 2 do not fit whole counts of the paper's own groups. The data give the whole-count values.
- **Question for the authors:** which test compared the three BMI groups for the mean rows, and which post hoc test produced the letters. The fasting-glucose outcome depends on the answer.

No outcome is marked `assumed`. No questions were asked of a reader.

## 3. Where the protocol was unclear

1. Several criteria (vat-gdm, c-section-by-bmi, vat-vs-bmi) say when a claim is reproduced but not what to call a result where one value misses. I used the protocol's definition of partially reproduced ("holds only in part") and said so in each claim's notes.
2. When the claims file lists readings and says "reproduced under one reading", step 1.6's rule for readings that disagree (adopt the best-supported one as an assumption) seems to overlap with it. For fasting glucose I followed the claims-file rule, did not mark it assumed, and still asked the authors the question as a `methods_unavailable` finding.
3. The rule on showing that data streams share a clock does not apply to a table with one row per woman. I said so in the data check.
4. I used a value missing from the dataset (woman 217's group) only as a variant that shows the cause of a gap. The protocol does not say whether that is allowed; no outcome rests on it.
5. A notebook from an earlier pilot attempt still uses an older schema, so I took the record format from `schemas/attempt.schema.json`.

## 4. Runtime and failures

The work ran from 18:02 to about 18:20 UTC, and the notebook takes 8 to 15 s. Nothing failed. There are untracked dotfiles in the repository root (`.bashrc` and others) and `entries/rocha-2020/.claude/.cc-writes`; I did not create them and left them alone.

Files are in `entries/rocha-2020/`:
- `reproduce_rocha_2020.ipynb`
- `vat.py`
- `entry.yaml`
- `README.md`
- `requirements.in`
- `requirements.lock.txt`

The attempt record is `attempts/rocha-2020-01.yaml`.
