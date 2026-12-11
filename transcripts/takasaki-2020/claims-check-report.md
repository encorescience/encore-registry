The checked file is fit for an attempt (`ready: true`), with the open points listed below. The edits and the new `checks` entry are in `claims/takasaki-2020.yaml`; nothing is committed.

**Checker:** before my edits it reported `22 claims, 22 quotes, 0 statistical values, 0 problems`; after them, `claims/takasaki-2020.yaml: 23 claims, 23 quotes, 0 statistical values, 0 problems`. The paper reports no tests, so no statistics are recorded, which is correct.

**Changes, by claim**
- **All claims citing Results paragraphs 4 to 8:** the numbers were one too high for the supplied text, where the "To compare..." passage belongs to paragraph 2. They are now 3 to 7.
- **depth-limit-equals-balance-depth:** the source said Discussion paragraph 4; the sentence is in paragraph 5 ("In summary"). In the statement, "less similar below 400 um" now reads "more than 400 um below the surface".
- **fig3c-superficial-motion, fig3d-superficial-roi-count, fig3e-superficial-roi-match, fig3f-superficial-correlation, fig3c-two-photon-motion-deep:** "below 350/400 um" could mean deeper or shallower, so it now says "shallower than".
- **fig3c-superficial-motion:** two pairs of readings were added.
  - The Methods' "mean of x- and y-corrections" could be a per-frame mean, then its SD, or the mean of the x and y SDs.
  - The test can be per depth (the mean of experiments, as Figure 3C plots it) or per movie. The old criterion required it for every movie.
- **fig3c-two-photon-motion-deep:** the bound for depths shallower than 400 um now covers both two-photon and three-photon. The criterion now says the "increased with depth" part has no test in the paper.
- **fig3f-superficial-correlation:** added readings for which ROIs are correlated (all three-photon ROIs, or only the matched ones) and fixed the citation for r = 1.
- **fig3g / fig3h:** the Methods citation now covers Image analysis paragraphs 3 to 5.
- **fig3ef-match-correlation-decline:** the old rule contradicted itself. It now passes when the first depth that falls more than 10% below the 200 to 350 um mean lies between 360 and 450 um.
- **fig1b-two-photon-contrast-loss:** it had no rule in case the Figure 1B images are in the data. I added one and marked it as fixed by the file, since the paper gives none.
- **New claim, measures-deteriorate-400-550:** this covers the Discussion's finding that the measures held to about 400 um and got worse between 400 and 550 um, which had no claim.

**Still open**
- The paragraph numbers depend on the text's paragraph breaks, and no PDF was supplied to confirm them.
- The model equations are missing from the text, and the refractive index is not given. This affects fig4a-model-prediction and fig4a-three-photon-no-background.
- The paper's manual ROI editing and matching cannot be repeated.
- The method leaves several details open, each named in the file as readings:
  - the baseline (F0) for dF/F
  - the time window for the peak response
  - how the 22.5-pixel contrast blocks are formed
  - the pixel size
- Several claims use thresholds the file sets because the paper gives none, and each says so.
