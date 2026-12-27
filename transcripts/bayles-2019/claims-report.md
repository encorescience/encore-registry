I wrote `claims/bayles-2019.yaml`: 35 claims, valid against the schema, with every quote found word for word. S2 Table was not supplied. I continued because no claim's numbers or methods rest on it.

The checker still exits non-zero on 5 p-values. It doesn't recognise the paper's `4.7E-03` style of printing. I confirmed all five by reading Tables 2 and 3.

**Text read**
- I read the version of record (Europe PMC, PMC6564003): main text, Methods, tables, the text of S1 to S10 Figs, and S1 Table.
- The images of Figures 1 to 5 and Tables 1 and 2 were not under `paper/`, so I viewed them on the PLOS site. The significance stars come from those images.
- The paper links to no analysis code.

**Counts**

| Field | Claims |
|---|---|
| Quote | 33 (the other 2 have an `inferred` note) |
| Statistics | 11 |
| Expected values | 13 |
| Criterion | 35 |

**Details left open, with the readings named**
- **RNA-seq model:** sex alone is used, with sequencing lane as a variant. The false discovery rate method is taken as Benjamini-Hochberg, which matches Table 2.
- **t-tests:** Student, Welch, or Welch only when variances differ. For qPCR, the test is run on the ratio to Gapdh or on delta Ct.
- **Figure 1B ANOVA:** Sidak or Bonferroni adjustment. The region effect uses four regions or only the three left ventricular ones.
- **Other choices:**
  - which animals were weighed
  - read pairs or single reads, and what counts as mapped
  - the genes behind the MDS distances
  - how CPM is normalized for the top 100 list
  - which samples give the VMAT1 value
  - where the mouse values come from
- **Terms with no definition:** "most highly expressed", "small", "much higher" and "strong agreement" each have a stated reading, which the outcome rests on.

**Contradictions in the paper**
- Table 1's row labels are the reverse of what the text says for the left ganglion. I followed the text there and named both orders for the right.
- Table 1 is in pmol/mg, although the ganglia were not weighed.
- S6 Fig includes Htr3b, which Table 2 lists as different between the sexes, against the claim that no such gene differs.
- Nr4a2 is marked as confirmed by qPCR but has no star in Figure 3.
- The left atrium has no star, although norepinephrine is said to be higher in all regions.

**Missing from the paper**
- **S2 Table:** all-gene counts and statistics, not supplied. S3 Table was supplied, but I left it unopened because it holds data.
- **Western blots:** there is no Methods section and no test is named.
- **Pathway enrichment and the match to earlier studies:** no usable method is given, so both are marked `methods_underspecified`.
- **Sprague Dawley comparison:** no data deposit is named.

**Disclosure:** looking up the dataset's title in `targets/sparc.json` also printed some of its file names. I opened no files and no criterion uses the names; the file's opening comment says so.
