The round-1 revision is written, but **the dPCA notebook has not completed a full run through `tools/entry.py`**. `tools/entry.py check` gives 0 errors, and nothing is committed or running.

**The run**
- **What happened:** `entry.py all` hit my time cap while in the dPCA notebook, after the main and decoding notebooks had finished. I ran the PLV and SFC notebooks separately with the same command it uses, and both finished.
- **Comparison:** those four notebooks match the numbers in the conclusions. The one difference is a cluster at P = 0.04995 in a side table, now excluded by rounding; no conclusion uses it.
- **dPCA cause:** its parallel workers each started several threads. In a small timing test, one thread per worker took 8 s, and the default had not finished after 100 s. The first cell now sets one thread.
- **What the dPCA conclusions rest on:** the numbers for Fig. 4A to 4C and fig. S3d come from a development run on cached data. A shortened run gave the same speed pattern for the added kernels. The README and the record's responses for these four claims say this.
- **Still to do:** `entry.py all` needs another run. `executed/` has no current dPCA copy and still holds an old `result.json` and regions_b copy. I did not build the handover folder.

**Outcomes**
- **Changed:** only `neurons-recorded`, from not reproduced to partially reproduced. The G-Node deposit holds 39 units that the dandiset lacks. With those, and fusiform units counted as entorhinal, the paper's counts come out exactly.
- **Kept, with the disagreement recorded:** `fig6-power-unchanged-individual-band` stays not reproduced; the verifier would say partially.
- **Fig. 4B:** still partially reproduced, but it now rests on an assumed kernel and one of the two z-score readings.

**Corrected and added**
- **Corrections:** dPCA smoothing at the trial edges, the spike-field coherence calculation, and the regularization choice for dPCA.
- **New analyses:** a PLV notebook covering the method details the paper leaves open, with chance rates. The decoding and dPCA claims now have their own notebooks, which replace `reproduce_boran_2019_regions_b.ipynb`.
- **Record:** all 36 claims have the verifier's view and my response.
- **Questions:** I added three to `questions/boran-2019.yaml`: how the individual band is defined, the 15% in Fig. 2C, and the first three ranks in fig. S3d. No claim's statement, expected values or criterion changed.
