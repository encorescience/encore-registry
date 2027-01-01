The round 1 revision is finished: 47 of the 54 claims are now tested, up from 34. The clean run of `entry.py all` passed on both notebooks (47 and 22 minutes), and `entry.py check` gives 0 errors. The recorded outcomes match the notebook outputs, and nothing is committed.

## Outcome changes
None of the 34 outcomes tested in round 1 changed; the verifier had agreed with all of them.

The verifier was right that `too_large` was not justified for the 17 fMRI claims. I built the preprocessing in Python, in place of SPM12 and TOPUP, and 13 of the 17 are now tested in a new notebook, `reproduce_roumi_2023_fmri.ipynb`:

| Outcome | Claims |
|---|---|
| Reproduced (2) | `fig3a-habituation-positive-network`, `table1-habituation-negative-network` |
| Partially reproduced (9) | `fig4-deviant-negative-network`, `fig4-detected-deviants`, `fig3a-roi-habituation-linear`, `fig3a-roi-habituation-quadratic`, `fig3a-roi-deviant-linear`, `roi-detected-deviants`, `fig3b-time-course`, `fig3b-ips-chunk-number`, `fig5a-overlap-math` |
| Not reproduced (2) | `fig3s1-standard-trials-network`, `roi-deviant-quadratic` |
| Still blocked (4) | The `fig5b` claims, because the region masks are not public |

- **Fragile fMRI outcomes:** five would differ if only the 16 participants with complete recordings were used. `fig5a-overlap-math` also changes if the participant excluded for movement is put back.
- **Reason code for `fig5b`:** the checker does not accept `data_missing` for these claims, so they are recorded as `other` with the reason written out. A web search found papers listing peak coordinates, but no mask files ([Pallier 2011](https://pallier.org/lectures/Brain-imaging-methods-MBC-UPF-2017/papers-for-presentations/Pallier%20et%20al.%20-%202011%20-%20Cortical%20representation%20of%20the%20constituent%20structu.pdf), [Amalric and Dehaene 2016](https://www.unicog.org/publications/Amalric%20Dehaene%20fMRI%20of%20math%20and%20language%20in%20professional%20mathematicians%20PNAS%202016%20plus%20SI.pdf)).

## Added or corrected
- **Seeds:** the ICA start and the permutation seeds are now varied separately. The ICA start causes all the instability in the five regression claims. The notebook now says that all MEG claims share the same ICA starts.
- **0.1 Hz filter:** the outcome it would give is printed for every MEG claim. Four would change: `fig6s2-complexity-controlled-standard`, `fig7b-delay-with-complexity`, `fig8a-pairsalt-nested-context` and `fig8a-habituation-deviant-like`. I kept the main outcomes because the claims file sets no added filter.
- **No epoch rejection:** this check is added for the evoked response and regression claims. Both clusters for standard sounds disappear without rejection.
- **`fig7b-delay-with-complexity`:** it now uses the first local minimum, with the old choice beside it. Both give a partial result.
- **`fig6s4-transition-regressor-latencies`:** the curves and largest peaks are printed, and the result is described as weak evidence.
- **Deciding choices:** the text now says where the false-alarm count or the fitting method decides an outcome. The AIC problem in the paper is described as an inference.
- **New findings on ds004482:** 18 image files are cut short in the archive, and the two field map directions are swapped in the file names.

## Not done
- **`autoreject`:** the package itself was not run; the check without rejection stands in for it.
- **ICA component maps:** maps per participant are not shown.
- **Questions file:** none was needed, as the verifier found no misreading that changes a tested outcome.
