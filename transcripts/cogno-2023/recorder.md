# cogno-2023 · recorder · run 50237723019

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5; ls transcripts/cogno-2023/; python tools/readme_row.py cogno-2023; cat attempts/cogno-2023-01.yaml; ls summaries | head
```

```
<persisted-output>
Output too large (100.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5525105b-d76e-49a3-ad09-3b6dc197fb55/tool-results/bqkm6kauw.txt

Preview (first 2KB):
docs/pilot-notes/adams-2017-01.md
docs/pilot-notes/aimon-2019-01.md
docs/pilot-notes/alasfour-2024-01.md
docs/pilot-notes/allen-2026-01.md
docs/pilot-notes/alonso-2020-01.md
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
[... 48 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5525105b-d76e-49a3-ad09-3b6dc197fb55/tool-results/bqkm6kauw.txt"
}
```

```
1	docs/pilot-notes/adams-2017-01.md
2	docs/pilot-notes/aimon-2019-01.md
3	docs/pilot-notes/alasfour-2024-01.md
4	docs/pilot-notes/allen-2026-01.md
5	docs/pilot-notes/alonso-2020-01.md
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
[... 831 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5525105b-d76e-49a3-ad09-3b6dc197fb55/tool-results/bqkm6kauw.txt",
 "offset": 852,
 "limit": 900
}
```

```
852	  deviations:
853	  - Cells are selected by SNR > 4 recomputed from F, Fneu and spks under an assumed reading of the Methods'
854	    SNR (mean Fcorr above the noise mean, cells with no noise point kept); the dataset holds no SNR.
855	  - Each Welch window has its mean removed (assumption; Matlab pwelch does not, and without it every oscillation
856	    score is 0).
857	  assumed: true
858	- claim: fig5ab-pas-vis-single-cell-oscillations
859	  outcome: reproduced
860	  notebook: reproduce_cogno_2023_pas_vis.ipynb
861	  output: claim:fig5ab-pas-vis-single-cell-oscillations
862	  measured:
863	  - 0.364
864	  - 0.91
865	  notes: First session of each mouse, PaS 724 of 1,989 cells (36.4%) and VIS 1,178 of 1,294 (91.0%) oscillatory
866	    below 0.1 Hz; one-sided binomial against 5%, p < 1e-300 in both.
867	  deviations:
868	  - Cells are selected by SNR > 4 recomputed from F, Fneu and spks under an assumed reading of the Methods'
869	    SNR (mean Fcorr above the noise mean, cells with no noise point kept); the dataset holds no SNR.
870	  - Each Welch window has its mean removed (assumption; Matlab pwelch does not, and without it every oscillation
871	    score is 0).
[... 879 more lines not kept]
```

**Agent calls Bash**

```bash
cd  for f in adams-2017-01 aimon-2019-01 alasfour-2024-01 allen-2026-01 alonso-2020-01; do echo "=== $f"; cat docs/pilot-notes/$f.md; done; echo ===; cat summaries/adams-2017-01.md summaries/alonso-2020-01.md; echo; grep -n -B2 -A12 'SKKX' targets/dandisets.json
```

```
<persisted-output>
Output too large (37.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5525105b-d76e-49a3-ad09-3b6dc197fb55/tool-results/bvfbnf1jv.txt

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
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5525105b-d76e-49a3-ad09-3b6dc197fb55/tool-results/bvfbnf1jv.txt"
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
[... 494 more lines not kept]
```

**Agent**

Read the five recent notes and the attempt record. Now the dataset entry, author report and claims file.

**Agent calls Bash**

```bash
cd  grep -n -i -B3 -A15 'cogno\|SKKX' targets/dandisets.json | head -60; wc -c transcripts/cogno-2023/*-report.md; head -60 claims/cogno-2023.yaml
```

```
5110 transcripts/cogno-2023/author-report.md
 4671 transcripts/cogno-2023/author-revise-1-report.md
 3943 transcripts/cogno-2023/author-revise-2-report.md
 1977 transcripts/cogno-2023/author-revise-3-report.md
 2948 transcripts/cogno-2023/claims-check-report.md
 4788 transcripts/cogno-2023/claims-report.md
15814 transcripts/cogno-2023/verifier-1-report.md
 6948 transcripts/cogno-2023/verifier-2-report.md
 3982 transcripts/cogno-2023/verifier-3-report.md
50181 total
# Claims for Gonzalo Cogno, Obenhaus, Lautrup, Jacobsen, Clopath, Andersson, Donato, Moser & Moser,
# "Minute-scale oscillatory sequences in medial entorhinal cortex", Nature 625, 338-344 (2024),
# doi:10.1038/s41586-023-06864-1, on EBRAINS dataset 10.25493/SKKX-4W3.
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-08,
# protocol pilot-20 as stated in docs/protocol.md.
#
# Text read: the version of record, open access, as served by Europe PMC (PMC10781645, JATS
# flattened to paper/10.1038-s41586-023-06864-1.txt). Main text, Methods, the legends of Figures 1
# to 5 and of Extended Data Figures 1 to 12, Data and Code availability. Equations (1) to (3) of the
# Methods (the phase of the oscillation, the angular distance, the mutual information) are lost in
[... 50 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -rn -i 'a25f722e\|cogno\|SKKX' targets/ | head; ls targets; cat transcripts/cogno-2023/author-report.md
```

```
targets/ebrains_choices.yaml:44:  - 10.25493/SKKX-4W3
targets/contributors.yaml:12286:  - name: Soledad Gonzalo Cogno
targets/ebrains.json:12558:   "id": "skkx-4w3",
targets/ebrains.json:12559:   "kg_id": "a25f722e-f9b1-4f32-80bc-37206c2d1536",
targets/ebrains.json:12561:   "url": "https://search.kg.ebrains.eu/instances/a25f722e-f9b1-4f32-80bc-37206c2d1536",
targets/ebrains.json:12562:   "doi": "10.25493/SKKX-4W3",
targets/ebrains.json:12566:    "10.25493/SKKX-4W3"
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
[... 59 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 12550,12600p targets/ebrains.json; cd transcripts/cogno-2023; cat claims-report.md claims-check-report.md author-revise-1-report.md author-revise-2-report.md author-revise-3-report.md
```

```
"relation": "IsDocumentedBy",
     "resource_type": "JournalArticle",
     "preprint": false
    }
   ],
   "catalystneuro": []
  },
  {
   "id": "skkx-4w3",
   "kg_id": "a25f722e-f9b1-4f32-80bc-37206c2d1536",
   "name": "MEC neural activity recorded with calcium imaging and Neuropixels probes in sensory minimized conditions",
   "url": "https://search.kg.ebrains.eu/instances/a25f722e-f9b1-4f32-80bc-37206c2d1536",
   "doi": "10.25493/SKKX-4W3",
   "published_version": "v1",
   "latest": true,
   "versions": [
    "10.25493/SKKX-4W3"
   ],
   "released": "2023-12-31",
   "license": "Creative Commons Attribution 4.0 International",
[... 208 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 12600,12700p targets/ebrains.json | grep -n -A3 catalystneuro; grep -n -i 'minute\|min\b\|hour\|time' transcripts/cogno-2023/verifier-*-report.md | head -30
```

```
12:   "catalystneuro": []
13-  },
14-  {
15-   "id": "vav5-bxu",
transcripts/cogno-2023/verifier-1-report.md:40:| fig4b-running-immobility | partially_reproduced | Running higher in 6 of 7 sessions, p = 0.047; running median 0.97 is within tolerance. Immobility median 0.91 (against 0.69 ± 0.069) and fraction of time in sequences 0.93 (against 0.73) are out (B5). |
transcripts/cogno-2023/verifier-1-report.md:94:- `identify_sequences` recovers 10 of 10 clean cycles. But a slowly drifting noisy phase gives 92% of time "in sequences" under both rules.
transcripts/cogno-2023/verifier-1-report.md:102:- **Sequence identification:** the fraction of sequence time spent on phase plateaus, and sequence and ISI statistics with plateaus removed.
transcripts/cogno-2023/verifier-2-report.md:69:c. **B5, plateaus.** The plateau variant changes the sequence statistics sharply (checks 10): 49% of time in sequences, 54.5% of ISIs at 0 s, and 58 onsets instead of 23. But onset-in-running, fig4b (immobility median), fig4c and edf2f were not rerun on those sequences. The "not reproduced" for onset-in-running rests on 15 onsets.
```

**Agent calls Bash**

```bash
cd transcripts/cogno-2023; sed -n 1,12p verifier-1-report.md; sed -n 55,110p verifier-1-report.md
```

```
**A. Outcomes**

46 claims are in `cogno-2023.yaml`. The notebooks test 43. None is marked blocked; edf8bc, edf9b and edf12 have no cell at all. Only 7 of the paper's 15 oscillatory MEC sessions are recovered, so every claim built on those 15 sessions is judged on 7.

| claim | outcome | reason |
|---|---|---|
| cells-and-sessions | partially_reproduced | Session counts match exactly (27/25/19; mec cell 16). Cells: 3,274 in 7 sessions, 420–501 per session, against 6,231 and 207–520. The 484-cell example count was matched by choosing the session that gives it (B2, B3). |
| fig1b-example-primary-frequency | not_reproduced | Session 01-30, reading (a): 73.8% below 0.01 Hz but only 4.5% in 0.006–0.008 Hz; reading (b): 55.4% (cell 34). Session 01-29 (probably the real example) also fails on the first fraction: 88% (a), 81% (b). |
| fig1-oscillatory-cells-calcium | not_reproduced | W = 20 s: 2,314 of 3,274 cells (70.7%) against 91%; scaled to 6,231 cells this is 4,404, outside 5,691 ± 569. The fraction falls with W, as required. Reading (b) was not run. |
| fig1-primary-frequency-below-0p1 | not_reproduced | No cell at 0.1 Hz or above. Per-session maxima are 0.023–0.033 Hz against 0.0324–0.0627 Hz; only 1 of 7 sessions is inside (cell 38). |
| fig1ef-neuropixels-oscillatory-units | not_reproduced | 711 of 1,517 units (47%) against 683 of 879 (78%). The unit count is far off (B4). In 104638 only 17.7% oscillate, with the median peak at the lowest frequency bin. |
| fig2b-pca-sequences | not_reproduced | Recorded 0.91 and temporal shuffles 0 both pass. Circular shuffles score 0.82–1.0 under all 5 seeds and both readings (cell 40); the criterion requires below 0.72. |

1. **[affects a conclusion]** mec cells 9, 11 and 40, `population_peak` / `score_from_hist` / `xcorr_peak_lags`: the session classification fails, and everything downstream runs on 7 of 15 sessions.
   - The score depends entirely on the author's per-window mean removal: without it every score is 0.
   - Circu
[... 46 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 -c "
import yaml;d=yaml.safe_load(open('attempts/cogno-2023-01.yaml'))
o=d['outcomes'];print(len(o),sum(1 for x in o if x.get('assumed')))
for v in d['verifications']:
  r=v['results'];print(len(r),sum(x['agrees'] for x in r),[ (x['claim'],x['outcome']) for x in r if not x['agrees']])
"; grep -n 'abstract\|^  source\|^- id' claims/cogno-2023.yaml | head -100
```

```
46 45
46 29 [('edf6f-duration-fixed-within-session', 'not_reproduced'), ('edf6g-duration-vs-cells', 'partially_reproduced'), ('fig1b-example-primary-frequency', 'not_reproduced'), ('fig1-primary-frequency-below-0p1', 'not_reproduced'), ('fig2b-pca-sequences', 'not_reproduced'), ('fig3b-locking-all', 'partially_reproduced'), ('edf7b-preferred-phases-cover', 'partially_reproduced'), ('edf7c-h-ratio', 'partially_reproduced'), ('edf7d-locking-relative-frequency', 'partially_reproduced'), ('edf7h-participation-not-frequency', 'partially_reproduced'), ('fig3fg-no-travelling-waves', 'partially_reproduced'), ('edf8a-session-anatomy', 'partially_reproduced'), ('edf8bc-local-phase-similarity', 'blocked'), ('edf9b-pi-plateau', 'blocked'), ('edf9gh-transitions', 'partially_reproduced'), ('edf9j-sequence-score', 'not_reproduced'), ('edf2d-speed-distribution', 'not_reproduced')]
46 44 [('fig1-oscillatory-cells-calcium', 'partially_reproduced'), ('fig1-primary-frequency-below-0p1', 'not_reproduced')]
1 1 []
125:- id: cells-and-sessions
130:  source: Methods, Oscillation score, paragraph 2; Extended Data Fig. 11i legend; Results, Ultraslow oscillations in MEC neurons, paragraph 1
161:- id: fig1b-example-primary-frequency
166:  source: Results, Ultraslow oscillations in MEC neurons, paragraph 1; Figure 1b-d
195:- id: fig1-oscillatory-cells-calcium
200:  source: Results, Ultraslow oscillations in MEC neurons, paragraph 1; Methods, Autocorrelations and spectral analysis of single-cell calcium activity, paragraphs 3 to 5; Extended Data Fig. 3
239:- id: fig1-primary-frequency-below-0p1
243:  source: Results, Ultraslow oscillations in MEC neurons, paragraph 1; Extended Data Fig. 3
264:- id: fig1ef-neuropixels-oscillatory-units
268:  source: Results, Ultraslow oscillations in MEC neurons, paragraph 2; Figure 1e,f
288:- id: fig2b-pca-sequences
293:  source: Results, Oscillatory sequences in MEC activity, paragraph 1; Figure 2a,b,d; Extended Data Fig. 4b,d
312:- id: edf4a-lag-vs-correlation
[... 79 more lines not kept]
```

**Agent calls Write**

```json
{
 "file_path": "docs/pilot-notes/cogno-2023-01.md",
 "content": "# cogno-2023, Gonzalo Cogno et al. 2023\n\nFourteen claims reproduced on the dataset, twelve partially and nineteen not\nreproduced; the one claim on data elsewhere, `edf12-model-template`, the model\nof Extended Data Fig. 12 in the paper's MATLAB code (`data: elsewhere`), is\ncounted apart and blocked as `other`, as MATLAB cannot be installed in the\nentry's environment and no Python translation was written. 45 of the 46\noutcomes rest on an assumption, most on the reading of the SNR used to select\ncells, on removing the mean of each Welch window (without it every oscillation\nscore is 0) and on the 7 sessions scored here as oscillatory, where the paper\nhas 15. The first verification round agreed with 29 of the 46 outcomes. The\nauthor took six of its changes (`edf6f`, `fig1b`, `fig2b`, `edf9j` and `edf2d`\nto not reproduced, and `edf8a` to not reproduced where the verifier had\npartially reproduced) and tested `edf8bc` and `edf9b`, which had no cell. They\nkept `fig3b`, `edf7b`, `edf7c`, `edf7d`, `edf9gh` and `edf6g` as reproduced\nand `fig3fg` as not reproduced, with the disagreements recorded. With the\nexample session changed to 2019-01-29, `edf7h` moved to reproduced and `fig3d`\nto partially reproduced, and running reading b moved\n`fig1-oscillatory-cells-calcium` to reproduced. The second round agreed with 44\noutcomes, held that `fig1-oscillatory-cells-calcium` met the criterion under\nno single reading, which the author kept as reproduced with the disagreement\nrecorded, and held that `fig1-primary-frequency-below-0p1` was not reproduced;\nthe author proposed that change, and a third round reviewed that one claim and\nagreed. It pins v1, the only published version. The paper, Gonzalo Cogno,\nObenhaus, Lautrup, Jacobsen, Clopath, Andersson, Donato, Moser and Moser,\n\"Minute-scale oscillatory sequences in medial entorhinal cortex\" (Nature 625,\n338-344), images MEC, parasubiculum (PaS) and visual cortex (VIS) with\ntwo-photon calcium imaging in head-fixed mice on a wheel in darkness, with two\nMEC Neuropixels sessions, and reports ultraslow single-cell oscillations below\n0.1 Hz, population activity organized into periodic sequences lasting tens of\nseconds to minutes in 15 of 27 MEC sessions, cells locked to the phase of the\nsequences, no travelling waves across the tissue, sequences that do not map\nposition, and no such sequences in PaS or VIS. The claims were written from the\nversion of record without its figures; the paper's code (commit 2326a4a) was\nread, but about 14 helper functions it calls are missing from the repository.\nThe oscillation scores of the 27 MEC sessions are not bimodal: 7 score 0.72 or\nmore, 8 score 0.27 or less and 12 lie between, and circularly shuffled matrices\nof the example session score 1.0 under every seed and both readings, so the\n7-session classification every claim on the oscillatory sessions rests on is\nuncertain. On those sessions, locking (2,774 of 3,274 cells, 84.7%), the\npreferred phases, the H ratio, the forward ensemble transitions and the\nsingle-cell oscillations under reading b reproduce; the sequence count, the\nISIs, the bin sizes, the per-session maximum frequencies and the\ntravelling-wave and anatomy claims do not, and preferred phases of nearby cells\nare more similar than in shuffles, unlike the paper. Both Neuropixels claims\nfail on a unit set the files do not identify (711 of 1,517 units oscillatory\nagainst 683 of 879). The behaviour claims are mostly partial, and onsets in\nrunning against immobility give a ratio below 1 under every rule. Round 1 found\nthat the example session had been chosen for its 484 cells under the author's\nown SNR reading, that the SNR selection kept cells with no noise point, that\nphase plateaus were not removed from sequences, that readings the claims file\nrequires were not run and that `edf8bc` and `edf9b` had no cell; in reply a\nchecks notebook added the SNR, score, plateau and reading b variants, and the\nco-activity reading of `edf11j` went to a reader in `questions/cogno-2023.yaml`.\nRound 2 found sentences the outputs did not support, which were corrected, and\nin reply the sequence claims were rerun on the 11 sessions oscillatory with\ncells without a noise point dropped, with no outcome changed. The author's\nfirst run took about 65 min (MEC 2,503 s, PaS and VIS 1,144 s, Neuropixels\n268 s), and three claims were at first blocked as not written within the five\nhours. In the first revision the full entry run failed in the new checks\nnotebook on a missing `d[\"fmax\"]`, which was fixed and that notebook run alone\n(27 min). At the end the run reached the two-hour limit of `entry.py all`\nduring the Neuropixels notebook, after the MEC (52 min), MEC checks (38 min) and\nPaS and VIS (21 min) notebooks, and the Neuropixels notebook was then run alone\nwithout error (14 min).\n\nThe dataset does not hold the paper's cell selection (the SNR of each ROI, or\nthe list of cells with SNR > 4), which sessions the paper classed as\noscillatory, or the paper's session numbers (its example is session 17 of\nmouse 60584; the dataset names sessions by date), so the selection was\nrecomputed under a reading of the Methods and the counts could not be matched\n(major): the 7 oscillatory sessions hold 3,274 cells against the paper's 6,231\nover 15, and the PaS and VIS cell counts (7,753 and 7,846, against 6,851 and\n6,037) are outside 10% too. The Neuropixels unit counts differ from the\npaper's (major): mouse 104638 has 487 good units where the paper used 469, and\nmouse 102335 has 1,030 units (361 good, 669 MUA) on its MEC probe and 499 on\nits CA1 probe, where the paper used 410; the units table has no contamination\nmetric, and no selection tried gives 469 or 410. The wheel tracking files hold\ncomputer timestamps only, with no imaging frame index or trigger, so tracking\nand imaging were aligned by their first samples; the correlation of population\nevent rate with speed peaks at 0.0 s in one session (60585 2019-01-29, r =\n-0.41), at -1.9 s in 60355 2018-07-31 and at -29.1 to 33.0 s in the other five,\nso a shared clock could not be shown (minor). The imaging frame rate and pixel\nsize are not in the Suite2p .npy files and were taken from the data descriptor\nand the Methods (30.95 Hz; 1.18 or 1.78 um per pixel), and two PaS sessions of\nmouse 59912 (2017-09-29, 2017-09-30) hold only the legacy Fall.mat (minor). The\nVIS sessions last 40 to 71 min, where the Methods say 30, 45 or 60 min\n(minor). Six questions are put to the paper's authors: how the SNR is defined\nand what a cell with no noise point gets, whether the mean is removed from each\nWelch window of the oscillation score, which sessions are the 15 oscillatory\nones and which date is session 17 of mouse 60584, whether the Gaussian width\nof one oscillation bin is the smoothing window or the SD, from what time the\nNeuropixels sorting windows are measured and which 469 and 410 units were\nused, and which points of sustained activity are disregarded in sequence\nidentification.\n\nThe author's points on the protocol: with 46 claims, three could not be\nwritten within five hours and the protocol names `too_large` only for\ncomputation, so `other` was used; it covers claims that depend on a blocked\nclaim but not on a not reproduced selection claim, and the 7 sessions found\nhere were used and stated in each outcome; it is silent on choosing a reading\nbecause it matches a reported number; it does not say how to compare expected\ncounts on a smaller set of sessions, which were compared as fractions; running\nevery heavy shuffle under five seeds did not fit the time, so extra seeds and\nepoch lengths of the single-cell test were run on the example session only;\nits clock check does not fit wheel speed, and event rate was cross-correlated\nwith speed instead; it says nothing about caching during development; and bold\nlabels removed from markdown cells after the run left the run stamp out of\ndate.\n"
}
```

```
File created successfully at: docs/pilot-notes/cogno-2023-01.md (file state is current in your context — no need to Read it back)
```

**Agent calls Write**

```json
{
 "file_path": "summaries/cogno-2023-01.md",
 "content": "The paper's central finding, minute-scale oscillatory sequences in medial entorhinal cortex, was not confirmed in this data. The oscillation score did not split sessions into two groups and scored circularly shuffled activity as oscillatory; only 7 of 27 sessions passed, under a cell selection recomputed because the dataset lacks the paper's. On those sessions, ultraslow single-cell oscillations and the locking of most cells to the sequence phase held up, as did single-cell oscillations in parasubiculum and visual cortex. The absence of travelling waves and the Neuropixels results did not reproduce, the latter on a unit set the files do not identify. Sequence statistics and the relation of sequences to behaviour held only in part.\n"
}
```

```
File created successfully at: summaries/cogno-2023-01.md (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "docs/pilot-notes/cogno-2023-01.md",
 "old_string": "The behaviour claims are mostly partial, and onsets in\nrunning against immobility give a ratio below 1 under every rule.",
 "new_string": "The Figure 4 claims on running, immobility and laps\nare partial, speed at sequence onset does not change as the paper says, the\nbehaviour description and speed distributions of Extended Data Fig. 2 are not\nreproduced, and onsets in running against immobility give a ratio below 1\nunder every rule."
}
```

```
The file docs/pilot-notes/cogno-2023-01.md has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd  wc -w summaries/cogno-2023-01.md docs/pilot-notes/cogno-2023-01.md docs/pilot-notes/a*.md; grep -c -P '—|rather|\*\*' summaries/cogno-2023-01.md docs/pilot-notes/cogno-2023-01.md; git status --short
```

```
114 summaries/cogno-2023-01.md
  1351 docs/pilot-notes/cogno-2023-01.md
  1134 docs/pilot-notes/adams-2017-01.md
  1230 docs/pilot-notes/aimon-2019-01.md
  1255 docs/pilot-notes/alasfour-2024-01.md
  1196 docs/pilot-notes/allen-2026-01.md
  1459 docs/pilot-notes/alonso-2020-01.md
   984 docs/pilot-notes/alvarez-estevez-2022-01.md
   392 docs/pilot-notes/amjad-2025-01.md
   860 docs/pilot-notes/amjad-2025-02.md
  1022 docs/pilot-notes/andreassen-2022-01.md
  1650 docs/pilot-notes/andrews-2024-01.md
  1204 docs/pilot-notes/arbabi-2023-02.md
  1519 docs/pilot-notes/armstrong-2026-01.md
  1181 docs/pilot-notes/arsenault-2019-01.md
  1130 docs/pilot-notes/asari-2009-01.md
  1312 docs/pilot-notes/asari-2009-02.md
  1767 docs/pilot-notes/ashworth-2025-01.md
  1340 docs/pilot-notes/athalye-2023-01.md
  1101 docs/pilot-notes/azcorra-2023-01.md
[... 16 more lines not kept]
```

**Agent**

I've written both files and nothing else; nothing is committed. The notes are 1,351 words, within the range of the five recent notes (1,134 to 1,459), and the summary is 114 words in five sentences. Two choices you may want to check:

- **Heading year:** I used "Gonzalo Cogno et al. 2023" to match the paper key and the README row. The claims file cites the paper as Nature 625 (2024), and the author's report says 2024.
- **No CatalystNeuro sentence:** the dataset is on EBRAINS, so it has no entry in `targets/dandisets.json`, and its `catalystneuro` field in `targets/ebrains.json` is empty.

**docs/pilot-notes/cogno-2023-01.md**

# cogno-2023, Gonzalo Cogno et al. 2023

Fourteen claims reproduced on the dataset, twelve partially and nineteen not reproduced; the one claim on data elsewhere, `edf12-model-template`, the model of Extended Data Fig. 12 in the paper's MATLAB code (`data: elsewhere`), is counted apart and blocked as `other`, as MATLAB cannot be installed in the entry's environment and no Python translation was written. 45 of the 46 outcomes rest on an assumption, most on the reading of the SNR used to select cells, on removing the mean of each Welch window (without it every oscillation score is 0) and on the 7 sessions scored here as oscillatory, where the paper has 15. The first verification round agreed with 29 of the 46 outcomes. The author took six of its changes (`edf6f`, `fig1b`, `fig2b`, `edf9j` and `edf2d` to not reproduced, and `edf8a` to not reproduced where the verifier had partially reproduced) and tested `edf8bc` and `edf9b`, which had no cell. They kept `fig3b`, `edf7b`, `edf7c`, `edf7d`, `edf9gh` and `edf6g` as reproduced and `fig3fg` as not reproduced, with the disagreements recorded. With the example session changed to 2019-01-29, `edf7h` moved to reproduced and `fig3d` to partially reproduced, and running reading b moved `fig1-oscillatory-cells-calcium` to reproduced. The second round agreed with 44 outcomes, held that `fig1-oscillatory-cells-calcium` met the criterion under no single reading, which the author kept as reproduced with the disagreement recorded, and held that `fig1-primary-frequency-below-0p1` was not reproduced; the author proposed that change, and a third round reviewed that one claim and agreed. It pins v1, the only published version. The paper, Gonzalo Cogno, Obenhaus, Lautrup, Jacobsen, Clopath, Andersson, Donato, Moser and Moser, "Minute-scale oscillatory sequences in medial entorhinal cortex" (Nature 625, 338-344), images MEC, parasubiculum (PaS) and visual cortex (VIS) with two-photon calcium imaging in head-fixed mice on a wheel in darkness, with two MEC Neuropixels sessions, and reports ultraslow single-cell oscillations below 0.1 Hz, population activity organized into periodic sequences lasting tens of seconds to minutes in 15 of 27 MEC sessions, cells locked to the phase of the sequences, no travelling waves across the tissue, sequences that do not map position, and no such sequences in PaS or VIS. The claims were written from the version of record without its figures; the paper's code (commit 2326a4a) was read, but about 14 helper functions it calls are missing from the repository. The oscillation scores of the 27 MEC sessions are not bimodal: 7 score 0.72 or more, 8 score 0.27 or less and 12 lie between, and circularly shuffled matrices of the example session score 1.0 under every seed and both readings, so the 7-session classification every claim on the oscillatory sessions rests on is uncertain. On those sessions, locking (2,774 of 3,274 cells, 84.7%), the preferred phases, the H ratio, the forward ensemble transitions and the single-cell oscillations under reading b reproduce; the sequence count, the ISIs, the bin sizes, the per-session maximum frequencies and the travelling-wave and anatomy claims do not, and preferred phases of nearby cells are more similar than in shuffles, unlike the paper. Both Neuropixels claims fail on a unit set the files do not identify (711 of 1,517 units oscillatory against 683 of 879). The Figure 4 claims on running, immobility and laps are partial, speed at sequence onset does not change as the paper says, the behaviour description and speed distributions of Extended Data Fig. 2 are not reproduced, and onsets in running against immobility give a ratio below 1 under every rule. Round 1 found that the example session had been chosen for its 484 cells under the author's own SNR reading, that the SNR selection kept cells with no noise point, that phase plateaus were not removed from sequences, that readings the claims file requires were not run and that `edf8bc` and `edf9b` had no cell; in reply a checks notebook added the SNR, score, plateau and reading b variants, and the co-activity reading of `edf11j` went to a reader in `questions/cogno-2023.yaml`. Round 2 found sentences the outputs did not support, which were corrected, and in reply the sequence claims were rerun on the 11 sessions oscillatory with cells without a noise point dropped, with no outcome changed. The author's first run took about 65 min (MEC 2,503 s, PaS and VIS 1,144 s, Neuropixels 268 s), and three claims were at first blocked as not written within the five hours. In the first revision the full entry run failed in the new checks notebook on a missing `d["fmax"]`, which was fixed and that notebook run alone (27 min). At the end the run reached the two-hour limit of `entry.py all` during the Neuropixels notebook, after the MEC (52 min), MEC checks (38 min) and PaS and VIS (21 min) notebooks, and the Neuropixels notebook was then run alone without error (14 min).

The dataset does not hold the paper's cell selection (the SNR of each ROI, or the list of cells with SNR > 4), which sessions the paper classed as oscillatory, or the paper's session numbers (its example is session 17 of mouse 60584; the dataset names sessions by date), so the selection was recomputed under a reading of the Methods and the counts could not be matched (major): the 7 oscillatory sessions hold 3,274 cells against the paper's 6,231 over 15, and the PaS and VIS cell counts (7,753 and 7,846, against 6,851 and 6,037) are outside 10% too. The Neuropixels unit counts differ from the paper's (major): mouse 104638 has 487 good units where the paper used 469, and mouse 102335 has 1,030 units (361 good, 669 MUA) on its MEC probe and 499 on its CA1 probe, where the paper used 410; the units table has no contamination metric, and no selection tried gives 469 or 410. The wheel tracking files hold computer timestamps only, with no imaging frame index or trigger, so tracking and imaging were aligned by their first samples; the correlation of population event rate with speed peaks at 0.0 s in one session (60585 2019-01-29, r = -0.41), at -1.9 s in 60355 2018-07-31 and at -29.1 to 33.0 s in the other five, so a shared clock could not be shown (minor). The imaging frame rate and pixel size are not in the Suite2p .npy files and were taken from the data descriptor and the Methods (30.95 Hz; 1.18 or 1.78 um per pixel), and two PaS sessions of mouse 59912 (2017-09-29, 2017-09-30) hold only the legacy Fall.mat (minor). The VIS sessions last 40 to 71 min, where the Methods say 30, 45 or 60 min (minor). Six questions are put to the paper's authors: how the SNR is defined and what a cell with no noise point gets, whether the mean is removed from each Welch window of the oscillation score, which sessions are the 15 oscillatory ones and which date is session 17 of mouse 60584, whether the Gaussian width of one oscillation bin is the smoothing window or the SD, from what time the Neuropixels sorting windows are measured and which 469 and 410 units were used, and which points of sustained activity are disregarded in sequence identification.

The author's points on the protocol: with 46 claims, three could not be written within five hours and the protocol names `too_large` only for computation, so `other` was used; it covers claims that depend on a blocked claim but not on a not reproduced selection claim, and the 7 sessions found here were used and stated in each outcome; it is silent on choosing a reading because it matches a reported number; it does not say how to compare expected counts on a smaller set of sessions, which were compared as fractions; running every heavy shuffle under five seeds did not fit the time, so extra seeds and epoch lengths of the single-cell test were run on the example session only; its clock check does not fit wheel speed, and event rate was cross-correlated with speed instead; it says nothing about caching during development; and bold labels removed from markdown cells after the run left the run stamp out of date.

**summaries/cogno-2023-01.md**

The paper's central finding, minute-scale oscillatory sequences in medial entorhinal cortex, was not confirmed in this data. The oscillation score did not split sessions into two groups and scored circularly shuffled activity as oscillatory; only 7 of 27 sessions passed, under a cell selection recomputed because the dataset lacks the paper's. On those sessions, ultraslow single-cell oscillations and the locking of most cells to the sequence phase held up, as did single-cell oscillations in parasubiculum and visual cortex. The absence of travelling waves and the Neuropixels results did not reproduce, the latter on a unit set the files do not identify. Sequence statistics and the relation of sequences to behaviour held only in part.

## End of run

16 turns, 2 minutes, $1.32 at API prices, result: success.
