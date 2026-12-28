Round 1 of `linde-2025-01` is answered and ready to hand over. The full run passes on all three notebooks (18 s, 81 s and 596 s), and the entry check gives 0 errors. Two full runs gave the same numbers, and I read every conclusion against the executed outputs. Nothing is committed or pushed.

## Outcomes
No outcome label changed. I agree with the verifier on 54 of 56 claims. The two disagreements are recorded with reasons:

- **`fig1ij-low-frequency-shift`: I keep reproduced; the verifier has partially reproduced.**
  - It depends on whether a small KO peak at 56 Hz counts. Its prominence is 2.2 points, with an SEM of 5.0, and it is gone at a threshold of 3 points.
  - The outcome is now marked as resting on an assumption, and the conclusion says when the verifier's reading would follow.
- **`fig4ef-pv-output-shift`: I keep not reproduced; the verifier has partially reproduced.**
  - The claim's seed gives no rise toward layer 4, but three of the four other seeds and one alternative naming cutoff do.
  - Across the seeds, the rise appears only when one pair, NEGR1-NEGR1, fails CellChat's permutation test in control and passes in KO.

The "depends on the seed" mark was added to `edfig7-excitatory-proportions` and `fig5b-pv-opc-decoupling`, and removed from `fig4ef-pv-input-decline`.

## Corrected
- **Nuclei clusters:** they depended on the processor, so the verifier read different numbers from those in my conclusions. The clustering steps are now fixed, and two processor code paths give identical clusters. All nuclei conclusions are rewritten.
- **Visual AUC window:** the verifier is right that the authors' code names 0 to 35 ms. The stored values do not fit that window (rank correlation -0.03), but they do fit 0 to 200 ms (0.82).
- **Figures 1b to 1d:** the conclusions now say the results depend on the authors' selection of units at all depths. For Figure 1d they also cover the noise clusters.
- **Water maze:** all six sessions are now the main reading.
- **Other caveats:** the rebound, urine sniffing, nest building, task learning and mounting conclusions now state the limits the verifier raised.

## Added
- **Electrophysiology:** mixed-model p-values beside the rank-sum tests of units, CSD and LFP maps, LFP traces and spectra.
- **Behaviour:** all 35 genotype labelings of the task mice, and the workbook's original column names.
- **Nuclei:** a grid of naming cutoffs, and probabilities before the permutation filter for the pairs that decide outcomes.
- **Record:** three findings at the end of the list, and the round-1 `verifications` block with all 56 claims.

## Not done
- **CellChat port against the R package:** R is not available here, so the port was checked only by reading the source. The notebook says so.
- **Other processor types:** one further code path crashes on this machine, so only two were tested.
- **`questions/linde-2025.yaml`:** not created, because the verifier found no place where the claims file misreads the paper.
