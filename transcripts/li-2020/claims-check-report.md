**`claims/li-2020.yaml` is ready for an attempt (`ready: true`).**

**Checker result:** `claims/li-2020.yaml: 26 claims, 21 quotes, 39 statistical values, 20 problems`

The file validates and every quote matches. All 20 problems are "VALUE NOT FOUND" for p-values printed only in the supplement PDF, which has no text file. I confirmed each one by eye in Table S3 or on the supplementary figure labels.

I also checked the region channel lists against Table S2, the publisher's Figures 1 and 3 to 8, and the four HOMER functions at the commits the file cites. I did not view Figures 9 to 11 or look at the dataset.

**Changes, by claim**
- **`fig4a-exec-right-ifg-pmv`, `fig5a-obs-control-right-ifg-pmv`:** the quotes stopped before naming the region, so I extended them to include IFG/PMv.
- **`obs-simple-control-none`:** I added the 7 to 11 s window as a third reading. The supplement uses it for observation simple against baseline.
- **`fig7-group-hbo-peak-times`:** the expected value (10 ± 3.2 s) did not match the criterion's 7.2 to 13.2 s. It is now 10.2 ± 3 s.
- **`right-handed-only-unchanged`:** the paper repeated "all the analysis", but the criterion covered only the 36 tests of Table S3. I added the 12 tests of observation simple against control and the two peak-time tests, making 50. This makes the claim stricter, since any test crossing the threshold fails it.
- **`figs5-exec-complex-against-baseline`:** I added a note that the only marked right IFG/PMv channel is printed at p = 0.05, exactly at the threshold.

Each of the paper's main findings has a claim, and no claim comes from outside the paper.

**Still open (recorded under `checks`)**
- **Right IPL channels:** Table S2 lists five, but the figure icons show six. The sixth is probably channel 14, and both readings are kept.
- **Peak-time tests:** the paper does not name the region, conditions or search interval, or say what the ± spread is.
- **`fig8-11-image-peak-windows`:** the paper judged the peaks by eye. In Figure 8, left frontal HbO during complex execution stays at the top of the colour scale from 3 to 15 s, so a 3 to 9 s peak is not evident from that map.
- **`fig6c-obs-complexity-right-ipl-marginal`:** "marginally significant" is never defined. The 0.045 to 0.055 band comes from the printed "≈0.05".
- **Preprocessing:** the exact HOMER settings and how the runs were combined are not given, and no analysis code is linked.
