I've revised the attempt after verifier round 1. `python tools/entry.py all entries/scholl-2013` reports 0 errors, the notebook runs in about 80 s, and every conclusion was checked against the new output. Nothing is committed.

**Outcome changes**
- **lgn-direction-selectivity: partially_reproduced → not_reproduced.** I added a null test where opposite directions get the same trials. Bootstrap reading (iii) calls every tuned neuron significant under it, so it is biased by construction; (i) and (ii) call none. Without (iii), 0.40–0.55 of tuned neurons are significant, against 0.83. The SD is never within tolerance under any reading, and no reading matches all three values.
- **osi-ci-larger-for-selective: reproduced (seed-sensitive) → partially_reproduced.** Wider CIs for more selective neurons hold in every reading. A slope inside 8.7 ± 6.8 appears only when negative responses are kept with the pre-stimulus baseline. There, neurons 1 and 11 have OSI outside 0 to 1, and with every neuron the slope is unstable (bootstrap SD 347, −21.7 at one seed). Under the leading reading it is 1.32. Strictly, the criterion as written is met at the claim's seed; the notes say so and give the reason for not counting it.
- **lgn-horizontal-overrepresentation: kept as reproduced, assumed.** The verifier said partially_reproduced; the disagreement is recorded. The criterion itself says the outcome rests on the convention when the data don't settle it. The descriptor, the zip's README and Figure 2 all call the values orientations, which supports convention (a).
- All other outcomes are unchanged, and the verifier agreed with them.

**Added or corrected**
- **ANOVA readings:** a helper (`lgn.response_anovas`) and a cell run ten readings of the paper's visual-response ANOVA. None keeps all 72 neurons; they keep 38 to 60.
- **One selection for every claim:** a new section shows each tested claim under one stated leading reading and three neuron selections. No selection makes every claim hold, and the notebook, notes and finding 8 now say so. The leading reading is S=blank (blank-trial spontaneous rate), N=clip (negative responses set to zero), DC term only for high spontaneous rates, DSI reading (i), CI reading (a), each with the paper passage behind it. Under it, tuning width fails (SD 16.4), which its conclusion now says.
- **Readings with impossible values:** the notebook prints which neurons get OSI outside 0 to 1 or DSI above 1 when negative responses are kept.
- **Waveform proxy:** a new cell prints the zip's README and a cross-table of the stimulus fields by cell number. No field splits the cells 48/24, which supports the block on lgn-sine-square-same.
- **Undefined resamples:** the 2348 come from neuron 1, whose own OSI is undefined, so it is not in the slope. Neurons in the slope have at most 2.
- **Peak rate:** the notes now say the PCA slope test is weak and give the Spearman correlations as the more telling figure.
- **Muscimol count:** the most permissive ANOVA reading keeps exactly 19 muscimol cells, and their values hold. I report this without adopting it, because it leaves 41 control cells instead of 53 and the same selection must apply to every claim.
- **Questions for a reader:** `questions/scholl-2013.yaml` (new) asks whether the paper's "n = 53" means the cells passing the response criterion. The claims file's own ANOVA keeps exactly 53 cells, and they match all three values. It also asks the related question for muscimol-lgn-osi. The claims are unchanged.
- **Record:** the round is recorded under `verifications` in `attempts/scholl-2013-01.yaml`, with the verifier's reasons in its words and my response for each of the 26 claims. The README, notebook summary and findings 7 and 8 are updated.

**Not done**
- The muscimol count (20 flagged vs the paper's 19) can't be resolved from the files; it stays a finding and is now also asked of a reader.
- No findings are rated critical, so there was no finding review to record. That only applies from round 2 anyway.
