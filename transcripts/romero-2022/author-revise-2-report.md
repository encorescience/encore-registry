The round-2 revision of `romero-2022-01` is finished and no outcome changed: 4 claims are not reproduced and 26 are blocked. The verifier agreed with all 30, and I proposed no changes, so there is nothing for a third round. The entry re-ran with 0 errors. I did not commit or push.

## Corrected
- **Figure 2B:** the record now states the evidence against the adopted way of cutting epochs.
  - The best fit to the printed values counts epochs per file without subtracting the baseline (distance 1.66, against 2.71 for the adopted one), and it gives "partially reproduced".
  - The paper's 40 min test implies about 40 trials. Epochs counted per file give 40 or 41, and the adopted ones give 43.
  - The outcome stays because the net response in 0 to 40 ms fails at 40 min however the epochs are cut.
- **Figure 2A:** the notes, conclusion and README now say that its pre-cTBS file is also listed as a post-cTBS file of another neuron. Its "before" level may therefore follow an earlier cTBS. What the outcome depends on is now stated with its alignment and window.
- **Figure S4:** the 31.6% in the 32-neuron subset is now marked as within tolerance.
- **Condition code finding:** this was wrong and is now rated `major`. Following the deposit's README selects the 36,038 no-stimulation trials, not none.
- **Smaller fixes:**
  - The findings on clock restarts, missing epochs and pulse time now match printed outputs.
  - The clock check against file names is now printed.
  - The entry's README no longer says the same notebook could test the blocked claims.
  - The evidence missing from the round-1 reason for Figure 2B is restored.

## Added
- **Finding 16 (`minor`):** four of monkey A's 35 pre-cTBS recordings were made after an earlier post-cTBS recording on the same day. Without those neurons, one reading that is not adopted puts Figure S4 within tolerance (31.2%), and the record says so.
- **Outputs:** for both example neurons, a ranking of all 72 combinations by fit and the trials in each test.
- **Round 2** is recorded for all 30 claims.

## Not done
- **25 claims are still blocked because monkey Y's files are missing.** Only 100 of the 226 files were staged again, and Dryad downloads need credentials this run does not have. Testing these claims needs the other 126 files and additional code in a new attempt.
- **No reader question:** the verifier found no misreading that changes a tested claim.
- **No critical findings to record:** none is rated `critical`.
