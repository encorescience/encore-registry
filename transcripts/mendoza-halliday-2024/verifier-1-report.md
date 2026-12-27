## A. Outcomes

There are 56 claims in the claims file; the notebook lists 35 as tested and 21 as blocked. My outcomes for the 35 are 20 reproduced, 7 partially reproduced and 8 not reproduced. Of the 21, I agree with 20 and would test one (figs6hi).

| Claim | My outcome | Reason |
|---|---|---|
| fig1gh-lpfc-suppression-specific | not_reproduced | Cell 48: LPFC-p rates rise in the stimulated period. Test-opto goes 11.45 to 12.17 (P 4e-26) and delay-opto 12.18 to 12.58 (P 1e-12). |
| fig1i-one-third-modulated | partially_reproduced | Cell 50, reading (a)(ii): 34.4% modulated, within tolerance. Only 35% of these are reduced, against 93.5%; no reading exceeds about 39%. |
| fig2bc-sensory-decreases | reproduced | Cell 19: 84/71/54/47% and 0.789/0.776/0.709/0.679. It fails only when neurons without a significant pair are left out. |
| fig2bc-wm-increases | reproduced | Cell 21: holds under trend (b) only, because LIP exceeds LPFC-p. |
| fig2bc-attention-increases | reproduced | Cell 23: trend (b) only, under every reading. |
| fig2bc-mt-attention-not-wm | **reproduced** | Cell 25: attention exceeds WM in both measures (24.0 against 4.9%; 0.627 against 0.596, chance 0.596). The printed "partially reproduced" is a code bug (B1). |
| disc-lip-stronger-than-lpfc | reproduced | Cell 27: LIP is higher by 10.4 and 26.0 points, and by 0.044 and 0.072 auROC. |
| figs2-both-monkeys | partially_reproduced | Cell 29: the sensory claim fails in Sh by 0.002 (MT 0.7755, MST 0.7776). It flips to reproduced under several readings and one shuffle seed. |
| fig2f-both-is-minority | reproduced | Cell 32: holds for all denominators and corrections. |
| fig2f-lip-highest-overlap | reproduced | Cell 34: LIP 35.2% against 2.7, 17.3 and 10.6%; all corrected P < 1e-12. |
| figs3-same-preference | reproduced | Cell 36: 272 of 434 pooled, and more than half in each area. LIP drops below half with exclusions. |
| figs4a-wm-only-decoding | reproduced, weak | Cell 45, reading (b): passes in all three areas. Reading (a) gives not reproduced, and the test is circular (B2). |
| figs4b-attention-only-decoding | reproduced, weak | As figs4a. |
| figs4c-combined-decoding | reproduced, weak | Cell 45: holds under every reading. The circularity applies here too. |
| fig2g-lpfc-no-correlation | reproduced | Cell 40: r 0.029, P 0.30. |
| fig2g-mt-mst-weak-correlation | reproduced | Cell 40: r 0.095 and 0.155. MT loses significance with the Methods' exclusions (r 0.047, P 0.25). |
| fig2g-lip-strong-correlation | reproduced | Cell 40: r 0.403, the highest of the four areas. |
| fig4i-lpfc-rate-decrease | not_reproduced | Cell 56: opto is higher (0.946 to 1.054, P < 0.001). |
| fig4i-remote-rate-decrease | not_reproduced | Cell 56: opto is significantly higher in MT, MST and LIP. |
| fig4i-lip-weaker-decrease | not_reproduced | Cell 56: no area shows a decrease, and LIP has the largest rise of the three. The literal criterion passes only on signed values (B4). |
| fig5j-mean-attention-lower-lpfc-mst | partially_reproduced | Cell 67: LPFC-p P 0.003, MST P 0.31. |
| fig5k-fewer-attention-neurons-lpfc-mst | not_reproduced | Cell 69: the opto percentage is higher in both areas (7.2 to 8.0%; 10.6 to 12.5%). No M9 reading has both lower (see B8). |
| fig5jk-attention-unchanged-mt-lip | reproduced | Cell 71: P 0.87 and 0.87. |
| fig5l-attention-only-reduced | partially_reproduced | Cell 73: LPFC-p and LIP are lower; MST is not (P 0.31 and 0.45). |
| fig5l-wm-attention-unchanged | reproduced | Cell 75: no area is lower under any reading. |
| fig4j-delay-opto-rate-decrease | not_reproduced | Cell 58: MT and MST are lower. LPFC-p is not (slightly higher, P 0.11) and LIP is higher, so the partial criterion, which needs LPFC-p, fails. |
| figs5i-no-persistence | reproduced | Cell 60: no area is lower after the laser. The premise of a decrease holds only in MT and MST, where rates rebound above control. |
| fig4k-test-rates-unchanged | reproduced | Cell 63: P 0.61 (MST), 0.64 (LIP), 0.43 (LPFC-p). |
| fig4k-mt-small-decrease | partially_reproduced | Cell 63: P 0.012, but the reductions are 1.84% (a) and 1.08% (b), outside 1.35 to 1.65. See B5. |
| fig6h-mst-mean-wm-lower | not_reproduced | Cell 82: 0.759 against 0.754, P 0.165. See B6. |
| fig6i-mst-fewer-wm-neurons | reproduced | Cell 84: 12.9 to 10.1%, P 0.0003. It is lower in all 12 variants and significant in most. |
| fig6j-mst-wm-only-reduced | not_reproduced, depends on reading | Cell 86: reading (a) gives P 0.156 (pooled) and 0.069 (same sessions). Reading (b) gives 0.042 and 0.017, which would be reproduced. I take (a) because the Methods analyse opto and control trials independently. |
| fig6j-lpfc-lip-no-effect | partially_reproduced | Cell 88: one of four is lower (LIP "WM & attention", P 0.0045). None is lower with control from the same sessions. |
| fig6k-delay-opto-attention-strength | partially_reproduced | Cell 77: LIP is lower (P 0.027). With same-session control the P is 0.67. |
| fig6l-delay-opto-attention-percentage | reproduced | Cell 79: no area is lower under any reading (smallest one-tailed P 0.083). |
| figs6hi-lpfc-response-subsets | **testable: reproduced** | Cell 91 runs the full criterion: P 0.008 and 0.037, with the other tests at P 0.6 or more; the paired tests agree. It fails with same-session control. The block is unjustified (B3). |
| fig1i-depth | blocked (metadata_insufficient) | Cells 5 and 51: `probe_channel_position` has no documented orientation, and the result changes with orientation and bins. |
| latency-broad-narrow | blocked (data_missing) | It needs 1 ms spike timing. |
| nine fig3 behaviour claims (fig3a ×3, fig3b ×2, fig3cd ×2, fig3d, fig3f) and fig3e | blocked (data_missing) | No outcomes, reaction times or patch positions are in the fields cell 3 lists. |
| fig5fh, fig5gi, figs6ac, fig6f ×2, figs6eg | blocked (data_missing) | They need auROC per time bin. Whole-window stand-ins are in cell 90. |
| fig6eg-wm-unchanged-lpfc-lip | blocked (data_missing) | Only its second test can run; it finds no decrease (LPFC-p P 0.94, LIP P 0.051). |
| figs6j-wm-decoding-unchanged | blocked (data_missing) | A whole-period version could be run (B7). |

