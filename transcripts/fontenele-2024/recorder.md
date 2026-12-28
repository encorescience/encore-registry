# fontenele-2024 · recorder · run 51939948560

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5; for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "== $f"; cat $f; done; head -5 docs/pilot-notes/knierim-2000-02.md | cut -c1-300; ls -la transcripts/fontenele-2024 summaries | head -60; python tools/readme_row.py fontenele-2024; grep -n -B5 -A25 25451788 targets/dandisets.json
```

**Agent calls Bash**

```bash
cat claims/fontenele-2024.yaml; wc attempts/fontenele-2024-01.yaml transcripts/fontenele-2024/*-report.md
```

```
<persisted-output>
Output too large (40.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/313a6d92-43ee-4c07-8703-7756705ab3fd/tool-results/b05xwwwt4.txt

Preview (first 2KB):
docs/pilot-notes/adams-2017-01.md
docs/pilot-notes/aimon-2019-01.md
docs/pilot-notes/alasfour-2024-01.md
docs/pilot-notes/allen-2026-01.md
docs/pilot-notes/alonso-2020-01.md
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
[... 17 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/fontenele-2024-01.yaml"
}
```

```
<persisted-output>
Output too large (59.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/313a6d92-43ee-4c07-8703-7756705ab3fd/tool-results/bawbhdga2.txt

Preview (first 2KB):
# Claims for Fontenele, Sooter, Norman, Gautam & Shew (2024), Science Advances, eadj9303, on
# Figshare 25451788.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
# protocol as stated in docs/protocol.md.
#
# Text read. paper/10.1126-sciadv.adj9303.txt, the version of record from PubMed Central
# (PMC11051676), with main text, legends and Materials and Methods. That file names the supplement
# but does not hold it. The supplement (sciadv.adj9303_sm.pdf, 22 pages, md5
# a9918d40131da1dea2396a4248d808bb, Supplementary Text, Figs. S1 to S7, Table S1) and Figures 1 to 4
# were fetched in this run from the PubMed Central open access bucket
# (https://pmc-oa-opendata.s3.amazonaws.com/PMC11051676.1/) and read. They are not under paper/, so
# every quote below is from the main text, and what comes only from the supplement is marked so.
#
# Code. The paper links two deposits. (1) Figshare 24530434 version 1, one file, mhpSim.m (md5
# d06a51eb06b7ef7c26e953974cac5d10), read. It simulates the Hawkes process and returns spike times
# and unit numbers; it holds no avalanche analysis. Its local-connectivity option calls getLocCon,
[... 12 more lines not kept]
```

```
1	schema_version: 3
2	id: fontenele-2024-01
3	datasets:
4	- archive: figshare
5	  id: '25451788'
6	  version: '1'
7	  doi: 10.6084/m9.figshare.25451788.v1
8	  relation: primary
9	paper: doi:10.1126/sciadv.adj9303
10	date: '2026-12-26'
11	entry: fontenele-2024
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 1646 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "transcripts/fontenele-2024/author-report.md"
}
```

```
1	The attempt at reproducing Fontenele et al. 2024 (`fontenele-2024-01`) is finished and handed over for verification. Of 44 claims, 31 were reproduced, 4 partially reproduced, 8 not reproduced and 1 blocked. I have not verified it, and nothing is committed.
2	
3	Two things weigh on these results:
4	- **Missing recordings:** Figshare holds only 11 of the paper's 19 recordings.
5	- **An assumed fit rule:** 30 outcomes rest on an assumption, in most cases the allowed range of power-law exponents, which the paper does not state.
6	
7	## 1. Outcomes
8	
9	"A" means the outcome rests on an assumption. "S" means the five random seeds do not all agree.
10	
11	| Claim | Outcome | Main numbers |
12	|---|---|---|
13	| recordings-and-units | not reproduced | 11 recordings (paper: 19), at most 189 units (247), mean 113.7 (148) |
14	| mean-firing-rate | not reproduced | 1.79 Hz (about 3) |
15	| fig1c-pcs-for-95-percent | not reproduced | 51.0% (45 ± 4.5) |
16	| fig1ef-power-law-avalanches | reproduced | both ranges at least 1.5 decades in 10 of 11 |
17	| fig1g-crackling-noise | not reproduced, A | exponents off by 17% and 16%, cut-off 15% |
18	| fig1ei-five-pcs-keep-criticality | reproduced, A | 6 of 11, the smallest majority |
19	| fig1ef-rest-not-power-law | not reproduced, A | 4 of 11 |
20	| fig1j-first-pcs-carry-power-law | reproduced, A | kept 11 of 11, removed 10 of 11 |
[... 81 more lines not kept]
```

**Agent calls Bash**

```bash
f=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/313a6d92-43ee-4c07-8703-7756705ab3fd/tool-results/b05xwwwt4.txt; head -c 21000 $f
```

```
docs/pilot-notes/adams-2017-01.md
docs/pilot-notes/aimon-2019-01.md
docs/pilot-notes/alasfour-2024-01.md
docs/pilot-notes/allen-2026-01.md
docs/pilot-notes/alonso-2020-01.md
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
[... 274 more lines not kept]
```

**Agent calls Bash**

```bash
f=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/313a6d92-43ee-4c07-8703-7756705ab3fd/tool-results/b05xwwwt4.txt; tail -c +21000 $f | head -c 21000
```

```
on a large grid;
`measured` is to hold the first reading the criterion lists, but the criteria
name grids, and the main reading's values were recorded; adding a link claim
means editing the claims file, and its criterion was written after the
matrices were surveyed; the clock check does not say whether to drop a session
whose clock cannot be established, and sub-04 ses-3 was kept; it is silent on
caching derived features during development; it gives no guidance on the size
of the reading grid; and the harness string was given as "Claude Code" where
the example record uses "Claude Code (GitHub Actions)".
== docs/pilot-notes/allen-2026-01.md
# allen-2026, Allen et al. 2026

Fifteen claims reproduced on the dataset, one partially, one not reproduced
and four blocked, all four for missing data; the ten transcriptomic claims,
whose reads and assembly are in NCBI SRA and TSA (`data: elsewhere`), are
counted apart, with seven reproduced, two partially and one not reproduced.
One outcome, `fig4a-pca`, rests on an assumption. The first verification round
agreed with 28 of the 31 outcomes and gave `fig2g-attack-willingness` as
reproduced where the record had not reproduced, and
`sfig3-prey-velocity-unchanged` and `rnaseq-assembly` as partially reproduced
[... 267 more lines not kept]
```

**Agent calls Bash**

```bash
ls transcripts/fontenele-2024; head -c 24000 claims/fontenele-2024.yaml
```

```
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
# Claims for Fontenele, Sooter, Norman, Gautam & Shew (2024), Science Advances, eadj9303, on
# Figshare 25451788.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
# protocol as stated in docs/protocol.md.
#
# Text read. paper/10.1126-sciadv.adj9303.txt, the version of record from PubMed Central
[... 335 more lines not kept]
```

**Agent calls Bash**

```bash
for f in transcripts/fontenele-2024/*-report.md; do case $f in *author-report.md) ;; *) echo "=== $f"; cat $f;; esac; done | head -c 28000; grep -n -A25 'fontenele' targets/dandisets.json; ls summaries | head; for f in $(ls summaries/*.md | head -3); do echo "== $f"; cat $f; done
```

```
=== transcripts/fontenele-2024/author-revise-1-report.md
The round-1 revision of `fontenele-2024-01` is finished. The full entry was re-run cleanly (both notebooks pass, about 5 minutes each) and its checks show 0 errors. The record now has 29 claims reproduced, 8 partially reproduced, 7 not reproduced and none blocked. The verifier disagreed on six outcomes: I changed four and kept two.

## Outcomes changed, all to partially reproduced
- **`fig1g-crackling-noise`** (was not reproduced): the likelihoods the claims file allows give different answers, and the paper supports neither better.
- **`figs3-discard-top-loadings`** (was reproduced): rounding 2% down gives 0.840 and rounding up gives 0.740, on either side of 0.8. The figure legend does not settle which is meant.
- **`fig3gh-isi-units-more-consistent`** (was reproduced): the two ways of comparing disagree. Without recording 10, the advantage for durations disappears (0.454 against 0.453).
- **`tables1-previous-studies`** (was blocked): the notebook now reads Table S1 by character recognition. One reading gives 10 cases, including one with a 3 ms bin. The other gives 12 cases, all at 16 ms or more.

## Outcomes kept, with the disagreement recorded
- **`fig1ei-five-pcs-keep-criticality`** stays reproduced. The readings used are the ones the Methods and the authors' later routine support. The count is 6 of 11, or 7 with a port of that routine. The margin is thin: the sixth recording is at 9.94% against a 10% limit.
- **`figs3-discard-half`** stays not reproduced. The protocol decides by the claim's own seed, which gives 0.798. The mean over five seeds is 0.802.

## Added or corrected
- **Power-law fit:** I added a port of the authors' whole routine and a fit using every pair of cut-offs. Every pair leaves `fig1ef-rest-not-power-law` and `fig1k-critical-dimension` not reproduced. The port would make the first reproduced, and the conclusions say so.
- **Exponents on a bound:** counts per bin and results without thos
[... 265 more lines not kept]
```

**Agent calls Bash**

```bash
cat tools/readme_row.py | head -90; grep -rln 25451788 targets; python - <<'E'
import json
for f in ['targets/dandisets.json','targets/figshare.json']:
    d=json.load(open(f))
    print(f,type(d),(list(d)[:5] if isinstance(d,dict) else d[0]))
    def w(o,p=''):
        if isinstance(o,dict):
            if any(isinstance(v,(str,int)) and '25451788' in str(v) for v in o.values()): print(p,json.dumps(o)[:1800])
            for k,v in o.items():
                if '25451788' in k: print(p,k,json.dumps(v)[:1800])
                w(v,p+'/'+k)
        elif isinstance(o,list):
            for i,v in enumerate(o): w(v,p+f'[{i}]')
    w(d)
E
python - <<'E'
import yaml
c={x['id']:x for x in yaml.safe_load(open('claims/fontenele-2024.yaml'))['claims']}
a=yaml.safe_load(open('attempts/fontenele-2024-01.yaml'))
import collections
k=collections.Counter()
for o in a['outcomes']:
    d=c[o['claim']].get('data','dataset'); k[d,o['outcome']]+=1
    if d!='dataset': print(o['claim'],d,o['outcome'],c[o['claim']].get('inputs'))
print(k, sum(bool(o.get('assumed')) for o in a['outcomes']))
E
ls docs/pilot-notes | grep -c .; tail -c 9000 transcripts/fontenele-2024/verifier-2-report.md; cat summaries/al*-01.md; sed -n 1,25p docs/pilot-notes/knierim-2000-02.md
```

**Agent calls Bash**

```bash
tail -c +24000 claims/fontenele-2024.yaml | head -c 28000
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
[... 208 more lines not kept]
```

```
ance: 1.8
    unit: recordings
  criterion: Neurons are dropped at random, PCA is run again, and the population sum rebuilt from
    the first dc PCs of the rest is compared by Pearson's correlation with that rebuilt from the
    critical subspace of all neurons, dc being the original one. The value is the mean over 100
    random subsets per recording (Fig. S3 legend). 50 ms bins and dc by [F].
- id: figs3-discard-half
  statement: Discarding half of the recorded neurons still gives a correlation above 0.8 on average
    with the original critical subspace.
  source: Results, Critical subspace is stable and distributed across the population, paragraph 5;
    Fig. S3 (supplement)
  quote: Even discarding half of the recorded neurons resulted in a correlation above 0.8, on average
  depends_on:
  - fig1k-critical-dimension
  criterion: As figs3-discard-20-percent, dropping half of the neurons. Reproduced when the mean over
    recordings of each recording's mean over 100 subsets exceeds 0.8. The case of 80% dropped, which
    the text names without a result, is reported.
- id: figs3-discard-top-loadings
  statement: Excluding the neurons with the top 2% loadings on each PC of the critical subspace still
    gives a correlation above 0.8 on average with the original.
[... 360 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +52000 claims/fontenele-2024.yaml; grep -rl "FIGSHARE\|figshare" docs/pilot-notes | head -5
```

```
uch greater correlations at long timescales
  depends_on:
  - fig1k-critical-dimension
  criterion: Activity as in fig4cd-variance; autocorrelation of the population sum in each subspace, and
    the correlation time as the lag beyond which it drops below 0.1 (Methods, Decorrelated subspace).
    Whether the lag is interpolated between bins is open and cannot change the order beyond a tie of
    one bin. Reproduced when the median correlation time over recordings is longer in the critical
    subspace and more than half of the recordings agree. The mean curves up to 1 s are shown.
- id: fig4f-pairwise-correlations
  statement: Pairwise correlations among the reconstructed units are always much higher in the critical
    subspace than in the desynchronized subspace of the same dimension.
  source: Results, Desynchronized subspace coexists with the critical subspace, paragraph 3; Figure 4F
  quote: we found that the critical subspace always had much higher pairwise correlations than the
    desynchronized subspace
  depends_on:
  - fig1k-critical-dimension
  criterion: Per recording, the mean over unit pairs of Pearson's correlation between rebuilt, filtered
    counts (as fig4cd-variance), in each subspace (Figure 4F legend, "mean pairwise correlations").
    Units with no variance are left out. Reproduced when the mean is higher in the critical subspace in
    every recording that has a dc ("always"). Partially reproduced when it is in more than half. The
[... 63 more lines not kept]
```

**Agent calls Bash**

```bash
grep -c catalystneuro targets/figshare.json
cat > docs/pilot-notes/fontenele-2024-01.md <<'E'
# fontenele-2024, Fontenele et al. 2024

Twenty-three claims reproduced on the dataset, six partially and seven not
reproduced; the two claims that also use the paper's simulation code (Figshare
24530434, `with_inputs`) are counted apart and both reproduced, and of the six
on data elsewhere, five on the model alone and one on Table S1 of the
supplement, four reproduced and two partially. No claim is blocked. 31 outcomes
rest on an assumption, in most cases the exponents the power-law fit allows (0.9
to 3.5, with more than 20 events), which the paper does not give and which were
taken from a later routine by the same authors, `plfit2023.m`. The first
verification round agreed with 38 of the 44 outcomes; the author changed four of
the other six to partially reproduced (`fig1g-crackling-noise`,
`figs3-discard-top-loadings`, `fig3gh-isi-units-more-consistent` and
`tables1-previous-studies`, first blocked because the table is a picture and now
read by character recognition) and kept `fig1ei-five-pcs-keep-criticality` as
reproduced and `figs3-discard-half` as not reproduced. The second round agreed
with all 44, and nothing was proposed after it, so there was no third round. It
pins version 1, the only version. The paper, Fontenele, Sooter, Norman, Gautam
and Shew (Science Advances, eadj9303), records up to 247 units in the motor
cortex of awake mice and reports that avalanches of the population activity
follow power laws and the crackling noise scaling law, that this critical
dynamics lies in a subspace of a few leading principal components (PCs), that it
shows only when spikes are counted in coarse enough time bins, that a
desynchronized subspace coexists with it, and that a near-critical Hawkes model
gives the same results. The claims were written from the version of record and
its supplement. Every claim on the recordings was tested on the 11 deposited of
the paper's 19, so the 208-unit example of Figure 1 could not be tested and its
claims were judged on all recordings; the number of mice and the split of single
and multi-units could not be tested either. The size and duration ranges of the
full population sum are at least 1.5 decades in 10 of 11 recordings, the first
PCs keep that range and removing them ends it by 13 PCs in 10 of 11, and the
size range stays below 2 decades for bins under 10 ms and reaches 3.32 above.
The critical subspace has larger variance (11 of 11), skewness, correlation time
(0.25 s against 0.05 s) and pairwise correlations than the desynchronized one,
though the latter is close to Gaussian in only a minority of recordings, and
`fig4g-wheel-speed` meets its criterion with medians of 0.003 and 0.001 under the
paper's filter, so its support is the unfiltered result (0.096 against 0.037).
The critical dimension is not reproduced: the largest is 17 against 13, and 7 of
11 recordings exceed 3. Activity rebuilt from PC 6 up falls below 1.5 decades in
size in 4 of 11 recordings, so `fig1ef-rest-not-power-law` is not reproduced.
The unit counts, the mean rate (1.79 Hz against about 3), the PCs needed for 95%
of the variance (51.0% against 45%) and the variability of the spike count do
not match, which the record does not take as clean evidence against the paper, as
the deposit is not the paper's sample. `fig1g-crackling-noise` turns on whether
whole-number sizes get a continuous or a discrete likelihood,
`fig1ei-five-pcs-keep-criticality` holds in 6 of 11 recordings, the sixth at
9.94% against a 10% limit, and `figs3-discard-half` misses 0.8 with 0.798 under
the claim's seed, while the mean over five seeds is 0.802. The bounds of ref.
38, the method the paper says it built on (0.7 to 2.0), would change seven
outcomes, among them fig1g, fig1ef-rest and the critical dimension. The model
claims reproduce with a baseline rate of 6 shared by the whole network, as the
paper's code has it, except `figs6-model-subsampling`, which is partial. Round 1
found that the choice of bounds decided several outcomes, that the authors'
routine had not been run whole, that exponents sitting on a bound were averaged
as estimates, that the wheel's alignment with the spikes was not established and
that Table S1 was wrongly blocked; in reply a port of the whole routine, a fit
with every pair of cut-offs, counts without the exponents on a bound and
correlations at shifts from -30 to +30 s were added. Round 2 found sentences the
outputs did not support, among them repeats with ref. 38's critical dimension
that had not been run and an incomplete list of the outcomes its bounds change;
the repeats were run and the text corrected, and no outcome changed. The author
asked a reader no questions. The two notebooks ran in 5.9 and 6.1 min at first
and about 7 and 6 min at the end. Before the handover a cache in the author's
scratch scripts was found to have reused the wrong simulations for one model
claim, whose text was corrected with no change of outcome.

47 pairs of units within a recording share more than half of the smaller unit's
spikes within 0.5 ms, where chance is below 1% (critical): 6 pairs share every
spike and 18 at least 95%, recording 5 has 17 pairs and recording 3 has 8, and
only recording 6 has none. The smaller unit appears to hold another unit's
spikes, which inflates unit counts (by 16 of 127 in recording 5); leaving these
units out changes two critical dimensions but not the outcomes of
`fig1k-critical-dimension` and `fig1c-pcs-for-95-percent`, the only ones checked.
Printing all 47 pairs in round 2 corrected the finding, which had said that unit
253 of recording 5 shares all its spikes (it shares 3969 of 3973) and that
pairwise correlations are inflated in general (a recording's mean changes by less
than 0.001). The deposit holds 11 of the paper's 19 recordings, without the
208-unit example and the one with 247 units, and none of the analysis code the
paper says is there (major). Every one of the 1251 units has at least 100 spikes
and none fires above 10.0007 Hz, which looks like a selection that neither the
README nor the paper mentions (major). No file says which of the 4 mice a
recording comes from, when it was made, or which units are single and which
multi-units (major). Wheel speed has no unit, and each wheel file ends 18.8 to
18.9 s before the last spike; the correlations do not support an offset start of
that size, but alignment could not be established in recordings 1 and 2 (minor).
As the Methods word it, the goodness-of-fit rule accepts exponential data over 4
decades, and with no bounds on the exponent no recording has a critical
dimension. The model's equation gives every unit a baseline rate of 6 where the
code divides that number by the number of units, a factor of 10^4, and only the
code's version reproduces the findings. In `mhpSim.m` the branch for local
connectivity does not appear to give the simulations of Fig. S7 as deposited,
from reading the code, and the function it calls, `getLocCon.m`, is only in
version 2 of that deposit, while the paper cites version 1. The Fig. S3 legend
says 23 neurons were excluded as the top 4 for each of 5 PCs, which is at most
20. The questions put to the paper's authors are the bounds on the exponent and
the least number of events, whether the likelihoods were discrete or continuous,
whether the scaling slope was fitted to single avalanches or to mean sizes,
whether the critical dimension is the first drop below 1.5 decades, how many
neurons were excluded per PC, what the extremes of the coefficients of variation
are taken over, whether engaged neurons were found from their original counts,
how consistency across recordings was judged, and whether the activity was
filtered before it was correlated with wheel speed.

The author's points on the protocol: it does not say which source to prefer when
the authors' later code and the paper's cited method give different bounds, and
the later code was used with both reported; it does not say how to pick the main
reading of an open detail when readings disagree, and it was fixed before the
outcomes were seen; counts out of 19 had to be scaled as shares of 11
recordings; `measured` cannot mark an expected value that cannot be tested, and
it was left out for `recordings-and-units`; no blocking reason fits a table that
exists only as a picture, and `data_unreadable` was used at first; a criterion
can pass on a negligible effect, as `fig4g-wheel-speed` does with a correlation
of 0.003; an outcome can be decided by the claim's own seed alone, as for
`figs3-discard-half`; and the claims file cites version 1 of the simulation code,
which lacks the connectivity function, so version 2 was used and listed as an
input.
E
cat > summaries/fontenele-2024-01.md <<'E'
In the 11 of 19 recordings that are deposited, much of the paper's main picture held up: neuronal avalanches follow power laws, the leading principal components carry them, and they appear only with coarse enough time bins. The contrast with a coexisting desynchronized subspace and the match to a near-critical model also held up, though a sizeable link to wheel speed appeared only without the paper's filter. The critical subspace was not as low-dimensional as reported, and activity without the first five components kept a wide power-law range of avalanche sizes in most recordings. Both results are sensitive to the exponent limits of the power-law fit, which the paper does not state. The crackling noise scaling law held only in part, depending on fitting details left open.
E
wc -w summaries/fontenele-2024-01.md docs/pilot-notes/{fontenele-2024,adams-2017,aimon-2019,alonso-2020}-01.md
grep -niE "rather|—|\*\*" summaries/fontenele-2024-01.md docs/pilot-notes/fontenele-2024-01.md; awk 'length>82' docs/pilot-notes/fontenele-2024-01.md; git status --short
```

```
23
  127 summaries/fontenele-2024-01.md
 1476 docs/pilot-notes/fontenele-2024-01.md
 1134 docs/pilot-notes/adams-2017-01.md
 1230 docs/pilot-notes/aimon-2019-01.md
 1459 docs/pilot-notes/alonso-2020-01.md
 5426 total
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
?? docs/pilot-notes/fontenele-2024-01.md
?? scripts
?? summaries/fontenele-2024-01.md
```

**Agent calls Bash**

```bash
cat > summaries/fontenele-2024-01.md <<'E'
In the 11 of 19 recordings that are deposited, much of the paper's main picture held up: neuronal avalanches follow power laws, the leading principal components carry them, and they need coarse enough time bins. The contrast with a coexisting desynchronized subspace and the match to a near-critical model also held up, though a sizeable link to wheel speed appeared only without the paper's filter. The critical subspace was not as low-dimensional as reported, and activity without the first five components kept a wide range of avalanche sizes in most recordings. Both results are sensitive to the power-law fit's exponent limits, which the paper does not state. The crackling noise scaling law held only in part, depending on unstated fitting details.
E
wc -w summaries/fontenele-2024-01.md
python - <<'E'
import json
print([ (t.get('catalystneuro')) for t in json.load(open('targets/figshare.json'))['targets'] if t['id']=='25451788'])
E
cat docs/pilot-notes/fontenele-2024-01.md | wc -l
```

```
121 summaries/fontenele-2024-01.md
[[]]
116
```

**Agent**

The summary is two words over the limit, so I'm trimming it. The dataset's `catalystneuro` field is empty, so the notes correctly leave out the conversion sentence.

**Agent calls Bash**

```bash
sed -i 's/In the 11 of 19 recordings that are deposited, much/In the 11 of 19 recordings deposited, much/; s/ a coexisting desynchronized/ a desynchronized/; s/a sizeable link/a clear link/; s/, depending on unstated fitting details/, depending on unstated details/' summaries/fontenele-2024-01.md
wc -w summaries/fontenele-2024-01.md; cat summaries/fontenele-2024-01.md; git status --short docs summaries; git diff --stat
```

```
117 summaries/fontenele-2024-01.md
In the 11 of 19 recordings deposited, much of the paper's main picture held up: neuronal avalanches follow power laws, the leading principal components carry them, and they need coarse enough time bins. The contrast with a desynchronized subspace and the match to a near-critical model also held up, though a clear link to wheel speed appeared only without the paper's filter. The critical subspace was not as low-dimensional as reported, and activity without the first five components kept a wide range of avalanche sizes in most recordings. Both results are sensitive to the power-law fit's exponent limits, which the paper does not state. The crackling noise scaling law held only in part, depending on unstated details.
?? docs/pilot-notes/fontenele-2024-01.md
?? summaries/fontenele-2024-01.md
```

**Agent**

# fontenele-2024, Fontenele et al. 2024

Twenty-three claims reproduced on the dataset, six partially and seven not
reproduced; the two claims that also use the paper's simulation code (Figshare
24530434, `with_inputs`) are counted apart and both reproduced, and of the six
on data elsewhere, five on the model alone and one on Table S1 of the
supplement, four reproduced and two partially. No claim is blocked. 31 outcomes
rest on an assumption, in most cases the exponents the power-law fit allows (0.9
to 3.5, with more than 20 events), which the paper does not give and which were
taken from a later routine by the same authors, `plfit2023.m`. The first
verification round agreed with 38 of the 44 outcomes; the author changed four of
the other six to partially reproduced (`fig1g-crackling-noise`,
`figs3-discard-top-loadings`, `fig3gh-isi-units-more-consistent` and
`tables1-previous-studies`, first blocked because the table is a picture and now
read by character recognition) and kept `fig1ei-five-pcs-keep-criticality` as
reproduced and `figs3-discard-half` as not reproduced. The second round agreed
with all 44, and nothing was proposed after it, so there was no third round. It
pins version 1, the only version. The paper, Fontenele, Sooter, Norman, Gautam
and Shew (Science Advances, eadj9303), records up to 247 units in the motor
cortex of awake mice and reports that avalanches of the population activity
follow power laws and the crackling noise scaling law, that this critical
dynamics lies in a subspace of a few leading principal components (PCs), that it
shows only when spikes are counted in coarse enough time bins, that a
desynchronized subspace coexists with it, and that a near-critical Hawkes model
gives the same results. The claims were written from the version of record and
its supplement. Every claim on the recordings was tested on the 11 deposited of
the paper's 19, so the 208-unit example of Figure 1 could not be tested and its
claims were judged on all recordings; the number of mice and the split of single
and multi-units could not be tested either. The size and duration ranges of the
full population sum are at least 1.5 decades in 10 of 11 recordings, the first
PCs keep that range and removing them ends it by 13 PCs in 10 of 11, and the
size range stays below 2 decades for bins under 10 ms and reaches 3.32 above.
The critical subspace has larger variance (11 of 11), skewness, correlation time
(0.25 s against 0.05 s) and pairwise correlations than the desynchronized one,
though the latter is close to Gaussian in only a minority of recordings, and
`fig4g-wheel-speed` meets its criterion with medians of 0.003 and 0.001 under the
paper's filter, so its support is the unfiltered result (0.096 against 0.037).
The critical dimension is not reproduced: the largest is 17 against 13, and 7 of
11 recordings exceed 3. Activity rebuilt from PC 6 up falls below 1.5 decades in
size in 4 of 11 recordings, so `fig1ef-rest-not-power-law` is not reproduced.
The unit counts, the mean rate (1.79 Hz against about 3), the PCs needed for 95%
of the variance (51.0% against 45%) and the variability of the spike count do
not match, which the record does not take as clean evidence against the paper, as
the deposit is not the paper's sample. `fig1g-crackling-noise` turns on whether
whole-number sizes get a continuous or a discrete likelihood,
`fig1ei-five-pcs-keep-criticality` holds in 6 of 11 recordings, the sixth at
9.94% against a 10% limit, and `figs3-discard-half` misses 0.8 with 0.798 under
the claim's seed, while the mean over five seeds is 0.802. The bounds of ref.
38, the method the paper says it built on (0.7 to 2.0), would change seven
outcomes, among them fig1g, fig1ef-rest and the critical dimension. The model
claims reproduce with a baseline rate of 6 shared by the whole network, as the
paper's code has it, except `figs6-model-subsampling`, which is partial. Round 1
found that the choice of bounds decided several outcomes, that the authors'
routine had not been run whole, that exponents sitting on a bound were averaged
as estimates, that the wheel's alignment with the spikes was not established and
that Table S1 was wrongly blocked; in reply a port of the whole routine, a fit
with every pair of cut-offs, counts without the exponents on a bound and
correlations at shifts from -30 to +30 s were added. Round 2 found sentences the
outputs did not support, among them repeats with ref. 38's critical dimension
that had not been run and an incomplete list of the outcomes its bounds change;
the repeats were run and the text corrected, and no outcome changed. The author
asked a reader no questions. The two notebooks ran in 5.9 and 6.1 min at first
and about 7 and 6 min at the end. Before the handover a cache in the author's
scratch scripts was found to have reused the wrong simulations for one model
claim, whose text was corrected with no change of outcome.

47 pairs of units within a recording share more than half of the smaller unit's
spikes within 0.5 ms, where chance is below 1% (critical): 6 pairs share every
spike and 18 at least 95%, recording 5 has 17 pairs and recording 3 has 8, and
only recording 6 has none. The smaller unit appears to hold another unit's
spikes, which inflates unit counts (by 16 of 127 in recording 5); leaving these
units out changes two critical dimensions but not the outcomes of
`fig1k-critical-dimension` and `fig1c-pcs-for-95-percent`, the only ones checked.
Printing all 47 pairs in round 2 corrected the finding, which had said that unit
253 of recording 5 shares all its spikes (it shares 3969 of 3973) and that
pairwise correlations are inflated in general (a recording's mean changes by less
than 0.001). The deposit holds 11 of the paper's 19 recordings, without the
208-unit example and the one with 247 units, and none of the analysis code the
paper says is there (major). Every one of the 1251 units has at least 100 spikes
and none fires above 10.0007 Hz, which looks like a selection that neither the
README nor the paper mentions (major). No file says which of the 4 mice a
recording comes from, when it was made, or which units are single and which
multi-units (major). Wheel speed has no unit, and each wheel file ends 18.8 to
18.9 s before the last spike; the correlations do not support an offset start of
that size, but alignment could not be established in recordings 1 and 2 (minor).
As the Methods word it, the goodness-of-fit rule accepts exponential data over 4
decades, and with no bounds on the exponent no recording has a critical
dimension. The model's equation gives every unit a baseline rate of 6 where the
code divides that number by the number of units, a factor of 10^4, and only the
code's version reproduces the findings. In `mhpSim.m` the branch for local
connectivity does not appear to give the simulations of Fig. S7 as deposited,
from reading the code, and the function it calls, `getLocCon.m`, is only in
version 2 of that deposit, while the paper cites version 1. The Fig. S3 legend
says 23 neurons were excluded as the top 4 for each of 5 PCs, which is at most
20. The questions put to the paper's authors are the bounds on the exponent and
the least number of events, whether the likelihoods were discrete or continuous,
whether the scaling slope was fitted to single avalanches or to mean sizes,
whether the critical dimension is the first drop below 1.5 decades, how many
neurons were excluded per PC, what the extremes of the coefficients of variation
are taken over, whether engaged neurons were found from their original counts,
how consistency across recordings was judged, and whether the activity was
filtered before it was correlated with wheel speed.

The author's points on the protocol: it does not say which source to prefer when
the authors' later code and the paper's cited method give different bounds, and
the later code was used with both reported; it does not say how to pick the main
reading of an open detail when readings disagree, and it was fixed before the
outcomes were seen; counts out of 19 had to be scaled as shares of 11
recordings; `measured` cannot mark an expected value that cannot be tested, and
it was left out for `recordings-and-units`; no blocking reason fits a table that
exists only as a picture, and `data_unreadable` was used at first; a criterion
can pass on a negligible effect, as `fig4g-wheel-speed` does with a correlation
of 0.003; an outcome can be decided by the claim's own seed alone, as for
`figs3-discard-half`; and the claims file cites version 1 of the simulation code,
which lacks the connectivity function, so version 2 was used and listed as an
input.

---

In the 11 of 19 recordings deposited, much of the paper's main picture held up: neuronal avalanches follow power laws, the leading principal components carry them, and they need coarse enough time bins. The contrast with a desynchronized subspace and the match to a near-critical model also held up, though a clear link to wheel speed appeared only without the paper's filter. The critical subspace was not as low-dimensional as reported, and activity without the first five components kept a wide range of avalanche sizes in most recordings. Both results are sensitive to the power-law fit's exponent limits, which the paper does not state. The crackling noise scaling law held only in part, depending on unstated details.

## End of run

15 turns, 1 minutes, $1.37 at API prices, result: success.
