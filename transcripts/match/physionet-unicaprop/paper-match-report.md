I gave the one paper a verdict of `partial`, and `papers/match/physionet-unicaprop.yaml` passes validation.

**doi:10.1038/srep40353** (Sollai et al. 2017, Sci Rep), `partial`
- **What decided it:** the dataset page asks users to cite this paper. Its recordings match the paper's method: tongue biopotentials recorded during stimulation with 3.2 mM PROP, sampled at 2048 Hz and low-pass filtered at 6 Hz.
- **What the dataset holds:** filtered recordings for 39 of the paper's 45 volunteers, with each subject's gender and PROP taster class. The findings on signal amplitude and rate by taster status can be tested on these.
- **What it doesn't hold:** the TAS2R38 genotypes, fungiform papilla densities and bitterness ratings. The paper's findings on genotype, and on how the signals correlate with papilla density and bitterness, depend on these. The paper's only data statement says the data are "available from the corresponding author upon request", and it names no other dataset.
- **Uncertain:** the dataset page says these 39 recordings are the ones used in a later classifier paper by the same group. That may explain why it has 39 subjects and the paper has 45.
