# herman-2020 · claims · run 50820056463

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
wc -l paper/*.txt; head -c 3000 paper/*.txt; sed -n 1,200p tools/claims_check.py | head -80
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.7554-elife.53998.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent**

Main text and legends read through Figure 4; continuing with the rest of the Results and the Methods.

**Agent calls Bash**

```bash
cd paper; awk 'NR>=126 && !seen[$0]++ {print NR": "$0}' 10.7554-elife.53998.txt | awk 'length($0)<6000' | cut -c1-6000 | head -c 70000
```

```
<persisted-output>
Output too large (68.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/16f204c4-153c-4db3-928a-7da9342b79bc/tool-results/bqm3akrgc.txt

Preview (first 2KB):
126: 
127: Figure 4—figure supplement 1. Effects of SC inactivation on cue-side preferences in independent CDh neuron subpopulations (monkey P). ( A ) Cue-side preferences in each task-epoch (columns) for each CDh neuron (rows) recorded before same-side SC inactivation. Green areas indicate significant cue-contra preference, gray areas indicate no significant preference, and purple areas indicate significant cue-ipsi preference. Rows (neurons) are sorted from most cue-contra preference at top to most cue-ipsi preference at bottom. Black arrowhead at left edge indicates the example neuron shown in Figure 2A . ( B ) Presentation as in panel ( A ), but for neurons recorded during same-side SC inactivation. Black arrowhead at left edge indicates the example neuron shown in Figure 2B . ( C ) Presentation as in panel ( A ), but for neurons recorded before opposite-side SC inactivation. Black arrowhead at left edge indicates the example neuron shown in Figure 2E . ( D ) Presentation as in panel ( A ), but for neurons recorded during opposite-side SC inactivation. Black arrowhead at left edge indicates the example neuron shown in Figure 2F . ( E ) Histogram of ROC areas comparing cue-contra to cue-ipsi for all CDh neurons recorded before same-side SC inactivation, collapsed across task-epochs. Green bars indicate significant cue-contra preferences, and purple bars indicate significant cue-ipsi preferences. Colored text indicates percentages of significant cue-side preference epochs. ( F ) Presentation as in ( E ), but for during same-side SC inactivation. ( G ) Presentation as in ( E ) but for before opposite-side SC inactivation. ( H ) Presentation as in ( E ) but for during opposite-side SC inactivation. ( I ) Difference-of-histograms plot sh
[... 2 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/16f204c4-153c-4db3-928a-7da9342b79bc/tool-results/bqm3akrgc.txt"
}
```

```
1	126: 
2	127: Figure 4—figure supplement 1. Effects of SC inactivation on cue-side preferences in independent CDh neuron subpopulations (monkey P). ( A ) Cue-side preferences in each task-epoch (columns) for each CDh neuron (rows) recorded before same-side SC inactivation. Green areas indicate significant cue-contra preference, gray areas indicate no significant preference, and purple areas indicate significant cue-ipsi preference. Rows (neurons) are sorted from most cue-contra preference at top to most cue-ipsi preference at bottom. Black arrowhead at left edge indicates the example neuron shown in Figure 2A . ( B ) Presentation as in panel ( A ), but for neurons recorded during same-side SC inactivation. Black arrowhead at left edge indicates the example neuron shown in Figure 2B . ( C ) Presentation as in panel ( A ), but for neurons recorded before opposite-side SC inactivation. Black arrowhead at left edge indicates the example neuron shown in Figure 2E . ( D ) Presentation as in panel ( A ), but for neurons recorded during opposite-side SC inactivation. Black arrowhead at left edge indicates the example neuron shown in Figure 2F . ( E ) Histogram of ROC areas comparing cue-contra to cue-ipsi for all CDh neurons recorded before same-side SC inactivation, collapsed across task-epochs. Green bars indicate significant cue-contra preferences, and purple bars indicate significant cue-ipsi preferences. Colored text indicates percentages of significant cue-side preference epochs. ( F ) Presentation as in ( E ), but for during same-side SC inactivation. ( G ) Presentation as in ( E ) but for before opposite-side SC inactivation. ( H ) Presentation as in ( E ) but for during opposite-side SC inactivation. ( I ) Difference-of-histograms plot showing the change in ROC area distribution during same-side SC inactivation. Histogram values in ( E ) were subtracted from values in ( F ), ignoring cue-side preferences. ( J ) Presentation as in ( I ) but for opposite-side SC ina
[... 59 more lines not kept]
```

**Agent calls Bash**

```bash
awk 'NR>=248 && !seen[$0]++ && length($0)>0 {print NR": "$0}' paper/10.7554-elife.53998.txt | grep -v -E "^[0-9]+: [A-Z][a-zé]+ [A-Z]+(,| and)" | head -c 60000
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/16f204c4-153c-4db3-928a-7da9342b79bc/tool-results/bi3ptd87j.txt"
}
```

```
1	249: Irrespective of mechanism, our finding that same-side SC inactivation strongly alters CDh neuron cue-side preferences establishes the importance of recurrent interactions between the SC and basal ganglia during covert visual attention tasks. This interaction includes modulation of neuronal excitability in SC by basal ganglia output and shaping of spatial selectivity in caudate neurons by SC. Our proposal for the functional role of this ‘subcortical loop’ differs from previous conceptions ( McHaffie et al., 2005 ; Redgrave, 2010 ; Redgrave and Gurney, 2006 ) in the primary emphasis we place on a visual selection mechanism. An abundance of evidence has accumulated for the SC’s causal participation in visual selection – SC activity helps determine which visual information is used to guide perceptual reports ( Cavanaugh and Wurtz, 2004 ; Herman et al., 2018 ; Lovejoy and Krauzlis, 2010 ; Müller et al., 2005 ; Zénon and Krauzlis, 2012 ). Attention is impaired when SC is inactivated, or when the nodes allowing SC activity to reach caudate are lesioned. Together with the CDh neuronal correlates of SC inactivation we observed, we consider this strong evidence that disruption of the recurrent interactions between SC and basal ganglia are a major reason why SC inactivation causes deficits in covert visual attention.
2	251: ## Task-state representation
3	253: Our classifier results are compatible with striatal circuits representing ‘belief states’ that summarize moment-by-moment environmental conditions. As an example, belief states can support the identification of conditions that predict upcoming sensory events ( Starkweather et al., 2018 ). A number of studies have identified features of striatal neuron activity that would support belief state encoding, namely phasic activation by a variety of sensory and motor events at a range of delays. The activation of unique subsets of striatal neurons at distinct times has been variously interpreted to mean this activity repre
[... 60 more lines not kept]
```

**Agent**

Full text with Methods and figure-supplement legends is present; there is no PDF and the paper links no code. Checking the dataset record and the schema.

**Agent calls Bash**

```bash
cd  cat papers/datasets/herman-2020.yaml 2>/dev/null; grep -rl "xd2547dcx" --include=*.yaml --include=*.json . 2>/dev/null | grep -v transcripts | head; grep -l "archive: dryad" claims/*.yaml | head -3
```

```
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.7554/elife.53998
title: Attention-related modulation of caudate neurons depends on superior colliculus activity
datasets:
- archive: dryad
  id: xd2547dcx
  relation: primary
./targets/dryad.json
./papers/triage.yaml
./papers/datasets/herman-2020.yaml
./papers/match/dryad-xd2547dcx.yaml
./papers/manifest.yaml
claims/dias-2025.yaml
claims/didion-gency-2024.yaml
claims/wang-2024.yaml
```

**Agent calls Bash**

```bash
python3 -c "
import json;d=json.load(open('targets/dryad.json'))
items=d if isinstance(d,list) else d.get('targets',d)
import sys
for t in (items if isinstance(items,list) else items.values()):
    if 'xd2547dcx' in json.dumps(t): print(json.dumps(t,indent=1)[:3000])
"; cat papers/match/dryad-xd2547dcx.yaml | head -40; head -12 claims/dias-2025.yaml
```

```
{
 "id": "xd2547dcx",
 "name": "Attention-related modulation of caudate  neurons depends on superior colliculus activity",
 "url": "https://datadryad.org/dataset/doi:10.5061/dryad.xd2547dcx",
 "doi": "10.5061/dryad.xd2547dcx",
 "published_version": "79965",
 "version_number": 3,
 "published": "2020-08-28",
 "license": "https://spdx.org/licenses/CC0-1.0.html",
 "asset_count": 53,
 "size_gb": 0.0005,
 "data_standards": [
  "mat",
  "text"
 ],
 "files": [
  {
   "path": "figure1_panelsCD.mat",
   "size": 427,
   "file_id": 408038,
[... 119 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 12,40p claims/dias-2025.yaml; python3 -c "
import json;s=json.load(open('schemas/claims.schema.json'));print(json.dumps(s,indent=1)[:5000])"
```

```
# 07d07fc34739ec5762e54e1f5bca48ddbc8). It holds lm_mod.stan (the hierarchical model),
# Script01_MainAnalyses.R (Tables 1 to 3 and S1 to S3) and Script02_SupplementAnalyses.R (Tables
# S4 to S11). Its inputs are morphdata.csv, ed_FHY.csv, ed_AHYspring.csv, ed_AHYfall.csv and
# chitree.rds; the Table S8 code also reads an object envdata3 that no script defines. The
# Dryad description says the deposit holds the morphological data from the Field Museum and the
# environmental data, already scaled within species to mean 0 and s.d. 1.
#
# Data the paper used. 27 366 specimens of five migratory passerines (Junco hyemalis, Melospiza
# georgiana, Melospiza melodia, Seiurus aurocapilla, Zonotrichia albicollis), killed in building
# collisions in Chicago during autumn and spring migration, 1981 to 2016 (Field Museum). Per
# specimen: species, year, season (autumn or spring), age (HY, hatch-year, or AHY, after
# hatch-year; all spring birds are AHY), sex, tarsus length and relaxed wing length. Per species
# and year: temperature and precipitation for the pre-breeding period, breeding season (June),
# wintering season (December), and the minimum temperature of the spring and autumn migration
# periods, over the cropped ranges, 1980 to 2017, plus the same variables over two expanded
# breeding ranges (the code's B1 and B2 columns, Tables S9 to S11). Three classes are modelled
# apart: HY (autumn), spring AHY and autumn AHY.
#
# Main-model method, used by every claim on Tables 1 to 3 (Methods, and as settled by
# Script01_MainAnalyses.R and lm_mod.stan where the text lost the equations):
[... 157 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -c "
import json;s=json.load(open('schemas/claims.schema.json'));print(json.dumps(s,indent=1)[5000:11000])"
```

```
`: the archive and the pinned identifier of the data, e.g. 'PRIDE PXD012345' or 'Zenodo doi:10.5281/zenodo.123'.",
      "type": "string",
      "minLength": 1
     },
     "datasets": {
      "description": "Only when the paper is tested on more than one dataset: the folder names of those this claim rests on.",
      "type": "array",
      "items": {
       "type": "string"
      },
      "minItems": 1
     }
    },
    "allOf": [
     {
      "not": {
       "required": [
        "quote",
        "inferred"
       ]
[... 186 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -c "
from scipy.stats import chi2_contingency
for a,b,n in [(63,23,141),(23,48,141),(15,19,53),(10,10,53)]:
  t=[[a,n-a],[b,n-b]]
  print(a,b,n,[round(chi2_contingency(t,correction=c)[0],4) for c in (False,True)])
"
```

```
Exit code 1
Traceback (most recent call last):
  File "<string>", line 2, in <module>
    from scipy.stats import chi2_contingency
ModuleNotFoundError: No module named 'scipy'
```

**Agent calls Bash**

```bash
python3 -c "
def chi(a,b,n,m,yates):
  t=[[a,n-a],[b,m-b]];N=n+m;r=[n,m];c=[a+b,N-a-b];s=0
  for i in range(2):
    for j in range(2):
      e=r[i]*c[j]/N;d=abs(t[i][j]-e)
      if yates:d=max(0,d-0.5)
      s+=d*d/e
  return round(s,4)
for a,b,n in [(63,23,141),(23,48,141),(15,19,53),(10,10,53)]:
  print(a,b,n,chi(a,b,n,n,False),chi(a,b,n,n,True))
"
```

```
63 23 141 26.7679 25.4463
23 48 141 11.7649 10.8425
15 19 53 0.6928 0.3897
10 10 53 0.0 0.0
```

**Agent calls Write**

```json
{
 "file_path": "claims/herman-2020.yaml",
 "content": "# Claims for Herman, Arcizet & Krauzlis (2020), eLife 9, e53998, on Dryad dataset\n# doi:10.5061/dryad.xd2547dcx.\n# Written by an agent (model \"claude-opus-5-5\", Claude Code, runner \"GitHub Actions\"), 2026-12-21,\n# protocol pilot-20 as stated in docs/protocol.md.\n#\n# Text read: the version of record, from Europe PMC (PMC7544506, open-access JATS flattened to\n# text), with the Results, Discussion, Materials and methods and the legends of every figure and\n# figure supplement (Figure 1 supplements 1 to 3, Figure 3 supplements 1 to 4, Figure 4\n# supplements 1 to 3, Figure 5 supplements 1 and 2, Figure 6 supplements 1 and 2). No PDF was\n# supplied, so no figure image was read. The paper has no supplement beyond its figure\n# supplements, and it links no analysis code (all analyses were done in MATLAB; Methods, Data\n# analysis, paragraph 1). Its Data availability says the Dryad deposit holds \"Data for the main\n# figures\".\n#\n# Data the paper used. Two adult male rhesus macaques (P and R). 13 sessions of attention task\n# plus recording plus muscimol inactivation of the superior colliculus (SC): 9 same-side (left SC,\n# the side of the left caudate head recordings; 5 in P, 4 in R) and 4 opposite-side (right SC; 2\n# in each). Each session has a before phase (6 to 8 blocks of 68 trials, 408 to 544 trials) and a\n# during-inactivation phase (8 to 14 blocks, 544 to 952 trials). Task (Methods, Tasks and\n# stimuli): fixation 250 ms, a cue ring for 200 ms at 10 degrees eccentricity, 500 ms gap, two\n# motion patches (cued and foil, diametrically opposed), one of them changes direction 1000 to\n# 4000 ms after stimulus onset; joystick release to a cued change is a hit, holding for a foil\n# change a correct reject; misses and false alarms are not rewarded. The cue side is constant for\n# a block of 68 trials, then switches. Cue-contra and cue-ipsi are named relative to the recorded\n# (left) caudate. Neurons recorded with two 32-contact v-probes in the caudate head (CDh), spike\n# sorted with Kilosort; 281 of 483 isolated waveforms classed as putative medium spiny neurons\n# (MSNs; 171 in P, 110 in R), of which 194 are \"continuously isolated\" across before and during\n# (141 same-side, 53 opposite-side). Analyses use five task-epochs before the motion change (1\n# pre-cue, 2 post-cue, 3 visual, 4 delay, 5 pre-change), spike counts z-scored per neuron within\n# non-overlapping block-pairs (136 trials, before and during never mixed). Measured variables per\n# session and phase: trial outcomes by cue side, spike times of each neuron, eye position\n# (microsaccades), and saccade peak velocities for the inactivation-deficit maps.\n#\n# Details the paper leaves open, named in the criteria that use them:\n# - The task-epoch windows. The text names the five epochs and the task events, and Figure 1B\n#   draws their timing, but no sentence gives their start and duration. The author takes them\n#   from Figure 1B of the version of record (or from the deposited figure data if these encode\n#   them), and states them as read from the figure.\n# - The ROC areas whose mean and skewness are compared (per neuron and epoch, or per neuron\n#   across epochs), the window of the per-trial firing rate, the stable-distribution skewness\n#   measure, the microsaccade velocity threshold, the form of the bootstrap test on fitted\n#   stable parameters, and how aggregate classifier rates are averaged. Each criterion lists the\n#   readings the text allows.\n# - The chi-square proportions test is the uncorrected 2 x 2 test. This is settled by the paper's\n#   own numbers (15/53 against 19/53 gives 0.6928, as printed); the same-side counts printed with\n#   Figure 3 do not give the printed statistics (see fig3ab-same-side-redistribution).\nschema_version: 2\npaper: doi:10.7554/elife.53998\nclaims:\n- id: fig1d-cue-contra-hit-rate-falls\n  statement: When the cue was inside the inactivation-deficit area (cue-contra to the inactivated\n    SC), hit rate fell during SC inactivation, significantly in every one of the 13 sessions by a\n    chi-square proportions test (all chi-square above 9.5, p below 0.01).\n  source: Results, Effects of SC inactivation on attention-task performance, paragraph 1; Figure\n    1C and 1D\n  quote: which confirmed that cue-contra hit rate during SC inactivation was significantly reduced\n    in each session (13/13 sessions\n  statistics:\n  - test: chi-square proportions test, per session, before against during\n    statistic: all chi-square > 9.5\n    p: 0.01\n    p_relation: \"<\"\n    n: 13 sessions\n  expected:\n  - quantity: sessions with a significant fall in cue-contra hit rate\n    value: 13\n    tolerance: 1\n    unit: sessions\n  criterion: Per session, hit rate is hits over hits plus misses on trials whose cued patch\n    changed, and cue-contra means the cue in the hemifield contralateral to the inactivated SC\n    (inside the deficit area; Results, same paragraph, and Figure 1 legend). Before against during\n    with the uncorrected 2 x 2 chi-square test (see the opening comment). Reproduced when the hit\n    rate falls with p < 0.01 in at least 12 of 13 sessions (the tolerance of 10% of 13, rounded),\n    and in all 13 for an exact match; the smallest chi-square is reported against 9.5.\n- id: fig1e-cue-contra-false-alarms-rise\n  statement: With the cue inside the deficit area, false-alarm rate rose during SC inactivation.\n  source: Results, Effects of SC inactivation on attention-task performance, paragraph 1; Figure\n    1E\n  quote: when the cue was presented inside the inactivation-deficit area of the visual field\n    (cue-contra), hit rate decreased ( Figure 1D ) and false-alarm rate increased ( Figure 1E )\n  criterion: False-alarm rate is false alarms over false alarms plus correct rejects on trials\n    whose foil patch changed (Methods, Tasks and stimuli). The paper gives no test for this\n    panel, so the measure is fixed here. Reproduced when the false-alarm rate during exceeds the\n    rate before in more than half of the 13 sessions and the mean across sessions of the\n    difference (during minus before, as Figure 1D to 1G plot it) is positive. The per-session\n    uncorrected chi-square tests are reported as well.\n- id: fig1f-cue-ipsi-hit-rate-rises\n  statement: With the cue outside the deficit area (cue-ipsi), hit rate rose during SC\n    inactivation, significantly in 5 of 13 sessions (all chi-square above 7.1, p below 0.01).\n  source: Results, Effects of SC inactivation on attention-task performance, paragraph 1; Figure\n    1F\n  quote: These tests also indicated that cue-ipsi hit rate increased significantly in 5/13 sessions\n    (all χ 2 >7.1, all p < 0.01)\n  statistics:\n  - test: chi-square proportions test, per session, before against during\n    statistic: all chi-square > 7.1\n    p: 0.01\n    p_relation: \"<\"\n    n: 13 sessions\n  expected:\n  - quantity: sessions with a significant rise in cue-ipsi hit rate\n    value: 5\n    tolerance: 0.5\n    unit: sessions\n  criterion: Hit rate and the test as in fig1d-cue-contra-hit-rate-falls, for cue-ipsi trials.\n    Reproduced when exactly 5 sessions show a rise with p < 0.01 and the mean change across\n    sessions is positive; partially reproduced when 4 or 6 do.\n- id: fig1g-cue-ipsi-false-alarms-unchanged\n  statement: With the cue outside the deficit area, false-alarm rate showed little change during\n    SC inactivation.\n  source: Results, Effects of SC inactivation on attention-task performance, paragraph 1; Figure\n    1G\n  quote: When the cue-ring was outside the deficit area (cue-ipsi), hit rate increased ( Figure 1F\n    ) and false-alarm rate showed little change ( Figure 1G )\n  criterion: A claim of little change with no test reported. Judged with the paper's test for\n    behavioral rates, the per-session uncorrected chi-square proportions test at p < 0.01 (as\n    in fig1d-cue-contra-hit-rate-falls). Reproduced when fewer than half of the 13 sessions show\n    a significant change in cue-ipsi false-alarm rate and the mean absolute change across\n    sessions is smaller than that of the cue-contra false-alarm rate; not reproduced otherwise.\n    The mean change and its sign are reported either way.\n- id: methods-behavior-stable-within-phase\n  statement: Hit rate differed between the first and second halves of a phase in 6 of 26 before\n    portions and 3 of 26 during portions, and in all nine cases it was higher in the second\n    half, so the inactivation effects are unlikely to reflect a loss of motivation.\n  source: Methods, Neuronal recordings and inactivation, paragraph 3\n  quote: Of the 26 'before' portions examined this way (13 sessions X two cue-side conditions), we\n    identified six with significantly different hit rates in the 1 st half compared to the 2 nd\n    half ... of the 26 'during' portions, three showed significantly different rates (all p <\n    0.05; largest χ 2 = 6.2013) ... However, in all nine cases, hit rate was larger in the 2 nd half\n    compared to the 1 st half\n  statistics:\n  - about: before portions, first against second half\n    test: chi-square proportions test\n    statistic: largest chi-square = 15.6564\n    p: 0.05\n    p_relation: \"<\"\n    n: 26 portions (13 sessions by two cue sides)\n  - about: during portions, first against second half\n    test: chi-square proportions test\n    statistic: largest chi-square = 6.2013\n    p: 0.05\n    p_relation: \"<\"\n    n: 26 portions\n  expected:\n  - quantity: before portions with a significant half difference\n    value: 6\n    tolerance: 0.6\n    unit: portions\n  - quantity: during portions with a significant half difference\n    value: 3\n    tolerance: 0.3\n    unit: portions\n  criterion: As the Methods describe it, each phase of each session split into halves by trial\n    order, hit rate per half and cue side, first against second half by the uncorrected chi-square\n    test at p < 0.05. Whether a phase is split at its middle trial or at its middle block is not\n    stated; both are run. Reproduced when, under one reading, both counts match and every\n    significant case has the higher rate in the second half.\n- id: methods-unit-counts\n  statement: Of 483 clearly isolated waveforms, 281 met the putative MSN criteria (171 from monkey\n    P, 110 from monkey R); 263 were recorded through both phases, and 194 of them were classed as\n    continuously isolated (141 in same-side sessions, 53 in opposite-side sessions).\n  source: Methods, Spike sorting and unit selection, paragraphs 1 and 2\n  quote: of 483 clearly isolatable waveforms, we categorized 281 as MSNs (171 from monkey P and 110\n    from monkey R) ... we identified a 'continuously isolated' subpopulation of 194/281 CDh\n    neurons ... (141 from same-side SC inactivation sessions, 87 from monkey P and 54 from monkey R;\n    53 from opposite-side, 40 from monkey P, 13 from monkey R)\n  expected:\n  - quantity: putative MSNs\n    value: 281\n    tolerance: 28\n    unit: neurons\n  - quantity: continuously isolated neurons, same-side sessions\n    value: 141\n    tolerance: 14\n    unit: neurons\n  - quantity: continuously isolated neurons, opposite-side sessions\n    value: 53\n    tolerance: 5\n    unit: neurons\n  criterion: Counted from the units the dataset provides, by session type. If the dataset holds\n    only units already selected, the counts are compared directly. The MSN criteria (valley\n    width above 100 us, peak width above 350 us, mean rate below 20 spikes/s, no initial ISI\n    gap) and the continuous-isolation model (5 spike metrics, 5-fold cross-validated regularized\n    logistic regression, threshold 0.95) are from Methods, Spike sorting and unit selection; the\n    form of regularization and the ISI-gap criterion are not given, so a reselection from raw\n    spikes would rest on an assumption.\n- id: fig2abcd-example-same-side\n  statement: An example continuously isolated neuron had significant cue-contra preferences in\n    epochs 1 to 4 before same-side SC inactivation; during inactivation it had no significant\n    preference in epochs 1 to 4 and a significant cue-ipsi preference in epoch 5.\n  source: Results, Effects of SC inactivation on CDh cue location preferences, paragraph 2; Figure\n    2A to 2D\n  quote: Before same-side SC inactivation, the example unit (in 2A) had significant cue-contra\n    preferences in epochs 1–4 ... During same-side SC inactivation, the example unit (in 2B) had\n    no significant cue-side preference in epochs 1–4 (all 95% ROC CIs ⊂ 0.5), and a significant\n    cue-ipsi preference in epoch 5\n  criterion: For the example unit (identified in the deposited Figure 2 data), the ROC area of\n    z-scored spike counts in each epoch, cue-contra as signal and cue-ipsi as noise, with a 95%\n    permutation interval from 10000 label shuffles (Methods, Data analysis, paragraph 5); a\n    preference is significant when the ROC area lies outside that interval. Epoch windows from\n    Figure 1B (see the opening comment). Reproduced when all five epochs before and during have\n    the significance and sign stated; partially reproduced when 8 or 9 of the 10 do.\n- id: fig2efgh-example-opposite-side\n  statement: Another example neuron had significant cue-ipsi preferences across epochs before\n    opposite-side SC inactivation; during inactivation its cue-ipsi preferences weakened and\n    remained significant in epochs 2, 3 and 5.\n  source: Results, Effects of SC inactivation on CDh cue location preferences, paragraph 3; Figure\n    2E to 2H\n  quote: During opposite-side SC inactivation, this example neuron showed weaker cue-ipsi\n    preferences ( Figure 2F ) which remained significant in epochs 2, 3 ,and 5\n  criterion: Method as in fig2abcd-example-same-side, for the Figure 2E to 2H unit. Reproduced when\n    all five epochs before are significantly cue-ipsi, and during inactivation exactly epochs 2, 3\n    and 5 are, each with an ROC area closer to 0.5 than before; partially reproduced when the\n    before pattern holds and two of the three during epochs are significant.\n- id: fig3s1-no-epoch-dependence\n  statement: In continuously isolated neurons neither the prevalence nor the strength of cue-side\n    preferences varied significantly with task-epoch.\n  source: Results, Effects of SC inactivation on CDh cue location preferences, paragraph 4; Figure\n    3—figure supplement 1A to 1F; Methods, Data analysis, paragraphs 7 and 8\n  quote: After determining that neither the prevalence nor the strength of cue-side preferences\n    varied significantly with task-epoch ( Figure 3—figure supplement 1A–F ; prevalence logistic\n    regression, smallest p = 0.26; strength ANOVAs, smallest p = 0.64\n  statistics:\n  - about: prevalence of significant preferences against epoch\n    test: logistic regression\n    p: 0.26\n    p_relation: \">\"\n  - about: mean ROC area against epoch, same-side\n    test: two-way ANOVA (task-epoch by inactivation state)\n    statistic: F(task-epoch) = 0.9, error d.o.f. 1400\n    p: 0.98\n    n: 141 neurons by 5 epochs by 2 states\n  - about: mean ROC area against epoch, opposite-side\n    test: two-way ANOVA (task-epoch by inactivation state)\n    statistic: F(task-epoch) = 0.63, error d.o.f. 520\n    p: 0.64\n    n: 53 neurons by 5 epochs by 2 states\n  criterion: A claim of absence, judged on the paper's tests. Strength, the two-way ANOVA of\n    per-neuron per-epoch ROC areas on task-epoch and inactivation state, separately for same-side\n    (1409 total d.o.f.) and opposite-side (529) data (Methods, Data analysis, paragraph 7).\n    Prevalence, the logistic regression of the proportion of neurons with a significant\n    preference on cue-side, task-epoch and inactivation state (paragraph 8; see\n    fig4-logistic-same-side for its form). Reproduced when no epoch effect has p < 0.05;\n    not reproduced when any does. The paper prints p = 0.98 for F = 0.9 (an F(4, 1400) of 0.9\n    gives p near 0.46) and gives the smallest prevalence p as 0.26 in the Results and 0.14 in the\n    Methods; the p-values found are reported against all of these.\n- id: fig3ab-same-side-redistribution\n  statement: In continuously isolated neurons, same-side SC inactivation cut significant cue-contra\n    preferences (across epochs) from 45% (63/141) to 16% (23/141) and raised cue-ipsi preferences\n    from 16% (23/141) to 34% (48/141), both changes significant by chi-square proportions tests.\n  source: Results, Effects of SC inactivation on CDh cue location preferences, paragraph 4; Figure\n    3A and 3B\n  quote: Before same-side SC inactivation 45% of CDh neurons (63/141) had significant cue-contra\n    preferences and 16% (23/141) had significant cue-ipsi preferences ... During same-side SC\n    inactivation, just 16% (23/141) had significant cue-contra preferences and 34% (48/141) had\n    significant cue-ipsi preferences\n  statistics:\n  - about: cue-contra proportion, before against during\n    test: chi-square proportions test\n    statistic: chi-square = 27.9424\n    p: 0.01\n    p_relation: \"<\"\n    n: 141 neurons\n  - about: cue-ipsi proportion, before against during\n    test: chi-square proportions test\n    statistic: chi-square = 9.3793\n    p: 0.01\n    p_relation: \"<\"\n    n: 141 neurons\n  expected:\n  - quantity: cue-contra neurons before\n    value: 63\n    tolerance: 6.3\n    unit: neurons\n  - quantity: cue-ipsi neurons before\n    value: 23\n    tolerance: 2.3\n    unit: neurons\n  - quantity: cue-contra neurons during\n    value: 23\n    tolerance: 2.3\n    unit: neurons\n  - quantity: cue-ipsi neurons during\n    value: 48\n    tolerance: 4.8\n    unit: neurons\n  criterion: Across-epoch ROC area per neuron as the Methods define it (Data analysis, paragraph\n    5) by subtracting from each epoch's z-scored counts their mean across cue sides, pooling the\n    cue-contra and the cue-ipsi counts over the five epochs, and computing the ROC area with a 95%\n    permutation interval from 10000 shuffles. Significance and the uncorrected chi-square test as\n    in the opening comment. The printed counts give chi-square 26.77 and 11.76, not the printed\n    27.94 and 9.38; the readings are (a) the chi-square from the counts found here, (b) the\n    printed statistics. Reproduced when the four counts are within tolerance and both tests have\n    p < 0.01; the statistics found are reported against both readings.\n- id: fig3s2-opposite-side-preferences\n  statement: In continuously isolated neurons, opposite-side SC inactivation raised significant\n    cue-contra preferences from 28% to 36% (15/53 to 19/53), not significantly, and left cue-ipsi\n    preferences unchanged at 19% (10/53).\n  source: Results, Effects of SC inactivation on CDh cue location preferences, paragraph 4; Figure\n    3—figure supplement 2A and 2B\n  quote: In contrast, opposite-side SC inactivation increased the prevalence of significant\n    cue-contra preferences from 28% to 36% (15/53 to 19/53; χ 2 -stat = 0.6928, p = 0.41) and left\n    cue-ipsi unchanged at 19% (10/53; χ 2 -stat = 0, p = 1\n  statistics:\n  - about: cue-contra proportion, before against during\n    test: chi-square proportions test\n    statistic: chi-square = 0.6928\n    p: 0.41\n    n: 53 neurons\n  - about: cue-ipsi proportion, before against during\n    test: chi-square proportions test\n    statistic: chi-square = 0\n    p: 1\n    n: 53 neurons\n  expected:\n  - quantity: cue-contra neurons before\n    value: 15\n    tolerance: 1.5\n    unit: neurons\n  - quantity: cue-contra neurons during\n    value: 19\n    tolerance: 1.9\n    unit: neurons\n  - quantity: cue-ipsi neurons before and during\n    value: 10\n    tolerance: 1\n    unit: neurons\n  criterion: Method as in fig3ab-same-side-redistribution, on the 53 opposite-side neurons. The\n    absence of a significant change is judged by the uncorrected chi-square test at p < 0.05.\n    Reproduced when the counts are within tolerance and neither test is significant.\n- id: fig3cd-redistribution-not-shift\n  statement: Of the 63 neurons with a significant cue-contra preference before same-side SC\n    inactivation, 22% (14/63) kept it, 22% switched to cue-ipsi and 56% (35/63) had no preference\n    during inactivation; each pre-inactivation group spread over all three categories, so the\n    change was a biased redistribution, not a uniform shift.\n  source: Results, Effects of SC inactivation on CDh cue location preferences, paragraph 5; Figure\n    3C to 3H\n  quote: of the 63 neurons with a significant cue-contra preference before same-side SC\n    inactivation ( Figure 3C ), 22% (14/63) retained cue-contra preference, 22% switched to\n    cue-ipsi, and the remaining 56% (35/63) had no-preference during inactivation\n  depends_on:\n  - fig3ab-same-side-redistribution\n  expected:\n  - quantity: kept cue-contra\n    value: 14\n    tolerance: 1.4\n    unit: neurons\n  - quantity: switched to cue-ipsi\n    value: 14\n    tolerance: 1.4\n    unit: neurons\n  - quantity: no preference during\n    value: 35\n    tolerance: 3.5\n    unit: neurons\n  criterion: The cross-tabulation of before against during categories of the across-epoch\n    preferences of fig3ab-same-side-redistribution. Reproduced when the three counts are within\n    tolerance and each of the three before groups (cue-contra, none, cue-ipsi) has at least one\n    neuron in each during category.\n- id: fig4-independent-proportions\n  statement: In the independent subpopulations, same-side SC inactivation cut significant\n    cue-contra preferences from 25% to 10% and raised cue-ipsi preferences from 15% to 25%;\n    opposite-side inactivation raised cue-contra from 13% to 18% and lowered cue-ipsi from 17% to\n    13% (percentages over neuron-epochs).\n  source: Results, Effects of SC inactivation on CDh cue location preferences, paragraph 7; Figure\n    4A to 4H\n  quote: Same-side SC inactivation decreased the proportion of CDh neurons with significant\n    cue-contra preferences from 25% to 10% and increased cue-ipsi preferences from 15% to 25% ...\n    Opposite-side SC inactivation increased the proportion of significant cue-contra preferences\n    from 13 to 18% and decreased cue-ipsi from 17 to 13%\n  expected:\n  - quantity: same-side cue-contra before\n    value: 25\n    tolerance: 2.5\n    unit: percent\n  - quantity: same-side cue-contra during\n    value: 10\n    tolerance: 1\n    unit: percent\n  - quantity: same-side cue-ipsi before\n    value: 15\n    tolerance: 1.5\n    unit: percent\n  - quantity: same-side cue-ipsi during\n    value: 25\n    tolerance: 2.5\n    unit: percent\n  - quantity: opposite-side cue-contra before\n    value: 13\n    tolerance: 1.3\n    unit: percent\n  - quantity: opposite-side cue-contra during\n    value: 18\n    tolerance: 1.8\n    unit: percent\n  - quantity: opposite-side cue-ipsi before\n    value: 17\n    tolerance: 1.7\n    unit: percent\n  - quantity: opposite-side cue-ipsi during\n    value: 13\n    tolerance: 1.3\n    unit: percent\n  criterion: All MSNs recorded before, and all recorded during, treated as separate populations.\n    Per-epoch ROC areas and significance as in fig2abcd-example-same-side; the percentage is over\n    neuron-epoch pairs, as the Figure 4E legend says (\"percentages of significant cue-side\n    preference epochs\") and the Results say (\"all percentages collapsed across task-epochs\").\n    Reproduced when all eight percentages are within tolerance; partially reproduced when the\n    direction of all four changes matches and at least five are within tolerance.\n- id: fig4-logistic-same-side\n  statement: Logistic regression on the proportions of independent-subpopulation neurons with\n    significant preferences confirmed that same-side inactivation significantly reduced the\n    cue-contra proportion and increased the cue-ipsi proportion, with no effect of task-epoch.\n  source: Results, Effects of SC inactivation on CDh cue location preferences, paragraph 8;\n    Methods, Data analysis, paragraph 8\n  quote: This analysis confirmed that same-side inactivation significantly reduced the proportion\n    of cue-contra preferring CDh units (tStat = −3.2336, p < 0.01) and increased the proportion\n    preferring cue-ipsi (interaction term; tStat = 4.2445, p << 0.01)\n  depends_on:\n  - fig4-independent-proportions\n  statistics:\n  - about: inactivation state, cue-contra proportion\n    test: logistic regression\n    statistic: tStat = -3.2336\n    p: 0.01\n    p_relation: \"<\"\n  - about: cue-side by inactivation-state interaction (cue-ipsi)\n    test: logistic regression\n    statistic: tStat = 4.2445\n    p: 0.01\n    p_relation: \"<\"\n  - about: task-epoch\n    test: logistic regression\n    statistic: tStat = 0.3151\n    p: 0.75\n  - about: model against a constant model\n    test: logistic regression\n    statistic: chi-square vs constant model = 109\n    p: 1.19e-20\n  criterion: As the Methods give it, a binomial logistic regression of the proportion of neurons\n    with a significant preference (number significant out of neurons recorded) on cue-side,\n    task-epoch (1 to 5) and inactivation state as categorical predictors, 20 observations and 12\n    error d.o.f.; eight coefficients fit that count, read here as intercept, cue-side, four\n    epoch terms, state and the cue-side by state interaction, with cue-contra and before as\n    reference levels. Reproduced when the state term is negative with p < 0.01, the interaction\n    is positive with p < 0.01, and no epoch term has p < 0.05.\n- id: fig4-logistic-opposite-side\n  statement: In opposite-side sessions the same logistic regression found no significant effect\n    of inactivation on the proportion preferring either cue side, and no effect of task-epoch.\n  source: Results, Effects of SC inactivation on CDh cue location preferences, paragraph 8\n  quote: whereas opposite-side inactivation had no significant effect on the proportion of units\n    preferring either cue-contra (tStat = 0.5689, p = 0.57) or cue-ipsi (interaction term; tStat =\n    −1.1691, p = 0.24)\n  depends_on:\n  - fig4-independent-proportions\n  statistics:\n  - about: inactivation state, cue-contra proportion\n    test: logistic regression\n    statistic: tStat = 0.5689\n    p: 0.57\n  - about: cue-side by inactivation-state interaction (cue-ipsi)\n    test: logistic regression\n    statistic: tStat = -1.1691\n    p: 0.24\n  - about: task-epoch\n    test: logistic regression\n    statistic: tStat = -1.3342\n    p: 0.18\n  - about: model against a constant model\n    test: logistic regression\n    statistic: chi-square vs constant model = 9.24\n    p: 0.236\n  criterion: A claim of absence, judged on the model of fig4-logistic-same-side fit to the\n    opposite-side data. Reproduced when neither the state term nor the interaction has p < 0.05;\n    not reproduced when either does. The coefficients are reported either way.\n- id: fig4i-same-side-skew-and-mean\n  statement: Same-side SC inactivation changed the skewness of the independent-subpopulation ROC\n    area distribution from positive (0.12) to negative (-0.29) and lowered its mean from 0.515 to\n    0.478, both significant by bootstrap.\n  source: Results, Effects of SC inactivation on CDh cue location preferences, paragraph 9; Figure\n    4I\n  quote: same-side SC inactivation caused the skewness of the ROC area distribution to change,\n    significantly, from positive to negative (before skewness = 0.12, 95% bootstrapped CI = [−0.05,\n    0.29]; during skewness = −0.29, 95% CI = [−0.47,–0.11]\n  statistics:\n  - about: skewness before\n    ci:\n      level: 0.95\n      low: -0.05\n      high: 0.29\n  - about: skewness during\n    ci:\n      level: 0.95\n      low: -0.47\n      high: -0.11\n  - about: mean ROC area before\n    ci:\n      level: 0.95\n      low: 0.509\n      high: 0.52\n  - about: mean ROC area during\n    ci:\n      level: 0.95\n      low: 0.474\n      high: 0.482\n  - about: before against during, skewness and mean\n    test: bootstrap test (non-overlapping 95% CIs)\n    p: 0.05\n    p_relation: \"<\"\n  expected:\n  - quantity: skewness before\n    value: 0.12\n    tolerance: 0.17\n  - quantity: skewness during\n    value: -0.29\n    tolerance: 0.18\n  - quantity: mean ROC area before\n    value: 0.515\n    tolerance: 0.006\n  - quantity: mean ROC area during\n    value: 0.478\n    tolerance: 0.004\n  criterion: Tolerances are the half-widths of the paper's 95% intervals (taken as the larger side\n    where the interval is asymmetric). Mean and skewness with 95% intervals from 10000 resamples\n    with replacement, a difference significant when the intervals do not overlap (Methods, Data\n    analysis, paragraph 9). Which ROC areas form the distribution is not stated; the readings are\n    (a) the per-neuron per-epoch ROC areas pooled over epochs, as in the Figure 4E and 4F\n    histograms that Figure 4I subtracts, and (b) one across-epoch ROC area per neuron. Skewness\n    is the sample (moment) skewness, MATLAB's default. Reproduced when, under one reading, all\n    four values are within tolerance and both differences are significant; partially reproduced\n    when the signs of the skewness and the fall in the mean are matched with both differences\n    significant.\n- id: methods-opposite-side-mean-skew\n  statement: Opposite-side SC inactivation caused a small but significant rise in mean ROC area\n    (0.494 to 0.506) and a non-significant change in skewness (-0.12 to 0.12).\n  source: Methods, Data analysis, paragraph 9; Figure 4J\n  quote: opposite-side SC inactivation caused a small but significant increase in mean (before μ =\n    0.494, 95% CI = [0.488, 0.499]; during μ = 0.506, 95% CI = [0.500, 0.512]; p < 0.05), and a\n    nonsignificant change in skewness from negative to positive\n  statistics:\n  - about: mean ROC area before\n    ci:\n      level: 0.95\n      low: 0.488\n      high: 0.499\n  - about: mean ROC area during\n    ci:\n      level: 0.95\n      low: 0.5\n      high: 0.512\n  - about: mean, before against during\n    test: bootstrap test (non-overlapping 95% CIs)\n    p: 0.05\n    p_relation: \"<\"\n  - about: skewness, before against during\n    test: bootstrap test (non-overlapping 95% CIs)\n    p: 0.05\n    p_relation: \">\"\n  expected:\n  - quantity: mean ROC area before\n    value: 0.494\n    tolerance: 0.006\n  - quantity: mean ROC area during\n    value: 0.506\n    tolerance: 0.006\n  - quantity: skewness before\n    value: -0.12\n    tolerance: 0.96\n  - quantity: skewness during\n    value: 0.12\n    tolerance: 0.32\n  criterion: Method and readings as in fig4i-same-side-skew-and-mean, on opposite-side data. The\n    absence of a skewness change is judged by the paper's test, overlapping 95% bootstrap\n    intervals. Reproduced when, under one reading, the means are within tolerance with\n    non-overlapping intervals and the skewness intervals overlap.\n- id: fig4s3-not-microsaccades\n  statement: The redistribution of cue-side preferences during same-side SC inactivation held on\n    trials without microsaccades; cue-contra and cue-ipsi proportions changed significantly both on\n    all trials and on microsaccade-free trials.\n  source: Results, Effects of SC inactivation on CDh cue location preferences, paragraph 10; Figure\n    4—figure supplement 3D to 3I; Methods, Data analysis, paragraph 6\n  quote: we confirmed that the redistribution of CDh cue-side preferences observed during same-side\n    SC inactivation was independent of microsaccades\n  statistics:\n  - about: cue-contra proportion of significant epochs, all trials\n    test: chi-square proportions test\n    statistic: chi-square = 73.7152\n    p: 0.01\n    p_relation: \"<\"\n  - about: cue-ipsi proportion of significant epochs, all trials\n    test: chi-square proportions test\n    statistic: chi-square = 24.2135\n    p: 0.01\n    p_relation: \"<\"\n  - about: cue-contra proportion, microsaccade-free trials\n    test: chi-square proportions test\n    statistic: chi-square = 25.2891\n    p: 0.01\n    p_relation: \"<\"\n  - about: cue-ipsi proportion, microsaccade-free trials\n    test: chi-square proportions test\n    statistic: chi-square = 18.9124\n    p: 0.01\n    p_relation: \"<\"\n  criterion: Independent subpopulations, same-side sessions. Microsaccades detected in 2D velocity\n    space after Engbert and Kliegl (2003), amplitude between 0.35 and 2 degrees (Figure 4—figure\n    supplement 3A); the velocity threshold multiplier and minimum duration are not given, and the\n    readings are the Engbert and Kliegl defaults (6 median-based SDs, 3 samples) and 5 SDs.\n    For each epoch, trials with no microsaccade from 250 ms before epoch onset to epoch end are\n    kept and ROC areas recomputed as in fig4-independent-proportions. Proportions of significant\n    neuron-epochs before against during by the uncorrected chi-square test. Reproduced when, on\n    microsaccade-free trials under one reading, the cue-contra proportion falls and the cue-ipsi\n    proportion rises, each with p < 0.01. The Methods cite this as Figure 4—figure supplement 2,\n    whose legend is supplement 3.\n- id: fig5-same-side-correlations-narrow\n  statement: Same-side SC inactivation narrowed the distribution of pairwise spike-count\n    correlations among CDh neurons; the width parameter of the fitted stable distribution fell\n    from 0.071 to 0.057, with fewer positively and negatively correlated pairs.\n  source: Results, Changes in spike-count correlations of CDh neurons, paragraph 1; Figure 5A, 5C\n    and 5E\n  quote: Fitting showed that the distribution of correlations during same-side SC inactivation (\n    Figure 5C ) was significantly narrower than before ( Figure 5A ; bootstrap test, p << 0.01); the\n    width parameter of the fitted table distribution narrowed from 0.071 (95% bootstrapped CI =\n    [0.07, 0.072]) to 0.057\n  statistics:\n  - about: width parameter before\n    ci:\n      level: 0.95\n      low: 0.07\n      high: 0.072\n  - about: width parameter during\n    ci:\n      level: 0.95\n      low: 0.056\n      high: 0.058\n  - about: width, before against during\n    test: bootstrap test\n    p: 0.01\n    p_relation: \"<\"\n    n: 4280 pairs before, 4042 pairs during\n  - about: differences across epochs and cue sides\n    test: bootstrap tests\n    p: 0.21\n    p_relation: \">\"\n  expected:\n  - quantity: pairs before\n    value: 4280\n    tolerance: 428\n    unit: pairs\n  - quantity: pairs during\n    value: 4042\n    tolerance: 404\n    unit: pairs\n  - quantity: width parameter c before\n    value: 0.071\n    tolerance: 0.001\n  - quantity: width parameter c during\n    value: 0.057\n    tolerance: 0.001\n  criterion: Pearson correlations of trial-by-trial z-scored spike counts between all pairs of\n    simultaneously recorded neurons, per epoch, cue side and phase, pooled over epochs and cue\n    sides; a stable distribution (alpha, beta, c, mu) fit by maximum likelihood with each\n    parameter a linear function of categorical predictors (constant, epoch, cue side, state and\n    their 2- and 3-way interactions); c is the width (Methods, Data analysis, paragraph 10, and the\n    Results, whose \"table distribution\" is read as the stable distribution). Whether the pair\n    counts count each pair once or once per epoch and cue side is open; both are compared. The\n    bootstrap test (\"shuffling and refitting 10000 times\") can be read as (a) permuting\n    before/during labels and refitting, or (b) resampling with replacement and comparing 95%\n    intervals. Tolerances on c are the paper's interval half-widths. Reproduced when, under one\n    reading of the test, c during is below c before with p < 0.01 and both values are within\n    tolerance; partially reproduced when the narrowing is significant but a value is outside\n    tolerance.\n- id: fig5-opposite-side-correlations\n  statement: Opposite-side SC inactivation did not change the width of the correlation distribution\n    (0.062 against 0.061, p = 0.88) but significantly raised its skewness from 0.76 to 1.88.\n  source: Results, Changes in spike-count correlations of CDh neurons, paragraph 1; Figure 5B, 5D\n    and 5F\n  quote: In contrast, opposite-side SC inactivation caused no change in the width of correlation\n    distributions ( Figure 5B and D ; bootstrap test, p = 0.88 ... but did result in a significant\n    increase in skewness from 0.76 (95% bootstrapped CI = [0.64, 0.97]) to 1.88 (95% CI = [1.68,\n    2.09])\n  statistics:\n  - about: width, before against during\n    test: bootstrap test\n    p: 0.88\n    n: 2302 pairs before, 1468 pairs during\n  - about: width parameter before\n    ci:\n      level: 0.95\n      low: 0.061\n      high: 0.063\n  - about: width parameter during\n    ci:\n      level: 0.95\n      low: 0.06\n      high: 0.062\n  - about: skewness before\n    ci:\n      level: 0.95\n      low: 0.64\n      high: 0.97\n  - about: skewness during\n    ci:\n      level: 0.95\n      low: 1.68\n      high: 2.09\n  expected:\n  - quantity: pairs before\n    value: 2302\n    tolerance: 230\n    unit: pairs\n  - quantity: pairs during\n    value: 1468\n    tolerance: 147\n    unit: pairs\n  - quantity: skewness before\n    value: 0.76\n    tolerance: 0.21\n  - quantity: skewness during\n    value: 1.88\n    tolerance: 0.21\n  criterion: Method and test readings as in fig5-same-side-correlations-narrow, on opposite-side\n    data. The absence of a width change is judged by the paper's bootstrap test at p < 0.05. The\n    skewness measure is not named; the readings are (a) the sample skewness of the pooled\n    correlation values with 95% bootstrap intervals, and (b) the fitted stable beta parameter.\n    Reproduced when the width change is not significant and, under one skewness reading, skewness\n    rises with non-overlapping intervals.\n- id: fig3s1gh-single-neuron-rates\n  statement: During same-side SC inactivation firing rates rose in 55% (78/141) of continuously\n    isolated neurons, fell in 39% (55/141) and were unchanged in 6% (8/141); during opposite-side\n    inactivation they rose in 47% (25/53), fell in 49% (26/53) and were unchanged in 4% (2/53).\n  source: Results, Changes in spike-count correlations of CDh neurons, paragraph 2; Figure 3—figure\n    supplement 1G and 1H\n  quote: individual neuron firing rates increased in 55% (78/141) of continuously isolated CDh\n    neurons ... decreased in 39% (55/141; all 95% CIs < 0.5), and were unchanged in 6% (8/141 ...\n    During opposite-side SC inactivation, individual firing rates increased in 47% (25/53; all 95%\n    CIs > 0.5), decreased in 49% (26/53\n  expected:\n  - quantity: same-side increased\n    value: 78\n    tolerance: 7.8\n    unit: neurons\n  - quantity: same-side decreased\n    value: 55\n    tolerance: 5.5\n    unit: neurons\n  - quantity: same-side unchanged\n    value: 8\n    tolerance: 0.8\n    unit: neurons\n  - quantity: opposite-side increased\n    value: 25\n    tolerance: 2.5\n    unit: neurons\n  - quantity: opposite-side decreased\n    value: 26\n    tolerance: 2.6\n    unit: neurons\n  - quantity: opposite-side unchanged\n    value: 2\n    tolerance: 0.2\n    unit: neurons\n  criterion: Per neuron, the ROC area of per-trial average rates, before as noise and during as\n    signal, significant when outside a 95% permutation interval from 10000 shuffles (Methods, Data\n    analysis, paragraph 11). The window of the per-trial rate is not given; the readings are (a)\n    the five analysed epochs together, fixation to the motion change, and (b) the whole trial.\n    Reproduced when, under one reading, all six counts are within tolerance; partially reproduced\n    when the majority category (increase for same-side) matches and at least four counts are\n    within tolerance.\n- id: fig3s1ip-population-rates-unchanged\n  statement: Population firing rates did not change significantly during SC inactivation, either\n    same-side (continuously isolated 5.2 to 5.8 spikes/s; independent 6.2 to 6.8) or opposite-side\n    (6.0 to 5.8; 6.2 to 5.9), within or across sessions.\n  source: Results, Changes in spike-count correlations of CDh neurons, paragraph 2; Figure 3—figure\n    supplement 1I to 1P; Methods, Data analysis, paragraph 12\n  quote: At the population level, firing rates increased non-significantly during same-side SC\n    inactivation in both continuously isolated ... and independent subpopulations ... Population\n    firing rates decreased non-significantly during opposite-side SC inactivation\n  statistics:\n  - about: same-side, within sessions\n    test: gamma GLM on ISIs, inactivation state by session interaction\n    statistic: smallest tStat = -0.6715\n    p: 0.5\n  - about: same-side, across sessions\n    test: gamma GLM on ISIs, inactivation state main effect\n    statistic: tStat = 0.6764\n    p: 0.49\n  - about: opposite-side, within sessions\n    test: gamma GLM on ISIs, inactivation state by session interaction\n    statistic: smallest tStat = -0.1487\n    p: 0.32\n  - about: opposite-side, across sessions\n    test: gamma GLM on ISIs, inactivation state main effect\n    statistic: tStat = 2.1392e-12\n    p: 1\n  - about: same-side continuously isolated mean rate before\n    ci:\n      level: 0.95\n      low: 4.3\n      high: 6.6\n      unit: spikes/s\n  - about: same-side continuously isolated mean rate during\n    ci:\n      level: 0.95\n      low: 4.9\n      high: 6.9\n      unit: spikes/s\n  - about: same-side independent mean rate before\n    ci:\n      level: 0.95\n      low: 5.4\n      high: 6.9\n      unit: spikes/s\n  - about: same-side independent mean rate during\n    ci:\n      level: 0.95\n      low: 6\n      high: 7.6\n      unit: spikes/s\n  - about: opposite-side continuously isolated mean rate before\n    ci:\n      level: 0.95\n      low: 4.7\n      high: 7.9\n      unit: spikes/s\n  - about: opposite-side independent mean rate before\n    ci:\n      level: 0.95\n      low: 5\n      high: 7.7\n      unit: spikes/s\n  - about: opposite-side independent mean rate during\n    ci:\n      level: 0.95\n      low: 4.8\n      high: 7.6\n      unit: spikes/s\n  expected:\n  - quantity: same-side continuously isolated rate before\n    value: 5.2\n    tolerance: 0.52\n    unit: spikes/s\n  - quantity: same-side continuously isolated rate during\n    value: 5.8\n    tolerance: 0.58\n    unit: spikes/s\n  - quantity: same-side independent rate before\n    value: 6.2\n    tolerance: 0.62\n    unit: spikes/s\n  - quantity: same-side independent rate during\n    value: 6.8\n    tolerance: 0.68\n    unit: spikes/s\n  - quantity: opposite-side continuously isolated rate before\n    value: 6.0\n    tolerance: 0.6\n    unit: spikes/s\n  - quantity: opposite-side continuously isolated rate during\n    value: 5.8\n    tolerance: 0.58\n    unit: spikes/s\n  - quantity: opposite-side independent rate before\n    value: 6.2\n    tolerance: 0.62\n    unit: spikes/s\n  - quantity: opposite-side independent rate during\n    value: 5.9\n    tolerance: 0.59\n    unit: spikes/s\n  criterion: A claim of absence, judged on the paper's test, a GLM of ISIs (gamma, canonical link)\n    on inactivation state, session, unit, subpopulation, task-epoch and their interactions as\n    categorical predictors, fit separately to same-side and opposite-side data (Methods, Data\n    analysis, paragraph 12); the across-session effect is the state main effect, the\n    within-session effect the state by session interactions. Reproduced when no state term has\n    p < 0.05; not reproduced when any does. Which interactions enter the model is not fully\n    given (the paper names the state interactions it reads); the model with state, its two-way\n    interactions with session, subpopulation and task-epoch, and the main effects is used, and\n    is stated as an assumption. The mean rates are compared to expected with 10% tolerance (the\n    paper's intervals, which are wider, are also shown); the rate window as in\n    fig3s1gh-single-neuron-rates.\n- id: fig6-same-side-classifier\n  statement: A boosted decision-tree classifier decoded cue side and task-epoch from CDh\n    population activity correctly about 70% of the time before same-side SC inactivation and about\n    47% during; correct rates fell by 26% for cue-contra and 21% for cue-ipsi, cue-side errors rose\n    by 16% and epoch errors by 9%, and the fall was significant by logistic regression.\n  source: Results, Changes in classifier performance based on CDh neuronal activity, paragraphs 3\n    and 4; Figure 6C to 6H\n  quote: Before same-side SC inactivation, correct-classification rates were high for all epochs on\n    both cue-sides ( Figure 6C ), in aggregate 70% across sessions and epoch indexes ( Figure 6F )\n    ... During same-side SC inactivation, classification performance was poor across epoch indexes\n    ( Figure 6D ), with correct-classification rates falling to about 47%\n  statistics:\n  - about: correct classification, during against before\n    test: logistic regression on rates with session, outcome category and true epoch index\n    statistic: tStat = -2.3893\n    p: 0.02\n    p_relation: \"<\"\n    n: 9 same-side sessions\n  - about: cue-side errors against epoch errors (interaction)\n    test: logistic regression\n    statistic: tStat = 2.2681\n    p: 0.03\n    p_relation: \"<\"\n  expected:\n  - quantity: aggregate correct-classification rate before\n    value: 70\n    tolerance: 7\n    unit: percent\n  - quantity: aggregate correct-classification rate during\n    value: 47\n    tolerance: 4.7\n    unit: percent\n  - quantity: fall in correct rate, cue-contra indexes\n    value: 26\n    tolerance: 2.6\n    unit: percentage points\n  - quantity: fall in correct rate, cue-ipsi indexes\n    value: 21\n    tolerance: 2.1\n    unit: percentage points\n  - quantity: rise in cue-side errors\n    value: 16\n    tolerance: 1.6\n    unit: percentage points\n  - quantity: rise in epoch errors\n    value: 9\n    tolerance: 0.9\n    unit: percentage points\n  - quantity: pre-cue cue-contra correct rate before (Figure 6C, row 1, column 1)\n    value: 81\n    tolerance: 8.1\n    unit: percent\n  criterion: Per session and phase, the vector of z-scored spike counts of all simultaneously\n    recorded neurons in one epoch of one trial, labelled by the 10 classes (5 epochs by 2 cue\n    sides); an AdaBoost boosted decision-tree ensemble with Bayesian hyperparameter optimization\n    and 5-fold cross-validation (Methods, Data analysis, paragraph 13; MATLAB). The hyperparameters\n    searched and the number of optimization steps are not given; MATLAB's fitcensemble defaults\n    for AdaBoostM2 are a standard choice, stated as such. Outcome categories as in the Figure 6B\n    legend (correct, cue-side error with the right epoch and wrong side, epoch error). The\n    aggregate rate can be read as (a) the mean over sessions and true classes of the per-session\n    rates (Figure 6F right, \"mean classification rates across sessions and true epoch indexes\"),\n    or (b) correct over all classified vectors pooled over sessions (the Figure 6C aggregated\n    confusion matrix). The logistic regression of rates on state, session, outcome category and\n    true class, with the state by category interaction, follows Results paragraph 4. Reproduced\n    when, under one reading, the before and during rates are within tolerance and the state\n    effect is negative with p < 0.02; partially reproduced when the fall is significant but a\n    rate is outside tolerance. The cue-side, epoch and error breakdowns are reported against\n    their values.\n- id: fig6-opposite-side-classifier\n  statement: Opposite-side SC inactivation had essentially no effect on classification; the\n    aggregate correct rate was 71% before and 72% during, with no significant effect of\n    inactivation and no significant interactions.\n  source: Results, Changes in classifier performance based on CDh neuronal activity, paragraph 5;\n    Figure 6I to 6N\n  quote: Before opposite-side SC inactivation ( Figure 6I ), the aggregate correct-classification\n    rate was 71% ( Figure 6L ) and rose to 72% during inactivation ... Logistic regression applied to\n    data from these opposite-side SC inactivation sessions revealed no significant effect of\n    inactivation (tStat = −0.54726, p = 0.5842), and no significant interactions\n  statistics:\n  - about: inactivation state\n    test: logistic regression\n    statistic: tStat = -0.54726\n    p: 0.5842\n    n: 4 opposite-side sessions\n  - about: interactions\n    test: logistic regression\n    statistic: tStat range -0.05 to 0.075\n    p: 0.91\n    p_relation: \">\"\n  expected:\n  - quantity: aggregate correct-classification rate before\n    value: 71\n    tolerance: 7.1\n    unit: percent\n  - quantity: aggregate correct-classification rate during\n    value: 72\n    tolerance: 7.2\n    unit: percent\n  criterion: Method and readings as in fig6-same-side-classifier, on the four opposite-side\n    sessions. The absence of an effect is judged by the paper's logistic regression at p < 0.05.\n    Reproduced when no state term or interaction is significant and, under one reading, both\n    rates are within tolerance.\n- id: methods-bdt-best-classifier\n  statement: Of seven classifier types, the boosted decision tree gave the highest\n    correct-classification rate in all 13 before datasets and 11 of 13 during datasets; in the\n    other two, naive Bayes was best, but still below the before rate of the boosted tree.\n  source: Methods, Data analysis, paragraph 13\n  quote: Specifically, in 13/13 'before inactivation' datasets, the bDT classifier yielded the\n    highest correct-classification rate. In 11/13 'during inactivation' datasets the bDT had the\n    highest correct-classification rate; in the remaining 2/13 'during inactivation datasets', the\n    NB classifier had the highest correct-classification rate\n  expected:\n  - quantity: session 1 bDT before\n    value: 59\n    tolerance: 3\n    unit: percent\n  - quantity: session 1 bDT during\n    value: 35\n    tolerance: 2\n    unit: percent\n  - quantity: session 1 NB during\n    value: 42\n    tolerance: 2\n    unit: percent\n  - quantity: session 2 bDT before\n    value: 58\n    tolerance: 2\n    unit: percent\n  - quantity: session 2 bDT during\n    value: 35\n    tolerance: 2\n    unit: percent\n  - quantity: session 2 NB during\n    value: 43\n    tolerance: 2\n    unit: percent\n  criterion: The seven classifiers of the Methods (linear discriminant, SVM, naive Bayes, decision\n    tree, k nearest neighbour, boosted decision tree, boosted KNN), each with Bayesian\n    hyperparameter optimization and 5-fold cross-validation, inputs as in\n    fig6-same-side-classifier. Tolerances are the half-widths of the paper's 95% intervals. The\n    paper does not say which recorded sessions are its sessions 1 and 2; they are taken as the two\n    during datasets where naive Bayes wins. Reproduced when the boosted tree is best in at least\n    12 of 13 before datasets and 10 of 13 during datasets, and every during rate is below the\n    session's before boosted-tree rate.\n"
}
```

```
File created successfully at: claims/herman-2020.yaml (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
python tools/claims_check.py claims/herman-2020.yaml paper/10.7554-elife.53998.txt
```

Result: not kept, because it reads the paper's text.

**Agent**

Three quotes fail because I dropped colons the text has; I'll cut them with "..." instead.

**Agent calls Bash**

```bash
python3 - <<'EOF'
p='claims/herman-2020.yaml'
s=open(p).read()
rep={
"""varied significantly with task-epoch ( Figure 3—figure supplement 1A–F ; prevalence logistic
    regression, smallest p = 0.26; strength ANOVAs, smallest p = 0.64""":
"""varied significantly with task-epoch ( Figure 3—figure supplement 1A–F ... logistic
    regression, smallest p = 0.26 ... ANOVAs, smallest p = 0.64""",
"""significantly, from positive to negative (before skewness = 0.12, 95% bootstrapped CI = [−0.05,
    0.29]; during skewness = −0.29, 95% CI = [−0.47,–0.11]""":
"""significantly, from positive to negative ... skewness = 0.12, 95% bootstrapped CI = [−0.05,
    0.29] ... skewness = −0.29, 95% CI = [−0.47,–0.11]""",
"""caused a small but significant increase in mean (before μ =
    0.494, 95% CI = [0.488, 0.499]; during μ = 0.506, 95% CI = [0.500, 0.512]; p < 0.05), and a
    nonsignificant change in skewness from negative to positive""":
"""caused a small but significant increase in mean ... μ =
    0.494, 95% CI = [0.488, 0.499] ... μ = 0.506, 95% CI = [0.500, 0.512]; p < 0.05), and a
    nonsignificant change in skewness from negative to positive""",
}
for a,b in rep.items():
    assert a in s, a[:40]; s=s.replace(a,b)
open(p,'w').write(s)
EOF
python tools/claims_check.py claims/herman-2020.yaml paper/10.7554-elife.53998.txt; grep -nE "^\s+[a-z_]+: [^\"'].*: " claims/herman-2020.yaml | head
```

Result: not kept, because it reads the paper's text.

**Agent**

The checker passes. Now replacing em dashes outside quotes, and checking for "rather".

**Agent calls Bash**

```bash
python3 - <<'EOF'
import re
p='claims/herman-2020.yaml'
lines=open(p).read().split('\n')
out=[];inq=False
for l in lines:
    m=re.match(r'^(\s*)(- )?([a-z_]+):',l)
    if m: inq = m.group(3)=='quote'
    if not inq: l=l.replace('—figure supplement',', figure supplement')
    out.append(l)
open(p,'w').write('\n'.join(out))
EOF
grep -n "—" claims/herman-2020.yaml | grep -v "^\s*[0-9]*:\s*quote" | head; grep -ni "rather" claims/herman-2020.yaml; python tools/claims_check.py claims/herman-2020.yaml paper/10.7554-elife.53998.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -i -e '606s/Figure 4—figure$/Figure 4, figure/' -e '732s/Figure 3—figure$/Figure 3, figure/' -e '774s/Figure 3—figure$/Figure 3, figure/' claims/herman-2020.yaml; grep -n "—" claims/herman-2020.yaml; python tools/claims_check.py claims/herman-2020.yaml paper/10.7554-elife.53998.txt; git status --short
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/herman-2020.yaml`, and the quote checker passes it with no problems: 25 claims, 25 quotes, 75 statistical values. Nothing is committed.

**Text read:** the version of record from Europe PMC (PMC7544506, open-access full text). It has the Results, Discussion, Methods and the legends of every figure and figure supplement. The paper has no other supplement. There was no PDF, so I read no figure images. The paper links no code (the analyses were done in MATLAB), so I had no code to read.

**Claims:** 25, all with quotes and none inferred.
- **Statistics:** 21 claims record the paper's tests or confidence intervals.
- **Expected values:** 20 claims have them. The tolerance is 10% of the value, or the paper's 95% interval where it gives one.
- **Criteria:** all 25 have one.
- **Claims of absence:** five are judged on the paper's own test. They cover task-epoch independence, the opposite-side logistic regression, population firing rates, the opposite-side correlation width and the opposite-side classifier.

**Details the paper leaves open, with the readings named:**
- **Task-epoch windows:** only Figure 1B shows them and no sentence gives them. The author must take them from that figure.
- **Chi-square proportions test:** the paper's numbers show it is the uncorrected form, since 15/53 against 19/53 gives exactly the printed 0.6928. But the same-side counts with Figure 3 (63/141 to 23/141 cue-contra, 23/141 to 48/141 cue-ipsi) give 26.77 and 11.76, not the printed 27.94 and 9.38. The two readings are the statistic recomputed from the counts and the printed one.
- **ROC-area distribution for mean and skewness:** (a) per-neuron per-epoch values pooled, or (b) one value per neuron across epochs.
- **Skewness of the correlation distribution:** (a) sample skewness, or (b) the fitted stable-distribution beta parameter.
- **Bootstrap test on fitted parameters ("shuffling and refitting"):** (a) permuting before/during labels, or (b) resampling and comparing intervals.
- **Pair counts:** each pair counted once, or once per epoch and cue side.
- **Window of the per-trial firing rate:** (a) fixation to the motion change, or (b) the whole trial.
- **Microsaccade velocity threshold:** the Engbert and Kliegl default of 6 SDs, or 5 SDs.
- **Aggregate classifier rate:** (a) mean of per-session per-class rates, or (b) pooled over all vectors. The hyperparameters searched are not given; MATLAB defaults are named as a standard choice.
- **Splitting a phase into halves for the behavioral stability check:** at the middle trial or the middle block.
- **Gamma GLM terms:** which interactions enter the model is partly unstated, so the chosen model is marked as an assumption.
- **No test reported:** for the false-alarm panels (Figure 1E and 1G), the criterion fixes a measure.
- **Continuous-isolation model:** the form of regularization and the gap criterion for the spike-interval distribution are unstated. Reselecting units from raw spikes would rest on an assumption.

**Inconsistencies inside the paper, noted in the claims:**
- The same-side epoch ANOVA is printed with F = 0.9 and p = 0.98; an F of 0.9 on (4, 1400) degrees of freedom gives p near 0.46.
- The smallest p for epoch effects on prevalence is 0.26 in the Results and 0.14 in the Methods.
- The Methods call the microsaccade figure "figure supplement 2", but its legend is supplement 3.
- The Results say "table distribution" where the Methods describe a stable distribution.
- Sessions 1 and 2 of the classifier comparison are not identified.

**Missing from the paper:** nothing a claim needed, apart from the Figure 1B epoch timing, which only the figure image gives. The Dryad deposit holds data for the main figures only, so claims that rest on figure supplements or Methods-only analyses may not be testable on it. That is for the author to find.

## End of run

22 turns, 5 minutes, $2.09 at API prices, result: success.
