The round-1 revision of `racz-2025-01` is done: two outcomes changed, and every point in the verifier's report is fixed or answered. Both notebooks passed a clean run (51 and 35 minutes) and the entry check gives 0 errors. Nothing is committed.

## Outcomes changed
`fig3-bimodality-hc` and `fig3-bimodality-sz` go from partially reproduced to **not reproduced**, as the verifier judged. The high range is steeper at all 55 channels, where the paper has 36 and 35, and the criterion has no partial outcome. The verifier agreed with the other 14, which stand.

The attempt now has 6 reproduced, 5 partially reproduced and 5 not reproduced.

## Added or corrected
- **Filter bias:** on noise with a single slope, the Methods' filter makes the high range look steeper by 0.55 or 0.73, depending on how its order is read.
    - With that effect removed, the raw EEG shows the Figure 1 pattern and the Figure 3 topography, with 43 to 46 significant channels.
    - The text now calls the Figure 1 and 3 outcomes failures of the described preprocessing, not contradictions of the paper.
- **Component removal:** a new notebook, `preprocessing_controls.ipynb`, repeats the authors' filters with five ICA seeds and one ICA run to convergence. No channel is bimodal in any of them.
- **Dorsal attention result:** it stays partial but is fragile. The unadjusted p is above 0.05 in 4 of 10 seed runs, and in all 10 without log interpolation.
- **Filtering the whole recording first:** this leaves the bimodality and dorsal attention results as they were. The somatomotor p drops to 0.0489 (one seed), which is noted but does not change the outcome.
- **Shared recording:** every claim that uses patients is now also run without `sch_021` and without `sch_002`. In the authors' own EEG, the SZ count of 35 falls to 29 without either.
- **Smaller fixes:**
    - Filling the two missing patient values is now stated as an assumption.
    - The relevant lines of the authors' script are printed.
    - Conclusions that depend on the ICA seed now say so.

## Not done
- **Comparison with MATLAB's EEGLAB and MARA:** MATLAB is not available here. With the authors' filters, my cleaned EEG correlates with theirs at only 0.49, against 0.85 between two of my own seeds. A difference between my Python versions and the originals is therefore not ruled out, and the notebook says so.
- **One wrong last digit:** the rejected-components conclusion says 0.997 where the output shows 0.998. Correcting it needs another 86-minute run, which did not fit. It is noted in the record for the next revision.
- **Questions for a reader:** none, since the verifier found no misreading of the paper.

Some filter (b) values moved slightly from the first run because the ICA is sensitive to the processor. The conclusions use the new numbers.
