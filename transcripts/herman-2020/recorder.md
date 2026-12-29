# herman-2020 · recorder · run 52211838181

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "== $f"; cat $f; done; python tools/readme_row.py herman-2020; ls -la transcripts/herman-2020 summaries | head -40; git status --short
```

**Agent calls Bash**

```bash
cat attempts/herman-2020-01.yaml
```

```
<persisted-output>
Output too large (38.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e5d4c00f-d7f4-4d57-a42e-0bb728d2158f/tool-results/bka14dcgb.txt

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
Output too large (59.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e5d4c00f-d7f4-4d57-a42e-0bb728d2158f/tool-results/bfnumiepq.txt

Preview (first 2KB):
schema_version: 3
id: herman-2020-01
datasets:
- archive: dryad
  id: xd2547dcx
  version: "79965"
  doi: 10.5061/dryad.xd2547dcx
  relation: primary
paper: doi:10.7554/elife.53998
date: 2026-12-21
entry: herman-2020
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 27 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/herman-2020.yaml; grep -n -B12 -A25 'xd2547dcx' targets/dandisets.json
```

```
<persisted-output>
Output too large (56.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e5d4c00f-d7f4-4d57-a42e-0bb728d2158f/tool-results/b259wzc3b.txt

Preview (first 2KB):
# Claims for Herman, Arcizet & Krauzlis (2020), eLife 9, e53998, on Dryad dataset
# doi:10.5061/dryad.xd2547dcx.
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-21,
# protocol pilot-20 as stated in docs/protocol.md.
#
# Text read: the version of record, from Europe PMC (PMC7544506, open-access JATS flattened to
# text), with the Results, Discussion, Materials and methods and the legends of every figure and
# figure supplement (Figure 1 supplements 1 to 3, Figure 3 supplements 1 to 4, Figure 4
# supplements 1 to 3, Figure 5 supplements 1 and 2, Figure 6 supplements 1 and 2). No PDF was
# supplied, so no figure image was read. The paper has no supplement beyond its figure
# supplements, and it links no analysis code (all analyses were done in MATLAB; Methods, Data
# analysis, paragraph 1). Its Data availability says the Dryad deposit holds "Data for the main
# figures".
#
# Data the paper used. Two adult male rhesus macaques (P and R). 13 sessions of attention task
# plus recording plus muscimol inactivation of the superior colliculus (SC): 9 same-side (left SC,
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/herman-2020 && for f in *-report.md; do echo "=== $f"; cat "$f"; done
```

```
<persisted-output>
Output too large (39.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e5d4c00f-d7f4-4d57-a42e-0bb728d2158f/tool-results/b4bcvmsm0.txt

Preview (first 2KB):
=== author-report.md
I've built and run the entry for herman-2020: 16 of the 25 claims were tested and 9 are blocked. The run passed in 831 s (`entry.py all`, 0 check errors), and the handover package is in `executed/herman-2020/handover/`. Nothing is committed.

The Dryad deposit holds only the data behind the paper's figures. It has no spikes, trial tables, eye position or unit identities. So every neuronal claim was tested on the paper's own intermediate results (significance flags, ROC areas, correlation values, classifier outputs), not recomputed from recordings.

## 1. Outcomes

| claim | outcome |
|---|---|
| fig1d-cue-contra-hit-rate-falls | reproduced, assumed (12 of 13 sessions significant) |
| fig1e-cue-contra-false-alarms-rise | reproduced, assumed |
| fig1f-cue-ipsi-hit-rate-rises | reproduced, assumed (exactly 5 of 13) |
| fig1g-cue-ipsi-false-alarms-unchanged | reproduced, assumed |
| methods-behavior-stable-within-phase | blocked, data_missing |
| methods-unit-counts | partially reproduced (281 matches; the 141 and 53 cannot be counted) |
| fig2abcd-example-same-side | partially reproduced (8 of 9; one interval excludes 0.5 by 0.002) |
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
cd  head -c 29000 /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e5d4c00f-d7f4-4d57-a42e-0bb728d2158f/tool-results/bka14dcgb.txt
```

```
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
the figure images, so counts printed only in figures are not held to a value.
Every claim could be tested, but on 15 of the paper's 18 sessions, and rat
BK49's own dependence on session type could not. Cell type depends on session
type in every reading (chi-square 28.2, p = 1.1e-07 in the adopted one, against
[... 383 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e5d4c00f-d7f4-4d57-a42e-0bb728d2158f/tool-results/bka14dcgb.txt",
 "offset": 200
}
```

```
200	No claim reproduced on the dataset, none partially, none not reproduced and 23
201	blocked, 20 for missing data and three for insufficient metadata; the three
202	cAMP concentration claims, which also use constants from Agarwal et al. 2014
203	(`with_inputs`), are counted apart and are blocked for missing data as well.
204	The link claim `link-figs3-example-traces`, which the author added after a
205	first look at the match, is left out of these counts and reproduced. No
206	outcome rests on an assumption. Both verification rounds agreed with all 27
207	outcomes, and nothing was proposed after the second, so there was no third
208	round. It pins version 1, the only published version. The paper, Agarwal,
209	Gratwohl, Cozad, Yang, Clancy and Harvey, "Compartmentalized cAMP Signaling
210	Associated With Lipid Raft and Non-raft Membrane Domains in Adult Ventricular
211	Myocytes" (Frontiers in Pharmacology, doi:10.3389/fphar.2018.00332), expresses
212	three FRET biosensors in cultured rat ventricular myocytes, one in the cytosol
213	(Epac2-camps), one in non-raft membrane (Epac2-CAAX) and one in lipid rafts
214	(Epac2-MyrPalm), and reports that the responses to isoproterenol (Iso) are
215	similar at all three, that those to PGE1, to the adenylyl cyclase inhibitor
216	MDL12330A and to a low dose of forskolin are largest in non-raft membrane,
217	that basal cAMP is higher there, and that PDE2 and PDE4 inhibition act more
218	strongly near the membrane than in the cytosol. The claims were written from
219	the full text and the supplement, and a check of the claims file against the
[... 348 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/herman-2020-01.yaml"
}
```

**Agent calls Read**

```json
{
 "file_path": "claims/herman-2020.yaml"
}
```

```
1	schema_version: 3
2	id: herman-2020-01
3	datasets:
4	- archive: dryad
5	  id: xd2547dcx
6	  version: "79965"
7	  doi: 10.5061/dryad.xd2547dcx
8	  relation: primary
9	paper: doi:10.7554/elife.53998
10	date: 2026-12-21
11	entry: herman-2020
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-5
19	    protocol: pilot-20
20	  runner:
[... 935 more lines not kept]
```

```
1	# Claims for Herman, Arcizet & Krauzlis (2020), eLife 9, e53998, on Dryad dataset
2	# doi:10.5061/dryad.xd2547dcx.
3	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-21,
4	# protocol pilot-20 as stated in docs/protocol.md.
5	#
6	# Text read: the version of record, from Europe PMC (PMC7544506, open-access JATS flattened to
7	# text), with the Results, Discussion, Materials and methods and the legends of every figure and
8	# figure supplement (Figure 1 supplements 1 to 3, Figure 3 supplements 1 to 4, Figure 4
9	# supplements 1 to 3, Figure 5 supplements 1 and 2, Figure 6 supplements 1 and 2). No PDF was
10	# supplied, so no figure image was read. The paper has no supplement beyond its figure
11	# supplements, and it links no analysis code (all analyses were done in MATLAB; Methods, Data
12	# analysis, paragraph 1). Its Data availability says the Dryad deposit holds "Data for the main
13	# figures".
14	#
15	# Data the paper used. Two adult male rhesus macaques (P and R). 13 sessions of attention task
16	# plus recording plus muscimol inactivation of the superior colliculus (SC): 9 same-side (left SC,
17	# the side of the left caudate head recordings; 5 in P, 4 in R) and 4 opposite-side (right SC; 2
18	# in each). Each session has a before phase (6 to 8 blocks of 68 trials, 408 to 544 trials) and a
19	# during-inactivation phase (8 to 14 blocks, 544 to 952 trials). Task (Methods, Tasks and
20	# stimuli): fixation 250 ms, a cue ring for 200 ms at 10 degrees eccentricity, 500 ms gap, two
[... 1075 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e5d4c00f-d7f4-4d57-a42e-0bb728d2158f/tool-results/b4bcvmsm0.txt"
}
```

```
1	=== author-report.md
2	I've built and run the entry for herman-2020: 16 of the 25 claims were tested and 9 are blocked. The run passed in 831 s (`entry.py all`, 0 check errors), and the handover package is in `executed/herman-2020/handover/`. Nothing is committed.
3	
4	The Dryad deposit holds only the data behind the paper's figures. It has no spikes, trial tables, eye position or unit identities. So every neuronal claim was tested on the paper's own intermediate results (significance flags, ROC areas, correlation values, classifier outputs), not recomputed from recordings.
5	
6	## 1. Outcomes
7	
8	| claim | outcome |
9	|---|---|
10	| fig1d-cue-contra-hit-rate-falls | reproduced, assumed (12 of 13 sessions significant) |
11	| fig1e-cue-contra-false-alarms-rise | reproduced, assumed |
12	| fig1f-cue-ipsi-hit-rate-rises | reproduced, assumed (exactly 5 of 13) |
13	| fig1g-cue-ipsi-false-alarms-unchanged | reproduced, assumed |
14	| methods-behavior-stable-within-phase | blocked, data_missing |
15	| methods-unit-counts | partially reproduced (281 matches; the 141 and 53 cannot be counted) |
16	| fig2abcd-example-same-side | partially reproduced (8 of 9; one interval excludes 0.5 by 0.002) |
17	| fig2efgh-example-opposite-side | partially reproduced (epoch 3 interval includes 0.5 by 0.0003) |
18	| fig3s1-no-epoch-dependence | partially reproduced (only the independent-subpopulation tests can run) |
19	| fig3ab, fig3s2, fig3cd | blocked, data_missing |
20	| fig4-independent-proportions | reproduced (8 of 8 within tolerance) |
[... 343 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n -B12 -A25 -i 'xd2547dcx' targets/dandisets.json; python tools/readme_row.py herman-2020; ls transcripts/herman-2020; ls -t summaries | head -4; git log --diff-filter=A --name-only --format= -- summaries | head -3 | xargs tail -n +1; git status --short
```

```
| [DRYAD:xd2547dcx](https://datadryad.org/dataset/doi:10.5061/dryad.xd2547dcx) | [Herman et al. 2020](https://doi.org/10.7554/elife.53998) | 10 | 5 | 2 | 8 | [`herman-2020`](entries/herman-2020) |
author-report.md
author-revise-1-report.md
author-revise-1.md
author-revise-2-report.md
author-revise-2.md
author.md
claims-check-report.md
claims-check.md
claims-report.md
claims.md
verifier-1-report.md
verifier-1.md
verifier-2-report.md
verifier-2.md
zemel-2023-01.md
zeydabadinezhad-2023-01.md
zhai-2025-02.md
zheng-2026-01.md
==> summaries/README.md <==
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
cd  ls targets; grep -n -i -C12 'herman\|53998\|xd2547\|z8w9' targets/dandisets.json | head -60; grep -rln 'xd2547dcx' targets; head -c 1500 targets/dandisets.json; grep -rhn -i 'elife 9\|Midbrain\|caudate' transcripts/herman-2020/{claims,author}.md | head; grep -n 'catalystneuro' targets/dandisets.json | sort -k2 | uniq -c -f1 | head -5
```

```
<persisted-output>
Output too large (122.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e5d4c00f-d7f4-4d57-a42e-0bb728d2158f/tool-results/b8c58irrc.txt

Preview (first 2KB):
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
[... 60 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -rn "not in .*dandisets\|catalystneuro" docs/*.md docs/agents/recorder.md | head; grep -l -i dryad docs/pilot-notes/*.md | head -5; grep -h -i "converted by CatalystNeuro" docs/pilot-notes/*.md | sort | uniq -c | head
```

```
docs/conversion-tracker.md:5:The conversion code was matched by hand from the dandiset's metadata and the catalystneuro organization; "to confirm" marks a guess. The Drive folder is the lab's folder in the CatalystNeuro data share, matched by lab name, so confirm it holds this dataset before relying on it. "Converted by" lists the CatalystNeuro contributors named in the dandiset's metadata.
docs/conversion-tracker.md:9:| [000003](https://encorescience.org/datasets/dandi/000003/#findings) | Senzai 2017 | 14 | [buzsaki-lab-to-nwb](https://github.com/catalystneuro/buzsaki-lab-to-nwb) `yuta_mossy_cell` | Buzsaki-data-share | Cody Baker | Issue open ([issue](https://github.com/catalystneuro/buzsaki-lab-to-nwb/issues/74)) |
docs/conversion-tracker.md:11:| [000041](https://encorescience.org/datasets/dandi/000041/#findings) | Watson 2016 | 11 | [buzsaki-lab-to-nwb](https://github.com/catalystneuro/buzsaki-lab-to-nwb) `watson` | Buzsaki-data-share | Cody Baker | Issue open ([issue](https://github.com/catalystneuro/buzsaki-lab-to-nwb/issues/75)) |
docs/conversion-tracker.md:12:| [000044](https://encorescience.org/datasets/dandi/000044/#findings) | Grosmark 2016 | 7 | [buzsaki-lab-to-nwb](https://github.com/catalystneuro/buzsaki-lab-to-nwb) `grosmark` | Buzsaki-data-share | Cody Baker | Issue open ([issue](https://github.com/catalystneuro/buzsaki-lab-to-nwb/issues/76)) |
docs/conversion-tracker.md:13:| [000056](https://encorescience.org/datasets/dandi/000056/#findings) | Peyrache 2015 | 10 | [buzsaki-lab-to-nwb](https://github.com/catalystneuro/buzsaki-lab-to-nwb) `peyrache` | Buzsaki-data-share | Cody Baker | Issue open ([issue](https://github.com/catalystneuro/buzsaki-lab-to-nwb/issues/77)) |
docs/conversion-tracker.md:14:| [000059](https://encorescience.org/datasets/dandi/000059/#findings) | Petersen 2020 | 13 | [buzsaki-lab-to-nwb](https://github.com/catalystneuro/buzsaki-lab-to-nwb) `petersen` | Buzsaki-data-share | Cody Baker | Issue open ([issue](https://github.com/cata
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
cd 
cat > $TMPDIR/n.txt <<'EOF'
Ten claims reproduced on the dataset, five partially and two not reproduced, and eight are blocked for missing data. Seven outcomes rest on an assumption: the four behavioral claims of Figure 1, that the before and during labels of the behavior file are swapped and that its release count holds correct responses; `fig4-logistic-opposite-side`, that the paper's model takes task-epoch as one numeric term; and the two classifier claims of Figure 6, that each rate enters the regression as a proportion of one trial. Both verification rounds agreed with all 25 outcomes and nothing was proposed after the second, so there was no third round. It pins version 79965, the only published version. The paper, Herman, Arcizet and Krauzlis (eLife 9:e53998), records neurons in the left caudate head of two macaques during a covert attention task, before and during muscimol inactivation of the superior colliculus (SC) on the same side (9 sessions) or the opposite side (4 sessions), and reports that inactivation impairs detection at the affected cued location, and that same-side inactivation shifts the neurons' cue-side preferences from contralateral to ipsilateral, narrows their spike-count correlations and lowers the rate at which a classifier decodes cue side and task-epoch from about 70% to about 47%, while opposite-side inactivation leaves the correlation width and the classifier unchanged. The claims were written from the version of record without figure images, and the paper links no code. The deposit holds the values behind the main figures and no recordings, so the neuronal claims that could be tested were tested on the paper's own significance flags, ROC areas, correlations and classifier outputs; the claims on the preferences of the continuously isolated neurons (Figure 3), microsaccades, firing rates, behavior within a phase and the comparison of classifier types could not be tested. Under the assumed labels the cue-contra hit rate falls in 13 of 13 sessions, significantly in 12, and the cue-ipsi hit rate rises significantly in 5, as in the paper. All eight proportions of Figure 4 are within tolerance (same-side cue-contra 24.49 to 9.74%, cue-ipsi 15.1 to 24.71%), and the numeric-epoch model gives the paper's printed regression statistics; with categorical epoch the opposite-side interaction has p = 0.013, where the paper reports no effect. The two claims not reproduced are near misses with every value within tolerance: the skewness intervals of the same-side ROC areas overlap by 0.0003 and the intervals of the opposite-side means by 0.001, under all five seeds, so neither change is significant by the paper's rule. The same-side correlation width falls significantly, from 0.0675 to 0.0547, but both values are 4 to 5% below the paper's 0.071 and 0.057, which is not explained. The two example neurons of Figure 2 are partial because one interval each falls on the other side of 0.5, by 0.002 and 0.0003, and `methods-unit-counts` and `fig3s1-no-epoch-dependence` because only part of each could be tested. The classifier is correct in 69.78% of cases before and 46.45% during same-side inactivation, but the paper's statement that cue-side errors rose significantly more than epoch errors does not hold here (p = 0.60), which the criterion does not judge. The opposite-side classifier result, 71.18% against 72.15%, depends on its assumption: with the numbers of classified vectors as sizes one interaction has p = 0.0023, and with errors scaled for dispersion no term has p below 0.5. Round 1 found that one reading of the behavior labels had not been run, that the example neurons had not been looked up in the deposit's own flags and that the correlation files might hold 5 values per pair; in reply the reading was run and reverses only the false-alarm claim `fig1e-cue-contra-false-alarms-rise`, the flags confirmed the second example neuron and could not settle the first, and the order of the values showed 10 per pair, with the paper's joint fit giving the same widths. Round 2 found sentences the outputs did not support, among them a count of nine untestable claims where eight are blocked, which were corrected, and that the one-trial assumption was neither stated in the notebook nor varied; in reply the numbers of vectors were recovered from the deposited rates, and they also support the swapped behavior labels. The author asked a reader no questions. The author's run took about 70 minutes, and the notebook ran in 831 s at first and 752 s at the end. One run of the entry failed because the wrong Python environment was active and was repeated in the right one.

In `figure1_panelsCD.mat` the before and during labels, read as the readme gives them, reverse the paper's behavioral result (critical): the cue-contra hit rate then rises during inactivation in 13 of 13 sessions, significantly in 12. The phase labelled before has more completed trials in 11 of 13 sessions, and 648 in session 13 where the Methods give at most 544, and the trials behind the classifier outputs follow the totals of the opposite label (r = 0.88 and 0.99, against 0.24 and 0.25 for the same label). The readme also says that x counts joystick releases, which would make the false-alarm rates 0.48 to 1.0; the data fit correct responses. Nothing in the file marks the inverted phase label. The deposit has nothing for the paper's Figure 3 or any figure supplement, no label of which neurons are continuously isolated, and no spike times, trial tables, eye position or behavior per half phase, so eight of the 25 claims cannot be tested (major). The example neuron of Figure 2E to 2H has opposite cue-side preferences in two files (major): its ROC areas are below 0.5 in the figure2 file and stored as 1 minus the ROC area in the figure3 files, and if all opposite-side neurons are mirrored in this way, which the files do not show, the opposite-side changes of the paper's Figure 4 run the other way relative to the recorded caudate. In the files of panels E to H of figure3 the column of cue-ipsi flags is an exact copy of the cue-contra flags, so the cue-ipsi significance of each ROC area cannot be recovered (major). The correlation files give no pair, session, epoch or cue-side label and do not say how their values are ordered (major); the order fits 2170, 1158, 2021 and 751 pairs, where the paper prints 4280, 2302, 4042 and 1468, about twice as many, as if each pair were counted once per cue side. The other findings on the data are minor. The behavior file has no session column, so sessions are matched by row position. The classifier panels `figure5_panelG.mat` and `figure5_panelL.mat` are swapped. The readmes of three figure3 panels name the wrong population, `figure4_panelD.mat` has no readme, and no readme says that the deposit's figures are numbered as in the bioRxiv preprint, so that its figure3 to figure5 are the paper's Figures 4 to 6. The figure2 readmes give the dimensions of the interval array in the wrong order, which is nearly silent in one of the two files. In the paper, the Methods call task-epoch categorical where the printed statistics are those of a numeric term, and the legend of Figure 5, figure supplement 2 seems to have two pair counts exchanged (1506 and 296). Four questions are put to the paper's authors: how the regression on classifier rates was specified, with its binomial size and reference category, how the bootstrap intervals of the skewness were formed, whether task-epoch entered the regressions on proportions as a numeric term, and how pairs were counted for the correlations.

The author's points on the protocol: it assumes raw data and does not say whether testing on a paper's own deposited intermediate results counts, and they were used with a deviation recorded on each claim; "partially reproduced" is defined as a weaker effect, which does not quite fit claims that can be tested only in part, and it was used for them with an explanation; `measured` must have one value per expected value with no nulls, so it was left out where some values could not be measured; the severity guide lists labels that say the opposite as critical but also caps a finding at major when the data could not settle it, and the phase labels, which sit between the two, were rated critical; some criteria name readings that the deposit cannot run, and what was possible was run; and the clock check does not apply, as the dataset has no time series.
EOF
cat > summaries/herman-2020-01.md <<'EOF'
Most of the paper's main findings held up in this data, tested largely on the authors' processed values because no recordings are deposited. Inactivating the superior colliculus impaired detection at the affected cued location, provided the file's before and during labels are swapped, as other evidence in the deposit suggests. Same-side inactivation shifted caudate neurons' cue preferences from contralateral to ipsilateral, narrowed their spike-count correlations, and cut decoding of cue side and task epoch from 70% to 46%. The reported change in skewness of the preference distribution narrowly missed significance, with bootstrap intervals wider than the paper's for unknown reasons. How individual neurons tracked across inactivation changed their preferences could not be tested, because those data are missing.
EOF
python - <<'EOF'
import os,textwrap
p=open(os.environ['TMPDIR']+'/n.txt').read().strip().split('\n\n')
o='# herman-2020, Herman et al. 2020\n\n'+'\n\n'.join(textwrap.fill(x,79,break_long_words=False,break_on_hyphens=False) for x in p)+'\n'
open('docs/pilot-notes/herman-2020-01.md','w').write(o)
s=open('summaries/herman-2020-01.md').read()
print(len(s.split()),len(o.split()),[w in (o+s) for w in ('—','rather','**')])
EOF
wc -w docs/pilot-notes/a{bramson,dams,imon,ksenov}*; git status --short docs summaries; cat docs/pilot-notes/herman-2020-01.md
```

```
118 1412 [False, False, False]
 1312 docs/pilot-notes/abramson-2023-01.md
 1134 docs/pilot-notes/adams-2017-01.md
 1230 docs/pilot-notes/aimon-2019-01.md
 1422 docs/pilot-notes/aksenov-2026-01.md
 5098 total
?? docs/pilot-notes/herman-2020-01.md
?? summaries/herman-2020-01.md
# herman-2020, Herman et al. 2020

Ten claims reproduced on the dataset, five partially and two not reproduced,
and eight are blocked for missing data. Seven outcomes rest on an assumption:
the four behavioral claims of Figure 1, that the before and during labels of
the behavior file are swapped and that its release count holds correct
responses; `fig4-logistic-opposite-side`, that the paper's model takes
task-epoch as one numeric term; and the two classifier claims of Figure 6, that
each rate enters the regression as a proportion of one trial. Both verification
rounds agreed with all 25 outcomes and nothing was proposed after the second,
so there was no third round. It pins version 79965, the only published version.
The paper, Herman, Arcizet and Krauzlis (eLife 9:e53998), records neurons in
[... 104 more lines not kept]
```

**Agent calls Bash**

```bash
cd 
python - <<'EOF'
import re,textwrap
f='docs/pilot-notes/herman-2020-01.md'
h,*p=open(f).read().strip().split('\n\n')
p=[' '.join(x.split('\n')) for x in p]
def r(a,b):
    assert p[0].count(a)==1,a
    p[0]=p[0].replace(a,b)
r('a covert attention task','an attention task')
r('overlap by 0.0003 and the intervals of the opposite-side means by 0.001, under all five seeds, so','overlap by 0.0003 under the claim\'s seed and the intervals of the opposite-side means by 0.001, and both pairs overlap under all five seeds, so')
open(f,'w').write(h+'\n\n'+'\n\n'.join(textwrap.fill(x,79,break_long_words=False,break_on_hyphens=False) for x in p)+'\n')
EOF
grep -n -A4 'near misses\|two macaques' docs/pilot-notes/herman-2020-01.md; git status --short docs summaries attempts claims entries
```

```
13:the left caudate head of two macaques during an attention task, before and
14-during muscimol inactivation of the superior colliculus (SC) on the same side
15-(9 sessions) or the opposite side (4 sessions), and reports that inactivation
16-impairs detection at the affected cued location, and that same-side
17-inactivation shifts the neurons' cue-side preferences from contralateral to
--
34:The two claims not reproduced are near misses with every value within
35-tolerance: the skewness intervals of the same-side ROC areas overlap by 0.0003
36-under the claim's seed and the intervals of the opposite-side means by 0.001,
37-and both pairs overlap under all five seeds, so neither change is significant
38-by the paper's rule. The same-side correlation width falls significantly, from
?? docs/pilot-notes/herman-2020-01.md
?? summaries/herman-2020-01.md
```

**Agent**

I wrote both files and changed nothing else. The dataset has no entry in `targets/dandisets.json` (it is listed in `targets/dryad.json`), so the notes make no CatalystNeuro conversion statement. The paper's title is left out because the sources do not give it.

`docs/pilot-notes/herman-2020-01.md`:

# herman-2020, Herman et al. 2020

Ten claims reproduced on the dataset, five partially and two not reproduced, and eight are blocked for missing data. Seven outcomes rest on an assumption: the four behavioral claims of Figure 1, that the before and during labels of the behavior file are swapped and that its release count holds correct responses; `fig4-logistic-opposite-side`, that the paper's model takes task-epoch as one numeric term; and the two classifier claims of Figure 6, that each rate enters the regression as a proportion of one trial. Both verification rounds agreed with all 25 outcomes and nothing was proposed after the second, so there was no third round. It pins version 79965, the only published version. The paper, Herman, Arcizet and Krauzlis (eLife 9:e53998), records neurons in the left caudate head of two macaques during an attention task, before and during muscimol inactivation of the superior colliculus (SC) on the same side (9 sessions) or the opposite side (4 sessions), and reports that inactivation impairs detection at the affected cued location, and that same-side inactivation shifts the neurons' cue-side preferences from contralateral to ipsilateral, narrows their spike-count correlations and lowers the rate at which a classifier decodes cue side and task-epoch from about 70% to about 47%, while opposite-side inactivation leaves the correlation width and the classifier unchanged. The claims were written from the version of record without figure images, and the paper links no code. The deposit holds the values behind the main figures and no recordings, so the neuronal claims that could be tested were tested on the paper's own significance flags, ROC areas, correlations and classifier outputs; the claims on the preferences of the continuously isolated neurons (Figure 3), microsaccades, firing rates, behavior within a phase and the comparison of classifier types could not be tested. Under the assumed labels the cue-contra hit rate falls in 13 of 13 sessions, significantly in 12, and the cue-ipsi hit rate rises significantly in 5, as in the paper. All eight proportions of Figure 4 are within tolerance (same-side cue-contra 24.49 to 9.74%, cue-ipsi 15.1 to 24.71%), and the numeric-epoch model gives the paper's printed regression statistics; with categorical epoch the opposite-side interaction has p = 0.013, where the paper reports no effect. The two claims not reproduced are near misses with every value within tolerance: the skewness intervals of the same-side ROC areas overlap by 0.0003 under the claim's seed and the intervals of the opposite-side means by 0.001, and both pairs overlap under all five seeds, so neither change is significant by the paper's rule. The same-side correlation width falls significantly, from 0.0675 to 0.0547, but both values are 4 to 5% below the paper's 0.071 and 0.057, which is not explained. The two example neurons of Figure 2 are partial because one interval each falls on the other side of 0.5, by 0.002 and 0.0003, and `methods-unit-counts` and `fig3s1-no-epoch-dependence` because only part of each could be tested. The classifier is correct in 69.78% of cases before and 46.45% during same-side inactivation, but the paper's statement that cue-side errors rose significantly more than epoch errors does not hold here (p = 0.60), which the criterion does not judge. The opposite-side classifier result, 71.18% against 72.15%, depends on its assumption: with the numbers of classified vectors as sizes one interaction has p = 0.0023, and with errors scaled for dispersion no term has p below 0.5. Round 1 found that one reading of the behavior labels had not been run, that the example neurons had not been looked up in the deposit's own flags and that the correlation files might hold 5 values per pair; in reply the reading was run and reverses only the false-alarm claim `fig1e-cue-contra-false-alarms-rise`, the flags confirmed the second example neuron and could not settle the first, and the order of the values showed 10 per pair, with the paper's joint fit giving the same widths. Round 2 found sentences the outputs did not support, among them a count of nine untestable claims where eight are blocked, which were corrected, and that the one-trial assumption was neither stated in the notebook nor varied; in reply the numbers of vectors were recovered from the deposited rates, and they also support the swapped behavior labels. The author asked a reader no questions. The author's run took about 70 minutes, and the notebook ran in 831 s at first and 752 s at the end. One run of the entry failed because the wrong Python environment was active and was repeated in the right one.

In `figure1_panelsCD.mat` the before and during labels, read as the readme gives them, reverse the paper's behavioral result (critical): the cue-contra hit rate then rises during inactivation in 13 of 13 sessions, significantly in 12. The phase labelled before has more completed trials in 11 of 13 sessions, and 648 in session 13 where the Methods give at most 544, and the trials behind the classifier outputs follow the totals of the opposite label (r = 0.88 and 0.99, against 0.24 and 0.25 for the same label). The readme also says that x counts joystick releases, which would make the false-alarm rates 0.48 to 1.0; the data fit correct responses. Nothing in the file marks the inverted phase label. The deposit has nothing for the paper's Figure 3 or any figure supplement, no label of which neurons are continuously isolated, and no spike times, trial tables, eye position or behavior per half phase, so eight of the 25 claims cannot be tested (major). The example neuron of Figure 2E to 2H has opposite cue-side preferences in two files (major): its ROC areas are below 0.5 in the figure2 file and stored as 1 minus the ROC area in the figure3 files, and if all opposite-side neurons are mirrored in this way, which the files do not show, the opposite-side changes of the paper's Figure 4 run the other way relative to the recorded caudate. In the files of panels E to H of figure3 the column of cue-ipsi flags is an exact copy of the cue-contra flags, so the cue-ipsi significance of each ROC area cannot be recovered (major). The correlation files give no pair, session, epoch or cue-side label and do not say how their values are ordered (major); the order fits 2170, 1158, 2021 and 751 pairs, where the paper prints 4280, 2302, 4042 and 1468, about twice as many, as if each pair were counted once per cue side. The other findings on the data are minor. The behavior file has no session column, so sessions are matched by row position. The classifier panels `figure5_panelG.mat` and `figure5_panelL.mat` are swapped. The readmes of three figure3 panels name the wrong population, `figure4_panelD.mat` has no readme, and no readme says that the deposit's figures are numbered as in the bioRxiv preprint, so that its figure3 to figure5 are the paper's Figures 4 to 6. The figure2 readmes give the dimensions of the interval array in the wrong order, which is nearly silent in one of the two files. In the paper, the Methods call task-epoch categorical where the printed statistics are those of a numeric term, and the legend of Figure 5, figure supplement 2 seems to have two pair counts exchanged (1506 and 296). Four questions are put to the paper's authors: how the regression on classifier rates was specified, with its binomial size and reference category, how the bootstrap intervals of the skewness were formed, whether task-epoch entered the regressions on proportions as a numeric term, and how pairs were counted for the correlations.

The author's points on the protocol: it assumes raw data and does not say whether testing on a paper's own deposited intermediate results counts, and they were used with a deviation recorded on each claim; "partially reproduced" is defined as a weaker effect, which does not quite fit claims that can be tested only in part, and it was used for them with an explanation; `measured` must have one value per expected value with no nulls, so it was left out where some values could not be measured; the severity guide lists labels that say the opposite as critical but also caps a finding at major when the data could not settle it, and the phase labels, which sit between the two, were rated critical; some criteria name readings that the deposit cannot run, and what was possible was run; and the clock check does not apply, as the dataset has no time series.

`summaries/herman-2020-01.md`:

Most of the paper's main findings held up in this data, tested largely on the authors' processed values because no recordings are deposited. Inactivating the superior colliculus impaired detection at the affected cued location, provided the file's before and during labels are swapped, as other evidence in the deposit suggests. Same-side inactivation shifted caudate neurons' cue preferences from contralateral to ipsilateral, narrowed their spike-count correlations, and cut decoding of cue side and task epoch from 70% to 46%. The reported change in skewness of the preference distribution narrowly missed significance, with bootstrap intervals wider than the paper's for unknown reasons. How individual neurons tracked across inactivation changed their preferences could not be tested, because those data are missing.

## End of run

15 turns, 1 minutes, $1.19 at API prices, result: success.
