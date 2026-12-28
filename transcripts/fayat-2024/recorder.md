# fayat-2024 · recorder · run 51117261428

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5 | while read f; do echo "== $f"; cat "$f"; done; python tools/readme_row.py fayat-2024; ls -la transcripts/fayat-2024 summaries | head -60; wc attempts/fayat-2024-01.yaml claims/fayat-2024.yaml transcripts/fayat-2024/*.md; grep -n -B12 -A25 '8ATR-V87' targets/dandisets.json
```

**Agent calls Bash**

```bash
cat claims/fayat-2024.yaml
```

**Agent calls Bash**

```bash
cat transcripts/fayat-2024/author-report.md
```

```
<persisted-output>
Output too large (41.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/21a9af90-b4ea-4bc1-a7f6-23bb2edab0f8/tool-results/bpvecscck.txt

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
The attempt on `fayat-2024` is finished. Of the 56 claims, 30 reproduced, 6 partially reproduced, 1 did not reproduce and 19 are blocked. All four notebooks passed in the clean environment, the check gives 0 errors, and the handover package is in `executed/fayat-2024/handover/`. I have not committed anything or verified my own work.

## 1. Outcomes

A = rests on a stated assumption. S = the result changes with the random seed.

| Claim | Outcome | Main result |
|---|---|---|
| cluster-identity-link | reproduced | ids and all 240 features match the code release |
| segmentation-durations | reproduced, A | 44 727 segments, median 373 ms |
| pca-30-components | reproduced, A | 30 |
| gmm-48-clusters | reproduced | best at 50; other seeds 48 to 52 |
| outlier-segments-share | reproduced | 1.70% of segments, 3.69% of time |
| fig1c-outliers-wet-dog-shakes | partial, A | shakes largest at 67.6%; other classes 21.0% and 11.4% |
| sparse-clusters-share | reproduced | 2.06%, 0.99% |
| s2-cpd-beats-fixed-windows | reproduced, A | the paper's removal counts (3 222 windows, 908 segments) match |
| s3-gaussian-kernel-isolates-shakes | partial, A | depends on how accuracy is measured |
| s2c-parallel-cpd-equivalent | reproduced | Rand index at least 0.996 from 5 min |
| fig1d-category-shares | reproduced | 17.98, 35.65, 18.95, 22.65% |
| fig2a-rapid-rotation-clusters | reproduced, A | 18 clusters, 179 ms |
[... 101 more lines not kept]
```

```
<persisted-output>
Output too large (79.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/21a9af90-b4ea-4bc1-a7f6-23bb2edab0f8/tool-results/brzw0uedl.txt

Preview (first 2KB):
# Claims for Fayat, Sarraudy, Lena, Popa, Latouche & Dugue, "DISSeCT", on EBRAINS 8ATR-V87.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-22,
# protocol as stated in docs/protocol.md.
#
# Text read: the version of record (PLoS Biol 23(10) e3003431, 9 October 2025), which is what the
# stored text and PDF of doi:10.1101/2024.09.20.613901 hold although their header says preprint;
# its title differs from the preprint's. Main text, Methods, S1 Text (supporting methods) and S1 to
# S6 Tables read in full. Figures 1 to 8 were read in the PDF. S1 to S14 Figs were not
# supplied; their legends, in the main text, were read. S1 and S2 Data (csv behind Figs 3E and
# 7C to 7E) were not supplied either.
#
# Code read: github.com/rfayat/DISSeCT v0.0.1, commit 0503c3f (Zenodo 17077913). It holds the
# Kalman filter, change-point detection, feature extraction, outlier rule, PCA, the final mixture
# model, the UMAP embedding and plotting helpers. It has no code for the model selection grids, the
# sniffing score, the hidden Markov model, Keypoint-MoSeq, the mouse analysis or the statistics of
# Figs 2 to 8. Notebook sources were read without their outputs. Its data_example folder
[... 13 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/fayat-2024-01.yaml"
}
```

```
1	schema_version: 3
2	id: fayat-2024-01
3	datasets:
4	  - archive: ebrains
5	    id: 8ATR-V87
6	    version: v1
7	    doi: 10.25493/8ATR-V87
8	    relation: primary
9	paper: doi:10.1101/2024.09.20.613901
10	date: '2026-12-22'
11	entry: fayat-2024
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 1467 more lines not kept]
```

**Agent calls Bash**

```bash
F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/21a9af90-b4ea-4bc1-a7f6-23bb2edab0f8/tool-results/bpvecscck.txt; wc $F; head -c 24000 $F
```

```
587  6899 42089 /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/21a9af90-b4ea-4bc1-a7f6-23bb2edab0f8/tool-results/bpvecscck.txt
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
detection of early Parkinson's Disease using multiple characteristics of
finger movement while typing" (PLoS ONE 12(11):e0188226), computes 27 hold
time and latency features from keystrokes that 217 people with and without
[... 314 more lines not kept]
```

**Agent calls Bash**

```bash
F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/21a9af90-b4ea-4bc1-a7f6-23bb2edab0f8/tool-results/bpvecscck.txt; tail -c +24001 $F
```

**Agent calls Bash**

```bash
head -c 27000 claims/fayat-2024.yaml
```

```
ecause the CO2 shrimp at 20 min are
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
[... 235 more lines not kept]
```

```
# Claims for Fayat, Sarraudy, Lena, Popa, Latouche & Dugue, "DISSeCT", on EBRAINS 8ATR-V87.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-22,
# protocol as stated in docs/protocol.md.
#
# Text read: the version of record (PLoS Biol 23(10) e3003431, 9 October 2025), which is what the
# stored text and PDF of doi:10.1101/2024.09.20.613901 hold although their header says preprint;
# its title differs from the preprint's. Main text, Methods, S1 Text (supporting methods) and S1 to
# S6 Tables read in full. Figures 1 to 8 were read in the PDF. S1 to S14 Figs were not
# supplied; their legends, in the main text, were read. S1 and S2 Data (csv behind Figs 3E and
# 7C to 7E) were not supplied either.
#
# Code read: github.com/rfayat/DISSeCT v0.0.1, commit 0503c3f (Zenodo 17077913). It holds the
# Kalman filter, change-point detection, feature extraction, outlier rule, PCA, the final mixture
# model, the UMAP embedding and plotting helpers. It has no code for the model selection grids, the
# sniffing score, the hidden Markov model, Keypoint-MoSeq, the mouse analysis or the statistics of
# Figs 2 to 8. Notebook sources were read without their outputs. Its data_example folder
# (example recordings, features, summary table) was not opened. INSpECT (Zenodo 17077911), the
# labeling interface, was not read.
#
# When these criteria were written the reader had not looked at the dataset's files.
[... 415 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import yaml
c=yaml.safe_load(open('claims/fayat-2024.yaml'))
for k in c['claims']: print(k.get('id'),'|',k.get('source') or k.get('location') or k.get('where'),'|',str(k.get('statement') or k.get('claim') or k.get('text'))[:330])
E
ls transcripts/fayat-2024; wc transcripts/fayat-2024/*.md; ls summaries | tail -5; git log --diff-filter=A --name-only --format= -- summaries | head -3 | xargs tail -n +1
```

```
cluster-identity-link | S6 Table; Fig 1C; code (DISSeCT v0.0.1), notebooks 02_features and 03_clustering and data_example | The segments and the 48 clusters computed from the dataset's rat recordings are those of the paper, so that the cluster numbers and behavioral categories of Fig 1C and S6 Table can be given to them.
segmentation-durations | Results, Pipeline architecture, paragraph 2; Methods, Change-point detection | Change-point detection parses 8 h 38 min of rat IMU recordings at 300 Hz into 44 322 segments with a median duration of 377 ms, a mean of 701 ms and quartiles of 203 and 820 ms.
pca-30-components | Results, Pipeline architecture, paragraph 3; S4A Fig | Cross-validation gives 30 principal components as the best dimension for the 240 standardized segment features.
gmm-48-clusters | Results, Pipeline architecture, paragraph 3; Methods, Gaussian mixture model clustering; S4B Fig | The Bayesian information criterion selects a Gaussian mixture of 48 components with full covariance matrices for the rat segments.
outlier-segments-share | Methods, Segment clustering, Outlier removal | Outlier removal excludes 1.7% of the rat segments, 3.7% of the recording time.
fig1c-outliers-wet-dog-shakes | Methods, Segment clustering, Outlier removal; Fig 1C, rightmost bar; Results, Comparison with video-based behavioral analysis, paragraph 4 | The outlier segments are long immobility (17%), vigorous movements (21%) and, for the most part, wet dog shakes.
sparse-clusters-share | Methods, Segment clustering, Sparse clusters; S7A Fig | The three clusters with the most dispersed mixture components hold 2.1% of the segments and 1.0% of the recording time.
s2-cpd-beats-fixed-windows | Results, Pipeline architecture, paragraph 4; S2D and S2E Fig | With immobility removed, mixture models explain segments from change-point detection better than fixed 700 ms windows; with immobility kept, the fixed windows have the higher log-likelihood.
s3-gaussian-kernel-isolates-shakes | Res
[... 91 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/fayat-2024; cat author-revise-1-report.md author-revise-2-report.md verifier-1-report.md; cd ../..; grep -n -i -B12 -A25 '8atr' targets/dandisets.json | head -80; cat docs/pilot-notes/README.md 2>/dev/null | head -40
```

```
The round 1 revision of `fayat-2024-01` is done: two outcomes changed, and two disagreements with the verifier are kept and recorded. The entry ran from a clean environment with all four notebooks passing, and `tools/entry.py check` gives 0 errors. The record now has 29 claims reproduced, 6 partially reproduced, 2 not reproduced and 19 blocked.

## Outcomes changed
- **`fig5c-body-licking-4hz`:** partially reproduced to not reproduced. The main peak of anG,x is at 7.85 Hz, so neither part of the criterion holds.
- **`kpms-misses-fine-motifs`:** reproduced to partially reproduced. No syllable isolates scratching, hindpaw licking or shakes, apart from two with 30 and 10 frames. Body licking and facial grooming are only partly separated (overlap 0.50).

## Disagreements kept
The verifier would call both of these partially reproduced:
- **`fig6a-hmm-16-states`:** the claim's own seed gives 17 states, which is within tolerance, and the protocol takes the outcome from that seed. The text now says the support is weak.
- **`fig6b-transitions-within-categories`:** this rests on taking a state's category from its summed emissions, as before. All five Baum-Welch models also meet the criterion on that reading.

The verifier also listed `dissect-faster-than-kpms` as blocked for "other"; I kept `not_runnable`.

## Added or corrected
- **HMM training:**
  - The verifier was right that Viterbi training cannot find the number of states: it missed 6 simulated states in all three tests, and Baum-Welch found them each time.
  - Baum-Welch now runs under all five seeds and gives 18, 19, 18, 16 and 17 states.
  - I also added models fixed at 16 states, and a count that no longer counts the same sequence twice.
- **Figure comparisons:**
  - With the heading rate in rad/s, the sniffing-score medians match Fig 4B within 0.004, so the printed unit is most likely a misprint.
[... 139 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/fayat-2024; cat verifier-2-report.md claims-report.md claims-check-report.md; cd ../..; python - <<'E'
import yaml,collections
c={k['id']:k for k in yaml.safe_load(open('claims/fayat-2024.yaml'))['claims']}
a=yaml.safe_load(open('attempts/fayat-2024-01.yaml'))
d=collections.defaultdict(list)
for o in a['outcomes']:
    k=c[o['claim']]; d[(k.get('kind'),k.get('data'),o['outcome'],o.get('blocked_by'))].append(o['claim'])
for k,v in d.items(): print(k,len(v),v)
print(sum(bool(o.get('assumed')) for o in a['outcomes']),[o['claim'] for o in a['outcomes'] if o.get('assumed')])
print([o['claim'] for o in a['outcomes'] if o.get('seed_sensitive')])
E
sed -n 1,60p tools/readme_row.py; ls questions/fayat-2024.yaml
```

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- summaries | sed -n 4,8p); do cat $f; echo; done
```

```
# Round 2 verification: fayat-2024-01

I worked from the printed outputs, the claims file and the paper text. I did not download the dataset, re-run the notebooks or run the helpers. `docs/protocol.md` and `questions/fayat-2024.yaml` were not supplied, so I could not check what the record says about them. I count 56 claims in both files: 29 reproduced, 6 partially reproduced, 2 not reproduced and 19 blocked.

## 1. Outcomes and assumptions

**I agree with all 56 stated outcomes.** This includes the two where my round-1 outcome differed and the author kept theirs:

- **fig6a-hmm-16-states, reproduced (seed-sensitive).** I now accept this.
  - The criterion makes Viterbi training the main reading, and the claim's own seed gives 17, within tolerance.
  - The support is weak, and the notebook says so. Only 2 of 5 Viterbi seeds and 2 of 5 Baum-Welch seeds are within tolerance (`sequences` cell 5).
- **fig6b-transitions-within-categories, reproduced (assumed, seed-sensitive).** I now accept this.
  - Summed emission fits the Fig 6 legend ("dominant main behavioral category"), and all five Baum-Welch models meet both parts (cell 10).
  - Only 2 of 5 Viterbi seeds do. With the most likely cluster as category, the outcome would be partial. Both facts are stated.

**The changed outcomes are right.**
- fig5c is not reproduced: the main anG,x peak is at 7.85 Hz.
- kpms-misses is partially reproduced: overlap is 0.50, and the main syllable is shared in three rats.

**The ten outcomes marked `assumed: true` state their assumption, and each is reasonable:** segmentation-durations, pca-30, fig1c-outliers, s2, s3, fig2a, fig3a-fastest, fig4b, fig6b and kpms-misses.
[... 210 more lines not kept]
```

```
The paper's main finding, that talking and watching TV can be told apart from ECoG band power in five participants with inferior temporal high gamma decoding best, held up in this data, as did the effects of brain region and frequency band on accuracy. The finer patterns of which regions and bands decode, and of gamma rising and theta and alpha falling during talking, each held only under a few of the many analysis choices the paper leaves open, and no single choice reproduced them together. The abstract's per-participant result held only in part: no reading put all five participants above 70%. The participant table did not reproduce, and minor claims on single participants and three-class decoding held partly.

The paper's main physiological and behavioural findings on squid reared under ocean acidification hold up in this data: chronic exposure raises metabolic rate and blood PCO2 and bicarbonate and lowers ammonia excretion, acutely exposed squid stay high in the arena and hunt longer, exposed squid attack prey less, and flicker fusion frequency is unchanged. The decline of the ERG response at high flicker frequencies did not reproduce on the deposited group means, partly because they are rounded to FFT bins. The optic lobe gene set results match the authors' saved analysis, which could not be rerun here; chronic samples separate on the second principal component only under one reading. Tracks, ERG recordings and seawater chemistry are not deposited.

In simulations of the deposited models, the paper's central result held in part: frequency rose with temperature as stated and 36 of 38 models stayed triphasic, but duty cycles and phases did not stay approximately constant in example models. The shift from A to KCa current at burst end, hysteresis on temperature ramps and a model's need for KCa only at high temperature reproduced. The reorganized currentscapes, the high-temperature crash with PD silenced, and quiescence at both temperatures after removing H did not
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
ls targets; grep -rniEl '8atr|fayat|07cc3f2e' targets | head; python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
print(type(d), list(d)[:3] if isinstance(d,dict) else d[0])
s=[x for x in (d if isinstance(d,list) else next((v for v in d.values() if isinstance(v,list)),[])) if 'fayat' in json.dumps(x).lower() or '8atr' in json.dumps(x).lower()]
print(s)
E
grep -n -A8 -i '^- \|question' questions/fayat-2024.yaml | head -60; grep -n 'min\b' attempts/fayat-2024-01.yaml | head -3
```

```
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
targets/ebrains_choices.yaml
targets/ebrains.json
<class 'dict'> ['schema_version', 'generated', 'source']
[]
[... 57 more lines not kept]
```

**Agent calls Bash**

```bash
cat > docs/pilot-notes/fayat-2024-01.md <<'E'
# fayat-2024, Fayat et al. 2024

Six claims reproduced on the dataset, three partially, none not reproduced and
18 blocked, 17 for missing data and one, `dissect-faster-than-kpms`, as not
runnable, since the runner has no GPU; the 28 claims that also use the cluster
numbers of the code release and the categories of S6 Table (`with_inputs`) are
counted apart, with 22 reproduced, three partially, two not reproduced and one
blocked for missing data, and the link claim `cluster-identity-link`, that the
dataset's segments and clusters are those of the paper, reproduced. Eleven
outcomes rest on an assumption, among them `segmentation-durations` on which
recording set the scaling and kernel bandwidth, and three depend on the random
seed. The first verification round agreed with 52 of the 56 outcomes; it gave
`fig5c-body-licking-4hz` as not reproduced where the record had partially
reproduced, and `kpms-misses-fine-motifs`, `fig6a-hmm-16-states` and
`fig6b-transitions-within-categories` as partially reproduced where it had
reproduced. The author took the first two and kept the two hidden Markov model
claims with the disagreement recorded. The second round accepted both and agreed
with all 56, and nothing was proposed after it, so there was no third round. It
pins version v1. The paper, Fayat, Sarraudy, Lena, Popa, Latouche and Dugue,
"DISSeCT" (PLoS Biol 23(10) e3003431), cuts recordings of a head-mounted
inertial sensor (IMU) into segments by change-point detection and clusters them
with a Gaussian mixture model. It reports 48 clusters in four freely moving rats
that map onto orienting, rearing, grooming, locomotion and idling, a hidden
Markov model of their sequences, a comparison with Keypoint-MoSeq on 3D pose,
and altered behavior in a mouse model of Parkinson's disease before and after
L-DOPA. The claims were written from the version of record and S1 Text, without
the images of S1 to S14 Figs; the code release has no code for the model
selection grids, the sniffing score, the hidden Markov model or the figure
statistics. The kinematic claims on the rats could be tested, and those on the
observer's labels and on the mice could not. All 240 features recomputed from
the dataset agree with the released ones, and the claims on numbered clusters
are judged on the deposited cluster assignment, not on a refitted one.
Segmentation gives 44 727 segments with a median of 373.3 ms, against 44 322 and
377 ms, with 20211222_AM-RF010-00 as the reference recording, which is inferred
from the deposited change points; values pooled over all recordings do not
match. The mixture model is best at 50 components, and at 48 to 52 with other
seeds. The 18 rapid rotation clusters, their mean angle of 42.8 degrees, the
fall of duration with speed (r = -0.864), the locomotion regimes, the sniffing
rhythm and the roll and yaw coupling (r = 0.95) reproduce.
`fig4b-high-sniffing-clusters` is partial, with six of the seven clusters under
the printed degrees/s; with rad/s it would be fully reproduced.
`fig5c-body-licking-4hz` is not reproduced because the main peak of the
non-gravitational acceleration along x is at 7.85 Hz, while the angular velocity
about x peaks at 3.92 Hz and then 7.58 Hz. The hidden Markov model results are
the weakest: the claim's seed gives 17 states and the others 10, 16, 7 and 11,
two of the four characteristic sequences are found, and
`s11-hmm-splits-mixed-clusters` is not reproduced under any seed. The adjusted
Rand index with Keypoint-MoSeq is 0.174 against 0.19, computed on the deposited
syllables. Round 1 found that the Viterbi training of S1 Text cannot select the
number of states, that several states of the paper fall in one fitted state,
that the unit in the sniffing score was probably misprinted and that shakes were
taken from segments of the Gaussian kernel under test. In reply Baum-Welch
training was run under all five seeds (18, 19, 18, 16 and 17 states), with
models fixed at 16 states, and the shake test was repeated on shakes found in
the signals alone. Round 2 found seven sentences the outputs did not support or
that said too much, which were corrected, and `cluster-identity-link` was marked
as assumed. Four questions went to a reader in `questions/fayat-2024.yaml`, on
`fig4b`, `fig5c`, `fig6a` and the wording of `pca-30-components`. The author's
clean run of the four notebooks took 68 minutes, 38 of them for
`model_selection`, and ended 7 minutes after the stop time the author was given;
single-precision fitting of the mixture model had failed and was replaced by
double precision, and the first attempt record was invalid YAML and was
rewritten.

The mouse recordings of the paper (4 sham and 12 lesioned mice) are not in the
dataset and the paper names no other deposit, which blocks ten claims (major).
The labels the observer gave to the video snippets are not deposited, nor are
the videos, which the descriptor offers upon request, and this blocks eight
claims on purity, categories and grooming actions (major). The IMU files of the
first 14 blocks (20211213_AM-RF010-02 to 20211215_AM-RF013-00) lack about 3.4%
of their samples, which the descriptor does not mention; times and frequencies
computed from rows are off by about 3.5% there, while the counter gives the
right time (major). The other 18 blocks have at most 34 gaps. The accelerometer
range is described as 2 g, but values reach 4.04, 4.01 and 4.09 g on x, y and z
(minor), and the unit of the 3D pose is not stated, though the values fit metres
(minor). In the paper, the sniffing score gives the medians of Fig 4B within
0.004 only with the heading change rate in rad/s, not the printed degrees/s; the
acceleration and angular velocity panels of Fig 5C3 appear to be exchanged; the
shares of immobility and vigorous movements among outliers are 17% and 21% in
the Methods and about 8% and 9% in Fig 1C, which fit totals of 333 and 752
segments; the bandwidth formula printed in S1 Text gives far fewer segments than
the paper reports, where the formula of the code gives the paper's; only 3
syllables pass the stated 5% limit for labelling; and S1 Text describes training
along Viterbi paths where the library the paper names, hmmlearn, uses
Baum-Welch. Twelve questions are put to the paper's authors: the reference
recording, the `estim_ncp` settings, how the hidden Markov model was trained,
whether sparse clusters are counted in Figs 2A and 3A, whether outliers were
removed before the comparison with fixed windows, how shake isolation was judged
and what the DPSS half-bandwidth means, the frequency range searched for
sniffing peaks, how the outlier classes were defined, what W is in the sniffing
score, how a hidden state gets its category, the share of time above which
syllables were labelled, and whether the percentages of S6 Table leave out
outliers.

The author's points on the protocol: "any reading matches" for reported numbers
and "the outcome all readings give" can conflict, and every reading was reported
with the claim marked as assumed where the choice decides; it does not say which
seed a claim inherits when it depends on another claim's model, and the seed of
the model's own claim was used; five full repeats of the mixture grid did not
fit the time limit, and the other seeds used a smaller grid; any text edit in
the entry forces all notebooks to run again; it gives no order of authority when
S1 Text and the named library differ; the criteria of `s11`, `fig5c` and `s3` do
not say what counts as partial; the severity of a defect seen only through a
counter could be major or critical, and major was chosen; the dataset id occurs
in lower and upper case, and the published upper case was used; it says the
author adds the link claim, which was already in the claims file and was used
unchanged; and it gives no guidance on claims about speed on a specific GPU, for
which `not_runnable` was used.
E
cat > summaries/fayat-2024-01.md <<'E'
Most of the paper's findings on rats held up in this data: head-sensor recordings split into about 48 clusters, and the deposited clusters show the reported head rotations, locomotion regimes and sniffing rhythm. The hidden Markov model of behavioral sequences held only in part, as its number of states changed with the random seed and the paper leaves its training unclear. The 4 Hz body licking rhythm did not reproduce in head acceleration but is present in angular velocity, probably because two figure panels are exchanged. The findings on parkinsonian mice and L-DOPA could not be tested, as those recordings are not deposited. The match of clusters to observed behaviors could not be tested without the observer's labels.
E
wc -w summaries/fayat-2024-01.md docs/pilot-notes/fayat-2024-01.md
grep -nwi 'rather\|—\|\*\*' summaries/fayat-2024-01.md docs/pilot-notes/fayat-2024-01.md; grep -n '—\|–' summaries/fayat-2024-01.md docs/pilot-notes/fayat-2024-01.md; git status --short | head -20
```

```
118 summaries/fayat-2024-01.md
1311 docs/pilot-notes/fayat-2024-01.md
1429 total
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
?? docs/pilot-notes/fayat-2024-01.md
?? scripts
?? summaries/fayat-2024-01.md
```

**Agent**

`targets/dandisets.json` has no entry for EBRAINS:8ATR-V87, so there was no `catalystneuro` field to read and the notes say nothing about a conversion.

# fayat-2024, Fayat et al. 2024

Six claims reproduced on the dataset, three partially, none not reproduced and 18 blocked, 17 for missing data and one, `dissect-faster-than-kpms`, as not runnable, since the runner has no GPU; the 28 claims that also use the cluster numbers of the code release and the categories of S6 Table (`with_inputs`) are counted apart, with 22 reproduced, three partially, two not reproduced and one blocked for missing data, and the link claim `cluster-identity-link`, that the dataset's segments and clusters are those of the paper, reproduced. Eleven outcomes rest on an assumption, among them `segmentation-durations` on which recording set the scaling and kernel bandwidth, and three depend on the random seed. The first verification round agreed with 52 of the 56 outcomes; it gave `fig5c-body-licking-4hz` as not reproduced where the record had partially reproduced, and `kpms-misses-fine-motifs`, `fig6a-hmm-16-states` and `fig6b-transitions-within-categories` as partially reproduced where it had reproduced. The author took the first two and kept the two hidden Markov model claims with the disagreement recorded. The second round accepted both and agreed with all 56, and nothing was proposed after it, so there was no third round. It pins version v1. The paper, Fayat, Sarraudy, Lena, Popa, Latouche and Dugue, "DISSeCT" (PLoS Biol 23(10) e3003431), cuts recordings of a head-mounted inertial sensor (IMU) into segments by change-point detection and clusters them with a Gaussian mixture model. It reports 48 clusters in four freely moving rats that map onto orienting, rearing, grooming, locomotion and idling, a hidden Markov model of their sequences, a comparison with Keypoint-MoSeq on 3D pose, and altered behavior in a mouse model of Parkinson's disease before and after L-DOPA. The claims were written from the version of record and S1 Text, without the images of S1 to S14 Figs; the code release has no code for the model selection grids, the sniffing score, the hidden Markov model or the figure statistics. The kinematic claims on the rats could be tested, and those on the observer's labels and on the mice could not. All 240 features recomputed from the dataset agree with the released ones, and the claims on numbered clusters are judged on the deposited cluster assignment, not on a refitted one. Segmentation gives 44 727 segments with a median of 373.3 ms, against 44 322 and 377 ms, with 20211222_AM-RF010-00 as the reference recording, which is inferred from the deposited change points; values pooled over all recordings do not match. The mixture model is best at 50 components, and at 48 to 52 with other seeds. The 18 rapid rotation clusters, their mean angle of 42.8 degrees, the fall of duration with speed (r = -0.864), the locomotion regimes, the sniffing rhythm and the roll and yaw coupling (r = 0.95) reproduce. `fig4b-high-sniffing-clusters` is partial, with six of the seven clusters under the printed degrees/s; with rad/s it would be fully reproduced. `fig5c-body-licking-4hz` is not reproduced because the main peak of the non-gravitational acceleration along x is at 7.85 Hz, while the angular velocity about x peaks at 3.92 Hz and then 7.58 Hz. The hidden Markov model results are the weakest: the claim's seed gives 17 states and the others 10, 16, 7 and 11, two of the four characteristic sequences are found, and `s11-hmm-splits-mixed-clusters` is not reproduced under any seed. The adjusted Rand index with Keypoint-MoSeq is 0.174 against 0.19, computed on the deposited syllables. Round 1 found that the Viterbi training of S1 Text cannot select the number of states, that several states of the paper fall in one fitted state, that the unit in the sniffing score was probably misprinted and that shakes were taken from segments of the Gaussian kernel under test. In reply Baum-Welch training was run under all five seeds (18, 19, 18, 16 and 17 states), with models fixed at 16 states, and the shake test was repeated on shakes found in the signals alone. Round 2 found seven sentences the outputs did not support or that said too much, which were corrected, and `cluster-identity-link` was marked as assumed. Four questions went to a reader in `questions/fayat-2024.yaml`, on `fig4b`, `fig5c`, `fig6a` and the wording of `pca-30-components`. The author's clean run of the four notebooks took 68 minutes, 38 of them for `model_selection`, and ended 7 minutes after the stop time the author was given; single-precision fitting of the mixture model had failed and was replaced by double precision, and the first attempt record was invalid YAML and was rewritten.

The mouse recordings of the paper (4 sham and 12 lesioned mice) are not in the dataset and the paper names no other deposit, which blocks ten claims (major). The labels the observer gave to the video snippets are not deposited, nor are the videos, which the descriptor offers upon request, and this blocks eight claims on purity, categories and grooming actions (major). The IMU files of the first 14 blocks (20211213_AM-RF010-02 to 20211215_AM-RF013-00) lack about 3.4% of their samples, which the descriptor does not mention; times and frequencies computed from rows are off by about 3.5% there, while the counter gives the right time (major). The other 18 blocks have at most 34 gaps. The accelerometer range is described as 2 g, but values reach 4.04, 4.01 and 4.09 g on x, y and z (minor), and the unit of the 3D pose is not stated, though the values fit metres (minor). In the paper, the sniffing score gives the medians of Fig 4B within 0.004 only with the heading change rate in rad/s, not the printed degrees/s; the acceleration and angular velocity panels of Fig 5C3 appear to be exchanged; the shares of immobility and vigorous movements among outliers are 17% and 21% in the Methods and about 8% and 9% in Fig 1C, which fit totals of 333 and 752 segments; the bandwidth formula printed in S1 Text gives far fewer segments than the paper reports, where the formula of the code gives the paper's; only 3 syllables pass the stated 5% limit for labelling; and S1 Text describes training along Viterbi paths where the library the paper names, hmmlearn, uses Baum-Welch. Twelve questions are put to the paper's authors: the reference recording, the `estim_ncp` settings, how the hidden Markov model was trained, whether sparse clusters are counted in Figs 2A and 3A, whether outliers were removed before the comparison with fixed windows, how shake isolation was judged and what the DPSS half-bandwidth means, the frequency range searched for sniffing peaks, how the outlier classes were defined, what W is in the sniffing score, how a hidden state gets its category, the share of time above which syllables were labelled, and whether the percentages of S6 Table leave out outliers.

The author's points on the protocol: "any reading matches" for reported numbers and "the outcome all readings give" can conflict, and every reading was reported with the claim marked as assumed where the choice decides; it does not say which seed a claim inherits when it depends on another claim's model, and the seed of the model's own claim was used; five full repeats of the mixture grid did not fit the time limit, and the other seeds used a smaller grid; any text edit in the entry forces all notebooks to run again; it gives no order of authority when S1 Text and the named library differ; the criteria of `s11`, `fig5c` and `s3` do not say what counts as partial; the severity of a defect seen only through a counter could be major or critical, and major was chosen; the dataset id occurs in lower and upper case, and the published upper case was used; it says the author adds the link claim, which was already in the claims file and was used unchanged; and it gives no guidance on claims about speed on a specific GPU, for which `not_runnable` was used.

---

Most of the paper's findings on rats held up in this data: head-sensor recordings split into about 48 clusters, and the deposited clusters show the reported head rotations, locomotion regimes and sniffing rhythm. The hidden Markov model of behavioral sequences held only in part, as its number of states changed with the random seed and the paper leaves its training unclear. The 4 Hz body licking rhythm did not reproduce in head acceleration but is present in angular velocity, probably because two figure panels are exchanged. The findings on parkinsonian mice and L-DOPA could not be tested, as those recordings are not deposited. The match of clusters to observed behaviors could not be tested without the observer's labels.

## End of run

14 turns, 1 minutes, $1.14 at API prices, result: success.
