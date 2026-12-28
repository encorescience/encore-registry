I've revised the attempt for all nine points in the round-1 report. Both notebooks pass `python tools/entry.py all entries/aimon-2019` and the check reports 0 errors. One part fell short: the GCaMP6 half of photobleaching timed out at the 60-minute limit, so that claim stays blocked. Nothing is committed.

## Changes in the outcomes
Of the 27 claims, 4 are now reproduced and 23 are blocked.

- **fig5-v-precedes-lag**: was not reproduced, now **reproduced, resting on assumptions**. The paper's code repository has saved checkpoint copies of its turning notebooks, and they colour the components of three more flies (GSB1, GSB4, GSB7). That gives two GCaMP6f pairs. In both the V component leads, by 100 ms and 51 ms, a mean of 75.5 ms against 57 to 79. Only 2 of the paper's 6 pairs could be found. Over all six coloured pairs, including the GCaMP6m and GCaMP6s flies, the mean is 93.5 ms, which is outside the range.
- **fig5-turning-components-r**: kept reproduced (assumed). The verifier would give partially reproduced; its disagreement is recorded. The shape split now covers four flies: claw-like 0.633 (9 components) and inverted V 0.649 (5). Reading (b) gives 0.622 and 0.649, reading (a) 0.622 and 0.610, all inside. The notebook shows that each code selection is what the deposited data give. The shapes are still taken from the code's colours, not judged from the maps.
- **fig6b-ppl1-match**: still blocked, with the reason changed to data missing. The TH-Gal4 flies have no components and no template alignment folder.
- **methods-photobleaching**: still blocked as too large.
  - I added a streaming reader and a second notebook, `photobleaching.ipynb`.
  - A run of all 26 flies (about 230 GB) timed out at 60 minutes. Two earlier test runs took 20 and 49 minutes, so the archive's speed varies too much to rely on.
  - The ArcLight half (about 32 GB), which the verifier asked for, is now measured. With 1 s means from the start it gives 11.7%, inside 20 ± 13. Single frames give -2.7%, because two flies have a dim first frame. Starting at 5 s gives 6.2% and 5.7%.
  - AOL1a begins with the excitation light off, so it is left out of the reading from the first frame.
- **s28-fast-activity**: kept as metadata insufficient, and the disagreement is recorded. The criterion already replaces the hand step with an automatic filter, and that filter needs the region masks that are not deposited.

## Added or corrected
- **Archive files never opened**: the GOL8 template archive holds only the background volume and its landmark points, like the other flies. The TDGSB2 `AvROI.mat` file holds one series per component (10134 × 220) and no region labels. Neither fills the gap in the alignment.
- **walk-global-r2**:
  - I removed the all-voxel R², since it was not an independent check, and print the fraction of brain voxels per fly instead (1.0 in GSB7).
  - With each fly's R² taken at its best time shift, the mean is 0.434, still inside.
  - The conclusion names the +0.6 s and +2.3 s offsets.
- **fig2a variant**: it now runs four walk thresholds; walk minus rest is positive in 4 of 5 flies at each.
- **Sample rate**: I cite the paper's Methods passage and the preprocessing script `Interpolate2vid.m`. The fluorescence was interpolated onto the behaviour video's time stamps, which explains the frame counts. GSB7 was not interpolated and is taken at 98 Hz.
- **Question for a reader**: `questions/aimon-2019.yaml` asks whether the lag criterion should be limited to GCaMP6f flies, as the paper's sentence is.
- **Attempt record**:
  - Round-1 results are under `verifications`, with the verifier's reasons and my responses.
  - The notes, deviations and the sample-rate and shape findings are updated.
  - Three new findings are at the end: checkpoint notebooks named after a different fly than the one they load, AOL1a's dark start, and the undescribed AvROI file.
  - README, `entry.yaml` (which lists the new notebook), the helper's docstring and the notebook summaries match the new outcomes.

## Not done
- **GCaMP6 photobleaching, including the 20x subset (about 71 GB)**: not run, as there was no safe time left after the timeout.
- **Visual check for fig4**: not attempted. The criterion counts activity-related components sorted by region, and neither the regions nor those labels are deposited.
- **Shapes judged from the maps**: I could not tell the shapes apart at this resolution, so all shape labels still rest on the code's colours.
