**Verifier report, round 2: Kaku, Liu et al. 2025 on DANDI:001619 (0.251027.1953)**

The claims file has 48 claims and the attempt record has 48 outcomes, one for each claim. They are 14 reproduced, 7 partially reproduced, 5 not reproduced and 22 blocked. The record has 13 findings, and one of them is rated critical.

### 1. Outcomes

**I agree with 46 of the 48 outcomes.** These are all the outcomes except the two below. For 11 of them the record's numbers do not match the notebook's printed outputs (section 2), but in every case the printed values still give the same outcome.

**Outcomes I disagree with**

- **ed1-unidirectional-models-fail: partially_reproduced (assumed). I would call it blocked (methods_underspecified).**
  - The criterion needs both models to fail. In cell 49 the breathing model's Fig 1i difference is exactly +0.0 ms in all 162 simulated sessions. That follows from the measure: with a fixed latency and 10 ms noise, both peaks fall in the same 20 ms bin.
  - The licking model gives n = 0 on both measures. With licks at about 6 Hz and the shortest allowed breath interval at about 156 ms, almost every lick keeps an inspiration, so there are no two-lick cycles. One half therefore cannot be judged.
  - The median-based variant contradicts the claim for both models. The breathing model gives Fig 1i +2.8 ms (p = 2.7e-89) and the licking model gives Fig 1g +11.6 ms (p = 2.2e-107).
  - The criterion defines only "reproduced". The outcome depends on details the Methods leave open, and the claims file's rule sends that case to methods_underspecified.
  - The assumption (the "observed range" is the 95% range of fig1d reading b) is stated in the record and is reasonable. It also helps make the licking model degenerate, and the record should say so.
- **region-spike-rates: partially_reproduced. I still say not_reproduced.** The criterion defines only "reproduced". VNC is 27.3–29.1 against 38 ± 3.8 under every reading (cell 30). The author's argument (the ordering holds) is recorded fairly in the record, and this is a judgement call.

**Assumptions**

- **ed8e (assumed: true).** The assumption is the 2D bottom-view protrusion instead of the 3D one. It is stated and reasonable: cell 93 prints "Only trials without frame drops are kept".
- **fig4e and fig4f** rest on reading O2 as "which subset the paper used", judged under O2 (a). That reading follows the header rule, and the code's plot_summary loops over all files. But the fig4e criterion itself says "under all readings", so I would mark both outcomes `assumed: true`, or note the conflict next to them. The conflict is already put to a reader.

### 2. Text against the printed outputs

Where the record's "Result:" text gives these numbers, it repeats the same mismatches. Cells 0, 50, 70 and 86 are text cells; their outputs are in cells 49, 68–69 and 85.

| Cell | Text says | Output prints |
|---|---|---|
| 41 (fig1g) | "71 sessions … 22.0 ms (t = 3.68, p = 0.00045) … mice 13.6 ms with p = 0.18" | cell 40: 70 sessions, 21.7 ms, t = 3.59, p = 0.00061, 59 positive; mice 13.3 ms, p = 0.19 |
| 47 (fig1i) | "10.5 ms … p = 1.5e-09; by mouse, 9.6 ms (n = 23, p = 0.0012)" | cell 46: 10.2 ms, p = 1.4e-09; mice 8.7 ms, p = 0.00076 |
| 50 (ed1) | "data give +10.5 ms (p = 1.5e-09)"; "+3.0 ms against +16.0 ms" | cell 49: +10.2 ms, p = 1.4e-09; +2.8 against +15.9 |
| 50 (ed1) | record says Fig 1g "+42.1 to +59.7 ms" | 41.8 to 60.0 |
| 38 (fig1f-inspiration) | "Wilcoxon p = 7.5e-30" | cell 37: 7.2e-30 |
| 64 (fig1n-interval) | "−1.9 ms, t = −1.16, p = 0.24" | cell 63: −1.96, t = −1.21, p = 0.2267 |
| record, fig1n-cycle | `measured: 47.99` | cell 65: 47.957 |
| 70 (fig2 tuned counts) | "3,521 licking, 1,007 breathing and 179"; code "3,495, 1,010 and 173"; "both count is 204" | cell 68: 3522 / 1004 / 178; 3496 / 1010 / 173; 205 |
| record, fig2 tuned counts | `measured` 3521 / 1007 / 179; V3 (b) and V2 (b) counts also differ | cell 68: 3522 / 1004 / 178 |
| 77 (fig2f) | "6.5% … p = 4e-08 and 1.7e-07 … 1.4e-24" | cell 76: 6.4%, 3.8e-08, 1.6e-07, 9.7e-25 |
| record, fig2g | "4.5e-18, 3e-34" | cell 78: 4.6e-18, 3.3e-34 |
| 83 (ed6e) | "p = 1.1e-05" | cell 82: 1.2e-05 |
| 97 (ed4c) | "p = 4.3e-14" | cell 96: 5.6e-14 |
| 102 (fig4e) | "58.2 ms over 1,132 (p = 1.5e-121) and 52.9 ms over 403 (p = 5.5e-41)" | cell 101: 58.9 / 1129 / 3.8e-124 and 53.1 / 401 / 1.2e-40 |
| record, fig4e variant | "65.4 ms over 1,039 (1.8e-179)" | cell 101: 65.2 / 1045 / 1.2e-179 |
| 86 (ed7) | "one L1 fit under a second … more than 10 hours" | cell 85: L1 fit 1.31 s, 14.3 s per unit, 20.0 h |
| record, ed7 | "0.40 s, 0.68 s, 7.6 s, 10.6 hours" | cell 85: as above |
| 0 (ed7 row) | "about 12 h" | cell 85: 20.0 h |

