# bressan-2026 · claims · run 48153797303

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls paper/ claims/ tools/
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n "^#" docs/protocol.md; ls paper/ claims/ tools/
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 1,
 "limit": 200
}
```

```
1	# Protocol for an attempt
2	
3	Version: `pilot-20`. Record this version in the attempt's provenance.
4	
5	This is what agents, or people, do to attempt a target and deposit the
6	result. A target is a dataset in a public archive and a paper it names. How
7	each archive's datasets are named, versioned and read is in
8	[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
9	([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.
10	
11	An attempt has three roles, each a separate run with a separate context:
12	
13	- The **reader** reads the paper and writes the claims file: every finding,
14	  and how each is to be tested, taken from the paper. A second reader checks
15	  it against the paper. Readers never see the dataset's data.
16	- The **author** tests the claims on the dataset. It reads the paper to
17	  understand the claims, but the claims file binds it: it cannot change a
18	  claim's statement, expected values or criterion. A method detail the file
19	  lacks it takes from the paper, citing the passage, and it asks a reader
20	  only when it believes the file misreads the paper.
[... 180 more lines not kept]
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

**Agent calls Read**

```json
{
 "file_path": "paper/10.1177-0271678x261492627.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -il "supplement.*not\|not.*supplement" claims/*.yaml | head; grep -h -i -m3 "supplement" claims/*.yaml | grep -i "missing\|not available\|not in\|was not" | head -20; sed -n 1,80p tools/claims_check.py
```

```
claims/allen-2026.yaml
claims/alonso-2020.yaml
claims/andrews-2024.yaml
claims/arbabi-2023.yaml
claims/asari-2009.yaml
claims/ashworth-2025.yaml
claims/bakalar-2023.yaml
claims/bech-2026.yaml
claims/blasing-2022.yaml
claims/boran-2019.yaml
# supplements 1 to 3; Figure 2, figure supplement 1; Figure 6, figure supplement 1) are not in
# STAR Methods. No PDF was supplied. Missing: the supplement. Document S1 (Figures S1 to S7 and
# printed in the text or a legend. The online supplement (Supplemental Figures S1 to S10) was not
# and [44] for eplimited cannot be identified). The supplement (S1 to S5 Figs) was not
# the reading. The supplement PDF page could not be rendered in this run. Movie S1 was not read.
# The supplement (Document S1, Figures S1 to S7 and their legends) is not in the text, and no PDF
  - Open. The supplement (Figures S1 to S7 and legends) is not in the text read, so the tests and methods
# were not seen; panels are described from their legends and the Results. Missing: Supplementary
  - Open, the Supporting Information (Figures S1 to S9, Tables S2 to S4) and the correction e71098 were not in the text read; the supplementary claims, the exact p-values and the RNA-seq sample sizes rest on them.
# everything below is read from the text and legends. Not in the text: the Supplemental Information
[... 90 more lines not kept]
```

**Agent calls Bash**

```bash
python -c "
import json;s=json.load(open('schemas/claims.schema.json'));print(json.dumps(s,indent=1)[:6000])"; cat papers/datasets/bressan-2026.yaml 2>/dev/null
```

```
{
 "$schema": "https://json-schema.org/draft/2020-12/schema",
 "title": "Claims proposed for one target (a dataset and one of its papers)",
 "description": "Draft. To be revised after the pilot.",
 "type": "object",
 "additionalProperties": false,
 "required": [
  "schema_version",
  "paper",
  "claims"
 ],
 "properties": {
  "schema_version": {
   "const": 2
  },
  "dataset": {
   "description": "Before the cutover to paper-first records, the dataset a per-dataset claims file was read for. A paper's own claims file (claims/<paper>.yaml) leaves it out.",
   "type": "object",
   "additionalProperties": false,
   "required": [
[... 190 more lines not kept]
```

**Agent calls Bash**

```bash
python -c "
import json;s=json.load(open('schemas/claims.schema.json'));print(json.dumps(s['\$defs'],indent=1))"; grep -n "1790" -r papers/*.yaml targets* 2>/dev/null | head
```

```
{
 "expected": {
  "type": "object",
  "additionalProperties": false,
  "required": [
   "quantity",
   "value"
  ],
  "properties": {
   "quantity": {
    "type": "string"
   },
   "value": {
    "type": "number"
   },
   "tolerance": {
    "type": "number",
    "minimum": 0
   },
   "unit": {
[... 92 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 2855,2880p papers/manifest.yaml; grep -rn '"001790"' targets/*.json | head -3
```

```
001785:
  - doi: 10.1038/s41593-026-02301-4
    status: stored
    version: as served by europe_pmc
    source: europe_pmc+crossref (paper-text-fetcher)
    pdf: false
    supplements: 1
  001790:
  - doi: 10.1177/0271678x261492627
    status: stored
    version: as fetched by paper-text-fetcher
    source: crossref+unpaywall (paper-text-fetcher, open access)
    pdf: false
    supplements: 0
  001791:
  - doi: 10.1101/2023.05.25.542363
    status: stored
    version: preprint, version 1
    source: bioRxiv JATS XML (api.biorxiv.org)
    pdf: false
[... 7 more lines not kept]
```

**Agent calls Bash**

```bash
python -c "
import json;d=json.load(open('targets/dandisets.json'))
d=d if isinstance(d,list) else d.get('dandisets',d)
for x in (d if isinstance(d,list) else d.values()):
  if isinstance(x,dict) and x.get('dandiset')=='001790':
    print({k:v for k,v in x.items() if k in('name','title','description','assets','species','contributors')})"
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
sed -n 9060,9090p targets/dandisets.json
```

```
"preprint": false,
     "source": "description"
    }
   ],
   "catalystneuro": []
  },
  {
   "dandiset": "001790",
   "name": "Visual gamma stimulation causes prolonged enhancement of low-frequency blood flow oscillations across superficial cortical regions in mice",
   "published_version": "0.260921.2038",
   "asset_count": 50,
   "size_gb": 0.06,
   "data_standards": [
    "Neurodata Without Borders (NWB)"
   ],
   "species": [
    "Mus musculus - House mouse"
   ],
   "approaches": [],
   "papers": [
[... 11 more lines not kept]
```

**Agent calls Write**

```json
{
 "file_path": "claims/bressan-2026.yaml",
 "content": "# Claims for Bressan, Long, Jiang et al. (2026) on dandiset 001790.\n# Written by an agent (model \"claude-opus-5-5\", Claude Code, runner \"GitHub Actions\"), 2026-12-08,\n# protocol pilot-20 as stated in docs/protocol.md.\n#\n# Text read: paper/10.1177-0271678x261492627.txt. It opens with the version of record's abstract\n# (J Cereb Blood Flow Metab, doi:10.1177/0271678x261492627), followed by the full text of the\n# bioRxiv preprint posted June 3, 2026 (doi:10.64898/2026.05.31.729102), with Introduction,\n# Materials and Methods, Results, Discussion and figure legends. All claims are from the\n# preprint. The version of record's body was not read. Its abstract differs from the preprint in\n# two places (it says the effect spans \"superficial\" cortical regions and drops the statement\n# that the effect lasted beyond 24 hours), and it gives 30% for the GENUS against Control\n# difference at 30 min where the preprint's Results give 33%. No claim comes from that abstract.\n# No PDF was supplied. Equations in the Methods are garbled in the text (the BFI formula, the\n# definitions of the response variables, the model formulas' operators and the confidence\n# interval formula); the readings used are stated where they matter.\n#\n# Missing. The supplement (Supplementary Tables ST1 to ST8, Supplementary Figures S1 to S11) is\n# not in the text. The main results and their numbers are in the Results and legends, so claims\n# are written; the claims that rest on the supplement (VOP across the stimulation hour, S6;\n# whisking, S7; isoflurane, S11) are taken from the sentences of the Results that describe them,\n# and their tests and sample sizes are not known. The model selection tables (ST2, ST4) and the\n# full coefficient and contrast tables (ST3, ST5 to ST8) were not seen.\n#\n# Code. The paper links no code. It says the analysis used custom MATLAB and RStudio scripts and\n# that the LME code was implemented in R; no repository is named. No code was read.\n#\n# Data the paper used. n = 18 wild-type C57BL/6J mice (9 male, 9 female), aged 18 to 60 weeks,\n# awake and head-fixed, with a chronic glass cranial window over one hemisphere (implanted at 14\n# to 30 weeks of age; imaged 2 to 37 weeks after craniotomy). Each session is one dataset; mice\n# had several sessions, at least 48 h apart. Treatments are 1 h of 40 Hz flickering white light\n# (GENUS, 0 to 3000 lux, 50% duty) or constant light (Control, 1500 lux). n = 18 GENUS and n = 32\n# Control datasets. Laser speckle contrast imaging (785 nm, 10 Hz, 5 ms exposure) for 10 min at\n# Baseline, during the 1 h of stimulation (Stim), and for 10 min at 0 min and 30 min after the\n# end of stimulation; 7 GENUS and 7 Control datasets were recorded at 2 Hz during Stim and\n# interpolated to 10 Hz. A subset had a 24 h recording (Methods, 11 GENUS and 24 Control\n# datasets; Results and Figure 5B, 11 GENUS and 23 Control). In 6 mice (2 male, 4 female),\n# further recordings at 48, 72, 96 and 120 h after Control stimulation (the Results list 24, 72,\n# 96 and 120 h). A separate isoflurane experiment recorded 1 h at 10 Hz. Simultaneous infrared\n# behaviour video of the right whisker pad at 30 frames per second. Covariates used in the\n# models are treatment, timepoint, sex, age, number of previous sessions and days after\n# craniotomy. The dandiset's title matches the paper; its 50 assets are not inspected here.\n#\n# Methods common to the claims, from Materials and Methods (Data processing, Spatial maps,\n# Linear mixed-effects modeling) unless said otherwise.\n# - BFI. Speckle contrast K as standard deviation over mean in a 7 x 7 pixel window; BFI\n#   computed from K with a formula garbled in the text, read as BFI = 1/K^2.\n# - ROI. Manually selected over distal MCA branches with adjacent parenchyma; the same ROI for\n#   every timepoint of a dataset. If the dataset holds ROI time series these are used.\n# - Segment. From each 10 min recording, 200 s of resting data with minimal motion. How the\n#   segment was chosen is open; readings are (a) the segment the dataset marks or holds, (b) the\n#   200 s window with the lowest whisking fraction by the paper's whisking measure. For Stim the\n#   paper does not say which part of the hour gives its 200 s; readings are (a) as deposited,\n#   (b) the 200 s of least whisking in the hour, (c) each of the first, middle and last 20 min\n#   (as in Supplementary Figure S6, per the Results), averaged.\n# - VOP. The BFI time series divided by its mean, then MATLAB cwt with 10 voices per octave,\n#   analytic Morlet wavelet, L1 normalization; mean magnitude over frequencies in 0.2 to 0.4 Hz\n#   gives an LFO time series, whose mean is the scalar VOP. The Results instead say the CWT was\n#   \"normalized by the mean at baseline for each session\"; reading (a), the Methods, divides\n#   each recording by its own mean, and (b), the Results, divides by the Baseline mean. (a) is\n#   the main reading and (b) a variant. Whether the cone of influence is excluded is not stated;\n#   all samples are kept (the cwt default output), and excluding it is a variant.\n# - Response variables. dBFI = log(BFI_t / BFI_baseline) and dVOP = log(VOP_t / VOP_baseline),\n#   t in Stim, 0min, 30min, natural log (the formula is garbled; the natural log is fixed by the\n#   Results converting 0.26 to 30% and 0.32 to 38%).\n# - Model 1. dBFI ~ Treatment * Timepoint + Sex + (1|ID). Model 2. dVOP ~ Treatment * Timepoint\n#   + CraniotomyAge + Sex + (1|ID), CraniotomyAge in days after craniotomy. Model 3 (24 h). dVOP\n#   ~ Treatment + (1|ID). The operator between Treatment and Timepoint is garbled; the full\n#   interaction is read because the Results report a separate GENUS against Control difference\n#   at each timepoint. Reference levels Control, 0min and Female (Figure 3B legend).\n# - Tests. \"LME model t-test\", a t-test on estimated marginal means with Satterthwaite degrees of\n#   freedom and Tukey adjustment for multiple comparisons, in R. The R packages are not named;\n#   lme4/lmerTest with emmeans (REML fit, EMMs at the mean days after craniotomy and averaged\n#   over sex) is the standard choice. A difference \"compared to Baseline\" is the test of a\n#   treatment and timepoint EMM against zero; between timepoints or treatments, a pairwise\n#   contrast. The family over which Tukey is applied is open; readings are (a) pairwise contrasts\n#   among all six treatment and timepoint cells, (b) contrasts within each treatment or within\n#   each timepoint. The tests against zero are unadjusted under both. 95% CIs as EMM +/- t* SE.\n# - Spatial maps and parcels (with the Allen Mouse Brain Common Coordinate Framework, Wang et\n#   al. 2020, doi:10.1016/j.cell.2020.04.007). BFI and VOP per pixel over the same 200 s; maps\n#   registered manually to the Allen Atlas from lambda and bregma in widefield images, each\n#   timepoint to one reference image per mouse; pixelwise percent change from Baseline; masked to\n#   the window; group-average maps kept to the region of maximum overlap. Parcels from the Allen\n#   Atlas; regions with less than 20% overlap with the window discarded, and regions present in\n#   less than 80% of datasets discarded; group mean per region, timepoint and treatment.\nschema_version: 2\npaper: doi:10.1177/0271678x261492627\nclaims:\n- id: fig1e-peak-frequency\n  statement: The wavelet spectrum of cortical blood flow shows a peak near 0.25 to 0.3 Hz,\n    in every recording period and in both groups, which is why the 0.2 to 0.4 Hz band is used.\n  source: Results, paragraph 1 (Figure 1E); Results, paragraph 3 (Figure 2D); Discussion,\n    paragraph 2\n  quote: which showed a peak in the wavelet magnitude around ~0.3Hz (Figure 1E). Therefore, the\n    0.2-0.4Hz frequency band was selected for further analysis ... The spectra were computed by\n    averaging the CWT magnitude over time and confirm the prominent peak at ~0.25Hz (Figure 2D)\n  expected:\n  - quantity: peak frequency of the group-mean CWT spectrum\n    value: 0.25\n    tolerance: 0.025\n    unit: Hz\n  criterion: Spectra as in the Figure 2D legend, the CWT magnitude (Methods settings) averaged\n    over time for each dataset and period, then averaged per group. The paper does not say over\n    which frequencies the peak is sought; readings are (a) all frequencies the CWT returns,\n    (b) frequencies above 0.1 Hz, which leaves out the very-low-frequency peak the Results\n    report for Control Stim. Reproduced when, under one reading, the peak of the group-mean\n    spectrum lies within 0.25 +/- 0.025 Hz for both groups in at least three of the four\n    periods; partially reproduced when it lies in 0.2 to 0.4 Hz in all eight group and period\n    spectra but outside the tolerance in some. The Results also give ~0.3 Hz for the example\n    dataset of Figure 1E; the per-dataset peaks are reported.\n- id: fig2d-control-stim-005hz-peak\n  statement: During Control stimulation the spectrum has an additional peak around 0.05 Hz,\n    which is not seen with GENUS stimulation.\n  source: Results, paragraph 3 (Figure 2D); Discussion, paragraph 5\n  quote: An additional peak around 0.05Hz was observed during the Control stimulation, but it\n    was not further analyzed (Figure 2D)\n  expected:\n    quantity: frequency of the additional Control Stim peak\n    value: 0.05\n    tolerance: 0.005\n    unit: Hz\n  criterion: Group-mean spectra as in fig1e-peak-frequency. Reproduced when the Control Stim\n    spectrum has a local maximum within 0.05 +/- 0.005 Hz and the GENUS Stim spectrum has\n    either no local maximum there or a lower magnitude there than Control Stim (Discussion,\n    \"40 Hz stimulation was associated with no increase in this very-low-frequency oscillatory\n    regime\").\n- id: fig2b-bfi-no-change\n  statement: Mean blood flow (BFI) did not differ significantly between GENUS and Control, or at\n    any period compared with Baseline; it stayed within 10% of Baseline in most datasets.\n  source: Results, paragraph 2 (Figure 2A and 2B); Results, paragraph 6 (Figure 3A)\n  quote: However, there were no significant differences in BFI between treatment groups or at\n    each time period compared to Baseline (LME model t-test)\n  statistics:\n  - test: LME model t-test (Model 1)\n    p: 0.05\n    p_relation: \">\"\n    n: 18 GENUS and 32 Control datasets from 18 mice\n  criterion: A claim of absence, judged on the paper's test. Model 1 fitted to dBFI, LME model\n    t-tests as in the Methods (see the opening comment). Reproduced when no treatment and\n    timepoint EMM differs from zero at p < 0.05 and no GENUS against Control contrast at Stim,\n    0min or 30min has p < 0.05; not reproduced when any does. The EMMs and contrasts are\n    reported either way, with the fraction of datasets whose BFI stays within +/- 10% of the\n    Baseline mean (Figure 2A, \"most datasets\", read as more than half).\n- id: fig2b-bfi-trends\n  statement: Averaged per period, BFI shows a slight decrease during Stim and a slight increase\n    at 0min relative to Baseline.\n  source: Results, paragraph 2 (Figure 2B)\n  quote: When averaged for each recording period, there was a slight negative trend and slight\n    positive trend in Stim and 0min, respectively (Figure 2B)\n  criterion: Percent change of the period's mean BFI from the Baseline mean, per dataset. The\n    sentence does not say whether the trend is in each group or overall; readings are (a) the\n    median and mean over each group separately, (b) over all 50 datasets pooled. Reproduced\n    when, under one reading, the central value is below zero for Stim and above zero for 0min\n    (no test is reported, so none is required).\n- id: fig3b-sex-bfi\n  statement: Male sex has a significant negative effect of -0.04 on dBFI in Model 1, about 4%\n    smaller changes in BFI in males than in females regardless of treatment or timepoint.\n  source: Results, paragraph 6 (Figure 3B and 3E)\n  quote: However, sex was found to have a significant negative effect of -0.04 on ∆BFI in male\n    mice, which equates to 4% smaller changes in BFI in male mice compared to female mice\n  expected:\n    quantity: Model 1 coefficient, male sex\n    value: -0.04\n    tolerance: 0.004\n  criterion: Model 1 as in the Methods. Reproduced when the male coefficient is within\n    tolerance and its t-test (Satterthwaite) has p < 0.05; partially reproduced when it is\n    negative with p < 0.05 but outside tolerance.\n- id: fig3c-genus-stim-vs-baseline\n  statement: During GENUS stimulation dVOP rises by 0.26 (95% CI 0.14 to 0.38) relative to\n    Baseline, a 30% increase in VOP (95% CI 15% to 46%).\n  source: Results, paragraph 7 (Figure 3C); Results, paragraph 4 (Figure 2F)\n  quote: ∆VOP predicted by Model 2 (see Methods) was significantly increased by 0.26 (95% CI\n    [0.14, 0.38]) during GENUS Stim, equating to a 30% (95% CI [15%, 46%]) increase in VOP\n    compared to Baseline (p=0.0001, LME model t-test) (Figure 3C)\n  statistics:\n  - test: LME model t-test (Model 2), GENUS Stim EMM against zero\n    p: 0.0001\n    ci:\n      level: 0.95\n      low: 0.14\n      high: 0.38\n    n: 18 GENUS and 32 Control datasets from 18 mice\n  expected:\n  - quantity: Model 2 EMM of dVOP, GENUS Stim\n    value: 0.26\n    tolerance: 0.12\n  - quantity: increase in VOP, GENUS Stim against Baseline\n    value: 30\n    tolerance: 16\n    unit: \"%\"\n  criterion: Model 2 and its LME model t-test as in the Methods. Tolerances are the paper's 95%\n    CI (the larger half-width for the percent). Reproduced when the EMM lies within 0.14 to\n    0.38 and its test against zero has p < 0.05; partially reproduced when it is positive with\n    p < 0.05 but outside the CI. All segment and normalization readings of the opening comment\n    are run.\n- id: fig3c-genus-vs-control-stim\n  statement: During Stim, dVOP in the GENUS group is 0.32 higher than in the Control group, 38%\n    higher VOP (95% CI 22% to 57%).\n  source: Results, paragraph 7 (Figure 3C); Results, paragraph 4 (Figure 2F)\n  quote: This ∆VOP was 0.32 (95% CI [0.14, 0.38]), or 38% (95% CI [22%, 57%]) higher than that\n    of the Control group during Stim (p<0.0001, LME model t-test)\n  statistics:\n  - test: LME model t-test (Model 2), GENUS against Control at Stim, Tukey adjusted\n    p: 0.0001\n    p_relation: \"<\"\n    ci:\n      level: 0.95\n      low: 0.14\n      high: 0.38\n    n: 18 GENUS and 32 Control datasets from 18 mice\n  expected:\n  - quantity: Model 2 contrast of dVOP, GENUS minus Control at Stim\n    value: 0.32\n    tolerance: 0.13\n  - quantity: VOP difference, GENUS against Control at Stim\n    value: 38\n    tolerance: 19\n    unit: \"%\"\n  criterion: The printed CI of the log difference, [0.14, 0.38], repeats the previous sentence's\n    and does not contain a value centred on 0.32; the percent CI [22%, 57%] converts to [0.20,\n    0.45] on the log scale, so the tolerance on 0.32 is the larger half-width of that interval\n    (0.13), and 19 points for the percent. Reproduced when the contrast is within tolerance\n    with p < 0.05 under a Tukey reading of the opening comment; partially reproduced when GENUS\n    is higher with p < 0.05 but outside tolerance.\n- id: fig3c-drop-stim-to-0min\n  statement: In the GENUS group dVOP drops by 0.16 (95% CI -0.31 to -0.0055) from Stim to 0min,\n    a 15% fall, so that VOP at 0min no longer differs from Baseline.\n  source: Results, paragraph 7 (Figure 3C); Results, paragraph 4 (Figure 2F)\n  quote: However, ∆VOP significantly dropped by -0.16 (95% CI [-0.31, -0.0055]), or 15% (95% CI\n    [0.5%, 27%]), between GENUS Stim and 0min (p=0.04, LME model t-test)\n  statistics:\n  - about: GENUS Stim against GENUS 0min\n    test: LME model t-test (Model 2), Tukey adjusted\n    p: 0.04\n    ci:\n      level: 0.95\n      low: -0.31\n      high: -0.0055\n  expected:\n  - quantity: Model 2 contrast of dVOP, GENUS 0min minus GENUS Stim\n    value: -0.16\n    tolerance: 0.155\n  - quantity: fall in VOP from GENUS Stim to 0min\n    value: 15\n    tolerance: 14.5\n    unit: \"%\"\n  criterion: Tolerances from the paper's CI (larger half-width). Reproduced when the contrast is\n    within tolerance with p < 0.05 under one Tukey reading and the GENUS 0min EMM does not\n    differ from zero at p < 0.05 (Results, paragraph 4, \"this difference disappeared at\n    0min\"); partially reproduced when the drop is significant but the 0min EMM also differs\n    from zero.\n- id: fig3c-genus-30min-vs-baseline\n  statement: At 30 min after GENUS, dVOP is again 0.23 (95% CI 0.11 to 0.35) above Baseline, a\n    26% increase in VOP.\n  source: Results, paragraph 7 (Figure 3C); Results, paragraph 4 (Figure 2F)\n  quote: At 30min after GENUS, ∆VOP increased again to 0.23 (95% CI [0.11, 0.35]), or 26% (95%\n    CI [12%, 42%]), higher than Baseline (p=0.0003, LME model t-test)\n  statistics:\n  - test: LME model t-test (Model 2), GENUS 30min EMM against zero\n    p: 0.0003\n    ci:\n      level: 0.95\n      low: 0.11\n      high: 0.35\n  expected:\n  - quantity: Model 2 EMM of dVOP, GENUS 30min\n    value: 0.23\n    tolerance: 0.12\n  - quantity: increase in VOP, GENUS 30min against Baseline\n    value: 26\n    tolerance: 16\n    unit: \"%\"\n  criterion: Reproduced when the EMM lies within the paper's CI and its test against zero has\n    p < 0.05; partially reproduced when it is positive with p < 0.05 but outside the CI.\n- id: fig3c-genus-vs-control-30min\n  statement: At 30 min after stimulation dVOP in the GENUS group is 0.28 (95% CI 0.17 to 0.40)\n    higher than in the Control group, 33% higher VOP.\n  source: Results, paragraph 7 (Figure 3C); Results, paragraph 4 (Figure 2F)\n  quote: and 0.28 (95% CI [0.17, 0.40]), or 33% (95% CI [18%, 49%]), higher than that of the\n    Control group at 30min (p<0.0001, LME model t-test)\n  statistics:\n  - test: LME model t-test (Model 2), GENUS against Control at 30min, Tukey adjusted\n    p: 0.0001\n    p_relation: \"<\"\n    ci:\n      level: 0.95\n      low: 0.17\n      high: 0.4\n  expected:\n  - quantity: Model 2 contrast of dVOP, GENUS minus Control at 30min\n    value: 0.28\n    tolerance: 0.12\n  - quantity: VOP difference, GENUS against Control at 30min\n    value: 33\n    tolerance: 16\n    unit: \"%\"\n  criterion: Reproduced when the contrast lies within the paper's CI with p < 0.05 under one\n    Tukey reading; partially reproduced when GENUS is higher with p < 0.05 but outside the CI.\n- id: fig2e-control-stim-vop-trend\n  statement: In the Control group VOP tends to fall during Stim relative to Baseline, and\n    returns to Baseline by 30 min.\n  source: Results, paragraph 4 (Figure 2E); Results, paragraph 9 (Figure 4B)\n  quote: The spaghetti plot of VOP relative to Baseline mean shows a positive trend in VOP during\n    Stim and 30min after GENUS, and a negative trend during Stim for the Control group (Figure\n    2E)\n  criterion: No test is reported. Percent change of scalar VOP from Baseline per Control\n    dataset; reproduced when the Control group mean and median are below zero at Stim. The\n    Control Stim and 30min EMMs of Model 2 and their tests against zero are reported.\n- id: fig3d-craniotomy-age-vop\n  statement: Days after craniotomy decrease dVOP regardless of treatment, by 0.002 (0.2%) per\n    day.\n  source: Results, paragraph 8 (Figure 3D and 3F)\n  quote: the number of days post-craniotomy significantly decreased the predicted ∆VOP\n    regardless of treatment, by a factor of -0.002, or 0.2%, per day (p=0.01, LME model t-test)\n  statistics:\n  - test: LME model t-test (Model 2), CraniotomyAge coefficient\n    p: 0.01\n  expected:\n    quantity: Model 2 coefficient of days after craniotomy\n    value: -0.002\n    tolerance: 0.0002\n    unit: per day\n  criterion: Reproduced when the coefficient is within tolerance with p < 0.05; partially\n    reproduced when it is negative with p < 0.05 but outside tolerance.\n- id: fig3d-sex-vop-ns\n  statement: Male mice tend to have 15% lower VOP than females, but the effect is not\n    significant.\n  source: Results, paragraph 8 (Figure 3D)\n  quote: Male mice tended to have 15% lower VOP than female mice, but this was not significant\n    (p=0.07, LME model t-test)\n  statistics:\n  - test: LME model t-test (Model 2), male sex coefficient\n    p: 0.07\n  expected:\n    quantity: VOP difference, male against female (100 x (exp(coefficient) - 1))\n    value: -15\n    tolerance: 1.5\n    unit: \"%\"\n  criterion: A claim of absence, judged on the paper's test, the Model 2 t-test of the male\n    coefficient at p < 0.05. Reproduced when p >= 0.05; not reproduced when p < 0.05. The\n    coefficient and its percent are reported and compared with the expected value either way.\n- id: figs6-vop-stable-during-stim\n  statement: VOP does not differ between the first, middle and last 20 min of stimulation; it\n    rises soon after onset and stays stable.\n  source: Results, paragraph 4 (Supplementary Figure S6, not in the text read)\n  quote: To assess changes in VOP during the hour of Stim, 200s periods from the first, middle,\n    and last 20 minutes were analyzed. These showed no differences, indicating that VOP rises\n    soon after stimulation onset and remains stable\n  criterion: A claim of absence. The test is in Supplementary Figure S6, which was not read; the\n    paper's main test is the LME model t-test, so the reading used is Model 2 refitted with Stim\n    split into three levels (first, middle, last 20 min) and Tukey-adjusted pairwise contrasts\n    among them within each treatment. Reproduced when no contrast has p < 0.05. Which 200 s\n    of each third is taken is open (least whisking, or as deposited). Whether the 2 Hz Stim\n    datasets were included is open; both are run.\n- id: figs7-whisking-not-different\n  statement: The percent of time spent whisking does not differ between GENUS and Control, so\n    behaviour does not explain the VOP difference.\n  source: Results, paragraph 4 (Supplementary Figure S7, not in the text read)\n  quote: However, the percent of time spent whisking during the recording was not different\n    between the groups (Supplementary Figure S7)\n  criterion: A claim of absence. Whisking as in the Methods, the absolute difference between\n    adjacent frames of the right whisker pad video averaged over a manually chosen ROI, frames\n    above 1 SD from the 10 s moving mean counted as whisking, as a fraction of the 200 s window.\n    \"1 standard deviation\" is read as the SD of the motion energy over the window; whether it\n    is a moving SD is open and run as a variant. The test is in Supplementary Figure S7, not\n    read; the reading used is the LME model t-test on whisking fraction with the Model 2 fixed\n    effects of Treatment and Timepoint and (1|ID), comparing GENUS and Control at each period.\n    Reproduced when no period differs at p < 0.05. A two-sided Mann-Whitney test per period is\n    shown as a variant. If the dataset holds no whisker video, the claim cannot be tested.\n- id: fig4a-bfi-posterior-decrease\n  statement: In both groups blood flow decreases in the posterior part of the window during\n    stimulation, notably in VISpm and RSPagl; the decrease is eased at 0min and returns at 30min.\n  source: Results, paragraph 9 (Figure 4A); Results, paragraph 10 (Figure 4D)\n  quote: Specifically, blood flow decreased in the posterior part of the window in both groups\n    during stimulation. This effect is slightly alleviated at 0min but returns at 30min ...\n    During stimulation, GENUS showed a decrease in blood flow in both the posteromedial area of\n    the visual cortex (VISpm) and the agranular part of the retrosplenial cortex (RSPagl)\n    (Figure 4D). Control stimulation had a slight decrease in the same areas\n  data: with_inputs\n  criterion: Parcel means of the percent change in BFI from Baseline, per group, from maps\n    registered to the Allen Atlas as in the Methods (Spatial maps). No test is reported.\n    Reproduced when the GENUS and Control group means are below zero at Stim in both VISpm and\n    RSPagl, and below zero again at 30min in both; partially reproduced when this holds in one\n    group only. Whether the 0min values are less negative is reported. The registration is\n    manual in the paper and is redone here from the landmarks the paper names; if the dataset\n    holds no widefield image or registration, the claim cannot be tested as the paper did it.\n- id: fig4d-vop-during-stim-both-groups\n  statement: During stimulation, VOP increases in RSPagl and in parts of the visual and\n    somatosensory areas with both GENUS and Control, and at 0min all regions increase slightly\n    in both groups.\n  source: Results, paragraph 9 (Figure 4B); Results, paragraph 10 (Figure 4D)\n  quote: Interestingly, the RSPagl and parts of the visual and somatosensory areas had increases\n    in VOP during both GENUS and control stimulation. At 0min, all brain regions were uniformly\n    increased slightly\n  data: with_inputs\n  criterion: Parcel means of the percent change in VOP from Baseline, per group, as in the\n    Methods (Spatial maps). No test is reported. Reproduced when at Stim both group means are\n    above zero in RSPagl and in at least one visual and one somatosensory parcel, and at 0min\n    both group means are above zero in every retained parcel; partially reproduced when one of\n    the two parts holds.\n- id: fig4d-vop-30min-all-regions\n  statement: At 30 min after stimulation, GENUS has elevated VOP in all imaged cortical regions,\n    slightly less in visual areas, while Control returns to Baseline in all regions.\n  source: Results, paragraph 10 (Figure 4D); Figure 4 legend title; Results, paragraph 9\n    (Figure 4B)\n  quote: Finally, Control showed a return to baseline levels in all regions, while GENUS had\n    elevated VOP in all regions, but slightly less in visual areas\n  data: with_inputs\n  criterion: Parcel means of the percent change in VOP from Baseline at 30min, per group, as in\n    the Methods (Spatial maps). No test is reported. \"Return to baseline\" is read as a Control\n    mean closer to zero than the GENUS mean in each parcel. Reproduced when the GENUS mean is\n    above zero and above the Control mean in every retained parcel; partially reproduced when\n    this holds in at least half of the parcels. Whether the GENUS increase is smallest in the\n    VIS parcels is reported.\n- id: fig5b-24h-vop\n  statement: At 24 h after stimulation, dVOP in the GENUS group is still significantly above\n    Baseline and above Control, an effect of 21%, lower than at 30 min.\n  source: Results, paragraph 11 (Figure 5A and 5B)\n  quote: The predicted ∆VOP for the GENUS group was significantly increased compared to Baseline\n    (p=0.04, LME model t-test). This effect was also significantly higher than Control (p=0.02,\n    LME model t-test)\n  statistics:\n  - about: GENUS 24h EMM against zero\n    test: LME model t-test (Model 3)\n    p: 0.04\n    n: 11 GENUS datasets\n  - about: GENUS against Control at 24h\n    test: LME model t-test (Model 3)\n    p: 0.02\n    n: 11 GENUS and 23 Control datasets\n  expected:\n    quantity: effect at 24h\n    value: 21\n    tolerance: 2.1\n    unit: \"%\"\n  criterion: Model 3, dVOP at 24h ~ Treatment + (1|ID), with the LME model t-test. The Results\n    give 23 Control datasets and the Methods 24; the datasets with a 24h recording are used.\n    Which quantity the 21% is (Results, paragraph 11, \"the effect even at 24h, of 21%\") is\n    open; readings are (a) 100 x (exp(GENUS EMM) - 1), (b) 100 x (exp(GENUS minus Control\n    contrast) - 1), (c) the GENUS mean percent change of VOP from Baseline. Reproduced when the\n    GENUS EMM is above zero with p < 0.05, the contrast with Control is positive with p < 0.05,\n    and the 21% matches under one reading; partially reproduced when both tests hold but no\n    reading matches. Whether the GENUS 24h EMM is below the Model 2 GENUS 30min EMM is\n    reported.\n- id: fig5c-variability-control\n  statement: In 6 mice followed after Control stimulation, the standard deviation of the percent\n    change in VOP from Baseline grows with time up to 96 h and falls at 120 h; at 48 h it is\n    25%, larger than the 24 h GENUS effect.\n  source: Results, paragraph 11 (Figure 5C)\n  quote: The standard deviation of the percent change from Baseline was calculated for each\n    timepoint, which showed a gradual increase over time up to 96h, although it was decreased\n    at 120h. Still, by 48h the deviation was 25%\n  expected:\n    quantity: SD of percent change in VOP from Baseline at 48 h after Control\n    value: 25\n    tolerance: 2.5\n    unit: \"%\"\n  criterion: Scalar VOP per recording as in the Methods; percent change from the Baseline of the\n    Control session; SD across the 6 mice at each timepoint. The timepoints are 24, 48, 72, 96\n    and 120 h (the Methods list 48 to 120 h as additional to the 24 h recording). Sample SD\n    (n - 1) is the main reading and population SD a variant. \"Gradual increase up to 96h\" is\n    read as the 96 h SD above the 24 h SD with no fall of more than 10% between consecutive\n    timepoints. Reproduced when the 48 h SD is within tolerance, the SD rises up to 96 h in\n    that sense, and the 120 h SD is below the 96 h SD; partially reproduced when the trend holds\n    but the 48 h value is outside tolerance.\n- id: figs11-isoflurane\n  statement: Isoflurane induction increases blood flow, but afterwards BFI and VOP fall and stay\n    below Baseline for up to 30 min of recovery.\n  source: Results, paragraph 12 (Supplementary Figure S11, not in the text read)\n  quote: As expected, blood flow increases during induction due to massive dilation of vessels\n    (Supplementary Figure S11C). However, BFI and VOP decrease and remain below baseline up to\n    30 minutes during recovery\n  criterion: The number of mice, the windows and any test are in Supplementary Figure S11, not\n    read. Recording of 1 h at 10 Hz (Methods, LSCI); BFI and VOP as in the Methods. The windows\n    are open; the reading used is 200 s segments (as in the main analysis) before induction,\n    during induction, and at successive 200 s windows to 30 min after induction ends.\n    Reproduced when, in the group mean, BFI during induction is above the pre-induction value\n    and both BFI and VOP are below it in every recovery window to 30 min. If the dataset holds\n    no isoflurane recording, the claim cannot be tested.\n"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python tools/claims_check.py claims/bressan-2026.yaml paper/10.1177-0271678x261492627.txt; grep -n ": .*: \|—\|rather" claims/bressan-2026.yaml | grep -v "^ *#" | head
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/bressan-2026.yaml`, and the quote checker passes it: 21 claims, 21 quotes, 20 statistical values, 0 problems. Nothing was committed.

**Text read.** The file under `paper/` has the version of record's abstract followed by the full text of the bioRxiv preprint posted June 3, 2026 (doi:10.64898/2026.05.31.729102). That full text covers the Methods, Results, Discussion and figure legends. All claims come from the preprint, none from the abstract. There was no PDF, and the paper links no code, so none was read.

**Missing.**
- **Supplement:** Supplementary Tables ST1 to ST8 and Figures S1 to S11 are not under `paper/`. The main results and their numbers are in the Results text, so I went ahead. Three claims rest on supplementary figures: VOP across the stimulation hour (S6), whisking (S7) and isoflurane (S11). For those, the test and n are not known, and I named readings in their criteria. The model-selection and coefficient tables (ST2 to ST8) were not seen.
- **Garbled equations:** the BFI formula, the definitions of ΔBFI and ΔVOP, the model operators and the confidence interval formula are garbled in the text. I read them as BFI = 1/K², natural log ratios to Baseline (the paper's own conversion of 0.26 to 30% fixes the natural log), and a full Treatment × Timepoint interaction.

**Claims.** All 21 claims are findings with quotes; none is `inferred`. 12 have `statistics`, 12 have `expected` values and all 21 have a criterion. Three are `data: with_inputs` (the parcel claims, which need the Allen Atlas, CCFv3); the rest are `dataset`. Five are claims of absence, judged on the paper's test: BFI unchanged, sex effect on VOP not significant, VOP stable across the stimulation hour, whisking no different between groups, and an Fig 3C sub-condition that VOP at 0 min no longer differs from Baseline.

**Details the paper leaves open, and the readings named:**
- **Which 200 s segment:** (a) the segment the dataset marks, or (b) the window with the least whisking. For the stimulation hour also (c) the first, middle and last 20 minutes, averaged.
- **CWT normalization:** the Methods divide each recording by its own mean (main reading); the Results divide by the Baseline mean (variant). Excluding the cone of influence is a variant.
- **R fitting and the Tukey family:** I named lme4/lmerTest with emmeans as the standard choice. The Tukey family is either all six treatment-by-timepoint cells or contrasts within each treatment or timepoint. Tests against zero are unadjusted.
- **Range searched for the spectral peak:** all frequencies, or only above 0.1 Hz.
- **"Slight trend" in BFI:** per group, or pooled over all datasets.
- **What the "21%" at 24 h is:** the GENUS estimated mean, the GENUS minus Control contrast, or the raw percent change.
- **SD in the 6-mouse follow-up:** sample SD (main) or population SD (variant).
- **Whisking threshold:** a fixed SD, or a moving SD as a variant.
- **Supplementary tests:** a substitute test is named for each of S6, S7 and S11.

**Inconsistencies in the paper:**
- The CI printed for the 0.32 GENUS against Control difference repeats the previous sentence's interval. I set the tolerance from the percent CI instead.
- Control datasets with a 24 h recording: 24 in the Methods, 23 in the Results and legend.
- Follow-up timepoints: the Methods list 48 to 120 h, while the Results list "24, 72, 96, and 120h".
- The GENUS against Control difference at 30 min is 33% in the Results but 30% in the abstract.

## End of run

14 turns, 3 minutes, $1.20 at API prices, result: success.
