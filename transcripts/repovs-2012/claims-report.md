I stopped without writing any claims: `claims/repovs-2012.yaml` does not exist. The paper's supplement is missing from `paper/`, and all of its connectivity results rest on it.

**Text read**
- I read `paper/10.3389-fnhum.2012.00137.txt` (PubMed Central, PMC3358772, flattened JATS). It has the full main text, the Methods and Tables 1 and 2.
- There is no PDF and no supplement; `papers/manifest.yaml` also lists `supplements: 0` for this paper.
- The paper links no analysis code. It says only that the analysis used "custom Matlab" code and R.

**Missing: the Supplementary Material**

The paper gives its location as http://www.frontiersin.org/Human_Neuroscience/10.3389/fnhum.2012.00137/abstract. I did not try to download it.

- **Table S1 (the reason for stopping):** it holds the centre coordinates of every ROI in the four networks (DMN, FP, CO, CER).
    - Every connectivity value in the paper is an average over pairs of these ROIs, so all the main findings depend on the table.
    - The main text gives no coordinates, region list or ROI counts. It only cites Fox et al. (2005) and Dosenbach et al. (2007), and shows the locations in Figure 1, whose image was not supplied.
    - Rebuilding the list from those two papers would be a guess at the method.
- **Supplementary analyses:** these are the ROI validation in controls and the repeat of all analyses without the siblings of people with schizophrenia. The main text calls the repeat "essentially identical" and gives no numbers.
- **Supplemental Methods:** these describe the clinical and cognitive assessments behind the Table 2 correlations.
- **Figures S4 to S10:** these show connectivity for each of the four groups and the correlation scatterplots.

The behavioural results (N-back accuracy and reaction time) don't need the supplement. I left them out too, because the protocol says to write no claims when a supplement like this is missing.

**Counts:** 0 claims, 0 quotes, 0 statistics and 0 criteria. The quote checker was not run, and I named no open details or readings, since the supplement may settle some of them.

**To continue**
1. Add the supplement to the paper store, with Table S1 as the essential part, then rerun this role.
2. Add the article PDF as well if you can. Figures 2 to 5 plot the connectivity values, and the text gives only the test results for them.
