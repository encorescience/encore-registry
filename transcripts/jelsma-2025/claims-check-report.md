**The claims file is ready for an attempt (`ready: true`).** I made seven corrections and added the `checks` entry. No claim ids changed.

**Checker**
- With the main text and the supplement's text: `20 claims, 20 quotes, 7 statistical values, 0 problems`.
- With `paper/10.1016-j.ynirp.2025.100274.txt` alone, as the task's command has it: 5 problems, all `QUOTE NOT FOUND`. Those five quotes come from the supplement, which is only in `paper/` as a Word file. I extracted its text to a temporary folder for the first run, so anyone running the command as written will still see the five.

I also read the supplement's figures and the authors' code, at the commit the file cites.

**Changes, by claim**
- **Header, effective networks:** the baseline of -2 to -0.1 s was listed as something the Methods leave open, but they name the 2 s before stimulation. It is now a variant from the code. The code's different choice of reference signals was missing and is added as a variant.
- **Header, FDR correction:** that the 13 patients form the family of tests is now cited to the code, as the Methods do not say it.
- **`fig4a-ji-above-chance`:** the criterion required two readings of which matrix entries are tested. The code settles this with the whole matrix, so that is now followed, and testing each pair once is a variant.
- **`figs5-betweenness-correlation`:** added the Discussion passage that states the lack of a consistent correlation. Also noted that Figure S5 draws fit lines only for patients 1, 2 and 5.
- **`fig7b-np-predicts-scd`:** removed an interpretation the cited passage does not make, and added the p-value to the statement.
- **`fig7b-model-r2`:** the statement interpreted the two R2 values, which the paper only prints. It now gives the values alone.
- **`soz-share-of-nodes`:** added the medians that Table 1's counts give, 19.0% for eleven patients and 18.0% for all 13. The wording on patients 9 and 13 now matches the code.

**Still open (recorded in the file)**
- The images of Figures 4, 6 and 7 were not supplied, so per-patient values and the elimination t-values could not be checked.
- The printed p < 0.0001 for node proximity does not fit t(852) = -3.47, which gives about 0.0005. It does not decide the outcome.
- The paper does not say how the R2 values were computed, or whether the densities are medians or means.
- The paper gives no measure for "often low" node proximity or for "differed per patient", so those criteria are the registry's own readings.
- The post-hoc power analysis (N > 150) has no claim, because neither the paper nor the code gives its method. The other main findings each have one.
