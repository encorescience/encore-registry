## 1. Outcomes

The claims file has 22 claims. The attempt record gives 9 reproduced, 1 partially reproduced and 12 blocked. **I agree with all 22.**

| Claim | Stated outcome | Agree | Basis (cell) |
|---|---|---|---|
| artifact-rejection-rates | partially_reproduced | yes | 14: O1b/O2a and the authors' flags have the overall mean in tolerance; no reading passes every criterion |
| fig2-acceptability-semantics | reproduced | yes | 20: 11.93, p = 5.6e-05; all rows agree |
| fig2-acceptability-syntax | reproduced | yes | 23: 50.84, p = 1.5e-36; all rows agree |
| fig3a-n400-semantics | reproduced | yes | 26: −1.714 uV; 18 of 18 |
| fig3b-n400-syntax | reproduced | yes | 29: 1.400 uV; 18 of 18 |
| n400-no-semantics-by-syntax | reproduced, `assumed` | yes, on the assumption | 32: 0.635 uV, p = 0.111; 9 of 18 combinations are significant |
| n400-electrode | reproduced | yes | 35: F = 12.57, Cz−Pz −1.178 uV; 18 of 18 |
| fig3b-p600-syntax | reproduced | yes | 38: 2.970 uV; 18 of 18 |
| p600-no-semantics | reproduced, `assumed` | yes | 41: p = 0.761 and 0.089; all 9 mean readings agree, 2 of 9 peak readings differ |
| p600-electrode-differences | reproduced, `assumed`, order (b) | yes | 44: 0.623 and 1.495 uV; all 9 mean readings agree, 1 of 9 peak readings is partial |
| the other 12 claims | blocked, data_missing | yes | 10: only the Expert/Novice label is deposited |

**Assumptions.** Each of the three is stated in the notes and deviations, with a question for the authors.
- **Window mean (all three claims).** Reasonable. The authors' plotting code computes it and the claims file calls it best supported.
- **Authors' flagged epochs (n400-no-semantics-by-syntax only).** Reasonable. The flags exclude exactly the 16 marked participants, give 3.8% for both short recordings, and yield the printed estimates to two decimals (cells 14 and 17). They are not one of the claims file's eight combinations, which is disclosed. The file's own tie-break (O1b/O2a) gives the same outcome with the mean, p = 0.085.
- No other outcome needs `assumed`, because the readings agree or the criterion already covers them.

**Claims file.** I found no misreading of the paper that bears on a tested claim.

## 2. Sentences against the outputs

The numbers in the "Result" conclusions, the Summary and the attempt record's notes match the printed outputs. These sentences go further than the outputs support. None changes an outcome.

1. **Cell 15 and the artifact note:** "Every reading that comes close is partial." O1b/O2b gives 6.09% and is `not_reproduced` (cell 14). The note itself calls it "just outside", and cell 15 does not mention it. Better: "every reading with the overall mean within tolerance is partial".
2. **Cell 15:** "Another denominator does not explain it". Finding 6 says "so the choice of epochs counted does not explain it". Only one alternative was tried, all 480 epochs (cell 14). It should say "this denominator".
3. **Finding 5:** "Read literally, any sample beyond 65 uV at any electrode would exclude 36 of 61 participants." The number is right (cell 14). However, the Methods say "voltage steps", and any-sample is only reading O1(a), not the literal one. The step reading O1(b) excludes 10 or 11 under O6a.
4. **Cell 49:** "the two eye electrodes are counted as EEG". Cell 12 prints only `EOGChannelCount: 0`, for sub-001. No EEG channel count is printed.
5. **README:** "It takes about a minute, most of it streaming the files." Cell 47 prints 22 s and cell 1 prints 16 s for loading. The time may vary by machine, but this run does not show a minute.
6. **README:** "The assumption is that the paper used the epochs its authors flagged in the files and the mean voltage over each window". This merges two assumptions. The two P600 claims rest on the mean only. The README also does not say that other readings reverse the N400 interaction result, although cells 33 and 49 do.

