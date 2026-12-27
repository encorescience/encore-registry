I wrote two new files and committed nothing: `docs/pilot-notes/giancardo-2016-01.md` and `summaries/giancardo-2016-01.md`. The summary is 119 words. The task pointed to `targets/dandisets.json`, but this dataset is listed in `targets/physionet.json`. Its `catalystneuro` field there is empty, so the second paragraph does not open with the conversion sentence.

# giancardo-2016, Giancardo et al. 2016

Thirteen claims reproduced, three partially, one not reproduced and seven
blocked, all seven for missing data. No outcome rests on an assumption. The
first verification round agreed with 21 of the 24 outcomes and gave
`fig3-aft-auc` as partially reproduced, `fig3-nqi-vs-aft-delong` as not
reproduced and `fig3-aft-vs-skt-delong` as reproduced where the record had
blocked all three; the author took all three, as the two DeLong tests use only
the tapping scores, which the dataset holds, and not the adjusted p-value of
`fig3-aft-auc`. The second round agreed with all 24 and proposed no change, so
there was no third round. It pins version 1.0.0, the only published version.
The paper, Giancardo, Sanchez-Ferro, Arroyo-Gallego et al., "Computer keyboard
interaction as an indicator of early Parkinson's disease" (Scientific Reports
6, 34468), logs the key hold times of 85 subjects in two Madrid cohorts
(Early-PD, 18 PD and 13 controls; De-novo, 24 drug-naive PD and 30 controls)
while they type for about 14 minutes, and scores 90 s windows with an ensemble
of 200 linear SVRs trained on UPDRS-III to give nQi, which it reports
separates PD from controls with an AUC of 0.81, better than alternating finger
tapping and single key tapping, and with AUCs of 0.92 and 0.77 when trained on
one cohort and tested on the other. The claims were written from the version
of record without its supplement and with its display equations lost, and the
paper links no code, so nQi was recomputed under 288 combinations of the
claims file's readings O1 to O6, with the deposited `nqScore` as a variant.
The nQi AUC (0.777 under the first listed combination, 0.735 to 0.802 over
all), the cross-cohort AUCs, the window-level AUC, the Table 2 cut-offs, the
tapping and UPDRS-III means and the typing duration reproduce. `table1-nqi-means`
is partial because no combination puts both means in tolerance (control mean
0.067 to 0.082 against 0.060), and `fig3-nqi-vs-skt-delong` because DeLong's p
is 0.0089 to 0.099, never below 0.001. `fig3-nqi-vs-aft-delong` is not
reproduced: nQi has a lower AUC than alternating finger tapping in all 288
combinations and with the deposited `nqScore` (z = -0.66, p = 0.51). The
adjusted group differences of Figure 2, the covariate claim of Table 1 and the
matching of Table 3 are blocked; a variant with typing speed as the only
covariate gives nQi p = 3.6e-04, and the typing speed part of Table 3 holds.
`fig3-nqi-auc` is reproduced on its AUC criterion alone, and its statement's
"best of the three motor measures" fails, which round 1 called a misreading by
the claims file and which went to a reader in `questions/giancardo-2016.yaml`.
Round 1 also asked for the typing speed term of the logistic model, the CIs
over all combinations, the alternating tapping AUC under other handling of the
9 missing subjects and the Table 2 matches by target scale, all of which were
added; round 2 found a sentence on the single key tapping p-value and one in
the summary that the outputs did not support, which were corrected. The
author's run took about an hour (18:30 to about 19:31 UTC), and the notebook
ran in 747 s with a peak of 0.36 GB, about 25 minutes for the full entry run
after the revisions; nothing failed, and the notebook was re-run once after its
header was rewritten so as not to show outcomes to the verifier.

The dataset holds no sex, age, years of education or disease duration for its
85 subjects (major); the ground-truth tables have only pID, gt, updrs108,
afTap, sTap, nqScore, typingSpeed and the file names, so the paper's Table 3
and all its adjusted tests cannot be repeated, and `fig3-aft-auc` can be tested
only for its AUC. The deposited alternating finger tapping scores give a
control mean of 128.99 (SD 27.85) where Table 1 prints 128.37 (28.85), and an
AUC of 0.833 on the 76 subjects with the test where the paper reports 0.75
with a CI of 0.64 to 0.83 (0.811 to 0.815 with the 9 missing set to the mean
or median of the others); with these scores alternating finger tapping
separates the groups better than the deposited nQi (0.807), the reverse of the
paper's ranking, and the files cannot show whether the difference lies in the
scores or in the paper. The deposited `nqScore` gives Table 1's nQi means and
Table 2's rows exactly, while the recomputed nQi has a Spearman correlation of
0.68 to 0.85 with it. 819 of 177513 keystroke rows, in 78 of 116 files, have no
press time, which the deposited loader drops but nothing documents. The
keystroke files have no header, and only the loader's code shows that the
columns are key, hold time, release time and press time. By the Unix times in
the file names, the two typing tests of 8 of the 31 Early-PD subjects are
outside the Methods' 7 to 30 days between visits, 3 being 5.0 to 7.0 days and
5 being 30.0 to 50.0 days apart. In the paper, the Figure 3 legend and Table 1
give 42 PD and 43 controls for every measure although 5 PD and 4 controls lack
alternating finger tapping, and the adjusted p-value of single key tapping is
0.35 in the Results and 0.035 in Table 1. Questions are put to the paper's
authors on how v_de is summarized over a window, how the histogram is
normalized, whether the features are standardized before the SVR, what the
normalized UPDRS-III target is, and how the two Early-PD sessions are combined
and which keys and cleaning rules were used.

The author's points on the protocol: the rule that a claim depending on a
blocked claim is blocked for the same reason hid that the data reverse the
paper's ranking of nQi over alternating tapping; a criterion that passes on
any one of 288 combinations is a weak test; there is no outcome for a criterion
that can be decided only in part; one random generator per claim does not fit
scores that several claims share, and nQi was computed once with the seed of
`fig3-nqi-auc`; it does not say whether outputs the dataset already holds, here
`nqScore`, count as a reading, and they were treated as a variant; a notebook
header that shows outcomes would pass them to the round-1 verifier, so it lists
only which claims are tested or blocked; and the clock check does not apply to
files that each hold a single stream, so hold times and visit spacing were
checked instead.

---

In this dataset the paper's central result holds: the nQi score, recomputed from typing hold times, separates early Parkinson's disease from controls about as well as reported (AUC 0.777 against 0.81), also when trained on one cohort and tested on the other. The claim that nQi beats alternating finger tapping does not hold, because the deposited tapping scores separate the groups better than the paper reports. The group differences adjusted for sex, age and education, and the matching of groups on these, could not be tested, as the dataset lacks these variables. The nQi group means and margin over single key tapping hold only in part, as the exact method could not be recovered; cut-offs and clinical scores reproduce.
