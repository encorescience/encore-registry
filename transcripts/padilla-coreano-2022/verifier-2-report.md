**Verifier report: Padilla-Coreano et al. 2022 on DANDI:001749, round 2**

There are 46 claims in the claims file and 46 outcomes in the attempt record:
- 3 reproduced: ed5e, ed5f, ed5g
- 1 partially reproduced: ed5b
- 1 not reproduced: ed5d
- 25 blocked as metadata_insufficient
- 16 blocked as data_missing

No outcome carries `assumed: true`.

### 1. Outcomes

- **I agree with 45 of the 46 outcomes.** These are all the blocks, ed5b (partially_reproduced), ed5d (not_reproduced) and ed5e, ed5f and ed5g (reproduced). Each matches the printed numbers in cells 40, 46, 49, 52, 55 and 58.
- **ed5c: I still disagree, but it changes no conclusion.** The rewards part meets its criterion (p = 0.880, cell 43), and only the weight correlation cannot be tested. I would give partially_reproduced. The record keeps blocked (data_missing), states why, and records my view.
- **Assumptions.** No outcome is marked `assumed: true`. The one assumption about the data concerns the 18 files with fewer label columns than tones. Which tones those columns belong to is chosen by agreement with the port entries. It matters only for the port-entry readings of ed5d. It is stated in ed5d's deviations, and the full-label subset gives the same outcome (cell 46), so it is reasonable. Two further choices are stated as deviations and are reasonable:
  - ed5f reads a mouse's pushes from its competitor's labels.
  - Both "whole competition" and "total time displaced" are read over the labelled −2 to 12 s window.
- **Misreading in the claims file (reported, not corrected).** The ed5d criterion says readings (a) and (b) "differ by a constant and give the same tests". Cell 46 shows they do not: from tone onset p = 0.062–0.30, from delivery at 2 s p = 0.42–0.80, with median latency 0 for both groups. The record passes this to a reader.

### 2. Sentences the outputs do not support

1. **The 26.4 s offset in chrimson2-2-2v3.** Finding 1, the clock notes of the neural claims, the Summary (cell 59) and the README all say "the neural tone response in the same files is 27.6, 26.4 and 1.8 s before the stored tones". For chrimson2-2-2v3 the raw voltage does not show this: 5/32 channels respond at the stored times against 4/32 at −26.4 s (cell 13). Only the peak of the ×1.5 spike scan supports it (0.162, cell 11). Finding 1 itself calls this file "unclear".
2. **"At the stored tone times, tone-locked firing of the units is at the background level in all 53 files"** (finding 1). This does not hold for BLA1-4-1v4. With spikes ×1.5 that file peaks at −0.2 s (0.135), and its fraction at offset 0 is 0.067 (cell 11). Cell 11 itself prints "files whose best offset is within 1 s of 0: 1 of 53".
3. **"which can be estimated from the tone response in 13 of 53 files only"** (the clock notes). The 13 is a count of peaks at or above 0.09 (cell 11), so it is an upper bound. It includes chrimson2-2-2v3, which the raw voltage does not confirm (cell 13). It also includes BLA1-4-3v4, whose peak at +106.4 s (0.103) equals its ×1.0 peak at −119.2 s and is likely noise.
4. **"In 11 of the 12 sessions with more than 30 tones … in the labelled ones the labels place the competitor in every extra trial"** (notes of ed8fgh, ed8ij, fig2e and ed9b; also the Summary, cell 59, "the labels place the competitor in them"). Cell 35 lists 12 files, not sessions; they come from about 7 sessions. The competitor fraction is printed for only 4 full-label files, which are 2 sessions: the chrimson1 2v4 pair and the BLA1 1v3 pair. The other labelled longer files are not shown. These are BLA1-2-2v4, the chrimson1 1v2 pair and the four BLA2 31-tone files.
5. **README: "Runtime about 7 minutes (2.5 of them reading the three videos), peak memory about 1 GB."** Cell 60 prints 6.1 min and 1.18 GB, and no output gives the time spent reading the videos.

Everything else in the "**Result:**" cells (41, 44, 47, 50, 53, 56), the Summary, the README and the notes matches the outputs. That includes the 9 of 16 KS readings and the 1 of 16 rank-sum readings in ed5d. It also includes ties = 2 of 40, the 13/9/11/9 counts and the 76.9%, 83.3% and 66.7% rates for ed5b. Finally it includes the 2.4–56.7% range, 4,129 units, 487/478 trials, and the 0/20 and 7/16 phototagging pieces.

**Round-1 reasons.** The `verifications` block gives my round-1 reasons faithfully and in my wording. The B-point caveats are attached to the claims they concern.

### 3. Round-1 points

| Point | Status |
|---|---|
| B1, the clock and the video_gap/LED route | **Resolved.** One file per cohort is listed in full (cell 7), with no sync, TTL or gap entry. The LED in three videos sits 0.08–0.87 s from the stored tones, while the neural response is offset (cell 15). That supports metadata_insufficient over too_large. |
| B2, the unsorted units | **Resolved.** It is now given in the notes. |
| B3, ed5b counts | **Resolved.** Each count is compared with its tolerance, and chrimson2-20191025-2v4 is added as a variant (cell 40). |
| B4, ed5d | **Resolved.** The dropped trials are split 29 dom and 40 sub, and the from-delivery reading is run (cell 46). |
| B5, label perspective | **Resolved.** 0 of 29 files agree better with the competitor's port entries (cell 19). The check cannot tell the two apart in BLA1-3-3v4 (0.510 against 0.484) or BLA2-3-3v4 (0.654 against 0.637), but ed5b, e, f and g are robust to it. |
| B6, ed7b | **Resolved.** The route was tried (cell 32), and the block stands on the identity failures. |
| B7, extra tones | **Addressed, but weakly.** See item 2.4. It does not bear on the data_missing blocks. |
| B8, the offset scan | **Not addressed.** It still uses a fixed ×1.5 factor and a ±120 s window. In the ephys files the tones run past the end of the raw recording (for example 1870 against 1487 s, and 2950 against 2060 s; cell 9). No finding states this. |
| B9, mouse numbers and delivery time | **Resolved.** These are now findings. |
| C items | **All run.** |

**What remains that bears on a conclusion:** only the ed5c label (blocked against partially_reproduced). Nothing else would change an outcome.

### 4. Critical findings

The record has one critical finding: **finding 1** (`finding-raw-voltage-clock`, cell 13). It gives no `versions` or `fixed_in`.

- **What cell 13 shows.** In BLA1-3-1v3, 19/32 channels respond at −27.6 s, against 0/32 at the stored times and 0/32 at −60 s. In BLA1-3-2v3, 14/32 respond at −1.8 s against 0/32 at the stored times. chrimson2-2-2v3 is unclear (5 against 4).
- **Supporting cells.** Cell 17 gives the 92% against 76% agreement with the port entries. Cell 15 gives the LED within 0.08–0.87 s of the stored tones. Cell 11 gives a mean fraction of 0.003 and 0.005 at offset 0.
- **Overstatements.** The finding has the two problems in items 2.1 and 2.2: "all 53 files" (BLA1-4-1v4) and "26.4 s" for chrimson2-2-2v3.
- **Rating.** `critical` is right. The neural signals and the events are on different clocks, with a per-file offset that is not evident from the values. The files' own documented alignment (the video start plus the LED) points the other way. Any tone-locked analysis that takes the files as given comes out wrong.
