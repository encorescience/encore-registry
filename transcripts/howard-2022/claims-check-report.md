The claims file for `howard-2022` is ready for an attempt, and I set `ready: true`. No statement, expected value, statistic, quote or id changed; the edits are to criteria, one `where` field and the header.

**Checker:** `claims/howard-2022.yaml: 28 claims, 22 quotes, 16 statistical values, 3 problems`

The three problems are P = 0.97, 0.86 and 0.35 (Figure 6A, 6B and 6D). They are printed only in the figure image, not in the text. I read the image on PubMed Central, and all three match the file, as do the R values. No quote failed.

I checked every claim against the paper's text, the images of Figures 1 to 6, `plots.R`, the source cells of notebooks 01 and 06 to 09, and IPFX 1.0.3. I did not open either dandiset or `metadata.csv`.

**Changes, by claim**
- **`morphologies-neuromorpho`:** the paper's code gives two lists of the seven cells, which differ in one. Notebook 08 has NMO_159992 (recording 19122043), and notebook 01 has NMO_194161 (recording 19320017). Both are now named as readings.
- **`fig4c-example-hyperpolarization`:**
  - The current step is about -220 pA; the -240 in the file was the axis tick.
  - The current trace shown comes from the NMDG recording.
  - Notebook 08 lists that cell as a putative interneuron.
- **`fig2-example-traces`:** the code draws the current of the mouse cell only, so equal steps in the two human cells rest on the legend.
- **`fig1-region-sex-counts`:** the Methods count 34 patients with temporal lobe epilepsy, while the figure has 33 temporal subjects. The criterion now says why the figure is followed.
- **`fig6-age-input-resistance`:** the code's filter leaves at most 66 cells, not exactly 66.
- **Header:** I added how IPFX computes input resistance when only one sweep qualifies, and how it defines half height for AP width.

**What remains open** (all recorded under `checks`)
- The paper gives 132 recordings but only 129 cells (118 and 11), and does not explain the other 3.
- The Methods do not give the current floor for input resistance. The code's floors are the main result, with two variants.
- The Figure 6 legend says L5 neurons, but the printed R and p values fit about 81 pooled cells. Pooled cells are the main result, with L5 alone as a variant.
- The text and the legends disagree on Figure 3D (whether AP width differs between species) and Figure 4 (which recording solution was used). The criteria say which is followed and why.

Every main finding has a claim, and none comes from outside this paper and its linked code. Nothing was committed or pushed.
