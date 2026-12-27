# gado-2025 · claims-check · run 50724961145

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  ls paper | grep -i gado; python tools/claims_check.py claims/gado-2025.yaml paper/gado-2025.txt; cat claims/gado-2025.yaml; grep -n "Reader" -A40 docs/protocol.md | head -80
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  ls paper | head -50; ls paper | wc -l
```

```
10.3758-s13428-025-02627-0.supp-13428_2025_2627_MOESM1_ESM.pdf
10.3758-s13428-025-02627-0.txt
2
```

**Agent calls Bash**

```bash
cd  python tools/claims_check.py claims/gado-2025.yaml paper/10.3758-s13428-025-02627-0.txt; wc -l paper/*.txt claims/gado-2025.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "claims/gado-2025.yaml"
}
```

```
1	# Claims for Gado & Gamer (2025), "Studying the influence of single social interactions on
2	# approach and avoidance behavior: A multimodal investigation in immersive virtual reality",
3	# Behavior Research Methods, doi:10.3758/s13428-025-02627-0, tested on OSF:mc85y.
4	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-21,
5	# protocol pilot-20 (docs/protocol.md, Reader).
6	#
7	# Text read: the version of record as served by Europe PMC (PMC12031922, open access JATS,
8	# flattened), main text with Methods, Results and figure legends, and the supplement
9	# (13428_2025_2627_MOESM1_ESM.pdf, Supplementary file 1, from the publisher's site; Supplementary
10	# Methods, Figures S1 to S12 legends, Tables S1 to S12). The supplement's tables are read from
11	# the extracted text, one cell per line. The supplement's physiology text cites its tables one
12	# number off (text "Table S10" for heart rate is printed as Table S9, and so on); the tables are
13	# identified here by their titles. Three partial eta squared values in that text differ from the
14	# tables (Experiment 2 heart rate phase .06 against .07, skin conductance phase .32 against .34,
15	# pupil phase .33 against .36); no claim rests on them.
16	#
17	# Code. The paper says the code for all analyses and plots is on OSF at osf.io/mc85y, but that
18	# project holds no code: only a demo video, aggregated data, the preprint and the supplement.
19	# The first author's public repository github.com/sabrinagado/virtualvisit (commit 67bbbad,
20	# 2024-12-13) holds Python preprocessing scripts (preproc_*.py), plotting and statistics scripts
[... 883 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n '/^## Reader/,/^## [A-Z]/p' docs/protocol.md | head -150
```

```
## Reader

### 1. Get the paper

The workflow puts the paper's full text, and its PDF where there is one, under
`paper/`: the main text, the Methods, and the supplement. Read the text; open
the PDF only to read a figure or a table the text garbles. If the full text is
not there, or lacks the Methods or a supplement the results rest on, stop:
write no claims, and end with a report that names what is missing, so that it
can be supplied. Never write claims from the abstract. Do not copy figures.
Do not look at the dataset's data: its title and description on the archive
are enough to know which paper and which experiments it is meant to hold. A
data descriptor under `paper/` (`<id>.data-description.txt`, the dataset's own
documentation) is a longer description, to be read for that alone; it is not
the paper, and no claim comes from it.

### 2. Read the paper's code

Read the code the paper links to before writing criteria. Say what it holds,
and record the repository and commit read. Where the Methods leave a choice
[... 130 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.3758-s13428-025-02627-0.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.3758-s13428-025-02627-0.txt",
 "offset": 153,
 "limit": 120
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  sed -n 272,560p paper/10.3758-s13428-025-02627-0.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  sed -n 560,1000p paper/10.3758-s13428-025-02627-0.txt | paste -sd' ' | sed 's/   */ /g' | fold -w 3000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  sed -n 1000,1766p paper/10.3758-s13428-025-02627-0.txt | paste -sd' ' | sed 's/   */ /g' | fold -w 3000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR && git clone -q https://github.com/sabrinagado/virtualvisit.git 2>&1 | tail -3; cd virtualvisit 2>/dev/null && git log -3 --format='%h %ad %s' && ls
```

```
67bbbad Fri Dec 13 20:54:29 2024 +0100 add visualization of control ratings
62bc64e Sun Nov 3 11:41:57 2024 +0100 Update plots (bug fix SE)
667ba58 Thu Jun 6 19:09:39 2024 +0200 update code
Code
LICENSE
README.md
Shell cwd was reset to
```

**Agent**

The checker passes (36 claims, 0 problems). I've read the paper and supplement, and I'm now checking the code-derived criteria against the author's repository.

**Agent calls Bash**

```bash
cd $TMPDIR/virtualvisit; cat README.md | head -40; find Code -type f | head -60
```

```
# virtualvisitCode/plot_behavior.py
Code/behavior.ipynb
Code/physio.ipynb
Code/sample_desc.R
Code/preproc_scores.py
Code/preproc_behavior.py
Code/plot_physio.py
Code/preproc_ratings.py
Code/preproc_gaze.py
Code/plot_scores.py
Code/poweranalysis.py
Code/toolbox/utils.py
Code/toolbox/proc.py
Code/plot_ratings.py
Code/scores_ratings.ipynb
Code/gaze.ipynb
Code/preprocessing.ipynb
Code/preproc_eda.py
Code/preproc_ecg.py
Code/plot_gaze.py
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/virtualvisit/Code; grep -n "def plot_physio_acq" -A140 plot_physio.py | grep -nE "VP\)|ols|OLS|anova|typ|perm|shuffle|sample|frequency|timepoint|seconds|duration|percentile|cluster|lmm|scale|SA_score|zscore|standard|range\(|np.arange|\[0|5\b" | head -80
```

```
1:194:def plot_physio_acq(filepath, save_path, test="F", SA_score="SPAI", permutations=1000):
2:195-    physiologies = ["hr", "eda", "pupil", "hrv_hf"]
12:205-
13:206-    figure_heigth = 5.25 if wave == 2 else 5
16:209-    fig, axes = plt.subplots(nrows=1, ncols=len(dvs), figsize=(16, figure_heigth))
22:215-            problematic_subjects = check_physio(filepath, physiology)
32:225-                df_vp = df.loc[df["VP"] == vp]
39:232-                    local_maxima = signal.argrelextrema(eda_signal, np.greater)[0]
42:235-
43:236-                    local_minima = signal.argrelextrema(eda_signal, np.less)[0]
52:245-                    for onset_idx, onset in enumerate(onset_times):
62:255-                                scr_peaks.append(peak_times[peak_idx])
71:264-        df = df.loc[df["time"] <= 5]
72:265-        for idx_phase, phase in enumerate(phases):
82:275-            axes[physio_idx].plot(times, mean, '-', color=colors[idx_phase], label=titles[idx_phase])
86:279-            null_distribution = null_distribution_cluster_length(df, column_name, id="VP", factors=["condition"], test="t", time="time", nperm=permutations)
87:280-            critical_lengths_null = null_distribution.quantile(.95, axis=0)
89:282-            cluster_condition = calculate_cluster_length(t_tests["condition"], 0.05)
91:284-            cluster_condition["critical_length"] = critical_lengths_null["condition"]
92:285-            cluster_condition["p-val"] = cluster_condition.apply(lambda x: 1 - percentileofscore(null_distribution["condition"], x["length"]) / 100, axis=1)
[... 42 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/virtualvisit/Code; grep -n "def Ftest_p\|def null_distribution_cluster_length\|def calculate_cluster_length\|def perform_lmm" -A45 toolbox/*.py plot_physio.py | grep -vE "^\S+-\s*$" | head -200
```

```
plot_physio.py:26:def perform_lmm(df, dv, id, factors):
plot_physio.py-27-    if len(factors) == 1:
plot_physio.py-28-        formula = f"{dv} ~ {factors[0]} + (1 | {id})"
plot_physio.py-29-    elif len(factors) == 2:
plot_physio.py-30-        formula = f"{dv} ~ {factors[0]} + {factors[1]} + {factors[0]}:{factors[1]} + (1 | {id})"
plot_physio.py-31-    elif len(factors) == 3:
plot_physio.py-32-        formula = (f"{dv} ~ {factors[0]} + {factors[1]} + {factors[2]} + "
plot_physio.py-33-                   f"{factors[0]}:{factors[1]} + {factors[0]}:{factors[2]} + {factors[1]}:{factors[2]} + "
plot_physio.py-34-                   f"{factors[0]}:{factors[1]}:{factors[2]}+ (1 | {id})")
plot_physio.py-35-    factor_dict = {}
plot_physio.py-36-    for factor in factors:
plot_physio.py-37-        if 1 < len(df[factor].unique()) < 10:
plot_physio.py-38-            factor_dict[factor] = list(df[factor].unique())
plot_physio.py-40-    model = pymer4.models.Lmer(formula, data=df)
plot_physio.py-41-    model.fit(factors=factor_dict, summarize=False)
plot_physio.py-42-    anova = model.anova()
plot_physio.py-43-    return anova[["F-stat"]].transpose()
plot_physio.py-46-def perform_rmANCOVA(df, dv, id, factor_cat, factor_cont):
plot_physio.py-47-    """
plot_physio.py-48-    Calculate Repeated Measures ANOVA for a dataset and return F-statistics as a DataFrame.
[... 94 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/virtualvisit/Code; grep -o 'plot_physio_acq([^)]*)' physio.ipynb; grep -n "SA_score\]\s*-\|zscore\|\.std()" plot_ratings.py plot_gaze.py plot_behavior.py plot_physio.py | head -20; sed -n 194,265p plot_physio.py | grep -n "SA_score\|SPAI\|merge\|scores"
```

```
plot_physio_acq(file_path, save_path, test=\"F\", SA_score=\"SPAI\", permutations=1000)
plot_ratings.py:428:        df_lmm[scale] = (df_lmm[scale] - df_lmm[scale].mean()) / df_lmm[scale].std()
plot_ratings.py:567:        df_ancova[SA_score] = (df_ancova[SA_score] - df_ancova[SA_score].mean()) / df_ancova[SA_score].std()
plot_gaze.py:221:        df_crit[SA_score] = (df_crit[SA_score] - df_crit[SA_score].mean()) / df_crit[SA_score].std()
plot_gaze.py:361:    df_crit[SA_score] = (df_crit[SA_score] - df_crit[SA_score].mean()) / df_crit[SA_score].std()
plot_gaze.py:506:    df_crit[SA_score] = (df_crit[SA_score] - df_crit[SA_score].mean()) / df_crit[SA_score].std()
plot_behavior.py:130:    df_crit[SA_score] = (df_crit[SA_score] - df_crit[SA_score].mean()) / df_crit[SA_score].std()
plot_behavior.py:257:    df_crit[SA_score] = (df_crit[SA_score] - df_crit[SA_score].mean()) / df_crit[SA_score].std()
plot_behavior.py:404:    df_crit[SA_score] = (df_crit[SA_score] - df_crit[SA_score].mean()) / df_crit[SA_score].std()
plot_behavior.py:672:    df_crit[SA_score] = (df_crit[SA_score] - df_crit[SA_score].mean()) / df_crit[SA_score].std()
plot_behavior.py:788:    df_crit[SA_score] = (df_crit[SA_score] - df_crit[SA_score].mean()) / df_crit[SA_score].std()
plot_behavior.py:1111:    df_crit[SA_score] = (df_crit[SA_score] - df_crit[SA_score].mean()) / df_crit[SA_score].std()
plot_behavior.py:1356:    df_crit[SA_score] = (df_crit[SA_score] - df_crit[SA_score].mean()) / df_crit[SA_score].std()
plot_behavior.py:1651:    df_crit[SA_score] = (df_crit[SA_score] - df_crit[SA_score].mean()) / df_crit[SA_score].std()
plot_physio.py:171:        print(f"Participants included for {physiology}-analysis: {len(df_check['VP'].unique())}, remaining participants had {round(df_check['Proportion'].mean() * 100, 2)}% (SD={round(df_check['Proportion'].std() * 100, 2)}%) usable data")
plot_physio.py:188:        print(f"Participants included for {physiology}-analysis: {len(df_check['VP'].unique())}, remaining 
[... 7 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/virtualvisit/Code; grep -n "def plot_rating_agents\|Lmer(\|formula\|condition.isin\|isin(\[\|df_crit = \|df_lmm = " plot_ratings.py | head -40
```

```
210:            df_crit = df.loc[df["Object"] == room]
212:                formula = f"Value ~ Phase + (1 | VP)"
213:                model = pymer4.models.Lmer(formula, data=df_crit)
217:                formula = f"Value ~ Phase + Condition + Phase:Condition + (1 | VP)"
218:                model = pymer4.models.Lmer(formula, data=df_crit)
265:def plot_rating_agents(df):
326:        df_crit = df.loc[df["Criterion"] == label]
327:        df_crit = df_crit.loc[~(df_crit["Condition"] == "unknown")]
328:        formula = f"Value ~ Condition + (1 | VP)"
329:        model = pymer4.models.Lmer(formula, data=df_crit)
404:def plot_rating_agents_scale(df, save_path, scale="SPAI"):
422:        df_crit = df.loc[df["Criterion"] == label]
423:        df_crit = df_crit.sort_values(by=scale)
424:        # df_crit = df_crit.loc[~(df_crit["Condition"] == "unknown")]
426:        df_lmm = df_crit.copy()
427:        df_lmm = df_lmm.loc[df_lmm["Condition"].isin(["friendly", "unfriendly"])]
429:        df_lmm = df_lmm.rename(columns={scale: "scale"})
430:        formula = (f"Value ~  Condition + scale + Condition:scale + (1 | VP)")
431:        # formula = (f"Value ~  {SA_score} + Condition + click_count "
433:        model = pymer4.models.Lmer(formula, data=df_lmm)
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/virtualvisit/Code; grep -n "Acquisition\|Test\|Rating\|switch\|Switch\|shift\|Head\|Body\|resample\|50\b\|20ms\|shift(" preproc_gaze.py | head -80
```

```
20:        df = df.loc[(df[subset].shift(1) != df[subset]) | ((df[times] - df[times].shift(1)).dt.total_seconds() >= tolerance)]
22:        df = df.loc[(df[subset].shift(-1) != df[subset]) | ((df[times].shift(-1) - df[times]).dt.total_seconds() >= tolerance)]
59:        df_gaze_resampled = df_gaze.resample(f"{int(1/50 * 1000)}ms", on="timestamp").mean(numeric_only=True)
60:        df_gaze_resampled = df_gaze_resampled.reset_index()
61:        df_gaze_resampled = pd.merge_asof(df_gaze_resampled, df_gaze[["timestamp", "actor"]], on="timestamp", tolerance=timedelta(milliseconds=100))
62:        df_gaze_resampled["actor"] = df_gaze_resampled["actor"].fillna("")
80:        # For the Test Phase: Use the three minutes before the first room rating
81:        df_gaze_test = df_gaze_resampled.loc[(df_gaze_resampled["timestamp"] >= events["start_test"]) & (df_gaze_resampled["timestamp"] < events["start_roomrating2"])]
86:            for roi, searchstring in zip(["head", "body"], ["Head", "_Char"]):
88:                # searchstring = "Head"
93:                    switches_towards_roi = (df_gaze_test["actor"].str.contains(f"{character}Head") & (~(df_gaze_test["actor"].shift(fill_value="").str.contains(f"{character}Head")))).sum(axis=0)
95:                    switches_towards_roi = ((df_gaze_test["actor"].str.contains(f"{character}Head") | df_gaze_test["actor"].str.contains(f"{character}_Char")) &
96:                                            ~((df_gaze_test["actor"].shift().str.contains(f"{character}Head") | df_gaze_test["actor"].shift().str.contains(f"{character}_Char")))).sum(axis=0)
100:                                             'Phase': ["Test"],
106:                                             'Switches': [switches_towards_roi]})
109:        # For the Acquisition Phase: use the time between the closing of the "interaction widget" and the ending of the last interaction
110:        df_gaze_acq = df_gaze_resampled.loc[(df_gaze_resampled["timestamp"] >= events["start_acq"])
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/virtualvisit/Code; grep -n "def plot_interpersonal_distance\b\|def plot_interpersonal_distance(\|only_visible\|Actor\|Visible\|duplicated\|\[11, 55, 63\]\|11, 55\|def plot_clicks\|click_count\|formula = " plot_behavior.py | head -70
```

```
112:        formula = f"duration ~ phase + (1 | VP)"
132:    formula = f"duration ~ phase + room + {SA_score} + " \
259:    formula = f"duration ~ Condition + {SA_score} + " \
385:        formula = f"duration ~ phase + (1 | VP)"
406:    formula = f"duration ~ phase + Condition + {SA_score} + " \
674:    formula = f"duration ~ Condition + {SA_score} + " \
719:def plot_time_test_look_agents_dynamic(df, save_path, SA_score="SPAI", only_visible=True):
721:    df_test = df.loc[df["event"].str.contains("Test") & df["event"].str.contains("Vis") & ~df["event"].str.contains("Actor")]
790:    formula = f"duration ~ Condition + {SA_score} + " \
895:    df_test = df.loc[df["event"].str.contains("Test") & df["event"].str.contains("Vis") & ~df["event"].str.contains("Actor")]
959:        df_test = df.loc[df["event"].str.contains("Test") & df["event"].str.contains("Vis") & ~df["event"].str.contains("Actor")]
1019:def plot_interpersonal_distance(df, save_path, wave, dist="min", phase="Test", SA_score="SPAI", only_visible=False):
1033:            if only_visible:
1034:                df_test = df_test.loc[~df_test["event"].str.contains("Actor")]
1113:    formula = f"distance ~ Condition + {SA_score} + Condition:{SA_score} + (1 | VP)"
1148:    if only_visible:
1159:    if only_visible:
1160:        ax.set_ylabel(f"{title} Distance to Visible\nVirtual Agents [m] in {phase.capitalize()} Phase", fontsize="x-large")
1169:def plot_interpersonal_distance_sad(df, wave, dist="avg", phase="Test", SA_score="SPAI", only_visible=False):
1176:            if only_visible:
[... 24 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/virtualvisit/Code; grep -n "^def " plot_behavior.py; sed -n 125,140p plot_behavior.py; sed -n 250,265p plot_behavior.py; sed -n 395,415p plot_behavior.py; sed -n 665,680p plot_behavior.py; sed -n 785,795p plot_behavior.py; sed -n 1019,1050p plot_behavior.py; sed -n 1350,1365p plot_behavior.py; sed -n 1577,1600p plot_behavior.py
```

```
31:def plot_time_rooms(df, SA_score="SPAI"):
189:def plot_time_rooms_agents_static(df, save_path, SA_score="SPAI"):
305:def plot_time_rooms_agents_static_diff(df, save_path, SA_score="SPAI"):
476:def plot_time_test_rooms_agents_static_sad(df, SA_score="SPAI"):
535:def plot_time_rooms_agents_static_diff_sad(df, SA_score="SPAI"):
605:def plot_time_rooms_agents_dynamic(df, save_path, SA_score="SPAI"):
719:def plot_time_test_look_agents_dynamic(df, save_path, SA_score="SPAI", only_visible=True):
835:def plot_time_test_rooms_agents_dynamic_sad(df, SA_score="SPAI"):
893:def plot_time_test_look_agents_dynamic_sad(df, SA_score="SPAI"):
955:def plot_diff_duration(df, wave, SA_score="SPAI"):
1019:def plot_interpersonal_distance(df, save_path, wave, dist="min", phase="Test", SA_score="SPAI", only_visible=False):
1169:def plot_interpersonal_distance_sad(df, wave, dist="avg", phase="Test", SA_score="SPAI", only_visible=False):
1256:def plot_interpersonal_distance_diff(df, save_path, dist="avg", SA_score="SPAI"):
1430:def plot_interpersonal_distance_diff_sad(df, dist="avg", SA_score="SPAI"):
1511:def plot_diff_distance(df, wave, SA_score="SPAI"):
1577:def plot_clicks(df, save_path, SA_score="SPAI"):
1698:def plot_clicks_sad(df, SA_score="SPAI"):
1772:def plot_movement_single_plots(df, wave, SA_score="SPAI"):
1879:def plot_movement_sad(df, filepath, SA_score="SPAI", cutoff=None):
1979:def update_animation(num, data_hab, data_test, data_friendly, data_unfriendly, ax1, ax2, vp, spai, scalarMap):
[... 155 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/virtualvisit/Code; grep -n "55\b" plot_behavior.py behavior.ipynb preproc_behavior.py | head; grep -o 'plot_[a-z_]*([^)]*)' behavior.ipynb | sort | uniq | head -40
```

```
plot_behavior.py:127:            ax.text(np.mean([pos[0], pos[1]]), max * 1.055, p_sign, color='k', horizontalalignment='center')
plot_behavior.py:174:        ax.text(1.5, max*1.155, p_sign, color='k', horizontalalignment='center')
plot_behavior.py:401:            ax.text(np.mean([pos[0], pos[1]]), max * 1.055, p_sign, color='k', horizontalalignment='center')
plot_behavior.py:526:        ax.set_xticks(range(5.5, 55, 5))
plot_behavior.py:595:        ax.set_xticks(range(5.5, 55, 5))
plot_behavior.py:885:        ax.set_xticks(range(5.5, 55, 5))
plot_behavior.py:946:        ax.set_xticks(range(5.5, 55, 5))
plot_behavior.py:998:        ax.set_xticks(range(5.5, 55, 5))
plot_behavior.py:1238:        ax.set_xticks(range(5.5, 55, 5))
plot_behavior.py:1353:            ax.text(np.mean([pos[0], pos[1]]), max * 1.055, p_sign, color='k', horizontalalignment='center')
plot_clicks(df_events, save_path, SA_score)
plot_clicks_sad(df_events, SA_score)
plot_diff_distance(df_distance, wave, SA_score)
plot_diff_duration(df_events, wave, SA_score)
plot_diff_gaze(df_gaze, SA_score=SA_score)
plot_interpersonal_distance(df_distance, save_path, wave, dist, phase, SA_score)
plot_interpersonal_distance(df_distance, save_path, wave, dist, phase, SA_score, only_visible=False)
plot_interpersonal_distance(df_distance, save_path, wave, dist, phase, SA_score, only_visible=True)
plot_interpersonal_distance_diff(df_distance, save_path, dist, SA_score)
plot_interpersonal_distance_diff_sad(df_distance, dist, SA_score)
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/virtualvisit/Code; grep -o 'bad_vps = [^\\]*' behavior.ipynb; grep -n 'dist = \|phase = ' behavior.ipynb | head; sed -n 1256,1300p plot_behavior.py | grep -n "phase\|min\|Habituation\|df_subset ="
```

```
bad_vps = [11, 55, 63]
143:    "df_walk_dist = pd.read_csv(os.path.join(file_path, 'walking_distance.csv'), decimal='.', sep=';')"
338:    "dist = \"min\"\n",
339:    "phase = \"Test\"\n",
4:        df_subset = df.groupby(["VP", "phase", "Condition"]).mean(numeric_only=True).reset_index()
6:    elif dist == "min":
7:        df_subset = df.groupby(["VP", "phase", "Condition"]).min(numeric_only=True).reset_index()
9:    df_subset = df_subset.drop(columns=SA_score)
10:    df_subset = df_subset.merge(df[["VP", SA_score]].drop_duplicates(subset="VP"), on="VP")
13:    phases = ['Habituation', 'Test']
15:    df_subset = df_subset.loc[df_subset["Condition"].isin(conditions)]
25:        boxWidth = 1 / (len(phases) + 1)
26:        pos = [idx_condition + x * boxWidth for x in np.arange(1, len(phases) + 1)]
28:        for idx_phase, phase in enumerate(phases):
29:            # idx_phase = 0
30:            # phase = phases[idx_phase]
31:            df_phase = df_cond.loc[df_cond['phase'] == phase].reset_index(drop=True)
32:            df_phase = df_phase.dropna(subset="distance")
34:            if phase == "Habituation":
42:            for i in range(len(df_phase)):
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/virtualvisit/Code; sed -n 163,192p plot_physio.py; sed -n 196,224p plot_physio.py
```

```
def check_physio(filepath, physiology):
    df = pd.read_csv(os.path.join(filepath, f'{physiology}.csv'), decimal='.', sep=';')

    if physiology == "pupil":
        df = df.loc[~(df["Phase"].str.contains("Interaction") | df["Phase"].str.contains("Clicked") | df["Phase"].str.contains("resting") | df["Phase"].str.contains("Visible") | df["Phase"].str.contains("Acquisition"))]
        df_grouped = df.groupby(["VP"]).mean(numeric_only=True).reset_index()
        exclude_vp = list(df_grouped.loc[df_grouped["Proportion"] < .75, "VP"].unique())
        df_check = df_grouped.loc[df_grouped["Proportion"] >= .75]
        print(f"Participants included for {physiology}-analysis: {len(df_check['VP'].unique())}, remaining participants had {round(df_check['Proportion'].mean() * 100, 2)}% (SD={round(df_check['Proportion'].std() * 100, 2)}%) usable data")

    else:
        df = df.loc[~(df["Phase"].str.contains("Interaction") | df["Phase"].str.contains("Clicked") | df["Phase"].str.contains("resting") | df["Phase"].str.contains("Visible"))]
        df.loc[df["Phase"].str.contains("Orientation"), "phase"] = "Orientation"
        df.loc[df["Phase"].str.contains("Habituation"), "phase"] = "Habituation"
        df.loc[df["Phase"].str.contains("Test"), "phase"] = "Test"

        df_grouped = df.groupby(["VP", "phase"]).sum(numeric_only=True).reset_index()
        df_grouped.loc[df_grouped["phase"].str.contains("Orientation"), "total_duration"] = 30
        df_grouped.loc[df_grouped["phase"].str.contains("Habituation"), "total_duration"] = 180
        df_grouped.loc[df_grouped["phase"].str.contains("Test"), "total_duration"] = 180
[... 40 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/virtualvisit/Code; sed -n 224,275p plot_physio.py
```

```
# vp = 2
                df_vp = df.loc[df["VP"] == vp]
                for event in df_vp["event"].unique():
                    # event = "FriendlyInteraction"
                    df_event = df_vp.loc[df_vp["event"] == event]
                    eda_signal = df_event["EDA"].to_numpy()

                    # Get local minima and maxima
                    local_maxima = signal.argrelextrema(eda_signal, np.greater)[0]
                    peak_values = list(eda_signal[local_maxima])
                    peak_times = list(local_maxima)

                    local_minima = signal.argrelextrema(eda_signal, np.less)[0]
                    onset_values = list(eda_signal[local_minima])
                    onset_times = list(local_minima)

                    scr_onsets = []
                    scr_peaks = []
                    scr_amplitudes = []
                    scr_risetimes = []
[... 33 more lines not kept]
```

**Agent calls Bash**

```bash
curl -s "https://api.osf.io/v2/nodes/mc85y/files/osfstorage/" | python -c "
import sys,json
d=json.load(sys.stdin)
for x in d['data']: print(x['attributes']['kind'], x['attributes']['name'])
"; curl -s "https://api.osf.io/v2/nodes/mc85y/children/" | python -c "
import sys,json
d=json.load(sys.stdin)
for x in d['data']: print('child', x['id'], x['attributes']['title'])
"; curl -s "https://api.osf.io/v2/nodes/mc85y/files/" | python -c "
import sys,json
d=json.load(sys.stdin)
for x in d['data']: print('provider', x['attributes']['name'])
"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/virtualvisit/Code; grep -n "^def \|formula = \|only_head\|Condition\"\].isin\|isin(\[\"friendly" plot_gaze.py | head -40; grep -o 'plot_gaze[a-z_]*([^)]*)' gaze.ipynb | sort -u
```

```
23:def plot_et_validation(vps, filepath):
134:def plot_gaze(df, save_path, dv="Gaze Proportion", SA_score="SPAI", only_head=False):
149:    df = df.loc[df["Condition"].isin(conditions)]
154:    if only_head:
217:        if only_head:
224:        if only_head:
225:            formula = f"gaze ~ Condition + {SA_score} +" \
231:            formula = f"gaze ~ Condition + {SA_score} + ROI + " \
261:    if only_head:
268:def plot_gaze_phase(df, save_path, phase, dv="Gaze Proportion", SA_score="SPAI", only_head=False):
289:    df = df.loc[df["Condition"].isin(conditions)]
294:    if only_head:
299:    if only_head:
357:    if only_head:
364:    if only_head:
365:        formula = f"gaze ~ Condition + {SA_score} +" \
371:        formula = f"gaze ~ Condition + {SA_score} + ROI + " \
398:    if only_head:
416:    if not only_head:
420:def plot_gaze_roi(df, phase, dv="Gaze Proportion", SA_score="SPAI"):
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/virtualvisit/Code; grep -n "^def \|formula = \|post_hoc\|holm" plot_physio.py | sed -n 1,80p
```

```
26:def perform_lmm(df, dv, id, factors):
28:        formula = f"{dv} ~ {factors[0]} + (1 | {id})"
30:        formula = f"{dv} ~ {factors[0]} + {factors[1]} + {factors[0]}:{factors[1]} + (1 | {id})"
32:        formula = (f"{dv} ~ {factors[0]} + {factors[1]} + {factors[2]} + "
46:def perform_rmANCOVA(df, dv, id, factor_cat, factor_cont):
62:    formula = f"{dv} ~ C({factor_cat}) * {factor_cont} + (1|{id})"
77:def Ftest_p(df, id, dv, factors, time, method="anova"):
88:def perform_t_test(df, dv, id, factor):
97:def ttest_p(df, id, dv, factor, time):
104:def calculate_cluster_length(x, p_value):
125:def null_distribution_cluster_length(df, dv, factors, test, time, id, nperm=1000, method=None):
163:def check_physio(filepath, physiology):
194:def plot_physio_acq(filepath, save_path, test="F", SA_score="SPAI", permutations=1000):
354:            formula = (f"{column_name} ~ time + condition + {SA_score} + " \
367:            estimates, contrasts = model.post_hoc(marginal_vars="condition", p_adjust="holm")
402:def plot_physio_test(filepath, save_path, SA_score="SPAI"):
505:        formula = f"{physiology} ~ Condition + {SA_score} + " \
518:        estimates, contrasts = model.post_hoc(marginal_vars="Condition", p_adjust="holm")
557:def plot_physio_test_sad(filepath, SA_score="SPAI"):
645:def plot_physio_diff(filepath, save_path, SA_score="SPAI", visibility=False):
[... 13 more lines not kept]
```

**Agent**

Code checks are mostly consistent with the claims, but I found several errors. Applying fixes now.

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/gado-2025.yaml",
 "old_string": "    excluded as in the Methods (less than 75% usable ECG), giving 42. Reproduced when, under a\n    reading, the condition effect has at least two significant clusters and the unfriendly mean\n    rises above the friendly mean and later falls below it; partially reproduced with one\n    significant cluster in that pattern.",
 "new_string": "    excluded as in the Methods (less than 75% usable ECG), giving 42. The Methods and the code\n    disagree here, so the Methods' repeated-measures model, reading (b), is the one judged (a\n    repeated-measures ANCOVA and the random-intercept LMM give the same F for complete pairs);\n    reading (a), the code, is run and shown as a variant. Reproduced when, under reading (b), the\n    condition effect has at least two significant clusters and the unfriendly mean rises above the\n    friendly mean and later falls below it; partially reproduced with one significant cluster in\n    that pattern."
}
```

```
The file claims/gado-2025.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/gado-2025.yaml",
 "old_string": "    show an acceleration then a deceleration. Reproduced when, under a reading, the condition\n    effect has at least one significant cluster",
 "new_string": "    show an acceleration then a deceleration. Reproduced when, under reading (b), the condition\n    effect has at least one significant cluster"
}
```

```
The file claims/gado-2025.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/gado-2025.yaml",
 "old_string": "  statement: In both experiments the pupil dilates more after the unfriendly than after the\n    friendly reaction, with a significant condition cluster spanning almost the whole interaction.",
 "new_string": "  statement: In both experiments the pupil dilates more after the unfriendly than after the\n    friendly reaction; in Experiment 1 the significant condition cluster spans almost the whole\n    interaction."
}
```

```
The file claims/gado-2025.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/gado-2025.yaml",
 "old_string": "  criterion: The method of acq-hr-exp1 on pupil diameter, with its two readings, all 48\n    participants of each experiment. Reproduced when, in each experiment under a reading, a\n    significant condition cluster covers most of the 0 to 5 s window (more than half) with the\n    unfriendly mean above the friendly; partially reproduced when it holds in one experiment or\n    the cluster covers less than half.",
 "new_string": "  criterion: The method of acq-hr-exp1 on pupil diameter, judged on reading (b) with reading (a)\n    shown, all 48 participants of each experiment. The paper says \"almost the whole interaction\n    time\" for Experiment 1 only; for Experiment 2 it reports a main effect of condition without\n    its extent (Results, same paragraph; Discussion, paragraph 6, stronger dilation in both\n    experiments). The paper gives no number for \"almost the whole\"; more than half of the 0 to 5\n    s window is a choice made here, and the coverage is reported. Reproduced when in Experiment 1\n    a significant condition cluster covers more than half of the window and in Experiment 2 at\n    least one significant condition cluster is found, in both with the unfriendly mean above the\n    friendly; partially reproduced when it holds in one experiment or the Experiment 1 cluster\n    covers half the window or less."
}
```

```
The file claims/gado-2025.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/gado-2025.yaml",
 "old_string": "    when neither experiment shows a significant condition cluster; the clusters found and their\n    lengths are reported either way. Readings (a) and (b) of acq-hr-exp1 are both run; absence is\n    judged on reading (a), the code, which produced the paper's result.",
 "new_string": "    when neither experiment shows a significant condition cluster; the clusters found and their\n    lengths are reported either way. Absence is judged on the paper's test as the Methods write\n    it, the repeated-measures model, reading (b) of acq-hr-exp1; reading (a), the code, is shown\n    as a variant. Under (b), a participant left with one interaction after the skin conductance\n    response check enters the LMM but would drop from a repeated-measures ANCOVA; both are shown."
}
```

```
The file claims/gado-2025.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/gado-2025.yaml",
 "old_string": "    acq-hr-exp1, acq-hr-exp2 and acq-pupil, reading (a), at p < .05. Reproduced when none is\n    significant; not reproduced when any is.",
 "new_string": "    acq-hr-exp1, acq-hr-exp2 and acq-pupil, reading (b), the Methods' repeated-measures model, at\n    p < .05, with reading (a) shown as a variant. Reproduced when none is significant; not\n    reproduced when any is."
}
```

```
The file claims/gado-2025.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/gado-2025.yaml",
 "old_string": "  statement: In the test phase of both experiments participants show more attention shifts towards\n    the agents' bodies than towards their faces, the reverse of the acquisition phase.",
 "new_string": "  statement: In the test phase of both experiments participants show more attention shifts towards\n    the agents' bodies than towards their faces; in Experiment 1 this is the reverse of the\n    acquisition phase."
}
```

```
The file claims/gado-2025.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/gado-2025.yaml",
 "old_string": "    distance from both agents, but the main effect of social anxiety is not significant, nor is any\n    other effect.",
 "new_string": "    distance from both agents, but the main effect of social anxiety is not significant, nor is the\n    interaction of condition and social anxiety."
}
```

```
The file claims/gado-2025.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/gado-2025.yaml",
 "old_string": "    .05. Open detail, participants with no click on an agent; the code counts click events and so\n    leaves such participant and agent pairs out. Readings (a) the code; (b) those pairs entered as\n    0.",
 "new_string": "    .05. A participant with no click on an agent enters with a count of 0 (the code merges every\n    participant and agent pair and fills missing counts with 0), which gives the 96 rows that\n    the reported df (1, 46) imply."
}
```

```
The file claims/gado-2025.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd  grep -n "S12" claims/gado-2025.yaml
```

```
10:# Methods, Figures S1 to S12 legends, Tables S1 to S12). The supplement's tables are read from
816:  source: Supplement, Supplementary Results, Physiology, paragraph 1; Table S9; Figure S12
849:  source: Supplement, Supplementary Results, Physiology, paragraphs 2 and 3; Table S10; Figure S12
901:  source: Supplement, Supplementary Results, Physiology, paragraph 4; Table S11; Figure S12
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
p='claims/gado-2025.yaml'
s=open(p).read()
s=s.replace("# Methods, Figures S1 to S12 legends, Tables S1 to S12). The supplement's tables are read from",
"# Methods, Figures S1 to S11 legends, Tables S1 to S11; the text cites a Figure S12 for the\n# test-phase physiology, printed as Figure S11). The supplement's tables are read from")
for t in ["Table S9; Figure S12","Table S10; Figure S12","Table S11; Figure S12"]:
    s=s.replace(t, t.replace("Figure S12","Figure S11 (cited as Figure S12)"))
open(p,'w').write(s)
EOF
grep -n "S12\|S11 legends" claims/gado-2025.yaml
```

```
10:# Methods, Figures S1 to S11 legends, Tables S1 to S11; the text cites a Figure S12 for the
817:  source: Supplement, Supplementary Results, Physiology, paragraph 1; Table S9; Figure S11 (cited as Figure S12)
850:  source: Supplement, Supplementary Results, Physiology, paragraphs 2 and 3; Table S10; Figure S11 (cited as Figure S12)
902:  source: Supplement, Supplementary Results, Physiology, paragraph 4; Table S11; Figure S11 (cited as Figure S12)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/gado-2025.yaml",
 "old_string": "  - about: Experiment 1, phase x SPAI\n    test: LMM, F-test\n    statistic: F(1, 109.92) = 4.19\n    p: 0.043",
 "new_string": "  - about: Experiment 1, test phase, friendly against unfriendly\n    test: post-hoc t-test\n    statistic: t(110.09) = 0.99\n    p: 0.326\n  - about: Experiment 1, phase x SPAI\n    test: LMM, F-test\n    statistic: F(1, 109.92) = 4.19\n    p: 0.043"
}
```

```
The file claims/gado-2025.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/gado-2025.yaml",
 "old_string": "  statement: Skin conductance level is higher in the test than in the habituation phase in both\n    experiments; in Experiment 1 phase interacts with social anxiety, and in Experiment 2 condition",
 "new_string": "  statement: Skin conductance level is higher in the test than in the habituation phase in both\n    experiments; in Experiment 1 phase interacts with social anxiety and the conditions do not\n    differ within the test phase, and in Experiment 2 condition"
}
```

```
The file claims/gado-2025.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/gado-2025.yaml",
 "old_string": "    effects hold (test higher), the Experiment 1 phase x SPAI term holds, and in Experiment 2 the",
 "new_string": "    effects hold (test higher), the Experiment 1 phase x SPAI term holds, the Experiment 1\n    test-phase contrast of condition has p >= .05, and in Experiment 2 the"
}
```

```
The file claims/gado-2025.yaml has been updated successfully.
```

**Agent calls Bash**

```bash
cd  grep -l "^checks:" claims/*.yaml | head -2 | xargs -I{} sh -c 'sed -n "/^checks:/,\$p" {} | head -15'
```

```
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
checks:
- date: 2026-12-08
  kind: agent
  mo
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat >> claims/gado-2025.yaml <<'EOF'
checks:
- date: 2026-12-21
  kind: agent
  model: claude-opus-5-5
  ready: true
  changes:
  - Header. It listed Figures S1 to S12 and Tables S1 to S12; the supplement prints Figures S1 to S11 and Tables S1 to S11, and the figure the text cites as S12 (test-phase physiology) is printed as Figure S11. Header and the sources of supp-hr-phase, supp-scl-phase and supp-pupil-phase corrected.
  - acq-hr-exp1, acq-hr-exp2. The criteria accepted either the code's per-time-point OLS (reading a) or a repeated-measures model (reading b). The Methods say repeated-measures ANCOVA and the code does not fit one ("(1|VP)" in statsmodels OLS is not a random effect, checked in plot_physio.py, perform_rmANCOVA); where Methods and code disagree the protocol follows the Methods, so (b) is now judged and (a) shown as a variant.
  - acq-scr-none, acq-physio-no-spai. Absence was judged on reading (a), the code; the protocol judges absence on the paper's test as written, which the Methods give as a repeated-measures ANCOVA, so (b) is now judged and (a) shown. For skin conductance, how a participant left with one interaction enters is named.
  - acq-pupil. The statement and criterion required a cluster spanning almost the whole interaction in both experiments; the paper says this of Experiment 1 only and reports a condition effect without extent for Experiment 2. Statement and criterion now follow the paper; the more-than-half threshold for "almost the whole" is named as a choice the paper does not make.
  - test-shifts-roi. The statement called the Experiment 2 test-phase body preference the reverse of the acquisition phase; Experiment 2 had no ROI effect on shifts in the acquisition phase (Table S3, F = 1.12, p = .291), and the paper says "in contrast to the acquisition phase" for Experiment 1 only. Restricted to Experiment 1.
  - dist-exp2-spai-ns. The statement said no other effect is significant, which contradicts dist-exp2-condition; the paper's "all other main or interaction effects" leaves out the condition effect it has just reported. Now names the condition by SPAI interaction, as the criterion tests.
  - clicks-exp1. The criterion said the code leaves out participant and agent pairs without clicks and named this as an open detail; plot_clicks merges every pair and fills missing counts with 0, which also fits df (1, 46). The open detail is removed and pairs without clicks enter as 0.
  - supp-scl-phase. Added the Experiment 1 test-phase post-hoc contrast of condition, t(110.09) = 0.99, p = .326, which the supplement reports in the same paragraph, to the statement, statistics and criterion.
  - Open. The paper says its analysis code is on OSF (osf.io/mc85y), but the project holds only the folders Demo-Video, Aggregated Data, Preprint and Supplementary Material (file names listed, no file opened). The criteria take many details (windows, event selections, the SPAI z-scoring, the shift count, the Experiment 2 visibility selection) from github.com/sabrinagado/virtualvisit (commit 67bbbad), the first author's repository, which the paper does not link. The details checked here match that code, but the protocol names only code the paper links; whether this repository may settle details the Methods leave open is not settled here.
  - Open. physio-data-quality uses tolerances of 10% of each reported SD, a choice the paper does not make; kept, since the protocol default (10% of a mean near 99%) could not fail.
  - Open. The Discussion says the unfriendly agent was rated least likeable and drew more fear and anger than the neutral agent; the paper reports no test against the neutral or unknown agent (Table S1 compares friendly and unfriendly only; Figure S8 brackets without values), so no claim was added.
EOF
python tools/claims_check.py claims/gado-2025.yaml paper/10.3758-s13428-025-02627-0.txt; grep -nP "\x{2014}| rather" claims/gado-2025.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  python -c "
import yaml;d=yaml.safe_load(open('claims/gado-2025.yaml'))
import re
def walk(x,path=''):
    if isinstance(x,dict):
        for k,v in x.items(): walk(v,path+'.'+str(k))
    elif isinstance(x,list):
        for i,v in enumerate(x): walk(v,path+f'[{i}]')
    elif isinstance(x,str) and ': ' in x: print(path, x[:80])
walk(d)
"; git status --short
```

```
M claims/gado-2025.yaml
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

The file is ready for an attempt. I made eight corrections and left three problems open. Nothing is committed and only `claims/gado-2025.yaml` was edited.

**Checker:** `claims/gado-2025.yaml: 36 claims, 35 quotes, 50 statistical values, 0 problems`. It also passed before my edits (49 values then; I added one).

I checked every claim against the paper and the supplement. I also checked the method details the criteria take from the first author's code repository (github.com/sabrinagado/virtualvisit, commit 67bbbad). Most of them match the code. The ones that don't are fixed below.

**Changes, by claim**
- **Header, `supp-hr-phase`, `supp-scl-phase`, `supp-pupil-phase`:** the supplement prints Figures and Tables S1 to S11, not S12. The physiology figure the text calls "Figure S12" is printed as Figure S11. Header and sources corrected.
- **`acq-hr-exp1`, `acq-hr-exp2`:** the Methods say repeated-measures ANCOVA, but the code fits an ordinary regression in which "(1|VP)" is not a random effect. Where the two disagree the protocol follows the Methods, so the repeated-measures reading is now the one judged and the code's version is shown as a variant.
- **`acq-scr-none`, `acq-physio-no-spai`:** absence was judged on the code's version. The protocol judges absence on the paper's test as written, so these now use the repeated-measures reading too. I also named how a participant left with only one interaction enters the model.
- **`acq-pupil`:** the claim said a cluster spans "almost the whole interaction" in both experiments. The paper says that for Experiment 1 only. Statement and criterion corrected. The "more than half the window" cut-off is now labelled as a choice the paper does not make.
- **`test-shifts-roi`:** "the reverse of the acquisition phase" now applies to Experiment 1 only. Experiment 2 had no such effect in the acquisition phase (Table S3, p = .291).
- **`dist-exp2-spai-ns`:** the statement said "nor any other effect", which contradicts the significant condition effect in `dist-exp2-condition`. It now names the condition by social anxiety interaction, which is what the criterion tests.
- **`clicks-exp1`:** the claim said the code leaves out participant–agent pairs with no clicks and listed this as open. The code actually fills those pairs with 0, which also fits the reported df (1, 46). The open detail is removed.
- **`supp-scl-phase`:** added the Experiment 1 test-phase comparison of friendly and unfriendly, t(110.09) = 0.99, p = .326. The supplement reports it in the same paragraph.

**Open**
- **Code source:** the paper says its code is on OSF (osf.io/mc85y). I listed the project's file names (no file opened) and it holds no code. The criteria take many details from the author's GitHub repository, which the paper does not link. The protocol only names code the paper links, so whether that repository may settle these details is unresolved.
- **`physio-data-quality`:** its tolerances are 10% of each reported SD, which is not the paper's choice. I kept them because the protocol default (10% of a mean near 99%) could not fail.
- **Comparisons with the neutral agent:** the Discussion says the unfriendly agent was rated least likeable and feared more than the neutral one. The paper reports no test for this, so I added no claim.

## End of run

44 turns, 3 minutes, $2.00 at API prices, result: success.
