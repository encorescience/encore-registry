I re-ran the entry with `python tools/entry.py all entries/brondi-2020`. Both notebooks passed (survey 486 s, pixel analysis 3390 s), `entry.py check` reports 0 errors, and the attempt record matches the schema. Nothing is committed. All four outcome changes below are new and go to round 2 for review.

**Outcome changes**
- **fig3de-pixel-reassignment**: reproduced → partially reproduced, as the verifier proposed. The SNR gain holds under all six readings of detail S (three neuropil strategies, each on the trace and on dF/F0), with p of 8.8e-140 or less. The pixel count is within tolerance only per window after global (15.4) or weighted (15.3) subtraction. It is outside after local subtraction (22.5), and the every-pixel count (24.3 to 37.6) is outside under every strategy.
- **fig4cd-neuropil-pc1-correlation**: partially reproduced → reproduced, marked as resting on an assumption. On the 480 to 514 ROIs present at all four surrounds, C is 0.507 to 0.809 and D is 0.707 to 0.799, so both hold at the ≥0.5 reading. The same-ROI set follows the Figure 4C legend (same n at every surround). The margin at surround 0 is thin (0.507 against 0.5), and pooling all ROIs still fails there (0.463). I also fixed a bug: the round-1 paired tests matched ROIs by list position, not by ROI index.
- **fig3f-reassignment-tracks-y**: blocked → not reproduced, resting on an assumption. I found the reference patch in each trajectory and registered it with my own version of NoRMCorre's rigid step. On 71 acquisitions, reassigned pixels do not track Y motion better than random at any rate (p 0.50 to 0.90), under any of the five seeds. The patch shifts are noisy and hit the 3-pixel limit in most acquisitions, which the notes state as a caveat.
- **fig3f-x-not-significant**: blocked → not reproduced, seed sensitive. At 0.5 Hz the test is significant (p = 0.041), with reassigned pixels lower, not higher. Across the five seeds that p ranges from 0.0039 to 0.087.

**Added or corrected**
- **Awake segmentation files**: the parser now reads all three file layouts (36 of 37 files). This adds the awake acquisitions to fig4cd, fig4f, fig3de and the PC1 variances, and every folder's ROI pixels lie on its trajectories.
- **Reference patch**: it is now excluded from every pixel class, and fig3b and the all-pixel PC1 are also run without it. The counts barely change.
- **Outputs the verifier asked for (C1 to C7)**:
  - what `movie_doc` holds: a raster movie of the reference FOV in 7 files, an SLS movie in 2;
  - the `reference box` and `reference ROIs` columns;
  - the ROI pixel count per cell: 59.7 ± 32.6, within the paper's 48 ± 32;
  - every `.abf` channel: none is a juxtasomal recording (this needed `pyabf` and `matplotlib`, so the lock was redone);
  - the raster example's largest rigid shift: 0.70 µm;
  - per-acquisition AR(2) traces for the awake recordings;
  - a 1 s window-step check, which gives the same counts as 5 s.
- **figs6d**: added flags showing each comparison's direction, and a variant that accounts for pixel size.
- **Record**: notes and measured values updated, one new minor finding about the undescribed `.mat` layouts and reference patch (added at the end), and the round-1 `verifications` block for all 37 claims. No finding is rated critical.

**Not done**
- **One wrong sentence left in a notebook**: the figs6d conclusion in `survey_and_rates.ipynb` says the low-expression group never has fewer cells. Under reading (i) it has nominally fewer (61.0 against 66.3, not significant). A fix would have needed a 65-minute re-run that didn't fit, so the record's notes and response say it, and the outcome is unaffected.
- **Run time**: the pixel-analysis notebook takes about 57 minutes, close to the 60-minute limit.
- **No reader questions**: the verifier found no place where the claims file misreads the paper, so `questions/brondi-2020.yaml` was not created.
- **Figure 2 claims stay blocked**: the hand-drawn regions and hand-set boxes are not in the dataset.
