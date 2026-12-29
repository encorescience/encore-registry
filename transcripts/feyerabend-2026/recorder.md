# feyerabend-2026 · recorder · run 52480224718

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5) docs/pilot-notes/knierim-2000-02.md; do echo "== $f"; cat $f; done; ls summaries | tail -5; for f in $(ls -t summaries/*.md | head -3); do echo "== $f"; cat $f; done; python tools/readme_row.py feyerabend-2026; ls -la transcripts/feyerabend-2026 attempts/feyerabend* claims/feyerabend* docs/pilot-notes/feyer*; wc attempts/feyerabend-2026-02.yaml claims/feyerabend-2026.yaml transcripts/feyerabend-2026/*report.md; grep -n -B3 -A25 001776 targets/dandisets.json
```

**Agent calls Bash**

```bash
cat claims/feyerabend-2026.yaml
```

**Agent calls Read**

```json
{
 "file_path": "attempts/feyerabend-2026-02.yaml",
 "allow_large": true
}
```

```
<persisted-output>
Output too large (44.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f3a62522-0eb5-4ca7-af4f-d306c461ac2d/tool-results/b50dyf82m.txt

Preview (first 2KB):
== docs/pilot-notes/abramson-2023-01.md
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
2	id: feyerabend-2026-02
3	datasets:
4	- archive: dandi
5	  id: '001776'
6	  version: 0.261007.1914
7	  doi: 10.48324/dandi.001776/0.261007.1914
8	  relation: primary
9	paper: doi:10.1038/s41467-026-73734-5
10	date: '2026-12-28'
11	entry: feyerabend-2026
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 1676 more lines not kept]
```

```
<persisted-output>
Output too large (66.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f3a62522-0eb5-4ca7-af4f-d306c461ac2d/tool-results/b98tv8d0v.txt

Preview (first 2KB):
# Claims for Feyerabend, Pommer et al. (2026), "Intrinsic neuronal diversity as a substrate for
# cortical area specialization in primate vision", Nature Communications,
# doi:10.1038/s41467-026-73734-5, tested on DANDI:001776.
#
# Provenance: written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"),
# 2026-12-09, protocol pilot-20 as stated in docs/protocol.md. No data of the dataset were seen;
# only its title and description on DANDI were read.
#
# Text read: the version of record, open access through Europe PMC (PMC13402634, JATS flattened):
# main text, figure legends, Table 1 and Methods. The Supplementary Information PDF
# (41467_2026_73734_MOESM1_ESM.pdf, Supplementary Figures 1 to 6 and Supplementary Tables 1 to 5)
# was read from its extracted text. The Source Data file, the Reporting Summary and the peer
# review file were not under paper/ and were not read.
#
# Code read: MATFX (github.com/mfeyerab/MATFX), branch main, commit b825115519819d559fd941ffe24e8b7a54cff964
# (branch dev, c7f4f0e, has the same feature formulas used here). It holds the quality control and
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 24000 /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f3a62522-0eb5-4ca7-af4f-d306c461ac2d/tool-results/b50dyf82m.txt
```

```
== docs/pilot-notes/abramson-2023-01.md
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
the figure images, so counts printed only in figures are not held to a value.
Every claim could be tested, but on 15 of the paper's 18 sessions, and rat
BK49's own dependence on session type could not. Cell type depends on session
type in every reading (chi-square 28.2, p = 1.1e-07 in the adopted one, against
[... 314 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +24001 /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f3a62522-0eb5-4ca7-af4f-d306c461ac2d/tool-results/b50dyf82m.txt
```

```
8 ms; the paper has six pairs,
over all six coloured pairs the mean is 93.5 ms, outside, and with the labels
swapped the claw-like component would lead. Photobleaching after 30 s is 14.5%
for 18 GCaMP6 flies and 11.7% for 5 ArcLight flies under reading (a) with 1 s
means, both inside, but ArcLight is inside under one reading of four, at about
half the paper's value. Every claim that needs a brain region (Figure 2, the
component sorting of Figure 4 and S14 to S17 Figs, the counts of S22 Fig, the
ArcLight comparisons and Figure 8) is blocked, and the norpA, Cha-Gal4, TH-Gal4
and TH and DDC claims lack their flies or their behaviour. The author's work
ran from 02:20 to about 03:28 UTC, and each full run of the first notebook took
11 to 15 min, mostly streaming 38 GB, with peak memory 3.4 GB; two development
runs failed on bugs in the notebook, both fixed. In the first revision a run of
all 26 photobleaching flies (about 230 GB) timed out at 60 minutes, so the claim
stayed blocked until round 2. The run reviewed in round 3 took 73.4 min, over
the 60-minute limit, and the run kept with the record 13.2 min, as the read time
depends on the download speed from the archive; at the end the main notebook ran
in 625 s and `photobleaching.ipynb` in 794 s.

The TemplateAlignment folders hold the landmark coordinates in each fly's
background volume and that volume, but not the template's landmarks, the
[... 280 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/feyerabend-2026/author-report.md; ls transcripts/feyerabend-2026
```

```
The attempt on Feyerabend, Pommer et al. (2026) is finished and ready for the verifier. Of 39 claims, 17 are reproduced, 15 partially reproduced, 3 not reproduced and 4 blocked. The registry check gives 0 errors, the final clean run passed, and the handover is built. Nothing was committed or pushed, and I came across no earlier attempt's results.

## 1. Outcomes

(A) marks an outcome that rests on a stated assumption. Pairs are LPFC / V1 unless noted.

| Claim | Outcome | Main numbers |
|---|---|---|
| etype-labels | Partial (A) | All 464 paper cells matched by feature values; a new classification misses the FSI counts |
| cohort-qc | Reproduced | 483 cells; 269 / 211, plus 3 with no area |
| cohort-subjects | Reproduced | 33 male, 18 female; median age 5.08 years |
| fig2b-aspiny-two-clusters | Reproduced (A) | 75% of spiny cells near mouse EXC (57.5 to 75% over seeds); aspiny cells split 50/50 |
| fig3b-marmoset-umap-better | **Not reproduced** (A) | UMAP 84.3%, raw 88.6%: the order is reversed |
| fig3b-mouse-features-better | Reproduced (A) | UMAP 89.4%, raw 96.0% |
| sfig4c-human-accuracy | Partial (A) | UMAP 75.0%, raw 80.9%; the difference is significant |
| fig3d-ppv | Partial (A), seed-sensitive | FSI 99.4%, EXC 93.8%, NFSI 67.4%; EXC share of predicted NFSI 24.5% (limit 24.1%) |
| fig3e-dendritic-type-by-prediction | Partial | 10 of 22 predicted NFSI are spiny (paper: 15 of 74) |
| layer-selection-450 | Reproduced | 465, counting the 353 cells with no usable layer |
| table1-feature-counts | **Not reproduced** | EXC 8, FSI 6, NFSI 5 (paper: 8, 8, 5) |
| table1-exc-rin-rheobase | Partial | V1 rheobase 30 pA (paper: 25) |
[... 98 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 28000 claims/feyerabend-2026.yaml
```

```
# Claims for Feyerabend, Pommer et al. (2026), "Intrinsic neuronal diversity as a substrate for
# cortical area specialization in primate vision", Nature Communications,
# doi:10.1038/s41467-026-73734-5, tested on DANDI:001776.
#
# Provenance: written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"),
# 2026-12-09, protocol pilot-20 as stated in docs/protocol.md. No data of the dataset were seen;
# only its title and description on DANDI were read.
#
# Text read: the version of record, open access through Europe PMC (PMC13402634, JATS flattened):
# main text, figure legends, Table 1 and Methods. The Supplementary Information PDF
# (41467_2026_73734_MOESM1_ESM.pdf, Supplementary Figures 1 to 6 and Supplementary Tables 1 to 5)
# was read from its extracted text. The Source Data file, the Reporting Summary and the peer
# review file were not under paper/ and were not read.
#
# Code read: MATFX (github.com/mfeyerab/MATFX), branch main, commit b825115519819d559fd941ffe24e8b7a54cff964
# (branch dev, c7f4f0e, has the same feature formulas used here). It holds the quality control and
# the extraction of the electrophysiological features from NWB files (runPipeline.m; LPsummary.m,
# getAPTrainParams.m, subThresFeatures.m, getRin.m; parameters in Example_loadParams.m; feature
# definitions in utilities/FeatureTable.csv). It does not hold the PPCA, UMAP, random forest
# classification, the statistics, or the morphology analysis; the paper calls these "custom
[... 571 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +28001 claims/feyerabend-2026.yaml | head -c 29000
```

```
ida Explorer). Which 23 of the 31 reconstructed EXC cells were used is not said;
    readings are all reconstructed EXC cells with Rin, and those in layers I to III. Rin
    readings RinSS and RinHD. The family of the "adj. p" is not said; uncorrected and
    Benjamini-Hochberg over the Figure 4 correlations are both shown. Reproduced when, under one
    reading, tau is within tolerance and p < 0.001.
- id: fig4e-exc-surface-correlations
  statement: In reconstructed EXC cells, dendritic surface correlated positively with AP
    half-width (tau 0.519, particularly in LPFC, as the paper says) and with membrane capacitance
    (tau 0.502).
  source: Results, Features of e-types, paragraph 3; Figure 4E
  quote: Dendritic surface positively correlated with AP half-width (particularly in LPFC,
    Kendall's tau, 0.519, adj. p < 0.001, n = 23, Fig. 4E upper panel). The larger dendritic
    surface area of EXC cells was also associated with higher membrane capacitance ... (Kendall's
    tau, 0.502, adj. p < 0.001, n = 23, Fig. 4E lower panel)
  statistics:
  - about: dendritic surface against AP half-width
    test: two-tailed Kendall's tau
    statistic: tau = 0.519
    p: 0.001
    p_relation: "<"
[... 694 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/feyerabend-2026; cat author-answers-report.md answer-report.md author-revise-1-report.md author-revise-2-report.md reconcile-report.md
```

**Agent calls Bash**

```bash
cat transcripts/feyerabend-2026/verifier-1-report.md
```

```
The one answered question changed a word in the claim but no outcome: `fig5b-adaptation` is still reproduced on an assumption. The final clean run passed in 20 minutes with 0 check errors. The lock is current and the handover is written. Nothing was committed or pushed, and I did not verify my own work.

## The question: `fig5b-adaptation`

**Asked:** should the readings of the adaptation measure include 1 minus the ratio of the last to the first bin? The three listed readings cannot give the paper's values.

**Answer:** the reader changed "adaptation" to "adaptation ratio" in the statement. The expected values, readings and criterion stay as they were. The paper leaves the formula open, so it is for this attempt to settle as an assumption.

| Claim | Earlier outcome | Outcome now |
|---|---|---|
| `fig5b-adaptation` | Reproduced, on an assumption | Reproduced, on an assumption |

- **Result:** with 1 minus the ratio, the medians are 0.775 and 0.68 for EXC (LPFC and V1; corrected p = 0.0080). For FSI they are 0.46 and 0.585 (p = 0.011). NFSI do not differ (p = 0.42).
- **What it rests on:** none of the three listed readings meets the criterion. The plain last-to-first ratio gives the opposite directions.
- **New check:** I compared each reading with the paper's own value for each cell. 1 minus the ratio agrees in 78.7% of 450 cells, and the listed readings agree in 0.4 to 12.2%.
- **Corrected wording:** the record had said the paper's measure "equals" 1 minus the ratio, which was too strong. The notes, deviation and finding now give the 78.7% and the passages on both sides. The finding asks the paper's authors to confirm the formula.

`fig5d-burst-adaptation-correlation` uses the same readings; it is still partially reproduced, with the same numbers.

## Two other changes to the entry
[... 130 more lines not kept]
```

```
**Round 1 verification: DANDI:001776, Feyerabend, Pommer et al. (2026)**

The claims file has 39 claims. My outcomes are 18 reproduced, 9 partially reproduced, 8 not reproduced and 4 blocked. Where a criterion does not define "partial", I used it when a separable part of the claim holds, and I say so.

## A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| etype-labels | reproduced | Matching on feature values links 464 of 464 paper cells (median 17 of 18 features equal, 3 for the next best). Amplifier (464/464), dendritic type (104/104) and age (70/70) agree independently. The group counts equal the paper's, but only because its labels are copied. The criterion's own fallback, reclassification, gives only partial: FSI 18 and 11 against 22 and 16 (cell 32). |
| cohort-qc | reproduced | 483 cells, 269 LPFC, 211 V1 (214 with three "NA" cells) and 51 animals, all within tolerance. The archive API also gives 483 files and 51 subjects. The 535 recorded neurons cannot be tested. |
| cohort-subjects | reproduced | 33 male, 18 female; ages 5.08, 1.52 and 18.06 match. I confirmed the sex counts through the API. |
| fig2b-aspiny-two-clusters | reproduced | At 15 neighbours, 75% of spiny cells lie near mouse EXC (57.5 to 75% over seeds). Aspiny cells split 50/50 between FSI and NFSI. |
| fig3b-marmoset-umap-better | not_reproduced | Both medians are within tolerance, but the direction is reversed: UMAP 84.3%, raw 88.6%, p = 2.3e-43. This holds for all seeds and forest variants. |
| fig3b-mouse-features-better | reproduced | UMAP 89.4%, raw 96.0%, p = 2.3e-83. |
| sfig4c-human-accuracy | not_reproduced | Medians 75.0% and 80.9% are within tolerance and below marmoset, but the required absence of a difference fails (p = 3.7e-81). |
| fig3d-ppv | partially_reproduced | The three PPVs are within tolerance (99.4, 93.8, 67.4). The EXC share of predicted NFSI is 24.5%, above the limit of 24.09%. "Partial" is my reading. |
| fig3e-dendritic-type-by-prediction | partially_reprodu
[... 77 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/feyerabend-2026/verifier-2-report.md; tail -c +57001 claims/feyerabend-2026.yaml
```

```
Exit code 1
cat: transcripts/feyerabend-2026/verifier-2-report.md: No such file or directory
tail: cannot open 'claims/feyerabend-2026.yaml' for reading: No such file or directory
```

**Agent calls Bash**

```bash
cat docs/pilot-notes/feyerabend-2026-01.md; ls summaries/feyer*; grep -n -m1 '^# ' docs/pilot-notes/*-0[2-9].md | tail -30; for f in $(git log --diff-filter=A --name-only --format= -- 'docs/pilot-notes/*-02.md' | head -n 2); do echo "== $f"; cat $f; done
```

```
cat: docs/pilot-notes/feyerabend-2026-01.md: No such file or directory
ls: cannot access 'summaries/feyer*': No such file or directory
grep: docs/pilot-notes/*-0[2-9].md: No such file or directory
```

**Agent calls Bash**

```bash
cd  cat transcripts/feyerabend-2026/verifier-2-report.md
```

```
**Round 2 verification: DANDI:001776, Feyerabend, Pommer et al. (2026)**

The claims file has 39 claims. The attempt record has 39 outcomes: 17 reproduced, 10 partially reproduced, 8 not reproduced, 4 blocked. The README and the Summary (cell 147) give the same counts. I worked from the printed outputs, `marmo.py`, the claims file and the paper's text. I did not re-run anything.

## 1. Outcomes and assumptions

**I agree with all 39 outcomes.** Those that need a comment:

| Claim | Recorded outcome | Comment |
|---|---|---|
| etype-labels | partially reproduced | I said reproduced in round 1 and now accept partial. No identifier matches, so the criterion requires the new classification. That gives FSI 19 and 11 against 22 and 16 (cell 43). The feature match is still the better evidence for the link. |
| sfig2-amplifier-ap-height | reproduced | My round-1 table had no row for this claim, so this is my first stated outcome. AP height interval is 0.657 to 0.986 with HEKA higher. The half-width interval is -0.521 to 0.287 and includes zero (cell 130). |
| sfig4c, fig5c, fsi-burst-latency-ahp, fig6b length, fig6b endings | not reproduced | Changed to my round-1 outcomes. I agree. |
| table1-fsi-rin-rheobase | partially reproduced | This is a weak partial. Neither half holds in full: Rin fails its test and rheobase fails its V1 median. The partial rests on the direction of rheobase and on the Rin medians. |
| fig5d | partially reproduced | It holds only with adaptation reading (b). fig5b is reproduced only with (d), which the author takes to be the paper's measure. With (d), V1 EXC rho is 0.503, below the 0.509 limit (cell 107). The criterion allows "one reading", but the record should say the two claims rest on different measures. |
| fig4d | reproduced | It also needs RinSS, while the Table 1 Rin medians fit only RinHD. With RinHD the interaction just misses. The criterion allows this. |
| fig3d-ppv | partially reproduced | It depends on the seed, and the record marks i
[... 103 more lines not kept]
```

**Agent calls Bash**

```bash
cd  tail -c +57001 claims/feyerabend-2026.yaml; ls summaries/feyer*; for f in docs/pilot-notes/*-0[2-9].md; do echo "$f: $(head -1 $f)"; done | tail -15
```

```
cells, normalized soma depth correlated with total basal length (tau 0.385)
    but not with total apical length or with the number of apical or basal endings.
  source: Results, Morphological features, paragraph 2; Figure 6C
  quote: "We found no significant correlation between the number of endings (apical: τ = 0.192,
    adj. p = 0.2320; basal: τ = 0.143, adj. p = 0.3149) ... In contrast, the total basal length
    showed a strong correlation (τ = 0.385, adj. p = 0.0179) ... Interestingly, this was not the
    case for total apical length (τ = 0.254, adj. p = 0.1342)."
  statistics:
  - about: total basal length
    test: two-tailed Kendall's tau
    statistic: tau = 0.385
    p: 0.0179
    corrected: Benjamini-Hochberg
  - about: total apical length
    test: two-tailed Kendall's tau
    statistic: tau = 0.254
    p: 0.1342
    corrected: Benjamini-Hochberg
  - about: apical endings
    test: two-tailed Kendall's tau
[... 157 more lines not kept]
```

**Agent calls Bash**

```bash
cd  for f in $(git log --diff-filter=A --name-only --format= -- 'docs/pilot-notes/*-02.md' | grep -v knierim | head -n 2); do echo "== $f"; cat $f; done; git status --short
```

```
== docs/pilot-notes/amjad-2025-02.md
# amjad-2025, Amjad et al. 2025, second attempt

Seven claims reproduced, one partially, one not reproduced and four blocked,
three for missing data and one as `metadata_insufficient`, plus one claim
linking the dandiset to the paper's Zenodo deposit, reproduced (trial lists
agree for 99.82 to 100% of trials); both verification rounds agreed with
every outcome, so there was no third round. It pins version 0.261120.1306,
published after the first attempt with fixes to the problems that attempt
found. The paper describes microinvasive probes (s-µIPs) for recording
dopamine by FSCV and electrical activity in monkeys; the recording
parameters, the beta power and burst claims, the dopamine reward effect and
the isolation of a sorted unit reproduce, the FSCV waveform partially (its
lowest potential is -0.347 V against -0.4 V), and the redox peaks of Figure
3A do not: on the raw current the falling-sweep minimum is at 0.897 V and
the mean voltammogram is flat within noise. The insertion yields, the
recording duration after implant, the second dopamine channel of Figure 3A
and the reward-related spiking of Figure 5A are blocked. The dopamine
effect is weak (p = 0.0226, with three of four variants not significant and
a +10 s control also below 0.05), and within a block the reward and side
[... 168 more lines not kept]
```

**Agent calls Bash**

```bash
cat > docs/pilot-notes/feyerabend-2026-02.md <<'E'
# feyerabend-2026, Feyerabend et al. 2026, second attempt

Fifteen claims reproduced on the dataset, eight partially and six not
reproduced, and four are blocked for missing data; the five claims that also
use mouse and human cells of the Allen Institute (`with_inputs`) are counted
apart, with two reproduced, one partially and two not reproduced, and the link
claim `etype-labels` is left out of these counts and is partially reproduced.
Ten outcomes rest on an assumption, and `fig3d-ppv` is marked seed sensitive.
The first verification round disagreed with six of the 39 outcomes: the author
changed five from partially to not reproduced (`sfig4c-human-accuracy`,
`fig5c-lpfc-fsi-rheobase-bursts`, `fsi-burst-latency-ahp` and the two dendrite
claims of Figure 6B) and kept `etype-labels` as partial where the verifier had
reproduced. The second round agreed with all 39, and nothing was proposed after
it, so there was no third round. It pins version 0.261007.1914. The paper,
Feyerabend, Pommer et al., "Intrinsic neuronal diversity as a substrate for
cortical area specialization in primate vision" (Nature Communications,
doi:10.1038/s41467-026-73734-5), records neurons by whole-cell patch clamp in
slices of lateral prefrontal cortex (LPFC) and V1 from 51 marmosets, sorts them
into excitatory (EXC), fast-spiking (FSI) and non-fast-spiking (NFSI) cells
with a classifier trained on mouse cells, and reports that their intrinsic
properties, burst firing and dendrites differ between the two areas. The claims
were written from the version of record, its supplement and the feature code
(MATFX), without the Source Data. The claims on soma depth and on FSI axons and
dendrites could not be tested, nor could the 535 recorded neurons, as the
dataset holds only the 483 that passed quality control. No identifier links the
files to the paper's cells, so its labels were matched on 18 feature values,
which places all 464 labelled cells; `etype-labels` is partial because the
criterion's fallback, a new classification, gives 19 and 11 FSI against 22 and
16. EXC cells have lower input resistance in LPFC (209.3 against 471.7 MOhm),
higher rheobase and wider action potentials (0.92 against 0.80 ms), the claim
on the first two being partial because the V1 rheobase is 30 pA against 25. FSI
also have wider action potentials in LPFC, but their input resistance does not
differ (corrected p = 0.060), which depends on one V1 cell; with the paper's
value for that cell p is 0.032. The burst index is higher in LPFC for EXC but
not for FSI (p = 0.17). `fig5b-adaptation` reproduces only with 1 minus the
ratio of the last to the first bin, a formula the paper does not give and that
fits 78.7% of its per-cell values, while `fig5d-burst-adaptation-correlation`
is partial on another measure. Raw features classify marmoset cells better than
UMAP features (88.6 against 84.3%), the reverse of the paper, under every
forest setting tried, but the paper's settings and scaling are unknown and the
record does not call this a clean refutation. The dendrites of EXC cells are
longer and have more endings in LPFC, as claimed, but the corrected p is 0.052
with 20 of 31 reconstructions, 5 of 11 in V1, which is weak evidence against
the paper. On one median per animal 5 of 19 significant area differences are
lost. Round 1 found that a mean burst index had been found by matching the
Source Data and must not decide, that the supplement's own definitions of the
hero sweep, time constant and fast trough had not been shown, and that the port
kept spikes under 1 ms apart; in reply the index was labelled, the definitions
were run and put to a reader, and the spike rule was added, with no outcome
changed. With the supplement's time constant `fig4d-ap-width-mixed-model` would
not be met. Round 2 found sentences the outputs did not support, among them
that the seven weakly matched cells change no tested comparison and that the
failed FSI test depends on two cells, which were corrected; without the seven
cells `fig5a-burst-order` would be reproduced. A question on the adaptation
formula was answered before round 1 and changed one word of the claim and no
outcome; the three on the definitions are open. The attempt was blind, and 15
of 39 outcomes differ from `feyerabend-2026-01`: six blocked claims were
tested, five of which the first attempt had no time for, five differ because of
how an outcome was labelled on much the same evidence, two because of the cells
used, one because of the reading of the criterion, and `fig4d-ap-width-mixed-model`
is traced with medium confidence to an error in the earlier time constant. The
notebook ran in 27 minutes at first and 34 at the end. The publisher's site
returned 503 errors, so the Source Data came from PubMed Central; one re-run
took 49 minutes on slow downloads, and the helper now drops and resumes slow
connections; and the same re-run moved `fig3d-ppv` across its limit on another
processor, so the entry now fixes the instruction set.

Dendritic type and layer are 'NA' in all 278 files recorded in Goettingen, and
in the 205 Western files the dendritic type is 'NA' in 95 and the layer in 74,
so claims on either cannot be tested on the files for these cells (major). Only
23 of the 45 reconstructions the paper reports are in the dataset, 20 of 31 EXC
and 3 of 14 FSI, and a 24th file holds a spiny cell that matches none of the
paper's EXC cells (major). The files give neither the paper's cell type nor an
identifier found in its Source Data (major), and no soma depth, which the paper
reports for 27 cells (major). The other findings on the data are minor. Three
files of subject M24G have the location 'NA' where the Source Data have V1. 12
of the 24 reconstructions use SWC type codes from 16 to 29 that nothing
explains. `bridge_balance` is in ohms in the files of one Goettingen laboratory
and in megaohms in the others, and `bias_current` is in amperes in the files of
the Institute for Neuroanatomy and in picoamperes in the others. In that
institute's files the stimulus trace includes the holding current, which they
do not say. Five sweeps of sub-A24W_ses-20220629T200610 have current steps
about 1000 times too large. The description of PyrID is a copy of that of
DendriticType, one file has the layer 'S', and the experimenter is 'Unknown' in
all Western files. Of the 13 findings of the first attempt 12 are still
present; the other, on an unnamed amplifier, was a mistake and is recorded as
fixed though nothing in the dataset changed. In the paper, the Source Data hold
a mean burst index over sweeps where the Methods define it on the hero sweep,
and with that mean FSI also differ between areas (p = 0.017). The supplement
and the code define the hero sweep, the time constant and the fast trough
differently, the effect size called rank-biserial is the correlation of ranks
with area, and the published code cannot give the paper's input resistance for
two FSI and compares `bias_current` with its limit whatever the unit. Ten
questions are put to the paper's authors: which burst index is shown, whether
adaptation is 1 minus the ratio, by what rule 16 cell labels were changed,
whether the classification code and the manual sweep flags can be shared, what
the 9 amplifier levels of the mixed model are, what counts as a burst at
rheobase, which definitions of the three features were used, which sweeps and
code version gave the input resistances of the two FSI, and how cells without a
layer were treated in choosing the 450.

The author's points on the protocol: the link criterion allows only an
identifier or a new classification while the protocol also allows matching on
published values; "partial" is defined more narrowly in some criteria than in
the protocol, and the criterion was followed where it had a rule; it does not
rank Source Data that contradict the Methods, and the Methods were followed; it
does not say what to do when none of a criterion's readings can give the
expected values, and a fourth was adopted as an assumption and put to a reader;
it is unclear whether `data_missing` fits data that are public only in the
supplement, as soma depth is, and those claims were blocked; filling missing
dendritic types from the paper makes a test circular, so
`fig3e-dendritic-type-by-prediction` was judged on the dataset's types alone;
five seeds are costly for a slow analysis, and the four further seeds had 50
repetitions against 500; and seeds are defined per claim, so one claim's seed
served all four classifier claims that share a simulation.
E
cat > summaries/feyerabend-2026-02.md <<'E'
Most differences between marmoset prefrontal cortex and V1 hold in this data, but two main findings do not. Prefrontal excitatory cells have lower input resistance, higher rheobase and wider spikes, and fast-spiking cells also have wider spikes; the reversed input resistance difference in fast-spiking cells just misses significance, because of one V1 cell. Higher prefrontal bursting holds for excitatory but not fast-spiking cells, where the paper's values follow a different burst index from its Methods. UMAP features did not classify marmoset cells better than raw features, though the paper omits its classifier settings. Longer excitatory dendrites in prefrontal cortex narrowly failed the corrected test, and larger fast-spiking axons could not be tested, because many reconstructions are missing.
E
wc -w summaries/feyerabend-2026-02.md docs/pilot-notes/feyerabend-2026-02.md; grep -nEi 'rather|—|\*\*' summaries/feyerabend-2026-02.md docs/pilot-notes/feyerabend-2026-02.md; awk 'length>80' docs/pilot-notes/feyerabend-2026-02.md; git status --short docs summaries attempts claims entries
```

```
117 summaries/feyerabend-2026-02.md
1441 docs/pilot-notes/feyerabend-2026-02.md
1558 total
used, one because of the reading of the criterion, and `fig4d-ap-width-mixed-model`
?? docs/pilot-notes/feyerabend-2026-02.md
?? summaries/feyerabend-2026-02.md
```

**Agent calls Bash**

```bash
python3 - <<'E'
p='docs/pilot-notes/feyerabend-2026-02.md'
s=open(p).read()
s=s.replace("criterion, and `fig4d-ap-width-mixed-model`\nis traced","criterion, and\n`fig4d-ap-width-mixed-model` is traced")
s=s.replace("in reply the index was labelled, the definitions\nwere run and put to a reader, and the spike rule was added, with no outcome\nchanged.","in reply the index was labelled, the definitions\nwere run and put to a reader, and the spike rule was added, none of which\nchanged an outcome.")
open(p,'w').write(s)
E
awk 'length>80' docs/pilot-notes/feyerabend-2026-02.md; cat docs/pilot-notes/feyerabend-2026-02.md
```

```
changed an outcome. With the supplement's time constant `fig4d-ap-width-mixed-model` would
`fig4d-ap-width-mixed-model` is traced with medium confidence to an error in the earlier time constant. The
# feyerabend-2026, Feyerabend et al. 2026, second attempt

Fifteen claims reproduced on the dataset, eight partially and six not
reproduced, and four are blocked for missing data; the five claims that also
use mouse and human cells of the Allen Institute (`with_inputs`) are counted
apart, with two reproduced, one partially and two not reproduced, and the link
claim `etype-labels` is left out of these counts and is partially reproduced.
Ten outcomes rest on an assumption, and `fig3d-ppv` is marked seed sensitive.
The first verification round disagreed with six of the 39 outcomes: the author
changed five from partially to not reproduced (`sfig4c-human-accuracy`,
`fig5c-lpfc-fsi-rheobase-bursts`, `fsi-burst-latency-ahp` and the two dendrite
claims of Figure 6B) and kept `etype-labels` as partial where the verifier had
reproduced. The second round agreed with all 39, and nothing was proposed after
it, so there was no third round. It pins version 0.261007.1914. The paper,
Feyerabend, Pommer et al., "Intrinsic neuronal diversity as a substrate for
cortical area specialization in primate vision" (Nature Communications,
doi:10.1038/s41467-026-73734-5), records neurons by whole-cell patch clamp in
slices of lateral prefrontal cortex (LPFC) and V1 from 51 marmosets, sorts them
[... 97 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import textwrap
p='docs/pilot-notes/feyerabend-2026-02.md'
b=open(p).read().strip().split("\n\n")
open(p,'w').write("\n\n".join([b[0]]+[textwrap.fill(" ".join(x.split()),79,break_on_hyphens=False,break_long_words=False) for x in b[1:]])+"\n")
E
awk 'length>79' docs/pilot-notes/feyerabend-2026-02.md; grep -c '' docs/pilot-notes/feyerabend-2026-02.md; cat summaries/feyerabend-2026-02.md; git status --short docs summaries attempts claims entries
```

```
116
Most differences between marmoset prefrontal cortex and V1 hold in this data, but two main findings do not. Prefrontal excitatory cells have lower input resistance, higher rheobase and wider spikes, and fast-spiking cells also have wider spikes; the reversed input resistance difference in fast-spiking cells just misses significance, because of one V1 cell. Higher prefrontal bursting holds for excitatory but not fast-spiking cells, where the paper's values follow a different burst index from its Methods. UMAP features did not classify marmoset cells better than raw features, though the paper omits its classifier settings. Longer excitatory dendrites in prefrontal cortex narrowly failed the corrected test, and larger fast-spiking axons could not be tested, because many reconstructions are missing.
?? docs/pilot-notes/feyerabend-2026-02.md
?? summaries/feyerabend-2026-02.md
```

**Agent**

I wrote the notes to `docs/pilot-notes/feyerabend-2026-02.md` and the summary to `summaries/feyerabend-2026-02.md`. No other file was changed, and nothing was committed.

# feyerabend-2026, Feyerabend et al. 2026, second attempt

Fifteen claims reproduced on the dataset, eight partially and six not reproduced, and four are blocked for missing data; the five claims that also use mouse and human cells of the Allen Institute (`with_inputs`) are counted apart, with two reproduced, one partially and two not reproduced, and the link claim `etype-labels` is left out of these counts and is partially reproduced. Ten outcomes rest on an assumption, and `fig3d-ppv` is marked seed sensitive. The first verification round disagreed with six of the 39 outcomes: the author changed five from partially to not reproduced (`sfig4c-human-accuracy`, `fig5c-lpfc-fsi-rheobase-bursts`, `fsi-burst-latency-ahp` and the two dendrite claims of Figure 6B) and kept `etype-labels` as partial where the verifier had reproduced. The second round agreed with all 39, and nothing was proposed after it, so there was no third round. It pins version 0.261007.1914. The paper, Feyerabend, Pommer et al., "Intrinsic neuronal diversity as a substrate for cortical area specialization in primate vision" (Nature Communications, doi:10.1038/s41467-026-73734-5), records neurons by whole-cell patch clamp in slices of lateral prefrontal cortex (LPFC) and V1 from 51 marmosets, sorts them into excitatory (EXC), fast-spiking (FSI) and non-fast-spiking (NFSI) cells with a classifier trained on mouse cells, and reports that their intrinsic properties, burst firing and dendrites differ between the two areas. The claims were written from the version of record, its supplement and the feature code (MATFX), without the Source Data. The claims on soma depth and on FSI axons and dendrites could not be tested, nor could the 535 recorded neurons, as the dataset holds only the 483 that passed quality control. No identifier links the files to the paper's cells, so its labels were matched on 18 feature values, which places all 464 labelled cells; `etype-labels` is partial because the criterion's fallback, a new classification, gives 19 and 11 FSI against 22 and 16. EXC cells have lower input resistance in LPFC (209.3 against 471.7 MOhm), higher rheobase and wider action potentials (0.92 against 0.80 ms), the claim on the first two being partial because the V1 rheobase is 30 pA against 25. FSI also have wider action potentials in LPFC, but their input resistance does not differ (corrected p = 0.060), which depends on one V1 cell; with the paper's value for that cell p is 0.032. The burst index is higher in LPFC for EXC but not for FSI (p = 0.17). `fig5b-adaptation` reproduces only with 1 minus the ratio of the last to the first bin, a formula the paper does not give and that fits 78.7% of its per-cell values, while `fig5d-burst-adaptation-correlation` is partial on another measure. Raw features classify marmoset cells better than UMAP features (88.6 against 84.3%), the reverse of the paper, under every forest setting tried, but the paper's settings and scaling are unknown and the record does not call this a clean refutation. The dendrites of EXC cells are longer and have more endings in LPFC, as claimed, but the corrected p is 0.052 with 20 of 31 reconstructions, 5 of 11 in V1, which is weak evidence against the paper. On one median per animal 5 of 19 significant area differences are lost. Round 1 found that a mean burst index had been found by matching the Source Data and must not decide, that the supplement's own definitions of the hero sweep, time constant and fast trough had not been shown, and that the port kept spikes under 1 ms apart; in reply the index was labelled, the definitions were run and put to a reader, and the spike rule was added, none of which changed an outcome. With the supplement's time constant `fig4d-ap-width-mixed-model` would not be met. Round 2 found sentences the outputs did not support, among them that the seven weakly matched cells change no tested comparison and that the failed FSI test depends on two cells, which were corrected; without the seven cells `fig5a-burst-order` would be reproduced. A question on the adaptation formula was answered before round 1 and changed one word of the claim and no outcome; the three on the definitions are open. The attempt was blind, and 15 of 39 outcomes differ from `feyerabend-2026-01`: six blocked claims were tested, five of which the first attempt had no time for, five differ because of how an outcome was labelled on much the same evidence, two because of the cells used, one because of the reading of the criterion, and `fig4d-ap-width-mixed-model` is traced with medium confidence to an error in the earlier time constant. The notebook ran in 27 minutes at first and 34 at the end. The publisher's site returned 503 errors, so the Source Data came from PubMed Central; one re-run took 49 minutes on slow downloads, and the helper now drops and resumes slow connections; and the same re-run moved `fig3d-ppv` across its limit on another processor, so the entry now fixes the instruction set.

Dendritic type and layer are 'NA' in all 278 files recorded in Goettingen, and in the 205 Western files the dendritic type is 'NA' in 95 and the layer in 74, so claims on either cannot be tested on the files for these cells (major). Only 23 of the 45 reconstructions the paper reports are in the dataset, 20 of 31 EXC and 3 of 14 FSI, and a 24th file holds a spiny cell that matches none of the paper's EXC cells (major). The files give neither the paper's cell type nor an identifier found in its Source Data (major), and no soma depth, which the paper reports for 27 cells (major). The other findings on the data are minor. Three files of subject M24G have the location 'NA' where the Source Data have V1. 12 of the 24 reconstructions use SWC type codes from 16 to 29 that nothing explains. `bridge_balance` is in ohms in the files of one Goettingen laboratory and in megaohms in the others, and `bias_current` is in amperes in the files of the Institute for Neuroanatomy and in picoamperes in the others. In that institute's files the stimulus trace includes the holding current, which they do not say. Five sweeps of sub-A24W_ses-20220629T200610 have current steps about 1000 times too large. The description of PyrID is a copy of that of DendriticType, one file has the layer 'S', and the experimenter is 'Unknown' in all Western files. Of the 13 findings of the first attempt 12 are still present; the other, on an unnamed amplifier, was a mistake and is recorded as fixed though nothing in the dataset changed. In the paper, the Source Data hold a mean burst index over sweeps where the Methods define it on the hero sweep, and with that mean FSI also differ between areas (p = 0.017). The supplement and the code define the hero sweep, the time constant and the fast trough differently, the effect size called rank-biserial is the correlation of ranks with area, and the published code cannot give the paper's input resistance for two FSI and compares `bias_current` with its limit whatever the unit. Ten questions are put to the paper's authors: which burst index is shown, whether adaptation is 1 minus the ratio, by what rule 16 cell labels were changed, whether the classification code and the manual sweep flags can be shared, what the 9 amplifier levels of the mixed model are, what counts as a burst at rheobase, which definitions of the three features were used, which sweeps and code version gave the input resistances of the two FSI, and how cells without a layer were treated in choosing the 450.

The author's points on the protocol: the link criterion allows only an identifier or a new classification while the protocol also allows matching on published values; "partial" is defined more narrowly in some criteria than in the protocol, and the criterion was followed where it had a rule; it does not rank Source Data that contradict the Methods, and the Methods were followed; it does not say what to do when none of a criterion's readings can give the expected values, and a fourth was adopted as an assumption and put to a reader; it is unclear whether `data_missing` fits data that are public only in the supplement, as soma depth is, and those claims were blocked; filling missing dendritic types from the paper makes a test circular, so `fig3e-dendritic-type-by-prediction` was judged on the dataset's types alone; five seeds are costly for a slow analysis, and the four further seeds had 50 repetitions against 500; and seeds are defined per claim, so one claim's seed served all four classifier claims that share a simulation.

**Summary**

Most differences between marmoset prefrontal cortex and V1 hold in this data, but two main findings do not. Prefrontal excitatory cells have lower input resistance, higher rheobase and wider spikes, and fast-spiking cells also have wider spikes; the reversed input resistance difference in fast-spiking cells just misses significance, because of one V1 cell. Higher prefrontal bursting holds for excitatory but not fast-spiking cells, where the paper's values follow a different burst index from its Methods. UMAP features did not classify marmoset cells better than raw features, though the paper omits its classifier settings. Longer excitatory dendrites in prefrontal cortex narrowly failed the corrected test, and larger fast-spiking axons could not be tested, because many reconstructions are missing.

## End of run

19 turns, 2 minutes, $1.46 at API prices, result: success.
