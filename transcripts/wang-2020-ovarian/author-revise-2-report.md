## Round 2 revision of `wang-2020-ovarian-01`

**The final run failed on time.** `python tools/entry.py all` ran the whole notebook without errors, but took 64 minutes against its 60-minute limit, so it reported FAIL. `entry.py check` gives 0 errors. The printed numbers match the ones I wrote the conclusions from. I changed only the stated run times and the record after that run. The protocol says the pull request checks allow 80 minutes.

### Outcomes
No outcome changed and none is proposed. The verifier agreed with all 25, and with the `critical` rating of finding 1.

### Added or corrected
- **E2 and the VTA:** the text no longer says part of the effect is local. By permutation, the cluster has p = 0.065 with mean connectivity controlled and 0.037 with the global signal removed, so a local effect is not established.
- **E2 and the right SN (the partial outcome):**
  - With age as the only covariate, the cluster is lost when all 49 files are used (p = 0.105). This is now stated.
  - At voxel p < 0.005 it is borderline by permutation (p = 0.050), so those readings are called weak support.
- **EPI normalisation:** a new figure and measurements confirm that it stretches the three cut runs to fill the template. Those readings are marked not valid, including the only one that matched the progesterone and VTA-OFC claim.
- **Progesterone and the parietal cluster:** I repeated the four readings that find it using only well-aligned recordings. Three lose it and one keeps it, which replaces the misleading sentence.
- **Smaller points:**
  - Every reading is now printed, and readings where a region was cut away are counted.
  - The group comparison names both of its assumptions.
  - The identical sidecars of sub-223 and sub-232 and the stored `_defaced` file names are shown.
  - Defacing is described as the likely cause of the cut.

### Different from what the verifier saw
Some readings with the EPI normalisation came out slightly differently from the previous run. For E2 and the right SN, the two readings that had found all four clusters no longer do. The registration repeats exactly on this machine, and I did not find out why the earlier run differed. No deciding value moved.

### Not done
- **Run time:** I did not bring the notebook under 60 minutes. My first full run was lost to a one-hour command limit, which left no time for another.
- **SPM8 and DPABI:** equivalence is still untested, because they need MATLAB.
- **Other registration seeds:** the full pipeline was not repeated with the four further seeds, as each pass takes nearly an hour.
- **Questions for a reader:** none added. The one claims-file slip was already there from round 1.
