# neyhart-2024 · recorder · run 51830181205

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "== $f"; cat $f; done; python tools/readme_row.py neyhart-2024; ls -la transcripts/neyhart-2024 summaries | head -40; wc attempts/neyhart-2024-01.yaml claims/neyhart-2024.yaml transcripts/neyhart-2024/*report.md; python -c "
import json
d=json.load(open('targets/dandisets.json'))
def f(x):
  if isinstance(x,dict):
    if '001176' in str([v for v in x.values() if isinstance(v,str)]): print(json.dumps(x,indent=1)[:4000])
    for k,v in x.items():
      if '001176' in k: print(k,json.dumps(v,indent=1)[:4000])
      f(v)
  elif isinstance(x,list):
    for v in x:f(v)
f(d)"
```

**Agent calls Bash**

```bash
cat claims/neyhart-2024.yaml
```

**Agent calls Bash**

```bash
cat transcripts/neyhart-2024/author-report.md
```

```
<persisted-output>
Output too large (40KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/37be1741-a5d9-4258-8017-871040391665/tool-results/bpi41oas0.txt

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
# Author run for neyhart-2024: steps 1 to 6 are done

Of the 51 claims, 28 are reproduced, 12 partially reproduced, 4 not reproduced and 7 blocked. 21 of the 44 tested outcomes rest on an assumption. The entry check gives 0 errors, the notebook runs from a clean environment, and the handover is built. Nothing was committed or pushed.

## 1. Outcomes

"(A)" marks an outcome that rests on an assumption.

| Claim | Outcome | Main result (paper's value in brackets) |
|---|---|---|
| fig1ef-ach-tracks-pupil-and-running | Reproduced | median r 0.52 over full scans, 0.32 in quiescence |
| fig1h-axons-more-phasic | Reproduced | both signals rise at runs and dilations, axons decay faster |
| fig2a-run-onset-offset | Reproduced (A) | rise before onset in all areas, slower fall in VIS and SS |
| fig2b-rise-time-similar | Partial | no area difference (p 0.95), but -3.42 s (-0.96) |
| fig2b-offset-decay-by-area | Not reproduced | VIS 5.23, SS 5.32, MO 3.13 s |
| fig2c-rise-time-not-speed-dependent | Reproduced (A) | p 0.44 |
| fig2d-peak-by-run-speed | Partial | all pairs differ, medians outside tolerance |
| fig2d-peak-by-run-duration | Partial | quartile 1 lowest, but quartiles 3 and 4 differ |
| fig2e-decay-not-modulated | Reproduced | p 0.64, 0.38, 0.19 |
| fig2f-area-peak-matched-speed | Partial (A) | significance pattern holds, medians low |
[... 95 more lines not kept]
```

```
<persisted-output>
Output too large (76.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/37be1741-a5d9-4258-8017-871040391665/tool-results/bdqngwpln.txt

Preview (first 2KB):
# Claims for Neyhart et al. (2024), Cell Reports 43, 114808, tested on DANDI:001176.
#
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-25,
# protocol as stated in docs/protocol.md. The reader did not look at the dataset's data or files.
#
# Text read. The version of record as PMC11755675 (paper/10.1016-j.celrep.2024.114808.txt, main
# text, STAR Methods, legends). paper/ holds no PDF and no supplement. The figures (nihms-2031306
# f0001 to f0007) and the supplement (NIHMS2031306-supplement-1.pdf, md5
# 89f48c79965d35934634ded68c6d4777, Figures S1 to S7 with legends) were read from the open PMC
# bucket (pmc-oa-opendata, PMC11755675.1). The supplementary videos were not watched. Medians
# printed over the box plots are in the figures only; a criterion or an expected quantity says
# "printed in the figure" when a value comes from there. Findings stated only in the supplement
# are marked `inferred`, as the text under paper/ does not hold its sentences.
#
# Code read. Zenodo 10.5281/zenodo.13362427, the same files as github.com/reimerlab/wiener_deconv
# (read at commit 1408ad40f30a3045edb5739d994796ed4d5c2c76). It holds only the Wiener deconvolution
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,230p /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/37be1741-a5d9-4258-8017-871040391665/tool-results/bpi41oas0.txt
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
[... 210 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '231,$p' /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/37be1741-a5d9-4258-8017-871040391665/tool-results/bpi41oas0.txt
```

```
Permission for this tool use was denied. It requires approval, and this session has no approval surface — nobody can answer a permission prompt here — so it was denied automatically. The action was NOT performed; do not claim it succeeded, and do not retry it: this action, and anything else that requires approval, will be denied the same way for the rest of this session. Tell the user what was blocked and why you needed it, then continue with the parts of the task that do not require approval. What required approval: Claude requested permissions to edit /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/37be1741-a5d9-4258-8017-871040391665/tool-results/bpi41oas0.txt which is a sensitive file.
```

**Agent calls Bash**

```bash
cd transcripts/neyhart-2024; ls; for f in $(ls *report*.md | grep -v author-report.md); do echo "== $f"; cat $f; done
```

```
<persisted-output>
Output too large (32.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/37be1741-a5d9-4258-8017-871040391665/tool-results/bcb0637g8.txt

Preview (first 2KB):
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
== author-revise-1-report.md
The round-1 revision is finished. The final notebook passed a clean run in 3,031 s, about 51 minutes, and `entry.py check` reports 0 errors. Nothing is committed.
[... 16 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/neyhart-2024-01.yaml",
 "allow_large": true
}
```

```
1	schema_version: 3
2	id: neyhart-2024-01
3	datasets:
4	- archive: dandi
5	  id: '001176'
6	  version: 0.260610.2204
7	  doi: 10.48324/dandi.001176/0.260610.2204
8	  relation: primary
9	paper: doi:10.1016/j.celrep.2024.114808
10	date: 2026-12-25
11	entry: neyhart-2024
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 2133 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/neyhart-2024.yaml",
 "allow_large": true
}
```

```
1	# Claims for Neyhart et al. (2024), Cell Reports 43, 114808, tested on DANDI:001176.
2	#
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-25,
4	# protocol as stated in docs/protocol.md. The reader did not look at the dataset's data or files.
5	#
6	# Text read. The version of record as PMC11755675 (paper/10.1016-j.celrep.2024.114808.txt, main
7	# text, STAR Methods, legends). paper/ holds no PDF and no supplement. The figures (nihms-2031306
8	# f0001 to f0007) and the supplement (NIHMS2031306-supplement-1.pdf, md5
9	# 89f48c79965d35934634ded68c6d4777, Figures S1 to S7 with legends) were read from the open PMC
10	# bucket (pmc-oa-opendata, PMC11755675.1). The supplementary videos were not watched. Medians
11	# printed over the box plots are in the figures only; a criterion or an expected quantity says
12	# "printed in the figure" when a value comes from there. Findings stated only in the supplement
13	# are marked `inferred`, as the text under paper/ does not hold its sentences.
14	#
15	# Code read. Zenodo 10.5281/zenodo.13362427, the same files as github.com/reimerlab/wiener_deconv
16	# (read at commit 1408ad40f30a3045edb5739d994796ed4d5c2c76). It holds only the Wiener deconvolution
17	# (deconv.py, causal_deconv.py, a test notebook and one example trace), with a default 1 Hz lowpass
18	# helper in deconv.py (Butterworth, order 3, run forward and backward). There is no code for the
19	# event detection, the peri-event measures, the statistics, the coherence, the axon-to-ACh model
20	# (MATLAB) or the LSTM, so what the Methods leave open there stays open.
[... 1298 more lines not kept]
```

**Agent**

One shell read was denied, so I'll use the Read tool for the rest of those files.

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/37be1741-a5d9-4258-8017-871040391665/tool-results/bpi41oas0.txt",
 "offset": 230
}
```

```
230	12. Participant 02's lowest band in the three-class analysis is never above 70%
231	(0.519 to 0.567), its inferior temporal low and high gamma never both exceed
232	80%, no judged reading puts all five participants above 70% in Figure 7, and at
233	most one participant exceeds 80%, so these claims are partial. Table 1 is not
234	reproduced: its electrode counts match the minimum over days for 4 of 5
235	participants, and at most 4 of the 15 minute values are within 10%. Round 1
236	found that the analysed channels (electrodes good on every day) fell short of
237	Table 1, that the main region reading was the author's own and not one the
238	claims file names, that the reproductions rest on disjoint readings, that
239	region reading (a) took electrodes with zero weight, that the type III ANOVA
240	used treatment coding, and that reading O15 (b) ranks regions on accuracies
241	that include the test folds; in reply the main channel set became the
242	electrodes good on the participant's day with the fewest good electrodes, the
243	main region reading became O5 (a)(ii), a section on claims holding together and
244	per-day accuracies were added, and the bugs were fixed, which moved
245	`fig4-missing-rois` and `fig5-parietal-temporal-no-gamma` to reproduced and
246	`all-rois-but-inferior-parietal` to partially reproduced. Round 2 found
247	sentences the outputs did not support, among them that leaving out participant
248	04's day 3 changes nothing, when that check covered only the 12 Figure 2 and 5
249	claims under the main reading, which were corrected; in reply every judged
[... 340 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/37be1741-a5d9-4258-8017-871040391665/tool-results/bcb0637g8.txt"
}
```

```
1	author-report.md
2	author-revise-1-report.md
3	author-revise-1.md
4	author-revise-2-report.md
5	author-revise-2.md
6	author.md
7	claims-check-report.md
8	claims-check.md
9	claims-report.md
10	claims.md
11	verifier-1-report.md
12	verifier-1.md
13	verifier-2-report.md
14	verifier-2.md
15	== author-revise-1-report.md
16	The round-1 revision is finished. The final notebook passed a clean run in 3,031 s, about 51 minutes, and `entry.py check` reports 0 errors. Nothing is committed.
17	
18	## Outcomes
19	No outcome changed: 28 claims are reproduced, 12 partially reproduced, 4 not reproduced and 7 blocked. The verifier agreed with 50 of 51.
20	
[... 301 more lines not kept]
```

**Agent calls Bash**

```bash
cd  && ls summaries | head; for f in $(ls summaries/*.md | head -3); do echo "== $f"; cat $f; done; head -3 docs/pilot-notes/knierim-2000-02.md; python tools/readme_row.py neyhart-2024
```

```
README.md
adams-2017-01.md
aimon-2019-01.md
alasfour-2024-01.md
allen-2026-01.md
alonso-2020-01.md
alvarez-estevez-2022-01.md
amjad-2025-01.md
amjad-2025-02.md
andreassen-2022-01.md
== summaries/README.md
# Attempt summaries

One file per attempt, `summaries/<attempt id>.md`: a paragraph of at most five sentences, written by the recorder (docs/agents/recorder.md, step 2) and shown at the top of the dataset's page.
== summaries/adams-2017-01.md
The paper's main finding, near-perfect detection of early Parkinson's disease from keystroke timing, did not hold up in this data. On the 53 Tappy participants the classifier was at chance with pre-processing kept inside the cross-validation folds, and its best accuracy, 83%, came only when test participants entered the fitting; the paper does not say how it evaluated the model. On the neuroQWERTY test set no reading came near the reported AUC of 0.97, though the paper's subset could not be formed without medication records. The cohort counts reproduced, and the tests on predicted probabilities matched only because they group participants by those predictions. Minor claims on latency features, LDA, weighting and short typing samples did not reproduce.
== summaries/aimon-2019-01.md
Of the paper's main findings, the correlation of global brain activity with walking and the components that track turning, with inverted V components leading claw-like ones, held up in this data. The turning results take the component shapes from colours in the authors' code, and the lead rests on 2 of the paper's 6 pairs. The regional maps of responses to odor, light, walking, grooming and turning, the match of components to anatomy and the ArcLight voltage findings could not be tested, mainly because the template alignment and region masks are not deposited. Several recordings are also missing, among them the norpA, Cha-Gal4 and GFP control flies. Two methods details, photobleaching and the point spread function, held up.
# 001754 again, on the fix
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import yaml,collections
d=yaml.safe_load(open('attempts/neyhart-2024-01.yaml'))
a=[o for o in d['outcomes'] if o.get('assumed')]
print(len(a),collections.Counter(o['outcome'] for o in a),collections.Counter(o['outcome'] for o in d['outcomes']))
print(len(d['findings']),collections.Counter((f['kind'],f.get('severity')) for f in d['findings']))
E
cat > docs/pilot-notes/neyhart-2024-01.md <<'E'
# neyhart-2024, Neyhart et al. 2024

Twenty-eight claims reproduced on the dataset, 12 partially, four not reproduced
and seven blocked, all seven for missing data. Twenty-four outcomes rest on an
assumption, among them the definition of the time of rise, the speed threshold
for a pupil dilation, the settings of the LSTM and the keeping of five VIS files
whose depth is unknown. The first verification round agreed with 50 of the 51
outcomes and gave `fig7e-generalizes-across-areas` as partially reproduced where
the record had reproduced; the author kept it, now holding out a tenth of the
recordings within each area, and the second round agreed with all 51, calling the
support for that claim weak. Nothing was proposed after it, so there was no third
round. It pins version 0.260610.2204, the only one published. The paper,
Neyhart et al., "Cortical acetylcholine dynamics are predicted by cholinergic
axon activity and behavior state" (Cell Reports 43:114808), images GRAB-ACh in
visual (VIS), somatosensory (SS) and motor (MO) cortex of head-fixed mice, and
basal forebrain axons together with rACh in VIS, and reports that acetylcholine
(ACh) follows running and small pupil dilations, that axon activity precedes it,
and that ACh can be predicted from axon activity and, with an LSTM, from pupil
size and running speed. The claims were written from the version of record, with
the figures and supplement read from the open PMC bucket; the paper's code holds
only the Wiener deconvolution. The run, dilation, axon, coherence and model
claims could be tested, and the ACh puffs, the fall of ACh with distance from the
axons, the axon segments and the hemodynamic controls could not. ACh follows
pupil radius with a median peak correlation of 0.52 over full VIS scans and 0.32
in quiescence, and rises around runs and dilations in all three areas. In the
mean traces axons reach half of their rise 0.80 s before run onset and ACh 0.95 s
after it, and at dilations axons lead by 0.15 s. The axon model gives a mean
correlation of 0.66 (the paper has 0.8 +/- 0.2), with a decay of 7.60 s near the
lower limit of 12 +/- 5. The LSTM gives 0.70 on training epochs (0.73) and an
explained variance of 0.55 on held-out ones (0.57), but the training value is
within tolerance only when an iteration is read as a pass through the data. Many of the
partial outcomes keep the paper's direction and miss a printed value, as with the
peaks by run speed (9.34 to 24.45% against 8.34 to 27.22%). Not reproduced are
the longer decay after running in VIS (5.23 s, against 5.32 in SS and 3.13 in MO),
though without matching the runs VIS is longest; the shorter lag at larger
dilations and in VIS (-0.35 s in every area); and the axon lead of 1.03 s in
single runs. The last three rest on taking the minimum of the trace as the time
of rise, and each would be partially reproduced with another definition. The
sizes of the dilation responses match the paper at a threshold of 0.01 mm/s on an
assumed pupil scale, chosen on event counts after the results of all six settings
had been seen; at the stated 0.02 mm/s `fig3c-peak-by-dilation-size`,
`fig3d-peak-by-area` and `fig4g-peaks-by-dilation-size` would be partially
reproduced. Round 1 found that the LSTM had been trained on 86 of the 104
GRAB-ACh files and the axon model on 21 recordings where the paper has 25, that
coherence was biased upward in scans with few windows, and that decay fits to
rising traces were not dropped; all were corrected and no outcome changed. Round
2 found eight sentences the outputs did not support, missing assumptions and the
undisclosed five files of unknown depth; in reply a variant without those files
was run, and four outcomes would differ under it. A grading bug in an early draft
gave three claims too low a grade and was fixed before any conclusion was written.
The clean run took 33 minutes at first, about 30 of them for the Figure 7 models,
51 after round 1 and 43 at the end; to stay under the 60-minute limit the LSTM of
256 units was fitted only with single gradient steps.

The dataset holds 104 GRAB-ACh files and 28 files of axons with rACh, from 29 of
the paper's 34 mice, each with one trace per channel for the whole field of view;
the ACh puffs under anesthesia, the mutant-sensor and five-plane recordings, and
the movies or traces per distance bin and axon segment are missing, which blocks
seven claims (major). The pupil radius is in pixels with no scale, and the largest
radius per recording goes from 19 to 80 px between groups of recordings, so the
paper's 0.02 mm/s rule for a dilation cannot be applied without an assumption
(major). The imaging depth is zero, negative or more than 1 mm in 30 of 132 files,
five of them VIS files to which the paper's exclusion at 100 um or deeper cannot
be applied (major). Files that the paper's own rules exclude are not marked: ten
fail the dF/F rules, seven VIS files are at 100 um or deeper, and the three axon
scans discarded for having no spikes during running are not named (major). The
sign of the treadmill velocity has no stated meaning and differs between files,
with more than half of the movement above 1 cm/s negative in 26 of 132, so the
absolute value is needed (major). session_start_time is not the time of recording:
17 scans start before the mouse's previous scan could have ended, and the ages
reach 1,085 days where the paper has mice of 1.5 to 12 months (major). The VIS
files give 579 runs by the paper's rules where the paper has 751; 242 of the 960
runs in all 59 VIS files start after the imaging had ended, and the rest of the
gap is unexplained. Three files have no pupil series and two more lack the radius
for 80 and 97% of the recording; ten two-area scans are deposited as two files
each with the same treadmill trace, linked only by their session ids; the
excitation wavelength is 1000 nm in every file where the Methods give 920 nm for
GRAB-ACh; and imaging_rate is NaN throughout (all minor). In the paper, the
Discussion says dilation-linked ACh increases were larger in VIS than in anterior
areas, where Figure 3D and the data have VIS lowest; the smallest dilations of
Figure 3C rise by about 15 um, less than the stated threshold allows; and deconv.py
computes another form of the filter than the Methods print, with a decay of 245 ms
for rACh against 580 ms. The questions put to the paper's authors are how the time
of rise was computed, the pupil scale, filter and dilation magnitude, which runs
were selected and in what order the running rules were applied, the windows for
the peaks, how events were matched across areas, how the decay was fitted, the
settings of the axon model, spike detection and LSTM, whose coherence the Figure S4
sentence describes, how lambda was compared, and how deep the five VIS scans were.

The author's points on the protocol: the supplement and figures are not under
`paper/`, though many expected values come from them; it does not say whether
unlinked later code by the same authors may support an assumption; it gives no
rule for combining readings, which reach 72 for one claim; it does not say what to
do when a stated threshold cannot be applied because the files lack a unit, or how
to treat a choice made after results are seen; the five-seed rule does not say how
it combines with a criterion that already asks for 100 draws, is costly for slow
models, and is set per claim where the Figure 7 claims share fitted models; the
claims file says the figures favor the trace minimum as the time of rise, though
for runs the printed medians fit the baseline crossing better; and streaming
without a download leaves no cache, so every trial run streamed the data again,
about 30 s each.
E
cat > summaries/neyhart-2024-01.md <<'E'
Most of the paper's main findings held up in this data: acetylcholine rises with running and small pupil dilations across visual, somatosensory and motor cortex, and cholinergic axon activity precedes it. Models predicting acetylcholine from axon activity, or from pupil size and running speed, also reproduced, the behavioral one with network settings the paper does not give. The slower decay after running in visual cortex did not reproduce, probably because the paper does not describe how runs were matched across areas. Its shorter lag at dilations, and the one-second axon lead in single runs, also failed, as the paper does not define when a rise begins. Whether acetylcholine weakens with distance from axons could not be tested, because the imaging movies are not deposited.
E
wc -w summaries/neyhart-2024-01.md; grep -nE '—|\brather\b|\*\*' docs/pilot-notes/neyhart-2024-01.md summaries/neyhart-2024-01.md; awk 'length>85' docs/pilot-notes/neyhart-2024-01.md; git status --short
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python - <<'E'
p='docs/pilot-notes/neyhart-2024-01.md'
s=open(p).read()
a="""explained variance of 0.55 on held-out ones (0.57), but the training value is
within tolerance only when an iteration is read as a pass through the data. Many of the
partial"""
assert a in s
s=s.replace(a,"""explained variance of 0.55 on held-out ones (0.57), but on the full set of files
the training value is within tolerance only when an iteration is read as a pass
through the data. Many of the partial""")
open(p,'w').write(s)
E
cat > summaries/neyhart-2024-01.md <<'E'
Most of the paper's main findings held up in this data: acetylcholine rises with running and small pupil dilations across visual, somatosensory and motor cortex, and cholinergic axon activity precedes it. Models predicting acetylcholine from axon activity, or from pupil size and running speed, also reproduced, the behavioral one with assumed network settings. The slower decay after running in visual cortex did not reproduce, probably because the paper does not describe how runs were matched across areas. Its shorter lag at dilations, and the one-second axon lead in single runs, also failed, as the paper does not define when a rise begins. Whether acetylcholine weakens with distance from axons could not be tested, because the movies are not deposited.
E
wc -w summaries/neyhart-2024-01.md; cat docs/pilot-notes/neyhart-2024-01.md
```

```
119 summaries/neyhart-2024-01.md
# neyhart-2024, Neyhart et al. 2024

Twenty-eight claims reproduced on the dataset, 12 partially, four not reproduced
and seven blocked, all seven for missing data. Twenty-four outcomes rest on an
assumption, among them the definition of the time of rise, the speed threshold
for a pupil dilation, the settings of the LSTM and the keeping of five VIS files
whose depth is unknown. The first verification round agreed with 50 of the 51
outcomes and gave `fig7e-generalizes-across-areas` as partially reproduced where
the record had reproduced; the author kept it, now holding out a tenth of the
recordings within each area, and the second round agreed with all 51, calling the
support for that claim weak. Nothing was proposed after it, so there was no third
round. It pins version 0.260610.2204, the only one published. The paper,
Neyhart et al., "Cortical acetylcholine dynamics are predicted by cholinergic
axon activity and behavior state" (Cell Reports 43:114808), images GRAB-ACh in
visual (VIS), somatosensory (SS) and motor (MO) cortex of head-fixed mice, and
basal forebrain axons together with rACh in VIS, and reports that acetylcholine
(ACh) follows running and small pupil dilations, that axon activity precedes it,
and that ACh can be predicted from axon activity and, with an LSTM, from pupil
size and running speed. The claims were written from the version of record, with
[... 82 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import textwrap
p='docs/pilot-notes/neyhart-2024-01.md'
ps=open(p).read().strip().split('\n\n')
open(p,'w').write('\n\n'.join([ps[0]]+[textwrap.fill(' '.join(x.split()),80,break_long_words=False,break_on_hyphens=False) for x in ps[1:]])+'\n')
E
awk 'length>80' docs/pilot-notes/neyhart-2024-01.md; wc docs/pilot-notes/neyhart-2024-01.md; git status --short docs summaries attempts claims entries; python tools/entry.py --help 2>&1 | head -5
```

```
104 1370 7735 docs/pilot-notes/neyhart-2024-01.md
?? docs/pilot-notes/neyhart-2024-01.md
?? summaries/neyhart-2024-01.md
usage: entry.py [-h] [--output-dir OUTPUT_DIR] [--timeout TIMEOUT]
                [--max-minutes MAX_MINUTES] [--fresh] [--python PYTHON]
                [--before BEFORE]
                {lock,check,run,all,handover,upgrade-python,hash}
                entry [entry ...]
```

**Agent**

# neyhart-2024, Neyhart et al. 2024

Twenty-eight claims reproduced on the dataset, 12 partially, four not reproduced and seven blocked, all seven for missing data. Twenty-four outcomes rest on an assumption, among them the definition of the time of rise, the speed threshold for a pupil dilation, the settings of the LSTM and the keeping of five VIS files whose depth is unknown. The first verification round agreed with 50 of the 51 outcomes and gave `fig7e-generalizes-across-areas` as partially reproduced where the record had reproduced; the author kept it, now holding out a tenth of the recordings within each area, and the second round agreed with all 51, calling the support for that claim weak. Nothing was proposed after it, so there was no third round. It pins version 0.260610.2204, the only one published. The paper, Neyhart et al., "Cortical acetylcholine dynamics are predicted by cholinergic axon activity and behavior state" (Cell Reports 43:114808), images GRAB-ACh in visual (VIS), somatosensory (SS) and motor (MO) cortex of head-fixed mice, and basal forebrain axons together with rACh in VIS, and reports that acetylcholine (ACh) follows running and small pupil dilations, that axon activity precedes it, and that ACh can be predicted from axon activity and, with an LSTM, from pupil size and running speed. The claims were written from the version of record, with the figures and supplement read from the open PMC bucket; the paper's code holds only the Wiener deconvolution. The run, dilation, axon, coherence and model claims could be tested, and the ACh puffs, the fall of ACh with distance from the axons, the axon segments and the hemodynamic controls could not. ACh follows pupil radius with a median peak correlation of 0.52 over full VIS scans and 0.32 in quiescence, and rises around runs and dilations in all three areas. In the mean traces axons reach half of their rise 0.80 s before run onset and ACh 0.95 s after it, and at dilations axons lead by 0.15 s. The axon model gives a mean correlation of 0.66 (the paper has 0.8 +/- 0.2), with a decay of 7.60 s near the lower limit of 12 +/- 5. The LSTM gives 0.70 on training epochs (0.73) and an explained variance of 0.55 on held-out ones (0.57), but on the full set of files the training value is within tolerance only when an iteration is read as a pass through the data. Many of the partial outcomes keep the paper's direction and miss a printed value, as with the peaks by run speed (9.34 to 24.45% against 8.34 to 27.22%). Not reproduced are the longer decay after running in VIS (5.23 s, against 5.32 in SS and 3.13 in MO), though without matching the runs VIS is longest; the shorter lag at larger dilations and in VIS (-0.35 s in every area); and the axon lead of 1.03 s in single runs. The last three rest on taking the minimum of the trace as the time of rise, and each would be partially reproduced with another definition. The sizes of the dilation responses match the paper at a threshold of 0.01 mm/s on an assumed pupil scale, chosen on event counts after the results of all six settings had been seen; at the stated 0.02 mm/s `fig3c-peak-by-dilation-size`, `fig3d-peak-by-area` and `fig4g-peaks-by-dilation-size` would be partially reproduced. Round 1 found that the LSTM had been trained on 86 of the 104 GRAB-ACh files and the axon model on 21 recordings where the paper has 25, that coherence was biased upward in scans with few windows, and that decay fits to rising traces were not dropped; all were corrected and no outcome changed. Round 2 found eight sentences the outputs did not support, missing assumptions and the undisclosed five files of unknown depth; in reply a variant without those files was run, and four outcomes would differ under it. A grading bug in an early draft gave three claims too low a grade and was fixed before any conclusion was written. The clean run took 33 minutes at first, about 30 of them for the Figure 7 models, 51 after round 1 and 43 at the end; to stay under the 60-minute limit the LSTM of 256 units was fitted only with single gradient steps.

The dataset holds 104 GRAB-ACh files and 28 files of axons with rACh, from 29 of the paper's 34 mice, each with one trace per channel for the whole field of view; the ACh puffs under anesthesia, the mutant-sensor and five-plane recordings, and the movies or traces per distance bin and axon segment are missing, which blocks seven claims (major). The pupil radius is in pixels with no scale, and the largest radius per recording goes from 19 to 80 px between groups of recordings, so the paper's 0.02 mm/s rule for a dilation cannot be applied without an assumption (major). The imaging depth is zero, negative or more than 1 mm in 30 of 132 files, five of them VIS files to which the paper's exclusion at 100 um or deeper cannot be applied (major). Files that the paper's own rules exclude are not marked: ten fail the dF/F rules, seven VIS files are at 100 um or deeper, and the three axon scans discarded for having no spikes during running are not named (major). The sign of the treadmill velocity has no stated meaning and differs between files, with more than half of the movement above 1 cm/s negative in 26 of 132, so the absolute value is needed (major). session_start_time is not the time of recording: 17 scans start before the mouse's previous scan could have ended, and the ages reach 1,085 days where the paper has mice of 1.5 to 12 months (major). The VIS files give 579 runs by the paper's rules where the paper has 751; 242 of the 960 runs in all 59 VIS files start after the imaging had ended, and the rest of the gap is unexplained. Three files have no pupil series and two more lack the radius for 80 and 97% of the recording; ten two-area scans are deposited as two files each with the same treadmill trace, linked only by their session ids; the excitation wavelength is 1000 nm in every file where the Methods give 920 nm for GRAB-ACh; and imaging_rate is NaN throughout (all minor). In the paper, the Discussion says dilation-linked ACh increases were larger in VIS than in anterior areas, where Figure 3D and the data have VIS lowest; the smallest dilations of Figure 3C rise by about 15 um, less than the stated threshold allows; and deconv.py computes another form of the filter than the Methods print, with a decay of 245 ms for rACh against 580 ms. The questions put to the paper's authors are how the time of rise was computed, the pupil scale, filter and dilation magnitude, which runs were selected and in what order the running rules were applied, the windows for the peaks, how events were matched across areas, how the decay was fitted, the settings of the axon model, spike detection and LSTM, whose coherence the Figure S4 sentence describes, how lambda was compared, and how deep the five VIS scans were.

The author's points on the protocol: the supplement and figures are not under `paper/`, though many expected values come from them; it does not say whether unlinked later code by the same authors may support an assumption; it gives no rule for combining readings, which reach 72 for one claim; it does not say what to do when a stated threshold cannot be applied because the files lack a unit, or how to treat a choice made after results are seen; the five-seed rule does not say how it combines with a criterion that already asks for 100 draws, is costly for slow models, and is set per claim where the Figure 7 claims share fitted models; the claims file says the figures favor the trace minimum as the time of rise, though for runs the printed medians fit the baseline crossing better; and streaming without a download leaves no cache, so every trial run streamed the data again, about 30 s each.

---

Most of the paper's main findings held up in this data: acetylcholine rises with running and small pupil dilations across visual, somatosensory and motor cortex, and cholinergic axon activity precedes it. Models predicting acetylcholine from axon activity, or from pupil size and running speed, also reproduced, the behavioral one with assumed network settings. The slower decay after running in visual cortex did not reproduce, probably because the paper does not describe how runs were matched across areas. Its shorter lag at dilations, and the one-second axon lead in single runs, also failed, as the paper does not define when a rise begins. Whether acetylcholine weakens with distance from axons could not be tested, because the movies are not deposited.

## End of run

15 turns, 1 minutes, $1.56 at API prices, result: success.
