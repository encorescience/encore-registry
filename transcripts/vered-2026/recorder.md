# vered-2026 · recorder · run 52111831701

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "== $f"; cat $f; done; python tools/readme_row.py vered-2026; ls -la transcripts/vered-2026 attempts/vered-2026-01.yaml claims/vered-2026.yaml; ls summaries | head; wc transcripts/vered-2026/*.md attempts/vered-2026-01.yaml claims/vered-2026.yaml; python -c "
import json
d=json.load(open('targets/dandisets.json'))
def f(x):
  if isinstance(x,dict):
    if 'ds007526' in json.dumps({k:v for k,v in x.items() if not isinstance(v,(dict,list))}): print(json.dumps(x,indent=1)[:4000]);return
    for k,v in x.items():
      if 'ds007526' in k: print(k,json.dumps(v,indent=1)[:4000])
      else: f(v)
  elif isinstance(x,list):
    for v in x:f(v)
f(d)"
```

```
<persisted-output>
Output too large (37.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/27ff572e-d1b0-45d5-b840-066a3b750262/tool-results/bc0qzm5mm.txt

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

**Agent calls Bash**

```bash
cat claims/vered-2026.yaml
```

```
<persisted-output>
Output too large (63.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/27ff572e-d1b0-45d5-b840-066a3b750262/tool-results/btft5v6ek.txt

Preview (first 2KB):
# Claims for Vered et al. (2026), "Electroencephalography-Based Clustering Reveals Robust
# Neurophysiological Subtypes in Parkinson's Disease", Movement Disorders,
# doi:10.1002/mds.70348, tested on OPENNEURO:ds007526.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-26, protocol as stated in docs/protocol.md.
#
# Text read. The version of record as open access JATS from Europe PMC (PMC13518290), in
# paper/10.1002-mds.70348.txt: abstract, Introduction, Methods, Results, Table 1, figure
# legends, Discussion and the text of the supplement (MDS-41-2107-s001.docx: Supplementary
# Clustering analysis, Tables S1 to S11, figure legends). No PDF was supplied, so the main
# figures (1 to 4) were not seen. Of the supplementary figures only Figure S7 was viewed. The
# plotted values of the others are not known here, and the meaning of the asterisks in Figures
# 4 and S8 is known only from their legends.
#
# Code read. Two repositories the paper links, neither cited at a commit.
# - github.com/DanielVered/EEG-based-PD-Subtyping at e8c6780629c56360123ce0f0dc44e7af41780667.
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/vered-2026-01.yaml
```

**Agent calls Bash**

```bash
cd transcripts/vered-2026 && for f in *report.md; do echo "=== $f"; cat "$f"; done
```

```
<persisted-output>
Output too large (95.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/27ff572e-d1b0-45d5-b840-066a3b750262/tool-results/beybfgea0.txt

Preview (first 2KB):
schema_version: 3
id: vered-2026-01
datasets:
- archive: openneuro
  id: ds007526
  version: 1.0.2
  doi: 10.18112/openneuro.ds007526.v1.0.2
  relation: primary
paper: doi:10.1002/mds.70348
date: 2026-12-26
entry: vered-2026
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 35 more lines not kept]
```

```
<persisted-output>
Output too large (36.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/27ff572e-d1b0-45d5-b840-066a3b750262/tool-results/b2db8wv0d.txt

Preview (first 2KB):
=== author-report.md
The reproduction attempt for Vered et al. 2026 is finished. Of the 46 claims, 18 were reproduced, 12 partially reproduced, 5 not reproduced and 11 are blocked. The final check gives 0 errors, both notebooks passed in a clean environment, and the handover package is written. Nothing was committed, and I did not verify my own work.

## 1. Outcomes

† marks an outcome that changes with the random seed.

| Outcome | Claims |
|---|---|
| **Reproduced (18)** | table1-pd-older, table1-pd-higher-updrs, umap-best-reduction, clusters-same-age-sex, clusters-same-disease-characteristics, clusters-same-motor-severity, clusters-differ-ctt2, relative-power-differs, fig2a-pd2-alpha, fig2b-walking-relative-beta, fig2b-walking-absolute-same, exponent-pd0-below-hc, complexity-differs, complexity-order, complexity-effect-smaller-walking, figs7-aperiodic-complexity-global, importance-same-across-regions, gmm-neurophysiology |
| **Partially reproduced (12)** | table1-pd-lower-cognition, gmm-three-clusters†, table-s5-kmeans-best-validity†, model-agreement, fig2a-pd1-slowing, fig2a-pd0-beta-gamma, fig3-power-shifts-global, exponent-differs†, importance-higher-sitting, importance-stability-similar, importance-order-sitting†, importance-order-walking† |
| **Not reproduced (5)** | kmeans-three-clusters†, dbscan-two-clusters, kmeans-most-stable, clusters-differ-moca, dbscan-neurophysiology |
| **Blocked, data missing (11)** | table1-pd-slower-gait, clusters-same-gait-speed, clusters-differ-ctt1, clusters-differ-serial7, pd2-best-cognition, pd0-pd1-same-cognition-distinct-eeg, genetic-composition-differs, lrrk2-highest-in-pd2, gba1-comparable, gmm-clinical-profile, dbscan-clinical-profile |

- **DBSCAN:** the final model puts all 116 patients i
[... 2 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/27ff572e-d1b0-45d5-b840-066a3b750262/tool-results/bc0qzm5mm.txt"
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
[... 525 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/27ff572e-d1b0-45d5-b840-066a3b750262/tool-results/b2db8wv0d.txt"
}
```

```
1	=== author-report.md
2	The reproduction attempt for Vered et al. 2026 is finished. Of the 46 claims, 18 were reproduced, 12 partially reproduced, 5 not reproduced and 11 are blocked. The final check gives 0 errors, both notebooks passed in a clean environment, and the handover package is written. Nothing was committed, and I did not verify my own work.
3	
4	## 1. Outcomes
5	
6	† marks an outcome that changes with the random seed.
7	
8	| Outcome | Claims |
9	|---|---|
10	| **Reproduced (18)** | table1-pd-older, table1-pd-higher-updrs, umap-best-reduction, clusters-same-age-sex, clusters-same-disease-characteristics, clusters-same-motor-severity, clusters-differ-ctt2, relative-power-differs, fig2a-pd2-alpha, fig2b-walking-relative-beta, fig2b-walking-absolute-same, exponent-pd0-below-hc, complexity-differs, complexity-order, complexity-effect-smaller-walking, figs7-aperiodic-complexity-global, importance-same-across-regions, gmm-neurophysiology |
11	| **Partially reproduced (12)** | table1-pd-lower-cognition, gmm-three-clusters†, table-s5-kmeans-best-validity†, model-agreement, fig2a-pd1-slowing, fig2a-pd0-beta-gamma, fig3-power-shifts-global, exponent-differs†, importance-higher-sitting, importance-stability-similar, importance-order-sitting†, importance-order-walking† |
12	| **Not reproduced (5)** | kmeans-three-clusters†, dbscan-two-clusters, kmeans-most-stable, clusters-differ-moca, dbscan-neurophysiology |
13	| **Blocked, data missing (11)** | table1-pd-slower-gait, clusters-same-gait-speed, clusters-differ-ctt1, clusters-differ-serial7, pd2-best-cognition, pd0-pd1-same-cognition-distinct-eeg, genetic-composition-differs, lrrk2-highest-in-pd2, gba1-comparable, gmm-clinical-profile, dbscan-clinical-profile |
14	
15	- **DBSCAN:** the final model puts all 116 patients in one cluster. That decides dbscan-two-clusters, dbscan-neurophysiology and kmeans-most-stable, and limits model-agreement.
16	- **MoCA:** p is 0.061 here. It reaches significance in 67 of 100 other
[... 416 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/vered-2026-01.yaml",
 "allow_large": true
}
```

```
1	schema_version: 3
2	id: vered-2026-01
3	datasets:
4	- archive: openneuro
5	  id: ds007526
6	  version: 1.0.2
7	  doi: 10.18112/openneuro.ds007526.v1.0.2
8	  relation: primary
9	paper: doi:10.1002/mds.70348
10	date: 2026-12-26
11	entry: vered-2026
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 1666 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/vered-2026.yaml",
 "allow_large": true
}
```

```
1	# Claims for Vered et al. (2026), "Electroencephalography-Based Clustering Reveals Robust
2	# Neurophysiological Subtypes in Parkinson's Disease", Movement Disorders,
3	# doi:10.1002/mds.70348, tested on OPENNEURO:ds007526.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
5	# 2026-12-26, protocol as stated in docs/protocol.md.
6	#
7	# Text read. The version of record as open access JATS from Europe PMC (PMC13518290), in
8	# paper/10.1002-mds.70348.txt: abstract, Introduction, Methods, Results, Table 1, figure
9	# legends, Discussion and the text of the supplement (MDS-41-2107-s001.docx: Supplementary
10	# Clustering analysis, Tables S1 to S11, figure legends). No PDF was supplied, so the main
11	# figures (1 to 4) were not seen. Of the supplementary figures only Figure S7 was viewed. The
12	# plotted values of the others are not known here, and the meaning of the asterisks in Figures
13	# 4 and S8 is known only from their legends.
14	#
15	# Code read. Two repositories the paper links, neither cited at a commit.
16	# - github.com/DanielVered/EEG-based-PD-Subtyping at e8c6780629c56360123ce0f0dc44e7af41780667.
17	#   Read in full: README.md, EEGLABIO.py, ClusteringUtilz.py, requirements.txt, the parameter
18	#   file "EEG Data/EEGFeaturesParameters.txt" and the source cells of the three clustering
19	#   notebooks. FeatureExtraction.py was read except its classes for event-related and epoched
20	#   data. The repository also holds the paper's per-electrode feature table
[... 1245 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n -i -B3 -A40 'ds007526' targets/dandisets.json | head -120; python - <<'E'
import json
d=json.load(open('targets/dandisets.json'));print(type(d),len(d),str(d)[:1200])
E
grep -c "" targets/dandisets.json; ls targets; grep -c 'assumed: true' attempts/vered-2026-01.yaml; head -c 1500 summaries/ali-2023-01.md; echo; cat summaries/README.md summaries/adams-2017-01.md; git status --short | head; grep -h -i "not in.*dandisets\|catalystneuro" docs/pilot-notes/*ds0* 2>/dev/null | head; grep -n -i "converted by" docs/pilot-notes/*.md | head -8
```

```
<class 'dict'> 5 {'schema_version': 1, 'generated': '2026-12-21T00:16:19+00:00', 'source': 'https://api.dandiarchive.org/api', 'counts': {'public_dandisets': 698, 'with_a_paper': 425, 'with_a_published_version': 376, 'papers': 411, 'converted_by_catalystneuro': 52}, 'targets': [{'dandiset': '000003', 'name': 'Physiological Properties and Behavioral Correlates of Hippocampal Granule Cells and Mossy Cells', 'published_version': '0.261122.2143', 'asset_count': 101, 'size_gb': 1887.65, 'data_standards': ['Neurodata Without Borders (NWB)'], 'species': ['Mus musculus - House mouse'], 'approaches': ['behavioral approach', 'electrophysiological approach'], 'papers': [{'doi': '10.1016/j.neuron.2016.12.011', 'title': 'Physiological Properties and Behavioral Correlates of Hippocampal Granule Cells and Mossy Cells', 'relation': 'IsDescribedBy', 'resource_type': 'JournalArticle', 'preprint': False}], 'catalystneuro': ['contributor Baker, Cody of CatalystNeuro']}, {'dandiset': '000004', 'name': 'A NWB-based dataset and processing pipeline of human single-neuron activity during a declarative memory task', 'published_version': '0.220126.1852', 'asset_count': 87, 'size_gb': 6.2, 'data_standards': ['Neurodata Withou
11862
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
33
The paper's central finding, that the Sympathetic Index rises during rectal distension and changes more than any other heart rate variability parameter, held up in this data for the first visit, though part of the rise comes from comparing recordings of unequal length. The response was also largest in the first visit, but that depends on one patient. SDNN and SD2 fell in the first visit but not significantly in the five-visit average, and the falls in SD2/SD1 did not reproduce, most likely because the paper does not describe its R peak 
[... 23 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/n.txt <<'E'
Eighteen claims reproduced on the dataset, 12 partially, six not reproduced and 10 blocked, all for missing data. Thirty-three outcomes rest on an assumption, most on the version of umap-learn (0.5.7), which the paper does not give, and six change with the random seed. The first verification round agreed with 45 of the 46 outcomes and gave `dbscan-clinical-profile` as not reproduced where the record had blocked; the author took it. The second round agreed with all 46, and nothing was proposed after it, so there was no third round. It pins version 1.0.2, where the paper cites 1.0.0. The paper, Vered et al., "Electroencephalography-Based Clustering Reveals Robust Neurophysiological Subtypes in Parkinson's Disease" (Movement Disorders, doi:10.1002/mds.70348), clusters 116 patients with PD on spectral power, aperiodic exponent and complexity of 64-channel EEG at seated rest and during treadmill walking, and reports three K-Means subtypes (PD-0, PD-1 and PD-2) that differ in EEG, cognition and genetic composition but not in age, disease duration or motor severity. The claims were written from the version of record and the text of its supplement, without main Figures 1 to 4, and the paper's two code repositories were read for the settings; the preprocessing was rewritten from MATLAB in Python, and the features correlate at 0.995 or more over participants with the authors' own table. The EEG claims and those on age, sex, disease characteristics, UPDRS, MoCA and CTT2 could be tested; those on gait speed, CTT1, serial-7 subtractions and genetic status could not. With the published settings the clusters differ in relative power, exponent and complexity in both conditions, though they were formed from these features, and complexity is lowest in PD-1 and highest in PD-0. The number of clusters is less secure: K-Means has a higher silhouette with two clusters than with three (0.489 against 0.422) under all five seeds, with final sizes of 38, 38 and 40 against the paper's 41, 40 and 35, and GMM prefers three components in the main search but not firmly. DBSCAN puts all 116 patients in one cluster under every random state, where the paper has two clusters and seven noise patients, which decides four of the six claims not reproduced. The same settings on the UMAP embedding stored in the authors' model file give two clusters (77 and 28, with 11 noise), so the failure comes from the UMAP fit and not the features, and it may belong to the assumed version: 0.6.1 gave clusters like the paper's in a trial not run in the notebook, but the authors' model files lack attributes that 0.6.1 has. CTT2 differs between the K-Means clusters (corrected p = 0.0048) and MoCA does not (p = 0.061), but MoCA does in 67 of 100 other random states and with the authors' assignments (p = 0.030). The absence of a difference in motor severity fails in 32 of 100 random states, and that in absolute power during walking holds on a linear scale only and rests on three extreme recordings. Round 1, which was not blind because summary tables with outcomes remained in the notebooks, found that the permutation importance holds a constant cost of projecting changed data through UMAP; in reply a control with nothing permuted was added, which drops the silhouette by 0.0471, about as much as permuting a feature, so the evenness of importance over regions is close to guaranteed. Round 2 found that the text on the GMM and DBSCAN searches gave other numbers than the notebooks it read, among them that three GMM components win all four refits, where its copy gave one of four. The cause was the processor, as that copy had run on another kind, and the record now gives both sets of values and a finding that the published procedure does not give the same clusters on every machine. The author's final run took 54 and 57 minutes for the two notebooks, and 25 to 29 of the 100 GMM candidates on UMAP failed to fit in some subsample and were excluded. In the first revision a clean run of the whole entry was cut off by a two-hour limit on one command, and in the second each notebook was run apart from the raw EEG (61 and 58 minutes), so there is no clean-run stamp for the whole entry.

Genetic status (LRRK2, GBA1, idiopathic), gait speed, CTT1 and the serial-7 count, which the paper analyses, are not in the dataset, so ten claims cannot be tested and two only in part (major). The column `ctt` is described as Color Trails Test time without saying which of the two parts it holds; the authors' published assignments give the CTT2 means of Table S6 on it, so it is CTT2 in seconds (major). Three walking recordings (PDM051, PDM045 and PDM024) have a 4 to 40 Hz power after cleaning of about 1,670,000, 22,000 and 1,200 square microvolts, where the median recording has 23, and nothing marks them (major). The other findings on the data are minor. Four walking recordings are much longer than the 4 minutes of the protocol (PDM051 2167 s, PDM005 907 s, PDM064 483 s, PDM045 453 s), with no note on which part is the task. The dataset holds 28 controls where the paper states 30, as does the feature table in the paper's repository. Seven patients have a MoCA below the inclusion limit of 21 and PDM016 is 39, below the age limit of 40, and the README gives Hoehn and Yahr 3 or less where the paper gives 2 or less. In the UPDRS item table the id PD006 should probably be PD0006, and PDM073 is not in `participants.tsv`. The four EOG channels and the all-zero reference are typed as EEG in all 277 channel files. In the paper, the difference in genetic composition is called significant at P = 0.055, PD-1 and PD-0 are both given lower alpha power than the other clusters, and the supplement chooses the number of GMM components by the log-likelihood of the left-out patient where the code uses the BIC. The published assignments are not recovered from the authors' own feature table with the published settings and umap-learn 0.5.7 (ARI 0.77 for K-Means, 0.67 for GMM and 0 for DBSCAN), and the toolkit's line noise criterion rejects no electrode, as the all-zero reference makes the median noise ratio undefined, so 366 electrodes over the limit are kept. The questions put to the paper's authors are which version of umap-learn was used and on which system, why three K-Means clusters were chosen over two, whether Figure 2A shows absolute or relative power, by which test and on what scale absolute power during walking was compared, how the scalp maps were judged similar, how many permutation trials were run and what the regional SD is taken over, and what the asterisks of Figure S8 compare. The author asked a reader no questions.

The author's points on the protocol: any edit to the prose forces a full rerun of almost two hours; each notebook streams its own data, so the 29-minute preprocessing had to run twice under the 60-minute limit; the trial counts the criteria require clash with that limit, and DBSCAN got 5 trials per subsample and not 50; five seeds are too costly for the searches, so the extra seeds cover K-Means and GMM on every eighth patient and the DBSCAN search used one; seeds per claim do not fit claims that share an analysis; running every reading fails for library versions, as one locked environment holds one version of UMAP; it does not say whether a claim with some measures missing is blocked, and such claims were blocked unless the criterion covers a partial result; `measured` needs one number per expected value, so it was left out where values are missing; it is unclear whether `assumed` applies when the criterion itself makes the assumption, and it was set; and `runtime_minutes` is part of the run's hash, so correcting it would force a rerun.
E
(printf '# vered-2026, Vered et al. 2026\n\n'; fold -s -w 79 $TMPDIR/n.txt | sed 's/ *$//') > docs/pilot-notes/vered-2026-01.md
cat > summaries/vered-2026-01.md <<'E'
The three EEG subtypes of Parkinson's disease largely showed their reported profiles in this data, but the support for three clusters and for agreement across algorithms did not hold up. With the published settings, the subtypes differed in spectral power, aperiodic exponent and signal complexity, and were similar in age and, less firmly, motor severity. K-Means scored better with two clusters than three, and DBSCAN put all 116 patients in one cluster, possibly because the paper does not state its UMAP version. Of the cognitive differences, Color Trails part 2 reproduced, while the MoCA difference narrowly missed significance and depended on the random seed. Genetic and gait results could not be tested, as those measures are missing from the dataset.
E
wc -w summaries/vered-2026-01.md; grep -nE '—|–|\brather\b|\*\*' docs/pilot-notes/vered-2026-01.md summaries/vered-2026-01.md; cat docs/pilot-notes/vered-2026-01.md; git status --short docs summaries attempts claims entries
```

```
120 summaries/vered-2026-01.md
# vered-2026, Vered et al. 2026

Eighteen claims reproduced on the dataset, 12 partially, six not reproduced
and 10 blocked, all for missing data. Thirty-three outcomes rest on an
assumption, most on the version of umap-learn (0.5.7), which the paper does
not give, and six change with the random seed. The first verification round
agreed with 45 of the 46 outcomes and gave `dbscan-clinical-profile` as not
reproduced where the record had blocked; the author took it. The second round
agreed with all 46, and nothing was proposed after it, so there was no third
round. It pins version 1.0.2, where the paper cites 1.0.0. The paper, Vered et
al., "Electroencephalography-Based Clustering Reveals Robust
Neurophysiological Subtypes in Parkinson's Disease" (Movement Disorders,
doi:10.1002/mds.70348), clusters 116 patients with PD on spectral power,
aperiodic exponent and complexity of 64-channel EEG at seated rest and during
treadmill walking, and reports three K-Means subtypes (PD-0, PD-1 and PD-2)
that differ in EEG, cognition and genetic composition but not in age, disease
duration or motor severity. The claims were written from the version of record
and the text of its supplement, without main Figures 1 to 4, and the paper's
two code repositories were read for the settings; the preprocessing was
[... 89 more lines not kept]
```

**Agent calls Bash**

```bash
grep -c "'Assumed: umap-learn 0.5.7" attempts/vered-2026-01.yaml
sed -i -e 's/most on the version of umap-learn/all on the version of umap-learn/' -e 's/in 67 of 100 other random states/in 67 of 100 random states/' -e 's/each notebook was run apart from the raw EEG (61 and 58 minutes)/each notebook was run separately, from the raw EEG (61 and 58 minutes)/' -e "s/The dataset holds 28 controls where the paper states 30, as does the feature table in the paper's repository/The dataset and the feature table in the paper's repository hold 28 controls, where the paper states 30/" $TMPDIR/n.txt
(printf '# vered-2026, Vered et al. 2026\n\n'; fold -s -w 79 $TMPDIR/n.txt | sed 's/ *$//') > docs/pilot-notes/vered-2026-01.md
cat > summaries/vered-2026-01.md <<'E'
The three EEG subtypes of Parkinson's disease largely showed their reported profiles in this data, but the choice of three clusters and their robustness across algorithms did not fully hold up. With the published settings, the subtypes differed in spectral power, aperiodic exponent and signal complexity, and were similar in age and, less firmly, motor severity. K-Means scored better with two clusters than three, and DBSCAN put all 116 patients in one cluster, possibly because the paper does not state its UMAP version. Color Trails part 2 differed between subtypes as reported, while the MoCA difference narrowly missed significance and depended on the random seed. Genetic and gait results could not be tested, as the dataset lacks those measures.
E
wc -w summaries/vered-2026-01.md; cat docs/pilot-notes/vered-2026-01.md | head -75 | tail -30; grep -c 'separately, from' $TMPDIR/n.txt; grep -c "hold 28 controls" $TMPDIR/n.txt
```

```
33
119 summaries/vered-2026-01.md
the silhouette by 0.0471, about as much as permuting a feature, so the
evenness of importance over regions is close to guaranteed. Round 2 found that
the text on the GMM and DBSCAN searches gave other numbers than the notebooks
it read, among them that three GMM components win all four refits, where its
copy gave one of four. The cause was the processor, as that copy had run on
another kind, and the record now gives both sets of values and a finding that
the published procedure does not give the same clusters on every machine. The
author's final run took 54 and 57 minutes for the two notebooks, and 25 to 29
of the 100 GMM candidates on UMAP failed to fit in some subsample and were
excluded. In the first revision a clean run of the whole entry was cut off by
a two-hour limit on one command, and in the second each notebook was run
separately, from the raw EEG (61 and 58 minutes), so there is no clean-run
stamp for the whole entry.

Genetic status (LRRK2, GBA1, idiopathic), gait speed, CTT1 and the serial-7
count, which the paper analyses, are not in the dataset, so ten claims cannot
be tested and two only in part (major). The column `ctt` is described as Color
Trails Test time without saying which of the two parts it holds; the authors'
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
sed -i -e "s/The author's final run took 54 and 57 minutes for the two notebooks/The two notebooks ran in 54 and 57 minutes at first/" $TMPDIR/n.txt
(printf '# vered-2026, Vered et al. 2026\n\n'; fold -s -w 79 $TMPDIR/n.txt | sed 's/ *$//') > docs/pilot-notes/vered-2026-01.md
cat docs/pilot-notes/vered-2026-01.md; git status --short docs summaries attempts claims entries
```

```
# vered-2026, Vered et al. 2026

Eighteen claims reproduced on the dataset, 12 partially, six not reproduced
and 10 blocked, all for missing data. Thirty-three outcomes rest on an
assumption, all on the version of umap-learn (0.5.7), which the paper does not
give, and six change with the random seed. The first verification round agreed
with 45 of the 46 outcomes and gave `dbscan-clinical-profile` as not
reproduced where the record had blocked; the author took it. The second round
agreed with all 46, and nothing was proposed after it, so there was no third
round. It pins version 1.0.2, where the paper cites 1.0.0. The paper, Vered et
al., "Electroencephalography-Based Clustering Reveals Robust
Neurophysiological Subtypes in Parkinson's Disease" (Movement Disorders,
doi:10.1002/mds.70348), clusters 116 patients with PD on spectral power,
aperiodic exponent and complexity of 64-channel EEG at seated rest and during
treadmill walking, and reports three K-Means subtypes (PD-0, PD-1 and PD-2)
that differ in EEG, cognition and genetic composition but not in age, disease
duration or motor severity. The claims were written from the version of record
and the text of its supplement, without main Figures 1 to 4, and the paper's
two code repositories were read for the settings; the preprocessing was
rewritten from MATLAB in Python, and the features correlate at 0.995 or more
[... 88 more lines not kept]
```

**Agent**

The dataset has no entry in `targets/dandisets.json`, which lists only DANDI datasets, so the notes say nothing about a CatalystNeuro conversion.

# vered-2026, Vered et al. 2026

Eighteen claims reproduced on the dataset, 12 partially, six not reproduced and 10 blocked, all for missing data. Thirty-three outcomes rest on an assumption, all on the version of umap-learn (0.5.7), which the paper does not give, and six change with the random seed. The first verification round agreed with 45 of the 46 outcomes and gave `dbscan-clinical-profile` as not reproduced where the record had blocked; the author took it. The second round agreed with all 46, and nothing was proposed after it, so there was no third round. It pins version 1.0.2, where the paper cites 1.0.0. The paper, Vered et al., "Electroencephalography-Based Clustering Reveals Robust Neurophysiological Subtypes in Parkinson's Disease" (Movement Disorders, doi:10.1002/mds.70348), clusters 116 patients with PD on spectral power, aperiodic exponent and complexity of 64-channel EEG at seated rest and during treadmill walking, and reports three K-Means subtypes (PD-0, PD-1 and PD-2) that differ in EEG, cognition and genetic composition but not in age, disease duration or motor severity. The claims were written from the version of record and the text of its supplement, without main Figures 1 to 4, and the paper's two code repositories were read for the settings; the preprocessing was rewritten from MATLAB in Python, and the features correlate at 0.995 or more over participants with the authors' own table. The EEG claims and those on age, sex, disease characteristics, UPDRS, MoCA and CTT2 could be tested; those on gait speed, CTT1, serial-7 subtractions and genetic status could not. With the published settings the clusters differ in relative power, exponent and complexity in both conditions, though they were formed from these features, and complexity is lowest in PD-1 and highest in PD-0. The number of clusters is less secure: K-Means has a higher silhouette with two clusters than with three (0.489 against 0.422) under all five seeds, with final sizes of 38, 38 and 40 against the paper's 41, 40 and 35, and GMM prefers three components in the main search but not firmly. DBSCAN puts all 116 patients in one cluster under every random state, where the paper has two clusters and seven noise patients, which decides four of the six claims not reproduced. The same settings on the UMAP embedding stored in the authors' model file give two clusters (77 and 28, with 11 noise), so the failure comes from the UMAP fit and not the features, and it may belong to the assumed version: 0.6.1 gave clusters like the paper's in a trial not run in the notebook, but the authors' model files lack attributes that 0.6.1 has. CTT2 differs between the K-Means clusters (corrected p = 0.0048) and MoCA does not (p = 0.061), but MoCA does in 67 of 100 random states and with the authors' assignments (p = 0.030). The absence of a difference in motor severity fails in 32 of 100 random states, and that in absolute power during walking holds on a linear scale only and rests on three extreme recordings. Round 1, which was not blind because summary tables with outcomes remained in the notebooks, found that the permutation importance holds a constant cost of projecting changed data through UMAP; in reply a control with nothing permuted was added, which drops the silhouette by 0.0471, about as much as permuting a feature, so the evenness of importance over regions is close to guaranteed. Round 2 found that the text on the GMM and DBSCAN searches gave other numbers than the notebooks it read, among them that three GMM components win all four refits, where its copy gave one of four. The cause was the processor, as that copy had run on another kind, and the record now gives both sets of values and a finding that the published procedure does not give the same clusters on every machine. The two notebooks ran in 54 and 57 minutes at first, and 25 to 29 of the 100 GMM candidates on UMAP failed to fit in some subsample and were excluded. In the first revision a clean run of the whole entry was cut off by a two-hour limit on one command, and in the second each notebook was run separately, from the raw EEG (61 and 58 minutes), so there is no clean-run stamp for the whole entry.

Genetic status (LRRK2, GBA1, idiopathic), gait speed, CTT1 and the serial-7 count, which the paper analyses, are not in the dataset, so ten claims cannot be tested and two only in part (major). The column `ctt` is described as Color Trails Test time without saying which of the two parts it holds; the authors' published assignments give the CTT2 means of Table S6 on it, so it is CTT2 in seconds (major). Three walking recordings (PDM051, PDM045 and PDM024) have a 4 to 40 Hz power after cleaning of about 1,670,000, 22,000 and 1,200 square microvolts, where the median recording has 23, and nothing marks them (major). The other findings on the data are minor. Four walking recordings are much longer than the 4 minutes of the protocol (PDM051 2167 s, PDM005 907 s, PDM064 483 s, PDM045 453 s), with no note on which part is the task. The dataset and the feature table in the paper's repository hold 28 controls, where the paper states 30. Seven patients have a MoCA below the inclusion limit of 21 and PDM016 is 39, below the age limit of 40, and the README gives Hoehn and Yahr 3 or less where the paper gives 2 or less. In the UPDRS item table the id PD006 should probably be PD0006, and PDM073 is not in `participants.tsv`. The four EOG channels and the all-zero reference are typed as EEG in all 277 channel files. In the paper, the difference in genetic composition is called significant at P = 0.055, PD-1 and PD-0 are both given lower alpha power than the other clusters, and the supplement chooses the number of GMM components by the log-likelihood of the left-out patient where the code uses the BIC. The published assignments are not recovered from the authors' own feature table with the published settings and umap-learn 0.5.7 (ARI 0.77 for K-Means, 0.67 for GMM and 0 for DBSCAN), and the toolkit's line noise criterion rejects no electrode, as the all-zero reference makes the median noise ratio undefined, so 366 electrodes over the limit are kept. The questions put to the paper's authors are which version of umap-learn was used and on which system, why three K-Means clusters were chosen over two, whether Figure 2A shows absolute or relative power, by which test and on what scale absolute power during walking was compared, how the scalp maps were judged similar, how many permutation trials were run and what the regional SD is taken over, and what the asterisks of Figure S8 compare. The author asked a reader no questions.

The author's points on the protocol: any edit to the prose forces a full rerun of almost two hours; each notebook streams its own data, so the 29-minute preprocessing had to run twice under the 60-minute limit; the trial counts the criteria require clash with that limit, and DBSCAN got 5 trials per subsample and not 50; five seeds are too costly for the searches, so the extra seeds cover K-Means and GMM on every eighth patient and the DBSCAN search used one; seeds per claim do not fit claims that share an analysis; running every reading fails for library versions, as one locked environment holds one version of UMAP; it does not say whether a claim with some measures missing is blocked, and such claims were blocked unless the criterion covers a partial result; `measured` needs one number per expected value, so it was left out where values are missing; it is unclear whether `assumed` applies when the criterion itself makes the assumption, and it was set; and `runtime_minutes` is part of the run's hash, so correcting it would force a rerun.

---

The three EEG subtypes of Parkinson's disease largely showed their reported profiles in this data, but the choice of three clusters and their robustness across algorithms did not fully hold up. With the published settings, the subtypes differed in spectral power, aperiodic exponent and signal complexity, and were similar in age and, less firmly, motor severity. K-Means scored better with two clusters than three, and DBSCAN put all 116 patients in one cluster, possibly because the paper does not state its UMAP version. Color Trails part 2 differed between subtypes as reported, while the MoCA difference narrowly missed significance and depended on the random seed. Genetic and gait results could not be tested, as the dataset lacks those measures.

## End of run

13 turns, 1 minutes, $1.37 at API prices, result: success.
