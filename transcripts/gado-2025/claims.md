# gado-2025 · claims · run 50723738466

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls paper/ claims/ tools/
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n "^#" docs/protocol.md; ls paper/ claims/ tools/
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 1,
 "limit": 200
}
```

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
[... 180 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/fouke-2025.yaml"
}
```

```
1	# Claims for Fouke, He, Loring & Naumann (2025) on dandiset 001453.
2	# Source: the accepted author manuscript in PubMed Central (PMC12218792), full text, read
3	# from its Results, figure legends and STAR Methods. The version of record is not open access.
4	#
5	# When these criteria were written, the author had seen the data check only: the file list,
6	# subject metadata, frame rates, units, trial structure and stimulus codes of every file, and
7	# the extent of positions. No claim's analysis had been run. The author had also read the
8	# outputs printed in the paper's own analysis notebook (Fig1-S1.ipynb, GitLab commit 33a5c29),
9	# which include per-stimulus median speeds and angular velocities and its statistics.
10	#
11	# The dandiset holds only the freely swimming tracking data of Figure 1 and Figure S1. Its
12	# stimulus codes 0 to 20 carry no names. The names come from the paper's code and from the
13	# stimulus software's protocol file (see stimulus-code-link), so the claims that need them
14	# use outside data and depend on that claim.
15	#
16	# Method choices fixed here, from the paper's Fig1-S1.ipynb where the Methods are silent: a
17	# trial is one stim_index; tracked frames only; positions smoothed with a Savitzky-Golay filter
18	# (21 frames, order 2); trials rejected when the absolute cumulative heading change exceeds
19	# 1000 degrees in the first 10 s or 2000 degrees in the first 35 s, or the mean speed exceeds
20	# 100 mm/s; measures taken from 3 s to 35 s after the first frame (the 3 s stationary phase is
[... 302 more lines not kept]
```

**Agent calls Bash**

```bash
wc -l paper/*.txt; head -40 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.3758-s13428-025-02627-0.txt",
 "offset": 40,
 "limit": 400
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.3758-s13428-025-02627-0.txt",
 "offset": 440,
 "limit": 1330
}
```

Result: not kept, because it reads the paper's text.

**Agent**

The full text and supplement are present (Europe PMC JATS plus the Springer supplement PDF). Next I'll look at the analysis code on OSF (mc85y) and leave the data files alone.

**Agent calls Bash**

```bash
curl -s "https://api.osf.io/v2/nodes/mc85y/files/osfstorage/?page[size]=100" | python3 -c "import json,sys; d=json.load(sys.stdin); [print(x['attributes']['kind'], x['attributes']['name'], x['attributes'].get('size'), x['id']) for x in d['data']]"; curl -s "https://api.osf.io/v2/nodes/mc85y/" | python3 -c "import json,sys; a=json.load(sys.stdin)['data']['attributes']; print(a['title']); print(a['description'])"; curl -s "https://api.osf.io/v2/nodes/mc85y/children/" | python3 -c "import json,sys; d=json.load(sys.stdin); [print(x['id'], x['attributes']['title']) for x in d['data']]"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
curl -s -w "\n%{http_code}\n" "https://api.osf.io/v2/nodes/mc85y/files/osfstorage/" | head -c 1500; echo; curl -s "https://api.osf.io/v2/nodes/mc85y/children/" | head -c 3000
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cat > $TMPDIR/osfls.py <<'EOF'
import json,urllib.request
def ls(url,ind=0):
    while url:
        d=json.load(urllib.request.urlopen(url))
        for x in d['data']:
            a=x['attributes']
            print('  '*ind+a['kind'][0], a['materialized_path'], a.get('size'), x['links'].get('download',''))
            if a['kind']=='folder':
                ls(x['relationships']['files']['links']['related']['href'],ind+1)
        url=d['links'].get('next')
ls("https://api.osf.io/v2/nodes/mc85y/files/osfstorage/")
EOF
python3 $TMPDIR/osfls.py
```

```
f /Demo-Video/ None 
  f /Demo-Video/Trailer_VirtualVisit.mp4 910390143 https://osf.io/download/nx4qv/
f /Aggregated Data/ None 
  f /Aggregated Data/Data-Wave1/ None 
    f /Aggregated Data/Data-Wave1/Conditions.xlsx 19613 https://osf.io/download/u2sba/
    f /Aggregated Data/Data-Wave1/walking_distance.csv 23228 https://osf.io/download/twdg7/
    f /Aggregated Data/Data-Wave1/distance_vh.csv 43922801 https://osf.io/download/qxc4r/
    f /Aggregated Data/Data-Wave1/scores_summary.csv 25687 https://osf.io/download/np7mh/
    f /Aggregated Data/Data-Wave1/eda.csv 251434 https://osf.io/download/mqn4h/
    f /Aggregated Data/Data-Wave1/events.csv 237859 https://osf.io/download/76nrq/
    f /Aggregated Data/Data-Wave1/eda_interaction.csv 1427673 https://osf.io/download/4hkzf/
    f /Aggregated Data/Data-Wave1/hr.csv 235492 https://osf.io/download/hk8ug/
    f /Aggregated Data/Data-Wave1/gaze.csv 433807 https://osf.io/download/zvhrj/
    f /Aggregated Data/Data-Wave1/hr_interaction.csv 1877093 https://osf.io/download/pt9zx/
    f /Aggregated Data/Data-Wave1/movement.csv 24038916 https://osf.io/download/65a58160c585fd0d069ce74e/
    f /Aggregated Data/Data-Wave1/pupil.csv 225184 https://osf.io/download/4mkuv/
    f /Aggregated Data/Data-Wave1/ratings.csv 289996 https://osf.io/download/gw3c6/
    f /Aggregated Data/Data-Wave1/pupil_interaction.csv 2859510 https://osf.io/download/mnfjt/
  f /Aggregated Data/Data-Wave2/ None 
    f /Aggregated Data/Data-Wave2/eda.csv 413013 https://osf.io/download/ykxdg/
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
curl -s "https://api.osf.io/v2/nodes/mc85y/files/" | python3 -c "import json,sys; d=json.load(sys.stdin); [print(x['attributes']['provider'], x['attributes']['name']) for x in d['data']]"; curl -s "https://api.osf.io/v2/nodes/mc85y/linked_nodes/" | python3 -c "import json,sys; d=json.load(sys.stdin); [print(x['id'], x['attributes']['title']) for x in d['data']]"; curl -s "https://api.osf.io/v2/nodes/mc85y/wikis/" | python3 -c "import json,sys; d=json.load(sys.stdin); [print(x['attributes']['name']) for x in d['data']]"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
curl -s "https://api.github.com/search/repositories?q=VirtualVisit" | python3 -c "import json,sys; d=json.load(sys.stdin); [print(x['full_name'], x['description']) for x in d.get('items',[])]"; curl -s "https://api.github.com/search/repositories?q=gado+virtual" | python3 -c "import json,sys; d=json.load(sys.stdin); [print(x['full_name'], x['description']) for x in d.get('items',[])]"; curl -s "https://api.github.com/users/SabrinaGado/repos" | head -c 600
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR && git clone -q https://github.com/sabrinagado/virtualvisit && cd virtualvisit && git log -3 --format='%H %ad %s' && find . -path ./.git -prune -o -type f -print | head -100
```

```
67bbbadec471bc975c8e86de1043ec0bf0e5ad01 Fri Dec 13 20:54:29 2024 +0100 add visualization of control ratings
62bc64e79b0fad3b82f520eff08fc4364fcc7c2f Sun Nov 3 11:41:57 2024 +0100 Update plots (bug fix SE)
667ba588a969c3c603fe551e4ee81153a72c0bc4 Thu Jun 6 19:09:39 2024 +0200 update code
./.gitignore
./README.md
./Code/plot_behavior.py
./Code/behavior.ipynb
./Code/physio.ipynb
./Code/sample_desc.R
./Code/preproc_scores.py
./Code/preproc_behavior.py
./Code/plot_physio.py
./Code/preproc_ratings.py
./Code/preproc_gaze.py
./Code/plot_scores.py
./Code/poweranalysis.py
./Code/toolbox/utils.py
./Code/toolbox/proc.py
./Code/plot_ratings.py
./Code/scores_ratings.ipynb
[... 7 more lines not kept]
```

**Agent**

The repo has preprocessing scripts and analysis notebooks (commit 67bbbad, December 2024). Now reading the model formulas and measures.

**Agent calls Bash**

```bash
cd $TMPDIR/virtualvisit && cat README.md | head -40; for f in Code/*.ipynb; do echo "=== $f"; python3 -c "
import json,sys
nb=json.load(open('$f'))
for c in nb['cells']:
    if c['cell_type']=='code':
        s=''.join(c['source'])
        print('---'); print(s[:4000])
" ; done > $TMPDIR/nbs.txt; wc -l $TMPDIR/nbs.txt; grep -n "Lmer\|formula\|lmer(\|anova(\|factors=\|ordered=\|SPAI\b" $TMPDIR/nbs.txt | head -80
```

```
# virtualvisit462 /tmp/claude-1001/nbs.txt
24:SA_score="SPAI"
171:SA_score="SPAI"
235:SA_score="SPAI"
249:plot_physio.plot_physio_acq(file_path, save_path, test="F", SA_score="SPAI", permutations=1000)
252:SA_score = "SPAI"
426:scales = ["SSQ-post", "SSQ-diff", "IPQ", "MPS", "ASI", "SPAI", "SIAS", "AQ", "ISK"]
455:plot_ratings.plot_rating_agents_scale(df_ratings, save_path, scale="SPAI")
456:plt.savefig(os.path.join(save_path, f"ratings_agents_SPAI.svg"), bbox_inches="tight")
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/virtualvisit/Code && grep -n "Lmer\|formula\|\.fit(\|anova(\|factors\|ordered\|zscore\|center\|mean()\b" *.py toolbox/*.py | head -80
```

```
plot_behavior.py:112:        formula = f"duration ~ phase + (1 | VP)"
plot_behavior.py:113:        model = pymer4.models.Lmer(formula, data=df_room)
plot_behavior.py:114:        model.fit(factors={"phase": ["Habituation", "Test"]}, summarize=False)
plot_behavior.py:115:        anova = model.anova(force_orthogonal=True)
plot_behavior.py:127:            ax.text(np.mean([pos[0], pos[1]]), max * 1.055, p_sign, color='k', horizontalalignment='center')
plot_behavior.py:132:    formula = f"duration ~ phase + room + {SA_score} + " \
plot_behavior.py:137:    model = pymer4.models.Lmer(formula, data=df_crit)
plot_behavior.py:138:    model.fit(factors={"phase": ["Habituation", "Test"], "room": ["Office", "Living", "Dining"]}, summarize=False)
plot_behavior.py:139:    anova = model.anova(force_orthogonal=True)
plot_behavior.py:158:        ax.text(1, max*1.105, p_sign, color='k', horizontalalignment='center')
plot_behavior.py:166:        ax.text(2, max*1.105, p_sign, color='k', horizontalalignment='center')
plot_behavior.py:174:        ax.text(1.5, max*1.155, p_sign, color='k', horizontalalignment='center')
plot_behavior.py:185:        ["Habituation", "Test"], loc="center right")
plot_behavior.py:259:    formula = f"duration ~ Condition + {SA_score} + " \
plot_behavior.py:263:    model = pymer4.models.Lmer(formula, data=df_crit)
plot_behavior.py:264:    model.fit(factors={"Condition": ["friendly", "unfriendly"]}, summarize=False)
plot_behavior.py:265:    anova = model.anova(force_orthogonal=True)
plot_behavior.py:282:        ax.text(np.mean([pos[0], pos[1]]), max*1.105, p_sign, color='k', horizontalalignment='center')
plot_behavior.py:385:        formula = f"duration ~ phase + (1 | VP)"
plot_behavior.py:386:        model = pymer4.models.Lmer(formula, data=df_cond)
[... 61 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/virtualvisit/Code && sed -n 1040,1130p plot_behavior.py; echo ----; sed -n 1270,1370p plot_behavior.py
```

