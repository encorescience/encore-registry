**The claims file is ready for an attempt**, marked `ready: true` in the new `checks` entry.

**Checker:** `claims/perronnet-2017.yaml: 35 claims, 33 quotes, 32 statistical values, 8 problems`

All eight problems are "VALUE NOT FOUND" for p-values printed only in the image of Figure 9. I read that image at PubMed Central, and all eight match. The other recorded t and p values from Figure 9, the bar heights quoted in the criteria and the equations (from the article's XML) also match.

**Changes, by claim**
- **`fig4-execution-imagery-similar` (new):** the first finding of the Results, similar networks for execution and imagery, had no claim.
- **`fig4-motor-execution`, `fig4-all-nf-premotor-sma`, `fig4-fmri-feedback-right-network`:** the family-wise error correction was missing from the statistics; added.
- **`fig4-bimodal-more-widespread`:** the statement now says the paper judges this by eye.
- **`fig5-fmri-laterality-no-condition-difference`, `fig7-eeg-laterality-no-condition-difference`:** the criteria now say that "high variability" is reported but does not decide the outcome, since the paper gives no measure.
- **`fig6-anova-condition`:**
  - The paper prints no unit for the 3 x 3 x 3 box, so voxels are now marked as a reading.
  - The fallback for a participant with no voxel above threshold is marked as a choice the paper does not make.
  - The absence of a sphericity correction is noted.
- **`fig7-eeg-laterality-improves-ns`:** a rise from NF1 to NF3 with any pair of runs differing significantly now counts as partially reproduced.
- **`fig9-posthoc-eeg-nf-above-zero`:** the periodogram length is named as open, with readings. The criterion now covers the participant whose MI_pre and MI_post EEG was lost.
- **`questionnaire-equal-attention`:** the harder dimension was EEG for one participant and fMRI for the other; added.
- **Opening comment:** added that the Discussion says no change between runs was significant, while the Results give p = 0.0103 for fMRI laterality in NF1 against NF3.

**What remains open**
- **Similarity rule:** the paper does not define "similar networks", so the new claim's rule is my reading of its region lists, and its outcome is to be marked as resting on an assumption.
- **NF1 fMRI laterality:** the paper prints two t values, 4.4832 and 4.1067. Both are recorded, and both are significant.
- **NF2 EEG laterality:** the printed p = 0.0441 does not fit t(8) = 2.3389, which gives 0.048. Both are below 0.05.
- **Methods the paper leaves open:** the EEG bipolar derivation, motion segment removal, z-scoring scope, left motor area and group model. The criteria list the readings.
- **Not claimed:** Figure 9 also shows post-hoc activation above zero for each NF run by order. The text does not state it, and the claims by condition use the same runs.

Nothing was committed or pushed.
