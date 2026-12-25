# vinje-2000 · recorder · run 51816248233

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "== $f"; cat $f; done; python tools/readme_row.py vinje-2000; ls -la transcripts/vinje-2000 summaries | head -60; wc attempts/vinje-2000-01.yaml claims/vinje-2000.yaml transcripts/vinje-2000/*.md
```

**Agent calls Bash**

```bash
cat attempts/vinje-2000-01.yaml
```

```
<persisted-output>
Output too large (41KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/dd700d5b-8e93-4aee-9aae-c21e13f89e2c/tool-results/bo9m8yyky.txt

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

```
<persisted-output>
Output too large (37.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/dd700d5b-8e93-4aee-9aae-c21e13f89e2c/tool-results/baykw94k7.txt

Preview (first 2KB):
schema_version: 3
id: vinje-2000-01
datasets:
- archive: crcns
  id: pvc-4
  version: unversioned
  doi: 10.6080/K0CC0XMD
  relation: primary
paper: doi:10.1126/science.287.5456.1273
date: 2026-12-25
entry: vinje-2000
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 28 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/vinje-2000.yaml; python -c "
import json
d=json.load(open('targets/dandisets.json'))
def w(x):
    if isinstance(x,dict):
        if any(isinstance(v,str) and 'pvc-4' in v for v in x.values()): print(json.dumps(x,indent=1))
        else:
            for k,v in x.items():
                if 'pvc-4' in k: print(k,json.dumps(v,indent=1))
                else: w(v)
    elif isinstance(x,list):
        for v in x: w(v)
w(d)"
```

```
<persisted-output>
Output too large (34.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/dd700d5b-8e93-4aee-9aae-c21e13f89e2c/tool-results/bnq19k0b6.txt

Preview (first 2KB):
# Claims for Vinje & Gallant (2000), "Sparse Coding and Decorrelation in Primary Visual Cortex
# During Natural Vision", Science 287, 1273-1276.
# Source: the version of record (PDF, text extracted from it), read in full. The Methods are the
# paper's numbered "References and Notes" (notes 9 to 24). The paper has no supplement and links
# no code or data, so no code was read. Figures 1 to 4 were read from the PDF. The counts of
# significant neurons in Figure 2 were read from the heights of its bars in the PDF's vector
# drawing; the bars of each panel add up to the n printed in it.
#
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-25, protocol as stated in docs/protocol.md. The reader had seen the description of the
# dataset on the archive (its readme), and none of its data.
#
# The data the paper used
# - Subjects: two awake, behaving macaques (Macaca mulatta); extracellular recordings of 61
#   well-isolated single V1 neurons (note 11). Fixation within 0.35 degrees. CRF diameters about
#   20 to 50 min of arc; manual estimates confirmed by reverse correlation in 38 of 61 (note 15).
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/vinje-2000/author-report.md
```

```
The attempt on Vinje & Gallant (2000) is finished and handed over: one claim is partially reproduced, and the other 20 are blocked because CRCNS pvc-4 lacks the data they need. The entry's checks give 0 errors, and nothing is committed.

## 1. Outcomes

| Claim | Outcome |
|---|---|
| `fixation-average-lowers-sparseness` | **Partially reproduced** |
| `fig1-example-neuron`, `fig2-mean-sparseness`, `sparseness-increases-with-size`, `sparseness-saturates`, `fig2-sshift`, `fig2-individual-neurons`, `fixation-average-still-increases`, `population-kurtosis` | Blocked, `data_missing`: only 3 neurons have a movie at the size of the classical receptive field (CRF); the paper has 47 |
| `frames-modulated`, `suppression-exceeds-excitation`, `excitation-at-onset` | Blocked, `data_missing`: no neuron has one movie at two sizes |
| `fig3-separation-angle`, `decorrelation-other-measures`, `decorrelation-identical-crf-size` | Blocked, `data_missing`: no two neurons share a movie at 1x |
| `gratings-as-sparse-as-movies` | Blocked, `data_missing`: too few movies at 1x and 2x |
| `ring-control`, `free-viewing-matches-movies`, `fig4-diverse-ncrf-domains`, `fig4-example-neurons` | Blocked, `data_missing`: recordings not deposited |

**The tested claim**
- **At 4x:** mean sparseness falls from 72.2% to 45.9% (paper: 62 to 45%), in 44 of 44 neurons, p = 0.001.
- **At 1x, 2x and 3x:** it falls in all 3, 5 and 5 neurons, but not significantly. The means at 2x and 3x are outside tolerance.
- **Robustness:** the outcome is the same under all 16 readings, both permutations and five seeds.
- **Caution:** some decrease follows from the arithmetic of averaging, so its size says more than its p-value.

**4x values for blocked claims (shown without an outcome)**
[... 46 more lines not kept]
```

**Agent calls Bash**

```bash
set -- $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); wc -w "$@"; cat $1 $2
```

```
1134 docs/pilot-notes/adams-2017-01.md
 1230 docs/pilot-notes/aimon-2019-01.md
 1255 docs/pilot-notes/alasfour-2024-01.md
 1196 docs/pilot-notes/allen-2026-01.md
 1459 docs/pilot-notes/alonso-2020-01.md
 6274 total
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
[... 178 more lines not kept]
```

**Agent calls Bash**

```bash
set -- $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); cat $3 $4 | head -c 28000
```

```
# alasfour-2024, Alasfour et al. 2024

One claim reproduced on the dataset and one not reproduced; the 28 claims that
also use the electrode-to-ROI projection matrices of Peterson et al. (2021a) on
Figshare (`with_inputs`) are counted apart, with 19 reproduced and 9 partially
reproduced, and the link claim `roi-projection-link`, which the author added,
is partially reproduced. No claim is blocked. 28 outcomes rest on an
assumption, the main reading of the details the paper leaves open, and many on
a criterion met under few of the readings. The first verification round agreed
with all 31 outcomes but raised problems that bore on them; in reply three
outcomes changed, and the second round agreed with all 31. Nothing was proposed
after it, so there was no third round. It pins version 0.220127.0436. The
paper, Alasfour and Gilja, "Consistent spectro-spatial features of human ECoG
successfully decode naturalistic behavioral states" (Front. Hum. Neurosci.
18:1388267), decodes talking against watching TV with LDA from the band power
(theta, alpha, beta, low and high gamma) of eight regions in five AJILE12
participants, and reports that inferior temporal high gamma decodes best at
69%, that region and band both affect accuracy with no interaction, which
bands rise and fall during talking, a three-class analysis with using
electronics, and per-participant accuracies above 70% when regions are
[... 181 more lines not kept]
```

**Agent calls Bash**

```bash
set -- $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); cat $5; python tools/readme_row.py vinje-2000; ls -la transcripts/vinje-2000; ls summaries | tail -5; tail -n +1 $(git log --diff-filter=A --name-only --format= -- summaries | head -n 2)
```

```
# alonso-2020, Alonso et al. 2020

Eight claims reproduced on the dataset, five partially, five not reproduced and
four blocked, three for missing data and one, `fig8-up-down-ramps`, as too large
to run; the link claim `deposit-models`, that the deposit holds the paper's
models under the names the Methods give and that they give the control rhythm
they were fitted to, is counted apart and was not reproduced (3 of 38 models
within tolerance at 10 °C, against the criterion's 18). Eight outcomes rest on
an assumption, most on the -20 mV spike threshold and the test of firing order,
which the paper does not give, and `fig2-lp-spike-amplitude-threshold` on a rule
for where the spike region of the voltage distribution begins. The first
verification round agreed with 22 of the 23 outcomes and gave
`fig8-up-down-ramps` as not reproduced (provisional) where the record had
blocked; the author kept blocked, and the second round withdrew the objection on
the printed time estimate. The second round agreed with 21 outcomes and held
that `fig6s1-crash-mechanisms` should be blocked for missing data where the
record had not reproduced; the author proposed that change, and a third round
reviewed that one claim and agreed. It pins version 94811, the only published
version. The paper, Alonso and Marder, "Temperature compensation in a small
rhythmic circuit" (eLife 9:e55470), simulates a three-cell model of the
[... 121 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 25000 attempts/vinje-2000-01.yaml | tail -c +2000
```

```
r0206B on, probably not the paper's), which have 78.0% with all recordings
    and 49.3% with those of 10 or more repeats. The earlier cells have 68.8 and 70.5%, so the 63.6 and
    61.9% are averages of earlier cells above the paper's value and later ones below it.
- claim: sparseness-increases-with-size
  outcome: blocked
  blocked_by: data_missing
  notes: The data set has a given movie at one size per neuron. Three neurons have a movie at the CRF
    size (r0081A, r0143C, r0170A) against 47 in the paper, 5 have one at about 2x (39), 5 at 3x (30) and
    44 at 4x (38). No neuron has one movie at two sizes, so a comparison would be between different neurons
    and different movies, with three neurons at the size the others are compared with. A comparison of
    the movies at any scale and time offset found no two-size pair that the grouping by scan path missed
    (best match 0.32, against 0.77 or more within a scan path).
- claim: sparseness-saturates
  outcome: blocked
  blocked_by: data_missing
  notes: Rests on the steps between the means at 1x, 2x, 3x and 4x. The data set has a given movie at
    one size per neuron. Three neurons have a movie at the CRF size (r0081A, r0143C, r0170A) against 47
    in the paper, 5 have one at about 2x (39), 5 at 3x (30) and 44 at 4x (38).
- claim: fig2-sshift
  outcome: blocked
[... 317 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +25000 attempts/vinje-2000-01.yaml
```

**Agent calls Bash**

```bash
head -c 18000 claims/vinje-2000.yaml | tail -c +2000
```

```
.
#
# Terms: CRF, classical receptive field; nCRF, nonclassical receptive field; 1x to 4x, patch
# diameter as a multiple of the CRF diameter; S, the sparseness statistic.
#
# Tolerances are 10% of the reported value, as the paper gives no spread for any number.
# "P <= 0.001" in the paper is recorded as 0.001 with the relation "<", as the schema has no
# "<=". Note 13 gives the only test used in the paper, a randomization test with 1000 random
# permutations "of the relevant data"; it does not say what is permuted or whether tests are one
# or two sided. Each criterion names the permutations that text allows. The tests are run two
# sided with the direction required as well, a choice made here because the paper is silent.
schema_version: 2
paper: doi:10.1126/science.287.5456.1273
claims:
- id: fig1-example-neuron
  statement: In an example neuron, sparseness rises from 16% for a movie confined to the CRF to 53%
    for a movie four times the CRF diameter.
  source: Figure 1B and 1C, and the legend of Figure 1
  quote: The sparseness of these data is 16%, which implies a dense distribution of responses across
    the stimulus set. ... Stimulation of the nCRF increases sparseness to 53%.
[... 255 more lines not kept]
```

```
x (n = 3, 5, 5) the means are 25.7, 46.3 and 65.5%
      against 23, 34 and 42, all outside tolerance. S is lower in all 13, but no test reaches p < 0.05.
      Read literally, the criterion''s "partial" level is not met either, because it needs significance
      at every size. I do not call it not_reproduced: the paired test cannot reach 0.05 at n = 3 or 5,
      and all sizes pooled give 57/57 lower, p = 0.001. The match to 45% is less secure than the decrease
      (problem 2).'
    response: Outcome unchanged, and now stated to rest on 4x alone, with the literal criterion said not
      to be met. Added the smallest possible p of the label test (problem 1); the sample with all three
      restrictions and the 16 readings for every sample, which show the match to 45% to be weaker than
      the main sample suggests (7 of 16 readings within tolerance with 10 or more repeats, none over 5
      to 10 s movies); S with trials left out (problem 2); latencies against time-shifted responses, two
      other search ranges and unreliable latencies replaced (problem 6). The 1x to 3x samples are now
      said to count neither for nor against the paper (problem 3), and the pooled test is named beside
      the per-size rule, which is the claims file's (problem 4).
  - claim: fixation-average-still-increases
    agrees: true
    outcome: blocked
    reason: The means exist, but they come from different, tiny samples. Applied literally to the main
      reading (25.7, 46.3, 65.5, 45.9), it would be "partially reproduced". I agree with blocking it,
      since the sizes come from different neurons and movies. The notebook should state this and apply
[... 225 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +18000 claims/vinje-2000.yaml
```

```
ithout the ring.
  expected:
    quantity: increase in S with the ring, 4x CRF
    value: 8
    tolerance: 0.8
    unit: "%"
  criterion: S as in fig2-mean-sparseness for the same 4x movie with and without the ring, in each
    of the neurons tested with both (12 in the paper). No test is reported. The readings of the 8%
    are (a) the mean over neurons of (S_ring - S_no ring) / S_no ring, which "relative to" best
    supports, and (b) the mean difference in S, in percentage points. Reproduced when the increase
    is within tolerance.
- id: free-viewing-matches-movies
  statement: The sparseness of responses during free viewing of natural scenes is highly correlated
    with that during movies re-creating the same viewing episodes (r = 0.91), with a regression
    slope of 1.2, which suggests that free viewing gives slightly more sparse responses.
  source: Page 1274, paragraph beginning "The data presented above were acquired"
  quote: Sparseness values obtained during free viewing and with natural vision movies are highly
    correlated ... However, the slope of the regression line is 1.2, which suggests that free
    viewing produces a slightly more sparse response than do natural vision movies simulating free
    viewing.
[... 212 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -B12 -A25 'pvc-4' targets/dandisets.json | head -120
```

**Agent calls Bash**

```bash
cd transcripts/vinje-2000; for f in $(ls *-report.md | grep -v author-report.md); do echo "=== $f"; cat $f; done | head -c 28000
```

```
(Bash completed with no output)
```

```
=== author-revise-1-report.md
The revision for round 1 is finished, and no outcome changed. One claim is partially reproduced and 19 are blocked, and the verifier agrees with all 20. The entry passes its checks with 0 errors and runs in about a minute. Nothing is committed.

## Outcomes
`fixation-average-lowers-sparseness` stays **partially reproduced**, but now explicitly on the 4x movies alone:
- **The decrease is solid.** At 4x, sparseness falls from 72.2% to 45.9% (paper: 62 to 45%), in 44 of 44 neurons. It is significant in every reading and every sample tried.
- **The match to 45% is weaker than the main sample suggests.** There, 13 of 16 readings are within tolerance. With 10 or more repeats it is 7, and over 5 to 10 s movies it is none.
- **1x to 3x is left open.** With 3 to 5 neurons per size, those samples count neither for nor against the paper.

## Added or corrected
- **Test power (problem 1):** the smallest p-value the label test could reach is now shown.
- **Few repeats (problem 2):** this explains much of the high 72.2%. In the 26 neurons with 20 or more repeats, sparseness is 61.9% with all trials and 83.9% with one trial per frame.
- **Paper-like sample (section C):** the verifier's combined restrictions leave 15 neurons, where sparseness falls from 67.0 to 42.8%.
- **Small samples (problem 3):** the notebook now says what the criterion would literally give for `fixation-average-still-increases`, and why the claim stays blocked.
- **Significance rule (problem 4):** the notebook now says that the paper gives one P-value and not one per size, and shows the pooled test beside it.
- **Which cells are the paper's (problem 5):** the text now says at most 35 are likely. It also warns that most of the earlier cells' files were written after acceptance too.
- **Latencies (problem 6):** 6 of 44 are no better than chance. Replacing them, or changing the search range, does not alter the result.
- **Scan paths (problem 8):** a check at any scale and time offset
[... 280 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n -i 'pvc-\?4\|vinje' -r targets | cut -c1-600 | head; grep -c . targets/dandisets.json; python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
print(type(d), list(d)[:5] if isinstance(d,dict) else d[0])
E
grep -il 'crcns' $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 60) | head; grep -n "started\|Started\|min\b" transcripts/vinje-2000/author.md | tail -5 | cut -c1-300; head -20 docs/pilot-notes/knierim-2000-02.md
```

```
targets/crcns.json:6: "note": "Chosen by hand from a scan of CRCNS of 2026-11-04: data sets whose About page names the paper of a finding, small ones first, and those whose paper is also a DANDI target, to compare the two copies. ret-1 was the first, to test the pipeline beyond DANDI. The data sets added on 2026-12-07 come from a full pass over CRCNS of that day: every data set not yet a target whose About page names a paper reporting findings from its data, with files in the public bucket, of any size. The data sets added on 2026-12-20 (v2-1, pvc-4, ac-7) come from a scan of that day: v2-1 an
targets/crcns.json:3612:   "id": "pvc-4",
targets/crcns.json:3614:   "url": "http://crcns.org/data-sets/vc/pvc-4",
11862
<class 'dict'> ['schema_version', 'generated', 'source', 'counts', 'targets']
docs/pilot-notes/aimon-2019-01.md
docs/pilot-notes/asari-2009-01.md
docs/pilot-notes/asari-2009-02.md
docs/pilot-notes/bezaire-2016-01.md
docs/pilot-notes/brinke-2017-01.md
docs/pilot-notes/bruno-2017-01.md
1696:          f"movies of {min(len(r['r']) for r in rs) * v.FRAME_MS / 1000:.0f} to {max(len(r['r']) for r in rs) * v.FRAME_MS / 1000:.0f} s")
1764:print(f"\\nPeak latencies at 4x: median {np.median(lat):.0f} frames ({np.median(lat) * v.FRAME_MS:.0f} ms), range {lat.min()} to {lat.max()} frames")
1812:print(f"Plotted at 4x: S over frames {frame.min():.0f} to {frame.max():.0f}%, over fixations {fix.min():.0f} to {fix.max():.0f}%; no point is outside the axes")
1844:            n = min(len(a[k]), len(b[k]))
1989:s=s.replace('''f"movies of {min(len(r['r']) for r in rs) * v.FRAME_MS / 1000:.0f} to {max(len(r['r']) for r in rs) * v.FRAME_MS / 1000:.0f} s")''','''f"responses of {min(r['resplen'] for r in rs) * v.FRAME_MS / 1000:.0f} to {max(r['resplen'] for r in rs) * v.FRAME_MS / 1000:.0f} s")''')
# 001754 again, on the fixed draft (2026-10-15)

The first repeat attempt, under the rules added for it (docs/agents/author-again.md).
The conversion was redone (`mcnaughton2000-to-nwb` at
[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 3605,3660p targets/crcns.json; grep -c catalystneuro targets/crcns.json targets/dandisets.json; sed -n 1,30p docs/pilot-notes/asari-2009-01.md
```

```
"resource_type": "JournalArticle",
     "preprint": false
    }
   ],
   "catalystneuro": []
  },
  {
   "id": "pvc-4",
   "name": "Single electrode recordings from V1 in awake behaving macaque monkeys during natural and synthetic visual stimulation.",
   "url": "http://crcns.org/data-sets/vc/pvc-4",
   "doi": "10.6080/K0CC0XMD",
   "published_version": null,
   "asset_count": 4,
   "size_gb": 1.72,
   "data_standards": [
    "compressed archives"
   ],
   "species": [
    "Rhesus monkey"
   ],
[... 68 more lines not kept]
```

**Agent calls Bash**

```bash
cat > docs/pilot-notes/vinje-2000-01.md <<'E'
# vinje-2000, Vinje et al. 2000

No claim reproduced in full on the dataset, one partially, none not reproduced
and 19 blocked, all 19 for missing data. The partial outcome,
`fixation-average-lowers-sparseness`, rests on an assumption: that fixations
are the stationary periods of the movies, that sizes go to the nearest of the
paper's four, and that peak latencies can be measured from the movies. Both
verification rounds agreed with all 20 outcomes, and nothing was proposed
after the second, so there was no third round. CRCNS gives the data set no
version, recorded as `unversioned`. The paper, Vinje and Gallant, "Sparse
Coding and Decorrelation in Primary Visual Cortex During Natural Vision"
(Science 287:1273-1276), records 61 single V1 neurons in two awake macaques
while natural vision movies one to four times the diameter of the classical
receptive field (CRF) play, and reports that stimulating the surround raises
the sparseness of single neurons from a mean of 41% to 62%, raises the kurtosis
of the population response from 4.1 to 10.2 and widens the mean separation
angle between pairs of neurons from 51 to 67 degrees. The claims were written
from the version of record; the paper has no supplement and links no code, and
it does not say what its randomization tests permute, how a neuron shown
several movies gets one sparseness value or, for the fixation averages, what n
is, what delay applies and where saccade frames go. Every claim that compares
stimulus sizes in the frame-based sparseness, the kurtosis, the modulation of
single frames or the separation angle is blocked, as are the ring,
free-viewing, grating and compound grating claims and the two on unnamed
example neurons. The one tested claim, that averaging responses within each
simulated fixation lowers sparseness, holds at 4x: the mean falls from 72.2% to
45.9% (62 to 45% in the paper), in 44 of 44 neurons, p = 0.001 by both
permutations, and the decrease is significant there in all 16 readings and in
every sample tried. The match to 45% is less secure: 13 of the 16 readings are
within tolerance, 7 with 10 or more repeats and none over movies of 5 to 10 s,
and the drop is 26.3 points against the paper's 17. At 1x, 2x and 3x sparseness
falls in all 3, 5 and 5 neurons but not significantly, and the record counts
these samples as no evidence against the paper. Read literally, the criterion
is not met even for a partial outcome, as it asks for significance at every
size, which the paired test cannot reach with so few neurons; the outcome
follows the protocol's definition, an effect that holds only in part. The claim
also depends on `fig2-mean-sparseness`, which is blocked, and was tested all
the same because it compares two measures of the same responses; both choices
are recorded as deviations. Three values at 4x are shown without an outcome:
mean sparseness 72.2%, which misses the paper's 62 +- 6.2% under both readings
(63.6% with 10 or more repeats), kurtosis 11.6 against 10.2, and a separation
angle of 74.2 degrees over 195 pairs against 67 (66.7 with 10 or more repeats).
Round 1 found that the tests at 1x to 3x had too little power, that the match
at 4x depended on the sample, that the small samples were treated unevenly
between claims, that the latency estimate had no significance check and that
the grouping of movies by scan path was not validated; in reply the outcome was
stated to rest on 4x alone, the sample most like the paper's was added (15
neurons, 67.0 to 42.8%), latencies were compared with time-shifted responses (6
of 44 are no better), and a comparison of the movies at any scale and time
offset found no missed pair of sizes. Round 2 found that the role of few
repeats was overstated, as it explains the high frame-based sparseness only in
the 16 later cells, that the arithmetic argument for a decrease was too
general, that one seed was quoted as the result, and that some sentences had no
output behind them; these were corrected, and the outcome was marked as
resting on an assumption. The author asked the readers no questions. The
author's run took about 20 minutes, with the notebook at about 47 s, and 75 s
when re-run from a clean environment at the end. Nothing failed in the final
run; one scratch script crashed on a typo during development.

In r0217B, the response file for the 50-s mountlake movie holds 25 trials of
the 10-s patamonks movie, trials 11 to 35 of its 35 (critical): five are
identical to trials of the cell's patamonks file and the other 20 are inferred
from their correlations. The stored average is the mean of all 35 trials, so
over its first 707 of 3475 frames it is mostly the response to another movie;
the attempt left the 25 trials out. The size conditions the paper compares are
not deposited (major): each neuron has a given movie at one size only, 3 of 52
neurons have a movie at the CRF size against 47 in the paper, no two neurons
share a movie at that size, and 25 recordings are named as size experiments
with only one size of each there. The recordings with a ring at the CRF border,
during free viewing and with the compound grating are missing too, though
CONDITIONS.txt names this paper as one where the data appeared (major). 19 of
the 239 recordings listed in the summary files have neither a response nor a
stimulus file in the zip, among them the 3.64x clown recording of r0081A, which
would have given one neuron a movie at both 1x and a larger size (major). The
size label in the response file names (svsizemult1.0 or 4.0) is not defined,
and it is 1.0 for stimuli of 1.54 to 4 CRF diameters, so it cannot be the size
in CRF diameters (major). The minor findings are that in two files (r0031A
bwpasta, r0065A canoe) the first response column is not the mean of the trials
beside it, as the readme says it is; that the spikes field, described as the
total number of spikes, is the sum of the trial-averaged response; that the
data set does not say which cells are the paper's, and 17 of its 52 cells (from
r0206B on) have no response file from before October 2000, months after the
paper was accepted in December 1999, which suggests later recordings and does
not prove them; and that no file says which of the two monkeys a cell came
from. In the paper, note 17 counts 6 cells with 4x and 11 with 3x movies, 17 in
all, where the main text gives 11 neurons and 17 free-viewing episodes, and the
legend of Figure 3 refers to note 21 for the separation angle, which is
described in note 22. The questions put to the paper's authors are how the
fixation averages were formed (n, the delay and the saccade frames), how a
neuron shown several movies got one sparseness value, what the randomization
tests permuted, how patches were assigned to the four sizes, whether the
attempt's three assumptions are right, and whether the scan paths and the
responses at the other sizes could be deposited.

The author's points on the protocol: it does not say whether a claim with only
a few of the paper's units, 3 of 47 neurons, is to be tested with a deviation
or blocked, and claims resting on the 1x sample were blocked with the numbers
shown; a claim that depends on a blocked one must be blocked, and the fixation
claim was tested all the same; the criterion asks for significance at every
size, which 3 to 5 neurons cannot reach with the paired test, and the
protocol's general definition of a partial outcome was used; the record has no
place for partial values of blocked claims, which went into the notes and a
notebook cell; the CRCNS page asks for MD5 sums, but the zip cannot be verified
without downloading it, and the published sums were quoted; and nothing covers
file dates that suggest some units postdate the paper, so all cells were kept
and the earlier ones also shown alone.
E
cat > summaries/vinje-2000-01.md <<'E'
The paper's main findings, that stimulating beyond the classical receptive field makes V1 responses sparser and decorrelates pairs of neurons, could not be tested in this data. The deposit holds each neuron's responses to a given movie at one size only, and just three neurons saw a movie confined to the receptive field. One secondary finding held in part: averaging responses within each simulated fixation lowered sparseness for movies near four times the receptive field, from 72.2% to 45.9%. Smaller movies had too few neurons to settle it. The ring, free-viewing and surround-mapping experiments could not be tested either, because their recordings are not in the dataset.
E
wc -w docs/pilot-notes/vinje-2000-01.md summaries/vinje-2000-01.md; grep -n -i 'rather\|—\|\*\*' docs/pilot-notes/vinje-2000-01.md summaries/vinje-2000-01.md; awk 'length>80' docs/pilot-notes/vinje-2000-01.md; git status --short
```

```
1382 docs/pilot-notes/vinje-2000-01.md
 107 summaries/vinje-2000-01.md
1489 total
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
?? docs/pilot-notes/vinje-2000-01.md
?? scripts
?? summaries/vinje-2000-01.md
```

**Agent calls Bash**

```bash
python - <<'E'
p='docs/pilot-notes/vinje-2000-01.md'
s=open(p).read()
for a,b in [("rests on an assumption: that fixations\nare","rests on three assumptions: that fixations\nare"),("stimulus sizes in the frame-based sparseness, the kurtosis,","stimulus sizes in sparseness, the kurtosis,")]:
    assert s.count(a)==1; s=s.replace(a,b)
open(p,'w').write(s)
E
cat docs/pilot-notes/vinje-2000-01.md | head -30; git diff --stat
```

```
# vinje-2000, Vinje et al. 2000

No claim reproduced in full on the dataset, one partially, none not reproduced
and 19 blocked, all 19 for missing data. The partial outcome,
`fixation-average-lowers-sparseness`, rests on three assumptions: that fixations
are the stationary periods of the movies, that sizes go to the nearest of the
paper's four, and that peak latencies can be measured from the movies. Both
verification rounds agreed with all 20 outcomes, and nothing was proposed
after the second, so there was no third round. CRCNS gives the data set no
version, recorded as `unversioned`. The paper, Vinje and Gallant, "Sparse
Coding and Decorrelation in Primary Visual Cortex During Natural Vision"
(Science 287:1273-1276), records 61 single V1 neurons in two awake macaques
while natural vision movies one to four times the diameter of the classical
receptive field (CRF) play, and reports that stimulating the surround raises
the sparseness of single neurons from a mean of 41% to 62%, raises the kurtosis
of the population response from 4.1 to 10.2 and widens the mean separation
angle between pairs of neurons from 51 to 67 degrees. The claims were written
from the version of record; the paper has no supplement and links no code, and
it does not say what its randomization tests permute, how a neuron shown
several movies gets one sparseness value or, for the fixation averages, what n
[... 10 more lines not kept]
```

**Agent**

I wrote the notes and the summary, and changed no other file. Two things in the sources differ from what you described:

- **Dataset entry:** `targets/dandisets.json` has no entry for pvc-4. It is in `targets/crcns.json`, where `catalystneuro` is empty, so the notes leave out the CatalystNeuro sentence.
- **Blocked count:** `author-report.md` opens by saying 20 claims are blocked. The attempt record, the later reports and `readme_row.py` all give 19, so I used 19.

**`docs/pilot-notes/vinje-2000-01.md`**

# vinje-2000, Vinje et al. 2000

No claim reproduced in full on the dataset, one partially, none not reproduced and 19 blocked, all 19 for missing data. The partial outcome, `fixation-average-lowers-sparseness`, rests on three assumptions: that fixations are the stationary periods of the movies, that sizes go to the nearest of the paper's four, and that peak latencies can be measured from the movies. Both verification rounds agreed with all 20 outcomes, and nothing was proposed after the second, so there was no third round. CRCNS gives the data set no version, recorded as `unversioned`. The paper, Vinje and Gallant, "Sparse Coding and Decorrelation in Primary Visual Cortex During Natural Vision" (Science 287:1273-1276), records 61 single V1 neurons in two awake macaques while natural vision movies one to four times the diameter of the classical receptive field (CRF) play, and reports that stimulating the surround raises the sparseness of single neurons from a mean of 41% to 62%, raises the kurtosis of the population response from 4.1 to 10.2 and widens the mean separation angle between pairs of neurons from 51 to 67 degrees. The claims were written from the version of record; the paper has no supplement and links no code, and it does not say what its randomization tests permute, how a neuron shown several movies gets one sparseness value or, for the fixation averages, what n is, what delay applies and where saccade frames go. Every claim that compares stimulus sizes in sparseness, the kurtosis, the modulation of single frames or the separation angle is blocked, as are the ring, free-viewing, grating and compound grating claims and the two on unnamed example neurons. The one tested claim, that averaging responses within each simulated fixation lowers sparseness, holds at 4x: the mean falls from 72.2% to 45.9% (62 to 45% in the paper), in 44 of 44 neurons, p = 0.001 by both permutations, and the decrease is significant there in all 16 readings and in every sample tried. The match to 45% is less secure: 13 of the 16 readings are within tolerance, 7 with 10 or more repeats and none over movies of 5 to 10 s, and the drop is 26.3 points against the paper's 17. At 1x, 2x and 3x sparseness falls in all 3, 5 and 5 neurons but not significantly, and the record counts these samples as no evidence against the paper. Read literally, the criterion is not met even for a partial outcome, as it asks for significance at every size, which the paired test cannot reach with so few neurons; the outcome follows the protocol's definition, an effect that holds only in part. The claim also depends on `fig2-mean-sparseness`, which is blocked, and was tested all the same because it compares two measures of the same responses; both choices are recorded as deviations. Three values at 4x are shown without an outcome: mean sparseness 72.2%, which misses the paper's 62 +- 6.2% under both readings (63.6% with 10 or more repeats), kurtosis 11.6 against 10.2, and a separation angle of 74.2 degrees over 195 pairs against 67 (66.7 with 10 or more repeats). Round 1 found that the tests at 1x to 3x had too little power, that the match at 4x depended on the sample, that the small samples were treated unevenly between claims, that the latency estimate had no significance check and that the grouping of movies by scan path was not validated; in reply the outcome was stated to rest on 4x alone, the sample most like the paper's was added (15 neurons, 67.0 to 42.8%), latencies were compared with time-shifted responses (6 of 44 are no better), and a comparison of the movies at any scale and time offset found no missed pair of sizes. Round 2 found that the role of few repeats was overstated, as it explains the high frame-based sparseness only in the 16 later cells, that the arithmetic argument for a decrease was too general, that one seed was quoted as the result, and that some sentences had no output behind them; these were corrected, and the outcome was marked as resting on an assumption. The author asked the readers no questions. The author's run took about 20 minutes, with the notebook at about 47 s, and 75 s when re-run from a clean environment at the end. Nothing failed in the final run; one scratch script crashed on a typo during development.

In r0217B, the response file for the 50-s mountlake movie holds 25 trials of the 10-s patamonks movie, trials 11 to 35 of its 35 (critical): five are identical to trials of the cell's patamonks file and the other 20 are inferred from their correlations. The stored average is the mean of all 35 trials, so over its first 707 of 3475 frames it is mostly the response to another movie; the attempt left the 25 trials out. The size conditions the paper compares are not deposited (major): each neuron has a given movie at one size only, 3 of 52 neurons have a movie at the CRF size against 47 in the paper, no two neurons share a movie at that size, and 25 recordings are named as size experiments with only one size of each there. The recordings with a ring at the CRF border, during free viewing and with the compound grating are missing too, though CONDITIONS.txt names this paper as one where the data appeared (major). 19 of the 239 recordings listed in the summary files have neither a response nor a stimulus file in the zip, among them the 3.64x clown recording of r0081A, which would have given one neuron a movie at both 1x and a larger size (major). The size label in the response file names (svsizemult1.0 or 4.0) is not defined, and it is 1.0 for stimuli of 1.54 to 4 CRF diameters, so it cannot be the size in CRF diameters (major). The minor findings are that in two files (r0031A bwpasta, r0065A canoe) the first response column is not the mean of the trials beside it, as the readme says it is; that the spikes field, described as the total number of spikes, is the sum of the trial-averaged response; that the data set does not say which cells are the paper's, and 17 of its 52 cells (from r0206B on) have no response file from before October 2000, months after the paper was accepted in December 1999, which suggests later recordings and does not prove them; and that no file says which of the two monkeys a cell came from. In the paper, note 17 counts 6 cells with 4x and 11 with 3x movies, 17 in all, where the main text gives 11 neurons and 17 free-viewing episodes, and the legend of Figure 3 refers to note 21 for the separation angle, which is described in note 22. The questions put to the paper's authors are how the fixation averages were formed (n, the delay and the saccade frames), how a neuron shown several movies got one sparseness value, what the randomization tests permuted, how patches were assigned to the four sizes, whether the attempt's three assumptions are right, and whether the scan paths and the responses at the other sizes could be deposited.

The author's points on the protocol: it does not say whether a claim with only a few of the paper's units, 3 of 47 neurons, is to be tested with a deviation or blocked, and claims resting on the 1x sample were blocked with the numbers shown; a claim that depends on a blocked one must be blocked, and the fixation claim was tested all the same; the criterion asks for significance at every size, which 3 to 5 neurons cannot reach with the paired test, and the protocol's general definition of a partial outcome was used; the record has no place for partial values of blocked claims, which went into the notes and a notebook cell; the CRCNS page asks for MD5 sums, but the zip cannot be verified without downloading it, and the published sums were quoted; and nothing covers file dates that suggest some units postdate the paper, so all cells were kept and the earlier ones also shown alone.

**`summaries/vinje-2000-01.md`**

The paper's main findings, that stimulating beyond the classical receptive field makes V1 responses sparser and decorrelates pairs of neurons, could not be tested in this data. The deposit holds each neuron's responses to a given movie at one size only, and just three neurons saw a movie confined to the receptive field. One secondary finding held in part: averaging responses within each simulated fixation lowered sparseness for movies near four times the receptive field, from 72.2% to 45.9%. Smaller movies had too few neurons to settle it. The ring, free-viewing and surround-mapping experiments could not be tested either, because their recordings are not in the dataset.

## End of run

18 turns, 1 minutes, $0.85 at API prices, result: success.
