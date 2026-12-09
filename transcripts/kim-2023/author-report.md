The attempt is complete. All 15 claims were tested, nothing was blocked, and the entry passed its checks. The notebook ran from a clean environment in 25.4 min (1522 s), with a peak of 6.2 GB of memory. The verifier's package is in `executed/kim-2023/handover/`.

## (1) Outcomes

| Claim | Outcome |
|---|---|
| fig2-180-cancellation | partially reproduced: 2.22-fold at 1 Hz and 11.8-fold at 833 kHz, against 2 and 20 |
| fig2-crossover-angle | reproduced: 148.8° and 127.1° |
| fig2-facilitation-plateau | partially reproduced: holds at 833 kHz (2.7 to 3.0-fold, flat slope); no plateau at 1 Hz, where uptake keeps rising toward 0° |
| fig2-frequency-dependence | reproduced |
| fig2-60-fold-co-counter | partially reproduced: 32 to 37-fold, against 60 |
| fig3-1hz-co-equals-cross | reproduced (p = 0.50) |
| fig3-770khz-co-enhanced | not reproduced: ratio 1.94, p = 0.14 |
| fig3-770khz-cross-same-as-1hz | reproduced (p = 0.84) |
| fig3-770khz-co-above-cross | not reproduced: ratio 1.58, p = 0.19 |
| fig3-no-area-dependence | reproduced |
| fig4a-single-pulse-follows-field | reproduced, rests on an assumption |
| fig4bc-paired-pulse-focal-apex | reproduced |
| fig4-comet-shape | reproduced, rests on an assumption |
| fig5-base-sawtooth | reproduced, rests on an assumption |
| fig5-apex-larger-polarization | reproduced, rests on an assumption |

## (2) The datasets, assumptions and questions

**Pinned versions.** Each dataset has one published version, and that is what I pinned: 000631 0.231012.1508, 000632 0.231012.1930, 000633 0.231013.2226, 000634 0.231005.1820.

**Problems found in the data:**
- **Same image deposited twice (critical):**
  - In 000631, two 1 Hz control files (BPAE-03 and BPAE-18) hold identical images.
  - In 000632, one image is filed both as co-directional and as cross-directional at 1 Hz. Its pattern looks cross-directional.
- **000633's paired image is a 000631 file (major).** It is the same image as 000631 BPAE-13. That 000631 file's description says bipolar pulses on two parallel electrodes, but the image shows the triangular array. The 000633 file says 2 kV, while 000631 and the paper say 4 kV.
- **000633's single-pulse file is mislabelled (major).** It carries the description of a 000632 co-directional dish. Both 000633 files have the start time of a 000632 file.
- **000634 timing is wrong (major).** The files' frame rate (40 MHz, 25 ns per frame) is half the 50 ns the paper gives and the response shows. There are 300 frames, where the description says 220.
- **000634 locations are not labelled (major).** Nothing says which file group (ground0 or ground2204) was recorded near the apex and which between the base electrodes.
- **Minor:**
  - 000632 describes its array as triangular; the images show a square of four electrodes.
  - Dish counts differ from the paper. 000632 has 6/5/6/7 dishes per group where the paper reports 6 each, and 000631 has five unique 1 Hz controls where the paper reports 3.
  - No file gives a pixel size.

**Assumptions** (each marked `assumed: true` in the record):
- **Figure 5 locations.** Which group sits at which location depends on how the image axes are read. I read them in the order the NWB format declares. Read the other way, both Figure 5 claims are not reproduced.
- **Figure 4A energized electrode.** I took the base electrode with the higher uptake at its edge as the energized one. With the other electrode, the electrode-order reading fails while the correlation with field strength still holds.
- **Comet threshold.** I used the quarter-maximum threshold. At half maximum the region is wider than it is long.
- **Pixel size.** 0.65 µm, from the camera and objective. It fits the 1.5 mm needle footprints.

**Questions for the paper's authors.** These are recorded as three `methods_unavailable` findings:
- Which Figure 5 files were recorded at which location?
- Which electrode in the Figure 4A image is E1, and how was the electroporated region outlined?
- How were the background and the ROI angles computed?

**Questions to a reader:** none.

## (3) Where the protocol was unclear

1. A duplicated image filed under two opposite conditions cannot be counted once in either group. I left it out of the main Figure 3 tests and ran it in each group as variants.
2. The protocol says nothing about images whose axis order is ambiguous (as stored versus NWB's declared order). I ran both readings and adopted the NWB order as an assumption.
3. The clock check ("share the clock of the trial tables") does not fit still images. For the strobe series I checked the frame interval against how long the response lasts.
4. A claim's criterion can refer to the outcome rule for disagreeing readings, which in turn sends you back to the criterion. For Figure 4A I adopted the best-supported choice and said that it uses the data.
5. `claims/kim-2023/` also holds per-dataset claims files. I did not read them and used `claims/kim-2023.yaml` only.

I did not come across any earlier attempt's results.

## (4) Runtime and what failed

- About 1 h 25 min in total.
- Two cleanups were denied at a permission prompt and not done: removing `entries/kim-2023/__pycache__` and an empty harness folder, `entries/kim-2023/.claude/.cc-writes`. Both should be kept out of the commit.
- No questions file was written.

Files are in `entries/kim-2023`:
- reproduce_kim_2023.ipynb
- kim2023.py
- README.md
- entry.yaml
- requirements.in
- requirements.lock.txt

The record is `attempts/kim-2023-04.yaml`.
