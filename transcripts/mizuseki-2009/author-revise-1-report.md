The round 1 revision of `mizuseki-2009-01` is done, and one outcome changed: `figs6-identified-cells`, from blocked to partially reproduced. The notebook ran from a clean environment in 614 s, the entry check reports 0 errors, and the handover is rebuilt. Nothing is committed.

## Outcomes
The record now has 5 reproduced, 5 partially reproduced, 2 not reproduced and 25 blocked.

- **`figs6-identified-cells`:** the verifier was right that the CA1 part could be tested.
  - **Principal cells:** identified cells match all principal cells (3.4° apart).
  - **Interneurons:** only 7 inhibiting cells were found, too few to confirm their phase or the order of the two groups.
- **Disagreements kept and recorded:** the verifier would call `fig5-rate-phase-shift` and `fig5b-burst-double-peak` not reproduced. I kept both as partially reproduced:
  - **`fig5-rate-phase-shift`:** the shift is present but just under the bound (133.1° against 135°, 95% interval 127.8 to 138.2).
  - **`fig5b-burst-double-peak`:** one of the claim's two parts holds.

## Corrected
- **Cell types:** the old rule called 104 nearly silent units interneurons. The new one uses waveform and firing rate together, and the old rule is kept as a variant.
- **Theta reference channel:** the verifier's suspicion was right. In five sessions the old choice was an isolated noisy site or lay below the pyramidal layer. I fixed the choice from depth profiles before looking at any outcome.
- **`tables1-cell-counts`:** I withdrew the unsupported statement that the paper's open-field counts include rat i01. The claim stays blocked as `data_missing`; the verifier's reason, missing metadata, is noted as the second one.
- **Smaller fixes:** interneuron pairs are out of the pooled `figs11` value, the count of blocked claims in the header is right, and a firing-rate proportion no longer counts cells that were not included.

## Added
- The outputs the verifier asked for are in the notebook, including the CA1 open-field frequency shift (median 0.30 Hz).
- There is a new question for the paper's authors about which sessions make up the Table S1 open-field counts. The ripple question now also asks which sessions were used.

## For round 2 to look at
- **`figs13-interneuron-rate`** (not reproduced) depends on the cell-type rule. It gives 44.8° against a 33° bound, but the strictest rule gives 32.2°.
- **`figs2-ripple-sequence`** (not reproduced) has one cell-by-cell measure that falls within tolerance. It is reported, but it is not the measure the criterion judges.

## Not done
- The paper's inspection of cell pairs by eye cannot be repeated.
- I could not establish whether hc-2 holds all of the paper's open-field sessions. Its 920 units are fewer than the paper's 1083 open-field principal cells alone, so it probably does not.
- I added no question for a reader, because the verifier reported no misreading in the claims file.
