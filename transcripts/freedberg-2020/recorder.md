# freedberg-2020 · recorder · run 53086044296

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "== $f"; cat $f; done; python tools/readme_row.py freedberg-2020; ls -la transcripts/freedberg-2020 summaries | head -40; wc attempts/freedberg-2020-01.yaml claims/freedberg-2020.yaml transcripts/freedberg-2020/*.md; grep -n -A25 -B3 ds001849 targets/dandisets.json
```

**Agent calls Bash**

```bash
cat claims/freedberg-2020.yaml attempts/freedberg-2020-01.yaml
```

**Agent calls Bash**

```bash
cat transcripts/freedberg-2020/author-report.md; for f in transcripts/freedberg-2020/*-report.md; do case $f in *author-report.md) ;; *) echo "=== $f"; cat $f;; esac; done
```

```
<persisted-output>
Output too large (40KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0d4177ca-2c62-4ed5-9782-d32165a43990/tool-results/bko1uwthv.txt

Preview (first 2KB):
== docs/pilot-notes/abramson-2023-01.md
# abramson-2023, Abramson et al. 2023

Ten claims reproduced on the dataset, three partially and three not
reproduced; none is blocked. Seven outcomes rest on an assumption, the rule for
keeping cells, which the paper leaves open: all 12 combinations of its readings
were run, and where they differ the one whose counts are closest to the paper's
444 and 235 cells (acb) decides, as the claims file directs. Both verification
rounds agreed with all 16 outcomes and nothing was proposed after the second,
so there was no third round. It pins version 288013. The paper, Abramson,
Kraus, White, Hasselmo, Morris and Derdikman, "Flexible coding of time or
distance in hippocampal cells" (eLife 12:e83930), re-analyses CA1 recordings of
Kraus et al. (2013) from six rats running on a treadmill for a fixed time or a
fixed distance, and reports that distance cells are the majority in
fixed-distance sessions (67%) and time cells in fixed-time sessions (68%). The
claims were written from the version of record and the authors' code, without
[... 14 more lines not kept]
```

```
<persisted-output>
Output too large (118KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0d4177ca-2c62-4ed5-9782-d32165a43990/tool-results/bcf5vt5rm.txt

Preview (first 2KB):
# Claims for Freedberg et al. (2020), PLoS ONE, "Identifying site- and stimulation-specific
# TMS-evoked EEG potentials using a quantitative cosine similarity metric",
# doi:10.1371/journal.pone.0216185. Dataset OPENNEURO:ds001849.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-31, protocol as stated in docs/protocol.md.
#
# Text read. The version of record from PubMed Central (PMC6957143, JATS), in
# paper/10.1371-journal.pone.0216185.txt, main text, Methods and figure legends. The publisher's
# JATS file was searched for a supplement, a code link and a correction notice, and has none. No
# PDF was supplied. Figures 1, 4, 5 and 6 were viewed as images from the publisher's site. Values
# read off a figure are marked as such. The shaded bands of Figures 5 and 6 were measured in
# pixels, good to about 2 ms in Figure 6 and 3 ms in Figure 5.
#
# Code read. None. The paper links no code of its own. It names the TESA extension for EEGLAB.
#
# Data the paper used. Twenty healthy volunteers (11 F, mean age 24.3 +/- 3.1 years). Monophasic
[... 12 more lines not kept]
```

```
<persisted-output>
Output too large (40.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0d4177ca-2c62-4ed5-9782-d32165a43990/tool-results/b8clygw9l.txt

Preview (first 2KB):
# Attempt freedberg-2020-01: report

I finished Author steps 1 to 6. The last full run passed in 1581 s, `check` gives 0 errors, and the handover is in `executed/freedberg-2020/handover/`. I committed and pushed nothing.

**5 claims are reproduced, 8 partially reproduced, 3 not reproduced and none blocked.**

Most outcomes turn on one detail. The Methods size a cluster by its summed p-values, and taken literally this discards the strongest effects. The claims file makes that test decide. The usual summed statistic is shown as a variant and comes closer to the paper on several claims.

## 1. Outcomes

"n of 64" counts the combinations of the open analysis choices O1 to O5 that give the stated outcome.

| Claim | Outcome | Test as written | Summed statistic (does not decide) |
|---|---|---|---|
| fig1-active-amplitude | partially | 13.0, 12.3, 25.8 uV (paper 13.9, 12.9, 23.0) | no test involved |
| fig1-sham-lower-amplitude | partially, assumed | 9.3, 10.9, 15.9 uV (paper 10.9, 12.5, 17.9); below active everywhere | no test involved |
[... 10 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0d4177ca-2c62-4ed5-9782-d32165a43990/tool-results/bko1uwthv.txt"
}
```

```
1	== docs/pilot-notes/abramson-2023-01.md
2	# abramson-2023, Abramson et al. 2023
3	
4	Ten claims reproduced on the dataset, three partially and three not
5	reproduced; none is blocked. Seven outcomes rest on an assumption, the rule for
6	keeping cells, which the paper leaves open: all 12 combinations of its readings
7	were run, and where they differ the one whose counts are closest to the paper's
8	444 and 235 cells (acb) decides, as the claims file directs. Both verification
9	rounds agreed with all 16 outcomes and nothing was proposed after the second,
10	so there was no third round. It pins version 288013. The paper, Abramson,
11	Kraus, White, Hasselmo, Morris and Derdikman, "Flexible coding of time or
12	distance in hippocampal cells" (eLife 12:e83930), re-analyses CA1 recordings of
13	Kraus et al. (2013) from six rats running on a treadmill for a fixed time or a
14	fixed distance, and reports that distance cells are the majority in
15	fixed-distance sessions (67%) and time cells in fixed-time sessions (68%). The
16	claims were written from the version of record and the authors' code, without
17	the figure images, so counts printed only in figures are not held to a value.
18	Every claim could be tested, but on 15 of the paper's 18 sessions, and rat
19	BK49's own dependence on session type could not. Cell type depends on session
20	type in every reading (chi-square 28.2, p = 1.1e-07 in the adopted one, against
[... 557 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0d4177ca-2c62-4ed5-9782-d32165a43990/tool-results/b8clygw9l.txt"
}
```

```
1	# Attempt freedberg-2020-01: report
2	
3	I finished Author steps 1 to 6. The last full run passed in 1581 s, `check` gives 0 errors, and the handover is in `executed/freedberg-2020/handover/`. I committed and pushed nothing.
4	
5	**5 claims are reproduced, 8 partially reproduced, 3 not reproduced and none blocked.**
6	
7	Most outcomes turn on one detail. The Methods size a cluster by its summed p-values, and taken literally this discards the strongest effects. The claims file makes that test decide. The usual summed statistic is shown as a variant and comes closer to the paper on several claims.
8	
9	## 1. Outcomes
10	
11	"n of 64" counts the combinations of the open analysis choices O1 to O5 that give the stated outcome.
12	
13	| Claim | Outcome | Test as written | Summed statistic (does not decide) |
14	|---|---|---|---|
15	| fig1-active-amplitude | partially | 13.0, 12.3, 25.8 uV (paper 13.9, 12.9, 23.0) | no test involved |
16	| fig1-sham-lower-amplitude | partially, assumed | 9.3, 10.9, 15.9 uV (paper 10.9, 12.5, 17.9); below active everywhere | no test involved |
17	| fig4-topographies-converge | reproduced, assumed | map correlation about 0 to 0.12 up to 60 ms, 0.88 at 80 ms, 0.92 to 0.93 at 100 to 200 ms | no test involved |
18	| fig5-repeatability-peaks-early | reproduced | peaks at 22, 20, 19 ms | no test involved |
19	| fig5-repeatability-duration | not reproduced | 0 of 64 | partially; from 15 ms to 334, 289, 425 ms |
20	| fig5-repeatability-drop | reproduced, assumed | mean 136 ms (paper 136) | supplies the end of significance |
[... 445 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 29000 claims/freedberg-2020.yaml
```

```
# Claims for Freedberg et al. (2020), PLoS ONE, "Identifying site- and stimulation-specific
# TMS-evoked EEG potentials using a quantitative cosine similarity metric",
# doi:10.1371/journal.pone.0216185. Dataset OPENNEURO:ds001849.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-31, protocol as stated in docs/protocol.md.
#
# Text read. The version of record from PubMed Central (PMC6957143, JATS), in
# paper/10.1371-journal.pone.0216185.txt, main text, Methods and figure legends. The publisher's
# JATS file was searched for a supplement, a code link and a correction notice, and has none. No
# PDF was supplied. Figures 1, 4, 5 and 6 were viewed as images from the publisher's site. Values
# read off a figure are marked as such. The shaded bands of Figures 5 and 6 were measured in
# pixels, good to about 2 ms in Figure 6 and 3 ms in Figure 5.
#
# Code read. None. The paper links no code of its own. It names the TESA extension for EEGLAB.
#
# Data the paper used. Twenty healthy volunteers (11 F, mean age 24.3 +/- 3.1 years). Monophasic
# single-pulse TMS (Magstim 200, 70 mm figure-of-eight coil) at resting motor threshold over left
# M1, left posterior parietal cortex (PPC, also "Parietal") and right dorsolateral prefrontal
# cortex (DLPFC). Six conditions per participant, 150 active and 50 sham pulses per site, one pulse
# every 5 s with 15% jitter, active before sham at each site, site order counterbalanced. Sham used
[... 422 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29001 claims/freedberg-2020.yaml | head -c 29500
```

```
onclusions. Reproduced when each has the same outcome with and
    without the transform; partially reproduced when two or three do; not reproduced otherwise. The
    change in each epoch's bounds is reported. The outcome rests on this reading as an assumption.
- id: early-components-site-specific
  statement: Only TEP components before about 80 ms differ between stimulation sites and between active
    and sham TMS; later components are similar across conditions.
  source: Abstract; Conclusions, paragraph 1; Figure 6
  quote: Only TEP components occurring before approximately 80 ms differed across stimulation sites and
    between active and sham, indicating site and condition-specific responses. ... later responses
    become progressively more similar between stimulation conditions
  depends_on:
  - fig6-common-epochs
  - fig6-no-common-early-epoch
  criterion: This is the paper's conclusion from the epochs of Figure 6 and has no test of its own. It
    follows the paper's argument (Results, Between-site and between-stimulation similarity), that
    an epoch shared by all six comparisons marks a common artifact. Clusters as in
    fig6-common-epochs. Reproduced when no time point from 15 to 80 ms is significant in all six
    comparisons and at least one epoch after 80 ms is, under the main readings of O1 to O5;
    not reproduced otherwise. The other readings are shown. The 80 ms bound is the paper's.
checks:
[... 40 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 29500 attempts/freedberg-2020-01.yaml
```

**Agent calls Bash**

```bash
tail -c +29501 attempts/freedberg-2020-01.yaml | head -c 29500
```

```
schema_version: 3
id: freedberg-2020-01
datasets:
- archive: openneuro
  id: ds001849
  version: 1.0.2
  doi: 10.18112/openneuro.ds001849.v1.0.2
  relation: primary
paper: doi:10.1371/journal.pone.0216185
date: 2026-12-31
entry: freedberg-2020
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-6
    protocol: pilot-20
  runner:
[... 344 more lines not kept]
```

```
essing). The z score removes 1.12 channels
    per recording, 0 to 4, near the paper's one, 0 to 3, and raw kurtosis would remove up to 22. Raw kurtosis
    is run as a variant with the default rules, under the first of the five seeds only, and does not decide.
  - tesa_compselect's rules are those of TESA commit d9d088ee0c6a (October 2017), the newest before the dataset's
    files of April 2019, with default thresholds. The paper gives no version or thresholds.
  - The paper's author rejected the components of round 2 by eye and does not list them (Methods, Data preprocessing).
    The main reading uses the default rules in both rounds; the other adds a review by eye by this attempt's
    author, an AI agent, made before any similarity was computed. It was made on an earlier version of the
    ICA that held components of rounding noise. Its 185 entries were matched by map and time course to the
    corrected components and not judged again. 137 are left; 47 were rounding noise and one has no single counterpart.
  - Electrode positions are those of MNE's standard 10-05 template, as the dataset has none.
  - sub-07 has 101 usable active M1 pulses, where the paper gives 150. Nine markers with no pulse behind them,
    in four recordings, are left out.
  - Clusters are sized by the sum of their p-values, as the Methods say (Statistical analyses). The usual sum
    of the statistic is a variant that does not decide.
  - The outcome is that of the main readings of O1 to O5 (two-sample t test, baseline sample with the same
    index, nearest four neighbours, interpolated channels, default rules), assumed because the claims file
    gives them as the best supported. All 64 combinations are shown.
  - The random draws and permutations use the seeds of fig5-repeatability-duration (repeatability) and fig6-common-epochs
    (similarity), whose curves this claim shares, and not a seed of its own.
[... 319 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +59001 attempts/freedberg-2020-01.yaml; wc -c claims/freedberg-2020.yaml attempts/freedberg-2020-01.yaml
```

```
.
  - Round 1 of ICA rejects by all the default rules of tesa_compselect, the claims file's reading. The Methods
    (Data preprocessing) say it was "to remove large pulse-related artifacts", and the example script of TESA
    (steps 13 and 18, same commit) turns on only the TMS-evoked muscle rule there. That reading is run, under
    the first of the five seeds only, and does not decide.
findings:
- kind: metadata_insufficient
  about: data
  severity: minor
  statement: The dataset has no README, participants.tsv, events.tsv or electrodes.tsv. Pulses are marked only
    by the undescribed event R128 inside the .set files, channels.tsv has only name, type and units, and no
    electrode positions are stored. Age, sex, stimulation intensity and the order of the sites, which the paper
    reports or used, are missing. The file names and the artifacts make the pulses and conditions clear.
  notebook: reproduce_freedberg_2020.ipynb
  output: finding-metadata
- kind: format_error
  about: data
  severity: minor
  statement: All 120 .set files name a data file that is not in the dataset (sub-01_ses-m1active_task-tmseegrest_eeg.fdt,
    where the file is sub-01_task-tmseegrest_acq-m1active_eeg.fdt). A reader that follows the name in the header
[... 385 more lines not kept]
```

**Agent calls Bash**

```bash
cat summaries/README.md summaries/a[bdgi]*-2*.md | head -60; head -c 1500 targets/dandisets.json; echo; grep -n -i "ds001849\|freedberg" -r targets docs/protocol.md README.md | cut -c1-900; python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
L=d if isinstance(d,list) else next((v for v in d.values() if isinstance(v,list)),d)
print(type(d),[x for x in (L if isinstance(L,list) else L.items()) if 'ds001849' in str(x)])
E
git status --short
```

```
# Attempt summaries

One file per attempt, `summaries/<attempt id>.md`: a paragraph of at most five sentences, written by the recorder (docs/agents/recorder.md, step 2) and shown at the top of the dataset's page.
The paper's main finding held up in this data: whether a hippocampal cell codes time or distance depends on whether the rat ran for a fixed time or a fixed distance. Time cells dominated fixed-time sessions as reported, and distance cells were the majority in fixed-distance sessions, though at 60% against the paper's 67%. The comparison with shuffled session types was not significant once long runs were truncated as the paper describes, most likely because the authors' script did not apply that limit to fixed-distance runs. The reported best threshold for separating session types was narrowly missed, and the paper leaves open how cells were selected. Three of the paper's sessions are missing from the dataset.
The paper's main finding, near-perfect detection of early Parkinson's disease from keystroke timing, did not hold up in this data. On the 53 Tappy participants the classifier was at chance with pre-processing kept inside the cross-validation folds, and its best accuracy, 83%, came only when test participants entered the fitting; the paper does not say how it evaluated the model. On the neuroQWERTY test set no reading came near the reported AUC of 0.97, though the paper's subset could not be formed without medication records. The cohort counts reproduced, and the tests on predicted probabilities matched only because they group participants by those predictions. Minor claims on latency features, LDA, weighting and short typing samples did not reproduce.
None of the paper's main findings could be tested in this data, because the dataset lacks the recordings behind them. That covers the larger cAMP responses to PGE1 and forskolin in non-raft membrane, the higher basal cAMP there, and the stronger effects of PDE2 and PDE4 inhibition near the membrane than i
[... 74 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/n.txt <<'E'
Five claims reproduced on the dataset, eight partially and three not reproduced; none is blocked. All 16 outcomes rest on an assumption, as the paper links no code and leaves open the pointwise test, the baseline value, the Hjorth neighbours, the treatment of removed channels and the components rejected by eye, which give 64 combinations; where a criterion asks for one combination the best of the 64 decides, and elsewhere the main readings do. Three are marked seed sensitive: `fig5-repeatability-duration`, `fig6-no-common-early-epoch` and `hjorth-does-not-change-results`. Both verification rounds agreed with all 16 outcomes and nothing was proposed after the second, so there was no third round. It pins version 1.0.2. The paper, Freedberg et al., "Identifying site- and stimulation-specific TMS-evoked EEG potentials using a quantitative cosine similarity metric" (PLoS ONE, doi:10.1371/journal.pone.0216185), gives 20 healthy volunteers active and sham single-pulse TMS over left M1, left posterior parietal cortex (PPC) and right DLPFC, compares the scalp patterns of the evoked potentials (TEPs) by cosine similarity, and reports that only components before about 80 ms differ across sites and between active and sham. The claims were written from the version of record, with values read off Figures 5 and 6 where the text gives none. Every claim could be tested. The maps of the six conditions converge as described (mean correlation 0.11, 0.03 and 0.05 at 20, 40 and 60 ms, 0.88 at 80 ms and 0.92 to 0.93 from 100 to 200 ms), repeatability peaks at 22, 19 and 19 ms, and it drops at a mean of 137 ms against 136. The other two reproduced claims have thin support: `fig6-similarity-decay` holds in 1 of 64 combinations (273.2 ms against 263) and `fig6-m1-dlpfc-dissimilar-until-112` in 2, while the main combination gives 203 ms and 60 ms. Among the partial outcomes, active amplitudes are 13.0, 12.5 and 25.8 uV against 13.9, 12.9 and 23.0, sham is below active at every site but 11 to 13% under the paper's values, and a first epoch common to all six comparisons appears in 2 of 64 combinations and a second in none. `fig5-repeatability-duration` and `early-components-site-specific` are not reproduced because of the wording of the Methods and not for an absent effect: clusters are sized by summed p-values, as the paper says twice, which can drop a strong cluster, such as the M1 one from 15 to 277 ms. The usual summed statistic, shown as a variant that does not decide, would change three of the 16 outcomes, making the first of these partial and `early-components-site-specific` and `fig6-rise-onsets` reproduced. `fig6-early-similarity-by-comparison` is not reproduced, as M1-DLPFC has early similarity where the paper has none and two comparisons that should have it do not. Four outcomes also depend on what the first ICA round rejects: with only the pulse rule on, as in the example script of the TESA toolbox, the sham amplitudes (11.0, 12.5 and 17.2 uV) would be reproduced, early similarity and the M1-DLPFC onset partial and the rise onsets not reproduced. The author put that reading to a reader in `questions/freedberg-2020.yaml`, who left the claims file as it was, so it does not decide. Round 1 found that 44 of the 185 entries of the author's review of components by eye were not applied, that the summed p-values drop strong clusters, that the best of 64 has no allowance for the number tried and that the ICA reading needed disclosure; the cause of the first was a covariance summed in single precision, which left up to five components of rounding noise per recording, and its correction changed no outcome. Round 2 found counts in the text that differed from the outputs, traced to numerical libraries that choose their routines by processor, and statements that were too strong; the arithmetic was fixed, the statements were corrected and a check with other rounding was added, in which no outcome compared changed but up to 5 of 64 combinations did. The author's notebook took about 26 minutes and streamed 48 GB, and the last run took 39 minutes. No full run failed.

All findings on the data are minor. The dataset has no README, participants, events or electrodes file, the event R128 that marks the pulses is not described, and age, sex, stimulation intensity and the order of the sites are missing. All 120 `.set` files name a data file that is not in the dataset, so a reader that follows the header fails until it is given the `.fdt` with the `.set` file's own name. The active M1 recording of sub-07 has 104 markers and 101 usable pulses, where the paper gives 150, and nothing says that it is short. Nine R128 markers in four recordings (sub-02, sub-07 and sub-15 active M1, sub-19 active PPC) have no TMS pulse behind them and are not flagged. In five recordings, of sub-05 (two), sub-10, sub-18 and sub-19, an electrode is at the amplifier's limit for over half of the time before the pulses, with no status column to say so. In the paper, the cluster test as described does not reliably give Figure 5: under the first seed none of the 64 combinations keeps all three sites from 15 ms, where 59 do with the summed statistic. The Results give a first onset of about 30 ms to active-to-active and about 89 ms to active-to-sham comparisons, and Figure 6 shows the reverse; 14 of 64 combinations have the order of the figure and none has the means of the text. The questions put to the paper's authors are whether clusters were sized by p-values or by the test statistic, with which pointwise test and baseline; which channels and components were removed, by which rules, whether the channels were interpolated and which Hjorth neighbours were used; how the latencies of 136, 90 and 196 ms and the peak-to-peak amplitude were measured; and which order of first onsets is meant.

The author's points on the protocol: taking the best of several combinations is defined only for "reproduced", and it was applied to partial outcomes too, where the share of combinations could be asked for; it is unclear when `assumed` applies to such an outcome, and it was set for all of them; the paper's literal test conflicts with the article it cites, and the claims file was followed with the other test shown beside it; seeds are given per claim though many claims share curves, and the seeds of two claims were used for all; seed sensitivity is not defined for a best-of outcome, and the outcome was compared across seeds though the combinations behind it can change; the rule against embedded numbers conflicts with a review by eye, which was kept as a list in `tep.py` with fingerprints checked against the data; `measured` cannot hold a missing value, and it was left out where an expected quantity had no result; the drop claim needs an end of significance that the test does not give, and the summed statistic's end was used with the paper's run as well; the ban on downloads does not mention derived results, of which about 4 GB were cached during development; and any edit to the text forces a full re-run, which cost 26 minutes for one count in a markdown cell.
E
{ echo "# freedberg-2020, Freedberg et al. 2020"; echo; fold -s -w 79 $TMPDIR/n.txt | sed 's/ *$//'; } > docs/pilot-notes/freedberg-2020-01.md
cat > summaries/freedberg-2020-01.md <<'E'
The paper's main conclusion, that only TEP components before about 80 ms differ between stimulation sites and between active and sham TMS, did not hold up in this data under the test the paper describes. The later similarity shared by all conditions was missing, most likely because the Methods size clusters by summed p-values, which can discard strong effects; the usual cluster statistic would recover it. The reported duration of within-condition repeatability failed for the same reason. Repeatability did peak right after the pulse and drop near 136 ms, and scalp maps converged by 100 ms, as reported. Amplitudes and the finer timing of similarity matched only partly or in few analysis variants.
E
wc -w summaries/freedberg-2020-01.md docs/pilot-notes/freedberg-2020-01.md docs/pilot-notes/a[bdgik]*-20*.md
grep -n -i "rather\|—\|\*\*" docs/pilot-notes/freedberg-2020-01.md summaries/freedberg-2020-01.md; git status --short docs summaries; head -12 docs/pilot-notes/freedberg-2020-01.md
```

```
113 summaries/freedberg-2020-01.md
 1208 docs/pilot-notes/freedberg-2020-01.md
 1312 docs/pilot-notes/abramson-2023-01.md
 1134 docs/pilot-notes/adams-2017-01.md
 1227 docs/pilot-notes/agarwal-2018-01.md
 1230 docs/pilot-notes/aimon-2019-01.md
 1422 docs/pilot-notes/aksenov-2026-01.md
 7646 total
?? docs/pilot-notes/freedberg-2020-01.md
?? summaries/freedberg-2020-01.md
# freedberg-2020, Freedberg et al. 2020

Five claims reproduced on the dataset, eight partially and three not
reproduced; none is blocked. All 16 outcomes rest on an assumption, as the
paper links no code and leaves open the pointwise test, the baseline value,
the Hjorth neighbours, the treatment of removed channels and the components
rejected by eye, which give 64 combinations; where a criterion asks for one
combination the best of the 64 decides, and elsewhere the main readings do.
Three are marked seed sensitive: `fig5-repeatability-duration`,
`fig6-no-common-early-epoch` and `hjorth-does-not-change-results`. Both
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
sed -i 's/and the seeds of two claims were used for all;/and the seeds of two claims were used for those that share them;/' $TMPDIR/n.txt
{ echo "# freedberg-2020, Freedberg et al. 2020"; echo; fold -s -w 79 $TMPDIR/n.txt | sed 's/ *$//'; } > docs/pilot-notes/freedberg-2020-01.md
cat docs/pilot-notes/freedberg-2020-01.md; grep -c "assumed: true" attempts/freedberg-2020-01.yaml; git diff --stat
```

```
# freedberg-2020, Freedberg et al. 2020

Five claims reproduced on the dataset, eight partially and three not
reproduced; none is blocked. All 16 outcomes rest on an assumption, as the
paper links no code and leaves open the pointwise test, the baseline value,
the Hjorth neighbours, the treatment of removed channels and the components
rejected by eye, which give 64 combinations; where a criterion asks for one
combination the best of the 64 decides, and elsewhere the main readings do.
Three are marked seed sensitive: `fig5-repeatability-duration`,
`fig6-no-common-early-epoch` and `hjorth-does-not-change-results`. Both
verification rounds agreed with all 16 outcomes and nothing was proposed after
the second, so there was no third round. It pins version 1.0.2. The paper,
Freedberg et al., "Identifying site- and stimulation-specific TMS-evoked EEG
potentials using a quantitative cosine similarity metric" (PLoS ONE,
doi:10.1371/journal.pone.0216185), gives 20 healthy volunteers active and sham
single-pulse TMS over left M1, left posterior parietal cortex (PPC) and right
DLPFC, compares the scalp patterns of the evoked potentials (TEPs) by cosine
similarity, and reports that only components before about 80 ms differ across
sites and between active and sham. The claims were written from the version of
record, with values read off Figures 5 and 6 where the text gives none. Every
[... 80 more lines not kept]
```

**Agent**

Both files are written. `targets/dandisets.json` has no entry for ds001849 (it is listed only in `targets/openneuro.json`), so the notes say nothing about a CatalystNeuro conversion.

# freedberg-2020, Freedberg et al. 2020

Five claims reproduced on the dataset, eight partially and three not reproduced; none is blocked. All 16 outcomes rest on an assumption, as the paper links no code and leaves open the pointwise test, the baseline value, the Hjorth neighbours, the treatment of removed channels and the components rejected by eye, which give 64 combinations; where a criterion asks for one combination the best of the 64 decides, and elsewhere the main readings do. Three are marked seed sensitive: `fig5-repeatability-duration`, `fig6-no-common-early-epoch` and `hjorth-does-not-change-results`. Both verification rounds agreed with all 16 outcomes and nothing was proposed after the second, so there was no third round. It pins version 1.0.2. The paper, Freedberg et al., "Identifying site- and stimulation-specific TMS-evoked EEG potentials using a quantitative cosine similarity metric" (PLoS ONE, doi:10.1371/journal.pone.0216185), gives 20 healthy volunteers active and sham single-pulse TMS over left M1, left posterior parietal cortex (PPC) and right DLPFC, compares the scalp patterns of the evoked potentials (TEPs) by cosine similarity, and reports that only components before about 80 ms differ across sites and between active and sham. The claims were written from the version of record, with values read off Figures 5 and 6 where the text gives none. Every claim could be tested. The maps of the six conditions converge as described (mean correlation 0.11, 0.03 and 0.05 at 20, 40 and 60 ms, 0.88 at 80 ms and 0.92 to 0.93 from 100 to 200 ms), repeatability peaks at 22, 19 and 19 ms, and it drops at a mean of 137 ms against 136. The other two reproduced claims have thin support: `fig6-similarity-decay` holds in 1 of 64 combinations (273.2 ms against 263) and `fig6-m1-dlpfc-dissimilar-until-112` in 2, while the main combination gives 203 ms and 60 ms. Among the partial outcomes, active amplitudes are 13.0, 12.5 and 25.8 uV against 13.9, 12.9 and 23.0, sham is below active at every site but 11 to 13% under the paper's values, and a first epoch common to all six comparisons appears in 2 of 64 combinations and a second in none. `fig5-repeatability-duration` and `early-components-site-specific` are not reproduced because of the wording of the Methods and not for an absent effect: clusters are sized by summed p-values, as the paper says twice, which can drop a strong cluster, such as the M1 one from 15 to 277 ms. The usual summed statistic, shown as a variant that does not decide, would change three of the 16 outcomes, making the first of these partial and `early-components-site-specific` and `fig6-rise-onsets` reproduced. `fig6-early-similarity-by-comparison` is not reproduced, as M1-DLPFC has early similarity where the paper has none and two comparisons that should have it do not. Four outcomes also depend on what the first ICA round rejects: with only the pulse rule on, as in the example script of the TESA toolbox, the sham amplitudes (11.0, 12.5 and 17.2 uV) would be reproduced, early similarity and the M1-DLPFC onset partial and the rise onsets not reproduced. The author put that reading to a reader in `questions/freedberg-2020.yaml`, who left the claims file as it was, so it does not decide. Round 1 found that 44 of the 185 entries of the author's review of components by eye were not applied, that the summed p-values drop strong clusters, that the best of 64 has no allowance for the number tried and that the ICA reading needed disclosure; the cause of the first was a covariance summed in single precision, which left up to five components of rounding noise per recording, and its correction changed no outcome. Round 2 found counts in the text that differed from the outputs, traced to numerical libraries that choose their routines by processor, and statements that were too strong; the arithmetic was fixed, the statements were corrected and a check with other rounding was added, in which no outcome compared changed but up to 5 of 64 combinations did. The author's notebook took about 26 minutes and streamed 48 GB, and the last run took 39 minutes. No full run failed.

All findings on the data are minor. The dataset has no README, participants, events or electrodes file, the event R128 that marks the pulses is not described, and age, sex, stimulation intensity and the order of the sites are missing. All 120 `.set` files name a data file that is not in the dataset, so a reader that follows the header fails until it is given the `.fdt` with the `.set` file's own name. The active M1 recording of sub-07 has 104 markers and 101 usable pulses, where the paper gives 150, and nothing says that it is short. Nine R128 markers in four recordings (sub-02, sub-07 and sub-15 active M1, sub-19 active PPC) have no TMS pulse behind them and are not flagged. In five recordings, of sub-05 (two), sub-10, sub-18 and sub-19, an electrode is at the amplifier's limit for over half of the time before the pulses, with no status column to say so. In the paper, the cluster test as described does not reliably give Figure 5: under the first seed none of the 64 combinations keeps all three sites from 15 ms, where 59 do with the summed statistic. The Results give a first onset of about 30 ms to active-to-active and about 89 ms to active-to-sham comparisons, and Figure 6 shows the reverse; 14 of 64 combinations have the order of the figure and none has the means of the text. The questions put to the paper's authors are whether clusters were sized by p-values or by the test statistic, with which pointwise test and baseline; which channels and components were removed, by which rules, whether the channels were interpolated and which Hjorth neighbours were used; how the latencies of 136, 90 and 196 ms and the peak-to-peak amplitude were measured; and which order of first onsets is meant.

The author's points on the protocol: taking the best of several combinations is defined only for "reproduced", and it was applied to partial outcomes too, where the share of combinations could be asked for; it is unclear when `assumed` applies to such an outcome, and it was set for all of them; the paper's literal test conflicts with the article it cites, and the claims file was followed with the other test shown beside it; seeds are given per claim though many claims share curves, and the seeds of two claims were used for those that share them; seed sensitivity is not defined for a best-of outcome, and the outcome was compared across seeds though the combinations behind it can change; the rule against embedded numbers conflicts with a review by eye, which was kept as a list in `tep.py` with fingerprints checked against the data; `measured` cannot hold a missing value, and it was left out where an expected quantity had no result; the drop claim needs an end of significance that the test does not give, and the summed statistic's end was used with the paper's run as well; the ban on downloads does not mention derived results, of which about 4 GB were cached during development; and any edit to the text forces a full re-run, which cost 26 minutes for one count in a markdown cell.

---

The paper's main conclusion, that only TEP components before about 80 ms differ between stimulation sites and between active and sham TMS, did not hold up in this data under the test the paper describes. The later similarity shared by all conditions was missing, most likely because the Methods size clusters by summed p-values, which can discard strong effects; the usual cluster statistic would recover it. The reported duration of within-condition repeatability failed for the same reason. Repeatability did peak right after the pulse and drop near 136 ms, and scalp maps converged by 100 ms, as reported. Amplitudes and the finer timing of similarity matched only partly or in few analysis variants.

## End of run

14 turns, 1 minutes, $1.06 at API prices, result: success.
