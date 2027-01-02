**Checker result:** `claims/gramann-2021.yaml: 43 claims, 43 quotes, 21 statistical values, 0 problems`

That result needs the supplement's text, which I extracted from the PDF in `paper/`. With the main text file alone the checker reports 26 problems, all in claims taken from the supplement.

I also read Figures 1 to 3, Supplement Figures 1 and 2A, and the two cited toolboxes at the commits named. I did not view the images of Supplement Figures 2B, 3 and 4.

**Changes**
- **Opening comment, ERSP method (M5):** the baseline and the ERSP use different epoch sets (Supplement, Methods III), and the file gave only one. Both are now described, with the toolbox's choice as a variant. Participants per cluster are added.
- **Opening comment, RSA method (M6):** added the supplement's false discovery rate citation and its percentages for the test against 0.
- **Opening comment, contradictions in the paper:**
  - Added four: occipital amplitudes in physR, occipital synchronization in the Abstract, what the cluster spread is measured from, and the number of filler trials.
  - Corrected the note on the epoch sums.
- **Nine `fig3` claims:** removed the "p < 0.01" entries. 0.01 is the threshold that marks time-frequency bins, not a reported result.
- **`fig1e-rsc-cluster`:** both readings of the cluster spread are now named.
- **`fig1e-parietal-occipital-clusters`, `fig1e-eye-neck-clusters`:** the rule for "reproduced" was ambiguous and is now explicit.
- **`fig2-brain-amplitude-falls`:** the Discussion's contradiction with the Results is named.
- **`fig3-neck-ersp`, `fig3-eye-ersp`:** the statements left out part of the finding, now added.
- **`fig3-rsc-physr-synchronization`:** the source now points to Discussion, paragraph 5.
- **`fig3-parietal-joyr`:** "below 9 Hz" is now "up to 9 Hz".
- **`fig3-parietal-physr`:** the quote now covers the whole statement.
- **`fig3-parietal-occipital-difference`:** new claim. The Results report differences between conditions in all brain clusters, but only RSC had a claim. Its band and sign are read from Figure 3B, because the text gives none.

**Still open**
- The paper judges velocity grading and the ERSP patterns by eye. The file sets its own rules and says so, so those outcomes rest on an assumption.
- The paper does not list the channels and segments removed by hand, the AMICA settings, or how the other four clusters were picked. Cluster claims rest on a substitution unless the authors' decomposition is available.
- For `supp-relative-joyr-larger`, the supplement's text and its figure name opposite cells. Both stay as readings.
- Most tolerances are 10%, not the paper's printed SDs. The file gives its reason, and I left them.

**Ready:** yes, the file is marked `ready: true`. Nothing was committed or pushed.
