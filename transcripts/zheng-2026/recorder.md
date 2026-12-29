# zheng-2026 · recorder · run 51964109215

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5; for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "=== $f"; cat $f; done; echo; python tools/readme_row.py zheng-2026; ls -la transcripts/zheng-2026 summaries | head -60; wc attempts/zheng-2026-01.yaml claims/zheng-2026.yaml transcripts/zheng-2026/*report.md
```

```
<persisted-output>
Output too large (40.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d7710391-9b27-4450-97bb-ff23cfdbe422/tool-results/b0s19nudv.txt

Preview (first 2KB):
docs/pilot-notes/adams-2017-01.md
docs/pilot-notes/aimon-2019-01.md
docs/pilot-notes/alasfour-2024-01.md
docs/pilot-notes/allen-2026-01.md
docs/pilot-notes/alonso-2020-01.md
=== docs/pilot-notes/adams-2017-01.md
# adams-2017, Adams et al. 2017

Three claims reproduced on the dataset and seven not reproduced; the four
claims that also use the neuroQWERTY MIT-CSXPD dataset (PhysioNet nqmitcsxpd,
`with_inputs`) are counted apart, with one reproduced and three not
reproduced, and `group-b-subset`, on that dataset alone (`data: elsewhere`),
is blocked as `metadata_insufficient`. Three outcomes rest on an assumption:
`table3-analysis-subset`, that a PD participant with an empty Impact field
counts as Mild, and `individual-features-unreliable` and
`under-400-words-sufficient`, on the readings and cleaning used where the
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
def w(o):
    if isinstance(o,dict):
        if any('ds008610' in str(v) for v in o.values() if not isinstance(v,(dict,list))): print(json.dumps(o,indent=1))
        for k,v in o.items():
            if 'ds008610' in k: print(k,json.dumps(v,indent=1))
            w(v)
    elif isinstance(o,list):
        for v in o: w(v)
w(d)
E
cat docs/pilot-notes/knierim-2000-02.md | head -3
```

```
# 001754 again, on the fixed draft (2026-10-15)

The first repeat attempt, under the rules added for it (docs/agents/author-again.md).
```

**Agent calls Read**

```json
{
 "file_path": "attempts/zheng-2026-01.yaml"
}
```

**Agent calls Read**

```json
{
 "file_path": "claims/zheng-2026.yaml"
}
```

**Agent calls Read**

```json
{
 "file_path": "transcripts/zheng-2026/author-report.md"
}
```

```
1	# Claims for Zheng et al. (2026), "Transcranial focused ultrasound modulates spiking, LFP, and
2	# BOLD activity in the primate thalamus", Nature Communications, on OPENNEURO:ds008610.
3	#
4	# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub
5	# Actions"), 2026-12-26, protocol as stated in docs/protocol.md.
6	#
7	# Text read: the version of record as served by Europe PMC (PMC13500481, open access JATS,
8	# flattened), with its Results, figure legends, Discussion and Methods, and the Supplementary
9	# Information PDF (Figures S1 to S7, Tables S1 to S5), whose pages were also viewed. The images
10	# of the main figures were not available to the reader: anything shown only as a mark in a main
11	# figure (which 50-ms columns carry asterisks in Figure 3, the unmarked comparisons of Figure
12	# 6c and 6e to 6i) is named as unseen where it matters.
13	#
14	# Code: the paper links none and has no code availability statement. It says "custom-written
15	# codes in Matlab" with FieldTrip, Offline Sorter, NeuroExplorer and GraphPad Prism 10. The
16	# figshare record it cites (doi:10.6084/m9.figshare.32329938) lists source-data spreadsheets for
17	# Figures 1 to 6, S4 and S6 and no code. The spreadsheets were not opened.
18	#
19	# What the reader knew of the dataset: its title and the description (README) shown on its
20	# archive page, and, from the registry's target list, its counts of files by type. No data,
[... 854 more lines not kept]
```

```
1	The attempt on Zheng et al. (2026) is finished. Of the 31 claims, 12 are reproduced, 6 partially reproduced, 3 not reproduced and 10 blocked. The entry passes its checks and runs cleanly, and the handover folder is written. Nothing is committed.
2	
3	## 1. Outcomes
4	
5	"Assumed" means the outcome rests on a method choice the paper leaves open. Claims marked † were tested only on the authors' processed values on Figshare.
6	
7	| Claim | Outcome | Key numbers |
8	|---|---|---|
9	| source-data-trace-link (added by me) | Partially reproduced | 22 of 41 ultrasound, 5 of 5 tactile and 3 of 4 insula traces match a run |
10	| fig1d-vpl-stronger-faster-than-insula † | Partially reproduced, assumed | 0.340% at 8 s and 0.260% at 10 s; times outside tolerance |
11	| fig2c-tactile-lfp-onset-offset | Reproduced, assumed | 12.5 and 13.4 times baseline, against 1.78 in between |
12	| fig2d-fus-lfp-deflection | Reproduced, assumed | z 9.32 against 4.46, p = 4.9e-6 |
13	| fig2e-tactile-lfp-larger | Not reproduced, assumed | 13.10 against 9.81, p = 0.09; paper's own runs p = 0.79 |
14	| fig2f-tactile-lfp-faster | Partially reproduced, assumed | p < 0.001; tactile valley outside tolerance |
15	| fig3-low-frequency-power-increase | Reproduced, assumed | peak at 5 Hz; 7 to 10 of 11 steps per signal |
16	| fig3i-beta-gamma-limited | Not reproduced, assumed | gamma higher at 0 ms; beta at 0, 50, 450 and 500 ms |
17	| fig3-early-phase-stronger | Reproduced | holds under all readings |
18	| figs4-window-comparison | Partially reproduced, assumed | 4 of 5 marked comparisons |
19	| fig3-tactile-fus-temporal-patterns | Reproduced, assumed | all 5 bands |
20	| fig4-channels-increase-rate † | Reproduced, assumed | 31 or 32 of 32 channels |
[... 69 more lines not kept]
```

```
1	schema_version: 3
2	id: zheng-2026-01
3	datasets:
4	- archive: openneuro
5	  id: ds008610
6	  version: 1.0.0
7	  doi: 10.18112/openneuro.ds008610.v1.0.0
8	  relation: primary
9	paper: doi:10.1038/s41467-026-75826-8
10	date: '2026-12-26'
11	entry: zheng-2026
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 1284 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/pilot-notes/adams-2017-01.md docs/pilot-notes/aimon-2019-01.md docs/pilot-notes/alasfour-2024-01.md
```

```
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
ensemble of eight scikit-learn classifiers, and reports 100% sensitivity,
[... 274 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/pilot-notes/allen-2026-01.md docs/pilot-notes/alonso-2020-01.md; python tools/readme_row.py zheng-2026; ls transcripts/zheng-2026; ls summaries | head; ls -d summaries; wc -w docs/pilot-notes/*.md | tail -30
```

```
# allen-2026, Allen et al. 2026

Fifteen claims reproduced on the dataset, one partially, one not reproduced
and four blocked, all four for missing data; the ten transcriptomic claims,
whose reads and assembly are in NCBI SRA and TSA (`data: elsewhere`), are
counted apart, with seven reproduced, two partially and one not reproduced.
One outcome, `fig4a-pca`, rests on an assumption. The first verification round
agreed with 28 of the 31 outcomes and gave `fig2g-attack-willingness` as
reproduced where the record had not reproduced, and
`sfig3-prey-velocity-unchanged` and `rnaseq-assembly` as partially reproduced
where it had reproduced; the author took all three. The second round agreed
with all 31, and nothing was proposed after it, so there was no third round. It
pins version 439366, the only public version. The paper, Allen, Yan, Kuan et
al., "Neurometabolic rewiring in squid (Sepioteuthis lessoniana) optic lobes
drives behavioral plasticity and visual integration under environmental
acidification" (Communications Biology 9:229), rears bigfin reef squid at pH
8.2, with 7 days at pH 7.8 after 90 days (acute-OA) or at pH 7.8 from hatching
(chronic-OA), and reports a higher metabolic rate, lower ammonia excretion and
higher blood pH, PCO2 and [HCO3-] under chronic-OA, more time in the upper half
of the arena and longer hunts under acute-OA, fewer attacks on prey under both,
[... 246 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i -B3 -A25 'ds008610' targets/dandisets.json | head -80; ls targets; grep -rl ds008610 targets; head -c 1500 targets/dandisets.json; grep -c catalystneuro targets/dandisets.json
```

```
contributors.yaml
crcns.json
dandisets.json
description_papers.yaml
dryad.json
ebrains.json
ebrains_choices.yaml
figshare.json
openneuro.json
osf.json
physionet.json
pilot.yaml
reuse.yaml
reuse_datasets.json
sparc.json
zenodo.json
targets/openneuro.json
{
 "schema_version": 1,
 "generated": "2026-12-21T00:16:19+00:00",
[... 55 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/zheng-2026; for f in $(ls *-report.md | grep -v '^author-report'); do echo "=== $f"; cat $f; done | head -c 29000
```

```
=== author-revise-1-report.md
The round-1 revision of `zheng-2026-01` is finished: every point in the verifier's report is fixed or answered. The entry re-ran cleanly in about 130 s, its checks give 0 errors, and nothing is committed.

## Outcomes
There are now 10 reproduced, 8 partially reproduced, 3 not reproduced and 10 blocked. Two changed:

- **`fig6j-insula-fus-spiking`: reproduced to partially reproduced.** The verifier was right. The three "raised" bins were an error of mine: the direction came from the mean, but by rank those bins are lower. The mean rate is still higher when compared within units (p = 0.0034). Using that paired test is recorded as an assumption.
- **`fig6-remote-similar-to-direct`: reproduced to partially reproduced.** The verifier had agreed with "reproduced, weakly", so round 2 should look at this one. In the better-identified set of runs described below, time to peak differs (p = 0.024).

`fig1d-vpl-stronger-faster-than-insula` stays partially reproduced but no longer rests on an assumption. My earlier curve fit was a poor local solution, and the best fit agrees with the paper that the VPL peaks first.

## New finding
- **Trials left out:** in 23 of the 35 runs that can be identified, the paper's averages leave out 1 to 6 trials, and the paper does not mention this.
- **More runs identified:** allowing for this, 26 of the paper's 41 ultrasound runs are in the dataset, up from 22. The other 15 match nothing I tried.
- **One rule for run sets:** these runs, with only the trials the paper kept, are now used for every LFP claim where the run sets disagree. This fixes the inconsistency the verifier found.

## Added or corrected
- **`fig2e` and `fig2f`:** both tactile search windows are shown side by side. `fig2e` now uses the 0–500 ms window from the criterion and is still not reproduced (p = 0.159). It would be reproduced on all of the dataset's runs with that window, and the conclusion says so.
- **Outputs the verifier asked for:**
  - who
[... 258 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n '/^3. \*\*Finding 8/,$p' transcripts/zheng-2026/verifier-2-report.md; echo; grep -n -B3 -A40 ds008610 targets/openneuro.json; grep -c 'assumed: true' attempts/zheng-2026-01.yaml; cat tools/readme_row.py | head -80
```

```
3. **Finding 8:** "21 files have 96 channels, of which 33 to 96 hold only zeros, and channels.tsv marks them good". The Summary says "64 empty channels in 21 files are marked good". Cell 11 checks one file, and only its first 20 s. Check all 21 or limit the wording.
4. **Record, fig3-low-frequency-power-increase:** "The 4 Hz grid gives the same outcome." Cell 36 prints only step counts for that grid. The outcome also needs the spectral peak below 10 Hz, which is not printed.
5. **Record, fig3-tactile-fus-temporal-patterns:** "The gamma difference at every step comes partly from the baseline". Plausible, but cell 49 prints no FUS–tactile comparison with the shortened baseline.
6. **Cell 64:** "up to 69 of 102 units, from different channels and trials". No output gives the channels of the Figure 5 units.

**Incomplete**

7. **Finding 1:** "Nothing in the files says so". The identical start times in the NWB files reveal it, and cell 7 finds the pairs that way. "No file states it" would be accurate.
8. **Cells 28 and 29:** The amplitude panel shows set A with the 0–50 ms window (tactile 8.2 to 20.5). The adopted reading is set C with 0–500 ms. Neither the figure nor the text says so.
9. **Cell 70:** It explains the 20 lowered tactile bins as a bias of the unpaired test. The paired test also lowers 15 of the 20 (cell 69), which is not mentioned. The claim is unaffected.

I found no other unsupported sentence in the "Result" conclusions, Summary, README or notes.

**My round-1 reasons.** The record states them faithfully, though condensed. Three remarks:
- **figs4:** My statement that alpha early fails (p = 0.12) was wrong. The failing comparison is theta late (p = 0.118), and alpha early is p = 0.027 (cell 46). The author's correction is right.
- **fig6-remote:** `agrees: true` refers to the earlier outcome, "reproduced". The response says that it changed.
- **Omitted:** My two remarks on the claims file are missing: the unopened spreadsheets, and Figure 1b called group-
[... 184 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat summaries/README.md; for f in adams-2017-01 aimon-2019-01 allen-2026-01 zhao-2024-01; do echo "== $f"; cat summaries/$f.md; done; ls docs/pilot-notes/zheng-2026* summaries/zheng-2026*; grep -l "elsewhere" docs/pilot-notes/*.md | xargs grep -l with_inputs | tail -3
```

```
# Attempt summaries

One file per attempt, `summaries/<attempt id>.md`: a paragraph of at most five sentences, written by the recorder (docs/agents/recorder.md, step 2) and shown at the top of the dataset's page.
== adams-2017-01
The paper's main finding, near-perfect detection of early Parkinson's disease from keystroke timing, did not hold up in this data. On the 53 Tappy participants the classifier was at chance with pre-processing kept inside the cross-validation folds, and its best accuracy, 83%, came only when test participants entered the fitting; the paper does not say how it evaluated the model. On the neuroQWERTY test set no reading came near the reported AUC of 0.97, though the paper's subset could not be formed without medication records. The cohort counts reproduced, and the tests on predicted probabilities matched only because they group participants by those predictions. Minor claims on latency features, LDA, weighting and short typing samples did not reproduce.
== aimon-2019-01
Of the paper's main findings, the correlation of global brain activity with walking and the components that track turning, with inverted V components leading claw-like ones, held up in this data. The turning results take the component shapes from colours in the authors' code, and the lead rests on 2 of the paper's 6 pairs. The regional maps of responses to odor, light, walking, grooming and turning, the match of components to anatomy and the ArcLight voltage findings could not be tested, mainly because the template alignment and region masks are not deposited. Several recordings are also missing, among them the norpA, Cha-Gal4 and GFP control flies. Two methods details, photobleaching and the point spread function, held up.
== allen-2026-01
The paper's main physiological and behavioural findings on squid reared under ocean acidification hold up in this data: chronic exposure raises metabolic rate and blood PCO2 and bicarbonate and lowers ammonia excretion, acutely exposed squi
[... 7 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '3090,3180p' targets/openneuro.json; grep -c '"catalystneuro"' targets/openneuro.json; grep -n 'first\b.*author\|authors' claims/zheng-2026.yaml | head -5
```

```
"layout": {
    "CHANGES": {
     "files": 1,
     "size": 41
    },
    "README.md": {
     "files": 1,
     "size": 3021
    },
    "channels.tsv": {
     "files": 65,
     "size": 110369
    },
    "coordsystem.json": {
     "files": 7,
     "size": 4641
    },
    "dataset_description.json": {
     "files": 1,
     "size": 1549
[... 72 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json
d=json.load(open('targets/openneuro.json'))
for t in d['targets']:
    if t['id']=='ds008610': print({k:v for k,v in t.items() if k in('papers','catalystneuro','authors','contributors')}, list(t))
print(sum('catalystneuro' in t for t in d['targets']), len(d['targets']))
E
```

```
{'papers': [{'doi': '10.1038/s41467-026-75826-8', 'title': 'Transcranial focused ultrasound modulates spiking, LFP, and BOLD activity in the primate thalamus', 'relation': 'metadata', 'resource_type': 'JournalArticle', 'preprint': False, 'pmid': '42481515', 'pmcid': 'PMC13500481'}], 'catalystneuro': []} ['id', 'name', 'url', 'doi', 'published_version', 'git_commit', 'versions', 'latest', 'published', 'license', 'bids_version', 'modalities', 'subjects', 'sessions', 'tasks', 'asset_count', 'size_gb', 'snapshot_size_gb', 'data_standards', 'validation', 'events', 'derivatives', 'layout', 'files', 'readme', 'species', 'approaches', 'keywords', 'papers', 'catalystneuro']
22 22
```

**Agent**

The dataset is listed in `targets/openneuro.json`, not `targets/dandisets.json`. Its `catalystneuro` field is empty, so the notes won't have a conversion sentence. I'm writing both files now.

**Agent calls Bash**

```bash
cat > docs/pilot-notes/zheng-2026-01.md <<'E'
# zheng-2026, Zheng et al. 2026

Four claims reproduced on the dataset, two partially, two not reproduced and
ten blocked, all ten for missing data; the five claims that also use the
authors' source data on Figshare (`with_inputs`) are counted apart, with two
reproduced, two partially and one not reproduced, as are the seven tested on
that source data alone (`data: elsewhere`), with four reproduced and three
partially, and the link claim `source-data-trace-link`, which the author added,
is partially reproduced. Thirteen outcomes rest on an assumption, most on which
runs, channels and trials the paper used and on taking LFP power from the
run-averaged trace. The first verification round agreed with 30 of the 31
outcomes and gave `fig6j-insula-fus-spiking` as partially reproduced where the
record had reproduced; the author took it, and also moved
`fig6-remote-similar-to-direct` from reproduced to partially reproduced on a
newly identified set of runs. The second round agreed with all 31, and nothing
was proposed after it, so there was no third round. It pins version 1.0.0, the
only version. The paper, Zheng et al., "Transcranial focused ultrasound
modulates spiking, LFP, and BOLD activity in the primate thalamus" (Nature
Communications, doi:10.1038/s41467-026-75826-8), aims ultrasound at the
thalamic VPL nucleus or the posterior insula of anesthetized monkeys and
reports BOLD increases in both regions, a slow LFP deflection with a power
increase mainly below 10 Hz, spiking sustained through the 500 ms of
stimulation where touch gives brief spiking at onset and offset, and similar
VPL responses when the insula is the target. The LFP claims could be tested on
the dataset and the spiking claims only on the authors' processed values; the
fMRI activation, targeting, unit fraction, pulse locking, simulation and
heating claims could not be tested, nor could the correspondence of the three
signals, which needs the fMRI. The claims were written from the version of
record and its supplement, without the images of the main figures; the paper
links no code. Each LFP claim was run on all 31 distinct ultrasound runs on the
VPL, on 22 runs matched to a deposited trace and on 26 runs with only the
trials the paper kept, and the last set decides where they differ. The
ultrasound deflection reproduces (valley -17.9 uV at 121 ms, peak 7.2 uV at 345
ms, amplitude z 9.04 against 4.46 without ultrasound, p = 2.3e-06), as do the
low-frequency power increase, with its largest change at 5 Hz, and its stronger
early phase. `fig2e-tactile-lfp-larger` is not reproduced (13.00 against 9.44, p
= 0.159), though all runs would reproduce it (p = 0.036);
`fig3i-beta-gamma-limited` fails because gamma is higher with ultrasound at 0
and 50 ms and beta at five steps other than 100 ms; and
`fig6c-time-to-valley-differs` gives p = 0.0625, and 0.0665 on all 41 deposited
traces, so the number of runs does not explain it. `fig2f-tactile-lfp-faster` is
partial by a judgement that departs from the letter of the criterion, as the
time to peak is shorter only with a 50 ms tactile window that nearly forces it.
The insula LFP claim `fig6b-insula-fus-lfp-power` reproduces on 4 runs (p =
0.0286) and only with evoked power as a share of all steps, and the difference
in time to peak behind `fig6-remote-similar-to-direct` (p = 0.024) is confounded
with subject and day. On the source data, sustained against phasic spiking and
the lower baseline rate reproduce, the higher maximum rate is partial with a
median difference of 2.0 against the printed interval of 12.64 to 30, and the
BOLD peaks come in the paper's order and amplitude but at 8 and 10 s against
6.32 and 8.157 s. Round 1 found that the bin test took its direction from the
mean and not the ranks, that the tactile window and the run set were not
applied by one rule, that the power normalisation was not declared for each
claim and that the double gamma fit might be a poor local solution; in reply
the test was corrected, one rule was set for all claims, chance levels from
shuffled labels were added, and the fit was run from 144 starting points, which
put the VPL peak before the insula's. Round 2 found sentences the outputs did
not support, among them that too few thalamus runs might explain the fig6c
failure, which was withdrawn. The author asked a reader no questions. The
author's attempt took about 52 minutes, and the notebook ran in about 2.5
minutes, and in 147 s at the end. The first full notebook run failed on a
dropped connection, and retries were added.

23 of the 31 distinct ultrasound recordings on the VPL are deposited twice,
under ses-ieeg01 and ses-ieeg02, with the same start time and an identical LFP
array, seven of them with different run numbers; no file states it, and pooling
the sessions counts these runs twice (critical). The dataset holds no spikes,
although the README describes a spikes dataset: all 65 files hold only the 1-kHz
LFP, and there are no control runs without ultrasound, of which the paper has 15
(major). Of the paper's 41 ultrasound runs, 26 can be identified in the dataset
and 15 match nothing; at least 10 are absent, and nothing says which runs the
paper used (major). One ultrasound run (sub-01, 2023-09-13T20:43:26) has a 12 to
30 Hz oscillation during stimulation at 4815 times baseline power, which the
files do not mention; the paper's own average leaves out three of its trials,
without which the largest rise is 12.6 times (major). The events tables give
tactile events a duration of 0.02 s where the paper says 500 ms and the LFP has
an offset response at 550 to 600 ms (major), and no file gives the ultrasound
pressure or the steering target of a run (major). The species of sub-01 is
Macaca fascicularis in participants.tsv and Macaca mulatta in the NWB files; 21
files have 96 channels, of which 33 to 96 hold only zeros and are marked good;
the iEEGReference field says TODO; and one session label covers recordings of up
to three days, months apart (all minor). In the paper, 23 of the 35 runs that
can be identified have 1 to 6 trials left out of the deposited average (55 of
1075 in all) with no exclusion mentioned; spreads printed as SEM are standard
deviations of the deposited run values; the Discussion gives spiking latencies
of 100 ms or more, while the deposited rates rise in the first 20-ms bin; 34 of
the 102 ultrasound-responsive units come from recordings of 5 trials, where the
Methods state 20 to 50, and the higher maximum rate rests on them; the deposited
values of Figure 5d give a median difference of -0.48 and U = 6904.5 where the
paper prints -0.3733 and 5946; and Figure 1b is called both group-level and from
one subject. Up to 69 of the 102 ultrasound units have a spike in the same 2-ms
bin, more than chance, which can come from a stimulus-locked artefact, one
signal on several channels or repeated units, and the binned rates cannot say
which. The questions put to the paper's authors are how the runs, channels and
trials were chosen, in which windows the tactile valley and peak were searched
and how the amplitude was z-scored, whether power was computed on the run
average or on single trials and with which total, which bound made a unit
responsive and how spike latency was measured, how the double gamma function was
fitted, which bin width and estimate were used for Figure 5e, and whether spikes
were checked for coincidence across channels.

The author's points on the protocol: it calls authors' data in a second archive
one of the paper's datasets but also says to list it under `inputs`, which was
done; it does not settle who sets the `data` field, which the claims file left
at its default and the author set; its rule to block claims that depend on a
blocked claim was not followed for the spike claims, as the selected units are
deposited, and this was recorded as a deviation; it does not say that a link
criterion must be written before looking at the data, and this one was written
after; it has no rule for choosing between run sets that disagree, and the
paper's identified runs were adopted with both shown; it does not say whether an
author may adopt a window the criterion does not list, which was done for the
tactile peak and marked as assumed; findings have no place for problems in an
outside input, and these were recorded as about the paper; and "Do not download
files" does not cover development caches, and derived run averages were kept in
the temporary folder.
E
cat > summaries/zheng-2026-01.md <<'E'
The paper's main LFP findings largely hold up in this data: ultrasound aimed at the thalamus evokes a slow deflection and raises power mainly below 10 Hz. Sustained spiking during ultrasound, against brief spiking to touch, also held up, but only on the authors' processed values, as the dataset has no spikes. The BOLD activation, and so its correspondence with spiking and LFP, could not be tested because no fMRI images or run values are deposited. The larger LFP response to touch did not reproduce on the runs matched to the paper, which does not say how runs and channels were chosen. Ultrasound on the insula also raised thalamic LFP power, but on only 4 runs, and its similarity to direct stimulation held only in part.
E
wc -w docs/pilot-notes/zheng-2026-01.md summaries/zheng-2026-01.md
grep -nE '—|–|\brather\b|\*\*' docs/pilot-notes/zheng-2026-01.md summaries/zheng-2026-01.md; awk 'length>80' docs/pilot-notes/zheng-2026-01.md; grep -n -i 'anesth\|isoflur' claims/zheng-2026.yaml; git status --short
```

```
1456 docs/pilot-notes/zheng-2026-01.md
 126 summaries/zheng-2026-01.md
1582 total
30:# Electrophysiology: two monkeys, isoflurane, 32-channel linear array (100 um spacing) in the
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
?? docs/pilot-notes/zheng-2026-01.md
?? scripts
?? summaries/zheng-2026-01.md
```

**Agent calls Bash**

```bash
cat > summaries/zheng-2026-01.md <<'E'
The paper's main LFP findings largely hold up in this data: ultrasound aimed at the thalamus evokes a slow deflection and raises power mainly below 10 Hz. Sustained spiking during ultrasound, against brief spiking to touch, also held up, but only on the authors' processed values, as the dataset has no spikes. The BOLD activation, and so its correspondence with spiking and LFP, could not be tested because no fMRI images are deposited. The larger LFP response to touch did not reproduce on the paper's identified runs; how runs and channels were chosen is not described. Ultrasound on the insula also raised thalamic LFP power, but its similarity to direct stimulation held only in part.
E
python - <<'E'
p='docs/pilot-notes/zheng-2026-01.md'
s=open(p).read()
a="thalamic VPL nucleus or the posterior insula of anesthetized monkeys and\nreports"
assert a in s
s=s.replace(a,"thalamic VPL nucleus or the posterior insula of monkeys and reports")
open(p,'w').write(s)
E
awk 'length>80' docs/pilot-notes/zheng-2026-01.md; wc -w summaries/zheng-2026-01.md; cat docs/pilot-notes/zheng-2026-01.md; git status --short --untracked-files=all docs summaries attempts claims entries
```

```
thalamic VPL nucleus or the posterior insula of monkeys and reports BOLD increases in both regions, a slow LFP deflection with a power
115 summaries/zheng-2026-01.md
# zheng-2026, Zheng et al. 2026

Four claims reproduced on the dataset, two partially, two not reproduced and
ten blocked, all ten for missing data; the five claims that also use the
authors' source data on Figshare (`with_inputs`) are counted apart, with two
reproduced, two partially and one not reproduced, as are the seven tested on
that source data alone (`data: elsewhere`), with four reproduced and three
partially, and the link claim `source-data-trace-link`, which the author added,
is partially reproduced. Thirteen outcomes rest on an assumption, most on which
runs, channels and trials the paper used and on taking LFP power from the
run-averaged trace. The first verification round agreed with 30 of the 31
outcomes and gave `fig6j-insula-fus-spiking` as partially reproduced where the
record had reproduced; the author took it, and also moved
`fig6-remote-similar-to-direct` from reproduced to partially reproduced on a
newly identified set of runs. The second round agreed with all 31, and nothing
was proposed after it, so there was no third round. It pins version 1.0.0, the
only version. The paper, Zheng et al., "Transcranial focused ultrasound
modulates spiking, LFP, and BOLD activity in the primate thalamus" (Nature
[... 98 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import textwrap
p='docs/pilot-notes/zheng-2026-01.md'
s=open(p).read().rstrip('\n').split('\n\n')
s=[s[0]]+[textwrap.fill(' '.join(b.split()),80,break_long_words=False,break_on_hyphens=False) for b in s[1:]]
open(p,'w').write('\n\n'.join(s)+'\n')
E
awk 'length>80' docs/pilot-notes/zheng-2026-01.md; head -c 1800 docs/pilot-notes/zheng-2026-01.md; git status --short docs summaries attempts claims entries
```

```
# zheng-2026, Zheng et al. 2026

Four claims reproduced on the dataset, two partially, two not reproduced and ten
blocked, all ten for missing data; the five claims that also use the authors'
source data on Figshare (`with_inputs`) are counted apart, with two reproduced,
two partially and one not reproduced, as are the seven tested on that source
data alone (`data: elsewhere`), with four reproduced and three partially, and
the link claim `source-data-trace-link`, which the author added, is partially
reproduced. Thirteen outcomes rest on an assumption, most on which runs,
channels and trials the paper used and on taking LFP power from the run-averaged
trace. The first verification round agreed with 30 of the 31 outcomes and gave
`fig6j-insula-fus-spiking` as partially reproduced where the record had
reproduced; the author took it, and also moved `fig6-remote-similar-to-direct`
from reproduced to partially reproduced on a newly identified set of runs. The
second round agreed with all 31, and nothing was proposed after it, so there was
no third round. It pins version 1.0.0, the only version. The paper, Zheng et
al., "Transcranial focused ultrasound modulates spiking, LFP, and BOLD activity
in the primate thalamus" (Nature Communications,
doi:10.1038/s41467-026-75826-8), aims ultrasound at the thalamic VPL nucleus or
the posterior insula of monkeys and reports BOLD increases in both regions, a
[... 6 more lines not kept]
```

**Agent**

I wrote `docs/pilot-notes/zheng-2026-01.md` and `summaries/zheng-2026-01.md`; nothing is committed. `ds008610` is not in `targets/dandisets.json`, so I used its entry in `targets/openneuro.json`. The `catalystneuro` field there is empty, so the second paragraph has no conversion sentence.

## Notes

# zheng-2026, Zheng et al. 2026

Four claims reproduced on the dataset, two partially, two not reproduced and ten blocked, all ten for missing data; the five claims that also use the authors' source data on Figshare (`with_inputs`) are counted apart, with two reproduced, two partially and one not reproduced, as are the seven tested on that source data alone (`data: elsewhere`), with four reproduced and three partially, and the link claim `source-data-trace-link`, which the author added, is partially reproduced. Thirteen outcomes rest on an assumption, most on which runs, channels and trials the paper used and on taking LFP power from the run-averaged trace. The first verification round agreed with 30 of the 31 outcomes and gave `fig6j-insula-fus-spiking` as partially reproduced where the record had reproduced; the author took it, and also moved `fig6-remote-similar-to-direct` from reproduced to partially reproduced on a newly identified set of runs. The second round agreed with all 31, and nothing was proposed after it, so there was no third round. It pins version 1.0.0, the only version. The paper, Zheng et al., "Transcranial focused ultrasound modulates spiking, LFP, and BOLD activity in the primate thalamus" (Nature Communications, doi:10.1038/s41467-026-75826-8), aims ultrasound at the thalamic VPL nucleus or the posterior insula of monkeys and reports BOLD increases in both regions, a slow LFP deflection with a power increase mainly below 10 Hz, spiking sustained through the 500 ms of stimulation where touch gives brief spiking at onset and offset, and similar VPL responses when the insula is the target. The LFP claims could be tested on the dataset and the spiking claims only on the authors' processed values; the fMRI activation, targeting, unit fraction, pulse locking, simulation and heating claims could not be tested, nor could the correspondence of the three signals, which needs the fMRI. The claims were written from the version of record and its supplement, without the images of the main figures; the paper links no code. Each LFP claim was run on all 31 distinct ultrasound runs on the VPL, on 22 runs matched to a deposited trace and on 26 runs with only the trials the paper kept, and the last set decides where they differ. The ultrasound deflection reproduces (valley -17.9 uV at 121 ms, peak 7.2 uV at 345 ms, amplitude z 9.04 against 4.46 without ultrasound, p = 2.3e-06), as do the low-frequency power increase, with its largest change at 5 Hz, and its stronger early phase. `fig2e-tactile-lfp-larger` is not reproduced (13.00 against 9.44, p = 0.159), though all runs would reproduce it (p = 0.036); `fig3i-beta-gamma-limited` fails because gamma is higher with ultrasound at 0 and 50 ms and beta at five steps other than 100 ms; and `fig6c-time-to-valley-differs` gives p = 0.0625, and 0.0665 on all 41 deposited traces, so the number of runs does not explain it. `fig2f-tactile-lfp-faster` is partial by a judgement that departs from the letter of the criterion, as the time to peak is shorter only with a 50 ms tactile window that nearly forces it. The insula LFP claim `fig6b-insula-fus-lfp-power` reproduces on 4 runs (p = 0.0286) and only with evoked power as a share of all steps, and the difference in time to peak behind `fig6-remote-similar-to-direct` (p = 0.024) is confounded with subject and day. On the source data, sustained against phasic spiking and the lower baseline rate reproduce, the higher maximum rate is partial with a median difference of 2.0 against the printed interval of 12.64 to 30, and the BOLD peaks come in the paper's order and amplitude but at 8 and 10 s against 6.32 and 8.157 s. Round 1 found that the bin test took its direction from the mean and not the ranks, that the tactile window and the run set were not applied by one rule, that the power normalisation was not declared for each claim and that the double gamma fit might be a poor local solution; in reply the test was corrected, one rule was set for all claims, chance levels from shuffled labels were added, and the fit was run from 144 starting points, which put the VPL peak before the insula's. Round 2 found sentences the outputs did not support, among them that too few thalamus runs might explain the fig6c failure, which was withdrawn. The author asked a reader no questions. The author's attempt took about 52 minutes, and the notebook ran in about 2.5 minutes, and in 147 s at the end. The first full notebook run failed on a dropped connection, and retries were added.

23 of the 31 distinct ultrasound recordings on the VPL are deposited twice, under ses-ieeg01 and ses-ieeg02, with the same start time and an identical LFP array, seven of them with different run numbers; no file states it, and pooling the sessions counts these runs twice (critical). The dataset holds no spikes, although the README describes a spikes dataset: all 65 files hold only the 1-kHz LFP, and there are no control runs without ultrasound, of which the paper has 15 (major). Of the paper's 41 ultrasound runs, 26 can be identified in the dataset and 15 match nothing; at least 10 are absent, and nothing says which runs the paper used (major). One ultrasound run (sub-01, 2023-09-13T20:43:26) has a 12 to 30 Hz oscillation during stimulation at 4815 times baseline power, which the files do not mention; the paper's own average leaves out three of its trials, without which the largest rise is 12.6 times (major). The events tables give tactile events a duration of 0.02 s where the paper says 500 ms and the LFP has an offset response at 550 to 600 ms (major), and no file gives the ultrasound pressure or the steering target of a run (major). The species of sub-01 is Macaca fascicularis in participants.tsv and Macaca mulatta in the NWB files; 21 files have 96 channels, of which 33 to 96 hold only zeros and are marked good; the iEEGReference field says TODO; and one session label covers recordings of up to three days, months apart (all minor). In the paper, 23 of the 35 runs that can be identified have 1 to 6 trials left out of the deposited average (55 of 1075 in all) with no exclusion mentioned; spreads printed as SEM are standard deviations of the deposited run values; the Discussion gives spiking latencies of 100 ms or more, while the deposited rates rise in the first 20-ms bin; 34 of the 102 ultrasound-responsive units come from recordings of 5 trials, where the Methods state 20 to 50, and the higher maximum rate rests on them; the deposited values of Figure 5d give a median difference of -0.48 and U = 6904.5 where the paper prints -0.3733 and 5946; and Figure 1b is called both group-level and from one subject. Up to 69 of the 102 ultrasound units have a spike in the same 2-ms bin, more than chance, which can come from a stimulus-locked artefact, one signal on several channels or repeated units, and the binned rates cannot say which. The questions put to the paper's authors are how the runs, channels and trials were chosen, in which windows the tactile valley and peak were searched and how the amplitude was z-scored, whether power was computed on the run average or on single trials and with which total, which bound made a unit responsive and how spike latency was measured, how the double gamma function was fitted, which bin width and estimate were used for Figure 5e, and whether spikes were checked for coincidence across channels.

The author's points on the protocol: it calls authors' data in a second archive one of the paper's datasets but also says to list it under `inputs`, which was done; it does not settle who sets the `data` field, which the claims file left at its default and the author set; its rule to block claims that depend on a blocked claim was not followed for the spike claims, as the selected units are deposited, and this was recorded as a deviation; it does not say that a link criterion must be written before looking at the data, and this one was written after; it has no rule for choosing between run sets that disagree, and the paper's identified runs were adopted with both shown; it does not say whether an author may adopt a window the criterion does not list, which was done for the tactile peak and marked as assumed; findings have no place for problems in an outside input, and these were recorded as about the paper; and "Do not download files" does not cover development caches, and derived run averages were kept in the temporary folder.

## Summary

The paper's main LFP findings largely hold up in this data: ultrasound aimed at the thalamus evokes a slow deflection and raises power mainly below 10 Hz. Sustained spiking during ultrasound, against brief spiking to touch, also held up, but only on the authors' processed values, as the dataset has no spikes. The BOLD activation, and so its correspondence with spiking and LFP, could not be tested because no fMRI images are deposited. The larger LFP response to touch did not reproduce on the paper's identified runs; how runs and channels were chosen is not described. Ultrasound on the insula also raised thalamic LFP power, but its similarity to direct stimulation held only in part.

## End of run

17 turns, 2 minutes, $1.34 at API prices, result: success.
