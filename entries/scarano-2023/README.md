# Scarano et al. (2023) from Figshare 22312216

Tests the findings of [Scarano et al. (2023)](https://doi.org/10.1038/s41598-023-30796-5) on
[FIGSHARE:22312216](https://doi.org/10.25377/sussex.22312216.v1), version 1, which holds the stinging assay, the
electroantennogram (EAG) amplitudes and the calcium imaging curves of Figures 1 to 3. The antennal lobe model of Figure 4
is not in the dataset. It is rerun from a rewrite of the paper's code
([tnowotny/bee_al_2021](https://github.com/tnowotny/bee_al_2021), commit c07d766).

| Claim | Outcome |
|---|---|
| IAA raises stinging from 15 to 50% | Reproduced (assumption) |
| Geosmin alone does not change stinging | Reproduced |
| Geosmin 10^-6 lowers stinging with IAA to 25% | Reproduced (assumption) |
| That mixture does not differ from the control | Reproduced |
| Geosmin 10^-3 does not suppress stinging | Reproduced |
| That mixture is above the control | Reproduced |
| EAG: geosmin alone is detected at 10^-4 and 10^-3 | Reproduced |
| EAG: geosmin alone is not detected at 10^-6 and 10^-5 | Reproduced |
| EAG: geosmin 10^-4 and 10^-3 add to IAA 10^-3 | Reproduced |
| EAG: geosmin 10^-6 lowers IAA 10^-3, not significantly | Reproduced |
| EAG: geosmin 10^-5 lowers IAA 10^-1 | Reproduced |
| EAG: that reduction is in 18 of 24 bees | Partially reproduced |
| EAG: geosmin 10^-6 has no effect on IAA 10^-1, 10^-3 has | Reproduced |
| EAG: mixtures with IAA 10^-1 are below the sum | Reproduced (assumption) |
| Imaging: ten glomeruli respond to geosmin 10^-6 | Reproduced |
| Imaging: geosmin activates more glomeruli than floral odours | Partially reproduced |
| Imaging: responses to geosmin vanish at 10^-3 | Partially reproduced |
| Imaging: glomeruli 19 and 36 differ between geosmin levels | Partially reproduced (assumption) |
| Imaging: glomerulus 28 does not | Reproduced |
| Imaging: glomeruli responding to IAA respond to geosmin | Reproduced |
| Imaging: geosmin 10^-6 changes the IAA response in 49 and 52 | Reproduced |
| Imaging: glomerulus 19 does not reach significance | Reproduced |
| Imaging: geosmin 10^-3 changes only glomerulus 43 | Reproduced (assumption) |
| Imaging: glomerulus 52 differs between the mixtures | Reproduced |
| Imaging: mixtures equal the sum of the single responses | Reproduced |
| Imaging: the pattern is similar across bees | Reproduced |
| Model: "Geosmin" is non-monotonic, "IAA" is not | Reproduced |
| Model: broad profiles are less monotonic | Reproduced |
| Model: breadth decides | Reproduced |
| Model: mixtures are sub-additive in receptor neurons | Reproduced |
| Model: overlap sets the interaction | Reproduced |
| Model: patterns resemble the imaging | Partially reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences
from the paper's method.

Three partial outcomes depend on a choice the paper does not settle. Glomerulus 19 has the printed t when frame 30 is added
to the README's stimulus frames. Geosmin activates more glomeruli than each floral odour, but whether the floral odours
stay at 4 or fewer depends on the response threshold, which the paper does not give; a bar of 1.79% would meet the claim. In
the model, adding "Geosmin" 10^-3 sharpens the response to "IAA" in the five strongest
glomeruli but not on average in the strongest tenth, the claims file's measure; `questions/scarano-2023.yaml` asks a reader about it.

**Checks made.** File MD5s against the archive; stinging totals against the scores of the two bees; missing values;
repeated imaging traces, EAG rows and stinging rows; dyads per group on each day; units of the EAG; the baseline and stimulus frames of the imaging curves; bees per glomerulus against the
paper's degrees of freedom; the simulator's receptor neuron counts against those the authors' notebook printed, and its
noise table against numbers drawn one by one.

The attempt record is [`attempts/scarano-2023-01.yaml`](../../attempts/scarano-2023-01.yaml).

- `data_scarano_2023.ipynb`: the 26 claims on the deposited data. Under a minute.
- `model_odours_scarano_2023.ipynb`: ten runs of the model with 100 odours, three claims. About 50 minutes.
- `model_scans_scarano_2023.ipynb`: breadth scan and receptor neurons, three claims. About 35 minutes.
- `bees.py`: loading the three files, and the stinging model, EAG tests and imaging tests.
- `alsim.py`: the antennal lobe model in numba.
