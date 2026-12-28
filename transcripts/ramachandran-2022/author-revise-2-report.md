I've worked through every point in the round-2 report and re-run the entry, which passes `tools/entry.py check` and `all`. No outcome changed, and none needed a `proposed` change: 8 reproduced, 4 partially reproduced, 4 not reproduced, 7 blocked.

**fig4ce-correlation-duration, where the verifier disagreed (it would give partially reproduced).** I accepted that the assumption was unreasonable and revised it. Both duration claims (fig3c and fig4ce) now use only sessions whose post block is 55 min or more; the old analysis is shown as a variant. The verifier said it would rate the claim partial unless some reading reaches 0.45 to 0.55 without the short blocks. All 48 readings now run that way, and 8 of them meet the full criterion. For example, all ultrasound sessions with S1 and a 5-min baseline give 0.460, with a median of 10 min for the others. So I kept "reproduced", recorded the disagreement, and changed `measured` to 0.46 and 10 min. The notes say the pass is narrow: the first reading the criterion lists gives 0.444, which is only in the partial band.

**fig3c-increase-duration.** Under the revised rule it is still reproduced, with a median of 15 min (E1) and 6 of 15 sessions lasting to the end; `measured` is now 15. The notebook now prints the verifier's point about the criterion: the median over the sessions that end is 5 min, and only 2 fall in 10 to 20 min. The verifier called this a weakness of the claims file's criterion, so I left the claim unchanged and added it as a question for a reader in the new `questions/ramachandran-2022.yaml`.

**Notes, outputs and text corrected:**
- **fig4a-correlation-vs-sham:** the notes now say the 10 Hz difference rests on BH256_10sham. That session fails the stricter lock check G2, has one 10-min baseline bin and an 18.2-min post block, so the outcome depends on choosing G1 over G2. The claim cell prints these numbers.
- **fig4a-100hz-highest:** the claim cell now prints the "corrected p 0.87 (B1), 0.25 (B2)" that the notes quoted for 100 against 125 Hz without the lock check.
- **fig4fh:** the notes say the outcome rests on reading S3, reading R1 and the single 50 Hz session BH246_50sham, and that sham sessions have hubs at a similar rate (3 of 22).
- **fig3a:** the notebook now prints that the average PSTH covers all 1,119 units, 1,114 of them with a spike in the window. The per-unit counts use those 1,114.
- **Summary, README and finding 1:**
  - Duplicates: 58 recordings are deposited two or three times and BH274_75sham once.
  - Date: one copy of 55 of 59 recordings is filed under 2021-11-03.
  - Shared sham part: the finding cell now tests every file. All 56 files of the 27 rats with more than one file share the sham part; the other three files are their rat's only file. BH252_100sham does share it, at 4% of spikes, which is below the layout step's threshold.
- **fig3b-control notes, the notebook section on claims not tested, and finding 9:** the extra 6 to 29 min run on from the ultrasound session's post block with no join in between.

**Finding 1 (critical).** The verifier agreed it is critical. I kept the rating, made the statement precise as above, and recorded the review under the round's `findings`. The notebook now shows that both published versions and the draft hold identical asset IDs, so every finding about the data gives `versions` 0.220820.1811 and 0.220927.0404.

**Record.** Round 2 is under `verifications`, with the verifier's reasons in its words and my responses. I also added the verifier's round-1 point 7, which the round-1 entry had left out.

**Not done:** I did not change any claim's statement, expected values or criterion. Nothing is committed.
