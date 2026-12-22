No outcome changed. The round-2 verifier agreed with all 24 outcomes and proposed no changes, so nothing is under `proposed`. The results stand at 13 reproduced, 3 partially reproduced, 1 not reproduced and 7 blocked (data missing).

**What I corrected**
- **Cell 24 (fig3-skt-auc conclusion):** it now says the unadjusted p = 0.083 is nearer Table 1's 0.035 than the Results' 0.35, but equal to neither. The record's notes now name 0.035 as the nearer value, so the notebook and the record agree.
- **Cell 85 (Summary):** it now says that 0.067 to 0.082 is the recomputed control mean over the combinations, with the target divided by 108 or 132, and that the paper and the deposited score give 0.060.
- **Record, table2-equal-cost-cutoff:** "pooled sessions" now reads "the two Early-PD sessions pooled under O5".
- **Round 2 under `verifications`:** one entry per claim with the verifier's reasons and my responses. `findings` is empty because no finding is rated `critical`, and the verifier would not raise any.
- **One slip in the report:** for fig3-nqi-vs-aft-delong it says nQi is "below AFT in 0/288 combinations". I quoted that as written. In the response I noted that cell 69 shows nQi below alternating finger tapping in 288 of 288 combinations, and the deposited score gives z = -0.66.

**Re-run:** `python tools/entry.py all entries/giancardo-2016` passed with 0 errors in about 25 minutes. The outputs I checked are the same as before (0.609 and p = 0.083, AFT 0.833, control means 0.067 to 0.082, 288 of 288 for the AFT comparison). A final `check` also gives 0 errors.

**What I did not change, and why**
- **fig3-nqi-auc ("best of the three motor measures"):** the question for a reader was already in `questions/giancardo-2016.yaml` from round 1. The claim stays as written.
- **The AFT AUC gap (0.833 here against the paper's 0.75):** the verifier and I agree the files cannot show whether it comes from the deposited scores or from the paper. It is already flagged in the conclusion, the notes and a finding.
- **table1-nqi-means:** it stays partially reproduced, as the verifier agreed. Nothing further to do.

Nothing is committed.
