I've added the `reconciliation` block and five prompted findings to `attempts/peyrache-2015-03.yaml`. The blind attempt's outcomes, statements, notes, claims file and notebooks are unchanged. The check gives 0 errors, and both notebooks pass in a clean environment (1910 s and 427 s). Nothing is committed.

I also added `earlier_findings.ipynb` to the entry, with its item in `entry.yaml` and a line in the README. The lock file is unchanged.

## 1. Was the author blind?
No, so `blind: false`. The author read the release notes of the pinned DANDI version, which say the conversion fixes problems found by a reproduction attempt and list known gaps. Findings 1, 5, 6 and 10 are therefore not fully independent. The author saw no outcome of an earlier attempt.

## 2. Earlier findings
All 12 are still present; none is fixed.

| -02 finding | Now | Subject |
|---|---|---|
| 1 | 1 | Head direction missing in three sessions; two of them also lack LFP, which finding 1 does not say |
| 2 | 2 | Sleep scoring missing in two Mouse25 sessions |
| 3 | 5 | 8 Mouse20 units labelled Postsubiculum |
| 4 | 10 | The paper's session selection is not marked |
| 5 | 6 | Mouse17-130130 spikes run 1101 s past the end |
| 6 | 19, on prompt | Mouse12-120808 `open_field` epochs are the second environment |
| 7 | 20, on prompt | Mouse17-130201 head direction is one sample longer than position |
| 8 | 11 | Optimal linear estimates not described |
| 9 | 10 | Which sessions of Mouse24, 25 and 28 were kept |
| 10 | 21, on prompt | Speed of decoded head direction not described |
| 11 | 22, on prompt | Position ends early in three Mouse20 sessions |
| 12 | 23, on prompt | No analysis code available |

## 3. New findings
Findings 3, 4, 7, 8, 9, 12, 13, 14, 15, 16, 17 and 18 have no counterpart in -02.

## 4. Outcomes that differ
There are ten. "Supports" is the outcome the evidence best fits, where it fits one.

| Claim | -02 → -03 | Cause | Supports |
|---|---|---|---|
| `recording-sample` | partial → reproduced | Data used: Mouse20 has no post-subicular probe | reproduced |
| `supptable1-per-animal` | partial → reproduced | Error in -03: fit stops at a local minimum; 6 of 10 counts fit, not 8 | partial |
| `hd-cell-fraction` | not → reproduced | Error in -03: same fit; 125 PoS cells, not 117 | not reproduced |
| `ensemble-sizes` | partial → not | Data used: Mouse20 sessions counted or left out | not reproduced |
| `adn-pos-peak-rate` | partial → reproduced | Data used: all thalamic sessions, or the 29 inferred ones | reproduced |
| `supfig2a-unimodality` | reproduced → not | Error in both: each fit misses the minimum (medium confidence) | none, but not full reproduction |
| `fig3a-adn-stronger-than-pos` | reproduced → partial | Reading: 0.5 Hz in any state, or in each | none |
| `fig5b-adn-decoded-tuning` | reproduced → partial | Reading: smooth the histograms, or their ratio | partial |
| `fig5e-adn-predicts-pos` | reproduced → partial | Reading: assemblies of any size or at least 6 cells, and a constant term or none | none |
| `fig7e-interneurons-no-difference` | reproduced → not | Reading: how the wavelet gives spike duration | none |

**For you to decide:** `supptable1-per-animal` and `hd-cell-fraction` stand as "reproduced" in -03, but the evidence does not support that. The local minimum comes from `hd_fit` (`entries/peyrache-2015/thhd.py:351`). Finding 15 of -03 also quotes the 117, which should be 125. I left all three as recorded.

## 5. What did not fit the protocol
- **Pilot notes:** `docs/pilot-notes.md` has no heading after pilot-14. I took the changes from `docs/protocol.md`, `tools/entry.py` and the claims file header, and found nothing describing pilot-16. No outcome differs because of a protocol change.
- **Blinding:** the archive's own release notes reveal earlier results, and the summaries and transcripts are in the author's checkout.
- **Errors in the blind attempt:** a reconcile run can flag a wrong outcome through `supports`, but it has no place to flag a wrong finding such as 15.
- **One cause per outcome:** several differences have two causes acting together, so the second is only in the note.
- **Partial matches:** a finding that covers only part of an earlier one has no status of its own (the missing LFP in finding 1).
