I've worked through all of the verifier's round-1 points. No outcome changed: the verifier agreed with all 23 in round 1, and they still stand at 8 reproduced, 4 partially reproduced, 4 not reproduced and 7 blocked. The entry was re-run with `python tools/entry.py all entries/ramachandran-2022`: 0 errors, notebook passes in 162 s, and the outputs match my development run. All conclusions, the summary, the record and the README now use the new numbers. Nothing is committed.

**Fixed or added in reply to the verifier**
- **Stimulus-time quality (its point 3):** I added a lock check (G1): the response after the recovered stimulus must exceed the response half a period later, and each side of the join must respond more at its own phase. G1 is now part of the main selection. It drops four sessions the earlier selection kept: BH243_100sham, BH272_75sham and BH301_100sham (ultrasound) and BH270_75sham (sham, replaced by another copy of that rat's sham). A new cell, `variant-selection`, shows every group claim under four selections: the main one, every session length, no lock check, and the stricter check the verifier suggested (G2). The new main selection keeps 38 ultrasound sessions of 59.
- **STTC windows (point 2):** they are now clipped to each session's blocks in `tfus.py`, so the every-length variant no longer reads into neighbouring blocks.
- **fig4a-correlation-vs-sham:** I added a test with one mean per session and a leave-one-session-out table. The 10 Hz difference from sham comes from a single session: leaving out BH256_10sham gives p 0.86. With every session length the claim would be reproduced under B1 (21 comparisons). I kept the main selection because the paper fixes 120-trial windows. The outcome stays not reproduced and is marked as resting on that assumption.
- **fig3c and fig4ce (point 6):** each session's series now ends at its first missing bin instead of dropping missing bins wherever they fall. I added per-session tables with post-block lengths. Leaving out post blocks shorter than 55 min puts fig4ce at 0.444, inside the partial band only; this is stated in its notes and deviations.
- **fig3a:** I added the lowest bin relative to the baseline SD (3.2 SDs above baseline with 10 ms bins) and the shape per session (28 of 60 sessions).
- **fig4fh:** both readings of "in those sessions" are now printed. I adopted the one where at least one session of each frequency qualifies, since the paper shows Figures 4F to 4H as characteristic sessions, and recorded it as an assumption. The stricter reading (every such session) fails at 50 Hz.
- **fig4b (point 5):** the notebook now lists the 9 sessions with only one 10-min baseline bin, which therefore yield no significant pairs under the 10-min readings.
- **Pooling (point 7):** one-mean-per-session tests are now shown for the firing and correlation group claims.
- **fig3b-sham-no-increase (point 9):** the notes now say that rule O1 marks about 1% of units by construction.
- **Unexplained segments:** eight files have 6 to 29 min of recording between the end of an ultrasound session's 60-min block and the start of the sham part. These are now printed, discussed under the blocked control claims, and added as a new minor finding at the end of the findings list.

The `verifications` block for round 1 is in the record, with the verifier's reasons and my responses for each claim. The checks pass.

**Not done, and why**
- **Latency (point 4):** a latency change after ultrasound is still absorbed into the recovered stimulus times. The verifier rated this as not affecting a conclusion, so I only stated it in the helper's docstring.
- **Questions file:** I added no question to `questions/ramachandran-2022.yaml`, because the verifier found no place where the claims file misreads the paper.
- **Severity review:** there are no round-2 entries for the `critical` finding yet; the verifier reviews those in round 2.
