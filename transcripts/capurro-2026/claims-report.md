I wrote `claims/capurro-2026.yaml` with 55 claims. It validates, and all 55 quotes and 115 statistical values are found when the checker gets both the main text and the supplement's text.

**Checker problem to know about:** run on the main `.txt` alone, the checker reports 35 quotes and 29 values as not found. Those come from the supplement, which is only a PDF in `paper/`. The file's opening comment says how to extract its text; putting a supplement `.txt` in the paper store would fix it.

**Text read**
- **Main text:** the version of record from PubMed Central (PMC13091574), with Results, legends and Methods.
- **Supplement:** all 26 pages, with Figures S1 to S4 and Tables S1 to S15.
- **Code:** the paper links no analysis code. I read YASA 0.6.5, the slow-oscillation (SO) detector it names, but the paper does not say which version it used.

**Claims**

| | Count |
|---|---|
| With a quote | 55 |
| With a criterion | 55 |
| With statistics | 46 |
| With expected values | 39 |
| Testable on sleep-edfx alone (dataset 3) | 6 |
| Pooled over all three datasets (`with_inputs`) | 41 |
| On dataset 1 or 2 only (`elsewhere`) | 8 |

**Details the paper leaves open, with the readings named**
- **O1, night used:** second or first. The second is best supported: the paper uses SC452, whose first night was lost, and omits SC413, whose second was.
- **O2, end of night:** last sleep epoch of the main sleep period, or end of scoring.
- **O3, artifacts:** they were removed by eye with no list or rule, so this cannot be repeated. The only reading is no extra exclusion.
- **O4, beta regression:** one or two rows per subject, or a per-dataset intercept for pooled data. How proportions of 0 and 1 were handled is also open.
- **O5, longest train:** longest observed, or cut at the table's last length.
- **O6, intervals across breaks in sleep:** counted or not.
- **O7, interval histogram and log-normal fit:** averaged per subject or pooled; location fixed or free.
- **O8, epoch analysis:** SOs classified over the whole night or within the epoch; averaged over epochs or subjects.
- **O9, total sleep time:** time asleep, or sleep onset to final awakening. Table S9's sums support the second.
- **O10, randomization:** 10 repeats pooled, or one repeat. How the 0.5 s minimum interval was enforced is also open.
- **O11, slope:** YASA's formula or the Fig. 5 legend's. Table S12 fits YASA's.
- **Channel, datasets 1 and 2:** C3 or C4.

**Missing from the paper**
- There is no repository identifier for the dataset 1 young recordings, so all 41 pooled claims and 4 dataset 1 claims depend on finding them.
- There is no main-article PDF, so I took Figures 2 to 4 from their legends and the Results.
- The stored text has an empty reference list; I read the references I needed from Europe PMC.

**Inconsistencies in the paper, noted in the file**
- The log-normal values for the randomized data are identical to those for the observed data, so I did not use them as expected values.
- The text says trains of length 2 and 3 differ after randomization; Table S3 shows 3 and 4.
- Table S1 (length 7) and the dataset 1 regression print p-values that do not match their test statistics.
- The dataset 1 density coefficient (0.65) is about ten times the other datasets' and may be a misprint.

The partial-reproduction grades are my own rules, not the paper's, and the file says so.
