## 1. Outcomes and assumptions

The claims file has 26 claims, and the attempt record has 26 outcomes: 16 reproduced, 10 partially reproduced. The notebook summary and README give the same counts and labels.

**I agree with 25 of the 26 outcomes.** The points that need a comment are:

- **fig2c-only-negative-peak-significant (recorded: reproduced): I do not agree on the present evidence.**
  - The record defends the outcome as "that of the claim's own seed, as the protocol asks". That is not the seed used. Cell 55 builds `MAPS` with `seeds("fig2c-difference-topoplots-central")`, and cell 58 grades `MAPS[0]`. The deviations say this, which contradicts the note.
  - By reading the code, the claim's own seed only starts the generator for the "100 more shuffles". Its result is the first of those 100 and is not printed.
  - Both parts hold in 47 of 100 shuffles and 2 of 5 seeds, so the unprinted result could go either way.
  - If it passes, I accept "reproduced" with `seed_sensitive`. If it fails, the outcome is not_reproduced. Until it is shown, I keep my round-1 view.
- **figs1cd-classifier-sequence (reproduced): I now agree.** The supplement was supplied this time. Supplementary Figure 1c,d shows movement-class peaks near 0.94 and 0.92. That fits output on training trials (0.85) and not held-out output (0.26 to 0.32, cell 79).
- **online-training-latency (changed to partially_reproduced): I agree.** Under R-a, session 2 is at 1.375 s, outside tolerance, and 2 of 5 seeds pass (cell 76). The test has little power, as the notes say.
- **fig6-test-topoplots (changed to partially_reproduced): I agree, weakly.** With the adopted channels both references give partial (cell 91). In the common average, the session 1 negativity is -0.016 uV with no interval. The channel rule was adopted after I had pointed to F3, which the record discloses.
- **table4-online-detection (reproduced): I agree.** The reading was chosen after comparison with Table 4, which is disclosed. The other reading gives partial.

**Assumptions.** 21 outcomes are marked `assumed: true`. Each states its assumption, and I find them reasonable. The five without the mark are the two fig4c claims, table4-online-accuracy, figs1ab-reporting-offset and fig4d-test-mrcp. They do not need it, because the alternatives shown give the same outcome.

**Claims file.** I found no misreading of the main text. The supplement supports the six eligible participants, the Supplementary Table 2 targets, and the values read from Supplementary Figure 1.

## 2. Sentences the outputs do not support

All 26 notes match their "Result" cells word for word, apart from the closing question or assumption sentence. The numbers I checked in them match the outputs, except as follows.

**Bears on a conclusion**
- **Cell 59 and record:** "The outcome is that of the claim's own seed, as the protocol asks". See section 1.
- **Cell 14:** "For each claim the main result uses its own seed (folds) and the first ICA". This is not so for four claims:
  - fig2b and fig2a-accuracy-before-cue use the fig2a seeds (cells 23 and 29).
  - accuracy-at-both-cz-peaks uses the figs2d seeds (cell 41).
  - fig3b uses the fig3a seeds (cell 35).
  - It matters for fig2b, whose outcome is seed-sensitive. Its dependence on fig2a makes the choice defensible, but it should be stated.

