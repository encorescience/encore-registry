I wrote `claims/marques-smith-2018.yaml`. The quote checker passes: 24 claims, 24 quotes, 2 statistical values, 0 problems.

**What I read**
- **Paper:** the bioRxiv preprint, version 1 (JATS full text), with Methods, Results, legends, Discussion and footnotes.
- **Supplements:** media-1 (Figure 4-1 to 4-3), media-2 (Figure 5) and media-3 (Figure 6-1 to 6-6).
- **Code:** `github.com/kampff-lab/sc.io`, folder "Paired Recordings/Preprint Code", commit f1095961 (2018-07-11, the last commit before the preprint). I followed it for the details the Methods leave out and cited it in each criterion:
  - the PSTA window and the 0.5 ms window used for peak-peak amplitude;
  - the interneuron threshold (half-width under 0.3 ms and trough-to-peak under 0.4 ms);
  - the detection ratio for Figure 5, taken from the three PETH bins nearest 0 ms;
  - the z-score selection, the 100-spike running window, the CV and the slopes for Figure 6;
  - the waveform classifier and the 25 probe rows either side of the soma for Figure 7.

**Claims**
- 24 claims, all with quotes. None needed an `inferred` note.
- 2 claims carry statistics: the Spearman test (r = 0.115, p = 0.464) and the Mann-Whitney test (U = 31, p = 0.495).
- 21 claims have expected values and every claim has a criterion.
- One claim, the rig alignment measured in air, cannot be tested: the dataset does not hold those calibration measurements.
- Tolerance exception: for "mean ± SD" figures I used 10% of the mean, not the SD. The SD there is the spread over the same cells the attempt re-measures, so using it as a tolerance would accept almost anything. The reason is stated in the file header.

**Details the paper leaves open, and the readings named**
- **Canonical waveform rule:** the code just removes six hand-picked cells. Readings are (a) the Methods' rule applied to each PSTA, or (b) the excluded cells as shown in Supplement 4-1A.
- **Amplitude threshold:** the Methods say above 10 µV; the code uses 10 µV or more.
- **Patch high-pass filter:** the Methods say 100 Hz. The code builds the filter for 30 kHz on 50 kHz data, which gives about 167 Hz. The code's filter, and the dataset's own patch spike files, are variants.
- **"Closest channel" in Figure 5:** (a) the highest-amplitude channel, or (b) the code's 16th channel of the 30-channel block.
- **Group-depth "similar" claim (no test given):** Mann-Whitney or Kolmogorov-Smirnov tests on depth, plus a Spearman correlation of depth with distance.
- **"Distance is the major factor" (no test given):** a Spearman correlation fixed here. The counts read "undetectable" as either the 22 excluded cells or cells under 10 µV, and "within 50 µm" as either ≤ or <.
- **Population or sample SD** for the distance spread: both are reported.
- **Quartile method** for the interquartile ranges: numpy's default or GraphPad's.
- **Mann-Whitney sidedness:** two-sided exact is the main reading; the normal approximation is a variant.
- **Figure 6 z-score reference:** the code uses the spike population; the text says the average waveform, kept as a variant. The code's mixed units in peak-peak amplitude are the main reading, with all-microvolt values as a variant.
- **Thresholds I fixed myself** where the paper gives none: "no reliable change" in Figure 6C as a sign test, "mainly" and "~100 µm" in Figure 7, and "a couple of rows" for c21.
- **Inconsistencies in the paper:**
  - c46 is 65 µm from the probe in the Figure 3 text but 45 µm in the Figure 4D legend.
  - Figure 7 is "50 channels either side" in the text but "100 either side" in the legend; the code settles it as 50.
  - The Caveats cite Figure 3A where they mean 4A, and the Discussion cites Supplement 4-3D where the legend's panel is 4-3C.

**Missing from the supplied text**
- **Supplements to Figure 7 (7-1 to 7-8)** were not supplied. The two Figure 7E claims rest on the numbers in the Results text.
- **Main-text PDF:** there is none, so values shown only in figures (Figure 6D, the per-cell points in Figures 4 and 5E) were not used.
