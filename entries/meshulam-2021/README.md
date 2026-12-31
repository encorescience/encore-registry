# Meshulam et al. (2021) from OpenNeuro ds003233

Tests the findings of [Meshulam et al. (2021)](https://doi.org/10.1038/s41467-021-22202-3) on [OpenNeuro ds003233](https://openneuro.org/datasets/ds003233/versions/1.2.1), snapshot 1.2.1: fMRI of 20 students
who watched the lectures of a computer science course and took its exam in the scanner, and of 5 experts. The notebook streams about 29 GB of raw images, preprocesses them in memory and takes 40 to 50 minutes.

| Finding | Outcome |
|---|---|
| Scores rise from 0 to a median of 53.1 (s.d. 17.1, range 22 to 76) | Reproduced |
| Answers last 31.9 s on average (s.d. 24.7) | Reproduced |
| Experts' median 85.4, s.d. 14.2, range 69 to 100, 6 of 64 answers below 2 | Reproduced |
| Lecture alignment is strongest in visual, auditory and language regions and parts of default mode and attention networks | Not reproduced |
| Lecture alignment-to-class predicts exam score in seven ROIs | Partially reproduced |
| Lecture alignment in the amygdala does not predict exam score | Reproduced |
| The hippocampus has the highest lecture correlation of the eight ROIs | Not reproduced |
| Across the cortex, lecture alignment predicts exam score in medial areas, angular gyri, temporal and insular cortex | Not reproduced |
| Bins of 10 s or one TR give similar, somewhat weaker correlations | Partially reproduced |
| A temporal measure (ISC) also predicts exam score in seven ROIs | Partially reproduced |
| In the hippocampus, prediction is stable from the fifth segment on | Not reproduced |
| Some regions predict score from few segments, others only from all | Reproduced |
| In recaps, alignment-to-class goes with alignment-to-experts in all eight ROIs | Partially reproduced |
| In the exam, alignment-to-class goes with alignment-to-experts in all eight ROIs | Partially reproduced |
| Alignment-to-class goes with alignment-to-experts over much of the cortex, in recaps and exam | Reproduced |
| The exam correlation holds, and is somewhat higher, when answer length is controlled for | Not reproduced |
| Same-question alignment-to-class goes with question score in four ROIs | Partially reproduced |
| The same holds in the early visual ROI, by the Results text | Not reproduced |
| Same-question alignment-to-experts goes with question score in three ROIs | Partially reproduced |
| Twelve other cells of the exam columns of Table 2 are not significant | Reproduced |
| Same-question alignment to class and experts goes with score in anterior and posterior medial regions | Reproduced |
| The same-question maps hold when answer length is controlled for | Reproduced |
| Knowledge structure alignment-to-class goes with question score in four ROIs | Reproduced (depends on an averaging choice, below) |
| Knowledge structure alignment-to-experts goes with score in no ROI | Not reproduced (test as the Methods write it, below) |
| No voxel links knowledge structure alignment-to-experts with score | Not reproduced (test as the Methods write it, below) |
| Knowledge structure alignment-to-class goes with score in medial regions, as in the same-question map | Reproduced |
| The knowledge structure map holds when answer length is controlled for | Reproduced |
| All four alignment-to-class analyses overlap in anterior medial, posterior medial and superior temporal cortex | Not reproduced |
| Same-question alignment to class and to experts overlaps in the same regions | Reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

The exam results rest on an assumption about the files. The students' deposited exam runs begin about 10 TRs after the start that the timing file counts from, so their question times are moved by 10 TRs. The authors' alignment values in the paper's Source Data fit this shift best. With the times as deposited most exam correlations are absent or negative. The notebook shows both. The same-question maps, their overlap and the knowledge structure map for the experts need the shift of 10 TRs: with 9 TRs their outcomes change.

Two outcomes concern the method as the paper's Methods write it. By that test, knowledge structure alignment-to-experts correlates with score in four ROIs and in part of the cortex, where the paper reports nothing. The paper's code makes a different comparison, and with it no ROI does, and no voxel with the paper's 1000 shuffles.

The knowledge structure result for the class in four ROIs holds when the other students' matrices are averaged without Fisher's z, as the paper's code does. The Methods ask for Fisher's z, and with it the angular gyrus falls just outside the tolerance (0.152 against a bound of 0.153), which would be partially reproduced.

The s.d. of the experts' scores is judged with n in the denominator. The claims file first asked for n - 1, and a reader changed it after a question from this attempt (`questions/meshulam-2021.yaml`). With n - 1 the s.d. is 16.35, outside the tolerance of the paper's 14.2.

The lecture and recap results leave out the first 12 s of each video, as the paper's Methods say. The deposited runs still hold them. This matters for the lectures: the index of the hippocampus, from which prediction is stable, is segment 17 without the 12 s and segment 5, as in the paper, with them. The authors' published values fit best when 8 s are dropped, which gives segment 10. The notebook shows all three.

**What was found about the dataset.**

- The students' deposited exam runs begin about 10 TRs (20 s) after the start that `exam_timing.tsv` counts from. The experts' runs do not. Used as given, the times turn most exam correlations negative or make them vanish.
- `response_onset_TR` is the start of the question, not of the answer.
- The first 12 s of each video, which the paper leaves out, are still in the lecture and recap runs. Neither the README nor any of the JSON sidecars says so.
- The README says a T1 image was taken in every session, but s112 has none in session 6. Of the 123 T1w sidecars, 113 carry slice times, which belong to a functional image. `sourcedata/.txt` is a copy of the timing file.

Checks that passed: the participants, scans, run lengths and score ranges agree with the README and the paper; the videos share a clock across most participants (the best lag is 0 for 19 of 20 students in the lectures, 16 of 20 in the recaps and all experts; one student is off by 4 TRs in the recaps); the images are the same as in version 1.2.0, which the paper cites.

- `preproc.py` reads the images and does the preprocessing. Its docstring gives each step and its source.
- `alignment.py` holds the alignment measures, the permutation tests and the searchlights.
