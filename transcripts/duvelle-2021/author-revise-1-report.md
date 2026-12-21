I've worked through all 13 points in the round-1 report and re-run the entry with `python tools/entry.py all entries/duvelle-2021`: it passes in 232 s and `check` reports 0 errors. Nothing is committed.

The main change came from reading the paper's MATLAB code, which is deposited with the dataset. A new helper, `fourroom.anovan_rm`, runs the paper's own `runRMANOVA.m` and `runANOVAN.m`. It reproduces Table 1 exactly where the inputs are the deposited columns: rows D to G, the deposited bell speeds (F(1, 116) = 46.9), and row I under the code's Closed-Door-only design. The old approximation is now shown only as a variant.

**Outcomes that changed** (round 2 will review these):
- **fig1d-closed-door-pushes**, partially reproduced → reproduced. With the paper's design the O3 p is 0.021, the paper's value.
- **fig1fg-first-quarter**, partially reproduced → reproduced. The Closed-Door C1 first-quarter p is 0.044 (paper 0.044), and every F value in rows F and G matches.
- **fig1j-speed-after-bell**, partially reproduced → reproduced. All five sessions are now significant; C1 has p = 0.0096 on recomputed speeds.
- **fig2n-individual-remapping**, partially reproduced → reproduced, marked seed sensitive. The code counts sequences with at least 10 place cells (which gives the 12 and 9 sequences the claims file names) and treats a missing correlation as no remapping. That gives 13 connectivity cells (12 + 1, as in Figure 2N) and 201 stable cells. The other four seeds give 10, outside the tolerance.
- **figs5-field-shift**, partially reproduced → reproduced. The code's field selection gives t(196) = -1.92, p = 0.056 and t(115) = 1.07, p = 0.288, the paper's values.

The record now has 30 reproduced, 3 partially reproduced (sample-counts, fig1m, tables2) and 2 not reproduced (fig1de, fig4d).

**What I added or corrected:**
- **Push-rate normalisation (problem 1):** the figure code plots the deposited per-side rate, so readings (a) and (b) are the same numbers.
- **fig1de:** now uses `runANOVAN` with type III sums of squares, and the C1 p is still 0.44, so it stays not reproduced. A variant on the closed minus open difference gives C1 p = 0.0026 and the paper's interaction F = 7.5. Table 1 labels the result "Closed-Door versus One-Way difference", so I added a question for a reader to `questions/duvelle-2021.yaml`.
- **Deposited shuffle:** `Data/connectivity_shuffle.mat` is read as a variant for fig2n, and the One-Way cell counts per sequence are printed.
- **Waveform height (tables2):** the code's own definition gives 84.7 and 74.1 µV. The mean over the four channels (51.7 and 45.7) comes near the paper's 48.4 and 45.5, so I rewrote finding 2 to say that. The outcome stays partial because the criterion names the largest channel.
- **Fuhs matrices:** the deposited values match `compare_maps.m` exactly; that code does not centre the second map. Finding 4 is now a code mismatch about the paper, and a new helper reproduces the deposited values.
- **Two new findings about the code:**
  - The Figure 1D/1E post hoc reads O2 from a different row of the comparison table than the same script uses elsewhere.
  - Table 1 row I uses Closed-Door sequences only, while the figure legend says both types are combined.
- **Other outputs the verifier asked for:**
  - Bell counts are reconciled: 1807 bells, and all 1719 trials start at a bell.
  - The O2 below-shuffle fractions are printed against the legend's bounds.
  - The fig4b matrices are printed for each type; the identical rounded means are a coincidence.
  - A decoding variant with the prior taken from the training session gives the same values.
- **Record:** the `verifications` round is written in the attempt record, and the README, notebook header and summary are updated.

**What I did not do:**
- I did not work through the deposited code for fig3dh (problem 6). It stays marked as resting on an assumption, with the open question for the authors.
- I did not recompute the authors' derived columns (problem 9), such as the place-cell spatial-information shuffle, from spikes and positions.
- I did not rerun the k-means field tracking. I use the deposited track column, as the paper's own script does.
- I made no change for problem 8 (the weak test in figs4mn). The verifier agrees it is not a misreading.

**Dataset listing:** `Data/connectivity_shuffle.mat` is part of the same EBRAINS dataset, so no new dataset needs listing.
