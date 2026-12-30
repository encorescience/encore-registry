The round-1 revision is written and no outcome changed. The final full run passed on all four notebooks, and `tools/entry.py check` gives 0 errors. The record holds 21 reproduced, 8 partially reproduced, 4 not reproduced and 10 blocked. The verifier agrees with 41 of the 43.

**One loose end:** after the full run I corrected a wrong sentence and its summary line in `training_schedule_and_unit_checks.ipynb`, about `fig7d-event-importance-small`. Only text changed, no code. The executed copy of that notebook still has the old wording, and the next `run` or `all` will execute everything again (about 1 h 50 min); there wasn't time for a second full run.

**Disagreements kept and recorded**
- **`fig5s2-type1-type2-overlap`** stays not reproduced; the verifier would say partially. I use the same reading for every clustering claim, and by that reading it fails. The text now says the result is fragile and that other readings would give a partial match.
- **`fig7d-event-importance-small`** stays reproduced; the verifier would say partially. The protocol goes by the claim's own seed, and none of the four other seeds passes, which is now stated everywhere.

**Added**
- **Training schedule:** I ran the code's own schedule to its stopping point on ten sessions. My errors are about 0.2 cm too high. For `fig7c-distance-without-top-units` the code's schedule would give about 18.95 cm (18.72 to 19.18) against a limit of 19.085, so that narrow miss is not settled.
- **Clock:** in all 40 sessions the spikes, events and video frames agree with the recording system's own stamps to within 3 ms. That includes the session the verifier doubted.
- **Other outputs:**
  - results without units that share spikes or fire below 0.5 Hz
  - a file listing of the deposit with its README
  - a chance level for the 3 sigma rule (41%)
- **New finding about the paper's code:** two scripts swap the columns for "top units removed" and "random units removed". The printed 17.35 cm may therefore belong to the random control, which gives 17.50 cm here.

**Corrected**
- The clustering shortfalls are now described as a mismatch between the Methods and the code, not a failure of the data.
- `type-no-difference-distance-importance` now says that it reverses with the code's clusters.
- The notebooks now give the same digits on different processors, and the notes and conclusions match the final run.

**Not done**
- The other-decoder comparison, the draws with replacement and the extra seeds still use one fold of five, for time.
- The code's schedule was not run on all 40 sessions.
- I added no question for a reader, since the verifier found no misreading that changes an outcome.
