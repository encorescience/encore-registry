**The claims file is ready for an attempt (`ready: true`).** I found no wrong statement, quote, statistic, expected value or tolerance. The changes fill gaps in the methods and criteria.

**Checker, after the edits:** `claims/racz-2025.yaml: 16 claims, 15 quotes, 11 statistical values, 0 problems`

**What I checked**
- I checked every claim against the main text, Table 1, the legends, the supplement and the authors' code at the pinned commit.
- The t, Z and Spearman p-values I recomputed agree with the paper.
- In the repository's figure images, the eight slopes in Figure 1 match. Figure 3 shows 36 (HC) and 35 (SZ) asterisks.
- Each main finding has a claim, and none comes from outside this paper.
- I did not open the dataset or the repository's EEG, demographics, epoch or montage files. The network channel lists match the code's channel numbers if they follow the channel order in `script_00`.

**Changes**
- **Shared methods, preprocessing:**
  - The 30 s epoch is cut out before filtering.
  - The Methods give neither type nor width for the notch filter, so the code's FIR filter is named.
- **Shared methods, slopes:** added IRASA's 42.67 Hz low-pass cutoff, which falls inside the 20 to 45 Hz fitting range.
- **`methods-rejected-components`:** noted that the paper's own numbers disagree slightly. The weighted mean is 26.63 against the printed 26.55, and p is 0.188 against 0.1804. Expected values are unchanged.
- **`fig1-representative-slopes`:** added the dependency on the two Figure 3 claims and the missing "not reproduced" outcome. Its use of the Figure 3 test is now marked as an assumption.
- **`fig3-bimodality-topography` and `fig4-topography`:** added the missing "not reproduced" outcome. Their channel lists and comparison rules are now marked as assumptions.
- **`checks`:** added the entry for this check.

**Still open**
- The paper defines no scalp regions and gives no test for the two topography claims.
- Neither the paper nor the code settles the effective order of the Butterworth filter, so both readings are kept.
- The exact epochs are fixed only by `miscellaneous/fnames_times_ec.mat` in the authors' repository.

One slip: I briefly copied the figure images to a folder beside the repository, then removed it. Only `claims/racz-2025.yaml` is modified, and nothing was committed or pushed.
