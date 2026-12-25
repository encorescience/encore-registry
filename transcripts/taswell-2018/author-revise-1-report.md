The round 1 revision is finished. No outcome changed: 31 claims are reproduced, 12 partially reproduced, 10 not reproduced and none blocked. The entry passes its check, and the full run took about 15 minutes. Nothing is committed.

## Outcomes
The verifier agreed on 51 of 53 claims. I kept the other two and recorded the disagreement. Without a copy of the protocol, it gave each claim the best outcome among the open readings. The protocol asks for one adopted reading, marked as an assumption.
- **`fig3-null-vs-minus1-learning`** stays partially reproduced; the verifier would say reproduced.
- **`figs5-other-fits-unbiased`** stays not reproduced; the verifier would say partially reproduced.

## Corrected
- **A bug the report did not mention:** the pairwise comparisons of aborted trials and reaction times had a numerical error. It shifted differences by up to 0.002 in the aborted fraction and 0.8 ms. It is fixed and checked against plain paired means, and no verdict changed.
- **Undefined test:** one that was scored as a failure now says "undefined".
- **Parameter recovery:** the check now respects the zero-token floor, and the notebook says recovery is only fair.

## Added
- **Group error term:** I tried four other sets of random terms, and none gives the printed tests.
- **Learning claims:** a table shows both readings beside the printed t values. No single reading fits all six claims.
- **Learning rates:** those for the gain cues are a quarter to a half of the paper's. The group effect stays absent in every variant, but these failures are now described as weak evidence against the paper.
- **Figure 7 aborts:** the bars match each condition's share of a session's aborts, not the fraction of trials the legend describes.
- **Sparkles:** all this animal's sessions in tasks 1 and 2 had short hold times. Leaving them out changes the group pattern of three task 2 learning claims; this is noted, and the outcomes keep all sessions.
- **Other output:** raw trials beside derived values, an unbalanced ANOVA check, pairwise tests that allow for differences between animals, and the CUE model comparison by task.

`questions/taswell-2018.yaml` asks a reader two things: whether the printed degrees of freedom support the criterion's Group test, and whether the abort criterion should name the share.

## Not done
- **MATLAB:** there was no comparison with its own `anovan` output, because MATLAB is not available here.
- **Cash-out interval:** not tested, because no analysis uses it.
- **Short sessions:** covered only by the existing variant that drops unfinished blocks.
