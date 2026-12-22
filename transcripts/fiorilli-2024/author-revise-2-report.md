I could not re-run the entry. The EBRAINS data proxy did not answer from this runner from 12:16 to 15:20 UTC (TCP timeouts; kg.ebrains.eu and iam.ebrains.eu too, while other hosts worked), and a full run takes about 30 minutes plus loading. So I put the notebook, `vita.py` and the README back exactly as last executed. `python tools/entry.py all entries/fiorilli-2024` reused the existing executed copy and passes with 0 errors. Every change below is in the attempt record and the new questions file, and every number in them comes from the existing outputs.

**Outcomes**
- **fig3e-v2l-touch-suppresses-light:** the outcome stays partially_reproduced, since round 2 cannot change it. I agree with the verifier that the window after the start of sampling was a poor assumption. The Results and the Fig. 3 legend both put the window after the light onset, and in 510 of 780 multisensory trials the light comes after the start of sampling. I revised the assumption to the light onset, corrected the citation (that sentence is in the Methods, not the Results), and added `proposed: not_reproduced`. Under the light onset, V2L suppression is 6.1% and 8.1% (p×4 0.78 and 0.42), not significant. That reading was only run under the claim's own seed (cell 45).
- **No other outcome changed.** For both fig3d claims, the record now treats the light-onset alignment as the main reading, since it gives the same outcome. Their measured values now use it (V2L 21.7%, HPC 18.5%, S1BF 9.1%, PER 13.2% for the multisensory-versus-tactile contrast), the citation is fixed, and the deviation says the notebook text still takes the start of sampling.

**Corrected or added in the record**
- **Noise trials:** the deviation's count now matches cell 3 (220 with noise epochs, all in rat-14 and rat-16, plus 31 by the 5 s rule, 17 of those in rat-26 and rat-27).
- **Decoding claims:** the cost figures now match cell 102 (0.107 s per fit, 43 h, 75 h, 4.7 h, 0.6 h, 28.9 min). I corrected the same stale numbers in the round-1 responses and said so. The reduced V2L-only run (about 36 min) plus the notebook's 29 min would pass the 60-minute limit, so these claims stay blocked.
- **fig10d, f, g, h:** the notes say their IOPs come from the unbounded licks, and give the bounded value (0.906 s). The fig10g notes now report the two significant error-up majorities (14 against 5, p = 0.0095; 14 against 6, p = 0.025), both outside the tolerance.
- **fig9a:** the assumption is now a labelled deviation.
- **fig5f (both claims):** the notes explain that the permutation test is conservative (smallest p 0.002 against BH's first threshold of 0.001). V2L fails the visual-only pattern whatever the power, being 8.5% in both modalities.
- **v2l-object-auroc-control:** the notes say the evidence is weak and the outcome rests on the per-cell reading (p = 0.0089).
- **Area labels and clock:** fig2d, fig3d-absent and fig4c-absent now say they rest on unresolved area labels (finding 8). fig4e now says its S1BF result is not shown to be a touch response.
- **Round 2 under `verifications`:** recorded for all 36 claims, with the verifier's reasons and my responses. No finding is rated critical; the verifier agreed with the major ratings of findings 8 and 9, which is noted under `reviewed`.
- **`questions/fiorilli-2024.yaml` (new):** two questions for a reader, asking whether the fig3d and fig3e criteria should put the window at the light onset.

**Not done, because the archive was unreachable**
- The re-run, and the notebook changes I had written:
  - a five-seed run of the light-onset reading for fig3d and fig3e
  - a clock check for fig4e, with touch onsets shifted by -0.5 to +0.5 s
  - a per-session table of missing licks
  - a printout of the permutation floor
  - switching fig10 to the bounded IOP
- These changes were not kept in the entry. The diff is only in the session's temporary directory, so it will not be committed.
- Some text the verifier flagged therefore remains in the notebook and README:
  - cell 18 "p > 1"
  - cell 87's unsupported sentence about one session's missing licks
  - the stale figures in cell 103
  - the README timings
  - the old citation in cells 36 and 46

  The record's responses say each of these is left as it was.

A third verification round is needed for the fig3e proposal, and a later run should take up the unrun notebook changes.
