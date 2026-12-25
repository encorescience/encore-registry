I wrote `claims/kong-2021.yaml` with 54 claims, and the checker reports 0 problems. **Supplementary file 1 was not supplied**, and I went ahead without it, which you should confirm.

## Text read
- **Paper:** the version of record (PubMed Central, PMC8500711), including the Methods, Appendix 1 and all legends. There was no PDF, so I saw no figures.
- **Supplement:** only the captions of Supplementary file 1 (tables 1A to 1F) are in the text.
    - **Why I went ahead:** your rule is to stop if a supplement the results rest on is missing. The findings and the p-values I recorded are in the main text and legends, and earlier claims files here did the same.
    - **What it costs:** table 1F names the test behind each p-value, so many tests are recorded as open. Supplying the file would settle them.
- **Code:** `Crosscorrelation` (f016d43) and `Behavioral_Analysis` (d866f2f). Neither has the place-map R program, the statistics, the theta analysis or the BA cell classification.
- **Dataset:** I did not look at it. Its title suggests it holds only the Figure 1 and 2 recordings.

## Counts

| | Claims |
|---|---|
| With quotes | 54 |
| With statistics | 29 |
| With expected values | 18 |
| With a criterion | 54 |

## Details left open, with readings
- **Place maps:** pixel size, smoothing and occupancy are left to Kim et al. 2015, which was not supplied. The readings are that paper's values, or smoothed and unsmoothed maps as the author's assumption.
- **Spatial information unit:** bits per second or bits per spike.
- **Correlation pixels:** all pixels visited in both sessions, or without those silent in both.
- **Pair firing-rate rule:** in the epoch tested, or in both surge epochs.
- **Pellet responses:** pre-robot session only, or pre- or post-robot.
- **Place cells paired with both Robot and nonRobot cells:** counted in both groups, or left out.
- **Pyramidal clustering:** linkage is not given, so a standard choice is named.
- **Theta power:** tetrode field potential or spike-train spectrum. The total band is also open, so the theta claims may end up blocked.
- **Unnamed tests:** parametric or nonparametric, decided by the paper's normality test.
- **Single claims:** smaller open points, and the few cut-offs I set myself, are stated in each criterion.

## Inconsistencies in the paper
These are listed in the file's header:
- The 210 synchronous pairs appear to count seven pairs twice (203 distinct).
- The Figure 2F p-value fits 65 cells, not the 62 printed.
- Two regression p-values in Figure 4-figure supplement 1D look swapped, and one in 1E does not fit its r.
- The p-value in Figure 1-figure supplement 1I and two chi-square values in Figure 2-figure supplement 3E do not follow from the printed counts.
- The legend and Results disagree on which sessions Figure 2-figure supplement 4D compares.
- The Figure 4 experiment has eight rats in the Results and seven in part of the Methods.

## Missing for particular claims
- **No p-value in the text:** Figures 2I, 2J, 4E, 4H and 4J, the theta result in Figure 2-figure supplement 2D, and most of Appendix 1.
- **No scoring rule:** the pause and retract behaviours can be tested only on the authors' own scores.
