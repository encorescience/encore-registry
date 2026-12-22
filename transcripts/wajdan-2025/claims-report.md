I wrote `claims/wajdan-2025.yaml`, and the quote checker passes it: 14 claims, 11 quotes, 7 statistical values, 0 problems. One of the 14 is a link claim checking that the dataset holds the paper's recordings.

**Text read:** the published version, open access through Europe PMC (PMC12092599): main text, Methods, figure legends and Tables 1 to 3. The paper mentions no supplement and links no code. Its only data statement points to the dataset. There was no PDF, so Figures 5, 7, 9 and 10 were read only from their legends and the sentences that cite them.

**Counts:**
- **Quotes:** 11 claims have one. Two claims use `inferred` instead: the per-species detection results (the "All" rows of Tables 1 and 2) and the haemodynamic effects in Table 3.
- **Statistics:** 5 claims carry 7 entries, all two-tailed paired t-tests at p < 0.05 from Table 3. The two Pearson correlations (r = 0.97 and the 0.67 to 0.84 range) have no p-value in the paper, so they are recorded as expected values and no test is listed.
- **Criteria:** all 14 claims have one.
- **Tolerances:** where the paper gives a mean ± SD, the SD is the tolerance; otherwise it is 10%.

**Details the paper leaves open, and the readings named:**
- **The network:** the paper leaves open the number of cross-validation folds and how animals are assigned to them, the layer and hidden sizes, the attention form, the loss, the time-warp settings, the early-stopping patience, and whether one network predicts all four valve events or each valve gets its own. These sit with reference 8, the authors' earlier study. Every detection claim is marked as resting on these choices.
- **Automatic mitral-valve labelling:** where the two 25% pressure levels are taken, the end points of the diagonal line, how distance to it is scaled, and which way the difference is signed.
- **Counting detections:** a correct detection can be one detection matched to each event, or any detection within 40 ms. The pooled rate can be over all events, or the mean of the canine and pig rates; the paper's tables give 89.7% on all events against the printed 89.6%. A false detection can be an unmatched detection only, or that plus extra detections near an already matched event. The error SD can be of absolute or signed errors.
- **Estimated LV pressure:**
  - The reference trace can be normalised by its peak or by min-max scaling.
  - It can be built from all animals' baselines, or only the training animals'.
  - Beats can be those with all four events detected, or all four detected correctly.
  - Agreement can be taken on every sample, or one value per beat.
  - The "prespecified" phase durations are not given; the mean baseline durations are named as a standard choice.
- **Loop area:** each point can be one beat or one recording mean.
- **Correlation with stroke work (Fig. 10):**
  - The data can be the Table 3 series only, or every pig recording that has stroke work.
  - Changes can be absolute or percent.
  - The efficiency index's denominator can be the sum of |displacement| or the path length.
  - The sign of post-systolic displacement can be taken as recorded, or flipped per animal.
- **Table 3:**
  - The "maximum effect" recording can be the last one or the most extreme, by EDV for loading and unloading.
  - When an animal has both open- and closed-chest baselines, either can be used.
  - Peak velocity is printed in m/s, which does not fit the values; cm/s and mm/s are named.
  - dP/dt max is printed in mmHg and is read as mmHg/s.
  - The stroke-work factor 0.0136 is left out, because the table's values only fit without it.
  - Mean arterial pressure can come from an arterial channel or from LV pressure during ejection.

**Gaps and conflicts in the paper:**
- The r range of 0.67 to 0.84 is printed only in the abstract. Figure 10 was not readable without a PDF.
- Table 3 marks the esmolol drop in the efficiency index as significant, but the text calls it non-significant. That test is therefore reported without deciding the claim.
- The aortic valve results are from the earlier study, so no claims were written for them.

Nothing that a claim needed was missing from the paper.
