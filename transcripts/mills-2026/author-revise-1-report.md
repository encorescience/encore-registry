I've addressed every point in round 1, re-run the entry with `python tools/entry.py all entries/mills-2026`, and the checks pass with 0 errors. Both notebooks ran (212 s and 489 s), and the numbers in the conclusions, README and attempt record are from that run. Round 1 is recorded under `verifications`, all 48 claims with the verifier's reasons and my responses, ahead of the round-2 review. Nothing is committed.

**Outcome changes**
- **Imaging group labels (problem 1):** the verifier was right. Seven mice I had taken as paired are unpaired according to their files' session descriptions. Groups now come from those descriptions, which gives the paper's 10, 8, 9 and 6 mice.
- **fig5j, fig5h, fig5k, fig5m:** changed from not reproduced to blocked (`metadata_insufficient`), as the verifier proposed. The files hold every detected ROI, 2.4 to 4 times the paper's counts, and the ROI table only has `roi_name` and `image_mask`, so the paper's hand-curated neurons cannot be picked out. The tests on all ROIs with the corrected groups are still shown in the notes. For example, the fig5j tests are now both significant.
- **figs13:** changed from not reproduced to partially reproduced, resting on assumptions. Paired Drd1a mice pass (p = 0.0054). Paired Drd2 mice go the same way but miss p < 0.05 (p = 0.055, and 0.041 to 0.101 across the 18 readings run).
- **fig2-recorded-neurons:** changed from not reproduced to blocked (`metadata_insufficient`). Counting units by their file's region label, as the criterion asks, gives 1515, 0, 885 and 633 against the paper's 193, 212, 145 and 71.
- **figs9:** changed from reproduced to partially reproduced, because the long-latency group has 112 neurons against the paper's 96 ± 10.
- **fig3h-cs-decoded-paired-only:** changed from reproduced to partially reproduced. The paired result passes only under the claim's own seed, and the unpaired half cannot be tested. It stays marked seed-sensitive.
- **Kept:** fig2q (reproduced), figs8 (partially reproduced), figs15 (not reproduced) and all the other blocked claims. figs15 still fails because Drd2 freezing is not higher in the conditioned context under any reading (p 0.062 to 0.319). With the corrected transient count, no activity measure differs between contexts.

**Corrections and additions**
- **Freezing:** frames where SLEAP missed a body point are no longer counted as still. The adopted reading leaves them out, with the summed-displacement reading and the old reading shown as variants. For figs13, the measurement window now ends at 9.9 s so it excludes the 0.1 s shock.
- **Why freezing barely changes with the pixel scale:** exactly repeated video frames are at most 1.9% of a session, so they are not the cause. Almost no single-point steps fall near the threshold (1 to 11% are between 0.2 and 1.5 px), so moving the threshold changes little.
- **figs15 transients:** each excursion above 2 SD is now counted once. The old count of every local peak, which gave the only significant activity result (p = 0.042), is kept as a variant.
- **Parts of blocked claims now run on the Open Ephys mice and reported in the notes:**
  - fig2o: ASt against CeA, and the one-sample test of the ASt reward response.
  - fig2p: ASt against CeA, using `signed_rank_class`.
  - figs5: port entries in paired mice, p = 0.0010 over 20 s.
  - figs10: the latency-quartile ANOVA.

  These claims stay blocked because they need TS units, unpaired mice or behavior that the dandiset does not have.
- **Outputs the verifier asked for are all added:**
  - the ROI table's columns;
  - the Neuropixels unit columns (they have a good/mua label but no region) and their 384 channels, so no sync channel;
  - the share of repeated pose frames;
  - each shock against its tone, which shows all 12 Open Ephys mice were paired;
  - the extra "undefined" trial, which holds four reward cues and no US event;
  - per-trial pose lags: one fixed offset fits 3012 and 3024 well, the others look like noise.
- **Findings:**
  - Updated: the imaging counts finding (the groups now match the paper), the shock-motion finding (now 5 of 19 paired sessions, not 12 of 26), the pose-clock finding, and the questions to the paper's authors.
  - Added at the end, as a new minor finding: the paired or unpaired group appears only in the session description, not reliably in the subject names.

**Not done**
- I added nothing to `questions/mills-2026.yaml`: the verifier found no place where the claims file misreads the paper.
- fig1b, fig1j and figs2 stay blocked as `not_runnable`, where the verifier gave `other`. Their method is in R and there is no R on the runner, so I did not fetch the GEO data. That reason is now in the notes.
