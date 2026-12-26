The claims file for `zhang-2022` is ready for an attempt (`ready: true`). I corrected nine claims and the header, and added the `checks` entry. No claim id, expected value, tolerance or recorded statistic changed.

**Checker:** `claims/zhang-2022.yaml: 41 claims, 41 quotes, 76 statistical values, 1 problems`

The one problem is the chi-square p of `fig9b-gmm-clusters`. The paper prints it as "p < 0.00,001", which the tool cannot match; I confirmed it by reading.

**Changes, by claim**
- **`fig4c-wc-bd-rotates-180`**: the statement and quote had dropped the paper's condition that the two peaks are asymmetric. I restored it, and the criterion says why all 22 cells are still used.
- **`no-hierarchy-of-compartments`**: the criterion missed that the Methods designed the door-closed trials to test this. They are now a reading alongside the first box baseline.
- **`fig2c-fourfold-in-all-cells`**: the statement now includes "to some extent", as in the paper.
- **`fig10a-isi-latency`**: the statement now says the paper takes the shorter intervals as a higher firing rate.
- **`fig2a-bc-td-single-compartments`, `fig4b-bc-bd-single-compartments`**: the paper names no test for these scores. A test against shuffle is now a second reading; the test against zero still decides.
- **`fig3c-crosscorrelation-stable`, `fig5c-md-in-cylinder`, `fig6a-preferred-directions-uniform`**: whether direction is relative to the camera or the apparatus is now named as open, because the apparatus was rotated between trials or sessions.
- **`fig6b-dwell-times-uniform`**: one reading can never reject uniformity (p stays above about 0.47), and the criterion now says so.
- **Header**: I added where the population thresholds come from and three more inconsistencies in the paper.

The paper's main findings each have a claim, and no claim comes from outside the paper. My recalculations of the V-tests, the Table 2 totals, the tuning-width F and the cluster chi-square agree with the file's notes.

**Still open (the paper does not settle these)**
- **Cell counts:** how the TD score troughs at 45 and 135 degrees map onto 6-degree bins, and which class wins when a cell meets both the HD and multidirectional definitions. These affect every cell count.
- **KS tests:** what the samples are. The printed D and p in Figure 3C match neither reading.
- **Other methods:** how dwell time enters the Rayleigh test, which trials count for the egocentric criterion, and how tuning width is defined.
- **Reader's own limits:** the 45-degree and 5% limits come from the first reader, not the paper, and are labelled so.
- **Sources:** no PDF was supplied, so the figures were not seen, and the paper links no code.
