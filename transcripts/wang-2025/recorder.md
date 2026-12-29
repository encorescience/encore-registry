# wang-2025 · recorder · run 49155354572

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5; python tools/readme_row.py wang-2025; ls transcripts/wang-2025/; ls docs/pilot-notes | head -50; ls summaries | head
```

```
docs/pilot-notes/adams-2017-01.md
docs/pilot-notes/alasfour-2024-01.md
docs/pilot-notes/allen-2026-01.md
docs/pilot-notes/alonso-2020-01.md
docs/pilot-notes/alvarez-estevez-2022-01.md
| [000363](https://dandiarchive.org/dandiset/000363) | [Wang et al. 2025](https://doi.org/10.1038/s41593-025-02114-x) | 1 | 1 | 0 | 27 | [`wang-2025`](entries/wang-2025) |
attempt-01
author-report.md
author-revise-1-report.md
author-revise-1.md
author-revise-2-report.md
author-revise-2.md
author.md
reconcile-report.md
reconcile.md
verifier-1-report.md
verifier-1.md
verifier-2-report.md
verifier-2.md
adams-2017-01.md
[... 59 more lines not kept]
```

**Agent calls Bash**

```bash
cd  for f in adams-2017-01 alasfour-2024-01 allen-2026-01 alonso-2020-01 alvarez-estevez-2022-01 knierim-2000-02; do echo "== $f"; cat docs/pilot-notes/$f.md; done; ls docs/pilot-notes | grep wang; grep -n "^|" README.md | head -3; cat summaries/README.md | head -30
```

```
<persisted-output>
Output too large (37.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f11b2493-7d3d-4e0b-b8d0-4989bef166f2/tool-results/bbo38ckiu.txt

Preview (first 2KB):
== adams-2017-01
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
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f11b2493-7d3d-4e0b-b8d0-4989bef166f2/tool-results/bbo38ckiu.txt"
}
```

```
1	== adams-2017-01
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
cd  cat docs/pilot-notes/wang-2025-01.md; cat summaries/wang-2025-01.md 2>/dev/null; echo ====; cat attempts/wang-2025-02.yaml; echo ====; python -c "
import json;d=json.load(open('targets/dandisets.json'));
import sys
items=d if isinstance(d,list) else d.get('dandisets',d)
for x in (items if isinstance(items,list) else items.values()):
  if '000363' in json.dumps(x)[:300]: print(json.dumps(x,indent=1))
"
```

```
<persisted-output>
Output too large (135KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f11b2493-7d3d-4e0b-b8d0-4989bef166f2/tool-results/blfitabrx.txt

Preview (first 2KB):
# wang-2025, Wang et al. 2025

One claim reproduced, one partially, none not reproduced and 27 blocked, all
for missing data, plus one claim linking the dandiset to the authors' Zenodo
deposit, reproduced (all 16 areas of the deposit's area grouping are among the
dataset's annotations, and all 106 sessions of its Fig. 6 and 7 file match a
dataset session). The first verification round agreed with the link claim and
with `fig6e-marker-clustering`, would have given `data-scale` partially
reproduced, and gave `data_missing` in place of `too_large` as the block
reason; the author recounted the structures and changed the block reason on 27
claims, the second round agreed with all 30 outcomes, and nothing was proposed
after it, so there was no third round. The attempt pins 0.230822.0128, the
version the paper cites. The paper, Wang, Kurgyis, Chen et al., "Brain-wide
analysis reveals movement encoding structured across and within brain areas"
(Nature Neuroscience), predicts the activity of neurons recorded on Neuropixels
probes across the mouse brain from orofacial video, by tracked markers, a
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat docs/pilot-notes/wang-2025-01.md; echo ====S; cat summaries/wang-2025-01.md; echo; echo ====A; wc -c attempts/wang-2025-02.yaml claims/wang-2025.yaml transcripts/wang-2025/*.md; grep -n '"000363"' -A15 targets/dandisets.json | head -40
```

```
# wang-2025, Wang et al. 2025

One claim reproduced, one partially, none not reproduced and 27 blocked, all
for missing data, plus one claim linking the dandiset to the authors' Zenodo
deposit, reproduced (all 16 areas of the deposit's area grouping are among the
dataset's annotations, and all 106 sessions of its Fig. 6 and 7 file match a
dataset session). The first verification round agreed with the link claim and
with `fig6e-marker-clustering`, would have given `data-scale` partially
reproduced, and gave `data_missing` in place of `too_large` as the block
reason; the author recounted the structures and changed the block reason on 27
claims, the second round agreed with all 30 outcomes, and nothing was proposed
after it, so there was no third round. The attempt pins 0.230822.0128, the
version the paper cites. The paper, Wang, Kurgyis, Chen et al., "Brain-wide
analysis reveals movement encoding structured across and within brain areas"
(Nature Neuroscience), predicts the activity of neurons recorded on Neuropixels
probes across the mouse brain from orofacial video, by tracked markers, a
16-dimensional autoencoder embedding and end-to-end networks, and reports that
the variance explained is highest in medulla and lowest in thalamus, changes
smoothly within thalamus, leads or follows movement by area and by depth in
ALM, and that choice can be decoded from uninstructed movements in a way
[... 86 more lines not kept]
```

**Agent**

Read the existing notes for attempt 01; now reading the reports for attempt 02.

**Agent calls Bash**

```bash
cd transcripts/wang-2025; for f in author-report.md verifier-1-report.md author-revise-1-report.md verifier-2-report.md author-revise-2-report.md reconcile-report.md; do echo "=== $f"; cat $f; done; ls -la --time-style=full-iso *.md | awk '{print $7, $9}'
```

```
<persisted-output>
Output too large (33.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f11b2493-7d3d-4e0b-b8d0-4989bef166f2/tool-results/b2nu2ruho.txt

Preview (first 2KB):
=== author-report.md
I finished steps 1 to 6. Of the 30 claims, 3 were tested and 27 are blocked because the video they need is not in the archive for most of the paper's sessions. The entry is at `entries/wang-2025`, the record at `attempts/wang-2025-02.yaml`, and the verifier's package was built with `handover`. `tools/entry.py all` passed with 0 check errors and the notebook ran in 34 min. I did not verify my own work, and nothing is committed.

## 1. Outcomes

| Claim | Outcome |
|---|---|
| link-authors-deposit | reproduced |
| data-scale | reproduced, resting on an assumption |
| fig6e-marker-clustering | partially reproduced (not seed-sensitive) |
| The other 27 claims (Fig. 2 to Fig. 7, Extended Data, Supplementary) | blocked, `data_missing` |

- **link-authors-deposit:** all 16 area groups of the authors' Zenodo deposit are found in the dataset, and all 106 of its session names match one dataset file each.
- **data-scale:** the paper's 106 sessions hold 90,324 units with `unit_quality` "good" (52,649 above 2 Hz), in 16 area groups. Counting `classification` "good" units instead gives 42,259, below 50,000.
- **fig6e-marker-clustering:** the mouse clustering score (Calinski-Harabasz) is 9.94 against a shuffle null of 1.04 (p < 0.001), and both kinds of mice occur (4 favour the nose, 6 the jaw). The score stays below the paper's 12.57 ± 1.26 under every reading and seed (6.34 to 10.84).
- **The 27 blocked claims** all need the autoencoder embedding or end-to-end networks of the raw video. The notes also give the `too_large` estimate for the sessions that do have video.
[... 8 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f11b2493-7d3d-4e0b-b8d0-4989bef166f2/tool-results/b2nu2ruho.txt"
}
```

```
1	=== author-report.md
2	I finished steps 1 to 6. Of the 30 claims, 3 were tested and 27 are blocked because the video they need is not in the archive for most of the paper's sessions. The entry is at `entries/wang-2025`, the record at `attempts/wang-2025-02.yaml`, and the verifier's package was built with `handover`. `tools/entry.py all` passed with 0 check errors and the notebook ran in 34 min. I did not verify my own work, and nothing is committed.
3	
4	## 1. Outcomes
5	
6	| Claim | Outcome |
7	|---|---|
8	| link-authors-deposit | reproduced |
9	| data-scale | reproduced, resting on an assumption |
10	| fig6e-marker-clustering | partially reproduced (not seed-sensitive) |
11	| The other 27 claims (Fig. 2 to Fig. 7, Extended Data, Supplementary) | blocked, `data_missing` |
12	
13	- **link-authors-deposit:** all 16 area groups of the authors' Zenodo deposit are found in the dataset, and all 106 of its session names match one dataset file each.
14	- **data-scale:** the paper's 106 sessions hold 90,324 units with `unit_quality` "good" (52,649 above 2 Hz), in 16 area groups. Counting `classification` "good" units instead gives 42,259, below 50,000.
15	- **fig6e-marker-clustering:** the mouse clustering score (Calinski-Harabasz) is 9.94 against a shuffle null of 1.04 (p < 0.001), and both kinds of mice occur (4 favour the nose, 6 the jaw). The score stays below the paper's 12.57 ± 1.26 under every reading and seed (6.34 to 10.84).
16	- **The 27 blocked claims** all need the autoencoder embedding or end-to-end networks of the raw video. The notes also give the `too_large` estimate for the sessions that do have video.
17	
18	## 2. The dataset, assumptions and questions
19	
20	**Version.** I pinned 0.230822.0128, the version the paper cites. It holds units, trials and the DeepLabCut jaw, nose and tongue tracking for 174 sessions from 28 mice, but no video.
[... 270 more lines not kept]
```

**Agent**

Now the attempt record itself.

**Agent calls Bash**

```bash
cd  grep -n '^[a-z_]*:' attempts/wang-2025-02.yaml; grep -n '^  - \(id\|claim\): ' attempts/wang-2025-02.yaml | head -80
```

```
1:schema_version: 3
2:id: wang-2025-02
3:datasets:
9:paper: doi:10.1038/s41593-025-02114-x
10:date: '2026-12-13'
11:entry: wang-2025
12:provenance:
23:inputs:
36:outcomes:
557:findings:
683:verifications:
1431:reconciliation:
691:  - claim: link-authors-deposit
699:  - claim: data-scale
710:  - claim: fig6e-marker-clustering
727:  - claim: fig2b-medulla-vs-midbrain
737:  - claim: fig2b-area-ordering
747:  - claim: edfig3-epochs
757:  - claim: fig2e-method-improvement
767:  - claim: fig2-ordering-across-methods
[... 52 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/wang-2025-02.yaml",
 "limit": 230
}
```

```
1	schema_version: 3
2	id: wang-2025-02
3	datasets:
4	- archive: dandi
5	  id: '000363'
6	  version: 0.230822.0128
7	  doi: 10.48324/dandi.000363/0.230822.0128
8	  relation: reuses
9	paper: doi:10.1038/s41593-025-02114-x
10	date: '2026-12-13'
11	entry: wang-2025
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-5
19	    protocol: pilot-20
20	  runner:
[... 210 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/wang-2025-02.yaml",
 "offset": 530,
 "limit": 200
}
```

```
530	  blocked_by: data_missing
531	  notes: Depends on fig7d-alm-midbrain-vs-medulla, which is blocked for the same reason. Needs the embedding-based single-trial
532	    choice prediction. It also subtracts the embedding-predicted activity. The pinned version 0.230822.0128 holds no video,
533	    and the newest version 0.231012.2129 holds video for 34 of the paper's 106 sessions; the other 72, from 13 mice, have
534	    video in no version (cell finding-video-missing). The authors' go-cue aligned embeddings are in a Google Drive folder
535	    linked from their code's README. It is public (cell embeddings-available lists 50 session files on its first page) but
536	    has no DOI or version, so it is not pinned and cannot be used as an input (protocol, author step 1.4, "Data from elsewhere
537	    may be used only when the claims file says the paper relies on it, it is public, and it is pinned"). The pinned Zenodo
538	    deposit holds session_latents.pkl, which holds 16 arrays of 120 by 112 for each of 106 sessions (1,696 arrays, all of
539	    that shape; cell embeddings-available), spatial maps, not per-trial embeddings. For the 34 sessions with video, reading
540	    30 frames of one session in the executed run took 16.9 ms per frame, so streaming its 680,502 frames once would take about
541	    3.2 h, and about 108 h for the 34 sessions, before an autoencoder is trained (cell too-large-video), so the subset with
542	    video is also too large to test here.
543	- claim: supp-session-independent-autoencoder
544	  outcome: blocked
545	  blocked_by: data_missing
546	  notes: Depends on fig2e-method-improvement, which is blocked for the same reason. Needs the raw video of 40 training and
547	    60 held-out sessions to train a shared encoder. The pinned version 0.230822.0128 holds no video, and the newest version
548	    0.231012.2129 holds video for 34 of the paper's 106 sessions; the other 72, from 13 mice, have video in no version (cell
549	    finding-video-mis
[... 180 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/wang-2025-02.yaml",
 "offset": 1425
}
```

```
1425	    response: 'Outcome kept. Author step 1.4 reads "Data from elsewhere may be used only when the claims file says the paper
1426	      relies on it, it is public, and it is pinned: a DOI, or a repository at a commit"; cell embeddings-available now prints
1427	      it, and the notes quote it. The notes now give the timing as the executed run prints it (16.9 ms per frame, about 3.2
1428	      h for the session, about 108 h for the 34; the rate differs from run to run, 26.6 ms in the run the verifier read),
1429	      and cell embeddings-available now prints the shapes of session_latents.pkl over all 106 sessions (1,696 arrays of 120
1430	      by 112), which the notes cite.'
1431	reconciliation:
1432	  earlier: wang-2025-01
1433	  date: '2026-12-13'
1434	  blind: true
1435	  findings:
1436	  - finding: 1
1437	    status: still_present
1438	    now: 8
1439	    note: The five sessions of SC011 and SC022 still hold 934 to 946 frames per trial video against 1864 to 1886 in the
1440	      other eight of the two mice, and the tongue is visible at 6.3 to 13.2% of lick events as deposited and 99.95 to 100%
1441	      with the timestamps stretched by 2 (earlier_findings.ipynb, cell earlier-finding-1). The clock check of wang-2025-02
1442	      covered only the authors' 106 sessions, which include none of the five.
1443	  - finding: 2
1444	    status: still_present
[... 48 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/wang-2025-02.yaml",
 "offset": 960,
 "limit": 66
}
```

```
960	      in any version.'
961	    response: 'Outcome kept; the notes give the timing of the new run (5.0 h for one session, about 170 h for the 34). The
962	      notebook''s table now gives the archive-level reason, data_missing (point 11). A new cell (embeddings-available) fetches
963	      the authors'' Google Drive folder: it is reachable and lists session files, but it has no DOI or version, so the protocol
964	      does not allow it as an input (author step 1.4), and the claim stays blocked. The same cell shows what session_latents.pkl
965	      holds, which the notes had cited from preparation only.'
966	- date: '2026-12-13'
967	  kind: agent
968	  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
969	  reviewed: The second executed notebook in full, with its conclusions and summary, the helper module, the claims file and
970	    the attempt record, with the paper's full text. Its report is transcripts/wang-2025/verifier-2-report.md. No finding is
971	    rated critical, so none was reviewed as one; the verifier would rate none critical and agreed with the rating of finding
972	    4, noting that its cell shows only the empty descriptions (the statement now names cell authors-trials for the rest).
973	  results:
974	  - claim: link-authors-deposit
975	    agrees: true
976	    outcome: reproduced
977	    reason: Cell 13 shows 16 of 16 areas found and 162 of 623 names matched. Cell 14 shows 106 of 106 sessions matched, 106
978	      distinct files, and every one of the 101 days with as many files as named sessions. No assumption is involved.
979	    response: Outcome kept; nothing was asked.
[... 46 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -c "agrees: true" attempts/wang-2025-02.yaml; grep -c "agrees: false" attempts/wang-2025-02.yaml; head -60 claims/wang-2025.yaml; grep -n "^  - id:\|^- id:" claims/wang-2025.yaml | head -40; grep -n -B2 -A12 '"000363"' targets/dandisets.json | grep -i -A2 "catalyst\|title\|id" | head; cat questions/wang-2025.yaml 2>/dev/null | head -30
```

```
60
0
# Claims for Wang, Kurgyis, Chen, Kang, Chen, Liu, Liu, Svoboda, Li & Druckmann (2025), "Brain-wide
# analysis reveals movement encoding structured across and within brain areas", Nature Neuroscience,
# doi:10.1038/s41593-025-02114-x, on dandiset 000363 (Mesoscale Activity Map Dataset), which the
# paper reuses.
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-11-20,
# protocol as stated in docs/protocol.md (pilot-18).
#
# Text read. The version of record (published 18 November 2025, open access), full text from the
# publisher's page: main text, figure legends, Methods, Extended Data Figs. 1 to 10 legends. The
# Supplementary Information PDF (41593_2025_2114_MOESM1_ESM.pdf; Supplementary Discussion on the
# session-independent autoencoder, Supplementary Table 1 on thalamic nuclei, Supplementary Figs. 1
# and 2) was read from its extracted text in the same file. The Reporting Summary and the three
# Supplementary Videos were not read; no claim rests on them. Figures were not opened; every
# number used below is printed in the text or a legend.
#
# Code read. github.com/druckmann-lab/MapVideoAnalysis at commit 7d27624 (7d276243db16db5af6da68a48de7720ef77007c2),
# the repository the paper links (Zenodo doi:10.5281/zenodo.16740762). It holds the package
# VideoAnalysisUtils (ridge prediction and explained variance, functions_for_r2.py; single-neuron
[... 89 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
def walk(x):
    if isinstance(x,dict):
        if any(str(v)=='000363' for v in x.values()): print(json.dumps(x,indent=1)[:1500]); return
        for v in x.values(): walk(v)
    elif isinstance(x,list):
        for v in x: walk(v)
walk(d)
E
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
cd  grep -n "000363" targets/dandisets.json | head; head -c 600 targets/dandisets.json
```

```
{
 "schema_version": 1,
 "generated": "2026-12-08T09:25:19+00:00",
 "source": "https://api.dandiarchive.org/api",
 "counts": {
  "public_dandisets": 691,
  "with_a_paper": 374,
  "with_a_published_version": 325,
  "papers": 387,
  "converted_by_catalystneuro": 52
 },
 "targets": [
  {
   "dandiset": "000003",
   "name": "Physiological Properties and Behavioral Correlates of Hippocampal Granule Cells and Mossy Cells",
   "published_version": "0.261122.2143",
   "asset_count": 101,
   "size_gb": 1887.65,
   "data_standards": [
    "Neurodata Without Borders (NWB)"
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n "363\|wang-2025\|s41593-025-02114" targets/dandisets.json | head; git log --oneline -3 -- targets/dandisets.json; grep -rn "000363" targets/ | head
```

```
5778:     "doi": "10.1101/2024.07.15.603630v1",
7077:   "dandiset": "001363",
9108:     "doi": "10.1101/2023.05.25.542363",
b767883 Merge main into attempt/wang-2025
targets/reuse_datasets.json:79:   "dandiset": "000363",
targets/contributors.yaml:4526:  dandi:000363:
targets/reuse.yaml:117:  dataset: dandi:000363
targets/reuse.yaml:119:  evidence: The data used for this study are publicly available via the DANDI archive at https://doi.org/10.48324/dandi.000363/0.230822.0128
targets/reuse.yaml:201:  dataset: dandi:000363
targets/reuse.yaml:203:  evidence: We reanalyzed the Mesoscale Activity Map dataset (DANDI 000363, version 0.231012.2129).
targets/reuse.yaml:341:  dataset: dandi:000363
targets/reuse.yaml:343:  evidence: 'We used publicly available data (MAP: https://dandiarchive.org/dandiset/000363 ) consisting of Neuropixels
```

**Agent**

000363 has no entry in `targets/dandisets.json` (it only appears in the reuse lists), so there's no `catalystneuro` field to report. Next I'm checking how other repeat attempts word their headings.

**Agent calls Bash**

```bash
cd  for f in docs/pilot-notes/*-0[2-9].md; do head -1 $f; done; grep -n "^| Dandiset\|^|---" README.md | head -3; grep -n "reconcil\|earlier attempt" docs/pilot-notes/*-02.md | head -10
```

```
# amjad-2025, Amjad et al. 2025, second attempt
# arbabi-2023, Arbabi et al. 2023, second attempt
# asari-2009, Asari et al. 2009, second attempt
# boran-2022, Boran et al. 2022, again (blind repeat of boran-2022-01)
# calvigioni-2023, Calvigioni et al. 2023, second attempt
# 001933 again, Chen et al. 2026, under pilot-7 (2026-10-15)
# choi-2025, Choi et al. 2025, second attempt
# 000138, Churchland et al. 2010
# 000139, Churchland et al. 2010
# 000140, Churchland et al. 2010
# churchland-2012, Churchland et al. 2012, second attempt
# dard-2022, Dard et al. 2022, second attempt
# 000006, Economo et al. 2018, second attempt
# even-chen-2019, Even-Chen et al. 2019, third attempt
# findley-2021, Findley et al. 2021, second attempt
# 001785, Fujimoto et al. 2026
# crcns-pfc-2, Fujisawa et al. 2008
# fujisawa-2008, Fujisawa et al. 2008, third attempt
# gable-2026, Gable et al. 2026, second attempt
# gao-2018, Gao et al. 2018, second attempt
[... 92 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 50,70p docs/pilot-notes/arbabi-2023-02.md
```

```
wrong days and that the example scores did not match the text; in reply these
were shown or explained, the access-resistance variant was run, and the 18
files of DANDI:000209 from shared donors were checked against DANDI:000023.
Round 2 found sentences the outputs did not support, among them that every
cell has a positive input resistance (306 of 307 human and 4,172 of 4,175
mouse cells do), the run times and the cause of the human variance partition
gap, which were corrected. The reconciliation with `arbabi-2023-01` was blind
and found all seven earlier findings still present; three outcomes,
`fig2f-gouwens-variance-partition`, `fig4g-gouwens-mixed-models` and
`fig4g-gouwens-fi-slope-trend`, went from blocked to reproduced, which it
traces to runtime estimates in the earlier attempt that were not divided by
its workers, with medium confidence since the earlier notebooks could not be
read. It added `earlier_findings.ipynb` to check two earlier findings on the
code. The author's final run took 16 minutes, after a preparatory extraction
of all 4,435 mouse files that took 76 minutes; the new mouse models notebook
took 30.8 min in the run round 2 read and 42.4 min in the last.

The paper names DANDI:000209 as the source of its human traces, but none of
its 278 scored human cells, and none of the 318 cells of the Allen metadata
sheet its code reads, is a file of DANDI:000209 version 0.230522.1918, as the
[... 1 more lines not kept]
```

**Agent**

I have what I need from the sources. Writing the notes and summary now.

**Agent calls Write**

```json
{
 "file_path": "docs/pilot-notes/wang-2025-02.md",
 "content": "# wang-2025, Wang et al. 2025, second attempt\n\nOne claim reproduced, one partially, none not reproduced and 27 blocked, all\nfor missing data, plus the link claim `link-authors-deposit`, reproduced (all\n16 areas of the authors' Zenodo deposit have a name among the dataset's\nannotations, and all 106 session names of its Figs. 6 and 7 file match one\ndataset file each). `data-scale` and `fig6e-marker-clustering` rest on\nassumptions. The first verification round agreed with all 30 outcomes but\nraised problems that bore on them; no outcome changed, and the second round\nagreed with all 30. Nothing was proposed after it, so there was no third\nround. It pins 0.230822.0128, the version the paper cites, and reads the\nnewest version, 0.231012.2129, only to list and time its video. The paper,\nWang, Kurgyis, Chen et al., \"Brain-wide analysis reveals movement encoding\nstructured across and within brain areas\" (Nature Neuroscience), predicts the\nactivity of neurons recorded on Neuropixels probes across the mouse brain\nfrom side-view orofacial video, by DeepLabCut markers, a 16-dimensional\nautoencoder embedding and end-to-end networks, and reports that the variance\nexplained is highest in medulla and lowest in thalamus, varies within\nthalamus, leads or follows movement by area and by depth in ALM, and that\nchoice can be decoded from uninstructed movements in a way specific to each\nmouse. The claims were written from the version of record and its\nSupplementary Information and from the paper's code at commit 7d27624; the\ndeep-network repository could not be fetched, and the code of the Fig. 6\nchoice decoder is in neither repository. `data-scale` reproduces with 90,324\nunits with `unit_quality` good over the paper's 106 sessions (52,649 above 2\nHz), in 13 Allen major divisions with ALM apart; with `classification` good\nthe same sessions hold 42,259, below 50,000, and read literally the sessions\nwith video (the 71 of the newest version) give 11 divisions, so the claim\nrests on the label and on taking the paper's 106 sessions, which is asked of a\nreader in `questions/wang-2025.yaml`. `fig6e-marker-clustering` is partial:\non the authors' trial set and with the session AUC as the mean of the fold\nAUCs, the claims file's readings (a) and (b) give Calinski-Harabasz scores of\n7.80 and 9.04 against 12.57 +/- 1.257, below the tolerance under all five\nseeds, while p < 0.001 and both nose and jaw mice hold in every run; with the\npooled out-of-fold AUC, reading (a) gives 13.68 and is inside under 4 of 5\nseeds, and 8 of the 28 runs meet the whole criterion, so the outcome rests on\nthe choice of session AUC. The marker half of\n`fig6-marker-vs-embedding-decoding` gives a response-epoch AUC of 0.772 +/-\n0.007 against the paper's 0.88, and the claim stays blocked for its embedding\nhalf. The other claims need the embedding or the end-to-end networks; the\nauthors' embeddings are in a Google Drive folder that is public but has no DOI\nor version, so author step 1.4 rules them out, and the deposit's\n`session_latents.pkl` holds spatial maps, not per-trial embeddings. Round 1\nfound that the Drive embeddings were never tried, that the marker features\nmay not match the paper's one value per marker, that the dataset keeps more\ntrials than the authors' trial groups, and that the marker half of\n`fig6-marker-vs-embedding-decoding` could be run; in reply the Drive folder\nwas checked, the authors' trial selection was reconstructed from the deposit\n(auto_water trials kept, the 1.2 s delay only, the first 10 trials left out,\nmatching the deposit's left and right trial counts in 97 of 106 sessions), the\ny-only reading and the marker half were run, and the decoder was checked\nagainst scikit-learn and at chance before the sample epoch (0.506 jaw, 0.501\nnose). The y-only reading gave 16.72 and was first adopted; round 2 found that\nneither it nor the fold-mean AUC is among the claims file's readings and that\none of those readings meets the whole criterion, and asked that `measured`\nrecord 13 divisions, that the session reading be called a reinterpretation,\nand that sentences the outputs did not support (the run time, an\n`auc_delay_data_new.pickle` that no cell opened, the annotated unit count) be\ncorrected; in reply readings (a) and (b) decide the outcome, y alone became a\nvariant, a 33 ms bin variant was added (7.34 and 8.52), `seed_sensitive` was\nremoved and the text was corrected. The reconciliation with `wang-2025-01` was\nblind and found all eight earlier findings still present and no outcome\nchanged; it added `earlier_findings.ipynb` to check them, as this attempt had\nread the tracking only for the authors' 106 sessions and missed earlier\nfindings 1 to 3. The author's session ran from 07:45 to 10:39 UTC; the\nnotebook took about 34 min at first, 25 of them decoding markers on 4\nprocesses, with peak memory 0.9 GB, about 52 min after round 1 and 41.4 min at\nthe end, and in the reconciliation's run 2325 s, with 1022 s for\n`earlier_findings.ipynb`. One run of `entry.py` failed from the analysis venv,\nwhich lacked `yaml`, and passed with the system Python.\n\nThe version the paper cites holds no video (major); the newest version adds\nit for 71 of the 174 sessions and for 34 of the paper's 106, and the other\n72, from 13 mice (SC043 to SC067), have video in no version. Reading one\nsession's frames took 16.9 ms per frame in the executed run, about 3.2 h for\nthe session and about 108 h for the 34. The reconciliation carried over the\nearlier attempt's critical finding, which no verifier of this attempt\nreviewed: in five sessions of SC011 and SC022 the tracking holds 934 to 946\nframes per trial video against 1864 to 1886 in the other eight sessions of\nthe two mice, the timestamps still advance 3.4 ms a frame, and the tongue is\nvisible at 6.3 to 13.2% of lick events as deposited and at 99.95 to 100% with\nthe timestamps stretched by 2. In SC026 on 2019-08-07 the tongue is visible\nat 59.7% of lick events, with 539 trial videos for 630 trials (major), and\ntracking is missing for whole trials in SC066 on 2021-04-13 (7 trial videos\nfor 550 trials) and SC065 on 2021-05-05 (no frame at the go cue of 140 of its\n354 correct trials) (major). `anno_name` is filled only for the 69,453 units\nwhose `classification` is good and the 1,852 units of the one session where it\nis NaN (71,305 of 272,227), where the authors' export of one probe annotates\nall 398 of its units against 119 in the NWB file; in SC017_20190216_162508_s4\n`classification` is NaN for all 1,852 units; and the trial columns have empty\ndescriptions, with two unexplained water flags and delay durations no column\nnames (all minor). The timestamps step by exactly 3.4 ms, 294.1 Hz, where the\npaper states 300 Hz (minor). In the paper, the trial groups of Figs. 6 and 7\nhold 0 to 57 (median 27) fewer trials per session than the stated exclusions\nleave, and the three rules that explain it are not in the paper; the 106\nsessions come from 21 of the 28 mice without saying why; the choice decoder\nof Fig. 6 is not described, and the readings run give scores from 6.63 to\n19.01 against 12.57; and the paper does not say which units its 50,000 counts.\nQuestions are put to the paper's authors on the trial rules, the decoder and\nthe unit count.\n\nThe author's points on the protocol: `fig6e-marker-clustering` depends on\n`fig6a-choice-from-video`, which is blocked, but only for the decoder readings\nthe claims file states, so it was tested and the deviation recorded; the\nvideo is missing for 72 sessions and too slow to process for the other 34, and\n`data_missing` was chosen with the `too_large` estimate in the notes; the fig6e\ncriterion has no partial clause, and the protocol's general definition was\nused; the cited version lacks the data the paper used, and the newest version\nwas read only to list and time video and listed under `inputs`; the\n`data-scale` criterion leaves open the sessions and the quality label, and one\nof six readings was adopted as an assumption; the video read time changed from\nrun to run, so the record cites the executed run's value; and the protocol\nsays nothing about loading pickles from outside deposits, so the pickle was\nchecked to reference only numpy before loading.\n"
}
```

```
File created successfully at: docs/pilot-notes/wang-2025-02.md (file state is current in your context — no need to Read it back)
```

**Agent calls Write**

```json
{
 "file_path": "summaries/wang-2025-02.md",
 "content": "Most of the paper's main findings could not be tested in this data: how well orofacial movement predicts activity across and within brain areas, whether activity leads or follows movement, and decoding choice from video all need the video, which 72 of the paper's 106 sessions lack in every version of the dataset. The stated scale of the data, more than 50,000 neurons in over a dozen structures, held up when units are counted by one of the two quality labels. Decoding choice from jaw and nose markers sorted mice into nose-type and jaw-type, as reported, but the clustering was weaker than in the paper. The paper does not describe its choice decoder, and one way of scoring sessions does give the paper's value.\n"
}
```

```
File created successfully at: summaries/wang-2025-02.md (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "summaries/wang-2025-02.md",
 "old_string": "The stated scale of the data, more than 50,000 neurons in over a dozen structures, held up when units are counted by one of the two quality labels.",
 "new_string": "The stated scale of the recordings, in neurons and brain structures, held up when units are counted by one of the dataset's two quality labels."
}
```

```
The file summaries/wang-2025-02.md has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd  wc -w summaries/wang-2025-02.md docs/pilot-notes/wang-2025-02.md docs/pilot-notes/wang-2025-01.md; grep -n "—\|rather\|\*\*" summaries/wang-2025-02.md docs/pilot-notes/wang-2025-02.md; git status --short
```

```
121 summaries/wang-2025-02.md
 1384 docs/pilot-notes/wang-2025-02.md
 1105 docs/pilot-notes/wang-2025-01.md
 2610 total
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
?? docs/pilot-notes/wang-2025-02.md
?? scripts
?? summaries/wang-2025-02.md
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "summaries/wang-2025-02.md",
 "old_string": "lack in every version of the dataset.",
 "new_string": "lack in every dataset version."
}
```

```
The file summaries/wang-2025-02.md has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd  wc -w summaries/wang-2025-02.md; cat summaries/wang-2025-02.md
```

```
119 summaries/wang-2025-02.md
Most of the paper's main findings could not be tested in this data: how well orofacial movement predicts activity across and within brain areas, whether activity leads or follows movement, and decoding choice from video all need the video, which 72 of the paper's 106 sessions lack in every dataset version. The stated scale of the recordings, in neurons and brain structures, held up when units are counted by one of the dataset's two quality labels. Decoding choice from jaw and nose markers sorted mice into nose-type and jaw-type, as reported, but the clustering was weaker than in the paper. The paper does not describe its choice decoder, and one way of scoring sessions does give the paper's value.
```

**Agent**

I wrote two new files, `docs/pilot-notes/wang-2025-02.md` and `summaries/wang-2025-02.md`, and changed nothing else. Nothing is committed. DANDI:000363 has no entry in `targets/dandisets.json`; it appears only in the reuse lists. So there was no `catalystneuro` field to read, and the findings paragraph does not open with the CatalystNeuro sentence. The notes come to about 1,380 words, longer than the 1,105 of the `wang-2025-01` notes. The extra length is mostly the account of the reconciliation and the findings it carried over.

**docs/pilot-notes/wang-2025-02.md**

# wang-2025, Wang et al. 2025, second attempt

One claim reproduced, one partially, none not reproduced and 27 blocked, all for missing data, plus the link claim `link-authors-deposit`, reproduced (all 16 areas of the authors' Zenodo deposit have a name among the dataset's annotations, and all 106 session names of its Figs. 6 and 7 file match one dataset file each). `data-scale` and `fig6e-marker-clustering` rest on assumptions. The first verification round agreed with all 30 outcomes but raised problems that bore on them; no outcome changed, and the second round agreed with all 30. Nothing was proposed after it, so there was no third round. It pins 0.230822.0128, the version the paper cites, and reads the newest version, 0.231012.2129, only to list and time its video. The paper, Wang, Kurgyis, Chen et al., "Brain-wide analysis reveals movement encoding structured across and within brain areas" (Nature Neuroscience), predicts the activity of neurons recorded on Neuropixels probes across the mouse brain from side-view orofacial video, by DeepLabCut markers, a 16-dimensional autoencoder embedding and end-to-end networks, and reports that the variance explained is highest in medulla and lowest in thalamus, varies within thalamus, leads or follows movement by area and by depth in ALM, and that choice can be decoded from uninstructed movements in a way specific to each mouse. The claims were written from the version of record and its Supplementary Information and from the paper's code at commit 7d27624; the deep-network repository could not be fetched, and the code of the Fig. 6 choice decoder is in neither repository. `data-scale` reproduces with 90,324 units with `unit_quality` good over the paper's 106 sessions (52,649 above 2 Hz), in 13 Allen major divisions with ALM apart; with `classification` good the same sessions hold 42,259, below 50,000, and read literally the sessions with video (the 71 of the newest version) give 11 divisions, so the claim rests on the label and on taking the paper's 106 sessions, which is asked of a reader in `questions/wang-2025.yaml`. `fig6e-marker-clustering` is partial: on the authors' trial set and with the session AUC as the mean of the fold AUCs, the claims file's readings (a) and (b) give Calinski-Harabasz scores of 7.80 and 9.04 against 12.57 +/- 1.257, below the tolerance under all five seeds, while p < 0.001 and both nose and jaw mice hold in every run; with the pooled out-of-fold AUC, reading (a) gives 13.68 and is inside under 4 of 5 seeds, and 8 of the 28 runs meet the whole criterion, so the outcome rests on the choice of session AUC. The marker half of `fig6-marker-vs-embedding-decoding` gives a response-epoch AUC of 0.772 +/- 0.007 against the paper's 0.88, and the claim stays blocked for its embedding half. The other claims need the embedding or the end-to-end networks; the authors' embeddings are in a Google Drive folder that is public but has no DOI or version, so author step 1.4 rules them out, and the deposit's `session_latents.pkl` holds spatial maps, not per-trial embeddings. Round 1 found that the Drive embeddings were never tried, that the marker features may not match the paper's one value per marker, that the dataset keeps more trials than the authors' trial groups, and that the marker half of `fig6-marker-vs-embedding-decoding` could be run; in reply the Drive folder was checked, the authors' trial selection was reconstructed from the deposit (auto_water trials kept, the 1.2 s delay only, the first 10 trials left out, matching the deposit's left and right trial counts in 97 of 106 sessions), the y-only reading and the marker half were run, and the decoder was checked against scikit-learn and at chance before the sample epoch (0.506 jaw, 0.501 nose). The y-only reading gave 16.72 and was first adopted; round 2 found that neither it nor the fold-mean AUC is among the claims file's readings and that one of those readings meets the whole criterion, and asked that `measured` record 13 divisions, that the session reading be called a reinterpretation, and that sentences the outputs did not support (the run time, an `auc_delay_data_new.pickle` that no cell opened, the annotated unit count) be corrected; in reply readings (a) and (b) decide the outcome, y alone became a variant, a 33 ms bin variant was added (7.34 and 8.52), `seed_sensitive` was removed and the text was corrected. The reconciliation with `wang-2025-01` was blind and found all eight earlier findings still present and no outcome changed; it added `earlier_findings.ipynb` to check them, as this attempt had read the tracking only for the authors' 106 sessions and missed earlier findings 1 to 3. The author's session ran from 07:45 to 10:39 UTC; the notebook took about 34 min at first, 25 of them decoding markers on 4 processes, with peak memory 0.9 GB, about 52 min after round 1 and 41.4 min at the end, and in the reconciliation's run 2325 s, with 1022 s for `earlier_findings.ipynb`. One run of `entry.py` failed from the analysis venv, which lacked `yaml`, and passed with the system Python.

The version the paper cites holds no video (major); the newest version adds it for 71 of the 174 sessions and for 34 of the paper's 106, and the other 72, from 13 mice (SC043 to SC067), have video in no version. Reading one session's frames took 16.9 ms per frame in the executed run, about 3.2 h for the session and about 108 h for the 34. The reconciliation carried over the earlier attempt's critical finding, which no verifier of this attempt reviewed: in five sessions of SC011 and SC022 the tracking holds 934 to 946 frames per trial video against 1864 to 1886 in the other eight sessions of the two mice, the timestamps still advance 3.4 ms a frame, and the tongue is visible at 6.3 to 13.2% of lick events as deposited and at 99.95 to 100% with the timestamps stretched by 2. In SC026 on 2019-08-07 the tongue is visible at 59.7% of lick events, with 539 trial videos for 630 trials (major), and tracking is missing for whole trials in SC066 on 2021-04-13 (7 trial videos for 550 trials) and SC065 on 2021-05-05 (no frame at the go cue of 140 of its 354 correct trials) (major). `anno_name` is filled only for the 69,453 units whose `classification` is good and the 1,852 units of the one session where it is NaN (71,305 of 272,227), where the authors' export of one probe annotates all 398 of its units against 119 in the NWB file; in SC017_20190216_162508_s4 `classification` is NaN for all 1,852 units; and the trial columns have empty descriptions, with two unexplained water flags and delay durations no column names (all minor). The timestamps step by exactly 3.4 ms, 294.1 Hz, where the paper states 300 Hz (minor). In the paper, the trial groups of Figs. 6 and 7 hold 0 to 57 (median 27) fewer trials per session than the stated exclusions leave, and the three rules that explain it are not in the paper; the 106 sessions come from 21 of the 28 mice without saying why; the choice decoder of Fig. 6 is not described, and the readings run give scores from 6.63 to 19.01 against 12.57; and the paper does not say which units its 50,000 counts. Questions are put to the paper's authors on the trial rules, the decoder and the unit count.

The author's points on the protocol: `fig6e-marker-clustering` depends on `fig6a-choice-from-video`, which is blocked, but only for the decoder readings the claims file states, so it was tested and the deviation recorded; the video is missing for 72 sessions and too slow to process for the other 34, and `data_missing` was chosen with the `too_large` estimate in the notes; the fig6e criterion has no partial clause, and the protocol's general definition was used; the cited version lacks the data the paper used, and the newest version was read only to list and time video and listed under `inputs`; the `data-scale` criterion leaves open the sessions and the quality label, and one of six readings was adopted as an assumption; the video read time changed from run to run, so the record cites the executed run's value; and the protocol says nothing about loading pickles from outside deposits, so the pickle was checked to reference only numpy before loading.

**summaries/wang-2025-02.md**

Most of the paper's main findings could not be tested in this data: how well orofacial movement predicts activity across and within brain areas, whether activity leads or follows movement, and decoding choice from video all need the video, which 72 of the paper's 106 sessions lack in every dataset version. The stated scale of the recordings, in neurons and brain structures, held up when units are counted by one of the dataset's two quality labels. Decoding choice from jaw and nose markers sorted mice into nose-type and jaw-type, as reported, but the clustering was weaker than in the paper. The paper does not describe its choice decoder, and one way of scoring sessions does give the paper's value.

## End of run

25 turns, 2 minutes, $1.12 at API prices, result: success.
