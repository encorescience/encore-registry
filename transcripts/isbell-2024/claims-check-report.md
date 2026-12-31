The claims file for `isbell-2024` is ready for an attempt (`ready: true`). I corrected several method details and statements and added one missing claim.

**Checker:** `claims/isbell-2024.yaml: 25 claims, 15 quotes, 37 statistical values, 6 problems`

The 6 problems are interval bounds in `one-task-vs-both-tasks`. They come from Table B of the supplement (docx), which the checker does not read. I read them there and they are correct. All other statistics and expected values match the paper. I also read the paper's OSF scripts and data dictionary, but opened no data.

**Changes, by claim**
- **All criteria that said "under one reading":** this let any choice of an open method succeed, which the protocol does not allow. They now use "the adopted reading", defined in the opening comment.
- **`one-task-vs-both-tasks`:** the statement now includes gender, as the paper's sentence does. The criterion says why gender is not judged.
- **`mmn-amplitude`** (its processing steps also serve `p3b-amplitude`):
  - Step 3 now says which channels the 300 uV rejection tests, and that bad channels still enter the ICA.
  - The Methods' ICA channel set is now the main version. The code, which leaves out the mastoids, is a variant.
  - The four channels named in the code are called "SME outliers" there, so matching them to the Methods' four bad channels is now marked as a reading.
- **`mmn-amplitude`, `p3b-amplitude`:** "all 27 scalp channels" is now "all scalp channels". The scripts number only 26 recorded ones, and Cz was the online reference.
- **`erp-data-quality`:** the better supported reading is now named.
- **`dprime-performance`:** the better supported reading is now named. I also removed "high", which the paper does not say about performance.
- **`robust-to-dprime-outlier`:** the criterion now also covers the correlations with P3b and d', because the paper reran all visual oddball analyses. The rule for "consistent" is marked as the reader's own.
- **`participant-education-null`:** new claim, for a finding stated in the Discussion and shown in Table 2.

**Still open**
- **Averaging and artifact channels:** the paper does not settle which frequent tones were averaged or which channels were tested for artifacts, because those files are not deposited. The criteria name the readings.
- **d' scoring:** the paper does not say how missing or out-of-window responses count. The author must state the choice as an assumption if the outcomes differ.
- **Inconsistencies in the paper:** the d' outlier (z below -3.29) does not fit Table 1's minimum (z = -2.2), and the beta of .87 in Table 3 looks like a misprint. Both are noted in the file.

Nothing was committed or pushed.
