# jones-2026 · claims-check · run 48158024153

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  ls paper/ | grep -i jones; sed -n '/Reader/,/^## /p' docs/protocol.md | head -80; cat claims/jones-2026.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  ls paper/ | grep -i -E 'jones|aery'; awk '/^## Reader/{f=1} f&&/^## /&&!/Reader/{exit} f' docs/protocol.md
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  ls paper/; wc -l claims/jones-2026.yaml paper/*
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  python tools/claims_check.py claims/jones-2026.yaml paper/10.1038-s41593-026-02232-0.txt
```

Result: not kept, because it reads the paper's text.

**Agent**

Now read the paper.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41593-026-02232-0.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41593-026-02232-0.txt",
 "offset": 107,
 "limit": 110
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41593-026-02232-0.txt",
 "offset": 217,
 "limit": 202
}
```

Result: not kept, because it reads the paper's text.

**Agent**

Now the claims file.

**Agent calls Read**

```json
{
 "file_path": "claims/jones-2026.yaml",
 "limit": 350
}
```

```
1	# Claims for Aery Jones, Lee, Coulter and Giocomo (2026), Nature Neuroscience,
2	# doi:10.1038/s41593-026-02232-0, "Entorhinal cortex represents task-relevant remote locations
3	# independently of CA1", on dandiset 001701.
4	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-08,
5	# protocol pilot-20 as stated in docs/protocol.md.
6	#
7	# Text read: the version of record, open access (PMC13107481, JATS as served by Europe PMC):
8	# main text, Fig. 1 to 5 legends, Methods, Extended Data Fig. 1 to 10 legends, Data and Code
9	# availability. No PDF was available, so no figure image was read. The supplement is not in the
10	# text: only the captions of Supplementary Tables 1 to 3 are. Missing are Supplementary Table 1
11	# (sessions and cells per mouse), Supplementary Table 2 (all post hoc pairwise comparisons, which
12	# the Fig. 3g to 3i, Fig. 5b to 5h, Extended Data Fig. 4e and 10f,g asterisks rest on) and
13	# Supplementary Table 3 (all comparisons against the decoder trained on shuffled spikes). The
14	# claims that rest on them (fig5dh-rewards-overrepresented, fig5-opposite-side-reward,
15	# shuffle-model-controls, and the post hoc parts of fig3fg-ventral-recruitment and
16	# fig5bc-location) carry no post hoc statistics and are judged from the omnibus tests and the
17	# Results text. The source data files are not under paper/.
18	#
19	# Code read: github.com/emilyasterjones/AeryJones_2025, commit dfbbde1 (2025-06-11), the link in
20	# Code availability. It holds the Yggdrasil package (position tracking and linearization,
[... 330 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/jones-2026.yaml",
 "offset": 350,
 "limit": 400
}
```

```
350	    As fig3b-local-cells-persist, over nonlocal bouts; cells with a field covering any bin
351	    decoded in the bout, and cells with fields at both. Per mouse mean, two-sided paired t-tests.
352	    Reproduced when decoded-position cells exceed animal-position cells and both-position cells
353	    with p < 0.05, for active cells and for spikes. The legend of Extended Data Fig. 4b prints
354	    the same t and p as Fig. 3c; the spike tests are judged on direction and p < 0.05 alone.
355	  depends_on:
356	  - fig3b-local-cells-persist
357	- id: fig3de-removal-reduces-nonlocal
358	  statement: >-
359	    Removing the spikes of cells with fields at the decoded positions during each nonlocal bout
360	    reduces the frequency of nonlocal coding.
361	  source: Results, Characterizing cells involved in nonlocal coding, paragraph 1; Figure 3d,e
362	  quote: >-
363	    These spikes drove the decode nonlocal, as removing them reduced the frequency of nonlocal
364	    coding (Fig. 3d,e ).
365	  criterion: >-
366	    In each nonlocal bout, zero the binned spikes of cells with a field at any decoded bin
367	    (code, cell "are decodes less non-local without non-local spiking") and decode again with
368	    the trained model; days 1 to 10. The code's extraction cell then loads a file named
369	    "_shuffledspikes" for this test, which reads as a slip; the legend is followed. The paper
[... 380 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/jones-2026.yaml",
 "offset": 750,
 "limit": 340
}
```

```
750	    p: 0.016
751	    n: 6 mice
752	  criterion: >-
753	    Bins as fig4c-mec-ca1-same-position; track-graph distance between the two decoded
754	    positions (code calc_dist_between_decodes); per mouse mean over bins; two-sided paired
755	    t-test. Reproduced when larger during nonlocal periods with p < 0.05.
756	- id: ed7cd-ca1-nonlocal-independent
757	  statement: >-
758	    CA1 also represented nonlocal positions during immobility, more often when MEC did, but the
759	    nonlocal positions represented by CA1 and MEC were largely independent.
760	  source: Results, CA1 decouples from MEC during nonlocal coding, paragraph 1; Extended Data Fig. 7c,d
761	  quote: >-
762	    CA1 also represented nonlocal positions during immobility, more commonly when MEC also
763	    represented a nonlocal position (Extended Data Fig. 7c,d ). However, the nonlocal positions
764	    represented by CA1 and MEC were largely independent
765	  statistics:
766	  - about: percent of time CA1 nonlocal, MEC local against MEC nonlocal
767	    test: two-sided paired t-test
768	    statistic: t(5) = -6.21
769	    p: 0.0016
[... 320 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/jones-2026.yaml",
 "offset": 1089,
 "limit": 300
}
```

```
1089	  source: Results, Nonlocal content represents task-relevant information, paragraph 2; Figure 5k,l
1090	  quote: >-
1091	    Similarly, when mice paused at the choice reward, they were more likely to represent the
1092	    paired sample reward on correct trials, although they were equally likely to represent the
1093	    paired and unpaired sample rewards on incorrect trials (Fig. 5k,l ).
1094	  statistics:
1095	  - about: paired reward
1096	    test: Wilcoxon signed rank test
1097	    statistic: W = 3
1098	    p: 0.0024
1099	    n: 12 mice
1100	  - about: unpaired reward
1101	    test: two-sided paired t-test
1102	    statistic: t(11) = -0.3
1103	    p: 0.8
1104	    n: 12 mice
1105	  criterion: >-
1106	    Nonlocal bouts at the choice reward, days 1 to 10, as fig5j-sample-reward-paired with the
1107	    sample ports. The code uses all bouts at the choice reward (its inbound filter is commented
1108	    out); inbound bouts only is a reading. Readings for paired and unpaired as in
[... 274 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && timeout 120 git clone -q https://github.com/emilyasterjones/AeryJones_2025 code 2>&1 | tail -2; cd code 2>/dev/null && git log -1 --format='%h %ad' && ls
```

```
dfbbde1 Wed Jun 11 16:34:11 2025 -0400
DAG.pdf
Figures_published_edition.ipynb
Histology.ipynb
LICENSE
README.md
Yggdrasil
convert_to_NWB.ipynb
extract_sequences_published_edition.ipynb
figurl.ipynb
preprocess_all_sessions_published_edition.ipynb
setup.py
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/code && python - <<'EOF'
import json
nb=json.load(open('Figures_published_edition.ipynb'))
cells=nb['cells']
src=[''.join(c['source']) for c in cells]
for i,s in enumerate(src):
    l=s.lower()
    if ('over days' in l and 'reward' in l) or 'pause' in l or 'center' in l and 'correct' in l:
        print('=== cell',i, cells[i]['cell_type']); print(s[:2500])
EOF
```

```
=== cell 247 code
# %nlc decoding to rewards at reward locations does not change over days
import pingouin as pg
data = outbound_at_sample_nonlocal_data_by_seq.loc[(outbound_at_sample_nonlocal_data_by_seq.Animal_correct_incorrect) & (outbound_at_sample_nonlocal_data_by_seq.Session<10), \
                                                    ['Animal','Session','Duration','Percent_paired_reward']].copy()
data['Percent_paired_reward'] *= data.Duration

# plot mean over animals
data_cut = data.groupby(['Animal','Session']).sum()
data_cut.loc[:,'Percent_paired_reward'] /= data_cut.Duration
pivot_df = data_cut.pivot_table(index='Session', columns='Animal', values='Percent_paired_reward')
pivot_df_mean = data_cut.groupby(['Session']).mean().pivot_table(index='Session', values='Percent_paired_reward')
print(pg.rm_anova(data_cut.reset_index(), dv='Percent_paired_reward', subject='Animal', within='Session'))

fig, ax = plt.subplots()
pivot_df.plot(ax=ax)
pivot_df_mean.plot(ax=ax, color='r')
ax.set(xlabel='Day', ylabel='% Non-Local Content of Paired Choice Reward', ylim=[0, 100])
fig.savefig(join(figure_path,f'outbound_at_sample_paired_reward_over_days.pdf'), format='pdf')

[... 208 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code && python - <<'EOF'
import json,re
nb=json.load(open('Figures_published_edition.ipynb'))
src=[''.join(c['source']) for c in nb['cells']]
print(src[257][2500:6000])
for i,s in enumerate(src):
    for m in re.finditer(r'n_trials\s*=.*',s): print(i,m.group())
    if 'LogisticRegression' in s and i!=257: print('LR in',i)
EOF
```

```
feature = 'Percent_non_local_content'
    logit_model.fit(X_train[['Animal',feature]], y_train)
    logit_accuracy[i] = logit_model.score(X_test[['Animal',feature]], y_test)*100
print(f"{np.nanmean(logit_accuracy):.02f} +/- {stats.sem(logit_accuracy):.02f}" +\
        f"% accuracy of predicting whether trial was correct or incorrect based on % non-local coding at choice reward.")
LR in 1
259 n_trials = np.zeros(n_animals)
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/code && python - <<'EOF'
import json
nb=json.load(open('Figures_published_edition.ipynb'))
src=[''.join(c['source']) for c in nb['cells']]
print(src[258][:1500]); print('-----'); print(src[259][:2500])
EOF
```

```
### Center Arm
-----
# count trials for next analysis
task_type = 'Single choice' #Single choice, Reversal or Cued

# extract %corr into an array
# NOTE: assumes list is in order by animal
# this could be re-written to load values into a df where each col is an animal
# and session indices are read from file names
# but I am lazy and this works fine
curr_animal = sessions['Animal'].iloc[0]
animal_idx = 0
n_trials = np.zeros(n_animals)

for i, row in sessions.iterrows():
    if not row['Recording_Error'] and not row['Position_Error'] and row['Task'] == 'X Maze':
        behavior_output_path = join(row['Base_Directory'], 'Preprocessed_Data/Task')
        ecephys_path = join(row['Base_Directory'], 'Preprocessed_Data/Spikes')
        
        task_file = join(behavior_output_path, row['File']+'_task.txt')
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code && grep -rn "def cofire_all_pairs" -A60 Yggdrasil | head -90
```

```
Yggdrasil/Spikes/spikes.py:394:def cofire_all_pairs(mec_spikes, ca1_spikes, intervals):
Yggdrasil/Spikes/spikes.py-395-    ''' calculate # spikes cofiring for all pairs of cells
Yggdrasil/Spikes/spikes.py-396-    return those with significant peaks within 1-10ms of initiating spike
Yggdrasil/Spikes/spikes.py-397-    lags: monosynaptic 5-7ms, disynaptic twice that, trisynaptic thrice that
Yggdrasil/Spikes/spikes.py-398-    lag reference: Yeckel & Berger, 1995; Leung et al 1995 '''
Yggdrasil/Spikes/spikes.py-399-    n_shuffles = 1000
Yggdrasil/Spikes/spikes.py-400-    rng = np.random.default_rng()
Yggdrasil/Spikes/spikes.py-401-    mec_sig, ca1_sig, peak_values = [[] for _ in range (3)]
Yggdrasil/Spikes/spikes.py-402-    
Yggdrasil/Spikes/spikes.py-403-    def p_worker(mec_unit, ca1_unit):
Yggdrasil/Spikes/spikes.py-404-        """ helper function for parallelization. Computes co-spikes per shuffled unit."""
Yggdrasil/Spikes/spikes.py-405-        random_idx = np.random.choice(intervals.index, len(ca1_unit))
Yggdrasil/Spikes/spikes.py-406-        ca1_shuffled = np.random.uniform(intervals.start_time.iloc[random_idx],intervals.end_time.iloc[random_idx])
Yggdrasil/Spikes/spikes.py-407-        #co_spikes_shuffled = np.sum((ca1_shuffled.reshape(-1,1)-mec_unit>0) & \
Yggdrasil/Spikes/spikes.py-408-        #                          (ca1_shuffled.reshape(-1,1)-mec_unit<0.1))/len(mec_unit)
Yggdrasil/Spikes/spikes.py-409-        # same as above, but faster and won't cause out-of-RAM errors
Yggdrasil/Spikes/spikes.py-410-        single_ccg = ccg(mec_unit, ca1_shuffled, nbins=1, tbin=0.01)
Yggdrasil/Spikes/spikes.py-411-        co_spikes_shuffled = single_ccg[1]
Yggdrasil/Spikes/spikes.py-412-        return co_spikes_shuffled
Yggdrasil/Spikes/spikes.py-413-    
[... 22 more lines not kept]
```

**Agent**

Code confirms several points. Making edits now.

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/jones-2026.yaml",
 "old_string": "    paper's two-condition test, Statistics, applied against the chance value). Reproduced for\n    each rule when (b) holds and the mean over mice is above 50% on at least 8 of the 10 days;\n    partially reproduced when it holds for one rule only. Per-day means are reported.",
 "new_string": "    paper's two-condition test, Statistics, applied against the chance value). Reproduced for\n    each rule when (b) holds; partially reproduced when it holds for one rule only. Per-day\n    means, and the days on which (a) holds, are reported."
}
```

```
The file claims/jones-2026.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/jones-2026.yaml",
 "old_string": "    which gives the averages per mouse, is not in the text. Reproduced when, in each region,\n    the per-session counts range from at least 12 in most sessions to 100 or more in some.",
 "new_string": "    which gives the averages per mouse, is not in the text. The paper gives no number; the\n    words are read as \"dozens\" for at least 24 units and \"hundreds\" for 100 or more.\n    Reproduced when, in each region, most sessions have at least 24 units and at least one\n    region has 100 or more in some sessions. The per-session counts are reported."
}
```

```
The file claims/jones-2026.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/jones-2026.yaml",
 "old_string": "    below 20 cm, and the immobility distribution beyond 20 cm has its largest mode within 15\n    cm of 100 or 130 cm.",
 "new_string": "    below 20 cm, and the immobility distribution beyond 20 cm has its largest mode within 15\n    cm of 130 cm, the opposite side of the maze (Fig. 2b legend gives same or opposite side as\n    ~100 or ~130 cm; Extended Data Fig. 7c gives same side ~100 cm), with a second mode near\n    100 cm. The 15-cm window is a reading of the legend's \"~\"; the paper gives none."
}
```

```
The file claims/jones-2026.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/jones-2026.yaml",
 "old_string": "    repeated-measures one-way ANOVA, or Friedman when not Gaussian) over days 1 to 10 is\n    applied. Reproduced when neither measure changes over days at p < 0.05; the range of\n    daily means over mice is reported. Days 1 to 20 are shown as a variant.",
 "new_string": "    repeated-measures one-way ANOVA, or Friedman when not Gaussian) over days is applied. The\n    days of Extended Data Fig. 3b,c are not stated; readings, days 1 to 20 (the days the code\n    uses for Fig. 2e to 2h) and days 1 to 10. Reproduced when neither measure changes over days\n    at p < 0.05 under both readings; the range of daily means over mice is reported."
}
```

```
The file claims/jones-2026.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/jones-2026.yaml",
 "old_string": "    ref. 48), 2D decoder in the open field. Reproduced when, for each available variant, the\n    mean over mice of the percent of immobility bouts with nonlocal content is at least 20%.\n    This threshold is fixed here (the paper gives none), as less than half the 49% of the main\n    decoder.",
 "new_string": "    ref. 48), 2D decoder in the open field. The paper gives no threshold. Reproduced when, for\n    each available variant, nonlocal coding (> 20 cm) occurs during immobility in every mouse\n    and the percent of time nonlocal is higher during immobility than during movement (the\n    contrast of Fig. 2b,c, and of the Results on Extended Data Fig. 10, \"nonlocal coding was\n    still more common during immobility\"). The percent of immobility bouts with nonlocal\n    content per variant is reported against the 49.0% of the main decoder."
}
```

```
The file claims/jones-2026.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/jones-2026.yaml",
 "old_string": "    II theta); type II theta power did not differ between local and nonlocal coding, while\n    theta frequency and spike-field coherence differed modestly.",
 "new_string": "    II theta); type II theta power did not differ between local and nonlocal coding, while\n    the legend reports significant differences in theta frequency and spike-field coherence."
}
```

```
The file claims/jones-2026.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/jones-2026.yaml",
 "old_string": "    nonlocal with p < 0.05 and, in fig4c-mec-ca1-same-position, MEC and CA1 share a bin in less\n    than half of MEC nonlocal bins.",
 "new_string": "    nonlocal with p < 0.05 and, in fig4c-mec-ca1-same-position, MEC and CA1 share a bin in less\n    than half of MEC nonlocal bins. The paper gives no number for \"largely independent\"; less\n    than half is a reading of the words."
}
```

```
The file claims/jones-2026.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/jones-2026.yaml",
 "old_string": "    computed separately within local and within nonlocal bouts. Open, with readings, (a)\n    window 1 to 10 ms and CA1 spikes shuffled to random times in random immobility bouts\n    (Methods, Single unit analysis); (b) the code's single 10-ms cross-correlogram bin\n    (spikes.py cofire_all_pairs, ccg nbins 1, tbin 0.01) with CA1 spikes shuffled within the\n    same condition's bouts. Significant above the 95th percentile of 1,000 shuffles. Percent\n    of all possible pairs per session, per mouse mean, two-sided paired t-test. Reproduced\n    under a reading when the percent is lower during nonlocal coding with p < 0.05.",
 "new_string": "    computed separately within local and within nonlocal bouts. The Methods and the code\n    differ: (a) the Methods, Single unit analysis, window 1 to 10 ms and CA1 spikes shuffled to\n    random times in random immobility bouts; (b) the code's single 10-ms cross-correlogram bin\n    (spikes.py cofire_all_pairs, ccg nbins 1, tbin 0.01) with CA1 spikes shuffled within the\n    bouts passed to it. The Methods (a) are followed for the result and (b) is shown as a\n    variant. Significant above the 95th percentile of 1,000 shuffles. Percent of all possible\n    pairs per session, per mouse mean, two-sided paired t-test. Reproduced when, under (a), the\n    percent is lower during nonlocal coding with p < 0.05."
}
```

```
The file claims/jones-2026.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/jones-2026.yaml",
 "old_string": "    two-sided paired t-test, under the readings of fig4e-fewer-cofiring-pairs. Reproduced when\n    lower during nonlocal coding with p < 0.05.",
 "new_string": "    two-sided paired t-test, with the Methods window and shuffle of fig4e-fewer-cofiring-pairs\n    and the code's as a variant. Reproduced when lower during nonlocal coding with p < 0.05."
}
```

```
The file claims/jones-2026.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/jones-2026.yaml",
 "old_string": "    non-reward segment, the center arm share is below 5%, and the sample and choice arm shares\n    are below chance in at least 8 of the 10 arm cases. Post hoc pairs (Supplementary Table 2)\n    are not available.",
 "new_string": "    non-reward segment, the center arm share is below 5%, and the sample and choice arm shares\n    are below chance in at least 8 of the 10 arm cases. The paper gives no numbers for \"almost\n    never\" and \"largely\"; 5% and 8 of 10 are readings of those words. Post hoc pairs\n    (Supplementary Table 2) are not available."
}
```

```
The file claims/jones-2026.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/jones-2026.yaml",
 "old_string": "    paired t or Wilcoxon by normality, Holm correction over the 10 pairs). Reproduced when, at\n    the sample reward, the choice reward share exceeds the sample reward share, and at the\n    choice reward the sample reward share exceeds the choice reward share, each with corrected\n    p < 0.05; partially reproduced when both differences are in that direction and one is\n    significant.",
 "new_string": "    paired t or Wilcoxon by normality, Holm correction over the 10 pairs). What the opposite\n    reward is compared with is open, as the two reward segments differ in size and so in\n    chance (Methods, Statistics); readings, (a) raw shares, as Fig. 5d,h plots them; (b) each\n    share divided by its chance level. Reproduced under a reading when, at the sample reward,\n    the choice reward share exceeds the sample reward share, and at the choice reward the\n    sample reward share exceeds the choice reward share, each with corrected p < 0.05;\n    partially reproduced when both differences are in that direction and one is significant."
}
```

```
The file claims/jones-2026.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/jones-2026.yaml",
 "old_string": "    Per mouse, the fraction of outbound and of inbound center-arm passes with an immobility bout,\n    for correct and incorrect trials, days 1 to 10. The legend's \"likelihood of pausing\" is\n    read as this fraction of passes; the fraction of trials with a pause is the same count when\n    each trial has one pass. Paper's tests. Reproduced when both are higher on correct trials\n    with p < 0.05. The negative t for outbound is read as incorrect minus correct.",
 "new_string": "    The Methods do not define \"likelihood of pausing\". The code (Figures_published_edition.ipynb,\n    cell \"mice are more likely to pause in the delay arm\") counts the immobility bouts in the\n    center arm on outbound (and on inbound) correct trials and on incorrect trials, over days\n    1 to 10, each divided by the mouse's total number of match-to-sample trials (the same\n    denominator for both), and tests incorrect against correct (stats.ttest_rel(incorrect,\n    correct), so the negative outbound t means higher on correct trials). Readings, (a) the\n    code's; (b) per-condition rates, bouts (or passes with a bout) over the number of correct or\n    of incorrect trials. Under (a) a mouse performing above 50% has more correct trials and so\n    more correct-trial bouts, so the readings can differ; every reading is run. Paper's tests.\n    Reproduced under a reading when both are higher on correct trials with p < 0.05."
}
```

```
The file claims/jones-2026.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/jones-2026.yaml",
 "old_string": "    percent nonlocal content per bout; days 1 to 10, and day 11 separately. Duration matching\n    is open, with readings (a) as the legend says, incorrect-trial bouts sampled to match the\n    durations of correct-trial bouts; (b) as the code does, for each incorrect-trial bout the\n    correct-trial bout of the same mouse nearest in duration. Per mouse means, the paper's tests.\n    Reproduced under a reading when both comparisons are higher after correct trials with p <\n    0.05; partially reproduced when the match-day comparison holds alone.",
 "new_string": "    percent nonlocal content per bout; days 1 to 10, and day 11 separately. The legend and the\n    code differ on duration matching: (a) the legend, incorrect-trial bouts sampled to match the\n    durations of correct-trial bouts; (b) the code, for each incorrect-trial bout the\n    correct-trial bout of the same mouse nearest in duration. The legend (a) is followed, how\n    the sampling is done being open (nearest-duration matching is the standard choice), and (b)\n    is shown as a variant. Per mouse means, the paper's tests. Reproduced when both comparisons\n    are higher after correct trials with p < 0.05; partially reproduced when the match-day\n    comparison holds alone. \"Even more prominent\" on day 11 has no test in the paper; the\n    difference on day 11 and on match days are reported side by side."
}
```

```
The file claims/jones-2026.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/jones-2026.yaml",
 "old_string": "    judge a rerun with new splits, so the tolerance is 10%. Reproduced when both are within\n    tolerance under one matching reading; partially reproduced when the first nonmatch day\n    exceeds the match days and both exceed 50%.",
 "new_string": "    judge a rerun with new splits, so the tolerance is 10%. The lower bound for match days\n    (50.2%) is close to chance. Reproduced when both are within tolerance with the legend's\n    matching of fig5m-more-nonlocal-after-correct (the code's matching shown as a variant);\n    partially reproduced when the first nonmatch day exceeds the match days and both exceed\n    50%."
}
```

```
The file claims/jones-2026.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/jones-2026.yaml",
 "old_string": "    then the analyses of fig3b, fig3c, fig4c, fig5dh, fig5j and fig5l. Reproduced when every\n    effect has the direction the main decoder's claim reports and at least 7 of the 10 tests\n    match the paper's significance at 0.05; partially reproduced when the directions hold\n    and fewer tests match.",
 "new_string": "    then the analyses of fig2bc (nonlocal more common during immobility), fig3b, fig3c, fig4c,\n    fig5dh, fig5j and fig5l. The paper claims all directions and allows \"minor differences in\n    statistical significance\" without a number. Reproduced when every effect has the direction\n    the main decoder's claim reports; each test's significance is reported against the\n    paper's."
}
```

```
The file claims/jones-2026.yaml has been updated successfully.
```

**Agent**

Now the `checks` entry. Let me see the format used elsewhere.

**Agent calls Bash**

```bash
cd  grep -l "^checks:" claims/*.yaml | head -3; f=$(grep -l "^checks:" claims/*.yaml | head -1); sed -n '/^checks:/,$p' $f | head -25; grep -n "checks" tools/claims_check.py | head
```

```
claims/adams-2017.yaml
claims/alasfour-2024.yaml
claims/allen-2026.yaml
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
  - abstract-two-groups-combined. Added. The abstract's headline result (96% sensitivity, 97% specificity, AUC 0.98 over both groups) had no claim; how the groups are combined is not said, so mean and 
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat >> claims/jones-2026.yaml <<'EOF'
checks:
- date: 2026-12-08
  kind: agent
  model: claude-opus-5-5
  ready: true
  changes:
  - fig1bd-task-learning. Removed the rule that the mean over mice be above 50% on at least 8 of 10 days, a threshold the paper does not give; the one-sample test reading stands and per-day means are reported.
  - fig1gh-unit-yield. "At least 12 in most sessions" did not match "dozens"; the criterion now reads dozens as at least 24 and hundreds as 100 or more, and says these are readings of the words.
  - fig2bc-movement-local. The criterion accepted a largest mode near 100 or 130 cm, while the Results say "most commonly to the opposite side of the maze", which the Fig. 2b and Extended Data Fig. 7c legends place at ~130 cm (same side ~100 cm). The largest mode is now required near 130 cm.
  - ed3bc-stable-over-days. Days 1 to 10 were fixed for the test without support; the legend does not state the days, so days 1 to 20 (the code's days for Fig. 2) and 1 to 10 are both readings.
  - ed3jm-decoder-robust. Replaced the made-up 20% threshold with the paper's own contrast (nonlocal coding present in every mouse and more common during immobility than movement, Fig. 2b,c and the Results on Extended Data Fig. 10).
  - ed6jn-mec-lfp. The statement called the theta frequency and spike-field coherence differences "modest", a word the paper does not use; now it says the legend reports them as significant.
  - ed7cd-ca1-nonlocal-independent. Marked "less than half of MEC nonlocal bins" as a reading of "largely independent", for which the paper gives no number.
  - fig4e-fewer-cofiring-pairs, fig4g-fewer-cospikes. The Methods (1 to 10 ms, shuffle over all immobility bouts) and the code (one 10-ms ccg bin, shuffle within the bouts passed, spikes.py cofire_all_pairs, read at dfbbde1) disagree; per the protocol the Methods are now followed and the code is a variant, where both had been equal readings.
  - fig5dh-rewards-overrepresented. The checker reported 3e-06 and 2e-06 as not found; the text prints "3.0 × 10 −6" and "2.0 × 10 −6", so the values are right and were kept. Marked the 5% center-arm and 8-of-10 arm thresholds as readings of "almost never" and "largely".
  - fig5-opposite-side-reward. Added the open choice of comparing raw shares or chance-normalized shares, since the sample and choice reward segments differ in size and chance (Methods, Statistics).
  - ed9e-center-pauses. The criterion measured the fraction of passes with a pause and explained the negative outbound t by assumption. The code (cell "mice are more likely to pause in the delay arm") counts center-arm immobility bouts per condition over days 1 to 10 divided by the mouse's total trials and tests incorrect against correct, which explains the sign; the code's measure and per-condition rates are now named readings.
  - fig5m-more-nonlocal-after-correct, fig5m-logistic-accuracy. The legend (incorrect bouts sampled to match correct) and the code (nearest correct bout for each incorrect bout) disagree; the legend is now followed and the code is a variant. Added that "even more prominent" on day 11 has no test and is reported, not judged.
  - ed10-bayesian-replication. Removed the made-up rule that 7 of 10 tests match significance; the paper claims all directions, so directions decide and significance is reported. Added the immobility contrast of Extended Data Fig. 10a,b to the analyses.
  - Open. Supplementary Tables 1 to 3 are not in the text, so the post hoc tests behind fig5-opposite-side-reward, fig5bc-location, fig3fg-ventral-recruitment and the shuffle-model comparisons (shuffle-model-controls) cannot be checked against the paper's numbers.
  - Open. Fig. 2e (immobility bouts mostly local or mostly nonlocal) and the shuffled-model controls for the paired-reward and logistic results (Results, paragraphs 2 and 3 on Fig. 5) have no claim; no criterion for them could be fixed from the paper without a made-up threshold, and they are secondary to the claims kept.
  - Open. Several partial-reproduction rules and tolerances (ed5b 90% of sessions, ed5c 20% overlap, fig5m-logistic 10% with a lower bound near chance) are the writer's conventions, not the paper's; they were left as stated in each criterion.
EOF
python tools/claims_check.py claims/jones-2026.yaml paper/10.1038-s41593-026-02232-0.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  python -c "import yaml;d=yaml.safe_load(open('claims/jones-2026.yaml'));print(len(d['checks'][-1]['changes']))"; sed -n '/^checks:/,$p' claims/jones-2026.yaml | grep -n ': ' | grep -v -E '^\s*[0-9]+:-? ?\s*(- )?(date|kind|model|ready|changes):' ; grep -n -E '—|rather' claims/jones-2026.yaml | head; git status --short
```

```
16
 M claims/jones-2026.yaml
?? .bash_profile
?? .bashrc
?? .gitconfig
?? .idea
?? .mcp.json
?? .profile
?? .ripgreprc
?? .vscode
?? .zprofile
?? .zshrc
?? scripts
```

**Agent**

I've reviewed and corrected `claims/jones-2026.yaml`, and it is fit for an attempt (`ready: true`). Nothing is committed.

**Checker result:** `claims/jones-2026.yaml: 50 claims, 50 quotes, 82 statistical values, 2 problems`. Both problems are false alarms. The checker could not find `3e-06` and `2e-06` in fig5dh-rewards-overrepresented because the text prints them as "3.0 × 10 −6" and "2.0 × 10 −6". The values are correct and I kept them. All quotes match the paper word for word and the file passes schema validation.

To check what the criteria say about the paper's code, I cloned github.com/emilyasterjones/AeryJones_2025 at commit dfbbde1, the commit the file cites.

**Changes, by claim:**
- **fig1bd-task-learning:** removed a rule the paper doesn't give (mean above 50% on at least 8 of 10 days).
- **fig1gh-unit-yield:** "at least 12 units" didn't fit "dozens". The criterion now reads "dozens" as at least 24 and "hundreds" as 100 or more, and says these are readings of the words.
- **fig2bc-movement-local:** the Results say the decode jumps "most commonly to the opposite side of the maze", which the legends place at about 130 cm (same side about 100 cm). The criterion had accepted either distance; it now requires the main peak near 130 cm.
- **ed3bc-stable-over-days:** the paper doesn't say which days were tested. Days 1–20 and days 1–10 are now both readings, instead of days 1–10 alone.
- **ed3jm-decoder-robust:** replaced a made-up 20% threshold with the paper's own contrast: nonlocal coding is present in every mouse and more common during immobility than during movement.
- **ed6jn-mec-lfp:** removed "modestly", a word the paper doesn't use.
- **ed7cd-ca1-nonlocal-independent:** marked "less than half of bins" as a reading of "largely independent", since the paper gives no number.
- **fig4e-fewer-cofiring-pairs, fig4g-fewer-cospikes:** the Methods and the code differ on the co-firing window and the shuffle. Following the protocol, the Methods now decide the result and the code's version is shown as a variant; before, the two were equal readings.
- **fig5dh-rewards-overrepresented:** marked the 5% and 8-of-10 thresholds as readings of "almost never" and "largely".
- **fig5-opposite-side-reward:** added an open choice between raw shares and shares divided by chance, because the two reward segments differ in size and so in chance level.
- **ed9e-center-pauses:** the code counts center-arm pauses per condition and divides by the mouse's total trials. It also tests incorrect against correct, which explains the negative t without assuming anything. The code's measure and per-condition rates are now both readings; they can disagree whenever mice perform above 50%.
- **fig5m-more-nonlocal-after-correct, fig5m-logistic-accuracy:** the legend and the code match trial durations differently. The legend now decides and the code is a variant. "Even more prominent" on day 11 has no test in the paper, so it is reported, not judged.
- **ed10-bayesian-replication:** removed a made-up "7 of 10 tests significant" rule. The paper claims all effect directions replicate, so direction decides and significance is only reported.

**What remains open:**
- Supplementary Tables 1–3 are not in the text, so the post hoc and shuffled-model statistics behind several claims (fig5-opposite-side-reward, fig5bc-location, fig3fg-ventral-recruitment, shuffle-model-controls) can't be checked against the paper's numbers.
- Some findings have no claim: Fig. 2e (bouts are mostly local or mostly nonlocal) and the shuffled-model controls for the paired-reward and accuracy results. Writing a criterion for them would need a threshold the paper doesn't give.
- Some partial-reproduction rules and tolerances are the original writer's conventions, not the paper's. The ed5b 90% of sessions, the ed5c 20% overlap and the 10% tolerance on the 55.8% accuracy are examples; the lower bound of that last one is close to chance. I left them as written.

**Other:** `git status` lists untracked dotfiles and folders I did not create (`.bashrc`, `.vscode`, `scripts`, and others). I left them alone.

## End of run

35 turns, 4 minutes, $2.01 at API prices, result: success.
