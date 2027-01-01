I wrote `claims/cera-2014.yaml` with 15 claims. The checker reports 0 problems: every quote was found word for word, and the file fits the schema. A second reader has not checked it yet. Nothing was committed.

**Text read**
- **Paper:** the version of record from PubMed Central (PMC4169531), including the Methods, Tables 1 and 2 and the figure legends.
- **Supplements:** both files, the CONSORT checklist and the 2009 study protocol in Italian.
- **Original study:** the paper defers its group, design and acquisition details to its reference 14 (Esposito et al. 2013, `10.1371/journal.pone.0069224`). I read those details online and cite them as "original study".
- **Code:** the paper links none.

**Counts**

| Claims | Quotes | Marked `inferred` (Table 1 only) | With statistics | With criteria | With expected values |
|---|---|---|---|---|---|
| 15 | 13 | 2 | 11 | 15 | 1 (all 11 Table 1 clusters) |

**Details the paper leaves open, and the readings named**
- **Connectivity value taken to group level:** Fisher z of the correlation (main) or the regression weight.
- **Combining a session's three runs:** one model over all runs (main) or an average of per-run maps.
- **Drug-effect threshold:** FDR q < 0.02 (main) or the fixed cut t > 3.93.
- **Error term of the T0 group contrast:** a two-sample t test at T0 decides; the pooled error is a variant.
- **Single claims:**
  - what "with the addition of" means for the T1 regions
  - whether the superior frontal gyrus effect is on both sides
  - whether the T1 posterior insula regions must appear in both groups
  - which atlas area counts as the right middle temporal gyrus
  - which contrast the middle cingulate claim rests on
  - which voxel size the cluster counts use
- **Standard choices:** seed sampling, the brain mask for the Bonferroni count, and how voxels join into clusters.
- **My own choices, labelled as such:** the rule for when a region counts as found, the bounds for "partially reproduced", the measure for anterior against posterior patterns, and the 6 mm coordinate tolerance (the smoothing width).

**Missing or inconsistent in the paper**
- No article PDF was supplied, so I read the figures from their legends only.
- The paper gives no t values or effect sizes per cluster, no rule for naming regions and no measure behind "largely similar".
- Table 1 prints one coordinate as "−407.", which I read as −40.7.
- The cluster sizes only make sense in 1 mm voxels, not the 3 mm the Methods state.
- The text names the left parahippocampus and the middle cingulate, but Table 1 lists neither.
- The text calls the superior temporal gyrus and dorsolateral prefrontal cortex new at T1, but Table 2 already lists them in some T0 maps.

**Exposure to the dataset:** while looking up the title, I also printed the registry's index entry, which showed subject, session and file counts and a few file names. I opened no dataset files, and no criterion uses those counts. The claims file header records the counts I saw, but not the file names.
