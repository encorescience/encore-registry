# obando-2025, Masís Obando et al. 2025

28 claims reproduced on the dataset, one partially, one not reproduced and one
blocked, for missing data. One outcome, `figs6-lapses-long-decision-times`,
rests on an assumption: that the criterion's "lies within 0.05" of chance means
the whole 95% interval inside 0.45 to 0.55. The first verification round agreed
with 30 of the 31 outcomes and gave `figs21-decaying-threshold-block2` as not
reproduced where the record had partially reproduced; the author kept partially
reproduced. The second round agreed with 30 again and still disagreed on that
claim, as its partial outcome rested on the looser reading of "near 0.5" that
the attempt had not adopted for figs6; the author proposed not reproduced, and
a third round reviewed that one claim and agreed. It pins version
2025-10-14T06:30:37.975811. The paper, Masís Obando, Musslick and Cohen,
"Learning expectations shape cognitive control allocation" (PNAS 122), has 197
online participants make random dot motion judgments for 200 trials at 5, 10 or
15% coherence (Block 1) and then 200 trials at 0% (Block 2), and reports that
learning scales with coherence, that an expected value of control model which
maximizes cumulative reward (EVCL) fits the decision times at the start of
Block 2 better than a greedy policy, and that Block 1 starting drift rate and
change in drift rate both raise the threshold and the decision time of early
Block 2. The claims were written from the version of record and the SI
Appendix without opening the project, which also holds the paper's code; the
attempt used that code to settle the open details, among them the trial scale
(trial / 100), the mean-centred regressors and the natural log. The exclusions
(159 of 197), the Table S1, S2, S6 and S7 regressions, the Block 2 decision
times and all model claims except Fig. S21 reproduce, the model port matching
the paper's own functions exactly. HDDM 1.0.1 failed to build, so the drift
diffusion claims (Figs. 3E, 3F and 4C, Figs. S11, S12, S14 and S15, the fit
checks and the Table S11 DICs) were tested on the deposited posterior samples,
after checking that the fits' input table equals the one rebuilt from the raw
data (61391 trials). On slow Block 1 trials (2945 of 30852 above 1.5 s) the
error rate is 0.466, 0.436 and 0.428, with intervals that exclude 0.5, so
figs6 is partial. In Fig. S21 the model starts Block 2 in the order 5 < 15 <
10% (0.868, 0.975, 0.932 s) against the data's 5 < 10 < 15%, and the paper's
own code gives the same values; the order rests on Block 1 starting thresholds
the tables do not give. The Fig. S2 pilot is blocked. Round 1 found that what
the pilot file holds was not reported, that no reading was chosen for figs6,
that the fits' specification was not shown, that the model port had not been
checked against the paper's code, and that Tables S3 to S5 put a
participant-level value on every trial; in reply these were added, the check of
the port found an error-rate reset that differed from the code's, which was
fixed and changed no outcome, and with standard errors clustered by
participant the decision time effect of Table S3 is no longer significant (p =
0.088). Round 2 found sentences the outputs did not support, among them that
every value was within tolerance over the 159 included, which were corrected.
The author's session ran from about 00:19 to 01:13 UTC, and the notebook takes
4 to 6 minutes; OSF rate-limited the run after about 200 requests, so the first
local run took 11 minutes and only 20 of the 197 raw files were first compared
with the combined CSV, all 197 in the first revision, with none differing. The
final run took 431 s.

The pilot study of Fig. S2 (n = 594, coherences 0 to 30%, confidence
judgments) is not in the project; its only pilot file, evcl1-pilot8, holds 393
participants at 0, 5 and 15% coherence with no confidence probes and none of
the 197 (major). In both deposited DDM input tables, Block 1 trial 200 is coded
as trial 0 for all 153 participants who have it, so the Block 1 fits treat
each participant's last trial as the first; the paper's regressions correct it
and its fits do not (minor). 45 signal detection trials from 30 participants
record response times above the 500 ms limit (up to 1013 ms) and 9 record 0 ms,
which the paper's code drops (minor). The raw files and the combined CSV carry
each participant's recruitment-platform worker id (minor). The 195 of the SI's
raw-data figures are the participants with at least one valid signal detection
trial. In the paper's code, the Fig. S15g joint-panel AUCs replace the fitted
interaction with the product of the main effects (with it they are 141, 117, 88
and 102), one Fig. 3D cell computes the 15% greedy decision time with the 10%
parameters, and the discount factor fit uses other steps than Table S8 and
ignores its bounds; none changes an outcome. The trial row of Table S5 prints
the interaction's estimate, CI and SE. Tables S3 to S5 rest on
pseudo-replication: with one row per participant the slope on mean decision
time is -0.059 (p = 0.27). Two questions are put to the paper's authors: what
bound "around chance" has for slow trials, and which Block 1 starting
thresholds the Fig. S21 model uses. Two questions went to a reader in
`questions/obando-2025.yaml`: which reading of the figs6 bound the criterion
means, and whether "qualitatively matched" in Fig. S21 includes the order of
the conditions.

The author's points on the protocol: it assumes a dataset of recordings and
does not say whether claims on the authors' deposited posteriors may be tested
on them when the fitting package cannot be installed, which was done as a
deviation; `docs/archives/osf.md` does not mention OSF's rate limit, and retry
with backoff was added to the helper; the paper's code is inside the dataset,
not in a linked repository, and it was treated as the code the paper links
with no `inputs`; its rules on readings cover the paper's text but not an
ambiguous criterion, and step 1.6 was applied to figs6; and model-only claims
have no `data` field and were left at the default.

---

The paper's main findings hold up in this data: learning in Block 1 scales with motion coherence, the policy that maximizes cumulative reward (EVCL) fits decision times at the start of the 0% coherence Block 2 better than a greedy policy, and Block 1 starting drift rate and change in drift rate raise early Block 2 threshold and decision time. The diffusion model results were checked on the authors' posterior samples, not refitted, as the fitting package would not install. Among minor claims, the decaying-threshold model of Fig. S21 orders the conditions differently from the data at the start of Block 2, as the paper's own code does, and the pilot with confidence judgments is not in the dataset.

---

This dataset is on OSF, so its entry is in `targets/osf.json`, not `targets/dandisets.json`; its `catalystneuro` field is empty, so the notes have no CatalystNeuro sentence. For the heading I used the first author's full surname, Masís Obando, where `readme_row.py` prints "Obando et al.".
