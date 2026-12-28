# novak-2019, Novak et al. 2019

Nineteen claims reproduced, none partially, two not reproduced and three
blocked, all three for missing data. Four outcomes rest on an assumption:
`baseline-outcomes-similar`, `fas-total-ini-better-than-placebo` and
`fas-letters` on reading M1 of Table 2's between-group test, and
`msa-case-stable` on the second pre-treatment block as baseline. The first
verification round agreed with 23 of the 24 outcomes and gave
`table1-demographics` as not reproduced where the record had partially
reproduced, since the claims file had removed its rules for a partial match;
the author took it. The second round agreed with all 24 and would rate no
finding critical, and nothing was proposed after it, so there was no third
round. The round-2 reports tally 18 reproduced and 4 blocked, where the
record's outcomes give 19 and 3. It pins version 1.0 of the PhysioNet project,
the only version. The paper, Novak, Pimentel Maldonado and Novak (PLoS ONE
2019), is a single-center, double-blinded, placebo-controlled pilot trial of 40
IU intranasal insulin (INI) or saline once daily for four weeks in Parkinson
disease, one patient also with probable multiple system atrophy (MSA). It
reports that the FAS verbal fluency total, the primary outcome, rose in the INI
group and fell on placebo (p = 0.02), that Hoehn and Yahr (HY) and UPDRS III
scores fell in the INI group only, that the MSA case stayed stable, and that INI
was well tolerated with no hypoglycemic episodes. The claims were written from
the version of record; the paper links no code, and the analyses were run in
JMP 13. The dataset is two per-subject CSV tables and a data dictionary. The
FAS, HY, UPDRS, MoCA, BDI and gait claims reproduce, often with the paper's p
exactly. Reading M1, the group effect over both visits with age as covariate,
gives the printed between-group p within 0.01 for 10 of 16 measures of Table 2,
against none for M2 and one for M3. Under M1, FAS total gives p = 0.021, but
baseline FAS already differs (p = 0.041), and the group by time test (M2) gives
p = 0.27. So the claim reproduces the printed statistic and does not by itself
show that the groups changed differently. For the same reason
`baseline-outcomes-similar` is not reproduced, and `table1-demographics` is not
reproduced because the placebo disease duration is 5.17 years against 4.6.
Medications, vital signs and safety are blocked; the glucose part of
`vitals-unchanged`, 2 of its 8 tests, was tested and holds (p = 0.055 and
0.446).

Round 1 found five problems:
- M1 carries the baseline difference, and the two numbers were not set side by side.
- The placebo UPDRS paired p values differ from the paper's.
- Stride was not computed as the criterion defines it.
- No KS reading gave the printed p.
- The vitals header hid the glucose result.

In reply the readings were set side by side and per-subject placebo scores and a Wilks' lambda test were added (it matches no printed p). Stride became 4 m over the number of steps, and a third KS reading, the Kolmogorov limiting distribution, gave the three printed p (0.591, 0.665, 0.721). Round 2 found five
sentences the outputs did not support, among them three of eight HY improvers
where there are four, which were corrected. The author asked a reader no
questions. The author's session ran from 18:02 to 18:22 UTC and the notebook in
8 s; the first run hit a pandas join bug, fixed before the final run.

`PD-Table1.csv` holds no post-treatment heart rate, systolic or diastolic blood
pressure or weight (major), so the paper's claim that vital signs did not change
cannot be tested. The same file has two pre-treatment blocks of columns, with
SBP, DBP and HR under the same names twice, and nothing says which visit each
is. The second gives the paper's baseline vital signs and MSA case MoCA, and the
first is likely the screening visit. The data dictionary describes 25 of the 52
columns, not `HnH`, `PGI-I`, `Pre-Post`, `excluded`, `Pharmacy` or the " 2" and
" 3" suffixes, and `PD-Table2.csv` has no dictionary entry (major). The paper
and the project page describe a four meter walk, but every gait speed in the
files is 5 m over the walk duration and every average stride about 144 inches
(3.66 m) over the number of steps (major). The dataset holds no medications, no
levodopa equivalent dose and no adverse event records, and the subject excluded
for an adverse event has a row with only its group and label. The MSA subject
(study 16) is coded as a man where the case report says female, though Table 1's
sex counts agree with the codes. The placebo disease durations (3, 3, 5, 5, 7, 8
years) give a mean of 5.17 and SD 2.0 where Table 1 prints 4.6 and 1.7, and both
tables agree on them. Study 8 has a height of 61.1 inches and a weight of 197 lb,
which give a BMI of 37.1 where its BMI column says 27.5. Missing values are
written four ways ("mv", "MV", an empty cell, and -99 in `PD-Table2.csv`). For the
same group means, the placebo paired p values the data give differ from Table 2's
for UPDRS I (0.844 against 1.0), UPDRS II (0.082 against 0.18), UPDRS III (0.824
against 0.27) and bradykinesia (0.578 against 0.82). No other test tried
gives the printed values for UPDRS I, II or III. In the paper, Table 2's
post-treatment gait speeds (1.1 m/s for INI and 1.3 for placebo) appear swapped,
as the data give 1.29 and 1.11 m/s for those walk durations. One question is put
to the paper's authors: which effect of the "repeated measures MANOVA adjusted
for age" gives Table 2's between-group p, and whether age is the age at
enrolment.

The author's points on the protocol: it does not say what to do when only part
of a claim's data exists, and `vitals-unchanged` was blocked with its glucose
results in the notes; `measured` cannot mark an expected value as not measured,
and it was left out for `table1-demographics`; the clock check does not apply to
tables of scores; no seed was used, as nothing draws random numbers; the basis
for an assumption does not list how closely a reading matches the printed p
values, which was used and recorded; and the rule that a mismatch between the
files and the paper is about the data fits badly when the data agree with the
paper elsewhere, and the placebo paired p values were filed as about the data,
rated minor.

---

Most of this pilot trial's main efficacy findings hold up in this data, but its safety findings could not be tested. Verbal fluency (FAS total, the primary outcome) gives the paper's between-group p of 0.02, and Hoehn and Yahr and UPDRS III scores fall in the intranasal insulin group only. The FAS result rests on an assumed reading of a test the Methods do not specify, and the groups already differ in FAS at baseline; the group by time test gives p = 0.27. The dataset holds no adverse event records and no post-treatment heart rate or blood pressure. Among the minor claims, one Table 1 value differs and the groups are not similar at baseline.
