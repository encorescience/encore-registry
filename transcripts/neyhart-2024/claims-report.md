I've written `claims/neyhart-2024.yaml`, and the claims checker finds no problems. It isn't committed.

## Text read
- **Main text:** I read the version of record (PMC11755675) from `paper/`: main text, STAR Methods and legends.
- **Supplement:** `paper/` has no PDF or supplement, and `papers/manifest.yaml` lists 0 supplements. I read Figures S1 to S7 and the main figure images from PubMed Central's open bucket. The supplement's md5 matches the one in the article's XML. I didn't watch the videos.
- **Code:** I read `reimerlab/wiener_deconv` at commit 1408ad4; its scripts, README and notebook match the Zenodo deposit. It covers only the deconvolution, not event detection, statistics, coherence, the axon-to-ACh model or the LSTM.
- **Dataset:** I didn't open any data or files.

## Claims
| | Claims |
|---|---|
| Total | 51 |
| With a quote | 50 |
| Inferred (Figure S2B, supplement only) | 1 |
| With statistics (45 entries) | 22 |
| With expected values | 29 |
| With a criterion | 51 |

Many expected values are medians printed only in the figures, and they are labelled that way.

## Details the paper leaves open
- **Time of rise:** trough of the trace, last upward baseline crossing, or steepest rise. The figures favor the trough.
- **Peak ΔF/F:** within the event, or within the plotted window. Figure 4E needs a wider window, with two readings.
- **Decay constant:** exponential fit with or without a constant offset.
- **Matching across areas:** nearest neighbor, or equal numbers per bin.
- **Runs entering the quartiles:** all runs, runs with a quiet window, or runs with 15 s of quiescence. The reported counts are well below the total number of runs.
- **Dilation magnitude:** change from start to end, or maximum within 2 s.
- **Coherence and cross-correlation:** how quiescent stretches are windowed or joined, and the Figure S4 window.
- **Figure 5B:** correlation over distance bins 1 to 5 or 0 to 5. The spike deconvolution settings are not given.
- **Axon-to-ACh model:** signal scaling (two readings), starting values and bounds. The printed sigmoid is ambiguous.
- **LSTM:** split by recording or by epoch, signal scaling, what an iteration is, and how the shuffled and "still" cases were run. Layer size, learning rate, batch size and sampling rate are missing.
- **Deconvolution:** the Methods and the code differ on the formula and on the rACh decay time (580 ms against 245 ms). The Methods are the main reading and the code is a variant.

Where the paper gives no measure or threshold, such as "highly coherent" or "mostly homogeneous", the criterion sets one and says so. The "partially reproduced" rules are also mine.

## Where the paper disagrees with itself
- **Dilation-linked ACh by area:** the Discussion says it is largest in visual cortex, but Figure 3D shows it smallest there. The claim follows the figure.
- **Figure 4B and 4F:** the text gives 1.03 s, 4.4 times and about 200 ms. The printed medians give 1.01 s, 4.9 times and 150 ms.
- **Model decay time:** the text prints "τr ∼ 12 s" where it means τd.

## Missing from the supplied paper
The supplement should be added to the paper store. The second reader will need it for the Figure S2B, S3D and S7 numbers and the Figure S1 bin edges.
