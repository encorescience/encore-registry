I wrote `claims/joshi-2023.yaml`. The quote checker passes it: 25 claims, 25 quotes, 25 statistical values, 0 problems. Nothing is committed.

**Text read:** the version of record, as the Europe PMC open-access full text (PMC10156593). That covers the main text, Methods, and the legends of Figures 1–3 and Extended Data (ED) Figures 1–7. The supplement is only a Reporting Summary and three videos, and no result rests on them. There was no PDF and I opened no figure.

**Code read:** github.com/LorenFrankLab/Joshi_et_al_2023 at commit f086b55. The same files are in Zenodo record 10.5281/zenodo.7615939. The repository is MATLAB; I did not open the figure `.mat` files on Zenodo.

**Counts:**
- 25 claims, all with quotes and none marked `inferred`.
- 22 carry statistics, 31 entries in all.
- All 25 have a criterion.
- Ten are claims of absence, judged on the paper's own test.
- One, the ED Fig. 1 plant-time validation, is `data: elsewhere`. Its manual annotations are in the Zenodo deposit, not the dataset.

**Details left open, and the readings named:**
- **Instantaneous frequency window:** the Methods use t ± 125 ms; the code uses back-to-back 125 ms bins.
- **Bin-exclusion thresholds:** the code loads its speed, stepping and theta thresholds from an unnamed file. The readings are no extra exclusion, or bounds taken from the paper's filter bands.
- **Shuffle offset:** the code shifts all plants in an epoch by one offset (matching the Methods' "inter-event times intact"); the Results say each trial was shifted, so one offset per pass is the second reading.
- **Plant exclusion window:** the Methods say ±50 ms with more than 10 ms of poor decode; the code uses ±60 ms and 20 ms, recorded as a variant.
- **Epochs in the MUA analysis:** the legends say all 61; the code skips each rat's first epoch, giving 56, recorded as a variant.
- **Run periods:** the code adds minimum run durations and drops the 250 ms buffer for the decoding runs; both are variants.
- **Stepping signal:** the code differences the sum of x and y; Euclidean displacement is a variant.
- **Speed threshold for the decoder's encoding model:** not stated. I took "no threshold", based only on the code's output file name.
- **Region bounds:** the outer and T-junction arm regions are not given anywhere. The reading is the whole linearised segment.
- **Step-parity analysis:** what the Kruskal–Wallis test compares, and what counts as a run showing alternation (every representation, or the majority), are both open.
- **Phase precession (ED Fig. 6b,c):** no method and no code. Readings are named for the measure (circular-linear or Pearson), the pyramidal-cell filter (rate below 5 Hz, or the dataset's own cell-type label) and which three epochs per rat. The "active" spike count is my own choice.
- **Qualitative claims** (ED Fig. 2g speed control, trotting gait in ED Fig. 3, Fig. 2b plant-triggered shape, stepping rising with speed): the paper reports no test. The thresholds in those criteria are mine and are labelled as chosen.

**Problems in the paper:**
- The Methods say sorted units were used only for Fig. 1a, yet ED Fig. 6 analyses putative pyramidal cells.
- The ED Fig. 5c legend calls the inbound MUA result "significantly different" while giving p = 0.37. The claim follows the main text, which says there was no significant modulation.
- The ED Fig. 2c legend cites "Extended Data Fig. 1f" where it means ED Fig. 2f.
- The code lists the included decoding epochs by hand and does not give them. The paper's inclusion rule is used, and the expected result is 24 epochs from rats 1, 2, 3 and 5.

Nothing a claim needed was missing from the full text.
