**Checker result:** `claims/filzmayer-2020.yaml: 39 claims, 39 quotes, 8 statistical values, 0 problems`, both before and after my edits.

No expected value, tolerance, statistic, quote or id needed correcting. Each main finding has a claim, and no claim comes from outside this paper.

**Changes**
- **Header:** I added a mismatch the paper leaves unexplained. The stained stretch-sensitive neurons (56 proximal, 41 distal) outnumber those implied by the reported percentages (about 34 and 31).
- **stretch-sensitive-percent:** I removed "on average" from the statement, because the paper says it only of compression.
- **stretch-area-change:** I added Discussion paragraph 3 as a source. The criterion now says the neurons were "randomly chosen" among those already shown to be stretch sensitive.
- **fig3a-stretch-spikes-proximal, fig3b-stretch-spikes-distal:** Both now refer to that same set of neurons. The legend's Spearman's r > 0.50 rule for drawing the line, previously left out, is shown as a variant.
- **fig6a-compression-code-distal:** The printed percentages favour reading the SP share as a share of ChAT-positive neurons (48 of 75, then 29 of 48). This is labelled as the file's own arithmetic, and both readings stay.
- **nos-men-significant-distal, no-age-effect-responsiveness:** Mann-Whitney is now called a test the paper uses, since Figure 1 also names the unpaired t test.
- **human-stretch-spikes:** I added what the two summaries are taken over: 19 stretches in 4 ganglia, and 63 recordings.
- **human-efs-calcium:** I added a criterion, with definitions from the Methods and n from the Results.
- **fig7b-human-stretch-calcium:** I corrected the name of the cited Methods section.

**Still open** (recorded under `checks`)
- The paper gives no rule for detecting spikes or bounding a burst. It does not say which application defines a responsive neuron, or whether percentages are pooled or averaged over ganglia.
- It names no test for the statements on age, on ChAT and SP by region, or on "significantly" more NOS-positive neurons in the distal colon. The tests in those criteria are labelled readings, and Fisher's exact test is the file's own choice.
- The Wilcoxon test for compression reproducibility is also a reading, because the Methods name it for stretch only.
- Tolerances are 10% even where the paper prints an SD or quartiles. The protocol would allow those as tolerances, but I kept the file's stated reason for not using them.
- No PDF was supplied, so the figure plots were not checked.
- Two minor statements have no claim: human neurons responding to consecutive stretches, and the match to published ChAT and SP proportions.

**Ready:** yes, `ready: true`. Nothing was committed or pushed.
