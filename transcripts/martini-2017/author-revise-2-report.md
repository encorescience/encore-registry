The verifier agreed with all 18 outcomes in round 2, and none of them changed, so nothing is under `proposed`. The final run of `python tools/entry.py all entries/martini-2017` passed in 35.8 min, the entry check reports 0 errors, and every conclusion now matches its numbers.

**New analysis (the verifier's main open point, the ROI set):**
- I added a "soma set": in each field, the ROIs that are brightest relative to the ring around them on the mean image. OGB-1 loaded cell bodies stand out from the surrounding tissue this way. Each field keeps the same share, 1051 ROIs in all, and they are drawn in cyan on the overlay of all 49 fields.
- I tried two other rankings on three fields first: detection strength, and the ratio of ROI to ring brightness. Both still picked dark spots. The new ranking lands on visible cell bodies.
- The Sensitivity section now reruns every tested claim on this set. No outcome moves:
  - responsive-fraction: 39.5%, still below 45.2 to 55.2%.
  - Non-tuned fraction: 73.5%, inside its tolerance.
  - Tuning consistency: 99.2% and 81.6%, both inside.
  - Correlations: 0.2709 against 0.1536 shuffled, both still outside.
  - Test beyond 200 µm: p = 0.58. Tuning-similarity test: p = 0.554.
- One magnitude does move: the fall of correlation with distance steepens to −0.523 per mm, outside its tolerance. These cells sit mostly in the bright centre of each field, so their pairs are closer together. The text says so.

**Corrections:**
- I fixed every sentence the verifier quoted:
  - The p bound is now ≤ 8.1e-09.
  - The responsive-fraction range now runs 39.5 to 44.7%.
  - The Summary no longer says only responsive-fraction crosses a bound; it names each value that moves across one.
  - The 300 µm note on the distance slopes is corrected.
  - The 54, 28 and 43 tuned counts are now described as each mouse's highest count over the 16 readings.
  - The strict set's counts are stated: 1054 kept, 1053 after dropping ROIs with zero baseline, 1052 with the literal halo formula.
  - The README run time now says about 36 minutes, 13 of them streaming.
- For the six claims the verifier named, and for fig2e, I stated that they rest on the re-detected ROIs.
- I checked the histology figures at full resolution and corrected the description, with new renders in the data check:
  - exp9 has two barrel outlines on a section, as well as its unlabelled neuron dots.
  - exp10 has barrel outlines on a section and on a surface image, but no neurons.
- I checked Figure 2C and the Figure 3F inset on the paper's PDF. Both are cell outlines on a grey background with no image of the field; Figure 2C holds nine of them. The text now says this was checked.
- I created `questions/martini-2017.yaml` with one question for a reader. The fig4c claim lists per-mouse neuron and tuned counts, but its criterion scores only the pooled Fisher test, so those counts, which fail, go unscored.
- Round 2 is recorded under `verifications` with the verifier's reasons and my responses.

**Not done:**
- I did not test fig4c on exp8 alone. It would mean registering the 349 ROIs by hand to the fields drawn in the figure. A one-mouse test is also not the pooled test the criterion names, so it could not decide the outcome. The notes say this.
- I did not try matching the example figures to the fields. Nine or ten outline centres cannot identify a field among re-detected ROIs.

Nothing is committed. `uv run` left an untracked `.venv` at the repo root, and git status lists other untracked files I did not create (the `tools/` changes, dotfiles and `docs/` files were already there when this run started).
