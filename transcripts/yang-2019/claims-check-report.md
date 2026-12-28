I checked and corrected `claims/yang-2019.yaml`, and the file is ready for an attempt. I added a `checks` entry with `ready: true`. Nothing is committed.

**Checker result:** `claims/yang-2019.yaml: 33 claims, 33 quotes, 45 statistical values, 0 problems`. This was the same before and after my edits.

**Changes, by claim:**
- **Header comment, on whether the Wilcoxon tests are one- or two-sided:** I computed the exact distributions. P = 0.0781 (n = 7) fits both one-sided and two-sided, not only two-sided as the file said. P = 0.8125 and 0.9375 fit two-sided only. P = 0.4258 (n = 7) and P = 0.75 (n = 6) match no exact value. I corrected the comment.
- **fig1cdg-atropine-block:** the source is now Figure 1C,D,G,H. I added a note that P = 0.0006 is the smallest exact two-sided Mann-Whitney p for 7 against 7 values, which supports reading (a), the unpaired comparison of currents without and with atropine.
- **fig1efh-m4-m1-block:** the source is now Figure 1E,F,G,H, because the Results cite E,G for tropicamide and F,H for pirenzepine.
- **fig2b-cc-ct-morphology:** the criterion required P < 0.001 for all six tests, but the paper prints P = 0.0015 for dendritic length. Dendritic length is now judged at P < 0.05 and the other five at P < 0.001.
- **fig4b-cc-mepsc-frequency-down** (also used by fig4e): the criterion wrongly said an exact two-sided test can reach P < 0.01 at n = 7; its smallest p is 0.0156. Only the one-sided test with every cell changing the same way (P = 0.0078), or a normal approximation, reaches it.
- **fig4f-ct-mepsc-amplitude-unchanged** and **fig7ab-tropicamide-blocks-cc:** I corrected the notes on which test their printed p-values fit, in line with the header change.
- **ct-mepsc-atropine-no-effect:** the paper does not say which comparison showed that atropine had no effect. The criterion now says so. It keeps ACh against ACh with atropine, the comparison the paper's argument needs, and names control against atropine alone as a variant.

**Still open:**
- Several printed p-values match no exact Wilcoxon value, so the text cannot settle whether the paper used exact tests, a normal approximation or tie corrections.
- The paper does not give the measurement windows, the definitions of rise time, latency and decay time, or how the Hill curves were fitted. The criteria name the possible readings.
- No PDF or figure images were available, so I could not read what the panels show, such as which bars are in Figure 1G and 1H.

All of the paper's main findings have a claim, and every claim comes from this paper. The other claims check out as written.
