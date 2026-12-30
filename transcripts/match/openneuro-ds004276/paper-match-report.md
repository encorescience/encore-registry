**doi:10.1162/nol_a_00084**, "Auditory Word Comprehension Is Less Incremental in Isolated Words": **`partial`**

- **Deciding evidence:** the paper's Data Availability Statement names this dataset: "Raw data are available at https://doi.org/10.18112/openneuro.ds004276.v1.0.0". The dataset has 18 participants (plus an empty-room recording), which matches the 18 the paper analysed. The dataset's README also says it is described in this paper.
- **What can be tested:** the main single-word MEG findings, namely that phoneme surprisal has a significant effect, cohort entropy does not, and surprisal is stronger than entropy.
- **What cannot:** the continuous-speech results and the comparison between the two experiments. These also need audiobook MEG from 12 other participants, held in Dryad (10.5061/dryad.nvx0k6dv0), which I recorded in `data_in`. That is why the verdict is `partial` and not `primary`.
- **Source of the Dryad DOI:** I took it from the paper's Crossref reference list, because the stored text cites that dataset only as "Brodbeck et al., 2022a".

The other source the checks flagged, OSF u56ea, holds the paper's stimulus information, presentation files and analysis code, so it did not count against the match.

`papers/match/openneuro-ds004276.yaml` passes validation. I opened no data files and committed nothing.
