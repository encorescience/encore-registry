**Checker result:** `claims/murris-2021.yaml: 37 claims, 37 quotes, 112 statistical values, 4 problems`

The four problems are values the checker can't find because of unreadable glyphs in the extracted text: 1.57e-8, 8.10e-7, 3.55e-3 and -1.33. I confirmed each by reading the paper.

**Ready:** yes. The file is marked `ready: true`, with the check recorded under `checks`. Every main finding has a claim, and no claim comes from outside this paper. No claim ids changed. The first reader could not view the figures; I rendered the PDF, and the figures settled several points.

## Changes by claim
- **Opening comment:**
  - Added the pairing for each round from Fig. 2B, whose M1 and M2 rows conflict with the Methods.
  - Added the mismatch in M2's fMRI days between the Methods and Fig. S2.
  - Added the p-values implied by the two visual field F-tests.
- **`fig5b-visual-response-by-network`:** expected values are now 0.52 for the paired network and 0.43 for the object network. The Results swap them; Tables S5B to S5D and Fig. 5B show the table is right. The recorded statistics stay as printed, with labels.
- **`tables5-no-network-categorical-interaction`:** named the networks behind the "(type)" and "(paired)" labels.
- **`fig2c-no-visual-field-effect`:** the preferred reading is now three levels (left, right, no cue). The previous one cannot give the printed 1106 residual df.
- **`fig2d-no-hemifield-effect`:** removed monkey as a factor, which had no source. The printed df fit hemifield alone.
- **`fig2d-association-no-condition-difference`:** the five conditions now come from Fig. 2D.
- **`fig2c-no-cue-effect`:** named the two codings of the cue factor; the Methods decide.
- **`fig1d-parathreshold-snr`:** dropped the zero-lapse reading, which Fig. 1D rules out.
- **`threshold-snr-interference-m1`:** noted that the printed residual df do not fit the model.
- **`fig3a-no-selective-dprime-low-snr`, `fig3d-criterion-bias`, `fig3d-criterion-snr0-each-monkey`:** corrected the paragraph cited.
- **`figs6a-conjunction`:** added one-sided and two-sided p as readings, and noted an anterior cingulate cluster drawn in Fig. S6A but missing from Table 1.
- **`fig4b-right-hemisphere-positions`** (also applies to the left): positions are interaural distances, about 21 mm offset from the Table 1 coordinates.
- **`fig6-plasticity-location-differs`:** toned down an overstated conclusion, and added the regions and two readings of p < 0.0025.
- **`figs5-pixel-svm`** (also applies to `figs5-alexnet-svm`): dropped the 90% limit, which was looser than anything in Fig. S5, and added the noise backgrounds.

## Still open
- **Unread scripts:** the paper's scripts are in the dataset repository, so I did not read them. They may settle the random effects, hit rates of 0 and 1, bin scope, RT trials, bootstrap type, conjunction and tSNR measure.
- **Pairing order:** which monkey started with the right-field body pairing should be checked against the dataset's labels.
- **Visual field F-tests:** the paper describes neither model, and neither printed p follows from its F and df.
- **fMRI cut-offs:** the counts separating "reproduced" from "partially reproduced", and the cluster matching rule, are the file's own choices.

## Not done
A last command was denied because it included a file deletion. It would have rewrapped a few long lines, which is cosmetic, and removed my temporary files. Those files (page images, scripts and a PyMuPDF copy) remain in `/tmp/claude-1001`, outside the repository. Nothing was committed or pushed.
