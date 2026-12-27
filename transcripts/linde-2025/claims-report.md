I've written `claims/linde-2025.yaml`. The checker finds all 56 quotes and all 41 recorded p-values in the text, with 0 problems. This is a first reader's file and still needs the second reader's check.

**Text read**
- I read the bioRxiv preprint posted November 19, 2025 in full: main text, Methods, Extended Data Figures 1 to 8 and Extended Data Tables 1 and 2. I viewed Figures 1 to 5 and Extended Data Figures 1, 2, 3, 6 and 7 as images.
- Supplementary Videos 1 and 2 were not supplied. No claim rests on them.
- The paper links no analysis code and has no data or code availability section.
- I read only the dataset's title and description on figshare. They describe Neuropixels recordings, with LFP and spiking data, from 4 mice.

**Claims**

| | Count |
|---|---|
| Claims | 56 |
| With a quote | 56 |
| With statistics | 26 |
| With a criterion | 56 |
| With expected values | 1 (31% against 22% responsive neurons) |

The first 17 claims cover the V1 and S1 recordings of Figure 1 and Extended Data Figure 1. These match the dataset's description best. The rest cover the ALM recordings, behaviour, hormones, histology and sequencing.

**Open details and the readings named**
- **Spontaneous period:** 1 s before stimulus or laser onset, all time between trials, or the whole recording.
- **PV cells:** no statistic is given for the short-latency response or the rate increase. The authors' own labels come first if the dataset has them.
- **Neurons inhibited by the laser:** any decrease, or a significant one. The window is the 3-s pulse or the 1 s at peak power, and the unit is Hz or relative change.
- **Visual responses:** responsive neurons or all V1 neurons; a window of 0 to 0.2 s or 0 to 0.5 s; first or both presentations; 10-ms bins with interpolation or 1-ms bins for the width.
- **ROC measure:** compared with the time before onset or with trials without a stimulus, over three windows. The rule for calling a neuron responsive is also open.
- **LFP and CSD:** the baseline length, surface depth, layer 5 depth, CSD source diameter, and how response onset and duration were measured.
- **Gamma:** the spectral estimator and baseline are not given, and the response window is read as the whole 5-s grating.
- **LFP, gamma and S1 results:** the paper reports no test, so I set rules that follow its plots of mean and SEM. The second reader should look at these first.
- **Tests not named:** the ALM panels, arena and home-cage latency, food intake, hormones and Extended Data Figure 6.

**Missing from the paper**
- Methods for the bulk RNA-seq, so that claim cannot be tested from the paper alone.
- Air-puff parameters, CellChat settings and the QuPath script.
- Printed medians. The values I read from plots are for comparison only and are never targets.

**Inconsistencies recorded in the file**
- The text says NRG1-ERBB4 signaling from OPCs to PV cells fell, but Figure 5e plots it as the largest increase. The claim follows the text and says so.
- The legend of Extended Data Figure 2 swaps panels i and j.
- The control V1 response peaks near 65 ms in Figure 1g and near 35 ms in Figure 1h.
- Hormone group sizes are 6 per genotype in the Methods, but 19 and 16 in the legend.
- Several legends print "* p < 0.5". I read this as 0.05.
