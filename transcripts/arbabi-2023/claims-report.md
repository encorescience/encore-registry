I wrote `claims/arbabi-2023.yaml`. It passes the schema check, and the quote checker matches all 28 quotes. The checker also flags 9 p-values as "VALUE NOT FOUND" because the text prints them as "4.3 ∗ 10 −6"; I checked each one against the text and they are correct.

**What I read**
- **Paper:** the version of record, as open-access text from Europe PMC (PMC10374462): main text, figure legends 1 to 4, Table 1 and STAR Methods. No PDF was supplied.
- **Supplement:** missing. Document S1 (Figures S1 to S7, Tables S3 and S4) and Tables S1 and S2 appear only as titles. I went ahead because every claim rests on numbers the main text states, as earlier readers in the registry did in the same situation. Because of the gap, the Figure 4G features the text doesn't name (rheobase, sag, AP width and others from Table S3) have no claim, and no values are expected from the S3, S5 or S6 panels.
- **Code:** github.com/keon-arbabi/patch-seq-microglia at commit bb5c0e2, the R analyses plus the IPFX notebook. The repository also holds the paper's per-cell contamination scores. The script that built the full electrophysiology feature tables is not in it; those tables are read from a lab server path.

**Claims**
- 28 claims, all with quotes, 16 with statistics, 18 with expected values, all with criteria.
- 11 are `with_inputs`: the electrophysiology claims, which combine the NWB recordings with outside contamination scores. 4 use `000020` (mouse) and 7 use `000209` (human).
- 17 are `elsewhere`. These rest on transcriptomes, histology or the Scala data, which are in neither dataset.

**Details the paper leaves open, with the readings named**
- **Feature extraction settings:** (F-a) the notebook's settings (filter = 1, baseline_interval = 0.05, subthresh_min_amp = -100), or (F-b) IPFX defaults. The IPFX version is not pinned.
- **Variance partitioning (Fig. 2F, S5E):** (R-a) the Methods replace the term by a random intercept; (R-b) the code drops the term. R-a is the main reading.
- **Correlations on input resistance (Fig. 4A, 4D):** log10 or raw values. The code plots on a log axis, so its correlation is on log10.
- **The 5.2% and 5.1% variance explained:** the method is not stated anywhere; readings are the squared Pearson R on log10 or on raw input resistance.
- **Donor Kruskal-Wallis test:** I followed the code's choice of donors with more than two cells; all donors is shown as a variant.
- **Gouwens against Scala t-type correlation:** whether each type's summary is the mean or the median.
- **Enrichment:** the background gene set for the hypergeometric test.
- **Clustering and the "few differences" claims (Fig. 1, S6C):** the paper judges these by eye, so the test or rule I chose is named as a standard choice.

**Inconsistencies in the paper, recorded in the claims**
- The Gouwens variance model names access resistance in the Results but seal resistance in the Methods and the code.
- The differential expression test is DESeq2 in one Methods section and Wilcoxon in another; the code uses DESeq2.
- The Figure 3C legend puts the significance line at FDR 0.05; the code uses 0.01.
- The code rescales the contamination scores of each dataset to 0 to 1, a step the Methods don't state.

**Missing data a claim needed**
- Only the supplement, as above. The contamination scores, t-type labels and histology needed for the `with_inputs` claims are public in the paper's code repository and the Allen Institute Cell Types Database, not in either dataset.
