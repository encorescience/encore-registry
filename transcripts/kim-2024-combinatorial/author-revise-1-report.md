Round 1 is answered and the entry re-runs cleanly. `python tools/entry.py all` passes: the notebook ran in 52 minutes, and the final edits did not change any numbers.

**Outcome changes**
- **fig6-rnn-reuses-cd:** changed from not_reproduced to blocked (`methods_underspecified`), as the verifier proposed. The Methods only say the readout vectors are "Gaussian random" and give no scale. I added a scale parameter to `rnn_model.py` and ran 50 networks at each of five scales. The mean CD(1)·CD(2) is:

  | Readout s.d. | Mean dot product |
  |---|---|
  | 0.1/√N | 0.805 (cosine with the readout 0.787; context-2 loss up to 0.190) |
  | 0.3/√N | 0.454 |
  | 1/√N (the old main reading) | -0.112 |
  | 3/√N | -0.186 |
  | 1 | 0.145 |

  Only the smallest scale passes the 0.8 bound, and only just. Since no scale has a basis in the paper, the claim is blocked. The open question to the paper's authors now asks for the readout scale. The input s.d. is not varied because the Methods give it (0.3).
- **methods-imaging-cohort:** stays partially_reproduced, which is also the verifier's outcome. The notes now say the criterion has no rule for a partial match.

**Added or corrected**
- **Field-of-view check (problem 4):** the files hold no imaging depth or position, so I compared the mean images of every pair of sessions within each mouse.
  - Within every one of the 76 labels, the least similar pair of sessions is more similar than 95% of pairs with different labels. The medians are 0.750 within a label and 0.088 between labels.
  - Every session's closest match has its own label (233 of 233). So no label covers two fields of view, and the count of 76 stands.
  - Eight pairs of labels overlap in part. Counting any of them as one field of view would only lower the count further.
  - The minor finding on the count now says the labels were checked this way.
- **Full file tree:** one cited-version file is now listed in full. It has no behaviour, lick, video or trial-type data outside the trial table and imaging data.
- **Footprint wording (problem 5):** the notebook now says the footprint index can be rebuilt in 202 of 233 files, and that the missing trial types and task context block those claims either way.
- **Timing check (problem 6):** the notebook now says this check feeds no claim and that its dF/F floor is a choice made for the check.
- **Other files:** the README, `entry.yaml` (description, and runtime set to 55 minutes), the notebook header, the results text and the summary all match the new numbers.
- **Attempt record:** round 1 is recorded under `verifications` for all 37 claims, with the verifier's reasons and what I changed in reply.

**Not done**
- No question was added to `questions/kim-2024-combinatorial.yaml`, because the verifier found no place where the claims file misreads the paper.
- No findings are rated `critical`, so there was nothing for the round-2 critical-finding review to record.
- The 28 imaging claims keep `data_missing` as their main reason, since the cited version has no trial outcomes. The verifier suggested `metadata_insufficient` for the missing task context. That gap is already a `metadata_insufficient` finding, and the record says so.
- I did not identify the removed 15th mouse. That needs Extended Data Fig. 1g, which was not supplied.
- Nothing was committed or pushed.
