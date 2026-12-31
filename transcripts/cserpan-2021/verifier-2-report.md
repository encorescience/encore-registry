# Verifier report, round 2: cserpan-2021-01

The claims file has 21 claims. The record has 21 outcomes, all `reproduced`, and 13 are marked `assumed: true`. I found no place where the claims file misreads the paper. I ran the helper's `tail_exact` against brute force on 60 small cases, and it is exact. `settled_reliability` agreed with a 100,000-product run on one synthetic patient.

## 1. Outcomes and assumptions

I agree with all 21 outcomes. Two need comment.

**reliability-5min-age: I now agree with reproduced (at the threshold, seed sensitive).** This changes my round-1 outcome.
- I had asked for the settled result. Per pair it is 91.3 (63.7) against 33.3 (46.7), P = 0.0499, with all four values in tolerance (cell 51). The criterion needs only one pooling to pass, so it is met both under the claim's seed and in the limit.
- The per-pair reading has P < 0.05 in 49 of 60 further seeds (26 reproduced, 23 partial). The record gives only the 26. It should give the 23 as well.
- The margin is minimal, and the pooled reading fails in the limit (P = 0.080).

**reliability-5min-worse-than-10min: I agree with reproduced, but the basis is inconsistent.**
- The criterion says "The readings adopted in the two claims this depends on are used". Those are now per pair for 5 min and pooled for 10 min.
- Under the claim's seed that combination gives 8 patients at 100%, out of tolerance, so partially reproduced (cell 55).
- The attempt uses the claim's seed to decide reliability-5min-age, but switches to the pooled 5-min reading here.
- I accept reproduced because the count is 9 under the other four seeds and in the limit, with P = 0.0056 (cells 55 and 56).
- The record should say that the criterion's wording points to the per-pair reading, and it should mark the claim seed sensitive under that reading.

**The other 11 assumed outcomes** state their assumptions, and the assumptions are reasonable:

| Assumption | Claims | View |
|---|---|---|
| Table 1's intervals | rate-median-all, table2-csws-age, hfo-characteristics-medians, fig3a, snr-rba-medians, fig3d, fig3e, fig3f | Reasonable. The equally good sets change nothing (cell 80). |
| Table 1's channel for patients 14 and 25 | the last six of those | Reasonable. Its effect is overstated for two claims (section 2, items 1 and 2). |
| Mean of `fmax_FR` and `Ftrough` | hfo-characteristics-medians, fig3a | Reasonable. The record says it was chosen after seeing that it matches Table 1. |
| All deposited runs | fig2a, fig2b, fig2c | Reasonable. It is stated as inferred after seeing the data. |
| Odd interval dropped | fig2a, fig2b | Reasonable. Its origin in an amendment is stated. |

The eight outcomes not marked as assumed hold in every row of runs and channel under the adopted rate reading.

## 2. Statements the outputs do not support

**Bearing on what a conclusion is said to rest on**

1. **Figure 3F and the channel.** The criterion passes if either patient reading passes (more than 3 HFOs, or all 30). Cell 77 shows all 30 patients passing in two rows that the record calls failures:

   | Runs and channel | All 30 patients, RBA (a) | Outcome by the criterion | Record says |
   |---|---|---|---|
   | Table 1's runs, busiest channel | r = −0.425, P = 0.0193, in | reproduced | not reproduced |
   | All runs, Table 1's channel | r = −0.434, P = 0.0164, in | reproduced | partially reproduced |
   | All runs, busiest channel | r = −0.373, P = 0.0423, out | partially reproduced | not reproduced |

   Unsupported as written:
   - Record, fig3f notes: "r = -0.364, P = 0.0526, not reproduced, so it rests on the channel too", and "which would be not reproduced; on Table 1's channel -0.385, P = 0.0393, partially reproduced".
   - Record, response on fig3f: "which would be not reproduced".
   - Summary (cell 85): "and Figure 3F not reproduced".
   - Cell 78: "It rests on both." The sentence that follows is correctly limited to "the same patients and reading".

2. **HFO medians and the channel.** With Table 1's runs and the busiest channel, the criterion's own frequency reading (a), spacing, gives 117.4 (25.1). Duration and amplitude are also in tolerance, so all six values pass (cell 59). The failure holds only for the stored-frequency measure. These need that qualification:
   - Cell 60: "The outcome rests on the channel, not on the runs", and "which would be partially reproduced".
   - The same statements in the record's notes and in its response to round 1.
   - Summary: "the median HFO measures would be partially reproduced".

