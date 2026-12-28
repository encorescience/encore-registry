**Checker result:** `claims/erb-2018.yaml: 34 claims, 34 quotes, 46 statistical values, 0 problems`. I ran it before and after my edits and got the same line both times; one claim was removed and one added.

**Changes, by claim**
- **fig1b-mirror-symmetric-tonotopy:** the source now points to paragraph 2 of Preferred Feature Maps. Paragraph 3 is about area borders and myelin.
- **fig1b-posterior-low-frequency-area:** the source now points to paragraph 2, where the sentence is. The criterion used to score the area as only partly reproduced if it showed up in all 3 monkeys. The Discussion says it "was consistently observed", so it now counts as reproduced in at least 2 monkeys.
- **figs4-myelin-a1:** the source now points to paragraph 3. The "more than half inside A1" rule is not from the paper, so it is now labelled as a measure fixed in this file. It is applied per monkey, and at least 2 monkeys must meet it.
- **fig1a-modulation-model-above-chance:** the criterion presented its p-value definition as the paper's, but the paper only defines p for the decoding test. It now says the definition is borrowed from that test.
- **fig2b-temporal-modulation-topography:** the statement said "individual maps vary more than the group map", which the paper does not say. It now follows the paper: the topography varies across monkeys.
- **fig3-macaque-human-temporal-profiles-anticorrelated:** the criterion let the group profile be a median. The Fig. 3 legend and the Methods say mean, and the median applies only to the whole-cortex Fig. S6. It now uses the mean.
- **fig3-species-rate-interaction-rois:** the statement said the result shows that 3 to 5 Hz tuning is characteristic of humans. The paper only says it "suggests" this, and the statement now says that.
- **maps-homologous-to-human:** the human direction of the spectral modulation gradient had no source. I added the Abstract and the Fig. 2D,E legend.
- **spectral-no-species-interaction:** the paper does not say which frequencies enter this test, and Fig. S8A splits the profiles at 2 kHz. The criterion now names three readings: all frequencies, below 2 kHz, and above 2 kHz.
- **human-speech-removed-control:** removed. The paper takes this control and its r values from Santoro et al. 2017, so it is not this paper's finding.
- **macaque-modulations-decodable:** added. The Discussion names decoding of the sound modulations from macaque fMRI as a main finding, and no claim covered it. The permutation test comes from the Methods. The paper gives no count of decodable features, so the measure is fixed in this file and labelled as such.

**Still open (recorded under `checks`)**
- **spectral-no-species-interaction:** this claims an absence, and the paper does not name its test. The 2-way ANOVA used here is a reading, so the outcome depends on it.
- **O10 and O11:** how the signed-rank tests pair their values, and the ANOVA degrees of freedom, are worked back from the reported statistics. The paper does not state them, and the z and F tolerances depend on them.
- **Topography claims and the new decodability claim:** the paper judges these by eye or gives no count, so their measures are set by this file, not by the paper.
- **figs4-myelin-a1:** the paper does not describe how the T2-weighted images were acquired. The claim can only be tested if those images are in the dataset.

**Ready:** yes. The file is fit for an attempt, and the last check says `ready: true`. Nothing was committed.
