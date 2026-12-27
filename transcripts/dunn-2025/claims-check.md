# dunn-2025 · claims-check · run 48200841201

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  ls paper/ | grep -i dunn; sed -n '/Reader/,/^## /p' docs/protocol.md | head -120; cat claims/dunn-2025.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  ls paper/; awk '/^## Reader/,/^## Author/' docs/protocol.md
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  python tools/claims_check.py claims/dunn-2025.yaml paper/10.1016-j.cub.2025.10.018.txt; wc -l claims/dunn-2025.yaml paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.cub.2025.10.018.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "claims/dunn-2025.yaml"
}
```

```
1	# Claims for Dunn, Costello, Borchardt, Sprague, Chiu, Miller, L'Etoile & Kato (2025), Current
2	# Biology 35, "Short-term memory by distributed neural network oscillators in a simple nervous
3	# system" (doi:10.1016/j.cub.2025.10.018), tested on dandiset 001623.
4	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-09,
5	# protocol as stated in docs/protocol.md (Reader), version pilot-20.
6	#
7	# Text read. The accepted author manuscript as served by PubMed Central (PMC12829590, JATS),
8	# under paper/: Summary, Results, Discussion, STAR Methods and the figure legends. The
9	# Supplemental Information (mmc2.pdf from the publisher, pages 18 to 28) was read from its
10	# extracted text: Figures S1 to S6 with their legends, Table S1 (strains) and Table S2 (every
11	# statistical comparison, with exact p-values and n). Figure-internal text that the extraction
12	# kept (S1B "84 worms, 945 turns", S1C "worms 124, total V 927, total D 403", the S6A counts
13	# 38, 24, 30 and 65 with p=0.35) is used; the S6A table layout was lost in extraction (no PDF
14	# renderer was available) and is settled below from the counts. Table S1 numbers the figures as
15	# an earlier draft did (FC121 "Figure 4" is the SMD/RIV stimulation of Figure 5, FC128 "Figure
16	# 3" the RIA stimulation of Figure 5, FC134 "Figure 1b, Figure 2" the AWA strain of Figures 1B
17	# and 3). Table S2 likewise labels the Figure 5I regression "4 I" and the Figure 4J/K tests "4 J",
18	# "4 K".
19	#
20	# Code read. github.com/focolab/2025-dunn-et-al-curr-biol at commit
[... 937 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.cub.2025.10.018.txt",
 "offset": 208,
 "limit": 670
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  python -c "
from scipy.stats import chi2_contingency as c, fisher_exact as f
for t in ([[38,24],[65,30]],[[38,24],[30,65]],[[38,30],[24,65]]):
  print(t, c(t,correction=False)[1], c(t)[1], f(t)[1])
"; ls ..; ls tools
```

```
Traceback (most recent call last):
  File "<string>", line 2, in <module>
    from scipy.stats import chi2_contingency as c, fisher_exact as f
ModuleNotFoundError: No module named 'scipy'
encore-registry
__pycache__
agent_run.py
archive_transcripts.sh
archives
author_notes.py
authors.py
backfill_summaries.py
blind.sh
build_dryad_targets.py
build_ebrains_targets.py
build_figshare_targets.py
build_openneuro_targets.py
build_osf_targets.py
build_physionet_targets.py
build_reuse_targets.py
[... 38 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -c "
import math
def chi(t):
  a,b=t[0];c,d=t[1];n=a+b+c+d
  x=n*(a*d-b*c)**2/((a+b)*(c+d)*(a+c)*(b+d))
  return x, math.erfc(math.sqrt(x/2))
for t in ([[38,24],[65,30]],[[38,24],[30,65]],[[38,65],[24,30]]): print(t,chi(t))
"; git -C  log --oneline -3; timeout 20 git ls-remote https://github.com/focolab/2025-dunn-et-al-curr-biol 2>&1 | head -3
```

```
[[38, 24], [65, 30]] (0.8453799704397229, 0.3578626158603838)
[[38, 24], [30, 65]] (13.488434136745825, 0.0002400384233005082)
[[38, 65], [24, 30]] (0.8453799704397229, 0.3578626158603838)
a90d02d Agent run on dunn-2025: claims (success)
98016334b89ef087bdf39de938dad52a2cc8a47a	HEAD
98016334b89ef087bdf39de938dad52a2cc8a47a	refs/heads/main
```

**Agent**

Checker passes (28 claims, 0 problems). The S6A chi-square reading checks out (p = 0.358). I'll clone the paper's code and spot-check what the claims say about it.

**Agent calls Bash**

```bash
cd $TMPDIR && git clone -q https://github.com/focolab/2025-dunn-et-al-curr-biol code && cd code && git log -1 --format='%H %ci' && ls 20250915_paper_submission
```

```
98016334b89ef087bdf39de938dad52a2cc8a47a 2025-10-14 19:48:11 -0700
__pycache__
analysislib
data
figure_1.ipynb
figure_2.ipynb
figure_3.ipynb
figure_4.ipynb
figure_5.ipynb
figure_6.ipynb
figure_supplemental.ipynb
shared_globals_and_stylization_paper_20250915.py
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/20250915_paper_submission && python3 - <<'EOF'
import json
for f in ['figure_3.ipynb','figure_4.ipynb','figure_6.ipynb']:
    nb=json.load(open(f))
    for i,c in enumerate(nb['cells']):
        if c['cell_type']!='code': continue
        s=''.join(c['source'])
        open(f'{f}.cell{i}.py','w').write(s)
EOF
grep -n "feature_set\|set_names\|names *=\|'proj(headswing)\|REV onset" figure_3.ipynb.cell*.py | head -40
```

```
figure_3.ipynb.cell11.py:44:ax.set_ylabel('$\phi (\Delta proj_{DOR/VEN})$ at REV onset (rad)')
figure_3.ipynb.cell13.py:114:cols_to_include_combinations_names = [
figure_3.ipynb.cell13.py:119:    'PC_DV at REV onset',
figure_3.ipynb.cell13.py:120:    'PC_DV at stim \n+ REV onset',
figure_3.ipynb.cell16.py:78:# ax.set_title('Activity at last stim and REV onset', fontsize=12)
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/20250915_paper_submission && sed -n 1,140p figure_3.ipynb.cell13.py
```

```
# figure 2 forward prediction of turn based on various features
def dataframe_features_to_matrix(df, cols_to_include, circ_cols_to_include=[], rev_codes_to_include=None):

    # get subset of dataframe, note trials may be removed if feature for a trial is nan
    view = df.copy()
    if rev_codes_to_include is not None:
        view = view[view['rev_code'].isin(rev_codes_to_include)]
    
    # first add turn labels
    arr_list = []
    class_labels = view['turn'].replace({'V': 0, 'D': 1}).values
    arr_list.append(class_labels)

    # add circular variables
    for col in circ_cols_to_include:
        cos_col = np.cos(view[col])
        sin_col = np.sin(view[col])
        arr_list.append(cos_col)
        arr_list.append(sin_col)

[... 121 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/20250915_paper_submission && sed -n 140,260p figure_3.ipynb.cell13.py; echo ======; cat figure_3.ipynb.cell9.py | head -80
```

```
# for shuffle_labels in [False, True]:
    for shuffle_labels in shuffle_labels_list:
        iter_acc_list = []
        for i in range(num_iters):

            # possibly shuffle labels
            if shuffle_labels:

                # if random state is provided, seed with that, otherwise generate one
                if random_state is not None: random.seed(random_state + i) 
                else: random.seed(random.randint(0, 10000))
                mylist = class_labels.tolist()
                random.shuffle(mylist)
                class_labels = np.array(mylist)

            if random_state is None: rs = random.randint(0, 10000)
            else: rs = random_state + i

            # fit model
            model = KNeighborsClassifier(knn_param)
[... 152 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/20250915_paper_submission && grep -ln "Logit" figure_3.ipynb.cell*.py; grep -n "Logit\|sin(\|target_feat\|read_csv" $(grep -ln "Logit" figure_3.ipynb.cell*.py) | head; grep -rn "butter" --include=*.py .. | head
```

```
figure_3.ipynb.cell9.py
6:target_feat = 'PC_DV_phase_deriv_at_stim_onset'
14:rev_df = pd.read_csv('./data/20241203_rev_df_butterlp.csv')
15:mdf = pd.read_csv('./data/20241108_rev_code_labeling.csv')
20:stim_before_rev_df = rev_df[rev_df['rev_code'].isin(rev_codes_to_examine)]
33:data = view[target_feat]
34:counts_v, bin_edges_v = np.histogram(view[target_feat], bins=bins)
38:counts_all, bin_edges_all = np.histogram(view[target_feat], bins=bins)
62:ax.set_xlabel(target_feat, fontsize=12)
92:view = view[[target_feat, 'turn']]
94:data = view[target_feat].values
../lib/wbliveDataClass.py:12:from scipy.signal import butter, sosfilt
../lib/wbliveDataClass.py:789:                elif smooth_type == 'butter_lp':
../lib/wbliveDataClass.py:794:                    sos = butter(2, high, btype='lowpass', output='sos', fs=fps)
../lib/wbliveDataClass.py:1043:                    elif smooth_type == 'butter_lp':
../lib/wbliveDataClass.py:1048:                        sos = butter(2, high, btype='lowpass', output='sos', fs=fps)
../lib/wbliveDataClass.py:1071:                    elif smooth_type == 'butter_lp':
../lib/wbliveDataClass.py:1076:                        sos = butter(2, high, btype='lowpass', output='sos', fs=fps)
../lib/wbliveDataClass.py:1112:            elif smooth_type == 'butter_lp':
../lib/wbliveDataClass.py:1117:                sos = butter(2, high, btype='lowpass', output='sos', fs=fps)
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/20250915_paper_submission && sed -n 85,140p figure_3.ipynb.cell9.py; echo ====; sed -n 1,40p figure_3.ipynb.cell5.py; sed -n 780,800p ../lib/wbliveDataClass.py
```

```
num_trials = view.shape[0]
print('num_worms: {}'.format(len(num_worms)))
print('num_trials: {}'.format(num_trials))

##### circular reg
view = stim_before_rev_df.copy()
# just get our target feat and turn columns
view = view[[target_feat, 'turn']]
view = view.dropna()
data = view[target_feat].values
turns = view['turn'].values

# note ratio is most impacted at pi/2 and 3pi/2 so we look at the sine term
X = np.column_stack([np.sin(data)])  # Encode phase cyclically
y = (turns == "D").astype(int)  # 1 for dorsal, 0 for ventral

import statsmodels.api as sm
model = sm.Logit(y, sm.add_constant(X)).fit()
print(model.summary())  # Check significance of phase predictors

[... 68 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/20250915_paper_submission && grep -n "amp\|ks_2samp\|kstest" figure_4.ipynb.cell*.py | head -40; echo ===; grep -n "ks_2samp\|kstest\|k *= \|kappa" figure_6.ipynb.cell*.py | head -20
```

```
===
figure_6.ipynb.cell7.py:43:from scipy.stats import ks_2samp
figure_6.ipynb.cell7.py:44:ks_stat, ks_p = ks_2samp(v1_positive_intervals/fast_hco_period, nesting_k0)
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/20250915_paper_submission && ls figure_4.ipynb.cell* | head; grep -n "loading\|weight\|A_\|abs(" figure_4.ipynb.cell*.py | head -40; grep -n "nesting_k0" figure_6.ipynb.cell*.py | head
```

```
figure_4.ipynb.cell0.py
figure_4.ipynb.cell1.py
figure_4.ipynb.cell10.py
figure_4.ipynb.cell11.py
figure_4.ipynb.cell12.py
figure_4.ipynb.cell13.py
figure_4.ipynb.cell14.py
figure_4.ipynb.cell2.py
figure_4.ipynb.cell3.py
figure_4.ipynb.cell4.py
figure_4.ipynb.cell10.py:18:# unpack weights and repack into convenient data structure
figure_4.ipynb.cell10.py:28:    loading_rev = view['loading_rev'].values[0]
figure_4.ipynb.cell10.py:29:    loading_rev_front = view['loading_rev_front'].values[0]
figure_4.ipynb.cell10.py:30:    loading_rev_back = view['loading_rev_back'].values[0]
figure_4.ipynb.cell10.py:42:        'loading_rev': loading_rev,
figure_4.ipynb.cell10.py:43:        'loading_rev_front': loading_rev_front,
figure_4.ipynb.cell10.py:44:        'loading_rev_back': loading_rev_back,
figure_4.ipynb.cell10.py:45:        'loading_rev_abs': np.abs(loading_rev),
figure_4.ipynb.cell10.py:46:        'loading_rev_front_abs': np.abs(loading_rev_front),
figure_4.ipynb.cell10.py:47:        'loading_rev_back_abs': np.abs(loading_rev_back),
[... 32 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/20250915_paper_submission && sed -n 88,200p figure_4.ipynb.cell10.py
```

```
# add to list
    mag_dict_list.append(magnitude_dict)
mag_df = pd.DataFrame(mag_dict_list)

# columns to plot
column_name_x1 = 'A_fit_rev_front_mean_absolute'
column_name_x2 = 'A_fit_rev_back_mean_absolute'
xlabel_str = '$\overline{A}_{headswing}|REV_{early}$(AU)'
ylabel_str = '$\overline{A}_{headswing}|REV_{late}$(AU)'

# grab data
view = mag_df.copy()
data_x1 = view[column_name_x1].values
data_x2 = view[column_name_x2].values

# plot correlation
fig = plt.figure(constrained_layout=True, figsize=(2.25,2.25))
ax = plt.gca()
ax.scatter(data_x1, data_x2, color='black', zorder=10, s=10, label='data')

[... 93 more lines not kept]
```

**Agent**

Code also confirms the Figure 4 mean absolute amplitude. It shows something the criterion misses: the Figure 6C k = 0 comparison durations are shifted by +0.5 before the KS test. Applying edits now.

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/dunn-2025.yaml",
 "old_string": "    is 9 to 11, at least 6 of the 8 locomotion classes named are among the 12 classes of\n    largest |mean r|, and OLQ",
 "new_string": "    is 9 to 11, at least 6 of the 8 locomotion classes named are among the 12 classes of\n    largest |mean r| (6 of 8 and the top 12 are choices standing for \"most\"), and OLQ"
}
```

```
The file claims/dunn-2025.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/dunn-2025.yaml",
 "old_string": "    r, SMDV is negative and among the three largest |mean r|, and at least 12 classes pass the\n    0.05 filter.",
 "new_string": "    r, SMDV is negative and among the three largest |mean r| (the top three is a choice for\n    \"large\"), and at least 12 pass the 0.05 filter. The paper says \"12+ neurons\", which may\n    count classes (as Figure 2F plots them) or identified neurons with their L/R suffix; both\n    are counted and either suffices."
}
```

```
The file claims/dunn-2025.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/dunn-2025.yaml",
 "old_string": "    the headswing projection, as the column name says, or (b) the projection itself. Curation",
 "new_string": "    the headswing projection, as the column name says, or (b) the projection itself. The cell\n    reads that column from 20241203_rev_df_butterlp.csv, whose name points to the second-order\n    Butterworth low-pass smoothing in lib/wbliveDataClass.py (cutoff 0.1 Hz by default), where\n    the decoders of fig3i-decode-at-stim use the box-smoothed table (fastsmooth); both\n    smoothings are run under each reading. Curation"
}
```

```
The file claims/dunn-2025.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/dunn-2025.yaml",
 "old_string": "    before onset; set 8 AVA z-score at onset. The code takes",
 "new_string": "    before onset; set 8 AVA z-score at onset. Table S2 names set 4 \"proj(headswing) at REV\n    onset\", but figure_3.ipynb cell 13 gives it the features before stimulation onset listed\n    here and names set 3 (features before REV onset) \"PC_DV at stim\"; the expected gain 0.135\n    belongs to the set of features listed here, whatever its name. As coded, the scaler is\n    applied only in the full-data fit, not inside cross_val_score, and the phase feature at\n    stimulation onset is shifted by 3 pi/16 when used. The code takes"
}
```

```
The file claims/dunn-2025.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/dunn-2025.yaml",
 "old_string": "    slow unit divided by the fast period, KS test between the two. The random seed",
 "new_string": "    slow unit divided by the fast period, KS test between the two. As coded (figure_6.ipynb\n    cell 7) the k = 0 ratios are shifted by +0.5 before the test (nesting_k0 = intervals /\n    period + 0.5), which the paper does not describe; the test is run with the shift (code)\n    and without it (the paper's text), and both are reported. The random seed"
}
```

```
The file claims/dunn-2025.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/dunn-2025.yaml",
 "old_string": "    applied only in the full-data fit, not inside cross_val_score, and the phase feature at\n    stimulation onset is shifted by 3 pi/16 when used. The code takes",
 "new_string": "    applied only in the full-data fit, not inside cross_val_score, so the cross-validated\n    accuracies are of the unscaled k-nearest-neighbour model. The code takes"
}
```

```
The file claims/dunn-2025.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd  grep -l "^checks:" claims/*.yaml | head -2 | xargs -I{} sh -c 'echo {}; sed -n "/^checks:/,\$p" {} | head -20'
```

```
claims/adams-2017.yaml
checks:
- date: 2026-12-03
  kind: agent
  model: claude-opus-5-5
  ready: true
  changes:
  - Header O1, table7-fig6-group-a. Added reading (e), metrics computed per fold and averaged over the ten folds, which "results from the ten k-folds were then averaged to produce a single estimation" (Data reliability and cross-validation, paragraph 1) allows; the criterion now names O1 a to e.
  - Header O3. Reading (b) named only version 0.19, released after the data collection ended (March 2017); it now names the 2017 releases 0.18 or 0.19.
  - Header O7. The reading asserted from outside the paper that the early-PD cohort of nqmitcsxpd typed at two visits; the paper says nothing of visits. Restated as the open treatment of a subject with more than one recording.
  - Header O8. The mapping put the semicolon and slash among the right-hand keys, while Table 6 says punctuation keys were removed from Group B. The mapping now covers letter keys only, punctuation dropped.
  - Header, standard choices. Folds were fixed as formed without shuffling, called unable to change the outcome; fold assignment can change it, and Pre-processing paragraph 2 says the data were separated randomly. Folds and split are now drawn at random with the stated seeds.
  - table3-all-participants. The statement gives Medium 70 and Severe 24 but expected lacked them; added (Table 3, 10%).
  - table3-analysis-subset. The statement gives 27 female and sidedness 7, 8 and 5 but expected lacked them; added (Table 3, 10%).
  - ensemble-better-than-single-models, lda-improves-accuracy, weight-1-2-optimal. Source cited Data reliability and cross-validation paragraph 3, which is ambiguous with the bulleted list; now the paragraph after the list.
  - abstract-two-groups-combined. Added. The abstract's headline result (96% sensitivity, 97% specificity, AUC 0.98 over both groups) had no claim; how the groups are combined is not said, so mean and pooled readings are named.
  - Open. Eq 1 and Eq 
[... 21 more lines not kept]
```

**Agent**

Now adding the missing claim (headswing oscillation persists, attenuated, during reversals) and the check entry.

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/dunn-2025.yaml",
 "old_string": "- id: fig4d-fwd-rev-phase-uncorrelated",
 "new_string": "- id: rev-headswing-internalized\n  statement: In paralyzed worms the headswing projection keeps oscillating during fictive\n    reversals, with a magnitude typically attenuated relative to forward crawling, and toward\n    the end of a reversal its magnitude typically increases over 1-2 oscillations.\n  source: Results, Internalized headswing oscillation phase is set after REV onset, paragraphs 1\n    and 2; Figures 2E, 3D, 4A, S2D and S2E\n  quote: We found that during REV epochs in paralyzed worms, headswing projection dynamics continue\n    to display oscillatory behavior; however, the magnitude is typically attenuated ... Toward the\n    end of a reversal epoch, the magnitude of the headswing projection oscillation typically\n    increases over the course of 1–2 oscillations\n  depends_on:\n  - fig4bc-fwd-rev-amplitude-frequency\n  - fig4fgh-early-late-rev\n  criterion: The paper reports no test or number for these observations; the measures are the\n    sine-fit amplitudes the paper fits (Sinusoid fitting; figure_4.ipynb cell 10 builds the\n    per-trial mean absolute amplitudes A_fit_fwd, A_fit_rev, A_fit_rev_front and\n    A_fit_rev_back), from the fits and trial filters of fig4bc-fwd-rev-amplitude-frequency and\n    fig4fgh-early-late-rev. (1) Persists, the REV sine fit to the proj(headswing) derivative\n    explains more variance than a linear fit (the comparison Figure S5A shows) in at least half\n    of REVs, a choice for \"continue to display oscillatory behavior\". (2) Attenuated, REV\n    amplitude below FWD amplitude over FWD-REV pairs by a two-sided Wilcoxon signed-rank test\n    at p < 0.05, and in more than half of pairs. (3) Late increase, late-half REV amplitude\n    above early-half amplitude by the same test. The tests and the half shares are choices,\n    standing for \"typically\". The reduced regularity the Results also describe is not judged.\n    Reproduced when all three hold; partially reproduced when two hold.\n- id: fig4d-fwd-rev-phase-uncorrelated"
}
```

```
The file claims/dunn-2025.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd  cat >> claims/dunn-2025.yaml <<'EOF'
checks:
- date: 2026-12-09
  kind: agent
  model: claude-opus-5-5
  ready: true
  changes:
  - rev-headswing-internalized. Added. The Results finding that the headswing oscillation persists, attenuated, during reversals and grows toward reversal end (Internalized headswing oscillation phase is set after REV onset, paragraphs 1 and 2), on which the memory mechanism rests, had no claim; the paper gives no test, so the criterion names its measures and marks its tests as choices.
  - fig2d-command-complex. The rule that 6 of the 8 named locomotion classes lie among the 12 largest was not from the paper and was not marked; it is now marked as a choice standing for "most".
  - fig2f-headswing-complex. The criterion counted 12 classes where the paper says "12+ neurons"; it now counts classes and identified neurons, either sufficing. The top-three rule for SMDV is marked as a choice.
  - fig3h-phase-biases-turn. Code check (figure_3.ipynb cell 9) showed the phase column is read from 20241203_rev_df_butterlp.csv (Butterworth low-pass smoothing in lib/wbliveDataClass.py), unlike the box-smoothed table of the decoders; both smoothings are now run.
  - fig3i-decode-at-stim. Said in the criterion that Table S2 names set 4 "proj(headswing) at REV onset" while the code gives it features before stimulation onset (figure_3.ipynb cell 13, confirmed), so the expected 0.135 belongs to the listed features. Added that the coded cross-validation fits the unscaled k-nearest-neighbour model.
  - fig6c-model-nesting. Code check (figure_6.ipynb cell 7) showed the k = 0 ratios are shifted by +0.5 before the KS test, which the paper does not describe; the criterion now runs the test with and without the shift.
  - Checked and kept. The fig5l-no-turn-bias table reading ([38, 24] against [65, 30], uncorrected chi-square p = 0.358) reproduces the printed p = 0.35, and the reading [38, 24] against [30, 65] gives p = 0.0002, so the file's reading stands. The Figure 3I/3J set names, the Figure 3H logistic regression and the mean absolute amplitude of Figure 4 match the code at commit 98016334.
  - Open. fig1b-directed-turns. The legend (77.32) and Table S2 (124.14) give different statistics for Figure 1B; the claim accepts either, and the turn-angle measure is not given by the paper.
  - Open. Several method details the paper and code leave open (the sine-fit windows and bounds, the Figure 5K exponential, the Figure 3H phase estimate, the halt label without the manual dictionary, the Figure S4A trial set) are named as readings in the criteria; the outcome of those claims rests on them.
  - Open. Many criteria depend on manual curation tables (Zenodo 17353307) or the paper's halt/continue dictionary; each names a reading without them, which may give a different trial set.
EOF
python tools/claims_check.py claims/dunn-2025.yaml paper/10.1016-j.cub.2025.10.018.txt; grep -n " — \|rather" claims/dunn-2025.yaml | head
```

Result: not kept, because it reads the paper's text.

**Agent**

The checker now prints: `claims/dunn-2025.yaml: 29 claims, 29 quotes, 31 statistical values, 0 problems`. Before my changes it passed with 28 claims and 0 problems.

I also cloned the paper's code at commit 98016334 to check what the claims say about it.

**Changes, by claim**
- **rev-headswing-internalized** (added): the paper finds that the headswing oscillation keeps going during reversals, at lower magnitude, and grows again toward the end of the reversal (Results, "Internalized headswing oscillation…", paragraphs 1 and 2). The memory mechanism rests on this, and it had no claim. The paper reports no test for it, so the criterion uses the paper's sine-fit amplitudes and marks the tests it uses as choices.
- **fig2d-command-complex**: the rule "6 of 8 locomotion classes among the top 12" does not come from the paper. It is now marked as a choice.
- **fig2f-headswing-complex**: the paper says "12+ neurons" and the criterion counted classes. It now counts both classes and individual neurons, and either one is enough. The "top three" rule for SMDV is marked as a choice.
- **fig3h-phase-biases-turn**: the code reads the phase from a table smoothed with a Butterworth low-pass filter, while the decoders use a box-smoothed table. Both smoothings are now named and run.
- **fig3i-decode-at-stim**: Table S2 calls set 4 "at REV onset", but in the code its features come from before stimulation onset. I confirmed this in the code, so the expected value 0.135 belongs to the listed features whatever the set is called. I also noted that the coded cross-validation runs without feature scaling.
- **fig6c-model-nesting**: the code shifts the k = 0 durations by +0.5 before the KS test, and the paper does not describe this. The test is now run with and without the shift.

**Checked and kept**
- fig5l: the file's reading of the Figure S6A table gives p = 0.358, matching the printed 0.35. The other layout gives p = 0.0002.
- The Figure 3I/3J set names, the Figure 3H regression and the Figure 4 amplitude measure all match the code.
- Quotes, p-values, n and tolerances agree with the text and Table S2.

**Still open**
- Figure 1B gives two different statistics: 77.32 in the legend and 124.14 in Table S2. The claim accepts either. The paper does not say how the turn angle is measured.
- The paper and code leave several methods open: the sine-fit windows and bounds, the Figure 5K exponential, the Figure 3H phase estimate, the halt labels, and which trials make up Figure S4A. The criteria name these as readings, and those claims' outcomes rest on them.
- Many criteria depend on the paper's manual curation tables (Zenodo 17353307) or its halt/continue dictionary. Each names a reading without them, which may give a different set of trials.

**Ready:** yes. The `checks` entry is recorded with `ready: true`. Only `claims/dunn-2025.yaml` was changed; nothing is committed.

## End of run

27 turns, 3 minutes, $1.50 at API prices, result: success.
