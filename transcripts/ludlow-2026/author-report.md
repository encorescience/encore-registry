I finished steps 1 to 6 of the Author section, ending with the handover. The entry checks with 0 errors and the notebook runs cleanly from a fresh environment in about 11 minutes. Nothing is committed.

The dataset is pinned to version 0.260521.0237. The paper names no version, and this is the only published one; it is identical to the draft.

**(1) Outcomes**

| Claim | Outcome |
|---|---|
| fig1ij-stroke-amplitude-asymmetry | partially reproduced: the upper wing's stroke falls in all 16 movies (−35°, p = 3e-5); the lower wing's rise (+6.6°) is not significant (p = 0.25) |
| fig1lm-wing-pitch-changes | reproduced |
| fig1n, fig1o, fig1pq (inhibition leaves the changes unchanged) | partially reproduced: no difference found, but b1 and b2 are not in the dataset |
| figs1-2-controller-gains-unchanged | partially reproduced: no difference, b1 and b2 missing; gains are close to Beatus et al. (2015) |
| fig2abc-i1-activation | reproduced |
| fig2def-i2-activation | partially reproduced: body pitch does not fall significantly |
| fig2ghi-b3-inhibition | reproduced, under the onset-to-40 ms body-pitch reading only |
| fig2s1-no-effect-other-manipulations | not reproduced: i2 inhibition raises stroke amplitude (+2.1°, corrected p = 0.025); no b3 activation files |
| fig2jk-two-functional-groups | partially reproduced |
| fig3de, fig3f, fig3s2 | reproduced (fig3s2 only on the average wingbeats with the 5e-10 N·m rule) |
| fig3hj-stroke-amplitude-drives-z-torque | not reproduced: upper wing pitch gives z torque that is not "little" |
| fig4cf-i1-unilateral-torques | not reproduced: stroke gives more roll torque than wing pitch, the reverse of the claim |
| fig4gj-i2-unilateral-torques | reproduced |
| fig4kp-stroke-increase-torques | partially reproduced: b3 only, ratio 4.30 under a single combination of readings |
| fig5c, fig5d (BANC connectome) | blocked, `not_runnable`: no version named, and access needs a CAVE/Codex token this run lacks |

**(2) The dataset, assumptions and questions**

Two findings are rated critical:
- **i1 and i2 inhibition overlap.** All 21 i1 roll-perturbation movies are identical copies of i2 movies, and one i2 movie is also filed as b3. So i1 inhibition is never tested on data of its own.
- **i2 activation is filed twice.** All 47 i2 activation movies are identical copies of movies filed as CsChrimson controls. Their data show the activation effect (stroke −28.5°, against −4.0° to +1.7° in every other control experiment), so they are i2 flights. I excluded them from the control and showed the other control readings as well.

Findings rated major:
- Nothing in the files marks the magnetic roll perturbation. I identified those movies by their body roll (median excursion above 10° per experiment).
- The sign of the roll angle is undocumented and opposite to the paper's code. I established this by comparing the model's roll torque with the measured roll acceleration (Spearman −0.69 over 251 wingbeats). It decides which wing counts as "upper".
- The files cover only −10 to 40 ms around LED onset. So the pre-stimulus period has one or two wingbeats instead of four, and every window that runs to 45 or 50 ms is cut at 40.
- The optogenetic series is a constant 0.232 W, with the light shown as already on before onset. All files say 625 nm, including the GtACR1 ones, which used a 565 nm LED.
- The b3 activation data are missing, and several group counts are far from the paper's (for example i1 activation 62 against 119).

Minor findings: the control line is misspelled "SS010162", one experiment is dated 2014, and there is no centre-of-mass track.

Assumption: one single-movie experiment (Expr_213, 7° of roll) is counted as a perturbation movie. With that choice the free-flight counts match the paper's exactly (34 and 139).

Questions for the paper's authors are recorded as a `methods_unavailable` finding: the stroke-amplitude definition, how the Kruskal-Wallis test was applied, the time point for body angles, which movies were used in Figures 3 and 4, and the wing area. On the area: the Methods' ellipse gives 0.5 times the fly's weight, the code's formula 1.9 times. I also recorded a `paper_inconsistency`: the Methods cite Figure 1 panels R to V, which do not exist, and the control counts in Figure 2 conflict. I asked a reader nothing.

**(3) Where the protocol was unclear**
1. Step 1.3 compares the pinned version with "the newest published one", which does not fit a dataset with only one published version. I noted that the version is identical to the draft.
2. Step 2 does not say what to do when a sign convention can only be established through a model. I used the code's own geometry against the measured kinematics and recorded the result as a finding.
3. The protocol has no rule for duplicates when the data themselves show which copy is right. For the i2 activation movies I followed the phenotype. Where the data could not tell (the inhibition duplicates), I ran every assignment.
4. Under data `elsewhere`, the protocol does not cover a public dataset that needs account credentials and has no version. I blocked those claims as `not_runnable`.
5. `tools/entry.py handover` needs `nbformat`, which is not installed by default. I ran it through `uv run --with nbformat`.

**(4) Runtime and failures**
The full notebook run takes 654 s, 445 s of it streaming the files; peak memory is 0.42 GB. The first full run failed with HTTP 403 when resolving the file download address; I switched to the S3 address in each file's metadata. During development I found and fixed a bug in averaging wingbeats (left and right stroke signs cancelled out) before writing any outcome.

Files are in `entries/ludlow-2026/`:
- `reproduce_ludlow_2026.ipynb`
- `roll.py`
- `README.md`
- `entry.yaml`
- `requirements.in`
- `requirements.lock.txt`

The record is `attempts/ludlow-2026-01.yaml`, and the verifier's package is in `executed/ludlow-2026/handover/`.
