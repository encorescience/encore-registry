The attempt on bursley-2016 is finished: 12 of 13 claims were tested and one is blocked. The entry passes its checks, ran cleanly in 15.4 minutes, and is handed over. Nothing was committed, and I did not verify my own work.

## 1. Outcomes

"Assumed" means the outcome rests on a choice the paper leaves open.

| Claim | Outcome | Key numbers (paper) |
|---|---|---|
| fig2-distractor-improves-recall | reproduced | 8.73 vs 7.94, t = 2.142 (same) |
| vocabulary-accuracy-no-difference | reproduced | t = 0.729, p = 0.471 (same) |
| vocabulary-rt-no-difference | blocked, `data_missing` | no reaction times in the dataset |
| fig3-encoding-clusters | partially reproduced, assumed | 2 of 4 clusters (left DLPFC, PrC) |
| table1-encoding-peaks | not reproduced | 1 of 8 values within tolerance |
| fig4-dlpfc-discriminates-vocabulary-tasks | not reproduced | p = 0.325 (0.023) |
| fig4-prc-discriminates-vocabulary-tasks | not reproduced | p = 0.081 (0.006) |
| fig4-mfg-marginal-discrimination | not reproduced | p = 0.368 (0.063) |
| fig4-precentral-no-discrimination | reproduced | p = 0.954 |
| hippocampus-no-discrimination | reproduced, assumed | p = 0.690 left, 0.827 right |
| fig4-dlpfc-encoding-classified-as-distractor | not reproduced, assumed | 52.8%, p = 0.054 (52.0%, 0.030) |
| fig4-prc-encoding-not-above-chance | reproduced, assumed | 48.9%, p = 0.899 |
| no-temporal-proximity-effect | not reproduced | r = +0.83 (-0.31) |

Two outcomes are fragile:
- **fig3-encoding-clusters:** the PrC match is a side peak of a 4,933-voxel visual cluster. Counting only each cluster's highest peak, the claim would not be reproduced.
- **fig4-dlpfc-encoding-classified-as-distractor:** the result changes with how the encoding volumes are centred. My first code centred them before dropping the first 4 volumes and gave p = 0.003. I corrected the order to match the Methods, and the notebook shows both.

## 2. The dataset, assumptions and questions

**Findings about the data**
- **Critical:** sub-07 and sub-11 have identical T1 and BOLD files, in both snapshots. The scan follows sub-07's task order, so sub-11's images are missing and the image analyses use 34 recordings.
- **Major:** there are no reaction times or single-trial responses.
- **Major:** the BOLD runs appear to have been realigned before deposit, and nothing says so.
- **Minor:**
  - The second functional run is absent.
  - sub-42 scores 0 on all four vocabulary tasks.
  - The file names in `scans.tsv` do not exist.
  - Vocabulary blocks are not labelled by condition.

**Assumptions**
- The instruction, bonus and trivia screens are modelled in the first-level analysis.
- Any local maximum counts as a cluster's peak.
- The hippocampus masks come from the Harvard-Oxford atlas.
- The encoding classifier is trained on all four vocabulary blocks, drops the first 4 encoding volumes, and centres encoding volumes on their own means.

**Questions for the paper's authors**
- How were the patterns centred, and which blocks trained the classifier?
- Were slow signal changes removed?
- Which SVM software and cost were used?
- How were the hippocampal regions defined?
- Which 35 points does r(33) rest on?
- Was Table 1 encoding against fixation, given that it lists no visual cortex?

I asked no questions of a reader.

## 3. Protocol points

1. **Software that cannot be installed (SPM8 needs MATLAB).** The protocol does not say when to substitute and when to block as `not_runnable`. I re-implemented most steps from the SPM8 source, used ANTs for normalization, and recorded the deviation.
2. **Seeds inside third-party tools.** ANTs samples at random. Five full seed runs would have come close to the notebook limit, so I made it sample every voxel, which removes the randomness.
3. **"A peak within 15 mm" in the claims file** does not say whether side peaks count. I took it literally and showed both counts.
4. **A reading that cannot work.** Centring each block separately leaves a linear classifier no information. I showed this and counted it as no discrimination.
5. **Absence claims with several readings.** The protocol says to judge on the paper's test alone, but that test is itself open here. I used the adopted reading and marked it assumed.
6. **Templates and atlases** do not clearly fit `with_inputs` or `with_labels`. I listed them under `inputs` and left the claims file unchanged.
7. **`measured` cannot hold a missing value** for a cluster that was not found. I left it out for table1-encoding-peaks and gave the numbers in the notes.
8. **Duplicate recordings with different behavioural scores** are not covered. I kept all 35 subjects for behaviour and 34 for images.

## 4. Runtime and failures

- The notebook streams 3.9 GB.
- One development command hung for an hour on a classifier that could not converge (point 4) and hit its time limit.
- A mistaken `--float` setting briefly gave bad registrations; I caught and fixed it before the final runs.
- The variant with each subject's own segmented hippocampus was not run.
- `git status` lists sandbox placeholder files such as `.bashrc` and `.mcp.json`. The workflow should stage only `entries/bursley-2016/` and `attempts/bursley-2016-01.yaml`.
