# taylor-2025 · recorder · run 52754365835

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5 | while read f; do echo "=== $f"; cat "$f"; done; echo; head -n 3 docs/pilot-notes/knierim-2000-02.md | cut -c1-300; python tools/readme_row.py taylor-2025; ls -la transcripts/taylor-2025 claims/taylor-2025.yaml attempts/taylor-2025-01.yaml; grep -n -B3 -A25 ds005594 targets/dandisets.json; ls -t summaries | head -3
```

**Agent calls Read**

```json
{
 "file_path": "attempts/taylor-2025-01.yaml",
 "allow_large": true
}
```

**Agent calls Read**

```json
{
 "file_path": "claims/taylor-2025.yaml",
 "allow_large": true
}
```

```
<persisted-output>
Output too large (38KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d791059f-bb29-4385-9f90-cf98c6cd1763/tool-results/biqx56rxq.txt

Preview (first 2KB):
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
distance in hippocampal cells" (eLife 12:e83930), re-analyses CA1 recordings of
Kraus et al. (2013) from six rats running on a treadmill for a fixed time or a
fixed distance, and reports that distance cells are the majority in
fixed-distance sessions (67%) and time cells in fixed-time sessions (68%). The
claims were written from the version of record and the authors' code, without
[... 14 more lines not kept]
```

```
1	schema_version: 3
2	id: taylor-2025-01
3	datasets:
4	- archive: openneuro
5	  id: ds005594
6	  version: 1.0.3
7	  doi: 10.18112/openneuro.ds005594.v1.0.3
8	  relation: primary
9	paper: doi:10.1162/nol.a.19
10	date: '2026-12-30'
11	entry: taylor-2025
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 1569 more lines not kept]
```

```
1	# Claims for Taylor, Sinn, Iaia & Fiebach (2025), "Beyond Letters: Optimal Transport as a Model for
2	# Sub-Letter Orthographic Processing", Neurobiology of Language, doi:10.1162/nol.a.19.
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-29,
4	# protocol as stated in docs/protocol.md.
5	#
6	# Text read. The published article as served by PubMed Central (PMC12534030, open access JATS): main
7	# text, Methods and figure legends; and the Supplementary Materials (PDF, 32 pages, sections A to G),
8	# read from text extracted from the PDF. "Supp. A" to "Supp. G" below are its sections. The PDF of the
9	# article was not supplied, so its figures were read from the figure files in the authors' repository
10	# (fig/, same commit as the code). The supplement is a PDF only, so tools/claims_check.py run on the
11	# main text alone reports the quotes from it as not found; they are found when the extracted text of
12	# the PDF is given as well. The main text prints the lower bound of one interval as "[-008, 0.036]", a
13	# misprint for -0.008 (Figure 4 shows it), so the checker reports that value too.
14	#
15	# Code read. https://gin.g-node.org/JackEdTaylor/lettersim-ot-rsa (the paper's link), commit
16	# cb102ba93b93bb3aa8ae1e5c411bbb7ff503814a. It holds the model RDMs (00_get_orth_model_rdms.py,
17	# 01_get_corpus_model_rdms.py), preprocessing (02_preprocessing.py), neural RDMs and noise ceiling
18	# (03_get_neural_rdms.py), the Bayesian models (04_rsa.R to 10_sensitivity_analysis.R), the figure code
19	# (fig_code/), the letter-image library (scold/), the font (Arial-Lgt.ttf) and the computed model RDMs
20	# (stim_sim/, including those of the ANN layers). No script that trains the ANNs was seen in it. The
[... 628 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d791059f-bb29-4385-9f90-cf98c6cd1763/tool-results/biqx56rxq.txt",
 "allow_large": true
}
```

```
1	=== docs/pilot-notes/abramson-2023-01.md
2	# abramson-2023, Abramson et al. 2023
3	
4	Ten claims reproduced on the dataset, three partially and three not
5	reproduced; none is blocked. Seven outcomes rest on an assumption, the rule for
6	keeping cells, which the paper leaves open: all 12 combinations of its readings
7	were run, and where they differ the one whose counts are closest to the paper's
8	444 and 235 cells (acb) decides, as the claims file directs. Both verification
9	rounds agreed with all 16 outcomes and nothing was proposed after the second,
10	so there was no third round. It pins version 288013. The paper, Abramson,
11	Kraus, White, Hasselmo, Morris and Derdikman, "Flexible coding of time or
12	distance in hippocampal cells" (eLife 12:e83930), re-analyses CA1 recordings of
13	Kraus et al. (2013) from six rats running on a treadmill for a fixed time or a
14	fixed distance, and reports that distance cells are the majority in
15	fixed-distance sessions (67%) and time cells in fixed-time sessions (68%). The
16	claims were written from the version of record and the authors' code, without
17	the figure images, so counts printed only in figures are not held to a value.
18	Every claim could be tested, but on 15 of the paper's 18 sessions, and rat
19	BK49's own dependence on session type could not. Cell type depends on session
20	type in every reading (chi-square 28.2, p = 1.1e-07 in the adopted one, against
[... 528 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/taylor-2025; ls; wc -w *report.md; cat author-report.md
```

```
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
claims.md
verifier-1-report.md
verifier-1.md
verifier-2-report.md
verifier-2.md
verifier-3-report.md
verifier-3.md
 1070 author-report.md
  531 author-revise-1-report.md
[... 92 more lines not kept]
```

**Agent calls Bash**

```bash
cat author-revise-*-report.md claims-report.md claims-check-report.md
```

**Agent calls Bash**

```bash
cat verifier-1-report.md
```

```
The round 1 revision is finished: every point in the verifier's report is fixed or answered, and round 1 is recorded under `verifications`. The final clean run passed on all three notebooks (35, 28 and 45 minutes), and the entry check gives 0 errors. Nothing was committed.

**Text to correct:** the text in two notebooks still quotes five numbers from my development run. The record has the clean-run values and names each mismatch. No outcome depends on them. Correcting the text needs another run of about 1 h 49 min, which did not fit before the stop time.

| Claim | Notebook text | Clean run |
|---|---|---|
| `fig4-h1-wasserstein-positive`, Bayes factor | 506 | 508 |
| `fig7a-p1-gromov-lowest`, Gromov-Wasserstein median | 0.111 | 0.109 |
| `fig7b-p1-jaccard-variability`, Wasserstein range | 0.052 | 0.051 |
| `fig7a-gromov-later`, peak and highest Wasserstein | 0.137 and 0.097 | 0.138 and 0.098 |
| `fig7a-gromov-later`, bins above the best Wasserstein | 62 | 64 |

## Outcomes
There are now 17 reproduced, 5 partially reproduced, 7 not reproduced and 4 blocked. Seven changed:

| Claim | Round 1 | Now |
|---|---|---|
| `fig5a-early-peak` | partial | reproduced |
| `fig4-partial-wasserstein` | reproduced | partial |
| `supp-d-all-channels-similar` | reproduced | partial |
[... 158 more lines not kept]
```

```
**A. Outcomes**

The claims file has 33 claims. I count 20 reproduced, 6 partially reproduced, 3 not reproduced and 4 blocked. Main analysis means the Methods pipeline P with response reading (a). The paper states no chance level for any selection, so there was none to compare.

| Claim | My outcome | Reason |
|---|---|---|
| preprocessing-epochs-kept | not_reproduced | Mean excluded is 8.67 (a) or 8.53 (b), against a limit of 8.217. The percentage also fails on either base. The other four values pass. Only "amplitude only" (6.93) fits, and O1 does not allow that reading. |
| preprocessing-channels-interpolated | reproduced | Mean 1.533, max 5 (cell 16). |
| supp-c-no-exclusions | reproduced | At most 12 errors, at most 5 bad channels, at least 20 epochs per letter (cell 18). |
| supp-b-ica-64-components-fail | partially_reproduced | 32 components explain 96.08% with one eye component (0.997). 64 components explain 0.00%, not 4.1 ± 0.41, with no eye component. That is less than half of the 32-component value. |
| supp-b-ica-lowpass-similar | reproduced | 96.1% and 96.6% explained. RMS difference 0.376 µV, against 0.861 and 0.914 from the ERP without ICA. The outcome rests on the criterion's assumed measure. |
| fig2d-model-rdm-correlation | reproduced | ρ = 0.583; five fonts give 0.546 to 0.611. I got 0.603 with the real font (B1). |
| fig4-h1-wasserstein-positive | reproduced | Median 0.0525 (limit 0.055), BF about 36,000. The margin is small (B2). |
| fig4-jaccard-correlation | partially_reproduced | Median 0.0424 is outside 0.014 ± 0.022 and the HDI [0.023, 0.063] excludes zero. It is below Wasserstein. |
| fig4-partial-wasserstein | reproduced | 0.0343 [0.014, 0.054], above Jaccard's 0.0145. |
| fig4-partial-jaccard | not_reproduced | +0.0145: wrong sign and outside tolerance. Only 12% of draws are below zero. |
| fig4-h2-wasserstein-above-jaccard | partially_reproduced | Both BFs are 4.39: equal, above 1, below 15. |
| fig4-noise-ceiling | partially_reproduced 
[... 92 more lines not kept]
```

**Agent calls Bash**

```bash
cat verifier-2-report.md verifier-3-report.md
```

```
**Round 2 verification, taylor-2025-01**

Counts from the claims file and the attempt record: 33 claims, 33 outcomes. 17 are reproduced, 5 partially reproduced, 7 not reproduced and 4 blocked. The README table and the notebook summaries give the same outcomes.

Cell numbers are 0-based. R = `reproduce_taylor_2025`, I = `ica_and_distance_checks`, G = `geometric_variants`.

## 1. Outcomes

I agree with all 33 outcomes as the criteria are written. One is lenient.

| Claim | Outcome | Agree | Basis |
|---|---|---|---|
| preprocessing-epochs-kept | not reproduced | yes | Mean 8.67 (a) or 8.53 (b), limit 8.217 (R16) |
| preprocessing-channels-interpolated | reproduced | yes | 1.533, max 5 (R20) |
| supp-c-no-exclusions | reproduced | yes | At most 12 errors and 5 bad channels, at least 20 epochs (R23) |
| supp-b-ica-64-components-fail | partial | yes | 0.00% against 96.08%; eye component only with 32 (I5) |
| supp-b-ica-lowpass-similar | reproduced | yes | 0.376 µV, below 0.861 and 0.914 (I8) |
| fig2d-model-rdm-correlation | reproduced | yes | 0.614, limit 0.627 (R26) |
| fig4-h1-wasserstein-positive | reproduced | yes | 0.0363, BF 508 (R29) |
| fig4-jaccard-correlation | not reproduced | yes | 0.0402, above Wasserstein's 0.0363 (R32) |
[... 154 more lines not kept]
```

**Agent calls Bash**

```bash
cd ../..; python3 - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
def w(x,p=''):
    if isinstance(x,dict):
        if any(isinstance(v,str) and 'ds005594' in v for v in x.values()): print(p,json.dumps(x,indent=1)[:4000]); return
        for k,v in x.items():
            if 'ds005594' in k: print(p,k,json.dumps(v,indent=1)[:4000])
            else: w(v,p+'/'+k)
    elif isinstance(x,list):
        for i,v in enumerate(x): w(v,p+f'[{i}]')
w(d)
E
cat tools/readme_row.py | head -60; for f in zynudheen-2026-01 zhu-2026-01 zhu-2023-02; do echo "== $f"; cat summaries/$f.md; done; grep -n -A40 '^# 0' docs/pilot-notes/knierim-2000-02.md | head -5
```

```
"""The README's table row for a paper, from its latest attempt.

    python tools/readme_row.py PAPER              # print the row (a paper key, or a dataset listed for one)

Counts are of the paper's findings on the dandiset, including those that name its codes from
elsewhere (`with_labels`); findings that also use outside data (`with_inputs`) are shown in brackets;
findings on data in other archives (`elsewhere`) and the registry's link checks (`kind: link`) are
left out, as the README says. A deprecated attempt's row has no counts.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
[... 51 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i 'ds005594\|taylor-2025' -r targets docs questions README.md 2>/dev/null | cut -c1-300 | head; ls targets; head -c 700 targets/dandisets.json; grep -c openneuro -i targets/dandisets.json; ls questions | grep taylor; tail -c 900 targets/dandisets.json
python3 - <<'E'
import yaml
c={x['id']:x.get('data','dataset') for x in yaml.safe_load(open('claims/taylor-2025.yaml'))['claims']}
r=yaml.safe_load(open('attempts/taylor-2025-01.yaml'))['outcomes']
for o in r: print(c[o['claim']],o['outcome'],o.get('assumed'),o.get('seed_sensitive'),o['claim'])
print(sum(bool(o.get('assumed')) for o in r))
E
git status --short
```

```
targets/openneuro.json:8205:   "id": "ds005594",
targets/openneuro.json:8207:   "url": "https://openneuro.org/datasets/ds005594/versions/1.0.3",
targets/openneuro.json:8208:   "doi": "10.18112/openneuro.ds005594.v1.0.3",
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
{
[... 105 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 8198,8245p targets/openneuro.json; ls -la scripts | head -3; ls docs/pilot-notes/*aylor* summaries/taylor* 2>&1 | head
```

```
"pmid": "35360282",
     "pmcid": "PMC8960456"
    }
   ],
   "catalystneuro": []
  },
  {
   "id": "ds005594",
   "name": "Alphabetic Decision Task (Arial Light Font)",
   "url": "https://openneuro.org/datasets/ds005594/versions/1.0.3",
   "doi": "10.18112/openneuro.ds005594.v1.0.3",
   "published_version": "1.0.3",
   "git_commit": "88aafb05cba315117c8b9598c2bb92851c6e6fe7",
   "versions": 4,
   "latest": true,
   "published": "2024-11-12",
   "license": "CC0",
   "bids_version": "1.7.0",
   "modalities": [
    "eeg"
[... 31 more lines not kept]
```

**Agent calls Bash**

```bash
cat > docs/pilot-notes/taylor-2025-01.md <<'E'
# taylor-2025, Taylor et al. 2025

Thirteen claims reproduced on the dataset, four partially and six not
reproduced, and none blocked; the ten claims that also use other inputs or no
EEG (`with_inputs`) are counted apart, with four reproduced, one partially, one
not reproduced and four blocked. Twenty-four outcomes rest on an assumption, in
all but one of them that Arimo, an open font made lighter to match the ink of
Supplementary Figure 8, stands in for the paper's Arial Light, which is not in
the dataset. The first two verification rounds each agreed with all 33
outcomes, but seven changed between them, when the author took a closer
stand-in font and aligned the letters at 250 pixels as round 1 asked. After
round 2 the author proposed ten further changes, and a third round agreed with
none: they came from a run in which the authors' GIN repository served the real
font and the network RDMs, and the server refused the re-execution (HTTP 403),
so no executed output shows them. The verifier called this a lack of evidence,
not evidence that the changes are wrong; the verified outcomes stand and the
ten proposals stay in the record. It pins version 1.0.3. The paper, Taylor,
Sinn, Iaia and Fiebach, "Beyond Letters: Optimal Transport as a Model for
Sub-Letter Orthographic Processing" (Neurobiology of Language,
doi:10.1162/nol.a.19), compares the EEG responses of 15 participants to 30
German letters with two measures of letter shape, and reports that Wasserstein
distance predicts the neural dissimilarities at 150 to 225 ms better than
Jaccard distance, and about as well as the best layers of ResNet-50 and
CORnet-Z. The claims were written from the published article, its supplement
and the authors' code, which was read but not run. The three claims on Figure 8
are blocked because the RDMs of the six networks are only on the GIN server,
and `supp-g-ann-letter-accuracy` because the trained networks were not found
anywhere. The Wasserstein correlation reproduces (median 0.036 against 0.035,
Bayes factor 508), but its advantage over Jaccard distance in the planned window
does not: the Jaccard median is 0.040 against 0.014, and the Bayes factors for
the difference are 0.54 against 23.37. The Methods concatenate the samples of
the window and the code, as the claims file describes it, averages them; with
averaging the Bayes factors are 34 with the main font and 8.1 to 1,332 with four
others. The font matters too, as the main stand-in is the only one of five that
puts Jaccard above Wasserstein distance with concatenated samples. The time
course reproduces better, with peaks of 0.156 at 100 ms and 0.1205 at 110 ms,
the second only 0.0005 inside its limit, and an advantage of Wasserstein
distance that is largest at 140 ms. `fig7-wasserstein-outperforms-jaccard` holds
in 10 of 16 pairs over both windows but in 4 of 8 in the planned one, and
`fig7-invariance-no-gain-poi` fails because one Jaccard variant lies about 0.006
above the default. `preprocessing-epochs-kept` fails on a mean of 8.67 excluded
epochs against 7.47. Round 1 found the font weak, the letters drawn too small
for the Wasserstein distance and the marginal outcomes untested; in reply four
other fonts, more seeds and a partial look at Figure 8 with two public networks
were added. Round 2 found sentences the outputs did not support, among them
some that blamed the paper's text and code where the font alone could explain a
failure, which were corrected. The author asked a reader no questions. The
first clean run took 57.9 minutes and the three notebooks of the first revision
35, 28 and 45 minutes; two development runs failed, one killed for memory and
one hung for 40 minutes, and in the second revision the full run did not fit the
2-hour limit of one command, so its four notebooks were run separately.

The snapshot holds no stimulus images and no font file, only each letter's
identity and the font names, and no electrode positions, so no comparison with
letter shape can be made from the dataset alone as the paper made it (major).
The other findings on the data are minor. The README says that the join of
sub-01's two recordings is marked with a boundary event, but neither events.tsv
nor the .vmrk file has one; 869 of 918 trials are present, with 82 in block 10
and 1 in block 11, so block numbers around the join are not reliable. Rows of
type "BAD incorrect" repeat the stimulus, accuracy and block of the trial they
follow, so selecting by stimulus counts these letter trials twice (25 rows in 11
recordings), and events.json does not describe the type. The 28 targets without
a response have accuracy 0 where events.json says n/a. In the paper's code, the
averaging over time departs from the Methods, and the noise ceiling, which uses
no model and no font, points to it as the source of the printed numbers: 0.094
to 0.302 with averaging and 0.235 to 0.387 with concatenation, against about
0.085 to 0.297 in Figure 4. Two further findings on the code are not confirmed
by an executed output: four letters (the sharp s and the three umlauts) may be
mislabelled in the authors' neural RDMs, which would concern 110 of the 435
pairs, and the stored Jaccard distances with translation may compare letters in
two different fonts. In the paper, the largest number of excluded epochs, 43,
equals the letter trials missing from sub-01's recording, while the stated rule
on key presses gives 45. The questions put to the paper's authors are whether
the averaging was intended and the Methods should say so, whether letter trials
with a key press were excluded, how the ERPs after the two ICA filters were
judged "almost identical", whether the letter images, model RDMs and network
RDMs can be deposited with the dataset, whether the labels of the four letters
can be confirmed, and whether the variants of Figure 7 used Arial Light for both
letters.

The author's points on the protocol: no block reason fits data that are public
but refused to automated clients, and `not_runnable` was used at first for
Figure 8; five seeds for every random result are not affordable for ICA, and one
extra seed was run for the 32-component fits only; running every reading for
every claim was too costly, and the second response rule was at first run only
for the epoch count, the exclusions and Figure 4; the criterion of
`fig5b-partial-peaks` defines no partial outcome, and the protocol's general
definition was used; the README sits in the entry directory and lists outcomes,
so it was written from development results before the clean run; and the default
run limit is 60 minutes where the protocol allows 80 for the verifier, and 75
was passed.
E
cat > summaries/taylor-2025-01.md <<'E'
The paper's main findings hold up only in part in this data. Wasserstein distance, a measure of how far one letter's ink must move to form another, did predict differences between the EEG responses to letters, with an early peak near 100 ms. Its advantage over simple pixel overlap (Jaccard distance) did not reproduce in the planned 150 to 225 ms window (Bayes factor 0.54 against 23.37), most likely because the paper's code averages time samples that its Methods say are concatenated. In the time course, that advantage did appear, mostly before and at the start of the window. The comparison with neural networks could not be tested, because the authors' server refused access to the network data.
E
wc -w summaries/taylor-2025-01.md; grep -nE '—|–|\brather\b|\*\*' docs/pilot-notes/taylor-2025-01.md summaries/taylor-2025-01.md; awk 'length>80' docs/pilot-notes/taylor-2025-01.md; python - <<'E'
import yaml
for o in yaml.safe_load(open('attempts/taylor-2025-01.yaml'))['outcomes']:
    if o.get('assumed'): print('Arimo' in str(o['deviations']), o['claim'])
E
git status --short docs summaries
```

```
118 summaries/taylor-2025-01.md
False supp-b-ica-lowpass-similar
True fig2d-model-rdm-correlation
True fig4-h1-wasserstein-positive
True fig4-jaccard-correlation
True fig4-partial-wasserstein
True fig4-partial-jaccard
True fig4-h2-wasserstein-above-jaccard
True supp-f-prior-sensitivity
True supp-d-controls-do-not-explain
True supp-d-visual-size-early
True supp-d-letter-frequency-late
True supp-d-no-phonological-effect
True supp-d-all-channels-similar
True fig5a-early-peak
True fig5b-partial-peaks
True fig5a-poi-difference
True fig5c-evidence-periods
True fig5a-jaccard-negative-late
True fig7-invariance-no-gain-poi
[... 7 more lines not kept]
```

**Agent**

I've written both files and changed nothing else.

- **CatalystNeuro sentence:** I left it out because `ds005594` has no entry in `targets/dandisets.json`. It is an OpenNeuro dataset, listed in `targets/openneuro.json` without a `catalystneuro` field.
- **Unconfirmed results:** the values from the paper's own font appear in no executed output. The notes describe those ten proposals but don't give their numbers.

`docs/pilot-notes/taylor-2025-01.md`:

# taylor-2025, Taylor et al. 2025

Thirteen claims reproduced on the dataset, four partially and six not
reproduced, and none blocked; the ten claims that also use other inputs or no
EEG (`with_inputs`) are counted apart, with four reproduced, one partially, one
not reproduced and four blocked. Twenty-four outcomes rest on an assumption, in
all but one of them that Arimo, an open font made lighter to match the ink of
Supplementary Figure 8, stands in for the paper's Arial Light, which is not in
the dataset. The first two verification rounds each agreed with all 33
outcomes, but seven changed between them, when the author took a closer
stand-in font and aligned the letters at 250 pixels as round 1 asked. After
round 2 the author proposed ten further changes, and a third round agreed with
none: they came from a run in which the authors' GIN repository served the real
font and the network RDMs, and the server refused the re-execution (HTTP 403),
so no executed output shows them. The verifier called this a lack of evidence,
not evidence that the changes are wrong; the verified outcomes stand and the
ten proposals stay in the record. It pins version 1.0.3. The paper, Taylor,
Sinn, Iaia and Fiebach, "Beyond Letters: Optimal Transport as a Model for
Sub-Letter Orthographic Processing" (Neurobiology of Language,
doi:10.1162/nol.a.19), compares the EEG responses of 15 participants to 30
German letters with two measures of letter shape, and reports that Wasserstein
distance predicts the neural dissimilarities at 150 to 225 ms better than
Jaccard distance, and about as well as the best layers of ResNet-50 and
CORnet-Z. The claims were written from the published article, its supplement
and the authors' code, which was read but not run. The three claims on Figure 8
are blocked because the RDMs of the six networks are only on the GIN server,
and `supp-g-ann-letter-accuracy` because the trained networks were not found
anywhere. The Wasserstein correlation reproduces (median 0.036 against 0.035,
Bayes factor 508), but its advantage over Jaccard distance in the planned window
does not: the Jaccard median is 0.040 against 0.014, and the Bayes factors for
the difference are 0.54 against 23.37. The Methods concatenate the samples of
the window and the code, as the claims file describes it, averages them; with
averaging the Bayes factors are 34 with the main font and 8.1 to 1,332 with four
others. The font matters too, as the main stand-in is the only one of five that
puts Jaccard above Wasserstein distance with concatenated samples. The time
course reproduces better, with peaks of 0.156 at 100 ms and 0.1205 at 110 ms,
the second only 0.0005 inside its limit, and an advantage of Wasserstein
distance that is largest at 140 ms. `fig7-wasserstein-outperforms-jaccard` holds
in 10 of 16 pairs over both windows but in 4 of 8 in the planned one, and
`fig7-invariance-no-gain-poi` fails because one Jaccard variant lies about 0.006
above the default. `preprocessing-epochs-kept` fails on a mean of 8.67 excluded
epochs against 7.47. Round 1 found the font weak, the letters drawn too small
for the Wasserstein distance and the marginal outcomes untested; in reply four
other fonts, more seeds and a partial look at Figure 8 with two public networks
were added. Round 2 found sentences the outputs did not support, among them
some that blamed the paper's text and code where the font alone could explain a
failure, which were corrected. The author asked a reader no questions. The
first clean run took 57.9 minutes and the three notebooks of the first revision
35, 28 and 45 minutes; two development runs failed, one killed for memory and
one hung for 40 minutes, and in the second revision the full run did not fit the
2-hour limit of one command, so its four notebooks were run separately.

The snapshot holds no stimulus images and no font file, only each letter's
identity and the font names, and no electrode positions, so no comparison with
letter shape can be made from the dataset alone as the paper made it (major).
The other findings on the data are minor. The README says that the join of
sub-01's two recordings is marked with a boundary event, but neither events.tsv
nor the .vmrk file has one; 869 of 918 trials are present, with 82 in block 10
and 1 in block 11, so block numbers around the join are not reliable. Rows of
type "BAD incorrect" repeat the stimulus, accuracy and block of the trial they
follow, so selecting by stimulus counts these letter trials twice (25 rows in 11
recordings), and events.json does not describe the type. The 28 targets without
a response have accuracy 0 where events.json says n/a. In the paper's code, the
averaging over time departs from the Methods, and the noise ceiling, which uses
no model and no font, points to it as the source of the printed numbers: 0.094
to 0.302 with averaging and 0.235 to 0.387 with concatenation, against about
0.085 to 0.297 in Figure 4. Two further findings on the code are not confirmed
by an executed output: four letters (the sharp s and the three umlauts) may be
mislabelled in the authors' neural RDMs, which would concern 110 of the 435
pairs, and the stored Jaccard distances with translation may compare letters in
two different fonts. In the paper, the largest number of excluded epochs, 43,
equals the letter trials missing from sub-01's recording, while the stated rule
on key presses gives 45. The questions put to the paper's authors are whether
the averaging was intended and the Methods should say so, whether letter trials
with a key press were excluded, how the ERPs after the two ICA filters were
judged "almost identical", whether the letter images, model RDMs and network
RDMs can be deposited with the dataset, whether the labels of the four letters
can be confirmed, and whether the variants of Figure 7 used Arial Light for both
letters.

The author's points on the protocol: no block reason fits data that are public
but refused to automated clients, and `not_runnable` was used at first for
Figure 8; five seeds for every random result are not affordable for ICA, and one
extra seed was run for the 32-component fits only; running every reading for
every claim was too costly, and the second response rule was at first run only
for the epoch count, the exclusions and Figure 4; the criterion of
`fig5b-partial-peaks` defines no partial outcome, and the protocol's general
definition was used; the README sits in the entry directory and lists outcomes,
so it was written from development results before the clean run; and the default
run limit is 60 minutes where the protocol allows 80 for the verifier, and 75
was passed.

`summaries/taylor-2025-01.md`:

The paper's main findings hold up only in part in this data. Wasserstein distance, a measure of how far one letter's ink must move to form another, did predict differences between the EEG responses to letters, with an early peak near 100 ms. Its advantage over simple pixel overlap (Jaccard distance) did not reproduce in the planned 150 to 225 ms window (Bayes factor 0.54 against 23.37), most likely because the paper's code averages time samples that its Methods say are concatenated. In the time course, that advantage did appear, mostly before and at the start of the window. The comparison with neural networks could not be tested, because the authors' server refused access to the network data.

## End of run

13 turns, 1 minutes, $1.25 at API prices, result: success.
