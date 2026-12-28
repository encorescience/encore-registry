## Round 3: the two proposed changes of outcome

I counted the claims from the attempt record (`takasaki-2020-01.yaml`), not from a summary or report. It has 23 outcomes, and two of them carry a `proposed` change: depth-limit-equals-balance-depth and mouse-variability-deep. I reviewed only those two. I agree with one and disagree with the other.

| Claim id | Proposed outcome | Agree? | My outcome if different | Reason |
|---|---|---|---|---|
| depth-limit-equals-balance-depth | reproduced (now blocked) | **No** | blocked (data_missing) | See point 1. The numbers in cell 61 are computed correctly from the data. But all 80 combinations that "hold for every direction depth" use a ROI-match depth of 450 µm. That is the match value bouncing back up after it has already fallen well below the 80% threshold at 400 µm. Read as "the deepest depth before the match falls below 80%", the match depth is 350 µm under every reading, and the result then depends on the direction match, which cannot be computed. |
| mouse-variability-deep | not_reproduced (now blocked) | **Yes** | — | See point 2. Cell 64: under the only reading where a range across experiments is defined (reading i), the ECR half fails under every reading. The claim needs both measures, so no direction-match result can rescue it. |

**1. depth-limit-equals-balance-depth (cells 29, 58, 61, 55)**

- **The numbers check out.** Cell 29 gives the per-depth means of the centroid match on all ROIs:
  - 82.3, 89.6, 80.2 and 79.9% at 220 to 350 µm. Their mean is 83.0%, so the 80% threshold is 66.4%.
  - 48.6% at 400 µm, 68.0% at 450 µm, then 49.6% and below.
  - On classified ROIs the threshold is 68.1%, with 47.6% at 400 µm and 69.9% at 450 µm.
  - The correlation depths in cell 61 (450 µm for mean over all ROIs, 400 µm for median over all ROIs) match cell 32.
  - The balance depths of 404.6 to 419.8 µm match cell 55.
  - The 768 combinations and the test of every possible direction depth are coded correctly.
- **The problem is the reading of the criterion.** `deepest_ok` takes the deepest plane at or above 80% anywhere in the profile. The criterion says "the deepest depth at which the mean of experiments is *still* at least 80%". "Still" means the measure has not yet fallen below the threshold.
- **The match has already fallen at 400 µm.** By 400 µm it is at about 58% of its 220 to 350 µm mean. The attempt itself says so: cell 58 and the measures-deteriorate-400-550 notes give 400 µm as the first deteriorated depth of the ROI match under all four readings.
- **Under the contiguous reading nothing is decided.** The match depth is 350 µm under every match reading. If the direction depth is 350 µm or shallower, the median of the three depths is 350 µm, outside 360 to 495 µm, so the claim fails. If the direction depth is 400 µm or deeper, the median can be 400 to 450 µm, so the claim can hold. No combination is decided either way.
- **The pass is also fragile.** It rests on 450 µm values only 1.6 and 1.8 points above the threshold.
- **Correction to my own earlier report.** My round-2 report recommended reproduced. That recommendation missed this non-contiguous reading, and I withdraw it. (In round 1 the ROI match gave 350 µm.) The claim should stay blocked. The notes should name the reading of "still" and say that the outcome turns on it.

**2. mouse-variability-deep (cells 51, 64, 65)**

- **The numbers check out.** For own registration, partial subregions dropped and dark level lo:
  - The range across experiments at 350 µm is 0.630 − 0.562 = 0.068.
  - The ranges at 500, 550, 600 and 650 µm are 0.069, 0.075, 0.110 and 0.103 (650 µm has two experiments). Their mean is 0.089.
  - The ratio is 1.31, matching cell 64.
  - Over the dark-subtracted readings the ratio runs from 0.816 to 1.447. It is 0.41 to 0.62 on the stored values without dark subtraction. Every reading is short of 2.
- **Reading (ii) is rightly set aside.** It counts single-experiment depths as range 0, which makes the shallow variability small by construction. It is now shown only for comparison and does not decide the outcome.
- **A second defined reading also fails.** I averaged each experiment's ECR over its own planes, then took the range across experiments. From cell 51 (own, drop, lo) the range is 0.219 at 200 to 350 µm and 0.114 at 500 to 650 µm, a ratio of about 0.52. So the fail does not depend on how the shallow range is formed.
- **The criterion is applied as written.** It requires both measures, so the claim is not reproduced whatever the direction match gives.
- **Disclosed caveats.** Experiments stand in for mice (claims file, header item 8). Dark levels are assumed for 20 of the 23 pairs. The fail holds under both dark levels, lo and hi.
