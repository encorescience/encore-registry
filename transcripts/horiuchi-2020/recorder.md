# horiuchi-2020 · recorder · run 51910773762

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "== $f"; cat $f; done; ls summaries | head; ls -la transcripts/horiuchi-2020; python tools/readme_row.py horiuchi-2020; python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
def w(x):
    if isinstance(x,dict):
        if '11378433' in json.dumps({k:v for k,v in x.items() if not isinstance(v,(dict,list))}): print(json.dumps(x,indent=1))
        for k,v in x.items():
            if '11378433' in k: print(k,json.dumps(v,indent=1))
            w(v)
    elif isinstance(x,list):
        for v in x: w(v)
w(d)
E
```

```
<persisted-output>
Output too large (37.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3b943f34-6485-4bed-b04b-cff8fb6e82db/tool-results/b1n8yjtbt.txt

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
wc -c attempts/horiuchi-2020-01.yaml claims/horiuchi-2020.yaml; cat claims/horiuchi-2020.yaml
```

```
<persisted-output>
Output too large (34.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3b943f34-6485-4bed-b04b-cff8fb6e82db/tool-results/b3wqbqgdj.txt

Preview (first 2KB):
48532 attempts/horiuchi-2020-01.yaml
35505 claims/horiuchi-2020.yaml
84037 total
# Claims for Horiuchi, Agetsuma et al. (2020), Nature Communications, "CMOS-based bio-image sensor
# spatially resolves neural activity-dependent proton dynamics in the living brain", on Figshare
# item 11378433.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-26, protocol as stated in docs/protocol.md.
#
# Text read: the version of record (open access, PMC7002452), as served by Europe PMC, in
# paper/10.1038-s41467-020-14571-y.txt: main text, legends, Methods and Statistics, with the
# Supplementary Information (Supplementary Figs. 1 to 4 and their legends) appended. The text file
# drops Eqs. 1 to 7 of the Methods; they were read from the JATS XML of the same article at
# Europe PMC. No PDF of the main article was supplied, so Figs. 1 to 5 were read from their
# legends and the Results, not from the images. The Peer Review File and the Reporting Summary
# were not supplied; no claim rests on them. The dataset was known by its title only.
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/horiuchi-2020/*-report.md; head -5 docs/pilot-notes/knierim-2000-02.md
```

**Agent calls Read**

```json
{
 "file_path": "attempts/horiuchi-2020-01.yaml"
}
```

```
1	schema_version: 3
2	id: horiuchi-2020-01
3	datasets:
4	- archive: figshare
5	  id: '11378433'
6	  version: '1'
7	  doi: 10.6084/m9.figshare.11378433.v1
8	  relation: primary
9	paper: doi:10.1038/s41467-020-14571-y
10	date: 2026-12-26
11	entry: horiuchi-2020
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 721 more lines not kept]
```

```
<persisted-output>
Output too large (35.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3b943f34-6485-4bed-b04b-cff8fb6e82db/tool-results/byf1ebifk.txt

Preview (first 2KB):
The attempt is recorded: 9 claims reproduced, 4 partially reproduced, 1 not reproduced and 4 blocked. The entry passes its checks with 0 errors, runs cleanly, and the handover package is built. I have not verified my own work, committed or pushed anything.

## 1. Outcomes

| Claim | Outcome | Key result |
|---|---|---|
| fig1-sensor-specifications | partially reproduced | 128 x 32 pixels hold; traces run at 43.5 frames/s, not 50; pixel pitch not in the files |
| suppfig1a-ph-sensitivity | not reproduced | 43.9 mV/pH against 51.6, on a different calibration (the paper's is not deposited) |
| suppfig1b-defective-pixels | blocked, data missing | no maps of the 12 sensors, and no threshold given |
| suppfig1c-ph-levels-distinct | partially reproduced* | all p < 0.001, but the voltage ranges overlap |
| suppfig1d-inter-pixel-variation | reproduced | medians equal the printed values |
| suppfig2-insertion-depth | blocked, data missing | no light response |
| suppfig3-histology-v1 | reproduced* | tract visible; placing it in V1 is an assumption |
| fig2c-direction-specific-patterns | reproduced* | mouse above saline in 8 of 8 directions |
| fig2d-no-change-in-saline | reproduced* | 0.47 to 0.66% of pixels significant, limit 5% |
| fig3-more-large-changes-in-brain | reproduced* | 8 of 8 directions |
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
T=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3b943f34-6485-4bed-b04b-cff8fb6e82db/tool-results; head -c 20000 $T/b1n8yjtbt.txt
```

```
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
detection of early Parkinson's Disease using multiple characteristics of
finger movement while typing" (PLoS ONE 12(11):e0188226), computes 27 hold
time and latency features from keystrokes that 217 people with and without
PD logged at home with the Tappy app, passes them through LDA and an
[... 257 more lines not kept]
```

**Agent calls Bash**

```bash
T=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3b943f34-6485-4bed-b04b-cff8fb6e82db/tool-results; tail -c +20001 $T/b1n8yjtbt.txt
```

```
region
and the nearest region by position agree for 51 to 64% of electrodes, and
participant 01's matrix has 98 rows for 94 electrodes. Nine questions are put to
the paper's authors: the chance level, the artifact rule, which electrodes count
as near a region and how its density is read, whether a region's feature is its
electrodes or their mean, the folds of the buffer, the good electrodes when the
flag changes across days, whether epochs with two labels were used, the
validation set of Figure 7 with the ANOVA's observations and sums of squares,
and the numbering of participants in the figures.

The author's points on the protocol: step 1.6 asks for the outcome all readings
give where these criteria accept a match under one reading, which was followed
with `assumed` and counts and makes reproduced easy to reach on a large grid;
`measured` is to hold the first reading the criterion lists, but the criteria
name grids, and the main reading's values were recorded; adding a link claim
means editing the claims file, and its criterion was written after the
matrices were surveyed; the clock check does not say whether to drop a session
whose clock cannot be established, and sub-04 ses-3 was kept; it is silent on
caching derived features during development; it gives no guidance on the size
of the reading grid; and the harness string was given as "Claude Code" where
[... 241 more lines not kept]
```

**Agent calls Bash**

```bash
T=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3b943f34-6485-4bed-b04b-cff8fb6e82db/tool-results; head -c 20000 $T/byf1ebifk.txt
```

```
The attempt is recorded: 9 claims reproduced, 4 partially reproduced, 1 not reproduced and 4 blocked. The entry passes its checks with 0 errors, runs cleanly, and the handover package is built. I have not verified my own work, committed or pushed anything.

## 1. Outcomes

| Claim | Outcome | Key result |
|---|---|---|
| fig1-sensor-specifications | partially reproduced | 128 x 32 pixels hold; traces run at 43.5 frames/s, not 50; pixel pitch not in the files |
| suppfig1a-ph-sensitivity | not reproduced | 43.9 mV/pH against 51.6, on a different calibration (the paper's is not deposited) |
| suppfig1b-defective-pixels | blocked, data missing | no maps of the 12 sensors, and no threshold given |
| suppfig1c-ph-levels-distinct | partially reproduced* | all p < 0.001, but the voltage ranges overlap |
| suppfig1d-inter-pixel-variation | reproduced | medians equal the printed values |
| suppfig2-insertion-depth | blocked, data missing | no light response |
| suppfig3-histology-v1 | reproduced* | tract visible; placing it in V1 is an assumption |
| fig2c-direction-specific-patterns | reproduced* | mouse above saline in 8 of 8 directions |
| fig2d-no-change-in-saline | reproduced* | 0.47 to 0.66% of pixels significant, limit 5% |
| fig3-more-large-changes-in-brain | reproduced* | 8 of 8 directions |
| fig3a-direction-of-shift | partially reproduced* | 4 of 6 directions; 135 and 270 degrees are reversed |
| fig3b-no-shift-in-saline | reproduced* | all medians inside the interval, a lenient limit |
| fig4-more-pixels-beyond-threshold | reproduced* | 8 of 8 directions |
| fig5a-significant-pixels-differ-by-direction | blocked, data missing | no trials or significance map |
[... 191 more lines not kept]
```

**Agent calls Bash**

```bash
T=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3b943f34-6485-4bed-b04b-cff8fb6e82db/tool-results; tail -c +20001 $T/byf1ebifk.txt
```

```
inations match, and no single constant is within tolerance. Every fast constant is below 1 s (5 to 332 ms, cell 42), which meets the partial rule. |

**Archive check for the blocked claims.** The Figshare API lists one version with two files, the workbook and the Supp. Fig. 3 TIFF. The description names only Figs. 2c, 2d, 4, 5b, 5c and Supp. Figs. 1c, 1d, 3 and 4b. The four blocks are justified, but three have testable fragments:
- **suppfig1b:** the Supp. Fig. 1c map has 1.0 to 3.3% dark pixels, depending on the cut (0.2 to 0.05 V, cell 18). This brackets 2.89% but comes from another recording.
- **suppfig4a:** the Supp. Fig. 4b sheet shows that all three categories occur in every mouse, pooled over directions. It does not give their shares.
- **fig5a:** see B1.

## B. Problems

1. **[affects a conclusion] Cell 12, fig5a.** "None can be run" leaves out evidence the notebook already has. The Fig. 5b counts come from the paper's own test. Over eight directions, no mouse exceeds 1.46% of 4096 pixels, or 2.67% of 2240 brain pixels (cell 28). Whichever reading the paper used, the ">5% of pixels" condition therefore fails for every mouse. The claim can stay blocked for the other readings, but this should be stated.

2. **[affects a conclusion] Cell 40, fig5c.** The outcome depends on the pooling.
   - The workbook's "Fig. 5c" rows are per-direction means. An 8 against 8 test on them gives p = 3.5e-5, which probably explains the printed p < 0.001.
   - The claims file does not list this reading, and it conflicts with the legend's n of 9 and 3. By the criterion the outcome is partial.
   - The conclusion should state this. It should also say that Welch on 72 against 24 gives 3e-6, and that directions within an animal are not independent.

3. **[affects a conclusion] Cell 16, suppfig1a.** Only half of the criterion's combinations were run, and on a different recording from the one behind 51.6. A "not reproduced" verdict must carry that limit.

4. **[does not affect a conclu
[... 165 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 20000 claims/horiuchi-2020.yaml
```

```
# Claims for Horiuchi, Agetsuma et al. (2020), Nature Communications, "CMOS-based bio-image sensor
# spatially resolves neural activity-dependent proton dynamics in the living brain", on Figshare
# item 11378433.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-26, protocol as stated in docs/protocol.md.
#
# Text read: the version of record (open access, PMC7002452), as served by Europe PMC, in
# paper/10.1038-s41467-020-14571-y.txt: main text, legends, Methods and Statistics, with the
# Supplementary Information (Supplementary Figs. 1 to 4 and their legends) appended. The text file
# drops Eqs. 1 to 7 of the Methods; they were read from the JATS XML of the same article at
# Europe PMC. No PDF of the main article was supplied, so Figs. 1 to 5 were read from their
# legends and the Results, not from the images. The Peer Review File and the Reporting Summary
# were not supplied; no claim rests on them. The dataset was known by its title only.
#
# Code read: none. The paper links no analysis code (analysis was in MATLAB, Methods) and has no
# code availability statement.
#
# Data the paper used. A CMOS proton image sensor, 128 x 32 pixels at 23.55 um pitch, 50 frames
# per s. Its voltage at each pixel is converted to pH with a voltage to pH standard curve. In vivo:
# n = 9 experiments in male C57BL/6 mice of 8 to 10 weeks, sensor inserted in the left V1 to about
[... 263 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +20001 claims/horiuchi-2020.yaml; ls -t summaries | head -3 | while read f; do echo "== $f"; cat summaries/$f; done; git status --short
```

```
in
    HEPES control), for each of the drifting gratings directions (Fig. 4 ). This confirmed that our
    sensor was able to detect brain state-specific patterns of pH change that were induced by
    different drifting gratings directions
  criterion: For each experiment and direction, the percentage of pixels whose ddpH (Eq. 6) exceeds
    the 95% confidence interval of the saline values (Methods, Data analysis; Fig. 4 legend). The
    paper reports no test and no numbers for this figure, and does not say in words that the
    proportion is higher in the brain; that is read from the title of Fig. 4 ("Significant pH
    changes were detected in the brain") and from its calling the saline proportions the
    false-positive rate. The rule that follows is therefore an assumption. Reproduced when the
    median over the nine brain experiments is higher than the median over the three saline
    experiments (the center lines of the box plots) for all eight directions; partially reproduced
    when it is for five to seven. How the interval is computed is open. The readings are (a) the
    range holding the central 95% of the saline pixel values, which fits the legend's remark that
    the saline proportions "suggest the false-positive rate"; (b) the mean of the saline values plus
    and minus 1.96 SD; and (c) the confidence interval of the mean itself, the literal wording ("95%
    confidence interval for the mean change in pH"), over pixels or over the three experiments. Each
    is taken per direction, as red lines are drawn on each histogram, from the saline values either
    averaged over the three experiments at each pixel ("average delta pH values", Fig. 3 legend) or
    pooled over them ("these HEPES-buffered-saline delta pH values", Methods). Which pixels of the
[... 203 more lines not kept]
```

**Agent calls Grep**

```json
{
 "pattern": "11378433|10\\.1038/s41467-020-14571-y",
 "path": "targets/dandisets.json",
 "output_mode": "content",
 "context": 25
}
```

```
No matches found
```

**Agent calls Bash**

```bash
grep -rln "11378433" targets | head; python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
print(type(d), list(d)[:5] if isinstance(d,dict) else d[0])
E
grep -c "assumed: true" attempts/horiuchi-2020-01.yaml; grep -L CatalystNeuro docs/pilot-notes/*.md | tail -3; grep -h -i "not converted\|no entry in" docs/pilot-notes/*.md | head
```

```
targets/figshare.json
<class 'dict'> ['schema_version', 'generated', 'source', 'counts', 'targets']
9
docs/pilot-notes/zhu-2022-01.md
docs/pilot-notes/zhu-2023-02.md
docs/pilot-notes/zynudheen-2026-01.md
The dataset was not converted by CatalystNeuro. It holds raw voltage only:
dataset was not converted by CatalystNeuro.
```

**Agent calls Bash**

```bash
grep -n -B5 -A30 '"11378433"' targets/figshare.json; python tools/readme_row.py horiuchi-2020; ls docs/pilot-notes/horiuchi* summaries/horiuchi*; cat questions/horiuchi-2020.yaml
```

```
501-    }
502-   ],
503-   "catalystneuro": []
504-  },
505-  {
506:   "id": "11378433",
507-   "name": "Data on spatial activity dependent proton dynamics in the awake brain measured with a novel CMOS-based bio-image sensor",
508-   "url": "https://springernature.figshare.com/articles/dataset/Data_on_spatial_activity_dependent_proton_dynamics_in_the_awake_brain_measured_with_a_novel_CMOS-based_bio-image_sensor/11378433",
509-   "doi": "10.6084/m9.figshare.11378433.v1",
510-   "published_version": "1",
511-   "versions": 1,
512-   "item_type": "dataset",
513-   "published": "2020-02-06",
514-   "license": "https://creativecommons.org/publicdomain/zero/1.0/",
515-   "asset_count": 2,
516-   "size_gb": 0.0923,
517-   "data_standards": [
518-    "Excel",
519-    "tif"
520-   ],
[... 39 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json
def w(x):
    if isinstance(x,dict):
        if x.get('id')=='11378433': print('catalystneuro', x.get('catalystneuro'))
        for v in x.values(): w(v)
    elif isinstance(x,list):
        for v in x: w(v)
w(json.load(open('targets/figshare.json')))
import textwrap
P=["""Eight claims reproduced on the dataset, five partially, one not reproduced and four blocked, all four for missing data. Nine outcomes rest on an assumption, most on how the paper's 95% interval from saline, a shift or a distinct pattern is to be judged. Both verification rounds agreed with all 18 outcomes, and nothing was proposed after the second, so there was no third round. It pins version 1, the only version. The paper, Horiuchi, Agetsuma et al., "CMOS-based bio-image sensor spatially resolves neural activity-dependent proton dynamics in the living brain" (Nature Communications, 10.1038/s41467-020-14571-y), inserts a 128 x 32 pixel proton image sensor about 2 mm into the left V1 of mice under urethane and reports pH changes during drifting gratings that differ with the grating direction, are absent in HEPES-buffered saline and develop on a sub-second order (nine mouse and three saline experiments). The claims were written from the version of record and its Supplementary Information, with Figs. 1 to 5 read from their legends and the Results, as no images of them were supplied; the paper links no code. The dataset holds processed source data and one histology image, not the recordings, so the attempt tests the paper's own intermediate values. The contrast between brain and saline reproduces: more mouse than saline pixels lie outside the saline interval in all eight directions (Figs. 2c and 3), the median proportions over experiments are 5.9% to 8.4% in mice and 3.6% to 4.6% in saline (Fig. 4), though with one value per experiment that difference is not significant (p = 0.28), and the ANOVA of Fig. 5b gives F = 8.32, p = 0.0050. Several of these tests are weak, and the record says so: the correlations between direction maps are about the same in saline (-0.131) as in the mouse (-0.137), which gives no support for distinct patterns, and all nine mice would also pass the 5% limit used for no change in saline. `fig3a-direction-of-shift` is partial, with four of six directions agreeing and 135 and 270 degrees reversed, and `fig5c-pooled-brain-vs-saline` because Student's t-test gives p = 0.0034 over 72 against 24 values and 0.032 over 9 against 3 experiments, not p < 0.001. For `suppfig4b-time-constants` every fast constant is below 1 s (5 to 332 ms), but none of the 32 fitted values is within tolerance of the four printed ones, which the data do not exclude either. The sensor specifications are partial, as the deposited traces run at 43.5 frames/s and not 50, a grade that is a judgment because the criterion has no rule for a partial result, and `suppfig1c-ph-levels-distinct` because the voltage ranges overlap. The pH sensitivity is not reproduced, at 43.9 mV/pH against 51.6, on another calibration recording than the one behind the printed value, which is not deposited. The defective-pixel share, the insertion depth, the maps of significant pixels in Fig. 5a and the three response types are blocked. Round 1 found that the sub-second result was nearly empty, that the printed time constants had not been shown to be excluded, that sorting pixels on the same trials that are averaged can by itself produce steps at the stimulus edges, and that the counts of Fig. 5b bear on the blocked Fig. 5a claim; in reply the residuals at the printed constants, shifted time zeros, a noise model and brain rows without the damaged sensor tip were added, and no outcome changed. Round 2 found sentences the outputs did not support, among them the dropped minus sign of the slow constants of a two-term exponential and a statement on Fig. 5c that holds only for Student's test, which were corrected. One question went to a reader in `questions/horiuchi-2020.yaml`, whether the claims file is wrong to say that the ± at pH 4.01 cannot be an SD. The author's first report counted nine reproduced and four partial, but its own table lists eight and five. The author's work ran from 04:56 to 05:08 UTC, and the notebook takes about 16 s. No analysis failed; one early shell command hit a sandbox error and worked when repeated.""",
"""The item holds processed source data only: trial values, the significance map of Fig. 5a, the brain border, the voltages of Supplementary Figs. 1a and 1b, the light response of Supplementary Fig. 2 and the pixel time courses of Supplementary Fig. 4a are not in it, and the paper offers them on request, so four claims cannot be tested and the pixel statistics cannot be repeated (major). The time courses of Supplementary Fig. 4b have a frame number and no time or frame rate; the edges of the 2 s stimulus are 87 frames apart, which gives 43.5 frames/s where the paper gives 50, and taking 50 makes every time constant 13% too short (major). The item's title says the data were measured "in the awake brain", and its description does not mention anesthesia, while the paper says the mice were under urethane (major). Aberrant pixels are not flagged: in the mouse map of Fig. 2c, 10 of the first 29 rows and 13 of the last 17 vary more than 5 times as much as a typical row, and they decide the sign of the mean pH change at 0 and 315 degrees (minor). Experiments are "sample1" to "sample9" in Fig. 4 and "Mouse1" to "Mouse9" in Fig. 5 with nothing that ties them (minor). In the paper, the ANOVA of Fig. 5b is printed as an interaction with F(1, 95) = 8.32, where the source data give that F for the main effect of brain against saline with 1 and 80 degrees of freedom, and the interaction is F(7, 80) = 0.18, p = 0.99. The p < 0.001 of Fig. 5c is reached by Welch's test on experiments and directions (3e-06) or by Student's test on the eight means per direction in the workbook (p = 3.5e-05), which are not the n = 9 and 3 of the legend. The axis of Supplementary Fig. 1d ends at 0.03 and leaves out two sensors with an SD of 0.0407 and 0.0497 at pH 4.01, above the 0.027 the paper compares with, and Supplementary Figs. 1a and 1c imply different sensitivities. The counts of significant pixels in Fig. 5b (mean 24 in saline, 44 in mice, of 4096) are far below the 152 to 205 per direction that the test described would pass by chance, while Supplementary Fig. 4a shows nearly nine in ten brain pixels as significant (read by eye) under a test of stimulus against pre-stimulus. Noise without any response, sorted as the paper sorts pixels, accounts for 98.6% of the variance of the deposited trace of Supplementary Fig. 4b, so the trace does not by itself show a response, though that noise would pass only 0.8% of pixels. The questions put to the paper's authors cover how the 95% interval was defined and how shifts and distinct patterns were judged, the reference and any correction of the pixel test, the equation, interval, trace and frame rate of the exponential fit, the rule for a defective pixel, and how the tract was placed in V1.""",
"""The author's points on the protocol: it does not say whether the paper's own intermediate values count as a test, and they were used where a claim's test starts from them; it is unclear whether a claim should be blocked or tested when only another recording of the same quantity is deposited, and the sensitivity was tested with the limit stated; a reading found only in the data, the per-direction means of Fig. 5c, is not in the criterion, and it was reported as a finding; `measured` needs one number per expected value, and it was left out for the sensor specifications; the limits for `fig2d-no-change-in-saline` and `fig3b-no-shift-in-saline` are also met by the mouse data, and they were applied as written; the partial rule for the time constants depends on what "rising" means, and both meanings were run and one adopted as an assumption; there is no guidance on evidence for claims judged by eye; it asks for a `methods_unavailable` finding per open question, and related questions were grouped into five; and an error in the claims file's reasoning on the ± at pH 4.01 was not raised as a question at first, as it does not affect the outcome."""]
open('docs/pilot-notes/horiuchi-2020-01.md','w').write("# horiuchi-2020, Horiuchi et al. 2020\n\n"+"\n\n".join(textwrap.fill(p,79,break_long_words=False,break_on_hyphens=False) for p in P)+"\n")
S="""The paper's main contrast holds up in this data: during drifting gratings, more pixels show pH changes in mouse visual cortex than in saline, for all eight directions. That each direction induces its own spatial pattern is only weakly supported, and the maps of significant pixels could not be tested because the single trials are not deposited. The reported alkaline or acidic shifts matched for four of six directions, and the paper does not say how a shift was judged. Fitted fast time constants were sub-second, but the printed values were not recovered, most likely because the fit equation is not specified. The sensor's pH sensitivity came out lower than reported, on a different calibration recording."""
open('summaries/horiuchi-2020-01.md','w').write(S+"\n")
print(len(S.split()))
E
git status --short | grep -v '^?? \.'; grep -niE '—|–|rather|\*\*' docs/pilot-notes/horiuchi-2020-01.md summaries/horiuchi-2020-01.md; tail -c 200 summaries/zhuang-2025-01.md | xxd | tail -1; cat docs/pilot-notes/horiuchi-2020-01.md; wc -w docs/pilot-notes/{horiuchi,adams,aimon}*-01.md
```

```
catalystneuro []
116
?? docs/pilot-notes/horiuchi-2020-01.md
?? scripts
?? summaries/horiuchi-2020-01.md
000000c0: 2075 6e69 7473 2e0a                       units..
# horiuchi-2020, Horiuchi et al. 2020

Eight claims reproduced on the dataset, five partially, one not reproduced and
four blocked, all four for missing data. Nine outcomes rest on an assumption,
most on how the paper's 95% interval from saline, a shift or a distinct pattern
is to be judged. Both verification rounds agreed with all 18 outcomes, and
nothing was proposed after the second, so there was no third round. It pins
version 1, the only version. The paper, Horiuchi, Agetsuma et al., "CMOS-based
bio-image sensor spatially resolves neural activity-dependent proton dynamics
in the living brain" (Nature Communications, 10.1038/s41467-020-14571-y),
inserts a 128 x 32 pixel proton image sensor about 2 mm into the left V1 of
mice under urethane and reports pH changes during drifting gratings that differ
with the grating direction, are absent in HEPES-buffered saline and develop on
a sub-second order (nine mouse and three saline experiments). The claims were
[... 99 more lines not kept]
```

**Agent**

# horiuchi-2020, Horiuchi et al. 2020

Eight claims reproduced on the dataset, five partially, one not reproduced and four blocked, all four for missing data. Nine outcomes rest on an assumption, most on how the paper's 95% interval from saline, a shift or a distinct pattern is to be judged. Both verification rounds agreed with all 18 outcomes, and nothing was proposed after the second, so there was no third round. It pins version 1, the only version. The paper, Horiuchi, Agetsuma et al., "CMOS-based bio-image sensor spatially resolves neural activity-dependent proton dynamics in the living brain" (Nature Communications, 10.1038/s41467-020-14571-y), inserts a 128 x 32 pixel proton image sensor about 2 mm into the left V1 of mice under urethane and reports pH changes during drifting gratings that differ with the grating direction, are absent in HEPES-buffered saline and develop on a sub-second order (nine mouse and three saline experiments). The claims were written from the version of record and its Supplementary Information, with Figs. 1 to 5 read from their legends and the Results, as no images of them were supplied; the paper links no code. The dataset holds processed source data and one histology image, not the recordings, so the attempt tests the paper's own intermediate values. The contrast between brain and saline reproduces: more mouse than saline pixels lie outside the saline interval in all eight directions (Figs. 2c and 3), the median proportions over experiments are 5.9% to 8.4% in mice and 3.6% to 4.6% in saline (Fig. 4), though with one value per experiment that difference is not significant (p = 0.28), and the ANOVA of Fig. 5b gives F = 8.32, p = 0.0050. Several of these tests are weak, and the record says so: the correlations between direction maps are about the same in saline (-0.131) as in the mouse (-0.137), which gives no support for distinct patterns, and all nine mice would also pass the 5% limit used for no change in saline. `fig3a-direction-of-shift` is partial, with four of six directions agreeing and 135 and 270 degrees reversed, and `fig5c-pooled-brain-vs-saline` because Student's t-test gives p = 0.0034 over 72 against 24 values and 0.032 over 9 against 3 experiments, not p < 0.001. For `suppfig4b-time-constants` every fast constant is below 1 s (5 to 332 ms), but none of the 32 fitted values is within tolerance of the four printed ones, which the data do not exclude either. The sensor specifications are partial, as the deposited traces run at 43.5 frames/s and not 50, a grade that is a judgment because the criterion has no rule for a partial result, and `suppfig1c-ph-levels-distinct` because the voltage ranges overlap. The pH sensitivity is not reproduced, at 43.9 mV/pH against 51.6, on another calibration recording than the one behind the printed value, which is not deposited. The defective-pixel share, the insertion depth, the maps of significant pixels in Fig. 5a and the three response types are blocked. Round 1 found that the sub-second result was nearly empty, that the printed time constants had not been shown to be excluded, that sorting pixels on the same trials that are averaged can by itself produce steps at the stimulus edges, and that the counts of Fig. 5b bear on the blocked Fig. 5a claim; in reply the residuals at the printed constants, shifted time zeros, a noise model and brain rows without the damaged sensor tip were added, and no outcome changed. Round 2 found sentences the outputs did not support, among them the dropped minus sign of the slow constants of a two-term exponential and a statement on Fig. 5c that holds only for Student's test, which were corrected. One question went to a reader in `questions/horiuchi-2020.yaml`, whether the claims file is wrong to say that the ± at pH 4.01 cannot be an SD. The author's first report counted nine reproduced and four partial, but its own table lists eight and five. The author's work ran from 04:56 to 05:08 UTC, and the notebook takes about 16 s. No analysis failed; one early shell command hit a sandbox error and worked when repeated.

The item holds processed source data only: trial values, the significance map of Fig. 5a, the brain border, the voltages of Supplementary Figs. 1a and 1b, the light response of Supplementary Fig. 2 and the pixel time courses of Supplementary Fig. 4a are not in it, and the paper offers them on request, so four claims cannot be tested and the pixel statistics cannot be repeated (major). The time courses of Supplementary Fig. 4b have a frame number and no time or frame rate; the edges of the 2 s stimulus are 87 frames apart, which gives 43.5 frames/s where the paper gives 50, and taking 50 makes every time constant 13% too short (major). The item's title says the data were measured "in the awake brain", and its description does not mention anesthesia, while the paper says the mice were under urethane (major). Aberrant pixels are not flagged: in the mouse map of Fig. 2c, 10 of the first 29 rows and 13 of the last 17 vary more than 5 times as much as a typical row, and they decide the sign of the mean pH change at 0 and 315 degrees (minor). Experiments are "sample1" to "sample9" in Fig. 4 and "Mouse1" to "Mouse9" in Fig. 5 with nothing that ties them (minor). In the paper, the ANOVA of Fig. 5b is printed as an interaction with F(1, 95) = 8.32, where the source data give that F for the main effect of brain against saline with 1 and 80 degrees of freedom, and the interaction is F(7, 80) = 0.18, p = 0.99. The p < 0.001 of Fig. 5c is reached by Welch's test on experiments and directions (3e-06) or by Student's test on the eight means per direction in the workbook (p = 3.5e-05), which are not the n = 9 and 3 of the legend. The axis of Supplementary Fig. 1d ends at 0.03 and leaves out two sensors with an SD of 0.0407 and 0.0497 at pH 4.01, above the 0.027 the paper compares with, and Supplementary Figs. 1a and 1c imply different sensitivities. The counts of significant pixels in Fig. 5b (mean 24 in saline, 44 in mice, of 4096) are far below the 152 to 205 per direction that the test described would pass by chance, while Supplementary Fig. 4a shows nearly nine in ten brain pixels as significant (read by eye) under a test of stimulus against pre-stimulus. Noise without any response, sorted as the paper sorts pixels, accounts for 98.6% of the variance of the deposited trace of Supplementary Fig. 4b, so the trace does not by itself show a response, though that noise would pass only 0.8% of pixels. The questions put to the paper's authors cover how the 95% interval was defined and how shifts and distinct patterns were judged, the reference and any correction of the pixel test, the equation, interval, trace and frame rate of the exponential fit, the rule for a defective pixel, and how the tract was placed in V1.

The author's points on the protocol: it does not say whether the paper's own intermediate values count as a test, and they were used where a claim's test starts from them; it is unclear whether a claim should be blocked or tested when only another recording of the same quantity is deposited, and the sensitivity was tested with the limit stated; a reading found only in the data, the per-direction means of Fig. 5c, is not in the criterion, and it was reported as a finding; `measured` needs one number per expected value, and it was left out for the sensor specifications; the limits for `fig2d-no-change-in-saline` and `fig3b-no-shift-in-saline` are also met by the mouse data, and they were applied as written; the partial rule for the time constants depends on what "rising" means, and both meanings were run and one adopted as an assumption; there is no guidance on evidence for claims judged by eye; it asks for a `methods_unavailable` finding per open question, and related questions were grouped into five; and an error in the claims file's reasoning on the ± at pH 4.01 was not raised as a question at first, as it does not affect the outcome.

---

The paper's main contrast holds up in this data: during drifting gratings, more pixels show pH changes in mouse visual cortex than in saline, for all eight directions. That each direction induces its own spatial pattern is only weakly supported, and the maps of significant pixels could not be tested because the single trials are not deposited. The reported alkaline or acidic shifts matched for four of six directions, and the paper does not say how a shift was judged. Fitted fast time constants were sub-second, but the printed values were not recovered, most likely because the fit equation is not specified. The sensor's pH sensitivity came out lower than reported, on a different calibration recording.

---

This dataset has no entry in `targets/dandisets.json`. I read its `catalystneuro` field in `targets/figshare.json`, where it is empty, so the notes do not have the CatalystNeuro sentence.

## End of run

15 turns, 1 minutes, $0.94 at API prices, result: success.
