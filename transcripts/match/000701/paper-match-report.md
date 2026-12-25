**DOI 10.1016/j.cub.2025.09.053, "Behavioral and circuit principles of temperature gradient navigation": `partial`**

- **Deciding evidence:** the paper's Key resources table lists "Constant temperature behavior 24 °C", from "This study", at `https://doi.org/10.48324/dandi.000701/0.250814.1913`. That is this dataset and this version, and the archive describes it as "Fish swimming behavior in light at constant 24C".
- **Why not `primary`:** this is one of ten uniform temperature conditions, so only findings on swimming at a uniform 24 °C can be tested on it. The main navigation findings rest on the gradient experiments (DANDI:000707 and DANDI:000708) and the calcium imaging (DANDI:001337 and DANDI:001339). All the other datasets the paper names are listed in `data_in`.
- **Uncertain:** the Figure 2 legend gives 30 to 40 fish per uniform temperature, while the archive lists 15 subjects in 15 files. The metadata do not explain the difference, and I noted it in `reason`. Table S1, which the paper cites for experiment counts per condition, may settle it; I did not check it.

`papers/match/000701.yaml` passes validation, and the quotes from the paper match its text exactly. I opened no data files and committed nothing.
