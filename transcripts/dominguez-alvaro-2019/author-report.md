I finished steps 1 to 6: the entry passes its checks, runs clean, and the verifier's package is built. Of the 42 claims, 16 are reproduced, 3 partially reproduced and 23 blocked. Nothing is committed.

## 1. Outcomes

| Claim | Outcome |
|---|---|
| table2-control-as-targets | Reproduced |
| table2-control-ss-targets | Reproduced, on an assumption |
| table2-1-control-cases | Reproduced |
| table2-2-control-type-target-association | Reproduced (chi-square 116.20, paper 117.06) |
| control-as-prefer-spine-heads | Reproduced |
| control-ss-prefer-shafts | Reproduced |
| fig4-control-type-by-target | Reproduced |
| fig5-control-single-multiple | Partially reproduced (two AS on one head 4.3%, paper 3.6%; multiple 6.6%, paper 5.5%) |
| fig6-control-curvature-by-target | Reproduced |
| table3-control-sas-by-target | Reproduced, on an assumption (18 of 18 means) |
| table6-cross-species-pattern (with inputs) | Reproduced |
| table4-control-as-shapes | Reproduced (2561 AS, the paper's number) |
| table4-control-ss-shapes | Partially reproduced (perforated 4.7%, paper 3.9%; one synapse) |
| table4-1-control-cases | Reproduced |
| fig1c-control-horseshoe-more-in-ss | Reproduced |
| fig1c-control-type-share-by-shape | Partially reproduced (SS share of perforated 1.9%, paper 1.6%; the same synapse) |
| fig8-control-macular-as-smaller | Reproduced |
| table5-control-macular-ss-smaller | Reproduced |
| table5-control-sas-by-shape | Reproduced (21 of 21 means) |
| **All 23 claims that need Alzheimer's cases:** table2-ad-as-targets, table2-ad-ss-targets, ad-as-prefer-spine-heads, ad-ss-prefer-shafts, fig4-ad-type-by-target, fig5-ad-single-multiple, fig6-ad-curvature-by-target, table3-ad-sas-by-target, fig7-ad-fewer-as-on-spine-heads, fig7-ad-more-as-on-shafts, fig7-spine-necks-no-difference, fig7-ss-targets-similar, sas-size-by-target-control-vs-ad, ad-interindividual-variability, table4-ad-as-shapes, table4-ad-ss-shapes, fig1d-ad-type-share-by-shape, fig1b-ad-more-fragmented-as, fig1b-other-shapes-not-different, fig8-ad-macular-as-smaller, table5-ad-macular-ss-smaller, table5-ad-sas-by-shape, fig8-as-size-control-vs-ad | Blocked: data missing |

## 2. Dataset, assumptions and questions

**Findings about the dataset (v1, the only published version):**
- **AD cases (major):** the five Alzheimer's cases are absent. A DataCite search found no deposit of them.
- **Counting frames (major):** the two spreadsheets of each stack use one column heading, "Inc. Global CF", for what appear to be two different counting frames. They disagree for 805 of 3423 synapses.
- **Undefined tags (minor):** shape and target are undefined Spanish tags. The size columns have no units and are not marked as uncorrected for shrinkage.
- **Annotation gaps (minor):** a few synapses are untagged, doubly tagged or have no size.
- **Count differences (minor):** 7 of 80 per-case counts differ from the paper, by at most four synapses.
- **Data descriptor (minor):** its methods name the wrong region and layer.

**Finding about the paper:** Table 4 counts 5 perforated and 16 horseshoe-shaped SS in controls, but the Table 5 means fit 6 and 15, as the tags have them.

**Assumption:** one SS (Symmetric 35, M16 stack 3) is tagged both "neck" and "spiny shaft". I counted it on a spiny shaft because Table 2-1 fits only that. This uses the paper's own count to choose the reading. Counted on a neck, both claims marked "on an assumption" would be partially reproduced.

**Questions for the paper's authors:**
- Was that synapse counted on a spiny shaft, and is that the general rule?
- Were three spine-sharing pairs (M16 stack 3) and one head with three AS (AB2 stack 1) left out of Figure 5?

**Questions to a reader:** none.

## 3. Protocol points

1. **Settling a reading from the paper's results.** The protocol does not say whether a reading may be chosen because it matches the paper's own table. I did so, marked it as an assumption and showed the other reading.
2. **No outcome given for a partial match.** Several criteria say only "reproduced when every value is within tolerance". I used "partially reproduced" where the main pattern held and some values missed.
3. **Tight tolerances on small counts.** 10% of a 3.9% share is less than one synapse, so two partial outcomes rest on a single synapse. I applied the criteria as written.
4. **Claims comparing controls with AD.** The protocol has no outcome for "half testable". I blocked them and gave the control half in the notes where useful.
5. **Outside values printed in the paper itself.** The Table 6 species values have no separate source to pin. I listed the paper's table as the input and typed the values into the notebook.
6. **Protocol version.** The newest entry I was pointed to for formats follows pilot-5, so it lacks finding severity and tagged finding cells. I followed the protocol text and the schema.

## 4. Runtime and failures

- The notebook runs in 26 seconds from a clean environment, and the whole session took under half an hour.
- The first full run failed on a syntax error in one cell. I fixed it and the rerun passed with 0 errors.
- I compared tags with the original EspINA session file for one stack only. The 107 synapses with a tag record matched; no record was found for the other 9.

The record is `attempts/dominguez-alvaro-2019-01.yaml` and the entry is `entries/dominguez-alvaro-2019/`. `git status` also lists untracked items I did not create, such as `.bashrc`, `.mcp.json` and `scripts`. The dotfiles look like sandbox placeholders. The workflow should stage only the record and the entry.
