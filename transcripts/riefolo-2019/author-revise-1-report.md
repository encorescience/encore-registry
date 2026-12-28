I've answered every point in the round-1 report, and one outcome changed. The entry runs clean, its checks give 0 errors, and round 1 is recorded for all 40 claims. Nothing is committed or pushed.

## Outcome changed
**`fig3a-ipx-light-no-effect`: blocked → not reproduced (assumed).**
- **What the search found:** the `Overview` sheet and `DataDescriptor.pdf` give no light times. A chart on the Fig. 3A sheet, plotting one cell of the first IPX recording, has unlabelled purple and blue blocks. They put 365 nm at about 5 to 10 min and 460 nm at about 10 to 15 min.
- **Why it is now tested:** the claims file says to use event times marked in the dataset. The criterion fails at those times, at shifts of half a minute, and at the published times.
- **What it does not show:** this is not evidence that light affects the response. The light starts while the IPX response is still fading, and the notebook and record say so.
- **For round 2 to judge:** reading the blocks as light is an assumption, based on the colours in the Fig. 3 legend.

The totals are now 6 reproduced, 1 not reproduced and 33 blocked.

## Corrected or added
- **Docking poses (B1):** the atom mapping is fixed, with a round-trip check, package versions and best poses printed. The statement that trans agrees with the paper is withdrawn.
- **Docking controls (B4):**
  - Iperoxo docks back to within 1.1 Å in the crystal structure, but lies more than 6 Å off in both opened models.
  - I also found that the receptor's hydrogens were placed differently on each run. They are now fixed, and two full runs gave identical results.
- **365 nm reduction (B3):** the notes and conclusion now report that the mean rises at 30 pM, and that the signal recovers before the 460 nm light.
- **First IPX recording (B6):** at least 7 of its 70 cells had already received PAI and light, which is now stated.
- **Fig. 3B (B7):** the sheet's MEAN and SEM columns match its 8 cells. The gap to the published panel is given by eye.
- **Time-course types (B8):** `classify` now compares with the baseline and requires a sharp rise for a step. All three types appear under all 36 threshold sets.

## Not done
- **More receptor models or seeds (B4, B5):** the paper gives no basis for choosing rotamers, so both docking claims stay blocked.
- **M2 amplitude over IPX:** not added, because without M1 data it cannot test the claim.
- **Reader questions:** none added, since the verifier found no misreading of the paper.
