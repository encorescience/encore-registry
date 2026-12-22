I wrote no claims: `claims/kanter-2025.yaml` does not exist, because the paper's supplement is missing. The Reader section says to stop when a supplement the results rest on is not there.

**Text read**
- **Main paper:** the version of record (Science 388, eadr0927, 26 June 2025) is complete, with Results, legends for Figs. 1 to 6, and Materials and methods.
- **Supplied supplement:** this is the wrong document. The text under "Supplement: 10.1126_science.adr0927.supp1.pdf" is the bioRxiv preprint of 18 June 2024 (doi:10.1101/2024.06.17.599402). All 37 pages carry the bioRxiv footer. I checked this in the extracted text, not by opening the PDF. The text file's header, "version of record, with its supplements", is therefore wrong.

**What is missing**
- The Science supplementary materials: Figs. S1 to S16 with legends, and Tables S1 and S2. The preprint has only its own Figs. S1 to S8 and Table S1, numbered differently.

**Findings that rest on the missing supplement**

| Missing item | What it supports |
|---|---|
| Table S2 | sessions and object contacts per rat |
| Figs. S4 to S6 | drift controls for neuron number, bin size and firing rate |
| Figs. S7, S8 | REM against foraging controls; drift in MEC and CA1 during REM |
| Fig. S9 | no shift at later object contacts, acceleration at synchronous onsets, movement controls |
| Fig. S10 | shifts robust across all tasks only in LEC |
| Fig. S11 | left and right trials aligned; drift and multiplexing in the figure-eight task |
| Fig. S12 | odor sequence alignment, treadmill time decoding, drift, and the MEC and CA1 comparison |
| Figs. S13 to S15 | spread of slow dynamics, time constants, correlation structure, synthetic networks |
| Fig. S16 | further boundary response and trial decoding results |

**Why the preprint cannot stand in for it**
- It reports seven rats, not nine.
- It uses 2.5-min REM periods, not 60-s segments.
- Its REM theta/delta threshold is 5.0, not 1.0.
- It decodes with a linear classifier, not k-nearest neighbors.
- It has 4 odor sequence sessions, not 10.

**Counts:** 0 claims, 0 quotes, 0 statistics, 0 criteria. I did not run the quote checker, as there is no file to check. I did not list open method details, because the missing legends may settle them. I did not read the Zenodo code (doi:10.5281/zenodo.15199756) or look at the dataset's files.

**To proceed:** replace `10.1126-science.adr0927.supp.pdf` with the supplementary PDF from science.org/doi/10.1126/science.adr0927, extract the text again, and rerun the `claims` role.
