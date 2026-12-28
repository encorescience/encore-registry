# kennedy-2020 · recorder · run 52245562577

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5 | while read f; do echo "== $f"; cat "$f"; done; python tools/readme_row.py kennedy-2020; ls transcripts/kennedy-2020 summaries | head -50; wc -c attempts/kennedy-2020-01.yaml claims/kennedy-2020.yaml transcripts/kennedy-2020/*.md; grep -n -A25 -B3 '001182' targets/dandisets.json | head -80
```

**Agent calls Read**

```json
{
 "file_path": "attempts/kennedy-2020-01.yaml"
}
```

```
<persisted-output>
Output too large (39KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6f8090f6-ac41-4e97-97a3-f2636c5f7c7b/tool-results/bmo0ayk90.txt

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
1	schema_version: 3
2	id: kennedy-2020-01
3	datasets:
4	- archive: dandi
5	  id: "001182"
6	  version: 0.240827.1656
7	  doi: 10.48324/dandi.001182/0.240827.1656
8	  relation: primary
9	paper: doi:10.1038/s41586-020-2728-4
10	date: 2026-11-10
11	entry: kennedy-2020
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-5
19	    protocol: pilot-14
20	  runner:
[... 1143 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/kennedy-2020.yaml"
}
```

```
1	# Claims for Kennedy, Kunwar, Li et al. (2020), Nature 586, 730-734, on DANDI:001182.
2	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-11-10,
3	# protocol as stated in docs/protocol.md (version pilot-14). No data of the dataset were seen.
4	#
5	# Text read: the accepted author manuscript in Europe PMC (PMC7606611, NIHMS1606924), full text,
6	# with its Methods, figure legends and Extended Data legends 1 to 10, and Supplementary Table 1
7	# (41586_2020_2728_MOESM1_ESM.pdf, the table of statistical tests). The version of record was not
8	# read. No main-text PDF was supplied, so no figure was looked at; claims rest on the text, the
9	# legends and Supplementary Table 1.
10	#
11	# Code read: https://github.com/DJALab/VMHdm_persistence at commit 7e5911b28deb10c0327d6b51330534dbafa04469
12	# (2021-11-15). It holds MATLAB scripts for the fiber photometry (data_analysis/fiberphotometry), the
13	# Fig 3m decoder (Fig3m_naiveBayes_multiclass.m), the population decay fits of Fig 2d and 3b
14	# (downsampled_MEI_traces.m), the cross-day correlation of ED Fig 7c
15	# (ED7c_representation_separation_spearman.m), and the six network models of Fig 4
16	# (network_models). It does not hold the cell extraction, the responsive-cell selection, the peak and
17	# half-peak times, the preference index, the PCA, the time-resolved decoders, the autocorrelation of
18	# the imaging data, or the two data similarity scores; computeMetricDiagonal and applyMetricToRaster,
19	# which the model scripts call, are missing. The scripts read a MATLAB struct `expt` (mice indexed
20	# 1, 3, 4, 5 and 7; days session1 to session3; stimuli named rat, male, toy, USS and tone) that is not
[... 885 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "transcripts/kennedy-2020/author-report.md"
}
```

```
1	I tested 1 of the 39 claims and blocked the other 38. The entry passes `tools/entry.py all` (0 errors; the notebook runs in about 21 s), and the handover is built in `executed/kennedy-2020/handover/`. The main reason so much is blocked: the dataset holds no stimulus times or names, so no stimulus response can be located.
2	
3	**1. Outcomes**
4	
5	| Claims | Outcome |
6	|---|---|
7	| `imaging-cell-counts` | not_reproduced as the claims file states it (see below); a reader is asked |
8	| 20 photometry, behaviour, optogenetics, tetanus toxin, slice and silicon probe claims (`fig1*`, `ed1` to `ed4`, `ed6`) | blocked, data_missing |
9	| 15 imaging claims (`fig2*`, `fig3*`, `ed7*`, `ed9`, `fig4cd`, `fig4g`) | blocked, metadata_insufficient |
10	| 3 model claims (`fig4e`, `fig4h`, `fig4ijk`) | blocked, metadata_insufficient, because they depend on blocked imaging claims |
11	
12	**2. The dataset (DANDI:001182, version 0.240827.1656)**
13	
14	- **Version:** this is the only published version and the paper cites none. The draft holds the same files with the same blobs and sizes.
15	- **What it holds:** 15 files, one per mouse (M1 to M5) and day (1 to 3). Each has a frames-by-cells trace matrix and one annotation, "Ch1: baseline", which is empty for M3, M4 and M5.
16	- **What it lacks:**
17	  - stimulus onset times and stimulus names;
18	  - cell identifiers, cell footprints and the registration of cells across days;
19	  - the photometry, behaviour, slice and silicon probe data, which are not anywhere else on DANDI either.
20	- **Cell counts match the paper exactly:** summed over the five mice, the days hold 203, 183 and 176 cells, a mean of 187.33 with an SEM of 8.09. That is the paper's 187.3 ± 8.1, which supports that these are the paper's cells.
[... 24 more lines not kept]
```

**Agent calls Bash**

```bash
cat /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6f8090f6-ac41-4e97-97a3-f2636c5f7c7b/tool-results/bmo0ayk90.txt | head -c 22000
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
[... 288 more lines not kept]
```

**Agent calls Bash**

```bash
cat /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6f8090f6-ac41-4e97-97a3-f2636c5f7c7b/tool-results/bmo0ayk90.txt | tail -c +22001
```

```
erification round agreed with 25 of the 27 outcomes and gave
`fig5-turning-components-r` as partially reproduced and `fig5-v-precedes-lag`
as blocked where the record had reproduced and not reproduced; the author kept
the first, and with saved checkpoint copies of the turning notebooks that
colour three more flies changed the second to reproduced (assumed). The second
round agreed with 25 outcomes, would have rated `fig5-v-precedes-lag`
partially reproduced, which the author kept as reproduced with the
disagreement recorded, and held that `methods-photobleaching` had not been
shown too large; the author proposed reproduced, and a third round reviewed
that one claim and agreed. CRCNS has one published state of fly-1, recorded as
`unversioned`. The paper, Aimon, Katsuki, Jia, Grosenick, Broxton, Deisseroth,
Sejnowski and Greenspan, "Fast near-whole-brain imaging in adult Drosophila
during responses to stimuli and behavior" (PLoS Biology 17(2):e2006732),
images head-fixed flies on a ball with a light field microscope, with GCaMP6
and ArcLight under pan-neuronal and restricted drivers, and reports regional
responses to odor and UV light, a global increase of activity with walking,
local activation with grooming, antisymmetric patterns with turning, PCA/ICA
components that match anatomy and track turning, dopaminergic maps matching
PPL1 neurons, and voltage components with slow state switches and fast
activity. The claims were written from the version of record and S1 Data, and
[... 288 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/kennedy-2020; for f in *-report.md; do [ $f = author-report.md ] || { echo "=== $f"; cat $f; }; done
```

```
<persisted-output>
Output too large (30.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6f8090f6-ac41-4e97-97a3-f2636c5f7c7b/tool-results/bc73ggzyz.txt

Preview (first 2KB):
=== answer-report.md
There was one question, and I changed the claims file to answer it.

**imaging-cell-counts: claims file changed.** The question was right: 187.3 ± 8.1 is the number of cells imaged each day summed over the five mice, not per mouse. The paper's own counts show this, without using the dataset's numbers:
- Fig 2j gives 202 rat-responsive cells "from 5 mice across 3 days", and Fig 3e gives 133 USS-responsive cells.
- The text says 74.4% of neurons respond to at least one stimulus.
- At 187.3 cells per mouse per day there would be about 2,810 cell-days, and about 2,090 of them would have to respond. That is far more than those counts allow.
- Summed over the mice there are about 562 cell-days and 418 responders, which fits.

So the 78 tracked cells are also a total over the five mice: 42% of 187.3, the Methods' "Roughly half of all cells could be registered". I updated the statement, both units and the criterion, and removed the two readings of the tracked count. The claim is now reproduced when both counts are within tolerance. I set `answered: 2026-11-10`.

`python tools/claims_check.py` passes all quotes. It still reports two p-values it cannot find (1.8e-05 and 5.2e-05). The earlier check already confirmed both in Supplementary Table 1, where they are printed with a non-ASCII hyphen. Only `claims/kennedy-2020.yaml` and `questions/kennedy-2020.yaml` are modified, and nothing is committed or pushed.
=== author-answers-report.md
One question was answered, and with the amended claim `imaging-cell-counts` goes from `not_reproduced` to `partially_reproduced`: the cells per day now match, and the 78 tracked cells still can't be measured. The lock, check and run passed (0 errors, notebook runs in 40 s). The handover is built
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
ls -t summaries | head -4 | while read f; do echo "== $f"; cat summaries/$f; echo; done; head -12 docs/pilot-notes/knierim-2000-02.md
```

```
Exit code 1
ls: cannot access 'summaries': No such file or directory
head: cannot open 'docs/pilot-notes/knierim-2000-02.md' for reading: No such file or directory
```

**Agent calls Bash**

```bash
cd  head -c 17000 /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6f8090f6-ac41-4e97-97a3-f2636c5f7c7b/tool-results/bc73ggzyz.txt | tail -c +1400
```

```
ified, and nothing is committed or pushed.
=== author-answers-report.md
One question was answered, and with the amended claim `imaging-cell-counts` goes from `not_reproduced` to `partially_reproduced`: the cells per day now match, and the 78 tracked cells still can't be measured. The lock, check and run passed (0 errors, notebook runs in 40 s). The handover is built in `executed/kennedy-2020/handover/`. I have not verified the work, committed or pushed.

**The question (`imaging-cell-counts`).** I had asked whether the paper's "187.3±8.1 cells imaged per day" means per mouse and day, or summed over the five mice. The reader found that the claims file had misread the unit and amended the claim:
- **New unit:** "cells per day, summed over the 5 mice". The reader's reason is the paper's own counts: 202 rat-responsive cells (Fig 2j), 133 USS-responsive cells (Fig 3e), and 74.4% of neurons responding to at least one stimulus. Those fit about 562 cell-days, not about 2810.
- **Tracked count:** the 78 cells are now a total over the five mice. The clause giving two readings of it is gone.
- **Criterion:** reproduced only when both counts are within tolerance.

**Re-run on the amended claim:**

| Claim | Earlier outcome | Outcome now |
|---|---|---|
| `imaging-cell-counts` | `not_reproduced`, measured 37.47 cells per mouse and day (SEM 3.26) | `partially_reproduced`, measured 187.33 |

- **Cells per day:** summed over the five mice, the three days hold 203, 183 and 176 cells. That is a mean of 187.33 with an SEM over the days of 8.09, inside 187.3 +/- 8.1.
- **Tracked cells:** the files hold no cross-day registration, cell identifiers or footprints, so the count can't be measured. The data only bound it: the smallest day of each mouse sums to 158 cells, and 78 is 42% of the cells per day, the Methods' "roughly half".
- **Why partially reproduced:** the criterion needs both counts and only one could be tested. bennett-2024-01 recorded a claim with an untestable part the same 
[... 111 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +17001 /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6f8090f6-ac41-4e97-97a3-f2636c5f7c7b/tool-results/bc73ggzyz.txt
```

```
queried the archive: it holds only the 15 `sub-M*-session*_behavior.nwb` files, all with the same layout (cell 7), and the only deposit is the microendoscope traces. A DANDI search found no other dandiset for this paper. |
| fig1km-thigmotaxis, ed2abc-no-lingering-odor, ed2e-chr2-thigmotaxis, fig1j-silencing-reduces-avoidance, fig1lmn-silencing-before, fig1lmn-silencing-after, ed3b-velocity-unchanged, ed3j-eyfp-control (8) | blocked, data_missing | Open-field, home-cage and optogenetic behaviour are not in the dandiset. The only annotation channel is "Ch1: baseline" (cell 7). |
| ed4d-glutamatergic-connectivity, ed4g-follower-cells | blocked, data_missing | Slice physiology and slice imaging are not in the dandiset. |
| ed6-ephys-heterogeneous | blocked, data_missing | Silicon probe data are not in the dandiset. |
| imaging-cell-counts | partially_reproduced | Summed over the 5 mice, cells per day are 203, 183 and 176. That is a mean of 187.33 with an SEM of 8.09 over the 3 days, against 187.3 ± 8.1, so this part is within tolerance (cell 20). The 78 tracked cells cannot be measured: the files hold no cross-day registration, no IDs and no footprints, and cell 17 finds no index-matched identity (0 of 15 day pairs at p < 0.05). The criterion needs both counts, so the claim is only partly reproduced. |
| fig2cd-population-persistent, fig3ab-uss-persistent, fig2jo-diverse-peak-times, fig2hi-rat-mouse-overlap, fig3gj-uss-intermingled, fig3k-few-stimuli-per-cell, fig3l-mostly-excited, ed7b-habituation, fig4cd-autocorrelation, fig4g-rat-uss-specificity (10) | blocked, metadata_insufficient | Each needs stimulus onset times and stimulus identity, and the files have neither: `stimulus/presentation`, `stimulus/templates`, `intervals` and `acquisition` are all empty (cells 5 and 7). M3–M5 have no annotation at all. The steps the notebook finds at about 100 s spacing could at most suggest segment edges, not stimulus labels; I agree that inferring the stimuli from the responses 
[... 100 more lines not kept]
```

**Agent calls Bash**

```bash
cd  for f in agarwal-2018-01 aimon-2019-01 aksenov-2026-01; do echo "== $f"; cat summaries/$f.md; done; cat summaries/README.md; git status --short
```

```
== agarwal-2018-01
None of the paper's main findings could be tested in this data, because the dataset lacks the recordings behind them. That covers the larger cAMP responses to PGE1 and forskolin in non-raft membrane, the higher basal cAMP there, and the stronger effects of PDE2 and PDE4 inhibition near the membrane than in the cytosol. Of the paper's experiments the dataset holds only one supplementary set, 45 recordings with a low dose of isoproterenol. Its findings, including the smaller lipid raft responses after cholesterol depletion, could not be tested either, because the treated cells are not labelled. Two of the paper's example traces do match recordings in the dataset, so these are the authors' own data.
== aimon-2019-01
Of the paper's main findings, the correlation of global brain activity with walking and the components that track turning, with inverted V components leading claw-like ones, held up in this data. The turning results take the component shapes from colours in the authors' code, and the lead rests on 2 of the paper's 6 pairs. The regional maps of responses to odor, light, walking, grooming and turning, the match of components to anatomy and the ArcLight voltage findings could not be tested, mainly because the template alignment and region masks are not deposited. Several recordings are also missing, among them the norpA, Cha-Gal4 and GFP control flies. Two methods details, photobleaching and the point spread function, held up.
== aksenov-2026-01
The paper's main findings mostly hold up in this data: more rabbit cortex experiments have a neuron correlated with tissue PO2 than surrogate experiments give by chance, only delta of seven LFP bands exceeds chance, and participating neuron clusters predict PO2 better. The delta result needed each LFP file's bands paired with their own recording's PO2, as the deposited files pair them with another experiment's. The single-neuron counts match only in part, as the paper leaves the defining time window 
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
cat > docs/pilot-notes/kennedy-2020-01.md <<'EOF'
# kennedy-2020, Kennedy et al. 2020

No claim reproduced on the dataset, one partially, none not reproduced and 35
blocked, 20 for missing data and 15 for insufficient metadata; the three model
claims, which also use the paper's model code (`with_inputs`), are counted
apart and are blocked for insufficient metadata, as they depend on blocked
imaging claims. No outcome is marked as resting on an assumption. Both
verification rounds agreed with all 39 outcomes, and nothing was proposed after
the second, so there was no third round. It pins version 0.240827.1656, the
only published version. The paper, Kennedy, Kunwar, Li et al.,
"Stimulus-specific hypothalamic encoding of a persistent defensive state"
(Nature 586, 730-734), records and silences SF1 neurons of the mouse VMHdm and
reports that their activity outlasts exposure to a rat by over a minute, that
silencing them reduces the lasting thigmotaxis that follows, that single cells
respond to rat, mouse, toy rat, ultrasonic sweep (USS) and tone with diverse
dynamics from which the stimulus can be decoded, and that of six network models
only two match both the dynamics and the stimulus specificity. The claims were
written from the accepted author manuscript and Supplementary Table 1, without
the figures, and a check of the claims file against the paper corrected eleven
things before the attempt. The dataset holds the microendoscopic imaging traces
only, so the 20 claims on photometry, behaviour, optogenetics, tetanus toxin,
slices and silicon probes had no data, and the 15 on imaged responses could not
be tested because no stimulus time or name is given; inferring onsets from the
responses was judged circular. The one claim tested, `imaging-cell-counts`, is
partial: summed over the five mice the three days hold 203, 183 and 176 cells,
a mean of 187.33 with an SEM of 8.09 against the paper's 187.3 +/- 8.1, which
supports that these are the paper's cells, but the 78 cells tracked across days
cannot be measured. It was first recorded as not reproduced, as the claims file
gave the count per mouse and day, where the data hold 37.47; the author asked a
reader in `questions/kennedy-2020.yaml`, who amended the claim to the sum over
the mice from the paper's own counts of responsive cells. Round 1 found no point
that affected a conclusion and asked which mouse was imaged at 20 Hz, how the
segments of the traces compare with the protocol and what the text fields hold,
and the answers were added to the notebook. Round 2 found that the statement
that nothing suggests a wrong rate for mouse M5 was contradicted by the printed
numbers, and that the segment counts outside the baselines hold for M1 and M2
only; both were corrected. The author's run took about 16 minutes, and the
notebook ran in about 21 s at first and 45 s at the end. Nothing failed.

No file holds the time or identity of any stimulus presentation: the only
annotation is "Ch1: baseline", with three intervals in each M1 and M2 file and
none in the 9 files of M3, M4 and M5, and the paper's code reads the stimuli
from a MATLAB struct that is not public. This blocks 15 imaging claims and the
three model claims. The fiber photometry, the behaviour with optogenetics, the
tetanus toxin photometry, the slice recordings and the silicon probe recordings
are not in the dataset, nor in any other dandiset found, and the paper offers
its data on request; 20 of the 39 claims rest on them. The files hold no cell
identifiers, spatial footprints or cross-day registration, so the 78 tracked
cells cannot be found, and per-cell SDs do not match by column index across days
beyond the ordering of columns by amplitude (0 of 15 day pairs at p < 0.05).
Every file states a rate of 11 Hz, while the Methods say one of the five mice
was imaged at 20 Hz. M5 is the likely one, as its successive frames are not
independent, and 10 Hz fits it better than 11 Hz: at 10 Hz its steps are 101.6
to 101.8 s apart, against 101.2 to 101.9 s in M3 and M4. This is not shown, and
the data's owners are asked to confirm the rate; if it is 10 Hz, times taken
from the stated rate are 10/11 of the true ones in M5's files. The trace
description names VMHvl and GCaMP6m, where the paper imaged VMHdm/c with
GCaMP6s. The subject_id joins mouse and day, so the archive counts 15 subjects
for 5 mice, and all 15 files have the same session_start_time. The traces are
described both as DF/F and as a.u., and their values are not in the baseline SD
units of the Methods. Steps shared by many cells are often about 100 s apart
(121 of 258 gaps are between 90 and 115 s), and all 30 starts and ends of the
baseline intervals fall on such transitions, which is consistent with each file
joining separate recordings, but any joins are not marked, and the files last 25
to 34 minutes where 10 presentations at least five minutes apart need at least
45. In the paper's code repository, two functions that the model scripts call
are missing, and in several rows of Supplementary Table 1 the sample sizes and
degrees of freedom disagree with the figure legends. No question is put to the
paper's authors on method, since no outcome rests on a method choice.

The author's points on the protocol: it does not say how to record a claim with
one part that cannot be tested and another that fails on the claims file's
unit; the schema allows no null in `measured` when one of two expected values
cannot be measured, so the single number was given and explained in the notes;
it does not say how to do the shared-clock check when there is no trial table,
and every session was named as not established; it does not say whether stimulus
onsets may be inferred from the responses, which was judged circular; the model
simulations need no data but their scores do, and they were blocked for the same
reason as the claims they depend on, without running the MATLAB code; and
`questions/README.md` names question files by dandiset where the protocol and
the existing files use the paper key, which was followed.
EOF
cat > summaries/kennedy-2020-01.md <<'EOF'
None of the paper's main findings could be tested in this data. The dataset holds calcium imaging traces from SF1 neurons of the mouse hypothalamus (VMHdm), but not when or which stimulus was presented. That rules out testing the persistent and diverse responses to a rat and an ultrasonic sweep, the decoding of stimulus identity, and the network models fitted against them. The photometry and behaviour recordings behind the lasting response to a rat, and the reduced defensive behaviour when these neurons are silenced, are not in the dataset. Only the number of imaged cells could be checked, and it matches the paper at about 187 per day across five mice.
EOF
wc -w summaries/kennedy-2020-01.md; awk 'length>80' docs/pilot-notes/kennedy-2020-01.md; grep -nE '—|rather|\*\*' docs/pilot-notes/kennedy-2020-01.md summaries/kennedy-2020-01.md; git status --short docs summaries
```

```
111 summaries/kennedy-2020-01.md
?? docs/pilot-notes/kennedy-2020-01.md
?? summaries/kennedy-2020-01.md
```

**Agent calls Bash**

```bash
sed -i 's/network models fitted against them/network models compared with them/' summaries/kennedy-2020-01.md; cat docs/pilot-notes/kennedy-2020-01.md summaries/kennedy-2020-01.md | tail -3; wc -w summaries/kennedy-2020-01.md
```

```
`questions/README.md` names question files by dandiset where the protocol and
the existing files use the paper key, which was followed.
None of the paper's main findings could be tested in this data. The dataset holds calcium imaging traces from SF1 neurons of the mouse hypothalamus (VMHdm), but not when or which stimulus was presented. That rules out testing the persistent and diverse responses to a rat and an ultrasonic sweep, the decoding of stimulus identity, and the network models compared with them. The photometry and behaviour recordings behind the lasting response to a rat, and the reduced defensive behaviour when these neurons are silenced, are not in the dataset. Only the number of imaged cells could be checked, and it matches the paper at about 187 per day across five mice.
111 summaries/kennedy-2020-01.md
```

**Agent**

# kennedy-2020, Kennedy et al. 2020

No claim reproduced on the dataset, one partially, none not reproduced and 35 blocked, 20 for missing data and 15 for insufficient metadata; the three model claims, which also use the paper's model code (`with_inputs`), are counted apart and are blocked for insufficient metadata, as they depend on blocked imaging claims. No outcome is marked as resting on an assumption. Both verification rounds agreed with all 39 outcomes, and nothing was proposed after the second, so there was no third round. It pins version 0.240827.1656, the only published version. The paper, Kennedy, Kunwar, Li et al., "Stimulus-specific hypothalamic encoding of a persistent defensive state" (Nature 586, 730-734), records and silences SF1 neurons of the mouse VMHdm and reports that their activity outlasts exposure to a rat by over a minute, that silencing them reduces the lasting thigmotaxis that follows, that single cells respond to rat, mouse, toy rat, ultrasonic sweep (USS) and tone with diverse dynamics from which the stimulus can be decoded, and that of six network models only two match both the dynamics and the stimulus specificity. The claims were written from the accepted author manuscript and Supplementary Table 1, without the figures, and a check of the claims file against the paper corrected eleven things before the attempt. The dataset holds the microendoscopic imaging traces only, so the 20 claims on photometry, behaviour, optogenetics, tetanus toxin, slices and silicon probes had no data, and the 15 on imaged responses could not be tested because no stimulus time or name is given; inferring onsets from the responses was judged circular. The one claim tested, `imaging-cell-counts`, is partial: summed over the five mice the three days hold 203, 183 and 176 cells, a mean of 187.33 with an SEM of 8.09 against the paper's 187.3 +/- 8.1, which supports that these are the paper's cells, but the 78 cells tracked across days cannot be measured. It was first recorded as not reproduced, as the claims file gave the count per mouse and day, where the data hold 37.47; the author asked a reader in `questions/kennedy-2020.yaml`, who amended the claim to the sum over the mice from the paper's own counts of responsive cells. Round 1 found no point that affected a conclusion and asked which mouse was imaged at 20 Hz, how the segments of the traces compare with the protocol and what the text fields hold, and the answers were added to the notebook. Round 2 found that the statement that nothing suggests a wrong rate for mouse M5 was contradicted by the printed numbers, and that the segment counts outside the baselines hold for M1 and M2 only; both were corrected. The author's run took about 16 minutes, and the notebook ran in about 21 s at first and 45 s at the end. Nothing failed.

No file holds the time or identity of any stimulus presentation: the only annotation is "Ch1: baseline", with three intervals in each M1 and M2 file and none in the 9 files of M3, M4 and M5, and the paper's code reads the stimuli from a MATLAB struct that is not public. This blocks 15 imaging claims and the three model claims. The fiber photometry, the behaviour with optogenetics, the tetanus toxin photometry, the slice recordings and the silicon probe recordings are not in the dataset, nor in any other dandiset found, and the paper offers its data on request; 20 of the 39 claims rest on them. The files hold no cell identifiers, spatial footprints or cross-day registration, so the 78 tracked cells cannot be found, and per-cell SDs do not match by column index across days beyond the ordering of columns by amplitude (0 of 15 day pairs at p < 0.05). Every file states a rate of 11 Hz, while the Methods say one of the five mice was imaged at 20 Hz. M5 is the likely one, as its successive frames are not independent, and 10 Hz fits it better than 11 Hz: at 10 Hz its steps are 101.6 to 101.8 s apart, against 101.2 to 101.9 s in M3 and M4. This is not shown, and the data's owners are asked to confirm the rate; if it is 10 Hz, times taken from the stated rate are 10/11 of the true ones in M5's files. The trace description names VMHvl and GCaMP6m, where the paper imaged VMHdm/c with GCaMP6s. The subject_id joins mouse and day, so the archive counts 15 subjects for 5 mice, and all 15 files have the same session_start_time. The traces are described both as DF/F and as a.u., and their values are not in the baseline SD units of the Methods. Steps shared by many cells are often about 100 s apart (121 of 258 gaps are between 90 and 115 s), and all 30 starts and ends of the baseline intervals fall on such transitions, which is consistent with each file joining separate recordings, but any joins are not marked, and the files last 25 to 34 minutes where 10 presentations at least five minutes apart need at least 45. In the paper's code repository, two functions that the model scripts call are missing, and in several rows of Supplementary Table 1 the sample sizes and degrees of freedom disagree with the figure legends. No question is put to the paper's authors on method, since no outcome rests on a method choice.

The author's points on the protocol: it does not say how to record a claim with one part that cannot be tested and another that fails on the claims file's unit; the schema allows no null in `measured` when one of two expected values cannot be measured, so the single number was given and explained in the notes; it does not say how to do the shared-clock check when there is no trial table, and every session was named as not established; it does not say whether stimulus onsets may be inferred from the responses, which was judged circular; the model simulations need no data but their scores do, and they were blocked for the same reason as the claims they depend on, without running the MATLAB code; and `questions/README.md` names question files by dandiset where the protocol and the existing files use the paper key, which was followed.

---

None of the paper's main findings could be tested in this data. The dataset holds calcium imaging traces from SF1 neurons of the mouse hypothalamus (VMHdm), but not when or which stimulus was presented. That rules out testing the persistent and diverse responses to a rat and an ultrasonic sweep, the decoding of stimulus identity, and the network models compared with them. The photometry and behaviour recordings behind the lasting response to a rat, and the reduced defensive behaviour when these neurons are silenced, are not in the dataset. Only the number of imaged cells could be checked, and it matches the paper at about 187 per day across five mice.

## End of run

14 turns, 1 minutes, $1.04 at API prices, result: success.
