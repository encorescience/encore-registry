I've completed Author steps 1 to 5 for lanfranco-2025 and run the handover. Of the 35 claims, 21 were tested and 14 are blocked. `python tools/entry.py all entries/lanfranco-2025` passes with 0 errors, and the notebook runs in about 27 s. Nothing is committed.

**1. Outcomes**

| Claim | Outcome |
|---|---|
| exp1-dprime-increases, exp1-dprime-above-chance-from-31ms, exp1-dprime-chance-at-18ms | reproduced |
| exp1-metad-increases, exp1-metad-chance-at-18ms | reproduced |
| exp1-metad-above-chance-from-31ms | partially reproduced: the t-tests all hold, but the 52 ms BF+0 is 3.54 against 4.5 ± 0.45 |
| exp1-table-s2-means (10 of 10), exp1-table-s2-mratio (5 of 5) | reproduced |
| exp1-mratio-bayes-anova | not reproduced: BF01 = 1.43 against 6.199 |
| exp1-bias-left, exp1-pas-bias-none | reproduced |
| ce1-dprime-chance, ce1-pas-unclear | reproduced |
| exp2: six ANOVA claims and exp2-above-zero-each-touch | reproduced |
| exp3-vratio-constant | reproduced |
| exp1-mratio-constant, exp2-mratio-touches-constant, exp2-mratio-asynchrony-constant | blocked, data_missing |
| the seven ce2 and exp1-vs-ce2 claims | blocked, data_missing |
| exp3-drift-increases, exp3-boundary-increases, exp3-vratio-drift-increases, exp3-rt-no-asynchrony-effect | blocked, data_missing |

**2. The dataset**
- **What it holds:** 12 files, all at version 1, all sha256 matching the target list and the live API. They are aggregated per-participant tables only. Experiment 1 values give Table S2's means and SDs to three decimals, and every frequentist test I ran gives the printed statistic.
- **Data findings:**
  - No trial data (major).
  - Control Experiment 2 not deposited (major).
  - The paper says custom code is on OSF; there is none (minor).
  - No data dictionary or participant identifiers, and the single control folder doesn't say which control experiment it is. The contents show it is Control Experiment 1 (minor).
  - The v-ratio file has 40 participants where the paper says 41; the paper's own F(3, 156) fits 40 (minor).
  - The deposited exclusion criteria differ from the paper's inclusion test: "1 or greater" against "> 1", control items 5 to 9 against Q4 to Q9, and two extra exclusions for long runs of identical responses (minor).
- **Paper findings:**
  - Experiment 2's meta-d' degrees of freedom are printed (2.22, 86.95); the data give (2.02, 86.95), so it reads as a misprint.
  - The Fig. 4C/4F legends print Bayes factor ranges of 0.33 to 1.38, while the data give 1,008 to 1.7e6.
  - The SI says N = 45 for Experiment 2; the main text and data have 44.
  - The Experiment 1 ANOVAs are printed uncorrected although Mauchly's test is significant for both.
- **Questions for the paper's authors:**
  - Which prior and software gave BF01 = 6.199? A fixed-effect prior scale of 1 gives 6.38; the stated 0.5 gives 1.43.
  - Which sample and design gave the Experiment 3 response-time F(3, 120) = 0.646? On the deposited decision times, a between-groups ANOVA gives p = 0.053 and a repeated-measures one gives F = 20 to 39.
- **Assumptions:** none that an outcome rests on. Where the claims file names readings (sidedness, post hoc test, ANOVA design, v-ratio direction), all runnable readings agree. Rows are assumed to be the same participants across files of one experiment, since there are no identifiers.
- **Questions to a reader:** none.

**3. Where the protocol was unclear**
1. Several readings the claims file names cannot be run here because they need trial data: edge correction, the 1/√2 scaling, fit padding, and the pooled-trial reading. I tested on the deposited indices, recorded a deviation, and didn't count those readings as plausible alternatives.
2. One claim (exp3-rt-no-asynchrony-effect) has a testable half (decision times) and an untestable half (post-decision times). The protocol doesn't say whether that is blocked or partial. I blocked it as data_missing, and its notes and notebook cell give the decision-time results.
3. The protocol has no rule for a paper statistic whose stated prior doesn't reproduce it while another prior does. I applied the criterion as written (not reproduced), showed the other priors as variants, and asked the authors.
4. The "same clock" check doesn't apply to aggregated tables with no time series. The notebook says so.

**4. Runtime and failures**
About 21 minutes of the run (05:09 to 05:30 UTC). Two harmless snags: pdftotext was missing, so I read the SI with pypdf, and `jupyter nbconvert` wasn't installed in my dev environment, so I used nbclient for the trial runs. The untracked dotfiles in the working tree (`.bashrc`, `.idea` and so on) were not created by me; I left them alone.