```
conditions = ["friendly", "unfriendly"]
    df_test = df_test.loc[df_test["Condition"].isin(conditions)]
    titles = ["Friendly Agent", "Unfriendly Agent"]
    if dist == "avg":
        df_grouped = df_test.groupby(["VP", "Condition"]).mean(numeric_only=True).reset_index()
    elif dist == "min":
        df_grouped = df_test.groupby(["VP", "Condition"]).min(numeric_only=True).reset_index()
    df_grouped = df_grouped.drop(columns=SA_score)
    df_grouped = df_grouped.merge(df[["VP", SA_score]].drop_duplicates(subset="VP"), on="VP")

    # df_grouped_wide = df_grouped.pivot(index=['VP', 'SPAI'], columns="Condition", values='distance').reset_index()
    # df_grouped_wide.columns = ["VP", "SPAI", "Condition_friendly", "Condition_unfriendly"]
    # df_grouped_wide.to_csv(os.path.join(dir_path, f'Data-Wave{wave}', 'distance_wide.csv'), decimal='.', sep=';', index=False)
    # df_grouped = df_grouped.sort_values(by=SA_score)

    red = '#E2001A'
    green = '#B1C800'
    colors = [green, red]

    fig, ax = plt.subplots(nrows=1, ncols=1, figsize=(4.5, 5))
[... 174 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/virtualvisit/Code && grep -n "^def \|isin(\[\|\"event\"\]\|phase\"\] ==\|visible\|vis\b\|in_fov\|fov" plot_behavior.py | head -80
```

```
31:def plot_time_rooms(df, SA_score="SPAI"):
33:    df_subset = df.loc[df["event"].str.contains("Habituation") | df["event"].str.contains("Test")]
189:def plot_time_rooms_agents_static(df, save_path, SA_score="SPAI"):
191:    df_test = df.loc[df["event"].str.contains("Test")]
305:def plot_time_rooms_agents_static_diff(df, save_path, SA_score="SPAI"):
307:    df_subset = df.loc[df["event"].str.contains("Habituation") | df["event"].str.contains("Test")]
436:    p_test = contrasts.loc[contrasts["phase"] == "Test", "P-val"].item()
476:def plot_time_test_rooms_agents_static_sad(df, SA_score="SPAI"):
477:    df_subset = df.loc[df["event"].str.contains("Habituation") | df["event"].str.contains("Test")]
535:def plot_time_rooms_agents_static_diff_sad(df, SA_score="SPAI"):
536:    df_subset = df.loc[df["event"].str.contains("Habituation") | df["event"].str.contains("Test")]
605:def plot_time_rooms_agents_dynamic(df, save_path, SA_score="SPAI"):
607:    df_test = df.loc[df["event"].str.contains("Test") & df["event"].str.contains("With")]
719:def plot_time_test_look_agents_dynamic(df, save_path, SA_score="SPAI", only_visible=True):
721:    df_test = df.loc[df["event"].str.contains("Test") & df["event"].str.contains("Vis") & ~df["event"].str.contains("Actor")]
835:def plot_time_test_rooms_agents_dynamic_sad(df, SA_score="SPAI"):
836:    df_test = df.loc[df["event"].str.contains("Test") & df["event"].str.contains("With")]
893:def plot_time_test_look_agents_dynamic_sad(df, SA_score="SPAI"):
895:    df_test = df.loc[df["event"].str.contains("Test") & df["event"].str.contains("Vis") & ~df["event"].str.contains("Actor")]
955:def plot_diff_duration(df, wave, SA_score="SPAI"):
[... 36 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/virtualvisit/Code && sed -n 1019,1040p plot_behavior.py; sed -n 1256,1270p plot_behavior.py; grep -n "plot_interpersonal_distance\|plot_time_rooms\|plot_clicks\|plot_time_test_look\|wave\b\|^wave\|wave =" behavior.ipynb | head -40
```

```
def plot_interpersonal_distance(df, save_path, wave, dist="min", phase="Test", SA_score="SPAI", only_visible=False):
    # dist = "avg"
    # phase = "Interaction"
    # df = df_distance
    if dist == "avg":
        title = "Average"
    elif dist == "min":
        title = "Minimum"

    if wave == 1:
        df_test = df.loc[df["phase"].str.contains(phase)]
    elif wave == 2:
        if phase == "Test":
            df_test = df.loc[df["event"].str.contains("Test") & df["event"].str.contains("Vis")]
            if only_visible:
                df_test = df_test.loc[~df_test["event"].str.contains("Actor")]
            df_test = df_test.loc[~(df_test['event'].str.contains("Friendly") & df_test['event'].str.contains("Unfriendly"))]
            df_test = df_test.loc[~(df_test['event'].str.contains("Neutral") | df_test['event'].str.contains("Unknown"))]
        elif phase == "Interaction":
            df_test = df.loc[df["event"].str.contains(phase) & (~df["event"].str.contains("Neutral"))]
[... 52 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/virtualvisit/Code && python3 -c "
import json
nb=json.load(open('behavior.ipynb'))
for i,c in enumerate(nb['cells']):
    if c['cell_type']=='code':
        print('--- cell',i); print(''.join(c['source']))
" | sed -n 1,200p
```

```
--- cell 0
import os
import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress

pd.options.mode.chained_assignment = None
--- cell 1
from Code import plot_behavior, plot_gaze
--- cell 3
# ToDo: Adapt wave and problematic subject list
wave = 1
if wave == 1:
    problematic_subjects = [1, 3, 12, 19, 33, 45, 46]
elif wave == 2:
    problematic_subjects = [1, 2, 3, 4, 20, 29, 64]
--- cell 4
dir_path = os.getcwd()
dir_path = os.path.abspath(os.path.join(dir_path, os.pardir))
# ToDo: Adapt folder name
[... 127 more lines not kept]
```

**Agent**

Behavior analysis is clear (per-participant minimum distance, SPAI z-scored, LMM with participant intercept). Now the gaze, ratings and physiology code.

**Agent calls Bash**

```bash
cd $TMPDIR/virtualvisit/Code && grep -n "^def " plot_gaze.py plot_ratings.py plot_physio.py; sed -n 150,240p plot_gaze.py
```

```
plot_gaze.py:23:def plot_et_validation(vps, filepath):
plot_gaze.py:134:def plot_gaze(df, save_path, dv="Gaze Proportion", SA_score="SPAI", only_head=False):
plot_gaze.py:268:def plot_gaze_phase(df, save_path, phase, dv="Gaze Proportion", SA_score="SPAI", only_head=False):
plot_gaze.py:420:def plot_gaze_roi(df, phase, dv="Gaze Proportion", SA_score="SPAI"):
plot_gaze.py:564:def plot_gaze_roi_sad(df, save_path, phase, dv="Gaze Proportion", SA_score="SPAI"):
plot_gaze.py:631:def plot_gaze_sad(df, phase, dv="Gaze Proportion", SA_score="SPAI", only_head=False):
plot_gaze.py:724:def plot_diff_gaze(df, SA_score="SPAI"):
plot_ratings.py:23:def plot_rating_vr(df):
plot_ratings.py:91:def plot_rating_rooms(df, wave):
plot_ratings.py:265:def plot_rating_agents(df):
plot_ratings.py:380:def corr_ratings(df):
plot_ratings.py:404:def plot_rating_agents_scale(df, save_path, scale="SPAI"):
plot_ratings.py:545:def plot_rating_agents_sad_clicks(df, df_events, SA_score="SPAI"):
plot_physio.py:26:def perform_lmm(df, dv, id, factors):
plot_physio.py:46:def perform_rmANCOVA(df, dv, id, factor_cat, factor_cont):
plot_physio.py:77:def Ftest_p(df, id, dv, factors, time, method="anova"):
plot_physio.py:88:def perform_t_test(df, dv, id, factor):
plot_physio.py:97:def ttest_p(df, id, dv, factor, time):
plot_physio.py:104:def calculate_cluster_length(x, p_value):
plot_physio.py:125:def null_distribution_cluster_length(df, dv, factors, test, time, id, nperm=1000, method=None):
[... 99 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/virtualvisit/Code && python3 -c "
import json
nb=json.load(open('gaze.ipynb'))
for i,c in enumerate(nb['cells']):
    if c['cell_type']=='code':
        print('--- cell',i); print(''.join(c['source']))
"; sed -n 268,290p plot_gaze.py; sed -n 340,380p plot_gaze.py
```

```
--- cell 0
import os
import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress

pd.options.mode.chained_assignment = None
--- cell 1
from Code import plot_gaze
--- cell 3
# ToDo: Adapt wave and problematic subject list
wave = 1
if wave == 1:
    problematic_subjects = [1, 3, 12, 19, 33, 45, 46]
elif wave == 2:
    problematic_subjects = [1, 2, 3, 4, 20, 29, 64]
--- cell 4
dir_path = os.getcwd()
dir_path = os.path.abspath(os.path.join(dir_path, os.pardir))
# ToDo: Adapt folder name
[... 113 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/virtualvisit/Code && grep -n "^def \|Proportion\|Switches\|switch\|shift\|resample\|50\b\|\"head\"\|\"body\"\|Phase\b" preproc_gaze.py | head -60
```

