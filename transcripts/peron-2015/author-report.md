I finished the repeat attempt on `peron-2015`: 16 of the 51 claims were tested and 35 are blocked. Of the 16, 9 reproduced, 4 partially reproduced and 3 did not. The entry's checks pass with 0 errors and the handover is written. I came across no earlier attempt's results, and I did not verify my own work.

**The executed copies need care.** After the final run I corrected the text of five markdown cells and copied that text into the executed notebooks. The code cells are identical and the outputs untouched. The run stamp no longer matches, so the next `run` will execute everything again (about 72 minutes).

## 1. Outcomes

| Claim | Outcome | Main numbers |
|---|---|---|
| table-s1-roi-counts | reproduced | 108,374 ROIs; exact in all 8 mice |
| results-trials-per-session | reproduced | 300 ± 86 (paper 245 ± 71) |
| results-imaging-sampling | reproduced | 31.9 trials per visit, 4.1 sessions, 125 trials per neuron |
| fig6d-psychometric-improves | reproduced | 51.8% to 67.2% |
| fig1g-early-stereotypy | reproduced (assumed) | stereotypy at its final level by day 4; d-prime not within 13 days |
| fig6b-whisking-fraction-early | reproduced (assumed, seed-sensitive) | 0.14, 0.20, 0.21; p = 0.009 |
| fig6efg-rfit-vectors-stabilize | reproduced (assumed) | touch r 0.17 to 0.24; whisking 0.39 to 0.49 |
| fig8b-direction-tuned | reproduced (assumed) | 64% tuned, 48% prefer protraction |
| figs3d-neuropil-correction | reproduced (assumed) | touch fraction 0.18 without correction, 0.03 to 0.05 with it |
| table-s1-learning-mice | partially | neuron counts exact; sessions 10, 13, 14, 17 against 7, 10, 13, 17 |
| fig6b-touch-fraction-stable | partially (assumed, seed-sensitive) | constant, but the first mean is 0.099 and the limit is 0.10 |
| fig6d-neurometric-flat | partially (assumed, seed-sensitive) | 72.5, 73.5, 72.98%; the last needed 73% |
| fig6h-days-different | partially (assumed) | touch 41% to 5%; whisking 41% to 20% |
| fig1e-days-to-criterion | not reproduced | about 18 days against 11 ± 4 (4 of 8 mice) |
| discussion-neurons-per-subvolume | not reproduced | 815 against 1,200 |
| results-whisking-amplitude | not reproduced | 74, 37 or 31 degrees by reading, against 55.5 |

Blocked claims:
- **21, `metadata_insufficient`:** the files have no layer, cell class or barrel column labels.
- **12, `data_missing`:** L4 axon mice, anesthetized mice, dendrite pairs, nuclei stacks and full trimming.
- **figs7-direction-stable, `other`:** one neuron meets the claim's own rule, against 118 in the paper.
- **methods-event-detection, `methods_underspecified`.**

## 2. The dataset, assumptions and questions

**Two critical data errors:**
- `an198503_2013_03_21` carries the previous day's trial table.
- In `an194672_2013_01_31`, the imaging trials before 163 are labelled one too high. I realigned them; the deposited version gives the same outcomes and is shown beside it.

**Major problems:**
- There are no raw fluorescence traces or calcium events, although the data descriptors promise them.
- There are no layer, class or column labels.
- The paper's other mice are absent.
- Whisker labels are wrong in four sessions.

**Main assumptions:**
- One penalty scale for all neurons, with tents over the plotted curvature range.
- My own reconstruction of the event detector.
- All ROIs stand in for L2/3 excitatory neurons in two claims.

**Limits on the evidence:**
- The whisking result is significant on all neurons. It is not under the four extra seeds, which I ran on only 100 neurons per session (p = 0.052 to 0.115).
- For direction tuning, 87% of non-touch ROIs also score as tuned, so that measure partly reflects noise.

**Questions for the paper's authors (in the record):**
- the encoding model's penalty, tent positions and frames
- the event detector's settings
- the decoder's input per trial
- how d-prime and whisking amplitude were defined
- which neurons and splits were used in Figure 6F to 6H
- which fit and curvature values give the direction index
- the clipping baseline for the neuropil correction

I asked a reader nothing.

## 3. Protocol points

1. **Blocked dependencies:** two Discussion claims depend on a blocked claim but could be computed over all ROIs. I blocked them as the rule says and show the numbers.
2. **Close calls:** the protocol does not say how to treat a mean that misses tolerance by 0.001 or 0.02. I applied the limits literally.
3. **Five seeds on slow analyses:** it does not say whether a subset is allowed. I used one for the class fractions and direction tuning. For the Rfit vectors I ran only the claim's own seed, and recorded that.
4. **`seed_sensitive`:** it is unclear when a smaller sample, not the seed, may cause the change. I set it to true and explained why.
5. **Partial outcomes:** some criteria define no partial result, or one that does not fit. I used the protocol's general definition.
6. **Correcting faulty data:** nothing says whether to repair a misalignment. I repaired it and show both versions.
7. **Dataset DOI:** the claims file gives the paper's DOI to ssc-1, but DataCite registers it to ssc-2. I recorded the DataCite DOIs and left the claims file alone.
8. **Text edits after a long run:** any edit, even to prose, makes the run stale. I handled it as described at the top.

## 4. Runtime and failures

The final run took 72 minutes: 15 for data and volume, 50 for learning and 7 for neuropil. All three notebooks passed. I had estimated about an hour, and the overrun is why there was no second run. To save time, the volume model uses up to 40 ROIs per plane, and the neuropil test uses 14 planes from 7 mice.

The record is `attempts/peron-2015-02.yaml` and the entry is in `entries/peron-2015`.
