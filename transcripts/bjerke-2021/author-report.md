The bjerke-2021 attempt is finished through step 6. Of 57 claims, 46 are reproduced, 3 partially reproduced, 2 not reproduced and 6 blocked. `entry.py all` passes with 0 errors, and the handover package is in `executed/bjerke-2021/handover`. I have not verified my own work, and nothing is committed or pushed.

The new files are `entries/bjerke-2021/` and `attempts/bjerke-2021-01.yaml`.

## 1. Outcomes

An asterisk marks an outcome that rests on an assumption about a method the paper leaves open.

| Claims | Outcome |
|---|---|
| fig2a, mouse PV densities (10) | all reproduced |
| fig2b and fig3b, mouse CB densities and numbers (11) | all reproduced |
| fig3 and fig4, PV against CB (9) | all reproduced |
| fig5c and fig5d, rat against mouse (10) | 9 reproduced |
| fig5d-hippocampal-formation-density-difference | partially reproduced; CA2 is 42.8% lower in the rat, outside the paper's 11% to 35% |
| fig6-rat-dorsoventral-decrease * | partially reproduced; MEC, LEC and PaS hold, POR does not (p = 0.19) |
| fig6-rat-no-gradient-prs-per * | not reproduced; PrS decreases in all 8 readings |
| fig6-mouse-dorsoventral-decrease * | reproduced |
| fig6-mouse-no-gradient-pas * | reproduced |
| fig6-mouse-por-increase * | not reproduced (p = 0.44) |
| fig7-pv-lower-than-kim | partially reproduced; 4 of 5 percentages match, striatum is 25.5% against 21% |
| fig7-similar-trends-to-kim *, fig7-literature-comparison * | reproduced |
| figs2 and figs3, rater reliability (3) | all reproduced |
| validity-pv (2), validity-cb (2), figs1 (2) | blocked, data_missing |

- **What agreement means:** most of the reproduced number and density claims start from the authors' own section counts. Agreement shows that the deposited counts give the printed results. It does not test the segmentation or the atlas registration.
- **Weakest outcome:** fig6-mouse-por-increase. Of its 32 readings, 21 reproduce the claim, 4 do so in part and 7 do not. I kept the adopted reading because it follows the wording of the Methods, but I had already seen the results of the others.

## 2. Datasets, assumptions and questions

**What I found in the datasets**
- The spreadsheet counts agree with the raw Nutil reports, apart from four cells listed in the notebook. No section is entered twice.
- The manual counts behind the paper's validation are not deposited, nor are the segmentations before hand cleaning. This is the one major finding, and it blocks six claims.
- The mouse PV spreadsheet uses a profile diameter of 11 um where the Methods say 11.3. No outcome changes.
- The `Hippo` sheet leaves VISpl out of the postrhinal cortex.
- Some Mouse10 corrections do not follow the stated rule or have no note.
- Mouse4 is left out without a stated reason, and three Mouse11 sections with reports are missing from its sheet.
- Three rat olfactory averages come from three rats, but their SEM is computed for four.
- The PV data descriptors give the image scale as 10%; the paper and the file names say 15%.

**Assumptions**
- Gradients are judged by a Spearman test at p < 0.05, with sections matched by serial position, corrected counts and all levels.
- Similarity to Kim et al. is measured by Spearman correlation.
- Literature estimates are ranked by absolute difference.

**Questions for the paper's authors**
- By what rule was a gradient called clear, and how were sections matched between animals?
- How is the percentage difference from Kim et al. defined, and how were regions mapped?
- Which 32 literature estimates were compared, and at what limit do they count as well aligned?
- Which hemispheres were counted by hand, and can the manual counts be shared?
- What measure gives the 8% to 29% between researchers?

I asked a reader no questions.

## 3. Points where the protocol was unclear or did not fit

1. It does not say how to choose when most readings of an open method disagree with the best-supported one. I followed the paper's wording and reported the split.
2. It does not say what to do with a blocked claim that can be half tested. I showed the QUINT half in the notebook and kept the claims blocked. The printed QUINT counts nearly match one hemisphere (for example 555 and 340 exactly, and 960 against 961).
3. The atlas-position reading has no bin width. I used the median spacing of the sections in the atlas, not the nominal interval, and recorded it.
4. "Severity" does not clearly cover a sheet that defines a region differently from the paper. I rated it minor.
5. The rule against ": " in plain YAML text excludes some natural wording. I reworded the notes to avoid it.

## 4. Runtime and failures

- The notebook runs in about 3 minutes. The whole attempt took about 1 hour 27 minutes, from 21:53 to 23:20 UTC.
- The first full run failed after 11 minutes on a bug in my gradient code, now fixed.
- Most of that time was the EBRAINS file listing, which is slow on the server. Listing folders in parallel fixed it, and the file lists and reports are identical to the first load.
- The server returned one 500 error during development. The reader now retries.
