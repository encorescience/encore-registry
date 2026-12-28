## Report: coen-cagli-2015 on CRCNS pvc-8

All steps from 1 to 6 are done. The final notebook run passed in 26 minutes, the entry checks show 0 errors, and the handover package is built. Nothing is committed.

### 1. Outcomes

| Claim | Outcome |
|---|---|
| fig1-mean-mr | reproduced (0.691) |
| fig1b-grating-correlation | not reproduced (rho 0.374; tolerance starts at 0.378) |
| fig1c-nmr | partially reproduced (mean 1.488 holds; 25,626 cases, not 38,591) |
| fig1c-significant-weaker | partially reproduced (95.5% holds; 10,197 cases, not 17,200) |
| sel-126-modulated | reproduced (122 to 137 under several readings) |
| fig2-standard-model | reproduced, rests on an assumption (0.512 and 0.474 under two readings; main reading 0.429) |
| fig3a, fig3b, fig6a, fig6b, homogeneity-beats-drive, fig5b-flexible-better, fig5b-balanced-tertile, fig7e, supp-table1, supp-fig1-center-model | not reproduced |
| fig7d-same-image-across-neurons | partially reproduced (direction and both means hold under one reading; p = 0.0068, 119 images) |
| supp-fig3-random-gating, supp-fig2a, supp-fig6 | reproduced |
| fig7c-example-image | blocked: metadata_insufficient (no image index, and Figure 7a is not in the text) |
| supp-fig7-grating-filters | blocked: data_missing (outside image database cannot be pinned; the model's training code is only available on request) |
| supp-fig2c, supp-fig5 | blocked: data_missing (the added experiments are not in the data set) |
| supp-modeling-heuristic | blocked: other (not attempted in this run) |

No outcome changes across the five seeds.

### 2. Dataset, assumptions and questions

**Version:** recorded as `unversioned`. The files under `live/` match `checksums.md5`, and each one has the same size and CRC-32 as its copy in `kohn_data.zip` (2015).

**Findings about the data:**
- **Size gratings out of order (major):** in sessions 01–07 the 224 size-tuning gratings are stored in a different order from sessions 08–10 and from the order the data set's own script assumes. Only 8 of 224 positions hold the same image.
- **Paper's neurons not marked (major):** the files do not flag the paper's 207 or 126 neurons. The centred-neuron flag (`INDCENT`) marks 392, and the Methods' criteria keep 293 or 247 neurons.
- **Homogeneity values give different classes from the paper (major):** with the paper's 0.5 threshold, `P_HOMOG` makes 91.5% of the modelled neuron-image pairs homogeneous. No neuron is mostly heterogeneous, although the paper describes such neurons. This is why every homogeneity claim fails.
- **Missing homogeneity values (major):** `P_HOMOG` is empty for 33% of image pairs, and the data description does not say why.
- **Minor:**
  - 46 centred neurons have filter parameters (`RF_TUNING`) of all zeros.
  - The RF position and filter parameter codes are not explained.
  - The large images of animal 3 are 125 px, where the paper says 150 px.
  - Stimuli last 105–106 ms and blanks 211 ms, where the paper says 100 and 200 ms.
- **The data set's script disagrees with the Methods:** its homogeneity rule also requires the small image's value below 0.25, and it counts spikes 50–156 ms after onset (Methods: 50–150 ms).

**Assumptions:**
- `INDCENT` stands for the paper's "RF centred" criterion.
- In `RF_TUNING`, "scale" s is pyramid level s−1 and the orientation codes run in the pyramid's order. These readings predict the responses best and match the paper's frequencies.
- Prediction quality is also computed as one ratio over all held-out pairs. The per-pair average the claims file names is numerically unstable here.
- The 126-neuron subset is chosen by a likelihood ratio test (147 neurons).

**Questions for the paper's authors** (recorded as `methods_unavailable` findings):
- How prediction quality was averaged, and how the oracle was computed.
- Which test selected the 126 neurons, and which response criterion selected the 207.
- Which grating responses give the grating modulation ratio used for normalising.
- Which image's homogeneity value gates the surround, and whether the deposited `P_HOMOG` is what the paper used.
- Which per-case test the significance counts in Figure 1c use.

**Questions to a reader:** none.

### 3. Protocol gaps
1. When the claims file lists many readings, "reproduced under any reading" lets a numerically unstable reading decide (fig2). I applied the rule, marked the outcome assumed, and explained this in the notes.
2. Nothing covers a downstream subset when several selection readings match. I chose one before seeing the downstream results and showed the others.
3. The protocol requires every random-draw result under five seeds but does not scale this to dozens of bootstrap tests. I re-ran the main reading of each claim under the four extra seeds.
4. The criteria have no "partially reproduced" clause when only some expected values hold. I used `partially_reproduced` for fig1c-nmr, fig1c-significant-weaker and fig7d and explained why in each.
5. The time rule offers only `too_large` for claims not reached, not for one skipped to save time on the data set's claims. I used `other` for supp-modeling-heuristic.
6. The paper's text under `paper/` has no figure images, so claims that need a figure (fig7c) cannot be tested.

### 4. Runtime and failures
- Notebook: 26 minutes per run, peak memory 5.9 GB. Analysis started 22:56 and ended 01:16 UTC.
- Five flexible-model cross-validations predicted unbounded responses. They are flagged as failed and left out (2 in the main subset).
- No command failed in the final run.
