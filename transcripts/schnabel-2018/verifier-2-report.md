**Verifier report, round 2: Schnabel et al. 2018 on EBRAINS NHHM-1S5 v1**

The claims file has 24 claims and the attempt record has 24 outcomes: 8 blocked, 10 reproduced, 4 partially reproduced and 2 not reproduced. Cell indices below are those of the current notebook, counted from 0. They are one higher than in my round-1 report from the fig2e cell onward, because a code-excerpt cell (19) was added.

### 1. Outcomes

I agree with all 24 stated outcomes.

- **The 7 beh-* claims and rf-size-and-centering: blocked.** I agree. Cell 12 now lists the variables in an FG file and a UnitData file, and the fields of a unit. None of them holds receptive-field data.
- **fig2e: not reproduced.** I agree (cell 22). Figure > ground has Bonferroni p = 0.17 and 0.2, and 0.13 to 0.26 across the five draws. Corrected over only two comparisons it is still 0.058 and 0.068. One early comparison is significant under both readings.
- **fig3b-edge-late and fig3b-figure-late: partially reproduced.** I agree (cells 26–27).
- **fig3e-dprime: not reproduced.** I agree (cell 30). The claims file follows the paper's text ("MUA sites"), so it does not misread the paper. The match from the authors' code is correctly reported as a variant only.
- **The remaining claims.** I agree with all of them: fig3a (cell 39), both latency claims (cells 34 and 36), fig4ab (cell 42), fig4cd (cell 44), fig5a-sustained-deep (cell 48), fig5b-laminar-edge (cell 52), fig5a-laminar-hole (cell 54), fig6a (cell 58), fig6b (cell 60) and fig6d (cell 62).

**Assumptions.** No outcome carries `assumed: true`. Three outcomes nonetheless rest on choices worth noting:
- **fig4ab-single-units.** "Reproduced" depends on the code's hand exclusion of clusters 363 and 388, which the paper does not mention. Without it, the early edge test gives p = 0.056 (cell 42) and that part fails. The exclusion is stated in the deviations and is reasonable, because it gives the paper's 85 and 59 units. Since the outcome depends on it, it should be marked `assumed: true`.
- **fig5b-laminar-figure-ground.** The criterion defines only "reproduced"; it has no partial clause. "Partially reproduced" is the author's own judgement (the layer effect holds, the post hoc tests fail). It is reasonable, but the record should say that the criterion does not define it.
- **latency-edge-equals-figure.** The claims file leaves the resampling unit to the author. Both units agree, so no assumption is needed.

### 2. Sentences the outputs do not support

- **README:** "The partial outcomes come from the claims file's readings of the Methods (per-channel SNR of 2, channels averaged per layer, d' per recording site)". This does not hold:
  - The d' outcome is not reproduced, not partial.
  - For fig3b-edge-late the authors' code also gives a significant early effect, p = 0.0033 (cell 27). That partial outcome therefore does not come from the readings.
- **README:** the authors'-code variant "gives the paper's laminar statistics". This is overstated for fig5a-laminar-hole: under that variant L2/3 vs L4 is p = 0.05 (cell 54), against the paper's all p < 0.05. It holds for fig5b and for d' (cells 30, 50, 52).
- **README:** "It takes about 20 minutes". Cell 65 prints 14.4 min. This is minor.
- **Cell 44 label:** "60 units, no hand exclusions" heads lines that print 61 units. This is cosmetic.

Everything else checks out against the outputs: every other "**Result:**" sentence (cells 23, 28, 31, 35, 37, 40, 43, 45, 49, 51, 53, 55, 59, 61, 63), the Summary (cell 64), the Checks text (cell 18) and the attempt record's notes. That includes the tie shares and tie-rule p values, the cluster depth and time ranges, the centroid depths, and the per-mouse counts.

**My round-1 reasons in the record:** they are stated faithfully, in my words. One number is wrong, and the error is mine: the fig2e reason, copied from my round-1 report, gives "0.013 to 0.26 across seeds". Cell 22 shows 0.13 to 0.26.

### 3. Round-1 points

**Resolved:**
- **Problem 3** (trials behind the stored averages): my hypothesis is withdrawn. The stored averages are the deposited trials after an 11-sample moving average: median r = 0.9986, slope 0.997 (cell 8). So the gap in the early window is not explained by a different trial set.
- **Problem 4**: the degenerate early-SNR reading is now flagged in the output.
- **Problem 5** (bootstrap ties): the share of ties is now printed. No tie rule gives p < 0.05; the lowest is p = 0.051 (cells 36 and 39).
- **Problem 6** (fig6d lower edge): with h = 100 µm the L2/3 sink is its own cluster, and its lower edge goes from 200 µm to 25–50 µm (cell 62).
- **Problem 7** (fig6a L5 sink): the cluster table confirms that the L5 sink is part of one cluster (cell 58), and the conclusion now says so.
- **Problem 8**: the paired early comparisons for fig2e have been added (cell 22).
- **Problem 9** (depth alignment): now a finding, supported by cells 6, 7 and 19.
- **All items of section C**: the variable lists (cell 12), the code excerpts (cell 19, whose normalization, d' per layer and mean-fill match the ports), the tie shares, the cluster tables, fig2e under reading (b), and the trial counts (cell 8).

**Unchanged and stated:** problems 10 and 11 (the 100 ms baseline; 21 rather than 20 penetrations), and problems 1 and 2 (the authors' code departs from the paper's text for d' and the laminar tests).

**What remains that bears on a conclusion:**
- **fig3b:** the early-window effects remain under every reading and under the authors' code for the edge (p = 0.0033). The cause of the difference from the paper (p = 0.058 and 0.144) is now unknown. The partial outcomes stand.
- **fig4ab:** the outcome depends on the two hand exclusions (see section 1).
- **fig5b-laminar-figure-ground:** "partial" is not defined by the criterion (see section 1).
- **fig6d:** under the primary h = 200 µm the lower-edge test passes only literally. The outcome rests on the h = 100 µm variant, which the claims file names.

### 4. Critical findings

No finding in the attempt record is rated `critical`.

I would rate **finding 1** (`finding-channeldepth-sign`, rated `major`) as **critical**. Cell 7 shows that `channeldepth.mat` equals (c − 8.5)·100 + (sinkmax − sinkmax(1))·3.125 for all 29 penetrations, which is the opposite sign to the Shiftby slicing alignment (cell 19, lines 93–98). Two outputs show which sign is right:
- With `channeldepth.mat` depths, the early background sink scatters across penetrations more than with no alignment at all: SD 208.5 µm, against 134.1 unaligned and 91.9 with the code's alignment (cell 6).
- sinkmax correlates +0.73 with the channel of the sink (cell 6).

The depth error reaches about 540 µm (cell 7). This is depth or layer labelling filed wrong in a file described as the channel-depth information, and nothing in the files shows it. Any laminar or single-unit layer analysis that takes the file as given would come out wrong, which fits the definition of critical.

The other ratings are appropriate:
- **Finding 2** (stored averages, minor): shown in cell 8.
- **Finding 3** (missing data, major): shown in cell 12.
- **Findings 5–8** (minor): shown in cells 9, 10, 11 and 17 respectively.
- **Finding 4** (behaviour not deposited, minor) names no cell. The file list in cell 1 does show it. Minor is defensible, since the dataset never claims to hold the behavioural data.
- **Findings 9–11** concern the paper and the code, not the data, and carry no severity.
