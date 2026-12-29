No outcome changed. The verifier agreed with all 43, and I found none that should change, so nothing is under `proposed`. The re-run (24 minutes) passed with no errors, and every number matches the previous run.

**Added**
- **Stored-cluster test:** `fig5s1-classes-differ-across-layers` is now also run on the authors' stored clusters and is reproduced (chi-squared 1,680, p = 1e-296). The sentence saying every tested class claim is reproduced there now has an output behind it.
- **Layer codes:** the notebook now prints that 84 of the 150 neurons the dataset's README calls "layer 6" lie in layer 5.

**Corrected text**
- **Table 1 layer effect:** the conclusion now says "not evidence against the paper", as the summary and README already did.
- **Direction draws:** the README and summary now say that three outcomes turn on the direction draw only with run 0's clusters held fixed. They also say how the Table 1 results change with other clusters.
- **t-SNE quality:** the text now says the runs' divergences are within 0.007 of each other and have no consistent relation to the outcomes.
- **Smaller wording:** I corrected the comparison of broad and sharp pairs. The silhouette scores on the stored embedding are now described as computed in this notebook.

**Record**
- **`fig5c-within-vs-between-layers`:** now marked `assumed: true`, because its outcome rests on how the criterion's partial rule is read.
- **Finding 3 (layer codes):** raised from `minor` to `major`, as the verifier advised.
- **Finding 4 (no spike times or waveforms):** now names the notebook cell that shows it.
- **Rounding note:** now says that no output shows the effect of rounding on the Table 1 outcomes.
- **Round 1:** its cell numbers are marked as belonging to the first notebook, and the four missing points are added.
- **Round 2:** recorded for all 43 claims. No finding is rated `critical`; I recorded only the rating disagreement on finding 3 under `findings`.

**Not done**
- MATLAB's t-SNE cannot be run here. `fig4a-four-clusters-chosen` and the class outcomes still depend on the scikit-learn substitute, which the record states.
- I added no question for a reader, because the verifier found no misreading of the paper in the claims file.
