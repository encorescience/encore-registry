I re-ran the entry and answered every point in the round-2 report. No outcome changed: I kept both verified outcomes, proposed one change for a third round, and recorded one disagreement. `python tools/entry.py check` gives 0 errors, the record passes the schema, and the final run took 41.5 minutes.

**Why the text didn't match the outputs.** The text was not written from a different code version. Three fresh runs in this session agree with each other exactly, apart from timings, and each prints the numbers the text already gave. For example, fig1g gives 71 sessions, 22.0 ms, p = 0.00045, and the tuned counts are 3,521 / 1,007 / 179. The copy the verifier read came from an earlier run of the same code, seeds and dataset version, and it differs slightly (70 sessions, 21.7 ms; 3,522 / 1,004 / 178). I did not find the cause. Every outcome is the same under both runs, and the notebook summary, the README and the round-2 responses now say all this.

**Outcomes**
- **ed1-unidirectional-models-fail:** kept as partially_reproduced (assumed), with a change to blocked (`methods_underspecified`) written under `proposed`. A new notebook cell runs the licking model under five readings of the Methods' "empirically observed range":
  - Under the 95% range used so far, 74.6% of licks keep an inspiration and sessions have a median of 280 two-lick cycles. Even so, the code's peak finder gives no value.
  - Under the full range there are no two-lick cycles, so neither measure gives a value.
  - Under mean ± SD and the interquartile range, the model gives a positive, significant Fig 1g difference (+17.6 ms, p = 4.1e-40; +19.4 ms, p = 4.1e-83). That contradicts the claim.

  The result therefore depends on a reading the Methods don't settle. The notes, the conclusion and the deviation say so, including that the 95% assumption leaves the licking model without a value.
- **region-spike-rates:** kept as partially_reproduced and the disagreement recorded again. Two of three means are within tolerance and the ordering holds, but vestibular nuclei (VNC) is 27.3 against 38 ± 3.8. The verifier itself called this a judgement call.

**Other changes**
- **fig4e and fig4f:** both are now marked `assumed: true`. A new deviation states the O2 reading and its conflict with "under all readings"; that conflict is already a question for a reader.
- **ed7:** the record now gives this run's timing (0.44 s and 0.72 s per fit, about 11.3 h in all) and the earlier run's 20 h. The conclusion gives approximate figures, so it can't drift from the printed timing, and the header now says "more than 10 h".
- **Airflow–video clock:** the notes for fig1f-inspiration and the licking mode switch now say that an offset shared by all sessions cannot be excluded.
- **Finding 1:** it now says the computed rates follow `avg_firing_rate` but run about 7% higher, with the four values. It stays critical; the verifier agreed with that rating, and this is recorded under the round's `findings`.
- **README and entry.yaml:** the runtime is corrected to 30–47 min for the data pass and 42–62 min for the whole notebook, and `runtime_minutes` is now 50.
- **Round 2 record:** added under `verifications`, covering all 48 claims and finding 1, with the verifier's reasons in its own words and my responses.

**Not done**
- **Tongue flicker (point 4):** documented but not corrected. Merging brief detections would be a method the paper's code doesn't use.
- **Shared airflow–video offset (point 3):** it can't be tested, because the files hold no event common to both streams.
- **Questions file:** no new question added. The claims-file issues the verifier raised are already with a reader.
- **Verifier's point 8 on fig2h:** the verifier said fig2h rests on V3 (a). It doesn't, because swallow modulation doesn't use the licking or breathing tuning, and the response says so.

Nothing is committed.
