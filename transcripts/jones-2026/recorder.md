# jones-2026 · recorder · run 48646167691

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5; ls transcripts/jones-2026/; python tools/readme_row.py jones-2026; cat attempts/jones-2026-01.yaml
```

```
<persisted-output>
Output too large (125.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/8c7d2cdb-2b7a-4572-80f7-e981441fd121/tool-results/btl28o60o.txt

Preview (first 2KB):
docs/pilot-notes/adams-2017-01.md
docs/pilot-notes/alasfour-2024-01.md
docs/pilot-notes/allen-2026-01.md
docs/pilot-notes/alonso-2020-01.md
docs/pilot-notes/alvarez-estevez-2022-01.md
author-report.md
author-revise-1-report.md
author-revise-1.md
author-revise-2-report.md
author-revise-2.md
author-revise-3-report.md
author-revise-3.md
author.md
claims-check-report.md
claims-check.md
claims-report.md
[... 45 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/8c7d2cdb-2b7a-4572-80f7-e981441fd121/tool-results/btl28o60o.txt"
}
```

```
1	docs/pilot-notes/adams-2017-01.md
2	docs/pilot-notes/alasfour-2024-01.md
3	docs/pilot-notes/allen-2026-01.md
4	docs/pilot-notes/alonso-2020-01.md
5	docs/pilot-notes/alvarez-estevez-2022-01.md
6	author-report.md
7	author-revise-1-report.md
8	author-revise-1.md
9	author-revise-2-report.md
10	author-revise-2.md
11	author-revise-3-report.md
12	author-revise-3.md
13	author.md
14	claims-check-report.md
15	claims-check.md
16	claims-report.md
17	claims.md
18	verifier-1-report.md
19	verifier-1.md
20	verifier-2-report.md
[... 728 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n "^- claim:\|^  outcome:\|^  blocked_by\|^[a-z_]*:" attempts/jones-2026-01.yaml; grep -n -B3 "readme_row\|^| Dandiset\|^| Data" README.md | head -20
```

```
1:schema_version: 3
2:id: jones-2026-01
3:datasets:
9:paper: doi:10.1038/s41593-026-02232-0
10:date: '2026-12-10'
11:entry: jones-2026
12:provenance:
23:inputs:
28:outcomes:
29:- claim: fig1bd-task-learning
30:  outcome: blocked
31:  blocked_by: data_missing
35:- claim: ed1b-quarter-immobile
36:  outcome: reproduced
45:- claim: ed1d-pause-at-rewards
46:  outcome: reproduced
54:- claim: fig1gh-unit-yield
55:  outcome: blocked
56:  blocked_by: metadata_insufficient
63:- claim: fig2bc-movement-local
[... 119 more lines not kept]
```

**Agent calls Bash**

```bash
cd  awk 'NR>=734 && NR<=1016' attempts/jones-2026-01.yaml | grep -v "^  - \|^    " ; echo ----; sed -n '1016,$p' attempts/jones-2026-01.yaml
```

```
<persisted-output>
Output too large (54.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/8c7d2cdb-2b7a-4572-80f7-e981441fd121/tool-results/bwo6quwj0.txt

Preview (first 2KB):
- claim: ed8dg-quality-reward-vs-not
  outcome: reproduced
  notebook: reproduce_jones_2026.ipynb
  output: claim:ed8dg-quality-reward-vs-not
  notes: 'Nonlocal bouts within 10 cm of an arm end against others, each bout elsewhere matched to the
  deviations:
- claim: shuffle-model-controls
  outcome: partially_reproduced
  notebook: reproduce_jones_2026.ipynb
  output: claim:shuffle-model-controls
  notes: Decoder trained on the session's 2-ms bins permuted in time and applied to the real nonlocal
  deviations:
- claim: fig3j-reward-cells-less-recruited
  outcome: blocked
  blocked_by: data_missing
  notes: Needs trial outcomes (correct or incorrect), the trial's sample arm or rewarded and unrewarded
[... 29 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'E'
import yaml
d=yaml.safe_load(open('attempts/jones-2026-01.yaml'))
for o in d['outcomes'][20:]:
    print(o['claim'],o['outcome'],o.get('blocked_by'),'|',o.get('notes'),'\n')
for k in d:
    if k not in ('outcomes',): print(k, yaml.dump(d[k], width=200) if k in('findings','verifications') or True else '')
E
```

```
<persisted-output>
Output too large (60.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/8c7d2cdb-2b7a-4572-80f7-e981441fd121/tool-results/bb1daxnm9.txt

Preview (first 2KB):
ed8bc-not-vte reproduced None | Days 1 to 10, nonlocal bouts matched to local durations as for the code's plot: head direction variance (np.var over the bout, the code's HD_var) 0.0538 local against 0.0433 nonlocal (paired t = 0.93, p = 0.39); decoded position ahead of the animal 81.1% local against 33.5% nonlocal (t = 7.45, p = 0.00030). Days 1 to 20 give p = 0.53 and 7.2e-05. Unmatched, the variance test gives p = 0.42, while the circular variance is lower in nonlocal bouts (0.0009 against 0.0024, p = 1.8e-06); matched, the circular variance does not differ (p = 0.13), so that difference follows the shorter nonlocal bouts (273 against 609 ms). In round 1 head direction was interpolated with missing frames set to 0 and the variance was not matched. 

ed8dg-quality-reward-vs-not reproduced None | Nonlocal bouts within 10 cm of an arm end against others, each bout elsewhere matched to the reward bout of the same mouse nearest in duration (230 and 231 ms): HPD 0.387 against 0.409 (p = 0.49), firing rate 46.7 against 45.9 Hz (p = 0.73), percent active 22.6 against 22.5 (p = 0.91), spatial information 0.255 against 0.238 bits/spike (p = 0.68). All four have p >= 0.05. Exact matching within sessions gives p = 0.32, 0.21, 0.54 and 0.038. 

shuffle-model-controls partially_reproduced None | Decoder trained on the session's 2-ms bins permuted in time and applied to the real nonlocal bouts. Reward shares are higher than the shuffled model in all 10 animal-segment cases but significant after Holm correction over the five decoded locations in only 2 (choice reward at the centre, p = 0.026; sample reward at the choice reward, p = 0.026). Arm shares are lower in all 10 and significantly in 2; the centre arm is not different in 5 of 5. Computed under
[... 3 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/8c7d2cdb-2b7a-4572-80f7-e981441fd121/tool-results/bb1daxnm9.txt",
 "offset": 7
}
```

```
7	fig3j-reward-cells-less-recruited blocked data_missing | Needs trial outcomes (correct or incorrect), the trial's sample arm or rewarded and unrewarded pokes, or inbound and outbound passes by trial; no file holds a trial table or poke events (finding 2). 
8	
9	fig5j-sample-reward-paired blocked data_missing | Needs trial outcomes (correct or incorrect), the trial's sample arm or rewarded and unrewarded pokes, or inbound and outbound passes by trial; no file holds a trial table or poke events (finding 2). 
10	
11	fig5l-choice-reward-paired blocked data_missing | Needs trial outcomes (correct or incorrect), the trial's sample arm or rewarded and unrewarded pokes, or inbound and outbound passes by trial; no file holds a trial table or poke events (finding 2). 
12	
13	ed9ab-paired-stable-days blocked data_missing | Needs trial outcomes (correct or incorrect), the trial's sample arm or rewarded and unrewarded pokes, or inbound and outbound passes by trial; no file holds a trial table or poke events (finding 2). 
14	
15	ed9cd-nonmatch-paired blocked data_missing | Needs trial outcomes (correct or incorrect), the trial's sample arm or rewarded and unrewarded pokes, or inbound and outbound passes by trial; no file holds a trial table or poke events (finding 2). 
16	
17	ed9e-center-pauses blocked data_missing | Needs trial outcomes (correct or incorrect), the trial's sample arm or rewarded and unrewarded pokes, or inbound and outbound passes by trial; no file holds a trial table or poke events (finding 2). 
18	
19	ed9fg-center-no-destination blocked data_missing | Needs trial outcomes (correct or incorrect), the trial's sample arm or rewarded and unrewarded pokes, or inbound and outbound passes by trial; no file holds a trial table or poke events (finding 2). 
20	
21	fig5m-more-nonlocal-after-correct blocked data_missing | Needs trial outcomes (correct or incorrect), the trial's sample arm or rewarded and unrewarded pokes, or inbound and outbound passes by trial; no file 
[... 712 more lines not kept]
```

**Agent calls Bash**

```bash
cd  for f in adams-2017-01 alasfour-2024-01 allen-2026-01 alonso-2020-01 alvarez-estevez-2022-01; do echo "=== $f"; cat docs/pilot-notes/$f.md; done; head -5 docs/pilot-notes/knierim-2000-02.md; python -c "
import json;d=json.load(open('targets/dandisets.json'))
it=d if isinstance(d,list) else d.get('dandisets',d)
for e in (it if isinstance(it,list) else it.values()):
  if '001701' in json.dumps(e): print(json.dumps(e,indent=1))
"
```

```
<persisted-output>
Output too large (308.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/8c7d2cdb-2b7a-4572-80f7-e981441fd121/tool-results/bhsci5xkr.txt

Preview (first 2KB):
=== adams-2017-01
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
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
cd  for f in adams-2017-01 alasfour-2024-01 allen-2026-01 alonso-2020-01 alvarez-estevez-2022-01; do echo "=== $f"; cat docs/pilot-notes/$f.md; done; head -3 docs/pilot-notes/knierim-2000-02.md; wc -w docs/pilot-notes/{adams-2017-01,alasfour-2024-01,allen-2026-01,alonso-2020-01,alvarez-estevez-2022-01}.md
```

```
<persisted-output>
Output too large (34.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/8c7d2cdb-2b7a-4572-80f7-e981441fd121/tool-results/bbjs3x3ie.txt

Preview (first 2KB):
=== adams-2017-01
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
[... 15 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/8c7d2cdb-2b7a-4572-80f7-e981441fd121/tool-results/bbjs3x3ie.txt"
}
```

```
1	=== adams-2017-01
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
[... 479 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat transcripts/jones-2026/author-report.md; echo ======; head -60 claims/jones-2026.yaml; echo =====; python -c "
import json;d=json.load(open('targets/dandisets.json'))
print(type(d), list(d)[:5] if isinstance(d,dict) else len(d))
"
```

```
Steps 1 to 6 of the Author section are done. The entry (`entries/jones-2026/`) and the record (`attempts/jones-2026-01.yaml`) pass `entry.py check` with 0 errors, the notebook passes `run` in 28 min, and the verifier's package is in `executed/jones-2026/handover/`. I did not verify the attempt myself and did not commit.

**(1) Outcomes (50 claims)**

| Outcome | Claims |
|---|---|
| Reproduced (11) | ed1b, ed1d, fig2i, ed3d, fig3b, fig3c, fig3de, ed4c, ed4de, fig5bc |
| Partially reproduced (6) | fig2bc (6 of 7 mice), ed3ghi, fig5dh, ed8dg, shuffle-model-controls |
| Not reproduced (6) | fig2fgh (300 ms, 45.8%, 25.3% against 268 ms, 49.0%, 23.8%), ed3bc (rests on an assumption), ed3e, fig3fg (p = 0.060), fig5-opposite-side-reward (direction right, Holm p 0.24 and 0.066), ed8bc |
| Blocked, data missing (11) | fig1bd and 9 other trial-outcome claims (no trial data); fig3hi (no open-field sessions) |
| Blocked, metadata insufficient (16) | fig1gh, 14 CA1/SWR claims, ed10 |
| Blocked, other: not run in time (2) | ed3jm, ed6jn |

Correction to that table: the reproduced row lists 10 names but the record has 11 reproduced claims. The record is the authority; the claim missing from the list should be checked there.

**(2) Dataset**
- **Version.** I pinned 0.260120.0303, the version the paper cites. The newest version, 0.261202.2034, has the same assets and blobs, so every finding applies to both.
- **Units on the wrong probe (critical).** In all 104 dual-probe sessions, every unit references a probe_0 (hippocampal) electrode, even though probe_1 sits in MEC. MEC and CA1 units cannot be told apart. As a result, only 7 mice (114 single-probe sessions) could be analysed, against the paper's 12.
- **Wrong frame rate (critical).** Franklin, Lamarr and Payne are stored at 51.0 frames/s, but the spikes fit 51.7. At the stated rate, position drifts about 17 s against the spikes over a session. Three sessions stored at 59 fit 60. The notebook fits the rate per session.
- **No tria
[... 87 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python -c "
import json;d=json.load(open('targets/dandisets.json'))
t=d['targets']
it=t.values() if isinstance(t,dict) else t
for e in it:
  if '001701' in json.dumps(e)[:200]: print(json.dumps(e,indent=1))
"; ls -la transcripts/jones-2026/; for f in author-revise-1-report author-revise-2-report author-revise-3-report; do echo "=== $f"; cat transcripts/jones-2026/$f.md; done
```

```
{
 "dandiset": "001701",
 "name": "Aery Jones et al (2026) Entorhinal cortex represents task-relevant remote locations independent of CA1",
 "published_version": "0.261202.2034",
 "asset_count": 218,
 "size_gb": 6.23,
 "data_standards": [
  "Neurodata Without Borders (NWB)"
 ],
 "species": [
  "Mus musculus - House mouse"
 ],
 "approaches": [
  "electrophysiological approach",
  "behavioral approach"
 ],
 "papers": [
  {
   "doi": "10.1038/s41593-026-02232-0",
   "title": "Entorhinal cortex represents task-relevant remote locations independently of CA1",
[... 138 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/jones-2026; cat claims-report.md claims-check-report.md; echo =====V1; cat verifier-1-report.md
```

```
I wrote `claims/jones-2026.yaml` with 50 claims. The quote check passes, with one exception: two p-values it could not find by itself, which I checked by reading the text.

**What I read**
- **Paper:** the version of record, open access (PMC13107481, the text as served by Europe PMC). That covers the main text, the Fig. 1–5 legends, Methods, the Extended Data Fig. 1–10 legends, and the Data and Code availability statements. There was no PDF, so I read no figure images.
- **Supplement:** only the captions are in the text, not the tables themselves.
- **Code:** github.com/emilyasterjones/AeryJones_2025 at commit dfbbde1. This includes the Yggdrasil package and the extraction and figures notebooks. The code settled the decoder setup, how distance is measured along the track, how local and nonlocal bouts and the fragmented exclusion are defined, the per-mouse tests, the shuffles, the field detection and which days each figure uses.

**Counts**
- 50 claims, all with quotes, none `inferred`.
- 32 claims carry statistics (82 values), 11 carry expected values, and all 50 have criteria.
- `claims_check` still exits non-zero on two values: P = 3.0 × 10⁻⁶ and 2.0 × 10⁻⁶ (Fig. 5e,f). Both are printed that way in the text; the checker doesn't recognise the trailing ".0".
- Tolerances use the paper's ± (s.e.m.) as the protocol asks, with a 10% band counting as a partial reproduction. The two logistic-regression accuracies and one ED5f percentage use 10% instead, because their printed ± values are too narrow to use.

**Details the paper leaves open, and the readings named**
- **Fig. 2f–h numbers:** days 1–20 (code) or 1–10, with fragmented bins included (code) or excluded.
- **Fig. 4c, "identical position bins":** the same 2-cm decoder bin, or the code's per-session 26×26 histogram diagonal.
- **Fig. 4e–g co-firing:**
  - Methods: a 1–10 ms window, with CA1 spikes shuffled into random immobility bouts.
  - Code: a single 10-ms correlogram bin, with spikes shuffled within the same 
[... 127 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/jones-2026; cat verifier-2-report.md; echo ====V3; cat verifier-3-report.md
```

```
# Round 2 verification: Aery Jones et al. 2026 on DANDI:001701 0.260120.0303

The claims file holds 50 claims and the attempt record gives 50 outcomes: 12 reproduced, 6 partially reproduced, 4 not reproduced and 28 blocked. Three outcomes are marked `assumed: true`: ed3bc, ed3jm and ed8bc.

## 1. Outcomes and assumptions

**Outcomes I agree with**
- fig1bd, ed1b, ed1d, fig2i, fig3c, fig3de, ed4c, ed3d, ed3e, ed8dg, fig5dh and fig5-opposite-side-reward.
- fig2bc: partial. The every-mouse rule fails (AppleBottom) and so does the mode near 130 cm.
- fig2fgh: not reproduced.
- ed3ghi: partial; firing rate p = 0.015.
- fig3b: partial, on the both-conditions reading.
- shuffle-model-controls: partial. Arms are significantly lower in only 4 of 10.
- The trial-data and open-field blocks.
- ed6jn: blocked, other. The record says plainly that it is testable.
- fig1gh: blocked. I accept the author's case for blocked over partial, but it depends on finding 1 (see section 4).

**Agree, with caveats**
- **ed4de (reproduced):** the LRT p = 0.55 comes from fits that did not converge. In cell 68 the null fit fails ("Gradient optimization failed, |grad| = 15.23") and the full model's Hessian is not positive definite. Neither the notes nor cell 69 say so. The raw means (29.2 against 30.3 cm) support the direction.
- **ed3jm (reproduced):** this holds under the criterion's literal "mean over mice". The support is weak:
[... 98 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n "assumed: true" -B0 attempts/jones-2026-01.yaml; python - <<'E'
import yaml
d=yaml.safe_load(open('attempts/jones-2026-01.yaml'))
print([o['claim'] for o in d['outcomes'] if o.get('assumed')])
c=yaml.safe_load(open('claims/jones-2026.yaml'))
print(c.keys() if isinstance(c,dict) else type(c))
for x in c['claims']:
    print(x['id'], '|', x.get('source',x.get('where','')), '|', str(x.get('statement',''))[:200])
E
```

```
211:  assumed: true
--
615:  assumed: true
--
733:  assumed: true
--
1009:  assumed: true
--
1684:    response: 'assumed: true added, with the side stated as an assumption. The first poke does not tell
['ed3bc-stable-over-days', 'fig5bc-location', 'ed8bc-not-vte', 'ed3jm-decoder-robust']
dict_keys(['schema_version', 'paper', 'claims', 'checks'])
fig1bd-task-learning | Results, Recording from MEC and CA1 during a spatial match-to-sample task, paragraph 1; Figure 1b and 1d | Mice performed both the match-to-sample X-maze (days 1 to 10, 12 mice) and the nonmatch-to-sample X-maze (days 11 to 20, 11 mice) better than chance (50% correct).
ed1b-quarter-immobile | Extended Data Fig. 1b legend | Mice spend about a quarter of each X-maze session immobile (speed < 2 cm/s).
ed1d-pause-at-rewards | Results, Recording from MEC and CA1 during a spatial match-to-sample task, paragraph 1; Extended Data Fig. 1b to 1d | Mice paused at the rewarded ends of the arms and moved quickly between them, pausing less often elsewhere on the maze, consistently over days.
fig1gh-unit-yield | Results, Recording from MEC and CA1 during a spatial match-to-sample task, paragraph 1; Figure 1g,h | Dozens to hundreds of well-isolated units were recorded simultaneously each day in MEC (12 mice) and in CA1 (6 mice).
fig2bc-movement-local | Results, MEC represents nonlocal positions during immobility, paragraph 1; Figure 2b,c; Extended Data Fig. 3a | During movement the MEC population decodes to the animal's current location, at times slightly ahead of it, while during immobility the decoded position often jumps far away, most commonly to the oppo
fig2fgh-nonlocal-prevalence | Results, MEC represents nonlocal positions during immobility, paragraph 2; Figure 2f to 2h | During immobility nonlocal coding (decode > 20 cm from the animal) lasted on average 268 ± 2.8 ms, occurred in 49.0 ± 2.9% of immobility bouts, and filled 23.8 ± 2.1% of immobile time bins.
fig2i-longer-bouts-nonlocal | Results, MEC represen
[... 43 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'E'
import yaml
d=yaml.safe_load(open('attempts/jones-2026-01.yaml'))
for v in d['verifications']:
    r=v['results']; print(len(r), sum(x['agrees'] for x in r), [ (x['claim'],x['outcome']) for x in r if not x['agrees']], len(v.get('findings',[])))
E
grep -n "Data availability\|trial" claims/jones-2026.yaml | head -5
```

```
50 44 [('fig1gh-unit-yield', 'partially_reproduced'), ('ed3bc-stable-over-days', 'partially_reproduced'), ('ed3jm-decoder-robust', 'blocked'), ('fig3b-local-cells-persist', 'partially_reproduced'), ('ed6jn-mec-lfp', 'blocked'), ('ed8bc-not-vte', 'partially_reproduced')] 0
35 34 [('fig3fg-ventral-recruitment', 'partially_reproduced')] 2
4 4 [] 0
55:# dual-probe mouse lost its CA1 probe after 7 days. Daily sessions of 100 trials on the X-maze
57:# trials; 2.5-ul sample reward, 10-ul choice reward), each match day followed by 20 to 25 min
61:# LED position and head direction at 60 frames/s (10 pixels/cm), nosepokes and trial outcome.
62:# The Data availability says dandiset 001701 holds the 0.1 to 300 Hz LFP, unit spike times,
63:# electrode site locations, trial data, position and head direction, subject and session
```

**Agent**

Sources are read. Writing the notes and summary now.

**Agent calls Write**

```json
{
 "file_path": "docs/pilot-notes/jones-2026-01.md",
 "content": "# jones-2026, Aery Jones et al. 2026\n\nFourteen claims reproduced on the dataset, five partially, three not\nreproduced and 28 blocked: eleven for missing data, sixteen for insufficient\nmetadata and one, `ed6jn-mec-lfp`, as other, not run for time though the data\nallow it. Four outcomes rest on an assumption: `ed3bc-stable-over-days`, that\nthe paper's repeated measures test runs on the 5 mice with at least 80% of the\ndays, on the days all five have; `fig5bc-location`, that the sample side is\nthe low-x side of the maze; `ed8bc-not-vte`, on the measure of decoding ahead\nof the animal; and `ed3jm-decoder-robust`, on the form of the naive Bayesian\ndecoder. The first verification round agreed with 44 of the 50 outcomes. It\ngave `fig1gh-unit-yield` as partially reproduced where the record had blocked,\nand the author kept blocked; it held that `ed3jm-decoder-robust` and\n`ed6jn-mec-lfp` were testable and blocked only for time, and the first was then\nrun and reproduced; and it disagreed on `ed3bc-stable-over-days`,\n`fig3b-local-cells-persist` and `ed8bc-not-vte`, which changed after fixes. The\nsecond round agreed with 34 of the 35 outcomes it took up (it did not address\nthe 15 CA1 and SWR claims and `ed10-bayesian-replication` one by one) and gave\n`fig3fg-ventral-recruitment` as partially reproduced where the record had not\nreproduced. Four changes of outcome were proposed after it, and a third round\nreviewed those four and agreed with all of them. It pins version 0.260120.0303,\nthe version the paper cites; the newest version, 0.261202.2034, holds the same\nassets and blobs. The paper, Aery Jones, Lee, Coulter and Giocomo, \"Entorhinal\ncortex represents task-relevant remote locations independently of CA1\" (Nature\nNeuroscience), records medial entorhinal cortex (MEC) in 12 mice, six of them\nalso in dorsal CA1, on an X-maze match-to-sample task, and reports that MEC\ndecodes nonlocal positions during immobility (268 ms bouts in 49.0% of\nimmobility bouts and 23.8% of immobile time), carried by cells with fields at\nthe decoded position, with preferentially recruited cells lying more\nventrally, that this coding is mostly outside CA1 sharp-wave ripples and\ndecoupled from CA1, and that it overrepresents reward locations, the paired\nreward on correct trials and predicts accuracy. The claims were written from\nthe version of record as served by Europe PMC, without figure images or the\nsupplementary tables, and the authors' code at commit dfbbde1 settled the\ndecoder, the bout definitions, the per-mouse tests and the days each figure\nuses; round 3 found that Supplementary Table 2 was in the paper's files after\nall and gives the Fig. 3g depth bins and the Fig. 5 pairwise tests. Every\ndecoded analysis uses 7 of the 12 mice (the six MEC-only mice and Lamarr's\ndays 8 to 19, 114 sessions), with a decoder re-implemented in numpy and numba,\nas replay_trajectory_classification 1.4.1 fails with current numpy, and a\ntrack graph estimated from occupancy. The behavioural claims on immobility and\npauses at rewards reproduce. During movement the decode is local (median 4 cm)\nand less nonlocal than during immobility in every mouse, but the largest\nimmobility mode is at 90 to 100 cm, not near 130 cm, so\n`fig2bc-movement-local` is partial. `fig2fgh-nonlocal-prevalence` is not\nreproduced: 290.2 ms, 43.1% of bouts and 25.4% of time, with the bout share\nmore than 10% below 49.0% under every reading. Bouts with nonlocal content are\nlonger (2.11 s against 0.74 s), the cells with fields at the decoded position\ndominate and their removal lowers nonlocal coding, and 20.44% of cells are\nrecruited. The posterior spread of `ed3e-posterior-spread-similar` is wider\nfor nonlocal bouts (37.6% against 21.6%), and still wider under the code's\ncorrected measure. Recruited cells are deeper (mean 1179 against 784 um), but\nthe criterion's mixed model gives p = 0.60 from fits that did not converge\nwhile the binned test passes under the code's rule (p = 0.0089), so\n`fig3fg-ventral-recruitment` is partial. Reward locations are the most common\nnonlocal content, though the centre arm share is below 5% in only 3 of 5\nsegments; the preference for the opposite-side reward goes the stated way but\nis not significant after Holm correction (p = 0.104 and 0.091); and against\nthe shuffled decoder reward shares are significantly higher in only 2 of 10\ncases. The trial-outcome claims (Fig. 1b,d, Fig. 3j, Fig. 5j to 5m, Extended\nData Fig. 9), the open-field cell types and every claim that needs CA1\nalongside MEC (Fig. 4, Extended Data Figs. 5 to 7, and with them Extended Data\nFig. 10) are blocked. Round 1 found that Lamarr's depths had the wrong sign,\nthat the frame clock was left uncorrected, that movement was decoded on only\ntwo days per mouse, that `ed3bc-stable-over-days` used a test of the author's\nown, that duration matching was loose and that head direction set missing\nframes to 0; in reply these were fixed, which changed nine outcomes. Round 2\nfound sentences without a printed check, convergence failures in\n`ed4de-field-size-not-larger` that the notes did not state, a circular check\nof the sample side in `fig5bc-location`, which a check on the poke sequence\nreplaced (a repeated poke in 90.5% of visits on the low-x side against 50.0%),\nand that the 60 frames/s clock fit could not tell a rate error from a constant\nlag; fitting rate and offset together gave a median offset of -0.27 s and\nmoved four outcomes, two towards the paper and two away from it, which round 3\nconfirmed. The author's work ran from 06:21 to about 08:37 UTC, and the\nnotebook took 28 min at first, 51 min after round 1 and 62 min after round 2,\nover the 60-minute limit, so that run left no clean-run stamp. After round 3 a\nrun passed in 3009 s, but a README edit forced another, and three reruns\nfailed on the archive's side (a read timeout, invalid responses after the API\nwas unreachable from 19:46 to 20:27 UTC, and a 503), so the workflow runs the\nnotebook again.\n\nIn all 104 dual-probe sessions every unit references a probe_0 electrode\n(index 382 or lower) and none is labelled MEC, although probe_1 lies in MEC\n(critical). The MEC units are in these files under probe-0 locations:\nfibre-tract electrodes hold as many units as CA1 electrodes (cing 1.44, ccb\n1.46, alv 1.21 and CA1 1.31 units per electrode, against 0.01 above the brain\nin single-probe sessions), Lamarr's units fall from 851 on day 7 to 577 on day\n8, when the CA1 probe was lost, the units on CA1-labelled electrodes average\n131 to 414 per mouse against 72 to 171 CA1 cells in Supplementary Table 1, and\n155 of Lamarr's day-8 units have a mutual best rate-map match at r >= 0.8 in\nday 7, as in day 9 (154), against 65 and 68 in other mice. Round 2 would have\nrated it major until a check settled it; the check was added and it was kept\ncritical. Position and head direction are stored at 51.0 frames/s for\nFranklin, Lamarr and Payne, but spatial tuning is sharpest at 51.70 to 51.71\n(Lamarr day 10, 0.32 against 1.04 bits/spike), so at the stated rate position\ndrifts about 17 s against the spikes over a 20-minute session and runs 7 to\n131 s past the last spike (critical); the three sessions stored at 59 frames/s\nfit 60.00, and the 60 frames/s sessions keep that rate with offsets of -0.03\nto -0.48 s. At the stated rate Lamarr's sessions place 76.6% of immobile and\n80.8% of moving bins more than 20 cm from the animal, against 10.4% and 6.0%\nat the fitted clock. No file holds a trials table, intervals, nosepoke or\nreward events, although the Data availability lists trial data among the\ndeposited data (major), and the dataset holds only X-maze sessions, without\nthe open-field sessions used to classify cell types (major). Head direction is\nlabelled degrees but holds radians; the LFP's conversion of 1,000,000 makes the\nsignal tens of megavolts where 1e-6 is likely meant, and on 39 of the 114\nsingle-probe sessions the LFP channel's location is 'root'; and the arena\ncoordinates and the side of the sample pokes are not in the files (all\nminor). Three questions are put to the paper's authors: how the repeated\nmeasures tests over days were run when every mouse misses a day, which mixed\nmodel gave the Fig. 3f result, and how the ahead-of-animal fraction of Extended\nData Fig. 8c was computed. Questions to a reader in `questions/jones-2026.yaml`\ncover the corrected spread measure of Extended Data Fig. 3e, the depth bins and\nmodel of Fig. 3f,g, the availability of Supplementary Tables 2 and 3, and the\nwording of the 7.2% fragmented share.\n\nThe author's points on the protocol: it gives no reason code for a claim left\nuntested because time ran out, and `other` was used with notes; running five\nseeds is costly when the random draws sit inside a 30-minute decode, so five\nseeds were run for the fields and recruitment and the claim's seed only for\nthe shuffled model; it does not say how to seed per-session draws run in\nparallel, and `default_rng([claim seed + offset, session index])` was used;\nit does not cover a repeated measures test that cannot run because every\nsubject misses a day, where a substitute test was used and marked as assumed;\nand the `run` stamp covers the entry's README, so editing it after a run\nforced a third full run.\n"
}
```

```
File created successfully at: docs/pilot-notes/jones-2026-01.md (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd  f=docs/pilot-notes/jones-2026-01.md; sed -i 's/in reply these were fixed, which changed nine outcomes/in reply these were fixed, and seven outcomes changed/; s/moved four outcomes, two towards the paper and two away from it, which round 3/moved four outcomes, in both directions, which round 3/' $f; grep -n "seven outcomes\|both directions" $f; wc -w $f; grep -nE "—|rather|actually|genuinely" $f
```

```
67:frames to 0; in reply these were fixed, and seven outcomes changed. Round 2
74:moved four outcomes, in both directions, which round 3
1542 docs/pilot-notes/jones-2026-01.md
```

**Agent calls Write**

```json
{
 "file_path": "summaries/jones-2026-01.md",
 "content": "In this dataset, as in the paper, medial entorhinal (MEC) activity decodes the animal's position during movement and remote positions during immobility, carried mostly by cells with fields at the decoded location, and reward sites are the remote positions decoded most often. Nonlocal content filled fewer immobility bouts than reported, and the preference for the reward on the opposite side of the maze was not significant. The more ventral position of recruited cells passed one of its two tests. Independence from CA1 could not be tested: the dual-probe files place every unit on the hippocampal probe, so the analyses used 7 of the 12 mice. Effects of trial outcome could not be tested either, as no trial data were deposited.\n"
}
```

```
File created successfully at: summaries/jones-2026-01.md (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd  wc -w summaries/jones-2026-01.md; git status --short
```

```
120 summaries/jones-2026-01.md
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
?? docs/pilot-notes/jones-2026-01.md
?? scripts
?? summaries/jones-2026-01.md
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "summaries/jones-2026-01.md",
 "old_string": "the reward on the opposite side of the maze was not significant",
 "new_string": "the opposite-side reward was not significant"
}
```

```
The file summaries/jones-2026-01.md has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Read**

```json
{
 "file_path": "docs/pilot-notes/jones-2026-01.md",
 "offset": 60,
 "limit": 20
}
```

```
60	cases. The trial-outcome claims (Fig. 1b,d, Fig. 3j, Fig. 5j to 5m, Extended
61	Data Fig. 9), the open-field cell types and every claim that needs CA1
62	alongside MEC (Fig. 4, Extended Data Figs. 5 to 7, and with them Extended Data
63	Fig. 10) are blocked. Round 1 found that Lamarr's depths had the wrong sign,
64	that the frame clock was left uncorrected, that movement was decoded on only
65	two days per mouse, that `ed3bc-stable-over-days` used a test of the author's
66	own, that duration matching was loose and that head direction set missing
67	frames to 0; in reply these were fixed, and seven outcomes changed. Round 2
68	found sentences without a printed check, convergence failures in
69	`ed4de-field-size-not-larger` that the notes did not state, a circular check
70	of the sample side in `fig5bc-location`, which a check on the poke sequence
71	replaced (a repeated poke in 90.5% of visits on the low-x side against 50.0%),
72	and that the 60 frames/s clock fit could not tell a rate error from a constant
73	lag; fitting rate and offset together gave a median offset of -0.27 s and
74	moved four outcomes, in both directions, which round 3
75	confirmed. The author's work ran from 06:21 to about 08:37 UTC, and the
76	notebook took 28 min at first, 51 min after round 1 and 62 min after round 2,
77	over the 60-minute limit, so that run left no clean-run stamp. After round 3 a
78	run passed in 3009 s, but a README edit forced another, and three reruns
79	failed on the archive's side (a read timeout, invalid responses after the API
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "docs/pilot-notes/jones-2026-01.md",
 "old_string": "replaced (a repeated poke in 90.5% of visits on the low-x side against 50.0%),\nand that the 60 frames/s clock fit could not tell a rate error from a constant\nlag; fitting rate and offset together gave a median offset of -0.27 s and\nmoved four outcomes, in both directions, which round 3\nconfirmed.",
 "new_string": "replaced (a visit repeats the previous poke on its side in 90.5% of cases on\nthe low-x side against 50.0% on the high-x side, medians over 218 sessions),\nand that the 60 frames/s clock fit could not tell a rate error from a constant\nlag; fitting rate and offset together gave a median offset of -0.27 s and\nmoved four outcomes, in both directions, which round 3 confirmed."
}
```

```
The file docs/pilot-notes/jones-2026-01.md has been updated successfully.
```

**Agent calls Bash**

```bash
cd  wc -w summaries/jones-2026-01.md; cat summaries/jones-2026-01.md
```

```
114 summaries/jones-2026-01.md
In this dataset, as in the paper, medial entorhinal (MEC) activity decodes the animal's position during movement and remote positions during immobility, carried mostly by cells with fields at the decoded location, and reward sites are the remote positions decoded most often. Nonlocal content filled fewer immobility bouts than reported, and the preference for the opposite-side reward was not significant. The more ventral position of recruited cells passed one of its two tests. Independence from CA1 could not be tested: the dual-probe files place every unit on the hippocampal probe, so the analyses used 7 of the 12 mice. Effects of trial outcome could not be tested either, as no trial data were deposited.
```

**Agent calls Read**

```json
{
 "file_path": "docs/pilot-notes/jones-2026-01.md"
}
```

```
1	# jones-2026, Aery Jones et al. 2026
2	
3	Fourteen claims reproduced on the dataset, five partially, three not
4	reproduced and 28 blocked: eleven for missing data, sixteen for insufficient
5	metadata and one, `ed6jn-mec-lfp`, as other, not run for time though the data
6	allow it. Four outcomes rest on an assumption: `ed3bc-stable-over-days`, that
7	the paper's repeated measures test runs on the 5 mice with at least 80% of the
8	days, on the days all five have; `fig5bc-location`, that the sample side is
9	the low-x side of the maze; `ed8bc-not-vte`, on the measure of decoding ahead
10	of the animal; and `ed3jm-decoder-robust`, on the form of the naive Bayesian
11	decoder. The first verification round agreed with 44 of the 50 outcomes. It
12	gave `fig1gh-unit-yield` as partially reproduced where the record had blocked,
13	and the author kept blocked; it held that `ed3jm-decoder-robust` and
14	`ed6jn-mec-lfp` were testable and blocked only for time, and the first was then
15	run and reproduced; and it disagreed on `ed3bc-stable-over-days`,
16	`fig3b-local-cells-persist` and `ed8bc-not-vte`, which changed after fixes. The
17	second round agreed with 34 of the 35 outcomes it took up (it did not address
18	the 15 CA1 and SWR claims and `ed10-bayesian-replication` one by one) and gave
19	`fig3fg-ventral-recruitment` as partially reproduced where the record had not
20	reproduced. Four changes of outcome were proposed after it, and a third round
[... 108 more lines not kept]
```

**Agent calls Bash**

```bash
cd  f=docs/pilot-notes/jones-2026-01.md; python - <<'E'
p='docs/pilot-notes/jones-2026-01.md'
s=open(p).read()
s=s.replace("""moved four outcomes, in both directions, which round 3 confirmed. The author's work ran from 06:21 to about 08:37 UTC, and the
notebook took""","""moved four outcomes, in both directions, which round 3 confirmed. The
author's work ran from 06:21 to about 08:37 UTC, and the notebook took""")
s=s.replace("""decoupled from CA1, and that it overrepresents reward locations, the paired
reward on correct trials and predicts accuracy.""","""decoupled from CA1, and that it overrepresents reward locations, favours the
paired reward on correct trials and predicts accuracy.""")
s=s.replace("""fit 60.00, and the 60 frames/s sessions keep that rate with offsets of -0.03
to -0.48 s.""","""fit 60.00, and the 60 frames/s sessions keep that rate, with offsets of -0.03
to -0.48 s in one session per mouse.""")
open(p,'w').write(s)
E
sed -n 73,80p $f; wc -w $f
```

```
and that the 60 frames/s clock fit could not tell a rate error from a constant
lag; fitting rate and offset together gave a median offset of -0.27 s and
moved four outcomes, in both directions, which round 3 confirmed. The
author's work ran from 06:21 to about 08:37 UTC, and the notebook took 28 min at first, 51 min after round 1 and 62 min after round 2,
over the 60-minute limit, so that run left no clean-run stamp. After round 3 a
run passed in 3009 s, but a README edit forced another, and three reruns
failed on the archive's side (a read timeout, invalid responses after the API
was unreachable from 19:46 to 20:27 UTC, and a 503), so the workflow runs the
1562 docs/pilot-notes/jones-2026-01.md
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "docs/pilot-notes/jones-2026-01.md",
 "old_string": "author's work ran from 06:21 to about 08:37 UTC, and the notebook took 28 min at first, 51 min after round 1 and 62 min after round 2,\nover the 60-minute limit, so that run left no clean-run stamp. After round 3 a\nrun passed in 3009 s, but a README edit forced another, and three reruns\nfailed on the archive's side (a read timeout, invalid responses after the API\nwas unreachable from 19:46 to 20:27 UTC, and a 503), so the workflow runs the\nnotebook again.",
 "new_string": "author's work ran from 06:21 to about 08:37 UTC, and the notebook took 28\nmin at first, 51 min after round 1 and 62 min after round 2, over the\n60-minute limit, so that run left no clean-run stamp. After round 3 a run\npassed in 3009 s, but a README edit forced another, and three reruns failed on\nthe archive's side (a read timeout, invalid responses after the API was\nunreachable from 19:46 to 20:27 UTC, and a 503), so the workflow runs the\nnotebook again."
}
```

```
The file docs/pilot-notes/jones-2026-01.md has been updated successfully. (note: the file had been modified on disk since you last read it — the edit applied cleanly, but the file contains other changes not in your context. Read it before edits that depend on surrounding content.)
```

**Agent calls Bash**

```bash
cd  cat docs/pilot-notes/jones-2026-01.md; echo; cat summaries/jones-2026-01.md; git status --short docs summaries
```

```
# jones-2026, Aery Jones et al. 2026

Fourteen claims reproduced on the dataset, five partially, three not
reproduced and 28 blocked: eleven for missing data, sixteen for insufficient
metadata and one, `ed6jn-mec-lfp`, as other, not run for time though the data
allow it. Four outcomes rest on an assumption: `ed3bc-stable-over-days`, that
the paper's repeated measures test runs on the 5 mice with at least 80% of the
days, on the days all five have; `fig5bc-location`, that the sample side is
the low-x side of the maze; `ed8bc-not-vte`, on the measure of decoding ahead
of the animal; and `ed3jm-decoder-robust`, on the form of the naive Bayesian
decoder. The first verification round agreed with 44 of the 50 outcomes. It
gave `fig1gh-unit-yield` as partially reproduced where the record had blocked,
and the author kept blocked; it held that `ed3jm-decoder-robust` and
`ed6jn-mec-lfp` were testable and blocked only for time, and the first was then
run and reproduced; and it disagreed on `ed3bc-stable-over-days`,
`fig3b-local-cells-persist` and `ed8bc-not-vte`, which changed after fixes. The
second round agreed with 34 of the 35 outcomes it took up (it did not address
the 15 CA1 and SWR claims and `ed10-bayesian-replication` one by one) and gave
`fig3fg-ventral-recruitment` as partially reproduced where the record had not
reproduced. Four changes of outcome were proposed after it, and a third round
[... 112 more lines not kept]
```

**Agent**

I wrote both files and committed nothing. The notes are about 1,560 words, a little longer than the five recent notes (980 to 1,460 words). The summary is 114 words. One record-keeping point: the author's first report lists outcome counts from before verification, so I used the final counts that `readme_row.py` prints.

`docs/pilot-notes/jones-2026-01.md`:

# jones-2026, Aery Jones et al. 2026

Fourteen claims reproduced on the dataset, five partially, three not reproduced and 28 blocked: eleven for missing data, sixteen for insufficient metadata and one, `ed6jn-mec-lfp`, as other, not run for time though the data allow it. Four outcomes rest on an assumption: `ed3bc-stable-over-days`, that the paper's repeated measures test runs on the 5 mice with at least 80% of the days, on the days all five have; `fig5bc-location`, that the sample side is the low-x side of the maze; `ed8bc-not-vte`, on the measure of decoding ahead of the animal; and `ed3jm-decoder-robust`, on the form of the naive Bayesian decoder. The first verification round agreed with 44 of the 50 outcomes. It gave `fig1gh-unit-yield` as partially reproduced where the record had blocked, and the author kept blocked; it held that `ed3jm-decoder-robust` and `ed6jn-mec-lfp` were testable and blocked only for time, and the first was then run and reproduced; and it disagreed on `ed3bc-stable-over-days`, `fig3b-local-cells-persist` and `ed8bc-not-vte`, which changed after fixes. The second round agreed with 34 of the 35 outcomes it took up (it did not address the 15 CA1 and SWR claims and `ed10-bayesian-replication` one by one) and gave `fig3fg-ventral-recruitment` as partially reproduced where the record had not reproduced. Four changes of outcome were proposed after it, and a third round reviewed those four and agreed with all of them. It pins version 0.260120.0303, the version the paper cites; the newest version, 0.261202.2034, holds the same assets and blobs. The paper, Aery Jones, Lee, Coulter and Giocomo, "Entorhinal cortex represents task-relevant remote locations independently of CA1" (Nature Neuroscience), records medial entorhinal cortex (MEC) in 12 mice, six of them also in dorsal CA1, on an X-maze match-to-sample task, and reports that MEC decodes nonlocal positions during immobility (268 ms bouts in 49.0% of immobility bouts and 23.8% of immobile time), carried by cells with fields at the decoded position, with preferentially recruited cells lying more ventrally, that this coding is mostly outside CA1 sharp-wave ripples and decoupled from CA1, and that it overrepresents reward locations, favours the paired reward on correct trials and predicts accuracy. The claims were written from the version of record as served by Europe PMC, without figure images or the supplementary tables, and the authors' code at commit dfbbde1 settled the decoder, the bout definitions, the per-mouse tests and the days each figure uses; round 3 found that Supplementary Table 2 was in the paper's files after all and gives the Fig. 3g depth bins and the Fig. 5 pairwise tests. Every decoded analysis uses 7 of the 12 mice (the six MEC-only mice and Lamarr's days 8 to 19, 114 sessions), with a decoder re-implemented in numpy and numba, as replay_trajectory_classification 1.4.1 fails with current numpy, and a track graph estimated from occupancy. The behavioural claims on immobility and pauses at rewards reproduce. During movement the decode is local (median 4 cm) and less nonlocal than during immobility in every mouse, but the largest immobility mode is at 90 to 100 cm, not near 130 cm, so `fig2bc-movement-local` is partial. `fig2fgh-nonlocal-prevalence` is not reproduced: 290.2 ms, 43.1% of bouts and 25.4% of time, with the bout share more than 10% below 49.0% under every reading. Bouts with nonlocal content are longer (2.11 s against 0.74 s), the cells with fields at the decoded position dominate and their removal lowers nonlocal coding, and 20.44% of cells are recruited. The posterior spread of `ed3e-posterior-spread-similar` is wider for nonlocal bouts (37.6% against 21.6%), and still wider under the code's corrected measure. Recruited cells are deeper (mean 1179 against 784 um), but the criterion's mixed model gives p = 0.60 from fits that did not converge while the binned test passes under the code's rule (p = 0.0089), so `fig3fg-ventral-recruitment` is partial. Reward locations are the most common nonlocal content, though the centre arm share is below 5% in only 3 of 5 segments; the preference for the opposite-side reward goes the stated way but is not significant after Holm correction (p = 0.104 and 0.091); and against the shuffled decoder reward shares are significantly higher in only 2 of 10 cases. The trial-outcome claims (Fig. 1b,d, Fig. 3j, Fig. 5j to 5m, Extended Data Fig. 9), the open-field cell types and every claim that needs CA1 alongside MEC (Fig. 4, Extended Data Figs. 5 to 7, and with them Extended Data Fig. 10) are blocked. Round 1 found that Lamarr's depths had the wrong sign, that the frame clock was left uncorrected, that movement was decoded on only two days per mouse, that `ed3bc-stable-over-days` used a test of the author's own, that duration matching was loose and that head direction set missing frames to 0; in reply these were fixed, and seven outcomes changed. Round 2 found sentences without a printed check, convergence failures in `ed4de-field-size-not-larger` that the notes did not state, a circular check of the sample side in `fig5bc-location`, which a check on the poke sequence replaced (a visit repeats the previous poke on its side in 90.5% of cases on the low-x side against 50.0% on the high-x side, medians over 218 sessions), and that the 60 frames/s clock fit could not tell a rate error from a constant lag; fitting rate and offset together gave a median offset of -0.27 s and moved four outcomes, in both directions, which round 3 confirmed. The author's work ran from 06:21 to about 08:37 UTC, and the notebook took 28 min at first, 51 min after round 1 and 62 min after round 2, over the 60-minute limit, so that run left no clean-run stamp. After round 3 a run passed in 3009 s, but a README edit forced another, and three reruns failed on the archive's side (a read timeout, invalid responses after the API was unreachable from 19:46 to 20:27 UTC, and a 503), so the workflow runs the notebook again.

In all 104 dual-probe sessions every unit references a probe_0 electrode (index 382 or lower) and none is labelled MEC, although probe_1 lies in MEC (critical). The MEC units are in these files under probe-0 locations: fibre-tract electrodes hold as many units as CA1 electrodes (cing 1.44, ccb 1.46, alv 1.21 and CA1 1.31 units per electrode, against 0.01 above the brain in single-probe sessions), Lamarr's units fall from 851 on day 7 to 577 on day 8, when the CA1 probe was lost, the units on CA1-labelled electrodes average 131 to 414 per mouse against 72 to 171 CA1 cells in Supplementary Table 1, and 155 of Lamarr's day-8 units have a mutual best rate-map match at r >= 0.8 in day 7, as in day 9 (154), against 65 and 68 in other mice. Round 2 would have rated it major until a check settled it; the check was added and it was kept critical. Position and head direction are stored at 51.0 frames/s for Franklin, Lamarr and Payne, but spatial tuning is sharpest at 51.70 to 51.71 (Lamarr day 10, 0.32 against 1.04 bits/spike), so at the stated rate position drifts about 17 s against the spikes over a 20-minute session and runs 7 to 131 s past the last spike (critical); the three sessions stored at 59 frames/s fit 60.00, and the 60 frames/s sessions keep that rate, with offsets of -0.03 to -0.48 s in one session per mouse. At the stated rate Lamarr's sessions place 76.6% of immobile and 80.8% of moving bins more than 20 cm from the animal, against 10.4% and 6.0% at the fitted clock. No file holds a trials table, intervals, nosepoke or reward events, although the Data availability lists trial data among the deposited data (major), and the dataset holds only X-maze sessions, without the open-field sessions used to classify cell types (major). Head direction is labelled degrees but holds radians; the LFP's conversion of 1,000,000 makes the signal tens of megavolts where 1e-6 is likely meant, and on 39 of the 114 single-probe sessions the LFP channel's location is 'root'; and the arena coordinates and the side of the sample pokes are not in the files (all minor). Three questions are put to the paper's authors: how the repeated measures tests over days were run when every mouse misses a day, which mixed model gave the Fig. 3f result, and how the ahead-of-animal fraction of Extended Data Fig. 8c was computed. Questions to a reader in `questions/jones-2026.yaml` cover the corrected spread measure of Extended Data Fig. 3e, the depth bins and model of Fig. 3f,g, the availability of Supplementary Tables 2 and 3, and the wording of the 7.2% fragmented share.

The author's points on the protocol: it gives no reason code for a claim left untested because time ran out, and `other` was used with notes; running five seeds is costly when the random draws sit inside a 30-minute decode, so five seeds were run for the fields and recruitment and the claim's seed only for the shuffled model; it does not say how to seed per-session draws run in parallel, and `default_rng([claim seed + offset, session index])` was used; it does not cover a repeated measures test that cannot run because every subject misses a day, where a substitute test was used and marked as assumed; and the `run` stamp covers the entry's README, so editing it after a run forced a third full run.

---

`summaries/jones-2026-01.md`:

In this dataset, as in the paper, medial entorhinal (MEC) activity decodes the animal's position during movement and remote positions during immobility, carried mostly by cells with fields at the decoded location, and reward sites are the remote positions decoded most often. Nonlocal content filled fewer immobility bouts than reported, and the preference for the opposite-side reward was not significant. The more ventral position of recruited cells passed one of its two tests. Independence from CA1 could not be tested: the dual-probe files place every unit on the hippocampal probe, so the analyses used 7 of the 12 mice. Effects of trial outcome could not be tested either, as no trial data were deposited.

## End of run

28 turns, 3 minutes, $1.98 at API prices, result: success.
