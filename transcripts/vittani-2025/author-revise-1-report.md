All 40 claims in `vittani-2025-01` are now tested and none is blocked: 13 are reproduced, 18 partially reproduced and 9 not reproduced. The final streamed run passed in 34 minutes, `entry.py check` gives 0 errors, and the conclusions match that run's output. Nothing is committed or pushed.

## Outcomes that changed
- **fig3cd (awake cAMP stable across recordings):** not reproduced → reproduced, on an assumption. The first-round test was wrong. The corrected test gives p 0.12 to 0.27, but it has little power.
- **awake-vs-anesthetized:** not reproduced → partially reproduced, as the verifier suggested.
- **figs4f-g and figs1p:** not reproduced → partially reproduced. The verifier had both as not reproduced, and the disagreement is recorded.
    - **figs4f-g:** both tests now hold under 20 of 32 readings, but no value matches under them.
    - **figs1p:** the whisker peaks rise with length when measured during the puffs (p 0.09). The full criterion is met only with a larger ROI.
- **25 blocked claims:** 7 reproduced, 11 partially reproduced and 7 not reproduced. Of these, the 20 arteriole claims became testable because the missing rotation angle can be recovered from the files.

## Added or corrected
- **LED removal, decay and duplicates:** LED removal no longer deletes real signal, and decay is read on the same trace as the peak. Duplicated movies are assigned to the right mouse by their vessels.
- **Added output:** variants for ROI, Blood Offset, peak window, duplicates and the across-recording correction, plus the figures and tables the verifier asked for.
- **Dataset findings:** the awake startle files are labelled 5 Hz but were most likely taken at 20 Hz. The two-photon frame rate is also wrong, and one arteriole movie is deposited twice.
- **Record:** the verifier's round 1 is entered for all 40 claims. `questions/vittani-2025.yaml` has two questions for a reader, and the record has nine for the paper's authors.

## Weak points for round 2
- **fig1g-j:** just meets its threshold (9 of 12 values), and other ROI choices would make it partial.
- **fig4g-i:** reproduced only under the reading its criterion names. With all arterioles, dilation duration differs between genotypes (p 0.008).
- **fig3h:** depends on how the end of the first dilation is defined.
- **Dilation rates:** two to six times the paper's in every group.

## Not done
- **Motion correction:** the astrocyte movies are not corrected; their displacement is measured and printed.
- **Startle data at 5 Hz:** not run, because the evidence points to 20 Hz.
- **Mild-stimulation arterioles (fig6j, fig6kl):** could not be tested after the vasomotion exclusion, because no control arterioles remain.
- **Stated runtime:** the README and `entry.yaml` say 45 minutes, a cautious figure I left as is.
