# ibl-2021 · author-revise-1 · run 48931645832

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; ls entries/ibl-2021 transcripts/ibl-2021 questions 2>/dev/null; cat transcripts/ibl-2021/verifier-1-report.md
```

```
Sat Dec 12 04:45:20 UTC 2026
LICENSE
LICENSE-data
README.md
attempts
bunfig.toml
claims
docs
entries
executed
n-desk.png
n-phone.png
n-phone2.png
node_modules
ov-papers-rows.png
package-lock.json
package.json
paper
papers
pnpm-lock.yaml
[... 326 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "" docs/protocol.md | sed -n '1,40p'; grep -n "^#" docs/protocol.md
```

```
1:# Protocol for an attempt
2:
3:Version: `pilot-20`. Record this version in the attempt's provenance.
4:
5:This is what agents, or people, do to attempt a target and deposit the
6:result. A target is a dataset in a public archive and a paper it names. How
7:each archive's datasets are named, versioned and read is in
8:[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
9:([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.
10:
11:An attempt has three roles, each a separate run with a separate context:
12:
13:- The **reader** reads the paper and writes the claims file: every finding,
14:  and how each is to be tested, taken from the paper. A second reader checks
15:  it against the paper. Readers never see the dataset's data.
16:- The **author** tests the claims on the dataset. It reads the paper to
17:  understand the claims, but the claims file binds it: it cannot change a
18:  claim's statement, expected values or criterion. A method detail the file
19:  lacks it takes from the paper, citing the passage, and it asks a reader
20:  only when it believes the file misreads the paper.
[... 41 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 199,830p docs/protocol.md
```

```
<persisted-output>
Output too large (36.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/fead0c0b-8581-4ea6-a239-a9c0c2525c2f/tool-results/bu6jeeh3d.txt

Preview (first 2KB):
## Author

The workflow puts the paper under `paper/`, as for the reader. Read it to
understand the claims, their data and their figures. The claims file still
decides what is tested: do not change a claim's statement, expected values or
criterion. A method detail the claims file lacks is taken from the paper
(step 6).

**Time.** An author run is stopped five hours after it starts, and whatever
is not recorded by then is lost. The prompt says when the run started and the
time by which to finish. Check the clock (`date -u`) between steps. When that
time comes, stop analysing and finish: record each claim not yet tested as
blocked, `too_large` where the computation is what stopped it, saying how far
it got, then write the attempt record and run the entry's checks. A record
with some claims blocked for time is worth more than a run that is cut off.

[... 21 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/fead0c0b-8581-4ea6-a239-a9c0c2525c2f/tool-results/bu6jeeh3d.txt"
}
```

```
1	## Author
2	
3	The workflow puts the paper under `paper/`, as for the reader. Read it to
4	understand the claims, their data and their figures. The claims file still
5	decides what is tested: do not change a claim's statement, expected values or
6	criterion. A method detail the claims file lacks is taken from the paper
7	(step 6).
8	
9	**Time.** An author run is stopped five hours after it starts, and whatever
10	is not recorded by then is lost. The prompt says when the run started and the
11	time by which to finish. Check the clock (`date -u`) between steps. When that
12	time comes, stop analysing and finish: record each claim not yet tested as
13	blocked, `too_large` where the computation is what stopped it, saying how far
14	it got, then write the attempt record and run the entry's checks. A record
15	with some claims blocked for time is worth more than a run that is cut off.
16	
17	### 1. Establish what can be tested
18	
19	Do this before any analysis.
20	
[... 602 more lines not kept]
```

**Agent calls Bash**

```bash
ls attempts | grep ibl; wc -l attempts/ibl-2021-02.yaml entries/ibl-2021/*; cat entries/ibl-2021/entry.yaml; ls executed/ibl-2021; cat transcripts/ibl-2021/author-report.md
```

```
ibl-2021-02.yaml
ibl-2025-01.yaml
weible-2022-01.yaml
yang-2026-flexible-01.yaml
   620 attempts/ibl-2021-02.yaml
    83 entries/ibl-2021/README.md
    23 entries/ibl-2021/entry.yaml
  2579 entries/ibl-2021/ibl_2021.ipynb
   459 entries/ibl-2021/ibl_behavior.py
     9 entries/ibl-2021/requirements.in
  1162 entries/ibl-2021/requirements.lock.txt
  4935 total
schema_version: 1
name: ibl-2021
type: reproduction
title: Standardized and reproducible measurement of decision-making in mice (The International Brain Laboratory 2021)
description: Tests the findings of The International Brain Laboratory (2021) on dandiset 000045, which
  holds the behavioural sessions of 178 mice from seven laboratories, from 2019-06-11 to 2020-03-23.
  It recomputes basic and full task proficiency from the trials, then tests training times, the
  psychometric parameters at proficiency and their similarity across laboratories, the laboratory
[... 80 more lines not kept]
```

**Agent calls Bash**

```bash
echo $TMPDIR; ls -la $TMPDIR; cat attempts/ibl-2021-02.yaml | head -150
```

```
/tmp/claude-1001
total 16
drwx------  3 runner runner  4096 Dec 12 04:45 -home-runner-work--temp
drwx------  3 runner runner  4096 Dec 12 04:45 -home-runner-work-encore-registry-encore-registry
drwx------  5 runner runner  4096 Dec 12 04:45 .
drwxrwxrwt 15 nobody nogroup 4096 Dec 12 04:45 ..
drwxr-xr-x  2 runner runner    40 Dec 12 04:45 bash-edit-diff
schema_version: 3
id: ibl-2021-02
datasets:
- archive: dandi
  id: '000045'
  version: 0.211209.1413
  doi: 10.48324/dandi.000045/0.211209.1413
  relation: primary
paper: doi:10.7554/elife.63711
date: '2026-12-12'
entry: ibl-2021
provenance:
  kind: agent
[... 137 more lines not kept]
```

**Agent calls Bash**

```bash
cd attempts; python -c "
import yaml;d=yaml.safe_load(open('ibl-2021-02.yaml'))
for o in d['outcomes']: print(o['claim'],o['outcome'],o.get('blocked_by',''),o.get('assumed',''),o.get('seed_sensitive',''))
print(d.keys())
for i,f in enumerate(d['findings'],1): print(i,f.get('kind'),f.get('severity'),f.get('output'),f['statement'][:100] if 'statement' in f else f)
"; sed -n 150,620p ibl-2021-02.yaml | grep -n "verifications"
```

```
cohort-counts not_reproduced   
fig2g-days-to-proficiency partially_reproduced   
fig2g-days-differ-across-labs partially_reproduced   
fig2s1-trials-to-proficiency partially_reproduced   
fig2h-proportion-learned-40-days reproduced   
fig2bc-threshold-bias-iqr partially_reproduced   
fig2-abs-bias-threshold-during-training reproduced   
fig2s2-variability-decreases reproduced   
early-sessions-predict-slow-learners not_reproduced   
fig3c-easy-errors-basic partially_reproduced   
fig3de-threshold-bias-basic reproduced  True 
fig3cde-no-lab-difference-medians reproduced   
fig3cde-no-lab-difference-variances reproduced   
fig3s2a-trial-duration partially_reproduced   
fig3s2b-trials-per-session partially_reproduced   
fig3f-classifier-chance-basic reproduced   
fig3f-positive-control reproduced   
fig3s3-other-classifiers blocked too_large  
lab-link reproduced   
fig3s1a-choice-consistency-basic reproduced   
[... 28 more lines not kept]
```

**Agent calls Bash**

```bash
cd attempts; grep -l "^verifications" *.yaml | head -3; f=$(grep -l "^verifications" *.yaml | head -1); awk '/^verifications/,0' $f | head -60; ls ../schemas
```

```
adams-2017-01.yaml
alasfour-2024-01.yaml
allen-2026-01.yaml
verifications:
- date: '2026-12-03'
  kind: agent
  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
  reviewed: Round 1. The first executed notebook with the conclusion cells and the summary removed, the
    helper module tappy.py and the claims file, with the paper's full text. The verifier re-ran parts of
    the analysis (evaluate and welch_anova on pure-noise features, a hand-written Welch ANOVA, synthetic
    separable data) and checked the nqmitcsxpd file list. It had no attempt record. Its report is
    transcripts/adams-2017/verifier-1-report.md.
  results:
  - claim: table3-all-participants
    agrees: true
    outcome: reproduced
    reason: Cell 16 gives 217 participants, 162 PD, 55 non-PD; Mild 64, Medium 70, Severe 24. All are
      within tolerance (Mild 64 against 68 +/- 6.8).
    response: No change.
  - claim: table3-analysis-subset
[... 48 more lines not kept]
```

**Agent**

Now let me look at the notebook code.

**Agent calls Bash**

```bash
cd  python -c "
import json;nb=json.load(open('entries/ibl-2021/ibl_2021.ipynb'))
for i,c in enumerate(nb['cells']):
  print('=====',i,c['cell_type'],c['metadata'].get('tags',''))
  print(''.join(c['source']))
" > $TMPDIR/nb.txt; wc -l $TMPDIR/nb.txt
```

```
1360 /tmp/claude-1001/nb.txt
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt"
}
```

```
1	===== 0 markdown 
2	# Reproducing The International Brain Laboratory (2021) from DANDI:000045
3	
4	Tests the findings of The International Brain Laboratory (2021), "Standardized and reproducible
5	measurement of decision-making in mice", eLife 10:e63711 (doi:10.7554/elife.63711), on DANDI:000045
6	("IBL behavioral data").
7	
8	- Dataset version. 0.211209.1413, as this attempt was asked to use. It is also the most recent
9	  published version: the only other published version, 0.211209.1412, was made a minute earlier,
10	  and the draft is unpublished. The paper cites no version. Nothing is downloaded: each NWB file is
11	  streamed from the archive.
12	- Claims. `claims/ibl-2021.yaml`, written from the version of record (eLife, PMC8137147),
13	  with the paper's code (int-brain-lab/paper-behavior at edc4531) for method details.
14	- What the dataset holds. One NWB file per behavioural session, with the trials table and the
15	  session and subject metadata. It holds no training status, so proficiency is recomputed from the
16	  trials by the criteria of Appendix 1, table 1d. The data run from 2019-06-11 to 2020-03-23, so
17	  the history of mice trained earlier is missing (finding-history-truncated).
18	- Seeds. Each claim's generator uses `zlib.crc32(b"ibl-2021/<claim id>")`. Results that rest on
19	  random draws are shown under that seed and under four more (+1000 to +4000).
20	
[... 705 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "offset": 726,
 "limit": 640
}
```

```
726	    acc, null = out[0][0], out[0][1]
727	    print(f"{claim}: n_mice per lab {n_mice}, {ITER} subsamples; accuracy mean {acc.mean():.3f} +- {acc.std():.3f} (s.d.), "
728	          f"2.5th pct {np.percentile(acc, 2.5):.3f}; null mean {null.mean():.3f}; above chance: {np.percentile(acc, 2.5) > null.mean()}")
729	    print("   over five seeds: accuracy mean %.3f to %.3f; 2.5th pct %.3f to %.3f; null mean %.3f to %.3f; above chance %s" % (
730	        min(v[0].mean() for v in out.values()), max(v[0].mean() for v in out.values()),
731	        min(np.percentile(v[0], 2.5) for v in out.values()), max(np.percentile(v[0], 2.5) for v in out.values()),
732	        min(v[1].mean() for v in out.values()), max(v[1].mean() for v in out.values()),
733	        sorted({bool(np.percentile(v[0], 2.5) > v[1].mean()) for v in out.values()})))
734	    return out
735	===== 68 markdown 
736	### fig3f-classifier-chance-basic
737	
738	> A Naive Bayes classifier could not identify a mouse's laboratory from its basic-task performance, threshold and bias; its accuracy was 0.12 +- 0.051 against a chance level of 0.11, and the 95% range of its distribution included chance.
739	===== 69 code ['claim:fig3f-classifier-chance-basic']
740	F1 = ["perf_easy", "threshold", "bias"]
741	C1 = classify_claim("fig3f-classifier-chance-basic", M1[F1].values, M1.lab_number.values)
742	big = M1.groupby("lab_number").filter(lambda g: len(g) >= 8)
743	print("variant, the code's 8 mice per lab: labs with 8 or more mice:", big.lab_number.nunique(), "of 7, so the code's design cannot be run on all seven labs")
744	print("expected accuracy 0.12 +- 0.051, chance 0.11 +- 0.011; reproduced when not above chance")
745	===== 70 markdown 
[... 616 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "entries/ibl-2021/ibl_behavior.py"
}
```

```
1	"""Loading and measures for The International Brain Laboratory (2021), eLife 10:e63711, on DANDI:000045.
2	
3	Every NWB file of the dandiset is one behavioural session of one mouse. `load_sessions` streams each
4	file from the archive (remfile + h5py; nothing is written to disk) and keeps only the session metadata
5	and the trials table, reduced to the columns the analyses use.
6	
7	Where each parameter comes from:
8	- The trial coding, psychometric fit, proficiency criteria and session selections follow the shared
9	  definitions in the header of claims/ibl-2021.yaml, which cite the paper's Methods, Appendix 1
10	  (table 1d) and its code (int-brain-lab/paper-behavior at edc4531; IBL-pipeline at 7abec78).
11	- A detail taken from the paper is cited at the function that uses it.
12	- Choices the paper leaves open are marked "assumption" (what and why) or "standard choice" (a detail
13	  that cannot change a result).
14	"""
15	import json
16	import concurrent.futures as cf
17	import datetime as dt
18	
19	import h5py
20	import numpy as np
[... 440 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import yaml
d=yaml.safe_load(open('claims/ibl-2021.yaml'))
print(d.keys())
for c in d['claims']:
    if c['id'] in ['fig3s3-other-classifiers','fig3s1bc-choice-consistency-full','fig3s5-first-full-sessions','fig2s2-variability-decreases','early-sessions-predict-slow-learners','fig2g-days-differ-across-labs','fig2bc-threshold-bias-iqr','fig3s2a-trial-duration','fig5s1b-win-stay-lose-switch']:
        print(yaml.safe_dump(c, width=150, sort_keys=False))
EOF
```

```
dict_keys(['schema_version', 'dataset', 'paper', 'claims', 'checks'])
id: fig2g-days-differ-across-labs
statement: The number of days to basic task proficiency differed across laboratories; within-lab interquartile ranges ranged from 8 days (Lab 2) to 22 days
  (Lab 6).
source: Results, Training succeeded but with different rates across mice and laboratories, paragraph 1; Figure 2g
quote: The number of days needed to achieve basic task proficiency was different across laboratories ( Figure 2g , p<0.001, Kruskal-Wallis nonparametric
  test followed by a post-hoc Dunn's multiple comparisons test)
statistics:
- test: Kruskal-Wallis nonparametric test, then post-hoc Dunn's multiple comparisons test
  p: 0.001
  p_relation: <
  n: 140 mice in 7 laboratories
expected:
- quantity: Lab 2 interquartile range of days to proficiency
  value: 8
  tolerance: 0.8
  unit: days
- quantity: Lab 6 interquartile range of days to proficiency
  value: 22
  tolerance: 2.2
[... 205 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import yaml
d=yaml.safe_load(open('claims/ibl-2021.yaml'))
print(yaml.safe_dump(d['dataset'], width=150, sort_keys=False)[:12000])
EOF
```

```
archive: dandi
id: '000045'
```

**Agent calls Bash**

```bash
cd  head -c 200 claims/ibl-2021.yaml; echo; grep -n "^[a-z]" claims/ibl-2021.yaml | head; grep -n -i "brainwide\|CUTOFF\|a9fb578a\|cutoff\|50:50 sessions\|medfilt\|median filter\|P1b" claims/ibl-2021.yaml | head -40
```

```
# Claims for The International Brain Laboratory (2021), "Standardized and reproducible measurement
# of decision-making in mice", eLife 10:e63711, on dandiset 000045 ("IBL behavioral data").
# Written
109:schema_version: 2
110:dataset:
113:paper: doi:10.7554/elife.63711
114:claims:
1251:checks:
27:# of project ibl_neuropixel_brainwide_01 that reached the criterion by 2020-03-23, and only
28:# sessions up to that date are used (code CUTOFF_DATE); one session
29:# (a9fb578a-9d7d-42b4-8dbc-3b419ce9f424) is excluded in the code. One session a day, trials with:
77:# - First full-task session (P1b). Main reading, from the Figure 3, figure supplement 5 legend
83:#   criteria; a mouse that met only 1a has trained_1a until then, and no P1b if never (answer of
85:# - 50:50 sessions are the basic-task (training protocol) sessions with all their trials, repeat
269:    mouse's last status is neither, so mice still in training at the cutoff date are censored.
270:    The code leaves out mice still in training after the cutoff date; that is a variant. Without
325:    2b,c (code figure2af_learning_curves_all_parameters.py): 50:50 sessions (the basic-task
332:    within days 1-10 and after day 10, (2) as (1) without the median filter, each with "thereafter"
409:    from 1); (2) the Figure 2a,d data (code figure2af: as (1) and only 50:50 sessions) at the same
836:    sessions from P1b, the first biased session on or after P1 (header; answer of 2026-10-22),
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 1,108p claims/ibl-2021.yaml
```

```
# Claims for The International Brain Laboratory (2021), "Standardized and reproducible measurement
# of decision-making in mice", eLife 10:e63711, on dandiset 000045 ("IBL behavioral data").
# Written by an agent (model "claude-opus-5-5", Claude Code in GitHub Actions), 2026-10-22, under
# docs/protocol.md version pilot-10.
#
# Text read: the version of record (eLife, PMC8137147, as served by Europe PMC), full text with
# Results, figure legends and figure supplement legends, Materials and methods, Appendix 1 (table 1,
# standardization and proficiency criteria), the decision letter and author response. The only
# supplementary file is eLife's transparent reporting form; it holds no results. The Methods refer
# the psychometric fitting procedure and the full training criteria to "Protocol 2" (IBL Protocol
# for Mice Training, figshare doi:10.6084/m9.figshare.11634729.v3), which is not in paper/ and was
# not read; the code below settles the fitting procedure.
#
# Code read: github.com/int-brain-lab/paper-behavior at commit
# edc453189104a1f76f4b2ab230cd86f2140e3f63 (the commit the paper archives at Software Heritage).
# One script per figure panel; each queries the IBL DataJoint pipeline (or CSV extracts of it) and
# uses paper_behavior_functions.py for the shared selection, trial coding and psychometric fit. The
# psychometric fit itself is brainbox.behavior.pyschofit (ibllib), which the repository imports.
# The code for the Random Forest prediction of slow learners (Results, Training succeeded,
# paragraph 4) and for Figure 5, figure supplement 1c statistics is not in the repository.
[... 88 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && timeout 60 curl -sL -o pb.zip https://github.com/int-brain-lab/paper-behavior/archive/edc453189104a1f76f4b2ab230cd86f2140e3f63.zip; ls -la pb.zip; date -u
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR && unzip -q -o pb.zip && cd paper-behavior-*/ && ls; grep -n "medfilt\|rolling\|training_day\|median_filter" figure2af_learning_curves_all_parameters.py supp_figure2_performance_trials.py paper_behavior_functions.py | head -40
```

```
LICENSE
README.md
__init__.py
authorship
create_csv_data_files.py
dj_env.yml
figure1c_number_of_mice.py
figure1def_training.py
figure2af_learning_curves_all_parameters.py
figure2d_training_probability.py
figure2g_time_to_trained.py
figure3ab_psychfuncs.py
figure3cde_variability_over_labs_basic_&_suppfig3-2.py
figure3f_classifier_lab_membership_basic.py
figure3f_plot_classifier_basic.py
figure4a_block_probabilities.py
figure4de_psychfuncs_biased.py
figure4fghi_variability_over_labs_full.py
figure4i_classifier_lab_membership_full.py
figure4i_plot_classifier_full.py
[... 62 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/paper-behavior-*/ && sed -n 15,80p figure2af_learning_curves_all_parameters.py; sed -n 20,65p supp_figure2_performance_trials.py
```

```
FIGURE_HEIGHT, FIGURE_WIDTH, QUERY)
from ibl_pipeline.analyses import behavior as behavioral_analyses
# INITIALIZE A FEW THINGS
seaborn_style()
figpath = figpath()
pal = group_colors()
institution_map, col_names = institution_map()
col_names = col_names[:-1]
# %% ============================== #
# GET DATA FROM TRAINED ANIMALS
# ================================= #
if QUERY is True:
    use_subjects = query_subjects()
    b = (behavioral_analyses.BehavioralSummaryByDate * use_subjects * behavioral_analyses.BehavioralSummaryByDate.PsychResults)
    behav = b.fetch(order_by='institution_short, subject_nickname, training_day',
                    format='frame').reset_index()
    behav['institution_code'] = behav.institution_short.map(institution_map)
else:
    behav = pd.read_pickle(os.path.join(datapath(), 'Fig2af.pkl'))
# exclude sessions with fewer than 100 trials
[... 93 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/paper-behavior-*/ && grep -n "prob_left\|probabilityLeft\|50" figure2af_learning_curves_all_parameters.py | head; echo ----; grep -n "prob\|block\|biased\|def \|days_from\|query" suppfig_choicevariability_withinacrosslabs.py | head -60
```

```
92:behav = behav.loc[behav['prob_left']==0.5]
----
14:                                      query_sessions_around_criterion, institution_map,
34:def choice_variability(df):
46:def choice_variability_full(df):
50:                               index=['signed_contrast', 'probabilityLeft'])
60:def biasshift_variability_full(df):
76:# query sessions - BASIC TASK
77:use_sessions, _ = query_sessions_around_criterion(criterion='trained',
78:                                                  days_from_criterion=[0, 2],
83:                'trial_response_time', 'trial_stim_prob_left',
86:# query trial data for sessions and subject name and lab info
104:# query sessions - FULL TASK
105:use_sessions, _ = query_sessions_around_criterion(criterion='ephys',
106:                                                  days_from_criterion=[2, 0],
108:use_sessions = use_sessions & 'task_protocol LIKE "%biased%"'  # only get biased sessions
117:            'task_protocol', 'trial_stim_prob_left', 'trial_feedback_type',
129:    .groupby(['institution_code', 'probabilityLeft', 'subject_nickname', 'signed_contrast'])
241:# convert choices per probabilityLeft into bias shift
242:df_full2 = df_full.pivot_table(values='choice2', columns='probabilityLeft',
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/paper-behavior-*/ && sed -n 30,75p suppfig_choicevariability_withinacrosslabs.py; sed -n 104,140p suppfig_choicevariability_withinacrosslabs.py; sed -n 225,260p suppfig_choicevariability_withinacrosslabs.py; grep -n "def dj2pandas" -A60 paper_behavior_functions.py | grep -n "prob\|50"
```

```
nshuf = 10000


# DEFINE ACROSS-MOUSE CHOICE VARIABILITY
def choice_variability(df):
    # FIRST, GROUP BY CONTRAST AND MOUSE
    choicedat = df.pivot_table(values='choice2', columns='subject_nickname', index='signed_contrast')

    # COMPUTE THE ACROSS-MOUSE VARIANCE FOR EACH CONTRAST
    # AVERAGE VARIANCE ACROSS CONTRASTS
    choice_var = 1 / choicedat.var(axis=1).mean()

    return choice_var


# FULL TASK, ALSO INCORPORATE PROBABILITYLEFT
def choice_variability_full(df):
    # FIRST, GROUP BY CONTRAST AND MOUSE
    choicedat = df.pivot_table(values='choice2',
                               columns='subject_nickname',
[... 105 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import yaml
d=yaml.safe_load(open('claims/ibl-2021.yaml'))
for c in d['claims']:
    if c['id'] in ['fig3s1a-choice-consistency-basic','fig5s1c-updating-by-contrast','fig3s4-looser-criterion']:
        print(c['id'], c['criterion'],'\n')
EOF
cd $TMPDIR/paper-behavior-*/ && sed -n 76,103p suppfig_choicevariability_withinacrosslabs.py; grep -n "pval\|signed_contrast" suppfig_choicevariability_withinacrosslabs.py
```

```
fig3s1a-choice-consistency-basic Per mouse, the fraction of rightward choices at each signed contrast; per lab, the variance across mice at each contrast, its mean over contrasts, and the inverse (consistency); the mean over labs compared with 10,000 shuffles of lab labels across mice; p = fraction of shuffles above the data (legend; code suppfig_choicevariability_withinacrosslabs.py, where 50% contrast trials are dropped). Sessions per the legend, S1 ("same data as in Figure 3"); the code instead uses the P1 day and the two days after (days_from_criterion [0, 2]), shown as a variant. Reproduced when p >= 0.05. 

fig3s4-looser-criterion Sessions per the code (query_session_around_performance, suppfig_3-4a-f.py): for each mouse, the first three consecutive basic sessions each with more than 80% correct on easy trials; sessions with five or more signed contrasts kept; mice with three such sessions. Lab tests and FDR as in fig3cde-no-lab-difference-medians on the same six variables; Naive Bayes classifier on performance, threshold and bias as in fig3f-classifier-chance-basic (suppfig_classifier_lab_membership_perf.py). Reproduced when trials per session has corrected p < 0.05, the other five have p >= 0.05, and the classifier is not above chance. 

fig5s1c-updating-by-contrast Corrected updating as in fig5s1b-win-stay-lose-switch, computed separately by the previous trial's absolute contrast (code suppfig_history_bycontrast.py; read only in outline here). The paper reports no test. Reproduced when, after rewarded trials, the mean corrected updating after 0% and 6.25% contrast exceeds that after 100% contrast in both tasks. 

# query sessions - BASIC TASK
use_sessions, _ = query_sessions_around_criterion(criterion='trained',
                                                  days_from_criterion=[0, 2],
                                                  as_dataframe=False,
                                                  force_cutoff=True)

trial_fields = ('trial_stim_con
[... 35 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/ibl-2021 && ls ~/.cache 2>/dev/null; which python; python -c "import remfile,h5py,lifelines,sklearn;print(sklearn.__version__)"; cat requirements.in
```

```
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import remfile,h5py,lifelines,sklearn;print(sklearn.__version__)
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ModuleNotFoundError: No module named 'remfile'
h5py
lifelines
numpy
pandas
remfile
requests
scikit-learn
scipy
statsmodels
```

**Agent calls Bash**

```bash
cd  sed -n 1,80p tools/entry.py | head -80; grep -n "venv\|def cmd_\|def run" tools/entry.py | head -30
```

```
"""Lock, check and run one entry. This is the whole local workflow for a deposit.

    python tools/entry.py lock  entries/<name>   # pin the environment
    python tools/entry.py check entries/<name>   # validate metadata and conventions
    python tools/entry.py check entries/*/       # the same for every entry, in one process
    python tools/entry.py run   entries/<name>   # execute every notebook from a clean environment
    python tools/entry.py all   entries/<name>   # check, then run
    python tools/entry.py handover entries/<name> # the verifier's package, from the executed copies

`lock` compiles the entry's requirements.in (direct dependencies only) into
requirements.lock.txt with every version pinned.

`check` validates entry.yaml, and the claims and attempt files that mention
the entry, against the schemas, and applies the conventions that keep a result
tied to the data:

- every notebook in the directory is listed in entry.yaml, and exists;
- notebooks are committed without outputs;
- the lock file is present and newer requirements are not left unlocked;
- each notebook, or a helper it imports, names the dataset the entry uses (its identifier and version);
[... 67 more lines not kept]
```

**Agent**

I'll build a dev venv from the lock file, then cache the loaded data for development.

**Agent calls Bash**

```bash
cd $TMPDIR && uv venv -q --python 3.13 dev && uv pip install -q --python dev/bin/python -r entries/ibl-2021/requirements.lock.txt 2>&1 | tail -3; dev/bin/python -c "import sklearn,remfile;print('ok')"
```

```
ok
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd entries/ibl-2021 && cat > $TMPDIR/load.py <<'EOF'
import sys, time, pickle
sys.path.insert(0, ".")
import ibl_behavior as ib
t0=time.time()
assets = ib.list_assets()
ses_raw, tr = ib.load_sessions(assets)
print(len(assets), len(ses_raw), len(tr), "errors", ses_raw.get("error", None) is not None and ses_raw.error.notna().sum(), time.time()-t0)
pickle.dump((assets, ses_raw, tr), open(sys.argv[1], "wb"))
EOF
timeout 1500 $TMPDIR/dev/bin/python $TMPDIR/load.py $TMPDIR/cache.pkl; date -u
```

```
6615 6615 4260440 errors False 803.9636356830597
Sat Dec 12 05:00:58 UTC 2026
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev.py <<'EOF'
"""exec notebook code cells. usage: dev.py NB start stop [save]  (start>3 loads state.pkl)"""
import sys, json, time, pickle, types, os
os.chdir("entries/ibl-2021")
sys.path.insert(0, ".")
nb = json.load(open(sys.argv[1]))
start, stop = int(sys.argv[2]), int(sys.argv[3])
save = len(sys.argv) > 4
T = os.environ["TMPDIR"]
g = {"__name__": "__main__"}
if start > 0:
    g.update(pickle.load(open(f"{T}/state.pkl", "rb")))
    exec("import zlib, datetime as dt, warnings, numpy as np, pandas as pd, scipy.stats as ss, ibl_behavior as ib", g)
for i, c in enumerate(nb["cells"]):
    if i < start or i >= stop or c["cell_type"] != "code":
        continue
    src = "".join(c["source"])
    if "ib.load_sessions(assets)" in src:
        src = src.replace("assets = ib.list_assets()\nses_raw, tr = ib.load_sessions(assets)", f"assets, ses_raw, tr = pickle.load(open('{T}/cache.pkl','rb'))")
        g["pickle"] = pickle
    print(f"===== cell {i} {c['metadata'].get('tags','')}", flush=True)
    t0 = time.time()
    exec(compile(src, f"cell{i}", "exec"), g)
    print(f"[{time.time()-t0:.1f} s]", flush=True)
if save:
    keep = {}
    for k, v in g.items():
        if k.startswith("__") or isinstance(v, types.ModuleType):
            continue
        try:
            pickle.dumps(v); keep[k] = v
        except Exception:
            pass
    pickle.dump(keep, open(f"{T}/state.pkl", "wb"))
    print("saved", len(keep))
EOF
cd $TMPDIR && timeout 3000 dev/bin/python dev.py entries/ibl-2021/ibl_2021.ipynb 0 67 save 2>&1 | grep -v "^\s*$" | tail -150; date -u
```

```
===== cell 44 ['claim:early-sessions-predict-slow-learners']
mice with five first-day performances: 84 of 84
quartiles features           labels  recall_bottom  overall  precision_bottom  top_as_bottom  base_rate
   days_A  a diffs A four quartiles          0.333    0.333             0.304          0.095       0.25
   days_A  a diffs B bottom vs rest          0.238      NaN             0.385          0.048       0.25
   days_A  b perfs A four quartiles          0.429    0.440             0.429          0.048       0.25
   days_A  b perfs B bottom vs rest          0.238      NaN             0.556          0.000       0.25
 trials_A  a diffs A four quartiles          0.429    0.298             0.300          0.190       0.25
 trials_A  a diffs B bottom vs rest          0.143      NaN             0.273          0.048       0.25
 trials_A  b perfs A four quartiles          0.476    0.429             0.357          0.095       0.25
 trials_A  b perfs B bottom vs rest          0.190      NaN             0.333          0.095       0.25
expected accuracy 0.53 +- 0.053 (chance 0.25), top quartile classified bottom 0.07 +- 0.007
range over the five seeds:
                                    recall_bottom        overall        precision_bottom        top_as_bottom       
                                              min    max     min    max              min    max           min    max
quartiles features labels                                                                                           
days_A    a diffs  A four quartiles         0.286  0.381   0.310  0.357            0.261  0.381         0.000  0.190
                   B bottom vs rest         0.238  0.286     NaN    NaN            0.357  0.400         0.000  0.048
          b perfs  A four quartiles         0.429  0.524   0.405  0.476            0.357  0.500         0.000  0.095
                   B bottom vs rest         0.190  0.333     NaN    NaN            0.400  0.636         0.000  0.000
[... 132 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/q.py <<'EOF'
import pickle, os, sys
sys.path.insert(0, "entries/ibl-2021")
import numpy as np, pandas as pd, datetime as dt, ibl_behavior as ib, scipy.stats as ss
globals().update(pickle.load(open(os.environ["TMPDIR"] + "/state.pkl", "rb")))
pd.set_option("display.width", 250); pd.set_option("display.max_columns", 30)
exec(open(sys.argv[1]).read())
EOF
cat > $TMPDIR/q1.py <<'EOF'
s = ses.copy()
for nick in ["CSHL_013", "CSHL_015"]:
    x = s[(s.nickname == nick) & (s.date >= dt.date(2019,7,10)) & (s.date <= dt.date(2019,7,19))].sort_values("startdt")
    x = x.merge(summ_full[["session_id","n_trials","perf_easy","contrasts"]] if 'summ_full' in globals() else ib.session_summary(t, ses)[["session_id","n_trials","perf_easy","contrasts"]], on="session_id", how="left")
    print(x[["nickname","session_id","start","protocol","rig_datetime","n_trials","perf_easy","contrasts","number"]].to_string())
sp = ses.groupby("subject_id").agg(nick=("nickname","first"), proj=("subject_projects","first"), lab=("lab","first"))
odd = sp[~sp.proj.str.contains("ibl_neuropixel_brainwide_01")]
print(odd)
print(ST[ST.subject_id.isin(odd.index)])
print("complete:", odd.index.isin(list(complete)))
print("excluded session present:", (ses.session_id == ib.EXCLUDED_SESSION).sum(), "max date", ses.date.max())
EOF
cd $TMPDIR && dev/bin/python q.py q1.py
```

```
nickname                            session_id                      start                                protocol                rig_datetime  n_trials  perf_easy      contrasts  number
0  CSHL_013  cf637ebb-30b3-4830-aefa-86f42060e11c  2019-07-10T15:50:29+00:00  _iblrig_tasks_trainingChoiceWorld5.0.0  2019-07-10T15:50:29.172235       842  28.622328  (50.0, 100.0)       1
1  CSHL_013  edb75de7-ff0b-46f7-bd99-42d513d76dfb  2019-07-11T16:11:50+00:00  _iblrig_tasks_trainingChoiceWorld5.0.0  2019-07-11T16:11:50.483380       890  52.022472  (50.0, 100.0)       1
2  CSHL_013  5e45deab-73d7-4b00-a196-1b394b9855d1  2019-07-15T16:59:43+00:00    _iblrig_tasks_biasedChoiceWorld5.1.0  2019-07-15T16:59:43.871820         0        NaN            NaN       2
3  CSHL_013  cb05a57a-374b-445f-a238-445f60ba5dff  2019-07-15T18:42:52+00:00  _iblrig_tasks_trainingChoiceWorld5.1.0  2019-07-15T18:42:52.662460       531  40.489642  (50.0, 100.0)       3
4  CSHL_013  62f478b6-fe1b-4711-9006-8bbe9e9265d2  2019-07-16T16:24:07+00:00  _iblrig_tasks_trainingChoiceWorld5.1.2  2019-07-16T16:24:07.508519       481  30.769231  (50.0, 100.0)       1
5  CSHL_013  61edabbe-36eb-4266-a5f9-636061aa7296  2019-07-17T19:32:41+00:00  _iblrig_tasks_trainingChoiceWorld5.1.2  2019-07-17T19:32:41.070064       901  46.614872  (50.0, 100.0)       1
6  CSHL_013  dc4dfd92-fe38-439d-9fd8-c3953fe1184e  2019-07-18T15:31:06+00:00  _iblrig_tasks_trainingChoiceWorld5.1.2  2019-07-18T15:31:06.652648       344  52.616279  (50.0, 100.0)       1
7  CSHL_013  b8d10af4-97d1-45ab-8ed8-ba028504183a  2019-07-18T16:03:51+00:00  _iblrig_tasks_trainingChoiceWorld5.1.2  2019-07-18T16:03:51.483957       396  60.606061  (50.0, 100.0)       2
8  CSHL_013  d5e7be27-06a3-4e34-9165-94f26c745032  2019-07-19T16:31:17+00:00  _iblrig_tasks_trainingChoiceWorld5.2.1  2019-07-19T16:31:17.806476       910  51.428571  (50.0, 100.0)       1
   nickname                            session_id                      start                                proto
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/paper-behavior-*/ && sed -n 95,150p supp_figure2_performance_trials.py; grep -n "days_from_criterion\|criterion=" suppfig_variability_over_labs_first_biased.py suppfig_classifier_lab_membership_first_biased.py suppfig_history_strategy.py; grep -n "100\|signed_contrast" suppfig_history_strategy.py | head -20
```

```
fig.map(sns.lineplot, "cum_trials",
        "performance_easy_trained", color='black', alpha=0.3)
fig.set_titles("{col_name}")
format_fcn = ticker.FuncFormatter(lambda x, pos: '{:,.0f}'.format(x / 1e3) + 'K')

# overlay the example mouse
sns.lineplot(ax=fig.axes[0], x='cum_trials', y='performance_easy', color='black',
             data=behav[behav['subject_nickname'].str.contains(EXAMPLE_MOUSE)], legend=False)

for axidx, ax in enumerate(fig.axes.flat):
    # add the lab mean to each panel
    d = (behav.loc[behav.institution_name == behav.institution_name.unique()[axidx], :])\
        .groupby('training_day').mean()  # Binning by day
    sns.lineplot(data=d, x='cum_trials', y='performance_easy',
                 color=pal[axidx], ci=None, ax=ax, legend=False, linewidth=2)
    ax.set_title(behav.institution_name.unique()[
                 axidx], color=pal[axidx], fontweight='bold')
    fig.set(xticks=[0, 10000, 20000, 30000])
    ax.xaxis.set_major_formatter(format_fcn)

[... 55 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/paper-behavior-*/ && sed -n 35,80p suppfig_history_strategy.py
```

```
use_sessions, use_days = query_sessions_around_criterion(criterion='biased',
                                                         days_from_criterion=[2, 3],
                                                         as_dataframe=False)
# restrict by list of dicts with uuids for these sessions
b = (use_sessions * subject.Subject * subject.SubjectLab * reference.Lab
     * behavior.TrialSet.Trial)

# reduce the size of the fetch
b2 = b.proj('institution_short', 'subject_nickname', 'task_protocol',
            'trial_stim_contrast_left', 'trial_stim_contrast_right', 'trial_response_choice',
            'task_protocol', 'trial_stim_prob_left', 'trial_feedback_type')
bdat = b2.fetch(order_by='institution_short, subject_nickname, session_start_time, trial_id',
                format='frame').reset_index()
behav = dj2pandas(bdat)

# also code for the future choice (for correction)
behav['next_choice'] = behav.choice.shift(-1)
behav.loc[behav.next_choice == 0, 'next_choice'] = np.nan
behav['next_outcome'] = behav.trial_feedback_type.shift(-1)
behav.loc[behav.next_outcome == 0, 'next_outcome'] = np.nan
[... 27 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/q2.py <<'EOF'
import time
from joblib import Parallel, delayed
X = M1[F1].values if 'F1' in globals() else M1[["perf_easy","threshold","bias"]].values
labs = M1.lab_number.values
for name in ["lr","rf"]:
    t0=time.time(); ib.lab_classifier(X, labs, 5, 2, 1, name); print(name, "orig per subsample", (time.time()-t0)/2)
# fast loo
from sklearn.base import clone
def loo(name, X, y, seed):
    m = ib.make_classifier(name, seed)
    pred = np.empty_like(y)
    for i in range(len(y)):
        tr = np.arange(len(y)) != i
        pred[i] = clone(m).fit(X[tr], y[tr]).predict(X[i:i+1])[0]
    return pred
X5 = X[:35]; y5 = np.repeat(np.arange(7),5)
for name in ["lr","rf"]:
    t0=time.time(); loo(name, X5, y5, 1); print(name, "manual loo", time.time()-t0)
EOF
cd $TMPDIR && dev/bin/python q.py q2.py
```

```
<persisted-output>
Output too large (353KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/fead0c0b-8581-4ea6-a239-a9c0c2525c2f/tool-results/bircoa4jw.txt

Preview (first 2KB):
/tmp/claude-1001/dev/lib/python3.13/site-packages/sklearn/linear_model/_logistic.py:99: FutureWarning: The solver 'liblinear' was deprecated in version 1.10 and will be removed in 1.12. For 'l1_ratio > 0', the new solvers 'newton-cd' and 'newton-cd-gram' are good replacements.
  warnings.warn(
/tmp/claude-1001/dev/lib/python3.13/site-packages/sklearn/linear_model/_logistic.py:99: FutureWarning: The solver 'liblinear' was deprecated in version 1.10 and will be removed in 1.12. For 'l1_ratio > 0', the new solvers 'newton-cd' and 'newton-cd-gram' are good replacements.
  warnings.warn(
/tmp/claude-1001/dev/lib/python3.13/site-packages/sklearn/linear_model/_logistic.py:99: FutureWarning: The solver 'liblinear' was deprecated in version 1.10 and will be removed in 1.12. For 'l1_ratio > 0', the new solvers 'newton-cd' and 'newton-cd-gram' are good replacements.
  warnings.warn(
/tmp/claude-1001/dev/lib/python3.13/site-packages/sklearn/linear_model/_logistic.py:99: FutureWarning: The solver 'liblinear' was deprecated in version 1.10 and will be removed in 1.12. For 'l1_ratio > 0', the new solvers 'newton-cd' and 'newton-cd-gram' are good replacements.
  warnings.warn(
/tmp/claude-1001/dev/lib/python3.13/site-packages/sklearn/linear_model/_logistic.py:99: FutureWarning: The solver 'liblinear' was deprecated in version 1.10 and will be removed in 1.12. For 'l1_ratio > 0', the new solvers 'newton-cd' and 'newton-cd-gram' are good replacements.
  warnings.warn(
/tmp/claude-1001/dev/lib/python3.13/site-packages/sklearn/linear_model/_logistic.py:99: FutureWarning: The solver 'liblinear' was deprecated in version 1.10 and will be removed in 1.12. For 'l1_ratio > 0', the new solvers 'newton-cd' and 'newton-cd-gram' are good replacements.
  warnings.war
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
grep -v "warn" /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/fead0c0b-8581-4ea6-a239-a9c0c2525c2f/tool-results/bircoa4jw.txt | grep -v "^\s*$" | head
```

```
/tmp/claude-1001/dev/lib/python3.13/site-packages/sklearn/linear_model/_logistic.py:99: FutureWarning: The solver 'liblinear' was deprecated in version 1.10 and will be removed in 1.12. For 'l1_ratio > 0', the new solvers 'newton-cd' and 'newton-cd-gram' are good replacements.
/tmp/claude-1001/dev/lib/python3.13/site-packages/sklearn/linear_model/_logistic.py:99: FutureWarning: The solver 'liblinear' was deprecated in version 1.10 and will be removed in 1.12. For 'l1_ratio > 0', the new solvers 'newton-cd' and 'newton-cd-gram' are good replacements.
/tmp/claude-1001/dev/lib/python3.13/site-packages/sklearn/linear_model/_logistic.py:99: FutureWarning: The solver 'liblinear' was deprecated in version 1.10 and will be removed in 1.12. For 'l1_ratio > 0', the new solvers 'newton-cd' and 'newton-cd-gram' are good replacements.
/tmp/claude-1001/dev/lib/python3.13/site-packages/sklearn/linear_model/_logistic.py:99: FutureWarning: The solver 'liblinear' was deprecated in version 1.10 and will be removed in 1.12. For 'l1_ratio > 0', the new solvers 'newton-cd' and 'newton-cd-gram' are good replacements.
/tmp/claude-1001/dev/lib/python3.13/site-packages/sklearn/linear_model/_logistic.py:99: FutureWarning: The solver 'liblinear' was deprecated in version 1.10 and will be removed in 1.12. For 'l1_ratio > 0', the new solvers 'newton-cd' and 'newton-cd-gram' are good replacements.
/tmp/claude-1001/dev/lib/python3.13/site-packages/sklearn/linear_model/_logistic.py:99: FutureWarning: The solver 'liblinear' was deprecated in version 1.10 and will be removed in 1.12. For 'l1_ratio > 0', the new solvers 'newton-cd' and 'newton-cd-gram' are good replacements.
/tmp/claude-1001/dev/lib/python3.13/site-packages/sklearn/linear_model/_logistic.py:99: FutureWarning: The solver 'liblinear' was deprecated in version 1.10 and will be removed in 1.12. For 'l1_ratio > 0', the new solvers 'newton-cd' and 'newton-cd-gram' are good replacements.
/tmp/claude-1001/dev/lib/python3.13/site-packages/skle
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
grep -E "^(lr|rf) " /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/fead0c0b-8581-4ea6-a239-a9c0c2525c2f/tool-results/bircoa4jw.txt
```

```
lr orig per subsample 0.47854113578796387
rf orig per subsample 4.009410858154297
lr manual loo 0.2435011863708496
rf manual loo 2.0379838943481445
```

**Agent calls Bash**

```bash
cd entries/ibl-2021 && python - <<'EOF'
p = "ibl_behavior.py"
s = open(p).read()
old = '''def loo_predict(name, X, y, seed):
    if name == "gnb":
        return gnb_loo_accuracy(X, y)
    from sklearn.model_selection import LeaveOneOut, cross_val_predict
    return cross_val_predict(make_classifier(name, seed), X, y, cv=LeaveOneOut())
'''
new = '''def loo_predict(name, X, y, seed):
    """Leave-one-out predictions (the same as scikit-learn's cross_val_predict with LeaveOneOut,
    without its overhead)."""
    if name == "gnb":
        return gnb_loo_accuracy(X, y)
    import warnings
    from sklearn.base import clone
    model = make_classifier(name, seed)
    pred = np.empty_like(y)
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")   # liblinear's deprecation notice
        for i in range(len(y)):
            keep = np.arange(len(y)) != i
            pred[i] = clone(model).fit(X[keep], y[keep]).predict(X[i:i + 1])[0]
    return pred
'''
assert old in s; s = s.replace(old, new)
old2 = '''    if with_confusion:
        conf /= conf.sum(1, keepdims=True)
        return acc, null, pd.DataFrame(conf, index=names, columns=names)
    return acc, null
'''
new2 = old2 + '''

def _classify_draws(name, X, draws, seed0):
    out = []
    for it, idx, y, ys in draws:
        out.append((it, np.mean(loo_predict(name, X[idx], y, seed0 + it) == y),
                    np.mean(loo_predict(name, X[idx], ys, seed0 + it) == ys)))
    return out


def lab_classifier_parallel(X, labs, n_mice, iterations, seed, name, n_jobs=4):
    """As lab_classifier (the same draws from the same seed, so the same result), with the
    subsamples fitted in n_jobs processes; for the slower Random Forest and Logistic Regression."""
    from joblib import Parallel, delayed
    rng = np.random.default_rng(seed)
    X = np.asarray(X, float)
    labs = np.asarray(labs)
    idx_by = [np.flatnonzero(labs == l) for l in np.unique(labs)]
    y = np.repeat(np.arange(len(idx_by)), n_mice)
    draws = []
    for it in range(iterations):
        idx = np.concatenate([rng.choice(ix, n_mice, replace=False) for ix in idx_by])
        draws.append((it, idx, y, rng.permutation(y)))
    chunks = [draws[i::n_jobs] for i in range(n_jobs)]
    res = sorted(r for part in Parallel(n_jobs=n_jobs)(delayed(_classify_draws)(name, X, c, seed) for c in chunks)
                 for r in part)
    return np.array([r[1] for r in res]), np.array([r[2] for r in res])
'''
assert old2 in s; s = s.replace(old2, new2)
open(p, "w").write(s)
EOF
cat > $TMPDIR/q3.py <<'EOF'
import time, importlib; importlib.reload(ib)
X = M1[["perf_easy","threshold","bias"]].values; labs = M1.lab_number.values
a1 = ib.lab_classifier(X, labs, 5, 8, 7, "lr")
t0=time.time(); a2 = ib.lab_classifier_parallel(X, labs, 5, 8, 7, "lr"); print(time.time()-t0)
print(np.allclose(a1[0],a2[0]), np.allclose(a1[1],a2[1]))
t0=time.time(); a2 = ib.lab_classifier_parallel(X, labs, 5, 200, 7, "lr"); print("lr200", time.time()-t0)
t0=time.time(); a2 = ib.lab_classifier_parallel(X, labs, 5, 40, 7, "rf"); print("rf40", time.time()-t0)
EOF
cd $TMPDIR && dev/bin/python q.py q3.py 2>&1 | grep -v -i warn
```

```
3.1668574810028076
True True
lr200 41.83390760421753
rf40 79.02550196647644
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cat > $TMPDIR/q4.py <<'EOF'
key = ["choice", "contrastLeft", "contrastRight", "feedbackType", "response_times"]
h = tr.groupby("session_id")[key].apply(lambda d: hash(d.fillna(-9).to_numpy().tobytes()) if len(d) > 20 else None).dropna()
dup = h[h.duplicated(keep=False)]
S = ib.session_summary(ib.code_trials(tr, ses), ses).set_index("session_id")
print(S.loc[dup.index, ["nickname","protocol","n_trials","perf_easy","contrasts"]])
for sid in dup.index:
    r = S.loc[sid]
    near = S[(S.subject_id == r.subject_id) & (S.index != sid)]
    near = near[(pd.Series([abs((d - r.date).days) for d in near.date], index=near.index) <= 3)]
    print(r.nickname, near.task.value_counts().to_dict(), "perf median %.1f" % near.perf_easy.median(), "contrast sets", near.contrasts.apply(lambda c: len(c)).to_dict())
EOF
cd $TMPDIR && dev/bin/python q.py q4.py 2>&1 | tail -8
```

```
nickname                              protocol  n_trials  perf_easy                       contrasts
session_id                                                                                                                               
0ea61fbc-f1c2-41ab-bff3-7eef9e45ecb9  CSHL_015  _iblrig_tasks_biasedChoiceWorld5.1.0       562  72.566372  (0.0, 100.0, 6.25, 12.5, 25.0)
5e45deab-73d7-4b00-a196-1b394b9855d1  CSHL_013  _iblrig_tasks_biasedChoiceWorld5.1.0       562  72.566372  (0.0, 100.0, 6.25, 12.5, 25.0)
CSHL_015 {'biased': 4, 'training': 1} perf median 91.4 contrast sets {'2405b392-6ed2-4be3-84ff-0829c52db4e7': 5, '82dac877-c722-4f55-9013-b053a44b46c5': 5, '8b69eda5-b5f0-4af6-a4ca-bb3b834ef1ea': 5, 'd7e51198-bc6f-4105-8eed-ed916557f2c0': 5, 'fc163d72-7948-4587-9e3b-19f968ba9feb': 5}
CSHL_013 {'training': 5} perf median 46.6 contrast sets {'61edabbe-36eb-4266-a5f9-636061aa7296': 2, '62f478b6-fe1b-4711-9006-8bbe9e9265d2': 2, 'b8d10af4-97d1-45ab-8ed8-ba028504183a': 2, 'cb05a57a-374b-445f-a238-445f60ba5dff': 2, 'dc4dfd92-fe38-439d-9fd8-c3953fe1184e': 2}
Shell cwd was reset to
```

**Agent**

Clear evidence: the duplicated session belongs to CSHL_015 (biased protocol, all contrasts; CSHL_013 was still at stage 1 that day). Now I'll write the notebook edits.

**Agent calls Bash**

```bash
cat > $TMPDIR/ed.py <<'PYEOF'
import json, sys
P = "entries/ibl-2021/ibl_2021.ipynb"
nb = json.load(open(P))
C = nb["cells"]
def src(i): return "".join(C[i]["source"])
def setsrc(i, s): C[i]["source"] = s.splitlines(keepends=True)
def find(sub, start=0):
    hits = [i for i, c in enumerate(C) if sub in "".join(c["source"]) and i >= start]
    assert len(hits) >= 1, sub
    return hits[0]
def rep(i, old, new):
    s = src(i); assert old in s, (i, old[:60]); setsrc(i, s.replace(old, new))
exec(open(sys.argv[1]).read())
json.dump(nb, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n")
PYEOF
cd entries/ibl-2021 && head -c 300 ibl_2021.ipynb; tail -c 200 ibl_2021.ipynb | od -c | tail -3; python -c "
import json;nb=json.load(open('ibl_2021.ipynb'));print(nb['metadata'], nb['nbformat'], list(nb['cells'][1].keys()))"
```

```
{
 "cells": [
  {
   "cell_type": "markdown",
   "id": "6ba9e12d",
   "metadata": {},
   "source": [
    "# Reproducing The International Brain Laboratory (2021) from DANDI:000045\n",
    "\n",
    "Tests the findings of The International Brain Laboratory (2021), \"Standardized and reproducible\n",
0000260  \n       "   n   b   f   o   r   m   a   t   _   m   i   n   o
0000300   r   "   :       5  \n   }  \n
0000310
{'kernelspec': {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'}} 4 ['cell_type', 'execution_count', 'id', 'metadata', 'outputs', 'source']
```

**Agent calls Bash**

```bash
cat > $TMPDIR/e1.py <<'PYEOF'
import uuid
def insert(i, typ, s, tags=None):
    c = {"cell_type": typ, "id": uuid.uuid4().hex[:8], "metadata": ({"tags": tags} if tags else {}), "source": s.splitlines(keepends=True)}
    if typ == "code":
        c["execution_count"] = None; c["outputs"] = []
    C.insert(i, c)

# --- duplicate session: decide which mouse it belongs to (verifier B9)
i = find("DUPLICATES = set(dup.index)")
rep(i, 'print("subject ids:", ses.set_index("session_id").loc[[a, b], "subject_id"].tolist())\nDUPLICATES = set(dup.index)  # one recording under two mice: both copies are left out below\n',
'''print("subject ids:", ses.set_index("session_id").loc[[a, b], "subject_id"].tolist())
# which mouse is it? Each copy against the other sessions of its mouse within 3 days
sm = summ.set_index("session_id")
print("\\nthe copies: protocol %s, %d trials, %.1f%% correct on easy trials, contrasts %s"
      % (sm.loc[a, "task"], sm.loc[a, "n_trials"], sm.loc[a, "perf_easy"], sorted(sm.loc[a, "contrasts"])))
fits_mouse = {}
for c in dup.index:
    r = sm.loc[c]
    near = sm[(sm.subject_id == r.subject_id) & (sm.index != c)]
    near = near[[abs((d - r.date).days) <= 3 for d in near.date]]
    fits_mouse[c] = bool((near.task == r.task).mean() > 0.5 and near.contrasts.apply(lambda s: s == r.contrasts).mean() > 0.5)
    print(f"{r.nickname}: other sessions within 3 days by protocol {near.task.value_counts().to_dict()}, "
          f"median easy-trial performance {near.perf_easy.median():.1f}%, same contrast set in {near.contrasts.apply(lambda s: s == r.contrasts).sum()} of {len(near)}")
# the copy whose mouse was on another protocol and contrast set is the misfiled one; it is left out
DUPLICATES = {c for c, ok in fits_mouse.items() if not ok} if sum(fits_mouse.values()) == 1 else set(dup.index)
print("left out:", [sm.loc[c, "nickname"] + " " + c for c in DUPLICATES], "; kept:", [sm.loc[c, "nickname"] + " " + c for c in set(dup.index) - DUPLICATES])
''')

# --- selection of the paper: project, cutoff, excluded session (verifier B1)
i = find('summ = summ[~summ.session_id.isin(DUPLICATES)].copy()')
setsrc(i, '''summ = summ[~summ.session_id.isin(DUPLICATES)].copy()
t = t[~t.session_id.isin(DUPLICATES)].copy()
summ["duration_min"] = (pd.to_datetime(summ.end.str[:19], errors="coerce") - summ.startdt).dt.total_seconds() / 60
print("sessions after leaving out the misfiled copy:", len(summ))
# the paper's selection (claims header): mice of project ibl_neuropixel_brainwide_01, sessions up to
# the code's CUTOFF_DATE, and the session the code excludes
in_project = summ.subject_projects.str.split(";").apply(lambda v: ib.PROJECT in v)
print("mice outside project", ib.PROJECT, "(left out):", summ[~in_project].groupby("subject_id").nickname.first().tolist(),
      "with", int((~in_project).sum()), "sessions")
summ = summ[in_project].copy()
t = t[t.session_id.isin(summ.session_id)].copy()
print("sessions after", ib.CUTOFF_DATE, ":", int((summ.date > ib.CUTOFF_DATE).sum()), "; the excluded session", ib.EXCLUDED_SESSION, "present:", bool((summ.session_id == ib.EXCLUDED_SESSION).any()))
summ = summ[(summ.date <= ib.CUTOFF_DATE) & (summ.session_id != ib.EXCLUDED_SESSION)]
t = t[t.session_id.isin(summ.session_id)].copy()
complete = complete & set(summ.subject_id)
print("mice:", summ.subject_id.nunique(), "; sessions:", len(summ), "; complete-history mice:", len(complete))
''')
rep(i - 0, "", "")

# --- checks of the recomputed P1 (verifier C: gaps, P1 against the first biased session)
i = find('ST = status["main"]') + 1
insert(i, "markdown", '''### Checks of the recomputed proficiency

The training status is not in the files, so the recomputed P1 cannot be compared with the
paper's. These outputs show what the data allow: gaps in each complete-history mouse's dates
before P1 (a session missing from the deposit would show as a gap), and mice whose recomputed P1
falls after their first full-task (biased) session, which the pipeline's P1 would precede.
''')
insert(i + 1, "code", '''x = ST[ST.complete & ST.p1_date.notna()]
gaps = []
for _, r in x.iterrows():
    d = sorted(days[(days.subject_id == r.subject_id) & (days.date <= r.p1_date)].date)
    g = np.diff(d).astype("timedelta64[D]").astype(int) if len(d) > 1 else np.array([0])
    fb = summ[(summ.subject_id == r.subject_id) & (summ.task == "biased")].date.min()
    gaps.append(dict(subject_id=r.subject_id, nickname=sid_info.nickname[r.subject_id], lab=r.lab_number, first=d[0], p1_date=r.p1_date,
                     p1_level=r.p1_level, session_days=len(d), calendar_days=(d[-1] - d[0]).days + 1, max_gap=g.max(),
                     gaps_over_4=(g > 4).sum(), first_biased=fb))
gaps = pd.DataFrame(gaps)
print("complete-history mice with a P1:", len(gaps))
print("calendar days from the first session to P1: median %d, max %d; session days: median %d"
      % (gaps.calendar_days.median(), gaps.calendar_days.max(), gaps.session_days.median()))
print("largest gap between consecutive session dates before P1 (days): distribution", gaps.max_gap.value_counts().sort_index().to_dict())
print("mice with a gap over 4 days before P1:", int((gaps.gaps_over_4 > 0).sum()), "; over 7 days:", int((gaps.max_gap > 7).sum()))
print(gaps[gaps.max_gap > 7][["nickname", "lab", "first", "p1_date", "max_gap"]].to_string(index=False))
late = gaps[gaps.first_biased.notna() & (gaps.first_biased < gaps.p1_date)]
print("\\nmice whose recomputed P1 falls after their first biased session:", len(late), "of", len(gaps))
print(late[["nickname", "lab", "first_biased", "p1_date", "p1_level"]].to_string(index=False))
allp = ST[ST.p1_date.notna()].copy()
allp["first_biased"] = allp.subject_id.map(summ[summ.task == "biased"].groupby("subject_id").date.min())
print("all mice with a P1 in the dataset:", len(allp), "; P1 after the first biased session:", int((allp.first_biased < allp.p1_date).sum()),
      "(complete history", int((allp.first_biased < allp.p1_date)[allp.complete].sum()), ")")
print("\\nper-mouse P1 dates (main reading, complete history):")
print(gaps.groupby("lab").apply(lambda g: ", ".join(f"{n} {d}" for n, d in zip(g.nickname, g.p1_date))).to_string())
''')
PYEOF
cd $TMPDIR && python ed.py e1.py && echo ok
```

```
Exit code 1
Traceback (most recent call last):
  File "/tmp/claude-1001/ed.py", line 13, in <module>
    exec(open(sys.argv[1]).read())
    ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "<string>", line 10, in <module>
  File "/tmp/claude-1001/ed.py", line 12, in rep
    s = src(i); assert old in s, (i, old[:60]); setsrc(i, s.replace(old, new))
                       ^^^^^^^^
AssertionError: (8, 'print("subject ids:", ses.set_index("session_id").loc[[a, b]')
```

**Agent calls Bash**

```bash
cd $TMPDIR && python - <<'EOF'
s = open("e1.py").read()
s = s.replace('''DUPLICATES = set(dup.index)  # one recording under two mice: both copies are left out below\\n\',''', '''DUPLICATES = set(dup.index)  # one recording under two mice: both copies are left out below\',''')
s = s.replace('rep(i - 0, "", "")\n', '')
s = s.replace("""left out:", [sm.loc[c, "nickname"] + " " + c for c in DUPLICATES], "; kept:", [sm.loc[c, "nickname"] + " " + c for c in set(dup.index) - DUPLICATES])
''')""", """left out:", [sm.loc[c, "nickname"] + " " + c for c in DUPLICATES], "; kept:", [sm.loc[c, "nickname"] + " " + c for c in set(dup.index) - DUPLICATES])''')""")
open("e1.py","w").write(s)
EOF
python ed.py e1.py && echo ok
```

```
ok
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cat > $TMPDIR/e2.py <<'PYEOF'
i = find("def perf_by_day(")
rep(i, '''def perf_by_day(mice, only_basic=False, min_trials=100, filt=True):
    """Easy-trial performance per mouse and kept day (days with more than 100 trials), median
    filtered over 3 kept days (pandas rolling, centred: a standard choice), the training day
    counted from 0 at the mouse's first kept day, and cumulative trials (supp_figure2_performance_trials.py)."""
    x = t[t.subject_id.isin(mice)]
    if only_basic:
        x = x[x.task == "training"]
    e = x[x.abs_contrast >= 50].groupby(["subject_id", "date"]).correct.mean() * 100
    n = x.groupby(["subject_id", "date"]).size()
    d = pd.DataFrame({"perf": e, "n": n}).reset_index()
    d = d[d.n > min_trials].sort_values(["subject_id", "date"])
    d["day"] = d.groupby("subject_id").cumcount()
    d["perf_f"] = d.groupby("subject_id").perf.transform(lambda v: v.rolling(3, center=True, min_periods=1).median()) if filt else d.perf
    d["cum_trials"] = d.groupby("subject_id").n.cumsum()
    return d
''', '''def medfilt3(v, how):
    """Median filter over 3 kept days of one mouse's series. "medfilt": scipy.signal.medfilt with
    kernel 3, as the code (figure2af and supp_figure2, `medfilt(perf, kernel_size=3)`), which pads
    the ends with zeros; "rolling": pandas centred rolling median, min_periods 1 (variant)."""
    from scipy.signal import medfilt
    if how == "medfilt":
        return pd.Series(medfilt(v.to_numpy(float), kernel_size=3), index=v.index)
    return v.rolling(3, center=True, min_periods=1).median()


def perf_by_day(mice, only_basic=False, min_trials=100, filt="medfilt", count="code"):
    """Easy-trial performance per mouse and kept day (days with more than 100 trials, all
    protocols), median filtered over 3 kept days (filt: "medfilt", "rolling" or None), and
    cumulative trials (supp_figure2_performance_trials.py). count: "code", the pipeline's training
    day (every date with a session counts) minus its smallest value over the mouse's kept days, as
    both scripts do (`group['training_day'] - group['training_day'].min()` after the 100-trial
    filter); "kept", days recounted over the kept days only (variant). only_basic keeps the
    basic-task (50:50) days after the count and before the filter (figure2af's prob_left == 0.5)."""
    x = t[t.subject_id.isin(mice)]
    e = x[x.abs_contrast >= 50].groupby(["subject_id", "date"]).correct.mean() * 100
    n = x.groupby(["subject_id", "date"]).size()
    basic = x.groupby(["subject_id", "date"]).task.agg(lambda v: (v == "training").all())
    d = pd.DataFrame({"perf": e, "n": n, "basic": basic}).reset_index()
    d = d[d.n > min_trials].merge(days[["subject_id", "date", "training_day"]]).sort_values(["subject_id", "date"])
    d["day"] = d.training_day - d.groupby("subject_id").training_day.transform("min") if count == "code" else d.groupby("subject_id").cumcount()
    if only_basic:
        d = d[d.basic]
    d["perf_f"] = d.groupby("subject_id").perf.transform(lambda v: medfilt3(v, filt)) if filt else d.perf
    d["cum_trials"] = d.groupby("subject_id").n.cumsum()
    return d
''')
rep(i, '''print("variant, mean over mice of cumulative trials at the first day above 80%%: %.0f (n = %d)" % (first80.mean(), len(first80)))''',
'''print("variant, mean over mice of cumulative trials at the first day above 80%%: %.0f (n = %d)" % (first80.mean(), len(first80)))
for name, kw in [("pandas rolling median", dict(filt="rolling")), ("days recounted over kept days", dict(count="kept"))]:
    a = perf_by_day(P1_MICE, **kw).groupby("day").agg(perf=("perf_f", "mean"), cum=("cum_trials", "mean"))
    print("variant, %s: smallest mean cumulative trials among days with mean performance > 80%%: %.0f" % (name, a[a.perf > 80].cum.min()))''')

# fig2bc: code's medfilt and day origin
i = find("fits = pd.DataFrame(fits).sort_values")
rep(i, '''x = x.merge(days[["subject_id", "date", "training_day"]], on=["subject_id", "date"])''',
'''x = x.merge(days[["subject_id", "date", "training_day"]], on=["subject_id", "date"])
# day 0 is the mouse's first day with more than 100 trials, any protocol (figure2af re-zeroes after that filter)
kept = days[days.subject_id.isin(P1_MICE) & (days.n_trials > 100)]
x["training_day"] = x.training_day - x.subject_id.map(kept.groupby("subject_id").training_day.min())''')
rep(i, '''for v in ["bias", "threshold"]:
    fits[v + "_f"] = fits.groupby("subject_id")[v].transform(lambda s: s.rolling(3, center=True, min_periods=1).median())''',
'''for v in ["bias", "threshold"]:
    fits[v + "_f"] = fits.groupby("subject_id")[v].transform(lambda s: medfilt3(s, "medfilt"))    # the code's
    fits[v + "_r"] = fits.groupby("subject_id")[v].transform(lambda s: medfilt3(s, "rolling"))    # variant
fits.loc[fits.n_sc < 6, "threshold_f"] = np.nan   # the code sets these to NaN again after the filter''')
rep(i, '''for filt in ["_f", ""]:''', '''for filt in ["_f", "", "_r"]:''')
rep(i, '''rows.append(dict(filter="median 3" if filt else "none",''', '''rows.append(dict(filter={"_f": "1 medfilt 3 (code)", "": "2 none", "_r": "1 rolling median 3 (variant)"}[filt],''')
i = find("claim:fig2-abs-bias-threshold-during-training", 0)
i = [k for k, c in enumerate(C) if c["metadata"].get("tags") == ["claim:fig2-abs-bias-threshold-during-training"]][0]
rep(i, '''for filt in ["_f", ""]:''', '''for filt in ["_f", "", "_r"]:''')
s = src(i).replace('filter="median 3" if filt else "none"', 'filter={"_f": "medfilt 3 (code)", "": "none", "_r": "rolling median 3 (variant)"}[filt]')
setsrc(i, s)

# fig2s2: code's day count and filter, with the variants
i = [k for k, c in enumerate(C) if c["metadata"].get("tags") == ["claim:fig2s2-variability-decreases"]][0]
rep(i, '''for name, d in [("1 all protocols, filtered", perf_by_day(P1_MICE)),
                ("2 50:50 days only, filtered", perf_by_day(P1_MICE, only_basic=True))]:''',
'''for name, d in [("1 all protocols, filtered", perf_by_day(P1_MICE)),
                ("2 50:50 days only, filtered", perf_by_day(P1_MICE, only_basic=True)),
                ("1 variant: rolling median", perf_by_day(P1_MICE, filt="rolling")),
                ("1 variant: days recounted over kept days", perf_by_day(P1_MICE, count="kept")),
                ("2 variant: rolling median", perf_by_day(P1_MICE, only_basic=True, filt="rolling")),
                ("2 variant: days recounted over kept 50:50 days", perf_by_day(P1_MICE, only_basic=True, filt="rolling", count="kept"))]:''')
rep(i, '''d3 = perf_by_day(P1_MICE, filt=False)''', '''d3 = perf_by_day(P1_MICE, filt=None)''')
rep(i, '''print(pd.DataFrame(rows).round(2).to_string(index=False))''', '''print(pd.DataFrame(rows).round(2).to_string(index=False))
print("mice with a kept day 40 under reading 2:", int((perf_by_day(P1_MICE, only_basic=True).day == 40).sum()), "; with any kept day >= 40:",
      int(perf_by_day(P1_MICE, only_basic=True).query("day >= 40").subject_id.nunique()))''')

# early sessions: unfiltered, day count kept (identical with min_trials=0)
i = find("first5 = perf_by_day(P1_MICE, min_trials=0, filt=False)")
rep(i, "first5 = perf_by_day(P1_MICE, min_trials=0, filt=False)", 'first5 = perf_by_day(P1_MICE, min_trials=0, filt=None, count="kept")')
PYEOF
cd $TMPDIR && python ed.py e2.py && echo ok
```

```
Exit code 1
Traceback (most recent call last):
  File "/tmp/claude-1001/ed.py", line 13, in <module>
    exec(open(sys.argv[1]).read())
    ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "<string>", line 69, in <module>
  File "/tmp/claude-1001/ed.py", line 9, in find
    assert len(hits) >= 1, sub
           ^^^^^^^^^^^^^^
AssertionError: claim:fig2-abs-bias-threshold-during-training
```

**Agent calls Bash**

```bash
cd $TMPDIR && sed -i '/^i = find("claim:fig2-abs-bias-threshold-during-training", 0)$/d' e2.py && python ed.py e2.py && echo ok
```

```
ok
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cat > $TMPDIR/e3.py <<'PYEOF'
i = find("def perf_by_day(")
rep(i, '''    d["day"] = d.training_day''', '''    if only_basic and count == "kept":
        d = d[d.basic]
    d["day"] = d.training_day''')
rep(i, '''"kept", days recounted over the kept days only (variant).''', '''"kept", days recounted over the kept days only (over the kept 50:50 days with only_basic; variant).''')
i = [k for k, c in enumerate(C) if c["metadata"].get("tags") == ["claim:fig2s2-variability-decreases"]][0]
rep(i, '''("2 variant: days recounted over kept 50:50 days", perf_by_day''', '''("2 variant: rolling median, days recounted over 50:50 days", perf_by_day''')
PYEOF
cd $TMPDIR && python ed.py e3.py && echo ok
```

```
ok
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cat > $TMPDIR/e4.py <<'PYEOF'
# S1: who drops out, and missing stimulus onsets (verifier B8, C)
i = find("M1v = M1.copy()")
rep(i, '''M1 = M1[M1.subject_id.isin(complete)]    # main: complete-history mice''',
'''M1 = M1[M1.subject_id.isin(complete)]    # main: complete-history mice
gone = sorted(set(STc_p1 := ST[ST.complete & ST.p1_session.notna()].subject_id) - set(M1.subject_id))
print("complete-history mice with a P1 but no basic-task trials in S1:", len(gone))
for sid in gone:
    r = ST.set_index("subject_id").loc[sid]
    print("  ", sid_info.nickname[sid], r.lab_number, "P1", r.p1_date, "protocols of its S1 days:",
          sorted(set(summ[(summ.subject_id == sid) & summ.date.isin(S1_dates.get(sid, set()))].task.dropna())))
s1c = S1[S1.subject_id.isin(M1.subject_id) & ~S1.noresp]
print("\\nS1 trials with a response (complete history): %d; without a stimulus onset time: %d"
      % (len(s1c), s1c.stimOn_times.isna().sum()))
print("missing stimOn by lab (fraction of trials with a response):", s1c.groupby("lab_number").stimOn_times.apply(lambda v: round(v.isna().mean(), 4)).to_dict())
print("mice with more than 10% missing:", int((s1c.groupby("subject_id").stimOn_times.apply(lambda v: v.isna().mean()) > 0.1).sum()))
print("all trials of the dataset without stimOn, by lab:", t.groupby("lab_number").stimOn_times.apply(lambda v: round(v.isna().mean(), 4)).to_dict())''')

# consistency: the code's variance (pandas, ddof 1) and "above" (verifier B3)
i = find("def consistency_p(")
rep(i, '''def consistency_p(frac, labs, rng, n_shuffle=10000):
    """frac: mice x conditions. Per lab, variance across mice per condition, its mean over
    conditions, inverse; mean over labs. p = fraction of label shuffles at or above the data."""''',
'''def consistency_p(frac, labs, rng, n_shuffle=10000):
    """frac: mice x conditions. Per lab, variance across mice per condition (pandas' var, ddof 1,
    as the code's choicedat.var), its mean over conditions, inverse; mean over labs. p = fraction
    of label shuffles above the data (code: np.mean(shuffled > data))."""''')
rep(i, '''        return np.mean([1 / np.nanmean(np.nanvar(frac[lb == l], axis=0)) for l in u])''',
'''        return np.mean([1 / np.nanmean(np.nanvar(frac[lb == l], axis=0, ddof=1)) for l in u])''')
rep(i, '''    return obs, null, np.mean(null >= obs)''', '''    return obs, null, np.mean(null > obs)''')

i = [k for k, c in enumerate(C) if c["metadata"].get("tags") == ["claim:fig3s1bc-choice-consistency-full"]][0]
setsrc(i, '''seed = seed_of("fig3s1bc-choice-consistency-full")
# (b) per signed contrast and block. The code (suppfig_choicevariability_withinacrosslabs.py,
# choice_variability_full) pivots on every probabilityLeft of the biased sessions, the 50:50 block
# at their start included; the legend says "each stimulus and prior block". Main: all three
# blocks; variant: 20:80 and 80:20 only.
for name, S2x in [("all blocks (code)", S2), ("20:80 and 80:20 only (variant)", S2[S2.prob_left.isin([0.2, 0.8])])]:
    frb = frac_right(S2x, ["prob_left", "signed_contrast"])
    labs2 = frb.index.map(sid_info.lab_number)
    rb = [consistency_p(frb.values, labs2, np.random.default_rng(seed + o)) for o in [0, 1000, 2000, 3000, 4000]]
    print("(b) choices by contrast and block, %s: mice %d, conditions %d, consistency %.2f, null mean %.2f, p = %.4f (five seeds %.4f to %.4f)"
          % (name, len(frb), frb.shape[1], rb[0][0], rb[0][1].mean(), rb[0][2], min(x[2] for x in rb), max(x[2] for x in rb)))
S2b = S2[S2.prob_left.isin([0.2, 0.8])]
shift = frac_right(S2b[S2b.prob_left == 0.2], ["signed_contrast"]) - frac_right(S2b[S2b.prob_left == 0.8], ["signed_contrast"])
rc = [consistency_p(shift.values, shift.index.map(sid_info.lab_number), np.random.default_rng(seed + 1 + o)) for o in [0, 1000, 2000, 3000, 4000]]
print("(c) bias shift by contrast: mice %d, consistency %.2f, null mean %.2f, p = %.4f (five seeds %.4f to %.4f)"
      % (len(shift), rc[0][0], rc[0][1].mean(), rc[0][2], min(x[2] for x in rc), max(x[2] for x in rc)))
print("trials of S2 by block:", S2.prob_left.value_counts().sort_index().to_dict())
print("expected both p >= 0.05 (paper 0.25 and 0.31)")
''')

# fig3s3: run it (verifier B2)
i = [k for k, c in enumerate(C) if c["metadata"].get("tags") == ["claim:fig3s3-other-classifiers"]][0]
setsrc(i, '''import time
SEED3 = seed_of("fig3s3-other-classifiers")
# Subsamples: Logistic Regression 1000 under the claim's seed and 100 under each other seed; Random
# Forest 100 and 25. The rule (2.5th percentile against the null mean) is the same as with 2000.
N3 = {"lr": (1000, 100), "rf": (100, 25)}
for name, label in [("lr", "Logistic Regression"), ("rf", "Random Forest")]:
    t0 = time.time()
    res = {off: ib.lab_classifier_parallel(M1[F1].values, M1.lab_number.values, N_MICE, N3[name][0 if off == 0 else 1], SEED3 + off, name)
           for off in [0, 1000, 2000, 3000, 4000]}
    acc, null = res[0]
    print(f"{label}: {N_MICE} mice per lab, {len(acc)} subsamples; accuracy mean {acc.mean():.3f} +- {acc.std():.3f}, 2.5th pct {np.percentile(acc, 2.5):.3f}; "
          f"null mean {null.mean():.3f}; above chance: {np.percentile(acc, 2.5) > null.mean()}")
    print("   other four seeds (%d subsamples each): accuracy mean %.3f to %.3f; 2.5th pct %.3f to %.3f; null mean %.3f to %.3f; above chance %s; %.0f s"
          % (N3[name][1], min(res[o][0].mean() for o in res if o), max(res[o][0].mean() for o in res if o),
             min(np.percentile(res[o][0], 2.5) for o in res if o), max(np.percentile(res[o][0], 2.5) for o in res if o),
             min(res[o][1].mean() for o in res if o), max(res[o][1].mean() for o in res if o),
             sorted({bool(np.percentile(res[o][0], 2.5) > res[o][1].mean()) for o in res if o}), time.time() - t0))
print("reproduced when neither is above chance")
''')
k = i - 1
rep(k, '''Blocked, `too_large`. The cell below times a few subsamples of each classifier and estimates the
whole: 2000 subsamples under each of the five seeds the protocol asks for.''',
'''As fig3f-classifier-chance-basic, with the code's classifiers. 2000 subsamples under five seeds
would take hours, so fewer are drawn (printed below); the 2.5th-percentile rule is the same.''')
PYEOF
cd $TMPDIR && python ed.py e4.py && echo ok
```

```
ok
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cat > $TMPDIR/e5.py <<'PYEOF'
i = find("gone = sorted(set(STc_p1 := ")
rep(i, "gone = sorted(set(STc_p1 := ST[ST.complete & ST.p1_session.notna()].subject_id) - set(M1.subject_id))",
       "gone = sorted(set(ST[ST.complete & ST.p1_session.notna()].subject_id) - set(M1.subject_id))")

i = [k for k, c in enumerate(C) if c["metadata"].get("tags") == ["claim:fig3s5-first-full-sessions"]][0]
rep(i, '''print("expected all seven p >= 0.05 and the classifier not above chance")''',
'''print("expected all seven p >= 0.05 and the classifier not above chance")

# Variants the criterion names (verifier B5). The code's P1b: the first biased session with status
# trained_1b, read as the first biased session at or after the first session meeting the 1b
# criteria (header, "First full-task session"; 1b criteria from any date).
st1b = ib.training_status(summ, t, rule_1b_after=dt.date(2000, 1, 1))
start_1b = st1b.set_index("subject_id").p1_session.dropna().map(summ.set_index("session_id").startdt)
p1b_code = {}
for sid, t1 in start_1b.items():
    if sid not in complete:
        continue
    g = summ[(summ.subject_id == sid) & (summ.task == "biased") & (summ.startdt >= t1)].sort_values("startdt")
    if len(g):
        p1b_code[sid] = g.date.iloc[0]
print("\\ncode's P1b found for", len(p1b_code), "complete-history mice (main P1b:", len(p1b), "); same date for",
      sum(p1b_code.get(s) == d for s, d in p1b.items()))


def biased_days(p1b_dates, lo, hi):
    """Biased sessions of each mouse on training days lo to hi around its P1b day."""
    out = {}
    for sid, d0 in p1b_dates.items():
        dd = days[days.subject_id == sid]
        k = dd.training_day[dd.date == d0].iloc[0]
        out[sid] = set(dd.date[(dd.training_day >= k + lo) & (dd.training_day <= k + hi)])
    return ib.select_trials(t, out, task="biased")


def first3_of(p1b_dates):
    ids = []
    for sid, d0 in p1b_dates.items():
        g = summ[(summ.subject_id == sid) & (summ.task == "biased") & (summ.date >= d0)].sort_values("startdt")
        ids += list(g.session_id.iloc[:3])
    return t[t.session_id.isin(ids)]


rows = []
VAR5 = {"main P1b, days 1 to 3 after (code variability script)": biased_days(p1b, 1, 3),
        "code P1b, first three biased sessions": first3_of(p1b_code),
        "code P1b, days 1 to 3 after (code variability script)": biased_days(p1b_code, 1, 3),
        "main P1b, days -1 to 3 (code classifier script)": biased_days(p1b, -1, 3),
        "code P1b, days -1 to 3 (code classifier script)": biased_days(p1b_code, -1, 3)}
for name, S5x in VAR5.items():
    M5x = block_fits(S5x)
    rx = lab_tests(M5x, V7, named="kruskal")
    rows.append(dict(sessions=name, mice=len(M5x), **{v: p for v, p in zip(rx.variable, rx.p)},
                     n_below_05=int((rx.p < 0.05).sum()), holm_sidak_min=multipletests(rx.p.values)[1].min()))
print(pd.DataFrame(rows).round(4).to_string(index=False))
for name in ["main P1b, days -1 to 3 (code classifier script)", "code P1b, days -1 to 3 (code classifier script)"]:
    M5x = block_fits(VAR5[name]).dropna(subset=V7)
    print(name + ":")
    classify_claim("fig3s5-first-full-sessions", M5x[V7].values, M5x.lab_number.values, n_mice=min(N_MICE, M5x.groupby("lab_number").size().min()))''')

# history: the 100-trial contrast filter per task (verifier B7)
i = find("def history_shifts(")
rep(i, "def history_shifts(trials, by_contrast=False):", "def history_shifts(trials, by_contrast=False, filter_by_task=False):")
rep(i, '''    keep = x.groupby("signed_contrast").size()
    x = x[x.signed_contrast.isin(keep[keep >= 100].index)]''',
'''    # signed contrasts with fewer than 100 trials over all mice are dropped; the code
    # (suppfig_history_strategy.py) counts them over both tasks pooled; per task is a variant
    keep = x.groupby((["task"] if filter_by_task else []) + ["signed_contrast"]).size()
    keep = keep[keep >= 100]
    x = x[pd.MultiIndex.from_frame(x[["task", "signed_contrast"]]).isin(keep.index)] if filter_by_task else x[x.signed_contrast.isin(keep.index)]''')
rep(i, '''HS = history_shifts(SH5)''', '''HS = history_shifts(SH5)
print("signed contrasts with fewer than 100 trials, by task:", {k: sorted(v[v < 100].index.tolist()) for k, v in SH5.groupby("task").signed_contrast.value_counts().groupby(level=0)} if False else
      SH5.groupby(["task", "signed_contrast"]).size().loc[lambda v: v < 100].to_dict())
HSt = history_shifts(SH5, filter_by_task=True)''')
i = [k for k, c in enumerate(C) if c["metadata"].get("tags") == ["claim:fig5s1b-win-stay-lose-switch"]][0]
rep(i, '''print("reproduced when''', '''for task, g in HSt.groupby("task"):
    g = g.dropna(subset=["corr_rew", "corr_err"])
    print(f"variant, contrast filter per task, {task}: n = {len(g)}; both conditions in {((g.corr_rew > 0) & (g.corr_err < 0)).mean():.2f}")
print("reproduced when''')
PYEOF
cd $TMPDIR && python ed.py e5.py && echo ok
```

```
ok
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cat > $TMPDIR/e6.py <<'PYEOF'
i = find("HSt = history_shifts(SH5, filter_by_task=True)")
rep(i, '''print("signed contrasts with fewer than 100 trials, by task:", {k: sorted(v[v < 100].index.tolist()) for k, v in SH5.groupby("task").signed_contrast.value_counts().groupby(level=0)} if False else
      SH5.groupby(["task", "signed_contrast"]).size().loc[lambda v: v < 100].to_dict())''',
'''print("signed contrasts with fewer than 100 trials, by task (task, contrast): trials:", SH5.groupby(["task", "signed_contrast"]).size().loc[lambda v: v < 100].to_dict())''')
PYEOF
cd $TMPDIR && python ed.py e6.py && echo ok; date -u
```

```
ok
Sat Dec 12 05:13:51 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd entries/ibl-2021 && python -c "
import json;nb=json.load(open('ibl_2021.ipynb'))
for i,c in enumerate(nb['cells']):
  if c['cell_type']=='code': print(i, c['metadata'].get('tags',''), ''.join(c['source'])[:50].replace(chr(10),' '))
"
```

```
1  import zlib import datetime as dt import warnings 
3  assets = ib.list_assets() ses_raw, tr = ib.load_se
4 ['sanity'] print("subjects:", ses.subject_id.nunique(), " ses
6 ['sanity'] d = t[t.abs_contrast >= 50] print("easy trials: ri
8 ['finding-duplicate-session'] key = ["choice", "contrastLeft", "contrastRight", 
9 ['finding-history-truncated'] first = summ.sort_values("startdt").groupby("subje
10 ['finding-stop-time-outliers'] last_stop = tr.groupby("session_id").stop_time.max
11 ['finding-no-training-status'] print("trials table columns:", list(tr.columns.dro
12 ['finding-start-time-local'] print("session_start_time strings:", ses.start.hea
13 ['finding-probabilityleft-training'] x = tr.merge(ses[["session_id", "task"]]) x = x[x.
14  summ = summ[~summ.session_id.isin(DUPLICATES)].cop
16  status = {     "main": ib.training_status(summ, t)
18  x = ST[ST.complete & ST.p1_date.notna()] gaps = []
20 ['claim:cohort-counts'] rows = [] for k, st in status.items():     for sel
24 ['claim:fig2g-days-to-proficiency'] def time_to(st, which="p1"):     """Per complete-h
27 ['claim:fig2g-days-differ-across-labs'] x = TT["main"] for r in "AB":     v = f"days_{r}" 
30 ['claim:fig2s1-trials-to-proficiency'] rows = [] for k, x in TT.items():     for r in "AB
33 ['claim:fig2h-proportion-learned-40-days'] from lifelines import KaplanMeierFitter   def km_t
37 ['claim:fig2bc-threshold-bias-iqr'] x = t[t.subject_id.isin(P1_MICE) & (t.task == "tra
40 ['claim:fig2-abs-bias-threshold-during-training'] rows = [] for filt in ["_f", "", "_r"]:     for la
[... 37 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && timeout 3000 dev/bin/python dev.py entries/ibl-2021/ibl_2021.ipynb 0 79 save > run1.txt 2>&1; tail -5 run1.txt; grep -n "^\[" run1.txt | awk '{print}' | tr '\n' ' '; date -u
```

```
Lab 6   35.0   40.1    0.0    0.0    0.0   24.9    0.0
Lab 7    0.0    0.0    0.0    0.0    0.0    0.0  100.0
mean off-diagonal confusion within a time zone 0.346, across time zones 0.000
[1.6 s]
saved 130
3:[0.7 s] 6:[1.8 s] 69:[1.5 s] 87:[0.3 s] 113:[0.9 s] 120:[0.0 s] 134:[0.2 s] 140:[0.0 s] 146:[0.0 s] 152:[0.8 s] 158:[1.2 s] 163:[235.6 s] 206:[0.2 s] 228:[0.0 s] 249:[0.1 s] 258:[0.0 s] 273:[3.1 s] 281:[0.5 s] 293:[42.4 s] 311:[0.0 s] 342:[9.5 s] 368:[106.1 s] 391:[3.9 s] 397:[0.0 s] 414:[0.0 s] 449:[0.1 s] 478:[0.0 s] 486:[0.0 s] 500:[0.2 s] 515:[18.8 s] 521:[1.5 s] 539:[0.0 s] 553:[1.6 s] Sat Dec 12 05:21:23 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && sed -n 1,400p run1.txt | grep -v "^\s*$" | sed -n 60,330p
```

```
[1.5 s]
===== cell 6 ['sanity']
easy trials: rightward choice after right stimulus 0.690, after left stimulus 0.288
response before stimulus onset: 0.0004 of trials with both times
goCue minus stimOn (s): median 0.0297
session start hour, as the files give it (labelled +00:00), by lab:
                min   25%   50%    75%   max
lab                                         
angelakilab     8.0  10.0  11.0  13.00  17.0
churchlandlab   8.0   9.0  11.0  13.00  19.0
cortexlab       9.0  10.0  11.0  13.25  21.0
danlab          9.0  10.0  11.0  11.00  16.0
hoferlab        8.0  10.0  12.0  13.00  19.0
mainenlab       9.0  12.0  14.0  15.00  19.0
mrsicflogellab  9.0  10.0  13.0  14.00  17.0
wittenlab       9.0  10.0  11.0  13.00  23.0
zadorlab        7.0  13.0  15.0  17.00  21.0
[0.3 s]
===== cell 8 ['finding-duplicate-session']
                                      nickname            lab                      start                              protocol  n_trials_file          hash
[... 252 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import yaml
d=yaml.safe_load(open('claims/ibl-2021.yaml'))
for c in d['claims']:
    if c['id'] in ['fig2-abs-bias-threshold-during-training','fig2g-days-to-proficiency','fig2s1-trials-to-proficiency']:
        print(c['id'], c['criterion'], c.get('expected'),'\n')
EOF
sed -n 330,420p $TMPDIR/run1.txt | grep -v "^\s*$" | head -5; sed -n 330,800p $TMPDIR/run1.txt | grep -n "cell 49"
```

```
fig2g-days-to-proficiency Per mouse, the number of training days (days with a session in the per-day summary the code reads) up to P1 (code figure2g_time_to_trained.py). The code's query branch counts days up to and including the P1 day, its CSV branch days before it; both readings are run. Mean and s.d. over the 140 mice (or those the dataset holds), and the minimum and maximum. [{'quantity': 'mean days to basic proficiency', 'value': 18.4, 'tolerance': 1.84, 'unit': 'days'}, {'quantity': 's.d. of days to basic proficiency', 'value': 13.0, 'tolerance': 1.3, 'unit': 'days'}, {'quantity': 'fastest mouse', 'value': 3, 'tolerance': 0.3, 'unit': 'days'}, {'quantity': 'slowest mouse', 'value': 59, 'tolerance': 5.9, 'unit': 'days'}] 

fig2s1-trials-to-proficiency Per mouse, the summed trial counts of the training days counted in fig2g-days-to-proficiency (code figure2g_time_to_trained.py), under both of its readings. The 7.4 thousand trials is printed by supp_figure2_performance_trials.py, and its method is followed. The 140 proficient mice, sessions (training days) with more than 100 trials, each mouse's easy-trial performance median-filtered over 3 sessions, training day counted from 0 at the mouse's first kept session, cumulative trials per mouse summed over its kept sessions; per training day, the mean over mice of performance and of cumulative trials; the value is the smallest mean cumulative trial count among training days whose mean performance exceeds 80%. Variant, shown only: the mean over mice of each mouse's cumulative trials at its first session above 80% correct on easy trials. [{'quantity': 'mean trials to basic proficiency', 'value': 10800, 'tolerance': 1080, 'unit': 'trials'}, {'quantity': 's.d. of trials to basic proficiency', 'value': 8600, 'tolerance': 860, 'unit': 'trials'}, {'quantity': 'fastest mouse', 'value': 1000, 'tolerance': 100, 'unit': 'trials'}, {'quantity': 'slowest mouse', 'value': 43000, 'tolerance': 4300, 'unit': 'trials'}, {'quantity': '
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 360,800p $TMPDIR/run1.txt | grep -v "^\s*$" | grep -v "^Lab\|^lab_number\|^ *[0-9.]* *$" | head -150
```

```
days_A    a diffs  A four quartiles         0.286  0.429   0.317  0.366            0.316  0.389         0.048  0.095
                   B bottom vs rest         0.238  0.286     NaN    NaN            0.357  0.500         0.000  0.048
          b perfs  A four quartiles         0.524  0.619   0.439  0.476            0.458  0.542         0.048  0.095
                   B bottom vs rest         0.381  0.476     NaN    NaN            0.562  0.625         0.000  0.000
trials_A  a diffs  A four quartiles         0.381  0.429   0.232  0.280            0.296  0.346         0.095  0.190
                   B bottom vs rest         0.238  0.286     NaN    NaN            0.333  0.462         0.000  0.048
          b perfs  A four quartiles         0.381  0.524   0.402  0.439            0.308  0.393         0.095  0.143
                   B bottom vs rest         0.190  0.238     NaN    NaN            0.235  0.385         0.048  0.095
[106.1 s]
===== cell 49 
S1: mice 92 ; sessions per mouse {3: 81, 2: 7, 4: 2, 1: 2}
dropped for no valid trial duration: 0
mice with P1 and no basic-task session in S1 (their P1 falls in the full task, history cut): 21
complete-history mice with a P1 but no basic-task trials in S1: 2
   CSH_ZAD_011 Lab 3 P1 2020-02-24 protocols of its S1 days: ['biased']
   SWC_014 Lab 6 P1 2019-09-26 protocols of its S1 days: ['biased']
S1 trials with a response (complete history): 167118; without a stimulus onset time: 2788
missing stimOn by lab (fraction of trials with a response): {'Lab 1': 0.0025, 'Lab 2': 0.0053, 'Lab 3': 0.0009, 'Lab 4': 0.1491, 'Lab 5': 0.0012, 'Lab 6': 0.0002, 'Lab 7': 0.0033}
mice with more than 10% missing: 1
all trials of the dataset without stimOn, by lab: {'Lab 1': 0.0273, 'Lab 2': 0.1473, 'Lab 3': 0.0425, 'Lab 4': 0.0928, 'Lab 5': 0.0108, 'Lab 6': 0.0649, 'Lab 7': 0.0038}
[... 130 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/paper-behavior-*/ && grep -n "rt_median\|rt_std\|reaction_time" "figure3cde_variability_over_labs_basic_&_suppfig3-2.py" | head -20
```

```
53:                                'threshold', 'bias', 'reaction_time',
69:    reaction_time = trials['rt'].median()*1000
83:    learned.loc[i, 'reaction_time'] = reaction_time
91:learned = learned[learned['reaction_time'].notnull()]
98:float_fields = ['perf_easy', 'reaction_time', 'threshold',
106:for i, var in enumerate(['perf_easy', 'reaction_time', 'n_trials', 'threshold', 'bias', 'trials_per_minute']):
141:        stats.normaltest(learned['reaction_time'])[1] < 0.05):
143:    correlation_coef, correlation_p = stats.spearmanr(learned['reaction_time'],
146:        stats.normaltest(learned['reaction_time'])[1] > 0.05):
148:    correlation_coef, correlation_p = stats.pearsonr(learned['reaction_time'],
164:vars = ['n_trials', 'perf_easy',  'threshold', 'bias', 'reaction_time', 'trials_per_minute']
200:rt_median = learned['reaction_time'].median()
201:rt_std = learned['reaction_time'].std()
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && timeout 3000 dev/bin/python dev.py entries/ibl-2021/ibl_2021.ipynb 79 200 > run2.txt 2>&1; grep -v "^\s*$" run2.txt | grep -v -i "warn" | head -300; date -u
```

```
===== cell 80 ['claim:fig3s3-other-classifiers']
Traceback (most recent call last):
  File "/tmp/claude-1001/dev.py", line 22, in <module>
    exec(compile(src, f"cell{i}", "exec"), g)
    ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "cell80", line 2, in <module>
NameError: name 'seed_of' is not defined
Sat Dec 12 05:21:58 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && python - <<'EOF'
s = open("dev.py").read()
s = s.replace('''for i, c in enumerate(nb["cells"]):
    if i < start''', '''import ast
if start > 0:
    for i, c in enumerate(nb["cells"][:start]):
        if c["cell_type"] != "code":
            continue
        tree = ast.parse("".join(c["source"]))
        defs = [n for n in tree.body if isinstance(n, (ast.FunctionDef, ast.Import, ast.ImportFrom))]
        exec(compile(ast.Module(body=defs, type_ignores=[]), f"defs{i}", "exec"), g)
for i, c in enumerate(nb["cells"]):
    if i < start''')
open("dev.py","w").write(s)
EOF
timeout 3000 dev/bin/python dev.py entries/ibl-2021/ibl_2021.ipynb 79 200 > run2.txt 2>&1; grep -v "^\s*$" run2.txt | grep -v -i "warn" | head -300; date -u
```

```
===== cell 80 ['claim:fig3s3-other-classifiers']
Logistic Regression: 5 mice per lab, 1000 subsamples; accuracy mean 0.077 +- 0.055, 2.5th pct 0.000; null mean 0.068; above chance: False
   other four seeds (100 subsamples each): accuracy mean 0.069 to 0.084; 2.5th pct 0.000 to 0.000; null mean 0.068 to 0.074; above chance [False]; 335 s
Random Forest: 5 mice per lab, 100 subsamples; accuracy mean 0.125 +- 0.062, 2.5th pct 0.029; null mean 0.110; above chance: False
   other four seeds (25 subsamples each): accuracy mean 0.119 to 0.139; 2.5th pct 0.029 to 0.046; null mean 0.105 to 0.112; above chance [False]; 413 s
reproduced when neither is above chance
[747.5 s]
===== cell 83 
[0.0 s]
===== cell 85 ['claim:fig3s1a-choice-consistency-basic']
S1, mice 80, contrasts [-100.0, -25.0, -12.5, -6.25, 0.0, 6.25, 12.5, 25.0, 100.0]: consistency 55.09, null mean 55.45, p = 0.4415; p over five seeds 0.4379 to 0.4555
variant, P1 day and the two days after (code): mice 76, p = 0.5141
expected p >= 0.05 (paper 0.73)
[13.1 s]
===== cell 88 ['claim:fig3s1bc-choice-consistency-full']
(b) choices by contrast and block, all blocks (code): mice 61, conditions 27, consistency 93.36, null mean 81.20, p = 0.0338 (five seeds 0.0335 to 0.0390)
(b) choices by contrast and block, 20:80 and 80:20 only (variant): mice 61, conditions 18, consistency 128.65, null mean 107.10, p = 0.0238 (five seeds 0.0235 to 0.0255)
(c) bias shift by contrast: mice 61, consistency 161.68, null mean 147.19, p = 0.1406 (five seeds 0.1385 to 0.1427)
trials of S2 by block: {0.2: 69092, 0.5: 16650, 0.8: 70021}
expected both p >= 0.05 (paper 0.25 and 0.31)
[... 281 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -A12 "cell 46" $TMPDIR/run1.txt | head -16; grep -n -B2 -A3 "cell 37\b" $TMPDIR/run1.txt | head; date -u
```

```
343:===== cell 46 ['claim:early-sessions-predict-slow-learners']
344-mice with five first-day performances: 82 of 82
345-quartiles features           labels  recall_bottom  overall  precision_bottom  top_as_bottom  base_rate
346-   days_A  a diffs A four quartiles          0.286    0.317             0.316          0.048      0.256
347-   days_A  a diffs B bottom vs rest          0.238      NaN             0.357          0.000      0.256
348-   days_A  b perfs A four quartiles          0.524    0.439             0.458          0.095      0.256
349-   days_A  b perfs B bottom vs rest          0.381      NaN             0.571          0.000      0.256
350- trials_A  a diffs A four quartiles          0.429    0.280             0.321          0.143      0.256
351- trials_A  a diffs B bottom vs rest          0.238      NaN             0.333          0.048      0.256
352- trials_A  b perfs A four quartiles          0.429    0.402             0.333          0.095      0.256
353- trials_A  b perfs B bottom vs rest          0.190      NaN             0.235          0.095      0.256
354-expected accuracy 0.53 +- 0.053 (chance 0.25), top quartile classified bottom 0.07 +- 0.007
355-
280-censored mice: total training days median 20.0 ; last session on or after 2020-03-16: 25
281-[0.5 s]
282:===== cell 37 ['claim:fig2bc-threshold-bias-iqr']
283-day fits: 2050 ; with six or more signed contrasts: 1234 ; mice: 82
284-                      filter        thereafter    thr_early     thr_late   bias_early   bias_late  n_early  n_late
285-          1 medfilt 3 (code)     a: days 11-40 11.4 to 22.8 11.3 to 23.0  -4.6 to 3.7 -8.9 to 7.0      162     870
Sat Dec 12 05:42:36 UTC 2026
```

**Agent calls Bash**

```bash
grep -n -A6 "cell 77\|difference of median start" $TMPDIR/run1.txt | grep -v "^.*Lab [1-7] " | head -20
```

```
538:difference of median start hour, New York labs minus Europe labs: -1.0 h (a UTC clock would give about +5)
539-[0.0 s]
540:===== cell 77 ['claim:fig3f-positive-control']
541-fig3f-positive-control: n_mice per lab 5, 2000 subsamples; accuracy mean 0.407 +- 0.087 (s.d.), 2.5th pct 0.257; null mean 0.116; above chance: True
542-   over five seeds: accuracy mean 0.404 to 0.407; 2.5th pct 0.257 to 0.257; null mean 0.116 to 0.119; above chance [True]
543-0.001th percentile of control accuracies 0.200 (variant sig_control) against null mean 0.116
```

**Agent**

Now I'll write all the conclusion texts, header table and summary.

**Agent calls Bash**

```bash
cat > $TMPDIR/e7.py <<'PYEOF'
R = {
"cohort-counts": "**Result: not reproduced.** After leaving out the two mice outside project ibl_neuropixel_brainwide_01 (SWC_029 and SWC_030), the dataset holds 176 mice, of which 113 reach basic proficiency (P1) and 79 full proficiency (P2) under the main reading (115 and 79 when only the current session must show 0% and 6.25%; 101 and 79 when 1b replaces 1a from 2019-09-12). All three counts are below the paper's 206, 140 and 98 by more than the tolerance. Only 136 of these mice start their history at the first training stage. The dataset begins on 2019-06-11, so mice trained earlier are missing or cut (finding-history-truncated).",
"fig2g-days-to-proficiency": "**Result: partially reproduced.** Over the 82 complete-history mice reaching P1, reading B (days before the P1 day) gives a mean of 18.45 days, s.d. 10.80, a minimum of 4 and a maximum of 57. The mean and maximum are within tolerance; the s.d. (10.80 against 13.0 +- 1.3) and the minimum (4 against 3 +- 0.3) are not. Under reading A the mean is 19.45, also within tolerance, with the same s.d., a minimum of 5 and a maximum of 58. Under the current-session contrast check (variant), reading B gives 17.31, 10.26, 3 and 48. The paper has 140 mice.",
"fig2g-days-differ-across-labs": "**Result: not reproduced.** Days to proficiency do not differ across the seven labs at the paper's level: Kruskal-Wallis p = 0.05013 under both readings (0.04123 and 0.08775 under the two P1 variants; one-way ANOVA p = 0.1512), against p < 0.001. The Lab 2 interquartile range is 7.75 days, within 8 +- 0.8; Lab 6's is 5.0 days against 22. The lab groups hold 6 to 26 mice.",
"fig2s1-trials-to-proficiency": "**Result: partially reproduced.** Under reading B the mean is 10864 trials, within tolerance; the s.d. is 7188 (expected 8600 +- 860), the fastest mouse took 1687 trials (expected 1000 +- 100) and the slowest 34265 (expected 43000 +- 4300). Under reading A the mean is 11601, also within tolerance, and the s.d. 7241. The code's 80% measure gives 7301 trials, within 7400 +- 740 (7301 with the rolling median, 7348 with days recounted over kept days).",
"fig2h-proportion-learned-40-days": "**Result: reproduced.** Over the 136 complete-history mice (82 proficient, 54 censored), the Kaplan-Meier proportion proficient by training day 40 is 0.758, within 0.8 +- 0.08, and it rises to 1.000 by the last day. With mice still in training left out it is 0.825. Under the 1b-from-2019-09-12 variant it is 0.609.",
"fig2bc-threshold-bias-iqr": "**Result: not reproduced.** No reading puts all eight bounds within tolerance; at best four are. With the code's filter (scipy medfilt), the threshold range is 11.4 to 22.8 in days 1-10 and 11.3 to 23.0 in days 11-40, so it does not narrow (11.0 to 22.3 over all later days), and the upper bound for days 1-10 is outside tolerance (22.8 against 29 +- 2.9). The bias ranges differ from the paper's: -4.6 to 3.7 in days 1-10 and -8.9 to 7.0 in days 11-40. Without the filter the threshold range narrows (10.4 to 24.3, then 10.8 to 23.7), but the bias ranges are wider (-9.5 to 5.9, then -9.2 to 7.4). The pandas rolling median (variant) gives 11.4 to 25.0 and 11.4 to 23.8 for the threshold.",
"fig2-abs-bias-threshold-during-training": "**Result: reproduced.** Without the median filter (reading 2 of fig2bc), pooled values give a mean absolute bias of 9.68, within 9.8 +- 0.98, and a mean threshold after day 10 of 18.23 (days 11-40) or 17.94 (all later days), within 17.8 +- 1.78. With the code's filter the mean absolute bias is 8.40, outside tolerance, and the threshold 17.81; with the pandas rolling median they are 9.25 and 18.27. The s.d. values are lower than the paper's (8.63 against 12.1 and 9.61 against 11.7); the criterion judges the means only. The signed bias averages -1.48.",
"fig2s2-variability-decreases": "**Result: partially reproduced.** Under every reading the mean rises and the s.d. falls between days 15 and 40, but no reading puts all four values within tolerance: the s.d. values are lower than the paper's. Reading 2 (the Figure 2a,d data, with the code's filter and day count) gives means of 82.03% and 86.31% and s.d. values of 15.45% and 8.40% (expected 19.1 +- 1.91 and 10.1 +- 1.01); day 40 has 12 mice. Reading 1 gives 86.49% and 91.65%, s.d. 14.91% and 6.71%; reading 3 gives s.d. 16.12% and 9.10%. With the rolling median and days recounted over 50:50 days (variant) the s.d. values are 15.62% and 6.43%.",
"early-sessions-predict-slow-learners": "**Result: blocked (methods_underspecified).** The readings disagree on whether accuracy is near 53% and well above 25%, the case the criterion names. Under the claim's seed, recall of the bottom quartile is 0.524 with the five performances, four quartiles and days to P1 (within 0.53 +- 0.053), but 0.190 to 0.429 under the other readings; four-class accuracy runs from 0.280 to 0.439 against chance of 0.25. The share of top-quartile mice classified as bottom runs from 0.000 to 0.143. The paper's code for this analysis is not public.",
"fig3c-easy-errors-basic": "**Result: partially reproduced.** Over 80 complete-history mice, the error on easy trials at proficiency is 8.37% +- 3.79%. The s.d. is within tolerance and the mean is below it (8.55 to 10.45). With all 92 mice whose P1 is in the dataset the mean is 8.27%.",
"fig3de-threshold-bias-basic": "**Result: reproduced.** Over 80 complete-history mice (reading 1), the threshold is 14.00 +- 3.94 and the bias -0.64 +- 7.97; all four values are within tolerance. Over the seven lab means (reading 2) the s.d. values are 1.48 and 1.97, far below the paper's. With all 92 mice the threshold s.d. is 4.28, outside tolerance, so the outcome rests on the complete-history selection.",
"fig3cde-no-lab-difference-medians": "**Result: reproduced.** The FDR-corrected Kruskal-Wallis p values are 0.3314 for easy-trial performance, 0.4414 for threshold and 0.6053 for bias, all at least 0.05. Trials per session and trials per minute do differ across labs (corrected p 0.0030 and 0.0031). With all 92 mice the three p values are 0.4628, 0.6023 and 0.6743.",
"fig3cde-no-lab-difference-variances": "**Result: reproduced.** The FDR-corrected Levene p values are 0.2322 for performance, 0.2523 for threshold and 0.3311 for bias, all at least 0.05.",
"fig3s2a-trial-duration": "**Result: not reproduced.** The median over mice of the per-mouse median trial duration is 419.0 ms, below the tolerance of 468 +- 46.8; its s.d. is 218.6 ms, within tolerance. The labs do not differ significantly: Kruskal-Wallis p = 0.07979 uncorrected and 0.1596 after FDR, against the paper's 0.004. The mean over mice is 468.55 ms (the S1 table above), close to the paper's 468, but the code takes the median. In Lab 4, 14.9% of the S1 trials with a response have no stimulus onset time, against 0.02% to 0.53% in the other labs, so its trial durations rest on fewer trials.",
"fig3s2b-trials-per-session": "**Result: partially reproduced.** Mice performed 707.4 trials per session (within 719 +- 71.9), with an s.d. of 198.1 (just below 223 +- 22.3). The one-way ANOVA gives p = 0.000141, significant but not below 1e-6. Every significant Tukey pair involves Lab 7 (mean 412 trials), as the paper says of one lab.",
"fig3f-classifier-chance-basic": "**Result: reproduced.** With 5 mice per lab (the Methods' rule: the lowest lab count over the datasets classified), Naive Bayes accuracy is 0.144 +- 0.064, within 0.12 +- 0.051. Its 2.5th percentile (0.029) is below the null mean (0.106, within 0.11 +- 0.011), so it is not above chance, under all five seeds. The code's 8 mice per lab cannot be run: only 5 of the 7 labs have 8.",
"fig3f-positive-control": "**Result: reproduced.** With the time zone added, accuracy is 0.407, and its 2.5th percentile (0.257) is above the null mean (0.116) under all five seeds. The 0.001th percentile (0.200) is above it too. Off-diagonal confusion averages 0.346 between labs in the same time zone and 0.000 across time zones.",
"fig3s3-other-classifiers": "**Result: reproduced.** Neither classifier is above chance. Logistic Regression (1000 subsamples under the claim's seed) has accuracy 0.077 +- 0.055 and a 2.5th percentile of 0.000, against a null mean of 0.068. Random Forest (100 subsamples) has accuracy 0.125 +- 0.062 and a 2.5th percentile of 0.029, against a null mean of 0.110. Neither is above chance under the four other seeds (100 and 25 subsamples). Fewer subsamples were drawn than the code's 2000, to keep the run within its time limit.",
"fig3s1a-choice-consistency-basic": "**Result: reproduced.** Within-lab choice consistency (55.09) is not above the shuffled null (mean 55.45): p = 0.4415, and 0.4379 to 0.4555 over five seeds. On the code's sessions (the P1 day and the two after) p = 0.5141.",
"fig3s1bc-choice-consistency-full": "**Result: partially reproduced.** The bias shift is not more consistent within labs (p = 0.1406; 0.1385 to 0.1427 over seeds). Choices by contrast and block are: p = 0.0338 with all three blocks, as the code computes it (0.0335 to 0.0390 over seeds), and p = 0.0238 with the 20:80 and 80:20 blocks only. So that half of the claim does not hold under either reading.",
"fig3s4-looser-criterion": "**Result: partially reproduced.** 90 complete-history mice meet the looser criterion (101 of all mice), against 150 +- 15. Trials per session differs across labs (corrected p = 0.0024), as the paper says, and the classifier is not above chance (2.5th percentile 0.029, null 0.109). But trials per minute also differs (corrected p = 0.0024), so not all the other five measures are similar.",
"fig3s5-first-full-sessions": "**Result: not reproduced.** In the first three full-task sessions of 71 mice, bias in each block does not differ across labs (Kruskal-Wallis p 0.4668 to 0.9815). Two of the thresholds do (p = 0.0162 in 20:80 and 0.0234 in 80:20 blocks; 0.0630 in 50:50 blocks), and so does performance on 100% contrast trials (p = 0.0377). With the code's Holm-Sidak correction all seven are at least 0.1080. Under each of the five session variants the criterion names (the code's P1b, days 1 to 3 after P1b, days -1 to 3), three or four of the seven uncorrected p values are below 0.05. The classifier's 2.5th percentile equals the null mean to three decimals (0.114), so whether it is above chance turns on the seed; it is the same on days -1 to 3, the code's classifier sessions.",
"fig3s5a-prior-used-from-first-sessions": "**Result: reproduced.** In the first three full-task sessions, bias is higher in 80:20 than in 20:80 blocks in 68 of 71 mice (median paired difference 4.48; Wilcoxon p = 3.14e-13). The median difference does not exceed the proficiency threshold of 5 (variant).",
"full-task-training-time": "**Result: partially reproduced.** Over the 61 complete-history mice reaching P2, training took 29.89 days and 19905 trials on average, both within tolerance. The spread is narrower than the paper's: s.d. 14.34 days and 9235 trials, fastest 10 days and 5592 trials, slowest 64 days and 43500 trials. Six of the eight values are outside tolerance. The dataset spans only 2019-06-11 to 2020-03-23, which bounds the slowest training it can show.",
"fig5cf-glm-weights": "**Result: reproduced.** On the code's sessions, the mean weights for previous choices are 0.203 (rewarded) and 0.304 (unrewarded) in the basic task, and 0.432 and 0.446 in the full task (50% reading a; reading b differs in the third decimal). All four are within tolerance. The 100% weight exceeds 3 in every fit set (3.492 to 3.872), and visual weights increase with contrast. On the Methods' sessions (b), the basic weights are 0.204 and 0.360 and the full weights 0.402 and 0.394; the last is outside tolerance.",
"fig5dg-history-weights-higher-full": "**Result: reproduced.** On the code's sessions, both history weights are higher in the full task: rewarded t(68) = 9.89, p = 8.49e-15; unrewarded t(68) = 3.51, p = 0.0008. On the Methods' sessions (b) the rewarded weight is (t(70) = 9.50) but the unrewarded one is not (t(70) = 0.98, p = 0.332).",
"fig5s2-glm-accuracy": "**Result: reproduced.** Five-fold cross-validated accuracy (reading 1) is 81.91% in the basic task and 83.60% in the full task (code sessions), within tolerance. The mean condition numbers are 2.38 and 3.14, also within tolerance. Under reading 2 (mean predicted probability) accuracy is 74.31% and 76.49%. Over five seeds the means vary by less than 0.1 point.",
"fig5s2-weights-similar-across-labs": "**Result: not reproduced.** 6 of the 19 lab tests give p < 0.05 on the code's sessions, and 7 of 19 on the Methods' sessions (b). The visual weights differ across labs in both tasks; the history weights, bias and block weight do not.",
"fig5s1b-win-stay-lose-switch": "**Result: reproduced.** After correction, the post-reward shift is positive in 73% (basic) and 97% (full) of mice, and the post-error shift negative in 76% and 89%; both hold in 60% and 86%. Dropping rare contrasts per task (variant) changes nothing: no contrast has fewer than 100 trials in either task.",
"fig5s1c-updating-by-contrast": "**Result: reproduced.** After rewarded trials, mean corrected updating after 0% and 6.25% contrast exceeds that after 100%: 9.91 against 5.53 in the basic task and 9.48 against 6.80 in the full task. In the basic task the 0% value rests on only 4 mice.",
"session-end-criteria": "**Result: not reproduced.** The dataset holds 6465 sessions of the paper's mice, against the paper's 10,903. 5321 met an end criterion, within 5587 +- 559. After the end-status trial, sessions ran a median of 15.0 extra trials (m.a.d. 13.0), against 19 +- 1.9 and 16 +- 1.6.",
}
for cid, text in R.items():
    k = [j for j, c in enumerate(C) if c["metadata"].get("tags") == [f"claim:{cid}"]]
    assert k, cid
    j = k[-1] + 1
    while not (C[j]["cell_type"] == "markdown" and src(j).startswith("**Result:")):
        j += 1
        assert j < k[-1] + 4, cid
    setsrc(j, text)

# header table and summary
OUT = {"fig2g-days-differ-across-labs": "not reproduced", "fig2bc-threshold-bias-iqr": "not reproduced",
       "fig2s2-variability-decreases": "partially reproduced", "early-sessions-predict-slow-learners": "blocked: methods underspecified",
       "fig3s2a-trial-duration": "not reproduced", "fig3s3-other-classifiers": "reproduced"}
i = 0
rep(i, "| fig3s3-other-classifiers | blocked (too large) |", "| fig3s3-other-classifiers | tested |")
rep(i, "| early-sessions-predict-slow-learners | tested |", "| early-sessions-predict-slow-learners | tested; blocked (methods underspecified), as its criterion provides when the readings disagree |")
i = find("## Summary")
s = src(i)
for cid, o in OUT.items():
    import re
    s, n = re.subn(rf"\| {re.escape(cid)} \| [^|]+ \|", f"| {cid} | {o} |", s); assert n == 1, cid
s = s.replace('''- The dataset starts on 2019-06-11. Training time is counted only for the 138 mice whose first
  session is a stage-1 basic session.''', '''- The paper's mice are those of project ibl_neuropixel_brainwide_01; the two others (SWC_029 and
  SWC_030) are left out, leaving 176 mice.
- The dataset starts on 2019-06-11. Training time is counted only for the 136 mice whose first
  session is a stage-1 basic session.''')
s = s.replace('''- Fewer mice than the paper's: 84 reach P1 and 61 reach P2 among the complete-history mice,''', '''- Fewer mice than the paper's: 82 reach P1 and 61 reach P2 among the complete-history mice,''')
s = s.replace('''- One recording is filed under two mice (CSHL_013 and CSHL_015); both copies are left out.
- Random Forest and Logistic Regression lab classifiers were not run (too large).''', '''- One recording is filed under two mice (CSHL_013 and CSHL_015). It belongs to CSHL_015, which
  was on the full task with all contrasts that week, while CSHL_013 was at the first training
  stage; the copy under CSHL_013 is left out.
- The Random Forest and Logistic Regression lab classifiers draw 100 and 1000 subsamples under
  the claim's seed, not 2000.
- Median filters are the code's scipy medfilt, which pads each series with zeros; the pandas
  rolling median is shown as a variant.''')
s = s.replace('''- The same session (2019-07-15, 16:59:43) is deposited under two mice, CSHL_013 and CSHL_015,
  with identical trials (finding-duplicate-session).''', '''- The same session (2019-07-15, 16:59:43) is deposited under two mice, CSHL_013 and CSHL_015,
  with identical trials; it is CSHL_015's (finding-duplicate-session).''')
s = s.replace('''  6615 sessions, where the paper's session-end analysis counts 10,903''', '''  6615 sessions (6465 of the paper's mice), where the paper's session-end analysis counts 10,903''')
assert "6465" in s and "136 mice" in s and "100 and 1000" in s and "it is CSHL_015's" in s
setsrc(i, s)

# fig3s3 markdown heading cell text already changed; fig2 header note on day counting
i = find("Training time can only be counted for mice whose history")
PYEOF
cd $TMPDIR && python ed.py e7.py && echo ok; grep -n "138\|84 \|too large\|too_large" entries/ibl-2021/ibl_2021.ipynb | head
```

```
ok
1711:    "**Result: partially reproduced.** The bias shift is not more consistent within labs (p = 0.1406; 0.1385 to 0.1427 over seeds). Choices by contrast and block are: p = 0.0338 with all three blocks, as the code computes it (0.0335 to 0.0390 over seeds), and p = 0.0238 with the 20:80 and 80:20 blocks only. So that half of the claim does not hold under either reading."
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd entries/ibl-2021 && python -c "
import json;nb=json.load(open('ibl_2021.ipynb'))
for i,c in enumerate(nb['cells']):
  s=''.join(c['source'])
  if c['cell_type']=='markdown' and any(k in s for k in ['rolling','first day','first kept','both copies','138','84 ']): print(i, s[:600]); print('--')
"
```

```
31 **Result: partially reproduced.** Under reading B the mean is 10864 trials, within tolerance; the s.d. is 7188 (expected 8600 +- 860), the fastest mouse took 1687 trials (expected 1000 +- 100) and the slowest 34265 (expected 43000 +- 4300). Under reading A the mean is 11601, also within tolerance, and the s.d. 7241. The code's 80% measure gives 7301 trials, within 7400 +- 740 (7301 with the rolling median, 7348 with days recounted over kept days).
--
35 ## Psychometric parameters during training (Figure 2b,c)

Per-day fits for the proficient complete-history mice on basic-task (50:50) days with more than
100 trials; threshold and bias only from days with six or more signed contrasts; the training
day counted from 0 at the mouse's first day (claims criterion).
--
38 **Result: not reproduced.** No reading puts all eight bounds within tolerance; at best four are. With the code's filter (scipy medfilt), the threshold range is 11.4 to 22.8 in days 1-10 and 11.3 to 23.0 in days 11-40, so it does not narrow (11.0 to 22.3 over all later days), and the upper bound for days 1-10 is outside tolerance (22.8 against 29 +- 2.9). The bias ranges differ from the paper's: -4.6 to 3.7 in days 1-10 and -8.9 to 7.0 in days 11-40. Without the filter the threshold range narrows (10.4 to 24.3, then 10.8 to 23.7), but the bias ranges are wider (-9.5 to 5.9, then -9.2 to 7.4). T
--
41 **Result: reproduced.** Without the median filter (reading 2 of fig2bc), pooled values give a mean absolute bias of 9.68, within 9.8 +- 0.98, and a mean threshold after day 10 of 18.23 (days 11-40) or 17.94 (all later days), within 17.8 +- 1.78. With the code's filter the mean absolute bias is 8.40, outside tolerance, and the threshold 17.81; with the pandas rolling median they are 9.25 and 18.27. The s.d. values are lower than the paper's (8.63 against 12.1 and 9.61 against 11.7); the criterion judges the means only. The signed bias averages -1.48.
--
44 **Result: partially reproduced.** Under every readin
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/e8.py <<'PYEOF'
i = find("## Psychometric parameters during training (Figure 2b,c)")
rep(i, '''day counted from 0 at the mouse's first day (claims criterion).''', '''day counted from 0 at the mouse's first day with more than 100 trials, every date with a
session counting after it (claims criterion; the code re-zeroes the pipeline's training day after
the 100-trial filter). The median filter is the code's scipy medfilt over 3 days; the pandas
rolling median is a variant.''')
PYEOF
cd $TMPDIR && python ed.py e8.py && echo ok; date -u
```

```
ok
Sat Dec 12 05:44:28 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cat entries/ibl-2021/README.md
```

```
# The International Brain Laboratory (2021) from dandiset 000045

Tests the findings of [The International Brain Laboratory (2021)](https://doi.org/10.7554/eLife.63711),
"Standardized and reproducible measurement of decision-making in mice", on
[DANDI:000045](https://dandiarchive.org/dandiset/000045/0.211209.1413) at version 0.211209.1413. The
dataset holds one NWB file per behavioural session: 6615 sessions of 178 mice from seven
laboratories, from 2019-06-11 to 2020-03-23.

| Claim | Outcome |
|---|---|
| Cohort counts (206 started, 140 and 98 proficient) | Not reproduced |
| Days to basic proficiency (18.4 +- 13.0) | Partially reproduced |
| Days to proficiency differ across labs | Partially reproduced |
| Trials to basic proficiency (10.8 +- 8.6 thousand) | Partially reproduced |
| 80% of mice proficient within 40 days | Reproduced |
| Threshold and bias interquartile ranges during training | Partially reproduced |
| Absolute bias 9.8 and threshold 17.8 during training | Reproduced |
| Variability across mice falls with training | Reproduced |
| Early sessions predict slow learners (53%) | Not reproduced |
| Easy-trial errors at proficiency (9.5%) | Partially reproduced |
[... 63 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/ibl-2021 && python - <<'EOF'
p="README.md"; s=open(p).read()
R=[("| Days to proficiency differ across labs | Partially reproduced |","| Days to proficiency differ across labs | Not reproduced |"),
("| Threshold and bias interquartile ranges during training | Partially reproduced |","| Threshold and bias interquartile ranges during training | Not reproduced |"),
("| Variability across mice falls with training | Reproduced |","| Variability across mice falls with training | Partially reproduced |"),
("| Early sessions predict slow learners (53%) | Not reproduced |","| Early sessions predict slow learners (53%) | Blocked: methods underspecified |"),
("| Trial duration 468 ms | Partially reproduced |","| Trial duration 468 ms | Not reproduced |"),
("| Random Forest and Logistic Regression | Blocked: too large |","| Random Forest and Logistic Regression | Reproduced |"),
("""of the paper's Appendix 1. The dataset begins on 2019-06-11, so training time is counted only for the
138 mice whose history starts at the first training stage.""","""of the paper's Appendix 1. Two mice outside the paper's project are left out, leaving 176. The
dataset begins on 2019-06-11, so training time is counted only for the 136 mice whose history
starts at the first training stage."""),
("- one session is deposited under two mice;","- one session is deposited under two mice (it is CSHL_015's, not CSHL_013's);"),
("""- a search for sessions deposited twice.""","""- a search for sessions deposited twice, and which mouse the twice-deposited one belongs to;
- gaps in each mouse's dates before proficiency, and mice whose recomputed proficiency falls after
  their first full-task session;
- missing stimulus onset times by lab."""),
("It takes about 30 minutes, ten of them streaming the 6615 files.","It takes about 45 minutes, ten of them streaming the 6615 files and\n  twelve fitting the Random Forest and Logistic Regression lab classifiers.")]
for a,b in R:
    assert a in s, a; s=s.replace(a,b)
open(p,"w").write(s)
EOF
grep -n "runtime_minutes" entry.yaml; sed -i 's/runtime_minutes: 30/runtime_minutes: 45/' entry.yaml; sed -i 's/holds the behavioural sessions of 178 mice/holds the behavioural sessions of 178 mice/' entry.yaml; date -u
```

```
16:  runtime_minutes: 30
Sat Dec 12 05:44:39 UTC 2026
```

**Agent calls Bash**

```bash
cd  && python tools/entry.py check entries/ibl-2021 2>&1 | tail -15
```

```
0 error(s)
```

**Agent**

Entry checks pass. Starting the full clean run (about 45–50 minutes).

**Agent calls Bash**

```bash
date -u && python tools/entry.py all entries/ibl-2021 2>&1 | tail -15; date -u
```

```
Sat Dec 12 05:44:52 UTC 2026
Installed kernelspec registry-ibl-2021 in executed/ibl-2021/.venv/share/jupyter/kernels/registry-ibl-2021
0 error(s)
pass  ibl_2021.ipynb  (2408 s)
Sat Dec 12 06:25:14 UTC 2026
```

**Agent calls Bash**

```bash
python - <<'EOF' > $TMPDIR/exec.txt
import json
nb=json.load(open('executed/ibl-2021/ibl_2021.ipynb'))
for i,c in enumerate(nb['cells']):
    if c['cell_type']!='code': continue
    print('===== cell', i, c['metadata'].get('tags',''))
    for o in c.get('outputs',[]):
        if o.get('name')=='stdout': print(''.join(o['text']))
        elif 'data' in o and 'text/plain' in o['data']: print(''.join(o['data']['text/plain']))
        elif o.get('output_type')=='error': print('ERROR', o.get('ename'))
EOF
cd $TMPDIR && cat run1.txt run2.txt | grep -v "^\[.* s\]$" | grep -v -i "warn\|nanmean\|^saved" | grep -v "^\s*$" > dev_all.txt; grep -v "^\s*$" exec.txt > exec2.txt; diff <(grep -v "s; \|[0-9] s$\|^=====" dev_all.txt) <(grep -v "s; \|[0-9] s$\|^=====" exec2.txt) | head -40; grep -c ERROR exec.txt
```

```
70,71c70,71
< 0ea61fbc-f1c2-41ab-bff3-7eef9e45ecb9  CSHL_015  churchlandlab  2019-07-15T16:59:43+00:00  _iblrig_tasks_biasedChoiceWorld5.1.0            562  5.194275e+18
< 5e45deab-73d7-4b00-a196-1b394b9855d1  CSHL_013  churchlandlab  2019-07-15T16:59:43+00:00  _iblrig_tasks_biasedChoiceWorld5.1.0            562  5.194275e+18
---
> 0ea61fbc-f1c2-41ab-bff3-7eef9e45ecb9  CSHL_015  churchlandlab  2019-07-15T16:59:43+00:00  _iblrig_tasks_biasedChoiceWorld5.1.0            562  9.988954e+17
> 5e45deab-73d7-4b00-a196-1b394b9855d1  CSHL_013  churchlandlab  2019-07-15T16:59:43+00:00  _iblrig_tasks_biasedChoiceWorld5.1.0            562  9.988954e+17
0
```

**Agent**

Clean run passed in 40 min, and its outputs match my development run exactly (only a hash display differs). Now updating the attempt record.

**Agent calls Bash**

```bash
sed -n 150,400p attempts/ibl-2021-02.yaml
```

```
12.1 and 11.7. Mean signed bias -0.54; lab mean absolute bias 7.4 to 11.7, not tested (the paper gives
    no test).'
  deviations:
  - Training time is counted only for the 138 mice whose first session in the dataset is a stage-1 basic
    session (100% and 50% contrasts only); the dataset starts on 2019-06-11, so the other 40 mice began
    training before it.
- claim: fig2s2-variability-decreases
  outcome: reproduced
  notebook: ibl_2021.ipynb
  output: claim:fig2s2-variability-decreases
  measured:
  - 80.89
  - 85.45
  - 17.33
  - 9.11
  notes: 'Reading 2 (50:50 days, filtered): mean 80.89% at day 15 and 85.45% at day 40, s.d. 17.33% and
    9.11%; all four within tolerance, the mean rises and the s.d. falls. Day 40 has 14 mice, day 15 has
    62. Reading 1: means 85.39 and 90.70 within tolerance, s.d. 16.51 and 8.46 below it. Reading 3: 85.44
    (s.d. 16.80) and 90.82 (s.d. 9.87).'
  deviations:
[... 231 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 400,620p attempts/ibl-2021-02.yaml
```

```
the files carry no training status.
  - 61 mice, against 98.
- claim: fig4cd-biasshift-largest-at-zero
  outcome: reproduced
  notebook: ibl_2021.ipynb
  output: claim:fig4cd-biasshift-largest-at-zero
  measured: 28.5
  notes: '61 mice: mean shift at 0% 28.50% (24.21 and 24.39 at -6.25 and 6.25%); lab means highest at
    0% in 7 of 7 labs (22.5 to 36.2).'
  deviations:
  - The analysis uses the complete-history mice (assumption), since only for them is the session found
    the first to meet the criteria; the paper used every proficient mouse.
- claim: fig4de-biasshift-no-lab-difference
  outcome: reproduced
  notebook: ibl_2021.ipynb
  output: claim:fig4de-biasshift-no-lab-difference
  notes: One-way ANOVA on lab, F(6, 54) = 1.76, p = 0.124.
  deviations:
  - The analysis uses the complete-history mice (assumption), since only for them is the session found
    the first to meet the criteria; the paper used every proficient mouse.
[... 201 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,30p transcripts/ibl-2021/verifier-1.md | cut -c1-300; grep -n "date\|by:" attempts/adams-2017-01.yaml | head -5; python -c "
import json;s=json.load(open('schemas/attempt.schema.json'));v=s['properties']['verifications'];print(json.dumps(v)[:3000])"
```

````
# ibl-2021 · verifier-1 · run 48928035126

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `Tas

**Agent calls Bash**

```bash
cd  ls -la; ls paper docs docs/archives 2>/dev/null; find . -maxdepth 2 -type f | head -50
```

```
total 280
drwxr-xr-x 6 runner runner    4096 Dec 12 04:29 .
drwxr-xr-x 8 runner runner    4096 Dec 12 04:29 ..
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 12 03:57 .bash_profile
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 12 03:57 .bashrc
drwxr-xr-x 5 runner runner    4096 Dec 12 04:29 .claude
-rw-r--r-- 1 runner runner       0 Dec 12 04:29 .env
-rw-r--r-- 1 runner runner       0 Dec 12 04:29 .env.development
-rw-r--r-- 1 runner runner       0 Dec 12 04:29 .env.development.local
[... 16 more lines not kept]
````

**Agent calls Bash**

```bash
cat > $TMPDIR/rec.py <<'PYEOF'
import yaml, re
P = "attempts/ibl-2021-02.yaml"
d = yaml.safe_load(open(P))
O = {o["claim"]: o for o in d["outcomes"]}
OLD = {k: v["outcome"] for k, v in O.items()}

HIST_OLD = "Training time is counted only for the 138 mice whose first session in the dataset is a stage-1 basic\n    session"
HIST_NEW = ("Training time is counted only for the 136 mice (of the 176 in the paper's project) whose first session in the "
            "dataset is a stage-1 basic session (100% and 50% contrasts only); the dataset starts on 2019-06-11, so the other "
            "40 mice began training before it.")
PROJ = ("The two mice outside project ibl_neuropixel_brainwide_01 (SWC_029, SWC_030) are left out, as the claims header gives "
        "the paper's selection; no session falls after the code's CUTOFF_DATE (2020-03-23), and the session the code excludes "
        "is not in the dataset.")
MED = ("Median filter over 3 days is scipy.signal.medfilt with kernel 3, as the code (figure2af_learning_curves_all_parameters.py "
       "and supp_figure2_performance_trials.py, medfilt(perf, kernel_size=3)); the pandas centred rolling median is shown as a variant.")
DAYS = ("Training day as the code counts it: the pipeline's training day (every date with a session) minus its smallest value "
        "over the mouse's days with more than 100 trials (both scripts, group['training_day'] - group['training_day'].min()); "
        "days recounted over the kept days are shown as a variant.")
for o in d["outcomes"]:
    devs = o.get("deviations", [])
    devs = [HIST_NEW if x.startswith("Training time is counted only for the 138 mice") else x for x in devs]
    devs = [x for x in devs if not x.startswith("Pandas centred rolling median")]
    devs = [x.replace("All mice in the dataset, all sessions but the duplicated pair.",
                      "All sessions of the 176 mice of the paper's project, with the misfiled copy of the duplicated session left out.") for x in devs]
    devs = [x.replace("One session deposited under two mice is left out (finding-duplicate-session).",
                      "The session deposited under two mice is kept under CSHL_015, whose session it is, and its copy under CSHL_013 is left out (finding-duplicate-session).") for x in devs]
    if devs:
        o["deviations"] = devs

def setv(cid, **kw):
    o = O[cid]
    for k, v in kw.items():
        if v is None:
            o.pop(k, None)
        else:
            o[k] = v

setv("cohort-counts", measured=[176, 113, 79], notes=(
    "The paper's project holds 176 of the dataset's 178 mice; 113 reach P1 and 79 reach P2 under the main reading (115 and 79 "
    "with the pipeline's check of the current session only; 101 and 79 with 1b replacing 1a from 2019-09-12), against 206, 140 "
    "and 98. Only 136 mice have a history that starts at the first training stage; the dataset begins on 2019-06-11 and holds "
    "6615 sessions, so the shortfall is in the deposit (finding-history-truncated)."))
O["cohort-counts"]["deviations"].append(PROJ)

setv("fig2g-days-to-proficiency", measured=[18.45, 10.8, 4, 57], notes=(
    "Over 82 complete-history mice reaching P1, reading B (days before the P1 day) gives mean 18.45, s.d. 10.80, min 4, max 57; "
    "the mean and maximum are within tolerance, the s.d. (13.0 +- 1.3) and minimum (3 +- 0.3) are not. Reading A gives mean 19.45 "
    "(also within tolerance), s.d. 10.80, min 5, max 58. Measured values are those of reading B, the reading the earlier version "
    "of this record used; the two readings match the same values. With the pipeline's check of the current session only (a "
    "variant), reading B gives 17.31, 10.26, 3 and 48."))
O["fig2g-days-to-proficiency"]["deviations"] = [x.replace("84 mice, against the paper's 140.", "82 mice, against the paper's 140.") for x in O["fig2g-days-to-proficiency"]["deviations"]]
O["fig2g-days-to-proficiency"]["deviations"].append(PROJ)

setv("fig2g-days-differ-across-labs", outcome="not_reproduced", measured=[7.75, 5.0], notes=(
    "Kruskal-Wallis across the seven labs p = 0.05013 (both readings; 0.04123 and 0.08775 under the two P1 variants; ANOVA "
    "variant p = 0.1512), against p < 0.001. Interquartile range Lab 2 7.75 days (within 8 +- 0.8), Lab 6 5.0 days (against 22). "
    "Labs hold 6 to 26 complete-history mice. With the two mice outside the paper's project left out, the labs no longer differ "
    "at p < 0.05 either, so the outcome changed from partially reproduced to not reproduced."))
O["fig2g-days-differ-across-labs"]["deviations"] = [x.replace("84 mice in place of 140", "82 mice in place of 140") for x in O["fig2g-days-differ-across-labs"]["deviations"]]

setv("fig2s1-trials-to-proficiency", measured=[10864, 7188, 1687, 34265, 7301], notes=(
    "Reading B: mean 10864 trials (within tolerance), s.d. 7188 (expected 8600 +- 860), fastest 1687 (expected 1000 +- 100), "
    "slowest 34265 (expected 43000 +- 4300). Reading A: mean 11601 (within), s.d. 7241. The code's 80% measure gives 7301 "
    "trials (within 7400 +- 740) at training day 12; 7301 with the rolling median and 7348 with days recounted over kept days; "
    "the per-mouse variant gives 6190."))
O["fig2s1-trials-to-proficiency"]["deviations"] += [MED, DAYS]

setv("fig2h-proportion-learned-40-days", measured=0.758, notes=(
    "Kaplan-Meier over 136 complete-history mice (82 proficient, 54 censored): 0.758 proficient by day 40, 1.000 by the last "
    "day (58). With mice still in training at the cutoff left out (variant) 0.825; with the current-session contrast check "
    "0.777; with 1b from 2019-09-12 0.609."))

setv("fig2bc-threshold-bias-iqr", outcome="not_reproduced", measured=[11.4, 22.8, 11.3, 23.0, -4.6, 3.7, -8.9, 7.0], notes=(
    "Code's filter (scipy medfilt), days 11-40: threshold 11.4 to 22.8 in days 1-10 and 11.3 to 23.0 later; bias -4.6 to 3.7 "
    "and -8.9 to 7.0. Four of eight bounds are within tolerance (both threshold lower bounds, the later threshold upper bound, "
    "the later bias upper bound), and the threshold range does not narrow (it narrows to 11.0 to 22.3 over all later days, "
    "three bounds within). Without the filter: threshold 10.4 to 24.3 then 10.8 to 23.7 (narrower), bias -9.5 to 5.9 then -9.2 "
    "to 7.4, two bounds within. Pandas rolling median (variant): threshold 11.4 to 25.0 then 11.4 to 23.8, bias -10.0 to 6.7 "
    "then -9.1 to 7.3, four within. No reading meets all eight. 2050 day fits of 82 mice, 1234 with six or more signed "
    "contrasts. The outcome changed from partially reproduced: the bias ranges differ from the paper's under every reading, and "
    "with the code's filter the threshold range does not narrow."))
O["fig2bc-threshold-bias-iqr"]["deviations"] += [MED, DAYS]

setv("fig2-abs-bias-threshold-during-training", measured=[9.68, 8.63, 18.23, 9.61], notes=(
    "Reading 2 of fig2bc (no filter), pooled: mean absolute bias 9.68 (s.d. 8.63), mean threshold after day 10 18.23 (days 11-40; "
    "s.d. 9.61) or 17.94 (all later days); both means within tolerance. With the code's filter the mean absolute bias is 8.40, "
    "outside tolerance (threshold 17.81); with the rolling median 9.25 and 18.27; lab means 8.05 to 9.41 for the bias. The s.d. "
    "values are below the paper's 12.1 and 11.7. Mean signed bias -1.48; lab mean absolute bias 7.4 to 11.7, not tested (the "
    "paper gives no test). Measured values are those of the unfiltered reading, the one under which both means match."))
O["fig2-abs-bias-threshold-during-training"]["deviations"] += [MED, DAYS]

setv("fig2s2-variability-decreases", outcome="partially_reproduced", measured=[82.03, 86.31, 15.45, 8.4], notes=(
    "Under every reading the mean rises and the s.d. falls from day 15 to day 40, but no reading has all four values within "
    "tolerance; the s.d. values are below the paper's. Reading 2 (50:50 days, code's filter and day count): mean 82.03% and "
    "86.31%, s.d. 15.45% and 8.40% (expected 19.1 +- 1.91 and 10.1 +- 1.01); 58 mice at day 15, 12 at day 40. Reading 1: 86.49% "
    "and 91.65%, s.d. 14.91% and 6.71%. Reading 3 (unfiltered, binned): 86.08% and 91.59%, s.d. 16.12% and 9.10%. Variants: "
    "rolling median and days recounted over 50:50 days, s.d. 15.62% and 6.43%; days recounted over kept days (reading 1), "
    "14.86% and 8.35%. Measured values are those of reading 2. The outcome changed from reproduced: with the code's filter and "
    "day count (verifier point 4), and with the two mice outside the paper's project left out, the s.d. values fall below "
    "tolerance."))
O["fig2s2-variability-decreases"]["deviations"] += [MED, DAYS]

setv("early-sessions-predict-slow-learners", outcome="blocked", blocked_by="methods_underspecified", measured=None, notes=(
    "The readings disagree on whether accuracy is near 53% and well above 25%, the case in which the criterion makes the claim "
    "methods_underspecified. Under the claim's seed, recall of the bottom quartile is 0.524 with the five performances, four "
    "quartiles and days to P1 (within 0.53 +- 0.053; top-quartile mice classified bottom 0.095), and 0.190 to 0.429 under the "
    "other seven readings; four-class accuracy 0.280 to 0.439, precision 0.235 to 0.571, chance 0.25. Top-quartile mice "
    "classified bottom 0.000 to 0.143. Over the five seeds the recall of that reading is 0.524 to 0.619. What is open, for the "
    "paper's authors: the features, labels, accuracy measure and cross-validation of the decoder; the paper's repository holds no "
    "code for it (finding 8). The outcome changed from not reproduced, as the verifier read the criterion."))

setv("fig3c-easy-errors-basic", measured=[8.37, 3.79], notes=(
    "80 complete-history mice: error on easy trials 8.37% +- 3.79%; the s.d. is within tolerance, the mean below it (8.55 to "
    "10.45). All 92 mice with a P1 (variant): 8.27% +- 3.77%. No mouse dropped for lack of a trial duration. Two complete-history "
    "mice with a P1 (CSH_ZAD_011, SWC_014) have only biased sessions on their S1 days, so they have no basic-task trials in S1."))

setv("fig3de-threshold-bias-basic", measured=[14.0, -0.64, 3.94, 7.97], notes=(
    "Reading 1 over 80 complete-history mice: threshold 14.00 +- 3.94, bias -0.64 +- 7.97, all four within tolerance. Reading 2 "
    "(lab means) s.d. 1.48 and 1.97. With all 92 mice (variant) the threshold s.d. is 4.28, outside tolerance, so the outcome "
    "rests on the complete-history selection."))

setv("fig3cde-no-lab-difference-medians", notes=(
    "FDR-corrected Kruskal-Wallis p: performance 0.3314, threshold 0.4414, bias 0.6053 (eta squared from H 0.031, 0.007, "
    "-0.020). Trials per session and trials per minute differ (0.0030 and 0.0031). The code's ANOVA switch gives 0.3314, 0.4338, "
    "0.5309; all 92 mice give 0.4628, 0.6023, 0.6743."))

setv("fig3cde-no-lab-difference-variances", notes=(
    "FDR-corrected Levene p: performance 0.2322, threshold 0.2523, bias 0.3311. All 92 mice: 0.4362, 0.4362, 0.4362."))

setv("fig3s2a-trial-duration", outcome="not_reproduced", measured=[419.0, 218.6], notes=(
    "Median over mice of per-mouse median trial duration 419.0 ms (tolerance 421.2 to 514.8), s.d. 218.6 ms (within). "
    "Kruskal-Wallis across labs p = 0.0798 uncorrected, 0.1596 FDR-corrected, against 0.004; neither reading gives p < 0.05. "
    "Lab 4 has the longest median (702 ms), and 14.9% of its S1 trials with a response have no stimulus onset time, against "
    "0.02% to 0.53% in the other labs. The mean over mice is 468.55 ms, close to the paper's 468, but the criterion and the code "
    "(rt_median) take the median. All 92 mice: 414.0 ms, p 0.0636. The outcome changed from partially reproduced: neither the "
    "median nor the lab difference matches."))
O["fig3s2a-trial-duration"]["deviations"] = [x.replace("stimOn_times is missing on 257021 of 4260440\n    trials", "stimOn_times is missing on 257021 of 4260440 trials").replace(
    "trials, which are left out.", "trials, which are left out (finding 9).") for x in O["fig3s2a-trial-duration"]["deviations"]]

setv("fig3s2b-trials-per-session", measured=[707.4, 198.1], notes=(
    "707.4 trials per session (within 719 +- 71.9), s.d. 198.1 (just below 223 +- 22.3). One-way ANOVA F = 5.29, p = 0.000141, "
    "not below 1e-6. All five significant Tukey pairs involve Lab 7 (mean 412 trials). All 92 mice: p = 3.66e-05."))

setv("fig3f-classifier-chance-basic", measured=[0.144, 0.106], notes=(
    "Naive Bayes, 5 mice per lab, 2000 subsamples: accuracy 0.144 +- 0.064, 2.5th percentile 0.029, null mean 0.106; not above "
    "chance under all five seeds (accuracy 0.139 to 0.144, null 0.106 to 0.108). The code's 8 mice per lab cannot be run, since "
    "only 5 of 7 labs have 8."))

setv("fig3f-positive-control", notes=(
    "With time zone: accuracy 0.407, 2.5th percentile 0.257 above the null mean 0.116 under all five seeds; 0.001th percentile "
    "0.200 also above. Mean confusion between different labs in the same time zone 0.346, across time zones 0.000."))

setv("fig3s3-other-classifiers", outcome="reproduced", blocked_by=None, measured=[0.077, 0.068, 0.125, 0.11], notes=(
    "Logistic Regression (liblinear, one against the rest), 5 mice per lab, 1000 subsamples under the claim's seed: accuracy "
    "0.077 +- 0.055, 2.5th percentile 0.000, null mean 0.068; not above chance. Random Forest (100 trees), 100 subsamples: "
    "accuracy 0.125 +- 0.062, 2.5th percentile 0.029, null mean 0.110; not above chance. Under the four other seeds (100 "
    "subsamples of Logistic Regression, 25 of Random Forest) neither is above chance (accuracy 0.069 to 0.084 and 0.119 to "
    "0.139). Measured values are the accuracy and null mean of each. The outcome changed from blocked (too_large): the "
    "verifier showed the claim could be tested with fewer subsamples."))
O["fig3s3-other-classifiers"]["deviations"] = [
    "The analysis uses the complete-history mice (assumption), since only for them is the session found the first to meet the criteria; the paper used every proficient mouse.",
    "1000 (Logistic Regression) and 100 (Random Forest) subsamples under the claim's seed and 100 and 25 under the other four, in place of the code's 2000, to fit the notebook's time limit (about 12 minutes in four processes); the rule (2.5th percentile against the null mean) is the same.",
    "Random Forest random_state is the claim's seed in place of the code's 424242 (protocol, seeds).",
    "Subsample size 5 by the Methods' rule, as for fig3f-classifier-chance-basic."]

setv("lab-link", notes=O["lab-link"]["notes"])

setv("fig3s1a-choice-consistency-basic", notes=(
    "80 mice, nine signed contrasts (50% dropped): within-lab consistency 55.09 against a null mean of 55.45, p = 0.4415 (0.4379 "
    "to 0.4555 over five seeds). On the code's sessions (P1 day and two after) p = 0.5141."))
O["fig3s1a-choice-consistency-basic"]["deviations"].append(
    "Variance across mice with ddof 1 (the code's pandas var) and p as the fraction of shuffles above the data (the code's np.mean(shuffled > data)).")

setv("fig3s1bc-choice-consistency-full", notes=(
    "61 mice in S2. Bias shift consistency p = 0.1406 (0.1385 to 0.1427 over seeds), as the paper says. Choice consistency by "
    "contrast and block p = 0.0338 with all three blocks, as the code computes it (0.0335 to 0.0390 over seeds), and 0.0238 with "
    "the 20:80 and 80:20 blocks only (variant); under both, choices are more consistent within labs than by chance, against the "
    "paper's p = 0.25. One of the two parts holds, so the outcome is kept as partially reproduced; the verifier would give not "
    "reproduced."))
O["fig3s1bc-choice-consistency-full"]["deviations"] += [
    "(b) includes the 50:50 block at the start of each biased session, as the code (suppfig_choicevariability_withinacrosslabs.py, choice_variability_full pivots on every probabilityLeft) and the legend (\"each stimulus and prior block\"); 20:80 and 80:20 only is a variant.",
    "Variance across mice with ddof 1 (the code's pandas var) and p as the fraction of shuffles above the data."]

setv("fig3s4-looser-criterion", measured=90, notes=(
    "90 complete-history mice meet the looser criterion (101 of all mice), against 150 +- 15. FDR-corrected Kruskal-Wallis: "
    "trials per session 0.0024 (differs, as the paper says), trials per minute 0.0024 (differs), reaction time 0.0830, threshold "
    "0.0830, performance 0.2815, bias 0.8872. Classifier not above chance (accuracy 0.118, 2.5th percentile 0.029, null 0.109, "
    "all five seeds)."))

setv("fig3s5-first-full-sessions", notes=(
    "71 mice. Kruskal-Wallis across labs: bias 20:80 0.9815, 50:50 0.9631, 80:20 0.4668; threshold 20:80 0.0162, 50:50 0.0630, "
    "80:20 0.0234; performance on 100% trials 0.0377. Three of seven below 0.05. With the code's Holm-Sidak correction (variant) "
    "all are at least 0.1080. The session variants the criterion names give three or four of seven below 0.05: main P1b days 1 "
    "to 3 after (4), the code's P1b (first biased session at or after the first session meeting 1b; 66 mice, the same date as "
    "the main P1b for 48) with its first three sessions (3) or days 1 to 3 (3), and days -1 to 3 (4 under either P1b); under "
    "Holm-Sidak three of these variants have a p below 0.05. Classifier on the seven: accuracy 0.192, 2.5th percentile 0.114 "
    "against a null mean of 0.114, above chance under the claim's seed and not under some of the other four; the same on days "
    "-1 to 3. The outcome does not depend on the seed, since the threshold and performance tests fail under every seed."))

setv("fig3s5a-prior-used-from-first-sessions", notes=(
    "First three full-task sessions, 71 mice: bias 80:20 median 2.83, 20:80 -2.48; median paired difference 4.48, 68 of 71 "
    "positive, Wilcoxon p = 3.14e-13. Variant: 4.48 does not exceed the proficiency threshold of 5."))

setv("full-task-training-time", measured=[29.89, 14.34, 19905, 9235, 10, 64, 5592, 43500], notes=(
    "61 complete-history mice reaching P2: 29.89 +- 14.34 days, 19905 +- 9235 trials; fastest 10 days and 5592 trials, slowest "
    "64 days and 43500 trials. The two means are within tolerance, the other six values are not. The dataset spans 2019-06-11 "
    "to 2020-03-23, which bounds the slowest training it can show."))

setv("fig5cf-glm-weights", measured=[0.203, 0.432, 0.304, 0.446], notes=(
    "Code sessions, 50% reading a: rewarded 0.203 (basic) and 0.432 (full), unrewarded 0.304 and 0.446, all within tolerance; "
    "reading b differs in the third decimal. 100% weight 3.616 and 3.649; visual weights rise with contrast in every fit set. "
    "Methods sessions (b): rewarded 0.204 and 0.402, unrewarded 0.360 and 0.394 (the last outside tolerance). 71 mice, 69 with "
    "basic sessions in the code window."))

setv("fig5dg-history-weights-higher-full", notes=(
    "Code sessions: rewarded t(68) = 9.89, p = 8.49e-15; unrewarded t(68) = 3.51, p = 0.0008 (50% reading a; reading b 9.92 and "
    "3.53). Methods sessions (b): rewarded t(70) = 9.50, unrewarded t(70) = 0.98, p = 0.332; under that reading the unrewarded "
    "part does not hold."))

setv("fig5s2-glm-accuracy", measured=[81.91, 83.6, 2.38, 3.14], notes=(
    "Code sessions, reading 1: 81.91% (basic) and 83.60% (full), s.d. 3.77 and 3.02; condition numbers 2.38 and 3.14; all within "
    "tolerance. Reading 2: 74.31% and 76.49%. Five seeds change the mean accuracy by less than 0.1 point."))

setv("fig5s2-weights-similar-across-labs", notes=(
    "Code sessions: 6 of 19 lab tests give p < 0.05, all on visual weights (6.25%, 25% and 100% in both tasks; smallest p "
    "0.0009). Methods sessions: 7 of 19. History weights, bias and block weight do not differ (p 0.1151 to 0.9678)."))

setv("fig5s1b-win-stay-lose-switch", notes=(
    "Corrected post-reward shift positive in 73% (basic, 62 mice) and 97% (full, 70 mice); corrected post-error shift negative "
    "in 76% and 89%; both in 60% and 86%. Uncorrected post-error shifts are negative in only 11% and 4%. Dropping contrasts with "
    "fewer than 100 trials per task (variant) changes nothing: no contrast has fewer than 100 trials in either task."))
O["fig5s1b-win-stay-lose-switch"]["deviations"].append(
    "Signed contrasts with fewer than 100 trials are counted over both tasks pooled, as the code (suppfig_history_strategy.py) does; per task is a variant and gives the same trials.")

setv("fig5s1c-updating-by-contrast", notes=(
    "After rewarded trials, mean corrected updating after 0% and 6.25% is 9.91 (basic) and 9.48 (full), after 100% 5.53 and "
    "6.80. In the basic task the 0% value rests on 4 mice."))

setv("session-end-criteria", measured=[6465, 5321, 15.0, 13.0], notes=(
    "6465 sessions of the 176 mice of the paper's project (against 10903 +- 1090); 5321 met an end criterion (within 5587 +- "
    "559), 5259 by the rig's end status (SUBJECT_DISENGAGED_TRIGGERED); extra trials after the end-status trial median 15.0, "
    "m.a.d. 13.0 (against 19 and 16). 16 sessions have an end-status trial beyond their last trial."))
O["session-end-criteria"]["deviations"].append(PROJ)

# findings
F = d["findings"]
F[0]["statement"] = (
    "One session is deposited under two mice. Sessions 0ea61fbc-f1c2-41ab-bff3-7eef9e45ecb9 (CSHL_015) and "
    "5e45deab-73d7-4b00-a196-1b394b9855d1 (CSHL_013) have the same rig start time to the microsecond (2019-07-15T16:59:43.871820) "
    "and identical trial tables (562 trials) apart from missing feedback times. It is a full-task (biased) session with all five "
    "contrasts at 72.6% correct on easy trials; CSHL_015 was on the full task with the same contrasts that week, while CSHL_013's "
    "five other sessions within three days are first-stage basic sessions (100% and 50% only) at a median of 46.6%. So it is "
    "CSHL_015's session, filed a second time under CSHL_013, and nothing in the files marks the copy.")
F[2]["statement"] = F[2]["statement"].replace("which gives 115 and 79", "which gives 113 and 79 (of the 176 mice of the paper's project)")
F.append(dict(kind="data_missing", about="data", severity="minor", statement=(
    "stimOn_times is missing on 257021 of 4260440 trials (6.0%), unevenly by lab: from 0.4% of trials in Lab 7 to 14.7% in "
    "Lab 2. At basic proficiency (S1) Lab 4 lacks it on 14.9% of trials with a response, the other labs on 0.02% to 0.53%. "
    "Trial durations and the 1b reaction-time criterion use only the trials that have it."),
    notebook="ibl_2021.ipynb", output="sanity"))

yaml.safe_dump(d, open(P, "w"), sort_keys=False, width=120, allow_unicode=True)
print({k: (OLD[k], O[k]["outcome"]) for k in O if OLD[k] != O[k]["outcome"]})
PYEOF
python $TMPDIR/rec.py
```

```
{'fig2g-days-differ-across-labs': ('partially_reproduced', 'not_reproduced'), 'fig2bc-threshold-bias-iqr': ('partially_reproduced', 'not_reproduced'), 'fig2s2-variability-decreases': ('reproduced', 'partially_reproduced'), 'early-sessions-predict-slow-learners': ('not_reproduced', 'blocked'), 'fig3s2a-trial-duration': ('partially_reproduced', 'not_reproduced'), 'fig3s3-other-classifiers': ('blocked', 'reproduced')}
```

**Agent calls Bash**

```bash
python - <<'EOF'
import yaml
P="attempts/ibl-2021-02.yaml"; d=yaml.safe_load(open(P)); O={o["claim"]:o for o in d["outcomes"]}
o=O["fig2g-days-to-proficiency"]
o["notes"]=o["notes"].replace("Measured values are those of reading B, the reading the earlier version of this record used; the two readings match the same values.","Measured values are those of reading B; under both readings the mean and maximum are within tolerance and the s.d. and minimum are not.")
o=O["fig3s5-first-full-sessions"]
o["notes"]=o["notes"].replace("under Holm-Sidak three of these variants have a p below 0.05","under Holm-Sidak four of these five variants have a p below 0.05")
yaml.safe_dump(d, open(P,"w"), sort_keys=False, width=120, allow_unicode=True)
EOF
grep -n "Holm-Sidak four\|under both readings the mean" attempts/ibl-2021-02.yaml | cut -c1-80; date -u
```

```
415:    P1b); under Holm-Sidak four of these five variants have a p below 0.05. 
Sat Dec 12 06:27:12 UTC 2026
```

**Agent calls Bash**

```bash
grep -n "Measured values are those of reading B" attempts/ibl-2021-02.yaml; sed -n '/claim: fig2g-days-to-proficiency/,/deviations/p' attempts/ibl-2021-02.yaml
```

```
60:    mean 19.45 (also within tolerance), s.d. 10.80, min 5, max 58. Measured values are those of reading B; under both readings
- claim: fig2g-days-to-proficiency
  outcome: partially_reproduced
  notebook: ibl_2021.ipynb
  output: claim:fig2g-days-to-proficiency
  measured:
  - 18.45
  - 10.8
  - 4
  - 57
  notes: Over 82 complete-history mice reaching P1, reading B (days before the P1 day) gives mean 18.45, s.d. 10.80, min 4,
    max 57; the mean and maximum are within tolerance, the s.d. (13.0 +- 1.3) and minimum (3 +- 0.3) are not. Reading A gives
    mean 19.45 (also within tolerance), s.d. 10.80, min 5, max 58. Measured values are those of reading B; under both readings
    the mean and maximum are within tolerance and the s.d. and minimum are not. With the pipeline's check of the current session
    only (a variant), reading B gives 17.31, 10.26, 3 and 48.
  deviations:
```

**Agent calls Bash**

```bash
cat > $TMPDIR/ver.py <<'PYEOF'
import yaml
P = "attempts/ibl-2021-02.yaml"
d = yaml.safe_load(open(P))
U = "Outcome unchanged."
rows = [
("cohort-counts", True, "not_reproduced", "Cell 18 finds 178 mice started, 115 reached P1 and 79 reached P2. All three are outside tolerance (206±20.6, 140±14, 98±9.8). The dataset starts on 2019-06-11, so it holds only part of the cohort; the criterion still judges the claim on the counts. (Point 1) PROJECT, CUTOFF_DATE and EXCLUDED_SESSION are defined but never used; the 2 of 178 mice whose subject projects do not include ibl_neuropixel_brainwide_01 stay in every selection.",
 "Outcome unchanged. The two mice outside project ibl_neuropixel_brainwide_01 (SWC_029, SWC_030) are now left out (point 1), and the notebook prints that no session falls after the cutoff and that the excluded session is absent; the counts are 176, 113 and 79. The notebook now also prints each complete-history mouse's P1 date and the mice whose recomputed P1 falls after their first biased session: 5 of 82 complete-history mice, 28 of 113 in all (C)."),
("fig2g-days-to-proficiency", True, "partially_reproduced", "Cell 21, main P1, reading B (n=84): mean 19.29, s.d. 11.95 and max 57 are in tolerance; min 4 is not (3±0.3). Under the pipeline variant (c) with reading B, all four are in tolerance (18.15, 11.53, 3, 54).",
 "Outcome unchanged. With the project filter, 82 mice give 18.45, 10.80, 4 and 57 under reading B; the s.d. is now also outside tolerance, and under variant (c) the maximum (48) is. The notebook now prints the gaps in each mouse's session dates before P1 (C): 17 of 82 mice have a gap of more than 7 days, most of them in August and September 2019; whether the archive lacks sessions there cannot be told from the files."),
("fig2g-days-differ-across-labs", False, "not_reproduced", "Cell 23: Kruskal-Wallis p=0.016 (needs <0.001). The Lab 6 IQR is 8.0 against 22±2.2.",
 "Changed to not reproduced. After the round-1 changes p is 0.0501 and the Lab 6 interquartile range 5.0 days, so the labs do not differ even at 0.05."),
("fig2s1-trials-to-proficiency", True, "partially_reproduced", "Cell 25: the 7.4k figure gives 7338 (in tolerance). Reading B mean 11410 and s.d. 7941 are in tolerance. Min 1687 and max 36855 are out under every reading.",
 "Outcome unchanged. Reading B gives mean 10864 (in tolerance) and s.d. 7188 (now out); the 7.4k measure, now with the code's medfilt and day count, gives 7301 (in tolerance)."),
("fig2h-proportion-learned-40-days", True, "reproduced", "Cell 27: 0.740 at day 40 (main), inside 0.8±0.08, and 1.0 at the last day. The variant gives 0.805.",
 "Outcome unchanged: 0.758 at day 40 over 136 mice."),
("fig2bc-threshold-bias-iqr", False, "not_reproduced", "Cell 30: no reading puts all eight bounds in tolerance. The bias bounds are clearly out (−10.0/6.7 early, about −8.9/7.8 late), and so is the early threshold 75th percentile (25.0 against 29±2.9). (Point 6) The pandas centred rolling median with min_periods=1 is called a standard choice; the paper's code may filter differently at the series edges.",
 "Changed to not reproduced. The fits now use the code's scipy medfilt (which pads with zeros) and its day origin (points 4 and 6; figure2af_learning_curves_all_parameters.py was read at the cited commit); the rolling median is a variant. Four of eight bounds are within tolerance at best, the bias ranges differ under every reading, and with the code's filter over days 11-40 the threshold range does not narrow. That basic-task days are the paper's 50:50 days still rests on the claims file's answer (C)."),
("fig2-abs-bias-threshold-during-training", True, "reproduced", "Cell 32, pooled reading: mean |bias| 9.54 and mean threshold 18.53 (or 18.18), both in tolerance. The criterion judges the means only. The s.d.s (7.5 against 12.1, 8.9 against 11.7) are far off.",
 "Outcome unchanged, but it now rests on the unfiltered reading the criterion allows (mean absolute bias 9.68, threshold 18.23); with the code's medfilt the mean absolute bias is 8.40, outside tolerance. The notes say so."),
("fig2s2-variability-decreases", True, "reproduced", "Cell 34, reading 2: means 80.89 → 85.45 and s.d. 17.33 → 9.11, all four in tolerance. The margin is thin (9.11 against a lower bound of 9.09) and only n=14 mice remain at day 40. Readings 1 and 3 fail on the s.d.s. (Point 4) perf_by_day(only_basic=True) recounts training days over basic-only days, while cell 30 counts all days; the reproduction rests on this choice, on n=14 mice and on a 0.02 margin, and the all-days count was not run.",
 "Changed to partially reproduced. The day count is now the code's (the pipeline's training day over all dates, re-zeroed at the first day with more than 100 trials) with the code's medfilt; the recount over 50:50 days and the rolling median are shown as variants. With this and the project filter no reading has all four values within tolerance (reading 2: s.d. 15.45 and 8.40); the mean rises and the s.d. falls under every reading."),
("early-sessions-predict-slow-learners", False, "blocked", "Cell 36: the readings disagree, as the criterion foresees. Bottom-quartile recall runs from 0.14–0.24 (two-class) to 0.43–0.52 (four-class, raw performances), and top-as-bottom from 0 to 0.19. Blocked (methods_underspecified).",
 "Changed to blocked (methods_underspecified), as the verifier reads the criterion. After the round-1 changes one reading gives a recall of 0.524 under the claim's seed, within tolerance, and the others 0.190 to 0.429. The finding asking the authors for the method (8) stays."),
("fig3c-easy-errors-basic", True, "partially_reproduced", "Cell 40: s.d. 3.82 is in tolerance. The mean 8.49 falls just outside 9.5±0.95 (the lower bound is 8.55). (Point 8) 2 complete-history mice with a P1 drop out of S1 without explanation, presumably because their P1 falls on a non-basic session.",
 "Outcome unchanged (8.37 +- 3.79 over 80 mice). The notebook now names the two mice that drop out of S1 (point 8): CSH_ZAD_011 and SWC_014 have only biased sessions on their S1 days."),
("fig3de-threshold-bias-basic", True, "reproduced", "Cell 42, reading 1 (over mice): threshold 14.05±3.90 and bias −0.33±8.11, all four in tolerance.",
 "Outcome unchanged (14.00 +- 3.94 and -0.64 +- 7.97 over 80 mice); still marked as resting on the complete-history selection."),
("fig3cde-no-lab-difference-medians", True, "reproduced", "Cell 44: corrected p is 0.20 (performance), 0.53 (threshold) and 0.81 (bias), all ≥0.05.",
 "Outcome unchanged (0.3314, 0.4414, 0.6053)."),
("fig3cde-no-lab-difference-variances", True, "reproduced", "Cell 46: corrected Levene p is 0.21, 0.32 and 0.21.",
 "Outcome unchanged (0.2322, 0.2523, 0.3311)."),
("fig3s2a-trial-duration", False, "not_reproduced", "Cell 48: median 419 ms, just below 468±46.8 (lower bound 421.2). Kruskal-Wallis p=0.067 uncorrected and 0.13 corrected, so not <0.05 under either reading. (C) 257,021 trials (6%) have no stimOn time and drop silently from trial durations; a table of missing stimOn by lab within S1 would let the verifier judge this claim.",
 "Changed to not reproduced: neither the median (419.0 ms) nor the lab test (p 0.0798, corrected 0.1596) matches. The notebook now prints missing stimOn by lab, within S1 and over the dataset (C): within S1 Lab 4 lacks it on 14.9% of trials with a response, the other labs on 0.02% to 0.53%. This is a new finding (9)."),
("fig3s2b-trials-per-session", True, "partially_reproduced", "Cell 50: mean 707 is in tolerance; s.d. 195.7 is out (223±22.3). ANOVA p=1.05e-4 is not <1e-6. Every significant Tukey pair involves Lab 7, so the \"one lab\" part holds.",
 "Outcome unchanged (707.4, s.d. 198.1, ANOVA p 0.000141; every significant Tukey pair involves Lab 7)."),
("fig3f-classifier-chance-basic", True, "reproduced", "Cell 54: accuracy 0.144±0.065; the 2.5th percentile (0.029) is below the null mean (0.107). The notebook's chance level (0.107, 5 mice/lab) agrees with the paper's 0.11.",
 "Outcome unchanged (accuracy 0.144, 2.5th percentile 0.029, null 0.106)."),
("fig3f-positive-control", True, "reproduced", "Cell 58: the 2.5th percentile (0.257) is above the null (0.116). Off-diagonal confusion is 0.344 within a time zone and 0 across zones.",
 "Outcome unchanged (2.5th percentile 0.257, null 0.116; confusion 0.346 within a time zone)."),
("fig3s3-other-classifiers", False, "blocked", "Blocked (too_large), but testable in part. Cell 60 times Logistic Regression at about 23 min for one seed and 2000 subsamples. (Point 2) \"too_large\" is overstated: fewer subsamples, or n_jobs for the Random Forest, would also settle the 2.5th-percentile-versus-null rule. At least the Logistic Regression half was testable.",
 "Tested, and changed to reproduced. Both classifiers now run in four processes with a leave-one-out loop that gives the same predictions as before, on the same draws: 1000 (Logistic Regression) and 100 (Random Forest) subsamples under the claim's seed, 100 and 25 under each other seed, about 12 minutes in all. Neither is above chance under any of the five seeds."),
("lab-link", True, "reproduced", "Cell 56: the 7 institutions map one to one onto Labs 1–7. The stored start hours do not show the time-zone offsets (NY minus Europe is −1 h), so they are local times labelled +00:00. This is reported, as the criterion asks.",
 U),
("fig3s1a-choice-consistency-basic", True, "reproduced", "Cell 64: p=0.45 (0.45–0.46 over seeds). The code variant gives p=0.39.",
 "Outcome unchanged (p 0.4415). The variance now uses ddof 1 and p counts the shuffles strictly above the data, as the code does."),
("fig3s1bc-choice-consistency-full", False, "not_reproduced", "Cell 66: (b) p=0.024 fails; (c) p=0.14 passes. (Point 3) The 50:50 block is dropped (S2b keeps prob_left 0.2 and 0.8 only) without saying so. The legend says \"each stimulus and prior block\", which allows including it, and p=0.024 is close enough to 0.05 that this choice could flip the outcome.",
 "(b) now includes the 50:50 block, as the code's choice_variability_full does (it pivots on every probabilityLeft) and the legend allows; p is 0.0338, and 0.0238 without it, so the choice does not flip the outcome. The outcome is kept as partially reproduced, since the bias-shift half holds (p 0.1406) and the claim's two parts are separate statements; the verifier would give not reproduced, and the disagreement is recorded here."),
("fig3s4-looser-criterion", True, "partially_reproduced", "Cell 69: 92 mice (103 counting all) against 150±15. Trials per session differs (p_fdr 0.002), but so does trials per minute (0.002). The classifier is not above chance.",
 "Outcome unchanged (90 mice; trials per minute also differs, corrected p 0.0024)."),
("fig3s5-first-full-sessions", True, "not_reproduced", "Cell 72: uncorrected Kruskal-Wallis p<0.05 for all three thresholds (0.022, 0.045, 0.036) and for performance at 100% (0.0135). Under the code's Holm-Sidak variant all seven are ≥0.05. The classifier is not above chance under the claim's seed, but is under 1 of the 5 seeds. (Point 5) The variants the criterion asks to show were not run: the code's P1b, days 1–3 after P1b, and the classifier's days −1 to 3. The classifier's verdict also changes with the seed.",
 "Outcome unchanged. The variants the criterion names are now run (point 5): the code's P1b (first biased session at or after the first session meeting 1b), days 1 to 3 after P1b, and the classifier's days -1 to 3; each gives three or four of the seven p values below 0.05, and four of the five have a Holm-Sidak p below 0.05. The classifier's verdict still turns on the seed (its 2.5th percentile equals the null mean to three decimals); the outcome does not, since the threshold and performance tests fail under every seed."),
("fig3s5a-prior-used-from-first-sessions", True, "reproduced", "Cell 74: median paired difference (80:20 minus 20:80) 4.42 >0, Wilcoxon p=1.7e-13, 69 of 73 mice positive.",
 "Outcome unchanged (4.48, p 3.14e-13, 68 of 71)."),
("full-task-training-time", True, "partially_reproduced", "Cell 77 (n=61): mean days 29.89 and mean trials 19896 are in tolerance. Both s.d.s and all min/max values are out (max 64 days and 43500 trials against 81 and 61316).",
 "Outcome unchanged (29.89 days, 19905 trials)."),
("fig4cd-biasshift-largest-at-zero", True, "reproduced", "Cell 79: mean shift at 0% is 28.50, and each of the 7 lab means is highest at 0%.", U),
("fig4de-biasshift-no-lab-difference", True, "reproduced", "Cell 81: F(6,54)=1.76, p=0.124.", U),
("fig4f-threshold-unchanged-by-block", True, "reproduced", "Cell 83: p=0.91.", U),
("fig4gh-lapses-change-with-block", True, "partially_reproduced", "Cell 85: both directions hold, but p=2.05e-6 (needs <1e-6) and p=2.07e-5 (needs <1e-7).", U),
("fig4i-bias-shifts-with-block", True, "partially_reproduced", "Cell 87: all 61 mice shift the expected way, p=1.1e-11. That is the smallest p this test can give with n=61, so the 1e-16 bound cannot be reached with this sample.", U),
("fig4fi-no-lab-difference", True, "reproduced", "Cell 89: all eight FDR-corrected p ≥0.097.", U),
("fig4j-classifier-chance-full", True, "reproduced", "Cell 91: 2.5th percentile 0.086, null mean 0.103.", U),
("fig5cf-glm-weights", True, "reproduced", "Cell 95, code sessions: rewarded 0.203/0.430 and unrewarded 0.299/0.441 are all in tolerance (0.299 barely). The 100% weight is >3 and the weights rise with contrast. Under sessions (b), full-task unrewarded (0.390) is out.",
 "Outcome unchanged (0.203, 0.432, 0.304, 0.446)."),
("fig5dg-history-weights-higher-full", True, "reproduced", "Reproduced (code sessions). Cell 97: t(70)=10.0 and 3.5, both p<0.001. Under the Methods reading (b), unrewarded gives t=1.0, p=0.31.",
 "Outcome unchanged (t(68) = 9.89 and 3.51)."),
("fig5s2-glm-accuracy", True, "reproduced", "Cell 99: accuracy 81.9 (basic) and 83.4 (full) under the legend reading; condition numbers 2.37 and 3.14, all in tolerance.",
 "Outcome unchanged (81.91, 83.60; 2.38, 3.14)."),
("fig5s2-weights-similar-across-labs", True, "not_reproduced", "Cell 101: 6 of 19 tests have p<0.05 (10 of 19 under sessions b); more than two counts as not reproduced.",
 "Outcome unchanged (6 of 19; 7 of 19 under sessions b)."),
("fig5s1b-win-stay-lose-switch", True, "reproduced", "Cell 105: both conditions hold in 0.59 of mice (basic) and 0.86 (full). (Point 7) The filter dropping signed contrasts with fewer than 100 trials pools both tasks; the criterion applies it after splitting by task.",
 "Outcome unchanged (0.60 and 0.86). The filter per task is now shown as a variant (point 7) and changes nothing, since no contrast has fewer than 100 trials in either task. The code (suppfig_history_strategy.py) counts over both tasks pooled, which stays the main reading."),
("fig5s1c-updating-by-contrast", True, "reproduced", "Cell 107: after 0/6.25% against 100%, 9.91 > 5.42 (basic) and 9.29 > 6.59 (full).",
 "Outcome unchanged (9.91 > 5.53 and 9.48 > 6.80)."),
("session-end-criteria", True, "not_reproduced", "Cell 110: 6613 sessions against 10903±1090; median 15 and m.a.d. 13 extra trials are out of tolerance. Only the count of sessions meeting a criterion (5463) is in, and that is 83% of sessions against the paper's 51%.",
 "Outcome unchanged (6465 sessions of the paper's mice; 5321 met a criterion; median 15.0, m.a.d. 13.0)."),
]
assert [r[0] for r in rows] == [o["claim"] for o in d["outcomes"]]
res = [dict(claim=c, agrees=a, outcome=o, reason=r, response=s) for c, a, o, r, s in rows]
d["verifications"] = [dict(
    date="2026-12-12", kind="agent",
    by="Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)",
    reviewed=("Round 1. The executed notebook with the conclusion cells and the summary removed, the helper module ibl_behavior.py "
              "and the claims file, with the paper's full text. The verifier tested helper functions on synthetic inputs "
              "(gnb_loo_accuracy against scikit-learn's GaussianNB, lab_classifier on random features, psych_fit on known "
              "parameters) and checked the archive's asset paths. It had no attempt record. Its report is "
              "transcripts/ibl-2021/verifier-1-report.md. The duplicated session (point 9) is now kept under CSHL_015, whose "
              "session it is; the record's first finding says so."),
    results=res)]
yaml.safe_dump(d, open(P, "w"), sort_keys=False, width=120, allow_unicode=True)
PYEOF
python $TMPDIR/ver.py && python tools/entry.py check entries/ibl-2021 2>&1 | tail -5; date -u
```

```
0 error(s)
Sat Dec 12 06:28:36 UTC 2026
```

**Agent calls Bash**

```bash
grep -n "—\|rather" attempts/ibl-2021-02.yaml entries/ibl-2021/README.md entries/ibl-2021/ibl_2021.ipynb entries/ibl-2021/ibl_behavior.py | head; python tools/entry.py all entries/ibl-2021 2>&1 | tail -4; python tools/entry.py handover entries/ibl-2021 2>&1 | tail -2
```

```
0 error(s)
pass  ibl_2021.ipynb  (2408 s, reused)
reused the executed copies of 2026-12-12 06:25 UTC: nothing the run reads has changed since (hash 181d36a4a509). Nothing was executed and no environment was built; --fresh runs it again.
wrote executed/ibl-2021/handover
```

**Agent calls Bash**

```bash
python - <<'EOF'
import yaml
P="attempts/ibl-2021-02.yaml"; d=yaml.safe_load(open(P))
f=d["findings"][7]; assert f["kind"]=="methods_unavailable"
assert "Here no reading gives\n" in f["statement"] or "Here no reading gives 53%." in f["statement"].replace("\n"," ")
f["statement"]=f["statement"].replace("Here no reading gives 53%.","Here the readings disagree: one gives a bottom-quartile recall of 0.524, the others 0.190 to 0.429.")
assert "0.524" in f["statement"]
yaml.safe_dump(d, open(P,"w"), sort_keys=False, width=120, allow_unicode=True)
EOF
python tools/entry.py check entries/ibl-2021 2>&1 | tail -1; git -C . status --short 2>/dev/null | head
```

```
0 error(s)
```

**Agent**

I've answered all ten of the verifier's points and changed six outcomes. The entry passes `check`, and a clean run of `python tools/entry.py all entries/ibl-2021` passed in 2408 s (about 40 minutes). Its outputs match my development run exactly, and every conclusion matches the new numbers. Nothing is committed.

**Outcomes changed** (round 1, so changes were allowed):

| Claim | Was | Now | Why |
|---|---|---|---|
| fig3s3-other-classifiers | blocked, too large | reproduced | Logistic Regression and Random Forest now run in about 12 min (four processes, a faster leave-one-out, fewer subsamples). Neither is above chance under any of the five seeds. |
| early-sessions-predict-slow-learners | not reproduced | blocked, methods underspecified | As the verifier read the criterion: one reading gives 0.524 (in tolerance), the others 0.190 to 0.429. |
| fig2g-days-differ-across-labs | partially | not reproduced | p is now 0.0501, so the labs don't differ even at 0.05. |
| fig2bc-threshold-bias-iqr | partially | not reproduced | Under the code's own median filter, at most 4 of 8 bounds match and the threshold range does not narrow. |
| fig3s2a-trial-duration | partially | not reproduced | Median 419 ms (out of tolerance) and lab test p = 0.08. |
| fig2s2-variability-decreases | reproduced | partially reproduced | With the code's day count and filter, the s.d. values fall below tolerance under every reading. |

The new totals are 18 reproduced, 12 partially reproduced, 8 not reproduced and 1 blocked.

**Corrected or added**
- **Paper's mouse selection (point 1):** the two mice outside project ibl_neuropixel_brainwide_01 (SWC_029, SWC_030) are now left out, leaving 176. The notebook prints that the cutoff date and the excluded session don't affect this dataset.
- **Duplicated session (point 9):** it belongs to CSHL_015. It is a full-task session with all contrasts, and CSHL_015 was on that task that week while CSHL_013 was at stage 1. Only the CSHL_013 copy is left out now, and finding 1 says so; it stays rated critical for round 2.
- **Figure 2 method (points 4 and 6):** I read the paper's code at the cited commit. Figure 2 now uses its scipy `medfilt` and its training-day count; the pandas rolling median and recounted days are shown as variants. fig2-abs-bias stays reproduced, but now only under the unfiltered reading the criterion allows; with the code's filter the mean absolute bias is 8.40, out of tolerance.
- **fig3s1bc (point 3):** the 50:50 block is now included, as the code does it. p = 0.034, and 0.024 without it, so that choice doesn't change the outcome.
- **fig3s5 variants (point 5):** all session variants the criterion names now run. Each gives three or four of the seven p values below 0.05, so it stays not reproduced.
- **fig5s1b (point 7):** the per-task contrast filter is shown as a variant; it changes nothing. **S1 drop-outs (point 8):** the two mice are named (CSH_ZAD_011 and SWC_014, which have only full-task sessions on their S1 days).
- **Outputs the verifier asked for:**
  - per-mouse proficiency dates;
  - date gaps before proficiency (17 of 82 mice have a gap over 7 days);
  - mice whose recomputed proficiency falls after their first full-task session (5 complete-history mice, 28 in all);
  - missing stimulus-onset times by lab.
- **New finding 9 (minor):** stimulus-onset times are missing on 6% of trials, unevenly by lab. Within the proficiency sessions, Lab 4 lacks them on 14.9% of trials with a response.
- **Record:** round 1 is under `verifications`, with the verifier's reasons quoted and my response for each claim. Notes, measured values, deviations, the README (outcomes, and runtime now about 45 minutes) and the notebook summary are updated.

**Disagreement kept**
- **fig3s1bc:** I kept partially reproduced; the verifier would give not reproduced. The bias-shift half holds (p = 0.14), so the claim holds in part.

**Not done**
- **No reader questions:** the verifier reported no place where the claims file misreads the paper.
- **Fewer classifier subsamples:** fig3s3 draws 1000 and 100 subsamples under its seed, not the code's 2000, to stay within the time limit. This is recorded as a deviation.
- **50:50 days:** that the basic-task days are the paper's 50:50 days still rests on the claims file's answer; the files can't confirm it.
- **Trial-duration mean:** the mean over mice is 468.6 ms, matching the paper's "468", but the paper's text and code both say median. I noted it and did not raise a question.

## End of run

72 turns, 104 minutes, $6.17 at API prices, result: success.
