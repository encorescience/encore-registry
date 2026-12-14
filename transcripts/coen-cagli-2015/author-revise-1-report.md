I've worked through every point in the round-1 report. The notebook was re-run with `python tools/entry.py all entries/coen-cagli-2015`: it passes with 0 errors, the conclusions match the new numbers, and `check` passes on the updated record. Nothing is committed.

**Outcome changes**
- **fig1b-grating-correlation:** not reproduced → partially reproduced, as the verifier gave it. The correlation is positive and significant (p = 1e-05), and its rho of 0.374 is only 0.004 below the tolerance.
- **fig2-standard-model:** reproduced → partially reproduced, as the verifier gave it; measured is now 0.474. I agree the per-pair value inside the tolerance (0.515, median −0.059) is an artefact. Pooling over held-out pairs, only the sampling-oracle readings under the spontaneous SD are inside (0.462 to 0.475). Every response-SD selection is below (0.18 to 0.41), and the main reading gives 0.429. Marked as resting on the pooled reading.
- **supp-fig2a-probabilities-bimodal:** reproduced → partially reproduced, a change the verifier did not ask for. On the 121-neuron response-SD subset, which is inside 126 ± 12.6, the probabilities are as bimodal, but the probability gate beats the binary gate (0.360 against 0.343, p = 0.0002). Marked as resting on the choice of subset.
- **supp-modeling-heuristic:** blocked → partially reproduced. It is now computed from Eq. S8, read from the supplement PDF's typeset pages because the extracted text is garbled. The best ratio β/α is 1.63 to 1.69, against the paper's 1.7. At 1.7 the two maps' 0.5 contours agree on 72% to 99% of the grid depending on the range and spacing of energies, and pass the criterion's 0.9 only on the linear grid. Marked as resting on that grid.
- **fig7c-example-image:** still blocked, but the reason changed from `metadata_insufficient` to `other`, as the verifier gave it.
- **fig1-mean-mr:** still reproduced, but now marked as resting on the pooled spontaneous rate. With the rate taken after each image instead, no reading is inside the tolerance.

**What I added or corrected**
- **Image-set readings:** a new cell gives non-NaN P_HOMOG counts per neuron (346 neurons, 62,635 cases). It also checks the non-NaN pattern against each response criterion. A 1-SEM criterion agrees for 85% of pairs, against 58% and 49% for the two SD readings. fig1, fig1b and fig1c are also run on the per-image spontaneous rate, the 1-SEM set and the non-NaN set. The per-image rate gives 38,587 cases (the paper has 38,591), but over 382 neurons and with an NMR of 1.615.
- **Warm-start leakage:** a new cell refits 30 randomly drawn neurons from a fixed grid of starts. The mean drops by 0.003 to 0.005 for the standard model and 0.001 to 0.002 for the flexible one, so none of these conclusions changes.
- **Homogeneity share:** now broken down by animal and over all non-NaN pairs. 88.7% are homogeneous and only 2 of 346 neurons are below one half, so the near-universal gate comes from the files, not the selection.
- **Downstream claims:** each one is now also run on the 121-neuron subset, which is inside 126 ± 12.6. Apart from supp-fig2a, no outcome changes.
- **Record:**
  - updated notes and deviations;
  - the round-1 `verifications` block;
  - an `inputs` entry for the heuristic, which `check` required;
  - a new finding 15 (`paper_inconsistency`): the limits Eq. S11 and S12 print do not follow from Eq. S8.
- **Questions for a reader**, in the new `questions/coen-cagli-2015.yaml`:
  - whether a 1-SEM response criterion, or the non-NaN P_HOMOG set, should be allowed as a reading;
  - whether prediction quality may be pooled over held-out pairs instead of averaged pair by pair.

**What I did not do, and why**
- **Grid-start refits in the main run:** the main run keeps the warm-start refits. Refitting every neuron from the fixed grid would multiply the run time several times; the 30-neuron check shows the bias is small.
- **Models on the non-NaN image set:** not refitted. With about three times as many images per neuron, the cost does not fit the time limit.
- **fig1c-significant-weaker resamples:** kept at 10,000, not the Methods' 25,000. Over five seeds the count moves by 15, and it is about 5,000 below the tolerance.
- **Run time and small count shifts:** the run now takes about 53 minutes on this runner, against 22 before, and `entry.yaml` says 55. Under the 60-minute limit, but close. A few secondary counts moved by 1 to 6 from round 1 with the same code; for example, the 122-neuron subset is now 121. The record notes this.
