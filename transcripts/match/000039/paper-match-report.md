I recorded one verdict for DANDI:000039, and `papers/match/000039.yaml` passes validation.

- **doi:10.7554/elife.55130** (Millman, de Vries et al. 2020, eLife), verdict **primary**, `by: agent`. The deciding evidence is the paper's Data availability section, which says "The data generated and analyzed in this study are available on DANDI" and cites "Allen Institute – Contrast tuning in mouse visual cortex with calcium imaging DANDI 000039". The Methods match the archive's description: two-photon GCaMP6f imaging in Cux2, Rorb, Rbp4, Ntsr1, Vip and Sst mice, shown full-field drifting gratings in 8 directions at 6 contrasts.

The checks script listed Zenodo:3509134 under `names_others`. That DOI is the paper's citation of the pandas software, not a second dataset, so it doesn't make the verdict partial. I said so in `reason`.