**Wording or detail**
- **Cells 77 and 92, and record:** "With noisy channels removed as in the offline study". The methods differ. Offline channels were chosen by inspection, and P09 lost only AFz (cell 7). Online channels were removed by the 3x rule, which takes out F3, F4 and FC5, all kept offline.
- **Cell 11:** "FCC6h (102 of 132 trials), FC6 and C6, which were kept. Without them and four more channels (variant "rule") 240 trials are left". The rule did not remove C6 in P06. It removed FCC6h, FC6 and five others (cell 7). C6 exceeds the limit in 96 trials, so "noisy channels explain a small part of the loss" is not shown.
- **Cell 11:** "The five seeds give ... the same potentials to the printed precision". Seed 3 gives chi2 = 11.8 for the positive latency, against 11.4 for the others (cell 49). No outcome changes.
- **Cell 30 and record:** "The five seeds (crossing at -0.75 or -0.69 s) and C-b agree". The C-b trace starts at -0.5 s, already above the level, so it shows no crossing. Cell 29 prints no outcome for it.
- **Finding 9:** "Whether they are removed changes ... the time of the best training accuracy in session 2 (1.375 or 1.5 s)". "They" are F3 and F4. The comparison in cell 76 is AFz alone against AFz plus seven channels, so the change cannot be assigned to F3 and F4.
- **Finding 6:** "In the common average reference the largest difference lies on POz". This holds for the adopted cleaning. With only eye components removed it is on FC5, and the mean-statistic readings there give reproduced (cell 55). The note for fig2c-difference-topoplots-central omits this.
- **Finding 1 and cell 93:** no unit or filter values "for any channel". Cell 12 prints two files only.
- **README:** "about 50 minutes, 20 of them to stream 2.6 GB and clean the signals". The log shows 54.5 minutes, 26.4 of them for reading and cleaning. The recordings in cell 1 total 2.82 GB (2.63 GiB).

**Omissions**
- **fig3b `measured`:** 50.4, 51.3 and 54.7 are the pooled values without P03. The record does not say so, and the fig3a values are for the subset without P01.
- **fig2c-only-negative:** the monopolar reading with labels at the segment centre passes in 4 of 5 seeds (cell 58). This favours the claim and is not mentioned.

**My round-1 reasons.** They are stated fairly, mostly in my words and shortened. Two gaps remain:
- Problem 5 (uneven choice of noisy channels) is answered under fig2a, but its text is not given.
- Problem 6 is cut to "Variant P-c is not as defined", without the reason.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. Component choice | Resolved. Components are listed with maps (cell 9), and the eye-only variant is run for all offline claims. |
| 2. Single shuffle | Open. It is disclosed, but see the seed problem in section 1. |
| 3. Online noisy channels | Resolved. Cell 10 has the table, and the rule is stated as an assumption. |
| 4. Reference | Resolved. Cell 90 states the fig6 reading, though cell 92 then calls the monopolar one "clearer". |
| 5. Uneven noisy channels | Resolved by the "rule" variant, apart from the C6 sentence. |
| 6. Variant P-c | Resolved. The departure is stated in cell 2. |
| 7. ICA convergence | Resolved. My statement that fits stopped at the cap was wrong: they ran 120 to 132 iterations (cell 7). |
| 8. Weak t_train test | Resolved. Chance rates are printed (cell 76). |
| 9. In-sample output | Resolved by Supplementary Figure 1c,d and the added caveat. |
| 10. Class codes | Resolved. The codes are cited, and probabilities agree in 325 of 351 detections (cell 10). I have not seen the description PDF. |
| 11. Reduced repetitions | Resolved as a stated deviation. |
| 12. Claims-file criteria | Disclosed. No action needed. |

**What remains that bears on a conclusion**
1. Print the fig2c-only-negative-peak-significant result under its own seed, then set the outcome from it or correct the justification.
2. State that fig2b is graded on the fig2a seed.
3. Four outcomes depend on which components were removed, and the notes already say so or give the numbers. With only eye components removed:
   - fig2a and fig2b become reproduced.
   - fig3a becomes partial.
   - friedman-peak-latency becomes not reproduced.

   fig2c-only-negative also changes, to not reproduced on the seed used. This is a limit of the paper's reporting and needs no further run.

## 4. Critical findings

No finding is rated `critical`, and I see nothing in the outputs that should be. Cell 6 shows complete trial counts, a constant cue time and no offline run deposited twice. Cell 10 shows class codes consistent with the stored probabilities.

Two of the nine findings have a severity, both `minor`, and I agree with both ratings:
- **Finding 1 (units and filters):** cell 12 shows it, for the two files it reads.
- **Finding 2 (description PDF):** cell 13 shows the file side. The statements about the PDF are text typed into the code, not read from the PDF, so the output does not verify them.

No finding gives `versions` or `fixed_in`.
