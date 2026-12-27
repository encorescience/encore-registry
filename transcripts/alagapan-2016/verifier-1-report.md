## A. Outcomes

The claims file holds 26 claims. My outcomes are 22 reproduced, 1 not reproduced and 3 blocked.

| Claim | Outcome | Reason |
|---|---|---|
| static-osc-strength-endogenous | reproduced | In percent, as Figure 1F's axis, the change at stimulation 2 runs from 2.14 to 11.62 (at oscillation 9.5) to 2.72. This holds for 99 of 100 strengths (cell 14). The raw-difference reading (iii) fails for all 100, so the claim holds only for relative change. |
| static-osc-strength-stimulation | reproduced | Deposited 10 Hz power never increases with oscillation strength in 100 of 100 columns. The rebuilt model agrees under all three normalisations (cell 16). |
| static-stim-strength | reproduced | Part (1) holds for 100 of 100 strengths. Part (2) also holds for 100 of 100, with the maximum at 2.1 for oscillation 10 (cell 18). |
| static-state-dependence | reproduced | All three parts are true for the deposited series and for both rebuilt response functions (cell 20). |
| network-eyes-closed | reproduced | The largest peak stays at 5.08, 5.28 and 5.28 Hz. \|MI\| is smaller than for eyes-open in every band reading (cell 24). |
| network-eyes-open | reproduced | All three increases hold in all four band readings (cell 26). The legend's slow decay is not seen: the SD is 0.313, then 0.375. The criterion does not judge this. |
| network-task-engaged | reproduced | The pre-stimulation peak is the lowest (7.0 against 246.6 and 747.0). The largest peak above 4 Hz is at 9.97 Hz during and 10.16 Hz after, both with more power than before (cell 28). |
| network-no-thalamus | blocked (methods_underspecified) | No lesioned simulation is deposited. The rebuilt full model meets the required precondition in 0 of 22 runs (cell 31). |
| network-no-cortico-cortical | blocked (methods_underspecified) | Same reason, 0 of 22 runs (cell 32). |
| artifact-suppression | blocked (data_missing) | No raw ECoG is deposited, so the before/after comparison is impossible. The after-suppression half is partly testable (B3). |
| p001-stimulation-during | reproduced | The main reading gives +0.0342 (p = 0.0027) and +0.0414 (p = 0.0003). Rule R is met by 9 of 18 combinations (cell 37). |
| p001-endogenous-during | reproduced | Rule A, main readings: p = 0.288 and 0.456 (cell 39). Outside the main readings, 17 of 72 combinations show an effect. |
| p001-no-state-difference-during | reproduced | Main readings give p = 0.218 (endogenous) and 0.650 (10 Hz) (cell 41). |
| p001-peak-shift-during | not_reproduced | None of the 6 listed readings gives a significant upward task-engaged shift (p = 0.18 to 0.89, cell 44). See B2. |
| p001-peak-shift-after | reproduced | With the 5.6–11 Hz range, unit (a) gives 8.10 Hz, p = 0.0165, and unit (c) gives 8.80 Hz, p = 0.0077 (cell 45). It fails in the other 4 of 6 readings, so it is fragile. |
| p001-endogenous-after | reproduced | The main reading gives +0.0309 (p = 0.010) and −0.0371 (p = 0.002), difference p = 0.0001 (cell 47). |
| p001-stimulation-after | reproduced | The main reading gives −0.0017 (p = 0.867) and +0.0304 (p = 0.002), difference p = 0.022 (cell 49). |
| p005-endogenous-during | reproduced | Rule R is met by 9 of 54 combinations. The main reading fails on the state difference (p = 0.076) (cell 51). |
| p005-endogenous-after | reproduced | Rule R is met by 29 of 54 combinations, including the main one (cell 53). |
| p005-stimulation-during | reproduced, by the letter of Rule R only | It is met by 2 of 18 combinations, both O1(a) with O3(b). The main reading fails for eyes-open (p = 0.079) (cell 55). See B1. |
| p005-stimulation-after | reproduced | The main reading gives −0.0488 (p = 0.001) and +0.0139 (p = 0.162) (cell 57). |
| p008-endogenous-during | reproduced | The main reading gives +0.0497 and +0.0457, both p < 0.001, difference p = 0.807 (cell 59). |
| p008-stimulation-during | reproduced | The main reading gives +0.0831 and +0.0611, difference p = 0.397 (cell 61). |
| p008-stimulation-after | reproduced | The main reading gives +0.0427 (p = 0.005) and −0.0142 (p = 0.282), difference p = 0.0045 (cell 63). |
| p008-endogenous-after | reproduced | Rule A, main readings: p = 0.173 and 0.092 (cell 65). The two-sample test is significant (p = 0.035), but it is not judged. |
| figs5-local-enhancement | reproduced | Below 20 mm the MI is +0.114 (p = 2e-9). Above 20 mm it is +0.006 (p = 0.31). All 12 combinations meet the criterion (cell 67). See B3 to B5. |

## B. Problems

1. **[affects a conclusion]** p005-stimulation-during (cell 55).
   - It passes only with the 10 ± 2 Hz band. Cells 7 to 9 show that the paper's own MIs used 9.1 to 10.9 Hz.
   - Under that band the eyes-open test fails (p = 0.079 open, 0.060 closed).
   - With P005 electrode 4 left out, the main reading passes, at −0.0329 (p = 0.0425) and −0.0242 (p = 0.0311).
   - For electrode 4 the deposited spectra and MIs do not match. The conclusion must state all of this, not a plain "reproduced".

