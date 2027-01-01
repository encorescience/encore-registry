The round-2 revision is finished. No outcome changed and none is proposed, so a third verification round isn't needed. The verifier agreed with all 34 outcomes: 11 reproduced, 8 partially reproduced, 2 not reproduced and 13 blocked.

The final clean run passed in 30 minutes, and `entry.py check` gives 0 errors. Every number from the version the verifier reviewed is unchanged. Nothing is committed.

**Findings about the data**
- **Finding 2 (wrong light onsets, critical):** it now covers three scans, not four, and mentions their undescribed code `o100`. The verifier rated those three critical but did not accept the fourth. The round records that as a disagreement, with the reply.
- **Finding 20 (new, major):** the fourth scan, sub-620 session 2 run 1, is filed as CBV but looks like a BOLD scan. Its mean image matches the session's next CBV scan far less well than in any other session (0.60, next lowest 0.93). That would also explain its inverted response. This is an inference from the images, and no verifier has reviewed it.
- **Finding 1 (duplicate BOLD scan):** the verifier agreed it is critical. A new check of all scans' motion parameters finds only that pair.

**Outputs added**
- **M8b, the alternative ChR2 group:** results are shown with and without that scan. With it, the group's DRN response goes from +0.010 to -0.003 %. No outcome rests on this group alone. The scan was first left out because of its response, which was not a valid reason; the notebook now says so.
- **Registration:** the old and new fits are compared. The old one stretched many scans front to back, four of them badly.

**Text corrected**
- **Mouse count:** the paper's 10 ChR2 sessions come from 6 mice, not 5.
- **`figs14-normalised-no-difference`:** it now says that two other DRN masks give a measurable control divisor, and that they disagree.
- **Fluoxetine claims:** they now say that much of the contrast is the controls' response fading. The README notes that the voxel-wise result depends on the seed.
- **Other sentences:** the rest of the verifier's list of unsupported sentences was fixed, or the missing output was added.

**Not done, and why**
- **`assumed` flag on `figs14-normalised-no-difference`:** the record's schema doesn't allow it on a blocked claim. The assumption is in its deviations and notes instead.
- **Questions file:** unchanged, as the verifier found no new misreading of the paper.
