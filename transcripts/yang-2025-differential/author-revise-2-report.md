The round-2 revision of `yang-2025-differential-01` is finished. The official run passed in 3,377 s (56 min), and `entry.py check` reports 0 errors. Nothing is committed.

## Outcomes
No outcome changed and none is proposed: 15 claims are reproduced, 2 partially reproduced and 21 not reproduced. The verifier agreed with all 38, and the round is recorded that way under `verifications`, with their reasons and my responses.

## Corrected
- **Text and outputs disagreed in places:** the numerical libraries choose their code by processor type. The rounding differences that causes are amplified by the ICA step. The helper now fixes that choice for OpenBLAS, numba and numpy.
    - Two separate full runs here gave the same results in every cell.
    - The numbers in the conclusions match the official outputs, apart from values quoted from the paper.
- **Results close to 0.05:** some p values crossed 0.05 compared with the run the verifier read, such as the occipital task effect on the exponent (0.043 to 0.058). The affected conclusions, the summary and the README now say how near the threshold these are.
- **Record:** the notes and the wording of finding 4 are updated, and the ICA deviation now mentions rounding.

## Added
- **Rounding check:** the input is changed by one part in a million and cleaned again. The number of ICA components stayed the same in only 5 of 14 recordings, and the exponent moved by up to 0.13.
- **New outputs:** a plot of the padding in the files, the S-code interval over 47 recordings, time spent at the amplifier limit, the electrode offsets, and a comparison of the dataset snapshots.
- **Claim plots:** the paper's z values are printed in the mixed-model claim cells. Scales, labels and legends are clearer, and the steepening claim has its own plot of the change. I looked at the added and changed plots.

## Not done
- **Comparison with glmmTMB:** R is not available here.
- **True order of pre and post:** the archive does not settle it, so it stays a question for the authors.
- **Another processor type:** the fixed settings were not tested on one. ICLabel's onnxruntime code cannot be fixed this way, so small differences elsewhere remain possible.
- **Plots for findings 4, 6 and 12:** the verifier found these clear as text.
- **Claims file and readers' questions:** both are unchanged, because the verifier reported no misreading of the paper.
