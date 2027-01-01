The round-1 revision of `moradi-2023-01` is done: no outcome changed, and the verifier agreed with all 28. The full re-run passed with no errors, its output matches the conclusions, and the entry's checks report 0 errors. Nothing is committed.

## Outcomes
- **Seed marks:** two outcomes are now marked as changing with the sorter's seed, `fig5-vrd-tg-inconsistent` and `disc-isi-genotype-dissociation`. The mark was removed from `methods-pca-variance`.
- **Spike claims are weak evidence:** the summary now says this, including for those marked reproduced. Nine of the 12 change with the seed.

## Added or corrected
- **Peak detector:** `auto` does not follow the Methods, as the text had claimed; it is now stated as an assumption. The Methods' global detector is run properly on every seed. It keeps only 1 to 4 TG units, too few to test the claims under three of five seeds.
- **Noise units:** two of the 24 units fire above 150 Hz and are probably noise. Without them, random forest accuracy on the van Rossum distance falls from 100% to 65% or less.
- **TG3 and TG2_D2:** TG3 is also sorted without its bad channels, which leaves no usable unit. TG2_D2 is now sorted afresh under every seed.
- **Filter:** the authors' form of the 0.1 to 300 Hz filter diverges in all 20 recordings in SciPy.
- **Other additions:** tests on one value per rat, the adopted readings printed in their cells, and a table of every spike claim under every run.
- **Findings:** three are new: noise in TG2_D2 from about 360 s, the detector mismatch and the filter. The one that said there was no video is corrected; every session has one.
- **Questions for a reader:** `questions/moradi-2023.yaml` has three, on the detector, the range of k, and channel averaging.
- **My own errors:** the sorter did not repeat under a fixed seed, so all spike numbers were made again. Two earlier full runs failed, one on a sort-error bug and one most likely from lack of memory; both are fixed.

## Not done
- The original filter was not tested in MATLAB, which is not available here.
- The units were not curated by hand.
- `entry.yaml` still says 45 minutes, but the final run took 57. Changing it would have invalidated that run, and there was no time for another.
- The final run's first cell also prints some harmless Tridesclous deprecation warnings.
- An attempt to clear my scratch folder was denied; it wasn't needed.
