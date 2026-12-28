**The claims file for `dimitriadis-2018` is ready for an attempt (`ready: true`).** I corrected it from the paper, the supplement and the authors' code at the cited commit.

**Checker:** `claims/dimitriadis-2018.yaml: 27 claims, 27 quotes, 1 statistical values, 0 problems`

The expected values and statistics already matched the paper. I left them, and all existing ids, unchanged.

## Changes by claim
- **`units-seven-regions` (new):** the abstract's finding of more than 1000 neurons across 7 regions on one shaft had no claim.
- **`fig4-poke-clusters`:** the file said the code sums p-values as its cluster statistic, but the nose-poke scripts use cluster area.
    - I added the code's adjacency, per-trial scaling, window length and minimum cluster size.
    - Permutation counts now follow the scripts.
- **`fig6b-self-similar-regions`, `fig6c-six-of-72-clusters`, `suppfig4-cluster-spread`:** the DBSCAN epsilon of 0.025 only has meaning on a given scale. The code scales each axis from -1 to 1, and this is now stated.
- **`fig6b-self-similar-regions`, `pca-variance-explained`:** the code's fired-or-not input applies to Animal 2. The full-probe scripts for Animals 1 and 3 sum the rates.
- **`fig4-poke-time-and-regions`:** region boundaries now cite the code's constants.
- **`noise-active-groups`:** a code comment says the files are already filtered, so the steps are not to be applied twice.
- **Noise convention (header):** the Results say RMS and the Methods give a median-based sigma. Sigma decides, and RMS is a variant.
- **Header:** I added the paper's own link for the ultra-dense survey and the code folder with the full-probe scripts.
- **Paragraph numbers corrected:**
    - `fig7a-13-fold-density`, `suppfig5-impedance` and `ultradense-noise-saline` (2 to 3)
    - `fig7b-adjacent-electrodes` (3 to 4)
    - `suppfig4-cluster-spread` (7 to 6)

## What remains open
- **Figure 7B:** the paper does not give the recordings, units, filter or amplitude measure, or say when an electrode "detects" a neuron.
- **Reduced densities:** the electrodes kept are not listed in the paper or the code read. The paper also gives both 4 and 8 as the reduction for Sparse long.
- **Rules not from the paper:** the paper judges `probe-reuse-same-quality`, `spike-spread-40-electrodes`, `fig4-order-across-animals` and `fig6b-self-similar-regions` by eye or without a stated rule. Their decision rules are this file's choices.
- **Missing data:** the paper names no deposit for the chronic recordings or the saline measurements, so those claims may be blocked.

These points are also recorded under `checks`. Nothing was committed or pushed.
