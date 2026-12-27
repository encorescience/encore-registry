I've worked through all ten points in the round-1 report. The entry was re-run from a clean environment with `python tools/entry.py all entries/chen-2013`: checks show 0 errors and the notebook passes in about 4.5 minutes. I checked every conclusion against the new outputs.

**Outcome changes**
- **fig3-detection-6f-5k: partially reproduced → reproduced, marked as resting on an assumption.** I ran the reading the verifier named in point 1. With a per-cell threshold, the template is now one per sensor, built from all its isolated single-spike traces. This follows the Methods: "The average of all 1 AP traces was used as a template vector".
  - Under the 1 s isolation, GCaMP6f detects 84.86% (or 81.76%) of spikes and GCaMP5K 10.1 to 16.3%. Both are within tolerance, and the order GCaMP6s > GCaMP6f > GCaMP5K holds under all 24 readings.
  - The result holds with spike-free segments taken at every offset ("noise (b)"). There each cell's threshold lets through 1.00 to 1.13% of noise, so the paper's 1% is actually met. With non-overlapping segments, one GCaMP5K cell has only 11 segments and 9.1% false positives.
  - Each cell's own template, which scores a cell against its own spikes, is kept as a variant. Under it the claim is only partially reproduced.
- **No other outcome changed.**
  - fig3-detection-6s stays partially reproduced. Under the new template the measured efficiency is 98.44%, just outside 99 ± 0.2%, and the spike count (309 against the paper's 250) matches under no reading. It is now also marked as resting on the assumption.
  - The amplitude, six-fold ratio and kinetics claims stay not reproduced. Figure 3e and Supplementary Figure 10 stay partially reproduced, and the neuropil claim stays reproduced.

**Output added for the verifier's other points**
- **Noise floor of the peak (point 3):** the same peak measure applied to spike-free segments gives 0.9%, 1.9% and 2.5% on average for GCaMP6s, 6f and 5K, and 12.0% for the GCaMP5K cell with one spike. With the floor subtracted, which is a variant and not one of the criterion's readings, the amplitudes are 26.5%, 17.2% and 4.4%. The GCaMP6s-to-5K ratio becomes 6.02 to 9.08. These are reported in the notes only.
- **GCaMP5K kinetics per cell (point 4):** in 3 of 9 cells the half decay from the peak is 16 to 25 ms, which confirms the verifier's suspicion of noise crossings. On the average of all GCaMP5K spikes pooled across cells the decay order holds, but measuring every sensor that way puts only 2 of 6 values within tolerance. So the outcome stays not reproduced, with the noise stated in the notes.
- **Figure 3e (point 5):** added the per-cell summary the criterion names, and the bins without the "no spike in the 1 s after" requirement. The response rises from 1 to 3 spikes under every reading, and no single-spike count matches.
- **Neuropil (point 6):** added a figure of the first 60 s of all 20 cells for the by-eye reading. The outcome still rests on the two numeric measures.
- **What the verifier could not check:** I added counts of isolated GCaMP6s spikes per recording. I also listed the GCaMP5K raw archive in full and read the ScanImage headers of one GCaMP5K and one GCaMP6s raw stack. They hold no stimulus times, and the GCaMP5K header confirms 50 Hz. Both findings' statements now say this.

**Corrections and other files**
- Fixed a kinetics note that said isolation reading (b) gives at most 2 of 6 values within tolerance; it gives up to 3.
- Added question 5 for the paper's authors: with per-cell thresholds, was the template the cell's own or the sensor's?
- Updated the notebook's conclusions and summary, the README, the helper's docstring, and the runtime in `entry.yaml` (3 → 6 minutes).
- Recorded round 1 under `verifications`. The verifier agreed with every outcome it reviewed, and each claim has its reason and my response.
- Created `questions/chen-2013.yaml` with one question for a reader. Isolation reading (b), "no spike in the 70-frame window", may misread the Methods' "nearby APs at least 1 s away" (point 2). It decides the amplitude claim, which would be reproduced under (b). I did not change the claim.

**Not done**
- F0 measured over the 2 s before the grating still cannot be computed, because the data hold no stimulus times.
- I did not list the GCaMP6 raw archives (1.3 to 8.4 GB each), since a gzip tar can only be listed by reading all of it.
- Reference 16 (Akerboom et al. 2012) is not in my materials, so I could not check its GCaMP5K definitions.
- I did not check whether `fmean_neuropil` is the Methods' 20 µm region; the processed files cannot show it.
- No finding is rated critical, so there was nothing for the round-2 critical review.
- Nothing is committed, as instructed.
