# domhof-2021 · recorder · run 49559979261

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5; python tools/readme_row.py domhof-2021; ls transcripts/domhof-2021/; cat attempts/domhof-2021-01.yaml; cat claims/domhof-2021.yaml
```

```
<persisted-output>
Output too large (108.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/769b92bc-499d-4df3-92c0-4202e35826ee/tool-results/b29l6yagz.txt

Preview (first 2KB):
docs/pilot-notes/adams-2017-01.md
docs/pilot-notes/aimon-2019-01.md
docs/pilot-notes/alasfour-2024-01.md
docs/pilot-notes/allen-2026-01.md
docs/pilot-notes/alonso-2020-01.md
| [EBRAINS:3PMM-FPW](https://search.kg.ebrains.eu/instances/2a52e7c3-9aad-49db-bb71-4ed0208ae7cb), [EBRAINS:F9DP-WCQ](https://search.kg.ebrains.eu/instances/164b7564-1730-4b51-9c98-308005b620dd) | [Domhof et al. 2021](https://doi.org/10.1162/netn_a_00202) | 11 | 0 | 2 | 15 | [`domhof-2021`](entries/domhof-2021) |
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
[... 45 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/769b92bc-499d-4df3-92c0-4202e35826ee/tool-results/b29l6yagz.txt"
}
```

```
1	docs/pilot-notes/adams-2017-01.md
2	docs/pilot-notes/aimon-2019-01.md
3	docs/pilot-notes/alasfour-2024-01.md
4	docs/pilot-notes/allen-2026-01.md
5	docs/pilot-notes/alonso-2020-01.md
6	| [EBRAINS:3PMM-FPW](https://search.kg.ebrains.eu/instances/2a52e7c3-9aad-49db-bb71-4ed0208ae7cb), [EBRAINS:F9DP-WCQ](https://search.kg.ebrains.eu/instances/164b7564-1730-4b51-9c98-308005b620dd) | [Domhof et al. 2021](https://doi.org/10.1162/netn_a_00202) | 11 | 0 | 2 | 15 | [`domhof-2021`](entries/domhof-2021) |
7	author-report.md
8	author-revise-1-report.md
9	author-revise-1.md
10	author-revise-2-report.md
11	author-revise-2.md
12	author.md
13	claims-check-report.md
14	claims-check.md
15	claims-report.md
16	claims.md
17	verifier-1-report.md
18	verifier-1.md
19	verifier-2-report.md
20	verifier-2.md
[... 677 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/769b92bc-499d-4df3-92c0-4202e35826ee/tool-results/b29l6yagz.txt",
 "offset": 698,
 "limit": 300
}
```

```
698	    response: 'No change to the outcome. The cost figures are brought into line with the cost cell. As the estimate comes from timing a loop, it moves between runs (177.0 us per step in the reviewed run, 176.3 us in the re-run), so the record now quotes the re-run''s figures, 185,845 CPU hours and 1,858 at 100 times the speed, and the notebook''s summary and the README state a bound that holds for any run, well over 100,000 CPU hours. Finding 1 now gives about 186,000 CPU hours instead of over 200,000.'
699	# Claims for Domhof, Jung, Eickhoff & Popovych (2021), "Parcellation-induced variation of empirical
700	# and simulated brain connectomes at group and subject levels", Network Neuroscience 5(3) 798-830,
701	# doi:10.1162/netn_a_00202, tested on EBRAINS:3PMM-FPW and EBRAINS:F9DP-WCQ.
702	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-15,
703	# protocol as stated in docs/protocol.md (version pilot-20, Reader).
704	#
705	# Text read. The version of record, open access JATS from Europe PMC (PMC8567834), in
706	# paper/10.1162-netn_a_00202.txt: main text, Methods, figure legends 1 to 10, Tables 1 and 2, and the
707	# three supplements as extracted from their PDFs (s001 Supplementary Data Sheet, s002 Supplementary
708	# Method, s003 Supplementary Results, Figures S1 to S10). The equations are not in the text; their
709	# definitions were read from the code. Numbers shown only in figures (the R2 values of Figure 4, 9
710	# and 10, the bars of Figure 8A) could not be read: no main-text PDF was supplied, and the supplement
711	# PDFs are figure legends only. Claims on them carry the text's statements and criteria, not values.
712	#
713	# Code read. jugit.fz-juelich.de/inm7/public/parcellation-modelling at commit 92db808 (2021-06-25).
714	# 1GeneralCode holds the SC reconstruction shell scripts, the BOLD extraction and natural frequency
715	# code (DetermineOscillationFrequencies.py), the two model simulations (PhaseOscil
[... 282 more lines not kept]
```

**Agent calls Bash**

```bash
cd  for f in adams-2017-01 aimon-2019-01 alasfour-2024-01 allen-2026-01 alonso-2020-01; do echo "=== $f"; cat docs/pilot-notes/$f.md; done; head -5 docs/pilot-notes/knierim-2000-02.md; python -c "
import json;d=json.load(open('targets/dandisets.json'))
it=d if isinstance(d,list) else d.get('dandisets',d)
import sys
s=json.dumps(d)
" ; grep -n -i -B3 -A15 '3PMM\|domhof' targets/dandisets.json | head -60
```

```
<persisted-output>
Output too large (36.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/769b92bc-499d-4df3-92c0-4202e35826ee/tool-results/bbknb1bcp.txt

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
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/769b92bc-499d-4df3-92c0-4202e35826ee/tool-results/bbknb1bcp.txt"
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
[... 495 more lines not kept]
```

**Agent**

Read the five recent notes; now the target entry and the reports.

**Agent calls Bash**

```bash
cd  grep -n -i 'F9DP\|3PMM\|domhof\|netn_a_00202' targets/dandisets.json | head; wc -l transcripts/domhof-2021/*-report.md
```

```
47 transcripts/domhof-2021/author-report.md
   25 transcripts/domhof-2021/author-revise-1-report.md
   20 transcripts/domhof-2021/author-revise-2-report.md
   22 transcripts/domhof-2021/claims-check-report.md
   27 transcripts/domhof-2021/claims-report.md
   47 transcripts/domhof-2021/verifier-1-report.md
   44 transcripts/domhof-2021/verifier-2-report.md
  232 total
```

**Agent calls Bash**

```bash
cd  grep -n -i 'ebrains' targets/dandisets.json | head; head -c 600 targets/dandisets.json; echo; for f in author claims-check claims verifier-1 author-revise-1 verifier-2 author-revise-2; do echo "=== $f"; cat transcripts/domhof-2021/$f-report.md; done
```

```
<persisted-output>
Output too large (30.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/769b92bc-499d-4df3-92c0-4202e35826ee/tool-results/b629obgf7.txt

Preview (first 2KB):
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
[... 27 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/769b92bc-499d-4df3-92c0-4202e35826ee/tool-results/b629obgf7.txt",
 "offset": 20
}
```

```
20	    "Neurodata Without Borders (NWB)"
21	   ],
22	   "species": [
23	    "Mus 
24	=== author
25	I tested 14 of the 28 claims: 12 reproduced, one partially, one not. The other 15 are blocked as `too_large` because they need the paper's model simulations, which are not deposited. Both notebooks pass `tools/entry.py all`, the check reports 0 errors, and the handover is in `executed/domhof-2021/handover/`. Nothing is committed.
26	
27	**1. Outcomes**
28	
29	| Claim | Outcome |
30	|---|---|
31	| table1-parcel-counts (link claim) | reproduced: all 19 parcel counts match Table 1 in both datasets |
32	| gamma-better-than-gaussian | reproduced (mean KS, gamma vs normal: SC 0.064 vs 0.070, PL 0.045 vs 0.061, FC 0.028 vs 0.070) |
33	| fig2a-sc-degree-shape-range | reproduced (1.065 and 8.070, paper 1.1 and 8.1) |
34	| fig2-sc-pl-shape-scale-opposing | reproduced (r = -0.717 and -0.913) |
35	| fig2cd-sc-modularity-clustering-granularity | reproduced |
36	| fig2gh-pl-efficiency-pathlength-opposing | reproduced (r = -0.989) |
37	| fig3-fc-granularity | reproduced |
38	| fig3a-fc-shape-atlases-5-11 | reproduced (atlases 5 and 11 are the two largest) |
39	| fig4-granularity-inverse-better | not reproduced: the linear fit on N has the higher R2 for 7 of 14 measures, by at most 0.095 |
[... 224 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n -m3 '^| Data' README.md; grep -n -B2 -A2 'Reproduced' README.md | head -20; ls summaries | head -3; cat summaries/$(ls summaries | head -1)
```

```
README.md
adams-2017-01.md
aimon-2019-01.md
# Attempt summaries

One file per attempt, `summaries/<attempt id>.md`: a paragraph of at most five sentences, written by the recorder (docs/agents/recorder.md, step 2) and shown at the top of the dataset's page.
```

**Agent calls Bash**

```bash
cd  grep -n 'domhof-2021\|^| Dataset\|^|---' README.md | head -5; sed -n 1,60p tools/readme_row.py | grep -n -i 'partial\|blocked\|reproduced\|link\|column' ; cat summaries/aimon-2019-01.md
```

```
7:findings on data in other archives (`elsewhere`) and the registry's link checks (`kind: link`) are
28:COLUMNS = ("reproduced", "partially_reproduced", "not_reproduced", "blocked")
32:    """The row's first cell: the attempt's datasets, each linked to its archive (DANDI's show the bare id)."""
46:    return {c["id"]: "link" if c.get("kind") == "link" else c.get("data", "dataset") for c in data["claims"]}
56:        cells = ["–"] * len(COLUMNS)
60:        for outcome in COLUMNS:
Of the paper's main findings, the correlation of global brain activity with walking and the components that track turning, with inverted V components leading claw-like ones, held up in this data. The turning results take the component shapes from colours in the authors' code, and the lead rests on 2 of the paper's 6 pairs. The regional maps of responses to odor, light, walking, grooming and turning, the match of components to anatomy and the ArcLight voltage findings could not be tested, mainly because the template alignment and region masks are not deposited. Several recordings are also missing, among them the norpA, Cha-Gal4 and GFP control flies. Two methods details, photobleaching and the point spread function, held up.
```

**Agent**

Writing the two files now.

**Agent calls Write**

```json
{
 "file_path": "docs/pilot-notes/domhof-2021-01.md",
 "content": "# domhof-2021, Domhof et al. 2021\n\nEleven claims reproduced on the datasets, two not reproduced and fifteen\nblocked, all fifteen as too large to run; the link claim\n`table1-parcel-counts`, that both datasets hold the 19 parcellations of Table 1\nwith the paper's parcel counts for 200 subjects, is counted apart and\nreproduced. No outcome rests on an assumption. The first verification round\nagreed with 28 of the 29 outcomes and gave `fig4-granularity-residuals` as not\nreproduced where the record had partially reproduced, as its criterion has no\npartial branch; the author took it. The second round agreed with all 29, and\nnothing was proposed after it, so there was no third round. It pins\nEBRAINS:3PMM-FPW v1.2, where the paper cites v1.0 (81EV-ZVT), whose 19\nparcellation zips have the same size and hash, and EBRAINS:F9DP-WCQ v1.0, its\nonly version. The paper, Domhof, Jung, Eickhoff and Popovych,\n\"Parcellation-induced variation of empirical and simulated brain connectomes at\ngroup and subject levels\" (Network Neuroscience 5(3):798-830), computes graph\nmeasures of the structural connectome (SC), path length matrix (PL) and\nresting-state functional connectome (FC) of 200 HCP subjects in 19 cortical\nparcellations of 31 to 210 parcels, and reports how they vary across\nparcellations, which of them depend on the number of parcels N, that an inverse\ndependence on N explains at least as much as a linear one, how subjects'\nmeasures correlate across parcellations and two principal components of the\nmeasures; it then fits a phase oscillator model and a neural mass model to each\nsubject's FC over a 64 x 48 grid of coupling and delay and reports how the fit\nvaries with parcellation and subject. The claims were written from the version\nof record and its three supplements, and the paper's code\n(`parcellation-modelling` at commit 92db808) settled the metric definitions\nwhere the Methods are silent; its `modified_louvain` was also run unchanged in\nthe notebook. Every session FC recomputed from the BOLD series equals the\ndeposited FC to 5.0e-09, so the two readings of the empirical FC give the same\nresults. The gamma against Gaussian fits, the SC degree shape range (1.065 to\n8.070 against 1.1 to 8.1), the opposing shape and scale trends, the granularity\ndependence of SC and FC modularity and clustering and of FC degree scale (all\nsix correlations with 1/N past the Bonferroni bound), the Figure 5 subject\ncorrelations, the Craddock 38 outlier and the variance of PC1 and PC2 (47.98%\nand 35.64%) reproduce. The gamma fit holds only pooled: per subject it beats\nthe normal in 2.2% of FC fits. `fig4-granularity-inverse-better` is not\nreproduced, as the linear fit on N gives the higher R2 for 7 of the 14\nmeasures, by at most 0.095, and `fig4-granularity-residuals` misses only on\nthe FC modularity ratio, 0.544 against the 0.5 the claims file set, while the\npaper's wording holds for all four segregation measures. The fifteen claims on\nthe models are blocked: 11,673,600 simulations per model, estimated at 185,845\nCPU hours. Round 1 found that FC modularity was taken on the last compressed\nLouvain matrix, that the gamma fit was fragile, that isolated PL nodes were\ndropped, that the cost estimate counted each simulation once per session and\nthat the sign-free part of `fig7b-pc2-shape-loadings` could be checked; in reply\nthe paper's own Louvain code was run and gave the same Q to 12 decimals, the\nother modularity reading, NetworkX closeness and a concatenated-FC fit were\nadded, none changing an outcome, and the estimate fell from about 1.14 million\nto about 229,000 CPU hours. Round 2 found that the cost figures quoted in the\nrecord did not match the cost cell, which were corrected; the timing varies\nbetween runs. The author's session ran from 07:59 to 10:28 UTC, and the\nnotebooks took 17 min (main) and 25 min (BOLD) at first and 12.6 and 16.9 min\nat the end. One full run failed on a transient proxy error for a file that\nexists, and retries were added to the loader.\n\nNeither dataset holds the simulated FCs, the goodness-of-fit grids or the graph\nmeasures of the simulated FC on which 15 of the paper's main findings rest\n(Figures 6 to 10 and S6 to S10) (major); the connectome zips hold only image\nprocessing, SC and FC, the BOLD zips only the parcel BOLD series and three text\nfiles per parcellation, and the paper's code repository says these derived\ndata can be distributed by the authors on request. Rerunning the grid searches\nis estimated at about 186,000 CPU hours, and at 1,858 CPU hours even if the\npaper's compiled code were 100 times faster than the numpy loop timed.\nSubjects are named 000 to 199 in both datasets with no HCP identifier, so they\ncannot be matched to the paper's subject list or to HCP data such as sex and\nage, though the identical FC shows that a folder holds the same subject in both\ndatasets (minor). The data proxy lists every file of EBRAINS:F9DP-WCQ v1.0 with\na v1.0/ prefix under which it cannot be read, as the proxy adds the prefix\nagain; the same file opens without it (minor). In the paper, the Results name\nthe Desikan-Killiany, von Economo-Koskinas and AAL atlases as indices 16, 17\nand 18, which Table 1 gives as 15, 16 and 17, and the published code fits only\nthe inverse dependence on N, so how the linear fits of Figure 4 were made is\nnot available. One question is put to the paper's authors: whether the linear\nfits were made on the same medians, and which measures the statement covered.\n\nThe author's points on the protocol: the prompt's data-proxy URL pattern for\nF9DP-WCQ returns 404 with the listed `v1.0/` names, which were read without the\nprefix and recorded as a finding; the protocol asks for the cited version while\nthe target names v1.2, which was pinned with the files shown identical to v1.0;\na link claim spanning two datasets has to sit in one notebook, and it was put in\nthe BOLD notebook, which reads both; the choice between `too_large` and\n`not_runnable` is not clear-cut for simulations whose software exists but whose\ncost is huge, and `too_large` was chosen with a timing cell; and the\n`fig4-granularity-residuals` criterion defines no partial outcome, where the\nauthor first used partially reproduced.\n"
}
```

```
File created successfully at: docs/pilot-notes/domhof-2021-01.md (file state is current in your context — no need to Read it back)
```

**Agent calls Write**

```json
{
 "file_path": "summaries/domhof-2021-01.md",
 "content": "Most of the paper's findings on the empirical connectomes held up in this data: how graph measures vary across parcellations, the dependence of modularity, clustering and FC degree scale on the number of parcels, the correlation of subjects' measures across parcellations and the principal components of the measures. One did not: a linear dependence on parcel count gave a higher R2 than the inverse one for 7 of 14 measures, and the published code fits only the inverse, so how the paper's linear fits were made is unknown. The findings on the two whole-brain models, how well their simulated connectomes fit the empirical ones across parcellations and subjects, could not be tested: no simulated output is deposited, and rerunning the grid searches was estimated at about 186,000 CPU hours.\n"
}
```

```
File created successfully at: summaries/domhof-2021-01.md (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd  wc -w summaries/domhof-2021-01.md docs/pilot-notes/domhof-2021-01.md; grep -n -i '—\|rather\|\*\*' summaries/domhof-2021-01.md docs/pilot-notes/domhof-2021-01.md; git status --short
```

```
129 summaries/domhof-2021-01.md
1038 docs/pilot-notes/domhof-2021-01.md
1167 total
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
?? docs/pilot-notes/domhof-2021-01.md
?? scripts
?? summaries/domhof-2021-01.md
```

**Agent**

Summary is 129 words; trimming below 120.

**Agent calls Write**

```json
{
 "file_path": "summaries/domhof-2021-01.md",
 "content": "Most of the paper's findings on the empirical connectomes held up in this data: how graph measures vary across parcellations, the dependence of modularity, clustering and FC degree scale on parcel count, the correlation of subjects' measures across parcellations and the principal components of the measures. One did not: a linear dependence on parcel count gave a higher R2 than the inverse one for 7 of 14 measures, and the published code fits only the inverse, so how the paper's linear fits were made is unknown. The findings on how well two whole-brain models fit the empirical connectomes could not be tested: no simulated output is deposited, and rerunning the grid searches was estimated at about 186,000 CPU hours.\n"
}
```

```
The file summaries/domhof-2021-01.md has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd  wc -w summaries/domhof-2021-01.md
```

```
119 summaries/domhof-2021-01.md
```

**Agent**

I wrote both files. Nothing is committed, and no other file was changed. The datasets have no entry in `targets/dandisets.json` because they are on EBRAINS, so the notes do not have the CatalystNeuro sentence. The untracked dotfiles, `.idea`, `.vscode` and `scripts` in the repository root were there before I started, and I left them alone.

`docs/pilot-notes/domhof-2021-01.md`:

# domhof-2021, Domhof et al. 2021

Eleven claims reproduced on the datasets, two not reproduced and fifteen blocked, all fifteen as too large to run; the link claim `table1-parcel-counts`, that both datasets hold the 19 parcellations of Table 1 with the paper's parcel counts for 200 subjects, is counted apart and reproduced. No outcome rests on an assumption. The first verification round agreed with 28 of the 29 outcomes and gave `fig4-granularity-residuals` as not reproduced where the record had partially reproduced, as its criterion has no partial branch; the author took it. The second round agreed with all 29, and nothing was proposed after it, so there was no third round. It pins EBRAINS:3PMM-FPW v1.2, where the paper cites v1.0 (81EV-ZVT), whose 19 parcellation zips have the same size and hash, and EBRAINS:F9DP-WCQ v1.0, its only version. The paper, Domhof, Jung, Eickhoff and Popovych, "Parcellation-induced variation of empirical and simulated brain connectomes at group and subject levels" (Network Neuroscience 5(3):798-830), computes graph measures of the structural connectome (SC), path length matrix (PL) and resting-state functional connectome (FC) of 200 HCP subjects in 19 cortical parcellations of 31 to 210 parcels, and reports how they vary across parcellations, which of them depend on the number of parcels N, that an inverse dependence on N explains at least as much as a linear one, how subjects' measures correlate across parcellations and two principal components of the measures; it then fits a phase oscillator model and a neural mass model to each subject's FC over a 64 x 48 grid of coupling and delay and reports how the fit varies with parcellation and subject. The claims were written from the version of record and its three supplements, and the paper's code (`parcellation-modelling` at commit 92db808) settled the metric definitions where the Methods are silent; its `modified_louvain` was also run unchanged in the notebook. Every session FC recomputed from the BOLD series equals the deposited FC to 5.0e-09, so the two readings of the empirical FC give the same results. The gamma against Gaussian fits, the SC degree shape range (1.065 to 8.070 against 1.1 to 8.1), the opposing shape and scale trends, the granularity dependence of SC and FC modularity and clustering and of FC degree scale (all six correlations with 1/N past the Bonferroni bound), the Figure 5 subject correlations, the Craddock 38 outlier and the variance of PC1 and PC2 (47.98% and 35.64%) reproduce. The gamma fit holds only pooled: per subject it beats the normal in 2.2% of FC fits. `fig4-granularity-inverse-better` is not reproduced, as the linear fit on N gives the higher R2 for 7 of the 14 measures, by at most 0.095, and `fig4-granularity-residuals` misses only on the FC modularity ratio, 0.544 against the 0.5 the claims file set, while the paper's wording holds for all four segregation measures. The fifteen claims on the models are blocked: 11,673,600 simulations per model, estimated at 185,845 CPU hours. Round 1 found that FC modularity was taken on the last compressed Louvain matrix, that the gamma fit was fragile, that isolated PL nodes were dropped, that the cost estimate counted each simulation once per session and that the sign-free part of `fig7b-pc2-shape-loadings` could be checked; in reply the paper's own Louvain code was run and gave the same Q to 12 decimals, the other modularity reading, NetworkX closeness and a concatenated-FC fit were added, none changing an outcome, and the estimate fell from about 1.14 million to about 229,000 CPU hours. Round 2 found that the cost figures quoted in the record did not match the cost cell, which were corrected; the timing varies between runs. The author's session ran from 07:59 to 10:28 UTC, and the notebooks took 17 min (main) and 25 min (BOLD) at first and 12.6 and 16.9 min at the end. One full run failed on a transient proxy error for a file that exists, and retries were added to the loader.

Neither dataset holds the simulated FCs, the goodness-of-fit grids or the graph measures of the simulated FC on which 15 of the paper's main findings rest (Figures 6 to 10 and S6 to S10) (major); the connectome zips hold only image processing, SC and FC, the BOLD zips only the parcel BOLD series and three text files per parcellation, and the paper's code repository says these derived data can be distributed by the authors on request. Rerunning the grid searches is estimated at about 186,000 CPU hours, and at 1,858 CPU hours even if the paper's compiled code were 100 times faster than the numpy loop timed. Subjects are named 000 to 199 in both datasets with no HCP identifier, so they cannot be matched to the paper's subject list or to HCP data such as sex and age, though the identical FC shows that a folder holds the same subject in both datasets (minor). The data proxy lists every file of EBRAINS:F9DP-WCQ v1.0 with a v1.0/ prefix under which it cannot be read, as the proxy adds the prefix again; the same file opens without it (minor). In the paper, the Results name the Desikan-Killiany, von Economo-Koskinas and AAL atlases as indices 16, 17 and 18, which Table 1 gives as 15, 16 and 17, and the published code fits only the inverse dependence on N, so how the linear fits of Figure 4 were made is not available. One question is put to the paper's authors: whether the linear fits were made on the same medians, and which measures the statement covered.

The author's points on the protocol: the prompt's data-proxy URL pattern for F9DP-WCQ returns 404 with the listed `v1.0/` names, which were read without the prefix and recorded as a finding; the protocol asks for the cited version while the target names v1.2, which was pinned with the files shown identical to v1.0; a link claim spanning two datasets has to sit in one notebook, and it was put in the BOLD notebook, which reads both; the choice between `too_large` and `not_runnable` is not clear-cut for simulations whose software exists but whose cost is huge, and `too_large` was chosen with a timing cell; and the `fig4-granularity-residuals` criterion defines no partial outcome, where the author first used partially reproduced.

`summaries/domhof-2021-01.md` (119 words):

Most of the paper's findings on the empirical connectomes held up in this data: how graph measures vary across parcellations, the dependence of modularity, clustering and FC degree scale on parcel count, the correlation of subjects' measures across parcellations and the principal components of the measures. One did not: a linear dependence on parcel count gave a higher R2 than the inverse one for 7 of 14 measures, and the published code fits only the inverse, so how the paper's linear fits were made is unknown. The findings on how well two whole-brain models fit the empirical connectomes could not be tested: no simulated output is deposited, and rerunning the grid searches was estimated at about 186,000 CPU hours.

## End of run

16 turns, 1 minutes, $1.02 at API prices, result: success.
