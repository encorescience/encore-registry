The round-1 revision is done, and one outcome changed. The final clean run passes with 0 check errors, and nothing is committed. The attempt now has 12 claims reproduced, 1 partially reproduced, 4 not reproduced and 1 blocked, the same outcomes the verifier gave.

## What changed in the outcomes
- **`fig1d-rate-medial-bias`: reproduced → partially reproduced.** I had used too lenient a standard error for part (3). With the bootstrap standard error of the RMS difference, which the criterion asks for, part (3) fails under every seed.
- **The failure is noise, not a level effect.** Two random draws at the same 80 dB differ by 1.83 deg on average, as much as the two highest levels differ from 80 dB (1.83 and 1.86 deg).
- **`exp1-no-response-bias` and `exp2-response-bias`** stay not reproduced, but are now marked as resting on an assumption: that pure tone thresholds (PTA) enter unscaled.

## For round 2 to look at
- **One variant matches the paper's −0.60 intercept.** With PTA centred and intensity in dB SPL, experiment 2 gives −0.586 (t = −20.6), inside both tolerances. I did not count it, because the claims file makes centred PTA a variant. The notebook and the record both say so.
- **The Figure 1C trend test is weaker than I had reported.** On the Methods' levels, now the main ones, the "no trend" reading fails in 6 of 15 runs. The criterion is still met in 14 of 15, through its second reading.

## Added or corrected
- **Intercept:** 100 simulated experiments, fits from other starting values, and the random-effect correlations for nearly every fit. They support the verifier's view that −0.60 is an artefact of the model.
- **PTA scaling:** centred and z-scored PTA are now run with all 16 readings and counted separately. Two of those 64 fits (one combination in experiment 1) failed and are reported.
- **Origin of the tables:** "matched to rounding" was overstated. 18 of 20 values match at the printed decimals, and the other two are off by less than 0.01. The text now says that I added the fixed intercept to the script's model.
- **Printed for checking:** the R script's models, the main parts of the Matlab code, and the file list.
- **The TCY file:** it is explained as a likely mistyped name.

## Not done
- **No comparison with R's `nlme`:** R is not in the entry's environment. I removed the earlier statement that the two agreed, since the notebook does not show it.
- **Equation 1 could not be checked against the supplied text**, which lacks it.
- **No question for a reader:** the verifier found no misreading in the claims file.
- **No `findings` block in the verification round:** no finding is rated critical.

The modified files under `tools/` were already changed before this run, and I left them alone.
