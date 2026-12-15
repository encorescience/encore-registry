I've finished steps 1 to 5 and built the handover (step 6). `entry.py check` reports 0 errors, and the final `entry.py all` passed in 37 minutes. The entry is `entries/takasaki-2020/` (notebook, `pvc13.py`, README, lock file) and the record is `attempts/takasaki-2020-01.yaml`. Nothing is committed.

**1. Outcomes**

| Claim | Outcome |
|---|---|
| dataset-size | reproduced (1225 three-photon ROIs that Suite2p classifies as cells, against 1145; all ROIs give 2617) |
| fig3c-superficial-motion | reproduced (SD at most 1.69 to 2.03 µm) |
| fig3d-superficial-roi-count | **not reproduced** (85 to 311 ROIs per movie; even counting only classified cells, the 250 µm two-photon movie has 170) |
| fig3e-superficial-roi-match | reproduced (centroid rule, 80.2 to 89.6%; the overlap rule gives 59.5 to 66%) |
| fig3f-superficial-correlation | reproduced only for matched ROIs with the median (0.75 to 0.87); over all ROIs the 300 µm plane is about 0.6 |
| fig3-three-photon-stable | partially reproduced (contrast and motion hold under some readings; the ROI count at 600 µm falls to 0.46 of its superficial mean) |
| fig3b-two-photon-contrast-decline | reproduced on the motion-corrected projection only |
| fig3c-two-photon-motion-deep | reproduced, assumed (two-photon SD at 650 µm is 26.7 to 27.3 µm with the 0.68 µm pixel; 21.9 or 31.2 µm with the description's pixel) |
| fig3d-few-rois-deep | reproduced |
| fig3ef-match-correlation-decline | reproduced (onsets at 400 and 450 µm; only 3 of 48 reading pairs meet it) |
| fig4a-in-focus-decline | reproduced (Spearman rho −0.92, p = 3.7e-10) |
| fig4a-balance-depth | reproduced, assumed (crossing at 477 to 489 µm; 498 to 503 µm if the two images are aligned first) |
| fig1a, three-photon-cubic, fig1b | blocked, data_missing |
| fig3h, fig3g, fig3j | blocked, data_missing (no stimulus record) |
| depth-limit-equals-balance-depth, measures-deteriorate-400-550, mouse-variability-deep | blocked, data_missing (they depend on fig3j) |
| fig4a-model-prediction, fig4a-three-photon-no-background | blocked, other (the model's equations are missing from the text; these claims use no recordings) |

Totals: 10 reproduced (2 resting on an assumption), 1 partially reproduced, 1 not reproduced, 11 blocked.

**2. The dataset, assumptions and questions**
- **Contents:** 23 paired two-photon and three-photon TIFF movies from three experiments, inside three tar.gz archives (16 GB, streamed). Planes run from 220 to 650 µm; expt180831 has no 650 µm plane. expt181003 is 480 × 240 pixels.
- **Checks that passed:** each pair has equal frame counts, and every pair's traces correlate best at lag 0, so the two movies share a clock. No movie duplicates another.
- **Findings:**
  - There is no stimulus record (major), which blocks six claims.
  - There are no dark frames (minor).
  - There is no frame rate, pixel size or mouse identity. The movie lengths are consistent with the description's 3.6 Hz, not the paper's 8 Hz.
  - Image sizes and depths differ from the paper's text (minor).
- **Version:** CRCNS does not version datasets, so it is recorded as `unversioned`, with the MD5 sums of the files read.
- **Assumptions:**
  - **Search window:** Suite2p 1.1.0 computes the motion-correction search window from the shorter image side. I set maxregshift to 0.4 to restore the paper's window of about 70 µm (102 pixels). The deep two-photon shifts reach that window's edge.
  - **Contrast ratio images:** each movie's own motion-corrected mean image is used for the contrast ratio.
  - **Moving masks:** the three-photon masks are moved by the offset between the two registered mean images.
- **Questions for the paper's authors** (one `methods_unavailable` finding):
  - Which Suite2p version and search window did you use?
  - Was contrast computed on the raw or the motion-corrected projection?
  - Were the two images aligned before computing the contrast ratio?
  - What rule counted an ROI as matched, and were the Figure 3F correlations over matched ROIs only?
- No questions to a reader.

**3. Where the protocol was unclear**
1. Suite2p needs its input and its registered movie as files on disk. I wrote each to a temporary directory, deleted it after, and said so in the notebook.
2. It does not say how to handle a criterion's method detail (here the Suite2p version) that changes how the paper's own stated parameter behaves. I kept the paper's stated purpose (≤ about 70 µm) and recorded it as an assumption.
3. "A claim that depends on a blocked claim is blocked" also blocks claims whose other parts could be tested (depth-limit, measures-deteriorate). I blocked them and gave the computed parts in their notes.
4. Claims that use only the paper's model and no recordings fit none of the block reasons. I used `other`.
5. Several criteria are conjunctions over many readings (fig3-three-photon-stable has 48 combinations). Where two of three parts held, I recorded `partially_reproduced`.

**4. Runtime and failures**
- The notebook takes about 37 minutes; peak memory was 7.2 GB.
- Two earlier full runs failed: an ROI mask moved off the image, and a deep two-photon movie in which Suite2p found no ROIs. I fixed both in the helper and the run then passed. Results were identical across the last two runs.
- The two model claims were not attempted for lack of the equations and time.
