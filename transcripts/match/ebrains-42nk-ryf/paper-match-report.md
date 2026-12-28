I gave both papers a verdict in `papers/match/ebrains-42nk-ryf.yaml`, and the file passes validation.

- **doi:10.1016/j.cub.2021.12.020** ("Olivocerebellar control of movement symmetry"): **partial**.
  - **Deciding evidence:** the dataset's three creators (Romano, Zhai, De Zeeuw) are the paper's first, second and last authors. The dataset holds Purkinje cell complex and simple spikes from Crus1 and Crus2 recorded during spontaneous whisking. That matches the paper's abstract: "complex spike activity is correlated with a prominent left-right symmetry of spontaneous whisker movements within parts, but not all, of Crus1 and Crus2".
  - **Why not primary:** `paper/` had no text for this paper. I worked from the Europe PMC abstract, and the publisher page returned a 403, so I never saw its data statement or Methods.
  - **What is missing from the dataset:** whisker movement is "averaged across whiskers", but the symmetry findings need separate left and right traces. The paper's optogenetic, cerebellar nuclei and tracer data are not in the dataset either.

- **doi:10.1016/j.celrep.2020.107867** ("Functional Convergence of Autonomic and Sensorimotor Processing in the Lateral Cerebellum"): **other_data**.
  - **Deciding evidence:** the findings rest on respiration recorded with an abdominal pressure sensor, under whisker pad air puffs, optogenetics and in a knockout mouse line. The dataset has no respiration signal and no stimulation; it only covers free whisking.
  - **Where the data are:** the paper says "Data are available upon reasonable request from the Lead Contact" (Laurens Bosman, Erasmus MC). `data_in` records that.

The Current Biology paper is the one an attempt would use. Separately, a 2025 Nature Communications paper by Romano et al. (https://doi.org/10.1038/s41467-025-64592-8) names this dataset as holding "part of the data used for this paper". The archive does not link that paper to the dataset, so it is not in the match file.
