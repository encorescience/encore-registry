# Verifier report, round 2: doi:10.1016/j.isci.2025.112104 on DANDI:001349 (0.250604.1510)

**What I did:** I read the three notebooks, the helper modules, the claims file and the record. I compared the record's notes and my quoted reasons with their sources by script. I did not re-run the notebooks or download the dataset. "Cell" means `reproduce_huang_2025.ipynb` unless stated.

**Counts, from the claims file and the record:** 46 claims and 46 outcomes. 21 are reproduced, 7 partially reproduced, 11 not reproduced and 7 blocked. 13 are marked `assumed: true`.

## 1. Outcomes

**I agree with 45 of 46 outcomes, and disagree with fig5fgh.**

### The assumption (O2 Step7, O3 100 runs, O4 the code's test)

It is stated in the record, cell 14 and the Summary. I find it reasonable, with three limits:

- **O4 (participation test): well supported.** The mean error in non-cluster neurons is −1.7 points with the code's test and −16.5 with the Methods' (cell 13).
- **O2 (synchrony threshold): closer, not matched.** Step7 is off by +0.169 events/s and the Methods by −0.543. No outcome depends on it.
- **O3 (k-means runs): undecided by the tables**, as the author says. With the code's test, it alone decides three outcomes: fig2f, fig4fgh and fig5fgh.

**The adopted reading is not the claims file's main reading, and this changes the outcome of 12 of the 13 assumed claims.** The claims file names the Methods as main (100 runs, 95th percentile, O5 a). Only fig4fgh is the same under both. No summary says this in one place.

| Assumed claim | Recorded (adopted) | Claims file's main reading | My view |
|---|---|---|---|
| fig2e | reproduced | partially | Agree |
| fig2f | partially | not reproduced | Agree; p = 0.0446, and both other seeds agree |
| figs3d | reproduced | not reproduced | Agree |
| figs3e | reproduced | not reproduced (rho 0.087) | Agree, fragile: seed 1 fails |
| fig3a | partially | reproduced | Agree, fragile: seed 1 reproduces |
| fig3b | reproduced | not reproduced (0 of 4 groups) | Agree |
| fig3ef | reproduced | not reproduced | Agree |
| fig4c | not reproduced | **reproduced** | Agree |
| fig4e, L4 below L2/3 | not reproduced | reproduced | Agree; the paper's own values also reproduce it |
| fig4fgh | not reproduced | not reproduced | Agree |
| figs4-distance | not reproduced | partially | Agree |
| figs6c | reproduced | not reproduced (females, p = 0.0004) | Agree, weak evidence of absence |
| fig5fgh | not reproduced | partially | **Disagree: partially reproduced** |

**Why I disagree on fig5fgh (cell 134).** "Not reproduced" comes from one k-means seed.
- Seeds 1 and 2 both give partially reproduced.
- Resampling subjects instead of rows also gives partially reproduced, because the non-cluster p goes from 0.0432 to 0.1103.
- The claims file's main reading gives partially reproduced too.
- The paper's values on the same datasets do give not reproduced.

### Outcomes not marked as assumed

I agree with all 33. Those that need a comment:

- **figs6efg, not reproduced:** correct by the letter of the criterion, since all four readings fail. The adopted failure rests on a male p-value from two animals that the author says "has no meaning". Seeds 1 and 2 reproduce the claim. Read it as undetermined.
- **Five MI claims, blocked:** agree. No bin number gives the table's values.
- **figs7-method-comparison, partially reproduced:** agree, but the criterion defines only "reproduced". "Partially" is the author's grading and should be stated as such.
- **figs7-silhouette (reproduced), figs7-subnetwork-number-stable (not reproduced), figs8 (partially reproduced):** agree, now that they have been run.
- **figs5e and figs5f, blocked as `other`:** agree. I accept the reason given for not using `data_missing`.

### Claims file

- **MI bins:** the header lists "256-bin histograms" among measures "fixed by the Methods and the code". The Methods give no bin number. 256 is the default of a function that, according to the record, no script calls. The author handled this correctly.
- I found no other misreading that changes an outcome.

## 2. Sentences against the printed outputs

The numbers in the "Result" conclusions match the outputs. The record's notes repeat the notebook conclusions word for word, except for the two S9 claims (reworded, also correct) and the two S5 claims (no notebook section).

### Not supported, or overstated

