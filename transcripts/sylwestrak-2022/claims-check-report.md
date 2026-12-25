I checked the claims file and corrected it. It is ready for an attempt.

**Checker:** after my edits it reports `claims/sylwestrak-2022.yaml: 35 claims, 35 quotes, 38 statistical values, 0 problems`. Before them it reported 34 statistical values and 0 problems.

I checked each claim against the paper. I also cloned the two analysis repositories the file cites, at the cited commits (YJ_neuropixels 4c74ea3, HbRewardCellTypes a4e5ad1), and read their code. The shared electrophysiology methods (units, optotagging, trial types, z-scoring, ramping, bootstrap, recovery time) match the code. The Figure 2 and Figure 3J/K windows also match.

**Changes, by claim:**
- **Header:** it said Table S1 could not be read. Table S1 is extracted in the paper text, so I corrected the note.
- **fig2f-chat-precue:** the one-way ANOVA was made up by the previous agent. I replaced it with the Table S1 pre-cue comparisons that the Figure 2F legend points to (ChAT correct vs incorrect, p = 0.01). The paper does not name the follow-up comparison test, so the criterion gives two readings.
- **fig2g-post-poke-outcome:** added Table S1 statistics (Tac1 pre-poke p = 0.04, LHb post-poke p < 0.01). The criterion now tests the pre-poke part of the statement and the LHb result.
- **figs2j-chat-epm:** the statement said ChAT activity was higher in closed arms than in open arms and center. The legend gives closed vs open and center vs open, and the text gives no direction. It also reports an LHb result. I rewrote the statement, split the statistics and added a criterion.
- **fig3c-th-cue-not-reward:** the criterion borrowed the Figure 2 windows. The Figure 3 code uses consumption 0 to 2 s against -1 to 0 s, and for TH approach -0.5 to 0.5 s against -2 to -1 s. I corrected the windows. The legend's %ΔF/F is the main measure and the code's z score is a variant.
- **fig3d and fig3jk:** thresholds and tests the paper does not give are now marked as chosen. Calb1 "modest" is reported, since the paper gives no threshold.
- **Criteria added** where there were none, taken from the legends, with open details named as readings: figs3-th-learned-cue, figs3b, fig5eg, fig5fh, figs6e and fig1i. figs6e now depends on fig6c. fig5eg's statement now says "reward-responsive neurons", as the legend does. fig1i's statement now says only what the text says.
- **fig4j:** added the Methods' session inclusion rule (choice of the high-reward port above 0.5 on trials 10 to 15 after a switch). The place preference part is reported, since it has no test.
- **fig5-imaging-task-modulated:** using the electrophysiology criterion on the imaging data is now marked as an assumption that the outcome rests on.
- **fig7g:** removed two thresholds the paper does not give ("most" tagged units, recovery "within 1.5 s"). The remaining thresholds are marked as chosen.
- **fig7i:** the early and late halves are now described as the code makes them: the session's trials are split at the middle, then perturbation trials are taken from each half.
- **fig1, fig5jk, figs5b, fig7h:** gave the reason for a tolerance of 0 on counts of animals, sessions and clusters (they are fixed by the design).

**Still open:**
- Figure 1J, Figure S2H (other cell types do not respond to unrewarded entries) and Figure S3E to S3G have no claim. I judged them supporting observations.
- Many claims rest on data that DANDI:000302 does not hold: STARmap, in situ hybridization, elevated plus maze, reward size, inhibition behaviour, two-photon imaging, the trLFADS models and the Figure 7K photometry. The attempt will have to block those claims as missing data.

**Ready:** yes. The `checks` entry is appended with `ready: true`. Nothing is committed.
