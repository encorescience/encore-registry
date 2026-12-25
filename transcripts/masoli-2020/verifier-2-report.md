**Verifier report, round 2: Masoli et al. 2020 (doi:10.1038/s42003-020-0953-x) on EBRAINS CHJG-7QC v1**

The claims file has 25 claims and the attempt record has 25 outcomes: 3 reproduced, 1 partially reproduced, 6 not reproduced and 15 blocked (13 data_missing, 1 not_runnable, 1 other). One outcome is marked `assumed: true`. The notebook has been restructured since round 1, so the cell numbers below refer to the current notebook.

### 1. Outcomes

I agree with all 25 outcomes.

- **passive-properties, not reproduced (cells 32–36).** Only Cm is in tolerance under reading (a), at 3.17 pF. The other three values are outside it: Rm 1.55 GΩ, Rs 43.50 MΩ and f VC 1.87 kHz. Rm is 1.55–1.61 GΩ in every variant.
- **fig1-subtype-proportions, not reproduced (cell 47).** The ordering adapting > non-adapting > accelerating fails in all 8 readings.
- **fig1-early-stable-late-diverse, not reproduced (cell 50).** Between 55% and 67% of cells fail the 500 ms bound. The criterion's "partially" allows at most 10%.
- **fig1c-finitial-linear, reproduced, `assumed: true` (cell 53).** The assumption is the −20 mV spike threshold. It is stated in the notes, deviations and summary, and it is reasonable given cells 25–29. Cell 26 shows median upstrokes of about 50–70 V/s and an AHP on events that peak below 0 mV.
  - The outcome rests on a single fit: reading (b), the three examples pooled, with R² 0.836 against a lower bound of 0.81.
  - Reading (c) passes only over the currents the author chose. Over all currents it fails (accelerating mean R² 0.289).
  - The criterion's phrase "every fit the reading makes, in each of the three classes" fits a pooled single fit only loosely. I accept it, but the result is thin.
- **fig1d-accelerating-ifc-peak, reproduced (cell 57).** The mild adapting example comes from the live paper's bucket. It is declared as an input and its md5 is checked.
- **fig3a-kmeans-three-clusters, partially reproduced (cells 39–40).** This matches the criterion's "k = 3 has to be imposed".
- **fig3a-accelerating-own-cluster, not reproduced (cell 44).**
- **fig3b-ifc-by-subtype, reproduced (cell 60).** Only part (ii) tests the data, and the record now says so.
- **fig6b-models-late-adaptation, not reproduced (cells 69–70).**
- **fig7b-potassium-current-adaptation, not reproduced (cell 73).**
- **The 15 blocked claims.** The blocks are confirmed by cells 16, 17, 20 and 67. For fig7a I accept `other` and for fig8cd `not_runnable`, for the protocol reason the author gives (the claims file marks them as data elsewhere).

### 2. Sentences against the outputs

The numbers in every "**Result:**" cell (37, 42, 45, 48, 51, 55, 58, 62, 71, 74), the Summary (cell 76) and the attempt record's notes match the printed outputs. These sentences are not supported, or are stated loosely:

- **README:** "It takes about 15 minutes: about 4 to stream the files and about 9 to simulate the models." Cell 69 prints "simulated 4 models … in 904 s", which is about 15 minutes for the simulations alone. Cell 2 shows 172 s to read the files. The execution timestamps run from 12:44 to 13:03, about 19 minutes in total.
- **Attempt record, passive-properties notes:** "Leaving out the one fit with a time constant at its bound changes little (Cm 3.25, Rs 44.42)." In cell 33, Cm 3.25 is marked "out". Leaving out that one fit moves the only in-tolerance quantity out of tolerance, so reading (a) drops to 0 of 4. The outcome does not change, but "changes little" understates this.
- **Cell 42:** "the silhouette selects k = 3 only at 0 mV under reading (b, raw), where the sizes (9/5/2) are outside tolerance". In cell 39, one of the three fractions (31.2%) is in tolerance. The attempt record states this correctly.
- **Cell 11** (data check, not a conclusion): "The capacitive transient peaks within one or two samples of the command onset". This holds for the 20 kHz files. In the 50 kHz files the peak is 80 µs after onset, which is 4 samples (cells 10 and 36).
- **Cell 29:** "The raw traces below" refers to cell 27, which is above it.

The verification block's `reason` fields are my round-1 reasons in my words. Each of problems 1–10 is placed under the right claim. Two remarks:

- The cell numbers in those reasons are round-1 numbers and no longer match this notebook. For example, "Cell 29" for passive-properties is now cells 32–33, and "Cell 38" for the proportions is now cell 47.
- The responses mention `questions/masoli-2020.yaml`, which I was not given, so I could not check it.

### 3. Round-1 points

**Resolved:**
- **Problem 2 (cell 22118):** cells 26–27 add raw traces, and cell 64 reruns the step claims without the cell. No outcome changes.
- **Problem 3 (fit bias):** cell 34 adds the synthetic test, the charge integral is shown as a variant, and the in-tolerance Cm is withdrawn as evidence.
- **Problem 4:** the circularity of part (i) is now stated for all four groups.
- **Problem 6 (model provenance):** cell 67 shows that the live paper at ef2fd6a plays the same four zips that the catalog's records under the new ids point to.
- **Problem 7:** the ISI is now a complete interval, and the old window is kept as a variant.
- **Problem 8:** the all-currents variant was added. It fails, and the notes now say the outcome rests on reading (b).
- **Problem 9:** cell 10 shows that every sweep shares the same first epoch.
- **Section C:**
  - EPSP units and amplifier mode are printed in cell 17. All files are current clamp.
  - The `.mod` lists are printed in cell 67. There is no synapse mechanism, and GRC_CA is the only Ca²⁺ channel.
  - The fit is overlaid on the recorded transient in cell 36.

**Answered by being passed to a reader or the authors** (claims-file defects, not changed here): problem 1 (0 mV "should not change the outcome"), problem 5 (8 ± 1 not scaled), problem 10 (reading (b) cannot resolve a 20% bound).

**Still bearing on a conclusion:**
- fig1c "reproduced" depends on both the −20 mV assumption and one pooled three-cell fit (R² 0.836, close to the 0.81 floor). At 0 mV no reading passes, so a reader who rejects the threshold change gets not reproduced.
- fig7b compares a 340 ms ISI in the strong adapting model (1453–1794 ms) with a 31 ms ISI in the regular model. This follows from how the model fires and does not threaten the outcome: every reading fails the 8 ± 0.8 pA test.
- ABF parsing (`_abf_from` scaling) has still not been checked directly. The plausible values in cells 6, 10 and 17 support it only indirectly.

### 4. Critical findings

None of the findings is rated `critical`. The two `major` findings (partial deposit, cell 20; missing mossy fiber protocol, cell 16) and the two `minor` findings (channel labels, cell 14; descriptor temperature and ages, cell 22) are each shown by the cell they name. I agree with these ratings. The 'leak1' channel is labelled pA but holds the membrane potential, which is evident from its values (r = 1.00000 against channel 0), so it fits `minor`.
