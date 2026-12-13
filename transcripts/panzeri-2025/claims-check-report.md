The checker reports `claims/panzeri-2025.yaml: 45 claims, 45 quotes, 86 statistical values, 0 problems`. That was the result both before and after my edits. Nothing is committed.

**Changes, by claim**
- **M3 header, fig1f-early-reward-rate-drop, fig1f-late-rehab-recovers, fig1g-late-accuracy-rehab:** I removed model reading (b), which used post-stroke sessions with the pre-stroke median subtracted. The legends count n=163 sessions, which includes the 61 pre-stroke sessions, and no passage says these values are baseline-subtracted. The per-session model on raw values is now the only reading.
- **fig1i-early-feature-correlations, fig1i-late-only-rotation:** The legend says "all data is normalized per-mouse by subtracting the pre-stroke baseline median". The Methods and legends rank above the code, so the normalized reward rate is now the main reading. The code's raw performance (sessions above 5% only) is kept as a variant that does not decide the outcome.
- **fig2e-rehab-sensorimotor-maps:** The statement now says "compared with Sham or Stroke mice, particularly in the late phase", as the paper does. The criterion now explains why the late Rehab minus Stroke contrast is the one tested, using Table S1.
- **figs3-matched-grasps:** The criterion kept grasps "at or below" the median distance. The Methods say "below", so I changed it.
- **figs5-overall-density-unchanged:** For Figure S5C, the Results say brainstem and the legend says "brain". Both readings are now named.
- **fig5-contralesional-nuclei-not-increased:** The criterion allowed one of the seven nuclei to be increased and left two increases undecided. The paper names all seven as reduced or unchanged. It is now: reproduced when none is increased, partial for one or two, not reproduced for three or more.
- **fig6gh-laminar-sprouting:** The criterion required laminae IV–V "or" VI–VII. The text says sprouting was prominent in both, so both are now required for reproduced and one is enough for partial.
- **fig6e-segment-sprouting-uncorrelated:** I added a note that the Discussion says this correlation was negative, which contradicts the Results. The Results are followed.

All quotes, p-values, intervals and tolerances check out. The Table S1 readings for the mislabelled contrasts (fig1h finger bend, fig2d late ipsilesional M1, fig4b) also hold.

**Still open (recorded under `checks`)**
- I did not reopen the linked code repository. The code details in the file are taken from the first reader's record.
- The R model formula and the ΔF/F equations are images missing from the text, and the main-text PDF is not in `paper/`.
- fig3b, fig3d and fig5e use thresholds and summaries the paper does not define. Each criterion says so.
- Histology group sizes differ between legends (Stroke n=7 in one figure, n=9 in others). The brainstem means are printed as "± 0.0", so their tolerances are 10% of the value.

**Ready:** yes. The last check entry has `ready: true`.

`git status` shows untracked dotfiles plus `.idea`, `.vscode` and `scripts` in the repo root that I did not create. I left them alone.
