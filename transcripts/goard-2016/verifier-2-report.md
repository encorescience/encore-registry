**Scope.** I read the round-2 notebook with its outputs, `goard.py`, the claims file, the attempt record, the README and the paper's Methods. I did not re-run the helper functions because numpy is not available here; statements about code come from reading it. `docs/protocol.md` was not in the directory.

Counted from the files, there are 46 claims: 13 reproduced, 15 partially reproduced, 3 not reproduced and 15 blocked. The notebook Summary and the README match the record.

## 1. Outcomes and assumptions

**I agree with 45 of 46 outcomes and disagree with one.** I agree with all 15 blocked claims.

**Disagree: `fig6-v1-stimulus`, stated reproduced. I give partially reproduced.**
- **Population size.** The one matching combination draws neurons within a session.
  - `decode_within` uses all neurons when a session has fewer than 100. The four V1 sessions have 41, 64, 46 and 48 (cell 73).
  - The claims file's expected value is for "V1, 100 neurons", and its criterion says significance and intervals use 100.
  - Neither the notebook nor the record says that this combination uses 41 to 64 neurons.
- **Seeds.** Three of five seeds give partial (cell 75). The observed auROC does not change with the seed in this combination, so only the permutation bound decides.
- **Other readings.** With 100 pooled neurons, every reading ends by 6.0 s. The onset at sample 5 also gives partial (cell 107).

**Agree, with a reservation**

| Claim | Outcome | Reservation |
|---|---|---|
| `fig3c-fmc-response-and-delay` | reproduced | Meets the criterion narrowly (Delay 30.05 against a limit of 29.7). It fails with the onset at sample 5, without fMC-5 and fMC-6, and under the other three clusterings. |
| `fig4d-latency-same-fmc` | reproduced | The criterion's test gives p = 1.0, but 12 of 24 variants in cell 56 find a difference. |
| `fig4d-suppressed-latency-slow` | partial | fMC passes by 5 ms. Without fMC-5 and fMC-6 it is 396 ms and the adopted reading has one region (cell 107); the record says only that the outcome is the same. |
| `disc-steady-state-delay-activity` | reproduced | Depends on the SD of the mean trace. The single-trial SD gives 22 and 35%. |
| `fig6-v1-choice-weak`, `fig6-fmc-choice` | partial | All supporting combinations under the adopted rule draw within a session, so they have the same population-size problem. Three of the five fMC sessions have 5 to 10 neurons. If 100 neurons are required, both are not reproduced under the adopted rule. |
| `fig6-ppc-stimulus` | not reproduced | I now agree. The nearest interval starts at 2.0 s, as the stimulus ends. It rests on the onset and the session rule. |
| `fig6-ppc-choice` | not reproduced | Fails only on the lag behind the stimulus, which has little power. Choice decoding itself is strong. |

**Assumptions**
- **Onset at sample 4: stated and reasonable.** Cell 6 supports it (rise at 4.36, interval 4.25 to 4.48). It moves outcomes in both directions, so it does not favour the paper. That it was fixed "before any claim was run with it" (cell 7) cannot be checked from the files.
- **Error-trial rule over all delays: reasonable from the Methods sentence.** Its second justification, that it leaves 100 neurons to draw, does not apply to the within-session combinations that decide three claims.
- **Half-trial correction, joined delays, SD of the mean trace, last second of the delay, and the Figure 5D restriction** are stated and reasonable.
- **Keeping fMC-5 and fMC-6 is reasonable**, since the paper's counts include them. In `fig3c-fmc-response-and-delay` the outcome depends on it, but that deviation is not labelled "Assumption", unlike the onset.
- **Figure 7 is flagged inconsistently.** `fig7ad`, `fig7be` and `fig7cf` name two assumed details (axis at the sample of largest norm, z-scoring) that were never varied. They carry no `assumed: true` and no README asterisk.
- **Some flags are not needed.** The outcome of `fig3c-ppc-heterogeneous` is the same under all four clusterings, and that of `fig6-fmc-stimulus-absent` is the same under both session rules.

**Claims file.** I found no misreading in the Methods passages I compared (selection, clustering, latency, delay modulation, decoding, Figure 7, performance criterion).

## 2. Sentences the outputs do not support

**Bearing on a conclusion**
- **Cell 110:** "Each reading was run". The sentence before it lists "how many trials each decoding draw takes". Only the fewest available was run for pooled neurons.
- **Cell 72 and the Figure 6 deviations:** "this reading leaves 100 enhanced neurons to draw in every region". This is true for pooled neurons only.
- **Record, `fig6-v1-stimulus`:** "It does so under the claim's seed and seed +1000". Cell 75 prints counts per seed, not which combination matched.
- **Cell 110** does not mention that two decoding outcomes depend on the seed. The README and the record do.

