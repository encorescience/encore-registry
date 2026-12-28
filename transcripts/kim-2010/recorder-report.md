# kim-2010, Kim et al. 2010

Four claims reproduced on the dataset, six partially and one not reproduced;
none is blocked. One outcome, `table2-no-sex-effect-low-frequencies`, rests on
an assumption: that p < 0.05 is the level below which Table 2 calls an effect
significant, as the claims file directs. The first verification round agreed
with 10 of the 11 outcomes and gave `table2-age-effect-all-frequencies` as
partially reproduced where the record had reproduced, because the notebook let
140 subjects who break the paper's rule on asymmetric hearing decide; the
author took it, and the screened sample now decides every claim. The second
round agreed with all 11, and nothing was proposed after it, so there was no
third round. It pins version 1.0.0, the only version. The paper, Kim et al.,
"Sex Differences in a Cross Sectional Study of Age-related Hearing Loss in
Korean" (Clinical and Experimental Otorhinolaryngology 3(1), 27), measures
pure-tone thresholds at six frequencies from 0.25 to 8 kHz in 214 men and 902
women seen at a health promotion center in Daegu from January 2004 to September
2005, and reports that thresholds rise with age at every frequency, faster at
the higher ones, that women hear better than men at 4 and 8 kHz after adjusting
for age, and that men's thresholds rise faster than women's at those two
frequencies. The claims were written from the PubMed Central text, with Tables 1
and 2 and Figures 1 to 3 read by eye from their images; the paper links no code.
Every claim could be tested, but on a larger, overlapping sample of 876 men and
3,068 women tested to April 2010, as the paper's own subjects are not marked.
All 12 correlations of threshold with age are positive with p < 0.001, by
Pearson and Spearman, and the mean threshold rises at all 54 steps between
decades. The slopes at 4 and 8 kHz are 0.740 and 1.136 dB per year in men and
0.592 and 0.970 in women, against at most 0.372 and 0.400 at the lower
frequencies. The men's slope is greater at 4 and 8 kHz under both tests of the
difference, though only 34 to 38% (interaction) or 18 to 23% (separate slopes)
of subsamples of the paper's size show it. The partial claims mostly miss on
size: 23 of 24 reference means for men and 21 of 30 for women are within
tolerance, the sex coefficient is -7.091 dB at 4 kHz against -6.654, inside 10%,
and -5.632 at 8 kHz against -4.903, outside, and two of the four printed slopes
are within 10%, both in women. The age coefficients at 1 and 2 kHz miss the
lowest values allowed by 0.006 and 0.004 dB per year, and with the 140 subjects
kept all six are within tolerance. The two claims of absence do not hold in
full. The sex effect is significant at 0.25, 0.5 and 1 kHz, with higher
thresholds in women, but is under 0.7 dB; at p < 0.001 none is significant and
the claim would be reproduced. Slopes differ at 0.5 and 1 kHz, with a faster
rise in women. None of the four sex effects is significant in 54.6 to 61.8% of
subsamples of the paper's size, and none of the four slope differences in 41.8
to 49.6%, so the record says the paper's results are compatible with these data.
Round 1 also found that the subsamples were drawn without replacement and from
all rows only, that unequal variances were not checked and that the caption of
Table 2 adds "and vice versa" to its model, which the claims file does not
mention; in reply the subsamples were redrawn with replacement from both
samples, HC3 standard errors were added, which change no outcome, and the
caption went to a reader in `questions/kim-2010.yaml`. If it means a second
model with age as the grouping factor, the low-frequency sex claim would be
partially reproduced. Round 2 found sentences to correct, none of which changed
an outcome, among them that the paper leaves its asymmetry rule open. The
notebook ran in 61 s at first and 127 s at the end. No command failed in the
author's run; in the second revision the repository tests did not run, as
`pytest` was not installed.

Nothing in the file marks the subjects used in the 2010 paper (major): there is
no test date, flag or subject identifier, the rows are sorted by sex and age,
and the 214 men and 902 women cannot be rebuilt from the 910 and 3,174
deposited. 140 of the 4,084 subjects (34 men and 106 women) have more than 15 dB
between the ears at 0.5, 1 or 2 kHz, with differences up to 40 dB, though the
README and the archive page say that such subjects were excluded (major); in 101
of them the largest difference is 20 dB, one step over the limit, and leaving
them all out moves the age coefficients at 1 and 2 kHz just outside tolerance.
The other findings on the data are minor. `hearing_thresholds.csv` has no header
row and the README does not say so, so a default read with pandas takes the
first subject as column names and leaves 4,083. The README keeps template text:
the threshold range is given as [MIN] to [MAX] (it is -15 to 110 dB HL), a note
asks to rename the data file, and the DOI in the citation ends in xxxxx. In the
paper, the men's means at 1 and 8 kHz in Table 1 are printed one row too high;
the data support this at 8 kHz, where the printed values for ages 30 to 59
differ from the dataset's by 6.5 to 23.6 dB and the corrected ones by at most
2.6 dB, and at 1 kHz for two of three age groups. Table 2 heads its values
"Correlation coefficient (r)" although they run from -6.654 to 1.093, and they
were read as model coefficients. The Abstract says the slopes were estimated for
each ear, while the Methods average both ears. Four questions are put to the
paper's authors: which significance level Table 2 uses, which test compared the
slopes, whether the 2010 sample included subjects with more than 15 dB between
the ears, and what "and vice versa" means in the caption of Table 2.

The author's points on the protocol: it does not say how to judge a claim when
the dataset is a larger, unmarked superset of the paper's sample, and all rows
were tested, with subsamples added; it does not say what to do when the data
break an exclusion rule that both the paper and the README state, and both
versions were run; the five-seed rule covers results that depend on random
draws, not supporting analyses, and all five seeds were reported anyway; the
severity ratings do not clearly fit a wrong description that can be checked from
the values, and the 140 subjects were rated major because they change an
outcome; no finding kind clearly fits a table without column names, and
`metadata_insufficient` was used; and the rule against embedded numbers does not
mention the paper's own values, which were copied from the claims file, labelled
as such, for comparison only.

---

The paper's main findings on age and sex in hearing loss hold up in this data, a larger sample overlapping the paper's. Hearing thresholds rise with age at every frequency, faster at high frequencies, and at the highest ones women hear better than men and men's thresholds rise faster. The size of these effects matched only in part, with some mean thresholds and yearly rates off the printed values. The reported absence of a sex difference at lower frequencies did not reproduce: women had slightly higher thresholds at most of them, by under 0.7 dB, which the larger sample likely helped detect. The paper's own subjects could not be tested separately, as the dataset does not mark them.

---

This dataset has no entry in `targets/dandisets.json`. I used its entry in `targets/physionet.json`, where the `catalystneuro` field is empty, so the notes do not mention a conversion.
