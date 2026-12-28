The claims file for `li-2021` is ready for an attempt. I made five corrections and recorded three open problems. Nothing was committed or pushed.

**Checker:** `claims/li-2021.yaml: 47 claims, 47 quotes, 169 statistical values, 0 problems`. I ran it before and after my edits and got the same result.

I checked every claim against the Results, every legend (main figures and supplements) and the Methods. The statements, sources, statistics and expected values match the paper. Every tolerance is 10% of the printed value. Each claim comes from this paper, and each main finding in the Discussion's summary has a claim.

**Changes, by claim:**
- **`fig6eh-pharmacology-control-behaviours`:** the criterion said 48 effects. The legends give 36 (2 drugs, 2 sexes, 3 measures, 3 effects each), so I corrected it to 36.
- **`figs6-1ab-dpat-reduces-cno-impact`:** reading D2 paired each animal's saline and CNO values by the order of rows in the dataset. The paper never says this. D2 now uses the per-animal differences if the dataset holds them. If the dataset has no link between an animal's two values, the claim is to be blocked as `methods_underspecified`.
- **Photometry procedure (opening comment):** the Methods give a 10 s baseline window for F0 but not where it lies, and the file did not say so. I added two readings, B1 (the 10 s before each bout) and B2 (one baseline window per session). The criteria of `fig4e`, `fig4hi`, `figs4-2`, `fig5hi` and `figs5-1` now cite them. The other photometry claims refer to `fig4e`.
- **Photometry procedure, reading W2:** it was unclear about the window after the event. It now reads as equal pre and post windows, both 2 s or both 8 s depending on bout length. The paper does not give the length that separates the two.
- **`fig1ef-light-responses`:** the paper defines no measure of a light response. The criterion's measure (spikes time-locked to the pulses, lower firing under 593 nm light) is now marked as an assumption.

**Still open (recorded in `checks`):**
- **`figs2-1a`:** the Results say activating the ACC terminals did not change consolation behaviours, but the legend prints female chasing at p = 0.028. Since absence is judged on the paper's own test, this claim will not reproduce if the data match the legend. I left it as written.
- **Figure 6 design:** the printed degrees of freedom fit four separate groups of animals. Figure 6 supplement 1 needs each animal tested with both saline and CNO. Both readings stay in the file.
- **Misprints the paper cannot settle,** already handled in the file:
  - The Figure 3 interaction degrees of freedom are printed as 1 where three groups need 2; the p values fit 2.
  - In Figure 4, the male sniffing t equals the female t, and the running statistics repeat the selfgrooming ones.
  - In Figure 1 supplement 4B, the female values repeat those of panel C.
  - Some 24 h tests print degrees of freedom that do not fit the stated number of animals: t(14) for 8 females (Figure 1 supplement 5) and t(6) for 8 males (Figure 2 supplement 2).
  - Figure 5 supplement 2 prints F(1, 8), which fits 10 animals, but states N = 6 per group.
