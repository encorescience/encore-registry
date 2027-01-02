The round-2 revision is finished. `python tools/entry.py all entries/hemmerling-2023` passes with 0 errors, and nothing is committed or pushed. The run took 57.8 minutes against the 60-minute limit, so a slower machine could fail it. The README says 45 to 57 minutes.

**Outcomes**
- None changed, and none is under `proposed`: 12 reproduced, 12 partially, 4 not, 1 blocked. The verifier agreed with all 29.
- `tsnr-drop-c8`, `c8-increase-mvc` and `direct-contrasts-peak-c7` are now marked as resting on an assumption. All six outcomes that depend on slice height label it as one.

**Slice height (the verifier's main point)**
- The plot was off, not the fit. Its disc lines had a fixed slant. Drawn at right angles to the cord they meet the discs, with median offsets of 0 to 0.5 mm. Only sub-01 has discs more than 2 mm off.
- The paper's slices probably lay 4 to 5 mm higher. Its curves in Figures S3 and S4, now read from the supplement, match best when ours move up by about 5 mm.
- At 4 mm higher, four partial results would be reproduced: sample size, C7 share, direct contrasts and C8. The text now says these may understate the agreement.
- I kept the height because the discs support it, and moving it to match the paper would be tuning.

**Corrected**
- All nine sentences the verifier listed are fixed in the notebook, README and record.
- The values that were claimed but not printed are now printed. The exception is the Dice overlaps at other slice heights, where I narrowed the sentence to what was computed.
- The 15 s, scaled and 2D cells for tSNR are blank.

**Added**
- New plots cover the discs, the paper's curves, the cut-off image, the right-hand MVC decrease and the AIH voxels. I looked at every plot I added or changed.
- Both `critical` ratings stay, with the missing version checks done.

**New weak point:** the gray matter fits best one voxel further back. With that shift, `active-voxels-gray-and-white` would be only partially reproduced. I kept the outcome because the in-slice alignment follows the cord masks, as in the paper, and the notes say so.

**Not done**
- Blocks of 15 s were not run for sample size, AIH or tSNR; the text says so.
- There is no questions file, because the verifier found no misreading that changes an outcome.

`entries/hemmerling-2023/paper_figures.py` is a new file, so the workflow's commit must include it.
