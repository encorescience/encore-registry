# chu-2014 · recorder · run 51022112056

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5 | while read f; do echo "=== $f"; cat "$f"; done; echo; echo "=== knierim"; head -n 1 docs/pilot-notes/knierim-2000-02.md; python tools/readme_row.py chu-2014; ls -la transcripts/chu-2014 attempts/chu* summaries | head -60
```

**Agent calls Bash**

```bash
cat attempts/chu-2014-01.yaml; grep -n -i -B3 -A25 'pvc-5"' targets/dandisets.json
```

```
<persisted-output>
Output too large (40.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/bbd2712b-ee8e-41ee-a42f-783274528d26/tool-results/b7lrua8pb.txt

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
cat claims/chu-2014.yaml
```

```
<persisted-output>
Output too large (109.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/bbd2712b-ee8e-41ee-a42f-783274528d26/tool-results/byvxkj6gy.txt

Preview (first 2KB):
schema_version: 3
id: chu-2014-01
datasets:
- archive: crcns
  id: pvc-5
  version: unversioned
  doi: 10.6080/K0J1012K
  relation: primary
paper: doi:10.1016/j.visres.2014.01.008
date: 2026-12-22
entry: chu-2014
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 35 more lines not kept]
```

```
<persisted-output>
Output too large (73.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/bbd2712b-ee8e-41ee-a42f-783274528d26/tool-results/bpry3of17.txt

Preview (first 2KB):
# Claims for Chu, Chien & Hung (2014), "Tuning dissimilarity explains short distance decline of
# spontaneous spike correlation in macaque V1", Vision Research 96, 113-132,
# doi:10.1016/j.visres.2014.01.008, on CRCNS data set pvc-5.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-22,
# protocol as stated in docs/protocol.md.
#
# Text read: paper/10.1016-j.visres.2014.01.008.txt, main text, Methods, tables and legends. Its
# header calls it the version of record; its pages are the publisher's "article in press" proof
# (4 February 2014, 20 pages). The proof's line numbers fall inside the sentences and words broken
# at a line end have lost their hyphen, so quotes are cut with "..." at line ends.
# Not read: the supplementary material (Figs S1 to S3), which is cited but not supplied. The main
# text carries every number used here and the whole Methods; only figs1-temporal-cutoff,
# figs2-evoked-vs-spontaneous, od-third-monkey and part of fig8-layer4-od lean on it, and each says
# so. The first reader could not render the PDF and saw no figure. The check of 2026-12-22 rendered it
# (PyMuPDF) and read Figures 1 to 11; values read off a figure are approximate and are said to be so.
# The data description (paper/pvc-5.data-description.txt) was read only to know what the data set
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
for f in transcripts/chu-2014/*report.md; do echo "=== $f"; cat "$f"; done
```

```
<persisted-output>
Output too large (40.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/bbd2712b-ee8e-41ee-a42f-783274528d26/tool-results/bp44sja3n.txt

Preview (first 2KB):
=== transcripts/chu-2014/author-report.md
# Attempt on Chu, Chien & Hung 2014 (CRCNS pvc-5)

The attempt is complete through step 6. The last full `all` run passed with 0 errors, the handover is written, and a final `check` also gives 0 errors. Nothing is committed.

The deposit holds only monkey M1, so every outcome speaks for M1 alone.

## 1. Outcomes

The 54 claims split into 14 reproduced, 12 partial, 14 not reproduced and 14 blocked. (A) means the outcome rests on an assumption, (S) that it changes with the seed.

| Outcome | Claims |
|---|---|
| Reproduced (14) | `fig1de-od-depth` (A), `fig1f-od-similarity-skew`, `fig2g-3g-4h-unimodal-similarities`, `fig5-similarity-declines-with-distance`, `firing-rates`, `fig7-significant-fraction`, `fig6jk-cp-declines`, `fig9bd-auc-above-chance`, `fig9bd-auc-above-shuffled`, `pair-cv-slightly-better`, `color-strongest-predictor`, `cv-distance-single-factor` (A), `fig11ef-distance-adds-nothing` (S), `distance-equal-sampling` |
| Partial (12) | `sample-units-pairs`, `table3-similarity-scores`, `fig10ab-factor-correlations`, `fig8-od-pair-types` (A), `fig8-layer4-od` (A), `fig8-depth` (A), `table1-od-non-significant`, `table1-cs-single-factor-variance` (A), `table1-best-predictors` (S), `fig11ad-order-of-factors` (S), `model-selection-three-factors`, `table2-likelihood-ratio` |
| Not reproduced (14) | `fig6hi-raw-peak-declines`, `fig6lm-cs-weak-decline` (A), `fig9ac-cp-explained-variance`, `cs-explained-variance`, `cp-goodness-of-fit`, `cs-shuffled-near-chance`, `table1-cp-single-factor-variance`, `table1-single-factor-betas`, `table1-combined-betas`, `fig11ef-tunings-add` (S), `fig10cd-reduced-additivity`, `vertical-diagonal-distance` (A), `table3-reduced-model-variance`, `table3-reduced-betas` (
[... 2 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/bbd2712b-ee8e-41ee-a42f-783274528d26/tool-results/b7lrua8pb.txt",
 "allow_large": true
}
```

```
1	=== docs/pilot-notes/adams-2017-01.md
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
[... 554 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/bbd2712b-ee8e-41ee-a42f-783274528d26/tool-results/bp44sja3n.txt",
 "allow_large": true
}
```

```
1	=== transcripts/chu-2014/author-report.md
2	# Attempt on Chu, Chien & Hung 2014 (CRCNS pvc-5)
3	
4	The attempt is complete through step 6. The last full `all` run passed with 0 errors, the handover is written, and a final `check` also gives 0 errors. Nothing is committed.
5	
6	The deposit holds only monkey M1, so every outcome speaks for M1 alone.
7	
8	## 1. Outcomes
9	
10	The 54 claims split into 14 reproduced, 12 partial, 14 not reproduced and 14 blocked. (A) means the outcome rests on an assumption, (S) that it changes with the seed.
11	
12	| Outcome | Claims |
13	|---|---|
14	| Reproduced (14) | `fig1de-od-depth` (A), `fig1f-od-similarity-skew`, `fig2g-3g-4h-unimodal-similarities`, `fig5-similarity-declines-with-distance`, `firing-rates`, `fig7-significant-fraction`, `fig6jk-cp-declines`, `fig9bd-auc-above-chance`, `fig9bd-auc-above-shuffled`, `pair-cv-slightly-better`, `color-strongest-predictor`, `cv-distance-single-factor` (A), `fig11ef-distance-adds-nothing` (S), `distance-equal-sampling` |
15	| Partial (12) | `sample-units-pairs`, `table3-similarity-scores`, `fig10ab-factor-correlations`, `fig8-od-pair-types` (A), `fig8-layer4-od` (A), `fig8-depth` (A), `table1-od-non-significant`, `table1-cs-single-factor-variance` (A), `table1-best-predictors` (S), `fig11ad-order-of-factors` (S), `model-selection-three-factors`, `table2-likelihood-ratio` |
16	| Not reproduced (14) | `fig6hi-raw-peak-declines`, `fig6lm-cs-weak-decline` (A), `fig9ac-cp-explained-variance`, `cs-explained-variance`, `cp-goodness-of-fit`, `cs-shuffled-near-chance`, `table1-cp-single-factor-variance`, `table1-single-factor-betas`, `table1-combined-betas`, `fig11ef-tunings-add` (S), `fig10cd-reduced-additivity`, `vertical-diagonal-distance` (A), `table3-reduced-model-variance`, `table3-reduced-betas` (A, S) |
17	| Blocked, data missing (14) | `double-detections`, `figs1-temporal-cutoff`, `strf-sta-stc-counts`, `color-tuned-cells`, `fig4fg-hue-luminance-preference`, `figs2-evoked-vs-spontaneous
[... 397 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/bbd2712b-ee8e-41ee-a42f-783274528d26/tool-results/byvxkj6gy.txt",
 "allow_large": true
}
```

```
1	schema_version: 3
2	id: chu-2014-01
3	datasets:
4	- archive: crcns
5	  id: pvc-5
6	  version: unversioned
7	  doi: 10.6080/K0J1012K
8	  relation: primary
9	paper: doi:10.1016/j.visres.2014.01.008
10	date: 2026-12-22
11	entry: chu-2014
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 1804 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/bbd2712b-ee8e-41ee-a42f-783274528d26/tool-results/bpry3of17.txt",
 "allow_large": true
}
```

```
1	# Claims for Chu, Chien & Hung (2014), "Tuning dissimilarity explains short distance decline of
2	# spontaneous spike correlation in macaque V1", Vision Research 96, 113-132,
3	# doi:10.1016/j.visres.2014.01.008, on CRCNS data set pvc-5.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-22,
5	# protocol as stated in docs/protocol.md.
6	#
7	# Text read: paper/10.1016-j.visres.2014.01.008.txt, main text, Methods, tables and legends. Its
8	# header calls it the version of record; its pages are the publisher's "article in press" proof
9	# (4 February 2014, 20 pages). The proof's line numbers fall inside the sentences and words broken
10	# at a line end have lost their hyphen, so quotes are cut with "..." at line ends.
11	# Not read: the supplementary material (Figs S1 to S3), which is cited but not supplied. The main
12	# text carries every number used here and the whole Methods; only figs1-temporal-cutoff,
13	# figs2-evoked-vs-spontaneous, od-third-monkey and part of fig8-layer4-od lean on it, and each says
14	# so. The first reader could not render the PDF and saw no figure. The check of 2026-12-22 rendered it
15	# (PyMuPDF) and read Figures 1 to 11; values read off a figure are approximate and are said to be so.
16	# The data description (paper/pvc-5.data-description.txt) was read only to know what the data set
17	# is meant to hold; no claim or criterion comes from it.
18	# Code: the paper links none. It names only the deposit at http://crcns.org/.
19	# p-values printed as powers of ten (10^-5, 10^-10, 10^-18, 10^-30, and 1.4*e-07 in Figure 6I) have
20	# a garbled or unusual form in the text, so the checker reports them; they were confirmed by reading.
[... 1365 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i 'pvc-5\|pvc5\|K0J1012K' targets/dandisets.json | cut -c1-400; python3 -c "
import json;d=json.load(open('targets/dandisets.json'));print(type(d),len(d), list(d)[:5] if isinstance(d,dict) else d[0])" | cut -c1-900; ls targets; cat summaries/README.md; for f in alonso-2020 aimon-2019 allen-2026 asari-2009; do echo; echo "== $f"; cat summaries/$f-01.md; done; ls docs/pilot-notes | grep -i chu; git status --short | head
```

```
<class 'dict'> 5 ['schema_version', 'generated', 'source', 'counts', 'targets']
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
# Attempt summaries

One file per attempt, `summaries/<attempt id>.md`: a paragraph of at most five sentences, written by the recorder (docs/agents/recorder.md, step 2) and shown at the top of the dataset's page.
[... 29 more lines not kept]
```

**Agent calls Bash**

```bash
cat > docs/pilot-notes/chu-2014-01.md <<'EOF'
# chu-2014, Chu et al. 2014

Fifteen claims reproduced on the dataset, 13 partially, 12 not reproduced and
14 blocked, all for missing data. The deposit holds one of the paper's two main
monkeys, M1, so every outcome speaks for M1 alone. Twelve outcomes rest on an
assumption, among them the sign of the ocular dominance (OD) index and the
reading of a p-value "with cross-validation" as the median over the training
fits, and five change with the seed. The first verification round agreed with
49 of the 54 outcomes. The author took three of its five objections, moving
`fig6hi-raw-peak-declines` and `fig6lm-cs-weak-decline` from not reproduced to
partially reproduced and `table1-od-non-significant` from partially reproduced
to reproduced, and kept `firing-rates` as reproduced and `fig8-od-pair-types`
as partially reproduced. The second round agreed with all 54, and nothing was
proposed after it, so there was no third round. CRCNS pvc-5 is recorded as
`unversioned`. The paper, Chu, Chien and Hung, "Tuning dissimilarity explains
short distance decline of spontaneous spike correlation in macaque V1" (Vision
Research 96:113-132), records spontaneous activity in V1 of anesthetized
macaques with 64-site arrays and fits generalized linear models of correlation
probability (CP) and correlation strength (CS) on the similarity of OD,
SF/phase/orientation, spatiotemporal receptive field (STRF) and color tuning
and on horizontal distance; it reports that both tuning similarity and
correlation fall with distance, and that distance adds nothing once tuning is
included. The claims were written from the publisher's article in press proof
without the supplement (Figures S1 to S3), and the paper links no code. Tuning
similarity and CP fall with distance (R = -0.969 for CP against -0.9), 441 of
2278 pairs are significant against 404, and the model ranks pairs above chance
(AUC 0.698 across cells and 0.712 across pairs, against 0.69 and 0.70) and
above shuffled data. The main claim, `fig11ef-distance-adds-nothing`,
reproduces on the deposited correlations, but the test is weak (80% power only
for 5.7 points of explained variance for CP and 26.6 for CS), and with
correlations recomputed from the spikes the paper's test finds a contribution
of distance to CS in 15 to 30 of 100 redraws, against 1 of 100 with the
deposited values. Explained variance across cells is 6.2% for CP and -6.7% for
CS, against 13.6% and 14.2%, and no variant reaches the paper's values for the
five-factor model across cells; across pairs it is 12.0% and 15.7%. The
goodness of fit, most model coefficients, the separate contribution of each
tuning (1 of 6 comparisons), the reduced additivity and the absence of an
effect of vertical and diagonal distance are not reproduced either. The blocked
claims need the second or third monkey or the recordings of the stimulus
blocks. Round 1 found that the log transform alone should not settle
`fig6lm-cs-weak-decline`, that the deposited significance and strengths differ
from the paper's stated method, that very small strengths might drive the CS
results, and that the criterion of `fig8-od-pair-types` asks for the most
contra-contra pairs where the paper says "many"; in reply most model claims
were rerun on recomputed correlations and without the smallest strengths, and
the last point went to a reader in `questions/chu-2014.yaml`, where it is still
open. Round 2 found 11 sentences the outputs did not support or that overstated
them, which were corrected, and the six model claims not yet rerun were
repeated; `distance-equal-sampling` would become not reproduced on recomputed
correlations. The author's run took about 50 minutes (05:20 to 06:10 UTC), and
the notebook ran in about 9.5 minutes at first, mostly the jitter test, and
18.5 minutes at the end. A first jitter code that was too slow and a first unit
matching that allowed invalid clusters were replaced before the final run.

The dataset holds one monkey and one recording block, the 15 min of spontaneous
activity; M2, the third monkey and the spikes of every stimulus block are
absent, and the tuning data exist only as pairwise similarities, which blocks
14 of the 54 claims (major). `SigPairs` marks 31 pairs as significant whose
corrected height is under 0.0005, less than the median of the pairs marked not
significant (0.00076), and at most 2 of them are significant when the test is
run on the deposited spikes; without them 410 significant pairs remain, near
the paper's 404, and with them the explained variance of strength across cells
is negative (major). The correlogram heights in `M1_CCG.mat` are not those the
paper's 1 ms bins give on the deposited spikes: the recomputed jitter-corrected
peak is 4 times the deposited one (median), and the deposited values fit a
correlogram smoothed over about 15 ms, which neither the paper nor the data
description mentions (major). In 39 pairs both heights are exactly 0, though
their spikes have 13 to 685 coincidences in the peak bin, so the zeros are
placeholders (major). The variable `Tag` is described as marking same-channel
pairs but is 1 for the 2196 pairs kept and 0 for 82, of which 61 are on
different channels and excluded without explanation (major). The mean
SF/phase/orientation similarity is 0.28 where Table 3 gives 0.17, so the files
may come from a different version of the analysis (major). One of the 68 units
is on channel 127, which has no spike file; the pair files do not say which
units a pair joins, though this can be recovered; the checkerboard and color
stimulus files do not describe the paper's stimuli; and 10 of the 95 sorted
clusters have more than 5% of interspike intervals under 2.5 ms, where the
paper says such clusters were sorted again (all minor). In the paper, the pair
counts are all the pairs that 68 and 50 units can form although same-channel
pairs and 101 double detections are said to be left out, and in Table 2 the
five-factor model has a lower log-likelihood than the three-factor model nested
in it, with printed p-values half of those of chi2(2). Six questions are put to
the paper's authors: how the splits across cells were drawn and explained
variance averaged over them, what a p-value with cross-validation is, whether
strength was log-transformed for Figure 6L and 6M and on which pairs, how the
spikes were jittered and the deposited heights computed, what limits separate
the OD classes and whether the OD index of each unit can be added, and whether
the 31 pairs were among the 404.

The author's points on the protocol: it has no rule for a two-monkey criterion
when one monkey is absent, and the M1 part was applied; `measured` needs one
value per expected value and allows no nulls, so only the M1 values were
listed; some two-part criteria have no rule for a partial result, and partial
was used when one part held; it is unclear how to score a significant change in
the opposite direction for a claim that a factor adds nothing; thresholds
counted over both monkeys had to be scaled to M1; it does not say whether
deposited or recomputed values decide, and the deposited ones were used; it
gives no guidance on recovering hidden variables, which was done for the OD
index as a stated assumption; the rule that finding cells load only what they
need conflicts with findings that need the matched units; it has no tie-break
for equally supported readings; and the dataset DOI was taken from
`targets/crcns.json`.
EOF
cat > summaries/chu-2014-01.md <<'EOF'
In the one monkey deposited, the paper's central finding held on the authors' own correlation values: spike correlation became less likely with cortical distance, and distance added nothing to a model that already had tuning similarity. This is less secure with correlations recomputed from the spikes, where some tests find that distance adds to correlation strength. The model identified correlated pairs better than chance but explained far less variance than reported (6.2% against 13.6% for correlation probability), possibly because the paper does not fully describe its cross-validation splits. The separate contributions of orientation, receptive field and color tuning mostly missed significance, in a test with little power. Agreement between monkeys could not be tested, as the second is not deposited.
EOF
wc -w summaries/chu-2014-01.md; awk 'length>79' docs/pilot-notes/chu-2014-01.md; grep -n -i 'rather\|—\|–\|\*\*' docs/pilot-notes/chu-2014-01.md summaries/chu-2014-01.md
grep -c 'assumed: true' attempts/chu-2014-01.yaml; grep -c 'seed_sensitive: true' attempts/chu-2014-01.yaml; git status --short docs summaries attempts claims entries
```

```
120 summaries/chu-2014-01.md
12
5
?? docs/pilot-notes/chu-2014-01.md
?? summaries/chu-2014-01.md
```

**Agent calls Bash**

```bash
sed -i 's/, in a test with little power\././; s/mostly missed significance/mostly missed significance in a weak test/; s/The model identified correlated pairs/The model picked out correlated pairs/; s/on the authors. own correlation values/on the deposited correlation values/' summaries/chu-2014-01.md; wc -w summaries/chu-2014-01.md; cat summaries/chu-2014-01.md; git status --short docs summaries attempts claims entries
```

```
118 summaries/chu-2014-01.md
In the one monkey deposited, the paper's central finding held on the deposited correlation values: spike correlation became less likely with cortical distance, and distance added nothing to a model that already had tuning similarity. This is less secure with correlations recomputed from the spikes, where some tests find that distance adds to correlation strength. The model picked out correlated pairs better than chance but explained far less variance than reported (6.2% against 13.6% for correlation probability), possibly because the paper does not fully describe its cross-validation splits. The separate contributions of orientation, receptive field and color tuning mostly missed significance in a weak test. Agreement between monkeys could not be tested, as the second is not deposited.
?? docs/pilot-notes/chu-2014-01.md
?? summaries/chu-2014-01.md
```

**Agent**

I wrote both files and changed nothing else. `targets/dandisets.json` has no entry for CRCNS pvc-5, so the notes make no statement about a CatalystNeuro conversion.

**`docs/pilot-notes/chu-2014-01.md`**

# chu-2014, Chu et al. 2014

Fifteen claims reproduced on the dataset, 13 partially, 12 not reproduced and
14 blocked, all for missing data. The deposit holds one of the paper's two main
monkeys, M1, so every outcome speaks for M1 alone. Twelve outcomes rest on an
assumption, among them the sign of the ocular dominance (OD) index and the
reading of a p-value "with cross-validation" as the median over the training
fits, and five change with the seed. The first verification round agreed with
49 of the 54 outcomes. The author took three of its five objections, moving
`fig6hi-raw-peak-declines` and `fig6lm-cs-weak-decline` from not reproduced to
partially reproduced and `table1-od-non-significant` from partially reproduced
to reproduced, and kept `firing-rates` as reproduced and `fig8-od-pair-types`
as partially reproduced. The second round agreed with all 54, and nothing was
proposed after it, so there was no third round. CRCNS pvc-5 is recorded as
`unversioned`. The paper, Chu, Chien and Hung, "Tuning dissimilarity explains
short distance decline of spontaneous spike correlation in macaque V1" (Vision
Research 96:113-132), records spontaneous activity in V1 of anesthetized
macaques with 64-site arrays and fits generalized linear models of correlation
probability (CP) and correlation strength (CS) on the similarity of OD,
SF/phase/orientation, spatiotemporal receptive field (STRF) and color tuning
and on horizontal distance; it reports that both tuning similarity and
correlation fall with distance, and that distance adds nothing once tuning is
included. The claims were written from the publisher's article in press proof
without the supplement (Figures S1 to S3), and the paper links no code. Tuning
similarity and CP fall with distance (R = -0.969 for CP against -0.9), 441 of
2278 pairs are significant against 404, and the model ranks pairs above chance
(AUC 0.698 across cells and 0.712 across pairs, against 0.69 and 0.70) and
above shuffled data. The main claim, `fig11ef-distance-adds-nothing`,
reproduces on the deposited correlations, but the test is weak (80% power only
for 5.7 points of explained variance for CP and 26.6 for CS), and with
correlations recomputed from the spikes the paper's test finds a contribution
of distance to CS in 15 to 30 of 100 redraws, against 1 of 100 with the
deposited values. Explained variance across cells is 6.2% for CP and -6.7% for
CS, against 13.6% and 14.2%, and no variant reaches the paper's values for the
five-factor model across cells; across pairs it is 12.0% and 15.7%. The
goodness of fit, most model coefficients, the separate contribution of each
tuning (1 of 6 comparisons), the reduced additivity and the absence of an
effect of vertical and diagonal distance are not reproduced either. The blocked
claims need the second or third monkey or the recordings of the stimulus
blocks. Round 1 found that the log transform alone should not settle
`fig6lm-cs-weak-decline`, that the deposited significance and strengths differ
from the paper's stated method, that very small strengths might drive the CS
results, and that the criterion of `fig8-od-pair-types` asks for the most
contra-contra pairs where the paper says "many"; in reply most model claims
were rerun on recomputed correlations and without the smallest strengths, and
the last point went to a reader in `questions/chu-2014.yaml`, where it is still
open. Round 2 found 11 sentences the outputs did not support or that overstated
them, which were corrected, and the six model claims not yet rerun were
repeated; `distance-equal-sampling` would become not reproduced on recomputed
correlations. The author's run took about 50 minutes (05:20 to 06:10 UTC), and
the notebook ran in about 9.5 minutes at first, mostly the jitter test, and
18.5 minutes at the end. A first jitter code that was too slow and a first unit
matching that allowed invalid clusters were replaced before the final run.

The dataset holds one monkey and one recording block, the 15 min of spontaneous
activity; M2, the third monkey and the spikes of every stimulus block are
absent, and the tuning data exist only as pairwise similarities, which blocks
14 of the 54 claims (major). `SigPairs` marks 31 pairs as significant whose
corrected height is under 0.0005, less than the median of the pairs marked not
significant (0.00076), and at most 2 of them are significant when the test is
run on the deposited spikes; without them 410 significant pairs remain, near
the paper's 404, and with them the explained variance of strength across cells
is negative (major). The correlogram heights in `M1_CCG.mat` are not those the
paper's 1 ms bins give on the deposited spikes: the recomputed jitter-corrected
peak is 4 times the deposited one (median), and the deposited values fit a
correlogram smoothed over about 15 ms, which neither the paper nor the data
description mentions (major). In 39 pairs both heights are exactly 0, though
their spikes have 13 to 685 coincidences in the peak bin, so the zeros are
placeholders (major). The variable `Tag` is described as marking same-channel
pairs but is 1 for the 2196 pairs kept and 0 for 82, of which 61 are on
different channels and excluded without explanation (major). The mean
SF/phase/orientation similarity is 0.28 where Table 3 gives 0.17, so the files
may come from a different version of the analysis (major). One of the 68 units
is on channel 127, which has no spike file; the pair files do not say which
units a pair joins, though this can be recovered; the checkerboard and color
stimulus files do not describe the paper's stimuli; and 10 of the 95 sorted
clusters have more than 5% of interspike intervals under 2.5 ms, where the
paper says such clusters were sorted again (all minor). In the paper, the pair
counts are all the pairs that 68 and 50 units can form although same-channel
pairs and 101 double detections are said to be left out, and in Table 2 the
five-factor model has a lower log-likelihood than the three-factor model nested
in it, with printed p-values half of those of chi2(2). Six questions are put to
the paper's authors: how the splits across cells were drawn and explained
variance averaged over them, what a p-value with cross-validation is, whether
strength was log-transformed for Figure 6L and 6M and on which pairs, how the
spikes were jittered and the deposited heights computed, what limits separate
the OD classes and whether the OD index of each unit can be added, and whether
the 31 pairs were among the 404.

The author's points on the protocol: it has no rule for a two-monkey criterion
when one monkey is absent, and the M1 part was applied; `measured` needs one
value per expected value and allows no nulls, so only the M1 values were
listed; some two-part criteria have no rule for a partial result, and partial
was used when one part held; it is unclear how to score a significant change in
the opposite direction for a claim that a factor adds nothing; thresholds
counted over both monkeys had to be scaled to M1; it does not say whether
deposited or recomputed values decide, and the deposited ones were used; it
gives no guidance on recovering hidden variables, which was done for the OD
index as a stated assumption; the rule that finding cells load only what they
need conflicts with findings that need the matched units; it has no tie-break
for equally supported readings; and the dataset DOI was taken from
`targets/crcns.json`.

**`summaries/chu-2014-01.md`**

In the one monkey deposited, the paper's central finding held on the deposited correlation values: spike correlation became less likely with cortical distance, and distance added nothing to a model that already had tuning similarity. This is less secure with correlations recomputed from the spikes, where some tests find that distance adds to correlation strength. The model picked out correlated pairs better than chance but explained far less variance than reported (6.2% against 13.6% for correlation probability), possibly because the paper does not fully describe its cross-validation splits. The separate contributions of orientation, receptive field and color tuning mostly missed significance in a weak test. Agreement between monkeys could not be tested, as the second is not deposited.

## End of run

12 turns, 1 minutes, $1.37 at API prices, result: success.
