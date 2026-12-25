The round-2 revision is finished, and no outcome changed. The verifier agreed with all 37: 20 reproduced, 5 partially reproduced, 1 not reproduced and 11 blocked. I proposed no changes, so no third round is needed. The entry re-ran cleanly in under five minutes, `entry.py check` gives 0 errors, and every number behind an outcome is the same as before. Nothing is committed.

## Added to the notebook
- **Figure 2 supplement:** the record wrongly said the likelihood floor and the finely integrated cost had been run on these four data sets. Both are now run, and every verdict is the same.
- **Other missing variants:** four more claims now print the results their deviations refer to: Figures 2B–C, 3A, 3D (resource per item) and 4A (E7 precision). All give the same outcome.
- **Agreement of starting points:** this is now printed for every model with starting points, with and without the floor, in E1 to E6 and in E7. The non-parametric model has none, so a finer search was run instead; it finds no better fit. Each claim's deviation now quotes its own figure.
- **Floor effect:** a new cell shows how the floor changes the five equal-precision differences.
- **Copied subjects (the critical finding):** the cell now lists everything the data files hold, which confirms that nothing in them marks the copies. The verifier agreed with `critical`, so the rating stays.

## Corrected
- **Lambda bound:** S6 of E7 is effectively at the upper bound (0.998), while S12 of E1 is only near it (0.964).
- **Overlap comparison (Figure 3B):** two of the equal-precision models do about as well as the rational model on variance and fall behind only on kurtosis. The third equal-precision model is now tested too.
- **Peak claims:** the text now says which readings match with the floor and which without it.
- **Smaller fixes:**
  - The deposit has six Matlab files, not five.
  - The code disagrees with the paper in four places, not three.
  - The floor shifts four of the five equal-precision differences, not all of them.
  - Kurtosis overlap in E7, the Figure 3A script finding and the run time are also corrected.

## Not done
- **Still unexplained:**
  - the E2 parameters and lambda in E1
  - the larger fixed-resource difference (16.85 against 13.9)
  - the opposite sign against the equal-precision power law
- **For the paper's authors:** whether they used the likelihood floor, which cost function they took from Sims, and whether 0.08 in the Figure 6 legend is a misprint. These questions are in the record.
- **For a reader:** I added no question, because the verifier found no misreading that changes an outcome.
- **Not checked:** the published figures, because no PDF was supplied.
