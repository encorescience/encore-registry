I wrote `claims/novak-2019.yaml`. The quote checker passes it with 0 problems.

**Text read:** the open-access version of record (PMC6483338, JATS from Europe PMC), with the main text, Methods, Table 1 and Table 2. The supplement is a CONSORT checklist and the study protocol. Neither holds results, and neither was in the text I read. The paper links no code; the analysis was done in JMP 13.

**Claims:** 24 findings. All 24 have quotes, 15 have statistics (57 values in all), 18 have expected values and 24 have criteria. All use `data: dataset`. They cover:
- participant flow and medications
- Table 1 demographics, and that the two groups were similar
- that the groups were similar at baseline
- the primary FAS total result, its percent change, F/A/S word counts, no change within each group, effect size, and the age-norm range
- Hoehn and Yahr (HY): down in the INI group, unchanged on placebo, no difference between groups
- UPDRS III: down in the INI group, unchanged on placebo
- trends in UPDRS I and bradykinesia
- no between-group difference in UPDRS I, II and bradykinesia, or in MoCA and BDI
- no change in gait or vital signs
- the single MSA case
- safety

**Details the paper leaves open, with the readings named:**
- **Between-group p in Table 2:** the "repeated measures MANOVA adjusted for age" prints one p per row. Readings: (M1) the group effect in a repeated-measures model with age as covariate; (M2) the group by time interaction; (M3) a post-treatment comparison with age as covariate.
- **Printed 95% intervals:** they don't say what they bound, though each is centred near the INI post-treatment mean. They are recorded and not judged.
- **FAS percent change:** change in the group mean, or the mean of each subject's percent change.
- **Cohen's d:** the SD could be the pooled SD, the mean of the two group SDs, or the placebo SD (7.1, the one used in the power calculation).
- **Table 1 tests:** exact or asymptotic Kolmogorov-Smirnov, and Pearson or likelihood-ratio chi-squared.
- **Baseline similarity:** the printed MANOVA p, or a baseline-only comparison adjusted for age.
- **Trend threshold:** the paper names none. I used p < 0.10 and say it is not the paper's choice.
- **Bradykinesia score:** the paper gives original UPDRS item numbers but names the MDS version. Readings: a recorded score, or the sum of those items.
- **Gait speed:** a recorded speed, or 4 m over each subject's walk duration.
- **Medication counts:** over the 14 analysed or the 15 randomized; and whether "levodopa" includes Stalevo.
- **FAS normal range:** checked against the group means, or against every subject.

**Inconsistencies in the paper**, each noted in the criterion it affects:
- The Discussion says INI subjects had a lower HY score than placebo, but Table 2 gives p = 0.91. The claims follow the Results and Table 2.
- The placebo FAS decrease is 6.5% in the Results and 6.4% in the Discussion.
- The text says F and A words "tended to increase in both" groups, but the placebo means fall in Table 2.
- The text says glucose showed "no trends", but the within-INI p is 0.06.
- Gait speed of 1.4 m/s does not match a 3.8 s walk over 4 m.
- The MSA case is said to show a "trend toward improvement", though MoCA, BDI and UPDRS II worsen.
- The levodopa equivalent dose is printed in "mcg".

**Missing from the paper:** no claim lacked text it needed. The adverse-event claim can only be tested if the dataset holds adverse-event records, and the paper defines no threshold for a hypoglycemic episode.
