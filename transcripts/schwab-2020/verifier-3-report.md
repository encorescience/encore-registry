# Round 3: review of the five proposed changes of outcome

**I agree with all five.** The record holds 47 outcomes, five with a `proposed` entry: 28 reproduced, 10 partially reproduced, 8 not reproduced and 1 blocked. If all five are accepted, this becomes 30, 11, 5 and 1.

"u[n]" is a cell of `units_and_responses.ipynb`. "R" is the current main reading. "R window" is the proposed one: the deposit's ISI construction with the 700 ms trend of the Methods.

| Claim | Proposed | Agree | Different outcome | Reason |
|---|---|---|---|---|
| `increases-most-common` | reproduced | yes | – | Values are 47.6, 63.4, 61.2 and 67.1%, against lower limits of 43.8, 58.8, 55.4 and 61.9% (u[58]). Increase only is the most common form in both areas. Increases outnumber decreases (583 against 333, p = 1.5e-16; each area p < 1e-6). No value is near a limit, and the outcome holds with either cue reading, either outlier reading and the longer trend (u[122]). |
| `increases-nominally-more-in-vla` | partially reproduced | yes | – | The share is 330 of 539 (61.2%) in GPi and 253 of 377 (67.1%) in VLa, p = 0.0685 (u[61]); I recomputed this p from the counts. It is higher in VLa without significance, which the criterion calls partial. It is close to reproduced: outliers per direction give p = 0.042 (my calculation from the counts in u[122]). |
| `figs6b-form-consistent-across-directions` | reproduced | yes | – | With four forms, 123 of 192 GPi units (64.1%, limit 63.9%) and 112 of 157 VLa units (71.3%, limit 70.2%), both p < 1e-11 (u[76]). One fewer GPi unit on the diagonal would fail this reading. With three forms GPi is 67.7% and VLa 71.3%, also within tolerance, and the claims file lets either reading count. |
| `figs8df-ten-percent-latencies` | partially reproduced | yes | – | VLa leads by 42.0, 73.0 and 4.0 ms, with p = 0.0015, 8e-8 and 0.49 (u[105]). Partial needs all three leads and the first two tests, and both hold. It is not reproduced because 73.0 and 4.0 ms are outside tolerance; 42.0 ms and the shift of -15.0 ms are inside. |
| `figs9-latency-magnitude` | partially reproduced | yes | – | VLa decreases give rho = -0.409 (p = 2e-6). VLa increases give -0.111 (p = 0.077), and neither GPi correlation is significant (p = 0.76 and 0.16) (u[109]). The VLa part holds for one sign, which is partial as written. This is the weakest in substance (see below). |

## The choice all five rest on

**The numbers derive from the data.**
- `window_functions` in `schwab.py` is applied to the spike times and trials of 000947, so this is still a result from the recordings, as the claims file requires.
- `judge` in u[122] applies the five criteria as written. Its outcomes agree with the values printed in u[58], u[61], u[76], u[105] and u[109].

**The rule is supported by evidence other than the outcomes (u[22], u[11]).**
- Run on the deposit's own spike times, it returns the stored ISI functions at median r = 1.00000.
- It reproduces their fall at the window edges: 0.82 and 0.80 in the deposit, 0.82 and 0.80 from 000947. The whole spike train gives 1.01 and 0.92.
- Against the stored functions, 98.0% of the 000947 functions reach r > 0.9, compared with 65.2% for the whole train.
- This resolves my round-2 objection that the variant was not the deposit's method.

**I find no sign that it was chosen to reach the results.**
- The author discloses that the results were known before the change was proposed. The outputs cannot show the order of the work, but the match between functions stands without it.
- The author did not take the most favourable option. Adding the deposit's longer trend would also make `increases-nominally-more-in-vla`, `directional-units`, `fig3c-vla-decr-lead-gpi-incr` and `figs9-latency-magnitude` reproduced (u[122]).
- Keeping the 700 ms trend is principled, because the Methods and the claims file both state it. Neither says what the ISI function holds at a trial's ends.
- The rule is applied to all claims tested in u[122], and exactly these five change. `gating-conflict-fraction` is not in that table, but its 4.40% stays within tolerance.

## What the record should say if the changes are accepted

1. **`figs9-latency-magnitude`:** keep the caveat prominent.
   - The correlation appears in the ISI measure and is absent for the same decreases in spikes/s (rho = 0.019, p = 0.83).
   - The Results define magnitude as "mean change from baseline firing rate". On that measure R window would give not reproduced, while R would give partial (rho = -0.192, p = 0.014).
   - The outcome therefore shows that the paper's calculation repeats. It is not good evidence that early VLa decreases are larger.
2. **`figs8df-ten-percent-latencies`:** say that the third lead is 4.0 ms and not distinguishable from zero. With the whole spike train it is a significant lag of 20.5 ms, so the direction depends on the ISI construction.
3. **`increases-most-common` and `increases-nominally-more-in-vla`:** say that the construction lowers the number of VLa decreases from 162 to 124, while the increases stay at 253. The larger VLa share comes from this.
4. **"Made exactly" is slightly too strong.** For VLa, the largest departure from the stored function reaches 15.0% at the 90th percentile. The detection also misses 35 of the 312 stored decreases, even with the deposit's own functions and longer trend (u[22]). Neither changes my view of the five outcomes.
5. **Keep `assumed: true` on all five,** and rewrite the deviation. The rule comes from the deposit, not the paper's text. The trend period still matters for `increases-nominally-more-in-vla` and `figs9-latency-magnitude`.
6. **Use one main reading throughout.** The proposals say the rule applies to every claim on detected changes. The values and notes of the unchanged claims should then move to R window too, for example `fig3a-vla-leads-gpi` to -51.0 and -93.0 ms, p = 0.0018 (u[122] shows its outcome is unchanged).

## Claims file

I found no misreading in the criteria of these five claims. Two places leave something open without saying so:
- **DETECTION, ISI function:** it defines "the current interspike interval at each ms" but does not list the ends of a trial as open. All five changes turn on this.
- **DETECTION, trend:** it takes the 700 ms period without noting that the deposit's stored fits run from -1500 ms to the cue. I raised this in round 1.

The `figs9-latency-magnitude` criterion measures decreases in ISI, following the script, where the Results say firing rate. The file states this and makes spikes/s a variant, so it is a disclosed choice and not a misreading. It does decide how the result should be read.
