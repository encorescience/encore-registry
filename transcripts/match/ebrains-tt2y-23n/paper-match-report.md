**doi:10.1016/j.isci.2020.101906: `partial`**

- **Deciding evidence:** the paper's Data and code availability section lists this dataset by title as one of its three derived datasets: "Brain-wide quantitative data on calbindin-positive neurons in the mouse ( Bjerke et al., 2020b )". It says these hold "the final quantitative results per region of interest as presented in this paper".
- **What can be tested on it:** the calbindin counts and densities across the mouse brain.
- **What cannot:** the parvalbumin results in mouse and rat, and any comparison that needs them. Those rest on EBRAINS:bt8x-fn9 (mouse) and EBRAINS:kr92-c33 (rat). The raw calbindin images are in EBRAINS:khnt-kv8. All three are listed in `data_in`.
- **Animal count:** the sources disagree. The paper's Results give n = 5 for calbindin, and the dataset's file paths name five mice (2, 3, 6, 10 and 11). The archive description says four sets of sections, and the supplement says six mice were used for the staining. I noted this in `reason`; it does not change the verdict.

I read only the archive's metadata and file names, and opened no data files. `papers/match/ebrains-tt2y-23n.yaml` passes validation, and nothing was committed.
