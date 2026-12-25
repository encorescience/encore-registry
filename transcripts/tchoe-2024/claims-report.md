I stopped without writing any claims, because the text supplied under `paper/` lacks the paper's analysis methods and its supplement. `claims/tchoe-2024.yaml` does not exist. The Reader section, step 1, says to stop in this case.

**Text read:** `paper/10.1126-scitranslmed.adj7257.txt`, the version of record, flattened from the PubMed Central XML (PMC11093107). It has the Introduction, Results, Discussion and the legends of the main figures. There is no PDF.

**What is missing**
- **Methods:** "Materials and Methods" holds only "Study Design". It has nothing on surgery, recording, referencing, filtering, trial handling or how any map was computed. That section also says no statistical tests were used, so the claims would depend on criteria built from those methods.
- **Supplement:** the "Supplementary Material" heading is followed only by the main figure legends. Figs. S1 to S14, which the Results cite, are absent, as are their legends.

**Details the claims would need, not defined in the supplied text**
- **High gamma maps (Fig. 3):** the response window, baseline and display threshold are missing. The band is given only in the Introduction, as 60-200 Hz, when describing earlier work.
- **M1/S1 boundary (Fig. 2):** the P20 and N20 windows, how the correlation map is computed, and the rule for drawing the boundary.
- **Epileptiform activity (Fig. 5):** the settings of the discharge detector, the RMS threshold, and the phase-gradient calculation behind the streamlines.
- **Replicate animals:** figs. S7 and S9 show the second pig and the other rats.

I name no readings for these, because the supplement may settle them.

**What to supply**
1. `NIHMS1987959-supplement-Supplemental_Material.docx`, listed in the PMC record. It is the likely place for the full Methods and the supplementary figures, but I have not opened it.
2. `nihms-1987959.pdf`, the manuscript PDF in the same record, for reading the figures.
3. `NIHMS1987959-supplement-Data_File_S1.xlsx` and Movies S1 to S7, also listed there. The movies are the less important of these.

**Code:** the paper's code is at Zenodo, doi:10.5281/zenodo.10825275. I looked only at its file list. It has MATLAB scripts for sensory mapping, central sulcus mapping, stimulation, epileptiform activity and wave propagation. It could settle details the Methods leave open, but the protocol puts the Methods first, so it does not replace them.

**Counts:** 0 claims, 0 quotes, 0 statistics, 0 criteria. The quote checker was not run, as there is no file to check. Once the supplement is under `paper/`, this Reader run can be repeated.
