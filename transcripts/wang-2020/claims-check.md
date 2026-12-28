# wang-2020 · claims-check · run 51831182823

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls -la paper claims | head -50; wc paper/*.txt; python tools/claims_check.py claims/wang-2020.yaml paper/*.txt
```

**Agent calls Read**

```json
{
 "file_path": "claims/wang-2020.yaml"
}
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md"
}
```

Result: not kept, because it reads the paper's text.

```
1	# Protocol for an attempt
2	
3	Version: `pilot-20`. Record this version in the attempt's provenance.
4	
5	This is what agents, or people, do to attempt a target and deposit the
6	result. A target is a dataset in a public archive and a paper it names. How
7	each archive's datasets are named, versioned and read is in
8	[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
9	([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.
10	
11	An attempt has three roles, each a separate run with a separate context:
12	
13	- The **reader** reads the paper and writes the claims file: every finding,
14	  and how each is to be tested, taken from the paper. A second reader checks
15	  it against the paper. Readers never see the dataset's data.
16	- The **author** tests the claims on the dataset. It reads the paper to
17	  understand the claims, but the claims file binds it: it cannot change a
18	  claim's statement, expected values or criterion. A method detail the file
19	  lacks it takes from the paper, citing the passage, and it asks a reader
20	  only when it believes the file misreads the paper.
[... 800 more lines not kept]
```

```
1	# Claims for Wang, Liu & Yao (2020), "Control of adaptive action selection by secondary motor
2	# cortex during flexible visual categorization", eLife, doi:10.7554/elife.54474, on
3	# DRYAD:1c59zw3rs.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
5	# 2026-12-25, protocol pilot-20 as stated in docs/protocol.md, reader role.
6	#
7	# Text read: the version of record in PubMed Central (PMC7343391, JATS XML flattened), with
8	# Results, Methods, and the legends of all figures and figure supplements. No PDF was supplied,
9	# so no figure was seen. The source data files (Figure 1 source data 1 to Figure 6 source data
10	# 1), which hold the "complete statistics", are named in the text but not supplied. Claims rest
11	# on the text and legends; a p-value printed only there or as an asterisk whose comparison the
12	# text does not name is not recorded.
13	#
14	# Code: the paper links none. It names psignifit (Wichmann and Hill 2001), Matlab 2017b fmincon
15	# with the sqp option, fitcsvm, and GraphPad Prism. Every method below is from the text.
16	#
17	# The archive's description (title, abstract, usage notes; no file opened) lists two parts.
18	# "Behavior": one file per session, with outcome, block type and stimulus per trial, and response
19	# latency per trial. "Recording": one file per mouse, tracked units after duplicate screening,
20	# spikes aligned to the Go signal, with the trial information of each unit.
[... 1110 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper; awk 'length>0{print NR": "$0}' 10.7554-elife.54474.txt | head -c 48000
```

```
<persisted-output>
Output too large (46.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0a1e4233-adc7-40f2-b4ab-996928981e12/tool-results/brxuor9xz.txt

Preview (first 2KB):
1: DOI: 10.7554/elife.54474
2: Version: version of record
3: Source: PubMed Central (NCBI E-utilities) JATS XML (PMC7343391)
4: Stored: 2026-12-20
5: Extracted: JATS XML flattened
6: ------------------------------------------------------------------------
7: Control of adaptive action selection by secondary motor cortex during flexible visual categorization
9: Adaptive action selection during stimulus categorization is an important feature of flexible behavior. To examine neural mechanism underlying this process, we trained mice to categorize the spatial frequencies of visual stimuli according to a boundary that changed between blocks of trials in a session. Using a model with a dynamic decision criterion, we found that sensory history was important for adaptive action selection after the switch of boundary. Bilateral inactivation of the secondary motor cortex (M2) impaired adaptive action selection by reducing the behavioral influence of sensory history. Electrophysiological recordings showed that M2 neurons carried more information about upcoming choice and previous sensory stimuli when sensorimotor association was being remapped than when it was stable. Thus, M2 causally contributes to flexible action selection during stimulus categorization, with the representations of upcoming choice and sensory history regulated by the demand to remap stimulus-action association.
11: ## Introduction
...
</persisted-output>
```

**Agent calls Bash**

```bash
cd paper; awk 'length>0{print NR": "$0}' 10.7554-elife.54474.txt | tail -c +48001 | head -c 48000
```

```
<persisted-output>
Output too large (46.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0a1e4233-adc7-40f2-b4ab-996928981e12/tool-results/b68pg5pzw.txt

Preview (first 2KB):
/bin/bash: line 1: cd: paper: No such file or directory
mean ± SEM) than in the saline sessions (5.45 ± 0.40, mean ± SEM, p=0.049, n = 10, Wilcoxon signed rank test). For control mice with EGFP expressed in M2, data from saline and CNO sessions did not differ in the correct rate for reversing stimulus during either the stable or the switching period ( Figure 4—figure supplement 2 ). On the other hand, M2 inactivation did not affect the correct rate for the non-reversing stimuli, the number of trials within a block, the number of switches per session or the distance between the two subjective categorical boundaries estimated from trials after the switching period ( Figure 4—figure supplement 3 ), indicating that M2 inactivation did not cause general deficit in motor control or visual perception. Thus, bilateral M2 inactivation impaired adaptive action selection for the reversing stimulus specifically during the switching period when the mice needed to remap the stimulus-action association.
...
</persisted-output>
```

**Agent calls Bash**

```bash
cd paper; awk 'length>0{print NR": "$0}' 10.7554-elife.54474.txt | tail -c +96001 | head -c 20000; ls; grep -n -i "source code\|github\|dryad" *.txt | cut -c1-400
```

```
/bin/bash: line 1: cd: paper: No such file or directory
t trial (stable period: Pearson’s r = −0.87, p=3.2 × 10 −23 ; switching period: Pearson’s r = −0.92, p=9.5 × 10 −31 ; n = 72, Figure 5L ), and such effect could be observed for M2 neurons recorded in both hemispheres ( Figure 5—figure supplement 5 ). Using a sliding window of 50 ms, we found that the negative correlation was observed in all time bins, including those time bins between central port entry and stimulus onset. For the sliding window analysis of correlation between the preference for left-right choice in current trial and the preference for stimulus in the trial before last ( Figure 5—figure supplement 6 ), the statistical significance of the correlation diminished in most time bins. Thus, the result suggests that the choice preference of M2 neurons is strongly influenced by stimulus history, and the preference for choice in current trial is coupled to the preference for stimulus in the last but not earlier trial. For wrong trials, however, the correlation between choice preference and previous-stimulus preference was not significant (stable period: Pearson’s r = −0.15, p=0.2; switching period: Pearson’s r = 0.08, p=0.5; n = 72, Figure 5M ). Furthermore, the preference for ipsilateral-contralateral choice in current trial did not exhibit a significant correlation with the preference for stimulus in last trial, for either correct or wrong trials ( Figure 5—figure supplement 7 ). Thus, the left-right choice preference of M2 neurons was intimately related to the preference for previous stimulus in correct trials, consistent with the finding that sensory history of previous non-reversing stimuli was important for correct action selection in the task.
375: We further trained linear support vector machine (SVM) classifier to decode upcoming choice or sensory history from M2 responses to the reversing stimulus (see Materials and methods). The analysis was applied separately to correct (or wrong) trials in 
[... 46 more lines not kept]
```

**Agent calls Bash**

```bash
cd  awk 'length>0{print NR": "$0}' paper/*.txt > $TMPDIR/p.txt; head -c 28000 $TMPDIR/p.txt | tail -c +2000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
head -c 53000 $TMPDIR/p.txt | tail -c +28001
```

```
als.
121: ( A ) Parameters of model 1. ( B ) Parameters of model 4. ( C ) Parameters of the RL model. ( D ) CV likelihood of different variants of the dynamic-DC model. For each of the reduced model variants (model 2 – model 7), we compared the CV likelihood with that of the full model. Dashed line, the CV likelihood averaged across 10 mice for the full model. ( E ) Comparison of CV likelihood between the RL model and model 1 of the dynamic-DC model. p=0.004, Wilcoxon signed rank test. ( F ) Comparison of CV likelihood between the RL model and model 4 of the dynamic-DC model. p=0.002, Wilcoxon signed rank test. ( G ) Best model frequency (number of mice a model being the best model) for each model. *p<0.05, **p<0.01, n = 10 mice, Wilcoxon signed rank test. Error bar,± SEM. See Figure 3—source data 4 for complete statistics.
123: Figure 3—figure supplement 2. Model simulation for model 1 and model four using the parameters of the model fitted to data in all trials. ( A ) Simulated performance for the reversing stimulus in trials before and after the boundary switch for model 1 (left) and model 4 (right), using the model parameters of an example mouse. ( B ) Comparison of the number of trials to reverse choice between the simulated data and the actual data (n = 10 mice). Left, model one was simulated. Right, model four was simulated. ( C ) Simulated psychometric curves for model 1 (left) and model 4 (right), using the model parameters of an example mouse. The orange and green curves are curve fits for the original data. ( D ) Comparison of the decision boundary between the simulated data and the actual data (n = 10 mice). Left, model one was simulated. Right, model four was simulated. **p<0.01, Wilcoxon signed rank test. See Figure 3—source data 5 for complete statistics.
125: Model simulation for model 1 and model four using the parameters of the model fitted to data in all trials. ( A ) Simulated performance for the reversing stimulus in trials before and after the 
[... 32 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 78000 $TMPDIR/p.txt | tail -c +53001
```

```
). Data in (C−H) were from n = 10 mice. Shading and error bar,± SEM. For more details of the effect of chemogenetic manipulation, see Figure 4—figure supplements 1 – 7 . See Figure 4—source data 1 – 5 for complete statistics.
191: Figure 4—source data 1. Effect of M2 inactivation on behavioral performance and model parameters.
193: Effect of M2 inactivation on behavioral performance and model parameters.
195: ## Effect of M2 inactivation on behavioral performance and model parameters.
197: Figure 4—source data 2. Performance and model parameters for control mice with EGFP expressed in M2.
199: Performance and model parameters for control mice with EGFP expressed in M2.
201: ## Performance and model parameters for control mice with EGFP expressed in M2.
203: Figure 4—source data 3. Parameter recovery analysis for saline and CNO sessions of M2 inactivation.
205: Parameter recovery analysis for saline and CNO sessions of M2 inactivation.
207: ## Parameter recovery analysis for saline and CNO sessions of M2 inactivation.
209: Figure 4—source data 4. Effect of mPFC inactivation on behavioral performance and model parameters.
211: Effect of mPFC inactivation on behavioral performance and model parameters.
213: ## Effect of mPFC inactivation on behavioral performance and model parameters.
215: Figure 4—source data 5. Effect of OFC inactivation on behavioral performance and model parameters.
217: Effect of OFC inactivation on behavioral performance and model parameters.
219: ## Effect of OFC inactivation on behavioral performance and model parameters.
221: Figure 4—figure supplement 1. Effect of M2 inactivation on behavioral performance. ( A and B ) Performance for the reversing stimulus before and after boundary switch for two example mice. The curves are exponential fit of the data after the boundary switch. Blue, saline sessions. Red, CNO sessions. ( C ) Psychometric curves averaged over all mice (n = 10) for low- and high-boundary blocks, respectively. Solid curves, sal
[... 35 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 98000 $TMPDIR/p.txt | tail -c +78001
```

```
etails of the recording and data analysis. See Figure 5—source data 1 for complete statistics.
293: Figure 5—source data 1. Choice preference and previous-stimulus preference for M2 neurons.
295: Choice preference and previous-stimulus preference for M2 neurons.
297: ## Choice preference and previous-stimulus preference for M2 neurons.
299: Figure 5—source data 2. Model parameters and right choice bias for the mice used for electrophysiologcial recordings.
301: Model parameters and right choice bias for the mice used for electrophysiologcial recordings.
303: ## Model parameters and right choice bias for the mice used for electrophysiologcial recordings.
305: Figure 5—source data 3. Choice preference and previous-stimulus preference for M2 neurons recorded from the left and right hemispheres, respectively.
307: Choice preference and previous-stimulus preference for M2 neurons recorded from the left and right hemispheres, respectively.
309: ## Choice preference and previous-stimulus preference for M2 neurons recorded from the left and right hemispheres, respectively.
311: Figure 5—source data 4. Sliding window analysis of the correlation between choice preference and previous-stimulus preference of M2 neurons in correct trials.
313: Sliding window analysis of the correlation between choice preference and previous-stimulus preference of M2 neurons in correct trials.
315: ## Sliding window analysis of the correlation between choice preference and previous-stimulus preference of M2 neurons in correct trials.
317: Figure 5—figure supplement 1. Electrophysiological recordings from M2. ( A ) Verification of M2 recording site. Arrow shows electrolytic lesion made after the final recording session. ( B ) Left, example of spike waveforms. Right, single units were identified using cluster analysis of principle component amplitudes. ( C ) Responses of two example M2 neurons to different SFs. See Figure 5—source data 1 for complete statistics.
319: Electrophysiological recordings
[... 28 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 137000 $TMPDIR/p.txt | tail -c +114500
```

```
f the mouse chose the left (right) side port for a low (high) frequency, it was rewarded by 3–4 μl water. Thus, in this step the mouse learned to discriminate between a low and a high SF. In step 5 (2–15 d), each daily session consisted of two types of blocks. Stimuli in the low-boundary block consisted of gratings at 0.03 and 0.095 cycles/ o , and those in the high-boundary block were at 0.095 and 0.3 cycles/ o . Each block consisted of at least 60 trials. For both types of blocks, a low (high) frequency stimulus indicated that choosing the left (right) port was considered as correct and would be rewarded. After the performance for the reversing stimulus (0.095 cycles/ o ) reached 70% or 80% in the last 10 reversing-stimulus trials, the boundary switched and the mouse was required to reverse its choice for the reversing stimulus. Thus, in this step the mouse learned to switch stimulus-action association for the reversing stimulus at 0.095 cycles/ o . In step 6 (3–7 d for most mice), the task was similar to that in step five except that visual stimuli consisted of 7 SFs (0.03, 0.044, 0.065, 0.095, 0.139, 0.204, and 0.3 cycles/ o ) in both types of blocks. For the low-boundary block, gratings at 0.03 and 0.095 cycles/ o were presented for 90% of trials, gratings at the other frequencies were presented for 10% of trials, and the boundary frequency was between 0.065 and 0.095 cycles/ o . For the high-boundary block, gratings at 0.095 and 0.3 cycles/ o were presented for 90% of trials, and the boundary frequency was between 0.095 and 0.139 cycles/ o . Thus, the stimulus statistics differed between blocks. After step 6, the mouse was used for data collection of behavioral experiment. For behavioral data of mice in Figure 1 − Figure 4 , the visual stimuli were the same as those in step 6.
465: For behavioral experiments in control mice with EGFP expressed in M2 ( Figure 4—figure supplement 2 ), in mice with chemogenetic inactivation of mPFC or OFC ( Figure 4—figure supple
[... 40 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +136900 $TMPDIR/p.txt; grep -n "^checks" -A25 claims/a*.yaml | head -60; grep -n '"\?with_inputs\|^  data:' claims/wang-2020.yaml
```

```
ure was repeated 100 times and an averaged prediction accuracy was computed. Each condition yielded 1500 data points of prediction accuracy. To quantify the dynamics of prediction accuracy, we used the spikes within 0–900 ms after trial initiation (including 200 ms before stimulus presentation, 500 ms of stimulus presentation and 200 ms after the ‘Go’ signal). The SVM classifier was applied to each 50 ms time bin with a 25 ms moving window, and the resampling procedure was repeated for 100 times.
547: To be included in the ROC or SVM analysis, we required that a neuron should have at least 10 trials for each type of choice (sensory history) under each condition and firing rate >0.5 spikes/s in at least one of the conditions.
549: ## Statistical analysis
551: No statistical methods were used to pre-determine sample sizes. Sample sizes are consistent with similar studies in the field. The statistical analysis was performed using MATLAB or GraphPad Prism (GraphPad Software). Wilcoxon two-sided signed rank test, Wilcoxon two-sided rank sum test, two-way ANOVA or two-way repeated measures ANOVA (followed by Sidak’s multiple comparisons test) was used to determine the significance of the effect. Correlation values were computed using Pearson’s correlation. Unless otherwise stated, data were reported as mean ± SEM and p values < 0.05 were considered statistically significant.
553: ## Funding Information
555: This paper was supported by the following grants:
557: http://dx.doi.org/10.13039/501100002367 Chinese Academy of Sciences XDB32010200 to Haishan Yao.
559: http://dx.doi.org/10.13039/501100003399 Shanghai Municipal Science and Technology Commission 2018SHZDZX05 to Haishan Yao.
561: http://dx.doi.org/10.13039/501100001809 National Natural Science Foundation of China 31571079 to Haishan Yao.
563: http://dx.doi.org/10.13039/501100001809 National Natural Science Foundation of China 31771151 to Haishan Yao.
565: ## Acknowledgements
567: We thank Ning-long Xu and Tianming Ya
[... 75 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/e.py <<'E'
import re
f='claims/wang-2020.yaml'; s=open(f).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
r("""which the text is silent. Reading (a), both 0; reading (b), as for DC, values 0.5 - d and 0.5 + d
#   with d set so that SF4 has the correct rate S5 gives (or d = 0 where S5 has DC = 0).
""","""which the text is silent. Reading (a), both 0; reading (b), as for DC, values 0.5 - d and 0.5 + d
#   with d set so that SF4 has the correct rate S5 gives (or d = 0 where S5 has DC = 0). A correct
#   rate for SF4 fixes only Vr - Vl; the midpoint 0.5 is this file's choice, not the paper's.
""")
r("""#   duplicates removed. Spike count""","""#   duplicates removed. A unit's trials are pooled over the sessions it was tracked in, which the
#   tracking implies and the text does not state. Spike count""")
r("""  statement: The change of categorical boundary influenced choices for the non-reversing stimuli as
    well as for the reversing stimulus.
""","""  statement: The change of categorical boundary influenced performance for the non-reversing stimuli
    as well as for the reversing stimulus.
""")
r("""    values per mouse (S2) compares block types. Reproduced when""","""    values per mouse (S2) compares block types. The sentence gives no direction; more right choices
    in low-boundary blocks is what the lower boundary there (Figure 1H) means. Reproduced when""")
r("""in the fits to all trials and in those to the two periods; partially reproduced when more than
    half do.""","""in the fits to all trials and in those to the two periods; partially reproduced when more than
    half do. The 75% and one-half cuts are this file's, not the paper's.""")
r("""    10 mice (legend). Boundaries as in S4,""","""    10 mice (legend). Trials per block with the readings of fig1e-trials-per-block for the last block.
    Boundaries as in S4,""")
# bin-marking thresholds are not results
for about,test in(("each time bin","Pearson correlation"),("marked time bins","two-way ANOVA followed by Sidak's multiple comparisons test")):
    p=re.compile(r"  statistics:\n  - about: %s\n    test: %s\n    p: 0.05\n    p_relation: <\n(    n: 72 neurons\n)?"%(about,re.escape(test)))
    s,n=p.subn("",s); print(about,n)
s=s.rstrip("\n")+"""
checks:
- date: 2026-12-25
  kind: agent
  model: claude-opus-5-6
  ready: true
  changes:
  - Header S7. Reading (b) set the starting values around 0.5 as if this followed from the rule for DC. A correct rate for SF4 fixes only the difference Vr - Vl, so the midpoint is now marked as this file's choice.
  - Header S9. Added that a unit's trials are pooled over its tracked sessions, marked as implied and not stated (Methods, Analysis of neuronal responses, paragraph 2).
  - fig1g-both-stimuli-influenced. The statement said "choices"; the paper says "performance". The criterion now says that the paper's sentence gives no direction and that the one tested follows from Figure 1H.
  - fig3s4to6-parameter-recovery. The 75% and one-half cuts are now marked as this file's, since the paper gives no measure of agreement.
  - fig4s3-m2-no-general-deficit. Trials per block now takes the last-block readings of fig1e-trials-per-block, which the criterion left out.
  - fig5s6ab-correlation-all-bins, fig6c-choice-switching-around-onset, fig6f-history-switching-entry-and-go, fig6gh-history-correct-over-wrong-late. Removed the statistics entries (p < 0.05). The legends give this only as the threshold for marking time bins, which is a method and not a reported result. The criteria keep it.
  - Open. No figure and no source data file was supplied, so results shown only there (Figure 2D, the bins marked in Figure 6C to 6H, the p-values of several supplements) could not be checked.
  - Open. The text does not fix what n counts in the reversal fit (S3), the x scale of the psychometric fit (S4), the scale of the CV likelihood (S6), the starting values of the RL model (S7), the trials behind the bias baseline (S8) or those used for z-scoring (S10). Readings are named for each.
  - Open. The paper gives no test for some findings, and the measures or cuts in these criteria are this file's reading (fig3s3, fig3s4to6, fig4h, fig5s2, fig6ce, fig6fh, fig6gh). Outcomes on them rest on that choice.
  - Open. fig3s1g-model4-wins-all-trials is judged on the count of mice alone, while the paper combines that count with the model comparison, whose result is only in the figure. The comparison is reported beside it.
"""
open(f,'w').write(s)
E
python -I $TMPDIR/e.py && python tools/claims_check.py claims/wang-2020.yaml paper/*.txt; git status --short; git diff --stat; grep -n "—\|rather" claims/wang-2020.yaml
```

Result: not kept, because it reads the paper's text.

**Agent**

`claims/wang-2020.yaml` is ready for an attempt. I checked every claim and the shared methods in the header against the full text, corrected what the paper contradicts, and added the `checks` entry with `ready: true`.

**Checker, after the edits:** `claims/wang-2020.yaml: 61 claims, 61 quotes, 52 statistical values, 0 problems`. There were 56 statistical values before; I removed four.

**Changes**
- **Header S7 (reinforcement learning model start):** the 0.5 midpoint in reading (b) is now marked as this file's choice. A correct rate for the reversing stimulus fixes only the difference between the two values.
- **Header S9 (neurons):** it now says that trials are pooled over a unit's tracked sessions, which the paper implies but does not state.
- **`fig1g-both-stimuli-influenced`:** "choices" is now "performance", the paper's word. The criterion says its direction comes from Figure 1H, because the quoted sentence gives none.
- **`fig3s4to6-parameter-recovery`:** the 75% and one-half cuts are marked as this file's, not the paper's.
- **`fig4s3-m2-no-general-deficit`:** the number of trials per block now uses the last-block readings of `fig1e-trials-per-block`.
- **`fig5s6ab-correlation-all-bins`, `fig6c-choice-switching-around-onset`, `fig6f-history-switching-entry-and-go`, `fig6gh-history-correct-over-wrong-late`:** I removed the recorded p < 0.05. The legends use it only to mark time bins, so it is a threshold, not a result. The criteria still use it.

No main finding lacks a claim, and no claim comes from outside this paper. No claim id changed.

**Still open**
- **Not supplied:** there were no figures or source data files. Results shown only there could not be checked, such as Figure 2D, the marked bins in Figure 6C to 6H, and several supplement p-values.
- **Methods the text leaves open:** these are the trial count in the reversal fit, the x scale of the psychometric fit, the likelihood scale, the reinforcement learning start values, the bias baseline, and the trials used for z-scoring. The file names readings for each.
- **Findings without a test in the paper:** `fig3s3`, `fig3s4to6`, `fig5s2`, `fig6ce` and `fig6fh` rest on measures or cuts chosen in this file. So do parts of `fig4h` and `fig6gh`.
- **`fig3s1g-model4-wins-all-trials`:** it is judged on the count of mice alone, while the paper also weighs a model comparison shown only in the figure. The criterion has that comparison reported beside it.

Nothing was committed or pushed.

## End of run

14 turns, 2 minutes, $1.29 at API prices, result: success.
