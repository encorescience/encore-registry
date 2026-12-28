I checked and corrected the claims file. The checker's result line, run after my edits: `claims/ludlow-2026.yaml: 20 claims, 20 quotes, 0 statistical values, 0 problems`. Every quote matches the text word for word. The paper prints no p-values in its text, so the file has no statistics entries. I compared the code details in the opening comment against the linked repository at commit a201b11 and they match.

**Changes, by claim**
- **fig1ij-stroke-amplitude-asymmetry:** The upper and lower wings are defined in the Results (paragraph 2), not the Methods paragraph the criterion cited. The bootstrapped interval's confidence level is not in the legend, so 95% is now marked as a standard choice.
- **fig1n-upper-stroke-unchanged-by-inhibition** (and opening comment): None of the Figure 1N group sizes is the 17 control movies of Figure 1I. Which control movies to use is now named as open, with both readings run.
- **fig2abc-i1-activation:**
  - The body-angle test was a Mann-Whitney test the paper never names. It is now the Kruskal-Wallis test, because the Figure 2 legend says all its statistics use it.
  - The time point t = 50 ms falls after the 45 ms the Methods guarantee each movie is in view, and the 25 to 50 ms window was invented. The readings are now onset to 45 ms, and the Methods' stim period minus pre-stim period.
  - The statement includes a drop in wing pitch amplitude, which was never tested; the criterion now requires it.
- **fig2ghi-b3-inhibition** (and opening comment): Figure 2J shows only the CsChrimson control (N = 195), while panel G uses the GtACR1 control (N = 557). The control is now open with both readings. The Mann-Whitney test was replaced as above.
- **fig2s1-no-effect-other-manipulations:** The criterion now says the supplement's legend names no test, so the test comes from the Figure 2 legend. The invented Mann-Whitney test at 0.05/3 is gone. Body pitch now counts toward the outcome, since the statement covers body motion.
- **fig3f-upper-wing-pitch-drives-roll-torque:** The source now cites Figure 3D-E and Figure 3 supplement 2A-C, which the criterion compares against.
- **fig4kp-stroke-increase-torques:** The expected value was 3 ± 1.4, which gives 1.6 to 4.4, not the stated 1.8 to 4.4. It is now 3.1 ± 1.3.
- **fig5d-midline-pathways-cluster:** The source cited paragraphs 1 and 2, but the connectome section is a single paragraph. It now cites paragraph 1.
- **Shared reading of "little" effect in the heatmaps (opening comment):** One reading uses "a quarter of the largest contrast". That threshold is not from the paper, and it is now marked as an assumption.

**Still open** (recorded in `checks`)
- **fig4kp:** The paper says only "about 2 to 4 times smaller". The criterion's choices of which torque and of taking the median over six pairs are readings, not the paper's.
- **fig1lm-wing-pitch-changes:** The criterion reads "generally conserved" as a decrease in more than half of the movies; the paper gives no number.
- **Quasi-steady model:** Table 2 and all equations were lost from the text, so the model constants come from the code's defaults. I could not confirm they match Table 2.
- **b1 and b2 data:** These come from Whitehead et al. (2022) and the paper names no archive for them. Claims that need them are capped at partial reproduction if the dataset lacks them.

Every main finding has a claim, and every claim comes from this paper. The file is ready (`ready: true`). Only `claims/ludlow-2026.yaml` was changed; nothing is committed or pushed.
