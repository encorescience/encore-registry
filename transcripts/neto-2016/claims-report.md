I wrote `claims/neto-2016.yaml`. The quote checker passes it with no problems: 20 claims, 18 quotes, 0 statistical values. It is not committed.

**Text read:** the version of record (PMC5002440, open access, from Europe PMC). That covers the main text, Methods and the legends of Figures 1 to 6, plus Supplemental Table 1 from PMC's open-data files.
- There was no PDF, so the figures were never opened.
- The four supplemental movies were not read.

**Code read:** the paper's own link for analysis code (kampff-lab.org/validating-electrodes) now returns 404. Instead I read the authors' code that the dataset's description links to: `github.com/georgedimitriadis/themeaningofbrain`, folder `ExperimentSpecificCode/_2015_Paired_Recordings_JN/Joana_Neto`, at commit f138cf5, plus its `find_peaks` function. Where the Methods are silent, the criteria follow this code: juxtacellular spike detection, the 128-sample JTA window, the 60-sample (±1 ms) peak-to-peak window, the filter applied per snippet, the distance computation, and counting PETH events by mask.

**Counts:**
- **Claims:** 20 in all. 18 have quotes; the other 2 (per-pair P2P amplitudes and juxtacellular spike counts) are marked `inferred` because those numbers appear only in Table 1.
- **Statistics:** none. The paper reports no statistical tests.
- **Criteria:** 19 claims have one; the other (`calib-3mm-target-error`) is settled by its expected values alone.
- **Data:** one claim (10 to 15 neurons per electrode site) is `data: elsewhere`, since it is a calculation from published cell densities. The dataset's description does not list the manipulator calibration measurements (three claims) or the test-pulse recording.

**Details the paper leaves open, and the readings named:**
- **Filter band per pair:** the paper says some recordings used 100 to 5,000 Hz but not which. Following the code, 5,000 Hz for the 128-channel pairs and 14,250 Hz for the 32-channel pairs; 14,250 Hz is run on the 128-channel pairs as a variant.
- **Juxtacellular gain:** the code uses 50 for the 128-channel pairs, Table 1 says 100. Table 1 is used; the code's value is a variant.
- **35 configurations:** (a) 35 within 200 µm plus 3 beyond, or (b) 35 in all, as Table 1 has it. Animals are counted by recording date.
- **Juxtacellular peak-to-peak in the Fig. 2 example:** from the average waveform, or the median of single spikes.
- **"Lower" amplitude of the two negative-first pairs:** compared with the median of the other pairs (a threshold set in the claims file).
- **"Major factor" (Fig. 3):** a negative Spearman correlation, or that plus distance beating depth and AP position. Run on 35 or on 32 configurations.
- **"Large" spike:** above 50 µV (the Discussion's own level), or above 38 µV.
- **No "canonical waveform" at 150 µm or more:** P2P under 5 µV, or a signal common to all channels.
- **SpikeDetekt:** the version and its other parameters are not given anywhere. Readings are the klusta defaults with an adjacency graph of nearest neighbours or a Delaunay triangulation.
- **Fig. 5C velocity:** the two electrodes are identified only in the figure. Readings are the earliest and latest negative peaks, or the largest site and the farthest site along the shank.
- **Fig. 5E "localized":** two measures, with thresholds set in the claims file.
- **Reference site for the distance calculation:** not in the paper. The code uses the probe tip for the 128-channel probe and site 17 (from a file not in the repository) for the 32-channel probe.
- **Calibration:** whether the deviation is measured from the mean or the first zeroing, and how the affine correction was fitted and checked.
- **Depth range:** all 35 rows, or the 32 within 200 µm.

**Discrepancies in the paper (recorded in the file):**
- Table 1 lists `2015_09_09_Pair6.0` at 150.2 µm with 23.5 µV, which contradicts the statement that nothing at 150 µm or more showed a spike.
- Table 1 gives a depth of 4853.2 µm for `2015_09_03_Pair6.0`, outside the paper's 800 to 1,800 µm.
- The Discussion says Fig. 6 holds twenty pairs; the dataset's description says 22 neurons; the Results say 23.

**Missing from the paper:** the Fig. 5C electrode identities (no PDF was supplied), the SpikeDetekt parameter and probe files, and Movie S2 for the test-pulse claim.
