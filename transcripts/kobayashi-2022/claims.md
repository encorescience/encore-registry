# kobayashi-2022 · claims · run 53124148436

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims | head -60; wc paper/*.txt
```

**Agent calls Read**

```json
{
 "file_path": "claims/fouke-2025.yaml"
}
```

```
1	# Claims for Fouke, He, Loring & Naumann (2025) on dandiset 001453.
2	# Source: the accepted author manuscript in PubMed Central (PMC12218792), full text, read
3	# from its Results, figure legends and STAR Methods. The version of record is not open access.
4	#
5	# When these criteria were written, the author had seen the data check only: the file list,
6	# subject metadata, frame rates, units, trial structure and stimulus codes of every file, and
7	# the extent of positions. No claim's analysis had been run. The author had also read the
8	# outputs printed in the paper's own analysis notebook (Fig1-S1.ipynb, GitLab commit 33a5c29),
9	# which include per-stimulus median speeds and angular velocities and its statistics.
10	#
11	# The dandiset holds only the freely swimming tracking data of Figure 1 and Figure S1. Its
12	# stimulus codes 0 to 20 carry no names. The names come from the paper's code and from the
13	# stimulus software's protocol file (see stimulus-code-link), so the claims that need them
14	# use outside data and depend on that claim.
15	#
16	# Method choices fixed here, from the paper's Fig1-S1.ipynb where the Methods are silent: a
17	# trial is one stim_index; tracked frames only; positions smoothed with a Savitzky-Golay filter
18	# (21 frames, order 2); trials rejected when the absolute cumulative heading change exceeds
19	# 1000 degrees in the first 10 s or 2000 degrees in the first 35 s, or the mean speed exceeds
20	# 100 mm/s; measures taken from 3 s to 35 s after the first frame (the 3 s stationary phase is
[... 302 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat tools/claims_check.py
```

```
"""Check a claims file against the full text of its paper.

    python tools/claims_check.py claims/<dandiset>/<doi>.yaml paper/<text>.txt [more texts ...]

Validates the file against schemas/claims.schema.json, checks every quote word for word
(fragments split on "...", found in order) and looks for every recorded p-value and
confidence-interval bound in the text. The text may be plain text, HTML or JATS XML; several
files (a paper and its supplement) are searched together. A value printed in a form the
checker does not know (a garbled PDF glyph, "p = 0.04, 0.05 and 0.16") is reported, to be
confirmed by reading. Exits non-zero on any problem.
"""

from __future__ import annotations

import html
import re
import sys
import unicodedata
from pathlib import Path

[... 93 more lines not kept]
```

**Agent calls Grep**

```json
{
 "pattern": "^#",
 "path": "docs/protocol.md",
 "output_mode": "content"
}
```

```
1:# Protocol for an attempt
43:## Reader
45:### 1. Get the paper
59:### 2. Read the paper's code
69:### 3. Write the claims file
165:### 4. Data from outside the paper's own recordings
173:### 5. Check
186:### 6. Answer questions
199:## Author
215:### 1. Establish what can be tested
374:### 2. Check the data against its description
402:### 3. Write the entry
536:### 4. Lock, check and run
556:### 5. Record the attempt
695:### 6. Hand over for verification
733:## Repeat attempts
799:## Local and remote datasets
822:## Verifier
826:### Round 1: without the author's conclusions
851:### Round 2: with the author's conclusions
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper claims; wc paper/*.txt; cat schemas/claims.schema.json
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 24,
 "limit": 350
}
```

```
24	the paper before anyone analyses the data, and every method the analysis uses
25	comes from the paper. Where the paper leaves a method open, the choice made is
26	stated as an assumption, and the outcome is marked as resting on it.
27	
28	Reader runs are made with the [Paper run](../.github/workflows/papers.yml)
29	workflow (roles `claims`, `claims-check` and `answer`), the only runs that
30	write the claims file. The other runs are made with the
31	[Agent run](../.github/workflows/attempt.yml) workflow, one role at a time:
32	`author`, `author-answers` when a reader answered a question on the claims
33	file, `verifier-1`, `author-revise-1`, `verifier-2`, `author-revise-2`, and,
34	when the last of these proposes changes of outcome, `verifier-3` and `author-revise-3`. Each run's
35	transcript and final report are kept in
36	[`transcripts/<paper>/`](https://github.com/encorescience/encore-registry/tree/main/transcripts). Records are filed under the paper's
37	key, its first author's surname and year (`tingley-2021`; papers/keys.yaml),
38	and the datasets it is tested on are listed in `papers/datasets/<paper>.yaml`
39	([paper-first.md](paper-first.md)). A dataset's folder name is its identifier
40	on DANDI and `<archive>-<id>` otherwise ([archives.md](archives.md)). The
41	pipeline is described in [pipeline.md](pipeline.md).
42	
43	## Reader
[... 330 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper; wc paper/*.txt; ls claims/koba*; cat schemas/claims.schema.json
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1073-pnas.2116944119.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
which pdftotext; mkdir -p $TMPDIR; pdftotext -layout paper/*.pdf $TMPDIR/supp.txt && wc $TMPDIR/supp.txt; python -c "import pypdf" ; python -c "import fitz"; cat papers/datasets/kobayashi-2022.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1073-pnas.2116944119.supp-pnas.2116944119.sapp.pdf"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
curl -sS -m 60 https://api.osf.io/v2/nodes/qkrhm/files/osfstorage/ | head -c 3000; echo; curl -sS -m 60 https://api.osf.io/v2/nodes/qkrhm/ | head -c 2000
```

Result: the fetched text is not kept.

**Agent**

The main text, Methods and supplement are all here, and the paper's OSF project is reachable. I'm now reading its analysis code folder and leaving its data folder unopened.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/osf && cd $TMPDIR/osf && curl -sS -m 60 "https://api.osf.io/v2/nodes/qkrhm/files/osfstorage/627a94e0c23534082d44b8d7/?page%5Bsize%5D=100" > l.json && python -I -c "
import json
for f in json.load(open('l.json'))['data']:
    a=f['attributes'];print(a['kind'],a['name'],a['size'],a['date_modified'],a['current_version'],a['extra']['hashes'],f['links'].get('download'), f['id'])"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/osf && curl -sSL -m 60 https://osf.io/download/ek6b2/ -o c.m; sha256sum c.m; cat c.m; echo; echo ======; curl -sS -m 60 "https://api.osf.io/v2/nodes/qkrhm/wikis/" | head -c 1500; echo; curl -sS -m 60 "https://api.osf.io/v2/nodes/qkrhm/children/" | head -c 600
```

**Agent calls Bash**

```bash
ls -t claims | head -3; grep -l "TFCE" claims/*.yaml | head -5; grep -l -i "searchlight" claims/*.yaml | head
```

Result: the fetched text is not kept.

```
zynudheen-2026.yaml
zhong-2026.yaml
zhuang-2025.yaml
claims/bierlich-2024.yaml
claims/gaston-2023.yaml
claims/sicardi-2026.yaml
claims/arsenault-2019.yaml
claims/feng-2021.yaml
claims/fuentes-guerra-2026.yaml
claims/grootswagers-2024.yaml
claims/kidder-2025.yaml
claims/meshulam-2021.yaml
claims/moerel-2022.yaml
claims/robinson-2025.yaml
claims/schuck-2016.yaml
```

**Agent calls Bash**

```bash
pip install -q --target $TMPDIR/pp pypdf 2>&1 | tail -2; PYTHONPATH=$TMPDIR/pp python - <<'E'
import os,glob
from pypdf import PdfReader
r=PdfReader(glob.glob('paper/*.pdf')[0])
t="\n".join(p.extract_text() for p in r.pages)
open(os.environ['TMPDIR']+'/supp.txt','w').write(t); print(t)
E
echo $TMPDIR
python -c "
from math import sqrt
from scipy import stats as s
for r in(.6,.09,.43,.11,.57,.51,.47,.28):
  t=r*sqrt(18/(1-r*r));print(r,s.t.sf(t,18),2*s.t.sf(t,18))"; git status --short
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > claims/kobayashi-2022.yaml <<'E'
# Claims for Kobayashi, Kable, Hsu & Jenkins (2022), PNAS, "Neural representations of others'
# traits predict social decisions", on OpenNeuro ds004128.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2027-01-01,
# protocol as stated in docs/protocol.md.
#
# Text read: the version of record as served by PubMed Central (PMC9295729, JATS, flattened), main
# text with Materials and Methods, and the SI Appendix PDF (Figures S1 and S2, Table S1). The
# main figures were not supplied as images, so they were read from their legends only. The
# reference list is not in the text, so references 42 and 94, which the Methods cite for the
# distance formula and the covariance shrinkage, could not be identified from it.
#
# Code read: the "analysis code" folder of the OSF project the paper links (osf.io/qkrhm). It holds
# one file, choicecorr_permutation.m (version 1, 2022-05-25, sha256 367e8992...d067), which makes
# Figure 1C. There is no code for the fMRI analyses, for Figure S1, for the separate payoffs of
# Figure S2, or for the second RSA. The project's data folder was not opened.
#
# The data the paper used. 43 people were scanned; 1 was removed for image artifacts and 10 for
# motion (frame-wise or cumulative displacement above 2 mm or 2.5 degrees), leaving 32 (22 women, 10
# men, 18 to 64 years, mean 27.5). 3T Siemens Trio; T1-weighted MPRAGE, 1 mm; EPI, 3 mm voxels, 0.15
# mm gap, 32 oblique slices, TR 2 s, TE 30 ms; two runs of 80 trials. Each trial shows one of 20
# recipients for 2.5 to 5.5 s (occupation, accountant, surgeon, lawyer, nurse, stay-at-home parent,
# Olympic athlete, farmer; nationality, Japanese, Irish, British, Spanish, Greek; ethnicity, Jewish,
# Arab; mental disability; elderly; drug addiction; homeless; welfare recipient; prison inmate), then
# two allocations, then a choice by button within 5 s. Each recipient is seen once with each of eight
# payoffs (self, recipient), each against $10/$10. Advantageous, (20, 5), (15, 9), (14, 6);
# disadvantageous, (5, 20), (9, 15), (6, 14); equal, (5, 5), (15, 15). Each recipient comes four times
# per run. After the scan participants rated each recipient's warmth and competence.
#
# Outside data. Every behavioural and fMRI analysis uses the warmth and competence ratings of an
# independent online sample (n = 252, study 1b of the authors' earlier study, reference 8, named
# in the SI as Jenkins et al., 2018), not those of the scanned participants. The code reads them
# from a file "wc.txt" (columns Target, w_behav, c_behav), which is not in the code folder. Every
# claim therefore has data with_inputs. The paper says that the raw data and code are on OSF and
# the raw fMRI data on OpenNeuro; it does not say which of the two holds the choices.
#
# Behavioural method, called B below.
#  - Choice frequency (code). For each recipient, the number of trials, pooled over participants
#    and over the payoffs in question, in which the unequal allocation was chosen, divided by the
#    number of those trials with a response. Trials without a response are left out.
#  - Correlation. Pearson's r over the 20 recipients between that frequency and the independent
#    rating (Results; code). Recipients are to be matched by name; the code relies on alphabetical
#    order in both tables.
#  - Test (Methods; code). 9,999 random permutations of the recipients; P = (count + 1) / 10,000.
#    The difference between the two effects is r(warmth) minus r(competence), compared with the same
#    difference under the same permutations.
#  - Tail. The Methods do not name it. The printed P values are one-tailed (r = -0.09 with 20
#    recipients has P near 0.35 in one tail and 0.71 in two; 0.331 is printed), in the direction of a
#    negative correlation. The code counts permuted values at or above the observed one, which for
#    a negative r gives 1 minus the printed P. The criteria use the tail the printed values imply,
#    and the two-tailed P is shown as a variant.
#  - Side. The Methods say the equal allocation was always on the left; the code takes the
#    alternative from the log's left-hand columns (You_payoff_L) and counts a choice of "L" as
#    choosing it. Choices are therefore to be read from the amounts, and the side the log uses
#    is to be stated.
#
# Inconsistencies in the paper. The SI legend of Figure S2a gives one payoff as $20-$6; the Methods, the
# code and the same legend's "20-5" give $20, $5. The r and P values printed for the 14-6
# payoff (-.60, .004; -.09, .331; .004) are the same as those printed for all advantageous trials
# together. The legend of Figure 2B leaves out the right premotor cortex, which the Results and Table
# S1 include. The legend of Figure S2d has "right" for warmth and "left" for competence, against
# the panel's axis labels.
#
# Claims of absence carry no expected value, as they are judged on the paper's test alone; the
# reported r is in the criterion for comparison.
schema_version: 2
paper: doi:10.1073/pnas.2116944119
claims:
- id: figs1-ratings-consistent
  statement: The scanned participants' average ratings of the 20 recipients' warmth and competence
    are highly correlated with the ratings of the independent online sample (r = .943 for warmth
    and .978 for competence).
  source: SI Appendix, Figure S1 and its legend; cited in Results, Experimental Paradigm, paragraph 1
  quote: >-
    These two sets of ratings are highly correlated (warmth: Pearson's r = .943, competence: r = .978),
    demonstrating the robustness of trait perceptions.
  expected:
  - quantity: Pearson's r over 20 recipients, warmth, scanned against independent ratings
    value: 0.943
    tolerance: 0.094
  - quantity: Pearson's r over 20 recipients, competence, scanned against independent ratings
    value: 0.978
    tolerance: 0.098
  criterion: Pearson's r over the 20 recipients between the average rating of the 32 scanned
    participants and the independent sample's rating, for each dimension (Methods, Recipient
    Identities; Figure S1 legend). Figure S1 plots both on a scale from -3 to 3. The
    paper does not say whether the ratings were standardised after averaging, which leaves r
    unchanged, or within each participant before averaging, which does not. The readings are (a) the
    average of the raw ratings and (b) the average of each participant's z-scored ratings.
    Reproduced when both values are within tolerance under one reading; partially reproduced when
    only one dimension is.
  data: with_inputs
- id: fig1c-adv-warmth
  statement: In advantageous inequity trials participants choose the unequal allocation less often
    the warmer the recipient (r = -0.60, permutation P = 0.004).
  source: Figure 1C, left; Results, Context-Dependent Effects of Others' Traits on Social Decisions,
    paragraph 1
  quote: In advantageous inequity trials, participants were less likely to choose the unequal
    allocation (and more likely to choose the equal allocation) when the recipient's warmth was
    higher (Pearson's r = −0.60; permutation P = 0.004)
  statistics:
  - test: permutation test of Pearson's r, 9,999 iterations
    statistic: r = -0.60
    p: 0.004
    n: 20 recipients, choices of 32 participants
  expected:
  - quantity: Pearson's r, unequal choice frequency against warmth, advantageous trials
    value: -0.60
    tolerance: 0.06
  criterion: Method B of the opening comment (Methods, Behavioral Data Analysis, paragraph 2, and
    choicecorr_permutation.m), over the payoffs (20, 5), (15, 9) and (14, 6) together. Reproduced
    when r is within tolerance and the one-tailed permutation P is below 0.05. Partially reproduced
    when r is negative with P below 0.05 but outside the tolerance.
  data: with_inputs
- id: fig1c-adv-no-competence
  statement: In advantageous inequity trials the choice of the unequal allocation is not
    correlated with the recipient's competence (r = -0.09, P = 0.331).
  source: Figure 1C, left; Results, Context-Dependent Effects of Others' Traits on Social Decisions,
    paragraph 1
  quote: Their choices about advantageous inequity were not correlated with competence ( r = −0.09;
    P = 0.331)
  statistics:
  - test: permutation test of Pearson's r, 9,999 iterations
    statistic: r = -0.09
    p: 0.331
    n: 20 recipients, choices of 32 participants
  criterion: A claim of absence, judged on the paper's test, method B of the opening comment, over the
    three advantageous payoffs together. Reproduced when the one-tailed permutation P (tail of
    negative correlations) is 0.05 or more, not reproduced when it is below. The r is given
    either way, beside the reported -0.09.
  data: with_inputs
- id: fig1c-adv-warmth-stronger
  statement: In advantageous inequity trials the effect of warmth on choices is stronger than that
    of competence (P = 0.004).
  source: Results, Context-Dependent Effects of Others' Traits on Social Decisions, paragraph 1
  quote: and the effect of warmth was stronger than that of competence ( P = 0.004)
  statistics:
  - test: permutation test of the difference between the two correlations, 9,999 iterations
    p: 0.004
    n: 20 recipients, choices of 32 participants
  criterion: Method B of the opening comment. The difference r(warmth) minus r(competence) over the
    three advantageous payoffs together is compared with the same difference under 9,999
    permutations of the recipients (Methods, Behavioral Data Analysis, paragraph 2, and code).
    Reproduced when the difference is negative and its one-tailed P (share of permuted differences
    at or below it) is below 0.05.
  data: with_inputs
- id: fig1c-disadv-competence
  statement: In disadvantageous inequity trials participants choose the unequal allocation less often
    the more competent the recipient (r = -0.43, P = 0.040).
  source: Figure 1C, right; Results, Context-Dependent Effects of Others' Traits on Social Decisions,
    paragraph 1
  quote: in disadvantageous inequity trials, participants were less likely to choose the unequal
    allocation when the recipient's competence was higher ( r = −0.43; P = 0.040)
  statistics:
  - test: permutation test of Pearson's r, 9,999 iterations
    statistic: r = -0.43
    p: 0.04
    n: 20 recipients, choices of 32 participants
  expected:
  - quantity: Pearson's r, unequal choice frequency against competence, disadvantageous trials
    value: -0.43
    tolerance: 0.043
  criterion: Method B of the opening comment (Methods, Behavioral Data Analysis, paragraph 2, and
    choicecorr_permutation.m), over the payoffs (5, 20), (9, 15) and (6, 14) together. Reproduced
    when r is within tolerance and the one-tailed permutation P is below 0.05. Partially reproduced
    when r is negative with P below 0.05 but outside the tolerance.
  data: with_inputs
- id: fig1c-disadv-no-warmth
  statement: In disadvantageous inequity trials the choice of the unequal allocation is not
    correlated with the recipient's warmth (r = -0.11, P = 0.307).
  source: Figure 1C, right; Results, Context-Dependent Effects of Others' Traits on Social Decisions,
    paragraph 1
  quote: Their choices about disadvantageous inequity were not correlated with warmth ( r = −0.11; P =
    0.307)
  statistics:
  - test: permutation test of Pearson's r, 9,999 iterations
    statistic: r = -0.11
    p: 0.307
    n: 20 recipients, choices of 32 participants
  criterion: A claim of absence, judged on the paper's test, method B of the opening comment, over the
    three disadvantageous payoffs together. Reproduced when the one-tailed permutation P (tail of
    negative correlations) is 0.05 or more, not reproduced when it is below. The r is given
    either way, beside the reported -0.11.
  data: with_inputs
- id: fig1c-disadv-competence-stronger
  statement: In disadvantageous inequity trials the effect of competence on choices is stronger than
    that of warmth (P = 0.049).
  source: Results, Context-Dependent Effects of Others' Traits on Social Decisions, paragraph 1
  quote: and the effect of competence was stronger than that of warmth ( P = 0.049)
  statistics:
  - test: permutation test of the difference between the two correlations, 9,999 iterations
    p: 0.049
    n: 20 recipients, choices of 32 participants
  criterion: Method B of the opening comment. The difference r(warmth) minus r(competence) over the
    three disadvantageous payoffs together is compared with the same difference under 9,999
    permutations of the recipients (Methods, Behavioral Data Analysis, paragraph 2, and code).
    Reproduced when the difference is positive and its one-tailed P (share of permuted
    differences at or above it, as the code counts) is below 0.05. The reported P is so close to
    0.05 that the random permutations alone can move it across; the P is therefore also given for
    several seeds, and the spread is stated.
  data: with_inputs
- id: figs2a-adv-warmth-by-payoff
  statement: The negative correlation between warmth and the choice of the unequal allocation holds
    for each of the three advantageous payoffs taken separately.
  source: SI Appendix, Figure S2a, left, and its legend
  quote: >-
    participants were less likely to choose the unequal allocation as the recipient's warmth was
    higher (left, 15-9: Pearson's r = −.68, permutation p = .001, 20-5: r = −.47, p = .021, 14-6: r =
    −.60, p = .004)
  statistics:
  - about: payoff 15-9
    test: permutation test of Pearson's r
    statistic: r = -.68
    p: 0.001
    n: 20 recipients
  - about: payoff 20-5
    test: permutation test of Pearson's r
    statistic: r = -.47
    p: 0.021
    n: 20 recipients
  - about: payoff 14-6
    test: permutation test of Pearson's r
    statistic: r = -.60
    p: 0.004
    n: 20 recipients
  expected:
  - quantity: Pearson's r, unequal choice frequency against warmth, payoff 15-9
    value: -0.68
    tolerance: 0.068
  - quantity: Pearson's r, unequal choice frequency against warmth, payoff 20-5
    value: -0.47
    tolerance: 0.047
  - quantity: Pearson's r, unequal choice frequency against warmth, payoff 14-6
    value: -0.60
    tolerance: 0.06
  criterion: Method B of the opening comment, applied to each payoff alone (Methods, Behavioral
    Data Analysis, paragraph 2; Figure S2 legend). Reproduced when all three r are within
    tolerance and each one-tailed P is below 0.05. Partially reproduced when all three are
    negative and at least two have P below 0.05. The values printed for 14-6 are those printed for the
    three payoffs together, so a mismatch for 14-6 alone is to be reported as such.
  data: with_inputs
- id: figs2a-adv-no-competence-by-payoff
  statement: Competence is not correlated with the choice of the unequal allocation for any of the
    three advantageous payoffs taken separately.
  source: SI Appendix, Figure S2a, right, and its legend
  quote: >-
    irrespective of the recipient’s competence (right, 15-9: r = −.12, p = .285, 20-5: r = −.06, p =
    .386, 14-6: r = −.09, p = .331)
  statistics:
  - about: payoff 15-9
    test: permutation test of Pearson's r
    statistic: r = -.12
    p: 0.285
    n: 20 recipients
  - about: payoff 20-5
    test: permutation test of Pearson's r
    statistic: r = -.06
    p: 0.386
    n: 20 recipients
  - about: payoff 14-6
    test: permutation test of Pearson's r
    statistic: r = -.09
    p: 0.331
    n: 20 recipients
  criterion: A claim of absence, judged on the paper's test, method B of the opening comment, for each
    payoff alone. Reproduced when the one-tailed P (tail of negative correlations) is 0.05 or more
    for all three payoffs, not reproduced when it is below 0.05 for any. The r values are given
    either way, beside the reported -.12, -.06 and -.09.
  data: with_inputs
- id: figs2a-adv-warmth-stronger-by-payoff
  statement: The effect of warmth is stronger than that of competence for each of the three
    advantageous payoffs taken separately.
  source: SI Appendix, legend of Figure S2a
  quote: >-
    and the effect of warmth was stronger than competence (15-9: p = .001, 20-5: p = .017, 14-6: p = .004)
  statistics:
  - about: payoff 15-9
    test: permutation test of the difference between the two correlations
    p: 0.001
    n: 20 recipients
  - about: payoff 20-5
    test: permutation test of the difference between the two correlations
    p: 0.017
    n: 20 recipients
  - about: payoff 14-6
    test: permutation test of the difference between the two correlations
    p: 0.004
    n: 20 recipients
  criterion: As fig1c-adv-warmth-stronger, for each payoff alone. Reproduced when the difference
    r(warmth) minus r(competence) is negative with one-tailed P below 0.05 for all three
    payoffs; partially reproduced when that holds for two.
  data: with_inputs
- id: figs2b-disadv-competence-by-payoff
  statement: The negative correlation between competence and the choice of the unequal allocation is
    significant for the disadvantageous payoffs 6-14 and 5-20 and not for 9-15.
  source: SI Appendix, Figure S2b, right, and its legend
  quote: >-
    Consistent patterns were observed across these payoff conditions, except that the competence effect
    did not reach statistical significance in 9-15; participants were less likely to choose the
    unequal allocation as the recipient's competence was higher (right, 9-15: r = −.28, p = .125,
    6-14: r = −.44, p = .036, 5-20: r = −.52, p = .018)
  statistics:
  - about: payoff 9-15
    test: permutation test of Pearson's r
    statistic: r = -.28
    p: 0.125
    n: 20 recipients
  - about: payoff 6-14
    test: permutation test of Pearson's r
    statistic: r = -.44
    p: 0.036
    n: 20 recipients
  - about: payoff 5-20
    test: permutation test of Pearson's r
    statistic: r = -.52
    p: 0.018
    n: 20 recipients
  expected:
  - quantity: Pearson's r, unequal choice frequency against competence, payoff 9-15
    value: -0.28
    tolerance: 0.028
  - quantity: Pearson's r, unequal choice frequency against competence, payoff 6-14
    value: -0.44
    tolerance: 0.044
  - quantity: Pearson's r, unequal choice frequency against competence, payoff 5-20
    value: -0.52
    tolerance: 0.052
  criterion: Method B of the opening comment, applied to each payoff alone (Methods, Behavioral
    Data Analysis, paragraph 2; Figure S2 legend). Reproduced when all three r are within
    tolerance, the one-tailed P is below 0.05 for 6-14 and 5-20, and it is 0.05 or more for 9-15.
    Partially reproduced when all three r are negative and P is below 0.05 for 6-14 and 5-20, but
    the other conditions are not all met.
  data: with_inputs
- id: figs2b-disadv-no-warmth-by-payoff
  statement: Warmth is not correlated with the choice of the unequal allocation for any of the three
    disadvantageous payoffs taken separately.
  source: SI Appendix, Figure S2b, left, and its legend
  quote: >-
    irrespective of the recipient’s warmth (left, 9-15: r = −.04, p = .417, 6-14: r = −.12, p = .287,
    5-20: r = −.14, p = .265)
  statistics:
  - about: payoff 9-15
    test: permutation test of Pearson's r
    statistic: r = -.04
    p: 0.417
    n: 20 recipients
  - about: payoff 6-14
    test: permutation test of Pearson's r
    statistic: r = -.12
    p: 0.287
    n: 20 recipients
  - about: payoff 5-20
    test: permutation test of Pearson's r
    statistic: r = -.14
    p: 0.265
    n: 20 recipients
  criterion: A claim of absence, judged on the paper's test, method B of the opening comment, for each
    payoff alone. Reproduced when the one-tailed P (tail of negative correlations) is 0.05 or more
    for all three payoffs, not reproduced when it is below 0.05 for any. The r values are given
    either way, beside the reported -.04, -.12 and -.14.
  data: with_inputs
- id: figs2b-disadv-competence-stronger-by-payoff
  statement: The effect of competence is stronger than that of warmth for the three disadvantageous
    payoffs taken separately, as the legend words it, though its P values are below 0.05 only for
    5-20.
  source: SI Appendix, legend of Figure S2b
  quote: >-
    and the effect of competence was stronger than warmth (9-15: p = .120, 6-14: p = .054, 5-20: p = .024)
  statistics:
  - about: payoff 9-15
    test: permutation test of the difference between the two correlations
    p: 0.12
    n: 20 recipients
  - about: payoff 6-14
    test: permutation test of the difference between the two correlations
    p: 0.054
    n: 20 recipients
  - about: payoff 5-20
    test: permutation test of the difference between the two correlations
    p: 0.024
    n: 20 recipients
  criterion: As fig1c-disadv-competence-stronger, for each payoff alone. The legend's words and its P
    values do not agree at the 0.05 level, so the claim is held to what the values support.
    Reproduced when r(competence) is more negative than r(warmth) for all three payoffs and the
    one-tailed P of the difference is below 0.05 for 5-20. Partially reproduced when only one of
    these two conditions holds. All three P values are given beside the reported ones.
  data: with_inputs
- id: figs2c-equity-warmth-competence
  statement: In trials with two equal allocations participants choose the one with the higher payoff more
    often the warmer (r = .57, p = .009) and the more competent (r = .51, p = .022) the recipient.
  source: SI Appendix, Figure S2c and its legend
  quote: participants chose the option with higher payoffs more often when the recipient's warmth was
    higher (r = .57, p = .009), and also when their competence was higher (r = .51, p = .022)
  statistics:
  - about: warmth
    test: permutation test of Pearson's r
    statistic: r = .57
    p: 0.009
    n: 20 recipients
  - about: competence
    test: permutation test of Pearson's r
    statistic: r = .51
    p: 0.022
    n: 20 recipients
  expected:
  - quantity: Pearson's r, larger payoff choice frequency against warmth, equal allocation trials
    value: 0.57
    tolerance: 0.057
  - quantity: Pearson's r, larger payoff choice frequency against competence, equal allocation trials
    value: 0.51
    tolerance: 0.051
  criterion: Method B of the opening comment, with the frequency of choosing the larger payoff
    ($10/$10 over $5/$5, and $15/$15 over $10/$10), over both payoffs together (Figure S2c legend).
    The code stops at the frequency of choosing the option that is not $10/$10 for these trials and
    does not test it, so the legend's measure is followed. The tail is not stated; the readings are
    (a) one-tailed toward a positive correlation, as the code counts (permuted r at or above the
    observed), and (b) two-tailed. Reproduced when both r are within tolerance and both P are
    below 0.05. Partially reproduced when both r are positive with P below 0.05 but one or both are
    outside the tolerance, or when only one of the two correlations meets both conditions.
  data: with_inputs
- id: figs2c-equity-no-difference
  statement: In trials with two equal allocations the effects of warmth and competence do not differ
    significantly (p = .362).
  source: SI Appendix, legend of Figure S2c
  quote: The effects of warmth and competence did not differ significantly (p = .362).
  statistics:
  - test: permutation test of the difference between the two correlations
    p: 0.362
    n: 20 recipients
  criterion: A claim of absence, judged on the paper's permutation test of r(warmth) minus r(competence)
    (method B of the opening comment), with the measure of figs2c-equity-warmth-competence.
    Reproduced when P is 0.05 or more, with P the share of permuted differences at or above the
    observed one, as the code counts; not reproduced when it is below. The two-tailed P is shown as
    a variant, and the difference is given either way (reported r values .57 and .51).
  data: with_inputs
- id: figs2d-equity-by-payoff
  statement: The larger payoff is chosen more often with higher warmth and with higher competence in
    each of the two kinds of equal allocation trial, $5/$5 and $15/$15.
  source: SI Appendix, Figure S2d and its legend
  quote: >-
    Consistent behavioral patterns were observed across both payoff conditions in the equity trials; the
    larger payoff frequency increased with warmth (right, 5-5: r = .63, p = .006, 15-15: r = .49, p =
    .022) and competence (left, 5-5: r = .52, p = .020, 15-15: r = .46, p = .033)
  statistics:
  - about: warmth, payoff 5-5
    test: permutation test of Pearson's r
    statistic: r = .63
    p: 0.006
    n: 20 recipients
  - about: warmth, payoff 15-15
    test: permutation test of Pearson's r
    statistic: r = .49
    p: 0.022
    n: 20 recipients
  - about: competence, payoff 5-5
    test: permutation test of Pearson's r
    statistic: r = .52
    p: 0.02
    n: 20 recipients
  - about: competence, payoff 15-15
    test: permutation test of Pearson's r
    statistic: r = .46
    p: 0.033
    n: 20 recipients
  expected:
  - quantity: Pearson's r, larger payoff choice frequency against warmth, payoff 5-5
    value: 0.63
    tolerance: 0.063
  - quantity: Pearson's r, larger payoff choice frequency against warmth, payoff 15-15
    value: 0.49
    tolerance: 0.049
  - quantity: Pearson's r, larger payoff choice frequency against competence, payoff 5-5
    value: 0.52
    tolerance: 0.052
  - quantity: Pearson's r, larger payoff choice frequency against competence, payoff 15-15
    value: 0.46
    tolerance: 0.046
  criterion: As figs2c-equity-warmth-competence, for each payoff alone, with the same two readings of
    the tail. Reproduced when all four r are within tolerance and have P below 0.05. Partially
    reproduced when all four are positive and at least two have P below 0.05.
  data: with_inputs
- id: figs2d-equity-no-difference-by-payoff
  statement: The effects of warmth and competence on choosing the larger payoff are comparable in each
    of the two kinds of equal allocation trial.
  source: SI Appendix, legend of Figure S2d
  quote: >-
    and their effects were comparable (5-5: p = .287, 15-15: p = .440)
  statistics:
  - about: payoff 5-5
    test: permutation test of the difference between the two correlations
    p: 0.287
    n: 20 recipients
  - about: payoff 15-15
    test: permutation test of the difference between the two correlations
    p: 0.44
    n: 20 recipients
  criterion: A claim of absence, judged as figs2c-equity-no-difference for each payoff alone.
    Reproduced when P is 0.05 or more for both payoffs, not reproduced when it is below 0.05 for
    either. The differences are given either way.
  data: with_inputs
- id: fig2b-ofc-trait
  statement: The dissimilarity of response patterns to the recipients in the left lateral orbitofrontal
    cortex (OFC) follows their dissimilarity in warmth and competence, in a whole-brain searchlight
    analysis.
  source: Figure 2B; Results, Neural Representations of Others' Traits, paragraph 2; SI Appendix, Table S1
  quote: Our RSA revealed that recipients’ warmth and competence are represented in the left lateral
    OFC, which has long been associated with inference-based decision-making (whole-brain family-wise
    error [FWE]–corrected threshold-free cluster enhancement [TFCE] P < 0.05)
  statistics:
  - test: permutation test (FSL randomise, 4,999 iterations), threshold-free cluster enhancement
    p: 0.05
    p_relation: "<"
    corrected: whole-brain family-wise error
    n: 32 participants
  criterion: |
    Method R, from Methods, "MRI data analysis: trait perception", paragraphs 2 to 5.
    Trait RDM. Each rating is z-scored over the 20 recipients, and the RDM is the Euclidean distance
    between each of the 190 pairs in the plane of warmth and competence.
    GLM (SPM12). Motion correction only, native space, each run. One boxcar regressor per recipient,
    from the onset of the recipient to the onset of the payoffs; button presses; both convolved
    with the canonical response and its temporal derivative; six motion regressors; 128 s
    high-pass filter; AR(1).
    Neural RDM. At every gray-matter voxel, the Mahalanobis distance cross-validated over the two
    runs, from the recipients' coefficients in the gray-matter voxels within 10 mm, whitened with
    the shrunk covariance of the GLM residuals.
    Map. Spearman correlation of trait and neural RDMs with the character-count RDM partialled out,
    Fisher-transformed, normalised to MNI through the T1 image, smoothed at 8 mm FWHM.
    Group. FSL randomise on the 32 maps, TFCE, 4,999 iterations. With one map per participant this
    is the one-sample test by sign flipping. The direction tested is a positive correlation
    (all T in Table S1 are positive).
    Outcome. Reproduced when voxels with whole-brain FWE-corrected P below 0.05 are found in the left
    lateral OFC, not reproduced when none is. How near to the printed peak (-26, 24, -22) a cluster
    must lie is not in the paper, as it names no atlas. The readings are (a) the printed peak lies
    in a significant cluster and (b) a significant voxel lies within 10 mm of it, the searchlight's
    radius. The smallest corrected P within 10 mm of the peak is given either way.
    Open details that could change the outcome, with the readings the text allows. The first of each
    is the main reading, and the others are run one at a time from it.
    (1) Character count, either the whole line shown ("Occupation: Nurse"), as the Methods speak of
    the recipient presentation on the screen, or the group's name alone. Its RDM is taken as
    the absolute difference in count, the one-dimensional form of the paper's Euclidean distance.
    (2) Residual covariance, either pooled over the two runs or from the training run alone. The
    shrinkage follows reference 94, whose title the supplied text lacks; the target and the
    shrinkage weight are open.
    (3) Gray matter and the group mask, whose definitions are not given. Either voxels where gray
    matter is the most probable tissue in the SPM12 segmentation of the T1 image, or gray-matter
    probability above a fixed threshold, to be stated; the group mask is either the voxels
    covered in all participants or a template's gray matter.
    (4) Coefficients, either the canonical regressor's alone or with the temporal derivative's.
    Standard choices that are not in the paper, to be stated as such, are randomise's default TFCE
    settings, no variance smoothing, and 2 mm voxels after normalisation (the SPM12 default; the
    even coordinates of Table S1 fit it).
  data: with_inputs
- id: fig2b-mentalizing-trait
  statement: Recipients' traits are also represented in two regions associated with mentalizing, the
    right temporoparietal junction (TPJ) and the left superior temporal sulcus (STS).
  source: Figure 2B; Results, Neural Representations of Others' Traits, paragraph 2; SI Appendix, Table S1
  quote: In addition to the OFC, traits are also represented in several other regions, including those
    associated with mentalizing, such as the right TPJ, left STS
  statistics:
  - test: permutation test (FSL randomise, 4,999 iterations), threshold-free cluster enhancement
    p: 0.05
    p_relation: "<"
    corrected: whole-brain family-wise error
    n: 32 participants
  criterion: Method R and its readings, as in fig2b-ofc-trait, with the printed peaks of Table S1
    for the right TPJ (56, -56, 18) and the left STS (-56, -14, -14). Reproduced when both regions
    have voxels with whole-brain FWE-corrected P below 0.05, found as fig2b-ofc-trait says;
    partially reproduced when one has; not reproduced when neither has.
  data: with_inputs
- id: fig2b-frontal-trait
  statement: Recipients' traits are also represented in the left inferior frontal gyrus (IFG), the left
    superior frontal gyrus (SFG) and the right premotor cortex (PMC).
  source: Results, Neural Representations of Others' Traits, paragraph 2; Figure 2B (IFG and SFG); SI
    Appendix, Table S1
  quote: traits are also represented in several other regions ... left inferior frontal gyrus, left superior
    frontal gyrus, and right premotor cortex
  statistics:
  - test: permutation test (FSL randomise, 4,999 iterations), threshold-free cluster enhancement
    p: 0.05
    p_relation: "<"
    corrected: whole-brain family-wise error
    n: 32 participants
  criterion: Method R and its readings, as in fig2b-ofc-trait, with the printed peaks of Table S1
    for the left IFG (-48, 30, 12), left SFG (-24, 54, 26) and right PMC (42, 6, 36). Reproduced
    when all three regions have voxels with whole-brain FWE-corrected P below 0.05, found as
    fig2b-ofc-trait says; partially reproduced when one or two have; not reproduced when none has.
  data: with_inputs
- id: tables1-peaks
  statement: The six trait regions range from 518 voxels (right TPJ) to 36 voxels (right PMC), with peak T
    values from 4.25 to 4.71.
  source: SI Appendix, Table S1
  inferred: Numbers from Table S1 (region, voxels, T and peak coordinates); no sentence of the paper
    states them.
  expected:
  - quantity: peak T, right TPJ
    value: 4.71
    tolerance: 0.47
  - quantity: peak T, left IFG
    value: 4.30
    tolerance: 0.43
  - quantity: peak T, left OFC
    value: 4.64
    tolerance: 0.46
  - quantity: peak T, left SFG
    value: 4.25
    tolerance: 0.43
  - quantity: peak T, left STS
    value: 4.52
    tolerance: 0.45
  - quantity: peak T, right PMC
    value: 4.47
    tolerance: 0.45
  - quantity: cluster size, right TPJ
    value: 518
    tolerance: 51.8
    unit: voxels
  - quantity: cluster size, left IFG
    value: 371
    tolerance: 37.1
    unit: voxels
  - quantity: cluster size, left OFC
    value: 143
    tolerance: 14.3
    unit: voxels
  - quantity: cluster size, left SFG
    value: 110
    tolerance: 11
    unit: voxels
  - quantity: cluster size, left STS
    value: 48
    tolerance: 4.8
    unit: voxels
  - quantity: cluster size, right PMC
    value: 36
    tolerance: 3.6
    unit: voxels
  criterion: Method R and its readings, as in fig2b-ofc-trait. T is the one-sample T of the 32
    participants' maps, and size the number of connected voxels with whole-brain FWE-corrected P below
    0.05. The voxel size of the normalised maps is not given; 2 mm is assumed, as in method R. The
    table does not say whether T is the largest in the cluster or the T at the TFCE maximum, and
    both readings are shown. Each cluster is matched to the printed peak as in fig2b-ofc-trait.
    Reproduced when all twelve values are within tolerance; partially reproduced when all six
    clusters are found and at least four of the six T values are within tolerance; not reproduced
    otherwise.
  data: with_inputs
  depends_on:
  - fig2b-ofc-trait
  - fig2b-mentalizing-trait
  - fig2b-frontal-trait
- id: disc-no-mpfc-trait
  statement: No trait representation is observed in the medial prefrontal cortex at the whole-brain
    threshold.
  source: Discussion, paragraph 7 (beginning "Future research could also elucidate")
  quote: trait representation was not observed in the medial prefrontal cortex in this study, at least at
    a standard statistical threshold for whole-brain analysis
  criterion: A claim of absence, judged on the paper's test, method R as in fig2b-ofc-trait in its main
    reading. Reproduced when no voxel of the medial prefrontal cortex has whole-brain FWE-corrected P below
    0.05, not reproduced when any has. The paper does not bound the region. The readings are (a) the
    frontal medial cortex and (b) that with the paracingulate gyrus, both as labelled by the
    Harvard-Oxford atlas, which comes with the FSL software the paper uses; the paper names no atlas,
    so the use of this one is an assumption. The smallest corrected P and the largest T in the region are
    given either way.
  data: with_inputs
- id: disc-no-hippocampus-trait
  statement: No evidence of trait representations is found in the hippocampus.
  source: Discussion, paragraph 6 (beginning "Our findings raise a number of exciting questions")
  quote: we did not find evidence of trait representations in the hippocampus
  criterion: A claim of absence, judged on the paper's test, method R as in fig2b-ofc-trait in its main
    reading. The paper reports no test of the hippocampus of its own, so the whole-brain test is the
    one it rests on. Reproduced when no voxel of the left or right hippocampus has whole-brain
    FWE-corrected P below 0.05, not reproduced when any has. The paper does not bound the region; the
    Harvard-Oxford subcortical label, which comes with FSL, is used as an assumption. The smallest
    corrected P and the largest T in the region are given either way.
  data: with_inputs
- id: fig3b-ofc-predicts-choice
  statement: The dissimilarity of response patterns in the left lateral OFC is correlated with the
    dissimilarity of each participant's own choices toward the recipients, beyond what randomly
    paired participants give (P = 0.011, corrected across regions).
  source: Figure 3B; Results, Linking Neural Trait Representations to Choice Behavior, paragraph 2
  quote: This analysis revealed that only responses in the lateral OFC predicted individual allocation
    choices above what would be expected by chance (for FWE-corrected across the regions of interest
    [ROIs], P = 0.011
  statistics:
  - test: permutation test pairing choice and neural RDMs of different participants, 4,999 iterations
    p: 0.011
    corrected: family-wise error across the six regions, by the largest mean correlation in each
      iteration
    n: 32 participants
  criterion: |
    Method C, from Methods, "MRI data analysis: correlation with individual choices", paragraphs 2 to 4.
    Choice RDM. For each participant, the Euclidean distance between recipients in the plane of the
    frequency of choosing the unequal allocation in the three advantageous trials and in the three
    disadvantageous trials.
    Regions. The six clusters of the first RSA (whole-brain FWE-corrected TFCE P below 0.05), as
    binary masks in MNI space brought to each participant's native space with SPM12.
    Measure. The z-transformed Spearman correlation of the choice RDM with the neural RDM of method R
    (fig2b-ofc-trait) at each voxel, averaged over the voxels of the native mask, then over
    participants.
    Test. 4,999 iterations that pair each choice RDM with the neural RDMs of a different participant.
    The null distribution is the largest of the six regions' means in each iteration, so the test
    is one-tailed toward positive correlations. P = (count + 1) / (iterations + 1), as in the
    paper's behavioural code; the Methods do not give the formula.
    Outcome. Reproduced when the corrected P for the OFC is below 0.05. The mean correlation is
    given; the paper prints it only in the figure.
    Open details that could change the outcome, with the readings the text allows. The first of each
    is the main reading, and the others are run one at a time from it.
    (1) Character count, either not partialled out, as the Methods mention it only for the trait
    analysis, or partialled out as there.
    (2) Random pairing, either no participant paired with their own data ("from different
    participants") or any permutation of the participants.
    (3) Trials without a response, left out of the participant's frequency, as the code does for
    the group, or counted as not choosing the unequal allocation. The Methods say that the
    frequency is 0, 1/3, 2/3 or 1, which assumes three responses.
    (4) A participant whose choices are the same for all recipients has no defined correlation; the
    paper does not say whether there was one. Either left out or given a correlation of zero.
    (5) Masks, the clusters found here or, when a cluster is not found here, none. The paper defines
    its masks only from its own map, which it does not deposit in the code folder. Without an OFC
    cluster the test cannot be run as the paper has it, and a region drawn around the printed
    peak is a variant only.
  data: with_inputs
  depends_on:
  - fig2b-ofc-trait
  - fig2b-mentalizing-trait
  - fig2b-frontal-trait
- id: fig3b-other-regions-no-choice
  statement: In none of the other five trait regions (right TPJ, left STS, left IFG, left SFG, right PMC)
    is the neural RDM significantly related to the individual choices (P > 0.50).
  source: Figure 3B; Results, Linking Neural Trait Representations to Choice Behavior, paragraph 2
  quote: No other region exhibited a significant relationship with choices ( P > 0.50)
  statistics:
  - test: permutation test pairing choice and neural RDMs of different participants, 4,999 iterations
    p: 0.5
    p_relation: ">"
    corrected: family-wise error across the six regions, by the largest mean correlation in each
      iteration
    n: 32 participants
  criterion: A claim of absence, judged on the paper's test, method C as in fig3b-ofc-predicts-choice in
    its main reading, with the same null distribution of the largest mean over the regions.
    Reproduced when the corrected P is 0.05 or more in all five regions, not reproduced when it is
    below 0.05 in any. Each region's mean correlation and corrected P are given either way, and
    whether each P is above 0.50 as reported. A region without a cluster here cannot be tested and is
    named.
  data: with_inputs
  depends_on:
  - fig2b-ofc-trait
  - fig2b-mentalizing-trait
  - fig2b-frontal-trait
E
python tools/claims_check.py claims/kobayashi-2022.yaml paper/10.1073-pnas.2116944119.txt $TMPDIR/supp.txt
grep -nE "—|[Rr]ather" claims/kobayashi-2022.yaml; awk 'length>112' claims/kobayashi-2022.yaml
python -c "
import yaml;d=yaml.safe_load(open('claims/kobayashi-2022.yaml'))['claims']
print(len(d),*[sum(k in c for c in d) for k in('quote','statistics','criterion','expected')])"; git status --short claims
grep -n "^Future research\|^Our findings raise\|^Adaptive social\|^More broadly" paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/kobayashi-2022.yaml` with 25 claims. The checker finds all quotes and statistical values and reports 0 problems. Nothing was committed.

**Text read**
- **Paper:** version of record from PubMed Central (PMC9295729), with Methods, and the SI Appendix (Figures S1 and S2, Table S1). The supplement came only as a PDF, so I extracted its text to a temporary file for the checker. To re-check the SI quotes, that text has to be extracted again.
- **Code:** the OSF project's code folder holds one script, `choicecorr_permutation.m`, which makes Figure 1C. There is no code for the fMRI analyses. I did not open the OSF data folder or the dataset.

**Counts**

| | Claims |
|---|---|
| Total | 25 |
| With a quote | 24 (Table S1's numbers are `inferred`) |
| With statistics | 21 |
| With a criterion | 25 |
| With expected values | 8 |

All 25 are `with_inputs`, because every analysis uses warmth and competence ratings from an earlier online sample.

**Details left open, with the readings named**
- **Rating consistency (S1):** raw averages, or ratings z-scored within each participant.
- **Permutation tail:** the Methods do not state it. The printed P values are one-tailed, but the code as posted counts the opposite tail for negative correlations. The criteria follow the printed values. For the equal-allocation trials, one-tailed and two-tailed are both named.
- **Trait searchlight:**
  - character count of the whole line or the group name
  - residual covariance from both runs or the training run
  - gray-matter and group masks
  - whether the temporal derivative's coefficients are used
  - how near a cluster must lie to the printed peak (contains it, or within 10 mm)
  - the shrinkage target and weight, which are open with no readings named
- **Table S1:** whether T is the cluster's largest or the value at the TFCE maximum; 2 mm voxels are assumed.
- **Absence in medial prefrontal cortex and hippocampus:** the paper gives no region bounds. Harvard-Oxford labels are an assumption, with two readings for the prefrontal region.
- **Neural and choice correlation (Figure 3B):**
  - character count partialled out or not
  - whether a participant can be paired with their own data
  - missed trials
  - participants with constant choices
  - what to do if no OFC cluster is found

**Missing from the supplied material**
- The reference list, so the distance formula (ref. 42) and shrinkage method (ref. 94) could not be identified.
- The ratings file `wc.txt`, which is not in the code folder.
- The main figures as images, so the mean correlations in Figure 3B are not recorded.
- Any statement of which archive holds the choice data.

**Inconsistencies in the paper, noted in the file**
- The equal option is on the left in the Methods, but the code reads the alternative from the left-hand columns.
- The S2a legend gives one payoff as $20-$6, where the Methods and code have $20, $5.
- The values printed for the 14-6 payoff are identical to those for all advantageous trials together.
- The S2b legend says the competence effect was stronger than warmth for all three payoffs, but P is below 0.05 only for 5-20.

## End of run

17 turns, 4 minutes, $1.34 at API prices, result: success.
