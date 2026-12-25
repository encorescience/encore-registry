The crandall-2007 entry is finished: 5 of the 23 claims were tested and none fully reproduced; the other 18 are blocked because the deposit lacks the data. It is locked, passes its checks, runs cleanly, and the handover is built. Nothing is committed.

## 1. Outcomes

| Claim | Outcome | Main result |
|---|---|---|
| fig2c-burst-duration | Partially reproduced* | Juveniles 23.5 ms, adults 19.5 ms, p = 0.055 |
| fig2d-burst-rate | Partially reproduced* | Adults 24.4 Hz, juveniles 22.0 Hz, p = 0.078 |
| burst-threshold-robust | Not reproduced* | All four tests go the paper's way; p = 0.055 to 0.873 |
| canonical-motif-longer-in-adults | Partially reproduced* | Medians 0.75 s and 0.66 s, but the ranges overlap |
| supfig3-second-juvenile | Not reproduced* | No juvenile passes at any cut or seed |
| fig1-activity-outlasts-vocalization, near-vocalization-rms | Blocked, data missing | Partial results shown |
| implant-day6-comparison, implant-day7-comparison | Blocked, data missing | Adult side only |
| fig3d, fig3e, fig3de, fig4a, fig4b | Blocked, data missing | Blue-70 at 93 to 111 days shown |
| supfig4-similarity-correlation | Blocked, data missing | Partial results shown |
| table1 (3), prepostmotor (2), fig6j (2), fig6k | Blocked, data missing | No single-unit data |

\* Rests on assumptions.

**Method check:** Black-161 at 6 days after implant gives 22.4 ms and 22.3 Hz; the paper prints 23.1 ms and 22.2 Hz.

## 2. The data set, assumptions and questions

**Problems found in the data**
- **Missing recordings:** Blue-70 has 19 of the paper's 37 days, starting at 93 days of age. Blue-15 has song only at 95 days. No single-unit recordings are deposited.
- **Damaged files:** `Orange222.zip` is missing 20 MiB and 16 recordings, yet matches its published MD5. Five Blue-70 MAT files are broken.
- **Zip format:** the four zips over 4 GB have wrapped offsets, so Python's `zipfile` can't read most of their files.
- **Faulty channels:** five sessions have a dead or overloaded channel, and nothing documents it. Blue-70's electrode level also jumps partway through 23 April.
- **No scale or long silences:** there is no voltage scale, and the longest silence is 1.53 s (the paper used 2 s periods).
- **Labels and code:** two Blue-70 sessions are labelled "female", though the paper says none was present. The ToolBox lacks the motif and burst analysis.

**Assumptions**
- I picked the canonical motifs by eye, guided by the paper's sonograms where it shows one.
- The correlation cut is the one that gives the paper's 116 motifs for Black-161.
- The low-pass filter is long enough to fall off near 50 Hz, and the reference is subtracted.
- Burst rate is the number of bursts divided by motif duration.
- Recordings with faulty channels are left out by a rule I made.

The group p-values fall on either side of 0.05 depending on these choices. I fixed the primary reading before the full run, but after seeing every reading on a development subset; the record says so. Three of the five juveniles enter the comparison at 81 to 95 days, not 62 to 72.

**Questions for the paper's authors**
- Which motifs were canonical, and what counted as a sharp peak?
- Was the reference subtracted, how long were the filters, and how were faulty channels handled?
- Which birds do Supplementary Figs. 3 and 4 show?
- How was the rate in Figure 2D computed?

I asked a reader nothing.

## 3. Protocol points

1. **Dependent claims:** supfig4 depends on a blocked claim, but one of its readings uses another bird. I applied the rule, blocked it, and showed the partial results.
2. **Bounded measures:** the fig1 criterion allows lower bounds but doesn't say what to do when both birds hit the bound. I blocked it.
3. **"Partially" with several tests:** burst-threshold-robust doesn't cover all directions agreeing with none significant. I followed the wording: not reproduced.
4. **Choices made by eye:** the protocol has no procedure for picks such as motifs. I stated a rule, ran a second pick per bird, and disclosed that durations were visible while picking.
5. **Developing on a subset:** this exposes results before the primary reading is fixed, and the protocol doesn't address it. I disclosed it.
6. **CRCNS instructions:** opening the zips with `zipfile` fails on the large ones. The helper `hvc.py` restores the offsets; `docs/archives/crcns.md` should mention this.
7. **Faulty recordings:** there is no guidance for when the paper gives no exclusion rule. I treated mine as an assumption.
8. **Blocked claims with partial results:** it isn't said whether these should carry a claim tag. I tagged the cells and pointed the record at them.

## 4. Runtime and failures

The notebook takes about 21 minutes and streams about 50 GB. All three full runs passed, and the results were identical each time. The last re-run was only for the disclosure wording. Nothing was blocked for time or size.

My stand-in for Sound Analysis Pro's similarity score is weak: it matches 25% of sound within a bird and 5% between birds. It affects only the blocked supfig4 claim.
