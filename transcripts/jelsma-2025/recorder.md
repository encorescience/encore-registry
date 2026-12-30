# jelsma-2025 · recorder · run 52658336100

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5; for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "=== $f"; cat $f; done; ls transcripts/jelsma-2025 summaries | tail -n 40; python tools/readme_row.py jelsma-2025; wc -c transcripts/jelsma-2025/*.md claims/jelsma-2025.yaml attempts/jelsma-2025-01.yaml
```

**Agent calls Bash**

```bash
cat attempts/jelsma-2025-01.yaml
```

```
<persisted-output>
Output too large (37.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/1ca9681f-4a08-4b65-81f8-6dfe9e41ba18/tool-results/bhl0hnb9i.txt

Preview (first 2KB):
docs/pilot-notes/abramson-2023-01.md
docs/pilot-notes/adams-2017-01.md
docs/pilot-notes/agarwal-2018-01.md
docs/pilot-notes/aimon-2019-01.md
docs/pilot-notes/aksenov-2026-01.md
=== docs/pilot-notes/abramson-2023-01.md
# abramson-2023, Abramson et al. 2023

Ten claims reproduced on the dataset, three partially and three not
reproduced; none is blocked. Seven outcomes rest on an assumption, the rule for
keeping cells, which the paper leaves open: all 12 combinations of its readings
were run, and where they differ the one whose counts are closest to the paper's
444 and 235 cells (acb) decides, as the claims file directs. Both verification
rounds agreed with all 16 outcomes and nothing was proposed after the second,
so there was no third round. It pins version 288013. The paper, Abramson,
Kraus, White, Hasselmo, Morris and Derdikman, "Flexible coding of time or
[... 16 more lines not kept]
```

```
<persisted-output>
Output too large (44.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/1ca9681f-4a08-4b65-81f8-6dfe9e41ba18/tool-results/bize2rym5.txt

Preview (first 2KB):
schema_version: 3
id: jelsma-2025-01
datasets:
- archive: openneuro
  id: ds005448
  version: 1.0.0
  doi: 10.18112/openneuro.ds005448.v1.0.0
  relation: primary
paper: doi:10.1016/j.ynirp.2025.100274
date: '2026-12-29'
entry: jelsma-2025
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 36 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/jelsma-2025.yaml; python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
def w(x):
    if isinstance(x,dict):
        if any(isinstance(v,str) and 'ds005448' in v for v in x.values()): print(json.dumps(x,indent=1)); return
        for k,v in x.items():
            if 'ds005448' in k: print(k,json.dumps(v,indent=1))
            else: w(v)
    elif isinstance(x,list):
        for v in x: w(v)
w(d)
E
```

```
<persisted-output>
Output too large (33.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/1ca9681f-4a08-4b65-81f8-6dfe9e41ba18/tool-results/bmivu2449.txt

Preview (first 2KB):
# Claims for Jelsma et al. (2025), "Structural and effective brain connectivity in focal epilepsy",
# NeuroImage: Reports, doi:10.1016/j.ynirp.2025.100274.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-29,
# protocol as stated in docs/protocol.md.
#
# Text read: the full text as served by PubMed Central (PMC12489785, open access JATS flattened to
# text), with its Methods, and the supplement (Multimedia component 1, a Word file: its text,
# legends and the images of Figures S1 to S5). The main figures were not supplied and no PDF was
# there, so main figures were read from their legends only: the per-patient Jaccard indices and
# ratios of Figure 4, the per-patient coefficients of Figure 6 and the t-values of the elimination
# steps in Figure 7A are not recorded here. The per-patient values quoted from Figures S1, S2, S4
# and S5 were read from the supplement's images.
#
# Code read: https://github.com/UMCU-EpiLAB/umcuEpi_CCEP_DTI at commit
# a06c6e6768e941fdfe3b9e1074a0cfd4d58f15c4 ("the code" below). It holds the MATLAB detection of
# CCEPs (STReEF01), the building of the effective networks (STReEF02), the table for the model
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/jelsma-2025/author-report.md
```

```
All 20 claims were tested and all 20 are reproduced, one of them on an assumption about how R² is defined. The entry passes its checks with 0 errors, the clean run succeeded, and the handover package is built. The work is not committed or verified.

The claims were tested on the authors' own deposited networks. The structural networks can't be rebuilt because the images are not in the dataset, so these outcomes cover the analysis from the networks onward.

## 1. Outcomes

| Claim | Outcome | Measured (paper) |
|---|---|---|
| `network-density` | reproduced | medians 0.200 and 0.240 (0.20, 0.23); the mean effective density, 0.276, is outside tolerance |
| `ji-median` | reproduced | 0.252, quartiles 0.213 to 0.284 (0.25, 0.20 to 0.29) |
| `fig4a-ji-above-chance` | reproduced | 13 of 13 patients, largest p 1.3e-20 |
| `fig4b-seeg-more-effective` | reproduced | 8 of 8; patient 8 is close to zero |
| `fig4b-ecog-ratio-varies` | reproduced | three positive, two negative |
| `fig5-example-patients` | reproduced | 0.365 and 0.213 (0.36, 0.21) |
| `fig6-degree-correlation` | reproduced | 9 of 13, with the same four exceptions |
| `figs5-betweenness-correlation` | reproduced | 4 patients, 3 after correction |
| `fig7-icc` | reproduced | 0.372 (0.37) |
| `fig7b-ecd-predicts-scd` | reproduced | 0.125, p = 0.0055 (0.13, p = 0.0054) |
| `fig7b-np-predicts-scd` | reproduced | -0.133, t = -3.47 (-0.13, -3.47) |
| `fig7b-model-r2` | reproduced, assumed | 0.036 and 0.421 (0.04, 0.42) |
[... 50 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/1ca9681f-4a08-4b65-81f8-6dfe9e41ba18/tool-results/bhl0hnb9i.txt",
 "allow_large": true
}
```

```
1	docs/pilot-notes/abramson-2023-01.md
2	docs/pilot-notes/adams-2017-01.md
3	docs/pilot-notes/agarwal-2018-01.md
4	docs/pilot-notes/aimon-2019-01.md
5	docs/pilot-notes/aksenov-2026-01.md
6	=== docs/pilot-notes/abramson-2023-01.md
7	# abramson-2023, Abramson et al. 2023
8	
9	Ten claims reproduced on the dataset, three partially and three not
10	reproduced; none is blocked. Seven outcomes rest on an assumption, the rule for
11	keeping cells, which the paper leaves open: all 12 combinations of its readings
12	were run, and where they differ the one whose counts are closest to the paper's
13	444 and 235 cells (acb) decides, as the claims file directs. Both verification
14	rounds agreed with all 16 outcomes and nothing was proposed after the second,
15	so there was no third round. It pins version 288013. The paper, Abramson,
16	Kraus, White, Hasselmo, Morris and Derdikman, "Flexible coding of time or
17	distance in hippocampal cells" (eLife 12:e83930), re-analyses CA1 recordings of
18	Kraus et al. (2013) from six rats running on a treadmill for a fixed time or a
19	fixed distance, and reports that distance cells are the majority in
20	fixed-distance sessions (67%) and time cells in fixed-time sessions (68%). The
[... 558 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/1ca9681f-4a08-4b65-81f8-6dfe9e41ba18/tool-results/bize2rym5.txt",
 "allow_large": true
}
```

```
1	schema_version: 3
2	id: jelsma-2025-01
3	datasets:
4	- archive: openneuro
5	  id: ds005448
6	  version: 1.0.0
7	  doi: 10.18112/openneuro.ds005448.v1.0.0
8	  relation: primary
9	paper: doi:10.1016/j.ynirp.2025.100274
10	date: '2026-12-29'
11	entry: jelsma-2025
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 628 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/1ca9681f-4a08-4b65-81f8-6dfe9e41ba18/tool-results/bmivu2449.txt",
 "allow_large": true
}
```

```
1	# Claims for Jelsma et al. (2025), "Structural and effective brain connectivity in focal epilepsy",
2	# NeuroImage: Reports, doi:10.1016/j.ynirp.2025.100274.
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-29,
4	# protocol as stated in docs/protocol.md.
5	#
6	# Text read: the full text as served by PubMed Central (PMC12489785, open access JATS flattened to
7	# text), with its Methods, and the supplement (Multimedia component 1, a Word file: its text,
8	# legends and the images of Figures S1 to S5). The main figures were not supplied and no PDF was
9	# there, so main figures were read from their legends only: the per-patient Jaccard indices and
10	# ratios of Figure 4, the per-patient coefficients of Figure 6 and the t-values of the elimination
11	# steps in Figure 7A are not recorded here. The per-patient values quoted from Figures S1, S2, S4
12	# and S5 were read from the supplement's images.
13	#
14	# Code read: https://github.com/UMCU-EpiLAB/umcuEpi_CCEP_DTI at commit
15	# a06c6e6768e941fdfe3b9e1074a0cfd4d58f15c4 ("the code" below). It holds the MATLAB detection of
16	# CCEPs (STReEF01), the building of the effective networks (STReEF02), the table for the model
17	# (STReEF03), the R script for the Jaccard test and the multilevel models (STReEF04) and the figure
18	# scripts (STReEF05, STReEF06). It does not hold the diffusion processing or the tractography. It
19	# reads its networks from a derivatives folder: per patient, <sub>_ses-1_Structural_Connectivity.mat
20	# (SC_matrix, VEA), <sub>_ses-1_Effective_Connectivity.mat (EC_matrix, ch_select, soz_select,
[... 477 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la transcripts/jelsma-2025; for f in transcripts/jelsma-2025/*-report.md; do case $f in *author-report*) ;; *) echo "=== $f"; cat $f;; esac; done
```

```
total 536
drwxr-xr-x   2 runner runner   4096 Dec 30 01:54 .
drwxr-xr-x 694 runner runner  20480 Dec 30 01:54 ..
-rw-r--r--   1 runner runner   5671 Dec 30 01:54 author-report.md
-rw-r--r--   1 runner runner   2555 Dec 30 01:54 author-revise-1-report.md
-rw-r--r--   1 runner runner  93758 Dec 30 01:54 author-revise-1.md
-rw-r--r--   1 runner runner   2315 Dec 30 01:54 author-revise-2-report.md
-rw-r--r--   1 runner runner  69183 Dec 30 01:54 author-revise-2.md
-rw-r--r--   1 runner runner 151940 Dec 30 01:54 author.md
-rw-r--r--   1 runner runner   2646 Dec 30 01:54 claims-check-report.md
-rw-r--r--   1 runner runner  27252 Dec 30 01:54 claims-check.md
-rw-r--r--   1 runner runner   2812 Dec 30 01:54 claims-report.md
-rw-r--r--   1 runner runner  55251 Dec 30 01:54 claims.md
-rw-r--r--   1 runner runner   8641 Dec 30 01:54 verifier-1-report.md
-rw-r--r--   1 runner runner  35604 Dec 30 01:54 verifier-1.md
-rw-r--r--   1 runner runner   7941 Dec 30 01:54 verifier-2-report.md
-rw-r--r--   1 runner runner  34355 Dec 30 01:54 verifier-2.md
=== transcripts/jelsma-2025/author-revise-1-report.md
**Round 1 is answered: no outcome changed, and all 20 claims stay `reproduced`.** The verifier agreed with every outcome and found no problem that affects a conclusion. The entry re-ran from a clean environment in 311 s, and its check and the record's schema check pass.

[... 294 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i -A12 -B12 'ds005448' targets/dandisets.json | head -n 60; grep -rl 'ds005448' targets docs questions 2>/dev/null; python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
print(type(d), list(d)[:3] if isinstance(d,dict) else d[:2])
E
git log --format='%h %ad %s' -n 5 -- docs/pilot-notes; ls summaries | shuf -n 3 --random-source=/dev/zero | sed 's#^#summaries/#' | xargs tail -n +1; ls questions | grep jelsma
```

```
targets/openneuro.json
<class 'dict'> ['schema_version', 'generated', 'source']
8b536f12 Tue Dec 29 20:54:06 2026 -0500 Merge main into attempt/jelsma-2025
==> summaries/README.md <==
# Attempt summaries

One file per attempt, `summaries/<attempt id>.md`: a paragraph of at most five sentences, written by the recorder (docs/agents/recorder.md, step 2) and shown at the top of the dataset's page.

==> summaries/abramson-2023-01.md <==
The paper's main finding held up in this data: whether a hippocampal cell codes time or distance depends on whether the rat ran for a fixed time or a fixed distance. Time cells dominated fixed-time sessions as reported, and distance cells were the majority in fixed-distance sessions, though at 60% against the paper's 67%. The comparison with shuffled session types was not significant once long runs were truncated as the paper describes, most likely because the authors' script did not apply that limit to fixed-distance runs. The reported best threshold for separating session types was narrowly missed, and the paper leaves open how cells were selected. Three of the paper's sessions are missing from the dataset.

==> summaries/adams-2017-01.md <==
The paper's main finding, near-perfect detection of early Parkinson's disease from keystroke timing, did not hold up in this data. On the 53 Tappy participants the classifier was at chance with pre-processing kept inside the cross-validation folds, and its best accuracy, 83%, came only when test participants entered the fitting; the paper does not say how it evaluated the model. On the neuroQWERTY test set no reading came near the reported AUC of 0.97, though the paper's subset could not be formed without medication records. The cohort counts reproduced, and the tests on predicted probabilities matched only because they group participants by those predictions. Minor claims on latency features, LDA, weighting and short typing samples did not reproduce.
```

**Agent calls Bash**

```bash
grep -n -A25 -B6 'ds005448' targets/openneuro.json | head -n 60; grep -c -i catalystneuro targets/openneuro.json; sed -n '/tep 2/,/tep 4/p' docs/agents/recorder.md | head -n 60; grep -n 'targets/' docs/agents/recorder.md; grep -L -i 'converted by' docs/pilot-notes/*.md | wc -l
```

```
13703-     "pmcid": "PMC13505799"
13704-    }
13705-   ],
13706-   "catalystneuro": []
13707-  },
13708-  {
13709:   "id": "ds005448",
13710-   "name": "STReEF",
13711:   "url": "https://openneuro.org/datasets/ds005448/versions/1.0.0",
13712:   "doi": "10.18112/openneuro.ds005448.v1.0.0",
13713-   "published_version": "1.0.0",
13714-   "git_commit": "b9220dff7140d562c709783369c3967d345c0c5d",
13715-   "versions": 1,
13716-   "latest": true,
13717-   "published": "2024-10-08",
13718-   "license": "CC0",
13719-   "bids_version": "Brain Imaging Data Structure Specification v1.6.0",
13720-   "modalities": [
13721-    "ieeg"
13722-   ],
[... 36 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json
d=json.load(open('targets/openneuro.json'))
for v in d.values():
    if isinstance(v,list):
        for x in v:
            if isinstance(x,dict) and x.get('id')=='ds005448': print(json.dumps({k:x[k] for k in x if k in('catalystneuro','papers','associated_papers','paper','published_version','versions')},indent=1)[:2500])
E
cat > docs/pilot-notes/jelsma-2025-01.md <<'E'
# jelsma-2025, Jelsma et al. 2025

All 20 claims reproduced on the dataset, none partially, none not reproduced
and none blocked. One outcome, `fig7b-model-r2`, rests on an assumption: that
the marginal and conditional R2 are the usual variance ratios, which neither
the paper nor its code says. Both verification rounds agreed with all 20
outcomes and no change was proposed after the second, so there was no third
round. It pins version 1.0.0. The paper, Jelsma et al., "Structural and
effective brain connectivity in focal epilepsy" (NeuroImage: Reports,
doi:10.1016/j.ynirp.2025.100274), compares structural networks from diffusion
MRI tractography with effective networks from the responses to single pulse
electrical stimulation (CCEPs) in 13 people with drug-resistant focal epilepsy
and implanted electrodes, and reports that the two overlap more than chance in
every patient (median Jaccard index 0.25), that their degrees correlate in 9 of
13 patients, and that effective degree and node proximity predict structural
degree at group level, where the seizure onset zone (SOZ) and the volume of
the contact areas do not. The claims were written from the full text, the
supplement and the authors' code at commit a06c6e6, without the images of the
main figures, so the per-patient values of Figures 4, 6 and 7A were not
compared. Every claim could be tested, but from the authors' deposited
networks onward: reproduced means that the statistics follow from those
networks, not that the tractography was repeated. The median Jaccard index is
0.252, above its expectation in all 13 patients (median expected index 0.103),
where chance is random placement at equal density and takes neither distance
nor degree into account. The degrees correlate in nine patients, with the same
four exceptions as in the paper, and in the final model effective degree has a
coefficient of 0.125 (p = 0.0055) and node proximity -0.133 (p = 0.00055). The
SOZ (p = 0.40) and the contact volume (p = 0.96) leave the model in the paper's
order, with a wide interval for the SOZ. Two outcomes hold under one reading
only: `network-density` with medians over patients (0.200 and 0.240), as the
mean effective density is 0.276, outside tolerance, and `soz-share-of-nodes`
with patients 9 and 13, whose onset zone was not determined, counted as having
none. Round 1 found that these two dependences should be stated, that the
effect of the visual check of the CCEPs was not shown for the degree,
betweenness and multilevel claims, and that the detector had not been rerun; in
reply the authors' detector was ported and run on every stimulated pair of all
13 patients, and it returns all 8733 deposited CCEPs, two of them one sample
away. Without the visual check, nine of the 14 claims that use the effective
networks are not fully met: the degrees correlate in 6 patients and the
effective degree no longer predicts the structural degree (0.050, p = 0.19).
The outcomes stand because the claims file takes the checked CCEPs as the
paper's data. Round 2 found that this list was incomplete in the text, that the
largest p-value of the Jaccard test was understated (now given as about 2e-18
or less) and that some statements had no printed output behind them, which were
corrected, and it rated the SOZ finding critical where the record had major;
the author took that rating and reworded the finding, and the verifier has not
reviewed the new wording. The author asked a reader no questions. The notebook
ran in 93 s at first and 430 s at the end, with the detector added. The first
full run stopped on a wrong column name, the first attempt record was invalid
YAML, and the check against the recordings first missed patient 7, as it
averaged ten pulses per pair where the authors' code uses that run's median of
12; all three were fixed.

Every electrode of patients 9 and 13 is marked `soz` = no, though the paper
says their seizure onset zone could not be determined (critical): an analysis
of onset zone electrodes would take these 263 electrodes as outside it, and the
README and the column's description do not warn of it. The one hint is an events
table of patient 9, where two seizures have "diffuse" as the electrodes at
onset; patient 13 has none. The diffusion MRI, T1 MRI and CT images behind the
structural networks are not in the dataset, so those networks cannot be checked
or rebuilt (major). Sex in `participants.tsv` is the reverse of the paper's
Table 1 for patients 12 and 13, and age is one year lower for patients 2, 5 and
10, with nothing to show which source is right (major). The other findings on
the data are minor. Twelve contact areas have a volume of 65 to 73 mm3, over
the paper's stated maximum of 64 mm3, and one included electrode has a volume of
0. The low and high cutoffs are swapped in all `channels.tsv` files, while the
`ieeg.json` files have them right. In seven patients (3, 4, 5, 7, 8, 9, 10) the
field `dataName` in ten `N1sChecked.mat` files names another patient's
recording, though the contents belong to the patient they are filed under, and
`coordsystem.json` names another patient's T1w image. The derivatives have no
description and the structural files no electrode names; their rows were assumed
to follow the order of the effective networks, which fits the correlations
printed in Figure S1 in all 13 patients but would not show a few swapped
neighbours. The paper's Methods and code differ in four places: the Methods name
only the automatic detector and not the visual check; they give another
baseline and reference, which find 96.5% of the deposited CCEPs; they average
ten pulses per pair where the code takes up to the run's median, and 15 pairs of
patients 6 and 7 mix pulses at 1 and 2 mA, whose effect was not tested; and node
proximity in the authors' model table counts each electrode's zero distance to
itself, which changes no outcome. In the paper, the p < 0.0001 printed for node
proximity does not follow from t(852) = -3.47 and is 0.00055 in the authors' own
output too, the legend of Figure S5 counts a negative correlation (patient 1,
-0.25) among three positive ones, the vertical axes of patients 4 and 6 in
Figure S3 agree with the deposited volumes only if they end at 50 and 25 and not
at 60 and 30, and the median of 18% of nodes in the SOZ is 19% over the eleven
patients with a delineated zone. One question is put to the paper's authors: how
the marginal and conditional R2 were computed, as the squared correlation with
the prediction would give a marginal value of 0.006 against the paper's 0.04.

The author's points on the protocol: it does not say how to treat the authors'
deposited result files, and everything was computed again and those files used
for comparison only; it has no outcome label for claims that can only be tested
from derived data, which was recorded as a deviation on each claim it affects;
the severity table does not cover a conflict between file and paper where
neither can be shown right, and at most major was used; the rule that the
outcome is the one all readings give sits awkwardly with criteria that accept a
match under any one reading, and the criterion was followed with every reading
shown; it is unclear whether variants listed only in the claims file's header
must be run, and the detector with the Methods' baseline and reference was left
out at first, as it means streaming most of the 48 GB; and nothing says how to
handle a method that exists only in R when the environment is Python only, so
the Jaccard test and the mixed model were written in Python, the former
differing from the package's compiled source in one extreme tail (2.7e-8 against
7.3e-8).
E
cat > summaries/jelsma-2025-01.md <<'E'
The paper's main findings held up in this data, starting from the brain networks the authors deposited. Structural and effective connectivity overlapped more than expected by chance in all 13 patients, and the number of connections per electrode correlated between the two in nine. Effective connectivity and electrode spacing predicted structural connectivity across patients, while the seizure onset zone and contact volume did not. The link between the two kinds of connectivity depends on a visual check of the stimulation responses that the paper's Methods do not mention; without it, the group-level relation is not significant. The structural networks themselves could not be rebuilt, because the MRI and CT images are not in the dataset.
E
wc -w summaries/jelsma-2025-01.md; grep -n -i -w rather docs/pilot-notes/jelsma-2025-01.md summaries/jelsma-2025-01.md; grep -n '—\|–' docs/pilot-notes/jelsma-2025-01.md summaries/jelsma-2025-01.md; git status --short
```

```
{
 "published_version": "1.0.0",
 "versions": 1,
 "papers": [
  {
   "doi": "10.1016/j.ynirp.2025.100274",
   "title": "Structural and effective brain connectivity in focal epilepsy",
   "relation": "given",
   "resource_type": "JournalArticle",
   "preprint": false,
   "pmid": "41050944",
   "pmcid": "PMC12489785"
  }
 ],
 "catalystneuro": []
}
115 summaries/jelsma-2025-01.md
?? .bash_profile
?? .bashrc
?? .gitconfig
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
p='docs/pilot-notes/jelsma-2025-01.md'
s=open(p).read()
a="The paper's Methods and code differ in four places: the Methods name\n"
b="The authors' code or files depart from the Methods in four places: the Methods name\n"
assert a in s
s=s.replace(a,b)
a="proximity in the authors' model table counts each electrode's zero distance to\nitself, which changes no outcome."
assert a in s
s=s.replace(a,"proximity in the authors' model table counts each electrode's zero distance to\nitself, which the published code drops and which changes no outcome.")
import textwrap
h,*ps=s.strip().split('\n\n')
s='\n\n'.join([h]+[textwrap.fill(' '.join(x.split('\n')),79,break_on_hyphens=False,break_long_words=False) for x in ps])+'\n'
open(p,'w').write(s)
E
cat docs/pilot-notes/jelsma-2025-01.md summaries/jelsma-2025-01.md
```

```
# jelsma-2025, Jelsma et al. 2025

All 20 claims reproduced on the dataset, none partially, none not reproduced
and none blocked. One outcome, `fig7b-model-r2`, rests on an assumption: that
the marginal and conditional R2 are the usual variance ratios, which neither
the paper nor its code says. Both verification rounds agreed with all 20
outcomes and no change was proposed after the second, so there was no third
round. It pins version 1.0.0. The paper, Jelsma et al., "Structural and
effective brain connectivity in focal epilepsy" (NeuroImage: Reports,
doi:10.1016/j.ynirp.2025.100274), compares structural networks from diffusion
MRI tractography with effective networks from the responses to single pulse
electrical stimulation (CCEPs) in 13 people with drug-resistant focal epilepsy
and implanted electrodes, and reports that the two overlap more than chance in
every patient (median Jaccard index 0.25), that their degrees correlate in 9 of
13 patients, and that effective degree and node proximity predict structural
degree at group level, where the seizure onset zone (SOZ) and the volume of the
contact areas do not. The claims were written from the full text, the
supplement and the authors' code at commit a06c6e6, without the images of the
main figures, so the per-patient values of Figures 4, 6 and 7A were not
compared. Every claim could be tested, but from the authors' deposited networks
[... 87 more lines not kept]
```

**Agent**

I wrote both files. `targets/dandisets.json` has no entry for ds005448. I took the `catalystneuro` field from its entry in `targets/openneuro.json` instead; it is empty, so the notes have no conversion sentence.

`docs/pilot-notes/jelsma-2025-01.md`:

# jelsma-2025, Jelsma et al. 2025

All 20 claims reproduced on the dataset, none partially, none not reproduced and none blocked. One outcome, `fig7b-model-r2`, rests on an assumption: that the marginal and conditional R2 are the usual variance ratios, which neither the paper nor its code says. Both verification rounds agreed with all 20 outcomes and no change was proposed after the second, so there was no third round. It pins version 1.0.0. The paper, Jelsma et al., "Structural and effective brain connectivity in focal epilepsy" (NeuroImage: Reports, doi:10.1016/j.ynirp.2025.100274), compares structural networks from diffusion MRI tractography with effective networks from the responses to single pulse electrical stimulation (CCEPs) in 13 people with drug-resistant focal epilepsy and implanted electrodes, and reports that the two overlap more than chance in every patient (median Jaccard index 0.25), that their degrees correlate in 9 of 13 patients, and that effective degree and node proximity predict structural degree at group level, where the seizure onset zone (SOZ) and the volume of the contact areas do not. The claims were written from the full text, the supplement and the authors' code at commit a06c6e6, without the images of the main figures, so the per-patient values of Figures 4, 6 and 7A were not compared. Every claim could be tested, but from the authors' deposited networks onward: reproduced means that the statistics follow from those networks, not that the tractography was repeated. The median Jaccard index is 0.252, above its expectation in all 13 patients (median expected index 0.103), where chance is random placement at equal density and takes neither distance nor degree into account. The degrees correlate in nine patients, with the same four exceptions as in the paper, and in the final model effective degree has a coefficient of 0.125 (p = 0.0055) and node proximity -0.133 (p = 0.00055). The SOZ (p = 0.40) and the contact volume (p = 0.96) leave the model in the paper's order, with a wide interval for the SOZ. Two outcomes hold under one reading only: `network-density` with medians over patients (0.200 and 0.240), as the mean effective density is 0.276, outside tolerance, and `soz-share-of-nodes` with patients 9 and 13, whose onset zone was not determined, counted as having none. Round 1 found that these two dependences should be stated, that the effect of the visual check of the CCEPs was not shown for the degree, betweenness and multilevel claims, and that the detector had not been rerun; in reply the authors' detector was ported and run on every stimulated pair of all 13 patients, and it returns all 8733 deposited CCEPs, two of them one sample away. Without the visual check, nine of the 14 claims that use the effective networks are not fully met: the degrees correlate in 6 patients and the effective degree no longer predicts the structural degree (0.050, p = 0.19). The outcomes stand because the claims file takes the checked CCEPs as the paper's data. Round 2 found that this list was incomplete in the text, that the largest p-value of the Jaccard test was understated (now given as about 2e-18 or less) and that some statements had no printed output behind them, which were corrected, and it rated the SOZ finding critical where the record had major; the author took that rating and reworded the finding, and the verifier has not reviewed the new wording. The author asked a reader no questions. The notebook ran in 93 s at first and 430 s at the end, with the detector added. The first full run stopped on a wrong column name, the first attempt record was invalid YAML, and the check against the recordings first missed patient 7, as it averaged ten pulses per pair where the authors' code uses that run's median of 12; all three were fixed.

Every electrode of patients 9 and 13 is marked `soz` = no, though the paper says their seizure onset zone could not be determined (critical): an analysis of onset zone electrodes would take these 263 electrodes as outside it, and the README and the column's description do not warn of it. The one hint is an events table of patient 9, where two seizures have "diffuse" as the electrodes at onset; patient 13 has none. The diffusion MRI, T1 MRI and CT images behind the structural networks are not in the dataset, so those networks cannot be checked or rebuilt (major). Sex in `participants.tsv` is the reverse of the paper's Table 1 for patients 12 and 13, and age is one year lower for patients 2, 5 and 10, with nothing to show which source is right (major). The other findings on the data are minor. Twelve contact areas have a volume of 65 to 73 mm3, over the paper's stated maximum of 64 mm3, and one included electrode has a volume of 0. The low and high cutoffs are swapped in all `channels.tsv` files, while the `ieeg.json` files have them right. In seven patients (3, 4, 5, 7, 8, 9, 10) the field `dataName` in ten `N1sChecked.mat` files names another patient's recording, though the contents belong to the patient they are filed under, and `coordsystem.json` names another patient's T1w image. The derivatives have no description and the structural files no electrode names; their rows were assumed to follow the order of the effective networks, which fits the correlations printed in Figure S1 in all 13 patients but would not show a few swapped neighbours. The authors' code or files depart from the Methods in four places: the Methods name only the automatic detector and not the visual check; they give another baseline and reference, which find 96.5% of the deposited CCEPs; they average ten pulses per pair where the code takes up to the run's median, and 15 pairs of patients 6 and 7 mix pulses at 1 and 2 mA, whose effect was not tested; and node proximity in the authors' model table counts each electrode's zero distance to itself, which the published code drops and which changes no outcome. In the paper, the p < 0.0001 printed for node proximity does not follow from t(852) = -3.47 and is 0.00055 in the authors' own output too, the legend of Figure S5 counts a negative correlation (patient 1, -0.25) among three positive ones, the vertical axes of patients 4 and 6 in Figure S3 agree with the deposited volumes only if they end at 50 and 25 and not at 60 and 30, and the median of 18% of nodes in the SOZ is 19% over the eleven patients with a delineated zone. One question is put to the paper's authors: how the marginal and conditional R2 were computed, as the squared correlation with the prediction would give a marginal value of 0.006 against the paper's 0.04.

The author's points on the protocol: it does not say how to treat the authors' deposited result files, and everything was computed again and those files used for comparison only; it has no outcome label for claims that can only be tested from derived data, which was recorded as a deviation on each claim it affects; the severity table does not cover a conflict between file and paper where neither can be shown right, and at most major was used; the rule that the outcome is the one all readings give sits awkwardly with criteria that accept a match under any one reading, and the criterion was followed with every reading shown; it is unclear whether variants listed only in the claims file's header must be run, and the detector with the Methods' baseline and reference was left out at first, as it means streaming most of the 48 GB; and nothing says how to handle a method that exists only in R when the environment is Python only, so the Jaccard test and the mixed model were written in Python, the former differing from the package's compiled source in one extreme tail (2.7e-8 against 7.3e-8).

`summaries/jelsma-2025-01.md`:

The paper's main findings held up in this data, starting from the brain networks the authors deposited. Structural and effective connectivity overlapped more than expected by chance in all 13 patients, and the number of connections per electrode correlated between the two in nine. Effective connectivity and electrode spacing predicted structural connectivity across patients, while the seizure onset zone and contact volume did not. The link between the two kinds of connectivity depends on a visual check of the stimulation responses that the paper's Methods do not mention; without it, the group-level relation is not significant. The structural networks themselves could not be rebuilt, because the MRI and CT images are not in the dataset.

## End of run

13 turns, 1 minutes, $0.93 at API prices, result: success.
