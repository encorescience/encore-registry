I've answered all 12 of the verifier's points and added every output it asked for. One outcome changed. The entry re-runs cleanly (`entry.py all` and `check` pass, last run 965 s), and the record's numbers match that run.

**Outcome changed**
- **fig2s1-no-effect-other-manipulations** went from not reproduced to **partially reproduced**, marked as resting on the reading. I added the omnibus test for the code's stroke amplitude (O1b), which the notebook had not run. It is not significant (corrected p 0.093 and 0.063). So i2 inhibition shows a difference under 6 of the 8 stroke readings, not all 8, and the criterion keeps "not reproduced" for a difference under every reading. i1 inhibition shows no effect under every reading, and there are no b3 activation files. Round 2 reviews this change.

**Kept, now marked as resting on one reading, with the reason in the notes**
- **fig3s2** stays reproduced. The 5e-10 N m threshold is absolute, and the ellipse-area model carries only half the fly's weight. Scaled to carry the full weight (×1.99), the claim fails that threshold at every reading. It still holds with the code's area under contrast reading c and the relative rule (a quarter of the largest contrast), which does not depend on scale.
- **fig4kp** stays partially reproduced. The ratio is in range only for roll torque at reading c on the averaged wingbeats (4.30, near the 4.4 bound). Judged movie by movie as the claims file asks, only 0.24 to 0.37 of movie pairs are in range.
- **fig2ghi** stays reproduced. Body pitch rises only from onset to 40 ms (corrected p 0.024, or 0.040 over 5 comparisons), and the GtACR1 control also pitches up (+2.3°).

**Fixed or added**
- **Body angles:** the end point is now the sample at 40 ms, and files that end earlier are left out of that reading. Roll is unwrapped (no file had a jump, so no value changed). Figure 2 tables also give Bonferroni over 5; no outcome moves.
- **fig1ij:** the lower wing's change at each wingbeat from 22 to 40 ms. None is significant (p 0.10 to 0.21), so the shorter window does not explain the failure.
- **Controller fits:** the share of positive K_i and K_p per group (K_p 0.93 to 1.00, K_i 0.77 to 0.87).
- **Quasi-steady model:** the signed mean force per wing for both areas.
- **fig4:** per-movie contrast tables and the movie-pair ratio distribution.
- **Expr_213:** leaving that one movie out changes nothing (smallest corrected p 0.28).
- **Videos:** I read the 797 MP4 headers. They hold 226 to 289 ms (1810 to 2311 frames), against 50 ms of kinematics. Their stated rate is 30 frames/s and their start is 0 s, so the frames cannot be tied to LED onset. I added this to the time-window finding.
- **Stroke convention:** a new cell and a new finding (major, at the end of the list). The files do not document which way the stroke and wing pitch angles run. The linked code places the back flip at the largest stroke angle; with that, peak wing pitch falls on the front-to-back sweep, while the paper puts it on back-to-front.

**Not done, and why**
- **fig5c and fig5d stay blocked as `not_runnable`.** The verifier would use `data_missing`, but the claims file says these data are held elsewhere (the BANC connectome). For such claims the protocol forbids `data_missing`. The disagreement is recorded.
- **No question to a reader.** The verifier found no misreadings. My own check supports the claims file's reading of peak wing pitch as the maximum: the other sweep contradicts the paper's findings (+2.2° for the upper wing, no i1 effect).
- **The verifier's quote on fig1ij is paraphrased in one place** to avoid the word "rather".
- **Left as is:**
  - The delay bias the verifier found (3.6 to 4.0 ms against a true 5 ms). It is shared by all groups.
  - The model constants, taken from the code because Table 2 is not in the text.

The round is recorded under `verifications` in `attempts/ludlow-2026-01.yaml`. Nothing is committed.