```
18:def drop_consecutive_duplicates(df, subset, keep="first", times="timestamp", tolerance=0.1):
20:        df = df.loc[(df[subset].shift(1) != df[subset]) | ((df[times] - df[times].shift(1)).dt.total_seconds() >= tolerance)]
22:        df = df.loc[(df[subset].shift(-1) != df[subset]) | ((df[times].shift(-1) - df[times]).dt.total_seconds() >= tolerance)]
26:def get_gaze(vps, filepath, wave, df_scores):
59:        df_gaze_resampled = df_gaze.resample(f"{int(1/50 * 1000)}ms", on="timestamp").mean(numeric_only=True)
60:        df_gaze_resampled = df_gaze_resampled.reset_index()
61:        df_gaze_resampled = pd.merge_asof(df_gaze_resampled, df_gaze[["timestamp", "actor"]], on="timestamp", tolerance=timedelta(milliseconds=100))
62:        df_gaze_resampled["actor"] = df_gaze_resampled["actor"].fillna("")
80:        # For the Test Phase: Use the three minutes before the first room rating
81:        df_gaze_test = df_gaze_resampled.loc[(df_gaze_resampled["timestamp"] >= events["start_test"]) & (df_gaze_resampled["timestamp"] < events["start_roomrating2"])]
86:            for roi, searchstring in zip(["head", "body"], ["Head", "_Char"]):
87:                # roi = "head"
92:                if roi == "head":
93:                    switches_towards_roi = (df_gaze_test["actor"].str.contains(f"{character}Head") & (~(df_gaze_test["actor"].shift(fill_value="").str.contains(f"{character}Head")))).sum(axis=0)
94:                elif roi == "body":
95:                    switches_towards_roi = ((df_gaze_test["actor"].str.contains(f"{character}Head") | df_gaze_test["actor"].str.contains(f"{character}_Char")) &
96:                                            ~((df_gaze_test["actor"].shift().str.contains(f"{character}Head") | df_gaze_test["actor"].shift().str.contains(f"{character}_Char")))).sum(axis=0)
100:                                             'Phase': ["Test"],
104:                                             'Gaze Proportion': [proportion],
106:                                
[... 34 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/virtualvisit/Code && sed -n 84,92p preproc_gaze.py; sed -n 104,125p plot_ratings.py; sed -n 404,420p plot_ratings.py; grep -n "formula\|Lmer\|fit(\|zscore\|std()" plot_ratings.py
```

```
for character in ["Bryan", "Emanuel", "Ettore", "Oskar"]:
            # character = "Emanuel"
            for roi, searchstring in zip(["head", "body"], ["Head", "_Char"]):
                # roi = "head"
                # searchstring = "Head"
                number = len(df_gaze_test.loc[df_gaze_test['actor'].str.contains(f"{character}{searchstring}")])
                proportion = 0 if number == 0 else number / len(df_gaze_test)

                if roi == "head":
        pos = [idx_room + x * boxWidth for x in np.arange(1, len(phases) + 1)]

        for idx_phase, phase in enumerate(phases):
            # idx_phase = 0
            # phase = phases[idx_phase]
            df_phase = df.loc[(df["Phase"] == phase) & (df["Object"] == room)]
            df_phase = df_phase.dropna(subset="Value")

            if (phase == "Test") & ((room == "Living") | (room == "Dining")) & (wave == 1):
                conditions = ['friendly', 'unfriendly']
                boxWidth_room = boxWidth/2
[... 50 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/virtualvisit/Code && sed -n 420,445p plot_ratings.py; python3 -c "
import json
nb=json.load(open('scores_ratings.ipynb'))
for i,c in enumerate(nb['cells']):
    if c['cell_type']=='code':
        s=''.join(c['source'])
        if 'rating' in s.lower(): print('--- cell',i); print(s[:1500])
" | head -80
```

```
# label = labels[idx_label]
        print(f"\n{label}")
        df_crit = df.loc[df["Criterion"] == label]
        df_crit = df_crit.sort_values(by=scale)
        # df_crit = df_crit.loc[~(df_crit["Condition"] == "unknown")]

        df_lmm = df_crit.copy()
        df_lmm = df_lmm.loc[df_lmm["Condition"].isin(["friendly", "unfriendly"])]
        df_lmm[scale] = (df_lmm[scale] - df_lmm[scale].mean()) / df_lmm[scale].std()
        df_lmm = df_lmm.rename(columns={scale: "scale"})
        formula = (f"Value ~  Condition + scale + Condition:scale + (1 | VP)")
        # formula = (f"Value ~  {SA_score} + Condition + click_count "
        #            f"+ Condition:{SA_score} + Condition:click_count + click_count:{SA_score} + Condition:{SA_score}:click_count + (1 | VP)")
        model = pymer4.models.Lmer(formula, data=df_lmm)
        model.fit(factors={"Condition": ["friendly", "unfriendly"]}, summarize=False)
        anova = model.anova(force_orthogonal=True)
        anova['p_eta_2'] = anova.apply(lambda x: utils.partial_eta_squared(x['F-stat'], x['NumDF'], x['DenomDF']), axis=1)
        anova['p_eta_2_CI'] = anova.apply(lambda x: utils.partial_eta_squared_ci(x['F-stat'], x['NumDF'], x['DenomDF']), axis=1)
        # estimates, contrasts = model.post_hoc(marginal_vars="Condition", p_adjust="holm")

[... 38 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/virtualvisit/Code && sed -n 26,162p plot_physio.py; sed -n 194,260p plot_physio.py
```

```
def perform_lmm(df, dv, id, factors):
    if len(factors) == 1:
        formula = f"{dv} ~ {factors[0]} + (1 | {id})"
    elif len(factors) == 2:
        formula = f"{dv} ~ {factors[0]} + {factors[1]} + {factors[0]}:{factors[1]} + (1 | {id})"
    elif len(factors) == 3:
        formula = (f"{dv} ~ {factors[0]} + {factors[1]} + {factors[2]} + "
                   f"{factors[0]}:{factors[1]} + {factors[0]}:{factors[2]} + {factors[1]}:{factors[2]} + "
                   f"{factors[0]}:{factors[1]}:{factors[2]}+ (1 | {id})")
    factor_dict = {}
    for factor in factors:
        if 1 < len(df[factor].unique()) < 10:
            factor_dict[factor] = list(df[factor].unique())

    model = pymer4.models.Lmer(formula, data=df)
    model.fit(factors=factor_dict, summarize=False)
    anova = model.anova()
    return anova[["F-stat"]].transpose()


[... 185 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/virtualvisit/Code && sed -n 260,330p plot_physio.py; sed -n 163,193p plot_physio.py
```

```
phases = ["FriendlyInteraction", "UnfriendlyInteraction"]
        titles = ["Friendly Interaction", "Unfriendly Interaction"]
        df = df.loc[df["event"].isin(phases)]
        df = df.loc[df["time"] <= 5]
        for idx_phase, phase in enumerate(phases):
            # idx_phase = 0
            # phase = phases[idx_phase]
            df_phase = df.loc[df['event'] == phase]

            times = df_phase["time"].unique()
            mean = df_phase.groupby("time")[column_name].mean()
            sem = df_phase.groupby("time")[column_name].sem()

            # Plot line
            axes[physio_idx].plot(times, mean, '-', color=colors[idx_phase], label=titles[idx_phase])
            axes[physio_idx].fill_between(times, mean + sem, mean - sem, alpha=0.2, color=colors[idx_phase])

        if test == "t":
            null_distribution = null_distribution_cluster_length(df, column_name, id="VP", factors=["condition"], test="t", time="time", nperm=permutations)
            critical_lengths_null = null_distribution.quantile(.95, axis=0)
[... 82 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,80p tools/claims_check.py; ls tools/api_schemas | head
```

```
"""Check a claims file against the full text of its paper.

    python tools/claims_check.py claims/<dandiset>/<doi>.yaml paper/<text>.txt [more texts ...]

Validates the file against schemas/claims.schema.json, checks every quote word for word
(fragments split on "...", found in order) and looks for every recorded p-value and
confidence-interval bound in the text. The text may be plain text, HTML or JATS XML; several
files (a paper and its supplement) are searched together. A value printed in a form the
checker does not know (a garbled PDF glyph, "p = 0.04, 0.05 and 0.16") is reported, to be
confirmed by reading. Exits non-zero on any problem.
"""

from __future__ import annotations

import html
import re
import sys
import unicodedata
from pathlib import Path

[... 67 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -c "
import json;s=json.load(open('schemas/claims.schema.json'));print(json.dumps(s,indent=1)[:5000])"; cat papers/datasets/gado-2025.yaml 2>/dev/null; ls claims/*.yaml | xargs grep -l "archive: osf" | head -3
```

```
{
 "$schema": "https://json-schema.org/draft/2020-12/schema",
 "title": "Claims proposed for one target (a dataset and one of its papers)",
 "description": "Draft. To be revised after the pilot.",
 "type": "object",
 "additionalProperties": false,
 "required": [
  "schema_version",
  "paper",
  "claims"
 ],
 "properties": {
  "schema_version": {
   "const": 2
  },
  "dataset": {
   "description": "Before the cutover to paper-first records, the dataset a per-dataset claims file was read for. A paper's own claims file (claims/<paper>.yaml) leaves it out.",
   "type": "object",
   "additionalProperties": false,
   "required": [
[... 139 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -c "
import json;s=json.load(open('schemas/claims.schema.json'));print(json.dumps(s['\$defs'],indent=1)[:4000]); print(list(s['properties']['claims']['items']['properties']))"; head -40 claims/moffat-2025.yaml
```

```
{
 "expected": {
  "type": "object",
  "additionalProperties": false,
  "required": [
   "quantity",
   "value"
  ],
  "properties": {
   "quantity": {
    "type": "string"
   },
   "value": {
    "type": "number"
   },
   "tolerance": {
    "type": "number",
    "minimum": 0
   },
   "unit": {
[... 123 more lines not kept]
```

**Agent**

I have the measure definitions. One more check, on the supplement's test-phase physiology models, before writing.

**Agent calls Bash**

```bash
cd $TMPDIR/virtualvisit/Code && grep -n "formula\|fit(factors\|post_hoc\|isin(\[\|wave ==\|conditions = \|phases = " plot_physio.py | sed -n 1,80p; python3 -c "
import json
nb=json.load(open('physio.ipynb'))
for i,c in enumerate(nb['cells']):
    if c['cell_type']=='code':
        s=''.join(c['source'])
        if 'plot_physio' in s: print('--- cell',i); print(s[:800])
"
```

```
15:from statsmodels.formula.api import ols
28:        formula = f"{dv} ~ {factors[0]} + (1 | {id})"
30:        formula = f"{dv} ~ {factors[0]} + {factors[1]} + {factors[0]}:{factors[1]} + (1 | {id})"
32:        formula = (f"{dv} ~ {factors[0]} + {factors[1]} + {factors[2]} + "
40:    model = pymer4.models.Lmer(formula, data=df)
41:    model.fit(factors=factor_dict, summarize=False)
62:    formula = f"{dv} ~ C({factor_cat}) * {factor_cont} + (1|{id})"
65:    model = ols(formula, data=df).fit()
206:    figure_heigth = 5.25 if wave == 2 else 5
207:    legend = True if wave == 2 else False
261:        phases = ["FriendlyInteraction", "UnfriendlyInteraction"]
354:            formula = (f"{column_name} ~ time + condition + {SA_score} + " \
358:            model = pymer4.models.Lmer(formula, data=df_resample)
359:            model.fit(factors={"condition": ["friendly", "unfriendly"]}, summarize=False)
367:            estimates, contrasts = model.post_hoc(marginal_vars="condition", p_adjust="holm")
445:        conditions = ["friendly", "unfriendly"]
505:        formula = f"{physiology} ~ Condition + {SA_score} + " \
508:        model = pymer4.models.Lmer(formula, data=df_crit)
509:        model.fit(factors={"Condition": ["friendly", "unfriendly"]}, summarize=False)
518:        estimates, contrasts = model.post_hoc(marginal_vars="Condition", p_adjust="holm")
[... 58 more lines not kept]
```

