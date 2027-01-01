I've written `claims/lerousseau-2022.yaml` with 36 claims. The quote checker passes with 0 problems.

**Text read**
- I read the version of record from PubMed Central (PMC9072402), including the Methods and Table 1.
- I also read the Supplementary Information (Figures 1 to 9, Tables 1 and 2), the Peer Review File and the Reporting Summary.
- There was no PDF of the article itself, so main Figures 2 to 4 were read from their legends. Parts of Figures 3A and 4B also appear in the Peer Review File.
- **No code was read.** The paper's code is deposited inside ds003922, whose files I may not open. The author should read it first, as it may settle several open points below.

**Counts**

| Field | Claims |
|---|---|
| Quote | 32 |
| `inferred` note instead of a quote | 4 (3 are stated only in the supplement PDF, 1 is read from Table 1) |
| Statistics | 28 |
| Expected values | 19 |
| Criterion | 36 |

**Details the paper leaves open, with the readings named**
- **Encoding model (temporal response functions):**
  - No basis in the text for a choice: the lag range, the ridge penalty, input scaling, and which sensors the reported correlation covers.
  - Best-supported reading given: evoked or single-trial data, unisensory removal or not, time span, and test over folds or participants.
- **Time constants:** Table 1 values by participant ID, or refitted. The link function and how R² is defined are also open.
- **Preprocessing:** baseline correction, the unit of the gradiometer rejection limit, and ICA component selection.
- **Cluster test:** sign flips or shuffled trial labels, the sensor neighbours, and p ≤ 0.01 (Methods) or p < 0.05 (legends).
- **Cluster activity:** which sensors, how the RMS is computed, and the regression model.
- **Source claims:** no threshold or atlas is given. The working rule in the file is mine and is marked as an assumption.
- **Absence of a source for MCD_LAG:** no test is named, so this claim is probably blocked.
- **Reader's definitions:** the words for sensor location ("central", "posterior") and a few partial-reproduction cut-offs are also mine, and are labelled where they could be mistaken for the paper's.

**Contradictions in the paper, recorded in the file**
- The MCD_CORR column of Supplementary Table 2 does not match the paper's own equations or Supplementary Figure 2. I checked this by computing the model from the printed values.
- Supplementary Figures 7 and 8 show the MCD_LAG result changing, while the text calls the results stable and unchanged.
- The MCD_LAG cluster is called left frontal in one place and right frontal in another.
- The MCD_A correlation in causality blocks is 0.14 in the text and 0.16 in the Figure 4 legend.
- The single-trial coefficients do not fit their printed p-values, so they are not used as targets.

**Missing from the paper**
- Supplementary Table 3 is cited but is not in the supplement. No claim depends on it.
- The rows of Supplementary Table 1 are not labelled as sound or flash. I inferred upper row sound, lower row flash, because only that gives the printed MCD_LAG signs.
