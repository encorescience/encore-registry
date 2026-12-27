# martinez-caballero-2024, Martinez-Caballero et al. 2024

23 claims reproduced on the dataset and four partially; none is not reproduced
and none blocked. Four outcomes rest on an assumption: `fig2-social-interaction`,
that the Bonferroni correction covers all six pairs of groups,
`epm-latency-total-entries-ns` and `table3-open-arm-measures-intercorrelated`,
that a deposited column is right where it disagrees with others in two mice, and
`fig1b-open-arm-entries-percent`, on both. Both verification rounds agreed with
all 27 outcomes and nothing was proposed after the second, so there was no third
round. It pins version 23646193, the only version. The paper, Martinez-Caballero
et al., "Inhibition of Nitric Oxide Synthesis Prevents the Effects of
Intermittent Social Defeat on Cocaine-Induced Conditioned Place Preference in
Male Mice" (Pharmaceuticals 17, 1203, doi:10.3390/ph17091203), gives 44 male mice
vehicle or the nNOS inhibitor 7-nitroindazole (7-NI, 7.25 or 12.5 mg/kg) before
four social defeats, with an undefeated control group, and reports that defeat
lowers open arm exploration, social interaction and time immobile in the tail
suspension test whether or not 7-NI is given, that 7-NI prevents the longer
latency to immobility, and that only defeated mice given vehicle develop a
preference for cocaine (CPP). The claims were written from the full text without
its figures or its one supplementary figure, and the paper links no code. Every
claim could be tested, as the table holds the measures of each mouse. The deposit
is the paper's own data: the printed F and r values compared come back to
rounding, except the F for the percentage of open arm entries, and so do all 48
group means of Table 1. The CPP score gives F(3,35) = 4.157, with vehicle 97.9 s
above control (p = 0.0084 over six pairs) and neither 7-NI group different from
control, with 39 mice or with the 37 left by the paper's 33% to 66% rule. The 7-NI
groups do not differ from vehicle either, as the paper says, though without
correction the higher dose does (p = 0.033). The latency to immobility is 31.8 s
longer with vehicle than in controls, and 33.8 and 34.7 s longer than with the two
doses of 7-NI. Of the four partial claims, `fig1a-open-arm-entries` fails for the
lower 7-NI dose, which does not differ from control even without correction
(p = 0.15, where the paper prints p < 0.05). In `fig1b-open-arm-entries-percent`
the vehicle group is not below control (p = 0.16 over six pairs, 0.080 over
three), and `fig2-social-interaction` depends on the reading, with vehicle at
p = 0.097 over six pairs and 0.049 over three, where it would be reproduced. In
`table3-isi-defeat-behaviour` the correlation of social interaction with the
resident's attack is +0.369, as in Table 3, where the Results call it negative.
Two reproduced correlations need caveats: that of the latencies of threat and
attack in episode 1 falls from 0.638 to 0.161 without one mouse, and that of open
arm entries with social interaction is absent over all 44 mice (r = -0.058).
Round 1 found that two inconsistent total entry values could reverse
`epm-latency-total-entries-ns`, and that the dependence of outcomes on the
Bonferroni family and on the post-hoc test was not fully stated; in reply the
claim was marked as assumed, variants were added and the dependence was stated.
Round 2 found sentences the outputs did not support or did not print, among them
one on the SEMs of Table 1 that rested on four of the 48, which were corrected or
backed with new output. The author asked a reader no questions. The notebook ran
in 12 s at first and 52 s at the end, and no analysis failed.

The latency to the first dip in the hole-board test (LDIPS) holds the same 12
values in the same order in the two 7-NI groups, where no other column has more
than one row in common between them, so one group's data are missing and the files
do not say which (critical, a rating the second round agreed with); the paper does
not report this test and no outcome is affected. The percentage of open arm
entries (PEOA) does not follow from the open arm and total entries (EOA and
TOTALE) in two mice, vehicle + SD mouse 7 (42.86 against 18.75) and 7-NI7 + SD
mouse 4 (40.00 against 57.14), and whether PEOA or TOTALE is wrong cannot be told
(major). PEOA and EOA imply 7 and 30 total entries where TOTALE has 16 and 21, and
with the implied totals the groups differ in total entries (p = 0.017 against
0.064 as deposited), so that `epm-latency-total-entries-ns` would not be
reproduced. The other findings on the data are minor. The splash test values of
vehicle + SD mouse 5 are the means of mice 1 to 4 of its group, which the readme
does not say. Five mice have no place preference values and no reason is given,
where the paper excludes three, and two mice that were analysed spent less than
33% of the 900 s session in the drug-paired compartment before conditioning, the
paper's bound for exclusion. One mouse with no threat in episode 4 has a latency
of 0 s where other absent behaviours have 300 s. The readme does not describe
DIPS, gives no units, does not say which pre-conditioning day PREC is and misnames
two columns, and the table has no mouse identifier. In the paper, the F for the
percentage of open arm entries is printed as 5.526 where the data give 5.256; that
percentage and the social interaction index are reported with the classic ANOVA
though their variances are unequal, where the Methods call for Welch's, which is
significant for both; all 48 SEMs of Table 1 are the SD divided by the square root
of n - 1; and Table 3 lacks two correlations the Results report. The questions put
to the paper's authors are which pairs the Bonferroni correction covered and
whether another post-hoc test was used for open arm entries, their percentage and
social interaction, as Games-Howell gives all the printed levels for the last two;
which value is right in the two mice with inconsistent entries; and which value is
the pre-conditioning time, to what time the 33% and 66% refer and why five mice
lack a score.

The author's points on the protocol: it has two rules for multiple readings, a
match under any reading for an ambiguous number and agreement of all readings for
a method detail, and the Bonferroni family was treated as a method detail; it does
not say which value to use when a deposited column disagrees with its own source
columns, and the deposited one was used, with both shown and an assumption marked;
the severity scale does not consider whether the paper uses the column in error,
and LDIPS was rated critical because nothing in the files shows the error; no
finding kind fits a printed p value that cannot follow from sound files, and
`other`, about the paper, was used; and the handover removes only the "Result"
cells and the summary, so the section comparing post-hoc tests, which is evidence
for an assumption, reaches the verifier, and it was left in for the verifier to
judge.
