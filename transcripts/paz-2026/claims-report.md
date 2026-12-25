I stopped under Reader step 1 and wrote no claims: the supplement is missing, and several of the paper's results rest on it. `claims/paz-2026.yaml` does not exist, and I changed nothing in the repository.

**Text read**
- I read `paper/10.1016-j.neuron.2026.10.028.txt` in full. Its header says version of record (PubMed Central JATS XML, PMC13864080), though its closing note calls it an unedited accepted manuscript.
- It has the main text, the STAR Methods and the legends of Figures 1 to 7. There is no PDF.
- `papers/manifest.yaml` lists the paper as `stored` with `supplements: 0`, so it doesn't flag the gap.

**What is missing**
1. **Document S1 (Figures S1 to S11 and their legends).** The text cites these figures but includes none of their legends.
2. **Table S1 ("Experimental design and statistical analysis of all key experiments").** The Statistics section refers to it for the details of the tests.

**Findings that rest on the supplement**

These can be tested on single-unit recordings, which is what DANDI:001180 is described as holding:

| Figure | Finding |
|---|---|
| S5A-C | Putative D2-MSNs fire at lower absolute rates during LID onset after repeated treatment |
| S5D-E | D2-MSN firing normalized to baseline does not differ significantly over time |
| S5F-J | Among D2-MSNs, only LID-associated units change their firing |
| S4D-E | Relative D1/D2 firing correlates with dyskinesia severity |
| S6 | LID-associated D1- and D2-MSNs both correlate with AIMs at onset, but only D2-MSNs at offset |

For these, the text gives no p-values, post-hoc results, or unit and animal counts.

Other findings shown only in the supplement:
- **S1:** movement velocity
- **S2 and S3:** photometry baselines, offset phase and ΔF/F amplitudes
- **S4A-C:** activity by behavioral state
- **S7 and S8:** "ON"-state mEPSCs and excitability
- **S9:** membrane properties
- **S10:** reduced D2R sensitivity, which is one of the paper's main conclusions

The main text and legends do cover Figure 4 (putative D1-MSNs) and the other main figures. I did not write a partial file from them because the protocol says to stop.

**Counts:** 0 claims, 0 quotes, 0 statistics and 0 criteria. The quote checker was not run.

**Open method details:** I did not list any. Table S1 and the supplementary legends may settle them, and I did not read the linked code.

**To continue:** add Document S1 and Table S1 to the `encorescience/registry-papers` store. Table S1 is probably a separate file, so check that both are there, then rerun the `claims` role.
