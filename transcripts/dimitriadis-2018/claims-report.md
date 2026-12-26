I wrote `claims/dimitriadis-2018.yaml` with 26 claims, and `tools/claims_check.py` reports 0 problems. Only 4 of the claims look testable on hdr-1. I did not open any of the dataset's data or files.

**Text read**
- I read the bioRxiv preprint version posted March 24, 2020: main text, Methods, legends, Tables 1 and 2, and the supplement (Figures 1 to 5, Tables 1 to 3).
- I opened PDF pages only to read figure panels.
- The paper itself links only Bonsai. I read the authors' `themeaningofbrain` repository at commit f138cf5, which the dataset's description links, plus one helper file from `spikesorting_tsne_guis`.

**Counts**

| | Claims |
|---|---|
| With quotes | 26 |
| With statistics (`fig4-poke-clusters`) | 1 |
| With expected values | 16 |
| With criteria | 26 |

**Where the data are**
- **hdr-1 (4 claims):** the description matches only the ultra-dense survey: the 18 recordings, the 13-fold density, and the two Figure 7B claims.
- **Elsewhere (4 claims):** these use the acute NeuroSeeker recordings. The lab page the paper cites now returns 404; an archived copy links a Google Drive folder, which I did not open.
- **No deposit named (18 claims):** these cover the chronic recordings, video, probe removal, saline noise and impedance.

**Open details and the readings named**
- **Figure 7B, adjacent electrodes:** the paper gives no rule for when an electrode detects a neuron. Readings are the noise level, or the code's 0.1 SD rule. "Several" is read as three or more.
- **Figure 7B, peaks:** readings are peak to peak, or trough depth. Panel orientation is open, so mirror images are allowed. Kilosort settings, manual curation and the chosen units are not given.
- **Impedance:** the mean is over functional electrodes, or all 255.
- **Saline noise, ultra-dense probe:** which 5 seconds is not stated, so two stretches are named.
- **Spike spread:** readings are the code's threshold, or the noise level.
- **Probe reuse:** readings are single units, or total units.
- **Poke clusters:** the direction of the one-sided test is not stated, so increases, decreases and both are named.
- **Order across animals:** readings are the time of largest change, or of the first significant cluster.
- **16-fold density loss:** factors are summed, averaged, or taken per animal. The electrodes kept are also open.
- **Sparse long density:** the paper gives a reduction of 4 in the text and 8 in the Figure 5 legend, so both are run.
- **Self-similar regions:** no measure is given. The video's DBSCAN rule is carried over, as an assumption to record.
- **Localised clusters:** readings are the code's cut-offs of 0.5 and 0.54.
- **Cluster spread:** readings are the mean, or the median.

**Problems in the paper**
- Table 2 gives a loss of all units of 5.7 and 5.6 in Animals 1 and 2, below the "more than 6" in the text.
- Table 1 has 8.5 million spikes per hour for Animal 3, above the stated 8 million.
- The Methods call the noise spread a standard deviation, but the code computes a standard error.
- The code binarises firing before the PCA and t-SNE, while the Methods describe average rates.

**Missing:** Supplementary Movie 1 was not supplied, and no claim needs it. I did not find the script that drew Figure 7B, or the list of electrodes kept in the reduced-density versions.
