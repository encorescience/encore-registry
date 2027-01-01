The round-1 revision of `cera-2014-01` is finished, and one outcome changed. The entry passes its check and a clean run (50 minutes), and all 15 recorded outcomes match the executed notebook. Nothing is committed.

## Outcome that changed
**`no-drug-effect-other-seeds`: reproduced → not reproduced.** One voxel now passes the paper's threshold for the left posterior insula: a decrease in the right precuneus, t = -6.92, q = 0.016. The criterion allows none. This is fragile: voxels there pass in only 6 of 10 settings, and the notebook and record say so.

The other 14 outcomes stand. `pirh-table1-only-regions` is no longer marked as resting on an assumption.

## Slice order (problems 1 and 2)
- **The flaw was real.** Odd-to-even and even-to-odd slice pairs are now measured separately, with a control that recovers known lags. Interleaved reading is ruled out.
- **The main setting is now no time shift,** in place of descending order. It fits the measured lags best, with descending close behind, so it stays an assumption. I chose it before computing any group map with it, but after seeing the round-1 maps.
- **All claims were rerun** with descending, ascending and both interleaved orders.
- **Head motion is now estimated separately for each order.** With that, the ascending-order voxel that had "reproduced" the main drug effect no longer passes. No right posterior insula voxel passes in any setting.

## Added or corrected
- **Tissue signals:** the two changes that were combined in one setting are now also run separately.
- **Coverage:** region sizes before and after the coverage cut are printed, and every claim is also run on a wider mask.
- **Table coordinates:** the nearest voxel above threshold and its distance are given for Table 1.
- **Registration:** there are overlays for all 52 sessions, with the signal under each seed.
- **Conclusions:** they now state what each outcome depends on, and that the within-group failures are about the threshold, not absent connections.

## Not done, and why
- **Table 2 distances** cover only clusters in regions the claims name.
- **The true slice order** can't be settled from the files. Whether the images were corrected before deposit is now a question for the paper's authors.
- **When descending order was originally chosen** can't be shown by any output.
- **No reader questions were added,** because the verifier found no misreading of the paper.

**For round 2:** results that rest on a single voxel can shift with tiny preprocessing differences, and possibly between computers. Repeat runs on this machine were identical.
