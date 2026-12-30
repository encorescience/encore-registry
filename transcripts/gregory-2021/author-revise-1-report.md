Round 1 of verification is answered and no outcome changed: 24 claims are reproduced, 4 partially reproduced, 2 not reproduced and none blocked. The verifier agreed with all 30. The final full run passed in 368 s, `entry.py check` gives 0 errors, and nothing is committed or pushed.

## Weaker results than round 1 showed
- **Theta interaction over all electrodes (`encoding-theta-interaction-all-electrodes`):** the claimed absence rests on one participant. P is 0.119 with all 47, but 0.006 without sub-02. It stays reproduced because the claim is judged on the paper's test, which has all 47. I added this as a new finding, and round 2 should look at it.
- **Theta with the non-social cue (`fig4b-encoding-theta-nonsocial-higher-valid`):** the effect is fragile. With one participant left out, P ranges from 0.009 to 0.057 and is not below 0.05 in 13 of 47 cases. The topography claim depends on it.

## Added to the notebook
- **Authors' scripts:** the lines that set the methods are now printed, and they confirm what the notebook said. None of the deposited code files contains ERP code.
- **Reruns:** I corrected the seven miscoded trials, and separately left out the cut-off participants and the noisy trials. No outcome changes, but the all-electrode interaction becomes significant in some of these sets.
- **Cluster test rule:** holding one tail's P against 0.05 lets about 10% of simulated data sets without an effect pass. The text now says so.
- **Independent check:** power for one participant and the four encoding cluster tests match MNE-Python, under settings both packages have.
- **Smaller checks:** I added the wavelets' reach past item onset, cue direction against the behaviour table, and the rating scale items from OSF.

## Corrected
- **Sub-36:** its 53 missing trials were rejected by eye, which the file's own history records. The finding had said no file mentions the missing trials.
- **ICA components:** the count now covers all 47 files, not 44.
- **Reaction times:** the notes now say the mismatch looks like medians the paper does not report.
- **ADAN:** the text now says these results should not be read as attention effects.

## Not done
- **FieldTrip itself was not run**, because it needs MATLAB. The script's common threshold and minimum of two neighbours are therefore not checked against it.
- **ERP time zero is still open.** It remains a question for the paper's authors, and the 2.5 s version stays a variant.
- **No question for a reader was added**, since the verifier found no misreading in the claims file.
