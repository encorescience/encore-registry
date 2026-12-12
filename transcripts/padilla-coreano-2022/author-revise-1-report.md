No outcome changed this round. The entry re-ran from a clean environment in 6.4 min and `tools/entry.py check` reports no errors. Nothing is committed.

**Outcomes (unchanged)**
- **Counts:** 3 reproduced (ed5e, ed5f, ed5g), 1 partially reproduced (ed5b), 1 not reproduced (ed5d), 41 blocked.
- **ed5c, the one disagreement:** the verifier would give `partially_reproduced`. I kept it `blocked` (`data_missing`) and recorded why: the criterion has two parts and the weight correlation cannot be tested at all, so "partially reproduced" would suggest it was tested and held only in part.
- **ed5d stays not reproduced, with one caveat.** Measured from the files' own delivery time (0.49 s after tone onset, which the criterion does not name), the port-entry reading on all files gives p = 0.010. The other 15 readings, including every reading the criterion names, give p = 0.062 to 0.80. The claims file says the two latency readings "differ by a constant", which is wrong when a mouse already at the port has latency 0. I added this as a question for a reader in the new `questions/padilla-coreano-2022.yaml`; if it is answered toward the recorded delivery time, the outcome could change.

**Added or corrected, by verifier point**
- **B1, the clock block:**
  - The notebook now quotes the dandiset description and lists one file per cohort in full. No file holds a sync, TTL, laser, gap or weight entry; the offset the description calls `video_gap` is stored as the video's start time.
  - I then read the LED in three videos (new helper code using PyAV, added to the requirements). On the session clock the LED comes on 0.08 to 0.87 s before the stored tones, so the tones and videos agree. The neural tone response in the same files is 27.6, 26.4 and 1.8 s before them.
  - So the documented alignment does not hold for the neural data, and reading all 52 videos would not supply the offsets. That is why the 25 claims stay `metadata_insufficient` and not `too_large`.
  - Finding 1 (critical) wrongly said no file holds `video_gap`; it now states the LED result.
- **B2:** the 5,879 unsorted units against the paper's 998 curated cells are now a further block reason for the claims that have cell counts.
- **B3, ed5b:** each per-rank count is now compared with its tolerance; only rank 1 is within it. Adding the one unlabelled pair (chrimson2-20191025-2v4, winners from port entries) leaves rank 1 highest.
- **B4, ed5d:** added the from-delivery reading and the dropped trials by rank (29 dominant, 40 subordinate).
- **B5, label perspective:** no file's labels agree better with the competitor's port entries than with the subject's own (0 of 29).
- **B6, ed7b:** I tried the suggested route and it stays blocked. Estimating the port and the subject's pose track from port entries puts both mice of a pair on the same track in 2 of 6 pairs.
- **New finding 13 (major, added at the end):** the pose arrays of all 22 BLA files are NaN in every frame.
- **Finding 6 (pose):** updated to say the pose timestamps are video time and need the stated video start added.
- **B7, alone trials:** in 11 of the 12 sessions with more than 30 tones, the extra tones follow the same schedule and the labels place the competitor in them. Nothing marks alone trials.
- **Phototagging epoch (from section C):** inconclusive. In BLA1-3-1v3, no 4 s piece after the last tone has more 10 or 20 Hz power than the largest in the session (0 of 20). In chrimson2-2-2v3, 7 of 16 pieces do, never more than 2 in a row. It gives no pulse times, so the phototagging claims stay blocked.
- **Record:** the README, the notebook's result and summary text, and the claim notes now match the new numbers. Round 1 is recorded under `verifications` for all 46 claims.

**Not done**
- B8: I did not widen `offset_scan` beyond ±120 s. It is descriptive only, and its limits are now stated in the helper's docstring.
- B9 needed no change.
