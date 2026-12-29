# Verifier report, round 2: boran-2019-01

I read the saved outputs, the record, the claims file and the paper text. I also ran the revised helpers on synthetic data. I did not re-run any notebook. The claims file has 36 claims and the record has 36 outcomes: 18 reproduced, 10 partially reproduced, 7 not reproduced, 1 blocked.

**Main open problem.** The four dPCA outcomes (fig4a, fig4b, fig4c, figs3d) do not come from a completed run of the submitted notebook.
- The README and the record's responses say the numbers come from a development run on cached data. The final run was cut off, and cell 1 was edited afterwards.
- The dPCA notebook does not say this, and neither do the notes or deviations of those four outcomes.
- I can confirm only that the outcomes follow from the saved outputs. The notebook needs one complete run before they count as verified.

## 1. Outcomes and assumptions

I agree with all 36 stated outcomes, with these qualifications.

| Claim | Qualification |
|---|---|
| fig4a, fig4b, fig4c, figs3d | Conditional on a complete run, as above. |
| fig4b and fig4c | They rest on opposite z-score readings. fig4b is partial only with (b), and fig4c is reproduced only with (a). No single dPCA run gives both, and neither the notebook nor the record says so. |
| fig6-power-unchanged (not reproduced) | I said partially reproduced in round 1. The criterion has no partial outcome, so I accept the author's reading. It fails by one subject. |
| fig5-subject1-plv (partial) | The criterion gives "partial" when the Pz parts hold and Fz fails. Under the adopted averaged tapers, a Pz part (the maximal pair) fails. Only per-taper PLV meets the partial rule literally, and the record should say so. |
| neurons-recorded (partial) | The criterion does not define a partial outcome. The reason given is acceptable. |
| fig2c (reproduced) | Holds in one of four selection/test combinations. |

**Outcomes marked `assumed: true`**
- **fig4b, kernel SD 200 ms:** stated and reasonable.
  - The FWHM 1000 ms exception may be partly an edge effect. On constant-rate noise, the renormalized kernel gave a whole-fixation speed of about 0.79 of maintenance (0.95 at SD 200 ms). The data give 0.96.
  - The z-score choice also decides this outcome. It is stated.
- **fig6-plv-maintenance-over-encoding, averaged tapers:** stated and reasonable.
- **fig6-power-unchanged, correct trials and 4 to 30 Hz:** stated and reasonable. Correct trials give subject 1 the 116 trials of table S2.
- **soz-plv-no-difference, averaged tapers:** reasonable but incomplete. The outcome also rests on the band definition. With averaged tapers and the workload band, the smallest P is 0.0385, 0.0215 and 0.0320 for all trials, 1 to 40 Hz (PLV notebook, cell 18).

## 2. Sentences the outputs do not support

**Notebooks**
- **dPCA, cell 15:** "the fixation speed (0.45, or 0.52 for the part whose smoothing window lies inside the trial) is below maintenance (0.63) under every kernel". This fails for the inside part at FWHM 1000 ms (0.352 against 0.334, 2000 runs).
- **dPCA, cell 15:** "That part of the earlier result came from zero padding." No printed output shows the earlier result.
- **dPCA, cell 14:** "with 200 runs in most (not with SD 167 ms, P = 0.22)". It also fails without regularization at SD 200 ms (P = 0.1999).
- **PLV, cell 16:** "so the outcome is partial under all of them". Readings with 5 or 6 subjects do not meet the partial rule (seven or nine). Cell 26 says "the same or not met", which is correct.
- **PLV, cell 16:** the adopted power reading "is one of a minority". This is true of all 24 readings. Among the 12 with the adopted averaged tapers, 9 fail, so it is in the majority there.
- **PLV, cells 19 and 26, and main, cell 90:** they name only the tapers as deciding the SOZ result. The band also matters.
- **Main, cell 60:** "With the PLV the Methods define, values are in the paper's range (0.47 to 0.88)". The Methods do not define the taper handling, and table S1 runs from 0.40 to 0.85.
- **Main, cell 92 (Summary):** "+/- 240". Cell 53 prints -222.8 and 204.7 for the iEEG.

**README**
- The table and numbers are supported. I cannot check the run times.

**Attempt record**
- **figs3d deviation:** "no regularization" is wrong. Cell 17 uses the adopted fit, which has cross-validated regularization.
- **fig4b, fig4c, soz and fig6-plv-all-subjects:** the notes and findings repeat the problems above, except that the fig6-plv-all-subjects note is supported. The voltage finding also repeats "+/- 240".
- **fig3-probe-onset deviation:** "55 to 78%". The highest printed value is 0.77.
- **fig3e note:** it omits that the reproducing reading is the unpaired test. The paired test gives 46 neurons, outside 41 ± 4.1.
- **fig2c note:** it omits that the unpaired selection with the cluster test also makes amygdala significant (P = 0.045).
- **Findings with no printed output:**
  - the Probe stage "carries the next trial's number"
  - the G-Node deposit "holds the same zeros"
  - the subject 2 session 5 timestamps match the first 44 trials

**My round-1 reasons.** They are stated in my words, shortened, with outcomes and agreement flags correct. Two omissions matter:
- B15, on the individual band, is missing from the encoding, power and gradient reasons.
- The fig3-probe-onset reason drops that the button-aligned peak was higher for window (b) (P = 0.014).

**Claims file, reported and not corrected**
- The Results and the Methods define the individual band differently. Table S1 labels the significant-PLV band "Individual PLV frequency band", which supports the claims file's reading. My B15 is therefore weaker than I put it.
- The sfc criterion lists N = 94 ± 9.4 but does not judge it. The attempt has 121, outside tolerance.
- The fig2c 15% is still listed and not judged.

## 3. Round-1 points

| Point | Status |
|---|---|
| B1 SFC bias and estimator | Resolved. The notebook's P-hat-2 matches the written-out definition. In my test with equal coupling, encoding was no longer disadvantaged. |
| B2 edge padding | Resolved in code: a constant rate stays constant. A smaller opposite edge effect remains (see fig4b). |
| B3 kernel width, B4 angles and lambda | Resolved in code and saved outputs, pending the complete run. |
| B5 EEG electrodes | Resolved. |
| B6 SFC population | Resolved. My guess that it explained N = 94 was wrong. |
| B7 channel set | Resolved. Labels give 36 channels, not my 34, and no maximal pair changes. |
| B8 tapers | Resolved as a stated assumption. |
| B9 chance rates | Resolved. |
| B10 circular selection | Mostly resolved by the held-out test. For window (b), one half alone is not significant, and button-window coverage stays at 55 to 59%. |
| B11 missing units | Resolved. G-Node holds 39 more units, and the counts then match exactly with the fusiform units as entorhinal. |
| B12 decoding runs, B13 unnormalized fig4f | Resolved. The runs still reduced are stated. |
| B14 fig3e null | Resolved by disclosure. |
| B15 claims file | Band reading run. The record says a question is open, but I was not given the questions file. |

**What remains that bears on a conclusion**
1. Run the dPCA notebook in full through `tools/entry.py` and compare its numbers. Until then, state the provenance in the notebook and in the four outcomes.
2. State that fig4b and fig4c need opposite z-score readings.
3. Add the band definition to the assumption behind soz-plv-no-difference.
4. State that fig5-subject1-plv meets the partial rule literally only with per-taper PLV.
5. Correct the sentences in section 2. None of them changes an outcome.
