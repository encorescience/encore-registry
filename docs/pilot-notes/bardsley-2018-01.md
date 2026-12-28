# bardsley-2018, Bardsley et al. 2018

Eleven claims reproduced on the dataset, plus nine that also use outside
inputs (`with_inputs`: GEO counts, GO or KEGG annotation); none partially on
the dataset alone, plus one with those inputs; none not reproduced; and three
blocked, all for missing data. Four claims on the authors' GEO and SRA deposits
alone (`data: elsewhere`) and the link claim `geo-counts-link`, which the author
added, are counted apart, all five reproduced. Six outcomes rest on an
assumption: `go-phosphoric-ester-hydrolase`, `go-other-mf-groups`,
`go-cellular-component` and `kegg-pathways` on the default background of the
enrichment tests, `phosphatases-most-affected` on classing genes by GO
annotation, and `table1-mapping-rate` on an unpaired t-test. The first
verification round agreed with 28 of the 29 outcomes and gave
`phosphatases-most-affected` as partially reproduced where the record had
reproduced; the author kept it with the disagreement recorded, and the second
round agreed with all 29, so there was no third round. It pins version 3. The
paper, Bardsley, Davis, Ajijola, Buckler, Ardell, Shivkumar and Paterson, "RNA
Sequencing Reveals Novel Transcripts from Sympathetic Stellate Ganglia During
Cardiac Sympathetic Hyperactivity" (Scientific Reports,
doi:10.1038/s41598-018-26651-7), compares the transcriptomes of right stellate
ganglia from four spontaneously hypertensive (SHR) and four Wistar rats, and
reports 776 differentially expressed genes, over-represented ion channel,
phosphoric ester hydrolase and glutamate-related groups and pathways, and
qRT-PCR of 15 channel genes in rat and human ganglia. The RNAseq claims could be
tested; the three qRT-PCR claims, two in rat and one in human ganglia, could
not. The claims were written from the full text and supplement without the
images of the main figures, and the paper links no code. The dataset holds
result tables, so the differential expression claims were judged on the authors'
own DESeq2 table and checked by running the test again from the GEO counts, with
the R steps ported to Python (the test statistics correlate at 0.99995); the
raw reads were not quantified again, and the regularised log and variance
stabilising transformations were not compared with R. The dataset's adjusted
p-values give 768 genes, and filtering with alpha 0.05 gives the paper's 776,
353 up and 423 down in SHR. All 15 ligand-gated channel genes are significant,
and the ten with a stated direction have it. Extracellular ligand-gated ion
channel activity is the first molecular function group, with 15 genes and an
adjusted p of 3.01e-05, and is also first with the tested genes as background;
with that background none of the four groups of `go-other-mf-groups` passes for the
768-gene list and only one of the five cellular component groups does.
`kegg-pathways` is partial because retrograde endocannabinoid signalling has 14
genes, not 16: the authors' KEGG release could not be identified, and the March
2017 pathways used have 104 genes there against 155 in the deposited table,
which itself has all of the paper's counts. `phosphatases-most-affected` has 21
of 33 genes by GO annotation and 16 of 33 by gene name. The evidence for no
difference in mapping rate (p = 0.108, four samples per strain) and in B2m
(adjusted p 0.286, unadjusted 0.0485) is weak. Round 1 also found that the
sample match to GEO was circular and that the KEGG shortfall came from the
annotation; in reply samples were matched by accession against GEO's own record,
and a variant that adds 45 complex I genes to the pathway gave 16, but it was
built after seeing the deposited table and decides nothing. Round 2 found
sentences broader than the outputs, on the background, the phosphatase majority
and the KEGG variants, which were corrected. The author asked a reader no
questions. The author's work took about 27 minutes (16:13 to 16:40 UTC), and the
notebook ran in 41 s at first and 59 s at the end. The first port of DESeq2 gave
816 genes, not 768, until it followed the exact line search, and the first
version of the GO `simplify` step dropped tied groups; both were fixed during
the run.

The dataset has no qRT-PCR data, for the rat ganglia or the human ones, though
the paper reports both and the readme says the dataset is complete; GEO and SRA
hold RNAseq only, and the authors' data descriptor (doi:10.1038/sdata.2018.123)
shows the rat results only in a figure, so three claims are blocked (major). The
other findings on the data are minor. The dataset describes eight subjects and
eight samples but holds no value for any single sample, only means per strain
and test results; the readme points to GEO GSE110197, whose Salmon files
reproduce the strain means. 25 gene symbols in
`Differential_expression_WistarVsSHR.csv` were turned into dates by a
spreadsheet, and Mar-01 and Mar-02 each stand for two genes, so joining it to
`Average_per_strain.csv` by symbol loses these genes; the ensembl and name
columns tell them apart. The adjusted p-values were filtered with DESeq2's
default alpha of 0.1 and give 768 genes at 0.05 (350 up, 418 down), not 776. The
columns of that table have no description: the fold changes are of SHR relative
to Wistar, while the file name reads Wistar vs SHR, and they are shrunken
(log2FoldChange of Grin2b is 1.13, while the strain means give 2.38). The GO
tables list Cyct where the significant gene is Pde11a, and Myh8 where it is
Myh2. The GO and KEGG tables do not state the annotation release, the type of
gene id, the background or the cut-offs, and the biological process table lists
groups up to an adjusted p of 0.043 although the paper's cut-off is 0.01. The
strain of two of the four Wistar rats is spelled WIstar in `subjects.xlsx` and
`samples.xlsx`. In the paper, the Results give about 55% of the genes as
upregulated and 45% as downregulated, the reverse of the Figure 2 legend and of
the data; the enrichment tests were run on the 768 genes, not the 776; "~22
million reads per sample" is the depth of one sample on one lane, against 43.2
million read pairs per sample in the SRA; and Supplementary Table 1 lists Cyct
in place of Pde11a. Five questions are put to the paper's authors: whether the
default backgrounds of enrichGO and enrichKEGG were used, when enrichKEGG was
run and how genes were converted to Entrez ids, which test compared the mapping
rates, how genes were classed as phosphatases, and which table assigned
transcripts to genes.

The author's points on the protocol: the claims file did not mark which claims
need outside data, and `data`, `where` and `depends_on` were added to it with
the link claim; GEO and SRA, where the authors deposited this paper's data, are
not listed in `docs/archives.md`, and were treated as `elsewhere` or
`with_inputs`; inputs must have a DOI or a commit, which GEO, SRA and
Bioconductor files lack, so accessions and SHA-256 hashes were recorded, with no
hash for the SRA counts; it does not say whether porting a named R version is
acceptable, and the port was recorded as a deviation; it is unclear when to mark
`assumed` for a detail the paper omits but the deposited files show; and
`claims_check.py` reports seven p-values as not found that the claims file's
header already explains.
