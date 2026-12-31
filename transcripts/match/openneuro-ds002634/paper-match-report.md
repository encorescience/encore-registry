**doi:10.1093/cercor/bhaa182, "Mapping Human Laryngeal Motor Cortex during Vocalization": `primary`** (`by: agent`)

- **Deciding evidence:** the dataset's README lists this paper among its "Main data papers". It has a section, "Data related to Eichert et al. 2020 Cerebral Cortex", that maps Figures 1C to 5 to files in the dataset.
- **Agreement with the paper:** both have 20 subjects and the same two speech tasks. `ArtVoc` is the basic localizer and `Factorial` is the syllable production task. First author Eichert and senior author Watkins are the dataset's named authors.
- **Why the checks could not settle it:** the paper has no data availability section and never names the dataset. Its only statement is on code, which points to the same `project_larynx` GitLab project the README links.

**Limits for the attempt:**
- The hand localizer scans are not in the dataset's file list, so the hand activation cannot be recomputed from raw scans.
- The raw multiparameter mapping images are not listed either. Those maps are there only as derived surface files, so findings on them must start from the derivatives.

**Other papers in the README:** it also names two main data papers that the registry does not link to this dataset. I did not judge them, since they were not on the list:
- doi:10.7554/eLife.53232
- doi:10.1007/s00429-020-02180-w

The match file passes validation. I opened no data files.
