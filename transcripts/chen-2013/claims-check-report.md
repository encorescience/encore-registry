I reviewed `claims/chen-2013.yaml` and made 9 corrections, plus one new claim. The file is ready for an attempt.

**Checker:** `claims/chen-2013.yaml: 29 claims, 27 quotes, 7 statistical values, 0 problems`. Before my edits it was 28 claims, 26 quotes, 0 problems.

**Changes, by claim**
- **Header:** it said all of the supplement's extracted text was garbled. In fact Supplementary Tables 1 to 4 are readable in the paper's `.txt`; only the figure legends are encoded. The PDF can't be rendered here, so I decoded the Supp Fig 10 and 15 legends as a letter substitution.
- **fig3-kinetics-6s-6f-5k, fig3-6m-values:** the `inferred` notes repeated the "garbled" claim. They now cite Supplementary Table 3, page 19. Every value matches the table.
- **fig2e-fraction-responding:** `n` included the GCaMP6f fields of view, which are not part of the test against OGB1-AM. Removed.
- **supfig15-neuropil-needed:** the criterion used a correlation measure the paper never gives, and called it a "standard choice" even though it could change the outcome. The legend shows one cell, judged by eye. The criterion now names two readings: (a) by eye, as in the figure; (b) the correlation, marked as an assumption.
- **supfig10-burst-resolution:** the decoded legend confirms the interval bins, the alignment to the second spike and the peak normalization. The "one bin either way" tolerance had no reason given. The protocol's range rule (widen each bound by 10%) picks only the paper's bin, so that bin is now required for "reproduced" and one bin off counts as partial.
- **fig1-6s-sensitivity-culture:** the ">10-fold over GCaMP3" part had no criterion; added it as a bound. Also noted that Supp Table 1 gives 1.08 for GCaMP6m, below the text's 1.1.
- **fig5-spine-tuning-predicts-soma:** noted that the spine counts in the Fig 5g legend (mean 199, range 116 to 298) differ slightly from the text (201, 120 to 298).
- **fig6-dendrite-osi, supfig13-domain-size:** both used 10% of the mean as tolerance instead of the stated s.d., with no reason given. Added the same reason the file already uses for methods-bap-removed-spine-osi. For fig6-dendrite-osi I also marked the trend with distance from the soma (Supp Fig 13a) as open, since the text gives no measure for it.
- **New claim, supfig2-a317e-kinetics:** the A317E mutation result (4-fold faster kinetics, 2-fold smaller amplitude) is a reported Results finding that had no claim.

The other claims match the paper.

**Open**
- The spreads in Supplementary Table 3 are read as s.e.m. because the Fig 3d and 3f legends say so; the table itself doesn't name its spread.
- The thresholds for "partially reproduced" in the Figure 3 claims are the writer's own judgement rules, not the paper's: detection efficiency of at least 95%, and two of the three amplitudes within tolerance.

**Ready:** yes (`ready: true` in the `checks` entry). Nothing is committed or pushed.
