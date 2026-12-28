I wrote `claims/walch-2019.yaml`. The quote checker passes: 19 claims, 17 quotes, 0 statistical values, 0 problems. The only em dashes in the file are inside one verbatim quote from the paper.

**Text read:** the version of record, from the open-access text in Europe PMC (PMC6930135). That covers the main text, Methods, Tables 1 to 9 and all figure legends. The tables come out flattened cell by cell; I confirmed their column order against the paper's table code.

**Code read:** github.com/ojwalch/sleep_classifiers at commit 7f2b521 (2019-08-20, the version nearest publication), checked against the latest commit c357a9a.

**Claims:**
- 19 claims, all findings (no link claims).
- 17 have quotes. The other 2 are `inferred`: the Table 1 sleep summary and the Tables 2 to 5 values.
- Statistics: none. The paper reports no statistical test or interval for any finding.
- 18 claims have criteria. 15 test the Apple Watch dataset. The 4 MESA claims are `data: elsewhere`: the data are at NSRR (sleepdata.org) and need an access request.

**Details the paper leaves open, and the readings named:**
- **Monte Carlo splits:** the Methods say 50 for sleep/wake; the code runs 20. The Methods' 50 is used, with 20 as a variant.
- **Wake threshold (Figs 5 and 6):** 0.3 in the paper; the code has 0.37 at 7f2b521 and 0.5 at the latest commit. Both code values are variants.
- **Table 1 epochs:** (a) the whole PSG record, or (b) only the epochs where PSG, motion and heart rate overlap.
- **Kappa for the neural net at 93% sleep correct:** 0.449 in Table 5, or 0.455 in the Discussion (Table 5's value at 95%).
- **"14%" and "5%" clock proxy gains:** read as percentage points. A relative reading would give 26% to 28% from the tables, which doesn't match.
- **"15 to 25%" heart rate gain for NREM/REM:** (a) percentage points at 60% wake correct, (b) relative gain, or (c) percentage points averaged over the Figure 4 curve.
- **"Other feature sets" in the motion-weakest claim:** (a) all three others, or (b) only the two sets that combine motion and heart rate. Table 6 puts k-nearest neighbors with heart rate alone below motion alone.
- **Thresholds set by me, not the paper (named as open in the criteria):** for "few improvements" when adding heart rate (AUC change under 0.03, wake-correct change under 0.05), and the Spearman measure for the Bland-Altman trend.
- **Tolerance:** widened for the roughly 3% k-nearest-neighbors gain (0 to 0.06 holds), with the reason given.
- **Split seed:** not given; a standard seed is used, and near-ties in AUC (within 0.005) count as ties.
- **Heart rate normalization:** the code's reading is followed.
- **MESA mean age:** 68.78 in the text, 68.82 in Table 7; either holds.

**Missing from the paper:** the supplement's content. Supplementary Table S1 (hyperparameters) and Figures S1 to S4 are not in the text; only the S1 to S4 legends are. The hyperparameters come from the code, and no claim rests on S1 to S4. So the cosine and time-since-onset clock features, compared only in Figure S4, are not covered.

**For the author to find:** whether the dataset holds the steps data or the clock proxy predictions. The archive description lists only acceleration, heart rate and sleep labels for 31 subjects, and the clock proxy claims need one or the other.
