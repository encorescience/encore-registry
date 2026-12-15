## Round 2 verifier report: neto-2018-01 (Neto et al. 2018, CRCNS evi-1)

### 1. Outcomes

The claims file has 15 claims, and the attempt record gives an outcome for each: 9 reproduced and 6 blocked. Four are blocked with `data_missing` (fig1d, fig1e, fig2b, fig2d) and three with `too_large` (units-sorted and the two fig2i claims). That makes 7 blocked by reason, not 6, because units-sorted, the third `too_large` entry, appears in both lists. I agree with every outcome.

- **Reproduced claims:** the numbers are unchanged from round 1 and the printed outputs support them (cells 24, 27, 30, 33, 36, 39, 42, 48).
- **data_missing:** cells 18 and 19 show that the data set holds no impedance files and no sorting files. Cell 20 now records the HTTP 404 from the paper's data link.
- **too_large:** cell 45 now holds a timing on the runner. Its estimate of 2.8 h (3.1 h from the slower run alone) is well over the 1 h limit. The timing ran with drift correction off, so a full sort would take longer still, and the block holds. Using the 30 kHz cost per sample for the 20 kHz recordings is stated and reasonable.
- **Assumptions:** no outcome carries `assumed: true`.
- **Claims file:** I found no place where it misreads the paper. The "laboratory" difference between the ketamine and urethane recordings is supported by the paper's ethics section: one set was done under a UK licence, the other in Portugal.

### 2. Sentences the printed outputs do not support

**The Kilosort timing does not match cell 45.** Cell 45 prints 36 s for the 20 s block, **93 s** for the 60 s block, **1.42 s** per second of data, a fixed cost of **8 s**, an estimate of **2.8 h**, and peak memory of **4.4 GB**.

| Where | Text | Problem |
|---|---|---|
| Attempt record, units-sorted notes | "they took 36 s and 98 s, at most 4.3 GB of memory … which is 1.56 s per second of 30 kHz data and a fixed cost of 5 s per run … so the sort alone is estimated at 3.1 h" | 98 s, 4.3 GB, 1.56 s and 5 s are not printed anywhere. 3.1 h is printed only as "the slower of the two runs alone", not as the fitted estimate. |
| Attempt record, response to my units-sorted point | "36 s and 98 s, and estimates the sort of all 11 in vivo recordings at 3.1 h … The estimate in the record now comes from that cell, in place of the run made while preparing" | This is false. The record's numbers come from a different run, not from cell 45. |
| Cell 46 | "about 1.6 s per second of 30 kHz data … about 3 h, three times the notebook's 60 minute limit" | Cell 45 prints 1.42 s and 2.8 h. |

None of these changes an outcome.

Smaller points:
- **Cell 17:** "the same holds in the urethane recordings made with P2". This refers to channel 3 sitting inside the uncoated range. In cell 16, channel 3 in urethane (6.86, 7.17, 7.44 µV) is below the lowest uncoated channel in each recording (7.43, 7.92, 7.94 µV). It is above the other PEDOT channels only. The Summary in cell 50 ("has the noise of an uncoated channel") is supported for saline only. The finding 3 statement in the record words this correctly.
- **Cell 50, Summary:** "The paper's spreads match the standard deviation over channels". This is not true of electronic noise, where cell 30 shows the 0.1 µV spread matches neither the standard deviation nor the standard error.
- **README:** "It takes about 15 minutes". Cell 1 alone took 876 s (14.6 min) of streaming. Adding the 36 s and 93 s Kilosort runs in cell 45 and the spectra brings the total to about 17 to 19 minutes.

Every other sentence I checked matches the printed outputs. That covers all "**Result:**" cells, the rest of the Summary, the README, and the notes of the other outcomes and findings: per-probe and per-animal values, the electrode-level p-values, the 20 kHz reading of the shorted recording, the 0.09 µV shift from channel 3, and the range 0.55 to 7.07 µV.

The `verifications` entry gives my round-1 reasons faithfully and in my own words, including points B3 to B6.

### 3. Round-1 points

- **B1 (too_large unsupported):** resolved in substance by the timing in cell 45. What remains is that the record and cell 46 quote numbers that differ from cell 45, as listed in section 2. This bears on how the blocked outcome of three claims is documented, not on the outcome itself.
- **B2 (channel 3 on P2):** resolved. It is now finding 3, with the caveat about the wording of cell 17 above.
- **B3 (repeated measures):** resolved. Electrode-level tests were added in cells 33 and 36, and cell 37 adds the caveat about Fig. 2H.
- **B4 (shorted recording's sampling rate):** resolved. Cell 10 shows the full 23 s spectrum and the noise read at 20 kHz, which is still within tolerance.
- **B5 (meaning of the 0.1 µV spread):** resolved. Cells 30 and 31 print the standard error and say the meaning is unknown.
- **B6 (data link):** resolved. Cell 20 records the HTTP 404.

Nothing open changes a conclusion. The only open item that bears on one is the timing mismatch.

### 4. Critical findings

No finding in the attempt record is rated `critical`. Findings 1 and 2 (no impedance data, no spike sorting) are correctly rated `major`. Finding 3 (channel 3 on P2) is correctly rated `minor`: cell 16 shows it, and it is visible from the values.
