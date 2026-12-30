I wrote `claims/jelsma-2025.yaml` with 20 claims. It passes the checker with 0 problems when the supplement's text is included.

**Supplement quotes:** five quotes (`figs1`, `figs2`, `figs3`, `figs4` and `soz-low-node-proximity`) come from the supplement, which is supplied only as a `.docx`. I extracted its text to a temporary file for the check. Run against the main `.txt` alone, the checker reports those five as not found, so the second reader needs to extract the supplement too.

**Text read**
- **Paper:** the PubMed Central full text (PMC12489785) with Methods, and the supplement's text and figure images.
- **Code:** `UMCU-EpiLAB/umcuEpi_CCEP_DTI` at commit a06c6e6.
- **Dataset:** I queried only its archive description (title "STReEF", version, authors), not its files.

**Claims:** all 20 have a quote and a criterion, 13 have expected values, and 3 have statistics. The statistics are the Jaccard test and the two coefficients of the final model. Tests used only to count patients are not recorded as statistics.

**Details the paper leaves open, and the readings named**

| Detail | Readings |
|---|---|
| Summary of network density | median or mean over patients |
| Quartile definition | R type 7 or MATLAB `prctile` |
| Entries used in the Jaccard test | whole symmetric matrix (as the code does) or each pair once |
| Share of nodes in the seizure onset zone (SOZ) | 11 patients, or all 13 with patients 9 and 13 counted as zero |
| "Low" node proximity of SOZ nodes | compared with non-SOZ nodes per patient, or with the patient's own median |
| Marginal and conditional R² | standard definition, marked as an assumption |
| "Similar" and "differed" in Figures 4B and 5 | no bound given; judged on the contrast the legends draw |

The rules for partial outcomes are mine, because the paper gives none.

**Where the code and paper differ**
- The code adds a visual check of every detected evoked response and a minimum baseline SD, which the Methods do not mention. I followed the code on both.
- Its FDR rule omits the Benjamini-Hochberg step-up. I followed the Methods and kept the code's rule as a variant.

**Inconsistencies in the paper, noted in the criteria**
- t(852) = −3.47 is printed with p < 0.0001, but it gives about 0.0005.
- The Figure S5 legend says three positive correlations, but the figure prints a negative one for patient 1.

**Missing**
- **Main figures and PDF:** neither was supplied. Per-patient values from Figures 4 and 6, and the elimination t-values in Figure 7A, are therefore not recorded.
- **Expected Jaccard index:** its median (0.1) appears only in the abstract, so it is reported but does not decide an outcome.
- **Tractography:** the linked code has no script for it, so the structural claims depend on the authors' own matrices or a full rebuild.