**Agent**

I have what I need: the paper, the supplement, and the code's model formulas. Writing the claims file now.

**Agent calls Write**

```json
{
 "file_path": "claims/gado-2025.yaml",
 "content": "# Claims for Gado & Gamer (2025), \"Studying the influence of single social interactions on\n# approach and avoidance behavior: A multimodal investigation in immersive virtual reality\",\n# Behavior Research Methods, doi:10.3758/s13428-025-02627-0, tested on OSF:mc85y.\n# Written by an agent (model \"claude-opus-5-5\", Claude Code, runner \"GitHub Actions\"), 2026-12-21,\n# protocol pilot-20 (docs/protocol.md, Reader).\n#\n# Text read: the version of record as served by Europe PMC (PMC12031922, open access JATS,\n# flattened), main text with Methods, Results and figure legends, and the supplement\n# (13428_2025_2627_MOESM1_ESM.pdf, Supplementary file 1, from the publisher's site; Supplementary\n# Methods, Figures S1 to S12 legends, Tables S1 to S12). The supplement's tables are read from\n# the extracted text, one cell per line. The supplement's physiology text cites its tables one\n# number off (text \"Table S10\" for heart rate is printed as Table S9, and so on); the tables are\n# identified here by their titles. Three partial eta squared values in that text differ from the\n# tables (Experiment 2 heart rate phase .06 against .07, skin conductance phase .32 against .34,\n# pupil phase .33 against .36); no claim rests on them.\n#\n# Code. The paper says the code for all analyses and plots is on OSF at osf.io/mc85y, but that\n# project holds no code: only a demo video, aggregated data, the preprint and the supplement.\n# The first author's public repository github.com/sabrinagado/virtualvisit (commit 67bbbad,\n# 2024-12-13) holds Python preprocessing scripts (preproc_*.py), plotting and statistics scripts\n# (plot_ratings.py, plot_gaze.py, plot_behavior.py, plot_physio.py) and the notebooks that call\n# them (scores_ratings.ipynb, gaze.ipynb, behavior.ipynb, physio.ipynb), for both experiments\n# (\"wave = 1\" or 2). The paper does not link it; it is read as the paper's analysis code because\n# it is the authors' code for this study and its models give the degrees of freedom the paper\n# reports. Where it settles a detail the Methods leave open, the criterion says so.\n# Note on this reading: looking for the code, the reader listed the OSF project's file tree (file\n# names only); no data file was opened, and no claim or criterion rests on the listing.\n#\n# Data the paper used. Two independent experiments, each with 48 valid female participants (18 to\n# 40 years); Experiment 1 recruited 64, Experiment 2 recruited 70. Design per participant: one\n# minute resting state; practice phase in VR (omnidirectional treadmill, HP Reverb G2 Omnicept\n# HMD with eye tracker at 120 Hz); habituation phase (room tour, then 3 min free exploration of a\n# flat with office, living room and dining room, then room comfort ratings); acquisition phase on\n# the terrace with three male virtual agents, one friendly, one unfriendly, one neutral, one\n# interaction each; social approach-avoidance test phase of 3 min, in which the friendly and\n# unfriendly agents sit in the living and dining rooms (Experiment 1) or walk around freely\n# (Experiment 2); room ratings; agent ratings (0 to 100) of likeability, fear, anger and\n# attractiveness for the friendly, unfriendly, neutral and an unknown agent, and of previous\n# behavior for the first three. Questionnaires: SPAI (primary social anxiety measure), SIAS,\n# ASI-3, ISK, AQ-K, SSQ, IPQ, MPS. Roles, agents and room assignment are counterbalanced (4! x 2 =\n# 48). Measured variables: positions of participant and agents at about 10 Hz downsampled to 5 Hz;\n# room events and clicks on agents; gaze target object per frame, resampled to 50 Hz; ECG (1024\n# Hz) and EDA (32 Hz) from Movisens sensors; pupil diameter. Physiological measures are baseline\n# corrected with the last 30 s of the practice phase. The paper deposits a demo video, the\n# supplement and aggregated data on OSF; the VR games and raw data are on request only.\n#\n# Methods fixed by the paper and code for every LMM claim. Linear mixed models in Pymer4 (lme4)\n# with a random intercept per participant, F-tests with type III sums of squares, orthogonal\n# polynomial contrasts and Satterthwaite degrees of freedom (Methods, Statistical analyses).\n# \"Level of social anxiety\" is the SPAI score, z-scored over the rows entering each model, as in\n# the code (df_crit[SA_score] standardised before each Lmer call); the Methods do not say how it\n# enters. Condition is friendly against unfriendly unless a claim says otherwise. Each claim is\n# judged on its own model: reproduced when the named effect has p < .05 in the stated direction\n# and its F is within the tolerance; partially reproduced when p < .05 in that direction but F is\n# outside the tolerance. Claims of absence are judged on the same LMM at p < .05, as the paper\n# tests them.\nschema_version: 2\npaper: doi:10.3758/s13428-025-02627-0\nclaims:\n- id: sample-exp1\n  statement: Experiment 1 recruited 64 participants to obtain 48 valid data sets, all female, mean\n    age 23.1 years (SD 3.3, range 18 to 32).\n  source: Methods, Participants, paragraph 3\n  quote: To obtain 48 valid observations, we had to recruit 64 participants for the first\n    experiment ... The included participants were all female and had a mean age of 23.1 years (\n    SD = 3.3, range = 18–32)\n  expected:\n  - quantity: Experiment 1 included participants\n    value: 48\n    tolerance: 0\n  - quantity: Experiment 1 mean age\n    value: 23.1\n    tolerance: 0.05\n    unit: years\n  - quantity: Experiment 1 age SD\n    value: 3.3\n    tolerance: 0.05\n    unit: years\n  criterion: A count and descriptive statistics of the included sample, so the tolerances are\n    rounding to the printed precision. Reproduced when the dataset's included participants of\n    Experiment 1 number 48 and their age mean and SD round to the printed values, with range 18\n    to 32.\n- id: sample-exp2\n  statement: Experiment 2 recruited 70 participants, excluded 22, and kept 48, all female, mean age\n    23.5 years (SD 4.0, range 19 to 37).\n  source: Methods, Participants, paragraph 4\n  quote: In the second experiment, we recruited 70 participants, of which 22 participants had to be\n    excluded ... The final sample of 48 participants (all female) had a mean age of 23.5 years (\n    SD = 4.0, range = 19–37)\n  expected:\n  - quantity: Experiment 2 included participants\n    value: 48\n    tolerance: 0\n  - quantity: Experiment 2 mean age\n    value: 23.5\n    tolerance: 0.05\n    unit: years\n  - quantity: Experiment 2 age SD\n    value: 4.0\n    tolerance: 0.05\n    unit: years\n  criterion: As for sample-exp1, with range 19 to 37.\n- id: ratings-likeability\n  statement: In both experiments the friendly agent is rated more likeable than the unfriendly\n    agent.\n  source: Results, Subjective ratings, paragraph 1; Figure 2A and 2D; Table S1\n  quote: In both experiments, we found significant differences in the rating of the friendly and\n    the unfriendly virtual agents regarding likeability, fear, and anger (likeability in Experiment\n    1: F (1, 46) = 209.54, p < .001\n  statistics:\n  - about: Experiment 1, condition main effect\n    test: LMM, F-test (type III, Satterthwaite)\n    statistic: F(1, 46) = 209.54\n    p: 0.001\n    p_relation: \"<\"\n    n: 48 participants\n  - about: Experiment 2, condition main effect\n    test: LMM, F-test (type III, Satterthwaite)\n    statistic: F(1, 46) = 177.85\n    p: 0.001\n    p_relation: \"<\"\n    n: 48 participants\n  expected:\n  - quantity: Experiment 1 condition F\n    value: 209.54\n    tolerance: 20.95\n  - quantity: Experiment 2 condition F\n    value: 177.85\n    tolerance: 17.79\n  criterion: Per experiment, the LMM Value ~ Condition + SPAI + Condition x SPAI + (1 | VP) on the\n    likeability ratings of the friendly and unfriendly agents (plot_ratings.py,\n    plot_rating_agents_scale). The direction (friendly higher) is from the Discussion, paragraph 2.\n    The Methods (Statistical analyses, paragraph 2) name a four-level factor (friendly,\n    unfriendly, neutral, unknown), but the reported F(1, 46) and the code use two levels; the\n    two-level model is the reading tested, and a four-level model is shown as a variant. Judged as\n    the header says, in each experiment; partially reproduced when it holds in one only.\n- id: ratings-fear\n  statement: In both experiments participants report more fear of the unfriendly than of the\n    friendly agent.\n  source: Results, Subjective ratings, paragraph 1; Figure 2B and 2E; Table S1\n  quote: fear in Experiment 1 F (1, 46) = 48.04, p < .001\n  statistics:\n  - about: Experiment 1, condition main effect\n    test: LMM, F-test (type III, Satterthwaite)\n    statistic: F(1, 46) = 48.04\n    p: 0.001\n    p_relation: \"<\"\n    n: 48 participants\n  - about: Experiment 2, condition main effect\n    test: LMM, F-test (type III, Satterthwaite)\n    statistic: F(1, 46) = 55.08\n    p: 0.001\n    p_relation: \"<\"\n    n: 48 participants\n  expected:\n  - quantity: Experiment 1 condition F\n    value: 48.04\n    tolerance: 4.8\n  - quantity: Experiment 2 condition F\n    value: 55.08\n    tolerance: 5.51\n  criterion: As ratings-likeability, on the fear ratings, with the unfriendly agent higher\n    (Discussion, paragraph 2).\n- id: ratings-anger\n  statement: In both experiments participants report more anger towards the unfriendly than\n    towards the friendly agent.\n  source: Results, Subjective ratings, paragraph 1; Figure 2C and 2F; Table S1\n  quote: anger in Experiment 1 F (1, 46) = 98.14, p < .001\n  statistics:\n  - about: Experiment 1, condition main effect\n    test: LMM, F-test (type III, Satterthwaite)\n    statistic: F(1, 46) = 98.14\n    p: 0.001\n    p_relation: \"<\"\n    n: 48 participants\n  - about: Experiment 2, condition main effect\n    test: LMM, F-test (type III, Satterthwaite)\n    statistic: F(1, 46) = 99.83\n    p: 0.001\n    p_relation: \"<\"\n    n: 48 participants\n  expected:\n  - quantity: Experiment 1 condition F\n    value: 98.14\n    tolerance: 9.81\n  - quantity: Experiment 2 condition F\n    value: 99.83\n    tolerance: 9.98\n  criterion: As ratings-likeability, on the anger ratings, with the unfriendly agent higher\n    (Discussion, paragraph 2).\n- id: ratings-attractiveness-behavior\n  statement: The friendly and unfriendly agents also differ in rated attractiveness and in rated\n    previous behavior, in both experiments.\n  source: Results, Subjective ratings, paragraph 1; Table S1; Figure S8\n  quote: Similar differences were found for the ratings of attractiveness and the previous behavior\n    of the virtual agents (see Table S1 and Fig. S8 )\n  statistics:\n  - about: Experiment 1, attractiveness, condition\n    test: LMM, F-test\n    statistic: F(1, 46) = 28.47\n    p: 0.001\n    p_relation: \"<\"\n  - about: Experiment 1, previous behavior, condition\n    test: LMM, F-test\n    statistic: F(1, 92) = 327.91\n    p: 0.001\n    p_relation: \"<\"\n  - about: Experiment 2, attractiveness, condition\n    test: LMM, F-test\n    statistic: F(1, 46) = 26.42\n    p: 0.001\n    p_relation: \"<\"\n  - about: Experiment 2, previous behavior, condition\n    test: LMM, F-test\n    statistic: F(1, 92) = 299.68\n    p: 0.001\n    p_relation: \"<\"\n  expected:\n  - quantity: Experiment 1 attractiveness condition F\n    value: 28.47\n    tolerance: 2.85\n  - quantity: Experiment 1 previous behavior condition F\n    value: 327.91\n    tolerance: 32.79\n  - quantity: Experiment 2 attractiveness condition F\n    value: 26.42\n    tolerance: 2.64\n  - quantity: Experiment 2 previous behavior condition F\n    value: 299.68\n    tolerance: 29.97\n  criterion: As ratings-likeability, on attractiveness and on previous behavior. The paper gives no\n    direction for attractiveness; the direction found is reported. For previous behavior the\n    friendly agent is expected higher, as the inclusion criterion requires (Methods,\n    Participants, paragraph 3). The previous-behavior rows of Table S1 have denominator df 92, not\n    46, which the paper does not explain; with 96 observations and four fixed terms, 92 is what a\n    fit with no participant variance gives, so the same two-level model is the reading tested.\n    Reproduced when all four effects hold; partially reproduced for two or three.\n- id: ratings-fear-spai\n  statement: Trait social anxiety raises fear ratings in both experiments; more anxious\n    participants report more fear of all agents.\n  source: Results, Subjective ratings, paragraph 1; Figure 2B and 2E; Table S1\n  quote: Trait social anxiety had a significant impact on fear ratings (Experiment 1: F (1, 46) =\n    7.16, p = .010\n  statistics:\n  - about: Experiment 1, SPAI main effect\n    test: LMM, F-test (type III, Satterthwaite)\n    statistic: F(1, 46) = 7.16\n    p: 0.01\n    n: 48 participants\n  - about: Experiment 2, SPAI main effect\n    test: LMM, F-test (type III, Satterthwaite)\n    statistic: F(1, 46) = 7.72\n    p: 0.008\n    n: 48 participants\n  expected:\n  - quantity: Experiment 1 SPAI F\n    value: 7.16\n    tolerance: 0.72\n  - quantity: Experiment 2 SPAI F\n    value: 7.72\n    tolerance: 0.77\n  criterion: The SPAI main effect of the fear model of ratings-fear, with a positive slope, judged\n    as the header says in each experiment; partially reproduced when it holds in one only. The\n    Pearson correlations of Figure 2B and 2E per condition are reported as well; their values are\n    shown only in the figure.\n- id: ratings-fear-interaction-exp2\n  statement: In Experiment 2 social anxiety and condition interact on fear ratings; anxious\n    participants report more fear particularly of the unfriendly agent.\n  source: Results, Subjective ratings, paragraph 1; Figure 2E; Table S1\n  quote: In Experiment 2, we additionally observed a significant interaction of trait social\n    anxiety and condition on fear ratings, F (1, 46) = 6.17, p = .017\n  statistics:\n  - test: LMM, F-test (type III, Satterthwaite)\n    statistic: F(1, 46) = 6.17\n    p: 0.017\n    n: 48 participants\n  expected:\n    quantity: Experiment 2 Condition x SPAI F on fear\n    value: 6.17\n    tolerance: 0.62\n  criterion: The Condition x SPAI term of the Experiment 2 fear model of ratings-fear, with a\n    steeper positive SPAI slope for the unfriendly agent than for the friendly one, judged as the\n    header says.\n- id: ratings-other-effects-ns\n  statement: Apart from the effects above, no other main or interaction effect on likeability,\n    fear, anger, attractiveness or previous behavior ratings is significant (among them the\n    Experiment 1 fear interaction and every SPAI effect on likeability and anger).\n  source: Results, Subjective ratings, paragraph 1; Table S1\n  quote: All other main and interaction effects were not statistically significant (see Table S1 )\n  criterion: A claim of absence, judged on the models of ratings-likeability, ratings-fear,\n    ratings-anger and ratings-attractiveness-behavior at p < .05. Reproduced when none of the SPAI\n    and Condition x SPAI terms other than the three of ratings-fear-spai and\n    ratings-fear-interaction-exp2 has p < .05; not reproduced when any does. Each term's F and p\n    are reported against Table S1.\n- id: acq-hr-exp1\n  statement: In the acquisition phase of Experiment 1, heart rate shows a biphasic response to the\n    unfriendly agent's reaction, an acceleration followed by a deceleration, with two significant\n    clusters for the main effect of condition.\n  source: Results, Acquisition phase, Physiology, paragraph 1; Figure 3A\n  quote: participants exhibited a significant biphasic heart rate pattern consisting of an initial\n    acceleration and a subsequent deceleration when confronted with the unfriendly reaction of the\n    negatively conditioned agent (see Fig. 3 A). Accordingly, a nonparametric cluster-based\n    permutation test indicated a significant main effect of condition ( p < .05) for these two\n    clusters\n  statistics:\n  - test: cluster-based permutation test on time-point ANCOVAs, 1000 permutations\n    p: 0.05\n    p_relation: \"<\"\n    n: 42 participants (Figure 3 legend)\n  criterion: From the Methods (Statistical analyses, paragraph 3) and plot_physio.py\n    (plot_physio_acq, called with test \"F\" and 1000 permutations in physio.ipynb). Heart rate\n    during the friendly and unfriendly interactions, at 10 Hz, from 0 to 5 s of each interaction\n    (code; the Methods do not give the window), baseline corrected as the Methods say. At every\n    time point an ANCOVA of heart rate on condition, SPAI and their interaction; time points with\n    p < .05 form clusters; a cluster's size is its length in samples; the null distribution is the\n    longest cluster in each of 1000 permutations that shuffle condition within participant (and\n    SPAI across participants); a cluster is significant when its length exceeds the 95th\n    percentile. Open detail that could change the outcome, the per-time-point model. The Methods\n    say repeated-measures ANCOVA; the code fits statsmodels OLS with the formula term \"(1|VP)\",\n    which patsy reads as a numeric term, not a random effect, with type II sums of squares.\n    Readings (a) the code as written; (b) a repeated-measures model, a per-time-point LMM with a\n    random intercept per participant (the code's perform_lmm, its \"lmm\" option). Participants\n    excluded as in the Methods (less than 75% usable ECG), giving 42. Reproduced when, under a\n    reading, the condition effect has at least two significant clusters and the unfriendly mean\n    rises above the friendly mean and later falls below it; partially reproduced with one\n    significant cluster in that pattern.\n- id: acq-hr-exp2\n  statement: The heart rate effect of condition in the acquisition phase is replicated in\n    Experiment 2.\n  source: Results, Acquisition phase, Physiology, paragraph 1; Figure 3D\n  quote: These effects could be fully replicated in Experiment 2 While we observed a main effect of\n    condition on heart rate (see Fig. 3 D)\n  statistics:\n  - test: cluster-based permutation test on time-point ANCOVAs, 1000 permutations\n    p: 0.05\n    p_relation: \"<\"\n    n: 42 participants (Figure 3 legend)\n  criterion: As acq-hr-exp1, on Experiment 2. The Discussion (paragraph 6) says both experiments\n    show an acceleration then a deceleration. Reproduced when, under a reading, the condition\n    effect has at least one significant cluster with the pattern of acq-hr-exp1; the number of\n    clusters and their times are reported.\n- id: acq-pupil\n  statement: In both experiments the pupil dilates more after the unfriendly than after the\n    friendly reaction, with a significant condition cluster spanning almost the whole interaction.\n  source: Results, Acquisition phase, Physiology, paragraph 1; Figure 3C and 3F\n  quote: participants showed an increased pupil diameter following the unfriendly compared to the\n    friendly reaction as indicated by a significant main effect of condition for a cluster spanning\n    almost the whole interaction time (see Fig. 3 C)\n  statistics:\n  - test: cluster-based permutation test on time-point ANCOVAs, 1000 permutations\n    p: 0.05\n    p_relation: \"<\"\n    n: 48 participants in each experiment (Figure 3 legend)\n  criterion: The method of acq-hr-exp1 on pupil diameter, with its two readings, all 48\n    participants of each experiment. Reproduced when, in each experiment under a reading, a\n    significant condition cluster covers most of the 0 to 5 s window (more than half) with the\n    unfriendly mean above the friendly; partially reproduced when it holds in one experiment or\n    the cluster covers less than half.\n- id: acq-scr-none\n  statement: Skin conductance does not differ between the friendly and unfriendly interactions in\n    either experiment.\n  source: Results, Acquisition phase, Physiology, paragraph 1; Figure 3B and 3E\n  quote: While there were no significant differences in skin conductance (see Fig. 3 B)\n  criterion: A claim of absence, judged on the method of acq-hr-exp1 applied to skin conductance,\n    at the cluster level p < .05. The code (plot_physio_acq) drops a participant's interaction\n    when it holds no skin conductance response (minimum amplitude 0.02 microsiemens, rise time 0.1\n    to 10 s, as the Methods say), which gives the Figure 3 legend's N of 37 and 41. Reproduced\n    when neither experiment shows a significant condition cluster; the clusters found and their\n    lengths are reported either way. Readings (a) and (b) of acq-hr-exp1 are both run; absence is\n    judged on reading (a), the code, which produced the paper's result.\n- id: acq-physio-no-spai\n  statement: In neither experiment does social anxiety, or its interaction with condition, show a\n    significant cluster in heart rate or pupil responses during the acquisition phase.\n  source: Results, Acquisition phase, Physiology, paragraph 1\n  quote: We did not observe significant clusters for either the main effect of social anxiety or\n    the interaction of condition and social anxiety in heart rate responses ... we again failed to\n    reveal main or interaction effects concerning social anxiety\n  criterion: A claim of absence, judged on the SPAI and condition x SPAI clusters of the tests of\n    acq-hr-exp1, acq-hr-exp2 and acq-pupil, reading (a), at p < .05. Reproduced when none is\n    significant; not reproduced when any is.\n- id: physio-data-quality\n  statement: Less than 75% usable ECG excluded six participants in each experiment and less than\n    75% usable EDA seven in each; no participant was excluded for pupil data; the usable data of\n    those kept are 98.84% and 99.81% (ECG), 98.08% and 98.74% (EDA), 89.81% and 88.23% (pupil).\n  source: Methods, Physiology, paragraphs 1 to 3; Figure 3 legend\n  quote: In Experiment 1, six participants had to be excluded because they had less than 75% usable\n    data, while the remaining participants had on average 98.84% ( SD = 3.64%) usable data\n  expected:\n  - quantity: Experiment 1 ECG usable data, mean\n    value: 98.84\n    tolerance: 0.36\n    unit: \"%\"\n  - quantity: Experiment 2 ECG usable data, mean\n    value: 99.81\n    tolerance: 0.09\n    unit: \"%\"\n  - quantity: Experiment 1 EDA usable data, mean\n    value: 98.08\n    tolerance: 0.34\n    unit: \"%\"\n  - quantity: Experiment 2 EDA usable data, mean\n    value: 98.74\n    tolerance: 0.38\n    unit: \"%\"\n  - quantity: Experiment 1 pupil usable data, mean\n    value: 89.81\n    tolerance: 0.3\n    unit: \"%\"\n  - quantity: Experiment 2 pupil usable data, mean\n    value: 88.23\n    tolerance: 0.31\n    unit: \"%\"\n  criterion: The usable proportion per participant as plot_physio.py (check_physio) computes it,\n    the mean over the habituation, test and practice-baseline phases of usable duration over phase\n    duration (30, 180 and 180 s) for ECG and EDA and the mean usable proportion over phases for\n    pupil. Tolerance 10% of each reported SD, as a spread of the reported mean. Reproduced when the\n    excluded counts are 6, 6, 7, 7, 0, 0 and every mean is within tolerance; partially reproduced\n    when the counts match but a mean is not.\n- id: acq-dwell-roi\n  statement: During the acquisition interactions participants look predominantly at the agents'\n    faces or heads, more than at their bodies, in both experiments.\n  source: Results, Acquisition phase, Gaze, paragraph 1; Table S2\n  quote: analyses revealed a main effect of the region of interest in both experiments (Experiment\n    1 F (1, 184) = 254.71, p < .001\n  statistics:\n  - about: Experiment 1, ROI main effect\n    test: LMM, F-test (type III, Satterthwaite)\n    statistic: F(1, 184) = 254.71\n    p: 0.001\n    p_relation: \"<\"\n  - about: Experiment 2, ROI main effect\n    test: LMM, F-test (type III, Satterthwaite)\n    statistic: F(1, 184) = 286.84\n    p: 0.001\n    p_relation: \"<\"\n  expected:\n  - quantity: Experiment 1 ROI F\n    value: 254.71\n    tolerance: 25.47\n  - quantity: Experiment 2 ROI F\n    value: 286.84\n    tolerance: 28.68\n  criterion: Per experiment, the LMM gaze ~ Condition + SPAI + ROI and all their interactions + (1 |\n    VP) on proportional dwell time per participant, condition (friendly, unfriendly) and ROI\n    (head, body), acquisition phase (plot_gaze.py, plot_gaze_phase with only_head False). Dwell\n    time is the share of 50 Hz gaze samples whose hit object is the agent's head or body, between\n    the end of the interaction instructions and the end of the last interaction\n    (preproc_gaze.py). Judged as the header says, head higher, in each experiment.\n- id: acq-dwell-condition\n  statement: In the acquisition phase of both experiments participants look longer at the\n    unfriendly agent, particularly his face, than at the friendly agent.\n  source: Results, Acquisition phase, Gaze, paragraph 1; Figure 4A and 4D; Table S2\n  quote: Additionally, there was a main effect of the condition (Experiment 1 F (1, 184) = 9.02, p =\n    .003 ... Participants looked longer towards the unfriendly agent, particularly his face, than\n    towards the friendly agent\n  statistics:\n  - about: Experiment 1, condition main effect\n    test: LMM, F-test (type III, Satterthwaite)\n    statistic: F(1, 184) = 9.02\n    p: 0.003\n  - about: Experiment 2, condition main effect\n    test: LMM, F-test (type III, Satterthwaite)\n    statistic: F(1, 184) = 12.66\n    p: 0.001\n    p_relation: \"<\"\n  expected:\n  - quantity: Experiment 1 condition F\n    value: 9.02\n    tolerance: 0.9\n  - quantity: Experiment 2 condition F\n    value: 12.66\n    tolerance: 1.27\n  criterion: The condition term of the model of acq-dwell-roi, unfriendly higher, judged as the\n    header says in each experiment. \"Particularly his face\" is checked by the head-only means; the\n    condition x ROI term is not significant in Table S2, so it is not required.\n- id: acq-dwell-spai-exp2\n  statement: In Experiment 2 higher social anxiety goes with less dwell time on the agents' faces\n    in the acquisition phase, while in Experiment 1 dwell time is unaffected by social anxiety.\n  source: Results, Acquisition phase, Gaze, paragraph 1; Figure 4B and 4E; Table S2\n  quote: While in Experiment 1, dwell time was unaffected by social anxiety (see Fig. 4 B), in\n    Experiment 2, higher social anxiety was associated with less proportional dwell time on the\n    virtual agents’ faces/heads (see Fig. 4 E)\n  statistics:\n  - about: Experiment 2, SPAI main effect\n    test: LMM, F-test (type III, Satterthwaite)\n    statistic: F(1, 184) = 4.81\n    p: 0.029\n  - about: Experiment 1, SPAI main effect\n    test: LMM, F-test (type III, Satterthwaite)\n    statistic: F(1, 184) = 0.00\n    p: 0.958\n  expected:\n    quantity: Experiment 2 SPAI F\n    value: 4.81\n    tolerance: 0.48\n  criterion: The SPAI term of the model of acq-dwell-roi. Reproduced when in Experiment 2 it has\n    p < .05 with a negative slope and F within tolerance, and in Experiment 1 it has p >= .05\n    (absence, judged on that term). Partially reproduced when one of the two holds.\n- id: acq-shifts-condition\n  statement: During the acquisition phase participants shift their attention more often towards the\n    unfriendly than the friendly agent, in both experiments.\n  source: Results, Acquisition phase, Gaze, paragraph 2; Figure 4C and 4F; Table S3\n  quote: The difference between conditions was significant for both experiments (Experiment 1 F\n    (1, 138) = 15.21, p < .001\n  statistics:\n  - about: Experiment 1, condition main effect\n    test: LMM, F-test (type III, Satterthwaite)\n    statistic: F(1, 138) = 15.21\n    p: 0.001\n    p_relation: \"<\"\n  - about: Experiment 2, condition main effect\n    test: LMM, F-test (type III, Satterthwaite)\n    statistic: F(1, 138) = 24.29\n    p: 0.001\n    p_relation: \"<\"\n  expected:\n  - quantity: Experiment 1 condition F\n    value: 15.21\n    tolerance: 1.52\n  - quantity: Experiment 2 condition F\n    value: 24.29\n    tolerance: 2.43\n  criterion: The model of acq-dwell-roi with the number of shifts as the outcome (dv \"Switches\").\n    A shift towards the head is a 50 Hz sample on the agent's head whose previous sample is not;\n    a shift towards the body, as the code counts it, is a sample on head or body whose previous\n    sample is on neither (preproc_gaze.py). Unfriendly higher, judged as the header says in each\n    experiment.\n- id: acq-shifts-roi-exp1\n  statement: In the acquisition phase of Experiment 1 participants show more attention shifts\n    towards the agents' faces than towards their bodies.\n  source: Results, Acquisition phase, Gaze, paragraph 2; Table S3\n  quote: Additionally, we also observed a significant main effect of the region of interest in\n    Experiment 1, F (1, 138) = 19.96, p < .001\n  statistics:\n  - test: LMM, F-test (type III, Satterthwaite)\n    statistic: F(1, 138) = 19.96\n    p: 0.001\n    p_relation: \"<\"\n  expected:\n    quantity: Experiment 1 ROI F on shifts\n    value: 19.96\n    tolerance: 2.0\n  criterion: The ROI term of the model of acq-shifts-condition in Experiment 1, head higher,\n    judged as the header says.\n- id: test-dwell-exp1\n  statement: In the test phase of Experiment 1 participants look longer at the friendly than at the\n    unfriendly agent.\n  source: Results, Test phase, Gaze, paragraph 1; Figure 5A; Table S4\n  quote: participants looked significantly longer at the friendly than the unfriendly agent in the\n    test phase of the first experiment, F (1, 138) = 5.86, p = .017\n  statistics:\n  - test: LMM, F-test (type III, Satterthwaite)\n    statistic: F(1, 138) = 5.86\n    p: 0.017\n    n: 48 participants\n  expected:\n    quantity: Experiment 1 test-phase condition F on dwell time\n    value: 5.86\n    tolerance: 0.59\n  criterion: The model of acq-dwell-roi on test-phase dwell time, from the start of the test phase\n    to the start of the second room rating (preproc_gaze.py), friendly higher, judged as the\n    header says.\n- id: test-shifts-exp1\n  statement: In the test phase of Experiment 1 participants shift their attention more often\n    towards the friendly than the unfriendly agent, a tendency stronger in socially anxious\n    participants (an interaction short of significance).\n  source: Results, Test phase, Gaze, paragraph 1; Figure 5B and 5C; Table S5\n  quote: Likewise, they also shifted their attention more often towards the friendly than the\n    unfriendly virtual agent (see Fig. 5 C). The latter tendency was especially prevalent in\n    socially anxious participants, as indicated by an almost significant interaction of trait\n    social anxiety and condition, F (1, 138) = 3.88, p = .051\n  statistics:\n  - about: condition main effect\n    test: LMM, F-test (type III, Satterthwaite)\n    statistic: F(1, 138) = 8.95\n    p: 0.003\n  - about: Condition x SPAI\n    test: LMM, F-test (type III, Satterthwaite)\n    statistic: F(1, 138) = 3.88\n    p: 0.051\n  expected:\n  - quantity: Experiment 1 test-phase condition F on shifts\n    value: 8.95\n    tolerance: 0.9\n  - quantity: Experiment 1 test-phase Condition x SPAI F on shifts\n    value: 3.88\n    tolerance: 0.39\n  criterion: The model of acq-shifts-condition on the test phase of Experiment 1. Reproduced when\n    the condition term has p < .05 with friendly higher and its F is within tolerance, and the\n    Condition x SPAI term has F within tolerance with the friendly-minus-unfriendly difference\n    growing with SPAI. Partially reproduced when the condition effect holds and the interaction\n    does not match.\n- id: test-shifts-roi\n  statement: In the test phase of both experiments participants show more attention shifts towards\n    the agents' bodies than towards their faces, the reverse of the acquisition phase.\n  source: Results, Test phase, Gaze, paragraphs 1 and 2; Figure 5C and 5F; Table S5\n  quote: we again observed a significant main effect of the region of interest for our measure of\n    hyperscanning, F (1, 138) = 30.55, p < .001 ... participants now showed more shifts in visual\n    attention towards the virtual agents’ bodies than towards their faces/heads\n  statistics:\n  - about: Experiment 1, ROI main effect\n    test: LMM, F-test (type III, Satterthwaite)\n    statistic: F(1, 138) = 30.55\n    p: 0.001\n    p_relation: \"<\"\n  - about: Experiment 2, ROI main effect\n    test: LMM, F-test (type III, Satterthwaite)\n    statistic: F(1, 138) = 53.08\n    p: 0.001\n    p_relation: \"<\"\n  expected:\n  - quantity: Experiment 1 ROI F on test-phase shifts\n    value: 30.55\n    tolerance: 3.06\n  - quantity: Experiment 2 ROI F on test-phase shifts\n    value: 53.08\n    tolerance: 5.31\n  criterion: The ROI term of the test-phase shifts model of test-shifts-exp1, body higher, judged\n    as the header says in each experiment. With the code's count, every head entry from off the\n    agent is also a body entry, which favours the body; this is the paper's measure.\n- id: test-gaze-exp2-ns\n  statement: In the test phase of Experiment 2 the condition effect on dwell time is not\n    replicated, and only the ROI effect on attention shifts is significant.\n  source: Results, Test phase, Gaze, paragraph 2; Figure 5D; Tables S4 and S5\n  quote: In the second experiment, we could not replicate the main effect of condition on dwell\n    times, F (1, 138) = 1.28, p = .259\n  statistics:\n  - test: LMM, F-test (type III, Satterthwaite)\n    statistic: F(1, 138) = 1.28\n    p: 0.259\n  criterion: A claim of absence, judged on the test-phase dwell-time and shifts models of Experiment\n    2 at p < .05. Reproduced when no term other than the ROI term of the shifts model has p < .05;\n    not reproduced when any does. The condition F for dwell time (1.28) and every term are\n    reported.\n- id: dist-exp1-phase\n  statement: In Experiment 1 participants keep greater minimal distances from the agents' positions\n    in the test phase than from the same positions in the habituation phase.\n  source: Results, Test phase, Behavior, paragraph 1; Figure 6A and 6B; Table S6\n  quote: In Experiment 1, we observed a significant main effect of phase on the minimal interpersonal\n    distance, F (1, 138) = 30.75, p < .001\n  statistics:\n  - test: LMM, F-test (type III, Satterthwaite)\n    statistic: F(1, 138) = 30.75\n    p: 0.001\n    p_relation: \"<\"\n    n: 48 participants\n  expected:\n    quantity: Experiment 1 phase F on minimal distance\n    value: 30.75\n    tolerance: 3.08\n  criterion: The LMM distance ~ phase x Condition x SPAI (all terms) + (1 | VP), with the minimum\n    over the phase of the Euclidean distance (positions at 5 Hz) between the participant and each\n    agent's sitting position, per participant, phase (habituation, test) and condition\n    (plot_behavior.py, plot_interpersonal_distance_diff with dist \"min\"). Test higher, judged as\n    the header says.\n- id: dist-exp1-three-way\n  statement: In Experiment 1 phase, condition and social anxiety interact on minimal distance; in\n    the test phase participants with high social anxiety keep larger minimal distances from the\n    unfriendly than from the friendly agent.\n  source: Results, Test phase, Behavior, paragraph 1; Figure 6C and 6D; Table S6\n  quote: Importantly, we also observed a significant interaction effect involving phase, condition,\n    and trait social anxiety, F (1, 138) = 5.09, p = .026\n  statistics:\n  - test: LMM, F-test (type III, Satterthwaite)\n    statistic: F(1, 138) = 5.09\n    p: 0.026\n    n: 48 participants\n  expected:\n    quantity: Experiment 1 phase x condition x SPAI F\n    value: 5.09\n    tolerance: 0.51\n  criterion: The three-way term of the model of dist-exp1-phase, judged as the header says, with\n    the direction that the test-minus-habituation change for the unfriendly agent exceeds that for\n    the friendly agent more as SPAI rises (Figure 6C).\n- id: dist-exp1-phase-condition-ns\n  statement: In Experiment 1 the phase by condition interaction on minimal distance, the test the\n    Methods name for an effect of conditioning on behavior, is not significant.\n  source: Table S6; Methods, Statistical analyses, paragraph 5\n  inferred: The Results do not state this; the value is in Table S6 (Phase x Condition, F(1, 138) =\n    2.58, p = .111), and the Methods say this interaction would indicate an effect of the\n    conditioning.\n  statistics:\n  - test: LMM, F-test (type III, Satterthwaite)\n    statistic: F(1, 138) = 2.58\n    p: 0.111\n  criterion: A claim of absence, judged on the phase x condition term of the model of\n    dist-exp1-phase at p < .05. Reproduced when p >= .05; F and the direction are reported.\n- id: dist-exp2-condition\n  statement: In the test phase of Experiment 2 participants keep a greater minimal distance from the\n    unfriendly than from the friendly agent.\n  source: Results, Test phase, Behavior, paragraph 1; Figure 6E; Table S6\n  quote: we observed an effect of the agents’ previous behavior on the minimal distance that\n    participants maintained during the test phase of Experiment 2, F (1, 46) = 4.44, p = .041\n  statistics:\n  - test: LMM, F-test (type III, Satterthwaite)\n    statistic: F(1, 46) = 4.44\n    p: 0.041\n    n: 48 participants\n  expected:\n    quantity: Experiment 2 condition F on minimal distance\n    value: 4.44\n    tolerance: 0.44\n  criterion: The LMM distance ~ Condition + SPAI + Condition x SPAI + (1 | VP) on the minimum over\n    the test phase of the distance between participant and each moving agent (plot_behavior.py,\n    plot_interpersonal_distance, wave 2, only_visible False). Open detail that could change the\n    outcome, which samples enter. The Methods say every time point of the test phase; the code\n    keeps test-phase samples flagged with a visibility event and drops samples where both agents\n    are flagged at once. Readings (a) the code's selection; (b) every test-phase sample. Unfriendly\n    higher, judged as the header says under each reading.\n- id: dist-exp2-visible\n  statement: In Experiment 2 the effect is slightly stronger when only phases with the agents in\n    the participants' field of view are counted.\n  source: Results, Test phase, Behavior, paragraph 1; Figure 6F; Table S6\n  quote: This effect was slightly stronger when only taking into account phases where the virtual\n    agents were in the participants’ field of view, F (1, 46) = 5.66, p = .022\n  statistics:\n  - test: LMM, F-test (type III, Satterthwaite)\n    statistic: F(1, 46) = 5.66\n    p: 0.022\n    n: 48 participants\n  expected:\n    quantity: Experiment 2 condition F on minimal distance, agents visible\n    value: 5.66\n    tolerance: 0.57\n  criterion: The model of dist-exp2-condition on samples while the agent is in the field of view,\n    which the code selects by also dropping the events marked \"Actor\" (only_visible True). The\n    paper does not define visibility further; the dataset's own visibility marking is used.\n    Unfriendly higher, judged as the header says.\n- id: dist-exp2-spai-ns\n  statement: In Experiment 2 participants with higher social anxiety seem to keep a smaller minimal\n    distance from both agents, but the main effect of social anxiety is not significant, nor is any\n    other effect.\n  source: Results, Test phase, Behavior, paragraph 1; Figure 6G; Table S6\n  quote: the main effect of social anxiety failed to reach statistical significance, F (1, 46) =\n    3.16, p = .082, η p 2 = .06, as did all other main or interaction effects\n  statistics:\n  - test: LMM, F-test (type III, Satterthwaite)\n    statistic: F(1, 46) = 3.16\n    p: 0.082\n  criterion: A claim of absence, judged on the SPAI and Condition x SPAI terms at p < .05. The\n    printed F(1, 46) = 3.16 is the visible-only model of Table S6 (footnote a); the model with all\n    samples gives F = 2.42, p = .127. Both models (of dist-exp2-condition and dist-exp2-visible)\n    are tested. Reproduced when neither term has p < .05 in either model; the SPAI slope sign is\n    reported.\n- id: room-time-ns\n  statement: In neither experiment does the conditioning, or social anxiety, affect the time\n    participants spend in the same room as each agent.\n  source: Results, Test phase, Behavior, paragraph 2; Figure S9A to S9D; Table S7\n  quote: In both experiments, we failed to observe effects of the social conditioning procedure on\n    the time participants spent in the same room with the different virtual agents\n  criterion: A claim of absence, judged on the Table S7 models at p < .05. Experiment 1, the LMM\n    duration ~ phase x Condition x SPAI + (1 | VP) on the time spent in each agent's room in the\n    habituation and test phases (plot_behavior.py, plot_time_rooms_agents_static_diff), without\n    the three participants the Methods exclude for missing event readouts (the code's list, 11,\n    55 and 63); Experiment 2, duration ~ Condition x SPAI + (1 | VP) on test-phase time in the\n    same room (plot_time_rooms_agents_dynamic). Reproduced when no term has p < .05; not\n    reproduced when any does.\n- id: fov-time-exp2\n  statement: In Experiment 2 the friendly agent tends to stay in the participants' field of view\n    longer than the unfriendly agent, but the difference is not significant.\n  source: Results, Test phase, Behavior, paragraph 2; Figure S9E; Table S7\n  quote: Although there was a tendency for the friendly agent to be present in participants’ field\n    of view for a longer duration than the unfriendly agent (see Fig. S10 E), this difference\n    failed to reach significance, F (1, 91) = 3.17, p = .078\n  statistics:\n  - test: LMM, F-test (type III, Satterthwaite)\n    statistic: F(1, 91) = 3.17\n    p: 0.078\n  expected:\n    quantity: Experiment 2 condition F on time in field of view\n    value: 3.17\n    tolerance: 0.32\n  criterion: The LMM duration ~ Condition x SPAI + (1 | VP) on the total test-phase time each agent\n    is in the field of view (plot_behavior.py, plot_time_test_look_agents_dynamic). The text cites\n    Fig. S10 E, but the panel is Figure S9E. Reproduced when the condition term has p >= .05, F\n    within tolerance and friendly higher; no SPAI term has p < .05 (Results, same paragraph).\n- id: clicks-exp1\n  statement: In the test phase of Experiment 1 participants try to interact with the friendly agent\n    more often than with the unfriendly agent, with no effect of social anxiety.\n  source: Results, Test phase, Behavior, paragraph 3; Figure S10; Table S8\n  quote: A significant main effect of the condition, F (1, 46) = 11.70, p = .001, η p 2 = .20,\n    indicated that participants tried to interact significantly more often with the friendly\n    agent than the unfriendly agent\n  statistics:\n  - test: LMM, F-test (type III, Satterthwaite)\n    statistic: F(1, 46) = 11.70\n    p: 0.001\n    n: 48 participants\n  expected:\n    quantity: Experiment 1 condition F on clicks\n    value: 11.70\n    tolerance: 1.17\n  criterion: The LMM click_count ~ Condition + SPAI + Condition x SPAI + (1 | VP) on the number of\n    test-phase clicks per participant and agent (plot_behavior.py, plot_clicks). Reproduced when\n    the condition term holds as the header says, friendly higher, and neither SPAI term has p <\n    .05. Open detail, participants with no click on an agent; the code counts click events and so\n    leaves such participant and agent pairs out. Readings (a) the code; (b) those pairs entered as\n    0.\n- id: supp-hr-phase\n  statement: In Experiment 1 heart rate is higher in the habituation than in the test phase, with\n    no difference between conditions in the test phase; in Experiment 2 the phase effect is not\n    significant.\n  source: Supplement, Supplementary Results, Physiology, paragraph 1; Table S9; Figure S12\n  quote: Participants showed significantly higher heart rates during the habituation phase compared\n    to the test phase, F(1, 112.13) = 14.32, p < .001\n  statistics:\n  - about: Experiment 1, phase main effect\n    test: LMM, F-test\n    statistic: F(1, 112.13) = 14.32\n    p: 0.001\n    p_relation: \"<\"\n  - about: Experiment 1, test phase, friendly against unfriendly\n    test: post-hoc t-test\n    statistic: t(111.68) = 0.99\n    p: 0.324\n  - about: Experiment 2, phase main effect\n    test: LMM, F-test\n    statistic: F(1, 41) = 3.32\n    p: 0.076\n  expected:\n    quantity: Experiment 1 phase F on heart rate\n    value: 14.32\n    tolerance: 1.43\n  criterion: Experiment 1, the LMM heart rate ~ phase x Condition x SPAI + (1 | VP) on mean heart\n    rate while in each agent's room in the habituation and test phases, and the post-hoc contrast\n    of condition within the test phase (plot_physio.py, plot_physio_diff, Holm-adjusted\n    post_hoc); Experiment 2, heart rate ~ phase + (1 | VP) on habituation against test\n    (plot_physio_diff, wave 2). Reproduced when the Experiment 1 phase term holds as the header\n    says (habituation higher), the test-phase contrast has p >= .05, and the Experiment 2 phase\n    term has p >= .05.\n- id: supp-scl-phase\n  statement: Skin conductance level is higher in the test than in the habituation phase in both\n    experiments; in Experiment 1 phase interacts with social anxiety, and in Experiment 2 condition\n    affects test-phase skin conductance only through a difference between the friendly agent's room\n    and being alone.\n  source: Supplement, Supplementary Results, Physiology, paragraphs 2 and 3; Table S10; Figure S12\n  quote: Regarding skin conductance, there was also a significant main effect of phase in the first\n    experiment, F(1, 110.0) = 30.12, p < .001\n  statistics:\n  - about: Experiment 1, phase main effect\n    test: LMM, F-test\n    statistic: F(1, 110.0) = 30.12\n    p: 0.001\n    p_relation: \"<\"\n  - about: Experiment 1, phase x SPAI\n    test: LMM, F-test\n    statistic: F(1, 109.92) = 4.19\n    p: 0.043\n  - about: Experiment 2, phase main effect\n    test: LMM, F-test\n    statistic: F(1, 40) = 21.86\n    p: 0.001\n    p_relation: \"<\"\n  - about: Experiment 2, test-phase condition main effect\n    test: LMM, F-test\n    statistic: F(2, 76.09) = 3.49\n    p: 0.035\n  - about: Experiment 2, friendly agent's room against alone\n    test: post-hoc t-test\n    statistic: t(76.08) = -2.59\n    p: 0.034\n  - about: Experiment 2, friendly against unfriendly agent's room\n    test: post-hoc t-test\n    statistic: t(76.12) = 1.75\n    p: 0.168\n  expected:\n  - quantity: Experiment 1 phase F on skin conductance level\n    value: 30.12\n    tolerance: 3.01\n  - quantity: Experiment 1 phase x SPAI F\n    value: 4.19\n    tolerance: 0.42\n  - quantity: Experiment 2 phase F on skin conductance level\n    value: 21.86\n    tolerance: 2.19\n  - quantity: Experiment 2 test-phase condition F\n    value: 3.49\n    tolerance: 0.35\n  criterion: The models of supp-hr-phase on skin conductance level; for Experiment 2 also the\n    test-phase LMM skin conductance ~ Condition (alone, friendly, unfriendly) x SPAI + (1 | VP)\n    with Holm-adjusted post-hoc contrasts (plot_physio_diff, wave 2). Reproduced when both phase\n    effects hold (test higher), the Experiment 1 phase x SPAI term holds, and in Experiment 2 the\n    condition term holds with friendly against alone significant and friendly against unfriendly\n    not; partially reproduced when the two phase effects hold and the rest does not.\n- id: supp-pupil-phase\n  statement: Pupils are wider in the test than in the habituation phase of Experiment 2; no other\n    effect on average pupil diameter is significant.\n  source: Supplement, Supplementary Results, Physiology, paragraph 4; Table S11; Figure S12\n  quote: For pupil diameter, we only found a significant main effect of phase in the second\n    experiment, F(1, 45) = 25.89, p < .001\n  statistics:\n  - test: LMM, F-test\n    statistic: F(1, 45) = 25.89\n    p: 0.001\n    p_relation: \"<\"\n  expected:\n    quantity: Experiment 2 phase F on pupil diameter\n    value: 25.89\n    tolerance: 2.59\n  criterion: The models of supp-hr-phase and supp-scl-phase on pupil diameter. Reproduced when the\n    Experiment 2 phase term holds as the header says (test wider) and no other term of the\n    Experiment 1 and Experiment 2 pupil models has p < .05.\n"
}
```

