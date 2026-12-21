I wrote `claims/cogno-2023.yaml`: 46 claims, all with quotes. It is not committed, as asked.

**What I read**
- **Paper:** the version of record, open access via Europe PMC (PMC10781645). That covers the main text, the Methods, and the legends of Figs. 1–5 and Extended Data Figs. 1–12.
- **Not read:** the supplement holds only Video 1, the Reporting Summary, the Peer Review File and the Source Data; no claim rests on them. There was no PDF, so I saw no figures.
- **Lost in the text:** the Methods equations (1)–(3) did not survive extraction, but the surrounding text defines all three.
- **Code:** github.com/soledadgcogno/Ultraslow-oscillatory-sequences at commit 2326a4a. Its demo file shows the example session is mouse 60584, session 17. About 14 helper functions it calls are missing from the repository, including doPwelch, the calcium version of `comp_timelag_prob_3D`, `fire_rate` and `shuffle`.
- **Dataset:** its EBRAINS description lists the same sessions as the paper: MEC 27, PaS 25 and VIS 19 imaging sessions, plus 2 Neuropixels sessions.

**Counts**
- All 46 claims have a quote and a criterion; 32 have expected values and 17 have statistics, with 29 statistical values in all.
- One claim, the model of Extended Data Fig. 12, is `data: elsewhere`, pointing at `model_final.m` in the code.
- The checker passes except for one value it can't find: the Fig. 3b p-value, which the text prints as "6.1 × 10 5" with the minus sign lost. I confirmed 6.1e-5 by reading (n = 15 and W = 120 give exactly that), and the criterion says so.

**Details left open, with the readings named for each**
- **Binarization:** mean and SD over all samples (Methods) or over non-zero samples only (code).
- **Phase of the oscillation:** from the raw binary matrix, or from a matrix smoothed with a Gaussian of one oscillation bin. The Gaussian "width" can be read as the window length (code) or as the SD.
- **Sequence identification:** the Methods rule (a jump of 3 or more bins; a full traverse of the cycle) or the code rule (a jump of more than 3 bins; a span of more than 5 bins; at least 2 oscillation bins long).
- **Oscillation score:** the tail definition and window size from the Methods, or the code's. How the cross-correlation is normalized is open because its helper is missing.
- **Single-cell PSD:** the peak over all non-zero frequencies or only within 0.003–0.1 Hz (code); computed over the whole session or over concatenated sequences. The epoch length is W = 20 s in the Methods; the code's 1 s matches the paper's own W = 1 s row.
- **Participation index:** sorted descending (code) or ascending (as the Methods text says).
- **Fig. 3b signed-rank test:** the null value is not stated; readings are 1% and 5%.
- **Extended Data Fig. 4a regression:** which 301 cell pairs enter is unclear; two readings.
- **Sortings from different parts of a session (Extended Data Fig. 4e):** Pearson or Spearman correlation.
- **Ensemble runs:** whether a wrap from ensemble 10 to 1 counts, and whether 0.62 is a mean over sessions or a pooled figure.
- **Immobility bouts:** whether 20–25 s is a length bin.
- **Onset ratio (3.1 times):** a ratio of counts or of rates per second of bout time (code).
- **Laps:** from wheel position or from the lap counter.
- **Neuropixels:** the 5 s kernel as SD or window; whether the first 5 min are dropped before every step; score criteria of 9 times (as for calcium) or 4 times (code).
- **Spatial bins:** at least 10 cells (Methods) or more than 10 (legend).
- **Phase differences:** signed and wrapped, or absolute.

**Code that differs from the Methods**
- Cells enter the per-sequence phase analysis with more than 5 events, where the Methods say at least 5.
- The shuffled H ratio uses all cells, not only locked ones.
- In the model, the Ornstein–Uhlenbeck time constant is written in the code's own time base and works out to the Methods' 25.6 s.

**Readings of my own, not from the paper, flagged in each claim as an assumption the outcome rests on**
- "Almost identical" speed distributions (Extended Data Fig. 2d).
- VIS being more synchronous than PaS (Extended Data Fig. 11j,k); the paper reports no test.
- "Mostly adjacent" ensemble transitions.
- Variability of the participation index.
- "A fraction" of cells oscillating in PaS and VIS.
- The coverage tolerance for preferred phases near ±π.

**What claims needed and the paper lacks**
- No PSD shuffle count for single cells is missing, but the paper gives no shuffle counts for the sorting comparisons.
- It gives no fraction of oscillating cells for PaS or VIS.
- It gives no range of sequence durations for Fig. 2g.
- The anatomical claims need ROI positions and two claims need fluorescence traces; whether the dataset holds them is left to the author.
