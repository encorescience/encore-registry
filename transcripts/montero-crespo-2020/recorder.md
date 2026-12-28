# montero-crespo-2020 · recorder · run 52211198518

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "== $f"; cat $f; done; python tools/readme_row.py montero-crespo-2020; ls -la transcripts/montero-crespo-2020 summaries | head -60; wc attempts/montero-crespo-2020-01.yaml claims/montero-crespo-2020.yaml transcripts/montero-crespo-2020/*.md; grep -n -i -A25 -B5 '6HRE' targets/dandisets.json | head -80
```

**Agent calls Bash**

```bash
cat claims/montero-crespo-2020.yaml
```

```
<persisted-output>
Output too large (41.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/24553b6a-4904-4256-9c9b-43bdd699355f/tool-results/bo7ls6khx.txt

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
<persisted-output>
Output too large (76.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/24553b6a-4904-4256-9c9b-43bdd699355f/tool-results/b5y2f38ey.txt

Preview (first 2KB):
# Claims for Montero-Crespo et al. (2020), "Three-dimensional synaptic organization of the human hippocampal CA1
# field", eLife, doi:10.7554/eLife.57013, tested on EBRAINS:6HRE-F2Y and EBRAINS:NRFB-7N5.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-27,
# protocol as stated in docs/protocol.md.
#
# Text read. The open access text as served by PubMed Central (PMC7375818, JATS flattened,
# paper/10.7554-elife.57013.txt), with main text, legends, Table 1, Methods and Appendix 1, and
# Supplementary file 1 (tables 1A to 1AE, 50 pages, text extracted from the PDF). The figures
# themselves were not opened.
#
# Code. The paper links no analysis code. It names software only (EspINA 2.4.1, GraphPad Prism 7.00,
# SPSS 24.0, R 3.5.1 with spatstat, EasyFit Professional 5.5, ImageJ 1.51, Stereo Investigator 8.0).
#
# Seen of the datasets. Titles and archive descriptions. The registry's listing that holds the
# descriptions (targets/ebrains.json) also printed some file names and sizes; no file was opened.
# 6HRE-F2Y is described as the superficial pyramidal layer and stratum radiatum of 3 cases (AB1, AB2,
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/montero-crespo-2020-01.yaml
```

```
<persisted-output>
Output too large (100.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/24553b6a-4904-4256-9c9b-43bdd699355f/tool-results/bvknh181k.txt

Preview (first 2KB):
schema_version: 3
id: montero-crespo-2020-01
datasets:
- archive: ebrains
  id: 6hre-f2y
  version: v1
  doi: 10.25493/6HRE-F2Y
  relation: primary
- archive: ebrains
  id: nrfb-7n5
  version: v1
  doi: 10.25493/NRFB-7N5
  relation: primary
paper: doi:10.7554/elife.57013
date: 2026-12-27
entry: montero-crespo-2020
[... 32 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/montero-crespo-2020 && for f in *report.md; do echo "=== $f"; cat $f; done
```

```
<persisted-output>
Output too large (38.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/24553b6a-4904-4256-9c9b-43bdd699355f/tool-results/bbwr9n9nl.txt

Preview (first 2KB):
=== author-report.md
The Montero-Crespo 2020 attempt is written, checked and handed over for verification. Of 59 claims, 13 are reproduced, 29 partially reproduced, 7 not reproduced and 10 blocked. The final run passed with 0 errors, and nothing is committed or pushed.

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

## 1. Outcomes

| Outcome | Claims |
|---|---|
| Reproduced (13) | density-overall, fig2a-density-by-layer, fig2b-intersynaptic-distance, density-distance-correlation, fig2c-ss-more-in-slm, size-same-across-layers, area-perimeter-correlated, size-distribution-skewed, figs6-2-lognormal-fit, curvature-weakly-correlated, sas-area-tracks-junction-size, sup1t-m17-more-ss-in-slm, sup1y-slm-targets-between-cases |
| Partially reproduced, only because layers are missing (14) | sup1b-spiny-over-aspiny-shafts, sup1c-axodendritic-more-in-slm, fig4l-as-prefer-spines, fig4m-ss-prefer-shafts, as-shaft-preference-by-layer, target-association, shaft-types-as-ss, fig2e-complex-as-in-slm, figs2-2e-slm-complex-on-shafts, fig2f-ss-shapes-same-across-layers, perimeter-as-ss-no-difference, fig6e-macular-as-smaller, figs6-3cd-curvature-targets, figs6-3e-fragmented-as-curved |
| Partially reproduced, other or mixed reasons (15) | link-per-case-counts, fig2c-as-ss-ratio, fig2c-as-lower-in-dsp, sup1b-most-synapses-on-spines, sup1d-so-against-dsp, figs5-1c-multisynaptic-spines, fig2ef-macular-most, horseshoe-more-in-ss, fig6a-as-ss-area-by-layer, fig6c-axodendritic-as-larger-only-slm, fig6d-axodendritic-ss-larger-only-slm, figs6-1cd-curvature-distribution, figs6-3f-fragmented-ss-curved-slm, density-differences-between-cases, ab4-perforated-as |
...
</persi
[... 1 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/24553b6a-4904-4256-9c9b-43bdd699355f/tool-results/bo7ls6khx.txt"
}
```

```
1	== docs/pilot-notes/abramson-2023-01.md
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
[... 573 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/24553b6a-4904-4256-9c9b-43bdd699355f/tool-results/bbwr9n9nl.txt"
}
```

```
1	=== author-report.md
2	The Montero-Crespo 2020 attempt is written, checked and handed over for verification. Of 59 claims, 13 are reproduced, 29 partially reproduced, 7 not reproduced and 10 blocked. The final run passed with 0 errors, and nothing is committed or pushed.
3	
4	A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.
5	
6	## 1. Outcomes
7	
8	| Outcome | Claims |
9	|---|---|
10	| Reproduced (13) | density-overall, fig2a-density-by-layer, fig2b-intersynaptic-distance, density-distance-correlation, fig2c-ss-more-in-slm, size-same-across-layers, area-perimeter-correlated, size-distribution-skewed, figs6-2-lognormal-fit, curvature-weakly-correlated, sas-area-tracks-junction-size, sup1t-m17-more-ss-in-slm, sup1y-slm-targets-between-cases |
11	| Partially reproduced, only because layers are missing (14) | sup1b-spiny-over-aspiny-shafts, sup1c-axodendritic-more-in-slm, fig4l-as-prefer-spines, fig4m-ss-prefer-shafts, as-shaft-preference-by-layer, target-association, shaft-types-as-ss, fig2e-complex-as-in-slm, figs2-2e-slm-complex-on-shafts, fig2f-ss-shapes-same-across-layers, perimeter-as-ss-no-difference, fig6e-macular-as-smaller, figs6-3cd-curvature-targets, figs6-3e-fragmented-as-curved |
12	| Partially reproduced, other or mixed reasons (15) | link-per-case-counts, fig2c-as-ss-ratio, fig2c-as-lower-in-dsp, sup1b-most-synapses-on-spines, sup1d-so-against-dsp, figs5-1c-multisynaptic-spines, fig2ef-macular-most, horseshoe-more-in-ss, fig6a-as-ss-area-by-layer, fig6c-axodendritic-as-larger-only-slm, fig6d-axodendritic-ss-larger-only-slm, figs6-1cd-curvature-distribution, figs6-3f-fragmented-ss-curved-slm, density-differences-between-cases, ab4-perforated-as |
13	| Blocked, `data_missing` (10) | fig1b-layer-thickness, figs1-2-neuropil-over-90, sup1a-neuropil-neurons-by-layer, sup1o-lm-differences-between-cases, synapse-counts, sup1c-ssp-axospinous-as, sup1c-axospinous-ss-dsp
[... 385 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/montero-crespo-2020-01.yaml",
 "allow_large": true
}
```

```
1	schema_version: 3
2	id: montero-crespo-2020-01
3	datasets:
4	- archive: ebrains
5	  id: 6hre-f2y
6	  version: v1
7	  doi: 10.25493/6HRE-F2Y
8	  relation: primary
9	- archive: ebrains
10	  id: nrfb-7n5
11	  version: v1
12	  doi: 10.25493/NRFB-7N5
13	  relation: primary
14	paper: doi:10.7554/elife.57013
15	date: 2026-12-27
16	entry: montero-crespo-2020
17	provenance:
18	  kind: agent
19	  accountable:
20	    name: CatalystNeuro
[... 1800 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/montero-crespo-2020.yaml",
 "allow_large": true
}
```

```
1	# Claims for Montero-Crespo et al. (2020), "Three-dimensional synaptic organization of the human hippocampal CA1
2	# field", eLife, doi:10.7554/eLife.57013, tested on EBRAINS:6HRE-F2Y and EBRAINS:NRFB-7N5.
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-27,
4	# protocol as stated in docs/protocol.md.
5	#
6	# Text read. The open access text as served by PubMed Central (PMC7375818, JATS flattened,
7	# paper/10.7554-elife.57013.txt), with main text, legends, Table 1, Methods and Appendix 1, and
8	# Supplementary file 1 (tables 1A to 1AE, 50 pages, text extracted from the PDF). The figures
9	# themselves were not opened.
10	#
11	# Code. The paper links no analysis code. It names software only (EspINA 2.4.1, GraphPad Prism 7.00,
12	# SPSS 24.0, R 3.5.1 with spatstat, EasyFit Professional 5.5, ImageJ 1.51, Stereo Investigator 8.0).
13	#
14	# Seen of the datasets. Titles and archive descriptions. The registry's listing that holds the
15	# descriptions (targets/ebrains.json) also printed some file names and sizes; no file was opened.
16	# 6HRE-F2Y is described as the superficial pyramidal layer and stratum radiatum of 3 cases (AB1, AB2,
17	# AB3), 18 stacks, with numbers of asymmetric and symmetric synapses, sizes and spatial distribution.
18	# NRFB-7N5 is described as the deep pyramidal layer, stratum oriens and stratum lacunosum-moleculare
19	# of 5 autopsies, 3 stacks per case and region, with numbers, densities, sizes, 3D positions and
20	# postsynaptic targets. The paper used 5 cases in every layer, so by these descriptions 12 of its 75
[... 1372 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -rn -i -l '6hre\|montero' targets | head; python3 - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
print(type(d), list(d)[:3] if isinstance(d,dict) else d[0])
def w(o,p=''):
    if isinstance(o,dict):
        s=json.dumps(o).lower()
        if ('6hre' in s or 'nrfb' in s or 'montero' in s) and not any(isinstance(v,(dict,list)) and ('6hre' in json.dumps(v).lower() or 'nrfb' in json.dumps(v).lower() or 'montero' in json.dumps(v).lower()) for v in o.values()): print(p,o)
        for k,v in o.items(): w(v,p+'/'+str(k))
    elif isinstance(o,list):
        for i,v in enumerate(o): w(v,p+'/'+str(i))
w(d)
E
grep -il ebrains docs/pilot-notes/*.md | head -5; cat summaries/README.md summaries/a[bdgik]*-01.md; ls docs/pilot-notes/montero* summaries/montero*; git status --short | head
```

```
targets/ebrains_choices.yaml
targets/ebrains.json
<class 'dict'> ['schema_version', 'generated', 'source']
docs/pilot-notes/beest-2019-01.md
docs/pilot-notes/bellet-2021-01.md
docs/pilot-notes/brondi-2020-01.md
docs/pilot-notes/cano-astorga-2021-01.md
docs/pilot-notes/cecchini-2023-01.md
# Attempt summaries

One file per attempt, `summaries/<attempt id>.md`: a paragraph of at most five sentences, written by the recorder (docs/agents/recorder.md, step 2) and shown at the top of the dataset's page.
The paper's main finding held up in this data: whether a hippocampal cell codes time or distance depends on whether the rat ran for a fixed time or a fixed distance. Time cells dominated fixed-time sessions as reported, and distance cells were the majority in fixed-distance sessions, though at 60% against the paper's 67%. The comparison with shuffled session types was not significant once long runs were truncated as the paper describes, most likely because the authors' script did not apply that limit to fixed-distance runs. The reported best threshold for separating session types was narrowly missed, and the paper leaves open how cells were selected. Three of the paper's sessions are missing from the dataset.
The paper's main finding, near-perfect detection of early Parkinson's disease from keystroke timing, did not hold up in this data. On the 53 Tappy participants the classifier was at chance with pre-processing kept inside the cross-validation folds, and its best accuracy, 83%, came only when test participants entered the fitting; the paper does not say how it evaluated the model. On the neuroQWERTY test set no reading came near the reported AUC of 0.97, though the paper's subset could not be formed without medication records. The cohort counts reproduced, and the tests on predicted probabilities matched only because they group participants by those predictions. Minor claims on latency features, LDA, weighting and short typing samples did not reproduce.
None of the paper
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
d=json.load(open('targets/ebrains.json'))
def w(o):
    if isinstance(o,dict):
        if any(isinstance(v,str) and ('6hre' in v.lower() or 'nrfb-' in v.lower()) for v in o.values()): print(json.dumps(o,indent=0)[:3500]); return
        for v in o.values(): w(v)
    elif isinstance(o,list):
        for v in o: w(v)
w(d)
E
grep -c catalystneuro targets/ebrains.json; cat docs/pilot-notes/cano-astorga-2021-01.md summaries/cano-astorga-2021-01.md; grep -n -A8 '6hre\|montero' -i targets/ebrains_choices.yaml
```

```
{
"id": "6hre-f2y",
"kg_id": "4cbea39a-abf0-4838-920b-63bf217ace57",
"name": "Densities and 3D distributions of synapses using FIB/SEM imaging in the human hippocampus (CA1)",
"url": "https://search.kg.ebrains.eu/instances/4cbea39a-abf0-4838-920b-63bf217ace57",
"doi": "10.25493/6HRE-F2Y",
"published_version": "v1",
"latest": true,
"versions": [
"10.25493/6HRE-F2Y"
],
"released": "2020-02-08",
"license": "Creative Commons Attribution 4.0 International",
"description": "Synapses have been identified, segmented and quantified in the CA1 field of the human hippocampus with 3D electron microscopy (FIB-SEM). Superficial pyramidal layer and stratum radiatum have been studied. 3 cases have been used (AB1, AB2, AB3) to achieve a total of 18 valid images stacks. Data include the number of asymmetric and symmetric synapses, their sizes and their spatial distribution.",
"data_descriptor": "https://data-proxy.ebrains.eu/api/v1/buckets/p63ea6-hbp-d000003_FIBSEM-HumanHippocampus_pub/00_DataDescriptor_d000003_FIBSEM-HumanHippocampus.pdf",
"asset_count": 66,
"size_gb": 0.9433,
"data_standards": [
"Excel",
"no extension",
[... 318 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/n.txt <<'E'
Twelve claims reproduced on the dataset, 29 partially and seven not reproduced, and 10 blocked, all for missing data; the link claim `link-per-case-counts`, which compares the synapse counts per case and layer with the paper's supplementary tables, is counted apart and is partially reproduced. Eight of the 59 outcomes rest on an assumption, a counting frame for stratum radiatum with the median margins of the 45 frames deposited for other layers. The first verification round agreed with 58 of the 59 outcomes and gave `fig2a-density-by-layer` as partially reproduced where the record had reproduced; the author took it. The second round agreed with all 59, and no change was proposed after it, so there was no third round. It pins version v1 of both datasets. The paper, Montero-Crespo et al., "Three-dimensional synaptic organization of the human hippocampal CA1 field" (eLife, doi:10.7554/eLife.57013), reconstructs 24,752 synapses in 75 FIB/SEM stacks from five autopsies and compares the density, spatial distribution, size, shape and postsynaptic targets of asymmetric (AS) and symmetric (SS) synapses across five layers: stratum oriens (SO), deep and superficial stratum pyramidale (dSP, sSP), stratum radiatum (SR) and stratum lacunosum-moleculare (SLM). The claims were written from the full text and Supplementary file 1, without opening the figures; the paper links no analysis code. Density, spacing, AS and SS proportions and, outside SR, size could be tested, while targets and shapes could be tested in SO, dSP and SLM only. The four light microscopy claims could not be tested, nor could the total synapse counts and five claims that turn on sSP or SR. Of the 29 partial outcomes, 14 are partial only because layers are missing. Mean density is 0.698 synapses per cubic micrometre against 0.67, on the printed volumes and without SR. sSP is the densest layer (1.141) and SO the least dense (0.452), but sSP is above tolerance and dSP differs from it too (p = 0.0062), which the missing low-density cases of sSP explain. Spacing, its correlation with density (R2 0.885) and the higher share of SS in SLM (10.76%) reproduce. `figs2-1-random-distribution` is not reproduced, with 1 of 62 stacks inside the envelopes of all three functions; every stack inside is out of reach even for random patterns, but about 42 of 62 would be expected. `fig6a-as-larger-than-ss` fails with p = 0.056 against 0.032 although both means are within tolerance, and the paper's own printed values give the same 0.056 on the layers held, so the miss is not evidence against the paper. `fig5-axospinous-as-most-abundant` fails because SS on shafts outnumber AS on shafts in dSP (224 against 202), which comes from case AB2. The area distributions differ in 10 of 17 KS tests on single synapses, macular SS are significantly smaller than perforated and fragmented SS, 3 of 16 ANOVAs of shape size across layers are significant (p = 0.021 to 0.044), and SS curvature differs between layers by a narrow margin (p = 0.048). Round 1 found that the density outcome rested on volumes corrected for shrinkage only, that the effect of the assumed frame on SS counts was not tested, that the absence of target and shape tags in 6HRE-F2Y was not shown and that the cause of the `fig6a-as-larger-than-ss` failure was not shown; in reply the printed volumes were adopted for density, all 45 frames were run (dSP against SR gives p from 0.0032 to 0.041, never below 0.001) and every tag was listed. Round 2 listed 14 sentences that the outputs did not support or that went too far, which were corrected with no outcome changed. R was not available, so the spatial functions were not compared with spatstat's own. The author asked a reader no questions. The notebook ran in about 4 minutes at first and 256 s at the end. The file listing failed once and now retries, and an edit that made the spatial test look better by shrinking a box until it was almost empty was caught and reverted before the final runs.

The position files of stack SO AB2 S2 in NRFB-7N5 are byte-identical copies of those of S1 (critical, which the second verifier called borderline): they have 390 rows where S2's own spreadsheet has 338 synaptic apposition surfaces (SAS), so a spatial analysis from them counts S1 twice; the right positions are in S2's .seg file. 12 of the paper's 75 stacks, sSP and SR of cases AB4 and M17, are in neither dataset (major). Eight of the nine SR stacks have no counting frame, and SAS measures are deposited for two of the nine (major). 6HRE-F2Y holds no postsynaptic targets, and shapes for one SR stack only (major). Neither dataset holds the light microscopy, and the paper names no archive for it (major). The SR files have a larger share of SS than the paper for the same cases, 4.70% of all synapses held against 3.28% (major). The Synapse column of the SAS sheets keeps the class a synapse had before it was reclassified, which misclassifies 48 SAS in sSP, against 105 SS in all, and 7 in SR AB3 S4 (major). The other findings on the data are minor. Shape and target sit in a Tags column that neither data descriptor explains, in mixed Spanish and English, with "warning" and "duplicated" tags left unexplained. The SAS sheets of sSP have 17 SAS of synapses not flagged as inside the counting frame and lack 23 that are, and five of the nine spreadsheets lack the Perimeter and Area Ratio columns. Four SAS have areas of about -1e30 to -1e31 square nm and 38 a curvature of exactly 0 or just below. The sSP files have 2 to 7% more or fewer synapses in the counting frame than the paper prints, while the 15 case and layer pairs of NRFB-7N5 match exactly. The .seg file of sSP AB1 S1 holds 913 SAS for 463 synapses, as 450 numbers are used twice. In the paper, Supplementary file 1V counts 44 SS on shafts in dSP of AB2 where the files have 92, but the mean SAS area in Supplementary file 1M is the one the files give with all 92, so its counts and sizes disagree; and the intersynaptic distances printed as corrected for shrinkage equal the uncorrected ones (ratio 1.001). Six questions are put to the paper's authors: which of the two counts is right, whether the printed distances are corrected, what the fixation artifact factor of each stack is, what the margins of the counting frame were in SR, which settings and stacks gave the F, G and K plots, and whether the KS tests were run on single synapses or on binned frequencies.

The author's points on the protocol: it does not say how to judge a criterion that spans five layers when three are held, and a rule was written in the notebook header (at most partial if some parts cannot be evaluated, blocked if most cannot), two details of which were added after results were seen; "partially reproduced" does not separate missing data from disagreement, so the notes say which applies; some criteria have no grade for a mixed result, such as matching values with a failed test, and were applied literally; when the readings of a criterion disagree, the Reader section says any match counts while the Author section says to adopt one as an assumption, and both were done for `fig2a-density-by-layer`; `measured` accepts only numbers, so it was left out where a value cannot be evaluated; a pointwise envelope fails about a third of random patterns, so "every stack inside" is nearly unreachable, and the criterion was followed with that reference added; and the severity table does not cover data the paper used but the dataset never promised, and the missing light microscopy was rated major.
E
python3 - <<'E'
import os,textwrap
ps=open(os.environ['TMPDIR']+'/n.txt').read().strip().split('\n\n')
open('docs/pilot-notes/montero-crespo-2020-01.md','w').write('# montero-crespo-2020, Montero-Crespo et al. 2020\n\n'+'\n\n'.join(textwrap.fill(p,79,break_long_words=False,break_on_hyphens=False) for p in ps)+'\n')
E
cat > summaries/montero-crespo-2020-01.md <<'E'
Most of the paper's main findings on synapses in human CA1 held up in this data, in the layers it covers. Density was highest in the superficial pyramidal layer and lowest in stratum oriens, inhibitory synapses were most frequent in stratum lacunosum-moleculare, and excitatory synapses favoured spines and inhibitory ones shafts in the three layers with target labels. The random spatial arrangement did not reproduce, most likely because the paper does not give its analysis settings. Excitatory synapses were larger than inhibitory ones as reported, but the difference narrowly missed significance because stratum radiatum lacks most size measures. Layer thickness and tissue composition could not be tested, as the light microscopy is not deposited.
E
wc -w summaries/montero-crespo-2020-01.md docs/pilot-notes/montero-crespo-2020-01.md
grep -nE '—|\*\*|\brather\b' summaries/montero-crespo-2020-01.md docs/pilot-notes/montero-crespo-2020-01.md
python3 -c "
import json
def w(o):
    if isinstance(o,dict):
        if o.get('id') in('6hre-f2y','nrfb-7n5'): print({k:v for k,v in o.items() if k not in('files','description')})
        [w(v) for v in o.values()]
    elif isinstance(o,list): [w(v) for v in o]
w(json.load(open('targets/ebrains.json')))"
git status --short docs summaries; cat docs/pilot-notes/montero-crespo-2020-01.md
```

```
114 summaries/montero-crespo-2020-01.md
1298 docs/pilot-notes/montero-crespo-2020-01.md
1412 total
{'id': '6hre-f2y', 'kg_id': '4cbea39a-abf0-4838-920b-63bf217ace57', 'name': 'Densities and 3D distributions of synapses using FIB/SEM imaging in the human hippocampus (CA1)', 'url': 'https://search.kg.ebrains.eu/instances/4cbea39a-abf0-4838-920b-63bf217ace57', 'doi': '10.25493/6HRE-F2Y', 'published_version': 'v1', 'latest': True, 'versions': ['10.25493/6HRE-F2Y'], 'released': '2020-02-08', 'license': 'Creative Commons Attribution 4.0 International', 'data_descriptor': 'https://data-proxy.ebrains.eu/api/v1/buckets/p63ea6-hbp-d000003_FIBSEM-HumanHippocampus_pub/00_DataDescriptor_d000003_FIBSEM-HumanHippocampus.pdf', 'asset_count': 66, 'size_gb': 0.9433, 'data_standards': ['Excel', 'no extension', 'seg'], 'species': [], 'approaches': ['anatomy', 'histology', 'cell morphology', 'microscopy'], 'techniques': ['reconstruction technique', 'focused ion beam scanning electron microscopy', 'image registration', 'quantitative analysis', 'vibratome sectioning', 'anatomical segmentation technique'], 'keywords': ['EspINA Interactive Neuron Analyzer', 'synapse morphology', 'synaptic density', 'synaptic distribution'], 'brain_regions': ['CA1 field of hippocampus', 'CA1 stratum radiatum'], 'papers': [{'doi': '10.7554/elife.57013', 'title': 'Three-dimensional synaptic organization of the human hippocampal CA1 field', 'relation': 'IsDocumentedBy', 'resource_type': 'JournalArticle', 'preprint': False}], 'catalystneuro': []}
{'id': 'nrfb-7n5', 'kg_id': '99faade4-eb61-4007-8ed1-14a5a9392463', 'name': 'Densities and 3D distributions of synapses using FIB/SEM imaging in the human Hippocampus (CA1) – Extension with additional subregions', 'url': 'https://search.kg.ebrains.eu/instances/99faade4-eb61-4007-8ed1-14a5a9392463', 'doi': '10.25493/NRFB-7N5', 'published_version': 'v1', 'latest': True, 'versions': ['10.25493/NRFB-7N5'], 'released': '2020-03-06', 'license': 'Creative Commons Attribution N
[... 106 more lines not kept]
```

**Agent**

The drafts are written. I'm making two accuracy fixes: the wording on case AB2 in the notes, and the size-distribution result, which the summary left out.

**Agent calls Bash**

```bash
cat > summaries/montero-crespo-2020-01.md <<'E'
Most of the paper's main findings on synapses in human CA1 held up in the layers this data covers. Density was highest in the superficial pyramidal layer and lowest in stratum oriens, inhibitory synapses were most frequent in stratum lacunosum-moleculare, and excitatory synapses favoured spines and inhibitory ones shafts in the three layers with target labels. The random spatial arrangement and the matching size distributions of the two types did not reproduce, most likely because the paper leaves its test settings open. Excitatory synapses were larger, but the difference narrowly missed significance because stratum radiatum lacks most size measures. Layer thickness and tissue composition could not be tested, as the light microscopy is not deposited.
E
python3 - <<'E'
import textwrap
f='docs/pilot-notes/montero-crespo-2020-01.md'
h,*ps=open(f).read().strip().split('\n\n')
ps=[' '.join(p.split('\n')) for p in ps]
a="(224 against 202), which comes from case AB2."
assert a in ps[0]
ps[0]=ps[0].replace(a,"(224 against 202), where the paper counts 176; the excess is all in case AB2.")
open(f,'w').write(h+'\n\n'+'\n\n'.join(textwrap.fill(p,79,break_long_words=False,break_on_hyphens=False) for p in ps)+'\n')
E
wc -w summaries/montero-crespo-2020-01.md; grep -n -A3 'axospinous-as-most' docs/pilot-notes/montero-crespo-2020-01.md; git status --short docs summaries
```

```
115 summaries/montero-crespo-2020-01.md
37:`fig5-axospinous-as-most-abundant` fails because SS on shafts outnumber AS on
38-shafts in dSP (224 against 202), where the paper counts 176; the excess is all
39-in case AB2. The area distributions differ in 10 of 17 KS tests on single
40-synapses, macular SS are significantly smaller than perforated and fragmented
?? docs/pilot-notes/montero-crespo-2020-01.md
?? summaries/montero-crespo-2020-01.md
```

**Agent**

# montero-crespo-2020, Montero-Crespo et al. 2020

Twelve claims reproduced on the dataset, 29 partially and seven not reproduced, and 10 blocked, all for missing data; the link claim `link-per-case-counts`, which compares the synapse counts per case and layer with the paper's supplementary tables, is counted apart and is partially reproduced. Eight of the 59 outcomes rest on an assumption, a counting frame for stratum radiatum with the median margins of the 45 frames deposited for other layers. The first verification round agreed with 58 of the 59 outcomes and gave `fig2a-density-by-layer` as partially reproduced where the record had reproduced; the author took it. The second round agreed with all 59, and no change was proposed after it, so there was no third round. It pins version v1 of both datasets. The paper, Montero-Crespo et al., "Three-dimensional synaptic organization of the human hippocampal CA1 field" (eLife, doi:10.7554/eLife.57013), reconstructs 24,752 synapses in 75 FIB/SEM stacks from five autopsies and compares the density, spatial distribution, size, shape and postsynaptic targets of asymmetric (AS) and symmetric (SS) synapses across five layers: stratum oriens (SO), deep and superficial stratum pyramidale (dSP, sSP), stratum radiatum (SR) and stratum lacunosum-moleculare (SLM). The claims were written from the full text and Supplementary file 1, without opening the figures; the paper links no analysis code. Density, spacing, AS and SS proportions and, outside SR, size could be tested, while targets and shapes could be tested in SO, dSP and SLM only. The four light microscopy claims could not be tested, nor could the total synapse counts and five claims that turn on sSP or SR. Of the 29 partial outcomes, 14 are partial only because layers are missing. Mean density is 0.698 synapses per cubic micrometre against 0.67, on the printed volumes and without SR. sSP is the densest layer (1.141) and SO the least dense (0.452), but sSP is above tolerance and dSP differs from it too (p = 0.0062), which the missing low-density cases of sSP explain. Spacing, its correlation with density (R2 0.885) and the higher share of SS in SLM (10.76%) reproduce. `figs2-1-random-distribution` is not reproduced, with 1 of 62 stacks inside the envelopes of all three functions; every stack inside is out of reach even for random patterns, but about 42 of 62 would be expected. `fig6a-as-larger-than-ss` fails with p = 0.056 against 0.032 although both means are within tolerance, and the paper's own printed values give the same 0.056 on the layers held, so the miss is not evidence against the paper. `fig5-axospinous-as-most-abundant` fails because SS on shafts outnumber AS on shafts in dSP (224 against 202), where the paper counts 176; the excess is all in case AB2. The area distributions differ in 10 of 17 KS tests on single synapses, macular SS are significantly smaller than perforated and fragmented SS, 3 of 16 ANOVAs of shape size across layers are significant (p = 0.021 to 0.044), and SS curvature differs between layers by a narrow margin (p = 0.048). Round 1 found that the density outcome rested on volumes corrected for shrinkage only, that the effect of the assumed frame on SS counts was not tested, that the absence of target and shape tags in 6HRE-F2Y was not shown and that the cause of the `fig6a-as-larger-than-ss` failure was not shown; in reply the printed volumes were adopted for density, all 45 frames were run (dSP against SR gives p from 0.0032 to 0.041, never below 0.001) and every tag was listed. Round 2 listed 14 sentences that the outputs did not support or that went too far, which were corrected with no outcome changed. R was not available, so the spatial functions were not compared with spatstat's own. The author asked a reader no questions. The notebook ran in about 4 minutes at first and 256 s at the end. The file listing failed once and now retries, and an edit that made the spatial test look better by shrinking a box until it was almost empty was caught and reverted before the final runs.

The position files of stack SO AB2 S2 in NRFB-7N5 are byte-identical copies of those of S1 (critical, which the second verifier called borderline): they have 390 rows where S2's own spreadsheet has 338 synaptic apposition surfaces (SAS), so a spatial analysis from them counts S1 twice; the right positions are in S2's .seg file. 12 of the paper's 75 stacks, sSP and SR of cases AB4 and M17, are in neither dataset (major). Eight of the nine SR stacks have no counting frame, and SAS measures are deposited for two of the nine (major). 6HRE-F2Y holds no postsynaptic targets, and shapes for one SR stack only (major). Neither dataset holds the light microscopy, and the paper names no archive for it (major). The SR files have a larger share of SS than the paper for the same cases, 4.70% of all synapses held against 3.28% (major). The Synapse column of the SAS sheets keeps the class a synapse had before it was reclassified, which misclassifies 48 SAS in sSP, against 105 SS in all, and 7 in SR AB3 S4 (major). The other findings on the data are minor. Shape and target sit in a Tags column that neither data descriptor explains, in mixed Spanish and English, with "warning" and "duplicated" tags left unexplained. The SAS sheets of sSP have 17 SAS of synapses not flagged as inside the counting frame and lack 23 that are, and five of the nine spreadsheets lack the Perimeter and Area Ratio columns. Four SAS have areas of about -1e30 to -1e31 square nm and 38 a curvature of exactly 0 or just below. The sSP files have 2 to 7% more or fewer synapses in the counting frame than the paper prints, while the 15 case and layer pairs of NRFB-7N5 match exactly. The .seg file of sSP AB1 S1 holds 913 SAS for 463 synapses, as 450 numbers are used twice. In the paper, Supplementary file 1V counts 44 SS on shafts in dSP of AB2 where the files have 92, but the mean SAS area in Supplementary file 1M is the one the files give with all 92, so its counts and sizes disagree; and the intersynaptic distances printed as corrected for shrinkage equal the uncorrected ones (ratio 1.001). Six questions are put to the paper's authors: which of the two counts is right, whether the printed distances are corrected, what the fixation artifact factor of each stack is, what the margins of the counting frame were in SR, which settings and stacks gave the F, G and K plots, and whether the KS tests were run on single synapses or on binned frequencies.

The author's points on the protocol: it does not say how to judge a criterion that spans five layers when three are held, and a rule was written in the notebook header (at most partial if some parts cannot be evaluated, blocked if most cannot), two details of which were added after results were seen; "partially reproduced" does not separate missing data from disagreement, so the notes say which applies; some criteria have no grade for a mixed result, such as matching values with a failed test, and were applied literally; when the readings of a criterion disagree, the Reader section says any match counts while the Author section says to adopt one as an assumption, and both were done for `fig2a-density-by-layer`; `measured` accepts only numbers, so it was left out where a value cannot be evaluated; a pointwise envelope fails about a third of random patterns, so "every stack inside" is nearly unreachable, and the criterion was followed with that reference added; and the severity table does not cover data the paper used but the dataset never promised, and the missing light microscopy was rated major.

---

Most of the paper's main findings on synapses in human CA1 held up in the layers this data covers. Density was highest in the superficial pyramidal layer and lowest in stratum oriens, inhibitory synapses were most frequent in stratum lacunosum-moleculare, and excitatory synapses favoured spines and inhibitory ones shafts in the three layers with target labels. The random spatial arrangement and the matching size distributions of the two types did not reproduce, most likely because the paper leaves its test settings open. Excitatory synapses were larger, but the difference narrowly missed significance because stratum radiatum lacks most size measures. Layer thickness and tissue composition could not be tested, as the light microscopy is not deposited.

## End of run

13 turns, 1 minutes, $1.54 at API prices, result: success.
