The one paper the archive names for OPENNEURO:ds006253 is `primary`. The match file passes validation.

**doi:10.1038/s41467-025-61744-8** ("Evidence accumulation in the pre-supplementary motor area and insula drives confidence and changes of mind")
- **Deciding evidence:** its Data availability section says "The behavioural and high-gamma activity data generated in this study have been deposited in the OpenNeuro database (10.18112/openneuro.ds006253.v1.0.1)."
- **Supporting evidence:** the dataset's README carries the paper's title. Its 21 subjects match the 21 patients the paper includes, and the task and the 70 to 150 Hz high-gamma recordings match too.
- **Why the checks left it open:** they flagged a second named record, OSF 2KT97. The paper says that record holds only its analysis and modelling scripts.

Limits for an attempt:
- **Raw recordings:** the raw neural data are not in the dataset and are available only on request, so preprocessing before the high-gamma stage cannot be redone.
- **Healthy controls:** the metadata describes only patients. Findings that rest on the paper's 13 healthy controls probably cannot be tested from this dataset.
- **Version:** the paper cites v1.0.1, while the registry targets v1.0.3. I did not compare the two.

I did not open or download any data files.
