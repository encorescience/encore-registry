The checker reports: `claims/miranda-2018.yaml: 19 claims, 19 quotes, 60 statistical values, 0 problems`. It said the same before my changes and again after them.

**Changes, by claim**
- **Opening comment:** two citations pointed at the Figure 1D legend, which doesn't say how data were pooled. They now point to Results, Drawing Ellipses, paragraph 3 ("Estimates for both the x and y components were used in this plot"), and to Figure 1D.
- **Opening comment, units of K (O7):** Figures 4C and 5 plot displacement in m and velocity in m/s, so metres is the unit the figures support. All three unit readings are still run.
- **Opening comment, new open detail (O11), and fig1b-one-third-power-law:** the paper says only "the magnitude of the velocity vector". The file had fixed this to the x and y axes. It is now open, with x and y and with x, y and z as the two readings. The "4 of 5 ellipses" threshold is now marked as the claims writer's own choice.
- **ellipse-group:** the same citation fix for pooling the five ellipse sizes.
- **fig6a-friedman, and the opening comment:** the printed p (3.95E-10) is the chi-squared tail of 71.67 at 13 degrees of freedom. At the 12 degrees of freedom that Table S1's 13 tasks imply, it would be 1.6E-10. So the paper's test had a 14th group it never names. The claim is now judged on chi-squared and on p < 0.05 only.
- **oned-without-targets:** the 0.08 correlation could be on log or on linear values; the paper doesn't say for this task. Both are now named as readings.
- **tables2-x-y-profiles:** the source said paragraphs 4 and 5, but the quote and Table S2 are in paragraph 5 only. The "percentage difference" the paper reports is never defined, so it is now open with two readings.

**Checked and found correct:** all quotes; every Table S1 p-value (from the PDF, which highlights 0.04 and not 0.05); Table S4; the swapped p-values in the Table S2 rows; the Table S5 column means (ellipse 0.433, which supports using 0.43 over Table 1's 4.43); the smallest coefficient of variation of K (can of soda, 0.75); K = t_f^6/(60D)^2 from Equation 4; and all paragraph numbers.

**Still open**
- Figure S4, where speed has several peaks but the x and y components don't, has no claim. It shows one subject with no measure, so I didn't add one.
- The order of the four handwriting values rests only on the K values matching Table 1. Figure 6 combines Boston and Harvard, so it can't confirm the order.
- The thresholds for "most" (6 of 12), "very close" (0.15), "very large" (coefficient of variation 0.68) and the noise-simulation bands are the claims writer's own. The paper gives none.

**Ready:** yes. The `checks` entry sets `ready: true`. Only `claims/miranda-2018.yaml` was modified; nothing is committed.
