Steps 1 to 6 of the Author section are done. The entry passes `tools/entry.py all` with 0 errors, the notebook runs in 132 s at 0.7 GB peak memory, and the handover package is in `executed/chen-2013/handover/`. Nothing is committed.

**1. Outcomes**

| Claim | Outcome |
|---|---|
| fig3-single-ap-amplitude | not reproduced, rests on an assumption. With the Methods' 1 s isolation: 6s 27.4%, 6f 19.0%, 5K 6.9%, so only 6f is within tolerance. With the claims file's other isolation reading, all three match. |
| fig3-6s-six-fold-5k | not reproduced. The ratio is 3.0 to 4.0, and at most 5.38 under any reading. |
| fig3-detection-6s | partially reproduced. Efficiency 99.06% is within tolerance, but there are 309 isolated spikes against the paper's 250. |
| fig3-detection-6f-5k | partially reproduced. The order 6s > 6f > 5K holds under all 16 readings, but no reading puts both values in tolerance (6f 89.2%, 5K 42.2%). |
| fig3-kinetics-6s-6f-5k | not reproduced. All four GCaMP6 values are within tolerance; 5K decay is 96 ms and rise 131 ms, so the decay order fails. |
| fig3e-peak-vs-ap-count | partially reproduced. The peak rises with 1, 2, 3 APs for every sensor under every reading, but the event counts do not match the legend. |
| supfig10-burst-resolution | partially reproduced, rests on an assumption. 6f steps from 50-75 ms (the paper's bin); 6s from 75-100 ms against the paper's 100-150 ms. |
| supfig15-neuropil-needed | reproduced, rests on an assumption. Subtraction improves 17 of 20 cells on one measure and 15 of 20 on the other. |
| fig3-6m-values plus 20 claims on other experiments | blocked, `data_missing` |

**2. Dataset, assumptions and questions**
- **Version:** CRCNS cai-1 is unversioned. I pinned `unversioned` and recorded the MD5 sums of the three processed archives in the header; they match `checksums.md5`. Only the processed .mat files are read, streamed from the tar.gz archives (2.6 GB); the raw TIFF stacks are not.
- **Counts check out:** 9, 11 and 9 cells; no recording deposited twice; fluorescence and spikes share a clock.
- **Findings:**
  - Major: the files hold no stimulus times, so the paper's F0 (the 2 s before the grating) cannot be computed. I used the 10 frames before each spike instead.
  - Minor: in 5 recordings the ephys stops before the imaging.
  - Minor: the GCaMP5K data are at 50 Hz, while the dataset's script says 60 Hz.
  - Minor: the data description's citation for the dataset is a placeholder (DOI 10.6080/TBD).
  - About the paper: the isolated-spike counts can't be matched (309, 453, 81 against 250, 366, 161), and the paper doesn't say which recordings were used.
- **Assumptions:**
  - Single APs need 1 s clear on both sides, as the Methods say.
  - A numeric rule for "visible step" (slope-ratio threshold varied over 1.5, 2 and 3; at 1.5 the burst claim would not reproduce).
  - Two measures for the neuropil claim, which the paper shows on one example cell.
- **Questions for the paper's authors:** one `methods_unavailable` finding asks six of them (F0, isolation, peak, how rise and decay are defined, noise segments and thresholds, bin placement in Figure 3e).
- **Questions to a reader:** none.

**3. Where the protocol was unclear or didn't fit**
1. The claims file's isolation readings are listed as open in its opening comment, but the amplitude claim's criterion only says "as in the Methods". I took the Methods' 1 s as the outcome, marked it assumed, and showed the other reading as a variant.
2. A criterion reading that can't be run for lack of data (F0 (b), no stimulus times) isn't covered by step 1.6. I ran the readings that could be run, said so in the notes, and recorded a data finding.
3. Two criteria say "judged by eye", but conclusions must rest on printed numbers. I added explicit numeric rules, marked them as assumptions, and varied their thresholds.
4. `measured` when no reading matches: the protocol only covers the case where several match. I recorded the reading nearest the paper and said so.
5. CRCNS data here are tar.gz, not zip, so they can't be opened in place. I streamed and decompressed each archive with `tarfile` mode `r|gz`, keeping everything in memory.
6. Nothing in the analysis is random, so the seed rules don't apply; the notebook says so.

**4. Runtime and failures**
- The work took about 35 minutes of the 5 hours (02:56 to 03:30 UTC). The notebook takes 2.1 minutes, most of it streaming.
- Nothing failed. During development I found and fixed a bug where numpy booleans were added together wrong when counting values within tolerance, before the final run.
- Untracked dotfiles and a `scripts/` folder in the checkout are not mine; I left them alone.

Files are in `entries/chen-2013/`:
- `reproduce_chen_2013.ipynb`
- `cai1.py`
- `entry.yaml`
- `README.md`
- `requirements.in`
- `requirements.lock.txt`

The attempt record is `attempts/chen-2013-01.yaml`.
