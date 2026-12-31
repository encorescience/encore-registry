# cavanagh-2021 · claims · run 52711189118

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls -la paper claims | head -60; wc paper/*.txt; grep -n '^#' docs/protocol.md
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md"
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
[... 800 more lines not kept]
```

Result: not kept, because it reads the paper's text.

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

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41398-021-01562-w.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -la paper; cat papers/datasets/cavanagh-2021.yaml; grep -n -A8 'cavanagh-2021' papers/*.yaml | head -30; sed -n 1,60p tools/claims_check.py; ls tools
```

```
total 840
drwxr-xr-x  2 runner runner   4096 Dec 30 08:38 .
drwxr-xr-x 20 runner runner   4096 Dec 30 08:38 ..
-rw-r--r--  1 runner runner 786332 Dec 30 08:38 10.1038-s41398-021-01562-w.supp-41398_2021_1562_MOESM1_ESM.docx
-rw-r--r--  1 runner runner  62704 Dec 30 08:38 10.1038-s41398-021-01562-w.txt
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.1038/s41398-021-01562-w
title: Electrophysiological biomarkers of behavioral dimensions from cross-species paradigms
datasets:
- archive: openneuro
  id: ds003638
  relation: primary
papers/keys.yaml:176:  10.1038/s41398-021-01562-w: cavanagh-2021
papers/keys.yaml-177-  10.1038/s41419-021-03465-6: buffolo-2021
papers/keys.yaml-178-  10.1038/s41467-018-03399-2: richardson-2018
papers/keys.yaml-179-  10.1038/s41467-018-06628-w: obermayer-2018
papers/keys.yaml-180-  10.1038/s41467-019-09557-4: widge-2019
papers/keys.yaml-181-  10.1038/s41467-019-10139-7: jercog-2019
papers/keys.yaml-182-  10.1038/s41467-019-11527-9: arsenault-2019
[... 117 more lines not kept]
```

**Agent**

The supplement is present as a .docx. I'll extract it, then check whether the docs say how to treat code that is deposited inside the dataset itself, since that's where this paper puts its code.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/supp && cp paper/*.docx $TMPDIR/supp/s.docx && cd $TMPDIR/supp && unzip -qo s.docx -d x && find x -type f | head -50; which pandoc; python -I - <<'E'
import re,html
s=open('x/word/document.xml',encoding='utf8').read()
s=re.sub(r'</w:tc>',' | ',s);s=re.sub(r'</w:tr>','\n',s);s=re.sub(r'</w:p>','\n',s);s=re.sub(r'<w:tab/>','\t',s)
t=html.unescape(re.sub(r'<[^>]+>','',s));t=re.sub(r'\n\s*\n+','\n',t)
open('supp.txt','w').write(t);print(len(t));print(t)
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  ls docs docs/agents; cat docs/agents/claims*.md; grep -rn -i "code" docs/archives.md docs/paper-first.md | head -30; grep -ln "archive: openneuro" claims/*.yaml | xargs grep -il "code/\|code folder\|inside the dataset\|dataset's code\|codes are available" | head
```

```
docs:
agents
archives
archives.md
author-responses.md
badges.md
conversion-tracker.md
design.md
encore.md
fixing-conversions.md
outside-runs.md
paper-first.md
pilot-notes
pilot-notes.md
pipeline.md
protocol.md
queue.md
replicates.md

docs/agents:
[... 43 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat schemas/claims.schema.json; sed -n 60,200p tools/claims_check.py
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
[... 386 more lines not kept]
```

**Agent calls Bash**

```bash
cd  ls -la $TMPDIR/supp/x/word/media; echo $TMPDIR; grep -rn "ds003638" --include=*.yaml --include=*.json --include=*.csv --include=*.md . | cut -c1-1500 | head
```

```
total 740
drwxr-xr-x 2 runner runner   4096 Dec 30 08:38 .
drwxr-xr-x 5 runner runner   4096 Dec 30 08:38 ..
-rw-r--r-- 1 runner runner  62731 Jan  1  1980 image1.png
-rw-r--r-- 1 runner runner  62731 Jan  1  1980 image10.png
-rw-r--r-- 1 runner runner  62660 Jan  1  1980 image2.png
-rw-r--r-- 1 runner runner  62660 Jan  1  1980 image20.png
-rw-r--r-- 1 runner runner 419451 Jan  1  1980 image3.png
-rw-r--r-- 1 runner runner  62161 Jan  1  1980 image4.png
/tmp/claude-1001
grep: ./.mcp.json: Permission denied
./targets/openneuro.json:26867:   "id": "ds003638",
./targets/openneuro.json:26869:   "url": "https://openneuro.org/datasets/ds003638/versions/1.0.0",
./targets/openneuro.json:26870:   "doi": "10.18112/openneuro.ds003638.v1.0.0",
./papers/manifest.yaml:6168:  openneuro-ds003638:
./papers/match/openneuro-ds003638.yaml:1:# Whether each paper OpenNeuro:ds003638 names is the paper behind its data (tools/paper_match.py, docs/pipeline.md step 1).
./papers/match/openneuro-ds003638.yaml:5:  id: ds003638
./papers/match/openneuro-ds003638.yaml:17:  reason: The paper names OpenNeuro:ds003638 and no other dataset.
./papers/datasets/cavanagh-2021.yaml:7:  id: ds003638
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp/x/word/media/image2.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp/x/word/media/image3.png"
}
```

Result: no output.

## Prompt

[Image: original 3797x1305, displayed at 2000x687. Multiply coordinates by 1.90 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp/x/word/media/image4.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd  sed -n 26860,26900p targets/openneuro.json | cut -c1-2500; cat papers/match/openneuro-ds003638.yaml; sed -n 6165,6185p papers/manifest.yaml
```

```
"pmid": "38849418",
     "pmcid": "PMC11161471"
    }
   ],
   "catalystneuro": []
  },
  {
   "id": "ds003638",
   "name": "EEG: Electrophysiological biomarkers of behavioral dimensions \nfrom cross-species paradigms",
   "url": "https://openneuro.org/datasets/ds003638/versions/1.0.0",
   "doi": "10.18112/openneuro.ds003638.v1.0.0",
   "published_version": "1.0.0",
   "git_commit": "cb3e903e3c5ee7d36088cb3474edfa9f3a48b71d",
   "versions": 1,
   "latest": true,
   "published": "2021-08-25",
   "license": "CC0",
   "bids_version": "1.1.1",
   "modalities": [
    "eeg"
[... 59 more lines not kept]
```

**Agent**

That note only gives the figure's scaling. I have everything I need, so I'm writing the file.

**Agent calls Bash**

```bash
cd  cat > claims/cavanagh-2021.yaml <<'E'
# Claims for Cavanagh et al. (2021), Translational Psychiatry, on OpenNeuro ds003638.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-30,
# protocol as stated in docs/protocol.md.
#
# Text read: the version of record as served by PubMed Central (PMC8448772, open access JATS), main
# text with Methods and Tables 1 to 3, and the Supplemental Material (MOESM1, a .docx), with its
# Figures S2 to S4. The main text's figures were not at hand (no PDF); their legends were read. The
# quotes of the claims whose source begins with "Supplement" are in the .docx, so tools/claims_check.py
# finds them only when it is also given the text extracted from that file.
#
# Code: the paper says "All data and Matlab codes are available on Openneuro.org, accession
# #ds003638". It names no other repository. The code is thus among the dataset's own files, which a
# reader does not open, so IT WAS NOT READ. Details called open below are open in the paper's text and
# supplement; the deposited Matlab code may settle them. The author should look there first (author,
# step 1.6; the order of sources is in reader, step 2).
#
# Data the paper used.
# Humans: 57 healthy adults recruited (18 to 35 years), 55 with behaviour and EEG on three tasks.
#   BioSemi Active Two, 64 scalp leads, 4 EOG, nose and two mastoids, 512 Hz, CMS/DRL reference.
#   PRBT (progressive ratio breakpoint task): joystick rotations for points, 5, 15, 35, 70, 120 and
#     so on per level; EEG n = 52 (24 M, 28 F).
#   PLT (probabilistic learning task): three blocks of 80 trials, one stimulus pair each, target and
#     nontarget rewarded at 80/20, 70/30 and 60/40; reward EEG n = 18 (7 M, 11 F); punishment EEG
#     n = 32 (16 M, 16 F).
#   5C-CPT (five-choice continuous performance task): 216 trials, 90 target and 18 nontarget in each
#     of the easy (100 ms) and hard (10 ms, then a 90 ms mask) conditions; EEG n = 55 (26 M, 29 F).
# Mice: 12 male and 12 female C57BL/6J, dura leads over medial prefrontal (AP +2.80, ML 0.00) and
#   posterior parietal cortex (AP -1.46, ML +1.00), 1000 Hz, the same three tasks on a touchscreen;
#   EEG n = 20 (PRBT), 13 (PLT reward), 11 (5C-CPT). A second cohort of 12 mice did a 100/50 PLT.
# The archive lists ds003638 as EEG of 57 subjects, which is the number of humans recruited. Claims on
# mice are kept here all the same; whether their data are deposited is the author's to find.
#
# SHARED EEG METHOD, from Methods, "Human electrophysiological recording and preprocessing" and
# "Human and mouse EEG processing". The criteria refer to it by this name.
#   Preprocessing (human): epochs around the imperative stimuli; average reference; bad channels
#   interpolated and bad epochs rejected by FASTER and EEGLAB's pop_rejchan; blinks removed by ICA.
#   Time-frequency: single-trial convolution with complex Morlet wavelets, 50 logarithmically spaced
#   frequencies from 1 to 50 Hz, Gaussian width sigma from 3/(2 pi f) to 10/(2 pi f) as frequency
#   increases; power from the analytic signal; epochs then cut to -500 to +1000 ms (cues) or -1000 to
#   +500 ms (responses). Power is averaged over trials, then put in dB, 10*log10(power/baseline).
#   Baseline -300 to -200 ms before the task-specific stimuli; for response-locked mouse 5C-CPT
#   trials -800 to -700 ms before the response; for the PRBT the entire duration of all epochs.
#   The measure is the mean dB in the time-frequency region of interest (tf-ROI) of Table 3.
#
# OPEN DETAILS of the shared method, each with the readings the text allows. Where a criterion lists
# them, each reading is run, and the outcome is the one they all give (reader, step 3).
#   E1 artifact thresholds. No threshold for FASTER or pop_rejchan is given, nor how their
#      "conjunction" is formed, nor how ICA components are chosen. Readings: with the tools' default
#      thresholds, (a) a channel is bad when either method flags it, (b) when both do. Blink
#      components are those that match the recorded vertical EOG; the rule for this is an assumption.
#      If the deposited data are already preprocessed, E1 does not arise.
#   E2 baseline event. For epochs locked to feedback or to a response, "before all task-specific
#      stimuli" can be (a) -300 to -200 ms before the imperative (choice or target) stimulus of the
#      same trial, or (b) -300 to -200 ms before the event the epoch is locked to.
#   E3 baseline average. (a) each condition's own trials, (b) all the conditions' trials together.
#      For the PRBT the Figure 2 legend says the baseline was spread across all trials, which is (b).
#   E4 edges of the tf-ROI. The band edges are not on the frequency grid. (a) the grid frequencies
#      inside the band, (b) from the grid frequency nearest the lower edge to the one nearest the upper.
#   E5 growth of the wavelet width from 3 to 10 cycles, (a) in logarithmic steps, (b) in linear steps.
#   E6 sums of squares. The sex groups are unequal and the type is not given. (a) type III, (b) type II.
#
# INCONSISTENCIES IN THE PAPER that bear on the claims.
#   - PRBT direction. The Results report late > early alpha; the Predictions, the Figure 2 legend
#     ("negative" in early trials) and Figure S2 (last minus first, mostly positive) agree. The
#     Abstract and Discussion speak of a decrease or decline in alpha, and the Table 3 note says early
#     > late. The claims follow the Results.
#   - Table 1 gives df 1,51 for the human 5C-CPT, where 55 subjects in two groups give 1,53.
#   - The mouse PLT accuracy test has 13 df (14 mice), while 13 mice are in the EEG analysis.
#   - The mouse PRBT correlation is printed as rho(22), while 20 mice are in the EEG analysis.
#   - Table 2 is titled 2 (sex) * 2 (condition), but the PLT had three probability blocks.
#   - Figure S3G and S3H label the taller human bar high probability, against the text, Table S2 and
#     the low minus high map of S3E. The claims follow the text.
schema_version: 2
paper: doi:10.1038/s41398-021-01562-w
claims:
- id: prbt-human-breakpoint
  statement: In humans the mean breakpoint on the progressive ratio task was around 7.
  source: Results, Outcomes PRBT, paragraph 1; Figure 2C
  quote: In humans, the breakpoint was around 7
  expected:
    quantity: mean human breakpoint
    value: 7
    tolerance: 0.7
    unit: levels completed
  criterion: >-
    The breakpoint is the largest number of levels completed before the end of the task (Methods,
    Progressive ratio breakpoint task). The value is the mean over subjects, as the bars of Figure 2C
    are (legend). The sample is not stated. Readings are (a) all subjects with PRBT behaviour,
    (b) the subjects kept for the PRBT EEG analysis (52 in the paper).
- id: prbt-mouse-breakpoint
  statement: In mice the breakpoint on the progressive ratio task was around 4.
  source: Results, Outcomes PRBT, paragraph 1; Figure 2D
  quote: In mice, the breakpoint was around 4
  expected:
    quantity: mouse breakpoint
    value: 4
    tolerance: 0.4
    unit: touches per reward
  criterion: >-
    The breakpoint is the last ratio completed at the end of the 1 h session, with the ratio stepping
    up every three trials, 1, 2, 4, 7 and so on (Methods, Mouse PRBT). Readings are (a) the mean over
    mice (the bars of Figure 2D are means), (b) the most common value, since the Results say most
    mice stopped at four.
- id: prbt-behavior-no-sex-difference
  statement: Neither humans nor mice showed a sex difference in the number of trials completed or in
    the breakpoint.
  source: Results, Outcomes PRBT, paragraph 1; Figure 2C and 2D
  quote: There were no sex differences in either the number of trials completed or the breakpoint
    (human t’s < 1, mouse t’s < 1.52)
  criterion: >-
    A claim of absence, judged on the paper's test, a two-tailed t test of males against females
    (Results; Methods, Statistical analysis) at p < 0.05, for each species, on the breakpoint and on
    the number of trials completed. Reproduced when none is significant in either species, not
    reproduced when any is. If only one species is in the dataset, the outcome is given for that
    species and the notes say so. Pooled or unequal variances are not stated; the pooled test is the
    main one and Welch's is shown as a variant. Give the t values.
- id: prbt-human-alpha-late-early
  statement: In humans, posterior alpha power during the progressive ratio task was higher at the end
    of the task than at the start.
  source: Results, Outcomes PRBT, paragraph 1; Table 1; Table 3; Figure 2E and 2G
  quote: Both the humans and mice had a significant late > early alpha power contrast
  statistics:
  - about: main effect of time in the sex by time ANOVA
    test: ANOVA
    statistic: F(1,50) = 36.40, partial eta squared 0.42
    p: 0.001
    p_relation: "<"
    n: 52 humans (24 M, 28 F)
  - about: simple effect, early against late
    test: paired t test
    statistic: t(51) = 6.14, d = 0.92
    p: 0.001
    p_relation: "<"
    n: 52 humans
  criterion: >-
    Shared EEG method (opening comment). Electrode POz, 8 to 12 Hz, 0 to 200 ms after markers placed
    every second; the first 50 s against the last 50 s of the task, 1 s epochs averaged within each
    (Results, Predictions PRBT; Methods, Statistical analysis; Figure 2 legend; Table 3). Baseline is
    the entire duration of all epochs, common to both conditions. Reproduced when late exceeds early
    with p < 0.05 both in a two-tailed paired t test and for the main effect of time in a sex by time
    ANOVA. Partially reproduced when only one of the two is significant with late above early. Not
    reproduced otherwise, including a significant early > late difference, which would match the
    wording of the Discussion and of the Table 3 note and is to be reported as such. Open details are
    E1, E4, E5 and E6, and which markers are used, where the readings are (a) the 1 s markers in the
    recording, if any, (b) markers placed every second from the first to the last task event.
- id: prbt-mouse-alpha-late-early
  statement: In mice, posterior alpha power during the progressive ratio task was higher for the last
    than for the first rewarded responses.
  source: Results, Outcomes PRBT, paragraph 1; Table 1; Table 3; Figure 2F and 2H
  quote: Both the humans and mice had a significant late > early alpha power contrast
  statistics:
  - about: main effect of time in the sex by time ANOVA
    test: ANOVA
    statistic: F(1,18) = 4.44, partial eta squared 0.20
    p: 0.049
    n: 20 mice (11 M, 9 F)
  - about: simple effect, early against late
    test: paired t test
    statistic: t(19) = 2.15, d = 0.66
    p: 0.04
    n: 20 mice
  criterion: >-
    Shared EEG method (opening comment). Posterior lead, 8 to 12 Hz, 0 to 200 ms after the rewarded
    response; the first five against the last five rewarded responses (Results, Predictions PRBT;
    Methods, Statistical analysis; Table 3). Baseline is the entire duration of all epochs. Reproduced
    when late exceeds early with p < 0.05 both in a two-tailed paired t test and for the main effect of
    time in a sex by time ANOVA; partially reproduced when only one is significant with late above
    early; not reproduced otherwise. Open details are E4, E5 and E6, and any artifact rejection for
    mice, which the paper does not describe.
- id: prbt-alpha-no-sex-effect
  statement: Sex had no main effect on posterior alpha power in the progressive ratio task, and did
    not interact with time, in either species.
  source: Results, Outcomes PRBT, paragraph 1; Table 1
  quote: There were no main or interactive effects with sex for either species.
  statistics:
  - about: humans, main effect of sex
    test: ANOVA
    statistic: F(1,50) = 0.45, partial eta squared 0.00
    p: 0.50
    n: 52 humans (24 M, 28 F)
  - about: humans, time by sex
    test: ANOVA
    statistic: F(1,50) = 0.02, partial eta squared 0.00
    p: 0.90
    n: 52 humans (24 M, 28 F)
  - about: mice, main effect of sex
    test: ANOVA
    statistic: F(1,18) = 1.13, partial eta squared 0.06
    p: 0.30
    n: 20 mice (11 M, 9 F)
  - about: mice, time by sex
    test: ANOVA
    statistic: F(1,18) = 4.16, partial eta squared 0.19
    p: 0.06
    n: 20 mice (11 M, 9 F)
  criterion: >-
    A claim of absence, judged on the paper's test, the sex by time ANOVA of the alpha measure of
    prbt-human-alpha-late-early and prbt-mouse-alpha-late-early (Table 1), at p < 0.05. Reproduced when
    neither the main effect of sex nor the interaction is significant in either species, not
    reproduced when any is. If only one species is in the dataset, the outcome is given for that
    species and the notes say so. Give F and partial eta squared.
  depends_on:
  - prbt-human-alpha-late-early
  - prbt-mouse-alpha-late-early
- id: prbt-human-alpha-breakpoint-correlation
  statement: In humans, the change in posterior alpha power (last minus first) correlated negatively
    with the breakpoint.
  source: Results, Outcomes PRBT, paragraph 2; Supplemental Figure S2
  quote: This alpha difference (last minus first) was proposed to scale with greater motivation loss,
    and it was indeed negatively correlated with the breakpoint in humans
  statistics:
  - test: correlation (rho)
    statistic: rho(52) = -0.28
    p: 0.046
    n: 52 humans
  criterion: >-
    Spearman's correlation (the paper prints rho) over subjects between the alpha difference, last
    minus first, of prbt-human-alpha-late-early and the breakpoint of prbt-human-breakpoint.
    Reproduced when rho is negative with two-tailed p < 0.05; partially reproduced when rho is
    negative, with p of 0.05 or more, and within 0.1 of -0.28; not reproduced otherwise. The margin of
    0.1 is the registry's, as the paper gives no interval. Figure S2 prints p = 0.045.
  depends_on:
  - prbt-human-alpha-late-early
- id: prbt-human-time-breakpoint-no-correlation
  statement: In humans, the time spent on the progressive ratio task did not correlate with the
    breakpoint.
  source: Results, Outcomes PRBT, paragraph 2
  quote: time-on-task, as measured by the number of seconds on the PRBT did not correlate with
    breakpoint (rho(52) = −0.15, p = 0.30)
  statistics:
  - test: correlation (rho)
    statistic: rho(52) = -0.15
    p: 0.30
    n: 52 humans
  criterion: >-
    A claim of absence, judged on the paper's test, Spearman's correlation over subjects between the
    number of seconds on the task and the breakpoint, in the subjects of the PRBT EEG analysis, at
    two-tailed p < 0.05. Reproduced when it is not significant, not reproduced when it is. Give rho.
    Seconds on the task run from the start of the test session to its end; the paper does not say
    whether the reward screens are counted, so the variant without them is shown.
- id: prbt-human-regression-breakpoint-not-time
  statement: In a stepwise regression, seconds on the task did not predict the human alpha difference,
    while adding the breakpoint significantly improved the model.
  source: Results, Outcomes PRBT, paragraph 2
  quote: seconds did not correlate with the alpha difference ( F < 1), yet the addition of the
    breakpoint in the next level led to a significant F change
  statistics:
  - about: F change on adding the breakpoint
    test: stepwise regression
    statistic: F(2,49) = 4.03, R2 change 0.10
    p: 0.02
    n: 52 humans
  criterion: >-
    Linear regression over subjects of the alpha difference (last minus first) on seconds on the task
    (step 1), then on seconds and breakpoint (step 2), as the Results describe. The printed df (2,49)
    are those of the whole two-predictor model, while an F change for one added predictor has df
    (1,49), so the readings of the second test are (a) the F change of step 2, (b) the F of the whole
    step 2 model. Reproduced when step 1 has p of 0.05 or more and, under one reading, the second test
    has p < 0.05; partially reproduced when only one of the two parts holds; not reproduced when
    neither does. Give the R2 change.
  depends_on:
  - prbt-human-alpha-late-early
- id: prbt-mouse-alpha-epochs-no-correlation
  statement: In mice, alpha power was not related to the number of epochs completed.
  source: Results, Outcomes PRBT, paragraph 2
  quote: In mice, there was no relationship between alpha power and the number of epochs completed
    (rho(22) = −0.09, p = 0.70)
  statistics:
  - test: correlation (rho)
    statistic: rho(22) = -0.09
    p: 0.70
  criterion: >-
    A claim of absence, judged on the paper's test, Spearman's correlation over mice between the alpha
    difference (last minus first) and the number of epochs (rewarded responses) completed, at
    two-tailed p < 0.05. Reproduced when it is not significant, not reproduced when it is. The text
    says "alpha power"; the difference is taken because the paragraph is about it. Give rho.
  depends_on:
  - prbt-mouse-alpha-late-early
- id: prbt-mouse-alpha-breakpoint-groups
  statement: Mice with a breakpoint of four had a higher alpha power than mice with a breakpoint of
    seven, but not significantly so.
  source: Results, Outcomes PRBT, paragraph 2
  quote: the mice with a breakpoint of “four” had a nonsignificantly higher alpha power than those with
    a breakpoint of “seven” ( t (18) = 1.21, p = 0.24)
  statistics:
  - test: t test between groups
    statistic: t(18) = 1.21
    p: 0.24
    n: 20 mice
  criterion: >-
    Two-tailed t test between mice with a breakpoint of four and of seven on the alpha difference (last
    minus first). Reproduced when the mean is higher at four and p is 0.05 or more; partially
    reproduced when p is 0.05 or more with the mean not higher at four; not reproduced when p < 0.05.
  depends_on:
  - prbt-mouse-alpha-late-early
- id: plt-human-accuracy-above-chance
  statement: Human accuracy on the probabilistic learning task was greater than chance.
  source: Results, Outcomes PLT, paragraph 1; Table 2; Figure 3C
  quote: For humans, overall PLT accuracy was greater than chance, with no difference between the sexes
  statistics:
  - about: accuracy, the effect Table 2 heads "Main, probability"
    test: ANOVA
    statistic: F(1,51) = 54.40, partial eta squared 0.52
    p: 0.001
    p_relation: "<"
  criterion: >-
    Accuracy is the number of selections of the target stimulus over the three blocks of 80 trials
    (Methods, Probabilistic learning task), as a fraction of trials; chance is 50%, two stimuli per
    trial. A two-tailed one-sample t test of accuracy over subjects against 50%, the test the paper
    prints for the mice. Reproduced when the mean is above 50% with p < 0.05. The paper does not say
    how its F(1,51) tests chance. It can be (a) the test of the mean against chance with sex as a
    factor, or (b) an effect of probability between two conditions, which the three blocks do not fit
    as described. Reading (a) and the first against the last probability level (80/20 against 60/40) are
    both shown for comparison with 54.40, and do not decide the outcome. The denominator can be all 240 trials
    or the trials with a response; both are run.
- id: plt-human-accuracy-no-sex-difference
  statement: Human accuracy on the probabilistic learning task did not differ between the sexes.
  source: Results, Outcomes PLT, paragraph 1; Table 2; Figure 3C
  quote: For humans, overall PLT accuracy was greater than chance, with no difference between the sexes
  statistics:
  - about: main effect of sex
    test: ANOVA
    statistic: F(1,51) = 0.87, partial eta squared 0.02
    p: 0.36
  - about: probability by sex
    test: ANOVA
    statistic: F(1,51) = 0.60, partial eta squared 0.01
    p: 0.44
  criterion: >-
    A claim of absence, judged on the main effect of sex on the accuracy of
    plt-human-accuracy-above-chance (Table 2), at p < 0.05. For one overall accuracy per subject this
    is the one-way comparison of males and females. Reproduced when it is not significant, not
    reproduced when it is. The interaction is reported for the levels of probability but does not
    decide, because the paper does not say which two conditions it used.
- id: plt-mouse-accuracy-chance
  statement: The accuracy of all mice on the probabilistic learning task did not differ from chance.
  source: Results, Outcomes PLT, paragraph 1; Table 2; Figure 3D
  quote: For mice, overall accuracy did not differ from chance.
  statistics:
  - about: accuracy, the effect Table 2 heads "Main, probability"
    test: ANOVA
    statistic: F(1,18) = 0.02, partial eta squared 0.00
    p: 0.90
  criterion: >-
    A claim of absence, judged with a two-tailed one-sample t test of accuracy over mice against 50% at
    p < 0.05, the test the paper prints for the subset of mice in the EEG analysis. Sessions are
    concatenated within a mouse (Methods, Statistical analysis). Reproduced when it is not
    significant, not reproduced when it is. That the paper used this test on all mice is an assumption,
    as only Table 2's F(1,18) is given.
- id: plt-mouse-eeg-cohort-above-chance
  statement: The mice kept for the probabilistic learning EEG analysis performed above chance.
  source: Results, Outcomes PLT, paragraph 1
  quote: the accuracy of the cohort used in EEG analysis was significantly higher than chance ( t (13) =
    2.26, p = 0.04, d = 0.60), with no difference between sexes ( t < 1)
  statistics:
  - test: one-sample t test against chance
    statistic: t(13) = 2.26, d = 0.60
    p: 0.04
  criterion: >-
    A two-tailed one-sample t test of accuracy against 50% over the mice with at least 30 epochs of both
    high and low probability rewards (Methods, Statistical analysis). Reproduced when the mean is above
    50% with p < 0.05. A t test between the sexes is reported as well.
- id: plt-human-delta-low-high
  statement: In humans, frontal delta power after rewards was greater for low probability than for high
    probability rewards.
  source: Results, Outcomes PLT, paragraph 1; Table 1; Table 3; Figure 3E and 3G
  quote: Both the humans and mice had a significant low > high probability delta-band contrast
  statistics:
  - about: main effect of probability in the sex by probability ANOVA
    test: ANOVA
    statistic: F(1,16) = 6.67, partial eta squared 0.29
    p: 0.02
    n: 18 humans (7 M, 11 F)
  - about: simple effect, low against high probability
    test: paired t test
    statistic: t(17) = 2.44, d = 0.56
    p: 0.03
    n: 18 humans
  criterion: >-
    Shared EEG method (opening comment). Epochs locked to rewarding ("correct") feedback at FCz, 1.3 to
    2 Hz, 250 to 550 ms after feedback. High probability is a target response followed by reward, low
    probability a nontarget response followed by reward (Results, Predictions PLT; Table 3). Subjects
    need at least 20 epochs of each type (Methods, Statistical analysis). Reproduced when low exceeds
    high with p < 0.05 both in a two-tailed paired t test and for the main effect of probability in a
    sex by probability ANOVA; partially reproduced when only one is significant with low above high;
    not reproduced otherwise. Open details are E1 to E6. The number of subjects kept is compared with
    18. No matching of the two trial counts is mentioned, so none is done.
- id: plt-human-delta-sex-effect
  statement: In humans, reward-locked frontal delta power was greater in males than in females, with no
    interaction with probability.
  source: Results, Outcomes PLT, paragraph 1; Table 1
  quote: with a significant main effect of sex in humans (males > female)
  statistics:
  - about: main effect of sex
    test: ANOVA
    statistic: F(1,16) = 9.25, partial eta squared 0.37
    p: 0.01
    p_relation: "<"
    n: 18 humans (7 M, 11 F)
  - about: probability by sex
    test: ANOVA
    statistic: F(1,16) = 0.89, partial eta squared 0.05
    p: 0.34
    n: 18 humans (7 M, 11 F)
  criterion: >-
    The sex by probability ANOVA of the delta measure and subjects of plt-human-delta-low-high (Table
    1). Reproduced when the main effect of sex has p < 0.05 with males higher and the interaction has p
    of 0.05 or more; partially reproduced when the main effect holds with a significant interaction;
    not reproduced otherwise.
  depends_on:
  - plt-human-delta-low-high
- id: plt-mouse-delta-low-high
  statement: In mice, frontal delta power after rewards was greater for low probability than for high
    probability rewards, by 0.65 dB on average.
  source: Results, Outcomes PLT, paragraphs 1 and 2; Table 1; Table 3; Figure 3F and 3H
  quote: Both the humans and mice had a significant low > high probability delta-band contrast ... first
    cohort. mean difference = 0.65 dB, CI = 0.14, 1.15
  statistics:
  - about: main effect of probability in the sex by probability ANOVA
    test: ANOVA
    statistic: F(1,11) = 7.01, partial eta squared 0.39
    p: 0.02
    n: 13 mice (5 M, 8 F)
  - about: simple effect, low against high probability
    test: paired t test
    statistic: t(12) = 2.78, d = 0.40
    p: 0.02
    n: 13 mice
  - about: mean difference, low minus high
    ci:
      low: 0.14
      high: 1.15
      unit: dB
    n: 13 mice
  expected:
    quantity: mean delta power difference, low minus high probability (tolerance from the paper's CI)
    value: 0.65
    tolerance: 0.51
    unit: dB
  criterion: >-
    Shared EEG method (opening comment). Epochs locked to rewarded responses (the tone, magazine light
    and reward) at the frontal lead, 1 to 1.4 Hz, 250 to 550 ms, low probability (nontarget response
    rewarded) against high (target response rewarded) (Results, Predictions PLT; Table 3). Sessions are
    concatenated within a mouse, and mice need at least 30 epochs of each type (Methods, Statistical
    analysis). Reproduced when low exceeds high with p < 0.05 in a two-tailed paired t test and the
    mean difference is within tolerance; partially reproduced when only the test holds; not
    reproduced otherwise. The ANOVA is reported. Open details are E2 to E6, and any artifact rejection
    for mice, which the paper does not describe.
- id: plt-mouse-delta-no-sex-effect
  statement: In mice, reward-locked frontal delta power showed no main effect of sex and no interaction
    of sex with probability.
  source: Table 1, PLT, Mouse
  inferred: Numbers from Table 1. The Results name a main effect of sex in humans only; no sentence
    states its absence in mice.
  statistics:
  - about: main effect of sex
    test: ANOVA
    statistic: F(1,11) = 0.74, partial eta squared 0.06
    p: 0.41
    n: 13 mice (5 M, 8 F)
  - about: probability by sex
    test: ANOVA
    statistic: F(1,11) = 0.05, partial eta squared 0.01
    p: 0.83
    n: 13 mice (5 M, 8 F)
  criterion: >-
    A claim of absence, judged on the paper's test, the sex by probability ANOVA of the delta measure of
    plt-mouse-delta-low-high (Table 1), at p < 0.05. Reproduced when neither effect is significant, not
    reproduced when either is.
  depends_on:
  - plt-mouse-delta-low-high
- id: plt-mouse-cohort2-accuracy
  statement: A second cohort of 12 mice, trained on one stimulus pair rewarded at 100% and 50%, chose
    the better option about 80% of the time, well above chance.
  source: Results, Outcomes PLT, paragraph 2; Figure 3I
  quote: All mice performed at around 80% accuracy
  statistics:
  - test: one-sample t test against chance
    statistic: t(11) = 20.90, d = 6.03
    p: 0.001
    p_relation: "<"
    n: 12 mice (6 M, 6 F)
  expected:
    quantity: mean accuracy of the second cohort
    value: 80
    tolerance: 8
    unit: percent
  criterion: >-
    Accuracy is the share of trials on which the always rewarded option was chosen (Results).
    Reproduced when the mean is within tolerance and above 50% with p < 0.05 in a two-tailed one-sample
    t test over mice.
- id: plt-mouse-cohort2-delta-same-size
  statement: In the second cohort of mice the low minus high probability delta difference was not
    significant, but its mean was the same as in the first cohort, 0.65 dB.
  source: Results, Outcomes PLT, paragraph 2; Figure 3J and 3K
  quote: Although this cohort did not reveal a significant statistical differentiation between conditions
    ( t (11) = 0.89, p = 0.39, d = 0.18) ... second cohort mean difference = 0.65 dB, CI = −0.97, 2.27
  statistics:
  - about: low against high probability
    test: t test
    statistic: t(11) = 0.89, d = 0.18
    p: 0.39
    n: 12 mice (6 M, 6 F)
  - about: mean difference, low minus high
    ci:
      low: -0.97
      high: 2.27
      unit: dB
    n: 12 mice (6 M, 6 F)
  expected:
    quantity: mean delta power difference, low minus high probability (tolerance from the paper's CI)
    value: 0.65
    tolerance: 1.62
    unit: dB
  criterion: >-
    The measure of plt-mouse-delta-low-high in the same tf-ROI, on rewards to the 50% option (low)
    against the 100% option (high). Reproduced when the mean difference is positive and within
    tolerance and the two-tailed paired t test has p of 0.05 or more; partially reproduced when the
    difference is positive and within tolerance but significant; not reproduced otherwise.
- id: cpt-human-hit-rate-lower-hard
  statement: In humans, masking the stimuli (hard condition) lowered the hit rate.
  source: Results, Outcomes 5C-CPT; Table 2
  quote: In humans, the difficulty manipulation (masking), caused a significantly lower hit rate, longer
    RTs, and lower d prime
  statistics:
  - about: main effect of difficulty
    test: ANOVA
    statistic: F(1,53) = 23.07, partial eta squared 0.31
    p: 0.001
    p_relation: "<"
  criterion: >-
    Hit rate per subject and difficulty, over the 90 target trials of each (Methods, 5C-CPT), in a sex
    by difficulty ANOVA (Table 2). Reproduced when the main effect of difficulty has p < 0.05 with the
    hit rate lower in hard. A hit can be (a) a response in the circle's direction within the 1 s
    window, as the instruction says, or (b) any response to a target; both are run. Open detail E6.
- id: cpt-human-rt-longer-hard
  statement: In humans, hit reaction times were longer in the hard than in the easy condition.
  source: Results, Outcomes 5C-CPT; Table 2
  quote: In humans, the difficulty manipulation (masking), caused a significantly lower hit rate, longer
    RTs, and lower d prime
  statistics:
  - about: main effect of difficulty
    test: ANOVA
    statistic: F(1,53) = 146.59, partial eta squared 0.73
    p: 0.001
    p_relation: "<"
  criterion: >-
    Reaction time on hits, per subject and difficulty, in a sex by difficulty ANOVA (Table 2).
    Reproduced when the main effect of difficulty has p < 0.05 with longer times in hard. The summary
    over trials is not stated; the readings are (a) the mean, (b) the median. Open detail E6.
- id: cpt-human-dprime-lower-hard
  statement: In humans, d prime was lower in the hard than in the easy condition.
  source: Results, Outcomes 5C-CPT; Table 2; Figure 4B
  quote: In humans, the difficulty manipulation (masking), caused a significantly lower hit rate, longer
    RTs, and lower d prime
  statistics:
  - about: main effect of difficulty
    test: ANOVA
    statistic: F(1,53) = 28.78, partial eta squared 0.36
    p: 0.001
    p_relation: "<"
  criterion: >-
    d prime per subject and difficulty, z(hit rate) minus z(false alarm rate), with false alarms the
    responses on the 18 nontarget trials of each difficulty, in a sex by difficulty ANOVA (Methods,
    5C-CPT; Table 2). Reproduced when the main effect of difficulty has p < 0.05 with d prime lower in
    hard. The paper gives no formula, the one here being the standard one, and does not say how rates of
    0 and 1 are treated. The readings are (a) 0.5 added to counts and 1 to trial numbers in every cell,
    (b) only rates of 0 and 1 replaced, by 1/(2N) and 1 - 1/(2N). Open detail E6.
- id: cpt-human-fa-bias-unchanged
  statement: In humans, difficulty changed neither the false alarm rate nor the response bias.
  source: Results, Outcomes 5C-CPT; Table 2; Figure 4B
  quote: indicative of worse attention but no change to false alarms (response inhibition) or,
    importantly, bias of responding
  statistics:
  - about: false alarm rate, main effect of difficulty
    test: ANOVA
    statistic: F(1,53) = 2.01, partial eta squared 0.04
    p: 0.16
  - about: bias, main effect of difficulty
    test: ANOVA
    statistic: F(1,53) = 1.33, partial eta squared 0.03
    p: 0.25
  criterion: >-
    A claim of absence, judged on the paper's test, the main effect of difficulty in a sex by difficulty
    ANOVA (Table 2) at p < 0.05, on the false alarm rate and on the bias. Reproduced when neither is
    significant, partially reproduced when one is, not reproduced when both are. The paper gives no
    formula for the bias. The main measure is the criterion c, -(z(hit rate) + z(false alarm rate))/2,
    the companion of d prime (an assumption); ln beta is shown as a variant. Rates of 0 and 1 are
    treated as in cpt-human-dprime-lower-hard. Give the effect sizes.
- id: cpt-human-behavior-no-sex-effect
  statement: In humans, sex had no main effect on 5C-CPT performance and did not interact with difficulty.
  source: Results, Outcomes 5C-CPT; Table 2
  quote: There were no main or interactive effects with sex, (Table 2 ).
  statistics:
  - about: hit rate, main effect of sex
    test: ANOVA
    statistic: F(1,53) = 1.41
    p: 0.24
  - about: hit rate, difficulty by sex
    test: ANOVA
    statistic: F(1,53) = 0.28
    p: 0.60
  - about: false alarm rate, main effect of sex
    test: ANOVA
    statistic: F(1,53) = 0.97
    p: 0.33
  - about: false alarm rate, difficulty by sex
    test: ANOVA
    statistic: F(1,53) = 0.46
    p: 0.50
  - about: d prime, main effect of sex
    test: ANOVA
    statistic: F(1,53) = 3.27
    p: 0.08
  - about: d prime, difficulty by sex
    test: ANOVA
    statistic: F(1,53) = 0.52
    p: 0.47
  - about: bias, main effect of sex
    test: ANOVA
    statistic: F(1,53) = 1.72
    p: 0.20
  - about: bias, difficulty by sex
    test: ANOVA
    statistic: F(1,53) = 0.0
    p: 0.99
  - about: hit RT, main effect of sex
    test: ANOVA
    statistic: F(1,53) = 1.76
    p: 0.19
  - about: hit RT, difficulty by sex
    test: ANOVA
    statistic: F(1,53) = 2.80
    p: 0.10
  criterion: >-
    A claim of absence, judged on the paper's test, the sex by difficulty ANOVAs of Table 2 at p < 0.05,
    on the five measures of the other human 5C-CPT behaviour claims (hit rate, false alarm rate, d
    prime, bias, hit RT). Reproduced when none of the ten effects of sex is significant, not reproduced
    when any is. Give each F and p.
- id: cpt-mouse-behavior-difficulty
  statement: In mice, the hard condition gave faster hit reaction times but no change in performance
    (hit rate, false alarms, d prime, bias).
  source: Results, Outcomes 5C-CPT; Table 2; Figure 4D
  quote: In mice, the difficulty manipulation (stimulus duration), induced faster RTs but no changes to
    performance measures.
  statistics:
  - about: hit RT, main effect of difficulty
    test: ANOVA
    statistic: F(1,13) = 9.29, partial eta squared 0.38
    p: 0.008
  - about: hit rate, main effect of difficulty
    test: ANOVA
    statistic: F(1,13) = 0.58
    p: 0.46
  - about: false alarm rate, main effect of difficulty
    test: ANOVA
    statistic: F(1,13) = 4.33
    p: 0.06
  - about: d prime, main effect of difficulty
    test: ANOVA
    statistic: F(1,13) = 0.91
    p: 0.34
  - about: bias, main effect of difficulty
    test: ANOVA
    statistic: F(1,13) = 3.48
    p: 0.09
  criterion: >-
    Easy (3 s) against hard (1.5 s response window) trials over the ten recording sessions, concatenated
    within a mouse (Methods, Mouse 5C-CPT and Statistical analysis), in sex by difficulty ANOVAs (Table
    2), with the measures defined as for the humans. Reproduced when the main effect of difficulty has p
    < 0.05 for hit RT, with faster times in hard, and p of 0.05 or more for the other four measures;
    partially reproduced when the hit RT effect holds but another measure changes too; not reproduced
    otherwise.
- id: cpt-human-theta-target-nontarget
  statement: In humans, frontal theta power before the response was greater on target than on nontarget
    trials.
  source: Results, Outcomes 5C-CPT; Table 1; Figure 4E
  quote: In humans, there were significant main effects of preresponse theta power to response (target >
    nontarget) and difficulty (hard > easy)
  statistics:
  - about: main effect of response
    test: ANOVA
    statistic: F(1,51) = 82.41, partial eta squared 0.62
    p: 0.001
    p_relation: "<"
    n: 55 humans (26 M, 29 F)
  criterion: >-
    Shared EEG method (opening comment). FCz, 4 to 8 Hz, -500 to 0 ms before the response; hits on
    target trials and correct rejections on nontarget trials only, nontarget trials locked to the end of
    the response window (Results, Predictions 5C-CPT; Figure 4 legend; Table 3). Subjects need at least
    ten trials per condition (Methods, Statistical analysis). A sex by response by difficulty ANOVA
    (Table 1). Reproduced when the main effect of response has p < 0.05 with target above nontarget. The
    lock of nontarget trials is given as "the end of the delay period" and "the end of the temporal
    epoch". With the 1 s response window of the Methods the readings are (a) 1000 ms after stimulus
    onset, (b) 1000 ms after stimulus offset. Other open details are E1 to E6.
- id: cpt-human-theta-difficulty-main
  statement: In humans, preresponse frontal theta power was greater in the hard than in the easy
    condition, over both trial types.
  source: Results, Outcomes 5C-CPT; Table 1
  quote: In humans, there were significant main effects of preresponse theta power to response (target >
    nontarget) and difficulty (hard > easy)
  statistics:
  - about: main effect of difficulty
    test: ANOVA
    statistic: F(1,51) = 6.39, partial eta squared 0.11
    p: 0.02
    n: 55 humans (26 M, 29 F)
  criterion: >-
    The ANOVA, measure and readings of cpt-human-theta-target-nontarget. Reproduced when the main effect
    of difficulty has p < 0.05 with hard above easy.
  depends_on:
  - cpt-human-theta-target-nontarget
- id: cpt-human-theta-interaction
  statement: In humans, response and difficulty interacted, with preresponse theta highest for hard
    targets, then easy targets, then nontargets.
  source: Results, Outcomes 5C-CPT; Table 1
  quote: and an interaction (hard target > easy target > nontarget)
  statistics:
  - about: response by difficulty
    test: ANOVA
    statistic: F(1,51) = 9.22, partial eta squared 0.15
    p: 0.004
    n: 55 humans (26 M, 29 F)
  criterion: >-
    The ANOVA, measure and readings of cpt-human-theta-target-nontarget. Reproduced when the response by
    difficulty interaction has p < 0.05 and the means are ordered hard target, easy target, then both
    nontarget conditions; partially reproduced when only the interaction holds; not reproduced
    otherwise.
  depends_on:
  - cpt-human-theta-target-nontarget
- id: cpt-human-theta-hard-easy-hits
  statement: In humans, preresponse frontal theta power on hits was greater for hard than for easy
    targets.
  source: Results, Outcomes 5C-CPT; Table 3; Figure 4E and 4G
  quote: Preresponse theta was only modulated by difficulty in humans (hard target > easy target)
  statistics:
  - about: simple effect, hard against easy targets
    test: paired t test
    statistic: t(54) = 5.58, d = 1.06
    p: 0.001
    p_relation: "<"
    n: 55 humans (26 M, 29 F)
  criterion: >-
    Shared EEG method (opening comment). FCz, 4 to 8 Hz, -500 to 0 ms before the response, hits only,
    hard against easy, at least ten trials per condition (Results, Predictions 5C-CPT; Methods,
    Statistical analysis; Table 3). Reproduced when hard exceeds easy with p < 0.05 in a two-tailed
    paired t test over subjects. Open details are E1 to E5.
- id: cpt-mouse-theta-target-nontarget
  statement: In mice, frontal theta power before the response was greater on target than on nontarget
    trials.
  source: Results, Outcomes 5C-CPT; Table 1; Figure 4F
  quote: For mice, there was only a significant main effect of response (target > nontarget).
  statistics:
  - about: main effect of response
    test: ANOVA
    statistic: F(1,9) = 19.03, partial eta squared 0.68
    p: 0.001
    p_relation: "<"
    n: 11 mice (8 M, 3 F)
  criterion: >-
    Shared EEG method (opening comment). Frontal lead, 4 to 8 Hz, -500 to 0 ms before the response,
    baseline -800 to -700 ms before the response, hits and correct rejections only, the latter locked to
    the end of the delay period (Results, Predictions 5C-CPT; Table 3). Sessions are concatenated and
    mice need at least 30 epochs per condition (Methods, Statistical analysis). A sex by response by
    difficulty ANOVA. Reproduced when the main effect of response has p < 0.05 with target above
    nontarget. Open details are E3 to E6, and any artifact rejection for mice.
- id: cpt-mouse-theta-no-difficulty
  statement: In mice, preresponse frontal theta power on hits did not differ between hard and easy
    trials.
  source: Results, Outcomes 5C-CPT; Table 3; Table 1; Figure 4F and 4H
  quote: Preresponse theta was only modulated by difficulty in humans (hard target > easy target), while
    there was no effect in mice
  statistics:
  - about: simple effect, hard against easy targets
    test: paired t test
    statistic: t(10) = 0.68, d = 0.26
    p: 0.51
    n: 11 mice (8 M, 3 F)
  - about: main effect of difficulty
    test: ANOVA
    statistic: F(1,9) = 0.21, partial eta squared 0.02
    p: 0.66
    n: 11 mice (8 M, 3 F)
  - about: response by difficulty
    test: ANOVA
    statistic: F(1,9) = 0.47, partial eta squared 0.05
    p: 0.51
    n: 11 mice (8 M, 3 F)
  criterion: >-
    A claim of absence, judged on the paper's test, the two-tailed paired t test of hard against easy
    hits (Table 3) on the measure of cpt-mouse-theta-target-nontarget, at p < 0.05. Reproduced when it is
    not significant, not reproduced when it is. The ANOVA effects of difficulty are reported.
  depends_on:
  - cpt-mouse-theta-target-nontarget
- id: cpt-theta-no-sex-effect
  statement: Sex had no main or interactive effect on preresponse frontal theta power in either species.
  source: Results, Outcomes 5C-CPT; Table 1
  quote: There were no main or interactive effects with sex for either species (Tables 2 and 3 ).
  statistics:
  - about: humans, main effect of sex
    test: ANOVA
    statistic: F(1,51) = 0.63
    p: 0.43
  - about: humans, response by sex
    test: ANOVA
    statistic: F(1,51) = 0.73
    p: 0.38
  - about: humans, difficulty by sex
    test: ANOVA
    statistic: F(1,51) = 0.15
    p: 0.71
  - about: humans, three-way interaction
    test: ANOVA
    statistic: F(1,51) = 0.01
    p: 0.92
  - about: mice, main effect of sex
    test: ANOVA
    statistic: F(1,9) = 0.73
    p: 0.42
  - about: mice, response by sex
    test: ANOVA
    statistic: F(1,9) = 0.50
    p: 0.50
  - about: mice, difficulty by sex
    test: ANOVA
    statistic: F(1,9) = 0.23
    p: 0.64
  - about: mice, three-way interaction
    test: ANOVA
    statistic: F(1,9) = 0.01
    p: 0.91
  criterion: >-
    A claim of absence, judged on the paper's test, the sex by response by difficulty ANOVAs of
    cpt-human-theta-target-nontarget and cpt-mouse-theta-target-nontarget (Table 1) at p < 0.05.
    Reproduced when no effect involving sex is significant in either species, not reproduced when any
    is. If only one species is in the dataset, the outcome is given for that species and the notes say
    so.
  depends_on:
  - cpt-human-theta-target-nontarget
  - cpt-mouse-theta-target-nontarget
- id: plt-human-punishment-theta
  statement: In humans, frontal theta power after punishment was greater for low probability than for high
    probability punishments.
  source: Supplement, PLT Neural Signals, Punishment Theta Power, paragraph 1; Tables S1 and S2; Figure S3E
    and S3G
  quote: Only humans had a significant low > high probability theta-band contrast
  statistics:
  - about: main effect of probability in the sex by probability ANOVA
    test: ANOVA
    statistic: F(1,30) = 5.79, partial eta squared 0.16
    p: 0.02
    n: 32 humans (16 M, 16 F)
  - about: simple effect, low against high probability
    test: paired t test
    statistic: t(31) = 2.33, d = 0.35
    p: 0.03
    n: 32 humans
  criterion: >-
    Shared EEG method (opening comment). Epochs locked to "incorrect" feedback at FCz, 4 to 6.5 Hz, 450 to
    750 ms after feedback (Table S2). High probability is a nontarget response followed by punishment, low
    probability a target response followed by punishment (Supplement, Punishment Theta Power). Subjects
    need at least 20 epochs of each type (Methods, Statistical analysis). Reproduced when low exceeds high
    with p < 0.05 both in a two-tailed paired t test and for the main effect of probability in a sex by
    probability ANOVA; partially reproduced when only one is significant with low above high; not
    reproduced otherwise. Open details are E1 to E6. The number of subjects kept is compared with 32.
- id: plt-mouse-punishment-theta-absent
  statement: In mice, frontal theta power after punishment was not modulated by the probability of the
    punishment.
  source: Discussion, Reward learning PLT; Supplement, Tables S1 and S2 and Figure S3F and S3H
  quote: we also investigated punishment surprise-evoked theta power (Supplemental Figure S4 ). However,
    this response was not significantly modulated in mice.
  statistics:
  - about: main effect of probability in the sex by probability ANOVA
    test: ANOVA
    statistic: F(1,12) = 0.31, partial eta squared 0.03
    p: 0.59
    n: 14 mice (5 M, 9 F)
  - about: simple effect, low against high probability
    test: paired t test
    statistic: t(12) = 0.97, d = 0.17
    p: 0.36
  criterion: >-
    A claim of absence, judged on the paper's test, the two-tailed paired t test of low against high
    probability punishments (Table S2) at p < 0.05, on theta at the frontal lead, 4.5 to 7.5 Hz, 500 to
    800 ms after the punished response, in mice with at least 30 epochs of each type (Methods, Statistical
    analysis). Reproduced when it is not significant, not reproduced when it is. The ANOVA is reported.
    Open details are E2 to E6, and any artifact rejection for mice.
- id: plt-mouse-punishment-theta-sex
  statement: In mice, frontal theta power after punishment was greater in females than in males.
  source: Supplement, PLT Neural Signals, Punishment Theta Power, paragraph 1; Table S1; Figure S3H
  quote: There was a significant main effect of sex in mice on punishment trials (female > male).
  statistics:
  - about: main effect of sex
    test: ANOVA
    statistic: F(1,12) = 6.77, partial eta squared 0.36
    p: 0.02
    n: 14 mice (5 M, 9 F)
  criterion: >-
    The sex by probability ANOVA (Table S1) of the theta measure of plt-mouse-punishment-theta-absent.
    Reproduced when the main effect of sex has p < 0.05 with females higher.
  depends_on:
  - plt-mouse-punishment-theta-absent
- id: plt-mouse-accuracy-theta-correlation
  statement: In mice, the low minus high probability theta difference after punishment was larger in
    animals that performed the task more accurately.
  source: Supplement, PLT Neural Signals, Punishment Theta Power, last paragraph; Figure S4, right
  quote: the degree of learning on the task significantly correlated with the low > high probability
    theta-band contrast to punishments in mice
  statistics:
  - test: correlation (rho)
    statistic: rho = 0.69
    p: 0.008
  criterion: >-
    Spearman's correlation (Figure S4 prints rho) over mice between task accuracy and the theta difference
    of plt-mouse-punishment-theta-absent. Reproduced when rho is positive with two-tailed p < 0.05.
  depends_on:
  - plt-mouse-punishment-theta-absent
- id: plt-mouse-accuracy-delta-correlation
  statement: In mice, the low minus high probability delta difference after reward was also larger in more
    accurate animals, but the relationship was not significant.
  source: Supplement, PLT Neural Signals, Punishment Theta Power, last paragraph; Figure S4, left
  quote: This same relationship was present, but underpowered, for the low > high probability delta-band
    contrast to rewards.
  statistics:
  - test: correlation (rho)
    statistic: rho = 0.38
    p: 0.20
  criterion: >-
    Spearman's correlation (Figure S4 prints rho) over mice between task accuracy and the delta difference
    of plt-mouse-delta-low-high. Reproduced when rho is positive with two-tailed p of 0.05 or more;
    partially reproduced when rho is positive and significant; not reproduced when rho is zero or
    negative.
  depends_on:
  - plt-mouse-delta-low-high
- id: srt-mouse-hit-rate-duration
  statement: In pre-training on the five-choice serial reaction time task, mice had lower hit rates as the
    stimulus duration decreased, with no main effect of sex but a sex by duration interaction.
  source: Supplement, Results, Mouse 5CSRT Task Pre-Training; Figure S1
  quote: all mice showed reduced hit rate as stimulus duration decreased (e.g., 20, 10, 8, 4, & 2 sec) but
    groups did not significantly differ by sex
  statistics:
  - about: main effect of duration
    test: ANOVA
    statistic: F(5,120) = 77.75
    p: 0.01
  - about: main effect of sex
    test: ANOVA
    statistic: F(1,24) = 1.09
    p: 0.30
  - about: sex by duration
    test: ANOVA
    statistic: F(5,120) = 3.54
    p: 0.01
  criterion: >-
    A sex by stimulus duration ANOVA of the hit rate, repeated over the stages with durations of 20, 10, 8,
    4 and 2 s (Supplement). The printed df (5,120) imply six stages; the sixth can be the last stage of the
    supplement's Methods, 2 s with a variable ITI of 3 to 7 s. The readings are five stages and six.
    Reproduced when the main effect of duration has p < 0.05 with the hit rate falling as duration
    decreases, the main effect of sex has p of 0.05 or more, and the interaction has p < 0.05; partially
    reproduced when the duration effect holds but one of the other two does not; not reproduced otherwise.
E
python -I - <<'E'
import re
p='/tmp/claude-1001/supp/supp.txt';t=open(p).read()
t=re.sub(r'ADDIN CSL_CITATION .*?csl-citation\.json"\}','',t);open(p,'w').write(t)
E
python tools/claims_check.py claims/cavanagh-2021.yaml paper/*.txt
echo ---; python tools/claims_check.py claims/cavanagh-2021.yaml paper/*.txt $TMPDIR/supp/supp.txt
grep -nP '—|–|\brather\b' claims/cavanagh-2021.yaml; git status --short | head
```

Result: not kept, because it reads the paper's text.

**Agent**

One quote needs fixing: I swapped its colon for a full stop to avoid breaking YAML. A block scalar lets me restore the exact text.

**Agent calls Bash**

```bash
cd  python - <<'E'
p='claims/cavanagh-2021.yaml';s=open(p).read()
a="""  quote: Both the humans and mice had a significant low > high probability delta-band contrast ... first
    cohort. mean"""
assert s.count(a)==1
s=s.replace(a,"""  quote: >-
    Both the humans and mice had a significant low > high probability delta-band contrast ... first
    cohort: mean""")
open(p,'w').write(s)
E
python tools/claims_check.py claims/cavanagh-2021.yaml paper/*.txt
python tools/claims_check.py claims/cavanagh-2021.yaml paper/*.txt $TMPDIR/supp/supp.txt
python - <<'E'
import yaml
c=yaml.safe_load(open('claims/cavanagh-2021.yaml'))['claims'];ids={x['id'] for x in c}
print(len(c),*[(k,sum(k in x for x in c)) for k in('quote','inferred','statistics','criterion','expected')])
print([d for x in c for d in x.get('depends_on',[]) if d not in ids])
E
git status --short claims; rm -rf $TMPDIR/supp
```

Result: not kept, because it reads the paper's text.

**Agent**

`claims/cavanagh-2021.yaml` is written with 40 claims, but I did not read the paper's Matlab code. The paper says the code is only on OpenNeuro, inside ds003638, and I was told not to open that dataset's files. Some details listed as open below may be settled there, so the author should check it first.

**Text read**
- The version of record from PubMed Central (PMC8448772): main text, Methods and Tables 1 to 3.
- The Supplemental Material (a .docx), including Figures S2 to S4.
- There is no PDF, so for the main figures I read only the legends.

**Claims**

| | Count |
|---|---|
| Claims | 40 |
| With a quote | 39 (the other is marked `inferred`, from Table 1) |
| With statistics | 37 |
| With a criterion | 40 |
| With expected values | 5 |

- **Quote check:** given the main text plus text extracted from the .docx, the checker reports 0 problems. Given only `paper/*.txt`, it reports 5 quotes not found. All 5 come from the supplement, and the file's opening comment says so.
- **Mice:** the archive lists 57 subjects, which matches the number of humans recruited. The mouse claims are included, but their data may not be in the dataset.

**Details the paper leaves open, with the readings named**
- **Artifact rejection:** no thresholds are given, nor how FASTER and `pop_rejchan` are combined (either method flags a channel, or both do). The rule for picking blink components is left as an assumption.
- **Baseline event:** before the trial's imperative stimulus, or before the event the epoch is locked to.
- **Baseline average:** per condition, or across conditions.
- **Frequency band edges:** grid frequencies inside the band, or nearest to its edges.
- **Wavelet width:** grows in logarithmic or linear steps.
- **ANOVA with unequal sex groups:** type III or type II.
- **PRBT:**
  - 1 s markers: from the recording, or constructed.
  - Breakpoint: which subjects count for humans; mean or most common value for mice.
  - Regression: F change, or F of the whole model.
- **PLT accuracy:** all trials, or only those with a response. How the paper's F tests chance is unclear, so the criterion uses a one-sample t test.
- **5C-CPT:**
  - Hits: correct direction, or any response.
  - Reaction time: mean or median.
  - Hit and false alarm rates of 0 or 1: two corrections.
  - Bias: no formula is given, so criterion c is assumed.
  - Nontarget lock: 1 s after stimulus onset, or after offset.
- **Mouse pre-training:** five or six stages.
- **Mouse artifact rejection:** not described at all, so no readings could be named.

**Inconsistencies in the paper, noted in the file**
- **PRBT alpha direction:** the Results say late > early, while the Abstract, Discussion and Table 3 note say the opposite. The claims follow the Results.
- **Degrees of freedom and sample sizes:** some do not agree, for example the human 5C-CPT ANOVA and the mouse PLT and PRBT tests.
- **Figure S3G and S3H:** the bar labels contradict the text.

**Missing from the paper:** apart from the unread code and the main figure images, nothing a claim needed was absent beyond the open details above.

## End of run

17 turns, 4 minutes, $1.66 at API prices, result: success.
