I've given the one paper a verdict and the match file passes validation.

**doi:10.1162/netn_a_00202** (Domhof et al., "Parcellation-induced variation of empirical and simulated brain connectomes…") is **`partial`**, set `by: agent`.

- **Deciding evidence:** in its Methods the paper names a different EBRAINS dataset as its data: "connectome data have been made available elsewhere (… https://doi.org/10.25493/81EV-ZVT)". That dataset holds the structural connectivity, path-length and functional connectivity matrices.
- **What this dataset holds:** the region-by-region resting-state BOLD signals of the same 200 healthy HCP S1200 subjects. The paper built its empirical functional connectivity from exactly these signals ("one BOLD signal time series per parcel").
- **What can be tested here:** the findings that rest only on functional connectivity, such as how its graph measures vary across parcellations.
- **What needs 81EV-ZVT:** the structural connectivity and path-length analyses, and all the model fits, since those take the structural connectomes as input. I listed it in `data_in` as `doi:10.25493/81EV-ZVT`.
- **One mismatch:** this dataset has 20 parcellations and the paper uses 19, so they may not line up exactly.

The checks had left this paper without a verdict, so there was no checks verdict to correct.
