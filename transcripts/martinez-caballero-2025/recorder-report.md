`targets/dandisets.json` has no entry for ZENODO:23645920. I took the CatalystNeuro status from `targets/zenodo.json` instead; its `catalystneuro` field is empty, so the notes have no conversion sentence.

**`docs/pilot-notes/martinez-caballero-2025-01.md`**

# martinez-caballero-2025, Martinez-Caballero et al. 2025

Twenty claims reproduced on the dataset, one partially, none not reproduced and
two blocked for missing data. Seven outcomes rest on an assumption: six,
`fig2a-visd-reduces-open-arm-time` among them, that the Bonferroni tests compare
groups within one level of the other factor, which leaves p unchanged, and
`dip-frequency-anova-no-effect` that the ANOVA used Type III sums of squares, the
SPSS default. Both verification rounds agreed with all 23 outcomes and nothing
was proposed after the second, so there was no third round. It pins Zenodo
version 23645920, the only one. The paper, Martinez-Caballero, Calpe-Lopez,
Garcia-Pardo, Arenas, Manzanedo and Aguilar, "Voluntary wheel running prevented
the short-term behavioural effects of vicarious intermittent social defeat in
female mice" (Psychopharmacology, doi:10.1007/s00213-025-06927-3), puts 51
female mice in four groups, with or without voluntary wheel running (VWR) and
with or without vicarious intermittent social defeat (VISD), and reports that
VISD changes behaviour in the elevated plus maze, hole-board, splash and object
recognition tests, that running prevents most of these effects, that social
interaction is unchanged, and that only mice that ran without stress acquire a
cocaine place preference. The claims were written from the open access full text
and the supplement, without the body of Table 1 or the images of Figures 1 to 3;
the paper links no code. Every claim could be tested but the two on Table S2,
which need the exploration times, frequencies and latencies of each object. The
F values printed in the paper's text for the tested claims come back from the
deposited table as it is, which shows that outliers were already removed. The
partial outcome is the lower open arm time after VISD without exercise (39.5%
against 54.7%, p = 0.013): the interaction is F(1,45) = 3.911, the paper's own
value, but its p is 0.054 where the paper states p < 0.05. Corrected over all six
pairs of groups, the six outcomes on the Bonferroni assumption would be weaker,
among them the shorter dip latency after VISD (p = 0.022, or 0.13 over six
pairs) and its prevention by running (0.014, or 0.084); the assumed reading gives
the paper's significance level for all nine Bonferroni pairs of its Results and
six pairs for two, which the record does not count as independent support. The
absence of an effect on the number of dips holds under Type III (Exercise p =
0.065) and not under Type II (p = 0.047). The place preference of the running
group alone (F = 6.562, p = 0.014) depends on the pooled error: in paired t tests
VWR+VISD is significant too (p = 0.030), and the groups are not shown to differ
in their change. Round 1 found that the agreement with the paper's significance
levels was circular as evidence, that the Type III dependence and the weak place
preference contrast had to be stated, and that one column repeated the
within-group outlier screening; in reply the dip outcome was marked as assumed,
the conclusions were qualified and the column was fixed. Round 2 found that the
notebook claimed a match for every F of the paper when Table 1 had not been read,
and that two conclusions left out a fragility: with outliers screened again over
all mice, `fig2a-visd-reduces-open-arm-time` would be not reproduced and
`table1-closed-and-total-entries-increase` partially reproduced; both were
corrected. One question went to a reader in
`questions/martinez-caballero-2025.yaml`, whether the claims file is too broad in
saying that every pair the paper reports lies within a level of one factor. The
author's work took about 8 minutes, and the notebook ran in 14 s at first and
20 s at the end. One development script failed on a type error, which was fixed,
and a request for Table 1 from the publisher's page returned a 503 error.

The object recognition test is deposited only as the discrimination index
(major): the time, frequency and latency of exploring the new and the familiar
object are missing, which blocks two claims, and the index cannot be recomputed.
The other findings on the data are minor. The 11 measures tested have 27 blank
cells, while Table S1 lists ten values removed as outliers, and the readme
mentions neither outliers nor missing values, so a removed outlier cannot be told
from a missing measurement; one blank total of arm entries can be restored from
two other columns as 36, with z = 2.73 in its group, and may be a removal that
Table S1 does not list. Table S1 puts a grooming frequency outlier (z = 2.91) in
VWR+VISD, but all 16 mice of that group have a value and the blank is in
Control+VISD, so the row in Table S1 may be the mistake. The readme does not
describe the column DIPS and gives no units, and the article's text does not
describe the tail suspension measures or the activity and attention measures
during defeat that the table holds. The table has no column that identifies the
mouse. In the paper, the p of the open arm interaction does not fit its F, and
the simple effect of Days in VWR+Expl is printed with 44 error degrees of freedom
where the data give the same F with 43. Two questions are put to the paper's
authors: which comparisons the Bonferroni correction covers, and whether Type III
sums of squares were used for every ANOVA.

The author's points on the protocol: the rule on several readings does not apply
to claims of absence, but the claims file names Type II as another reading for
main effects, and the claim was judged on Type III with Type II shown; it does not
cover choices settled by reproducing the paper's exact F values, and the outlier
reading and Type III were treated as established; a mismatch between Table S1 and
the file could be a finding about the paper or about the data, and was recorded
as about the data; the severity guide does not clearly cover values removed
before deposit, which were rated minor; the rule against embedded numbers does
not say whether the paper's published statistics may be typed in for comparison,
and they were included only as labelled reference values; and it does not say
whether a blocked claim should point to a notebook cell, and both point to the
cell that shows the missing columns.

**`summaries/martinez-caballero-2025-01.md`**

The paper's main finding, that voluntary wheel running prevents short-term effects of vicarious social defeat in female mice, held up in this data for hole-board dip latency, grooming and object discrimination. The dip latency and discrimination results depend on how the post-hoc tests were corrected, which the paper does not describe. Defeat also reduced open arm time in mice that did not run, but this held only in part, because the interaction has p = 0.054 where the paper states p < 0.05. Cocaine place preference appeared only in unstressed runners, though the groups were not shown to differ in their change. Exploration times for new and familiar objects could not be compared, as the dataset lacks them.