The Dryad API lists one version with five files: the 158 MB `.mat`, the README and three scripts. Their digests for the `.mat` and scripts match those the notebook prints. No file holds spike times or behaviour.

## B. Problems

1. **[affects a conclusion]** Cell 25, `mt()`. `(q[0] > q[1]) + (q[2] > q[3])` adds two NumPy booleans, which gives `True`, so `int(k)` is 1 and never 2. I confirmed this by running it. Every "partially reproduced" line there should read "reproduced".
2. **[affects a conclusion]** Cell 45 and `decode`.
   - Neurons are classed by significance on the same trials that are then decoded.
   - I ran `decode` on pure noise with the same selection. "WM-only" decoding was 1.00 and attended decoding 0.17 to 0.44, and the S4A criterion passed in 12 of 12 runs.
   - The S4A and S4B passes, and the 1.000 values, are therefore not evidence of a signal. This may be inherent in the paper's method, but the notebook does not state it for its adopted reading.
   - Reading (a), which the claims file allows, gives the opposite outcome for S4A and S4B. Its values far below 0.5 (such as 0.07) are not explained.
3. **[affects a conclusion]** Cells 0 and 91. figs6hi is marked "data missing", but its criterion uses only M9 tests and period-mean t-tests, all of which are run. A dependency on a blocked claim is not missing data.
4. **[affects a conclusion]** Cell 56 and the fig4i-lip-weaker-decrease criterion. "Control minus opto smaller in LIP" is met by a larger increase. The claims file does not foresee a reversed sign, so the notebook must say that no decrease exists.
5. **[affects a conclusion]** `modulated`, cells 56 to 63. The adopted rule "either pair" is neither M6 reading.
   - It is justified by matching the paper's counts, which is reasonable, but it is the author's assumption.
   - For fig4k-mt, M6 reading (a) gives 1.597% (P 0.032) and the deposited code 1.56% (P 0.036). Both would be reproduced.
