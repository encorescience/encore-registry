I wrote `claims/kotrschal-2019.yaml`. The quote checker reports 8 claims, 8 quotes, 3 statistical values and 0 problems. Nothing was committed.

**Needs a decision: I saw the dataset's values.** The paper's only supplement is its data file, and the supplied text file ends with that file's contents, one row per fish. I read those individual lifespans before I could tell what they were, which the protocol says a reader must not do. I computed nothing from them, and wrote every statement, expected value and criterion from the article alone. The file's opening comment says this. The second reader will see the same rows unless they are removed from the text first; you may also want a fresh read made without them.

**Text read**
- **Article:** the full text from Europe PMC (PMC6548732), including Methods, Table 1 and the figure legend. On the archive I read only the title and description (plus the DOI, version, date and type fields).
- **Not available:** there was no PDF, so I did not see Figure 1. The paper links to no code and names only the R package `coxme`, without a version.

**Claims**
- **Quotes:** all 8 claims have one.
- **Statistics:** 3 claims have them: selection regime, sex, and their interaction.
- **Expected values:** 5 claims have them.
- **Criteria:** all 8 claims have one.

**Details the paper leaves open, and the readings named**
- **Random effects in the Cox model:**
  - the three terms in Table 1, used as the main reading
  - one intercept per line, as the Methods say
  - replicate plus replicate within selection
- **Survival variable:** lifespan in days (main), or weekly censuses.
- **"22%":** the Results say small-brained fish live 22% longer, while the Abstract says large-brained fish live 22% shorter. The paper's own means give 22% for the first and 18% for the second. Both are named, each with means taken over fish or over lines.
- **Group means:** over individual fish, or over the three line means.
- **Effect in all three replicates:** compared by mean (best supported) or median.
- **Interaction p-value:** the test is not stated. The Wald z test is used, with a likelihood ratio test as a variant.
- **Standard choices, stated as such:** a 0.05 significance level and the `coxme` default for ties.

**Missing from the paper**
- the number of fish per sex, regime and replicate
- whether "60" fish counts those before or after the two exclusions
- which sex and which regime are the reference in the model
