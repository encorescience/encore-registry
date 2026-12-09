Of the 26 claims, 9 were tested: 6 reproduced and 3 not reproduced. The other 17 are blocked because the dandiset holds only 2 of the paper's 34 mice. The clean run passed in 33 min, the checks pass with 0 errors, and the handover is built in `executed/bakker-2025/handover/`. Nothing is committed.

### 1. Outcomes

| Claim | Outcome |
|---|---|
| fig2-nvc-present-rest | reproduced, M32 only (HbO +3.59 µM, HbR −1.27 µM) |
| fig2b-hbo-delay-1s | reproduced, M32 only (HbO delay 1.00 s, HbT 0.87 s) |
| fig2-back-to-baseline-5s | reproduced, M32 only (at +5 s: GCaMP 1.7%, HbO 8.1%, HbR 18.0% of peak; limit 25%) |
| fig2a-gcamp-dip-and-undershoot | reproduced, M32 only |
| fig10-unfiltered-similar | reproduced, M32 only (r = 0.998, 0.997, 0.985) |
| fig4b-hbo-detected-curves | reproduced, M32 only |
| fig8cd-detection-matches | not reproduced (59.8% and 34.4%, expected 50.5% and 10.8%) |
| fig8ef-random-matches | not reproduced (10.4% and 20.6%, expected 5.1% and 25.8%; they are below the observed values, as the paper says) |
| fig8ab-gcamp-more-events | not reproduced (GCaMP/HbO ratio 2.1–2.4, expected about 10) |
| table1 and the 7 fig3c claims; fig9; table2; fig11; table3; table4; fig13; fig7 | blocked, data_missing |
| the 3 fig6a claims | blocked, metadata_insufficient (the seeds need the atlas fit, which is not deposited) |

M32 is the dataset's only Sham mouse, against the paper's 17. All 9 tested outcomes are marked `assumed: true` because of the brain mask (see section 2).

### 2. The dataset, assumptions and questions

**What is in it.** Version 0.241111.1757, the only published version (the paper cites none). It holds M32 (Sham) and M34 (CaCl), first acquisition only, as raw GCaMP, green and red frames plus a treadmill movement mask. There is nothing processed. Each file is a contiguous, uncompressed 9.4 GB array, so the notebook computes the corrected GCaMP, HbO and HbR itself, following the paper's code (github.com/marl1bakker/CaCl_P2 at ebeb6fe) and the umIT package it calls (pinned at a63c336).

**Findings about the data:**
- Major: only 2 of 34 mice and only the first acquisition; no ultrasound. The paper says data are available on request, and no other dandiset of this paper is on the archive.
- Major: the red camera's frames are about 42 px off the green camera's (vessel-pattern correlation 0.64–0.76 after shifting, about 0 before). The files are unregistered and do not say so.
- Major: no brain mask, atlas fit, region masks, seeds, or bregma/lambda positions.
- Minor: the movement mask is stored as a position series in metres.
- Minor: 51 brain pixels in M32 are saturated in the green channel.

**Findings about the paper:**
- Code mismatch: the Methods normalise with a 0.08 Hz cutoff; the code uses 0.3 Hz for GCaMP and 1/120 Hz for HbO/HbR. The outcomes follow the Methods. With the code's values, the Figure 8 match values averaged over both mice fall within tolerance (50.5% and 11.0%), but the per-group values do not. The GCaMP/HbO ratio becomes 5–8.
- Question for the authors (methods_unavailable): which area did the hand-drawn brain mask cover? I assumed an Otsu threshold of the mean GCaMP image, and a wider mask gives the same outcomes.

**Other deviations:** the camera shift is a translation only (the code fits a similarity transform). Outlier frames, and the across-line part of the outlier-pixel rule, are estimated from every 16th image line to keep within memory and time.

**Questions to a reader:** none.

### 3. Where the protocol was unclear

1. **Methods and code disagree on a cutoff, and the code fits the paper's numbers better.** The protocol says to follow the Methods, but under the code's values one claim would come out partially reproduced. I followed the Methods, showed the code's values as a variant, and said in the notes what the code's reading gives.
2. **What counts as "the group" when the dataset has one mouse per group.** Nothing covers claims about 17 mice tested on 1. I tested them with n = 1, recorded that as a deviation, and blocked only the claims that need a statistical test across mice.
3. **Finding cells must "load only what they need", but some problems only show in values the pipeline computes.** The camera offset and saturation cells print values from the run's first pass.
4. **Saving processed data to disk.** The 10-minute aim cannot be met without caching processed data, and the ban on writing files to disk seems to cover that too. I streamed the files three times instead, so the notebook takes 33 min, under the 60-minute limit.
5. **A Result sentence about the variant's random values.** That sentence was written before the final run produced those values, so it points to the table rather than quoting numbers. The numbers are in the attempt record.

### 4. Runtime and failures

- One full development run (30 min) and two clean `entry.py all` runs (33 min each). Peak memory 8.5 GB.
- Development problems, all fixed: the plain phase correlation gave a wrong camera shift; the first per-block design was about 4 times too slow and used 13 GB; my first draft Result texts had guessed numbers. All texts were corrected from the printed outputs, and the final executed outputs match them.
- `runtime_minutes` in entry.yaml is 32; the clean runs took about 33 min.
- Untracked dotfiles and a `scripts/` folder at the repository root are not mine and I left them untouched.

Files are in `entries/bakker-2025/`:
- `reproduce_bakker_2025.ipynb`
- `nvc.py`
- `README.md`
- `entry.yaml`
- `requirements.in`
- `requirements.lock.txt`

The attempt record is at `attempts/bakker-2025-01.yaml`.
