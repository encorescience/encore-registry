**doi:10.1016/j.cub.2025.09.053**, "Behavioral and circuit principles of temperature gradient navigation": `partial`

- **Deciding evidence:** the paper's Key resources table lists "Constant temperature behavior 34 °C" at `https://doi.org/10.48324/dandi.000706/0.250814.1916`. That is this dataset at this version. The archive describes it as "Fish swimming behavior in light at constant 34C".
- **Why not `primary`:** this is one of ten uniform temperature conditions. The other nine (DANDI:000697 to 000705), the gradient experiments behind the navigation findings (000707, 000708) and the calcium imaging (001337, 001339) are in other dandisets. `data_in` lists these, along with five Zenodo deposits of processed data and model outputs.
- **What can be tested:** only findings on swimming at a uniform 34 °C, such as the displacement, interbout interval and turn angle distributions in Figure 1C to 1E. Comparisons with other temperatures or with the gradients need the other dandisets.
- **Uncertain:** Table S1 counts 32 experiments at 34 °C, while the archive lists 16 subjects in 16 files. Two fish swam at a time in separate lanes, which could explain the factor of two, but the metadata do not say so. The `reason` field records this.

`papers/match/000706.yaml` passes validation, and I checked the paper quotes against its text. I opened no data files and did not commit or push.
