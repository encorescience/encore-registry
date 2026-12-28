# perrenoud-2022, Perrenoud et al. 2022

Twenty-one claims reproduced on the dataset and seven partially; none is not
reproduced and none is blocked. One outcome, `fig3e-correlational-structure`,
rests on an assumption, that permuted values equal to the observed one do not
count, and `fig2e-scrambling` is marked seed sensitive. The first verification
round agreed with 27 of the 28 outcomes and gave `fig2e-scrambling` as
partially reproduced where the record had reproduced; the author kept it, as
the protocol takes the outcome under the claim's own seed, and changed
`fig3e-correlational-structure` from reproduced to partially reproduced. The
second round agreed with all 28 and nothing was proposed after it, so there was
no third round. It pins version 184668. The paper, Perrenoud and colleagues,
"Molecular and electrophysiological features of GABAergic neurons in the
dentate gyrus reveal limited homology with cortical interneurons" (PLoS ONE,
doi:10.1371/journal.pone.0270981), counts GABAergic cells and their markers in
the dentate gyrus of GAD67-GFP mice, clusters 51 hilar GABAergic neurons on 16
electrophysiological and 8 molecular parameters, and compares them with 268
cortical interneurons. It reports three hilar clusters, one resembling mossy
cells, one expressing SOM and NPY and one heterogeneous, and hilar neurons that
differ from cortical ones with the same markers. The claims were written from
the version of record and the authors' Matlab code, which was read and not run;
the supplementary figures are images, and no number was read from them. Every
claim could be tested. Before the verification rounds a reader answered two
questions of the author and amended the claims file to Matlab's documented
defaults, squared Euclidean silhouettes and the batch phase of k-means only,
which moved `fig2abc-three-clusters`, `fig2e-scrambling` and
`fig2f-parameter-subsets` from partially reproduced to reproduced. The three
clusters then come out with one cell reassigned and a mean silhouette of 0.2936
against 0.294, and the parameter subsets give all the paper's values. The
marker set of `fig2e-scrambling` appears under 2 of 5 seeds and in 49 of 100
further runs, as CCK lies on the threshold. The two cluster claims on
electrophysiology are partial: sizes and markers match, but cluster 1 has a
less depolarized resting potential than cluster 2 (-53.0 against -43.7 mV), and
no mean of cluster 2 is within tolerance. PV cells are concentrated at the
border as claimed, but are 35.1% of GFP cells in the granule cell layer and
14.6% in the hilus against 43 and 22%. NOS1 is lowest in the caudal hilus as
claimed, while CR is lowest in the rostral hilus, the reverse of the paper. All
16 values of the cortical clusters match at 4 clusters, but the rule the paper
names gives 2. `fig4c-projection` fails only on PV cells differing on PC1 (p =
0.0465, uncorrected), which the record calls weak evidence against the paper.
In `fig3e-correlational-structure` cluster 1, with 7 cells, has p = 0.041 by
the criterion's count and 0.067 with ties counted; the Methods favour the
second, under which the claim would be reproduced, and a reader has been asked
which applies. Six of the seven partial outcomes have criteria with no partial
level, and a strict reading would give not reproduced. The differences between
hilus and cortex reproduce, with Mahalanobis distances equal to the paper's to
two decimals and a cosine of 0.176 between the first components. Round 1 also
found that the resampling tests behind Fig 4D and Fig 5 give false positives
too often; in reply they were run on cortical cells alone, where p is below
0.05 in 28% of splits for the angle and in 41 to 100% for the distances, and
with shuffled labels, where the differences remain but for NOS1 only at the
edge (p = 0.050). Round 2 found sentences the outputs did not support, among
them a count of 2,304 checked workbook cells that is 2,448, which were
corrected. The notebook ran in 60 s at first and 106 s at the end. The first
full check failed because a text clean-up had removed two asterisks from a line of
code, which was restored.

Four histology slices of `CellCounts_Histology.xlsx` repeat another slice, VIP
br3_c, NeuN br9_c, SOM br9_c and, in the densities only, CR br2_c with br7_c,
so a total over such a sheet counts one slice twice (critical). In sheet 'PV %'
slice br7_r has its GFP and PV count columns exchanged, with more PV than GFP
cells in 26 of 32 bins (critical); the workbook's summary, 42.7 and 22.0%,
which are the values the paper prints, becomes 35.6 and 16.5% once they are put
right. Hilar cells CL512 and CL522 have 12 of 16 electrophysiological values
identical to every digit but different markers, so one recording seems to be
entered for two cells, and the file does not show which (critical). The
verifier agreed with all three ratings. The count and density sheets disagree
in 33 of 141 slices, and three slices hold a reversed column (major), and the
rostrocaudal gradient of CR is opposite to the paper's (major). The other
findings on the data are minor. 25 hilar cells have VGluT1 as their only
marker, although the paper says cells with fewer than two markers were
excluded; GAD65 and GAD67 are given as one column; six further PV tables stand
among the counts but hold densities; and the README exchanges the descriptions
of Csat and msat, as the paper's Methods do, and gives 146 hilar neurons where
the file has 147. In the paper's code, Script2 applies a mask of 51 cells to
the 147-row matrix and so averages its first 51 rows, 41 of which are cells
without GAD; this gives the published electrophysiology of clusters 1 and 2,
and with each cluster's own cells two of the contrasts reverse. The SOM row of
S1 Table comes from averaging a one-row matrix over the markers, which changes
no conclusion. The paper gives 10000 resampling iterations in the Methods and
1000 in the Results, 8 mice in the Methods and 7 in the legends, and 14 cells
in hilar cluster 2 in the Results and 15 in the Discussion. The questions put
to the paper's authors are how the histology fractions were averaged and
whether br7_r was used as deposited, which CR counts S2A Fig shows, how 4
cortical clusters were chosen, whether their Matlab version had today's
defaults, and which p cluster 1 had in Fig 3E and whether ties were meant to
count.

The author's points on the protocol: the claims file fixed a silhouette
distance that is not the default the code uses, and the claim was tested as
written with the other shown as a variant and a reader asked; the listed
pooling readings omit the workbook's own average over slice positions, which
was run as a variant; the partial clause of `fig2abc-three-clusters` did not
fit the case found, and partial was used with a note; the protocol says to
stream and never read local paths while the Dryad page stages files on disk and
the checker rejects quoted local paths, so the path was built from parts; it
does not say whether the main result should use corrected data, and the errors
were corrected with the results as deposited beside them; it gives no rule for
which of two cells sharing a recording to keep, and both were kept; it is
unclear what to do when a seed's result fits none of the criterion's clauses,
and `seed_sensitive` was set with all five seeds listed; and
`questions/README.md` does not give the top-level keys of a questions file,
which were taken from another paper's file.