```
File created successfully at: claims/gado-2025.yaml (file state is current in your context — no need to Read it back)
```

**Agent**

Some quotes have ": " that I dropped from the original, so they won't match and one breaks YAML. Fixing with "..." cuts.

**Agent calls Bash**

```bash
python3 - <<'EOF'
p='claims/gado-2025.yaml'
s=open(p).read()
reps=[
("""the unfriendly virtual agents regarding likeability, fear, and anger (likeability in Experiment
    1: F (1, 46) = 209.54, p < .001""","""the unfriendly virtual agents regarding likeability, fear, and anger (likeability in Experiment
    1 ... F (1, 46) = 209.54, p < .001"""),
("quote: fear in Experiment 1 F (1, 46) = 48.04, p < .001","quote: fear in Experiment 1 ... F (1, 46) = 48.04, p < .001"),
("quote: anger in Experiment 1 F (1, 46) = 98.14, p < .001","quote: anger in Experiment 1 ... F (1, 46) = 98.14, p < .001"),
("""    1 F (1, 184) = 254.71, p < .001""","""    1 ... F (1, 184) = 254.71, p < .001"""),
("""(Experiment 1 F (1, 184) = 9.02, p =""","""(Experiment 1 ... F (1, 184) = 9.02, p ="""),
("""(Experiment 1 F
    (1, 138) = 15.21, p < .001""","""(Experiment 1 ...
    F (1, 138) = 15.21, p < .001"""),
("""Experiment 2 While we observed a main effect of
    condition on heart rate""","""Experiment 2 ... While we observed a main effect of
    condition on heart rate"""),
("""(Experiment 1: F (1, 46) =
    7.16, p = .010""","""(Experiment 1 ... F (1, 46) =
    7.16, p = .010"""),
]
for a,b in reps:
    assert a in s, a
    s=s.replace(a,b)
open(p,'w').write(s)
EOF
grep -n ": .*: " claims/gado-2025.yaml | grep -v "^\s*#" | head; python tools/claims_check.py claims/gado-2025.yaml paper/10.3758-s13428-025-02627-0.txt
```

