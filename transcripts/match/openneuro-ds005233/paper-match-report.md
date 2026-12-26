**doi:10.1073/pnas.2306029121 (Washington et al. 2024): `partial`**

- **Deciding evidence:** the dataset's README maps its subject numbers to Bat1 to Bat9 "in the text of Washington et al (2024) and its Supplemental Information". The species group, the two tasks and the 13 bats with structural scans also match the paper.
- **Why not `primary`:** the file list is incomplete against the paper's nine bats.
  - Resting-state scans are there for eight of the nine (none for sub-10).
  - Ultrasonic noise scans are there for six of the nine (none for sub-1, sub-9 or sub-13).
  - No file is labelled for the supplementary echolocation-signal analysis.
- **Uncertain:** the paper's data statement cites a different accession, OpenNeuro ds005229 ("Bat-fMRI", registered by two of the same authors). OpenNeuro denied access to it, so I could not tell whether it is an earlier upload of the same data or holds the missing scans. I listed it in `data_in`.

The match file is written, the validator reported no errors, and the dataset's status is `matched`, so it has a usable paper. I read only archive metadata and file paths, and opened no data files. Nothing was committed.
