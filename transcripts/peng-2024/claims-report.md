I stopped at step 1 of the Reader section and wrote no claims: the supplement, which holds the paper's Methods, is missing. `claims/peng-2024.yaml` does not exist.

**Text read:** the version of record (Science 384, 338–343, 2024), in full from `paper/10.1126-science.adg8828.txt`. It covers the main text, figure legends, references and end matter. The PDF has the same 6 pages and no embedded files, so the supplement is not in it either.

**What is missing:** the supplementary materials listed on page 6 (science.org/doi/10.1126/science.adg8828):
- **Materials and Methods:** the main text has no Methods section and sends the reader to the supplement throughout ("see methods").
- **Supplementary Text:** sections 1 and 2, on the state space analysis and the machine learning tasks.
- **Figs. S1 to S12** and references 39–74.

**Why the claims can't be written without it:** the main text gives results but not how these were computed:
- **Random models:** how the ER, het-ER and spatial-het-ER models were built, including the number of simulations and how cluster probabilities were set. Fig. 1B to 1H, Fig. 2C, 2D and 2F rest on these.
- **Directionality score:** its exact formula and normalisation, and which clusters were included (Fig. 1G and 2C).
- **Motif analysis:** how higher-order, simplicial and cyclic motifs were defined and counted, and how over- and underrepresentation was normalised.
- **Other analyses:** the common-neighbour count, the patient-level measures and the terms of the linear mixed models.
- **Network simulations:** the state space volume metric, scaling and training behind Fig. 3.
- **Results shown only in the supplement:** cluster variability and axon-intact neurons (S1, S2), patient-level checks (S3, S4), the tumour cohort (S5), epilepsy factors (S6), vertical bias across depth and subjects (S7), and interneuron connectivity (S8).

**Code:** the paper says its processed data and code are both in the Dryad deposit (doi:10.5061/dryad.t76hdr87b) and links no separate repository. I did not open it, because this run may not look at the dataset's files. If the code can be supplied separately from the data, it would help settle details the Methods leave open.

**Counts:** 0 claims, quotes, statistics and criteria. I list no open details or readings, because I can't tell what the paper leaves open until the Methods have been read.

**To continue:** add the supplement PDF and its extracted text to `paper/`, then rerun the `claims` role.
