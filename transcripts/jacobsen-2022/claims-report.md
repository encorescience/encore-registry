I've updated `claims/jacobsen-2022.yaml` to the current protocol. It has 29 claims; 26 have quotes and 3 rest on `inferred` notes. Four carry statistics and 28 have criteria. The quote checker passes except for two values it can't find (below). The file validates against the claims schema once YAML dates are read as strings.

**Text read.** The version of record, from the open-access JATS of PMC9142754, with the supplement's text appended: Document S1 (holding Tables S1 and S2) and Document S2 (the typeset article). Nothing the claims need is missing. Figures S1 to S4 and their legends are only images in the supplement PDF, and I couldn't open PDF pages in this run because no PDF renderer is installed. So these values are carried over from the previous reader's reading of the PDF (2026-11-15), and the opening comment says so:
- the Figure S2A statistics;
- the numbers printed in Figures 5C, S3B and S4;
- the pie-chart fractions in Figures 3 and 4.

For the same reason the checker can't find p = 0.0036 and p = 0.0317 (Figure S2A legend), as before. I checked the Table S1 counts in the new text against every claim, and they agree.

**Code.** The paper reports no original code and links no repository. The Methods point to Rowland et al. (2018) for the analysis code and the scores.

**What changed**
- **Datasets:** every claim now lists both `000230` and `ebrains-ph62-jrd`. The EBRAINS record holds the same electrophysiology files as DANDI:000230 (mice sub-58313 and sub-70375). Neither archive's description mentions the histology or imaging data, and the paper deposits them nowhere. Those claims list both datasets as the paper's only deposits, and the author blocks them as data_missing if neither holds the data.
- **Opening comment:** new provenance, the new source of the text, and a paragraph on the two deposits. The old prose noted that the paper doesn't name the EBRAINS deposit.
- **New claim:** `fig2b-inconclusive-similar-trend`, from Discussion paragraph 4: rabies spread over time followed a similar trend in conclusive and inconclusive animals.
- All existing ids, statements, quotes, expected values and criteria are kept; the new text gave no reason to change them.

**Details the paper leaves open, and the readings named**
- **Pulse time for latency:** (a) the start of the TTL pulse, or (b) its end, 1 ms later.
- **What counts as "responsive":** the paper gives no threshold. The reading is a latency of 2 to 4 ms (widened to 1.8 to 4.4) with fidelity of at least 11.64%, the lowest value among the Figure 5C example cells. A comparison with spikes before the pulse is shown as a variant only.
- **"Similar trend" (new claim):** (a) Spearman's rho is positive in both groups for the hippocampal count; (b) it is positive for the count, the spread and the MEC count together. Leaving out the low-count inconclusive animals is a variant.
- **No test reported for MEC inputs rising with time (Figure S2B):** (a) Spearman's rho is positive with p < 0.05; (b) no animal below 22 days has MEC cells.
- **Which session of the day** the Figure 5C example cells come from (there can be two per day): each is tried.
- **Matching the Figure S3 cell across sessions:** the same cluster label if the dataset keeps one, otherwise the best waveform match, marked as an assumption.
- **"Input cells detected from about 2 weeks":** read as detection by recording.
- **Spread measure (Figure S2A):** the number of sections times 40 µm.
- **Grid, head direction and border cells:** classified with Rowland et al. (2018), which neither reader has read; the author takes the definitions and thresholds from it.

**Missing from the paper.** No deposit for the histology counts or the imaging data. The paper also gives no counts for the background-control animals: the only background figure is "18 background cells", the highest control count, in the Results text.
