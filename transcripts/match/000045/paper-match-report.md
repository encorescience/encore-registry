I judged the one paper as **primary**. The match file `papers/match/000045.yaml` passes validation.

- **doi:10.7554/elife.63711** ("Standardized and reproducible measurement of decision-making in mice", International Brain Laboratory) is the paper behind this dataset.
  - **What decided it:** the dataset's own description names this paper as its source: "Aguillon, V., … (2020). A standardized and reproducible method to measure decision-making in mice. BioRxiv". That is the preprint of this eLife paper. The dataset's description also matches the paper's study: IBL mice, a visual grating at varying contrast, and wheel-turn choices.
  - The checks flagged two Zenodo records the paper names (3644238 and 1472929). Both are software the paper cites (pandas and patsy), not data. The paper's Data availability section points only to data.internationalbrainlab.org.
  - **One uncertainty:** the dataset holds 178 subjects, while the paper reports 140 mice. The paper's mice are probably a subset of the dataset, so an attempt will need to pick out the paper's cohort.
