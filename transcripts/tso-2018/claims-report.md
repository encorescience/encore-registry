I wrote `claims/tso-2018.yaml` with 12 claims. The quote checker reports 0 problems, and nothing was committed.

**Text read**
- I read the version of record from PubMed Central (PMC5933734): full text with Methods, tables and legends. I also read the only supplement, S1 Table (IAPS image numbers).
- `paper/` has no PDF, its text garbles Table 2, and it lacks the figures and data availability statement. I read those from the publisher's public copy at journals.plos.org, and the file's opening comment says so.
- The paper links no analysis code. I did not look at the dataset's data or files.

**Claims**

| | Count |
|---|---|
| Claims | 12 |
| With quotes | 9 |
| With an `inferred` note (Table 1, Table 2 and Figure 3 values) | 3 |
| With statistics | 3 (4 p-values) |
| With criteria | 12 |
| With expected values | 5 |

- **By data used:** four claims use the dataset alone, six also need the NeuroSynth map, and two rest on NeuroSynth only.
- **My own rules:** the paper gives no "partially reproduced" grades and no rule for matching peaks. I set these before any analysis: mostly a majority rule, and a 6 mm match equal to the smoothing kernel.

**Details left open, with the readings named**
- **Ratings and appraisal time (Fig 1):** the test and its unit are not named. I judge on a paired t test over participants, which the error bars support. An unpaired test over images is a variant. This choice rests on an assumption.
- **Preprocessing (all fMRI claims):** the normalization algorithm is not given; the readings are SPM8 or FSL. The reference slice and the way movement was measured are also open.
- **NeuroSynth map:** no version is given, only the count of 1,000 studies.
  - Cluster connectivity: 6, 18 or 26 neighbours.
  - Downsampling: nearest neighbour or linear.
  - Centre of mass: weighted by z or not.
- **Overlap (Fig 2):** "supra-threshold" can mean voxels in significant clusters, or all voxels at p < .005. "Strong resemblance" has no measure.
- **ROI values (Fig 3):** the eigenvector can be taken over both conditions together or each separately.
- **Bayes factors (Fig 3):** the prior scales and seed are not given, so `anovaBF` defaults are used.

**Missing from the paper**
- **Left amygdala in Table 2:** the published table itself gives this peak no name or cluster size. Only its Z value (4.64) is tested.
- **Temporo-parietal junction:** the paper says it was absent from both maps but gives no coordinates or mask. That claim cannot be decided as written.
- **Bar heights in Figures 1 and 3:** these are not printed, so they are not expected values.
