**doi:10.1371/journal.pone.0237032: `primary`**

- **Deciding evidence:** the paper's data statement names OpenNeuro ds003008, not ds003114. OpenNeuro has deleted ds003008 with the reason "duplicate dataset" and redirects it to ds003114, so this dataset is the paper's data.
- **Supporting evidence:** the dataset's README says "All the data updated here are published in Plos One" and cites this paper. Its 49 subjects match the 49 women the paper analysed.
- **Text gap:** the stored text in `paper/` has no data availability section, so the script's checks could not see the ds003008 link. I took the statement from the PLOS page and Europe PMC.
- **Not compared:** ds003008's own contents are no longer available, so its equivalence to ds003114 rests on OpenNeuro's redirect. DataCite still lists it with the same title and dataset authors.

`papers/match/openneuro-ds003114.yaml` passes validation. I opened no data files.
