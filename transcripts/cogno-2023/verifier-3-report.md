**Verifier report, round 3: cogno-2023-01**

Notebooks are abbreviated mec (`reproduce_cogno_2023_mec.ipynb`) and checks (`reproduce_cogno_2023_mec_checks.ipynb`). Cell numbers are 0-based indices.

**Scope.** The attempt record has 46 outcomes, one for each of the 46 claims in the claims file: 14 reproduced, 13 partially reproduced, 18 not reproduced and 1 blocked. Only one outcome has a `proposed` entry: fig1-primary-frequency-below-0p1. In round 2 I also disagreed on fig1-oscillatory-cells-calcium, but no change is proposed for it, so it is not reviewed here.

| Claim id | Proposed outcome | Agree | My outcome if different | Reason |
|---|---|---|---|---|
| fig1-primary-frequency-below-0p1 | not reproduced (from partially reproduced) | Yes | — | See below. |

**Reasons for fig1-primary-frequency-below-0p1**

1. **The numbers come from the data.**
   - **Reading a (mec 49):** the code takes, for each session, the largest primary frequency over the cells that pass the W = 20 s shuffle test. The test is `osc.epoch_shuffle_test`, run in mec 46: 2,314 of 3,274 cells pass. The printed per-session maxima are 0.0264, 0.0227, 0.0274, 0.0331, 0.0274, 0.0274 and 0.0274 Hz. No oscillatory cell is at 0.1 Hz or above.
   - **Reading b (checks 19):** the test is `osc.epoch_shuffle_test_b`, run on the concatenated sequences with the 0.003–0.1 Hz search band. The printed maxima are 0.0434, 0.0246, 0.0302, 0.0331, 0.0359, 0.0274 and 0.0387 Hz.
   - The record's measured values (0.0227 and 0.0331), the proposal's figures (0.0246 and 0.0434), and the counts inside 0.0324–0.0627 Hz (1 of 7 under a; 4 of 7 under b) all match these outputs.
   - Both expected values fail under both readings:
     - lowest maximum: 0.0227 Hz (a) and 0.0246 Hz (b), against a tolerance band of 0.0324–0.0396 Hz;
     - highest maximum: 0.0331 Hz (a) and 0.0434 Hz (b), against a tolerance band of 0.0513–0.0627 Hz.

2. **No choice was made to reach the result.**
   - The proposal moves the outcome to a less favourable one, and it rests on no new analytic choice. Reading a is the cell set and peak definition already used for fig1-oscillatory-cells-calcium. Reading b is the code's reading from the claims file.
   - Using 7 sessions instead of the paper's 15 could explain why the highest maximum is missed, since the 0.057 Hz session may not be among the 7. It cannot explain the lowest maximum, assuming the 7 sessions are among the paper's 15. Every session of the paper has a maximum of at least 0.036 Hz, and here 6 of 7 (reading a) and 3 of 7 (reading b) fall below 0.0324 Hz. That assumption is uncertain, because the oscillatory classification itself is not established (edf5d).

3. **The criterion is applied as written.**
   - The criterion defines reproduced as follows: under reading a, no oscillatory cell at 0.1 Hz or above, and the per-session maxima within the range widened by 10%. Under reading b, only the range is tested.
   - The range fails under both readings. The criterion defines no partial outcome. The one part that holds (no cell at 0.1 Hz or above) does not add a quantitative match.
   - The claim's expected values are only the two range bounds, and both fail. So not reproduced is the outcome the criterion supports. Partially reproduced would rest on a sub-condition the criterion does not separate out.
   - The proposal says the satisfied part is weak because the largest maximum is 0.0331 Hz. That is true as a description, but it is not needed for the outcome.

4. **The proposal's text matches the outputs.**
   - It says the verifier gave not reproduced in both earlier rounds. That is correct: round 1 cited cell 38 of the earlier execution; round 2 cited mec 49 and checks 13. In the current execution the reading-b table is at checks 19 and the proposal at checks 21.
   - The markdown in mec 50 and checks 20–21 states the same numbers as the code outputs.

I found no place where the claims file misreads the paper for this claim.
