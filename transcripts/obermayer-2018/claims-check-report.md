I checked the claims file against the paper. With my corrections it validates, and I've marked it ready.

**Checker result:** `claims/obermayer-2018.yaml: 24 claims, 24 quotes, 44 statistical values, 0 problems`. That is the same result before and after my edits.

Statements, quotes, sources, statistics and expected values matched the paper for every claim. All the main findings (the Discussion's points 1 to 7) have a claim, and nothing comes from outside this paper. The corrections were in the criteria and the opening comment.

**Changes, by claim:**
- **Opening comment, open detail O4:** the second reading of the MC spike-count window ended at 500 ms, which the paper never gives. It now runs until the MC stops firing after the train, the "APs during lateral inhibition" of the Fig. 6c legend.
- **supfig1-two-ipsp-clusters:** removed a made-up 20 ms delay cut-off and a vague "no ambiguous pair" condition. Two choices the paper doesn't make are now labelled as standard choices: clustering the light OFF responses, and the MATLAB kmeans defaults.
- **supfig2-bath-ach-ipsp:** the file said the figure labels these pairs mPFC, and I couldn't check that (no PDF renderer here). The reason to search both areas now cites the Discussion, which places bath ACh in the mPFC, while panel A says S1.
- **fig3-nicotinic-not-muscarinic:**
  - The df arithmetic was wrong. df (12, 24) fit 13 pairs by 3 conditions, where F is the pair factor.
  - The printed p values don't follow from the F values. The F values give p of about 0.063, 0.036 and 0.041; the paper prints p < 0.01, 0.0082 and 0.0012.
- **supfig3-opto-pc-mc-epsp-unaffected:** the absence was judged on two effects, but the paper reports only the interaction. It is now judged on the interaction alone, with the light main effect shown as a variant.
- **fig6-presynaptic-vm-unchanged:** the window for the light ON membrane potential was written as if the paper gave it. It is now labelled a standard choice.
- **fig6c-mc-ap-number:** "same pairs as the delay claim" was wrong (n = 7 here against 6 for the delay). I also noted that the legend doesn't say whether the light test is two-tailed.
- **fig7-human-lateral-inhibition:** the "seven of nine means within tolerance" rule was made up. Reproduction now needs all nine means within tolerance.
- **fig8-human-putative-mc:** the statement lists spike accommodation but the criterion didn't test it. Added.
- **fig9-human-ach-lateral-inhibition:**
  - The df reading was wrong. df (5, 15) fit a complete 6 pairs by 4 conditions layout, where F is the pair factor.
  - The amplitude p of 0.09 conflicts with its F = 7.153, which gives p near 0.001.

**Still open** (recorded in the checks entry):
- In Fig. 3 and Fig. 9 the reported F values look like the pair factor, so the paper's own tests may not test the drug or light effect at all. The Fig. 9 "amplitude unchanged" claim rests on a test whose printed p conflicts with its F.
- Whether the bath ACh pairs in Supplementary Fig. 2 are from S1 or mPFC.
- How AP threshold is defined. This could affect the "threshold unchanged" tests in Fig. 6c and Fig. 10e.
- Which cluster the Supplementary Fig. 1 centroid (5.582, 15.01) belongs to. It is read as the fast cluster's; the legend doesn't say.

**Ready:** yes. The entry is recorded with `ready: true`. Nothing was committed or pushed.
