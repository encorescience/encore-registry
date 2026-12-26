# chandak-2023 · recorder · run 51936404173

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "== $f"; cat $f; done; python tools/readme_row.py chandak-2023; ls -la transcripts/chandak-2023 summaries | head -60; wc attempts/chandak-2023-01.yaml claims/chandak-2023.yaml; cat docs/pilot-notes/knierim-2000-02.md | head -5
```

```
<persisted-output>
Output too large (40.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/9730cc54-1a07-4a00-88b1-ad4d0624ddaf/tool-results/brmu2hob2.txt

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
cat attempts/chandak-2023-01.yaml; grep -n -B12 -A25 '22656154' targets/dandisets.json
```

```
<persisted-output>
Output too large (78.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/9730cc54-1a07-4a00-88b1-ad4d0624ddaf/tool-results/bm58lsr3w.txt

Preview (first 2KB):
schema_version: 3
id: chandak-2023-01
datasets:
- archive: figshare
  id: '22656154'
  version: '1'
  doi: 10.6084/m9.figshare.22656154.v1
  relation: primary
paper: doi:10.1038/s41467-023-40443-2
date: 2026-12-26
entry: chandak-2023
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 35 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/chandak-2023.yaml
```

```
<persisted-output>
Output too large (60.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/9730cc54-1a07-4a00-88b1-ad4d0624ddaf/tool-results/b5ml0q6ur.txt

Preview (first 2KB):
# Claims for Chandak & Raman (2023), Nature Communications, "Neural manifolds for odor-driven
# innate and acquired appetitive preferences", doi:10.1038/s41467-023-40443-2, on Figshare
# 22656154.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
# protocol as stated in docs/protocol.md (Reader, steps 1 to 4).
#
# Text read. The version of record (JATS text of PMC10404252: main text, Methods, legends), the
# Supplementary Information (Supplementary Figures 1 to 8, text and figure pages) and the peer
# review file, published with the paper, which holds the authors' replies. "Rebuttal Figure" below
# means a figure of the first round of replies in that file. The main-text figures were not
# supplied (no main PDF) and could not be opened. Where a claim uses a number printed only in a
# main figure, it is taken from the rebuttal version of that panel, and the criterion says so; the
# published panel may differ. The third supplement (Reporting Summary) has no extractable text and
# was not read.
#
# Code read. None. The Code availability statement puts the code inside the Figshare deposit
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/chandak-2023; for f in author-report.md $(ls *-report.md | grep -v author-report); do echo "=== $f"; cat $f; done
```

```
<persisted-output>
Output too large (46.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/9730cc54-1a07-4a00-88b1-ad4d0624ddaf/tool-results/bkxu3u7sk.txt

Preview (first 2KB):
=== author-report.md
The reproduction attempt on Chandak & Raman (2023) is finished. Of 37 claims, 26 are reproduced, 8 partially, 2 not, and 1 is blocked. The final `all` run gave 0 errors and executed the notebook in 400 s, and the handover for the verifier is built. Nothing is committed, and I did not verify my own work.

## 1. Outcomes

An asterisk marks an outcome that rests on an assumption.

| Claim | Outcome | Key result |
|---|---|---|
| fig1c | reproduced | Indices 0.311, 0.311, -0.112, -0.227, using the mean, not the median |
| supp1a | **not reproduced** | Linalool P = 0.070, as the paper's own figure already implies |
| fig1d | reproduced | R2 0.101 |
| fig1e | reproduced | R2 0.2355 |
| fig1f | reproduced | Holds only when the index is averaged before R2 is taken |
| supp1d | **blocked** (data_missing) | The six-presentation data are not deposited |
| fig2d | partial | ON and OFF rise with valence; inhibition does not |
[... 20 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/9730cc54-1a07-4a00-88b1-ad4d0624ddaf/tool-results/brmu2hob2.txt"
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
[... 559 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/9730cc54-1a07-4a00-88b1-ad4d0624ddaf/tool-results/bm58lsr3w.txt",
 "allow_large": true
}
```

```
1	schema_version: 3
2	id: chandak-2023-01
3	datasets:
4	- archive: figshare
5	  id: '22656154'
6	  version: '1'
7	  doi: 10.6084/m9.figshare.22656154.v1
8	  relation: primary
9	paper: doi:10.1038/s41467-023-40443-2
10	date: 2026-12-26
11	entry: chandak-2023
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 1316 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/9730cc54-1a07-4a00-88b1-ad4d0624ddaf/tool-results/b5ml0q6ur.txt",
 "allow_large": true
}
```

```
1	# Claims for Chandak & Raman (2023), Nature Communications, "Neural manifolds for odor-driven
2	# innate and acquired appetitive preferences", doi:10.1038/s41467-023-40443-2, on Figshare
3	# 22656154.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
5	# protocol as stated in docs/protocol.md (Reader, steps 1 to 4).
6	#
7	# Text read. The version of record (JATS text of PMC10404252: main text, Methods, legends), the
8	# Supplementary Information (Supplementary Figures 1 to 8, text and figure pages) and the peer
9	# review file, published with the paper, which holds the authors' replies. "Rebuttal Figure" below
10	# means a figure of the first round of replies in that file. The main-text figures were not
11	# supplied (no main PDF) and could not be opened. Where a claim uses a number printed only in a
12	# main figure, it is taken from the rebuttal version of that panel, and the criterion says so; the
13	# published panel may differ. The third supplement (Reporting Summary) has no extractable text and
14	# was not read.
15	#
16	# Code read. None. The Code availability statement puts the code inside the Figshare deposit
17	# itself, together with the data, and a reader does not open the deposit. The author should read
18	# that code. Where it settles a detail named as open below, protocol step 2 applies (Methods
19	# first, then the paper's code).
20	#
[... 925 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/9730cc54-1a07-4a00-88b1-ad4d0624ddaf/tool-results/bkxu3u7sk.txt",
 "allow_large": true
}
```

```
1	=== author-report.md
2	The reproduction attempt on Chandak & Raman (2023) is finished. Of 37 claims, 26 are reproduced, 8 partially, 2 not, and 1 is blocked. The final `all` run gave 0 errors and executed the notebook in 400 s, and the handover for the verifier is built. Nothing is committed, and I did not verify my own work.
3	
4	## 1. Outcomes
5	
6	An asterisk marks an outcome that rests on an assumption.
7	
8	| Claim | Outcome | Key result |
9	|---|---|---|
10	| fig1c | reproduced | Indices 0.311, 0.311, -0.112, -0.227, using the mean, not the median |
11	| supp1a | **not reproduced** | Linalool P = 0.070, as the paper's own figure already implies |
12	| fig1d | reproduced | R2 0.101 |
13	| fig1e | reproduced | R2 0.2355 |
14	| fig1f | reproduced | Holds only when the index is averaged before R2 is taken |
15	| supp1d | **blocked** (data_missing) | The six-presentation data are not deposited |
16	| fig2d | partial | ON and OFF rise with valence; inhibition does not |
17	| fig2f | partial | Counts 66, 7, 56, 2 against 84, 11, 70, 3 |
18	| fig2c | partial | 7 and 6 PNs against 8 and 11 |
19	| fig2e | partial | 4 ON and 0 OFF against 4 and 2 |
20	| fig3a | reproduced | First three components hold 32.0% |
[... 519 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n -B8 -A25 '22656154' targets/dandisets.json | cut -c1-900; cat summaries/README.md; for f in adams-2017-01 allen-2026-01 alonso-2020-01 bouabid-2026-01; do echo "== $f"; cat summaries/$f.md; done; python tools/readme_row.py chandak-2023; grep -n -i 'reproduced.*partial' README.md | head -5; ls questions/chandak-2023.yaml; git status --short; head -3 docs/pilot-notes/knierim-2000-02.md; grep -c . entries/chandak-2023/README.md
```

```
# Attempt summaries

One file per attempt, `summaries/<attempt id>.md`: a paragraph of at most five sentences, written by the recorder (docs/agents/recorder.md, step 2) and shown at the top of the dataset's page.
== adams-2017-01
The paper's main finding, near-perfect detection of early Parkinson's disease from keystroke timing, did not hold up in this data. On the 53 Tappy participants the classifier was at chance with pre-processing kept inside the cross-validation folds, and its best accuracy, 83%, came only when test participants entered the fitting; the paper does not say how it evaluated the model. On the neuroQWERTY test set no reading came near the reported AUC of 0.97, though the paper's subset could not be formed without medication records. The cohort counts reproduced, and the tests on predicted probabilities matched only because they group participants by those predictions. Minor claims on latency features, LDA, weighting and short typing samples did not reproduce.
== allen-2026-01
The paper's main physiological and behavioural findings on squid reared under ocean acidification hold up in this data: chronic exposure raises metabolic rate and blood PCO2 and bicarbonate and lowers ammonia excretion, acutely exposed squid stay high in the arena and hunt longer, exposed squid attack prey less, and flicker fusion frequency is unchanged. The decline of the ERG response at high flicker frequencies did not reproduce on the deposited group means, partly because they are rounded to FFT bins. The optic lobe gene set results match the authors' saved analysis, which could not be rerun here; chronic samples separate on the second principal component only under one reading. Tracks, ERG recordings and seawater chemistry are not deposited.
== alonso-2020-01
In simulations of the deposited models, the paper's central result held in part: frequency rose with temperature as stated and 36 of 38 models stayed triphasic, but duty cycles and phases did not stay approximately co
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
grep -rn -i 'chandak\|22656154' targets/ | cut -c1-600; ls targets; grep -n -A22 'nqmitcsxpd\|FIGSHARE\|figshare' targets/dandisets.json | cut -c1-300 | head -60; python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
print(type(d),len(d), list(d)[:5] if isinstance(d,dict) else d[0])
E
```

```
targets/figshare.json:898:   "id": "22656154",
targets/figshare.json:900:   "url": "https://springernature.figshare.com/articles/dataset/Neural_manifolds_for_odor-driven_innate_and_acquired_appetitive_preferences/22656154",
targets/figshare.json:901:   "doi": "10.6084/m9.figshare.22656154.v1",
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
<class 'dict'> 5 ['schema_version', 'generated', 'source', 'counts', 'targets']
```

**Agent calls Bash**

```bash
cat questions/chandak-2023.yaml
```

```
# Questions from attempt chandak-2023-01 (author revision after verifier round 1, 2026-12-26) about
# the claims file claims/chandak-2023.yaml. Each is asked under docs/protocol.md, "Hand over for
# verification", on a point the verifier reported. The attempt applied the criteria as written.
dataset: figshare:22656154
paper: doi:10.1038/s41467-023-40443-2
questions:
- claim: fig1f-monte-carlo-converges
  asked: 2026-12-26
  question: The criterion counts a match under reading (b), the index averaged over the 100 subsets
    and then one R2. Does that reading test the statement, which is about any random subset of
    eighteen or more locusts, or should the criterion rest on reading (a), one R2 per subset, with
    (b) reported only? Is the threshold of 0.95 an R2 or a correlation R?
  passage: Results, Innate appetitive preferences, paragraph 4, "the results converged when any random
    subset of eighteen or more locusts was used"; Figure 1f legend, "correlation values across 100
    random simulations are shown for each sample size"; Methods, Monte Carlo simulations for
    evaluating behavioral stability, "computed an average preference index, which was then compared"
    and "The mean correlation for each n is shown in Fig. 1f".
  why: Averaging 100 subsets nearly restores the full sample, so (b) passes at every size from one or
    two locusts up and cannot fail at eighteen. Under (a) the mean R2 is 0.92 at 18 locusts and at
    least 0.93 above, and passes 0.95 only from 21, which would make the claim not reproduced. The
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 890,925p targets/figshare.json | cut -c1-700
cat > docs/pilot-notes/chandak-2023-01.md <<'E'
# chandak-2023, Chandak et al. 2023

Twenty-one claims reproduced on the dataset, nine partially, four not
reproduced and one blocked for missing data; the two claims that use outside
inputs (`with_inputs`), `fig1d-vapor-pressure` and `supp7-chemical-features`,
are counted apart and both reproduced, on the vapor pressures and spectra that
the deposit itself holds. Three outcomes rest on an assumption:
`supp5a-on-off-strength`, `supp6-manifolds-in-behaving-locusts` and
`fig10c-odor-ensembles`. The first verification round agreed with 36 of the 37
outcomes and gave `fig3b-dendrogram-on` as partially reproduced where the
record had reproduced; the author changed it to not reproduced, as the
criterion's partial outcome allows one misplaced odorant and three are, and
lowered `fig6b-cross-learning` and `fig6cd-reward-timing` to partially
reproduced, although the verifier had agreed with them. The second round agreed
with 36 and held that `supp6-manifolds-in-behaving-locusts` should be not
reproduced where the record had partially reproduced; the author proposed that
change, and a third round reviewed that one claim and agreed. It pins version
1, the only version. The paper, Chandak and Raman, "Neural manifolds for
odor-driven innate and acquired appetitive preferences" (Nature Communications,
doi:10.1038/s41467-023-40443-2), scores the palp-opening responses of 26 locusts
to 22 odorants, records 89 projection neurons (PNs) with the same odorants, and
conditions locusts with a reward during (ON) or after (OFF) the odor. It
reports that ensemble PN activity predicts innate preference, that locusts
trained with any of four odorants respond to hexanol and isoamyl acetate and
hardly to benzaldehyde and citral, that a linear map from PN activity gives the
palp-opening dynamics, and that appetitive and non-appetitive responses lie on
separate manifolds. The claims were written from the version of record, its
supplement and the peer review file; the main figures were not supplied, so
the expected values of Figures 5b, 6 and 7 come from the peer review file and
may differ from the published panels. The authors' code is in the deposit, and
where it departs from the Methods, the Methods decide and the code is shown as a
variant. The preference classes, the ON- and OFF-regressors (R2 0.725 and 0.490
against 0.726 and 0.489), their stable and weakly correlated weights, the
ON and OFF conditioning, all twelve palp-opening dynamics correlations and the
Hebbian model reproduce, the last only with a mean update and counts per bin.
`fig1f-monte-carlo-converges` holds only when the index is averaged over 100
subsets before R2 is taken, which passes from one or two locusts up and is
hardly a test; with one R2 per subset it is 0.921 at 18 locusts and stays above
0.95 only from 21. `supp5a-on-off-strength` matches 0.42 as R (0.418), not as R2
(0.174). In the partial claims, ON and OFF responders rise with valence but
inhibition does not grow as odorants become less appetitive, the PN counts of
Figure 2 match only in part, OFF weights applied to ON activity give 0.278
against 0.156, five of six cross-learning and six of seven reward-timing
fractions match with the 8 s window, the six models' weights are similar but
split 45 positive and 44 negative against 21 and 19, and no cut gives four clean
clusters. Not reproduced are the dendrogram of Figure 3b, which separates
appetitive from unappetitive odorants only when the 4 s before the odor are
subtracted, as the script does and the Methods do not say; the manifolds in
behaving locusts, where the Methods' baseline gives a first variance of 24.19%
against a lower limit of 24.84 and the separation falls after training in the
OFF period, while the script gives all four variances exactly; the link between
palp opening and neural similarity, where one of four correlations is positive
and significant; and the absence of a sex difference at P > 0.1, where linalool
gives P = 0.070, as the paper's own Supplementary Figure 1a implies. Repeated
presentation of hexanol could not be tested. Round 1 also found that the search
for those data was incomplete, that `supp2a-error-falls-with-pns` stopped at 100
steps and that most PN claims had not been rerun without the eight suspect PNs
described below; in reply the search was extended, fits with 10,000 steps were
added and the claims were rerun. Round 2 found sentences the outputs did not
support, among them that no outcome changes without those PNs, which were
corrected. Two questions went to a reader in `questions/chandak-2023.yaml`:
whether the averaged reading of Figure 1f should count, and a slip in the number
of training paradigms. The author's work ran from 06:08 to about 07:12 UTC, and
the notebook ran in 400 s at first and 681 s at the end. The paper's Source Data
file could not be read in full, because of server errors and time-outs, so
whether it holds the repeated-presentation data is unknown.

PNs 53 to 60 have nearly the same spike trains for hexanol and isoamyl acetate,
trial by trial in 50 ms bins (correlations 0.858 to 0.995; 7 of 10 trials of PN
56 and 3 of PN 53 are identical), where no other PN and pair of odorants
correlates above 0.254, so one of the two arrays appears to hold the other
odorant's recording (critical). The files do not show which is right. Without
these PNs the script's version of the Figure 3b clustering no longer separates
the appetitive odorants, and the variance of the first three components of
Figure 3a rises from 32.02 to 33.32%, past its limit of 33, which would make
that claim partially reproduced. The palp-opening scores of the 20 naive locusts
given hexanol six times are not in the deposit (major). No file says which
locust each PN comes from, or which of the 20 columns of the behaving-locust
files are the 10 hexanol-trained and the 10 benzaldehyde-trained animals, so no
PN result can be checked by animal and the two training groups cannot be told
apart (major). Only 2 of the 89 PNs meet the Methods' baseline rule as written,
and 73 do when the ten trials of an odorant are averaged first; spike times are
deposited for 17 of the 89 PNs, the others existing only as counts per 50 ms
bin; and the deposit does not describe its variables, so the bin width, odor
time, frame rate and odorant order can be read only from the scripts, and the 18
NMR rows have no odorant names (all minor). In the authors' code, the 21
positive and 19 negative weights of Figure 8 come from averaging stored vectors
of which three of six are in another order of PNs (PN by PN the average gives 24
and 22); the response classification, the preference index, the Figure 2e
measure, the regression and the palp threshold depart from the Methods; the
regression script stops at 100 steps where the stored results need about 10,000;
14 of the 18 NMR spectra are paired with another odorant's score, which does not
change the conclusion; and the errors of Supplementary Figure 2a appear to be ten
times too small. In the paper, the two p-values of Supplementary Figure 4 seem
to be exchanged, and the 11 PNs said to respond to ten or more odorants fit more
than ten. Seven questions are put to the paper's authors: how inhibition is
judged and what makes a PN tuned like PN B, the window and threshold of a
palp-opening response, whether a baseline is subtracted before the clustering,
the measure of response strength in Supplementary Figure 5a, the measure of
overlap in Supplementary Figure 6b, the length of the pre-stimulus period of
Figure 10c, and the template and curve in each panel of Supplementary Figure 8.

The author's points on the protocol: the authors' code sits inside the dataset,
where the reader could not see it, so no criterion reflects it, and the Methods
were followed first with the code used only where they are silent; it does not
say what to do when the code uses a reading the criterion does not list, as for
the palp window of Figure 6; it has both the rule that any reading may match and
the rule that all must agree, and the first was used for readings the criterion
names and an assumption for details the author found; `with_inputs` claims may
have their inputs in the deposit, and the claims file was left as it was; a
criterion may define no partial outcome, as for
`fig2e-single-pn-valence-correlation`, and the protocol's general definition was
used; heavy resampling under five seeds is costly, and fewer draws were used for
the four additional seeds; and no finding kind fits one condition holding
another's data, which was recorded as `other` and rated critical.
E
cat > summaries/chandak-2023-01.md <<'E'
Most of the paper's main findings held up in this data. Projection neuron activity during the odor predicted locusts' innate preference for left-out odorants (R2 0.725), and a linear map from it reproduced the learned palp-opening dynamics. Training with hexanol or isoamyl acetate produced responses to the trained odorant while benzaldehyde or citral did not, and cross-learning to the two appetitive odorants held in direction, with nearly all reported fractions matching. The separate appetitive and non-appetitive manifolds held only in part: responses were more alike within groups, but clustering gave no clean split, and the published odor dendrogram needs a baseline subtraction the Methods do not mention. Reduced manifold overlap after training did not reproduce in the odor-offset period, under an assumed overlap measure.
E
wc -w summaries/chandak-2023-01.md; grep -nPi '—|–|\brather\b|\*\*' docs/pilot-notes/chandak-2023-01.md summaries/chandak-2023-01.md; awk 'length>80' docs/pilot-notes/chandak-2023-01.md; git status --short docs summaries
```

```
"relation": "IsSupplementTo",
     "resource_type": "JournalArticle",
     "preprint": false
    }
   ],
   "catalystneuro": []
  },
  {
   "id": "22656154",
   "name": "Neural manifolds for odor-driven innate and acquired appetitive preferences",
   "url": "https://springernature.figshare.com/articles/dataset/Neural_manifolds_for_odor-driven_innate_and_acquired_appetitive_preferences/22656154",
   "doi": "10.6084/m9.figshare.22656154.v1",
   "published_version": "1",
   "versions": 1,
   "item_type": "dataset",
   "published": "2023-08-06",
   "license": "https://creativecommons.org/licenses/by/4.0/",
   "asset_count": 1,
   "size_gb": 0.0502,
   "data_standards": [
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json
d=json.load(open('targets/figshare.json'))
print([t.get('catalystneuro') for t in d['targets'] if t['id']=='22656154'])
p='docs/pilot-notes/chandak-2023-01.md'; s=open(p).read()
for a,b in [("steps and that most PN claims had not been rerun","steps and that many PN claims had not been rerun"),
("change the conclusion; and the errors of Supplementary Figure 2a appear to be ten\ntimes too small. In the paper, the","change the conclusion; and the errors of Supplementary Figure 2a appear to be\nten times too small. In the paper, the")]:
    assert a in s; s=s.replace(a,b)
open(p,'w').write(s)
E
cat > summaries/chandak-2023-01.md <<'E'
Most of the paper's main findings held up in this data. Projection neuron activity during the odor predicted locusts' innate preference for left-out odorants (R2 0.725), and a linear map fitted to it matched the learned palp-opening dynamics. Locusts trained with hexanol or isoamyl acetate responded to the trained odorant, those trained with benzaldehyde or citral did not, and cross-learning to the two appetitive odorants held, with nearly all reported fractions matching. Separate appetitive and non-appetitive manifolds held only in part: responses were more alike within groups, but clustering gave no clean split, and the published odor dendrogram needs a baseline subtraction the Methods do not mention. Reduced manifold overlap after training did not reproduce after odor offset, under an assumed overlap measure.
E
wc -w summaries/chandak-2023-01.md; awk 'length>80' docs/pilot-notes/chandak-2023-01.md; cat docs/pilot-notes/chandak-2023-01.md
```

```
[[]]
123 summaries/chandak-2023-01.md
ten times too small. In the paper, the two p-values of Supplementary Figure 4 seem
# chandak-2023, Chandak et al. 2023

Twenty-one claims reproduced on the dataset, nine partially, four not
reproduced and one blocked for missing data; the two claims that use outside
inputs (`with_inputs`), `fig1d-vapor-pressure` and `supp7-chemical-features`,
are counted apart and both reproduced, on the vapor pressures and spectra that
the deposit itself holds. Three outcomes rest on an assumption:
`supp5a-on-off-strength`, `supp6-manifolds-in-behaving-locusts` and
`fig10c-odor-ensembles`. The first verification round agreed with 36 of the 37
outcomes and gave `fig3b-dendrogram-on` as partially reproduced where the
record had reproduced; the author changed it to not reproduced, as the
criterion's partial outcome allows one misplaced odorant and three are, and
lowered `fig6b-cross-learning` and `fig6cd-reward-timing` to partially
reproduced, although the verifier had agreed with them. The second round agreed
with 36 and held that `supp6-manifolds-in-behaving-locusts` should be not
reproduced where the record had partially reproduced; the author proposed that
change, and a third round reviewed that one claim and agreed. It pins version
[... 98 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
p='docs/pilot-notes/chandak-2023-01.md'; s=open(p).read()
R=[("""The authors' code is in the deposit, and
where it departs from the Methods, the Methods decide and the code is shown as a
variant. The""","""The authors' code is in the deposit; for the
PN response classes, Figure 3b and Supplementary Figure 6, where it departs from
the Methods, the Methods decide and the code is shown as a variant. The"""),
("""Hebbian model reproduce, the last only with a mean update and counts per bin.
""","""Hebbian model reproduce, the regressors only with the single trials and z-scored
inputs of the script and the Hebbian model only with a mean update and counts
per bin.
"""),
("""ten times too small. In the paper, the two p-values of Supplementary Figure 4 seem
to be exchanged,""","""ten times too small. In the paper, the two p-values of Supplementary Figure 4
seem to be exchanged,""")]
for a,b in R:
    assert a in s; s=s.replace(a,b)
open(p,'w').write(s)
E
cat > summaries/chandak-2023-01.md <<'E'
Most of the paper's main findings held up in this data. Projection neuron activity during the odor predicted locusts' innate preference for left-out odorants (R2 0.725), and a linear map fitted to it matched the learned palp-opening dynamics. Training with hexanol or isoamyl acetate produced responses to the trained odorant, training with benzaldehyde or citral did not, and cross-learning to the first two held, with nearly all reported fractions matching. Separate appetitive and non-appetitive manifolds held only in part: responses were more alike within groups, but clustering gave no clean split, and the published odor dendrogram needs a baseline subtraction the Methods omit. Reduced manifold overlap after training failed for the period after the odor, under an assumed overlap measure.
E
wc -w summaries/chandak-2023-01.md; awk 'length>80' docs/pilot-notes/chandak-2023-01.md; grep -nPi '—|–|\brather\b|\*\*' docs/pilot-notes/chandak-2023-01.md summaries/chandak-2023-01.md; sed -n 30,48p docs/pilot-notes/chandak-2023-01.md; git status --short docs summaries claims attempts entries
```

```
120 summaries/chandak-2023-01.md
may differ from the published panels. The authors' code is in the deposit; for the
the Methods, the Methods decide and the code is shown as a variant. The preference classes, the ON- and OFF-regressors (R2 0.725 and 0.490
seem to be exchanged, and the 11 PNs said to respond to ten or more odorants fit more
may differ from the published panels. The authors' code is in the deposit; for the
PN response classes, Figure 3b and Supplementary Figure 6, where it departs from
the Methods, the Methods decide and the code is shown as a variant. The preference classes, the ON- and OFF-regressors (R2 0.725 and 0.490
against 0.726 and 0.489), their stable and weakly correlated weights, the
ON and OFF conditioning, all twelve palp-opening dynamics correlations and the
Hebbian model reproduce, the regressors only with the single trials and z-scored
inputs of the script and the Hebbian model only with a mean update and counts
per bin.
`fig1f-monte-carlo-converges` holds only when the index is averaged over 100
subsets before R2 is taken, which passes from one or two locusts up and is
hardly a test; with one R2 per subset it is 0.921 at 18 locusts and stays above
0.95 only from 21. `supp5a-on-off-strength` matches 0.42 as R (0.418), not as R2
(0.174). In the partial claims, ON and OFF responders rise with valence but
inhibition does not grow as odorants become less appetitive, the PN counts of
Figure 2 match only in part, OFF weights applied to ON activity give 0.278
against 0.156, five of six cross-learning and six of seven reward-timing
[... 5 more lines not kept]
```

**Agent**

Final pass: rewrap the paragraphs and bring the summary under 120 words.

**Agent calls Bash**

```bash
python - <<'E'
import textwrap
p='docs/pilot-notes/chandak-2023-01.md'
ps=open(p).read().strip().split('\n\n')
open(p,'w').write('\n\n'.join(textwrap.fill(' '.join(x.split('\n')),79,break_long_words=False,break_on_hyphens=False) for x in ps)+'\n')
p='summaries/chandak-2023-01.md'; s=open(p).read()
for a,b in [(", with nearly all reported fractions matching",", with nearly all fractions matching"),("the published odor dendrogram needs","the published dendrogram needs"),("(R2 0.725), and a linear map fitted to it matched the learned","(R2 0.725), and a fitted linear map matched the learned")]:
    assert a in s; s=s.replace(a,b)
open(p,'w').write(s)
E
wc -w summaries/chandak-2023-01.md; cat docs/pilot-notes/chandak-2023-01.md summaries/chandak-2023-01.md
```

```
116 summaries/chandak-2023-01.md
# chandak-2023, Chandak et al. 2023

Twenty-one claims reproduced on the dataset, nine partially, four not
reproduced and one blocked for missing data; the two claims that use outside
inputs (`with_inputs`), `fig1d-vapor-pressure` and `supp7-chemical-features`,
are counted apart and both reproduced, on the vapor pressures and spectra that
the deposit itself holds. Three outcomes rest on an assumption:
`supp5a-on-off-strength`, `supp6-manifolds-in-behaving-locusts` and
`fig10c-odor-ensembles`. The first verification round agreed with 36 of the 37
outcomes and gave `fig3b-dendrogram-on` as partially reproduced where the
record had reproduced; the author changed it to not reproduced, as the
criterion's partial outcome allows one misplaced odorant and three are, and
lowered `fig6b-cross-learning` and `fig6cd-reward-timing` to partially
reproduced, although the verifier had agreed with them. The second round agreed
with 36 and held that `supp6-manifolds-in-behaving-locusts` should be not
reproduced where the record had partially reproduced; the author proposed that
change, and a third round reviewed that one claim and agreed. It pins version
1, the only version. The paper, Chandak and Raman, "Neural manifolds for
odor-driven innate and acquired appetitive preferences" (Nature Communications,
[... 101 more lines not kept]
```

**Agent**

# chandak-2023, Chandak et al. 2023

Twenty-one claims reproduced on the dataset, nine partially, four not
reproduced and one blocked for missing data; the two claims that use outside
inputs (`with_inputs`), `fig1d-vapor-pressure` and `supp7-chemical-features`,
are counted apart and both reproduced, on the vapor pressures and spectra that
the deposit itself holds. Three outcomes rest on an assumption:
`supp5a-on-off-strength`, `supp6-manifolds-in-behaving-locusts` and
`fig10c-odor-ensembles`. The first verification round agreed with 36 of the 37
outcomes and gave `fig3b-dendrogram-on` as partially reproduced where the
record had reproduced; the author changed it to not reproduced, as the
criterion's partial outcome allows one misplaced odorant and three are, and
lowered `fig6b-cross-learning` and `fig6cd-reward-timing` to partially
reproduced, although the verifier had agreed with them. The second round agreed
with 36 and held that `supp6-manifolds-in-behaving-locusts` should be not
reproduced where the record had partially reproduced; the author proposed that
change, and a third round reviewed that one claim and agreed. It pins version
1, the only version. The paper, Chandak and Raman, "Neural manifolds for
odor-driven innate and acquired appetitive preferences" (Nature Communications,
doi:10.1038/s41467-023-40443-2), scores the palp-opening responses of 26
locusts to 22 odorants, records 89 projection neurons (PNs) with the same
odorants, and conditions locusts with a reward during (ON) or after (OFF) the
odor. It reports that ensemble PN activity predicts innate preference, that
locusts trained with any of four odorants respond to hexanol and isoamyl
acetate and hardly to benzaldehyde and citral, that a linear map from PN
activity gives the palp-opening dynamics, and that appetitive and
non-appetitive responses lie on separate manifolds. The claims were written
from the version of record, its supplement and the peer review file; the main
figures were not supplied, so the expected values of Figures 5b, 6 and 7 come
from the peer review file and may differ from the published panels. The
authors' code is in the deposit; for the PN response classes, Figure 3b and
Supplementary Figure 6, where it departs from the Methods, the Methods decide
and the code is shown as a variant. The preference classes, the ON- and
OFF-regressors (R2 0.725 and 0.490 against 0.726 and 0.489), their stable and
weakly correlated weights, the ON and OFF conditioning, all twelve palp-opening
dynamics correlations and the Hebbian model reproduce, the regressors only with
the single trials and z-scored inputs of the script and the Hebbian model only
with a mean update and counts per bin. `fig1f-monte-carlo-converges` holds only
when the index is averaged over 100 subsets before R2 is taken, which passes
from one or two locusts up and is hardly a test; with one R2 per subset it is
0.921 at 18 locusts and stays above 0.95 only from 21. `supp5a-on-off-strength`
matches 0.42 as R (0.418), not as R2 (0.174). In the partial claims, ON and OFF
responders rise with valence but inhibition does not grow as odorants become
less appetitive, the PN counts of Figure 2 match only in part, OFF weights
applied to ON activity give 0.278 against 0.156, five of six cross-learning and
six of seven reward-timing fractions match with the 8 s window, the six models'
weights are similar but split 45 positive and 44 negative against 21 and 19,
and no cut gives four clean clusters. Not reproduced are the dendrogram of
Figure 3b, which separates appetitive from unappetitive odorants only when the
4 s before the odor are subtracted, as the script does and the Methods do not
say; the manifolds in behaving locusts, where the Methods' baseline gives a
first variance of 24.19% against a lower limit of 24.84 and the separation
falls after training in the OFF period, while the script gives all four
variances exactly; the link between palp opening and neural similarity, where
one of four correlations is positive and significant; and the absence of a sex
difference at P > 0.1, where linalool gives P = 0.070, as the paper's own
Supplementary Figure 1a implies. Repeated presentation of hexanol could not be
tested. Round 1 also found that the search for those data was incomplete, that
`supp2a-error-falls-with-pns` stopped at 100 steps and that many PN claims had
not been rerun without the eight suspect PNs described below; in reply the
search was extended, fits with 10,000 steps were added and the claims were
rerun. Round 2 found sentences the outputs did not support, among them that no
outcome changes without those PNs, which were corrected. Two questions went to
a reader in `questions/chandak-2023.yaml`: whether the averaged reading of
Figure 1f should count, and a slip in the number of training paradigms. The
author's work ran from 06:08 to about 07:12 UTC, and the notebook ran in 400 s
at first and 681 s at the end. The paper's Source Data file could not be read
in full, because of server errors and time-outs, so whether it holds the
repeated-presentation data is unknown.

PNs 53 to 60 have nearly the same spike trains for hexanol and isoamyl acetate,
trial by trial in 50 ms bins (correlations 0.858 to 0.995; 7 of 10 trials of PN
56 and 3 of PN 53 are identical), where no other PN and pair of odorants
correlates above 0.254, so one of the two arrays appears to hold the other
odorant's recording (critical). The files do not show which is right. Without
these PNs the script's version of the Figure 3b clustering no longer separates
the appetitive odorants, and the variance of the first three components of
Figure 3a rises from 32.02 to 33.32%, past its limit of 33, which would make
that claim partially reproduced. The palp-opening scores of the 20 naive
locusts given hexanol six times are not in the deposit (major). No file says
which locust each PN comes from, or which of the 20 columns of the
behaving-locust files are the 10 hexanol-trained and the 10
benzaldehyde-trained animals, so no PN result can be checked by animal and the
two training groups cannot be told apart (major). Only 2 of the 89 PNs meet the
Methods' baseline rule as written, and 73 do when the ten trials of an odorant
are averaged first; spike times are deposited for 17 of the 89 PNs, the others
existing only as counts per 50 ms bin; and the deposit does not describe its
variables, so the bin width, odor time, frame rate and odorant order can be
read only from the scripts, and the 18 NMR rows have no odorant names (all
minor). In the authors' code, the 21 positive and 19 negative weights of Figure
8 come from averaging stored vectors of which three of six are in another order
of PNs (PN by PN the average gives 24 and 22); the response classification, the
preference index, the Figure 2e measure, the regression and the palp threshold
depart from the Methods; the regression script stops at 100 steps where the
stored results need about 10,000; 14 of the 18 NMR spectra are paired with
another odorant's score, which does not change the conclusion; and the errors
of Supplementary Figure 2a appear to be ten times too small. In the paper, the
two p-values of Supplementary Figure 4 seem to be exchanged, and the 11 PNs
said to respond to ten or more odorants fit more than ten. Seven questions are
put to the paper's authors: how inhibition is judged and what makes a PN tuned
like PN B, the window and threshold of a palp-opening response, whether a
baseline is subtracted before the clustering, the measure of response strength
in Supplementary Figure 5a, the measure of overlap in Supplementary Figure 6b,
the length of the pre-stimulus period of Figure 10c, and the template and curve
in each panel of Supplementary Figure 8.

The author's points on the protocol: the authors' code sits inside the dataset,
where the reader could not see it, so no criterion reflects it, and the Methods
were followed first with the code used only where they are silent; it does not
say what to do when the code uses a reading the criterion does not list, as for
the palp window of Figure 6; it has both the rule that any reading may match
and the rule that all must agree, and the first was used for readings the
criterion names and an assumption for details the author found; `with_inputs`
claims may have their inputs in the deposit, and the claims file was left as it
was; a criterion may define no partial outcome, as for
`fig2e-single-pn-valence-correlation`, and the protocol's general definition
was used; heavy resampling under five seeds is costly, and fewer draws were
used for the four additional seeds; and no finding kind fits one condition
holding another's data, which was recorded as `other` and rated critical.

---

Most of the paper's main findings held up in this data. Projection neuron activity during the odor predicted locusts' innate preference for left-out odorants (R2 0.725), and a fitted linear map matched the learned palp-opening dynamics. Training with hexanol or isoamyl acetate produced responses to the trained odorant, training with benzaldehyde or citral did not, and cross-learning to the first two held, with nearly all fractions matching. Separate appetitive and non-appetitive manifolds held only in part: responses were more alike within groups, but clustering gave no clean split, and the published dendrogram needs a baseline subtraction the Methods omit. Reduced manifold overlap after training failed for the period after the odor, under an assumed overlap measure.

---

Two points outside the files:
- **CatalystNeuro field:** `targets/dandisets.json` has no entry for this dataset. I used its entry in `targets/figshare.json`, where `catalystneuro` is empty, so the notes do not have the conversion sentence.
- **Extra source:** I also read `questions/chandak-2023.yaml`, which the attempt record cites, to describe the two reader questions.

## End of run

16 turns, 2 minutes, $1.43 at API prices, result: success.
