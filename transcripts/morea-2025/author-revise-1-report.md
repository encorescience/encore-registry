I've worked through the round-1 report. One outcome changed. The entry re-ran cleanly with `python tools/entry.py all entries/morea-2025` (16 s, 0 errors), and the check passes on the entry, the attempt record and the new questions file. Nothing is committed.

**Outcome changed**
- **exp4-scrambled-lines-no-uncrowd**: from reproduced (assumed) to **not_reproduced**, as the verifier gave it. The criterion says "no effect" holds only when the adjusted p is 0.05 or more. Scrambled Cubes gives 0.0471, so the paper's own test finds an effect. The data match the paper's printed t = 2.60 and d = 0.75 exactly. The issue is that the paper calls 0.047 not significant.
- I read the criterion's "0.045 to 0.05" clause as a rule for reporting the value, not for deciding the outcome. I removed `assumed`, revised the conclusion, notes, deviation, summary and README, and asked a reader about the conflict between the two clauses.

**Added or corrected, by verifier point**
- **Log thresholds (point 9):** a new notebook section reruns the main tests on log thresholds:
  - the four ANOVAs;
  - the Experiment 1 and 2 contrasts;
  - the tests against the vernier alone;
  - the Experiment 3 tests;
  - Table 1.

  Every conclusion about significance stays the same. Only the arcsec values match the paper's printed numbers, so the paper used arcsec.
- **exp3-isi-effect (point 3):** the helper now works out the mixed model's degrees of freedom from the data instead of fixing them in the code. The notebook shows the claims file's two readings are the same test on these data: their F values differ by 0.00002. No model I tried gives the paper's 64 error degrees of freedom. The outcome stays partially reproduced.
- **exp2-interaction (point 1):** I added a reader question about the paper's printed F and partial eta squared, which cannot both be true. The outcome stays partially reproduced.
- **exp2-lines-preview-no-effect (point 5):** the notebook now prints 1.62/√10 = 0.512, so the paper's d was computed from its own wrong t. The conclusion, notes and finding say so.
- **What the verifier could not check:** a new cell prints, for each of the 24 simulated conditions, when the vernier appears, the time window the model code sums, and the code lines that set it. It also prints the lines that scale the model's layer images.
  - Every layer's image is scaled by one shared maximum, so the segmentation fractions compare like with like.
  - The windows run 20 to 120 ms after the vernier appears, except in the three 160 ms conditions, where they run 60 to 160 ms. The paper says "generally 20 to 100 ms". The code_mismatch finding now says this and points at the new cell.
- **exp3-model (point 10) and exp4-model (point 11):** the notes and conclusions now say the model shows no advantage at all at the longer gaps (260, 600 and 1,000 ms). They also say the Central-Rectangle below Lines ordering in Experiment 4 rests on a 0.004 gap between two single noise-free simulated trials.
- **Record:** round 1 is recorded under `verifications`, with the verifier's reasons in its own words and my response for each of the 24 claims. Points not tied to one claim are covered in `reviewed`. The new file is `questions/morea-2025.yaml`.

**Not done, and why**
- **Points 4, 6, 7, 8 and 12:** no change. The notebook and record already said what the verifier described.
- **Where the paper's F(7, 64) comes from:** still open. The deposited files hold no analysis script, so it stays a question for the paper's authors.
- **No finding is rated critical,** so there were no severity reviews to record. This was round 1, so nothing was written under `proposed`.
