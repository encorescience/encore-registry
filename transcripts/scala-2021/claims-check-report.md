I checked `claims/scala-2021.yaml` against the paper and against the paper's code (`berenslab/mini-atlas` at commit 3bf98a5, cloned to a temp directory). The file is ready for an attempt, and the new check entry says `ready: true`. Nothing is committed.

**Checker result**
- Before my changes: `46 claims, 44 quotes, 0 statistical values, 0 problems`
- After: `48 claims, 46 quotes, 0 statistical values, 0 problems`

The code details the criteria cite match the code: the example cell, feature lists, log transforms, selections, k, seeds, lambdas, Leiden resolution, k-means settings, and the printed outputs.

**Changes, by claim**
- **soma-depth-count:** the statement now includes the 2 neurons whose slices were lost. The Methods give them, and the 1,284 count depends on them.
- **ed4-example-cell:** the legend gives the sag area in mV·ms, but the code's table labels the same number mV*s. The criterion now says this and compares the number only.
- **fig4b-sst-rebound:** the criterion wrongly treated Extended Data Fig. 6i as something other than the room-temperature analysis. Panel i is room temperature and panel j is 34 °C. I also marked p < 0.05 as a conventional threshold, not the paper's.
- **hold-time-yield:** the stated reason for the 0.05 tolerance called it about one standard error. It is about two (1/√1300 ≈ 0.028). I fixed the reason and left the tolerance as it was.
- **fig4c-distance-correlation:** the criterion now says the 50 t-types and 200 pairs show which reading was used but do not decide the outcome. The code prints 50 t-types.
- **ed7-within-families:** the rule that drops families with fewer than three t-types is now marked as the reader's own.
- **ed2-smartseq-similarity:** the median and majority summaries are now marked as the reader's own. The paper only shows scatter plots.
- **fig5c-vip-mybpc1-rebound:** the criterion now says the per-feature variance part of the statement is not tested. The paper shows it only in dot plots, with no measure.
- **Added ed5-rrr-morphology and l5-pvalb-martinotti-morphotypes:** these are two Results findings that had no claim. Both are morphology-only, so they are marked `data: elsewhere` and not tested.

**Still open (recorded in the check entry)**
- The abstract's finding that t-types within a family are not well separated has no claim of its own. The paper gives no measure for it beyond what Figs. 4 and 5 show, and existing claims already test those.
- Two questions in `questions/scala-2021/000008.yaml` are still unanswered and need a reader's answer run:
  - **fig5d-sst-pvalb-calb2-firing:** whether reading (b) should use the exact p-value.
  - **fig1a-ttype-coverage:** whether the one-missing-cell allowance also covers the t-type count of 77.
- Several overlay-based criteria rest on readings the paper does not fix. Each one already names its readings as the reader's.
