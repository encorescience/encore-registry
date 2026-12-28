**Verifier report, round 2: mackevicius-2020-01**

The claims file has 23 claims and the attempt record has 23 outcomes, one per claim. My round-1 header said "21 claims; tests 16, blocks 5". That was my miscount: it should have said 23 claims, 18 tested and 5 blocked.

### 1. Outcomes

I agree with all 23 stated outcomes. Where an outcome rests on something that needs comment, it is listed below.

- **figs4-no-offset-response (partially_reproduced).** I gave this as reproduced in round 1; I now agree with partially reproduced.
  - Under the claim's own seed the count is 1 (row 54), and the tolerance of 0.2 admits only 2.
  - The other four seeds give 2 (cell 76), and the record marks the outcome as `seed_sensitive`.
  - The criterion names no partial outcome. The author applies the protocol's "holds in part", as for methods-isolate-vs-raised, and that is consistent.
- **overlap-singing-and-tutoring** and **fig5-tutor-dips** are also seed-sensitive, and are marked so.
  - In overlap, the code's reading at 3 of the 4 other seeds meets every count and mean (cell 73).
  - In the dips, the other seeds give 7 dips (cell 70), which would fail the counts.
- **fig3cd-nif-earlier-tighter-than-hvc (reproduced, assumed: true).** The outcome follows the criterion's mechanical rule: 16 of 16 combinations for sets (a) and (b) (cell 49). The assumption is stated, but it is only partly reasonable:
  - **Protosyllable margin.** In the protosyllable stage, "earlier" rests on medians of −11 against −10 ms, with 9 NIf units. That is 1 ms, inside one smoothing-induced bin, which is weak support for "much earlier".
  - **Choice of spike event.** HVC spikes are "the first event of each dbase". Cell 48 shows that this event is often a `(Raw)` or `HanningHighPass` detector, and nothing checks that it is the sorted unit and not a threshold crossing. Multi-unit events would widen the HVC interquartile ranges, which favours the claim.
  - **Neuron set.** The HVC set (39/137/570) is not Fig. 3d's (19/104/814). All three am-3 types (HVC-RA, HVC-X and HVCp) are pooled.
  - **Stage definitions.** NIf stage is by age, while HVC stage is by song. The record states this mismatch.
- **fig4-singing-syllable-selectivity (assumed: true).** The code's set is a third reading beside the criterion's (a) and (b), neither of which gives 8 units. It is the only selection that gives 8 units from 2 birds, so the assumption is stated and reasonable.
- **fig8a-combined-model-chain-splitting (assumed: true).** The split rule is set by the author and stated. The claim holds on the shipped NIf output in 6 of 6 seeds, and on the README path in 2 of 5 runs (cell 7, models notebook). Partially reproduced is fair.
- **fig9-model-failure-modes.** The record does not mark this `assumed`, but the three kinds are defined by the author on the code's rule (cell 13). It should arguably carry `assumed: true`. The outcome holds regardless.
- **model-ensemble-formation-success** and **fig8bc-model-syllable-durations.** I agree with both. In fig8bc, the Fig. 8c part holds only when readouts that never fall silent are counted as lasting the window, and the Fig. 8b part fails at 50 ms with the code's seed (cell 11).

### 2. Sentences not supported by the printed outputs

- **README:** "syllable locking with true and displaced onsets (54 against 4 units)". Cell 19 prints "52 ; with onsets displaced by +300 ms: 2 of 89"; the README figure is a stale pre-fix number.
- **README:** the models notebook "takes about 15 minutes". Models cell 18 prints 1383 s, about 23 minutes.
- **Attempt record, finding 10** (methods_unavailable, isolate against raised): "Fisher's test on the song-locked fractions (17/21 against 37/68) gives p = 0.040 and a t-test on their latencies p = 0.006". Cell 55 prints 35/68, Fisher p = 0.0221 and t-test p = 0.0070. These are pre-float64 numbers.
- **Cell 71, and the record's fig5-tutor-dips notes:** "The rate changes do not match under any baseline: the dips average -6.0, -6.4 or -9.3 Hz (against -7 +- 0.7)". The −6.4 Hz of baseline (b) is inside −7 ± 0.7 (cell 70). Only the increase fails under every baseline. The outcome is unaffected.
- **Record, fig5-tutor-locked-neurons:** "the one unit that differs (row 23) is near the threshold". Cell 21 prints the p-values only for the dip mismatches (an empty frame); row 23's p for an increase is never printed.
- **Record, fig6d-example-neuron-tutoring:** "The criterion picks row 60, the unit Figure6_revised.m plots". The claims file's criterion picks the selective neuron with n nearest 351 and F nearest 8.5; it does not name the code's unit. Row 60 is still the nearest by cell 82's distance (0.690 against row 7's 0.693), so the outcome stands.
- **Cell 21 contradicts itself.**
  - It first prints "units differing by > 1 ms: 18" (singing) and "15" (tutoring).
  - It then lists only 12 and 8 such units.
  - The record's "SONGLAT differs … for 4 locked units, none a projector" (fig2e-projector-latencies) comes from the shorter list, so it cannot be confirmed to be complete.

Everything else checks against the outputs: the other "**Result:**" cells, the Summary (cell 84, and models cell 17), and the record's other notes and responses.

**My round-1 reasons in the record.** The record holds them nearly word for word, with my numbered problems attached to each claim. They are accurate, including figs4 as "reproduced, agrees: false" and the model claims as "blocked, agrees: false".

### 3. Round-1 points

**Resolved:**

| Point | How it was resolved |
|---|---|
| 1 (float32 controls) | `nif.py:292` now stores float64, with ties counted (l. 332, 369–370); every test was rerun. |
| 2 (fig3c smoothing) | Now judged under box19, so partially reproduced. |
| 3 (fig3cd block) | Now tested on am-3. |
| 4 (model claims blocked) | Ported and tested. |
| 5 | The a-50 rows are marked as the code's window (cell 39). |
| 6 | Each group is now locked from its own window (cells 42 and 45). |
| 8, 9 | Put to a reader. |
| 10 | Acknowledged; it does not affect a conclusion. |
| Section C items | All addressed: latency rows printed with lock status (cell 21), fig3c and overlap recomputed with the spreadsheet latencies, fig6d variants printed (cell 82), raster lines quoted (cell 25), am-3 opened. |

Point 7 (the half-bin offset of the even-length kernels) is unchanged in `nif.py:269–274`. It still does not affect a conclusion, because box19 decides.

**Still open, bearing on a conclusion:**

- **fig3cd:** the HVC spike event is unverified, and the protosyllable margin is 1 ms (see section 1).
- **Possible duplicate units:** cell 13 prints the analysed row pairs [52, 53] and [296, 297], which share bird, day, folder and electrode. Only exact spike-train identity was tested. Nothing checks spike-time overlap or whether both members enter the same count, so a double-counted unit cannot be excluded.
- **Row 23:** where its tutoring p lies (cell 21) bears on overlap and on the 50-against-51 count.

### 4. Critical findings

None of the attempt record's findings is rated `critical`.

- Findings 1–5 are rated `minor`, and I agree with that rating: each is either evident from the files or easy to work around.
- Findings 6–12 are paper findings with no severity.

Two data observations appear only in the notes and have no finding:

- **am-3 neuron list:** one neuron (to3563 HVCp-1) is listed twice, with one file. This is minor.
- **Row pairs 52/53 and 296/297 (cell 13):** they have not been checked. If either pair turned out to be one unit deposited twice, that would be a critical finding.
