**Checker result:** `claims/reinke-2026.yaml: 57 claims, 57 quotes, 64 statistical values, 0 problems`. This is with the text of both supplement `.docx` files added. Run on the `.txt` alone it reports 15 problems, all from Supplement A or B claims, because the `.txt` has no supplement text.

I also recomputed the tests from the counts in Tables 1 to 5. They agree with the printed statistics, apart from simulation noise in some p-values. The numbers taken from the supplementary figures match the images.

**Changes, by claim**
- **All claims with a one-participant tolerance:** the tolerance was measured from rounded percentages, so a count one person away could fail (3 of 98 is 3.06%, outside 2.0 ± 1.02). I added 0.05, rounded up, and explained it in the header.
- **`fig7-language-reversal-most-common-1rfs`:** tolerance widened to 6.39 for right-handed females, because the printed 27% is really 5 of 18 (27.8%).
- **`supb-mean-faces-reversal`:** tolerance widened to 5.6 for the printed 32.8%, because the figure shows 31.8% (7 of 22).
- **`supb-mean-mixed-males-unchanged`:** the paper's sentence also covers left-handed males and compares two measures. The statement, expected values and criterion now do too.
- **`fig2-two-reversals-not-rarer`:** the criterion now also tests the statement's second sentence, that the most common pattern after typical segregation has two reversals.
- **`fig7-males-2rfs-left-crowding` and `fig7-females-2rfs-left-crowding`:** the criteria now require the rare patterns to occur in the groups named. In left-handed males, left crowding must also be the most common of the three two-reversal patterns.
- **Header:**
  - The within-group test over all patterns is now cited to the Results, because the Methods name only the pairwise tests.
  - The sign of the peak-to-peak amplitude is marked as inferred.
  - One more contradiction between Supplement B's text and its Figure 3 is listed.

**What remains open**
- **Methods details:** artifact and epoch rejection settings, how a peak is defined, and which trials enter the ERP are not in this paper. It refers to Reinke et al. (2026) for preprocessing, which was not supplied. The file names the possible readings.
- **Outside data:** the paper analysed preprocessed data from the OSF, and the handedness scores are there too. If the dataset lacks those scores, every claim by handedness needs that source.
- **Not checked:** I did not re-read the R script on the OSF, and main Figures 1 to 7 were not supplied. No criterion rests on either alone.

**Ready for an attempt: yes.** The `checks` entry is added with `ready: true`, and nothing was committed.
