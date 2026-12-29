# calderon-juarez-2023, Calderon-Juarez et al. 2023

Nine claims reproduced on the dataset, eight partially and three not
reproduced, and one, `fig2-surrogate-similarity`, is blocked as
`methods_underspecified`, because the paper shows one example by eye without
naming the subject or a measure of similarity. Eighteen outcomes rest on an
assumption, above all the rule that picks a clean 5-min segment and leaves out
recordings, which the paper does not give, and four are marked seed sensitive.
The first verification round agreed with 19 of the 21 outcomes and gave
`fig5-fewer-nonlinear-older` as not reproduced where the record had partially,
and `fig6-lower-bmi-nonlinear` as partially reproduced where it had reproduced;
the author took both. The second round agreed with all 21, and nothing was
proposed after it, so there was no third round. It pins version 1.0.0. The
paper, Calderon-Juarez, Gonzalez-Gomez, Echeverria and Lerma, "Revisiting
nonlinearity of heart rate variability in healthy aging" (Scientific Reports,
doi:10.1038/s41598-023-40385-1), takes 5-min resting ECG segments from 1026
healthy volunteers, compares linear indices and two recurrence plot measures,
determinism (DET) and laminarity (LAM), across age groups and sexes, and tests
each series for nonlinearity against 99 surrogates. It reports that nonlinear
series are fewer after 30 years of age and more frequent in women, and go with
a lower BMI and heart rate (HR). The claims were written from the full text and
the supplement without the figure images, so values printed only in Figures 1
to 7 are not expected; the paper links no analysis code of its own, and the
code of the two third-party tools it names was not read. The rule here keeps
1053 subjects. The Table 1 claims reproduce, with or without the selection. HR
does not differ from the 18-29 years group in any of 10 comparisons, SDNN and
RMSSD are lower in 15 of 20, and age has a significant effect on five of six
variables, HR having p = 0.063 against 0.021 in the paper, or 0.018 with type
II sums of squares. The claim that age and sex do not interact is not
reproduced, as LF/HF (p = 0.010), DET (p = 0.038) and LAM (p = 0.0095) show an
interaction; for DET and LAM it rests on the 70+ years group, but the outcome
is the same under every selection of subjects tried. Nonlinear series are more
frequent in women than in men by DET (66.7% against 47.3%) and by LAM (47.9%
against 35.1%), and HR is lower in subjects with nonlinear series. The share of
nonlinear series is lower than at 18-29 years in all ten comparisons, but with
p < 0.05 in five, where six are needed for a partial reproduction; over five
seeds the count is 5, 6, 7, 5 and 6, so this outcome should be quoted with that
caveat. BMI is lower in subjects with nonlinear series by DET (p = 2.7e-06) and
not by LAM (p = 0.073, below 0.05 under two of the five seeds). In the logistic
regression for DET every older group has an odds ratio below 1, though the 70+
years group only just (p = 0.046), and HR has an effect while BMI does not; for
LAM one of the four judged age groups is significant, and HR has an effect (p =
4.1e-06) where the claim has none. Round 1 found that Keylock (2010), which the
paper cites, specifies a wavelet filter of 32 taps where the main run used 16,
that the Theiler window of 1 set by the claims file differs from the window
equal to the delay in the authors' earlier study, that the selection rule can
keep irregular rhythms, and that DET calls many simulated linear series
nonlinear; in reply the 32-tap filter became the main run over five seeds,
which changed the two outcomes, and every claim was also computed without
subjects 0505 and 0686, whose rhythm the paper would probably have excluded,
which moves only `fig7-det-age`, to partially reproduced. Round 2 found
statements the outputs did not support, among them that all twelve BMI means
are within 0.5 kg/m2 of the paper's, which holds for eleven, and that the
Discussion contradicts the Results on DET and LAM, where its sentence can also
be read as a smaller spread; they were corrected. Two questions went to a
reader in `questions/calderon-juarez-2023.yaml`, how that sentence is meant and
which Theiler window to use; a window equal to the delay would change
`fig4-det-few-differences`, `table2-sex-main-effect` and
`fig6-lower-bmi-nonlinear`. The notebook took 51 minutes at first; at the end
the main notebook ran in 44 minutes and `surrogate_variants.ipynb` in 29. Two
development loads failed because worker processes shared one network
connection, which the checksum test caught, and in the first revision the full
run hit a one-hour shell limit, so the second notebook was run separately.

Two recordings are each deposited as two subjects of opposite sex (critical):
all 15.1 min of record 0093 (female) lie within record 0157 (male), and all
15.0 min of 0467 (male) within 0704 (female), sample for sample, with ECG and
blood pressure correlating at 1.000000. Each pair has the same age group (30-34
years) and BMI (22), at least one sex label in each pair is wrong, and the
files do not say which; leaving out both records of each pair changes no
outcome. The other findings on the data are minor. Record 0400 has a header and
a line in RECORDS and `subject-info.csv` but no signal file. 25 of 1121
subjects have an empty Age_group, and one of them (0335) an empty Sex and BMI,
which the project page does not mention, while the paper counts 24 subjects of
unspecified age. 621 records hold two ECG channels, ECG1 and ECG2, where the
project page describes one, lead II, and nothing in the files says which
channel that is. The project page gives recording lengths of 8 to 45 min, but
the longest signal is 36.1 min, as in the paper. The paper leaves out 71
recordings without listing them or giving the rule, where the rule used here
leaves out 41, and the largest relative difference is in women of 70 years or
more, 17 in the paper and 26 here. Its Methods say the surrogates were made by
gradual wavelet reconstruction (GWR), while the Figure 2 legend and the code
link name PWIAAFT. In this implementation the surrogate test with DET calls
58.0% of 200 simulated linear series with a peaked spectrum nonlinear, and
59.5% with plain IAAFT surrogates, so a series with a strong narrow rhythm may
be called nonlinear by DET without being so. The questions put to the paper's
authors are which recordings and segments were analysed and whether 0505 and
0686 were excluded, whether the surrogate test is one-sided or two-sided,
whether the beat-to-beat or the 3 Hz series was used (with the 3 Hz series the
fall of nonlinearity with age and the difference in BMI are not found), which
settings the recurrence plots and the wavelet surrogates had, over which
comparisons the Bonferroni adjustment runs and which sums of squares the ANOVA
uses, whether Figure 7 comes from one regression or several and what its
sentence on the 40-49 years group refers to, and which subject Figure 2 shows
and by what measure the textures are similar.

The author's points on the protocol: the criterion sets the Theiler window to 1
while the authors' cited study uses the delay, and the criterion was followed
with the other shown as a variant; the protocol lists the paper, its supplement
and its code as sources and mentions cited methods only for assumptions, so
details from references 14 and 24 were recorded as assumptions; each claim has
its own seed, but ten claims share one classification, and the seed of
`fig5-fewer-nonlinear-older` was used for all of them; it says to count a
duplicated recording once but not which record to keep, and the longer one was
kept; a SHA-256 of each file in the header is impractical for 2,243 files, so
the hash of the checksum list was given and every file checked against it; it
does not mention simulated controls, and one was included, labelled as
simulated and used for no outcome; the handover removes only the result cells
and the summary, so two commentary cells that discuss outcomes by reading
remained; and text edits force a full re-run, which cost another 50 minutes for
two percentages and a legend.
