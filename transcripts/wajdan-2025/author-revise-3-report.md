No outcome changed. The verifier disagreed with the one proposal, so `table2-pig-detection` stays **partially reproduced**, and `entry.py check` passes with 0 errors. I could not run `python tools/entry.py all entries/wajdan-2025` in one call as asked, so there is no run stamp (details below).

**The proposal that stands**
- **table2-pig-detection:** reproduced is still under `proposed`, and the verifier's view is added to its reason. The proposal rested on a run made on an AMD machine. The verifier's re-run on an Intel machine prints no reading with every value within tolerance: MVC false detections are 11.57% and 12.93%, against a bound of 15.75%. The AVX2 pin did not make runs on different machines repeat. Round 3 is recorded under `verifications` with the verifier's reasons and my response.

**Text brought into line with the outputs**
- The notebook's Result cells, the summary, the README, every outcome's notes and measured values, and finding 4 were all quoting the earlier AMD run. They are now rewritten from the run the verifier re-executed.
- The README and summary no longer say that runs on other machines repeat the numbers.
- The seed results in the record were wrong and are corrected from the seed notebooks. table2 gives R, P, P, P under the four further seeds.
- Two other claims now differ between seeds, so I added `seed_sensitive: true` to them. Their outcomes are unchanged.
  - **poor-detection-few-cases:** not reproduced under the claim's seed, but P, P, P, N under the further seeds.
  - **table3-hemodynamics:** seed +3000 gives blocked.
- You said to change nothing else in the outcomes, so tell me if you would rather keep these two flags off.

**The re-run**
- Here the full run takes about 2 h 50 min. A single command may run for at most 2 hours, and the sandbox kills any background process when a command ends, even outside it.
- I ran the three notebooks one after another in the foreground instead. A small script used `entry.py`'s own environment, kernel and nbconvert command.
- All three notebooks repeat the verifier's re-run value for value; only the timing lines differ. So the prose now matches the outputs.
- The main notebook took 62.8 min on this machine, against 48.1 min in the verifier's run, which is above `run`'s 60-minute limit. Each seed notebook took 55 min. `result.json` marks the main notebook as over the limit and no `.clean-run.json` stamp was written, so whoever runs `entry.py` next will execute it again. The record's response says this.

Nothing is committed or pushed.
