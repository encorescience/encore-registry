I've revised the attempt for every point in the round-1 report. `python tools/entry.py all entries/locatelli-2021` passes with 0 errors, the notebook runs in about 3 minutes, and the conclusions match the new numbers. Nothing is committed.

**What changed in the outcomes**
- **sepsc-frequency-poisson** changes from blocked (methods_underspecified) to **not_reproduced**, marked as resting on an assumption (`assumed: true`), because it depends on detector settings the paper does not give.
  - The verifier was right: the old detector measured noise peak-to-peak and counted noise as events. On white noise it found 66 to 98 Hz at 3 SD.
  - A new detector takes the baseline from 4 to 1.5 ms before the peak and estimates noise without clipping. It finds no events in white noise at 5 SD. It recovers 0.90 of added synthetic 20 pA events and 1.03 of 40 pA events, but only 0.64 of 10 pA events.
  - With it, the stimulus-free stretch at 5 SD gives **3.02 Hz** (SEM 0.45, 3 cells), against 3.4 ± 0.3. That is 0.08 Hz below the lower bound; the inverted trace gives 0.41 Hz. p(1) is 0.036, inside the paper's tolerance.
  - No reading run is within tolerance (0 of 4 named readings, 0 of 8 with the unfiltered trace, 0 of 12 noise windows, 0 of 8 with the old detector). The notes say the evidence is weak: few seconds of recording per cell, and small events are undercounted.
- **golgi-passive-properties** stays not_reproduced but is now marked as resting on an assumption. As the verifier asked, I ran the full set of fits on the 50 kHz EPSC test step. In 3 cells, Rin less Rs is **187.41 MΩ**, inside the upper bound of 187.5. tau_vc is 157 to 471 µs, outside under every fit window. On that source the claim would be partially reproduced. Using the IV files is now an assumption, recorded as a deviation that quotes the data descriptor naming the IV protocol.
- All other outcomes are unchanged.

**What I added or corrected**
- **Latency claims:**
  - An unfiltered latency reading: the first-peak mean is 1.78 to 2.13 ms, none within tolerance.
  - The first narrow peak is now checked for width (SD at most 0.5 ms) and for the 1 to 3 ms range on onset latency. The main 32 readings are unchanged (1.83 to 2.82 ms, 0 of 32).
  - A 1 to 3.5 ms monosynaptic-range variant. It reclassifies Subject06, which is excluded by the basal-current rule, as multimodal; the conclusion now says the isolated d-EPSC variant depends on the 1 to 3 ms range.
- **Dataset version:** a notebook cell prints the Knowledge Graph record of v1, which names no other version.
- **Record and files:**
  - The series-resistance mismatch with the paper (IV files 10 to 36 MΩ against 7.8 ± 0.5) is in the notes.
  - The assumed 0 mV IV holding is now a deviation.
  - The author questions about sEPSC detection and passive properties (findings 7 and 8) are updated.
  - The helper docstring, README, header and summary are updated.
- **Verification round 1** is recorded under `verifications`, with the verifier's reasons and my responses for all 30 claims.

**What I did not do, and why**
- **blocked_by:** the verifier would label the two latency-class blocks `data_missing`. I kept `other`, because the protocol uses `other` when the claim's own selection leaves too few cells, and the recordings are in the dataset. This disagreement is recorded in the responses.
- **Evoked-event detector:** I kept the original detector for the latency histograms, which have overlapping events, and stated this in the summary.
- **Questions file:** the verifier reported no misreading of the claims file, so I added no reader questions.
- No finding is rated critical, so there was nothing to review there.
