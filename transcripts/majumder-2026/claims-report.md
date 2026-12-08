I stopped without writing any claims, because the paper's supplement is missing. No `claims/majumder-2026.yaml` was created, the quote checker was not run, and I did not open the paper's code.

**Text read:** `paper/10.1038-s41467-026-74869-1.txt` is the version of record (Europe PMC, PMC13473605, open-access JATS). It has the main text, the figure legends, Methods, Data availability and Code availability. Its "Supplementary information" section lists only titles ("Supplementary Information", "Reporting Summary", "Transparent Peer Review file", "Source Data"), with none of their content. There is no PDF.

**What is missing:** the Supplementary Information file from Nature Communications (doi:10.1038/s41467-026-74869-1, online supplementary material). The paper's results depend on it:
- **Supplementary Table 3** (cited 21 times) holds the n and p-values for the main comparisons. The legends of Figs. 1c, 1f, 2c, 2g, 2h, 2j, 3h–p and 6b–d mark significance only with stars and send the reader to this table. That covers the learning-block results and the ALM dynamics comparisons tested on DANDI:001848.
- **Supplementary Tables 1 and 2** hold further details of the manipulation conditions.
- **Supplementary Figs. 1–14** support results the text relies on. These include lick-time CV and trial counts (Supp. Fig. 1), unit quality selection (Supp. Fig. 8), and the regression and mode analyses (Supp. Figs. 9, 10 and 13).

Without Supplementary Table 3, most claims would have no statistics and no sample sizes. Writing them anyway would go against the protocol's stopping rule.

**To continue:** put the Supplementary Information PDF under `paper/`, ideally with the Source Data file, which the paper says holds the behavioural data. Then rerun the reader. The paper's code is at https://github.com/inagaki-lab/Majumder_et_al (Zenodo DOI 10.5281/zenodo.20314082); the next reader should read it before writing criteria.

**Counts:** 0 claims, 0 quotes, 0 statistics, 0 criteria. I did not record any open details, because no claims were written.
