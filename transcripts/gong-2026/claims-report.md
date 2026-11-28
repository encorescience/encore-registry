I stopped without writing any claims, because the paper's supplement is missing. `claims/gong-2026.yaml` was not created and nothing else changed.

**What I read:** `paper/10.64898-2026.02.18.705310.txt`, which is bioRxiv preprint version 1, flattened from the JATS XML. It contains the main text, the figure legends for Figs. 1 to 6 and the Methods. There is no PDF. The "Supporting information" section is empty, and the text has none of the Extended Data. The Code Availability section only says code "will be available at https://github.com/lincbrain", with no specific repository, so there was no code to read.

**What is missing:** the Extended Data (Figs. 1 to 6 and Tables 1 and 2). The text points to it for results and for the method choices the criteria would need:
- **Extended Data Table 1-2:** the SNR estimates for each dataset (Results, "Multi-dimensional protocols", last line). The macaque high-resolution "average SNR of ∼45" and the other per-dataset SNR claims would rest on this.
- **Extended Data Fig. 1:** the detailed acquisition parameters and the T2 values of each specimen (Fig. 1 legend).
- **Extended Data Fig. 2:** the fiber-orientation transitions at the gray-white matter boundary.
- **Extended Data Fig. 3:** the hippocampal tracts in human and macaque (mossy fibers, Schaffer collaterals).
- **Extended Data Fig. 4:** the hippocampal subfield distributions for specimen H2. The claim that "the relative relationship among regions was the same" rests on it.
- **Extended Data Figs. 5 and 6:** the synthetic validation used to pick the SANDI and MTE-SANDI network setups (Methods, SANDI and MTE-SANDI). The macaque MTE-SANDI findings in Fig. 6a-b need these to fix the fitting method. Those findings are that soma T2 is lower than neurite T2, that the cerebellum has a high soma fraction, that motor cortex has a larger soma radius, and that the four macaques agree.

Fig. 6a-b is the main finding this dataset (DANDI:001372, macaque) can test. Every result in the paper is shown only in figures, with no numbers or statistics in the text. Without the PDF, I cannot read the panels either.

**To resume:** add the bioRxiv supplementary file with the Extended Data, and ideally the full PDF, to `paper/`. Then rerun the reader.
