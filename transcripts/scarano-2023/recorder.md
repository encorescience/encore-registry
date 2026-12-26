# scarano-2023 · recorder · run 51995549911

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "== $f"; cat $f; done; cat docs/pilot-notes/knierim-2000-02.md; python tools/readme_row.py scarano-2023; ls -la transcripts/scarano-2023 attempts/scarano* summaries | tail -n 40; grep -n -B5 -A25 22312216 targets/dandisets.json
```

**Agent calls Bash**

```bash
cat claims/scarano-2023.yaml; wc attempts/scarano-2023-01.yaml transcripts/scarano-2023/*.md
```

```
<persisted-output>
Output too large (41.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/49a4c31a-e8d3-4830-ade8-f42669208f22/tool-results/b9v3c5t43.txt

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
Output too large (47.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/49a4c31a-e8d3-4830-ade8-f42669208f22/tool-results/bh2zw0b83.txt

Preview (first 2KB):
# Claims for Scarano, Deivarajan Suresh, Tiraboschi, Cabirol, Nouvian, Nowotny & Haase (2023),
# Scientific Reports, "Geosmin suppresses defensive behaviour and elicits unusual neural responses in
# honey bees", on Figshare 22312216.
# Text read: the version of record (PMC9995521, JATS flattened) with its Results, Methods and legends.
# The stored text has neither figures nor the supplement. Figures 1 to 4 and Supplementary Information
# 1 (docx, Supplementary Figures 1 to 7 with legends) were read from the same article's files in the
# PubMed Central open access bucket (pmc-oa-opendata, PMC9995521.1). Supplementary Movies 1 and 2 were
# not viewed; no claim rests on them. All quotes are from the main text.
# Code read: github.com/tnowotny/bee_al_2021 at commit c07d7660ecd85b30ba6b632ebb4cc9aa0b87acd8. It
# holds the antennal lobe model (PyGeNN) and the notebooks for its figures. It holds no analysis code
# for the stinging assay, the EAG or the imaging (the latter "custom MATLAB ... scripts", not linked).
#
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
# protocol as stated in docs/protocol.md. The dataset's files were not looked at. Its title on
# Figshare calls it the research data for this paper. The registry's match record says it has three
# parts, the stinging assay, the EAG and the calcium imaging; the modelling is in the code above.
[... 9 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/scarano-2023-01.yaml"
}
```

**Agent calls Read**

```json
{
 "file_path": "transcripts/scarano-2023/author-report.md"
}
```

```
1	The attempt on scarano-2023 is finished: 32 claims tested, 27 reproduced, 5 partially reproduced, none blocked. The entry passes `check`, all three notebooks ran from a clean environment, and the handover package is built. I have not verified my own work or committed anything.
2	
3	## 1. Outcomes
4	
5	"(A)" marks an outcome that rests on a stated assumption.
6	
7	| Claim | Outcome | Main result |
8	|---|---|---|
9	| fig1b-iaa-increases-stinging | reproduced (A) | 14.6% to 50.0% |
10	| fig1b-geosmin-alone-no-effect | reproduced | 10.4% and 14.6% against 14.6% |
11	| fig1b-low-geosmin-suppresses-iaa-stinging | reproduced (A) | 25.0%, corrected p = 0.026 |
12	| fig1b-low-geosmin-mixture-like-control | reproduced | p = 0.27 |
13	| fig1b-high-geosmin-no-suppression | reproduced | 43.8%, p = 0.60 |
14	| fig1b-high-geosmin-above-control | reproduced | p = 0.005 |
15	| fig2b-geosmin-dose-response | reproduced | p = 0.0015 or less |
16	| fig2b-low-geosmin-not-detected | reproduced | p = 1 |
17	| fig2c-iaa3-mixtures-increase | reproduced | p = 0.009 or less |
18	| fig2c-iaa3-geo6-not-significant | reproduced | mean 0.944, p = 0.94 |
19	| fig2d-geo5-reduces-iaa-response | reproduced | mean 0.971, p = 0.014 |
20	| figs1c-most-bees-reduced | **partial** | 16 of 24 bees plus 3 rounding ties; the paper has 18 |
[... 69 more lines not kept]
```

```
1	schema_version: 3
2	id: scarano-2023-01
3	datasets:
4	- archive: figshare
5	  id: '22312216'
6	  version: '1'
7	  doi: 10.25377/sussex.22312216.v1
8	  relation: primary
9	paper: doi:10.1038/s41598-023-30796-5
10	date: 2026-12-26
11	entry: scarano-2023
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 1030 more lines not kept]
```

**Agent calls Bash**

```bash
D=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/49a4c31a-e8d3-4830-ade8-f42669208f22/tool-results; head -c 24000 $D/b9v3c5t43.txt
```

```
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
PD logged at home with the Tappy app, passes them through LDA and an
[... 313 more lines not kept]
```

**Agent calls Bash**

```bash
D=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/49a4c31a-e8d3-4830-ade8-f42669208f22/tool-results; tail -c +24001 $D/b9v3c5t43.txt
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
[... 238 more lines not kept]
```

**Agent calls Bash**

```bash
D=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/49a4c31a-e8d3-4830-ade8-f42669208f22/tool-results; head -c 25000 $D/bh2zw0b83.txt
```

```
# Claims for Scarano, Deivarajan Suresh, Tiraboschi, Cabirol, Nouvian, Nowotny & Haase (2023),
# Scientific Reports, "Geosmin suppresses defensive behaviour and elicits unusual neural responses in
# honey bees", on Figshare 22312216.
# Text read: the version of record (PMC9995521, JATS flattened) with its Results, Methods and legends.
# The stored text has neither figures nor the supplement. Figures 1 to 4 and Supplementary Information
# 1 (docx, Supplementary Figures 1 to 7 with legends) were read from the same article's files in the
# PubMed Central open access bucket (pmc-oa-opendata, PMC9995521.1). Supplementary Movies 1 and 2 were
# not viewed; no claim rests on them. All quotes are from the main text.
# Code read: github.com/tnowotny/bee_al_2021 at commit c07d7660ecd85b30ba6b632ebb4cc9aa0b87acd8. It
# holds the antennal lobe model (PyGeNN) and the notebooks for its figures. It holds no analysis code
# for the stinging assay, the EAG or the imaging (the latter "custom MATLAB ... scripts", not linked).
#
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
# protocol as stated in docs/protocol.md. The dataset's files were not looked at. Its title on
# Figshare calls it the research data for this paper. The registry's match record says it has three
# parts, the stinging assay, the EAG and the calcium imaging; the modelling is in the code above.
#
# The data the paper used. Forager honey bees (Apis mellifera ligustica), Rovereto, Italy. Geo is
# geosmin, IAA is isoamyl acetate, MO is mineral oil (solvent control). Concentrations are vol/vol.
#   Stinging assay: dyads of bees, six odour groups (MO, Geo 10^-6, Geo 10^-3, IAA 10^-1, IAA 10^-1 +
[... 354 more lines not kept]
```

**Agent calls Bash**

```bash
D=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/49a4c31a-e8d3-4830-ade8-f42669208f22/tool-results; tail -c +25001 $D/bh2zw0b83.txt
```

```
Results, Projection neuron responses, paragraph 2; Figure 3a and its legend
  quote: Differences between Geosmin 10 –6 and 10 –3 are significant for glomerulus 19 ( t (2) = − 12.1, p
    = 0.013) and glomerulus 36 ( t (13) = − 2.2, p = 0.047)
  statistics:
  - about: glomerulus 19
    test: paired t-test
    statistic: t(2) = -12.1
    p: 0.013
    corrected: FDR
    n: 3 bees
  - about: glomerulus 36
    test: paired t-test
    statistic: t(13) = -2.2
    p: 0.047
    corrected: FDR
    n: 14 bees
  expected:
  - quantity: absolute t, glomerulus 19, Geo 10^-6 against Geo 10^-3
    value: 12.1
    tolerance: 1.21
[... 312 more lines not kept]
```

**Agent calls Bash**

```bash
ls transcripts/scarano-2023; cat transcripts/scarano-2023/verifier-2-report.md; ls -t summaries | head -3 | sed 's|^|summaries/|' | xargs tail -n +1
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
## 1. Outcomes and assumptions

The claims file has 32 claims and the attempt record has 32 outcomes for the same ids: 27 reproduced and 5 partially reproduced. **I agree with all 32.** Cells are 0-based positions in the round-2 notebooks: `data_`, `model_odours_` (MO) and `model_scans_` (MS).

**Partial outcomes**

[... 83 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/scarano-2023/verifier-1-report.md; for f in transcripts/scarano-2023/*-report.md; do case $f in *author-report.md|*verifier-*) ;; *) echo "== $f"; cat $f;; esac; done
```

```
## A. Outcomes

All 32 claims in the claims file are tested, and the notebooks treat none as blocked. Cell numbers refer to `data_` for Figures 1–3, `model_odours_` (MO) and `model_scans_` (MS).

| Claim | Outcome | Reason |
|---|---|---|
| fig1b-iaa-increases-stinging | reproduced | 14.6% and 50.0%, both in tolerance. p = 0.0004 uncorrected, 0.0018 under both FDR families (cells 13, 15). Also holds on all 324 dyads. |
| fig1b-geosmin-alone-no-effect | reproduced | 10.4% and 14.6% against 14.6%; FDR-15 p = 0.60 and 1.0 (cell 17). |
| fig1b-low-geosmin-suppresses-iaa-stinging | reproduced | 25.0% against 50.0%; p = 0.012 uncorrected, 0.026 FDR-15, 0.020 FDR-5 (cell 19). On all 324 dyads the test holds, but 20.6% is outside the tolerance. |
| fig1b-low-geosmin-mixture-like-control | reproduced | +10.4 points; FDR-15 p = 0.27, uncorrected p = 0.20 (cell 21). |
| fig1b-high-geosmin-no-suppression | reproduced | 43.8% is inside 40 ± 4; FDR-15 p = 0.60 against IAA (cell 23). |
| fig1b-high-geosmin-above-control | reproduced | 43.8% against 14.6%; p = 0.002 uncorrected, 0.005 FDR (cell 25). |
| fig2b-geosmin-dose-response | reproduced | Geo 10^-4 and 10^-3 are above MO under both readings (p ≤ 0.0015). Means rise 1.47, 3.85, 7.35 (cell 29). |
| fig2b-low-geosmin-not-detected | reproduced | Dunn p = 1 for both concentrations under both readings (cell 31). |
| fig2c-iaa3-mixtures-increase | reproduced | Means 1.30 (p = 0.009) and 1.83 (p = 2e-8) (cell 33). |
| fig2c-iaa3-geo6-not-significant | reproduced | Mean 0.944, p = 0.94 (cell 35). |
| fig2d-geo5-reduces-iaa-response | reproduced | Mean 0.971, Dunn p = 0.014 (cell 37). |
| figs1c-most-bees-reduced | partially_reproduced | 16 bees are strictly lower, just below the band of 16.2–19.8. Three bees are tied at the file's rounding, so the true count lies between 16 and 19 and includes the paper's 18 (cell 39). The criterion defines no partial outcome; this is my judgment. |
| fig2d-geo6-geo4-not-significant | reproduced | Ge
[... 180 more lines not kept]
```

**Agent calls Bash**

```bash
grep -il "22312216" targets/* ; python3 - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
print(type(d),list(d)[:5] if isinstance(d,dict) else d[0])
def w(o,p=''):
    if isinstance(o,dict):
        for k,v in o.items():
            if '22312216' in str(k): print(p,k,v)
            w(v,p+'/'+str(k))
    elif isinstance(o,list):
        for x in o:
            if isinstance(x,dict) and '22312216' in json.dumps(x) and len(json.dumps(x))<8000: print(p,json.dumps(x,indent=1))
            else: w(x,p)
w(d)
E
git status --short | head; for i in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do wc -w $i; done
```

```
targets/figshare.json
<class 'dict'> ['schema_version', 'generated', 'source', 'counts', 'targets']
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
1134 docs/pilot-notes/adams-2017-01.md
1230 docs/pilot-notes/aimon-2019-01.md
1255 docs/pilot-notes/alasfour-2024-01.md
1196 docs/pilot-notes/allen-2026-01.md
1459 docs/pilot-notes/alonso-2020-01.md
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
d=json.load(open('targets/figshare.json'))
for t in d['targets']:
    if '22312216' in json.dumps(t): print(json.dumps(t,indent=1)[:4000])
E
grep -c catalystneuro targets/figshare.json targets/dandisets.json; grep -n "36 extra\|17 August\|hung\|hang" attempts/scarano-2023-01.yaml | head
```

```
{
 "id": "22312216",
 "name": "Research data for paper \"Geosmin suppresses defensive behaviour and elicits unusual neural responses in honey bees\"",
 "url": "https://sussex.figshare.com/articles/dataset/Research_data_for_paper_Geosmin_suppresses_defensive_behaviour_and_elicits_unusual_neural_responses_in_honey_bees_/22312216",
 "doi": "10.25377/sussex.22312216.v1",
 "published_version": "1",
 "versions": 1,
 "item_type": "dataset",
 "published": "2023-03-24",
 "license": "https://creativecommons.org/licenses/by/4.0/",
 "asset_count": 4,
 "size_gb": 0.002,
 "data_standards": [
  "CSV",
  "text"
 ],
 "files": [
  {
   "path": "Bee_Aggression_Behaviour.csv",
   "size": 19016,
[... 61 more lines not kept]
```

**Agent calls Bash**

```bash
cat > docs/pilot-notes/scarano-2023-01.md <<'E'
# scarano-2023, Scarano et al. 2023

Twenty-two claims reproduced on the dataset and four partially, with none not
reproduced and none blocked; the six claims on the antennal lobe model, whose
code is on GitHub (`data: elsewhere`), are counted apart, with five reproduced
and one partially. Five outcomes rest on an assumption:
`fig1b-iaa-increases-stinging` and `fig1b-low-geosmin-suppresses-iaa-stinging`,
that the paper's sample is the 288 dyads of the days on which all six odour
groups were tested; `figs1f-mixture-below-sum`, that the additive expectation is
(IAA + Geo) / IAA; and `fig3a-glomeruli-19-36-geosmin-concentration` and
`fig3b-geo3-changes-iaa-response`, that the 3 s stimulus is frames 31 to 60, as
the README defines it. Both verification rounds agreed with all 32 outcomes and
nothing was proposed after the second, so there was no third round. It pins
version 1, the only version. The paper, Scarano, Deivarajan Suresh, Tiraboschi,
Cabirol, Nouvian, Nowotny and Haase, "Geosmin suppresses defensive behaviour and
elicits unusual neural responses in honey bees" (Scientific Reports), reports
that geosmin at 10^-6 lowers the stinging that the alarm pheromone component
isoamyl acetate (IAA) evokes while 10^-3 does not, that the antenna's response
(EAG) to geosmin grows with concentration, that projection neurons respond to
geosmin at 10^-6 in many glomeruli and hardly at 10^-3, and that a model
explains this by a broad receptor profile. The claims were written from the
version of record, its figures and its supplement; no analysis code is linked
for the stinging, EAG or imaging data. All six stinging claims reproduce: 14.6%
of dyads sting with mineral oil, 50.0% with IAA, 25.0% with geosmin 10^-6 added
(FDR p = 0.026) and 43.8% with 10^-3. On all 324 dyads the tests still hold, but
the control (13.0%) and the 10^-6 mixture (20.6%) leave the tolerance. Seven of
the eight EAG claims reproduce; `figs1c-most-bees-reduced` is partial, with 16
of 24 bees reduced against the paper's 18 and three tied by the file's rounding.
In the imaging, `fig3a-geosmin-broader-than-floral` is partial, as geosmin has
14 responding glomeruli but two floral odours have 6 where the paper allows 4,
and a higher bar (1.79%) would meet the criterion;
`fig3a-geosmin-high-response-vanishes` is partial, as the mean response falls to
a ratio of 0.441 but is smaller in only 6 of 10 glomeruli; and glomerulus 19 has
t = 8.81 against the printed 12.1, which frames 30 to 60 would give (12.12).
`fig3a-geosmin-low-response-map` reproduces on weak evidence, since eight of the
nine glomeruli not listed also pass its peak test, and the similarity across
bees (median correlation 0.720) rests on glomeruli 28 and 36 (0.071 without
them). The imaging differences are significant only without correction: none
survives FDR over the 19 glomeruli of a comparison (smallest corrected p 0.22).
The model was rewritten in numba, as PyGeNN 4 is not on PyPI.
`figs7-overlap-sets-interaction` holds only with k2 at 0.003 kHz, and
`fig4e-model-patterns-like-imaging` is partial because the strongest tenth of
the glomeruli lose 36 to 45 Hz with geosmin 10^-3 where the criterion asks for a
gain; with the strongest 3 or 5 it would hold in ten of ten runs. The criterion
ranks glomeruli by IAA alone where the paper names both odours, and a reader is
asked about this in `questions/scarano-2023.yaml`. Round 1 raised that cutoff,
the averaging frames, the weak peak test and the EAG ties; in reply a table of
gain by rank, per-bee differences for glomeruli 43 and 27 and the p of every
printed t were added. Round 2 found sentences the outputs did not support, among
them that neighbouring windows were shown for five imaging claims where they
were not; these windows and the receptor reset variant of figs7 were then run,
and no outcome changed. The final clean run of the author's session took 31 s,
29 min and 18 min for the three notebooks, and a hung entry check cost one hour.
In the second revision the first full run failed, as the 100-odour notebook
passed the 60-minute limit on a slower machine; the simulator was made faster
with identical results in the comparisons made, and that notebook then took 56
min.

Glomerulus 43 is in 4 bees (5, 9, 11, 14), while the paper's test for it has
t(6), so 7 bees; a glomerulus 27, which the paper does not name, is also in 4
bees (6, 9, 11, 13), and bees 9 and 11 have both labels, so it is not 43 under
another name. Neither count is explained, and the data cannot show whether the
labels or the paper's numbers are wrong (major). The other findings on the
dataset are minor. The stinging file has 324 dyads where the paper has 288; the
36 extra ones are from 14, 17, 18 and 19 August 2020, when only the control, IAA
and IAA + Geo 10^-6 groups were tested, and nothing marks or explains them. Only
averages over the ten repetitions are deposited for the EAG and the imaging,
without the EAG traces, the single trials or the side of each antenna. The EAG
amplitudes are rounded to three significant digits, so the paper's count of 18
of 24 bees can only be bounded (16 to 19). The imaging file lacks the response
of bee 13, glomerulus 27, to Geo 10^-6 and has 1719 rows where the README says
1720. The README also gives 1 s periods where the curves have 3 s, codes
Response as 1, 2 and 2 where the file has 1, 0 and -1, names the mixtures
differently from the file and counts 325 dyads. In the paper, the Methods give
48 bees per group where the legend and the file give 48 dyads, stinging with IAA
+ Geo 10^-3 is 40% in the text and 43.8% in the file, k2 of the model's geosmin
is 0.003 kHz in the Methods and the code and 0.03 kHz in the Results, several
printed imaging p-values are larger than their printed t gives, and
Supplementary Fig. 1a marks the EAG to geosmin 10^-5 as significant where the
text does not and the data give p = 1. In the code, the receptor counts printed
in `figure2.ipynb` agree within 1% with the rewrite only if all receptors are
reset when the odour stops, which the Methods do not describe, and the averaging
window of `figure3.ipynb` runs from 0.6 s before to 2.4 s after odour onset
where the legends say the average is over the odour. Five questions are put to
the paper's authors: which dyads were used and why the 36 were left out, which
frames were averaged, over which tests the FDR correction was made, what
threshold counts as a response, and how the additive value treats the solvent
response.

The author's points on the protocol: the long-literal pattern of `entry.py
check` can hang, and stalled for an hour on a list of 15 six-digit numbers;
rewriting the paper's code when it cannot be locked is not covered, and was
recorded as a deviation; one rule calls a claim reproduced if any reading
matches while another asks for one reading as an assumption, and the first was
used only for readings the criterion names; the protocol asks for five seeds
where some criteria ask for ten runs, and ten were used there; values tied by
rounding have no rule, and `figs1c-most-bees-reduced` was called partial with
the possible range given; any text edit forces a full rerun, 47 minutes for one
sentence, which hashing only the code cells would avoid; and three claims share
the same model runs, so the seed was taken from the claim that defines them.
E
cat > summaries/scarano-2023-01.md <<'E'
The paper's behavioural and antennal findings held up in this data, while its main imaging findings held only in part. A low dose of geosmin cut stinging evoked by the alarm pheromone component isoamyl acetate from 50% to 25% of trials, and a high dose did not. The antenna's response to geosmin grew with concentration, as reported. In projection neurons, geosmin activated more glomeruli than floral odours and its response weakened at high concentration, but less clearly than described, most likely because the paper gives no threshold for a response and no measure of its disappearance. The antennal lobe model, rerun from a rewrite of the authors' code, reproduced the rise and fall of the geosmin response and its dependence on broad receptor tuning.
E
wc -w docs/pilot-notes/scarano-2023-01.md summaries/scarano-2023-01.md
grep -niE "rather|—|\*\*" docs/pilot-notes/scarano-2023-01.md summaries/scarano-2023-01.md; awk 'length>80' docs/pilot-notes/scarano-2023-01.md; git status --short docs summaries attempts entries claims
grep -n -i "alarm" claims/scarano-2023.yaml attempts/scarano-2023-01.yaml transcripts/scarano-2023/*-report.md | head
```

```
1257 docs/pilot-notes/scarano-2023-01.md
 124 summaries/scarano-2023-01.md
1381 total
?? docs/pilot-notes/scarano-2023-01.md
?? summaries/scarano-2023-01.md
```

**Agent**

The draft summary is over 120 words, and both files call isoamyl acetate an alarm pheromone component, which none of the sources say. I'm fixing both.

**Agent calls Bash**

```bash
python3 - <<'E'
p='docs/pilot-notes/scarano-2023-01.md'
s=open(p).read()
a="""that geosmin at 10^-6 lowers the stinging that the alarm pheromone component
isoamyl acetate (IAA) evokes while 10^-3 does not,"""
assert a in s
s=s.replace(a,"""that geosmin at 10^-6 lowers the stinging that isoamyl acetate (IAA) evokes
while 10^-3 does not,""")
open(p,'w').write(s)
E
cat > summaries/scarano-2023-01.md <<'E'
The paper's stinging and antennal findings held up in this data, while its main imaging findings held only in part. A low dose of geosmin cut the stinging evoked by isoamyl acetate from 50% to 25% of trials, and a high dose did not. The antenna's response to geosmin grew with concentration, as reported. In projection neurons, geosmin activated more glomeruli than floral odours and its response weakened at high concentration, but less clearly than described, most likely because the paper gives no threshold for a response. The antennal lobe model, rewritten from the authors' code, reproduced the rise and fall of the geosmin response and its dependence on broad receptor tuning.
E
wc -w summaries/scarano-2023-01.md; awk 'length>80' docs/pilot-notes/scarano-2023-01.md; grep -ni alarm docs/pilot-notes/scarano-2023-01.md; git diff --stat; cat docs/pilot-notes/scarano-2023-01.md
```

```
112 summaries/scarano-2023-01.md
# scarano-2023, Scarano et al. 2023

Twenty-two claims reproduced on the dataset and four partially, with none not
reproduced and none blocked; the six claims on the antennal lobe model, whose
code is on GitHub (`data: elsewhere`), are counted apart, with five reproduced
and one partially. Five outcomes rest on an assumption:
`fig1b-iaa-increases-stinging` and `fig1b-low-geosmin-suppresses-iaa-stinging`,
that the paper's sample is the 288 dyads of the days on which all six odour
groups were tested; `figs1f-mixture-below-sum`, that the additive expectation is
(IAA + Geo) / IAA; and `fig3a-glomeruli-19-36-geosmin-concentration` and
`fig3b-geo3-changes-iaa-response`, that the 3 s stimulus is frames 31 to 60, as
the README defines it. Both verification rounds agreed with all 32 outcomes and
nothing was proposed after the second, so there was no third round. It pins
version 1, the only version. The paper, Scarano, Deivarajan Suresh, Tiraboschi,
Cabirol, Nouvian, Nowotny and Haase, "Geosmin suppresses defensive behaviour and
elicits unusual neural responses in honey bees" (Scientific Reports), reports
that geosmin at 10^-6 lowers the stinging that isoamyl acetate (IAA) evokes
while 10^-3 does not, that the antenna's response
(EAG) to geosmin grows with concentration, that projection neurons respond to
[... 81 more lines not kept]
```

**Agent**

`targets/dandisets.json` has no entry for this dataset. I took the `catalystneuro` field from `targets/figshare.json`, where it is empty, so the notes leave out the conversion sentence. Only the two files below were added, and nothing was committed.

`docs/pilot-notes/scarano-2023-01.md`:

# scarano-2023, Scarano et al. 2023

Twenty-two claims reproduced on the dataset and four partially, with none not reproduced and none blocked; the six claims on the antennal lobe model, whose code is on GitHub (`data: elsewhere`), are counted apart, with five reproduced and one partially. Five outcomes rest on an assumption: `fig1b-iaa-increases-stinging` and `fig1b-low-geosmin-suppresses-iaa-stinging`, that the paper's sample is the 288 dyads of the days on which all six odour groups were tested; `figs1f-mixture-below-sum`, that the additive expectation is (IAA + Geo) / IAA; and `fig3a-glomeruli-19-36-geosmin-concentration` and `fig3b-geo3-changes-iaa-response`, that the 3 s stimulus is frames 31 to 60, as the README defines it. Both verification rounds agreed with all 32 outcomes and nothing was proposed after the second, so there was no third round. It pins version 1, the only version. The paper, Scarano, Deivarajan Suresh, Tiraboschi, Cabirol, Nouvian, Nowotny and Haase, "Geosmin suppresses defensive behaviour and elicits unusual neural responses in honey bees" (Scientific Reports), reports that geosmin at 10^-6 lowers the stinging that isoamyl acetate (IAA) evokes while 10^-3 does not, that the antenna's response (EAG) to geosmin grows with concentration, that projection neurons respond to geosmin at 10^-6 in many glomeruli and hardly at 10^-3, and that a model explains this by a broad receptor profile. The claims were written from the version of record, its figures and its supplement; no analysis code is linked for the stinging, EAG or imaging data. All six stinging claims reproduce: 14.6% of dyads sting with mineral oil, 50.0% with IAA, 25.0% with geosmin 10^-6 added (FDR p = 0.026) and 43.8% with 10^-3. On all 324 dyads the tests still hold, but the control (13.0%) and the 10^-6 mixture (20.6%) leave the tolerance. Seven of the eight EAG claims reproduce; `figs1c-most-bees-reduced` is partial, with 16 of 24 bees reduced against the paper's 18 and three tied by the file's rounding. In the imaging, `fig3a-geosmin-broader-than-floral` is partial, as geosmin has 14 responding glomeruli but two floral odours have 6 where the paper allows 4, and a higher bar (1.79%) would meet the criterion; `fig3a-geosmin-high-response-vanishes` is partial, as the mean response falls to a ratio of 0.441 but is smaller in only 6 of 10 glomeruli; and glomerulus 19 has t = 8.81 against the printed 12.1, which frames 30 to 60 would give (12.12). `fig3a-geosmin-low-response-map` reproduces on weak evidence, since eight of the nine glomeruli not listed also pass its peak test, and the similarity across bees (median correlation 0.720) rests on glomeruli 28 and 36 (0.071 without them). The imaging differences are significant only without correction: none survives FDR over the 19 glomeruli of a comparison (smallest corrected p 0.22). The model was rewritten in numba, as PyGeNN 4 is not on PyPI. `figs7-overlap-sets-interaction` holds only with k2 at 0.003 kHz, and `fig4e-model-patterns-like-imaging` is partial because the strongest tenth of the glomeruli lose 36 to 45 Hz with geosmin 10^-3 where the criterion asks for a gain; with the strongest 3 or 5 it would hold in ten of ten runs. The criterion ranks glomeruli by IAA alone where the paper names both odours, and a reader is asked about this in `questions/scarano-2023.yaml`. Round 1 raised that cutoff, the averaging frames, the weak peak test and the EAG ties; in reply a table of gain by rank, per-bee differences for glomeruli 43 and 27 and the p of every printed t were added. Round 2 found sentences the outputs did not support, among them that neighbouring windows were shown for five imaging claims where they were not; these windows and the receptor reset variant of figs7 were then run, and no outcome changed. The final clean run of the author's session took 31 s, 29 min and 18 min for the three notebooks, and a hung entry check cost one hour. In the second revision the first full run failed, as the 100-odour notebook passed the 60-minute limit on a slower machine; the simulator was made faster with identical results in the comparisons made, and that notebook then took 56 min.

Glomerulus 43 is in 4 bees (5, 9, 11, 14), while the paper's test for it has t(6), so 7 bees; a glomerulus 27, which the paper does not name, is also in 4 bees (6, 9, 11, 13), and bees 9 and 11 have both labels, so it is not 43 under another name. Neither count is explained, and the data cannot show whether the labels or the paper's numbers are wrong (major). The other findings on the dataset are minor. The stinging file has 324 dyads where the paper has 288; the 36 extra ones are from 14, 17, 18 and 19 August 2020, when only the control, IAA and IAA + Geo 10^-6 groups were tested, and nothing marks or explains them. Only averages over the ten repetitions are deposited for the EAG and the imaging, without the EAG traces, the single trials or the side of each antenna. The EAG amplitudes are rounded to three significant digits, so the paper's count of 18 of 24 bees can only be bounded (16 to 19). The imaging file lacks the response of bee 13, glomerulus 27, to Geo 10^-6 and has 1719 rows where the README says 1720. The README also gives 1 s periods where the curves have 3 s, codes Response as 1, 2 and 2 where the file has 1, 0 and -1, names the mixtures differently from the file and counts 325 dyads. In the paper, the Methods give 48 bees per group where the legend and the file give 48 dyads, stinging with IAA + Geo 10^-3 is 40% in the text and 43.8% in the file, k2 of the model's geosmin is 0.003 kHz in the Methods and the code and 0.03 kHz in the Results, several printed imaging p-values are larger than their printed t gives, and Supplementary Fig. 1a marks the EAG to geosmin 10^-5 as significant where the text does not and the data give p = 1. In the code, the receptor counts printed in `figure2.ipynb` agree within 1% with the rewrite only if all receptors are reset when the odour stops, which the Methods do not describe, and the averaging window of `figure3.ipynb` runs from 0.6 s before to 2.4 s after odour onset where the legends say the average is over the odour. Five questions are put to the paper's authors: which dyads were used and why the 36 were left out, which frames were averaged, over which tests the FDR correction was made, what threshold counts as a response, and how the additive value treats the solvent response.

The author's points on the protocol: the long-literal pattern of `entry.py check` can hang, and stalled for an hour on a list of 15 six-digit numbers; rewriting the paper's code when it cannot be locked is not covered, and was recorded as a deviation; one rule calls a claim reproduced if any reading matches while another asks for one reading as an assumption, and the first was used only for readings the criterion names; the protocol asks for five seeds where some criteria ask for ten runs, and ten were used there; values tied by rounding have no rule, and `figs1c-most-bees-reduced` was called partial with the possible range given; any text edit forces a full rerun, 47 minutes for one sentence, which hashing only the code cells would avoid; and three claims share the same model runs, so the seed was taken from the claim that defines them.

`summaries/scarano-2023-01.md`:

The paper's stinging and antennal findings held up in this data, while its main imaging findings held only in part. A low dose of geosmin cut the stinging evoked by isoamyl acetate from 50% to 25% of trials, and a high dose did not. The antenna's response to geosmin grew with concentration, as reported. In projection neurons, geosmin activated more glomeruli than floral odours and its response weakened at high concentration, but less clearly than described, most likely because the paper gives no threshold for a response. The antennal lobe model, rewritten from the authors' code, reproduced the rise and fall of the geosmin response and its dependence on broad receptor tuning.

## End of run

15 turns, 1 minutes, $1.10 at API prices, result: success.
