I wrote no claims and created no `claims/tchoe-2022.yaml`. The paper's supplement is missing, and the results depend on it, so docs/protocol.md (Reader, step 1) says to stop here.

**Text read:** `paper/10.1126-scitranslmed.abj1441.txt`, the author manuscript from PubMed Central (PMC9650779, JATS flattened). It contains the main text, Results, Discussion, a short Materials and Methods and the main figure legends 1 to 5. The section headed "Supplementary Material" holds only those main figure legends. There is no PDF.

**What is missing:** the Supplementary Materials of the Science Translational Medicine article (doi:10.1126/scitranslmed.abj1441). In this journal the Methods in the main text are only "Study design" and "Statistical analysis". The detailed methods are in the supplement, and the text sends the reader there for:
- the HGA signal processing behind the rat barrel maps and the human finger and grasp maps (Figs. S16 to S19), and the results across rats, n = 4 (Fig. S20);
- the SSEP recording and processing, including stimulation parameters, filtering and channel exclusion (Figs. S21 to S25, S27 to S30);
- the grasp task, the flex sensor, the beta band definition and the phase-gradient propagation analysis (Figs. S32 to S38);
- the settings of the epileptiform discharge detector and the vector fields (Figs. S40, S41);
- Table S1, the list of subjects and experimental conditions. The author needs it to tell which subject and session behind DANDI:000465 and DANDI:000554 belongs to which experiment.

Without these, the criteria for almost every finding would rest on method details the reader cannot cite: filter bands, baselines, trial windows, how channels are excluded, detector thresholds. The only fully specified test is the Wilcoxon signed-rank test on stimulation trials 4 to 6 (p < 0.001, N = 471, 199 and 304 channels), and even that uses a detector whose settings are in the supplement.

**What to supply:** the Supplementary Materials text or PDF for doi:10.1126/scitranslmed.abj1441 (Materials and Methods, Figs. S1 to S41, Table S1), placed under `paper/`. I did not read the linked code (https://ytchoe.github.io/), because the run stops before step 2. It should be read once the supplement is in place.

**Counts:** 0 claims, so none with quotes, statistics or criteria. No open details were named.
