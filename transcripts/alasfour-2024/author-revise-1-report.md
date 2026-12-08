The revision is done. The entry ran from a clean environment (`python tools/entry.py all entries/alasfour-2024`: pass, 21 min, 0 check errors), and its outputs match my development run number for number. Nothing is committed.

**Outcomes that changed** (the verifier had agreed with all 31 round-1 outcomes):
- **fig4-missing-rois:** partially reproduced → reproduced, resting on the ROI reading. With the new channel set, under ROI reading O5 a-i, only participants 02 and 04 lack an ROI.
- **fig5-parietal-temporal-no-gamma:** partially reproduced → reproduced, resting on the readings. The full criterion holds in 2 of 256 judged readings.
- **all-rois-but-inferior-parietal:** reproduced → partially reproduced. The full criterion holds in no judged reading; six of the seven ROIs hold in 6. The verifier's 2 readings used the old channel set, now a variant.
- The other 28 outcomes are unchanged. All three changes come from the new channel set (problem 1).

**Fixes and additions, by the report's points:**
- **Problem 1 (channel set):** the analysed electrodes are now those good on the participant's day with the fewest good electrodes. That count matches Table 1 for 4 of 5 participants. The round-1 set (good on every day) is shown as a variant in every section.
- **Problem 2 (ROI reading):** the main reading now uses the claims file's O5 (a)(ii). Outcomes are judged only on the claims file's readings (64 pipelines, 256 readings). My own reading (c) is a variant that doesn't decide outcomes. Every section now prints which O5 readings meet the criterion, including the six the verifier named.
- **Problem 3 (disjoint readings):** a new section shows no single reading reproduces the Figure 2 claims together (at most 3 of 5) or the Figure 5 claims (at most 4 of 7). The main reading holds 4 of these 12. The notes and summary say so.
- **Problems 4, 5 and 7:**
  - O5 (a) now requires a nonzero weight, tested on a synthetic input.
  - The type III ANOVA now uses sum-to-zero coding.
  - O13 (a) is also run against the participant's chance level; it fails there too.
- **Clock check:** added per-day accuracy for every participant. Only participant 04's day 3 decodes below chance (0.478 against 0.551). I also reran the main pipeline without that day; the same claims hold under the main reading.
- **Table 1:** added minutes per day, the best subset of days (at most 2 of 3 values within 10%) and minutes per blocklist label.
- **Record:** updated notes, measured values, deviations and `assumed: true` on outcomes that rest on the main reading. Updated the findings, the summary and the README. Added the round-1 `verifications` block, with the verifier's reasons and my responses.

**Not done, and why:**
- **Problem 6 (ranking leak in O15 b):** kept, because the claims file names that reading. The notes now say it inflates the Figure 7 curves.
- **Shifted offset for 04's day 3:** not tried. Any other offset would mean streaming the file again, and nothing in the data suggests one. The offset used, ending the ECoG at 24 h, is the same rule that makes 01's day 7 decode normally.
- **Signal-level features:** not re-derived beyond the existing one-channel envelope check.
- **Questions file:** no question added; the verifier reported no place where the claims file misreads the paper.

About 50 minutes went to a hung development run: the extraction's worker processes re-ran my unguarded script. It didn't touch the entry, and the work was finished by 07:04.
