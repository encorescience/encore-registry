I wrote `claims/racz-2025.yaml` with 16 claims, and the quote checker reports 0 problems. Nothing was committed.

**Text read**
- I read the published open access article as served by Europe PMC (PMC11836122), including the Methods, legends and Table 1. No PDF was supplied.
- I read the supplement, which holds the theory of the spectral method (IRASA) and Figure S1.
- I read the paper's code at commit `c8acc84`, and viewed Figures 1, 3, 4 and S1 as images in that repository.
- The same repository holds preprocessed EEG, a demographics table, saved correlations and the epoch list. I opened none of these. From the dataset I saw only its title and description.

**Claims**

| | Count |
|---|---|
| Claims | 16 |
| With a quote | 15 (the Table 1 clinical means are marked `inferred`) |
| With statistics | 7 (11 p-values) |
| With expected values | 11 |
| With a criterion | 16 |

**Details left open, and the readings named**
- **Filter order:** "4th order zero-phase" can mean a 4th order design run both ways, or order 4 in total. Both are to be run.
- **ICA random start:** it is not given, so the file asks for a fixed seed and a check with other seeds.
- **Region boundaries (Figures 3 and 4):** the paper lists no channels per region. The FC channels are counted as frontal in one reading and not in the other. The rules for "most prominent" are mine, built on the figures' own measures.
- **"Roughly equal" slopes (Figure 1):** no threshold is given, so the paper's own per-channel test from Figure 3 is used.

**Settled from the code or figures**
- **Epochs:** the text says each 30 s epoch was chosen at random. The code's README says the participants and epoch times are in `miscellaneous/fnames_times_ec.mat`, so the raw-data claims need that file or the same times in the dataset.
- **Code only:** the notch widths, ICA algorithm, channel-to-network map and slope-fit interpolation come from the code.
- **36 and 35 channels:** the sentence does not say whether these counts need significance. The asterisks I counted in Figure 3 match both numbers, so significant channels are counted.
- **FDR:** the code's version can reject fewer tests than the Benjamini-Hochberg procedure in the Methods. The Methods version decides, and the code's is a variant.

**Missing from the paper**
- There are no values or p-values for the "no difference" results on mean, broadband and low-range slopes. Those claims are judged on the paper's test alone.
- There is no test for either scalp-map claim.
