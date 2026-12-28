**Checker result:** `claims/bayles-2018.yaml: 35 claims, 35 quotes, 18 statistical values, 0 problems`. It gave the same line before and after my edits.

**Ready:** yes. I set `ready: true` in the new `checks` entry. No claim id changed, and nothing was committed.

**Changes, by claim**
- **Header:**
  - O3 now says the Methods use "fold difference" for both log2FC and the linear ratio.
  - A new O7 says the basis of the 0.05 pmol detection limit is unstated, and that the limit cannot be applied to pmol/mg values without tissue weights.
  - The order of the Xist and Ddx3y p-values is no longer given as evidence of swapped rows, because their adjusted p-values are tied.
- **`gene-filter-counts`:** added the paper's own check, that 0.2 CPM is a count of 8 to 9 in the smallest library.
- **`figs1-scg-normalization`:** "materially" is now the paper's "significantly".
- **`fig1-sympathetic-genes-high`:** removed the "top 10%" reading, which is not in the paper. Ngfr and Ntrk1 are now "likewise expressed abundantly", as the paper puts it.
- **`expression-matches-younger-mice`:** the statement now says the younger mice were heterozygous for Hand2 or Gata3.
- **`fig2-mds-separates-sexes`:** the criterion now says that separation under one of the two readings is enough.
- **`qpcr-agrees-with-rnaseq`:** the criterion required all seven genes to agree, which the paper's own Tcfl5 values fail. It now requires six of seven. FDR < 0.2 is reported only, since the paper used it to select genes.
- **`fig4-scg-sex-differences`:** the statement no longer claims a direction for Slc18a1, which the text does not give.
- **`fig4-scg-lower-expression` and `slc18a1-ntrk3-similar-in-ganglia`:** added supporting passages. The second also reports three more genes, unjudged.
- **`heart-no-dopamine-dopac`, `stellate-dopamine-dopac-detected` and `stellate-no-dhpg`:** each now cites O7. The heart claim says its outcome rests on how entries are marked when weights are missing.

The recorded values from Tables 1 to 3, the chromosome counts, and the readings from Figures S1 and S2 all matched the paper. Each main finding has a claim, and none comes from outside the paper.

**Still open**
- "Among the most highly expressed" has no definition. The top-100 cut is borrowed from another sentence, so a gene outside it may still fit what the authors meant.
- The images of Figures 1 to 4 and the Supplementary Dataset were not supplied. I could not check the stars per gene, the SCG direction for Slc18a1, or the comparison in Sheet 4.
- The paper names no test for neurochemistry, body weight, or stellate against SCG. Student's t-test is an assumption.
- The signs of Xist and Ddx3y in Table 3, and whether Tcfl5 is 2000-fold or 1000-fold lower in the SCG, cannot be settled from the text. The claims list the readings.
- The text does not say what the correction of 6/26/2019 changed.