**Search for other deposits.** The queries in cell 46 were run outside the notebook, so no output confirms them. This is disclosed. The Zenodo and OSF checks covered only the first 25 and first 10 results, by title, so "found no other deposit" is a limited search.

**My round-1 reasons.** The record gives them fairly, condensed but essentially in my words, for all 22 claims. Two supporting remarks were dropped:
- The O1a readings are implausible because they reject about 25% of epochs. The note and cell 33 make this point themselves.
- The ERP estimates match the paper although the rejection rates do not. Finding 6 says this.

The cell numbers quoted in my reasons are those of the round-1 notebook (its cell 36 is now cell 46).

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. N400 interaction depends on the reading | Resolved: cell 33, the notes and the Summary state it, with correct counts (4 of 9 mean, 5 of 9 peak) |
| 2. 60 disagreeing epochs | Resolved: it was a window-step error in the attempt. `pyerp.py` now uses 25 samples, and cell 14 shows 0 differences in 9737 epochs, for each of the three tests |
| 3. Flags give higher rates than printed | Discussed and one denominator tested; the cause is still unknown, and this is stated |
| 4. Answers soon after the screen | Resolved: the 100 ms and 200 ms variants change no outcome (cells 20, 23, 47) |
| 5. Skewed semantics effect | Resolved (cell 21) |
| 6. p = 0.047 with the label | Resolved (cell 48) |
| 7. Epochs end at 1199 ms | Resolved (cell 5, deviations, finding 3) |
| 8. O4 rows not independent | Resolved (cells 20, 21, 23, 24) |
| 9. Content of Table S10 | Resolved (cell 46) |
| C. Acceptability interaction over O4 and O5 | Resolved: p = 0.68 to 0.86 in every row (cell 47) |
| C. Search for other deposits | Addressed by the list in cell 46, within the limits above |
| C. Attempt record not seen | Resolved: I have now read it. `docs/protocol.md` is still not among my files |
| C. Raw data | Not checked, as instructed |

**What remains that bears on a conclusion:**
- **n400-no-semantics-by-syntax** depends on the authors' answers about epochs and amplitude measure. With the authors' own epochs, the peak would give not reproduced (p = 0.044).
- **p600-no-semantics and p600-electrode-differences** depend on mean against peak, but only under a few peak readings.
- **Missing scores.** At the theoretical extreme they could bring the N400 interaction to p = 0.04 and the P600 interaction to p = 0.016 (cells 32 and 41). Both are stated. The label gives p = 0.111 and 0.089, against the paper's 0.112 and 0.088, so this is unlikely to matter.
- **Rejection rates.** The gap to the printed rates is unexplained. The partial outcome already reflects it.

## 4. Critical findings

**No finding is rated `critical`.** The record lists eight: two `major`, two `minor`, and four about the paper, code or methods with no severity. None gives `versions` or `fixed_in`.

I see none that should be `critical`. The notebook's checks show no duplicate recordings, every code sequence matches one stimulus list in full, and the syntax effect has the expected timing (cells 4 and 6). The missing scores (finding 1) block twelve claims visibly, so `major` is right.

Some details in the rated findings are not shown by the cell they name:
- **Finding 1 (cell 10):** the cell does not print `participants.json`, so the statement that the 75% cut-off is missing from it is not shown.
- **Finding 2 (cell 11):** the outputs cover sub-001 only. They do not show that "no document says" how to recover the answers, or that the conditions can be read "only" from `PY_BinDesc.txt`.
- **Finding 3 (cell 12):** the 1199 ms epoch end is in cell 4. The filter comes from the processing history only, because the sidecar gives `n/a`, so "by their sidecars and processing history" is loose.
- **Finding 4 (cell 11):** the cell prints four channel rows of one participant, not "every channel". The EOG count is in cell 12.