- **Author's responses.** Three responses claim a re-run that the outputs contradict:
  - fig1g: "re-run gives 71 sessions … verifier's re-run differed by one session", but cell 40 prints 70.
  - fig1i: "+10.5 ms, p = 1.5e-09".
  - fig1n-interval: "p = 0.24".

  The printed outputs match my round-1 numbers. The text was evidently written from a different run.
- **README:** the pass takes "about 30 minutes with 4 processes", but cell 4 prints 47.2 min and cell 113 prints 62.3 min for the whole notebook.
- **Finding 1:** "the rates computed that way match avg_firing_rate" is loose. Cell 12 shows 2.47 / 0.88 / 1.54 / 2.56 against 2.30 / 0.82 / 1.44 / 2.39. That is the same pattern, about 7% higher, not equal values.
- **Supported:** the Summary section, the rest of the README, the other conclusions, and the notes for the other outcomes. This includes the flicker figures, the airflow check (22 of 22, median 45 ms, IQR 40–55) and fig2h, fig4d, fig4g and fig4h.
- **My round-1 reasons:** the `verifications` entry states them in my own words and faithfully, including the problem numbers I cited.

### 3. Round-1 points

**Resolved**

- 1: AMB extent now from the annotation volume.
- 2: fig4d/g/h blocked as data_missing, with the proxy reported.
- 5: chance level added.
- 7: ed1 run, ed7 timed, ed8i reason corrected.
- 9: fibre-tract variant added.
- 10: 2D protrusion stated as an assumption.
- 11: the code is quoted in kaku.py (`peak_diff_lick_unit`).
- 12 and 13: no action needed.
- Section C items resolved: code excerpts (40-cycle choice, swallow detector, swallow intervals), the cycle 1 distribution, the O3 counts, and the absence of task fields (cell 21).

**Remaining, bearing on a conclusion**

- **The text–output mismatches above (new).** No outcome flips, but the record's `measured` values for fig2 tuned counts and fig1n-cycle, and the ed7 cost, do not match the notebook.
- **ed1:** the outcome, as in section 1.
- **Point 3, airflow–video clock: partly resolved.** Cell 9 shows the trial pairing is right and there is no session-specific offset. A constant shared offset cannot be excluded. That still bears on fig1f-inspiration (26.4%), the mode-switch latencies, ed1bc and the latencies in fig1k–n.
- **Point 4, flicker: documented, not corrected** (finding 11, cell 19). DL023 and DL028–DL035 give no swallow sessions, which may bias fig2-swallow counts, fig2h and ed6e.
- **Point 6:** the ed1bc window is a claims-file issue, now with a reader.
- **Point 8:** stated in the notebook (cell 69), but the counts that match the paper and every swallow-overlap and fig2h result rest on V3 (a), which equals MI > 0.6.
- **Claims file:** fig4d/g/h/ed12c criteria test data that the paper places in the cued task, and the fig4e criterion says "under all readings" where the header rule allows one reading of O2.

### 4. Critical findings

Only **finding 1** (spike_times_index holds start offsets) is rated critical.

- **Does the notebook show it?** Yes, in the cells it names (`finding-spike-index`, cells 12–13).
  - Cell 12: the index starts `[0 4839 6560 9583]`. The per-trial counts match the start-offset reading (1.0) and not the NWB reading (0.0). pynwb gives units 0–3 `[0, 4839, 1721, 3023]` spikes, so each unit gets the previous unit's spikes.
  - Cell 13: 34 of 34 files checked behave the same way.
  - "Drops the last unit's spikes" is not printed, but it follows from the index.
- **Versions:** the finding gives no `versions` or `fixed_in`, and this is the dandiset's only version.
- **Is `critical` right?** Yes. A spike train that holds another unit's spikes is the defining case. A standard reader assigns them silently, and only a cross-check against the "unit and trial pairs" counts reveals it.

No other finding needs to be critical. Finding 2 (histology columns longer than the units table) shows in the column lengths, so major is right.
