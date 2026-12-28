**Verdict for EBRAINS:HT6M-VF:** the one linked paper is `partial`, so an attempt can use it. The match file passes validation.

**doi:10.1016/j.celrep.2020.107636 (Meijer et al. 2020): `partial`**

- **Deciding evidence:** the dataset holds fewer animals than the paper used.

  | | Paper | Dataset file list |
  |---|---|---|
  | Mice in total | 9 | 6 |
  | Mice with V1 | 8 | 5 |
  | Mice with AL | 7 | 4 |

- **Why it is the paper's own data:** the archive description matches the paper on areas (V1 and AL), the audiovisual detection task, two-photon imaging and main findings. All four dataset creators are authors of the paper.
- **What can be tested:** the behavioural, V1 and AL findings, on that subset of mice. Statistics across mice will not match the paper's numbers exactly.

**What is uncertain**
- The paper does not name this dataset. It says its data are "available from the Lead Contact upon request", so the match rests on content and authorship.
- The metadata does not say whether pupil recordings are included.
- The computational model is on ModelDB, not in this dataset.
- The EBRAINS dataset page timed out twice. I used its entry in `targets/ebrains.json`, which includes the file list, and the DataCite record for its DOI. I opened no data files.

The paper names no other dataset as holding the remaining mice, so I left `data_in` out.
