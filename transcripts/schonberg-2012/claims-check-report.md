**Checker:** `claims/schonberg-2012.yaml: 32 claims, 31 quotes, 28 statistical values, 0 problems` (before and after my edits).

I compared every claim with the full text, including all values in Tables 1 and 2. No statement, quote, source, statistic, expected value or tolerance needed correcting. Each main finding has a claim, and all claims come from this paper.

**Changes**
- **Opening comment, Method F (new item F7):** the paper sets the fixed pump duration to the average RT of "all pumps" but does not say whether control pumps are included. Both readings are now named; the main one pools reward and control pumps.
- **`rt-no-balloon-effect`:** the criterion said Table 1 prints the participant numbers. They follow from its degrees of freedom and note, so I corrected the wording.
- **`no-run-effect`:** taken literally, a RUN effect in one of the five secondary variables gave "partially reproduced", but in two or more gave "not reproduced". It now says "one or more".
- **`fig5a-explosion-parametric`:** the text says posterior cingulate, but Table 2 labels the peak at 0 -14 34 only "cingulate gyrus". The criterion now states this and accepts either that peak or the atlas posterior division.

I also added the `checks` entry. No claim id changed, and nothing was committed.

**Still open** (the paper does not settle these; all are named in the file)
- **Cluster and region matching:** the paper gives no rule. The 10 mm distance, the Harvard-Oxford labels and the thresholds for a partial outcome are the file's own choices.
- **Imaging model:** it is unclear whether motion parameters were included (F2) and how the press that explodes the balloon was modelled (F1).
- **`table1-trial-win`:** the paper does not say which trials the average win covers.
- **`neurosynth-vmpfc-terms`:** no database version or prior is given.
- **Figures:** only the text was supplied, so no claim was checked against a figure image.

**Ready:** yes, the file is fit for an attempt (`ready: true`).
