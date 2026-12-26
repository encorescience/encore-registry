# bullock-2026 · recorder · run 51940218272

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5 | while read f; do echo "=== $f"; cat "$f"; echo; done; python tools/readme_row.py bullock-2026; ls -la transcripts/bullock-2026 summaries | head -60; wc attempts/bullock-2026-01.yaml claims/bullock-2026.yaml transcripts/bullock-2026/*report.md
```

```
<persisted-output>
Output too large (40.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/376d1e5a-0f2d-46be-974c-43af618e2264/tool-results/b8vbs82g0.txt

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
cat claims/bullock-2026.yaml; grep -n -B12 -A25 '32209947' targets/dandisets.json
```

```
<persisted-output>
Output too large (65.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/376d1e5a-0f2d-46be-974c-43af618e2264/tool-results/brbw9dxxu.txt

Preview (first 2KB):
# Claims for Bullock, Vissani, Bush et al. (2026), "Independent basal ganglia neural populations
# encode speech production and ambient-noise levels", Nature Communications,
# doi:10.1038/s41467-026-77937-8.
#
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
# protocol as stated in docs/protocol.md.
#
# TEXT READ. The version of record, full text from PubMed Central (PMC13710957, JATS XML
# flattened), with the main text, figure legends and Methods. No PDF was supplied, so no figure was
# seen. The Supplementary Information (Supplementary Figs. 1 to 11, Supplementary Tables 1 and 2),
# the Source Data files and the peer review file are cited but were not supplied and were not read.
# Claims on supplementary figures rest on the sentences and p-values the main text prints for them.
# Findings whose numbers are only in the supplement (unit quality in GP against STN, and waveform
# shape of INC against DEC units, Supplementary Fig. 7) have no claim.
#
# CODE READ. github.com/Brain-Modulation-Lab/Paper_Lombard-ambient-noise-GP-STN at commit
[... 12 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/bullock-2026-01.yaml",
 "allow_large": true
}
```

```
1	schema_version: 3
2	id: bullock-2026-01
3	datasets:
4	- archive: figshare
5	  id: '32209947'
6	  version: '1'
7	  doi: 10.6084/m9.figshare.32209947.v1
8	  relation: primary
9	paper: doi:10.1038/s41467-026-77937-8
10	date: 2026-12-26
11	entry: bullock-2026
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 1402 more lines not kept]
```

**Agent calls Bash**

```bash
for f in transcripts/bullock-2026/*report.md; do echo "=== $f"; cat "$f"; echo; done
```

```
<persisted-output>
Output too large (39.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/376d1e5a-0f2d-46be-974c-43af618e2264/tool-results/blqjj3uut.txt

Preview (first 2KB):
=== transcripts/bullock-2026/author-report.md
The attempt on `bullock-2026` is written, locked, checked (0 errors) and run from a clean environment, and the handover is built. Of 52 claims, I tested 22: 11 reproduced, 6 partially reproduced and 5 not reproduced. The other 30 are blocked. Nothing is committed.

## 1. Outcomes

| Claim | Outcome |
|---|---|
| participant-target-link (registry check) | reproduced |
| fig1d-lombard-intensity | reproduced |
| fig1e-lombard-every-participant | reproduced |
| figs1-f0-increase | reproduced (F0 over all voiced speech, not vowels) |
| epoch-durations | reproduced |
| fig1f-warping-aligns-intensity | reproduced |
| fig2b-lfp-positive-only | reproduced |
| fig2d-stn-gp-divergence | reproduced (assumed, seed-sensitive) |
| fig2d-gp-lfp-peaks-later | reproduced (assumed, seed-sensitive) |
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
D=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/376d1e5a-0f2d-46be-974c-43af618e2264/tool-results; head -c 24000 $D/b8vbs82g0.txt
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
[... 316 more lines not kept]
```

**Agent calls Bash**

```bash
D=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/376d1e5a-0f2d-46be-974c-43af618e2264/tool-results; tail -c +24001 $D/b8vbs82g0.txt
```

```
rtial because the CO2 shrimp at 20 min are
not in the deposit. Body size, seawater chemistry, mean depth and ERG amplitude
attenuation are blocked. The transcriptomic claims were tested on the authors'
saved DESeq2 and GSEA objects in `Squid.RData`, not re-run, as R,
clusterProfiler and the authors' AnnotationForge database were not available,
so they show agreement with the authors' saved results; a new cell confirmed
that the saved DESeq2 fits use the deposited counts. `fig4a-pca` gives PC1 35.0%
and PC2 15.0%, but chronic-OA lies within the range of the control samples on
PC2 (reproduced if spread means their SD), `rnaseq-assembly` lacks the mapping
rate, and `optic-lobe-no-ion-regulation` fails on three up-regulated chronic-OA
ion transport terms. The only outside input is the TSA record's sequence count.
Two questions to a reader, on the 36 sets of Figure 4B and the heatmap counts of
Figure 4F to 4H, were answered before round 1 by adding the readings of the
deposited script to the criteria, and both claims moved from partially
reproduced to reproduced. Round 1 found that the GSEA claims were not an
independent recomputation, that the shrimp two-way ANOVA took a copied column as
data, that the fig4a outcome hinged on the undefined spread and that the fig2g
test and its variant were in the wrong order; in reply a batch-coding bug in
reading (b) of fig4a was found and fixed, and three questions went to a reader
in `questions/allen-2026.yaml` (FFT rounding in fig3c, the spread in fig4a and
[... 230 more lines not kept]
```

**Agent calls Bash**

```bash
D=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/376d1e5a-0f2d-46be-974c-43af618e2264/tool-results; head -c 22000 $D/blqjj3uut.txt
```

```
=== transcripts/bullock-2026/author-report.md
The attempt on `bullock-2026` is written, locked, checked (0 errors) and run from a clean environment, and the handover is built. Of 52 claims, I tested 22: 11 reproduced, 6 partially reproduced and 5 not reproduced. The other 30 are blocked. Nothing is committed.

## 1. Outcomes

| Claim | Outcome |
|---|---|
| participant-target-link (registry check) | reproduced |
| fig1d-lombard-intensity | reproduced |
| fig1e-lombard-every-participant | reproduced |
| figs1-f0-increase | reproduced (F0 over all voiced speech, not vowels) |
| epoch-durations | reproduced |
| fig1f-warping-aligns-intensity | reproduced |
| fig2b-lfp-positive-only | reproduced |
| fig2d-stn-gp-divergence | reproduced (assumed, seed-sensitive) |
| fig2d-gp-lfp-peaks-later | reproduced (assumed, seed-sensitive) |
| fig2c-su-stimulus-modulation | reproduced (assumed) |
| fig4e-lfp-encoding-independent | reproduced (the angle, 17 degrees, does not match) |
| fig2d-lfp-speech-activation | partial |
| fig2d-lfp-peak-times | partial (assumed, seed-sensitive) |
[... 228 more lines not kept]
```

**Agent calls Bash**

```bash
D=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/376d1e5a-0f2d-46be-974c-43af618e2264/tool-results; tail -c +22001 $D/blqjj3uut.txt
```

```
p-not-clustered, fig2g-su-clustered, fig2g-stn-su-centroid, fig2g-gp-su-centroid | blocked (data_missing) | There are no coordinates in the deposit. The code repository's file list shows none for these three participants either. |
| figs4-updrs-off-no-correlation, figs4-updrs-medication-no-correlation, figs5-targets-similar-behavior | blocked (data_missing) | With n = 3, only "reproduced" is possible. |
| fig2e-su-peak-times, fig2e-su-peak-no-region-difference, fig3b-su-no-loudness-scaling, fig3d-su-no-group-noise-effect | blocked (data_missing) | There is no GP unit. |
| fig3a-lfp-no-loudness-scaling, figs10-gp-loudness-mid-sentence, fig3c-gp-noise-baseline, fig3c-gp-noise-speech, fig3c-stn-no-noise-effect, figs11-shuffled-labels-no-effect | blocked (data_missing) | p < 0.05 is out of reach with the pairs available. |
| fig3f-su-proportions, fig4-su-encoding-independent | blocked (data_missing) | No multiple of 25% is within tolerance. The smallest Kendall p with 4 units is 0.083. |
| fig3f-su-anticorrelated | blocked (data_missing) | I computed a smallest one-sided Barnard p of 0.0625 with 4 units. |
| fig3e-lfp-independent | blocked (other) | No NOISE site exists under the claim's model, so the table has an empty row. |
| fig2c-su-inc-dec-counts | blocked (data_missing) for "reproduced" | The partial outcome is testable (B5). |
| fig3a-gp-inverted-u | blocked (data_missing) for "reproduced" | The order part is testable, and it fails (B5). |
| noise-coding-more-common-in-units | blocked only through its dependency | It is testable by its own criterion (B5). |
| figs9-su-noise-both-signs | blocked through its dependency | Only one unit is NOISE-modulated, so the test would carry no information. |

## B. Problems

1. **[affects a conclusion] The s2 sliding test is not calibrated** (`sliding`, cells 26 and 38).
   - It treats every 10 ms sample as independent. I ran it on synthetic null sites with 80 trials each.
   - With lag-1 autocorrelation of 0.8, 0.9 and 0.95, 
[... 176 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 25000 claims/bullock-2026.yaml
```

```
# Claims for Bullock, Vissani, Bush et al. (2026), "Independent basal ganglia neural populations
# encode speech production and ambient-noise levels", Nature Communications,
# doi:10.1038/s41467-026-77937-8.
#
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
# protocol as stated in docs/protocol.md.
#
# TEXT READ. The version of record, full text from PubMed Central (PMC13710957, JATS XML
# flattened), with the main text, figure legends and Methods. No PDF was supplied, so no figure was
# seen. The Supplementary Information (Supplementary Figs. 1 to 11, Supplementary Tables 1 and 2),
# the Source Data files and the peer review file are cited but were not supplied and were not read.
# Claims on supplementary figures rest on the sentences and p-values the main text prints for them.
# Findings whose numbers are only in the supplement (unit quality in GP against STN, and waveform
# shape of INC against DEC units, Supplementary Fig. 7) have no claim.
#
# CODE READ. github.com/Brain-Modulation-Lab/Paper_Lombard-ambient-noise-GP-STN at commit
# 5172e0b5b8eff14d8dfb3c2a7d528e1679ef6320. It holds preprocessing and figure scripts. Those used
# below are "A04v5" (20230524-subctx-lfp-group-PLB/A04v5_analyze_all_trials_bandpower_table.R, for
# LFP and units), "A06" (A06_dpca.m in the same folder) and "B01"
# (20210922-beh-lombard-effect-PLB/B01_group_analyze.R). Its README says sections of A04v5 "must be
[... 366 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +25001 claims/bullock-2026.yaml | head -c 28000
```

```
races of INC sites, averaged over trials within a channel. At each time point the
    GP minus STN difference is bootstrapped. The readings are (a) the Methods, one GP and one STN
    channel mean drawn per sample, and (b) A04v5, the difference of means over channels resampled with
    replacement (100 draws). The locking event is STIMULUS offset in the Methods and SPEECH onset in
    the legend; the first is used and the second is a variant. A04v5 takes task-active sites.
    Reproduced when, under one reading, STN exceeds GP with the 95% interval excluding 0 for most time
    points from 0 to 1 s after stimulus offset, starting within 0.25 s of it; partially reproduced
    when the difference is significant for part of that second only.
- id: fig2d-lfp-peak-times
  statement: Broadband gamma activity peaked after speech onset in both nuclei, at 0.85 s in STN and 1.3
    s in GP.
  source: Results, STN and GP are modulated by speech production, paragraph 5; Figure 2D, bottom right
  quote: both STN (95% CI [0.58, 1.13] s, mean 0.85 s) and GP (95% CI [1.18, 1.54] s, mean 1.3 s) peaked
    after speech onset
  data: with_labels
  depends_on:
  - participant-target-link
  - fig3e-lfp-proportions
  statistics:
  - about: STN time of peak from speech onset
[... 516 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
def w(o):
    if isinstance(o,dict):
        if any('32209947' in str(v) for v in o.values() if not isinstance(v,(dict,list))): print(json.dumps(o,indent=1)[:5000])
        for k,v in o.items():
            if '32209947' in k: print(k,json.dumps(v,indent=1)[:5000])
            w(v)
    elif isinstance(o,list):
        for v in o: w(v)
w(d)
E
ls summaries | tail -5; for f in $(ls -t summaries/*.md | head -3); do cat $f; echo; done
```

```
zhong-2026-01.md
zhu-2022-01.md
zhu-2023-02.md
zhuang-2025-01.md
zynudheen-2026-01.md
The paper's main findings on striatal neurons held up in this data: on-state dSPNs were more excitable and iSPNs less, at the soma and in dendrites, with M1 receptors and CDGI behind the iSPN dendritic change. Elevated off-state acetylcholine release, the cortical synaptic changes and reduced dyskinesia after iSPN M1 receptor deletion also reproduced. The SCH 23390 reversal in dSPN dendrites held only with one incompletely deposited cell left out (P = 0.027, 0.066 with it). Spine density could not be tested, because the counts used manual steps the paper does not describe. Dyskinesia in CDGI knockouts could not be tested, as the deposited scores differ from the paper's.

Most of the paper's main findings held up in this data: each protocol's cells form a continuum with driver lines in biased regions, Pvalb cells need the most ramp current and Vip and Sncg the least, Vip and Cck cells have the highest brief-pulse gain, and driver-line structure aligns across protocols above a shuffle null. The long-pulse geometry did not match: its variance and loadings differ, and Sncg, not Vip, sits lowest on PC2. The paper does not say which sweeps form the long-pulse set, and these outcomes turn on that choice. A later check traced part of the long-pulse and ramp mismatches to this attempt's code, which read the zero-filled ends of truncated sweeps as spikes.

Most of the behavioural findings held up, the firing findings could not be tested, and one correlation did not reproduce. Pramipexole and A77636 shifted parkinsonian mice toward smaller immediate rewards, and the chemogenetic shift held, though the K rise with hM4Di inhibition did not. Pramipexole lowered A and AUC, but the rise in K was not significant. The link between A and residual DMS dopamine did not reproduce (r = 0.32 against 0.51), and only 24 of the paper's 28 mice could be matched. All 14 dMSN and iMSN firing findings are untest
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +53001 claims/bullock-2026.yaml; echo ======; grep -n -c 32209947 targets/dandisets.json; grep -rln 32209947 targets; grep -n -m8 -i 'figshare' targets/dandisets.json | cut -c1-300; head -c 1500 targets/dandisets.json; cat summaries/README.md; grep -n catalystneuro -r docs/*.md tools/*.py | head
```

```
e: 35.6
    tolerance: 3.56
    unit: percent
  criterion: dPCA (github.com/machenslab/dPCA) on all regions and participants as a pseudo-population,
    LFP and units apart. Input is warped, drift-corrected activity in 100 time bins from -1 to 5.3 s,
    as channel by condition (QUIET, NOISE) by time by trial (Methods, Demixing PCA; A04v5 builds it).
    Two marginalizations, condition with its interaction with time, and time; 10 components; sites need 5
    trials per condition; at most 40 trials per condition (A06, A04v5). Lambda is chosen by the toolbox's
    cross-validation from 1e-7 to 1e2; the paper found 6.95e-5 for units and 0.0483 for LFP, and a run
    with those values is a variant. Drift removal, both readings; the code's joint fit is what A06
    loads. Reproduced when, under one reading, the top component is condition-independent in both and
    both percentages are within tolerance; partially reproduced when only the ranking holds.
- id: fig4-secondary-components
  statement: The second and third condition-independent components explained little variance in LFP (3.0% and
    2.1%) and more in single units (10.4% and 4.6%).
  source: Results, Population analysis demixes and decodes, paragraph 4; Figure 4A and 4F
  quote: the second and third condition-independent components accounted for little variance (3.0% and
    2.1%) ... SU-FR responses, in contrast, relied more on the second and third condition-independent
    time course to account for variability in responses (at 10.4% and 4.6% variance, respectively)
  depends_on:
[... 264 more lines not kept]
```

**Agent calls Bash**

```bash
grep -ln "converted by CatalystNeuro" docs/pilot-notes/*.md | wc -l; head -c 900 docs/pilot-notes/knierim-2000-02.md; for x in adams-2017 aimon-2019 allen-2026 alonso-2020 bech-2026 bouabid-2026; do echo "== $x"; cat summaries/$x-01.md; done; grep -l -i figshare attempts/*.yaml | head -4
```

```
87
# 001754 again, on the fixed draft (2026-10-15)

The first repeat attempt, under the rules added for it (docs/agents/author-again.md).
The conversion was redone (`mcnaughton2000-to-nwb` at commit `7346882`) and
the draft re-uploaded on 2026-10-14, and the attempt pins `draft`. Three
claims reproduced, one not reproduced and three blocked, against two, two
and three before; both rounds agreed with every outcome and nothing was
proposed, so there was no third round.

The one change of outcome, `fd4-abnormal-selectivity` from not reproduced to
reproduced (one-sided p 0.024 against 0.055), comes from the data, not the
analysis: the draft drops every copy of each group of identical rate maps,
which removes three near-empty Rat2 maps the first attempt counted, and a
notebook cell runs the same test on the earlier maps to show it. Dropping
every copy instead of keeping one also removed six maps== adams-2017
The paper's main finding, near-perfect detection of early Parkinson's disease from keystroke timing, did not hold up in this data. On the 53 Tappy participants the classifier was at chance with pre-processing kept inside the cross-validation folds, and its best accuracy, 83%, came only when test participants entered the fitting; the paper does not say how it evaluated the model. On the neuroQWERTY test set no reading came near the reported AUC of 0.97, though the paper's subset could not be formed without medication records. The cohort counts reproduced, and the tests on predicted probabilities matched only because they group participants by those predictions. Minor claims on latency features, LDA, weighting and short typing samples did not reproduce.
== aimon-2019
Of the paper's main findings, the correlation of global brain activity with walking and the components that track turning, with inverted V components leading claw-like ones, held up in this data. The turning results take the component shapes from colours in the authors' code, and the lead rests on 2 of the
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json
d=json.load(open('targets/figshare.json'))
print([json.dumps(t)[:1500] for t in d['targets'] if '32209947' in json.dumps(t)])
E
cat > docs/pilot-notes/bullock-2026-01.md <<'E'
# bullock-2026, Bullock et al. 2026

Eight claims reproduced on the dataset, five partially, ten not reproduced and
28 blocked, 27 for missing data and one, `fig3e-lfp-independent`, because no LFP
site is noise-modulated and its test is not defined; the link claim
`participant-target-link`, which the author added, that each participant's DBS
target can be taken from the subject table in the paper's code repository, is
counted apart and reproduced. Six outcomes rest on an assumption, five of them on
what one observation of the sliding-window test is, with the channel model or
the test that types the units also assumed in four of these, and
`fig4-secondary-components` on the number of cross-validation repetitions. The
first verification round agreed with 46 of the 52 outcomes; the author changed
the other six, five to not reproduced and `fig2d-gp-lfp-peaks-later` to partially
reproduced, going further than the verifier on `fig2c-su-stimulus-modulation`,
which it gave as partially reproduced. The second round agreed with all 52, and
nothing was proposed after it, so there was no third round. It pins version 1,
the only version. The paper, Bullock, Vissani, Bush et al., "Independent basal
ganglia neural populations encode speech production and ambient-noise levels"
(Nature Communications, doi:10.1038/s41467-026-77937-8), records LFP broadband
gamma activity and single units in the STN or GP of 23 patients who repeat
sentences aloud in quiet or in multitalker babble during DBS surgery, and
reports that they speak louder in noise, that both nuclei are active in speech
with GP peaking later, that noise raises gamma activity in GP only, that speech
and noise modulate separate populations, with noise coding more common in units
(31% against 10% of LFP sites), and that noise can be decoded from units at 77%.
The claims were written from the version of record without its supplement,
Source Data files or figures, and the paper's code was read. The behavioural
claims that could be tested reproduce, on three participants: voice intensity
(p = 0.0138), F0 (p = 0.0179, over all voiced speech and not vowels), the epoch
durations and the effect of time warping. Task-active LFP sites show no
decreases, and gamma activity over the 10 site-runs is raised in the middle
(p = 0.017) and last third (p = 0.030) of speech but not before it (p = 0.61), a
partial outcome. STN exceeds GP in 15 of 20 bins after stimulus offset, but the GP
side is one contact of one participant in two runs; the peaks fall at 0.38 s in
STN and 0.77 s in GP against 0.85 and 1.3 s, and the interval of their difference
(0.39 s) includes 0. No LFP site is noise-modulated against the paper's 10%, noise
decoding from the four units is 52.5%, and the first noise component explains
15.1% of the variance in LFP and 4.7% in units, the reverse of the paper's order.
`fig4e-lfp-encoding-independent` meets its criterion (p = 0.073), but the record
says that with 10 sites this does not show independence. The record says of
several of these outcomes that they say little about the paper's cohort. The
effects of noise in GP and STN, the spatial clustering, every comparison that
needs a GP unit and the shares of modulated units are blocked. Round 1 found that
the published code's sliding-window test, which treats every 10 ms sample as
independent, is not calibrated, that the peak-time bootstrap drew 20 sites from
two or three, that the dPCA lambda changed with the seed and that the blocking
rule was applied unevenly; in reply the false alarm rate was measured on the data
with the response removed (41% of LFP sites and 69% of units typed as
responding), one mean per trial was adopted except where STN is compared with GP,
the lambda search was raised to 2000 repetitions, and two blocked claims were
tested. Round 2 found that the choice of the t-test over the bootstrap for typing
units was not stated as an assumption and that decoding at the paper's lambda was
recorded but had not been run; the first was added and the second run, with no
change of outcome. The notebook ran in 57 s at first, and the final entry run took
344 s. No analysis failed in the author's final run; the first `entry.yaml` was
malformed and was regenerated, and 503 errors from the paper's code host in the
first revision led to retries in the helper.

The item holds 3 of the paper's 23 participants (1 of 11 GP, 2 of 12 STN), 10 LFP
site-runs of 100 and 4 usable units of 58, with no electrode coordinates, vowel
timing, formants, respiration, raw LFP or audio recording, and its description
says 3 subjects without saying that this is a part of the paper's data; 27 of 51
findings cannot be tested for want of data (major). The deposit the paper names
(DABI U01NS117836) gives an anonymous request an empty page. Both unit columns of
DM1015's firing-rate file hold no value in any of 72000 rows; the file is run 2
and the columns are named run03, so the units appear to belong to run 3, whose
rates are not deposited, and as they are the only GP units no finding on GP units
can be tested (major). No file, column or description says whether a participant's
contacts and units are in STN or GP, which can be learned only from the code
repository (major). In the firing-rate files the zero of time_t0 is 25 to 45 ms
after the annotated stimulus onset and varies between trials, while in the LFP
files it is at the onset (minor). No column has a description, and each table is a
stack of overlapping windows around stimulus onsets, so 1695 to 3377 rows of each
file repeat a run, trial and time, and 11042 to 41924 rows of each belong to a
neighbouring trial (minor). The clock of DM1037's neural signals could not be
confirmed. The paper's published code differs from its Methods: it searches
dPCA's lambda from 1e-4 to 10, which does not contain the 6.95e-5 reported for
units, and sets 500 permutations where the Methods say 1000. Four questions are
put to the paper's authors: whether one observation of the sliding-window t-test
is a trial's window mean or a 10 ms sample, whether a site was called significant
by its coefficient or by its F-statistic, how many channels went into a bootstrap
sample for the peak times, and whether units were typed by the t-test or by the
bootstrap.

The author's points on the protocol: it has no rule for samples too small to give
more than one answer, and such claims were blocked; "reproduced under any
reading" conflicts with adopting the best-supported reading; a criterion can be
met on almost no data, and the weakness was put in the notes; some criteria name
no partial outcome; `seed_sensitive` does not cover a seed under which the test
cannot run; authors may add only link claims, yet `data: with_labels` and
`depends_on` must then go on existing claims, and both were added to 21 claims; it
is unclear whether a restricted archive counts as public, and DABI was treated as
not public; and a claim that depends on a blocked claim is blocked even when part
of it could be shown.
E
cat > summaries/bullock-2026-01.md <<'E'
The paper's behavioural effect held up in this data, but most of its main neural findings did not reproduce or could not be tested, as only 3 of its 23 participants are deposited. Participants spoke louder in ambient noise. LFP broadband gamma activity rose during speech but not clearly before it, and its later peak in GP than in STN held only in part. Decoding of noise from single units (52.5% against 77%) and a stronger, stable noise signal in units did not reproduce, a weak test with so few units. The noise effect in GP, the separate speech and noise populations and the spatial clustering of speech-active units could not be tested, for lack of participants, GP units and electrode coordinates.
E
wc -w summaries/bullock-2026-01.md; grep -nE -i 'rather|—|\*\*' docs/pilot-notes/bullock-2026-01.md summaries/bullock-2026-01.md; awk 'length>84' docs/pilot-notes/bullock-2026-01.md; git status --short
```

```
['{"id": "32209947", "name": "Independent Basal Ganglia Neural Populations Encode Speech Production and Ambient Noise Levels", "url": "https://springernature.figshare.com/articles/dataset/Independent_Basal_Ganglia_Neural_Populations_Encode_Speech_Production_and_Ambient_Noise_Levels/32209947", "doi": "10.6084/m9.figshare.32209947.v1", "published_version": "1", "versions": 1, "item_type": "dataset", "published": "2026-10-27", "license": "https://creativecommons.org/licenses/by/4.0/", "asset_count": 6, "size_gb": 0.066, "data_standards": ["parquet"], "files": [{"path": "sub-DM1015_ses-intraop_task-lombard_tlock-audio-on_TFR.parquet", "size": 26057745, "file_id": 64358970, "md5": "eafed8a38e1fe0f9c932c3b80308eb45"}, {"path": "sub-DM1033_ses-intraop_task-lombard_tlock-audio-on_TFR.parquet", "size": 17249057, "file_id": 64358973, "md5": "31a3c26a8c13cb229917bfe98c0b663f"}, {"path": "sub-DM1037_ses-intraop_task-lombard_tlock-audio-on_TFR.parquet", "size": 17734014, "file_id": 64358976, "md5": "93db8e521aeea7e74b05efd9281d96a7"}, {"path": "sub-DM1033_ses-intraop_task-lombard_run-3_tlock-stimulus_FR.parquet", "size": 1849981, "file_id": 64358997, "md5": "09bbeb832d2970494cdfe563a30db419"}, {"path": "sub-DM1015_ses-intraop_task-lombard_run-2_tlock-stimulus_FR.parquet", "size": 1402204, "file_id": 64359000, "md5": "73c72157105d9775f87ff258c988f396"}, {"path": "sub-DM1037_ses-intraop_task-lombard_run-1_tlock-stimulus_FR.parquet", "size": 1700776, "file_id": 64359003, "md5": "f59467a8bae530']
122 summaries/bullock-2026-01.md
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
?? docs/pilot-notes/bullock-2026-01.md
?? scripts
?? summaries/bullock-2026-01.md
```

**Agent calls Bash**

```bash
cat > summaries/bullock-2026-01.md <<'E'
The paper's behavioural effect held up in this data, but most of its main neural findings did not reproduce or could not be tested, as only 3 of its 23 participants are deposited. Participants spoke louder in ambient noise. LFP broadband gamma activity rose during speech but not clearly before it, and its later peak in GP than in STN held only in part. Decoding of noise from single units (52.5% against 77%) and a stronger, stable noise signal in units did not reproduce, a weak test with so few units. The noise effect in GP, separate speech and noise populations and spatial clustering of speech-active units could not be tested, lacking participants, GP units and electrode coordinates.
E
wc -w summaries/bullock-2026-01.md; ls -la scripts | head -3; cat docs/pilot-notes/bullock-2026-01.md
```

```
118 summaries/bullock-2026-01.md
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 26 11:19 scripts
# bullock-2026, Bullock et al. 2026

Eight claims reproduced on the dataset, five partially, ten not reproduced and
28 blocked, 27 for missing data and one, `fig3e-lfp-independent`, because no LFP
site is noise-modulated and its test is not defined; the link claim
`participant-target-link`, which the author added, that each participant's DBS
target can be taken from the subject table in the paper's code repository, is
counted apart and reproduced. Six outcomes rest on an assumption, five of them on
what one observation of the sliding-window test is, with the channel model or
the test that types the units also assumed in four of these, and
`fig4-secondary-components` on the number of cross-validation repetitions. The
first verification round agreed with 46 of the 52 outcomes; the author changed
the other six, five to not reproduced and `fig2d-gp-lfp-peaks-later` to partially
reproduced, going further than the verifier on `fig2c-su-stimulus-modulation`,
which it gave as partially reproduced. The second round agreed with all 52, and
nothing was proposed after it, so there was no third round. It pins version 1,
the only version. The paper, Bullock, Vissani, Bush et al., "Independent basal
ganglia neural populations encode speech production and ambient-noise levels"
[... 76 more lines not kept]
```

**Agent**

I've written both files and changed nothing else. This dataset has no entry in `targets/dandisets.json`, only in `targets/figshare.json`, and that entry shows no CatalystNeuro conversion in what I saw of it. The notes therefore leave out the conversion sentence.

`docs/pilot-notes/bullock-2026-01.md`:

# bullock-2026, Bullock et al. 2026

Eight claims reproduced on the dataset, five partially, ten not reproduced and 28 blocked, 27 for missing data and one, `fig3e-lfp-independent`, because no LFP site is noise-modulated and its test is not defined; the link claim `participant-target-link`, which the author added, that each participant's DBS target can be taken from the subject table in the paper's code repository, is counted apart and reproduced. Six outcomes rest on an assumption, five of them on what one observation of the sliding-window test is, with the channel model or the test that types the units also assumed in four of these, and `fig4-secondary-components` on the number of cross-validation repetitions. The first verification round agreed with 46 of the 52 outcomes; the author changed the other six, five to not reproduced and `fig2d-gp-lfp-peaks-later` to partially reproduced, going further than the verifier on `fig2c-su-stimulus-modulation`, which it gave as partially reproduced. The second round agreed with all 52, and nothing was proposed after it, so there was no third round. It pins version 1, the only version. The paper, Bullock, Vissani, Bush et al., "Independent basal ganglia neural populations encode speech production and ambient-noise levels" (Nature Communications, doi:10.1038/s41467-026-77937-8), records LFP broadband gamma activity and single units in the STN or GP of 23 patients who repeat sentences aloud in quiet or in multitalker babble during DBS surgery, and reports that they speak louder in noise, that both nuclei are active in speech with GP peaking later, that noise raises gamma activity in GP only, that speech and noise modulate separate populations, with noise coding more common in units (31% against 10% of LFP sites), and that noise can be decoded from units at 77%. The claims were written from the version of record without its supplement, Source Data files or figures, and the paper's code was read. The behavioural claims that could be tested reproduce, on three participants: voice intensity (p = 0.0138), F0 (p = 0.0179, over all voiced speech and not vowels), the epoch durations and the effect of time warping. Task-active LFP sites show no decreases, and gamma activity over the 10 site-runs is raised in the middle (p = 0.017) and last third (p = 0.030) of speech but not before it (p = 0.61), a partial outcome. STN exceeds GP in 15 of 20 bins after stimulus offset, but the GP side is one contact of one participant in two runs; the peaks fall at 0.38 s in STN and 0.77 s in GP against 0.85 and 1.3 s, and the interval of their difference (0.39 s) includes 0. No LFP site is noise-modulated against the paper's 10%, noise decoding from the four units is 52.5%, and the first noise component explains 15.1% of the variance in LFP and 4.7% in units, the reverse of the paper's order. `fig4e-lfp-encoding-independent` meets its criterion (p = 0.073), but the record says that with 10 sites this does not show independence. The record says of several of these outcomes that they say little about the paper's cohort. The effects of noise in GP and STN, the spatial clustering, every comparison that needs a GP unit and the shares of modulated units are blocked. Round 1 found that the published code's sliding-window test, which treats every 10 ms sample as independent, is not calibrated, that the peak-time bootstrap drew 20 sites from two or three, that the dPCA lambda changed with the seed and that the blocking rule was applied unevenly; in reply the false alarm rate was measured on the data with the response removed (41% of LFP sites and 69% of units typed as responding), one mean per trial was adopted except where STN is compared with GP, the lambda search was raised to 2000 repetitions, and two blocked claims were tested. Round 2 found that the choice of the t-test over the bootstrap for typing units was not stated as an assumption and that decoding at the paper's lambda was recorded but had not been run; the first was added and the second run, with no change of outcome. The notebook ran in 57 s at first, and the final entry run took 344 s. No analysis failed in the author's final run; the first `entry.yaml` was malformed and was regenerated, and 503 errors from the paper's code host in the first revision led to retries in the helper.

The item holds 3 of the paper's 23 participants (1 of 11 GP, 2 of 12 STN), 10 LFP site-runs of 100 and 4 usable units of 58, with no electrode coordinates, vowel timing, formants, respiration, raw LFP or audio recording, and its description says 3 subjects without saying that this is a part of the paper's data; 27 of 51 findings cannot be tested for want of data (major). The deposit the paper names (DABI U01NS117836) gives an anonymous request an empty page. Both unit columns of DM1015's firing-rate file hold no value in any of 72000 rows; the file is run 2 and the columns are named run03, so the units appear to belong to run 3, whose rates are not deposited, and as they are the only GP units no finding on GP units can be tested (major). No file, column or description says whether a participant's contacts and units are in STN or GP, which can be learned only from the code repository (major). In the firing-rate files the zero of time_t0 is 25 to 45 ms after the annotated stimulus onset and varies between trials, while in the LFP files it is at the onset (minor). No column has a description, and each table is a stack of overlapping windows around stimulus onsets, so 1695 to 3377 rows of each file repeat a run, trial and time, and 11042 to 41924 rows of each belong to a neighbouring trial (minor). The clock of DM1037's neural signals could not be confirmed. The paper's published code differs from its Methods: it searches dPCA's lambda from 1e-4 to 10, which does not contain the 6.95e-5 reported for units, and sets 500 permutations where the Methods say 1000. Four questions are put to the paper's authors: whether one observation of the sliding-window t-test is a trial's window mean or a 10 ms sample, whether a site was called significant by its coefficient or by its F-statistic, how many channels went into a bootstrap sample for the peak times, and whether units were typed by the t-test or by the bootstrap.

The author's points on the protocol: it has no rule for samples too small to give more than one answer, and such claims were blocked; "reproduced under any reading" conflicts with adopting the best-supported reading; a criterion can be met on almost no data, and the weakness was put in the notes; some criteria name no partial outcome; `seed_sensitive` does not cover a seed under which the test cannot run; authors may add only link claims, yet `data: with_labels` and `depends_on` must then go on existing claims, and both were added to 21 claims; it is unclear whether a restricted archive counts as public, and DABI was treated as not public; and a claim that depends on a blocked claim is blocked even when part of it could be shown.

`summaries/bullock-2026-01.md`:

The paper's behavioural effect held up in this data, but most of its main neural findings did not reproduce or could not be tested, as only 3 of its 23 participants are deposited. Participants spoke louder in ambient noise. LFP broadband gamma activity rose during speech but not clearly before it, and its later peak in GP than in STN held only in part. Decoding of noise from single units (52.5% against 77%) and a stronger, stable noise signal in units did not reproduce, a weak test with so few units. The noise effect in GP, separate speech and noise populations and spatial clustering of speech-active units could not be tested, lacking participants, GP units and electrode coordinates.

## End of run

16 turns, 1 minutes, $1.25 at API prices, result: success.
