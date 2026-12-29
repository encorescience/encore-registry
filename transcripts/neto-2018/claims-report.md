I've written `claims/neto-2018.yaml`. The quote checker reports 15 claims, 15 quotes, 1 statistical value and 0 problems. Nothing is committed.

**Text read**
- The version of record from PubMed Central (PMC6188074), full text including Methods and the legends of Figures 1 and 2.
- The supplement (Presentation_1.pdf, read as text): Figures S1 to S6, Table S1 listing the 11 in vivo recordings and the noise recordings, and the thermal noise calculation.
- Code: the authors' scripts in georgedimitriadis/themeaningofbrain, folder `_2018_Impedance_Paper_JN`, at commit f138cf5, and cortex-lab/sortingQuality at commit 70c8659. The code fixes the filter, how σRMS, σMedian and peak-to-peak (P2P) amplitude are computed, the lists of coated and pristine channels, and the bits-to-µV scaling.

**Claims**
- All 15 have quotes; none needed an `inferred` note.
- 1 has a `statistics` entry: the Mann-Whitney test of P2P amplitudes, p > 0.05.
- 13 have expected values with tolerances, and all 15 have criteria.
- They cover:
  - impedance stability after coating (gold and PEDOT) and the impedance values;
  - noise in saline, the thermal and electronic noise, and in vivo noise under urethane and ketamine;
  - the 103 sorted neurons, which electrode type records the largest spike, and the P2P comparison;
  - the voltage-divider calculation, marked as using no recorded data.

**Details the paper leaves open, and the readings named**
- **Spread printed with each mean:** the Methods say standard deviation, but the code prints standard error. Both are computed for every claim that reports a spread.
- **Fig. 2B impedance mean:** taken over the 48 electrode means, or over all 144 measurements (each electrode was measured 3 times).
- **Electronic noise:** it isn't stated whether the 2.0 µV is σMedian or σRMS. Both are computed. The code's rule of keeping only channels under 4 µV RMS is applied, with all 32 channels as a variant.
- **Thermal noise:** the impedance spectra could be averaged over the 3 electrodes before the integral, or the noise averaged after. Both are computed.
- **Unit selection:** neither the paper nor the code gives numeric thresholds for ISI violations, contamination or isolation distance. The code uses the authors' manual Phy "good" labels, which are not published. The readings are (a) the authors' curated clusters, if the dataset holds them, or (b) a fresh Kilosort run with thresholds stated as an assumption before the count is seen.
- **Which electrode type records the largest spike:** the paper calls this "similar" but names no test. I fixed a two-sided binomial test against 0.5 and labelled it as a choice not taken from the paper.
- **Side of the Mann-Whitney test:** not stated, so two-sided. A paired Wilcoxon test is shown as a variant.
- **"Similar" σRMS and σMedian in saline:** the paper gives no margin, so the standard 10% is used and labelled as a choice.
- **Measured pristine saline noise:** the text prints both 5.6 and 5.7 µV. Both fall inside the 10% tolerance.

**Missing**
There is no PDF of the main article, so Figures 1 and 2 could not be opened. Two things exist only there:
- the means printed in parentheses in Fig. 2C and 2H;
- which comparison carries which significance mark in Fig. 1D, 1E, 2C, 2H and 2I. The legends define the marks (* p < 0.001, ** p < 0.0001, NS p > 0.05) but not where they fall.

Because of this, no statistics are recorded for those panels. Their criteria use the Mann-Whitney test the Methods name, at p < 0.05, and report the p-value against the legend thresholds. The dataset description lists no impedance files, so the three impedance claims and the thermal noise claim may not be testable on CRCNS:evi-1; that is for the author to check.
