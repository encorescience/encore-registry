# sqalli-2022, Tahri Sqalli et al. 2022

One claim reproduced, four partially, one not reproduced and three blocked, all
three for missing data. One outcome, `total-fixations-kruskal-wallis`, rests on
an assumption, the mapping of the files' ten groups to the paper's five
categories. Both verification rounds agreed with all nine outcomes, so there was
no third round. It pins version 1.0.0, the only published version; the paper
cites none. The paper, Tahri Sqalli et al. (2022, JMIR Medical Education), has 63
participants of five levels of expertise (medical students, nurses, technicians,
fellows and cardiology consultants) interpret 10 ECGs for 30 s each while a
Tobii Pro X2-60 records their gaze, and reports that accuracy rises with
expertise, that total fixations differ between categories (Kruskal-Wallis P =
.03), with consultants lowest and students highest, that technicians revisit
leads most and consultants least (ANOVA F = 30.56, eta squared 0.36), and that
consultants and fellows target specific leads while nurses and technicians scan
all 12. The claims were written from the version of record without its figures
or its four Multimedia Appendices, which hold the answer options, the AOI grid,
the ECG definitions and the heat maps; the paper links no code. The dataset holds
iMotions summaries per AOI for 63 participants and 10 ECGs, in two AOI layouts,
with no gaze samples, fixation sequences or answers, so the three accuracy claims
(the accuracy by category, its chi-square test and the accuracy per ECG) are
blocked. Fixations per lead reproduce with each grid lead AOI as a cell (students
10.82, technicians 11.13, nurses 9.53, fellows 10.62, consultants 5.72). Total
fixations are partial: all five medians are within tolerance and consultants are
lowest, but technicians, not students, are highest (by 71.5, Mann-Whitney p =
0.549). The Kruskal-Wallis test gives H = 8.44, p = 0.077, and no reading of
eight reaches p below 0.05, though moving one participant between nurses and
students does in some cases (5 of 15 nurse moves with the 12 standard leads).
Revisitations are partial, with technicians highest and consultants lowest in all
16 readings but the technicians' tolerance of 0.06 never met; the ANOVA is
significant (F = 4.49, eta squared 0.236) in 48 of 56 readings, none with F and
eta squared within tolerance; and the heat-map strategies hold three of four
orderings by the number of leads fixated. One question went to a reader in
`questions/sqalli-2022.yaml`, whether the per-lead cells are the 12 standard
leads or every lead AOI of the grid; the reader amended both per-lead criteria
to accept either, and `fixations-per-lead-by-category` moved from partially
reproduced to reproduced. Round 1 asked for the ANOVA over visited cells only, a
test of the short displays, the spread for the reproducing per-lead reading, the
fixation filter the PhysioNet page gives, single-participant reassignments for
the Kruskal-Wallis test and the text of Table_2_ECG_abnormalities.pdf; all were
added, and the Kruskal-Wallis outcome was marked as resting on the group
mapping. The consultants' median display time is 179.7 s, against 300.8 to 301.3
s for the others, and shorter viewing explains most of their low totals, not all.
Round 2 found sentences the outputs did not fully support, on the consultants'
viewing, the 12-lead ratios, the heat-map differences, a hard-coded gender count
and the run time, which were corrected. The author's work took about 16 minutes
(22:08 to 22:24 UTC), and the notebook ran in 9 s at first and about 6 s at the
end; the first scratch commands failed on a missing pandas and a column name that
clashed with a pandas method, both fixed.

The dataset holds no diagnosis chosen by the participants and no answer key
(major), so the accuracy of interpretation, the first of the paper's three
hypotheses and its Figure 1, cannot be computed, though the paper says the
responses were recorded; the 49 mouse clicks it records are on the ECG AOIs. The
participants' groups differ from the paper's Table 1 (major): the files have ten
Group values, including two general doctors and one resident the paper does not
list, and give 5 junior and 11 senior students (paper 9 and 10), 15 nurses (paper
14) and 10 fellows (paper 11), and 52 male and 11 female where the paper gives 51
and 12, so the paper's five categories cannot be rebuilt exactly. The dataset's
own documentation disagrees with its files: Table_1_Demographics.pdf gives 5 CCU
nurses and 4 general nurses where the Group column has 3 CCU Nurse and 6 Nurse,
and Table_3_Eye_Tracking_Features.pdf lists five Group values where the files
have ten. 139 of 630 ECG displays last less than 29 s (the shortest 2.8 s), in 19
of 63 participants, most of them consultants and fellows, where the documentation
gives a fixed duration of about 30000 ms. Revisit_F_Revisits and
Revisit_G_Revisits are documented as the number of revisits but are never 1, so
they appear to count visits when there is more than one. Some AOI labels are
wrong (two II-3 VTach and no II-4, V3-3 NSR where V1-3 is, three labels ending in
"copy"), and age is 0 for 54 of 63 participants. In the paper, the ANOVA's F,
critical F and eta squared fit no single design, Cramer V 0.36 with P = .02 does
not fit a table of all 630 answers, and the fixation table is cited as both Table
2 and Table 3. Four questions are put to the paper's authors: where the general
doctors and the resident were analysed and how the student counts arise, whether
the fixation count per lead is over the 12 standard leads or every grid lead AOI
and is a mean or a median, which revisit value was used and over which AOIs, and
the unit of the ANOVA.

The author's points on the protocol: a criterion with no partial rule leaves it
open whether a near miss is partially or not reproduced, and the general
definition was used; a data column of ambiguous meaning is not covered by the
step on method details, and both readings were run; the clock check assumes a
contrast between conditions where there are no time series, and AOI times were
checked against display times; the choice of group mapping was handled as a
method detail and also recorded as a finding; and it does not say whether viewing
the AOI figures counts as downloading data, and scratch copies were kept under
`$TMPDIR` only.

---

The eye-tracking findings held in part in this data, and the accuracy findings could not be tested, as the dataset holds no participants' answers and no answer key. Consultants made the fewest fixations and fixations per lead matched the paper, but technicians, not students, made the most, and the difference in total fixations between categories was not significant (p = 0.077), a result that rests on how the files' ten groups map to the paper's five. Technicians revisited leads most and consultants least, with a significant but weaker category effect than reported. Consultants and fellows spread their fixations over fewer leads than technicians, but fellows not fewer than nurses.
