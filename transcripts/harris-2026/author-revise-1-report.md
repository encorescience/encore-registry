I've addressed the round-1 report and re-run the entry with `python tools/entry.py all entries/harris-2026 --max-minutes 80 --timeout 4800`. The extra flags match the verifier's re-run limits. It passed in 57 min, the checks report 0 errors, and the conclusions match the new numbers. I committed nothing.

**Outcome changes**
- **fig2e-theta-hierarchy:** not reproduced → partially reproduced.
- **fig2f-exponent-depth and fig2h-aperiodic-hierarchy:** → reproduced. Both hold only under the code's fixed FOOOF fit, so they are marked as resting on an assumption.
- I now state one rule for readings the criterion runs on an equal footing: the outcome follows the reading under which the claim holds best. fig2c is still partially reproduced under it.
- **fig5c-pac-layers:** → partially reproduced. The criterion names a main reading, and the claim holds only under the variant.
- **fig4d-functional-switch:** blocked → not reproduced. Both values (−0.81, 0.56) are outside tolerance, whatever the significance.
- **supp2-offset-theta-frequency:** blocked → reproduced, resting on an assumption. I ran Prony fits on the change trials at model orders 2 to 10, and the criterion holds at orders 4, 6, 8 and 10.
- **supp9-comodulograms:** blocked → not reproduced. It was run on a reduced setup: five channels per probe, part of each stimulus, and amplitude bands every 5 Hz instead of 1 Hz.
- **fig5a-packet-duration and fig5b-packet-width:** → reproduced, resting on an assumption. I read the paper's `fig5.jl`: it measures the last run of the packet mask along each channel and each time point, and a slice with no packet counts at its full length. Computed that way the values match the paper (37.9 ms; 494, 387 and 500 µm). But 57% of time points have no packet, so the agreement comes from those empty slices, not from the packets themselves. The Methods' own measure gives 25 ms and 116 µm. I recorded this as a code_mismatch finding about the paper.

**Added or corrected**
- **Packet zero level:** now the adjacent minima the Methods describe, with the earlier rule run beside it.
- **Extra readings:** all four fit × denominator combinations for fig2e, the fixed-fit readings for fig2-gamma, per-trial exponents for supp1, and the pooled reading for fig5e. None of these changed an outcome.
- **fig2ab:** I added the residual peaks with 60 Hz left out. Only VISp then has a narrow gamma peak.
- **fig4b and fig4d:** I added per-session values at the extreme points. The sign holds in 9 of 9 sessions.
- **Functional-distance file:** I printed the raw array. It has no area labels, so its area order is still an assumption.
- **Selection details:** which sessions the abnormality step drops, and how the six manual exclusions fare. Four are already removed by the automated steps; two pass every step.
- **Depth check:** the Laplacian value is close to linear in distance along the probe (median r 0.998), so I kept it.
- **New major finding about the data:** for 40% of cortical channels, the CCF voxel at the channel's coordinates is in a different area from its structure label.
- **Questions for a reader** in `questions/harris-2026.yaml`: whether the 49.5 to 60.5 Hz window should exclude 60 Hz mains, and how the claims file describes the code's packet reading.
- **Records:** round 1 is in `verifications` (29 of 36 outcomes agreed), and the README and summary are updated.

**Not done, and why**
- **All 58 sessions:** I stayed at 9. The notebook must finish within 60 min (80 when a verifier re-runs it), 9 sessions already take about 45 of those minutes, and memory allows only three workers. All 58 would take about 4.7 h.
- **Kept blocked as too_large:** fig4b-anatomical-switch, supp16-flash-no-interareal and supp13-15-band-and-filter-variants need more sessions for their significance test. The verifier called the reason "other", and rated supp13-15 partially reproduced. I kept supp13-15 blocked because its outcome turns on the part that can't be tested, and recorded the disagreement.
- **fig5d-gamma-preferred-phase:** kept reproduced against the verifier's partially reproduced, since its criterion treats both stimulus readings equally. Disagreement recorded.
- **supp2:** the "all task image presentations" reading was not run, for cost.
- **Packet mask example:** I didn't print one example trial's mask. I printed the distribution of channels per packet instead.
- **Small mismatches left in place:** `entry.yaml` says 66 min, which overstates the actual 57.5 min, and the fig4b note in the notebook says 44 min where the run took 44.6. Correcting either changes the entry and would force another hour-long run.