6. **[affects a conclusion]** Cells 14, 82 and 86.
   - The notebook finds that the paper's delay-opto WM sample sizes (237, 334, 96) equal the neurons significant in *control* trials.
   - It never tests the reading this suggests: the opto auROC of those neurons. Selection on control trials would bias that value downward, which could explain Figures 6H and 6J.
7. **[does not affect a conclusion]** S4 is tested with one rate per period in place of 400 ms bins, while figs6j is blocked for lacking those bins. The two decisions are inconsistent. Either run figs6j the same way, with its permutations, or explain the difference.
8. **[affects a conclusion]** Cell 69. By the notebook's account, the deposited code for Figure 5K keeps only auROC ≥ 0.76 and 6 spikes/s.
   - That version is lower in both areas without significance (35.8 to 26.7%, P 0.14; 29.0 to 24.8%, P 0.25), which would be "partially reproduced".
   - The claims file tells the author to follow the code where the Methods are silent. The choice between the two must be argued.
9. **[does not affect a conclusion]** Laser sign, cells 7, 48 and 56. The reversal contradicts a central manipulation check, yet no cell discusses a label error.
   - The evidence is against a simple swap: the attention samples match the paper as labelled (402/221 and 487/230), and MT falls in the delay.
   - The text should set this out.
10. **[does not affect a conclusion]** Cell 13. The paper's stated exclusions are not applied, because its sample sizes appear only without them. This is well supported and both versions are shown, but MT's correlation depends on it.
11. **[does not affect a conclusion]** Cell 10.
    - Monkey 2 has 30 four-direction sessions, although the Methods give four directions only to Sh. This is not remarked on.
    - Test-opto sessions for St number 37 against 44, and delay-opto for Sh 25 against 30.
    - Whether the nine unilateral sessions are included is never checked.
12. **[does not affect a conclusion]** The 2 s laser window, reading (b) of fig4i, is neither run nor declared impossible. `test_all` covers 5001 to 7700 ms only.
13. **[does not affect a conclusion]** Cell 45. The figs4 reading (i), 0.5 within mean ± standard error, is not evaluated; only the SD over resamples is printed.
14. **[does not affect a conclusion]** Cell 8. Eleven near-identical unit pairs (r > 0.95, some near 500 spikes/s) are found and kept without a sensitivity check.

On synthetic data, `rank_sum`, `anova22` and `two_proportions` agree with SciPy or a direct least-squares fit to rounding error. I found no misquotation of the paper in the passages I compared with the claims file.

## C. What I could not check

- **Citations to the scripts and README.** This covers condition codes, line numbers, the 0.05 rank-sum rule and the Figure 5K cuts. Printing the cited lines would settle it.
- **Meaning of the laser labels.** Print the README's condition table, plus the change in rate per session, to show whether the rise is general or comes from some sessions.
- **B6.** Add the opto auROC of neurons significant in control trials, for MST, LPFC-p and LIP.
- **B2.** Add decoding with neurons selected on held-out trials, or a label-shuffled null that repeats the selection.
- **Unilateral sessions.** Add a per-session table with date, monkey, laser type and number of directions.
- **Supplementary figures S1 to S6.** They were not supplied, so those claims rest on main-text sentences.
