I've revised the entry in reply to the round-1 report. One outcome changed. The entry runs clean in about 2 minutes, its checks pass with 0 errors, and nothing is committed.

## Outcomes
- **`fig2e-sn-power-offset`: reproduced → partially reproduced.** I accept the verifier's objection.
  - **NHP 2:** the rise at offset holds in all 16 settings with the test on ranks.
  - **NHP 1:** "no longer significant" holds only if contacts are normalized over the whole recording (8 of 8 settings). It fails with normalization over each seizure's extract (0 of 8).
  - The paper does not say which normalization it used, and the levels in S1 Table do not settle it. The outcome keeps only the half that holds under both.
- **The other 21 outcomes are unchanged**, and the verifier agreed with all of them: 1 reproduced, 3 partially reproduced and 17 blocked.

## Added or corrected
- **Coherence (`fig3b`):** the result line now says the outcome becomes not reproduced if all contacts are kept. That variant is run over all 16 settings with full tables. A noise floor and a comparison with all of S2 Table are also added.
- **HPC power at onset:** the conclusion now says the 1-7 Hz result in NHP 2 is weak, because the mean falls while most seizures rise.
- **Seizure marks:** the notebook now has plots of all 53 used seizures, a lower marking threshold, and start marks moved 1 to 5 s earlier.
  - Starts in NHP 1 may be 1 to 2 s late in some seizures.
  - The outcomes at onset do not survive moving the starts 2 s earlier.
- **Other checks:**
  - Tukey's test is applied to every criterion.
  - There are no clipped samples in any analysed period.
  - The evidence on chan5 and the other outside contacts is shown. The wrong statement about marking on chan5 is corrected.
  - The weak electrode assignment in NHP 2 is stated.
- **Unverifiable claim removed:** the notebook no longer says the main reading was fixed before the tests.
- **Record:** the round is under `verifications` for all 22 claims.

## Not done or not resolved
- **Post-ictal HPC power in NHP 1:** it is far lower here than in S1 Table, and I could not find out why. The main settings are also run without that period. Two offset results in NHP 1 then become significant: HPC power at 1-7 Hz and SN power at 8-12 Hz.
- **What chan5 is:** it could be the chronic HPC lead or a cortical contact, and nothing in the files says which.
- **When the main reading was chosen:** no output can show this.
- **Questions for a reader:** none added, because the verifier found no misreading of the paper that changes a test.
- **Critical findings:** none in the record, so none needed review.
