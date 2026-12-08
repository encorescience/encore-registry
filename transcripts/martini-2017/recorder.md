# martini-2017 · recorder · run 48002297140

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5; python tools/readme_row.py martini-2017; ls transcripts/martini-2017/; wc -w attempts/martini-2017-01.yaml claims/martini-2017.yaml transcripts/martini-2017/*
```

```
docs/pilot-notes/adams-2017-01.md
docs/pilot-notes/allen-2026-01.md
docs/pilot-notes/alonso-2020-01.md
docs/pilot-notes/alvarez-estevez-2022-01.md
docs/pilot-notes/amjad-2025-01.md
| [CRCNS:ssc-6](http://crcns.org/data-sets/ssc/ssc-6) | [Martini et al. 2017](https://doi.org/10.1093/cercor/bhx019) | 6 | 5 | 1 | 6 | [`martini-2017`](entries/martini-2017) |
answer-report.md
answer.md
author-answers-report.md
author-answers.md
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
[... 25 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/pilot-notes/adams-2017-01.md docs/pilot-notes/allen-2026-01.md docs/pilot-notes/alonso-2020-01.md docs/pilot-notes/alvarez-estevez-2022-01.md docs/pilot-notes/amjad-2025-01.md; grep -n "^|" README.md | head -3; grep -n -B2 -A12 '"CRCNS:ssc-6"\|ssc-6' targets/dandisets.json | head -40
```

```
<persisted-output>
Output too large (29.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/864bffcb-35a1-4a9f-b4db-c2e3e50ba845/tool-results/bdg6s34g4.txt

Preview (first 2KB):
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
[... 14 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/martini-2017-01.yaml"
}
```

```
1	schema_version: 3
2	id: martini-2017-01
3	datasets:
4	- archive: crcns
5	  id: ssc-6
6	  version: unversioned
7	  doi: 10.6080/K02F7KCP
8	  relation: primary
9	paper: doi:10.1093/cercor/bhx019
10	date: 2026-11-09
11	entry: martini-2017
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-5
19	    protocol: pilot-14
20	  runner:
[... 664 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/martini-2017.yaml"
}
```

```
1	# Claims for Martini, Molano-Mazon & Maravall (2017), Cerebral Cortex 27:3782-3789, "Interspersed
2	# Distribution of Selectivity to Kinematic Stimulus Features in Supragranular Layers of Mouse Barrel
3	# Cortex", doi:10.1093/cercor/bhx019, on CRCNS data set ssc-6 (doi:10.6080/K02F7KCP).
4	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-11-09,
5	# protocol as stated in docs/protocol.md (Reader), version pilot-14.
6	#
7	# Text read: the version of record (open access, CC BY), extracted from the PDF to
8	# paper/10.1093-cercor-bhx019.txt: main text, Materials and Methods, legends of Figures 1 to 4, and
9	# the supplement (text_suppmat.docx), which holds only the legends of Supplementary Figures 1 to 3.
10	# These repeat the data of Figures 2C, 2F and 4B split into red, green and blue channels; no result
11	# rests on the supplement alone. The PDF was not opened: no claim needed a value shown only in a
12	# figure. The data set's description (paper/ssc-6.data-description.txt) was read only to know what
13	# it holds; no claim comes from it.
14	#
15	# Code: the paper links none. It names the software used: a modified StackReg ImageJ plugin
16	# (registration), Caltracer 2.5 (Yuste lab, ROI detection and traces), and the Matlab function
17	# fdr_bh by David Groppe (false discovery rate); stimuli were made in Matlab. "All data supporting
18	# this study are available at http://crcns.org." No analysis script was available to read, so every
19	# detail the Methods leave open is named below as open.
20	#
[... 591 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 9000 /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/864bffcb-35a1-4a9f-b4db-c2e3e50ba845/tool-results/bdg6s34g4.txt | tail -c 7000; echo; grep -n "Reproduced\|^| Dataset" README.md | head; python - <<'E'
import json;d=json.load(open('targets/dandisets.json'))
it = d if isinstance(d,list) else d.get('targets', d)
import itertools
s=json.dumps(d)
for x in (it if isinstance(it,list) else it.values()):
    if 'ssc-6' in json.dumps(x): print(json.dumps(x,indent=1))
E
```

```
best is 83.0% accuracy (AUC 0.90), and
only in schemes where test participants enter the fitting; with
pre-processing inside the folds accuracy is at most 58.5% (AUC 0.53). The
same biased schemes give median accuracies of 78% to 81% on random features.
The latency, ensemble, LDA, weight, single-feature and 400-word claims fail
under the every-reading rule, and the single-feature comparison cannot tell
features apart, as the ensemble is below the 62.3% of calling everyone
non-PD. Group B gives at most 75.9% accuracy and AUC 0.635 in 256
combinations under the claim seed, and the clinician and combined abstract claims fail. The two
Welch ANOVAs (Figs 7 and 9) reproduce only when P_PD is grouped by predicted
class, cut from P_PD itself, which gives a large F by construction (118 of
120 Group A readings on random features); grouped by true status they do
not, and the record says the match is not evidence. Round 1 found that
circular grouping, that schemes b, c and e-b are biased upward, that the
Group B levodopa reading rested on an unmarked assumption, and that the
no-LDA arm is in effect a seven-model ensemble, as QDA failed in 436 of 480
group fits; in reply a random-feature baseline was added, the Fig 7 and Fig 9
question went to a reader in `questions/adams-2017.yaml`, and a new check of
the Group B data found 819 rows in 78 of the 116 files with negative press
times that gave latencies of about 1.4e12 ms; these rows are now dropped, as
[... 78 more lines not kept]
```

**Agent calls Bash**

```bash
wc -w docs/pilot-notes/{adams-2017,allen-2026,alonso-2020,alvarez-estevez-2022,amjad-2025}-01.md; cat docs/pilot-notes/alvarez-estevez-2022-01.md docs/pilot-notes/amjad-2025-01.md; grep -n "ssc-6\|ssc6" targets/dandisets.json | head; head -c 600 targets/dandisets.json
```

```
1134 docs/pilot-notes/adams-2017-01.md
 1196 docs/pilot-notes/allen-2026-01.md
 1459 docs/pilot-notes/alonso-2020-01.md
  984 docs/pilot-notes/alvarez-estevez-2022-01.md
  392 docs/pilot-notes/amjad-2025-01.md
 5165 total
# alvarez-estevez-2022, Alvarez-Estevez et al. 2022

Ten claims reproduced, two partially, two not reproduced and seven blocked,
all seven for missing data. One outcome, `kappa-apneas-hypopneas`, rests on an
assumption: that the dataset's "Central hypopnea" events count as hypopneas.
The first verification round agreed with 19 of the 21 outcomes and gave
`icc-trend` and `icc-sleep-indices` as not reproduced where the record had
partially reproduced; the author took both, as each criterion's partial clause
rules out partial when the WASO part fails. The second round agreed with all
21, and nothing was proposed after it, so there was no third round. It pins
version 1.0.0 of the PhysioNet record, the only version; the paper cites none
and deposited its scorings as its own supplement S5, which was not read. The
paper, Alvarez-Estevez and Rijsman (PLOS ONE, 2022), has 12 sleep technicians
score 20 PSGs, 5 for each of sleep staging, leg movements, respiratory events
[... 125 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i "martini\|bhx019\|crcns" targets/dandisets.json | head; ls targets; cd transcripts/martini-2017; cat author-report.md author-revise-1-report.md author-revise-2-report.md
```

```
contributors.yaml
crcns.json
dandisets.json
description_papers.yaml
dryad.json
ebrains.json
figshare.json
openneuro.json
osf.json
physionet.json
pilot.yaml
reuse.yaml
reuse_datasets.json
sparc.json
zenodo.json
The attempt is recorded, the entry runs cleanly, and the verifier's package is built. Of the 18 claims, 7 are reproduced, 5 partially reproduced, 1 not reproduced and 5 blocked. `entry.py check` reports 0 errors, the notebook passes `entry.py all` in a clean environment (1484 s), and the handover is in `executed/martini-2017/handover/`. Nothing was committed.

### 1. Outcome per claim
| Claim | Outcome |
|---|---|
[... 130 more lines not kept]
```

**Agent**

Read the author's three reports; now reading the verifier, claims and answer reports.

**Agent calls Bash**

```bash
cd transcripts/martini-2017; for f in claims-report claims-check-report verifier-1-report verifier-2-report answer-report author-answers-report; do echo "=== $f"; cat $f.md; done; ls -la --time-style=full-iso *.md | awk '{print $7, $9}' | sort; cat ../../questions/martini-2017.yaml 2>/dev/null | head -60
```

```
=== claims-report
I wrote `claims/martini-2017.yaml`. The quote checker reports 18 claims, 18 quotes, 15 statistical values and 0 problems. Nothing is committed.

**Text read:** the version of record (open access), extracted from the PDF, with the main text, Methods and figure legends. The supplement (`text_suppmat.docx`) only holds the legends of Supplementary Figs 1 to 3, which repeat Figs 2C, 2F and 4B split by colour channel. I did not need to open the PDF. The paper links no analysis code. It only names the tools it used: StackReg, Caltracer 2.5 and Groppe's `fdr_bh`.

**Claims:** 18, all with quotes and none marked `inferred`.
- 8 claims carry statistics: six Wilcoxon signed-rank tests, one Fisher exact test and three Kolmogorov–Smirnov tests, plus the 5–95% confidence intervals for the example neuron.
- 15 claims have expected values and all 18 have a criterion.
- 4 claims say an effect is absent: the correlation slope beyond 200 µm (P = 0.106), the similarity-index slope (Fig 3G, P = 0.114), barrel against septum (Fig 4C, P = 0.58) and distance to the barrel border (Fig 4D).
- Where the paper gives a SEM, I used it as the tolerance. The exception is the median similarity-index slope: its SEM of 0.000675 is about 0.1% of the value, so I used 10% and said why in the file.

**Details the paper leaves open, and the readings named:**
1. **Segmentation and field exclusion:** the halo width, the blood-vessel background, and how one set of ROIs covers the 4 movies of a field are not given. I used one ROI set on the mean of the registered movies. The motion threshold for discarding fields is not given either.
2. **Response window:** the frame boundaries around stimulus onset are not given. I took the first frame at or after onset as the first frame "after", a standard choice.
3. **Amplitude units in the regression:** normalized 1, 3, 5 (the Fig 2B legend) or command voltage, and ΔF/F0 as a fraction or a percent. This changes coefficient sizes but not significance.
4.
[... 214 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 20,200p questions/martini-2017.yaml; git log --oneline -8 -- questions/martini-2017.yaml attempts/martini-2017-01.yaml
```

```
5f8b7b7 Merge main into attempt/martini-2017
```

**Agent**

I have read all the sources. Writing the two files now.

**Agent calls Write**

```json
{
 "file_path": "docs/pilot-notes/martini-2017-01.md",
 "content": "# martini-2017, Martini et al. 2017\n\nSix claims reproduced, five partially, one not reproduced and six blocked,\nall six as `metadata_insufficient`. Eleven outcomes rest on an assumption,\nin every case that the ROIs found again by an automatic detector stand in for\nthe paper's neurons. Both verification rounds agreed with all 18 outcomes,\nand nothing was proposed after the second, so there was no third round.\nCRCNS has no versions, so the data set is recorded as `unversioned` with its\nDOI and the MD5 of its single 8 GB `data.tar.gz`, which the notebook reads\nonce as a stream. The paper, Martini, Molano-Mazon and Maravall,\n\"Interspersed Distribution of Selectivity to Kinematic Stimulus Features in\nSupragranular Layers of Mouse Barrel Cortex\" (Cerebral Cortex 27:3782-3789),\nimages layer 2/3 of barrel cortex in 10 anesthetized mice while the whiskers\nreceive position, velocity and acceleration waveforms at three amplitudes,\nand reports that most neurons are not tuned to any feature (71.8%\nnon-tuned), that all categories of selectivity occur among tuned neurons,\nthat pairwise correlations are above shuffled and fall with distance over\nabout 200 um, and that tuning shows no spatial organization within fields or\nrelative to the barrel map. The claims were written from the version of\nrecord and its supplement, which holds only figure legends; the paper links\nno code. The data set holds raw movies and stimulus files only, so every\nresult was rebuilt from the movies, with a Laplacian-of-Gaussian blob\ndetector in place of Caltracer with manual supervision; it finds 2626 ROIs\nagainst the paper's 1054. The tuned fraction reproduces under the main\nreading (78.4% non-tuned, within 64.6 to 79.0%; 10 of 16 readings fall\nwithin the tolerance), as do the four tuning classes, tuning consistency\nacross halves (99.5% and 86.5%, only with all neurons as the denominator),\nthe shuffle test of tuning in its testable parts, the absence of a\ncorrelation gradient beyond 200 um (p = 0.459) and the absence of spatial\norganization of the similarity index (p = 0.614), though the field counts\nand median slopes of the last two miss. The pooled tuned fraction does not\nhold mouse by mouse: for the three mice whose counts the paper gives, 22 of\n349, 25 of 219 and 16 of 238 ROIs are tuned against 59 of 167, 39 of 102 and\n47 of 117 neurons. Correlations are above shuffled in all 49 fields and fall\nwith distance, and neuropil is more correlated than neurons, but the means\nmiss (0.2328 and 0.1195 against 0.1004 and 0.011; neuropil 0.6123 against\n0.1792). The responsive fraction, on a definition the paper does not give,\nis 44.7% against 45.2 to 55.2%. The example neuron and example field are not\nidentified, and the barrel-map tests are blocked because only exp8's\nhistology places its fields. Round 1 found that the ROI set had not been\nchecked, that the per-mouse tuned counts conflict with the paper, that the\nliteral halo formula and the neuropil dF/F0 reading had not been run, that\nexp8's histology places five fields, and that the example matches were\nskipped, not tried; in reply ROI overlays for all 49 fields, a strict set of\nthe 1054 strongest ROIs and a sensitivity section were added, both halo\nreadings were run, the histology PDFs were rendered at full resolution, and\nthe 9 presentations of the smallest position stimulus were shown to be the\nstimulus, not a parser miss, with no outcome changed. Without the five\nfields that fail the clock check the responsive fraction is 45.5%, just\ninside the tolerance; the outcome keeps all 49 fields. Round 2 found many\nstrict-set ROIs in dark regions with no visible soma, and sentences the\noutputs did not support, among them a p bound, the range of the responsive\nfraction over variants and the Summary's statement that only that claim\ncrosses a bound; in reply a soma set of 1051 ROIs was added, on which no\noutcome changes, the sentences were corrected, Figure 2C and the Figure 3F\ninset were checked on the paper's PDF, and a question went to a reader in\n`questions/martini-2017.yaml` on whether fig4c's per-mouse counts, which\nfail, should be scored. The reader step had run before verification, when\nthere were no questions. The author's first report gave totals of 7\nreproduced and 5 blocked where its own table gives 6 and 6, as the record\ndoes. The author's session took about 2 h 05 min, and the notebook ran in\nabout 25 min at first, 15 to 17 of them streaming, with peak memory 2.3 GB,\nand 35.8 min at the end. `tools/entry.py lock` wrote `python: \"3.13\"` into\n`entry.yaml`, which the entry schema rejects, and the line was removed by\nhand in both author runs; nothing else failed.\n\nThe data set holds raw movies and stimulus files only, with no ROIs, traces,\nneuron positions or tuning labels, so the paper's 1054 neurons cannot be\nidentified, and the paper does not say how they (about 21 per field) were\nchosen from the somata visible in the mean images (34 to 70 per field were\nfound here), nor how fields with excessive motion were judged. Six movies,\nthe first recording of a field in six mice, have no stimulus file. Each\ncomplete stimulus file holds 89 deflections, with the smallest position\nstimulus presented 9 times where the paper states 10, and 188 of 190 files\nhold one and the same order where the paper states that waveforms and\namplitudes were randomly interleaved. Of the histology figures of\nexperiments 8 to 10 only exp8's places its fields and their neurons on the\nsurface image, and the surface image the paper used for the alignment is not\ndeposited, so the Figure 4 analyses cannot be repeated. Two stimulus files\nare incomplete (52 and 87 deflections), and nine start just after a frame\npulse, holding 831 pulses where the others hold 832; the movies have 833\nframes. The data description says 3 to 6 fields were acquired per mouse\nwhere the data hold 3 to 8, and the description's header and the tar's\nREADME.txt name the data set \"ssc-5\". Six questions are put to the paper's\nauthors: how the 1054 neurons were selected, what defines a responding\nneuron, which false discovery rate variant and family were used and whether\nnegative slopes counted, the scale of the similarity index and which 26\nfields entered Figure 3G, which mouse and field hold the examples, and where\neach field lies on the barrel maps.\n\nThe author's points on the protocol: the CRCNS section of archives.md\nassumes zip files and does not cover streaming a single tar.gz; raw movies\nwithout ROIs are not anticipated, and the protocol does not say whether a\nre-implemented segmentation counts as the paper's method, so it was treated\nas an assumption; it does not say whether a cached extraction may be used\nduring development; it does not say how to treat a claim of absence whose\nexpected values miss while its test passes, which was judged on the test;\n`tools/entry.py lock` writes a `python` line the entry schema rejects; and it\ndoes not say how far to go in matching example neurons or fields to figures\nby eye.\n"
}
```

```
File created successfully at: docs/pilot-notes/martini-2017-01.md (file state is current in your context — no need to Read it back)
```

**Agent calls Write**

```json
{
 "file_path": "summaries/martini-2017-01.md",
 "content": "The paper's main findings on tuning and correlations hold up in this data, with caveats, while its barrel-map results could not be tested. Most neurons are untuned to position, velocity or acceleration (78.4% non-tuned against the paper's 71.8%), all selectivity classes occur, and tuning similarity shows no spatial organization, but the tuned share does not match mouse by mouse. Pairwise correlations exceed shuffled data and fall with distance, though their magnitudes differ from the paper's. Everything rests on neurons re-detected from raw movies, since the data set holds no ROIs and the paper's cell selection is not described. The barrel-map analyses and the example neuron and field were blocked by missing alignment images and unidentified examples.\n"
}
```

```
File created successfully at: summaries/martini-2017-01.md (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
wc -w summaries/martini-2017-01.md docs/pilot-notes/martini-2017-01.md; git status --short
```

```
116 summaries/martini-2017-01.md
1190 docs/pilot-notes/martini-2017-01.md
1306 total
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
?? docs/pilot-notes/martini-2017-01.md
?? scripts
?? summaries/martini-2017-01.md
```

**Agent**

I wrote both files and changed nothing else. The summary is 116 words in five sentences. The `targets/dandisets.json` file has no entry for CRCNS ssc-6, so the notes do not open with the CatalystNeuro sentence. The untracked dotfiles, `.idea`, `.vscode`, `.mcp.json` and `scripts` at the repo root were already there, and the author's reports say they should not be committed.

`docs/pilot-notes/martini-2017-01.md`:

# martini-2017, Martini et al. 2017

Six claims reproduced, five partially, one not reproduced and six blocked, all six as `metadata_insufficient`. Eleven outcomes rest on an assumption, in every case that the ROIs found again by an automatic detector stand in for the paper's neurons. Both verification rounds agreed with all 18 outcomes, and nothing was proposed after the second, so there was no third round. CRCNS has no versions, so the data set is recorded as `unversioned` with its DOI and the MD5 of its single 8 GB `data.tar.gz`, which the notebook reads once as a stream. The paper, Martini, Molano-Mazon and Maravall, "Interspersed Distribution of Selectivity to Kinematic Stimulus Features in Supragranular Layers of Mouse Barrel Cortex" (Cerebral Cortex 27:3782-3789), images layer 2/3 of barrel cortex in 10 anesthetized mice while the whiskers receive position, velocity and acceleration waveforms at three amplitudes, and reports that most neurons are not tuned to any feature (71.8% non-tuned), that all categories of selectivity occur among tuned neurons, that pairwise correlations are above shuffled and fall with distance over about 200 um, and that tuning shows no spatial organization within fields or relative to the barrel map. The claims were written from the version of record and its supplement, which holds only figure legends; the paper links no code. The data set holds raw movies and stimulus files only, so every result was rebuilt from the movies, with a Laplacian-of-Gaussian blob detector in place of Caltracer with manual supervision; it finds 2626 ROIs against the paper's 1054. The tuned fraction reproduces under the main reading (78.4% non-tuned, within 64.6 to 79.0%; 10 of 16 readings fall within the tolerance), as do the four tuning classes, tuning consistency across halves (99.5% and 86.5%, only with all neurons as the denominator), the shuffle test of tuning in its testable parts, the absence of a correlation gradient beyond 200 um (p = 0.459) and the absence of spatial organization of the similarity index (p = 0.614), though the field counts and median slopes of the last two miss. The pooled tuned fraction does not hold mouse by mouse: for the three mice whose counts the paper gives, 22 of 349, 25 of 219 and 16 of 238 ROIs are tuned against 59 of 167, 39 of 102 and 47 of 117 neurons. Correlations are above shuffled in all 49 fields and fall with distance, and neuropil is more correlated than neurons, but the means miss (0.2328 and 0.1195 against 0.1004 and 0.011; neuropil 0.6123 against 0.1792). The responsive fraction, on a definition the paper does not give, is 44.7% against 45.2 to 55.2%. The example neuron and example field are not identified, and the barrel-map tests are blocked because only exp8's histology places its fields. Round 1 found that the ROI set had not been checked, that the per-mouse tuned counts conflict with the paper, that the literal halo formula and the neuropil dF/F0 reading had not been run, that exp8's histology places five fields, and that the example matches were skipped, not tried; in reply ROI overlays for all 49 fields, a strict set of the 1054 strongest ROIs and a sensitivity section were added, both halo readings were run, the histology PDFs were rendered at full resolution, and the 9 presentations of the smallest position stimulus were shown to be the stimulus, not a parser miss, with no outcome changed. Without the five fields that fail the clock check the responsive fraction is 45.5%, just inside the tolerance; the outcome keeps all 49 fields. Round 2 found many strict-set ROIs in dark regions with no visible soma, and sentences the outputs did not support, among them a p bound, the range of the responsive fraction over variants and the Summary's statement that only that claim crosses a bound; in reply a soma set of 1051 ROIs was added, on which no outcome changes, the sentences were corrected, Figure 2C and the Figure 3F inset were checked on the paper's PDF, and a question went to a reader in `questions/martini-2017.yaml` on whether fig4c's per-mouse counts, which fail, should be scored. The reader step had run before verification, when there were no questions. The author's first report gave totals of 7 reproduced and 5 blocked where its own table gives 6 and 6, as the record does. The author's session took about 2 h 05 min, and the notebook ran in about 25 min at first, 15 to 17 of them streaming, with peak memory 2.3 GB, and 35.8 min at the end. `tools/entry.py lock` wrote `python: "3.13"` into `entry.yaml`, which the entry schema rejects, and the line was removed by hand in both author runs; nothing else failed.

The data set holds raw movies and stimulus files only, with no ROIs, traces, neuron positions or tuning labels, so the paper's 1054 neurons cannot be identified, and the paper does not say how they (about 21 per field) were chosen from the somata visible in the mean images (34 to 70 per field were found here), nor how fields with excessive motion were judged. Six movies, the first recording of a field in six mice, have no stimulus file. Each complete stimulus file holds 89 deflections, with the smallest position stimulus presented 9 times where the paper states 10, and 188 of 190 files hold one and the same order where the paper states that waveforms and amplitudes were randomly interleaved. Of the histology figures of experiments 8 to 10 only exp8's places its fields and their neurons on the surface image, and the surface image the paper used for the alignment is not deposited, so the Figure 4 analyses cannot be repeated. Two stimulus files are incomplete (52 and 87 deflections), and nine start just after a frame pulse, holding 831 pulses where the others hold 832; the movies have 833 frames. The data description says 3 to 6 fields were acquired per mouse where the data hold 3 to 8, and the description's header and the tar's README.txt name the data set "ssc-5". Six questions are put to the paper's authors: how the 1054 neurons were selected, what defines a responding neuron, which false discovery rate variant and family were used and whether negative slopes counted, the scale of the similarity index and which 26 fields entered Figure 3G, which mouse and field hold the examples, and where each field lies on the barrel maps.

The author's points on the protocol: the CRCNS section of archives.md assumes zip files and does not cover streaming a single tar.gz; raw movies without ROIs are not anticipated, and the protocol does not say whether a re-implemented segmentation counts as the paper's method, so it was treated as an assumption; it does not say whether a cached extraction may be used during development; it does not say how to treat a claim of absence whose expected values miss while its test passes, which was judged on the test; `tools/entry.py lock` writes a `python` line the entry schema rejects; and it does not say how far to go in matching example neurons or fields to figures by eye.

`summaries/martini-2017-01.md`:

The paper's main findings on tuning and correlations hold up in this data, with caveats, while its barrel-map results could not be tested. Most neurons are untuned to position, velocity or acceleration (78.4% non-tuned against the paper's 71.8%), all selectivity classes occur, and tuning similarity shows no spatial organization, but the tuned share does not match mouse by mouse. Pairwise correlations exceed shuffled data and fall with distance, though their magnitudes differ from the paper's. Everything rests on neurons re-detected from raw movies, since the data set holds no ROIs and the paper's cell selection is not described. The barrel-map analyses and the example neuron and field were blocked by missing alignment images and unidentified examples.

## End of run

13 turns, 1 minutes, $0.92 at API prices, result: success.