Result: not kept, because it reads the paper's text.

**Agent**

The checker passes. Last pass for banned characters and words.

**Agent calls Bash**

```bash
grep -n "—\|rather" claims/gado-2025.yaml; python3 -c "
import yaml;d=yaml.safe_load(open('claims/gado-2025.yaml'));c=d['claims'];print(len(c),sum('quote' in x for x in c),sum('statistics' in x for x in c),sum('criterion' in x for x in c),sum('expected' in x for x in c))"; git status --short
```

```
36 35 29 36 26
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
?? claims/gado-2025.yaml
?? scripts
```

**Agent**

I wrote `claims/gado-2025.yaml` and it passes the quote checker with 0 problems. It is not committed.

**Text read:** the version of record from Europe PMC (PMC12031922, open access), with Methods, Results and figure legends, plus the full supplement (Supplementary file 1, Tables S1 to S11). Nothing the claims need is missing.

**Code:** the paper says its code is on OSF at mc85y, but that project holds no code. I read the first author's GitHub repository, `sabrinagado/virtualvisit` at commit 67bbbad, instead. The paper does not link it. I used it because its models give the degrees of freedom the paper reports.

**One deviation you should know about:** while looking for the code, I listed the OSF project's file tree (file names only). I opened no data file, no claim rests on the listing, and the file's opening comment says this.

