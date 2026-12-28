# ammann-2025 · recorder · run 52087068699

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "=== $f"; cat $f; done; python tools/readme_row.py ammann-2025; ls -la transcripts/ammann-2025 summaries | head -60; wc attempts/ammann-2025-01.yaml claims/ammann-2025.yaml
```

```
<persisted-output>
Output too large (39KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/17b29b49-3bd7-4ffa-a334-4d0b3e7709d5/tool-results/bu839etmx.txt

Preview (first 2KB):
=== docs/pilot-notes/adams-2017-01.md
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
cat attempts/ammann-2025-01.yaml; python3 -c "
import json
d=json.load(open('targets/dandisets.json'))
def w(o):
  if isinstance(o,dict):
    if '15053174' in json.dumps(o) and not any(isinstance(v,(dict,list)) and '15053174' in json.dumps(v) for v in o.values()): print(json.dumps(o,indent=1))
    else: [w(v) for v in o.values()]
  elif isinstance(o,list): [w(v) for v in o]
w(d)"
```

**Agent calls Bash**

```bash
cat claims/ammann-2025.yaml
```

**Agent calls Bash**

```bash
cd transcripts/ammann-2025; for f in *-report.md; do echo "=== $f"; cat $f; done
```

```
<persisted-output>
Output too large (51.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/17b29b49-3bd7-4ffa-a334-4d0b3e7709d5/tool-results/b1cuxvw2m.txt

Preview (first 2KB):
schema_version: 3
id: ammann-2025-01
datasets:
- archive: zenodo
  id: '15053174'
  version: '15053174'
  doi: 10.5281/zenodo.15053174
  relation: primary
paper: doi:10.1002/mds.30171
date: 2026-12-27
entry: ammann-2025
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 35 more lines not kept]
```

```
<persisted-output>
Output too large (55.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/17b29b49-3bd7-4ffa-a334-4d0b3e7709d5/tool-results/bsetj7bmv.txt

Preview (first 2KB):
# Claims for Ammann et al. (2025), "Motor Cortex Disinhibition Correlates with Olfactory
# Dysfunction in Parkinson's Disease", Movement Disorders, doi:10.1002/mds.30171.
#
# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-27, protocol as stated in docs/protocol.md.
#
# Text read: the open access full text of the published article from Europe PMC (PMC12160977, JATS
# flattened to paper/10.1002-mds.30171.txt), with its supplement: Data S1 (Supplementary Methods and
# Results, s002.docx) and Tables S1 and S2 (s003.docx). Table S2 is a picture inside s003.docx, so
# its text is not in the .txt; it was read by eye from the picture. The main text's figures were not
# available as images; only their legends were read. The dataset's title and description on Zenodo
# were read; none of its files was opened or listed.
#
# Code: the paper links none. It says only that the MEP analysis was automated in MATLAB and the
# statistics were run in JASP 0.18.
#
[... 11 more lines not kept]
```

```
<persisted-output>
Output too large (31.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/17b29b49-3bd7-4ffa-a334-4d0b3e7709d5/tool-results/b684dj4gy.txt

Preview (first 2KB):
=== author-report.md
The attempt on Ammann et al. (2025) is finished: of 30 claims, 12 are reproduced, 3 partially reproduced and 15 blocked. The blocked claims all need age, gender, levodopa status or lateralized motor scores, which the deposit lacks. The entry passes `entry.py all` with 0 errors, and the handover is built. The record is `attempts/ammann-2025-01.yaml`.

## 1. Outcomes

| Claim | Outcome | Key numbers (paper in brackets) |
|---|---|---|
| `tables2-rmt-test-amplitude-similar` | Reproduced | BF+0 0.35 for RMT (0.26), 0.58 for test MEP (0.54) |
| `fig2ab-isi-similar` | Reproduced | BFincl 0.24 or 0.16 in patients (0.22), 0.35 or 0.19 in controls (0.25), by ANOVA reading |
| `fig2-hemispheres-similar` | Reproduced | BFincl 0.48 or 0.42 in patients (0.41), 0.81 or 0.67 in controls (0.78) |
| `fig2c-sici-reduced-in-pd` | Reproduced | SICI -39.8 against -58.6%, BF+0 3.57 (3.33) |
| `fig2d-sici-updrs-no-correlation` | Reproduced | r 0.15, tau 0.13 (same) |
| `fig3a-sst12-lower-in-pd` | Reproduced | BF-0 7.98e4 (same) |
| `fig3b-deficit-not-item-specific` | Reproduced | Interaction BFincl 0.0069 (0.007) |
| `anosmia-proportions` | Partial | Patients 51.1% (same), controls 5.7% (9.3%) |
| `fig3c-sst12-updrs-no-correlation` | Reproduced | r -0.16, tau -0.07 (same) |
[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
cd  for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "=== $f"; cat $f; done | head -c 28000
```

```
=== docs/pilot-notes/adams-2017-01.md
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
finger movement while typing" (PLoS ONE 12(11):e0188226), computes 27 hold
time and latency features from keystrokes that 217 people with and without
PD logged at home with the Tappy app, passes them through LDA and an
[... 369 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/17b29b49-3bd7-4ffa-a334-4d0b3e7709d5/tool-results/b1cuxvw2m.txt"
}
```

```
1	schema_version: 3
2	id: ammann-2025-01
3	datasets:
4	- archive: zenodo
5	  id: '15053174'
6	  version: '15053174'
7	  doi: 10.5281/zenodo.15053174
8	  relation: primary
9	paper: doi:10.1002/mds.30171
10	date: 2026-12-27
11	entry: ammann-2025
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 883 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/17b29b49-3bd7-4ffa-a334-4d0b3e7709d5/tool-results/bsetj7bmv.txt"
}
```

```
1	# Claims for Ammann et al. (2025), "Motor Cortex Disinhibition Correlates with Olfactory
2	# Dysfunction in Parkinson's Disease", Movement Disorders, doi:10.1002/mds.30171.
3	#
4	# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
5	# 2026-12-27, protocol as stated in docs/protocol.md.
6	#
7	# Text read: the open access full text of the published article from Europe PMC (PMC12160977, JATS
8	# flattened to paper/10.1002-mds.30171.txt), with its supplement: Data S1 (Supplementary Methods and
9	# Results, s002.docx) and Tables S1 and S2 (s003.docx). Table S2 is a picture inside s003.docx, so
10	# its text is not in the .txt; it was read by eye from the picture. The main text's figures were not
11	# available as images; only their legends were read. The dataset's title and description on Zenodo
12	# were read; none of its files was opened or listed.
13	#
14	# Code: the paper links none. It says only that the MEP analysis was automated in MATLAB and the
15	# statistics were run in JASP 0.18.
16	#
17	# Data the paper used: 45 patients with early to mid-stage Parkinson's disease (PD; 17 women, 58.0
18	# +/- 10.3 years), of whom 20 were levodopa-naive, and 35 healthy controls (15 women, 57.4 +/- 12.0
19	# years). Patients were tested levodopa-naive or OFF medication for at least 12 h. For each hemisphere, EMG of
20	# the contralateral first dorsal interosseous (FDI) muscle at 5 kHz during TMS: test stimulus alone
[... 1079 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/17b29b49-3bd7-4ffa-a334-4d0b3e7709d5/tool-results/b684dj4gy.txt"
}
```

```
1	=== author-report.md
2	The attempt on Ammann et al. (2025) is finished: of 30 claims, 12 are reproduced, 3 partially reproduced and 15 blocked. The blocked claims all need age, gender, levodopa status or lateralized motor scores, which the deposit lacks. The entry passes `entry.py all` with 0 errors, and the handover is built. The record is `attempts/ammann-2025-01.yaml`.
3	
4	## 1. Outcomes
5	
6	| Claim | Outcome | Key numbers (paper in brackets) |
7	|---|---|---|
8	| `tables2-rmt-test-amplitude-similar` | Reproduced | BF+0 0.35 for RMT (0.26), 0.58 for test MEP (0.54) |
9	| `fig2ab-isi-similar` | Reproduced | BFincl 0.24 or 0.16 in patients (0.22), 0.35 or 0.19 in controls (0.25), by ANOVA reading |
10	| `fig2-hemispheres-similar` | Reproduced | BFincl 0.48 or 0.42 in patients (0.41), 0.81 or 0.67 in controls (0.78) |
11	| `fig2c-sici-reduced-in-pd` | Reproduced | SICI -39.8 against -58.6%, BF+0 3.57 (3.33) |
12	| `fig2d-sici-updrs-no-correlation` | Reproduced | r 0.15, tau 0.13 (same) |
13	| `fig3a-sst12-lower-in-pd` | Reproduced | BF-0 7.98e4 (same) |
14	| `fig3b-deficit-not-item-specific` | Reproduced | Interaction BFincl 0.0069 (0.007) |
15	| `anosmia-proportions` | Partial | Patients 51.1% (same), controls 5.7% (9.3%) |
16	| `fig3c-sst12-updrs-no-correlation` | Reproduced | r -0.16, tau -0.07 (same) |
17	| `fig4a-sici-sst12-all` | Reproduced | r -0.50, tau -0.34 (same) |
18	| `fig4b-sici-sst12-patients` | Reproduced | r -0.45, tau -0.32 (same) |
19	| `fig4c-sici-sst12-controls` | Reproduced | r -0.50, tau -0.30 (same) |
20	| `supp-facilitation-not-increased` | Reproduced | BF+0 0.22 for ICF (0.22), 0.095 for SICF (0.11) |
[... 333 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python tools/readme_row.py ammann-2025; ls transcripts/ammann-2025; ls -t summaries | head -5; wc -w summaries/*.md | tail -4; grep -n -B12 -A25 '15053174' targets/dandisets.json | head -80; git status --short
```

```
| [ZENODO:15053174](https://zenodo.org/records/15053174) | [Ammann et al. 2025](https://doi.org/10.1002/mds.30171) | 12 | 3 | 0 | 15 | [`ammann-2025`](entries/ammann-2025) |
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
verifier-1-report.md
verifier-1.md
verifier-2-report.md
verifier-2.md
zheng-2024-01.md
zheng-2026-01.md
zhu-2023-02.md
zhang-2022-01.md
zhuang-2025-01.md
[... 15 more lines not kept]
```

**Agent**

The dataset search returned nothing, so I'll check that file directly and read the rest of the fifth note.

**Agent calls Bash**

```bash
f=$(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | sed -n 4,5p); for x in $f; do echo "== $x"; tail -n 60 $x; done; echo; grep -n -i 'ammann\|mds.30171\|1505317' -r targets | cut -c1-600; python3 - <<'E'
import json
d=json.load(open('targets/dandisets.json'));print(type(d),len(d));x=d if isinstance(d,list) else list(d.items());print(str(x[0])[:900])
E
ls targets; cat summaries/zhuang-2025-01.md summaries/zynudheen-2026-01.md; ls docs/pilot-notes/ammann* summaries/ammann*; wc -w docs/pilot-notes/a*.md | head; cat questions/ammann-2025.yaml
```

```
== docs/pilot-notes/alasfour-2024-01.md
claims file names, that the reproductions rest on disjoint readings, that
region reading (a) took electrodes with zero weight, that the type III ANOVA
used treatment coding, and that reading O15 (b) ranks regions on accuracies
that include the test folds; in reply the main channel set became the
electrodes good on the participant's day with the fewest good electrodes, the
main region reading became O5 (a)(ii), a section on claims holding together and
per-day accuracies were added, and the bugs were fixed, which moved
`fig4-missing-rois` and `fig5-parietal-temporal-no-gamma` to reproduced and
`all-rois-but-inferior-parietal` to partially reproduced. Round 2 found
sentences the outputs did not support, among them that leaving out participant
04's day 3 changes nothing, when that check covered only the 12 Figure 2 and 5
claims under the main reading, which were corrected; in reply every judged
pipeline was rerun without that day, and `fig2-single-band-rois` then holds in
no reading, so its outcome rests on the day being kept. The author's session
took about 1 h 50 min, and the notebook ran in 21 min at first, 16 of them
streaming 89 GB, and 28.7 min at the end. The first full extraction crashed
after 15 min on a block past the end of a recording, which is how the clock
offset was found, and about 50 minutes of the first revision went to a hung
development run.
[... 165 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1755,1825p targets/zenodo.json; grep -c catalystneuro targets/zenodo.json targets/dandisets.json; grep -n "runtime\|wall\|seconds" entries/ammann-2025/* | cut -c1-200 | head
```

```
"papers": [
    {
     "doi": "10.1038/s41467-024-49226-9",
     "title": "Months-long tracking of neuronal ensembles spanning multiple brain areas with Ultra-Flexible Tentacle Electrodes",
     "relation": "isSupplementTo",
     "resource_type": "JournalArticle",
     "preprint": false
    }
   ],
   "catalystneuro": []
  },
  {
   "id": "15053174",
   "name": "Motor Cortex Disinhibition Correlates with Olfactory Dysfunction in Parkinson's Disease [Dataset]",
   "url": "https://zenodo.org/records/15053174",
   "doi": "10.5281/zenodo.15053174",
   "published_version": "15053174",
   "concept_id": "15053173",
   "concept_doi": "10.5281/zenodo.15053173",
   "version_ids": [
[... 55 more lines not kept]
```

**Agent calls Bash**

```bash
cat > docs/pilot-notes/ammann-2025-01.md <<'E'
# ammann-2025, Ammann et al. 2025

Twelve claims reproduced on the dataset, three partially reproduced, none not
reproduced and 15 blocked, 14 for missing data and one,
`fig4d-sici-sst12-levodopa-naive`, for insufficient metadata. Two outcomes, both
partial, rest on an assumption: `supp-icf-sst12-correlation`, on which hand was
the target in one recording of patient PD41, and `supp-sicf-sst12-correlation`,
on how intervals and test trials are pooled. Both verification rounds agreed
with all 30 outcomes, and nothing was proposed after the second, so there was no
third round. The verifier did not download the data in either round, so the
steps from the raw recordings are unchecked by it; in round 2 it recomputed the
subject-level t-tests and correlations from the rounded per-subject table. The
dataset is pinned at its one version, a single zip file. The paper, Ammann et
al., "Motor Cortex Disinhibition Correlates with Olfactory Dysfunction in
Parkinson's Disease" (Movement Disorders, doi:10.1002/mds.30171), measures
short-interval intracortical inhibition (SICI) with TMS in both hemispheres and
odour identification (SST-12) in 45 patients and 35 healthy controls, and
reports that patients have less inhibition and lower olfactory scores, that the
two go together in patients and in controls but neither goes with motor
severity, and that disease status does not moderate the relation but mediates
it better from SICI to olfaction than the reverse. The claims were written from
the full text, Data S1 and Tables S1 and S2, with only the legends of the main
figures; the paper links no code. The group differences and the correlations
could be tested and reproduce: SICI is -39.8% in patients against -58.6% in
controls (BF+0 = 3.57, printed 3.33), SST-12 is 6.60 against 9.34 points, and
SICI against SST-12 gives r = -0.501 across all subjects, -0.454 in patients
and -0.496 in controls. The SICI group difference is close to its bound of 3,
with 2.57 when the outlier is left out, and Pearson's r in patients depends on
leaving that outlier out, as the paper does (-0.278 with it, BF-0 = 1.88). Every
claim that needs age is blocked, among them the partial correlations, the
moderation and the mediation of Figure 5, and so are the claims on
levodopa-naive patients and on lateralized motor scores. The same analyses
without age are shown in the notebook and decide nothing. The three partial
outcomes are the anosmia shares, where patients match at 51.1% but controls give
5.7% against 9.3%; the ICF correlation, where all six coefficients fit but BF-0
across all subjects is 3.09 against a limit of 3; and the SICF correlation,
where the patients' r of -0.237 misses the bound of -0.243. Round 1 found that
SICF differs from the paper without explanation, with r = 0.20 in controls
against -0.01 printed, that the target hand is weakly supported in PD41's
more-affected recording, that the match of subjects to files was partly argued
in a circle, and that the claims file may be wrong to require age in
`supp-pd-not-moderator-facilitation`; in reply a per-subject table, SICF
diagnostics and results with PD41's other hand and without the subject were
added, the circular sentence was removed, and the point on age went to a reader
in `questions/ammann-2025.yaml`. With PD41's other hand, or without the subject,
the ICF claim would be not reproduced; no other outcome depends on it. Round 2
found that the 1.4 ms interval alone, or one test state alone, would meet the
full SICF criterion, which the text did not say; in reply 16 combinations of
interval and test trials were run, of which four meet it, and the two outcomes
were marked as assumed. The notebook ran in 80 s at first and about 75 s at the
end. During development the author briefly saved the zip and a file of decoded
traces to disk, against its instruction, and deleted both; the deletion of a
last small cache outside the repository was refused by the permission rules.

Age, gender, levodopa status and lateralized MDS-UPDRS-III are in neither the
spreadsheet nor the recordings, though the paper analyses all four, and 15 of
the 30 claims cannot be tested for this reason; one more column for each would
make them testable (major). The patients' resting motor thresholds by side do
not fit the recordings (major): taken with the hand recorded in the
more-affected files, they would make 21 of 39 patients left-handed, against 2 of
35 controls, and the ratio of the thresholds goes against the ratio of the
conditioning-pulse artifacts (r = -0.28 to -0.50), though the pulse was set at
80% of threshold. Some side labels are therefore likely to be wrong, but the
data do not show which; the mean of the two hemispheres, which the tested claim
uses, is not affected. The other findings on the data are minor. The eight
stimulation conditions are labelled only "State 1" to "State 8" with no key, and
were identified from the stimulus artifacts: 1 and 8 are the test stimulus
alone, 2 and 3 SICI at 2 and 3 ms, 4 ICF at 10 ms, and 5 to 7 SICF at 1.2, 1.4
and 1.6 ms, an order that shows in 155 of the 160 recordings. The stimulated
hemisphere is not named either and was read from which hand muscle responds. The
spreadsheet codes of eight controls name no file, and only 3 of the 45 patients'
codes name a file exactly, though subjects can be matched by prefix and number.
In the paper, the 9.3% of controls with anosmia is no whole number of 35
subjects, and the deposited scores give 2 of 35. Two questions are put to the
paper's authors: which trials and intervals enter SICF, with whether the SICI
outlier was left out of the ICF and SICF correlations, and which hand was the
target in PD41's more-affected recording.

The author's points on the protocol: a condition code with no key fits both
major, as it has no definition, and minor, as the data make it clear, and it was
rated minor; `data_missing` and `metadata_insufficient` both fit a subgroup that
is present but not labelled, and the second was used; there is no rule for a
criterion with three regressions when only one can be run, and the claim was
blocked with that regression shown; it does not say whether to show analyses
that lack a missing covariate, which were put in a separate cell that decides
nothing; a Bayes factor of 3.09 against a limit of 3 changes the outcome though
all six coefficients match, and the criterion was applied as written; and it
bars downloads to disk but does not mention caches of derived values during
development.
E
cat > summaries/ammann-2025-01.md <<'E'
The paper's central finding holds up in this data: weaker motor cortex inhibition (SICI) goes with a poorer sense of smell, in Parkinson's patients (r = -0.45) and in healthy controls (r = -0.50). Patients also had less inhibition and lower smell scores than controls, though the evidence for the inhibition difference is only just moderate, and neither measure tracked motor severity. Whether the link survives correction for age, and whether disease status moderates or mediates it, could not be tested because the dataset gives no ages. The link in levodopa-naive patients could not be tested either, as they are not labelled. Supplementary correlations of smell with intracortical facilitation reproduced only in part.
E
wc -w summaries/ammann-2025-01.md docs/pilot-notes/ammann-2025-01.md; grep -n -i 'rather\|—\|\*\*' summaries/ammann-2025-01.md docs/pilot-notes/ammann-2025-01.md; awk 'length>81' docs/pilot-notes/ammann-2025-01.md; git status --short docs summaries
```

```
113 summaries/ammann-2025-01.md
1106 docs/pilot-notes/ammann-2025-01.md
1219 total
?? docs/pilot-notes/ammann-2025-01.md
?? summaries/ammann-2025-01.md
```

**Agent**

Both files are written, and nothing is committed. The dataset is not in `targets/dandisets.json`. Its entry is in `targets/zenodo.json`, where the `catalystneuro` field is empty, so the notes leave out the CatalystNeuro sentence.

## `docs/pilot-notes/ammann-2025-01.md`

# ammann-2025, Ammann et al. 2025

Twelve claims reproduced on the dataset, three partially reproduced, none not reproduced and 15 blocked, 14 for missing data and one, `fig4d-sici-sst12-levodopa-naive`, for insufficient metadata. Two outcomes, both partial, rest on an assumption: `supp-icf-sst12-correlation`, on which hand was the target in one recording of patient PD41, and `supp-sicf-sst12-correlation`, on how intervals and test trials are pooled. Both verification rounds agreed with all 30 outcomes, and nothing was proposed after the second, so there was no third round. The verifier did not download the data in either round, so the steps from the raw recordings are unchecked by it; in round 2 it recomputed the subject-level t-tests and correlations from the rounded per-subject table. The dataset is pinned at its one version, a single zip file. The paper, Ammann et al., "Motor Cortex Disinhibition Correlates with Olfactory Dysfunction in Parkinson's Disease" (Movement Disorders, doi:10.1002/mds.30171), measures short-interval intracortical inhibition (SICI) with TMS in both hemispheres and odour identification (SST-12) in 45 patients and 35 healthy controls, and reports that patients have less inhibition and lower olfactory scores, that the two go together in patients and in controls but neither goes with motor severity, and that disease status does not moderate the relation but mediates it better from SICI to olfaction than the reverse. The claims were written from the full text, Data S1 and Tables S1 and S2, with only the legends of the main figures; the paper links no code. The group differences and the correlations could be tested and reproduce: SICI is -39.8% in patients against -58.6% in controls (BF+0 = 3.57, printed 3.33), SST-12 is 6.60 against 9.34 points, and SICI against SST-12 gives r = -0.501 across all subjects, -0.454 in patients and -0.496 in controls. The SICI group difference is close to its bound of 3, with 2.57 when the outlier is left out, and Pearson's r in patients depends on leaving that outlier out, as the paper does (-0.278 with it, BF-0 = 1.88). Every claim that needs age is blocked, among them the partial correlations, the moderation and the mediation of Figure 5, and so are the claims on levodopa-naive patients and on lateralized motor scores. The same analyses without age are shown in the notebook and decide nothing. The three partial outcomes are the anosmia shares, where patients match at 51.1% but controls give 5.7% against 9.3%; the ICF correlation, where all six coefficients fit but BF-0 across all subjects is 3.09 against a limit of 3; and the SICF correlation, where the patients' r of -0.237 misses the bound of -0.243. Round 1 found that SICF differs from the paper without explanation, with r = 0.20 in controls against -0.01 printed, that the target hand is weakly supported in PD41's more-affected recording, that the match of subjects to files was partly argued in a circle, and that the claims file may be wrong to require age in `supp-pd-not-moderator-facilitation`; in reply a per-subject table, SICF diagnostics and results with PD41's other hand and without the subject were added, the circular sentence was removed, and the point on age went to a reader in `questions/ammann-2025.yaml`. With PD41's other hand, or without the subject, the ICF claim would be not reproduced; no other outcome depends on it. Round 2 found that the 1.4 ms interval alone, or one test state alone, would meet the full SICF criterion, which the text did not say; in reply 16 combinations of interval and test trials were run, of which four meet it, and the two outcomes were marked as assumed. The notebook ran in 80 s at first and about 75 s at the end. During development the author briefly saved the zip and a file of decoded traces to disk, against its instruction, and deleted both; the deletion of a last small cache outside the repository was refused by the permission rules.

Age, gender, levodopa status and lateralized MDS-UPDRS-III are in neither the spreadsheet nor the recordings, though the paper analyses all four, and 15 of the 30 claims cannot be tested for this reason; one more column for each would make them testable (major). The patients' resting motor thresholds by side do not fit the recordings (major): taken with the hand recorded in the more-affected files, they would make 21 of 39 patients left-handed, against 2 of 35 controls, and the ratio of the thresholds goes against the ratio of the conditioning-pulse artifacts (r = -0.28 to -0.50), though the pulse was set at 80% of threshold. Some side labels are therefore likely to be wrong, but the data do not show which; the mean of the two hemispheres, which the tested claim uses, is not affected. The other findings on the data are minor. The eight stimulation conditions are labelled only "State 1" to "State 8" with no key, and were identified from the stimulus artifacts: 1 and 8 are the test stimulus alone, 2 and 3 SICI at 2 and 3 ms, 4 ICF at 10 ms, and 5 to 7 SICF at 1.2, 1.4 and 1.6 ms, an order that shows in 155 of the 160 recordings. The stimulated hemisphere is not named either and was read from which hand muscle responds. The spreadsheet codes of eight controls name no file, and only 3 of the 45 patients' codes name a file exactly, though subjects can be matched by prefix and number. In the paper, the 9.3% of controls with anosmia is no whole number of 35 subjects, and the deposited scores give 2 of 35. Two questions are put to the paper's authors: which trials and intervals enter SICF, with whether the SICI outlier was left out of the ICF and SICF correlations, and which hand was the target in PD41's more-affected recording.

The author's points on the protocol: a condition code with no key fits both major, as it has no definition, and minor, as the data make it clear, and it was rated minor; `data_missing` and `metadata_insufficient` both fit a subgroup that is present but not labelled, and the second was used; there is no rule for a criterion with three regressions when only one can be run, and the claim was blocked with that regression shown; it does not say whether to show analyses that lack a missing covariate, which were put in a separate cell that decides nothing; a Bayes factor of 3.09 against a limit of 3 changes the outcome though all six coefficients match, and the criterion was applied as written; and it bars downloads to disk but does not mention caches of derived values during development.

## `summaries/ammann-2025-01.md`

The paper's central finding holds up in this data: weaker motor cortex inhibition (SICI) goes with a poorer sense of smell, in Parkinson's patients (r = -0.45) and in healthy controls (r = -0.50). Patients also had less inhibition and lower smell scores than controls, though the evidence for the inhibition difference is only just moderate, and neither measure tracked motor severity. Whether the link survives correction for age, and whether disease status moderates or mediates it, could not be tested because the dataset gives no ages. The link in levodopa-naive patients could not be tested either, as they are not labelled. Supplementary correlations of smell with intracortical facilitation reproduced only in part.

## End of run

13 turns, 1 minutes, $1.00 at API prices, result: success.
