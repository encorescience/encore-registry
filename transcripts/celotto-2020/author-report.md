I've finished the attempt on celotto-2020: the entry, the attempt record and the handover package are written. `tools/entry.py all` passed (0 errors, notebook ran in 273 s) and `handover` ran. Nothing is committed.

## 1. Outcomes

| Claim | Outcome |
|---|---|
| fig5-mask-counts | reproduced (rests on an assumption: the mask level) |
| fig12a-keta1-peak | reproduced (only one set of eight, t8, peaks at 1.725 Hz; the average of the eight does not match) |
| fig12b-keta2-peak | not reproduced (peaks 0.9 to 1.5 Hz; the average peaks at 1.3 Hz) |
| fig12-spectra-similar | reproduced |
| sec31-low-frequency-band | reproduced |
| fig10-collective-waves | reproduced |
| fig13-origin-frontal | reproduced (rests on an assumption: the image orientation) |
| fig14a-keta1-speed | reproduced (27.0 mm/s, SD 11.6) |
| fig14b-keta2-speed | reproduced (30.6 mm/s, SD 9.8) |
| fig14-speeds-consistent | reproduced |
| fig15-excitability-means | not reproduced (no reading of the units fits the printed values) |
| fig15-excitability-skewed | not reproduced (the distribution is close to symmetric) |
| fig16-excitability-map-central | not reproduced (the maximum is at the medial edge) |
| fig17-simulated-spectrum | partially reproduced (holds in 6 of 8 sets) |
| fig18-simulated-signal | not reproduced (median lags 5 to 500 ms, against 2.93 ms) |
| fig19b-simulated-speed | not reproduced (3 to 8 mm/s, against 18 mm/s) |
| fig19a-simulated-excitability-gaussian | not reproduced (rests on an assumption: compared with Figure 15b) |
| sim-excitability-map-random | partially reproduced |

No claim is blocked.

## 2. Dataset, assumptions, questions

**Version.** I pinned v2 (doi:10.25493/QFZK-FXS). It is the newest, and it is the only version with the eight sets per mouse the paper describes; v1 has three per mouse. The six archives in both versions are byte-identical.

**What was found about the data:**
- **Orientation (major).** The data descriptor says "left = caudal", and also that the images are mirror images of the right hemisphere. Those two statements put the front of the brain on opposite sides. The paper calls the imaged hemisphere the left one.
- **Missing frames (minor).** Keta1 t4 has 971 frames; frames 1 to 29 are missing.
- **Folder listing and metadata sheet (minor).** They list three sets per mouse, a Ketamine II t3 set that does not exist, and three subjects. The strain is given as GP5.5 where the paper says GP5.17.
- **Pixel size (minor).** It is not in the files. The descriptor's "5,2 mm2" field of view does not match the paper's 5 mm × 5 mm.
- **Checks that passed.** Frame size, the 25 Hz rate (from the TIFF capture times), the capture region, and no recording deposited twice.

**Assumptions I made:**
- The front of the brain is on the left of the images. This decides fig13: with the descriptor's "left = caudal" the frontal origin of the waves is not found.
- The top 20 rows are cropped, and the mask is drawn at Otsu's level (the paper drew its masks by hand).
- fig19a is compared with the Keta2 distribution over all data, as Section 3.4 compares with Figure 15b.

**Questions for the paper's authors** (recorded as findings):
- Which end of the images is anterior?
- Which initial lag did WaveHunt use, and how was the lag reduced? Which mask level was used, and which sets do the figures show?
- What Down-state firing rate did the Toy Model use? The simulated speed doubles between the two rates I ran.
- How was the 2.93 ms shift of Figure 18 computed?
- I also recorded the printed excitability exponents (10^-3 and 10^2, called compatible) as a paper inconsistency.

**Questions to a reader:** none.

## 3. Where the protocol was unclear or did not fit

1. **Reading RAR archives in memory.** docs/archives/ebrains.md covers only MATLAB and HDF5 files. I used `libarchive-c` with `memory_reader`, which depends on the system's libarchive; the README says so.
2. **Archive metadata that contradicts itself (the orientation).** The protocol says to trust the data where description and data disagree, but here only the paper can settle it. I treated it as a method choice under step 1.6: I ran both orientations, adopted one as an assumption, recorded it as a finding about the data, and asked the authors.
3. **"Any set" or "every set".** Several Toy Model claims concern one unnamed set of eight. The criterion's "holds for the set or sets run" could mean either. I read it literally (every set run), so a result that holds in only some sets is recorded as partially reproduced.
4. **Versions of a finding on EBRAINS.** I gave them as v1 and v2, and confirmed the shared files are identical by their MD5 hashes on the data proxy.
5. **Reading the data descriptor.** The protocol says not to download files to disk. I first saved the descriptor PDF in the temporary directory to read it, then deleted it. The notebook streams everything, using `pypdf` for the descriptor.

## 4. Runtime and failures

About 50 minutes of the 5 hours. The notebook takes 4.6 minutes with peak memory of about 1.9 GB. Nothing failed.

Files are in `entries/celotto-2020/`:
- reproduce_celotto_2020.ipynb
- slowwaves.py
- entry.yaml
- requirements.in
- requirements.lock.txt
- README.md

The attempt record is `attempts/celotto-2020-01.yaml`.
