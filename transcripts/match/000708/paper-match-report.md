**doi:10.1016/j.cub.2025.09.053, "Behavioral and circuit principles of temperature gradient navigation": `partial`**

- **Deciding evidence:** the paper's Key resources table lists "Hot regime gradient experiments", marked "This study", at `https://doi.org/10.48324/dandi.000708/0.250814.1909`, the exact version checked here. The archive describes the dataset as "Fish swimming behavior in thermal gradient from 24C to 32C in the light", which matches the paper's hot regime.
- **Testable on this dataset:** findings on hot avoidance and swimming in the 24 °C to 32 °C gradient. Comparisons between the hot and cold regimes also need DANDI:000707.
- **Held elsewhere, listed in `data_in`:**
  - cold regime gradient: DANDI:000707
  - uniform temperature experiments: DANDI:000697 to 000706
  - calcium imaging: DANDI:001337 and 001339
  - processed data, model fits and simulations: five Zenodo deposits
- **Uncertain:** the paper counts 34 hot regime experiments, while the archive lists 17 subjects in 17 files. The setup has two swim lanes with one fish in each, which could explain the factor of two, but the metadata do not say so. This is noted in `reason`. The match for DANDI:000707 shows the same factor (72 experiments, 36 files).

`papers/match/000708.yaml` passes validation. I opened no data files, and I did not commit or push.
