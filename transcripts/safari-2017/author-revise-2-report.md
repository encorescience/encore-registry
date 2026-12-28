The round-2 revision of `safari-2017-01` is done, and the entry runs clean with 0 errors. All six text points from the verifier are fixed.

**Outcomes.** None changed and none is proposed for change. One claim is `not_reproduced` (`pyr-resting-potential-in-vivo`, resting on assumptions) and 33 are blocked as `data_missing`. The verifier agreed with all 34. The re-run gave the same analysis numbers as before.

**Corrected or added, by the verifier's item number**
1. The drop in SST/06-24_4 is now about 13 mV (it said 12) in the notebook and the `fig8c-som-suppression` notes.
2. The text no longer says the other PV and SOM neurons are "not in the deposit". It says no other recording shows the light protocol, and that nothing says whether the deposit's neurons are among the paper's.
3. The 4 s cycle is no longer described as conflicting with the Methods. The notebook, the deviation and finding 6 now give both readings of "2 s before, 2 s during and 2 s after".
4. Finding 8 now gives -57.2 and -63.5 mV for the two readings, and -54 to -65 mV for their other windows. It says the -70 mV of the 5th percentile is not a reading of the criterion.
5. The notebook now searches every `.m` and text file, prints both text read-me files whole, and shows each match in `Read Me.pdf`. The only matches are "current folder" and "current directory".
6. The `fig8c-som` notes and the notebook now give the pyramidal spike ratios (3.83 and 2.17, p 0.07 to 0.21) and call them weak evidence of no change.

**Record**
- Round 2 is recorded for all 34 claims.
- It has no `findings` review, because no finding is rated `critical`.
- In round 1, I fixed two quoted reasons the verifier had remarked on, and two of my own replies that repeated the item 2 overstatement.
- Finding 1 now says "light-pulse times" are missing where it said "light stimulation", since one SOM neuron appears to have been stimulated.

**Not done**
- **Limits of the deposit:** it cannot show whether its 4 cells are among the paper's 16. It also lacks the injected current, series resistance, junction potential and the scale of six recordings. These stay stated as limits.
- **`celltype.fig`:** I did not search this file, the demo program's window layout, and the notebook says so.
- **Reader questions:** I added none, as the verifier found no misreading of the paper in the claims file.
- **Commit:** nothing is committed or pushed.
