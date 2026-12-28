I've checked and corrected `claims/marques-smith-2018.yaml`, and the file is ready for an attempt. Nothing was committed.

**Checker result:** `claims/marques-smith-2018.yaml: 25 claims, 25 quotes, 2 statistical values, 0 problems`. It also passed before my edits, with 24 claims.

I read the whole paper and its three supplements. I also cloned the paper's code at the commit the file cites, `kampff-lab/sc.io@f109596`. Most of the code details in the criteria match it: the 0.3 ms / 0.4 ms interneuron thresholds, the Spearman over all cells, the 7×MAD detection with bins 48 to 50, the 16th-channel choice, the cutoff at 50 µV or more with c27 dropped, the 25-row window and Tm = 1.5, and the patch filter built at 30 kHz. I did not open the repo's `Data Summary.xlsx`, since readers don't look at data.

**Changes, by claim**
- **Header:** the PSTA peak-peak window is samples 45 to 74 (the code's slice 45:75), not 45 to 75.
- **sessions-classified:** the paper narrows its list starting from the 14 neurons without clear EAPs within 50 µm. Candidates now also have to lie within 50 µm. The statement and criterion are amended, and the list without that bound is kept as a variant.
- **fig5-detection-nine-cells:** Supplement 5C shows the Figure 6 set, in which c24 replaced c27. The nine cells of Figure 5E may therefore include c27.
- **fig5-below-threshold-undetected:** the code divides a PSTA minimum in µV by a threshold in bits, which shifts every x value by about +1.23. The legend needs both in one unit, so microvolts is now the main reading and the code's mixed units a variant.
- **fig6-spikes-retained:** the Results take the z-score against the PSTA's features, while the code uses the mean of per-spike features. Following the protocol, the paper's text is now the main reading and the code a variant. The cut is "under 1.0", as the Results say.
- **fig6b-feature-cv:** the code mixes µV and bits in negative peak, positive peak, their ratio and half-width. The Methods define these as voltages, so all-µV is the main reading and the code a variant. Peak-peak amplitude is the same either way.
- **fig6-c14-amplitude-drift:** the baseline cancels in peak-peak amplitude, so the claimed choice between a code reading and a µV reading did not exist. Criterion corrected.
- **fig7ab-c21-early-negative-below-soma:** the 1 ms window, the 10 µV floor and the 1 to 4 rows are now marked as set here, not by the paper.
- **distance-major-factor:**
  - The correlation test is marked as the first reader's assumption, not the paper's.
  - The paper's 14 cells within 50 µm and 12 within 60 µm contradict each other under one reading. Both counts fall within tolerance only at 13.
  - Both "Figure 3A" citations are slips for Figure 4A.
- **fig7a-c24-waveform-progression (new):** the Figure 7A finding on c24 had no claim.

**Open**
- Figure 3B (a time-locked waveform under each of 500 sampled c46 spikes) has no claim, because the paper gives no way to judge "each and every" spike.
- I could not check whether the dataset's `Data_Summary.xlsx` has the columns the code reads, since that would mean looking at the data.
