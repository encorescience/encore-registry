# zempolich-2026 · recorder · run 51800962558

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "== $f"; cat $f; done; ls summaries | tail -5; ls -la transcripts/zempolich-2026 claims/zempolich-2026.yaml attempts/zempolich-2026-01.yaml; python tools/readme_row.py zempolich-2026; python -c "
import json
d=json.load(open('targets/dandisets.json'))
d=d if isinstance(d,list) else d.get('dandisets',d)
print([x for x in (d if isinstance(d,list) else [dict(v,_k=k) for k,v in d.items() if isinstance(v,dict)]) if '001259' in json.dumps(x)])" | head -c 6000
```

```
<persisted-output>
Output too large (37.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d7798c21-7c71-4548-af5c-b2d9998ce201/tool-results/bc2pyhj2r.txt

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

**Agent calls Read**

```json
{
 "file_path": "claims/zempolich-2026.yaml"
}
```

```
1	# Claims for Zempolich, Zhou, Holey, Williams & Schneider (2026), "A shared cortical manifold links
2	# sensory error to motor planning", bioRxiv preprint, doi:10.64898/2026.08.02.742317, on dandiset
3	# 001259.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-25,
5	# protocol as stated in docs/protocol.md (Reader, steps 1 to 4).
6	#
7	# Text read. The preprint version posted August 4, 2026, from the PDF supplied under paper/ (42
8	# pages) and its extracted text: main text, Methods, main figure legends, and Extended Data Figures 1
9	# to 16 with their legends. The paper cites no other supplement. Most figure pages were opened as
10	# images to see which bars each star joins; no expected value below is read off a figure.
11	#
12	# Code read. None. The paper has no code or data availability statement and links no repository, so
13	# every method below is from the Methods, the Results or a legend. Of the dandiset only the title and
14	# description were read (the description is the paper's abstract). Its archive page names a data
15	# conversion repository and an example notebook; the paper does not, and they were not opened.
16	#
17	# Data the paper used, as it reports them. Head-fixed wild-type (C57BL/6) or VGAT-ChR2-EYFP mice, 12
18	# females and 9 males, 3 to 4 months old, push a lever from a home position into a narrow target
19	# zone. A 16 kHz entry tone (50 ms) sounds when the lever enters the zone and an 8 kHz exit tone (50
20	# ms, delayed by 50 ms from the zone exit point) when it leaves at the far side. Correct presses peak
[... 1264 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/zempolich-2026-01.yaml"
}
```

**Agent calls Bash**

```bash
for f in transcripts/zempolich-2026/author-report.md; do echo "== $f"; cat $f; done
```

```
1	schema_version: 3
2	id: zempolich-2026-01
3	datasets:
4	  - archive: dandi
5	    id: "001259"
6	    version: 0.261013.2200
7	    doi: 10.48324/dandi.001259/0.261013.2200
8	    relation: primary
9	paper: doi:10.64898/2026.08.02.742317
10	date: 2026-12-25
11	entry: zempolich-2026
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 1740 more lines not kept]
```

```
== transcripts/zempolich-2026/author-report.md
The attempt on `zempolich-2026` is finished: author steps 1 to 5 are done, `python tools/entry.py all` passes, and the handover package is built. Of 59 claims, 23 are reproduced, 15 partially, 8 not reproduced and 13 blocked. Nothing is committed or pushed, and I did not verify my own work.

**Main finding:** in all 34 recordings the spike times are on a different clock from the trials and tones. The offset is 750 to 1157 s, different in each file, and nothing in the files says so. All neural results use a corrected clock.

## 1. Outcomes

"A" marks an outcome that rests on a stated assumption.

| Claim | Outcome | Main result (paper's value in brackets) |
|---|---|---|
| ed1c above chance | reproduced | all three zones, p ≤ 5e-7 |
| fig1g peak follows zone | reproduced | +0.67 and -0.74 mm |
| fig1h improves within block | partial, A | 0.399 to 0.441; rank-sum over mice p = 0.27 |
| fig1i example mouse | reproduced | 7 of 20 mice show it |
| fig1j correction after errors | reproduced | +1.80 and -1.52 mm |
| ed2b slower entry on correct | reproduced | 45 against 83 mm/s |
| ed2d entry speed falls | partial, A | p = 0.26 over mice |
| fig2b auditory cortex silencing | reproduced, A | p = 0.0014 and 0.045; the second is fragile |
| ed4d laser control | reproduced, A | p = 0.82 and 0.62 |
[... 90 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d7798c21-7c71-4548-af5c-b2d9998ce201/tool-results/bc2pyhj2r.txt"
}
```

```
1	== docs/pilot-notes/adams-2017-01.md
2	# adams-2017, Adams et al. 2017
3	
4	Three claims reproduced on the dataset and seven not reproduced; the four
5	claims that also use the neuroQWERTY MIT-CSXPD dataset (PhysioNet nqmitcsxpd,
6	`with_inputs`) are counted apart, with one reproduced and three not
7	reproduced, and `group-b-subset`, on that dataset alone (`data: elsewhere`),
8	is blocked as `metadata_insufficient`. Three outcomes rest on an assumption:
9	`table3-analysis-subset`, that a PD participant with an empty Impact field
10	counts as Mild, and `individual-features-unreliable` and
11	`under-400-words-sufficient`, on the readings and cleaning used where the
12	criterion fixes only the evaluation scheme. The first verification round
13	agreed with 14 of the 15 outcomes and gave `group-b-subset` as blocked where
14	the record had not reproduced; the author took it. The second round agreed
15	with all 15, and nothing was proposed after it, so there was no third round.
16	It pins version 1.0.0, the only version. The paper, Adams, "High-accuracy
17	detection of early Parkinson's Disease using multiple characteristics of
18	finger movement while typing" (PLoS ONE 12(11):e0188226), computes 27 hold
19	time and latency features from keystrokes that 217 people with and without
20	PD logged at home with the Tappy app, passes them through LDA and an
[... 518 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/zempolich-2026; ls -la; for f in *-report.md; do [ $f = author-report.md ] || { echo "== $f"; head -c 14000 $f; }; done
```

```
<persisted-output>
Output too large (33.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d7798c21-7c71-4548-af5c-b2d9998ce201/tool-results/bsrrur0xj.txt

Preview (first 2KB):
total 984
drwxr-xr-x   2 runner runner   4096 Dec 25 14:39 .
drwxr-xr-x 517 runner runner  20480 Dec 25 14:39 ..
-rw-r--r--   1 runner runner   8237 Dec 25 14:39 author-report.md
-rw-r--r--   1 runner runner   3206 Dec 25 14:39 author-revise-1-report.md
-rw-r--r--   1 runner runner 195674 Dec 25 14:39 author-revise-1.md
-rw-r--r--   1 runner runner   2765 Dec 25 14:39 author-revise-2-report.md
-rw-r--r--   1 runner runner 103630 Dec 25 14:39 author-revise-2.md
-rw-r--r--   1 runner runner 383576 Dec 25 14:39 author.md
-rw-r--r--   1 runner runner   2275 Dec 25 14:39 claims-check-report.md
-rw-r--r--   1 runner runner  17108 Dec 25 14:39 claims-check.md
-rw-r--r--   1 runner runner   3166 Dec 25 14:39 claims-report.md
-rw-r--r--   1 runner runner  96590 Dec 25 14:39 claims.md
-rw-r--r--   1 runner runner  13877 Dec 25 14:39 verifier-1-report.md
-rw-r--r--   1 runner runner  59907 Dec 25 14:39 verifier-1.md
-rw-r--r--   1 runner runner   8180 Dec 25 14:39 verifier-2-report.md
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '1760,2100p' attempts/zempolich-2026-01.yaml; for f in $(ls -t summaries/*.md | head -3); do echo "== $f"; cat $f; done; head -30 docs/pilot-notes/knierim-2000-02.md
```

```
Exit code 1
sed: can't read attempts/zempolich-2026-01.yaml: No such file or directory
ls: cannot access 'summaries/*.md': No such file or directory
head: cannot open 'docs/pilot-notes/knierim-2000-02.md' for reading: No such file or directory
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d7798c21-7c71-4548-af5c-b2d9998ce201/tool-results/bsrrur0xj.txt"
}
```

```
1	total 984
2	drwxr-xr-x   2 runner runner   4096 Dec 25 14:39 .
3	drwxr-xr-x 517 runner runner  20480 Dec 25 14:39 ..
4	-rw-r--r--   1 runner runner   8237 Dec 25 14:39 author-report.md
5	-rw-r--r--   1 runner runner   3206 Dec 25 14:39 author-revise-1-report.md
6	-rw-r--r--   1 runner runner 195674 Dec 25 14:39 author-revise-1.md
7	-rw-r--r--   1 runner runner   2765 Dec 25 14:39 author-revise-2-report.md
8	-rw-r--r--   1 runner runner 103630 Dec 25 14:39 author-revise-2.md
9	-rw-r--r--   1 runner runner 383576 Dec 25 14:39 author.md
10	-rw-r--r--   1 runner runner   2275 Dec 25 14:39 claims-check-report.md
11	-rw-r--r--   1 runner runner  17108 Dec 25 14:39 claims-check.md
12	-rw-r--r--   1 runner runner   3166 Dec 25 14:39 claims-report.md
13	-rw-r--r--   1 runner runner  96590 Dec 25 14:39 claims.md
14	-rw-r--r--   1 runner runner  13877 Dec 25 14:39 verifier-1-report.md
15	-rw-r--r--   1 runner runner  59907 Dec 25 14:39 verifier-1.md
16	-rw-r--r--   1 runner runner   8180 Dec 25 14:39 verifier-2-report.md
17	-rw-r--r--   1 runner runner  59944 Dec 25 14:39 verifier-2.md
18	== author-revise-1-report.md
19	I've finished the round-1 revision. The full re-run with `python tools/entry.py all entries/zempolich-2026` passed: behavior took 24 s, neurons 31 min and population 21 min. Every conclusion and record note was checked against the new numbers, and `entry.py check` reports 0 errors. Nothing was committed or pushed.
20	
[... 332 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n '1760,2100p' attempts/zempolich-2026-01.yaml; for f in summaries/zhong-2026-01.md summaries/zhu-2022-01.md summaries/zynudheen-2026-01.md; do echo "== $f"; cat $f; done; head -30 docs/pilot-notes/knierim-2000-02.md; grep -n -A25 -B8 '001259' targets/dandisets.json | head -c 5000; git status --short
```

```
== summaries/zhong-2026-01.md
None of this paper's main findings could be tested in this dataset. Its experimental prediction, that after a movie cut other medial temporal lobe neurons dip just after boundary neurons fire and then ramp up, unlike at clip onset, was blocked because the dataset does not label boundary or onset neurons. Re-selecting them by the source study's Methods found 8 to 10 such cells where that study counts 76. The model's capacity results and its new magic number come from simulations without public code and a derivation, and its recall tests from published tables outside the dataset. The minor subject-exclusion claim partly held: the same subjects drop out, but the dataset holds one more than the paper states.
== summaries/zhu-2022-01.md
None of the paper's main findings could be tested in this data. The deposit holds only z-scored high-gamma activity. It has no event times, condition labels, electrode locations or other frequency bands, so the IFG electrode selection, the violation electrode types, their spatial layout and their latencies were all blocked. The subject and electrode counts match, but sex, age and task groups cannot be checked. Only a stimulus control reproduced, with keyword frequencies matched between conditions (t = 0.113 against the paper's 0.11). That check uses no dataset data and rests on an assumed corpus reading.
== summaries/zynudheen-2026-01.md
Most of the paper's findings on how honeybee mushroom body output neurons combine light and odour hold up in this data, but the sizes of the response classes do not. The recordings give 31 bimodal neurons of 140 against the paper's 15 to 18, most likely because the paper gives neither its kernel width nor its exact response test. Enhancement and suppression of compound responses, up and down modulation of unimodal neurons, and faster light than odour responses held, though light setting the compound latency in bimodal neurons held under few readings. More tonic activity with 
[... 75 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '7219,7275p' targets/dandisets.json; cut -c1-20 /dev/null; sed -n 1,60p tools/readme_row.py; ls -d docs/pilot-notes | wc -l; python - <<'E'
import yaml,collections
c={x['id']:x for x in yaml.safe_load(open('claims/zempolich-2026.yaml'))['claims']}
a=yaml.safe_load(open('attempts/zempolich-2026-01.yaml'))
k=collections.Counter((c[o['claim']].get('data'),o['outcome']) for o in a['outcomes']);print(k)
print(sum(bool(o.get('assumed')) for o in a['outcomes']))
for o in a['outcomes']:print(o['outcome'],o['claim'],o.get('assumed'))
E
```

```
{
   "dandiset": "001259",
   "name": "A shared cortical manifold links sensory error to motor planning",
   "published_version": "0.261013.2200",
   "asset_count": 188,
   "size_gb": 539.29,
   "data_standards": [
    "Neurodata Without Borders (NWB)"
   ],
   "species": [
    "Mus musculus - House mouse"
   ],
   "approaches": [
    "optogenetic approach",
    "behavioral approach",
    "electrophysiological approach"
   ],
   "papers": [
    {
     "doi": "10.64898/2026.08.02.742317",
[... 159 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w.py <<'E'
import textwrap
P=["""Twenty-six claims reproduced on the dataset, ten partially, ten not reproduced and eight blocked, all eight for missing data; the five claims that also use recordings of a non-skilled lever task (`with_inputs`) are counted apart, and all five are blocked for missing data. 21 outcomes rest on an assumption, among them that a zone or microzone condition holds every press that lands in the range, that the permutation test shuffles trial labels within each neuron, and that a press apex needs a fall of 0.59 mm. The first verification round agreed with 52 of the 59 outcomes; the author took the verifier's outcome for six of the other seven and moved the seventh, `fig3e-m2-sustained-error-activity`, from partially reproduced to reproduced where the verifier had given not reproduced, after running the equal-window test the verifier asked for. The second round agreed with all 59, and nothing was proposed after it, so there was no third round. It pins version 0.261013.2200, the only published version. The paper, Zempolich, Zhou, Holey, Williams and Schneider, "A shared cortical manifold links sensory error to motor planning" (bioRxiv, doi:10.64898/2026.08.02.742317), trains head-fixed mice to push a lever into a target zone marked by an entry and an exit tone, and reports that auditory cortex (A1) signals overshoots and undershoots and predicts their correction, that secondary motor cortex (M2) holds a graded plan of the coming press that error feedback shifts, and that the two areas share a low-dimensional geometry that depends on auditory cortex activity and on skill. The claims were written from the preprint and its Extended Data; the paper links no code and has no data or code availability statement. Most behavior and laser claims reproduce, among them the shift of presses with the zone, the corrections after errors (+1.80 mm after undershoots and -1.52 mm after overshoots) and the fall in performance under M2 silencing; `fig2b-ac-silencing` is partial, as the fall against the block after is not significant (p = 0.063), and `fig1h-improves-within-block` and `ed2d-entry-speed-falls-in-block` hold with mouse by trial position as samples and fail with mice. In A1, 6.84% of the exit-tone neurons fire more on overshoots that are then corrected, against 0.80% for uncorrected ones, but decoding the correction from single neurons (0.589 against 0.428) rests on the paper's circular choice of neurons and is not significant when they are chosen on held-out trials (p = 0.21). The A1 response counts are higher than the paper's (37.0% against 28.2% for the exit tone, 499 neurons against 414 for the entry tone), the response to the omitted tone is highest at 365 ms and not within 75 ms of the apex, the omission neurons are also active at the start of correct presses, and the overshoot and undershoot populations share 147 neurons against the paper's 34, about what independent responses give. The graded planning signal reproduces in M2 (R2 = 0.935 against 0.93) and A1 (0.962 against 0.96), with every press in the range; with correct presses only, M2 gives 0.724. The deflections after feedback are partial: undershoots move by +1.2 [-4.6, +6.8], correct trials fall as much as overshoots by 125 ms, and for presses aimed at zone 2 the gap has closed by the time of the feedback. No single recording shows both deflections, the A1 curves do not part after the feedback, and the execution axes separate by outcome, though partly before the feedback. The Procrustes distance of A1 and M2 is 0.334 against 0.18, far below the 0.976 of time-shuffled M2, and the held-out R2 of the shared space is 0.719 against 0.96. Blocked are the training sessions, the tone-omission blocks, M2 activity during auditory cortex silencing and the non-skilled task. Round 1 found that the author had dropped the (+) or (-) suffix of the genotype field, so that a finding rated critical, that labels were wrong, was false and the groups were off, and that rank-sum tests on windows of unequal length were biased; in reply the groups became the paper's 12 and 9 and 4 and 4, which changed two outcomes, and equal windows gave 173 and 171 neurons for `fig3e-m2-sustained-error-activity` against 158, a match that depends on the seed and on the size and place of the window and that round 2 called the weakest reproduced outcome in the record. Round 2 also found that the text credited the closing of the gap in `fig3p-m2-error-deflections-toward` to the feedback, which was corrected, and in the same revision the author found and corrected an error of their own in the finding on the passive tone times. In the author's session one population run hung for 50 minutes, most likely from too many linear-algebra threads, another was killed for memory, and a 1.8 GB local cache written against the no-download instruction was deleted; the three notebooks ran in 0.6, 20 and 23 min at first and in 60 s, 42 min and 28 min at the end.""",
"""The dataset was converted by CatalystNeuro (catalystneuro/schneider-lab-to-nwb). In all 34 recordings the spike times and the raw voltage are on another clock than the trials, tones, licks and lever: the events lie 750 to 1157 s later, by a different constant in each file, and nothing in the files says so (critical). The attempt measured each offset from the tones and corrected it for every neural claim; the electrical artifact of the tones confirms it within 0.5 ms in 21 recordings, while in five of the nine M2 recordings it rests on the passive tones played after the task, which leaves room for a steady drift of at most 17 ms at the first trial. In m54_ses-231030 the spike times also run 1.5 times too long, with the last spike at 4050.9 s in a raw recording of 2700.6 s (critical). Data the paper analyses are not in the dataset (all major): the M2 recordings during auditory cortex silencing (533 neurons), as no recording has laser trials; the tone-omission blocks and the training sessions; and the recordings of the non-skilled task (1326 M2 and 409 A1 neurons), for which no public deposit was found. Lever positions and zone limits are in encoder counts without a scale, and the scale differs between files, with zones 6 counts wide in 2023 and 30 in 2024 (major). The rest are minor. Nothing explains the (+) and (-) suffix of the genotype field, and m67, m79, m80 and m81, which are (-), can be taken for VGAT(+) mice by the name of the line. The M2 recordings hold 862 units marked good where the paper has 676, with no mark of which were left out, while the A1 count (1342) agrees with the paper. Three encoder series are complex128, many 2023 series have single NaN samples, the lick signal of two sessions is on throughout, and the eight 2024 auditory cortex laser files list 1000 passive tone times of which 860 are NaN. The descriptions give the tones as "16 Hz" and "10 kHz" (16 and 8 kHz in the paper), the sorter as Kilosort 2.5 (Kilosort4 in the Methods) and the zone as 2 mm wide (1.77 mm in the Results), and describe `opto_time_end` as the start of the laser. In the paper, the Results call the N = 9 of M2 subjects, where Extended Data Figure 11a and the files show nine recordings from eight mice. Five groups of questions are put to the paper's authors: the samples of the rank-sum tests on behavior and licking; how apices and turn-arounds were detected; what the permutation test shuffles, what counts as corrected and how the 235 omission neurons were selected; which windows gave the 145 and 158 M2 neurons; and, for the population analyses, which presses form a zone, how the variance explained is taken, and how equal dynamics and onsets were judged.""",
"""The author's points on the protocol: some criteria have no partial outcome, and the general definition was used at first; it asks for a clock check but does not say what to do when the check fails; it has no rule for labels that seem to contradict the paper, a case that round 1 traced to the author's misreading of the genotype field; tests on bootstrap runs or splits find any small difference, so a claim of no difference cannot hold with them; a comparison of bare percentages can pass by one neuron, and the paper's rank-sum test was used; "moves in its direction" has no threshold, and the 95% interval was required to exclude zero; it does not cover readings added after the others were seen; any text edit forces a full re-run, 44 minutes here; and one `methods_unavailable` finding per open question would be unwieldy, so they were grouped by topic."""]
open('docs/pilot-notes/zempolich-2026-01.md','w').write("# zempolich-2026, Zempolich et al. 2026\n\n"+"\n\n".join(textwrap.fill(p,79,break_long_words=False,break_on_hyphens=False) for p in P)+"\n")
S="""Mice correcting their lever presses after errors, and graded planning activity before a press in both auditory (A1) and motor cortex (M2), held up in this data. More A1 neurons fired strongly to errors that were then corrected, but overshoot and undershoot neurons were not clearly separate populations, with their selection not fully described. Error feedback shifting M2 planning held only in part, as some of the change preceded the feedback. A1 and M2 activity aligned, but less closely than reported (distance 0.334 against 0.18), with key analysis choices left open in the paper. Whether silencing auditory cortex distorts M2 activity, and whether unskilled mice lack the shared structure, could not be tested because those recordings are missing."""
print(len(S.split()))
open('summaries/zempolich-2026-01.md','w').write(S+"\n")
E
python $TMPDIR/w.py; grep -nE '—|–|\brather\b|\*\*' docs/pilot-notes/zempolich-2026-01.md summaries/zempolich-2026-01.md; wc docs/pilot-notes/zempolich-2026-01.md; git status --short docs summaries; tail -c 200 summaries/zhu-2022-01.md | wc -l; cat docs/pilot-notes/zempolich-2026-01.md
```

```
118
 116 1457 8533 docs/pilot-notes/zempolich-2026-01.md
?? docs/pilot-notes/zempolich-2026-01.md
?? summaries/zempolich-2026-01.md
1
# zempolich-2026, Zempolich et al. 2026

Twenty-six claims reproduced on the dataset, ten partially, ten not reproduced
and eight blocked, all eight for missing data; the five claims that also use
recordings of a non-skilled lever task (`with_inputs`) are counted apart, and
all five are blocked for missing data. 21 outcomes rest on an assumption, among
them that a zone or microzone condition holds every press that lands in the
range, that the permutation test shuffles trial labels within each neuron, and
that a press apex needs a fall of 0.59 mm. The first verification round agreed
with 52 of the 59 outcomes; the author took the verifier's outcome for six of
the other seven and moved the seventh, `fig3e-m2-sustained-error-activity`,
from partially reproduced to reproduced where the verifier had given not
reproduced, after running the equal-window test the verifier asked for. The
second round agreed with all 59, and nothing was proposed after it, so there
was no third round. It pins version 0.261013.2200, the only published version.
[... 101 more lines not kept]
```

**Agent**

Both files are drafted. I'm correcting one sentence in the notes that overstated the single-recording result, and tightening the summary.

**Agent calls Bash**

```bash
cd $TMPDIR && python - <<'E'
s=open('w.py').read()
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
r("No single recording shows both deflections,","None of the eight qualifying recordings shows both deflections on the nine-microzone axis,")
r("another was killed for memory","another run was killed for memory")
i=s.index('S="""');j=s.index('"""',i+5)
s=s[:i]+'''S="""Mice correcting their lever presses after errors, and graded planning activity before a press in auditory (A1) and secondary motor cortex (M2), held up in this data. A1 responses to errors were often stronger before a correction, but overshoot and undershoot neurons were not clearly separate populations; the paper does not fully describe their selection. Error feedback shifting M2 planning held only in part, as some of the difference preceded the feedback. A1 and M2 activity aligned less closely than reported (distance 0.334 against 0.18), with key analysis choices left open in the paper. Whether silencing auditory cortex distorts M2 activity, and whether unskilled mice lack the shared structure, could not be tested because those recordings are missing.'''+s[j:]
open('w.py','w').write(s)
E
cd  && python $TMPDIR/w.py; grep -nE '—|–|\brather\b|\*\*' docs/pilot-notes/zempolich-2026-01.md summaries/zempolich-2026-01.md; git status --short docs summaries; cat docs/pilot-notes/zempolich-2026-01.md summaries/zempolich-2026-01.md
```

```
118
?? docs/pilot-notes/zempolich-2026-01.md
?? summaries/zempolich-2026-01.md
# zempolich-2026, Zempolich et al. 2026

Twenty-six claims reproduced on the dataset, ten partially, ten not reproduced
and eight blocked, all eight for missing data; the five claims that also use
recordings of a non-skilled lever task (`with_inputs`) are counted apart, and
all five are blocked for missing data. 21 outcomes rest on an assumption, among
them that a zone or microzone condition holds every press that lands in the
range, that the permutation test shuffles trial labels within each neuron, and
that a press apex needs a fall of 0.59 mm. The first verification round agreed
with 52 of the 59 outcomes; the author took the verifier's outcome for six of
the other seven and moved the seventh, `fig3e-m2-sustained-error-activity`,
from partially reproduced to reproduced where the verifier had given not
reproduced, after running the equal-window test the verifier asked for. The
second round agreed with all 59, and nothing was proposed after it, so there
was no third round. It pins version 0.261013.2200, the only published version.
The paper, Zempolich, Zhou, Holey, Williams and Schneider, "A shared cortical
manifold links sensory error to motor planning" (bioRxiv,
[... 101 more lines not kept]
```

**Agent**

# zempolich-2026, Zempolich et al. 2026

Twenty-six claims reproduced on the dataset, ten partially, ten not reproduced and eight blocked, all eight for missing data; the five claims that also use recordings of a non-skilled lever task (`with_inputs`) are counted apart, and all five are blocked for missing data. 21 outcomes rest on an assumption, among them that a zone or microzone condition holds every press that lands in the range, that the permutation test shuffles trial labels within each neuron, and that a press apex needs a fall of 0.59 mm. The first verification round agreed with 52 of the 59 outcomes; the author took the verifier's outcome for six of the other seven and moved the seventh, `fig3e-m2-sustained-error-activity`, from partially reproduced to reproduced where the verifier had given not reproduced, after running the equal-window test the verifier asked for. The second round agreed with all 59, and nothing was proposed after it, so there was no third round. It pins version 0.261013.2200, the only published version. The paper, Zempolich, Zhou, Holey, Williams and Schneider, "A shared cortical manifold links sensory error to motor planning" (bioRxiv, doi:10.64898/2026.08.02.742317), trains head-fixed mice to push a lever into a target zone marked by an entry and an exit tone, and reports that auditory cortex (A1) signals overshoots and undershoots and predicts their correction, that secondary motor cortex (M2) holds a graded plan of the coming press that error feedback shifts, and that the two areas share a low-dimensional geometry that depends on auditory cortex activity and on skill. The claims were written from the preprint and its Extended Data; the paper links no code and has no data or code availability statement. Most behavior and laser claims reproduce, among them the shift of presses with the zone, the corrections after errors (+1.80 mm after undershoots and -1.52 mm after overshoots) and the fall in performance under M2 silencing; `fig2b-ac-silencing` is partial, as the fall against the block after is not significant (p = 0.063), and `fig1h-improves-within-block` and `ed2d-entry-speed-falls-in-block` hold with mouse by trial position as samples and fail with mice. In A1, 6.84% of the exit-tone neurons fire more on overshoots that are then corrected, against 0.80% for uncorrected ones, but decoding the correction from single neurons (0.589 against 0.428) rests on the paper's circular choice of neurons and is not significant when they are chosen on held-out trials (p = 0.21). The A1 response counts are higher than the paper's (37.0% against 28.2% for the exit tone, 499 neurons against 414 for the entry tone), the response to the omitted tone is highest at 365 ms and not within 75 ms of the apex, the omission neurons are also active at the start of correct presses, and the overshoot and undershoot populations share 147 neurons against the paper's 34, about what independent responses give. The graded planning signal reproduces in M2 (R2 = 0.935 against 0.93) and A1 (0.962 against 0.96), with every press in the range; with correct presses only, M2 gives 0.724. The deflections after feedback are partial: undershoots move by +1.2 [-4.6, +6.8], correct trials fall as much as overshoots by 125 ms, and for presses aimed at zone 2 the gap has closed by the time of the feedback. None of the eight qualifying recordings shows both deflections on the nine-microzone axis, the A1 curves do not part after the feedback, and the execution axes separate by outcome, though partly before the feedback. The Procrustes distance of A1 and M2 is 0.334 against 0.18, far below the 0.976 of time-shuffled M2, and the held-out R2 of the shared space is 0.719 against 0.96. Blocked are the training sessions, the tone-omission blocks, M2 activity during auditory cortex silencing and the non-skilled task. Round 1 found that the author had dropped the (+) or (-) suffix of the genotype field, so that a finding rated critical, that labels were wrong, was false and the groups were off, and that rank-sum tests on windows of unequal length were biased; in reply the groups became the paper's 12 and 9 and 4 and 4, which changed two outcomes, and equal windows gave 173 and 171 neurons for `fig3e-m2-sustained-error-activity` against 158, a match that depends on the seed and on the size and place of the window and that round 2 called the weakest reproduced outcome in the record. Round 2 also found that the text credited the closing of the gap in `fig3p-m2-error-deflections-toward` to the feedback, which was corrected, and in the same revision the author found and corrected an error of their own in the finding on the passive tone times. In the author's session one population run hung for 50 minutes, most likely from too many linear-algebra threads, another run was killed for memory, and a 1.8 GB local cache written against the no-download instruction was deleted; the three notebooks ran in 0.6, 20 and 23 min at first and in 60 s, 42 min and 28 min at the end.

The dataset was converted by CatalystNeuro (catalystneuro/schneider-lab-to-nwb). In all 34 recordings the spike times and the raw voltage are on another clock than the trials, tones, licks and lever: the events lie 750 to 1157 s later, by a different constant in each file, and nothing in the files says so (critical). The attempt measured each offset from the tones and corrected it for every neural claim; the electrical artifact of the tones confirms it within 0.5 ms in 21 recordings, while in five of the nine M2 recordings it rests on the passive tones played after the task, which leaves room for a steady drift of at most 17 ms at the first trial. In m54_ses-231030 the spike times also run 1.5 times too long, with the last spike at 4050.9 s in a raw recording of 2700.6 s (critical). Data the paper analyses are not in the dataset (all major): the M2 recordings during auditory cortex silencing (533 neurons), as no recording has laser trials; the tone-omission blocks and the training sessions; and the recordings of the non-skilled task (1326 M2 and 409 A1 neurons), for which no public deposit was found. Lever positions and zone limits are in encoder counts without a scale, and the scale differs between files, with zones 6 counts wide in 2023 and 30 in 2024 (major). The rest are minor. Nothing explains the (+) and (-) suffix of the genotype field, and m67, m79, m80 and m81, which are (-), can be taken for VGAT(+) mice by the name of the line. The M2 recordings hold 862 units marked good where the paper has 676, with no mark of which were left out, while the A1 count (1342) agrees with the paper. Three encoder series are complex128, many 2023 series have single NaN samples, the lick signal of two sessions is on throughout, and the eight 2024 auditory cortex laser files list 1000 passive tone times of which 860 are NaN. The descriptions give the tones as "16 Hz" and "10 kHz" (16 and 8 kHz in the paper), the sorter as Kilosort 2.5 (Kilosort4 in the Methods) and the zone as 2 mm wide (1.77 mm in the Results), and describe `opto_time_end` as the start of the laser. In the paper, the Results call the N = 9 of M2 subjects, where Extended Data Figure 11a and the files show nine recordings from eight mice. Five groups of questions are put to the paper's authors: the samples of the rank-sum tests on behavior and licking; how apices and turn-arounds were detected; what the permutation test shuffles, what counts as corrected and how the 235 omission neurons were selected; which windows gave the 145 and 158 M2 neurons; and, for the population analyses, which presses form a zone, how the variance explained is taken, and how equal dynamics and onsets were judged.

The author's points on the protocol: some criteria have no partial outcome, and the general definition was used at first; it asks for a clock check but does not say what to do when the check fails; it has no rule for labels that seem to contradict the paper, a case that round 1 traced to the author's misreading of the genotype field; tests on bootstrap runs or splits find any small difference, so a claim of no difference cannot hold with them; a comparison of bare percentages can pass by one neuron, and the paper's rank-sum test was used; "moves in its direction" has no threshold, and the 95% interval was required to exclude zero; it does not cover readings added after the others were seen; any text edit forces a full re-run, 44 minutes here; and one `methods_unavailable` finding per open question would be unwieldy, so they were grouped by topic.

---

Mice correcting their lever presses after errors, and graded planning activity before a press in auditory (A1) and secondary motor cortex (M2), held up in this data. A1 responses to errors were often stronger before a correction, but overshoot and undershoot neurons were not clearly separate populations; the paper does not fully describe their selection. Error feedback shifting M2 planning held only in part, as some of the difference preceded the feedback. A1 and M2 activity aligned less closely than reported (distance 0.334 against 0.18), with key analysis choices left open in the paper. Whether silencing auditory cortex distorts M2 activity, and whether unskilled mice lack the shared structure, could not be tested because those recordings are missing.

## End of run

13 turns, 2 minutes, $1.51 at API prices, result: success.
