The claims file now passes the checker and is ready for an attempt. Nothing was committed or pushed.

**Checker:** `claims/reichmann-2022.yaml: 44 claims, 44 quotes, 20 statistical values, 0 problems` (it was 43 claims before I added one).

I compared the file with the main text, the legends, the Methods and the supplement. The supplement spreadsheets (Additional files 3 to 8) are the paper's own files, so I read them; I did not look at the dataset.

**Changes, by claim**
- **Paragraph numbers in the section "Selective breeding and mirror exposure strongly alter the brain transcriptome":** from paragraph 3 on they were off by one, and one paragraph had two different numbers. Fixed in fig3d, fig3g, fig3h, fig3ef, figs4, figs5, fig4a, fig4bc, fig4de, figs6-s7, fig4f, fig4ghi, fig5-stable-breeding-degs, mirror-induced-degs and figs8. figs3 now also cites paragraph 7, where its cohort 1 means appear.
- **fig5-stable-breeding-degs:** the criterion said Additional file 3, Table 1 holds 26 genes. It lists 28, including ptgr1 and lonrf1. The gene check is now at least 24 of those 28. The two "readings" of the Fig. 5e core described the same set; reading (b) is now the four mirror-exposed comparisons only, as the Fig. 5e legend names them.
- **mirror-induced-degs:** the criterion no longer relies on "26 genes of Table 1" (removing either 26 or 28 gives the same list). It now notes that Table 2 lists 394 genes, while the text says 395.
- **Header, figs6-s7, fig4f, magenta-deg-overlap, fig8b:** Additional files 7 and 8 contain the paper's full cohort 2 DEG lists (549 female, 494 male, with the top ten matching Figs. S6 and S7) and the 2788 magenta genes. I recorded what these lists give:
  - 313 genes shared between the sexes, matching the text.
  - 234 and 246 DEGs in magenta, matching the text.
  - Of the first 100 listed DEGs, 85 female and 87 male are in magenta, against 90 and 85 in the text. Both are within tolerance, so the text's values stay as the expected values.
- **fig9df-stripes:** for the X1D post hoc test, the text compares female HAZ with female LAZ, but the Fig. 9 legend says male LAZ. Both are now listed as readings.
- **fig1-haz-increase-over-generations:** the criterion now also tests the adult LAZ trend ("tended to increase"), which the statement contains but the criterion did not check.
- **immune-genes-up-in-haz:** reworded so the statement says three of the four receptors, as in the Discussion.
- **New claim fig8el-unique-modules:** the WGCNA modules tied to a single group (Fig. 8e to 8l) had no claim.

**Still open**
- The WGCNA input, its normalization and the DESeq2 design are left as readings in the header. The 2788-gene magenta module supports the Methods' "50% most variable genes" over the Results' "DEGs of cohort 2".
- The 25% tolerance for "stable" juvenile LAZ is a choice the paper does not make, and that claim's outcome rests on it.
- The GO and KEGG enrichments of the modules (Table 8) have no claim, because the Methods do not say how they were computed.
- Values printed only in figure panels (Fig. 2k and 2l, Fig. 8a, the Fig. 5 Venn counts) could not be read, since no PDF was supplied.

The check entry at the end of the file (2026-12-08, claude-opus-5-5) sets `ready: true`.
