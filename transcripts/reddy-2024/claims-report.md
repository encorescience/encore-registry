I wrote `claims/reddy-2024.yaml` with 30 claims, and nothing is committed. The quote checker finds every quote. It raises one problem: p < 0.0001 for the tSNR claim isn't in the main text. That value is in the legend of Supplementary Figure 3, where I confirmed it by reading.

**Text read**
- **Article:** the version served by PubMed Central (PMC11212354), including Methods and legends, plus the full supplement PDF (Table 1, Figures 1 to 5, tSNR methods).
- **Main figures:** these weren't supplied. I read Figures 2 and 3 from the PMC deposit through Europe PMC. Figure 4 was only available as a thumbnail, so claims on it rest on its legend and the Results.
- **Code:** both linked repositories, with commits recorded in the file. They have no script for clustering, paired tests, tSNR, the task regressor or the medulla mask. Both group scripts use a subject variable that is never set.
- **Dataset:** the paper cites version 1.0.0. I didn't look at its data or files.

**Counts:** all 30 claims have quotes and criteria, 17 have statistics, and 2 have expected values.

**Details the paper leaves open, with the readings named**

| Detail | Readings |
|---|---|
| Manual ICA component labels | authors' labels if deposited; criteria of Reddy et al. 2024b; tedana's automatic labels |
| Double-gamma response function | SPM form; FSL form |
| How the two runs share a space | both realigned to run 1's reference; each to its own, then registered |
| Cluster settings | three neighbour rules; ACF or Gaussian smoothness |
| Top of the medulla mask | deposited mask if present; Adil 2021 atlas; Paxinos 2012 plates |
| Cerebellar lobule threshold | maximum-probability map; 50% |
| Position of activity | center of mass; peak voxel |
| First block onset | not in the paper; taken from the dataset's event timing |

Details that affect only one claim or a few are named in those criteria. They are the Bonferroni count, FDR voxel set, subject-level cluster definition, overlap measure, T2* scan, fissure region and which nuclei atlas. Where the paper gives no cut-off ("similar", "large", "posterior"), the criterion says how I read it.

**Contradictions in the paper**
- **Thalamus:** the Results put foot activity medial to hand activity, while the Discussion and Figure 3 show the opposite. The claim follows the Discussion and Figure 3.
- **Foot, single subjects:** the main text reports no significant brainstem clusters in any subject, but Supplementary Figure 5 shows some foot voxels in sub-10.

**Missing from the paper**
- The component labels, and the text of Reddy et al. 2024b that holds the classification criteria.
- The hand-cut medulla mask.
- Printed tSNR medians. I estimated them by eye from the figure, and they don't decide the outcome.
