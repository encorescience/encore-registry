The attempt is finished: the entry is at `entries/kim-2023`, the record is `attempts/kim-2023-05.yaml`, and the handover package is built. Lock and check pass with 0 errors, and the notebook ran from a clean environment in about 20 minutes. I did not see any earlier attempt on this paper.

**1. Outcomes**

| Claim | Outcome | Rests on an assumption |
|---|---|---|
| fig2-180-cancellation | partially reproduced: 1 Hz fold 1.95 (expected 2); 833 kHz fold 13.6 (expected 20) | no |
| fig2-crossover-angle | reproduced: 148.8° and 127.7° (expected 160° and 130°) | no |
| fig2-facilitation-plateau | not reproduced: at 1 Hz uptake keeps rising toward 0°, with no plateau; 833 kHz holds in part | no |
| fig2-frequency-dependence | reproduced | no |
| fig2-60-fold-co-counter | not reproduced: 33.7 to 45.1 fold (expected 60) | no |
| fig3-1hz-co-equals-cross | reproduced: p = 0.31 | no |
| fig3-770khz-co-enhanced | not reproduced: 1.75 times higher, but p = 0.17 | no |
| fig3-770khz-cross-same-as-1hz | reproduced: p = 0.56 | no |
| fig3-770khz-co-above-cross | not reproduced: 1.40 times higher, p = 0.28 | no |
| fig3-no-area-dependence | reproduced | no |
| fig4a-single-pulse-follows-field | reproduced | yes |
| fig4bc-paired-pulse-focal-apex | reproduced | no |
| fig4-comet-shape | reproduced | yes |
| fig5-base-sawtooth | reproduced: per-pulse peaks +10.7% and −10.1% | yes |
| fig5-apex-larger-polarization | reproduced: 24.0%, 2.23 times the base location | yes |

**2. What was found about the datasets**
- **Critical, 000631:** two 1 Hz single-pulse controls (BPAE-03 and BPAE-18) are the same recording, with identical pixels and start time.
- **Critical, 000632:** the file labelled co-directional 1 Hz dish 04 is the cross-directional dish 04 of 2022-11-29. Dish 04 of 2022-12-04 is missing.
- **Major, 000632:** the 770 kHz groups hold 7 cross-directional and 5 co-directional dishes, where the paper has 6 and 6.
- **Major, 000631 and 000633:** 000631 BPAE-13 is the same image as 000633 "Paired-pulse-trains", and its description is of a different experiment.
- **Major, 000631 to 000633:** the image files hold no pixel size, ROIs, electrode positions or angles. I rebuilt them from the electrode footprints and a 2D field model.
- **Major, 000634:** nothing says which strobe files are at the apex and which between the base electrodes.
- **Minor:** some descriptions are wrong (000632 says "triangular array" for the square array; 000633 single-pulse carries a 000632 description; 2 kV against the paper's 4 kV). Each image is stored as an ImageSeries of shape (rows, columns, 2). The 000634 rate attribute says 40 MHz, but the data show 50 ns per frame. 000631 has 5 distinct 1 Hz controls where the paper has n = 3.

Assumptions:
- **Figure 4A:** the energized electrode is the one beside the bright region; the files don't say which is E1.
- **Comet shape:** measured as the region's length along the bisecting line against its width.
- **Figure 5:** "ground0" and "ground2204" are read as distance in µm from the apex electrode, so ground0 is near the apex.

Questions for the paper's authors (recorded as `methods_unavailable` findings): how the Figure 2 angles and the footprint background were obtained and used; which 1 Hz controls were used; which electrode is E1 in Figure 4A; and which strobe files and cells belong to which location.

Question to a reader (`questions/kim-2023.yaml`): the claims file assigns the base location to Cell 2 (left and right poles). In the data the base-like files polarize top and bottom, so that assignment looks reversed. Under it both Figure 5 claims fail; this is shown as a variant.

**3. Where the protocol was unclear**
1. It doesn't say what to do when undocumented file names may be location labels and the criterion has a fallback for unlabelled data. I treated the names as labels, marked the outcomes as assumed, and asked the reader.
2. "Count each recording once" doesn't say which group gets a recording filed under two conditions. I assigned it using the start time and the dish numbering of the day.
3. The rule for `measured` ("first reading listed") doesn't fit when a value matches under the first reading but the full criterion holds only under another. For fig5-apex I recorded the reading under which it holds, and said so in the notes.
4. One expected value spans two frequencies (the plateau angle). I recorded the 1 Hz value and gave the 833 kHz value in the notes.
5. A major finding whose evidence is a missing label has no natural cell of its own. I pointed it at the `sanity` cell.
6. `inputs` expects a DOI or a commit, but the field model is computed inside the entry. I cited the paper's Methods 4.3 and the helper file.
7. Any edit to the notebook, even to prose, forces a full 20-minute re-run. I batched all edits into one re-run.

**4. Runtime and failures**
- About 2 hours of work; the notebook runs in 20 minutes with a peak of 6.75 GB of memory.
- Streaming through h5py would have taken about 8 minutes per image, so the helper fetches each file whole into memory with parallel range requests.
- The first full run failed after 7 minutes when the server reset a connection. I added retries (up to 5 per part, then it fails) and both later runs passed.
- No claim uses random draws, so no seeds were needed.
