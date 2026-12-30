The round 1 revision is finished: one outcome changed, and 24 of the 25 claims stay reproduced. The final notebook ran from a clean environment in 262 s, and the entry's checks report 0 errors. Nothing is committed.

## Outcome changed
`fig3-walking-task-differences` goes from reproduced to **partially reproduced**, as the verifier judged, and still rests on an assumption.
- **What fails:** the criterion allows two places to read the MMN difference, and they disagree. At the plotted electrodes (Fz and Cz) it isn't larger at Cz when tones are ignored; over frontal electrodes it is.
- **Why I switched:** the paper's sentence compares waveforms, and Figure 3 plots those only at Fz and Cz. Averaged over all 31 electrodes, the difference is about the same in both tasks.

## Added or corrected
- **Model fitting:** the convergence check the verifier asked for showed that some fits had stalled from one starting point. I corrected the optimizer; all models now agree from both starts, and no conclusion changed.
- **Window means:** these are now checked against the epochs for all 36 participants, and they match.
- **Tables 1 to 4:** the paper's values are printed beside ours and agree to rounding.
- **Figure 3:** the 31-electrode values and scalp maps are included.
- **Wrong labels and late responses:** there are now results under a stricter exclusion rule and with the late participants' windows read later. The three claims that change with corrected labels still do. `mmn-counting-effect-differs-from-field` is now described as fragile.
- **Trial-level p-values:** I added tests using one mean per participant, and an MMN model with a stimulus slope for each participant. In the deposited data, most counting effects are not significant per participant.
- **`table3-no-task-effect-on-gait`:** the text now says it is reproduced only because of the outlier rule in the authors' code. Two of the eight readings would make it partial.

The README, notebook summary and attempt record match the new numbers, and round 1 is recorded under `verifications`.

## Not done
- **Late responses in sub-01 to sub-04:** the cause is still unknown, because the dataset has no sound recording to compare the markers with.
- **Preprocessing:** cleaning, ICA and epoch rejection were not repeated; the claims file allows starting from the deposited data.
- **Questions for a reader:** none added, as the verifier found no misreading in the claims file.
- **Critical findings:** their ratings are unchanged, since the verifier reviews them in round 2.