2. **[affects a conclusion]** p001-peak-shift-during (cells 43 to 45).
   - The search range is not given in the paper, and the result depends on it. In a scan of 180 variants, 36 meet the criterion, all with a lower limit of 6.5 Hz or more.
   - A 7 Hz limit with trials as units gives 8.95 Hz, p = 0.0108, close to the printed 9 Hz and 0.010. Its pre-stimulation median is 7.75 Hz, not 7.1.
   - These ranges were found after the fact and are not in the claims file. They cannot rescue the claim, but the conclusion should say that the failure is range-dependent.

3. **[affects a conclusion]** Residual artifact (cell 68).
   - During stimulation, power at 30, 40 and 50 Hz relative to neighbouring bins rises by 5 to 10% within 20 mm. Further away it changes by less than 1%. The rank-sum p values are 4e-8 or smaller, and the effect is gone afterwards.
   - This suggests incomplete artifact removal near the electrodes. It is a rival explanation for the local 10 Hz enhancement in figs5 and possibly for other 10 Hz "during" claims.
   - It also bears on artifact-suppression, which cell 69 calls "Blocked without a test". The notebook does not connect the two.

4. **[affects a conclusion]** figs5, "no change" beyond 20 mm (cell 67).
   - The pooled null comes from opposite effects cancelling. P001 is +0.026 (p = 0.002), P005 is −0.041 and P008 is +0.044 (both print as p = 0.000).
   - The criterion is met, but no participant individually shows "no change".

5. **[affects a conclusion, possibly]** `dcs.distances` and cell 5.
   - The row-to-trial match for P005 is an assumption. Zero spectra identify only one of its four pairs, and the 3/2 split of the group of five is assumed.
   - Matching matters: rows in file order give p = 0.015 beyond 20 mm, which would be partially reproduced. No alternative P005 assignment was run.

6. **[does not affect a conclusion]** Network precondition gate (cell 30, `full_ok`).
   - The criterion says "higher". The notebook requires one-sided Wilcoxon p < 0.05 over 8 repetitions, and says this is its own choice.
   - A few runs pass on means alone, for example ×1.05, ×1.09 and ×1.03. Those gains are tiny beside the deposited ×2.6, ×71 and ×3.8, so the stricter gate is reasonable.

7. **[does not affect a conclusion]** Pulse readings are incomplete (`dcs.simulate`).
   - The equations match the published JATS. However, sampling S(t) on a 1 ms grid would keep only the +S phase, and this was not run.
   - I ran it with 2 seeds and N = 100. 10 Hz power rises ×6 to ×14 at inputs 0.00 and 0.27, but the precondition still fails.
   - It is met only if S is also not divided by τ, and then only at input 0.00. That departs from the printed equation.
   - N = 300 was run only for reading (a).

8. **[does not affect a conclusion]** The rebuilt model at input 0.00 does not resemble the deposited eyes-closed state. Its mean is −1.08 and SD 0.005, against −0.52 and 0.298 (cell 33). At 0.27 it matches the eyes-open baseline. This supports "underspecified".

9. **[does not affect a conclusion]** The deposited sweep and example series disagree for the same strengths, 7.09% against 1.90% (cell 11). The notebook discloses this.

10. **[does not affect a conclusion]** Unit O1(a) treats trial and electrode pairs as independent. This is the paper's own unit, but it is pseudoreplication. No P005 claim, and neither P001 "after" MI claim, passes with trials as units.

11. **[does not affect a conclusion]** `stats.ranksums` has no tie or continuity correction, unlike Matlab's `ranksum`. `shift` also drops spectra without a local maximum and does not report how many.

12. **[does not affect a conclusion]** Claims file.
    - I found no misreading of the paper that changes a test.
    - O2 omits a per-electrode endogenous peak, which the deposited MIs turn out to use. The notebook shows it as "e" and does not judge it, which is correct.
    - The p005-stimulation-after tolerance was widened from the printed 0.001 to 0.010, with a stated and sound reason.

**Checks that passed**
- Numbers derive from the MD5-checked file, apart from the transcribed paper values and stated readings.
- `mi`, the band edges (9.1–10.9 open, 9–11 closed) and `local_max` behave correctly on synthetic input.
- Rules R and A are coded as written.
- There is no training/test step, and the paper gives no chance level.

**Blocked claims, checked at the archive**
- The Zenodo API lists only CompleteDataset.mat and README.docx. The description names no raw ECoG and no lesioned simulation.
- For the two lesion claims, no part can be tested from deposited data.
- For artifact-suppression, the post-suppression spectra allow a partial check of residual harmonics and the 60 Hz peak.

## C. What I could not check

- **P005 distance matching.** Needed: the figs5 result under every admissible assignment of P005 rows to trials.
- **Artifact confound.** Needed: the 10 Hz MI within 20 mm against the 30–50 Hz harmonic excess per pair, or the figs5 test without pairs showing that excess.
- **Post-suppression spectra.** Needed: absolute peak-to-neighbour ratios at 20 to 60 Hz during stimulation. Cell 68 gives only ratios relative to before.
- **Peak-shift sample sizes.** Needed: the number of spectra kept per epoch in `shift`.
- **P005 electrode 4.** The file cannot show whether its spectra or its MIs are correct.
- **Values read off figures.** I did not view the figures, so I could not confirm the shading centres, the "about 2" and "about 10" strengths, or the S5 bins.
- **docs/protocol.md and docs/archives/.** Neither is in the directory, so I followed the instructions in the request.
- **The dataset.** I did not download it or re-run the notebook, as instructed. ECoG numbers are taken from the executed outputs.
