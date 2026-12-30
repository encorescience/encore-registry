## Round 1 revision of `shalamberidze-2025-01`

**No outcome changed.** The verifier agreed with all 30: 28 are reproduced and 2 partially reproduced. The full re-run passed with 0 check errors, and the conclusions match the new numbers. Nothing is committed.

### What the added checks showed
- **Theta depends on one participant.** Without sub-1033, eyes-open theta at Fz is not significant in any of the four models that include it (p from 0.080 to 0.138). Its Bayes factor in the combined oscillation model falls from 3.77 to 1.06. The affected conclusions now say so, and I added it as a finding about the paper.
- **The Figure 3 plateau test does not discriminate.** Both predictors also level off in all 200 shuffles of the BIS scores (from 30% or 50% of the data). The criterion is met, but this says nothing about predicting anxiety.
- **The power reading has a separate check.** It was chosen by its fit to Tables 1 and 2, so agreement there is partly built in. It also gives the four Table 4 power betas, which played no part in the choice (RMS 0.002, best of 72 combinations).
- **The Pepisode background fit is still unidentified.** None of the eight fits compared matches the printed values exactly, so I kept the claims file's first reading. Power and Pepisode now follow the same selection rule.

### What I corrected or added
- **Table 5:** both conclusions now open by saying the result does not hold under the formula in the paper's Methods.
- **Dependence on assumptions:** a new table shows each outcome under the first power reading, the four-phase background fit and the log-ratio asymmetry.
- **Outputs the verifier asked for:**
  - values for each participant
  - leave-one-out tables with participant IDs
  - models without the high-amplitude recordings, whose large SDs are mostly drift below 1 Hz
  - plateau results under other settings
- **Smaller fixes:** I corrected the number of excluded participants, noted the possible swap of two coefficients in the paper's text, and ran the extra power reading.
- **Record:** the verifier's reasons and my responses are under `verifications`.

### Not done
- **Pz from recorded sensors only:** correlations are shown, but only 8 participants with BIS have a recorded Pz, too few to conclude anything.
- **Comparison with the paper's figures:** they were not supplied.
- **Sensor choice:** only the paper's authors can confirm it.
- **Reader questions:** none added, because the verifier found no misreading that changes an outcome.
