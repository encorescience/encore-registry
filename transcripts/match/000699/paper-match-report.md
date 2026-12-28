`papers/match/000699.yaml` now has a verdict for the one paper the archive names, and it passes validation.

**doi:10.1016/j.cub.2025.09.053, "Behavioral and circuit principles of temperature gradient navigation": `partial`**

- **Deciding evidence:** the paper's Key resources table lists "Constant temperature behavior 20 °C", source "This study", at `https://doi.org/10.48324/dandi.000699/0.250814.1912`. That is this dataset and this version. The archive's description agrees: "Fish swimming behavior in light at constant 20C".
- **Why not `primary`:** this is one of the paper's ten uniform temperature conditions (16 to 34 °C in 2 °C steps). Only findings about swimming at a uniform 20 °C can be tested on it alone.
- **Where the rest of the data are (all listed in `data_in`):**
  - Other uniform temperatures: DANDI:000697, 000698 and 000700 to 000706.
  - Gradient experiments, which the main navigation findings rest on: DANDI:000707 (cold) and 000708 (hot).
  - Calcium imaging: DANDI:001337 (medulla) and 001339 (trigeminal).
  - Processed data, model fits and simulations: five Zenodo records.

**For the claims step:** the paper's headline findings compare temperatures or concern gradients and neural activity, so few of them can be tested on this dataset alone. An attempt that also used the sister dandisets would cover much more of the paper.

I did not open or download any data files, and nothing was committed.
