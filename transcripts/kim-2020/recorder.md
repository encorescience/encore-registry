# kim-2020 · recorder · run 48009857116

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5; ls transcripts/kim-2020/; python tools/readme_row.py kim-2020; cat attempts/kim-2020-01.yaml
```

```
<persisted-output>
Output too large (102.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4c89f8ca-2a2a-4e0e-89ac-38eb9e68abc5/tool-results/b10zxigcw.txt

Preview (first 2KB):
docs/pilot-notes/adams-2017-01.md
docs/pilot-notes/allen-2026-01.md
docs/pilot-notes/alonso-2020-01.md
docs/pilot-notes/alvarez-estevez-2022-01.md
docs/pilot-notes/amjad-2025-01.md
answer-report.md
answer.md
author-answers-report.md
author-answers.md
author-report.md
author-revise-1-report.md
author-revise-1.md
author-revise-2-report.md
author-revise-2.md
author-revise-3-report.md
author-revise-3.md
[... 50 more lines not kept]
```

**Agent calls Bash**

```bash
cd  for f in adams-2017-01 allen-2026-01 alonso-2020-01 alvarez-estevez-2022-01 amjad-2025-01; do echo "=== $f"; cat docs/pilot-notes/$f.md; done; cat docs/pilot-notes/knierim-2000-02.md | head -3; ls summaries | head -3; cat summaries/$(ls summaries | head -1)
```

```
<persisted-output>
Output too large (29.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4c89f8ca-2a2a-4e0e-89ac-38eb9e68abc5/tool-results/bt4qzyt93.txt

Preview (first 2KB):
=== adams-2017-01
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
[... 15 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4c89f8ca-2a2a-4e0e-89ac-38eb9e68abc5/tool-results/bt4qzyt93.txt"
}
```

```
1	=== adams-2017-01
2	# adams-2017, Adams et al. 2017
3	
4	Three claims reproduced on the dataset and seven not reproduced; the four
5	claims that also use the neuroQWERTY MIT-CSXPD dataset (PhysioNet nqmitcsxpd,
6	`with_inputs`) are counted apart, with one reproduced and three not
7	reproduced, and `group-b-subset`, on that dataset alone (`data: elsewhere`),
8	is blocked as `metadata_insufficient`. Three outcomes rest on an assumption:
9	`table3-analysis-subset`, that a PD participant with an empty Impact field
10	counts as Mild, and `individual-features-unreliable` and
11	`under-400-words-sufficient`, on the readings and cleaning used where the
12	criterion fixes only the evaluation scheme. The first verification round
13	agreed with 14 of the 15 outcomes and gave `group-b-subset` as blocked where
14	the record had not reproduced; the author took it. The second round agreed
15	with all 15, and nothing was proposed after it, so there was no third round.
16	It pins version 1.0.0, the only version. The paper, Adams, "High-accuracy
17	detection of early Parkinson's Disease using multiple characteristics of
18	finger movement while typing" (PLoS ONE 12(11):e0188226), computes 27 hold
19	time and latency features from keystrokes that 217 people with and without
20	PD logged at home with the Tappy app, passes them through LDA and an
[... 414 more lines not kept]
```

**Agent calls Bash**

```bash
cd  wc -w attempts/kim-2020-01.yaml claims/kim-2020.yaml transcripts/kim-2020/*-report.md; grep -n -A12 '"ac-5"\|ac-5' targets/dandisets.json | head -40; ls summaries | head; cat summaries/adams-2017-01.md summaries/allen-2026-01.md
```

```
16184 attempts/kim-2020-01.yaml
 11598 claims/kim-2020.yaml
   149 transcripts/kim-2020/answer-report.md
   316 transcripts/kim-2020/author-answers-report.md
   925 transcripts/kim-2020/author-report.md
   837 transcripts/kim-2020/author-revise-1-report.md
   688 transcripts/kim-2020/author-revise-2-report.md
   397 transcripts/kim-2020/author-revise-3-report.md
   458 transcripts/kim-2020/claims-check-report.md
   788 transcripts/kim-2020/claims-report.md
  2514 transcripts/kim-2020/verifier-1-report.md
  1269 transcripts/kim-2020/verifier-2-report.md
   816 transcripts/kim-2020/verifier-3-report.md
 36939 total
README.md
adams-2017-01.md
allen-2026-01.md
alonso-2020-01.md
alvarez-estevez-2022-01.md
amjad-2025-01.md
[... 6 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/kim-2020-01.yaml"
}
```

```
1	schema_version: 3
2	id: kim-2020-01
3	datasets:
4	- archive: crcns
5	  id: ac-5
6	  version: unversioned
7	  doi: 10.6080/K07H1GSS
8	  relation: primary
9	paper: doi:10.1038/s41467-020-14835-7
10	date: 2026-11-09
11	entry: kim-2020
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-5
19	    protocol: pilot-14
20	  runner:
[... 791 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n -B3 -A10 'ac-5' targets/dandisets.json | head -40
```

```
(Bash completed with no output)
```

**Agent calls Read**

```json
{
 "file_path": "attempts/kim-2020-01.yaml",
 "offset": 812,
 "limit": 870
}
```

```
812	    peakfinder selectivity 20 and 40 pA (the Methods' ~20-40 pA), kept above 3 x the baseline s.d.; both
813	    D3 readings are run (event-free noise during the DMR, and the pre-stimulus current). The sign handling
814	    is an assumption, as the shipped code shows only the current-clamp call.
815	  - RTF on the native FFT grid of the 40 x 64 STRF (5 Hz, 0.156 cyc/oct), restricted to the DMR's 40 Hz
816	    and 4 cyc/oct, the 3 dB cutoff interpolated; the paper's code for this is not in the data set.
817	  - Spike bTMFs from the 35 neurons of the main group with at least 10 spikes, not the 37 (the 37 are
818	    shown too).
819	  - The outcome is graded without the neurons of fewer than 10 spikes (35 of the 37), and holds with
820	    minimums of 50 and 100 spikes. A minimum spike count is the attempt's own stand-in for the paper's
821	    significant STRF subfields (n = 30), as the claims file's D7 readings cannot tell a significant spike
822	    STRF from an empty one (the verifier's round-2 problem A); it is not a reading the claims file gives
823	    (assumption).
824	- claim: tab2-event-rate-excitation-higher
825	  outcome: reproduced
826	  assumed: true
827	  notebook: reproduce_kim_2020.ipynb
828	  output: claim:tab2-event-rate-excitation-higher
829	  measured:
830	  - 3.96
831	  - 1.48
[... 844 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n -i 'crcns\|kim' targets/dandisets.json | head; python -c "
import json;d=json.load(open('targets/dandisets.json'));print(type(d), list(d)[:5] if isinstance(d,dict) else d[0])"
```

```
<class 'dict'> ['schema_version', 'generated', 'source', 'counts', 'targets']
```

**Agent calls Bash**

```bash
cd  python -c "
import json;d=json.load(open('targets/dandisets.json'));print(d['source'],d['counts']);t=d['targets'];print(type(t),len(t));
items=t if isinstance(t,list) else list(t.values())
print(items[0])
for x in items:
  s=json.dumps(x)
  if 'ac-5' in s or 'kim-2020' in s or '14835' in s: print(s)
"; sed -n 1,80p tools/readme_row.py | grep -n -i 'target\|dandisets'
```

```
https://api.dandiarchive.org/api {'public_dandisets': 685, 'with_a_paper': 304, 'with_a_published_version': 264, 'papers': 320, 'converted_by_catalystneuro': 51}
<class 'list'> 304
{'dandiset': '000003', 'name': 'Physiological Properties and Behavioral Correlates of Hippocampal Granule Cells and Mossy Cells', 'published_version': '0.261122.2143', 'asset_count': 101, 'size_gb': 1887.65, 'data_standards': ['Neurodata Without Borders (NWB)'], 'species': ['Mus musculus - House mouse'], 'approaches': ['behavioral approach', 'electrophysiological approach'], 'papers': [{'doi': '10.1016/j.neuron.2016.12.011', 'title': 'Physiological Properties and Behavioral Correlates of Hippocampal Granule Cells and Mossy Cells', 'relation': 'IsDescribedBy', 'resource_type': 'JournalArticle', 'preprint': False}], 'catalystneuro': ['contributor Baker, Cody of CatalystNeuro']}
```

**Agent calls Bash**

```bash
cd transcripts/kim-2020; for f in author-report.md author-revise-1-report.md author-revise-2-report.md author-revise-3-report.md answer-report.md author-answers-report.md; do echo "=== $f"; cat $f; done
```

```
=== author-report.md
I've done steps 1 to 5 of the Author section and built the handover. 42 claims were tested and 3 are blocked. Most of the STRF claims did not reproduce, and most outcomes rest on assumptions about methods the paper leaves open. The final run passed `entry.py all` in 947 s with 0 errors, and its outputs were identical to the two earlier full runs.

## 1. Outcomes

| Claim | Outcome |
|---|---|
| cc-cohort-counts, vc-cohort-counts | reproduced (mouse counts cannot be checked) |
| fig1-psp-amplitude-kinetics, fig1d-ndr-distribution, fig1e-ndr-vs-rest-weak | reproduced, assumed |
| fig1c-resting-potential-range | reproduced |
| fig1fgh-trf-bandwidth-narrowing | partially reproduced |
| fig2-psp-histogram-modality | not reproduced, assumed |
| fig2-strf-significance-groups, fig2-psp-amplitude-ranges | not reproduced |
| supfig2 (both claims), supfig3 | blocked, data_missing |
| fig3d, fig3e | not reproduced, assumed |
| fig3f | reproduced, assumed |
| fig4c-btmf | reproduced, assumed (only under D11 reading (b)) |
| fig4d, fig4b | not reproduced |
| tab1-modulation-large-psp-like-spikes, fig5b, tab1-total-bandwidth, tab1-event-rate, fig5df, fig5e | reproduced, assumed |
| fig5a, fig5c, tab1-single-band, tab1-latency-duration, tab1-fsi, fig6b, fig6c, fig6bc, fig6d, fig6efg | not reproduced, assumed |
[... 175 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 1,60p claims/kim-2020.yaml; grep -n '^- id:\|^  - id:\|  id:' claims/kim-2020.yaml | head -60; grep -n 'figure\|source:\|location' claims/kim-2020.yaml | head -60
```

```
# Claims for Kim, Atencio & Schreiner (2020), Nature Communications 11, 1102,
# doi:10.1038/s41467-020-14835-7, tested on CRCNS data set ac-5.
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-11-09,
# protocol as stated in docs/protocol.md (Reader), version pilot-14.
#
# Text read: the version of record (PMC7046699, open access, Europe PMC JATS XML flattened), with
# its Results, figure legends, Tables 1 and 2, Methods, and the Supplementary Information
# (41467_2020_14835_MOESM1_ESM.pdf, Supplementary Figures 1 to 3 and their legends), as supplied
# under paper/. The PDF was not opened; the tables read cleanly in the text.
#
# Code. The paper links no code repository; its Data availability statement points only to the
# CRCNS data set (doi 10.6080/K07H1GSS). The data set's description says it holds a "codes" folder
# with the Matlab analysis scripts and stimulus files. Those are files of the data set, so the
# reader did not open them, and no method below is taken from them. Several details named open
# below (marked D1 to D17) may be settled by that code.
#
# Data the paper used. Female C57BL/6 mice (Charles River), 4 to 11 weeks old, anesthetized with
# ketamine and xylazine. In vivo blind whole-cell recordings from the right primary auditory cortex
# (A1), about 300 to 500 um deep (about layer 4), low-pass filtered at 5 kHz and sampled at 10 kHz;
# no current injection, no junction potential correction; recordings with rest above -50 mV
[... 131 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 60,133p claims/kim-2020.yaml; grep -n -i 'abstract\|title' claims/kim-2020.yaml | head
```

```
# P(event) P(x|event)/P(x); it is fitted by an expansive power-law function with a threshold
# (theta) and a transition (sigma), in s.d. units (Results, STRF nonlinearities). Feature
# selectivity index (FSI) = (Arand - A)/Arand, from the areas under the cumulative distributions of
# the similarity index between the STRF and the stimulus preceding each event (A) and preceding
# random times (Arand) (ref. 19). STRF reliability is the correlation coefficient between two
# STRFs. Harmonic ratio = higher over lower peak frequency; percent error = |mean ratio -
# theoretical ratio|/theoretical ratio x 100%. Q = best frequency / bandwidth. Table 1 tests are
# two-tailed paired t-tests over neurons, Table 2 tests two-tailed unpaired t-tests.
#
# Details the paper leaves open (each claim names those it rests on). Where a detail cannot change
# an outcome, a standard choice is named; where it can, the readings are listed, and the claim's
# outcome is the one they all give.
# D1 How spikes are told from PSPs among the detected peaks in current clamp. The paper says only
#    that spikes form the high-amplitude group of the peak-amplitude histogram (Fig. 2a, b, top
#    right). Readings (a) a per-neuron cut at the gap between the PSP and spike groups of that
#    histogram; (b) an action potential criterion on the trace (rate of rise or overshoot).
# D2 The reference of PSP amplitudes ("all the events used the same absolute baseline").
#    Readings (a) peak membrane potential minus the neuron's resting potential; (b) peakfinder's
#    amplitude above the neighbouring minimum.
# D3 The "unresponsive baseline segments" whose s.d. sets the 4 x s.d. (current clamp) and 3 x
[... 54 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/kim-2020; head -c 5000 verifier-1-report.md; echo; echo =====; head -c 3500 verifier-2-report.md; echo =====; head -c 2500 verifier-3-report.md
```

```
# Verifier report, round 1: Kim, Atencio & Schreiner 2020 on CRCNS ac-5

The claims file holds 45 claims. The notebook tests 42 and treats 3 as blocked (the two Supplementary Fig. 2 claims and the Supplementary Fig. 3 claim). My tally of outcomes: 12 reproduced, 10 partially reproduced, 20 not reproduced, 3 blocked.

**About the neuron groups.** "G" is the 15-neuron group the notebook uses for every Table 1 claim. It is built from the claims' D7 (b) reading plus a cluster-mass test that the author added. "GA" is the 37-neuron group under the claims' D7 (a) reading. The paper's group has 30 neurons, so neither matches. Where a criterion says "under one reading", I accepted a pass in either group. For claims of absence whose criterion does not say that, I required the readings to agree, and graded disagreement as partial.

## A. Outcomes

| claim | outcome | reason |
|---|---|---|
| cc-cohort-counts | reproduced | Cells 4, 13: 66 tone recordings and 40 paired DMR recordings, matching the data set's table. The data carry no animal identifier; there are 39 recording dates. |
| vc-cohort-counts | reproduced | Cell 15: 27 excitatory, 12 inhibitory, 31 neurons, 8 with both. The 24 mice cannot be checked (22 recording dates). |
| fig1-psp-amplitude-kinetics | reproduced | Cell 17, pooled s.d. with D16 (b): 14.0 mV, rise 30.3 ms, decay 91.7 ms, all within tolerance. D16 (a) gives 25.2 mV, outside. |
| fig1c-resting-potential-range | reproduced | Cell 19: −84.7 to −55.1 mV under (a), −83.8 to −53.7 mV under (b). Both are inside the widened range. |
| fig1d-ndr-distribution | reproduced | Cell 21, pooled s.d.: first bin highest (19), 31 neurons at ≥ 0.3, 6/66 above 0.7. The per-tone s.d. reading fails (18 neurons). |
| fig1e-ndr-vs-rest-weak | reproduced | Cell 23, pooled s.d. with rest (b): r = 0.182, p = 0.144. The other readings give r = 0.03 to 0.12, all non-significant. |
| fig1fgh-trf-bandwidth-narrowing | partially_reproduced | Cell 25, reading (a): spikes narrower, p =
[... 66 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -c '  assumed: true' attempts/kim-2020-01.yaml; grep -n 'runtime\|minutes' attempts/kim-2020-01.yaml entries/kim-2020/*.yaml 2>/dev/null | head
```

```
39
entries/kim-2020/entry.yaml:15:  runtime_minutes: 26
```

**Agent calls Write**

```json
{
 "file_path": "docs/pilot-notes/kim-2020-01.md",
 "content": "# kim-2020, Kim et al. 2020\n\nFifteen claims reproduced, four partially, twenty-three not reproduced and\nthree blocked, all three for missing data. 39 of the 42 tested outcomes rest\non an assumption, most on details the paper leaves open: the baseline s.d.\nthat removes very small events, a cluster test this attempt adds to tell STRF\nsubfields from chance pixels, and the sign and selectivity of the\nvoltage-clamp events. The first verification round agreed with 37 of the 45\noutcomes as the record then stood; in reply the Table 1 claims were graded on\nthe 37 neurons that both of the claims file's significance readings select, in\nplace of the 15 neurons of the cluster test, and the pre-stimulus baseline was\nrun for the currents, which changed 11 outcomes; `fig6bc-no-correlation-psp-spike-nonlinearity`\n(reproduced, where the verifier gave partial) and\n`tab2-latency-duration-ei-no-difference` (not reproduced, where it gave\npartial) were kept against the verifier. The second round agreed with 43 of the\n45 and held `tab1-fsi-spikes-higher-than-large` and\n`fig6d-spike-threshold-transition-covary`, as about 5% of pixels pass the\nsignificance threshold in any STRF with at least one event, so the 37-neuron\ngroup is in effect the neurons with at least one spike, among them two with 1\nand 3 spikes. The author re-ran the spike comparisons without neurons of fewer\nthan 10, 50 and 100 spikes and proposed three changes, and a third round\nreviewed those three and agreed: the two held claims became not reproduced and\n`tab2-btmf-currents-higher-than-spikes` reproduced. The data set is unversioned\n(doi 10.6080/K07H1GSS). The paper, Kim, Atencio and Schreiner (Nature\nCommunications 11, 1102), records in vivo whole-cell from about layer 4 of\nmouse primary auditory cortex with pure tones and a dynamic moving ripple\n(DMR), and compares receptive fields built from spikes, large PSPs and small\nPSPs in current clamp, and from excitatory and inhibitory currents in voltage\nclamp. The claims were written from the version of record and its\nSupplementary Information; the paper links no code, and the Matlab code\nshipped in the data set was treated as the paper's, ranked after the Methods.\nThe cohort counts reproduce, though the mouse counts cannot be checked, and the\ntone claims of Figure 1 reproduce under the adopted readings (pooled baseline\ns.d., responsive tones as the TRF region), the narrowing of spike against PSP\nbandwidth only partially, with a PSP bandwidth30 of 1.94 octaves. Most STRF\nclaims fail: no reading gives the paper's 24 neurons with bimodal PSP\nhistograms (17 and 23 under the main reading), the significance groups are 37\nand 3, the large and small PSP ranges overlap, spikes are not double-peaked\nless often than PSPs, small PSPs do not have higher best modulation\nfrequencies, CF and BF correlate at r = 0.04, most likely because the CF is set\nat the threshold level from single presentations, and the nonlinearity and\nevent-rate differences of Table 1 do not hold. The bandwidth of single- against\ndouble-peaked STRFs, the likeness of large-PSP and spike modulation, the shared\nBF, the higher Q of STRFs and the absent nonlinearity correlations reproduce,\nthe first in 1 of 12 combinations. Of the voltage-clamp claims, the broader\ninhibition, the higher excitatory event rate and the E-I FSI reproduce only\nwith the pre-stimulus s.d. at 20 pA, the opposite baseline reading from the\ncurrent-clamp claims, in 1 of 6, 1 of 4 and 1 of 3 combinations, and the\ncurrent bTMFs in 1 of 9. The author's session took about 2 h 10 min (18:49 to\n20:57 UTC); the notebook streams the 6.3 GB and 1.5 GB archives, which cannot\nbe range-read, once per run, and ran in 947 s at first and 1320 s at the end. A\nvoltage-clamp amplitude sign bug was fixed during development, and nothing\nfailed in the final runs. The reader step ran before the verification rounds\nand found no questions; the two later added to `questions/kim-2020.yaml`, on\nthe wording of the D2 (b) amplitude reading and on whether the D7 readings can\ntell a significant STRF from an empty one, were left for a reader. The lock\nstep wrote a `python` field into `entry.yaml` that the entry schema does not\nallow, and it was removed.\n\nThe Supplementary folders hold one neuron each, a representative example in\nthe data description's words, where Supplementary Fig. 2 rests on 13 STRF\npairs from 2 neurons and Supplementary Fig. 3 on 5 neurons, so neither can be\ntested. The shipped code covers event detection, the STRF, the nonlinearity fit\nand the FSI, but not the split of events into spikes, large and small PSPs, the\nbaseline s.d. that removes very small events, the bimodality test, what makes\nan STRF subfield significant, how bands, bandwidths, double peaks, BF, latency\nand duration are measured, the RTF best modulation, the voltage-clamp event\nsign and selectivity, or the TRF analysis (done in IgorPro); the outcomes of\nmost STRF claims depend on these choices. Where the Methods test STRF pixels at\np < 0.05 against circularly shifted event trains, the code uses an analytic\nthreshold with p = 0.005 for the plotted STRF, p = 0.01 for the nonlinearity\nand p = 0.001 for the FSI, and the groups differ (37 neurons with all three\nSTRFs by the Methods' null under either of the claims file's readings, 15 with\na cluster test; 35 or 29 by the code's). The data description says each\nprocessed file is raw - smooth(raw, 100000); this holds to rounding for 16 of\nthe 84 DMR recordings, 67 differ from it over most samples (largest\ndifferences 0.3 to 24 mV, or pA, per recording) and one at 39 samples. No file\nor table gives an animal identifier, so the paper's 41 and 24 mice cannot be\nchecked; the current-clamp recordings fall on 39 dates and the voltage-clamp\nones on 22. Two Supplementary recordings are byte-identical copies of main DMR\nrecordings (17726007 and 17921007), and five of the 27 excitatory recordings\nwere held at -70 mV, where the data description says approximately -80 mV.\nFive questions are put to the paper's authors: which baseline segments set the\n4 x s.d. and 3 x s.d. cuts, how bimodality was judged, how a significant\nsubfield and a second peak were told from chance pixels at p < 0.05, how\nbandwidth was measured on the STRF, and whether EPSC peaks were found on the\ninverted current, with which selectivity and baseline s.d.\n\nThe author's points on the protocol: archives.md describes opening a CRCNS zip\nin place, but ac-5 is two `.tar.gz` files that cannot be range-read, so\n`data.tar.gz` was streamed once per run; it does not say whether code shipped\ninside a dataset counts as code the paper links, and it was treated so; it does\nnot say whether a development-only cache is allowed, and decoded arrays were\ncached in `$TMPDIR` during development only; it does not say which selection\ndependent claims use when the selection claim fails, and the main reading was\nused with the other group as a variant; some criteria have no partial clause or\none that does not fit, and the protocol's general definition was used;\n`measured` cannot hold an untestable expected value, and it was left out for\nthe mouse counts; and a harness scratch folder, `entries/kim-2020/.claude/`,\ncould not be deleted from the entry.\n"
}
```

```
File created successfully at: docs/pilot-notes/kim-2020-01.md (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "docs/pilot-notes/kim-2020-01.md",
 "old_string": "at the threshold level from single presentations, and the nonlinearity and\nevent-rate differences of Table 1 do not hold.",
 "new_string": "at the threshold level from single presentations, and the nonlinearity, FSI\nand event-rate claims of Table 1 do not hold."
}
```

```
The file docs/pilot-notes/kim-2020-01.md has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Write**

```json
{
 "file_path": "summaries/kim-2020-01.md",
 "content": "Most of the paper's findings on spectrotemporal receptive fields built separately from spikes, large PSPs and small PSPs did not reproduce in this data, while its tone-response results mostly held. PSP amplitudes did not split into distinct large and small groups, double peaks were not rarer for spikes, small PSPs did not prefer faster modulations, and spikes did not show a higher nonlinearity threshold. The paper does not say how it judged significant subfields, bandwidths or second peaks, and those choices drive these outcomes. Inhibition tuned more broadly than excitation reproduced, but under only one of six readings. The reliability and sound-level tests could not be run, as the dataset holds one example neuron for each.\n"
}
```

```
File created successfully at: summaries/kim-2020-01.md (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd  wc -w summaries/kim-2020-01.md; grep -c -- '—\|rather\|\*\*' docs/pilot-notes/kim-2020-01.md summaries/kim-2020-01.md; git status --short
```

```
116 summaries/kim-2020-01.md
docs/pilot-notes/kim-2020-01.md:0
summaries/kim-2020-01.md:0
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
?? docs/pilot-notes/kim-2020-01.md
?? scripts
?? summaries/kim-2020-01.md
```

**Agent**

I wrote both files and changed nothing else. Two other things to know:

- **No CatalystNeuro sentence.** `targets/dandisets.json` lists only DANDI datasets and has no entry for CRCNS ac-5, so the dataset paragraph opens with the missing supplementary data instead.
- **Untracked files I didn't create.** `git status` now shows `.bashrc`, `.profile`, `.gitconfig`, `.idea`, `.vscode`, `scripts` and some other dotfiles at the repo root, though the tree was clean at the start. They look like environment files; you may want to make sure the commit leaves them out.

---

# kim-2020, Kim et al. 2020

Fifteen claims reproduced, four partially, twenty-three not reproduced and three blocked, all three for missing data. 39 of the 42 tested outcomes rest on an assumption, most on details the paper leaves open: the baseline s.d. that removes very small events, a cluster test this attempt adds to tell STRF subfields from chance pixels, and the sign and selectivity of the voltage-clamp events. The first verification round agreed with 37 of the 45 outcomes as the record then stood; in reply the Table 1 claims were graded on the 37 neurons that both of the claims file's significance readings select, in place of the 15 neurons of the cluster test, and the pre-stimulus baseline was run for the currents, which changed 11 outcomes; `fig6bc-no-correlation-psp-spike-nonlinearity` (reproduced, where the verifier gave partial) and `tab2-latency-duration-ei-no-difference` (not reproduced, where it gave partial) were kept against the verifier. The second round agreed with 43 of the 45 and held `tab1-fsi-spikes-higher-than-large` and `fig6d-spike-threshold-transition-covary`, as about 5% of pixels pass the significance threshold in any STRF with at least one event, so the 37-neuron group is in effect the neurons with at least one spike, among them two with 1 and 3 spikes. The author re-ran the spike comparisons without neurons of fewer than 10, 50 and 100 spikes and proposed three changes, and a third round reviewed those three and agreed: the two held claims became not reproduced and `tab2-btmf-currents-higher-than-spikes` reproduced. The data set is unversioned (doi 10.6080/K07H1GSS). The paper, Kim, Atencio and Schreiner (Nature Communications 11, 1102), records in vivo whole-cell from about layer 4 of mouse primary auditory cortex with pure tones and a dynamic moving ripple (DMR), and compares receptive fields built from spikes, large PSPs and small PSPs in current clamp, and from excitatory and inhibitory currents in voltage clamp. The claims were written from the version of record and its Supplementary Information; the paper links no code, and the Matlab code shipped in the data set was treated as the paper's, ranked after the Methods. The cohort counts reproduce, though the mouse counts cannot be checked, and the tone claims of Figure 1 reproduce under the adopted readings (pooled baseline s.d., responsive tones as the TRF region), the narrowing of spike against PSP bandwidth only partially, with a PSP bandwidth30 of 1.94 octaves. Most STRF claims fail: no reading gives the paper's 24 neurons with bimodal PSP histograms (17 and 23 under the main reading), the significance groups are 37 and 3, the large and small PSP ranges overlap, spikes are not double-peaked less often than PSPs, small PSPs do not have higher best modulation frequencies, CF and BF correlate at r = 0.04, most likely because the CF is set at the threshold level from single presentations, and the nonlinearity, FSI and event-rate claims of Table 1 do not hold. The bandwidth of single- against double-peaked STRFs, the likeness of large-PSP and spike modulation, the shared BF, the higher Q of STRFs and the absent nonlinearity correlations reproduce, the first in 1 of 12 combinations. Of the voltage-clamp claims, the broader inhibition, the higher excitatory event rate and the E-I FSI reproduce only with the pre-stimulus s.d. at 20 pA, the opposite baseline reading from the current-clamp claims, in 1 of 6, 1 of 4 and 1 of 3 combinations, and the current bTMFs in 1 of 9. The author's session took about 2 h 10 min (18:49 to 20:57 UTC); the notebook streams the 6.3 GB and 1.5 GB archives, which cannot be range-read, once per run, and ran in 947 s at first and 1320 s at the end. A voltage-clamp amplitude sign bug was fixed during development, and nothing failed in the final runs. The reader step ran before the verification rounds and found no questions; the two later added to `questions/kim-2020.yaml`, on the wording of the D2 (b) amplitude reading and on whether the D7 readings can tell a significant STRF from an empty one, were left for a reader. The lock step wrote a `python` field into `entry.yaml` that the entry schema does not allow, and it was removed.

The Supplementary folders hold one neuron each, a representative example in the data description's words, where Supplementary Fig. 2 rests on 13 STRF pairs from 2 neurons and Supplementary Fig. 3 on 5 neurons, so neither can be tested. The shipped code covers event detection, the STRF, the nonlinearity fit and the FSI, but not the split of events into spikes, large and small PSPs, the baseline s.d. that removes very small events, the bimodality test, what makes an STRF subfield significant, how bands, bandwidths, double peaks, BF, latency and duration are measured, the RTF best modulation, the voltage-clamp event sign and selectivity, or the TRF analysis (done in IgorPro); the outcomes of most STRF claims depend on these choices. Where the Methods test STRF pixels at p < 0.05 against circularly shifted event trains, the code uses an analytic threshold with p = 0.005 for the plotted STRF, p = 0.01 for the nonlinearity and p = 0.001 for the FSI, and the groups differ (37 neurons with all three STRFs by the Methods' null under either of the claims file's readings, 15 with a cluster test; 35 or 29 by the code's). The data description says each processed file is raw - smooth(raw, 100000); this holds to rounding for 16 of the 84 DMR recordings, 67 differ from it over most samples (largest differences 0.3 to 24 mV, or pA, per recording) and one at 39 samples. No file or table gives an animal identifier, so the paper's 41 and 24 mice cannot be checked; the current-clamp recordings fall on 39 dates and the voltage-clamp ones on 22. Two Supplementary recordings are byte-identical copies of main DMR recordings (17726007 and 17921007), and five of the 27 excitatory recordings were held at -70 mV, where the data description says approximately -80 mV. Five questions are put to the paper's authors: which baseline segments set the 4 x s.d. and 3 x s.d. cuts, how bimodality was judged, how a significant subfield and a second peak were told from chance pixels at p < 0.05, how bandwidth was measured on the STRF, and whether EPSC peaks were found on the inverted current, with which selectivity and baseline s.d.

The author's points on the protocol: archives.md describes opening a CRCNS zip in place, but ac-5 is two `.tar.gz` files that cannot be range-read, so `data.tar.gz` was streamed once per run; it does not say whether code shipped inside a dataset counts as code the paper links, and it was treated so; it does not say whether a development-only cache is allowed, and decoded arrays were cached in `$TMPDIR` during development only; it does not say which selection dependent claims use when the selection claim fails, and the main reading was used with the other group as a variant; some criteria have no partial clause or one that does not fit, and the protocol's general definition was used; `measured` cannot hold an untestable expected value, and it was left out for the mouse counts; and a harness scratch folder, `entries/kim-2020/.claude/`, could not be deleted from the entry.

---

Most of the paper's findings on spectrotemporal receptive fields built separately from spikes, large PSPs and small PSPs did not reproduce in this data, while its tone-response results mostly held. PSP amplitudes did not split into distinct large and small groups, double peaks were not rarer for spikes, small PSPs did not prefer faster modulations, and spikes did not show a higher nonlinearity threshold. The paper does not say how it judged significant subfields, bandwidths or second peaks, and those choices drive these outcomes. Inhibition tuned more broadly than excitation reproduced, but under only one of six readings. The reliability and sound-level tests could not be run, as the dataset holds one example neuron for each.

## End of run

19 turns, 2 minutes, $1.30 at API prices, result: success.