3. **Counts built on items 1 and 2.** Cell 80 tests only the adopted patient group and measures. By the full criteria:
   - Cell 82, "five change when all runs are used with Table 1's channel, and two when Table 1's runs are used with the busiest channel": these are four and none.
   - Summary, "seven change with the runs used when the channel stays Table 1's", and finding 1, "Seven of the paper's findings change outcome": this is six.
   - Cell 82, "Only the absence of a relation with seizure frequency and RBA (Table 2) holds in every column": true only for the adopted readings.
   - The count of 23 of 29 sets for Figure 3F covers n = 29 only.

4. **README, 10-min claims.** "With the interval kept they would be partially reproduced and not reproduced." This is true only with all runs and pooled products. With the interval kept and Table 1's intervals, Figure 2A meets all three values (cell 41) and Figure 2B is not significant, P = 0.123 and 0.394 (cell 44). The Summary's "They were partially reproduced and not reproduced with it kept" needs the same qualifier.

**Smaller points**

5. Cell 52: "Whenever it is 100% the values are the paper's (92.9 (59.1), 33.3 (46.7), P = 0.0234)". The pooled P over the 60 seeds goes down to 0.0221 (cell 51), so not every such seed gives exactly these values. The record's "When it passes, the values are the paper's" has the same fault.
6. Finding 15: "depends on the random permutations of one patient". This is shown for the pooled reading only. The per-pair reading, which the outcome uses, also varies between reproduced, partial and not.
7. README: "the stored event amplitudes are recovered from the EEG". Cell 3 prints the recovery of the event RMS, not of an amplitude.
8. README: "the runs against the raw recordings in all 30 subjects". Cell 3 checks the first 10 s of run 1, on one derivation, in each subject. Cell 4's "so the runs are what the README says" also goes beyond that.
9. Finding 2: "A mean of fmax_FR that includes these is above Table 1's frequency by a median of 17 Hz". The number is right (16.8, cell 5), but the wording credits it to the 300 Hz events. Table 1 averages in `Ftrough`, so part of the gap is there without them. The finding also omits that 1112 events have `fmax_FR` = 300 with a trough (cell 9), which weakens "looks like a code for no value".
10. Finding 7 (`dataset_description.json`) names no cell, and no printed output shows it.

I found no other unsupported sentence in the result conclusions, Summary, README or notes.

**Round-1 reasons.** The record states them accurately, in my words or a close paraphrase, with the problem numbers attached to the right claims. The `agrees: false` entry is correct for round 1. The README line "The first verifier would call it not reproduced" should now add that round 2 agrees.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. Seed dependence of the 5-min result | Resolved: 60 seeds, the settled limit and the deciding patient are given. |
| 2. Choice of runs, circularity | Resolved: stated and measured. The counts need correcting (section 2, item 3). |
| 3. Two selections | Resolved: stated as inferred. |
| 4. First matching set | Resolved: 1152 combinations, no criterion changes. |
| 5. Frequency measure | Resolved: its own assumption, with the 210 omitted events counted. |
| 6. Odd interval, amendment | Resolved in the record. The claims file's `checks` entry still contradicts its header, which is for a reader to fix. |
| 7. Channel for patients 14 and 25 | Run as asked. The conclusion drawn from it is overstated (section 2, items 1 and 2). |
| 8, 9, 11, 12 | No conclusion affected. Recorded. |
| 10. Patient groups | Resolved: a group by deposited runs was added. |
| Montage length | Resolved: 52 channels (cell 3). |

**What remains and bears on a conclusion**
- The Figure 3F and HFO-median statements about the channel, and the counts that follow from them. No outcome changes.
- The pooling used for reliability-5min-worse-than-10min against its criterion's wording, and its missing seed flag.
- The README's unqualified sentence on the kept interval.

**Not checked:** the SPSS manual quotation, the figures, `docs/protocol.md` and `questions/cserpan-2021.yaml`. The last two were not in my materials, so I take the protocol's seed rule from the record.

## 4. Critical findings

No finding is rated `critical`, and I would not raise any to it. The three rated `major` (findings 1 to 3) and the four rated `minor` (findings 4 to 7) are rated reasonably. For findings 1 to 6 the tagged cells (8 to 12) show the core facts, apart from the points on findings 1 and 2 above. No finding gives `versions` or `fixed_in`.
