# alagapan-2016 · recorder · run 52179144394

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "== $f"; cat $f; done; python tools/readme_row.py alagapan-2016; ls -la transcripts/alagapan-2016 summaries | head -60; wc attempts/alagapan-2016-01.yaml claims/alagapan-2016.yaml transcripts/alagapan-2016/*report.md; grep -n -B3 -A40 '45811' targets/dandisets.json | head -120
```

**Agent calls Bash**

```bash
cat claims/alagapan-2016.yaml
```

**Agent calls Bash**

```bash
cat transcripts/alagapan-2016/*-report.md
```

```
<persisted-output>
Output too large (39.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/402bb1be-d3c7-4fb3-8ff8-f7c10fc7f9d3/tool-results/bh76846av.txt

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

**Agent calls Read**

```json
{
 "file_path": "attempts/alagapan-2016-01.yaml"
}
```

```
1	schema_version: 3
2	id: alagapan-2016-01
3	datasets:
4	- archive: zenodo
5	  id: '45811'
6	  version: '45811'
7	  doi: 10.5281/zenodo.45811
8	  relation: primary
9	paper: doi:10.1371/journal.pbio.1002424
10	date: 2026-12-27
11	entry: alagapan-2016
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 1005 more lines not kept]
```

```
<persisted-output>
Output too large (43.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/402bb1be-d3c7-4fb3-8ff8-f7c10fc7f9d3/tool-results/bot1pc2fw.txt

Preview (first 2KB):
# Claims for Alagapan, Schmidt, Lefebvre, Hadar, Shin & Frohlich (2016), PLoS Biology,
# "Modulation of Cortical Oscillations by Low-Frequency Direct Cortical Stimulation Is
# State-Dependent", doi:10.1371/journal.pbio.1002424. Dataset ZENODO:45811.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-27, protocol as stated in docs/protocol.md.
#
# Text read. The version of record from PubMed Central (PMC4811434, open access JATS), in
# paper/10.1371-journal.pbio.1002424.txt: main text, Materials and Methods, Tables 1 and 2, figure
# legends and the legends of S1 to S5 Fig (the whole supplement). That file drops the displayed
# equations, so they were read in the JATS at Europe PMC. No PDF was supplied. Figures 1, 2 and 4
# and S1, S3, S4 and S5 Fig were viewed as images from the publisher's site. Values read off a
# figure are marked as such and are approximate.
#
# Code read. None. The paper links no analysis or model code ("custom scripts written in Matlab").
# It links only the Zenodo record, of which the title and description alone were read, not the file.
#
[... 12 more lines not kept]
```

```
<persisted-output>
Output too large (33KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/402bb1be-d3c7-4fb3-8ff8-f7c10fc7f9d3/tool-results/be3iypu2g.txt

Preview (first 2KB):
The attempt on alagapan-2016 is recorded: 22 of 26 claims reproduced, 1 not reproduced and 3 blocked. The entry passes `tools/entry.py all`, and the handover for the verifier is built. Nothing was committed. `git status` also lists an untracked `scripts`; it is a sandbox placeholder, not mine, and should not be staged.

## 1. Outcomes

| Claim | Outcome |
|---|---|
| static-osc-strength-endogenous | reproduced, assumed (percent change) |
| static-osc-strength-stimulation, static-stim-strength, static-state-dependence | reproduced |
| network-eyes-closed, network-eyes-open, network-task-engaged | reproduced |
| network-no-thalamus, network-no-cortico-cortical | blocked, `methods_underspecified` |
| artifact-suppression | blocked, `data_missing` (no recorded voltage) |
| p001-stimulation-during, p001-endogenous-during, p001-no-state-difference-during | reproduced |
| p001-peak-shift-during | **not reproduced** |
| p001-peak-shift-after | reproduced, assumed (search range) |
| p001-endogenous-after, p001-stimulation-after | reproduced |
| p005-endogenous-during | reproduced, assumed (which endogenous peak) |
[... 13 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/402bb1be-d3c7-4fb3-8ff8-f7c10fc7f9d3/tool-results/bh76846av.txt"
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
[... 551 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/402bb1be-d3c7-4fb3-8ff8-f7c10fc7f9d3/tool-results/bot1pc2fw.txt"
}
```

```
1	# Claims for Alagapan, Schmidt, Lefebvre, Hadar, Shin & Frohlich (2016), PLoS Biology,
2	# "Modulation of Cortical Oscillations by Low-Frequency Direct Cortical Stimulation Is
3	# State-Dependent", doi:10.1371/journal.pbio.1002424. Dataset ZENODO:45811.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
5	# 2026-12-27, protocol as stated in docs/protocol.md.
6	#
7	# Text read. The version of record from PubMed Central (PMC4811434, open access JATS), in
8	# paper/10.1371-journal.pbio.1002424.txt: main text, Materials and Methods, Tables 1 and 2, figure
9	# legends and the legends of S1 to S5 Fig (the whole supplement). That file drops the displayed
10	# equations, so they were read in the JATS at Europe PMC. No PDF was supplied. Figures 1, 2 and 4
11	# and S1, S3, S4 and S5 Fig were viewed as images from the publisher's site. Values read off a
12	# figure are marked as such and are approximate.
13	#
14	# Code read. None. The paper links no analysis or model code ("custom scripts written in Matlab").
15	# It links only the Zenodo record, of which the title and description alone were read, not the file.
16	#
17	# Data the paper used. Three patients with epilepsy (all female, right-handed) with subdural grids,
18	# recorded at 800 Hz (Table 1; Methods, ECoG Data Collection).
19	#   P001, age 21, eyes-closed and task-engaged (visual working memory), 14 stimulation pairs, 28
20	#     stimulations, 1 per pair per condition; 24 right parietal electrodes, four noisy electrodes
[... 667 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/402bb1be-d3c7-4fb3-8ff8-f7c10fc7f9d3/tool-results/be3iypu2g.txt"
}
```

```
1	The attempt on alagapan-2016 is recorded: 22 of 26 claims reproduced, 1 not reproduced and 3 blocked. The entry passes `tools/entry.py all`, and the handover for the verifier is built. Nothing was committed. `git status` also lists an untracked `scripts`; it is a sandbox placeholder, not mine, and should not be staged.
2	
3	## 1. Outcomes
4	
5	| Claim | Outcome |
6	|---|---|
7	| static-osc-strength-endogenous | reproduced, assumed (percent change) |
8	| static-osc-strength-stimulation, static-stim-strength, static-state-dependence | reproduced |
9	| network-eyes-closed, network-eyes-open, network-task-engaged | reproduced |
10	| network-no-thalamus, network-no-cortico-cortical | blocked, `methods_underspecified` |
11	| artifact-suppression | blocked, `data_missing` (no recorded voltage) |
12	| p001-stimulation-during, p001-endogenous-during, p001-no-state-difference-during | reproduced |
13	| p001-peak-shift-during | **not reproduced** |
14	| p001-peak-shift-after | reproduced, assumed (search range) |
15	| p001-endogenous-after, p001-stimulation-after | reproduced |
16	| p005-endogenous-during | reproduced, assumed (which endogenous peak) |
17	| p005-stimulation-during | reproduced, assumed (band width) |
18	| p005-endogenous-after, p005-stimulation-after | reproduced |
19	| p008-endogenous-during, p008-endogenous-after, p008-stimulation-during, p008-stimulation-after | reproduced |
20	| figs5-local-enhancement | reproduced when participants are pooled |
[... 355 more lines not kept]
```

**Agent calls Bash**

```bash
cat summaries/README.md; for f in abramson-2023 adams-2017 aimon-2019 alasfour-2024 allen-2026 asari-2009; do echo "== $f"; cat summaries/$f-01.md; done; ls transcripts/alagapan-2016; ls -la targets; grep -rnil "45811\|alagapan" targets questions docs README.md 2>/dev/null; grep -n -i -o ".\{300\}alagapan.\{600\}" targets/dandisets.json | head; python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
print(type(d), list(d)[:3] if isinstance(d,dict) else d[0])
def w(o):
    if isinstance(o,dict):
        if '45811' in json.dumps({k:v for k,v in o.items() if not isinstance(v,(dict,list))}): print(json.dumps(o)[:2500])
        for v in o.values(): w(v)
    elif isinstance(o,list):
        for v in o: w(v)
w(d)
E
```

```
# Attempt summaries

One file per attempt, `summaries/<attempt id>.md`: a paragraph of at most five sentences, written by the recorder (docs/agents/recorder.md, step 2) and shown at the top of the dataset's page.
== abramson-2023
The paper's main finding held up in this data: whether a hippocampal cell codes time or distance depends on whether the rat ran for a fixed time or a fixed distance. Time cells dominated fixed-time sessions as reported, and distance cells were the majority in fixed-distance sessions, though at 60% against the paper's 67%. The comparison with shuffled session types was not significant once long runs were truncated as the paper describes, most likely because the authors' script did not apply that limit to fixed-distance runs. The reported best threshold for separating session types was narrowly missed, and the paper leaves open how cells were selected. Three of the paper's sessions are missing from the dataset.
== adams-2017
The paper's main finding, near-perfect detection of early Parkinson's disease from keystroke timing, did not hold up in this data. On the 53 Tappy participants the classifier was at chance with pre-processing kept inside the cross-validation folds, and its best accuracy, 83%, came only when test participants entered the fitting; the paper does not say how it evaluated the model. On the neuroQWERTY test set no reading came near the reported AUC of 0.97, though the paper's subset could not be formed without medication records. The cohort counts reproduced, and the tests on predicted probabilities matched only because they group participants by those predictions. Minor claims on latency features, LDA, weighting and short typing samples did not reproduce.
== aimon-2019
Of the paper's main findings, the correlation of global brain activity with walking and the components that track turning, with inverted V components leading claw-like ones, held up in this data. The turning results take the component shapes from colours in the
[... 43 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/n.py <<'E'
import textwrap
P=["""Twenty-two claims reproduced on the dataset, none partially, one not reproduced and three blocked, two as `methods_underspecified` and one as `data_missing`. Four outcomes rest on an assumption: `static-osc-strength-endogenous`, that the change in power is taken in percent; `p001-peak-shift-after`, that the peak is searched from 5.6 to 11 Hz; `p005-endogenous-during`, on the choice of the endogenous peak or of the unit of the test; and `p005-stimulation-during`, that electrode 4 is left out. Both verification rounds agreed with all 26 outcomes and nothing was proposed after the second, so there was no third round. It pins Zenodo record 45811. The paper, Alagapan, Schmidt, Lefebvre, Hadar, Shin and Frohlich, "Modulation of Cortical Oscillations by Low-Frequency Direct Cortical Stimulation Is State-Dependent" (PLoS Biology, doi:10.1371/journal.pbio.1002424), stimulates the cortex of three patients with epilepsy at 10 Hz for 5 s through subdural electrodes, with eyes closed, eyes open or in a working memory task, and reports that the change in power at the endogenous and the stimulation frequency depends on the state; a static summation model and a thalamo-cortical network model are used to explain it. The claims were written from the version of record, with most figures viewed as images; the paper links no code. The claims on the ECoG modulation indices (MI) and on the two models could be tested from the deposited spectra and simulations, but not the removal of the stimulation artifact, which needs the recorded voltage, nor the two claims of S1 Fig on the network without its thalamo-cortical or cortico-cortical loop. Those simulations are not deposited, and the full model rebuilt from the paper does not first show the eyes-open response the criteria ask for, in 0 of 34 and 0 of 32 runs. The MIs computed from the spectra are close to the printed ones: in P001 10 Hz power rises during stimulation in both states (0.0342 and 0.0414, against 0.034 and 0.0414), and after it the endogenous power rises with eyes closed and falls in the task (0.0309 and -0.0371, difference p = 0.0001). The tests take every trial and electrode pair as independent, as the paper's own do; with trials as the unit only 2 of the 10 claims judged by the rule for MI values are met by any combination of readings. `p001-peak-shift-during` is not reproduced: in none of the six readings of the criterion does the task-engaged peak rise during stimulation (7.55 to 7.25 Hz, p = 0.655, for single trials and electrodes at 5.6 to 11 Hz). The paper does not give the range searched, and electrodes averaged over trials with a search from 7 to 10, 11 or 12 Hz give exactly the printed 9.00 Hz and p = 0.0100, but this was found by scanning the data and does not decide the outcome. The shift after stimulation holds in two of six readings and is fragile. `figs5-local-enhancement` holds only for the pool, with a mean MI of 0.114 within 20 mm and 0.0059 (p = 0.305) beyond, where P001 and P008 rise and P005 falls. Round 1 found that the P005 decrease at 10 Hz rested on a band the authors did not use, that the peak shift depends on the range, that artifact left near the electrodes is a rival explanation of the local rise and that the match of P005's distance rows to trials was assumed; in reply pulse variants, every assignment of those rows and a test without the pairs showing excess power were added. Round 2 found that the deposited MIs of P005's electrode 4 looked like zeros, which printing them confirmed, that the assumption of `p005-endogenous-during` was stated wrongly, that the exact match for the peak shift was not reported and that P001's row order is assumed too; in reply 5,000 random orders of the assumed rows were run, all of which meet the S5 Fig criterion, but the rise left without the pairs showing excess is significant in only 41 to 45% of them, so the data do not settle whether the local rise goes beyond the artifact. No outcome changed in either round. The author asked a reader no questions. The author's run took about 50 minutes and the notebook about 5 minutes, nearly all of it network simulation, and nothing in the final run failed.""",
"""The recorded ECoG is not in the record, only spectra computed after artifact removal and filtering, so the artifact removal on which every result during stimulation rests cannot be checked, and the simulations of S1 Fig are missing too (major). The rows of ElectrodeDistance are described as trials, but their order is not given and differs between participants, and P008 has 12 rows with no values among 32, for 20 trials; taking the rows in file order gives wrong distances for P005 and P008, and the stimulating electrodes, whose spectra are zero, cannot confirm the match for 13 of the 17 trials of P005 and 20 of the 28 of P001 (major). The other findings on the data are minor. The deposited MIs of P005's electrode 4 are exactly 0 in every trial, state, epoch and band, though its spectra are in the file, which looks like a placeholder for an electrode the authors left out; keeping its spectra makes the eyes-open decrease at 10 Hz during stimulation no longer significant (p = 0.079), and leaving it out gives the printed p-values, 0.031 and 0.043. For the other 37 electrodes the MIs follow from the spectra to 1e-6 or better. During stimulation, power at 30, 40 and 50 Hz within 20 mm of the stimulated pair is a median 5 to 10% above that of the neighbouring frequencies, relative to before, which may be left over from the artifact or a response locked to the pulses; without the pairs that show it the mean 10 Hz MI there falls from 0.114 to 0.076. The parameter sweep of the static model does not agree with its example series, with 7 Hz power rising by 7.09% in one and 1.90% in the other for an oscillation 9 times as strong as the stimulation. P005 has 17 trials where Table 1 gives 18, P001 has 12 electrodes where it gives 24, and P005 has 16 where it gives 12. The file does not describe that all-zero spectra mark the stimulating electrodes, that the MIs are stored electrode by trial, the reverse of the spectra, or the unit of the power, and the electrodes have no names or positions. In the paper, the response function is printed as t.exp(-0.01t) where the deposited series are fitted by t.exp(-0.2t), cut at 30 ms; the P005 eyes-open MI at 10 Hz after stimulation is printed as 0.010 +/- 0.001 where the deposited MIs give a standard error of 0.0094; and the text names a two-sample t test between states where the legend of Figure 4B names a paired one. The questions put to the paper's authors are whether the endogenous band was centred on each electrode's own eyes-closed peak, as the deposited MIs show, over which range P001's peak was searched and whether spectra were averaged over trials or over electrodes first, what code or settings the network model used, as the rebuilt one does not respond at its endogenous frequency to the printed pulse and does not oscillate with the eyes-closed input of Table 2, whether the violet line of Figure 1F is a percentage, and whether electrode 4 of P005 was left out, and why.""",
"""The author's points on the protocol: it does not say what to do when the data reveal a method the criterion does not list, such as the per-electrode peaks and the search from 7 Hz, and both were shown and decided no outcome; it is unclear when to set `assumed` for a rule met by any combination of readings, and it was set where the main readings fail or the listed readings disagree; it does not say which value to record under `measured` when only some combinations pass, and a passing one was used and named in the notes; neither the paper nor the claims file says whether the bins at the edge of a band count, and both were run; the criterion gives no test for "higher than before" in a noisy simulation, and eight repetitions with a one-sided Wilcoxon test were used; no blocking reason is named for a failed precondition inside a criterion, and `methods_underspecified` was used; the text file under `paper/` drops the equations, which were read at Europe PMC; it does not cover a sibling deposit, Zenodo record 45783, with the same title and restricted files, which was noted and not used; and it does not give the severity when it is unknown which of two arrays is wrong, for which `major` was used under the "at most major" rule."""]
w=lambda s:textwrap.fill(s,80,break_long_words=False,break_on_hyphens=False)
open('docs/pilot-notes/alagapan-2016-01.md','w').write("# alagapan-2016, Alagapan et al. 2016\n\n"+"\n\n".join(map(w,P))+"\n")
S="""The paper's main finding, that the effect of 10 Hz cortical stimulation on brain oscillations depends on the patient's state, held up in this data for all three patients. These tests count every trial and electrode pair as independent, and most fail when trials are the unit. The deposited simulations of the static and network models also behave as reported. The shift of one patient's oscillation toward 10 Hz during stimulation in the task did not reproduce, most likely because the paper does not say which frequency range was searched, and its persistence afterwards held only under some ranges. Artifact removal and the role of the network model's feedback loops could not be tested, for lack of raw recordings and model settings."""
open('summaries/alagapan-2016-01.md','w').write(S+"\n")
print(len(S.split()))
E
python $TMPDIR/n.py; wc docs/pilot-notes/alagapan-2016-01.md; tail -c 50 summaries/abramson-2023-01.md | xxd | tail -1; grep -nP "—|–|\brather\b|\*\*" docs/pilot-notes/alagapan-2016-01.md summaries/alagapan-2016-01.md; git status --short; cat docs/pilot-notes/alagapan-2016-01.md
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR && python - <<'E'
s=open('n.py').read()
def r(a,b):
    global s
    assert s.count(a)==1,a
    s=s.replace(a,b)
r("does the task-engaged peak rise during stimulation (","does the task-engaged peak rise significantly during stimulation (the median goes from ")
r("the median goes from 7.55 to 7.25 Hz, p = 0.655, for","the median goes from 7.55 to 7.25 Hz, p = 0.655, for")
r("(0.0309 and -0.0371, difference p = 0.0001).","(0.0309 and -0.0371, difference p = 0.0001); the states also differ after stimulation in P005 at the endogenous frequency (difference p < 0.0001) and in P008 at 10 Hz (p = 0.0045).")
r("are met by any combination of readings. `p001","are met by any combination of readings, and none of the five with a significant difference between states. `p001") if "are met by any combination of readings. `p001" in s else r("MI values are met by any combination of readings.","MI values are met by any combination of readings, and none of the five with a significant difference between states.")
r("The deposited MIs of P005's electrode 4 are exactly 0","The deposited MIs of P005's electrode 4, a finding lowered from major to minor in round 2, are exactly 0")
r("depends on the patient's state, held up in this data for all three patients. These tests count every trial and electrode pair as independent, and most fail when trials are the unit.","depends on the patient's state, held up in this data for all three patients. The tests count every trial and electrode pair as independent, and no state difference holds with trials as the unit.")
r("The deposited simulations of the static and network models also behave as reported.","The deposited model simulations also behave as reported.")
r("because the paper does not say which frequency range was searched, and its persistence afterwards held only under some ranges.","because the paper does not give the frequency range searched; afterwards it held only under some ranges.")
open('n.py','w').write(s)
E
cd - >/dev/null; python $TMPDIR/n.py; grep -nP "—|–|\brather\b|\*\*" docs/pilot-notes/alagapan-2016-01.md summaries/alagapan-2016-01.md; git diff --stat; cat docs/pilot-notes/alagapan-2016-01.md summaries/alagapan-2016-01.md
```

```
116
# alagapan-2016, Alagapan et al. 2016

Twenty-two claims reproduced on the dataset, none partially, one not reproduced
and three blocked, two as `methods_underspecified` and one as `data_missing`.
Four outcomes rest on an assumption: `static-osc-strength-endogenous`, that the
change in power is taken in percent; `p001-peak-shift-after`, that the peak is
searched from 5.6 to 11 Hz; `p005-endogenous-during`, on the choice of the
endogenous peak or of the unit of the test; and `p005-stimulation-during`, that
electrode 4 is left out. Both verification rounds agreed with all 26 outcomes
and nothing was proposed after the second, so there was no third round. It pins
Zenodo record 45811. The paper, Alagapan, Schmidt, Lefebvre, Hadar, Shin and
Frohlich, "Modulation of Cortical Oscillations by Low-Frequency Direct Cortical
Stimulation Is State-Dependent" (PLoS Biology,
doi:10.1371/journal.pbio.1002424), stimulates the cortex of three patients with
epilepsy at 10 Hz for 5 s through subdural electrodes, with eyes closed, eyes
open or in a working memory task, and reports that the change in power at the
endogenous and the stimulation frequency depends on the state; a static
summation model and a thalamo-cortical network model are used to explain it. The
claims were written from the version of record, with most figures viewed as
[... 99 more lines not kept]
```

**Agent**

# alagapan-2016, Alagapan et al. 2016

Twenty-two claims reproduced on the dataset, none partially, one not reproduced and three blocked, two as `methods_underspecified` and one as `data_missing`. Four outcomes rest on an assumption: `static-osc-strength-endogenous`, that the change in power is taken in percent; `p001-peak-shift-after`, that the peak is searched from 5.6 to 11 Hz; `p005-endogenous-during`, on the choice of the endogenous peak or of the unit of the test; and `p005-stimulation-during`, that electrode 4 is left out. Both verification rounds agreed with all 26 outcomes and nothing was proposed after the second, so there was no third round. It pins Zenodo record 45811. The paper, Alagapan, Schmidt, Lefebvre, Hadar, Shin and Frohlich, "Modulation of Cortical Oscillations by Low-Frequency Direct Cortical Stimulation Is State-Dependent" (PLoS Biology, doi:10.1371/journal.pbio.1002424), stimulates the cortex of three patients with epilepsy at 10 Hz for 5 s through subdural electrodes, with eyes closed, eyes open or in a working memory task, and reports that the change in power at the endogenous and the stimulation frequency depends on the state; a static summation model and a thalamo-cortical network model are used to explain it. The claims were written from the version of record, with most figures viewed as images; the paper links no code. The claims on the ECoG modulation indices (MI) and on the two models could be tested from the deposited spectra and simulations, but not the removal of the stimulation artifact, which needs the recorded voltage, nor the two claims of S1 Fig on the network without its thalamo-cortical or cortico-cortical loop. Those simulations are not deposited, and the full model rebuilt from the paper does not first show the eyes-open response the criteria ask for, in 0 of 34 and 0 of 32 runs. The MIs computed from the spectra are close to the printed ones: in P001 10 Hz power rises during stimulation in both states (0.0342 and 0.0414, against 0.034 and 0.0414), and after it the endogenous power rises with eyes closed and falls in the task (0.0309 and -0.0371, difference p = 0.0001); the states also differ after stimulation in P005 at the endogenous frequency (difference p < 0.0001) and in P008 at 10 Hz (p = 0.0045). The tests take every trial and electrode pair as independent, as the paper's own do; with trials as the unit only 2 of the 10 claims judged by the rule for MI values are met by any combination of readings, and none of the five with a significant difference between states. `p001-peak-shift-during` is not reproduced: in none of the six readings of the criterion does the task-engaged peak rise significantly during stimulation (the median goes from 7.55 to 7.25 Hz, p = 0.655, for single trials and electrodes at 5.6 to 11 Hz). The paper does not give the range searched, and electrodes averaged over trials with a search from 7 to 10, 11 or 12 Hz give exactly the printed 9.00 Hz and p = 0.0100, but this was found by scanning the data and does not decide the outcome. The shift after stimulation holds in two of six readings and is fragile. `figs5-local-enhancement` holds only for the pool, with a mean MI of 0.114 within 20 mm and 0.0059 (p = 0.305) beyond, where P001 and P008 rise and P005 falls. Round 1 found that the P005 decrease at 10 Hz rested on a band the authors did not use, that the peak shift depends on the range, that artifact left near the electrodes is a rival explanation of the local rise and that the match of P005's distance rows to trials was assumed; in reply pulse variants, every assignment of those rows and a test without the pairs showing excess power were added. Round 2 found that the deposited MIs of P005's electrode 4 looked like zeros, which printing them confirmed, that the assumption of `p005-endogenous-during` was stated wrongly, that the exact match for the peak shift was not reported and that P001's row order is assumed too; in reply 5,000 random orders of the assumed rows were run, all of which meet the S5 Fig criterion, but the rise left without the pairs showing excess is significant in only 41 to 45% of them, so the data do not settle whether the local rise goes beyond the artifact. No outcome changed in either round. The author asked a reader no questions. The author's run took about 50 minutes and the notebook about 5 minutes, nearly all of it network simulation, and nothing in the final run failed.

The recorded ECoG is not in the record, only spectra computed after artifact removal and filtering, so the artifact removal on which every result during stimulation rests cannot be checked, and the simulations of S1 Fig are missing too (major). The rows of ElectrodeDistance are described as trials, but their order is not given and differs between participants, and P008 has 12 rows with no values among 32, for 20 trials; taking the rows in file order gives wrong distances for P005 and P008, and the stimulating electrodes, whose spectra are zero, cannot confirm the match for 13 of the 17 trials of P005 and 20 of the 28 of P001 (major). The other findings on the data are minor. The deposited MIs of P005's electrode 4, a finding lowered from major to minor in round 2, are exactly 0 in every trial, state, epoch and band, though its spectra are in the file, which looks like a placeholder for an electrode the authors left out; keeping its spectra makes the eyes-open decrease at 10 Hz during stimulation no longer significant (p = 0.079), and leaving it out gives the printed p-values, 0.031 and 0.043. For the other 37 electrodes the MIs follow from the spectra to 1e-6 or better. During stimulation, power at 30, 40 and 50 Hz within 20 mm of the stimulated pair is a median 5 to 10% above that of the neighbouring frequencies, relative to before, which may be left over from the artifact or a response locked to the pulses; without the pairs that show it the mean 10 Hz MI there falls from 0.114 to 0.076. The parameter sweep of the static model does not agree with its example series, with 7 Hz power rising by 7.09% in one and 1.90% in the other for an oscillation 9 times as strong as the stimulation. P005 has 17 trials where Table 1 gives 18, P001 has 12 electrodes where it gives 24, and P005 has 16 where it gives 12. The file does not describe that all-zero spectra mark the stimulating electrodes, that the MIs are stored electrode by trial, the reverse of the spectra, or the unit of the power, and the electrodes have no names or positions. In the paper, the response function is printed as t.exp(-0.01t) where the deposited series are fitted by t.exp(-0.2t), cut at 30 ms; the P005 eyes-open MI at 10 Hz after stimulation is printed as 0.010 +/- 0.001 where the deposited MIs give a standard error of 0.0094; and the text names a two-sample t test between states where the legend of Figure 4B names a paired one. The questions put to the paper's authors are whether the endogenous band was centred on each electrode's own eyes-closed peak, as the deposited MIs show, over which range P001's peak was searched and whether spectra were averaged over trials or over electrodes first, what code or settings the network model used, as the rebuilt one does not respond at its endogenous frequency to the printed pulse and does not oscillate with the eyes-closed input of Table 2, whether the violet line of Figure 1F is a percentage, and whether electrode 4 of P005 was left out, and why.

The author's points on the protocol: it does not say what to do when the data reveal a method the criterion does not list, such as the per-electrode peaks and the search from 7 Hz, and both were shown and decided no outcome; it is unclear when to set `assumed` for a rule met by any combination of readings, and it was set where the main readings fail or the listed readings disagree; it does not say which value to record under `measured` when only some combinations pass, and a passing one was used and named in the notes; neither the paper nor the claims file says whether the bins at the edge of a band count, and both were run; the criterion gives no test for "higher than before" in a noisy simulation, and eight repetitions with a one-sided Wilcoxon test were used; no blocking reason is named for a failed precondition inside a criterion, and `methods_underspecified` was used; the text file under `paper/` drops the equations, which were read at Europe PMC; it does not cover a sibling deposit, Zenodo record 45783, with the same title and restricted files, which was noted and not used; and it does not give the severity when it is unknown which of two arrays is wrong, for which `major` was used under the "at most major" rule.

---

The paper's main finding, that the effect of 10 Hz cortical stimulation on brain oscillations depends on the patient's state, held up in this data for all three patients. The tests count every trial and electrode pair as independent, and no state difference holds with trials as the unit. The deposited model simulations also behave as reported. The shift of one patient's oscillation toward 10 Hz during stimulation in the task did not reproduce, most likely because the paper does not give the frequency range searched; afterwards it held only under some ranges. Artifact removal and the role of the network model's feedback loops could not be tested, for lack of raw recordings and model settings.

## End of run

11 turns, 2 minutes, $1.12 at API prices, result: success.
