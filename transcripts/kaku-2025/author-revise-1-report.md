I've worked through all 13 points in the verifier's report. The entry re-ran cleanly in 39 minutes, `entry.py check` reports 0 errors, and nothing is committed.

## Changes in outcomes
The 48 claims now stand at 14 reproduced, 7 partially reproduced, 5 not reproduced and 22 blocked.

- **fig2f (breathing-unit locations): blocked → reproduced.** As the verifier asked, the extents of AMB, IRN and NTS now come from the Allen CCF 2017 annotation volume, not from the units labelled AMB. The file is checked by MD5 and listed under `inputs`. The files' region labels match the volume at 96.4% of unit positions. Near the preBötzinger complex there are now 27–30 units, 12 of them breathing-tuned (p ≤ 2e-6 under every reading).
- **ed8bc (inspiration phase): blocked → reproduced.** With the new extent, 11 units qualify; 73–82% prefer inspiration (Rayleigh p ≈ 3e-6).
- **fig2h (swallow-unit locations): not → partially reproduced.** The region above AMB is now significant too, so 3 of 5 regions pass at both distances.
- **ed1 (simulation models): blocked → partially reproduced, resting on an assumption.** I ran both simulations:
  - The breathing-driven model fails as the claim says: its difference is 0 ms in every simulated session.
  - The licking-driven model gives no value on either of the claims file's peak measures, so that half can't be judged.
  - A variant using medians in place of peaks finds both models with positive differences, smaller than the data's.
- **fig4d, both fig4g claims, fig4h: → blocked (data missing).** I agree with the verifier: Extended Data Fig 12c places the 43 simultaneous recordings in the cued task, which the dandiset doesn't hold. The stand-in results from the dandiset's sessions are still reported.
- **fig4f: blocked → reproduced, and fig4e stays reproduced.** Both are now judged over all sessions, the reading the paper's code uses, and both are positive under every unit selection. This rests on my reading that "which recordings" is a choice of subset under the claims file's rules, which I've asked a reader to confirm. On the stand-in recordings, the simultaneous-recordings reading gives p = 0.13 and 0.2.
- **ed7 (GLM): blocked → blocked (too large).** I timed it in the notebook: about 10.6 hours, against the one-hour notebook limit.
- **fig3b: reason changed to data missing.** fig3a stays blocked as `other`, because the check tool doesn't allow `data_missing` for a claim whose data are marked as held elsewhere.

## Kept despite the verifier's disagreement
- **region-spike-rates stays partially reproduced** (the verifier says not reproduced). The claimed ordering holds and two of the three means match; only the vestibular-nucleus mean is low. The disagreement is recorded.

## Added
- **Airflow-to-video clock check:** airflow and video match trial by trial in all 22 sessions checked. The lick-locked airflow dip falls at a consistent latency (median 45 ms), so no session has its own offset, but an offset shared by every session can't be ruled out.
- **Chance level for fig1f:** inspirations land inside a tongue protrusion 26% of the time, against 41% at random times in the same bouts. Protrusion durations are also shown.
- **Cycle-1 breakdown for fig1l:** 14% of events have a cycle 1 over 1/3 s. Every variant stays significant, so the outcome holds.
- **New data finding (minor):** in mice DL028–DL035, about half of tongue-detection intervals are under 50 ms. None of these mice' sessions yields 20 swallows.
- **Smaller additions:** a test showing that the paper's own significance scheme marks untuned units as tuned; a fibre-tract variant of the unit counts; a corrected reason for ed8i (the left/right sign of the 3D tracking isn't documented); the paper-code lines behind three ported functions; the 2D protrusion measure in ed8e stated as an assumption; and two new questions for the paper's authors.
- **Questions for a reader** in `questions/kaku-2025.yaml`: the time window in the ed1bc claim, and where the simultaneous recordings come from (including the subset question above).
- **Round 1 recorded** under `verifications`, with responses for all 48 claims.

## Not done
- **ed8i stays blocked:** the files don't say which direction is the mouse's left, so ipsilateral can't be told from contralateral.
- **Tongue-detection flicker:** I added the diagnostics but no debounced variant of the swallow detector. The paper's code doesn't debounce.
- **Run-to-run differences:** the verifier's re-run gave slightly different numbers from mine (for example 70 vs 71 sessions for fig1g). My runs on this machine repeat exactly, so I used the new numbers throughout and didn't investigate further.
- **Annotation volume source:** it is fetched from the Allen Institute's "current-release" path, which has no DOI, so I pinned it by MD5 and recorded it that way under `inputs`.
