# lensj-2024 · recorder · run 51190130481

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "== $f"; cat $f; done; python tools/readme_row.py lensj-2024; ls -la transcripts/lensj-2024 summaries | head -60; wc attempts/lensj-2024-01.yaml claims/lensj-2024.yaml transcripts/lensj-2024/*.md
```

```
<persisted-output>
Output too large (41.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b140bc84-8a2f-43bb-af68-843603c4d845/tool-results/bgp1dlafe.txt

Preview (first 2KB):
== docs/pilot-notes/adams-2017-01.md
# adams-2017, Adams et al. 2017

Three claims reproduced on the dataset and seven not reproduced; the four
claims that also use the neuroQWERTY MIT-CSXPD dataset (PhysioNet nqmitcsxpd,
`with_inputs`) are counted apart, with one reproduced and three not
reproduced, and `group-b-subset`, on that dataset alone (`data: elsewhere`),
is blocked as `metadata_insufficient`. Three outcomes rest on an assumption:
`table3-analysis-subset`, that a PD participant with an empty Impact field
counts as Mild, and `individual-features-unreliable` and
`under-400-words-sufficient`, on the readings and cleaning used where the
criterion fixes only the evaluation scheme. The first verification round
agreed with 14 of the 15 outcomes and gave `group-b-subset` as blocked where
the record had not reproduced; the author took it. The second round agreed
with all 15, and nothing was proposed after it, so there was no third round.
It pins version 1.0.0, the only version. The paper, Adams, "High-accuracy
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/lensj-2024.yaml; grep -n -B12 -A25 '6B00-3N8' targets/dandisets.json
```

```
<persisted-output>
Output too large (68.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b140bc84-8a2f-43bb-af68-843603c4d845/tool-results/btid37im5.txt

Preview (first 2KB):
# Claims for Lensjø, Nystuen, Rogge, Tøndel, Sugden, Shurnayte, Grødem, Malthe-Sørenssen, Hafting,
# Andermann & Fyhn, "Local inhibitory circuits mediate cortical reactivations and memory
# consolidation", Sci. Adv. 11, eadu9800 (2025), registered under its preprint, "Cortical
# Reactivations Modulated by Local Inhibitory Circuits Mediate Memory Consolidation"
# (doi:10.1101/2024.10.28.620563). Its data are in EBRAINS 10.25493/6B00-3N8.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-22,
# protocol as stated in docs/protocol.md (pilot-20).
#
# Text read: paper/10.1101-2024.10.28.620563.txt. Its header calls it a preprint, but its content is
# the version of record in Science Advances (doi:10.1126/sciadv.adu9800, published 30 May 2025): main
# text, Materials and Methods, and the supplement (figs. S1 to S8 with legends). The bioRxiv text was
# not supplied, so differences between the two are unknown. Pages 2, 3, 5, 6 and 7 of the PDF and
# pages 2, 5, 7 and 9 of the supplement were opened to read figures. Statements marked "read from the
# figure" come from there.
#
# Code: the paper's own analysis software is deposited only inside the EBRAINS dataset ("custom
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/lensj-2024-01.yaml
```

```
<persisted-output>
Output too large (165.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b140bc84-8a2f-43bb-af68-843603c4d845/tool-results/bzih5hxbu.txt

Preview (first 2KB):
schema_version: 3
id: lensj-2024-01
datasets:
- archive: ebrains
  id: 6b00-3n8
  version: v1
  doi: 10.25493/6B00-3N8
  relation: primary
paper: doi:10.1101/2024.10.28.620563
date: 2026-12-22
entry: lensj-2024
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 30 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/lensj-2024/author-report.md
```

```
The reproduction attempt for Lensjø et al. is finished: of 53 claims, 26 are reproduced, 11 partially reproduced, 12 not reproduced and 4 blocked. The entry passes its checks, all three notebooks ran from a clean environment, and the handover package is written. Nothing is committed.

The learning deficit in hM4Di mice and the bias towards the rewarded cue in control mice are found. The group differences in reactivations mostly are not. A failure to reproduce here may be a failure of this attempt, not of the paper.

## 1. Outcomes

(a) marks an outcome that rests on a stated assumption, (s) one that changes with the random seed.

| Outcome | Claims |
|---|---|
| Reproduced, behaviour | fig1c-group-difference (a), fig1c-mruby3-learn (a), fig1c-hm4di-no-improvement, fig1d-hit-fa-rates, fig1e-mruby3-no-cno-effect, figs1d-saline-like-naive (a) |
| Reproduced, LFP | fig2c-psd-coherence, fig2d-event-rates-saline-cno, figs1i-spindle-rate-higher (a), fig2e-joint-occurrence (a), figs2-no-epileptiform |
| Reproduced, imaging | figs4b-responsive-fraction-groups, figs4b-responsive-fraction-stable, fig3c-mruby3-plus-bias (a), fig3c-hm4di-no-bias, figs4d-bias-whole-population (a), fig3e-hm4di-no-relation, fig3f-single-cells (a), fig4b-classifier-accuracy (a), figs6b-time-resting, figs6d-reactivations-persist, fig5a-hm4di-flat, hm4di-rate-saline-cno (a), figs8c-cue-cells-participate-more, figs8c-participation-groups (a, s), figs8d-influential-cells |
| Partially reproduced | figs1g-two-labs (a), figs1i-other-event-measures, fig2f-crosscorrelation (a), cell-count, figs4e-bias-before-lick (a), figs5a-shift-each-mouse, fig3e-mruby3-bias-performance (a), fig4b-shuffled, fig4e-activity-ratio (a), fig5a-learning-peak (a, s), figs8a-hm4di-relative-rate (a, s) |
| Not reproduced | fig1e-hm4di-cno-decrease, figs1c-within-session (a), figs6a-random-forest-best, fig4e-reactivation-rate, figs6e-ratio-by-cell-class, fig5a-plus-reactivations, fig5a-minus-reactivations, figs8a-mruby3-relative-ra
[... 53 more lines not kept]
```

**Agent calls Bash**

```bash
D=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b140bc84-8a2f-43bb-af68-843603c4d845/tool-results; sed -n 20,330p $D/bgp1dlafe.txt | head -c 24000
```

```
PD logged at home with the Tappy app, passes them through LDA and an
ensemble of eight scikit-learn classifiers, and reports 100% sensitivity,
specificity and accuracy (AUC 1.00) on 53 participants with mild PD or none
(Group A), 92%, 95% and 94% (AUC 0.97) on 50 neuroQWERTY subjects (Group B),
and better results than clinicians. The claims were written from the version
of record; the paper has no supplement and publishes no code, and its two
display equations were lost in extraction, so how Group A was evaluated, the
form of Eq 2 and the scikit-learn version are among nine details left open.
The two Table 3 cohort claims reproduce, the analysis subset of 53 exactly
under its assumption. No reading of Table 7 comes within tolerance in any of
192 combinations under any seed: the best is 83.0% accuracy (AUC 0.90), and
only in schemes where test participants enter the fitting; with
pre-processing inside the folds accuracy is at most 58.5% (AUC 0.53). The
same biased schemes give median accuracies of 78% to 81% on random features.
The latency, ensemble, LDA, weight, single-feature and 400-word claims fail
under the every-reading rule, and the single-feature comparison cannot tell
features apart, as the ensemble is below the 62.3% of calling everyone
non-PD. Group B gives at most 75.9% accuracy and AUC 0.635 in 256
combinations under the claim seed, and the clinician and combined abstract claims fail. The two
Welch ANOVAs (Figs 7 and 9) reproduce only when P_PD is grouped by predicted
[... 291 more lines not kept]
```

**Agent calls Bash**

```bash
D=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b140bc84-8a2f-43bb-af68-843603c4d845/tool-results; tail -c 16500 $D/bgp1dlafe.txt; ls transcripts/lensj-2024
```

```
ot support, on fig3c,
the sfig5b distances and the summary, which were corrected. The author's run
took about 40 minutes (20:07 to 20:46 UTC); the notebook ran in 63 s at first,
with peak memory 3.9 GB, and 73 s at the end. The general `rdata` reader needed
12 GB and 5 minutes for the workspace, so a streaming reader was written, and a
first read of the count matrix failed on its header, which found the first
critical finding.

`RSEM.isoform.counts.matrix` names 16 samples in its header but holds 15 values
per row: the gill sample and the first 14 optic lobe samples, with Re_8.1_OL-3
missing, and read as the authors' script reads it (read.csv with row.names = 1)
every sample name shifts by one, so the gill sample is labelled as a control
optic lobe and the filter gives 67,088 transcripts in place of the paper's
69,368. In the workspace's prey shrimp table, the only copy of the
Supplementary Figure 3 data, the CO2 10-20 min column is identical to the
control column (8 values; the legend gives 11 CO2 shrimp). `Squid_Prey_Capture.csv`
holds 11 chronic-OA squid where the paper has 22, and on it the pH effect of
Figure 2G is not significant. In `Carbonate_calibration.csv` the formula printed
beside each hemolymph PCO2 gives 10.0 times the value printed, and the formula's
value is the one consistent with the measured TCO2 and pH under the stated
[... 229 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
def w(o):
    if isinstance(o,dict):
        if any(isinstance(v,str) and '6b00-3n8' in v.lower() for v in o.values()): print(json.dumps(o,indent=1)[:3500])
        for v in o.values(): w(v)
    elif isinstance(o,list):
        for v in o: w(v)
w(d)
E
for f in $(ls transcripts/lensj-2024/*-report.md | grep -v author); do echo "=== $f"; head -c 26000 $f; done
```

```
<persisted-output>
Output too large (31.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b140bc84-8a2f-43bb-af68-843603c4d845/tool-results/bp9q3knto.txt

Preview (first 2KB):
=== transcripts/lensj-2024/claims-check-report.md
The claims file is ready for an attempt: `ready: true` is recorded under `checks`. I made eight corrections, and five points stay open.

**Checker:** `claims/lensj-2024.yaml: 53 claims, 52 quotes, 42 statistical values, 0 problems` (same result before and after my edits)

I checked every claim against the text and the figures the file relies on (Figures 1 to 5 except panels it does not use, figs. S1, S4, S6, S8). I also checked what the header says about `bz_FindRipples.m` at the cited commit, and it is correct.

**Changes**
- **Source paragraphs, 11 claims and header [P]:** Several paragraph numbers were one too high against the PDF. This affects the nine claims citing "Learning-induced changes" from paragraph 2 on, plus `fig2f-crosscorrelation` and `figs2-no-epileptiform`.
- **Header [R]:** The training samples are now said to be drawn at random, as the Results state.
- **`fig1e-hm4di-cno-decrease`:** The statement now includes the paper's "by a similar amount". The paper gives no measure of it, so it does not decide the outcome.
- **`fig4b-shuffled`:** The bound is widened from 5% to 5.5%. The mean line in Figure 4B measures about 5.5%, so the paper's own figure would have failed the old bound.
- **`fig4b-classifier-accuracy`:** Added a note that Figure 4B shows about 97.0%, against 98.7% in the text. The expected value and tolerance are unchanged.
- **`fig4c-pupil`:** Baseline recordings are now included, as the legend says. A moving mean is now a named reading of "running mean", with its 600 s window marked as an assumption.
- **`figs8c-cue-cells-participate-more`:** The fig. S8C legend appears to contradict the Results. The criterion now says so and explains why the Results are fol
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import yaml
a=yaml.safe_load(open('attempts/lensj-2024-01.yaml'))
print({k:(type(v).__name__,len(v) if hasattr(v,'__len__') else v) for k,v in a.items()})
for k,v in a.items():
    if k not in('outcomes','findings','inputs'): print(k,':',str(v)[:3000])
E
```

```
{'schema_version': ('int', 3), 'id': ('str', 13), 'datasets': ('list', 1), 'paper': ('str', 29), 'date': ('date', datetime.date(2026, 12, 22)), 'entry': ('str', 10), 'provenance': ('dict', 4), 'inputs': ('list', 1), 'outcomes': ('list', 53), 'verifications': ('list', 2), 'findings': ('list', 27)}
schema_version : 3
id : lensj-2024-01
datasets : [{'archive': 'ebrains', 'id': '6b00-3n8', 'version': 'v1', 'doi': '10.25493/6B00-3N8', 'relation': 'primary'}]
paper : doi:10.1101/2024.10.28.620563
date : 2026-12-22
entry : lensj-2024
provenance : {'kind': 'agent', 'accountable': {'name': 'CatalystNeuro'}, 'agent': {'harness': 'Claude Code', 'model': 'claude-opus-5-6', 'protocol': 'pilot-20'}, 'runner': {'platform': 'GitHub Actions', 'url': 'https://github.com/encorescience/encore-registry/actions/runs/51004888290'}}
verifications : [{'date': '2026-12-22', 'kind': 'agent', 'by': 'Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebooks)', 'reviewed': "The first executed notebooks with the conclusions and the summaries removed, the helper modules and the claims file, with the paper's full text. It had no attempt record. Its report is transcripts/lensj-2024/verifier-1-report.md.", 'results': [{'claim': 'fig1c-group-difference', 'agrees': True, 'outcome': 'reproduced', 'reason': "B12: group p = 0.00001 and interaction p < 0.00001. Mean d' over the last two sessions is 2.23 against 0.06.", 'response': 'No change.'}, {'claim': 'fig1c-mruby3-learn', 'agrees': True, 'outcome': 'reproduced', 'reason': "B14: best-session hit rate is 95.1%, and d' goes from -0.02 to 2.01. Session 10 has only 2 mice, but d' rises to the last session in 7 of 7. Reading (a) stays at 86.6% or below.", 'response': 'No change.'}, {'claim': 'fig1c-hm4di-no-improvement', 'agrees': True, 'outcome': 'reproduced', 'reason': "B16: session p = 0.23 (factor) and 0.12 (number), slope 0.015 per session. Problem 14: KKL415's deposited hit rates disagree with its licks (B7), 
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
D=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b140bc84-8a2f-43bb-af68-843603c4d845/tool-results; head -c 24000 $D/bp9q3knto.txt
```

```
=== transcripts/lensj-2024/claims-check-report.md
The claims file is ready for an attempt: `ready: true` is recorded under `checks`. I made eight corrections, and five points stay open.

**Checker:** `claims/lensj-2024.yaml: 53 claims, 52 quotes, 42 statistical values, 0 problems` (same result before and after my edits)

I checked every claim against the text and the figures the file relies on (Figures 1 to 5 except panels it does not use, figs. S1, S4, S6, S8). I also checked what the header says about `bz_FindRipples.m` at the cited commit, and it is correct.

**Changes**
- **Source paragraphs, 11 claims and header [P]:** Several paragraph numbers were one too high against the PDF. This affects the nine claims citing "Learning-induced changes" from paragraph 2 on, plus `fig2f-crosscorrelation` and `figs2-no-epileptiform`.
- **Header [R]:** The training samples are now said to be drawn at random, as the Results state.
- **`fig1e-hm4di-cno-decrease`:** The statement now includes the paper's "by a similar amount". The paper gives no measure of it, so it does not decide the outcome.
- **`fig4b-shuffled`:** The bound is widened from 5% to 5.5%. The mean line in Figure 4B measures about 5.5%, so the paper's own figure would have failed the old bound.
- **`fig4b-classifier-accuracy`:** Added a note that Figure 4B shows about 97.0%, against 98.7% in the text. The expected value and tolerance are unchanged.
- **`fig4c-pupil`:** Baseline recordings are now included, as the legend says. A moving mean is now a named reading of "running mean", with its 600 s window marked as an assumption.
- **`figs8c-cue-cells-participate-more`:** The fig. S8C legend appears to contradict the Results. The criterion now says so and explains why the Results are followed.

**Open**
- The paper does not explain why Figure 4B and the text disagree on both accuracies. A result near 97.0% would fall just outside the tolerance.
- `figs1c-within-session` rests on this file's own bound for "often" (hal
[... 216 more lines not kept]
```

**Agent calls Bash**

```bash
D=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b140bc84-8a2f-43bb-af68-843603c4d845/tool-results; tail -c +24001 $D/bp9q3knto.txt; echo; grep -n -i '6b00' targets/dandisets.json | cut -c1-3000; cat summaries/README.md; cat summaries/a[dl]*-01.md
```

```
nd half pitch are below 0.05 (I65). |
| fig5a-learning-peak | Absent under three of four other seeds, the first 30 trees and the deposited units, but present in 10 of 16 readings and all six phase assignments (I80). |
| fig5d-fidelity | Three of four other seeds would make it partial. The record says so. |
| fig5f-reactivation-generalization | Meets the partial criterion, but depends on division by F0, two mice, all cells and events as the unit. All are stated. |
| fig3f-single-cells | Meets the criterion, but the share equals chance (0.305 against 0.299, I46). The criterion ignores the "stable in hM4Di" half, which is not found. |
| figs2-no-epileptiform | The test could hardly fail. Even the four sessions reaching 1000 µV are clipped at exactly that value, so only an offset of the median could exceed it (L31). |
| figs1i-spindle-rate-higher | Rests on rule (b), whose events are no more frequent than in matched noise (L8). |
| figs1d-saline-like-naive | p = 0.060 and 0.061. The deposited d' column gives 0.044 over session pairs under the same reading (B33), which is not mentioned. |

**Assumptions**
- Every outcome with `assumed: true` states its assumption, and I find each reasonable.
- figs8b-participation-cue-stage should also carry `assumed: true`. With participation as the authors' notebook measures it, the mRuby3 phase effect has p = 0.146 and the outcome would be partial (I95).
- Division by F0 is supported by one session of one control mouse (C6), and was adopted after round 1.

**Claims file.** I found no misreading of the paper that changes an outcome. Two criteria are weak tests, as noted above: fig3f and figs2.

## 2. Sentences the outputs do not support

**These bear on a conclusion**

[... 88 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import yaml
a=yaml.safe_load(open('attempts/lensj-2024-01.yaml'))
for o in a['outcomes'][:27]:
    print('##',o['claim'],o['outcome'],o.get('reason'),'A' if o.get('assumed') else '','|',o.get('measured'));print(o.get('notes','')[:750])
E
```

```
## fig1c-group-difference reproduced None A | None
With d' as the difference of z scores, mRuby3 mice average 2.23 and hM4Di mice 0.06 over their last two sessions. The group effect and the group by session interaction both have p of 0.00001 or less, with session as a factor or as a number, and the deposited d' column gives the same. The literal ratio z(hit)/z(false alarm) does not support the claim, as it falls in mice that learn.
## fig1c-mruby3-learn reproduced None A | None
The mean hit rate at each mouse's best session is 95.1%, above 90%, and mean d' rises from -0.02 in session 1 to 2.01 in session 10 (2 mice have a tenth session; at the last deposited session it is 2.62, higher than session 1 in 7 of 7 mice). This rests on percent correct being the hit rate. Correct responses over plus and minus trials reach 86.6% at the best session, and with neutral trials 77.3% (4 mice). On session 10 itself, two mice have a mean hit rate of 85.6%. Question for the authors: how is percent correct computed (Results, Offline reduction of PV+ activity prevents learning, paragraph 2)?
## fig1c-hm4di-no-improvement reproduced None  | None
In 12 hM4Di mice the effect of session on d' has p = 0.227 with session as a factor and p = 0.123 as a number, with a slope of 0.015 per session (SE 0.009), against 0.317 in mRuby3 mice. No reading of d' gives p below 0.05. Two mice, KKL404 and KKL415, have the largest slopes (0.093 and 0.188), and KKL415's deposited hit rates disagree with its licks; without KKL415 the slope is 0.003.
## fig1d-hit-fa-rates reproduced None  | None
In mRuby3 mice the mean hit rate rises from 0.526 to 0.808 and the false alarm rate falls from 0.521 to 0.185 between the first two and last two sessions. In hM4Di mice the two rates differ by 0.022 at the end, against 0.623 in mRuby3 mice. The hit rate rises in 6 of 7 mRuby3 mice and the false alarm rate falls in 7 of 7.
## fig1e-hm4di-cno-decrease not_reproduced None  | None
The changes go the other way. Mean d' ch
[... 44 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import yaml
a=yaml.safe_load(open('attempts/lensj-2024-01.yaml'))
for o in a['outcomes'][27:]:
    print('##',o['claim'],o['outcome'],o.get('reason'),'A' if o.get('assumed') else '','|',o.get('measured'));print(o.get('notes','')[:750])
E
```

```
## fig3e-mruby3-bias-performance partially_reproduced None A | 0.707
Over 33 mRuby3 sessions d' rises with the share of cells biased to plus (slope 7.73, p < 0.0001). R2 is 0.707, above the paper's 0.5845 and outside its 10% range (0.526 to 0.643). The other readings of d' and of the strongest response give 0.689 to 0.712, except the literal ratio of z scores, which shows no relation (R2 = 0.05).
## fig3e-hm4di-no-relation reproduced None  | None
In 19 hM4Di sessions d' is not related to the plus share (slope -1.70, R2 = 0.022, p = 0.545). Every source of d' gives p of 0.544 or more.
## fig3f-single-cells reproduced None A | None
The share of matched cells that comes to prefer plus is higher in mRuby3 mice (0.30, three mice) than in hM4Di mice (0.09, two mice), over the 14 of 17 pairs of sessions whose mean images agree better than those of different mice (r above 0.1). The support is weak. With the identity of the matched cells shuffled the shares are the same (0.30 and 0.09), so they follow from the share of plus cells in the late sessions and show nothing about single cells. Cells that respond on both days keep their cue in 0.40 of cases in hM4Di mice (0.34 by chance) and 0.27 in mRuby3 mice (0.29), so stable responses in hM4Di mice are not found. Different mice match two thirds as many cells as the same mouse (checks.ipynb), so many matches must be false.
## fig4b-classifier-accuracy reproduced None A | 98.84
The forest classifies 98.84% of held-out frames correctly on average over 52 sessions (paper 98.7%), and gives a cue class to 0.012% of baseline frames, or 0.005% of all test frames. With the response window labelled as cue too, accuracy is 94.3%, outside the tolerance. Accuracy is lowest in KKL442 (95.6%). The other four seeds, with 30 trees, give 98.35% to 98.39%, and the first 30 trees of the main forest 98.33%, so the small drop comes from the number of trees. Test frames share their trials with training frames. With whole trials held out, accuracy in o
[... 44 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import yaml
a=yaml.safe_load(open('attempts/lensj-2024-01.yaml'))
for f in a['findings']: print('-',yaml.dump(f,allow_unicode=True,width=1000)[:1300])
E
```

```
- kind: metadata_error
notebook: lfp.ipynb
output: finding-lfp-run-duplicated
severity: critical
statement: Runs 09 and 10 of every LFP session hold the same recording. In all 39 sessions the two files have the same size and equal samples over the whole of the chosen CA1 channel and in five 20 s stretches of all eight channels. The Methods describe two recordings per session, so one of them is not deposited, and an analysis of both files counts each recording twice.

- kind: metadata_error
notebook: behavior.ipynb
output: finding-dprime-inconsistent
severity: minor
statement: In the behaviour spreadsheet the d' column of KKL421 is one row out of step with its hit and false alarm rates in all ten sessions. Each row holds the d' of the rates in the next row, and the last holds a value with no matching rates. The rates agree with the licks in the imaging files (the notebook's data check), and d' can be computed again from them. Rows 3 and 8 of IS25 and row 1 of IS26 also hold a d' that their rates do not give (for example 1.133 against 0.118).

- kind: metadata_error
notebook: behavior.ipynb
output: finding-kkl415-hit-rate
severity: critical
statement: The hit rates of KKL415 in the behaviour spreadsheet disagree with the lick signal in its imaging files, while its false alarm rates agree. Counted from licks, the hit rate on days 1, 4, 5, 6, 8 and 9 is 0.41, 0.50, 0.39, 0.15, 0.25 and 0.25, and the spreadsheet has 0.24, 0.09, 0.26, 0.54, 0.55 and 0.47. Day 6 has one deposited training run, and days 1, 4 and 9 have two. Its d' column is close to the d' from licks.

- kind: metadata_error
notebook: imaging.ipynb
[... 103 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import yaml
a=yaml.safe_load(open('attempts/lensj-2024-01.yaml'))
O={o['claim']:o['outcome'] for o in a['outcomes']}
import collections
print(collections.Counter(O.values()), sum(1 for o in a['outcomes'] if o.get('assumed')))
for v in a['verifications']:
    print('=====',v['reviewed'],{k:x for k,x in v.items() if k not in('results','reviewed')})
    for r in v['results']:
        if not r['agrees'] or r['outcome']!=O[r['claim']]: print(r,'NOW',O[r['claim']])
E
sed -n 1,75p claims/lensj-2024.yaml; grep -n 'id:\|statement:' claims/lensj-2024.yaml | head -5
```

```
Counter({'reproduced': 27, 'not_reproduced': 11, 'partially_reproduced': 11, 'blocked': 4}) 27
===== The first executed notebooks with the conclusions and the summaries removed, the helper modules and the claims file, with the paper's full text. It had no attempt record. Its report is transcripts/lensj-2024/verifier-1-report.md. {'date': '2026-12-22', 'kind': 'agent', 'by': 'Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebooks)'}
{'claim': 'figs8a-hm4di-relative-rate', 'agrees': True, 'outcome': 'partially_reproduced', 'reason': 'I65, by session: minus differs over all sessions (p = 0.031), but not within saline (0.089) or CNO (0.112). Nothing differs by mouse.', 'response': "The outcome changes from partially_reproduced to reproduced. With the traces divided by F0 and the resting frames redone (0.25 cm per pulse in place of 0.06) the comparison of minus with neutral over all sessions has p = 0.118 under the claim's own seed (0.031 before), and the criterion then holds in all three sets. The other four seeds and the first 30 trees of the main forest still give the partial outcome, so it is marked as sensitive to the seed and the conclusion calls it weak."} NOW reproduced
{'claim': 'fig5f-reactivation-generalization', 'agrees': True, 'outcome': 'not_reproduced', 'reason': "I81: 0.566, 0.573 and 0.502, so CNO is lowest, the reverse of the claim. Problem 5: Similarity measures (I77 to I81) are not on the paper's scale. Fig. 5E's axis ends at 0.20, against 0.32 to 0.40 here. Fig. 5F's ends at 0.15, against 0.50 to 0.57. Fig. 5D's ends at 0.20, against 0.34 to 0.47. The computed quantity probably differs from the authors', so these three failures are weaker evidence against the paper than they look. The notebook does not say so. Event-level p values also treat events within a session as independent. No session-level comparison is significant.", 'response': "The outcome changes from not_reproduced to partially_reproduced. The
[... 82 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/lensj-2024/author-revise-*-report.md; echo; grep -c . targets/dandisets.json; grep -il '6B00-3N8' targets/*; python - <<'E'
import json
for p in ('targets/dandisets.json','targets/ebrains.json'):
    d=json.load(open(p))
    def w(o):
        if isinstance(o,dict):
            if '6b00-3n8' in json.dumps({k:v for k,v in o.items() if isinstance(v,str)}).lower() or 'catalystneuro' in o and '6b00' in json.dumps(o).lower():
                print(p,{k:(v if len(str(v))<400 else str(v)[:400]) for k,v in o.items()})
            for v in o.values(): w(v)
        elif isinstance(o,list):
            for v in o: w(v)
    w(d)
E
git status --short; cat docs/pilot-notes/knierim-2000-02.md | head -5; grep -il 'ebrains' docs/pilot-notes/*.md | head; grep -n 'runtime\|minutes\|memory' entries/lensj-2024/entry.yaml entries/lensj-2024/README.md
```

```
Round 1 of the revision is done. All 15 problems and 9 requests in the verifier's report are answered, and all four notebooks ran cleanly from a fresh environment. `entry.py check` gives 0 errors, and the outcomes agree across the notebooks, README and attempt record. Nothing is committed.

The verifier agreed with all 53 round-1 outcomes. The totals are now 27 reproduced, 11 partially reproduced, 11 not reproduced and 4 blocked.

## Outcomes that changed
Both changes follow from dividing the deposited deconvolved traces by each cell's F0, as the Methods imply. Both are marked as seed-sensitive and as resting on an assumption.

- **`fig5f-reactivation-generalization`, not reproduced to partially reproduced:** for single events the order is now the paper's, with CNO above mRuby3 (p = 6e-9). This depends on mice ING127 and KKL109, on using all cells, and on treating events as the unit.
- **`figs8a-hm4di-relative-rate`, partially reproduced to reproduced:** this is weak. It holds under the claim's own seed (p = 0.118), but the other four seeds all still give the partial outcome.

`fig4e-reactivation-rate` stays not reproduced, but only just: p is 0.057, and two seeds and several readings fall below 0.05.

## Added or corrected
- **Checks notebook:** `checks.ipynb` is new. It covers the authors' code and printed values, trials held out whole (95.2% accuracy against 99.0%), and cell matching between different mice.
- **LFP:** the event rules are now compared with the paper's axes and with noise. Spindles found by the main rule are no more frequent than in noise. Most channels are clipped, so the seizure check is little evidence.
- **Single cells (`fig3f`):** the shares are no higher than chance. The outcome still follows the criterion.
- **Resting periods:** the running-speed calibration was redone, and its source citation, which named the wrong notebook, is corrected.
- **Behaviour:** `figs1c` and `figs1h` now include all four hM4Di imaging mice.
- **Findings:** five ne
[... 69 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import yaml
a=yaml.safe_load(open('attempts/lensj-2024-01.yaml'))
want={'fig4e-activity-ratio','fig5a-learning-peak','fig5e-stimulus-similarity','fig5f-reactivation-generalization','fig5d-fidelity','fig4e-reactivation-rate'}
for o in a['outcomes']:
    if o['claim'] in want: print('##',o['claim'],o.get('notes'),'\n')
c=yaml.safe_load(open('claims/lensj-2024.yaml'))
def w(x):
    if isinstance(x,dict):
        if 'statement' in x and 'id' in x: print(x['id'],'|',x['statement'],'|',str(x.get('source'))[:120])
        else:
            for v in x.values(): w(v)
    elif isinstance(x,list):
        for v in x: w(v)
w(c)
E
```

```
## fig4e-activity-ratio Per cell and session the ratio is lower in mRuby3 than in hM4Di mice (p = 8e-10), but its mean is above zero in both (0.86 and 1.14) and its median below zero in both (-0.19 and -0.08). The sign of the mean says little, because cells with a baseline near zero give very large ratios and those at or below zero are left out. With the settings of the authors' notebook (negative baselines kept, 5 s removed around running) the claim is met in full, with means of -0.20 in mRuby3 and 0.42 in hM4Di mice for run 9 alone, as in that notebook, and -0.10 and 0.44 for runs 9 and 10, as the criterion asks (p < 1e-40). The outcome follows the 10 s of the Methods, with which no variant gives both signs. Even with the authors' settings the rise in hM4Di mice rests on few cells, as the mean without the lowest and highest 1% is 0.02 and the median is negative (-0.14 and -0.13). Measures without the division show no group difference. The share of cells less active at rest than at baseline is 0.52 in both groups (p = 0.788 over sessions), and the mean change of dF/F0 is -0.024 and -0.009 (p = 0.618). The ratio per session does not differ either (-0.12 and -0.07, p = 0.788; 0.88 with the authors' settings). So the group difference appears only with cells as the unit. Question for the authors: what is the sample unit, how are cells with a baseline near zero treated (Figure 4E legend), and how many seconds are removed on each side of running? 

## fig4e-reactivation-rate Mean rates are higher in mRuby3 mice (0.0223 against 0.0160 per s of rest and cue), but not at p < 0.05 (p = 0.057 per cue and session, 0.142 per session). This outcome is close to its limit and depends on choices the paper leaves open. Per cue and session, p is 0.019, 0.065, 0.034 and 0.064 under the other seeds, so two of them would reproduce the claim. It is 0.015 with 5 s removed around running, 0.045 with half the distance per wheel pulse, 0.032 and 0.035 with the SD taken over rest, 0.003 to 0.
[... 62 more lines not kept]
```

**Agent calls Bash**

```bash
cat > docs/pilot-notes/lensj-2024-01.md <<'E'
# lensj-2024, Lensjø et al. 2024

Twenty-seven claims reproduced on the dataset, 11 partially, 11 not reproduced
and four blocked, all four for missing data. 27 outcomes rest on an assumption,
among them that d' is the difference of z scores and not the ratio the Methods
name, and which control mice have days 7 and 8 as their learning phase. The
first verification round agreed with all 53 outcomes of the first version. In
reply to its problems the deconvolved traces were divided by F0 and the resting
frames redone, which moved `fig5f-reactivation-generalization` from not
reproduced to partially reproduced and `figs8a-hm4di-relative-rate` from
partially reproduced to reproduced. The second round agreed with 52 and gave
`figs8a-hm4di-relative-rate` as partially reproduced, as 12 of the 16 readings
and all four other seeds do; the author kept reproduced, the outcome of the main
reading under the claim's own seed, with the disagreement recorded, and there was
no third round. It pins version v1. The paper, Lensjø et al., "Cortical
Reactivations Modulated by Local Inhibitory Circuits Mediate Memory
Consolidation" (doi:10.1101/2024.10.28.620563), inhibits PV+ cells of lateral
visual cortex (visPOR) with hM4Di and CNO after training on alternating days, and
reports that these mice do not learn a visual task that mRuby3 controls learn,
that they develop no bias to the rewarded (plus) cue, and that their cortical
reactivations are fewer and less specific. The claims were written from the
version of record in Science Advances (11, eadu9800, 2025) and its supplement.
The learning claims reproduce: d' over the last two sessions averages 2.23 in
mRuby3 and 0.06 in hM4Di mice. The drop in performance after CNO does not, as
d' changes by -0.042 to the session after saline and by +0.080 to the session
after CNO (p = 0.082). The plus-cue bias of mRuby3 mice and its absence in hM4Di
mice reproduce, and its relation to performance is partial, with R2 0.707 against
0.5845. The classifier separates held-out frames with 98.84% accuracy against
98.7%, but quadratic discriminant analysis reaches 99.39%, and with whole trials
held out the forest's accuracy in one session per mouse is 95.2%. The reactivation
rate is higher in mRuby3 mice (0.0223 against 0.0160 per s) at p = 0.057, so
`fig4e-reactivation-rate` is not reproduced, though two of the four other seeds
and several readings fall below 0.05. Neither the plus nor the minus rate of
Figure 5A differs between groups (p = 0.476 and 0.623), and only KKL415 has all
three phases among the hM4Di mice. The orders of Figures 5D and 5E are not found
and that of Figure 5F only in part, and the values for 5D and 5F lie above the
paper's axes, so the paper's measures probably differ. Some reproduced outcomes
are weak: the spindles behind `figs1i-spindle-rate-higher` are no more frequent in
hM4Di recordings than in matched noise, the shares of `fig3f-single-cells` equal
those with cell identities shuffled, and clipping leaves the seizure check little
force. The unilateral mice, training beyond day 10, body weight and pupil claims
are blocked. Round 2 also found that the settings of the authors' notebook meet
`fig4e-activity-ratio` in full, which the record had not reported; the outcome
stays partial, as it follows the 10 s around running that the Methods give. The
three notebooks first took 3.7, 7.3 and 59.2 min, and a fourth, `checks.ipynb`,
was added in the first revision. The imaging notebook took 62 min in both
revisions, over the 60-minute limit, and was run with a longer one, while
`entry.yaml` still says 55. After the final clean run a second run was started by
mistake and cut off, which deleted the stamp that lets a later run reuse the
results; the executed copies are complete.

Runs 09 and 10 of every LFP session hold the same recording, in all 39 sessions,
where the Methods describe two recordings per session, so one of them is not
deposited and an analysis of both counts each recording twice (critical). The hit
rates of KKL415 in the behaviour spreadsheet disagree with the lick signal in its
imaging files, for example 0.09 against 0.50 on day 4 and 0.54 against 0.15 on day
6, while its false alarm rates agree (critical). The deposited deconvolved traces
are in units of the neuropil-corrected fluorescence, not of dF/F0 as the Methods
imply, and nothing in the files says so, which changes measures that pool cells
(major); they are zero throughout in 11 of 52 imaging sessions, and can be computed
again from the deposited fluorescence (major). Of 214 LFP channels with signal, 154
stay at their highest or lowest value for more than 10 ms at a time, unmarked, and
up to 84% of the samples of a channel lie at a limit (major). The 52 imaging
sessions hold 31,882 cells where the paper has 42,977, or about 73 sessions, and no
file holds the pupil signal (major). The behaviour spreadsheet lacks ING127, the
mice with a unilateral injection, the sessions after day 10 and the body weights
(major). Three rest recordings carry a trial table of 162 cue trials though their
cue and lick signals hold no pulse (major), and the running signal has no distance
per pulse, so the speed limit of the Methods needs an assumption (major). The d'
column of KKL421 is one row out of step with its rates, a finding rated critical and
lowered to minor in round 2. The imaging plane of KKL109 names RiboL1-jGCaMP8s where
its subject description and the data descriptor name GCaMP6f, 98 of the 312 LFP
channels carry no signal and are not marked as bad, 18 hM4Di and 21 mRuby3 LFP
sessions are deposited where the paper has 20 and 19, and the recording of KKL196
day 2 lasts 1.6 minutes (all minor). In the paper, the Methods say that no LFP event
exceeded 200 uV, but all 39 recordings have such excursions, and the text and the
legend of fig. S8D disagree on a group effect. The package the deposited notebooks
import was not publicly available. Questions are put to the paper's authors on how
d' and percent correct are computed, the event rules and channels for ripples and
spindles, the learning phase of each mouse, how reactivations are detected and
their rates normalized, the unit and terms of the statistical tests, the seconds
removed around running, the measures of Figures 5D and 5F, and whether KKL109 and
ING127 were in the analysed sample. The author asked a reader no questions.

The author's points on the protocol: seeds are set per claim, but one classifier
serves many claims, and the classifier claim's seeds were used for all of them;
running every reading under five seeds is very large here, so the other seeds used
smaller forests and one second reading ran for the main seed only; it does not say
where the table of all claims goes when there are several notebooks; one claim
spans two notebooks, and its outcome was put in `lfp.ipynb` with the imaging part
shown in `imaging.ipynb`; `figs1h-licks-and-weight` joins a testable half with a
missing one, and was blocked with the lick rates given in its notes; it does not
say whether the paper's figures may be used to choose between readings, as was done
for spindles; any edit to the entry forces a full rerun, so results first seen in
the final run can only go in the attempt record; and the EBRAINS search page timed
out, so v1 was pinned as the only version in the registry's metadata.
E
cat > summaries/lensj-2024-01.md <<'E'
The paper's main learning result held up in this data: mice whose parvalbumin interneurons in lateral visual cortex were inhibited after training did not learn the task, while controls learned it and developed a bias to the rewarded cue. The drop in performance the day after inhibition did not reproduce, as the changes were small and in the opposite direction. The higher reactivation rate in controls narrowly missed significance (p = 0.057), depending on analysis choices the paper leaves open. Less specific reactivations after inhibition were found only in part, probably because the paper's measures differ from those used here. The smaller pupil at reactivations could not be tested, as pupil data are not deposited.
E
wc -w summaries/lensj-2024-01.md; awk 'length>85' docs/pilot-notes/lensj-2024-01.md; grep -n '—\|rather\|\*\*' docs/pilot-notes/lensj-2024-01.md summaries/lensj-2024-01.md; wc -w docs/pilot-notes/a[dil]*-01.md docs/pilot-notes/lensj*; git status --short docs summaries; grep -n '14 min\|62\b.*min\|imaging.ipynb. took' transcripts/lensj-2024/*report.md | cut -c1-200
```

```
115 summaries/lensj-2024-01.md
 1134 docs/pilot-notes/adams-2017-01.md
 1230 docs/pilot-notes/aimon-2019-01.md
 1255 docs/pilot-notes/alasfour-2024-01.md
 1196 docs/pilot-notes/allen-2026-01.md
 1459 docs/pilot-notes/alonso-2020-01.md
  984 docs/pilot-notes/alvarez-estevez-2022-01.md
 1251 docs/pilot-notes/lensj-2024-01.md
 8509 total
?? docs/pilot-notes/lensj-2024-01.md
?? summaries/lensj-2024-01.md
transcripts/lensj-2024/author-revise-1-report.md:25:- **Run time:** `imaging.ipynb` took 62 minutes, over the protocol's 60, so I ran with the 120-minute limit CI uses. `entry.yaml` and the README sti
transcripts/lensj-2024/author-revise-2-report.md:19:- **Run time:** `imaging.ipynb` took 62 minutes, over the protocol's 60, so I ran with a 100-minute limit. The default 60-minute limit would fail it
```

**Agent**

Both files are written and nothing else was changed, committed or pushed. This dataset has no entry in `targets/dandisets.json`. I read its entry in `targets/ebrains.json` instead, where the `catalystneuro` field is empty, so the notes carry no conversion sentence.

`docs/pilot-notes/lensj-2024-01.md`:

# lensj-2024, Lensjø et al. 2024

Twenty-seven claims reproduced on the dataset, 11 partially, 11 not reproduced and four blocked, all four for missing data. 27 outcomes rest on an assumption, among them that d' is the difference of z scores and not the ratio the Methods name, and which control mice have days 7 and 8 as their learning phase. The first verification round agreed with all 53 outcomes of the first version. In reply to its problems the deconvolved traces were divided by F0 and the resting frames redone, which moved `fig5f-reactivation-generalization` from not reproduced to partially reproduced and `figs8a-hm4di-relative-rate` from partially reproduced to reproduced. The second round agreed with 52 and gave `figs8a-hm4di-relative-rate` as partially reproduced, as 12 of the 16 readings and all four other seeds do; the author kept reproduced, the outcome of the main reading under the claim's own seed, with the disagreement recorded, and there was no third round. It pins version v1. The paper, Lensjø et al., "Cortical Reactivations Modulated by Local Inhibitory Circuits Mediate Memory Consolidation" (doi:10.1101/2024.10.28.620563), inhibits PV+ cells of lateral visual cortex (visPOR) with hM4Di and CNO after training on alternating days, and reports that these mice do not learn a visual task that mRuby3 controls learn, that they develop no bias to the rewarded (plus) cue, and that their cortical reactivations are fewer and less specific. The claims were written from the version of record in Science Advances (11, eadu9800, 2025) and its supplement. The learning claims reproduce: d' over the last two sessions averages 2.23 in mRuby3 and 0.06 in hM4Di mice. The drop in performance after CNO does not, as d' changes by -0.042 to the session after saline and by +0.080 to the session after CNO (p = 0.082). The plus-cue bias of mRuby3 mice and its absence in hM4Di mice reproduce, and its relation to performance is partial, with R2 0.707 against 0.5845. The classifier separates held-out frames with 98.84% accuracy against 98.7%, but quadratic discriminant analysis reaches 99.39%, and with whole trials held out the forest's accuracy in one session per mouse is 95.2%. The reactivation rate is higher in mRuby3 mice (0.0223 against 0.0160 per s) at p = 0.057, so `fig4e-reactivation-rate` is not reproduced, though two of the four other seeds and several readings fall below 0.05. Neither the plus nor the minus rate of Figure 5A differs between groups (p = 0.476 and 0.623), and only KKL415 has all three phases among the hM4Di mice. The orders of Figures 5D and 5E are not found and that of Figure 5F only in part, and the values for 5D and 5F lie above the paper's axes, so the paper's measures probably differ. Some reproduced outcomes are weak: the spindles behind `figs1i-spindle-rate-higher` are no more frequent in hM4Di recordings than in matched noise, the shares of `fig3f-single-cells` equal those with cell identities shuffled, and clipping leaves the seizure check little force. The unilateral mice, training beyond day 10, body weight and pupil claims are blocked. Round 2 also found that the settings of the authors' notebook meet `fig4e-activity-ratio` in full, which the record had not reported; the outcome stays partial, as it follows the 10 s around running that the Methods give. The three notebooks first took 3.7, 7.3 and 59.2 min, and a fourth, `checks.ipynb`, was added in the first revision. The imaging notebook took 62 min in both revisions, over the 60-minute limit, and was run with a longer one, while `entry.yaml` still says 55. After the final clean run a second run was started by mistake and cut off, which deleted the stamp that lets a later run reuse the results; the executed copies are complete.

Runs 09 and 10 of every LFP session hold the same recording, in all 39 sessions, where the Methods describe two recordings per session, so one of them is not deposited and an analysis of both counts each recording twice (critical). The hit rates of KKL415 in the behaviour spreadsheet disagree with the lick signal in its imaging files, for example 0.09 against 0.50 on day 4 and 0.54 against 0.15 on day 6, while its false alarm rates agree (critical). The deposited deconvolved traces are in units of the neuropil-corrected fluorescence, not of dF/F0 as the Methods imply, and nothing in the files says so, which changes measures that pool cells (major); they are zero throughout in 11 of 52 imaging sessions, and can be computed again from the deposited fluorescence (major). Of 214 LFP channels with signal, 154 stay at their highest or lowest value for more than 10 ms at a time, unmarked, and up to 84% of the samples of a channel lie at a limit (major). The 52 imaging sessions hold 31,882 cells where the paper has 42,977, or about 73 sessions, and no file holds the pupil signal (major). The behaviour spreadsheet lacks ING127, the mice with a unilateral injection, the sessions after day 10 and the body weights (major). Three rest recordings carry a trial table of 162 cue trials though their cue and lick signals hold no pulse (major), and the running signal has no distance per pulse, so the speed limit of the Methods needs an assumption (major). The d' column of KKL421 is one row out of step with its rates, a finding rated critical and lowered to minor in round 2. The imaging plane of KKL109 names RiboL1-jGCaMP8s where its subject description and the data descriptor name GCaMP6f, 98 of the 312 LFP channels carry no signal and are not marked as bad, 18 hM4Di and 21 mRuby3 LFP sessions are deposited where the paper has 20 and 19, and the recording of KKL196 day 2 lasts 1.6 minutes (all minor). In the paper, the Methods say that no LFP event exceeded 200 uV, but all 39 recordings have such excursions, and the text and the legend of fig. S8D disagree on a group effect. The package the deposited notebooks import was not publicly available. Questions are put to the paper's authors on how d' and percent correct are computed, the event rules and channels for ripples and spindles, the learning phase of each mouse, how reactivations are detected and their rates normalized, the unit and terms of the statistical tests, the seconds removed around running, the measures of Figures 5D and 5F, and whether KKL109 and ING127 were in the analysed sample. The author asked a reader no questions.

The author's points on the protocol: seeds are set per claim, but one classifier serves many claims, and the classifier claim's seeds were used for all of them; running every reading under five seeds is very large here, so the other seeds used smaller forests and one second reading ran for the main seed only; it does not say where the table of all claims goes when there are several notebooks; one claim spans two notebooks, and its outcome was put in `lfp.ipynb` with the imaging part shown in `imaging.ipynb`; `figs1h-licks-and-weight` joins a testable half with a missing one, and was blocked with the lick rates given in its notes; it does not say whether the paper's figures may be used to choose between readings, as was done for spindles; any edit to the entry forces a full rerun, so results first seen in the final run can only go in the attempt record; and the EBRAINS search page timed out, so v1 was pinned as the only version in the registry's metadata.

`summaries/lensj-2024-01.md`:

The paper's main learning result held up in this data: mice whose parvalbumin interneurons in lateral visual cortex were inhibited after training did not learn the task, while controls learned it and developed a bias to the rewarded cue. The drop in performance the day after inhibition did not reproduce, as the changes were small and in the opposite direction. The higher reactivation rate in controls narrowly missed significance (p = 0.057), depending on analysis choices the paper leaves open. Less specific reactivations after inhibition were found only in part, probably because the paper's measures differ from those used here. The smaller pupil at reactivations could not be tested, as pupil data are not deposited.

## End of run

18 turns, 1 minutes, $0.98 at API prices, result: success.
