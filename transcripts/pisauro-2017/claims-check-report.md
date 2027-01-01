**Ready for an attempt: yes** (`ready: true`).

**Checker:** `claims/pisauro-2017.yaml: 34 claims, 28 quotes, 13 statistical values, 0 problems`

I read the full text, both supplementary PDFs, and equation 2 and Figures 1 to 3 on nature.com, because the stored text lacks the images. I did not open the dataset's data. Quotes, statistics, expected values and table peaks match the paper, and I changed none of them. The main findings each have a claim, and all claims come from this paper.

**Changes, by claim**
- **`suppmethods-leaky-model-lowest-bic`**: removed one reading of the BIC penalty (eight fitted terms). The log likelihoods in the Peer Review File give the printed BICs only if trials are counted. I also added Supplementary Figure 5a and 5b to the source.
- **`fig2a-…`, `fig2b-…`, `fig2ab-rt-modulation-larger-than-vd`, `fig2c-…`**: the 600 to 100 ms slope window was credited to the Methods. The Peer Review File says that window is now used only for the comparison with the model. It is now marked as open, with two readings.
- **`fig1c-centroparietal-cluster`**: the criterion now requires a single positive cluster, as the paper states.
- **`suppfig3a-short-long-rt-slopes`**: the printed P = 0.95 does not fit the printed r = -0.06. Data matching both printed r values would have counted as not reproduced; that case is now partially reproduced.
- **`suppfig3b-slopes-independent-of-alpha`**: the criterion now names the paper the legend cites for the wavelet method.
- **`suppfig2b-…`, `suppfig2c-…`**: added the missing dependency on the nine-electrode cluster.
- **`supptable1-rt-map`, `supptable1-vstim-map`**: the statements now name the regions they had left out.
- **Opening comment**: added the slope window readings, support for one alignment reading, and three inconsistencies in the paper.

**Still open**
- **P = 0.95 for short-RT trials:** how it was obtained is a question for the paper's authors.
- **Findings shown only as traces** (Figure 2a and 2b; Supplementary Figures 2b, 2c and 4b): the paper names no test. The criteria either judge direction only or say their test is an assumption.
- **Method choices no source fixes:**
  - how slow simulated trials are handled
  - sign and alignment of the model profile
  - regressor demeaning and scale
  - voxel size behind the 76-voxel threshold
  - form of the PPI model

Only the claims file was edited; nothing was committed or pushed.
