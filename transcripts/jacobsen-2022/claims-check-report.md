I checked `claims/jacobsen-2022.yaml` against the paper, made five corrections, and the file is ready for an attempt. Nothing is committed.

**Checker result:** `29 claims, 26 quotes, 4 statistical values, 2 problems`. The two problems are the Figure S2A p-values (0.0036 and 0.0317). They are only in the image of the supplement's legend, not in the text, and I confirmed both on the rendered PDF page.

**What I verified from the paper:** The earlier writer could not render the PDF, so I installed PyMuPDF in a temp directory and looked at the pages myself. The values read from figures all match:
- the Figure S2A legend;
- the Figure 2A counts and its 48.4% pie;
- the pie charts in Figures 3B, 3D, 4B and 4C;
- the numbers printed in Figures 5C, S3B and S4;
- the Figure S1 legends.

Table S1 gives the counts the claims use (4, 5, 2, 2, 2 and 16 inconclusive; five conclusive animals at 26 to 30 days). Its hippocampal counts give Spearman R = 0.583 over 27 animals, which matches Figure 2B.

**Changes, by claim:**
- **figs2b-mec-inputs-increase-with-time:** The criterion required p < 0.05, but the paper reports no test for this panel. Table S1's own entorhinal counts give rho 0.29 (p about 0.14), so the claim would have failed on the paper's own numbers. A positive rho is now enough, with the p-value reported. The 22-day onset is now also required, since the statement makes that point too.
- **figs2a-spread-increases-with-time:** The criterion converted spread as "number of sections times 40 µm", which the paper does not say. It also conflicts with the panel: the animal with a single rabies cell is plotted at 0 µm. This is now marked open, with two readings: (sections minus one) times 40 µm, or the distance from the first to the last section.
- **figs1a-no-expression-without-tva:** The statement said unpseudotyped virus "does not contribute". I softened it to the paper's "does not seem to be an issue".
- **fig4a-distant-granule-input:** I removed a wrong note saying the "µm" in the text is garbled; the text reads it correctly.
- **mec-inputs-from-two-weeks:** "Detected" could mean by recording or by histology. Both are now named as readings; the histology one cannot be tested because those data were not deposited.
- **Opening comment:** It now records that the figure values were checked on rendered pages. The new `checks` entry lists each change with its reason.

**Still open:**
- **Responsiveness threshold:** The paper gives no fidelity threshold for calling a cell responsive. The file uses 11.64%, the lowest of the three example cells in Figure 5C. A fast-firing cell could pass that by chance.
- **Cell classes:** Grid, head direction and border cells are classified with the scores and thresholds of Rowland et al. (2018), which the Methods cite but neither reader has read.

Every claim lists both datasets. Each one comes from this paper, and each main finding has a claim.

**Ready:** yes (`ready: true`).
