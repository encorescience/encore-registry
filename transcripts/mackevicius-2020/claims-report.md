I wrote `claims/mackevicius-2020.yaml`. The quote checker reports 23 claims, 23 quotes, 9 statistical values and 0 problems.

**Text read.** The version of record (PMC7538968, Europe PMC full-text XML): main text, figure legends, Methods, and the data and code availability statements. Supplement: the Supplementary Information PDF (legends of Supplementary Figs. 1 to 5) and the Description of Additional Supplementary Files. Nothing the claims need was missing from the text, so I did not open any PDF figure. I did not read Supplementary Movie 1 or the Peer Review File; no claim rests on them.

**Code.**
- **Model code (read):** Supplementary Code 1, downloaded from the publisher (`41467_2020_18732_MOESM5_ESM.zip`, sha256 recorded in the file). It agrees with the Methods' model parameters. It holds no script that turns the saved run results into the count of successful runs.
- **Analysis code (not read):** the paper says it is posted with the raw data on CRCNS, so it is one of the dataset's files. I followed the precedent in sadeghi-2019 and moaddab-2021. It may settle several of the open details below, and the file tells the author to read it.

**Claims.**
- 23 claims, all with quotes, none inferred.
- 5 claims carry statistics, 9 entries in all: the population shuffle tests, and the ANOVA and t-test for each of the two example neurons.
- All 23 have a criterion.
- 18 claims use the dataset alone.
- 1 claim is `with_inputs`: the comparison of NIf and HVC latencies, which needs the HVC data from Okubo et al. 2015 (CRCNS am-3).
- 4 model claims are `elsewhere`, run on Supplementary Code 1.

**Details the paper leaves open, with the readings named:**
- **PSTH smoothing "over 20 bins":** a 20-bin boxcar or a Gaussian spanning 20 bins.
- **Raster and PSTH extent** (sets the z-score and the wrap of the circular shift): -100 to +100 ms, or -200 to +200 ms.
- **Number of control rasters per unit:** not given. I set a standard 10,000.
- **Syllables used:** only those the annotation marks as selected, or all segmented syllables.
- **Tutoring test statistic in the 0 to 25 ms window:** the mean or the maximum of the PSTH.
- **How the -50 to +25 ms (and -100 to +25 ms) peak window enters the singing test:** the peak within the window against control peaks in the same window, or the unit's ±100 ms latency falling inside the window.
- **Bonferroni factor for the non-identified singing neurons:** 60 or 89.
- **Which neurons Fig. 3c covers:** the song-locked identified projectors (19), those plus non-identified neurons peaking before onset (35), or all song-locked neurons (54). The 54 matches the Methods' 17 + 37 and the reported percentages, so the file says it is favoured.
- **Baseline for the -7 Hz and +22 Hz rate changes:** the whole-window mean, the control mean, or a pre-onset window.
- **Test for "no difference" between isolate and parent-raised birds:** not named. Readings are Fisher's exact test with a t-test, or Fisher's exact test with a Mann-Whitney test. Whether the "±" spreads are SD or SEM is not said.
- **Test for the latency against recording-site correlation:** not named. Under a plain Pearson test, R² = 0.15 with n = 33 gives p ≈ 0.03, which contradicts "no significant correlation". Per-bird variants are named.
- **What counts as a successful model run:** two readings, based on the code's `generateOrderData.m`. For three and five syllables, its hard-coded 8 blocks are set to twice the syllable count, a choice made here.
- **Fig. 8 stimulation:** the Methods describe four pulses 100 ms apart and a single pulse; the code's cases are named "4x50" and "300". The Methods version is the main reading and the code's is a variant.

**Needed by a claim but absent or uncertain:**
- The two example neurons (Figs. 4e and 6d) are not identified by bird or unit, so the criteria pick them by their statistics.
- The recording-site positions (Supplementary Fig. 3) and the isolate or parent-raised status of each bird may not be in the dataset. Those claims are to be blocked as data missing if they are not.
- The paper does not define a tutor song bout, which the syllable-offset claim needs.
