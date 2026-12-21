I wrote `claims/schnabel-2018.yaml`. The quote checker passes: 24 claims, 24 quotes, 34 statistical values, 0 problems. Nothing is committed.

**Text read:** the version of record, from the Europe PMC open-access full text (PMC6290763). It has the main text, Methods and figure legends, plus the one-page Supplementary Information (the Figure S1 learning curves). There is no PDF of the main article under `paper/`, and none was needed. The paper links no code, and its Data Availability statement says the data are "available upon request".

**Claims:** 24. All 24 have quotes and none uses `inferred`; 16 carry statistics, 8 have expected values, and 23 have criteria. The one without a criterion is settled by its expected values.
- **Behaviour (7 claims):** stage 1 learning, stage 2, stage 3 transfer, stage 3 sessions to criterion, and generalization across size, position and phase. The archive's description of the dataset covers only the V1 recordings, so these claims are probably not testable on it. The opening comment says so.
- **V1 recordings (17 claims):** the Fig 2E example recording site, RF size and centring, figure and edge against ground in the early and late windows (MUA), d′, the hole response, latencies (52, 70 and 72 ms) and the edge-versus-figure latency, single units (Fig 4A–D), the laminar profiles (sustained response, figure-ground, edge-ground, hole) and the CSD (Fig 6A–D).

**Details the paper leaves open, with the readings named:**
- **MUA normalization:** the maximum of the background response over 0–500 ms or over 0–300 ms. No smoothing is applied, as a standard choice.
- **Channel signal-to-noise ratio (SNR):** the "visual response" is either the peak or the mean over 0–80 ms. The condition is the background, or all conditions pooled.
- **Trial rejection:** motion artefacts were judged by eye, so the trials the dataset keeps are used. The eye-movement z-score is computed over the whole session or within each trial.
- **Layer boundaries:** a contact on a boundary goes to the deeper or the shallower layer. Depth is aligned on the checkerboard CSD (Methods), with the ground-stimulus CSD (Results) as the variant.
- **CSD formula:** the equation is missing from the text. Readings are a second difference over contacts 200 µm apart (h = 0.2 mm), or over neighbouring contacts.
- **d′:** the pooled SD is either the root mean square of the two SDs or the trial-weighted pooled SD.
- **Penetration averages:** all channels passing SNR, or only channels within the 700 µm span assigned to layers.
- **Hole MUA paired t-test (t(21)):** the late window against the baseline, against the hole's own early window, or against the background.
- **Single-unit hole tests:** the same three readings.
- **Latency bootstrap:** resampling penetrations or trials.
- **Laminar hole ANOVA:** the window is 80–300 ms or 0–300 ms. Its F(1, 21) implies an epsilon of 1/3.
- **Laminar ANOVAs:** a penetration with no valid channel in a layer either keeps all its channels in that layer or is dropped.
- **Behaviour:**
  - the chance test is a one-sample t-test against 50% or a binomial test
  - whether the position post hoc tests are Bonferroni-corrected
  - which sessions make up the "first sessions"
  - the baseline for the original-phase comparison
  - how sessions to criterion are counted
- **Fig 2E example site:** the test for the early window is not named; pairwise t-tests across trials are the reading.
- **Thresholds chosen here, not by the paper:** the Fig 5A comparison measures, and a 50–100 ms window for "around 70 ms" in the CSD claim. Both are stated as my choices in the claims.

**Missing from the paper that a claim needed:**
- The fitted latency function is given only in ref. 12 (Self et al. 2013), and so is the cluster-based CSD test.
- The two equations (CSD and d′) are lost as images in the text.
- No Fig 1E accuracy values appear in the text, so the generalization claims rest on their tests alone.
- No test is reported for the absence of an early single-unit hole response, or for the Fig 5A laminar description.
