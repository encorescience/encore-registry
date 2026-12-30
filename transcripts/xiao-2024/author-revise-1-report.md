The round-1 revision of `xiao-2024-02` is finished, and no outcome changed. The verifier's outcome matches the record on all 29 claims: 15 reproduced, 8 partially reproduced, 1 not reproduced and 5 blocked. The full entry was re-run (45, 19 and 41 minutes for the three notebooks), and the entry check gives 0 errors.

**The verifier's 11 points**
1. **Nonface rule:** the claims file follows the paper's code where the Methods differ. I added a question for a reader in `questions/xiao-2024.yaml`. The affected conclusions now give the result under the Methods' rule. Under it, the `fig2b-fsi-correlated` r is 0.51, which would fail.
2. **Fixation-dot trials:** these are now left out of `fig5c`, using the event files on OSF. The count is 1,772 neurons and r is 0.342, against 1,869 and 0.335 with all trials. This explains little of the mismatch.
3. **`fig6b`:** the new `03_models.ipynb` tests it on one session per area.
   - Models beat shuffled responses for nonzeroth fixations in all six areas, but for zeroth fixations only in CIT and AIT.
   - With 126 to 270 zeroth fixations per area, that is too little to judge the claim, so it stays blocked.
4. **`fig5hi`:** I added P values, pair counts, five seeds and the 10-ms grid for all V2 and V4 sessions. Between 7 and 28 neurons are significant before onset under each seed, and 5 under all five.
5. **Monkeys per area:** the paper's rule for rare monkeys, applied to its code's own unit list, gives exactly its 8 and 7.
6. **Cost text:** it no longer contradicts the notebook's output.
7. **Undefined null draws:** fixed; no printed result changed.
8. **`fig1g` windows:** fixed. CIT no longer passes, which leaves V2 and PIT.
9. **`fig4c` drop:** it is now also reported from first to last bin, as the criterion words it.
10. **`fig5f` alignment:** no change needed.
11. **4-dva match rule:** no change needed.

I also added the other outputs the verifier asked for on `fig2b`, `ed2bc` and `fig6d`. There are four new findings about the paper or its code. One is that the code cuts image patches wrongly for images that are not square.

**Not done**
- `fig6d`, `fig6f`, `fig7d` and `ed9b` remain blocked. Image features for even one patch per fixation would take about 208 hours here.
- `fig6b` was not run with patches centred on each neuron's receptive field, as the paper's code does.
- `fig5hi` without the condition on match starting points now runs only for V2 and V4, to keep the main notebook under an hour.
