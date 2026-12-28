**doi:10.1016/j.cub.2025.09.053**, "Behavioral and circuit principles of temperature gradient navigation": `partial`

- **Deciding evidence:** the paper's key resources table lists "Constant temperature behavior 30 °C", "This study", with this dataset's DOI and version (`10.48324/dandi.000704/0.250814.1915`).
- **Why not `primary`:** this is one of ten uniform temperature conditions, so only the findings on swimming at a uniform 30 °C can be tested on it. The archive describes it the same way: "Fish swimming behavior in light at constant 30C".
- **Where the rest is:**
  - The other uniform temperatures are in DANDI:000697 to 000703, 000705 and 000706.
  - The gradient experiments behind the main navigation findings are in DANDI:000707 (cold) and 000708 (hot).
  - The calcium imaging is in DANDI:001337 (medulla) and 001339 (trigeminal).
  - Processed data, model fits and simulations are in five Zenodo records. All of these are in `data_in`.
- **Uncertain:** Table S1 counts 40 experiments at 30 °C, while the archive lists 20 subjects in 20 files. Two fish swam at a time in separate lanes, which could explain the factor of two, but the metadata do not say so. The match file records this.

`papers/match/000704.yaml` passes validation. I did not open any data files, and nothing was committed or pushed.
