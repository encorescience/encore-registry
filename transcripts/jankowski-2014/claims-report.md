I wrote `claims/jankowski-2014.yaml`, and the checker finds 0 problems. I didn't commit it or open any of the dataset's files.

**Text read**
- I read the version of record in full (PMC4115655), including the Methods. No PDF was supplied, so I read Figures 1 to 3 from the images on the eLife site, along with the decision letter and author response.
- The paper mentions "online material" and "supplementary figures", but the published XML lists no supplement apart from the dataset. The calculations it sends there are in the Methods, so I treated nothing as missing.
- The paper links no code. It defines its theta skipping index by citing equation 4 of Brandon et al. 2013, so I read that equation in [their paper](https://www.bu.edu/hasselmo/BrandonBogaardSchultheissHasselmo2013.pdf).

**Claims: 22**

| Field | Claims |
|---|---|
| Quotes | 20 (the other 2 are marked `inferred`, as their peak rates are printed only in Figures 1A and 2) |
| Expected values | 10 |
| Criteria | 21 (`units-recorded` rests on its numbers alone) |
| Statistics | 0, because the paper names its paired t-tests but prints no p-values, test statistics or intervals |

**Details the paper leaves open, with the readings named**
- **What counts as a head direction (HD) cell:** the authors' labels, or a peak rate more than twice the prediction from the rat's position. The twofold bound is my reading of Figure 1A.
- **Tuning curves:** with or without smoothing. The mean direction comes from the tuning curve or from the directions at the spikes.
- **Light/dark and arena shape tests:**
  - Bonferroni correction over five measures, or over five measures times all condition pairs.
  - Angles as raw degrees, or as the shortest way round the circle.
  - Which circle session is compared with the square one.
- **Clockwise/counter-clockwise separation ("about 50%"):** no bound is given for when it is present. I used at least one 5° bin. The offset is between peak bins or mean directions, and angular velocity is raw or smoothed.
- **Stability across days:** the paired t-test, or every cell within 22.5° of its first day. "14 or more days" means days recorded or total span.
- **First-minute firing:** a higher rate near the preferred direction, or the mean spike direction within 22.5° of it.
- **No spatial modulation:** no bound is given, and the paper's place-field rule can't decide alone. The largest field must cover more than half the visited pixels, in the whole map or in the preferred-direction map. This claim may end as `methods_underspecified`.
- **Theta skipping:**
  - Cells are chosen by label, by a positive index, or by Brandon's thresholds.
  - The peaks are read at the fitted period or at the first two side peaks.
  - The average is over 19 or 12 cells, from the first session or all sessions pooled.

**Missing or inconsistent in the paper**
- It gives no significance level (I used 0.05), rate-map pixel size (about 2 cm, measured from the figure), fitting routine, or definitions for the other cell classes.
- The cell class counts add to 482, not 483, and 13 of 483 is 2.7%, not the printed 2.2%.
- Two pairs of panels show the same map peak but different directional peaks (102.1 and 88.8 Hz; 22.7 and 25.7 Hz).
- The prevalence claims need all 483 nucleus reuniens units. The claim that theta skipping cells occur only there also needs the units recorded outside it.
