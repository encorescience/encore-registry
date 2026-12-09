The checker passes: `claims/matran-fernandez-2017.yaml: 26 claims, 26 quotes, 8 statistical values, 0 problems`. It ran again after my edits with the same result.

The claims file's expected values match the paper. I compared Tables 2, 3, 4, 5, 6, 8, 9 and 10 cell by cell, and the values in the text. The statistics recorded are all results, not thresholds used to count units. No claim draws on anything outside this paper.

**Changes, by claim**
- **Opening comment (data):** it said each rate has 10 participants. Table 2 has all 11 at 5 Hz. Corrected here, in the readings for Table 2's last row and in `table2-inner-outer-agree` (11 pairs at 5 Hz), and in `other-rates-similar`.
- **Opening comment (delta units):** the main reading was justified only by the delta 5% cells, and the other reading gives the same counts there. I recomputed Table 3 from the rounded 6 Hz values in Table 2:
  - An absolute AUC difference, strictly below delta, gives every cell within 2 points.
  - A difference relative to the best AUC gives 31% of pairs at delta 10%, against the printed 48%. Counting "at most" delta gives 53%.
  - The justification now says this.
- **Opening comment (open details):** added how the localisation networks are cross-validated, which the Methods leave open. Also noted that Tables 8 to 10 stop at group size 9 even though 5 Hz has 11 participants.
- **`table7-snn-localisation`:** the criterion fixed the outer 75/25 splits as if the paper said so. It now names two readings. It also cites the Discussion equation for regressing predicted x on real x.
- **`table10-slope-correlation-ratio`:** the source pointed at the wrong Discussion paragraphs; it now names the ones holding the quoted sentences. The criterion now tests "highest at 6 Hz", which the statement claims. It says the 0.4 to 0.65 band is a choice made here.
- **`table1-plane-counts`:** noted that the paper's 6 Hz numbers disagree (186.7 of 240 is 77.8%, printed as 78.8%). Each is within the other's tolerance, so both stay as printed.
- **`lateral-target-counts`:** the paper does not say which of 11.5 or 11.8 degrees is horizontal. Added the 11.8 degree cut-off (65.1 px) as a variant.
- **`fig5-epoch-counts-by-distance`:** whether the previous target can be a central one is now named as open, with both readings.
- **`table2-top-quartile`:** the criterion now says the 0.6 threshold for "well above chance" is a choice made here, not the paper's.

**What remains open**
- The abstract's "up to 21% for groups of size 3" appears nowhere in the Results; Table 5 gives at most 14.2% for size 3. I wrote no claim from it.
- Several pass rules are the file's own, not the paper's: accepting a share of cells within tolerance (26 of 31, 24 of 28, 90%, 20 of 24), and the Spearman tests in the Fig 6 and Fig 7 claims.
- The second peak-amplitude p-value is printed as "5 vs 6 Hz", which contradicts the next sentence. Reading it as a misprint for 6 vs 10 Hz cannot be confirmed from the paper.
- There is no PDF, so Figures 4 to 9 and the bold marks in Tables 5 and 6 are unseen. Which Table 6 cells are significant is unknown.

The file is ready for an attempt: the `checks` entry has `ready: true`. Nothing was committed or pushed.