1. **Cell 52 and the fig2e note:** "The data exceed chance from P13 on". This is true only with the code's test. With the 95th percentile, chance exceeds the data at every age (8.63 against 5.12 at P11, 8.02 against 6.16 at P21; cell 51).
2. **Cell 58 and the figs3c note:** "What the data add is the level: inside 0.601 against 0.092 at chance." The outside value rises as much (0.392 against −0.088). The level reflects correlation among all neurons, not subnetworks. The subnetwork-specific gain is 0.183 against 0.132.
3. **README:** "The paper's own tables match the code's threshold and participation test". The record says the same in its assumption text and findings. For synchrony this is too strong: only 28.7% of datasets are within 5% (cell 11). Cell 14 says "closer", which is right.
4. **README:** "outcomes that depend on these choices are marked as assumed". The README's own table marks none.
5. **Record, findings:** "The Methods and the code disagree on details that change 13 outcomes here", with the synchrony threshold listed among them. It changes none.
6. **Record, deviation on the 387 datasets:** "Giving the 12 files the table's sex changes no outcome." This is also attached to the four figs7 and figs8 claims, but `clustering_methods.ipynb` never runs that variant. The Summary (cell 144) makes the same general statement.
7. **Record, DREADD deviation:** "Bootstrap replicates in which a sex or condition is missing are dropped (about 9 to 10%)." This is wrong for the linear models. The figure is 0 of 10,000 for fig5e and 24 for figs6c (cells 125, 128).
8. **Cell 85 and the fig4a note:** "so the missing datasets, not the measure, decide this claim". This is too firm. On the paper's values for the same datasets the gap is 0.641 against 0.634, and P18 is below P21 in 0.45 of replicates.

### Cannot be checked from the outputs

- **Cell 14:** "The choice was made from this comparison and not from the outcomes." The assumption was revised after round 1, when outcomes were known. I see no sign of selection: moving from 10 to 100 runs improves fig2f and worsens fig4fgh and fig5fgh.
- **Cell 144:** the first seed was "fixed before the others were run".

### Not stated anywhere

- **Datasets with no subnetwork are treated differently in the two notebooks.** The imaging notebook counts them as 0 (n = 387). The clustering notebook leaves them out (n = 384), "as in the paper's tables". The fig2e contrast is 0.50 in one and 0.29 in the other. No outcome changes.

### My round-1 reasons in the record

- All 46 are present and in my own words. The only edits are my outcome label moved to the front of 11 of them, and typographic minus signs.
- **Five responses leave out what the reading I judged on gives now:**
  - fig3a: it still reproduces, so this is a new disagreement and is not recorded as one.
  - fig4c: it now reproduces. The response says "as the verifier has it" and "it held only with 10 runs and the code's test", which no longer describes the recomputed results.
  - figs3e: it is now outside the tolerance.
  - fig3b: it is now 0 of 4 groups, not 2 of 4.
  - figs6c: it still fails, now in females.

## 3. Round-1 points

| Point | Status |
|---|---|
| B1 clustering methods not run | Resolved |
| B2 MI mismatch not explored | Resolved; the claims stay blocked |
| B3 two male mice | Resolved as disclosure; the limit remains |
| B4 dependence on O3 and O4 | Mostly resolved: all readings are shown and marked. The departure from the claims file's main reading is not summarised |
| B5 no chance level | Resolved, apart from sentences 1 and 2 above |
| B6 optimizer error | Resolved |
| B7 link check | Resolved, including the after-CNO windows |
| B8 sex U datasets | Resolved for imaging; not run for clustering |
| B9 bootstrap deviation | Resolved |
| B10 model selection | Resolved; F values match the repository for five DREADD measures |
| B11 singleton clusters | Resolved |
| B12 event frequency | Resolved as far as possible: about half of the tables' rasters differ from the deposited traces |

### What remains that bears on a conclusion

1. **fig5fgh:** change to partially reproduced, or record the disagreement and add the subject-resampling result to the note.
2. **The main reading:** say in the Summary and README that 12 of the 13 assumed outcomes differ from the claims file's main reading, and list them.
3. **Seed dependence:** fig3a, figs3e, fig5fgh and figs6efg change with the k-means seed. Three seeds are too few to settle them.
4. **figs6efg:** the README lists it as plainly "Not reproduced". It should carry the caveat that is in the note.
5. **Chance level:** correct the sentences in cells 52 and 58. fig2e, figs3c, fig2d and fig5e meet their criteria without showing structure beyond event rates. The README says so only in general terms.
