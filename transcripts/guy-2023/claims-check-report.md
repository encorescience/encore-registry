I checked the file against the paper and corrected it; it is ready for an attempt.

**Checker:** `claims/guy-2023.yaml: 21 claims, 21 quotes, 0 statistical values, 0 problems`. It gave the same line before and after my edits.

**Changes, by claim** (each is logged under `checks`):
- **Opening comment:** the R² reading that fits a line through the origin is now shown but no longer used to judge a claim. The file's own comment says the paper reports an offset, which implies a line with an intercept.
- **weight-normalisation-improves:** I removed "scaling improves it at either normalisation". The paper gives those four R² values but never says the scaled sum beats the unscaled one. That ordering is now reported, not judged. "Partially reproduced" now means weight normalisation helps for only one of the two sums.
- **fig3-offset:** the statement now matches the paper's hedge: the offset "could partially" be a free volume.
- **fig5-subject-specific:** the source now cites the Abstract, the only place that says per-subject correlation is higher. The criterion now says its threshold is set by the file, not the paper.
- **fig4c-vapers-lower-expansion:** I added a third way to measure it: the vapers' average distance below the pooled line. This follows "for a given tidal volume" more directly than a slope does. The criterion now states how the paper's ambiguous sentence is read.
- **fig6-8-consistent-within-subject:** the statement said subjects differed from each other in every test. Results paragraph 3 says this only for deep breathing and panting, so I narrowed it.
- **fig9-11-panting-chest-lags:** source changed from Discussion paragraph 5 to paragraphs 5 and 6.
- **fig12-loops-wider-in-active:** source changed from Discussion paragraph 6 to paragraph 7, where the quoted sentences are. The statement now uses the paper's "could be indicative" wording.
- **fig14-deep-more-chest:** the explanation in the statement now uses the paper's "indicative of" wording.
- **fig15-panting-more-abdominal:** the criterion now says that comparing spread across breath types is the file's choice. The paper says only "a wide distribution".
- **normal-abdomen-exceeds-chest:** source now lists Figures 6 to 11, as the Discussion cites them.

**Still open:**
- Two minor findings have no claim, because neither gives anything measurable:
  - Figure 4d: smokers show subject-specific trends, "albeit less clearly".
  - Discussion paragraph 6: in some panting the abdomen leads the chest in expiration.
- In the text file, the legends of Figures 2 and 3 are identical. There was no PDF to confirm that Figure 2 is the version without weight normalisation; the claims follow the Results text, which says it is.
- The paper gives no measure for several claims (fig4a to fig4c, fig6-8, fig12, fig14-deep-spread-grows-with-peep, fig15), so the file chooses one. Outcomes on those claims rest on that choice.

**Ready:** yes (`ready: true`). Nothing was committed.
