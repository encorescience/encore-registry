# Round-2 verification: Locatelli, Soda et al. (2021) on EBRAINS JNFA-HDP v1

Counts come from the claims file and the attempt record. There are 30 claims; 27 are blocked (25 `data_missing`, 2 `other`) and 3 are `not_reproduced`.

## 1. Outcomes

| Claim | Agree? | Assumption |
|---|---|---|
| golgi-passive-properties: not_reproduced | Yes | `assumed: true`. Taking the IV files as the source is stated as a deviation, quoting the descriptor, and is reasonable. With the EPSC test step as the source, the claim would be partially reproduced (Rin−Rs 187.41 against an upper bound of 187.5, n = 3; cell 23). The record says so plainly. |
| golgi-resting-potential-firing: blocked (data_missing) | Yes | – |
| golgi-morphology: blocked (data_missing) | Yes | – |
| sepsc-frequency-poisson: not_reproduced | Yes, by the criterion | `assumed: true`. The detector settings are stated and were checked on white noise and on synthetic events (cells 27–31), which is reasonable. The rate is 3.02 Hz, below the lower bound by 0.08 Hz (2.6%). The detector's own measured undercount is larger than that: 0.90 recovery of 20 pA events, 0.64 of 10 pA, and 0.00 of 10 pA in Subject02 (cell 31). So the miss is within the detector's bias. The notes say this in substance ("the true rate may be higher") but not as a comparison of sizes. |
| fig1c-isolated-mepsc-latency: blocked (other) | Yes | I accept keeping `other` over my round-1 `data_missing`: the recordings exist, and it is the class rule that leaves no cell. |
| fig1c-multimodal-latency: not_reproduced | Yes | Not `assumed`. Its choices are all stated as standard and run as variants. |
| fig1c-isolated-depsc-latency: blocked (other) | Yes | – |
| 23 plasticity/Table 1 claims: blocked (data_missing) | Yes | – |

## 2. Statements against the printed outputs

The Result cells (25, 32, 40, 46, 49), the Summary (cell 51), the README and the record's notes agree with the outputs, except for these:

- **Cell 46, and the record's fig1c-multimodal-latency notes:** "With each file as a unit the first-peak mean is 1.91 to 2.88 ms". Cell 44 prints first-peak means of 1.96, 1.91, 2.75 and 2.79, so the range is 1.91 to 2.79. The outcome does not change.
- **Cell 25, and the record's passive notes:** "With all 8 IV cells, Rin is 196 to 217 MOhm and tau_vc 361 to 751 us". Cell 23 prints only the whole-step rows for n = 8. The 1, 2 and 5 ms windows are counted in the "0 of 20" but not printed, so the tau range applies to the whole-step fit only.
- **Cell 0:** the table says fig1c-isolated-mepsc-latency and fig1c-isolated-depsc-latency are "tested". Their outcome is blocked.
- **Cell 0 and the README:** "v1 is the only published version (its Knowledge Graph record … names no other)". Cell 4 only shows that no field name of the version record contains "version". A version record would not list its siblings anyway, so the output does not support the statement. It does not bear on a conclusion.
- **README:** "event detectors (one for evoked events, one for spontaneous events, checked on white noise and on synthetic events added to the recordings)". Only the spontaneous detector was checked on synthetic events. The evoked detector is the round-1 `detect`, which finds 66–98 Hz in white noise at 3 SD (cell 31). This matters little for the latencies: event counts barely change from k = 3 to k = 5 (279 vs 276, 207 vs 195; cell 34), and the shifted-window control shows 0.13–0.27 events per sweep against 2.1–3.1 (cell 11). Summary cell 51 states this correctly.
- **Finding 1:** "25 of the paper's 30 claims cannot be tested". In fact 27 are blocked; 25 is the `data_missing` count. The README and Summary word this correctly ("data behind 25 … claims").

**Whether the record states my round-1 reasons in my own words:** largely yes. They are close paraphrases, and the problem numbers map correctly.
- The phrases "where the record had methods_underspecified" (sepsc) and "where the record had other" (both isolated latency claims) are not mine; in round 1 I had no attempt record.
- For sepsc, `agrees: true` sits beside my outcome of blocked, which may not match the outcome the attempt had then.

## 3. Round-1 points

**Resolved:**

| Round-1 point | How it was resolved |
|---|---|
| Problem 1 | New `detect_spont`; tests on white noise, the inverted trace and synthetic recovery (cells 27–31) |
| Problem 2 | Every EPSC-step combination run, with 1, 2 and 5 ms windows, tolerance flags and Rin to two decimals (cell 23); IV source made an assumption |
| Problem 3 | Unfiltered reading added (cell 45) |
| Problem 4 | 1–3.5 ms range shown (cell 38) |
| Problem 5 | Narrow-peak rule fixed (cell 42) |
| Problems 6–9 | Stated |
| Section C: synthetic recovery, short windows on 50 kHz steps, unfiltered latencies | Done |

**Remaining, bearing on a conclusion:**
- **Passive:** the outcome rests entirely on the IV-file assumption. The other source gives partially_reproduced by 0.09 MOhm on 3 cells. This is stated and acceptable, but the outcome is fragile.
- **sEPSC:** the 0.08 Hz shortfall is smaller than the detector's measured undercount. The notes should say this explicitly, so that the not_reproduced is read as indeterminate rather than as evidence against the paper.
- **Not bearing on a conclusion:**
  - The version check (cell 4) is weak.
  - The histogram figures are images, so I still could not inspect them; I relied on the printed fits.

## 4. Critical findings

None of the findings is rated `critical`, and I would not raise any of them to `critical`.
- Finding 4 (dates; Subject05 possibly two animals) is speculative and visible in the headers, so `minor` fits. Subject07's file prefix "30419" reads as 3 April 2019, matching its header, which suggests the folder's "300419" is a padding error.
- Finding 2 (one stimulus per sweep where the descriptor says 5 pulses) is evident from the data, so `minor` fits.
