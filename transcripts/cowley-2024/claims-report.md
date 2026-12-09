I wrote `claims/cowley-2024.yaml` with 36 claims, and the quote checker passes: 36 quotes, 12 statistical values, 0 problems. Nothing is committed.

**Text read.** I read the version of record from Europe PMC (PMC11136655): main text, Methods, the legends of Figures 1 to 5 and Extended Data Figures 1 to 12, and the data and code statements. The only supplement is the Supplementary Tables PDF, which lists the genetic lines. There is no PDF of the article, so I could not see the figure images, and no number in the file is read from a figure. The reference list is also missing from the text.

**Code read.** I read github.com/murthylab/one2one-mapping at commit 211e498. It holds the saved weights for 10 runs each of the three training methods: knockout (the paper's 1-to-1 network), dropout, and no knockout. It also has the network class, the code that rebuilds the male's view from tracking, the three simple stimuli, scripts for inactivating model units, and the simulations of Extended Data Figure 2. It has no training script, no data split, and no code for the behaviour statistics, the imaging analysis, the cumulative inactivation or the connectome analysis.

**Claims.**
- All 36 have a quote, 11 have statistics, 36 have a criterion and 12 have expected values.
- Data: 10 use the dataset alone and 14 use it with the released weights (`with_inputs`).
- 12 use other data (`elsewhere`):
  - 10 use only the released model or the simulation code, on the paper's synthetic stimuli.
  - 1 uses the FlyWire connectome, release 630.
  - 1 uses the blind and wild-type male data of the paper's refs. 9 and 52.

**Details the paper leaves open, and the readings named:**
- **Permutation test statistic:** difference of means, or difference of medians.
- **Held-out frames:** the train/test split is not published, so most frames are training frames for the released weights. Readings: (a) the released weights on 3-s windows drawn as the Methods describe; (b) networks retrained on a new split.
- **Courtship-frame angle:** mean of absolute angles, or absolute value of the mean signed angle.
- **Sine proportion:** sine frames over frames with any song, or over sine plus pulse frames.
- **"In front of the male":** within 45° of his heading, or female position between -0.25 and 0.25.
- **Reliability test (d′):** with an odd number of repeats, drop one or allow unequal halves.
- **Filter fit for the model-versus-neuron comparison:** on z-scored traces or on raw ΔF/F₀.
- **Ridge penalty for the linear mapping:** inner cross-validation or a fixed penalty. Whether the smoothing filter is applied first is also open.
- **Consistency across runs (Extended Data Figures 5 and 6):** inactivation to 0 or to the unit's mean, and whether the test is per unit or averaged over units.
- **The 28 connectome types:** the legend names LC33a-c and the Methods list LC31a-c; both are named as readings.
- **Pslow example in Figure 4e:** the readings differ on whether adding a third unit must push the change past 0.30 or just make it larger.
- **"Network run 1":** taken to be `KO_model0`, because the code's figure scripts load it.
- **Thresholds the paper never quantifies:** "encodes", "responds", "similar value" and "almost no" are judged with the paper's own R² cut of 0.30 from Figure 5a. Where that does not apply, I set a threshold and the criterion says it is mine.

**Where the code and the Methods disagree:**
- The code's default learning rate is 1e-2; the Methods say 1e-3.
- The code scales female size so that 1 is 90°; the Methods say 180°. I followed the Methods, with the code's scale as a variant.

**Missing from the paper:**
- The numbers that appear only in figures: the R² of Figure 1f and the correlations of Figure 1g,h and Extended Data Figure 4. Those claims have no expected value.
- The reference list, so ref. 59 (the noise-corrected R² estimator) and refs. 9 and 52 (the blind-male data) are known only by number. The blind-male data have no archive or identifier in the text.
- The initial weights of the untrained comparison network, which the repository does not hold.
