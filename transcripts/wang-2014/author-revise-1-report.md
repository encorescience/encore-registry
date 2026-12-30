I've taken up every point in the round-1 report, and no outcome changed. `entry.py all` passes from a clean environment in 9.8 minutes (34 before), and I checked the conclusions against the new outputs. Nothing is committed.

**Outcomes**
- The verifier agrees with all 29 outcomes, recorded claim by claim under `verifications`.
- 26 claims are blocked (`data_missing`), `fig3c` is partially reproduced, and `fig3d` and `figs10` are reproduced.

**An error the report did not mention**
- The model's theta cycles were cut at the peak of the theta input, which split each burst of activity in two. They now run from trough to trough.
- The ratio of theta-sequence speed to field-sequence speed goes from 1.05 to 4.5; the paper plots about 5.
- Sequences now also appear with theta at the slowest cue speed. Field lengths don't change.

**Added**
- **Fig. 3c:**
  - Field durations at four edge definitions. At 5% of the peak they last 0.87 s, close to the 0.9 to 1.0 s the paper plots.
  - Four readings of the noise amplitude, a sweep of the sequence thresholds, and rate rasters.
- **Fig. 3d:** the two cue speeds read from the panels, and seven cue strengths.
- **Supp. Fig. 10:** speed and coherence over DC input and noise.
- **Rat i01:** episode and place cell counts as a variant only. One of 32 readings matches a rat of the paper, which I treat as weak evidence.
- **Archive:** a per-session recording table, and MD5 checks that match for all 13 archives.

**Corrected**
- The blocks now rest on the metadata, not on theta strength.
- The descriptor's statement that this paper used some of these data is now addressed.
- The model code defaults to the adopted noise reading.

**Questions for a reader** are in `questions/wang-2014.yaml`: the paper's own model measures (`fig3c`), the Fig. 3d cue speeds, and the source panels for `fig2h` and `fig2i`. I did not change the claims file.

**Still open**
- In Supp. Fig. 10b the high-input bump circles the ring in about 0.07 s, roughly six times faster than this model at I = 10. No input up to 100 reaches that speed. This is recorded and asked of the authors.
- No output can show that the sequence thresholds were set before the model was run, so I dropped that statement. With the adopted noise reading, no threshold setting in the sweep changes the result.
- The injection status of each session can't be established from the archive.
- My figure readings are by eye.
