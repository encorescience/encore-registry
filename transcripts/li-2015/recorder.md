# li-2015 · recorder · run 52401930583

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5) docs/pilot-notes/knierim-2000-02.md; do echo "=== $f"; cat $f; done; python tools/readme_row.py li-2015; ls docs/pilot-notes summaries transcripts/li-2015 attempts | grep -n "li-2015\|report\|summaries"; wc attempts/li-2015-03.yaml claims/li-2015.yaml transcripts/li-2015/*-report.md; ls summaries | tail -3
```

```
<persisted-output>
Output too large (40.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4124defc-f843-4677-98b1-55fef3fc0248/tool-results/bqltdkf95.txt

Preview (first 2KB):
=== docs/pilot-notes/abramson-2023-01.md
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

**Agent calls Bash**

```bash
cat transcripts/li-2015/author-report.md; python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
def w(x):
    if isinstance(x,dict):
        if any(isinstance(v,str) and '000010' in v for v in x.values()): print(json.dumps(x,indent=1))
        for k,v in x.items():
            if '000010' in k: print(k,json.dumps(v,indent=1))
            w(v)
    elif isinstance(x,list):
        for v in x: w(v)
w(d)
E
```

```
# Report: `li-2015-03`

The attempt is complete through step 6. The entry, the record and the handover package are written, and `entry.py all` passes with 0 errors. I saw no results from earlier attempts. I only saw the file names of the old claims files under `claims/li-2015/` and did not open them. Nothing was committed.

## 1. Outcomes

38 claims: 22 reproduced, 3 partially reproduced, 3 not reproduced, 10 blocked for missing data and 1 for an unspecified method. An asterisk marks an outcome that rests on a stated assumption.**Correction to the tally above:** it is 21 reproduced, not 22 (21 + 3 + 3 + 11 blocked = 38).

| Claim | Outcome | Result (paper in brackets) |
|---|---|---|
| behaviour-performance | reproduced | 75.8% correct, 14.0% early licks (78.4, ~13) |
| units-classification | partial | labels exact; measured widths give 158 / 1,241 / 9 (124 / 1,245 / 39) |
| fig2-selective-fraction | reproduced | 912 of 1,245, exact |
| fig2d-preparatory-perimovement | reproduced | 219 / 389 / 304, as in the figure, not the text |
| fig2c-selectivity-time-course | reproduced | peak 0.20 s after the cue |
| fig2c-population-dynamics | reproduced | holds in all 24 readings |
| ed2c-error-trials-predict-choice | reproduced | r = -0.10, -0.48, -0.44 (-0.12, -0.47, -0.43) |
| fig2e-equal-contra-ipsi | reproduced | 427 and 485, exact |
| ed1-no-population-contra-bias | reproduced | P = 0.44 overall, but P = 0.024 in the late delay |
| contra-ipsi-selectivity-forms | reproduced | slight majority, 53.5% |
[... 90 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/li-2015-03.yaml"
}
```

```
1	schema_version: 3
2	id: li-2015-03
3	datasets:
4	- archive: dandi
5	  id: '000010'
6	  version: 0.220126.1905
7	  doi: 10.48324/dandi.000010/0.220126.1905
8	  relation: primary
9	- archive: crcns
10	  id: alm-1
11	  version: unversioned
12	  doi: 10.6080/K0MS3QNT
13	  relation: primary
14	- archive: crcns
15	  id: alm-2
16	  version: unversioned
17	  doi: 10.6080/K04M92GX
18	  relation: primary
19	paper: doi:10.1038/nature14178
20	date: '2026-12-28'
[... 1352 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/li-2015.yaml"
}
```

```
1	# Claims for Li, Chen, Guo, Gerfen & Svoboda (2015), "A motor cortex circuit for motor planning and
2	# movement", Nature 519, 51-56, doi:10.1038/nature14178, across its three datasets, DANDI 000010,
3	# CRCNS alm-1 and CRCNS alm-2.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-28,
5	# protocol as stated in docs/protocol.md (Reader, steps 1 to 4).
6	#
7	# Text read. The version of record, as text extracted from the PDF under paper/ (main text, Methods,
8	# legends of Figures 1 to 5 and of Extended Data Figures 1 to 7). The paper has no other supplement.
9	# The figures were read from the PDF, except Extended Data Fig. 4 (images of ChR2 expression). Values said to be "measured" are bar heights and curves of the PDF's
10	# drawings, scaled by their axes. The extraction prints "=" as "5", both "<" and "~" as ",", ">" as ".",
11	# "+/-" as "6" and a minus sign as "2"; quotes keep these glyphs. The r and P values of
12	# ed2c-error-trials-predict-choice are printed only inside Extended Data Fig. 2c and were read from the
13	# PDF, so tools/claims_check.py reports P = 0.004 as not found in the text.
14	#
15	# Code. The paper links none. The descriptions of alm-1 and alm-2 mention MATLAB scripts that
16	# reproduce the figures. They are files of the datasets, so they were not opened and no method below
17	# comes from them; an author may use them to settle a detail named as open.
18	#
19	# Earlier claims files. The three files under claims/li-2015/ were read, and ids are reused where a
20	# finding is the same. Where one of them joined findings that are separate here, the ids are
[... 1117 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4124defc-f843-4677-98b1-55fef3fc0248/tool-results/bqltdkf95.txt"
}
```

```
1	=== docs/pilot-notes/abramson-2023-01.md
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
[... 574 more lines not kept]
```

**Agent calls Bash**

```bash
python tools/readme_row.py li-2015; ls -la transcripts/li-2015 summaries | tail -40; wc -w docs/pilot-notes/*.md | tail -30; ls docs/pilot-notes | grep li-2015
```

**Agent calls Bash**

```bash
cd transcripts/li-2015; for f in *-report.md; do [ $f = author-report.md ] || { echo "=== $f"; cat $f; }; done
```

```
| [000010](https://dandiarchive.org/dandiset/000010), [CRCNS:alm-1](http://crcns.org/data-sets/motor-cortex/alm-1), [CRCNS:alm-2](http://crcns.org/data-sets/motor-cortex/alm-2) | [Li et al. 2015](https://doi.org/10.1038/nature14178) | 21 | 3 | 3 | 11 | [`li-2015`](entries/li-2015) |
-rw-r--r--  1 runner runner   729 Dec 28 22:54 zeydabadinezhad-2023-01.md
-rw-r--r--  1 runner runner   656 Dec 28 22:54 zhai-2025-01.md
-rw-r--r--  1 runner runner   679 Dec 28 22:54 zhai-2025-02.md
-rw-r--r--  1 runner runner   739 Dec 28 22:54 zhai-2025-03.md
-rw-r--r--  1 runner runner   706 Dec 28 22:54 zhang-2021-01.md
-rw-r--r--  1 runner runner   781 Dec 28 22:54 zhang-2022-01.md
-rw-r--r--  1 runner runner   745 Dec 28 22:54 zhao-2024-01.md
-rw-r--r--  1 runner runner   754 Dec 28 22:54 zheng-2022-01.md
-rw-r--r--  1 runner runner   699 Dec 28 22:54 zheng-2024-01.md
-rw-r--r--  1 runner runner   690 Dec 28 22:54 zheng-2026-01.md
-rw-r--r--  1 runner runner   714 Dec 28 22:54 zhong-2026-01.md
-rw-r--r--  1 runner runner   612 Dec 28 22:54 zhu-2022-01.md
-rw-r--r--  1 runner runner   725 Dec 28 22:54 zhu-2023-02.md
-rw-r--r--  1 runner runner   747 Dec 28 22:54 zhu-2026-01.md
-rw-r--r--  1 runner runner   612 Dec 28 22:54 zhuang-2025-01.md
-rw-r--r--  1 runner runner   682 Dec 28 22:54 zynudheen-2026-01.md

transcripts/li-2015:
total 952
[... 55 more lines not kept]
```

```
<persisted-output>
Output too large (35.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4124defc-f843-4677-98b1-55fef3fc0248/tool-results/byw83nfkf.txt

Preview (first 2KB):
=== author-revise-1-report.md
The round-1 revision of `li-2015-03` is finished: no outcome changed. The full re-run passed in 680 s with 0 check errors. The conclusions I revised match the new numbers, and the other outputs did not move.

## Outcomes
The verifier gave the same outcome as the record on all 38 claims: 21 reproduced, 3 partially reproduced, 3 not reproduced and 11 blocked. `fig3f-pt-contra-selectivity` stays not reproduced but is now marked as resting on an assumption.

## Corrected
- **Second-pulse jitter (`ed5g-it-second-pulse-jitter`):** the verifier was right that the collision rule removed the wrong pulses. With only spontaneous spikes counted, jitter falls from 0.277 to 0.216 ms, in 17 of 23 neurons. Rows with collisions kept, conditioned pairs only, and per-neuron counts are added.
- **PT contra-selectivity (`fig3f-pt-contra-selectivity`):** the verifier put the two passing DANDI rows down to unmarked test light, but they still pass without those trials.
  - They come from one session whose clock restarts, where DANDI's spikes land in the wrong trials. With alm-1's trial numbers, no DANDI row passes.
  - One combination outside the script's own settings does pass, at P = 0.051 for all task-selective neurons. It is disclosed, and it is why the claim now rests on an assumption.
- **Imaging distances:** these are now in micrometres, using the zoom recorded in the raw image headers. P is 0.029 for both the mean and the median.

## Added
- **Clustering without each mouse:** the two clustering results rest on mouse an022. Without it, neither is significant when labels are shuffled within fields.
- **Light check:** it now covers all 99 sessions, and the main counts are also shown without ANM210862_20130627.
[... 3 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4124defc-f843-4677-98b1-55fef3fc0248/tool-results/byw83nfkf.txt"
}
```

```
1	=== author-revise-1-report.md
2	The round-1 revision of `li-2015-03` is finished: no outcome changed. The full re-run passed in 680 s with 0 check errors. The conclusions I revised match the new numbers, and the other outputs did not move.
3	
4	## Outcomes
5	The verifier gave the same outcome as the record on all 38 claims: 21 reproduced, 3 partially reproduced, 3 not reproduced and 11 blocked. `fig3f-pt-contra-selectivity` stays not reproduced but is now marked as resting on an assumption.
6	
7	## Corrected
8	- **Second-pulse jitter (`ed5g-it-second-pulse-jitter`):** the verifier was right that the collision rule removed the wrong pulses. With only spontaneous spikes counted, jitter falls from 0.277 to 0.216 ms, in 17 of 23 neurons. Rows with collisions kept, conditioned pairs only, and per-neuron counts are added.
9	- **PT contra-selectivity (`fig3f-pt-contra-selectivity`):** the verifier put the two passing DANDI rows down to unmarked test light, but they still pass without those trials.
10	  - They come from one session whose clock restarts, where DANDI's spikes land in the wrong trials. With alm-1's trial numbers, no DANDI row passes.
11	  - One combination outside the script's own settings does pass, at P = 0.051 for all task-selective neurons. It is disclosed, and it is why the claim now rests on an assumption.
12	- **Imaging distances:** these are now in micrometres, using the zoom recorded in the raw image headers. P is 0.029 for both the mean and the median.
13	
14	## Added
15	- **Clustering without each mouse:** the two clustering results rest on mouse an022. Without it, neither is significant when labels are shuffled within fields.
16	- **Light check:** it now covers all 99 sessions, and the main counts are also shown without ANM210862_20130627.
17	- **Authors' scripts:** the lines behind each setting are quoted in the notebook.
18	- **Smaller points:** I added what the verifier asked for on jitter against random spikes, spike-width convention, undefin
[... 349 more lines not kept]
```

**Agent calls Bash**

```bash
cd  head -3 docs/pilot-notes/li-2015-02.md docs/pilot-notes/zhai-2025-03.md docs/pilot-notes/yu-2016-03.md; cat summaries/zhai-2025-03.md summaries/zhu-2026-01.md; grep -c "assumed: true" attempts/li-2015-03.yaml
```

```
==> docs/pilot-notes/li-2015-02.md <==
# crcns-alm-1, Li et al. 2015

Twelve claims reproduced (one on an assumption), four partially (one on an

==> docs/pilot-notes/zhai-2025-03.md <==
# zhai-2025, Zhai et al. 2025, third attempt

Twenty-five claims reproduced on the dataset, none partially, one not

==> docs/pilot-notes/yu-2016-03.md <==
# crcns-ssc-7, Yu et al. 2016

Twenty-four claims reproduced (one on an assumption), 13 partially (three on an
Most of the paper's main findings held up in this data: the opposite shifts in excitability and cortical synaptic strength of direct and indirect pathway spiny projection neurons between levodopa on- and off-states, the elevated acetylcholine release in the off-state, and the roles of M1 receptors and CDGI in this plasticity and in dyskinesia. One did not: the D1 antagonist SCH 23390 did not significantly reverse the higher dendritic excitability of on-state dSPNs (P = 0.066), as one cell's site pair is missing from the files. The spine density changes could not be tested, since the dataset holds only raw image stacks and the paper's semi-manual counting cannot be repeated. The synaptic results rest on a stand-in event detector.
The paper's main findings held up in this data, though the spike-timing analyses started from correlations the authors had already computed. About a fifth of V1 neurons were selective for border ownership, in every layer including the input layers. When the stimulus was an object's border instead of a grating, spike timing between layers shifted in favour of the superficial and deep layers, and pairs with more of this flow showed stronger ownership signals. Some results weaken when shared neurons are accounted for, and some depend on a stimulus orientation whose choice the paper does not explain. Overlapping receptive fields and shared orientation preference across depth could not be tested, because the responses are not in the dataset.
6
```

**Agent calls Bash**

```bash
cat > $TMPDIR/n.txt <<'E'
Twenty-one claims reproduced on the datasets, three partially and three not reproduced; eleven are blocked, ten for missing data and `reaction-time` for underspecified methods. Six outcomes rest on an assumption. Both verification rounds agreed with all 38 outcomes and nothing was proposed after the second, so there was no third round. It pins version 0.220126.1905 of DANDI:000010, with CRCNS alm-1 and alm-2 recorded as `unversioned`. The paper, Li, Chen, Guo, Gerfen and Svoboda, "A motor cortex circuit for motor planning and movement" (Nature 519, 51-56), studies the anterior lateral motor cortex (ALM) of mice that report a pole's position by licking left or right after a delay, and reports that contra-preferring and ipsi-preferring neurons are equally common in left ALM, that pyramidal tract (PT) neurons, unlike intratelencephalic (IT) neurons, have a contralateral population bias before the movement, and that manipulating ALM or its PT neurons biases the direction of licking. The recording and imaging claims could be tested, on 19 mice with 99 sessions and 4 mice with 59 fields of view; the photoinhibition, photoactivation, whisker and anatomy claims and the recordings of Extended Data Fig. 7 could not. The claims were written from the version of record and its figures, except Extended Data Fig. 4, and the authors' MATLAB scripts in the CRCNS sets were left to the attempt, which took its trial, epoch and imaging settings from them. Many counts are exact: 912 of 1,245 pyramidal neurons are selective, 427 contra-preferring and 485 ipsi-preferring, and 4,706 cells were imaged, of which 2,741 are task-related against 2,740 in the paper. Among layer 5 cells 67.4% of selective PT neurons are contra-preferring (P = 4e-06) and 47.4% of IT neurons (P = 0.54). In the spike data the PT majority (24 of 38, P = 0.031) is fragile: without the script's limit to trials between a unit's first and last spike the main reading gives P = 0.30. `fig3f-pt-contra-selectivity` is not reproduced, as a near miss: in the 570 ms before the cue PT neurons are contra-selective (P = 0.027) and IT neurons are not (P = 0.055), but all task-selective neurons are too (P = 0.024, paper 0.13), and none of 64 combinations on alm-1 gives the three tests, while windows ending 0.23 to 1.03 s after the cue, which the claims file does not name, do. The two spatial claims of Fig. 4f are not reproduced, with P = 0.035 and 0.043 for the nearest neighbour (paper 0.34) and 0.029 for the distance (paper 0.61); the effects are small, the neighbour result rests on mouse an022, and the distance result also weakens without an023 or an026. `units-classification` is partial because measured spike widths give 158, 1,241 and 9 units where the labels give the paper's 124, 1,245 and 39, and `tagging-counts` and `antidromic-latencies` because the neurons that failed the collision test are not labelled. Reaction time runs from 38 to 141 ms with the threshold (paper 61.1), which the paper does not give. Round 1 found that the collision rule removed the wrong second pulses, that distances were in pixels, that light had not been checked in 9 sessions and that the two DANDI combinations passing the Fig. 3f tests might come from test light; in reply the rule was corrected (IT jitter 0.277 to 0.216 ms, 17 of 23 neurons), distances were put in um from the zoom in the raw image headers, the light was checked in all 99 sessions, and the two combinations were traced to a session whose clock restarts. Round 2 asked that the near miss and the mice behind the distance result be stated plainly and found sentences the outputs did not support, which were corrected; the author then found that the ends of the test windows had been mislabelled. No outcome changed in either round. The author asked a reader no questions. Against `li-2015-02`, which used alm-1 alone, the imaging claims are now tested, all 13 earlier findings are still present, one of them in part, and three outcomes differ because the criteria changed: `tagging-counts` from reproduced to partially reproduced, and `ed1-fast-spiking-properties` and `contra-ipsi-selectivity-forms` from partially reproduced to reproduced. The author's notebook took about 8 minutes, after one full run failed on a syntax error, the first revision's run 680 s, and the last run, at the reconciliation, 880 s with 203 s for the notebook of earlier findings; a hang of `entry.py check` on a list of long integers cost the reconciliation an hour.

The photoinhibition behaviour of Fig. 1, the photoactivation behaviour of Fig. 5 and Extended Data Figs 3 and 6, the recordings of Extended Data Fig. 7, the whisker tracking and the anatomy are in none of the three datasets, which blocks ten claims, and the DOI in the paper's data statement (10.6080/K0RF5RZT) is that of neither alm-1 nor alm-2. DANDI:000010 holds the same recordings as the two CRCNS sets but differs from them. It does not mark the trials with test light (4,756 in alm-1, 9 marked in 000010), so 1,443 correct trials with test light pass as control trials, and it gives the tagging light as one event of 1.3 s at the delay onset where the power traces show pairs of 1 ms pulses 11 ms apart through the trial. Two sessions, sub-214429_ses-20130806 and sub-219031_ses-20131024, restart their clock half way, so spikes in the overlap cannot be assigned to trials with certainty from 000010; taking the latest trial started puts 7,637 of 32,224 and 1,824 of 18,711 spikes in the wrong trial and changes one test of Fig. 3f, while alm-1 gives a trial number for every spike. 000010 also lists each of the 72 PT and IT neurons twice (1,441 rows for 1,369 units), leaves out the 39 units of intermediate width, lacks 514,277 of 7,398,033 spikes of alm-1, none in an analysed trial, has the image masks of all 5,215 ROIs with rows and columns swapped, and has no imaging depth, so the layer 5 selection of Fig. 4g and h cannot be made from it. Neurons that failed the collision test (22 and 106 in the paper) or could not be tested are not labelled in alm-1 or 000010. The lick trace has no scale, sign or detection rule in either, and in 10 of 99 sessions it moves mostly downward after the cue (major). In alm-1 the NWB files of six mice (23 sessions) have no light trace, though their MATLAB files do; stimulation codes 3, 4 and 5 are not described; the test light, present in 3,756 of 4,261 trials of type NaN, has no description of its configurations (minor); ANM210862_20130627 has 43 trials coded as without light that have light and 44 coded otherwise that have none, and in two other sessions 76 and 108 trials labelled as axonal stimulation have no light; and 1,003 spikes in three sessions carry a trial number beyond the trial table. Of the 39 units labelled intermediate, 34 have a measured width under 0.35 ms, and the labelled fast-spiking units end at 0.282 ms. Ten units have spike times out of order in alm-1 and 000010, and 3,707 of 28,465 performing trials have a sample or delay epoch more than 50 ms from 1.3 s, 3,617 of them lick early trials (both minor). In the imaging data lick early trials are not marked, the field width is not given and the raw image headers show three zooms where the paper gives two sizes, 23 ROIs labelled pn and 9 labelled in are not explained, and mouse an019 is listed as strain Ai9 where the paper has four C57Bl/6Crl mice. In the paper, the Results give 389 neurons with peri-movement activity only and 304 with both, where Fig. 2d and the data have them the other way round, and call the selective labelled neurons approximately a quarter where the counts are a third. Five questions are put to the paper's authors: which neurons, trials, window, denominator and onset rule Fig. 3f and j use, and whether the window extended into the response epoch; how movement onset was detected for the reaction time, in which mice, and whether each mouse gives a mean or a median; which cells, shuffle and field widths the spatial tests of Fig. 4f use; which pulses and spikes count for antidromic latency and jitter; and whether fast-spiking neurons are less selective relative to their firing rate, as in spikes/s they are more selective.

The author's points on the protocol: `entry.py lock` writes a `python` field into `entry.yaml` that the entry schema rejects, and it was removed; CRCNS has no versions but the check wants the version named in the code, so `unversioned` was used and the MD5 sums printed; `measured` cannot say that a value is untested, and it was left out for the two tagging claims; the protocol does not say how to judge a claim that reproduces on one copy of the data and not on another, and alm-1 was followed for `fig3f-pt-contra-selectivity`; that claim's criterion has no outcome for two of three tests holding, and not reproduced was recorded with the parts that hold; the line between adopting an assumption and blocking is unclear when defensible thresholds give different outcomes, and the reaction time was blocked; and the rule for claims of absence and the rule for open readings pull apart when the cell set itself is open, where the set closest to the paper's counts was adopted as an assumption.
E
{ echo "# li-2015, Li et al. 2015, third attempt"; echo; fold -s -w 79 $TMPDIR/n.txt | sed 's/ *$//'; } > docs/pilot-notes/li-2015-03.md
cat > summaries/li-2015-03.md <<'E'
The paper's recording and imaging findings mostly held up in this data, but its causal findings could not be tested, because the photoinhibition and photoactivation experiments are in none of the datasets. In spike recordings from left ALM, contra-preferring and ipsi-preferring neurons were equally common. Pyramidal tract neurons mostly preferred the contralateral side and intratelencephalic neurons did not, clearly in imaging but less firmly in spikes. Contralateral selectivity before movement appeared in pyramidal tract neurons, but also across all selective neurons (P = 0.024, against 0.13 in the paper), and the paper does not give its test window. The two preference types were slightly clustered, not fully intermingled, a small effect that depends largely on one mouse.
E
wc -w docs/pilot-notes/li-2015-03.md summaries/li-2015-03.md; grep -nP '—|–|\brather\b|\*\*' docs/pilot-notes/li-2015-03.md summaries/li-2015-03.md; git status --short; cat docs/pilot-notes/li-2015-03.md
```

```
1583 docs/pilot-notes/li-2015-03.md
  117 summaries/li-2015-03.md
 1700 total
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
?? docs/pilot-notes/li-2015-03.md
?? scripts
?? summaries/li-2015-03.md
# li-2015, Li et al. 2015, third attempt

Twenty-one claims reproduced on the datasets, three partially and three not
reproduced; eleven are blocked, ten for missing data and `reaction-time` for
[... 123 more lines not kept]
```

**Agent**

I wrote both files and changed nothing else. The notes subsection, `docs/pilot-notes/li-2015-03.md`:

# li-2015, Li et al. 2015, third attempt

Twenty-one claims reproduced on the datasets, three partially and three not reproduced; eleven are blocked, ten for missing data and `reaction-time` for underspecified methods. Six outcomes rest on an assumption. Both verification rounds agreed with all 38 outcomes and nothing was proposed after the second, so there was no third round. It pins version 0.220126.1905 of DANDI:000010, with CRCNS alm-1 and alm-2 recorded as `unversioned`. The paper, Li, Chen, Guo, Gerfen and Svoboda, "A motor cortex circuit for motor planning and movement" (Nature 519, 51-56), studies the anterior lateral motor cortex (ALM) of mice that report a pole's position by licking left or right after a delay, and reports that contra-preferring and ipsi-preferring neurons are equally common in left ALM, that pyramidal tract (PT) neurons, unlike intratelencephalic (IT) neurons, have a contralateral population bias before the movement, and that manipulating ALM or its PT neurons biases the direction of licking. The recording and imaging claims could be tested, on 19 mice with 99 sessions and 4 mice with 59 fields of view; the photoinhibition, photoactivation, whisker and anatomy claims and the recordings of Extended Data Fig. 7 could not. The claims were written from the version of record and its figures, except Extended Data Fig. 4, and the authors' MATLAB scripts in the CRCNS sets were left to the attempt, which took its trial, epoch and imaging settings from them. Many counts are exact: 912 of 1,245 pyramidal neurons are selective, 427 contra-preferring and 485 ipsi-preferring, and 4,706 cells were imaged, of which 2,741 are task-related against 2,740 in the paper. Among layer 5 cells 67.4% of selective PT neurons are contra-preferring (P = 4e-06) and 47.4% of IT neurons (P = 0.54). In the spike data the PT majority (24 of 38, P = 0.031) is fragile: without the script's limit to trials between a unit's first and last spike the main reading gives P = 0.30. `fig3f-pt-contra-selectivity` is not reproduced, as a near miss: in the 570 ms before the cue PT neurons are contra-selective (P = 0.027) and IT neurons are not (P = 0.055), but all task-selective neurons are too (P = 0.024, paper 0.13), and none of 64 combinations on alm-1 gives the three tests, while windows ending 0.23 to 1.03 s after the cue, which the claims file does not name, do. The two spatial claims of Fig. 4f are not reproduced, with P = 0.035 and 0.043 for the nearest neighbour (paper 0.34) and 0.029 for the distance (paper 0.61); the effects are small, the neighbour result rests on mouse an022, and the distance result also weakens without an023 or an026. `units-classification` is partial because measured spike widths give 158, 1,241 and 9 units where the labels give the paper's 124, 1,245 and 39, and `tagging-counts` and `antidromic-latencies` because the neurons that failed the collision test are not labelled. Reaction time runs from 38 to 141 ms with the threshold (paper 61.1), which the paper does not give. Round 1 found that the collision rule removed the wrong second pulses, that distances were in pixels, that light had not been checked in 9 sessions and that the two DANDI combinations passing the Fig. 3f tests might come from test light; in reply the rule was corrected (IT jitter 0.277 to 0.216 ms, 17 of 23 neurons), distances were put in um from the zoom in the raw image headers, the light was checked in all 99 sessions, and the two combinations were traced to a session whose clock restarts. Round 2 asked that the near miss and the mice behind the distance result be stated plainly and found sentences the outputs did not support, which were corrected; the author then found that the ends of the test windows had been mislabelled. No outcome changed in either round. The author asked a reader no questions. Against `li-2015-02`, which used alm-1 alone, the imaging claims are now tested, all 13 earlier findings are still present, one of them in part, and three outcomes differ because the criteria changed: `tagging-counts` from reproduced to partially reproduced, and `ed1-fast-spiking-properties` and `contra-ipsi-selectivity-forms` from partially reproduced to reproduced. The author's notebook took about 8 minutes, after one full run failed on a syntax error, the first revision's run 680 s, and the last run, at the reconciliation, 880 s with 203 s for the notebook of earlier findings; a hang of `entry.py check` on a list of long integers cost the reconciliation an hour.

The photoinhibition behaviour of Fig. 1, the photoactivation behaviour of Fig. 5 and Extended Data Figs 3 and 6, the recordings of Extended Data Fig. 7, the whisker tracking and the anatomy are in none of the three datasets, which blocks ten claims, and the DOI in the paper's data statement (10.6080/K0RF5RZT) is that of neither alm-1 nor alm-2. DANDI:000010 holds the same recordings as the two CRCNS sets but differs from them. It does not mark the trials with test light (4,756 in alm-1, 9 marked in 000010), so 1,443 correct trials with test light pass as control trials, and it gives the tagging light as one event of 1.3 s at the delay onset where the power traces show pairs of 1 ms pulses 11 ms apart through the trial. Two sessions, sub-214429_ses-20130806 and sub-219031_ses-20131024, restart their clock half way, so spikes in the overlap cannot be assigned to trials with certainty from 000010; taking the latest trial started puts 7,637 of 32,224 and 1,824 of 18,711 spikes in the wrong trial and changes one test of Fig. 3f, while alm-1 gives a trial number for every spike. 000010 also lists each of the 72 PT and IT neurons twice (1,441 rows for 1,369 units), leaves out the 39 units of intermediate width, lacks 514,277 of 7,398,033 spikes of alm-1, none in an analysed trial, has the image masks of all 5,215 ROIs with rows and columns swapped, and has no imaging depth, so the layer 5 selection of Fig. 4g and h cannot be made from it. Neurons that failed the collision test (22 and 106 in the paper) or could not be tested are not labelled in alm-1 or 000010. The lick trace has no scale, sign or detection rule in either, and in 10 of 99 sessions it moves mostly downward after the cue (major). In alm-1 the NWB files of six mice (23 sessions) have no light trace, though their MATLAB files do; stimulation codes 3, 4 and 5 are not described; the test light, present in 3,756 of 4,261 trials of type NaN, has no description of its configurations (minor); ANM210862_20130627 has 43 trials coded as without light that have light and 44 coded otherwise that have none, and in two other sessions 76 and 108 trials labelled as axonal stimulation have no light; and 1,003 spikes in three sessions carry a trial number beyond the trial table. Of the 39 units labelled intermediate, 34 have a measured width under 0.35 ms, and the labelled fast-spiking units end at 0.282 ms. Ten units have spike times out of order in alm-1 and 000010, and 3,707 of 28,465 performing trials have a sample or delay epoch more than 50 ms from 1.3 s, 3,617 of them lick early trials (both minor). In the imaging data lick early trials are not marked, the field width is not given and the raw image headers show three zooms where the paper gives two sizes, 23 ROIs labelled pn and 9 labelled in are not explained, and mouse an019 is listed as strain Ai9 where the paper has four C57Bl/6Crl mice. In the paper, the Results give 389 neurons with peri-movement activity only and 304 with both, where Fig. 2d and the data have them the other way round, and call the selective labelled neurons approximately a quarter where the counts are a third. Five questions are put to the paper's authors: which neurons, trials, window, denominator and onset rule Fig. 3f and j use, and whether the window extended into the response epoch; how movement onset was detected for the reaction time, in which mice, and whether each mouse gives a mean or a median; which cells, shuffle and field widths the spatial tests of Fig. 4f use; which pulses and spikes count for antidromic latency and jitter; and whether fast-spiking neurons are less selective relative to their firing rate, as in spikes/s they are more selective.

The author's points on the protocol: `entry.py lock` writes a `python` field into `entry.yaml` that the entry schema rejects, and it was removed; CRCNS has no versions but the check wants the version named in the code, so `unversioned` was used and the MD5 sums printed; `measured` cannot say that a value is untested, and it was left out for the two tagging claims; the protocol does not say how to judge a claim that reproduces on one copy of the data and not on another, and alm-1 was followed for `fig3f-pt-contra-selectivity`; that claim's criterion has no outcome for two of three tests holding, and not reproduced was recorded with the parts that hold; the line between adopting an assumption and blocking is unclear when defensible thresholds give different outcomes, and the reaction time was blocked; and the rule for claims of absence and the rule for open readings pull apart when the cell set itself is open, where the set closest to the paper's counts was adopted as an assumption.

The summary, `summaries/li-2015-03.md`:

The paper's recording and imaging findings mostly held up in this data, but its causal findings could not be tested, because the photoinhibition and photoactivation experiments are in none of the datasets. In spike recordings from left ALM, contra-preferring and ipsi-preferring neurons were equally common. Pyramidal tract neurons mostly preferred the contralateral side and intratelencephalic neurons did not, clearly in imaging but less firmly in spikes. Contralateral selectivity before movement appeared in pyramidal tract neurons, but also across all selective neurons (P = 0.024, against 0.13 in the paper), and the paper does not give its test window. The two preference types were slightly clustered, not fully intermingled, a small effect that depends largely on one mouse.

## End of run

11 turns, 1 minutes, $1.24 at API prices, result: success.