**Wording or numbers**
- **Cell 49 and record, `fig5d-latency-order`:** "43% to 50% of V1 latencies are 0" at sample 5. No output prints this now; it comes from the round-1 notebook.
- **Cell 4:** "a fluorescence cannot fall 60% below its mode in every session". The minimum in V1-5 is -55.6% (cell 3). The conclusion that values are in percent stands.
- **Cell 52 and record, `fig4d-suppressed-latency-slow`:** with the single-trial SD, "too few" suppressed fMC neurons have a latency. This holds only with the epoch restriction. Without it, preferred trials give fMC modes of 1,041 to 3,866 ms (cell 51).
- **Cell 49:** "With the SD over single trials the order of the kernel modes holds". This is true with the restriction. Without it, cell 48 marks the order False.
- **Cell 55 and record, `fig4d-latency-differs-v1-ppc`:** PPC "cannot be tested". Cell 54 prints p = 0.045 with 3 suppressed neurons. "Too few to test reliably" would be accurate.
- **Cell 109:** latencies move "by up to about 200 ms". The V1 suppressed mode moves 235 ms (321 to 86, cell 107). The timing finding's "by up to 0.2 s" has the same problem.
- **Cell 109:** "All four are near a tolerance or an epoch boundary". For `fig6-v1-stimulus` the interval instead splits at 7.2 to 7.6 s (cell 108).
- **Cell 43:** "a threshold several times higher". The ratio is not printed.
- **Record, question on responses (finding 9):** the medians "lie between the two". This holds only with an opposite response set to 0. With such neurons dropped, V1 enhanced is 0.52 (integral) and 0.48 (peak) against 0.67 (cell 45).
- **README:** "about seven minutes". Cell 111 prints 7.8.

Every other number I checked in the conclusions, Summary, README and notes matches the outputs.

**My round-1 reasons in the record.** The table reasons are faithful, but these points were left out:
- **Problem 3** (the first-reading rule was the author's own) is why I disagreed on `fig6-ppc-stimulus` and `fig6-fmc-choice`, and I raised it for `fig4d-suppressed-latency-slow`. It appears only in the responses.
- **Problem 4** said that supporting the session rule by the Figure 6A correlations favours `fig6a-miss-hit-correlation`. It is missing from that claim.
- **Problem 2** also covered the fMC decoding and Figure 7 claims. It is given only for the miss-hit correlation.
- **Problem 7** is missing from the reasons for both `fig4d-latency` claims.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. Onset | Resolved. Both onsets were run for the 27 neural claims scored in cell 107; four outcomes differ. |
| 2. Failing sessions | Resolved. Run without them; one outcome differs. The fMC miss-hit value is 0.029, close to my estimate of 0.031. |
| 3. First-reading rule | Resolved. Dropped, except where the criterion names the first readings. |
| 4. Session rule | Mostly resolved. The circular support is gone; the 100-neuron argument has the gap described above. |
| 5. Selection mismatch | Examined and disclosed. The cause is still unknown. |
| 6. Missing fMC neurons | Disclosed. Cannot be fixed. |
| 7. Weak latency threshold | Disclosed, with a noise control (cell 48). |
| 8. Low decoding power | Disclosed. |
| 9. Pre-stimulus decoding | Resolved. Tabulated in cell 73 and reported. |
| 10 to 13 | Resolved. |
| Mante et al. details | Partly resolved. Passages are quoted; two details remain assumed and untested. |

**What remains that bears on a conclusion**
1. `fig6-v1-stimulus` rests on sessions of 41 to 64 neurons and on two of five seeds.
2. The number of neurons in the within-session reading should be stated for `fig6-v1-choice-weak` and `fig6-fmc-choice`.
3. `fig3c-fmc-response-and-delay` depends on the onset, the two sessions and the clustering together.
4. The two assumed Figure 7 details were not varied.
5. The latency claims depend on the SD reading, and `fig4d-latency-same-fmc` also on the epoch restriction.
6. The authors' selection is not recovered, so every neural claim rests on the deposited lists.

## 4. Critical findings

**No finding is rated `critical`.** Of the 14 findings, 5 are `major`, 2 are `minor` and 7 have no severity (six questions for the authors and one inconsistency in the paper). None gives `versions` or `fixed_in`.

I would not raise any to `critical`. The outputs show no duplicated recording (cell 3), and stimulus labels agree with the traces in every session (cell 3). The missing neurons, the unnamed dF/F and the missing onset are gaps, not wrong values. The seven ratings are reasonable, and each rated finding names a tagged cell that shows its main point.