**Counts:** 36 claims. 35 have quotes; one is `inferred` (the Experiment 1 phase by condition null, F = 2.58, p = .111, which appears only in Table S6). 29 claims carry statistics (49 recorded values), 26 have expected values (mostly the reported F statistics, ±10%), and all 36 have criteria. The claims cover the sample, the ratings, acquisition-phase physiology and gaze, test-phase gaze, distance, room time, clicks and the supplement's physiology.

**Details the paper leaves open, and the readings named:**
- **Ratings model:** the Methods name a four-level agent factor. The reported F(1, 46) and the code use friendly against unfriendly only. The two-level model is the one tested; four levels is shown as a variant.
- **Previous-behavior ratings:** these report df 92, not 46, with no explanation. The claim tests the same two-level model, since 92 is what that fit gives when it estimates no between-participant variance.
- **Social anxiety score in the models:** the Methods don't say how it enters. The code z-scores it, and the claims follow the code.
- **Cluster tests (heart rate, skin conductance, pupil):** the 0 to 5 s window, 10 Hz sampling, cluster length as the statistic and the 95th-percentile null all come from the code. The per-time-point model is open:
  - (a) the code's ordinary least squares fit, whose `(1|VP)` term is read as a number, not a random effect;
  - (b) a mixed model with a random intercept per participant, as "repeated-measures" in the Methods implies.
- **Experiment 2 distance samples:**
  - (a) the code's selection, which keeps only samples flagged with a visibility event and drops those where both agents are flagged;
  - (b) every test-phase sample, as the Methods say.
- **Clicks:** participant and agent pairs with no click are (a) dropped, as the code does, or (b) entered as 0.
- **Paper inconsistencies, recorded without changing the claims:**
  - The Experiment 2 social anxiety F = 3.16 printed in the Results belongs to the visible-only model; the all-samples model gives 2.42. Both are tested.
  - The text cites Fig. S10 E for a panel that is S9 E.
  - The supplement's text cites its tables one number off.
  - Three partial eta squared values in the supplement's text differ from its tables. No claim rests on them.

**Missing from the paper:** no claim lacks a source. Some measures are pinned to the code because the Methods don't define them:
- the gaze windows;
- how attention shifts are counted (the code counts a head entry as a body entry too, which favours the body);
- what counts as an agent being "visible" in Experiment 2.

The skin conductance N of 37 in Figure 3 (not 41) is explained only by the code dropping interactions that have no skin conductance response.

## End of run

34 turns, 5 minutes, $2.55 at API prices, result: success.
