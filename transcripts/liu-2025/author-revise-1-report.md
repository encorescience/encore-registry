I went through all ten points in the round-1 report, re-ran the entry and recorded the round in `attempts/liu-2025-02.yaml`. `python tools/entry.py all entries/liu-2025` gives 0 errors and the notebook passes in 447 s. Every conclusion matches the new outputs. Nothing is committed.

**Outcome changes** (the verifier's outcome in all three cases):
- **fig2c-rho2-means**: reproduced → partially reproduced. Only sub-003 matches the paper's values, and it was picked because it matches. With the added masks, sub-003 matches in 5 of 9 masks and the other two mice in none. The criterion's other reading (beta' as the field mean) matches in no mouse.
- **fig4a-transient-fsd-reduced**: not reproduced → partially reproduced. The drop is over 80% only in boxes placed on the same blood-flow maps being tested. The box placed on the slow-dynamics maps fails, and across the field the drop is 66–76%.
- **fig4b-transient-ssd-falls-then-recovers**: reproduced → partially reproduced. The one-half reading passes at 0.0995 against a 0.1 cut-off, and that rests on the 5-h shift. The two maps disagree on that shift, which barely raises the correlation (0.259 to 0.267). Unregistered the ratio is 0.138, and the three-quarters reading fails.

The other 18 outcomes are unchanged.

**What I changed or added:**
- **Core box (problem 1)**: I revised the assumption. The box now sits where both rates fell most, since the paper averages both over one box per mouse. The two single-rate placements and three box sizes are variants, and the fixed 160-px edge limit is gone. The notebook draws the boxes on the 48-h and 1-h maps and marks the minimum with no edge limit. Some outcomes now rest closely on the box:
  - fig3d: the main mean is 0.453 against a lower bound of 0.45; 7 of 9 boxes pass.
  - fig4d: one variant box of nine gives both values.
- **Mouse choice (problem 2)**: sub-001 and sub-002 are different animals. Their baseline vessel patterns correlate at 0.095, against 0.083 and 0.106 with the male. I kept sub-001 as a weakly supported assumption and say where sub-002 differs: fig3b fails in 7 of 9 boxes and fig3d in all.
- **Masks (problems 3 and 8)**: vessel thresholds at the 85th and 95th percentiles, plus a mask drawn on beta', so the 1/tau_c1 half of fig2a is no longer true by construction. I also ran the field-mean beta' reading of fig2c on a grid of every 16th pixel.
- **Registration (problems 4 and 7)**: the notebook now prints the shift from each map alone, the correlation before and after each shift, overlays, and ROI ratios on the unregistered maps. The overlays show that no single shift aligns the field at some time points; I updated that finding.
- **The three 1.5-h maps (problem 5)**: every attribute is printed. The files store no acquisition time or description, so their order is only the stored order.
- **Fits (problem 6)**: added a discussion of beta 0.6992 against 0.72 and of the SSD refit difference. That difference is a new minor finding, appended at the end so existing finding numbers are unchanged.
- **Problem 9**: no change, since ratios there are about 2.
- **Questions for a reader**: two in `questions/liu-2025.yaml`, on fig4-reperfusion's "first measurement after release" and on fig4a's "widespread".
- I also updated the notebook header and summary, the entry README and the runtime in `entry.yaml` (now 8 minutes).

**What I did not do:**
- I did not add a question for the header's 21-week female. The claims file quotes the paper correctly, so it is a mismatch with the data, and it is already in the subject-mapping finding.
- No `findings` review was recorded, because the record has no finding rated critical.
