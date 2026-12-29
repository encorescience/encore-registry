The round-3 verifier agreed with both proposed changes, so both outcomes changed and no proposals remain.

**Outcomes changed:**
- **fig4e-opto-modulation-genotypes**: changed from reproduced to **partially reproduced**. It is still marked as resting on an assumption (the block-2 light regressor) and as seed-sensitive. Under the claim's own seed, Npy has more light-tuned units than Ctl (13.9% against 10.0%, p = 0.035), so the "not Npy" part of the claim fails. The other two parts hold.
- **fig4h-opto-clusters**: changed from partially reproduced to **reproduced**. With the PCA loadings as features, as the criterion specifies, two opto clusters meet the 90% rule. The record now says plainly what the verifier asked for: the number of units clustered (2,189) is outside the expected 1,770 ± 177 with the main set of fitted units.

**Also updated:**
- **Attempt record** (`attempts/calvigioni-2023-02.yaml`): both outcomes are changed, their notes and deviations rewritten and the `proposed` blocks removed. Round 3 is recorded under `verifications`: one result per claim, each with agreement, the verifier's outcome, its reasons in its own words, and my response.
- **Notebook**: the two conclusion cells, the seed-sensitivity section and the summary.
- **Entry README**: the outcome table and the note about the third round.
- **Questions file** (`questions/calvigioni-2023.yaml`): I added a question for a reader about fig4h. The verifier flagged this as a possible misreading of the paper in the claims file. The paper names two opto clusters, but here three more are mixed, and the criterion as written does not count them. The claim itself is unchanged.

`python tools/entry.py all entries/calvigioni-2023` passed with 0 errors; the notebook ran in 1,472 s. The executed outputs match the numbers now in the record. Nothing was committed.
