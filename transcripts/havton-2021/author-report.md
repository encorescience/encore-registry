The attempt on Havton et al. (2021) is written and handed over for verification: 7 claims reproduced, 1 partially reproduced and 22 blocked. The entry passes its checks and runs cleanly in 79 s. Nothing is committed.

## 1. Outcomes

| Claim | Outcome | Key numbers |
|---|---|---|
| fig5d-ratio-higher-abdominal | reproduced | 4.98 cervical, 33.4 abdominal, exact p = 0.0025, as printed |
| fig5e-g-ratio-no-difference | reproduced | 0.417 and 0.424, p = 0.755 |
| fig5f-remak-ratio-no-difference | reproduced, on an assumption | 23.3 and 21.7, p = 0.876 |
| majority-unmyelinated | reproduced | 79.8% and 96.7% |
| fig2d-cervical-unmyelinated-interspersed | reproduced | unmyelinated axons outnumber myelinated fibers in 7 of 7 samples |
| fig3abc-abdominal-sparse-myelinated | reproduced | 3.6 to 13.1% of the area; tested on EM, not light microscopy |
| fig3kl-abdominal-em-unmyelinated-dominate | reproduced | holds in 5 of 5 samples, narrowly in 012-4 (13.6% against 13.1% of the area) |
| fig2-cervical-em-preservation | partially reproduced | 3 of 5 structures seen in both donors |
| fig4c (2 claims), fig4f (2 claims) | blocked, `metadata_insufficient` | the areas of Figure 4 are not marked |
| fig5a, fig5b, fig5c, table1-intersubject-variability, sexes-overlap | blocked, `data_missing` | no whole-nerve endoneurium areas |
| donor-age-by-sex | blocked, `data_missing` | 10 of 27 donors present |
| Figure 1 (7 claims), fig2abc, Figure 3D to 3J (4 claims) | blocked, `data_missing` | no light micrographs or perineurium outlines |

## 2. The dataset, assumptions and questions

**Link to the paper.** These are the paper's contours. In all 12 samples, Table 1's myelinated and unmyelinated numbers are the deposited counts times one common factor.

**Problems in the data**
- **Scale of 008-3 (major):** the stated scale makes everything in the image about 2.5 times too small. The paper used the same scale, so abdominal subject 1 in Table 1 may be affected.
- **Missing data (major):** there are no light micrographs, perineurium outlines or whole-nerve areas.
- **Figure 4 areas (major):** they are not marked, and no window of the contours matches both the printed counts and the printed sizes.
- **Minor:**
  - The mean cervical region area is 5630 µm²; the paper gives 5435.
  - `025-2.xml` is not valid XML.
  - Two samples have slightly different scales in the image and contour files.
  - Descriptions and labels are missing.

**Problems in the paper**
- The G-ratio "±" values are standard deviations, not standard errors.
- One sentence in the Results reverses the direction of Figure 5D.
- The Results say EM was done on 8 subjects, but there are 10 donors.

**Assumption (fig5f).** I counted a Schwann cell nucleus as belonging to a myelinated axon when it lies within 0.2 µm of a sheath. I set this by eye after seeing the counts Table 1 implies, so the match with Table 1 is not independent support. Gaps of 0.10 to 0.20 µm give "reproduced". Other gaps up to 0.4 µm would give "partially reproduced", and 0.5 µm "not reproduced".

**Questions for the paper's authors**
1. How was a nucleus judged to be associated with a myelinated axon?
2. Where are the areas of Figures 4A and 4D, and how were their diameters computed?

I asked no reader questions.

## 3. Protocol points

1. **Claims judged by eye:** the protocol doesn't say how to record a judgement. I showed fixed image windows and said they were chosen by eye.
2. **Criterion asking for judgement on the image (fig5f):** this conflicts with computing every result from the data. I used a distance rule and checked it by eye.
3. **Setting an assumption after seeing the paper's values:** there is no rule for this. I disclosed it and showed the full range of thresholds.
4. **Figures:** claims that depend on finding a figure's area can't be tested from text alone. I searched by content and did not fetch the figure from elsewhere.
5. **`data_missing` or `metadata_insufficient`:** the choice is unclear when an area may be present but can't be found. I used `metadata_insufficient`.
6. **Severity of a wrong scale:** it fits both `critical` (nothing in the files shows it) and `major` (off by a small factor). I used `major`, which the table names for scales.
7. **SHA-256 in the header:** a file read in part can't be checked. I listed the manifest's value and marked it unchecked.
8. **Checksum encoding:** `sparc.md` is right that the manifest uses base64. The header gives hex, as the target list does.

## 4. Runtime and failures

- The session took about 30 minutes, from 16:38 to 17:08 UTC.
- The first full notebook run took 198 s because one figure was slow to draw. After a fix, the results were identical in 75 to 79 s.
- No notebook run failed.
- Git also lists untracked files I did not create: `.bashrc`, `.mcp.json`, `.idea`, `scripts` and similar. Most look like sandbox placeholders. The commit should include only `entries/havton-2021/` and `attempts/havton-2021-01.yaml`.
