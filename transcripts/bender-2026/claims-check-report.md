**Checker:** `claims/bender-2026.yaml: 20 claims, 20 quotes, 6 statistical values, 0 problems`

**Ready:** yes. `claims/bender-2026.yaml` has a `checks` entry dated 2026-12-26 with `ready: true`. No claim ids, expected values or quotes changed, and nothing was committed.

**Changes, by claim**
- **`fig3-bidirectional-single-electrode`** (three changes to the criterion)
  - One reading required every trial to fall below 60% before the perturbation. The paper itself reports two gain 2 trials that had not reached the zone by then, so this part is now read as more than half of the trials.
  - The switch back to stimulation is now looked for on the ramp down (420 to 720 s), as the Figure 3 legend says. Later switches are reported but not counted.
  - The comparison with the trials without control is now marked as an assumption, because the paper does not make it in numbers.
- **`fig5a-no-control-trajectory`** (two changes to the criterion)
  - It borrowed 100% heart rate readings that need a controller start or a setpoint, which these trials lack. Readings that fit them are now named.
  - The Figure 5 legend's "10-frequency sweep" conflicts with the 1 to 30 Hz sweep in the Methods. This is now stated, with the Methods taking precedence.
- **`fig4-stimulation-sensitivity`**: added that the frequency steps use the amplitude of maximal effect, from the Methods.
- **`calibration-linear-fits`**: the statement now follows the paper's "generally good fits".
- **Header**
  - The largest SD is now described as nearly as large as its mean (50.7 against 54.4 s), not as large.
  - The new open details of `fig5a-no-control-trajectory` are listed.
  - Two remarks without a claim are listed with the reason, and the gain 5 conclusion is noted as resting on the fig6, fig7 and fig8 claims.

The main findings all have claims, and none comes from outside the paper.

**Still open**
- The paper does not settle the heart rate signal used for analysis, the 100% window, how oscillations are counted, or which category wins when a trial fits two. The criteria name the readings.
- The paper gives no measure for `discussion-slow-block-to-stimulation` or `discussion-onset-no-impact`. Both may end up blocked as `methods_underspecified`.
- No PDF was supplied, so I could not check the figures.
- I did not recheck the header's notes on the COSMIIC repositories and the archive's protocol, which come from outside the paper.
