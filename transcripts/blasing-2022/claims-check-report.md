I checked the claims file against the paper and made four changes. It is ready for an attempt: the last check records `ready: true`.

**Checker:** `claims/blasing-2022.yaml: 16 claims, 14 quotes, 0 statistical values, 0 problems`

**Changes, by claim**
- **`morphsqi-rises-with-movement`:** The criterion required the P4 morphSQI to be above P1 for all four devices. Table 3 gives Faros 0.016 in P4 and 0.018 in P1, so the paper's own numbers would have failed it. P4 above P1 is now required for Hexoskin, NeXus and SOMNOtouch only. For Faros, the rise is shown by its share of beats below 10%, which drops from 100.00% to 95.38%. The statement now notes this.
- **`p2-to-p3-quality-increase`:** The paper says only "Besides Nexus", so the criterion no longer requires the NeXus share to fall from P2 to P3. It now requires that the share does not rise.
- **`morphsq-noise-stress-test`:**
  - The criterion now addresses the second half of the statement, that beat detection declines around a morphSQ of 10%. The paper gives no number for it, so it is shown but does not decide the claim.
  - It also notes that the text and the supplement legends number S3 and S4 Figs differently.
- **`morphsq-and-sw-agree` (added):** The Abstract's conclusion that the two new methods "deliver comparable results" had no claim. The paper gives no measure of agreement. The criterion therefore compares how the four ECG devices rank by morphSQI and by Smith-Waterman error counts (Tables 3 and 5), and says this is the file's own reading. In the paper both rankings are Faros, SOMNOtouch, NeXus, Hexoskin.

The other claims match the paper. I checked their values, tolerances, sources, the misclassification arithmetic and the quadratic reward 1 − d²/1000; no statistics are recorded, and the paper reports no tests.

**Open**
- The supplement (S1 to S5 Figs), Figures 1 to 5, Eqs 2 to 4 and the reference list were not available. These details stay open with their readings named in the file:
  - the form of Eq 1 and the weights;
  - the Smith-Waterman deletion gap score and whether the alignment is global or local;
  - which eplimited implementation was used.
- Some criteria rely on the file's own readings where the paper gives no number:
  - "a few participants" in `table5-misplaced-dominate`;
  - how peak HR is defined in `table4-heart-and-breathing-rate`;
  - the ranking used in `morphsq-and-sw-agree`.

  Each criterion says so.

Nothing was committed or pushed.
