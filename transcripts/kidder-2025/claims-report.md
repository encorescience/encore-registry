I wrote `claims/kidder-2025.yaml`. It passes the quote checker with no problems, and nothing was committed. `git status` also lists `scripts` and several dotfiles; `scripts` is a sandbox device placeholder and the dotfiles look like the same, so the workflow should add only the claims file by name.

**Text read**
- I read the PMC open access version (PMC12713111): main text, Methods and figure legends. It cites no supplement.
- No PDF or figure images were supplied, so no value comes from a plot.
- I also read the linked code at commit `604c30b`. It lacks:
  - the searchlight, cross-decoding, pairwise decoding and pixel model;
  - the Figure 5 linear model;
  - the Bayes factors against chance;
  - the stimulus label list (`masterlist_YodB.csv`).

**Counts**

| Item | Number |
|---|---|
| Claims | 38 |
| With quotes | 38 |
| With statistics | 0 (the paper prints no p-values, intervals or Bayes factor values) |
| With expected values | 16 |
| With criteria | 37 (the other, `fig3a-aspect-peak`, rests on its expected values) |

The ten Figure 5 claims are marked `with_inputs`, because the pixel model needs the image files.

**Details the paper leaves open, with the readings named**
- **Evidence threshold:** BF > 1 (the paper's own) or BF > 10 (a common convention the paper does not name). Claims of absence use BF > 1 only.
- **Onset and offset:** first and last time point with evidence, or the unbroken run holding the peak.
- **Peak:** highest in the epoch, or highest between 50 and 150 ms.
- **Animacy decoding offset:** printed as 525 ms "after stimulus offset". It is read as after onset, or as printed (725 ms after onset).
- **Median images in the aspect ratio model:** a class of their own, or left out.
- **Linear model scaling:** raw or z-scored.
- **Jaccard distance:** on pixel values, or on object masks.
- **Prior for the betas:** full Cauchy, or with -0.5 to 0.5 left out.
- **Temporal generalization:**
  - whether the early times are training or testing times;
  - how wide "around stimulus offset" is;
  - which dimension the "almost no evidence" sentence means (I read it as silhouettes).
- **Animacy model check:** with or without the pixel model.

**Choices the checker should look at**
- **Preprocessing:** the main analysis is unfiltered, as the Methods say. The average reference comes from the code. Variants are named for both.
- **Registry's own measures:** the paper gives none for topography, "almost no generalization", pattern similarity or partial results. Those cut-offs are the registry's and are labelled so.
- **Accuracy tolerance:** a quarter of the distance from chance, because 10% of the accuracy would nearly reach chance.
- **Pairwise decoding folds:** not stated in the paper; taken as leave-one-run-out.

**Missing for some claims:** the stimulus images, the label list and the code gaps above. No claim had to be dropped.

**Exposure to the dataset:** I opened no data. While checking the archive title I printed the registry's target record, which also shows the dataset's folder names, file counts and sizes. No claim uses that information.
