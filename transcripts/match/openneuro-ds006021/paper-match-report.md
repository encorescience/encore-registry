**doi:10.1162/nol.a.248: `partial`.** An attempt can use this paper.

- **Deciding evidence:** the paper's data availability statement says "Raw neuroimaging data in BIDS format are available on OpenNeuro ( doi:10.18112/openneuro.ds006021.v1.0.1 )".
- **Dataset match:** the archive metadata fits the paper, with 24 native English-speaking adults learning two novel writing systems. They were scanned over two days, with 4 visual and 4 auditory runs, and the named authors overlap.
- **What can be tested:** the main neuroimaging findings, which compare alphabetic and logographic reading comprehension in the scanner.
- **Why not `primary`:** the findings on reading aloud and reading comprehension performance rest on behavioural training and test data. Both the paper and the dataset's README place those data on the Open Science Framework, so `data_in` lists `OSF:nujm3`.
- **Missing runs:** the README says three runs from two participants are left out of the dataset for movement. The paper excluded the same number of runs for the same reason, so this should not affect its analysis.

`papers/match/openneuro-ds006021.yaml` passes validation. I read only the paper and archive metadata, opened no data files, and did not commit anything.
